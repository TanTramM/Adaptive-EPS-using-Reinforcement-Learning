# KẾ HOẠCH KIỂM CHỨNG LUẬN VĂN: HAI PHẦN

Tạo 2026-11-17, viết lại 2026-11-17 theo quyết định của người dùng: chỉ làm HAI phần (bản cũ chín phần P1-P9 sao lưu ở `C:/Users/Admin/Desktop/Adaptive-EPS_backup_2026-11-17_KeHoach_KiemChung_truoc_2_phan/`).
- **PHẦN 1: dùng số đo xe thật (JKK, xe Golf) để kiểm chứng plant (Cụm 2+3).** Chạy xong lần đầu 2026-11-17.
- **PHẦN 2: chạy bộ điều khiển trên vi điều khiển STM32F411 (PIL) để kiểm độ nhạy khi chạy thực.** Chưa bắt đầu.
- **PHẦN 3: viết kết quả vào luận văn.** Sau khi đóng băng 29/11.

Theo dõi tiến độ và kết quả: `TheoDoi_KiemChung.md` (cùng thư mục). Nguồn gốc: handoff 17/11 (`Downloads/HANDOFF_KiemChung_2026-11-17.md`) và các lượt làm việc cùng ngày (nhật ký `Tracking/historychat_vdb_tire.md` Lượt 112-117, `Tracking/historychat_verify_p1.md`).

---

## 0. CÁCH DÙNG FILE NÀY (khung chat mới đọc trước)

Khi người dùng nói "làm Phần N":
1. Đọc mục 0-3 của file này, rồi đọc Phần N. Đọc `TheoDoi_KiemChung.md` (bảng tiến độ, giao thức đã đặt trước, kết quả). Đọc `Tracking/CLAUDE.md` (quy tắc chung của repo).
2. Nhật ký riêng của phần: `Tracking/historychat_verify_p1.md` (Phần 1), `Tracking/historychat_verify_p2.md` (Phần 2, tạo khi bắt đầu), theo mẫu ba phần của `Tracking/CLAUDE.md` (TRẠNG THÁI HIỆN TẠI, BẢN NÉN, NHẬT KÝ NGUYÊN VĂN). Mỗi lượt hỏi-đáp thêm một mục "Lượt N" vào CHÍNH nhật ký của phần mình.
3. **Bước đầu của mọi phần là đặt giao thức trước khi chạy:** chia tập dữ liệu, thông số giả định, chỉ tiêu đánh giá, ngưỡng; ghi vào `TheoDoi_KiemChung.md` TRƯỚC khi chạy. Không đổi sau khi thấy kết quả; nếu buộc phải đổi thì ghi số cũ, số mới, lý do, ngày vào mục "Lịch sử thay đổi giao thức".
4. Câu hỏi của người dùng KHÔNG phải lệnh làm. Chỉ tải dữ liệu, viết code, chạy mô phỏng khi người dùng bảo rõ.
5. Xong một bước: sửa dòng trạng thái CỦA PHẦN ĐÓ trong `TheoDoi_KiemChung.md` và báo người dùng (kèm đường dẫn hình, bảng).
6. Không commit trừ khi người dùng bảo; chỉ commit file của phần mình (không dùng `tools/sync_repo.sh`).
7. Quy tắc chung của repo vẫn áp dụng: trả lời tiếng Việt, độ rộng dòng `.txt`, tên file, MATLAB chạy nền. Đừng báo "đạt" khi chưa đạt; ghi kết quả không đạt như nó là.

---

## 1. BỐI CẢNH VÀ QUYẾT ĐỊNH ĐÃ CHỐT

**Đề tài.** Luận văn thạc sĩ HCMUT, học viên Trầm Minh Tân (họ TRẦM), GVHD TS. Phùng Thanh Huy. So sánh ba bộ điều khiển trợ lực lái điện kiểu cột (C-EPS): Map (bản đồ trợ lực + khâu lead-lag), PID, MapPID (Map + nhánh PID song song), trên các ca STEADY, SLIP, WEAVE. Kết luận chính là THỨ HẠNG giữa ba bộ: MapPID giảm E_RMS của Map 4.24 lần (STEADY), 3.51 lần (SLIP), 6.54 lần (WEAVE); so với PID thì ngang ở STEADY, tốt hơn 4.6 % ở SLIP, kém 10.9 % ở WEAVE.

**Quyết định:**
- Nộp đúng hạn 14/12/2026, không gia hạn. Kết quả đóng băng 29/11. Hạn đơn điều chỉnh tên đề tài 27/11 (việc của người dùng, bỏ phần học tăng cường).
- Bỏ VDB (Vehicle Dynamics Blockset) khỏi phần kiểm chứng: kết quả gần như trùng plant tự viết và thầy không coi là bằng chứng độc lập. Mục 5.7 hiện tại của luận văn (VDB) sẽ được thay bằng kết quả của Phần 1 và Phần 2.
- Bỏ CarMaker đợt này (chưa có license), CarSim không có license cá nhân. Đưa vào hướng phát triển.
- Thầy đồng ý dùng dữ liệu xe thật để đánh giá plant ("Ok. Lấy dữ liệu này đánh giá").
- Chỉ dùng JKK Dataset 03 (Golf); bộ Mendeley không tải được. Chấp nhận verify MỘT PHẦN, phát biểu kết luận theo dải a_y có đủ dữ liệu.
- KHÔNG chỉnh lại tham số bộ điều khiển đã chốt 27/10: Map K_max = 6.77; PID K_p = 2.90, T_i = 34.2 ms, T_d = 23.3 ms, N = 19.3; MapPID K_p = 2.08, T_i = 24.0 ms, T_d = 23.3 ms, N = 14.2. KHÔNG sửa `params.json` và model gốc.
- Không dùng CAN, không mua G474, không dùng AURIX (gói AURIX cần MATLAB R2024a trở lên, máy đang R2023a).
- Các phép thử khác của kế hoạch cũ (bảng dải thông số tài liệu, điểm gãy thứ hạng, kiểm cột lái với số đo của Lee, Monte Carlo, quét motor và trễ) KHÔNG làm đợt này; xem phụ lục.

**Plant hiện tại** (`Model/shared/data/params.json`, model ở `Model/original/PRSM/Plant/`):
- Cụm 1, cột lái: K = 143.24 N·m/rad, J_col = 0.11, C_col = 1.35, T_f = 2 N·m, motor 100 Hz (Lee 2018). Phần kiểm chứng này KHÔNG kiểm Cụm 1.
- Cụm 2, lốp (`Tires.mdl`): Magic Formula, C = 1.3, E = −1 (Pacejka), C_alpha_f = C_r = 160 000 N/rad mỗi cầu; mô-men phản hồi T_r = (e_c + t_p)·F_yf / n_st, e_c = 23 mm, t_0 = 25 mm, n_st = 16 (tự chọn). Cổng: vào `theta2, beta, gamma, v, mu`; ra `F_yf, F_yr, T_r`.
- Cụm 3, xe đạp 2 bậc tự do (`Bike2DOF.mdl`): m = 1573 kg, Iz = 2873, l_f = 1.1 m, l_r = 1.58 m (Rajamani tr. 48). Cổng: vào `F_yf, F_yr, v`; ra `a_y, gamma, beta`.

---

## 2. KHUNG LẬP LUẬN

**Khung V&V của Sargent** (Sargent R.G., "Verification and validation of simulation models", Journal of Simulation 2013; đọc bản gốc trước khi trích): verification = mô hình cài đặt đúng phương trình (đã có test_cum1..3, test_plant, test_sim_cum23); validation vận hành = đầu ra mô hình khớp số đo của hệ thật (Phần 1).

**Phần 1 trả lời đúng MỘT câu:** phương trình lốp và xe đạp 2 bậc tự do của luận văn, điền thông số của MỘT xe thật, có tái tạo số đo của xe đó không. Phải dùng một xe cụ thể vì số đo chỉ có cho xe cụ thể (như định luật Hooke kiểm trên một lò xo cụ thể nhưng dùng cho mọi lò xo). Phần 1 KHÔNG chứng minh bộ số Rajamani của luận văn đúng cho Golf (hai xe khác nhau, plant luận văn có hệ số không đủ lái 0.99 độ/g, Golf nhận dạng 2.06 độ/g) và KHÔNG chứng minh thứ hạng ba bộ giữ trên xe khác.

**Phần 2 trả lời đúng MỘT câu:** đưa bộ điều khiển xuống phần cứng thật (số thực đơn, thời gian tính, trễ một chu kỳ) thì kết quả có đổi không. PIL không kiểm cảm biến thật, động cơ thật, CAN, người lái.

**Căn cứ ngưỡng (NHTSA DOT HS 813 177, 2021, "An Applied Review of Simulation Validation Approaches", đã đọc bản PDF):**
- Dải động lực ngang "tuyến tính" là ±0.3 g (mục 4, Bảng 4-1).
- Bảng dung sai ISO 19364 (Bảng 3-6, tr. 25), đồ thị a_y (trục X) với biến Y, dung sai = offset + gain·|giá trị|:

  | Biến Y | X offset (m/s²) | X gain | Y offset | Y gain |
  |---|---|---|---|---|
  | Góc vô-lăng (độ) | 0.1 | 0.06 | 5.0 | 0.03 |
  | Góc trượt ngang (độ) | 0.1 | 0.06 | 0.3 | 0.04 |
  | Góc lật (độ) | 0.1 | 0.06 | 0.2 | 0.02 |

- Phương pháp ECDF (hàm phân bố tích lũy thực nghiệm của sai số): mô hình hợp lệ khi tỉ lệ điểm nằm trong dung sai vượt 90 %.

---

## 3. QUY ƯỚC CHUNG

- **Code:** MATLAB đặt ở `Model/validation/<Ten>/script/` (Phần 1: `RealData`, Phần 2: `PIL`). `setup_paths.m` KHÔNG thêm thư mục này vào path; trước khi chạy gọi `addpath('<repo>/Model/validation/<Ten>/script')`. Đầu script: `scriptDir = fileparts(mfilename('fullpath')); modelDir = fileparts(fileparts(fileparts(scriptDir)));` (3 lần `fileparts` từ `Model/validation/<Ten>/script/` ra `Model/`; repo = `fileparts(modelDir)`).
- **Không sửa model gốc** (`Model/original/...`) và `params.json`. Cần biến thể thì chép sang thư mục của phần, hoặc dựng harness tham chiếu tới model gốc.
- **Kết quả:** `Result/Verification/<Ten>/`. Tên file kết quả: `<Ten>_<nội dung>_<xe hoặc bộ>.<đuôi>`.
- **Dữ liệu tải về:** `References/Dataset_JKK/` (JKK Dataset 03, 1.6 GB gồm kho mã hlb-main, KHÔNG commit). Ghi URL, ngày tải, giấy phép (JKK chưa ghi giấy phép: cần email xin phép nhóm tác giả).
- **MATLAB chạy nền:** `"/c/Program Files/MATLAB/R2023a/bin/matlab" -softwareopengl -batch "run('<repo tuyệt đối>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/<Ten>/script'); <lệnh>"`. Có mô phỏng Simulink thì gọi `Simulink.sdi.clear` và đặt TEMP sang ổ D (`use_sim_tmp`), vì file `.dmr` từng làm đầy ổ C.
- **Seed:** nếu chạy lại ba ca chấm dùng seed chung 99999 (như phép thử độ bền).
- **Không lập luận từ lần chạy trước:** số cũ chỉ để rút kinh nghiệm.
- **Trích nguồn:** mọi số lấy từ tài liệu phải ghi tên file trong `References/`, trang, số bảng hay phương trình; mở và đọc bản gốc trước khi ghi.

---

# PHẦN 1. KIỂM CHỨNG PLANT BẰNG SỐ ĐO XE THẬT (Cụm 2+3, dữ liệu JKK, xe Golf)

**Trạng thái:** chạy xong 2026-11-17 (các bước 1-8); đã bỏ ngưỡng, báo độ lệch dạng mô tả; còn: ghi nguồn thông số Golf, email JKK, viết luận văn. Giao thức đã đặt trước và kết quả: `TheoDoi_KiemChung.md` mục 4 và 6.

## 1.1 Mục tiêu và lý do
Chứng minh phương trình Cụm 2+3 của luận văn (Magic Formula + xe đạp 2 bậc tự do) tái tạo được gia tốc ngang a_y và tốc độ quay yaw của một xe thật, trong dải a_y có dữ liệu. Hội đồng sẽ hỏi "mô hình xe có đúng không": VDB chỉ chứng minh cài đặt, số đo xe thật mới chứng minh khớp thực tế.

## 1.2 Dữ liệu
**Nguồn:** JKK Dataset 03 (Đại học Széchenyi, Győr, Hungary), https://jkk-research.github.io/dataset/jkk_dataset_03/ , file `jkk_dataset_03.zip` (60 MB, 36 file `.mat`), giải nén ở `References/Dataset_JKK/jkk_dataset_03/`. Kho mã `hlb-main` (GPL v2) cũng ở `References/Dataset_JKK/hlb-main/` nhưng chỉ chứa mã và dữ liệu đã xử lý, KHÔNG có dữ liệu Golf.

**Chỉ năm file Dr001-003 dùng được** (xe Golf VII Variant 1.4 TSI, người lái chuyên nghiệp, dạng `rawData`, 100 Hz, khoảng 12 100 s ở v > 8 m/s): `Dr001_2022-03-08_62A_M7A`, `Dr002_2022-03-08_62A_M7A`, `Dr002_2022-03-08_M6A`, `Dr003_2022-05-09_62A_M7A`, `Dr003_2022-05-09_M6A`. Trường dùng: `VelocityX_ESP` (m/s), `yawRateESP` (rad/s), `AccelerationY_ESP` (đơn vị **g**, nhân 9.81), `SteeringAngle` (**góc bánh** trước, rad; đã kiểm: yaw ≈ v·δ/L), `SteeringTorque` (±3.4 N·m). Dr004 trở đi (30 file) có góc bánh và mô-men lái toàn bằng không: không dùng. File `Dr002_2022-11-24_62B.mat` chỉ có trường `segment`, chưa mở.

**Điểm yếu của dữ liệu (đã đo):**
- Lái tự nhiên rất nhẹ. Trong 12 134 s: dưới 1 m/s² (0.1 g) 11 702 s; 1-2 m/s² 372 s; 2-3 m/s² 56 s; trên 3 m/s² 4 s. Dải 0.1-0.3 g của luận văn chỉ khoảng 430 s, dải 0.2-0.3 g chỉ 56 s.
- Cảm biến ESP lượng tử hóa thô: a_y bước 0.01 g, khoảng 87 % mẫu lặp lại giá trị trước, 29 % mẫu yaw rate bằng đúng 0.
- Hai kênh đo của cùng một đại lượng lệch nhau: NRMSE giữa a_y đo và v·r là 45 % ở 0.1-0.2 g.
- Không có thông số xe (khối lượng, chiều dài cơ sở): phải giả định. Giấy phép dữ liệu chưa ghi.

## 1.3 Các bước (đã làm, theo thứ tự) và vì sao

**Bước 0. Đặt luật chơi trước khi chạy** (giao thức, `TheoDoi_KiemChung.md` mục 4). Lý do: nếu chọn ngưỡng sau khi thấy kết quả thì kết quả không còn là bằng chứng. Gồm: chia tập, tiền xử lý, giả định thông số, chỉ tiêu, ngưỡng.

**Bước 1. Giải nén và kiểm dữ liệu.** Mở các file `.mat`, kiểm trường nào có dữ liệu, xác định đơn vị: a_y tính bằng g (a_y × 9.81 khớp v·r), `SteeringAngle` là góc bánh (rad), chiều quay (dương là rẽ trái, a_y và yaw cùng dấu với mô hình). Lý do: sai đơn vị hoặc sai dấu làm mọi kết quả sau vô nghĩa.

**Bước 2. Chia dữ liệu theo FILE, không theo cửa sổ ngẫu nhiên.** Nhận dạng: `Dr001_62A`, `Dr002_M6A`, `Dr003_M6A` (khoảng 6 200 s). Kiểm tra: `Dr002_62A`, `Dr003_62A` (khoảng 6 050 s). Lý do: nếu hai cửa sổ liền nhau rơi vào hai tập khác nhau thì tập kiểm tra bị "lộ đáp án". Hạn chế: chỉ có 3 người lái nên không chia theo người.

**Bước 3. Tiền xử lý** (`load_jkk.m`): chỉ lấy đoạn liên tục v > 8 m/s dài ít nhất 10 s (dưới 8 m/s mô hình chia cho v dễ lỗi); loại mẫu yaw bằng đúng 0 khi xe đang quẹo (nghi mất mẫu); lấy trung bình khối 5 mẫu (100 Hz thành 20 Hz); lọc thông thấp pha không 3 Hz cho mọi tín hiệu như nhau (bỏ nhiễu lượng tử mà không làm lệch pha); bỏ 2 s đầu mỗi đoạn khi chấm (mô hình bắt đầu từ trạng thái không).

**Bước 4. Dựng bản mô phỏng thuần MATLAB và chứng minh nó là chính model của luận văn** (`sim_cum23.m`, `test_sim_cum23.m`). Bản thuần chạy nhanh (cần cho nhận dạng). `test_sim_cum23` nối `Tires.mdl` và `Bike2DOF.mdl` gốc như trong `Plant.mdl`, cho cùng góc bánh và vận tốc, hai bộ thông số khác nhau: sai lệch tương đối 1e-15, **TEST PASS**. Lý do: để hội đồng không hỏi "bạn kiểm model nào".

**Bước 5. Thông số: cái giả định, cái nhận dạng** (`golf_params.m`, `identify_cum23.m`, `run_identify.m`).
- Giả định (chưa kiểm tại nguồn): khối lượng 1380 kg (không tải khoảng 1257 kg cộng người lái và thiết bị), L = 2.63 m, l_f = 0.45 L, Iz = m·l_f·l_r, n_st = 15.6 (chỉ để quy đổi dung sai ISO).
- Cố định theo luận văn: hình dạng lốp C = 1.3, E = −1, μ = 1.
- **Nhận dạng trên tập nhận dạng:** độ cứng góc trượt trước và sau (C_alpha_f, C_alpha_r, mỗi cầu) và độ lệch không của cảm biến góc bánh. Cách làm: tìm ba số làm a_y và yaw rate mô phỏng gần số đo nhất (bình phương tối thiểu, `lsqnonlin`). Rồi **khóa** thông số, không đụng lại. Kết quả: C_alpha_f = 68 473, C_alpha_r = 83 684 N/rad, độ lệch không 0 độ, hệ số không đủ lái K_us = 2.06 độ/g.
- Lý do dùng tập nhận dạng riêng: nhận dạng là cho mô hình "học" C_alpha; phải kiểm trên dữ liệu mô hình chưa thấy.

**Bước 6. Đánh giá trên tập kiểm tra** (`run_evaluate.m`):
- NRMSE (căn sai số bình phương trung bình chia cho căn bình phương trung bình của số đo trong dải; càng nhỏ càng tốt, 0 % là khớp hoàn toàn) của a_y và yaw rate, chia theo dải |v·r|: dưới 0.1 g, 0.1-0.2 g, 0.2-0.3 g, trên 0.3 g. Mỗi dải kèm số giây dữ liệu; dải dưới 60 s chỉ báo cáo.
- So với hai mô hình mốc: mô hình động học thuần (a_y = v²δ/L) và mô hình xe đạp tuyến tính (cùng C_alpha). Lý do: một con số NRMSE đứng một mình không nói được tốt hay dở.
- Kiểm kiểu ISO 19364 trên các điểm gần xác lập (góc lái và vận tốc gần không đổi): điểm đạt khi nằm trong dải dung sai quanh đường xác lập của mô hình.
- Bootstrap (lấy mẫu lại theo đoạn, 1000 lần) cho khoảng tin cậy 95 %.

**Bước 7. Độ nhạy và chẩn đoán** (`run_sensitivity.m`, `diag_floor.m`, `diag_lag.m`, `diag_thesis_plant.m`):
- Độ nhạy: khối lượng ±10 %, l_f/L = 0.40 và 0.50, Iz ×0.8 và ×1.2, mỗi lần nhận dạng lại C_alpha. Kết quả NRMSE không đổi (25.6-25.7 %): dữ liệu chỉ xác định được K_us và tỉ số C_alpha/m, không xác định riêng từng thông số.
- Nền nhiễu: NRMSE giữa a_y đo và v·r là 45.4 % ở 0.1-0.2 g.
- Độ trễ: dịch mô hình ±0.3 s không làm NRMSE giảm (cực tiểu 25.8 % ở +0.05 s), nên lệch pha không phải nguyên nhân.
- Plant luận văn so với Golf: xem 1.4.

**Bước 8. Phát biểu kết quả đúng phạm vi** (xem 1.4 và mục "Đưa vào luận văn").

## 1.4 Kết quả (chi tiết số ở `TheoDoi_KiemChung.md` mục 6)

NRMSE tập kiểm tra, dải 0.1-0.2 g (219 s): a_y 25.6 % (khoảng tin cậy 18.6-34.0 %, sai số tuyệt đối 0.24 m/s² tức 0.025 g, cỡ 2.5 bước lượng tử của cảm biến), yaw 18.2 %; mô hình động học 139.5 % và 52.1 %; mô hình tuyến tính 25.7 % và 18.2 %. Dải 0.2-0.3 g (27.5 s): 11.1 %; trên 0.3 g (10.6 s): 8.2 %; hai dải này chỉ báo cáo. Kiểm kiểu ISO: 99.75 % điểm đạt, nhưng 96 % điểm là gần thẳng và dung sai rộng nên ít phân biệt.

**Plant luận văn (bộ số Rajamani) so với Golf:** K_us 0.99 so với 2.06 độ/g; C_alpha_f/m 102 so với 50; với cùng góc bánh plant luận văn cho a_y lớn hơn khoảng 5 % ở 36 km/h, 21 % ở 72 km/h, 39 % ở 108 km/h. Bám số đo Golf ở 0.1-0.2 g: a_y NRMSE 54.4 % (0.52 m/s², khoảng 0.05 g) so với 25.6 % của thông số Golf, nhưng yaw 12.9 % (tốt hơn thông số Golf 18.2 %): hai kênh đo của Golf không thống nhất (a_y đo chỉ bằng khoảng 0.72-0.80 lần v·r), nên không xác định chắc K_us thật của chiếc Golf. Đây là lệch giữa MỘT xe cụ thể và bộ số đại diện, không phải lỗi; không dùng để sửa plant.

**Điều kết quả nói được:** với số đo Golf VII, mô hình xe đạp 2 bậc tự do với lốp Magic Formula (độ cứng nhận dạng, hình dạng C = 1.3, E = −1 của luận văn) tái tạo a_y và yaw rate ở mức NRMSE 26 % và 18 % trong dải 0.1-0.2 g, tốt hơn rõ mô hình động học. **Điều không nói được:** mô hình phi tuyến không khác mô hình tuyến tính trong dải này, nên dữ liệu chỉ kiểm cấu trúc xe đạp, chưa kiểm phần phi tuyến của Magic Formula; dải 0.2-0.3 g chưa đủ dữ liệu; không kiểm cột lái, mô-men phản hồi (e_c, t_0), vùng bám thấp (SLIP).

## 1.5 Ngưỡng đã đặt trước và trạng thái
**ĐÃ BỎ NGƯỠNG ngày 2026-11-17** (người dùng chốt, sau khi đã thấy kết quả lần chạy đầu; ghi ở mục 4.6 của `TheoDoi_KiemChung.md`). Lần chạy đầu chấm theo ngưỡng đã đặt trước: T1 (NRMSE a_y 0.1-0.2 g ≤ 15 %) không đạt (25.6 %); T2, T3, T4 đạt. Từ nay Phần 1 báo **độ lệch dạng mô tả**: sai số tuyệt đối bằng đơn vị vật lý, độ lệch trung bình, NRMSE, so hai mô hình mốc, so nền nhiễu cảm biến, khoảng tin cậy, độ nhạy (`run_deviation.m`, `TheoDoi_KiemChung.md` mục 6). Trong luận văn nói rõ chuyện bỏ ngưỡng và lý do; không tuyên bố đạt.

**Kết quả chính của đánh giá độ lệch:** sai số a_y gần như không đổi theo dải, 0.19-0.27 m/s² (0.020-0.028 g), trong khi tín hiệu tăng 10 lần; sai số này nhỏ hơn mức hai cảm biến tự lệch nhau (0.27-0.50 m/s²) ở mọi dải; độ lệch trung bình −0.07 đến −0.15 m/s²; sai số yaw 0.31-1.4 độ/s.

## 1.6 Rủi ro và cách khắc phục
| Rủi ro | Dấu hiệu | Khắc phục |
|---|---|---|
| Dải 0.2-0.3 g quá ít dữ liệu | 27.5 s | chỉ báo cáo, không kết luận; nêu rõ phạm vi hợp lệ |
| Giấy phép dữ liệu không ghi | trang dataset không có | email nhóm JKK xin phép dùng cho luận văn; ghi nguồn đầy đủ; không phân phối lại dữ liệu |
| Thông số Golf chưa kiểm | giả định m, L, l_f | tra bảng nhà sản xuất; độ nhạy đã cho thấy kết quả không phụ thuộc |
| Hai kênh đo mâu thuẫn | a_y đo ≈ 0.72-0.80 v·r | báo cả a_y và yaw; không công bố C_alpha riêng, chỉ K_us và C_alpha/m |
| Nền nhiễu ESP | NRMSE giữa hai kênh 45 % | báo sai số tuyệt đối cạnh NRMSE; lọc 3 Hz đã đặt trước |
| Chỉ 3 người lái | chia theo file | ghi hạn chế |

## 1.7 Đưa vào luận văn
Mục mới thay 5.7 (VDB): "Kiểm chứng đối tượng với số đo xe thật". Gồm: dữ liệu và điểm yếu, tiền xử lý, giao thức chia tập, nhận dạng, kết quả (bảng NRMSE theo dải, hình a_y theo thời gian, hình tán xạ), so mốc, độ nhạy, nền nhiễu, và giới hạn như 1.4. Chương 6: giới hạn (không kiểm Cụm 1, vùng bám thấp, lốp bão hòa, cột lái) và hướng phát triển (số đo EPS cột lái, CarMaker, HIL). Số liệu sinh bằng script từ csv, không gõ tay.

## 1.8 Việc còn lại của Phần 1
1. (Xong) Bỏ ngưỡng, xem 1.5.
2. Ghi nguồn cho thông số Golf: đã đối chiếu (TheoDoi_KiemChung.md mục 5): chiều dài cơ sở 2620-2635 mm, khối lượng không tải 1232-1415 kg tùy phiên bản; giả định 1380 kg và 2.63 m nằm trong khoảng; KHÔNG tìm được phân bố tải cầu. Độ nhạy đã phủ nên không cần chạy lại. Khi viết luận văn mở trang gốc để trích.
3. Email xin phép nhóm JKK.
4. Mở file `Dr002_2022-11-24_62B.mat` (trường `segment`) xem có dữ liệu bổ sung không (tùy chọn).
5. Hình cho luận văn: sao `Result/Verification/RealData/RealData_ay_time_golf.png`, `RealData_scatter_golf.png`, `RealData_iso_cross_golf.png` sang `Documents/Thesis/figures/` ở Phần 3.

---

## 1.9 Phần 1b: bộ KIT (Hyundai IONIQ 5) làm xe thứ hai

Đã làm 2026-11-18, giao thức và kết quả ở `TheoDoi_KiemChung.md` mục 9 và 10. Dữ liệu: `References/Dataset_KIT/` (CC BY-SA 4.0; 13 file chạy động, 617 s dùng được ở v ≥ 4 m/s; a_y đến 1.2 g, v ≤ 57 km/h; thông số xe có sẵn trong `parameter.m`). Phép kiểm chính là DỰ ĐOÁN bằng thông số của tác giả, không nhận dạng. Kết quả: sai số a_y khoảng 0.94 m/s² (0.095 g), NRMSE 18.5 %; yaw khoảng 4.5 độ/s (13.8 %). Dữ liệu không phân biệt được mô hình phi tuyến, tuyến tính và động học (ở tốc độ thấp hình học lái chiếm ưu thế), và không phân biệt được có hay không độ trễ lốp (kết quả như nhau); do đó KHÔNG có căn cứ thay plant bằng bản có độ trễ. Chi tiết và giới hạn: `TheoDoi_KiemChung.md` mục 10. **Quyết định 2026-11-18 (người dùng chốt): kết quả chính của KIT là A0; các biến thể B0 và B1 (nhận dạng lại độ cứng lốp) không đưa vào luận văn**; A1 (có độ trễ), mô hình tuyến tính, động học và các biến thể độ nhạy chỉ làm so sánh cho A0.

---

## 1.10 Phần 1c: kiểm mô-men phản hồi mặt đường T_r bằng lực thanh giằng lái (bộ KIT)

**Trạng thái:** kế hoạch viết 2026-11-18 (người dùng chốt làm, "làm 4 trước"); ĐÃ CHẠY 2026-11-18, kết quả ở `TheoDoi_KiemChung.md` mục 13; các chỗ lệch kế hoạch ở mục 12.4 và 1.10.11 dưới đây (bước 1-5 xong; bước 5: tiểu mục 5.7.5 trong bản thử muc_5_7_kiemchung_thu, 2026-11-19). Nhật ký: `Tracking/historychat_verify_p1.md`. Code `Model/validation/RealData/script/`, kết quả `Result/Verification/RealData/` (tên file bắt đầu `KIT_Tr_`).

**1.10.1 Vì sao làm.** Phần 1 và 1b mới kiểm hai đầu ra của Cụm 2 và Cụm 3 là a_y và yaw rate. Đầu ra thứ ba của Cụm 2 là mô-men phản hồi mặt đường T_r (Cum2_Pacejka.txt, Mục 3, PT (12)-(14)): đây là kênh DUY NHẤT đưa cảm giác mặt đường về cột lái, và là gốc của hiện tượng trợ lực thừa trong luận văn. Khi μ giảm, vết khí nén e_p (pneumatic trail: khoảng cách từ điểm đặt lực bên tới tâm vết tiếp xúc, tức cánh tay đòn tạo mô-men tự lật) co lại sớm hơn, nên vô-lăng nhẹ đi trước khi lực bên đạt đỉnh. Phản biện dễ hỏi "bộ điều khiển bám mô-men vô-lăng, mà phần tạo mô-men phản hồi chưa kiểm". Bộ KIT đo lực ở thanh giằng lái trái và phải (`F_trl_N`, `F_trr_N`, cảm biến biến dạng, 1 kHz). Lực này nằm SAU motor trợ lực và cột lái, gần bánh xe, nên phản ánh trực tiếp phản lực mặt đường mà T_r mô tả. `parameter.m` cho tỉ số `i_Ftr_to_Mw = 0.175` (lực thanh giằng ra mô-men quanh trụ lái của bánh).

**1.10.2 Câu hỏi kiểm (ba ý, theo đúng cấu trúc PT (12)-(14)).**
- (a) Ở góc trượt nhỏ, mô-men quanh trụ lái có tỉ lệ với lực bên cầu trước F_yf không (T_r = K_tr · F_yf)?
- (b) Cánh tay đòn hiệu dụng M_w/F_yf có GIẢM khi |α_f| tiến tới góc trượt hoàn toàn α_sl như PT (12) không? Đây là cơ chế làm vô-lăng nhẹ đi.
- (c) Trên mặt μ thấp hơn (đá lát μ = 0.7 so với nhựa μ = 1.1), cánh tay đòn có giảm sớm hơn như PT (12a), tan α_sl = 3μF_zf/C_αf, dự đoán không?
- Ngoài phạm vi: động lực học cột lái (Cụm 1) và mô-men ở vô-lăng T_s. KIT không có tín hiệu mô-men vô-lăng hay mô-men motor, nên Cụm 1 vẫn là giới hạn.

**1.10.3 Đại lượng và cách tính (mọi số lấy từ `parameter.m` của tác giả, không chỉnh).**
- Mô-men đo quanh trụ lái của cả cầu: M_w = 0.175 · (F_trl − F_trr) (N·m). Dấu: bước 1 kiểm lại. Lần thăm dò (mục 1.10.8) cho thấy HIỆU hai lực tương quan 0.89-0.98 với F_yf, còn TỔNG chỉ 0.2-0.4.
- Lực bên cầu trước tính từ chuyển động đo, không dùng mô hình lốp: F_yf = (m · l_r · a_y,cog + I_z · γ̇)/L. Đây là hai phương trình lực và mô-men của mô hình xe đạp giải ngược ra F_yf.
- Góc trượt trước đo: α_f = δ − β − l_f · γ/v, với β đo bằng cảm biến quang học Correvit (`beta_cog_mps`, bước 1 kiểm đơn vị; nếu không rõ thì tính β = atan(v_y/v_x) từ `v_y_cor_mps` và quy về trọng tâm).
- Mô hình (luận văn): M_w,model = e_p(α_f, μ) · F_yf, với e_p theo PT (12), C_αf = 234 008 N/rad, F_zf = m·g·l_r/L = 10 591 N, μ theo mặt đường. Ta có α_sl ≈ 8.5 độ trên nhựa và ≈ 5.4 độ trên đá lát. So ở phía bánh xe (mô-men quanh trụ lái), nên KHÔNG cần tỉ số lái n_st của IONIQ 5 (dữ liệu không có).
- e_p0 (vết khí nén danh nghĩa) là số riêng của từng xe; luận văn tự chọn 0.048 m cho xe đại diện. Với IONIQ 5 nó là tham số tự do DUY NHẤT, khớp trên tập huấn luyện. PT (12) tuyến tính theo e_p0 nên khớp bằng bình phương tối thiểu dạng đóng, không cần bộ tối ưu.

**1.10.4 Biến thể và mô hình mốc.**
- T0 "tách riêng": α_f và F_yf lấy từ số đo, nên kiểm RIÊNG công thức (12)-(14), không lẫn sai số của Cụm 3.
- T1 "cả chuỗi": α_f và F_yf lấy từ mô phỏng A0 (đầu vào chỉ là góc lái và tốc độ đo; F_yf và α_f tính lại từ β, γ mô phỏng bằng đúng công thức của `sim_cum23.m`, KHÔNG sửa `sim_cum23.m`). Dùng nguyên e_p0 của T0, không khớp lại. T1 trả lời "plant cả chuỗi dự đoán T_r tới đâu".
- Mốc K "cánh tay đòn hằng": M_w = e · F_yf, với e hằng số khớp trên cùng tập huấn luyện. Đây đúng là phương án luận văn đã BỎ (Cum2_Pacejka.txt, Mục 2: "Đã bỏ: K_tr hằng số"). Mốc này cùng MỘT tham số tự do như PT (12), nên nếu PT (12) tốt hơn thì không phải nhờ có nhiều tham số hơn.
- Chẩn đoán D (không phải kết quả chính): e = e_c + e_p(α_f, μ), với e_c là vết cơ khí hằng (caster trail), hai tham số. Mục đích: kiểm giả thiết của luận văn "caster gộp vào e_p0" (Cum2 mục giới hạn). Nếu e_c khớp ra lớn thì thực tế cánh tay đòn không về 0 khi lốp bão hòa, và PT (12) phóng đại mức giảm T_r.
- Tập: huấn luyện `dynamic_driving_asphalt_a_1, 3, 5, 7, 9`; kiểm tra `dynamic_driving_asphalt_a_2, 4, 6, 8` và `dynamic_driving_cobble_1` (y hệt mục 9.4 của TheoDoi, không chọn lại). Đá lát CHỈ có ở tập kiểm tra, nên ý (c) là dự đoán thật: μ = 0.7 lấy từ `parameter.m`, e_p0 khớp trên nhựa.

**1.10.5 Tiền xử lý (giống mục 9.2 của TheoDoi, thêm hai điểm).**
- Giống 9.2: nội suy về trục thời gian a_y, trung bình khối 50 mẫu (20 Hz), Butterworth bậc 4, 3 Hz, pha không cho MỌI tín hiệu kể cả hai lực thanh giằng; đoạn ≥ 5 s, bỏ 1 s đầu.
- Thêm (1): CHÍNH là v ≥ 20 km/h, theo phạm vi hợp lệ của plant luận văn (Cum2 Mục 4: 20-100 km/h). Lý do vật lý: ở tốc độ thấp góc lái lớn (tới 30 độ trong dữ liệu), mô-men hình học do độ nghiêng trụ lái lấn át, và luận văn không mô hình phần này. Báo thêm v ≥ 4 m/s làm độ nhạy.
- Thêm (2): bỏ các mẫu |F_yf| < 300 N khi tính cánh tay đòn M_w/F_yf (tránh chia cho số gần 0), nhưng vẫn giữ các mẫu này khi tính sai số mô-men.
- Hàm đọc riêng `load_kit_tr.m`, không sửa `load_kit.m`, để không đụng kết quả A0 đã chốt.

**1.10.6 Chỉ tiêu (mô tả, không ngưỡng, như quyết định bỏ ngưỡng của Phần 1).**
- Sai số RMS của M_w (N·m) và NRMSE trên tập kiểm tra, cho T0, T1, K, D; tách nhựa và đá lát; bootstrap theo đoạn để có khoảng tin cậy 95 %.
- Chia dải theo độ trượt chuẩn hóa |tan α_f|/tan α_sl: dưới 0.25, 0.25-0.5, 0.5-1, trên 1 (mốc theo chính cấu trúc PT (12)). Mỗi dải báo số giây, cánh tay đòn đo (trung vị M_w/F_yf) và cánh tay đòn mô hình.
- Hình chính (nhãn tiếng Việt, `Hinh_KiemChung_Tr.png`): (a) cánh tay đòn đo theo độ trượt chuẩn hóa, nhựa và đá lát, chồng đường PT (12) và đường hằng; (b) M_w đo và mô hình theo thời gian trên một đoạn kiểm tra.
- Cách đọc, đặt TRƯỚC khi chạy: ý (b) được ủng hộ nếu cánh tay đòn đo giảm khi độ trượt chuẩn hóa tăng, VÀ trên tập kiểm tra sai số của T0 không lớn hơn mốc K. Nếu không thì báo thẳng là số đo không ủng hộ dạng PT (12), rồi ghi vào giới hạn của luận văn. Không đổi cách đọc sau khi thấy kết quả.

**1.10.7 Các bước.**
1. `load_kit_tr.m`: đọc thêm `F_trl_N`, `F_trr_N`, `beta_cog_mps`, `v_y_cor_mps`. Kiểm dấu M_w, đơn vị β, độ lệch không của lực khi đi thẳng, và số giây có v ≥ 20 km/h mỗi file. Ghi kết quả kiểm vào TheoDoi mục 12. Nếu nhóm chính có dưới 60 s ở v ≥ 20 km/h thì báo người dùng trước khi chạy tiếp (KHÔNG tự hạ ngưỡng tốc độ).
2. `tr_thesis.m` (hàm e_p và M_w theo PT (12)-(14)). `test_tr_thesis.m` so hàm này với khối T_r của `Model/original/PRSM/Plant/Tires.mdl` (dò cổng theo tên, quét α_f và μ), in `[TrThesis] TEST PASS`.
3. `run_kit_tr.m`: khớp e_p0 (T0), e (K), e_c và e_p0 (D) trên tập huấn luyện; chạy T1 từ mô phỏng A0 có sẵn (cache `KIT_segments.mat`); tính chỉ tiêu trên tập kiểm tra; ghi `KIT_Tr_metrics_kit.csv`, `KIT_Tr_bands_kit.csv`, `KIT_Tr_fit_kit.csv` và hình. Thời gian chạy dự kiến vài phút; ăn ít RAM như `run_kit.m` (chỉ giữ tín hiệu 20 Hz).
4. Ghi kết quả vào TheoDoi mục 13 (số, hình, cách đọc theo 1.10.6).
5. Nếu người dùng đồng ý: thêm tiểu mục "Mô-men phản hồi mặt đường" vào bản thử `muc_5_7_kiemchung_thu.txt` (sau 5.7.4, đẩy Nhận xét xuống 5.7.6), rồi sinh lại Word và PDF.

**1.10.8 Thăm dò khả thi trước khi viết kế hoạch (ghi trung thực).** Ngày 2026-11-18, TRƯỚC khi viết mục này, đã chạy một script thăm dò (scratchpad, không phải lần chạy chính thức) trên `dynamic_driving_asphalt_a_4`, `dynamic_driving_cobble_1`, `standstill_asphalt_a_1`. Điều kiện: v > 4 m/s, F_yf từ chuyển động đo, không mô hình lốp.
- Tương quan với F_yf: HIỆU hai lực 0.89 (nhựa) và 0.98 (đá lát); tổng hai lực −0.19 và 0.36.
- Cánh tay đòn M_w/F_yf trên asphalt_a_4 theo |F_yf|: 0.10 m (dưới 1 kN), tăng lên 0.17 m (2-4 kN), rồi giảm còn 0.13, 0.12 và 0.06 m (trên 8 kN, a_y tới 1.07 g).
- Đá lát: 0.09-0.13 m (a_y tới 0.56 g).
- Từ thăm dò này chỉ lấy hai điều: chọn HIỆU hai lực (dấu), và biết bài kiểm khả thi. Ngưỡng v ≥ 20 km/h lấy từ phạm vi của luận văn, mốc K lấy từ phương án luận văn đã bỏ, cách chia tập lấy từ mục 9.4: các lựa chọn này có căn cứ độc lập, không chỉnh theo số thăm dò.
- Kinh nghiệm (KHÔNG phải lập luận, không đưa vào bài): cánh tay đòn TĂNG ở lực nhỏ rồi mới giảm, điều PT (12) không mô tả. Có thể T0 không thắng mốc K ở dải độ trượt nhỏ.

**1.10.9 Rủi ro và cách khắc phục.**

| Rủi ro | Dấu hiệu | Cách xử lý |
|---|---|---|
| Hiểu sai dấu hoặc tỉ số 0.175 | M_w ngược dấu F_yf, độ lớn vô lý | bước 1 kiểm; sai thang chỉ làm e_p0 khác số, KHÔNG đổi hình dạng là thứ được kiểm; ghi rõ cách hiểu |
| "Khớp e_p0 thì giống là đương nhiên" (vòng tròn) | phản biện | một tham số, cùng số tham số với mốc K, tập kiểm tra riêng, đá lát chưa từng khớp; điều được kiểm là HÌNH DẠNG theo α và μ |
| Mô-men hình học trụ lái và ma sát khớp lái lẫn vào M_w | cánh tay đòn lớn ở góc lái lớn | lọc v ≥ 20 km/h; chẩn đoán D; ghi giới hạn |
| β đo bằng Correvit có sai số, làm sai α_f | T0 lệch nhưng T1 khớp | T1 không cần β đo; báo cả hai |
| Tải cầu trước tĩnh trong PT (12), bỏ qua chuyển tải ngang khi a_y gần 1 g | sai số tăng ở dải trên 1 | báo theo dải; ghi giới hạn (luận văn đã nêu giả thiết tải tĩnh) |
| Ít dữ liệu gần α_sl, nhất là đá lát | khoảng tin cậy rộng | báo số giây mỗi dải, bootstrap, không kết luận dải ít dữ liệu |
| Kết quả xấu: PT (12) không hơn cánh tay đòn hằng | ý (b) không được ủng hộ | báo thật; ghi vào giới hạn rằng cơ chế vết khí nén co lại chỉ đúng định tính. KHÔNG sửa plant, KHÔNG chạy lại bộ điều khiển (tham số chốt 27/10) |
| Độ lớn e_p0 của IONIQ 5 khác 0.048 m của luận văn | e_p0 khớp ra lớn hơn | không so độ lớn giữa hai xe khác nhau; luận văn đã ghi T_r chỉ đúng bậc độ lớn |

**1.10.11 Chỗ lệch kế hoạch khi làm (ghi trung thực; đều phát hiện TRƯỚC khi chạy chính thức, chi tiết `TheoDoi_KiemChung.md` mục 12.4).**
- Plant hiện hành có e_eff = e_c + t_p (e_c = 0.023 m cố định, chỉ t_p co lại; ch2 PT (2.10)-(2.11)); ghi chú Cum2_Pacejka.txt dùng ở 1.10.1-1.10.4 là bản cũ. Hệ quả: mô hình luận văn có HAI số tự do (e_c, t_0), mốc K một số; thêm mốc L (hai số, tuyến tính theo |tan α|, không chặn, không phụ thuộc μ) để so công bằng về số tham số; chẩn đoán D đã nằm trong mô hình chính nên bỏ.
- Góc trượt thân xe tính từ v_y_cor với đòn bẩy 2.395 m của `parameter.m`; không dùng `beta_cog_mps` (không có ở a_1, a_2).
- Kết quả tóm tắt (mục 13): NRMSE M_w trên nhựa 16.2 % (đầu vào đo, hai số khớp), mốc hằng số 27.0 %; hiệu ghép cặp +10.9 điểm [3.8; 19.7]. Ở mức cả chuỗi hai mô hình ngang nhau. Chặn t_p = 0 và phụ thuộc μ chưa kiểm được (dải s > 1 chỉ 2.8 s, đá lát 9 s). Số của luận văn (e_c 0.023, t_0 0.025) không áp dụng cho IONIQ 5: NRMSE 68 %.

**1.10.10 Đưa vào luận văn.** Tiểu mục mới trong 5.7, khoảng một trang: câu hỏi (a)-(c), cách tính M_w và F_yf, một bảng (T0, T1, K theo mặt đường), hình chính, cách đọc đặt trước và kết quả. Chương 6: giới hạn đổi từ "chưa kiểm mô-men phản hồi" thành "đã kiểm ở mức cầu trước trên một xe, chưa kiểm cột lái và mô-men vô-lăng". Thời gian dự kiến: khoảng nửa ngày (code, chạy và ghi).

---

# PHẦN 2. CHẠY BỘ ĐIỀU KHIỂN TRÊN STM32F411 (PIL) ĐỂ KIỂM ĐỘ NHẠY KHI CHẠY THỰC

**Trạng thái:** chưa bắt đầu. Nhật ký: `Tracking/historychat_verify_p2.md` (tạo khi bắt đầu). Code `Model/validation/PIL/`, kết quả `Result/Verification/PIL/`.

## 2.1 Mục tiêu và lý do
Chạy code C sinh tự động của Map, PID, MapPID trên STM32F411 trong chế độ PIL (processor-in-the-loop: bộ điều khiển chạy trên chip, plant vẫn chạy trong Simulink, trao đổi qua cổng nối tiếp mỗi bước 1 ms). Trả lời: đưa bộ điều khiển xuống phần cứng thật thì (a) code sinh tự động có đúng thiết kế không, (b) số thực đơn (FPU của F411 chỉ hỗ trợ single) có làm đổi kết quả và thứ hạng không, (c) thời gian tính có đủ nhanh cho chu kỳ 1 ms không, (d) nếu thêm trễ tính toán đúng bằng thời gian đo được thì kết quả đổi bao nhiêu. Hội đồng hay hỏi "bộ điều khiển có chạy được trên ECU thật không". PIL KHÔNG kiểm plant, cảm biến thật, động cơ thật, CAN, người lái (hướng phát triển: HIL).

## 2.2 Cần gì
- Board STM32F411 đã có (CHƯA rõ Nucleo-F411RE hay Black Pill STM32F411CEU6; hỏi người dùng). Nucleo-F411RE: có ST-LINK sẵn, kênh PIL qua USART2 (cổng COM ảo). Black Pill: cần thêm ST-LINK V2 (SWD) và bộ chuyển USB-UART trên USART1 (PA9/PA10); tự tạo file `.ioc` trong STM32CubeMX (clock 100 MHz).
- MATLAB R2023a trên PC đã có license `RTW_Embedded_Coder`, MATLAB Coder, Simulink Coder (kiểm lại bằng `license('test','RTW_Embedded_Coder')`).
- Gói "Embedded Coder Support Package for STMicroelectronics STM32 Processors" bản cho R2023a (https://www.mathworks.com/matlabcentral/fileexchange/43093 ; hỗ trợ dòng F4xx, có PIL kèm đo thời gian thực thi). Từ R2026a gói được thay bằng STM32 Microcontroller Blockset, không ảnh hưởng R2023a.
- STM32CubeMX đúng phiên bản trình cài gói yêu cầu, STM32CubeProgrammer, driver ST-LINK.
- Model bộ điều khiển: `Model/original/Controllers/{Map,PID,MapPID}/<Ctrl>.mdl` (rời rạc 1 ms, double); vòng kín `Model_<Ctrl>.mdl`.

## 2.3 Các bước
0. **Đặt giao thức trước khi chạy** (ngưỡng ở 2.5, các ca chạy, seed 99999) và ghi vào `TheoDoi_KiemChung.md`. Hỏi người dùng loại board.
1. Cài gói, CubeMX, CubeProgrammer, driver; chạy ví dụ PIL của gói để chắc chuỗi công cụ chạy. Ghi phiên bản từng công cụ.
2. Chép bộ điều khiển sang `Model/validation/PIL/` (KHÔNG sửa model gốc): đổi thành Model Reference (vào T_s,m, v_m, a_y,m và các cổng bộ đó dùng; ra T_a,cmd); bỏ From/Goto qua biên và ToWorkspace bên trong; fixed-step 1 ms; tạo biến thể single.
3. Chuỗi chạy cho từng bộ: MIL double (mô phỏng mô hình) → MIL single → SIL (code C chạy trên máy tính) → PIL. Lần đầu chạy cửa sổ ngắn (10 s) để đo tốc độ PIL; ca 140 s có 140 000 bước, ước 10-30 phút mỗi lần; chậm thì tăng baud (ví dụ 921 600) hoặc chỉ chạy các cửa sổ chấm của STEADY, SLIP, WEAVE.
4. Đo: sai lệch SIL so PIL; sai lệch double so single (E_RMS, S, thứ hạng); thời gian thực thi trung bình và lớn nhất mỗi bước; % CPU; Flash, RAM.
5. **Phép thử trễ:** thêm vào mô phỏng MIL một trễ đúng bằng thời gian thực thi lớn nhất đo được ở bước 4 (làm tròn lên bội của 1 ms nếu cần), chạy lại ba ca, so E_RMS, S, thứ hạng.
6. Ảnh và video board đang chạy (cho phần trực quan).

## 2.4 Đầu ra
`Result/Verification/PIL/`: `PIL_<Ctrl>_cmp.png` (T_a,cmd MIL và PIL chồng nhau), `PIL_exectime.png`, `PIL_metrics.csv`, `PIL_delay.csv`, ảnh và video board, ghi phiên bản công cụ.

## 2.5 Ngưỡng đề xuất (CHỜ CHỐT, đặt trước khi chạy)
- SIL so PIL: sai lệch T_a,cmd lớn nhất ≤ 1e-5 N·m.
- Double so single: E_RMS và S lệch ≤ 0.5 %, thứ hạng không đổi.
- Thời gian thực thi lớn nhất ≤ 500 µs (một nửa chu kỳ 1 ms).
- Phép thử trễ: thứ hạng không đổi (báo mức thay đổi E_RMS, S).

**Ngưỡng đã chốt:** (chưa)

## 2.6 Rủi ro và cách khắc phục
| Rủi ro | Khắc phục |
|---|---|
| Phiên bản CubeMX không khớp gói | cài đúng bản trình cài gói chỉ định; xem tài liệu gói bản R2023a |
| Board là Black Pill, không có ST-LINK | mua ST-LINK V2 và USB-UART (rẻ); hoặc mua Nucleo-F411RE |
| Khối không sinh code được (MATLAB Function dùng hàm không hỗ trợ, ToWorkspace, Goto qua biên) | sửa trong bản chép ở `Model/validation/PIL/` |
| F411 chỉ có FPU số thực đơn, double chạy phần mềm rất chậm | dùng biến thể single (bước 2); báo double so single |
| F411 100 MHz, ECU EPS thật 200-300 MHz | ghi thời gian đo được là cận trên |
| PIL qua UART quá chậm | tăng baud; chạy cửa sổ chấm; chạy qua đêm |
| Không có CAN | không làm CAN (đã chốt); trễ CAN ước 0.3-1 ms nằm trong phép thử trễ bước 5 |

## 2.7 Đưa vào luận văn
Mục mới "Chạy bộ điều khiển trên vi điều khiển" (chương 5): ảnh board, bảng thời gian thực thi, bảng double so single, kết quả phép thử trễ. Giới hạn ở chương 6: chưa HIL, chưa cảm biến và motor thật.

---

# PHẦN 3. VIẾT VÀO LUẬN VĂN (sau 29/11)

**Đã làm bản đầu 2026-11-20:** Chương 6 (xác thực bằng số đo xe thật) và Chương 7 (kết luận) của `Documents/Thesis/luanvan.txt`, nguồn ở `Documents/Thesis/draft/v2/ch6.txt`, `ch7.txt`; mục VDB bỏ hẳn; bản thử `muc_5_7_kiemchung_thu.*` giữ để tra lại, KHÔNG còn là nguồn. Việc còn lại: sửa theo `Documents/Thesis/PhanBien_LuanVan.md` (bản phản biện đọc lại từ đầu ngày 2026-11-20; bản cũ PhanBien_GiaDinh.md đã bỏ).

- Luận văn dựng từ các phần ở `Documents/Thesis/draft/v2/` (ch1..ch6, ch5a, ch5b, appC, luanvan_v1.txt), quy trình: `bash tools/rebuild_thesis_v2.sh`, rồi `python tools/txt2docx.py Documents/Thesis/luanvan.txt Documents/Thesis/luanvan.docx --thesis`, rồi `python tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx`. KHÔNG sửa `luanvan.txt` trực tiếp.
- Bỏ mục 5.7 VDB trong `ch5b.txt` (lưu bản cũ vào `draft/v2/bo_ra/`), thay bằng hai mục: kiểm chứng plant với số đo xe thật (1.7) và chạy trên vi điều khiển (2.7).
- Chương 6: giới hạn (vùng bám thấp, lốp bão hòa, cột lái không có số đo, giữ cứng vô-lăng, người lái thật, motor và cảm biến thật, hiệu năng tuyệt đối trên xe) và hướng phát triển (số đo EPS cột lái, kiểm thứ hạng trên nhiều xe, CarMaker, HIL).
- Số liệu sinh từ csv bằng script, không gõ tay. Hình sao sang `Documents/Thesis/figures/` tên `Hinh_<chương>_<số>_<tên>.png`. Kiểm tham chiếu chéo sau khi dựng.
- Khung lập luận Sargent và NHTSA (mục 2) viết ở đầu mục kiểm chứng.

---

# PHỤ LỤC: PHÉP THỬ CỦA KẾ HOẠCH CŨ, KHÔNG LÀM ĐỢT NÀY

Giữ để tham khảo khi có thời gian hoặc để nêu ở "hướng phát triển". Bản đầy đủ từng phần (mục tiêu, bước, rủi ro) ở bản sao lưu nêu đầu file.

| Mã cũ | Việc | Ghi chú |
|---|---|---|
| P2 (K1) | Bảng dải thông số (min-max) lấy từ tài liệu | thay mức ±20 % tự đặt; Kuranowski 2019 cho thấy độ cứng thanh xoắn từ 91 đến 143 N·m/rad (−36 %) |
| P3 (K2) | Độ bền tới biên, tìm điểm gãy thứ hạng | cần P2; nên đẩy C_alpha xuống khoảng −50 % vì Golf cho C_alpha/m thấp hơn một nửa bộ số luận văn |
| P5 (K4) | Vòng kín tái tạo thí nghiệm rung của Lee | chỉ Cụm 1; cần số hóa Fig. 17, 18 |
| P6 (K3) | Bode cột lái so với số đo của Lee | tái tạo, không độc lập |
| P7 (K8) | Monte Carlo 100-200 xe ảo | cần P2 |
| P8 (K5) | Quét băng thông motor 25-400 Hz, trễ 0-10 ms | phần trễ đã nằm một phần ở bước 5 của Phần 2 |

---

# NGUỒN TRA CỨU

**Dữ liệu đo:** JKK Dataset 03 (https://jkk-research.github.io/dataset/jkk_dataset_03/); Mendeley x7n6jnjh36 v3 (https://data.mendeley.com/datasets/x7n6jnjh36/3, CC BY 4.0, không tải được, chỉ để tham khảo); KIT Multi-Surface Driving Maneuvers (IONIQ 5, CC BY-SA 4.0, https://publikationen.bibliothek.kit.edu/1000192628); opendbc (https://github.com/commaai/opendbc).

**Tài liệu:** NHTSA DOT HS 813 177 (2021) (https://rosap.ntl.bts.gov/view/dot/57509/dot_57509_DS1.pdf; Bảng 3-6 tr. 25, Bảng 4-1, ECDF); ISO 19364:2016 (không có bản gốc; dung sai qua NHTSA); Sargent 2013 (Journal of Simulation); Lee 2018 (cột lái, ở `References/`); Kuranowski 2019 (Technical Transactions 8/2019); Rajamani tr. 48 (thông số xe luận văn); Pacejka (Magic Formula). Mô hình xe đạp tuyến tính chỉ chính xác tới khoảng 0.6·a_y,max (căn cứ cho phát biểu phạm vi hợp lệ).

**Phần cứng và phần mềm:** Embedded Coder Support Package for STM32 (https://www.mathworks.com/matlabcentral/fileexchange/43093); hướng dẫn PIL (https://www.mathworks.com/help/stm32b/ug/pil-execution-matlab-coder.html).
