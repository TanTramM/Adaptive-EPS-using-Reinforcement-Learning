# Bản sửa chờ gộp: Chương 6 bỏ phần T_r (2026-11-25)

Người dùng muốn Chương 6 mới ở dạng file lẻ (`Documents/Thesis/Verification/chuong6_xacthuc.txt/.docx/.pdf`), CHƯA gộp vào luận văn. Luận văn tổng (`draft/v2/`, `luanvan.*`) giữ bản trước ngày 25/11 (còn phần T_r).

Khi người dùng bảo gộp:
1. Chép `ch1.txt`, `ch6.txt`, `ch7.txt`, `appC.txt` vào `Documents/Thesis/draft/v2/` và `build_thesis_v2.py` vào `tools/` (kiểm trước: nếu các file đó đã được sửa thêm sau 25/11 thì ghép tay phần khác nhau, đừng chép đè).
2. Chép `Hinh_6_3_TanXa.png` vào `Documents/Thesis/figures/`; xóa `Hinh_6_3_Tr_canhtay.png`, `Hinh_6_4_Tr_thoigian.png`, `Hinh_6_5_TanXa.png` khỏi đó.
3. `bash tools/rebuild_thesis_v2.sh`, rồi `txt2docx.py --thesis`, rồi `python -I -X utf8 tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx`.

Các sửa kèm theo: ch1 (1.6 "mục 6.1"; 1.8 bố cục thêm "chạy ba bộ điều khiển trên vi điều khiển"), ch7 (nội dung thứ năm, giới hạn thứ tư, hướng thứ nhất: bỏ T_r, thêm câu về mức ±20 %), appC (bỏ run_kit_tr, test_tr_thesis), build_thesis_v2.py (bỏ ký hiệu M_w, thêm viết tắt PIL).

Cập nhật 2026-11-25 (Lượt 22): `ch6.txt` ở đây là NGUỒN của bản lẻ (viết lại 6.1: vùng góc nhỏ, tính không đủ lái, Bảng 6.3 mới); bản lẻ sinh từ file này bằng cách đổi số tài liệu bản nháp sang số luận văn (16→17, 17→18, 27→31, 29→28, 30→27, 31→29, 32→30). `ch7.txt` đã sửa câu kết luận về IONIQ 5 cho khớp.

Cập nhật 2026-11-25 (Lượt 23, viết lại 6.1): hình mới nằm trong thư mục này: `Hinh_6_1_Golf.png`, `Hinh_6_2_TiSo.png`, `Hinh_6_3_KIT.png` (bỏ `Hinh_6_3_TanXa.png`); `ch6.txt` trỏ thẳng tới các hình ở đây. Khi gộp, chép ba hình sang `Documents/Thesis/figures/` (đổi tên không trùng các hình 6.x cũ) và sửa đường dẫn trong `ch6.txt`. `ch7.txt` đã đồng bộ với 6.1 mới (nội dung thứ năm, giới hạn thứ tư).

Cập nhật 2026-11-26 (khung VERIFY_P2, người dùng bảo "viết lại toàn bộ chương verification, ngắn gọn"): `ch6.txt` viết lại GỌN cả 6.1 và 6.2 (bản cũ ở Desktop/Adaptive-EPS_backup_2026-11-26_chuong6_truoc_viet_gon/). 6.1: bỏ Hình 6.3 cũ (đoạn chạy IONIQ 5) và các câu đổi I_z, độ cứng, độ trễ lốp (nên không còn dẫn [17] Pacejka và [27] VDB theo số bản nháp); 6.2 PIL: Bảng 6.4, 6.5, Hình 6.3 ảnh board `Figures/STM32_PIL.jpg`, Hình 6.4 `Documents/Thesis/figures/Hinh_6_5_PIL_SLIP.png` (sinh bởi tools/make_fig_thesis_ch6_pil.m). Phương trình vẫn (6.1)-(6.4), nên ch7 dẫn (6.4) vẫn đúng. Khi gộp: chép thêm hai hình này vào figures/ và sửa đường dẫn; sửa ch1 mục 1.6 ("chưa có thử nghiệm phần cứng") và ch7 mục 7.2 cho khớp 6.2. Bản lẻ sinh bằng bản sao của make_ch6_standalone.py (chỉ đổi ngày trong dòng ghi chú).

Cập nhật 2026-11-27 (khung GOLF_B, người dùng bảo "làm lại phần 6 từ đầu đến hết Golf"): viết lại phần mở đầu, 6.1.1 và 6.1.2 theo số của `Result/Verification/RealData/GolfB/` (không lọc thông thấp, 20-100 km/h, tới 0.4 g, thêm so với thông số luận văn); Hình 6.1 mới sinh bằng `tools/make_fig_thesis_ch6_golf.m`; bỏ hai phương trình e_RMS, NRMSE nên K_us và a_y ổn định nay là (6.1), (6.2) (đã sửa số dẫn ở 6.1.3, 6.1.4 và ch7 mục thứ năm). Bản lẻ sinh bằng `tools/make_ch6_standalone.py`. Khi gộp còn phải sửa ch7 mục hạn chế thứ tư: câu "Hai xe đo có hệ số không đủ lái khoảng 2 độ/g" (Golf nay 1.31 đến 2.51) và câu "hai bộ số đo không có các tín hiệu này" (bộ Golf CÓ kênh mô-men lái, chỉ không có mô-men trợ lực).

Cập nhật 2026-11-27 (khung GOLF_B, Lượt 9): bỏ hệ số không đủ lái K_us và hai phương trình (6.1), (6.2) khỏi 6.1; bỏ Hình 6.2 (tỉ số, `Hinh_6_2_TiSo.png` không còn dùng), hình PIL thành 6.2 và 6.3; ch7 sửa hai chỗ theo; bản lẻ dựng lại bằng `tools/make_ch6_standalone.py`.
