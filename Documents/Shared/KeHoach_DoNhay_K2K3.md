# Kế hoạch gói K2 + K3: chênh lệch có cảm nhận được không, và độ nhạy theo thông số xe (khung ROBUST)

Bản 2, viết 2026-11-29 (khung ROBUST, Lượt 11), thay toàn bộ bản 1 cùng ngày (bản 1 đặt chạy lại quá mức và chưa đặt đúng câu hỏi của thầy). Người dùng chốt gộp K2 (METRIC) và K3 (ROBUST) của `Documents/Thesis/KeHoach_GopY_2811.md` vào một khung, nhật ký `Tracking/historychat_robust.md`. Với K3, file này thay vai trò "bản 2" của `Documents/Shared/KeHoach_DoBenThamSo.txt` (bản 1 giữ nguyên làm lịch sử). Mục ghi **[CHỐT]** phải được người dùng duyệt trước khi dùng. Lúc viết chưa tìm nguồn, chưa chạy, chưa viết code.

---

## 0. Câu hỏi của thầy và khoảng trống trong luận văn hiện tại

| Mã | Câu hỏi | Khoảng trống trong `draft/v3` |
|---|---|---|
| Q-A | Các số "cải thiện x %" có đáng kể trên xe không, người lái có cảm nhận được không? | Mục 4.4-4.7 và 4.8 kết luận bằng % (MapPID so với PID: bám tốt hơn 4.6 % ở SLIP, kém 10.9 % ở WEAVE; ồn thấp hơn 8.9 %, 1.6 %, 15.1 %) mà không nói chênh đó là bao nhiêu N·m ở vô-lăng và có vượt ngưỡng cảm nhận không. Mốc JND [26] chỉ được nhắc ở vài câu, không áp có hệ thống. |
| Q-B | Tham số được chọn theo cả bám và ồn ($J=\bar R\,\bar S$), sao phần đánh giá chủ yếu chỉ xét sai số? | Mục 4.4-4.6 phân tích gần như chỉ $E_{RMS}$ và $\epsilon_w$; $S$ chỉ có một cột ở Bảng 4.5 và vài câu ở 4.7; không có $S$ theo từng đoạn, không có mốc nào để đọc $S$. Đánh giá không cùng hai trục với bước chọn. |
| Q-C | Đổi thông số xe trong một khoảng có cơ sở thì kết luận có giữ không? Khoảng lấy từ đâu (±20 % ở đâu ra)? | Mục 6.2 hạn chế thứ ba: chưa khảo sát độ nhạy theo thông số xe; bản ±20 % chung (Robust v1) đã bỏ vì không có nguồn. |

## 1. Ràng buộc chung

- **Quyền ghi:** `Model/shared/Sim/script/metric_*.m`, `robust_*.m`, `run_robust_cases.m`, `summarize_robust.m`, `plot_robust.m`; `Result/Compare/MetricSens/`, `Result/Compare/Robust_v2/`; `tools/make_fig_metric*`; `Documents/Shared/KeHoach_DoBenThamSo.txt`, file này; `Documents/Thesis/draft/v3/cho_gop/K2_*`, `K3_*`; `Tracking/historychat_robust.md`. Chỉ đọc mọi thứ khác (không sửa `run_cases.m`, `export_ssw_signals.m`, `load_*.m`, `.json`, `.mdl`, `draft/v3/*.txt` ngoài `cho_gop/`).
- **Không lập luận từ lần chạy trước:** số của Robust v1 chỉ là kinh nghiệm; khoảng thay đổi, quy tắc đọc kết quả chốt TRƯỚC khi chạy.
- **Không chọn lại bộ điều khiển:** ba thiết kế của Bảng 4.2 giữ nguyên ở cả K2 và K3.
- **Seed:** chấm 99995-99999 (giữ như Chương 4).
- **Số trong bản lẻ lấy từ csv do script sinh**, ghi tên file nguồn trong nhật ký.

## 2. K2: chênh lệch có cảm nhận được không (Q-A, Q-B) — nộp `cho_gop/K2_phuongphap.txt` tối 02/12

**Không mô phỏng lại.** Dữ liệu có sẵn đủ cho 3 bộ × 3 kịch bản × 5 seed: bảng chỉ tiêu `Result/Controllers/<Ctrl>/Cases_ssw/<Ctrl>_metrics_s9999x.csv` (tính ở 1 ms) và tín hiệu 10 ms `<Ctrl>_<CASE>_sig_s9999x.csv`. Đã kiểm (Lượt 8): $E_{RMS}$ tính lại từ tín hiệu 10 ms lệch không quá 0.1 % so với 1 ms; $S$ tính lại từ 10 ms lệch 1-7 % ở 5 Hz nên KHÔNG dùng 10 ms để tính $S$; $S$ toàn kịch bản lấy thẳng từ bảng chỉ tiêu.

### 2.1. Thước đo cảm nhận cho sai số bám

- Mọi chênh lệch giữa hai bộ báo bằng **N·m tuyệt đối** và bằng **% của mô-men lái mục tiêu tại chính đoạn đó**, rồi đặt cạnh JND của [26] nội suy theo mức mô-men: 1 N·m 14.8 % (chiều kim đồng hồ) và 18 % (ngược chiều), 5 N·m 10.2 % và 12.7 % (đã kiểm trong PDF, Lượt 9). Xếp loại: **dưới ngưỡng** (nhỏ hơn cận dưới của dải), **trong dải**, **vượt ngưỡng**.
- Đại lượng so trực tiếp với JND: **sai lệch có dấu $\epsilon_w$ ở các cửa sổ giữ** (mô-men kéo dài, đúng loại kích thích [26] đo). $E_{RMS}$ toàn kịch bản và RMS cửa sổ có đảo chiều lái chỉ là chỉ báo (trung bình theo thời gian, không phải một mức mô-men giữ), ghi rõ như vậy.
- Giới hạn ghi trong bài: [26] đo mô-men tĩnh, người lái không lái, mức 1-5 N·m; ngoài 1-5 N·m không ngoại suy. Mô-men lái mục tiêu của luận văn 1.0-3.4 N·m nằm trong dải đo.

### 2.2. Thước đo cảm nhận cho độ ồn (trả lời Q-B)

- Đánh giá cùng hai trục với bước chọn: mỗi kịch bản (mục 4.4-4.6) báo cả bám và ồn, cùng một bảng chênh lệch.
- Đại lượng người lái cảm nhận là dao động ở vô-lăng, tức phần nhanh của mô-men tay $T_s$ ($\theta_1$ là đầu vào đặt trước nên dao động của cột lái hiện ra ở $T_s$), còn $S$ đo trên mô-men trợ lực $T_a$. Bản lẻ nói rõ quan hệ này; nếu cần đại lượng trên $T_s$ thì phải có tín hiệu 1 ms (hiện chỉ 17/45 ca, xem 5.7).
- Mốc cảm nhận rung ở vô-lăng (tìm 29/11, mục 5.2): chưa thấy ngưỡng cảm nhận đo bằng thí nghiệm tâm lý cho mô-men vô-lăng. Có hai mức do nhóm Lee dùng cho dao động của mô-men tay trên xe thật hoặc khi chỉnh bộ điều khiển (< 0.3 N·m [2]; < 0.2 N·m [7]), là mốc ứng viên, **chưa chốt dùng** (5.7). Không chốt dùng thì chỉ báo chênh lệch, ghi rõ là chưa đối chiếu được với ngưỡng; không tự đặt ngưỡng.

### 2.3. Chênh lệch có "thật" không (thống kê)

**(đã chốt, 5.1)** Một quy tắc dùng chung cho cả Chương 4 và K3: chênh lệch của A so với B theo (4.12) tính riêng từng seed; gọi là **khác** khi cùng dấu ở cả 5 seed, ngược lại là **ngang**. Kết luận cuối của một so sánh ghép hai câu: có thật không (quy tắc này) và có cảm nhận được không (2.1, 2.2). Ví dụ dạng câu: "MapPID bám tốt hơn PID ở SLIP ở cả năm seed, nhưng chênh 0.010 N·m, khoảng 1/15 ngưỡng cảm nhận thấp nhất".

### 2.4. Độ nhạy theo lựa chọn đánh giá (phần phụ, gọn)

Đổi từng lựa chọn, xem xếp loại ở 2.1-2.3 có đổi không; chỉ dùng dữ liệu có sẵn:

| Lựa chọn | Mức thử | Dữ liệu |
|---|---|---|
| Chuẩn hóa sai số bám khi đánh giá | N·m; chia mean\|T_ref\| | bảng chỉ tiêu, tín hiệu 10 ms |
| Ngưỡng hòa khi chọn | 1, 3, 5 % | `ParetoCommon_<Ctrl>_points_s99990-s99994.csv`, chỉ báo điểm chọn có đổi không |
| Trọng số khi chọn $J=\bar R^{a}\bar S$ | $a$ = 0.5, 1, 2 | như trên |
| Ngưỡng $e_{rel,max}$ | 5, 10, 15 % | như trên |

Tần số cắt của $S$ **không thử** (đã chốt, 5.2): giữ 5 Hz, ghi là lựa chọn của luận văn, đặt ở cận trên dải đánh lái của người lái [15, tr. 19].

Kiểm trước: với lựa chọn mặc định, quy tắc tái lập đúng ba thiết kế ở `ParetoCommon_select.csv`. Điểm chọn đổi thì chỉ báo "đổi", không chạy thiết kế mới.

### 2.5. Đầu ra K2

- `Result/Compare/MetricSens/`: `K2_perception.csv` (so sánh × kịch bản × đoạn: chênh N·m, %, JND nội suy, xếp loại, cùng dấu 5 seed), `K2_noise.csv`, `K2_choices.csv`, tóm tắt `.txt`; một hình (`tools/make_fig_metric_perception.py`: chênh lệch của từng so sánh đặt trên dải JND).
- `cho_gop/K2_phuongphap.txt`: mục 4.3 mới (hai trục bám và ồn, quy tắc 2.3, thước cảm nhận 2.1-2.2); một bảng "chênh lệch và ngưỡng cảm nhận" để đặt ở 4.7; câu đề xuất sửa cho các đoạn kết luận ở 4.4-4.8 đang chỉ nói %.
- Script: `metric_perception.m` (hoặc `.py` trong `tools/` nếu chỉ đọc csv), `metric_choices.m`.

## 3. K3: độ nhạy theo thông số xe (Q-C) — nộp `cho_gop/K3_donhay.txt` trưa 03/12

### 3.1. Nguyên tắc lấy khoảng

- **Không một mức chung cho mọi đại lượng.** Mỗi đại lượng có khoảng riêng, có nguồn.
- **Cách lấy chính: cận dưới và cận trên trong cùng phân khúc xe** có dữ liệu công khai. Chọn một phân khúc chứa xe tham chiếu của luận văn (ví dụ sedan cỡ C), lấy xe nhỏ nhất và xe lớn nhất có số liệu, đó là min, max của đại lượng. Cộng thêm thay đổi khi dùng nếu có nguồn (ví dụ không tải tới toàn tải).
- Đại lượng không có số liệu theo mẫu xe (thông số cột lái, động cơ trợ lực) thì lấy min, max giữa các bộ thông số đã công bố trong bài báo, sách về EPS.
- Đại lượng không tìm được nguồn thì **không đổi**, ghi là giới hạn.
- **Không đổi $t_0$, $e_c$** (người dùng chốt 2026-11-29). Lý do ghi trong luận văn: hai số này luận văn tự chọn khi không có số đo (mục 3.1.2) nên không có khoảng có nguồn để thử; vẫn nêu ở hạn chế (6.2). Lưu ý của khung: không viết lý do là "vì có thể đổi thứ tự các bộ", vì lý do đó dựa vào kết quả của lần chạy trước và người đọc sẽ hiểu là né phép thử.
- Mọi khoảng điền vào bảng 3.2 và người dùng duyệt TRƯỚC khi chạy.

### 3.2. Bảng đại lượng và hướng tìm nguồn (chưa tìm)

| Nhóm | Biến trong mô hình | Hướng tìm | Ghi chú |
|---|---|---|---|
| Khối lượng | $m$ | Thông số công bố của các xe trong phân khúc (khối lượng bản thân của xe nhỏ nhất, khối lượng toàn tải của xe lớn nhất) | Cùng nguồn kiểu [28], [29] đã dùng cho Golf |
| Mô-men quán tính đứng | $I_z$ | Ít khi công bố theo mẫu xe: tìm công thức ước lượng theo $m$ và chiều dài cơ sở có nguồn, hoặc đổi cùng tỉ lệ với $m$ như bản 1 (giữ bán kính quán tính) | **[CHỐT]** cách làm |
| Chiều dài cơ sở, phân bố tải | $l_f$, $l_r$ | Thông số công bố (chiều dài cơ sở, phân bố tải trước sau nếu có) | **[CHỐT]** có đổi không; hiện bản 1 giữ nguyên |
| Độ cứng góc trượt | $C_{\alpha f}$, $C_r$ | Cỡ lốp của các xe trong phân khúc, rồi độ cứng theo cỡ lốp và tải đứng (Pacejka [18], Rajamani [17], bài đo lốp) | Khó nhất; nếu không có dữ liệu theo cỡ lốp thì dùng khoảng theo tải đứng |
| Ma sát khô cột lái | $T_f$ | Các giá trị đã công bố cho C-EPS ([2], [4], [8] và bài khác) | |
| Quán tính, cản cột lái | $J_{col}$, $C_{col}$ | Như trên | |
| Động cơ trợ lực | `motor_wm` | Như trên, tài liệu động cơ EPS | |
| Không đổi | $K$, $n_{st}$, $C$, $E$, $c$, $g$, $t_0$, $e_c$ | — | $K$ cũng là cảm biến mô-men |

### 3.3. Chạy

- Mỗi nhóm có khoảng ở hai đầu (min, max), cộng **[CHỐT]** hai tổ hợp "xe nhỏ nhất" và "xe lớn nhất" của phân khúc (mọi đại lượng lấy cùng một xe, nên tổ hợp có thật chứ không ghép tay). Ba bộ giữ thiết kế Bảng 4.2, cùng ba kịch bản.
- Seed: mọi biến thể chạy seed 99999 (cùng chuỗi nhiễu, nên khác biệt so với danh định là do thông số). Biến thể nào làm thứ hạng đổi hoặc chênh sát ranh giới xếp loại cảm nhận (2.1) thì chạy đủ 5 seed và đọc bằng quy tắc 2.3; quy tắc này đặt trước, không chọn tay.
- Chạy bằng `run_cases` với thư mục ra riêng như bản 1 (`load_<ctrl>` → gán biến → `load_derived` → `run_cases` → `Simulink.sdi.clear`), bảng biến thể ở `robust_variants_v2.m` (không sửa `robust_variants.m` để tái lập được bản 1). Nếu 2.2 cần phần nhanh của $T_s$ thì lưu thêm tín hiệu 1 ms.
- Kiểm: R0 giá trị biến đúng bảng 3.2; R1 danh định trùng `Cases_ssw` s99999; R2 mỗi biến thể khác danh định; R3 đủ cửa sổ.
- Ước lượng: khoảng 6 nhóm × 2 + 2 tổ hợp = 14 biến thể × 3 bộ, mỗi lần khoảng 3-4 phút, tổng 2.5-3 giờ một tiến trình. Máy: **[CHỐT]** laptop (chỉ ổ C, 41 GB trống, bộ đệm `C:\sim_cache\robust`) hay PC.

### 3.4. Kết luận cần viết

Đọc bằng cùng thước của K2: (1) trong toàn khoảng phân khúc, thứ hạng ba bộ có giữ không, ở đâu đổi; (2) thay đổi theo thông số của từng bộ có vượt ngưỡng cảm nhận không (ví dụ Map lệch thêm bao nhiêu N·m khi xe nặng nhất); (3) sai lệch giữ cua của PID, MapPID có còn dưới ngưỡng cảm nhận không. Báo mọi kết quả, kể cả khi MapPID kém hơn.

### 3.5. Đầu ra K3

- `Result/Compare/Robust_v2/`: `Robust2_ranges.csv` (đại lượng, min, max, xe hoặc tài liệu nguồn), tín hiệu và chỉ tiêu từng biến thể, `Robust2_summary.csv/.txt`, R0-R3, một hình (thay đổi của ba bộ theo nhóm, đặt cạnh dải JND).
- `KeHoach_DoBenThamSo.txt`: thêm một dòng đầu trỏ sang file này.
- `cho_gop/K3_donhay.txt`: mục 4.8 mới khoảng 2 trang (bảng khoảng và nguồn, một hình, kết luận), câu đề xuất cho 1.5, 6.1, 6.2 (hạn chế thứ ba; hạn chế thứ tư giữ câu về $t_0$, $e_c$).

## 4. Lịch

| Ngày | K2 | K3 |
|---|---|---|
| CN 29/11 | Duyệt kế hoạch này | Duyệt kế hoạch này |
| T2 30/11 | Viết `metric_perception`, bảng chênh lệch và JND trên dữ liệu có sẵn | Tìm nguồn, chọn phân khúc, điền bảng 3.2; **người dùng duyệt khoảng tối 30/11** |
| T3 01/12 | Phần độ nhạy lựa chọn; viết bản lẻ | `robust_variants_v2.m`, R0, chạy seed 99999 (khoảng 3 giờ), R1-R3 |
| T4 02/12 | **Nộp `K2_phuongphap.txt` tối** | Chạy thêm seed theo quy tắc; bảng, hình |
| T5 03/12 | | **Nộp `K3_donhay.txt` trưa** |

Rủi ro: tìm nguồn cho độ cứng lốp và thông số cột lái lâu. Cách giảm: tới trưa 01/12 nhóm nào chưa có nguồn thì không đổi, ghi là giới hạn.

## 5. Các điểm cần người dùng chốt

### 5.1. Quy tắc "chênh lệch là thật" (mục 2.3) — ĐÃ CHỐT 2026-11-29 (cùng dấu ở cả 5 seed)

Mỗi seed là một chuỗi nhiễu cảm biến. Ba bộ chạy cùng chuỗi ở mỗi seed, nên hiệu của hai bộ tính riêng cho từng seed. Đề xuất: **khác** khi cả 5 hiệu cùng dấu (bộ A thắng ở cả 5 lần), **ngang** khi dấu đổi giữa các seed (thắng thua tùy nhiễu). Minh họa bằng Bảng 4.6 ($E_{RMS}$, MapPID so với PID): STEADY từ −0.55 đến +0.52 % → ngang; SLIP từ −5.39 đến −3.84 % → khác; WEAVE từ +9.46 đến +12.11 % → khác. Quy tắc chỉ trả lời "chênh có do may rủi của nhiễu không"; "chênh có đủ lớn không" do thước cảm nhận (2.1, 2.2) trả lời. Vì vậy không cần thêm ngưỡng phần trăm tự đặt (3 % hay 5 %) khi đánh giá.

### 5.2. Tần số cắt của độ ồn $S$ — ĐÃ CHỐT 2026-11-29: cách B

Người dùng: tìm xem người ta đánh giá thế nào; không có thì làm cách B. Cách B: bỏ phép thử tần số cắt, nêu 5 Hz là lựa chọn của luận văn.

Kết quả tìm ngày 29/11 (không thấy nguồn nào thử độ nhạy theo tần số cắt của một chỉ tiêu ồn lọc cao qua):

| Nguồn | Cách đánh giá ồn, rung | Mức đã kiểm |
|---|---|---|
| Lee, Kim, Kim, IEEE TCST 2018 [2], trang PDF 8 | Biên độ dao động mô-men tay trên xe thật: < 0.3 N·m, "người lái không thấy khó chịu do rung qua vô-lăng"; không nêu tần số cắt, không phải phép đo ngưỡng cảm nhận | đọc trong `References/` |
| Lee và cộng sự, Control Eng. Practice 106, 2021 [7], trang PDF 9 | Chỉnh PID + bộ quan sát nhiễu, LQG sao cho dao động tần số cao không vượt một mức (< 0.2 N·m); nhiễu cảm biến được xử lý bằng tiêu chí định hình vòng (độ lợi nhỏ ở tần số cao) | đọc trong `References/` |
| Åström và Hägglund, PID Controllers [19], tr. 257 | Đo mức hoạt động của tín hiệu điều khiển bằng phương sai $\sigma_u^2$ (hàm mục tiêu $(1-w)\sigma_e^2+w\sigma_u^2$); không có tần số cắt | đọc trong `References/` |
| Giacomin và cộng sự, trọng số tần số $W_s$ cho rung xoay vô-lăng, 3-315 Hz | Trọng số theo gia tốc rung; không thấy ngưỡng cảm nhận | CHỈ qua tóm tắt tìm kiếm, máy chủ không mở được; không trích dẫn khi chưa đọc |
| Một số bằng sáng chế EPS | Lọc cao qua (ví dụ 3 Hz) để tách thành phần trên dải đánh lái | CHỈ qua tóm tắt tìm kiếm |

Chưa kiểm được: định nghĩa tổng biến thiên (TV) của Skogestad 2003 (trang tải bị từ chối quyền truy cập, không thử đường vòng); bài SAE của Kurishige và SAE 2000-01-0176 (trả phí).

### 5.3. Phân khúc xe để lấy min, max (mục 3.1) — CHƯA CHỐT

Chọn phân khúc chứa xe tham chiếu của luận văn ($m$ = 1573 kg, chiều dài cơ sở $l_f+l_r$ = 2.68 m). Đề xuất: sedan, cỡ cụ thể (C hay D) quyết khi tìm nguồn, theo phân khúc nào chứa hai số trên.

### 5.4. Mô-men quán tính $I_z$ và vị trí trọng tâm $l_f$, $l_r$ (mục 3.2) — CHƯA CHỐT

Đổi sang xe khác trong phân khúc thì không chỉ khối lượng $m$ đổi. $l_f$, $l_r$ là khoảng cách từ trọng tâm tới cầu trước, cầu sau (tổng là chiều dài cơ sở); chúng quyết định tải lên cầu trước, $F_{zf}=mg\,l_r/(l_f+l_r)$, nên ảnh hưởng lực lốp trước và mô-men phản lực lên vô-lăng. $I_z$ là mô-men quán tính quanh trục đứng (xe khó xoay đầu tới mức nào), ảnh hưởng đáp ứng khi lái nhanh. Bảng thông số xe công khai thường có khối lượng và chiều dài cơ sở, đôi khi có phân bố tải trước sau, hầu như không có $I_z$.
- **$l_f$, $l_r$ (đề xuất):** lấy chiều dài cơ sở của từng xe; tỉ lệ trước sau lấy theo công bố nếu có, nếu không giữ tỉ lệ danh định $l_f/(l_f+l_r)$ = 0.41.
- **$I_z$, cách A (đề xuất):** $I_z = I_{z,dđ}\cdot (m\,l_f l_r)/(m\,l_f l_r)_{dđ}$ (đổi theo khối lượng và kích thước; ở xe danh định đúng 2873 kg·m²). Xấp xỉ $I_z\approx m\,l_f l_r$ cũng là giả định đã dùng cho Golf ở mục 5.1.3; cần tìm nguồn khi tìm khoảng.
- **$I_z$, cách B:** chỉ đổi tỉ lệ với $m$ (như bản 1), bỏ qua kích thước xe.

### 5.5. Tổ hợp "xe nhỏ nhất", "xe lớn nhất" (mục 3.3) — CHƯA CHỐT

Đề xuất: có. Mỗi tổ hợp lấy mọi đại lượng của cùng một xe.

### 5.6. Máy chạy K3 — CHƯA CHỐT

Laptop (chỉ ổ C, bộ đệm `C:\sim_cache\robust`) hay PC.

### 5.7. Mốc của nhóm Lee cho dao động mô-men tay (mục 2.2) — CHƯA CHỐT

Có dùng mức 0.2-0.3 N·m của [7], [2] làm mốc tham khảo cho phần nhanh của $T_s$ không. Được: trả lời Q-B bằng N·m ở đúng đại lượng người lái chạm vào. Cần: tính phần nhanh của $T_s$ ở 1 ms, tức xuất thêm 28 ca (khoảng 30-35 phút máy, cùng mô hình và seed). Giới hạn phải ghi: đó là mức các tác giả dùng, không phải ngưỡng cảm nhận đo bằng thí nghiệm; họ không nêu đo biên độ đỉnh hay hiệu dụng, cũng không nêu dải tần. Không dùng thì Q-B chỉ báo chênh lệch $S$ và ghi chưa có ngưỡng.

Ghi chú cho khung THESIS (không sửa hộ): cập nhật `KeHoach_GopY_2811.md` và `Tracking/CLAUDE.md` rằng K2, K3 gộp vào khung ROBUST, không mở khung METRIC.

## Nhật ký thay đổi

- 2026-11-29: Lượt 13: chốt 5.1 (cùng dấu 5 seed) và 5.2 (cách B); thêm 5.7.
- 2026-11-29: bản 1 (Lượt 7).
- 2026-11-29: bản 2 (Lượt 11) theo người dùng: K2 đặt câu hỏi cảm nhận làm trọng tâm và đánh giá cả bám lẫn ồn, không mô phỏng lại; K3 lấy khoảng theo min, max trong phân khúc xe hoặc giữa các bộ thông số công bố, không một mức chung, không đổi $t_0$, $e_c$; bỏ hạ tầng chạy lại H1-H3, mức nhiễu cảm biến và cách gộp $R$.
