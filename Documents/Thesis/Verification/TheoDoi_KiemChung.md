# THEO DÕI KIỂM CHỨNG (Verification & Validation): HAI PHẦN

File theo dõi tiến độ và kết quả. Kế hoạch đầy đủ: `KeHoach_KiemChung.md` (cùng thư mục). Tạo 2026-11-17, viết lại 2026-11-17 theo hai phần. Mỗi khung chat làm một phần chỉ sửa dòng của phần mình trong bảng 1 và thêm dòng vào mục 3.

## 1. Bảng tiến độ (cập nhật lần cuối: 2026-11-17)

| Phần | Việc | Trạng thái | Ghi chú |
|---|---|---|---|
| Phần 1 | Kiểm chứng plant (Cụm 2+3) bằng số đo xe Golf (JKK) | CHẠY XONG (bước 1-8), đã bỏ ngưỡng, báo độ lệch dạng mô tả; còn việc ở mục 5 | xem mục 6; sai số a_y 0.02-0.03 g ở mọi dải |
| Phần 1c | Kiểm mô-men phản hồi T_r bằng lực thanh giằng lái (KIT) | CHẠY XONG 2026-11-18 (mục 12-13) | NRMSE M_w 16.2 % (nhựa, đầu vào đo, 2 số khớp); mô hình luận văn thắng mốc hằng số ở T0, hòa ở T1; chưa kiểm chặn t_p = 0 và phụ thuộc μ |
| Phần 2 | Chạy bộ điều khiển trên STM32F411 (PIL), kiểm độ nhạy khi chạy thực | CHẠY XONG 2026-11-25 (mục 7); chưa đưa vào luận văn | PIL so MIL vòng kín: E_RMS lệch tối đa 0.083 %, thứ hạng không đổi; tính tối đa 13.2 µs trên 1 ms; còn ảnh, video board |
| Phần 3 | Viết vào luận văn | XONG BẢN ĐẦU 2026-11-20: Chương 6 "Xác thực đối tượng bằng số đo trên xe thật", luanvan 100 trang | mục VDB đã bỏ; Phần 2 (STM32 PIL) chưa làm; còn sửa theo PhanBien_LuanVan.md |

Không làm đợt này (xem phụ lục của kế hoạch): bảng dải thông số, điểm gãy thứ hạng, kiểm cột lái với số đo của Lee, Monte Carlo, quét motor và trễ.

Mốc: 29/11 đóng băng kết quả; 04/12 gửi thầy bản gần cuối; 11/12 nộp quyển; 14/12 hạn nộp (không gia hạn); 27/11 hạn đơn điều chỉnh tên đề tài.

## 2. Quyết định đã chốt (kèm ngày)

- 2026-11-17: bỏ VDB và CarMaker khỏi kiểm chứng (handoff 17/11, lời người dùng). Kiểm plant bằng dữ liệu xe thật, kiểm bộ điều khiển bằng PIL.
- 2026-11-17: chỉ dùng JKK Dataset 03 (Golf, người lái 001-003); bộ Mendeley không tải được. Chấp nhận verify MỘT PHẦN, phát biểu kết luận theo dải a_y có đủ dữ liệu (người dùng chốt).
- 2026-11-17: dữ liệu dưới 0.1 g dùng để nhận dạng và kiểm cấu trúc; kết luận liên quan luận văn ở 0.1-0.3 g (luận văn không đánh giá bộ điều khiển dưới 0.1 g vì bảng mô-men mục tiêu [5] chỉ có từ 0.1 g).
- 2026-11-17: chỉ làm hai phần (Phần 1 dữ liệu, Phần 2 STM32); các phép thử khác của kế hoạch cũ để hướng phát triển (người dùng chốt).
- 2026-11-17: BỎ NGƯỠNG T1-T4 của Phần 1; báo độ lệch dạng mô tả (người dùng chốt, sau khi đã thấy kết quả lần chạy đầu; chi tiết mục 4.6).
- 2026-11-18: kết quả chính của KIT là A0 (thông số của tác giả, không nhận dạng); B0, B1 không dùng trong luận văn (người dùng chốt; mục 9.6).
- Không sửa `params.json` và model gốc; không chỉnh tham số bộ điều khiển chốt 27/10.

## 3. Nhật ký ngắn (mới nhất ở trên)

- 2026-11-25 (Phần 2): chạy xong PIL trên STM32F411 (chạy hở, vòng kín MIL, PIL, SIL, thử trễ), kết quả ở mục 7.

- 2026-11-24 (Phần 2): không cài được gói STM32 của MathWorks; chuyển sang PIL tự làm. Kiểm máy: ST-LINK/V2 nhận (PID 3748), không có cổng COM ảo; có license Embedded Coder; MEX dùng MSVC 2022. Viết kế hoạch (cùng ngày chuyển vào dự án con `PIL/` ở gốc repo theo yêu cầu người dùng: `PIL/docs/KeHoach_PIL.md`, kết quả ở `PIL/results/`): bốn chế độ (MIL, SIL-d, SIL-s, PIL), giao diện C và gói tin UART, bốn gói việc PIL_C, PIL_FW, PIL_SIM (song song) và PIL_RUN (sau); ngưỡng chờ chốt.

- 2026-11-20 (Phần 3): ghép phần kiểm chứng thành Chương 6, kết luận thành Chương 7, bỏ mục VDB, đồng bộ Ch1, Ch2, Ch3, Ch5, Phụ lục C, tóm tắt, ký hiệu, tài liệu [1]-[32]; dựng luanvan.txt, docx, pdf (100 trang). Chi tiết `Tracking/historychat_verify_p1.md` Lượt 13.
- 2026-11-19 (Phần 1c): viết tiểu mục 5.7.5 "Mô-men phản hồi mặt đường" vào bản thử muc_5_7_kiemchung_thu (PT (5.7)-(5.9), Bảng 5.9, Hình 5.11 cánh tay đòn theo độ trượt chuẩn hóa chỉ trên lần chạy kiểm tra, có đường số của luận văn; Hình 5.12 mô-men theo thời gian); Nhận xét thành 5.7.6, Bảng 5.10, Hình 5.13. Word và PDF 11 trang, Word 0 lỗi.
- 2026-11-18 (Phần 1c): người dùng chốt kiểm T_r bằng lực thanh giằng của KIT. Trước khi viết kế hoạch đã chạy MỘT script thăm dò (scratchpad, không chính thức) trên asphalt_a_4, cobble_1, standstill_asphalt_a_1: hiệu hai lực thanh giằng tương quan 0.89/0.98 với F_yf tính từ chuyển động; cánh tay đòn 0.10-0.17 m rồi giảm còn 0.06 m ở lực lớn. Kế hoạch ghi ở `KeHoach_KiemChung.md` mục 1.10 (kèm 1.10.8 ghi rõ thăm dò và những gì lấy từ đó).
- 2026-11-18 (Phần 1c): CHẠY XONG, kết quả mục 13. Lệch kế hoạch ghi ở mục 12.4 (plant hiện hành có e_c + t_p, hai số; thêm mốc L; không dùng beta_cog). Test `test_tr_thesis.m` PASS.
- 2026-11-17 (Phần 1): viết lại kế hoạch và file theo dõi theo hai phần; lưu hai chẩn đoán (`diag_thesis_plant.m`, `diag_lag.m`) và chạy lại, số khớp; ghi kết quả độ nhạy, nền nhiễu, độ trễ, so plant luận văn với Golf vào mục 6.
- 2026-11-17 (Phần 1): chạy xong theo giao thức. Code `Model/validation/RealData/script/` (sim_cum23, test_sim_cum23 PASS sai lệch 1e-15 so với Tires.mdl + Bike2DOF.mdl, load_jkk, golf_params, identify_cum23, run_identify, run_evaluate, run_sensitivity, diag_floor); kết quả `Result/Verification/RealData/`. Nhận dạng C_alpha_f 68 473, C_alpha_r 83 684 N/rad mỗi cầu, K_us 2.06 độ/g. Tập kiểm tra: T1 không đạt (NRMSE a_y 25.6 % ở 0.1-0.2 g so với 15 %); T2, T3, T4 đạt.
- 2026-11-17 (Phần 1): giải nén jkk_dataset_03 (36 file); kiểm: chỉ 5 file Dr001-003 có góc bánh và mô-men lái; a_y tính bằng g, SteeringAngle là góc bánh (rad); 100 Hz. Dữ liệu 0.1-0.3 g khoảng 430 s, 0.2-0.3 g khoảng 56 s (`Tracking/historychat_vdb_tire.md` Lượt 116).

## 4. PHẦN 1: GIAO THỨC ĐÃ ĐẶT TRƯỚC KHI CHẠY ĐÁNH GIÁ (đặt 2026-11-17, trước khi nhận dạng và trước khi nhìn tập kiểm tra)

Nguyên tắc: các mục dưới đây KHÔNG đổi sau khi thấy kết quả; nếu buộc phải đổi thì ghi số cũ, số mới, lý do, ngày ở mục 4.6.

**4.1 Dữ liệu và chia tập (theo file, không theo cửa sổ):**
- Nhận dạng: `Dr001_2022-03-08_62A_M7A`, `Dr002_2022-03-08_M6A`, `Dr003_2022-05-09_M6A` (khoảng 6200 s).
- Kiểm tra: `Dr002_2022-03-08_62A_M7A`, `Dr003_2022-05-09_62A_M7A` (khoảng 6050 s).
- Chỉ có 3 người lái nên không chia theo người; người 002 và 003 có mặt ở cả hai tập, khác tuyến và khác file. Ghi rõ là hạn chế.
- Thư mục dữ liệu: `References/Dataset_JKK/jkk_dataset_03/` (không commit).

**4.2 Tiền xử lý:**
- Chỉ lấy đoạn liên tục có v > 8 m/s, dài ít nhất 10 s; bỏ 2 s đầu mỗi đoạn khi chấm (khởi động trạng thái).
- Loại mẫu nghi mất mẫu: yaw rate bằng đúng 0 trong khi |v·δ/L| > 0.05 rad/s.
- Lấy trung bình khối 5 mẫu (100 Hz thành 20 Hz), rồi lọc thông thấp pha không (Butterworth bậc 4, 3 Hz) cho v, δ, a_y và yaw rate như nhau.
- Quy ước dấu: dương là rẽ trái, a_y dương và yaw dương ngược chiều kim đồng hồ; cùng dấu với mô hình luận văn (đã kiểm).
- a_y đo (đơn vị g) nhân 9.81.

**4.3 Mô hình và thông số:**
- Phương trình đúng Cụm 2 và Cụm 3 của luận văn (Magic Formula với C = 1.3, E = −1, μ = 1; xe đạp 2 bậc tự do).
- Giả định thông số Golf VII (CHƯA kiểm tại nguồn, lấy từ handoff; cần xác nhận hoặc tra bảng nhà sản xuất): khối lượng m = 1380 kg (khối lượng không tải khoảng 1257 kg, cộng người lái và thiết bị), chiều dài cơ sở L = 2.63 m, l_f = 0.45·L, l_r = L − l_f, Iz = m·l_f·l_r, tỉ số lái n_st = 15.6 (chỉ để quy đổi dung sai ISO).
- Nhận dạng ba thông số trên tập nhận dạng: C_alpha_f, C_alpha_r (N/rad mỗi cầu, giới hạn 30 000 đến 400 000, khởi tạo 120 000) và độ lệch không của góc bánh δ0 (giới hạn ±1 độ). Hàm mục tiêu: tổng bình phương phần dư của a_y và yaw rate, mỗi đại lượng chia cho độ lệch chuẩn của số đo trong tập nhận dạng. Bước tích phân 0.05 s (RK4). Khóa thông số sau khi nhận dạng.
- Độ nhạy sau đó: m ±10 %, l_f/L từ 0.40 đến 0.50, Iz ±20 %.

**4.4 Chỉ tiêu đánh giá (chỉ trên tập kiểm tra):**
- Chia dải theo biến |v·r| lọc (không phụ thuộc cảm biến a_y): dưới 1, 1-2, 2-3, trên 3 m/s² (khoảng dưới 0.1 g, 0.1-0.2 g, 0.2-0.3 g, trên 0.3 g). Mỗi dải báo số giây dữ liệu; dải dưới 60 s không dùng để kết luận, chỉ báo cáo.
- NRMSE theo dải của đại lượng x: căn bậc hai trung bình bình phương (x đo − x mô phỏng) chia cho căn bậc hai trung bình bình phương của x đo trong dải đó; báo cho a_y và yaw rate.
- Hai mô hình mốc: động học thuần a_y = v²·δ/L (δ đã trừ δ0) và mô hình xe đạp tuyến tính (cùng C_alpha nhận dạng).
- Kiểu ISO 19364: các điểm gần xác lập (độ lệch chuẩn của δ trong 1 s dưới 0.1 độ và của v dưới 0.3 m/s) trên đồ thị a_y theo δ; dung sai a_y là 0.1 m/s² cộng 6 % a_y, dung sai góc là 5 độ góc vô-lăng cộng 3 % (quy đổi sang góc bánh chia 15.6; phép quy đổi do luận văn suy ra, không có trong ISO). Điểm đạt khi khoảng cách chuẩn hóa tới đường xác lập của mô hình không quá 1. Cách tính gần giống ISO, không phải thủ tục ISO nguyên văn.
- Bootstrap theo đoạn (1000 lần) cho khoảng tin cậy 95 % của NRMSE.

**4.5 Ngưỡng chấp nhận (đã đặt trước khi chạy đánh giá; ĐÃ BỎ ngày 2026-11-17, xem 4.6; giữ để ghi lịch sử):**
- T1: NRMSE của a_y trong dải 0.1-0.2 g (tập kiểm tra) không quá 15 %.
- T2: NRMSE của a_y của mô hình không quá một nửa NRMSE của mô hình động học trong cùng dải.
- T3: hệ số không đủ lái K_us tính từ thông số nhận dạng nằm trong 1 đến 4 độ/g.
- T4: ít nhất 90 % điểm gần xác lập (kiểu ISO, mục 4.4) đạt, trong |a_y| không quá 0.3 g.
- Dải 0.2-0.3 g: chỉ báo cáo (dữ liệu quá ít). Không đạt ngưỡng nào thì ghi đúng và báo cáo.

**4.6 Lịch sử thay đổi giao thức:**
- **2026-11-17: BỎ NGƯỠNG.** Số cũ: T1 NRMSE a_y 0.1-0.2 g ≤ 15 %, T2 ≤ 0.5 lần mô hình động học, T3 K_us trong 1-4 độ/g, T4 ISO ≥ 90 % (mục 4.5). Số mới: không ngưỡng; báo độ lệch dạng mô tả (sai số tuyệt đối tính bằng đơn vị vật lý, độ lệch trung bình, NRMSE, so hai mô hình mốc, so nền nhiễu cảm biến, khoảng tin cậy, độ nhạy). Lý do: ngưỡng tự đặt, không có căn cứ ngoài (nguồn NHTSA chỉ cho dung sai ISO 19364 và ECDF, không cho ngưỡng NRMSE), và T1 đặt chặt so với độ phân giải cảm biến ESP. Thời điểm: SAU khi đã thấy kết quả lần chạy đầu (lúc đó T1 không đạt: 25.6 %). Trong luận văn phải nói rõ: ngưỡng ban đầu có đặt, T1 không đạt, rồi bỏ ngưỡng và chuyển sang báo độ lệch; không tuyên bố đạt.
- Quy trình, dữ liệu, thông số và mọi kết quả số KHÔNG đổi; chỉ cách trình bày kết luận đổi.

## 5. Việc còn lại của Phần 1

1. (Xong 2026-11-17) Bỏ ngưỡng, mục 4.6.
2. Thông số Golf VII Variant 1.4 TSI: các giá trị trong lần chạy (m = 1380 kg, L = 2.63 m, l_f = 0.45 L, n_st = 15.6) là GIẢ ĐỊNH lấy từ handoff, không phải số đo. Đối chiếu nguồn công khai (tìm 2026-11-17): chiều dài cơ sở 2620-2635 mm (auto-data.net 2629 và 2635 mm, ADAC 2620 mm, autoscout24 2635 mm), khối lượng không tải 1232-1415 kg tùy phiên bản (auto-data.net 1257 kg bản 150 hp 2017; ADAC 1316 kg bản SOUND và 1357 kg bản Highline DSG, theo chuẩn EU gồm người lái 75 kg; autodata1 1389 kg bản 147 hp 2017). Giả định 1380 kg và 2.63 m nằm trong các khoảng này. KHÔNG tìm được phân bố tải cầu (l_f/L = 0.45 chưa có nguồn; xe dẫn động cầu trước thường chịu tải cầu trước lớn hơn nên l_f/L có thể nhỏ hơn 0.45, nhận định này chưa kiểm). Độ nhạy (mục 6) đã phủ khối lượng ±10 %, l_f/L 0.40-0.50 và Iz ±20 % mà NRMSE không đổi, nên việc tra chỉ để ghi nguồn, không làm đổi kết quả. Không chạy lại; ghi nguồn khi viết luận văn (cần mở trang gốc, tên xe chính xác của chiếc JKK: không rõ năm sản xuất và phiên bản; xem `jkk_dataset_03` chỉ ghi "1.4 TSI, số tự động 7 cấp").
3. Email xin phép nhóm JKK dùng dữ liệu.
4. Mở file `Dr002_2022-11-24_62B.mat` (trường `segment`), tùy chọn.
5. Hình và bảng cho luận văn (Phần 3).

## 6. KẾT QUẢ PHẦN 1, lần chạy đầu (2026-11-17), đúng giao thức mục 4

**Nhận dạng (tập nhận dạng, khóa trước khi chạm tập kiểm tra):** C_alpha_f = 68 473 N/rad, C_alpha_r = 83 684 N/rad (mỗi CẦU), δ0 = −0.0175 độ (bằng không), K_us = 2.06 độ/g. Khối lượng và hình học là GIẢ ĐỊNH (mục 4.3), nên C_alpha chỉ có nghĩa kèm các giả định đó (xem độ nhạy dưới).

**Tập kiểm tra (2 file, 6050 s ở v > 8 m/s):** NRMSE theo dải |v·r| (đơn vị %, mẫu chấm sau 2 s khởi động):

| Dải | giây | a_y mô hình | a_y tuyến tính | a_y động học | yaw mô hình | yaw tuyến tính | yaw động học |
|---|---|---|---|---|---|---|---|
| dưới 0.1 g | 5682 | 61.9 | 61.9 | 150.2 | 48.5 | 48.5 | 121.7 |
| 0.1-0.2 g | 219 | 25.6 | 25.7 | 139.5 | 18.2 | 18.2 | 52.1 |
| 0.2-0.3 g | 27.5 | 11.1 | 11.3 | 58.1 | 14.2 | 14.0 | 25.7 |
| trên 0.3 g | 10.6 | 8.2 | 8.4 | 35.9 | 8.3 | 8.1 | 18.6 |

Dải 0.2-0.3 g (27.5 s) và trên 0.3 g (10.6 s) dưới 60 s: chỉ báo cáo. Bootstrap 95 % theo đoạn, dải 0.1-0.2 g: NRMSE a_y mô hình 18.6 đến 34.0 %, mô hình động học 93.7 đến 170.9 %, tỉ số 0.13 đến 0.30. Sai số tuyệt đối a_y ở 0.1-0.2 g: 0.24 m/s² (0.025 g), cỡ 2.5 bước lượng tử của cảm biến (0.01 g); a_y đo có RMS 0.94 m/s² trong dải này.

**Kiểm kiểu ISO 19364 (điểm gần xác lập):** 99.75 % điểm đạt trong |a_y| ≤ 0.3 g (5688 điểm); dải 0.1-0.2 g: 193 điểm, 100 %; dải 0.2-0.3 g: 17 điểm, 100 %. Nhận xét: 96 % số điểm gần thẳng (dưới 0.1 g) nên tỉ lệ chung bị chi phối bởi điểm dễ; dung sai ISO khá rộng nên phép kiểm này ít phân biệt.

**Đối chiếu ngưỡng cũ (mục 4.5), lần chạy đầu TRƯỚC khi bỏ ngưỡng; chỉ ghi lịch sử:**
- T1 NRMSE a_y ở 0.1-0.2 g ≤ 15 %: không đạt (25.6 %, khoảng tin cậy 18.6-34.0 %).
- T2 a_y mô hình ≤ 0.5 lần mô hình động học: đạt (25.6 so với 139.5 %); mô hình động học là mốc yếu ở tốc độ cao nên dễ đạt.
- T3 K_us trong 1-4 độ/g: đạt (2.06).
- T4 ISO ≥ 90 %: đạt (99.75 %), nhưng xem nhận xét trên.

**ĐÁNH GIÁ ĐỘ LỆCH (mô tả, không ngưỡng; `run_deviation.m`, `RealData_deviation_golf.csv`; tập kiểm tra, thông số khóa):**

| Dải | giây | a_y đo (RMS, m/s²) | sai số a_y (RMS, m/s²; g) | độ lệch trung bình a_y (m/s²) | yaw đo (RMS, độ/s) | sai số yaw (RMS, độ/s) | độ lệch trung bình yaw (độ/s) | hai kênh đo lệch nhau, a_y so với v·r (RMS, m/s²) |
|---|---|---|---|---|---|---|---|---|
| dưới 0.1 g | 5682 | 0.31 | 0.19; 0.020 | −0.11 | 0.65 | 0.31 | +0.16 | 0.27 |
| 0.1-0.2 g | 219 | 0.95 | 0.24; 0.025 | −0.07 | 3.48 | 0.63 | +0.08 | 0.43 |
| 0.2-0.3 g | 27.5 | 1.99 | 0.22; 0.023 | −0.14 | 8.56 | 1.21 | +0.68 | 0.50 |
| trên 0.3 g | 10.6 | 3.34 | 0.27; 0.028 | −0.15 | 16.8 | 1.39 | +0.60 | 0.45 |

(Độ lệch trung bình = mô hình trừ số đo.) Đọc:
- **Sai số tuyệt đối của a_y gần như không đổi theo dải: 0.19 đến 0.27 m/s² (0.020 đến 0.028 g)**, trong khi tín hiệu tăng 10 lần (từ 0.31 lên 3.3 m/s²). Vì vậy NRMSE giảm (61.9, 25.6, 11.1, 8.2 %) chỉ do mẫu số lớn lên; sai số là một sàn gần cố định, không phải sai số tỉ lệ theo tín hiệu. (Giả thuyết ở phần chẩn đoán đã được số liệu ủng hộ.)
- **Sai số của mô hình nhỏ hơn mức hai cảm biến đo lệch nhau ở MỌI dải** (0.19-0.27 so với 0.27-0.50 m/s²): mô hình gần a_y đo hơn kênh v·r. Nghĩa là độ lệch mô hình so với số đo nằm dưới độ bất định của chính dữ liệu.
- **Độ lệch trung bình** của a_y là −0.07 đến −0.15 m/s² (mô hình thấp hơn số đo), nhỏ so với sai số RMS (khoảng 30-65 % của RMS); phần còn lại là dao động ngẫu nhiên, không phải độ lệch hệ thống.
- **Yaw rate:** sai số RMS từ 0.31 độ/s (dưới 0.1 g) đến 1.4 độ/s (trên 0.3 g); độ lệch trung bình dưới 0.7 độ/s. Ở 0.1-0.2 g sai số 0.63 độ/s so với tín hiệu 3.5 độ/s (NRMSE 18 %).
- **Độ lớn thực tế:** sai số a_y khoảng 0.02-0.03 g là cỡ 2-3 bước lượng tử của cảm biến (0.01 g). Suy luận thô (chưa tính bằng chương trình): bảng mô-men mục tiêu của luận văn (`ref.json`) tăng khoảng 3-5 N·m cho mỗi g a_y ở 0.1-0.2 g, nên sai số a_y 0.025 g ứng với khoảng 0.08-0.12 N·m, tức khoảng 3-5 % mô-men mục tiêu ở 40-100 km/h và khoảng 12 % ở 20 km/h, 0.1 g.
- **Giới hạn:** dải 0.2-0.3 g (27.5 s) và trên 0.3 g (10.6 s) quá ít dữ liệu nên chỉ để tham khảo; mô hình phi tuyến không khác mô hình tuyến tính trong dải này.

**Độ nhạy theo giả định** (`run_sensitivity.m`, `RealData_sens_golf.csv`; mỗi biến thể nhận dạng lại C_alpha, đánh giá ở dải 0.1-0.2 g):

| Biến thể | C_alpha_f | C_alpha_r | K_us | NRMSE a_y | NRMSE yaw |
|---|---|---|---|---|---|
| gốc | 68 473 | 83 684 | 2.06 | 25.6 | 18.2 |
| m −10 % | 61 625 | 75 316 | 2.06 | 25.6 | 18.2 |
| m +10 % | 75 328 | 92 067 | 2.06 | 25.6 | 18.2 |
| l_f/L = 0.40 | 74 124 | 73 530 | 2.06 | 25.7 | 18.2 |
| l_f/L = 0.50 | 62 724 | 94 058 | 2.06 | 25.6 | 18.2 |
| Iz × 0.8 | 62 147 | 72 675 | 2.06 | 25.6 | 18.3 |
| Iz × 1.2 | 74 549 | 95 226 | 2.06 | 25.7 | 18.2 |

Đọc: khối lượng, vị trí trọng tâm, Iz giả định không làm đổi NRMSE; C_alpha nhận dạng thay đổi theo giả định nhưng K_us luôn 2.06. Dữ liệu chỉ xác định được hệ số không đủ lái và tỉ số C_alpha/m, không xác định riêng từng thông số: không công bố C_alpha của Golf như một số riêng.

**Chẩn đoán (không thuộc ngưỡng):**
- Nền nhiễu (`diag_floor.m`): hai kênh đo của cùng một đại lượng lệch nhau: NRMSE giữa a_y đo và v·r là 45.4 % ở 0.1-0.2 g (86.1 % dưới 0.1 g, 25.1 % ở 0.2-0.3 g, 13.5 % trên 0.3 g). Mô hình (25.6 %) gần a_y đo hơn kênh v·r. Mô hình trung bình thấp hơn số đo 0.07-0.15 m/s² ở mọi dải; độ dốc hồi quy của số đo theo mô hình 0.86-0.99.
- Độ trễ (`diag_lag.m`): dịch mô hình ±0.3 s không làm NRMSE giảm (cực tiểu 25.8 % ở +0.05 s, bằng giá trị ở 0); lệch pha không phải nguyên nhân.
- Sai số giảm khi tín hiệu tăng (25.6 %, 11.1 %, 8.2 % từ dải thấp lên cao): phù hợp với một sàn sai số tuyệt đối gần cố định hơn là sai số tỉ lệ (giả thuyết, chưa tính RMS tuyệt đối của hai dải cao).

**Plant luận văn (bộ số Rajamani) so với Golf** (`diag_thesis_plant.m`, `RealData_thesisplant_golf.csv`; chỉ Cụm 2+3):

| | Plant luận văn | Golf (nhận dạng) |
|---|---|---|
| K_us (độ/g) | 0.99 | 2.06 |
| C_alpha_f/m | 101.7 | 49.6 |
| a_y NRMSE ở 0.1-0.2 g | 54.4 % (0.52 m/s²) | 25.6 % (0.24 m/s²) |
| yaw NRMSE ở 0.1-0.2 g | 12.9 % | 18.2 % |

Với cùng góc bánh plant luận văn cho a_y lớn hơn Golf khoảng 5 % ở 36 km/h, 21 % ở 72 km/h, 39 % ở 108 km/h (tính từ K_us). Plant luận văn bám a_y kém hơn nhưng bám yaw tốt hơn, vì hai kênh đo của Golf không thống nhất (a_y đo chỉ bằng khoảng 0.72-0.80 lần v·r), nên không xác định chắc K_us thật của chiếc Golf. Đây là lệch giữa MỘT xe cụ thể và bộ số đại diện, không phải lỗi; không dùng để sửa plant (không lập luận từ lần chạy trước).

**Điều kết quả nói được (phát biểu đúng phạm vi):** với số đo Golf VII, mô hình xe đạp 2 bậc tự do với lốp Magic Formula (độ cứng nhận dạng, hình dạng C = 1.3, E = −1 của luận văn) tái tạo a_y và yaw rate ở mức NRMSE 26 % và 18 % trong dải 0.1-0.2 g (sai số tuyệt đối a_y 0.025 g), tốt hơn rõ rệt mô hình động học. Mô hình phi tuyến KHÔNG cho kết quả khác mô hình tuyến tính trong dải này (25.6 so với 25.7 %), nên dữ liệu chỉ kiểm cấu trúc xe đạp, chưa kiểm phần phi tuyến của Magic Formula. Dải 0.2-0.3 g chưa đủ dữ liệu. Không kiểm cột lái, mô-men phản hồi (e_c, t_0) và vùng bám thấp.

## 7. PHẦN 2: PIL trên STM32F411 (CHẠY XONG 2026-11-25; mô tả, không ngưỡng)

**Giao thức** (ghi trong `PIL/docs/KeHoach_PIL.md` mục 2.2, 5.4, 6): ba bộ Map, PID, MapPID tham số chốt 27/10; ba ca STEADY, SLIP, WEAVE của luận văn (bộ SSW, seed 99999, 100 s); MIL so PIL là phép so chính, SIL-d và SIL-s để chẩn đoán; chạy hở trên chip, vòng kín, thời gian tính, thử trễ thêm 1 ms; mốc chỉ tham khảo. Hai chỗ sửa cùng ngày, TRƯỚC lần chạy chính thức: (1) bản đầu ghi nhầm bộ ca mặc định (DREWS v3), sửa thành SSW; (2) giá trị T_a_lim truyền vào mã C là của bước trước (phương án A, để tránh vòng đại số trong Simulink, tương đương toán học với mô hình).

**Môi trường:** board STM32F411E-Discovery (STM32F411VET6, 100 MHz, thạch anh 8 MHz), mã C viết tay (không phải mã sinh tự động), số thực đơn trên FPU, GCC 13.3 -O2 (có gộp nhân cộng), UART 921 600 baud qua CP2102; vòng kín chạy chờ từng bước, không thời gian thực.

| Câu hỏi | Kết quả |
|---|---|
| (a) Mã C có đúng mô hình không | số thực kép trên máy tính so MIL, chạy hở: T_a lệch tối đa 4.8e-12 N·m |
| (b) Số thực đơn và chip | chạy hở trên chip so MIL: tối đa 1.4e-3 (Map), 1.5e-5 (PID), 1.2e-3 N·m (MapPID); vòng kín PIL so MIL: E_RMS lệch tối đa 0.083 %, S 0.054 %; thứ hạng không đổi |
| (c) Thời gian tính một bước | trung bình 8.1 / 4.6 / 12.3 µs (sửa từ 12.4 ngày 2026-11-25: trung bình của ba ca là 12.34), lớn nhất 8.9 / 5.0 / 13.2 µs (Map / PID / MapPID), tối đa 1.32 % của chu kỳ 1 ms; Flash 20 488 byte, RAM tĩnh 2 016 byte (cả ba bộ) |
| (d) Trễ tính toán | thêm 1 ms (cận trên, gấp khoảng 76 lần thời gian đo): E_RMS tăng 0.02 đến 3.5 %, S đổi -1.4 đến +5.2 %; thứ hạng không đổi |

Mốc MIL chạy lại trùng đúng số luận văn (lệch 0). Bảng E_RMS, S theo ca và các lưu ý (xung ngắn của T_a từng mẫu do bộ lượng tử cảm biến, hai bộ ngang nhau ở STEADY) ở `PIL/docs/KeHoach_PIL.md` mục 5.4; file nguồn `PIL/results/PIL_*_s99999.csv`; hình `PIL/results/PIL_*.png`. Phạm vi: PIL không kiểm plant, cảm biến và động cơ thật, CAN, người lái. Đã viết vào bản lẻ Chương 6 (`chuong6_xacthuc.txt`, mục 6.2, 2026-11-25; số và hình sinh bằng `tools/make_fig_thesis_ch6_pil.m`), chưa gộp vào luận văn. Còn lại: ảnh board cho Hình 6.4 (đang là khung trống), video; gộp vào luận văn khi được bảo.

## 8. Nhật ký chi tiết

- Phần 1: `Tracking/historychat_verify_p1.md`. Code `Model/validation/RealData/script/`. Kết quả `Result/Verification/RealData/`.
- Phần 2: `Tracking/historychat_verify_p2.md`. Dự án con `PIL/` ở gốc repo: kế hoạch `PIL/docs/KeHoach_PIL.md`, code `PIL/c`, `PIL/matlab`, `PIL/f411`, kết quả `PIL/results/`.

## 9. PHẦN 1b: KIT (xe thứ hai, Hyundai IONIQ 5) - GIAO THỨC ĐẶT TRƯỚC KHI CHẠY (2026-11-18, trước khi chạy bất kỳ mô phỏng nào trên KIT)

Mục đích (người dùng chốt): kiểm công thức plant tin cậy tới đâu so với thực tế, dải nào cũng được; KHÔNG đặt ngưỡng, báo độ lệch dạng mô tả. Dữ liệu: `References/Dataset_KIT/10.35097-44a91t97pmnha1k9/data/dataset/` (CC BY-SA 4.0, DOI 10.35097/44a91t97pmnha1k9; không commit). Đánh giá phụ về độ trễ lốp, để quyết định có làm biến thể plant có độ trễ hay không.

**9.1 Dữ liệu và nhóm:** các file `dynamic_*` có đủ delta_stm_rad, v_x_cor_mps, w_z_cor_radps, a_y_ra_mps2 (13 file, 867 s). NHÓM CHÍNH: `dynamic_driving_asphalt_a_1..9` (mu = 1.1 theo parameter.m) và `dynamic_driving_cobble_1` (mu = 0.7). KHÔNG dùng để kết luận: `dynamic_driving_asphalt_b_1` (mu không có), `dynamic_driving_asphalt_a_cobble_1`, `dynmic_asphalt_b_cobble_1` (đổi mặt đường, thời điểm đổi không có); chỉ báo cáo kèm cả hai giá trị mu (1.1 và 0.7) làm khoảng, không kết luận. File thiếu tín hiệu cần thiết thì bỏ và ghi lại.

**9.2 Tiền xử lý:** nội suy mọi tín hiệu về trục thời gian của a_y_ra; lấy trung bình khối 50 mẫu (1 kHz xuống 20 Hz); lọc thông thấp pha không Butterworth bậc 4, 3 Hz cho mọi tín hiệu; chỉ lấy đoạn liên tục có v_x ≥ 4 m/s, dài ít nhất 5 s; bỏ 1 s đầu mỗi đoạn khi chấm. Quy a_y từ trục sau về trọng tâm: a_y,cog = a_y,ra + l_r · (đạo hàm yaw rate), đạo hàm tính từ yaw rate đã lọc (cơ sở: gia tốc ngang tại điểm lùi về sau trọng tâm l_r bằng a_y,cog trừ l_r nhân gia tốc yaw). Dấu: dương là rẽ trái (ISO 8855), đã kiểm a_y, yaw và góc lái cùng dấu trong dữ liệu.

**9.3 Thông số (lấy nguyên từ `parameter.m` của tác giả, không chỉnh):** m = 2254 kg, l_f = 1.563 m, l_r = 1.437 m, L = 3.0 m, Iz = 2193 kg·m², C_alpha_f = C_alpha_r = 234 008 N/rad (hiểu là mỗi CẦU; trang không nói rõ nên chạy độ nhạy ×0.5 và ×2). Hình dạng lốp theo luận văn: C = 1.3, E = −1. Đầu vào mô hình: delta_stm_rad và v_x_cor đã lọc.

**9.4 Các biến thể chạy (tập NHÓM CHÍNH):**
- A0: mô hình của luận văn (không có độ trễ), thông số của tác giả, KHÔNG nhận dạng (dự đoán thật).
- A1: như A0 thêm độ trễ lốp (khâu bậc nhất cho lực ngang mỗi trục, hằng số thời gian = chiều dài trễ chia vận tốc) với chiều dài trễ 0.609 m (giá trị đã dùng ở khối trễ lốp của phần VDB trước đây; KHÔNG đo cho lốp này).
- B0: nhận dạng C_alpha_f, C_alpha_r, δ0 (giới hạn C_alpha 50 000-600 000, δ0 ±2 độ) trên tập nhận dạng, không có độ trễ.
- B1: như B0 thêm nhận dạng chiều dài trễ (giới hạn 0.05-2 m).
- Tập nhận dạng của B: `dynamic_driving_asphalt_a_1, 3, 5, 7, 9`. Tập kiểm tra của B: `dynamic_driving_asphalt_a_2, 4, 6, 8` và `dynamic_driving_cobble_1`. A0 và A1 báo cả trên toàn nhóm chính và trên tập kiểm tra của B để so sánh cùng tập.
- Hai mô hình mốc: động học thuần a_y = v²·δ/L và mô hình xe đạp tuyến tính (cùng C_alpha).
- Độ nhạy của A0: Iz = m·l_f·l_r (5063) thay cho Iz của tác giả; C_alpha ×0.5 và ×2.
- Bước tích phân: 20 Hz, 10 bước con RK4 mỗi mẫu (5 ms); hàm mục tiêu nhận dạng: tổng bình phương phần dư a_y và yaw, mỗi đại lượng chia cho RMS của số đo trên tập nhận dạng, bỏ 1 s đầu mỗi đoạn.

**9.5 Chỉ tiêu (mô tả, không ngưỡng):** chia dải theo |v·yaw| lọc: dưới 1, 1-3, 3-6, trên 6 m/s²; mỗi dải: số giây, RMS số đo, sai số RMS (m/s² và g) và độ lệch trung bình, NRMSE của a_y và yaw rate (độ/s). Tách theo mặt đường (nhựa mu 1.1, đá lát mu 0.7). Bootstrap theo đoạn cho khoảng tin cậy.

**9.6 Lịch sử thay đổi giao thức (mục 9):**
- **2026-11-18 (sau khi đã thấy kết quả):** kết quả CHÍNH của KIT báo là A0 (thông số của tác giả, không nhận dạng); B0 và B1 (nhận dạng lại độ cứng lốp) không đưa vào báo cáo chính và không đưa vào luận văn (người dùng chốt: "giữ A0 là được"). Lý do: B là phép chỉnh tham số trên chính dữ liệu, không phải dự đoán; A0 đúng tinh thần "dùng thông số của tác giả". Dữ liệu B0, B1 vẫn nằm trong `KIT_metrics_kit.csv` và `KIT_ident_kit.csv` để tra lại; không chạy lại gì. Giữ A1 (có độ trễ), mô hình tuyến tính và động học, các biến thể độ nhạy làm so sánh cho A0.

## 10. KẾT QUẢ PHẦN 1b (KIT, IONIQ 5), chạy 2026-11-18, đúng giao thức mục 9; mô tả, không ngưỡng

Code: `Model/validation/RealData/script/` (load_kit.m, run_kit.m; sim_cum23.m thêm tùy chọn độ trễ lốp `p.sigma`, test_sim_cum23 vẫn PASS). Kết quả: `Result/Verification/RealData/KIT_metrics_kit.csv` (bảng dài), `KIT_ident_kit.csv`, `KIT_ay_time_kit.png`, `KIT_scatter_kit.png`. Chạy khoảng 3 phút: đọc mỗi file chỉ bốn tín hiệu rồi lấy trung bình ngay về 20 Hz (đệm `KIT_segments.mat`), mỗi biến thể mô phỏng khoảng 1 giây, nhận dạng chỉ trên 5 file trainB.

**Dữ liệu dùng được sau tiền xử lý (v ≥ 4 m/s, đoạn ≥ 5 s):** 12 đoạn nhóm chính (617 s: nhựa đường 582 s mu = 1.1, đá lát 35 s mu = 0.7) và 3 đoạn file đổi mặt đường hoặc không rõ mu (57 s, chỉ báo cáo). Tập nhận dạng B (trainB) 433 s, tập kiểm tra B (testB) 184 s. Giây theo dải |v·yaw| trong nhóm chính: dưới 1 m/s² 33 s; 1-3: 108 s; 3-6: 299 s; trên 6: 177 s.

**Nhóm chính (617 s), thông số của tác giả, KHÔNG nhận dạng gì (A0), so các biến thể:**

| Biến thể | a_y sai số RMS (m/s²; g) | a_y NRMSE (khoảng tin cậy 95 %) | độ lệch trung bình a_y | yaw sai số RMS (độ/s) | yaw NRMSE |
|---|---|---|---|---|---|
| A0 không trễ, thông số tác giả | 0.94 (0.095 g) | 18.5 % (14.9-22.2) | −0.18 m/s² | 4.52 | 13.8 % |
| A1 có trễ (0.609 m) | 0.94 | 18.5 % | −0.18 | 4.54 | 13.8 % |
| mô hình tuyến tính | 0.94 | 18.5 % | −0.18 | 4.58 | 13.9 % |
| mô hình động học | 0.93 | 18.4 % | −0.17 | 4.25 | 13.0 % |

Theo dải (A0): dưới 1 m/s²: 0.66 m/s² (46 %); 1-3: 0.51 (20 %); 3-6: 0.73 (15.8 %); trên 6: 1.39 (19.7 %; 0.14 g); yaw: 1.2, 1.5, 3.4, 7.1 độ/s. Theo mặt đường: nhựa 0.95 m/s² (18.5 %), đá lát 0.60 m/s² (17.1 %, chỉ 35 s, một đoạn, không có khoảng tin cậy).

**Tập kiểm tra B (184 s), tham số nhận dạng chỉ trên trainB:**

| Biến thể | a_y sai số RMS (m/s²; g) | a_y NRMSE | yaw sai số RMS (độ/s) | yaw NRMSE |
|---|---|---|---|---|
| A0 | 0.69 (0.070 g) | 14.2 % | 3.31 | 9.0 % |
| A1 (có trễ 0.609 m) | 0.69 | 14.3 % | 3.33 | 9.1 % |
| B0 (nhận dạng C_alpha_f, C_alpha_r, δ0) | 0.62 (0.064 g) | 12.9 % | 2.22 | 6.0 % |
| B1 (B0 và chiều dài trễ nhận dạng) | 0.62 | 12.8 % | 2.19 | 6.0 % |
| tuyến tính | 0.78 | 16.1 % | 3.90 | 10.6 % |
| động học | 0.91 | 18.9 % | 3.83 | 10.5 % |

Nhận dạng: B0 cho C_alpha_f = 112 349, C_alpha_r = 197 238 N/rad (thông số tác giả 234 008 cho cả hai cầu), δ0 = −0.07 độ; B1 thêm chiều dài trễ = 0.989 m (C_alpha_f 117 981, C_alpha_r 214 778). Trên trainB sai số a_y giảm từ 1.02 (A0) còn 0.39 m/s² (B0), tức phần lớn là khớp lại; trên tập kiểm tra giảm 0.69 còn 0.62 m/s² (a_y) và 3.31 còn 2.22 độ/s (yaw).

**Độ nhạy của A0 (nhóm chính):** Iz = m·l_f·l_r (5063) thay Iz của tác giả (2193): 18.4 % (không đổi). C_alpha ×0.5: 20.8 %; C_alpha ×2: 17.8 % (đổi nhỏ). **File chưa rõ mu (57 s):** mu = 1.1 cho sai số a_y 0.82 m/s² (18.5 %); mu = 0.7 cho 3.6 m/s² (81 %), tức các file này phần lớn không phải mặt mu 0.7; mu sai thì mô hình giới hạn a_y ở mu·g và lệch rất lớn.

**ĐỌC KẾT QUẢ (đúng phạm vi):**
1. Với thông số của chính chiếc xe và KHÔNG chỉnh gì, phương trình Cụm 2+3 của luận văn dự đoán a_y với sai số hiệu dụng khoảng 0.9 m/s² (0.1 g) và yaw rate khoảng 4.5 độ/s trong dữ liệu có a_y đến 1.2 g (RMS của số đo khoảng 5 m/s²), tốc độ 4-16 m/s. Nghĩa là sai số khoảng 18 % (a_y) và 14 % (yaw) so với độ lớn tín hiệu. Khi cho phép chỉnh độ cứng lốp trên các file khác, sai số trên tập chưa thấy giảm còn khoảng 13 % (a_y) và 6 % (yaw).
2. **Dữ liệu này KHÔNG phân biệt được mô hình lốp phi tuyến với mô hình tuyến tính hay mô hình động học thuần** (18.5 so với 18.5 và 18.4 %): ở tốc độ thấp với góc bánh lớn (đến 35 độ), hình học lái quyết định đáp ứng, còn góc trượt lốp nhỏ. Vì vậy KIT không kiểm được phần phi tuyến của Magic Formula ngoài hiệu ứng giới hạn mu·g.
3. **Độ trễ lốp KHÔNG tạo khác biệt đo được:** có trễ (0.609 m) hay không trễ cho kết quả như nhau (sai khác dưới 0.1 điểm phần trăm), và khi nhận dạng chiều dài trễ (0.989 m) kết quả cũng không đổi so với không trễ (12.8 so với 12.9 %). Lý do hợp lý (suy luận, chưa kiểm riêng): các động tác slalom chậm (khoảng 0.3 Hz) và dữ liệu đã lọc 3 Hz, nên hằng số thời gian trễ khoảng 40-150 ms chỉ dịch pha rất nhỏ. Kết luận cho câu hỏi "có nên đổi plant có độ trễ": dữ liệu KHÔNG cho căn cứ làm việc đó; đây không phải bằng chứng độ trễ không tồn tại.
4. Độ lệch trung bình của a_y là −0.18 m/s² (mô hình thấp hơn số đo) và sai số lớn nhất ở dải a_y cao (trên 6 m/s²: 1.39 m/s², 0.14 g), gần vùng lốp bão hòa, nhưng dải đó chỉ 177 s.
5. Giới hạn: tốc độ ≤ 57 km/h, chỉ mặt khô (mu 0.7-1.1, mu của asphalt_b không có), `Iz` của tác giả đáng nghi nhưng không ảnh hưởng, C_alpha của tác giả có thể không khớp với dữ liệu động (nhận dạng cho cầu trước mềm hơn), a_y quy về trọng tâm bằng gia tốc yaw (chưa kiểm ảnh hưởng của bước này), file đổi mặt đường không dùng để kết luận.

## 11. THÔNG SỐ GOLF THEO BIẾN THỂ GẦN NHẤT (tra 2026-11-18)

Trang dataset 03 chỉ ghi "Volkswagen Golf VII Variant, 1.4 TSI, 7-shift automatic gearbox", không ghi công suất, năm, khối lượng đo. Biến thể công bố gần nhất khớp mô tả này: **Golf VII Variant 1.4 TSI 150 PS (110 kW), số tự động ly hợp kép 7 cấp (DSG), dẫn động cầu trước, trợ lực lái điện kiểu thanh răng**. Đây là thông số của BIẾN THỂ gần nhất, không phải đo trên chính chiếc xe của JKK; luận văn phải ghi như vậy.

| Đại lượng | auto-data.net (bản 2014-2017) | ADAC (Highline DSG, 03/2017-06/2017) | Giá trị đã dùng trong lần chạy (giả định) |
|---|---|---|---|
| Chiều dài cơ sở | 2635 mm | 2620 mm | 2.63 m |
| Khối lượng không tải | 1293 kg | 1357 kg (theo chuẩn EU, gồm người lái 75 kg) | 1380 kg |
| Khối lượng toàn phần cho phép | 1910 kg | 1890 kg | không dùng |
| Vết bánh trước, sau | 1549 mm, 1520 mm | không ghi | không dùng |
| Cỡ lốp | 205/55 R16 hoặc 225/45 R17 | 225/45 R17 | không dùng |
| Phân bố tải cầu | không ghi | không ghi | l_f = 0.45 L |
| Tỉ số lái | không ghi | không ghi | 15.6 (chỉ để quy đổi dung sai ISO) |

Nguồn: https://www.auto-data.net/en/volkswagen-golf-vii-variant-1.4-tsi-150hp-dsg-23288 và https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/vii-facelift/266279 (đọc trang gốc 2026-11-18).

Đối chiếu với giả định đã dùng: khối lượng 1293 kg (không người lái) cộng 75 kg người lái là khoảng 1368 kg, gần 1357 kg của ADAC (chuẩn EU đã gồm người lái); giả định 1380 kg lệch dưới 1 % so với 1368 kg (chưa tính thiết bị đo). Chiều dài cơ sở 2.63 m nằm giữa 2.620 và 2.635 m. **Hai giá trị này đã khớp, không cần chạy lại.** Phân bố tải cầu KHÔNG có trong hai nguồn nên l_f/L = 0.45 vẫn là giả định; phép độ nhạy đã phủ l_f/L từ 0.40 đến 0.50 và khối lượng ±10 % mà NRMSE không đổi (25.6-25.7 %). Tỉ số lái 15.6 chỉ dùng cho phép quy đổi dung sai ISO (đã bỏ ngưỡng nên không còn ảnh hưởng kết quả). Không sửa giao thức và không chạy lại.

## 12. PHẦN 1c: KIỂM T_r BẰNG LỰC THANH GIẰNG (KIT) - các kiểm tra bước 1 và chỗ lệch kế hoạch (2026-11-18, TRƯỚC khi chạy chính thức)

Kế hoạch: `KeHoach_KiemChung.md` mục 1.10. Code: `Model/validation/RealData/script/` (`load_kit_tr.m`, `tr_thesis.m`, `test_tr_thesis.m` PASS, `run_kit_tr.m`, `paired_kit_tr.m`).

**12.1 Dữ liệu ở v ≥ 20 km/h (sau khi bỏ 1 s đầu):** nhóm khớp a_1,3,5,7,9 = 418 s (a_1 168 s, a_3 76 s, a_5 71 s, a_7 83 s, a_9 21 s); nhóm kiểm tra = 129 s (a_2 8.7 s, a_4 29.6 s, a_6 37.9 s, a_8 43.6 s, cobble_1 9.2 s). Đá lát chỉ 9.2 s, một đoạn: ý (c) của kế hoạch KHÔNG thể kết luận từ dữ liệu này (đã dự báo ở 1.10.9; không hạ ngưỡng tốc độ).

**12.2 Dấu và thang:** M_w = 0.175·(F_trl − F_trr); hiệu hai lực tương quan +0.978 với F_yf tính từ chuyển động (tổng hai lực 0.011); độ lệch không khoảng −25 N trong hiệu lực (≈ 4 N·m, bỏ qua, không thêm hệ số tự do). Thang 0.175 chưa kiểm độc lập: sai thang chỉ đổi độ lớn cánh tay đòn, không đổi hình dạng theo độ trượt.

**12.3 Góc trượt thân xe:** `beta_cog_mps` KHÔNG có ở a_1 và a_2 và quan hệ với v_y_cor không rõ (hệ số tương quan 0.75; hồi quy một đòn bẩy cho phần dư 0.59 so với RMS 0.97), nên KHÔNG dùng. Tính β = atan((v_y_cor + d·γ)/v_x), d = 0.958 + 1.437 = 2.395 m (cảm biến Correvit lùi sau cầu sau 0.958 m, từ `parameter.m`; KHÔNG khớp d). Kiểm tính hợp lý trước khi chạy: với d này độ dốc F_yr/α_r trong vùng lực nhỏ (|F_yf| < 4 kN) là 162 650 N/rad, gần độ cứng của tác giả (234 008) nhất trong các giá trị d thử (0, 0.213, 0.479, 1.437, 2.395: 21 509, 23 363, 26 185, 46 260, 162 650). Đây chỉ kiểm tính hợp lý của hình học, không phải khớp hay chọn d theo kết quả. α_f tính từ số đo (T0) còn sai số của vị trí cảm biến; T1 không dùng β đo.

**12.4 Lệch so với kế hoạch (phát hiện khi đọc `Tires.mdl` và chương 2 luận văn, TRƯỚC khi chạy chính thức):**
- Plant hiện hành KHÔNG dùng một cánh tay đòn e_p0 co lại toàn phần như Cum2_Pacejka.txt (cũ). Luận văn (ch2 PT (2.10), (2.11)) là e_eff = e_c + t_p, e_c = 0.023 m không đổi (caster), t_p = max(0, t_0 − t_0·C_αf·|tan α_f|/(3μF_zf)), t_0 = 0.025 m. `tr_thesis.m` viết theo đó; `test_tr_thesis.m` so với khối T_r của `Tires.mdl` (2 bộ thông số, μ 1 và 0.4): sai lệch tương đối 1e-15, PASS, có phủ nhánh t_p = 0. Khối dùng sgn·tan còn công thức luận văn dùng |tan|: hai cái khác nhau chỉ khi |α| > 90° (xe quay vòng), nên test chỉ so trong |α_f| < 0.6 rad.
- Vì vậy mô hình luận văn (TH) có HAI số tự do (e_c, t_0), không phải một. Mốc K (cánh tay đòn hằng) có MỘT số; thêm mốc L: e = a − b·|tan α_f| (hai số, không chặn, không phụ thuộc μ) để so công bằng về số tham số và tách riêng phần phụ thuộc μ và chặn. Chẩn đoán D của kế hoạch bỏ (đã nằm trong TH).
- Khớp bằng bình phương tối thiểu không âm (`lsqnonneg`, chiều dài không âm), trên nhóm khớp, đầu vào T0, KHÔNG có hệ số chặn. Cách đọc (1.10.6) giữ nguyên, không đổi sau khi thấy kết quả.

## 13. KẾT QUẢ PHẦN 1c (chạy 2026-11-18, `run_kit_tr.m`, `paired_kit_tr.m`); mô tả, không ngưỡng

**KHÔNG ĐƯA VÀO LUẬN VĂN (người dùng chốt 2026-11-25): e_c, t_0 là số chọn cho xe đại diện nên so với xe khác chỉ khớp lại được hai số đó, không xác thực được số đã chọn; mục 6.5 cũ, Bảng 6.4, Hình 6.3, 6.4 bỏ khỏi Chương 6 mới (bản lẻ `Documents/Thesis/Verification/chuong6_xacthuc.txt/.docx/.pdf` (10 trang), CHƯA gộp vào luận văn; luanvan.* và draft/v2 giữ bản trước 25/11 (còn T_r); bản sửa chờ gộp ở `draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/` (có README cách gộp)). Code và kết quả giữ nguyên để tra.**


Kết quả ở `Result/Verification/RealData/`: `KIT_Tr_metrics_kit.csv`, `KIT_Tr_bands_kit.csv`, `KIT_Tr_fit_kit.csv`, `KIT_Tr_data_kit.mat`, `Hinh_KiemChung_Tr_canhtay.png`, `Hinh_KiemChung_Tr_thoigian.png`.

**13.1 Số khớp (nhóm khớp 418 s):** e_c = 0.060 m, t_0 = 0.086 m (tổng e_c + t_0 = 0.146 m); mốc K: e = 0.104 m; mốc L: a = 0.146 m, b = 0.577 m. Con số của luận văn (e_c 0.023, t_0 0.025, tổng 0.048 m) KHÔNG áp dụng cho IONIQ 5: cánh tay đòn đo lớn hơn gần ba lần; nguyên nhân không xác định được từ dữ liệu này (xe khác nhau về kích thước, khối lượng và kết cấu lái; luận văn chọn 0.048 m không có số đo). Báo cả hai.

**13.2 Sai số M_w trên nhóm kiểm tra (129 s; NRMSE = sai số RMS / RMS của M_w đo; khoảng tin cậy 95 % theo bootstrap đoạn):**

| Đầu vào | Mô hình | Số tự do | NRMSE nhựa (120 s) | NRMSE đá lát (9 s) |
|---|---|---|---|---|
| T0 (số đo) | TH, số luận văn (không khớp) | 0 | 68.1 % | 64.0 % |
| T0 | TH, khớp (e_c, t_0) | 2 | 16.2 % [10.3-28.6] | 20.6 % |
| T0 | K, cánh tay đòn hằng | 1 | 27.0 % [18.9-40.9] | 12.0 % |
| T0 | L, tuyến tính theo \|tan α\| | 2 | 16.1 % [10.3-28.4] | 23.8 % |
| T1 (mô phỏng A0) | TH, khớp | 2 | 29.0 % [21.6-36.9] | 15.0 % |
| T1 | K | 1 | 29.8 % [19.7-44.3] | 21.1 % |
| T1 | L | 2 | 28.6 % [21.6-36.1] | 17.2 % |
| T1 | TH, số luận văn | 0 | 62.3 % | 65.7 % |

Sai số tuyệt đối T0 nhựa của TH khớp: 108 N·m trên RMS đo 666 N·m. Tương quan với M_w đo: 0.985 (TH, T0), 0.959 (K, T0), 0.975 (TH, T1).

**13.3 Cánh tay đòn đo theo độ trượt chuẩn hóa s = |tan α_f|/tan α_sl (nhựa, nhóm kiểm tra, |F_yf| ≥ 300 N; trung vị M_w/F_yf):** s 0-0.25: 0.144 m (46.8 s) | 0.25-0.5: 0.124 m (38.9 s) | 0.5-1: 0.098 m (31.2 s) | trên 1: 0.038 m (2.8 s, ít). Mô hình TH: 0.133, 0.118, 0.095, 0.060 m. Đá lát: 0.107 m (4.8 s), 0.110 m (3.7 s); dải trên 0.5 gần như không có dữ liệu.

**13.4 Hiệu ghép cặp theo đoạn (nhựa kiểm tra, 5 đoạn, 2000 mẫu bootstrap):** T0: NRMSE(K) − NRMSE(TH) = +10.9 điểm phần trăm [3.8; 19.7]; NRMSE(L) − NRMSE(TH) = −0.1 [−0.3; 0.0]. T1: NRMSE(K) − NRMSE(TH) = +0.8 [−7.8; 11.2]; NRMSE(L) − NRMSE(TH) = −0.3 [−1.1; 0.0].

**13.5 Đọc theo cách đã đặt trước (1.10.6, không đổi):**
- Ý (b) được ủng hộ ở mức đầu vào đo (T0): cánh tay đòn đo GIẢM đơn điệu theo độ trượt chuẩn hóa (0.144 → 0.124 → 0.098 → 0.038 m) và sai số của TH nhỏ hơn mốc hằng số, hiệu có khoảng tin cậy không chứa 0. Hạn chế: chỉ 5 đoạn kiểm tra, và chỉ trên nhựa.
- Ở mức cả chuỗi (T1) TH không hơn mốc K (hiệu +0.8 [−7.8; 11.2]): sai số của chuỗi mô phỏng (góc trượt, lực bên) lấn át phần cánh tay đòn. Báo như vậy.
- Mô hình luận văn và mốc L (không có chặn, không phụ thuộc μ) cho kết quả gần như y hệt (hiệu −0.1): dữ liệu CHỈ kiểm được cánh tay đòn giảm gần tuyến tính theo góc trượt, KHÔNG kiểm được phần chặn t_p = 0 (dải s > 1 chỉ 2.8 s) và KHÔNG kiểm được phụ thuộc μ (ý (c)): đá lát 9.2 s, một đoạn, NRMSE của K nhỏ hơn TH ở đó (12.0 so với 20.6 %) nhưng không kết luận được.
- Độ lớn của e_c và t_0 theo luận văn không áp dụng cho IONIQ 5 (mục 13.1); luận văn đã ghi độ lớn T_r chỉ đúng bậc độ lớn; phép kiểm này cho thấy ba lần chênh khi đổi xe.
- Chưa kiểm: cột lái và mô-men vô-lăng T_s (KIT không đo), thang 0.175 (không kiểm độc lập), mô-men do hình học trụ lái ở góc lái lớn (đã lọc v ≥ 20 km/h).
- Không sửa plant, không chạy lại bộ điều khiển (tham số chốt 27/10).

## 14. IONIQ 5 LỌC THEO VÙNG GÓC NHỎ (chạy 2026-11-25, `run_kit_valid.m`; kết quả `KIT_metrics_valid10.csv`); mô tả, không ngưỡng

Tiêu chí chốt trước khi chạy: chấm theo TỪNG MẪU có |delta| ≤ 10° và |beta| ≤ 10°, cả hai lấy từ số đo (beta = atan((v_y,s + 2.395 r)/v)); mô hình vẫn chạy cả đoạn. Tập "all" tái hiện đúng kết quả cũ (A0: a_y 18.46 %, 617 s). Max |delta| 33.7°, max |beta| 17.3°. Tập "delta_only" trùng hệt "valid": điều kiện beta không loại thêm mẫu nào.

| Tập | Thời lượng | Luận văn (A0) a_y: e_RMS m/s², NRMSE | Tuyến tính | Động học | A0 yaw NRMSE |
|---|---|---|---|---|---|
| Toàn bộ | 617 s | 0.94, 18.5 % | 0.94, 18.6 % | 0.93, 18.4 % | 13.8 % |
| Trong vùng ≤ 10° | 198 s (32 %) | 1.10, 26.8 % | 1.08, 26.4 % | 1.16, 28.3 % | 21.8 % |
| Ngoài vùng | 419 s (68 %) | 0.85, 15.5 % | 0.87, 15.9 % | 0.80, 14.6 % | 12.3 % |

Trong vùng, theo dải |v·r|: <1: 32.7 s, 46.2 %; 1-3: 49.6 s, 27.4 %; 3-6: 92.9 s (7 đoạn), 23.6 %; >6: 22.8 s (3 đoạn), 30.4 % (e_RMS 2.00 m/s²). Yêu cầu: SAI NHIỀU HƠN trong vùng hợp lệ. Giả thuyết CHƯA KIỂM: lọc theo từng mẫu chọn đúng những lúc góc lái đi qua giữa trong động tác nhanh (slalom), nơi tín hiệu đổi nhanh nhất nên lệch pha cho sai số tuyệt đối lớn nhất; tiêu chí theo cả đoạn/cửa sổ sẽ là tiêu chí đặt SAU khi thấy kết quả. Chưa đưa vào luận văn hay bản lẻ.

**14.1 Chẩn đoán vì sao trong vùng ≤ 10° sai nhiều hơn (2026-11-25, `diag_kit_valid.m`, `diag_kit_understeer.m`; `KIT_diag_valid10.csv`, `KIT_diag_understeer.csv`; chỉ chẩn đoán, không phải kết quả luận văn).**
- Loại: tốc độ đánh lái (trong vùng, đánh lái chậm < 10 độ/s chiếm 153/198 s và vẫn sai 1.14 m/s², 25.9 %); trễ thời gian (dịch tốt nhất 0.00 s trong vùng, −0.05 s ngoài vùng).
- Nguyên nhân: sai số TỈ LỆ, tăng theo vận tốc. Hệ số số đo/mô hình A0: 0.99 (4-8 m/s), 0.92 (8-10), 0.83 (10-12), 0.77 (trên 12); mô hình động học giống hệt (1.00, 0.93, 0.85, 0.79). Bỏ hệ số này thì sai số trong vùng còn 0.65 m/s² (từ 1.10). Mẫu góc nhỏ là mẫu nhanh hơn (trung vị 10.3 so với 7.9 m/s): cùng vòng cua, xe nhanh cần ít góc lái hơn.
- Thông số tác giả C_f = C_r = 234 008 với l_f > l_r cho K_us = −0.23 độ/g (hơi quá lái), trong khi xe thật không đủ lái: B0 (C_f 112 349, C_r 197 238, khớp trên trainB) cho K_us = 2.05 độ/g và hệ số 1.06, 1.03, 0.99, 1.00 ở bốn dải vận tốc. Chấm trên testB (tệp không dùng để khớp): trong vùng A0 0.96 m/s² (23.6 %) → B0 0.77 (18.8 %), động học 1.34 (32.9 %); ngoài vùng A0 0.54 (10.7 %), B0 0.56 (11.0 %), động học 0.68 (13.3 %).
- Kết luận: sai số lớn hơn trong vùng góc nhỏ KHÔNG do giả thiết góc nhỏ mà do thông số độ cứng lốp của tác giả thiếu tính không đủ lái; sai số này tỉ lệ v² nên lộ ra ở mẫu nhanh, đúng là mẫu góc nhỏ. Trong vùng góc nhỏ ở testB, mô hình có lốp hơn hẳn mô hình động học (23.6 và 18.8 so với 32.9 %), tức vùng này có kiểm được độ cứng lốp. Phần còn lại (18.8 so với 11.0 %) một phần do mẫu số nhỏ hơn.

**14.2 Đưa vào bản lẻ (2026-11-25):** mục 14 và 14.1 đã viết vào `chuong6_xacthuc.*` (6.1.1 tiêu chí vùng góc nhỏ; 6.1.3 Bảng 6.2 thêm hàng trong vùng, Bảng 6.3 tỉ số theo vận tốc, B0 trên testB; 6.1.5 Bảng 6.5 cột IONIQ trong vùng). Golf: hai tệp kiểm tra có góc bánh lớn nhất 9.04°, 100 % dưới 10° (không có số đo beta). Luận văn tổng chưa gộp.

## 15. VIẾT LẠI 6.1 (2026-11-25, Lượt 23; `make_verification_ch6.m`, `diag_kit_lowspeed.m`; kết quả `KIT_ch6_regions.csv`, `KIT_ch6_ratio.csv`, `Hinh_KiemChung_TiSo.png`, `Hinh_KiemChung_KIT_NhanDang.png`)
- Giải thích bằng Rajamani PT (3.23) tr. 56: a_y = v²δ/(L + K_us v²) (PT (6.4) của bản lẻ). Tỉ số a_y đo / A0 theo vận tốc (2 m/s): 1.044, 0.976, 0.922, 0.833, 0.795, 0.735; dự báo (L + K_A v²)/(L + K_B v²) với K_A = −0.23, K_B = 2.05 độ/g cách các điểm từ 8 m/s chừng 0.03 trở xuống; động học với tan(δ): 0.978, 0.952, 0.905, 0.839, 0.811, 0.758 (góc lái trung vị 18.8° ở 4-6 m/s; xấp xỉ góc nhỏ làm đoán thấp khoảng 7 % ở đó); B0 trên tệp kiểm tra: 1.100, 1.072, 1.041, 1.032, 1.005.
- Tệp kiểm tra (6 đoạn), hiệu A0 − B0: trong vùng a_y 4.8 điểm [−9.7; 12.5], yaw 13.5 [6.0; 14.6]; ngoài vùng a_y −0.3 [−1.4; 1.5], yaw 1.5 [−0.8; 3.6]. Mười tệp, A0: toàn bộ 18.5 % [14.4; 22.5].
- MF so với tuyến tính: mười tệp chênh ≤ 0.4 điểm; đỉnh trên 6 m/s² MF tốt hơn 3.8 điểm trên tệp kiểm tra, kém 0.5 điểm trên tệp nhận dạng: không nhất quán.
- Golf: góc bánh ≤ 9.06°, beta mô hình ≤ 2.33° (trọn vùng góc nhỏ); vận tốc trung vị theo dải 28.1, 22.4, 16.0, 16.4 m/s.
- Mục 5.6 đổi m (cùng I_z) hoặc C_alpha ±20 %: K_us của đối tượng 0.79-1.24 độ/g; hai xe đo khoảng 2 độ/g.

