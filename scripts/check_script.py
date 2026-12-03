"""Kiểm script.json theo các luật máy kiểm được (skill viet-kich-ban › Bước 3).

Dùng:
    python scripts/check_script.py <slug>
    python scripts/check_script.py src/videos/<slug>/script.json
    python scripts/check_script.py --goi <mon>     (người bảo trì: gói môn có tự dùng từ mình cấm không)

Luật chung theo sáu phép thử P0–P5 (skill viet-kich-ban › mục 0). Phần riêng từng môn đọc từ .agents/mon/<mon>.json
(bảng thuật ngữ chốt, ngưỡng "thayLuat") và thẻ bài học references/<môn>/lop-<lớp>/**/bai-<NN>-*.md.
LỖI: phải sửa trước khi sang B2/B3 (thoát mã 1). Lỗi có [mã] ở cuối được bỏ qua khi người dùng đã duyệt
ngoại lệ ("ngoaiLeDaDuyet" trong script.json).
CẢNH BÁO: luật style — sửa, hoặc ghi lý do giữ trong báo cáo.
CẦN NGHE THỬ: dòng B2 phải gửi người dùng nghe trước khi tạo cả bài.
Các luật cần đọc hiểu (không nhảy bước, đúng toán, nhịp hình…) vẫn kiểm bằng checklist trong skill.
"""

from __future__ import annotations

import json
import re
import unicodedata
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import song_ngu  # noqa: E402  (thẻ <en>…</en> trong speak — gói anh.md › mục 5)

ROOT = Path(__file__).resolve().parent.parent
MON_DIR = ROOT / ".agents" / "mon"
PHONETIC_DICT_PATH = ROOT / "scripts" / "phonetic_dict.json"

# Nạp từ điển phiên âm chuẩn
PHONETIC_DICT = {}
if PHONETIC_DICT_PATH.exists():
    try:
        PHONETIC_DICT = json.loads(PHONETIC_DICT_PATH.read_text(encoding="utf-8"))
    except Exception:
        pass

# Đề xuất giọng theo phân loại môn học
SUBJECT_VOICE_ROSTER = {
    "toan": ("nam - c Bình", "Môn Tự nhiên — giọng dứt khoát, logic"),
    "ly": ("nam - c Bình", "Môn Tự nhiên — giọng dứt khoát, khoa học"),
    "hoa": ("nam - c Bình", "Môn Tự nhiên — đọc tên chất theo cách gọi tiếng Việt, chữ ghi tên quốc tế"),
    "tin": ("nam - c Bình", "Môn Tự nhiên — tư duy thuật toán"),
    "su": ("nữ - c Nhi", "Môn Xã hội — truyền cảm, giàu cảm xúc"),
    "dia": ("nữ - c Nhi", "Môn Xã hội — biểu cảm, gần gũi"),
    "van": ("nữ - c Nhi", "Môn Xã hội — ngân vang, lắng đọng"),
    "ktpl": ("nữ - c Nhi", "Môn Xã hội — rõ ràng, đĩnh đạc"),
    "sinh": ("nam - c Bình", "Môn Tự nhiên — giọng dứt khoát, logic"),
    "anh": ("nữ - c Nhi", "giọng Việt thuyết minh; đoạn <en> tự dùng giọng Anh cùng giới (tts_config.json › englishVoice)"),
    "gtktpl": ("nữ - c Nhi", "Môn Xã hội — rõ ràng, đĩnh đạc (alias của ktpl)"),
    "tienganh": ("nữ - c Nhi", "giọng Việt thuyết minh; đoạn <en> tự dùng giọng Anh cùng giới (alias của anh)"),
}

# Ước lượng thời lượng (khớp src/components/timeline.ts và đo giọng Vivibe ≈ 20 ký tự/giây)
CHARS_PER_SEC = 20
INTRO, LEAD_IN, GAP_LINE, GAP_BEAT, TAIL, OUTRO = 1.6, 0.3, 0.25, 0.6, 1.0, 2.5
# Nhịp (khớp NHIP trong src/components/timeline.ts): (nghỉ giữa dòng, nghỉ giữa beat, lineGap tối đa).
# Nhịp 2 (28/11/2026, "đọc bị vội") là mặc định; video làm trước ngày này ghi "nhip": 1.
NHIP = {1: (GAP_LINE, GAP_BEAT, 0.5), 2: (0.45, 1.0, 0.8)}
LOOK_PAUSE_MAX = 1.0  # khoảng nhìn sau một thay đổi trên hình (viet-kich-ban › Không đọc vội); 29/11: 1–1,5 s ở 1/3 số dòng nghe quá chậm
# Đoạn liền hơi: số âm tiết giữa hai dấu câu. Đo 28/11/2026 trên 204 đoạn của 2 video (Lý, Sử) bằng scripts/nhip_doc.py:
# ≤ 7 âm tiết giọng không tự dừng lần nào; 8–15: 13%; ≥ 16: 35% — giọng tự chọn chỗ thở, có thể tách một cụm.
RUN_SYL_MAX = 15
TOTAL_MIN, TOTAL_MAX = 150, 240
CHARS_MIN, CHARS_MAX = 2700, 4300

SECTIONS = {
    "HIỆN TƯỢNG", "CÂU HỎI", "GỐC RỄ", "TRỰC GIÁC", "BẢN CHẤT", "ĐỊNH NGHĨA",
    "CÔNG THỨC", "VÍ DỤ", "TRONG ĐỀ THI", "BẪY THƯỜNG GẶP", "GIẢI ĐÁP", "TỔNG KẾT",
    # khung bài giảng (viet-kich-ban › Khung bài giảng): các đề mục hiện trên video thành thẻ mở phần
    "KHỞI ĐỘNG", "KIẾN THỨC", "MINH HOẠ", "THỰC TẾ", "KIỂM TRA NHANH", "NHẮC LẠI", "DẠNG BÀI", "VÍ DỤ MẪU",
    "TỰ LÀM", "LƯU Ý",
}
SAFE_ID = re.compile(r"^[a-z0-9_-]+$")
MATH = re.compile(r"\$[^$]*\$")
SPEAK_SYMBOLS = re.compile(r"[$\\^_{}=+/'√<>]")
PRONOUNS = re.compile(r"\b(bạn|các em|chúng ta|mình|tôi)\b", re.IGNORECASE)
# Văn nói, không văn viết (viet-kich-ban › speak, 17/11/2026): lời đọc là lời giảng, không phải nhãn slide đọc to.
WRITTEN_WORDS = re.compile(
    r"(?<![\wÀ-ỹ])(nhằm|do đó|bởi lẽ|đối với|được xem là|được coi là|hay nói cách khác|trội lên)(?![\wÀ-ỹ])",
    re.IGNORECASE,
)
# Chỗ ngắt hai cách đọc (viet-kich-ban › speak › Mỗi chỗ ngắt chỉ có một cách đọc, 27/11/2026): vế trước kết bằng chữ hay đứng
# trước vị ngữ ("đều", "cũng"…), vế sau mở bằng từ nối → TTS có thể gom "đều nên" thành cụm, ngắt lệch một chữ.
# Danh sách chỉ để tìm dòng nghi ngờ đưa đi nghe, không phải danh sách cấm.
BREAK_AMBIG = re.compile(
    r"(?<![\wÀ-ỹ])(đều|cũng|lại|vẫn|còn|mới|cứ|càng|chỉ|luôn|đã|sẽ|đang)\s*(?:,|\.\.\.|…)\s*"
    r"(nên|thì|mà|là|phải|cần|được|bị|không|chưa|có)(?![\wÀ-ỹ])",
    re.IGNORECASE,
)
NOMINAL_START = re.compile(r"(?:^|[.?!…]\s+)(Sự)\s+\S+")
# dòng ngắn khuôn "X (gọi) là Y" — 3 dòng liền nhau trong một beat nghe đều đều
# Văn: khuôn gọi tên ở cuối câu ("…, đó là tự sự.", "…, gọi là ẩn dụ.") lặp suốt video nghe như dán nhãn (van.md › mục 1 › Hành văn, ý 2)
NAMING_TAILS = {
    "đó là X": re.compile(r"[,.;]\s*(?:nên\s+|vậy\s+|thì\s+)?(?:đó|đây|ấy)\s+(?:chính\s+)?là\s+[^,.?!…]{1,30}[.!…]?\s*$", re.IGNORECASE),
    "gọi là X": re.compile(r"(?<![\wÀ-ỹ])gọi\s+(?:đó\s+|nó\s+)?là\s+[^,.?!…]{1,30}[.!…]?\s*$", re.IGNORECASE),
}
NAMING_MAX = 2
SAME_MOLD = re.compile(r"^[^,?]{0,60}(?<![\wÀ-ỹ])(gọi là|là)(?![\wÀ-ỹ])[^,?]{0,40}[.!]?$", re.IGNORECASE)
# "trăm m" làm đơn vị: "(trăm m)", "4 trăm m". Không bắt "một trăm mét" trong speak (đó là số 100).
FAKE_UNITS = re.compile(r"(?:\(\s*|\d\s*)(trăm|chục)\s*(m|mét|km|giây|s|phút)\b", re.IGNORECASE)
UNIT = r"(km/h|m/s²|m/s|km|cm|mm|kg|mg|ml|m|s|h|°C)"
UNIT_GLUED = re.compile(r"\d" + UNIT + r"(?![\wÀ-ỹ/])")
UNIT_IN_MATH = re.compile(r"\d\s*(?:\\[,;:!]|~)?\s*" + UNIT + r"(?![A-Za-z])")
# chữ cái Latin đứng riêng (trừ "y" — từ tiếng Việt) hoặc phiên âm ký hiệu kiểu "ích-không" → nên có caption + nghe thử
PHONETIC = re.compile(r"(?<![\wÀ-ỹ-])[a-xzA-XZ](?![\wÀ-ỹ-])|[\wÀ-ỹ]+-(không|n|một|hai)\b|đen-ta|lô-ga|lốc nê", re.IGNORECASE)
CLOSERS = ("Vậy", "Nói gọn", "Đó là lý do", "Tóm lại", "Nói cách khác")
# dấu hiệu một dòng `show` gói nhiều thay đổi
MULTI_CHANGE = re.compile(r"\b(rồi|sau đó|tiếp theo|đồng thời|cùng lúc)\b|;|\+|→.*→")

# Ký hiệu / Công thức Hóa học thô cấm xuất hiện trong speak
RAW_CHEM = re.compile(r"\b(CH3COOH|C2H5OH|CH3COOC2H5|H2SO4|HCl|HNO3|NaOH|KOH|Fe2O3|FeO|Fe3O4|Al2O3|NaCl|CaCO3|CO2|SO2|CH4|C2H6|C2H4|C2H2|C6H6)\b", re.IGNORECASE)
# Chữ viết tắt môn Sử/Địa/Khoa học cần phiên âm có gạch nối
RAW_ABBR = re.compile(r"\b(ASEAN|NATO|UNESCO|WTO|DNA|RNA|APEC|TCN|SCN)\b")

# --- Tiếng Anh trong lời đọc (gói anh.md › mục 5) ---
ENGLISH_SUBJECTS = {"anh", "tienganh"}
# Âm tiết tiếng Việt không dấu: phụ âm đầu + vần + phụ âm cuối hợp lệ. Từ Latin không khớp (play, she, is, happy)
# gần như chắc là tiếng Anh. Từ trông giống tiếng Việt (be, the, it) bắt bằng danh sách riêng.
VI_SYLLABLE = re.compile(r"^(ngh|ng|nh|ch|gh|gi|kh|ph|qu|th|tr|[bcdghklmnprstvx])?[aeiouy]{1,3}(ng|nh|ch|[cmnpt])?$")
EN_LOOKALIKE = {"be", "the", "it", "he", "we", "are", "was", "were", "has", "have", "had", "did", "does", "will",
                "would", "could", "should", "must", "of", "if", "or", "by", "my", "your", "his", "her", "its", "our",
                "their", "this", "that", "these", "those", "am", "is", "an", "in", "on", "at", "up", "out"}
LATIN_WORD = re.compile(r"(?<![\wÀ-ỹ'’-])[A-Za-z]+(?:['’][A-Za-z]+)?(?![\wÀ-ỹ'’-])")


def english_words(text: str) -> list[str]:
    """Từ có vẻ là tiếng Anh trong một đoạn lời Việt (không tính chữ cái đứng riêng, đã có PHONETIC lo)."""
    out = []
    for w in LATIN_WORD.findall(text):
        low = w.lower()
        if len(low) < 2:
            continue
        if low in EN_LOOKALIKE or "'" in low or "’" in low or not VI_SYLLABLE.match(low):
            out.append(w)
    return out


# --- Hóa: tên chất (gói hoa.md › 2.2, 5) — speak đọc tên tiếng Việt, chữ trên hình/phụ đề ghi tên quốc tế ---
def chem_names() -> list[dict]:
    """[{quocTe, doc, moHo}] từ phonetic_dict.json › hoa › ten_chat (tên dài trước để 'sodium chloride' thắng 'sodium')."""
    table = (PHONETIC_DICT.get("hoa") or {}).get("ten_chat") or {}
    rows = [{"quocTe": k, **v} for k, v in table.items() if not k.startswith("_")]
    return sorted(rows, key=lambda r: -len(r["quocTe"]))


def chem_issues(where: str, speak: str, caption: str, errors: list[str], warns: list[str], listen: list[str]) -> None:
    names = chem_names()
    low_speak, low_cap = norm_vi(speak), norm_vi(caption)
    taken: list[tuple[int, int]] = []

    def find(phrase: str, hay: str, skip: list[str] | None = None):
        spans = [m.span() for e in (skip or []) for m in re.finditer(vi_pattern(e), hay)]
        for m in re.finditer(W_ + vi_pattern(phrase) + _W, hay):
            if not any(a <= m.start() < b for a, b in taken + spans):
                yield m

    said = False
    for r in names:
        for m in ([] if r.get("quocTeLaTuViet") else find(r["quocTe"], low_speak)):
            taken.append(m.span())
            errors.append(f"{where}: speak đọc tên quốc tế '{r['quocTe']}' — lời đọc dùng tên tiếng Việt '{r['doc']}', "
                          f"giữ '{r['quocTe']}' trên hình và caption (hoa.md › mục 5) [doc-ten-chat]")
        for m in find(r["doc"], low_speak, r.get("ngoaiLe")):
            taken.append(m.span())
            said = True
            if re.search(W_ + vi_pattern(r["quocTe"]) + _W, low_cap):
                continue
            msg = (f"{where}: speak đọc '{r['doc']}' nhưng caption không ghi tên quốc tế '{r['quocTe']}' — "
                   f"phụ đề phải hiện '{r['quocTe']}' (hoa.md › mục 5)")
            if r.get("moHo"):
                warns.append(msg + " — bỏ qua nếu '" + r["doc"] + "' ở đây không phải tên chất")
            else:
                errors.append(msg + " [ten-chat-phu-de]")
    for old in ((PHONETIC_DICT.get("hoa") or {}).get("doc_cu_kieu_anh") or []):
        if re.search(W_ + vi_pattern(old) + _W, low_speak):
            warns.append(f"{where}: speak có '{old}' (phiên âm kiểu tiếng Anh) — đọc tên tiếng Việt quen như 'natri', 'kali' (hoa.md › mục 5)")
    if said:
        listen.append(f"{where} (tên chất đọc tiếng Việt): {speak}")


# --- Bảng thuật ngữ chốt + ngưỡng của gói môn (file máy đọc .agents/mon/<mon>.json) ---
# Phép thử P4 "một khái niệm một tên" (skill viet-kich-ban › mục 0). Cách viết file: .agents/mon/_mau.md › File máy đọc.
W_ = r"(?<![\wÀ-ỹ])"
_W = r"(?![\wÀ-ỹ])"
TERM_FIELDS = ("title", "keyword", "text", "caption", "speak")
_ACCENT = {"oá": "óa", "oà": "òa", "oả": "ỏa", "oã": "õa", "oạ": "ọa", "uý": "úy", "uỳ": "ùy", "uỷ": "ủy", "uỹ": "ũy", "uỵ": "ụy"}

# Ngưỡng mặc định (tầng 2 — gói môn được thay trong "thayLuat"; luật tầng 1 không có khóa ở đây nên không tắt được)
DEFAULTS = {
    "canhToiDa": 3, "hienTuongToiDaGiay": 20, "giaiDapGiay": [15, 30], "beatToiDaGiay": 40,
    "tongGiay": [TOTAL_MIN, TOTAL_MAX], "kyTu": [CHARS_MIN, CHARS_MAX],
}
# video bài học dạy đủ một bài SGK, không tự cắt mục của thẻ → trần 6:00 (Guo 2014: người xem dừng ở ~6 phút dù video dài bao nhiêu)
# 6:00 ≈ 360 s − ~37 s intro/outro + nghỉ ≈ 323 s audio × 20 ký tự/giây ≈ 6500 ký tự
DEFAULTS_BY_LOAI = {"bai-hoc": {"canhToiDa": 5, "tongGiay": [150, 360], "kyTu": [2700, 6500]}}
LOAI = ("bai-hoc", "hien-tuong")
# Video bài giảng (viet-kich-ban › Khung bài giảng): một bài SGK thành chuỗi video theo tiết học.
# "bai-giang" = khởi động → hình thành kiến thức → minh hoạ, thực tế → kiểm tra nhanh → tổng kết;
# "luyen-tap" = nhắc lại → từng dạng (nhận dạng, phương pháp, ví dụ mẫu, tự làm) → tổng kết; "tron-bai" = bài nhỏ, gộp cả hai.
# Trần 6:30: người xem video học tập giữ chân tới khoảng 6 phút (Guo, Kim, Rubin 2014), nên tách thay vì làm một video 10 phút.
PHAN = ("bai-giang", "luyen-tap", "tron-bai")
DEFAULTS_BY_PHAN = {
    "bai-giang": {"canhToiDa": 6, "tongGiay": [240, 390], "kyTu": [3300, 5600], "beatToiDaGiay": 45},
    "luyen-tap": {"canhToiDa": 8, "tongGiay": [240, 390], "kyTu": [2800, 5200], "beatToiDaGiay": 45},
    "tron-bai": {"canhToiDa": 8, "tongGiay": [300, 480], "kyTu": [4200, 6800], "beatToiDaGiay": 45},
}
# đề mục phải có, theo số phần (đếm theo đoạn liền nhau cùng section, không đếm beat)
PHAN_CAN = {
    "bai-giang": [("KHỞI ĐỘNG", 1), ("KIẾN THỨC", 1), ("MINH HOẠ", 1), ("KIỂM TRA NHANH", 1), ("TỔNG KẾT", 1)],
    "luyen-tap": [("NHẮC LẠI", 1), ("DẠNG BÀI", 2), ("VÍ DỤ MẪU", 2), ("TỰ LÀM", 2), ("TỔNG KẾT", 1)],
    "tron-bai": [("KHỞI ĐỘNG", 1), ("KIẾN THỨC", 1), ("MINH HOẠ", 1), ("DẠNG BÀI", 1), ("VÍ DỤ MẪU", 1), ("TỰ LÀM", 1), ("TỔNG KẾT", 1)],
}
# đề mục có chữ tài liệu (lời giải, khung phương pháp, sơ đồ): text được dài hơn nhãn thường
DOC_SECTIONS = {"KIẾN THỨC", "VÍ DỤ MẪU", "TỰ LÀM", "KIỂM TRA NHANH", "NHẮC LẠI", "DẠNG BÀI", "TỔNG KẾT", "LƯU Ý"}
KHOI_DONG_TOI_DA = 50  # giây, cả phần KHỞI ĐỘNG
TU_LAM_MIN, TU_LAM_MAX = 5, 15  # giây đếm ngược cho học sinh tự làm (dòng "tuLam")
# video bài học được mở bằng hiện tượng, câu đề thi hoặc cách hiểu sai (viet-kich-ban › Video bài học)
HOOK_SECTIONS_BAI_HOC = {"HIỆN TƯỢNG", "CÂU HỎI", "TRONG ĐỀ THI", "BẪY THƯỜNG GẶP", "GỐC RỄ"}
EXAM_SECTIONS = {"TRONG ĐỀ THI", "BẪY THƯỜNG GẶP", "LƯU Ý"}
# P3: lời so sánh → hình phải cho thấy đúng chỗ giống/khác (danh sách để soát stills, không tính lỗi)
COMPARE = re.compile(
    W_ + r"(giống|khác nhau|khác hẳn|khác với|mạnh hơn|yếu hơn|nhanh hơn|chậm hơn|lớn hơn|nhỏ hơn|nhiều hơn|ít hơn"
    r"|cao hơn|thấp hơn|tương tự|so với|cùng kiểu)" + _W,
    re.IGNORECASE,
)
MAX_WAIVERS = 2
# môn có ngữ liệu nguyên văn trong references/<môn>/ để đối chiếu câu trích (van.md › mục 2)
QUOTE_REF_SUBJECTS = {"van"}
# Hình/số tượng trưng: không nhãn "mô hình", lời đọc không giải thích "đây là mô hình" (viet-kich-ban › Hình và số tượng trưng,
# người dùng chốt 10/11/2026). Cần ghi chú thì nhãn nhỏ "Số liệu minh họa" / "Ảnh minh họa" ghi trong visual.
MODEL_LABEL = re.compile(r"mô hình\s+(giản lược|minh ho[ạa]|đơn giản)|không phải số liệu thật|^\s*mô hình\s*(:|$)|mô hình\s*[,:]?\s*không phải", re.IGNORECASE)
MODEL_SPEAK = re.compile(r"(đây là|chỉ là|dùng) (một )?mô hình|tình huống giả định|không phải số liệu (thật|của)|để dễ hình dung", re.IGNORECASE)
MODEL_HINT = "bỏ nhãn; số dễ tưởng là thật thì nhãn nhỏ 'Số liệu minh họa' ghi trong visual (viet-kich-ban › Hình và số tượng trưng)"
# Nhãn được nhắc trong visual/show (chữ trong ngoặc kép/đơn): bắt nhãn "mô hình" ngay ở B1, trước khi dựng.
QUOTED = re.compile(r"[\"'“‘]([^\"'“”‘’]{1,60})[\"'”’]")
NOTE_OK = ("số liệu minh họa", "ảnh minh họa")


# câu đang BỎ nhãn ("không nhãn 'mô hình'", "nhãn 'mô hình' tắt") thì không phải thêm nhãn
NEG_BEFORE = re.compile(r"(không|bỏ|gỡ|cấm|tránh|xoá|xóa)[^.;,]{0,20}$", re.IGNORECASE)
NEG_AFTER = re.compile(r"^\s*(tắt|mờ đi|mờ hẳn|biến mất|được gỡ|bị gỡ|gỡ đi|bỏ đi)", re.IGNORECASE)


def label_issues(where: str, field: str, value: str, errors: list[str], warns: list[str]) -> None:
    for m in QUOTED.finditer(value or ""):
        q = m.group(1)
        if NEG_BEFORE.search(value[: m.start()]) or NEG_AFTER.search(value[m.end():]):
            continue
        if MODEL_LABEL.search(q):
            errors.append(f"{where}: {field} định ghi nhãn \"{q}\" — {MODEL_HINT} [mo-hinh]")
        elif re.search(r"minh ho[ạa]\s*$", q, re.IGNORECASE) and norm_vi(q.strip()) not in NOTE_OK:
            warns.append(f"{where}: {field} có nhãn nhỏ \"{q}\" — nhãn nhỏ chỉ dùng 'Số liệu minh họa' hoặc 'Ảnh minh họa' (viet-kich-ban › Hình và số tượng trưng)")



def norm_vi(t: str) -> str:
    """Chữ thường + đưa 'hoá'/'hóa' (hai kiểu bỏ dấu) về một dạng, để so cụm từ."""
    t = unicodedata.normalize("NFC", t).lower()
    for a, b in _ACCENT.items():
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t)


def vi_pattern(phrase: str) -> str:
    """Cụm chữ thường → regex: khoảng trắng co giãn, chấp nhận cả 'hoá'/'hóa', 'thuỷ'/'thủy'."""
    p = re.escape(norm_vi(phrase.strip()))
    p = p.replace(r"\ ", r"\s+")
    for a, b in _ACCENT.items():
        p = p.replace(b, f"(?:{a}|{b})")
    return p


def load_goi(subject: str) -> tuple[dict, list[str]]:
    """Đọc .agents/mon/<mon>.json; trả về (dữ liệu, các lỗi định dạng)."""
    f = MON_DIR / f"{subject}.json"
    if not f.exists():
        return {}, []
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return {}, [f"{f.relative_to(ROOT)} không phải JSON hợp lệ: {e}"]
    probs = []
    for k in (data.get("thayLuat") or {}):
        if k in LOAI or k in PHAN:
            for kk in data["thayLuat"][k]:
                if kk not in DEFAULTS:
                    probs.append(f"{f.name} › thayLuat.{k}: khóa '{kk}' không có (chỉ thay được: {', '.join(DEFAULTS)})")
        elif k not in DEFAULTS:
            probs.append(f"{f.name} › thayLuat: khóa '{k}' không có (chỉ thay được: {', '.join(DEFAULTS)})")
    rules = []
    for i, r in enumerate(data.get("thuatNgu") or []):
        if r.get("regex"):
            try:
                rx = re.compile(r["regex"], re.IGNORECASE)
            except re.error as e:
                probs.append(f"{f.name} › thuatNgu[{i}]: regex lỗi: {e}")
                continue
        elif r.get("khongDung"):
            rx = re.compile(W_ + "(" + "|".join(vi_pattern(w) for w in r["khongDung"]) + ")" + _W, re.IGNORECASE)
        else:
            probs.append(f"{f.name} › thuatNgu[{i}]: cần 'khongDung' hoặc 'regex'")
            continue
        if r.get("muc", "loi") not in ("loi", "canh-bao"):
            probs.append(f"{f.name} › thuatNgu[{i}]: muc phải là 'loi' hoặc 'canh-bao'")
        ex = [re.compile(vi_pattern(e), re.IGNORECASE) for e in r.get("ngoaiLe") or []]
        code = r.get("ma") or "thuat-ngu:" + (r.get("khongDung") or ["?"])[0].strip().lower().replace(" ", "-")
        rules.append({**r, "truong": r.get("truong") or data.get("truongMacDinh"), "_rx": rx, "_ex": ex, "_ma": code})
    data["_rules"] = rules
    return data, probs


def limits(goi: dict, loai: str | None, phan: str | None = None) -> dict:
    lim = dict(DEFAULTS)
    lim.update(DEFAULTS_BY_LOAI.get(loai or "", {}))
    tl = goi.get("thayLuat") or {}
    lim.update({k: v for k, v in tl.items() if k in DEFAULTS})
    lim.update({k: v for k, v in (tl.get(loai or "") or {}).items() if k in DEFAULTS})
    if phan:  # khung bài giảng đứng sau ngưỡng chung của gói; gói thay riêng cho phần thì ghi thayLuat.<phan>
        lim.update(DEFAULTS_BY_PHAN[phan])
        lim.update({k: v for k, v in (tl.get(phan) or {}).items() if k in DEFAULTS})
    return lim


def runs(secs: list[str | None], name: str) -> int:
    """Số đoạn liền nhau mang section `name` (một phần nhiều beat tính là một)."""
    return sum(1 for i, x in enumerate(secs) if x == name and (i == 0 or secs[i - 1] != name))


def term_hits(rules: list[dict], field: str, value: str):
    """Mỗi luật báo tối đa một lần cho một trường: (luật, chữ trúng)."""
    if not value:
        return
    plain = MATH.sub(" ", value)
    for r in rules:
        if r.get("truong") and field not in r["truong"]:
            continue
        spans = [m.span() for e in r["_ex"] for m in e.finditer(plain)]
        for m in r["_rx"].finditer(plain):
            a, b = m.span(1) if r.get("khongDung") else m.span(0)
            if any(s <= a and b <= e for s, e in spans):
                continue
            yield r, m.group(1) if r.get("khongDung") else m.group(0)
            break


def check_terms(rules: list[dict], where: str, field: str, value: str, errors: list[str], warns: list[str]) -> None:
    for r, hit in term_hits(rules, field, value):
        tpl = r.get("thongBao") or "{noi}: {truong} dùng '{tu}' — thuật ngữ chốt của môn: {dung}"
        msg = tpl.format(noi=where, truong=field, tu=hit, dung=r.get("dung", "")) + f" [{r['_ma']}]"
        (errors if r.get("muc", "loi") == "loi" else warns).append(msg)


# --- Hóa: chỉ những gì gắn với font/mhchem (gói hoa.md › 6.9) — thuật ngữ đã ở .agents/mon/hoa.json ---
HOA_SUPERSCRIPT = re.compile(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]")


# --- Thẻ bài học (references/_mau-the-bai-hoc.md) — phép thử P0 "đúng và đủ nội dung đã duyệt" ---
def subject_has_cards(subject: str) -> bool:
    base = ROOT / "references" / subject
    return base.exists() and any("## Từ khóa kiểm tra" in f.read_text(encoding="utf-8") for f in base.rglob("bai-*.md"))


def lesson_card(subject: str, s: dict) -> tuple[Path | None, list[tuple[str, str, list[str]]]]:
    """Thẻ = file references/<môn>/lop-<lop>/**/bai-<NN>-*.md có mục '## Từ khóa kiểm tra'. Trả về (thẻ, các mục)."""
    m = re.search(r"Bài\s*(\d+)", str(s.get("bai", "")))
    lop = s.get("lop")
    if not m or not lop:
        return None, []
    base = ROOT / "references" / subject / f"lop-{lop}"
    hits = sorted(base.rglob(f"bai-{int(m.group(1)):02d}-*.md")) if base.exists() else []
    cards = [h for h in hits if "## Từ khóa kiểm tra" in h.read_text(encoding="utf-8")]
    if not cards:
        return None, []
    card = cards[0]
    items: list[tuple[str, str, list[str]]] = []
    section = card.read_text(encoding="utf-8").split("## Từ khóa kiểm tra", 1)[1]
    for line in section.splitlines():
        mm = re.match(r"\s*-\s*([KTD]\d+)\s+([^:]+):\s*(.+)", line)
        if mm:
            items.append((mm.group(1), mm.group(2).strip(), [a.strip() for a in mm.group(3).split("|") if a.strip()]))
    return card, items


def card_traps(card: Path) -> list[str]:
    """Mã bẫy thi T1, T2… trong mục '## 2. Bẫy thi' của thẻ."""
    txt = card.read_text(encoding="utf-8")
    m = re.search(r"^##\s*2\.\s*Bẫy thi(.*?)(?=^##\s)", txt, re.S | re.M)
    return re.findall(r"^\s*[-|]\s*\**(T\d+)\b", m.group(1), re.M) if m else []


# --- D2: gói môn tự soát theo chính bảng thuật ngữ của nó (py scripts/check_script.py --goi <mon>) ---
GOI_COLS = re.compile(r"speak|lời đọc|trên hình|đúng|^dùng", re.IGNORECASE)


def check_goi(subject: str) -> list[str]:
    goi, probs = load_goi(subject)
    md = MON_DIR / f"{subject}.md"
    if not md.exists():
        return probs + [f"không có {md.relative_to(ROOT)}"]
    rules = goi.get("_rules") or []
    out = list(probs)
    header: list[str] | None = None
    in_code = False
    for n, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
        st = line.strip()
        if st.startswith("```"):
            in_code = not in_code
            continue
        cells: list[tuple[str, str]] = []
        if in_code:
            pairs = re.findall(r'"(\w+)":\s*"((?:[^"\\]|\\.)*)"', st)
            if any(k in TERM_FIELDS for k, _ in pairs):  # ví dụ JSON: kiểm từng trường theo đúng tên của nó
                cells = [(k, v) for k, v in pairs if k in TERM_FIELDS]
            else:
                cells = [("khối code", re.sub(r"\S*/\S*", " ", st))]  # bỏ đường dẫn file
        elif st.startswith("|"):
            row = [c.strip() for c in st.strip("|").split("|")]
            if header is None:
                header = row
                continue
            if all(re.fullmatch(r":?-+:?", c) for c in row if c):
                continue
            cells = [(h, c) for h, c in zip(header, row) if GOI_COLS.search(h.strip("*` ")) and "không" not in h.lower()]
        else:
            header = None
        for col, val in cells:
            field = "speak" if re.search(r"speak|lời đọc", col, re.IGNORECASE) else "text"
            for r, hit in term_hits(rules, field, val):
                before = norm_vi(val[: max(0, norm_vi(val).find(norm_vi(hit)))][-30:])
                if re.search(r"không|cấm|tránh|sai", before):
                    continue  # câu đang cấm chính từ đó ("Không bao giờ 'nhóm 1'")
                out.append(f"{md.name} dòng {n}, cột '{col}': có '{hit}' — bảng thuật ngữ chốt của chính gói ghi {r.get('dung', '')} [{r['_ma']}]")
    return out


def tokens_in(phrase: str, speak: str) -> bool:
    """Cụm có nằm nguyên văn trong lời đọc không (tách từ như scripts/align_words.py)."""
    strip = re.compile(r"^[\"'“”‘’(\[]+|[\"'“”‘’)\],.:;?!…]+$")
    tok = lambda s: [w for w in (strip.sub("", r).lower() for r in s.replace("...", "…").split()) if w]
    p, t = tok(phrase), tok(speak)
    return bool(p) and any(t[i:i + len(p)] == p for i in range(len(t) - len(p) + 1))


def words(s: str) -> list[str]:
    """Từ của một chuỗi, mỗi cụm $...$ tính một từ."""
    return MATH.sub(" M ", s).split()


def visible_len(text: str) -> int:
    """Độ dài chữ nhìn thấy: bỏ $ và lệnh LaTeX."""
    def strip(m: re.Match) -> str:
        inner = m.group(0)[1:-1]
        inner = re.sub(r"\\[a-zA-Z]+", "", inner)
        return re.sub(r"[{}^_\\$]", "", inner)
    return len(MATH.sub(strip, text))


def is_pure_math(text: str) -> bool:
    t = text.strip()
    return bool(t) and MATH.fullmatch(t) is not None


def breaks(speak: str) -> int:
    s = speak.strip().replace("...", "…")
    s = re.sub(r"[.?!…]+$", "", s)
    return len(re.findall(r"[,.:;?!…]", s))


QTOK_STRIP = re.compile(r"[^\wÀ-ỹ]+")


def quote_tokens(t: str) -> list[str]:
    """Chữ của một câu (bỏ dấu câu, hoa/thường, $...$) để so lời đọc với nguyên văn."""
    t = norm_vi(MATH.sub(" ", t or ""))
    return [w for w in QTOK_STRIP.sub(" ", t).split() if w]


def in_order(sub: list[str], seq: list[str]) -> int:
    """Số chữ của `sub` gặp lại theo đúng thứ tự trong `seq`."""
    i = n = 0
    for w in sub:
        j = i
        while j < len(seq) and seq[j] != w:
            j += 1
        if j < len(seq):
            n += 1
            i = j + 1
    return n


def contiguous(sub: list[str], seq: list[str]) -> bool:
    return bool(sub) and any(seq[i:i + len(sub)] == sub for i in range(len(seq) - len(sub) + 1))


_REF_CORPUS: dict[str, str] = {}


def ref_corpus(subject: str) -> str:
    """Toàn bộ chữ trong references/<môn>/ (ngữ liệu đã có) để đối chiếu câu trích."""
    if subject not in _REF_CORPUS:
        d = ROOT / "references" / subject
        parts = [f.read_text(encoding="utf-8", errors="ignore") for f in d.rglob("*") if f.suffix in (".md", ".txt")] if d.exists() else []
        _REF_CORPUS[subject] = " ".join(quote_tokens(" ".join(parts)))
    return _REF_CORPUS[subject]


def verse_breaks(speak: str) -> tuple[int, list[int], list[str]]:
    """(số chữ, vị trí các dấu câu bên trong câu tính theo số chữ đứng trước, các chữ) — để so với nhipTho."""
    words, cut, n = [], [], 0
    raw = speak.replace("...", "…").split()
    for i, w in enumerate(raw):
        core = QTOK_STRIP.sub("", w)
        if not core:
            continue
        n += max(1, len([x for x in w.split("-") if QTOK_STRIP.sub("", x)]))
        words.append(re.sub(r"[,.:;?!…]+$", "", w))
        if i < len(raw) - 1 and re.search(r"[,.:;?!…]$", w):
            cut.append(n)
    return n, cut, words


def verse_hint(words: list[str], sizes: list[int]) -> str:
    """Câu đọc theo nhịp, dấu phẩy ở đúng chỗ ngắt (gợi ý sửa speak)."""
    out, k, acc = [], 0, 0
    for w in words:
        out.append(w)
        acc += max(1, len([x for x in w.split("-") if x]))
        if k < len(sizes) - 1 and acc == sum(sizes[: k + 1]):
            out[-1] += ","
            k += 1
    return " ".join(out)


def long_runs(speak: str) -> list[tuple[int, str]]:
    """Các đoạn liền hơi (không dấu câu) dài hơn RUN_SYL_MAX âm tiết: (số âm tiết, đoạn)."""
    out = []
    for part in re.split(r"[,.:;?!…]+", speak.replace("...", "…")):
        ws = [w for w in part.split() if QTOK_STRIP.sub("", w)]
        syl = sum(max(1, len([x for x in w.split("-") if x])) for w in ws)
        if syl > RUN_SYL_MAX:
            out.append((syl, " ".join(ws)))
    return out


def load(arg: str) -> tuple[Path, dict]:
    p = Path(arg)
    if not p.suffix:
        p = ROOT / "src" / "videos" / arg / "script.json"
    if not p.exists():
        sys.exit(f"Không thấy {p}")
    try:
        return p, json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"LỖI: {p} không phải JSON hợp lệ: {e}")


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--goi":
        if len(sys.argv) < 3:
            sys.exit("Dùng: python scripts/check_script.py --goi <mon>")
        probs = check_goi(sys.argv[2])
        print(f"Gói {sys.argv[2]}: {len(probs)} chỗ cần soát (gói tự mâu thuẫn với bảng thuật ngữ / thayLuat lạ)")
        for p in probs:
            print(f"  - {p}")
        return 1 if probs else 0
    path, s = load(sys.argv[1])
    errors: list[str] = []
    warns: list[str] = []
    listen: list[str] = []
    compare: list[str] = []
    approved: list[str] = []

    slug = s.get("slug", "")
    if not SAFE_ID.match(slug):
        errors.append(f"slug '{slug}' chỉ được chữ thường, số, '-', '_'")
    if not s.get("title"):
        errors.append("thiếu title")
    subject = s.get("subject")
    if subject is None:
        warns.append("thiếu 'subject' (mặc định toan)")
        subject = "toan"
    if not (MON_DIR / f"{subject}.md").exists():
        errors.append(f"không có gói môn {MON_DIR.relative_to(ROOT)}/{subject}.md — tạo từ _mau.md cùng người dùng")
    if s.get("lop") is None or not s.get("chuong") or not s.get("bai"):
        warns.append("thiếu lop/chuong/bai (theo SGK) → video render vào out/_lam-viec/ thay vì thư mục bài")
    loai = s.get("loai")
    if loai is not None and loai not in LOAI:
        errors.append(f"loai '{loai}' không hợp lệ — chỉ 'bai-hoc' hoặc 'hien-tuong' (viet-kich-ban › Loại video)")
        loai = None
    phan = s.get("phan")
    if phan is not None and phan not in PHAN:
        errors.append(f"phan '{phan}' không hợp lệ — chỉ {', '.join(PHAN)} (viet-kich-ban › Khung bài giảng)")
        phan = None
    if phan and loai != "bai-hoc":
        errors.append('"phan" chỉ dùng cho video bài học ("loai": "bai-hoc")')
        phan = None
    if loai == "bai-hoc" and not phan:
        warns.append('video bài học chưa ghi "phan" (bai-giang | luyen-tap | tron-bai) — đang soát theo khung cũ; '
                     'video mới theo viet-kich-ban › Khung bài giảng')
    goi, goi_probs = load_goi(subject)
    errors += [f"gói môn: {p}" for p in goi_probs]
    lim = limits(goi, loai, phan)

    # Gợi ý voice theo môn học
    rec_voice = SUBJECT_VOICE_ROSTER.get(subject)
    voice_hint = f"Môn '{subject}' — Đề xuất giọng: '{rec_voice[0]}' ({rec_voice[1]})" if rec_voice else ""

    beats = s.get("beats") or []
    if not beats:
        errors.append("không có beat nào")
        beats = []
    # định dạng mới (23/10/2026): scene ở beat, show/at ở từng dòng
    v2 = any("show" in l for b in beats for l in (b.get("lines") or []))
    if beats and not v2:
        warns.append("kịch bản định dạng cũ: chưa có scene/show/at (bỏ qua nếu là video cũ)")
    scenes: list[int] = []

    total_chars = 0
    naming: dict[str, list[str]] = {k: [] for k in NAMING_TAILS}
    nhip = 1 if s.get("nhip") == 1 else 2
    if s.get("nhip") not in (None, 1, 2):
        errors.append(f"nhip '{s.get('nhip')}' không hợp lệ — bỏ trống (nhịp 2) hoặc 1 (video cũ)")
    gap_line, gap_beat, gap_max = NHIP[nhip]
    yeu_cau = s.get("yeuCau").strip() if isinstance(s.get("yeuCau"), str) else ""
    frame_notes: list[str] = []  # cảnh báo khung mặc định: khi có yeuCau thì chỉ để tham khảo
    long_lines: list[str] = []  # dòng có đoạn liền hơi > RUN_SYL_MAX âm tiết
    total_sec = INTRO + LEAD_IN + TAIL + OUTRO + gap_beat * max(len(beats) - 1, 0)
    beat_secs: list[tuple[str, str, float]] = []

    for bi, b in enumerate(beats):
        bid = b.get("id", f"#{bi + 1}")
        where = bid
        if not SAFE_ID.match(str(bid)):
            errors.append(f"{where}: id chỉ được chữ thường, số, '-', '_'")
        elif bid != f"b{bi + 1:02d}":
            warns.append(f"{where}: id nên là b{bi + 1:02d} (liên tục; đổi id thì phải tạo lại audio)")
        for field in ("section", "keyword", "visual"):
            if field == "keyword" and b.get(field) == "":
                continue
            if not b.get(field):
                errors.append(f"{where}: thiếu {field}")
        sec = b.get("section", "")
        if sec and sec not in SECTIONS:
            errors.append(f"{where}: section '{sec}' không có trong danh sách nhãn")
        kw = b.get("keyword", "")
        if MODEL_LABEL.search(MATH.sub(" ", kw)):
            errors.append(f"{where}: keyword là nhãn \"mô hình\" ('{kw}') — {MODEL_HINT} [mo-hinh]")
        if len(words(kw)) > 6:
            warns.append(f"{where}: keyword {len(words(kw))} từ (> 6): {kw}")
        if "speed" in b:
            warns.append(f"{where}: có 'speed' — làm chậm bằng chia nhỏ dòng, không đặt speed")
        gap = b.get("lineGap", gap_line)
        if gap > gap_max:
            warns.append(f"{where}: lineGap {gap} > {gap_max:g} (nhịp {nhip})")
        visual = b.get("visual", "")
        if visual and not re.match(r"\s*(CẢNH|Giữ CẢNH|Quay lại)", visual):
            warns.append(f"{where}: visual nên mở bằng 'CẢNH n — …' hoặc 'Giữ CẢNH n.'")
        if v2:
            sc = b.get("scene")
            if not isinstance(sc, int):
                errors.append(f"{where}: thiếu scene (số cảnh, khớp 'CẢNH n' trong visual)")
            else:
                scenes.append(sc)
                m = re.search(r"CẢNH\s*(\d+)", visual)
                if m and int(m.group(1)) != sc:
                    warns.append(f"{where}: scene {sc} nhưng visual ghi CẢNH {m.group(1)}")
        label_issues(where, "visual", visual, errors, warns)
        if FAKE_UNITS.search(visual):
            errors.append(f"{where}: visual dùng đơn vị tự chế ('{FAKE_UNITS.search(visual).group(0)}')")

        lines = b.get("lines") or []
        if not lines:
            errors.append(f"{where}: không có dòng nào")
            continue
        if len(lines) > 8:
            warns.append(f"{where}: {len(lines)} dòng (> 8) — cân nhắc tách beat")
        dots = 0
        bsec = 0.0
        mold_run: list[str] = []
        for li, line in enumerate(lines):
            w = f"{bid}-l{li + 1:02d}"
            text = line.get("text")
            raw_speak = (line.get("speak") or "").strip()
            speak = song_ngu.plain(raw_speak).strip()
            segs = song_ngu.segments(raw_speak)
            vi_speak = " ".join(t for lang, t in segs if lang == "vi")
            en_parts = [t for lang, t in segs if lang == "en"]
            if text is None:
                errors.append(f"{w}: thiếu trường text (để \"\" nếu không có chữ)")
                text = ""
            if not speak:
                errors.append(f"{w}: thiếu speak")
                continue
            # --- chữ của người khác đọc nguyên văn (P0; viet-kich-ban › Câu trích đọc nguyên văn) ---
            verbatim = line.get("docNguyenVan") is True
            q_src = line.get("quoteSource").strip() if isinstance(line.get("quoteSource"), str) else ""
            tq, sq = quote_tokens(text), quote_tokens(speak)
            if verbatim:
                if not q_src:
                    errors.append(f"{w}: docNguyenVan mà thiếu quoteSource (tác giả, tác phẩm, nguồn đã đối chiếu) [nguyen-van]")
                if not tq:
                    errors.append(f"{w}: docNguyenVan mà text trống — câu trích hiện trên hình ở text, speak đọc đúng chữ đó [nguyen-van]")
                elif tq != sq:
                    extra = [x for x in sq if x not in tq]
                    miss = [x for x in tq if x not in sq]
                    detail = (f" thêm '{' '.join(extra)}'" if extra else "") + (f" thiếu '{' '.join(miss)}'" if miss else "")
                    errors.append(f"{w}: dòng đọc nguyên văn mà chữ của speak khác text{detail or ' (thứ tự chữ)'} — chữ của tác giả không thêm, "
                                  f"bớt, đổi chữ nào; chỉ được chỉnh dấu câu để ngắt nhịp; lời dẫn ('Và', 'Còn', 'nhưng'…) đặt ở dòng trước/sau [nguyen-van]")
                elif subject in QUOTE_REF_SUBJECTS and ref_corpus(subject) and " ".join(tq) not in ref_corpus(subject):
                    warns.append(f"{w}: chưa thấy câu trích trong references/{subject}/ — đối chiếu nguồn, báo người dùng đối chiếu SGK ở bước duyệt: {text}")
                # --- thơ đọc theo nhịp, không theo dấu câu bản in (van.md › mục 5) ---
                nsyl, cuts, vwords = verse_breaks(speak)
                nt = line.get("nhipTho")
                if nt is not None:
                    try:
                        sizes = [int(x) for x in str(nt).split("/")]
                    except ValueError:
                        sizes = []
                    if not sizes or any(x <= 0 for x in sizes):
                        errors.append(f"{w}: nhipTho '{nt}' phải có dạng '4/3' [tho:nhip]")
                    elif sum(sizes) != nsyl:
                        errors.append(f"{w}: nhipTho '{nt}' cộng lại {sum(sizes)} chữ, câu thơ có {nsyl} chữ [tho:nhip]")
                    else:
                        want = [sum(sizes[: k + 1]) for k in range(len(sizes) - 1)]
                        tail = re.search(r"[,.;?!…]*$", speak.strip()).group(0)
                        if cuts != want:
                            errors.append(f"{w}: speak ngắt ở chữ {cuts or 'không chỗ nào'} nhưng nhịp {nt} ngắt ở chữ {want} — thơ đọc theo nhịp, "
                                          f"không theo dấu câu bản in: speak nên là '{verse_hint(vwords, sizes)}{tail}' (text vẫn giữ dấu câu gốc) [tho:nhip]")
                elif subject == "van" and 5 <= nsyl <= 8:
                    odd = " — dấu phẩy đang tách lẻ chữ đầu câu" if cuts and cuts[0] == 1 else ""
                    warns.append(f"{w}: dòng đọc nguyên văn {nsyl} chữ — nếu là câu thơ, ghi \"nhipTho\" (vd. thất ngôn '4/3') và đặt dấu phẩy "
                                 f"của speak đúng chỗ ngắt nhịp{odd} (van.md › mục 5) [tho:nhip-thieu]")
            elif q_src and len(tq) >= 4 and sq != tq:
                if contiguous(tq, sq):
                    extra = [x for x in sq if x not in tq]
                    if len(sq) - len(tq) <= 3:
                        warns.append(f"{w}: speak là câu trích kèm chữ thêm '{' '.join(extra)}' — chữ của tác giả đọc nguyên văn: tách lời dẫn ra dòng khác "
                                     f"và ghi \"docNguyenVan\": true ở dòng trích [nguyen-van:chen-chu]: {speak}")
                elif in_order(tq, sq) >= 0.7 * len(tq):
                    warns.append(f"{w}: speak gần giống câu trích ở text mà lệch chữ — đọc nguyên văn thì ghi \"docNguyenVan\": true và để speak đúng từng chữ; "
                                 f"đang bình thì nói bằng lời mình, đừng sửa nửa chừng câu của tác giả [nguyen-van:lech-chu]: {speak}")
            sw = [] if verbatim else warns  # luật lời giảng không áp cho chữ của tác giả

            # --- speak ---
            for p_ in song_ngu.problems(raw_speak):
                errors.append(f"{w}: {p_} (gói anh.md › mục 5)")
            sym = SPEAK_SYMBOLS.search(vi_speak + " " + " ".join(t.replace("'", "").replace("’", "") for t in en_parts))
            if sym:
                errors.append(f"{w}: speak còn ký hiệu '{sym.group(0)}' — viết bằng chữ")
            if en_parts:
                listen.append(f"{w} (ghép giọng Anh–Việt — nghe từ Anh đọc đúng, chỗ đổi giọng không gãy): {raw_speak}")
                for short in song_ngu.short_en_parts(raw_speak):
                    warns.append(f"{w}: đoạn Anh rất ngắn '{short}' dễ bật hơi, nhấn căng và lệch âm sắc khi đổi giọng — "
                                 "ưu tiên đọc một câu tự nhiên chứa từ cần học; chỉ đọc lẻ khi thật sự dạy phát âm và đã nghe duyệt (gói anh.md › mục 5.2)")
                if subject not in ENGLISH_SUBJECTS:
                    warns.append(f"{w}: <en> dùng ngoài môn Anh — chỉ khi thật sự đọc nguyên văn tiếng Anh")
            if subject in ENGLISH_SUBJECTS:
                loose = english_words(vi_speak)
                if loose:
                    errors.append(f"{w}: từ tiếng Anh {', '.join(dict.fromkeys(loose))} trong speak chưa bọc <en>…</en> — giọng Việt sẽ đọc sai "
                                  f"(vd. 'be' thành 'bê') (gói anh.md › mục 5) [en-chua-boc]")
                shown = [x for x in english_words(MATH.sub(" ", text or "")) if x.lower() not in {"s", "v", "o"}]
                said_en = " ".join(en_parts).lower()
                if len(shown) >= 2 and not any(x.lower() in said_en for x in shown):
                    warns.append(f"{w}: text có tiếng Anh '{text}' mà speak không đọc nguyên văn từ nào — đừng dịch câu mẫu sang tiếng Việt; "
                                 f"đọc nó trong <en>…</en> rồi mới giảng (gói anh.md › mục 5)")
            if FAKE_UNITS.search(text):
                errors.append(f"{w}: đơn vị tự chế ('{FAKE_UNITS.search(text).group(0)}') — dùng đơn vị có thật hoặc số trơn")
            dots += speak.count("...")
            nb = breaks(speak)
            if nb > 2:
                sw.append(f"{w}: {nb} chỗ ngắt giữa dòng (≤ 2, nên 1): {speak}")
            for sent in re.split(r"[.?!…]+", speak.replace("...", "…")):
                if len(sent.split()) > 20:
                    sw.append(f"{w}: câu {len(sent.split())} từ (> 20): {sent.strip()}")
            if re.search(r"\?\s*(Và|Mà|Còn)\b", speak):
                sw.append(f"{w}: mở câu bằng Và/Mà/Còn ngay sau câu hỏi")
            m = PRONOUNS.search(speak)
            if m:
                sw.append(f"{w}: xưng hô '{m.group(0)}' — giọng trung tính")
            # --- văn nói, không văn viết (viet-kich-ban › speak › Văn nói) ---
            if ":" in vi_speak:
                sw.append(f"{w}: speak có dấu ':' — tai chỉ nghe một chỗ dừng, hai vế rời nhau; nói bằng từ "
                             f"('…, gọi là X', 'người ta gọi đó là X', '… thì …') hoặc '...' nếu là báo trước rồi nhấn [van-noi:hai-cham]: {speak}")
            mw = WRITTEN_WORDS.search(vi_speak)
            if mw:
                sw.append(f"{w}: từ văn viết '{mw.group(1)}' — đổi sang lời giảng (để, nên, vì, với, là, tức là…) [van-noi:tu-van-viet]: {speak}")
            mn = NOMINAL_START.search(vi_speak)
            if mn:
                sw.append(f"{w}: câu mở bằng danh từ hoá '{mn.group(0).strip()}' — nói bằng động từ/tính từ "
                             f"('Các phân tử bám chặt lấy nhau…') [van-noi:danh-tu-hoa]: {speak}")
            if subject == "van":
                for k, rx in NAMING_TAILS.items():
                    if rx.search(vi_speak):
                        naming[k].append(w)
            mb = BREAK_AMBIG.search(vi_speak)
            if mb:
                sw.append(f"{w}: chỗ ngắt '{mb.group(0)}' có hai cách đọc — giọng có thể gom '{mb.group(1)} {mb.group(2)}' thành một cụm, ngắt lệch một chữ; "
                             f"đưa từ nối lên đầu câu ('Vì …, …'), đổi chữ cuối vế, hoặc tách câu (viet-kich-ban › Mỗi chỗ ngắt chỉ có một cách đọc) [ngat:hai-cach]: {speak}")
                if not verbatim:
                    listen.append(f"{w} (chỗ ngắt hai cách đọc '{mb.group(0)}' — giọng ngắt đúng dấu phẩy hay lệch một chữ?): {speak}")
            if not verbatim and long_runs(vi_speak):
                long_lines.append(f"{w} ({max(x for x, _ in long_runs(vi_speak))})")
            if SAME_MOLD.match(vi_speak) and len(vi_speak.split()) <= 12:
                mold_run.append(w)
                if len(mold_run) == 3:
                    sw.append(f"{mold_run[0]}…{w}: 3+ dòng liền cùng khuôn 'X (gọi) là Y' — nghe đều đều; đi theo cặp thuận–ngược, "
                                 f"đổi cách nói từng câu (viet-kich-ban › Chống đều đều) [van-noi:cung-khuon]")
            else:
                mold_run = []

            # --- Kiểm tra phiên âm Toán học bắt buộc ---
            hit_vec = re.search(r"\b(vectơ|véc tơ|véc-tơ)\s+[A-Z]\s+[A-Z]\b", vi_speak)
            if hit_vec:
                errors.append(f"{w}: vectơ tên ghép viết rời ('{hit_vec.group(0)}') — Vivibe sẽ đọc sai kiểu tiếng Anh ('O me'); phải viết gạch nối phiên âm như 'véc-tơ ô-mờ', 'véc-tơ a-mờ'")
            hit_j = re.search(r"\b(vectơ|véc tơ|véc-tơ)\s+gi\b|\b(vectơ|véc tơ|véc-tơ)\s+j\b", speak, re.IGNORECASE)
            if hit_j:
                errors.append(f"{w}: vectơ đơn vị j viết là '{hit_j.group(0)}' — Vivibe đọc thành 'giây'; phải viết là 'véc-tơ di'")
            hit_prime = re.search(r"\b[A-Za-z]\s+phẩy\b|\b[A-Za-z]'\b", vi_speak)
            if hit_prime:
                errors.append(f"{w}: ký hiệu phẩy viết là '{hit_prime.group(0)}' — Vivibe đọc sai ('êm phẩy'); phải viết phiên âm như 'mờ-phẩy', 'a-phẩy'")
            hit_end_point = re.search(r"\bđiểm\s+[A-Z][.?!]", speak)
            if hit_end_point:
                sw.append(f"{w}: điểm đứng cuối câu ('{hit_end_point.group(0)}') — Vivibe dễ nuốt âm; nên viết phiên âm như 'điểm mờ.'")

            # --- Kiểm tra Hóa học & Công thức phân tử / cấu tạo (GDPT 2018) ---
            hit_chem = RAW_CHEM.search(vi_speak)
            if hit_chem:
                errors.append(f"{w}: speak chứa công thức hóa học thô ('{hit_chem.group(0)}') — Vivibe sẽ đọc vẹt từng chữ; phải viết phiên âm tên chất (xem scripts/phonetic_dict.json)")

            # Tên chất: đọc tên tiếng Việt, phụ đề ghi tên quốc tế (hoa.md › mục 5)
            if subject == "hoa":
                chem_issues(w, speak, line.get("caption") or "", errors, warns, listen)

            # --- Kiểm tra chữ viết tắt Lịch sử/Địa lý/Khoa học ---
            hit_abbr = RAW_ABBR.search(vi_speak)
            if hit_abbr:
                errors.append(f"{w}: chữ viết tắt '{hit_abbr.group(0)}' trong speak — phải viết phiên âm gạch nối (vd. 'A-xê-an', 'Na-tô') để AI không đọc đánh vần")

            # --- Kiểm tra tên danh nhân nước ngoài môn Sử/Địa ---
            if PHONETIC_DICT and "su_dia" in PHONETIC_DICT:
                names_map = PHONETIC_DICT["su_dia"].get("names", {})
                for nm, info in names_map.items():
                    if re.search(rf"\b{re.escape(nm)}\b", speak, re.IGNORECASE):
                        sw.append(f"{w}: tên nước ngoài '{nm}' — nên viết phiên âm SGK '{info['speak']}' trong speak")
                        listen.append(f"{w} (tên riêng nước ngoài): {speak}")

            for k in ("text", "caption"):
                if MODEL_LABEL.search(MATH.sub(" ", line.get(k) or "")):
                    errors.append(f"{w}: {k} là nhãn \"mô hình\" ('{line.get(k)}') — {MODEL_HINT} [mo-hinh]")
            mm_ = MODEL_SPEAK.search(speak)
            if mm_:
                sw.append(f"{w}: speak giải thích hình/số tượng trưng ('{mm_.group(0)}') — người xem tự hiểu, bỏ câu này: {speak}")

            mc = COMPARE.search(speak)
            if mc:
                compare.append(f"{w} ('{mc.group(1)}'): {speak}  ← show: {line.get('show') or '—'}")

            if PHONETIC.search(vi_speak):
                listen.append(f"{w} (đọc ký hiệu): {speak}")
                if not line.get("caption"):
                    warns.append(f"{w}: speak có phiên âm ký hiệu ('{PHONETIC.search(vi_speak).group(0)}') — thêm caption")

            pause = line.get("pauseAfter")
            if pause is not None:
                if pause > 2:
                    warns.append(f"{w}: pauseAfter {pause} > 2 s")
                show_ = (line.get("show") or "").strip()
                if verbatim:
                    pass  # khoảng lặng sau câu trích (van.md › mục 0, mục 1 › Hành văn, ý 4)
                elif "?" in speak:
                    listen.append(f"{w} (câu hỏi đoán — giọng lên cuối câu?): {speak}")
                elif subject == "van" and q_src:
                    pass  # Văn: dòng bình khi câu gốc còn trên hình (video trước 28/11 chưa có docNguyenVan)
                elif not show_ or re.match(r"(giữ nguyên|không đổi)\b", show_, re.IGNORECASE):
                    warns.append(f"{w}: pauseAfter khi hình giữ nguyên — khoảng nghỉ dùng sau câu hỏi đoán, câu trích, "
                                 f"hoặc làm khoảng nhìn cho một thay đổi trên hình (viet-kich-ban › Không đọc vội)")
                elif pause > LOOK_PAUSE_MAX:
                    warns.append(f"{w}: khoảng nhìn {pause} s (≤ {LOOK_PAUSE_MAX:g} s)")

            # --- show / at (định dạng mới) ---
            if v2:
                show = (line.get("show") or "").strip()
                label_issues(w, "show", show, errors, warns)
                if not show:
                    errors.append(f"{w}: thiếu show (thay đổi trên hình ở dòng này; không đổi thì ghi 'giữ nguyên')")
                elif MULTI_CHANGE.search(re.sub(r"\([^)]*\)|\[[^\]]*\]", "", show)):
                    hit = MULTI_CHANGE.search(re.sub(r"\([^)]*\)|\[[^\]]*\]", "", show)).group(0)
                    warns.append(f"{w}: show có vẻ nhiều hơn một thay đổi ('{hit}'): {show}")
                if text and not (line.get("at") or "").strip():
                    errors.append(f"{w}: có text nhưng thiếu at (chữ gắn vào vật nào)")
                if text and re.match(r"(giữ nguyên|không đổi)\b", show, re.IGNORECASE):
                    warns.append(f"{w}: hình giữ nguyên mà thêm text — chữ đang thay hình (P3: che chữ vẫn phải hiểu). Cho hình đổi ở show, hoặc để text \"\": {text}")
            cue = (line.get("cue") or "").strip()
            if cue:
                if not tokens_in(cue, speak):
                    errors.append(f"{w}: cue '{cue}' không có trong speak (phải là cụm nguyên văn của lời đọc)")
                if not line.get("show"):
                    warns.append(f"{w}: có cue nhưng không có show (cue là lúc thay đổi trên hình vào)")

            # --- text ---
            quote_source = line.get("quoteSource")
            quoted_text = isinstance(quote_source, str) and bool(quote_source.strip())
            if text:
                if '\t' in text or '\x0b' in text or '\x0c' in text:
                    errors.append(f"{w}: text chứa ký tự điều khiển ẩn (tab/vtab) do gõ thiếu escape lệnh LaTeX (ví dụ '\\to' thành '\\t' + 'o') — sửa thành '\\\\to' hoặc dùng ký tự Unicode '→': {repr(text)}")
                if re.search(r'\$\s*o\s*\$', text):
                    errors.append(f"{w}: text có lỗi rụng lệnh LaTeX '$ o$' — sửa thành ký tự Unicode '→' hoặc '\\\\to': {text}")
                if subject in ('su', 'dia', 'van', 'ktpl', 'gtktpl') and re.search(r'\$\\to\$|\$\\rightarrow\$', text):
                    warns.append(f"{w}: môn xã hội nên dùng trực tiếp ký tự Unicode '→' thay vì LaTeX '$\\to$' để typography mượt mà: {text}")
                text_max = 80 if phan and sec in DOC_SECTIONS else 40  # chữ tài liệu của bài giảng (viet-kich-ban › Giọng và chữ)
                if not is_pure_math(text) and visible_len(text) > text_max:
                    warns.append(f"{w}: text dài {visible_len(text)} ký tự (≤ ~{text_max - 5}): {text}")
                if text.rstrip().endswith(".") and not quoted_text:
                    warns.append(f"{w}: text là ghi chú, không dấu chấm cuối: {text}")
                outside = MATH.sub(" ", text)
                if UNIT_GLUED.search(outside):
                    warns.append(f"{w}: thiếu khoảng trắng giữa số và đơn vị: {text}")
                for chunk in MATH.findall(text):
                    if UNIT_IN_MATH.search(chunk) and "\\text" not in chunk:
                        warns.append(f"{w}: đơn vị nằm trong $...$ — đặt ngoài: {text}")
                        break
                if "→" in text and re.search(r"bài sau|tức là", text):
                    warns.append(f"{w}: mũi tên → chỉ dùng đúng nghĩa (suy ra, dồn về): {text}")
                if text.strip() == speak.strip() and not quoted_text and not en_parts:
                    warns.append(f"{w}: text chép nguyên speak")

            tu_lam = line.get("tuLam") or 0
            if tu_lam:
                if not isinstance(tu_lam, (int, float)) or not TU_LAM_MIN <= tu_lam <= TU_LAM_MAX:
                    errors.append(f"{w}: tuLam {tu_lam} — số giây học sinh tự làm, {TU_LAM_MIN}–{TU_LAM_MAX} (viet-kich-ban › Tự làm thử)")
                    tu_lam = 0
                elif sec != "TỰ LÀM":
                    warns.append(f"{w}: tuLam chỉ dùng trong beat TỰ LÀM (đề hiện đủ rồi mới đếm ngược)")
                if pause:
                    warns.append(f"{w}: có cả tuLam và pauseAfter — video chỉ dùng tuLam, bỏ pauseAfter")
                    pause = 0

            chars = len(speak)
            total_chars += chars
            bsec += chars / CHARS_PER_SEC + (tu_lam or pause or 0) + (gap if li > 0 else 0)
            bsec += sum(song_ngu.gap_after(t) for _, t in segs[:-1])  # nghỉ ở chỗ đổi giọng

        if dots > 1:
            warns.append(f"{bid}: '...' dùng {dots} lần (≤ 1 mỗi beat)")
        if (lines[-1].get("text") or "").strip() and kw:
            warns.append(f"{bid}: dòng cuối có text trong khi keyword hiện cùng lúc — để text \"\"")
        beat_secs.append((bid, sec, bsec))
        total_sec += bsec

    # --- P4 thuật ngữ chốt: mọi môn có .agents/mon/<mon>.json ---
    rules = goi.get("_rules") or []
    if rules:
        def fields_of(where: str, pairs: list[tuple[str, str]]) -> None:
            for field, value in pairs:
                check_terms(rules, where, field, value, errors, warns)
                if subject == "hoa" and field != "speak" and HOA_SUPERSCRIPT.search(value or ""):
                    errors.append(f"{where}: {field} dùng ký tự mũ Unicode ('{HOA_SUPERSCRIPT.search(value).group(0)}') — font không có glyph, hiện vỡ. Viết $\\ce{{Cu^2+}}$ (hoa.md › 6.9)")
        fields_of("title", [("title", s.get("title", ""))])
        for bi, b in enumerate(beats):
            bid = b.get("id", f"#{bi + 1}")
            fields_of(bid, [("keyword", b.get("keyword", ""))])
            for li, line in enumerate(b.get("lines") or []):
                # chữ của tác giả (docNguyenVan) không bị bảng thuật ngữ/cụm sáo bắt sửa
                fs = ("caption",) if line.get("docNguyenVan") is True else ("text", "caption", "speak")
                fields_of(f"{bid}-l{li + 1:02d}", [(f, line.get(f) or "") for f in fs])

    # --- Hóa: mhchem (gói hoa.md › 6.9) ---
    if subject == "hoa":
        # \ce cần extension mhchem: nạp khi import bất kỳ thứ gì từ components/chemistry
        raw = json.dumps(s, ensure_ascii=False)
        tsx = "".join(f.read_text(encoding="utf-8") for f in path.parent.glob("*.tsx"))
        if "\\ce{" in raw and tsx and "components/chemistry" not in tsx:
            errors.append("script dùng \\ce{...} nhưng video chưa import gì từ components/chemistry → \\ce hiện thành chữ lỗi đỏ (hoa.md › 6.9)")

    # --- P0 độ phủ theo thẻ bài học (mọi môn; viet-kich-ban › Bảng nội dung, references/_mau-the-bai-hoc.md) ---
    card, items = lesson_card(subject, s)
    if card is None:
        if loai == "bai-hoc" or (loai is None and subject_has_cards(subject)):
            warns.append(
                f"chưa có thẻ bài học cho '{s.get('bai', '?')}' (references/{subject}/lop-<lop>/bai-<NN>-*.md có mục '## Từ khóa kiểm tra') — "
                f"soạn theo references/_mau-the-bai-hoc.md, ghi 'chờ duyệt', cho người dùng duyệt trước khi làm Bảng nội dung"
            )
    else:
        corpus_parts = [s.get("title", "")]
        for b in beats:
            corpus_parts.append(b.get("keyword", ""))
            for line in b.get("lines") or []:
                corpus_parts += [line.get(k) or "" for k in ("text", "caption", "speak")]
        corpus = norm_vi(" ".join(corpus_parts))
        skipped = {norm_vi(x) for x in s.get("boQuaDaDuyet", [])}
        covered = {norm_vi(k): v for k, v in (s.get("daPhuDaDuyet") or {}).items()}
        for kid, name, alts in items:
            # từ khóa viết bằng LaTeX/ký hiệu không bao giờ khớp lời đọc → lỗi của THẺ, không phải của kịch bản
            bad = [a for a in alts if "\\" in a or "$" in a]
            if bad:
                errors.append(
                    f"thẻ {card.name}: từ khóa {kid} '{' | '.join(bad)}' là LaTeX/ký hiệu — không bao giờ khớp lời đọc. "
                    f"Sửa THẺ thành cụm lời thường (references/_mau-the-bai-hoc.md); KHÔNG ghi boQuaDaDuyet hay ngoaiLeDaDuyet để né"
                )
                alts = [a for a in alts if a not in bad]
                if not alts:
                    continue
            keys = (norm_vi(kid), norm_vi(f"{kid} {name}"))
            if any(k in skipped for k in keys):
                continue
            if (phan == "bai-giang" and kid.startswith("D")) or (phan == "luyen-tap" and kid.startswith("K")):
                continue  # mục này thuộc video kia của chuỗi bài giảng
            hit = next((covered[k] for k in keys if k in covered), None)
            if hit is not None:
                approved.append(f"{kid} {name}: đã duyệt là có, nói bằng cách khác — {hit}")
                continue
            if not any(norm_vi(a) in corpus for a in alts):
                msg = (
                    f"thiếu kiến thức của thẻ bài học {card.name}: {kid} {name} (kịch bản cần có một trong: {' | '.join(alts)}). "
                    f"CHỈ KHI người dùng đã duyệt: bỏ mục → thêm \"{kid} {name}\" (hoặc \"{kid}\") vào \"boQuaDaDuyet\"; "
                    f"đã có nhưng nói bằng lời khác → \"daPhuDaDuyet\": {{\"{kid}\": \"beat nào, nói thế nào\"}}"
                )
                # chuỗi bài giảng: bẫy có thể nằm ở video kia của cùng bài → chỉ cảnh báo
                soft = loai == "hien-tuong" or (phan in ("bai-giang", "luyen-tap") and kid.startswith("T"))
                (warns if soft else errors).append(msg)
        if loai == "bai-hoc" and phan not in ("bai-giang", "luyen-tap"):
            traps = [t for t in card_traps(card) if norm_vi(t) not in skipped]
            n_exam = sum(1 for b in beats if b.get("section") in EXAM_SECTIONS)
            if traps and n_exam < len(traps):
                warns.append(
                    f"thẻ có {len(traps)} bẫy thi ({', '.join(traps)}) mà chỉ {n_exam} beat TRONG ĐỀ THI/BẪY THƯỜNG GẶP — "
                    f"bẫy nào gộp vào beat khác thì phải có hình riêng thấy rõ sai/đúng (P3), ghi ở Bảng nội dung"
                )

    # --- video bài học: tiêu đề chứa tên bài (viet-kich-ban › Video bài học) ---
    if loai == "bai-hoc" and s.get("bai"):
        ten_bai = re.sub(r"^\s*Bài\s*\d+\s*[.:]\s*", "", s["bai"])
        if ten_bai and norm_vi(ten_bai) not in norm_vi(s.get("title", "")):
            warns.append(f"video bài học: title nên chứa tên bài '{ten_bai}' (hook chỉ là cửa vào, không thay chủ đề)")

    # --- lối thoát: ngoại lệ người dùng đã duyệt (viet-kich-ban › mục 0, Lối thoát) ---
    waivers = {norm_vi(k): v for k, v in (s.get("ngoaiLeDaDuyet") or {}).items()}
    if waivers:
        kept = []
        for e in errors:
            mm = re.search(r"\[([^\]]+)\]$", e)
            loc = e.split(":", 1)[0]
            key = next((k for k in (norm_vi(f"{loc} {mm.group(1)}"), norm_vi(mm.group(1))) if k in waivers), None) if mm else None
            if key is not None:
                approved.append(f"{e} — ngoại lệ đã duyệt: {waivers[key]}")
            else:
                kept.append(e)
        errors = kept
        if len(waivers) > MAX_WAIVERS:
            warns.append(f"{len(waivers)} ngoại lệ đã duyệt (> {MAX_WAIVERS}) — luật có thể đang sai: báo người bảo trì sửa luật thay vì duyệt tiếp")

    if long_lines:
        warns.append(f"{len(long_lines)} dòng có đoạn liền hơi ≥ {RUN_SYL_MAX + 1} âm tiết không dấu câu: {', '.join(long_lines)} — đoạn dài như vậy "
                     f"khoảng 1/3 lần giọng tự chọn chỗ thở. Dòng dồn hai ý thì tách dòng; còn lại để `nhip_doc.py` soát sau B2 (viet-kich-ban › Không đọc vội) [nhip:lien-hoi]")
    for k, ws in naming.items():
        if len(ws) > NAMING_MAX:
            warns.append(f"khuôn gọi tên '…, {k}' dùng {len(ws)} lần ({', '.join(ws)}; ≤ {NAMING_MAX}) — nghe như dán nhãn; để nhãn MarginNote gọi tên, "
                         f"lời nói việc câu văn làm (van.md › mục 1 › Hành văn, ý 2) [van:khuon-goi-ten]")

    # --- cấu trúc cả bài (ngưỡng: tầng 2, gói môn thay được trong thayLuat) ---
    if len(set(scenes)) > lim["canhToiDa"]:
        warns.append(f"{len(set(scenes))} cảnh (nên ≤ {lim['canhToiDa']}): {sorted(set(scenes))}")
    if beats:
        first = beats[0].get("section")
        # khung mặc định (tầng 2): có yeuCau của người dùng thì chỉ in để tham khảo, không tính cảnh báo
        fw = frame_notes if yeu_cau else warns
        secs = [b.get("section") for b in beats]
        if phan:
            mo = "NHẮC LẠI" if phan == "luyen-tap" else "KHỞI ĐỘNG"
            if first != mo:
                fw.append(f"beat đầu là {first} — khung bài giảng ({phan}) mở bằng {mo}")
            for name, n in PHAN_CAN[phan]:
                if runs(secs, name) < n:
                    fw.append(f"khung bài giảng ({phan}) cần ≥ {n} phần {name}, đang có {runs(secs, name)}")
            if secs[-1] != "TỔNG KẾT":
                fw.append(f"beat cuối là {secs[-1]} — khung bài giảng kết bằng TỔNG KẾT")
            if phan == "luyen-tap" and "THỰC TẾ" in secs:
                fw.append("THỰC TẾ thuộc video bài giảng; luyện tập dùng bài thuần kiến thức và đề thi")
            # cặp ví dụ – tự làm (van Gog 2011): mỗi dạng có ví dụ mẫu thì có bài tự làm trước khi sang dạng sau
            groups: list[list[str | None]] = []
            for i, x in enumerate(secs):
                if x == "DẠNG BÀI" and (i == 0 or secs[i - 1] != "DẠNG BÀI"):
                    groups.append([])
                elif groups:
                    groups[-1].append(x)
            for n, g in enumerate(groups, 1):
                if "VÍ DỤ MẪU" in g and "TỰ LÀM" not in g:
                    fw.append(f"dạng {n} có VÍ DỤ MẪU mà chưa có TỰ LÀM — mỗi ví dụ mẫu đi cặp với một bài tự làm cùng dạng")
            kd = sum(t for _, sc_, t in beat_secs if sc_ == "KHỞI ĐỘNG")
            if kd > KHOI_DONG_TOI_DA:
                warns.append(f"phần KHỞI ĐỘNG ước tính {kd:.0f} s (≤ {KHOI_DONG_TOI_DA} s)")
        elif loai == "bai-hoc" and first not in HOOK_SECTIONS_BAI_HOC:
            fw.append(f"beat đầu là {first} — khung mặc định mở bằng hiện tượng, câu đề thi hoặc cách hiểu sai")
        elif loai != "bai-hoc" and first != "HIỆN TƯỢNG":
            fw.append("beat đầu không phải HIỆN TƯỢNG (khung mặc định)")
        if not phan and not any(b.get("section") == "GIẢI ĐÁP" for b in beats):
            fw.append("không có beat GIẢI ĐÁP (khung mặc định)")
        last = (beats[-1].get("lines") or [{}])[-1].get("speak", "").strip()
        if last:
            if "?" in last:
                fw.append(f"dòng cuối video là câu hỏi — khung mặc định kết bằng câu kết luận: {last}")
            if len(last.split()) > 15:
                fw.append(f"dòng cuối video {len(last.split())} từ (≤ ~15): {last}")
            if not last.replace("...", "").lstrip().startswith(CLOSERS):
                fw.append(f"dòng cuối video nên mở bằng từ khép lại ({', '.join(CLOSERS)}): {last}")
    g0, g1 = lim["giaiDapGiay"]
    for bid, sec, bsec in beat_secs:
        if bsec > lim["beatToiDaGiay"]:
            warns.append(f"{bid}: ước tính {bsec:.0f} s (> {lim['beatToiDaGiay']} s) — tách beat")
        if sec == "HIỆN TƯỢNG" and bsec > lim["hienTuongToiDaGiay"]:
            warns.append(f"{bid}: HIỆN TƯỢNG ước tính {bsec:.0f} s (≤ {lim['hienTuongToiDaGiay']} s)")
        if sec == "GIẢI ĐÁP" and not g0 <= bsec <= g1:
            warns.append(f"{bid}: GIẢI ĐÁP ước tính {bsec:.0f} s ({g0}–{g1} s)")
    c0, c1 = lim["kyTu"]
    t0, t1 = lim["tongGiay"]
    split_hint = (" — video bài học: không tự cắt mục của thẻ/bẫy thi; đề xuất tách video cho người dùng chọn"
                  " (bài giảng: tách thành hai video bài giảng, hoặc chuyển bớt dạng sang video luyện tập)") if loai == "bai-hoc" else ""
    if not c0 <= total_chars <= c1:
        warns.append(f"tổng {total_chars} ký tự speak (nên {c0}–{c1})" + (split_hint if total_chars > c1 else ""))
    if not t0 <= total_sec <= t1:
        warns.append(
            f"thời lượng ước tính {total_sec // 60:.0f}:{total_sec % 60:02.0f} (nên {t0 // 60}:{t0 % 60:02d}–{t1 // 60}:{t1 % 60:02d})"
            + (split_hint if total_sec > t1 else "")
        )

    # --- in kết quả ---
    rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
    n_lines = sum(len(b.get("lines") or []) for b in beats)
    print(f"{rel}: {len(beats)} beat, {n_lines} dòng, {total_chars} ký tự speak, ước tính {total_sec // 60:.0f}:{total_sec % 60:02.0f}")
    loai_txt = loai or '(chưa ghi "loai" — coi là hiện tượng; video bài học ghi "loai": "bai-hoc")'
    card_txt = f" · thẻ bài học: {card.relative_to(ROOT)}" if card else ""
    phan_txt = f" · phần: {phan}" if phan else ""
    print(f"Loại video: {loai_txt}{phan_txt}{card_txt}")
    if voice_hint:
        print(f"👉 Gợi ý Voice: {voice_hint}")
    print(f"Nhịp {nhip}: nghỉ {gap_line:g} s giữa dòng, {gap_beat:g} s giữa beat")
    if yeu_cau:
        print(f"Yêu cầu của người dùng (đứng trên khung mặc định): {yeu_cau}")
    if rules:
        n_goi = len(check_goi(subject))
        if n_goi:
            print(f"ℹ Gói {subject} có {n_goi} chỗ tự mâu thuẫn với bảng thuật ngữ của nó — người bảo trì chạy: py scripts/check_script.py --goi {subject}")

    for title, items in (
        ("LỖI", errors), ("CẢNH BÁO", warns), ("CẦN NGHE THỬ", listen),
        ("CẦN SOÁT HÌNH — lời so sánh (P3: stills không tiếng, che chữ, phải thấy đúng chỗ giống/khác)", compare),
        ("ĐÃ DUYỆT (không tính lỗi)", approved),
        ("KHUNG MẶC ĐỊNH — chỉ tham khảo, yêu cầu của người dùng đứng trên (không tính cảnh báo)", frame_notes),
    ):
        if items:
            print(f"\n{title} ({len(items)})")
            for it in items:
                print(f"  - {it}")
    print(f"\n{len(errors)} lỗi, {len(warns)} cảnh báo.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
