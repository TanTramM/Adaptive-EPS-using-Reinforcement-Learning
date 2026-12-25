# Lời nói (script thuyết trình)

File slide: `PPT_main.pptx`. Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.

## Slide 1. Trang bìa

"Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày đề án về bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."

## Slide 2. Hệ thống lái và trợ lực lái

"Trước hết em xin giới thiệu ngắn về hệ thống lái. Khi người lái xoay vô-lăng, chuyển động đi qua cột lái xuống cơ cấu bánh răng thanh răng rồi bẻ hai bánh trước. Ngược lại, mặt đường tác dụng lên bánh xe và đẩy ngược lên vô-lăng, nhờ vậy người lái cảm nhận được mặt đường. Vô-lăng phải nhẹ khi đỗ xe hay chạy chậm, nhưng phải đủ nặng khi chạy nhanh. Vì thế phần lớn xe du lịch hiện nay có một động cơ điện đánh lái cùng người lái, gọi là trợ lực lái điện. Đề án xét loại đặt động cơ ngay trên cột lái."

## Slide 3. Hệ thống trợ lực điện cột lái

"Đây là một cụm cột lái thật, với động cơ trợ lực ở bên phải. Khi xe vào cua, mô-men mặt đường đẩy ngược lên cột lái em gọi là mô-men phản lực. Động cơ gánh bớt một phần, phần còn lại là phần người lái cảm nhận trên tay. Động cơ gánh bao nhiêu thì bộ điều khiển tra từ một bản đồ trợ lực, dựa vào lực tay đo được trên cột lái và vận tốc xe. Bản đồ này được chỉnh sẵn cho đường khô."

## Slide 4. Trợ lực thừa khi mặt đường trơn

"Vấn đề xuất hiện khi đường trơn. Hàng trên là lúc đường khô: động cơ và người lái chia nhau mô-men phản lực. Hàng dưới là lúc đường trơn: mô-men phản lực giảm đi. Bản đồ không có tín hiệu nào báo đường trơn, nó chỉ thấy lực tay nhỏ đi nên giảm trợ lực một phần, không đủ. Kết quả là vô-lăng nhẹ đi bất thường, và người lái dễ đánh lái quá tay trong khúc cua. Đó là hiện tượng trợ lực thừa. Vậy vô-lăng nặng bao nhiêu mới là đúng?"

## Slide 5. Mô-men lái mục tiêu

"Em lấy mốc từ một bảng đã công bố, cho biết người lái thích vô-lăng nặng bao nhiêu. Xe càng nhanh, cua càng gắt thì vô-lăng càng nên nặng. Giá trị này là mô-men lái mục tiêu, và chỉ cần hai đại lượng đo được sẵn trên xe là vận tốc và gia tốc ngang. Từ đó em đặt ra yêu cầu: khi giữ cua trên đường trơn, vô-lăng không được lệch khỏi mục tiêu quá 10 %. Mốc này thấp hơn mức chênh lệch nhỏ nhất mà người lái nhận ra được trong phép đo em tham khảo."

## Slide 6. Cấu trúc đề xuất MapPID

"Đề xuất của đề án là giữ nguyên bản đồ và khâu bù đã chỉnh trên xe, rồi mắc thêm một nhánh PID song song. Nhánh này so mô-men đo trên tay lái với mục tiêu, còn lệch thì còn sửa, nên không cần biết mặt đường trơn cỡ nào. Em gọi cấu trúc này là MapPID. Để biết giữ bản đồ được gì và mất gì, em so nó với hai bộ khác: Map, tức chỉ có bản đồ như trên xe hiện nay, và PID thay hẳn bản đồ. Ba bộ chạy trên cùng mô hình xe và chọn tham số theo cùng một cách. Muốn so được thì trước hết cần một mô hình xe, đó là phần tiếp theo."

## Slide 7. Mô hình đối tượng

"Để so các bộ điều khiển, em cần một chiếc xe mô phỏng. Mô hình gồm ba cụm nối thành vòng: cột lái, lốp và thân xe. Người lái xoay vô-lăng thì cột lái quay, bánh trước bẻ góc, lốp sinh lực ngang và xe vào cua. Đường màu đỏ là đường mà mặt đường tác động lên tay người lái: hệ số bám chỉ đi vào lốp, làm mô-men phản lực thay đổi, rồi truyền ngược lên cột lái. Bộ điều khiển không đo được hệ số bám, nó chỉ biết mô-men trên cột lái, vận tốc và gia tốc ngang. Sau đây em xin đi vào từng cụm."

## Slide 8. Mô hình cột lái

"Cụm thứ nhất là cột lái. Giữa vô-lăng và trục lái dưới có một thanh xoắn, là lò xo K trên hình. Tay người lái càng nặng thì thanh này xoắn càng nhiều, nên cảm biến đo độ xoắn là biết mô-men trên tay lái. Trục lái dưới chịu bốn thứ: mô-men từ tay lái và từ động cơ đẩy đi, mô-men phản lực mặt đường cùng ma sát cản lại. Thông số lấy từ một công trình đã nhận dạng trên xe thật. Điều cần nhớ ở đây là cột lái rất dễ dao động, vì vậy bản đồ trợ lực luôn phải đi kèm một khâu bù."

## Slide 9. Mô hình lốp

"Cụm thứ hai là lốp, nơi duy nhất hệ số bám đi vào mô hình. Thứ nhất, bánh xe trượt càng nhiều thì lực ngang càng tăng, nhưng tới một mức thì bão hòa, và đường trơn thì mức đó thấp hơn hẳn. Thứ hai, lực ngang không đặt đúng tâm vết tiếp xúc mà lệch về sau một đoạn gọi là vệt lốp. So hình b với hình c, lốp trượt nhiều thì đoạn này ngắn lại. Lực ngang nhân với cánh tay đòn cho mô-men phản lực. Vì cả hai cùng giảm nên đường trơn làm mô-men phản lực giảm mạnh. Ví dụ xe giữ cùng một khúc cua ở 60 km/h, tức lực ngang không đổi, thì chỉ riêng cánh tay đòn ngắn lại đã làm mô-men phản lực giảm khoảng 14 %."

## Slide 10. Mô hình thân xe

"Cụm thứ ba là thân xe. Em dùng mô hình xe đạp, tức là gộp hai bánh mỗi cầu thành một bánh ở giữa. Lực ngang ở hai cầu làm xe dịch ngang và quay quanh trục đứng. Khi xe dịch ngang và quay thì góc trượt ở mỗi bánh cũng đổi theo, nên lực ngang của lốp phải tính lại liên tục. Gia tốc ngang tính được ở đây chính là đại lượng dùng để tra mô-men lái mục tiêu. Mô hình chỉ dùng cho chạy bình thường, không dùng khi xe gần mất ổn định hay phanh gấp. Có mô hình rồi, em xin sang phần bộ điều khiển."

## Slide 11. Bộ điều khiển Map

"Bộ thứ nhất là Map, tức bản đồ trợ lực như trên xe hiện nay. Em dựng bản đồ bằng cách tính ngược trên đường khô: muốn tay lái nặng đúng bằng mục tiêu thì động cơ phải cấp phần còn lại, là mô-men phản lực trừ mô-men mục tiêu. Mỗi chấm đen trên hình là một điểm tính ngược như vậy. Nếu nối thẳng qua mọi chấm thì bản đồ rất dốc, mà bản đồ dốc quá thì vòng điều khiển dễ dao động và khuếch đại nhiễu. Vì vậy độ dốc bị chặn ở K max, là đường màu xanh. Phần tô màu cam là chỗ bản đồ cấp thiếu so với nhu cầu. Sau bản đồ còn có khâu bù sớm pha và trễ pha, em xin nói ngay sau đây."

## Slide 12. Khâu bù sớm – trễ pha

"Bản đồ chỉ cho biết cần trợ bao nhiêu, còn khâu bù quyết định lực đó tới sớm hay muộn. Có hai khâu mắc nối tiếp. Khâu sớm pha đưa lệnh đi trước một chút, bù phần chậm của động cơ để hãm dao động của cột lái, nhưng nó phóng to nhiễu cảm biến, riêng khâu này tới 20 lần. Khâu trễ pha làm ngược lại: lệnh đổi từ từ nên gợn nhiễu bị làm nhỏ, đổi lại lệnh tới chậm hơn. Hai khâu không triệt tiêu nhau vì mỗi khâu tác dụng mạnh nhất ở một tốc độ thay đổi khác nhau, như bảng bên dưới. Ví dụ đánh lái từ tốn thì lệnh còn khoảng 97 %, còn ở khoảng 10 lần mỗi giây, là vùng cột lái dao động, lệnh được đưa đi trước. Khi giữ yên vô-lăng thì khâu bù cho đúng giá trị của bản đồ. Bốn hằng số thời gian được chọn cùng K max ở bước hiệu chỉnh, và MapPID giữ nguyên chúng."

## Slide 13. Sai lệch tĩnh của Map

"Bản đồ chỉnh cho đường khô, vậy ra đường trơn thì sao? Khi giữ cua, mô-men tay lái cộng trợ lực của bản đồ phải bằng mô-men phản lực. Cùng một khúc cua, đường trơn làm phản lực giảm, thì mô-men tay lái giảm theo một lượng bằng độ giảm đó chia cho một cộng độ dốc bản đồ. Độ dốc đã bị chặn ở K max nên lượng giảm này không bao giờ về 0. Ví dụ ở 60 km/h và 0.3 g, hệ số bám giảm từ 0.8 xuống 0.35 thì bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 % so với mục tiêu. Trên hình, đường chấm nằm dưới đường mục tiêu màu đen là vì vậy. Còn đường liền vọt lên ở cua gắt là do bản đồ cấp thiếu như slide trước. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa."

## Slide 14. Bộ điều khiển PID

"Bộ thứ hai bỏ hẳn bản đồ, dùng PID bám thẳng mô-men mục tiêu. Sai số là mô-men tay lái đo được trừ mô-men mục tiêu. Sai số dương nghĩa là tay lái đang nặng hơn mong muốn, nên bộ điều khiển tăng trợ lực. Khâu tích phân làm sai số về 0 khi giữ cua, và có thêm phần chống bão hòa để không cộng dồn khi lệnh đã chạm giới hạn. Khâu vi phân chỉ lấy trên mô-men đo và có lọc, để lệnh không giật khi mục tiêu thay đổi. Cách này hết lệch, nhưng khi giữ cua thì khâu tích phân phải tự gánh toàn bộ trợ lực, vì không còn bản đồ."

## Slide 15. Ba cải tiến của bộ PID

"Bộ PID của đề án không phải công thức PID cơ bản trong sách, mà dùng ba cải tiến quen thuộc khi triển khai thực tế. Thứ nhất, khâu vi phân chỉ lấy đạo hàm của mô-men đo, không lấy đạo hàm của mục tiêu. Mục tiêu tính từ cảm biến nên nhảy từng nấc; nếu đạo hàm cả sai số thì một nấc 0.2 N·m sinh ra một xung lệnh khoảng 6 N·m. Thứ hai, khâu vi phân đi qua bộ lọc bậc nhất, để nhiễu không bị khuếch đại vô hạn. Thứ ba, chống bão hòa tích phân kiểu tính ngược: khi lệnh bị chặn ở giới hạn trợ lực, phần bị chặn được trả về khâu tích phân để nó không cộng dồn. Ngoài ra dấu sai số đảo so với sách, vì tăng trợ lực làm mô-men tay lái giảm. MapPID dùng đúng cấu trúc PID này, chỉ khác bộ tham số."

## Slide 16. Bộ điều khiển MapPID

"Đây là bộ đề xuất của đề án. Bản đồ và khâu bù giữ nguyên, mắc thêm một nhánh PID song song, rồi cộng hai lệnh lại. Khi giữ cua, sai số về 0 và nhánh PID cấp đúng phần còn thiếu: nhu cầu trợ lực trừ đi phần bản đồ đã cấp. Ở chỗ bản đồ khớp nhu cầu trên đường khô, phần này bằng 0, bản đồ gánh hết. Đường trơn thì phản lực giảm, phần này âm, tức là nhánh PID rút bớt đúng lượng trợ lực thừa mà không cần biết hệ số bám. Chỗ bản đồ bị chặn độ dốc thì nó dương, bù phần thiếu. Có một mặt trái là gần giới hạn bám, tay lái được giữ đúng mục tiêu nên cảm giác nhẹ đi báo sắp trượt có thể bị che, đề án chưa khảo sát vùng này. Cả ba bộ đều có tham số phải chọn, và phần tiếp theo là cách chọn sao cho công bằng."
