# Chương 4 (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II). Nguồn nội dung: `viet/draft/ch4/ch4_mix.txt`.

## Hiện trạng (10/12/2026)

- Có `ch4_claude.txt/.docx/.pdf` (b1, 22 trang, 0 vấn đề, ~8 900 từ), `ch4_gemini` (b2) và `ch4_mix.txt/.docx/.pdf` (b3, 10/12/2026 01:31, khung THESIS: 22 trang, đầy 87-93 %, trang cuối 25 %, 0 vấn đề). Xem mục "b3" ở cuối file.
- Viết lại theo ý, không bám câu bản Việt (gộp, tách, đổi thứ tự trong đoạn, bỏ nhãn ‹n›). Giữ đề mục 4.1-4.9, phương trình (4.1)-(4.12) (dòng ascii và LaTeX khớp bản Việt, so tự động), Bảng 4.1-4.7, mọi số liệu và trích dẫn.
- Bảng 4.4, 4.5, 4.7 đã dời vị trí so với bản Việt để không để trống trang (vẫn sau lần nhắc đầu tiên).

## Hình cho b3 (chưa chèn)

| Hình | Vị trí chèn | Ảnh gốc (có chữ Việt, cần relabel sang tiếng Anh) |
|---|---|---|
| 4.1 Mặt Pareto | cuối mục 4.2.5, sau đoạn nói về hai mặt Pareto, trước Bảng 4.2 | `viet/draft/ch4/Hinh_4_3_Pareto.png` (rộng 12.0 cm) |
| 4.2 STEADY | sau đoạn đầu mục 4.4 | `Hinh_4_4_STEADY.png` (14.5 cm) |
| 4.3 SLIP | sau đoạn đầu mục 4.5 | `Hinh_4_6_SLIP.png` (14.5 cm) |
| 4.4 Thang hệ số bám | sau đoạn "On the friction stair" (mục 4.5) | `Hinh_5_4_SlipStair.png` (14.0 cm) |
| 4.5 WEAVE | sau đoạn đầu mục 4.6 | `Hinh_4_8_WEAVE.png` (14.5 cm) |

Chú thích bản Việt nằm trong `ch4_mix.txt` (dòng `[Hình 4.n: ...]`), dịch lại theo ý khi chèn.

## Việc kiểm cho b3

- Bản Việt ‹196› viện dẫn "(4.E25)" không phải số phương trình có thật; bản Anh viết "the load relation of [17]". Kiểm lại quan hệ độ cứng góc trượt theo tải đứng trong [17] (số phương trình, trang) và ghi đúng.
- Kiểm số liệu Bảng 4.2-4.7 và các số trong văn bản với `Result/` (chưa mở lại ở b1); kiểm [26] (JND 10.2-18 %), [25] trang 256, 313, [15] trang 19, 32, [24] trang 85, [17] tr. 98, 461-462.
- Bản Anh ghi số âm bằng dấu gạch nối ASCII (-0.25 g, -13.94 %); đổi sang dấu trừ nếu muốn đẹp hơn, nhưng giữ nhất quán với ch3.
- Phụ lục A, B và mục 6.2 được dẫn chéo: giữ số mục khi viết các phần đó.
- Humanizer chạy ở b3 (b1 đã bỏ các từ cấm; có nhiều cặp thuật ngữ lặp, không sửa).

## b3 `ch4_mix` (10/12/2026 01:31, khung THESIS)

Nền: `ch4_gemini.txt`; script scratchpad `mix4.py` (48 phép thay, chèn hình), `mix4b.py` (13, humanizer), `mix4c.py` (11, lặp từ), `lay.py` (thử vị trí). So số tự động `_claude` với `_gemini`: Gemini không đổi con số nào.

### Kiểm tại nguồn

- Số liệu: Bảng 4.5, 4.6, 4.7 và các độ lệch cửa sổ khớp `Result/Compare/Robust_v2/Robust2_summary.txt`, `Robust2_rank.csv` (biến thể `nom`, `load_full`); mặt Pareto, điểm chọn, $J$ khớp `Result/Compare/Pareto_common/ParetoCommon_fronts_full.csv`, `ParetoCommon_select_report.csv`, `ParetoCommon_PID_select.csv` (MapPID 22 điểm full, PID 31; 0.749/0.606 N·m; $J$ 2.01 và 2.51, chênh 19.7 %; $\bar{S}$ +2.2 %); thí nghiệm $T_f=0$ khớp `Result/Compare/Friction/Friction_answers.txt` (26.00 → 6.01 %, +11.59/−9.30 → +1.49/+0.59 %); $cT_f/K=100\cdot2/143.24=1.40$ s (`Robust2_sweep_R0.txt`). Bảng `Result/Compare/SSW_summary/SSW_whole_case.csv` là lần chạy cũ, KHÔNG phải nguồn của Bảng 4.5.
- [15]: tr. 19 "steering frequency of about (0.2–2.0) Hz and cannot exceed 5.0 Hz"; tr. 32 "1 kHz control rate required in EPS applications". [25]: PDF tr. 268 = tr. in 256 (GM 1.7-4.0, PM 30-45°); PDF tr. 325 = tr. in 313 ($\Delta t/\tau_I\le0.1$, Isermann). [26]: tr. 3-5, người thử ngồi, giữ vô-lăng ở tâm, không lái; JND 14.8 % (cw) / 18 % (ccw) ở 1 N·m tới 10.2 % / 12.7 % ở 5 N·m. [2] mục III.D (tr. 5): "system needs phase margin larger than 45° for robust stable condition". [8] tr. 1: "time-consuming tuning tasks are still required to be applied to real vehicles". [17]: (3.13) tr. 98, (9.207) và Bảng 9.3 tr. 461-462, (4.E25) tr. 187, Bảng A3.1 tr. 629 (205/60R15).

### Các chỗ sửa nội dung

| Chỗ | Bản Gemini | Bản mix | Lý do |
|---|---|---|---|
| 4.1 | điều kiện $\Delta t\,K_{aw}<2$ đặt chung câu "Following [25, p. 313]" | tách: [25] chỉ cho $\Delta t/T_i\le0.1$; $\Delta t\,K_{aw}<2$ là điều kiện cực $1-\Delta t K_{aw}$ của bước Euler | [25] tr. 313 không nói về chống bão hòa |
| 4.1 | Tustin "guaranteeing stability at any step size" | giữ khâu bù ổn định ở mọi bước, độ lợi tĩnh 1 | Tustin giữ ổn định của khâu vốn ổn định |
| 4.2 | "demands extensive road trials [8]" | "time-consuming tuning on real cars [8]" | đúng chữ [8] |
| 4.2.1, 4.2.2, 4.2.3 | "ordinary band 0.2-2.0 Hz, below the 5.0 Hz ceiling", "5 Hz ... upper steering-band edge" | dải thường gặp khoảng 0.2-2.0 Hz, tần số lái không vượt 5.0 Hz [15, tr. 19] | đúng chữ [15] |
| 4.2.2 | "most likely to register as wheel vibration or harshness" | người lái không chủ ý tạo, có thể cảm thấy như rung vô-lăng | không có nguồn cho "most likely" |
| 4.2.3 | "matching the EPS robustness guideline in [2]" | [2, III.D] nêu PM > 45° là yêu cầu chung cho ổn định bền vững | nêu đúng điều nguồn nói |
| 4.2.3 | "[26] tested stationary subjects instead of cornering drivers" | người thử ngồi, giữ vô-lăng ở tâm, không lái | đúng mô tả thí nghiệm [26] |
| 4.2.5 | "not every commercial assist map" | không mô tả bản đồ thương mại nói chung | câu gốc ngược nghĩa |
| 4.2.5 | "confirm that MapPID keeps..." | sáu dòng đầu giống nhau VÌ MapPID giữ nguyên Map | quan hệ nhân quả đúng chiều |
| 4.3, 4.5, 4.6 | "completely independent", "road grip", "excess assist for road grip", "proving ... not caused solely by low grip" | "separate from CALIB", friction, over-assist, "does not come only from the low friction" | nói quá, từ cấm |
| 4.5 | "near zero speed" | "near zero column speed" | ma sát trơn theo vận tốc cột lái |
| 4.5 | "confirms this cause", "structural flaw ... stands out sharply", "exactly as (3.33) prescribes" | "supports this explanation", "shows the main limitation", "as (3.33) requires" | nói quá |
| 4.8 | "the load relation of [17]" | "(4.E25) of [17, p. 187]", "Table A3.1 of [17, p. 629]" | xem mục dưới |
| 4.8, 4.9 | "Every Section 4.7 ranking persists", "these rankings held" | "change little" | chính đoạn đó nêu hòa ở hai biến thể −50 % và một ngoại lệ STEADY |
| 4.9 | Map dùng mặt safe "because column dry friction slowed settling" | không ứng viên nào vừa đạt 10 % vừa qua phép thử phi tuyến; ma sát khô giải thích phần lớn 26.2 % | 4.2.5 nói hai nguyên nhân |

Humanizer: viết lại các mệnh đề "-ing" đuôi câu (4.2.2, 4.2.3, 4.2.4, 4.3, 4.4, 4.6, 4.8), "slashes", "provoke", "relative to", "at the cost of", "Why ... deserves inspection"; `check_repeat` không còn cặp mới ngoài thuật ngữ.

### Hình (ảnh bản Việt đổi nhãn bằng Pillow, `relabel_ch4.py`)

| Hình | Ảnh | Vị trí | Nhãn đổi |
|---|---|---|---|
| 4.1 | `Fig_4_1_Pareto.png@10.5` | sau đoạn "Figure 4.1 shows the safe and full fronts" (4.2.5) | chú giải safe/full front, selected design |
| 4.2 | `Fig_4_2_STEADY.png@14.5` | sau đoạn "Map follows target torque only loosely" | (a) whole scenario, (b) zoomed view, Torque, Time |
| 4.3 | `Fig_4_3_SLIP.png@14.5` | sau đoạn tốc độ (Figure 4.3a) | như trên |
| 4.4 | `Fig_4_4_SlipStair.png@12.0` | sau đoạn thang hệ số bám | (a) torsion-bar torque, (b) assist torque, Time |
| 4.5 | `Fig_4_5_WEAVE.png@14.5` | sau đoạn đầu 4.6 | như 4.2 |

Bảng 4.1 dời lên sau đoạn đầu 4.2.1, Bảng 4.4 sau đoạn "All three controllers share" để không còn khoảng trống.

### Hỏi người dùng (bản Việt)

- ‹196› "(4.E25)" là số phương trình CÓ THẬT trong [17] (tr. 187); ghi chú b1 ở trên nói sai. Bản Việt nên thêm số trang 187 và Bảng A3.1 tr. 629.
- ‹5› (4.1): bản Việt gán điều kiện $\Delta t\,K_{aw}<2$ cho [25, tr. 313]; [25] chỉ nói $\Delta t/\tau_I\le0.1$.
- Bản Việt 4.2.1/4.2.3 nói "dải lái thông thường 0.2-2 Hz": [15] dùng "about (0.2-2.0) Hz", còn dải "thường gặp" là 0.2-1.0 Hz.
