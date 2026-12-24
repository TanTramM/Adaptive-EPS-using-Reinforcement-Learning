# 00 Đặt vấn đề và đề xuất: lời nói (script thuyết trình)

File slide: `00_DatVanDe_DeXuat.pptx` (slide 1-6, có trang bìa). Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.

## Slide 1. Trang bìa

"Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày luận văn về bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."

## Slide 2. Hệ thống lái và trợ lực lái

"Trước hết em xin giới thiệu ngắn về hệ thống lái. Khi người lái xoay vô-lăng, chuyển động đi qua cột lái xuống cơ cấu bánh răng thanh răng rồi bẻ hai bánh trước. Ngược lại, mặt đường tác dụng lên bánh xe và đẩy ngược lên vô-lăng, nhờ vậy người lái cảm nhận được mặt đường. Vô-lăng phải nhẹ khi đỗ xe hay chạy chậm, nhưng phải đủ nặng khi chạy nhanh. Vì thế phần lớn xe du lịch hiện nay có một động cơ điện đánh lái cùng người lái, gọi là trợ lực lái điện. Luận văn xét loại đặt động cơ ngay trên cột lái."

## Slide 3. Hệ thống trợ lực điện cột lái

"Đây là một cụm cột lái thật, với động cơ trợ lực ở bên phải. Khi xe vào cua, mô-men mặt đường đẩy ngược lên cột lái em gọi là mô-men phản lực. Động cơ gánh bớt một phần, phần còn lại là phần người lái cảm nhận trên tay. Động cơ gánh bao nhiêu thì bộ điều khiển tra từ một bản đồ trợ lực, dựa vào lực tay đo được trên cột lái và vận tốc xe. Bản đồ này được chỉnh sẵn cho đường khô."

## Slide 4. Trợ lực thừa khi mặt đường trơn

"Vấn đề xuất hiện khi đường trơn. Hàng trên là lúc đường khô: động cơ và người lái chia nhau mô-men phản lực. Hàng dưới là lúc đường trơn: mô-men phản lực giảm đi. Bản đồ không có tín hiệu nào báo đường trơn, nó chỉ thấy lực tay nhỏ đi nên giảm trợ lực một phần, không đủ. Kết quả là vô-lăng nhẹ đi bất thường, và người lái dễ đánh lái quá tay trong khúc cua. Đó là hiện tượng trợ lực thừa. Vậy vô-lăng nặng bao nhiêu mới là đúng?"

## Slide 5. Mô-men lái mục tiêu

"Em lấy mốc từ một bảng đã công bố, cho biết người lái thích vô-lăng nặng bao nhiêu. Xe càng nhanh, cua càng gắt thì vô-lăng càng nên nặng. Giá trị này là mô-men lái mục tiêu, và chỉ cần hai đại lượng đo được sẵn trên xe là vận tốc và gia tốc ngang. Từ đó em đặt ra yêu cầu: khi giữ cua trên đường trơn, vô-lăng không được lệch khỏi mục tiêu quá 10 %. Mốc này thấp hơn mức chênh lệch nhỏ nhất mà người lái nhận ra được trong phép đo em tham khảo."

## Slide 6. Cấu trúc đề xuất MapPID

"Đề xuất của luận văn là giữ nguyên bản đồ và khâu bù đã chỉnh trên xe, rồi mắc thêm một nhánh PID song song. Nhánh này so mô-men đo trên tay lái với mục tiêu, còn lệch thì còn sửa, nên không cần biết mặt đường trơn cỡ nào. Em gọi cấu trúc này là MapPID. Để biết giữ bản đồ được gì và mất gì, em so nó với hai bộ khác: Map, tức chỉ có bản đồ như trên xe hiện nay, và PID thay hẳn bản đồ. Ba bộ chạy trên cùng mô hình xe và chọn tham số theo cùng một cách. Muốn so được thì trước hết cần một mô hình xe, đó là phần tiếp theo."
