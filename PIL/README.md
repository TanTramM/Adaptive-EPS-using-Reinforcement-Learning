# PIL: chạy bộ điều khiển Map, PID, MapPID trên STM32F411

Dự án con của Phần 2 kiểm chứng luận văn. Bộ điều khiển viết bằng C chạy trên chip; plant vẫn chạy trong Simulink; hai bên trao đổi qua UART (CP2102) mỗi bước 1 ms. Kế hoạch đầy đủ: [docs/KeHoach_PIL.md](docs/KeHoach_PIL.md).

## Mở dự án

- **MATLAB:** `cd('<repo>/PIL')`, rồi gõ `setup_pil` (thêm path của repo và của PIL, đặt thư mục hiện tại).
- **STM32CubeIDE:** dùng workspace riêng ngoài repo (ví dụ `C:\Users\Admin\cubeide_ws`); File → Import → Existing Projects into Workspace → chọn `<repo>/PIL/f411` (sau khi PIL_FW tạo project). Bên trong CubeIDE, mở `f411.ioc` để cấu hình chân, clock, UART (đây là phần của STM32CubeMX nằm trong CubeIDE).
- **STM32CubeProgrammer:** chỉ để sao lưu, xóa hoặc kiểm chip; không cần cho vòng làm việc hằng ngày.

## Thư mục

| Thư mục | Nội dung |
|---|---|
| `docs/` | kế hoạch, sơ đồ nối dây, ảnh board |
| `c/` | mã C bộ điều khiển và gói tin, dùng chung cho SIL (MEX) và firmware (CubeIDE) |
| `matlab/` | script MATLAB: xuất tham số, MEX, cầu nối UART, dựng model, chạy, phân tích |
| `models/` | model vòng kín `Model_<Ctrl>_PIL.mdl` (sinh bằng script) |
| `f411/` | project STM32CubeIDE cho STM32F411VET6 |
| `results/` | kết quả (csv, png, mat) |
| `build/` | MEX và file trung gian, không commit |

## Thứ tự

Cả bốn gói (PIL_C, PIL_FW, PIL_SIM, PIL_RUN) đã xong ngày 2026-11-25; kết quả ở kế hoạch mục 5.4. Chạy lại toàn bộ (board nối COM3, khoảng 2 giờ): `setup_pil`, rồi

1. `run_pil_all` (chạy hở trên chip, vòng kín MIL, PIL, SIL, thử trễ; bỏ qua phần đã có kết quả, muốn chạy lại thì xóa file kết quả tương ứng).
2. `analyze_pil` (các bảng csv) và `plot_pil` (hình).

Khi mã C đổi: `build_ctrl_mex`, `test_ctrl_sil`, build và nạp firmware (`docs/NoiDay.md`), `pil_ping('COM3')`, `test_pil_bridge`.
