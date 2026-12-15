# Kế hoạch: Chương 4

Nguồn: `ch4.txt` (sửa ở đây). `ch4.docx`, `ch4.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch4`.

## Đề mục
- CHƯƠNG 4. MÔ PHỎNG VÀ ĐÁNH GIÁ
- 4.1. Thiết lập mô phỏng
- 4.2. Hiệu chỉnh tham số bộ điều khiển
- 4.2.1. Kịch bản hiệu chỉnh
- 4.2.2. Chỉ tiêu hiệu chỉnh
- 4.2.3. Ràng buộc và tiêu chí chấp nhận
- 4.2.4. Quy trình tìm kiếm và lựa chọn tham số
- 4.2.5. Kết quả hiệu chỉnh
- 4.3. Kịch bản và chỉ tiêu đánh giá
- 4.4. Kịch bản 1: Quay vòng ổn định trên đường khô
- 4.5. Kịch bản 2: Thay đổi vận tốc và hệ số bám
- 4.6. Kịch bản 3: Đánh lái liên tục
- 4.7. Tổng hợp và so sánh kết quả
- 4.8. Kết luận chương

## Hình và bảng
- Hình 4.1: Mặt Pareto của Map, PID và MapPID trên tập seed chung
- Hình 4.2: Mô-men thanh xoắn và mô-men lái mục tiêu của ba bộ trong STEADY
- Hình 4.3: Mô-men thanh xoắn và mô-men lái mục tiêu của ba bộ trong SLIP
- Hình 4.4: Thang hệ số bám của SLIP
- Hình 4.5: Mô-men thanh xoắn và mô-men lái mục tiêu của ba bộ trong WEAVE
- Bảng 4.1: Các cửa sổ chấm điểm của CALIB
- Bảng 4.2: Tham số của các thiết kế được chọn
- Bảng 4.3: Chỉ tiêu của các thiết kế được chọn trên CALIB
- Bảng 4.4: Các đoạn của ba kịch bản đánh giá
- Bảng 4.5: Chỉ tiêu toàn kịch bản (khoảng 2 đến 100 s) của ba bộ trên ba kịch bản
- Bảng 4.6: Chênh lệch tương đối (4

## Ghi chú
- Đã bỏ mục độ bền vững ±20 %, các hình và phép phụ rối (28/11).
- Số trong chương sinh từ csv (`tools/make_ch5_numbers.py`); Hình đáp ứng vẽ bằng `tools/make_fig_thesis_ch4_resp.m`.

## Việc còn lại (kế hoạch `Documents/Shared/kehoach/KeHoach_LuanVan.md`)
- K2: thay mục 4.3 bằng phương pháp đánh giá mới (chênh lệch có cảm nhận được không, độ nhạy theo lựa chọn đánh giá).
- K3: mục độ nhạy theo thông số xe (mục mới trước kết luận chương), khoảng có nguồn.
- Kế hoạch chi tiết của khung đánh giá: `Documents/Shared/kehoach/KeHoach_DoNhay_K2K3.md`.
- Phản biện B13 (cách đọc chênh lệch với mốc JND) thuộc K2.

## Sửa theo R1-R6 (10/12/2026 16:09, khung THESIS)

Theo `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md` (V1-V5 lấy phương án "Đề xuất"). Số từ `Result/Compare/Review/`, `Result/Compare/Friction/`, `Result/Verification/RealData/GolfB/Review/`; báo cáo `BaoCao_ChayThem_PhanBien_eng.md`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

| Chỗ | Sửa | Nguồn |
|---|---|---|
| 4.2.3 ‹51a› | Thêm câu: trễ 1 ms nhỏ hơn trễ đo trên hệ thử, trễ 2-10 ms ở 4.8 | R3 |
| 4.2.5 ‹94a›-‹94c› | Thêm phép thử thời gian giữ (25.4/11.1/5.9 % khi giữ 2/3/4 s), $e_{rel,max}$ của Map theo $c$ (6.0/56.0/75.7 %, max 5 seed), câu "Map vượt ngưỡng do đoạn giữ 2 s và cách mô hình hóa ma sát; giữ nguyên thiết kế Map" | Hold, R4 |
| 4.4 ‹140a› | Trần phẳng 40 N·m: STEADY 0.112 N·m; bỏ độ lõm 0.152 N·m | R5 |
| 4.5 ‹159›-‹159c› | Thay lời giải thích "khâu tích phân nạp lại chậm" bằng số R2: 87 s tích phân đạt 90 % sau 0.055/0.069 s, lệnh ở giới hạn 75/78 % mẫu tới đỉnh; 66.5 s đỉnh sau 1.21 s, cơ chế chưa rõ; $T_f=0$ đỉnh gần gấp đôi; SLIP tăng 27/33 % | R2, Friction |
| 4.5 ‹160a› | Trần phẳng: SLIP 0.106/0.104 N·m | R5 |
| 4.6 ‹166› | Thay "vùng chết + độ dốc cao" bằng ma sát đổi dấu: quanh tâm +9.6 → −0.2 %, đổi làn khô −76.6 → −24.3 % | Friction (T4) |
| 4.6 ‹176›-‹177a› | Thay câu "chưa tách" bằng R1: $M=0$ thì WEAVE +1.9 % so MapPID, +13.0 % so PID; SLIP +13.1 % so MapPID, +7.9 % so PID | R1 |
| 4.7 ‹179a›-‹179b› | Tách nguồn sai số của Map: $T_f=0$ giảm 49.6/12.6/51.0 %, tỉ số còn 3.46/2.32/3.38 | Friction (T3) |
| 4.7 ‹191› ‹191a›-‹191c› | Nguyên nhân khác biệt MapPID và PID; SLIP còn −2.0 ± 1.9 % (4/5 seed, hòa) khi trần phẳng; WEAVE +10.3 đến +12.3 % mọi biến thể | R1, R5 |
| 4.8 tiêu đề | "Độ nhạy theo thông số xe và giả thiết mô hình" (V1 phương án a) | V1 |
| 4.8 ‹223a›-‹223u› | Thêm phần $c$, trễ, trần; Bảng 4.8 (CALIB) và Bảng 4.9 (ba kịch bản) | R3, R4, R5 |
| 4.9 ‹225a› ‹226a› ‹227a› ‹228a› | Thêm vào kết luận: độ lệch Map theo thời gian giữ và $c$; nguồn sai số của Map; nguyên nhân khác MapPID-PID; thứ hạng theo $c$, trễ, trần | tổng hợp |

Bảng 4.8, 4.9 sinh bằng `tools/make_table_ch4_sensitivity.py` (dòng danh định chép từ Bảng 4.3, 4.5, 4.6). Kế hoạch ghi một Bảng 4.8; tôi tách hai bảng (CALIB và ba kịch bản) cho dễ đọc, không phải đánh số lại bảng nào.

Khác số kế hoạch: khoảng $S$ MapPID so PID ở trễ 0 ms là +2.1 % (seed 99990), không phải +2.2 % (+2.2 % là của Bảng 4.3, trung bình 5 seed); $e_{rel,max}$ theo $c$ ghi giá trị lớn nhất trên 5 seed như Bảng 4.3 (6.0, 56.0, 75.7 %), kế hoạch ghi trung bình (6.0, 55.5, 75.1 %). Ở $c$ = 300 và 1000, STEADY MapPID cao hơn PID 0.7 và 1.1 % ở cả năm seed (đã ghi trong văn bản).

Chưa làm: cờ "hunting" và kiểm bộ giải của R4 (văn bản đã nói chưa kiểm).

## Sửa theo góp ý duyệt (10/12/2026 16:31, khung THESIS)

Theo danh sách góp ý người dùng gửi sau đợt R1-R6: bớt khẳng định ở chỗ chỉ có một seed, tách đoạn dài, rút Tóm tắt. Không thêm số mới.

| Chỗ | Sửa |
|---|---|
| 4.2.5 ‹94b› | Thêm "cũng" ở mức 6.0 % thứ hai ($c=30$, trùng mức khi $T_f=0$) |
| 4.5 ‹159a› | "không do khâu tích phân nạp lại chậm" → "chủ yếu đi cùng việc lệnh chạm giới hạn trợ lực (một seed)" (tích phân PID đạt 90 % sau đỉnh: 0.069 so với 0.063 s) |
| 4.8 ‹223m›, Bảng 4.8 | "trong phép chạy một seed, cả ba bộ vẫn ổn định và giữ thứ hạng $R$"; ba dòng trễ ghi "một seed" |
| 4.9 | Chẻ câu nối bằng chấm phẩy thành bốn đoạn (‹225b› ‹225c› ‹226b› ‹227b› ‹228b›-‹228d› ‹229a›); ‹226a› ghi "theo $E_{RMS}$ khi đặt $T_f=0$" |
| 4.5 bố cục | Dời Hình 4.4 lên trước đoạn vũng nước ‹157›: trang trống 54 % thành 83 % và 63 % |

## Sửa theo góp ý thầy 11/12 (11/12/2026 14:58)

- tên chương "MÔ PHỎNG VÀ ĐÁNH GIÁ"; "vệt lốp" (1 chỗ).

## Sửa theo chỉ tiêu 1.7 và gộp hình (11/12/2026 15:42)

- ‹52› dẫn về mốc 10 % ở 1.7; bỏ ‹53›, ‹54›, ‹127› (giải thích JND lặp); viết lại ‹119›, ‹153› (Map −13.94 % ở $\mu$ = 0.24 vượt 10 %).
- Thêm ‹183a›-‹183c› và Bảng 4.7 chấm đạt/không đạt (số từ `Result/Compare/Friction/Friction_SSW_windows.csv`, seed 99995-99999); bảng cũ thành Bảng 4.8.
- Bỏ "Hình vẽ bằng MATLAB" ở 5 chú thích.
