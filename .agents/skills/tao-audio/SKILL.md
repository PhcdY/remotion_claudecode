---
name: tao-audio
description: B2 của pipeline video giải thích bản chất (mọi môn) — tạo giọng đọc từ src/videos/<slug>/script.json bằng Vivibe API (giọng clone của người dùng). Dùng khi kịch bản đã chốt và cần audio, hoặc gõ $tao-audio <slug>.
---

# B2 — Tạo audio từ kịch bản

Đầu vào: `src/videos/<slug>/script.json` (output của B1, đã được người dùng chốt) **và storyboard bản nháp đã được duyệt** (skill `dung-video` › Bước 2b). Video mới chưa qua storyboard → làm storyboard trước, để sửa chữ/lời ở đó khi chưa tốn credit.
Đầu ra: `public/audio/<slug>/` gồm `<beatId>-lNN.mp3` (mỗi dòng 1 file) + `manifest.json`.

Giọng chuẩn: **giọng clone của người dùng trên Vivibe**, gọi qua API bằng `scripts/vivibe_tts.py`. Mọi việc gọi API, chờ, tải, đổi WAV → MP3, ghi manifest đều do script làm — không gọi API tay, không tải file tay.
`scripts/tts.py` (Edge TTS) chỉ để test nhanh, không dùng cho video đăng.

## Yêu cầu giọng đọc

**Tiếng Anh (người dùng chốt 17/11/2026):** dùng **cách 2 — đọc câu tự nhiên chứa từ cần học**, thay cho tạo từ lẻ rồi kẹp giữa lời Việt. Ví dụ “Nghe một câu có từ này: <en>This song has strong beats.</en>”. Khi nghe thử phải soát cả độ căng/bật hơi, chỗ nối, âm sắc và độ to; LUFS khớp chưa chứng minh nghe dễ chịu. Chỗ đổi giọng phải có nhịp thở, không chồm lên nhau: B2 fade mép PCM ngắn 18 ms vào / 30 ms ra, không chồng lời, không cắt độ dài đoạn; chèn nghỉ theo dấu câu 0,24 / 0,42 / 0,60 s. Đây là tham số khởi điểm để nghe duyệt, không coi số đo là chốt chất lượng. Remix từ cache không tốn credit; đổi MIX_VERSION và căn lại words.json. Gặp lỗi ở lời đã duyệt thì quay lại B1, không tự sửa nội dung trong B2/B3. Hướng 1 giữ riêng “happy” và chỉnh prompt chưa được chọn; API công khai chưa xác minh prompt/style riêng (https://www.vivibe.app/api-docs.html), không bịa tham số.

Giọng phải nghe như **một giáo viên đang giảng cho học sinh**: rõ, ấm, có nhịp, có nhấn vào ý chính, ngắt hơi theo cụm nghĩa. Không đều đều kiểu đọc máy, không ngắt giữa cụm từ.
Vivibe không có thẻ chỉnh tông; tông giọng đến từ mẫu clone, nhịp đến từ **`speak` ở B1**: dấu câu đặt đúng cụm nghĩa, câu ngắn, `...` trước chỗ cần nhấn. Đọc sai hay ngắt sai thì sửa `speak` ở B1 rồi tạo lại dòng đó, không chỉnh file audio.
Lúc nghe thử beat đầu (Bước 2), nghe thêm cả beat liền một mạch: thấy **đều đều** (mọi câu cùng một khuôn, không chỗ nào giọng lên xuống) thì quay lại B1 sửa `speak` theo mục "Chống đều đều" của skill `viet-kich-ban`, không đổi `speed` (13/11/2026).

Đã test (19/10/2026, giọng clone): `...` cho cảm giác dừng rồi nhấn vào phần sau — người dùng chọn cách này. Nghe b01 thật: mỗi dấu câu giữa dòng dừng ≈ 0,3–0,4 s, dòng có 3 chỗ ngắt nghe vấp; `...` đặt giữa cụm chặt ("đo... kiểu gì") nghe gãy → quy tắc ngắt nghỉ ở skill `viet-kich-ban`. Thẻ `<break>` bị đọc sai (audio dài gấp đôi). Tách câu thành nhiều lần gọi rồi chèn khoảng lặng thì điều khiển được độ dài nghỉ nhưng không dùng.

## Cấu hình

1. API key: người dùng tự tạo ở vivibe.app/docs/api-keys và tự thêm `VIVIBE_API_KEY=...` vào `.env` ở gốc project (đã gitignore). **Không** hỏi, đọc, in hay ghi key ở bất kỳ đâu khác. Thiếu key thì script báo, nhắc người dùng.
2. **Roster 3 Giọng đọc Chuẩn hóa Vivibe (Hỏi người dùng hoặc đề xuất theo môn)**:
   - `nam - c Bình`: Dứt khoát, logic, chuẩn mực — dành cho các môn Tự nhiên (Toán, Lý, Hóa, Sinh, Tin).
   - `nữ - c Nhi`: Ấm áp, truyền cảm, nhịp nhàng — dành cho các môn Xã hội (Sử, Địa, Văn, KTPL).
   - Môn Tiếng Anh: `--voice` vẫn là một trong hai giọng Việt trên (thuyết minh). Đoạn `<en>…</en>` tự đọc bằng giọng Anh **cùng giới** (`anh-female` / `anh-male`, bảng `englishVoice` trong `scripts/tts_config.json`; ghi đè bằng `--en-voice`). Gói `anh.md` › mục 5.
   Chạy `py scripts/vivibe_tts.py --list-voices` nếu cần xem toàn bộ danh sách giọng. Khi chạy lệnh, truyền giọng bằng `--voice "<tên hoặc id>"`.
3. **Nhiều giọng trong một bài**:
   - Trường `"voice"` ở beat hoặc dòng `lines[i]`: cả dòng đọc bằng giọng đó (phân vai). Nghỉ giữa các dòng vẫn do B3 quyết định.
   - **Hai thứ tiếng trong một dòng** (`<en>…</en>` trong `speak`): script tạo riêng từng đoạn, lưu ở `out/_lam-viec/<slug>/doan-giong/`. Sau đó cân độ to đoạn Anh theo giọng Việt, fade mép 18/30 ms và chèn nghỉ theo dấu câu (0,24 / 0,42 / 0,60 s), ghép thành một MP3. Không crossfade lời nói. `manifest.json` ghi mốc từng đoạn (`segments`), `align_words.py` căn từ trong từng đoạn. Chỉnh cách ghép (`MIX_VERSION` trong `vivibe_tts.py`) rồi chạy lại thì dùng lại đoạn đã lưu, không tốn credit. `--estimate` báo ký tự riêng cho từng giọng.
4. **Từ điển Phiên âm Tập trung (`scripts/phonetic_dict.json`)**:
   - `scripts/check_script.py` tra từ điển để kiểm cách đọc: tên chất Hóa (`hoa` › `ten_chat`: tên quốc tế ↔ tên Việt đọc trong `speak`, ví dụ *acetic acid* ↔ "axit axetic"), chữ viết tắt quốc tế (*ASEAN*, *NATO*), thuật ngữ địa lí (*El Niño* → *En Ni-nô*). Script không tự sửa `speak`: lời gửi Vivibe đúng như B1 đã duyệt.
5. `speed` trong `scripts/tts_config.json` (0.5–2.0, mặc định 1.0) là tốc độ chung. **Giữ 1.0**: chữa vội bằng nhịp (khoảng nghỉ, khoảng nhìn, chia dòng), không bằng tốc độ. Người dùng nhắc lại ngày 28/11/2026: đổi tốc độ dễ thành nói quá chậm, tai hại hơn. Chỉ đổi khi chính người dùng yêu cầu.
   Beat có trường `"speed"` trong `script.json` thì đọc theo tốc độ đó (cache tính theo tốc độ từng dòng). **Không dùng để làm chậm đoạn giải thích**: đã thử 0.85 (22/10) → người dùng: "đừng thay đổi tốc độ nói thuần, cần thay đổi nhịp". Đoạn nào nhanh quá → quay lại B1 chia nhỏ thành nhiều câu ngắn (skill `viet-kich-ban` › câu trả lời "vì sao").

## Các bước

1. **Kiểm tra + báo chi phí:** `py scripts/check_script.py <slug>` (lỗi phải bằng 0; script in sẵn **danh sách dòng cần nghe thử**), rồi `py scripts/vivibe_tts.py src/videos/<slug>/script.json --voice "<giọng>" --estimate`.
   Script duyệt cả kịch bản trước: dòng thiếu `speak` hay `speak` còn ký hiệu toán → dừng, báo người dùng sửa ở B1 (**không tự viết `speak`**).
   Hợp lệ thì in số dòng cần tạo và số ký tự (1 ký tự ≈ 1 credit). Báo người dùng con số này, chờ đồng ý (`trang-thai.json` `"tram": "b2-audio"`, `"dangCho": "giong-va-chi-phi"` — AGENTS.md › Trạng thái).
2. **Nghe thử beat đầu + các dòng cần nghe thử:** `... --voice "<giọng>" --only b01`, và thêm `--only <beatId>-lNN` cho mỗi dòng trong danh sách của `check_script.py`: dòng đọc ký hiệu/tên riêng (cách đọc theo gói môn `.agents/mon/<subject>.md`) **dòng câu hỏi đoán** (giọng phải lên ở cuối câu; nghe ngang → B1 đổi thành câu dẫn khẳng định) và **dòng có chỗ ngắt hai cách đọc** (`[ngat:hai-cach]`: nghe giọng có ngắt đúng chỗ dấu phẩy không, hay lệch một chữ). Người dùng nghe ổn mới tạo phần còn lại. Ngắt sai hoặc đọc tách ký hiệu → quay lại B1 sửa `speak`.
   **Không bỏ bước này, kể cả khi người dùng bảo làm liền tới lúc xem thử.** Tạo b01 + các dòng ký hiệu, đưa người dùng đường dẫn các file mp3 để nghe (`"dangCho": "nghe-thu"`) rồi mới tạo cả bài; có thể dựng hình B3 song song trong lúc chờ. Đã gặp (22/10/2026, giọng nữ - c Nhi, video đơn điệu): bỏ nghe thử, tạo thẳng 58 dòng → nhiều dòng bị trùng, ríu; "h" đọc thành "hắc", "h của hai" dính; "x" nghe không hay → phải tạo lại. Đo tốc độ đọc (ký tự/giây) không bắt được lỗi trùng/ríu, chỉ tai người mới bắt được.
   Đã nghe thử (20/10/2026, giọng nam - c Bình): "x không" ($x_0$) bị đọc tách "x" … "không"; viết "ích-không" thì liền, **nhưng** "không" dính sang động từ phía sau ("ích-không ứng với" nghe thành "không ứng") → B1 phải đặt cụm có "không" ở cuối vế (quy tắc ở `viet-kich-ban`). Nghe lại sau khi đảo câu ("Tại ích-không, đạo hàm bằng mười.") → **đúng**, người dùng xác nhận. Khi nghe thử, vẫn để ý riêng chỗ này.
3. **Tạo cả bài:** cùng `--voice`, không có `--only`. Dòng nào đã có file khớp (cùng giọng, tốc độ, `speak`) thì bỏ qua.
   **Đo nhịp bằng máy**: `py scripts/nhip_doc.py <slug>`. Script in lời đọc với `|` ở chỗ giọng dừng thật, báo `LỆCH?` (dừng cạnh dấu câu mà không trúng, có thể ngắt lệch một chữ), `KHÔNG DỪNG` (có dấu mà giọng đọc liền), `NHANH` (dòng nói nhanh hẳn so với cả bài), `TỰ DỪNG` (dừng ở chỗ không dấu). Đọc từng dòng `TỰ DỪNG`: cụm nghĩa bị tách ("nhiệt | dung riêng", "giảm | đều nên") thì cũng đưa vào nghe lại. Vị trí ước theo âm tiết, sai ±1 chữ, nên đây là danh sách để nghe, tai người quyết.
   **Nghe nhịp cả bài**: `nhip_doc.py` cũng in tỉ lệ lặng trong phần lời (dưới 21% là vội, trên 28% là chậm; chốt bằng nghe so sánh 29/11/2026) và beat nào dồn hơn hẳn phần còn lại. Có beat dồn, hoặc người dùng thấy vội: thử khoảng nhìn bằng `py scripts/nghe_nhip.py <slug> --tu <beat> --den <beat> --nhin "<beatId>-lNN=1,…"`. Lệnh ghép audio đã có với đúng khoảng nghỉ của video, không tốn credit. Nghe ổn thì ghi `pauseAfter` vào `script.json` (audio không phải tạo lại); vẫn vội vì dòng dồn hai ý thì quay lại B1 tách dòng. Đưa file `nghe-nhip/<slug>-nhip2.mp3` (cả bài) vào `nghe-lai` để người dùng nghe nhịp trước khi dựng hình.
   **Nghe lại sau khi tạo cả bài**: đưa lại đường dẫn đúng các file trong bài có đọc chữ cái/ký hiệu, có chỗ ngắt hai cách đọc, hoặc nằm trong danh sách của `nhip_doc.py`, kể cả dòng đã nghe thử ổn (`"dangCho": "nghe-lai"`) — mỗi lần tạo một khác. Đã gặp (22/10/2026): nghe thử ổn, nhưng bản trong bài đọc "f(x)" thừa âm cuối. Dòng lỗi → B1 đổi sang nói theo nghĩa, rồi `--only` dòng đó.
4. Lỗi một dòng: đọc thông báo, báo người dùng. **Không chạy lại ngay để thử** — mỗi lần gửi là một lần trừ credit. Người dùng đồng ý thì `--only <beatId>-lNN`.
5. **Mốc từng từ**: `py scripts/align_words.py <slug>` (bản giọng khác thêm `--audio-dir <slug>-<hậu tố>`) → `words.json` cạnh `manifest.json`, cho `cue` ở B3. Chạy lại mỗi khi tạo lại dòng nào.
6. Báo cáo: số dòng đã tạo / lỗi, số ký tự đã gửi, tổng thời lượng audio (đo bằng `ffprobe` đi kèm Remotion, `node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe`).
   Ước lượng thời lượng video = tổng audio + khoảng nghỉ của B3 (nhịp 2: ≈ 0,45s mỗi dòng, 1,0s mỗi beat, `pauseAfter`, ~5s intro/outro; `nhip_doc.py` in sẵn). Ngoài khung 2:30 – 4:00 (video bài học 2:30 – 6:00) → báo người dùng trước khi sang B3; sửa bằng cách quay lại B1, không đổi `speed` để bù.

## Quy ước file

- Mỗi dòng `lines[i]` của beat `bXX` → `bXX-l{i+1:02d}.mp3`, đọc trường `speak`.
- Script cắt khoảng lặng thừa ở đầu và cuối mỗi file (giữ ~0,05 s), để nghỉ giữa các dòng chỉ do B3 quyết định và đều nhau.
- Không chèn thẻ điều khiển (như `<break>`) vào `speak`. Nhịp trong câu dựa vào dấu câu; nghỉ giữa các dòng/beat do B3 thêm (GAP_LINE, GAP_BEAT).
- Sửa một dòng ở B1 → chạy lại script với **đúng giọng đã dùng cho bài** (xem `voice_name` trong `manifest.json`, hỏi lại người dùng nếu muốn đổi); cache tự nhận ra dòng đổi.
- `manifest.json` giữ định dạng cũ (beat, line, file, hash, text + engine/voice/voice_name/speed) nên B3 không phải sửa. Dòng chưa có audio khớp kịch bản được script báo ở cuối.
- Các trường khác (`section`, `keyword`, `visual`, `title`, `exams`) bỏ qua — chúng dành cho B3.

## Bản giọng khác (không thay bản cũ)

Người dùng muốn thêm một bản đọc giọng khác bên cạnh bản đã có (vd. "làm thêm bản giọng nữ"):
- Tạo vào thư mục riêng: `py scripts/vivibe_tts.py src/videos/<slug>/script.json --voice "<giọng>" --audio-dir <slug>-<hậu tố>` (hậu tố ngắn: `nu`, `nam`…). Không sửa `script.json`, không chép kịch bản ra bản khác.
- Báo số ký tự (`--estimate` cùng `--audio-dir`) trước khi tạo; cả bài một giọng.
- B3 thêm một composition `<slug>-<hậu tố>` đọc audio từ thư mục đó (skill `dung-video` › Bản giọng khác). Thời lượng đo lại theo audio mới, không dùng lại timeline bản cũ.

## Ghi chú

- Không sửa file trong `public/audio/` bằng tay.
- `--force` tạo lại dòng được chọn dù cache khớp; chỉ dùng khi người dùng muốn một bản đọc khác.
- Vivibe chỉ cho một job mỗi tài khoản tại một thời điểm, nên script tạo lần lượt từng dòng (mỗi dòng vài giây). Cả bài nên chạy nền, ghi log ra file trong `out/_lam-viec/` để xem tiến độ.


### Bảng phiên âm Vivibe bắt buộc (Tránh lỗi đọc sai toán học)
- $\vec{OM}, \vec{AB} \to$ Viết gạch nối: `"véc-tơ ô-mờ"`, `"véc-tơ a-bê"` (CẤM viết `"Vectơ O M"` rời khiến Vivibe đọc thành "O me").
- $\vec{j} \to$ Viết `"véc-tơ di"` (CẤM viết `"vectơ gi"` hay `"vectơ j"` khiến Vivibe đọc thành "giây").
- $M', A' \to$ Viết `"mờ-phẩy"`, `"a-phẩy"` (CẤM viết `"M phẩy"` hay `"M'"` khiến Vivibe đọc thành "êm phẩy").
- Điểm đứng cuối câu trước dấu chấm $\to$ Viết `"điểm mờ."` (CẤM viết `"điểm M."` khiến Vivibe bị nuốt âm).
