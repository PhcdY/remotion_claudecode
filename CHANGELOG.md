# Nhật ký phiên bản

Mỗi bản phát hành có một mục, bản mới nhất ở trên cùng. Người làm video hỏi Codex "bản này cập nhật gì" thì Codex đọc file này để trả lời.

**Cách viết** (cho người phát triển):
- Mỗi thay đổi người dùng cảm nhận được, khi merge vào `main-codex`, thêm một dòng vào mục `## Chưa phát hành`, đúng nhóm môn.
- Viết theo điều người làm video thấy hoặc làm được ("Thêm môn Sinh", "Chữ không còn tràn khỏi khung"). Không ghi tên file hay thuật ngữ code.
- Khi phát hành: đổi tiêu đề `## Chưa phát hành` thành `## Bản <số> — <YYYY-MM-DD>`, rồi tạo lại một mục `## Chưa phát hành` trống ở trên (xem `docs/git-branching.md` mục 4).
- Mỗi bản chia theo nhóm: `### Chung (mọi môn)` trước, rồi `### <Tên môn>` cho từng môn có thay đổi riêng. Trong mỗi nhóm có tối đa hai phần **Có gì mới**, **Sửa lỗi** (bỏ phần nào không có). Môn không có thay đổi riêng thì ghi một dòng nói rõ. Cuối bản là `### Cần làm sau khi cập nhật` (nếu có).

## Chưa phát hành

### Chung (mọi môn)
**Có gì mới**
- (Thử nghiệm) Video bài học thành bài giảng đầy đủ theo trình tự một tiết học: một bài chia thành video bài giảng (khởi động, hình thành kiến thức, minh hoạ, kiểm tra nhanh, tổng kết) và video luyện tập (từng dạng: nhận dạng, phương pháp, ví dụ mẫu, tự làm thử có đếm ngược). Video có đề mục đánh số như tài liệu.

## Bản 6 — 2026-11-29

Giọng đọc có chỗ thở, không còn vội; Codex làm theo cách mở, cách kết bạn yêu cầu; thơ, văn, danh ngôn được đọc đúng từng chữ và thơ đọc đúng nhịp.

### Chung (mọi môn)

**Có gì mới**
- Giọng đọc có chỗ thở: nghỉ giữa hai câu dài hơn (0,45 giây thay cho 0,25), giữa hai đoạn 1 giây, và được dừng lời một chút cho người xem kịp nhìn hình vừa đổi. Video làm trước giữ nhịp cũ.
- Có công cụ "nghe nhịp bằng máy" sau khi tạo giọng: in lời đọc kèm dấu `|` ở đúng chỗ giọng đã dừng, báo câu bị ngắt lệch, câu đọc liền qua dấu phẩy, câu nói quá nhanh để nghe lại.
- Nghe được nhịp cả bài trước khi dựng hình: ghép giọng đã tạo với đúng các khoảng nghỉ của video, thử thêm chỗ dừng cho người xem nhìn hình mà không tốn lượt tạo giọng. Nhịp được canh cả hai phía, không vội mà cũng không lê thê; tốc độ giọng giữ nguyên.
- Codex làm theo cách mở, cách kết bạn nói cho từng video (mở bằng định nghĩa, không cần câu hỏi…) thay vì kéo về khung "mở bằng câu hỏi". Bảng nội dung nhắc lại yêu cầu của bạn và phần nào làm yêu cầu đó.

**Sửa lỗi**
- Video không còn bị nén lời cho ngắn: thời lượng là kết quả của nhịp nói chậm, rõ; thiếu thời gian thì cắt ý phụ hoặc đề xuất tách video.
- Thơ, văn, danh ngôn, lời nhân vật được đọc đúng từng chữ, không bị chèn thêm "Và", "Còn"… cho liền mạch. Kiểm tra kịch bản báo lỗi khi lời đọc câu trích khác nguyên văn.

### Ngữ văn

**Sửa lỗi**
- Thơ được đọc theo nhịp thơ (thất ngôn 4/3, lục bát…), không theo dấu phẩy của bản in: "Này của Xuân Hương, mới quệt rồi" thay cho "Này, của Xuân Hương mới quệt rồi". Chữ trên hình vẫn giữ dấu câu gốc. Kiểm tra kịch bản báo lỗi khi đặt chỗ ngắt sai nhịp.
- Câu thơ không bị thêm bớt chữ; luật nối câu chỉ áp cho lời bình, không áp cho câu trích.

### Các môn khác

Không có thay đổi riêng.

### Cần làm sau khi cập nhật

- Video đang làm dở từ bản cũ (chưa có trong bộ khung) sẽ tự đổi sang nhịp mới khi dựng lại. Muốn giữ đúng nhịp cũ thì nói với Codex "giữ nhịp cũ cho video này" (Codex ghi `"nhip": 1` vào kịch bản).

## Bản 5 — 2026-11-27

Nội dung được ưu tiên hơn thời lượng: video bài học và mọi video Văn được dài tới 6 phút. Lời giảng Văn bớt máy móc, và giọng đọc không còn ngắt lệch ở dấu phẩy.

### Chung (mọi môn)

**Có gì mới**
- Video bài học được dài tới 6 phút (trước là 4 phút), để đủ chỗ giải thích kỹ phần khó mà không phải bỏ bớt nội dung của bài. Video hiện tượng vẫn 2:30–4:00. Bài cần dài hơn 6 phút thì Codex đề xuất tách thành nhiều phần.

**Sửa lỗi**
- Giọng đọc không còn dễ ngắt lệch ở dấu phẩy, kiểu "Tốc độ giảm đều, nên…" bị đọc thành "Tốc độ giảm, đều nên…". Có luật viết câu để mỗi chỗ ngắt chỉ có một cách đọc. Kiểm tra kịch bản báo những câu dễ bị ngắt lệch và đưa chúng vào danh sách nghe thử.

### Ngữ văn

**Có gì mới**
- **Lời giảng Văn bớt máy móc**: có luật hành văn riêng cho Văn. Mỗi chỗ phân tích đi theo thứ tự cảm nhận → chữ tạo nên cảm nhận → vì sao → tên biện pháp. Câu thơ được đọc, bình, rồi đọc lại. Có khoảng lặng sau câu trích, và có cách "thử đổi chữ" để thấy chữ của tác giả hay ở đâu.
- Video Văn, cả video hiện tượng lẫn video bài học, được dài tới **6 phút**, để có chỗ cho khoảng lặng và đọc lại câu thơ.
- Kiểm tra kịch bản nhắc khi lời đọc lặp khuôn "…, đó là X" quá 2 lần trong một video, hoặc dùng cụm sáo kiểu văn mẫu ("thể hiện sâu sắc", "nghệ thuật đặc sắc", "qua đó"…) hay tự cảm thán ("thật xúc động").

### Các môn khác

Không có thay đổi riêng.

## Bản 4 — 2026-11-23

Video Văn bớt máy móc: hình diễn theo lời giảng, mỗi ý có một khung hình riêng, và keyword được bôi ngay trên câu văn.

### Chung (mọi môn)

**Có gì mới**
- Codex ghi lại đang làm tới bước nào và đang chờ bạn duyệt gì, để app theo dõi hiện được tiến độ làm video.

### Ngữ văn

**Có gì mới**
- **Bôi keyword theo lời giảng**: câu gốc hiện lúc đọc, vệt màu chạy qua đúng cụm quan trọng, phần còn lại mờ đi, rồi câu rút khỏi màn hình và chỉ còn ghi chú ngắn cạnh hình.
- **Hình kể chuyện thay vì một tranh zoom ra zoom vào**: hình diễn đúng việc lời đang nói, mỗi ý lớn có một khung hình riêng, không để hình đứng yên quá lâu, câu hỏi đoán có lựa chọn ngay trên hình, cảm xúc thể hiện qua màu cảnh và dáng người.
- Nhãn khái niệm mới kiểu **ghi chú bên lề sách**, gọn và mềm hơn tag có nền.
- Bước dàn ý có **bảng duyệt từng ý**: khung hình, câu lên hình, cụm được bôi, màu và cách hình phản ứng. Có thêm danh sách tự kiểm trước khi xuất video.
- Ngữ liệu chưa có trong thư viện phải ghi nguồn và nhắc đối chiếu SGK; tranh minh họa không được trái với câu gốc.
- Clip thử **"Một đoạn văn, ba cách viết"** để xem mẫu cách làm mới.

### Các môn khác

Không có thay đổi riêng.

## Bản 3 — 2026-11-17

Lời đọc nghe giống lời giảng hơn (luật văn nói), và phần đổi giọng Việt–Anh trong video tiếng Anh tự nhiên hơn.

### Chung (mọi môn)

**Có gì mới**
- Luật **văn nói, không văn viết** cho lời đọc: không dùng dấu hai chấm, gọi tên bằng "…, gọi là X", câu đủ chủ ngữ, không mở câu bằng danh từ hóa ("Sự …"), điều kiện nói một lần, câu mở beat đúng quan hệ với beat trước.
- Kiểm tra kịch bản cảnh báo khi lời đọc có dấu ":", có từ văn viết (nhằm, do đó, đối với, bởi lẽ…), mở câu bằng "Sự …", hoặc có 3 dòng liền cùng khuôn "X là Y" nghe đều đều.
- Sổ tay bài học có thêm góp ý ngày 17/11 (Lý 12 Bài 1).

### Tiếng Anh

**Sửa lỗi**
- Chỗ đổi giọng Việt–Anh có fade nhẹ và thêm nhịp nghỉ để bớt khựng, bớt vội. Lời đọc ưu tiên câu tự nhiên chứa từ cần học; kiểm tra kịch bản nhắc nghe thử khi đoạn Anh chỉ có một, hai từ. Bản ghi đã tạo được dùng lại khi chỉnh cách nối, không tốn thêm credit.

## Bản 2 — 2026-11-13

Bản đầu tiên làm việc với **Codex** (thay Gemini/Antigravity). Có thêm luật làm video chung cho mọi môn (sáu phép thử, bảng nội dung duyệt trước), bước soát bố cục bắt được nhiều lỗi hơn, và nâng cấp lớn cho Hóa, Sinh, Sử, Văn, Tiếng Anh.

### Chung (mọi môn)

**Có gì mới**
- Chuyển sang làm việc với **Codex**: Codex tự đọc quy chuẩn dự án, gói môn và các skill; gọi skill bằng `$ten-skill`. "Học sinh ảo" chạy như một trợ lý con riêng để nhận xét khách quan hơn.
- Tài liệu cho cộng tác viên viết lại theo Codex: cách cài, mở dự án, gọi skill, thu gọn hội thoại sau mỗi chặng, xem storyboard bằng trình duyệt.
- **Hỏi và đổi phiên bản ngay trong khung chat**: "đang dùng bản nào", "bản này cập nhật gì", "có bản mới chưa", "cập nhật bản mới nhất", "cập nhật lên bản 3", "chuyển sang bản <tên nhánh>", "quay lại bản cũ". Bài đang làm được cất giữ tự động khi đổi bản.
- Làm video theo **bài SGK**: trước khi viết, Codex trình **bảng nội dung** bằng lời thường (kiến thức nào, ở đoạn nào, hình gì) để bạn duyệt; không tự thu hẹp chủ đề hay bỏ ý. Có mẫu **thẻ bài học** chung cho mọi môn; kiểm tra kịch bản báo khi thiếu kiến thức của thẻ.
- Luật làm video gọn lại thành **sáu phép thử** dễ nhớ: đủ nội dung, không nhảy bước, biết đang xem gì, tắt tiếng vẫn hiểu, một khái niệm một tên, chữ đọc được.
- Luật **"thấy trước, gọi tên sau"**: mỗi ký hiệu, công thức chỉ hiện sau khi người xem đã thấy thứ nó gọi tên trên hình.
- Luật **hình và số tượng trưng**: hình chỉ để minh họa thì không cần nhãn; ảnh hoặc số liệu minh họa có ghi chú nhỏ ở góc; lời đọc không dừng lại giải thích "đây là mô hình". Kiểm tra kịch bản và bước soát bố cục tự chặn nhãn "Mô hình: …" kiểu cũ.
- Thấy cách hay hơn luật thì Codex **đề xuất ngoại lệ** để bạn duyệt, không im lặng làm khác. Bạn yêu cầu điều trái luật thì Codex nêu luật và lý do, đề xuất cách khác, hỏi lại; bạn vẫn muốn thì làm và ghi lại ngoại lệ đã duyệt.
- Câu định nghĩa viết bằng từ dễ hiểu; từ hay, từ hiếm chỉ dùng sau khi đã giải thích. Học sinh ảo báo khi gặp từ phải đoán nghĩa.
- Mỗi môn có danh sách thuật ngữ riêng để kiểm tra kịch bản soát cách gọi tên cho đồng nhất.
- Hình giữ **liền mạch khi camera đổi góc nhìn**. Trích dẫn ở lại đến hết lời phân tích, nhãn giới thiệu tắt sớm. Câu chốt ở đáy chỉ hiện khi người xem cần giữ lại một ý.
- Lời đọc có câu dài ngắn xen nhau và chỗ đổi giọng để nghe không đều đều; bước tạo giọng nghe thử cả đoạn đầu, đều đều thì sửa lời từ kịch bản.
- Hai thứ khác nghĩa trên cùng hình phải **khác hẳn màu**, không chỉ đậm nhạt. Bộ phận trong sơ đồ vẫn cần tên khi bộ phận cùng loại đã có nhãn hoặc hình giản lược khó nhận ra.
- Ảnh **chồng nhiều khung hình** để thấy ngay vật chuyển động đi tới đâu; bước soát bố cục kiểm suốt cả đoạn chuyển động chứ không chỉ một khung.
- Mọi môn dùng chung một ảnh mở đầu (logo + tiêu đề), không môn nào có ảnh mở đầu riêng.
- Góp ý về video làm ngoài dự án có chỗ ghi lại để Codex học theo.

**Sửa lỗi**
- Các ý liệt kê không còn hiện chồng lên nhau: chỗ của từng ý được chia sẵn, bước soát bố cục tự báo khi hai khối đè nhau.
- Nhãn gắn vào vật đang chuyển động (thuyền, xe, người) không còn giật hay nhảy chỗ.
- Chữ trong hộp luôn vừa khung **và** không nhỏ hơn cỡ tối thiểu; cỡ chữ tối thiểu thống nhất một con số cho mọi chỗ (trước đây lệch nhau).
- Các lớp hình chuyển động (sóng trong lòng sông, bọt khí trong cốc, bào quan trong tế bào) không còn lệch ra ngoài lớp chứa.
- Bước soát bố cục bắt thêm: công thức lỗi hiện chữ đỏ, công thức chưa hiện thành công thức, nhãn "mô hình" thừa, chữ to hơn ô/khung chứa nó.
- Bước soát bố cục không còn báo nhầm "dồn cụm" hay "nửa khung trống" khi trên hình có bảng/sơ đồ không ghi chữ.
- Phép thử "tắt tiếng vẫn hiểu" nói rõ là hiểu **nhờ hình**, không phải nhờ ghi thêm chữ; kiểm tra kịch bản báo khi một dòng chỉ thêm chữ mà hình đứng yên.
- Từ khóa trong thẻ bài học phải là cụm lời thường (không công thức, ký hiệu), nên kiểm tra không còn báo thiếu kiến thức sai.
- Công thức có chỉ số ở giữa (H₂O, H₂SO₄) không còn bị mất chữ phía sau trên nhãn.

### Toán

**Có gì mới**
- Vật thật đặt lên hệ trục (máy bay, tàu, vệ tinh trên Oxy/Oxyz) dùng **tọa độ đẹp, số trơn**, không kèm dòng quy đổi kiểu "(đơn vị: 100 m)" hay nhãn "mô hình". Cần nói độ cao, khoảng cách thật thì nói thẳng bằng đơn vị thật ("cao 10.000 m").
- Luật riêng của Toán về số và đơn vị (mô hình trừu tượng dùng số trơn) được ghi rõ là ngoại lệ của luật chung, không còn mâu thuẫn.
- Video Toán dùng được mọi cải tiến ở mục Chung: bảng nội dung theo bài SGK, thẻ bài học, "thấy trước, gọi tên sau" cho từng công thức, bước soát bố cục báo công thức lỗi.

### Vật lí

**Có gì mới**
- Video lý giải công thức đi từ **hiện tượng trước, công thức sau**; công thức được hiện ở bất cứ đâu trong video (bỏ luật "chỉ ở 20% cuối"), miễn mọi đại lượng trong nó đã thấy trên hình.
- Luật "vẽ đủ chi tiết, không khối sơ sài" chỉ áp cho vật chính của cảnh; vật phụ dạng nhóm (đám đông, dãy xe ở xa) được vẽ đơn giản như biểu tượng.
- Clip thử về **quán tính**: dùng cửa sổ và sàn xe làm mốc để thấy người trong xe chuyển động thế nào.

### Hóa học

**Có gì mới**
- Gói Hóa viết lại theo góp ý cộng tác viên: các luật bắt buộc kèm ví dụ sai/đúng, mỗi loại khái niệm có kiểu hình bắt buộc, thứ tự "hạt trước, ký hiệu sau" cho từng khái niệm.
- Video Hóa theo bài SGK có sẵn **thẻ bài học** Hóa 10 Bài 5 (cấu tạo bảng tuần hoàn) và Bài 13 (phản ứng oxi hoá – khử).
- **Bảng tuần hoàn** đúng hình SGK, **ô nguyên tố** phóng to, thí nghiệm **kim loại kiềm thả vào nước** (lithium, sodium, potassium phản ứng mạnh yếu khác nhau, có thẻ tên).
- Hình cho **phản ứng oxi hoá – khử**: công thức ghi số oxi hoá trên từng nguyên tố (tự kiểm tổng), bảng chất khử / chất oxi hoá dễ nhầm, cái cân electron nhường = nhận, đinh iron trong dung dịch copper(II) sulfate.
- **Tên chất**: lời đọc dùng tên Việt quen (natri, axit axetic, butin), còn chữ trên hình và phụ đề luôn là tên quốc tế IUPAC (sodium, acetic acid, butyne); nhóm gọi là IA…VIIIA. Kiểm tra kịch bản báo khi phụ đề/hình còn tên Việt kiểu cũ, khi lời đọc dùng tên tiếng Anh, khi gọi "nhóm 1…18". Cách đọc "clo-rin", "clo-rai", "clo-rích" được chấp nhận.
- Phương trình hóa học viết bằng cú pháp hóa học chuẩn hiển thị đúng ngay, không cần cài thêm.
- Có phòng thử riêng để xem toàn bộ hình dựng sẵn của Hóa ở cỡ nhỏ nhất và lớn nhất.

**Sửa lỗi**
- Chữ trong bảng tuần hoàn, ô nguyên tố, cốc thí nghiệm luôn đủ to để đọc mà không tràn ô; ô quá nhỏ thì tên ô được tô ghi ngay cạnh ô; tên dài tự xuống dòng.
- Bỏ ảnh mở đầu riêng của Hóa (chưa qua duyệt), dùng ảnh mở đầu chung như mọi môn.

### Sinh học

**Có gì mới**
- Hình dựng sẵn: **cơ thể người** nhìn thẳng với cơ quan đúng vị trí, mạch máu và đường đi của thức ăn, oxygen, carbon dioxide; **cửa sổ soi** vào mao mạch ở mô, phổi, ruột; **phân tử** glucose (phân giải thành carbon dioxide), ATP (tách nhóm phosphate), amino acid, chuỗi tinh bột và protein.
- Cửa sổ phóng to (soi vào một chi tiết) dùng được cho mọi hình, không riêng đồ thị.
- Gói Sinh có luật mới cho video trao đổi chất: vẽ đủ đường trao đổi với môi trường, mỗi chất một màu riêng, sơ đồ cơ thể nhiều quá trình hiện lần lượt.

**Sửa lỗi**
- Video Sinh về cơ thể rõ hơn: mọi cơ quan được nhắc tới đều có tên đặt đúng trên cơ quan; mỗi quá trình hiện lần lượt với màu khác hẳn nhau, mũi tên đi từ ngoài cơ thể theo mạch máu tới tế bào; glucose, ATP, amino acid vẽ theo cấu trúc thật giản lược thay cho các cục tròn.

### Lịch sử

**Có gì mới**
- Video Sử dùng **nền sáng** như các môn khác; không khí trang trọng đến từ màu nhấn, bản đồ và tư liệu.
- Hướng dẫn lên cảnh kiểu đồ họa chuyển động: bản đồ phủ khung, camera dịch và zoom trên cùng một sân khấu, tách người và đạo cụ khỏi phông để diễn hoạt, mở vùng soi ngay trên ảnh hiện vật.
- Một hành động (tàu tiến, quân rút…) được chạy qua nhiều dòng lời đọc để thấy trọn diễn biến.
- Bản thử **eo Malacca**, **Bạch Đằng** và bốn cảnh về trích dẫn, ngoại giao, cải cách, văn minh.

**Sửa lỗi**
- Bản đồ và hiện vật giữ liền mạch qua các đoạn zoom; nhãn tên phe, nhân vật chỉ hiện lúc cần đọc rồi tắt.
- Ghi rõ bộ hình sa bàn, hồ sơ, cải cách, cán cân lực lượng của Sử **chưa có trong bản chính**; Codex kiểm trước khi dùng, không báo lỗi khó hiểu.

### Ngữ văn

**Có gì mới**
- Video Văn sinh động hơn, không còn toàn thẻ chữ như slide: mỗi video có một **hình trung tâm** để các ý gắn vào (kiểu "ngôi đền ba trụ cột"), có minh họa cảnh trong tác phẩm, có phép thử "slide chữ" để tự soát.
- Minh họa theo kiểu **tranh phẳng nhiều chi tiết** (đò mui tre, áo dài, nón lá…), có video mẫu ẩn dụ "Thuyền về có nhớ bến chăng".
- Clip thử "Cảnh ngày xuân": hai câu thơ hiện trực tiếp trên nền trời, font tiếng Việt có chân nạp sẵn.
- Video Văn dùng **nền sáng** như các môn khác.

**Sửa lỗi**
- Trích dẫn thơ, văn ở lại trên hình đến hết lời phân tích, không biến mất giữa chừng.

### Tiếng Anh

**Có gì mới**
- Từ, cụm, câu mẫu tiếng Anh được **đọc nguyên văn bằng giọng Anh thật**, ghép liền với giọng Việt trong cùng một câu ("Động từ *play* chỉ cần thêm *s*").
- Giọng Anh tự chọn **cùng giới** với giọng Việt thuyết minh (nữ – c Nhi hoặc nam – c Bình), cùng độ to; chỗ đổi giọng nghỉ ngắn dài theo dấu câu nên nghe liền.
- Phụ đề hiện câu sạch, không có ký hiệu đánh dấu; chữ cái đứng riêng đọc theo tên chữ (*s* đọc /es/); thuật ngữ ngữ pháp vẫn nói tiếng Việt như SGK; nghĩa tiếng Việt nói sau ví dụ gốc.

**Sửa lỗi**
- Không còn dịch câu mẫu sang tiếng Việt ("chỉ chơi", "câu cô ấy vui") hay đọc "be" thành "bê".
- Kiểm tra kịch bản báo ngay khi có từ tiếng Anh chưa đánh dấu hoặc câu mẫu bị dịch.

### Địa lí, Kinh tế và Pháp luật

- Không có thay đổi riêng trong bản này; hai môn dùng toàn bộ cải tiến ở mục Chung (bảng nội dung, thẻ bài học, sáu phép thử, soát bố cục).

### Cần làm sau khi cập nhật

- Dùng **Codex** thay cho Gemini/Antigravity: cài theo `docs/HUONG_DAN_CODEX.md`. Nhánh chính đổi tên thành `main-codex`.
- Từ bản 1 lên bản 2 phải cập nhật bằng tay một lần (bản 1 chưa có skill đổi bản). Từ bản 2 trở đi chỉ cần nói với Codex "cập nhật bản mới nhất".
- Video dựng trước 10/11/2026 còn nhãn "Mô hình: …" sẽ bị kiểm tra kịch bản báo lỗi. Muốn render lại nguyên bản thì đồng ý để Codex ghi ngoại lệ, không cần sửa video.

## Bản 1 — 2026-11-08

Bản ổn định đầu tiên (tag `v1.0.0`), làm việc với Gemini/Antigravity.

### Có gì mới
- Gói môn mới: Lý, Hoá, Sinh, Sử, Địa, Văn, Kinh tế và Pháp luật, Tiếng Anh, kèm tài liệu SGK tham khảo theo chương trình GDPT 2018.
- Ba giọng đọc Vivibe (nam, nữ, tiếng Anh), đổi giọng theo từng cảnh hoặc từng câu.
- Từ điển phiên âm: đọc đúng công thức hoá học, ký hiệu toán, chữ viết tắt.
- Quy trình 3 bước: kịch bản → duyệt hình nháp (miễn phí) → tạo giọng đọc và xuất video.

### Sửa lỗi
- Chữ không còn tràn khỏi khung hoặc đè lên hình, nhãn không còn chồng nhau.
- Công thức toán không còn bị rung.
