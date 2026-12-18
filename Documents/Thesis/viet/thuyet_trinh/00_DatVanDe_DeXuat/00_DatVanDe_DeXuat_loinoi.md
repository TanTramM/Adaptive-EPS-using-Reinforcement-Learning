# 00 Đặt vấn đề và đề xuất giải pháp: lời nói (script thuyết trình)

File slide: `00_DatVanDe_DeXuat.pptx` (slide 1-3, khoảng 2.75 phút). Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 1. Trang bìa (15 giây)

"Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày luận văn về bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."

## Slide 2. Trợ lực thừa khi mặt đường trơn (1 phút 15 giây)

"Trên xe du lịch, động cơ điện của hệ trợ lực thường gắn ngay trên cột lái như ảnh này. Bộ điều khiển đo mô-men trên thanh xoắn, tức lực tay người lái, và vận tốc xe, rồi tra bản đồ trợ lực để ra mô-men động cơ cần cấp. Bản đồ này chỉnh sẵn cho đường khô và không biết mặt đường đang khô hay trơn. Khi xe vào cua, mặt đường đẩy ngược lên cột lái một mô-men phản lực T_r, và ở trạng thái ổn định người lái cảm nhận T_r trừ mô-men trợ lực. Khi đường trơn, T_r giảm. Bản đồ có giảm trợ lực theo nhưng chỉ bù được một phần, nên mô-men trên tay lái giảm, vô-lăng nhẹ đi bất thường. Hiện tượng này gọi là trợ lực thừa, người lái dễ đánh lái quá tay ở khúc cua."

## Slide 3. Đề xuất MapPID và mục tiêu (1 phút 15 giây)

"Luận văn đề xuất cấu trúc MapPID. Bản đồ và khâu bù của xe giữ nguyên, vẫn cấp phần trợ lực nền. Em mắc thêm một nhánh PID song song, so mô-men đo trên thanh xoắn với mô-men lái mục tiêu tính từ vận tốc và gia tốc ngang. Phần lệch nào bản đồ không tự khử được thì khâu tích phân của PID khử, và vì mục tiêu chỉ cần hai tín hiệu có sẵn trên xe nên không cần biết hệ số bám. Để biết giữ bản đồ được gì và mất gì, em so MapPID với Map như trên xe hiện nay và với PID thay hẳn bản đồ, cả ba trên cùng mô hình và cùng quy trình chọn tham số. Bộ nào giữ độ lệch mô-men tay lái so với mục tiêu không quá 10 % khi giữ cua trên đường trơn thì đạt; mốc 10 % là ngưỡng người lái bắt đầu nhận ra chênh lệch mô-men."
