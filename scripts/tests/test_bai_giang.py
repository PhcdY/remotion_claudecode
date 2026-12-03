"""Khung bài giảng (viet-kich-ban › Khung bài giảng): phan, tuLam, đề mục — check_script, không cần audio."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_script as C


def line(speak, **kw):
    return {"show": "giữ nguyên", "text": "", "speak": speak, **kw}


def beat(i, section, lines, scene=1, **kw):
    return {"id": f"b{i:02d}", "scene": scene, "section": section, "keyword": "",
            "visual": f"CẢNH {scene} — đề và hình của bài.", "lines": lines, **kw}


def run(script: dict) -> str:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "script.json"
        p.write_text(json.dumps(script, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, str(HERE / "check_script.py"), str(p)],
                           capture_output=True, text=True, encoding="utf-8")
        return r.stdout + r.stderr


BASE = {"slug": "thu-bai-giang", "title": "Cực trị của hàm số — Luyện tập", "subject": "toan", "loai": "bai-hoc"}


class LimitsTest(unittest.TestCase):
    def test_phan_sets_lecture_limits(self):
        self.assertEqual(C.limits({}, "bai-hoc", "bai-giang")["tongGiay"], [240, 390])
        self.assertEqual(C.limits({}, "bai-hoc", "tron-bai")["tongGiay"], [300, 480])

    def test_phan_wins_over_pack_wide_override(self):
        goi = {"thayLuat": {"tongGiay": [150, 360]}}  # như van.json
        self.assertEqual(C.limits(goi, "bai-hoc", "luyen-tap")["tongGiay"], [240, 390])
        self.assertEqual(C.limits(goi, "hien-tuong", None)["tongGiay"], [150, 360])

    def test_pack_can_override_one_phan(self):
        goi = {"thayLuat": {"luyen-tap": {"tongGiay": [240, 420]}}}
        self.assertEqual(C.limits(goi, "bai-hoc", "luyen-tap")["tongGiay"], [240, 420])

    def test_runs_counts_parts_not_beats(self):
        self.assertEqual(C.runs(["DẠNG BÀI", "DẠNG BÀI", "VÍ DỤ MẪU", "DẠNG BÀI"], "DẠNG BÀI"), 2)


class StructureTest(unittest.TestCase):
    def test_example_without_practice_is_flagged(self):
        s = {**BASE, "phan": "luyen-tap", "beats": [
            beat(1, "NHẮC LẠI", [line("Nhắc lại điều kiện đủ để có cực trị.")]),
            beat(2, "DẠNG BÀI", [line("Dạng một là đọc cực trị từ bảng biến thiên.")], tieuDe="Đọc bảng biến thiên"),
            beat(3, "VÍ DỤ MẪU", [line("Ta xét dấu của đạo hàm.")]),
            beat(4, "TỰ LÀM", [line("Thử tự làm trước khi xem đáp án.", tuLam=10)]),
            beat(5, "DẠNG BÀI", [line("Dạng hai là tìm cực trị của hàm cho trước.")]),
            beat(6, "VÍ DỤ MẪU", [line("Ta tính đạo hàm rồi tìm nghiệm.")]),
            beat(7, "TỔNG KẾT", [line("Vậy mỗi dạng có một cách nhận ra riêng.")]),
        ]}
        out = run(s)
        self.assertIn("dạng 2 có VÍ DỤ MẪU mà chưa có TỰ LÀM", out)
        self.assertIn("cần ≥ 2 phần TỰ LÀM", out)
        self.assertNotIn("không có beat GIẢI ĐÁP", out)
        self.assertNotIn("section 'NHẮC LẠI' không có", out)

    def test_bad_values_are_errors(self):
        s = {**BASE, "phan": "bai-tap", "beats": [beat(1, "TỰ LÀM", [line("Thử tự làm.", tuLam=40)])]}
        out = run(s)
        self.assertIn("phan 'bai-tap' không hợp lệ", out)
        self.assertIn("tuLam 40", out)

    def test_tu_lam_counts_in_estimate(self):
        short = {**BASE, "phan": "luyen-tap", "beats": [beat(1, "TỰ LÀM", [line("Thử tự làm trước khi xem đáp án.")])]}
        long = {**BASE, "phan": "luyen-tap", "beats": [beat(1, "TỰ LÀM", [line("Thử tự làm trước khi xem đáp án.", tuLam=12)])]}
        est = lambda out: next(l for l in out.splitlines() if "ước tính" in l).rsplit(" ", 1)[1]
        to_s = lambda t: int(t.split(":")[0]) * 60 + int(t.split(":")[1])
        self.assertGreaterEqual(to_s(est(run(long))) - to_s(est(run(short))), 11)


if __name__ == "__main__":
    unittest.main()
