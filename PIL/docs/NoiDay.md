# Nối dây PIL: board STM32F411VET6 và mạch USB-UART CP2102

Tạo 2026-11-25 (gói PIL_FW). Điện áp mục tiêu đo bằng ST-LINK: 2.90 V.

## Sơ đồ

| Chân chip (USART2, AF7) | Nối tới CP2102 | Ghi chú |
|---|---|---|
| PA2 = USART2_TX | RXD | chip phát, CP2102 nhận |
| PA3 = USART2_RX | TXD | CP2102 phát, chip nhận |
| GND | GND | KHÔNG nối trong các lần chạy chính thức (xem dưới) |

- SỬA 2026-11-26 theo người dùng: các lần chạy chính thức (PIL_RUN 25/11) chỉ nối HAI dây TX/RX, không nối GND (ảnh `Figures/STM32_PIL.jpg`). Đất chung đi qua máy tính vì board (cáp ST-LINK) và CP2102 cắm cùng một máy; 900 009 bước phát lại và chín vòng kín chạy không dừng, mọi gói qua CRC. Với bố trí khác (hai nguồn riêng, dây dài) vẫn nên nối GND.

- KHÔNG nối chân 5 V (VBUS) của CP2102 vào bất kỳ chân 3.3 V nào của board. Board cấp điện qua ST-LINK hoặc USB của nó. Mức logic UART của CP2102 là 3.3 V, hợp với chip.
- Cổng USART2 chọn vì PA2, PA3 thường ra header trên board 100 chân và không vướng USB (PA11, PA12) hay SWD (PA13, PA14). CHƯA kiểm trên board thật: người dùng đối chiếu tên chân PA2 và PA3 in trên mạch (hoặc sơ đồ của chủ board); nếu hai chân đó bị mạch khác dùng (ví dụ đã nối cảm biến, nút bấm), báo để đổi sang USART6 (PC6, PC7) hoặc USART1 (PA9, PA10).
- Tốc độ 921 600 baud, 8N1, không điều khiển luồng. Lõi chạy 100 MHz từ thạch anh HSE 8 MHz qua PLL (lùi về HSI nếu HSE hỏng), APB1 = 50 MHz; BRR = 54 cho sai số tốc độ +0.47 %, nằm trong dung sai UART cùng độ lệch của CP2102.

## Thông tin board (ghi lại)

| Mục | Giá trị |
|---|---|
| Chip | STM32F411VET6 (đã xác nhận bằng CubeProgrammer 2026-11-24: Device ID 0x431, Rev A, Flash 512 KB) |
| Tên board in trên mạch | **STM32F411E-Discovery (32F411EDISCOVERY)**, mã mạch **MB1115B**; đọc từ ảnh người dùng chụp 2026-11-25 (chữ in `M32F411E-DISCO`, `MB1115B`). Có ST-LINK trên board (cổng mini-USB "USB ST-LINK", chip ST-LINK riêng) |
| Thạch anh HSE | **8 MHz** (người dùng chốt 2026-11-25: nhớ từ cấu hình CubeMX trước đó; chữ trên thạch anh X2 trong ảnh mờ, nhìn như `8.000`; tài liệu ST và diễn đàn ghi board này dùng thạch anh 8 MHz nối PH0). CHƯA xác nhận bằng sơ đồ MB1115. **Quyết định: dùng HSE 8 MHz**, xem mục "Clock" dưới |
| Mạch USB-UART | CP2102 chính hãng Silicon Labs (VID 10C4, PID EA60), driver 11.4.0.393 (2024-11-13), hiện COM3. Ở hộp Advanced Settings của driver KHÔNG có ô Latency Timer (chỉ FIFO và số cổng COM), nên không chỉnh độ trễ ở đó được (xem mục "Độ trễ" dưới) |
| Bản sao lưu Flash ban đầu | `PIL/docs/backup/board_flash_original.bin` (512 KB đọc 2026-11-25, MD5 `ee99113adac6260a3e51f3ec608c47c7`, chương trình thật chỉ dài 14 KB; vector Reset 0x08000265). Không commit (của chủ board). Khi trả board: `STM32_Programmer_CLI -c port=SWD -w board_flash_original.bin 0x08000000 -v` |

## Clock: HSE 8 MHz (đã làm 2026-11-25, khung PIL_FW)

- Firmware chạy thạch anh 8 MHz qua PLL (PLLM = 8, PLLN = 200, PLLP = 2, PLLQ = 4) cho lõi đúng 100 MHz; APB1 50 MHz, BRR = 54, tốc độ 921 600 giữ nguyên (+0.47 %). HSE bật ở chế độ Crystal (`RCC_HSE_ON`), không BYPASS. Cờ biên dịch (đã vào `.cproject`, cả Debug và Release): `-DPIL_USE_HSE -DPIL_HSE_HZ=8000000 -DHSE_VALUE=8000000` (HSE_VALUE phải đặt vì `stm32f4xx_hal_conf.h` mặc định 25 MHz, nếu không `SystemCoreClock` và PING báo sai).
- Phương án lùi: nếu HSE không sẵn sàng trong 100 ms (`HSE_STARTUP_TIMEOUT`) thì tắt HSE và chạy lại PLL từ HSI 16 MHz (M = 16, cùng 100 MHz), chip không treo. Trạng thái: biến `pil_clock_src` (1 = HSE, 0 = HSI; đọc qua SWD) và đèn trên board: PD12 (xanh lá) sáng = đang chạy HSE, PD14 (đỏ) sáng = HSE hỏng, đang chạy HSI. Đã thử phương án lùi bằng cách tạm đặt HSE sang BYPASS (không có tín hiệu ngoài nên HSE không lên): chip rơi về HSI (`pil_clock_src` = 0, PLLSRC = HSI, HSERDY = 0, đèn đỏ), vẫn 100 MHz, `pil_ping` 300 bước vẫn đạt; rồi trả về `RCC_HSE_ON`.
- Kiểm bằng thanh ghi sau khi đổi: RCC_CR = 0x03037783 (HSERDY và PLLRDY = 1), PLLCFGR = 0x04403208 (PLLSRC = HSE, M = 8, N = 200, Q = 4), CFGR = 0x100A (SWS = PLL, APB1 chia 2), `SystemCoreClock` = 100 000 000. PING báo 100.000 MHz chỉ là giá trị tính từ HSE_VALUE; bằng chứng thạch anh thật 8 MHz là UART 921 600 baud vẫn giải mã đúng (nếu thạch anh khác 8 MHz thì tốc độ lệch hơn 2 % và khung hỏng CRC).
- `pil_ping('COM3',10000)` sau khi đổi sang HSE và .NET: cả ba bộ 10 000 bước không lỗi (số đo ở nhật ký PIL_FW Lượt 3).

## Độ trễ vòng PIL (ghi 2026-11-25)

- Đo trước đó (khung PIL_FW, qua MATLAB `serialport`): khoảng 15.5 ms mỗi bước.
- Đo của khung điều phối (PowerShell .NET `SerialPort`, không qua MATLAB, cùng COM3, 921 600 baud, 300 khung PING, 300/300 đúng): trung bình **1.00 ms**, trung vị 0.89, nhỏ nhất 0.79, phân vị 95 % 1.76, lớn nhất 6.14. Kết luận: cầu CP2102 và đường UART KHÔNG phải là nút cổ chai; phần chậm nằm ở phía MATLAB. - Đo bước 4 của khung điều phối (MATLAB R2023a, 200 khung PING mỗi cách, COM3, 921 600 baud): (A) `serialport` + `read(sp,20)`: trung bình **15.21 ms** (trung vị 15.17, lớn nhất 25.47); (B) `serialport` + thăm dò `NumBytesAvailable`: **15.21 ms** (lớn nhất 16.71), tức thăm dò không giúp gì; (C) giao diện .NET `System.IO.Ports.SerialPort` gọi từ MATLAB: **1.72 ms** (trung vị 1.66, nhỏ nhất 1.17, lớn nhất 10.12). Kết luận: lớp `serialport` của MATLAB tự cộng khoảng 14 ms mỗi vòng; dùng .NET SerialPort thì mỗi vòng còn khoảng 1.7 ms. Ước lượng ca 100 000 bước: khoảng 3 phút (thay vì 26 phút), cộng thêm chi phí gọi hàm ngoài của Simulink mỗi bước (CHƯA đo; cần đo khi PIL_SIM dựng xong `Model_<Ctrl>_PIL`). **Gợi ý cho PIL_SIM:** viết `pil_serial.m` bằng .NET SerialPort (`NET.addAssembly('System')`), không dùng `serialport`; `pil_ping.m` đã chuyển sang .NET (2026-11-25): vòng đo được 2.0 ms trung bình (lớn nhất 7 đến 11 ms); mẫu mã: mở bằng `System.IO.Ports.SerialPort(port,921600,Parity.None,8,StopBits.One)`, `ReadTimeout = 500`, ghi bằng `sp.Write(uint8Array,0,n)`, đọc đủ n byte bằng vòng `sp.Read(NET.createArray('System.Byte',n),got,n-got)`, đóng bằng `onCleanup`.

## Nạp và chạy

- Nạp bằng CubeIDE (Run/Debug trên cấu hình Debug hoặc Release, ST-LINK) hoặc bằng CubeProgrammer: `STM32_Programmer_CLI -c port=SWD freq=4000 -d PIL/f411/Release/f411.elf -v -rst`.
- Thử liên kết: MATLAB `cd PIL; setup_pil; pil_ping('COMx')` (dùng .NET `System.IO.Ports.SerialPort`, khoảng 2 ms mỗi vòng) (COMx là cổng của CP2102 trong Device Manager). `pil_ping('selftest')` kiểm CRC và khung gói tin không cần board.

## Chế độ thời gian thực (2026-12-01)

- Firmware nạp đêm 30/11 có cả hai chế độ: chờ từng bước (kiểm trùng từng bit số đo 25/11) và thời gian thực (`PIL/f411/Core/Src/pil_rt.c`). Nối dây không đổi.
- Chân PD13 (LED cam): lên mức cao từ lúc vào ngắt 1 kHz đến khi khung lệnh đã xếp hàng gửi; dùng cho máy hiện sóng hoặc logic analyzer nếu cần đo ngoài (chưa đo).
- TIM2 ưu tiên 0, nhận USART2 qua DMA1 Stream5, gửi qua DMA1 Stream6 (kênh 4). Chip tự dừng nhịp sau 3 s không có đầu vào.
- Sao lưu Flash ngay trước khi nạp bản này: `Desktop/Adaptive-EPS_backup_2026-11-30_PIL_truoc_RT/flash_truoc_RT.bin` (PC). Trả board vẫn nạp lại `board_flash_original.bin`.

## Chế độ ECU thời gian thực (2026-12-01 trưa; dùng cho luận văn)

- Firmware nạp 01/12 11:14: thêm chế độ ECU (chip chạy cả giới hạn trợ lực và phép chặn; nhận T_s mỗi 1 ms, v và a_y mỗi 10 ms). Hai chế độ cũ vẫn còn. Nối dây, chân PD13, DMA, TIM2 như mục trên.

