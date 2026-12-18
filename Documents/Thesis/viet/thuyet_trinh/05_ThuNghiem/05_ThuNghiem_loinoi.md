# 05 Thử nghiệm: lời nói (script thuyết trình)

File slide: `05_ThuNghiem.pptx` (slide 20-22, khoảng 2 phút 40 giây, không có slide bìa). Nối tiếp phần 04 (slide 16-19), sau phần này là kết luận. Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 20. Nguyên nhân chênh lệch giữa các bộ (1 phút)

"Ngoài các kịch bản chính, em làm thêm một số phép thử để kiểm nguyên nhân, không dùng để chọn tham số. Thứ nhất, khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát khô của cột lái mà khâu tích phân tự bù. Cột xanh là tỉ số sai số của Map so với MapPID: 4.24, 3.51 và 6.54 lần. Bỏ ma sát khô ở cả ba bộ thì còn 3.46, 2.32 và 3.38 lần. MapPID vẫn tốt hơn Map nhiều lần, nhưng em nói thẳng là một phần lợi thế không đến từ hệ số bám. Thứ hai, khi tắt nhánh bản đồ thì MapPID ở WEAVE vẫn kém PID 13.0 %, nên khoảng kém là do độ lợi nhánh PID nhỏ hơn, 2.08 so với 2.90. Thứ ba, lợi thế 4.6 % ở SLIP gắn với các đoạn lệnh chạm giới hạn trợ lực; nâng giới hạn lên 40 N·m thì hai bộ ngang nhau. Cuối cùng, cho lệnh trễ tới 10 ms trong mô phỏng thì cả ba vẫn ổn định."

## Slide 21. Độ nhạy theo cánh tay đòn của lốp (40 giây)

"Vệt lốp t₀ và phần cơ khí e_c của cánh tay đòn là hai kích thước em tự chọn, vì không có số đo. Em đổi từng đại lượng một, thêm bớt 25 và 50 %, rồi chạy lại ba kịch bản. Biểu đồ là độ lệch giữ cua lớn nhất của ba bộ. Map rất nhạy: chỉ cần tăng 25 % là lệch hơn 54 %, tăng 50 % thì khoảng 100 %, vì bản đồ chỉ nhận mô-men xoắn và vận tốc nên không biết mô-men phản lực đã đổi. Giảm 50 % thì Map cũng vượt ngưỡng 10 %, ở 13.7 và 13.4 %. PID và MapPID không đổi, 0.70 và 0.64 %, vì khâu tích phân tự bù. Thứ hạng ba bộ giữ nguyên ở mọi biến thể. Một lưu ý: sai số toàn kịch bản của PID và MapPID vẫn tăng khi cánh tay đòn dài hơn, vì động cơ chạm giới hạn trợ lực thường hơn."

## Slide 22. Dữ liệu xe thật và chạy trên vi điều khiển (1 phút)

"Em có hai phần kiểm thêm ngoài mô phỏng. Thứ nhất, em đối chiếu phần lốp và thân xe với bộ số đo công khai của một xe Volkswagen Golf VII trên đường khô. Ở dải 0.1 đến 0.4 g, sai số chuẩn hóa của gia tốc ngang là 20.6 % với thông số nhận dạng trên xe, 35.2 % với thông số của luận văn, và 67.5 % nếu bỏ lốp. Mô hình có lốp bám số đo tốt hơn hẳn, nhưng độ cứng lốp nhận dạng chỉ bằng 40 đến 47 % bộ thông số của luận văn, nên bộ thông số mô phỏng không đại diện cho xe này. Dữ liệu không có mô-men trợ lực và không có mặt trơn nên chưa đối chiếu được cột lái. Thứ hai, em viết mã C cho ba bộ và chạy trên vi điều khiển STM32F411, nối với mô hình xe trên máy tính. Trong 15 lần chạy, 1 501 408 nhịp 1 ms, chip không lỡ nhịp nào, thời gian tính lớn nhất 15.1 micro giây. Với trễ đo được 2.1 đến 2.8 ms, thứ hạng ba bộ theo sai số bám giữ như mô phỏng. Đây là thử nghiệm bộ xử lý trong vòng mô phỏng, chưa phải bàn thử phần cứng hay xe thật."
