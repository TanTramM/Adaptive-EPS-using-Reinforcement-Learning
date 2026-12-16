# Nhật ký khung PPT (lịch sử làm slide bảo vệ, mở 16/12/2026)

Việc của khung: lên kế hoạch thuyết trình 20-25 phút và dựng file PowerPoint bảo vệ luận văn (bản tiếng Việt đã nộp). Khung chạy trên Claude cloud (không có MATLAB, không có Word), chỉ ghi file nhật ký này và các file trong `Documents/Thesis/viet/thuyet_trinh/` và `tools/ppt_baove/`. Quy tắc chung theo `Tracking/CLAUDE.md`.

## TRẠNG THÁI HIỆN TẠI (16/12/2026)

- Tan đã nộp bản Việt (luanvan 118 trang, commit `96ecf39`). Việc còn lại: thuyết trình bảo vệ 20-25 phút, trọng tâm thuật toán, phương pháp hiệu chỉnh (calib) và đánh giá.
- Kế hoạch nói: `Documents/Thesis/viet/thuyet_trinh/KeHoach_ThuyetTrinh_BaoVe.md` (bản 2). 28 slide khoảng 23 phút: A mở đầu 1-2, B mô hình hóa 3-7, C thuật toán 8-12, D hiệu chỉnh 13-18, E đánh giá 19-24, F dữ liệu Golf và PIL 25-26, G kết luận 27-28. Có bảng slide dự phòng, cách cắt còn 20 phút và 13 câu hỏi hội đồng kèm gợi ý trả lời.
- File slide: `Documents/Thesis/viet/thuyet_trinh/BaoVe_LuanVan_TramMinhTan.pptx` (28 slide chính và 6 slide dự phòng, có ghi chú lời nói trong Notes), bản xem nhanh `BaoVe_LuanVan_TramMinhTan_xemtruoc.pdf` (xuất bằng LibreOffice nên font có thể hơi khác PowerPoint).
- Giao diện: nền trắng, tiêu đề Cambria màu xanh đậm 23415A, chữ Calibri; Map 0072BD, PID D95319, MapPID 77AC30 đúng màu hình MATLAB trong luận văn. Tiêu đề mỗi slide là một câu kết luận. Biểu đồ PowerPoint gốc (sửa số được) ở slide 14, 18, 23, 24, 25; hình còn lại lấy từ `Documents/Thesis/viet/draft/chN/`.
- Mã dựng: `tools/ppt_baove/eqs.py` (vẽ công thức thành PNG bằng matplotlib mathtext, fontset stix) và `tools/ppt_baove/build.js` (pptxgenjs, `node build.js [đường ra]`). Đường dẫn trong hai file đang là `/tmp/ppt/...` của máy cloud (hình ở `/tmp/ppt/img/`, công thức ở `/tmp/ppt/eq/`, kích thước ở `/tmp/ppt/sizes.json`) và `apply_theme.js` của skill pptx; chạy lại trên PC phải sửa các đường này trước.
- Ví dụ số tự tính cho phần mô hình hóa (không có sẵn trong luận văn, chưa chạy lại trên Simulink): 60 km/h, 0.3 g, F_yf = 2729 N với mọi μ; μ = 0.8 / 0.5 / 0.35 cho α_f = 1.00 / 1.06 / 1.28°, t_p = 21.8 / 19.6 / 15.7 mm, T_r = 7.64 / 7.26 / 6.59 N·m (T_r giảm 13.7 %); ở 0.1 g T_r = 2.67 / 2.63 / 2.59 N·m. Cột lái: chu kỳ riêng 0.174 s, tỉ số cản 0.17; T_s = 2.8 N·m xoắn thanh xoắn khoảng 1.1°.
- Treo: Tan xem thử file và góp ý; đối chiếu nhanh ví dụ T_r ở trên với mô hình trước khi nói; slide 28 ghi bài JSTT là bản thảo chưa công bố, sửa nếu có thư chấp nhận.

## BẢN NÉN

Nén lần cuối: Lượt 0 (chưa nén).

## NHẬT KÝ NGUYÊN VĂN

### Lượt 1 (16/12/2026)
Người dùng bảo pull repo, kiểm lại, dừng các khung khác, không chạy gì. Kiểm: repo đã chuyển PUBLIC, lịch sử main đã viết lại và force-push, đầu main `96ecf39` (6 commit sau `c0e92b4`). Không có khung cloud nào đang chạy; công cụ không cho khung này lưu trữ phiên khác. Không sửa file.

### Lượt 2 (16/12/2026)
Người dùng đã nộp bản Việt, cần kế hoạch thuyết trình 20-25 phút, trọng tâm thuật toán, calib, đánh giá, viết thành file md chi tiết. Đọc luanvan.txt bản nộp, viết `KeHoach_ThuyetTrinh_BaoVe.md` bản 1 (28 slide, slide dự phòng, 13 câu hỏi hội đồng).

### Lượt 3 (16/12/2026)
Người dùng muốn phần mở đầu gộp còn tối đa 2 slide và phải giải thích kỹ phần mô hình hóa vì khó hiểu. Sửa kế hoạch thành bản 2: mở đầu 2 slide (bìa và vấn đề, mục tiêu), mô hình hóa 5 slide (sơ đồ tổng, cột lái, lốp và vết lốp, thân xe động cơ cảm biến, mô-men mục tiêu và giới hạn) kèm ví dụ số ở 60 km/h, 0.3 g; gộp khâu bù sớm - trễ pha vào slide Map.

### Lượt 4 (16/12/2026)
Người dùng bảo dựa vào Word và các hình dựng file ppt chỉnh chu, đẹp nhưng không màu mè, coi như file đem đi bảo vệ. Lấy hình từ `Documents/Thesis/viet/draft/`, vẽ công thức bằng matplotlib, dựng bằng pptxgenjs theo bố cục kế hoạch bản 2: 28 slide và 6 slide dự phòng (Bảng 3.2, Bảng 1.1, Bảng B.1 và số ứng viên, Bảng 4.2 đầy đủ, trần 40 N·m và trễ lệnh, Bảng 5.2/5.3 Golf). Kiểm bằng validate.py (PASS) và xuất ảnh từng slide soát bố cục; sửa tiêu đề căn trái, chữ đậm có chỉ số dưới, công thức mảnh, đường ngưỡng 10 % ở slide 24, ghi chú giới hạn PIL ở slide 26. Gửi pptx và pdf xem trước.

### Lượt 5 (16/12/2026 22:38)
Người dùng bảo cập nhật file lịch sử, mở khung mới cho lịch sử làm ppt, commit và push hết. Tạo file này, thêm dòng khai báo khung PPT vào `Tracking/CLAUDE.md`, đưa kế hoạch, pptx, pdf vào `Documents/Thesis/viet/thuyet_trinh/` và mã dựng vào `tools/ppt_baove/`, thêm ghi chú vào `Tracking/repo_history.md` (không dựng lại phần tự động vì bản clone cloud là shallow, chỉ 51 commit), commit `733aaa2` và push lên main.
