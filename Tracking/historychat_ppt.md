# Nhật ký khung PPT (lịch sử làm slide bảo vệ, mở 16/12/2026)

Việc của khung: lên kế hoạch thuyết trình 20-25 phút và dựng file PowerPoint bảo vệ đề án (bản tiếng Việt đã nộp). Khung chạy trên Claude cloud (không có MATLAB, không có Word), chỉ ghi file nhật ký này và các file trong `Documents/Thesis/viet/thuyet_trinh/` và `tools/ppt_baove/`. Quy tắc chung theo `Tracking/CLAUDE.md`.

## TRẠNG THÁI HIỆN TẠI (25/12/2026)

- Quy tắc làm PPT: `Documents/Shared/quytac/QuyTac_PPT.md`. Đọc file đó đầu phiên.
- Bộ slide đã đủ các phần: `Documents/Thesis/viet/thuyet_trinh/PPT_main` (20 slide: 15 slide nói, 5 slide dự phòng, theo template của trường), kèm tám thư mục theo phần. Thứ tự, mức nói và chỗ lý lẽ còn yếu: `FLOW_BaoVe.md`.
- Dựng: `python tools/ppt_baove/build_main.py`. Sửa tay trên pptx sẽ mất khi dựng lại.
- CHỜ: Tân duyệt bản rút gọn (Lượt 34), xác nhận "hình window" là Hình 5.4; mở bằng PowerPoint thật để đối chiếu (cloud chỉ có LibreOffice).
- Treo: câu hỏi hội đồng (13 câu cũ ở git `0dbe577`); logo trường chưa có trong repo; repo public nên không ghi thông tin cá nhân vào slide.

## BẢN NÉN

Nén lần cuối: Lượt 10 (sao lưu: Desktop/Adaptive-EPS_backup_2026-12-18_historychat_ppt).

- Lượt 1-5 (16/12, cloud): kiểm repo (main `96ecf39`, chuyển public, lịch sử viết lại); viết kế hoạch bản 1 rồi bản 2 (28 slide, mở đầu 2 slide, mô hình hóa 5 slide); dựng pptx 28+6 slide bằng pptxgenjs (`build.js`, `eqs.py`, đường dẫn `/tmp/ppt` của cloud); mở khung PPT, commit `733aaa2`. Bản 2 có ví dụ số tự tính (alpha_f, t_p ở mu 0.5, T_r 0.1 g) KHÔNG có trong đề án; 13 câu hỏi hội đồng nằm trong kế hoạch bản 2.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 6 (16/12/2026 23:00, PC)
Người dùng giao khung này làm khung ppt đề án, bảo pull code mới và đọc file lấy ngữ cảnh. Pull `96ecf39` -> `7781715`; đọc nhật ký này, kế hoạch bản 2, `build.js`, `eqs.py`, xem toàn bộ 34 trang PDF xem trước, lượt mới nhất của khung THESIS. Máy này: có PowerPoint và LibreOffice, chưa có node trong PATH, nên `build.js` chưa chạy lại được (và còn đường dẫn `/tmp/ppt` của máy cloud, hình và `sizes.json` không có trong repo). Chưa sửa slide, chưa commit.

### Lượt 7 (18/12/2026, PC)
Tân chê bản slide cũ: lỗi font, nội dung trông như AI; yêu cầu làm lại từng phần, duyệt rồi mới qua phần sau, trước hết lên lại kế hoạch md theo thứ tự vấn đề (ngắn) -> giải pháp -> mô hình -> thuật toán -> hiệu chỉnh -> đánh giá -> chạy thêm, mỗi slide ghi nội dung trên slide và lời nói. Đọc lại luanvan.txt chương 1, 3, 4, đầu chương 6, đối chiếu số chương 5; xem lại 34 trang PDF cũ để tìm lỗi (font Cambria/Calibri + ảnh công thức STIX; tiêu đề câu dài, thẻ màu, huy hiệu số, ô số to). Ghi đè `KeHoach_ThuyetTrinh_BaoVe.md` thành bản 3 (xem TRẠNG THÁI). Kiểm lại các số đã điền (K = 143.24, T_f = 2, m = 1573, Bảng 2.1 1.0-3.4 N·m, τ_f ≤ 79.6 ms, PM ≥ 30° GM ≥ 2 theo [22], cT_f/K = 1.4 s, ρ_delay ≤ 1.45, 9.53 % ở 25 km/h 0.25 g): khớp; bỏ số trang tự ghi. Chưa dựng slide, chưa commit.

### Lượt 8 (18/12/2026, PC)
Tân muốn chọn theme và font trước, chỉ cần slide bìa và slide cảm ơn. Làm 5 bản, sau đó theo yêu cầu bỏ vào `thuyet_trinh/tt/` mỗi theme một file. Tân báo lỗi font, chữ to chữ nhỏ: kiểm bảng ký tự thì Georgia và Trebuchet MS thiếu 92/148 chữ có dấu nên PowerPoint lấy font khác bù (báo cáo trước nói đủ dấu là sai). Làm lại 10 bản chỉ dùng font đủ 148 chữ (01 Cambria+Calibri, 02 Segoe UI, 03 Calibri nền navy, 04 Cambria+Arial dải trái, 05 Palatino nền kem, 06 Arial băng trên, 07 Times New Roman kiểu bìa đề án, 08 Calibri Light băng đáy, 09 Segoe UI Light nền xám than, 10 Tahoma), đặt cả latin/ea/cs/sym và lang vi-VN; đã thay 5 file cũ. Mã: `tools/ppt_baove/make_themes.py`. Bài học: chọn font phải kiểm cmap bằng fontTools trước. Chờ Tân chọn. Chưa commit.

### Lượt 9 (18/12/2026, PC)
Tân bảo gộp các theme vào một file, thích nền tối chữ nổi, hỏi chọn màu theo phong thủy, rồi bảo làm thêm 5 bản. Thêm phương án 11-15 (đỏ đô, nâu đất, băng đỏ, bìa đỏ viền vàng, tím mận) vào `tools/ppt_baove/make_themes.py`; file duy nhất `thuyet_trinh/tt/Theme_15_phuong_an.pptx` (30 slide, mỗi phương án bìa và cảm ơn, góc dưới ghi số và font). Lệnh PowerShell xuất ảnh: không gọi `$app.Quit()` khi người dùng đang mở file. Chờ Tân chọn. Chưa commit.

### Lượt 10 (18/12/2026, PC)
Tân bỏ các màu phong thủy (chói), chọn theme 03, bảo dựng đợt 1 (slide 1-5) "tự nhiên, không giống ai". Dựng bằng `tools/ppt_baove/build_v3.py` ra `thuyet_trinh/BaoVe_LuanVan_v3.pptx` (5 slide, lời nói lấy thẳng từ file kế hoạch vào Notes). Theme: bìa nền navy 0B2545 vạch vàng F2A900, slide nội dung trắng tiêu đề navy, Calibri, công thức Equation gốc (OMML bọc mc:AlternateContent), sơ đồ vẽ bằng hình khối; chân slide là "con đường" 8 chặng báo đang ở phần nào; slide 5 có trục ngưỡng JND 10.2-18 %. Không có logo trường trong repo. Xuất ảnh soát bằng PowerPoint, sửa lỗi chữ xuống dòng, khung đè nút cộng, ký hiệu a_y. Chờ Tân duyệt đợt 1. Chưa commit. Đã nén nhật ký ở lượt này.

### Lượt 11 (18/12/2026, cloud, chế độ CompanyMachine)
Tân bảo làm một file rule làm ppt và đưa mọi rule liên quan vào. Lập `Documents/Shared/quytac/QuyTac_PPT.md` (gộp từ kế hoạch bản 3 mục 1, nhật ký Lượt 6-10, mã build_v3.py), thêm con trỏ ở đầu kế hoạch và ở `Tracking/CLAUDE.md`. Sửa chỗ kế hoạch ghi Arial thành Calibri (theme 03). Không dựng slide.

### Lượt 12 (18/12/2026, cloud, CompanyMachine)
Tân muốn làm ppt từng phần, đánh số 00, 01... kèm script để tập nói; phần 00 = đặt vấn đề + đề xuất giải pháp, hỏi có giống kế hoạch không: giống (kế hoạch phần A slide 1-3 + phần B slide 4-5). Dựng `thuyet_trinh/00_DatVanDe_DeXuat.pptx` (cùng nội dung đợt 1, chạy build_v3.py) và `00_DatVanDe_DeXuat_loinoi.md` (lời nói 5 slide trích từ kế hoạch). Chưa soát bằng PowerPoint (cloud không có). Ghi quy tắc đặt tên vào QuyTac_PPT.md.

### Lượt 13 (18/12/2026, cloud, CompanyMachine)
Tân bảo sinh PDF để xem ngay và chia thư mục theo nội dung kiểu draft của đề án. Chuyển phần 00 vào `thuyet_trinh/00_DatVanDe_DeXuat/` gồm .pptx, .pdf (LibreOffice, chỉ để xem bố cục; công thức hiện chữ thường), _loinoi.md. Xem lại slide 3, 4: bố cục ổn. Sửa QuyTac_PPT.md (cấu trúc thư mục, PDF xem thử). `tt/` giữ nguyên cho theme. Lưu ý: khi hiểu "tt" là thư mục thuyet_trinh, nếu Tân muốn các thư mục NN_ nằm TRONG `tt/` thì chuyển.

### Lượt 14 (18/12/2026, cloud, CompanyMachine)
Tân chê slide 2 (đường cong bản đồ vẽ minh họa, ảnh không phải của Tân) và slide 3 (bảng nghiên cứu của người khác), hỏi nói đề xuất ở đây có lặp phần sau không. Sửa `build_v3.py`: slide 2 bỏ ảnh Hình 1.1 (Wikimedia) và đường cong giả, chỉ còn sơ đồ khối lớn; slide 3 bỏ bảng Bảng 1.1, thêm dòng hệ quả. Sửa kế hoạch slide 2, 3 (Trên slide, lời nói bỏ đoạn ba hướng nghiên cứu), sinh lại pptx, pdf, loinoi.md phần 00. Thêm vào QuyTac_PPT: chỉ hình của Tân, không tổng quan, không lặp giữa các phần. Trả lời lặp: slide 4 (ý tưởng) với slide 14 (chi tiết MapPID), slide 5 (mục tiêu 10 %) với slide 17/20 (chỉ tiêu) có chồng; đề xuất 00 chỉ nêu ý, phần sau mới chi tiết.

### Lượt 15 (18/12/2026, cloud, CompanyMachine)
Tân bảo ảnh cột lái vẫn ổn, thêm lại; hình quá to, quá nhiều slide, cô đọng lại, ít slide cũng được. Gộp phần 00 từ 5 xuống 3 slide: slide 2 = ảnh Hình 1.1 (cỡ vừa) + sơ đồ bản đồ nhỏ + chuỗi trợ lực thừa + T_s = T_r − T_a; slide 3 = sơ đồ MapPID + ba ý + mục tiêu |ε_w| ≤ 10 % (bỏ ba sơ đồ mini và trục ngưỡng Deborne). Sửa build_v3.py (slide01-03), kế hoạch (bảng phần A 1–2, B 3; ghi chú các phần sau sẽ đánh số lại khi dựng), QuyTac_PPT (ngoại lệ ảnh 1.1, quy tắc cô đọng). Sinh lại pptx, pdf, loinoi.md.

### Lượt 16 (18/12/2026, cloud, CompanyMachine)
Tân bảo làm tiếp phần 01 chỉn chu, thứ tự hợp lý, không gây nhầm lẫn. Dựng `thuyet_trinh/01_MoHinh/` (pptx, pdf, loinoi.md), 4 slide thay 5 của kế hoạch: 4 mô hình đối tượng (Hình 3.1 + ba cột vào/đo/thân xe-động cơ, gộp slide 9 cũ), 5 cột lái (Hình 2.1, PT 3.1, 2.2, K, 0.174 s, 0.17), 6 lốp (Hình 2.3, D = μF_z, t_p 3.2, T_r 3.3-3.4, ví dụ 7.64 → 6.59), 7 mục tiêu (Bảng 2.1 vẽ lại, 3.11, 3.17 5.7-9.8, ví dụ 2.1 → 2.8 và 2.67 → 7.64). Mọi số đã đối chiếu luanvan.txt (Bảng 3.2, mục 3.1.4, 3.2, 3.3.4). Không dùng Hình 2.4 F_y/T_r theo góc trượt vì không có trong đề án đã nộp. `build_v3.py` nay dựng theo phần (`PARTS`), thêm phân số OMML (`mfrac`) và chỉ số dưới thật `_{}` (thay ký tự Unicode ᵣ thiếu trong font). Sinh lại phần 00 (chỉ đổi chỉ số dưới).

### Lượt 17 (18/12/2026, cloud, CompanyMachine)
Tân báo công thức vẫn hiện T_r có gạch dưới, muốn T với r là chỉ số dưới thật. Nguyên nhân: Equation gốc (OMML) hiện bản dự phòng chữ thô trên máy Tân. Đổi `equation()` trong build_v3.py thành chữ thường có chỉ số dưới thật (baseline), thêm khoảng trắng quanh = + − ≤, phân số viết một dòng. Dựng lại phần 00 và 01 (pptx, pdf). Cập nhật QuyTac_PPT (bỏ Equation gốc).

### Lượt 18 (18/12/2026, cloud, CompanyMachine)
Tân bảo tự kiểm tra lại trong PDF, bằng hình ảnh chứ không trích chữ. Xuất 7 trang (phần 00, 01) ra PNG 110 dpi và xem từng trang. Lỗi tìm thấy và sửa: PT (3.1) slide 5 viết chấm trên θ làm lệch (đổi thành d²θ₂/dt², dθ₂/dt, cỡ 18 để một dòng); công thức slide 6, 7 thiếu khoảng trắng (thêm ' · '), t_p xuống dòng (cỡ 16). Còn lại đạt: chỉ số dưới đúng ở mọi slide, không tràn chữ. PDF sinh bằng LibreOffice (Carlito thay Calibri, cùng độ rộng chữ) nên khớp pptx về bố cục; chưa so với PowerPoint thật. Thêm quy tắc soát bằng ảnh vào QuyTac_PPT.

### Lượt 19 (18/12/2026, cloud, CompanyMachine)
Tân bảo làm tiếp 02 và kiểm tra tương tự. Dựng `thuyet_trinh/02_BoDieuKhien/` (pptx, pdf, loinoi.md), 4 slide đánh số 8-11: Map dựng bản đồ (Hình 3.3, 3.19, 3.20, 3.22), vì sao Map không khử được (3.24, Hình 3.4, 85 %, −0.158 N·m), PID (Hình 3.5, 3.25-3.27), MapPID (Hình 3.6, 3.31, 3.33, bảng ba trường hợp). Số đã đối chiếu luanvan.txt (7.87-16.22, K_max 6.77, 0.3 N·m, 1.047, 13.7 %, 85 %, 0.158, 5.6 %). Soát PDF bằng ảnh, sửa: thiếu ngoặc (1 + s), chú thích hình đè hình, bảng sát thanh tiến trình. Slide 11 không nhắc lại ý tưởng đã nói ở slide 3.

### Lượt 20 (18/12/2026, cloud, CompanyMachine)
Tân bảo cập nhật tất cả rule làm ppt vào quytac. Viết lại gọn `Documents/Shared/quytac/QuyTac_PPT.md` thành 10 mục (cấu trúc thư mục, quy trình một phần, nội dung, phong cách, theme/font/công thức, bố cục, soát, CompanyMachine, số liệu đã kiểm, lịch sử): bỏ các dòng đã cũ (đợt 1 chờ duyệt, Equation gốc, soát chính thức bằng PowerPoint), thêm quy tắc đã chốt trong Lượt 14-19 (không chấm trên chữ, khoảng trắng quanh toán tử, chú thích không đè hình, hình rộng 9.6 in, Lời nói trong một cặp nháy kép, đối chiếu số với luanvan.txt, báo người dùng việc chưa soát được). Chưa dựng thêm slide; phần 03 (Hiệu chỉnh) là việc tiếp theo.

### Lượt 21 (24/12/2026, cloud, CompanyMachine)
Tân duyệt hình 3D kiểu 2 (CAD) cho slide 2; yêu cầu đổi "luận văn" thành "đề án tốt nghiệp" trong toàn repo; thấy chữ slide hơi to, nội dung hơi ít, chỉ làm phần 00. Đã đổi khoảng 1090 chỗ trong khoảng 125 file chữ và mã, dựng lại slide các phần và bản ghép (35 slide, phần 01-06 còn bố cục và số trang cũ). Phần 00: tiêu đề 32 -> 28, chữ chính 18-20 -> 16, thêm nội dung từ Chương 1. Giữ nguyên: tên file, câu trích nguyên văn, luận văn của người khác, `GopYCuaThay.txt`, `Reading_note*`, `repo_history.md`. Chưa làm: docx và pdf của đề án (`luanvan.docx`, các chương) phải dựng lại bằng `python tools/build_thesis.py --lang viet --docs` trên máy có Word; hình PNG có chữ "luận văn" cần chạy lại mã vẽ.

### Lượt 22 (24/12/2026, cloud, CompanyMachine)
Tân bảo làm tiếp phần mô hình. Dựng lại `01_MoHinh/` thành slide 7-8 bằng `part_01.py`: sơ đồ ba khối vẽ lại với đường màu đỏ từ hệ số bám tới tay lái, phương trình từng khối; slide lốp dùng Hình 2.3b, c và ví dụ 7.64 -> 6.59 N·m. Ví dụ ở cùng 0.3 g nên lực ngang không đổi, phần giảm là do cánh tay đòn (ghi rõ trên slide). `mathtext.py`: g sau số và d của đạo hàm giữ đứng.

### Lượt 23 (24/12/2026, cloud, CompanyMachine)
Tân thấy bản 2 slide chung chung quá, yêu cầu 4 slide: 7 tổng quan bỏ công thức, 8 cột lái, 9 lốp, 10 thân xe, thêm hình. Vẽ thêm hình 3D cột lái cắt vỏ, bánh xe, thân xe; đồ thị F_yf và T_r theo góc trượt vẽ trực tiếp từ PT (2.9), (2.10), (3.2)-(3.4) và Bảng 3.2 (tính lại đúng 7.64 và 6.59 N·m). Đồ thị này KHÔNG có trong đề án đã nộp, đã ghi nguồn phương trình trên slide.

### Lượt 24 (24/12/2026, cloud, CompanyMachine)
Tân: hình 3D chỉ để phần giới thiệu, slide mô hình phải dùng hình trong quyển, chỉ giữ hình slide 7. Slide 8 dùng Hình 2.1; slide 9 dùng Hình 2.3 và bỏ hai đồ thị tự vẽ; slide 10 dùng trích Hình 3.1 (khối lốp, thân xe) và Hình 2.2 vì quyển không có hình mô hình xe đạp.

### Lượt 25 (24/12/2026, cloud, CompanyMachine)
Tân: slide 10 giữ lại hình xe nhìn từ trên, vì quyển chưa có hình mô hình thân xe, Hình 2.2 là của bánh trước. Đã đưa lại hình đó, bỏ Hình 3.1 và 2.2 khỏi slide 10.

### Lượt 26 (25/12/2026, cloud, CompanyMachine)
Tân: các slide thành phần râu ria quá, chỉ nên có phương trình và giải thích phần tử; cụm "chuyển động của xe quay lại lốp" tối nghĩa. Slide 8-10 bỏ bảng thông số, ví dụ số, phạm vi và các gạch đầu dòng; slide 7 bỏ câu "tác động trở lại lốp".

### Lượt 27 (25/12/2026, cloud, CompanyMachine)
Tân: làm tiếp phần bộ điều khiển, chỉ đưa hình và bảng thực sự quan trọng. Dựng lại `02_BoDieuKhien/` thành slide 11-14 bằng `part_02.py`, cùng kiểu slide 8-10: Map (Hình 3.3), sai lệch tĩnh của Map (Hình 3.4), PID (Hình 3.5), MapPID (Hình 3.6). Bỏ Hình 3.2 (vòng kín của Map đã nằm trong Hình 3.6) và Bảng 3.3 (lặp lại nội dung bốn slide). `build_v3.py` chỉ còn hàm dùng chung. Phần 03-06 còn bố cục và số trang cũ.

### Lượt 28 (25/12/2026, cloud, CompanyMachine)
Tân: xem từng file mệt, ghép file tổng những phần đã làm. `99_BaoVe_Full/` nay chỉ gồm phần 00-02 (slide 1-14); phần 03-06 bố cục cũ vẫn ở thư mục riêng, sẽ thêm dần.

### Lượt 29 (25/12/2026, cloud, CompanyMachine)
Tân: xóa hết bản cũ, draft; làm một bản thôi, tên PPT_main. `thuyet_trinh/` còn PPT_main.pptx, .pdf, _loinoi.md (slide 1-14) và FLOW_BaoVe.md. Đã xóa các thư mục phần 00-06 và 99, deck cũ, kế hoạch cũ, test/, tt/, mã dựng cũ (part_03-06...). `build_v3.py` đổi thành `common.py`, `build_main.py` thay `merge_parts.py`. Bản cũ xem ở commit `0dbe577`.

### Lượt 30 (25/12/2026, cloud, CompanyMachine)
Tân: không thấy nói PID khác PID thường chỗ nào và khâu sớm – trễ pha ra sao, đây là phần quan trọng. Thêm slide 12 (khâu bù: hàm truyền, hằng số thời gian, Bảng 2.2) và slide 15 (ba cải tiến của PID). Hình 2.5 LeadLag không có trong đề án đã nộp nên không dùng. PPT_main thành 16 slide.

### Lượt 31 (25/12/2026, cloud, CompanyMachine)
Tân: làm kế hoạch phần tiếp theo, đủ nội dung như thuyết minh, ghi rõ phần nào nói kỹ, phần nào lướt, phần nào yếu lý lẽ thì lướt; chưa làm PPT. `FLOW_BaoVe.md`: thêm slide 17-37 (chương 4-6) với ba mức KỸ, GỌN, LƯỚT, bảng 10 chỗ yếu kèm câu nên nói, bảng đối chiếu đủ mục thuyết minh, 8 slide dự phòng. Thêm slide 17 vì động cơ, cảm biến và giới hạn trợ lực chưa có ở slide 1-16. Chờ Tân duyệt.

### Lượt 32 (25/12/2026, cloud, CompanyMachine)
Tân bảo làm tiếp slide, ít bảng số chi tiết, chỉ nêu số quan trọng, bổ sung chỗ thiếu ở phần đã làm, chia thư mục theo phần như trước, thêm một thư mục phụ lục, xong ghép vào `PPT_main`. Phần cũ: thêm slide 11 "Động cơ, cảm biến và giới hạn trợ lực" (PT 3.9, 3.10, 3.14, 3.17), vùng chết ở slide 12, công thức K_i, K_d và bốn tham số phải chọn ở slide 16, sửa trích dẫn ngưỡng 10.2-18 % ở slide 5 từ [26] thành [21]. Phần mới: `part_03.py` (18-21 hiệu chỉnh), `part_04.py` (22-30 đánh giá), `part_05.py` (31-33 thử nghiệm), `part_06.py` (34-36 kết luận), `part_07.py` (37-48 phụ lục, slide 37 có liên kết). `build_main.py` sinh tám file theo phần rồi `PPT_main` (có section của PowerPoint). `mathtext.py`: đơn vị giữ đứng, số và đơn vị không bị tách dòng. Đã xem ảnh cả 48 trang (LibreOffice); tám file theo phần khớp chữ với `PPT_main`. Lời nói 36 slide chính khoảng 21-24 phút. Chưa mở bằng PowerPoint thật. Cập nhật `FLOW_BaoVe.md` theo số slide thật và `QuyTac_PPT.md`.

### Lượt 33 (25/12/2026, cloud, CompanyMachine)
Tân hỏi sao chưa thấy phương pháp ra bảng ban đầu (chưa chặn độ dốc) của Map. Thêm slide 12 "Hiệu chỉnh bản đồ trên đường khô" (mục 3.3.1: lưới v, a_y; T_r từ cân bằng tĩnh; PT 3.16, 3.18, 3.19; sơ đồ cách ra một điểm), ví dụ số chỉ để trong lời nói. Slide 13 đổi tên thành "Bảng tra trợ lực và trần độ dốc" (mục 3.3.2), bỏ hai phương trình đã chuyển sang slide 12, thêm PT 3.21 viết dạng đối xứng lẻ. Các slide từ 13 cũ trở đi tăng một số; tổng 49. Đã xem ảnh slide 12, 13. Cập nhật `FLOW_BaoVe.md`, `QuyTac_PPT.md`.

### Lượt 34 (25/12/2026, cloud, CompanyMachine)
Tân thấy bài còn dài, bảo cân nhắc cắt lý thuyết rườm rà; phần vi điều khiển hỏi sao không dùng "hình window" mà dùng hình đen răng cưa. Chuyển bốn slide xuống phụ lục (36 động cơ, cảm biến, giới hạn; 37 sai lệch tĩnh của Map; 38 chỉ tiêu hiệu chỉnh; 39 chỉ tiêu đánh giá), ý cần thiết đưa vào lời nói hoặc slide 18, 20. Phần nói còn 33 slide, khoảng 20-23 phút. Slide 30: bỏ Hình 5.5, dùng Hình 5.4 (đoán đây là hình window, repo không có ảnh chụp cửa sổ phần mềm nào của phần này). Đã xem ảnh các slide thay đổi.

### Lượt 35 (25/12/2026, cloud, CompanyMachine)
Tân bảo rà lại slide, bỏ hết "Hình ... của đề án", số bảng, số phương trình, chỉ để tên hình và tên phương trình. Đã bỏ trên cả 49 slide, đặt tên cho từng hình; số tài liệu [13], [20], [21] đổi thành tên nguồn. Số hình trong quyển vẫn tra được ở `FLOW_BaoVe.md`.

### Lượt 36 (25/12/2026, cloud, CompanyMachine)
Tân bảo bỏ khỏi slide mọi phần cần chạy lại, chỉ giữ số chắc chắn. SLIP chỉ còn các bậc μ = 0.5, 0.33 và vũng nước (slide 22, hình cắt tới 61.4 s); bỏ slide SLIP toàn kịch bản và các số gộp cả bài SLIP (slide 24, 25, phụ lục 41-44, 47); sửa kết luận và lời nói theo. Còn 48 slide (32 nói, 16 phụ lục), khoảng 20-22 phút. Đã xem ảnh các slide thay đổi.

### Lượt 37 (25/12/2026, cloud, CompanyMachine)
Thầy hướng dẫn góp ý: chỉ có 10 phút, làm 10-15 slide chính, còn lại đẩy xuống dưới; dùng template của trường; chưa thấy mạch chuyện (vấn đề, động lực, khảo sát, phương pháp, việc đã làm và kết quả, ý nghĩa, hạn chế, tương lai). Tân bảo lên lại kế hoạch, sửa md trước. Viết lại `FLOW_BaoVe.md`: 15 slide chính, 34 slide phụ lục (49 tổng), slide 4 (khảo sát) và 5 (khoảng trống, đầu bài) làm mới; sửa `QuyTac_PPT.md` theo. Chưa sửa PPT. Template của trường: đã tải bản 16:9, cách dùng ghi ở mục 6 của FLOW. Chờ Tân duyệt.

### Lượt 38 (25/12/2026, cloud, CompanyMachine)
Tân: làm lại tầm 20 slide thôi, theo template mới. Dựng lại `PPT_main` thành 20 slide theo mạch thầy hướng dẫn nêu: 1-15 nói (khoảng 1370 chữ), 16-20 dự phòng. Nền, bìa, logo lấy từ template 16:9 của trường (rút gọn bằng `make_template.py`, còn 130 KB). Slide 10 vẽ lại mô-men tay lái từ dữ liệu `Result/Controllers/*/Cases_ssw/*_SLIP_sig_s99999.csv` với thang trục hẹp hơn, vì ở hình trong quyển không thấy được Map tách khỏi mục tiêu. Thư mục phần đổi thành `00_DatVanDe` đến `04_DuPhong`. Đã xem ảnh cả 20 slide; chưa mở bằng PowerPoint thật.
