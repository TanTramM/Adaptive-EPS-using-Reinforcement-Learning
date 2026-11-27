# HƯỚNG DẪN CHẠY LẠI GOLF VII (cách B, dải làm việc của luận văn)

Viết 2026-11-27 bởi khung VERIFY_P2 theo yêu cầu người dùng. Khung chạy việc này ghi nhật ký riêng ở `Tracking/historychat_golf_b.md` (tạo mới), không ghi vào nhật ký khung khác. Toàn bộ trao đổi bằng tiếng Việt; code và comment `.m` bằng tiếng Anh.

**SỬA 2026-11-27 (người dùng chốt): KHÔNG lọc thông thấp 3 Hz** cho đỡ phức tạp. Một khung trước đã bắt đầu theo bản cũ (có lọc) và đã được dừng; nó để lại `load_jkk.m` có thêm tùy chọn `'vcut'`, `Model/validation/RealData/script/run_golf_b.m` và `Result/Verification/RealData/GolfB/GolfB_summary.txt` (chạy dở, số giây chấm tính trên tín hiệu ĐÃ lọc). Khung mới đọc lại hai file code đó, sửa theo mục 3 dưới rồi chạy lại từ đầu; được ghi đè các file trong `GolfB/`.

## 1. Mục đích

Đánh giá lại đối tượng của luận văn (lốp Magic Formula + thân xe một vết, mục 2.3 và 2.4) trên số đo Golf VII của bộ JKK, **chỉ trong dải làm việc của luận văn: 20 đến 100 km/h, gia tốc ngang tới 0.4 g**. Lần chạy cũ (17/11) dùng mọi đoạn v > 8 m/s, có cả 100-150 km/h, nằm ngoài dải đối tượng.

Câu hỏi cần trả lời bằng số:
1. Phương trình của luận văn, với độ cứng lốp khớp theo Golf, bám a_y và yaw rate tới đâu trong dải này.
2. Đối tượng với **thông số của luận văn** (`Model/shared/data/params.json`) bám tới đâu (đây là kết luận chính mà Chương 6 đang thiếu).
3. Kết quả có phụ thuộc việc chọn tệp nào để khớp không.

## 2. Dữ liệu (đã kiểm 2026-11-27)

- Thư mục `References/Dataset_JKK/jkk_dataset_03/` (không commit). 36 tệp; chỉ 5 tệp Dr001-Dr003 dạng `rawData` 100 Hz dùng được (30 tệp Dr004-Dr023 có góc bánh và mô-men lái bằng 0; `Dr002_2022-11-24_62B` chỉ có biến `segment`).
- Trường dùng: `VelocityX_ESP` (m/s), `SteeringAngle` (góc bánh trước, rad), `yawRateESP` (rad/s), `AccelerationY_ESP` (đơn vị **g**, nhân 9.81). Tệp gốc liên tục (GPS_time bước 0 hoặc 50 ms, khớp số mẫu).
- Số giây được chấm theo cách B (sau 2 s khởi động, đếm sơ bộ bằng Python, chưa trừ mẫu yaw mất):

| Tệp | dài (s) | chấm (s) | <0.1 g | 0.1-0.2 | 0.2-0.3 | 0.3-0.4 | ghi chú |
|---|---|---|---|---|---|---|---|
| Dr001_2022-03-08_62A_M7A | 3032 | 1788 | 1639 | 102 | 42 | 5 | 2 đoạn |
| Dr002_2022-03-08_M6A | 1671 | 193 | 117 | 49 | 27 | 0 | phần lớn trên 100 km/h |
| Dr003_2022-05-09_M6A | 1520 | 187 | 89 | 58 | 38 | 3 | chỉ 50-100 km/h |
| Dr002_2022-03-08_62A_M7A | 3121 | 1553 | 1445 | 81 | 24 | 3 | 3 đoạn |
| Dr003_2022-05-09_62A_M7A | 2934 | 1478 | 1361 | 100 | 11 | 6 | 3 đoạn, |v·r| tới 0.40 g |

## 3. Cách B (bắt buộc)

1. **Cắt chuỗi chỉ ở v < 20 km/h** (mô hình chia cho v); bỏ đoạn liên tục ngắn hơn 10 s. KHÔNG cắt ở 100 km/h: khi xe vượt 100 km/h mô hình vẫn chạy liền qua.
2. Mỗi đoạn: chỉ trung bình khối 5 mẫu để đưa 100 Hz về 20 Hz (bước 50 ms của mô phỏng). **KHÔNG lọc Butterworth 3 Hz** (bỏ `filtfilt`) cho mọi tín hiệu. Thêm tùy chọn vào `load_jkk.m`, ví dụ `'fc', 0` = không lọc, mặc định vẫn 3 Hz để kết quả cũ tái lập được. Mẫu yaw = 0 khi |v·δ/L| > 0.05 rad/s là mất mẫu (như cũ), nội suy tuyến tính chỉ để chạy liền, không chấm.
3. Mô phỏng `sim_cum23` từ trạng thái không ở đầu mỗi đoạn, chạy suốt đoạn.
4. **Mặt nạ chấm** (dùng cho cả hàm mục tiêu khi khớp lẫn khi chấm): sau 2 s đầu đoạn, mẫu yaw không mất, 20 ≤ v ≤ 100 km/h, |v·r| ≤ 0.4 g (v·r tính từ số không lọc).
5. Dải báo cáo theo |v·r|: <0.1, 0.1-0.2, 0.2-0.3, 0.3-0.4 g. Dải dưới 60 s chỉ báo cáo.
6. Thông số giả định giữ như cũ (`golf_params.m`: m 1380 kg, L 2.63 m, l_f = 0.45 L, I_z = m l_f l_r, C = 1.3, E = −1, μ = 1). Khớp C_alpha_f, C_alpha_r, δ0 bằng `identify_cum23.m` (cận và hàm mục tiêu như cũ), chỉ đổi tập mẫu sang mặt nạ trên.

## 4. Các lần chạy

| Lần | Tệp khớp | Tệp kiểm tra |
|---|---|---|
| S0 (chính) | Dr001 62A, Dr002 M6A, Dr003 M6A | Dr002 62A, Dr003 62A |
| S1 | Dr002 62A, Dr002 M6A, Dr003 M6A | Dr001 62A, Dr003 62A |
| S2 | Dr003 62A, Dr002 M6A, Dr003 M6A | Dr001 62A, Dr002 62A |
| S3 | chỉ Dr003 62A | bốn tệp còn lại |

Mỗi lần, trên tệp kiểm tra, chạy cùng đầu vào bốn mô hình: (a) độ cứng khớp, (b) **thông số luận văn** từ `params.json` (m 1573, l_f 1.1, l_r 1.58, C_alpha 160 000 N/rad mỗi cầu, I_z theo `cum3`; xem `diag_thesis_plant.m`), (c) xe đạp tuyến tính cùng độ cứng khớp, (d) động học a_y = v²δ/L. Với (b) vẫn trừ δ0 khớp được của lần đó (độ lệch điểm không là của cảm biến xe, không phải của mô hình).

## 5. Báo cáo cần có

- Mỗi lần S0-S3: C_alpha_f, C_alpha_r, δ0, K_us (độ/g); theo dải: số giây, RMS a_y đo, e_RMS a_y (m/s² và g), NRMSE a_y và yaw cho bốn mô hình; độ lệch trung bình a_y (mô hình trừ đo); thêm một dòng gộp 0.1-0.4 g.
- Bảng so S0-S3 (NRMSE a_y và yaw ở 0.1-0.2 g và gộp 0.1-0.4 g) để thấy độ phân tán theo cách chia.
- Độ lệch giữa a_y đo và v·r theo dải (mốc nhiễu đo, như cột cũ).
- Số thật cho Bảng 6.1 của dải mới: vận tốc min-max, |a_y| lớn nhất (đo, không lọc) và |v·r| lớn nhất trong mặt nạ, góc bánh lớn nhất và phân vị 99 %, tổng giây chấm của tập khớp và tập kiểm tra.
- Một hình kiểu `Hinh_6_1_Golf.png` (góc bánh, a_y, yaw theo thời gian; số đo, mô hình khớp, mô hình thông số luận văn) cho đoạn quẹo lớn nhất trong mặt nạ của tệp kiểm tra S0, vẽ bằng MATLAB.
- Độ nhạy (tùy chọn nếu kịp): m ±10 %, l_f/L 0.40-0.50, I_z ±20 % cho S0.

## 6. Nơi đặt và quy tắc

- Code: `Model/validation/RealData/script/`. KHÔNG đổi hành vi mặc định của các hàm cũ; thêm tùy chọn (ví dụ `load_jkk(file, dataDir, 'vcut', 20/3.6)` trả thêm trường mặt nạ) hoặc viết script mới tên `run_golf_b.m` (đã có bản dở của khung trước, xem đầu file; sửa tiếp, ghi rõ trong comment đầu script là không lọc). Đầu script: `run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script')` (setup_paths không thêm thư mục validation).
- Kết quả: `Result/Verification/RealData/GolfB/` (tạo mới), tên `GolfB_<S0..S3>_metrics.csv`, `GolfB_ident.csv`, `GolfB_summary.txt`, `GolfB_compare.csv`, hình `GolfB_S0_time.png`. Không ghi đè kết quả cũ ở `Result/Verification/RealData/`.
- MATLAB nền: `"/c/Program Files/MATLAB/R2023a/bin/matlab" -softwareopengl -batch "..."`, đường dẫn tuyệt đối.
- KHÔNG sửa Chương 6 (`Documents/Thesis/Verification/chuong6_xacthuc.*`, `Documents/Thesis/draft/v2/cho_gop/.../ch6.txt`), không sửa luận văn, không commit. Khung VERIFY_P2 sẽ viết lại Chương 6 sau khi người dùng xem kết quả.
- So phương án bằng lý do kỹ thuật; không lập luận kiểu "chọn trước hay sau khi thấy kết quả" (memory người dùng 2026-11-27). Báo đúng số, kể cả khi bốn cách chia lệch nhau nhiều.
- Xong thì: ghi tóm tắt số (bảng S0-S3 và dòng Bảng 6.1) vào cuối file này mục 7 và vào `Tracking/historychat_golf_b.md`, rồi báo người dùng.

## 7. Kết quả (khung chạy điền)

Khung GOLF_B, 2026-11-27, không lọc thông thấp. Code `run_golf_b.m`; số ở `Result/Verification/RealData/GolfB/` (`GolfB_summary.txt` có đủ mọi dải). Tùy chọn mới của `load_jkk.m` (`'vcut'`, `'fc'`) giữ mặc định cũ: chạy lại mặc định cho đúng số giây và NRMSE a_y cũ (lệch 2e-14 điểm). Một khác biệt so với lần cũ: tích phân RK4 dùng 4 bước con mỗi 50 ms (cả khớp và chấm), vì ở 20 km/h một bước con không đủ an toàn trên toàn cận C_alpha; so với 20 bước con, a_y lệch không quá 1.5e-5 m/s².

Giây được chấm theo tệp: Dr001 62A 1788, Dr002 M6A 193, Dr003 M6A 188, Dr002 62A 1553, Dr003 62A 1478 (khớp bảng mục 2).

### 7.1. Thông số khớp

| Lần | C_alpha_f (N/rad) | C_alpha_r (N/rad) | δ0 (độ) | K_us (độ/g) | giây khớp / kiểm tra |
|---|---|---|---|---|---|
| S0 | 64 286 | 75 690 | −0.032 | 2.02 | 2169 / 3031 |
| S1 | 64 797 | 77 261 | −0.034 | 2.07 | 1934 / 3266 |
| S2 | 59 998 | 71 467 | −0.079 | 2.23 | 1858 / 3341 |
| S3 | 55 030 | 66 577 | −0.094 | 2.51 | 1478 / 3722 |

Thông số luận văn: 160 000 / 160 000 N/rad, K_us 0.99 độ/g.

### 7.2. So S0-S3 trên tệp kiểm tra, NRMSE (%) ghi là a_y / yaw

| Lần | Dải | giây | khớp | luận văn | tuyến tính | động học |
|---|---|---|---|---|---|---|
| S0 | 0.1-0.2 g | 181 | 26.7 / 12.5 | 44.7 / 8.8 | 26.7 / 12.5 | 83.9 / 23.9 |
| S1 | 0.1-0.2 g | 202 | 24.1 / 14.5 | 42.9 / 9.4 | 24.1 / 14.4 | 83.8 / 26.2 |
| S2 | 0.1-0.2 g | 183 | 20.4 / 18.9 | 37.7 / 12.6 | 20.4 / 18.9 | 80.0 / 25.7 |
| S3 | 0.1-0.2 g | 290 | 19.3 / 22.3 | 41.5 / 15.4 | 19.3 / 22.2 | 89.8 / 35.1 |
| S0 | 0.1-0.4 g | 225 | 20.6 / 11.9 | 35.2 / 8.3 | 20.7 / 11.8 | 67.5 / 22.5 |
| S1 | 0.1-0.4 g | 266 | 18.7 / 12.5 | 33.0 / 8.2 | 18.8 / 12.5 | 65.9 / 21.3 |
| S2 | 0.1-0.4 g | 258 | 17.1 / 16.3 | 28.6 / 9.7 | 17.1 / 16.2 | 62.4 / 18.8 |
| S3 | 0.1-0.4 g | 432 | 15.9 / 19.1 | 32.6 / 11.7 | 15.8 / 19.1 | 72.8 / 27.3 |

e_RMS của a_y, gộp 0.1-0.4 g (m/s²): khớp 0.24-0.28 (0.025-0.029 g); luận văn 0.43-0.50 (0.044-0.051 g); a_y đo lệch v·r 0.44-0.46. Độ lệch trung bình a_y (mô hình trừ đo, m/s²): khớp −0.08 đến +0.07; luận văn −0.13 đến +0.06.

### 7.3. S0 (chính) theo dải

| Dải | giây | RMS a_y đo | a_y đo − v·r (RMS) | e_RMS a_y khớp / luận văn (m/s²) | NRMSE a_y khớp / luận văn / tuyến tính / động học | NRMSE yaw khớp / luận văn / tuyến tính / động học |
|---|---|---|---|---|---|---|
| <0.1 g | 2806 | 0.31 | 0.29 | 0.20 / 0.21 | 64.3 / 69.8 / 64.3 / 94.6 | 40.5 / 48.7 / 40.5 / 76.3 |
| 0.1-0.2 g | 181 | 1.05 | 0.45 | 0.28 / 0.47 | 26.7 / 44.7 / 26.7 / 83.9 | 12.5 / 8.8 / 12.5 / 23.9 |
| 0.2-0.3 g | 35 | 2.10 | 0.49 | 0.31 / 0.53 | 14.6 / 25.0 / 14.7 / 50.1 | 10.9 / 7.1 / 10.8 / 19.1 |
| 0.3-0.4 g | 9 | 2.80 | 0.49 | 0.26 / 0.62 | 9.1 / 22.1 / 9.5 / 45.8 | 12.1 / 9.4 / 12.0 / 25.7 |
| 0.1-0.4 g | 225 | 1.37 | 0.46 | 0.28 / 0.48 | 20.6 / 35.2 / 20.7 / 67.5 | 11.9 / 8.3 / 11.8 / 22.5 |

Dải 0.2-0.3 và 0.3-0.4 g dưới 60 s ở S0: chỉ báo cáo (dải 0.2-0.3 g có 66 s ở S2 và 131 s ở S3).

### 7.4. Ba câu hỏi

1. **Độ cứng khớp:** gộp 0.1-0.4 g, NRMSE a_y 15.9-20.6 %, yaw 11.9-19.1 %. Tuyến tính và Magic Formula chênh không quá 0.4 điểm ở mọi dải của cả bốn lần, và không quá 0.1 điểm ở dòng gộp: số đo không phân biệt được hai lốp.
2. **Thông số luận văn:** gộp 0.1-0.4 g, NRMSE a_y 28.6-35.2 % (kém bộ khớp ở cả bốn lần), NRMSE yaw 8.2-11.7 % (**tốt hơn** bộ khớp ở cả bốn lần). Ở dòng gộp, bộ khớp và bộ luận văn đều tốt hơn mô hình động học trên cả hai kênh.
3. **Phụ thuộc cách chia:** S0 và S1 gần như trùng (K_us 2.02 và 2.07). Khi Dr003 62A nằm trong tập khớp (S2, S3), K_us lên 2.23 và 2.51, δ0 từ −0.03 xuống −0.08 đến −0.09 độ, và NRMSE yaw của bộ khớp tăng (gộp 16.3 và 19.1 %; dưới 0.1 g 83-86 %, so với 41-46 %). Tệp kiểm tra của các lần cũng khác nhau nên chênh NRMSE giữa các lần gồm cả hai nguyên nhân. Đi đường thẳng, độ lệch điểm không góc lái của hai tệp tháng 5 (−0.03, −0.01 độ) khác ba tệp tháng 3 (+0.05 đến +0.06 độ).

### 7.5. Hai kênh đo không nhất quán (kiểm thêm, `GolfB_channels.txt`)

- Trong cua (0.1-0.4 g), a_y đo ≈ 0.77-0.83 lần v·r ở cả năm tệp, kể cả khi cho phép độ lệch không (tương quan 0.97-0.995). Cua ổn định thì mô hình một vết cho a_y = v·r, nên không bộ độ cứng nào bám đúng cả hai kênh. Nguyên nhân chưa xác định.
- Khớp S0 chỉ bằng a_y cho K_us 2.40 độ/g; chỉ bằng yaw cho 1.31 độ/g; khớp cả hai cho 2.02. Thông số luận văn (0.99) gần kênh yaw, xa kênh a_y; đó là lý do kết quả mục 7.4 câu 2 đảo chiều giữa hai kênh. Câu "xe đo không đủ lái khoảng 2 độ/g" của Chương 6 cũ phụ thuộc kênh đo.

### 7.6. Dòng Golf cho Bảng 6.1

| Đặc điểm | Golf VII (JKK), dải mới |
|---|---|
| Kiểu lái, mặt đường | lái tự nhiên; đường khô |
| Vận tốc; gia tốc ngang | 20 đến 100 km/h; \|v·r\| ≤ 0.40 g (lớn nhất 0.395 g); \|a_y\| đo lớn nhất 0.44 g (không lọc) |
| Thời lượng được chấm | khoảng 3 030 s trên hai tệp kiểm tra (khớp: 2 170 s trên ba tệp khác) |
| Trong vùng góc nhỏ | tệp kiểm tra: toàn bộ (góc bánh lớn nhất 8.1°, 99 % dưới 2.9°, góc trượt hông của mô hình khớp tới 3.5°) |
| Thông số xe | m, L giả định theo phiên bản gần nhất; độ cứng lốp nhận dạng trên ba tệp khác |

Tập khớp S0: vận tốc 20-100 km/h, |v·r| tới 0.35 g, |a_y| tới 0.42 g, góc bánh lớn nhất 10.8° (1.7 s trên 10°), phân vị 99 % 2.9°. Cả năm tệp: 5200 s, 99.97 % trong vùng góc nhỏ.

### 7.7. Độ nhạy (S0) và hình

- m ±10 %, l_f/L 0.40-0.50, I_z ±20 % (khớp lại mỗi lần): K_us 2.024-2.026 độ/g; gộp 0.1-0.4 g NRMSE a_y 20.5-20.7 %, yaw 11.8-12.0 % (`GolfB_S0_sens.csv`).
- Hình `GolfB_S0_time.png` (tệp Dr003 62A): đoạn có mẫu được chấm lớn nhất 0.395 g ở 37 km/h. Đỉnh của chính cua đó vượt 0.4 g (a_y đo khoảng 5.3 m/s²) nên phần đỉnh nằm ngoài mặt nạ (2.4 s trong cửa sổ 40 s không được chấm); chú thích hình cần nói điều này.
- 22-26 % số mẫu được chấm của ba tệp 62A (9-12 % ở hai tệp M6A) có yaw đúng bằng 0 mà quy tắc mất mẫu không bắt (|v·δ/L| nhỏ, chỉ rơi vào dải dưới 0.1 g); giữ như quy tắc cũ.
