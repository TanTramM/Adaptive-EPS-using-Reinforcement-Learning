# Lời nói (script thuyết trình)

File slide: `PPT_main.pptx`. Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.

# Vấn đề, khảo sát, bài toán

## Slide 1. Trang bìa

"Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày đề án về bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, do thầy Phùng Thanh Huy hướng dẫn."

## Slide 2. Trợ lực thừa trên đường trơn

"Khi xe vào cua, mặt đường đẩy ngược lên vô-lăng. Động cơ điện trên cột lái gánh bớt một phần, tay người lái chịu phần còn lại. Động cơ gánh bao nhiêu thì tra từ một bản đồ trợ lực, chỉnh sẵn cho đường khô. Khi đường trơn, lực đẩy ngược giảm. Bản đồ không có tín hiệu nào báo đường trơn, nên vẫn giúp nhiều hơn mức cần. Vô-lăng nhẹ đi bất thường, người lái dễ đánh lái quá tay trong khúc cua. Hiện tượng này gọi là trợ lực thừa. Vậy chỉnh lại bản đồ có hết không?"

## Slide 3. Vì sao bản đồ không tự sửa được

"Câu trả lời là không hết được. Khi tay lái nhẹ đi, bản đồ cũng giảm trợ lực theo, nhưng chỉ bù được một phần. Ví dụ ở 60 km/h, khi hệ số bám giảm từ 0.8 xuống 0.35, bản đồ bù được 85 %, phần còn lại làm tay lái nhẹ đi 5.6 %. Muốn bù nhiều hơn thì bản đồ phải dốc hơn, mà dốc hơn thì hệ lái dễ rung và nhiễu bị phóng to. Nghĩa là đây là giới hạn của chính cách làm bằng bản đồ, không phải do chỉnh chưa khéo. Nhưng bản đồ cũng là phần đã tốn nhiều công chỉnh trên xe, nên em muốn giữ lại. Vậy các nghiên cứu trước đã làm thế nào?"

## Slide 4. Các hướng nghiên cứu đã có

"Có ba hướng chính. Hướng thứ nhất chỉnh trợ lực theo mặt đường, bằng nhiều bản đồ hoặc cộng thêm dòng bù, nhưng phải nhận dạng mặt đường hoặc ước lượng hệ số bám. Hướng thứ hai dùng điều khiển mờ, tập trung vào ổn định, chưa nhắm vào phần lệch do đường trơn. Hướng thứ ba đưa mô-men tay lái vào vòng kín, gần với đề án nhất. Tuy nhiên các công trình này hoặc bám theo chính bản đồ, hoặc bỏ hẳn bản đồ."

## Slide 5. Khoảng trống và bài toán

"Như vậy, trong các tài liệu em đã khảo sát, còn thiếu ba điều: một cách không cần biết hệ số bám; một cách vừa giữ bản đồ vừa có mục tiêu lái riêng; và một phép so công bằng giữa các kiểu điều khiển trên đường trơn. Từ đó em đặt bài toán: giữ mô-men tay lái sát mức người lái ưa thích khi mặt đường thay đổi, không dùng hệ số bám và không sửa bản đồ. Mức ưa thích này lấy từ một bảng đã công bố, tra theo vận tốc và gia tốc ngang, hai đại lượng đo được sẵn trên xe."

# Phương pháp

## Slide 6. Đề xuất MapPID

"Đề xuất của em là giữ nguyên bản đồ và khâu bù làm phần trợ lực nền, rồi mắc thêm một nhánh PID song song. Nhánh này so mô-men tay lái đo được với mục tiêu, còn lệch thì còn sửa. Có ba trường hợp. Chỗ nào bản đồ đã đúng thì PID gần như không làm gì. Đường trơn thì PID tự rút bớt đúng phần trợ lực thừa. Còn ở cua gắt, bản đồ bị chặn độ dốc nên cấp thiếu, thì PID bù thêm. Vì chỉ nhìn vào độ lệch ở tay lái, nó không cần biết nguyên nhân là đường trơn hay do bản đồ."

## Slide 7. Bên trong hai nhánh

"Nhánh bản đồ có hai điểm chính. Độ dốc bị chặn để hệ không rung. Sau bản đồ là khâu bù: sớm pha đưa lệnh đi trước để hãm dao động cột lái, trễ pha làm nhỏ nhiễu. Nhánh PID khác PID thường ở ba chỗ. Một, vi phân chỉ lấy trên mô-men đo, nên mục tiêu nhảy thì lệnh không giật. Hai, vi phân có lọc nên nhiễu không bị phóng to quá mức. Ba, khi động cơ chạm giới hạn thì tích phân không cộng dồn. Vậy làm sao biết cách này hơn thật?"

# Thực hiện và kết quả

## Slide 8. Mô hình và cách so sánh

"Việc thứ nhất, em dựng mô hình xe phi tuyến gồm ba cụm nối vòng: cột lái, lốp và thân xe. Đường màu đỏ cho thấy hệ số bám đi vào lốp, làm phản lực thay đổi, rồi truyền lên tay lái. Trên cùng chiếc xe này em so ba bộ: Map chỉ có bản đồ, PID thay hẳn bản đồ, và MapPID là đề xuất. Có bộ PID đứng riêng để biết giữ lại bản đồ thì được gì và mất gì."

## Slide 9. Chọn tham số công bằng

"Việc thứ hai là chọn tham số. Cả ba bộ dùng chung một bài lái 140 giây và một quy tắc: loại các bộ dễ mất ổn định, rồi lấy bộ cân bằng nhất giữa bám sát và êm, tức tích J nhỏ nhất. MapPID có J là 2.01, so với 2.51 của PID và 5.31 của Map. Riêng Map không có điểm nào giữ cua lệch dưới 10 % trên bài này, nên em chọn theo điều kiện ổn định. Sau bước này tham số được khóa lại và đem sang các bài lái mới."

## Slide 10. Kết quả trên đường trơn

"Đây là kết quả quan trọng nhất. Xe giữ cua ở 60 km/h, góc vô-lăng không đổi, mặt đường trơn dần. Tay lái của Map nhẹ dần so với mục tiêu: 1.5 %, rồi 6.4 %. PID và MapPID lệch không quá 0.16 %. Khi đi qua một vũng nước dài 2 giây, tính trung bình lúc quá độ, Map nhẹ hơn 12.6 %, hai bộ kia dưới 1 %. Em xin nói rõ: ở hai bậc giữ cua, Map vẫn nằm trong mốc 10 %, nhưng đường càng trơn thì càng lệch và bản đồ không tự hết được. Em cũng chỉ xét các bậc mà xe còn giữ được cua."

## Slide 11. Kết quả khi giữ cua và đánh lái nhanh

"Hai bài lái còn lại là giữ cua trên đường khô và đánh lái liên tục. So với Map, MapPID giảm sai số bám 4.2 lần và 6.5 lần. Khoảng một nửa sai số của Map là do ma sát khô ở cột lái; khi bỏ ma sát ở cả ba bộ, MapPID vẫn giảm được khoảng 3.4 lần. Đổi lại trợ lực ồn hơn Map. So với PID, MapPID êm hơn 8.9 % và 15.1 %. Sai số bám ngang nhau khi giữ cua, nhưng khi đánh lái nhanh thì MapPID kém 10.9 %, vì nhánh PID của nó có độ lợi nhỏ hơn."

## Slide 12. Kiểm tra độ tin cậy

"Việc cuối là kiểm lại. Một, em đổi thông số lốp mà đề án phải tự chọn: cánh tay đòn tăng 25 % thì Map lệch từ 9.5 % lên hơn 54 %, còn MapPID vẫn 0.64 %. Hai, em đối chiếu với số đo công khai của một xe Golf VII: có lốp thì sai 20.6 %, bỏ lốp thì sai 67.5 %, nên phần lốp là cần thiết. Ba, em chạy mã C trên vi điều khiển STM32: hơn một triệu rưỡi nhịp không lỡ nhịp nào, tính lâu nhất 15 micrô giây trong chu kỳ 1 mili giây."

# Kết quả tổng thể, hạn chế, tương lai

## Slide 13. Kết quả tổng thể và ý nghĩa

"Quay lại đúng ba điều còn thiếu lúc đầu. Không cần biết hệ số bám: tay lái vẫn lệch không quá 0.16 % khi giữ cua trên đường trơn. Vừa giữ bản đồ vừa có mục tiêu riêng: sai số giảm 4.2 và 6.5 lần mà bản đồ không sửa gì. Có phép so chung: PID một mình cũng bám tốt, còn MapPID êm hơn và giữ được bản đồ. Về ý nghĩa, cách này thêm được vào bộ điều khiển sẵn có bằng phần mềm, dùng các tín hiệu đã có trên xe, không cần khâu nhận dạng mặt đường."

## Slide 14. Hạn chế và hướng phát triển

"Đề án còn hạn chế. Kết quả mới dừng ở mô phỏng với một bộ thông số xe và chạy mã trên vi điều khiển, chưa thử trên hệ lái thật. Chưa có người lái trong vòng. Và gần giới hạn bám, giữ tay lái đúng mục tiêu có thể che mất dấu hiệu lốp sắp trượt. Hướng tiếp theo là nhận dạng một xe cụ thể rồi thử trên bàn thử phần cứng, đưa mô hình người lái vào, và chỉnh lại nhánh PID cho thao tác nhanh."

## Slide 15. Cảm ơn

"Em xin cảm ơn quý Thầy Cô đã lắng nghe. Em kính mời Hội đồng đặt câu hỏi ạ."

# Dự phòng

## Slide 16. Mô-men lái mục tiêu

"Dùng khi hỏi mục tiêu lấy ở đâu, vì sao 10 %. Bảng của Li và Xia cho biết người lái thích vô-lăng nặng bao nhiêu theo vận tốc và gia tốc ngang. Mốc 10 % thấp hơn chênh lệch nhỏ nhất người lái nhận ra được trong phép đo tĩnh của Deborne, nên là thước đo của đề án, chưa phải kết luận về cảm giác lái."

## Slide 17. Phương trình và thông số mô hình

"Dùng khi hỏi về mô hình. Hệ số bám đi vào lốp ở hai chỗ: đỉnh lực ngang và vệt lốp. Đường trơn thì cánh tay đòn ngắn lại nên phản lực giảm. Mô hình thân xe chỉ đúng khi góc trượt nhỏ, không dùng khi xe đã trượt."

## Slide 18. Khâu bù và luật điều khiển PID

"Dùng khi hỏi sâu về thuật toán. Khâu sớm pha đưa lệnh đi trước để hãm dao động cột lái nhưng phóng to nhiễu, khâu trễ pha kéo nhiễu xuống. Khi giữ yên vô-lăng, khâu bù giữ đúng giá trị bản đồ. Vi phân chỉ trên mô-men đo: nếu lấy trên cả sai số, một nấc nhảy 0.2 N·m của mục tiêu sinh xung lệnh khoảng 6 N·m."

## Slide 19. Cách chọn và giá trị tham số

"Dùng khi hỏi tham số chọn thế nào. Các ngưỡng là lựa chọn của đề án và áp dụng giống nhau cho cả ba bộ. T d của PID và MapPID nằm sát cận dưới của miền tìm."

## Slide 20. Kết quả chi tiết và vai trò của ma sát khô

"Dùng khi hỏi vì sao Map lệch nhiều. Ma sát khô làm cột lái về cân bằng chậm: giữ cua 2 giây thì lệch 25.4 %, giữ 4 giây còn 5.9 %. Map trong đề án chưa có khối bù ma sát như bộ điều khiển thương mại. Năm chuỗi nhiễu cho biết kết quả ổn định trước nhiễu, không phải giữa các xe."
