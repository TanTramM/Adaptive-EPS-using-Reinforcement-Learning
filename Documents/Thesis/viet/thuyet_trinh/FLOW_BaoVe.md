# Flow thuyết trình bảo vệ (chờ Tân duyệt)

Người nghe được giả định là chưa biết gì về đề tài. Mỗi slide ghi ngắn gọn sẽ nói gì; câu in nghiêng là câu nối sang slide hoặc phần sau. 37 slide chính, cho bài nói 20-25 phút. Slide 1-16 đã dựng trong `PPT_main`; slide 17-37 mới là kế hoạch, duyệt xong mới dựng. Muốn biết phần nào nói kỹ, phần nào lướt, chỗ nào lý lẽ yếu: xem từ mục "Phần tiếp theo" trở xuống.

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
| 5. Mô-men lái mục tiêu | Có một bảng cho biết người lái thích vô-lăng nặng bao nhiêu, theo vận tốc và độ gắt của cua. Đề án lấy bảng này làm mục tiêu. Khi giữ cua trên đường trơn, lệch không quá 10 % là đạt, đây là thước đo của đề án, lấy thấp hơn ngưỡng người lái nhận ra chênh lệch khi thử ở trạng thái tĩnh. |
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
| 16. Bộ điều khiển MapPID | Cách của đề án: bản đồ gánh phần nền, PID chỉ sửa phần còn lệch. Chỗ nào bản đồ đã đúng mục tiêu thì PID gần như không làm gì; đường trơn thì PID tự rút bớt đúng phần trợ lực thừa. *Ba bộ đều có tham số phải chọn, chọn sao cho công bằng?* |

# Phần tiếp theo: slide 17-37 (kế hoạch, CHƯA dựng PPT, chờ Tân duyệt)

Ba mức nói:

- **KỸ**: dừng lại giải thích, đây là chỗ hội đồng cần hiểu để tin kết quả.
- **GỌN**: hai đến bốn câu, chỉ vào hình hoặc bảng.
- **LƯỚT**: một hoặc hai câu rồi qua. Có dấu ⚠ là lướt vì lý lẽ còn yếu; câu phải nói nằm ở bảng "Chỗ lý lẽ còn yếu" bên dưới.

Trên slide giữ kiểu slide 8-16: hình hoặc bảng trong quyển, phương trình, giải thích ký hiệu. Diễn giải để trong lời nói.

## Hiệu chỉnh (slide 17-22)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 17. Thiết lập mô phỏng | 4.1, 3.1.3, 3.2.3 | LƯỚT | PT (3.9) động cơ, (3.10) cảm biến, (3.14) giới hạn trợ lực; ký hiệu | Ba bộ chạy trên cùng một xe, cùng động cơ, cảm biến và giới hạn trợ lực, chu kỳ 1 ms. Bộ điều khiển chỉ thấy tín hiệu có nhiễu, còn chấm điểm thì dùng tín hiệu thật. Ba khối này 16 slide đầu chưa có, mà giới hạn trợ lực thì cần để hiểu slide 26. |
| 18. Kịch bản hiệu chỉnh CALIB | 4.2.1, Phụ lục A | GỌN | Bảng 4.1 | Một bài lái 140 s, chín vận tốc từ 20 đến 100 km/h, có đủ ba việc: giữ cua, đánh lái liên tục, đổi mặt đường. Ví dụ: ở 60 km/h đang giữ cua thì hệ số bám rơi từ 0.8 xuống 0.35 rồi trở lại. |
| 19. Chỉ tiêu hiệu chỉnh | 4.2.2 | KỸ | PT (4.1), (4.2) sai số bám R; (4.4) độ ồn S; (4.5) sai lệch giữ cua; ký hiệu | R nhỏ là vô-lăng sát mục tiêu, S nhỏ là trợ lực êm. Hai điều này kéo ngược nhau: phản hồi mạnh thì bám sát nhưng khuếch đại nhiễu. Bộ lọc 5 Hz (4.3) và trung bình năm chuỗi nhiễu (4.6), (4.7) chỉ nhắc một câu. |
| 20. Ràng buộc và cách chọn | 4.2.3, 4.2.4, Phụ lục B | KỸ | Bảng ba lớp ràng buộc (cấu trúc; dự trữ pha ≥ 30°, dự trữ độ lợi ≥ 2; phép thử phi tuyến (4.8)) và điều kiện giữ cua ≤ 10 %; PT (4.9) J = R · S | Loại trước các bộ dễ mất ổn định, rồi trong những bộ còn lại lấy bộ có tích R · S nhỏ nhất. Cả ba bộ theo đúng một quy tắc nên so sánh mới công bằng. MapPID giữ nguyên bản đồ của Map, chỉ chọn bốn tham số PID. |
| 21. Mặt Pareto và thiết kế được chọn | 4.2.5 | KỸ | Hình 4.1; Bảng 4.3 (các hàng R, S, J, sai lệch giữ cua, mặt dùng để chọn) | Mỗi điểm là một bộ tham số, vòng tròn đen là bộ được chọn. MapPID có J nhỏ nhất: 2.01, so với PID 2.51 và Map 5.31. Map không có điểm nào vừa qua phép thử bền vừa giữ cua trong 10 %, nên phải chọn trên mặt safe, tức mặt chỉ xét độ bền, bỏ điều kiện 10 % ⚠ (Y1). |
| 22. Tham số được chọn | 4.2.5 | LƯỚT ⚠ | Bảng 4.2 rút gọn (K_max, bốn hằng số thời gian, K_p, T_i, T_d, N) | Chỉ chỉ một điểm: cột Map và cột MapPID trùng nhau ở phần bản đồ, tức bản đồ được giữ nguyên. Không đọc số (Y6). *Tham số khóa xong, đem cả ba sang bài mới.* |

## Đánh giá (slide 23-31)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 23. Ba kịch bản đánh giá | 4.3 | GỌN | Bảng 4.4 rút gọn, mỗi kịch bản một hàng | Ba bài mới, mỗi bài 100 s, không dùng lại đoạn nào của CALIB: STEADY giữ cua đường khô, SLIP đổi vận tốc và đường trơn dần, WEAVE đánh lái liên tục. |
| 24. Chỉ tiêu đánh giá | 4.3 | GỌN | PT (4.10) E_RMS, (4.11) ε_w; ký hiệu | E_RMS đo sai số cả bài. ε_w đo lúc giữ cua và có dấu: dương là nặng hơn mục tiêu, âm là nhẹ hơn, tức trợ lực thừa. Phải nói rõ dấu, vì slide 27 dựa vào đó. Độ ồn S như slide 19. |
| 25. STEADY: quay vòng ổn định trên đường khô | 4.4 | GỌN | Hình 4.2 | PID và MapPID nằm sát đường mục tiêu. Map bám tốt khi cua nhẹ; cua gắt thì nặng hơn, ví dụ 45 km/h, 0.35 g nặng hơn 32 %, phần lớn vì độ dốc bản đồ bị chặn. Mức 0.35 g nằm ngoài dải hiệu chỉnh, nói luôn điều này. Khi đi thẳng thì Map êm nhất. |
| 26. SLIP: toàn kịch bản | 4.5 | LƯỚT ⚠ | Hình 4.3 | Giới thiệu ba đoạn: đổi vận tốc, đường trơn dần, vũng nước. Khi đường khô trở lại, cả ba bộ đều vọt một nhịp, Map vọt nhiều nhất (Y4). |
| 27. SLIP: thang hệ số bám | 4.5, 4.7 | **KỸ NHẤT** | Hình 4.4; Bảng 4.7 | Kết quả chính của đề án. Đường càng trơn, Map càng nhẹ: −1.52 %, −6.42 %, rồi −13.94 %, vượt mốc 10 %. PID và MapPID lệch không quá 0.25 %. Cả ba đều không biết hệ số bám. Chỉ vào Hình 4.4b: hai bộ có phản hồi tự rút bớt trợ lực. |
| 28. WEAVE: đánh lái liên tục | 4.6 | GỌN | Hình 4.5 | Map sai dạng sóng, hai bộ kia bám được. MapPID kém PID, càng đánh lái nhanh càng kém rõ. Nói thẳng, không né. |
| 29. Tổng hợp kết quả | 4.7 | KỸ | Bảng 4.5 | So với Map, MapPID giảm sai số 4.24, 3.51 và 6.54 lần. Cái giá là trợ lực ồn hơn: S từ 0.20-0.29 N·m lên 0.48-0.76 N·m. Nói ngay câu về ma sát (Y1). |
| 30. MapPID so với PID | 4.6, 4.7 | KỸ | Bảng 4.6 | Trả lời câu "sao không dùng luôn PID": MapPID êm hơn ở cả ba bài (8.9 %, 1.6 %, 15.1 %) và giữ được bản đồ có sẵn. Sai số bám: ngang nhau ở STEADY, kém 10.9 % ở WEAVE vì nhánh PID có độ lợi nhỏ hơn (đã thử tắt nhánh bản đồ để tách nguyên nhân). Hơn 4.6 % ở SLIP thì không lấy làm điểm mạnh (Y2). |
| 31. Độ nhạy theo cánh tay đòn của lốp | 4.8 | GỌN | Bảng 4.8 rút gọn: danh định, t_0 ±25 %, e_c ±25 % | Hai kích thước này do đề án tự chọn nên phải thử đổi. Tăng 25 % thì Map lệch từ 9.53 % lên hơn 54 %, còn PID và MapPID vẫn 0.70 % và 0.64 %. Thứ hạng không đổi. Sai số cả bài của hai bộ này vẫn tăng, cũng nói luôn. *Tới đây vẫn là mô phỏng.* |

## Thử nghiệm (slide 32-34)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 32. Đối chiếu với dữ liệu đo trên xe thực | 5.1 | LƯỚT ⚠ | Hình 5.1; hàng "gộp 0.1 đến 0.4 g" của Bảng 5.3 | Phần lốp và thân xe được đối chiếu với số đo công khai của một xe Golf VII. Mô hình có lốp sai 20.6 %, bỏ lốp thì sai 67.5 %, nên phần lốp là cần thiết. Thông số đề án không phải của xe này (Y3). |
| 33. Cài đặt trên vi điều khiển | 5.2.1 | GỌN | Hình 5.2 và Hình 5.3 | Chip STM32F411 tính lệnh trợ lực thật mỗi 1 ms, máy tính giả lập chiếc xe. Hình 5.3 là ảnh chụp hệ thử thật. |
| 34. Kết quả trên vi điều khiển | 5.2.2-5.2.4 | GỌN | Bảng tóm tắt: nhịp lỡ, thời gian tính lớn nhất, sai lệch lệnh, trễ trung bình, thứ hạng E_RMS (Bảng 5.4, 5.5, 5.6) | Không lỡ nhịp nào trong hơn 1.5 triệu nhịp, tính lâu nhất 15.1 µs trên 1 ms. Thứ hạng sai số bám giữ như mô phỏng. Đây là bộ xử lý trong vòng mô phỏng, chưa phải thử trên hệ lái thật (Y5). |

## Kết luận (slide 35-37)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 35. Kết luận | 6.1 | KỸ | Ba dòng chữ | Một: bản đồ cố định để vô-lăng nhẹ đi khi đường trơn. Hai: thêm nhánh PID thì giữ được mục tiêu mà không cần biết hệ số bám và không sửa bản đồ. Ba: so với PID, MapPID êm hơn nhưng không phải lúc nào cũng bám tốt hơn. |
| 36. Hạn chế và hướng phát triển | 6.2, 6.3 | GỌN | Hai cột, mỗi cột bốn dòng ngắn | Hạn chế: một bộ thông số mô phỏng, chưa thử trên hệ lái thật; Map làm mốc chưa có bù ma sát; không có người lái trong vòng; gần giới hạn bám, bám chặt mục tiêu có thể che dấu hiệu lốp sắp trượt. Hướng: nhận dạng một xe cụ thể rồi thử HIL, thêm mô hình người lái, mở rộng CALIB cho đánh lái nhanh, PID thích nghi. |
| 37. Cảm ơn | | | | Cảm ơn và mời hội đồng đặt câu hỏi. |

## Chỗ lý lẽ còn yếu

Lướt nghĩa là nói ngắn, không phải giấu: các điểm này đều đã ghi trong quyển, hội đồng đọc là thấy. Nói trước một câu đúng mức thì an toàn hơn bị hỏi ra.

| Mã | Chỗ yếu | Vì sao yếu | Câu nên nói | Không nên nói |
|---|---|---|---|---|
| Y1 | Map làm mốc bị thiệt vì ma sát (4.2.5, 4.7) | Map lệch 26.2 % trên CALIB phần lớn do ma sát khô và đoạn giữ chỉ 2 s: bỏ ma sát còn 6.0 %, giữ 4 s còn 5.9 %. Map cũng không có khối bù ma sát như ECU bán trên xe. | "Khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát cột lái. Bỏ ma sát ở cả ba bộ, MapPID vẫn giảm sai số của Map 3.46, 2.32 và 3.38 lần." | "Bản đồ trên xe thật không thể đạt 10 %." |
| Y2 | MapPID hơn PID 4.6 % ở SLIP (4.7) | Lợi thế gắn với lúc lệnh chạm giới hạn trợ lực. Đổi sang trần phẳng 40 N·m thì hai bộ ngang nhau. | "Ở SLIP hai bộ gần như ngang nhau; khác biệt nhỏ này gắn với giới hạn trợ lực." | "MapPID bám tốt hơn PID trên đường trơn." |
| Y3 | Đối chiếu Golf VII (5.1) | Một xe, giả thiết đường khô, trên 0.2 g chỉ có 44 s. Độ cứng lốp nhận dạng chỉ bằng 40 % và 47 % của đề án. Không kiểm được cột lái, T_r và đường trơn. | "Số đo ủng hộ cấu trúc mô hình lốp và thân xe, chưa kiểm được cột lái và đường trơn." | "Mô hình đã được kiểm chứng bằng xe thật." |
| Y4 | Xung khi hệ số bám trở về 0.8 (4.5) | Tại 87 s chủ yếu do lệnh chạm giới hạn trợ lực. Tại 66.5 s chưa xác định được cơ chế. Hai xung thấy rõ trên Hình 4.3 và 4.4 nên dễ bị hỏi. | "Lúc đường khô trở lại có một nhịp vọt, chủ yếu vì lệnh trợ lực chạm giới hạn. Riêng xung ở giây 66.5 đề án chưa xác định được cơ chế." | Bỏ qua khi hình đang hiện trên màn chiếu. |
| Y5 | Thử trên vi điều khiển (5.2) | Một chuỗi nhiễu, một bo mạch, chip chỉ chạy một tác vụ, xe vẫn là mô phỏng. | "Bước này kiểm tra mã chạy đúng và kịp thời gian, chưa phải thử trên hệ lái." | "Đã thử nghiệm thực tế." |
| Y6 | Các con số quy ước khi chọn tham số (4.2) | Sàn 1 %, tỉ số 2, hòa 3 % là đề án tự chọn. T_d của PID và MapPID là 23.3 ms, nằm sát cận dưới 20 ms của miền tìm. | "Đây là lựa chọn của đề án, áp dụng giống nhau cho cả ba bộ." | "Đây là bộ tham số tối ưu nhất." |
| Y7 | Mốc 10 % (1.7) | Suy từ ngưỡng đo khi người thử không lái xe. | "10 % là thước đo của đề án, chưa phải kết luận về cảm giác lái." | "Dưới 10 % thì người lái không nhận ra." |
| Y8 | Dùng 3.51 lần để nói về đường trơn (4.7) | E_RMS của SLIP tính cả đoạn đổi vận tốc và các xung, không chỉ đoạn trơn. | Muốn nói về trợ lực thừa thì dùng Bảng 4.7 ở slide 27. | "Trên đường trơn MapPID tốt hơn 3.51 lần." |
| Y9 | Năm chuỗi nhiễu (4.3) | Cả năm lần chạy cùng một xe, chỉ khác nhiễu cảm biến. | "Độ lệch chuẩn cho biết kết quả có ổn định trước nhiễu, không phải giữa các xe." | "Kết quả đúng về mặt thống kê cho mọi xe." |
| Y10 | "Đường khô thì nhánh PID nghỉ" (3.5.3) | Chỉ đúng ở chỗ bản đồ khớp mục tiêu. Bản đồ đã bị chặn độ dốc nên ở cua gắt nhánh PID vẫn cấp thêm trên đường khô. | "Chỗ nào bản đồ đã đúng thì PID gần như không làm gì." | "Đường khô PID không can thiệp." |

## Đối chiếu đủ mục của thuyết minh

| Mục TM | Mức | Ở slide |
|---|---|---|
| 1.1, 1.2 hệ thống lái, trợ lực thừa | KỸ | 2-4 |
| 1.3, 1.4 nghiên cứu liên quan, khoảng trống | không lên slide | trả lời khi được hỏi (Bảng 1.1) |
| 1.5-1.8 mục tiêu, phạm vi, chỉ tiêu, đóng góp | GỌN | 5, 6, 35 |
| 2.1-2.4, 3.1.1, 3.1.2 mô hình cột lái, lốp, thân xe | GỌN | 7-10 |
| 2.5, 3.2.1, 3.2.2 mô-men lái mục tiêu, sai số bám | GỌN | 5, 14 |
| 3.1.3, 3.2.3 động cơ, cảm biến, giới hạn trợ lực | LƯỚT | 17 |
| 3.1.4 bảng thông số | dự phòng | Bảng 3.2 |
| 2.6, 3.3 Map và khâu bù | KỸ | 11-13 |
| 2.7, 3.4 PID và ba cải tiến | KỸ | 14, 15 |
| 3.5, 3.6 MapPID, so sánh cấu trúc | KỸ | 16 |
| 4.1 thiết lập mô phỏng | LƯỚT | 17 |
| 4.2 hiệu chỉnh | KỸ | 18-22 |
| 4.3 kịch bản, chỉ tiêu | GỌN | 23, 24 |
| 4.4 STEADY | GỌN | 25 |
| 4.5 SLIP | KỸ NHẤT ở thang hệ số bám | 26, 27 |
| 4.6 WEAVE | GỌN | 28 |
| 4.7 tổng hợp | KỸ | 27, 29, 30 |
| 4.8 độ nhạy | GỌN | 31 |
| 5.1 dữ liệu xe thực | LƯỚT | 32 |
| 5.2 vi điều khiển | GỌN | 33, 34 |
| 6.1-6.3 kết luận, hạn chế, hướng phát triển | KỸ, GỌN | 35, 36 |
| Phụ lục A, B | dự phòng | |

## Slide dự phòng (sau slide 37, chỉ mở khi được hỏi)

| Slide | Khi bị hỏi | Nội dung |
|---|---|---|
| D1 | Thông số lấy từ đâu | Bảng 3.2 |
| D2 | Tìm tham số trong miền nào, tham số đầy đủ | Bảng B.1, Bảng 4.2 đầy đủ |
| D3 | Vì sao Map lệch 26.2 % (Y1) | Độ lệch khi bỏ ma sát, khi giữ 2, 3, 4 s, khi đổi c; ba tỉ số khi T_f = 0 |
| D4 | Giới hạn trợ lực ảnh hưởng gì (Y2, Y4) | E_RMS với trần phẳng 40 N·m ở STEADY và SLIP |
| D5 | Độ nhạy đầy đủ | Bảng 4.8 |
| D6 | Chi tiết Golf VII (Y3) | Bảng 5.2, 5.3 |
| D7 | Chi tiết vi điều khiển, trễ (Y5) | Hình 5.4, 5.5, Bảng 5.6 |
| D8 | Bám chặt mục tiêu có che dấu hiệu sắp trượt không | Mục 3.5.2 |
