# KẾ HOẠCH PHẦN 2: CHẠY BỘ ĐIỀU KHIỂN TRÊN STM32F411 (PIL TỰ LÀM)

Kế hoạch DUY NHẤT của Phần 2 kiểm chứng luận văn. Viết lại hoàn chỉnh 2026-11-25 từ mọi điều đã biết sau khi gói PIL_C và PIL_FW chạy xong và sau các phép đo độ trễ. Lịch sử: tạo 2026-11-24 ở `Documents/Thesis/Verification/`, cùng ngày chuyển vào dự án con `PIL/` và tách khỏi `KeHoach_KiemChung.md` (file đó nay chỉ còn Phần 1 và Phần 3); 2026-11-25 đổi Keil sang STM32CubeIDE. Nội dung gốc trước khi đổi cách làm giữ nguyên văn ở mục 10. Nhật ký khung điều phối: `Tracking/historychat_verify_p2.md`. Theo dõi kết quả cho luận văn: `Documents/Thesis/Verification/TheoDoi_KiemChung.md` mục 7. Nối dây, board, clock, độ trễ: `PIL/docs/NoiDay.md`.

---

## 0. KHUNG CHAT MỚI ĐỌC TRƯỚC

1. Người dùng giao cho khung một GÓI (PIL_C, PIL_FW, PIL_SIM, PIL_RUN; mục 5). Đọc mục 0-4 của file này, đúng mục của gói mình, `PIL/docs/NoiDay.md` và `Tracking/CLAUDE.md` (quy tắc chung).
2. Nhật ký riêng của gói: `Tracking/historychat_pil_<gói>.md` (`_c`, `_fw`, `_sim`, `_run`), mẫu ba phần (TRẠNG THÁI HIỆN TẠI, BẢN NÉN, NHẬT KÝ NGUYÊN VĂN). Mỗi lượt thêm "Lượt N". Đầu mỗi lần làm, đọc lượt mới nhất của nhật ký các gói khác.
3. Mỗi gói CHỈ ghi các file trong mục "Sở hữu" của gói; file gói khác chỉ đọc. Muốn đổi giao diện chung (mục 4) thì không tự đổi: ghi đề nghị vào nhật ký và báo người dùng; khung điều phối sửa mục 4 rồi các gói làm theo.
4. Mọi file của Phần 2 nằm trong `PIL/`. Ngoài `PIL/` chỉ ĐỌC (model gốc, json, `Model/shared/`) và ghi nhật ký của gói. Không sửa `Model/original/...`, `params.json`, các `*.json` của bộ điều khiển. Tham số bộ điều khiển chốt 27/10, không chỉnh.
5. Câu hỏi của người dùng không phải lệnh làm. Không commit trừ khi được bảo; khi commit chỉ commit file của gói mình (không dùng `tools/sync_repo.sh`).
6. Kết quả báo dạng MÔ TẢ (mục 6): không tuyên bố "đạt" hay "không đạt"; ghi số thật kể cả khi xấu.

---

## 1. TRẠNG THÁI (cập nhật 2026-11-25 trưa)

| Gói | Việc | Trạng thái | Kết quả chính |
|---|---|---|---|
| PIL_C | mã C ba bộ, tham số, MEX SIL-d và SIL-s, kiểm so MIL | **XONG**; sửa theo phương án A (mục 4.2) và kiểm lại trên bộ ca luận văn | SIL-d so MIL tối đa 4.8e-12 N·m; SIL-s so MIL tới 2.4e-3 N·m (Map, MapPID), cỡ 1.5e-5 (PID) |
| PIL_FW | firmware CubeIDE, UART, gói tin, đo DWT, `pil_ping` | **XONG**: HSE 8 MHz (có lùi về HSI), `pil_ping` dùng .NET; nạp lại sau phương án A | 10 000 bước cho ba bộ không lỗi, vòng 1.7-2.0 ms; `ctrl_step` lớn nhất 8.6 µs (Map), 4.9 µs (PID), 12.8 µs (MapPID); Flash 20.5 KB |
| Đo độ trễ | tìm nguyên nhân 15.5 ms mỗi bước | **XONG** (khung điều phối) | nguyên nhân là lớp `serialport` của MATLAB; .NET SerialPort chỉ 1.72 ms (mục 3.3) |
| PIL_SIM | cầu nối MATLAB, model vòng kín PIL | **XONG**; vòng đại số `T_a_lim` giải bằng phương án A | `test_pil_bridge` PASS: ba bộ SIL-d khớp MIL gốc 1.1e-13 đến 7.3e-13 N·m (tới lần lật bộ lượng tử đầu); chip 2.7-3.0 ms mỗi bước trong Simulink |
| PIL_RUN | chạy chính thức, phân tích, hình | **XONG** 2026-11-25 (khung điều phối chạy thay, người dùng bảo); còn ảnh và video board (người dùng chụp) | PIL so MIL vòng kín: E_RMS lệch tối đa 0.083 %, S 0.054 %; thứ hạng không đổi; bảng ở mục 5.4 |
| Viết luận văn | mục chạy trên vi điều khiển | sau 29/11 (Phần 3) | |

Chưa commit gì trong `PIL/`.

---

## 2. CÂU HỎI VÀ CÁCH LÀM

### 2.1 Câu hỏi
Đưa bộ điều khiển xuống vi điều khiển thật thì kết quả của luận văn có đổi không. Cụ thể:
- (a) Mã C viết tay có tái tạo đúng mô hình Simulink không.
- (b) Số thực đơn (FPU của F411 chỉ có single) có làm đổi kết quả và thứ hạng ba bộ không.
- (c) Thời gian tính một bước có đủ nhỏ so với chu kỳ 1 ms không.
- (d) Nếu có trễ tính toán thật thì kết quả và thứ hạng đổi bao nhiêu.

PIL không kiểm plant, cảm biến thật, động cơ thật, CAN, người lái (hướng phát triển: HIL).

### 2.1b Quyết định đã chốt: MÃ C VIẾT TAY (người dùng chốt 2026-11-25)
- Không dùng gói "Embedded Coder Support Package for STM32" (không cài thêm được gói hỗ trợ). Gói này chỉ lo phần gắn với board (sinh project, nạp, kênh PIL tự động); phần đó đã tự làm ở PIL_FW và PIL_SIM.
- **Không dùng mã sinh tự động (gencode) từ model.** Đã xét: máy có license Embedded Coder, Simulink Coder, MATLAB Coder và mẫu `ert.tlc`, nên về nguyên tắc sinh được mã C từ `Map.mdl`, `PID.mdl`, `MapPID.mdl` (chưa thử). Không chọn vì: (1) mã sinh ra là double, muốn bản single phải đổi kiểu dữ liệu của model (không có license Simulink Fixed-Point để đổi tự động; đổi tay từng khối dễ sót), hoặc đổi tên kiểu `double` thành `float` khi sinh mã (Data Type Replacement), nhưng hằng số và hàm toán học vẫn có thể còn double, phải kiểm thêm; (2) không sửa model gốc, nên phải chép model sang `PIL/` và chứng minh bản chép giống bản gốc; (3) mã viết tay đã xong và đã khớp mô hình tới khoảng 1e-12 N·m; (4) lịch tới 29/11 không đủ cho đường thứ hai. Gencode ghi vào hướng phát triển.
- Hệ quả: câu (a) hỏi về mã **viết tay** ("mã C viết tay có tái tạo đúng mô hình không"), không phải mã sinh tự động như bản gốc (mục 10, 2.1). Ghi trung thực trong luận văn; bằng chứng là SIL-d khớp MIL tới sai số làm tròn của số thực kép.
- Không dùng số nguyên cố định (fixed-point): chip có FPU 32 bit; fixed-point chỉ thêm rủi ro tràn số và chọn tỉ lệ, đúng ở các khâu đang nhạy nhất (khâu bù có cực gần vòng tròn đơn vị, khâu tích phân).

### 2.2 Bốn chế độ chạy, cùng một vòng kín

| Chế độ | Bộ điều khiển chạy ở đâu | Số thực | Vai trò |
|---|---|---|---|
| MIL | khối Simulink gốc `<Ctrl>.mdl` | double | mốc, chính là kết quả luận văn |
| SIL-d | mã C trong `PIL/c/`, MEX trên máy tính | double | chẩn đoán: mã C có đúng mô hình không (câu a) |
| SIL-s | cùng mã C, MEX, `real_t = float` | single | chẩn đoán: ảnh hưởng riêng của số thực đơn (câu b) |
| PIL | cùng mã C, CubeIDE, chạy trên STM32F411 | single (FPU) | **phép so chính với MIL**; đo thời gian tính (câu c) |

- **Phép so chính là MIL với PIL.** SIL-d và SIL-s là công cụ chẩn đoán: khi PIL khớp MIL thì SIL chứng minh mã viết tay đúng; khi lệch thì SIL chỉ ra lệch do mã (MIL khác SIL-d), do số thực đơn (SIL-d khác SIL-s) hay do chip và trình biên dịch (SIL-s khác PIL). Trong luận văn, bảng chính chỉ gồm MIL và PIL; SIL vào bảng phụ hoặc một câu ghi chú.
- **Hai kiểu chạy:** (1) chạy hở (open-loop replay): ghi đầu vào và đầu ra của khối bộ điều khiển trong lần chạy MIL rồi phát lại đầu vào đó qua SIL-d, SIL-s, PIL, so đầu ra từng mẫu; tách lỗi mã khỏi sai lệch tích lũy trong vòng kín. (2) chạy vòng kín: Plant, Sensors, AssistLimit, Actuator chạy trong Simulink, khối bộ điều khiển thay bằng khối MATLAB Function gọi `pil_step` mỗi bước 1 ms.
- Vòng kín chạy kiểu chờ từng bước (không thời gian thực): đầu ra bước k phụ thuộc đầu vào bước k như khối gốc, không thêm trễ. Trễ tính toán thật xét riêng ở phép thử trễ (mục 5.4).
- **So tại mẫu k·1 ms, cảm biến có seed 99999.** Không dùng cảm biến `ideal`: khi đó nhiều khối của PID có thời gian mẫu bằng 0 nên T_a của MIL liên tục giữa các mẫu, so ở mẫu rời rạc không còn đúng (phát hiện của PIL_C).
- Ca: ba ca chấm của luận văn, bộ **SSW** (`make_cases('SSW')`: `STEADY`, `SLIP`, `WEAVE`; số trong `Result/Controllers/<Ctrl>/Cases_ssw/` khớp Bảng 5.2 luận văn), mỗi ca 100 s, tức 100 001 mẫu. SỬA 2026-11-25: bản trước ghi `DRY` là STEADY và dùng `make_cases()` mặc định là SAI (đó là bộ DREWS v3, khác STEADY và khác cả SLIP, WEAVE); dữ liệu bộ v3 đã chuyển vào `PIL/results/io_drews_v3/`.

---

## 3. PHẦN CỨNG, CÔNG CỤ VÀ CÁC ĐIỀU ĐÃ ĐO

### 3.1 Phần cứng
- **Board:** STM32F411E-Discovery (32F411EDISCOVERY, mạch MB1115B), mượn của bạn người dùng; đọc từ ảnh 2026-11-25. Có ST-LINK/V2 trên board (cổng mini-USB "USB ST-LINK"; máy nhận `USB\VID_0483&PID_3748`, firmware V2J46S0), KHÔNG có cổng COM ảo.
- **Chip:** STM32F411VET6, xác nhận bằng STM32CubeProgrammer 2026-11-24: Device ID 0x431, Rev A, Flash 512 KB, Cortex-M4 có FPU single, điện áp mục tiêu 2.90 V.
- **Thạch anh HSE:** 8 MHz (người dùng chốt 2026-11-25 theo cấu hình CubeMX trước đó; chữ trên thạch anh trong ảnh mờ; tài liệu và diễn đàn ST ghi board này dùng 8 MHz; CHƯA xác nhận bằng sơ đồ MB1115). **Quyết định: dùng HSE 8 MHz**, kiểu Crystal (không BYPASS). Firmware hiện vẫn chạy HSI, đổi ở mục 5.2.
- **Sao lưu Flash cũ của chủ board:** `PIL/docs/backup/board_flash_original.bin` (512 KB, MD5 `ee99113adac6260a3e51f3ec608c47c7`, không commit). Khi trả board nạp lại theo `NoiDay.md`.
- **USB-UART:** CP2102 chính hãng Silicon Labs (VID 10C4, PID EA60), driver 11.4.0.393, cổng COM3. Nối: PA2 (USART2_TX) → RXD, PA3 (USART2_RX) → TXD, GND chung; không nối 5 V vào chân 3.3 V.

### 3.2 Công cụ
- STM32CubeIDE 1.19.0 (có sẵn trình cấu hình `.ioc` kiểu CubeMX; bản 1.11.2 cũ đã gỡ), GCC Arm 13.3.rel1, STM32CubeProgrammer 2.24.0, gói STM32Cube FW_F4 V1.28.3. Lỗi tải `crdb.zip` khi mở CubeIDE không chặn việc tạo project, bỏ qua được.
- MATLAB R2023a; MEX biên dịch bằng Microsoft Visual C++ 2022.
- Cờ biên dịch firmware: `-mcpu=cortex-m4 -O2 -mfpu=fpv4-sp-d16 -mfloat-abi=hard -mthumb`; không có `-ffp-contract` nên GCC mặc định gộp nhân cộng (FMA, 16 lệnh `vfma`), còn MEX trên máy tính thì không: đây là nguồn lệch nhỏ giữa PIL và SIL-s, ghi vào luận văn.

### 3.3 Độ trễ một vòng gửi nhận (đo 2026-11-25, 921 600 baud, COM3)

| Cách gửi nhận | Trung bình | Trung vị | Lớn nhất |
|---|---|---|---|
| PowerShell .NET SerialPort, không qua MATLAB (300 gói PING) | 1.00 ms | 0.89 ms | 6.14 ms |
| MATLAB `serialport` + `read` (200 gói) | 15.21 ms | 15.17 ms | 25.47 ms |
| MATLAB `serialport` + thăm dò `NumBytesAvailable` (200 gói) | 15.21 ms | 15.21 ms | 16.71 ms |
| **MATLAB gọi .NET `System.IO.Ports.SerialPort` (200 gói)** | **1.72 ms** | 1.66 ms | 10.12 ms |

- Kết luận: phần cứng không phải nút cổ chai; lớp `serialport` của MATLAB cộng khoảng 14 ms mỗi vòng (nguyên nhân bên trong chưa xác định). Driver CP210x không có ô Latency Timer, không cần chỉnh.
- **Quyết định: phía MATLAB dùng .NET SerialPort.** Ước lượng một ca 100 000 bước khoảng 3 phút (thay vì 26 phút), CHƯA tính chi phí Simulink gọi hàm ngoài mỗi bước (PIL_SIM đo).
- Rủi ro của .NET và cách xử lý: mục 9.

---

## 4. GIAO DIỆN CHUNG (HỢP ĐỒNG GIỮA CÁC GÓI; chỉ khung điều phối sửa)

### 4.1 Dự án con `PIL/` (ở gốc repo)

```
PIL/
  README.md        mở MATLAB, CubeIDE ở đâu; thứ tự làm
  setup_pil.m      chạy ĐẦU MỖI PHIÊN MATLAB (cd vào PIL/, thêm path repo và path của PIL)
  docs/            KeHoach_PIL.md (file này), NoiDay.md (board, nối dây, clock, độ trễ), backup/ (không commit), ảnh
  c/               mã C dùng chung SIL và firmware (C99, không HAL, không malloc)
  matlab/          mọi script MATLAB của Phần 2
  models/          model vòng kín PIL sinh bằng script: Model_<Ctrl>_PIL.mdl
  f411/            project STM32CubeIDE: f411.ioc, Core/, Drivers/, .project, .cproject; THAM CHIẾU ../c/ (linked folder), không chép
  results/         kết quả Phần 2 (csv, png, mat); ngoại lệ có chủ ý của quy tắc "kết quả ở Result/"
  build/           MEX và file trung gian (không commit)
```
- **MATLAB:** `cd` vào `<repo>/PIL`, gõ `setup_pil` (chạy `Model/shared/setup_paths.m`, thêm `PIL/matlab`, `PIL/models`, `PIL/build`). Script trong `PIL/matlab/` tính đường dẫn từ `mfilename`: `pilDir = fileparts(fileparts(mfilename('fullpath')))`, ghi kết quả vào `fullfile(pilDir, 'results')`, MEX vào `fullfile(pilDir, 'build')`; không ghi đường dẫn tuyệt đối.
- **CubeIDE:** workspace riêng ngoài repo (ví dụ `C:\Users\Admin\cubeide_ws`); import `PIL/f411`. Linked folder `c` trỏ `PARENT-1-PROJECT_LOC/c`, include path `../../c`, `-O2` cho cả Debug và Release. Cấu hình clock, USART2 và DWT nằm trong `Core/Src/pil_app.c` (móc vào `main.c` qua USER CODE), KHÔNG nằm trong `f411.ioc`: **không bấm Generate Code** trên `.ioc` trừ khi PIL_FW đã kiểm phần móc nối còn nguyên.
- **Không commit:** `PIL/build/`, `PIL/f411/Debug/`, `PIL/f411/Release/`, `PIL/docs/backup/` (đã trong `.gitignore`). Các file `PIL/results/*_io_s99999.mat` (9 file, khoảng 15 MB, sinh lại được bằng `log_ctrl_io.m`): người dùng chưa quyết; đề xuất không commit.

### 4.2 API C và tham số (`PIL/c/`, sở hữu PIL_C; chốt 2026-11-25)

```c
#ifdef CTRL_USE_DOUBLE
typedef double real_t;
#else
typedef float real_t;
#endif
typedef struct { real_t T_s; real_t v; real_t a_y; real_t T_a_lim; } ctrl_in_t;   /* tên và đơn vị như cổng Simulink */
typedef enum { CTRL_MAP = 1, CTRL_PID = 2, CTRL_MAPPID = 3 } ctrl_id_t;
void   ctrl_init(ctrl_id_t id);            /* chọn bộ, xóa mọi trạng thái về giá trị đầu của model (đều bằng 0) */
real_t ctrl_step(const ctrl_in_t *in);     /* một bước Ts_ctrl = 1 ms, trả T_a; trả 0 trước lần ctrl_init đầu */
```
- Map dùng `T_s, v`; PID và MapPID dùng `T_s, v, a_y, T_a_lim`.
- **Phương án A (người dùng chốt 2026-11-25): `T_a_lim` truyền vào ở bước k là giá trị của bước k-1** (bước đầu bị bỏ qua). Lý do: giá trị đã chặn của bước k chỉ có sau khi `T_a(k)` rời bộ điều khiển; nhận nó trong cùng lời gọi làm khối MATLAB Function thành vòng đại số. `ctrl_pid_step` hoàn tất việc cập nhật tích phân của bước k-1 ngay đầu bước k, cùng thứ tự phép tính nên kết quả bằng model gốc. Phía gọi: model PIL đặt Unit Delay trên `T_a_lim`; phát lại chạy hở dịch cột 4 một mẫu. Bản chèn trễ mà không sửa mã (phương án B) lệch MIL 0.54-0.62 N·m nên không dùng.
- `PIL/c/ctrl_params.h` sinh bằng `PIL/matlab/export_ctrl_params.m` (không gõ tay; sinh lại khi json đổi). Tên:
  - `TS_CTRL` (1 ms).
  - Nhánh Map (`MAP_` cho Map, `MAPPID_` cho nhánh Map của MapPID): bảng M(v, |T_s|) lưu dạng nút từng hàng theo v tăng dần: `MAP_NV` (17), `MAP_V_BP[]`, `MAP_ROW_START[]` (NV+1 phần tử), `MAP_NK` (707), `MAP_KX[]` (|T_s| của nút), `MAP_KY[]`; nội suy tuyến tính trong hàng rồi giữa hai hàng theo v, chặn đầu (Clip) như khối `Lookup_M`; lệch tối đa 3.6e-15 N·m so với bảng dày. Khâu bù `Disc_H`: `MAP_H_NB`, `MAP_H_NUM[]`, `MAP_H_DEN[]`.
  - Bảng Reference T_d,ref(v, |a_y|) cho PID và MapPID: `REF_NV`, `REF_NA`, `REF_V_BP[]`, `REF_AY_BP[]`, `REF_TABLE[i*REF_NA + j]`.
  - Nhánh PID: `PID_KP, PID_KI, PID_KD, PID_TF, PID_KAW`, `PID_C3` (= Kd/(Tf+Ts)), `PID_C4` (= Tf/(Tf+Ts)); MapPID có bộ `MAPPID_*` cùng dạng.
- File đưa vào project CubeIDE: biên dịch `ctrl.c, ctrl_common.c, ctrl_map.c, ctrl_pid.c, ctrl_mappid.c, pil_proto.c`; header `ctrl_api.h, ctrl_common.h, ctrl_impl.h, ctrl_params.h, pil_proto.h`. Không định nghĩa `CTRL_USE_DOUBLE` trong CubeIDE. `ctrl_params.h` dùng `static const`, chỉ include từ ba file bộ.

### 4.3 Gói tin nối tiếp (định dạng: khung điều phối; cài đặt: PIL_FW phía chip, PIL_SIM phía MATLAB)

- UART 921 600 baud, 8N1, không điều khiển luồng. Little-endian; số thực float32 IEEE 754.
- **Yêu cầu (máy tính → chip), 26 byte:** byte 0-1 `0xA5 0x5A`; byte 2 lệnh (`0x01` INIT, `0x02` STEP, `0x03` PING); byte 3 ctrl_id (với INIT), còn lại 0; byte 4-7 uint32 số bước k; byte 8-23 float32 `T_s, v, a_y, T_a_lim`; byte 24-25 CRC-16/CCITT-FALSE (đa thức 0x1021, giá trị đầu 0xFFFF, không đảo) trên byte 2-23.
- **Trả lời (chip → máy tính), 20 byte:** byte 0-1 `0xA5 0x5A`; byte 2 lệnh lặp lại; byte 3 trạng thái (0 tốt, 1 sai CRC, 2 lệnh lạ, 3 chưa INIT); byte 4-7 k lặp lại; byte 8-11 float32 T_a (STEP), 0 với lệnh khác; byte 12-15 uint32 số chu kỳ DWT của RIÊNG lời gọi `ctrl_step`; byte 16-17 dự phòng; byte 18-19 CRC trên byte 2-17.
- PING trả byte 8-11 = float32 1.0 và byte 12-15 = tần số lõi (Hz).
- Mẫu kiểm CRC: chuỗi ASCII "123456789" cho 0x29B1 (cả hai phía phải qua).
- Phía MATLAB dùng .NET SerialPort (mục 3.3); chờ trả lời tối đa 0.5 s, quá hạn gửi lại một lần, lần hai vẫn hỏng thì dừng và báo k. Không gọi `flush` mỗi bước (tốn khoảng 47 ms), chỉ xóa bộ đệm trước khi gửi lại.
- Cài đặt phía chip đã có: `PIL/c/pil_proto.c/.h` (CRC, khung, bộ tách khung đồng bộ lại theo `0xA5 0x5A`). PIL_SIM có thể dùng làm đối chiếu.

### 4.4 Đặt tên kết quả
`PIL/results/PIL_<Ctrl>_<CA>_<nội dung>_<sens>.<đuôi>` theo quy tắc chung (ví dụ `PIL_MapPID_SLIP_cmp_s99999.png`, `PIL_metrics_s99999.csv`, `PIL_exectime.csv`, `PIL_replay_<Ctrl>_<CA>.csv`). Đã có: `PIL_<Ctrl>_<CA>_io_s99999.mat` (9 file), `PIL_ctrl_sil_error.csv`.

---

## 5. CÁC GÓI VIỆC

```
PIL_C (XONG) ──┐
               ├──> PIL_SIM (làm tiếp) ──> ghép với board ──> PIL_RUN
PIL_FW (XONG) ─┘     (2 việc nhỏ còn lại của PIL_FW làm song song)
```

### 5.1 Gói PIL_C: mã C và SIL trên máy tính (XONG 2026-11-25; số bảng dưới là bộ DREWS v3 trước phương án A, số mới trên bộ SSW ở `PIL/results/PIL_ctrl_sil_error.csv`)
- **Sở hữu:** `PIL/c/ctrl_*.{c,h}`, `PIL/c/ctrl.c`, `PIL/c/ctrl_params.h`; `PIL/matlab/export_ctrl_params.m`, `ctrl_mex.c`, `build_ctrl_mex.m`, `log_ctrl_io.m`, `test_ctrl_sil.m`; file `_io_` trong `PIL/results/`; nhật ký `Tracking/historychat_pil_c.md`.
- **Đã làm:** đọc phương trình rời rạc từ `Map.mdl`, `PID.mdl`, `MapPID.mdl` bằng `get_param` (ghi trong nhật ký Lượt 1); sinh tham số; viết C; hai MEX `ctrl_sil_d`, `ctrl_sil_s` (`PIL/build/`); ghi đầu vào và đầu ra MIL của ba bộ × ba ca, seed 99999; `test_ctrl_sil` in `[CtrlSIL] TEST PASS`.
- **Kết quả** (`PIL/results/PIL_ctrl_sil_error.csv`, sai lệch T_a lớn nhất trên ca, chạy hở so MIL):

| Bộ | SIL-d | SIL-s | T_a lớn nhất của MIL |
|---|---|---|---|
| Map | 2.7e-12 đến 4.5e-12 N·m | 1.5e-3 đến 1.9e-3 N·m | 6.5 đến 14.1 N·m |
| PID | 2.7e-15 đến 3.6e-15 N·m | 8.5e-6 đến 9.5e-6 N·m | 7.4 đến 16.1 N·m |
| MapPID | 3.4e-13 đến 3.5e-12 N·m | 5.3e-4 đến 1.8e-3 N·m | đến 16.6 N·m |

- **Diễn giải:** mã C viết tay tái tạo mô hình tới sai số làm tròn của số thực kép (câu a). Số thực đơn gây lệch lớn nhất ở Map và MapPID vì khâu bù `Disc_H` có hệ số lớn (5.86) và cực gần vòng tròn đơn vị; PID không có khâu này nên lệch nhỏ (câu b, phần chạy hở).
- **Không còn việc.** Chỉ sinh lại `ctrl_params.h` và MEX nếu json của bộ điều khiển đổi (không dự kiến).

### 5.2 Gói PIL_FW: firmware trên STM32CubeIDE (XONG 2026-11-25, gồm cả 2 việc còn lại dưới đây)
- **Sở hữu:** `PIL/f411/` (gồm `Core/Src/pil_app.c`, `Core/Inc/pil_app.h`), `PIL/c/pil_proto.c/.h`, `PIL/matlab/pil_ping.m`, `PIL/docs/NoiDay.md`, `PIL/docs/backup/`; nhật ký `Tracking/historychat_pil_fw.md`.
- **Đã làm:** sao lưu Flash cũ; project `f411` (STM32F411VETx); clock HSI 16 MHz qua PLL lên 100 MHz, APB1 50 MHz; USART2 PA2/PA3 921 600 baud (BRR 54, sai số +0.47 %), nhận bằng ngắt vào vòng đệm 256 byte; vòng lệnh INIT/STEP/PING; DWT quanh đúng một `ctrl_step`; nạp và kiểm thanh ghi qua SWD; `pil_ping('COM3', 10000)` chạy 10 000 bước cho ba bộ không lỗi.
- **Kết quả đo trên chip (`ctrl_step`, -O2, có FMA):**

| Bộ | Trung bình | Lớn nhất | % của 1 ms (lớn nhất) |
|---|---|---|---|
| Map | 7.9 µs | 8.7 µs | 0.87 % |
| PID | 4.2 µs | 4.7 µs | 0.47 % |
| MapPID | 12.1 µs | 12.8 µs | 1.28 % |

  Flash 20.3 KB, RAM tĩnh 2.0 KB. Chip so SIL-s trên đầu vào tổng hợp: 2.0e-3 (Map), 3.8e-6 (PID), 2.1e-3 N·m (MapPID).
- **Việc còn lại:**
  1. **Đổi clock sang HSE 8 MHz**: định nghĩa `PIL_USE_HSE`, `PIL_HSE_HZ = 8000000` (PLL ví dụ M = 8, N = 200, P = 2 cho 100 MHz; kiểm lại theo RM0383), HSE kiểu Crystal, có phương án lùi về HSI nếu HSE không khởi động (chip không được treo). Kiểm lại: PING báo 100.000 MHz, `pil_ping` 10 000 bước không lỗi, thời gian `ctrl_step` ghi lại (số chu kỳ không đổi, chỉ đổi độ chính xác quy ra µs).
  2. **Chuyển `pil_ping.m` sang .NET SerialPort** (mục 3.3), đo lại thời gian một vòng; đóng cổng bằng `onCleanup`.
- Cập nhật `NoiDay.md` sau khi làm.

### 5.3 Gói PIL_SIM: cầu nối MATLAB và model vòng kín (XONG 2026-11-25)
- **Sở hữu:** `PIL/matlab/pil_crc16.m`, `pil_serial.m`, `pil_step.m`, `build_pil_model.m`, `test_pil_bridge.m`, `PIL/models/`; nhật ký `Tracking/historychat_pil_sim.md`.
- **Việc:**
  1. `pil_crc16.m` (qua mẫu 0x29B1); `pil_serial.m`: mở, đóng, gửi, nhận gói theo mục 4.3 bằng **.NET `System.IO.Ports.SerialPort`** (`NET.addAssembly('System')`), KHÔNG dùng `serialport`. Bắt buộc: luôn đóng cổng bằng `onCleanup` và có lệnh đóng tường minh; kiểm đóng gói rồi giải lại.
  2. `pil_step.m`: chế độ `'sil_d' | 'sil_s' | 'pil'`, giữ trạng thái và cổng bằng biến `persistent`; `'sil_d'`/`'sil_s'` gọi MEX của PIL_C; `'pil'` gọi `pil_serial`; có `pil_step('close')`. Ghi mỗi bước: T_a, số chu kỳ (PIL), thời gian một vòng.
  3. `build_pil_model.m(ctrl)`: chép `Model/original/Controllers/<Ctrl>/Model_<Ctrl>.mdl` thành `PIL/models/Model_<Ctrl>_PIL.mdl`, thay khối `<Ctrl>` bằng subsystem cùng tên cổng chứa khối MATLAB Function, chu kỳ mẫu `Ts_ctrl`, gọi `pil_step` qua `coder.extrinsic`; giữ nguyên mọi khối khác và cấu hình solver; `StopFcn` gọi `pil_step('close')`. Không ghi đè model gốc. (Hậu tố `_PIL` là ngoại lệ có chủ ý như `_VDB`.)
  4. `test_pil_bridge.m`: chạy `Model_<Ctrl>_PIL` ở `'sil_d'` một ca ngắn, so với MIL tại mẫu k·1 ms (seed 99999); in sai lệch.
  5. **Chạy thử với board:** `'pil'` 10 000 bước liên tục (kiểm không mất gói, không rò bộ nhớ), rồi 10 s vòng kín. **Đo chi phí Simulink gọi hàm ngoài mỗi bước** (so `'sil_d'` với `'pil'`) và ước lượng thời gian một ca 100 s.
- **Xong khi:** SIL-d vòng kín khớp MIL cho ba bộ; `'pil'` chạy 10 000 bước liên tục và 10 s vòng kín không lỗi; có số đo thời gian mỗi bước trong Simulink.

### 5.4 Gói PIL_RUN: chạy chính thức, phân tích, hình (XONG 2026-11-25)
- **Đã chạy 2026-11-25, 10:44 đến 12:35, không bước nào lỗi**, bằng `PIL/matlab/run_pil_all.m` (chạy hở, MIL, PIL, SIL-d và SIL-s, thử trễ; mỗi bước chạy tiếp được), sau đó `analyze_pil.m` và `plot_pil.m`. Kết quả: `PIL/results/PIL_replay_summary_s99999.csv`, `ssw_mil/`, `ssw_pil/`, `ssw_sil_d/`, `ssw_sil_s/`, `ssw_mil_delay1ms/`; chấm bằng đúng `run_cases(..., 'SSW')` của luận văn. Phép thử trễ đặt biến `ctrl_delay` có sẵn trong vòng kín (trễ vận chuyển giữa lệnh và Actuator, luận văn đặt 0), không sửa model.
- **Sở hữu:** `PIL/matlab/run_pil_replay.m`, `run_pil_cases.m`, `run_delay_test.m`, `run_pil_all.m`, `analyze_pil.m`, `plot_pil.m`, mọi file kết quả chính thức trong `PIL/results/` (trừ file `_io_` của PIL_C); nhật ký `Tracking/historychat_pil_run.md`.
- **Việc, theo thứ tự ưu tiên:**
  1. **Chạy hở trên chip:** phát lại 9 file `_io_` qua board, so với SIL-s và MIL từng mẫu (bổ sung số thật cho câu b; chỉ cần `pil_serial`, không cần Simulink).
  2. **Thời gian tính:** từ dữ liệu bước 1: trung bình, lớn nhất, phân vị 99.9 %, % của 1 ms; Flash và RAM (câu c).
  3. **Vòng kín:** MIL, SIL-d, SIL-s, PIL cho ba bộ × ba ca, seed 99999; E_RMS, S và thứ hạng bằng đúng hàm chấm của luận văn. Báo riêng các chỗ số thực đơn có thể gây lệch: khâu bù `Disc_H` của Map và MapPID (đã thấy lệch lớn nhất ở chạy hở), khâu tích phân (cộng dồn qua 100 000 bước) và khâu đạo hàm có lọc (hệ số `Kd/(Tf+Ts)` 30.6 và 18.3 nhân hiệu hai mẫu) của PID và MapPID; hai khâu sau mới là suy đoán, vòng kín mới cho số thật.
  4. **Phép thử trễ:** MIL thêm trễ một bước 1 ms ở `T_a` (thời gian tính lớn nhất 12.8 µs làm tròn lên bội của 1 ms, là cận trên bảo thủ), chạy ba ca, so E_RMS, S, thứ hạng (câu d).
  5. Hình: T_a MIL và PIL chồng nhau, phân bố thời gian tính; bảng chính MIL so PIL, bảng phụ SIL.
  6. Ảnh và video board đang chạy (người dùng chụp, lưu `PIL/docs/`).
- **Xong khi:** mọi số trong TheoDoi mục 7 có file csv nguồn trong `PIL/results/`, ghi dạng mô tả.

#### Kết quả (2026-11-25; bộ SSW, seed 99999; mô tả, không ngưỡng)

**Mốc MIL:** MIL chạy lại ở đây trùng đúng số của luận văn: sai lệch 0 ở mọi cửa sổ và mọi cột chỉ tiêu của ba bộ (`PIL_milcheck_s99999.csv`).

**Chạy hở trên chip** (9 lần phát lại, 900 009 bước; `PIL_replay_summary_s99999.csv`), sai lệch T_a lớn nhất theo bộ, đơn vị N·m (T_a lớn nhất trên các ca 7 đến 18 N·m):

| Bộ | chip so MIL | chip so SIL-s | SIL-s so MIL | thời gian tính: trung bình / phân vị 99.9 % / lớn nhất | lớn nhất, % của 1 ms |
|---|---|---|---|---|---|
| Map | 1.4e-3 | 2.4e-3 | 2.4e-3 | 8.1 / 8.7 / 8.9 µs | 0.89 % |
| PID | 1.5e-5 | 2.9e-6 | 1.5e-5 | 4.6 / 4.9 / 5.0 µs | 0.50 % |
| MapPID | 1.2e-3 | 2.2e-3 | 1.7e-3 | 12.3 / 13.0 / 13.2 µs (trung bình sửa từ 12.4: trung bình ba ca 12.34) | 1.32 % |

Tài nguyên (Release, -O2, cả ba bộ trong một firmware): Flash 20 488 byte (text và data, 3.9 % của 512 KB); RAM tĩnh 2 016 byte (data và bss, gồm 1.5 KB dành cho stack và heap; 1.5 % của 128 KB).

**Vòng kín** (cả ca 2 đến 100 s; `PIL_closedloop_s99999.csv`), E_RMS / S, đơn vị N·m:

| Ca | Bộ | MIL | PIL (STM32F411) | MIL trễ thêm 1 ms |
|---|---|---|---|---|
| STEADY | Map | 1.0580 / 0.1974 | 1.0580 / 0.1974 | 1.0583 / 0.1998 |
| STEADY | PID | 0.2493 / 0.5693 | 0.2493 / 0.5692 | 0.2507 / 0.5668 |
| STEADY | MapPID | 0.2498 / 0.5210 | 0.2497 / 0.5209 | 0.2510 / 0.5143 |
| SLIP | Map | 0.6895 / 0.2024 | 0.6895 / 0.2023 | 0.6905 / 0.2046 |
| SLIP | PID | 0.2052 / 0.4992 | 0.2052 / 0.4992 | 0.2101 / 0.4944 |
| SLIP | MapPID | 0.1973 / 0.4926 | 0.1975 / 0.4929 | 0.2012 / 0.4859 |
| WEAVE | Map | 1.4509 / 0.2894 | 1.4510 / 0.2893 | 1.4521 / 0.3043 |
| WEAVE | PID | 0.2034 / 0.8911 | 0.2034 / 0.8913 | 0.2101 / 0.8938 |
| WEAVE | MapPID | 0.2244 / 0.7580 | 0.2244 / 0.7581 | 0.2323 / 0.7535 |

Chênh lệch lớn nhất trên chín cặp bộ và ca:

| Phép so | E_RMS | S |
|---|---|---|
| PIL so MIL | 0.083 % (MapPID, SLIP) | 0.054 % (MapPID, SLIP) |
| SIL-d so MIL (cùng số thực kép) | 0.051 % (PID, SLIP) | 0.013 % |
| SIL-s so MIL | 0.051 % (PID, SLIP) | 0.025 % |
| PIL so SIL-s | 0.048 % | 0.071 % |
| MIL trễ 1 ms so MIL | +3.52 % (MapPID, WEAVE); mọi cặp đều tăng, từ +0.02 % | -1.36 % đến +5.18 % (Map, WEAVE) |

- **Thứ hạng** ba bộ theo E_RMS và theo S trong từng ca giữ nguyên ở cả SIL-d, SIL-s, PIL và phép thử trễ (`PIL_ranking_s99999.csv`). Lưu ý: ở STEADY, PID và MapPID chênh E_RMS chỉ 0.2 %, tức ngang nhau; thứ tự giữa hai bộ này ở đó không mang ý nghĩa.
- **T_a từng mẫu trong vòng kín** (`PIL_tasample_s99999.csv`, mẫu lưu mỗi 10 ms): PIL lệch MIL bằng các xung ngắn, RMS tối đa 0.042 N·m, đỉnh lớn nhất 0.80 N·m. Không phải riêng của số thực đơn hay của chip: SIL-d (số thực kép) cũng có đỉnh tới 0.89 N·m. Tính tay cho MỘT nấc lượng tử của cảm biến T_s (0.01 N·m) nhân độ lợi tức thời của bộ điều khiển (Map 6.77 × 5.86 = 39.7; PID Kp + Kd/(Tf+Ts) = 33.5; MapPID 60.1) và phần động cơ theo kịp trong 1 ms (46.6 %): 0.185, 0.156, 0.280 N·m. Độ cao trung vị của các xung trên 0.05 N·m ở ca SLIP (tính lại bằng `tools/make_fig_thesis_ch6_pil.m`, 2026-11-25): Map 0.172 (63 xung, lớn nhất 0.223), PID 0.155 (180 xung, lớn nhất 0.181), MapPID 0.097 (455 xung, lớn nhất 0.798). Khớp ở Map và PID: hai lần chạy lệch nhau rất ít, đến lúc bộ lượng tử làm tròn khác nấc thì T_a nhảy một xung. SỬA: bản trước ghi "thường gặp 0.185, 0.157, 0.277" không tái lập được bằng script; ở MapPID độ cao phân tán, chưa phân tích. Vì vậy vòng kín so bằng chỉ tiêu, không so từng mẫu. Ba trường hợp không có lần lật nào đáng kể (SIL-d, ca WEAVE) khớp MIL suốt 100 s (PID, MapPID tới 3e-9 N·m; Map tới 1e-5).
- **Chỗ nhạy của số thực đơn** (câu hỏi của bước 3): khâu bù `Disc_H` tạo lệch chạy hở cỡ 1e-3 N·m (Map, MapPID); PID (tích phân và đạo hàm có lọc) chỉ cỡ 1e-5 N·m sau 100 000 bước, không thấy trôi tích phân. Suy đoán trước đó rằng hai khâu của PID có thể gây lệch đáng kể KHÔNG xảy ra.
- **Hình:** `PIL_<CA>_cmp_s99999.png` (T_a MIL và PIL, hiệu), `PIL_exectime_s99999.png`, `PIL_bars_s99999.png`.
- **Đã viết vào luận văn (bản lẻ, 2026-11-25):** `Documents/Thesis/Verification/chuong6_xacthuc.txt` mục 6.2 (Bảng 6.5-6.7, Hình 6.4 khung chờ ảnh, Hình 6.5 `Hinh_6_5_PIL_SLIP.png`, Hình 6.6 `Hinh_6_6_PIL_Delta.png`), số và hình sinh bằng `tools/make_fig_thesis_ch6_pil.m`; chưa gộp vào `luanvan.*`.
- **Còn lại:** ảnh board cho Hình 6.4 và video (việc 6, người dùng).

---

## 6. MỐC THAM KHẢO (người dùng chốt 2026-11-25: CHỈ THAM KHẢO, KHÔNG xét đạt hay không đạt)

Kết quả Phần 2 báo dạng mô tả (số đo, sai lệch, so sánh), như Phần 1 đã bỏ ngưỡng. Cột phải chỉ để người đọc có cảm giác về độ lớn.

| Phép so | Đại lượng | Mốc tham khảo | Đã đo |
|---|---|---|---|
| SIL-d so MIL, chạy hở | sai lệch T_a lớn nhất | 1e-9 N·m (kiểm cài đặt của PIL_C) | 3.6e-15 đến 4.8e-12 N·m |
| SIL-s so MIL, chạy hở | sai lệch T_a lớn nhất | không có mốc, chỉ báo cáo | tới 2.4e-3 N·m |
| PIL so SIL-s, chạy hở | sai lệch T_a lớn nhất | 1e-4 N·m (khác trình biên dịch, FMA) | tới 2.4e-3 N·m (Map, MapPID), 2.9e-6 (PID): LỚN HƠN mốc ở hai bộ có `Disc_H` |
| SIL-s so SIL-d, vòng kín | E_RMS, S | lệch 0.5 %, thứ hạng có đổi không | tối đa 0.029 % (E_RMS), 0.035 % (S); không đổi |
| PIL so SIL-s, vòng kín | E_RMS, S | lệch 0.1 % | tối đa 0.048 % (E_RMS), 0.071 % (S) |
| Thời gian tính | lớn nhất mỗi bước | 500 µs (nửa chu kỳ 1 ms) | 5.0 đến 13.2 µs |
| Phép thử trễ | thứ hạng | có đổi không (báo mức đổi E_RMS, S) | không đổi; E_RMS +0.02 đến +3.5 %, S -1.4 đến +5.2 % |

---

## 7. LỊCH (đóng băng kết quả 29/11)

| Ngày | Việc |
|---|---|
| 25/11 | PIL_C xong, PIL_FW xong về chức năng, đo độ trễ xong, kế hoạch viết lại (đã làm) |
| 25-26/11 | PIL_SIM; PIL_FW đổi HSE và chuyển `pil_ping` sang .NET (song song) |
| 26/11 | ghép: `'pil'` 10 000 bước và 10 s vòng kín với board; đo thời gian mỗi bước trong Simulink |
| 27/11 | PIL_RUN: chạy hở và thời gian tính trước, rồi vòng kín và phép thử trễ (ước khoảng 30 phút đến vài giờ tùy chi phí Simulink) |
| 28/11 | phân tích, hình, ghi TheoDoi mục 7; dự phòng |
| 29/11 | đóng băng |

THỰC TẾ: PIL_SIM, ghép với board, PIL_RUN, phân tích, hình và ghi TheoDoi mục 7 đều xong trong ngày 25/11.

Nếu chậm lịch: giữ bước 1-2 của PIL_RUN (chạy hở trên chip và thời gian tính, trả lời câu a, b, c); vòng kín và phép thử trễ làm sau nếu còn thời gian.

---

## 8. ĐƯA VÀO LUẬN VĂN (Phần 3, sau 29/11)

- Mục mới "Chạy bộ điều khiển trên vi điều khiển" trong chương kiểm chứng: ảnh board đang chạy; sơ đồ vòng PIL; bảng thời gian tính và tài nguyên; bảng chính MIL so PIL (E_RMS, S, thứ hạng); bảng phụ SIL (mã C so mô hình, số thực đơn); kết quả phép thử trễ.
- Ghi trung thực: mã C viết tay (không phải mã sinh tự động); vòng kín chạy kiểu chờ từng bước, không thời gian thực; chip 100 MHz (ECU trợ lực lái thật thường 200-300 MHz, nên thời gian đo được là cận trên); có FMA trên chip; kết quả báo dạng mô tả, không ngưỡng.
- Giới hạn (chương kết luận): chưa HIL, chưa cảm biến và động cơ thật, chưa CAN, chưa người lái.
- Hướng phát triển: sinh mã tự động từ model (Embedded Coder) để đối chiếu với mã viết tay; chạy trên chip ô tô 200-300 MHz.

---

## 9. RỦI RO

| Rủi ro | Mức | Dấu hiệu | Cách xử lý |
|---|---|---|---|
| Quên đóng cổng .NET khi MATLAB báo lỗi hoặc Simulink dừng giữa chừng | trung bình | COM3 báo "access denied" ở lần sau, CubeIDE hay CubeProgrammer không mở được | `onCleanup`, `StopFcn`, `pil_step('close')`; nếu kẹt thì khởi động lại MATLAB |
| Chi phí Simulink gọi hàm ngoài mỗi bước làm vòng kín chậm | trung bình (thời gian, không phải đúng sai) | 1 ca 100 s lâu hơn nhiều so với 3 phút | đo ở PIL_SIM bước 5; chạy qua đêm; hoặc chỉ chạy cửa sổ chấm của ba ca (ghi lại) |
| Chạy dài với .NET mất gói hoặc rò bộ nhớ | trung bình | quá hạn, sai CRC sau nhiều bước | chạy thử 10 000 bước liên tục trước khi chạy chính thức; gửi lại một lần |
| HSE 8 MHz sai hoặc không khởi động | thấp đến trung bình | chip treo sau khi nạp, PING không trả lời | phương án lùi về HSI trong firmware; nếu cần xác nhận thì chụp gần thạch anh X2 hoặc đọc sơ đồ MB1115 |
| Bấm Generate Code trên `f411.ioc` | thấp đến trung bình | mất phần móc vào `main.c` | không bấm; nếu cần thì PIL_FW kiểm lại sau khi sinh |
| PIL lệch SIL-s vì FMA và khác trình biên dịch | thấp | lệch cỡ 1e-6 đến 1e-3 N·m | ghi cờ biên dịch; nếu cần tách thì thử `-ffp-contract=off` trên chip (chỉ để chẩn đoán) |
| .NET chỉ chạy trên Windows, rút cáp USB khi đang chạy có thể làm treo MATLAB | thấp | | ghi giới hạn trong README; không rút cáp khi chạy |
| Mã C lệch mô hình khi json đổi | thấp (tham số đã chốt 27/10) | | sinh lại `ctrl_params.h`, MEX, chạy lại `test_ctrl_sil` |
| Hội đồng hỏi vì sao không dùng mã sinh tự động | thấp đến trung bình | | trả lời theo mục 2.1b: mã viết tay đã khớp mô hình 1e-12 N·m, số thực đơn đổi bằng một dòng, gencode single cần đổi kiểu model; nêu là hướng phát triển |
| Số thực đơn bị khuếch đại trong vòng kín (khâu tích phân, khâu đạo hàm) | ĐÃ ĐO 2026-11-25: không thấy | PIL lệch MIL tối đa 0.083 % E_RMS, cùng cỡ SIL-d (số thực kép) | mục 5.4 |
| Không kịp 29/11 | trung bình | chậm lịch | ưu tiên chạy hở trên chip và thời gian tính (mục 7) |

---

## 10. PHỤ LỤC: NỘI DUNG GỐC CỦA PHẦN 2 (chuyển từ KeHoach_KiemChung.md ngày 2026-11-24, để tra)

Bản viết trước khi đổi sang PIL tự làm. Mục 2.1 (mục tiêu), 2.6 (rủi ro) và 2.7 (đưa vào luận văn) vẫn đúng; 2.2-2.4 (dùng gói MathWorks, MIL single, đầu ra ở `Result/Verification/PIL/`) và 2.5 (ngưỡng) đã được thay bằng mục 2-8 ở trên. Số mục dưới đây giữ như bản gốc.

### 2.1 Mục tiêu và lý do
Chạy code C sinh tự động của Map, PID, MapPID trên STM32F411 trong chế độ PIL (processor-in-the-loop: bộ điều khiển chạy trên chip, plant vẫn chạy trong Simulink, trao đổi qua cổng nối tiếp mỗi bước 1 ms). Trả lời: đưa bộ điều khiển xuống phần cứng thật thì (a) code sinh tự động có đúng thiết kế không, (b) số thực đơn (FPU của F411 chỉ hỗ trợ single) có làm đổi kết quả và thứ hạng không, (c) thời gian tính có đủ nhanh cho chu kỳ 1 ms không, (d) nếu thêm trễ tính toán đúng bằng thời gian đo được thì kết quả đổi bao nhiêu. Hội đồng hay hỏi "bộ điều khiển có chạy được trên ECU thật không". PIL KHÔNG kiểm plant, cảm biến thật, động cơ thật, CAN, người lái (hướng phát triển: HIL).

### 2.2 Cần gì
- Board STM32F411 đã có (CHƯA rõ Nucleo-F411RE hay Black Pill STM32F411CEU6; hỏi người dùng). Nucleo-F411RE: có ST-LINK sẵn, kênh PIL qua USART2 (cổng COM ảo). Black Pill: cần thêm ST-LINK V2 (SWD) và bộ chuyển USB-UART trên USART1 (PA9/PA10); tự tạo file `.ioc` trong STM32CubeMX (clock 100 MHz).
- MATLAB R2023a trên PC đã có license `RTW_Embedded_Coder`, MATLAB Coder, Simulink Coder (kiểm lại bằng `license('test','RTW_Embedded_Coder')`).
- Gói "Embedded Coder Support Package for STMicroelectronics STM32 Processors" bản cho R2023a (https://www.mathworks.com/matlabcentral/fileexchange/43093 ; hỗ trợ dòng F4xx, có PIL kèm đo thời gian thực thi). Từ R2026a gói được thay bằng STM32 Microcontroller Blockset, không ảnh hưởng R2023a.
- STM32CubeMX đúng phiên bản trình cài gói yêu cầu, STM32CubeProgrammer, driver ST-LINK.
- Model bộ điều khiển: `Model/original/Controllers/{Map,PID,MapPID}/<Ctrl>.mdl` (rời rạc 1 ms, double); vòng kín `Model_<Ctrl>.mdl`.

### 2.3 Các bước
0. **Đặt giao thức trước khi chạy** (ngưỡng ở 2.5, các ca chạy, seed 99999) và ghi vào `TheoDoi_KiemChung.md`. Hỏi người dùng loại board.
1. Cài gói, CubeMX, CubeProgrammer, driver; chạy ví dụ PIL của gói để chắc chuỗi công cụ chạy. Ghi phiên bản từng công cụ.
2. Chép bộ điều khiển sang `Model/validation/PIL/` (KHÔNG sửa model gốc): đổi thành Model Reference (vào T_s,m, v_m, a_y,m và các cổng bộ đó dùng; ra T_a,cmd); bỏ From/Goto qua biên và ToWorkspace bên trong; fixed-step 1 ms; tạo biến thể single.
3. Chuỗi chạy cho từng bộ: MIL double (mô phỏng mô hình) → MIL single → SIL (code C chạy trên máy tính) → PIL. Lần đầu chạy cửa sổ ngắn (10 s) để đo tốc độ PIL; ca 140 s có 140 000 bước, ước 10-30 phút mỗi lần; chậm thì tăng baud (ví dụ 921 600) hoặc chỉ chạy các cửa sổ chấm của STEADY, SLIP, WEAVE.
4. Đo: sai lệch SIL so PIL; sai lệch double so single (E_RMS, S, thứ hạng); thời gian thực thi trung bình và lớn nhất mỗi bước; % CPU; Flash, RAM.
5. **Phép thử trễ:** thêm vào mô phỏng MIL một trễ đúng bằng thời gian thực thi lớn nhất đo được ở bước 4 (làm tròn lên bội của 1 ms nếu cần), chạy lại ba ca, so E_RMS, S, thứ hạng.
6. Ảnh và video board đang chạy (cho phần trực quan).

### 2.4 Đầu ra
`Result/Verification/PIL/`: `PIL_<Ctrl>_cmp.png` (T_a,cmd MIL và PIL chồng nhau), `PIL_exectime.png`, `PIL_metrics.csv`, `PIL_delay.csv`, ảnh và video board, ghi phiên bản công cụ.

### 2.5 Ngưỡng đề xuất (CHỜ CHỐT, đặt trước khi chạy)
- SIL so PIL: sai lệch T_a,cmd lớn nhất ≤ 1e-5 N·m.
- Double so single: E_RMS và S lệch ≤ 0.5 %, thứ hạng không đổi.
- Thời gian thực thi lớn nhất ≤ 500 µs (một nửa chu kỳ 1 ms).
- Phép thử trễ: thứ hạng không đổi (báo mức thay đổi E_RMS, S).

**Ngưỡng đã chốt:** (chưa)

### 2.6 Rủi ro và cách khắc phục
| Rủi ro | Khắc phục |
|---|---|
| Phiên bản CubeMX không khớp gói | cài đúng bản trình cài gói chỉ định; xem tài liệu gói bản R2023a |
| Board là Black Pill, không có ST-LINK | mua ST-LINK V2 và USB-UART (rẻ); hoặc mua Nucleo-F411RE |
| Khối không sinh code được (MATLAB Function dùng hàm không hỗ trợ, ToWorkspace, Goto qua biên) | sửa trong bản chép ở `Model/validation/PIL/` |
| F411 chỉ có FPU số thực đơn, double chạy phần mềm rất chậm | dùng biến thể single (bước 2); báo double so single |
| F411 100 MHz, ECU EPS thật 200-300 MHz | ghi thời gian đo được là cận trên |
| PIL qua UART quá chậm | tăng baud; chạy cửa sổ chấm; chạy qua đêm |
| Không có CAN | không làm CAN (đã chốt); trễ CAN ước 0.3-1 ms nằm trong phép thử trễ bước 5 |

### 2.7 Đưa vào luận văn
Mục mới "Chạy bộ điều khiển trên vi điều khiển" (chương 5): ảnh board, bảng thời gian thực thi, bảng double so single, kết quả phép thử trễ. Giới hạn ở chương 6: chưa HIL, chưa cảm biến và motor thật.

**Nguồn phần cứng và phần mềm:** Embedded Coder Support Package for STM32 (https://www.mathworks.com/matlabcentral/fileexchange/43093); hướng dẫn PIL của gói (https://www.mathworks.com/help/stm32b/ug/pil-execution-matlab-coder.html); trang hỗ trợ STM32 (https://www.mathworks.com/hardware-support/stm32.html). Không dùng được trên máy này (không cài thêm gói).
