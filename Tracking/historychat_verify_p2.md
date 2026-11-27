# Nhật ký khung VERIFY_P2 (Phần 2 kiểm chứng: PIL trên STM32F411, khung điều phối)

## TRẠNG THÁI HIỆN TẠI

- **Phần 2 (PIL) xong 2026-11-25.** Kết quả: `PIL/docs/KeHoach_PIL.md` mục 5.4, `Documents/Thesis/Verification/TheoDoi_KiemChung.md` mục 7; csv, hình ở `PIL/results/`. PIL so MIL vòng kín E_RMS lệch tối đa 0.083 %, S 0.054 %, thứ hạng không đổi; ctrl_step tối đa 13.2 µs.
- **Chương 6 bản lẻ** `Documents/Thesis/Verification/chuong6_xacthuc.txt/.docx/.pdf` (11 trang, Lượt 18); NGUỒN `Documents/Thesis/draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt` (số tài liệu bản nháp; sinh bản lẻ bằng bản sao make_ch6_standalone.py). Chưa gộp vào luận văn.
- **Đang xét lại 6.1 từng xe, bắt đầu từ Golf** (Lượt 26-29). Đề xuất cách B: chỉ cắt chuỗi ở v < 20 km/h, 20-100 km/h và tới 0.4 g là mặt nạ chấm, khớp lại độ cứng, thêm so thông số luận văn; ghi ra file mới, giữ kết quả cũ. Chờ người dùng bảo "chạy Golf" và chốt cách chia tệp (hiện: khớp Dr001 62A + hai M6A, kiểm tra Dr002, Dr003 62A; đề xuất thêm kiểm tra xoay vòng). Sau Golf xét IONIQ 5.
- **Sửa chữ Chương 6 chờ làm cùng lượt** (người dùng chưa bảo): bỏ phần hệ số không đủ lái (PT 6.3-6.4, Hình 6.2, khớp lại IONIQ 5), giữ một câu số trong vùng góc nhỏ; rút đoạn "cách kiểm" (bỏ PT 6.1-6.2, khoảng tin cậy); sửa câu ngưỡng vận tốc; thêm bảng thông số luận văn so Golf (`RealData_thesisplant_golf.csv`) và đoạn kết luận ba ý về đối tượng; sửa Bảng 6.1 dòng Golf (sai "8 đến 38 m/s", thật tới khoảng 42 m/s, 590 s trên 38; |a_y| lọc tối đa 0.52 g); bỏ các câu "đặt trước khi chạy" nếu cách làm đổi; chương 7 đang dẫn (6.4).
- Sơ đồ `PIL/docs/SoDo_PIL.drawio` (3 trang): đề xuất vẽ lại gọn (trang 1 hẹp, một trang init/step/end), chờ bảo.
- Board đang chạy firmware PIL; Flash gốc ở `PIL/docs/backup/board_flash_original.bin`; chạy thật chỉ nối TX/RX, không GND (NoiDay.md đã sửa).
- Memory mới (Lượt 30): không dùng lý lẽ "trước/sau khi thấy kết quả"; Tracking/CLAUDE.md và QuyTac_VietLuanVan.md 6.4 còn câu quy tắc cũ, chưa sửa.
- **Lượt 34: bản lẻ 6.2 riêng** `Documents/Thesis/Verification/muc_6_2_pil.txt/.docx/.pdf` (chỉ MIL so PIL, bỏ SIL; Hình 6.2 vòng kín, 6.3 một bước, 6.4 board, 6.5 T_a SLIP; hình sinh bằng `tools/make_fig_thesis_ch6_pil_arch.py`). Chờ ghép vào Chương 6 (thay 6.2 của ch6.txt, kiểm lại 6.3 kết luận chương vì không còn bảng SIL). Đã push main cuối Lượt 34 (kèm file dở của khung THESIS, GOLF_B).
- Treo: khi gộp Chương 6 sửa ch1 1.6 và ch7 7.2 ("chưa có thử nghiệm phần cứng"); trả board; quyết commit (đề xuất không commit .mat); ba chỗ yếu của giao thức PIL chưa sửa; đơn điều chỉnh tên đề tài hạn 27/11.

## BẢN NÉN

Nén lần cuối: Lượt 30. Bản đầy đủ trước khi nén: `Desktop/Adaptive-EPS_backup_2026-11-27_historychat_verify_p2_lan3/` (các lần trước: `..._2026-11-27_historychat_verify_p2/`, `..._2026-11-25_historychat_verify_p2/`).

**Lượt 1-5 (19/11 đến 25/11): chọn board, cách làm, kế hoạch, gói PIL_C.**
- Board: tư vấn mua (NUCLEO-F411RE, G474RE, F767ZI) nhưng đắt hoặc hết hàng; mượn board F411VET6 của bạn. Chip xác nhận bằng CubeProgrammer: Device ID 0x431, Rev A, Flash 512 KB; ST-LINK V2J46S0 không có cổng COM ảo; dùng CP2102.
- MATLAB R2023a (bản không cài thêm được gói hỗ trợ STM32) → PIL tự làm: mã C viết tay dùng chung SIL (MEX, MSVC 2022) và firmware, UART 921 600, gói tin 26/20 byte CRC-16/CCITT-FALSE, Simulink gọi chip mỗi bước. Người dùng gỡ Keil, dùng STM32CubeIDE.
- Kế hoạch `KeHoach_PIL.md` chuyển vào dự án con `PIL/docs/`; phần dữ liệu ở lại `KeHoach_KiemChung.md`; nội dung Phần 2 cũ giữ ở phụ lục. Bốn gói PIL_C, PIL_FW, PIL_SIM, PIL_RUN, nhật ký riêng.
- Người dùng chốt: bảng tham số nén theo đề nghị PIL_C; ngưỡng CHỈ THAM KHẢO, không xét đạt.
- PIL_C xong (nhật ký `historychat_pil_c.md`): SIL-d so MIL cỡ 1e-12 N·m; SIL-s tới 1.9e-3 N·m do khâu Disc_H (số của bộ ca DREWS v3, trước khi sửa sang SSW).

**Lượt 6-10 (25/11): PIL_FW, PIL_SIM, phương án A, chạy chính thức.**
- Firmware HSE 8 MHz, 100 MHz, USART2 921 600; phía MATLAB dùng .NET SerialPort (khoảng 2 ms mỗi vòng, `serialport` của MATLAB khoảng 15 ms). Phương án A: ctrl_step nhận T_a_lim của bước trước, model PIL có Unit Delay trên T_a_lim (bản chèn trễ không sửa mã lệch 0.54-0.62 N·m nên bỏ).
- PIL_RUN chạy 10:44-12:35 không lỗi; viết `analyze_pil.m`, `plot_pil.m`. MIL chạy lại trùng Cases_ssw; phát lại hở 900 009 bước: chip so MIL tối đa 1.4e-3 / 1.5e-5 / 1.2e-3 N·m; chip so SIL-s tới 2.4e-3 (vượt mốc tham khảo 1e-4); Flash 20 488 byte, RAM 2 016 byte.
- Bài học: `run_cases` luôn gọi result_dir nên tạo thư mục rỗng trong Result/, phải dọn.

**Lượt 11-15 (25-26/11): viết 6.2, sự cố ghi đè, giải thích, sơ đồ drawio.**
- Lượt 11: viết 6.2 vào bản lẻ, script `tools/make_fig_thesis_ch6_pil.m` in mọi số và vẽ hai hình. Sửa hai số báo sai trước đó: trung bình MapPID 12.3 µs (không phải 12.4); độ cao xung "thường gặp" 0.277 của MapPID không tái lập được (trung vị thật 0.10; Map 0.17, PID 0.16 khớp tính tay một bước lượng tử 0.185, 0.156).
- Lượt 12: khung VERIFY_P1 sinh lại bản lẻ từ nguồn cho_gop/ch6.txt nên 6.2 bị mất; dựng lại bản cứu ngoài repo. Bài học: file sinh từ nguồn của khung khác thì sửa ở NGUỒN. Giải thích luồng PIL theo từng lớp code; ghi ba chỗ yếu của giao thức (chưa sửa).
- Lượt 13-14: `tools/make_fig_pil_drawio.py` sinh `PIL/docs/SoDo_PIL.drawio` ba trang (vòng kín, các lớp code, tuần tự MATLAB và vi điều khiển); máy không có draw.io, chỉ xem bằng bản dựng matplotlib.
- Lượt 15: người dùng thấy hình nhỏ, dài; giải thích chữ nhỏ do trang rộng 1520-2340 px; giải thích CRC (bảo đảm chip tính trên đúng số đã gửi, nên chênh lệch MIL-PIL là do cách tính). Chờ bảo vẽ lại.

**Lượt 16-18 (26/11): ảnh board, viết lại Chương 6 gọn.**
- Ảnh `Figures/STM32.jpg` xử lý thành `Figures/STM32_PIL.jpg` (cắt, tăng sáng, bốn nhãn; chỉ chỉnh toàn ảnh). Người dùng xác nhận không nối GND.
- Lượt 18: viết lại gọn cả 6.1 và 6.2 ở nguồn cho_gop/ch6.txt (sao lưu `Desktop/Adaptive-EPS_backup_2026-11-26_chuong6_truoc_viet_gon/`), Hình 6.3 ảnh board, Hình 6.4 T_a SLIP, Bảng 6.1-6.5; 11 trang.

**Lượt 19-25 (27/11): người dùng thấy 6.1 dài và rối; chỉ trả lời.**
- Hệ số không đủ lái chỉ để giải thích sai số IONIQ 5 (trong vùng góc nhỏ 26.8 % so với 15.5 % ngoài; mẫu trong vùng nhanh hơn, 10.3 so với 7.9 m/s); đề xuất bỏ, giữ một câu. Đoạn "cách kiểm" rút còn một nửa. Ngưỡng 8 và 4 m/s do hai giao thức riêng (KIT chạy dưới khoảng 16 m/s).
- Người dùng chỉ ra chương thiếu kết luận đối tượng so thực tế: đã có `diag_thesis_plant.m` -> `RealData_thesisplant_golf.csv` (thông số luận văn trên Golf, mu = 1): dải 0.1-0.2 / 0.2-0.3 / trên 0.3 g a_y NRMSE 54.4 / 26.7 / 17.6 % (khớp: 25.6 / 11.1 / 8.2), yaw 12.9 / 8.5 / 7.0 % (khớp: 18.2 / 14.2 / 8.3); hai cảm biến Golf không thống nhất (a_y bằng 0.72-0.80 lần v·r). Đề xuất đưa bảng và đoạn kết luận ba ý (nêu rõ chưa kiểm cột lái, T_r, đường trơn, phần cong lốp).
- Giải thích Bảng 6.3 (hai cách chia: theo tệp 433 + 184 s; theo góc 198 + 419 s) và Hình 6.2.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 26 (2026-11-27) - Người dùng: xét từng xe; Golf có lọc theo dải của luận văn (0-0.4 g, 0-100 km/h) được không; bản gốc có mấy bộ, kết cấu, tốc độ, gia tốc, đánh lái

- Chỉ đọc dữ liệu và đếm (script scratchpad `jkk_stats.py`, `jkk_filter.py`, tiền xử lý như load_jkk, KHÔNG chạy mô hình để không nhìn sai số trước khi chốt lọc). 36 file: 5 file Dr001-003 dùng được (rawData 100 Hz, 12 278 s); 30 file Dr004-023 góc bánh và mô-men lái bằng 0 (kiểm lại đủ 30); 1 file chỉ có `segment`. Lọc 20-100 km/h: 5 224 s (43 %), theo |v·r|: dưới 0.1 g 4 662 s, 0.1-0.2: 398 s, 0.2-0.3: 143 s, 0.3-0.4: 18 s; hai tệp kiểm tra 3 046 s (186 / 36 / 10 s). Góc bánh: 99 % dưới 3.4°, lớn nhất 11.8°. Đề xuất lọc 20-100 km/h, tới 0.4 g, nhận dạng và chấm lại, ghi đổi giao thức (lý do: đúng dải của đối tượng). Kiểm dòng vận tốc Bảng 6.1 (xem đầu ra lệnh cuối). Chờ người dùng chốt.

### Lượt 27 (2026-11-27) - Người dùng: "lọc xong có bị mất tính liên tục của data không? vì không liên tục là chạy sẽ sai"

- Kiểm (script `jkk_seg.py`, `jkk_gap.py`, không chạy mô hình): file gốc liên tục (GPS_time bước chỉ 0 hoặc 50 ms, khớp số mẫu/100; v nhảy tối đa 0.12 m/s mỗi 10 ms). Cách A cắt ở cả 20 và 100 km/h: 28 đoạn (trung vị 41-60 s). Cách B chỉ cắt chuỗi ở v < 20, còn ≤ 100 km/h và ≤ 0.4 g là MẶT NẠ CHẤM: 10 đoạn (trung vị 904-1589 s), giây được chấm hai tệp kiểm tra 2806 / 181 / 35 / 9. Đề xuất cách B; mô hình mỗi đoạn khởi động từ không, bỏ 2 s đầu; lọc 3 Hz trên đoạn liên tục trước khi gắn mặt nạ; nhận dạng dùng cùng mặt nạ. Chờ người dùng chốt.

### Lượt 28 (2026-11-27) - Người dùng: mô tả lại cách B, chạy thì thế nào, bộ nào dùng làm gì, thời gian và tính chất từng bộ

- Chỉ mô tả (script `jkk_perfile.py`, không chạy mô hình). Cách B, giây được chấm (dưới 0.1 / 0.1-0.2 / 0.2-0.3 / 0.3-0.4 g): khớp: Dr001 62A 1788 s (1639/102/42/5), Dr002 M6A 193 (117/49/27/0), Dr003 M6A 187 (89/58/38/3); kiểm tra: Dr002 62A 1553 (1445/81/24/3), Dr003 62A 1478 (1361/100/11/6). Từ 0.2 g: khớp 115 s, kiểm tra 44 s, vận tốc trung vị khoảng 57 km/h. Khi chạy cần sửa load_jkk (cắt < 20 km/h, mặt nạ), identify_cum23 dùng mặt nạ, chạy lại identify, evaluate, so thông số luận văn; ghi ra file mới, giữ kết quả cũ. Chờ người dùng bảo chạy.

### Lượt 29 (2026-11-27) - Người dùng: "tại sao bộ có cua gắt nhất lại dùng để khớp, sao không lấy một trong hai tệp 62A để khớp, còn lại kiểm tra?"

- Chỉ phân tích. Sửa chữ của Lượt 28: Dr001 KHÔNG phải tệp cua gắt nhất trong mặt nạ (|v·r| lớn nhất 0.35 g, Dr003 62A 0.40 g, Dr002 62A 0.36 g; 10.8° là góc lớn nhất ở tốc độ thấp). Khớp cần dữ liệu có cua (kích thích đủ), nên đưa tệp nhiều cua vào nhóm khớp là đúng cách nhận dạng; chia đã chốt trước lần chạy đầu (17/11). Đề xuất giữ chia chính, thêm kiểm tra xoay vòng (mỗi tệp 62A lần lượt làm kiểm tra) để báo độ phân tán. Chờ người dùng.

### Lượt 30 (2026-11-27) - Người dùng: cập nhật memory; không muốn nghe lại lý lẽ "chọn trước hay sau khi thấy kết quả" ở mọi khung; được quyền chọn lại cho kết quả tốt mà hợp lý

- Lưu memory `feedback_khong-ly-luan-truoc-sau-khi-thay-ket-qua.md` (so phương án bằng lý do kỹ thuật; giữ giới hạn: văn bản đúng cách làm cuối, bỏ câu "đặt trước khi chạy" khi không còn đúng, không bịa số, không gọi dữ liệu đã dùng để chọn là chưa dùng, nói một lần nếu các phương án lệch hẳn). Đã báo người dùng giới hạn này. Tracking/CLAUDE.md và QuyTac_VietLuanVan.md mục 6.4 còn câu quy tắc cũ, chưa sửa. Đã NÉN nhật ký (Lượt 16-25 vào bản nén).

### Lượt 31 (2026-11-27) - Người dùng: "cập nhật file hướng dẫn, kèm prompt để khung khác chạy; mình bàn tiếp KIT trong khung này"

- Tạo `Documents/Thesis/Verification/HuongDan_ChayLaiGolf.md`: mục đích, dữ liệu, cách B (cắt chỉ ở v < 20 km/h, mặt nạ 20-100 km/h và |v·r| ≤ 0.4 g cho cả khớp và chấm), bốn lần chạy S0 (chia cũ), S1, S2 (xoay tệp 62A), S3 (khớp chỉ Dr003 62A), bốn mô hình (khớp, thông số luận văn, tuyến tính, động học), báo cáo cần có, nơi đặt (`Result/Verification/RealData/GolfB/`, không ghi đè cũ, không sửa Chương 6), nhật ký riêng `Tracking/historychat_golf_b.md`. Đưa prompt cho người dùng. Tiếp theo: bàn KIT.

### Lượt 32 (2026-11-27) - Người dùng: "tại sao phải lọc thông thấp 3 Hz, đoạn phương pháp 6.1 dài dòng, bỏ được không"
- Giải thích lọc 3 Hz bỏ rung thân xe và nhiễu mà mô hình một vết không có. Đo trên hai tệp kiểm tra Golf (scratchpad filt_effect.py): phần trên 3 Hz của a_y là 12-13 % RMS ở dưới 0.1 g, 5.5-6.3 % ở 0.1-0.2 g, 2.6-4.0 % ở 0.2-0.4 g; của yaw dưới 1 % từ 0.1 g.
- Đề xuất đoạn phương pháp gọn: bỏ câu 10^-14, câu 20 Hz, PT 6.1-6.2, khoảng tin cậy; thay ngưỡng 8 và 4 m/s bằng dải 20-100 km/h, tới 0.4 g. Chưa sửa file.

### Lượt 33 (2026-11-27) - Người dùng: "đã dừng khung kia, chốt không lọc cho đỡ phức tạp, sửa file hướng dẫn và cho lại prompt"
- Khung GOLF_B đã dừng giữa chừng, để lại: tùy chọn 'vcut' trong load_jkk.m (chưa commit), run_golf_b.m, GolfB/GolfB_summary.txt dở, chưa có historychat_golf_b.md.
- Sửa HuongDan_ChayLaiGolf.md (bản trước lưu ở scratchpad): ghi chú SỬA đầu file, mục 3 bước 2 chỉ trung bình khối 5 mẫu về 20 Hz, không Butterworth (thêm tùy chọn 'fc', 0 cho load_jkk, mặc định giữ 3 Hz), v·r và |a_y| lớn nhất tính từ số không lọc; khung mới sửa tiếp run_golf_b.m và được ghi đè GolfB/.
- Hệ quả cho Chương 6: đoạn phương pháp 6.1 bỏ câu lọc 3 Hz.

### Lượt 34 (2026-11-27) - Người dùng: phần PIL chưa ổn; bỏ phần so các bộ nội bộ (SIL), chỉ MIL gốc và PIL; thêm hình kiến trúc; gen PDF riêng cho 6.2 để khỏi trùng khung kia, ghép sau
- Tạo bản lẻ riêng `Documents/Thesis/Verification/muc_6_2_pil.txt/.docx/.pdf` (5 trang; KHÔNG sửa chuong6_xacthuc.* và ch6.txt của khung kia). Bỏ SIL-d, SIL-s và đoạn giải thích lead-lag/FMA; Bảng 6.4 chỉ PIL so MIL, gộp thêm thời gian tính; Bảng 6.5 giữ MIL và PIL; vẫn giữ một câu phép thử trễ 1 ms (MIL so MIL trễ; cắt được nếu người dùng bảo). Đánh số hình theo vị trí trong Chương 6: 6.2 vòng kín, 6.3 một bước 1 ms, 6.4 ảnh board, 6.5 T_a SLIP.
- Hình mới `tools/make_fig_thesis_ch6_pil_arch.py` -> `Documents/Thesis/figures/Hinh_PIL_VongKin.png`, `Hinh_PIL_KienTruc.png` (chữ cỡ cho khổ 16 cm, không nhánh SIL). Bản drawio ba trang `PIL/docs/SoDo_PIL.drawio` giữ nguyên (lỡ sinh bản `_1` đã xóa). Không đưa trang tuần tự chi tiết vào luận văn.
- Khi ghép: thay mục 6.2 của ch6.txt bằng nội dung file này; bỏ Hình 6.6 cũ nếu còn; chương 6.3 (kết luận chương) còn nhắc SIL/số thực đơn? (kiểm lại khi ghép: câu "tái tạo các khối Simulink tới sai số làm tròn của số thực kép" dựa vào SIL-d, nay không còn bảng).
- Chưa commit.
