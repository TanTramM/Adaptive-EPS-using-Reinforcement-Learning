# Nhật ký khung PPT (lịch sử làm slide bảo vệ, mở 16/12/2026)

Việc của khung: lên kế hoạch thuyết trình 20-25 phút và dựng file PowerPoint bảo vệ đề án (bản tiếng Việt đã nộp). Khung chạy trên Claude cloud (không có MATLAB, không có Word), chỉ ghi file nhật ký này và các file trong `Documents/Thesis/viet/thuyet_trinh/` và `tools/ppt_baove/`. Quy tắc chung theo `Tracking/CLAUDE.md`.

## TRẠNG THÁI HIỆN TẠI (29/12/2026)

- Quy tắc làm PPT: `Documents/Shared/quytac/QuyTac_PPT.md`. Đọc file đó đầu phiên.
- Bản hiện hành (Lượt 41): `Documents/Thesis/viet/thuyet_trinh/PPT_main` 25 slide (1-16 nói, 17-25 dự phòng), template của trường; kế hoạch và câu hỏi ở `FLOW_BaoVe.md`, lời nói ở `PPT_main_loinoi.md`. Đã xuất PDF bằng PowerPoint và soát ảnh.
- Dựng: `python tools/ppt_baove/build_main.py` (đóng pptx trước khi dựng). Sửa tay trên pptx sẽ mất khi dựng lại.
- CHỜ Tân: đọc bấm giờ (ước lượng 7,5-8,7 phút đọc liền); chạy `Model_MapPID` trên laptop mang đi; duyệt slide; gửi thầy; kiểm trang bài JSTT xem có vòng 2 chưa (Lượt 43).
- Chưa commit: mã `tools/ppt_baove/`, `thuyet_trinh/`, `QuyTac_PPT.md`, nhật ký này.
- Nhánh: `release/company-machine` đã merge vào `develop` ngày 28/12; máy đang làm là PC.

## BẢN NÉN

Nén lần cuối: Lượt 39 (sao lưu: Desktop/Adaptive-EPS_backup_2026-12-29_historychat_ppt).

- Lượt 1-5 (16/12, cloud): mở khung, commit `733aaa2`; kế hoạch bản 1, 2; pptx 28+6 slide bằng pptxgenjs. Bản 2 có ví dụ số tự tính không có trong đề án (đã bỏ) và 13 câu hỏi hội đồng.
- Lượt 6-10 (16-18/12, PC): Tân chê bản cũ (lỗi font, trông như AI), yêu cầu làm từng phần, duyệt rồi mới làm tiếp; viết kế hoạch bản 3; thử 15 theme, chọn theme 03 (sau thay bằng template trường). Bài học: kiểm bảng ký tự font đủ 148 chữ Việt trước khi chọn (Georgia, Trebuchet MS thiếu 92).
- Lượt 11-20 (18/12, cloud): lập `QuyTac_PPT.md`; dựng từng phần 00, 01, 02. Chốt: chỉ hình của Tân, không lặp, cô đọng, công thức là chữ có chỉ số dưới thật (không Equation gốc), soát PDF bằng ảnh, số phải khớp `luanvan.txt`.
- Lượt 21-30 (24-25/12): đổi "luận văn" thành "đề án" toàn repo; hình 3D chỉ cho phần giới thiệu, slide mô hình dùng hình trong quyển và chỉ có hình, phương trình, ký hiệu; phải nói rõ khâu bù sớm - trễ pha và chỗ PID khác PID thường; gộp còn một bản `PPT_main`. Khung phụ phần 02-06 ghi ở `historychat_ppt_02.md` đến `_06.md`.
- Lượt 31-34 (25/12): mở rộng đủ mục thuyết minh tới 48-49 slide, ít bảng số, chuyển lý thuyết phụ xuống phụ lục, không dùng hình nhiễu răng cưa (bản 48 slide ở commit `b513d60`).
- Lượt 35 (25/12): bỏ số hình, số bảng, số phương trình và số tài liệu trên slide, chỉ để tên.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 36 (25/12/2026, cloud, CompanyMachine)
Tân bảo bỏ khỏi slide mọi phần cần chạy lại, chỉ giữ số chắc chắn. SLIP chỉ còn các bậc μ = 0.5, 0.33 và vũng nước (slide 22, hình cắt tới 61.4 s); bỏ slide SLIP toàn kịch bản và các số gộp cả bài SLIP (slide 24, 25, phụ lục 41-44, 47); sửa kết luận và lời nói theo. Còn 48 slide (32 nói, 16 phụ lục), khoảng 20-22 phút. Đã xem ảnh các slide thay đổi.

### Lượt 37 (25/12/2026, cloud, CompanyMachine)
Thầy hướng dẫn góp ý: chỉ có 10 phút, làm 10-15 slide chính, còn lại đẩy xuống dưới; dùng template của trường; chưa thấy mạch chuyện (vấn đề, động lực, khảo sát, phương pháp, việc đã làm và kết quả, ý nghĩa, hạn chế, tương lai). Tân bảo lên lại kế hoạch, sửa md trước. Viết lại `FLOW_BaoVe.md`: 15 slide chính, 34 slide phụ lục (49 tổng), slide 4 (khảo sát) và 5 (khoảng trống, đầu bài) làm mới; sửa `QuyTac_PPT.md` theo. Chưa sửa PPT. Template của trường: đã tải bản 16:9, cách dùng ghi ở mục 6 của FLOW. Chờ Tân duyệt.

### Lượt 38 (25/12/2026, cloud, CompanyMachine)
Tân: làm lại tầm 20 slide thôi, theo template mới. Dựng lại `PPT_main` thành 20 slide theo mạch thầy hướng dẫn nêu: 1-15 nói (khoảng 1370 chữ), 16-20 dự phòng. Nền, bìa, logo lấy từ template 16:9 của trường (rút gọn bằng `make_template.py`, còn 130 KB). Slide 10 vẽ lại mô-men tay lái từ dữ liệu `Result/Controllers/*/Cases_ssw/*_SLIP_sig_s99999.csv` với thang trục hẹp hơn, vì ở hình trong quyển không thấy được Map tách khỏi mục tiêu. Thư mục phần đổi thành `00_DatVanDe` đến `04_DuPhong`. Đã xem ảnh cả 20 slide; chưa mở bằng PowerPoint thật.

### Lượt 39 (29/12/2026, PC)
Tân bảo làm tiếp ppt, hỏi đang tới đâu. Đọc nhật ký này, các nhật ký phần, FLOW_BaoVe.md, QuyTac_PPT.md; báo trạng thái (xem trên). Phát hiện slide 12 (`part_02.py`, loinoi.md, FLOW) còn chữ "đối chiếu" trong khi quyển đã đổi thành "thử nghiệm". Chưa sửa slide, chưa commit. Đã nén nhật ký ở lượt này.

### Lượt 40 (29/12/2026, PC)
Tân gửi ảnh góp ý của thầy hướng dẫn (25 và 28/12): mạch chuyện, 10 phút nhưng rõ phương pháp và tính khoa học, có script, slide có chút toán, rà sơ đồ khối, chuẩn bị Simulink, chuẩn bị câu hỏi về hàm truyền, lấy mẫu và chỗ dễ hiểu sai, cập nhật tòa soạn. Tân bảo làm lại kế hoạch, chưa làm slide. Viết lại `FLOW_BaoVe.md`: thêm slide 9 (ổn định, cài đặt số), slide dự phòng 19-21 (vòng hở, rời rạc, Simulink), kết quả rà sơ đồ khối, hai nhóm câu hỏi. Rà thấy: dấu các sơ đồ đúng; thiếu chấm nối, `T_a,max(v_m)`, đường chống bão hòa; `s` bị dùng cho cả độ dốc và Laplace; slide 10 cũ bỏ bậc μ = 0.24 nên lệch kết luận "không đạt" của quyển. Tính từ mã và `MapPID_plants.mat` (ngoài quyển): tần số cắt lớn nhất 18.5, 16.4, 26.6 Hz, trễ chịu thêm 6.8, 8.6, 4.1 ms (Map, PID, MapPID); `mappid_margins.m` không xét vòng a_y tới T_ref. Không ghi tên thành viên hội đồng vì repo công khai. Chưa commit.

### Lượt 41 (29/12/2026, PC)
Tân: "làm lại slide hoàn chỉnh theo flow này". Dựng 23 slide theo `FLOW_BaoVe.md`: mới hoặc làm lại slide 4, 5, 6 (ba khối kèm phương trình), 7 (vòng kín đầy đủ vẽ bằng hình khối), 8 (luật điều khiển), 9 (ổn định, cài đặt số), 19 (vòng hở, bảng dự trữ, Bode), 20 (rời rạc, trễ), 21-22 (ảnh Simulink, tách hai slide nên tổng 23), 23 (gộp tham số và kết quả). Đưa lại μ = 0.24 vào slide 11 sau khi tính lại Bảng 4.7 từ dữ liệu năm seed (khớp). Sửa: `s_m`; Map "không bộ nào vừa qua phép thử bền vững vừa lệch dưới 10 %" (câu cũ "không có điểm nào dưới 10 %" là sai); "thử với số đo xe thật"; bài JSTT "đang phản biện"; θ giữ đứng (Calibri nghiêng ra dạng ϑ).
`tools/ppt_baove/matlab_assets.m` (mới): dự trữ ổn định có thêm đường a_y → T_ref: pha nhỏ nhất Map 45.49°, PID 47.27° (từ 50.78°), MapPID 38.44° (từ 39.04°), độ lợi không đổi, cả ba ổn định; đồ thị Bode; ảnh Simulink (khối sắp lại trong bộ nhớ, KHÔNG lưu model); chạy `Model_MapPID` STEADY seed 99999 ra E_RMS 0.2498 khớp quyển.
`build_main.py`: xuất PDF bằng PowerPoint khi không có `soffice`; bỏ `zip(strict=True)` vì Python trên PC cũ hơn 3.10. Chưa commit.

### Lượt 42 (29/12/2026, PC; ghi bù ở Lượt 45)
Tân hỏi vì sao slide vẫn đòi giữ bản đồ, giữ thì được gì. Trả lời: đó là tiền đề, không phải lợi thế đã chứng minh. So MapPID với PID: giữ cua ngang nhau; E_RMS ngang, -4.6 %, +10.9 %; S thấp hơn 8.9, 1.6, 15.1 % nhưng cao hơn 2.2 % trên CALIB; dự trữ pha 39 so 51 độ (tính thêm). Cảm giác lái tĩnh do T_ref quyết định, không do bản đồ; 4.2 và 6.5 lần là công của nhánh PID. Slide 5 ghi "đã chỉnh trên xe" là chưa đúng với đề án. Đề nghị sửa slide 4, 5, 14: CHỜ.

### Lượt 43 (29/12/2026, PC; ghi bù ở Lượt 45)
Đối chiếu góp ý thầy: phần slide đã làm. Còn: cập nhật tòa soạn và sửa vòng 2 (chưa thấy trong repo, nhật ký MAIL 22/12 ghi còn vòng 1), đọc bấm giờ, chạy Simulink trên laptop, gửi thầy, ý "giữ bản đồ".

### Lượt 44 (30/12/2026, PC; ghi bù ở Lượt 45)
Giải thích slide 9 từng phần. Nhận xét slide nhồi công thức, tiêu chí và hai bảng; đề nghị sơ đồ một vòng, chuyển L(s) sang slide 19, gộp bảng.

### Lượt 45 (30/12/2026, PC)
Tân bảo "sửa slide 9 theo cách đó đi". Đã sửa `part_01.py` (slide 9: sơ đồ một vòng có chỗ cắt, sàng lọc bằng lời, một bảng rời rạc và chu kỳ; lời nói viết lại) và `part_04.py` (slide 19: công thức L(s) và ký hiệu thay sơ đồ khối); FLOW hàng slide 9 và 19. Dựng lại 23 slide, xuất PDF, soát ảnh slide 9 và 19. Chưa commit.

### Lượt 46 (30/12/2026, PC)
Tân hỏi có nên bỏ bảng rời rạc ở slide 9: khuyên giữ, giải thích công thức Euler tiến, sai phân lùi, Tustin và câu dễ bị hỏi. Đề nghị thêm dòng "vì sao 1 ms" (slide 9) và công thức Tustin (slide 20): CHỜ.

### Lượt 47 (30/12/2026, PC)
Tân chốt: sơ đồ khối dùng của quyển, không vẽ lại không đúng chuẩn sách (nhất là slide 7); mô hình đối tượng được giữ. Đã thay slide 7 bằng Hình 3.6, bỏ chuỗi khối ở slide 8, bỏ sơ đồ vòng ở slide 9 (trở lại công thức L(s)). Quy tắc ghi ở `QuyTac_PPT.md`. Lưu ý: Hình 3.6 thiếu chấm nối ở hai chỗ rẽ (v_m, T_s,m), ghi "Motor", không vẽ chống bão hòa.

### Lượt 48 (30/12/2026, PC)
Tân: giữ bản đồ phải có ý nghĩa, thầy hỏi sao không làm PID từ đầu thì khó phản biện. Lý do đề xuất: PID cần mô-men mục tiêu (a_y từ ESC, chỉ thiết kế 20-100 km/h), giữ bản đồ thì ngắt nhánh PID vẫn còn trợ lực; không phải chỉnh lại toàn bộ trợ lực. Logic ngắt CHƯA thiết kế, chưa mô phỏng, không nêu như kết quả.

### Lượt 49 (30/12/2026, PC)
Đã sửa theo lời Tân: slide 5 (dòng ràng buộc kèm lý do), slide 14 (thêm dòng được gì, mất gì), slide 15 (hướng chuyển êm về bản đồ), lời nói ba slide, FLOW (thêm câu hỏi "sao không làm PID từ đầu"). Chưa commit.

### Lượt 50 (30/12/2026, PC)
Giải thích slide 8: hỏi có cần thêm định nghĩa sớm/trễ pha, I, D (khuyên không, chỉ thêm một dòng vai trò P, I, D: CHỜ), rồi giải thích sáu chấm đầu dòng.

### Lượt 51 (30/12/2026, PC)
Tân: "cập nhật hết vào md nói từng slide". Thêm `tools/ppt_baove/explain.py` (mục "Giải thích, nếu bị hỏi" theo số slide), `build_main.py` ghép vào `PPT_main_loinoi.md`; lời nói slide 8 viết lại. Đổi thứ tự slide thì sửa khóa trong `explain.py`. Chữ trên slide không đổi. Chưa commit.

### Lượt 52 (30/12/2026, PC)
Tân: slide 10 nhìn như Map tốt hơn, giải thích sao. Trả lời: Map chỉ êm hơn (S 0.440) nhưng R 12.1 % so 2.53 %; trục R logarit làm khoảng cách trông ngắn; cùng S 0.443 MapPID đạt R 10.6 %; Map chỉ thắng khi J = R·S^a với a trên 2.3. Không nói "Map thua mọi điểm": R 14-16 % có vài bộ Map không bị vượt (đều lệch giữ cua quá 10 %). Đề nghị thêm một dòng vào slide 10: CHỜ.

### Lượt 53 (30/12/2026, PC)
Tân bảo commit, push hết và merge develop vào release/company-machine. Commit từng file (không dùng sync_repo.sh vì nó git add -A); KHÔNG đưa 3 ảnh jpg ở Documents/Thesis/ và PDF DeAn_TotNghiep_TramMinhTan.pdf.

### Lượt 54 (30/12/2026, PC)
Tân hỏi có cần thêm phần xe Golf và STM32 phòng thầy mở quyển hỏi: khuyên thêm hai slide dự phòng (phụ lục quyển đã nộp, không sửa).

### Lượt 55 (30/12/2026, PC)
Tân: "thêm, cập nhật lời nói luôn, push luôn". Thêm slide 24 (Golf VII) và 25 (STM32F411) trong `part_04.py`, hình và số lấy từ chương 5; giải thích ở `explain.py`; FLOW, QuyTac_PPT thành 25 slide. Commit từng file, push develop và release/company-machine; không đưa 3 ảnh jpg và PDF lý lịch.

### Lượt 56 (30/12/2026, cloud, CompanyMachine)
Tân hỏi nếu bỏ bậc μ = 0.24 thì còn mức nào trên 10 %, rồi bảo sửa và push. Lý do bỏ: dữ liệu Simulink đã lưu cho góc trượt thân xe tới khoảng 16° ở bậc đó (0.2-0.3° ở hai bậc trước), vượt giới hạn 10° của mô hình. Slide 11 nay gồm μ = 0.5, 0.33, vũng nước và cua gắt đường khô (Map +32.3 %, PID và MapPID dưới 0.05 %, mục 4.4); hình cắt ở 61.45 s; sửa lời nói, `explain.py`, FLOW, QuyTac_PPT. Dựng lại bằng LibreOffice nên `PPT_main.pdf` lần này không xuất từ PowerPoint.

### Lượt 57 (30/12/2026, cloud, CompanyMachine)
Tân hỏi về ghi chú "trung bình trong lúc quá độ" và lo thầy bắt bẻ, rồi bảo sắp lại cho hợp lý nhưng vẫn thấy được ưu thế của bộ PID. Mục 1.7 của quyển chỉ chấm mốc 10 % ở cửa sổ giữ cua, đoạn quá độ so bằng RMS, nên câu "vượt 10 % ở vũng nước" ở Lượt 56 là sai. Slide 11: bảng giữ cua ổn định (μ 0.5, 0.33, đường khô cua gắt), bảng riêng vũng nước theo RMS (0.38, 0.09, 0.05 N·m), bỏ mọi câu đạt/không đạt trên slide. Sửa lời nói, `explain.py`, FLOW, QuyTac_PPT.

### Lượt 58 (30/12/2026, cloud, CompanyMachine)
Tân hỏi mức lệch lớn nhất mà xe chưa trượt và bảo thêm vào dạng lệch so với mục tiêu. Trên đường trơn là vũng nước: Map −12.6 %, PID −0.84 %, MapPID −0.51 % (góc trượt thân xe tới khoảng 3°); trên đường khô là cua gắt +32.3 %, đã có. Slide 11 thêm hàng lệch trung bình vào bảng vũng nước, vẫn không chấm đạt/không đạt.

### Lượt 59 (30/12/2026, cloud, CompanyMachine)
Tân: phải vượt mốc 10 % mới nói được Map không đạt, lấy cùng cách như μ = 0.5 và 0.33, không lấy quá độ. Soát theo thời gian bậc μ = 0.24: góc trượt thân xe vượt 10° từ 65.1 s, còn cửa sổ 63-65 s Map đã lệch −14.1 %, gần bằng −13.94 % của quyển. Vậy lời khuyên bỏ bậc này ở Lượt 56 là thiếu căn cứ (chỉ xét góc trượt lớn nhất). Slide 11 trở lại ba bậc, bỏ vũng nước và cua gắt đường khô.
