# 02 Ba bộ điều khiển: lời nói (script thuyết trình)

File slide: `02_BoDieuKhien.pptx` (slide 8-11, khoảng 4 phút). Thứ tự: Map → vì sao Map không đủ → PID → MapPID. Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 8. Map: dựng bản đồ từ đường khô (1 phút)

"Bản đồ được dựng bằng cách tính ngược trên đường khô: ở mỗi vận tốc và gia tốc ngang, muốn tay lái đúng bằng mục tiêu thì động cơ phải cấp T_r trừ T_ref. Nối các điểm đó lại là ra bản đồ, chính là các chấm trên hình. Nhưng độ dốc của bản đồ cũng là độ lợi của vòng kín. Độ dốc tự nhiên cần tới 7.87 đến 16.22, quá lớn, vòng kín sẽ dao động và khuếch đại nhiễu. Vì vậy bản đồ bị chặn ở độ dốc tối đa K_max, chọn được là 6.77, nên ở tải lớn bản đồ cấp thiếu, là vùng tô màu trên hình. Vùng chết 0.3 N·m giữ lệnh bằng 0 khi đi thẳng để nhiễu đo không làm giật. Sau bản đồ là khâu sớm pha để cột lái bớt dao động và khâu trễ pha để bớt nhiễu. Cả hai có độ lợi tĩnh bằng 1 nên không đổi bản đồ ở trạng thái xác lập."

## Slide 9. Vì sao Map không khử được trợ lực thừa (1 phút)

"Lấy hiệu hai trạng thái cân bằng của Map ở cùng vận tốc và gia tốc ngang, em được công thức này: mô-men tay lái thay đổi bằng thay đổi của T_r chia cho một cộng độ dốc bản đồ. Vì độ dốc bị chặn ở K_max nên khi đường trơn, tay lái luôn nhẹ đi ít nhất một lượng như vậy. Không bản đồ nào có độ dốc hữu hạn khử hết được. Với ví dụ lúc nãy, bản đồ bù được 85 % lượng giảm của T_r, còn lại 0.158 N·m trên tay lái, bằng 5.6 % mục tiêu. Muốn nhỏ hơn thì phải tăng K_max, nhưng lại vướng ổn định và nhiễu. Ngược lại, nếu phản hồi sai số qua một khâu tích phân thì sai lệch xác lập về 0, bất kể bản đồ dốc bao nhiêu. Đó là lý do có hai bộ tiếp theo."

## Slide 10. PID phản hồi mô-men lái (40 giây)

"Bộ PID bám trực tiếp mô-men lái mục tiêu, thay hẳn bản đồ. Em dùng ba cải tiến quen thuộc trong sách của Åström: khâu vi phân chỉ lấy trên mô-men đo để không giật khi mục tiêu đổi, có lọc bậc nhất, và có chống bão hòa tích phân kiểu tính ngược. Chỉ còn bốn tham số phải chỉnh. Nhược điểm là ở trạng thái xác lập, khâu tích phân phải tự gánh toàn bộ trợ lực, vì không còn bản đồ."

## Slide 11. MapPID và đặc tính xác lập (1 phút 10 giây). Slide quan trọng nhất phần D

"MapPID cộng đầu ra bản đồ với đầu ra nhánh PID. Nếu vòng kín ổn định và động cơ không bão hòa, khâu tích phân chỉ dừng khi sai số bằng 0, và lúc đó đầu ra nhánh PID bằng biểu thức này. Đọc biểu thức theo ba trường hợp. Trên đường khô, ở chỗ bản đồ khớp điểm hiệu chỉnh, nhánh PID bằng 0, bản đồ gánh hết. Khi μ giảm, nhánh PID âm, đúng bằng lượng T_r bị sụt, tức là nó rút bớt đúng phần trợ lực thừa. Ở vùng bản đồ bị cắt dốc, nhánh PID dương, bù phần bản đồ thiếu. Có một mặt trái em đã nêu trong luận văn: gần giới hạn bám, gia tốc ngang không tăng nữa nên mục tiêu đứng yên, nhánh PID giữ tay lái không đổi, và tín hiệu vô-lăng nhẹ báo sắp trượt có thể bị che. Luận văn chưa khảo sát vùng này. Ba bộ dùng chung giới hạn, động cơ và cảm biến, chỉ khác cách tính lệnh trợ lực. Để so công bằng thì phải chọn tham số cả ba theo cùng một cách, đó là phần tiếp theo. Tóm lại ở trạng thái xác lập: khi μ giảm, Map lệch ΔT_s = ΔT_r chia (1 + độ dốc trung bình), còn PID và MapPID cho độ lệch bằng 0 (Bảng 3.3 của luận văn)."
