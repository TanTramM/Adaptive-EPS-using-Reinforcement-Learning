# Flow thuyết trình bảo vệ

Người nghe được giả định là chưa biết gì về đề tài. Mỗi slide ghi ngắn gọn sẽ nói gì; câu in nghiêng là câu nối sang slide hoặc phần sau. 32 slide chính (khoảng 20-22 phút theo số chữ của lời nói) và 16 slide phụ lục, tất cả đã dựng trong `PPT_main`. Mỗi phần cũng có một file riêng trong thư mục cùng tên (`00_DatVanDe_DeXuat` đến `07_PhuLuc`).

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
| 10. Mô hình thân xe | Gộp hai bánh mỗi cầu thành một. Lực ngang của lốp làm xe dịch ngang và quay, góc trượt ở mỗi bánh cũng đổi theo. Từ đây có gia tốc ngang để tra mục tiêu. |

## Bộ điều khiển

| Slide | Nói gì |
|---|---|
| 11. Hiệu chỉnh bản đồ trên đường khô | Cách ra bảng ban đầu: chọn một điểm (vận tốc, gia tốc ngang), tra mô-men mục tiêu, tính mô-men phản lực từ mô hình trên đường khô, phần chênh là trợ lực phải cấp. Ví dụ 60 km/h, 0.3 g: 7.64 − 2.8 = 4.84 N·m. |
| 12. Bảng tra trợ lực và trần độ dốc | Nối các điểm vừa tính thì bản đồ quá dốc, dễ rung, nên chặn độ dốc; thêm vùng chết quanh tâm lái; ghép 17 vận tốc thành bảng tra hai chiều. |
| 13. Khâu bù sớm – trễ pha | Hai khâu mắc sau bản đồ: sớm pha hãm dao động cột lái, trễ pha làm nhỏ nhiễu. Giữ yên vô-lăng thì không đổi giá trị bản đồ. |
| 14. Bộ điều khiển PID | Cách thứ nhất: bỏ bản đồ, để PID bám thẳng mục tiêu. Hết lệch, nhưng PID phải tự gánh toàn bộ trợ lực. |
| 15. Ba cải tiến của bộ PID | Khác PID thường: vi phân chỉ trên mô-men đo, có lọc, chống bão hòa tích phân. |
| 16. Bộ điều khiển MapPID | Cách của đề án: bản đồ gánh phần nền, PID chỉ sửa phần còn lệch. Chỗ nào bản đồ đã đúng mục tiêu thì PID gần như không làm gì; đường trơn thì PID tự rút bớt đúng phần trợ lực thừa. *Ba bộ đều có tham số phải chọn, chọn sao cho công bằng?* |

# Mức nói của phần kết quả: slide 17-32

Ba mức nói:

- **KỸ**: dừng lại giải thích, đây là chỗ hội đồng cần hiểu để tin kết quả.
- **GỌN**: hai đến bốn câu, chỉ vào hình hoặc bảng.
- **LƯỚT**: một hoặc hai câu rồi qua. Có dấu ⚠ là lướt vì lý lẽ còn yếu; câu phải nói nằm ở bảng "Chỗ lý lẽ còn yếu" bên dưới.

Trên slide chỉ giữ hình trong quyển, công thức, giải thích ký hiệu và các số quan trọng. Bảng số chi tiết nằm ở phụ lục (slide 33-48). Diễn giải để trong lời nói.

## Hiệu chỉnh (slide 17-19)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 17. Kịch bản hiệu chỉnh CALIB | 4.2.1, Phụ lục A | GỌN | Dải thời gian chín vận tốc (theo Bảng A.1); ba việc phải làm | Một bài lái 140 s, chín vận tốc từ 20 đến 100 km/h, có đủ ba việc: giữ cua, đánh lái liên tục, đổi mặt đường. Ví dụ: ở 60 km/h đang giữ cua thì hệ số bám rơi từ 0.8 xuống 0.35 rồi trở lại. |
| 18. Cách chọn tham số | 4.2.3, 4.2.4, Phụ lục B | KỸ | Sơ đồ bốn bước loại dần; J = R · S; cách chọn cho từng bộ | Loại trước các bộ dễ mất ổn định, rồi trong những bộ còn lại lấy bộ có tích R · S nhỏ nhất. Cả ba bộ theo đúng một quy tắc nên so sánh mới công bằng. MapPID giữ nguyên bản đồ của Map, chỉ chọn bốn tham số PID. |
| 19. Mặt Pareto và thiết kế được chọn | 4.2.5 | KỸ | Hình 4.1; bốn số của ba bộ được chọn (Bảng 4.3) | Mỗi điểm là một bộ tham số, vòng tròn đen là bộ được chọn. MapPID có J nhỏ nhất: 2.01, so với PID 2.51 và Map 5.31. Map không có điểm nào vừa qua phép thử bền vừa giữ cua trong 10 %, nên phải chọn trên mặt safe, tức mặt chỉ xét độ bền, bỏ điều kiện 10 % ⚠ (Y1). |

## Đánh giá (slide 20-26)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 20. Ba kịch bản đánh giá | 4.3 | GỌN | Ba kịch bản, mỗi kịch bản một hàng (Bảng 4.4 rút gọn) | Ba bài mới, mỗi bài 100 s, không dùng lại đoạn nào của CALIB: STEADY giữ cua đường khô, SLIP đổi vận tốc và đường trơn dần, WEAVE đánh lái liên tục. |
| 21. STEADY: quay vòng ổn định trên đường khô | 4.4 | GỌN | Hình 4.2; E_RMS ba bộ; độ lệch ở 45 km/h, 0.35 g | PID và MapPID nằm sát đường mục tiêu. Map bám tốt khi cua nhẹ; cua gắt thì nặng hơn, ví dụ 45 km/h, 0.35 g nặng hơn 32 %, phần lớn vì độ dốc bản đồ bị chặn. Mức 0.35 g nằm ngoài dải hiệu chỉnh, nói luôn điều này. Khi đi thẳng thì Map êm nhất. |
| 22. SLIP: thang hệ số bám | 4.5, 4.7 | **KỸ NHẤT** | Hình 4.4 (cắt tới bậc 0.33); ε_w ở μ = 0.5, 0.33 và vũng nước | Kết quả chính về trợ lực thừa. Đường càng trơn, Map càng nhẹ: −1.52 % rồi −6.42 %. PID và MapPID lệch không quá 0.16 %. Vũng nước là trung bình trong lúc quá độ: −12.6 % so với dưới 1 %. Chỉ xét các bậc mà xe còn giữ được cua. |
| 23. WEAVE: đánh lái liên tục | 4.6 | GỌN | Hình 4.5; E_RMS ba bộ; đoạn nhanh nhất | Map sai dạng sóng, hai bộ kia bám được. MapPID kém PID, càng đánh lái nhanh càng kém rõ. Nói thẳng, không né. |
| 24. Tổng hợp kết quả | 4.7 | KỸ | Bảng 4.5 rút gọn; vai trò của ma sát khô | So với Map, MapPID giảm sai số 4.24 lần ở STEADY và 6.54 lần ở WEAVE. Cái giá là trợ lực ồn hơn: S từ 0.20-0.29 N·m lên 0.52-0.76 N·m. Nói ngay câu về ma sát (Y1). |
| 25. MapPID so với PID | 4.6, 4.7 | KỸ | Bảng 4.6; giữ bản đồ được gì, không hơn ở điểm nào | Trả lời câu "sao không dùng luôn PID": MapPID êm hơn (8.9 % ở STEADY, 15.1 % ở WEAVE) và giữ được bản đồ có sẵn. Sai số bám: ngang nhau ở STEADY, kém 10.9 % ở WEAVE vì nhánh PID có độ lợi nhỏ hơn (đã thử tắt nhánh bản đồ để tách nguyên nhân). |
| 26. Độ nhạy theo cánh tay đòn của lốp | 4.8 | GỌN | Công thức T_r; độ lệch khi t_0, e_c tăng 25 % (Bảng 4.8) | Hai kích thước này do đề án tự chọn nên phải thử đổi. Tăng 25 % thì Map lệch từ 9.53 % lên hơn 54 %, còn PID và MapPID vẫn 0.70 % và 0.64 %. Thứ hạng không đổi. *Tới đây vẫn là mô phỏng.* |

## Thử nghiệm (slide 27-29)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 27. Đối chiếu với dữ liệu đo trên xe thực | 5.1 | LƯỚT ⚠ | Hình 5.1; ba số NRMSE; kiểm được gì, chưa kiểm được gì | Phần lốp và thân xe được đối chiếu với số đo công khai của một xe Golf VII. Mô hình có lốp sai 20.6 %, bỏ lốp thì sai 67.5 %, nên phần lốp là cần thiết. Thông số đề án không phải của xe này (Y3). |
| 28. Cài đặt trên vi điều khiển | 5.2.1 | GỌN | Hình 5.2 và Hình 5.3 | Chip STM32F411 tính lệnh trợ lực thật mỗi 1 ms, máy tính giả lập chiếc xe. Hình 5.3 là ảnh chụp hệ thử thật. |
| 29. Kết quả trên vi điều khiển | 5.2.2-5.2.4 | GỌN | Hình 5.4; bốn số quan trọng (nhịp lỡ, thời gian tính, sai lệch lệnh, trễ) | Không lỡ nhịp nào trong hơn 1.5 triệu nhịp, tính lâu nhất 15.1 µs trên 1 ms. Thứ hạng sai số bám giữ như mô phỏng. Đây là bộ xử lý trong vòng mô phỏng, chưa phải thử trên hệ lái thật (Y5). |

## Kết luận (slide 30-32)

| Slide | Mục trong TM | Mức | Trên slide | Nói gì |
|---|---|---|---|---|
| 30. Kết luận | 6.1 | KỸ | Bốn nhóm ý ngắn: Map, MapPID, MapPID so với PID, thử nghiệm | Một: bản đồ cố định để vô-lăng nhẹ đi khi đường trơn. Hai: thêm nhánh PID thì giữ được mục tiêu mà không cần biết hệ số bám và không sửa bản đồ. Ba: so với PID, MapPID êm hơn nhưng không phải lúc nào cũng bám tốt hơn. |
| 31. Hạn chế và hướng phát triển | 6.2, 6.3 | GỌN | Hai cột, mỗi cột năm dòng ngắn | Hạn chế: một bộ thông số mô phỏng, chưa thử trên hệ lái thật; Map làm mốc chưa có bù ma sát; không có người lái trong vòng; gần giới hạn bám, bám chặt mục tiêu có thể che dấu hiệu lốp sắp trượt. Hướng: nhận dạng một xe cụ thể rồi thử HIL, thêm mô hình người lái, mở rộng CALIB cho đánh lái nhanh, PID thích nghi. |
| 32. Cảm ơn | | | | Cảm ơn và mời hội đồng đặt câu hỏi. |

## Chỗ lý lẽ còn yếu

Lướt nghĩa là nói ngắn, không phải giấu: các điểm này đều đã ghi trong quyển, hội đồng đọc là thấy. Nói trước một câu đúng mức thì an toàn hơn bị hỏi ra.

| Mã | Chỗ yếu | Vì sao yếu | Câu nên nói | Không nên nói |
|---|---|---|---|---|
| Y1 | Map làm mốc bị thiệt vì ma sát (4.2.5, 4.7) | Map lệch 26.2 % trên CALIB phần lớn do ma sát khô và đoạn giữ chỉ 2 s: bỏ ma sát còn 6.0 %, giữ 4 s còn 5.9 %. Map cũng không có khối bù ma sát như ECU bán trên xe. | "Khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát cột lái. Bỏ ma sát ở cả ba bộ, MapPID vẫn giảm sai số của Map 3.46 và 3.38 lần." | "Bản đồ trên xe thật không thể đạt 10 %." |
| Y3 | Đối chiếu Golf VII (5.1) | Một xe, giả thiết đường khô, trên 0.2 g chỉ có 44 s. Độ cứng lốp nhận dạng chỉ bằng 40 % và 47 % của đề án. Không kiểm được cột lái, T_r và đường trơn. | "Số đo ủng hộ cấu trúc mô hình lốp và thân xe, chưa kiểm được cột lái và đường trơn." | "Mô hình đã được kiểm chứng bằng xe thật." |
| Y5 | Thử trên vi điều khiển (5.2) | Một chuỗi nhiễu, một bo mạch, chip chỉ chạy một tác vụ, xe vẫn là mô phỏng. | "Bước này kiểm tra mã chạy đúng và kịp thời gian, chưa phải thử trên hệ lái." | "Đã thử nghiệm thực tế." |
| Y6 | Các con số quy ước khi chọn tham số (4.2) | Sàn 1 %, tỉ số 2, hòa 3 % là đề án tự chọn. T_d của PID và MapPID là 23.3 ms, nằm sát cận dưới 20 ms của miền tìm. | "Đây là lựa chọn của đề án, áp dụng giống nhau cho cả ba bộ." | "Đây là bộ tham số tối ưu nhất." |
| Y7 | Mốc 10 % (1.7) | Suy từ ngưỡng đo khi người thử không lái xe. | "10 % là thước đo của đề án, chưa phải kết luận về cảm giác lái." | "Dưới 10 % thì người lái không nhận ra." |
| Y9 | Năm chuỗi nhiễu (4.3) | Cả năm lần chạy cùng một xe, chỉ khác nhiễu cảm biến. | "Độ lệch chuẩn cho biết kết quả có ổn định trước nhiễu, không phải giữa các xe." | "Kết quả đúng về mặt thống kê cho mọi xe." |
| Y10 | "Đường khô thì nhánh PID nghỉ" (3.5.3) | Chỉ đúng ở chỗ bản đồ khớp mục tiêu. Bản đồ đã bị chặn độ dốc nên ở cua gắt nhánh PID vẫn cấp thêm trên đường khô. | "Chỗ nào bản đồ đã đúng thì PID gần như không làm gì." | "Đường khô PID không can thiệp." |

## Đối chiếu đủ mục của thuyết minh

| Mục TM | Mức | Ở slide |
|---|---|---|
| 1.1, 1.2 hệ thống lái, trợ lực thừa | KỸ | 2, 3, 4 |
| 1.3, 1.4 nghiên cứu liên quan, khoảng trống | không lên slide | trả lời khi được hỏi (Bảng 1.1) |
| 1.5-1.8 mục tiêu, phạm vi, chỉ tiêu, đóng góp | GỌN | 5, 6, 30 |
| 2.1-2.4, 3.1.1, 3.1.2 mô hình cột lái, lốp, thân xe | GỌN | 7, 8, 9, 10 |
| 2.5, 3.2.1, 3.2.2 mô-men lái mục tiêu, sai số bám | GỌN | 5, 14 |
| 3.1.3, 3.2.3 động cơ, cảm biến, giới hạn trợ lực | LƯỚT | 35 |
| 3.1.4 bảng thông số | phụ lục | 34 |
| 2.6, 3.3 Map và khâu bù | KỸ | 11, 12, 13, 36 |
| 2.7, 3.4 PID và ba cải tiến | KỸ | 14, 15 |
| 3.5, 3.6 MapPID, so sánh cấu trúc | KỸ | 16, bảng ở 39 |
| 4.1 thiết lập mô phỏng | LƯỚT | 35 |
| 4.2 hiệu chỉnh | KỸ | 17, 37, 18, 19, tham số ở 40 |
| 4.3 kịch bản, chỉ tiêu | GỌN | 20, 38 |
| 4.4 STEADY | GỌN | 21 |
| 4.5 SLIP | KỸ NHẤT ở thang hệ số bám | 22 |
| 4.6 WEAVE | GỌN | 23 |
| 4.7 tổng hợp | KỸ | 22, 24, 25 |
| 4.8 độ nhạy | GỌN | 26 |
| 5.1 dữ liệu xe thực | LƯỚT | 27 |
| 5.2 vi điều khiển | GỌN | 28, 29 |
| 6.1-6.3 kết luận, hạn chế, hướng phát triển | KỸ, GỌN | 30, 31 |
| Phụ lục A, B | GỌN | 17, 40 |

## Phụ lục (slide 33-48, chỉ mở khi được hỏi)

Slide 33 là danh mục, bấm vào tên mục thì nhảy tới slide đó.

| Slide | Khi bị hỏi | Nội dung |
|---|---|---|
| 34. Thông số mô hình | Thông số lấy từ đâu | Bảng 3.1, 3.2 |
| 35. Động cơ, cảm biến và giới hạn trợ lực | Ba khâu này mô phỏng thế nào, giới hạn lấy từ đâu | PT (3.9), (3.10), (3.14), (3.17) |
| 36. Sai lệch tĩnh của Map | Vì sao bản đồ không tự hết lệch được | Hình 3.4, PT (3.23), (3.24) |
| 37. Chỉ tiêu hiệu chỉnh | R và S tính thế nào | PT (4.1), (4.2), (4.4), (4.5) |
| 38. Chỉ tiêu đánh giá | E_RMS, ε_w tính thế nào | PT (4.10), (4.11) |
| 39. So sánh cấu trúc ba bộ điều khiển | Ba bộ khác nhau chỗ nào | Bảng 3.3 |
| 40. Tham số của ba bộ điều khiển | Giá trị đã chọn, tìm trong miền nào (Y6) | Bảng 4.2, Bảng B.1; cột Map và MapPID trùng nhau ở phần bản đồ |
| 41. Ảnh hưởng của ma sát khô cột lái | Vì sao Map lệch 26.2 % (Y1) | Độ lệch khi giữ cua 2, 3, 4 s và khi bỏ ma sát |
| 42. Ảnh hưởng của giới hạn trợ lực | Lệnh chạm giới hạn ảnh hưởng gì | E_RMS với trần 40 N·m ở STEADY |
| 43. Kết quả đầy đủ ở STEADY và WEAVE | Số đầy đủ kèm độ lệch chuẩn (Y9) | Bảng 4.5 |
| 44. Độ nhạy đầy đủ theo cánh tay đòn | Giảm 25 %, đổi 50 % thì sao | Bảng 4.8 |
| 45. Chi tiết đối chiếu với xe Golf VII | Xe đo khác gì, dải nào khớp (Y3) | Bảng 5.2, 5.3 |
| 46. Trễ của hệ thử vi điều khiển | Trễ từ đâu ra, có mất ổn định không (Y5) | Bảng thành phần trễ |
| 47. Sai số bám trên vi điều khiển và trong mô phỏng | Chạy trên chip lệch bao nhiêu (Y5) | Bảng 5.6 |
| 48. Mô-men lái mục tiêu gần giới hạn bám | Bám chặt mục tiêu có che dấu hiệu sắp trượt không | Mục 3.5.2 |
