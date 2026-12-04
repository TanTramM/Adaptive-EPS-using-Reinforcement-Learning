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

**Trạng thái K2 (02/12/2026 23:03): xong.** Không xuất thêm: 45 tệp 1 ms của lượt xe danh định K3 (`Result/Compare/Robust_v2/nom/sig1ms/`, cùng mô hình, tham số, seed) trùng tệp 10 ms của Cases_ssw ở mọi mẫu thứ mười, trùng 17 tệp Cases_ssw_1ms, và tính lại $E_{RMS}$, $S$ trùng bảng chỉ tiêu (lệch tương đối < 4e-15; `Result/Compare/MetricSens/K2_sig1ms_check.txt`). Không ghi bản sao vào `MetricSens/sig1ms/` (khoảng 430 MB). `Model/shared/Sim/script/metric_perception.m` sinh `K2_perception.csv`, `K2_noise.csv`, `K2_choices.csv`, `K2_summary.txt`, `K2_perception.png` (MATLAB, không dùng `tools/make_fig_metric_perception.py`). Lựa chọn mặc định tái lập đúng ba thiết kế của Bảng 4.2. Bản lẻ `Result/Compare/Robust_v2/banle/K2_phuongphap.txt` (mục 4.3 mới với 4.3.1-4.3.3, phần thêm cho 4.7, Bảng 4.7, Hình 4.6) và `banle/K2_cau_de_xuat.txt` (đoạn cho 4.2.5, câu sửa 4.6, 4.7, kết luận chương, 6.1; ghi chú đánh số). Đặt trong `Robust_v2/banle/` theo lệnh người dùng, không phải `draft/v3/cho_gop/`.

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

### 5.6. Máy chạy — ĐÃ CHỐT 02/12/2026 00:06: PC, TEMP `D:/sim_tmp/robust2`, bộ đệm `D:/sim_cache/robust2`

Laptop (chỉ ổ C, bộ đệm `C:\sim_cache\robust`) hay PC. Cần trước khi xuất 28 ca và trước khi chạy K3.

### 5.7. Mốc của nhóm Lee cho dao động mô-men tay (mục 2.2) — ĐÃ CHỐT 2026-11-29

Dùng mức 0.2 N·m [7] và 0.3 N·m [2] làm mốc tham khảo cho phần nhanh của $T_s$; xuất thêm 28 ca 1 ms. Vì [2], [7] không nói cách đo biên độ: báo cả RMS và biên độ đỉnh của phần nhanh, **xếp loại theo biên độ đỉnh** (chặt hơn), **chỉ trên các cửa sổ giữ cua** (ngoài cửa sổ giữ, phần lọc cao qua lẫn phản ứng với lệnh lái nhanh); kịch bản không có cửa sổ giữ thì báo số, không xếp loại. Giới hạn phải ghi trong bài: đó là mức các tác giả dùng, không phải ngưỡng cảm nhận đo bằng thí nghiệm; họ không nêu đo đỉnh hay hiệu dụng, cũng không nêu dải tần.

### 5.9. Bảng giá trị K3 (K3-1, 02/12/2026 00:10) — ĐÃ DUYỆT 02/12/2026 00:14

Bản nháp: `Result/Compare/Robust_v2/Robust2_ranges.csv`. Nguồn đã đọc tại bản gốc: Pacejka, Tyre and Vehicle Dynamics, Eq. (4.E25) tr. 187 và Bảng A3.1 tr. 629 (lốp 205/60R15, 2.2 bar, $F_{z0}=4000$ N, $p_{Ky2}=2.130$, $p_{Ky4}=2$) cho độ cứng góc trượt theo tải đứng; FMVSS 138 S4.2(a) (đèn cảnh báo ở mức thiếu 25 % áp suất khuyến nghị); Schmeitz, Besselink và cộng sự 2005 (dạng công thức có áp suất, tr. 15 bản TU/e; đo 2.0-2.8 bar, dùng được trong khoảng 1 bar), bài này không cho số $p_{py1}$, $p_{py2}$. Chưa đọc được tại bản gốc: Quy định EU 1230/2012 (75 kg mỗi người đặt tại điểm R; legislation.gov.uk và EUR-Lex trả trang rỗng). Không có nguồn: ma sát cột lái theo nhiệt độ, lão hóa (chỉ có bằng sáng chế, diễn đàn) nên bỏ `col_lo`, `col_hi`, ghi giới hạn. Vị trí hàng ghế là giả định của luận văn. Hệ số áp suất chỉ có trong tệp lốp ví dụ của Simscape (245/60R16, không ghi nguồn đo); với hệ số đó, lốp thiếu 25 % áp suất lại CỨNG hơn khoảng 14-15 %.

Quyết định K3-2 (02/12/2026 00:14): người dùng duyệt `load_full` với số trong `Robust2_ranges.csv` (5 người x 75 kg, hàng trước x = 1.10 m, hàng sau x = 2.00 m là giả định của luận văn, không hành lý); người dùng tự kiểm điểm 2.6.2 của EU 1230/2012 tại bản gốc. Bỏ `tire_soft`, `tire_stiff` (hệ số áp suất không có nguồn đo), `col_lo`, `col_hi` (không có nguồn), `worst` (trùng `load_full`); ghi ba điều này là giới hạn. Số lượt chạy: 1 biến thể x 3 bộ x 5 seed, cộng xe danh định để kiểm R1.

Trạng thái K3 (02/12/2026 01:42): K3-0 đến K3-7 xong. Bản lẻ `Result/Compare/Robust_v2/banle/K3_donhay.txt` (mục 4.8, số tạm: phương trình (4.13)-(4.16), Bảng 4.7, 4.8, Hình 4.6; tài liệu mới đánh [MỚI]) và câu đề xuất cho 1.6.2, 6.1, 6.2 ở `banle/K3_cau_de_xuat.txt`. Còn treo: người dùng kiểm EU 1230/2012 điểm 2.6.2 tại bản gốc; commit khi người dùng bảo; khung THESIS ghép vào ch4.

### 5.8. Số seed cho K3 — ĐÃ CHỐT 02/12/2026 00:06: cách A, đủ 5 seed 99995-99999 cho mọi biến thể

Quy tắc 5.1 chỉ gọi hai bộ là khác khi cùng dấu ở cả 5 seed, nên biến thể chỉ chạy seed 99999 thì không kết luận được "khác". Hai cách:
- **A (đề xuất):** chạy đủ 5 seed cho cả 6 biến thể: 90 lượt (biến thể, bộ), khoảng 10 giờ một tiến trình nếu mỗi lượt chạy hai lần (khoảng 5 giờ nếu bộ chạy riêng của khung ghi chỉ tiêu và 1 ms trong một lần), chạy qua đêm 01/12.
- **B:** seed 99999 cho mọi biến thể; chỉ biến thể làm thứ hạng đổi hoặc chênh sát ranh giới xếp loại cảm nhận mới chạy đủ 5 seed; biến thể còn lại chỉ báo chênh lệch, không gọi "khác".

Ghi chú cho khung THESIS (không sửa hộ): cập nhật `KeHoach_GopY_2811.md` và `Tracking/CLAUDE.md` rằng K2, K3 gộp vào khung ROBUST, không mở khung METRIC.

## 6. Kế hoạch chạy K3 (bản chạy; khung COMMON viết 01/12/2026, khung ROBUST thực hiện)

Mục này thay mục 4 (lịch cũ đã trễ) cho phần K3 và sửa các chỗ cũ của mục 1, 3. Mọi điều đã chốt ở mục 3 và 5 giữ nguyên. Hai quyết định còn treo có đề xuất ở 6.1; người dùng chốt khi mở khung.

### 6.0. Sửa chỗ cũ

- Bản lẻ KHÔNG ghi vào `Documents/Thesis/draft/` (quy tắc mỗi thư mục chương đúng bốn file; `draft/v3/cho_gop/` không còn). Ghi vào `Result/Compare/Robust_v2/banle/K3_donhay.txt`, đúng cú pháp `ch*.txt` (đầu `tools/txt2docx.py`), số mục, hình, bảng đánh tạm 4.8.x. Khung THESIS ghép vào `draft/ch4/ch4.txt`.
- `Documents/Shared/KeHoach_DoBenThamSo.txt` đã xóa (bản cũ: `git show 35914ef:Documents/Shared/KeHoach_DoBenThamSo.txt`, mục 3 có các bẫy khi đổi biến); không ghi dòng trỏ vào file đó nữa.
- Mã v1 (`robust_variants.m`, `run_robust_cases.m`, `summarize_robust.m`, `plot_robust.m`) giữ nguyên để tái lập bản 1; mã mới đặt tên `robust2_*.m` trong `Model/shared/Sim/script/`, có thể chép khung từ mã v1.
- Kết quả: `Result/Compare/Robust_v2/<biến thể>/` (không ghi vào `Result/Compare/Robust/`).

### 6.1. Hai quyết định còn treo (đề xuất, người dùng chốt)

- **5.6 Máy: đề xuất PC** (i7-13700F, ổ D cho TEMP và bộ đệm: `D:\sim_tmp\robust2`, `D:\sim_cache\robust2`; ổ C chỉ còn vài GB). Ràng buộc: khung VERIFY_P2 đang đo thời gian thực của PIL trên cùng PC; khi K3 chạy nhiều tiến trình MATLAB thì phép đo đó bị nhiễu. Hai khung thống nhất giờ chạy (đề xuất K3 chạy đêm 01/12 sang sáng 02/12, PIL không đo thời gian thực trong giờ đó). Phương án lùi: laptop (bộ đệm `C:\sim_cache\robust2`).
- **5.8 Số seed: đề xuất A (đủ 5 seed 99995-99999 cho mọi biến thể)**, vì quy tắc 5.1 chỉ gọi "khác" khi cùng dấu ở cả 5 seed; chạy B thì phần lớn kết luận chỉ là "chênh", không có kết luận "khác". Chi phí: tối đa 6 biến thể × 3 bộ × 5 seed = 90 lượt (biến thể, bộ), mỗi lượt ba kịch bản; chạy ba tiến trình song song (mỗi tiến trình một bộ điều khiển) thì khoảng 3.5-4.5 giờ. Tín hiệu 1 ms (phần nhanh của $T_s$, mục 2.2): ghi cùng lần chạy nếu được; nếu không đủ giờ thì chỉ seed 99999.

### 6.2. Các bước

| Bước | Việc | Đầu ra | Điều kiện qua bước | Hạn đề xuất |
|---|---|---|---|---|
| K3-0 | Đọc mục 0, 1, 3, 5, 6 của file này; đọc nhật ký ROBUST; chốt 6.1 với người dùng; hẹn giờ máy với khung VERIFY_P2 | dòng chốt ở mục 5 | người dùng trả lời 6.1 | 01/12 trưa |
| K3-1 | Tìm nguồn cho bảng 3.2, mỗi đại lượng một khoảng, đọc tại bản gốc (số trang, phương trình); ứng viên ở `References/`: Pacejka (độ cứng góc trượt theo tải đứng trong Magic Formula), Rajamani, Mehrabi, Lee 2018 (ma sát cột lái), ADAC hoặc auto-data (tải trọng cho phép, khối lượng người) | `Robust2_ranges.csv` (biến thể, đại lượng, danh định, giá trị, nguồn, trang) và bảng tóm tắt trong nhật ký | mỗi giá trị có nguồn đã đọc, hoặc ghi rõ là giả định của luận văn kèm lý do; nguyên nhân nào không có nguồn tới 16:00 thì bỏ, ghi là giới hạn | 01/12 16:00 |
| K3-2 | **Người dùng duyệt bảng giá trị** | dòng "đã duyệt" ở mục 5 | người dùng nói duyệt | 01/12 17:00 |
| K3-3 | Viết `robust2_variants.m` (bảng biến thể, công thức đặt tải ở 3.2), `robust2_run.m` (chạy tiếp được: bỏ qua lượt đã có file; ghi tiến độ), `robust2_check.m` | mã | grep xác nhận `load_map`, `load_pid`, `load_mappid`, `load_ref`, `load_assistlimit` không tính gì từ $m$, $C_\alpha$, $T_f$ (nếu có: dừng, hỏi người dùng) | 01/12 19:00 |
| K3-4 | Kiểm trước khi chạy dài: R0 (biến trong workspace đúng bảng, lệch < 1e-12; biến ngoài biến thể đúng danh định), R1 (xe danh định chạy lại trùng `Result/Controllers/<Ctrl>/Cases_ssw/` seed 99999), chạy thử một biến thể một bộ | `Robust2_R0R1.txt` | R0, R1 đạt | 01/12 20:00 |
| K3-5 | Chạy đủ theo 6.1, ba tiến trình nền; mỗi lần `sim` xong gọi `Simulink.sdi.clear`; theo dõi dung lượng ổ | `Result/Compare/Robust_v2/<biến thể>/` | R2 (mỗi biến thể khác danh định), R3 (đủ kịch bản, cửa sổ, seed); lỗi mô phỏng lẻ thì ghi lại và chạy tiếp | 02/12 sáng |
| K3-6 | Tổng hợp theo 3.4: chênh so với danh định từng seed, quy tắc 5.1, thứ hạng ba bộ, xếp loại cảm nhận theo 2.1 (JND [26]) và 2.2 (mốc 0.2-0.3 N·m), tỉ lệ thời gian chạm $T_{a,max}$; một hình | `Robust2_summary.csv/.txt`, hình `Robust2_*.png` | mọi số trong bản tóm tắt sinh từ csv | 02/12 tối |
| K3-7 | Viết bản lẻ mục 4.8 (khoảng 2 trang: bảng nguyên nhân, giá trị, nguồn; một hình; kết luận cả khi MapPID kém), câu đề xuất cho 1.6.2, 6.1, 6.2; danh sách tài liệu mới ghi [MỚI] | `Result/Compare/Robust_v2/banle/K3_donhay.txt` | văn gọn theo góp ý của thầy (câu ngắn, không lặp); mọi số có trong csv | 03/12 trưa |
| K3-8 | Cập nhật file này (mục 5, nhật ký), `KeHoach_LuanVan.md` (có ngày giờ, mục 7), nhật ký ROBUST; commit chỉ file của khung khi người dùng bảo | | | sau mỗi bước |

### 6.3. Không làm

Không chọn lại bộ điều khiển, không sửa bảng mô-men lái mục tiêu, $T_{a,max}$, model, `.json`, `run_cases.m`; không đổi $t_0$, $e_c$; không chạy "xe khác"; không thêm biến thể ngoài bảng 3.2 đã duyệt. (Riêng "không đổi $t_0$, $e_c$" bỏ cho mục 7, xem 5.10.)

### 5.10. Quét $t_0$, $e_c$ (K3 mở rộng) — ĐÃ CHỐT 04/12/2026 21:35

Người dùng nhận xét K3 chỉ có biến thể chở người thì chưa đủ; cái quan trọng là trail và caster. Chốt: bỏ phần "không đổi $t_0$, $e_c$" của 5.3 (phần còn lại của 5.3 giữ); tải giữ đúng biến thể `load_full` đã chạy, không làm quá tải; $t_0$ và $e_c$ quét ở −50, −25, +25, +50 % quanh danh định, mỗi lần đổi một đại lượng. Kế hoạch ở mục 7.

## 7. K3 mở rộng: quét trail lốp $t_0$ và trail caster $e_c$ (viết 04/12/2026 21:35, CHƯA CHẠY)

### 7.1. Câu hỏi và lý do chọn

Câu hỏi: mỗi bộ điều khiển chịu được cánh tay đòn mô-men tự hồi lệch bao nhiêu so với giá trị đã dùng khi chỉnh, trước khi sai lệch giữ cua vượt ngưỡng đã dùng khi chọn ($e_{rel,max}=10\%$)?

Lý do chọn hai đại lượng (lý lẽ của luận văn, viết trong bản lẻ): khi giữ cua, mô-men phản lực về cột lái xấp xỉ $(t_0+e_c)F_{yf}$ cộng ma sát; bản đồ của Map và bảng mô-men lái mục tiêu cố định nên không biết cánh tay đòn đã đổi, còn khâu tích phân của PID, MapPID có thể kéo sai lệch về 0 cho tới khi động cơ chạm $T_{a,max}$. Lee 2018 [2] tr. 7 xếp pneumatic trail và mechanical trail vào nhóm bất định chính của EPS (cơ sở chọn đại lượng, không có khoảng số). Hai đại lượng không trùng vai: trong Plant $t_0$ co lại theo góc trượt và $\mu$, $e_c=e_{p0}-t_0$ không đổi (`load_derived.m`), nên $t_0$ tác động mạnh ở cua nhẹ trên mặt khô, $e_c$ ở cua mạnh và mặt trơn. Tải (đổi $F_{yf}$) đã có ở `load_full`.

Cách đọc mức ±25, ±50 %: đường độ nhạy và phép thử căng, KHÔNG phải dải thực tế của xe; bản lẻ phải nói rõ điều này. Điểm có căn cứ vật lý chỉ đánh dấu lên đường nếu đọc được nguồn tại bản gốc (7.3, bước K3b-5).

### 7.2. Biến thể

| Tên | Đổi | $t_0$ (m) | $e_c$ (m) | $e_{p0}=e_c+t_0$ (m) |
|---|---|---|---|---|
| nom | (đã chạy) | 0.025 | 0.023 | 0.048 |
| t0_m50 | $t_0$ × 0.50 | 0.0125 | 0.023 | 0.0355 |
| t0_m25 | $t_0$ × 0.75 | 0.01875 | 0.023 | 0.04175 |
| t0_p25 | $t_0$ × 1.25 | 0.03125 | 0.023 | 0.05425 |
| t0_p50 | $t_0$ × 1.50 | 0.0375 | 0.023 | 0.0605 |
| ec_m50 | $e_c$ × 0.50 | 0.025 | 0.0115 | 0.0365 |
| ec_m25 | $e_c$ × 0.75 | 0.025 | 0.01725 | 0.04225 |
| ec_p25 | $e_c$ × 1.25 | 0.025 | 0.02875 | 0.05375 |
| ec_p50 | $e_c$ × 1.50 | 0.025 | 0.0345 | 0.0595 |
| load_full | (đã chạy, giữ nguyên) | 0.025 | 0.023 | 0.048 |

Gán trong base workspace: `t_0` và `e_p0` (biến `e_c` do `load_derived` tính lại). Giữ danh định mọi thứ khác: $m$, $l_f$, $l_r$, $I_z$, độ cứng lốp, cột lái, động cơ, bảng $T_{d,ref}$, bảng $T_{a,max}$ (`ref.json`; `make_ta_max.m` có dùng $t_0$ nhưng chỉ chạy khi dựng bảng, không chạy lại), bảng và tham số của ba bộ điều khiển.

### 7.3. Các bước

| Bước | Việc | Đầu ra | Điều kiện qua bước |
|---|---|---|---|
| K3b-0 | Người dùng chốt (5.10) | dòng chốt ở 5.10 | xong 04/12 21:35 |
| K3b-1 | Thêm tám biến thể vào `robust2_variants.m` (danh sách mặc định vẫn trả `nom`, `load_full` để không đổi lượt K3 cũ; thêm `robust2_variants('sweep')` trả tám tên); grep lại các `load_*.m` của PRSM và ba bộ: chỉ `load_derived` dùng $t_0$, $e_{p0}$ | mã | grep đúng như trên (nếu có nơi khác tính từ $t_0$, $e_{p0}$ thì dừng, hỏi người dùng) |
| K3b-2 | R0: với từng biến thể, biến trong workspace đúng bảng 7.2 (lệch < 1e-12), `e_c` sau `load_derived` đúng cột $e_c$, mọi biến khác trùng danh định; R1 nhắc lại: chạy `nom` seed 99999 cho Map, chỉ tiêu trùng `Robust_v2/nom` (lệch 0); chạy thử `ec_p50` seed 99999 một bộ | `Robust2_sweep_R0.txt` | R0, R1 đạt |
| K3b-3 | Chạy 8 biến thể × 3 bộ × 5 seed 99995-99999 (theo 5.8) = 120 lượt, mỗi lượt STEADY, SLIP, WEAVE và tín hiệu 1 ms; ba tiến trình nền trên PC (mỗi tiến trình một bộ), TEMP và bộ đệm ổ D như 5.6; `Simulink.sdi.clear` sau mỗi lần `sim`; seed 99999 chạy trước cho mọi biến thể | `Result/Compare/Robust_v2/<biến thể>/` (khoảng 0.5 GB mỗi biến thể, tổng khoảng 4 GB; nằm trong repo trên ổ C, còn khoảng 140 GB) | R2 (mỗi biến thể khác `nom`), R3 (đủ kịch bản, cửa sổ, seed); lỗi mô phỏng lẻ ghi lại và chạy tiếp. Ước khoảng 4-5 giờ máy |
| K3b-4 | Tổng hợp bằng mã `robust2_summarize` mở rộng (giữ nguyên đầu ra K3 cũ cho `load_full`): cho mỗi biến thể cùng các số như K3 (ε_w ở 18 cửa sổ giữ, $E_{RMS}$ ba kịch bản, quy tắc 5.1, thứ hạng, xếp loại JND [26], phần nhanh $T_s$, tỉ lệ thời gian ở $T_{a,max}$); thêm bảng độ nhạy và một hình | `Robust2_sweep.csv`, `Robust2_sweep_summary.txt`, `Robust2_sweep.png` | mọi số sinh từ csv |
| K3b-5 | (song song với K3b-3) Tìm nguồn để đánh dấu điểm vật lý: công thức trail khí nén theo vết tiếp xúc ở mô hình chổi (Pacejka, chương 3, cần số trang, phương trình) cho $t_0$ theo tải và áp suất; dung sai góc caster của hãng hoặc sách cho $e_c$ | thêm dòng vào `Robust2_ranges.csv` | đọc tại bản gốc; không có thì không đánh dấu, ghi giới hạn |
| K3b-6 | Viết thêm vào bản lẻ `banle/K3_donhay.txt` (mục 4.8): đoạn lý do chọn, bảng 7.2 rút gọn, hình, kết luận cả khi MapPID kém; cập nhật `banle/K3_cau_de_xuat.txt` | bản lẻ | mọi số có trong csv; văn gọn, không chẻ câu vụn |
| K3b-7 | Cập nhật file này (mục 5, 7, nhật ký), `KeHoach_LuanVan.md` mục 7 (ngày giờ), nhật ký ROBUST; commit chỉ khi người dùng bảo | | sau mỗi bước |

Quy tắc đọc kết quả (đặt trước khi chạy):
- Mỗi bộ, mỗi đại lượng, mỗi chiều: mức đầu tiên trong {25, 50 %} mà $|\varepsilon_w|$ lớn nhất trên 18 cửa sổ giữ vượt 10 % ở ít nhất một seed là "biên"; không vượt ở 50 % thì báo "chịu được tới ±50 %". Mức cách nhau 25 % nên biên chỉ đọc theo khoảng (ví dụ "giữa 25 và 50 %"), không nội suy.
  **Sửa 04/12/2026 21:49 (trước khi đọc kết quả quét; chỉ dựa trên số xe danh định đã có):** xe danh định của Map đã vượt 10 % ở 4/18 cửa sổ giữ (STEADY 45 km/h 0.35 g 32.3 %, 65 km/h 0.35 g 10.8 %, 85 km/h 0.38 g 19.2 %, SLIP stair_m0p24 −13.9 %), vì mốc $e_{rel,max}$ chỉ định nghĩa cho cua giữ 0.1-0.3 g trên đường khô. Biên vì vậy đọc trên 8 cửa sổ STEADY có $|a_y|\le 0.25$ g (xe danh định: cả ba bộ dưới 10 %, Map cao nhất 9.4 %); 10 cửa sổ còn lại (0.35-0.38 g và SLIP) báo giá trị lớn nhất theo mức lệch, không xếp biên.
- So hai bộ ở mỗi biến thể theo 5.1 (cùng dấu cả 5 seed); độ lớn chênh lệch đọc bằng JND [26] (2.1) và mốc 0.2/0.3 N·m cho phần nhanh của $T_s$ (5.7), như K3.
- Tỉ lệ thời gian ở $T_{a,max}$ báo kèm, vì đó là chỗ khâu tích phân hết tác dụng.
- Mô phỏng không chạy hết (lỗi bộ giải) ghi là "không chạy xong" kèm thông báo lỗi, không tự diễn giải là mất ổn định.

Hình (một hình, MATLAB): hai cột ($t_0$, $e_c$); hàng (a) $|\varepsilon_w|$ lớn nhất trên 18 cửa sổ giữ theo % lệch, ba bộ, trung bình 5 seed với vạch min-max, đường ngang 10 %; hàng (b) $E_{RMS}$ của ba kịch bản tương đối `nom` theo % lệch. Điểm vật lý của K3b-5 (nếu có nguồn) đánh dấu bằng vạch đứng.

### 7.4. Giới hạn ghi trong bài

- ±25, ±50 % là mức quét, không phải dải đo trên xe; chỉ những điểm có nguồn ở K3b-5 mới gọi là "có thể xảy ra".
- Mỗi lần đổi một đại lượng; $t_0$ thực tế đổi cùng tải và áp suất, $e_c$ đổi cùng góc caster, độ cứng lốp không đổi theo.
- `load_full` giữ $t_0$ danh định (đã chạy, không sửa); độ cứng lốp, ma sát cột lái không quét (không có nguồn khoảng, xem 5.9).

## Nhật ký thay đổi

- 2026-11-29: bản 1 (Lượt 7).
- 2026-11-29: bản 2 (Lượt 11): K2 đặt câu hỏi cảm nhận làm trọng tâm, đánh giá cả bám lẫn ồn, không mô phỏng lại; K3 khoảng có nguồn, không một mức chung, không đổi $t_0$, $e_c$.
- 2026-11-29: Lượt 13: chốt 5.1 và 5.2; thêm 5.7.
- 2026-11-29: Lượt 14: chốt 5.7; đề xuất cách lấy biến thể theo nguyên nhân.
- 2026-11-29: Lượt 15: chốt 5.3 (theo nguyên nhân, gộp điểm 4, 5) và cách đo ở 5.7; viết lại mục 3 và 4; máy tính sau; thêm 5.8.
- 01/12/2026 10:36: khung COMMON thêm mục 6 (kế hoạch chạy K3): sửa đường dẫn cũ, đề xuất cho 5.6 (PC, hẹn giờ với PIL) và 5.8 (A, năm seed), bước K3-0 đến K3-8 kèm hạn.
- 02/12/2026 00:06: khung ROBUST, K3-0: người dùng chốt 5.6 (PC, ổ D) và 5.8 (cách A, 5 seed). Giờ máy lúc bắt đầu K3 là 01/12 23:55, đã quá hạn 16:00 của K3-1; tiếp tục K3-1 ngay.
- 02/12/2026 00:10: khung ROBUST, K3-1: thêm 5.9 (bảng giá trị nháp, nguồn đã đọc và chưa đọc), bỏ biến thể cột lái vì không có nguồn; chờ duyệt.
- 02/12/2026 00:14: khung ROBUST, K3-2: người dùng duyệt bảng; chỉ còn biến thể `load_full`.
- 02/12/2026 00:19: khung ROBUST, K3-3 và R0: viết `robust2_variants.m`, `robust2_run.m`, `robust2_check.m` (Model/shared/Sim/script/); grep xác nhận Ref, AssistLimit, Map, PID, MapPID chỉ đọc bảng, không tính từ m, C_alpha, T_f; R0 PASS (`Result/Compare/Robust_v2/Robust2_R0.txt`). Chạy cả `nom` 5 seed để có tín hiệu 1 ms danh định của cả ba bộ (Cases_ssw_1ms chưa có Map). Đang chạy seed 99999 (nom, load_full) để kiểm R1 và thử một biến thể.
- 02/12/2026 00:39: khung ROBUST, K3-4 đạt: R1 PASS ở seed 99999 (chỉ tiêu `nom` trùng `Cases_ssw` của ba bộ, lệch 0; tín hiệu 1 ms trùng `Cases_ssw_1ms` của PID, MapPID, lệch 0); chạy thử `load_full` seed 99999 ba bộ xong. K3-5: đang chạy seed 99995-99998 (ba tiến trình). Viết `robust2_summarize.m` (K3-6), thêm phép tách E_RMS theo mẫu ở T_a,max hoặc trong 1 s sau đó.
- 02/12/2026 01:40: khung ROBUST, K3-5 xong (30 lượt, 0 lỗi; R1 PASS 15/15, R2 và R3 PASS: `Robust2_R1.txt`, `Robust2_R23.txt`). K3-6 xong: `robust2_summarize.m` sinh `Robust2_case.csv`, `Robust2_case_sum.csv`, `Robust2_rank.csv`, `Robust2_hold.csv`, `Robust2_hold_sum.csv`, `Robust2_fast_case.csv`, `Robust2_summary.txt`, hình `Robust2_load_full.png` (a: ε_w ở 18 cửa sổ giữ với dải JND [26]; b: E_RMS có và không có các mẫu ở T_a,max và 1 s sau). Đỉnh phần nhanh của T_s ở cửa sổ giữ đều dưới 0.02 N·m nên chỉ báo bằng số, không vẽ.
- 02/12/2026 01:42: khung ROBUST, K3-7 xong: bản lẻ `banle/K3_donhay.txt` (khoảng 1580 từ, dựng thử bằng txt2docx không lỗi) và `banle/K3_cau_de_xuat.txt`; mọi số lấy từ `Robust2_case_sum.csv`, `Robust2_rank.csv`, `Robust2_hold.csv`, `Robust2_hold_sum.csv`, `Robust2_fast_case.csv`, `Robust2_R0.txt`.
- 02/12/2026 23:03: khung ROBUST, K2 xong: kiểm 45 tệp 1 ms (PASS, không xuất thêm), `metric_perception.m`, kết quả ở `Result/Compare/MetricSens/`, bản lẻ `banle/K2_phuongphap.txt` và `banle/K2_cau_de_xuat.txt`. Phát hiện: thứ tự của $S$ (trên $T_a$) không chuyển sang phần nhanh của $T_s$ (MapPID cao hơn PID ở STEADY, WEAVE; Map có $S$ nhỏ nhất nhưng phần nhanh của $T_s$ lớn nhất).
- 04/12/2026 21:35: khung ROBUST, Lượt 30: người dùng chốt 5.10 (bỏ "không đổi $t_0$, $e_c$"; tải giữ `load_full`, không quá tải; $t_0$, $e_c$ quét ±25, ±50 %); thêm mục 7 (kế hoạch K3b-0 đến K3b-7, quy tắc đọc kết quả, hình, giới hạn). Chưa chạy.
- 04/12/2026 21:49: khung ROBUST, K3b-1 (thêm tám biến thể vào `robust2_variants.m`, phép kiểm `R0sweep`, `R23sweep` vào `robust2_check.m`; chỉ `load_derived` dùng $t_0$, $e_{p0}$ lúc chạy); sửa quy tắc đọc biên ở 7.3 (lý do ghi tại đó); sửa chỗ ghi nhầm ổ chứa kết quả.
