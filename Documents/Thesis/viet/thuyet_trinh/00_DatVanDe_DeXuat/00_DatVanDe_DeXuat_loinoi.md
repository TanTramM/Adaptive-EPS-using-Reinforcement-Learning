# 00 Đặt vấn đề và đề xuất giải pháp: lời nói (script thuyết trình)

File slide: `00_DatVanDe_DeXuat.pptx` (slide 1-5, khoảng 3.5 phút). Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 1. Trang bìa (15 giây)

"Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày luận văn về bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."

## Slide 2. Hệ thống lái trợ lực điện kiểu cột lái (40 giây)

"Trên xe du lịch, động cơ điện của hệ trợ lực thường gắn ngay trên cột lái như ảnh này. Bộ điều khiển đo mô-men trên thanh xoắn, tức lực tay người lái, và vận tốc xe, rồi tra một bảng gọi là bản đồ trợ lực để ra mô-men động cơ cần cấp. Bản đồ này được chỉnh trên xe thật cho đường khô. Điểm em muốn nhấn là bản đồ chỉ biết hai đại lượng đó, nó không biết mặt đường đang khô hay trơn."

## Slide 3. Trợ lực thừa khi mặt đường trơn (1 phút)

"Khi xe vào cua, mặt đường đẩy ngược lên cột lái một mô-men phản lực T_r. Ở trạng thái đứng yên, mô-men người lái cảm nhận bằng T_r trừ mô-men trợ lực. Khi đường trơn, T_r giảm. Bản đồ có giảm trợ lực theo, nhưng chỉ bù được một phần, nên mô-men trên tay lái giảm xuống, vô-lăng nhẹ đi bất thường. Hiện tượng này gọi là trợ lực thừa. Người lái ít kinh nghiệm dễ đánh lái quá tay ở khúc cua. Các nghiên cứu trước giải quyết theo ba hướng. Hướng thứ nhất đổi bản đồ theo mặt đường, nhưng phải ước lượng được hệ số bám. Hướng thứ hai dùng phản hồi mô-men để thay hẳn bản đồ, nên bỏ mất phần đã chỉnh sẵn trên xe. Hướng thứ ba có PID nhưng lại bám theo chính đầu ra của bản đồ."

## Slide 4. Ý tưởng MapPID (50 giây)

"Luận văn đề xuất cấu trúc MapPID. Bản đồ và khâu bù của xe giữ nguyên, vẫn cấp phần trợ lực nền. Em mắc thêm một nhánh PID song song. Nhánh này so mô-men đo trên thanh xoắn với một mô-men lái mục tiêu, là mô-men mà người lái nên cảm nhận ở vận tốc và gia tốc ngang hiện tại. Phần sai lệch nào bản đồ không tự khử được thì khâu tích phân của PID khử. Mục tiêu chỉ cần vận tốc và gia tốc ngang, hai tín hiệu có sẵn trên xe, nên không cần biết hệ số bám."

## Slide 5. Mục tiêu và cách đánh giá (40 giây)

"Để biết giữ bản đồ được gì và mất gì, em so MapPID với hai bộ còn lại: Map là bản đồ cộng khâu bù như trên xe hiện nay, PID là phản hồi mô-men thay hẳn bản đồ. Cả ba chạy trên cùng một mô hình và được chọn tham số theo cùng một quy trình. Thước đo chính là độ lệch có dấu giữa mô-men tay lái và mục tiêu, tính theo phần trăm, ở các đoạn giữ cua khi hệ số bám giảm. Bộ nào giữ độ lệch này không quá 10 % thì đạt. Mốc 10 % lấy từ ngưỡng phân biệt mô-men của Deborne: người lái nhận ra chênh lệch từ khoảng 10 đến 18 %, nên 10 % là mức người lái gần như không phân biệt được. Phần còn lại em trình bày theo thứ tự trên màn hình."
