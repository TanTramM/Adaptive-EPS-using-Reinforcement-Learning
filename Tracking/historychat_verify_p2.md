# Nhật ký khung VERIFY_P2 (Phần 2 kiểm chứng: PIL trên STM32F411, khung điều phối)

## TRẠNG THÁI HIỆN TẠI

- **Gói K1 (phép đo xong 01/12):** chip chạy phần điều khiển của ECU, T_s 1 ms, v và a_y 10 ms, không ai chờ ai. 15 lần 100 s không lỡ nhịp (1 501 408 nhịp); trễ TB 2.1-2.8 ms, lớn nhất 6 ms; chip lệch số kép tối đa 0.0014 N·m; E_RMS so MIL +0.09 đến +5.5 %, so MIL có trễ không quá 1.7 %; thứ hạng E giữ, S giữ trừ PID/MapPID ở SLIP (cách 1 %, đảo 1/3 lần).
- **Chờ người dùng:** duyệt 5.2 bản 5 (04/12); đưa `PIL/docs/CauCanSua_LuanVan.md` cho khung luận văn (ch5.txt 5.3, ch6, Phụ lục B còn câu cũ); commit (thay đổi 04/12 chưa commit); video board.
- **Kết quả cũ, chỉ để tra:** `PIL/results/rt/` (bản 1), `PIL/results/sweep/` (quét trễ, không còn trong luận văn).
- **Mục 5.2** `Documents/Thesis/draft/ch5/ch5_2/` (bản 5, 04/12: 5 trang, câu liền mạch, 4 đề mục, Hình 5.2-5.5, Bảng 5.4-5.6, CHƯA duyệt): số `tools/make_tables_thesis_pil_ecu.py` và `PIL/matlab/count_pil_saturation.m`; hình `tools/make_fig_thesis_pil_ecu.m`. 04/12 `build_thesis.py` dừng vì không còn `draft/ch1/ch1.txt`; dựng 5.2 thẳng bằng `txt2docx.py --thesis` + `docx2pdf_word.py`. Khi build chung chạy lại được thì nó ghi đè `luanvan.txt`, phải giữ lại. Không nhắc kích thước gói tin, CRC, baud. Bản 3 (8 trang) ở commit 8c200939.
- **PIL chờ từng bước (25/11):** số đo còn ở `PIL/results/`, KeHoach_PIL 5.4; đã BỎ khỏi luận văn.
- **Board** đang chạy firmware 01/12 11:14 (chế độ ECU và hai chế độ cũ; Flash 24 264, RAM 3 292 byte); Flash gốc `PIL/docs/backup/board_flash_original.bin` (không trong git), nạp lại trước khi trả; chỉ nối TX/RX, không GND.
- **Treo:** đo PD13 bằng dụng cụ ngoài; sơ đồ `PIL/docs/SoDo_PIL.drawio` (cũ, đề xuất vẽ lại, chờ bảo); MATLAB sập heap corruption chưa rõ nguyên nhân (đợt 01/12 không gặp); tín hiệu MIL ở `D:/tmp/pil_rt` (PC, ngoài repo).
- Memory (Lượt 30): không dùng lý lẽ "trước/sau khi thấy kết quả".

## BẢN NÉN

Nén lần cuối: Lượt 61. Bản đầy đủ trước khi nén: `Desktop/Adaptive-EPS_backup_2026-12-01_historychat_verify_p2/` (các lần trước: `..._2026-11-29_historychat_verify_p2/`, `..._2026-11-28_historychat_verify_p2/`, `..._2026-11-27_historychat_verify_p2_lan3/`, `..._2026-11-27_historychat_verify_p2/`, `..._2026-11-25_historychat_verify_p2/`).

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
- Lượt 31: tạo `HuongDan_ChayLaiGolf.md` (không tìm thấy trong repo 2026-11-29, hỏi người dùng) (bốn lần chạy S0-S3, bốn mô hình, nơi ghi `Result/Verification/RealData/GolfB/`, nhật ký `historychat_golf_b.md`) kèm prompt cho khung khác.
- Lượt 32-33: lọc 3 Hz bỏ rung thân xe và nhiễu (phần trên 3 Hz của a_y 12-13 % RMS dưới 0.1 g, 2.6-4.0 % ở 0.2-0.4 g); người dùng chốt KHÔNG lọc, chỉ trung bình khối 5 mẫu về 20 Hz (tùy chọn 'fc', 0 cho load_jkk); khung GOLF_B dừng giữa chừng để lại tùy chọn 'vcut', run_golf_b.m. Hệ quả: đoạn phương pháp 6.1 bỏ câu lọc 3 Hz.

**Lượt 34-36 (27/11 tối; laptop và PC chạy SONG SONG): bản lẻ 6.2 rồi bản lẻ 5.2.**
- Lượt 34 (laptop, đã push c3e0736): bản lẻ `muc_6_2_pil.txt/.docx/.pdf` (chỉ MIL so PIL, bỏ SIL-d, SIL-s; còn một câu thử trễ 1 ms); hình `tools/make_fig_thesis_ch6_pil_arch.py` -> `Hinh_PIL_VongKin.png`, `Hinh_PIL_KienTruc.png`. Khung THESIS đã đưa bản này vào `draft/v3/ch5.txt` mục 5.2.
- Lượt 35 (PC; trên PC đánh số 34): chỉ đọc repo, báo tình trạng (PC lúc đó chưa có Lượt 34 của laptop); ghi các chữ cũ ở KeHoach_PIL, TheoDoi_KiemChung, PIL_SIM (xem Treo).
- Lượt 36 (PC; số 35): người dùng bảo chỉ so PIL với MIL, bỏ bước giữa, thêm hình kiến trúc và vòng dữ liệu, làm bản riêng là 5.2. Tạo `muc5_2_PIL.*` bằng `tools/make_thesis_5_2.py` + `tools/make_fig_thesis_pil.m` (hai sơ đồ MATLAB, nhãn json). Trung vị xung PID in 0.15 N·m (tính 0.1549; bản cũ ghi 0.16). Ghi rõ seed 99999 là một trong năm seed của Chương 4. Bài học: heredoc qua Bash làm mất dấu gạch ngược khi sửa chuỗi TeX trong json, dùng Write/Edit.

**Lượt 37-40 (27/11, PC): Hình 5.5 qua bốn lần chỉnh.** Hình 5.5 bị chê không thấy khác biệt; thử ba bản nháp (phóng to quanh sai lệch lớn nhất; hiệu khi cùng đầu vào; phân bố tích lũy), rồi bản kiểu Chương 4 (bị chê "AI"), rồi bản chỉ MapPID ba ô (bị chê hai đường che nhau). Người dùng chốt chỉ giữ ô hiệu PIL trừ MIL của MapPID trong SLIP. Phát hiện: lệch trên 0.05 N·m của Map và PID hầu hết chỉ một mẫu; MapPID dài nhất 21 mẫu, sau xung 0.80 N·m ở 42.15 s còn lệch cỡ 0.1 N·m tới 44 s. Đoạn mô tả 5.2.4 sửa theo.
**Lượt 41-46 (28-29/11, laptop): khôi phục bản 5.2 từ bản chép, rồi gói K1.** Dựng lại `muc5_2_PIL.*` từ `make_thesis_5_2.py` và `make_fig_thesis_pil.m`; hình kiến trúc đổi tên `Hinh_PIL_CauTruc.png` để không đè hình của bản 6.2 laptop; bỏ tên gói tin, CRC, tốc độ baud (chốt 28/11); Word 0 vấn đề. Lượt 45-46: viết `PIL/docs/KeHoach_PIL.md` mục 11 (gói K1, PIL thời gian thực: bốn bậc, bốn phương án cấp dữ liệu, đề xuất B bằng DMA). Thử Simulink Desktop Real-Time kernel mode trên laptop: máy sập (bugcheck 0x50, HVCI bật); chế độ thường (pacer) là đường dùng được; không nạp driver nhân khi chưa hỏi. Bài học: heredoc vỡ khi nội dung dài nhiều dấu nháy, ghi bằng Write rồi nối.
**Lượt 47-50 (29/11, laptop): đặt lại câu hỏi và lập kế hoạch K1 (các bản cũ của mục 11, đã thay bằng bản 2).** Chế độ thường (pacer chờ đủ 1 ms thật, Windows có thể chen) và kernel mode (sinh mã chạy trong nhân, không chạy khối `coder.extrinsic`, .NET); thời gian thực không đổi số tính ra, chỉ đổi lúc tính. Người dùng chốt câu hỏi: triển khai trên xe khác MIL thế nào, có chấp nhận được không. Lập bảng 15 yếu tố xếp ba mức (cao: người lái, trễ vòng T_s, động cơ, lệch a_y và v, lệch không T_s; trung bình: lọc T_s, CAN, bộ giải bước cố định, nhiễu, đối tượng; thấp: số học, thời gian tính, độ rung, khe hở, phần mềm ECU; nay ở KeHoach_PIL 11.9); board chỉ trả lời yếu tố phía ECU. Chọn vòng kín thời gian thực (thầy gợi ý, trực quan): hai bên không chờ nhau, chip gửi kèm số bước đầu vào để đo trễ; không đổi sang Python hay Modelica.
**Lượt 51-53 (29/11, PC): repo tái cấu trúc.** `Documents/Shared/{kehoach,phanbien,quytac,tiendo}/`, luận văn ở `Documents/Thesis/draft/`; `Documents/Thesis/Verification/` không còn (kể cả KeHoach_GopY_2811.md). Cần board: nạp, thử firmware, chạy, quay video; không cần: viết mã, mô phỏng MIL, phân tích, viết.
**Lượt 54-56 (29-30/11, PC): thử G0 (máy tính giữ nhịp 1 ms).** `run_g0_pacing.m`, `rt_pace.m` (pacer phần mềm, không driver), kết quả `PIL/results/g0_pacing/`. Tốt nhất ode3 1 ms + pacer phần mềm: khoảng 99 500 bước mỗi bộ, trễ quá 1 ms 8/12/20 bước, lớn nhất 5.4-7.4 ms, 100.000 s mô phỏng mất 99.999 s thật; ode3 so bước biến thiên E_RMS lệch tối đa 0.163 %; `var_swpace`, accelerator, Simulation Pacing kém hơn. TEMP sang ổ D.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 57 (2026-11-30 22:49 đến 12-01 00:35, PC) - Người dùng: "/loop ... chạy theo kế hoạch trước, tự chẩn đoán lỗi, sửa lỗi và chạy tiếp cho đến hết, tự quyết định, không hỏi lại ... viết file báo cáo sơ bộ ... viết lại pdf cho mục 5.2, hình hợp lí, giải thích được, lỗ hổng nhiều thì bỏ. Đã cắm chip và cp2102"
- Làm hết bản 11.0c: sao lưu Flash và file (`Desktop/Adaptive-EPS_backup_2026-11-30_PIL_truoc_RT/`); firmware `pil_rt.c` + lệnh RT trong `pil_proto`/`pil_app` (0 lỗi, 0 cảnh báo, Flash 22 780 byte, RAM 3 196 byte), nạp, kiểm chế độ cũ trùng bit số 25/11; `pil_rt_mex.c`; `pil_step` thêm chế độ rt.
- MIL quét (3 tiến trình MATLAB nền, 156 lần): trễ trước và sau khâu giới hạn 1-10 ms, động cơ 50/25 Hz, hệ số 0.8/1.2, v và a_y cập nhật 20/50/100 ms, ode3. Mốc không đổi trùng khít số công bố.
- RT: 9 chính + 6 lặp SLIP + 2 `raw`; kiểm bit 4 file; `analyze_pil_rt` (MIL, MIL trễ trung bình, MIL phát lại chuỗi trễ).
- Lỗi và cách sửa: bão hòa giả khi T_a_lim trễ (gửi phần bị chặn); lần đầu khựng 422 ms, tích phân dồn 169 N·m (chạy nháp 2 s); trễ trung bình bị nội suy làm S lệch 8.5 % (phát lại chuỗi trễ); đặt biến `c` ở base bị `load_` ghi đè (loạt lặp 3 dừng, chạy lại); MATLAB heap corruption (một lần giữa phép kiểm bit, chạy lại đạt); game và Word chạy nền khi đo (không tắt). Bảng rộng vỡ chữ: tách 5.7, 5.8. Sửa một câu nhân quả sai trong bản nháp (dùng lại tín hiệu không do lệch đồng hồ). Heredoc Bash làm hỏng file python tiếng Việt: dùng Write.
- Viết 5.2.5, 5.2.6 vào `ch5_2.txt`, hai hình mới, build Word và PDF (`--docs --only ch5_2`, sinh lại cả `luanvan.txt`); cập nhật `ch5_2.md`, KeHoach_PIL 11.10, NoiDay.md; báo cáo `BaoCao_RT_SoBo.md`. Không sửa Model gốc, model PIL đã commit, phần luận văn của khung khác. Chưa commit.

### Lượt 58 (2026-12-01 sáng, PC) - Người dùng: "có cần phải tắt game để chạy cho đúng không?"
- Trả lời: không bắt buộc với số đã đo (chip tự giữ nhịp; máy tính 12/882 009 bước trễ quá 1 ms, lâu nhất 2.5 ms; MIL phát lại chuỗi trễ khớp ≤0.45 % E, 1.1 % S); chưa biết game góp bao nhiêu vào trễ trung bình. Game WoLong và Word vẫn đang mở lúc hỏi. Đề xuất đo lại trên máy rảnh nếu muốn chắc.

### Lượt 59 (2026-12-01, PC) - Người dùng: "chỗ này sai rồi, chip phải nhận thông tin real time chứ, ta để luôn phần limit và chống bão hòa, ref và setpoint lên vdk được không? như vậy sẽ giống với thực tế hơn, trên matlab chỉ còn plant và sensor thôi"
- Đồng ý: cách gửi phần bị chặn là chữa cháy; ECU thật chặn ngay trong phần mềm. Ref đã ở trên chip (`ctrl_ref`). Kiểm: `AssistLimit.mdl` là `Lookup_Tamax` 1 chiều theo v đo (m/s), ExtrapMethod Clip; `Actuator.mdl` = `Cal T_a_lim` (Min_Ta, Max_Ta, Neg_Tamax) rồi `Motor` (Motor_lag). Đề xuất chia mới, chờ bảo.

### Lượt 60 (2026-12-01 10:41-10:50, PC) - Người dùng: "lên lại kế hoạch chi tiết, thay thế cho bản cũ, cân nhắc các rủi ro trong lúc chạy và đề xuất các phương án luôn, chưa chạy"
- Sao lưu `KeHoach_PIL.md`, `BaoCao_RT_SoBo.md` ra `Desktop/Adaptive-EPS_backup_2026-12-01_KeHoach_PIL_truoc_ban2/`. Thay toàn bộ mục 11 của `PIL/docs/KeHoach_PIL.md` bằng bản 2: 11.1 lý do, 11.2 cách chia, 11.3 thay đổi mã (`ctrl_tamax`, `ctrl_limit`, `ctrl_step_ecu`, firmware chế độ 2, `run_pil_rt` và `pil_add_delay_seq` chế độ 2, Actuator nhận T_a_max = 1e6), 11.4 bước B0-B10 có điều kiện xong (khoảng 9-11 giờ, máy 4 giờ), 11.5 rủi ro R1-R14 kèm phương án chính và lùi, 11.6 sáu điểm cần chốt, 11.7 đầu ra, 11.8 trạng thái, 11.9 giữ bảng xếp hạng yếu tố (11.0b cũ). Không chạy gì, không sửa mã. Quét trễ MIL (Bảng 5.9) không cần chạy lại vì `pil_add_act_delay` đã đặt trễ sau phép chặn.

### Lượt 61 (2026-12-01, PC) - Người dùng: "1. phần chờ từng bước là sao, có giống ECU thật không? 4. giải thích chỗ này, ta làm gì có CAN?" (hai điểm cần chốt ở KeHoach_PIL 11.6)
- Chỉ trả lời, không sửa kế hoạch hay mã. Chờ từng bước: Simulink gửi tín hiệu rồi chờ chip trả lời mới tính tiếp, chip không có nhịp riêng (100 s mô phỏng khoảng 4 phút); giống ECU về phép tính (chip, mã C, float32), không giống về thời gian; vai trò: tách sai khác do mã và số học khỏi sai khác do trễ. Chế độ thời gian thực cũng chưa phải ECU (tín hiệu qua UART, động cơ mô hình, không chức năng an toàn).
- CAN: hệ thử không có CAN. Phép thử gọi tắt "CAN" chỉ là MIL đổi chu kỳ cập nhật v, a_y từ 10 ms sang 20, 50, 100 ms (`sens_Tupd_*`; không gói tin, trễ, mất khung). Văn bản 5.2.6 không có chữ CAN; Chương 3 chỉ giả định a_y đến từ ESC qua CAN. Đề xuất bỏ cả đoạn động cơ và chu kỳ cập nhật (mức thử không nguồn, không liên quan chip), giữ quét trễ (Bảng 5.9, Hình 5.7); chờ người dùng chốt. Tên "CAN" trong KeHoach_PIL và BaoCao_RT_SoBo gây hiểu nhầm.
- Đọc lượt mới nhất khung khác: COMMON Lượt 291 đề xuất chạy độ nhạy K3 trên PC này (ba tiến trình MATLAB, khoảng 4 giờ, hạn trưa 03/12) và nhắc hẹn giờ với PIL vì làm nhiễu phép đo thời gian thực. Rút ra: trước khi chạy B6 phải thống nhất khung giờ máy với việc đó (thêm vào rủi ro R5 khi sửa kế hoạch).
- Đã nén nhật ký trong lượt này (Lượt 47-56 và BẢN NÉN cũ gộp; giữ nguyên văn 57-61; sao lưu `Desktop/Adaptive-EPS_backup_2026-12-01_historychat_verify_p2/`).

### Lượt 62 (2026-12-01 11:10-11:35, PC) - Người dùng: "bỏ phần 4; phần 1 tôi muốn sensor cứ liên tục gửi, theo như sensor thật trên xe, vi xử lí phải xử lí được tốc độ sensor như thực tế, không có ai chờ ai hết"
- Chốt: bỏ đoạn động cơ và chu kỳ cập nhật v, a_y ở 5.2.6; bỏ chờ từng bước khỏi luận văn. Kiểm `sensors.json`: T_s cập nhật 1 ms (ECU đọc trực tiếp), v và a_y 10 ms (ESC qua CAN, tự ghi là GIẢ ĐỊNH chưa có nguồn); Chương 3 Bảng 3.1 dùng cùng số. Firmware bản 1: vòng chính đọc DMA và công bố gói mới nhất, ngắt TIM2 dùng.
- Viết lại `PIL/docs/KeHoach_PIL.md` mục 11 thành bản 3 (sao lưu bản 2 ở `Desktop/Adaptive-EPS_backup_2026-12-01_KeHoach_PIL_truoc_ban2/KeHoach_PIL_ban2_1045.md`): hai luồng S_T (1 ms) và S_E (10 ms) mang số thứ tự; lệnh mới RT_TS, RT_ESC, RT_START chế độ 3; bộ đệm đôi chống đọc lẫn; đếm quá hạn từng luồng (không thêm luật xử lý); MIL đối chứng hai trễ (D_T trên T_s, D_E trên v, a_y, Saturation dùng v đã trễ); `check_pil_same_input` thay phép cùng đầu vào; B0-B10, R1-R14 (mới: đọc lẫn khung, parser hai loại khung, pha cờ ESC, rung của cảm biến giả lập là giới hạn bộ thử, mất phép trùng bit); cấu trúc 5.2 năm tiểu mục. Không chạy gì, không sửa mã.


### Lượt 63 (2026-12-01, PC) - Người dùng: "theo bạn làm vậy có giống thực tế trên xe không? giải quyết các vấn đề ntn, đề xuất của bạn là ntn"
- Chỉ trả lời, không sửa kế hoạch. Giống xe ở phía ECU: chia phần mềm, nhịp riêng của chip, lấy mẫu không đồng bộ giá trị mới nhất (giống cảm biến mô-men số kiểu SENT và khung ESC), thời gian tính. Khác: đường tín hiệu qua USB-UART trễ và rung nhiều hơn xe (cảm biến giả lập bằng Windows); lệnh ra động cơ qua UART thay cho vòng dòng điện trong ECU; chip không có tác vụ khác (CAN, chẩn đoán); cảm biến mô-men kiểu analog thì ECU tự lấy mẫu trong tác vụ, không có lệch pha.
- Đề xuất (chờ bảo mới ghi vào kế hoạch): giữ bản 3; thêm tách trễ D_T thành ba phần (máy tính sang chip, chờ nhịp chip, chip về máy tính) bằng mốc thời gian lúc chip nhận khung; trình bày bộ thử là trường hợp trễ lớn hơn xe, ghép với quét trễ MIL; nói rõ bộ thử tương ứng cảm biến mô-men số; không thêm tải CPU giả (mức không có nguồn), chỉ báo dự trữ; HIL thật (đối tượng trên thiết bị thời gian thực thứ hai) để hướng phát triển.

### Lượt 64 (2026-12-01 11:05 đến 12:25, PC) - Người dùng: "/loop đồng ý, thêm vào kế hoạch rồi chạy đi, tự chạy tự sửa lỗi, không quan tâm máy nhiều app hay không, vì sai số nhỏ, coi như đó là số đo thực tế của máy"
- Thêm vào KeHoach_PIL 11: tách trễ (chờ nhịp chip, tính; truyền, chờ bước máy tính), cách trình bày giới hạn. Sao lưu `Desktop/Adaptive-EPS_backup_2026-12-01_PIL_truoc_ban3/`. Làm B1-B10: `ctrl_tamax`, `ctrl_step_ecu`, bảng T_a,max; firmware chế độ ECU (hai bộ đệm đôi, khung trả 34 byte); `pil_rt_mex` chế độ 3 (đánh dấu giờ khung đến ngay trong lúc chờ); `pil_add_ecu_delay` (D=0 trùng MIL gốc); `run_pil_ecu`, `check_pil_same_input`, `analyze_pil_ecu`; viết lại 5.2, ba hình mới.
- Lỗi và cách sửa: lần chạy đầu phiên MATLAB khựng 68-204 ms (thêm chạy bỏ 8 s, tiêu chí loại và đo lại khi dừng hoặc chậm quá 10 ms; 2/17 bị loại); script bị hỏng do heredoc đổi `\n`, `\t` (viết bằng Write); MEX SIL cần thêm PIL/build vào path; From Workspace cần giữ giá trị cuối; tương quan 0.92 giữa S và lệch pha chủ yếu do một lần chạy (bỏ khỏi bài); sơ đồ thiếu đường v, chữ đè (sửa).
- Phát hiện: máy tính đếm 163 bước lệnh vượt giới hạn tính từ v mới nhất, do chip chặn theo v đang có; đúng như ECU.
- Chưa commit. Không sửa Model/, model PIL đã commit, phần luận văn khung khác (build sinh lại luanvan.txt).

### Lượt 65 (2026-12-01 chiều, PC) - Người dùng: "tự đánh giá xem, nếu trình bày phần này, thầy hỏi giống thực đến đâu, verify được gì, ta trả lời sau, đồng thời giả định bạn là thầy phản biện phần này, bạn sẽ hỏi những điểm vô lý nào?"
- Chỉ trả lời, không sửa file nào ngoài nhật ký. Đọc lại ch5_2.txt và `PIL/results/rt_ecu/PIL_RT_summary_s99999.csv`.
- Phát hiện khi tự phản biện (chưa sửa, chờ người dùng): (1) câu 5.2.4 "lần chạy đó nhịp chip và bước máy tính lệch pha nhiều nhất" khó đứng: đồng hồ lệch 67 ppm nên pha chip so máy tính trôi khoảng 6.7 chu kỳ trong 100 s, không cố định trong một lần chạy; trong khi `Part_pcwait_ms` lại khác nhau giữa các lần (0.17-0.81 ms) và quyết định D trung bình 2.1-2.8 ms, giả thuyết: pha khung USB 1 ms so bước máy tính cố định trong mỗi lần chạy (chưa kiểm); (2) con số 37 % không có trong csv nào (tính trong phiên MATLAB trước), trái quy tắc mọi số lấy từ file kết quả; (3) MIL có trễ đặt trễ ở đầu vào bộ điều khiển, quét trễ Bảng 5.8 đặt ở mô-men ra, hai chỗ khác nhau; (4) các câu về ECU thật (cảm biến mô-men số, chu kỳ ESC 10 ms, trễ ECU) chưa có nguồn; (5) độ phủ nhánh mã C (chặn, chống bão hòa: Map chỉ 18 nhịp bị chặn) chưa đo; (6) PIL kinh điển là chờ từng bước, bản này là vòng kín thời gian thực, cần nói rõ tên gọi.

### Lượt 66 (2026-12-02 00:15-, PC) - Người dùng: "Làm gọn mục 5.2 còn khoảng 5 trang, chỉ trả lời ba câu...; sửa sáu điểm ở Lượt 65...; không chạy lại board, không sửa Model/, không sửa chương khác, không dựng luanvan; xuất docx/pdf rồi khôi phục luanvan.txt; ghi danh sách câu cần sửa; không commit"
- Đầu phiên: commit 8c200939 [PC] (02/12 00:12, khung COMMON, chưa push) đã chứa 5.2 bản 3 và mã PIL; COMMON Lượt 294 ghi người dùng chốt phương án B cho 5.2. Khung ROBUST đang sửa file robust2_* cùng lúc, không đụng.
- Viết lại `ch5_2.txt`: 5.2.1-5.2.4, 5 trang, 0 lỗi build; Hình 5.2-5.5 thu nhỏ; Bảng 5.6 gộp hai bảng chỉ tiêu cũ. Sáu điểm: (1) bỏ câu lệch pha, ghi "chưa rõ nguyên nhân"; (2) bỏ số 37 %; (3) bỏ Bảng 5.8, Hình 5.6; (4) bỏ câu ECU thật không nguồn, 10 ms ghi là giả định của mô hình; (5) mới `PIL/matlab/count_pil_saturation.m` ghi `PIL_RT_saturation_s99999.csv`; (6) định nghĩa "vòng kín thời gian thực có vi điều khiển trong vòng" (RT), xếp vào nhóm PIL của luận văn.
- Số nhịp chạm giới hạn (dương/âm): Map 18/0, PID 989/2295, MapPID 1105/2288; trùng từng nhịp giữa log chip và bản số kép; chống bão hòa tác động 3284 (PID), 3393 (MapPID) nhịp, Map không có khâu tích phân. Lệch lớn nhất: nhịp bị chặn 8.4e-7, nhịp chống bão hòa 9.3e-4 N·m. Câu Q7 ở Lượt 65 ("nhánh chống bão hòa của Map gần như không được thử") SAI: Map không có chống bão hòa.
- Thêm ngoài sáu điểm (để mọi số có trong file kết quả và gọn): bỏ số Flash, RAM, ppm thạch anh, sai khác hai bộ giải MIL, giải thích sai số khâu sớm – trễ pha.
- `tools/make_tables_thesis_pil_ecu.py`: bỏ phần quét trễ và 37 %, thêm bảng chạm giới hạn. `luanvan.txt` chép lại sau mỗi lần build (sha256 không đổi). Viết `PIL/docs/CauCanSua_LuanVan.md`; sửa `ch5_2.md`; thêm một dòng ở KeHoach_PIL 11.8 và BaoCao_RT_SoBo. Không sửa KeHoach_LuanVan.md. Không chạy board, không commit.


### Lượt 67 (2026-12-03 22:19, PC) - Người dùng: "tóm gọn lại những gì đã chạy ở bước này, phần nào trả lời câu hỏi gì, tại sao làm như vậy"
- Chỉ trả lời, không sửa file nào ngoài nhật ký. `ch5_2.txt` không đổi từ 02/12 00:21 (pdf được dựng lại 02/12 23:26 ngoài khung này).
- Thấy ở COMMON Lượt 309: ch6 (6.1 thứ sáu, 6.2 thứ tám) vẫn còn câu PIL cũ; câu thay ở `PIL/docs/CauCanSua_LuanVan.md`.

### Lượt 68 (2026-12-04 22:02, PC) - Người dùng: "đã chạy các phần đến đâu rồi, gồm những phần nào đã chạy, trả lời được câu hỏi gì"
- Chỉ trả lời, không sửa file nào ngoài nhật ký. Thấy: commit 9c57e26d (04/12 00:54) đã gồm phần đếm chạm giới hạn; `ch5.txt` và `ch6.txt` vẫn còn câu PIL cũ (13.2 µs, 0.083 %).

### Lượt 69 (2026-12-04 22:10-22:20, PC) - Người dùng: "viết lại md cho phần này, gen lại word và pdf luôn sao cho hợp lí"
- Viết lại `ch5_2.md` (ba câu hỏi, trả lời, bằng chứng, giới hạn; các phép đã chạy; cách dựng; việc còn lại).
- Sửa lời `ch5_2.txt`: nối câu rời thành câu đủ ý, thêm dẫn nhập 5.2.1 chỉ mục trả lời từng câu, dời Hình 5.2 lên sau đoạn nhắc tới. So tự động: không mất số nào, chỉ thêm các số mục. Bản trước ở scratchpad `ch52_0412/` (bản 4 cũng ở commit 9c57e26d).
- Dựng docx/pdf: 5 trang, 0 lỗi, đã xem ảnh cả 5 trang. `build_thesis.py` dừng ở bước ghép (thiếu `draft/ch1/ch1.txt`, chương 1-3 đang tách bản claude/gemini/mix) nên dựng thẳng; `luanvan.txt` không đổi (sha256 24d4a98e...). Báo khung luận văn: build chung hiện không chạy được.
- Đã kiểm: mục 3.3-3.5, Bảng 3.1 (v, a_y 10 ms) còn đúng ở ch3_mix và ch3_gemini. COMMON Lượt 329: ch5 nói rõ UART (5.2 đã ghi), CAN chỉ là xe thật.
- Chưa commit.
