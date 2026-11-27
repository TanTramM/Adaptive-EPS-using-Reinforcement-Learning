# Nhật ký khung GOLF_B (chạy lại Golf VII theo cách B)

## TRẠNG THÁI HIỆN TẠI (2026-11-27, sau Lượt 8)

- **VIỆC CHỜ SỬA NGAY (người dùng dặn "lưu ý lại phần này, để xíu sửa luôn", CHƯA sửa): bỏ phần hệ số không đủ lái (K_us) khỏi Chương 6.** Phạm vi: 6.1.2 bỏ PT (6.1), (6.2) và mọi số K_us (đoạn công thức, đoạn mô hình động học, đoạn hai kênh đo, đoạn bốn cách chia, đoạn tóm lại, câu độ nhạy), giữ độ cứng nhận dạng 64 300 / 75 700 so với luận văn 160 000 N/rad; 6.1.3 bỏ Hình 6.2 và phần giải thích bằng K_us, giữ bảng, một câu về vùng góc nhỏ (mẫu nhanh hơn); 6.1.4 và ch7 (hai đoạn dẫn (6.2), K_us) sửa theo; đánh lại số hình 6.3, 6.4 thành 6.2, 6.3 (cả ch7, README nếu dẫn). Đề xuất giữ MỘT câu giới hạn: đối tượng luận văn phản ứng với góc lái mạnh hơn xe đo khi tốc độ tăng và phép thử độ bền mục 5.6 chưa phủ khác biệt này. Chờ người dùng bảo "làm" (kèm chốt câu giới hạn).
- Chương 6 bản lẻ đã viết lại phần mở đầu, 6.1.1, 6.1.2 (Golf cách B, không lọc, mặt nạ 20-100 km/h và 0.4 g): `Documents/Thesis/Verification/chuong6_xacthuc.*` (12 trang), nguồn `draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt`, sinh bằng `tools/make_ch6_standalone.py`, hình bằng `tools/make_fig_thesis_ch6_golf.m`. Chưa gộp vào luận văn.
- 6.1.3 IONIQ 5 CHƯA đổi cách xử lý: vẫn lọc 3 Hz, v >= 4 m/s, tới 1.2 g.
- ch7 mục hạn chế thứ tư còn hai câu sai hoặc cũ: "hai xe ... khoảng 2 độ/g" và "hai bộ số đo không có các tín hiệu này" (bộ Golf CÓ kênh mô-men lái, thiếu mô-men trợ lực).
- Code Golf: `run_golf_b.m`, `diag_golf_b_*.m`, `load_jkk.m` ('vcut', 'fc'), `identify_cum23.m` (nsub); kết quả `Result/Verification/RealData/GolfB/`.
- `Documents/Thesis/draft/v3/` và `tools/build_thesis_v3.py` là của khung khác đang làm, khung này không commit.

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

### Lượt 5 (2026-11-27) - Người dùng: "làm lại phần 6 từ đầu đến hết golf, xong rồi push luôn để tôi xem"

- Đọc Lượt 26-33 và README bản chờ gộp của VERIFY_P2; sao lưu `Desktop/Adaptive-EPS_backup_2026-11-27_chuong6_truoc_viet_lai_Golf/`.
- Viết lại phần mở đầu, 6.1.1, 6.1.2; Bảng 6.1 sửa dòng Golf; Bảng 6.2 mới (bốn mô hình, a_y và yaw theo dải); bỏ PT e_RMS, NRMSE nên K_us, a_y ổn định thành (6.1), (6.2), sửa số dẫn ở 6.1.3, 6.1.4, ch7; một câu ở 6.1.4 đổi theo khoảng K_us mới.
- Hình 6.1 mới (MATLAB): thêm đường v·γ đo, tô xám mẫu không chấm (48 mẫu, đều do trên 0.4 g). `test_sim_cum23` PASS (lệch 8e-15).
- Phát hiện câu cũ sai: "cả hai bộ không có mô-men vô-lăng" (JKK có `SteeringTorque`, không có mô-men trợ lực); đã sửa trong 6.1.1.
- Chạy lại `diag_golf_b_channels`, `diag_golf_b_offset` từ bản trong repo để xác nhận số đưa vào chương.
- Dựng docx, pdf: 12 trang, Word 0 vấn đề, tham chiếu bảng, hình, PT khớp.

### Lượt 6 (2026-11-27) - Người dùng: bản này đã cập nhật không lọc thông thấp và lọc theo dải làm việc chưa

- Trả lời: Golf đã (chỉ trung bình 5 mẫu; cắt chuỗi ở v < 20 km/h; mặt nạ khớp và chấm 20-100 km/h, |v·r| <= 0.4 g); IONIQ 5 chưa. Chỉ trả lời.

### Lượt 7 (2026-11-27) - Người dùng: "đã bỏ góc chưa đủ lái chưa?"

- Trả lời: chưa; liệt kê chỗ còn K_us, đề xuất bỏ và giữ một câu giới hạn. Chỉ trả lời.

### Lượt 8 (2026-11-27) - Người dùng: "lưu ý lại phần này, để xíu sửa luôn"

- Ghi việc chờ sửa vào TRẠNG THÁI HIỆN TẠI (mục đầu); chưa sửa chương.


### Lượt 9 (2026-11-27) - Người dùng: "data set của 2 bộ đã push lên chưa, nếu chưa thì push lên (bản tải về và giải nén)"

- Cả hai trước đó bị `.gitignore`. Repo GitHub đang CÔNG KHAI.
- KIT (`References/Dataset_KIT/`, 49 tệp, 164 MB, lớn nhất 15 MB, md5 khớp manifest): CC BY-SA 4.0, đã thêm vào git kèm `README.md` ghi nguồn và `.gitattributes` (`* -text`); sửa `.gitignore`.
- JKK (`References/Dataset_JKK/jkk_dataset_03/`, 58 MB): trang nguồn và trang tổng không ghi giấy phép cho jkk_dataset_03, nên CHƯA đẩy, chờ người dùng quyết. `hlb-main` (1.6 GB và zip 1.3 GB, mã GPL, không script nào dùng) không đẩy.
