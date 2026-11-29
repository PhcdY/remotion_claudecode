"""Nghe nhịp đọc bằng máy sau B2 (skill tao-audio › Bước 3): giọng thật sự dừng ở đâu, có đọc vội không.

Giọng TTS tự chọn chỗ thở; dấu phẩy chỉ là gợi ý. Script này dò khoảng lặng trong từng file audio
(ffmpeg silencedetect, như align_words.py), ước vị trí mỗi chỗ dừng theo số âm tiết, rồi in lại lời đọc
với dấu `|` ở chỗ giọng dừng thật để người/agent ĐỌC ra cách giọng đã ngắt:

    b04-l03  LỆCH?  Tốc độ giảm | đều, nên xe chuyển động chậm dần đều.

Báo bốn loại:
  LỆCH?      dừng sát cạnh một dấu câu mà không trúng nó — có thể ngắt lệch một chữ ("giảm | đều, nên")
  TỰ DỪNG    dừng ở chỗ không có dấu câu, xa mọi dấu — thường là chỗ thở tự nhiên ("… tan hết | thì …"),
             đôi khi tách một cụm ("nhiệt | dung riêng"): đọc bản có `|`, cụm bị tách thì sửa speak
  KHÔNG DỪNG có dấu câu mà giọng đọc liền qua
  NHANH      dòng nói nhanh hẳn so với cả bài (âm tiết/giây khi đang nói > 1,15 × trung vị)

Vị trí chỗ dừng ước theo âm tiết nên có thể lệch ±1 chữ: đây là DANH SÁCH ĐỂ NGHE LẠI, không phải kết luận.
Tai người quyết; sai thật thì sửa `speak` ở B1 rồi tạo lại đúng dòng đó (`--only <beatId>-lNN`).

Dùng:
    py scripts/nhip_doc.py <slug> [--audio-dir <thư mục trong public/audio>] [--all]
--all: in mọi dòng (kể cả dòng không có gì để báo).
--nhip 1|2: tính thời lượng và tỉ lệ lặng theo nhịp khác nhịp của kịch bản (để so sánh).

Nhịp cả bài được chặn hai phía: tỉ lệ lặng trong phần lời dưới QUIET_BAND là vội, trên là chậm, rời rạc.
Muốn nghe bằng tai: `py scripts/nghe_nhip.py <slug>` ghép audio với đúng khoảng nghỉ của video.
"""

from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_words as A  # noqa: E402
from song_ngu import plain  # noqa: E402

ROOT = A.ROOT
PAUSE_MIN = 0.15  # khoảng lặng ngắn hơn coi như nối âm, không phải chỗ dừng
FAST_RATIO = 1.15
SNAP = 0.75  # âm tiết
# nhịp mặc định (khớp NHIP trong src/components/timeline.ts)
NHIP = {1: (0.25, 0.6), 2: (0.45, 1.0)}
# Tỉ lệ lặng trong phần lời (thở trong câu + nghỉ giữa dòng + pauseAfter), chặn hai phía: dưới là vội, trên là rời rạc.
# Chốt 29/11/2026 bằng nghe so sánh (video Lý bài 4–6, đoạn b08–b10, nghe_nhip.py): nhịp 1 lặng 17,6% → vội;
# nhịp 2 lặng 22,3% → người dùng chọn "vừa"; nhịp 2 + khoảng nhìn ở 6/18 dòng lặng 31,4% → quá. Cả bài: nhịp 1 20%, nhịp 2 25%.
QUIET_BAND = (0.21, 0.28)
BEAT_QUIET_MAX = 0.35  # một beat (không tính nghỉ giữa beat) lặng hơn mức này nghe như đứt mạch
BEAT_RUSH_DROP = 0.06  # beat lặng ít hơn trung vị các beat từng này: dồn hơn hẳn phần còn lại
INTRO, LEAD_IN, TAIL, OUTRO = 1.6, 0.3, 1.0, 2.5


def edges(path: Path, dur: float) -> tuple[float, float]:
    """Lúc bắt đầu và kết thúc tiếng nói trong file (bỏ lặng đầu/cuối)."""
    r = A.subprocess.run([A.tool("ffmpeg"), "-hide_banner", "-nostats", "-i", str(path), "-af",
                          f"silencedetect=noise={A.NOISE_DB}dB:d=0.05", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    starts = [float(x) for x in A.re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in A.re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    t0, t1 = 0.0, dur
    if starts and starts[0] <= 0.02 and ends:
        t0 = ends[0]
    if starts and (len(ends) < len(starts) or ends[-1] >= dur - 0.02):
        t1 = starts[-1]
    return t0, max(t0 + 0.05, t1)


def analyse(speak: str, path: Path) -> dict:
    dur = A.duration(path)
    t0, t1 = edges(path, dur)
    sil = [(a, b) for a, b in A.silences(path, dur) if b - a >= PAUSE_MIN and a > t0 and b < t1]
    toks = A.speak_tokens(speak)
    total = sum(t["syl"] for t in toks) or 1
    speech = (t1 - t0) - sum(b - a for a, b in sil)
    # ranh giới sau từ thứ k: số âm tiết tích luỹ, có dấu câu hay không
    cum, bounds = 0, []
    for k, t in enumerate(toks[:-1]):
        cum += t["syl"]
        bounds.append((k, cum, t["brk"]))
    found = []  # (k, kind, giây lặng)
    passed = 0.0
    last = t0
    for a, b in sil:
        passed += a - last
        last = b
        pos = total * passed / max(speech, 0.01)
        if not bounds:
            break
        # sai số ước vị trí ~0,3 âm tiết (đo 28/11/2026, 64 chỗ dừng đúng dấu phẩy): trong SNAP âm tiết coi là trúng dấu câu
        punct = [x for x in bounds if x[2]]
        p = min(punct, key=lambda x: abs(x[1] - pos)) if punct else None
        if p and abs(p[1] - pos) < SNAP:
            k, kind = p[0], "dung"
        else:
            k, c, brk = min(bounds, key=lambda x: abs(x[1] - pos))
            kind = "lech" if p and abs(p[0] - k) == 1 and abs(p[1] - pos) < 2 else "tu"
        found.append((k, kind, round(b - a, 2)))
    hit = {k for k, kind, _ in found if kind == "dung"}
    shifted_to = {x[0] for x in bounds if x[2] and any(kind == "lech" and abs(x[0] - k) == 1 for k, kind, _ in found)}
    missing = [k for k, _, brk in bounds if brk and k not in hit and k not in shifted_to]
    return {"dur": dur, "speech": speech, "syl": total, "rate": total / max(speech, 0.01), "found": found, "missing": missing}


def marked(speak: str, found: list[tuple[int, str, float]]) -> str:
    """Lời đọc với `|` sau từ mà giọng dừng (ghép lại theo token gốc để giữ dấu câu)."""
    raws = [r for r in speak.replace("...", "…").split()]
    # token gốc ↔ token đã lọc (bỏ token rỗng như "–")
    idx, keep = -1, []
    for r in raws:
        if A.STRIP.sub("", r):
            idx += 1
        keep.append(idx)
    after = {k for k, _, _ in found}
    out = []
    for i, r in enumerate(raws):
        out.append(r)
        nxt_idx = keep[i + 1] if i + 1 < len(raws) else None
        if keep[i] in after and nxt_idx != keep[i]:
            out.append("|")
            after.discard(keep[i])
    return " ".join(out)


def main() -> int:
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    slug = args[0]
    audio_dir = args[args.index("--audio-dir") + 1] if "--audio-dir" in args else slug
    show_all = "--all" in args
    script = json.loads((ROOT / "src" / "videos" / slug / "script.json").read_text(encoding="utf-8"))
    base = ROOT / "public" / "audio" / audio_dir
    manifest = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
    files = {(m["beat"], m["line"]): m["file"] for m in manifest["lines"]}

    rows = []
    for b in script["beats"]:
        for i, line in enumerate(b["lines"], start=1):
            f = files.get((b["id"], i))
            if not f or not (base / f).exists():
                continue
            speak = plain(line.get("speak") or "")
            r = analyse(speak, base / f)
            r.update(key=f"{b['id']}-l{i:02d}", speak=speak, file=base / f, line=line, beat=b)
            rows.append(r)
    if not rows:
        sys.exit(f"Không thấy audio trong public/audio/{audio_dir}/ — chạy B2 trước.")

    med = statistics.median(r["rate"] for r in rows)
    nhip = int(args[args.index("--nhip") + 1]) if "--nhip" in args else (1 if script.get("nhip") == 1 else 2)
    gl, gb = NHIP[nhip]
    # chỉ tính trên các dòng đã có audio (B2 mới tạo một phần thì tỉ lệ lặng vẫn đúng cho phần đó)
    have: dict[str, int] = {}
    for r in rows:
        have[r["beat"]["id"]] = have.get(r["beat"]["id"], 0) + 1
    present = [b for b in script["beats"] if b["id"] in have]
    gaps = sum(b.get("lineGap", gl) * (have[b["id"]] - 1) for b in present) + gb * (len(present) - 1)
    pauses = sum(min(max(r["line"].get("pauseAfter") or 0, 0), 2) for r in rows)
    audio = sum(r["dur"] for r in rows)
    speech = sum(r["speech"] for r in rows)
    span = audio + gaps + pauses  # phần có lời (bỏ intro/outro)
    total = INTRO + LEAD_IN + span + TAIL + OUTRO
    syl = sum(r["syl"] for r in rows)
    # lặng từng beat: khoảng lặng trong file + nghỉ giữa dòng + pauseAfter (không tính nghỉ giữa beat)
    beat_rows: dict[str, list[dict]] = {}
    for r in rows:
        beat_rows.setdefault(r["beat"]["id"], []).append(r)
    beat_quiet = []
    for b in script["beats"]:
        # câu trích đọc nguyên văn (thơ) không tính: beat toàn thơ không bị báo "lặng quá"
        rs = [r for r in beat_rows.get(b["id"]) or [] if r["line"].get("docNguyenVan") is not True]
        if len(rs) < 2:
            continue
        sp = sum(r["dur"] for r in rs) + b.get("lineGap", gl) * (len(rs) - 1) + sum(min(max(r["line"].get("pauseAfter") or 0, 0), 2) for r in rs)
        beat_quiet.append((b["id"], 1 - sum(r["speech"] for r in rs) / sp, sp))

    flagged = []
    for r in rows:
        tags = []
        if any(k == "lech" for _, k, _ in r["found"]):
            tags.append("LỆCH?")
        if any(k == "tu" for _, k, _ in r["found"]):
            tags.append("TỰ DỪNG")
        if r["missing"]:
            tags.append("KHÔNG DỪNG")
        if r["rate"] > FAST_RATIO * med and not r["line"].get("nhipTho"):
            tags.append(f"NHANH {r['rate']:.1f}")
        # thơ: giọng phải dừng ở đúng chỗ ngắt nhịp ghi trong nhipTho (van.md › mục 5)
        nt = r["line"].get("nhipTho")
        if nt:
            try:
                sizes = [int(x) for x in str(nt).split("/")]
            except ValueError:
                sizes = []
            toks = A.speak_tokens(r["speak"])
            cum, at_syl = 0, {}
            for k, t in enumerate(toks):
                cum += t["syl"]
                at_syl[cum] = k
            want = [at_syl.get(sum(sizes[: i + 1])) for i in range(len(sizes) - 1)]
            got = {k: d for k, kind, d in r["found"] if kind == "dung"}
            pauses_at = [got.get(k) for k in want]
            r["verse"] = (nt, pauses_at)
            if any(x is None for x in pauses_at):
                tags.append("THƠ THIẾU NHỊP")
        r["tags"] = tags
        if tags:
            flagged.append(r)

    print(f"{slug}: {len(rows)} dòng, nhịp {nhip} ({gl:g} s giữa dòng, {gb:g} s giữa beat)")
    print(f"  tốc độ khi đang nói: {syl / speech:.2f} âm tiết/giây (trung vị từng dòng {med:.2f})")
    # câu trích đọc nguyên văn (thơ, văn) được đọc chậm có chủ ý: không tính vào tỉ lệ lặng của lời giảng
    vb = [r for r in rows if r["line"].get("docNguyenVan") is True]
    g_span = span - sum(r["dur"] + min(max(r["line"].get("pauseAfter") or 0, 0), 2) + gl for r in vb)
    g_speech = speech - sum(r["speech"] for r in vb)
    quiet = 1 - g_speech / g_span if g_span > 0 else 1 - speech / span
    verdict = "VỘI" if quiet < QUIET_BAND[0] else "CHẬM, RỜI RẠC" if quiet > QUIET_BAND[1] else "trong khoảng"
    print(f"  thời lượng ≈ {int(total // 60)}:{total % 60:04.1f} · phần lời: tiếng nói {1 - quiet:.0%}, lặng (thở, nghỉ, khoảng nhìn) {quiet:.0%} "
          f"→ {verdict} (khoảng {QUIET_BAND[0]:.0%}–{QUIET_BAND[1]:.0%}"
          + (f"; không tính {len(vb)} dòng đọc nguyên văn" if vb else "") + ")")
    # beat (không tính nghỉ giữa beat) so với các beat khác của chính video: dồn hơn hẳn hoặc lặng quá mức
    if beat_quiet:
        bmed = statistics.median(q for _, q, _ in beat_quiet)
        odd = [(bid, q) for bid, q, _ in beat_quiet if q < bmed - BEAT_RUSH_DROP or q > BEAT_QUIET_MAX]
        if odd:
            print(f"  beat lệch nhịp (trung vị các beat {bmed:.0%}): "
                  + ", ".join(f"{bid} lặng {q:.0%} ({'dồn hơn cả bài' if q < bmed else 'lặng quá, đứt mạch'})" for bid, q in odd))
    order = {"THƠ": 0, "LỆCH?": 0, "KHÔNG": 1, "NHANH": 2, "TỰ": 3}
    shown = rows if show_all else sorted(flagged, key=lambda r: min(order[t.split()[0]] for t in r["tags"]))
    if shown:
        print(f"\n{'MỌI DÒNG' if show_all else 'CẦN NGHE LẠI'} ({len(shown)}) — `|` là chỗ giọng dừng thật (ước theo âm tiết, ±1 chữ)")
        for r in shown:
            tag = ", ".join(r["tags"]) or "ổn"
            extra = ""
            if r.get("verse"):
                nt, ps = r["verse"]
                extra = f"  (nhịp {nt}: dừng " + ", ".join("không" if x is None else f"{x:g} s" for x in ps) + f"; {r['rate']:.1f} âm tiết/giây)"
            print(f"  {r['key']}  [{tag}]  {marked(r['speak'], r['found'])}{extra}")
    strong = [r for r in flagged if any(t.startswith(("LỆCH", "KHÔNG", "NHANH", "THƠ")) for t in r["tags"])]
    if strong:
        print("\nFILE NGHE LẠI (THƠ THIẾU NHỊP / LỆCH? / KHÔNG DỪNG / NHANH — đưa vào trang-thai.json › nghe-lai):")
        for r in strong:
            print(f"  {r['file'].as_posix()}")
    print(f"\n{len(strong)} dòng nên nghe lại, {len(flagged) - len(strong)} dòng chỉ có chỗ tự dừng (đọc bản `|`, cụm bị tách mới cần sửa).")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
