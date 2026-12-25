# 02 Bộ điều khiển: lời nói (script thuyết trình)

File slide: `02_BoDieuKhien.pptx` (slide 11-14). Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.

## Slide 11. Bộ điều khiển Map

"Bộ thứ nhất là Map, tức bản đồ trợ lực như trên xe hiện nay. Em dựng bản đồ bằng cách tính ngược trên đường khô: muốn tay lái nặng đúng bằng mục tiêu thì động cơ phải cấp phần còn lại, là mô-men phản lực trừ mô-men mục tiêu. Mỗi chấm đen trên hình là một điểm tính ngược như vậy. Nếu nối thẳng qua mọi chấm thì bản đồ rất dốc, mà bản đồ dốc quá thì vòng điều khiển dễ dao động và khuếch đại nhiễu. Vì vậy độ dốc bị chặn ở K max, là đường màu xanh. Phần tô màu cam là chỗ bản đồ cấp thiếu so với nhu cầu. Sau bản đồ có khâu bù sớm pha và trễ pha để cột lái bớt dao động; khi giữ cua thì khâu bù này không làm đổi giá trị của bản đồ."

## Slide 12. Sai lệch tĩnh của Map

"Bản đồ chỉnh cho đường khô, vậy ra đường trơn thì sao? Khi giữ cua, mô-men tay lái cộng trợ lực của bản đồ phải bằng mô-men phản lực. Cùng một khúc cua, đường trơn làm phản lực giảm, thì mô-men tay lái giảm theo một lượng bằng độ giảm đó chia cho một cộng độ dốc bản đồ. Độ dốc đã bị chặn ở K max nên lượng giảm này không bao giờ về 0. Ví dụ ở 60 km/h và 0.3 g, hệ số bám giảm từ 0.8 xuống 0.35 thì bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 % so với mục tiêu. Trên hình, đường chấm nằm dưới đường mục tiêu màu đen là vì vậy. Còn đường liền vọt lên ở cua gắt là do bản đồ cấp thiếu như slide trước. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa."

## Slide 13. Bộ điều khiển PID

"Bộ thứ hai bỏ hẳn bản đồ, dùng PID bám thẳng mô-men mục tiêu. Sai số là mô-men tay lái đo được trừ mô-men mục tiêu. Sai số dương nghĩa là tay lái đang nặng hơn mong muốn, nên bộ điều khiển tăng trợ lực. Khâu tích phân làm sai số về 0 khi giữ cua, và có thêm phần chống bão hòa để không cộng dồn khi lệnh đã chạm giới hạn. Khâu vi phân chỉ lấy trên mô-men đo và có lọc, để lệnh không giật khi mục tiêu thay đổi. Cách này hết lệch, nhưng khi giữ cua thì khâu tích phân phải tự gánh toàn bộ trợ lực, vì không còn bản đồ."

## Slide 14. Bộ điều khiển MapPID

"Đây là bộ đề xuất của đề án. Bản đồ và khâu bù giữ nguyên, mắc thêm một nhánh PID song song, rồi cộng hai lệnh lại. Khi giữ cua, sai số về 0 và nhánh PID cấp đúng phần còn thiếu: nhu cầu trợ lực trừ đi phần bản đồ đã cấp. Ở chỗ bản đồ khớp nhu cầu trên đường khô, phần này bằng 0, bản đồ gánh hết. Đường trơn thì phản lực giảm, phần này âm, tức là nhánh PID rút bớt đúng lượng trợ lực thừa mà không cần biết hệ số bám. Chỗ bản đồ bị chặn độ dốc thì nó dương, bù phần thiếu. Có một mặt trái là gần giới hạn bám, tay lái được giữ đúng mục tiêu nên cảm giác nhẹ đi báo sắp trượt có thể bị che, đề án chưa khảo sát vùng này. Cả ba bộ đều có tham số phải chọn, và phần tiếp theo là cách chọn sao cho công bằng."
