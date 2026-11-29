"""Nghe nhịp trước khi dựng hình (skill tao-audio › Bước 3): ghép audio đã tạo với đúng khoảng nghỉ của video.

Không gọi Vivibe, không tốn credit, không sửa public/audio/. Khoảng nghỉ lấy y như src/components/timeline.ts:
nghỉ giữa dòng / giữa beat theo nhịp (NHIP), `lineGap` của beat, `pauseAfter` của dòng (≤ 2 s).
Người dùng nghe một lượt để biết chỗ nào vội, chỗ nào lê thê, trước khi tốn công dựng hình và render.

Dùng:
    py scripts/nghe_nhip.py <slug> [--tu b03] [--den b06] [--nhip 1|2] [--nhin "b08-l02=1,b09-l03=1.2"] [--audio-dir <thư mục>]
Ra: out/_lam-viec/<slug>/nghe-nhip/<slug>-nhip<N>[-nhin][-b03-b06].mp3 (in đường dẫn tuyệt đối).
--nhip: nghe thử nhịp khác nhịp của kịch bản, để so sánh (vd. nhịp 1 với nhịp 2 trên cùng audio).
--nhin: thử khoảng nhìn (`pauseAfter`, giây) cho vài dòng mà chưa sửa kịch bản; thay giá trị đang có của dòng đó.
         Nghe ổn thì ghi vào `script.json` ở B1 (`viet-kich-ban` › Không đọc vội) — audio không phải tạo lại.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_words as A  # noqa: E402
from nhip_doc import NHIP, LEAD_IN, TAIL  # noqa: E402

ROOT = A.ROOT
RATE = 44100


def arg(args: list[str], name: str, default: str | None = None) -> str | None:
    return args[args.index(name) + 1] if name in args and args.index(name) + 1 < len(args) else default


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    slug = args[0]
    audio_dir = arg(args, "--audio-dir", slug)
    script = json.loads((ROOT / "src" / "videos" / slug / "script.json").read_text(encoding="utf-8"))
    nhip = int(arg(args, "--nhip") or (1 if script.get("nhip") == 1 else 2))
    if nhip not in NHIP:
        sys.exit("--nhip chỉ 1 hoặc 2")
    gl, gb = NHIP[nhip]
    ids = [b["id"] for b in script["beats"]]
    tu, den = arg(args, "--tu", ids[0]), arg(args, "--den", ids[-1])
    if tu not in ids or den not in ids:
        sys.exit(f"Không có beat {tu if tu not in ids else den} trong kịch bản ({ids[0]}…{ids[-1]})")
    beats = script["beats"][ids.index(tu): ids.index(den) + 1]
    trial: dict[str, float] = {}
    for item in filter(None, (arg(args, "--nhin", "") or "").split(",")):
        key, _, val = item.strip().partition("=")
        try:
            trial[key.strip()] = float(val)
        except ValueError:
            sys.exit(f"--nhin: '{item}' phải có dạng b08-l02=1")
    base = ROOT / "public" / "audio" / audio_dir
    manifest = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
    files = {(m["beat"], m["line"]): m["file"] for m in manifest["lines"]}

    # chuỗi (file | khoảng lặng giây), đúng thứ tự timeline
    parts: list[tuple[str, object]] = [("sil", LEAD_IN)]
    missing = []
    for bi, b in enumerate(beats):
        if bi > 0:
            parts.append(("sil", gb))
        for li, line in enumerate(b["lines"]):
            if li > 0:
                parts.append(("sil", b.get("lineGap", gl)))
            f = files.get((b["id"], li + 1))
            if not f or not (base / f).exists():
                missing.append(f"{b['id']}-l{li + 1:02d}")
                continue
            parts.append(("file", base / f))
            key = f"{b['id']}-l{li + 1:02d}"
            pause = min(max(trial.get(key, line.get("pauseAfter") or 0), 0), 2)
            if pause:
                parts.append(("sil", pause))
    parts.append(("sil", TAIL))
    if missing:
        sys.exit(f"Thiếu audio: {', '.join(missing)} — chạy B2 cho các dòng này trước.")

    out_dir = ROOT / "out" / "_lam-viec" / slug / "nghe-nhip"
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = ("-nhin" if trial else "") + ("" if (tu, den) == (ids[0], ids[-1]) else f"-{tu}-{den}")
    out = out_dir / f"{slug}-nhip{nhip}{suffix}.mp3"

    # filter_complex: mỗi file đưa về cùng định dạng, khoảng lặng sinh bằng anullsrc, rồi concat
    inputs, chains, labels = [], [], []
    for kind, val in parts:
        n = len(labels)
        if kind == "file":
            inputs += ["-i", str(val)]
            idx = len([x for x in inputs if x == "-i"]) - 1
            chains.append(f"[{idx}:a]aresample={RATE},aformat=sample_fmts=fltp:channel_layouts=mono[a{n}]")
        else:
            chains.append(f"anullsrc=r={RATE}:cl=mono,atrim=duration={float(val):.3f}[a{n}]")
        labels.append(f"[a{n}]")
    graph = ";".join(chains) + ";" + "".join(labels) + f"concat=n={len(labels)}:v=0:a=1[out]"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh:
        fh.write(graph)
        graph_file = fh.name
    try:
        cmd = [A.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", *inputs,
               "-filter_complex_script", graph_file, "-map", "[out]", "-c:a", "libmp3lame", "-q:a", "4", str(out)]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    finally:
        Path(graph_file).unlink(missing_ok=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg lỗi: {r.stderr.strip()[-800:]}")
    dur = A.duration(out)
    extra = f", thử khoảng nhìn {', '.join(f'{k} {v:g} s' for k, v in trial.items())}" if trial else ""
    print(f"✓ nhịp {nhip} ({gl:g} s giữa dòng, {gb:g} s giữa beat){extra}, {tu}–{den}, {int(dur // 60)}:{dur % 60:04.1f}")
    print(out.as_posix())
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
