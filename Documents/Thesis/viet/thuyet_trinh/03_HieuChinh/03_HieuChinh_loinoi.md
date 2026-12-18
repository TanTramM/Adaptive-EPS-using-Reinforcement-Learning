# 03 Hiệu chỉnh: lời nói (script thuyết trình)

File slide: `03_HieuChinh.pptx` (slide 12-15, khoảng 4 phút). Thứ tự: quy trình và CALIB → chỉ tiêu và ràng buộc → mặt Pareto → tham số chọn được và độ lệch 26.2 % của Map. Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 12. Quy trình hiệu chỉnh và kịch bản CALIB (1 phút)

"Cả ba bộ đi qua cùng một quy trình. Em quét tham số trên lưới, loại nhanh những bộ không ổn định bằng mô hình tuyến tính hóa, rồi mô phỏng những bộ còn lại trên một kịch bản hiệu chỉnh tên là CALIB, mỗi bộ chạy năm chuỗi nhiễu. Từ đó lập mặt Pareto giữa sai số bám và độ ồn, thử thêm nhiễu loạn, và chọn một điểm theo cùng một quy tắc. Tham số khóa xong mới đem đánh giá trên các kịch bản khác hẳn, với chuỗi nhiễu khác hẳn. Map có hai biến chỉnh, PID và MapPID mỗi bộ bốn biến; ở MapPID bản đồ lấy nguyên của Map, chỉ chỉnh nhánh PID. CALIB dài 140 s, gồm chín khối vận tốc từ 20 đến 100 km/h. Trong mỗi khối có các bậc giữ cua từ 0.1 đến 0.3 g, từ 40 km/h có thêm đánh lái hình sin chu kỳ 2 s và 1 s, và ở 60 km/h có một bậc hệ số bám giảm từ 0.8 xuống 0.35 rồi trở lại. Tổng cộng 68 cửa sổ chấm điểm, chia thành ba nhóm: giữ cua, lái liên tục và đổi mặt đường. Kịch bản này chỉ dùng để chọn tham số, không dùng để chấm kết quả cuối."

## Slide 13. Chỉ tiêu và ràng buộc (1 phút)

"Có hai chỉ tiêu ngược nhau. R là sai số bám tính theo phần trăm mục tiêu, cho từng nhóm static, dyn và mu, rồi gộp bằng trung bình nhân. Em dùng trung bình nhân vì nhóm mu chỉ dài 4 s so với 87 s của nhóm dyn; nếu cộng thì nhóm mu gần như không có tiếng nói. S là độ ồn, tức phần mô-men trợ lực dao động nhanh hơn 5 Hz, phần mà người lái cảm thấy như rung. Độ lợi cao thì bám tốt nhưng ồn hơn. Ngoài ra bộ tham số phải giữ cua lệch không quá 10 %, cùng mốc với chỉ tiêu đánh giá. Về ràng buộc có ba lớp: điều kiện cấu trúc, ổn định trên 68 mô hình tuyến tính hóa với dự trữ pha tối thiểu 30 độ và dự trữ độ lợi tối thiểu 2, và một phép thử phi tuyến là nhân đôi độ lợi động cơ hoặc thêm 1 ms trễ, trong đó sai số R không được tăng quá hai lần."

## Slide 14. Mặt Pareto và điểm chọn (50 giây)

"Trên hình, mỗi chấm là một bộ tham số đã mô phỏng. Mặt safe chỉ có các điều kiện ổn định, mặt full thêm điều kiện giữ cua 10 %. Em chọn trên mặt full theo tích R nhân S nhỏ nhất, vòng tròn đen trên hình. Em dùng tích vì nó không phụ thuộc đơn vị và không cần đặt trọng số: giảm R 10 % có giá trị như giảm S 10 %. Bảng bên phải cho thấy một điều quan trọng: Map có 17 bộ giữ cua đạt 10 %, nhưng cả 17 đều trượt phép thử phi tuyến, nên mặt full của Map rỗng và Map phải chọn trên mặt safe. PID và MapPID thì có 31 và 22 điểm trên mặt full."

## Slide 15. Tham số chọn được và vì sao Map lệch 26.2 % (1 phút 10 giây)

"Sau khi chọn, MapPID có sai số bám nhỏ nhất, Map êm nhất nhưng lệch giữ cua tới 26.2 %. Con số này lớn hơn nhiều so với 5.73 % mà phân tích tĩnh dự báo, nên em chạy thêm để tìm nguyên nhân. Bỏ ma sát khô thì còn 6 %, sát mức tĩnh. Kéo dài đoạn giữ cua từ 2 s lên 4 s thì cũng về 5.9 %. Nghĩa là ma sát khô làm cột lái hồi về cân bằng chậm, hằng số thời gian khoảng 1.4 s, ngang với đoạn giữ 2 s, nên lúc đo thì Map chưa kịp về. Phần do bản đồ chỉ khoảng 6 %, dưới ngưỡng 10 %. PID và MapPID có khâu tích phân nên tự bù ma sát mà không cần biết trước giá trị của nó. Em cũng lưu ý T_d của hai bộ phản hồi nằm sát cận dưới 20 ms của miền tìm, nên kết quả phụ thuộc có điều kiện vào biên này."
