# Câu cần sửa ở các phần khác sau khi mục 5.2 đổi (02/12/2026, khung VERIFY_P2 gửi khung luận văn)

Mục 5.2 nay mô tả chip chạy theo thời gian thực, gồm cả giới hạn trợ lực và chống bão hòa. Các câu dưới đây còn nói theo bản cũ (chờ từng bước, 13.2 µs, 0.083 %, 0.054 %). Khung VERIFY_P2 chưa sửa file nào của các phần này. Số dòng theo bản ngày 02/12 00:14.

Số dùng trong câu đề xuất lấy từ `PIL/results/rt_ecu/` (`PIL_RT_summary`, `PIL_RT_same_input`, `PIL_RT_vs_MIL`).

## Bắt buộc sửa (câu hiện tại sai)

### 1. `draft/ch5/ch5.txt`, mục 5.3, đoạn thứ hai (dòng 13): thay cả đoạn

Mã C viết tay của ba bộ điều khiển chạy trên vi điều khiển STM32F411 theo ngắt 1 ms, còn đối tượng, cảm biến và động cơ được mô phỏng trên máy tính theo thời gian thực. Trong 15 lần chạy, chip không lỡ nhịp nào và một bước tính tốn tối đa 15.1 µs. Trên cùng đầu vào, lệnh của chip lệch bản số thực kép không quá $1.4\times10^{-3}$ N·m. So với MIL, $E_{RMS}$ lớn hơn 0.09 đến 5.5 % và $S$ lớn hơn 2.4 đến 12.5 %, với trễ trung bình 2.1 đến 2.8 ms của hệ thử. Thứ tự ba bộ theo $E_{RMS}$ không đổi. Thứ tự theo $S$ chỉ đổi giữa PID và MapPID ở một lần chạy SLIP, nơi hai bộ cách nhau khoảng 1 %. Phép thử này chưa phải thử nghiệm có phần cứng trong vòng hay thử trên hệ lái thật.

### 2. `draft/ch6/ch6.txt`, "Nội dung thứ sáu" (dòng 17): thay hai câu số liệu

Nội dung thứ sáu là kiểm chứng việc cài đặt (mục 5.2). Mã C viết tay của ba bộ chạy trên vi điều khiển STM32F411 theo thời gian thực: chip không lỡ nhịp 1 ms nào, một bước tính tốn tối đa 15.1 µs, và trên cùng đầu vào lệnh của chip lệch bản số thực kép không quá $1.4\times10^{-3}$ N·m. Với trễ trung bình 2.1 đến 2.8 ms của hệ thử, thứ tự của ba bộ theo $E_{RMS}$ giống mô phỏng.

### 3. `draft/ch6/ch6.txt`, "Thứ tám" (dòng 37): thay cả đoạn

Thứ tám, phép chạy trên vi điều khiển (mục 5.2) dùng một seed, một board và một máy tính. Đường truyền và máy tính của hệ thử tạo trễ trung bình 2.1 đến 2.8 ms, nên kết quả chỉ áp dụng cho mức trễ này. Chip chỉ chạy phần điều khiển trợ lực, không có tác vụ khác. Cảm biến và động cơ vẫn là mô hình trong Simulink, nên đây chưa phải thử nghiệm có phần cứng trong vòng (HIL) hay thử trên hệ lái thật.

### 4. `draft/others/others.txt`, Phụ lục B.2 (dòng 279)

Thay đoạn từ "Phép chạy trên vi điều khiển của mục 5.2 làm trong thư mục PIL" đến "pil_ping và test_pil_bridge." bằng:

Phép chạy trên vi điều khiển của mục 5.2 làm trong thư mục PIL, sau setup_pil. Khi mã C hoặc tham số đổi thì chạy export_ctrl_params, build_ctrl_mex, test_ctrl_ecu và nạp lại firmware (PIL/docs/NoiDay.md). Phép đo gồm build_rt_mex, check_pil_ecu_board, test_pil_ecu_mil và run_pil_ecu (board nối cổng COM3, 15 lần chạy 100 s). Sau đó analyze_pil_ecu so với MIL, check_pil_same_input so lệnh trên cùng đầu vào, và count_pil_saturation đếm số nhịp bị chặn. Kết quả ở PIL/results/rt_ecu.

Trong câu liệt kê script sinh hình ở cùng đoạn, đổi `make_fig_thesis_pil.m` thành `make_fig_thesis_pil_ecu.m`.

## Nên sửa cho khớp (câu hiện tại không sai hẳn)

| File, dòng | Câu hiện tại | Đề xuất |
|---|---|---|
| `ch5.txt`, dòng 3 | "... trong khi đối tượng vẫn chạy trong Simulink, để kiểm việc cài đặt và thời gian tính." | "... theo thời gian thực, còn đối tượng chạy trong Simulink, để kiểm thời gian tính, phép tính trên chip và ảnh hưởng của trễ." |
| `ch1.txt`, dòng 115 | "Phép thử này kiểm việc cài đặt, thời gian tính và sự trùng khớp với mô phỏng." | "Phép thử này kiểm thời gian tính, sự trùng khớp với mô phỏng và ảnh hưởng của trễ." |
| `others.txt`, danh mục viết tắt | chưa có RT | thêm dòng `RT \| real time, chạy theo thời gian thực` |

## Không cần sửa

Tóm tắt và Abstract (`others.txt` dòng 88, 92), `ch1.txt` dòng 100 và 123, `ch6.txt` dòng 23 và 41: câu chỉ nói mã được chạy hoặc kiểm chứng trên vi điều khiển, vẫn đúng.
