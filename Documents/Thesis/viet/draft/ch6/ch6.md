# Kế hoạch: Chương 6

Nguồn: `ch6.txt` (sửa ở đây). `ch6.docx`, `ch6.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch6`.

## Đề mục
- CHƯƠNG 6. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
- 6.1. Kết luận
- 6.2. Hạn chế
- 6.3. Hướng phát triển

## Ghi chú
6.1 sáu nội dung; 6.2 tám hạn chế; 6.3 năm hướng phát triển. Số lấy từ Chương 4 và 5: đổi chương đó thì kiểm lại.

## Việc còn lại
- Theo quyết định 5.2: sửa nội dung thứ sáu, hạn chế thứ tám, hướng một.
- Ghép K2, K3: bổ sung kết luận phương pháp đánh giá và độ nhạy; bỏ câu "chưa khảo sát độ nhạy" ở hạn chế thứ ba nếu K3 nộp.

## Sửa theo R1-R6 (10/12/2026 16:09, khung THESIS)

Theo `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md` (V1-V5 lấy phương án "Đề xuất"). Số từ `Result/Compare/Review/`, `Result/Compare/Friction/`, `Result/Verification/RealData/GolfB/Review/`; báo cáo `BaoCao_ChayThem_PhanBien_eng.md`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

| Chỗ | Sửa | Nguồn |
|---|---|---|
| 6.1 ‹10a› | Độ lệch Map theo thời gian giữ và $c$ | Hold, R4 |
| 6.1 ‹12a› | Nguồn sai số của Map ($T_f=0$: tỉ số 3.46/2.32/3.38) | Friction |
| 6.1 ‹15b› ‹15c› | Nguyên nhân khác MapPID-PID (R1), vai trò của trần (R5); Map vẫn lớn nhất theo $c$, trần | R1, R4, R5 |
| 6.1 ‹19a› | Lệch thang hai kênh đo, độ cứng 28-52 % | R6 |
| 6.1 ‹23a› | MIL trễ tới 10 ms | R3 |
| 6.1 ‹24a› | Lợi thế so với Map một phần lớn ở bù ma sát và phần bản đồ thiếu độ dốc | Friction |
| 6.2 ‹32› | Bỏ "c chưa qua khảo sát độ nhạy", thay bằng kết quả R4 và giới hạn còn lại (vùng dính, chưa kiểm hunting, bộ giải) | R4 |
| 6.2 ‹40› | 40-47 % → 28-52 % tùy kênh và phép chia | R6 |
| 6.2 ‹43a› | Trần phẳng: sai số giảm khoảng nửa, lợi thế SLIP mất | R5 |
| 6.2 ‹46› ‹46a› | Viết lại ý 7: WEAVE đã tách (độ lợi), xung 87 s đi cùng chạm trần; còn lại 66.5 s và SLIP khi $T_f=0$ | R1, R2 |
| 6.2 ‹49› | Thêm MIL trễ tới 10 ms; trễ trên ECU nhiều tác vụ chưa thử | R3 |
| 6.3 ‹58›-‹60› | Hướng 3: phép $M=0$ đã làm, thay bằng thêm sin chu kỳ < 1 s vào CALIB để chỉnh độ lợi nhánh PID | R1 |

Chưa làm: các giới hạn T14 (chờ V4, mục 4 của kế hoạch).

## Sửa theo góp ý duyệt (10/12/2026 16:31, khung THESIS)

Theo danh sách góp ý người dùng gửi sau đợt R1-R6: bớt khẳng định ở chỗ chỉ có một seed, tách đoạn dài, rút Tóm tắt. Không thêm số mới.

| Chỗ | Sửa |
|---|---|
| 6.1 ‹10a› | Thêm "cũng" ở mức 6.0 % thứ hai |
| 6.1 ‹12a› ‹12b› | "Theo $E_{RMS}$ khi đặt $T_f=0$, khoảng một nửa…"; câu mới: bỏ ma sát khô thì tỉ số chỉ giảm xuống 3.46, 2.32, 3.38 lần |
| 6.1 ý thứ tư | Tách hai đoạn: Map so MapPID (‹12›-‹14›), MapPID so PID và độ bền (‹15›-‹15c›); chẻ ‹15b› thành ‹15b› ‹15d›, ‹15a› thành ‹15a› ‹15e› |
| 6.1 ‹23a›, 6.2 ‹49› | Trễ 10 ms: một seed, ổn định, giữ thứ hạng $R$ |
| 6.2 giới hạn 1 | Tách phần ma sát khô và $c$ thành đoạn riêng (‹31a› ‹32› ‹32a› ‹33›) |
| 6.2 ‹46a› | "chủ yếu đi cùng … (mục 4.5, một seed)" |

## Sửa theo góp ý thầy 11/12 (11/12/2026 14:58)

- "vệt lốp" (3 chỗ).

## Sửa theo chỉ tiêu 1.7 và gộp hình (11/12/2026 15:42)

- Thêm ‹13a› (kết quả theo chỉ tiêu 1.7, Bảng 4.7); viết lại ‹35›, ‹45› (10 % dựa trên JND của [26]).
