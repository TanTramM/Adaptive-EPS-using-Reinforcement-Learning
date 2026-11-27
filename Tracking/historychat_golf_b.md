# Nhật ký khung GOLF_B (chạy lại Golf VII theo cách B)

## TRẠNG THÁI HIỆN TẠI (2026-11-27, sau Lượt 14)

- Chương 6.1 đã làm đồng nhất hai xe (Lượt 11-14): hết K_us, PT (6.1), (6.2) và Hình 6.2 cũ; một cách xử lý chung ở 6.1.1; 6.1.3 IONIQ 5 chạy lại cùng cách với Golf bằng `run_kit_b.m` (Bảng 6.3 mới, 5 mô hình, 148 s); 6.1.4 "Nhận xét và độ thực tế của đối tượng"; 6.3 và ch7 sửa theo. Hình PIL nay là 6.2, 6.3. docx, pdf 12 trang, Word 0 vấn đề. Chưa commit; người dùng chưa duyệt. Kết luận: trong dải 20-100 km/h, tới 0.4 g, đường khô, đối tượng bám a_y 0.04-0.06 g, yaw 8-13 %, cùng bậc độ lệch giữa hai kênh đo; chưa kết luận được về đường trơn.
- Chương 6 bản lẻ đã viết lại phần mở đầu, 6.1.1, 6.1.2 (Golf cách B, không lọc, mặt nạ 20-100 km/h và 0.4 g), đã push: `Documents/Thesis/Verification/chuong6_xacthuc.*` (12 trang), nguồn `draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt`, sinh bằng `tools/make_ch6_standalone.py`, hình bằng `tools/make_fig_thesis_ch6_golf.m`. Chưa gộp vào luận văn.
- Còn lại: IONIQ 5 chỉ 148 s trong dải (độ cứng nhận dạng không ổn định, chạm cận 6e5); 6.2 PIL chờ khung VERIFY_P2; chưa gộp vào luận văn. Câu giới hạn cũ "đối tượng phản ứng mạnh hơn khi tốc độ tăng" đã bỏ vì không còn căn cứ (độ lệch trung bình a_y của mô hình -0.03 đến -0.13 m/s²).
- Code mới: `Model/validation/RealData/script/load_kit_b.m`, `run_kit_b.m`; kết quả `Result/Verification/RealData/KitB/`.
- Code Golf: `run_golf_b.m`, `diag_golf_b_*.m`, `load_jkk.m` ('vcut', 'fc'), `identify_cum23.m` (nsub); kết quả `Result/Verification/RealData/GolfB/`.
- Làm tiếp trên máy khác: `git pull` trên `main`; repo GitHub nay RIÊNG TƯ (người dùng đổi 2026-11-27) và phải giữ riêng tư vì `References/Dataset_JKK/jkk_dataset_03` không có giấy phép đăng lại (muốn công khai lại phải xóa khỏi lịch sử git). `Dataset_KIT` (CC BY-SA 4.0) và `jkk_dataset_03` đã trong git.
- KHÔNG có trong git: `hlb-main` và các zip, tar trong `Dataset_JKK` (không script nào dùng); `PIL/docs/backup/` (firmware gốc của chủ board, cần để nạp lại trước khi trả board); `PIL/build/`, `PIL/f411/Debug`, `Release` (sinh lại); `scratch/` (hai script còn được nhắc tới ở `tools/handoff_2026-11-27/`); bộ nhớ của Claude và các bản sao lưu trên Desktop.

## BẢN NÉN

Nén lần cuối: Lượt 10. Bản đầy đủ trước khi nén: `Desktop/Adaptive-EPS_backup_2026-11-27_historychat_golf_b/`.

**Lượt 1-4 (27/11): chạy lại Golf theo cách B.**
- Lượt 1 (bản hướng dẫn còn lọc 3 Hz) bị dừng; làm lại KHÔNG lọc: trung bình 5 mẫu về 20 Hz, cắt chuỗi ở v < 20 km/h, mặt nạ khớp và chấm 20-100 km/h và |v·r| <= 0.4 g, bốn lần chia S0-S3. Thêm `'vcut'`, `'fc'` (mặc định cũ, hồi quy khớp 2e-14), `identify_cum23(..., nsub)`; RK4 4 bước con (lệch so 20 bước tối đa 1.5e-5 m/s²).
- Số chính (gộp 0.1-0.4 g, NRMSE a_y / yaw): bộ khớp 15.9-20.6 / 11.9-19.1 %; thông số luận văn 28.6-35.2 / 8.2-11.7 %; K_us khớp 2.02-2.51 độ/g, luận văn 0.99; tuyến tính và Magic Formula chênh <= 0.4 điểm. Chi tiết ở `HuongDan_ChayLaiGolf.md` mục 7 và `GolfB_summary.txt`.
- a_y đo 0.77-0.82 lần v·r trong cua ở cả năm tệp (nguyên nhân chưa xác định; giả thuyết mặt đường nghiêng chưa kiểm); khớp một kênh: chỉ a_y K_us 2.40, chỉ yaw 1.31 (`GolfB_channels.txt`, đã chạy lại từ script trong repo, khớp).
- Đề xuất chưa chọn: khớp lại S0 coi yaw = 0 là mất mẫu hoặc chỉ dùng mẫu >= 0.1 g (hàm mục tiêu bị mẫu < 0.1 g chi phối, 85 % mẫu); kiểm a_y − v·r theo dải và tốc độ.
- Lượt 4: push toàn bộ tiến độ mọi khung; chép hai script ngoài git vào `tools/handoff_2026-11-27/`.

**Lượt 5 (27/11): viết lại Chương 6 đến hết mục Golf.**
- Sao lưu `Desktop/Adaptive-EPS_backup_2026-11-27_chuong6_truoc_viet_lai_Golf/`. Bỏ PT e_RMS, NRMSE nên K_us, a_y ổn định thành (6.1), (6.2) (sửa số dẫn 6.1.3, 6.1.4, ch7); Bảng 6.2 mới; Hình 6.1 mới có đường v·γ và vùng xám không chấm; sửa câu sai "cả hai bộ không có mô-men vô-lăng". `test_sim_cum23` PASS; docx, pdf 12 trang, Word 0 vấn đề.
- Bài học: có khung khác ghi `draft/v3` cùng lúc thì chỉ commit file của mình, không dùng `sync_repo.sh`.

## NHẬT KÝ NGUYÊN VĂN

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

### Lượt 10 (2026-11-27) - Người dùng: "tôi đổi qua private rồi, bạn push hết lên đi"

- Kiểm API không đăng nhập trả 404 (repo riêng tư). `draft/v3` đã được khung của nó tự commit và push.
- Thêm `References/Dataset_JKK/jkk_dataset_03/` (36 tệp, 58 MB, blob trùng byte với file trên đĩa) kèm `README.md` (cảnh báo giữ riêng tư) và `.gitattributes`; sửa `.gitignore`. Không đẩy `hlb-main`, zip, tar (quá 100 MB hoặc trùng, không dùng) và `PIL/docs/backup/`.
- Đã NÉN nhật ký này (Lượt 1-5 vào bản nén).

### Lượt 11-14 (2026-11-27, ghi bù: file nhật ký bị ghi đè khi pull, nên bốn lượt được gộp ở đây) - Người dùng: bỏ K_us theo chốt; đơn giản Bảng 6.3; hỏi IONIQ 5 có đồng nhất với Golf chưa; "tôi pull rồi, bạn chạy đi"

- Lượt 11: bỏ K_us khỏi 6.1 (PT (6.1), (6.2), Hình 6.2 cũ; giữ độ cứng nhận dạng 64 300/75 700 so với 160 000 N/rad), đánh lại hình PIL 6.3, 6.4 thành 6.2, 6.3, sửa ch7 hai chỗ; dựng docx, pdf. Lượt 12: Bảng 6.3 cũ (mười tệp, trong/ngoài vùng) rút gọn. Lượt 13: trả lời CHƯA đồng nhất (Golf: trung bình 5 mẫu, không lọc, cắt 20 km/h, chấm 20-100 km/h và 0.4 g, thêm thông số luận văn; IONIQ 5 cũ: lọc 3 Hz, v >= 4 m/s, tới 1.2 g, chỉ thông số tác giả); viết `load_kit_b.m`, `run_kit_b.m`; dữ liệu thô khi đó chưa có trên máy, người dùng chép (sau đó đã push vào git ở Lượt 9-10 của khung này).
- Lượt 14: chạy `run_kit_b.m` (NSUB = 4 như Golf). Cắt 20 km/h và đoạn >= 10 s còn 8/10 tệp, 148 s (a_2 và đá lát không còn đoạn nào), v 20-47.5 km/h, góc bánh tới 21.7° (p99 17.9°), 47 % mẫu trong vùng góc nhỏ; vì quá ít nên chia K0 khớp a_1, a_5, a_6, a_9 (77 s) kiểm a_3, a_4, a_7, a_8 (71 s), K1 đổi chỗ. Lỗi đã gặp: struct rỗng thiếu trường nên nối mảng lỗi; kích thước E sai.
- Số chính (0.1-0.4 g, 135 s gộp hai lần chia): thông số luận văn e_RMS a_y 0.058 g, NRMSE a_y 17.4 %, yaw 13.3 % (13.8 và 12.9 theo từng lần chia); thông số tác giả 14.4 / 7.6 %; độ cứng nhận dạng 15.5 / 3.7 %; tuyến tính 15.4 / 3.8 %; động học 18.7 / 7.8 %. Độ cứng nhận dạng 105 455/147 975 (K0) và 280 558/600 000 (K1, chạm cận): không coi là kết quả đo.
- Sửa ch7 hạn chế thứ tư: câu "hai bộ số đo không có các tín hiệu này" thành đúng (IONIQ 5 không đo mô-men vô-lăng; Golf có mô-men vô-lăng, thiếu mô-men trợ lực). Sao lưu ở `Desktop/Adaptive-EPS_backup_2026-11-27_chuong6_truoc_bo_Kus/`.
