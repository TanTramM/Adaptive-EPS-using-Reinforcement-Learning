# Kế hoạch: Chương 5

Nguồn: `ch5.txt` (sửa ở đây). `ch5.docx`, `ch5.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch5`.

## Đề mục
- CHƯƠNG 5. THỰC NGHIỆM KIỂM CHỨNG
- 5.3. Kết luận chương

## Cấu trúc
`ch5.txt` chỉ giữ đoạn mở đầu và 5.3; 5.1, 5.2 ở hai thư mục con, ghép bằng `@@INCLUDE`. Sửa nội dung 5.1, 5.2 ở thư mục con. Kết luận chương 5.3 lấy số từ 5.1.5 và Bảng 5.4, 5.5: sửa 5.1 hay 5.2 thì kiểm lại 5.3.

## Việc còn lại
- 04/12 quyết định giữ hay bỏ 5.2 (xem `ch5_2/ch5_2.md`). Nếu bỏ: viết lại mở đầu và 5.3, cân nhắc đổi tên chương.

## Sửa theo R1-R6 (10/12/2026 16:09, khung THESIS)

Theo `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md` (V1-V5 lấy phương án "Đề xuất"). Số từ `Result/Compare/Review/`, `Result/Compare/Friction/`, `Result/Verification/RealData/GolfB/Review/`; báo cáo `BaoCao_ChayThem_PhanBien_eng.md`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

| Chỗ | Sửa | Nguồn |
|---|---|---|
| 5.1.3 ‹36a›-‹36c› | Đoạn mới: chỉ kênh $\gamma$ 51 400/50 000 N/rad; thêm $k_a$ 0.89, 71 500/80 300 N/rad (phép chia S0); bốn phép chia $k_a$ 0.85-0.92, độ cứng 28-52 % bộ luận văn | R6 |
| 5.1.4 ‹49a›-‹49b› | Nhân $k_a$: NRMSE $a_y$ của thông số luận văn 28.6-35.2 → 23.7-27.6 %, vẫn cao hơn bộ hai kênh (16-22 %); kênh $\gamma$ 8.2-11.7 % so với 7.3-9.1 % | R6 |
| 5.1.4 bố cục | Dời đoạn hồi quy ‹46›-‹49b› xuống sau Hình 5.1 để bỏ khoảng trống 44 % ở trang 91 | dàn trang |
| 5.1.5 ‹55› ‹55a› | Căn cứ: độ cứng gấp 1.9-3.6 lần, $K_{us}$ 0.99 so với 1.31-2.13 độ/g; độ lệch 18 % một phần do lệch thang 8-15 % | R6 |
| 5.2.1 ‹63a› ‹70a› | Vòng thời gian thực bất đồng bộ khác PIL khóa bước; arm-none-eabi-gcc 13.3 (STM32CubeIDE), -O2, FPU phần cứng, UART 921 600 baud 8N1 (nguồn `PIL/docs/KeHoach_PIL.md`, `PIL/f411/Debug/f411.map`, `pil_app.c`) | T11 |
| 5.2.4 ‹120› ‹120a› | Bỏ "chưa bao quát trễ lớn hơn", thêm MIL trễ tới 10 ms ($\rho_{delay}\le1.45$, thứ hạng $R$ giữ, khoảng $S$ giãn từ 8 ms) | R3 |
| 5.3 ‹125› ‹130a› | 28-52 % theo kênh và phép chia; lệch thang 8-15 %; trễ MIL tới 10 ms | R6, R3 |

Không sửa trong đợt này: chữ "đường khô" ở ‹53›, ‹57›, ‹123› và $m=1380$ kg ở ‹26› (câu hỏi cũ, chờ người dùng).

## Sửa theo góp ý duyệt (10/12/2026 16:31, khung THESIS)

Theo danh sách góp ý người dùng gửi sau đợt R1-R6: bớt khẳng định ở chỗ chỉ có một seed, tách đoạn dài, rút Tóm tắt. Không thêm số mới.

| Chỗ | Sửa |
|---|---|
| 5.2.4 ‹120a›, 5.3 ‹130a› | Trễ 10 ms: "trong phép chạy MIL một seed, cả ba bộ vẫn ổn định và giữ thứ hạng $R$" |
| 5.3 ‹125› | Chẻ câu ba vế chấm phẩy thành ‹125›, ‹125a›, ‹125b› |

## Sửa theo góp ý thầy 11/12 (11/12/2026 14:58)

- tên chương "THỬ NGHIỆM VỚI ..."; "vệt lốp" (1 chỗ).

## Sửa theo chỉ tiêu 1.7 và gộp hình (11/12/2026 15:42)

- "đối chiếu" thành "thử nghiệm" (13 chỗ, Lượt 76); bỏ "Hình vẽ bằng MATLAB" ở 4 chú thích.
