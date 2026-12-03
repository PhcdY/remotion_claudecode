# Thẻ bài học — <Môn> <lớp>, Bài <NN>. <Tên bài đúng như SGK>

> Mẫu chung cho mọi môn. Chép thành `references/<môn>/lop-<lớp>/bai-<NN>-<ten-khong-dau>.md` (được đặt trong `tap-1/`, `tap-2/`).
> `NN` hai chữ số, khớp `"bai": "Bài <số>. …"` trong `script.json`. Thẻ mẫu đã dùng thật: `references/hoa/lop-10/bai-13-phan-ung-oxi-hoa-khu.md`.
> **Trạng thái: chờ duyệt** — agent soạn thẻ ghi dòng này; người dùng/CTV môn duyệt xong thì đổi thành "đã duyệt <ngày>, <ai>".
> Cách dùng: skill `viet-kich-ban` › Thẻ bài học, Bảng nội dung. Agent KHÔNG tự bỏ mục nào; muốn bỏ hay tách video thì nêu ở Bảng nội dung cho người dùng duyệt.

**Kiểu bài**: <khai-niem | chat-doi-tuong | qua-trinh | vung-to-chuc | tac-pham | ky-nang | thuc-hanh | on-tap> (skill `viet-kich-ban` › Khung bài giảng › Kiểu bài)

## 1. Kiến thức lõi (video bài giảng phải có đủ)
| # | Mục | Nội dung chuẩn (theo SGK, ký hiệu chuẩn SGK) |
|---|---|---|
| K1 | <tên ngắn> | <định nghĩa / quy tắc / định luật, viết đúng như SGK> |
| K2 | … | … |

## 2. Bẫy thi (mỗi bẫy cần hình riêng cho thấy cách sai và cách đúng — phép thử P3)
| # | Bẫy | Cách nghĩ sai thường gặp | Đúng |
|---|---|---|---|
| T1 | <tên ngắn> | <học sinh hay nghĩ gì> | <đúng là gì, câu nhớ nếu có> |
| T2 | … | … | … |

(Ngoại lệ hiếm gặp, chỉ nêu khi người dùng duyệt: …)

## 3. Ví dụ đã kiểm số (dùng nguyên, không tự đổi)
| Loại | Ví dụ | Kết quả | Phép kiểm |
|---|---|---|---|
| <trường hợp 1> | … | … | <phép tính kiểm lại, ghi đủ> |

Mỗi trường hợp của một quy tắc nên có ít nhất một ví dụ (để dựng "nhiều ví dụ khác loại đặt cạnh nhau").

## 4. Khởi động và liên hệ thực tế gợi ý
- Khởi động: <câu hỏi gợi mở / tình huống / câu đề thi có hình cụ thể> — kiến thức cũ cần nhắc: <…>
- Thực tế (20–30 s): <ứng dụng đời thực đúng thật, có nguồn> — không có thì ghi "không có, bỏ phần thực tế".

## 5. Chuỗi video gợi ý (người dùng chọn)
- Bài giảng "<tên bài>": K1–K… + T… ; ước tính …
- Luyện tập "<tên bài> — Luyện tập": D1–D… + T… ; ước tính …
- (bài nhỏ) Trọn bài: K… + D1–D2. (bài to) Bài giảng phần 1: K1–K…; phần 2: K…–K…

## 6. Dạng bài (video luyện tập — mỗi dạng có số đã kiểm)
| # | Dạng (mức) | Nhận dạng: đề cho gì, hỏi gì | Phương pháp (≤ 4 bước) | Ví dụ mẫu + đáp số | Bài tự làm cùng dạng + đáp số | Hình thức đề | Phép kiểm |
|---|---|---|---|---|---|---|---|
| D1 | <tên> (cơ bản) | … | 1. … 2. … 3. … | … | … | nhiều lựa chọn / đúng-sai / trả lời ngắn | <phép tính kiểm> |
| D2 | <tên> (vận dụng) | … | … | … | … | … | … |
| D3 | <tên> (nâng cao, tuỳ bài) | … | … | … | … | … | … |

Bài không có bài tập tính toán: dạng là kiểu câu hỏi đề thi (nhận biết, đúng/sai kèm giải thích, so sánh). Dưới 2 dạng có nghĩa → gợi ý video trọn bài.

## Từ khóa kiểm tra
<!-- check_script.py đọc mục này: mỗi dòng "- <mã> <tên>: cụm1 | cụm2". Kịch bản (speak/text/caption/keyword/title) phải chứa ít nhất một cụm.
     Không phân biệt hoa/thường và "hoá"/"hóa". Mã là K… (kiến thức lõi — soát ở video bài giảng), T… (bẫy thi — ở một trong hai video)
     hoặc D… (dạng bài — soát ở video luyện tập).
     Chọn cụm LỜI THƯỜNG mà lời giảng tự nhiên sẽ nói ra; ghi vài cách nói (cụm1 | cụm2) để không ép câu đọc gượng.
     KHÔNG dùng LaTeX hay ký hiệu ($...$, \vec F, F = ma): không bao giờ khớp lời đọc → check_script báo lỗi thẻ.
     Mục đã duyệt bỏ: script.json › "boQuaDaDuyet"; có trong video nhưng nói bằng lời khác: "daPhuDaDuyet". -->
- K1 <tên>: <cụm> | <cách nói khác>
- K2 <tên>: <cụm>
- T1 <tên>: <cụm>
- D1 <tên dạng>: <cụm lời thường của dạng hoặc của phương pháp>
