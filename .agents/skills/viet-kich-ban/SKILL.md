---
name: viet-kich-ban
description: Viết kịch bản video bài giảng (một bài SGK thành chuỗi video bài giảng + luyện tập theo trình tự một tiết học) hoặc video hiện tượng (Toán, Lý, Hóa, Sinh, Sử, Địa, Văn, Anh… — B1 của pipeline) thành src/videos/<slug>/script.json. Dùng khi người dùng đưa một bài hoặc chủ đề và cần kịch bản video, hoặc gõ $viet-kich-ban.
---

# B1 — Viết kịch bản video bài giảng

Pipeline: **B1 kịch bản (skill này)** → B2 audio (`tao-audio`) → B3 dựng Remotion (`dung-video`).
Output duy nhất: `src/videos/<slug>/script.json`. Không tạo audio, không viết code Remotion.

**Mục tiêu duy nhất là trải nghiệm người xem**: học xong một bài như học một tiết với giáo viên giỏi, hiểu, không lạc, và làm được bài. Video bài học theo **Khung bài giảng** (mục dưới); video hiện tượng theo **Khung nội dung**. Mọi luật dưới đây phục vụ điều đó; luật nào làm video sượng hơn trong một trường hợp cụ thể thì báo người dùng thay vì cố theo.

**Gói môn**: đọc `.agents/mon/<mon>.md` (Toán: `toan.md`) trước khi làm — phạm vi kiến thức, mẫu dựng khái niệm, đơn vị, cách đọc ký hiệu của môn đó. Chưa có gói → tạo từ `.agents/mon/_mau.md` cùng người dùng.
Lý do và lời góp ý gốc của từng luật: `.agents/lessons.md`.

## 0. Sáu phép thử bắt buộc — đọc trước mỗi lần làm

**Ba tầng luật** (chung cho `viet-kich-ban`, `dung-video` và mọi gói môn):
- **Tầng 1 — sáu phép thử dưới đây**: kết quả người xem phải đạt. CỨNG: trượt là lỗi. Không gói môn, không ngoại lệ nào tắt được.
- **Tầng 2 — mặc định**: mọi luật khác trong skill (≤ 3 cảnh, hook ≤ 20 s, độ dài 2:30–4:00 / bài giảng 4:00–6:30 mỗi video, khung bài giảng, một ví dụ xuyên suốt, "Khung nội dung"…). Đây là *cách thường đạt* phép thử. Gói môn chỉ thay được khi ghi trong mục **"Thay luật chung"** của gói (ngưỡng số thì thêm ở `.agents/mon/<mon>.json › thayLuat`). Gói nói khác luật chung mà không có trong mục đó → làm theo luật chung, ghi vào "Chỗ còn nghi ngờ".
- **Tầng 3 — gợi ý** (thực đơn hình, mẫu câu, component): dùng, hoặc tự đề xuất cách khác ở điểm duyệt.
- **Thứ tự khi xung đột**: tầng 1 > **ý người dùng cho video này** (`yeuCau`, mục Đầu vào) > gói môn > luật chung. Người dùng nói rõ muốn mở, kết, sắp xếp thế nào (mở bằng định nghĩa, không cần câu hỏi, không cần giải đáp…) thì đó là khung của video này, không phải ngoại lệ phải xin. Ngày 28/11/2026 người dùng góp ý: agent vẫn mở bằng câu hỏi theo khung chung (hoặc theo mục mở đầu cũ của gói môn) dù họ đã nói cách khác.

| # | Phép thử (CỨNG) | SAI đã gặp | ĐÚNG | Kiểm bằng |
|---|---|---|---|---|
| **P0** | **Đúng và đủ nội dung đã duyệt**: không sai kiến thức; không tự thu hẹp hay mở rộng | Prompt "phản ứng oxi hoá – khử" → video "Đồng từ đâu ra?", thiếu quy tắc số oxi hoá (Hóa 11/11). Hook dân số làm lẫn đạo hàm với đạo hàm bậc hai (Toán 22/10) | *Bảng nội dung* (Bước 1) được duyệt: mọi mục của thẻ bài học có beat, mục bỏ là do người dùng chọn | `check_script` (thẻ bài học), checklist Nội dung |
| **P1** | **Không nhảy bước — thấy trước, gọi tên sau**: ký hiệu, thuật ngữ, công thức mới chỉ xuất hiện khi trên hình đã có thứ nó gọi tên và người xem đã thấy thứ đó hoạt động; phép ghép chỉ sau khi từng thành phần đã có nghĩa. Phép thử: chỉ vào từng ký hiệu trong công thức — người xem đã thấy cái này trên hình chưa? | Chỉ đoạn $f(x)-f(x_0)$ khi chưa hiểu $f(x_0)$ (Toán 20/10). Phương trình hiện khi chưa thấy hạt nào đổi (Hóa). Luật cũ "công thức chỉ ở ~20% cuối" ép cắt phần công thức của video bài học (Hóa, Lý) | Kéo lò xo, thấy lực gấp đôi thì dãn gấp đôi → rồi viết $F = k\Delta l$, $F$ gắn cạnh mũi tên lực, $\Delta l$ cạnh đoạn dãn. Cát tuyến quay dần → rồi mới gọi "tiếp tuyến". Công thức hiện ở đầu, giữa hay cuối video đều được — thứ tự tính **cho từng khái niệm**. Công thức bài trước và thứ ghi trong tiêu đề được hiện ngay | Bước 3 "theo dõi người xem", `hoc-sinh-ao` |
| **P2** | **Lúc nào cũng biết mình đang xem gì**, và nó liên quan gì tới tiêu đề/câu hỏi | 15 s đầu là hai cốc nước không tên, chưa thấy bảng tuần hoàn (Hóa 11/11). Đổi Bolt → $s=t^2$, người xem tưởng vẫn là Bolt (Toán 20/10) | Thứ trong tiêu đề hiện trên sân khấu lớn ở dòng đầu; vật thật có tên trên vật; câu đầu beat nói hình mới là gì. Cố ý giấu tên để hỏi vẫn đạt, nếu lời đọc đang hỏi đúng điều đó | checklist có frame |
| **P3** | **Tắt tiếng vẫn hiểu — nhờ HÌNH, không nhờ chữ**: xem stills không tiếng **và che hết chữ** (`text`, `keyword`), vẫn nói lại được cái gì giống, khác, đổi, mới mà lời đọc khẳng định. Ghi lời đọc lên màn hình **không** làm đạt P3 | Li và Na vẽ y hệt trong khi lời nói "Na mạnh hơn" (Hóa). 70 s chỉ hai quả cầu, khái niệm sau chỉ thêm chữ (Hóa). Bảng nhảy số mà vạch đứng yên (Toán 20/10). Video Văn toàn thẻ chữ (10/11) | Giống ở đâu → hình giống đúng ở đó; khác ở đâu → nhìn thấy khác ở đó. **Khái niệm mới → hình mới**: một thay đổi nhìn thấy được của riêng nó (vật, bộ phận, lớp mới trên cùng sân khấu), không chỉ thêm dòng chữ. Số đổi → hình đổi. Chữ chỉ để gọi tên thứ hình đã cho thấy (quy tắc `text`), không thay hình. **Video bài giảng**: phần KIẾN THỨC, MINH HOẠ, THỰC TẾ giữ nguyên phép thử này; ở VÍ DỤ MẪU, TỰ LÀM, KIỂM TRA NHANH, TỔNG KẾT, chữ tài liệu (lời giải, khung phương pháp, sơ đồ) là nội dung, nên P3 ở đó là: tắt tiếng vẫn chép lại được lời giải, và thấy mỗi bước lấy dữ kiện từ chỗ nào trên đề hoặc hình (chỗ đó sáng lên) | mục "CẦN SOÁT HÌNH" của `check_script`, stills không tiếng đã che chữ |
| **P4** | **Một khái niệm một tên** trong cả video (một danh pháp, một cách gọi, một ký hiệu cho một đại lượng) | Vừa "nhóm 1–18" vừa "IA…VIIIA"; lúc "sodium" lúc "natri" (Hóa 11/11) | Theo bảng thuật ngữ chốt của gói môn | `check_script` (đọc `.agents/mon/<mon>.json`) |
| **P5** | **Chữ đọc được**: không tràn, không đè, đủ cỡ, công thức hiện đúng | Chữ "Na" to hơn ô bảng tuần hoàn (Hóa). "$ o$" thay cho mũi tên (Sử 08/11). "Thăng L…" bị cắt ở mép (Sử) | Ở B1: `text` ngắn, gắn vào vật. Ở B3: component tính cỡ chữ theo hộp, `MathText` | `check_script` (B1), `check-layout` (B3) |

**Lối thoát — dùng thay vì đoán hay cố theo:**
1. **Thấy cách hay hơn mà một luật tầng 2 hay một bộ kiểm chặn** → đề xuất ở điểm duyệt có sẵn (Bảng nội dung, storyboard) theo mẫu: *"Luật [mục] — muốn làm [cách khác] — vì [lý do] — phép thử vẫn đạt: [P nào, thế nào]"*. Tự làm khác mà không đề xuất = lỗi.
2. **Người dùng đồng ý** → ghi vào `script.json` (chỉ ghi khi người dùng đã đồng ý, ≤ 2 mục mỗi video):
   - `"boQuaDaDuyet": ["K10"]`: bỏ một mục của thẻ bài học;
   - `"daPhuDaDuyet": {"K4": "b05, nói 'cộng hết lại bằng không'"}`: mục của thẻ có trong video nhưng nói bằng lời khác cụm từ khóa;
   - `"ngoaiLeDaDuyet": {"b03-l02 thuat-ngu:clo": "lý do"}`: bộ kiểm báo lỗi mà phép thử vẫn đạt (khóa = `<nơi> <mã trong ngoặc vuông của lỗi>`).
3. **Gặp tình huống không luật nào nói tới** → hỏi ở điểm duyệt. Không đứng hình, không đoán im lặng.
4. **Người dùng yêu cầu khác luật chung**:
   - Khác **luật tầng 2, 3** (cách mở, cách kết, thứ tự phần, có hook/giải đáp/câu hỏi đoán hay không, số cảnh, độ dài, mẫu câu; vd. "mở bằng định nghĩa", "để công thức ở cuối", "không cần câu hỏi mở đầu") → **làm theo**. Không hỏi lại, không đề xuất kéo về khung mặc định. Ghi yêu cầu vào `"yeuCau"`. Nếu thấy một rủi ro thật cho người xem, nêu một dòng ở "Chỗ còn nghi ngờ" của Bảng nội dung, nhưng vẫn làm theo yêu cầu.
   - Đụng **tầng 1** (vd. "dùng tên natri" trái thuật ngữ SGK — P4; chữ quá nhỏ — P5; bỏ một bước giải thích — P1) → nói rõ phép thử nào trượt, đề xuất cách đạt đúng mục đích người dùng muốn, rồi hỏi. Người dùng vẫn muốn → làm theo, ghi `ngoaiLeDaDuyet` (nếu bộ kiểm báo lỗi) và ghi vào báo cáo. Sai kiến thức (P0) thì nói rõ là sai và không làm theo.

**Báo cáo B1 phải dán** (mỗi dòng có/không + chỗ):
```
Yêu cầu người dùng (yeuCau): … — từng ý làm ở phần nào / không có yêu cầu riêng
P0 Bảng nội dung đã duyệt: có/không · mục bỏ/đã duyệt khác lời: … · check_script: … lỗi
P1 Đã theo dõi người xem từng dòng; dòng dùng thứ chưa dạy: … (không có / đã sửa)
P2 Dòng 1 của b01 cho thấy thứ trong tiêu đề: có/không · vật nào chưa có tên: …
P3 Che hết text/keyword: mỗi dòng trong "CẦN SOÁT HÌNH" vẫn thấy đúng chỗ giống/khác qua show? · khái niệm mới nào chỉ thêm chữ: …
P4 check_script thuật ngữ: … lỗi / cảnh báo đã soát
P5 text dài > 35 ký tự: …
Đề xuất ngoại lệ (nếu có): …
```

## Bối cảnh

- Người xem: học sinh THPT ôn **THPTQG, TSA, HSA** (và các kỳ ĐGNL tương tự). Video đăng trên web 9Study.
- Mục tiêu: học đủ một bài như một tiết học, hiểu **vì sao**, và **làm được** các dạng bài của bài đó (video bài học); hiểu một hiện tượng (video hiện tượng).
- Video ngang 16:9. Video bài học là chuỗi video **4:00 – 6:30** mỗi video (Khung bài giảng); video hiện tượng **2:30 – 4:00** (mục Độ dài). Nội dung đứng trước thời lượng: bước khó cần thêm thời gian thì thêm; vẫn không đủ thì **cắt ý phụ**, không nói nhanh hơn.
- **Không nhảy bước — điều kiện tiên quyết.** Mỗi bước chỉ dựa trên thứ người xem *đã* hiểu. Ký hiệu, hình, khái niệm nào cũng được giải thích riêng và có thời gian nhìn trước khi đem ghép.
- **"Dễ theo" chưa phải "hiểu".** Video giảng trơn tru làm người xem *tưởng* đã hiểu (nghiên cứu của Derek Muller, Veritasium). Vì vậy video cần chỗ để người xem tự nghĩ (câu hỏi đoán) và chỗ chạm vào cách hiểu sai — xem "Phần nên có".

## Đầu vào

Người dùng đưa: **chủ đề** + **ý bản chất muốn nói** (+ kỳ thi, độ dài, ghi chú nếu có).
- **Đọc ý người dùng trước mọi khung** (28/11/2026). Gạch ra mọi điều prompt nói về *cách làm* video: mở bằng gì, kết thế nào, thứ tự phần, dùng ví dụ nào, độ dài, điều không muốn. Chép nguyên văn vào `"yeuCau"` của `script.json` (một chuỗi; nhiều ý nối bằng " · "). Những gì `yeuCau` nói là khung của video này. Khung nội dung, Bước 0 và mục mở đầu của gói môn chỉ dùng cho phần người dùng không nói tới. Prompt không nói gì về cách làm → bỏ trống `yeuCau`, dùng khung mặc định. Khi có `yeuCau`, `check_script` in nó lên đầu và chỉ in các cảnh báo về khung mặc định (beat đầu, `GIẢI ĐÁP`, câu khép) để tham khảo, không tính là cảnh báo.
- **Xác định loại video** (`"loai"` trong `script.json`; không chắc → hỏi, ghi `trang-thai.json` `"dangCho": "loai-video"` — AGENTS.md › Trạng thái):
  - **Video bài học** (`"bai-hoc"`): prompt nêu tên một bài/chủ đề SGK ("phản ứng oxi hoá – khử", "tính đơn điệu"). Nội dung = **thẻ bài học** của bài đó (mục "Thẻ bài học" dưới đây), làm thành **chuỗi bài giảng** theo mục "Khung bài giảng": chọn `"phan"` (`bai-giang` / `luyen-tap` / `tron-bai`) và `"kieuBai"` ở Bảng nội dung. Prompt nói "luyện tập", "các dạng bài", "phần 2" của một bài → `luyen-tap`. Không nói → làm `bai-giang` trước, Bảng nội dung trình cả chuỗi. Tiêu đề **chứa** tên bài (video luyện tập: "<tên bài> — Luyện tập").
  - **Video hiện tượng** (`"hien-tuong"`): prompt nêu một câu hỏi/hiện tượng cụ thể ("vì sao đinh đổi màu?"). Nội dung = phần kiến thức đủ để trả lời câu đó. Vẫn trình Bảng nội dung.
- Thiếu ý bản chất → đề xuất 2–3 góc bản chất, hỏi chọn.
- Ý bản chất sai/thiếu chính xác → nói rõ chỗ sai, đề xuất phát biểu đúng trước khi làm tiếp.
- Video nằm trong chuỗi → xác định **bài trước đã dạy gì** (đọc `script.json` video trước) và **ý để dành bài sau**.

## Quy trình

### Thẻ bài học — "bài này phải có gì" (video bài học)

- Vị trí: `references/<môn>/lop-<lớp>/bai-<NN>-<ten>.md` (được nằm trong `tap-1/`, `tap-2/`; `NN` hai chữ số, khớp `"bai": "Bài 13. …"`). File được tính là thẻ khi có mục `## Từ khóa kiểm tra`; file tóm tắt SGK chưa có mục đó thì *chưa có thẻ*.
- Mẫu: `references/_mau-the-bai-hoc.md` — kiểu bài, kiến thức lõi K1…, bẫy thi T1…, ví dụ đã kiểm số, hiện tượng/thực tế gợi ý, gợi ý chia chuỗi video, dạng bài D1… (nhận dạng, phương pháp, ví dụ mẫu, bài tự làm, đáp số), Từ khóa kiểm tra. `check_script` soát mục K ở video bài giảng, mục D ở video luyện tập, cả hai ở video trọn bài.
- **Chưa có thẻ** → soạn thẻ theo mẫu, dựa trên SGK (`references/<môn>/…`), ghi "Trạng thái: chờ duyệt". Được trình thẻ cùng lúc với Bảng nội dung, nhưng nói rõ "thẻ chờ duyệt" — người dùng duyệt thẻ (phạm vi kiến thức) trước, rồi mới chốt Bảng nội dung. Số liệu trong ví dụ tự kiểm và ghi phép kiểm. Chờ duyệt thẻ → `trang-thai.json` `"dangCho": "the-bai-hoc"`.
- **Từ khóa kiểm tra** của thẻ là **cụm lời thường** sẽ có trong lời đọc hoặc chữ trên hình ("tổng số oxi hoá", "hợp lực"), không LaTeX, không ký hiệu (`\vec F`, `$...$` không bao giờ khớp — `check_script` báo lỗi thẻ). Ghi vài cách nói (`cụm1 | cụm2`).
- Thẻ là chuẩn chung của dự án: đang làm một video thì không sửa thẻ; thấy thẻ sai → báo người dùng.

### Bước 0 — Tìm ý (trước dàn ý)

1. **Nghĩ 6–8 cách mở đầu** — chỉ khi `yeuCau` chưa nói cách mở. Cách mở có thể là hiện tượng, câu đề thi, cách hiểu sai phổ biến, một tình huống, một khẳng định gây bất ngờ, hay đi thẳng vào hình trung tâm; không nhất thiết là câu hỏi. Chấm từng cái (0–2 mỗi tiêu chí): đúng thật, có nguồn · cho người xem lý do để xem trong 15–20 s · qua ba phép thử của yêu cầu 1 · có hình cụ thể để dựng · kết được bằng một đáp án cụ thể (con số, kết luận nhìn thấy) · khớp lời hứa của tiêu đề. Chọn cái cao điểm nhất; giữ 2 phương án dự phòng.
2. **Chốt hình trung tâm và khoảnh khắc "à ra thế"**: một hình mang được ý bản chất (vd. kính lúp quanh điểm, dấu của tử và mẫu) và khoảnh khắc người xem *thấy* ra lý do. Thiết kế ngược từ khoảnh khắc này: mọi beat trước nó chuẩn bị đủ thứ để nó "nổ".
3. **Cách hiểu sai phổ biến** của chủ đề (nếu có): học sinh hay nghĩ gì, đề thi hay bẫy gì.

### Bước 1 — Dàn ý (dừng lại chờ duyệt)

Phần lớn lỗi người dùng bắt được là lỗi dàn ý; viết xong lời mới phát hiện thì phải làm lại B1–B3.

**Mở đầu dàn ý bằng *Bảng nội dung*** (phép thử P0). Agent **không tự quyết** video nói gì, bỏ gì; agent **nêu rõ** để người dùng duyệt. Bảng viết **cho người dùng đọc**, bằng lời thường — không cần hiện mã thẻ, số beat, số giây từng phần. Cần có:
- **theo yêu cầu của bạn** (khi có `yeuCau`): nhắc lại từng ý người dùng đã nói về cách làm, và phần nào của video làm ý đó;
- loại video (bài học theo bài nào / hiện tượng) và **ý xuyên suốt** (một câu);
- video bài học: **chuỗi video của bài** (bài giảng / luyện tập / trọn bài: video nào có mục nào, dạng nào), video đang làm là video nào, và kiểu bài;
- các phần của video: *sẽ giải thích gì* · *người xem sẽ thấy gì*;
- hook (hiện tượng / câu đề thi / cách hiểu sai) và nguồn kiểm chứng;
- **cái gì không có trong video và vì sao** (bỏ trống nếu đủ); ước tính tổng thời lượng; đề xuất tách nếu vượt trần (hiện tượng 4:00, bài giảng 6:30, trọn bài 8:00);
- đề xuất ngoại lệ (mục 0 › Lối thoát) và chỗ còn nghi ngờ, nếu có.

Ví dụ đã được người dùng khen (Hóa 10, Bài 13):
```
Video "Phản ứng oxi hoá – khử — Hóa 10" đi theo mạch: hiểu số oxi hoá → nhận ra ai nhường, ai nhận electron → dùng bảo toàn electron để cân bằng phương trình.
| Phần | Sẽ giải thích gì? | Người xem sẽ thấy gì? |
| 1. Mở đầu | Vì sao đinh iron trong dung dịch copper(II) sulfate có lớp copper bám lên? | Cốc có tên chất; lớp đỏ nâu xuất hiện trên đinh |
| 3. Số oxi hoá là gì? | Quy ước electron để xác định số oxi hoá | Cặp electron chung trong nước được quy về nguyên tử hút mạnh hơn, rồi mới hiện số oxi hoá |
| … | … | … |
Ước tính 6–7 phút → đề xuất chia hai video: (1) Số oxi hoá; (2) Phản ứng oxi hoá – khử. Chưa chốt thay cho bạn.
```
**Agent tự soát trước khi trình** (không cần hiện ra): mọi mục K… và T… của thẻ đều nằm trong một phần của bảng, hoặc ở "không có trong video" kèm lý do — không âm thầm bỏ. `check_script` còn chặn lại ở bước kịch bản. Video hiện tượng không có thẻ: các phần chính là các ý kiến thức sẽ dạy.
- Ước tính vượt trần (hiện tượng 4:00, bài giảng 6:30, trọn bài 8:00) → **không tự cắt**; đề xuất cách tách (thẻ mục "Gợi ý chia video", chưa có thì tự đề xuất), người dùng chọn.

Sau Bảng nội dung, dàn ý bày đủ:

1. **slug**, **tiêu đề**, **môn** (`subject`), **lớp / chương / bài** theo SGK (`lop`, `chuong`, `bai`: quyết định thư mục chứa video trong `out/`).
2. **Vị trí trong chuỗi**: bài trước đã dạy gì (chỉ nhắc một dòng) · khái niệm mới · ý để dành bài sau.
3. **Hiện tượng**: bảng chấm 3 ý tốt nhất ở Bước 0 (ý chọn + 2 dự phòng), nguồn kiểm chứng, đáp án sẽ đưa ở `GIẢI ĐÁP`, kết quả ba phép thử (mỗi phép một câu).
4. **Hình trung tâm + khoảnh khắc "à ra thế"** (beat nào).
5. **Ví dụ xuyên suốt** và danh sách **cảnh** (≤ ~3): cảnh sau nối từ cảnh trước bằng bước nào; số nào là số thật (kèm nguồn), số nào là số minh hoạ (mục "Hình và số tượng trưng").
   - Khi dùng ảnh hoặc tranh, ghi vật nào phải còn nhận ra ở khung sau, lớp nào cần tách để di chuyển hay lộ dần, và chi tiết nào hình phải cho thấy. Chốt khung rộng và khung cận trước khi đặt ảnh.
6. **Đường hiểu**: tiền đề → các bậc hiểu lần lượt → sau video làm được gì (một câu, gắn với dạng bài nào). Đánh dấu **bước khó**.
7. **Chuỗi "vì sao"**: từng mắt xích, mỗi mắt xích một dòng, xuất phát từ thứ học sinh nhớ.
8. **Giải phẫu định nghĩa/công thức trên hình**: cụm nào ↔ thứ gì trên hình.
9. **Cách hiểu sai / câu hỏi đoán**: có hay không, đặt ở đâu (Phần nên có).
10. **Phần đề thi** (yêu cầu 11): có hay không + lý do; nếu có: ví dụ và các bước cầu.
11. **Danh sách beat**: `section` · ý chính 1 câu · hình định dùng · câu nối với beat trước ("nên…" / "nhưng…").
12. **Ước lượng thời lượng**; **ý đã cắt** và lý do.

**Chờ người dùng duyệt** (`trang-thai.json` `"dangCho": "bang-noi-dung"`) rồi mới viết đầy đủ. Người dùng bảo làm luôn → vẫn viết dàn ý ra trước (đầu báo cáo) và đi theo nó.

### Bước 2 — Viết `script.json`

Theo schema và quy tắc bên dưới. File đã tồn tại → hỏi trước khi ghi đè.
- **Sửa một phần kịch bản** → beat giữ nguyên cũng rà lại theo quy tắc hiện tại và theo những gì beat mới đã (hoặc chưa) dạy.
- **Rút thời lượng** → cắt ý phụ; không cắt bước giải thích của ý chính, không cắt hình so sánh. Mục của thẻ bài học và bẫy thi **không phải ý phụ** (P0): vượt trần thì đề xuất tách video, không tự cắt.

### Bước 3 — Gọt, kiểm, báo cáo

1. **Vòng gọt chữ, không gọt nhịp**: đọc lại từng dòng, bỏ từ thừa, câu nhắc lại không kèm hình mới, ý phụ. Không đặt chỉ tiêu bớt ký tự. Thời gian gọt được thì trả lại cho chỗ nghỉ và khoảng nhìn (`speak` › Không đọc vội), không dùng để nhồi thêm ý. Không cắt mắt xích "vì sao", không cắt hình so sánh.
2. **Đọc mạch**: đọc liên tiếp câu đầu của mọi beat — phải nghe thành một mạch nhân quả.
3. **Theo dõi người xem**: đi từng dòng, ghi "lúc này người xem đang nhìn gì, đã hiểu gì, đang thắc mắc gì, hình trả lời thế nào". Dòng nào dùng thứ chưa giải thích → chèn bước thiếu.
4. `python scripts/check_script.py <slug>` — **lỗi phải bằng 0**; từng cảnh báo hoặc sửa, hoặc ghi lý do giữ.
4b. **Học sinh ảo**: giao cho agent con `hoc-sinh-ao` (định nghĩa ở `.codex/agents/hoc-sinh-ao.toml`), đưa đường dẫn `script.json` và **tiền đề** (học sinh đã học gì, bài trước dạy gì, chưa học gì). Agent đọc độc lập, không thấy dàn ý. Sửa mọi chỗ mức *nặng* và *vừa*; chỗ giữ nguyên thì ghi lý do trong báo cáo. Đoạn "giải thích lại ý chính" của agent mà lệch ý bản chất → video chưa dạy được ý đó, quay lại chuỗi "vì sao". Sửa nhiều thì gọi lại một lần nữa.
5. Chạy checklist cuối file (phần máy không kiểm được).
6. Báo: số beat, số ký tự `speak`, thời lượng ước tính, **danh sách dòng cần nghe thử** (script in sẵn) và **mọi chỗ còn nghi ngờ**. Chờ chốt → `trang-thai.json` `"dangCho": "chot-kich-ban"`.

Người dùng chốt kịch bản → sang **B3 bản nháp + storyboard** (skill `dung-video` › Bước 2b), duyệt hình xong mới tạo audio (B2). Góp ý ở storyboard về chữ/lời/nhịp sửa ở đây, chưa tốn credit giọng đọc.

## Schema

```jsonc
{
  "slug": "don-dieu",                    // chữ thường, số, '-'
  "title": "…",
  "subject": "toan",                     // tên gói môn trong .agents/mon/ (thiếu = "toan")
  "lop": 12,                             // lớp, chương, bài theo SGK → video ra out/<Môn>/Lớp 12/<chuong>/<bai>/
  "chuong": "Chương I. Ứng dụng đạo hàm để khảo sát và vẽ đồ thị của hàm số",
  "bai": "Bài 1. Tính đơn điệu và cực trị của hàm số",
  "exams": ["THPTQG", "TSA", "HSA"],
  "loai": "bai-hoc",                     // "bai-hoc" | "hien-tuong" (Đầu vào › Xác định loại video)
  "yeuCau": "mở bằng định nghĩa · không cần câu hỏi đoán",  // TUỲ CHỌN: nguyên văn ý người dùng về cách làm video (Đầu vào); đứng trên khung mặc định
  // "nhip": 1 chỉ có ở video làm trước 28/11/2026 (nghỉ 0,25 s / 0,6 s). Kịch bản mới bỏ trống = nhịp 2 (0,45 s giữa dòng, 1,0 s giữa beat)
  "boQuaDaDuyet": ["K10"],               // TUỲ CHỌN, CHỈ khi người dùng đã duyệt: mục thẻ bài học được bỏ
  "daPhuDaDuyet": {"K4": "b05, nói 'cộng lại bằng không'"},  // TUỲ CHỌN, đã duyệt: mục có nhưng nói lời khác
  "ngoaiLeDaDuyet": {"b03-l02 thuat-ngu:clo": "lý do"},        // TUỲ CHỌN, đã duyệt: bộ kiểm báo nhầm (mục 0 › Lối thoát)
  "beats": [
    {
      "id": "b01",                       // b01, b02, … liên tục
      "scene": 1,                        // số cảnh; beat liền nhau cùng cảnh thì hình nối liền, không nháy
      "section": "HIỆN TƯỢNG",           // nhãn bên dưới
      "keyword": "Nhưng vì sao?",        // câu chốt trên hình nếu cần, ≤ 6 từ, được dùng $...$; có thể để ""
      "visual": "cảnh, bố cục, thành phần lúc beat bắt đầu", // quy tắc `visual`
      "lineGap": 0.7,                    // TUỲ CHỌN: nghỉ giữa các dòng (giây, ≤ 0,8), chỉ cho chuỗi "vì sao"
      "lines": [
        {
          "show": "MỘT thay đổi trên hình ở dòng này, vd. 'tô đoạn (1; 3) màu tăng'; không đổi: 'giữ nguyên'",
          "cue": "TUỲ CHỌN: cụm nguyên văn trong speak — thay đổi vào đúng lúc giọng nói tới cụm này",
          "text": "chữ mới hiện trên hình ở dòng này, $...$ cho toán; \"\" nếu không có",
          "at": "vật mà text gắn vào, vd. 'đỉnh (3; 6)' — bắt buộc khi có text",
          "speak": "lời đọc, không ký hiệu",
          "caption": "TUỲ CHỌN: phụ đề khi `speak` có phiên âm ký hiệu",
          "quoteSource": "TUỲ CHỌN: nguồn khi text trích nguyên văn (tác giả, tác phẩm, nguồn đã đối chiếu)",
          "docNguyenVan": true,          // TUỲ CHỌN: dòng đọc nguyên văn chữ của người khác; speak trùng từng chữ với text (Câu trích đọc nguyên văn)
          "nhipTho": "4/3",              // TUỲ CHỌN, dòng đọc thơ: chỗ giọng ngắt theo số chữ; dấu câu trong speak chỉ ở đúng các chỗ này
          "pauseAfter": 1.5              // TUỲ CHỌN: nghỉ thêm sau dòng (giây, ≤ 2): câu hỏi đoán; khoảng nhìn ≤ 1 s, hiếm, khi hình còn chạy sau lúc lời dứt (`speak` › Không đọc vội); câu trích
        }
      ]
    }
  ]
}
```

`speed` (tốc độ đọc riêng của beat) **không dùng**: làm chậm bằng cách chia nhỏ dòng, không bằng đọc rề rà.

## Khung bài giảng — video bài học (tầng 2)

Video bài học (`"loai": "bai-hoc"`) là **bài giảng đầy đủ một bài SGK**, đi theo trình tự một tiết học trên lớp: **khởi động → hình thành kiến thức → luyện tập → tổng kết**. Xem xong, người xem phải **làm được** các dạng bài của bài đó, không chỉ hiểu lý thuyết. Video cần cho cảm giác chính thống và có đề mục như tài liệu, như tiết học của một giáo viên giỏi. Phần kiến thức vẫn dựng bằng hình động (thế mạnh của Remotion), không thành slide chữ đọc to.

**Căn cứ của khung** (đổi khung thì đổi kèm căn cứ):
- **Chia thành video ngắn**: người xem video học tập dừng xem ở khoảng 6 phút, dù video dài bao nhiêu (Guo, Kim, Rubin 2014, 6,9 triệu lượt xem edX). Vì vậy một bài là **chuỗi 2 video**, mỗi video 4:00–6:30, thay cho một video 10 phút. Mỗi video cũng vừa một lượt làm việc của AI và một lần duyệt của người làm video.
- **Đề mục rõ, chia đoạn** (Mayer: signaling, segmenting; Brame 2016, *CBE—Life Sciences Education*): có thẻ đề mục đánh số, mục lục ở đầu và sơ đồ tổng kết ở cuối.
- **Ví dụ mẫu rồi tự làm bài tương tự**: học theo cặp ví dụ – bài tập tốt hơn chỉ xem ví dụ hay chỉ làm bài (van Gog, Kester, Paas 2011; hiệu ứng ví dụ mẫu của Sweller). Mỗi dạng có ví dụ mẫu giải đủ, rồi một bài tự làm có đếm ngược, rồi đáp án.
- **Câu hỏi xen giữa bài giảng** làm người xem bớt lơ đãng và nhớ tốt hơn (Szpunar, Khan, Schacter 2013, *PNAS*). Video bài giảng có "Kiểm tra nhanh", video luyện tập có "Tự làm thử".
- **Hình và lời đi cùng nhau, không đọc lại chữ trên màn hình** (Mayer: temporal contiguity, redundancy). Vì vậy giữ phép thử P3 cho phần kiến thức.

### Chuỗi video của một bài (`"phan"`)

| `phan` | Các phần (đề mục) | Độ dài | Khi nào |
|---|---|---|---|
| `bai-giang` | KHỞI ĐỘNG → KIẾN THỨC (mỗi mục một phần) → MINH HOẠ (+ THỰC TẾ) → KIỂM TRA NHANH → TỔNG KẾT | 4:00–6:30 | video đầu của bài |
| `luyen-tap` | NHẮC LẠI → DẠNG BÀI × 2–3 (nhận dạng, phương pháp, VÍ DỤ MẪU, TỰ LÀM, LƯU Ý) → TỔNG KẾT | 4:00–6:30 | video sau, khi video bài giảng đã chốt |
| `tron-bai` | cả hai, gọn lại: kiến thức ≤ ~3 phút, 1–2 dạng | 5:00–8:00 | bài nhỏ: ít mục kiến thức, ≤ 2 dạng |

- **Bảng nội dung trình cả chuỗi** (video nào có mục nào, dạng nào), người dùng chọn cách chia. Mỗi lần làm **một** video, tức một slug. Video luyện tập dùng slug của bài giảng thêm `-luyen-tap`. Nó đọc `script.json` của video bài giảng để nhắc đúng thứ đã dạy và dùng lại hình, ký hiệu, tên gọi (P4).
- **Bài to** (video bài giảng ước tính > 6:30): tách kiến thức thành hai video bài giảng, tiêu đề ghi "(phần 1)", "(phần 2)", mỗi video vẫn đủ khung. Hoặc chuyển phần áp dụng sang video luyện tập. Không nói nhanh hơn, không cắt mục của thẻ.
- Người dùng muốn gộp thành một video dài → làm theo `yeuCau` (`tron-bai`, trần do người dùng đặt), nêu một dòng rủi ro ở "Chỗ còn nghi ngờ".
- Thẻ bài học chưa có mục "6. Dạng bài" → soạn bổ sung (ghi chờ duyệt) trước khi làm video luyện tập.

### Video bài giảng (`bai-giang`)

1. **KHỞI ĐỘNG (≤ 45 s)** gồm ba việc, theo thứ tự hợp với bài:
   - **câu hỏi gợi mở hoặc tình huống**: một hình cụ thể đặt ra điều bài này trả lời (hiện tượng thật, đồ thị, câu đề thi, đoạn ngữ liệu). Nó phải đúng thật, có nguồn (yêu cầu 1 của Khung nội dung). Câu trả lời đến ở cuối phần kiến thức hoặc phần minh hoạ, không để tới hết video;
   - **nhắc kiến thức cũ cần dùng**: một dòng, công thức hoặc hình cũ hiện làm mốc (yêu cầu 5);
   - **mục lục**: tên bài và 2–4 mục sẽ học, hiện thành danh sách đánh số trên hình. Không nói "Hôm nay chúng ta học…", mà nói thẳng: "Bài này gồm ba phần." hoặc "Để trả lời, cần biết ba điều."
2. **KIẾN THỨC: mỗi mục kiến thức một phần**, `tieuDe` là tên mục như trong SGK ("Khái niệm cực trị", "Điều kiện đủ"). Trong mỗi mục:
   - đi từ trực giác hoặc hình, rồi tới định nghĩa, định lí đúng lời SGK trong **khung chuẩn** (hộp viền màu nhấn, ký hiệu SGK, ở yên trên màn hình khi giải phẫu);
   - giải phẫu định nghĩa trên hình;
   - thêm **LƯU Ý** (lỗi dễ nhầm, điều kiện kèm theo) nếu có.

   Mọi yêu cầu ở mục "Khung nội dung" (2, 4–10) áp nguyên ở đây. Chứng minh chỉ giữ khi SGK yêu cầu, hoặc khi chính nó là cách hiểu (một mắt xích "vì sao" bằng hình). Chứng minh dài thì bỏ và ghi ở Bảng nội dung.
3. **MINH HOẠ (60–120 s)**: một hình chạy từng bước cho thấy kiến thức hoạt động trên một trường hợp cụ thể (đồ thị, thí nghiệm, mô phỏng, lược đồ, ngữ liệu, bản đồ). Kèm một **trường hợp đối chiếu**: trường hợp trông giống nhưng không thoả ($y' = 0$ mà không phải cực trị; thuỷ phân ester trong acid và trong kiềm).
   - **THỰC TẾ (20–30 s, tuỳ bài)**: một ứng dụng hoặc tình huống đời thực dùng đúng kiến thức vừa học, đúng thật, có nguồn. Phần này chỉ có ở video bài giảng. Không tìm được ứng dụng thật ở mức THPT thì bỏ, ghi lý do ở Bảng nội dung. Không bịa, không gượng.
4. **KIỂM TRA NHANH (30–60 s)**: 1–2 câu ngắn theo hình thức đề thi (trắc nghiệm 4 lựa chọn hoặc đúng/sai), trả lời được bằng kiến thức vừa học, nhắm vào lỗi dễ nhầm nhất. Đề hiện, rồi `tuLam` 5–8 s, rồi đáp án hiện trên hình kèm một dòng giải thích vì sao.
5. **TỔNG KẾT (30–45 s)**: **một sơ đồ tổng kết** đứng yên đủ lâu để chụp màn hình (định nghĩa, công thức, điều kiện, lỗi hay gặp). Dựng sơ đồ từ hình đã có (thu nhỏ hình của từng mục vào sơ đồ), không lập bảng chữ mới. Dòng cuối khép bài, được nhắc video luyện tập ("Phần luyện tập đi qua ba dạng bài của bài này.").

### Video luyện tập (`luyen-tap`)

1. **NHẮC LẠI (≤ 30 s)**: dùng lại sơ đồ tổng kết của video bài giảng (đúng hình đó), sáng những ý các dạng sắp dùng.
2. **DẠNG BÀI: 2–3 dạng** theo thẻ bài học › mục 6, xếp từ cơ bản → vận dụng → nâng cao. Mỗi dạng một phần, `tieuDe` là tên dạng ("Đọc cực trị từ bảng biến thiên"):
   - **Nhận dạng (~10 s)**: dấu hiệu nhận ra dạng này trong đề (đề cho gì, hỏi gì), tô màu trên một đề mẫu.
   - **Phương pháp (~20 s)**: các bước giải đánh số, hiện thành **khung phương pháp** (≤ 4 bước, mỗi bước ≤ ~8 từ). Khung ở lại cạnh lời giải suốt phần ví dụ.
   - **VÍ DỤ MẪU (45–75 s)**: giải đủ một bài, **mỗi bước khớp một bước của khung phương pháp**, bước đang làm sáng lên trong khung. Lời giải viết như học sinh phải viết vào bài: đây là chỗ chữ là nội dung (P3 › video bài giảng). Bước nào lấy dữ kiện từ hình (đọc bảng biến thiên, chỉ trên đồ thị, lược đồ, ngữ liệu) thì chỗ dữ kiện trên hình sáng cùng lúc. Kết thúc bằng đáp số khoanh lại.
   - **TỰ LÀM (20–40 s)**: một bài **cùng dạng, khác số hoặc khác dữ kiện**. Đề hiện đủ, rồi một dòng ngắn ("Thử tự làm trước khi xem đáp án.") có `tuLam` 8–15 s (đếm ngược trên hình), rồi đáp án: kết quả từng bước của khung phương pháp để học sinh đối chiếu, không giảng lại.
   - Dạng nâng cao được **mờ dần lời giải**: ví dụ mẫu giải đủ, bài tự làm chỉ gợi ý bước đầu.
   - **LƯU Ý**: mỗi bẫy thi T… của thẻ đặt trong dạng bài nó hay xuất hiện, có hình riêng cho cách sai và cách đúng (P3).
3. **Hình thức đề thi hiện hành**: tốt nghiệp THPT từ 2025 có trắc nghiệm nhiều lựa chọn, đúng/sai, trả lời ngắn (Văn: tự luận). TSA/HSA theo `exams`. Tra `references/<môn>/de-thi-*.md` khi có; ghi hình thức lên đề ("Trả lời ngắn"). Số liệu tự kiểm bằng Python/sympy. Không bịa đề thật, không ghi năm hay mã đề.
4. **TỔNG KẾT (30–45 s)**: bảng mỗi dạng một hàng (dạng → dấu hiệu → phương pháp) và một lỗi hay gặp. Bài tự luyện thêm kèm đáp số ghi vào `"tuLuyen"` để đăng ở phần mô tả video; không đọc lên.

### Kiểu bài: chọn cách đi của phần kiến thức (`"kieuBai"`)

Ghi kiểu bài ở Bảng nội dung và `script.json`. Bài lai thì chọn kiểu chính cho phần kiến thức, mượn dạng bài của kiểu kia. Mẫu từng môn (minh hoạ chính, dạng trọng tâm): `bai-giang-theo-mon.md` cạnh skill này.

| `kieuBai` | Ví dụ | Trình tự phần kiến thức | Minh hoạ chính | Dạng bài thường gặp |
|---|---|---|---|---|
| `khai-niem` khái niệm, định lí, quy tắc | Cực trị (Toán), Dao động điều hoà (Lý), Câu điều kiện (Anh), Biện pháp tu từ (Văn) | trực giác → định nghĩa → điều kiện, công thức → lưu ý | đồ thị, mô phỏng, ngữ liệu tô màu | nhận biết → tính, áp dụng → tham số, biến đổi |
| `chat-doi-tuong` một chất, bộ phận, loại đối tượng có tính chất | Ester (Hoá), Tế bào nhân thực (Sinh), Sóng điện từ (Lý) | định nghĩa, cấu tạo → tính chất → điều chế, ứng dụng | mô hình phân tử, thí nghiệm, sơ đồ cấu tạo | gọi tên, viết phương trình → tính theo mol, theo công thức → xác định chất |
| `qua-trinh` quá trình, cơ chế, diễn biến | Quang hợp, Nguyên phân (Sinh), Chiến dịch Điện Biên Phủ (Sử) | bối cảnh, điều kiện → các giai đoạn trên **một sơ đồ cố định** → kết quả → ý nghĩa | sơ đồ sáng từng bước, lược đồ chuyển động, trục thời gian | sắp xếp trình tự → giải thích nguyên nhân, ý nghĩa → so sánh |
| `vung-to-chuc` vùng, quốc gia, tổ chức, lĩnh vực | Đồng bằng sông Cửu Long (Địa), ASEAN (Sử), Thị trường (KTPL) | vị trí, đặc điểm → thế mạnh, hạn chế (hai cột) → hướng phát triển | bản đồ, Atlat (ghi trang), biểu đồ số liệu có nguồn | đọc bản đồ, Atlat → biểu đồ → giải thích |
| `tac-pham` văn bản, tác phẩm | Tây Tiến (Văn) | tác giả, hoàn cảnh → bố cục (sơ đồ) → phân tích đoạn tiêu biểu → giá trị | đoạn trích tô màu từ khoá, ảnh tư liệu | đọc hiểu → nghị luận (dàn ý mẫu thay cho ví dụ mẫu) → liên hệ, so sánh |
| `ky-nang` kỹ năng làm bài | Nghị luận xã hội, Vẽ biểu đồ, Viết lại câu | yêu cầu → cấu trúc → thao tác | bài, đoạn mẫu tô màu từng phần | mỗi bước của kỹ năng là một dạng |
| `thuc-hanh` bài thực hành, thí nghiệm | Đo gia tốc rơi tự do (Lý) | mục đích → dụng cụ → các bước tiến hành → xử lí số liệu, sai số | thí nghiệm dựng từng bước, bảng số liệu | đọc số liệu → tính, sai số → câu hỏi thí nghiệm |
| `on-tap` ôn tập chương | Ôn tập chương | sơ đồ cả chương → liên hệ giữa các bài | sơ đồ mở dần | dạng tổng hợp nhiều bài |

**Trường hợp lệch khung:**
- **Bài không có bài tập tính toán** (Sóng điện từ, ASEAN): dạng bài là các kiểu câu hỏi đề thi (nhận biết, đúng/sai kèm giải thích, so sánh). Có ít hơn 2 dạng có nghĩa thì làm `tron-bai` với 1 dạng và phần kiểm tra nhanh. Không dựng dạng giả cho đủ số.
- **Văn, Sử, Địa, KTPL, Anh**: chữ trên hình nhiều hơn ở phần ngữ liệu, dàn ý, lời giải. Như vậy được, vì đó là nội dung. Nhưng phần kiến thức vẫn phải có hình (lược đồ, sơ đồ, ngữ liệu tô màu), không thành slide gạch đầu dòng.
- **Bài ôn tập, bài thực hành**: theo dòng `on-tap`, `thuc-hanh`; khởi động nhắc chương hoặc mục đích thí nghiệm.
- **Không có video trước trong chuỗi**: phần nhắc kiến thức cũ ở khởi động dài hơn, tới ~20 s.
- **Gói môn có "chiến lược mặc định" kiểu video giải thích** (một nút thắt, một hiện tượng): với video bài học, chiến lược đó chỉ dùng để chọn hình trung tâm cho phần MINH HOẠ, không thay khung bài giảng.

### Giọng và chữ của bài giảng

- **Giọng**: giọng giảng của một giáo viên giỏi, rõ, điềm tĩnh, chính xác, có nhấn. Vẫn không xưng "các em", "bạn", "mình". Trong lời giải được dùng "ta" như văn bản toán ("Ta có…", "Xét…"); lời dẫn dắt dùng câu không chủ ngữ.
- **Đề mục**: `section` của beat quyết định thẻ đề mục đánh số (I, II, III…) hiện ở beat đầu mỗi phần (beat liền nhau cùng `section` là một phần). Tên lấy từ `tieuDe` của beat đầu phần (≤ ~6 từ, theo tên mục SGK hoặc tên dạng); thiếu `tieuDe` thì dùng tên mặc định ("Hình thành kiến thức"). Phần KIẾN THỨC nên có `tieuDe` riêng cho mỗi mục, như mục lục SGK.
- **Chữ tài liệu**: khung định nghĩa, khung phương pháp, lời giải, sơ đồ tổng kết là nội dung. Được dài hơn nhãn thường: một dòng lời giải ≤ một phương trình hoặc ≤ ~12 từ, `text` ≤ ~80 ký tự. Chữ hiện theo nhịp lời đọc và ở yên đủ lâu để chép. Nhãn gắn vào vật vẫn theo quy tắc `text`.
- **Lời không đọc lại nguyên văn chữ dài trên hình**: lời giải thích bước làm, hình và chữ cho thấy kết quả. Ngoại lệ: định nghĩa, định lí chuẩn được đọc nguyên văn một lần, vì người xem cần nghe đúng lời SGK.

### `tuLam` — dòng cho học sinh tự làm

`"tuLam": 10` trên một dòng của beat `TỰ LÀM` hoặc `KIỂM TRA NHANH`: sau khi lời dòng đó dứt, video lặng 5–15 s, hình đếm ngược (component `TuLam`). Đề phải hiện đủ trước dòng này và ở yên suốt lúc đếm. Dòng đó ngắn, nói việc cần làm ("Thử tự làm trước khi xem đáp án."). Không dùng `pauseAfter` cùng dòng. Đáp án đến ở dòng sau.

## Khung nội dung — video hiện tượng; nguyên tắc dựng kiến thức cho mọi video (tầng 2)

**Video bài học** theo Khung bài giảng ở trên; trong phần KIẾN THỨC và MINH HOẠ áp các yêu cầu 2, 4–10 dưới đây. Yêu cầu 1 (mở đầu), 3 (một ví dụ xuyên suốt), 11 (đề thi), 12 (giải đáp) dành cho **video hiện tượng**. Bài giảng thay chúng bằng KHỞI ĐỘNG, mỗi mục kiến thức một ví dụ neo (minh hoạ dùng lại ví dụ đó khi được), phần luyện tập và TỔNG KẾT.

Đây là cách thường đạt sáu phép thử ở mục 0. Thứ tự và số phần tuỳ chủ đề; làm khác một yêu cầu dưới đây thì đề xuất theo mục 0 › Lối thoát. Số thứ tự được skill khác dẫn tới, giữ nguyên:

1. **Mở đầu cho người xem lý do để xem** (beat `HIỆN TƯỢNG`, ≤ 20 s; `yeuCau` nói cách mở khác thì theo `yeuCau`). Mặc định là một hiện tượng thật chưa có lời giải: hiện tượng, ứng dụng, fun fact trong đời sống/khoa học/lịch sử mà chính ý bản chất của video giải thích được ở mức THPT. Câu hỏi là **một** cách nêu, không phải cách duy nhất. Cũng có thể mở bằng một tình huống, một khẳng định gây bất ngờ, một câu đề thi, hoặc đi thẳng vào hình trung tâm. Mở bằng câu hỏi thì giữ đáp án tới cuối.
   - **Đúng thật**: kiểm bằng nguồn tin cậy, ghi nguồn trong dàn ý. Không bịa, không phóng đại, không gán cho kiến thức vai trò nó không có ngoài thực tế. Không tìm được → báo người dùng.
   - **Ba phép thử**: *đúng bậc khái niệm* (lời giải không cần kiến thức bậc trên cái đang dạy) · *kiến thức cần thiết* (bỏ kiến thức của video đi, người xem không tự trả lời được bằng lẽ thường) · *đại lượng hiển nhiên* (thứ gán cho khái niệm đúng là nó một cách trực tiếp, không phải đi qua một định luật chưa dạy).
   - Lý do người xem cần quan tâm phải rõ trong **30 giây đầu**. Không mở bằng "Hôm nay chúng ta học…".
   - **Định hướng trước (P2)**: thứ ghi trong tiêu đề (bảng tuần hoàn, đồ thị, sa bàn…) hiện trên sân khấu lớn ngay dòng đầu của b01, rồi mới vào thí nghiệm/câu chuyện làm bằng chứng.
   - **Video bài học**: hook ≤ 20 s có thể là hiện tượng, câu đề thi hoặc cách hiểu sai; nó là cửa vào, chủ đề vẫn là bài. Vẫn quay lại khép hook ở cuối.
2. **Trực giác trước, định nghĩa/công thức sau** = phép thử P1 "thấy trước, gọi tên sau", tính cho từng khái niệm, không bó công thức vào một đoạn cố định của video (trừ công thức bài trước, hiện ngay làm mốc — yêu cầu 5).
3. **Một ví dụ xuyên suốt** (video bài học: hook mở–kết là mạch xuyên suốt; quy tắc có nhiều trường hợp dùng các ví dụ đã kiểm số của thẻ, mỗi trường hợp một ví dụ, đặt cạnh nhau):
   - **một** nhân vật/vật mang được hiện tượng, số liệu, định nghĩa, đề thi và giải đáp; cả video ≤ ~3 cảnh; không nhân vật trang trí;
   - hiện tượng thật không có công thức → dùng **mô hình của chính vật đó**, theo mục "Hình và số tượng trưng": không nói "đây là mô hình", không nhãn "mô hình"; nếu cùng nhân vật vừa có số thật vừa có số minh hoạ thì đổi hình/cảnh rõ ràng + nhãn nhỏ "Số liệu minh họa"; cho vài con số trước rồi mới tới công thức;
   - hình biểu diễn mới nối với hình cũ bằng bước người xem tự hiểu (lấy số từ hình cũ → bảng nhỏ → chấm điểm → nối đồ thị);
   - **không phép biến hình lạ mắt** (xoay, gập, cuộn hình); trục, nhân vật luôn ở tư thế quen thuộc.
4. **Cầu nối ví dụ → ký hiệu/thuật ngữ**, mỗi khi chuyển từ đời thường sang ngôn ngữ môn học: tương ứng tường minh trên màn hình ("quãng đường ↔ $f(x)$"); mỗi ký hiệu mới giải thích bằng chính ví dụ; thay số của ví dụ vào, ra đúng kết quả người xem đã thấy, **rồi** mới phát biểu tổng quát. Mỗi dòng ≤ một ký hiệu mới; mỗi beat ≤ một khái niệm mới.
5. **Tiền đề — nhắc đúng mức**: kiến thức bài trước trong chuỗi chỉ nhắc **một dòng**, công thức hiện trên màn hình làm mốc, không dựng lại. Kiến thức cũ hơn không có video riêng → nhắc ngắn bằng trực giác ngay trước khi dùng. **Không dạy công cụ của bài khác**: chỉ nói kết quả và cho thấy trên hình. **Không dùng kiến thức ngoài chương trình**, kể cả "để hiểu".
6. **Định nghĩa phải xuất hiện, và được giải phẫu trên hình** (khái niệm mới của video):
   - đi tới nơi: định nghĩa/định luật chính thức hiện trên màn hình với ký hiệu chuẩn SGK;
   - sau đó quay lại hình và chỉ từng cụm là *thứ gì nhìn thấy được*, **mỗi dòng một cụm**, cụm trên công thức và thứ trên hình sáng cùng màu cùng lúc. Cụm nào không chỉ được lên hình thì chưa được giải thích;
   - **từng thành phần trước, rồi mới tới phép ghép**: hiệu, tổng, thương, quan hệ chỉ nhắc khi mọi thành phần đã có nghĩa + vị trí trên hình + một con số. Dựng theo đúng thứ tự phép tính (mẫu từng môn ở gói môn).
7. **Khái niệm mới định nghĩa bằng hình trước khi dùng**: dòng riêng nói *nó là gì* và hình chỉ đúng nó, rồi mới nói nó *bằng gì / dùng làm gì*. Mọi câu "A chính là B" phải được **cho thấy** trên hình.
8. **Người xem luôn biết đang xem gì**: hình, bảng, công thức hay bước mới → câu đầu của beat nói rõ đó là gì, để làm gì. Không để hình mới hiện mà lời chưa giới thiệu.
9. **Nhịp hình: mỗi dòng tối đa một thay đổi trên hình**, và thay đổi đó là *nguyên nhân* nhìn thấy được của con số/kết luận dòng đó nói. Không để số, điểm, hàng bảng tự hiện liên tiếp mà hình không làm gì.
10. **Chữ sống trong cảnh** — xem quy tắc `text`. Phép thử chú thích (thuộc P2): chỉ nhìn màn hình vẫn biết mỗi con số, ký hiệu, hình là gì — nhờ tên ngắn gắn trên vật, mỗi thứ một lần (hình tượng trưng loại 1 — mục "Hình và số tượng trưng" — được miễn chú thích). Đây không phải P3: P3 che chữ đi và soát hình.
11. **Liên hệ đề thi bằng một ví dụ cụ thể — chỉ khi dạng bài dùng đúng khái niệm của video.** Video chỉ nêu bản chất một khái niệm → không có phần đề thi, không mượn dạng bài của bài khác.
    **Video bài học**: mỗi bẫy thi T… của thẻ là nội dung (P0) và có **hình riêng cho thấy cách sai và cách đúng** (P3), không gộp thành một dòng chữ. Mặc định là một beat `TRONG ĐỀ THI`/`BẪY THƯỜNG GẶP`; đặt ngay lúc khái niệm đó vừa dạy cũng được nếu hay hơn — ghi ở Bảng nội dung. Nếu có phần đề thi:
    - vẫn trong ví dụ xuyên suốt (dạng bài kể lại bằng chính nhân vật của video);
    - **chuyển sang đề thi là bước khó**: thứ phần trước chưa dạy (một số → một hàm, đổi ví dụ, giá trị âm…) cần dòng riêng trước khi dùng — mẫu ở gói môn;
    - kết luận rút ra phải có hình so sánh cụ thể, không chỉ đọc bằng lời; không liệt kê nhiều dạng bài; không bịa đề thật, không ghi năm/mã đề.
12. **Kết bằng giải đáp rồi câu chốt** (mở đầu đặt ra điều gì thì kết khép đúng điều đó; `yeuCau` nói cách kết khác thì theo `yeuCau`):
    - beat `GIẢI ĐÁP` quay lại đúng hiện tượng mở đầu (cùng hình), giải bằng kiến thức vừa giảng, nói rõ bước nào dùng ý nào;
    - trả lời thẳng câu hỏi mở đầu bằng **đáp án cụ thể** (số có nguồn), rồi gọi tên nó bằng kiến thức vừa học; số mở và kết **nhất quán**;
    - **dòng cuối nghe như kết**: câu kết luận ≤ ~15 từ, khẳng định, mở bằng từ khép lại ("Vậy…", "Nói gọn lại…", "Đó là lý do…"); không ý mới, không câu hỏi, không "tiếp theo".

### Bước khó và chuỗi "vì sao"

**Bước khó** (khái niệm mới, giải phẫu định nghĩa, chuyển ví dụ → ký hiệu, chuyển sang đề thi): tách nhiều dòng, mỗi dòng một ý, sau ý nặng nhất một dòng ngắn để kịp nạp. Đánh dấu "BƯỚC KHÓ" trong dàn ý và `visual`.

**Chuỗi "vì sao" là bước khó nhất, chậm nhất**:
- **mỗi mắt xích một dòng** (≤ ~12 từ, 0–1 chỗ ngắt), có con số hoặc dấu cụ thể nhìn thấy trên hình, rồi một dòng nói lại bằng lời thường;
- **ít nhất 2 beat**, cắt ý khác để bù;
- "chậm" = **chia nhỏ nhịp**, không phải nói chậm: thêm dòng, giới thiệu từng thành phần riêng, có câu hỏi dẫn ("Còn bên trái thì sao?"), có câu chốt; được đặt `lineGap` ≤ 0,8;
- lập luận **đi thẳng từ thứ học sinh nhớ** (công thức, định luật hiện trên màn hình), không vòng qua con số trung gian. Mẫu đã được chốt: gói môn.

## Phần nên có (khuyến nghị — dùng khi hợp, đừng ép)

- **Cách hiểu sai phổ biến** (`GỐC RỄ` hoặc `BẪY THƯỜNG GẶP`): khi chủ đề có cách nghĩ sai mà học sinh hay mắc. Đưa nó ra như một cách nghĩ hợp lý, kể bằng lời thường như học sinh vẫn nghĩ; cho thấy trên hình nó dẫn tới đâu; rồi cho nó vỡ bằng một phản ví dụ nhìn thấy được. Không chế giễu, không "nhiều bạn sai". Đây là cách có bằng chứng mạnh nhất để người xem hiểu thật, nhưng chỉ dùng khi cách hiểu sai có thật — không dựng một cách hiểu sai để có mà phá.
- **Câu hỏi đoán** (1–2 lần mỗi video), ngay trước khoảnh khắc "à ra thế" hoặc trước khi lật cách hiểu sai. Để không sượng:
  - hỏi **cụ thể, trả lời được bằng mắt** trên hình đang có, 2–3 khả năng hiện sẵn trên hình (hai điểm, hai đường): "Điểm nào cao hơn?", "Đi tiếp thì lên hay xuống?". Không hỏi mở ("Theo bạn thì sao?");
  - viết như người giảng tự đặt câu hỏi, không xưng hô, không câu mồi ("Câu trả lời sẽ khiến bạn bất ngờ");
  - dòng câu hỏi có `pauseAfter` 1–2 s; hình trong khoảng nghỉ chỉ làm sáng lần lượt các khả năng, không lộ đáp án;
  - đáp án tới **ngay dòng sau**, bằng hình trước, lời sau;
  - B2 nghe thử riêng dòng câu hỏi: giọng không lên ở cuối câu, nghe ngang → đổi thành câu dẫn khẳng định ("Để ý điểm bên phải.").
- **Ý để dành bài sau**: nói qua trong một beat ngắn (≤ ~15 s) **trước** phần đề thi/giải đáp, ngay chỗ nó tự xuất hiện trên hình: hiện tượng trên hình + tên gọi + "bài sau sẽ nói rõ". Không giải thích dở dang, không đặt ở dòng cuối.
- **Beat "dừng lại"** sau ý then chốt: nói lại ý đó bằng lời thường và một góc nhìn khác của cùng hình.

### Nhãn `section`

`HIỆN TƯỢNG` · `CÂU HỎI` · `GỐC RỄ` · `TRỰC GIÁC` · `BẢN CHẤT` · `ĐỊNH NGHĨA` · `CÔNG THỨC` · `VÍ DỤ` · `TRONG ĐỀ THI` · `BẪY THƯỜNG GẶP` · `GIẢI ĐÁP` · `TỔNG KẾT`
Chỉ `TRONG ĐỀ THI`, `BẪY THƯỜNG GẶP`, `GIẢI ĐÁP` hiện cho người xem (thẻ mở beat ~1 s); còn lại dùng nội bộ.

**Video bài giảng** (có `"phan"`) dùng các đề mục: `KHỞI ĐỘNG` · `KIẾN THỨC` · `MINH HOẠ` · `THỰC TẾ` · `KIỂM TRA NHANH` · `NHẮC LẠI` · `DẠNG BÀI` · `TỔNG KẾT` (đề mục lớn, có thẻ đánh số I, II, III… ở beat đầu mỗi phần) và `VÍ DỤ MẪU` · `TỰ LÀM` · `LƯU Ý` (đề mục nhỏ trong một phần, thẻ không số). Các nhãn cũ vẫn dùng được bên trong một phần khi cần (`TRONG ĐỀ THI`, `BẪY THƯỜNG GẶP`).

## Style

Ưu tiên khi xung đột:
1. **Bản chất và làm được**: trả lời được "vì sao"; câu chốt là *lý do*, không phải công thức lặp lại. Video bài giảng thêm: đúng và đủ chuẩn SGK, học xong làm được bài.
2. **Dễ hiểu**: học sinh trung bình xem một lần là hiểu; mỗi beat một ý mới; thuật ngữ giải thích ngay lần đầu.
   - **Lời định nghĩa** (câu nói *X là gì*, câu giải thích lần đầu một khái niệm): dùng từ học sinh THPT dùng hằng ngày. Thuật ngữ SGK là thứ cần dạy: nói nghĩa bằng lời thường **trước**, rồi mới gọi tên. Từ hiếm, từ chuyên ngành ngoài bài, từ văn chương bay bổng (Văn: "dư ba", "chằn chặn", "hàm súc"; Sử: "thiết chế", "tập quyền hóa"…) **không đứng trong câu định nghĩa**; được dùng sau đó khi phân tích, nếu cần. Phép thử: một học sinh trung bình nghe một lần có nói lại được bằng lời của mình không. Người xem thật chê (10/11/2026): từ hay nhưng khó hiểu khi đặt vào định nghĩa.
3. **Minh hoạ để giải thích, không để trưng**: beat nào cũng có hình; ưu tiên hình chuyển động/biến đổi nhưng ít thay đổi, mỗi thay đổi chậm và có nghĩa. Hình nói, chữ chỉ ghi chú.
4. **Thực tế**: mở và kết bằng hiện tượng thật; giữa video neo vào chính ví dụ xuyên suốt.
5. **Không cố gây cười**: ví dụ đơn giản, nói thẳng; không câu đùa, so sánh bất ngờ, tình huống hài.
6. **Không lan man, nhưng không vội**: beat nào bỏ đi mà người xem không hiểu kém đi → cắt; mọi bước suy luận nói thành lời; một video chỉ **một ý bản chất chính** + 1–2 hệ quả (video bài học: các mục của thẻ xoay quanh một ý ghi ở dòng "Xoay quanh" của Bảng nội dung).

**Mạch nhân quả giữa các beat**: mỗi beat mở bằng lý do nó tồn tại so với beat trước — "nên…", "nhưng…", "vậy thì…", "còn… thì sao?" — không "tiếp theo", "bây giờ ta sẽ".

**Giọng văn**: trung tính, không xưng hô ("bạn", "các em", "mình", "chúng ta", "tôi"); câu khẳng định hoặc câu hỏi không chủ ngữ. "Người ta" (chủ ngữ chung, như "người ta gọi là…") không phải xưng hô, được dùng. Giọng giảng mang tính tài liệu: điềm tĩnh, rõ, có nhấn nhá — như phim tài liệu khoa học kể cho người đang tò mò. Không dồn dập, không quảng cáo, không rào đón, không "rất dễ thôi".

## Quy tắc từng trường

### `text` — chữ mới hiện trên hình ở dòng này

Không có dải phụ đề ghi chú; chữ nằm **trong cảnh, cạnh thứ nó nói tới** (người xem học tốt hơn khi chữ đặt sát hình liên quan và khi màn hình không in lại câu đang đọc).
- Mỗi chữ phải **gắn với một vật trên hình**: nhãn kết quả cạnh thứ sinh ra nó ("$f'(2) = 3$" cạnh điểm), dấu/biến đổi trên công thức đang có, chú thích một thành phần. `visual` ghi rõ `text` dòng N gắn vào đâu.
- **Có `text` khi dòng chốt một kết quả nhìn được** (số, dấu, ký hiệu, kết luận); **`""`** khi dòng chỉ dẫn dắt, chuyển ý, hỏi, hoặc hình đã nói đủ. Dòng cuối beat: `keyword` hiện → `text` để `""`.
- Nhãn thường ưu tiên ký hiệu, số, mũi tên: "0,81 s → 44 km/h", "$\Delta t \to 0$". Nhãn thường dùng tối đa khoảng 35 ký tự, bỏ dấu chấm cuối và tránh lặp lời dẫn. Trích dẫn giữ nguyên câu chữ và dấu câu của nguồn.
- **Một thông tin chỉ nằm một chỗ**: nhãn/trục đã có số thì `text` không ghi lại.
- **Mũi tên → chỉ đúng nghĩa & Chuẩn hóa Unicode (Chống lỗi `$ o$)**: Trong các môn Xã hội (Sử, Địa, Văn, KTPL) hoặc khi diễn giải bằng văn bản, BẮT BUỘC dùng trực tiếp ký tự Unicode `→` (hoặc `->`). TUYỆT ĐỐI CẤM gõ `$\to$` trong văn bản thường vì JSON parser sẽ nuốt `\t` thành TAB và hiển thị lỗi dị dạng `$ o$`. Trong các môn Tự nhiên (Toán, Lý, Hóa), nếu dùng LaTeX thì bắt buộc escape đúng double backslash `"$\\to$"` trong file JSON.
- Chữ hết vai trò thì gỡ (`visual` ghi lúc nào mờ đi). Mỗi frame, chữ mới ngoài câu chốt ≤ ~8 từ.
- Tên đại lượng chú thích **một lần** ở chỗ cố định (tên trục, tiêu đề cột, chú giải ký hiệu), sau đó chỉ dùng ký hiệu. Chú giải đọc lên có nghĩa ("quãng đường $s$ (m)"), không viết tắt kiểu "$s$: m · $t$: s".

**Trích dẫn trên hình:** Khi chính lời nói, câu thơ hoặc tư liệu là đối tượng cần xem, đối chiếu nguyên văn và ghi nguồn trong dàn ý. Ghi `quoteSource` ở dòng có `text` trích nguyên văn. Lời đọc có thể đọc đúng đoạn đó. Ghi phần trích, lúc hiện, lúc tắt và hình đi cùng. Giữ phần trích đến hết lời phân tích về nó. Khi phân tích quan hệ giữa hai câu hay hai cụm, bố trí để người xem đọc được cả hai cùng lúc. Tên người, tác phẩm và bối cảnh có thể hiện ngắn khi giới thiệu. Lời dẫn đọc lại trích dẫn thì ghi rõ trong kế hoạch âm thanh.

### Số và đơn vị

Luật chung cho mọi môn; gói môn có thể thay (vd. Toán: mô hình trừu tượng dùng số trơn).
- **Số liệu thật** (hiện tượng, giải đáp, ví dụ đời thực) **luôn có đơn vị**, là đơn vị người ta dùng ngoài đời cho đúng thứ đó (tốc độ xe km/h, chiều cao m, quãng đường dài km, nhiệt độ °C).
- Chỉ dùng **đơn vị có thật**, chọn tiền tố để số gọn (≈ 0,1–1000): "5 km", không "5000 m". **Không bội số tự chế** ("trăm m", "chục giây"). Không đổi đơn vị qua lại để số đẹp; cần đổi để người xem cảm nhận (m/s → km/h) thì dòng riêng.
- **Đơn vị nói một lần ở chỗ cố định**: tên trục "thời gian $t$ (s)", tiêu đề cột bảng, hoặc câu kiểu SGK "($t$ tính bằng giây, $s$ tính bằng mét)" cạnh công thức. Sau đó số trên trục, nhãn sát trục, ô bảng **không lặp đơn vị**.
- Số đứng riêng, không có trục/tiêu đề nào chú thích (kết quả, đáp án, số liệu thật) → **luôn kèm đơn vị**, số và đơn vị đi liền.
- Cách ghi: ký hiệu đơn vị, không viết chữ ("12,3 m/s", không "12,3 mét/giây"); một khoảng trắng giữa số và đơn vị ("44 km/h", "30 °C"), trừ độ góc ("45°"); dấu phẩy thập phân; tránh số > 4 chữ số (đổi tiền tố hoặc làm tròn); ≤ 2 chữ số thập phân trừ khi chính chữ số đó là điểm cần thấy (10,05). Trong `text`, đơn vị đặt **ngoài** `$...$` ("$v = 12{,}3$ m/s") để cùng font, đứng thẳng.
- Một khung hình giữ tối đa ~3 con số có nghĩa cùng lúc.
- `speak` đọc đơn vị đầy đủ theo cách nói: "bốn mươi ki-lô-mét một giờ", "mười hai phẩy ba mét mỗi giây".

### Hình và số tượng trưng

**Người xem đủ thông minh**: hình/số dùng để tượng trưng **không cần giải thích**. `speak` không nói "đây là mô hình", "để dễ hình dung", "đây không phải số liệu thật"; không có beat riêng cho việc này. Lý do và demo so sánh: `.agents/lessons.md` (10/11/2026).

| Loại | Ví dụ | Nhãn trên hình | `speak` |
|---|---|---|---|
| **1. Hình tượng trưng** | ruộng đất, lưới 10×10 người mini cho "rất nhiều người", đồn lũy, đoàn quân, máy bay đặt lên trục toạ độ | **không** nhãn "mô hình", **không** chú giải tỉ lệ ("1 hình = …") | không nhắc |
| **2. Ảnh minh hoạ người/vật/sự việc có thật** | chân dung nhân vật lịch sử vẽ lại, tờ tiền có thật, cảnh dựng lại một sự kiện có thật | nhãn nhỏ "Ảnh minh họa" ở góc ảnh hoặc góc video | không nhắc |
| **3. Số liệu minh hoạ** | số rõ ràng trừu tượng: toạ độ (40; 60), giá trị $f(x)$ | không gì cả, cứ lấy số đẹp | đọc số bình thường |
| | số dễ bị tưởng là số thật: dân số, giá cả, GDP, quân số, tỉ lệ % | nhãn nhỏ "Số liệu minh họa" ở góc video (khi cần kỹ hơn) | không nhắc |

- **Điều kiện của loại 1**: hình gợi ngay ra sự vật, hoặc lời đọc đã gọi tên nó. Không thoả (hình lạ, người xem không đoán được là gì) → chú thích tên vật như mọi thành phần khác, vẫn không gọi là "mô hình".
  - **Bộ phận trong sơ đồ không phải loại 1**: cơ quan trong cơ thể, bộ phận máy, khu vực trên bản đồ… mà một bộ phận đã có nhãn thì mọi bộ phận lời đọc nhắc tới đều có nhãn (ghi `text` + `at` ở dòng nó được nhắc lần đầu). Hình giản lược tới mức che tên đi không ai đoán được (thanh màu = ruột) cũng phải có nhãn dù lời đọc đã gọi tên (`dung-video` › quy tắc 7).
- **Máy chặn**: `check_script` báo lỗi `[mo-hinh]` khi `keyword`/`text`/`caption` là nhãn "mô hình" ("mô hình", "Mô hình: …", "… mô hình, không phải …", "Mô hình minh hoạ"), và khi `visual`/`show` định ghi nhãn đó (chữ trong ngoặc; câu đang bỏ nhãn như "không nhãn 'mô hình'", "nhãn 'mô hình' tắt" thì không tính); cảnh báo khi nhãn nhỏ không phải "Số liệu minh họa"/"Ảnh minh họa", và khi `speak` giải thích "đây là mô hình", "tình huống giả định"; `check-layout` báo lỗi khi nhãn "mô hình" hiện trên hình.
- **Video dựng trước 10/11/2026** (vd. `ban-chat-dao-ham`, `don-dieu`, `tich-vo-huong`, `toi-uu-lon-nhom`, `vecto-khong-gian`, `cuc-tri-gtln-gtnn`, `demo-giai-doan-2`) còn nhãn kiểu cũ: **không tự sửa** video đó. Chỉ render lại nguyên bản → khi người dùng đồng ý, ghi `"ngoaiLeDaDuyet": {"mo-hinh": "video trước 10/11, giữ nguyên"}`. Người dùng bảo dựng lại → sửa ở B1 theo luật này (lời đọc đổi thì tạo lại audio dòng đó).
- **Nhãn nhỏ** (loại 2, 3): chữ thường 22–24px, Regular 400, màu chữ phụ, độ mờ ~0,75; góc dưới phải video (ngang dải câu chốt) hoặc góc ảnh minh hoạ; tối đa **1 nhãn mỗi cảnh**, hiện từ lúc số/ảnh xuất hiện tới hết cảnh. Ghi trong `visual` ("nhãn nhỏ 'Số liệu minh họa' góc dưới phải, từ dòng 2"), không phải `text`.
- **Vẫn giữ**:
  - số liệu thật (hiện tượng mở đầu, giải đáp) đúng, có nguồn — yêu cầu 1, 12; số minh hoạ không được nói như số thật ("theo thống kê…", ghi năm/nguồn);
  - **không bội số tự chế** để quy đổi: toạ độ dùng số trơn đẹp; cần độ cao/khoảng cách thật thì nói thẳng bằng đơn vị thật ("cao 10.000 m"), không dựng "(đơn vị: 100 m)";
  - **cùng một nhân vật vừa có số thật vừa có số minh hoạ** (vd. Bolt thật → $s=t^2$): đổi hình/cảnh rõ ràng để người xem không gán số minh hoạ cho nhân vật thật, kèm nhãn nhỏ "Số liệu minh họa"; không cần beat giải thích.

### `speak` — lời cho TTS đọc

Nội dung tương đương ý của dòng, đọc tự nhiên. **Không chứa ký hiệu** (`$ \ ^ _ { } = + / ' √ < >`) — script B2 chặn. Ngoại lệ duy nhất: thẻ `<en>…</en>` bọc tiếng Anh đọc nguyên văn bằng giọng Anh (môn Anh, gói `anh.md` › mục 5; trong thẻ được dùng dấu nháy của `don't`). Cách đọc ký hiệu, công thức, tên riêng: **xem gói môn `.agents/mon/<mon>.md`** (mặc định nói theo nghĩa, không đọc chữ cái; các quy tắc phiên âm bắt buộc để Vivibe không đọc sai được script `check_script.py` kiểm tra tự động).

**Viết cho tai nghe**:
- **Ít chỗ ngắt**: mỗi `,` `.` `:` `?` `...` giữa dòng làm giọng dừng ≈ 0,3–0,4 s. Mỗi dòng **≤ 2 chỗ ngắt, nên là 1**; câu ≤ ~20 từ; mỗi dòng thường là một câu. Ít dấu không có nghĩa là dồn chữ: một dòng dài liền một hơi thì giọng tự chọn chỗ thở và có thể ngắt sai. Dòng chứa hai ý thì tách thành hai dòng (Không đọc vội).
- Dấu phẩy chỉ ở ranh giới cụm nghĩa lớn nhất, ngay trước phần quan trọng nhất. Không tách danh từ khỏi phần bổ nghĩa, số khỏi đơn vị.
- **Mỗi chỗ ngắt chỉ có một cách đọc** (27/11/2026, Lý: "Tốc độ giảm đều, nên…" bị đọc thành "Tốc độ giảm, đều nên…"). Giọng TTS ngắt theo cụm từ nó quen, dấu phẩy chỉ là gợi ý. Phép thử: đọc liền chữ cuối vế trước với chữ đầu vế sau. Nếu hai chữ ghép thành một cụm quen ("đều nên", "lại thì", "cũng là", "vẫn phải"), giọng có thể ngắt lệch một chữ và câu đổi nghĩa. Sửa theo thứ tự:
  1. Đưa từ nối lên đầu câu: "**Vì** tốc độ giảm đều, xe chuyển động chậm dần đều."
  2. Kết vế trước bằng chữ không dính được về sau: "Tốc độ giảm **đều đặn**, nên…"
  3. Tách thành hai câu, khi hai vế đủ dài để đứng riêng.
  Không đổi mọi dấu phẩy thành dấu chấm: câu cụt nghe như ghi chép ("Văn nói, không văn viết"). Cùng họ lỗi với "không" dính sang động từ sau (gói `toan.md`). `check_script` cảnh báo dòng nghi ngờ `[ngat:hai-cach]` và đưa vào danh sách nghe thử; đúng hay sai do tai người quyết.
- Không mở câu bằng "Và", "Mà", "Còn" ngay sau một câu hỏi trong cùng dòng.
- **`...` để ngắt rồi nhấn — tối đa 1 lần mỗi beat**, trước cả một cụm trọn nghĩa hoặc sau từ chuyển ý ("Tức là... vận tốc trung bình mười lăm mét một giây."); không đặt giữa cụm chặt ("đo... kiểu gì" ✗).
- Từ chuyển ý ("Vậy thì", "Nhưng", "Tức là", "Để ý") để câu dính thành mạch; chúng cũng tính là chỗ ngắt.
- Không chèn thẻ điều khiển (`<break>`…). Nhịp chỉ đến từ dấu câu và cách viết.
- **Chống đều đều** (13/11/2026, Sinh: "giọng đều đều, dễ buồn ngủ"): giọng TTS đọc mọi câu cùng một khuôn thì nghe như ru ngủ. Trong mỗi beat, câu **dài ngắn xen nhau** (có một câu ngắn ≤ 6 từ chốt ý: "Đó chính là oxygen."), và có **một chỗ đổi giọng**: câu hỏi người xem tự đặt ("Vậy oxygen đi đâu?"), từ chuyển ý đối lập ("Nhưng", "Ngược lại"), hoặc `...` trước chữ chốt. Tránh chuỗi 3+ dòng liền cùng khuôn "X là Y" / "X đi vào Y" (`check_script` cảnh báo `[van-noi:cung-khuon]`). Liệt kê nhiều tên (các lần chuyển thể, các loại lực) thì đi theo cặp thuận–ngược và đổi cách nói từng câu: "Rắn chảy thành lỏng gọi là nóng chảy. / Còn lỏng đông lại thành rắn thì gọi là đông đặc."

**Không đọc vội** (28/11/2026, chung: "thời lượng vẫn thường bị rút ngắn, đọc bị vội"). Số đo trên video Lý 12 bài 4–6: giọng nói 5,3 âm tiết/giây, nghỉ giữa hai câu 0,25 s, tức bằng một dấu phẩy, nên hết câu nghe như hết vế. Ba bài SGK gói trong 4:22 dù trần là 6:00. Gốc rễ: luật cũ chỉ chặn một phía (câu ngắn, ít ngắt, gọt ký tự, trần thời lượng), không luật nào chặn đọc vội. Phép thử: sau mỗi thay đổi trên hình, người xem có kịp **nhìn** nó trước khi lời nói sang ý sau không; sau mỗi ý nặng, người xem có kịp **nghĩ** không.
- **Thời lượng là kết quả của nhịp, không phải chỉ tiêu.** Nội dung cần bao lâu để nói chậm, rõ thì dùng bấy lâu, trong trần thời lượng. Không đủ thời gian thì cắt ý phụ hoặc đề xuất tách video, không nén lời.
- **Nhịp 2 là mặc định** (`src/components/timeline.ts`): 0,45 s giữa hai dòng, 1,0 s giữa hai beat. Kịch bản mới không ghi `"nhip"`.
- **Khoảng nhìn — hiếm, không phải mặc định.** Nhịp 2 đã đủ cho hầu hết các dòng. Ngày 29/11/2026 người dùng nghe so sánh ba bản của cùng một đoạn: nhịp 1 thì vội; nhịp 2 thì "vừa"; nhịp 2 cộng khoảng nhìn 1–1,5 s ở 6/18 dòng thì quá chậm. Chỉ đặt `pauseAfter` 0,5–1 s khi hình **còn đang chạy sau lúc lời dứt** và người xem phải thấy nó chạy xong mới hiểu dòng sau: số chạy tới đích, vật tan hết, đường vẽ xong ở khoảnh khắc "à ra thế". Hình đổi xong trong lúc đang nói thì không cần. Không đặt cho dòng có `show` "giữ nguyên" (`check_script` cảnh báo).
- **Một dòng một ý**: dòng dồn hai ý (định nghĩa kèm số liệu, nguyên nhân kèm kết quả kèm tên gọi) thì tách thành hai dòng. Mỗi chỗ tách có một khoảng nghỉ thật mà không phải thêm dấu phẩy.
- **Đoạn liền hơi**: số âm tiết giữa hai dấu câu. Đo trên 204 đoạn của hai video (Lý, Sử): đoạn ≤ 7 âm tiết giọng không tự dừng lần nào, 8–15 âm tiết tự dừng khoảng 13%, ≥ 16 âm tiết tự dừng 35%, tức giọng tự chọn chỗ thở và có lúc tách một cụm ("nóng | chảy"). Đoạn ≥ 16 âm tiết, thường là câu định nghĩa dài hoặc câu đọc số dài, thì tách dòng nếu nó dồn hai ý, hoặc đặt dấu phẩy ở ranh giới cụm nghĩa lớn nhất ("Nước có nhiệt dung riêng, bốn nghìn một trăm tám mươi…"). `check_script` gom các dòng này vào một cảnh báo `[nhip:lien-hoi]`.
- **Chặn cả hai phía.** Không đổi tốc độ giọng để chữa vội (người dùng 22/10 và 28/11/2026: chỉnh tốc độ dễ thành đọc quá chậm, còn tai hại hơn). Nhịp đến từ chỗ nghỉ và cách chia dòng. Khoảng nhìn chỉ đặt ở chỗ hình thật sự cần xem, không rải mọi dòng: lặng quá thì video rời rạc, người xem sốt ruột. `nhip_doc.py` báo cả hai đầu: tỉ lệ lặng trong phần lời dưới 21% là vội, trên 28% là chậm (mốc chốt bằng nghe so sánh 29/11/2026), và beat nào dồn hơn hẳn hoặc lặng quá so với cả bài.
- **Đo và nghe sau B2**: `py scripts/nhip_doc.py <slug>` in tốc độ nói, tỉ lệ lặng và chỗ giọng dừng thật. `py scripts/nghe_nhip.py <slug>` ghép audio với đúng khoảng nghỉ của video để nghe nhịp trước khi dựng hình; `--nhin "b08-l02=1"` thử khoảng nhìn mà chưa sửa kịch bản (skill `tao-audio` › Bước 3).

**Văn nói, không văn viết** (17/11/2026, Lý 12 Bài 1: "chuyển động của hạt phấn hoa: chuyển động Brao-nơ" nghe rời, không tự nhiên). Lời đọc là **lời giảng**, không phải chữ trên slide đọc to lên. Phép thử: đọc to câu đó như đang giảng cho một học sinh ngồi cạnh — câu nào mình sẽ không nói ra miệng như thế thì viết lại.
- **Không dùng dấu `:` trong `speak`** (`check_script` cảnh báo `[van-noi:hai-cham]`). Mắt đọc `:` như dấu "bằng", tai chỉ nghe một chỗ dừng, nên hai vế rời nhau và mất quan hệ giữa chúng. Nói bằng từ:
  | Văn viết (nhãn) | Văn nói |
  |---|---|
  | Hạt phấn hoa chuyển động ngoằn ngoèo: chuyển động Brao-nơ. | Hạt phấn hoa chạy ngoằn ngoèo như thế, người ta gọi là chuyển động Brao-nơ. |
  | Nước được tạo từ những hạt riêng biệt: các phân tử nước. | Nước được tạo nên từ những hạt rất nhỏ, gọi là phân tử nước. |
  | Đang nóng chảy mà vẫn đun: nhiệt độ tăng hay giữ nguyên? | Đá đang tan mà vẫn đun tiếp, thì nhiệt độ tăng hay đứng yên? |
  | Đúc kim loại: nung chảy rồi rót vào khuôn. | Khi đúc, người ta nung kim loại cho chảy ra rồi rót vào khuôn. |
  | Lời giải là: mọi drone nhận cùng một vectơ. | Lời giải là... mọi drone nhận cùng một vectơ. (báo trước rồi nhấn: dùng `...`, vẫn tính 1 lần mỗi beat) |
- **Gọi tên bằng lời** (P1 "thấy trước, gọi tên sau"): "…, gọi là X", "người ta gọi đó là X", "…, đó chính là X", "Hiện tượng này có tên là X." Không ghép kiểu nhãn `text` ("X: Y", "X — Y").
- **Từ nối không ngắt**: "thì", "là", "nên", "mà", "càng… càng…", "gọi là" nối hai vế mà **không thêm chỗ dừng** — đúng cách để câu liền mạch mà vẫn ≤ 2 chỗ ngắt. Câu ngắn **không** có nghĩa là câu cụt: "Khi nước nóng lên, tốc độ chuyển động trung bình tăng." → "Nước càng nóng thì các phân tử chuyển động càng nhanh."
- **Câu đủ chủ ngữ, không kiểu ghi chép**: "Nguội đi, kim loại đông đặc." / "Làm lạnh hơi để ngưng tụ." → "Để nguội, kim loại đông đặc lại theo hình khuôn." / "Làm lạnh phần hơi đó, nó ngưng tụ thành rượu." Cần chủ ngữ người thì dùng "người ta".
- **Không danh từ hoá**: nói bằng động từ/tính từ. "Sự liên kết giữ đá có hình dạng…" → "Các phân tử bám chặt lấy nhau, nên đá giữ được hình dạng…". `check_script` cảnh báo câu mở bằng "Sự …" `[van-noi:danh-tu-hoa]`.
- **Từ của sách, không của lời giảng** — đổi sang từ thường: "khác biệt ấy" → "khác nhau ở chỗ nào"; "lực đẩy trội lên" → "chúng lại đẩy nhau ra"; "dấu vết gián tiếp" → "không thấy phân tử, nhưng thấy được dấu vết"; "không thể gán một nhiệt độ…" → "không có một nhiệt độ…"; "nhằm", "do đó", "bởi lẽ", "đối với", "được xem là", "hay nói cách khác" → "để", "nên", "vì", "với", "là", "tức là" (`check_script` cảnh báo `[van-noi:tu-van-viet]`). Thuật ngữ SGK cần dạy thì giữ đúng (P0, P4), chỉ đổi phần câu quanh nó. "Xét" trong Toán được dùng khi đang giải bài ("Xét lúc năm giây…").
- **Điều kiện nói một lần rồi giữ ngầm**: "ở áp suất chuẩn", "bỏ qua ma sát" nói ở dòng đầu tiên cần nó, đặt đầu câu; các dòng sau không chèn lại vào giữa câu. "Đun tiếp ở áp suất khí quyển chuẩn, nước sôi khoảng một trăm độ xê." → "Đun tiếp tới khoảng một trăm độ xê, nước bắt đầu sôi."
- **Từ nối mở beat phải đúng quan hệ** ("Mạch nhân quả giữa các beat"): "Nhưng" chỉ khi thật sự đối lập; ý cộng thêm thì "Không chỉ thế, …" / "… còn …"; ý chuyển sang trường hợp khác thì "Còn … thì sao?". Không chèn "Nhưng" chỉ để có từ nối.

**Câu trích đọc nguyên văn** (P0 — đúng nội dung; 28/11/2026, Văn: agent thêm từ nối vào câu thơ, danh ngôn cho "liền mạch"). Chữ của người khác (thơ, văn, danh ngôn, lời nhân vật lịch sử, điều luật, đề thi trích nguyên văn) **không phải lời giảng**. Mọi luật viết `speak` ở trên **không áp** cho nó: từ nối, câu đủ chủ ngữ, ≤ 2 chỗ ngắt, câu ≤ 20 từ, không `:`, đổi từ văn viết, cụm sáo, mỗi chỗ ngắt một cách đọc.
- Dòng đọc câu trích ghi `"docNguyenVan": true` + `quoteSource`. `text` là câu trích, `speak` đọc **đúng từng chữ** của `text`. Chỉ được chỉnh **dấu câu** để giọng ngắt đúng nhịp; không thêm, bớt, đổi hay đảo chữ nào. **Thơ đọc theo nhịp thơ, không theo dấu câu của bản in**: `text` giữ dấu câu gốc, còn dấu câu bên trong `speak` chỉ đặt ở chỗ ngắt nhịp, ghi trong `"nhipTho"` (vd. `"4/3"`; bảng nhịp theo thể thơ ở gói `van.md` › mục 5).
- Lời dẫn và từ nối ("Và", "Còn", "nhưng", "Vẫn con đường ấy…") đặt ở **dòng trước hoặc dòng sau**, không ghép vào dòng trích.
- Câu dài quá một dòng → chia theo câu, vế của chính tác giả, mỗi phần một dòng `docNguyenVan`; không tóm lại.
- Máy kiểm: `check_script` báo lỗi `[nguyen-van]` khi chữ của `speak` khác `text`. Nó cảnh báo `[nguyen-van:chen-chu]` hoặc `[nguyen-van:lech-chu]` khi dòng có `quoteSource` mà lời đọc là câu trích bị thêm hay đổi chữ. Môn Văn: cảnh báo thêm khi câu chưa có trong `references/van/`.

### `caption` (tuỳ chọn)

Phụ đề đầy đủ xuất thành file riêng (`.srt`/`.vtt`) từ `speak` (đã bỏ thẻ `<en>`). Dòng nào `speak` có phiên âm ký hiệu ("ích-không", "f của x") → thêm `caption` viết như phụ đề thường ("Tại x₀, đạo hàm bằng 10."). Hóa: dòng đọc tên chất bằng tên Việt ("natri") → `caption` ghi tên quốc tế ("sodium") (gói `hoa.md` › mục 5). `check_script.py` báo dòng thiếu.

### `keyword`

Ghi `keyword: ""` khi hình và lời đã chốt đủ ý. Chỉ dùng câu chốt trên hình nếu người xem cần giữ lại một kết quả, ký hiệu hoặc kết luận ngắn. Câu chốt tối đa 6 từ, beat hook có thể dùng câu hỏi. Nếu một nhãn ngay cạnh vật đã làm được việc này, dùng `text` ở đó và để `keyword: ""`.

### `scene`, `visual`, `show`, `at` — đủ cụ thể để dựng mà không phải đoán

- **`scene`**: số cảnh (1, 2, 3; ≤ ~3 cả video). Các beat liền nhau cùng cảnh được dựng như một sân khấu liền: vật ở lại và biến đổi, không xoá vẽ lại.
- **`visual`** (beat): mở bằng tên cảnh ("CẢNH 2 — …" lần đầu, "Giữ CẢNH 2." sau đó), rồi tả **trạng thái lúc beat bắt đầu**: bố cục, trục, hàm, thành phần, thứ gì từ beat trước còn ở lại / mờ đi. Đánh dấu "BƯỚC KHÓ". Thay đổi theo từng dòng **không** viết ở đây.
  * **Sân khấu toàn khung** (chi tiết `dung-video` quy tắc 1): tả bối cảnh trải rộng cả khung 1920×1080; không tả kiểu "đặt trong một thẻ/hộp nhỏ ở giữa".
  * **An toàn mép biên**: Các địa danh, công thức hoặc nhãn ở phía biên phải ($x > 1400$px) phải ghi rõ "nhãn dạt sang trái điểm neo" để chống tràn viền cắt cụt chữ.
- **`show`** (dòng): **tối đa một thay đổi chính** trên hình, viết ngắn, động từ + vật + vai trò màu ("điểm (2; 4) sáng màu tăng", "khung soi co về quanh đỉnh", "giữ nguyên"). Thay đổi làm rõ nguyên nhân của con số/kết luận. Hành động dài có thể tiếp qua dòng sau nếu các dòng đang giải thích cùng hành động. Ghi rõ phần tiếp diễn. Tách dòng khi có hai thay đổi độc lập. Bảng/nhãn đổi số thì hình đổi tương ứng trong cùng `show`.
- **`cue`** (dòng, tuỳ chọn): cụm **nguyên văn** trong `speak` mà thay đổi của `show` phải vào đúng lúc giọng nói tới (vd. dòng "Vậy ba là điểm cực đại, còn sáu là giá trị cực đại." + `cue: "giá trị cực đại"` → nhãn đổi khi giọng nói cụm đó, không phải ngay đầu câu). Dùng khi chữ/hình quan trọng nằm ở **nửa sau** câu, hoặc câu nhắc tới hai thứ lần lượt; thiếu `cue` thì thay đổi vào đầu dòng. Hình và lời phải tới cùng lúc: hình vào trước lời thì người xem nhìn mà chưa biết nhìn gì, vào sau thì nghe mà chưa thấy.
- **`at`** (dòng): vật mà `text` gắn vào ("đỉnh (3; 6)", "cột $f(x_0)$", "công thức, dưới mẫu số"); bắt buộc khi có `text`.
- Số liệu cụ thể: hàm, khoảng vẽ trục, toạ độ, giá trị — đúng toán/khoa học (kiểm ở checklist).
- Màu ghi theo **vai trò** ("màu nhấn", "màu leo/hạ", "màu tử/mẫu"), không mã màu.
- Chú thích từng thành phần, ghi rõ chữ sẽ hiện; nhãn trên hình ≤ ~5 từ; thông tin hết vai trò thì ghi lúc gỡ; vật quá gần nhau → ghi cách tách.
- Nhân vật/vật minh hoạ phải có vai trò: ghi nó biểu diễn đại lượng nào, chuyển động theo quy luật nào.
- Giải phẫu định nghĩa: mỗi dòng ghi cụm nào sáng lên và thứ gì trên hình sáng cùng màu.
- Chuyển cảnh bằng bước giải thích được, không phép biến hình. Khi người xem cần đối chiếu toàn cảnh với chi tiết, dùng kính lúp. Khi cần theo vật hoặc đổi điểm nhìn, có thể dịch hay zoom trên cùng cảnh. Ghi rõ mốc nào vẫn thấy được khi camera đổi. Xem thêm yêu cầu riêng của gói môn.
- Không thẻ/tag trang trí.

## Độ dài

- **Video bài giảng** (`"phan"`): `bai-giang` và `luyen-tap` mỗi video **4:00 – 6:30**, `tron-bai` **5:00 – 8:00**. Video bài giảng vượt trần → tách (Khung bài giảng › Chuỗi video), không nói nhanh. Ước tính phần lời: bài giảng ≈ 3300–5600 ký tự `speak`, luyện tập ≈ 2800–5200 (có thêm khoảng tự làm), trọn bài ≈ 4200–6800; ~30–45 beat, không beat nào > 45 s.
- **Video hiện tượng: 2:30 – 4:00** (cả intro/outro). Vượt 4:00 → báo kèm đề xuất ý phụ có thể cắt.
- *Video bài học cũ chưa có `"phan"`* (trước khung bài giảng): **2:30 – 6:00.** Thời lượng thêm dành cho bước giải thích khó và đủ mục của thẻ, không dành cho ý phụ. Vượt 6:00 → đề xuất **tách video** (mỗi phần có hook và lời giải riêng), không cắt mục của thẻ. Lý do trần 6:00: người xem video học tập dừng ở khoảng 6 phút dù video dài bao nhiêu (Guo, Kim, Rubin 2014 — 6,9 triệu lượt xem edX).
- Người dùng yêu cầu khác → theo người dùng. Gói môn được thay ngưỡng (mục "Thay luật chung" của gói).
- Khoảng thời lượng là trần và sàn để soát, không phải đích để nén lời vào (`speak` › Không đọc vội). Ước lượng của `check_script` đã tính khoảng nghỉ của nhịp và `pauseAfter`.
- Giọng Vivibe ≈ 20 ký tự/giây (đo 19–22/10/2026, đo lại 27/11/2026: 20,5) → **≈ 2700–4300 ký tự `speak`** (bài học ≈ 2700–6500). Hiện tượng 8–16 beat, bài học có thể tới ~22; `HIỆN TƯỢNG` ≤ 20 s, `GIẢI ĐÁP` 15–30 s, không beat nào > 40 s. `check_script.py` ước lượng sẵn.

## Checklist (phần `check_script.py` không kiểm được)

Điền **mẫu báo cáo ở mục 0** trước; danh sách dưới đây là chi tiết từng phép thử.

**Bài giảng** (video có `"phan"`)
- [ ] Đủ các phần của `phan` theo Khung bài giảng; đề mục đúng `section`, phần KIẾN THỨC có `tieuDe` theo mục SGK; khởi động có mục lục.
- [ ] Mọi mục K… (bài giảng) hoặc D… (luyện tập) của thẻ có trong video; mọi bẫy T… có ở một trong hai video của chuỗi.
- [ ] Minh hoạ có trường hợp đối chiếu; THỰC TẾ (nếu có) đúng thật, có nguồn.
- [ ] Mỗi dạng: nhận dạng → khung phương pháp → ví dụ mẫu (mỗi bước khớp khung) → tự làm cùng dạng khác số, có `tuLam`, có đáp án. Số của ví dụ mẫu và bài tự làm đã kiểm bằng Python/sympy.
- [ ] Bài tập theo hình thức đề thi hiện hành; tổng kết là sơ đồ dựng từ hình đã có.

**Nội dung**
- [ ] Mọi mệnh đề, công thức, số liệu trong `text` và `visual` đúng; có tính toán thì kiểm bằng Python/sympy, không tính nhẩm. Hình khớp số (điểm nằm trên đồ thị, dấu từng khoảng…).
- [ ] Không kiến thức ngoài chương trình; không dạy công cụ bài khác; không giảng lại bài trước. Thuật ngữ khớp SGK (gói môn).
- [ ] Hiện tượng đúng thật, có nguồn, qua ba phép thử; lý do quan tâm rõ trong 30 giây đầu.
- [ ] `GIẢI ĐÁP` giải đúng hiện tượng đó, đáp án cụ thể có nguồn, số mở–kết nhất quán; dòng cuối khép lại điều mở đầu đặt ra (hoặc kết theo `yeuCau`).
- [ ] `yeuCau` (nếu có): từng ý người dùng nói về cách làm đều có trong video, đúng như họ nói; không bị kéo về khung mặc định.
- [ ] Có hình trung tâm và khoảnh khắc "à ra thế"; các beat trước chuẩn bị đủ cho nó.

**Không nhảy bước**
- [ ] Đã theo dõi người xem từng dòng; không dòng nào dùng thứ chưa giải thích.
- [ ] Chuỗi "vì sao" ≥ 2 beat, mỗi mắt xích một dòng, đi từ thứ học sinh nhớ, có dòng nói lại bằng lời thường.
- [ ] Mọi thành phần giải thích riêng trước khi ghép; mỗi khái niệm mới định nghĩa bằng hình; "A chính là B" được cho thấy.
- [ ] Hình/số tượng trưng: `speak` không giải thích "mô hình", không nói số minh hoạ như số thật; nhãn nhỏ đúng loại (ảnh minh hoạ, số dễ tưởng là thật); cùng nhân vật có cả số thật lẫn số minh hoạ thì có đổi hình. Phần đề thi (nếu có) có đủ bước cầu và hình so sánh.

**Hình và chữ**
- [ ] Một ví dụ xuyên suốt, ≤ ~3 cảnh, không nhân vật trang trí, không phép biến hình lạ mắt.
- [ ] `show`: đúng một thay đổi mỗi dòng, số mới nào cũng có thay đổi trên hình làm nguyên nhân; `text` nào cũng có `at`; beat cùng cảnh nối liền nhau.
- [ ] Phép thử chú thích (P2): mỗi con số có tên đại lượng/đơn vị đọc được ở đâu đó trên màn hình, đúng một lần (số trừu tượng trên trục, hình tượng trưng loại 1 được miễn).

**Lời đọc**
- [ ] Đọc liền câu đầu các beat thành một mạch nhân quả; không câu đùa; giọng tài liệu, không xưng hô.
- [ ] Ở mỗi dấu phẩy, chữ hai bên không ghép thành cụm quen; dòng `[ngat:hai-cach]` đã viết lại hoặc đưa vào nghe thử.
- [ ] Đã đọc to từng dòng như đang giảng: không dấu `:`, gọi tên bằng "gọi là…", câu đủ chủ ngữ, không danh từ hoá, điều kiện không lặp giữa câu (`speak` › Văn nói, không văn viết).
- [ ] Câu định nghĩa và câu giải thích lần đầu một khái niệm chỉ dùng từ thường; không từ hiếm, từ chuyên ngành ngoài bài, từ văn chương bay bổng (Style › Lời định nghĩa).
- [ ] Không đọc vội: thay đổi hình nào cần xem cũng có khoảng nhìn; dòng dồn hai ý đã tách; không nén lời để vừa thời lượng.
- [ ] Câu trích (thơ, văn, danh ngôn, lời nhân vật) có `docNguyenVan`, đọc đúng từng chữ; lời dẫn ở dòng riêng.
- [ ] Câu hỏi đoán (nếu có) cụ thể, trả lời được bằng mắt, có `pauseAfter`, đáp án ở dòng sau, đã đưa vào danh sách nghe thử.
- [ ] Ký hiệu môn học, danh pháp, quy tắc phiên âm: đã đối chiếu chính xác theo gói môn `.agents/mon/<mon>.md`.
