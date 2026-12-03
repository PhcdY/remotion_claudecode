---
name: dung-video
description: B3 của pipeline video bài giảng và video hiện tượng (mọi môn) — dựng video Remotion từ script.json (B1) — bản nháp + storyboard trước khi có audio, rồi hoàn thiện theo audio trong public/audio/<slug>/ (B2). Dùng khi kịch bản đã chốt và cần dựng/storyboard/sửa/render video, hoặc gõ $dung-video <slug>.
---

# B3 — Dựng video Remotion

Luôn dùng kèm skill `remotion-best-practices` cho mọi chi tiết API Remotion (đo audio, font, Sequence, render…).
Đọc gói môn `.agents/mon/<subject>.md` (trường `subject` của `script.json`, thiếu = `toan`), mục "Mẫu dựng khái niệm" và "Dựng hình": hình chuẩn và component có sẵn của môn đó.
Mục tiêu duy nhất là trải nghiệm người xem; lý do của từng luật ở `.agents/lessons.md`.

## 0. Sáu phép thử — phần hình (đọc trước mỗi lần dựng)

Ba tầng luật và sáu phép thử P0–P5 là **chung** với skill `viet-kich-ban` › mục 0 (đọc ở đó). Tầng 1 = sáu phép thử, CỨNG. Mọi quy tắc khác trong file này là **mặc định** (tầng 2) hoặc **gợi ý** (tầng 3): cách thường đạt phép thử; làm khác thì đề xuất ở storyboard.

| # | Ở B3 nghĩa là | SAI đã gặp | ĐÚNG | Kiểm bằng |
|---|---|---|---|---|
| **P0** | Dựng **đủ** những gì `visual`/`show` ghi; không tự bỏ, không thêm ý | "phép cộng vectơ" trong `visual` bị quên (Toán 26/10) | Đọc lướt `visual` cả bài trước khi dựng (Bước 0); thiếu gì báo trước | đối chiếu `script.json` từng dòng |
| **P1** | **Thấy trước, gọi tên sau**: ký hiệu/công thức/nhãn tên chỉ hiện khi thứ nó gọi tên đã ở trên hình và đã được thấy hoạt động; kết quả của phép ghép hiện ra *từ* các thành phần đã có | Đoạn tô hiện lơ lửng, không biết từ đâu ra (quy tắc 10). Phương trình hiện trước khi thấy hạt nào đổi (Hóa) | Lò xo dãn trước → $F = k\Delta l$ hiện sau, từng ký hiệu sáng cùng màu với vật nó gọi tên | stills từng dòng: chỉ vào từng ký hiệu, nó đã có trên hình chưa |
| **P2** | Lúc nào cũng biết đang xem gì: vật thật có **tên trên vật**, hình mới có lời giới thiệu, thứ trong tiêu đề hiện ở dòng đầu | Hai cốc nước không tên; 15 s đầu chưa thấy bảng tuần hoàn (Hóa 11/11) | Thẻ tên "Sodium (Na)" trên miếng kim loại; b01-l01 là bảng tuần hoàn cỡ lớn | checklist dưới đây |
| **P3** | **Tắt tiếng vẫn hiểu — nhờ HÌNH, không nhờ chữ**: che hết chữ trên stills vẫn thấy giống ↔ hình giống đúng chỗ đó, khác ↔ nhìn thấy khác; **khái niệm mới → hình mới** (vật, bộ phận, lớp mới — không chỉ thêm chữ); số đổi ↔ hình đổi. Không thêm chữ ngoài `text`/`keyword` của kịch bản để "cho dễ hiểu khi tắt tiếng" | Li và Na vẽ y hệt; 70 s chỉ hai quả cầu (Hóa). Văn toàn thẻ chữ (10/11) | Na chảy tròn, chạy nhanh, sủi mạnh; Li giữ miếng, sủi chậm. Số oxi hoá → công thức có số trên từng nguyên tố | dòng "CẦN SOÁT HÌNH" của `check_script` + stills không tiếng, che chữ |
| **P4** | Một khái niệm một tên **trên hình** (nhãn trục, tên nhóm, chú thích) | Trục ghi 1–18 trong khi lời đọc "nhóm IA" (Hóa) | Theo bảng thuật ngữ của gói môn | `check_script`, soát nhãn trong code |
| **P5** | **Chữ đọc được**: không tràn hộp, không đè, đủ cỡ (quy tắc 4), công thức hiện đúng, không cụt mép | Chữ "Na" to hơn ô; công thức lỗi hiện chữ đỏ; "$ o$"; "Thăng L…" | Khung chứa chữ dùng `TextBox` (tự tính cỡ chữ theo hộp, gắn sẵn `data-box`) hoặc component của môn; chữ qua `MathText` | `check-layout` (lỗi: tràn, đè, chữ nhỏ, KaTeX lỗi, công thức chưa dựng, nhãn "mô hình" thừa, gạch ngang trên số; cảnh báo: chữ tràn khung chưa gắn `data-box`) |

**Lối thoát ở B3** (như `viet-kich-ban` › mục 0 › Lối thoát, gồm cả khi người dùng yêu cầu điều trái luật: nêu luật + lý do, đề xuất, hỏi — không làm theo im lặng): `check-layout` báo lỗi mà phép thử vẫn đạt (vd. hai ô bảng cố ý sát nhau), hoặc thấy cách dựng hay hơn quy tắc tầng 2 → ghi vào báo cáo kèm frame + lý do, đề xuất ở storyboard; người dùng duyệt mới giữ. Gặp hình không quy tắc nào nói tới → đề xuất ở storyboard, không đoán.

**Thực đơn hình (tầng 3 — gợi ý, hoặc tự đề xuất ở storyboard)**: khái niệm mới cần một thay đổi nhìn thấy được của riêng nó. Hay dùng:

| Loại khái niệm | Hình hay dùng |
|---|---|
| Quy tắc có nhiều trường hợp | mỗi trường hợp một ví dụ khác loại, đặt cạnh nhau, có dòng kiểm (phép cộng, phép thế) dưới mỗi ví dụ |
| Cặp thuật ngữ dễ nhầm | bảng hai cột hiện từng hàng theo lời đọc, tô màu `warn` hàng dễ nhầm |
| Bảo toàn / cân bằng | cái cân hoặc hai cột cao bằng nhau: bên trái hiện trước → lệch; bên phải hiện → cân |
| Quá trình nhiều bước | sơ đồ cố định đủ các bước (khung chỗ hiện sẵn), từng bước sáng dần, bước đã qua mờ nhẹ |
| So sánh hai vật/đại lượng | đặt cạnh nhau cùng tỉ lệ, cùng mốc; chỗ khác được tô và gọi tên |
| "Trông giống nhưng khác bản chất" | hai hình giống bề ngoài; chỗ khác lộ ra ở lớp sâu hơn (kính lúp, hạt, nhãn) |
| Vị trí / phân loại | bản đồ, bảng, trục — vật được đặt vào đúng chỗ |
| Cơ chế bên trong | cửa sổ soi (kính lúp) từ vật thật ra lớp hạt/bộ phận |

Gói môn bổ sung component cụ thể cho từng dòng (vd. Hóa › 6.7).

**Báo cáo B3 phải dán** (mỗi dòng có/không + frame):
```
P0 Mọi thứ trong visual/show đã dựng: có/không · thiếu: …
P1 Không vật/công thức nào hiện trước khi được giới thiệu: … (frame)
P2 Frame đầu b01 có thứ trong tiêu đề: có/không (frame …) · vật thật nào chưa có tên: …
P3 Từng dòng "CẦN SOÁT HÌNH": stills không tiếng, che chữ, vẫn thấy đúng chỗ giống/khác (frame …) · khái niệm mới nào chỉ thêm chữ: …
P4 Nhãn trên hình khớp bảng thuật ngữ: có/không
P5 check-layout: … lỗi · cảnh báo đã soát: …
Ngoại lệ đề xuất: …
```

**Thứ tự (video mới):** B1 chốt kịch bản → **B3 nháp**: dựng hình với thời gian ước tính, xuất storyboard, người dùng duyệt hình (Bước 2b) → B2 tạo audio → **B3 hoàn thiện**: thời gian thật, `check-layout`, render. Sửa hình hoặc chữ ở storyboard thì chưa tốn credit giọng đọc; sửa sau B2 thì phải tạo lại audio dòng đó.

## Đầu vào (contract với B1, B2)

| File | Từ | Dùng để |
|---|---|---|
| `src/videos/<slug>/script.json` | B1 | nội dung: section, keyword, visual, lines[].text |
| `public/audio/<slug>/manifest.json` | B2 | thứ tự + tên file audio từng dòng (chưa cần ở bản nháp) |
| `public/audio/<slug>/<beatId>-lNN.mp3` | B2 | giọng đọc; **độ dài file quyết định thời gian** (bản nháp: ước tính theo số chữ) |
| `style.md` (gốc project) | người dùng | màu, font, layout theo brand 9Study (nền sáng); token ở `src/components/theme.ts` |
| `src/videos/<slug>/FEEDBACK.md` | người dùng | nếu có: đang sửa theo góp ý — sửa **mọi** mục chưa ✅ một lần, cập nhật cột "đã sửa video" |

`speak` **không** dùng trên hình (chỉ cho TTS và file phụ đề). Trên màn hình chỉ hiện `text`, `keyword` và chữ ghi trong `visual`.

## Bước 0 — Kiểm tra đầu vào & Pre-flight Checklist (dừng nếu lỗi)

Trước khi viết code: đọc **mục 0** (sáu phép thử) và gói môn `.agents/mon/<subject>.md` (mẫu dựng riêng của môn: Toán Oxyz, Lý vectơ lực, Hóa bảng tuần hoàn…). Rồi soát nhanh các điểm hay quên — mỗi điểm chỉ có **một** chỗ ghi chi tiết:
1. Khoảng hở, nét không cắt chữ, halo, Đúng/Sai thành hai khối → quy tắc 1.
2. Quá trình / chuỗi biến đổi / đường đi tuần tự: dùng **mũi tên có hướng**, không đoạn thẳng trơn, để thấy chiều diễn tiến.
3. Sang beat mới cùng cảnh: dọn chi tiết tạm của beat trước; ≤ 2 cụm nhãn quanh một vật → quy tắc 1 (vòng đời trạng thái).
4. Chuyển từ vật thật sang sơ đồ trừu tượng: làm mờ/thu nhỏ icon phức tạp, giữ điểm mốc; không nhãn "mô hình" → quy tắc 7.
5. Thẻ chứa chữ: `Card` / `TextBox`, `border-box`, chữ ≥ 36px → quy tắc 4, 8.

**Cổng kiểm duyệt 3 bước trước khi báo xong (Three-Gate Quality Verification)**:
- **Gate 1 (Kịch bản)**: `py scripts/check_script.py <slug>` (0 lỗi).
- **Gate 2 (Không gian & Bố cục)**: `node scripts/check-layout.mjs <id> --draft` (0 va chạm).
- **Gate 3 (Trực quan hóa)**: `node scripts/stills.mjs <id> <frame...>` xuất ảnh tĩnh các mốc chuyển beat để tự soi bằng mắt trước khi render.

- Bản nháp (chưa có audio) chỉ cần bước trên và bước đọc lướt `visual` cuối mục này; các bước manifest dưới đây làm ở bản hoàn thiện.
- Hai file JSON tồn tại và parse được.
- Mỗi dòng trong `script.json` có đúng một mục trong manifest (khớp `beat` + `line`), và file mp3 tồn tại.
- `text` trong manifest khớp `text` trong script. Lệch → kịch bản đã sửa sau khi tạo audio → **yêu cầu chạy lại B2**, không tự đoán thời gian.
- Thiếu file nào thì liệt kê đủ rồi dừng.
- **Đọc lướt `visual` cả bài trước khi dựng** theo quy tắc 8–10 dưới đây. Lỗi cấu trúc (nhiều thay đổi dồn một dòng, số đổi mà hình không đổi, nhân vật không vai trò, khái niệm dùng trước khi dạy, bảng xét dấu…) → báo người dùng **trước** khi dựng, không dựng xong mới báo.

## Bước 1 — Timeline

Video mới dùng `ExplainerVideo` + `explainerMetadata(script)` (`src/components/ExplainerVideo.tsx`, mẫu: `src/videos/lab-thanh-phan/Video.tsx`): gọi `buildTimeline` (đo mp3, đối chiếu manifest, tính frame), nối các beat, audio, intro/outro, cảnh liền mạch. Prop `draft: true` → timeline nháp: mỗi dòng dài ≈ số ký tự `speak` / 20 giây, không có audio, góc phải có nhãn "NHÁP". Không viết lại bộ đo. (Video cũ giữ `Video.tsx` + `timeline.ts` riêng.)

Hằng số (ở đầu `src/components/timeline.ts`):
```
FPS = 30, INTRO = 1.6s, LEAD_IN = 0.3s, TAIL = 1.0s, OUTRO = 2.5s
Nhịp 2 (mặc định): nghỉ 0.45s giữa dòng, 1.0s giữa beat · nhịp 1 ("nhip": 1, video trước 28/11/2026): 0.25s / 0.6s
```
- **Dựng thử một nhịp khác mà không sửa kịch bản** (vd. video cũ đã có audio, muốn xem bản nhịp 2): `npx remotion render <id> "out/_lam-viec/<slug>/thu-nhip/<slug>-nhip2.mp4" --props='{"nhip":2}'`. Hình chạy theo timeline mới vì mọi beat đọc mốc từ timeline. Người dùng duyệt thì bỏ `"nhip": 1` khỏi `script.json` rồi render vào thư mục bài như thường.
- `BrandIntro` chiếm `[0, INTRO)`. Dòng đầu bắt đầu ở `INTRO + LEAD_IN`. Dòng sau = kết thúc dòng trước + `pauseAfter` của dòng trước (nếu có, ≤ 2 s) + nghỉ giữa dòng của nhịp (cùng beat; beat có `lineGap` thì dùng giá trị đó) hoặc + nghỉ giữa beat (sang beat mới).
- Khoảng `pauseAfter` sau câu hỏi đoán: hình chỉ làm sáng lần lượt các khả năng đang hỏi, không lộ đáp án; đáp án vào ở đầu dòng sau.
- Khoảng `pauseAfter` là **khoảng nhìn** (dòng có `show` đổi hình, `viet-kich-ban` › Không đọc vội): thay đổi của dòng chạy tiếp và kết thúc trong khoảng lặng đó (số chạy tới đích, đường vẽ xong). Dựng animation theo `endFrame` của dòng + khoảng nghỉ, không dồn nó xong trước khi lời dứt.
- `BrandOutro` bắt đầu ở end dòng cuối + `TAIL`. `durationInFrames` = mốc đó + `OUTRO`.
- Trường `speed` của beat chỉ ảnh hưởng B2 (độ dài audio); B3 không cần làm gì thêm.

## Bước 2 — Map script.json → màn hình

Áp dụng mục **Thay luật chung** của gói môn cho bảng dưới và quy tắc bố cục. Với Sử, đọc thêm mục 6.1 trước khi tạo ảnh và dựng các lớp chuyển động.

Mỗi beat là một `<Sequence>` từ `startFrame` đến `endFrame`, gồm 4 lớp:

| Trường | Hiện thế nào | Lúc nào |
|---|---|---|
| `section` | **không hiện thường trực.** Chỉ `TRONG ĐỀ THI`, `BẪY THƯỜNG GẶP` và `GIẢI ĐÁP` (có nghĩa với người xem) hiện thành thẻ mở beat: chữ to giữa vùng hình, ~1,2s, rồi biến mất trước khi hình chính vào. Các nhãn khác chỉ dùng nội bộ. **Video bài giảng** (`script.phan` có giá trị): beat đầu của mỗi phần có thẻ đề mục đánh số ("II. Điều kiện đủ", "III. Dạng 1 · Đọc bảng biến thiên"), ~1,6 s, do `ExplainerVideo` tự tính từ `section` + `tieuDe` (`sectionCardLabels`); beat tự nhận `T0` như cũ. | đầu beat |
| `scene` + `visual` | cảnh, bố cục, thành phần của beat | đầu beat |
| `lines[i].show` (+ `cue`) | **thay đổi chính** trên hình ở dòng i | bắt đầu ở `C[i]` (lúc giọng nói tới cụm `cue`; không có `cue` thì đầu dòng). Xem quy tắc 9 để chọn độ dài |
| `keyword` | **câu chốt trên hình khi cần**. `""` → không hiện. Nếu có, đặt trong vùng sạch dưới hình, dùng nền cục bộ khi cần tách chữ | lúc ý của beat vừa rõ, mặc định = `startFrame` dòng cuối |
| `lines[i].text` + `at` | **chữ trong cảnh**: dùng `AutoLabels` cho nhãn neo, đặt trích dẫn ở vùng sạch cạnh người hoặc tư liệu. `""` → dòng không thêm chữ | nhãn thường vào ở `startFrame`; đoạn trích có thể vào theo `cue` nếu kịch bản ghi rõ. Tắt khi hết vai trò |
| audio dòng i | `<Audio>` | đúng `startFrame` của dòng i |

**Chữ trong cảnh (video mới):** `BeatShell subtitle={false}` — không dải phụ đề ở đáy; vùng hình kéo tới y = 1040, câu chốt ở dải 950–1040. Giữ nhãn sát hình liên quan, dùng nguyên văn khi chính trích dẫn là tư liệu cần xem. Phụ đề đầy đủ xuất thành file riêng (Bước 5). Các video dựng trước 23/10/2026 giữ chế độ cũ (`Subtitle`), chỉ đổi khi người dùng bảo dựng lại.
Kịch bản cũ không có `at` → đặt `text` cạnh thứ sinh ra con số/kết luận đó, ghi giả định vào báo cáo.

**Hình đổi đúng lúc lời nói tới (`cue`):** beat nhận `C[i]` = frame giọng bắt đầu nói cụm `cue` của dòng i (bằng `L[i]` nếu dòng không có `cue`) và hàm `cue(i, "cụm")` cho cụm bất kỳ trong dòng — dùng `C[i]` thay `L[i]` làm mốc cho thay đổi của `show`. Mốc từng từ lấy từ `public/audio/<dir>/words.json` (`python scripts/align_words.py <slug> [--audio-dir <dir>]`, chạy sau mỗi lần tạo/sửa audio); thiếu file hoặc bản nháp thì ước tính theo số âm tiết. Cách căn: dò khoảng lặng trong audio (ffmpeg) ở chỗ có dấu câu, chia đều âm tiết giữa các khoảng lặng — sai số ~0,1–0,3 s; thấy lệch rõ khi xem thì báo người dùng (có thể nâng lên nhận dạng giọng nói Whisper, phải tải model ~470MB).

**Cảnh liền mạch:** beat liền nhau cùng `scene` thì hình **không mờ đi rồi hiện lại** ở ranh giới (`ExplainerVideo` tự lo bằng `BeatShell sceneIn/sceneOut`); chỉ câu chốt của beat cũ mờ đi. Vì vậy frame đầu của beat sau phải vẽ **đúng** trạng thái cuối của beat trước: dựng mỗi cảnh thành một component dùng chung cho các beat của cảnh đó, mỗi beat truyền trạng thái (mẫu: `Scene1` trong `lab-thanh-phan`). Vật đã có trên sân khấu thì ở lại và biến đổi (dịch, đổi màu, mờ bớt), không xoá đi vẽ lại. Đổi cảnh (khác `scene`) mới mờ hẳn.

- `text` / `keyword`: tách theo `$...$` → đoạn thường render chữ, đoạn trong `$` render KaTeX inline. Dòng chỉ có công thức → KaTeX display, cỡ lớn hơn.
- `visual`: dựng đúng mô tả. Cụm "khi đọc dòng N" → animation bắt đầu ở `startFrame` dòng N. Mô tả mơ hồ → chọn cách đơn giản nhất và ghi giả định vào báo cáo.
- `visual` vi phạm quy tắc 8–10 dưới đây: nhãn dài → tự rút gọn theo quy tắc 8 và ghi vào báo cáo; còn nhiều thay đổi dồn vào một dòng, số đổi mà hình không có gì đổi theo, nhân vật không có vai trò → **báo người dùng để sửa ở B1** (vì phải chia lại dòng/lời đọc), không tự dựng cho đủ.
- Beat `GIẢI ĐÁP` dùng lại đúng hình của beat `HIỆN TƯỢNG` (cùng component, cùng bố cục) rồi thêm lớp giải thích lên trên, để người xem nhận ra ngay "đây là câu hỏi lúc đầu".
- **Kết có cảm giác kết**: đáp án của câu hỏi mở đầu hiện rõ ở trọng tâm hình. Dòng cuối giữ hình kết quả cho người xem quan sát. Nếu kịch bản có `keyword`, đặt câu chốt gọn ở vùng sạch hoặc dùng bố cục đã duyệt trong storyboard. Giữ khung hết `TAIL` rồi sang `BrandOutro`.
- Màu ghi theo vai trò → `role` trong `src/components/roles.ts` (quy tắc 11).

## Dựng video bài giảng (`script.phan`)

Video bài giảng cần cảm giác chính thống, có đề mục như tài liệu, nhưng phần kiến thức vẫn là hình động. Mọi quy tắc bố cục bên dưới vẫn áp. Thêm:
- **Thẻ đề mục**: tự có (Bước 2). Không tự vẽ thêm tiêu đề phần trong cảnh.
- **Mục lục** (KHỞI ĐỘNG): danh sách 2–4 mục đánh số (`Card`/`TextBox`). Mục nào sắp học thì sáng màu nhấn. Được dùng lại thu nhỏ ở góc cảnh khi chuyển mục, nếu không tranh chỗ hình chính.
- **Khung chuẩn** (định nghĩa, định lí, công thức chính): `Card` viền màu nhấn, chữ qua `MathText`, đặt ở vùng không tranh chỗ hình; ở yên suốt lúc giải phẫu (cụm trên khung và vật trên hình sáng cùng màu, quy tắc 10).
- **VÍ DỤ MẪU và TỰ LÀM — bố cục hai vùng** (ngoại lệ đã chốt của "sân khấu toàn khung"): bên trái là đề và hình của bài (đồ thị, bảng, lược đồ, ngữ liệu, rộng ≥ 45% khung). Bên phải là khung phương pháp ở trên (bước đang làm sáng), lời giải ở dưới, mỗi dòng lời đọc thêm **một** dòng lời giải. Dữ kiện bước đang dùng sáng trên đề/hình cùng lúc. Lời giải dài quá vùng thì dòng cũ cuộn lên mờ dần; không thu nhỏ chữ dưới `MIN_FONT`. Đáp số khoanh bằng viền màu nhấn.
- **Đếm ngược tự làm**: dòng có `tuLam` → đặt `<TuLam from={E[i]} seconds={line.tuLam} />` (`src/components/TuLam.tsx`) ở góc trống của sân khấu. Đề ở yên, không có gì mới hiện trong lúc đếm. Đáp án hiện ở dòng sau.
- **Sơ đồ tổng kết**: dựng từ hình thu nhỏ của các mục đã học (cùng component, cùng màu), nối bằng mũi tên; giữ yên ≥ 3 s ở dòng cuối để chụp màn hình. Không thay bằng bảng chữ mới.
- **Một hình một nghĩa giữa hai video**: video luyện tập dùng lại component, màu, ký hiệu của video bài giảng cùng bài (import từ thư mục video kia, hoặc chuyển vào `src/components/` nếu dùng lần hai).

## Quy tắc bố cục (bắt buộc, khung 1920×1080)

**Mọi video bọc trong `BrandFrame`** (nền, logo, thanh tiến độ theo `style.md`), có `BrandIntro` ở đầu và `BrandOutro` ở cuối.

**Các vùng cố định, không lấn sang nhau:**

| Vùng | Toạ độ y | Chứa |
|---|---|---|
| Logo | 30 – 90, x ≤ 260 | logo 9Study (do `BrandFrame` vẽ), không đặt gì khác vào đây |
| Hình | 110 – 1040 | toàn bộ `visual`, `text` từng dòng, thẻ mở beat, mọi nhãn/chú thích; câu chốt `keyword` ở dải 950 – 1040 |
| Thanh tiến độ | 1074 – 1080 | do `BrandFrame` vẽ |

(Video cũ, chế độ `Subtitle`: hình 110 – 820, câu chốt 730 – 820, phụ đề 860 – 1040.)
Lề trái/phải tối thiểu 90px. Ngoài logo, không có tag/nhãn/cột chữ thường trực — cả khung là sân khấu của hình.

**1. Không chồng lấn, không dính sát & Sân khấu Toàn khung (Hero Stage).**
- **Sân khấu toàn khung**: Hình chính phải chiếm ít nhất 75% vùng khả dụng (xem `AGENTS.md`). `StagePanel` là cách dựng sân khấu có khung. Nếu tranh, bản đồ hay bối cảnh là nền của chính cảnh, có thể để hình phủ khung và giữ vùng an toàn cho chữ. Chọn bố cục ngay khi duyệt storyboard.
- **Chống Tràn Khung & Cắt Cụt Chữ (Zero Cut-off Guarantee)**: Mọi điểm mốc/nhãn neo nằm ở phía bên phải khung hình (x > 1400px hoặc sát mép panel) BẮT BUỘC đặt chữ dạt sang phía Tây (Tây Bắc/Tây Nam) hoặc dùng `anchor: "left"` / `textAnchor: "end"` để thân chữ phát triển ngược vào trong lòng sân khấu. TUYỆT ĐỐI KHÔNG để chữ thò ra ngoài mép bị chém cụt đuôi (như lỗi cụt chữ *Thăng Long*).
- **Mọi văn bản UI trong thẻ/danh sách BẮT BUỘC bọc `<MathText />`**: CẤM hiển thị chuỗi thô `{item.text}` trong JSX; luôn bọc qua `<MathText text={...} />` để tự động hóa giải lỗi escape `\to` thành `$ o$` và hiển thị công thức sắc nét. Trong các môn Xã hội, ưu tiên dùng trực tiếp ký tự Unicode `→` (hoặc `->`).
- Hai thành phần bất kỳ (badge, nhãn, thẻ, dấu `?`, hình) không đè lên nhau và không chạm viền nhau. Khoảng hở tối thiểu **40px** giữa hai khối; nhãn gắn vào một điểm cách điểm đó 16–30px.
  - **Ngoại lệ "lướt qua"** (người dùng chốt 10/11/2026): vật **đang di chuyển** (thuyền trôi, xe chạy, mũi tên hành quân, người đi) lướt ngang qua chữ/vật khác thì chấp nhận được, nếu lướt nhanh (≤ ~0,5 s cho mỗi lần chồng) và **không dừng lại** ở chỗ chồng. Vật dừng hẳn, hoặc chồng lâu hơn, thì vẫn là lỗi.
  - Nhãn bám vật chuyển động giữ **một hướng cố định** suốt đường đi; không đổi hướng, không nhảy chỗ để né thứ chỉ bị lướt qua. Nhãn nhảy chỗ còn khó chịu hơn một lần lướt qua.
  - Vật đang chạy gắn `data-moving` **chỉ trong lúc chạy** (`data-moving={moving > 0 ? "" : undefined}`). `check-layout` khi đó hạ chồng lấn của nó thành cảnh báo "lướt qua"; soát bằng ảnh tĩnh vài frame liền nhau rằng lần chồng thật sự ngắn.
- **Thẻ so sánh Đúng/Sai (Bẫy thường gặp)**: Tuyệt đối không dùng `textDecoration: line-through` gạch ngang qua số hay chữ đơn lẻ (ví dụ `2 ✗`) vì đường gạch cắt ngang thân tạo thành ký tự biến dạng kỳ dị, học sinh không hiểu. Luôn chia thành 2 khối so sánh rõ ràng: Khối Sai (nhãn "SAI ✗", nền đỏ nhạt) và Khối Đúng (nhãn "ĐÚNG ✓", nền xanh lá).
- **Tách bạch vòng đời trạng thái giữa các beat (`State Leakage`)**: Khi chuyển beat trong cùng một cảnh (`scene`), beat mới phải chủ động tắt (`Out(fr, 0)` hoặc set `0`) các chi tiết trung gian của beat trước (nét đứt đi bộ, thước đo, hình hộp, các vector/đường gióng tạm) để tránh tích lũy rác thị giác đè lên các đối tượng mới. Khi có Thẻ bài thi/Bẫy, làm mờ sân khấu phía sau (`stageOp: 0.25`) để thẻ hiển thị trên lớp overlay độc lập, chống các nét vẽ đâm xuyên qua thẻ. Ngoại lệ: vật làm nền liên tục cho beat sau thì giữ (mờ bớt nếu cần).
- **Đường nét không cắt ngang thân chữ / ký hiệu**: Nét vẽ, trục, đường gióng TUYỆT ĐỐI KHÔNG cắt ngang qua thân chữ hay dấu phép toán/ký hiệu. Điểm neo và công thức phải được bố trí ở vùng trời thoáng đãng không có đường cắt ngang.
- Badge/chú thích của một hình (vd. "đúng một khoảnh khắc" trên đồng hồ) đặt **ngoài viền** hình đó với khoảng hở, hoặc nằm hẳn bên trong ở vùng trống, không đặt vắt ngang viền.
- Nhãn không được đè lên **số trên trục**. Điểm đánh dấu nằm trên trục (vd. nghiệm của $f'$) mà che số vạch chia → dời số đó sang phía bên kia trục hoặc ẩn số đó, không để điểm đè lên số.
- Đặt nhãn theo thứ tự ưu tiên: (a) vùng trống xa mọi đường; (b) phía lõm/ngoài của đường cong; (c) kéo ra xa và nối bằng đường dẫn mảnh. Không bao giờ đặt nhãn ngay trên đường đứt nét, đường cong hay điểm khác. Nhãn gắn vào một điểm thì dùng `AutoLabels` (quy tắc 12), không tự đặt toạ độ.
- Mọi chữ nằm trong vùng có đường vẽ đều có **viền nền** (halo) cùng màu nền, dày 6–8px (`paint-order: stroke` cho SVG, `text-shadow` nhiều lớp cho HTML), để chữ không lẫn vào nét vẽ.
- Hai nhãn cùng hiện một lúc quanh một điểm hoặc một đường dọc: tách hẳn sang hai phía, không xếp chồng.

**2. Kim, con trỏ, đường thẳng không được đè lên chữ.**
- Đồng hồ/thước đo: số ghi **ngoài** vòng vạch chia, kim **ngắn hơn** vòng vạch, nên kim không bao giờ cắt qua số. Giá trị kim chỉ được hiện rõ ở chỗ khác (số lớn giữa mặt đồng hồ).
- Đồ thị: nhãn hàm số, nhãn điểm, nhãn giá trị đặt ở vùng trống mà đường cong, tiếp tuyến, điểm di chuyển **không đi qua** trong suốt beat (kiểm theo cả quỹ đạo, không chỉ một frame).

**3. Cân bố cục theo từng thời điểm.**
- Ở mọi frame, cụm hình đang hiện phải cân trong vùng hình. Không để một nửa vùng hình trống quá ~1 giây.
- Thành phần xuất hiện muộn (thẻ, bảng, dấu `?`): thiết kế vị trí cho **trạng thái cuối** trước, rồi cho cụm đang có **dịch dần** (`interpolate`/`spring`) từ vị trí giữa sang vị trí cuối đúng lúc thành phần mới vào.
- Mỗi beat có một trọng tâm thị giác. Các thành phần phụ nhỏ hơn và ở rìa.
- **Liệt kê nhiều ý** (các ý, điều kiện, nguyên nhân, đặc điểm hiện lần lượt; mọi môn). Người xem thật chê (10/11/2026): các khối ý hiện chồng lên nhau, không thấy bố cục.
  - Đếm đủ số ý của cả beat/cảnh **trước khi** dựng ý đầu; chia sẵn chỗ cố định cho từng ý theo trạng thái cuối (hàng ngang, cột dọc, lưới 2×2, hoặc gắn lên từng bộ phận của hình trung tâm — ưu tiên cách này).
  - Ý mới hiện vào **chỗ trống của nó**, không đè, không che ý cũ, không bật ra ở cùng một toạ độ. Khung chỗ trống (viền đứt, số thứ tự mờ) có thể hiện sẵn từ đầu để người xem biết sẽ có mấy ý.
  - Ý đã nói xong thì mờ nhẹ (dim) chứ không bị che; ý đang nói sáng màu nhấn.
  - Các khối cách nhau ≥ 40px (quy tắc 1); chữ trong khối theo quy tắc 4. Không đủ chỗ → gộp ý hoặc chia sang beat sau, không thu nhỏ, không xếp chồng.
  - Mỗi khối ý gắn `data-box`, chữ bên trong gắn `data-text`, để `check-layout` bắt được khối chồng khối.

**4. Cỡ chữ tối thiểu.**

| Loại chữ | Tối thiểu |
|---|---|
| Câu chốt `keyword`, thẻ mở beat | 56px |
| `text` của dòng (kết quả chính đặt trong cảnh) | 44px |
| Phụ đề (chỉ video cũ) | 52px (dòng chỉ có công thức: 48px) |
| Badge, nhãn, chú thích, chữ trong thẻ | 36px |
| Số trên trục, vạch chia đồng hồ | 28px |

Thiếu chỗ thì bớt chữ hoặc bớt thành phần, không thu nhỏ chữ dưới mức này.

Các mức trên có **một nguồn duy nhất**: `MIN_FONT` trong `src/components/theme.ts` (check-layout đọc từ đó). Không gõ số px nhỏ hơn ở bất cứ đâu.

**Độ rõ của chữ trên hình:** Kiểm trên ảnh render và khi chạy qua đoạn camera hoặc nền đang di chuyển. Ưu tiên đặt chữ trực tiếp trên vùng sạch của nền gốc. Dùng nét và màu đủ đậm, kiểm dấu tiếng Việt trong font đã chọn. Khi nền đổi sáng tối dưới chữ, dời nhãn sang vùng sạch và nối bằng đường dẫn hoặc thêm một mảng nền nhỏ, đủ đặc, vừa với cụm chữ. Chữ cần đọc giữ độ đậm ổn định trong thời gian đọc. Chỉ dùng fade ngắn lúc vào hoặc ra. Soát cả câu chốt trên nền cảnh và các khung thu nhỏ như khi xem trên điện thoại.
- Với font trích dẫn từng lỗi dấu, ưu tiên một tệp font local có đủ ký tự Việt, kèm giấy phép. Chờ font nạp xong trước khi render. Soát các chữ có dấu kép trên khung trích từ MP4.

**Chữ trong hộp — luôn hai giới hạn cùng lúc** (đã gặp 11/11: sửa "chữ to hơn ô" bằng giới hạn trên, chữ thành 15–23px):
- Cỡ chữ tính bằng `fitFont` (`src/components/fit.ts`): vừa hộp **và** không dưới `MIN_FONT` của loại chữ. Không viết `fontSize: size * 0.42` trơn.
- `fitFont` trả `fits: false` (hộp quá nhỏ để thoả cả hai) → xử lý **rõ ràng**: đưa chữ ra ngoài có đường dẫn, xuống dòng, bỏ dòng phụ, hoặc nới hộp. Không lặng lẽ thu nhỏ chữ, không để chữ tràn.
- Nhiều dòng chữ trong một khối (ô nguyên tố, thẻ, nhãn dưới cốc): xếp theo **chiều cao chữ thật** (`blockHeight`) cách nhau ≥ `TEXT_GAP`, không đặt `top` theo % cố định.
- **Component dùng chung** (trong `src/components/`): phòng lab của nó có frame dựng component ở **cỡ nhỏ nhất và lớn nhất** tài liệu cho phép (và chữ dài nhất có thể); `check-layout <lab> --frames …` 0 lỗi ở các frame đó mới được dùng. Sửa component → chạy lại.

Vật minh hoạ cũng có cỡ tối thiểu: vật chính (người chạy, quả bóng…) cao ≥ 140px, vật phụ (xe đạp, biểu tượng) ≥ 100px, đủ để nhận ra trong một cái liếc. Không đủ chỗ cho cỡ đó → bỏ vật phụ, không vẽ bé.
Ngoại lệ: **nhóm vật tượng trưng** (đám đông, lưới 10×10 người mini, dãy thửa ruộng) tính cả cụm là một vật (≥ 140px); từng icon trong cụm ≥ 40px.

**5. Mỗi thành phần phải có nghĩa với người xem.**
- Trước khi đặt bất kỳ thứ gì lên màn hình, trả lời: *người xem cần nó để hiểu điều gì?* Không trả lời được → bỏ.
- Không có thẻ/tag trang trí, không thẻ thông số đứng riêng một góc. Chỉ số phụ (mức phóng to, giá trị đang chạy…) chỉ dùng khi nó **gắn ngay cạnh** thứ nó mô tả (vd. "×10" sát ô kính lúp, "4,01 m/s" sát cát tuyến), và chỉ khi lời đọc đang nói tới nó.

**6. Biến đổi phải có mốc tham chiếu.**
Người xem phải nhận ra *cái gì đang thay đổi*. Nếu khung nhìn đổi mà không có mốc, hình sẽ trông như bị biến dạng.
- **Phóng to để đối chiếu toàn thể với chi tiết** dùng **kính lúp** (vd. giải thích tiếp tuyến, giới hạn, "rất gần"):
  - hình gốc giữ nguyên, đường cong vẫn cong rõ;
  - trên hình gốc có một khung nhỏ đánh dấu vùng đang soi, khung này **co dần** quanh điểm;
  - một ô phóng to lớn (kích thước cố định) nối với khung bằng hai đường dẫn, hiện nội dung bên trong khung;
  - trong ô có lưới và vạch chia ghi số, các số đổi theo mức phóng (2 → 2,1 → 2,01), mức phóng ghi sát ô.
  
  Không zoom bằng cách đổi miền vẽ của chính đồ thị mà bỏ hết trục và lưới.
- **Dịch hoặc zoom để theo vật hay chuyển điểm nhìn**: giữ một mốc như vạch đường, cửa sổ, địa danh hay mép hiện vật để người xem nhận ra vẫn là cùng cảnh. Khi đổi tỉ lệ đồ thị, giữ trục và vạch chia có số.
- **Ảnh dùng để diễn hoạt**: chọn khung rộng đủ vùng đệm, kiểm độ nét ở khung cận nhất. Tách phông và các vật cần di chuyển hoặc che khuất. Ảnh tư liệu và hiện vật có thể giữ nguyên rồi soi đúng vùng trên ảnh gốc. Chữ và đường dẫn là lớp riêng để bật, tắt theo lời.
- **Trích dẫn và nhãn**: đặt phần trích ngay cạnh người, vật hay chi tiết liên quan và hiện theo nhịp đọc. Giữ phần trích rõ nét suốt đoạn phân tích. Hai câu đang được đối chiếu cùng nằm trên hình cho tới hết lời đối chiếu. Với chân dung tư liệu, có thể đổi khung nhẹ quanh khuôn mặt, giữ ảnh đúng nguồn. Nhãn định danh tắt sau khi đã đọc nếu màu, hình dáng hoặc vị trí đủ để tiếp tục nhận ra vật.

**7. Mọi thứ trên màn hình đều có chú thích.**
Phép thử chú thích (thuộc P2): **chỉ nhìn khung hình**, người xem vẫn biết từng con số, ký hiệu, hình là gì. Không biết → thiếu chú thích: thêm tên ngắn gắn trên vật (mỗi thứ một lần, ≤ ~5 từ — xem mục "ít chữ" khi soát stills), không thêm câu giải thích. Đây không phải P3: P3 che chữ đi và soát hình.
- **Hình tượng trưng** nhìn là nhận ra hoặc lời đọc đã gọi tên (ruộng, đám đông người mini, máy bay trên trục) → được miễn chú thích; không nhãn "mô hình", không chú giải tỉ lệ (skill `viet-kich-ban` › Hình và số tượng trưng).
  - **Không miễn** khi (a) hình là bộ phận trong một sơ đồ mà bộ phận cùng loại bên cạnh đã có nhãn (tim có nhãn thì ruột, phổi cũng có — thiếu một cái là người xem tưởng nó không quan trọng hoặc không biết nó là gì), hoặc (b) hình giản lược tới mức che tên đi không ai đoán được (một thanh màu là "ruột", một hình tròn là "phân tử"). Lời đọc gọi tên lướt qua một lần không thay được nhãn cho hình đứng lâu trên màn hình. Đã gặp: Sinh 13/11/2026.
- **Nhãn nhỏ "Ảnh minh họa" / "Số liệu minh họa"** (chỉ khi `visual` ghi): 22px, Regular 400, `colors.muted`, độ mờ 0,75; góc dưới phải video (`right: 100`, `top: 1000`, ngang dải câu chốt) hoặc góc ảnh minh hoạ; gắn `data-text="note"` (`check-layout` cho phép cỡ 22px, không tính vào số chữ mới); không đặt bằng `AutoLabels`; tối đa 1 nhãn mỗi cảnh, hiện tới hết cảnh. Mẫu: `src/videos/demo-tuong-trung-moi/scene.tsx`.
- Trục, thước đo: tên đại lượng + đơn vị ở đầu trục ("quãng đường $s$ (m)", "thời gian $t$ (s)"), không chỉ "m" hay "s".
- Con số hiện trên hình: theo skill `viet-kich-ban` › Số và đơn vị — đơn vị nói một lần ở tên trục/tiêu đề cột/câu "($t$ tính bằng giây)", số sát trục và ô bảng không lặp đơn vị; số đứng riêng (kết quả, đáp án, số liệu thật) luôn kèm đơn vị, số và đơn vị liền nhau, cách một khoảng trắng; đơn vị viết ngoài KaTeX cho cùng font. Tên đại lượng ở tiêu đề cột ("Vận tốc trung bình (m/s)", không chỉ "Trung bình") hoặc bằng ký hiệu đã chú giải ($v$, $\Delta t$), **không viết lại cả cụm tên ở mỗi nhãn** (quy tắc 8).
- Công thức xuất hiện lần đầu: ký hiệu được chú giải bằng cụm đọc lên có nghĩa (tên trục "quãng đường $s$ (m)", hoặc "$s$ là quãng đường"). Không dùng chú giải viết tắt kiểu "$s$: m · $t$: s".
- Đoạn tô màu, mũi tên, vạch nhấn: có nhãn nói nó biểu diễn gì ("rơi thêm 15 m trong 1 s"). Màu dùng lại ở beat sau với cùng nghĩa thì giữ cùng màu.
- Điểm, vật minh hoạ (quả bóng ở các thời điểm): mỗi cái cần thiết có nhãn; vật trùng hoặc quá gần nhau thì bỏ bớt hoặc dàn ra, không xếp chồng — mọi vật này cũng gắn `data-mark` để `check-layout` bắt được chồng lấn.
- Chú thích tuân theo quy tắc 1 (không đè, có halo) và quy tắc 4 (cỡ chữ tối thiểu). Thiếu chỗ → bớt thành phần, không bỏ chú thích.
- `visual` trong kịch bản thiếu chú thích cho một thành phần → vẫn thêm chú thích theo đúng toán, ghi vào báo cáo; thấy cần đổi `text` thì báo người dùng (không tự sửa kịch bản).

**8. Ít chữ trên hình.** Người xem nhìn hình, không phải đọc.
- Nhãn ≤ ~5 từ, ưu tiên ký hiệu/số + đơn vị/mũi tên: "0,81 s · 44 km/h", không phải "đoạn 60 → 70 m: 0,81 s · tốc độ ≈ 44 km/h".
- **Không lặp thứ đã nhìn thấy**: vạch chia đã ghi 60, 70 thì nhãn đoạn tô không ghi lại "60 → 70 m"; `text` của dòng đã ghi số thì nhãn khác không ghi lại số đó. Một thông tin — một chỗ.
- **Gỡ thông tin hết vai trò**: badge/nhãn lời đọc không còn nói tới (vd. "vận tốc trung bình cả bài" khi đã sang đoạn 60–70 m) mờ đi trong ~0,5 s. Chỉ giữ thứ đang nói tới và mốc tham chiếu cần thiết.
- **Chữ nằm gọn trong khung chứa** của nó (thẻ, ô bảng, khung hình bên trái…), không tràn ra ngoài viền. Nhãn dài hơn khung → rút chữ hoặc đặt nhãn ra ngoài khung hẳn, có đường dẫn.
- Vật vẽ bằng `div` mà không có chữ (bảng ô, sơ đồ khối) gắn `data-extent` để `check-layout` tính nó vào độ cân khung (không tính chồng lấn).
- **Mọi khung chứa chữ gắn `data-box`** (chữ bên trong gắn `data-text`) để `check-layout` đo được tràn. Khung tự vẽ (ô bảng, thẻ tên, ô sơ đồ) dùng `TextBox` (`src/components/TextBox.tsx`): cỡ chữ tự tính theo cỡ hộp (`fitFont`), không gõ `fontSize` tay. Khung chưa gắn `data-box` mà chữ tràn → `check-layout` vẫn cảnh báo (cả `<text>` SVG nằm trên `<rect>`).
- **Thẻ (Card, SideCard, Bẫy, Tổng kết)**: dùng `Card.tsx` (bo góc 24px, viền panel, shadow nhẹ) hoặc `TextBox`; `boxSizing: "border-box"`; rộng đủ bao trọn công thức dài nhất (thường ≥ 620–680px), dòng quan trọng `whiteSpace: "nowrap"`. Cỡ chữ theo quy tắc 4 (≥ 36px): dòng không vừa → rút chữ hoặc nới thẻ, không thu nhỏ chữ, không để một từ lẻ rớt xuống dòng.
- Đếm nhanh mỗi frame: ngoài câu chốt, chữ mới xuất hiện trong dòng đang đọc ≤ ~8 từ.

**9. Nhịp hình: một thay đổi mỗi lần, và thay đổi là lời giải thích.**
- Mỗi dòng **tối đa một thay đổi chính** trên hình. Nhãn và hiệu ứng chỉ điểm thường vào trong 0,5–1 giây. Chuyển động cần quan sát có thể đi hết dòng hoặc tiếp qua dòng sau khi vẫn là cùng hành động. Bắt đầu theo `cue`, ghi chỗ tiếp diễn và chỗ dừng trong `show`, rồi giữ kết quả đủ lâu để xem. Camera bám vật có thể đi cùng hành động nếu giúp người xem theo kịp.
- **Số đổi ⇔ hình đổi, cùng lúc**: bảng nhảy sang hàng mới thì vạch/đoạn tô tương ứng trên hình co lại (hoặc giãn ra) đúng lúc đó, nhãn số đi theo vạch; con số mới phải trông như *sinh ra* từ chuyển động trên hình (đoạn co lại → giá trị chạy tới số mới), không tự hiện ở một chỗ khác.
- Không mở một hình biểu diễn mới (trục số, bảng, đồ thị khác) khi hình đang có biểu diễn được điều đó. Cần hình mới thì nối với hình cũ bằng bước người xem tự hiểu (lấy số từ hình cũ → bảng nhỏ → chấm từng điểm → nối đồ thị), hình cũ vẫn thấy trong lúc nối.
- **Không dùng phép biến hình lạ mắt** (xoay đường chạy thành trục, nhân vật nằm ngang, gập/cuộn hình). Đã thử 20/10/2026: người xem không hiểu. Trục, đồ thị, nhân vật luôn ở tư thế quen thuộc.
- **Đồng bộ hướng của vật thể chuyển động (Đa môn: Toán, Lý, Hóa, Sinh, Sử, Địa)**: Bất kỳ vật thể nào chuyển động có hướng (đoàn quân/mũi tên tiến công trong Sử, luồng gió/dòng hải lưu trong Địa, tế bào/máu chảy trong Sinh, hạt chuyển động trong Lý, máy bay/vật thể trong Toán): đầu mũi của vật thể bắt buộc phải quay đúng theo tiếp tuyến của quỹ đạo chuyển động (`Math.atan2(dy, dx) * 180 / Math.PI`). Cấm để vật thể trôi ngang hoặc lùi khi đang di chuyển tiến.

**10. Nhân vật do quy luật điều khiển; công thức chỉ lên hình.**
- Nhân vật/vật minh hoạ (người chạy, flycam, phân tử…) chỉ có mặt khi biểu diễn một đại lượng, và chuyển động **theo đúng quy luật đó** (vị trí qua hàm scale chung, tốc độ theo đại lượng tương ứng). Nhãn nói rõ nó là gì, trừ hình tượng trưng nhìn là nhận ra hoặc lời đọc đã gọi tên (quy tắc 7). Không có nhân vật cho vui.
- **Giải phẫu công thức/định nghĩa**: khi lời đọc giải thích một cụm, cụm đó trên công thức và thứ tương ứng trên hình **cùng sáng lên một màu**, các phần khác mờ đi. Công thức và hình cùng nằm trên màn hình lúc đó (công thức thu nhỏ ở cạnh, không thay hẳn hình).
- **Công thức neo trong cảnh trong chuỗi "vì sao"**: công thức học sinh nhớ ở yên cạnh hình suốt chuỗi; mỗi mắt xích đánh dấu **lên chính công thức** (dấu (+)/(−) dưới tử, mẫu…) cùng màu với thứ trên hình. Mắt xích đã qua còn lại dưới dạng dấu trên công thức, không thành câu chữ.
- **Dựng phép tính từ thành phần, không nhảy bước**: kết quả của một phép ghép chỉ hiện sau khi từng thành phần đã hiện và được nói riêng, và hiện ra *từ* các thành phần đó (không vẽ một đoạn lơ lửng mà người xem không biết từ đâu ra).
- **Khái niệm mới hiện riêng trước khi dùng**, mẫu dựng của từng môn (cột dọc, cát tuyến, kính lúp, hai tầng $f$/$f'$…): gói môn › Mẫu dựng khái niệm.

**11. Màu theo vai trò, một màu một nghĩa.**
- Lấy từ `role` (`src/components/roles.ts`): `main` đồ thị/vật chính · `focus` thứ đang nói tới, kết quả chính · `up`/`down` **chỉ** cho tăng/giảm, dương/âm · `warn` bẫy, chỗ sai · `pairA`/`pairB` hai đại lượng của một cặp (mẫu/tử, ngang/dọc) · `dim` hết vai trò.
- Một cảnh **tối đa 5 màu nhấn**; cần thêm thì ghi lý do vào báo cáo. Màu đã gán nghĩa giữ nguyên nghĩa suốt video và giữa các video.
- **Hai nghĩa khác nhau cùng trên hình → khác hẳn sắc màu**, không chỉ đậm/nhạt của cùng một tông. Hai đường đi, hai chất, hai quá trình (O₂ vào – CO₂ ra, nạp – tiêu, quân ta – quân địch) mà chỉ khác độ đậm (xanh dương với xanh chàm) thì nhìn lướt là lẫn, hoa mắt. Phép thử: xem still thu nhỏ cỡ điện thoại, hoặc chuyển ảnh xám rồi so — hai thứ phải tách được nhau ngay. Đậm/nhạt chỉ dùng cho *cùng một nghĩa* ở hai trạng thái (đang nói / đã qua → `dim`). Đã gặp: Sinh 13/11/2026.
- Cụm trên công thức và thứ tương ứng trên hình cùng một màu (quy tắc 10).

**12. Nhãn neo vào vật (`AutoLabels`).**
- Mọi nhãn gắn vào một điểm/vật (`text` của dòng, tên điểm, giá trị) đặt bằng `AutoLabels` (`src/components/labels.tsx`): truyền điểm neo (toạ độ toán với `scale`, hoặc px trong khung), chữ, màu, độ mờ; truyền vật cản bằng `curveObstacles` (đường cong), `axesObstacles` (trục + số vạch chia), `segmentObstacles` (đoạn, tiếp tuyến), khung thẻ. Component tự chọn hướng không đè vật cản và nhãn khác, **gần điểm của mình hơn mọi điểm khác**; xa quá thì tự vẽ đường dẫn.
- Truyền **tất cả** nhãn của cảnh vào một `AutoLabels` (nhãn chưa hiện thì `opacity: 0`) để vị trí cố định suốt cảnh, không nhảy khi nhãn khác hiện. Nhãn quan trọng truyền trước; `prefer` để gợi hướng (vd. `["n"]` cho đỉnh).
- **Một vật một nhãn**: nhãn của cùng một điểm qua các dòng (vd. "$f'(3) = 0$" → "đỉnh" → "giá trị cực đại: 6") là **một** nhãn có `steps` + `step`, đổi chữ tại chỗ; không đặt nhiều nhãn chen nhau quanh một điểm.
- `phases` (vd. `["b02"]`): nhãn chỉ hiện trong các beat đó; hai nhãn không chung giai đoạn thì không giành chỗ của nhau. **Cảnh nhiều beat: mọi `AutoLabelItem` phải có `phases`** — thiếu thì `placeLabels` coi mọi nhãn cùng tồn tại, solver nghẽn, nhãn bị đẩy xa hàng trăm px.
- **Đăng ký trục toạ độ và đường nét làm vật cản (`segmentObstacles`)**: Các trục toạ độ chính, các đường di chuyển và đường gióng quan trọng phải được đăng ký vào mảng `obstacles` qua `segmentObstacles(start, end)` để thuật toán không bao giờ cho phép nhãn hoặc đường dóng cắt ngang qua nét vẽ chính.
- `anchor: "region"` cho nhãn của một vùng (đoạn cong tô màu, khoảng trên trục): gắn bằng màu, không cần luật "gần điểm mình hơn"; mặc định `"point"` cho nhãn của một chấm.
- Chữ cố định khác trong khung (công thức, tên trục, thẻ, nhãn nhỏ "Ảnh minh họa" đặt trong sân khấu) truyền làm vật cản bằng `textObstacle` (giữ khoảng hở như giữa hai nhãn). Đặt chúng ở chỗ **không tranh vùng nhãn**: vùng quanh đỉnh/đáy/điểm đang xét để cho nhãn; công thức để góc trống (đã gặp ở demo: công thức góc trên phải chiếm chỗ của nhãn quanh đỉnh).
- Vật cản di chuyển trong beat (điểm chạy, flycam): truyền cả quỹ đạo, không chỉ vị trí hiện tại.
- **Vật tạm cũng là vật cản**: giá kéo dài, mũi tên thử, đoạn nối của phản ví dụ, thước đo… đều truyền vào `obstacles`, không chỉ hình chính. Cảnh dài có nhiều phần (định nghĩa → hình mới → đề thi) thì chia **bộ vật cản theo phần** (trạng thái cảnh mang số phần), để vật của phần sau không chiếm chỗ nhãn phần trước; nhãn sống qua hai phần thì so ảnh cuối phần trước với đầu phần sau, không được nhảy chỗ (vectơ không gian 26/10: chữ đè giá, nhãn "điểm cuối" bị đẩy xa 175px vì cạnh của khối chưa hiện).
- **Không thêm nét ngoài kịch bản mà không chú thích** (đường gióng, bóng chiếu…): người xem không biết nó là gì, lại tranh chỗ nhãn.
- **Đầu cảnh mới không để khung trống**: thứ của cảnh cũ còn dùng ở dòng 1 thì giữ (mờ bớt) tới lúc hình chính của cảnh mới hiện.
- Kích thước chữ chỉ là ước lượng → `check-layout` là bước kiểm cuối. Nhãn không có chỗ sạch (bị đẩy xa, `check-layout` báo "nhãn xa vật") thường nghĩa là **cảnh quá nhiều chữ**: bớt chữ (một thông tin một chỗ), dời chữ cố định, hoặc báo B1 rút `text` — không ép nhãn vào chỗ chật.

**13. Lớp hình ăn khớp nhau, cả khi chuyển động.**
Cảnh có nhiều lớp lồng nhau (đất – lòng sông – sóng; cốc – nước – bọt khí; tế bào – bào quan; lãnh thổ – quân, mũi tên tiến quân) thì lớp trong không được lệch ra khỏi lớp chứa nó ở **bất kỳ frame nào**: sóng đè lên bờ đất, bọt khí nổi ra ngoài thành cốc là hình nói sai (P3) và là rác thị giác (P2). Lỗi này hay chỉ hiện ở vài frame (đỉnh dao động, lúc vật chạy nhanh) nên xem vài ảnh tĩnh dễ bỏ sót.
- **Một nguồn hình cho mỗi vùng**: hình vùng (`d`) khai báo **một lần** trong cảnh, từ hàm scale chung; lớp bên trong tính toạ độ *từ* hình đó (vd. sóng đi giữa `bankTop(x)` và `bankBottom(x)`), không tự gõ số riêng ở từng lớp.
- **Lớp chuyển động bên trong vùng** (sóng, mặt nước, dòng chảy, hạt, bọt) đặt trong `<Region id d fill edge>` (`src/components/region.tsx`): bị cắt theo đúng hình vùng, lệch bao nhiêu cũng không thò ra; `edge` vẽ mép **đè lên trên** để che chỗ nối. Thứ tự lớp: nền → mặt vùng → lớp bên trong (đã cắt) → mép → vật → nhãn. Không dựa vào "vẽ đất sau để che sóng": đổi thứ tự hay biên độ là hỏng mà không ai biết.
- **Vật phải nằm trọn trong vùng mà không được cắt** (cá, thuyền, bào quan, quân trên bản đồ — cắt mất nửa vật cũng là lỗi): đặt ngoài `children` của `Region`, gắn `data-inside="<id vùng>"` (thêm `data-name="cá"` cho dễ đọc báo cáo). `check-layout` so từng điểm trên nét vẽ của vật với **hình thật** của vùng (không theo khung chữ nhật), ở 2 frame mỗi dòng và **suốt dòng mỗi 6 frame** (lượt chuyển động, tự chạy khi dòng có `data-inside`) → lỗi "lệch ra ngoài vùng", kèm frame nặng nhất.
- **Soát bằng mắt**: `node scripts/stills.mjs <id> --onion <từ>-<đến>` chồng 8 frame của cảnh lên một ảnh; phần chuyển động thành vệt hồng — vệt hồng nằm trên lớp không được tới (bờ, thành cốc, ngoài lãnh thổ) là lệch. Dùng cho mọi cảnh có lớp chuyển động, kể cả khi chưa gắn `data-inside` (bắt được cả lớp trượt lệch nhau mà máy không đo).
- Mẫu: phòng lab `lab-thanh-phan` b04 (bản đúng; bản cố ý lỗi chạy với `--props '{"labLoi":true}'`).

## Bước 2b — Storyboard (bản nháp, trước B2)

Với cảnh có hành động kéo dài hoặc camera dịch/zoom, xem cả đoạn chuyển trong Studio, kể cả qua ranh giới beat. Ảnh cuối dòng dùng để kiểm bố cục và trạng thái đích. Trong bản duyệt, chọn đoạn có nền khó đọc nhất và xem chữ ở cỡ thu nhỏ. Soát lại đoạn đó trên timeline có tiếng trước khi xuất.

1. Dựng đủ các beat với `draft: true` (mặc định của composition cho tới khi có audio).
2. `node scripts/check-layout.mjs <id> --draft` → sửa hết lỗi.
3. `node scripts/storyboard.mjs <id>` → `out/_lam-viec/<id>/storyboard/index.html`: mỗi dòng một ảnh (cuối dòng, lúc thay đổi đã hiện đủ) kèm `show`, `text`, lời đọc. Tự soát từng ảnh theo Bước 4, rồi `node scripts/storyboard.mjs <id> --review` → `out/_lam-viec/<id>/storyboard/review/`: **mỗi beat một ảnh nhỏ** (cuối beat, scale 0,3) + `review.md` (lời đọc, thay đổi hình, chữ của từng dòng). Giao cho agent con `hoc-sinh-ao` (`.codex/agents/hoc-sinh-ao.toml`) với **đúng thư mục `review/`** + tiền đề, dặn **mỗi ảnh đọc đúng một lần**, theo thứ tự; không đưa thư mục ảnh đầy đủ. Agent dừng giữa chừng (lỗi, hết lượt) thì **không** cho chạy tiếp ngay: xem nó đã đọc bao nhiêu ảnh, có mở lại ảnh không, rồi mới quyết (24/10: agent xem 67 ảnh cỡ 0,5, mở lại mỗi ảnh ~20 lần, tốn 68% token cả phiên và chạm giới hạn hai lần). Sửa chỗ *nặng*/*vừa* về hình ở đây, chỗ về lời/chữ báo người dùng. Xong mới đưa người dùng đường dẫn trang `index.html` để mở xem, kèm tóm tắt những gì học sinh ảo đã bắt và đã sửa.
4. Người dùng duyệt (`trang-thai.json` `"tram": "b3-nhap"`, `"dangCho": "storyboard"` — AGENTS.md › Trạng thái). Góp ý về hình → sửa code; về chữ/lời/nhịp → sửa ở B1 (chưa tốn audio). Duyệt xong mới sang B2.
5. Sau B2: `python scripts/align_words.py <slug>` (mốc từng từ cho `cue`), bỏ `draft` khỏi `defaultProps`, chạy lại Bước 0 đầy đủ + Bước 4 với thời gian thật.

## Bước 3 — Cấu trúc code

```
src/components/          dùng chung (ưu tiên dùng lại):
  BrandFrame.tsx         BrandFrame, BrandIntro, BrandOutro (khung 9Study)
  ExplainerVideo.tsx     ExplainerVideo, explainerMetadata — khung cả video (beats, audio, cảnh liền mạch, nháp)
  BeatShell.tsx          BeatShell (thẻ mở beat + câu chốt [+ phụ đề ở video cũ]), ramp, clamp
  labels.tsx             AutoLabels, curveObstacles, axesObstacles, segmentObstacles — nhãn neo tự đặt
  roles.ts               role — màu theo vai trò
  timeline.ts            buildTimeline (thật / nháp), hằng số nhịp
  plot.tsx               makeScale, Plot, Axes, FunctionPlot, Point, Segment, TangentLine, PlotLabel
  ZoomInset.tsx          kính lúp; MathText.tsx: MathText, Tex, useKatexFonts
  fit.ts, TextBox.tsx    fitFont/textWidth/blockHeight (cỡ chữ theo hai giới hạn), ô chữ tự tính cỡ
  Card, KeyTakeaway, SectionCard, Subtitle, Speedometer, theme.ts (màu, cỡ chữ, halo)
src/videos/<slug>/
  script.json            (B1 — không sửa)
  Video.tsx              đăng ký Composition: ExplainerVideo + explainerMetadata(script); defaultProps { timeline: null, draft: true } tới khi có audio
  beats.tsx              mỗi beat một component; scene.tsx: mỗi cảnh một component dùng chung cho các beat của cảnh
src/Root.tsx             đăng ký <Composition id="<slug>" ...> 1920×1080, 30fps
```
- Trước khi viết component mới, xem `src/components/` **và thư mục các video trước** (`ban-chat-dao-ham/parts.tsx`: người chạy, đường chạy, đồng hồ bấm giờ; `ban-chat-dao-ham/graph.tsx`: đồ thị mô hình, cát tuyến, tam giác độ dốc; `don-dieu/scene.tsx`: flycam trên đồi, đồ thị hai tầng, cột dọc, mũi tên dọc đường cong, thẻ bên phải). Thứ đã dùng ở video trước và cần lại (vd. `Tag`, `label`, `lerp`, bảng màu vai trò `C` đang chép ở cả hai video) → chuyển sang `src/components/` rồi import, không chép lần ba.
- Toạ độ toán → pixel qua một hàm scale chung (`makeScale`); không hardcode pixel cho điểm trên đồ thị.
- Animation chỉ dùng `useCurrentFrame()` + `interpolate` / `spring`.
- Font KaTeX và font chữ phải load xong trước khi render frame.

## Bước 4 — Kiểm tra

- `npm run lint` sạch.
- Xuất ảnh tĩnh bằng `node scripts/stills.mjs <slug> <frame...>` (bundle một lần) → `out/_lam-viec/<id>/stills/`. Cảnh có lớp chuyển động: thêm ảnh chồng `--onion <từ>-<đến>` (quy tắc 13); bản nháp thêm `--props '{"draft":true}'`.
- Xuất ảnh tĩnh **cho từng dòng** (frame ngay trước khi dòng kết thúc, lúc mọi thành phần của dòng đó đã hiện đủ), không chỉ giữa beat. Nhiều frame thì bundle một lần rồi gọi `renderStill` lặp lại, thay vì gọi `npx remotion still` từng frame.
- **Kiểm bố cục bằng code trước, mắt sau.** `check-layout` báo LỖI (phải rỗng): chồng lấn/sát, tràn khung, lấn mép dưới, chữ dưới cỡ tối thiểu, nhãn neo cách vật > 130px, công thức KaTeX lỗi (chữ đỏ), công thức chưa dựng (còn `$…$` hoặc lệnh `bc` trong chữ thường), nhãn "mô hình giản lược / minh hoạ" thừa, gạch ngang đè lên số/ký tự đơn, vật `data-inside` lệch ra ngoài vùng của nó ở bất kỳ frame nào được lấy mẫu (quy tắc 13; `--no-motion` bỏ lượt chuyển động khi chỉ đang sửa chữ); và CẢNH BÁO (soát bằng mắt): nửa khung trống, khung lệch, dòng nào thêm > 8 từ mới lên hình, chữ tràn khung có viền/nền chưa gắn `data-box`. Bản nháp thêm `--draft`. Composition không dùng `ExplainerVideo` (phòng lab) muốn kiểm thì gắn `<LayoutProbe />` và chạy với `--frames`.
- Chi tiết kiểm chồng lấn: Mọi khối chữ trên hình (nhãn, chú thích, số trục, câu chốt) gắn `data-text`, mọi điểm đánh dấu gắn `data-mark`. Chạy `node scripts/check-layout.mjs <slug>`: script mở từng frame kiểm tra, lấy khung bao (`getBoundingClientRect`) của các phần tử đó và báo mọi cặp chồng nhau hoặc cách nhau < 16px, kèm frame và nội dung chữ; khung chứa (thẻ, ô bảng, `Card`) gắn `data-box`, script báo mọi `data-text` nằm trong `data-box` mà tràn ra ngoài viền, và mọi chữ/điểm **bên ngoài** chạm vào khung đó (đã gặp: nhãn đồ thị chạm mép thẻ bảng mà không bị bắt); hai `data-box` đè lên nhau báo "khối chồng khối" (bỏ qua khối lồng nhau, `data-box="stage"`, khối mờ < 0,5 làm nền, ô sát nhau cùng `data-group`). Danh sách phải rỗng mới sang bước soát bằng mắt.
- Soát từng ảnh theo **Quy tắc bố cục**: (1) có gì chồng lấn hay dính sát không; (2) kim/đường có đè lên chữ không; (3) cụm hình có cân không, có nửa khung trống không; (4) có chữ nào dưới cỡ tối thiểu không; (5) có gì lấn mép dưới (y > 1040) không; (6) có thành phần nào người xem không cần không; (7) phóng to hay dịch khung có mốc tham chiếu không; (8) **phép thử chú thích (P2)**: mỗi con số, ký hiệu, màu, vật trên ảnh có chú thích nói nó là gì không (hình tượng trưng nhận ra được thì miễn; có nhãn "mô hình"/chú giải tỉ lệ thừa thì gỡ); (9) **ít chữ**: nhãn nào dài quá ~5 từ, lặp `text` khác hoặc lặp số trên trục, `text` nào đặt xa vật nó nói tới, chữ nào tràn khỏi khung chứa, thông tin nào đã hết vai trò mà còn; (10) **nhịp**: so ảnh giữa dòng với ảnh cuối dòng — có quá một thay đổi không, số đổi mà hình có đổi theo không; vật minh hoạ đủ lớn chưa; (11) nhân vật có chuyển động đúng quy luật không, cụm công thức đang giải thích có sáng cùng màu với thứ trên hình không. Sửa hết rồi xuất lại để kiểm.
- **Soát toán trên hình**: điểm nằm đúng trên đồ thị, hệ số góc, nghiệm, nhãn trục. Sai toán là lỗi nghiêm trọng nhất.
- **Thời lượng**: video bài giảng `bai-giang`/`luyen-tap` 4:00 – 6:30, `tron-bai` 5:00 – 8:00; video hiện tượng 2:30 – 4:00 (video bài học cũ chưa có `phan`: 2:30 – 6:00). Lệch → báo người dùng, đề xuất quay lại B1 (không kéo giãn khoảng nghỉ để bù).
- Báo cáo: tổng thời lượng, các giả định khi dựng visual, chú thích đã tự thêm, chỗ cần người dùng xem.

## Bước 5 — Xem trước, rồi render

- Người dùng muốn xem nhanh ("demo", "chưa cần render") → mở Remotion Studio (chạy nền `npx remotion studio --no-open`, rồi đưa người dùng link `http://localhost:3000/<compositionId>`) ở trang composition, không render.
- Render khi người dùng bảo (lúc chờ: `trang-thai.json` `"tram": "b3-hoan-thien"`, `"dangCho": "xem-studio"`), **chạy nền và ghi tiến độ ra file** để trả lời được "đến đâu rồi":
  ```
  npx remotion render <id> "$(node scripts/out-path.mjs <slug> --id <id>)" > out/_lam-viec/<id>/render.log 2>&1
  ```
  `out-path.mjs` in đường dẫn `out/<Môn>/Lớp <lop>/<chuong>/<bai>/<id>.mp4` theo `lop`/`chuong`/`bai` trong `script.json` (thiếu thì ra `out/_lam-viec/<id>/`: điền cho đủ trước khi render bản đăng). Không ghi gì khác ra gốc `out/`: thứ người dùng xem nằm ở thư mục bài, thứ chỉ agent dùng ở `out/_lam-viec/<id>/`, log ở scratchpad; file nháp/thử cũ thì xóa.
  Không dùng `--log=error` (mất dòng tiến độ). Hỏi tiến độ → đọc dòng cuối của log (frame đã render / tổng), báo phần trăm và thời gian còn lại ước tính.
- Mốc thời gian (máy người dùng, 21/10/2026): video 3:53 (≈ 7000 frame) render ≈ 14–15 phút; 2:49 ≈ 6–8 phút; suy ra video bài giảng 6:30 (≈ 11700 frame) ≈ 25 phút (ước tính, chưa đo). Báo mốc này lúc bắt đầu render.
- Xong: đo thời lượng file bằng `ffprobe`, gửi file cho người dùng. `out/` bị gitignore, không commit video.
- **Phụ đề**: `node scripts/export-captions.mjs <slug> [--id <compositionId>]` → `<id>.srt` + `<id>.vtt` + `<id>.timeline.json` cạnh video trong thư mục bài (từ `caption`, thiếu thì `speak`, đúng mốc thời gian của audio). Gửi kèm video để tải lên web/YouTube dạng phụ đề bật–tắt được; không in phụ đề lên hình. Có video + phụ đề → `trang-thai.json` `"dangCho": "thanh-pham"`.

## Bước 6 — Kiểm với người xem thật

Học sinh ảo chỉ là bước lọc; thước đo thật là người xem. Gợi ý cho người dùng khi gửi video (một lần, ngắn gọn):
- **Trước khi đăng (nếu được)**: 2–3 học sinh xem **một lần, không tua**, rồi trả lời 3 câu: (1) chỗ nào muốn tua lại / bị lạc — nói thời điểm; (2) kể lại ý chính bằng lời của mình; (3) giải câu hỏi mở đầu hoặc một câu áp dụng. Kể lại lệch ý bản chất → video chưa dạy được ý đó.
- **Sau khi đăng**: xem biểu đồ giữ chân người xem (YouTube Studio › Analytics › Giữ chân người xem, hoặc số liệu web 9Study): tìm chỗ tụt dốc đột ngột và chỗ người xem tua lại (đỉnh nhô lên).

Người dùng báo thời điểm ("1:23 khó hiểu", "tụt ở 0:40") → `python scripts/beat_at.py <id> 1:23 0:40` (cần `<id>.timeline.json` cạnh video, từ `export-captions.mjs` của đúng bản đã render) để biết beat, dòng, lời, hình ở đó; ghi vào `FEEDBACK.md` kèm beat/dòng, sửa theo quy trình góp ý như mọi lần, và thêm bài học vào `.agents/lessons.md`.

## Bản giọng khác (không thay bản cũ)

Audio của bản giọng khác nằm ở `public/audio/<slug>-<hậu tố>/` (skill `tao-audio` › Bản giọng khác). Dựng thêm composition, không chép code beat:
- `explainerMetadata` (video cũ: `calculateMetadata` riêng) nhận prop `audioDir` và gọi `buildTimeline(script, props.audioDir)` (mặc định = slug).
- Đăng ký thêm `<Composition id="<slug>-<hậu tố>" defaultProps={{ timeline: null, audioDir: "<slug>-<hậu tố>" }} …/>` cạnh composition gốc, cùng component (mẫu: `src/videos/ban-chat-dao-ham/Video.tsx`).
- Chạy `check-layout` cho id mới (nhịp đọc khác → mốc dòng khác), render bằng `out-path.mjs <slug> --id <slug>-<hậu tố>` (cùng thư mục bài với bản gốc).

## Không được

- Sửa `script.json` hay file audio. Thấy sai → báo, quay lại B1/B2.
- Tự đặt thời gian cho dòng thay vì lấy từ độ dài audio (bản nháp dùng ước tính của `buildTimeline`, không tự đặt).
- Render bản đăng từ timeline nháp.
