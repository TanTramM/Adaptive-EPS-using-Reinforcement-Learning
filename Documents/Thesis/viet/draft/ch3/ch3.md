# Kế hoạch: Chương 3

Nguồn: `ch3.txt` (sửa ở đây). `ch3.docx`, `ch3.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch3`.

## Đề mục
- CHƯƠNG 3. MÔ HÌNH HÓA HỆ THỐNG VÀ ĐỀ XUẤT BỘ ĐIỀU KHIỂN MAPPID
- 3.1. Mô hình hệ thống nghiên cứu
- 3.1.1. Cấu trúc tổng thể
- 3.1.2. Liên kết cột lái, lốp và thân xe
- 3.1.3. Động cơ trợ lực và cảm biến
- 3.1.4. Thông số mô hình
- 3.2. Mô-men lái mục tiêu và giới hạn trợ lực
- 3.2.1. Xây dựng mô-men lái mục tiêu
- 3.2.2. Sai số bám mô-men
- 3.2.3. Giới hạn mô-men trợ lực
- 3.3. Bộ điều khiển bản đồ trợ lực (Map)
- 3.3.1. Hiệu chỉnh bản đồ trên đường khô
- 3.3.2. Xây dựng bảng tra trợ lực
- 3.3.3. Thiết kế khâu bù sớm – trễ pha
- 3.3.4. Phân tích sai lệch tĩnh khi hệ số bám thay đổi
- 3.4. Bộ điều khiển PID phản hồi mô-men lái
- 3.4.1. Cơ sở lựa chọn
- 3.4.2. Cấu hình bộ điều khiển
- 3.5. Bộ điều khiển MapPID đề xuất
- 3.5.1. Cấu trúc điều khiển song song
- 3.5.2. Đặc tính xác lập
- 3.5.3. Khả năng tích hợp vào hệ thống sẵn có
- 3.6. So sánh cấu trúc ba bộ điều khiển
- 3.7. Kết luận chương

## Hình và bảng
- Hình 3.1: Sơ đồ khối của đối tượng
- Hình 3.2: Lực ngang và mô-men phản lực của cầu trước theo góc trượt
- Hình 3.3: Sơ đồ vòng kín của bộ điều khiển Map
- Hình 3.4: Bản đồ trợ lực của Map ở ba vận tốc
- Hình 3.5: Mô-men thanh xoắn xác lập của Map ở ba hệ số bám
- Hình 3.6: Sơ đồ vòng kín của bộ điều khiển PID phản hồi mô-men lái
- Hình 3.7: Sơ đồ vòng kín của bộ điều khiển MapPID
- Bảng 3.1: Thông số của chuỗi cảm biến trong mô hình
- Bảng 3.2: Thông số của mô hình và nguồn
- Bảng 3.3: So sánh cấu trúc của ba bộ điều khiển

## Ghi chú
Đã thêm ngày 29/11: giới hạn của mô-men lái mục tiêu (3.2.1), Map không bù ma sát (3.3), mặt trái của việc giữ mô-men theo mục tiêu (3.5.2), ghép Magic Formula với vệt khí nén (3.1.2).
Hình sinh bằng `tools/make_fig_thesis_ch3.m`, `make_fig_thesis_ch3_diagrams.py`, `make_fig_thesis_add.m`.

## Sửa theo R1-R6 (10/12/2026 16:09, khung THESIS)

Theo `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md` (V1-V5 lấy phương án "Đề xuất"). Số từ `Result/Compare/Review/`, `Result/Compare/Friction/`, `Result/Verification/RealData/GolfB/Review/`; báo cáo `BaoCao_ChayThem_PhanBien_eng.md`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

| Chỗ | Sửa | Nguồn |
|---|---|---|
| 3.1.2 ‹15› | Thêm vế: ảnh hưởng của $c$ (30-1000 s/rad) xét ở 4.8 | R4 |
| 3.2.3 ‹72a› | Độ lõm $T_{a,max}$ ở 20-25 km/h là hệ quả giới hạn bám (3.16); ảnh hưởng xét ở 4.8 | R5, T8 |
| 3.5.2 ‹146a› | Các pha quá độ chạm giới hạn chiếm phần lớn sai số toàn kịch bản ở STEADY, SLIP (4.4, 4.5) | R5 |
| 3.5.3 ‹156a› | T2: bảng mục tiêu không khớp bản đồ đã giới hạn độ dốc nên nhánh PID cấp thêm trợ lực trên đường khô, cảm giác tĩnh của MapPID giống PID | T2 |

## Sửa theo góp ý duyệt (10/12/2026 16:31, khung THESIS)

Theo danh sách góp ý người dùng gửi sau đợt R1-R6: bớt khẳng định ở chỗ chỉ có một seed, tách đoạn dài, rút Tóm tắt. Không thêm số mới.

| Chỗ | Sửa |
|---|---|
| 3.5.2 ‹146a› | "phần lớn" → "khoảng một nửa trở lên" sai số ở STEADY, SLIP (khớp mục 4.8, Bảng 4.9: trần phẳng giảm khoảng một nửa ở SLIP, hơn một nửa ở STEADY) |

## Sửa theo góp ý thầy 11/12 (11/12/2026 14:58)

- "vệt lốp" (3 chỗ).

## Sửa theo chỉ tiêu 1.7 và gộp hình (11/12/2026 15:42)

- Bỏ " Hình vẽ bằng MATLAB." ở 2 chú thích.
