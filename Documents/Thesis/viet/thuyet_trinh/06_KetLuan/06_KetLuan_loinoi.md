# 06 Kết luận: lời nói (script thuyết trình)

File slide: `06_KetLuan.pptx` (slide 23-24 chính, khoảng 1 phút; slide 25-32 dự phòng, chỉ mở khi được hỏi). Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.

## Slide 23. Kết luận, hạn chế, hướng phát triển (1 phút)

"Em xin tóm lại ba điều. Một, bản đồ có độ dốc hữu hạn thì không tự khử được trợ lực thừa, còn khâu tích phân thì khử được. Hai, với cùng một quy trình chọn tham số, MapPID giảm sai số bám của Map từ 3.5 đến 6.5 lần, đạt chỉ tiêu 10 % ở mọi bậc hệ số bám, mà không cần biết hệ số bám và không sửa bản đồ. Ba, so với PID thì MapPID êm hơn, còn sai số bám hơn hay kém tùy kịch bản. Hạn chế lớn nhất là mọi kết quả còn trên một bộ thông số mô phỏng, mới chạy đến mức PIL, chưa thử trên xe; bản đồ làm mốc cũng chưa có khối bù ma sát như ECU thương mại. Hướng tiếp theo là nhận dạng trên một xe cụ thể và thử trên bàn thử phần cứng, thêm kích thích nhanh hơn vào bước hiệu chỉnh, và làm nhánh PID thích nghi theo tải và hệ số bám."

## Slide 24. Cảm ơn (10 giây)

"Em xin cảm ơn quý Thầy Cô đã lắng nghe, kính mời Hội đồng đặt câu hỏi. Bài báo gửi Tạp chí Khoa học và Công nghệ hiện là bản thảo, chưa công bố."

## Slide 25. Dự phòng: câu hỏi thường gặp

"Slide này chỉ dùng khi hội đồng hỏi: mỗi câu trỏ tới slide dự phòng có số liệu. Câu trả lời đầy đủ nằm trong file lời nói."

## Slide 26. Dự phòng: vì sao Map lệch 26.2 % (câu 1)

"Cả ba bộ dùng chung quy trình chọn tham số. Phần lớn 26.2 % là ma sát khô của cột lái: khi bỏ ma sát còn 6.0 %, sát mức 5.73 % của tính toán tĩnh. Hằng số thời gian tắt dần c nhân T_f chia K bằng 1.4 s, cùng bậc với đoạn giữ 2 s, nên đây là độ lệch quá độ: giữ 3 s còn 11.1 %, giữ 4 s còn 5.9 %. Hệ số làm trơn c đổi từ 30 lên 1000 thì độ lệch của Map đi từ 6.0 đến 75.7 %, còn PID và MapPID không quá 3.6 %. Em nói thẳng là Map làm mốc chưa có khối bù ma sát như ECU thương mại."

## Slide 27. Dự phòng: thông số mô hình

"Bảng 3.2 của luận văn, ghi rõ nguồn. Các thông số cột lái lấy từ nhận dạng trên xe thật của Lee và cộng sự. Hệ số Magic Formula C và E là bộ giả định minh họa; vệt lốp, cánh tay đòn và tỉ số truyền lái do luận văn chọn."

## Slide 28. Dự phòng: tham số ba bộ

"Bảng 4.2. Sáu hàng đầu của Map và MapPID trùng khít vì MapPID giữ nguyên bản đồ và khâu bù. Nhánh PID chỉ có bốn tham số chỉnh: K_p, T_i, T_d và N; các hệ số còn lại suy từ bốn tham số này."

## Slide 29. Dự phòng: miền tìm kiếm và cửa sổ CALIB

"Bảng B.1 là cận tìm kiếm, bảng A.1 là các khối của CALIB với 68 cửa sổ chấm điểm. Em dùng lưới vì hàm mục tiêu có điểm gãy, và lưới cho kết quả tái lập được; tích R nhân S không phụ thuộc đơn vị."

## Slide 30. Dự phòng: giới hạn trợ lực và trễ (câu 2, 10, 12)

"Giới hạn trợ lực của luận văn suy từ nhu cầu giữ cua trên đường khô, 5.7 đến 9.8 N·m, thấp hơn động cơ thật. Với trần phẳng 40 N·m, sai số của PID và MapPID giảm khoảng một nửa, và lợi thế của MapPID so với PID ở SLIP không còn: chênh lệch −2.0 ± 1.9 %. Thứ hạng so với Map không đổi. Về trễ, hệ thử đo được 2.1 đến 2.8 ms; trong mô phỏng một seed, lệnh trễ tới 10 ms cả ba bộ vẫn ổn định, khoảng độ ồn giữa MapPID và PID giãn rõ từ 8 ms. Chip tính một bước lâu nhất 15.1 µs, không lỡ nhịp nào."

## Slide 31. Dự phòng: đối chiếu số đo Golf VII (câu 11)

"Em chỉ đối chiếu phần lốp và thân xe, với dữ liệu công khai của một xe Golf VII trên đường khô. Mô hình có lốp sai số 20.6 % ở gia tốc ngang, bộ thông số của luận văn 35.2 %, mô hình động học bỏ lốp 67.5 %. Dữ liệu không có mô-men trợ lực nên cột lái và T_r chưa đối chiếu được. Độ cứng lốp nhận dạng chỉ bằng 40 và 47 % bộ thông số luận văn, nên bộ thông số mô phỏng không phải của chiếc xe này."

## Slide 32. Dự phòng: mặt trái gần giới hạn bám (câu 9)

"Có thể. Gần giới hạn bám, gia tốc ngang không tăng nữa nên mục tiêu đứng yên và nhánh PID giữ tay lái không đổi, tín hiệu vô-lăng nhẹ báo sắp trượt có thể bị che. Luận văn chưa khảo sát vùng này; hướng xử lý là giới hạn biên độ bù hoặc dùng mục tiêu có xét độ bám."

## 13 câu hỏi hội đồng và ý trả lời

Số liệu đã đối chiếu với luận văn đã nộp. Số trong ngoặc là slide dự phòng chứa số liệu.

1. **"Map lệch 26 % có phải do em chọn Map yếu để MapPID trông tốt hơn?"**
   Ba bộ dùng chung quy trình chọn tham số. Không có bộ Map nào trong miền tìm kiếm vừa bền vững vừa giữ cua dưới 10 %, nên mặt full rỗng và Map phải chọn trên mặt safe. Phần lớn 26.2 % là ma sát khô của cột lái: khi T_f = 0 còn 6.0 %, khi giữ 4 s còn 5.9 %. Bỏ ma sát ở cả ba bộ thì MapPID vẫn giảm sai số của Map 2.3 đến 3.5 lần. Map làm mốc chưa có khối bù ma sát như ECU thương mại; luận văn nêu điều này ở mục 6.2. (Slide 26.)

2. **"Vậy MapPID có tốt hơn PID không?"**
   Không vượt trội nhất quán. MapPID êm hơn PID ở cả ba kịch bản (−8.9, −1.6, −15.1 %). Sai số bám thì ngang ở STEADY, tốt hơn 4.6 % ở SLIP, kém 10.9 % ở WEAVE. Khoảng kém ở WEAVE do K_p nhánh PID nhỏ hơn (2.08 so với 2.90), khi tắt bản đồ vẫn cao hơn PID 13.0 %. Lợi thế ở SLIP gắn với các đoạn chạm giới hạn trợ lực, vì với trần phẳng 40 N·m hai bộ ngang nhau. Ưu điểm thực tế của MapPID là giữ bản đồ đã hiệu chỉnh trên xe và chỉ thêm bốn tham số. (Slide 30.)

3. **"Sao không ước lượng hệ số bám như các nghiên cứu khác?"**
   Vì mục tiêu là không cần khâu nhận dạng mặt đường. Khâu tích phân khử sai lệch xác lập với mọi μ, theo (3.33).

4. **"Mô-men lái mục tiêu lấy từ đâu, có đáng tin không?"**
   Từ bảng mô-men vô-lăng người lái ưa thích của Li và Xia [13], có xu hướng khớp số đo trên xe [16]; chỉ cần vận tốc và gia tốc ngang sẵn có trên xe. Hạn chế: bảng tĩnh nhưng dùng làm giá trị đặt tức thời, và gia tốc ngang chịu ảnh hưởng của dốc ngang mặt đường (dốc 2 % tạo khoảng 0.02 g, ứng với T_ref từ 0.24 đến 0.72 N·m). (Slide 7.)

5. **"Mốc 10 % ở đâu ra?"**
   Từ ngưỡng phân biệt (JND) của Deborne [21]: 10.2 đến 18 % tùy mức mô-men và chiều quay. Luận văn lấy 10 %, thấp hơn mọi giá trị đo. Ngưỡng này đo khi xe đứng yên, nên đây là thước đo định lượng của luận văn, không phải kết luận về cảm giác lái.

6. **"Tại sao dùng tìm kiếm trên lưới mà không dùng GA, PSO, gradient?"**
   Hàm mục tiêu có điểm gãy không khả vi (vùng chết, bão hòa, điều kiện loại cứng), và lưới cho kết quả tái lập được. Em tìm lưới thô rồi mịn, sau đó đánh giá lại trên năm seed chung. (Slide 29.)

7. **"Tại sao chọn theo tích J = R · S?"**
   Tích không phụ thuộc đơn vị và không cần trọng số tùy ý: giảm 10 % R tương đương giảm 10 % S. Ngưỡng hòa 3 % là lựa chọn của luận văn. (Slide 29.)

8. **"Năm seed có ý nghĩa gì?"**
   Chỉ thay chuỗi nhiễu cảm biến trên cùng một xe, nên cho biết thứ hạng có ổn định trước nhiễu hay không, không đại diện cho các xe khác. Độ nhạy theo thông số xe được xét riêng ở mục 4.8, với t_0 và e_c.

9. **"Giữ T_s bằng mục tiêu có làm người lái mất cảm giác sắp trượt không?"**
   Có thể, gần giới hạn bám (mục 3.5.2). Khi μ giảm với góc lái giữ nguyên thì gia tốc ngang giảm nên vô-lăng vẫn nhẹ đi theo; nhưng khi lốp cận bão hòa mà đánh thêm lái thì tín hiệu này bị che. Luận văn chưa khảo sát; hướng xử lý là giới hạn biên độ bù hoặc mục tiêu có xét độ bám. (Slide 32.)

10. **"T_a,max chỉ 9.8 N·m, trong khi động cơ thật 40 đến 95 N·m?"**
   Giới hạn này suy từ nhu cầu đường khô của mô hình, dùng chung cho cả ba bộ. Với trần phẳng 40 N·m, sai số của PID và MapPID giảm khoảng một nửa, và lợi thế của MapPID so với PID ở SLIP không còn. Thứ hạng so với Map không đổi. (Slide 30.)

11. **"Mô hình đã kiểm tra trên xe thật chưa?"**
   Chỉ phần lốp và thân xe, với dữ liệu công khai Golf VII trên đường khô. Cột lái và T_r chưa đối chiếu được vì dữ liệu không có mô-men trợ lực. Bộ thông số mô phỏng không phải của Golf (độ cứng lốp nhận dạng chỉ bằng 40 và 47 %). (Slide 31.)

12. **"Trễ thật trên ECU lớn hơn thì sao?"**
   Trên hệ thử đo được 2.1 đến 2.8 ms. Trong mô phỏng một seed, trễ tới 10 ms cả ba bộ vẫn ổn định và giữ thứ hạng R, nhưng khoảng độ ồn giữa MapPID và PID giãn rõ từ 8 ms. Trễ thật trên ECU chạy nhiều tác vụ chưa được thử. (Slide 30.)

13. **"Tại sao PID mà không dùng điều khiển trượt, LQR, mờ?"**
   Trọng tâm là cấu trúc ghép song song vào bản đồ sẵn có, không phải tối ưu thuật toán phản hồi. PID đã dùng trong vòng mô-men EPS [3, 7], chỉ có bốn tham số và cài lên ECU dễ (tính một bước lâu nhất 15.1 µs trên STM32F411). Thay nhánh PID bằng bộ khác là hướng mở.
