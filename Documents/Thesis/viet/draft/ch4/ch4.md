# Kế hoạch: Chương 4

Nguồn: `ch4.txt` (sửa ở đây). `ch4.docx`, `ch4.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch4`.

## Đề mục
- CHƯƠNG 4. MÔ PHỎNG VÀ ĐÁNH GIÁ
- 4.1. Thiết lập mô phỏng
- 4.2. Hiệu chỉnh tham số bộ điều khiển
- 4.2.1. Kịch bản hiệu chỉnh
- 4.2.2. Chỉ tiêu hiệu chỉnh
- 4.2.3. Ràng buộc và tiêu chí chấp nhận
- 4.2.4. Quy trình tìm kiếm và lựa chọn tham số
- 4.2.5. Kết quả hiệu chỉnh
- 4.3. Kịch bản và chỉ tiêu đánh giá
- 4.4. Kịch bản 1: Quay vòng ổn định trên đường khô
- 4.5. Kịch bản 2: Thay đổi vận tốc và hệ số bám
- 4.6. Kịch bản 3: Đánh lái liên tục
- 4.7. Tổng hợp và so sánh kết quả
- 4.8. Kết luận chương

## Hình và bảng
- Hình 4.1: Mặt Pareto của Map, PID và MapPID trên tập seed chung
- Hình 4.2: Mô-men thanh xoắn và mô-men lái mục tiêu của ba bộ trong STEADY
- Hình 4.3: Mô-men thanh xoắn và mô-men lái mục tiêu của ba bộ trong SLIP
- Hình 4.4: Thang hệ số bám của SLIP
- Hình 4.5: Mô-men thanh xoắn và mô-men lái mục tiêu của ba bộ trong WEAVE
- Bảng 4.1: Các cửa sổ chấm điểm của CALIB
- Bảng 4.2: Tham số của các thiết kế được chọn
- Bảng 4.3: Chỉ tiêu của các thiết kế được chọn trên CALIB
- Bảng 4.4: Các đoạn của ba kịch bản đánh giá
- Bảng 4.5: Chỉ tiêu toàn kịch bản (khoảng 2 đến 100 s) của ba bộ trên ba kịch bản
- Bảng 4.6: Chênh lệch tương đối (4

## Ghi chú
- Đã bỏ mục độ bền vững ±20 %, các hình và phép phụ rối (28/11).
- Số trong chương sinh từ csv (`tools/make_ch5_numbers.py`); Hình đáp ứng vẽ bằng `tools/make_fig_thesis_ch4_resp.m`.

## Việc còn lại (kế hoạch `Documents/Shared/kehoach/KeHoach_LuanVan.md`)
- K2: thay mục 4.3 bằng phương pháp đánh giá mới (chênh lệch có cảm nhận được không, độ nhạy theo lựa chọn đánh giá).
- K3: mục độ nhạy theo thông số xe (mục mới trước kết luận chương), khoảng có nguồn.
- Kế hoạch chi tiết của khung đánh giá: `Documents/Shared/kehoach/KeHoach_DoNhay_K2K3.md`.
- Phản biện B13 (cách đọc chênh lệch với mốc JND) thuộc K2.
