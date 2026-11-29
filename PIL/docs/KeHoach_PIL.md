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
| Viết luận văn | mục chạy trên vi điều khiển | bản lẻ `Documents/Thesis/Verification/muc5_2_PIL.*` (mục 5.2, 28/11) | chỉ so PIL với MIL |
| **K1: PIL thời gian thực** (góp ý buổi báo cáo 28/11, `Documents/Thesis/KeHoach_GopY_2811.md`) | nhịp 1 ms do chip tạo, đo thời gian trên chip và đo độc lập | **KẾ HOẠCH, CHỜ CHỐT** (mục 11) | quyết định giữ hay bỏ mục 5.2 ngày 04/12 |

Mã, firmware và kết quả của các gói trên đã commit (4936c9b, 27/11).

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

---

## 11. GÓI K1: TRIỂN KHAI TRÊN XE KHÁC MIL THẾ NÀO (PIL thời gian thực và trễ; góp ý buổi báo cáo 28/11; kế hoạch viết 2026-11-29, bản 2 cùng ngày, CHƯA LÀM, chờ người dùng chốt mục 11.8)

Gói K1 trong `Documents/Thesis/KeHoach_GopY_2811.md` (góp ý G1). Khung VERIFY_P2 điều phối và tự làm; chỉ tách PIL_FW hay PIL_SIM ra khung riêng nếu người dùng muốn chạy song song. Sở hữu theo mục 2 của file góp ý: `PIL/**`, `Documents/Thesis/Verification/muc5_2_PIL.*`, `Documents/Thesis/figures/Hinh_PIL_*`, `tools/make_fig_thesis_pil*`, `tools/make_thesis_5_2.py`, nhật ký `historychat_verify_p2.md`, `historychat_pil_*.md`. Không sửa `Model/`, `draft/v3/`.

### 11.0 Câu hỏi chính (bản 2, người dùng chốt 2026-11-29; thay cách đặt vấn đề ở 11.1)

**Khi triển khai trên xe thật, bộ điều khiển chạy khác MIL ở đâu, khác bao nhiêu, có chấp nhận được không.** MIL chạy theo bước thời gian của Simulink: tính tức thì, chu kỳ đều tuyệt đối, tín hiệu cảm biến đến không trễ, số thực kép. Trên xe, mỗi điều đó đều khác. "Thời gian thực" (bậc 1 ở 11.3) chỉ là MỘT phần của câu trả lời: phần tốc độ xử lý của ECU.

**Bảng khác biệt giữa MIL và triển khai thật** (đây là khung của tiểu mục mới trong 5.2; mỗi dòng phải có cột kết quả khi xong):

| # | Khác biệt | Trên xe thật | Trong MIL | Cách lượng hóa | Trạng thái |
|---|---|---|---|---|---|
| D1 | Mã và số học | Mã C trên ECU, số thực đơn (hoặc số nguyên cố định) | Khối Simulink, số thực kép | PIL so MIL (mục 5.4) | ĐÃ CÓ: E_RMS lệch tối đa 0.083 %, S 0.054 %, thứ hạng giữ |
| D2 | Thời gian tính của ECU | Mỗi bước mất một khoảng thời gian thật | Bằng 0 | Đo trên chip trong ngắt 1 kHz thật (bậc 1) | Đo chờ từng bước: tối đa 13.2 µs (1.3 % chu kỳ); CHƯA đo trong ngắt |
| D3 | Độ đều của chu kỳ 1 ms | Bộ định thời, độ trễ ngắt, ngắt khác, truyền thông | Đều tuyệt đối | Đo trên chip (bậc 1, 3) và bằng dụng cụ (bậc 2) | CHƯA |
| D4 | Trễ của cả vòng phản hồi T_s | Đọc cảm biến mô-men (SENT hoặc ADC) + tính + đưa lệnh ra bộ điều khiển dòng điện: tổng cỡ 0 đến vài ms [CẦN NGUỒN cho từng thành phần] | Không trễ, chỉ có ZOH 1 ms của cảm biến và động cơ bậc nhất 1.6 ms | Quét `ctrl_delay` (biến có sẵn, trễ thuần trên lệnh T_a) 0, 1, 2, 3, 5, 10 ms. Lý do dùng một biến: trong vòng phản hồi T_s, trễ ở cảm biến, ở tính toán và ở lệnh nối tiếp nhau nên cộng lại thành trễ tổng của vòng; chỉ đường giá trị đặt (qua v, a_y) không đi qua cảm biến T_s | Đã có 1 ms (E_RMS +0.02 đến +3.52 %, thứ hạng giữ); CHƯA quét |
| D5 | Tín hiệu qua CAN (v, a_y) | Chu kỳ khung và độ trễ của CAN, cỡ 10-20 ms [CẦN NGUỒN; `sensors.json` ghi 10 ms là GIẢ ĐỊNH] | Cập nhật 10 ms, không trễ thêm | Quét `sens_Tupd_v`, `sens_Tupd_a_y` (biến có sẵn) 10, 20, 50, 100 ms; chu kỳ dài hơn dùng làm cách gần đúng cho trễ (không có biến trễ thuần trên v, a_y, không sửa model) | CHƯA |
| D6 | Cảm biến thật | Nhiễu, lượng tử, lệch không, trôi | Nhiễu và lượng tử theo Bảng 3.1 | Mức nhiễu 0.5 và 2 lần thuộc gói K2; lệch không, trôi: chỉ nêu | thuộc K2 / chỉ nêu |
| D7 | Đối tượng thật khác mô hình | Thông số xe đổi theo tải, lốp | Một bộ thông số | Mục 5.1 (xác thực) và gói K3 (độ nhạy) | thuộc K3 |
| D8 | Những gì PIL và MIL đều không có | Mất khung CAN, chẩn đoán lỗi, an toàn chức năng (ISO 26262), giới hạn dòng theo điện áp ắc quy và nhiệt | Không có | Chỉ nêu trong giới hạn | chỉ nêu |

**"Chấp nhận được" đọc theo đúng quy tắc của Chương 4** (không đặt ngưỡng mới): một khác biệt coi là không đáng kể nếu chênh lệch E_RMS, S nhỏ hơn độ phân tán theo seed của chính cặp đó ở Chương 4, và đặt cạnh mốc cảm nhận JND 10.2-18 % [26]; ngoài ra thứ hạng ba bộ có giữ không, và vòng kín có dao động không. Với D4, D5 kết quả là một **mức trễ chịu được** (trễ lớn nhất mà các điều trên còn đúng), so với giá trị thực tế của D2 và của cảm biến, CAN.

**Phần B (MỚI): quét trễ trong MIL** cho D4, D5. Chạy bằng `run_cases(..., 'SSW')` như mục 5.4, ba bộ × ba kịch bản, mỗi lần đổi một biến, seed 99999 trước; mức nào chạm ngưỡng "đáng kể" thì chạy thêm năm seed 99995-99999 để so độ phân tán. Kết quả `PIL/results/delay_sweep/`, bảng `PIL_delay_sweep_s99999.csv`; dọn thư mục rỗng mà `run_cases` tạo trong `Result/` (bài học mục 5.4). Không sửa model; `ctrl_delay` và `sens_Tupd_*` là biến của base workspace. Ước 3 × 3 × (5 + 3 + 1) = 81 lần chạy 100 s mô phỏng (đo thời gian thật ở lần đầu rồi ước lại). Đầu ra cho luận văn: một hình E_RMS và S theo trễ của ba bộ, một câu mức trễ chịu được.

**Pacer (phương án P ở 11.4) đổi vai:** chỉ dùng để cho thấy bộ thử máy tính và USB không mô phỏng được truyền thông của xe (mỗi vòng khoảng 2 ms); đây là giới hạn của bộ thử, không phải của bộ điều khiển. Chạy ở chế độ thường của Simulink Desktop Real-Time; KHÔNG dùng kernel mode (làm sập laptop ngày 29/11, Lượt 46 nhật ký VERIFY_P2).

**Tiểu mục mới trong 5.2** (tên dự kiến "Khác biệt khi triển khai trên xe"): bảng D1-D8 với kết quả; một hình thời gian tính và chu kỳ trên chip (bậc 1); một hình chỉ tiêu theo trễ (phần B); một đoạn kết luận chấp nhận được hay không theo tiêu chí trên, và các điều chưa kiểm (D6-D8).

### 11.0b Các yếu tố có thể làm MIL lệch HIL và xe thật, xếp theo độ quan trọng (bản 3, 2026-11-29; thay bảng D1-D8 ở 11.0 khi chốt)

Độ quan trọng = khả năng làm đổi kết luận của luận văn (thứ hạng ba bộ, "MapPID giữ mô-men lái mục tiêu"), nhân với độ lớn thực tế của yếu tố đó. Khả thi = làm xong và có số trước tối 03/12. Biến có sẵn trong base workspace (không sửa model): `ctrl_delay` (trễ thuần trên lệnh), `motor_wm` (băng thông động cơ), `act_gain_mult` (hệ số mô-men động cơ), `sens_Tupd_*` (chu kỳ cập nhật), bước lượng tử và nhiễu của từng cảm biến (`sensor_noise_vars`). Lệch không của cảm biến và mô hình tay người KHÔNG có biến: phải chép model vòng kín sang `PIL/models/` rồi thêm khối (như `build_pil_model`), không sửa `Model/original/`.

| Hạng | Yếu tố | Vì sao MIL có thể lệch thực tế | Trong MIL hiện nay | Phương án kiểm | Khả thi | Cần board |
|---|---|---|---|---|---|---|
| **Cao** 1 | Người lái thật nắm vô-lăng | MIL lái bằng góc vô-lăng đặt trước, mô-men trợ lực không tác động ngược lại góc; tay người có độ cứng, quán tính và phản ứng, là yếu tố quen thuộc gây dao động vòng trợ lực | Nguồn góc, độc lập bộ điều khiển (`make_cases.m`) | Thay nguồn góc bằng mô hình tay người khối lượng-lò xo-giảm chấn có nguồn tài liệu, kiểm dao động và chỉ tiêu | THẤP (sửa cấu trúc đối tượng, cần nguồn tham số tay người; không kịp) | không |
| **Cao** 2 | Trễ tổng của vòng phản hồi T_s | Lọc chống răng cưa và đọc cảm biến (SENT hoặc ADC), thời gian tính, chu kỳ PWM và vòng dòng điện đều thêm trễ; PID và MapPID có khâu đạo hàm, nhạy với trễ | Không trễ | Quét `ctrl_delay` 0, 1, 2, 3, 5, 10 ms: tìm mức trễ chịu được | CAO (biến có sẵn, khoảng nửa ngày máy) | không (board chỉ cho số đo phần tính) |
| **Cao** 3 | Động cơ trợ lực yếu hoặc chậm hơn | Băng thông vòng dòng điện thật, giảm mô-men khi điện áp ắc quy thấp hay động cơ nóng | Bậc nhất 100 Hz, hệ số 1 | Quét `motor_wm` (100, 50, 25 Hz) và `act_gain_mult` (0.8, 1.2) | CAO (biến có sẵn) | không |
| **Cao** 4 | Sai lệch của a_y và v | a_y đo lệch do mặt đường nghiêng, lắp đặt, lệch không; v sai 2-3 % do bán kính lốp; hai tín hiệu này quyết định mô-men lái mục tiêu T_d,ref của PID và MapPID, và bản đồ của Map | Chỉ nhiễu và lượng tử | Thêm lệch không và sai số tỉ lệ cho a_y, v trong bản chép model ở `PIL/models/`; quét lệch a_y ±0.02 g, v ±3 % (mức CẦN NGUỒN) | TRUNG BÌNH (0.5-1 ngày) | không |
| **Cao** 5 | Lệch không, trôi của cảm biến mô-men T_s | Lệch không đi thẳng vào sai số bám; khâu tích phân bám theo giá trị sai nên trợ lực lệch tĩnh | Chỉ nhiễu và lượng tử | Như 4, quét lệch T_s (mức CẦN NGUỒN, ví dụ theo bảng thông số cảm biến Valeo [21]) | TRUNG BÌNH | không |
| Trung bình 6 | Bộ lọc tín hiệu T_s trong ECU | ECU thật thường lọc mô-men đo; bộ lọc thêm trễ pha | Không lọc | Gộp vào hạng 2 (một bộ lọc bậc nhất hằng số tau gần bằng trễ tau); nếu cần thì thêm khối lọc trong bản chép model | CAO nếu gộp | không |
| Trung bình 7 | CAN: chu kỳ, trễ, mất khung | Chu kỳ khung của ESC, độ trễ hàng đợi, có lúc mất khung | Cập nhật 10 ms, không trễ, không mất | Quét `sens_Tupd_v`, `sens_Tupd_a_y` 10, 20, 50, 100 ms; mất khung chỉ nêu | CAO (phần chu kỳ) | không |
| Trung bình 8 | Bộ giải đối tượng trên máy HIL | Máy HIL giải đối tượng bằng bước cố định (ví dụ ode4 1 ms hoặc 0.1 ms), MIL dùng bước thay đổi; chỉ là khác biệt MIL so HIL, không phải so xe | Bước thay đổi | Chạy MIL với bộ giải bước cố định qua `Simulink.SimulationInput` (không sửa file model), so chỉ tiêu | CAO | không |
| Trung bình 9 | Nhiễu cảm biến mức khác | Cảm biến thật ồn hơn hoặc ít hơn giả định | Theo Bảng 3.1 | Gói K2 (0.5 và 2 lần) | thuộc K2 | không |
| Trung bình 10 | Đối tượng khác mô hình | Lốp, ma sát cột lái, thông số xe | Một bộ thông số | Mục 5.1 và gói K3 | thuộc K3 | không |
| Thấp 11 | Số học và mã trên ECU | Số thực đơn, FMA, trình biên dịch | Số thực kép, khối Simulink | PIL so MIL | ĐÃ CÓ: E_RMS lệch tối đa 0.083 %, thứ hạng giữ | **có** (đã làm) |
| Thấp 12 | Thời gian tính, quá hạn | ECU tính không kịp trong 1 ms | Tính tức thì | Bậc 1 (ngắt 1 kHz trên chip) | CAO; đã biết 13.2 µs, 1.3 % chu kỳ khi chờ từng bước | **có** |
| Thấp 13 | Độ rung chu kỳ | Độ trễ ngắt, ngắt khác, truyền thông | Đều tuyệt đối | Bậc 1-3 trên chip, kiểm bằng logic analyzer | CAO (có dụng cụ) | **có** |
| Thấp 14 | Khe hở, đàn hồi hộp giảm tốc, gợn mô-men động cơ | Không có trong mô hình cột lái | Không có | Chỉ nêu (cần mô hình và số đo) | THẤP | không |
| Thấp 15 | Khởi động, chuyển chế độ, chẩn đoán lỗi, an toàn chức năng (ISO 26262), giới hạn nhiệt | Phần mềm ECU thật còn nhiều lớp ngoài luật điều khiển | Không có | Chỉ nêu trong giới hạn | không làm | không |

**Vai trò của board sau khi xếp hạng:** board chỉ trả lời được các yếu tố về phía ECU (hạng 11-13), và đó là các yếu tố ít rủi ro nhất: số học đã đo, lệch rất nhỏ; thời gian tính 1.3 % chu kỳ. Board vẫn cần vì (a) nó biến hai yếu tố này từ giả định thành SỐ ĐO trên vi điều khiển thật, và (b) mức trễ chịu được ở hạng 2 chỉ có nghĩa khi đặt cạnh trễ thật đã đo của phần tính; thầy cũng yêu cầu đo trên chip. Nhưng không nên dồn phần lớn thời gian vào board: các yếu tố quan trọng nhất (hạng 2-5, 7, 8) kiểm bằng MIL, không cần board.

**Đề xuất thứ tự làm** (thay lịch 11.7 khi chốt):
1. MIL, biến có sẵn, chạy máy trong lúc làm việc khác: hạng 2, 3, 7, 8 (khoảng 1 ngày máy).
2. Board bậc 1 bằng phương án A (nạp đoạn vào Flash, đơn giản nhất, 1 ngày) thay vì B: đủ cho hạng 12, 13; chỉ làm B nếu còn thời gian.
3. Bản chép model có lệch không cảm biến: hạng 4, 5 (0.5-1 ngày), sau khi tìm được nguồn cho mức lệch.
4. Hạng 1, 14, 15: viết thành giới hạn và hướng phát triển (HIL có người lái hoặc mô hình tay người).
Tiêu chí "chấp nhận được" như 11.0 (theo quy tắc Chương 4); mỗi yếu tố báo mức chịu được và so với giá trị thực tế có nguồn.

### 11.0c Chọn việc tới 04/12 (bản 4, 2026-11-29, CHỜ CHỐT; thay 11.3, 11.4, 11.7 khi chốt)

**Phần thầy gợi ý, làm thành "vòng kín thời gian thực" (gọi tắt RT):** đối tượng chạy trên máy tính theo đồng hồ thật (Simulink chế độ thường, khối Real-Time Synchronization 1 ms; nếu không được thì Simulation Pacing có sẵn của Simulink, không cần driver), bộ điều khiển chạy trên chip theo ngắt 1 kHz CỦA CHIP. Hai bên KHÔNG chờ nhau: mỗi bước máy tính gửi tín hiệu đo mới nhất và lấy lệnh mới nhất chip đã gửi; chip mỗi ngắt dùng gói đầu vào mới nhất đã nhận, tính, gửi lệnh kèm số bước của đầu vào đã dùng. Nhờ số bước đó, máy tính đo được trễ hiệu dụng của từng lệnh (số bước giữa lúc đo và lúc lệnh được áp vào đối tượng). Trực quan: scope Simulink chạy theo thời gian thật, quay video được.

**RT trả lời các yếu tố nào trong bảng 11.0b:**
- Hạng 2 (trễ tổng của vòng): đo được trễ THẬT của bộ thử và ảnh hưởng của nó lên E_RMS, S, thứ hạng. Quan trọng hơn: so kết quả RT với MIL có thêm đúng trễ đã đo (từ quét `ctrl_delay`); nếu khớp thì mô hình "MIL + trễ" dự báo đúng một hệ chạy thời gian thật, và quét trễ dùng được để suy cho các mức trễ của xe.
- Hạng 12, 13 (thời gian tính, độ rung chu kỳ): đo trên chip trong ngắt thật, khi chip đang vừa tính vừa truyền.
- Hạng 11 (số học): chạy lại trong vòng kín.
- Yếu tố mới chỉ RT mới có: hai đồng hồ độc lập (máy tính và chip), lấy mẫu không đồng bộ, gói đến lệch pha hoặc trễ thất thường; giống lệch đồng bộ giữa ECU và cảm biến trên xe.
- KHÔNG trả lời: hạng 1 (người lái), 3 (động cơ), 4, 5 (lệch cảm biến), 7 (CAN thật), 8 (bộ giải HIL), 9, 10, 14, 15. Lưu ý: trễ của bộ thử qua USB (khoảng 1-2 ms) không phải trễ của xe; với đường T_s thì đó là trường hợp xấu hơn thực tế.

**Rủi ro lớn nhất của RT: máy tính có giữ được 1 ms không.** Số đo có sẵn (`historychat_pil_sim.md`, Lượt 1): riêng phần Simulink và các khối ngoài bộ điều khiển đã tốn 0.54-0.91 ms mỗi bước ở chế độ thường; cả bước SIL-d 0.85-1.08 ms. Tức là sát biên 1 ms. Vì vậy làm **phép thử chặn G0 trước** (nửa ngày, không cần board, không động tới nhân Windows): `Model_<Ctrl>_PIL` ở chế độ `sil_d`, bộ giải bước cố định 1 ms, khối Real-Time Synchronization 1 ms, chạy 10-100 s, đếm số tick trễ. Nếu trễ nhiều thì thử, theo thứ tự: tắt bớt ghi tín hiệu, chế độ Accelerator (kiểm khối có hỗ trợ không), bỏ khối MATLAB Function gọi extrinsic bằng S-function MEX. Nếu vẫn không giữ được 1 ms thì RT chạy ở 1 ms và báo số tick trễ trung thực (vẫn trực quan), hoặc người dùng quyết các phương án ngoài lịch: tắt Memory Integrity tạm thời để dùng kernel mode (máy đã sập một lần, đối tượng phải sinh mã được và đổi sang khối truyền nối tiếp của sldrt), hoặc đưa đối tượng lên chip (bậc 4). Không đề xuất môi trường mô phỏng khác (Python, Modelica): phải viết và kiểm lại cả đối tượng, không kịp và mất tính so được với MIL.

**Thứ tự làm tới 04/12:**

| Ngày | Việc | Trả lời hạng |
|---|---|---|
| CN 29/11 | G0 (máy tính có giữ 1 ms không) | điều kiện của RT |
| T2 30/11 | Firmware chế độ RT: TIM2 1 kHz, dùng gói mới nhất, DWT (chu kỳ, thời gian tính), PD13, gửi kèm số bước. Đêm: MIL quét `ctrl_delay` 0-10 ms (hạng 2) | 2, 12, 13 |
| T3 01/12 | Phía máy tính: cầu nối không chờ, model RT; chạy ba bộ trên SLIP (rồi STEADY, WEAVE nếu kịp), mỗi lần 100 s thật; quay video. Đêm: MIL quét động cơ `motor_wm`, `act_gain_mult` (hạng 3) và chu kỳ CAN (hạng 7) | 2, 3, 7, 11-13 |
| T4 02/12 | Phân tích: phân bố trễ hiệu dụng, chu kỳ, thời gian tính; RT so MIL và so MIL có cùng trễ; hình. Nếu còn thời gian: bộ giải bước cố định (hạng 8) | 2, 8 |
| T5 03/12 | Viết tiểu mục "Khác biệt khi triển khai trên xe" (bảng 11.0b với kết quả, hình RT, hình quét trễ, giới hạn); dựng docx, pdf; nộp tối | |
| T6 04/12 | Quyết định giữ hay bỏ 5.2 | |

Bỏ khỏi lịch, ghi thành giới hạn: hạng 1 (người lái), 4, 5 (lệch cảm biến, cần bản chép model và nguồn mức lệch), 14, 15. Phát lại thời gian thực từ Flash (phương án A ở 11.4) và truyền liên tục (B) không làm nữa: RT đã cho số đo thời gian trên chip trong ngắt thật; tính đúng từng bit đã kiểm ở phép chờ từng bước.

### 11.1 Góp ý và câu hỏi phải trả lời

- Góp ý của thầy: vi điều khiển đang chạy theo bước của MATLAB (chờ từng gói), chưa phải thời gian thực; gợi ý khối pacer; phải đo thời gian chạy thật trên chip.
- Câu hỏi của K1: **khi nhịp 1 ms do chính chip tạo ra, bộ điều khiển có tính xong trong mỗi chu kỳ không, nhịp có đều không, và lệnh có giữ đúng như khi chạy chờ từng bước không.** Đại lượng cần đo: (1) chu kỳ thật giữa hai lần bắt đầu bước và độ rung nhịp; (2) thời gian tính `ctrl_step`; (3) thời gian đáp ứng, từ lúc bắt đầu bước tới lúc có lệnh; (4) số lần trễ hạn (bước sau đến khi bước trước chưa xong); (5) tải CPU; (6) lệnh so với lệnh của phép phát lại chờ từng bước đã có (`PIL_replay_*.mat`) và so với MIL.
- Phần chờ từng bước hiện có (mục 5.4, bản lẻ 5.2.3, 5.2.4) GIỮ NGUYÊN, làm phép kiểm tính đúng. K1 thêm một tiểu mục thời gian thực.

### 11.2 Vì sao không chỉ thêm khối pacer vào vòng kín hiện có

- Pacer (khối Real-Time Sync của Simulink Desktop Real-Time) chỉ bắt Simulink chờ cho đủ 1 ms thời gian thật mỗi bước; nó không làm vòng gửi nhận nhanh hơn. Giấy phép có trên máy (`license('test','Real-Time_Win_Target')` = 1, kiểm 29/11); lõi thời gian thực cần cài bằng `sldrtkernel -install` (quyền quản trị, chưa thử).
- Số đo có sẵn: trong lần phát lại chờ từng bước của Map, SLIP (`PIL_replay_Map_SLIP_s99999.mat`, trường `tin`), **cả 100 001 lượt gửi nhận đều dài hơn 1 ms**: trung bình 1.98 ms, phân vị 99 % là 2.31 ms, phân vị 99.99 % là 5.73 ms, lớn nhất 11.1 ms. Mục 3.3 (PowerShell, không qua MATLAB): trung bình 1.00 ms, lớn nhất 6.1 ms. Vòng kín với đối tượng trên máy tính và bộ điều khiển trên chip vì vậy KHÔNG giữ được chu kỳ 1 ms qua đường USB-UART này, có pacer hay không. Nguyên nhân là cầu USB (dữ liệu USB đi theo khung 1 ms) và lịch của Windows, không phải chip.
- Hệ quả: muốn thời gian thực thì **nhịp phải do chip tạo** (ngắt định thời 1 kHz), còn máy tính chỉ cấp dữ liệu và nhận kết quả theo khối, không nằm trong vòng 1 ms. Đây cũng là cách một ECU trợ lực lái thật chạy: tác vụ điều khiển gọi theo ngắt định thời.
- Pacer vẫn có thể dùng để MINH HỌA điều trên (phương án P, mục 11.4): chạy vòng kín hiện có với pacer 1 ms một đoạn ngắn và đếm số bước trễ.

### 11.3 Các bậc (dừng ở bậc nào cũng có kết quả dùng được)

| Bậc | Việc | Trả lời | Ước công |
|---|---|---|---|
| 1 | Phát lại thời gian thực: bộ điều khiển chạy trong ngắt TIM 1 kHz trên chip, đầu vào là chuỗi đầu vào MIL đã ghi (`PIL_<Ctrl>_<CA>_io_s99999.mat`); chip ghi chu kỳ, thời gian tính, thời gian đáp ứng, trễ hạn bằng DWT; lệnh so với phát lại chờ từng bước và MIL | (1)-(6), đo trên chip | 1.5-2 ngày |
| 2 | Đo độc lập: một chân GPIO lên khi bắt đầu bước, xuống khi có lệnh; đo bằng logic analyzer hoặc máy hiện sóng | kiểm số DWT bằng dụng cụ ngoài | 0.5 ngày (khi có dụng cụ) |
| 3 | Có tải: truyền dữ liệu đồng thời (phương án B tự có tải này) và thêm một tác vụ nền giả (vòng tính bận hoặc gửi log liên tục) | nhịp có giữ khi chip bận việc khác | 0.5 ngày |
| 4 | Vòng kín trên chip: mã C của đối tượng, cảm biến, giới hạn, động cơ chạy cùng bộ điều khiển trong ngắt 1 kHz | thời gian thực và vòng kín cùng lúc | 3 ngày trở lên, rủi ro cao (mục 11.6); KHÔNG làm trước 04/12 |

### 11.4 Phương án cấp dữ liệu cho bậc 1 (CHỜ CHỐT)

Một kịch bản 100 s có 100 001 bước; bốn đầu vào float32 là 16 byte mỗi bước, tức 1.6 MB mỗi kịch bản, 4.8 MB cho ba kịch bản. RAM 128 KB, Flash 512 KB (firmware dùng 20 KB).

| Phương án | Cách làm | Được | Mất | Công |
|---|---|---|---|---|
| **B. Truyền liên tục có bộ đệm (ĐỀ XUẤT)** | Máy tính gửi đầu vào trước theo khối; chip nhận bằng DMA vòng vào bộ đệm RAM (ví dụ 2 048 bước, 32 KB, đủ 2 s); ngắt 1 kHz lấy từ bộ đệm, tính, ghi kết quả vào bộ đệm ra; chip gửi kết quả theo lô (ví dụ 100 bước một lần) kèm mức đầy của bộ đệm, máy tính gửi thêm khi bộ đệm còn chỗ. Lưu lượng: vào 16 KB/s, ra khoảng 8-12 KB/s, so với khả năng khoảng 92 KB/s của 921 600 baud | Chạy đủ ba kịch bản × ba bộ, 900 009 bước, đúng dữ liệu của Bảng 5.4; đường truyền chạy song song nên có sẵn tải của bậc 3; máy tính trễ tới 2 s vẫn không ảnh hưởng nhịp | Firmware thêm DMA, bộ đệm, giao thức lô; nếu máy tính ngừng hơn 2 s thì bộ đệm cạn: chip đếm và báo số bước cạn (không che giấu), lần chạy đó làm lại | 1.5-2 ngày |
| A. Nạp đoạn dữ liệu vào Flash | Ghi đoạn đầu vào vào Flash bằng STM32CubeProgrammer (sector 5-7 từ 0x08020000, 384 KB); ngắt 1 kHz đọc tuần tự; kết quả gửi về liên tục hoặc sau mỗi đoạn | Đơn giản nhất, không cần nhận dữ liệu trong lúc chạy, tất định | Chỉ khoảng 24 s mỗi lần nạp với float32 (khoảng 49 s nếu nén về int16 theo bước lượng tử của cảm biến, cần kiểm `T_a_lim`); phải chọn cửa sổ, không đủ cả kịch bản; nạp lại nhiều lần | 1 ngày |
| C. Nạp vào RAM | Gửi một đoạn vào RAM, chạy, gửi kết quả, lặp | Đơn giản | Chỉ khoảng 6 s mỗi đoạn, giữa các đoạn nhịp bị ngắt | 0.5 ngày; KHÔNG đề xuất |
| P. Pacer minh họa (thêm, không thay bậc 1) | Vòng kín hiện có (`Model_<Ctrl>_PIL`) thêm khối Real-Time Sync 1 ms, chạy 10 s, đếm số bước trễ | Trả lời thẳng gợi ý của thầy bằng số đo | Cần cài lõi sldrt (quyền quản trị); chỉ là bằng chứng phụ | 0.5 ngày |

Đề xuất: **B làm chính**; nếu tới tối 01/12 B chưa chạy ổn thì lùi về A trên cửa sổ chọn sẵn (ví dụ quanh lúc mu giảm của SLIP và đoạn lượn chu kỳ ngắn của WEAVE), vẫn đủ cho bậc 1. P làm nếu còn nửa ngày, sau bậc 1.

### 11.5 Thiết kế firmware và cách đo (bậc 1-3)

- **Một firmware, thêm chế độ**, không đổi chế độ chờ từng bước hiện có (INIT, STEP, PING giữ nguyên để tái lập kết quả 25/11). Thêm lệnh bắt đầu chạy thời gian thực (chọn bộ, số bước), khối dữ liệu vào, lệnh dừng, và gói báo cáo lô. Định dạng chi tiết ghi vào mục 4.3 khi chốt (mục 4 do khung điều phối sửa).
- **Nhịp:** TIM2 (32 bit, xung 100 MHz) tạo ngắt cập nhật 1 kHz, ưu tiên cao nhất; ngắt UART, DMA thấp hơn; vòng chính chỉ lo gói tin. `ctrl_step` gọi TRONG ngắt TIM (như tác vụ định thời của ECU). FPU lazy stacking để mặc định; kiểm ART accelerator và prefetch đã bật.
- **Ghi trên chip, mỗi bước k:** `t_k` = DWT ở lệnh đầu của ngắt; chu kỳ `P_k = t_k - t_(k-1)`; `c_k` = số chu kỳ của `ctrl_step`; `r_k` = từ `t_k` tới lúc lệnh đã ghi vào bộ đệm ra; trễ hạn = cờ cập nhật của TIM2 đã bật lại trước khi ngắt kết thúc, hoặc ngắt đến khi bước trước chưa xong; số bước bộ đệm vào cạn. Tải CPU = tổng thời gian trong ngắt chia thời gian chạy.
- **Kết quả gửi về mỗi bước:** lệnh `T_a` (float32), `c_k`, `P_k - 100 000` và `r_k` (số nguyên ngắn); thống kê tính ở máy tính.
- **Đo độc lập (bậc 2):** chân PD13 (LED cam trên board, có sẵn, không cần hàn) lên ở đầu ngắt, xuống sau khi ghi lệnh. Dụng cụ cần: logic analyzer (loại 8 kênh 24 MHz dùng phần mềm PulseView, giá thấp) hoặc máy hiện sóng. Đo: chu kỳ, độ rộng xung (bằng `r_k`), so với DWT. Không có dụng cụ thì phương án thay: dùng một bộ định thời khác của chip ở chế độ input capture bắt cạnh của chân đó (phần cứng bắt cạnh, không qua mã ghi DWT; nhưng chung xung nhịp nên không kiểm được sai số thạch anh) và ước sai số tần số thạch anh bằng số bước chip báo chia cho thời gian đồng hồ máy tính trên 100 s (chỉ cỡ ppm, ghi là ước lượng).
- **Kiểm tính đúng:** cùng đầu vào, cùng mã, cùng thứ tự phép tính, nên lệnh ở chế độ thời gian thực PHẢI bằng đúng từng bit lệnh của phép phát lại chờ từng bước (`PIL_replay_<Ctrl>_<CA>_s99999.mat`, trường `y`). Lệch dù một bit là lỗi cài đặt, phải tìm ra trước khi báo số. So với MIL thì giữ nguyên Bảng 5.4.
- **Bậc 3:** chạy lại một kịch bản (SLIP, MapPID, bộ nặng nhất) với tác vụ nền giả ở vòng chính và với gói báo cáo dày hơn; so phân bố `P_k`, `r_k` với lần không tải.

### 11.6 Bậc 4 (vòng kín trên chip): vì sao để sau 04/12

- Đối tượng gồm cột lái có ma sát `tanh` dốc (cần bước nhỏ, Tracking/CLAUDE.md quy tắc test), lốp Pacejka, thân xe 2DOF, cảm biến có nhiễu và lượng tử, giới hạn, động cơ. MIL dùng bộ giải bước thay đổi; trên chip phải dùng bước cố định (ví dụ RK4 0.1 ms), nên phải kiểm trước trong MATLAB rằng bản bước cố định khớp MIL, rồi mới viết C hoặc sinh mã (Simulink Coder có giấy phép; với đối tượng, mã sinh tự động hợp lý hơn so với bộ điều khiển). Chip không có FPU số thực kép; đối tượng ở số thực đơn cần kiểm thêm. Nhiễu cảm biến phải tái tạo đúng chuỗi seed 99999 hoặc nạp sẵn.
- Ước 3 ngày trở lên, rủi ro cao; không vừa lịch 30/11-03/12. Đề xuất: ghi là hướng phát triển; nếu người dùng muốn thì làm sau 04/12 cho buổi demo.

### 11.7 Lịch (theo `KeHoach_GopY_2811.md` mục 4)

| Ngày | Việc | Xong khi |
|---|---|---|
| CN 29/11 | Kế hoạch này; người dùng chốt mục 11.8; kiểm dụng cụ đo; (nếu chọn P) thử cài lõi sldrt | chốt phương án |
| T2 30/11 | Firmware: TIM2 1 kHz, DWT, PD13, chạy với đầu vào hằng (không truyền) để có số chu kỳ và thời gian tính đầu tiên; rồi DMA vòng, bộ đệm, gói lô | chip chạy 100 s ở 1 kHz với đầu vào hằng, có số trễ hạn |
| T3 01/12 | `PIL/matlab/run_pil_rt.m` (gửi khối, nhận lô, chạy tiếp được); chạy 9 lần phát lại (ba bộ × ba kịch bản, mỗi lần 100 s thật); so từng bit với phát lại chờ từng bước; đo bằng dụng cụ (bậc 2); nếu B chưa ổn thì lùi về A | 9 file `PIL_RT_<Ctrl>_<CA>_s99999.mat`, so từng bit xong |
| CN 29/11 - T2 30/11 (máy chạy song song với firmware) | Phần B: quét `ctrl_delay`, `sens_Tupd_v`, `sens_Tupd_a_y` trong MIL (11.0), seed 99999; tìm nguồn cho giá trị thực tế của D4, D5 (cảm biến mô-men SENT hoặc ADC, chu kỳ CAN của ESC) | `PIL_delay_sweep_s99999.csv`; nguồn ghi vào 11.0 |
| T4 02/12 | Bậc 3; `analyze_pil_rt.m` -> `PIL_RT_summary_s99999.csv`; phần B chạy thêm năm seed ở các mức chạm ngưỡng; hình mới trong `tools/make_fig_thesis_pil.m` (thời gian tính và chu kỳ trên chip; chỉ tiêu theo trễ); (nếu còn thời gian) P | csv và hai hình |
| T5 03/12 | Viết tiểu mục "Khác biệt khi triển khai trên xe" (bảng D1-D8, hai hình, kết luận) trong `tools/make_thesis_5_2.py`; sửa câu "không chạy theo thời gian thực" ở 5.2.2 thành: phần chờ từng bước dùng để kiểm tính đúng; dựng docx, pdf; **nộp bản lẻ (tối)** | bản lẻ 5.2 trả lời được "triển khai trên xe khác MIL thế nào" |
| T6 04/12 | Người dùng quyết định giữ hay bỏ 5.2 | |

Nếu chậm: bậc 1 với phương án A trên hai cửa sổ là mức tối thiểu để giữ 5.2.

### 11.8 Cần người dùng chốt trước khi làm

1. **Phương án cấp dữ liệu:** B (đề xuất, lùi về A nếu chậm), hay A ngay từ đầu.
2. **Dụng cụ đo:** có logic analyzer hay máy hiện sóng không; nếu không, có mua logic analyzer giá thấp không, hay dùng phương án thay (input capture và đồng hồ máy tính, ghi rõ không độc lập hoàn toàn).
3. **Pacer minh họa (P):** có làm không. Lõi đã cài 29/11 (bản 5.16.0); chỉ chạy chế độ thường, kernel mode làm sập laptop.
3b. **Phần B (quét trễ trong MIL, 11.0):** đồng ý không; các mức quét (`ctrl_delay` 0-10 ms, chu kỳ CAN 10-100 ms) có cần thêm hay bớt; dùng chu kỳ cập nhật dài hơn làm cách gần đúng cho trễ của CAN (không sửa model) có được không.
3c. **Tiêu chí "chấp nhận được":** dùng đúng quy tắc của Chương 4 (nhỏ hơn độ phân tán theo seed, đặt cạnh JND 10.2-18 %, thứ hạng giữ, không dao động) như 11.0, hay muốn tiêu chí khác.
4. **Bậc 4:** đồng ý để sau 04/12 không.
5. **Board mượn:** dùng được tới bao giờ (lịch cần tới 04/12, demo 05-11/12); nạp lại Flash gốc khi trả (mục 3.1).

### 11.9 Đầu ra dự kiến

- Firmware: chế độ thời gian thực trong `PIL/f411/Core/Src/pil_app.c` (và file mới nếu cần), không phá chế độ cũ; ghi cấu hình TIM2, ưu tiên ngắt, chân PD13 vào `NoiDay.md`.
- MATLAB: `run_pil_rt.m`, `analyze_pil_rt.m`; kết quả `PIL/results/PIL_RT_<Ctrl>_<CA>_s99999.mat`, `PIL_RT_summary_s99999.csv` (chu kỳ trung bình, nhỏ nhất, lớn nhất, độ rung; thời gian tính và đáp ứng trung bình, phân vị 99.9 %, lớn nhất; số trễ hạn; tải CPU; sai lệch so phát lại chờ từng bước và so MIL), ảnh chụp dụng cụ đo (nếu có).
- Luận văn: tiểu mục 5.2.5 "Chạy theo nhịp thời gian thực" (một bảng, một hình), không nhắc kích thước gói tin hay CRC (người dùng chốt 28/11).
- Báo dạng mô tả như mục 6: không ngưỡng đạt hay không đạt; mốc tham khảo duy nhất là chu kỳ 1 ms.
