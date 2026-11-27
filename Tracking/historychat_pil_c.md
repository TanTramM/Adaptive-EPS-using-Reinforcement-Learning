# Nhật ký khung PIL_C (gói PIL_C: mã C của Map, PID, MapPID và SIL trên máy tính; mở 2026-11-24)

## TRẠNG THÁI HIỆN TẠI

- **Gói PIL_C XONG theo tiêu chí "xong" của kế hoạch 4.1** (2026-11-25): `[CtrlSIL] TEST PASS`, SIL-d khớp MIL ≤ 4.6e-12 N·m (ngưỡng 1e-9) cho cả ba bộ, ba ca DRY, SLIP, WEAVE, seed 99999. Bảng sai lệch: `PIL/results/PIL_ctrl_sil_error.csv`.
- File sở hữu đã có: `PIL/c/{ctrl_api.h, ctrl_common.h/.c, ctrl_impl.h, ctrl_map.c, ctrl_pid.c, ctrl_mappid.c, ctrl.c, ctrl_params.h (sinh)}`; `PIL/matlab/{export_ctrl_params.m, ctrl_mex.c, build_ctrl_mex.m, log_ctrl_io.m, test_ctrl_sil.m}`. `ctrl_impl.h` là file nội bộ thêm (giao diện giữa `ctrl.c` và ba file bộ), không thuộc API công khai.
- Lệnh chạy lại (MATLAB, `cd PIL; setup_pil`): `export_ctrl_params; build_ctrl_mex; log_ctrl_io; test_ctrl_sil`.
- **Danh sách file `PIL/c/` cho project STM32CubeIDE (gửi PIL_FW):** `ctrl.c`, `ctrl_common.c`, `ctrl_map.c`, `ctrl_pid.c`, `ctrl_mappid.c` (+ header `ctrl_api.h`, `ctrl_common.h`, `ctrl_impl.h`, `ctrl_params.h`; `ctrl_params.h` dùng `static const`, nên chỉ include từ ba file bộ, không từ file khác). Không `malloc`, không HAL, C99; không dùng `math.h`. Định nghĩa `CTRL_USE_DOUBLE` KHÔNG được đặt trong Keil (real_t = float).
- **Đề nghị khung điều phối (đổi so với mục 3.2):** (1) bảng Map không còn `MAP_TABLE[]` dày 17x1001 mà là các nút từng hàng: `MAP_NV, MAP_V_BP[], MAP_ROW_START[], MAP_KX[], MAP_KY[], MAP_NK` (và `MAPPID_*` tương tự); (2) thêm `PID_C3, PID_C4` (= Kd/(Tf+Ts), Tf/(Tf+Ts)) và `MAPPID_C3, MAPPID_C4`; (3) bảng Reference là `REF_NV, REF_NA, REF_V_BP[], REF_AY_BP[], REF_TABLE[]` (hàng chính theo v). Lý do (1): xem mục Flash dưới.
- **Flash:** `MAP_TABLE` dày là 17017 số = 68 KB float mỗi bộ (hai bảng của Map và MapPID gần như bằng nhau, lệch 6e-12). Bảng dày 68 KB mỗi bộ quá lớn so với dự tính ban đầu của kế hoạch (kế hoạch nay dùng CubeIDE, Flash 512 KB nên không còn bị chặn, nhưng bảng nén vẫn nhỏ gọn hơn). Đã nén mỗi hàng về các nút (Douglas-Peucker, lệch tối đa 3.6e-15 N·m so với bảng dày, tự kiểm trong `export_ctrl_params.m`): 707 nút mỗi bảng, cỡ 5.7 KB mỗi mảng KX, KY (float) và 2 bảng cỡ 11 KB. Cần PIL_FW xác nhận kích thước thực của `ctrl_*.o` khi biên dịch; nếu vẫn sát 32 KB thì nới `tolKnot` (tham số của `export_ctrl_params`).
- Ghi chú cho PIL_RUN: SIL-s so MIL (chạy hở) lệch lớn nhất 1.9e-3 N·m (Map), 1.6e-3 (MapPID), 9.5e-6 (PID), trên T_a lớn nhất 7-17 N·m. Nguyên nhân: khâu `Disc_H` (hệ số tới 5.86, cực gần vòng tròn đơn vị) trong số thực đơn; SIL-d đúng đến 1e-12 nên không phải lỗi mã. Ngưỡng 1e-4 của "PIL so SIL-s" (mục 5) là giữa PIL và SIL-s, không phải với MIL.
- Treo: không còn việc của gói; chờ PIL_SIM (dùng `ctrl_sil_d/s` qua `pil_step`) và PIL_FW. File `PIL/results/*_io_*.mat` (15 MB, 9 file) chưa vào `.gitignore`; người dùng quyết có commit không. Chưa commit gì.

## BẢN NÉN

Nén lần cuối: Lượt 0 (chưa nén).

## NHẬT KÝ NGUYÊN VĂN

### Lượt 1 (2026-11-25)

- **Đọc khối gốc bằng `get_param` (không đoán), phương trình rời rạc đúng như Simulink tính** (Ts_ctrl = 1 ms, mọi khối ở dạng double):
  - Map: `ZOH_T_s`, `ZOH_v` (đồng nhất tại mẫu 1 ms) -> `T_a_map = Sign(T_s) * Lookup_M(v, |T_s|)` (n-D Lookup 2 chiều, `Linear point-slope`, `Clip`, tìm nhị phân; chiều 1 = v `Map_v_bp` 17 điểm, chiều 2 = |T_s| `Map_Ts_bp` 1001 điểm 0..5 N·m bước 5 mN·m; `Map_table` 17x1001) -> `Disc_H` = `Map_H_num/den` (bậc 2, `num = [5.8596 -11.3636 5.5093]`, `den = [1 -1.4857 0.4910]`, dạng trực tiếp, trạng thái đầu 0). `Sign(0) = 0`.
  - PID (cổng T_s, v, a_y, T_a_lim): `Reference` = `Sign(a_y) * LUT_Tdref(v, |a_y|)` (17x17, `Tdref_*`); `e_T = T_s - T_d_ref` (Sum_eT là `+-` với T_s ở cổng 1); `u_P = Kp e_T`; `Int_uI` = DiscreteIntegrator Forward Euler, K = 1, IC 0, đầu vào `dI = Ki e_T + Kaw (T_a_lim - T_a)` (Sum_aw `+-` với T_a_lim ở cổng 1, T_a lấy từ đầu ra Sum_Ta); khâu D lọc trên T_s (không trên e_T): `u_D(k) = Kd/(Tf+Ts) (T_s(k) - T_s(k-1)) + Tf/(Tf+Ts) u_D(k-1)`, `UD_Ts`, `UD_d` IC 0; `T_a = u_P + u_I + u_D`.
  - MapPID: nhánh Map (`Cal T_a_map` + `Cal u_map` = Map nói trên) cộng song song nhánh PID, `T_a = u_map + u_P + u_I + u_D`; chống bão hòa dùng T_a đầy đủ; bảng Map của MapPID là bảng riêng (`MapPID_table`, lệch 6e-12 so với `Map_table`), PID riêng (Kp 2.08, Ki 86.7, Kd 0.0485, Tf 1.64 ms).
- **Phát hiện về mẫu thời gian (cho PIL_SIM và PIL_RUN):** với cảm biến lý tưởng, các khối kế bên (`Prod_P`, `Sum_Ta`, `Prod_b`...) của PID có thời gian mẫu liên tục (0), chỉ `Int_uI`, `UD_Ts`, `UD_d` là 1 ms; nên T_a của MIL lý tưởng là liên tục giữa các mẫu. Với seed 99999 cảm biến chọn mẫu 1 ms nên tại mọi mẫu k·1 ms đầu ra MIL bằng đúng phép tính rời rạc. Vì vậy chạy hở và PIL chỉ so ở các mẫu k·1 ms với seed (không dùng `ideal`). Ghi vào mục 3.4 của kế hoạch nếu điều phối thấy cần.
- **Viết C:** `ctrl_common.c` (sign, `ctrl_lut1`, `ctrl_lut2_grid` (Reference), `ctrl_lut2_rows` (bảng Map theo nút từng hàng; nội suy tuyến tính theo |T_s| trên hai hàng kề rồi theo v: trùng song tuyến tính trên lưới dày vì mỗi hàng tuyến tính từng đoạn), `ctrl_tf_step` dạng trực tiếp II), `ctrl_pid.c` (lõi PID `ctrl_pid_step` dùng chung với MapPID), `ctrl_map.c`, `ctrl_mappid.c`, `ctrl.c`. Trạng thái là biến tĩnh, hằng là `real_t`, thứ tự cộng giữ như khối.
- **Xuất tham số:** `export_ctrl_params.m` chạy ba `load_*` trong base workspace, ghi `ctrl_params.h` với `%.17g`; nén bảng Map thành nút (tolKnot 1e-12) và tự kiểm lại đúng trên 1001 điểm của mọi hàng (lệch 3.6e-15 và 1.8e-15). 707 nút mỗi bảng.
- **MEX:** `ctrl_mex.c` (lệnh `init`, `step`, `run` (cả N x 4 trong một lần gọi, nhanh hơn nhiều so với gọi từng bước), `realbytes`); `build_ctrl_mex.m` biên dịch MSVC 2022 hai bản `ctrl_sil_d` (`-DCTRL_USE_DOUBLE`) và `ctrl_sil_s` vào `PIL/build/`, kiểm `sizeof(real_t)` 8 và 4.
- **Ghi vào/ra MIL:** `log_ctrl_io.m` chép `Model_<Ctrl>` ra `PIL/build/PILlog_<Ctrl>.mdl` (bỏ `StopFcn`, bật log tín hiệu trên các đường nguồn của cổng vào và cổng ra khối `<Ctrl>`), chạy 3 ca x 3 bộ, lấy mẫu tại k·1 ms, ghi `PIL/results/PIL_<Ctrl>_<CA>_io_s99999.mat` (t, u N x 4 `[T_s v a_y T_a_lim]`, y, Ts_ctrl...). Mỗi file 100 001 mẫu (ca 100 s của `make_cases()` mặc định, bộ DREWS v3). Cảnh báo "transport delay ... algebraic loop" từ `Delay_ctrl` có sẵn trong model gốc (ctrl_delay = 0), vô hại.
- **Kiểm:** `test_ctrl_sil.m` phát lại `u` qua SIL-d và SIL-s, so với `y` MIL. Kết quả lớn nhất mỗi hàng (N·m): SIL-d Map 4.6e-12 / 3.6e-12 / 2.7e-12; PID 3.6e-15 mọi ca; MapPID 2.5e-12 / 3.5e-12 / 3.4e-13 (DRY / SLIP / WEAVE). SIL-s: Map 1.9e-3, 1.9e-3, 1.5e-3; PID 8.7e-6, 9.5e-6, 8.5e-6; MapPID 1.6e-3, 1.8e-3, 5.3e-4. In `[CtrlSIL] TEST PASS`. Bảng: `PIL/results/PIL_ctrl_sil_error.csv`.
- Chưa đọc lượt mới nhất của các gói khác (chưa có nhật ký nào; chỉ đọc `historychat_verify_p2.md`). Chưa commit.

### Lượt 2 (2026-11-25)

- Kiểm lại từ đầu bằng MATLAB nền (TEMP sang D:): `build_ctrl_mex; test_ctrl_sil` -> `[CtrlSIL] TEST PASS`, kết quả y hệt Lượt 1 (SIL-d lớn nhất 4.55e-12 N·m; SIL-s lớn nhất 1.9e-3 Map, 1.8e-3 MapPID, 9.5e-6 PID).
- Sửa chữ trong nhật ký: kế hoạch đã đổi Keil sang STM32CubeIDE (Flash 512 KB), nên lý do nén bảng Map không còn là giới hạn 32 KB của Keil; bảng nén vẫn giữ vì nhỏ gọn.
- Chưa có nhật ký gói khác (pil_fw, pil_sim) để đọc. Chưa commit.
