# Báo cáo sơ bộ: vòng kín thời gian thực, chip chạy phần điều khiển của ECU (bản 3, 01/12/2026 trưa)

Thay báo cáo đêm 30/11 (cách chia cũ: phép chặn trên máy tính). Bản cũ còn ở `Desktop/Adaptive-EPS_backup_2026-12-01_PIL_truoc_ban3/docs/` (PC).
ECU: bộ điều khiển điện tử trên xe. MIL: mô phỏng toàn bộ trong Simulink. Kế hoạch: `KeHoach_PIL.md` mục 11.
**02/12: mục 5.2 đã rút gọn còn 5 trang (bỏ quét trễ và câu giải thích ở mục 3.5). Câu đề xuất cho các phần khác ở `CauCanSua_LuanVan.md`, thay mục 6.2 dưới đây.**

## 1. Kết quả chính

| Câu hỏi | Kết quả (15 lần chạy 100 s: 9 chính, 6 lặp SLIP) |
|---|---|
| Chip có kịp nhịp 1 ms không | Không lỡ nhịp nào trong 1 501 408 nhịp; tính và chặn tối đa 15.1 µs; tải 3.3-4.1 % |
| Có đúng thời gian thực không | Mọi lần 100.0 s; thạch anh chip lệch đồng hồ máy tính 66-68 phần triệu |
| Chip tính có đúng không | Trên đúng đầu vào chip đã dùng, lệch số thực kép tối đa 0.0014 N·m (khoảng 0.015 % lệnh lớn nhất) |
| Trễ của hệ thử | Trung bình 2.1-2.8 ms, lớn nhất 6 ms. Trong 2.47 ms trung bình (9 lần chính): chờ nhịp chip 0.50, tính 0.01, truyền hai chiều 1.47, chờ bước máy tính 0.49 |
| So MIL không trễ | E_RMS +0.09 đến +5.5 %, S +2.4 đến +12.5 % |
| So MIL có đúng trễ đã đo | E_RMS -1.6 đến +0.2 %, S -0.0 đến +5.6 % (9 lần chính: E -0.73 đến +0.02 %) |
| Thứ hạng ba bộ | E_RMS giữ trong mọi lần; S giữ, trừ PID và MapPID ở SLIP (cách nhau khoảng 1 % cả ở MIL, đảo ở 1 trong 3 lần) |
| Trễ chịu được (MIL quét, đêm 30/11) | Tới 3 ms: E_RMS tăng tối đa 6.9 %, thứ hạng giữ; 10 ms: dao động |

## 2. Trạng thái kế hoạch

| Bước | Trạng thái |
|---|---|
| B0 sao lưu | Xong: `Desktop/Adaptive-EPS_backup_2026-12-01_PIL_truoc_ban3/` |
| B1 mã C, SIL | Đạt: bảng T_a,max lệch khối Simulink 1.3e-6 N·m; bước ECU số kép lệch MIL tối đa 4.6e-12 N·m |
| B2 firmware | Đạt: 0 lỗi, 0 cảnh báo; Flash 24 264 byte, RAM 3 292 byte; 60 s mỗi bộ không lỡ nhịp; chế độ cũ vẫn trùng từng bit |
| B3, B4 | Đạt: v, a_y chỉ đổi đúng nhịp 10 ms; MIL đối chứng với trễ 0 trùng hoàn toàn MIL gốc |
| B5 thử khói | Đạt sau khi thêm lần chạy bỏ đầu phiên |
| B6 đo | Xong 11:32-12:09, 15 lần, 2 lần bị loại và đo lại |
| B7 kiểm phép tính | Xong |
| B8 phân tích | Xong |
| B9 mục 5.2 | Xong, 8 trang, chờ bạn duyệt |
| B10 ghi chép | Xong; chưa commit |
| Video board | Chưa (cần người cầm máy) |

## 3. Vấn đề và cách giải quyết

1. **Cách chia cũ sai** (bạn chỉ ra): chống bão hòa nhận thông tin trễ. Nay chip tự chặn, máy tính không chặn; không còn "phần bị chặn".
2. **Lần chạy đầu phiên MATLAB khựng** (thử khói: 68-204 ms dù đã chạy nháp 2 s). Thêm một lần chạy 8 s bỏ đi đầu mỗi phiên; thêm tiêu chí loại: máy tính dừng hoặc chậm quá 10 ms thì giữ file `_rejected<n>.mat` và đo lại (tối đa ba lần).
3. **Hai lần bị loại trong 17 lần:** Map STEADY chính (chậm 49 ms), Map SLIP rep3 (dừng 37 ms). Đo lại đạt.
4. **Máy tính "lẽ ra phải chặn thêm" ở 163 bước** (9 lần chính; kế hoạch dự kiến 0). Không phải lỗi: chip chặn theo v nó đang có (cũ tới 13 ms), máy tính tính theo v mới nhất; v nhiễu và lượng tử nhảy 1-2 mức nên hai giới hạn lệch tới 0.8 N·m ở tốc độ thấp. Chip không bao giờ vượt giới hạn tính từ v của chính nó (kiểm cả 15 lần). Máy tính không chặn nên không ảnh hưởng kết quả; không đưa vào luận văn ngoài câu mô tả chip chặn theo giá trị mới nhất nó có.
5. **S của Map STEADY lệch MIL có trễ 5.6 %** (các lần khác tối đa 2.6 %). Lần đó nhịp chip và bước máy tính lệch pha nhiều nhất (37 % số bước dùng lại hoặc bỏ qua một lệnh). Hệ số tương quan trên 15 lần là 0.92 nhưng bỏ lần này thì yếu (hạng Spearman 0.37), nên luận văn chỉ ghi "nhiều khả năng", không ghi hệ số.
6. **Sơ đồ vẽ lần đầu thiếu đường v tới khối điều khiển và giới hạn, chữ đè đường:** đã sửa và xem lại ảnh.

## 4. Những chỗ tôi tự quyết, bạn nên xem

- **Hình 5.5 mới:** hiệu T_a của MapPID trong WEAVE, trên so MIL không trễ, dưới so MIL có trễ đã đo. Giữ vì giải thích được (giá trị hiệu dụng 0.50 → 0.059 N·m).
- **Hình 5.4** gộp sơ đồ nhịp và hai luồng cảm biến, thay hình vòng một bước cũ.
- **Bỏ khỏi 5.2:** chờ từng bước, đoạn động cơ và chu kỳ cập nhật, cách gửi `raw`.
- **Độ dài** 8 trang (bản trước 9, bản chờ từng bước 5).

## 5. Chỗ yếu, nên chuẩn bị khi bị hỏi

- Cảm biến giả lập bằng Windows qua USB, rung hơn cảm biến thật (13 nhịp trong 15 lần có T_s cũ hơn 2 ms; khoảng 2 % nhịp dùng lại T_s).
- Chu kỳ 10 ms của v, a_y là giả định (`sensors.json`).
- Hai chiều truyền không tách riêng được (không chung đồng hồ).
- Một seed, một board, một máy tính; chip chỉ chạy phần điều khiển; game và ứng dụng khác chạy nền (CPU máy tính khoảng 4-25 % lúc trước và sau mỗi lần đo), người dùng quyết định coi là điều kiện đo thật.
- Giải thích vì sao Map, MapPID lệch số học nhiều hơn PID vẫn là ước lượng, chưa tách thử.

## 6. Việc cần bạn làm

1. Đọc [ch5_2.pdf](../../Documents/Thesis/draft/ch5/ch5_2/ch5_2.pdf).
2. Các phần khác còn câu cũ (khung này không sửa). Đề xuất:
   - `ch5.txt` mục 5.3 và `ch6.txt` đoạn "Nội dung thứ sáu": "Phần điều khiển viết bằng C (mô-men lái mục tiêu, bộ điều khiển, giới hạn trợ lực, chống bão hòa) chạy trên STM32F411 theo ngắt 1 kHz, máy tính mô phỏng đối tượng, cảm biến và động cơ theo thời gian thực. Trên cùng đầu vào, lệnh trên chip lệch số thực kép không quá $1.4\times10^{-3}$ N·m; một bước tối đa 15.1 µs; so với MIL, $E_{RMS}$ lớn hơn 0.09 đến 5.5 % và $S$ lớn hơn 2.4 đến 12.5 %, phần lớn do trễ trung bình 2.1 đến 2.8 ms của hệ thử; thứ tự ba bộ theo $E_{RMS}$ không đổi."
   - `ch6.txt` đoạn "Thứ tám": bỏ "kiểu chờ từng bước", "vòng kín không chạy theo thời gian thực"; ghi "cảm biến và động cơ là mô hình, đường truyền USB trễ hơn đường nối trên xe, một seed, một board và một máy tính".
   - `others.txt` Phụ lục B: thay `run_pil_all`, `analyze_pil`, `plot_pil` bằng các lệnh ở mục 7.
3. Commit (chưa). `PIL/results/rt_ecu` 101 MB file `.mat`, `rt` (bản cũ) 86 MB: nên cân nhắc chỉ đưa csv vào git.
4. Trước khi trả board: nạp lại Flash gốc: `STM32_Programmer_CLI -c port=SWD -w PIL/docs/backup/board_flash_original.bin 0x08000000 -v`.

## 7. Chạy lại

Trong MATLAB (`cd PIL; setup_pil`), board nối CP2102 ở COM3:
`export_ctrl_params; build_ctrl_mex; test_ctrl_ecu; build_rt_mex; check_pil_ecu_board(60); test_pil_ecu_mil;`
`run_pil_ecu({'Map','PID','MapPID'},{'STEADY','SLIP','WEAVE'},'main');` rồi `'rep2'`, `'rep3'` cho `{'SLIP'}` (file đã có thì bỏ qua);
`check_pil_same_input; analyze_pil_ecu;`
Hình: `tools/make_fig_thesis_pil_ecu.m`, `tools/make_fig_thesis_pil_rt.m` (hình 5.6). Số: `python -I -X utf8 tools/make_tables_thesis_pil_ecu.py`. Word, PDF: `python -I -X utf8 tools/build_thesis.py --docs --only ch5_2`.
Nạp firmware: dựng `PIL/f411` cấu hình Release rồi nạp `f411.elf` qua ST-LINK.

## 8. File mới và đổi

- C: `ctrl_api.h`, `ctrl.c` (`ctrl_tamax`, `ctrl_step_ecu`), `ctrl_params.h` (bảng T_a,max), `pil_proto.h/.c` (RT_START_ECU, RT_TS, RT_ESC, RT_OUT_ECU); firmware `pil_rt.c/.h`, `pil_app.c`.
- MATLAB: `pil_rt_mex.c`, `pil_step.m`, `export_ctrl_params.m`, `ctrl_mex.c`; mới `test_ctrl_ecu.m`, `check_pil_ecu_board.m`, `pil_add_ecu_delay.m`, `test_pil_ecu_mil.m`, `run_pil_ecu.m`, `analyze_pil_ecu.m`, `check_pil_same_input.m`.
- Kết quả: `PIL/results/rt_ecu/` (`PIL_RT_summary`, `PIL_RT_vs_MIL`, `PIL_RT_same_input`, `PIL_ecu_sil_error` csv; `.mat` từng lần). Tín hiệu MIL: `D:/tmp/pil_rt/mil_ecu_sig` (PC, ngoài repo, cần cho Hình 5.5; sinh lại bằng `analyze_pil_ecu`).
