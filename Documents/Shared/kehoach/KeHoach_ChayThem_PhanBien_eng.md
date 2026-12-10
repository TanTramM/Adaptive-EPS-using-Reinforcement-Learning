# Kế hoạch chạy thêm R1-R6 (kiểm theo hai bản phản biện)

Lập 10/12/2026 (khung OVERALL), đi kèm `KeHoach_SuaPhanBien_eng.md` (cùng thư mục, mục 3, nhóm 3). Trạng thái: CHƯA CHẠY, chưa viết script nào.

## 0. Nguyên tắc chung (áp dụng cho cả sáu lần chạy)

- **Chỉ để báo cáo.** Không chọn lại tham số, không đổi cổng, ngưỡng, ca thử hay seed của luận văn. Tham số của ba bộ giữ đúng Bảng 4.2 (`map.json`, `pid.json`, `mappid.json`, trường `design`).
- **Kế hoạch có trước khi chạy.** Câu hỏi, biến thể, seed, chỉ tiêu và cách đọc kết quả ghi ở đây. Nếu phải sửa sau khi đã thấy kết quả thì ghi số cũ, số mới, lý do và thời điểm vào mục 9 của file này.
- **Kết quả cũ chỉ là kinh nghiệm.** Các lần chạy cũ (`Result/Compare/Friction/`, `Result/Controllers/MapPID/Cases_ssw_branch/`, `Result/Verification/RealData/GolfB/GolfB_channels.txt`) chỉ dùng để biết rủi ro và chỗ cần kiểm, không làm căn cứ kết luận. Văn bản luận văn chỉ dẫn số của các lần chạy theo kế hoạch này, hoặc số đã có trong luận văn.
- **Seed.** Ca chấm STEADY, SLIP, WEAVE dùng 99995-99999 (như mục 4.3). CALIB dùng 99990-99994 (như mục 4.2.2). Phép thử nhiễu loạn dùng 99990 (như (4.8)).
- **Kiểm tái lập (R0) trước mỗi đợt.** Chạy lại một lần đã có trong luận văn rồi so với file gốc, sai lệch tương đối phải ≤ 1e-6 (cùng cách làm với `run_friction_check('R0')`). Có ba mốc:
  - R0a: Map, SSW, seed 99999, so với `Result/Controllers/Map/Cases_ssw/`.
  - R0b: MapPID, SSW, seed 99999, so với `Result/Controllers/MapPID/Cases_ssw/`.
  - R0c: CALIB của Map, seed 99990, phải ra $e_{rel,max}$ = 26.0407 % (`Friction_CALIB_runs.csv`).
  Nếu không đạt thì DỪNG và báo, không chạy tiếp.
- **Giữ máy sạch** (như `run_friction_check.m`): TEMP sang ổ D bằng `use_sim_tmp`; mỗi đợt có thư mục cache riêng `D:\sim_cache\review`; gọi `Simulink.sdi.clear` sau mỗi lần chạy; `close_system(mdl, 0)`, không lưu model; dừng nếu ổ C còn dưới 10 GB.
- **Không ghi đè.** Mọi biến thể đổi biến trong workspace hoặc qua `setVariable`, không sửa `.mdl` và `.json`. Bật ghi tín hiệu chỉ trong bộ nhớ, model không được lưu lại. Sau mỗi biến thể, chạy lại `load_<ctrl>` để trả workspace về danh định.
- **Cẩn thận tên biến `c`** (hệ số tanh trong workspace). Không đặt biến vòng lặp tên `c`, vì lỗi này đã từng xảy ra.
- **Ghi kết quả.** Kết quả ghi vào `Result/Compare/Review/<R1..R6>/` (R6 ghi vào `Result/Verification/RealData/GolfB/Review/`). File tiến độ là `Result/Compare/Review/Review_progress.txt`, chạy tiếp được nếu bị ngắt (resumable). Bảng tóm tắt sinh bằng script, không gõ tay.

## 1. Script sẽ viết (chưa có)

| File | Vai trò |
|---|---|
| `Model/shared/Sim/script/run_review_checks.m` | Hàm `run_review_checks(stage)`, với stage là 'R0', 'R1', 'R2', 'R3', 'R4', 'R5' hoặc 'all'. Dựng theo khung `run_friction_check.m`: kiểm đĩa, tiến độ, chạy tiếp được |
| `Model/shared/Sim/script/summarize_review_checks.m` | Đọc các csv ở `Result/Compare/Review/`, sinh bảng tóm tắt csv và txt cho từng R, kèm cách đọc theo quy tắc của mục 2-6 |
| `Model/validation/RealData/script/run_golf_review.m` | R6: nhận dạng một kênh và nhận dạng có hệ số thang, chấm trên tập thử theo bốn cách chia của `run_golf_b.m` |
| `tools/make_fig_review.m` (tùy chọn) | Hình cho R2 (các nhánh lệnh quanh lúc μ trở lại) và R4 (một khoảng giữ cua khi $c$ lớn), nếu đưa vào luận văn |

Code và comment trong `.m` viết bằng tiếng Anh. Mỗi hàm phụ đặt ở cuối file dùng nó.

## 2. R1: vì sao MapPID kém PID trong WEAVE

- **Câu hỏi.** Khoảng chênh +10,9 % $E_{RMS}$ (Bảng 4.6) đến từ việc nhánh PID của MapPID có hệ số nhỏ hơn ($K_p$ 2,08 so với 2,90), hay từ tương tác với nhánh map? Mục 4.6 và 6.2 đang ghi là "chưa thử tách".
- **Biến thể:**
  - **R1a (chính):** `Model_MapPID` với `MapPID_table` = 0 (cùng kích thước), nên $u_{map}=0$ và chỉ còn nhánh PID mang hệ số của MapPID.
  - **R1b (kiểm chéo, chỉ seed 99999):** `Model_PID` với `PID_Kp`, `PID_Ki`, `PID_Kd`, `PID_Tf`, `PID_Kaw` gán bằng `MapPID_Kp`, `MapPID_Ki`, `MapPID_Kd`, `MapPID_Tf`, `MapPID_Kaw`. Kết quả phải trùng R1a với sai lệch tương đối ≤ 1e-6 trên $E_{RMS}$ của cả ba ca. Nếu không trùng thì tìm nguyên nhân trước khi đọc kết quả.
- **Chạy:** `run_cases(..., seed, 'SSW', outDir)` cho R1a với 5 seed (cho số của cả ba ca, nhưng chỉ đọc WEAVE làm kết luận); R1b chạy 1 seed. Khoảng 6 lần SSW, mỗi lần khoảng 75 s, tổng khoảng 8 phút.
- **Chỉ tiêu:** $E_{RMS}$ của WEAVE theo từng seed. Phần khoảng cách giải thích được bằng hệ số tính theo cặp seed: $f=(E_{R1a}-E_{PID})/(E_{MapPID}-E_{PID})$, báo trung bình, độ lệch chuẩn và khoảng nhỏ nhất đến lớn nhất. Báo thêm $f$ cho các cửa sổ WEAVE (ctr, lane, sw0p3, sw0p8, sw1p5, mu3).
- **Cách đọc (đặt trước khi chạy):**
  - $f\ge0{,}8$ ở cả 5 seed: "phần lớn do hệ số PID nhỏ hơn";
  - $f\le0{,}2$ ở cả 5 seed: "phần lớn do tương tác với nhánh map";
  - còn lại: "cả hai", báo $f$.
  - Không suy rộng sang STEADY và SLIP; số của hai ca này chỉ báo cáo.
- **Vào luận văn:** việc T4 (mục 4.6) và T14 (6.2 ý thứ bảy, 6.3 ý thứ ba). Nếu đã có câu trả lời thì bỏ câu "No dedicated test isolated why".

## 3. R2: gai mô-men khi μ trở lại 0,8 (SLIP), và vì sao bỏ ma sát lại làm PID, MapPID kém đi

- **Câu hỏi:**
  - (i) Gai của MapPID (6,69 N·m tại 87 s, −4,80 N·m tại 66,5 s) có phải do khâu tích phân còn giữ giá trị của đoạn μ thấp và phải "nạp lại" như mục 4.5 suy đoán, hay do lệnh chạm trần $T_{a,max}$?
  - (ii) Vì sao $E_{RMS}$ ở SLIP của PID và MapPID tăng 27-33 % khi $T_f=0$?
- **Biến thể:** MapPID và PID, SLIP, seed 99999, mỗi bộ hai lần: danh định và $T_f=0$ (`assignin('base','T_f',0)`, như stage A của `run_friction_check`). Ghi tín hiệu trong bộ nhớ theo cách `run_weave_branches('W1')`: $u_{map}$ (chỉ MapPID), $u_P$, $u_I$, $u_D$, $T_{a,cmd}$, $T_{a,lim}$, cùng $T_s$, $T_{ref}$, $T_a$, $\mu$. Tổng 4 lần chạy SLIP, khoảng 5 phút. Kiểm: $T_s$ của lần danh định phải trùng file `Cases_ssw` (≤ 1e-6).
- **Chỉ tiêu, trong cửa sổ [t0 − 1 s, t0 + 3 s] quanh 66,5 s và 87 s:**
  - $u_I(t_0^-)$, $u_I(t_0+2\,s)$, và thời gian $u_I$ đi được 90 % quãng đổi;
  - đỉnh $|e_T|$ và thời điểm đỉnh;
  - thời gian $|T_{a,cmd}|\ge T_{a,max}(v)$ trong cửa sổ;
  - đóng góp của từng nhánh vào $T_{a,cmd}$ tại thời điểm đỉnh.
  - Với (ii): $E_{RMS}$ của từng đoạn SLIP (đổi tốc, bậc thang, vũng nước) khi có và khi không có ma sát, để biết phần tăng nằm ở đâu.
- **Cách đọc:**
  - Lệnh nằm ở trần quá 50 % thời gian từ $t_0$ đến lúc có đỉnh: gai do bão hòa.
  - Lệnh không chạm trần và $u_I$ chưa đi được 90 % quãng đổi lúc có đỉnh: gai do khâu tích phân nạp lại.
  - Còn lại: báo số, không quy nguyên nhân.
  - (ii) chỉ báo phần tăng nằm ở đoạn nào và nhánh nào thay đổi. Nếu không tách được thì ghi "chưa rõ", không suy đoán.
- **Vào luận văn:** T3 (số $T_f=0$ kèm giải thích) và mục 4.5: bỏ câu "no separate experiment was run" nếu (i) có câu trả lời. Có thể thêm một hình nhánh lệnh (tùy chọn).

## 4. R3: dự trữ trễ của ba thiết kế đã chọn

- **Câu hỏi.** Phép thử trễ +1 ms trong (4.8) cho $\rho_{delay}$ = 1,00-1,03 ở cả ba bộ nên không phân biệt được gì, trong khi bàn thử PIL đo được trễ 2,1-2,8 ms (đỉnh 6 ms). Cần biết mỗi bộ chịu được bao nhiêu trễ.
- **Biến thể.** `ctrl_delay` (khối Transport Delay trên $T_{a,cmd}$, có sẵn trong `build_closed_loop.m`) lấy các giá trị 2, 3, 4, 6, 8 và 10 ms; CALIB, seed 99990; ba bộ; lần danh định 0 ms chạy lại để có $R_{nom}$ và $S_{nom}$ cùng phiên. Tổng 3 × 7 = 21 lần CALIB, mỗi lần khoảng 80 s, tổng khoảng 30 phút. Đặt `Timeout` 90 s như `calib_run`; hết giờ thì ghi là không ổn định.
- **Chỉ tiêu:** $\rho_{delay}=R/R_{nom}$, $S/S_{nom}$, $e_{rel,max}$, tín hiệu có hữu hạn không, và trễ lớn nhất còn đạt $\rho\le2$ (cùng ngưỡng của (4.8)).
- **Cách đọc.** Báo trễ lớn nhất đạt ngưỡng của từng bộ trên lưới đã cho. Không đổi kết quả chọn. Nếu một bộ không đạt ở 3 ms (trong dải trễ đã đo) thì ghi rõ là rủi ro.
- **Ghi chú khi viết.** Trễ trong R3 nằm trên lệnh, còn trễ của PIL nằm trên đầu vào $T_{s,m}$, $v_m$, $a_{y,m}$. Với vòng một kênh chính ($T_s\to T_a$) hai cách tương đương về pha, nhưng phải ghi khác biệt này trong văn bản.
- **Vào luận văn:** T11 (mục 4.2.3 và 5.2.4) và T14.

## 5. R4: độ nhạy theo hệ số làm trơn ma sát $c$

- **Câu hỏi.** Kết quả "Map không đạt $e_{rel}\le10\%$" và các con số trong STEADY, SLIP phụ thuộc bao nhiêu vào $c=100$ s/rad? Khâu tích phân của PID và MapPID có dao động kiểu "hunting" khi ma sát gần Coulomb hơn không?
- **Hướng vật lý cần nhớ khi đọc.** $c$ càng lớn thì ma sát càng gần Coulomb. Giảm chấn tương đương gần vận tốc 0 là $cT_f$ (200 N·m·s/rad khi $c=100$), và hằng số bò về cân bằng $cT_f/K$ tăng theo $c$ (1,4 s khi $c=100$; khoảng 14 s khi $c=1000$). Vì vậy $c$ lớn dự kiến làm Map xấu đi; giới hạn $c\to\infty$ tương ứng ma sát dính thật.
- **Biến thể:** $c$ = 30, 300, 1000 (danh định 100 đã có trong luận văn). Mỗi giá trị chạy:
  - (a) CALIB, ba bộ, 5 seed 99990-99994: 45 lần, khoảng 1 giờ;
  - (b) SSW, ba bộ, 5 seed 99995-99999, chỉ cho $c$ = 300 và 1000: khoảng 25 phút.
- **Kiểm solver trước.** Chạy một lần CALIB của Map ở $c=1000$, đo thời gian. Nếu chậm hơn 5 lần lần danh định hoặc solver báo lỗi thì dừng R4 ở $c$ = 300 và ghi lý do. `MaxStep` 0,002 s giữ nguyên, không đổi solver.
- **Chỉ tiêu:**
  - CALIB: $e_{rel,max}$ (lớn nhất qua 5 seed), $\bar R$, $\bar S$;
  - SSW: $E_{RMS}$, $S$, $|\epsilon_w|$ của các khoảng giữ cua STEADY.
  - Kiểm "hunting": độ lệch chuẩn và biên độ đỉnh-đỉnh của $T_s$ trong 2 s cuối mỗi khoảng giữ STEADY, cùng tần số trội (FFT) của phần dư.
- **Cách đọc:**
  - Báo bảng theo $c$ và trạng thái của Map ở cổng 10 %.
  - Gắn cờ "hunting" cho một bộ khi, ở một $c$ nào đó, độ lệch chuẩn $T_s$ trong khoảng giữ lớn hơn 3 lần lần danh định và có tần số trội rõ (đỉnh phổ lớn hơn 5 lần trung vị phổ) ở ít nhất 3 trên 5 seed.
  - Thứ hạng Map, PID, MapPID trên CALIB và SSW: báo có giữ hay không, theo quy ước cặp seed của mục 4.7.
- **Vào luận văn:** T5, T14 (6.2 ý thứ nhất; câu "c was fixed without a sensitivity sweep" sửa theo kết quả).

## 6. R5: trần trợ lực $T_{a,max}$

- **Câu hỏi.** Thứ hạng và các số $E_{RMS}$ có phụ thuộc vào trần nhân tạo không (81 % bình phương sai số ở STEADY, 95 % ở SLIP khi đầy tải)?
- **Biến thể** (gán `Tamax_table` trong workspace; `Tamax_v_bp_ms` giữ nguyên):
  - **R5a:** hằng 40 N·m ở mọi tốc độ (đầu dưới của 40-95 N·m của [24], nguồn đã dẫn ở mục 3.2.3).
  - **R5b:** bỏ chỗ lõm ở tốc độ thấp: các giá trị ở 20 và 25 km/h gán bằng giá trị ở 30 km/h (9,8 N·m), các điểm khác giữ nguyên.
  - Mỗi biến thể chạy SSW, ba bộ, 5 seed: 30 lần, khoảng 30 phút.
  - **R5c (tùy chọn):** biến thể đầy tải của mục 4.8 với R5a, chỉ SLIP. Cần dùng lại cách tạo biến thể trong `robust2_variants.m` và `run_robust_cases.m`; phải kiểm tái lập số 0,3781 và 0,3719 trước khi chạy.
- **Chỉ tiêu:** $E_{RMS}$, $S$, `Sat_pct` (có sẵn trong bảng metrics của `run_cases`), $\Delta$ theo cặp seed giữa MapPID và PID (dạng Bảng 4.6), tỷ số Map/MapPID.
- **Cách đọc.** Thứ hạng "giữ" khi dấu của $\Delta$ theo cặp ở cả 5 seed không đổi so với Bảng 4.6. "Đổi" thì báo đúng như thế trong mục 4.8 và 6.2, không chỉnh lại gì.
- **Vào luận văn:** T8 (mục 3.2.3, 4.4, 4.8, 6.2 ý thứ năm).

## 7. R6: nhận dạng Golf khi hai kênh lệch thang

- **Câu hỏi.** Kết luận "tham số của luận văn đoán cao $a_y$ khoảng 18 % nên không mô tả xe này" có đứng không, khi $a_y$ đo chỉ bằng 0,77-0,82 lần $v\gamma$ đo (mục 5.1.4)? Độ cứng nhận dạng thay đổi thế nào nếu chỉ dùng kênh $\gamma$, hoặc cho phép hệ số thang trên $a_y$?
- **Kinh nghiệm, không phải căn cứ.** `GolfB_channels.txt` (27/11) có thử khớp một kênh trên tập S0. Kết quả: chỉ $\gamma$ cho $C_{\alpha f}$ ≈ 51 400 và $C_{\alpha r}$ ≈ 50 000 N/rad, chỉ $a_y$ cho 63 300 và 80 500. Tức là bỏ kênh $a_y$ không làm độ cứng tăng lên như GE A6 giả định. R6 chạy lại theo kế hoạch này, đủ bốn cách chia và có chấm điểm.
- **Biến thể** (dùng `load_jkk`, `sim_cum23`, mặt nạ, cách chia S0-S3 và RK4 NSUB = 4 y như `run_golf_b.m`):
  - **R6a:** khớp chỉ kênh $\gamma$ (ẩn: $C_{\alpha f}$, $C_{\alpha r}$, $\delta_0$).
  - **R6b:** khớp hai kênh, thêm ẩn $k_a$ sao cho $a_{y,đo}\approx k_a\,a_{y,mô hình}$ (cận 0,6-1,2).
  - **R6c:** tham số của luận văn, chấm lại kèm $k_a$ của R6b (chỉ để báo).
  - Sửa `identify_cum23` thành bản mới trong `run_golf_review.m`, không sửa file cũ. Mỗi lần khớp khoảng 7-15 phút, tổng khoảng 1-1,5 giờ.
- **Chỉ tiêu:** độ cứng nhận dạng, $K_{us}$, $k_a$; NRMSE và $e_{RMS}$ của $a_y$ và $\gamma$ theo dải (dạng Bảng 5.3) trên tập thử của từng cách chia; độ dốc hồi quy qua gốc.
- **Cách đọc.** Báo cả ba bộ số cạnh kết quả cũ của Bảng 5.2 và 5.3.
  - Nếu thứ tự giữa tham số Golf và tham số luận văn trên kênh $\gamma$ giữ nguyên ở cả 4 cách chia, câu "thesis parameters do not describe this car" phải đổi thành: chênh lệch trên $a_y$ chủ yếu nằm trong độ lệch thang giữa hai cảm biến.
  - Mọi kết luận ghi rõ là phụ thuộc vào việc tin kênh nào.
- **Vào luận văn:** T10 (5.1.3-5.1.5, 5.3) và T1 (câu Golf trong Abstract).

## 8. Thứ tự, thời gian, đầu ra

| Bước | Việc | Thời gian máy (ước lượng từ log cũ: SSW khoảng 22 s với Map, khoảng 73 s với PID, MapPID; CALIB khoảng 80 s) |
|---|---|---|
| 1 | Viết `run_review_checks.m`, `summarize_review_checks.m`; chạy R0a, R0b, R0c | khoảng 5 phút máy |
| 2 | R1 và R2 (rẻ, trả lời hai câu luận văn tự để ngỏ) | khoảng 15 phút |
| 3 | R3 | khoảng 30 phút |
| 4 | R5a, R5b (R5c nếu được chốt) | khoảng 30 phút (thêm khoảng 10 phút) |
| 5 | Kiểm solver rồi chạy R4 | khoảng 1,5 giờ |
| 6 | R6 (chạy song song với bước 5 được, vì chỉ dùng MATLAB thuần, không Simulink) | khoảng 1-1,5 giờ |
| 7 | `summarize_review_checks`, bảng csv và txt; ghi vào mục 9 của file này; đưa số vào các việc T của `KeHoach_SuaPhanBien_eng.md` | khoảng 1 giờ người |

- Tổng thời gian máy khoảng 3,5-4 giờ, chạy được trong một buổi trên PC (cần ổ D cho TEMP và cache).
- Nếu thiếu thời gian trước hạn 11/12 thì giữ thứ tự ưu tiên R1, R2, R3, R5, rồi R6, R4. Phần không kịp chạy chuyển vào mục giới hạn 6.2 như kế hoạch sửa đã ghi.
- **Đầu ra:**
  - `Result/Compare/Review/R1..R5/`: csv metrics và sig của từng lần chạy;
  - `Result/Compare/Review/Review_summary.txt` và các file `R<n>_table.csv`;
  - `Result/Verification/RealData/GolfB/Review/`: `GolfReview_ident.csv`, `GolfReview_<S0..S3>_metrics.csv`, `GolfReview_summary.txt`.
- Tên file theo quy tắc đặt tên của repo: chủ thể, ca, nội dung, seed; token không chứa `_`.

## 9. Nhật ký thay đổi kế hoạch và kết quả

10/12/2026 12:00-14:39: đã chạy R0-R6 theo kế hoạch, không đổi lưới, cổng hay quy tắc đọc sau khi thấy kết quả. Kết quả ở `BaoCao_ChayThem_PhanBien_eng.md`. Ghi chú: R4 không ghi cờ "hunting" và kiểm solver; R6 dùng script mới `run_golf_review.m` (không sửa `identify_cum23`).
