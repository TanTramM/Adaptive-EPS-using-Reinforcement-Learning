# Flow thuyết trình bảo vệ (chờ Tân duyệt)

Người nghe được giả định là chưa biết gì về đề tài. Mỗi slide ghi ngắn gọn sẽ nói gì; câu in nghiêng là câu nối sang slide hoặc phần sau. 27 slide chính, nằm trong 20 phút. Chỉ nói ý chính, số chi tiết để trên slide. Duyệt xong flow mới sửa slide.

**Cả bài trong một câu:** bản đồ trợ lực trên xe không biết đường trơn nên vô-lăng bị nhẹ đi; đề án giữ bản đồ, thêm một nhánh PID để kéo vô-lăng về đúng độ nặng mong muốn, rồi so với hai cách còn lại.

## Vấn đề

| Slide | Nói gì |
|---|---|
| 1. Bìa | Chào hội đồng, tên mình, tên đề tài, thầy hướng dẫn. |
| 2. Hệ thống lái và trợ lực lái | Giới thiệu cho người chưa biết: xoay vô-lăng thì qua cột lái, thanh răng rồi bẻ bánh trước; mặt đường đẩy ngược lên nên người lái cảm nhận được đường. Vô-lăng cần nhẹ khi đỗ, đủ nặng khi chạy nhanh, nên xe có động cơ điện đánh lái cùng. Đề án xét loại đặt động cơ trên cột lái. |
| 3. Hệ thống trợ lực điện cột lái | Khi xe vào cua, mặt đường đẩy ngược lên vô-lăng. Động cơ điện gánh bớt một phần, tay người lái chịu phần còn lại. Động cơ gánh bao nhiêu thì tra từ một bản đồ chỉnh sẵn cho đường khô. |
| 4. Trợ lực thừa khi đường trơn | Đường trơn thì lực đẩy ngược giảm. Bản đồ không biết đường trơn, chỉ giảm trợ lực một phần, nên vẫn giúp quá mức cần. Vô-lăng nhẹ bất thường, người lái dễ đánh lái quá tay. *Vậy vô-lăng nặng bao nhiêu mới là đúng?* |

## Đề xuất

| Slide | Nói gì |
|---|---|
| 5. Mô-men lái mục tiêu | Có một bảng cho biết người lái thích vô-lăng nặng bao nhiêu, theo vận tốc và độ gắt của cua. Đề án lấy bảng này làm mục tiêu. Khi giữ cua trên đường trơn, lệch không quá 10 % là đạt, vì dưới mức đó người lái khó nhận ra. |
| 6. Đề xuất MapPID | Giữ nguyên bản đồ. Thêm một nhánh PID so độ nặng thật với mục tiêu rồi sửa phần lệch. Không cần đo đường trơn cỡ nào. Để biết có đáng làm không, so ba bộ: chỉ bản đồ (Map), chỉ PID, và cả hai (MapPID). *Muốn so thì trước hết cần một chiếc xe mô phỏng.* |

## Mô hình

| Slide | Nói gì |
|---|---|
| 7. Mô hình đối tượng | Tổng quan: ba cụm nối vòng là cột lái, lốp, thân xe, mỗi cụm nói một câu nó làm gì. Độ bám chỉ đi vào lốp, rồi từ lốp lên tay lái. |
| 8. Mô hình cột lái | Thanh xoắn ở giữa cột lái cho biết tay lái nặng bao nhiêu. Tay lái và động cơ cùng xoay trục, mặt đường và ma sát cản lại. Cột lái dễ dao động nên bản đồ phải có khâu bù. |
| 9. Mô hình lốp | Đường trơn làm lực đẩy ngược giảm theo hai đường: lốp bám kém hơn, và điểm đặt lực dịch lại gần tâm nên cánh tay đòn ngắn đi. Ví dụ nói miệng: cùng một khúc cua, lực đẩy ngược giảm khoảng 14 %. |
| 10. Mô hình thân xe | Gộp hai bánh mỗi cầu thành một. Lực ngang của lốp làm xe dịch ngang và quay, góc trượt ở mỗi bánh cũng đổi theo. Từ đây có gia tốc ngang để tra mục tiêu. *Bản đồ xử lý lượng giảm của mặt đường thế nào?* |

## Bộ điều khiển

| Slide | Nói gì |
|---|---|
| 11. Bộ điều khiển Map | Lập bản đồ bằng cách tính ngược trên đường khô: muốn vô-lăng đúng mục tiêu thì động cơ phải cấp bao nhiêu. Bản đồ quá dốc sẽ làm vô-lăng rung, nên phải chặn độ dốc. |
| 12. Khâu bù sớm – trễ pha | Hai khâu mắc sau bản đồ: sớm pha hãm dao động cột lái, trễ pha làm nhỏ nhiễu. Giữ yên vô-lăng thì không đổi giá trị bản đồ. |
| 13. Sai lệch tĩnh của Map | Vì độ dốc bị chặn nên bản đồ luôn chỉ bù được một phần, chỉnh kiểu nào cũng còn dư. Muốn hết lệch phải có khâu tích phân, tức là còn lệch thì còn sửa. |
| 14. Bộ điều khiển PID | Cách thứ nhất: bỏ bản đồ, để PID bám thẳng mục tiêu. Hết lệch, nhưng PID phải tự gánh toàn bộ trợ lực. |
| 15. Ba cải tiến của bộ PID | Khác PID thường: vi phân chỉ trên mô-men đo, có lọc, chống bão hòa tích phân. |
| 16. Bộ điều khiển MapPID | Cách của đề án: bản đồ gánh phần nền, PID chỉ sửa phần còn lệch. Đường khô thì PID gần như nghỉ; đường trơn thì PID tự rút bớt đúng phần trợ lực thừa. *Ba bộ đều có tham số phải chọn, chọn sao cho công bằng?* |

## Hiệu chỉnh

| Slide | Nói gì |
|---|---|
| 17. Cách chấm tham số | Cả ba bộ chạy chung một bài thử, có giữ cua, đánh lái liên tục và đổi mặt đường. Chấm hai điều: bám mục tiêu sát không, và trợ lực có êm không. Hai điều này ngược nhau, bám sát hơn thì thường ồn hơn. |
| 18. Cách chọn và kết quả | Loại các bộ dễ mất ổn định, rồi chọn điểm cân bằng nhất giữa bám và êm, cùng một quy tắc cho cả ba. Riêng Map không có bộ tham số nào vừa bền vừa giữ cua đạt yêu cầu. *Tham số khóa xong, đem cả ba sang bài mới.* |

## Đánh giá

| Slide | Nói gì |
|---|---|
| 19. Ba kịch bản đánh giá | Ba bài mới, khác bài dùng để chọn tham số: giữ cua trên đường khô, đường trơn dần, và đánh lái liên tục. |
| 20. STEADY: đường khô | PID và MapPID bám sát mục tiêu. Map bám được ở cua nhẹ, còn cua gắt thì vô-lăng nặng hơn mong muốn vì bản đồ đã bị chặn độ dốc. |
| 21. SLIP: đường trơn (kết quả chính) | Đường càng trơn thì Map càng nhẹ, tới mức trơn nhất nhẹ hơn mong muốn gần 14 %, không đạt. PID và MapPID gần như không lệch, dù không biết đường đang trơn. Dừng một nhịp ở đây. |
| 22. WEAVE: đánh lái liên tục | Map lệch nhiều nhất. PID và MapPID đều bám tốt, MapPID kém PID một chút khi đánh lái nhanh. |
| 23. Tổng hợp | So với Map, MapPID giảm sai số từ 3.5 đến 6.5 lần, đổi lại trợ lực ồn hơn. So với PID, MapPID êm hơn ở cả ba bài, nhưng không phải bài nào cũng bám tốt hơn. Cái được là giữ lại bản đồ đã chỉnh sẵn trên xe. |
| 24. Vì sao hơn, có bền không | Một phần lợi thế so với Map đến từ việc PID tự bù ma sát cột lái, nói thẳng điều này. Đổi kích thước lốp trong mô hình thì Map lệch rất mạnh, hai bộ kia vẫn giữ cua đúng mục tiêu. *Tới đây vẫn là mô phỏng.* |

## Thử nghiệm

| Slide | Nói gì |
|---|---|
| 25. Dữ liệu xe thật và vi điều khiển | Phần lốp và thân xe được đối chiếu với số đo của một xe Golf VII: đúng xu hướng, nhưng thông số đề án không phải của xe này. Ba bộ điều khiển chạy được trên vi điều khiển thật, kịp thời gian. Chưa thử trên hệ lái hay xe thật. |

## Kết luận

| Slide | Nói gì |
|---|---|
| 26. Kết luận, hạn chế, hướng phát triển | Trả lời lại câu hỏi đầu bài: chỉ dùng bản đồ thì không giữ được độ nặng vô-lăng khi đường trơn, thêm nhánh PID thì giữ được mà không cần biết độ bám. Hạn chế: mới trên mô phỏng, một bộ thông số. Hướng tới: thử trên bàn thử phần cứng và một xe cụ thể. |
| 27. Cảm ơn | Cảm ơn và mời hội đồng đặt câu hỏi. |

## Slide dự phòng (chỉ mở khi được hỏi)

Tám slide dự phòng hiện có, cộng thêm phần đưa ra khỏi bài nói: chi tiết bài thử hiệu chỉnh, các ràng buộc, bảng tham số chọn được, biểu đồ độ nhạy đầy đủ.
