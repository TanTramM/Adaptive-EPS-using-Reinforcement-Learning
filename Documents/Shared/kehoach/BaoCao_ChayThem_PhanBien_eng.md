# Báo cáo chạy thêm R1-R6 (theo `KeHoach_ChayThem_PhanBien_eng.md`)

Bắt đầu 10/12/2026. Báo cáo ghi dần: mỗi mục được thêm ngay khi có số, không chờ hết bước. Mọi số lấy từ `Result/Compare/Review/` (R6: `Result/Verification/RealData/GolfB/Review/`). Tiến độ thô: `Result/Compare/Review/Review_progress.txt`. Script: `Model/shared/Sim/script/run_review_checks.m` (R0-R5), `Model/validation/RealData/script/run_golf_review.m` (R6).

## Tiến độ

| Việc | Trạng thái |
|---|---|
| Script R0-R5 | viết xong, đang chạy nền (`run_review_checks('all')`) |
| R0 kiểm tái lập | XONG, PASS (12:03) |
| R1 | XONG (12:13) |
| R2 | XONG (12:15) |
| R6 | XONG (12:51) |
| R3 | XONG (12:41) |
| R5 | XONG (13:24) |
| R4 | XONG (14:39) |
| Toàn bộ run_review_checks | FINISHED 14:39, không dòng FAIL |
| R6 | chờ viết script |

## Kết quả

(Mỗi mục dưới đây được điền khi có số.)

### R0. Kiểm tái lập (10/12 12:03): PASS
- R0a Map và R0b MapPID, STEADY/SLIP/WEAVE seed 99999: chênh lệch tương đối lớn nhất so với `Cases_ssw` là 0 (ngưỡng 1e-6).
- R0c Map CALIB seed 99990: e_rel lớn nhất 26.0407 % (đúng giá trị cũ). Các lần chạy sau dùng đúng cấu hình đã tái lập.

### R1. MapPID khi bảng Map = 0 (10/12 12:13)
- R1a (MapPID, MapPID_table = 0, 5 seed) và R1b (PID với bộ hệ số của MapPID, seed 99999) cho kết quả trùng nhau tuyệt đối (chênh lệch 0). Vậy khi bảng Map bằng 0, MapPID chính là PID với các hệ số đó, đúng như dự kiến về cấu trúc.
- RMS e_T toàn ca WEAVE của R1a theo seed 99995-99999: 0.2271, 0.2260, 0.2329, 0.2154, 0.2281 N·m.
- Tỉ lệ f = (E_R1a − E_PID)/(E_MapPID − E_PID) trên WEAVE (toàn ca): 1.19, 1.20, 1.18, 1.22, 1.18. Theo quy tắc đọc đặt trước (≥ 0.8 ở mọi seed: do hệ số PID), phần MapPID KÉM PID ở WEAVE (+10.9 %) đến từ bộ hệ số PID nhỏ hơn của MapPID, không từ tương tác với bảng Map. f > 1: bỏ bảng Map (R1a) còn làm sai số WEAVE cao hơn MapPID đầy đủ 1.9 %, tức nhánh bản đồ không phải nguyên nhân của khoảng kém.
- (Sửa 10/12 15:10, bản trước ghi nhầm "phần cải thiện của MapPID so với PID".) Tổng hợp đủ ba ca, so theo cặp seed (E trung bình 5 seed, N·m):

| Ca | PID | MapPID | R1a (MapPID, M = 0) | R1a so với PID | R1a so với MapPID |
|---|---|---|---|---|---|
| STEADY | 0.2496 | 0.2498 | 0.2554 | +2.35 ± 0.37 % | +2.26 ± 0.14 % |
| SLIP | 0.2057 | 0.1962 | 0.2219 | +7.85 ± 0.39 % | +13.09 ± 0.50 % |
| WEAVE | 0.1998 | 0.2217 | 0.2259 | +13.03 ± 1.16 % | +1.90 ± 0.14 % |

- Đọc: ở SLIP, bỏ nhánh bản đồ làm sai số tăng 13 % (5/5 seed). Vậy lợi thế −4.6 % của MapPID so với PID ở SLIP do nhánh bản đồ đem lại, không do bộ hệ số (bộ hệ số của MapPID đứng một mình còn kém PID 7.9 %). Ở WEAVE thì ngược lại: khoảng kém do bộ hệ số. STEADY: chênh lệch nhỏ, f không xác định vì MapPID và PID gần bằng nhau. Số tính theo cặp seed từ `Result/Compare/Review/R1/R1a/MapPID_metrics_s*.csv` và `Result/Controllers/<PID|MapPID>/Cases_ssw/*_metrics_s*.csv` (cột RMS_eT_Nm, cửa sổ "whole case").

### R2. Log nhánh trên SLIP, seed 99999 (10/12 12:15)
Bảng đầy đủ: `Result/Compare/Review/R2/R2_table.csv`. Đỉnh |e_T| (N·m) tại hai bước mu:

| Bộ | T_f | bước 66.5 s | bước 87.0 s |
|---|---|---|---|
| MapPID | danh định | 1.90 | 3.39 |
| MapPID | 0 | 3.62 | 6.06 |
| PID | danh định | 1.90 | 3.78 |
| PID | 0 | 3.61 | 6.37 |

- Khi bỏ ma sát khô, đỉnh sai số tại cả hai bước tăng gần gấp đôi ở cả hai bộ, và MapPID với PID gần như không khác nhau ở bước 66.5 s. Đây là quan sát; chưa kết luận nguyên nhân (chưa tách nhánh Map, P, I trong báo cáo này).
- Tại bước 87.0 s, tỉ lệ mẫu lệnh nằm ở giới hạn trước đỉnh là 0.75 và 0.78 (danh định), 0.91 và 0.84 (T_f = 0): lệnh chạm giới hạn trong phần lớn thời gian lên đỉnh, nên phần sai số này liên quan tới bão hòa.
- Khoảng cách MapPID so với PID ở danh định chỉ nằm ở bước 87.0 s (3.39 so với 3.78). Việc PID và MapPID xấu đi ở SLIP khi T_f = 0 vì thế khớp với đỉnh sai số lớn hơn quanh hai bước này.

### R6 (đang chạy). Kết quả sơ bộ split S0, băng 0.1-0.4 g, tập kiểm
| Bộ tham số | NRMSE a_y | NRMSE yaw | độ dốc a_y | độ dốc yaw |
|---|---|---|---|---|
| R6a (chỉ yaw) | 32.3 % | 8.0 % | 1.144 | 0.984 |
| R6b (hai kênh, hệ số ka = 0.893) | 21.1 % | 8.9 % | 0.969 | 0.944 |
| Tham số luận văn | 35.2 % | 8.3 % | 1.180 | 0.987 |
| Tham số luận văn nhân ka | 27.6 % | 8.3 % | 1.053 | 0.987 |
| Kết quả `run_golf_b` | 20.6 % | 11.9 % | 1.025 | 0.911 |
Chỉ S0 xong; S1-S3 chưa có. Chưa rút kết luận.

### R3. Trễ lệnh T_a,cmd, CALIB seed 99990 (10/12 12:41)
| Bộ | trễ 0 ms: R / S | 4 ms | 10 ms: R / S | R(10)/R(0) | S(10)/S(0) |
|---|---|---|---|---|---|
| Map | 12.091 / 0.440 | 12.098 / 0.484 | 12.134 / 0.810 | 1.00 | 1.84 |
| PID | 3.227 / 0.775 | 3.681 / 0.829 | 4.649 / 1.000 | 1.44 | 1.29 |
| MapPID | 2.551 / 0.792 | 2.869 / 0.842 | 3.696 / 1.386 | 1.45 | 1.75 |

- Trong 0-10 ms, mọi tỉ số đều dưới 2: không bộ nào mất ổn định hay giảm chất lượng đột ngột. e_rel của PID và MapPID dao động trong 1.7-2.1 % (không có xu hướng), Map giữ 26.0 %.
- Thứ hạng R giữa ba bộ không đổi trong cả dải trễ (Map >> PID > MapPID). Khoảng cách PID và MapPID thu hẹp từ 0.68 xuống 0.95 N·m ở R. Mức hao từ 0 tới 10 ms của MapPID (R +45 %, S +75 %) lớn hơn PID về S.
- (Sửa 10/12 15:10.) Trên CALIB, S của MapPID đã cao hơn PID ở mọi mức trễ, và khoảng cách giãn ra theo trễ: +2.2 % ở 0 ms, +3.7 % ở 6 ms, +22.7 % ở 8 ms, +38.6 % ở 10 ms. Bản trước ghi "vượt ở 10 ms" là sai.

### R6, cập nhật (12:50): S1, S2 xong, S3 đang chạy
NRMSE a_y băng 0.1-0.4 g trên tập kiểm:
| Split | R6a (yaw) | R6b (ka) | R6b không nhân ka | Luận văn | Luận văn × ka | `run_golf_b` |
|---|---|---|---|---|---|---|
| S0 | 32.3 | 21.1 | 24.9 | 35.2 | 27.6 | 20.6 |
| S1 | 29.6 | 20.1 | 23.1 | 33.0 | 25.0 | 18.7 |
| S2 | 19.6 | 21.9 | 18.9 | 28.6 | 23.7 | 17.1 |
- ka nhận dạng được: 0.893, 0.873, 0.847 (cùng chiều, nhỏ hơn 1). Tham số luận văn có a_y mô hình cao hơn đo (độ dốc 1.10-1.18); nhân ka kéo NRMSE a_y xuống 23.7-27.6 %, yaw không đổi.
- NRMSE yaw của R6b là 8.9, 9.1, 12.1 %, tệ hơn R6a (8.0, 7.3, 8.2 %). Hệ số ka làm yaw kém đi một chút để a_y tốt hơn.
- Kus (độ/g): R6a 1.31-1.48, R6b 1.60-1.65, luận văn 0.99.
- S2 là ngoại lệ: R6a có a_y tốt hơn R6b. Chờ S3 trước khi tổng hợp.

### R6, kết thúc (10/12 12:51): split S3 và tổng hợp
Chi tiết: `Result/Verification/RealData/GolfB/Review/GolfReview_summary.txt` và `GolfReview_S*_metrics.csv`. NRMSE a_y (%), băng 0.1-0.4 g, tập kiểm:
| Split | R6a (yaw) | R6b (ka) | R6b không ka | Luận văn | Luận văn × ka | `run_golf_b` |
|---|---|---|---|---|---|---|
| S0 | 32.3 | 21.1 | 24.9 | 35.2 | 27.6 | 20.6 |
| S1 | 29.6 | 20.1 | 23.1 | 33.0 | 25.0 | 18.7 |
| S2 | 19.6 | 21.9 | 18.9 | 28.6 | 23.7 | 17.1 |
| S3 | 20.4 | 17.4 | 16.0 | 32.6 | 25.9 | 15.9 |
NRMSE yaw (%): R6a 8.0, 7.3, 8.2, 9.1; R6b 8.9, 9.1, 12.1, 16.3; luận văn 8.3, 8.2, 9.7, 11.7.
- ka = 0.893, 0.873, 0.847, 0.917 (khoảng 0.85-0.92 trên cả bốn split): a_y đo khoảng 8-15 % thấp hơn a_y mô hình. Đo kênh a_y và kênh yaw không thống nhất về thang, và đây là dấu hiệu rõ nhất của sự lệch đó.
- Tham số luận văn có NRMSE a_y 28.6-35.2 % với độ dốc a_y 1.10-1.19 (mô hình cao hơn đo). Nhân ka kéo xuống 23.7-27.6 %, chưa bằng các bộ được nhận dạng lại (16-22 %).
- Chỉ dùng kênh yaw (R6a) cho NRMSE yaw tốt nhất (7.3-9.1 %), nhưng a_y 19.6-32.3 %. Kết hợp hai kênh làm yaw kém đi (đặc biệt S3: 16.3 %) để cải thiện a_y.
- Kus (độ/g): R6a 1.31-1.58, R6b 1.60-2.13, luận văn 0.99: mọi cách nhận dạng lại đều cho độ thiếu lái lớn hơn tham số luận văn.
- Tóm lại: kênh a_y và yaw không cùng thang trong dữ liệu Golf, nên một bộ tham số khó khớp cả hai. Không có bộ nào thắng trên mọi split và mọi kênh.

### R5a. Trần T_a,max phẳng 40 N·m, seed 99999 (10/12 13:02; số thô, chờ bảng tổng hợp)
RMS e_T (N·m) STEADY / SLIP / WEAVE, so với tái lập R0 (trần theo bảng):
| Bộ | R5a | R0 |
|---|---|---|
| Map | 1.0580 / 0.6883 / 1.4506 | 1.0580 / 0.6895 / 1.4509 |
| MapPID | 0.1144 / 0.1095 / 0.2228 | 0.2498 / 0.1973 / 0.2244 |
| PID | 0.1130 / 0.1088 / 0.2010 | (chưa có bản R0 của PID; chờ tổng hợp) |
Map không đổi. MapPID giảm gần một nửa ở STEADY và SLIP, WEAVE gần như không đổi. Chưa diễn giải; chờ R5b và bảng tổng hợp.

### R5. Trần T_a,max thay đổi, 5 seed 99995-99999 (10/12 13:24)
Bảng: `Result/Compare/Review/R5/R5_summary.csv`. R5a = trần phẳng 40 N·m; R5b = bỏ độ lõm tại 20 và 25 km/h. E = RMS e_T trung bình 5 seed (N·m); Δ = (E_MapPID − E_PID)/E_PID.
| Biến thể | Ca | E Map | E PID | E MapPID | Map/MapPID | Δ MapPID so PID | độ lệch chuẩn Δ | seed MapPID thấp hơn |
|---|---|---|---|---|---|---|---|---|
| R5a | STEADY | 1.058 | 0.112 | 0.112 | 9.4 | +0.7 % | 2.0 | 2/5 |
| R5a | SLIP | 0.688 | 0.106 | 0.104 | 6.6 | −2.0 % | 1.9 | 4/5 |
| R5a | WEAVE | 1.451 | 0.197 | 0.220 | 6.6 | +11.5 % | 0.9 | 0/5 |
| R5b | STEADY | 1.058 | 0.152 | 0.153 | 6.9 | +0.3 % | 1.1 | 2/5 |
| R5b | SLIP | 0.689 | 0.206 | 0.196 | 3.5 | −4.6 % | 0.6 | 5/5 |
| R5b | WEAVE | 1.451 | 0.200 | 0.222 | 6.5 | +10.9 % | 1.1 | 0/5 |
- Độ ồn S của MapPID thấp hơn PID 8.6-8.8 % ở STEADY, 1.6 % ở SLIP, 15 % ở WEAVE (cả hai biến thể).
- Trong cả hai biến thể, MapPID không tốt hơn PID về RMS e_T ở STEADY (chênh lệch trong nhiễu seed) và kém hơn ở WEAVE (+11 %, 0/5 seed); chỉ ở SLIP của R5b là MapPID tốt hơn nhất quán (5/5, −4.6 %).
- (Bổ sung 10/12 15:10, bản trước bỏ sót.) Trần phẳng 40 N·m (R5a) làm E của SLIP giảm gần một nửa: PID 0.206 → 0.106, MapPID 0.196 → 0.104 (so với Bảng 4.5). Ở STEADY: 0.250 → 0.112 cho cả hai bộ, khớp số 0.110 N·m mà mục 4.4 ước lượng bằng cách bỏ đoạn bão hòa. Vậy khoảng một nửa sai số toàn ca của PID và MapPID ở SLIP, và hơn một nửa ở STEADY, nằm ở các đoạn lệnh chạm trần. Khi bỏ trần, lợi thế của MapPID ở SLIP còn −2.0 ± 1.9 % (4/5 seed), tức là hòa theo quy tắc cùng dấu ở cả năm seed. R5b (chỉ bỏ độ lõm ở 20 và 25 km/h) không đổi SLIP và WEAVE, chỉ giảm STEADY (0.250 → 0.152), vì sự kiện bão hòa của STEADY xảy ra ở 25 km/h.
- Map vẫn kém gấp 3.5-9.4 lần MapPID trong mọi trường hợp, nên kết luận về Map không phụ thuộc vào dạng trần.
- Tỉ lệ mẫu chạm trần (Sat): STEADY khoảng 0.9-1.0 %, SLIP 0.75-0.80 %, WEAVE 0.03 %, giống nhau giữa PID và MapPID.
- Chưa so với trần gốc (bảng thực) cho PID; để nguyên, theo quy tắc chỉ báo cáo.

### R4. Hệ số ma sát khô c, CALIB, 5 seed 99990-99994 (10/12 13:48, chưa xong)
Giá trị R (trung bình 5 seed; c = 100 lấy từ R3 trễ 0 ms, seed 99990) và e_rel lớn nhất (%):
| Bộ | c = 30 | c = 100 (seed 99990) | c = 300 | c = 1000 |
|---|---|---|---|---|
| Map R / e_rel | 7.83 / 6.0 | 12.09 / 26.0 | 16.28 / 55.5 | 20.76 / 75.0 |
| PID R / e_rel | 3.07 / 1.6 | 3.23 / 2.1 | 3.61 / 2.7 | (3 seed đầu) 4.09 / 2.7 |
| MapPID R / e_rel | 2.55 / 1.6 | 2.55 / 1.8 | 2.86 / 2.6 | chưa chạy |
- Sai số của Map tăng rất mạnh theo c: R 7.8, 12.1, 16.3, 20.8 và e_rel 6 %, 26 %, 56 %, 75 %. Hai bộ có khâu tích phân (PID, MapPID) chỉ tăng nhẹ (R +17 % và +12 % từ c = 30 tới 300; e_rel dưới 3 %).
- Tính từ c = 100 sang c = 30, e_rel của Map giảm từ 26 % xuống 6 %. Đó là đường nối trực tiếp giữa hình dạng ma sát khô và sai số tĩnh của Map; Map chỉ có e_rel gần 6 % khi tanh gần như thẳng.
- Chưa có cờ "hunting" và kết quả SSW; chờ phần còn lại của R4.

### R4, cập nhật CALIB đầy đủ (10/12 14:04)
Trung bình 5 seed, mọi ô `finite = 1` (không có lần chạy nào phát nổ). Bảng thô: `Result/Compare/Review/R4/R4_CALIB_c.csv`.
| Bộ | c = 30 R / e_rel | c = 300 R / e_rel | c = 1000 R / e_rel |
|---|---|---|---|
| Map | 7.83 / 6.0 % | 16.28 / 55.5 % | 20.76 / 75.1 % |
| PID | 3.07 / 1.6 % | 3.61 / 2.8 % | 4.13 / 2.7 % |
| MapPID | 2.55 / 1.6 % | 2.86 / 2.6 % | 3.35 / 3.1 % |
- Thứ hạng ba bộ giữ nguyên ở mọi c. Từ c = 30 tới c = 1000, R của Map tăng 2.7 lần, PID +34 %, MapPID +31 %. Độ ồn S gần như không đổi theo c (Map 0.44, PID 0.77-0.78, MapPID 0.79-0.80).
- Cờ "hunting" chưa kiểm; chờ kết quả SSW.
Số SSW c = 300 (5 seed): Map 1.158 / 0.744 / 1.482 (STEADY / SLIP / WEAVE) so với 1.058 / 0.690 / 1.451 ở c = 100; PID 3 seed đầu STEADY 0.251-0.256, SLIP 0.203-0.209, WEAVE 0.203-0.208. Chưa tổng hợp.

### R4, SSW đầy đủ (10/12 14:39). Bảng: `Result/Compare/Review/R4/R4_summary.csv`
E = RMS e_T trung bình 5 seed 99995-99999 (N·m). Với c = 100 (gốc, seed 99999): Map 1.058 / 0.690 / 1.451; MapPID 0.250 / 0.197 / 0.224.
| c | Ca | Map | PID | MapPID | Map/MapPID | Δ MapPID so PID | seed MapPID thấp hơn |
|---|---|---|---|---|---|---|---|
| 300 | STEADY | 1.158 | 0.251 | 0.253 | 4.6 | +0.7 % | 0/5 |
| 300 | SLIP | 0.744 | 0.204 | 0.199 | 3.7 | −2.7 % | 5/5 |
| 300 | WEAVE | 1.482 | 0.204 | 0.228 | 6.5 | +11.5 % | 0/5 |
| 1000 | STEADY | 1.273 | 0.253 | 0.256 | 5.0 | +1.1 % | 0/5 |
| 1000 | SLIP | 0.862 | 0.209 | 0.193 | 4.5 | −7.7 % | 5/5 |
| 1000 | WEAVE | 1.555 | 0.206 | 0.232 | 6.7 | +12.3 % | 0/5 |
- Trên ba ca chấm, Map chỉ xấu thêm 9-19 % (STEADY), 8-25 % (SLIP), 2-7 % (WEAVE) khi c tăng từ 100 lên 300-1000, nhỏ hơn nhiều so với CALIB (R gấp 1.3-1.7 lần). Thứ hạng và tỉ lệ Map/MapPID (3.7-6.7) giữ nguyên.
- Δ MapPID so PID giống R5: không khác ở STEADY, tốt hơn ở SLIP (5/5 seed), kém hơn ở WEAVE (+11-12 %). MapPID luôn có S thấp hơn PID 15 % ở WEAVE và 9 % ở STEADY.
- Chưa thực hiện: cờ "hunting" và kiểm solver trong kế hoạch R4 không được script ghi ra; mọi lần chạy đều hữu hạn (`finite = 1`), nên chưa có dấu hiệu bất thường, nhưng đây chưa phải kiểm tra solver. Cần ghi rõ điều này nếu luận văn dẫn R4.

## Tóm tắt theo quy tắc đọc đặt trước (10/12 14:40)
- R0: tái lập đạt. R1 (đã sửa 15:10): ở WEAVE, MapPID kém PID do bộ hệ số PID nhỏ hơn (f 1.18-1.22); ở SLIP, lợi thế của MapPID do nhánh bản đồ (bỏ bản đồ thì sai số tăng 13 %). R2: bỏ T_f làm đỉnh |e_T| ở hai bước mu gần gấp đôi, cả PID và MapPID; lệnh chạm giới hạn 75-91 % trước đỉnh ở bước 87 s.
- R3: trễ 0-10 ms không đổi thứ hạng; mọi tỉ số dưới 2. R4: Map nhạy với c trên CALIB, ít hơn trên ba ca chấm; thứ hạng giữ nguyên. R5: Map không đổi với dạng trần; MapPID so PID không ổn định theo ca.
- R6: ka 0.85-0.92 trên cả bốn split; không bộ tham số nào thắng mọi split và mọi kênh. Kênh a_y và yaw không cùng thang.
- Chưa làm: sửa văn bản luận văn, commit, dựng lại `luanvan_eng`.
