# Nhật ký khung VERIFY_P2 (Phần 2 kiểm chứng: PIL trên STM32F411, khung điều phối)

## TRẠNG THÁI HIỆN TẠI

- **Phần 2 (PIL) xong 2026-11-25.** Kết quả: `PIL/docs/KeHoach_PIL.md` mục 5.4, `Documents/Thesis/Verification/TheoDoi_KiemChung.md` mục 7; csv, hình ở `PIL/results/`. PIL so MIL vòng kín E_RMS lệch tối đa 0.083 %, S 0.054 %, thứ hạng không đổi; ctrl_step tối đa 13.2 µs; Flash 20 488 byte, RAM 2 016 byte.
- **Bản PIL mới nhất, người dùng đã duyệt: bản lẻ mục 5.2** `Documents/Thesis/Verification/muc5_2_PIL.txt/.docx/.pdf` (5 trang, số theo bản sáu chương; chỉ so PIL với MIL, không SIL, không thử trễ 1 ms). 5.2.1 cấu hình thử (Hình 5.2 cấu trúc hệ thử, Hình 5.3 ảnh board), 5.2.2 vòng dữ liệu (Hình 5.4), 5.2.3 phát lại cùng đầu vào và thời gian tính (Bảng 5.4, ba bộ), 5.2.4 vòng kín (Bảng 5.5 ba bộ; Hình 5.5 chỉ hiệu ΔT_a của MapPID trong SLIP). Chữ và số SINH bằng `tools/make_thesis_5_2.py` (sửa câu ở script, không sửa .txt); hình và `Documents/Thesis/figures/pil_5_2_numbers.csv` sinh bằng `tools/make_fig_thesis_pil.m` (nhãn `make_fig_thesis_pil_labels.json`) -> `Hinh_PIL_CauTruc.png`, `Hinh_PIL_VongDuLieu.png`, `Hinh_PIL_SLIP.png`.
- **Chưa gộp:** `draft/v3/ch5.txt` (khung THESIS) mục 5.2 hiện lấy từ bản 6.2 CŨ hơn (`muc_6_2_pil.txt`, Lượt 34: Hình 5.3 vòng kín, 5.4 một bước dùng `Hinh_PIL_VongKin.png`, `Hinh_PIL_KienTruc.png`, Hình 5.5 ba bộ `Hinh_6_5_PIL_SLIP.png`). Khi gộp: thay bằng nội dung `muc5_2_PIL.txt`; kiểm lại số hình 5.x theo 5.1 cuối cùng, (4.10), (4.12), (3.9), (3.22), (3.23), (3.30), (3.33), Bảng 3.1; thêm MIL, UART, CRC vào danh mục viết tắt. Bản `muc_6_2_pil.*` và `chuong6_xacthuc.*` giữ nguyên.
- **Chương 6 cũ (bản lẻ)** `chuong6_xacthuc.*`, nguồn `draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt`. Việc 6.1 (Golf cách B không lọc, IONIQ 5, bỏ hệ số không đủ lái, rút đoạn phương pháp, bảng thông số luận văn so Golf) đã chuyển cho khung VERIFY_P1 / GOLF_B; hướng dẫn `Documents/Thesis/Verification/HuongDan_ChayLaiGolf.md`.
- Sơ đồ `PIL/docs/SoDo_PIL.drawio` (3 trang): đề xuất vẽ lại gọn, chờ bảo. Board đang chạy firmware PIL; Flash gốc ở `PIL/docs/backup/board_flash_original.bin` (không trong git); chạy thật chỉ nối TX/RX, không GND.
- Memory (Lượt 30): không dùng lý lẽ "trước/sau khi thấy kết quả"; Tracking/CLAUDE.md và QuyTac_VietLuanVan.md 6.4 còn câu quy tắc cũ, chưa sửa.
- **Gói K1 (PIL thời gian thực, góp ý 28/11, `Documents/Thesis/KeHoach_GopY_2811.md`):** kế hoạch ở `PIL/docs/KeHoach_PIL.md` mục 11 (29/11), CHƯA LÀM; chờ người dùng chốt mục 11.8 (phương án cấp dữ liệu B hay A, dụng cụ đo, pacer minh họa, bậc 4 để sau 04/12, hạn mượn board). Nộp bản lẻ 03/12 tối, quyết định giữ hay bỏ 5.2 ngày 04/12.
- Bản lẻ 5.2 không nhắc kích thước gói tin, CRC, tốc độ baud (người dùng chốt 28/11); vẫn giữ UART, USART2, chân PA2/PA3 và bộ nhớ Flash/RAM bằng byte.
- Treo: hỏi người dùng Bảng 5.4, 5.5 giữ ba bộ hay chỉ MapPID (đang giữ ba bộ); khi gộp sửa ch1 1.6 và chương kết luận ("chưa có thử nghiệm phần cứng"); trả board (nạp lại Flash gốc); ba chỗ yếu của giao thức PIL chưa sửa; quay video board chưa có; chữ cũ ở KeHoach_PIL (mục 1 "Chưa commit", mục 5.4 số bảng/hình cũ), TheoDoi_KiemChung dòng 12 ("Phần 2 chưa làm"), nhật ký PIL_SIM (T_a_lim chờ quyết, đã chốt phương án A).

## BẢN NÉN

Nén lần cuối: Lượt 41. Bản đầy đủ trước khi nén: `Desktop/Adaptive-EPS_backup_2026-11-28_historychat_verify_p2/` (các lần trước: `..._2026-11-27_historychat_verify_p2_lan3/`, `..._2026-11-27_historychat_verify_p2/`, `..._2026-11-25_historychat_verify_p2/`).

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

**Lượt 26-33 (27/11): dữ liệu Golf (JKK), cách B, hướng dẫn chạy lại.**
- Dữ liệu Golf: 36 file, chỉ 5 file Dr001-003 dùng được (rawData 100 Hz, 12 278 s); 30 file Dr004-023 góc bánh và mô-men lái bằng 0; 1 file chỉ có `segment`. File gốc liên tục (GPS_time bước 0 hoặc 50 ms). Lọc 20-100 km/h còn 5 224 s (43 %); góc bánh 99 % dưới 3.4°, lớn nhất 11.8°.
- Chốt cách B: chỉ cắt chuỗi ở v < 20 km/h (10 đoạn, trung vị 904-1589 s), còn ≤ 100 km/h và |v·r| ≤ 0.4 g là MẶT NẠ chấm và khớp; mỗi đoạn khởi động từ không, bỏ 2 s đầu. Chia tệp: khớp Dr001 62A (1788 s) + Dr002, Dr003 M6A; kiểm tra Dr002 62A (1553 s), Dr003 62A (1478 s). Sửa chữ: Dr001 không phải tệp cua gắt nhất (|v·r| lớn nhất 0.35 g; Dr003 62A 0.40 g); đề xuất thêm kiểm tra xoay vòng.
- Lượt 30: lưu memory `feedback_khong-ly-luan-truoc-sau-khi-thay-ket-qua.md` (so phương án bằng lý do kỹ thuật; văn bản đúng cách làm cuối, không bịa số).
- Lượt 31: tạo `Documents/Thesis/Verification/HuongDan_ChayLaiGolf.md` (bốn lần chạy S0-S3, bốn mô hình, nơi ghi `Result/Verification/RealData/GolfB/`, nhật ký `historychat_golf_b.md`) kèm prompt cho khung khác.
- Lượt 32-33: lọc 3 Hz bỏ rung thân xe và nhiễu (phần trên 3 Hz của a_y 12-13 % RMS dưới 0.1 g, 2.6-4.0 % ở 0.2-0.4 g); người dùng chốt KHÔNG lọc, chỉ trung bình khối 5 mẫu về 20 Hz (tùy chọn 'fc', 0 cho load_jkk); khung GOLF_B dừng giữa chừng để lại tùy chọn 'vcut', run_golf_b.m. Hệ quả: đoạn phương pháp 6.1 bỏ câu lọc 3 Hz.

**Lượt 34-36 (27/11 tối; laptop và PC chạy SONG SONG): bản lẻ 6.2 rồi bản lẻ 5.2.**
- Lượt 34 (laptop, đã push c3e0736): bản lẻ `muc_6_2_pil.txt/.docx/.pdf` (chỉ MIL so PIL, bỏ SIL-d, SIL-s; còn một câu thử trễ 1 ms); hình `tools/make_fig_thesis_ch6_pil_arch.py` -> `Hinh_PIL_VongKin.png`, `Hinh_PIL_KienTruc.png`. Khung THESIS đã đưa bản này vào `draft/v3/ch5.txt` mục 5.2.
- Lượt 35 (PC; trên PC đánh số 34): chỉ đọc repo, báo tình trạng (PC lúc đó chưa có Lượt 34 của laptop); ghi các chữ cũ ở KeHoach_PIL, TheoDoi_KiemChung, PIL_SIM (xem Treo).
- Lượt 36 (PC; số 35): người dùng bảo chỉ so PIL với MIL, bỏ bước giữa, thêm hình kiến trúc và vòng dữ liệu, làm bản riêng là 5.2. Tạo `muc5_2_PIL.*` bằng `tools/make_thesis_5_2.py` + `tools/make_fig_thesis_pil.m` (hai sơ đồ MATLAB, nhãn json). Trung vị xung PID in 0.15 N·m (tính 0.1549; bản cũ ghi 0.16). Ghi rõ seed 99999 là một trong năm seed của Chương 4. Bài học: heredoc qua Bash làm mất dấu gạch ngược khi sửa chuỗi TeX trong json, dùng Write/Edit.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 37 (2026-11-27, PC; trên PC đánh số 36) - Người dùng: Hình 5.5 chưa rõ, không thấy khác biệt, "suy nghĩ cách vẽ hình khác"

- Chỉ vẽ nháp trong `scratch/pil_fig/` (stats.py, runlen.py, draft_figs.m), chưa sửa bản 5.2. Lý do không thấy: trung vị |PIL - MIL| dưới 0.001 N·m, 81-98 % mẫu vòng kín dưới 0.01 N·m, vẽ chồng 100 s thì hai đường trùng.
- A: cửa sổ 0.6 s quanh sai lệch lớn nhất mỗi bộ trong SLIP, MIL vòng tròn, PIL chấm, kèm hiệu (thấy rõ từng mẫu lệch). B: hiệu T_a,cmd khi cùng đầu vào 100 s (Map, MapPID cỡ 1e-3, PID cỡ 1e-5 N·m, bị chặn, không trôi). C: phân bố tích lũy |PIL - MIL| (khó đọc hơn). Đề xuất A; B thêm vào 5.2.3 nếu muốn.
- Phát hiện: Map và PID các đoạn lệch trên 0.05 N·m hầu hết chỉ một mẫu 10 ms (dài nhất 3); MapPID dài nhất 21 mẫu và sau xung 0.80 N·m ở 42.15 s còn lệch cỡ 0.1 N·m tới khoảng 44 s. Câu "chỉ khác ở những xung ngắn" (lấy từ bản cũ) chưa đúng cho MapPID.

### Lượt 38 (2026-11-27, PC; số 37) - Người dùng: "trông hình A nó AI quá, không được tự nhiên"

- Vẽ nháp lại `scratch/pil_fig/A2_kieu_chuong4.png` (draft_a2.m) theo đúng kiểu hình kết quả Chương 4 (Hình 4.6): trái toàn kịch bản có vạch chấm chỉ đoạn phóng đại, phải phóng đại 7.65-8.25 s; MIL nét đứt xám đậm, PIL nét liền màu bộ, font mặc định MATLAB, không marker. Đoạn này chọn là đoạn 0.6 s mà bộ lệch ít nhất trong ba bộ vẫn lệch rõ (Map 0.19, PID 0.17, MapPID 0.26 N·m). Chưa thay vào bản 5.2, chờ chọn.
- Bài học: hình mới theo đúng kiểu hình sẵn có của luận văn, không dùng vòng tròn, chấm, stem, tiêu đề từng ô.

### Lượt 39 (2026-11-27, PC; số 38) - Người dùng: "đường có màu che hết đường đen, còn thấy gì đâu; phần này làm 1 bộ MapPID thôi là được" (gửi hai lần)

- Vẽ nháp `scratch/pil_fig/A3_mappid.png` (draft_a3.m): chỉ MapPID, SLIP; (a) toàn kịch bản, (b) phóng đại 41.95-42.45 s quanh sai lệch lớn nhất 0.80 N·m, (c) hiệu PIL trừ MIL cả kịch bản. MIL nét liền dày nằm dưới, PIL nét đứt mảnh nằm trên nên cả hai thấy được. Chưa thay vào bản 5.2.
- Đã hiểu "1 bộ MapPID" áp cho HÌNH; hỏi người dùng bảng 5.4, 5.5 giữ ba bộ hay bỏ (đề xuất giữ vì Chương 1 hứa chạy mã ba bộ).

### Lượt 40 (2026-11-27, PC; số 39) - Người dùng: "giữ lại cái hiệu là được rồi, 2 cái trên trông xấu mà không có nhiều ý nghĩa"

- Đã thay Hình 5.5 trong `make_fig_thesis_pil.m` (một ô: hiệu PIL trừ MIL của MapPID, SLIP, font mặc định như hình Chương 4), sửa đoạn mô tả trong `make_thesis_5_2.py` (81 % mẫu dưới 0.01 N·m; xung lớn nhất 0.80 N·m quanh giây 42 rồi còn lệch cỡ 0.1 N·m đến giây 44; một mức lượng tử cho 0.28 N·m, 118 trong 164 xung cao hơn 0.15 N·m nằm 0.24-0.32), dựng lại docx, pdf 5 trang, Word 0 vấn đề. Bỏ câu về xung của Map, PID.
- Hình nên đơn giản, một ý một hình; người dùng không thích hình chồng hai đường trùng nhau.
- Người dùng bảo "cập nhật file tracking riêng cho khung này, để tôi làm tiếp cho laptop" thì PC hết hạn mức; các file của Lượt 35-40 không được commit trên PC, chỉ còn bản chép phiên chat `Documents/Thesis/temp_tracking/C5.2` (commit d230f62).

### Lượt 41 (2026-11-28, laptop) - Người dùng: "bạn là khung C5.2 PiL, hôm qua làm trên PC nhưng chưa push, đọc tracking và repo, làm những gì có trong tracking mà repo chưa có"

- Đọc bản chép `Documents/Thesis/temp_tracking/C5.2` và repo. Repo có tới Lượt 34 (laptop); phần của phiên PC chưa có. Dựng lại từ nội dung trong bản chép (không chạy lại mô phỏng hay board, chỉ vẽ hình và sinh chữ từ `PIL/results/`): `tools/make_fig_thesis_pil_labels.json`, `tools/make_fig_thesis_pil.m`, `tools/make_thesis_5_2.py`; chạy MATLAB rồi dựng `muc5_2_PIL.txt/.docx/.pdf` (5 trang, Word 0 vấn đề, đã xem trang 4-5). Số khớp phiên PC: 81.2 %, 0.80 N·m, 118/164, một mức 0.28 N·m, E_RMS 0.083 %, S 0.054 %, 13.2 µs.
- ĐỔI so phiên PC: hình kiến trúc của 5.2 đổi tên `Hinh_PIL_KienTruc.png` thành `Hinh_PIL_CauTruc.png`, vì tên cũ là hình một bước của bản 6.2 laptop, đang được `muc_6_2_pil.txt` và `draft/v3/ch5.txt` dùng; ghi đè sẽ làm sai hai file đó (trên PC không thấy xung đột vì PC chưa có Lượt 34 của laptop).
- Dựng lại theo ý, không nguyên chữ: bốn chỗ sửa nhỏ mà bản chép chỉ ghi "Modified" không kèm nội dung: (1) json: tên board bỏ chữ "Board", thêm `\rm` sau năm tiêu đề đậm của hình vòng dữ liệu (đúng ý script sửa lỗi trên PC); (2) câu cuối 5.2.2 thành "Thứ tự này cho cùng giá trị tích phân như khối Simulink, nên không tạo thêm khác biệt giữa PIL và MIL"; (3) 5.2.4 dẫn E_RMS (4.10) và Δ theo (4.12) với A là PIL, B là MIL; (4) thêm câu "PIL chỉ chạy với seed 99999, một trong năm seed của Chương 4...". Các bản nháp `scratch/pil_fig/` không dựng lại (không commit, chỉ để chọn hình).
- Kinh nghiệm từ khung khác (THESIS Lượt 21, cùng sáng nay trên laptop): khung THESIS cũng khôi phục phiên PC song song, giữ ch4 của laptop, đánh số lại lượt trùng và ghi rõ không đụng `muc5_2_PIL.*`, hình PIL; khung VERIFY_P1 đang dựng `muc_5_1_*`. `draft/v3/ch5.txt` mục 5.2 vẫn lấy từ bản 6.2 cũ, nên khi gộp phải thay bằng `muc5_2_PIL.txt` (ghi ở TRẠNG THÁI). Bài học: hai máy chạy song song cùng một khung thì đánh số lượt trùng; khi gộp đánh số lại và ghi số gốc; commit chỉ đúng file của khung mình.
- Đã NÉN nhật ký (Lượt 26-36 vào bản nén; sao lưu bản đầy đủ kèm các lượt PC ở `Desktop/Adaptive-EPS_backup_2026-11-28_historychat_verify_p2/`). Chưa commit.

### Lượt 42 (2026-11-28, laptop) - Người dùng: "gen ra pdf và docx cho tôi"
- Dựng lại `muc5_2_PIL.txt/.docx/.pdf` từ `tools/make_thesis_5_2.py` (5 trang, Word 0 vấn đề), không đổi nội dung.

### Lượt 43 (2026-11-28, laptop) - Người dùng: không muốn nhắc byte; thầy hỏi vì sao 26 và 20 byte, CRC là gì thì khó trả lời; "trả lời thôi, chưa làm gì"
- Chỉ trả lời: 26/20 byte chỉ là tổng các trường của giao thức (mục 4.3), không có lý do thiết kế đáng nói; CRC là CRC-16/CCITT-FALSE, kiểm bằng chuỗi "123456789" ra 0x29B1, chỉ cần một câu "mỗi gói có mã kiểm tra, nên chênh lệch không do lỗi truyền". Đề xuất bốn việc (bỏ byte ở hình, bỏ CRC ở hình, thay câu CRC ở 5.2.2, tùy chọn bỏ UART, chân, baud).

### Lượt 44 (2026-11-28, laptop) - Người dùng: "làm 1 2 3, giữ 4, nhưng bỏ baud rate"
- `make_fig_thesis_pil_labels.json`: "Gói gửi", "Gói trả" (bỏ 26/20 byte), "mã kiểm tra" (bỏ CRC), ô bước 3 "kiểm tra gói". `make_thesis_5_2.py`: 5.2.1 bỏ "tốc độ 921 600 baud"; 5.2.2 thay câu giải thích CRC bằng "Mỗi gói có mã kiểm tra, nên chênh lệch giữa PIL và MIL không do lỗi truyền. Chip kiểm tra gói, ...". Chạy lại MATLAB và dựng docx, pdf (5 trang, Word 0 vấn đề); `.txt` không còn CRC, baud, 26/20 byte. Giữ số Flash/RAM bằng byte ở 5.2.3 (là bộ nhớ, không phải gói tin; hỏi người dùng có đổi sang phần trăm không).

### Lượt 45 (2026-11-29, laptop) - Người dùng: "đọc KeHoach_GopY_2811.md, làm phần của verify_p2, lên kế hoạch chi tiết, chưa làm, đề xuất các phương án hợp lý ghi vào file kế hoạch PIL"
- Viết `PIL/docs/KeHoach_PIL.md` mục 11 (gói K1, PIL thời gian thực) và thêm dòng K1 vào bảng trạng thái mục 1 (sửa luôn dòng cũ "Chưa commit gì trong PIL/", thật ra đã commit ở 4936c9b). Không sửa firmware, không chạy board.
- Căn cứ đo lại từ dữ liệu có sẵn (chỉ đọc): `PIL_replay_Map_SLIP_s99999.mat` trường `tin`: cả 100 001 lượt gửi nhận dài hơn 1 ms (trung bình 1.98, p99 2.31, p99.99 5.73, lớn nhất 11.1 ms), nên pacer 1 ms với đối tượng trên máy tính không giữ được nhịp; giấy phép Simulink Desktop Real-Time có (`license('test','Real-Time_Win_Target')` = 1), lõi chưa cài.
- Nội dung: bốn bậc (1 phát lại thời gian thực trong ngắt TIM2 1 kHz, đo DWT; 2 đo độc lập bằng chân PD13 và logic analyzer; 3 có tải; 4 vòng kín trên chip, để sau 04/12); bốn phương án cấp dữ liệu (B truyền liên tục qua DMA vào bộ đệm 2 048 bước, ĐỀ XUẤT; A nạp đoạn vào Flash sector 5-7, khoảng 24 s float32, làm phương án lùi; C nạp RAM, không đề xuất; P pacer minh họa); kiểm tính đúng bằng so TỪNG BIT với phát lại chờ từng bước; lịch 30/11-04/12; năm câu cần chốt (mục 11.8).
- Kinh nghiệm từ khung khác (THESIS Lượt 31): người dùng cân nhắc gộp K2 và K3 vào một khung và giao K5 cho THESIS; không ảnh hưởng quyền sở hữu file của K1. Bài học lặp lại: heredoc qua Bash vỡ với nội dung dài nhiều dấu nháy, ghi bằng Write rồi nối.
- Chưa commit.

### Lượt 46 (2026-11-29, laptop) - Người dùng: hỏi MATLAB chạy thời gian thực được không, khối pacer có khả thi không; MATLAB crack, chỉ cài được toolbox dạng zip; đã chạy `sldrtkernel -install` và khởi động lại; máy SẬP khi tôi chạy mô hình thử, "phân tích lỗi, chưa chạy gì thêm"
- Trả lời: lõi Simulink Desktop Real-Time có sẵn trong `toolbox/sldrt` (rtwtkrnl.sys, sldrtkernel.exe), không tải gì; giấy phép `Real-Time_Win_Target` = 1. Người dùng cài xong: dịch vụ RTWTKRNL đang chạy, lõi bản 5.16.0. Khối "Real-Time Synchronization" có tham số SampleTime, MaxMissedTicks, ShowMissedTicks, YieldWhenWaiting.
- Tôi chạy script thử `scratchpad/rtcheck/rt_check.m`: phần 1 chế độ thường (khối Real-Time Synchronization 1 ms, đo nhịp bằng tic/toc) chạy XONG (kết quả in ra bị mất vì sập máy); phần 2 dựng mô hình nhỏ bằng `sldrt.tlc` (kernel mode, external mode): dựng xong 12:00:09-12:00:13 (`rtcheck_kn.rxw64`), ngay khi kết nối hoặc bắt đầu chạy thì máy màn hình xanh và tự khởi động lại.
- Phân tích (chỉ đọc nhật ký Windows): bugcheck 0x50 PAGE_FAULT_IN_NONPAGED_AREA, tham số (0xffffdc8a43718610, 0x11, 0xffffdc8a43718610, 0x2): lỗi khi THỰC THI lệnh tại một địa chỉ không được phép thực thi, địa chỉ lỗi trùng địa chỉ lệnh. Dump `C:\Windows\Minidump\112926-29046-01.dmp` (cần quyền quản trị để đọc, chưa phân tích). Nhật ký khởi động ghi Secure Kernel chạy với HvciEnabled, HvciStrictMode (Memory Integrity bật), Hyper-V chạy. Suy luận (chưa xác nhận bằng dump): ở kernel mode, driver nạp mã của mô hình vào bộ nhớ nhân rồi nhảy vào chạy; HVCI cấm thực thi bộ nhớ như vậy nên sinh lỗi trang khi thực thi. Không phải lỗi phần cứng hay do bản crack (lần sập 02/10 khác kiểu: lỗi đọc).
- Hệ quả cho K1: kernel mode KHÔNG dùng trên máy này nếu chưa tắt Memory Integrity; mà vòng kín PIL cũng không dựng được ở kernel mode (khối MATLAB Function gọi `pil_step` bằng `coder.extrinsic` không sinh mã được). Chế độ thường (pacer) là đường dùng được cho minh họa P. Lưu memory `sldrt-kernel-mode-crash`.
- Bài học: không chạy thứ nạp driver nhân (kernel mode) khi chưa hỏi người dùng; chạy riêng từng phần để không mất kết quả phần đã xong.

### Lượt 47-48 (2026-11-29, laptop) - Người dùng: "giải thích kĩ hai mode, ảnh hưởng kết quả, chạy được chế độ thường thì cần kernel mode làm gì"; rồi chốt mục tiêu: "khi triển khai trên xe thực tế thì khác MIL thế nào, có chấp nhận được không, những gì sẽ khác hoặc trễ; ý thời gian thực của thầy chỉ để trả lời câu hỏi này, vì MIL chạy theo step time của MATLAB"
- Lượt 47 chỉ trả lời: chế độ thường (mô hình chạy trong MATLAB, pacer chờ đủ 1 ms thật, Windows có thể chen) và kernel mode (sinh mã C, chạy trong nhân theo ngắt, không chạy được khối `coder.extrinsic`, .NET). Nhận là chạy kernel mode lúc thử là THỪA. Thời gian thực không đổi số tính ra, chỉ đổi lúc tính; PIL chờ từng bước thêm pacer vẫn trùng MIL, chỉ lộ ra trễ nhịp; kết quả chỉ đổi khi dữ liệu đến muộn (như phép thử trễ 1 ms).
- Lượt 48: viết lại mục tiêu K1 thành bản 2: thêm `PIL/docs/KeHoach_PIL.md` mục 11.0 (đổi tên mục 11 thành "Triển khai trên xe khác MIL thế nào"): bảng khác biệt D1-D8 (mã và số học: đã có; thời gian tính và độ đều chu kỳ: bậc 1-3 trên chip; trễ vòng phản hồi T_s: quét `ctrl_delay` 0-10 ms, lý do: các trễ nối tiếp trong vòng T_s cộng lại; CAN v, a_y: quét `sens_Tupd_*` 10-100 ms làm cách gần đúng; cảm biến thật thuộc K2; đối tượng khác thuộc K3; mất khung CAN, chẩn đoán, ISO 26262, giới hạn dòng chỉ nêu). "Chấp nhận được" theo đúng quy tắc Chương 4 (nhỏ hơn độ phân tán theo seed, đặt cạnh JND 10.2-18 % [26], thứ hạng giữ, không dao động); D4, D5 báo dạng mức trễ chịu được. Phần B mới (quét trễ trong MIL, khoảng 81 lần chạy, `PIL/results/delay_sweep/`); pacer đổi vai thành chỉ ra giới hạn của bộ thử. Sửa lịch 11.7 và thêm câu chốt 3b, 3c ở 11.8. Giá trị thực tế của SENT, ADC, chu kỳ CAN còn [CẦN NGUỒN] (`sensors.json` tự ghi 10 ms là giả định).
- Chưa chạy gì, chưa commit.

### Lượt 49 (2026-11-29, laptop) - Người dùng: "đã quét độ trễ thì cần gì board; trễ chỉ là một yếu tố, cân nhắc các yếu tố có thể làm lệch MIL và HIL, lập bảng theo độ quan trọng, phương án kiểm, độ khả thi"
- Thêm `PIL/docs/KeHoach_PIL.md` mục 11.0b: 15 yếu tố xếp ba mức. Cao: người lái thật nắm vô-lăng (MIL lái bằng nguồn góc, khả thi thấp, chỉ nêu), trễ tổng vòng T_s (`ctrl_delay`), động cơ chậm hoặc yếu (`motor_wm`, `act_gain_mult`, biến có sẵn), lệch a_y và v, lệch không T_s (cần bản chép model trong PIL/models, mức lệch CẦN NGUỒN). Trung bình: lọc T_s trong ECU (gộp vào trễ), CAN (`sens_Tupd_*`), bộ giải bước cố định của máy HIL (SimulationInput), nhiễu (K2), đối tượng (K3). Thấp: số học (đã có), thời gian tính, độ rung chu kỳ (cần board), khe hở hộp giảm tốc, phần mềm ECU (chỉ nêu).
- Trả lời: board chỉ trả lời các yếu tố phía ECU, là các yếu tố ít rủi ro nhất; vẫn cần để có số đo thật và để đặt cạnh mức trễ chịu được, nhưng đề xuất làm board bậc 1 bằng phương án A (đơn giản), dồn thời gian vào kiểm bằng MIL. Kiểm các biến có sẵn: `load_actuator.m` gán `motor_wm`, `act_gain_mult`, `ctrl_delay`; `make_cases.m` ghi người lái là nguồn góc độc lập bộ điều khiển.
- Chưa chạy gì, chưa commit.

### Lượt 50 (2026-11-29, laptop) - Người dùng: "từ bảng, cân nhắc thời gian tới 4/12 nên chạy phần nào; phải có phần thầy gợi ý vì trực quan; không dùng MATLAB được thì dùng môi trường mô phỏng khác được không; phần thầy gợi ý trả lời được rủi ro nào"
- Thêm `KeHoach_PIL.md` mục 11.0c: phần thầy gợi ý làm thành vòng kín thời gian thực RT (đối tượng trên máy tính theo đồng hồ thật bằng Real-Time Synchronization chế độ thường hoặc Simulation Pacing; bộ điều khiển trên chip theo ngắt 1 kHz của chip; hai bên không chờ nhau, chip gửi kèm số bước của đầu vào đã dùng để đo trễ hiệu dụng). RT trả lời hạng 2 (trễ thật của bộ thử, và kiểm mô hình MIL cộng trễ), 11, 12, 13, thêm yếu tố hai đồng hồ không đồng bộ; không trả lời hạng 1, 3, 4, 5, 7, 8.
- Rủi ro lớn nhất: Simulink tự tốn 0.54-0.91 ms mỗi bước (`historychat_pil_sim.md` Lượt 1), sát 1 ms; làm phép thử chặn G0 trước (sil_d, bước cố định, pacer, không board). Môi trường khác (Python, Modelica) không đề xuất: phải viết và kiểm lại đối tượng. Lịch: 29/11 G0; 30/11 firmware RT, đêm quét ctrl_delay; 01/12 chạy RT, quay video, đêm quét động cơ và CAN; 02/12 phân tích, bộ giải bước cố định nếu kịp; 03/12 viết, nộp. Bỏ: hạng 1, 4, 5, 14, 15 (giới hạn), phương án A và B của phát lại.
- Chưa chạy gì, chưa commit.
