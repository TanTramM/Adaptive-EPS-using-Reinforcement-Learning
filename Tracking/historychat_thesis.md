# Nhật ký khung THESIS (chỉnh sửa nội dung luận văn theo góp ý của thầy)

## TRẠNG THÁI HIỆN TẠI (2026-11-27, sau Lượt 17)

- Cấu trúc sáu chương theo mục lục đã duyệt (Lượt 10). Nguồn ở `Documents/Thesis/draft/v3/` (`front_head.txt`, `lists.txt`, `ch1.txt` đến `ch5.txt`, `README.md`), dựng bằng `tools/build_thesis_v3.py [N]` rồi `txt2docx.py --thesis` và `docx2pdf_word.py --fields --save-docx`. Đầu ra: `luanvan_v3_C1-C3.*` (bản đã gửi thầy, giữ nguyên), `luanvan_v3_C1-C4.*`, `luanvan_v3_C1-C5.*` (90 trang, mới nhất).
- `Documents/Thesis/luanvan.pdf` NAY LÀ bản v3 mới nhất (C1-C5, người dùng bảo Lượt 16); bản bảy chương cũ sao lưu ở `Desktop/Adaptive-EPS_backup_2026-11-27_luanvan_v2_truoc_thay_v3/`. `luanvan.docx` CHƯA thay được vì đang mở trong Word. Đừng chạy `tools/rebuild_thesis_v2.sh` (sẽ dựng lại bản bảy chương và ghi đè luanvan.*). `luanvan.txt`, `draft/v2/` chưa đụng.
- Chương 6, danh mục tài liệu, phụ lục, công trình, lý lịch CHƯA làm. Chương 4, 5 CHƯA commit (người dùng chưa bảo).
- Mục lục đã duyệt phần còn lại: C6 KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN (6.1, 6.2 hạn chế, 6.3), phụ lục A-C. Nguồn gợi ý cho C6: `draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch7.txt` (khung GOLF_B đã đồng bộ với 6.1 mới).

### VIỆC TREO (nhắc lại để không quên)

1. Sửa hình SAU KHI thầy xem (người dùng chốt Lượt 13): Hình 2.2 vẽ mũi tên F_yf ngược chiều khi alpha_f > 0 (phải hướng về phía bánh đang chỉ), cùng ảnh với `Figures/main/Fig_3_Tire_force.png` của bài báo; nhãn "Motor" còn trong Hình 1.1, 2.1, 3.5, 3.9, 3.10 (thuật ngữ mới là "động cơ").
2. (XONG Lượt 17) Đề mục 5.1 là "Xác thực mô hình bằng dữ liệu đo trên xe thực".
3. Chương 6 và phụ lục phải có các mục mà Chương 1 đến 5 đã dẫn: 6.2 (giới hạn: kích thích chu kỳ 0.67 s chưa có trong CALIB, mức ±20 % và các ngưỡng do luận văn chọn), 6.3 (hướng phát triển: phép thử đặt bảng bản đồ bằng không trong MapPID), Phụ lục C.3 (chi tiết lưới tìm kiếm); áp bảng thuật ngữ thống nhất trong README.
4. (XONG Lượt 17) Chương 5 đã ghép từ hai bản lẻ; nếu hai khung GOLF_B, VERIFY_P2 sửa tiếp bản lẻ thì phải ghép tay lại vào `draft/v3/ch5.txt` (bảng nguồn trong README).
5. Hình của Chương 4 còn nhãn cũ, sửa sau khi thầy xem cùng nhóm ở mục 1: "(a) cả chuỗi" trong Hình 4.4, 4.6, 4.8 (hình của Chương 5 đã sửa ở Lượt 17) (nhãn `panel_all` ở `tools/make_fig_thesis_ch5_labels.json`, đổi thành "cả kịch bản" rồi chạy lại `tools/make_fig_thesis_ch5.m`). Hình 4.2 đã vẽ lại ở Lượt 14.
6. Câu mới ở mục 4.2.3 (ngưỡng e_rel ban đầu 5 % rồi nâng lên 10 %, tìm lại cả ba bộ) lấy từ CLAUDE.md và PhuongPhap_TimThamSo.txt mục 13; người dùng xác nhận đúng ý chưa.
7. Phản biện giả định còn chạm Chương 1-3, người dùng chưa yêu cầu: B1, B2 (mục tiêu tính từ a_y đo; bảng xác lập dùng làm mục tiêu động), B3 (Map không bù ma sát; câu "kết quả về cấu trúc" ở phần hiệu chỉnh), B6 (xóa tín hiệu cảnh báo mất bám).

## BẢN NÉN

Nén lần cuối: Lượt 8 (khung mới tạo ở Lượt 13, gộp luôn khi tạo).

- Lượt 1-3: đọc repo, nhật ký, md luận văn; nhận góp ý của thầy (bỏ chữ "đặt vấn đề", "lí do chọn đề tài" ở đề mục, không bỏ nội dung; chuẩn hóa thuật ngữ; lý thuyết của người khác vào chương 2, phần của mình vào chương 3 và 4; 4+5 gộp thành mô phỏng, 6 thành thực nghiệm). Người dùng ở máy công ty không vào được GitHub: gửi file kết quả lên khung chat.
- Lượt 4-8: phân tích, đề xuất thứ tự việc; yêu cầu tách rõ lý thuyết và phần mình làm, đề mục tự nhiên, chuyên nghiệp, không đặt câu hỏi, tham khảo luận văn thạc sĩ Bách khoa; bản 7 chương bị chê quá dài. Lỗi: lần đầu không search khi được gợi ý tham khảo luận văn mẫu.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 9 (2026-11-27) - Người dùng: "quá dài, gom 5 6 chương; trong ref đâu có luận văn mẫu, lấy đâu ra?"
- Gom còn 6 chương. Kiểm nguồn: `References/luanvan_mau.pptx` (34 ảnh một luận văn thạc sĩ Bách khoa TP.HCM bảo vệ 6/2026), tạo trên máy này 2026-11-20, vào git ở commit c2ea3562.

### Lượt 10 (2026-11-27) - Người dùng: viết đề mục từng chương, mục; tự nhiên, chuyên nghiệp; tìm thêm mục lục luận văn Bách khoa
- Đưa mục lục sáu chương đầy đủ; tham khảo mục lục luận văn BK TP.HCM (mẫu 2026; điện tử 2013; kỹ thuật lạnh 2017) và BK Hà Nội (2010) từ trang chia sẻ. Người dùng duyệt ở lượt sau.

### Lượt 11 (2026-11-27) - Người dùng: "làm, từ đầu tới hết chương 2 trước, phần còn lại không ghi vào docx và pdf"
- Viết `draft/v3` (phần đầu, Chương 1, Chương 2), `tools/build_thesis_v3.py`; kiểm công thức gốc tại PDF (Lee 2018, Li 2023, Li và Xia, Pacejka, Rajamani, Åström). PDF 30 trang, Word 0 vấn đề. Chương 2 chỉ còn lý thuyết của người khác. Thêm PIL vào 1.5-1.8. Sửa bảng viết tắt vỡ (nguồn luanvan.* hiện tại cũng lỗi: `tools/build_thesis_v2.py` chèn dòng "NRMSE |" thiếu khoảng trắng) và chú thích hướng đo góc trượt.
- Bài học: heredoc qua Bash làm mất dấu gạch ngược; script có LaTeX viết bằng công cụ Write.

### Lượt 12 (2026-11-27) - Người dùng: đề mục 1.2.2 "Điều kiện mặt đường ướt và trơn trong khai thác" nghe kì
- Đổi thành "Ảnh hưởng của mặt đường ướt và trơn đến cảm giác lái"; dựng lại, gửi file.

### Lượt 13 (2026-11-27) - Người dùng quyết 5 điểm; "làm xong thì làm tiếp chương 3, xong thì push lên lại"
- (1) Tóm tắt, Abstract: thêm đúng một câu "đã được kiểm chứng" trên vi điều khiển (người dùng: "chỉ nói được verify thôi"). (2) Hình: sửa sau khi thầy xem. (3) Đề mục 5.1: sửa khi làm Chương 5. (4) Sửa B7 (bỏ "giữ nguyên cảm giác lái", nói rõ mỗi xe cần bốn tham số của nhánh PID và bảng mô-men lái mục tiêu khớp bản đồ) và FHWA "khi mưa hoặc mưa phùn" (đã kiểm trang FHWA: "during rain or mist conditions"). (5) Tạo nhật ký này, thêm một dòng vào Tracking/CLAUDE.md.
- Viết `draft/v3/ch3.txt` (21 trang, 37 phương trình, 10 hình, 3 bảng): mô hình, mô-men lái mục tiêu, giới hạn, Map, PID, MapPID, so sánh; nêu rõ phần của luận văn. Sửa khi chuyển: câu tỉ số truyền 16 "sát biên dưới dải đo" sai (16 thấp hơn giá trị nhỏ nhất khoảng 3 %, phản biện C1); đổi ký hiệu e_p0 (cánh tay đòn tổng) thành e_c + t_0 để không trùng ký hiệu của tài liệu [1]; giải thích 0.0104 N·m gồm lượng tử hóa. PDF 52 trang, Word 0 vấn đề; đã xem từng trang chương 3.
- Commit và push CHỈ file của khung này (draft/v3, build_thesis_v3.py, nhật ký, Tracking/CLAUDE.md), không dùng sync_repo.sh vì khung khác đang sửa dở Chương 6 (Verification, cho_gop, ba script trong tools/).

### Lượt 14 (2026-11-27) - Người dùng: "tiếp tục làm chương 4, như theo dàn ý đã chốt"
- Trả lời câu hỏi trước đó: bản v3 mới tới hết Chương 3, chưa có Chương 4 (đúng như nhật ký).
- Viết `draft/v3/ch4.txt` (MÔ PHỎNG VÀ ĐÁNH GIÁ, 4.1 đến 4.9 đúng dàn ý Lượt 10, 24 trang, 12 phương trình, 11 hình, 9 bảng) từ ch4, ch5a, ch5b của v2; bảng nguồn và bảng đổi số nằm trong `draft/v3/README.md`. Số liệu giữ nguyên bản v2 (đã sinh từ csv), chỉ đổi số phương trình, hình, bảng, mục, tham chiếu sang Chương 3 và thuật ngữ thống nhất; đối chiếu nhanh `Documents/Thesis/figures/ch4_*.csv` và `ch5_numbers.csv` với Bảng 4.3, 4.4, 4.6.
- Sửa khi chuyển: (4.2) viết lại không dùng `\{ \}` trong `\brack{}` (bản v2 cũng hiển thị sai "R = [∏] max(R_g,1)1/3"); mục 4.2.3 ghi thêm lịch sử ngưỡng 5 % lên 10 % (cần người dùng xác nhận); bỏ câu "độ lệch của Map là điều phép so sánh muốn cho thấy"; Hình 4.2 vẽ lại (nhãn trong `tools/make_fig_thesis_add_labels.json`, chạy `make_fig_thesis_add.m` với `sel='4A'`, chép ra `figures/Hinh_4_2_Flow.png`); `tools/build_thesis_v3.py` nhận tham số N (số chương), mặc định gồm Chương 4. Bảng 4.9 thêm `@@W` để không xuống dòng.
- Dựng `luanvan_v3_C1-C4.docx/.pdf`: 76 trang, Word 0 vấn đề; đã xem từng trang Chương 4 (38-61), mục lục có đủ 4.1 đến 4.9 và các mục cấp 3. Bản `C1-C3` không đụng.
- Bài học: heredoc Python qua Bash làm mất dấu gạch ngược (lần đầu sửa JSON nhãn hình không khớp chuỗi `\geq`); sửa file có LaTeX bằng công cụ Edit. Khung VERIFY_P2 (Lượt 33): chốt không lọc 3 Hz, Chương 5 sẽ bỏ câu lọc ở phần phương pháp.
- Chưa commit: người dùng chưa bảo; khung khác đang sửa dở `Verification/`, `cho_gop/`, `historychat_golf_b.md`.

### Lượt 15 (2026-11-27) - Người dùng: "gộp vô pdf và docx của luận văn chưa, nếu chưa thì làm đi"
- Trả lời: Chương 4 đã nằm trong `luanvan_v3_C1-C4.docx/.pdf`; không ghi đè `Documents/Thesis/luanvan.*` (bản bảy chương v2) khi chưa được bảo; hỏi có thay không.

### Lượt 16 (2026-11-27) - Người dùng: "tôi muốn cập nhật thẳng luanvan.pdf luôn"
- Sao lưu luanvan.pdf, luanvan.docx (bản ngày 21/11) ra `Desktop/Adaptive-EPS_backup_2026-11-27_luanvan_v2_truoc_thay_v3/`; chép bản C1-C4 đè luanvan.pdf. luanvan.docx báo "Device or resource busy" (đang mở trong Word), chưa thay.

### Lượt 17 (2026-11-27) - Người dùng: "2 khung kia đã làm xong 6.1 và 6.2 của phần verification, ghép lại hoàn chỉnh, kiểm tra lại một lượt, sửa hết rồi báo đã sửa gì"
- Đọc lượt mới nhất của GOLF_B (Lượt 11-14: bỏ K_us, IONIQ 5 chạy lại cùng cách với Golf) và VERIFY_P2 (Lượt 34: bản lẻ `muc_6_2_pil.txt`, bỏ SIL, thêm hai hình kiến trúc; dặn khi ghép phải sửa câu SIL ở kết luận chương).
- Viết `draft/v3/ch5.txt` (THỰC NGHIỆM KIỂM CHỨNG: 5.1.1-5.1.5, 5.2.1-5.2.4, 5.3; 5 hình, 5 bảng, không phương trình) từ `cho_gop/.../ch6.txt` (6.1, 6.3) và `Verification/muc_6_2_pil.txt` (6.2); không sửa hai file nguồn. Bảng nguồn và bảng đổi số trong README.
- Đối chiếu số: Bảng 5.1-5.3 và các dải bốn cách chia với `Result/Verification/RealData/GolfB/GolfB_summary.txt`, `KitB/KitB_summary.txt` (số gộp 135 s của IONIQ 5 tính lại từ hai lần chia: a_y 0.058 g, 17.4 %; động học 0.062 g, 18.7 %), Bảng 5.4, 5.5, xung 0.80 N·m, dải trễ 1 ms với `PIL/results/PIL_replay_summary_s99999.csv`, `PIL_closedloop_s99999.csv`, `PIL_tasample_s99999.csv`: khớp hết.
- Sửa: kết luận chương bỏ câu dựa vào SIL; thứ tự hình 6.2 (ảnh board được nhắc trước hai sơ đồ) nhờ tách 5.2.1/5.2.2; "11 đến 14 % của 0.4 g" thành 11 đến 15 % (0.058/0.4 = 14.5 %); bỏ "(tính từ tín hiệu chưa lọc)" vì không còn lọc; mọi tham chiếu sang số v3 (danh sách trong README); thuật ngữ (kịch bản, động cơ, sớm – trễ pha, tốc độ yaw, $\delta_f$, định nghĩa L); chú thích Hình 5.3 dịch tên khối; hai nhãn hình (`make_fig_thesis_ch6_pil_arch.py`: trễ động cơ; `make_fig_thesis_ch6_pil_labels.json`: cả kịch bản), vẽ lại bằng chính hai script (in ra trung vị xung 0.172 và 0.155 N·m, khớp văn bản). Ngoài Chương 5: ch1 mục 1.7 sửa câu "một xe có thông số..., với độ cứng lốp nhận dạng..." cho đúng cách làm mới (nhận dạng trên cả hai xe, chạy thêm bộ thông số luận văn); lists.txt bỏ $K_{us}$, $M_w$, VDB (không còn dùng), thêm CRC, MIL, UART, $L$, $\delta_0$; giữ RL vì Chương 6 sẽ dùng.
- Kiểm toàn bản bằng script: mọi "mục", "Hình", "Bảng", số phương trình đều có đích, trừ mục 6.2, 6.3 (chờ Chương 6); số trong ngoặc còn lại là số của tài liệu ngoài ([16], [17]) hoặc số trong Bảng 5.2.
- Dựng `luanvan_v3_C1-C5.*`: 90 trang, Word 0 vấn đề; đã xem từng trang Chương 5. Chép đè `Documents/Thesis/luanvan.pdf`; `luanvan.docx` vẫn bị Word khóa.
- Chưa commit.
