# 04 Đánh giá: lời nói (script thuyết trình)

File slide: `04_DanhGia.pptx` (slide 16-19, khoảng 3 phút 40 giây, không có slide bìa). Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 16. Ba kịch bản đánh giá (40 giây)

"Tham số đã khóa được đem chạy trên ba kịch bản mới, mỗi kịch bản 100 s, năm chuỗi nhiễu mới, tách biệt với kịch bản hiệu chỉnh. STEADY là giữ cua trên đường khô ở 11 mức tải, để xem các bộ điều khiển bám mục tiêu thế nào khi tải lớn. SLIP là đổi vận tốc và hạ hệ số bám theo từng bậc rồi qua vũng nước, kịch bản này nhắm trực tiếp vào trợ lực thừa. WEAVE là đánh lái liên tục, chu kỳ rút ngắn dần tới 0.67 s. Em dùng bốn chỉ tiêu. E_RMS là sai số hiệu dụng của mô-men lái trên cả kịch bản. S là độ ồn, phần biến thiên nhanh của mô-men trợ lực. ε_w là độ lệch có dấu ở từng đoạn giữ cua, dấu âm nghĩa là vô-lăng nhẹ hơn mục tiêu, và được chấm theo mốc 10 %. Cuối cùng là chênh lệch giữa hai bộ, tính theo từng cặp seed để triệt phần nhiễu chung."

## Slide 17. STEADY: giữ cua trên đường khô (45 giây)

"Trên đường khô, PID và MapPID kéo mô-men tay lái về sát mục tiêu ở cả 11 mức giữ cua, độ lệch ở giây cuối dưới 0.43 %. Map lệch lớn ở tải cao: ở 45 km/h, 0.35 g, cuối đoạn giữ vẫn nặng hơn mục tiêu 32.30 %, rất gần 29.47 % mà tính tĩnh dự báo với trần độ dốc K_max bằng 6.77, nên nguyên nhân là bản đồ bị cắt dốc, động cơ cấp thiếu và người lái phải gánh phần còn lại. Cần nói rõ mức 0.35 g nằm ngoài dải 0.1 đến 0.3 g dùng khi chọn tham số; trong dải đó Map lệch nhiều nhất 9.53 %."

## Slide 18. SLIP: hệ số bám giảm (1 phút 10 giây)

"Đây là kết quả chính. Ở 60 km/h, giữ nguyên góc lái, hệ số bám giảm từng bậc 0.5, 0.33, 0.24. Mô-men tay lái của Map tụt dần dưới mục tiêu: lệch âm 1.52, 6.42 rồi 13.94 %, tức vô-lăng nhẹ dần, đúng chiều công thức em đưa ra ở phần Map. Ở μ bằng 0.24, Map vượt mốc 10 % nên không đạt. PID và MapPID nằm chồng lên mục tiêu, lệch không quá 0.25 % ở mọi seed, mà không dùng thông tin hệ số bám. Ở hình dưới có thể thấy mô-men trợ lực của hai bộ này ít âm hơn Map ở các bậc μ thấp, tức là chúng chủ động rút bớt trợ lực đúng như biểu thức xác lập. Đi qua vũng nước μ bằng 0.2 ở 80 km/h cũng cho kết quả cùng chiều: Map lệch âm 12.56 %, PID 0.84 % và MapPID 0.51 %. Em lưu ý khi μ phục hồi đột ngột về 0.8 thì cả ba bộ đều có xung lớn, Map lớn nhất; luận văn chỉ giải thích được một phần xung này."

## Slide 19. WEAVE và tổng hợp ba kịch bản (1 phút 15 giây)

"Khi đánh lái liên tục, PID và MapPID bám sát dạng mục tiêu, còn Map lệch nhiều, phần lớn do ma sát khô cột lái đổi dấu mỗi khi vô-lăng đảo chiều. Giữa hai bộ phản hồi thì MapPID kém PID một chút, và khoảng kém tăng khi chu kỳ ngắn lại: ở chu kỳ 0.67 s, tức 1.5 Hz, RMS sai số là 0.462 với PID và 0.522 với MapPID, so với 2.64 của Map. Chu kỳ này nằm ngoài dải đã dùng khi chọn tham số, vì sin nhanh nhất trong kịch bản hiệu chỉnh có chu kỳ 1 s. Tổng hợp lại, MapPID giảm sai số bám của Map 4.24 lần ở STEADY, 3.51 lần ở SLIP và 6.54 lần ở WEAVE, đổi lại độ ồn S tăng từ khoảng 0.2 lên 0.48 đến 0.76 N·m. So với PID đứng riêng, MapPID êm hơn ở cả ba kịch bản, 8.9, 1.6 và 15.1 %, còn sai số bám thì ngang ở STEADY, tốt hơn 4.6 % ở SLIP và kém 10.9 % ở WEAVE. Em không kết luận MapPID tốt hơn PID một cách chung chung: ưu điểm của MapPID là giữ được bản đồ đã chỉnh sẵn và chỉ thêm nhánh PID bốn tham số."
