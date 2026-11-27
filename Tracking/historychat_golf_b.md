# Nhật ký khung GOLF_B (chạy lại Golf VII theo cách B)

## TRẠNG THÁI HIỆN TẠI (2026-11-27, sau Lượt 4)

- Việc theo `Documents/Thesis/Verification/HuongDan_ChayLaiGolf.md` ĐÃ XONG (không lọc thông thấp); kết quả đã điền mục 7 của file đó. Chưa sửa Chương 6, chưa sửa luận văn. Đã commit và push cùng tiến độ các khung khác (Lượt 4, theo lệnh người dùng).
- Code: `Model/validation/RealData/script/run_golf_b.m` (mới), `diag_golf_b_channels.m`, `diag_golf_b_offset.m` (mới, chỉ đọc), `load_jkk.m` (thêm `'vcut'`, `'fc'`, mặc định cũ), `identify_cum23.m` (thêm tham số `nsub`, mặc định 1).
- Kết quả: `Result/Verification/RealData/GolfB/`.
- Số chính (gộp 0.1-0.4 g, NRMSE a_y / yaw): bộ khớp 15.9-20.6 / 11.9-19.1 %; thông số luận văn 28.6-35.2 / 8.2-11.7 %; K_us khớp 2.02, 2.07, 2.23, 2.51 độ/g (S0-S3).
- Cần người đọc kết quả biết: a_y đo ≈ 0.77-0.83 lần v·r trong cua ở cả năm tệp, nên K_us phụ thuộc kênh (S0: chỉ a_y 2.40, chỉ yaw 1.31). Nguyên nhân chưa xác định.
- Đánh giá lại (Lượt 3): hàm mục tiêu khi khớp bị chi phối bởi mẫu dưới 0.1 g (85 % mẫu tập khớp S0), nơi a_y lệch v·r một hằng khoảng +0.2 m/s² và có yaw = 0, nên δ0 và K_us là thỏa hiệp giữa hai kênh (δ0: chỉ yaw +0.041, chỉ a_y −0.065, cả hai −0.032 độ). Ghi chú cũ "yaw = 0 chỉ ảnh hưởng dải dưới 0.1 g" chưa đủ: các mẫu đó có vào hàm mục tiêu.
- Chờ: người dùng chọn có làm ba việc đề xuất không (khớp lại S0 để kiểm độ nhạy, kiểm a_y − v·r theo dải và tốc độ, vẽ lại hình có tô xám); khung VERIFY_P2 viết lại Chương 6.

## LÀM TIẾP TRÊN MÁY KHÁC (ghi ở Lượt 4, 2026-11-27)

- Lấy code: `git pull` trên `main`. Đọc trạng thái ở nhật ký từng khung; việc Golf đọc file này (mục Chờ trong `historychat_verify_p2.md` về "chạy Golf" đã cũ), PIL đọc `historychat_verify_p2.md` và `historychat_pil_*.md`.
- KHÔNG có trong git, cần chép tay nếu dùng:
  - `References/Dataset_JKK/` (3.1 GB). Chạy lại Golf chỉ cần 5 tệp trong `jkk_dataset_03/` (khoảng 33 MB): Dr001_2022-03-08_62A_M7A, Dr002_2022-03-08_M6A, Dr003_2022-05-09_M6A, Dr002_2022-03-08_62A_M7A, Dr003_2022-05-09_62A_M7A (.mat).
  - `References/Dataset_KIT/` (164 MB), cho các script `*kit*`.
  - `PIL/docs/backup/` (512 KB, firmware gốc của chủ board, cần để nạp lại trước khi trả board).
  - `PIL/build/`, `PIL/f411/Debug`, `Release`: sinh lại (`build_ctrl_mex`, build trong CubeIDE).
  - `scratch/` (62 MB, file tạm); hai script còn được nhắc tới đã chép vào `tools/handoff_2026-11-27/`.
  - Bộ nhớ của Claude (`C:/Users/Admin/.claude/projects/.../memory/`) và các bản sao lưu trên Desktop.
- Việc Golf đang chờ người dùng chọn: (a) khớp lại S0 kiểm độ nhạy, (b) kiểm a_y − v·r theo dải và tốc độ, (c) vẽ lại hình tô xám phần không chấm.

## BẢN NÉN

(chưa có; Nén lần cuối: Lượt 0)

## NHẬT KÝ NGUYÊN VĂN

### Lượt 1 (2026-11-27) - Người dùng: chạy lại Golf VII theo cách B (bản hướng dẫn còn lọc 3 Hz); sau đó "dừng lại hết"

- Thêm tùy chọn `'vcut'` vào `load_jkk.m`, tham số `nsub` vào `identify_cum23.m`, viết `run_golf_b.m`; chạy nền rồi dừng theo lệnh người dùng khi mới ghi được phần đầu `GolfB_summary.txt`. Không dùng số nào của lần này.

### Lượt 2 (2026-11-27) - Người dùng: làm lại theo hướng dẫn đã sửa (KHÔNG lọc 3 Hz), chạy S0-S3, điền mục 7, tạo nhật ký

- Đọc lượt mới nhất của khung VERIFY_P2 (Lượt 31-33): chốt không lọc, khung này được ghi đè `GolfB/`.
- Thêm `'fc'` vào `load_jkk.m` (0 = không lọc, mặc định 3 Hz); `run_golf_b.m` gọi `'vcut', 20/3.6, 'fc', 0`. Kiểm hồi quy: mặc định tái lập số giây và NRMSE a_y cũ (lệch 2e-14 điểm).
- RK4 4 bước con (cả khớp và chấm) vì ở 20 km/h một bước 50 ms không đủ an toàn trên cận C_alpha tới 400 000; lệch so 20 bước con tối đa 1.5e-5 m/s².
- Chạy xong S0-S3 và độ nhạy S0; số ở mục 7 của file hướng dẫn và `GolfB_summary.txt`. Thời gian khớp 2-8 phút mỗi lần.
- Kiểm thêm vì thông số luận văn bám yaw tốt hơn bộ khớp nhưng bám a_y kém hơn: hai kênh đo không nhất quán (a_y ≈ 0.8 v·r), khớp riêng từng kênh cho K_us 2.40 và 1.31 (`GolfB_channels.txt`).
- Hình `GolfB_S0_time.png`: đỉnh cua trong cửa sổ vượt 0.4 g (a_y đo khoảng 5.3 m/s²), phần đỉnh không được chấm.
- Bài học: `-batch` chạy khớp riêng kênh vượt 10 phút, nên chạy nền; với số đo xe thật nên so a_y với v·r trước khi diễn giải K_us.

### Lượt 3 (2026-11-27) - Người dùng: "đánh giá lại kết quả? có hợp lý không? những chỗ cần xem nên xử lý ntn"

- Chỉ phân tích, không chạy, không sửa file nào ngoài nhật ký này. VERIFY_P2 chưa có lượt mới sau Lượt 33.
- Kết luận vững: (1) mô hình một vết tốt hơn hẳn mô hình động học (a_y 16-35 % so với 62-73 %, yaw 8-19 % so với 19-27 %); (2) lốp tuyến tính và Magic Formula như nhau (≤ 0.4 điểm), tức Golf khô ≤ 0.4 g chỉ kiểm vùng tuyến tính, không nói gì về mu thấp; (3) mọi ước lượng K_us (1.31 đến 2.51) đều lớn hơn 0.99 của luận văn; (4) m, l_f, I_z giả định không quyết định kết quả.
- Kết luận không vững: giá trị K_us cụ thể, C_alpha tuyệt đối (độ cứng hiệu dụng), thứ hạng giữa bộ khớp và bộ luận văn (đảo theo kênh).
- Số mới rút từ `GolfB_summary.txt`: e_RMS a_y của bộ luận văn 0.43-0.48 m/s² gần đúng bằng độ lệch a_y − v·r 0.45-0.46 m/s² (gộp), tức bộ luận văn bám v·r và lệch a_y đúng bằng khoảng lệch giữa hai kênh. Độ lệch a_y − v·r theo dải tăng chậm hơn tỉ lệ (0.43-0.45, 0.47-0.50, 0.49-0.50 m/s² ở 0.1-0.2, 0.2-0.3, 0.3-0.4 g trong khi a_y tăng khoảng ba lần), nghiêng về giả thuyết mặt đường nghiêng (độ nghiêng ngang thoát nước khi đi thẳng, độ nghiêng trong cua) hơn là sai hệ số cảm biến; lệch khi đi thẳng +0.19-0.26 m/s² tương ứng g nhân 2-2.6 %. Chưa kiểm, chưa có nguồn; nghiêng thân xe làm số đo lớn hơn, ngược chiều.
- Đề xuất (chờ người dùng chốt): (a) khớp lại S0 hai lần để kiểm độ nhạy: coi yaw = 0 là mất mẫu; chỉ dùng mẫu |v·r| ≥ 0.1 g; (b) tính a_y − v·r theo dải và theo tốc độ, chỉ đọc, để biết nên viết câu nào ở Chương 6; (c) vẽ lại `GolfB_S0_time.png`, tô xám phần không chấm, không khớp lại. Chương 6 nên lấy yaw làm kênh chính, a_y kèm mốc đo 0.44-0.46 m/s², K_us viết thành khoảng; không thêm góc nghiêng đường vào mô hình.

### Lượt 4 (2026-11-27) - Người dùng: "cập nhật các file tracking, push lên hết các tiến độ, các file để tôi tiếp tục làm trên máy khác"

- Đẩy toàn bộ thay đổi đang có trong repo (của mọi khung: GOLF_B, VERIFY_P1, VERIFY_P2, PIL_C, PIL_FW, PIL_SIM; gồm cả `PIL/results` với .mat khoảng 38 MB để phân tích lại không cần board) bằng `tools/sync_repo.sh`. Xóa hai file `muc_5_7_kiemchung_thu.docx/.pdf` đi cùng commit (người dùng đã bảo xóa 2026-11-25).
- Chép hai script nằm ngoài git vào `tools/handoff_2026-11-27/` (`make_ch6_standalone.py`, `board_run.m`).
- Chỉ ghi nhật ký của khung này; nhật ký khung khác giữ nguyên như khung đó đã ghi.
- Thêm mục "Làm tiếp trên máy khác" ở trên (những thứ không có trong git).
