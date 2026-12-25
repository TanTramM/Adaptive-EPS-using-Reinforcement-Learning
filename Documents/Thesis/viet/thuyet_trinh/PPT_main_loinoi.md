# Lời nói (script thuyết trình)

File slide: `PPT_main.pptx`. Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.

# Vấn đề và đề xuất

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

"Đề xuất của đề án là giữ nguyên bản đồ và khâu bù đã chỉnh trên xe, rồi mắc thêm một nhánh PID song song. Nhánh này so mô-men đo trên tay lái với mục tiêu, còn lệch thì còn sửa, nên không cần biết mặt đường trơn cỡ nào. Em gọi cấu trúc này là MapPID. Để biết giữ bản đồ được gì và mất gì, em so nó với hai bộ khác: Map, tức chỉ có bản đồ và khâu bù, chưa có phần bù ma sát như bộ điều khiển bán trên thị trường, và PID thay hẳn bản đồ. Ba bộ chạy trên cùng mô hình xe và chọn tham số theo cùng một cách. Muốn so được thì trước hết cần một mô hình xe, đó là phần tiếp theo."

# Mô hình

## Slide 7. Mô hình đối tượng

"Để so các bộ điều khiển, em cần một chiếc xe mô phỏng. Mô hình gồm ba cụm nối thành vòng: cột lái, lốp và thân xe. Người lái xoay vô-lăng thì cột lái quay, bánh trước bẻ góc, lốp sinh lực ngang và xe vào cua. Đường màu đỏ là đường mà mặt đường tác động lên tay người lái: hệ số bám chỉ đi vào lốp, làm mô-men phản lực thay đổi, rồi truyền ngược lên cột lái. Bộ điều khiển không đo được hệ số bám, nó chỉ biết mô-men trên cột lái, vận tốc và gia tốc ngang. Sau đây em xin đi vào từng cụm."

## Slide 8. Mô hình cột lái

"Cụm thứ nhất là cột lái. Giữa vô-lăng và trục lái dưới có một thanh xoắn, là lò xo K trên hình. Tay người lái càng nặng thì thanh này xoắn càng nhiều, nên cảm biến đo độ xoắn là biết mô-men trên tay lái. Trục lái dưới chịu bốn thứ: mô-men từ tay lái và từ động cơ đẩy đi, mô-men phản lực mặt đường cùng ma sát cản lại. Thông số lấy từ một công trình đã nhận dạng trên xe thật. Điều cần nhớ ở đây là cột lái rất dễ dao động, vì vậy bản đồ trợ lực luôn phải đi kèm một khâu bù."

## Slide 9. Mô hình lốp

"Cụm thứ hai là lốp, nơi duy nhất hệ số bám đi vào mô hình. Thứ nhất, bánh xe trượt càng nhiều thì lực ngang càng tăng, nhưng tới một mức thì bão hòa, và đường trơn thì mức đó thấp hơn hẳn. Thứ hai, lực ngang không đặt đúng tâm vết tiếp xúc mà lệch về sau một đoạn gọi là vệt lốp. So hình b với hình c, lốp trượt nhiều thì đoạn này ngắn lại. Lực ngang nhân với cánh tay đòn cho mô-men phản lực. Vì cả hai cùng giảm nên đường trơn làm mô-men phản lực giảm mạnh. Ví dụ xe giữ cùng một khúc cua ở 60 km/h, tức lực ngang không đổi, thì chỉ riêng cánh tay đòn ngắn lại đã làm mô-men phản lực giảm khoảng 14 %."

## Slide 10. Mô hình thân xe

"Cụm thứ ba là thân xe. Em dùng mô hình xe đạp, tức là gộp hai bánh mỗi cầu thành một bánh ở giữa. Lực ngang ở hai cầu làm xe dịch ngang và quay quanh trục đứng. Khi xe dịch ngang và quay thì góc trượt ở mỗi bánh cũng đổi theo, nên lực ngang của lốp phải tính lại liên tục. Gia tốc ngang tính được ở đây chính là đại lượng dùng để tra mô-men lái mục tiêu. Mô hình chỉ dùng cho chạy bình thường, không dùng khi xe gần mất ổn định hay phanh gấp. Ngoài ba cụm này, lệnh trợ lực còn bị chặn ở một giới hạn theo vận tốc, giống nhau cho cả ba bộ. Có đủ mô hình rồi, em xin sang phần bộ điều khiển."

# Bộ điều khiển

## Slide 11. Hiệu chỉnh bản đồ trên đường khô

"Bộ thứ nhất là Map, tức bản đồ trợ lực như trên xe hiện nay. Bản đồ cần một bảng ban đầu: ở mỗi vận tốc, khi tay lái chịu chừng này thì động cơ phải cấp chừng nào. Trên xe thật bảng này được chỉnh bằng thực nghiệm, còn em tính ngược từ mô hình trên đường khô. Chọn một vận tốc và một gia tốc ngang. Tra bảng mục tiêu được mô-men tay lái mong muốn. Cũng từ gia tốc ngang đó, suy ra lực ngang cầu trước, rồi góc trượt, vệt lốp và mô-men phản lực. Phần chênh giữa phản lực và mục tiêu là trợ lực động cơ phải cấp. Ví dụ ở 60 km/h và 0.1 g: mục tiêu 2.1, phản lực 2.67, nên cần trợ 0.57 N·m. Ở 0.3 g: mục tiêu 2.8, phản lực 7.64, nên cần trợ 4.84 N·m. Làm vậy cho 17 vận tốc và cả dải gia tốc ngang thì được bảng ban đầu."

## Slide 12. Bảng tra trợ lực và trần độ dốc

"Mỗi chấm đen trên hình là một điểm vừa tính ở slide trước, tại 60 km/h. Nếu nối thẳng qua mọi chấm thì bản đồ rất dốc, vì mục tiêu tăng rất chậm còn phản lực tăng nhanh. Bản đồ dốc quá thì vòng điều khiển dễ dao động và khuếch đại nhiễu, vì vậy độ dốc bị chặn ở K max, là đường màu xanh. Phần tô màu cam là chỗ bản đồ cấp thiếu so với nhu cầu. Quanh tâm lái có vùng chết 0.3 N·m, ở đó bản đồ không trợ lực, để nhiễu cảm biến không làm giật lệnh khi đi thẳng. Làm như vậy ở 17 vận tốc, ghép lại thành bảng tra hai chiều theo vận tốc và mô-men tay lái, lái trái thì đổi dấu. Sau bản đồ còn có khâu bù sớm pha và trễ pha, em xin nói ngay sau đây."

## Slide 13. Khâu bù sớm – trễ pha

"Bản đồ chỉ cho biết cần trợ bao nhiêu, còn khâu bù quyết định lực đó tới sớm hay muộn. Có hai khâu mắc nối tiếp. Khâu sớm pha đưa lệnh đi trước một chút, bù phần chậm của động cơ để hãm dao động của cột lái, nhưng nó phóng to nhiễu cảm biến, riêng khâu này tới 20 lần. Khâu trễ pha làm ngược lại: lệnh đổi từ từ nên gợn nhiễu bị làm nhỏ, đổi lại lệnh tới chậm hơn. Hai khâu không triệt tiêu nhau vì mỗi khâu tác dụng mạnh nhất ở một tốc độ thay đổi khác nhau, như bảng bên dưới. Ví dụ đánh lái từ tốn thì lệnh còn khoảng 97 %, còn ở khoảng 10 lần mỗi giây, là vùng cột lái dao động, lệnh được đưa đi trước. Khi giữ yên vô-lăng thì khâu bù cho đúng giá trị của bản đồ. Bốn hằng số thời gian được chọn cùng K max ở bước hiệu chỉnh, và MapPID giữ nguyên chúng."

## Slide 14. Bộ điều khiển PID

"Bản đồ bị chặn độ dốc nên khi đường trơn nó chỉ bù được một phần, tay lái vẫn nhẹ đi. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa. Vì vậy bộ thứ hai bỏ hẳn bản đồ, dùng PID bám thẳng mô-men mục tiêu. Sai số là mô-men tay lái đo được trừ mô-men mục tiêu. Sai số dương nghĩa là tay lái đang nặng hơn mong muốn, nên bộ điều khiển tăng trợ lực. Khâu tích phân làm sai số về 0 khi giữ cua, và có thêm phần chống bão hòa để không cộng dồn khi lệnh đã chạm giới hạn. Khâu vi phân chỉ lấy trên mô-men đo và có lọc, để lệnh không giật khi mục tiêu thay đổi. Cách này hết lệch, nhưng khi giữ cua thì khâu tích phân phải tự gánh toàn bộ trợ lực, vì không còn bản đồ."

## Slide 15. Ba cải tiến của bộ PID

"Bộ PID của đề án không phải công thức PID cơ bản trong sách, mà dùng ba cải tiến quen thuộc khi triển khai thực tế. Thứ nhất, khâu vi phân chỉ lấy đạo hàm của mô-men đo, không lấy đạo hàm của mục tiêu. Mục tiêu tính từ cảm biến nên nhảy từng nấc; nếu đạo hàm cả sai số thì một nấc 0.2 N·m sinh ra một xung lệnh khoảng 6 N·m. Thứ hai, khâu vi phân đi qua bộ lọc bậc nhất, để nhiễu không bị khuếch đại vô hạn. Thứ ba, chống bão hòa tích phân kiểu tính ngược: khi lệnh bị chặn ở giới hạn trợ lực, phần bị chặn được trả về khâu tích phân để nó không cộng dồn. Ngoài ra dấu sai số đảo so với sách, vì tăng trợ lực làm mô-men tay lái giảm. MapPID dùng đúng cấu trúc PID này, chỉ khác bộ tham số. Bốn tham số phải chọn là K p, T i, T d và hệ số lọc N."

## Slide 16. Bộ điều khiển MapPID

"Đây là bộ đề xuất của đề án. Bản đồ và khâu bù giữ nguyên, mắc thêm một nhánh PID song song, rồi cộng hai lệnh lại. Khi giữ cua, sai số về 0 và nhánh PID cấp đúng phần còn thiếu: nhu cầu trợ lực trừ đi phần bản đồ đã cấp. Ở chỗ bản đồ khớp nhu cầu trên đường khô, phần này bằng 0, bản đồ gánh hết. Đường trơn thì phản lực giảm, phần này âm, tức là nhánh PID rút bớt đúng lượng trợ lực thừa mà không cần biết hệ số bám. Chỗ bản đồ bị chặn độ dốc thì nó dương, bù phần thiếu. Có một mặt trái là gần giới hạn bám, tay lái được giữ đúng mục tiêu nên cảm giác nhẹ đi báo sắp trượt có thể bị che, đề án chưa khảo sát vùng này. Cả ba bộ đều có tham số phải chọn, và phần tiếp theo là cách chọn sao cho công bằng."

# Hiệu chỉnh

## Slide 17. Kịch bản hiệu chỉnh CALIB

"Để chọn tham số công bằng, cả ba bộ chạy chung một bài lái dài 140 giây, tên là CALIB, đi qua chín vận tốc từ 20 đến 100 km/h. Bài này có đủ ba việc. Một là giữ cua, xem tay lái có về đúng mục tiêu không. Hai là đánh lái liên tục hình sin, xem có bám kịp không. Ba là đổi mặt đường: ở 60 km/h đang giữ cua thì hệ số bám rơi từ 0.8 xuống 0.35 rồi trở lại. Góc vô-lăng được đặt trước, giống nhau cho cả ba bộ. Bài này chỉ dùng để chọn tham số, không dùng để so kết quả cuối."

## Slide 18. Cách chọn tham số

"Em chấm mỗi bộ tham số bằng hai điểm. R là sai số bám, nhỏ là tay lái sát mục tiêu. S là độ ồn của trợ lực, nhỏ là êm. Hai điểm này kéo ngược nhau: phản hồi càng mạnh thì bám càng sát nhưng nhiễu cũng bị phóng to. Trước khi so điểm, mỗi bộ tham số phải qua các vòng loại. Vòng một xét cấu trúc: các khâu lọc không được làm chậm thao tác lái bình thường. Vòng hai xét ổn định trên 68 điểm làm việc, dự trữ pha ít nhất 30 độ và dự trữ độ lợi ít nhất 2. Vòng ba chạy lại mô phỏng đầy đủ khi tăng gấp đôi độ lợi động cơ, rồi khi thêm 1 ms trễ, sai số không được tăng quá hai lần. Cuối cùng là giữ cua lệch không quá 10 %. Trong những bộ còn lại, em lấy bộ có tích R nhân S nhỏ nhất, tức là cân bằng giữa bám sát và êm. Các ngưỡng này là lựa chọn của đề án và áp dụng giống nhau cho cả ba bộ. Riêng MapPID giữ nguyên bản đồ của Map, chỉ chọn bốn tham số PID."

## Slide 19. Mặt Pareto và thiết kế được chọn

"Trên hình, mỗi điểm là một bộ tham số không thua bộ nào khác ở cả hai điểm R và S. Càng gần góc dưới bên trái càng tốt. Vòng tròn đen là thiết kế được chọn. MapPID có tích J nhỏ nhất, 2.01, so với PID 2.51 và Map 5.31. Điểm đặc là đạt mọi điều kiện, gọi là mặt full; điểm rỗng là chỉ đạt điều kiện ổn định, gọi là mặt safe. Map không có điểm đặc nào, nên phải chọn trong nhóm điểm rỗng. Ở đây em xin nói rõ: con số 26.2 % của Map phần lớn do ma sát khô của cột lái, làm tay lái về cân bằng chậm hơn hai giây giữ cua. Bỏ ma sát thì còn khoảng 6 %. Tham số của ba bộ từ đây được khóa lại, và em đem sang các bài lái mới."

# Đánh giá

## Slide 20. Ba kịch bản đánh giá

"Tham số đã khóa, em so ba bộ trên ba bài lái mới, mỗi bài 100 giây, không trùng đoạn nào với CALIB. STEADY là giữ cua trên đường khô. SLIP là bài chính, có đường trơn dần theo bậc và một vũng nước. WEAVE là đánh lái liên tục, càng về sau càng nhanh. Mỗi bài chạy với năm chuỗi nhiễu mới. Năm lần chạy này vẫn là cùng một chiếc xe, nên chỉ cho biết kết quả có ổn định trước nhiễu cảm biến hay không. Em chấm bằng sai số bám cả bài, độ ồn của trợ lực và độ lệch lúc giữ cua. Độ lệch này có dấu: âm là tay lái nhẹ hơn mục tiêu, tức là trợ lực thừa."

## Slide 21. STEADY: quay vòng ổn định trên đường khô

"Trên đường khô, đường nét đứt là mục tiêu, đường màu là tay lái thật. PID và MapPID gần như nằm trên mục tiêu. Map bám tốt ở các mức cua nhẹ, nhưng cua gắt thì nặng hơn mục tiêu, ví dụ ở 45 km/h và 0.35 g là nặng hơn 32 %. Phần lớn là do bản đồ bị chặn độ dốc nên cấp thiếu trợ lực; mức 0.35 g này cũng nằm ngoài dải đã hiệu chỉnh. Bù lại, khi đi thẳng thì Map êm nhất. Như vậy ngay trên đường khô bản đồ cũng đã có giới hạn."

## Slide 22. SLIP: thay đổi vận tốc và hệ số bám

"Đây là toàn bộ bài SLIP, vùng xám là lúc đường trơn. Bài có ba đoạn: giảm rồi tăng tốc trong cua, đường trơn dần theo bậc, và một vũng nước dài 2 giây. Qua vũng nước, tay lái của Map nhẹ hơn mục tiêu 12.6 %, hai bộ kia dưới 1 %. Khi đường khô trở lại, cả ba bộ đều vọt một nhịp, Map vọt nhiều nhất. Với PID và MapPID, nhịp vọt sau vũng nước chủ yếu do lệnh trợ lực chạm giới hạn. Còn nhịp vọt ở giây 66.5, sau đoạn trơn dần, đề án chưa xác định được cơ chế. Phần quan trọng nhất là đoạn trơn dần, em xin phóng to ở slide sau."

## Slide 23. SLIP: thang hệ số bám

"Đây là kết quả chính của đề án. Xe giữ cua ở 60 km/h, góc vô-lăng không đổi, còn mặt đường trơn dần qua bốn bậc. Đường nét đứt là mục tiêu. Đường màu xanh dương của Map tách dần khỏi mục tiêu: nhẹ hơn 1.5 %, rồi 6.4 %, rồi 13.9 %, vượt mốc 10 %. Đó chính là trợ lực thừa. PID và MapPID nằm sát mục tiêu, lệch không quá 0.25 %. Hình ở giữa cho thấy vì sao: khi đường trơn, hai bộ có phản hồi tự rút bớt trợ lực nhiều hơn Map. Không bộ nào biết hệ số bám là bao nhiêu."

## Slide 24. WEAVE: đánh lái liên tục

"Bài thứ ba là đánh lái liên tục. Map không theo được dạng sóng của mục tiêu, một phần vì ma sát đổi chiều mỗi lần đảo lái. PID và MapPID bám được cả bài, kể cả trên đường trơn. Ở bài này MapPID kém PID, và em xin nói thẳng: sai số cả bài cao hơn 10.9 %, đánh lái càng nhanh thì càng kém. Nguyên nhân là nhánh PID của MapPID có độ lợi nhỏ hơn, vì khi hiệu chỉnh đã có bản đồ gánh phần nền."

## Slide 25. Tổng hợp kết quả

"Gộp ba bài lại. So với Map, MapPID giảm sai số bám 4.24 lần ở STEADY, 3.51 lần ở SLIP và 6.54 lần ở WEAVE, mà không sửa bản đồ. Cái giá phải trả là trợ lực ồn hơn, từ khoảng 0.2 đến 0.3 lên 0.5 đến 0.8 N·m. Em cũng xin nói rõ: khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát khô của cột lái, và bộ Map ở đây chưa có phần bù ma sát. Nếu bỏ ma sát ở cả ba bộ thì MapPID vẫn giảm sai số 3.46, 2.32 và 3.38 lần. Riêng về trợ lực thừa trên đường trơn thì bằng chứng là thang hệ số bám em vừa trình bày, không phải con số cả bài này."

## Slide 26. MapPID so với PID

"Câu hỏi tự nhiên là: PID đã bám tốt, sao phải giữ bản đồ? Thứ nhất, trợ lực êm hơn ở cả ba bài, rõ nhất là 8.9 % và 15.1 %. Thứ hai, bản đồ đã chỉnh trên xe được giữ lại, PID chỉ thêm vào. Về sai số bám thì không có bộ nào hơn hẳn: ngang nhau ở STEADY, kém 10.9 % ở WEAVE. Ở SLIP, MapPID thấp hơn 4.6 %, nhưng khác biệt này gắn với giới hạn trợ lực, nới giới hạn ra thì hai bộ ngang nhau, nên em không xem là ưu điểm. Em đã thử tắt nhánh bản đồ để tách nguyên nhân: khoảng kém ở WEAVE là do độ lợi nhánh PID, không do bản đồ."

## Slide 27. Độ nhạy theo cánh tay đòn của lốp

"Cánh tay đòn của lốp gồm hai kích thước mà đề án phải tự chọn, vì không có số đo. Nên em thử đổi từng cái rồi chạy lại, tham số ba bộ giữ nguyên. Chỉ cần dài thêm 25 %, Map lệch từ 9.5 % lên hơn 54 %, vì bản đồ không biết phản lực đã khác. PID và MapPID không đổi. Thứ hạng sai số với Map giữ nguyên ở mọi lần thử. Có một điểm phải nói: sai số cả bài của PID và MapPID vẫn tăng khi cánh tay đòn dài ra, vì động cơ chạm giới hạn nhiều hơn. Tới đây vẫn là mô phỏng, phần sau em đối chiếu với số đo thật và chạy trên vi điều khiển."

# Thử nghiệm

## Slide 28. Đối chiếu với dữ liệu đo trên xe thực

"Ở phần thử nghiệm, việc thứ nhất là đối chiếu phần lốp và thân xe với số đo công khai của một xe Volkswagen Golf VII. Em đưa góc bánh trước và vận tốc đo được vào mô hình, rồi so gia tốc ngang tính ra, là đường đỏ, với gia tốc ngang đo, là đường xám. Độ cứng lốp được nhận dạng trên các tệp khác với tệp dùng để chấm. Mô hình có lốp sai khoảng 21 %, còn bỏ lốp đi thì sai tới 67 %, nên phần lốp là cần thiết. Số đo này ủng hộ cấu trúc mô hình lốp và thân xe. Nó chưa kiểm được cột lái, mô-men phản lực và đường trơn, và bộ thông số mô phỏng của đề án không phải của chiếc xe này."

## Slide 29. Cài đặt bộ điều khiển trên vi điều khiển

"Việc thứ hai là đưa ba bộ điều khiển xuống vi điều khiển thật, một chip STM32F411. Chip làm đúng phần việc của hộp điều khiển trên xe: tính mục tiêu, chạy bộ điều khiển, chặn giới hạn, mỗi 1 ms một lần. Máy tính đóng vai chiếc xe: mô phỏng cột lái, lốp, thân xe, cảm biến và động cơ theo thời gian thực. Hai bên trao đổi qua đường nối tiếp. Ảnh bên phải là hệ thử của em."

## Slide 30. Kết quả trên vi điều khiển

"Kết quả: qua 15 lần chạy, hơn 1.5 triệu nhịp, chip không lỡ nhịp nào. Một lần tính lâu nhất là 15.1 micro giây, chỉ khoảng 1.5 % của chu kỳ 1 ms. Lệnh tính trên chip gần như trùng với bản tính trên máy tính. Hình bên trái là đường đi của một lệnh: máy tính gửi tín hiệu đo, chip chờ tới nhịp của mình, tính rồi gửi lệnh về. Cả vòng mất trung bình 2 đến 3 ms, gần hết là truyền và chờ, thời gian tính rất ngắn. Khi đưa trễ này vào mô phỏng thì kết quả hai bên gần như trùng nhau, tức là khác biệt do trễ truyền, không do mã. Thứ hạng sai số bám của ba bộ giữ nguyên. Bước này kiểm tra mã chạy đúng và kịp thời gian, chưa phải thử trên hệ lái thật."

# Kết luận

## Slide 31. Kết luận

"Em xin tóm lại. Bản đồ trợ lực cố định không giữ được độ nặng tay lái khi đường trơn: ở mức trơn nhất trong bài thử, tay lái nhẹ hơn mục tiêu 13.9 %, vượt mốc 10 %. Thêm một nhánh PID song song thì tay lái giữ đúng mục tiêu, lệch không quá 0.25 %, mà không cần biết hệ số bám và không sửa bản đồ. Đổi lại trợ lực ồn hơn so với chỉ dùng bản đồ. So với PID đứng riêng, MapPID êm hơn ở cả ba bài, còn sai số bám thì hơn hay kém tùy bài. Cuối cùng, số đo trên xe thật ủng hộ cấu trúc mô hình lốp và thân xe, và mã điều khiển chạy đúng, kịp thời gian trên vi điều khiển."

## Slide 32. Hạn chế và hướng phát triển

"Hạn chế lớn nhất là mọi so sánh ba bộ đều nằm trên một bộ thông số mô phỏng, chưa thử trên hệ lái hay xe thật. Bộ Map dùng làm mốc chưa có phần bù ma sát. Góc vô-lăng được đặt trước, chưa có người lái trong vòng. Và gần giới hạn bám, việc giữ chặt mục tiêu có thể che mất cảm giác tay lái nhẹ đi báo lốp sắp trượt. Từ đó, hướng tiếp theo là nhận dạng thông số của một xe cụ thể và thử trên bàn thử phần cứng, đưa mô hình người lái vào, thêm thao tác nhanh vào bài hiệu chỉnh, cho nhánh PID thích nghi theo tải và độ bám, và lặp lại quy trình trên nhiều loại xe."

## Slide 33. Cảm ơn

"Em xin cảm ơn quý Thầy Cô đã lắng nghe. Em kính mời Hội đồng đặt câu hỏi ạ."

# Phụ lục

## Slide 34. Danh mục phụ lục

"Slide này để tra nhanh khi trả lời câu hỏi. Khi đang trình chiếu, bấm vào tên mục, hoặc gõ số slide rồi Enter để nhảy tới."

## Slide 35. Thông số mô hình

"Các thông số cột lái lấy từ công trình đã nhận dạng trên xe thật của Lee và cộng sự. Khối lượng, mô-men quán tính, kích thước xe và độ cứng lốp lấy từ sách của Rajamani. Hai hệ số hình dạng lốp lấy từ ví dụ trong sách của Pacejka, chưa khớp cho một lốp cụ thể. Tỉ số truyền, vệt lốp và cánh tay đòn do đề án chọn."

## Slide 36. Động cơ, cảm biến và giới hạn trợ lực

"Giữa bộ điều khiển và xe còn ba khâu, dùng chung cho cả ba bộ. Thứ nhất, lệnh trợ lực bị chặn ở một giới hạn theo vận tốc. Giới hạn này tính từ nhu cầu giữ cua lớn nhất trên đường khô cộng phần ma sát, khoảng 5.7 đến 9.8 N·m, nên là giới hạn của mô hình chứ không phải của một động cơ cụ thể. Thứ hai, động cơ đáp ứng trễ một chút, hằng số thời gian khoảng 1.6 ms. Thứ ba, cảm biến có nhiễu, có bước nhảy và cập nhật theo chu kỳ: mô-men mỗi 1 ms, vận tốc và gia tốc ngang mỗi 10 ms. Bộ điều khiển chỉ thấy tín hiệu đo này, còn khi chấm điểm thì em dùng tín hiệu thật."

## Slide 37. Sai lệch tĩnh của Map

"Bản đồ chỉnh cho đường khô, vậy ra đường trơn thì sao? Khi giữ cua, mô-men tay lái cộng trợ lực của bản đồ phải bằng mô-men phản lực. Cùng một khúc cua, đường trơn làm phản lực giảm, thì mô-men tay lái giảm theo một lượng bằng độ giảm đó chia cho một cộng độ dốc bản đồ. Độ dốc đã bị chặn ở K max nên lượng giảm này không bao giờ về 0. Ví dụ ở 60 km/h và 0.3 g, hệ số bám giảm từ 0.8 xuống 0.35 thì bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 % so với mục tiêu. Trên hình, đường chấm nằm dưới đường mục tiêu màu đen là vì vậy. Còn đường liền vọt lên ở cua gắt là do bản đồ cấp thiếu vì độ dốc bị chặn. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa."

## Slide 38. Chỉ tiêu hiệu chỉnh

"Em chấm mỗi bộ tham số bằng hai điểm. R là sai số bám: sai số mô-men chia cho mục tiêu, tính riêng cho ba nhóm giữ cua, đánh lái và đổi mặt đường, rồi lấy trung bình nhân để ba nhóm có trọng số ngang nhau. R nhỏ là tay lái sát mục tiêu. S là độ ồn: phần dao động nhanh trên 5 Hz của mô-men trợ lực, nhanh hơn thao tác của người lái nên chỉ gây rung. S nhỏ là trợ lực êm. Hai điểm này kéo ngược nhau: phản hồi càng mạnh thì bám càng sát, nhưng nhiễu cảm biến cũng bị phóng to theo. Ngoài ra em xét riêng sai lệch lớn nhất khi giữ cua. Mỗi bộ tham số chạy với năm chuỗi nhiễu rồi lấy trung bình."

## Slide 39. Chỉ tiêu đánh giá

"Em dùng ba chỉ tiêu. E RMS là sai số bám của cả bài, đơn vị N·m. Epsilon w là độ lệch lúc giữ cua, tính theo phần trăm của mục tiêu và có dấu. Xin quý Thầy Cô để ý dấu này: dương là tay lái nặng hơn mục tiêu, âm là nhẹ hơn, tức là trợ lực thừa. Yêu cầu là không quá 10 %, đây là thước đo của đề án, chưa phải kết luận về cảm giác lái. Độ ồn S thì định nghĩa như phần hiệu chỉnh."

## Slide 40. So sánh cấu trúc ba bộ điều khiển

"Giới hạn trợ lực, động cơ và cảm biến dùng chung, nên khác biệt ở kết quả chỉ đến từ cách tính lệnh trợ lực."

## Slide 41. Tham số của ba bộ điều khiển

"Phần bản đồ của Map và MapPID trùng nhau vì MapPID giữ nguyên bản đồ. Thời gian vi phân 23.3 ms nằm sát cận dưới 20 ms của miền tìm, nên kết quả chọn có phụ thuộc miền tìm. Đây là bộ tốt nhất theo quy tắc của đề án, trong miền tìm này."

## Slide 42. Ảnh hưởng của ma sát khô cột lái

"Bảng trái trả lời vì sao Map lệch 26.2 % khi hiệu chỉnh. Ma sát làm cột lái về cân bằng chậm, nên giữ cua càng lâu thì độ lệch càng nhỏ, về sát mức 5.73 % của phân tích tĩnh. Bảng phải cho thấy nếu bỏ ma sát ở cả ba bộ thì MapPID vẫn giảm sai số nhiều lần so với Map. Độ lệch của Map cũng phụ thuộc hệ số làm trơn c của mô hình ma sát: 6.0 % khi c bằng 30 và 75.7 % khi c bằng 1000."

## Slide 43. Ảnh hưởng của giới hạn trợ lực

"Khi thay bảng giới hạn bằng một trần phẳng 40 N·m, sai số cả kịch bản của PID và MapPID giảm khoảng một nửa hoặc hơn. Tức là phần lớn sai số của hai bộ này nằm ở vài đoạn quá độ khi lệnh chạm giới hạn, ví dụ ở STEADY một giây duy nhất chiếm 81 % tổng bình phương sai số. Khi đó lợi thế của MapPID ở SLIP cũng không còn."

## Slide 44. Kết quả đầy đủ trên ba kịch bản

"Độ lệch chuẩn tính trên năm chuỗi nhiễu của cùng một xe, nên cho biết kết quả ổn định trước nhiễu, không phải biến thiên giữa các xe."

## Slide 45. Độ nhạy đầy đủ theo cánh tay đòn

"Độ lệch giữ cua của PID và MapPID không đổi, nhưng sai số cả kịch bản SLIP tăng khi cánh tay đòn dài ra, tới khoảng ba lần khi e c tăng 50 %, vì bảng giới hạn trợ lực được tính cho giá trị danh định. Các mức này chỉ để xem độ nhạy, không phải dải đo trên xe."

## Slide 46. Chi tiết đối chiếu với xe Golf VII

"Kênh gia tốc ngang và kênh tốc độ quay của xe tự lệch thang nhau khoảng 8 đến 15 %, nên bộ thông số đề án tốt hơn ở kênh này nhưng kém hơn ở kênh kia. Dải trên 0.2 g chỉ có 44 giây. Dữ liệu không ghi trạng thái mặt đường, đề án giả thiết là đường khô."

## Slide 47. Trễ của hệ thử vi điều khiển

"Trễ D tính từ lúc lấy mẫu mô-men tới lúc lệnh tính từ mẫu đó tác dụng lên xe mô phỏng. Phần lớn là trễ đường truyền và chờ nhịp của hệ thử, thời gian tính trên chip chỉ 0.01 ms. Mô phỏng với trễ cố định tới 10 ms thì cả ba bộ vẫn ổn định và giữ thứ hạng sai số bám."

## Slide 48. Sai số bám trên vi điều khiển và trong mô phỏng

"Phép thử này chỉ dùng một chuỗi nhiễu nên số khác chút ít so với trung bình năm chuỗi ở phần đánh giá. Sai số tăng nhẹ do trễ của hệ thử. Thứ hạng ba bộ giữ nguyên."

## Slide 49. Mô-men lái mục tiêu gần giới hạn bám

"Khi hệ số bám giảm mà góc lái giữ nguyên, gia tốc ngang giảm nên mục tiêu giảm theo, tay lái vẫn nhẹ đi một phần. Nhưng khi lốp gần giới hạn bám mà người lái đánh thêm lái, gia tốc ngang không tăng nữa, mục tiêu đứng yên, nên cảm giác nhẹ tay báo sắp trượt có thể bị che. Đề án chưa khảo sát vùng này."
