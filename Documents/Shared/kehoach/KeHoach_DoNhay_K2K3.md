# Kế hoạch gói K2 + K3: chênh lệch có cảm nhận được không, và độ nhạy theo thông số xe (khung ROBUST)

Bản 2, viết 2026-11-29 (khung ROBUST, Lượt 11), thay toàn bộ bản 1 cùng ngày (bản 1 đặt chạy lại quá mức và chưa đặt đúng câu hỏi của thầy). Người dùng chốt gộp K2 (METRIC) và K3 (ROBUST) của `Documents/Thesis/KeHoach_GopY_2811.md` vào một khung, nhật ký `Tracking/historychat_robust.md`. Với K3, file này thay vai trò "bản 2" của `Documents/Shared/KeHoach_DoBenThamSo.txt` (bản 1 giữ nguyên làm lịch sử). Quyết định của người dùng ghi ở mục 5; sửa lần cuối ở Lượt 15. Chưa tìm nguồn, chưa chạy, chưa viết code.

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

**Không có thí nghiệm mới** (chỉ xuất lại 28 ca ở 1 ms, mục 2.2). Dữ liệu có sẵn đủ cho 3 bộ × 3 kịch bản × 5 seed: bảng chỉ tiêu `Result/Controllers/<Ctrl>/Cases_ssw/<Ctrl>_metrics_s9999x.csv` (tính ở 1 ms) và tín hiệu 10 ms `<Ctrl>_<CASE>_sig_s9999x.csv`. Đã kiểm (Lượt 8): $E_{RMS}$ tính lại từ tín hiệu 10 ms lệch không quá 0.1 % so với 1 ms; $S$ tính lại từ 10 ms lệch 1-7 % ở 5 Hz nên KHÔNG dùng 10 ms để tính $S$; $S$ toàn kịch bản lấy thẳng từ bảng chỉ tiêu.

### 2.1. Thước đo cảm nhận cho sai số bám

- Mọi chênh lệch giữa hai bộ báo bằng **N·m tuyệt đối** và bằng **% của mô-men lái mục tiêu tại chính đoạn đó**, rồi đặt cạnh JND của [26] nội suy theo mức mô-men: 1 N·m 14.8 % (chiều kim đồng hồ) và 18 % (ngược chiều), 5 N·m 10.2 % và 12.7 % (đã kiểm trong PDF, Lượt 9). Xếp loại: **dưới ngưỡng** (nhỏ hơn cận dưới của dải), **trong dải**, **vượt ngưỡng**.
- Đại lượng so trực tiếp với JND: **sai lệch có dấu $\epsilon_w$ ở các cửa sổ giữ** (mô-men kéo dài, đúng loại kích thích [26] đo). $E_{RMS}$ toàn kịch bản và RMS cửa sổ có đảo chiều lái chỉ là chỉ báo (trung bình theo thời gian, không phải một mức mô-men giữ), ghi rõ như vậy.
- Giới hạn ghi trong bài: [26] đo mô-men tĩnh, người lái không lái, mức 1-5 N·m; ngoài 1-5 N·m không ngoại suy. Mô-men lái mục tiêu của luận văn 1.0-3.4 N·m nằm trong dải đo.

### 2.2. Thước đo cảm nhận cho độ ồn (trả lời Q-B)

- Đánh giá cùng hai trục với bước chọn: mỗi kịch bản (mục 4.4-4.6) báo cả bám và ồn, cùng một bảng chênh lệch.
- Đại lượng người lái cảm nhận là dao động ở vô-lăng, tức phần nhanh của mô-men tay $T_s$ ($\theta_1$ là đầu vào đặt trước nên dao động của cột lái hiện ra ở $T_s$), còn $S$ đo trên mô-men trợ lực $T_a$. Bản lẻ nói rõ quan hệ này. Đại lượng trên $T_s$ cần tín hiệu 1 ms: hiện có 17/45 ca, xuất thêm 28 ca (cùng mô hình, tham số, seed; ghi vào `Result/Compare/MetricSens/sig1ms/`; kiểm mỗi mẫu thứ mười trùng file 10 ms cũ; khoảng 30-35 phút máy).
- Mốc cảm nhận rung ở vô-lăng (tìm 29/11, mục 5.2): chưa thấy ngưỡng cảm nhận đo bằng thí nghiệm tâm lý cho mô-men vô-lăng. **Đã chốt (5.7):** dùng hai mức của nhóm Lee cho dao động mô-men tay (< 0.2 N·m [7]; < 0.3 N·m [2]) làm mốc tham khảo cho phần nhanh của $T_s$ (lọc cao qua 5 Hz): dưới 0.2 là dưới mốc, 0.2-0.3 là trong dải, trên 0.3 là vượt. Không tự đặt thêm ngưỡng. Báo cả RMS và biên độ đỉnh của phần nhanh, xếp loại theo biên độ đỉnh, chỉ trên các cửa sổ giữ cua (5.7). $S$ (trên $T_a$) vẫn báo như cũ, không so với mốc này.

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

### 3.1. Nguyên tắc (chốt 2026-11-29, xem 5.3)

- **Cùng một xe, đổi theo nguyên nhân.** Mỗi biến thể là một chuyện xảy ra khi dùng xe; mọi đại lượng mà chuyện đó chạm tới đổi cùng lúc theo công thức vật lý, không đổi từng đại lượng rời.
- **Giữ nguyên:** ba bộ điều khiển (Bảng 4.2), bảng mô-men lái mục tiêu, bảng $T_{a,max}$ (dù xe chở nặng hơn), cảm biến, kịch bản, seed.
- **Khoảng có nguồn, mỗi đại lượng một khoảng**, không một mức phần trăm chung. Nguyên nhân nào không tìm được nguồn thì bỏ, ghi là giới hạn.
- **Không đổi $t_0$, $e_c$** (người dùng chốt). Lý do ghi trong luận văn: hai số này luận văn tự chọn khi không có số đo (mục 3.1.2) nên không có khoảng có nguồn để thử; vẫn nêu ở hạn chế (6.2). Không viết lý do "vì có thể đổi thứ tự các bộ".
- **"Xe khác" không chạy**, ghi là hạn chế: luận văn chỉnh bản đồ, bảng mục tiêu và tham số PID cho từng xe (mục 3.5.3).
- Mọi giá trị điền vào bảng 3.2 và người dùng duyệt TRƯỚC khi chạy.

### 3.2. Biến thể và nguồn cần tìm (chưa tìm)

| Biến thể | Nguyên nhân | Đại lượng đổi | Cách suy ra | Cần nguồn cho |
|---|---|---|---|---|
| `load_full` | Chở đầy tải | $m$, $l_f$, $l_r$, $I_z$, $C_{\alpha f}$, $C_r$ | Công thức dưới bảng | tải trọng cho phép (toàn tải trừ không tải) của sedan cùng cỡ; vị trí người và hành lý; công thức và hệ số độ cứng theo tải đứng ([18] hoặc tương đương) |
| `tire_soft`, `tire_stiff` | Áp suất, mòn, thay lốp | $C_{\alpha f}$, $C_r$ | Nhân hệ số ở hai đầu khoảng | khoảng độ cứng góc trượt |
| `col_lo`, `col_hi` | Nhiệt độ, lão hóa cột lái | $T_f$ (thêm $C_{col}$ chỉ khi có nguồn) | Hai đầu khoảng | ma sát đo theo nhiệt độ, thời gian sử dụng |
| `worst` | Tổ hợp xấu | `load_full` + `tire_soft` + `col_hi` | Áp lần lượt tải rồi hệ số lốp | không |

Chở tải, với khối lượng thêm $\Delta m$ đặt cách cầu trước $x_p$, chiều dài cơ sở $L=l_f+l_r$ không đổi (nhiều vị trí đặt tải thì cộng dồn; xem khối lượng thêm là chất điểm trên trục dọc, bỏ độ lệch ngang):

[ m'=m+\Delta m,\qquad l_f'=\frac{m\,l_f+\Delta m\,x_p}{m'},\qquad l_r'=L-l_f' ]

[ I_z'=I_z+m\,(l_f'-l_f)^2+\Delta m\,(x_p-l_f')^2 ]

[ C_{\alpha}'=C_{\alpha}\,\frac{K(F_z')}{K(F_z)} ]

$K(F_z)$ là độ cứng góc trượt theo tải đứng của một lốp theo công thức tìm được, áp riêng cho cầu trước và cầu sau; dùng tỉ số nên xe danh định giữ đúng giá trị Bảng 3.2.

Không đổi: $K$, $n_{st}$, $C$, $E$, $c$, $g$, $t_0$, $e_c$, $J_{col}$, `motor_wm`.

### 3.3. Chạy

- 6 biến thể × 3 bộ × 3 kịch bản. Xe danh định đã có số (`Cases_ssw`), chỉ chạy lại để kiểm.
- Bảng biến thể ghi một chỗ trong `robust_variants_v2.m` (không sửa `robust_variants.m` để tái lập được bản 1). Trình tự mỗi (biến thể, bộ): `load_<ctrl>` → gán biến → `load_derived` → `run_cases` (chỉ tiêu, 10 ms) → `export_ssw_signals` cùng thư mục ra (tín hiệu 1 ms cho phần nhanh của $T_s$) → `Simulink.sdi.clear`. Bẫy đã biết ở mục 3 của `KeHoach_DoBenThamSo.txt`.
- Seed: mọi biến thể chạy seed 99999 (cùng chuỗi nhiễu, nên khác biệt so với danh định là do thông số). Số seed chạy thêm: chưa chốt (5.8).
- Kiểm: R0 giá trị biến đúng bảng 3.2 và công thức (lệch < 1e-12), biến ngoài biến thể đúng danh định; R1 xe danh định trùng `Cases_ssw` s99999; R2 mỗi biến thể khác danh định; R3 đủ kịch bản và cửa sổ.
- Ước lượng ở seed 99999: 21 lượt (biến thể, bộ), mỗi lượt chạy hai lần, khoảng 2-2.5 giờ một tiến trình. Máy: tính sau (5.6).

### 3.4. Kết luận cần viết

Đọc bằng cùng thước của K2: (1) thứ hạng ba bộ có giữ ở mọi biến thể không, ở đâu đổi; (2) thay đổi của từng bộ so với xe danh định có vượt ngưỡng cảm nhận không (ví dụ Map lệch thêm bao nhiêu N·m khi chở đầy tải); (3) sai lệch giữ cua và dao động mô-men tay của PID, MapPID có còn dưới mốc không; (4) khi chở nặng, trợ lực có chạm giới hạn $T_{a,max}$ nhiều hơn không. Báo mọi kết quả, kể cả khi MapPID kém hơn.

### 3.5. Đầu ra K3

- `Result/Compare/Robust_v2/`: `Robust2_ranges.csv` (biến thể, đại lượng, giá trị, tài liệu nguồn), chỉ tiêu và tín hiệu từng biến thể, `Robust2_summary.csv/.txt`, R0-R3, một hình (thay đổi của ba bộ theo biến thể, đặt cạnh ngưỡng cảm nhận).
- `KeHoach_DoBenThamSo.txt`: thêm một dòng đầu trỏ sang file này.
- `cho_gop/K3_donhay.txt`: mục 4.8 mới khoảng 2 trang (bảng nguyên nhân, giá trị và nguồn; một hình; kết luận), câu đề xuất cho 1.5, 6.1, 6.2 (hạn chế thứ ba; hạn chế thứ tư giữ câu về $t_0$, $e_c$; thêm hạn chế "chưa chạy xe khác").

## 4. Lịch

| Ngày | K2 | K3 |
|---|---|---|
| CN 29/11 | Chốt kế hoạch | Chốt kế hoạch |
| T2 30/11 | Xuất 28 ca 1 ms; viết `metric_perception`, bảng chênh lệch và ngưỡng | Tìm nguồn, điền bảng 3.2; **người dùng duyệt giá trị tối 30/11** |
| T3 01/12 | Phần độ nhạy lựa chọn; viết bản lẻ | `robust_variants_v2.m`, R0, chạy seed 99999, R1-R3 |
| T4 02/12 | **Nộp `K2_phuongphap.txt` tối** | Chạy thêm seed (theo 5.8); bảng, hình |
| T5 03/12 | | **Nộp `K3_donhay.txt` trưa** |

Rủi ro: tìm nguồn cho công thức độ cứng theo tải và ma sát theo nhiệt độ lâu. Cách giảm: tới trưa 01/12 nguyên nhân nào chưa có nguồn thì bỏ, ghi là giới hạn. Máy phải chốt trước sáng 30/11 vì xuất 28 ca cần máy.

## 5. Quyết định

### 5.1. Quy tắc "chênh lệch là thật" (mục 2.3) — ĐÃ CHỐT 2026-11-29: cùng dấu ở cả 5 seed

Mỗi seed là một chuỗi nhiễu cảm biến; ba bộ chạy cùng chuỗi ở mỗi seed nên hiệu của hai bộ tính riêng cho từng seed. **Khác** khi cả 5 hiệu cùng dấu, **ngang** khi dấu đổi giữa các seed. Minh họa bằng Bảng 4.6 ($E_{RMS}$, MapPID so với PID): STEADY từ −0.55 đến +0.52 % → ngang; SLIP từ −5.39 đến −3.84 % → khác; WEAVE từ +9.46 đến +12.11 % → khác. Quy tắc chỉ trả lời "chênh có do may rủi của nhiễu không"; "chênh có đủ lớn không" do thước cảm nhận (2.1, 2.2) trả lời, nên không thêm ngưỡng phần trăm tự đặt khi đánh giá.

### 5.2. Tần số cắt của độ ồn $S$ — ĐÃ CHỐT 2026-11-29: bỏ phép thử

Người dùng: tìm xem người ta đánh giá thế nào; không có thì bỏ phép thử, nêu 5 Hz là lựa chọn của luận văn. Kết quả tìm (không thấy nguồn nào thử độ nhạy theo tần số cắt của một chỉ tiêu ồn lọc cao qua):

| Nguồn | Cách đánh giá ồn, rung | Mức đã kiểm |
|---|---|---|
| Lee, Kim, Kim, IEEE TCST 2018 [2], trang PDF 8 | Biên độ dao động mô-men tay trên xe thật: < 0.3 N·m, "người lái không thấy khó chịu do rung qua vô-lăng"; không nêu tần số cắt, không phải phép đo ngưỡng cảm nhận | đọc trong `References/` |
| Lee và cộng sự, Control Eng. Practice 106, 2021 [7], trang PDF 9 | Chỉnh PID + bộ quan sát nhiễu, LQG sao cho dao động tần số cao không vượt một mức (< 0.2 N·m); nhiễu cảm biến xử lý bằng tiêu chí định hình vòng | đọc trong `References/` |
| Åström và Hägglund, PID Controllers [19], tr. 257 | Phương sai $\sigma_u^2$ của tín hiệu điều khiển trong hàm mục tiêu $(1-w)\sigma_e^2+w\sigma_u^2$; không có tần số cắt | đọc trong `References/` |
| Giacomin và cộng sự, trọng số tần số cho rung xoay vô-lăng, 3-315 Hz | Trọng số theo gia tốc rung; không thấy ngưỡng cảm nhận | CHỈ qua tóm tắt tìm kiếm, máy chủ không mở được; không trích dẫn khi chưa đọc |
| Một số bằng sáng chế EPS | Lọc cao qua (ví dụ 3 Hz) để tách thành phần trên dải đánh lái | CHỈ qua tóm tắt tìm kiếm |

Chưa kiểm được: định nghĩa tổng biến thiên (TV) của Skogestad 2003 (trang tải bị từ chối quyền truy cập, không thử đường vòng); bài SAE của Kurishige và SAE 2000-01-0176 (trả phí).

### 5.3. Cách lấy biến thể cho K3 (gồm cả điểm 4 và 5 cũ) — ĐÃ CHỐT 2026-11-29: theo nguyên nhân trên cùng một xe

Người dùng nhận xét: đổi xe thì thông số đổi theo bộ, không đổi từng đại lượng một, nên cách min, max từng đại lượng không ổn. Không chọn cách "mỗi biến thể là một xe thật" vì (i) $I_z$, độ cứng lốp, thông số cột lái, $e_c$, $t_0$ không công bố theo mẫu xe nên vẫn phải ước lượng; (ii) luận văn chỉnh bộ điều khiển cho từng xe và $T_{a,max}$ tính từ thông số xe, chạy xe khác mà không chỉnh lại là thử điều luận văn không nhận; (iii) không tách được nguyên nhân. Điểm 4 ($I_z$, $l_f$, $l_r$) được giải quyết bằng cơ học đặt tải (3.2); điểm 5 (tổ hợp) là biến thể `worst`. Phân khúc sedan cùng cỡ chỉ còn dùng để lấy tải trọng cho phép.

Kiểm được trong mã: `load_derived.m` tính lại $F_{zf}$, $F_{zr}$ theo $m$, $l_f$, $l_r$, nhưng $C_{\alpha f}$, $C_r$ là hằng số, nên đổi tải phải đổi độ cứng lốp theo công thức; `make_ta_max.m` tính $T_{a,max}$ từ thông số xe, phải giữ bảng danh định.

### 5.6. Máy chạy — TÍNH SAU

Laptop (chỉ ổ C, bộ đệm `C:\sim_cache\robust`) hay PC. Cần trước khi xuất 28 ca và trước khi chạy K3.

### 5.7. Mốc của nhóm Lee cho dao động mô-men tay (mục 2.2) — ĐÃ CHỐT 2026-11-29

Dùng mức 0.2 N·m [7] và 0.3 N·m [2] làm mốc tham khảo cho phần nhanh của $T_s$; xuất thêm 28 ca 1 ms. Vì [2], [7] không nói cách đo biên độ: báo cả RMS và biên độ đỉnh của phần nhanh, **xếp loại theo biên độ đỉnh** (chặt hơn), **chỉ trên các cửa sổ giữ cua** (ngoài cửa sổ giữ, phần lọc cao qua lẫn phản ứng với lệnh lái nhanh); kịch bản không có cửa sổ giữ thì báo số, không xếp loại. Giới hạn phải ghi trong bài: đó là mức các tác giả dùng, không phải ngưỡng cảm nhận đo bằng thí nghiệm; họ không nêu đo đỉnh hay hiệu dụng, cũng không nêu dải tần.

### 5.8. Số seed cho K3 — CHƯA CHỐT

Quy tắc 5.1 chỉ gọi hai bộ là khác khi cùng dấu ở cả 5 seed, nên biến thể chỉ chạy seed 99999 thì không kết luận được "khác". Hai cách:
- **A (đề xuất):** chạy đủ 5 seed cho cả 6 biến thể: 90 lượt (biến thể, bộ), khoảng 10 giờ một tiến trình nếu mỗi lượt chạy hai lần (khoảng 5 giờ nếu bộ chạy riêng của khung ghi chỉ tiêu và 1 ms trong một lần), chạy qua đêm 01/12.
- **B:** seed 99999 cho mọi biến thể; chỉ biến thể làm thứ hạng đổi hoặc chênh sát ranh giới xếp loại cảm nhận mới chạy đủ 5 seed; biến thể còn lại chỉ báo chênh lệch, không gọi "khác".

Ghi chú cho khung THESIS (không sửa hộ): cập nhật `KeHoach_GopY_2811.md` và `Tracking/CLAUDE.md` rằng K2, K3 gộp vào khung ROBUST, không mở khung METRIC.

## Nhật ký thay đổi

- 2026-11-29: bản 1 (Lượt 7).
- 2026-11-29: bản 2 (Lượt 11): K2 đặt câu hỏi cảm nhận làm trọng tâm, đánh giá cả bám lẫn ồn, không mô phỏng lại; K3 khoảng có nguồn, không một mức chung, không đổi $t_0$, $e_c$.
- 2026-11-29: Lượt 13: chốt 5.1 và 5.2; thêm 5.7.
- 2026-11-29: Lượt 14: chốt 5.7; đề xuất cách lấy biến thể theo nguyên nhân.
- 2026-11-29: Lượt 15: chốt 5.3 (theo nguyên nhân, gộp điểm 4, 5) và cách đo ở 5.7; viết lại mục 3 và 4; máy tính sau; thêm 5.8.
