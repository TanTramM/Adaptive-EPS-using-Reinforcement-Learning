# Nhật ký khung ROBUST (việc A: độ bền của Map, PID, MapPID khi tham số Plant sai lệch)

Khung do người dùng mở 2026-11-12. Kế hoạch: `Documents/Shared/KeHoach_DoBenThamSo.txt` (tự đủ). Chạy song song với khung WEAVE (việc B) trên cùng PC. Chỉ ghi nhật ký, thư mục `Result/Compare/Robust/` và script `Model/shared/Sim/script/{robust_variants,check_robust_variables,run_robust_cases,summarize_robust,plot_robust}.m`. KHÔNG commit cho tới khi người dùng bảo (không dùng sync_repo.sh).

Đã chốt (người dùng theo đề xuất): mức +-20 % chung mọi nhóm; đổi m thì đổi Iz cùng tỉ lệ; BỎ biến thể gộp; 5 seed 99995-99999 cho biến thể sát ngưỡng hòa, làm SAU CÙNG.

---

## TRẠNG THÁI HIỆN TẠI (02/12/2026 00:10, sau Lượt 17)

- Khung này làm K2 và K3; kế hoạch duy nhất `Documents/Shared/kehoach/KeHoach_DoNhay_K2K3.md` (mục 5 = quyết định, mục 6 = kế hoạch chạy K3, bước K3-0 đến K3-8).
- K3-0 xong: PC, TEMP và bộ đệm ổ D (`D:/sim_tmp/robust2`, `D:/sim_cache/robust2`); đủ 5 seed 99995-99999 (5.6, 5.8).
- K3-1 xong (bản nháp): `Result/Compare/Robust_v2/Robust2_ranges.csv`, kế hoạch 5.9. Bỏ biến thể cột lái (không nguồn). Đang chờ K3-2: người dùng duyệt bảng và quyết ba điểm (nguồn tải EU chưa đọc tại gốc, vị trí hàng ghế giả định, biến thể áp suất lốp dựa trên hệ số của tệp ví dụ). Chưa viết mã, chưa chạy. Chưa commit.
- K2: chưa làm phần chạy (xuất 28 ca 1 ms). Hạn K3 bản lẻ trưa 03/12.

---

## BẢN NÉN

Nén lần cuối: Lượt 10.

### Giai đoạn việc A, độ bền với tham số Plant (Lượt 1-5, 2026-11-12 đến 11-13, PC)
- Khung mở 2026-11-12, kế hoạch `Documents/Shared/KeHoach_DoBenThamSo.txt` (bản 1). Quyền ghi lúc đó: nhật ký, `Result/Compare/Robust/`, `Model/shared/Sim/script/{robust_variants,check_robust_variables,run_robust_cases,summarize_robust,plot_robust}.m`; không dùng sync_repo.sh. Đã chốt: mức ±20 % chung, đổi m thì đổi Iz cùng tỉ lệ, bỏ biến thể gộp, 5 seed làm sau cùng cho biến thể sát ngưỡng hòa.
- R0 PASS (biến lệch < 1e-12), R1 PASS (nom trùng Cases_ssw s99999, sai số 0), R2-R3 PASS. 17 biến thể seed 99999 (nom 10 phút cho 3 bộ; 16 biến thể khoảng 1.3 giờ với 4 phiên MATLAB nối nhau, heap 0xc0000374 sập nhiều lần, chạy lặp vì script bỏ qua phần đã có); seed 99995-99998 cho nom + 8 biến thể (108 lần, khoảng 2.5 giờ). Cache D:\sim_cache\robust, TEMP D:\sim_tmp\robust (PC). Cảnh báo "transport delay zero" của Delay_ctrl vô hại.
- Kết quả (mục 10 kế hoạch, `Result/Compare/Robust/`): Map cuối ở STEADY và SLIP, WEAVE PID < MapPID < Map ở mọi biến thể; Mass đổi E_RMS nhiều nhất ở STEADY và SLIP, Caster và Trail lớn ở SLIP; Jcol, Motor dưới 3 %; sai lệch tĩnh PID, MapPID STEADY dưới 0.6 %, Map tới 92 % (Massp20). Bản ±20 % này đã bỏ khỏi luận văn 28/11 vì khoảng không có nguồn.
- Lượt 5 kiểm ma sát khô T_f = 0 (`Result/Compare/Friction/`, kế hoạch KeHoach_MaSatCotLai.txt mục 6): phần sai lệch giữ cua và đổi dấu theo vận tốc của Map do ma sát (cửa sổ static_v30_apos0p30g 26.0 -> 6.0 %); mức 85 km/h xấu đi 0.59 -> 2.35 (không theo quy tắc đọc đặt trước). CALIB Map 99990-99994 tái lập 26.2365.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 6 (2026-11-29) - Nhận gói K2 (phương pháp đánh giá) và K3 (độ nhạy theo thông số xe); chỉ đọc context, chưa làm
Người dùng: "bạn là khung làm phần độ nhạy, là khung robust và metric trong KeHoach_GopY_2811.md, đọc hết file liên quan, chưa làm gì". Đây là cơ cấu THESIS đã phân tích ở Lượt 31 của historychat_thesis.md (gộp K2 + K3 vào một khung, dùng nhật ký này); kế hoạch bản 2 còn ghi METRIC là khung riêng và nhật ký `historychat_metric.md`, nên cần người dùng chốt và THESIS sửa kế hoạch + Tracking/CLAUDE.md.
Đã đọc: KeHoach_GopY_2811.md (mục 0-4, K2, K3), nhật ký này, KeHoach_DoBenThamSo.txt (kể cả mục 10 báo cáo), Chương 4 v3 (4.2 đến 4.8), robust_variants.m, QuyChuan mục 4.8, ch5 mục 5.1 (Golf), ch6 giới hạn, thư mục Result/Compare/Robust.
Điều rút ra (kinh nghiệm, không phải lập luận):
- Hạn nộp: K2 02/12 tối (bản lẻ `draft/v3/cho_gop/K2_phuongphap.txt`, vào mục 4.3), K3 03/12 trưa (`K3_donhay.txt`, mục 4.8 mới). Quyền ghi: K2 `metric_*.m`, `Result/Compare/MetricSens/`, `tools/make_fig_metric*`; K3 `KeHoach_DoBenThamSo.txt` (bản 2), `robust_*.m`, `run_robust_cases.m`, `summarize_robust.m`, `plot_robust.m`, `Result/Compare/Robust_v2/`. Không ghi `draft/v3/*.txt` ngoài `cho_gop/`, không ghi Model/ khác. Chỉ commit file của mình.
- Bản cũ (Robust_v1): +-20 % chung không nguồn, 8 nhóm, seed 99999 cộng 5 seed cho 9 biến thể, đã bỏ khỏi luận văn 28/11. Làm lại: khoảng có nguồn từng nhóm, tách (a) cùng xe đổi thông số khi dùng, (b) xe khác (Golf, độ cứng lốp 40-47 %, chỉ nêu hoặc một ca có chỉnh lại).
- GIÁ TRỊ KỸ THUẬT CẦN XỬ LÝ: `run_cases.m` dòng 80 ghi `sig` ở 10 ms (`T(1:10:end,:)`), không phải 1 ms; K3 phải lưu T_s, T_ref, T_a ở 1 ms để K2 chấm lại S với tần số cắt khác (3, 5, 8, 10 Hz, bộ lọc 5 Hz ở 10 ms không đúng). `run_cases.m` là file dùng chung, ngoài quyền ghi: cần viết hàm chạy riêng trong `robust_*.m` hoặc xin THESIS/người dùng cho phép thêm tùy chọn.
- Dữ liệu K2 có sẵn: bảng mặt Pareto CALIB (Result/Compare/Pareto_common/, Result/Controllers/<Ctrl>/Calib_v2) cho các lựa chọn không cần chạy lại (trọng số J, cách gộp R, ngưỡng e_rel, ngưỡng hòa); cần kiểm có lưu R_g hay không. Cần chạy lại cho tần số cắt S (nếu thiếu T_a 1 ms) và mức nhiễu cảm biến 0.5x, 2x.
- Một seed phụ thuộc: seed chấm 99995-99999, CALIB 99990-99994 (không dùng seed chấm để chọn).
Việc treo / cần người dùng chốt: (1) cơ cấu một khung hai gói; (2) K3: có làm câu hỏi (b) không, mục ở thân bài hay phụ lục; (3) K2: nghiêng về độ ồn MapPID so Map hay về các ngưỡng, mức nhiễu cảm biến thuộc K2 hay K3, bảng độ nhạy ở thân bài hay phụ lục; (4) cho phép thêm tùy chọn lưu 1 ms vào run_cases hay viết hàm riêng.
Chưa chạy gì, chưa sửa file nào ngoài nhật ký này. Chưa commit.

### Lượt 7 (2026-11-29) - Người dùng: "gộp vào khung này, đồng thời lên kế hoạch chi tiết để làm những phần phân công cho metric và robust như trong gopy2811"
Viết `Documents/Shared/KeHoach_DoNhay_K2K3.md` (file mới; không sửa KeHoach_GopY_2811.md vì thuộc khung THESIS; KeHoach_DoBenThamSo.txt bản 1 giữ nguyên, sau này thêm một dòng trỏ sang file mới). Dữ kiện đã kiểm khi lập kế hoạch:
- Máy hiện tại là laptop DESKTOP-KH7N3BB, chỉ có ổ C (41 GB trống), không có ổ D: bộ đệm Simulink đặt `C:\sim_cache\robust`, không dùng use_sim_tmp (trỏ ổ D).
- `export_ssw_signals.m` (dùng chung) lưu SSW ở 1 ms vào `Result/Controllers/<Ctrl>/Cases_ssw_1ms/`, nhưng hiện chỉ có một phần (PID 10 file, MapPID 7 file, Map không có); csv 1 ms khoảng 10 MB mỗi ca nên kế hoạch lưu .mat single.
- `ParetoCommon_<Ctrl>_points_s99990-s99994.csv` có Rtb, Stb, erel_max, PM, GM, margin_pass, front_safe, front_full nhưng KHÔNG có R_g từng nhóm; mặt safe có Map 58, PID 44, MapPID 33 điểm (mặt full 0, 31, 22); `ParetoCommon_select.csv` là mốc tái lập ba thiết kế. `selection_sensitivity.m` (common) đã có khung tính a = 0.5, 1, 2 và ngưỡng e_rel trên bảng quét. Một lần CALIB khoảng 93 s.
- Chương 4 dùng ngưỡng hòa 3 % khi chọn theo J, còn QuyChuan 6.4 là 5 %: đưa cả hai vào bảng độ nhạy (L3, L5).
Nội dung kế hoạch: H1 metric_score.m (tái lập metrics của run_cases, lệch < 1e-9), H2 metric_run_ssw.m (chép runCase, thêm móc biến thể xe và hệ số nhiễu), H3 nom ba bộ x 5 seed ở 1 ms (dữ liệu chung cho K2 và mốc K3). K2: khung 4.3 theo cặp câu hỏi - chỉ tiêu, quy tắc "đáng kể" (cùng dấu ở 5 seed và |trung bình| > h = 5 %), lựa chọn L1-L8. K3: khoảng có nguồn theo nhóm (a)/(b), tổ hợp T1, T2 đặt trước theo lập luận vật lý, seed 99999 cho mọi biến thể, 5 seed theo quy tắc đặt trước.
Lần ghi nhật ký đầu bằng heredoc Python bị người dùng dừng (chuỗi có dấu gạch ngược, trái quy tắc CLAUDE.md mục 6); ghi lại bằng Edit. Chưa chạy, chưa viết code. Chờ chốt 7 điểm (mục 5 kế hoạch). Chưa commit.

### Lượt 8 (2026-11-29) - Người dùng: "data ta có rồi, chỉ xem xét phương pháp đánh giá thôi, tại sao lại chạy lại"
Kiểm dữ liệu (chỉ đọc; script tạm `cmp_10ms_1ms.py` trong scratchpad):
- Tín hiệu 10 ms và bảng chỉ tiêu: ĐỦ cho 3 bộ x 3 ca x 5 seed 99995-99999 (`Cases_ssw`). Tín hiệu 1 ms: 17/45 ca (PID 10, MapPID 7, Map không có); bản 10 ms đúng bằng bản 1 ms lấy mỗi mẫu thứ mười.
- E_RMS tính từ 10 ms lệch -0.10 đến -0.01 % so với 1 ms: dùng được.
- S tính từ 10 ms KHÔNG dùng thay được: lệch ở 3 Hz -3.0..+0.7 %, 5 Hz -6.7..-1.1 %, 8 Hz -12.4..-4.5 %, 10 Hz -15.9..-6.6 %; tỉ số MapPID/PID của S cũng đổi (WEAVE s99999 ở 5 Hz: -14.9 % ở 1 ms, -11.9 % ở 10 ms; SLIP: -1.3 % và -5.0 %). Trên các ca có 1 ms, đổi tần số cắt 3-10 Hz không làm đổi dấu MapPID - PID.
Kết luận: kế hoạch Lượt 7 đặt chạy lại quá mức cho K2. Đề xuất sửa (CHƯA sửa file kế hoạch, chờ người dùng): bỏ H3 chạy đủ 15 lần; L2, L3 dùng dữ liệu có sẵn; L4-L6 tính từ bảng Pareto, chỉ báo điểm chọn có đổi không; bỏ L7 (mức nhiễu là điều kiện thử, không phải lựa chọn đánh giá) và L8 (cần chạy lại CALIB); riêng L1 (tần số cắt S) hoặc chạy 28 ca còn thiếu ở 1 ms (cùng mô hình, cùng seed, khoảng 30-35 phút, ước lượng từ thời gian Robust v1) hoặc chỉ dùng 17 ca đã có. K3 vẫn phải mô phỏng vì đổi thông số xe.

### Lượt 9 (2026-11-29) - Người dùng: ý thầy là "xe mấy tấn mà thay đổi chỉ mấy % thì người lái có cảm nhận được không", phải trả lời định lượng
Hiểu lại trọng tâm K2: không phải đổi lựa chọn đánh giá là chính, mà là đọc mỗi chênh lệch (%) theo ngưỡng cảm nhận của người lái, bằng N·m tại vô-lăng. Kiểm lại [26] trong PDF (References/Steering Wheel Torque Rendering...): JND (xác suất phát hiện 50 %) đo ở 1, 3, 5 N·m: chiều kim đồng hồ 14.8 % xuống 10.2 %, ngược chiều 18 % xuống 12.7 %; mô-men tĩnh, người lái không lái. Ước lượng sơ bộ từ Bảng 4.5 (chưa phải số nộp): MapPID - PID chênh E_RMS 0.0002 / 0.010 / 0.022 N·m (STEADY/SLIP/WEAVE), nhỏ hơn nhiều JND tuyệt đối thấp nhất khoảng 0.15 N·m; MapPID - Map 0.81 / 0.49 / 1.23 N·m, lớn hơn JND. Sai lệch có dấu của Map ở mu 0.24 là -13.94 % (nằm trong dải JND), ở 0.35 g STEADY 32.3 % (vượt). Phần độ ồn S cần ngưỡng cảm nhận rung ở vô-lăng (chưa có nguồn; cần tìm) và cần quy về mô-men tay T_s chứ không phải T_a. Đề xuất viết lại K2 quanh phép đọc này; CHƯA sửa file kế hoạch, chờ người dùng xác nhận.

### Lượt 10 (2026-11-29) - Người dùng: "vậy tổng lại kế hoạch cần gì, tại sao làm, bù vào khoảng trống nào"
Tóm tắt trả lời (chưa sửa file kế hoạch, chờ người dùng xác nhận). K2: (1) khung đánh giá, mỗi chỉ tiêu trả lời một câu hỏi, giải thích chuẩn hóa (G2); (2) đổi chênh lệch % ra N·m theo từng cửa sổ và đối chiếu JND [26] (câu hỏi của thầy: có cảm nhận được không; 4.5-4.7 hiện kết luận bằng % mà không nói); (3) một quy tắc "khác thật" (cùng dấu 5 seed) thay cho hai kiểu hòa 3 % và độ phân tán seed; (4) ngưỡng rung cho S (S hiện không có mốc, chưa có nguồn); (5) độ nhạy theo lựa chọn đánh giá bằng dữ liệu có sẵn (5 Hz, 3 %, 10 %, J là lựa chọn của luận văn chưa kiểm). K3: khoảng thông số có nguồn, mô phỏng, đọc bằng cùng thước cảm nhận (G3; hạn chế thứ ba ở 6.2; Golf độ cứng lốp 40-47 %; e_c, t_0 tự chọn). Giới hạn nói trước: JND đo mô-men tĩnh, người không lái, dữ liệu 1-5 N·m; một xe mô phỏng. Còn cần chốt: ngưỡng rung (tìm hay chỉ báo), ca Golf, vị trí trong luận văn, máy chạy.
Đã nén nhật ký trong lượt này (Lượt 1-5 vào BẢN NÉN, bản đầy đủ sao lưu ở Desktop/Adaptive-EPS_backup_2026-11-29_historychat_robust/).

### Lượt 11 (2026-11-29) - Người dùng: K2 thầy muốn biết x % cải thiện có đáng kể, có cảm nhận được không; chọn theo ồn và bám sao đánh giá chỉ xét sai số; K3 nguồn khoảng ở đâu, không đổi t, e, không một mức 20 % chung, lấy min max trong cùng phân khúc xe; chưa tìm, cập nhật kế hoạch trước
Viết lại `Documents/Shared/KeHoach_DoNhay_K2K3.md` thành bản 2. Mục 0 gắn ba câu hỏi Q-A (cảm nhận), Q-B (đánh giá chỉ xét sai số trong khi chọn theo cả hai), Q-C (khoảng có nguồn) với khoảng trống cụ thể trong draft/v3. K2: không mô phỏng lại; thước cảm nhận cho bám = chênh N·m và % của T_ref tại đoạn, so JND [26] nội suy, epsilon_w là đại lượng so trực tiếp; cho ồn = cùng hai trục, nêu S đo trên T_a còn người lái cảm nhận T_s, ngưỡng rung vô-lăng cần tìm (không có thì chỉ báo); quy tắc "khác thật" cùng dấu 5 seed; phần độ nhạy lựa chọn thu gọn. K3: min max trong phân khúc xe hoặc giữa các bộ thông số công bố, không đổi t_0, e_c (ghi lý do là không có khoảng có nguồn, không viết "vì có thể đổi thứ tự", đã nói người dùng); tổ hợp xe nhỏ nhất, xe lớn nhất. Bỏ H1-H3, mức nhiễu cảm biến, cách gộp R. Chưa tìm nguồn, chưa chạy. Chờ chốt 6 điểm.

### Lượt 12 (2026-11-29) - Người dùng: ghi các điểm cần chốt vào kế hoạch trước, chưa làm; chưa hiểu điểm 1, 2, 4, giải thích
Viết lại mục 5 của `Documents/Shared/KeHoach_DoNhay_K2K3.md`: sáu điểm, mỗi điểm kèm giải thích, phương án và đề xuất, trạng thái CHƯA CHỐT. Điểm 1 (khác thật = cùng dấu 5 seed, minh họa Bảng 4.6), điểm 2 (tần số cắt S, A chạy lại 28 ca 1 ms ghi vào Result/Compare/MetricSens/sig1ms/, B bỏ), điểm 4 (I_z theo m l_f l_r tỉ lệ với danh định, hoặc theo m; l_f, l_r theo chiều dài cơ sở từng xe, giữ l_f/L = 0.41 nếu không có phân bố tải). Chưa tìm nguồn, chưa chạy.

### Lượt 13 (2026-11-29) - Người dùng: điểm 1 chốt; điểm 2 tìm xem người ta đánh giá thế nào, không có thì làm cách B
Chốt 5.1 (chênh lệch là thật khi cùng dấu ở cả 5 seed) và 5.2 theo cách B (bỏ phép thử tần số cắt, 5 Hz là lựa chọn của luận văn ở cận trên dải đánh lái [15, tr. 19]); đã ghi vào kế hoạch.
Tìm (References + web): không thấy nguồn nào thử độ nhạy theo tần số cắt. Đọc kiểm trong PDF: Lee TCST 2018 [2] trang PDF 8 (dao động mô-men tay < 0.3 N·m trên xe, người lái không khó chịu); Lee Control Eng. Practice 106 (2021) [7] trang PDF 9 (chỉnh sao cho dao động tần số cao không vượt < 0.2 N·m; chữ "<0.2 N m" ở trang 8 là sai số bám, đừng lẫn); Åström-Hägglund [19] tr. 257 (phương sai tín hiệu điều khiển). Chỉ qua tóm tắt tìm kiếm, chưa đọc: Giacomin Ws 3-315 Hz (bura.brunel.ac.uk không kết nối được), bằng sáng chế lọc cao qua 3 Hz.
Công cụ: curl tải PDF lỗi (không kết nối được Brunel; lỗi kiểm thu hồi chứng chỉ ở NTNU). Agent web-fetch: tải Skogestad bị bộ phân loại quyền của auto mode từ chối ("Destructive or Unwanted Actions") ở bước theo chuyển hướng; không thử đường vòng, đã báo người dùng. Python -I bỏ qua PYTHONIOENCODING: dùng -X utf8.
Điểm mới 5.7 chờ chốt: dùng mức 0.2-0.3 N·m của nhóm Lee làm mốc tham khảo cho phần nhanh của T_s (cần xuất 28 ca 1 ms). Còn chờ: 5.3, 5.4, 5.5, 5.6, 5.7. Chưa chạy mô phỏng.

### Lượt 14 (2026-11-29) - Người dùng: chốt điểm 7, ghi kế hoạch, chưa làm; điểm 3 nên làm thế nào, min-max từng đại lượng không ổn vì đổi xe là đổi cả bộ
Chốt 5.7: mốc nhóm Lee 0.2-0.3 N·m cho phần nhanh của T_s (kéo theo xuất 28 ca 1 ms, chưa chạy); thêm đề xuất chờ chốt: báo RMS và đỉnh, xếp loại theo đỉnh, chỉ ở cửa sổ giữ cua. Điểm 3: đề xuất đổi theo NGUYÊN NHÂN trên cùng một xe (chở tải: m, l_f, l_r, I_z theo cơ học đặt tải, C_alpha theo tải đứng công thức lốp; lốp: C_alpha; cột lái: T_f; một tổ hợp xấu), thay cho theo xe (thông số không công bố đủ, luận văn chỉnh lại cho từng xe, T_a,max tính từ xe, không tách nguyên nhân); ghi vào 5.3, CHƯA CHỐT, chưa viết lại 3.1-3.3. Kiểm mã: load_derived tính lại F_zf, F_zr; C_alpha là hằng số; make_ta_max dùng thông số xe. Chưa tìm nguồn, chưa chạy.

### Lượt 15 (2026-11-29) - Người dùng: chốt kế hoạch điểm 3, điểm 7; chạy trên đâu tính sau
Chốt 5.3 (biến thể theo nguyên nhân trên cùng một xe; gộp luôn điểm 4, 5) và cách đo của 5.7 (RMS và đỉnh, xếp loại theo đỉnh, chỉ cửa sổ giữ cua). Viết lại mục 3, 4, 5 của kế hoạch (công thức đặt tải: trọng tâm mới, I_z theo trục song song, C_alpha theo tỉ số K(F_z); 6 biến thể). Máy: tính sau. Phát hiện chỗ hở: quy tắc "cùng dấu 5 seed" không áp được cho biến thể chỉ chạy seed 99999, thêm điểm 5.8 chờ chốt (A chạy đủ 5 seed, B theo điều kiện). Chưa tìm nguồn, chưa chạy.


### Lượt 16 (02/12/2026 00:06, PC) - Người dùng /loop: làm K3 theo mục 6 kế hoạch; K3-0 hỏi chốt máy và số seed
Đọc Tracking/CLAUDE.md, trạng thái và Lượt 11-15, kế hoạch mục 0, 1, 3, 5, 6, Lượt 64-65 của historychat_verify_p2.md (ở khung PIL người dùng nói không quan tâm máy chạy nhiều app). Người dùng chốt: PC, ổ D; cách A (đủ 5 seed). Đã ghi kế hoạch 5.6, 5.8, nhật ký thay đổi, KeHoach_LuanVan mục 7. Giờ máy khi bắt đầu là 01/12 23:55, đã quá hạn 16:00 của K3-1. Lỗi công cụ: heredoc làm `\r` trong đường dẫn ổ D thành ký tự điều khiển và làm hỏng mã hóa chữ Việt; đã sửa, đổi đường dẫn sang dấu `/`, script Python viết bằng Write.

### Lượt 17 (02/12/2026 00:10, PC) - K3-1: tìm nguồn bảng 3.2
- Đọc tại bản gốc: Pacejka, Tyre and Vehicle Dynamics (References/), Eq. (4.E25) tr. 187 (PDF 202), Bảng A3.1 tr. 629 (PDF 644): $K_{y\alpha}=p_{Ky1}F_{z0}\sin[p_{Ky4}\arctan(F_z/(p_{Ky2}F_{z0}))]$, lốp 205/60R15 2.2 bar, $F_{z0}=4000$ N, $p_{Ky2}=2.130$, $p_{Ky4}=2$. FMVSS 138 S4.2(a) qua law.cornell.edu: đèn cảnh báo khi thiếu 25 % áp suất khuyến nghị. Schmeitz, Besselink, de Hoogh, Nijmeijer 2005 (Reifen Fahrwerk Fahrbahn, tr. 201-225; bản TU/e): công thức độ cứng có áp suất ở tr. 15, đo 2.0-2.8 bar, dùng trong khoảng 1 bar; áp suất tăng làm độ cứng giảm ở tải thấp, tăng ở tải cao (tr. 8); KHÔNG có số $p_{py1}$, $p_{py2}$.
- Chưa đọc tại gốc: EU 1230/2012 (75 kg mỗi người đặt tại điểm R, chỉ có đoạn trích tìm kiếm; legislation.gov.uk, EUR-Lex trả 202 rỗng, curl ra tệp rỗng). Không nguồn: ma sát cột lái theo nhiệt độ hay lão hóa (chỉ bằng sáng chế, diễn đàn) nên bỏ col_lo, col_hi, ghi giới hạn.
- Số nháp (Robust2_ranges.csv): load_full = 5 người x 75 kg, hàng trước tại trọng tâm (x = 1.10 m), hàng sau x = 2.00 m (giả định), không hành lý: m 1948 kg, l_f 1.2040 m, l_r 1.4760 m, I_z 3034.2 kg.m^2, C_alpha_f x1.0761, C_r x1.2304. tire_press (thiếu 25 %, PPY1 = -0.6249, PPY2 = -0.0654 của tệp ví dụ Simscape 245/60R16, không ghi nguồn đo): độ cứng x1.146 (trước), x1.142 (sau), tức lốp thiếu hơi lại cứng hơn theo hệ số đó.
- Ghi kế hoạch 5.9, nhật ký thay đổi, KeHoach_LuanVan mục 7. Chờ người dùng duyệt (K3-2).
