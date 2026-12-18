# 01 Mô hình hệ thống: lời nói (script thuyết trình)

File slide: `01_MoHinh.pptx` (slide 4-7, khoảng 3.5 phút). Thứ tự: toàn hệ → cột lái → lốp → mô-men mục tiêu. Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 4. Mô hình đối tượng (50 giây)

"Đối tượng gồm ba khối nối vòng kín: cột lái, lốp và thân xe. Góc vô-lăng làm xoắn thanh xoắn, trục lái dưới quay làm bánh trước bẻ góc, lốp sinh lực ngang, xe quay vòng, và lực ngang ở bánh trước lại tạo mô-men phản lực đẩy ngược lên cột lái. Hệ số bám chỉ đi vào khối lốp, rồi lên tay lái qua mô-men phản lực. Em chọn góc vô-lăng làm đầu vào chứ không phải lực tay, vì nếu đặt lực tay làm đầu vào thì mô-men thanh xoắn luôn bằng lực tay và không thấy được trợ lực thừa; đổi lại mô hình chưa có phản xạ của người lái. Thân xe là mô hình xe đạp hai bậc tự do, động cơ trợ lực là khâu quán tính bậc nhất. Cảm biến có nhiễu, lượng tử hóa và chu kỳ cập nhật, vì nhiễu đo mô-men đi thẳng vào bộ điều khiển; đó là lý do phần sau có thêm chỉ tiêu độ ồn."

## Slide 5. Cột lái (50 giây)

"Phương trình cột lái là cân bằng mô-men trên trục lái dưới: mô-men thanh xoắn và mô-men trợ lực, trừ mô-men phản lực mặt đường, trừ cản nhớt và ma sát khô. Mô-men thanh xoắn là đại lượng bộ điều khiển đo được, bằng độ cứng nhân độ xoắn. Thông số cột lái lấy từ nhận dạng trên xe thật của Lee và cộng sự. Với bộ thông số này cột lái có tỉ số cản chỉ 0.17, tức là rất dễ dao động, nên bản đồ phải đi kèm khâu bù. Ma sát khô em làm trơn bằng hàm tanh để bộ giải số chạy ổn định; số hạng này lát nữa sẽ giải thích phần lớn sai lệch của Map."

## Slide 6. Lốp: hệ số bám đi lên tay lái (1 phút 10 giây). Slide quan trọng nhất phần C

"Đây là chỗ hệ số bám đi lên tay lái, qua hai đường. Thứ nhất, lực ngang của lốp có đỉnh bằng μ nhân tải, nên đường trơn thì lốp chỉ tạo được ít lực ngang hơn. Thứ hai, lực ngang không đặt đúng tâm bánh mà lệch về phía sau một đoạn gọi là vệt lốp. Khi lốp trượt nhiều, vệt lốp co ngắn lại, và μ nằm ở mẫu số nên đường càng trơn thì vệt lốp co càng nhanh. Mô-men phản lực bằng lực ngang nhân cánh tay đòn, gồm phần cơ khí e_c và vệt lốp, chia cho tỉ số truyền lái. Ví dụ ở 60 km/h, 0.3 g, khi hệ số bám giảm từ 0.8 xuống 0.35 thì mô-men phản lực giảm từ 7.64 xuống 6.59 N·m, tức 13.7 %. Hai kích thước t₀ và e_c do em chọn vì không có số đo của một xe cụ thể, nên ở phần Thử nghiệm em có phép thử độ nhạy theo hai đại lượng này."

## Slide 7. Mô-men lái mục tiêu và giới hạn trợ lực (50 giây)

"Mô-men lái mục tiêu lấy từ bảng mô-men vô-lăng mà người lái ưa thích theo vận tốc và gia tốc ngang, của Li và Xia. Em thêm điểm 0 khi đi thẳng và nội suy thành bảng mịn. Bảng này dùng cho ba việc: dựng bản đồ của Map, làm giá trị đặt cho PID, và chấm điểm cả ba bộ. Giới hạn trợ lực cũng dùng chung, tính bằng nhu cầu lớn nhất trên đường khô cộng thêm ma sát. Ví dụ ở 60 km/h, khi gia tốc ngang tăng từ 0.1 lên 0.3 g, mục tiêu chỉ tăng từ 2.1 lên 2.8 N·m, trong khi mô-men phản lực tăng từ 2.67 lên 7.64 N·m. Phần chênh này là trợ lực mà bộ điều khiển phải cấp."
