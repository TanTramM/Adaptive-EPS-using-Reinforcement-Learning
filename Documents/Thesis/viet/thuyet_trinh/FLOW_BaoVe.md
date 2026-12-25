# Flow thuyết trình bảo vệ (bản 10 phút)

Lên lại ngày 25/12/2026 theo góp ý của thầy hướng dẫn: trình bày 10 phút, 10-15 slide chính, phần còn lại đẩy xuống dưới, mạch chuyện rõ hơn, dùng template của trường.

**Trạng thái: đã dựng xong `PPT_main`, 20 slide (15 slide nói, 5 slide dự phòng), theo template của trường.** Tân chốt tổng khoảng 20 slide. Bản cũ 48 slide xem trong git tại commit `b513d60`.

## 1. Câu chuyện

**Cả bài trong một câu:** bản đồ trợ lực trên xe không biết đường trơn nên vô-lăng nhẹ đi đúng lúc người lái cần cảm nhận mặt đường; đề án giữ nguyên bản đồ, thêm một nhánh PID để kéo vô-lăng về độ nặng mong muốn mà không cần đo đường trơn cỡ nào.

Mỗi phần trả lời một câu hỏi, câu trả lời của phần trước sinh ra câu hỏi của phần sau.

| Phần | Người nghe đang hỏi | Trả lời ngắn | Slide | Khoảng |
|---|---|---|---|---|
| Vấn đề | Chuyện gì đang sai? | Đường trơn thì bản đồ trợ lực giúp quá tay, vô-lăng nhẹ bất thường. | 1-2 | 1 phút 10 giây |
| Động lực | Sao phải làm, chỉnh lại bản đồ không được à? | Không được: bản đồ dốc thêm thì dễ rung, nên luôn còn một phần lệch. | 3 | 45 giây |
| Khảo sát, đặt đầu bài | Người ta làm sao rồi, còn thiếu gì? | Có ba hướng; hướng thì phải biết đường trơn cỡ nào, hướng thì bỏ luôn bản đồ. Đề án làm phần còn thiếu. | 4-5 | 1 phút 35 giây |
| Phương pháp | Em làm thế nào? | Bản đồ lo phần nền, PID song song sửa phần còn lệch. | 6-7 | 1 phút 40 giây |
| Đã thực hiện và kết quả | Em đã làm những gì, ra sao? | Bốn việc, mỗi việc một kết quả. | 8-12 | 3 phút 55 giây |
| Tổng thể, ý nghĩa, hạn chế, tương lai | Vậy được gì, còn thiếu gì? | Trả lời lại từng chỗ thiếu ở slide 5, rồi nói phần chưa làm được. | 13-15 | 1 phút 20 giây |

Tổng khoảng 9 phút 25 giây kể cả lúc chuyển slide. Lời nói cả bài khoảng 1370 chữ (bản cũ gần 3900 chữ).

## 2. Slide chính (1-15)

Câu in nghiêng là câu nối sang slide sau.

### Vấn đề

| Slide | Trên slide | Nói gì |
|---|---|---|
| 1. Bìa | Tên đề tài, học viên, thầy hướng dẫn, theo bìa của template trường | Chào hội đồng, tên mình, tên đề tài. |
| 2. Trợ lực thừa trên đường trơn | Hình 3D hệ thống lái; `T_s = T_r − T_a` ở trạng thái giữ cua; hai trường hợp đường khô và đường trơn | Vào cua thì mặt đường đẩy ngược lên vô-lăng. Động cơ điện gánh bớt một phần, tay người lái chịu phần còn lại. Động cơ gánh bao nhiêu thì tra từ một bản đồ chỉnh sẵn cho đường khô. Đường trơn thì lực đẩy ngược giảm, nhưng bản đồ không biết, nên giúp nhiều hơn mức cần. Vô-lăng nhẹ bất thường, người lái dễ đánh lái quá tay. *Vậy chỉnh lại bản đồ là xong?* |

### Động lực

| Slide | Trên slide | Nói gì |
|---|---|---|
| 3. Vì sao bản đồ không tự sửa được | Hình đặc tính tĩnh của Map; `ΔT_s = ΔT_r / (1 + s)`; ví dụ 60 km/h, 0.3 g, μ từ 0.8 xuống 0.35 | Khi đường trơn, bản đồ cũng tự giảm trợ lực, nhưng chỉ bù được một phần: trong ví dụ này là 85 %, phần còn lại dồn lên tay lái. Muốn bù nhiều hơn thì bản đồ phải dốc hơn, mà dốc hơn thì hệ lái dễ rung và khuếch đại nhiễu. Đây là giới hạn của cả kiểu điều khiển, không phải do chỉnh chưa khéo. Trong khi đó bản đồ là phần nhà sản xuất đã tốn nhiều công chỉnh trên xe, nên không nên bỏ. *Vậy các nghiên cứu trước xử lý thế nào?* |

### Khảo sát và đặt đầu bài

| Slide | Trên slide | Nói gì |
|---|---|---|
| 4. Các hướng đã có | Bảng ba hàng: hướng, cách làm, còn vướng gì (nội dung ở mục 3) | Ba hướng. Hướng một: đổi bản đồ hoặc bù dòng theo mặt đường, nhưng phải nhận dạng đường hoặc ước lượng hệ số bám. Hướng hai: điều khiển mờ, chủ yếu lo ổn định, chưa nhắm vào phần lệch do đường trơn. Hướng ba: phản hồi mô-men lái, gần với đề án nhất, nhưng hoặc bám theo chính bản đồ, hoặc bỏ hẳn bản đồ. *Còn thiếu đúng chỗ nào?* |
| 5. Khoảng trống và bài toán | Ba khoảng trống bên trái, ba việc của đề án bên phải; một dòng đầu bài | Thiếu ba thứ: cách không cần biết hệ số bám; cách vừa giữ bản đồ vừa có mục tiêu riêng; và một phép so công bằng trên đường trơn với lốp phi tuyến. Đầu bài: giữ mô-men vô-lăng `T_s` sát mức người lái ưa thích `T_ref` khi mặt đường thay đổi, không cần biết μ, không sửa bản đồ. `T_ref` lấy từ bảng có sẵn, tra theo vận tốc và gia tốc ngang. *Giải bài này bằng cách nào?* |

### Phương pháp

| Slide | Trên slide | Nói gì |
|---|---|---|
| 6. Đề xuất MapPID | Sơ đồ rút gọn hai nhánh; bảng ba trường hợp khi giữ cua | Giữ nguyên bản đồ làm phần nền. Mắc song song một nhánh PID, so mô-men đo được với mục tiêu rồi sửa phần còn lệch. Đường trơn thì PID tự rút bớt phần trợ lực thừa, vì nó nhìn thẳng vào độ lệch ở tay lái, không cần biết nguyên nhân. Khâu tích phân đưa độ lệch về 0 khi giữ cua, với điều kiện hệ ổn định và động cơ chưa chạm giới hạn. |
| 7. Bên trong hai nhánh | Hai cột. Nhánh bản đồ: bảng tra, trần độ dốc, khâu bù sớm – trễ pha. Nhánh PID: vi phân trên tín hiệu đo, lọc vi phân, chống bão hòa tích phân | Nhánh bản đồ: chặn độ dốc để không rung, rồi thêm khâu bù; sớm pha hãm dao động cột lái, trễ pha làm nhỏ nhiễu. Nhánh PID khác PID thường ba chỗ: mục tiêu nhảy thì lệnh không giật, nhiễu không bị khuếch đại, động cơ chạm giới hạn thì tích phân không cộng dồn. *Làm sao biết cách này hơn thật?* |

### Đã thực hiện và kết quả

| Slide | Trên slide | Nói gì |
|---|---|---|
| 8. Mô hình và cách so sánh | Hình tổng quan ba cụm cột lái, lốp, thân xe; ba bộ Map, PID, MapPID | Việc một: dựng mô hình phi tuyến nối ba cụm, đường trơn đi vào lốp rồi lên tay lái. Trên cùng chiếc xe này, so ba bộ: chỉ bản đồ, chỉ PID, và cả hai. Có bộ chỉ PID để biết giữ bản đồ thì được gì. |
| 9. Chọn tham số công bằng | Hình mặt Pareto; J của ba bộ | Việc hai: cả ba bộ chọn tham số trên cùng một bài lái 140 s, cùng một quy tắc: loại bộ dễ mất ổn định, rồi lấy bộ cân bằng nhất giữa bám đúng và êm. MapPID có J nhỏ nhất: 2.01, so với PID 2.51 và Map 5.31. *Tham số khóa lại, đem sang bài lái mới.* |
| 10. Kết quả trên đường trơn | Mô-men tay lái phóng to ở hai bậc hệ số bám (vẽ lại từ đúng dữ liệu Simulink của hình trong quyển, chỉ đổi thang trục); ε_w ở μ = 0.5, 0.33 và vũng nước | **Slide quan trọng nhất, nói chậm.** Việc ba: thử đường trơn dần khi đang giữ cua. Map nhẹ dần: 1.5 % rồi 6.4 %. PID và MapPID lệch không quá 0.16 %. Qua vũng nước, trung bình lúc quá độ Map nhẹ 12.6 %, hai bộ kia dưới 1 %. Nói luôn: ở hai bậc giữ cua, Map vẫn trong mốc 10 %, nhưng càng trơn càng lệch. Chỉ xét các bậc xe còn giữ được cua. |
| 11. Kết quả khi giữ cua và đánh lái nhanh | Bảng E_RMS và S của ba bộ; hình phóng to lúc chuyển làn | So với Map: sai số bám giảm 4.2 lần khi giữ cua đường khô, 6.5 lần khi đánh lái liên tục. Khoảng một nửa sai số của Map là do ma sát cột lái; bỏ ma sát thì vẫn giảm 3.5 và 3.4 lần. So với PID: êm hơn 8.9 % và 15.1 %, sai số ngang nhau khi giữ cua, kém 10.9 % khi đánh lái nhanh. Nói thẳng, không né. |
| 12. Kiểm tra độ tin cậy | Ba dòng, mỗi dòng một phép kiểm và một số chính; ảnh hệ thử vi điều khiển | Việc bốn: kiểm ba thứ. Đổi thông số lốp tăng 25 %: Map lệch từ 9.5 % lên hơn 54 %, MapPID vẫn 0.64 %. Đối chiếu số đo công khai của một xe Golf VII: có lốp thì sai 20.6 %, bỏ lốp thì 67.5 %, nên cấu trúc lốp là cần. Chạy mã C trên chip STM32F411: hơn 1.5 triệu nhịp không lỡ nhịp nào, tính lâu nhất 15.1 µs trong chu kỳ 1 ms. *Gộp lại thì được gì?* |

### Tổng thể, ý nghĩa, hạn chế, tương lai

| Slide | Trên slide | Nói gì |
|---|---|---|
| 13. Kết quả tổng thể và ý nghĩa | Ba khoảng trống ở slide 5, mỗi cái một câu trả lời kèm số; ba ý nghĩa ở mục 4 | Quay lại đúng ba chỗ thiếu. Không cần biết hệ số bám: lệch không quá 0.16 %. Giữ được bản đồ: sai số giảm 4.2 và 6.5 lần mà bản đồ không sửa gì. Đã có phép so ba bộ cùng một quy tắc: PID một mình cũng bám tốt, MapPID êm hơn và giữ được bản đồ. Ý nghĩa: thêm được vào bộ điều khiển sẵn có bằng phần mềm. |
| 14. Hạn chế và hướng phát triển | Hai cột, mỗi cột bốn dòng | Hạn chế: mới là mô phỏng và chạy mã trên chip, chưa thử trên hệ lái thật; một bộ thông số xe; chưa có người lái trong vòng, và gần giới hạn bám thì giữ vô-lăng đúng mục tiêu có thể che dấu hiệu sắp trượt. Hướng: nhận dạng một xe cụ thể rồi thử HIL, thêm mô hình người lái, chỉnh PID cho thao tác nhanh. |
| 15. Cảm ơn | | Cảm ơn và mời hội đồng đặt câu hỏi. |

## 3. Nội dung slide 4 và 5 (phần mới)

Lấy từ mục 1.3 và 1.4 của quyển. Trên slide ghi tên tác giả và năm, không ghi số tài liệu.

| Hướng | Cách làm | Còn vướng gì với bài toán này |
|---|---|---|
| Hiệu chỉnh trợ lực theo mặt đường (Li và Xia 2012; Fan 2014; Li 2020, 2023) | Nhiều bản đồ cho nhiều loại đường, hoặc cộng thêm dòng bù | Phải nhận dạng mặt đường hoặc ước lượng hệ số bám |
| Điều khiển mờ, mờ nơ-ron (Saifia 2015; Nguyen 2025) | Ổn định hóa và bám trên mô hình phi tuyến của hệ lái | Chưa nhắm vào phần lệch mô-men do đường trơn |
| Phản hồi mô-men lái (Zhao 2011; Lee 2018, 2021) | Đo mô-men, đưa vào vòng kín | Hoặc bám theo mô-men của chính bản đồ, hoặc thay hẳn bản đồ; bộ thay bản đồ mới thử với lốp tuyến tính hoặc khi xe đứng yên |

| Khoảng trống | Đề án làm gì | Kết quả trả lời ở |
|---|---|---|
| Cần biết mặt đường trơn cỡ nào | Phản hồi thẳng từ độ lệch ở tay lái, không dùng hệ số bám | Slide 10 |
| Chưa có cách vừa giữ bản đồ vừa có mục tiêu lái riêng | MapPID: PID song song với bản đồ, bám `T_ref` | Slide 11 |
| Chưa có phép so chung cho ba kiểu điều khiển trên lốp phi tuyến và đường trơn | So Map, PID, MapPID cùng mô hình, cùng quy tắc chọn tham số | Slide 9, 10, 11 |

Khi nói, luôn thêm "trong các tài liệu em đã khảo sát".

## 4. Làm rõ ý nghĩa của đề tài

Nhấn ở slide 3, 5 và 13. Chỉ dùng ý có căn cứ trong quyển.

| Nên nhấn | Căn cứ |
|---|---|
| Vấn đề nằm ở chính cách làm bằng bản đồ, không phải lỗi chỉnh của một xe | Bản đồ chỉ nhận mô-men và vận tốc, không có thông tin mặt đường; độ dốc bị chặn vì ổn định |
| Không cần thêm khâu nhận dạng mặt đường | Chỉ dùng ba tín hiệu sẵn có trên xe: mô-men thanh xoắn, vận tốc, gia tốc ngang |
| Không bỏ công chỉnh bản đồ | Bản đồ và khâu bù giữ nguyên, thêm bốn tham số PID và một bảng mục tiêu |
| Ít phụ thuộc thông số lốp | Cánh tay đòn tăng 25 %: Map lệch hơn 54 %, MapPID 0.64 % |
| Đủ nhẹ để chạy trên vi điều khiển | 15.1 µs trong chu kỳ 1000 µs, khoảng 1.5 % |

Không nói: "giảm tai nạn", "lái an toàn hơn", "là nghiên cứu đầu tiên", "dùng được ngay cho mọi xe". Đề án chưa thử với người lái hay xe thật nên các câu này không có căn cứ.

## 5. Slide dự phòng (16-20, chỉ mở khi được hỏi)

| Slide | Khi bị hỏi | Nội dung |
|---|---|---|
| 16. Mô-men lái mục tiêu | Mục tiêu lấy ở đâu, vì sao 10 % | Bảng mô-men người lái ưa thích, mốc 10 % |
| 17. Phương trình và thông số mô hình | Mô hình gồm gì, thông số bao nhiêu | Phương trình cột lái, lốp, thân xe; bảng thông số |
| 18. Khâu bù và luật điều khiển PID | Thuật toán chi tiết | Sơ đồ vòng kín MapPID, hàm truyền khâu bù, luật PID |
| 19. Cách chọn và giá trị tham số | Chọn tham số thế nào (Y6) | Bốn bước loại dần, hai chỉ tiêu, bảng tham số |
| 20. Kết quả chi tiết và vai trò của ma sát khô | Vì sao Map lệch nhiều (Y1, Y9) | Bảng đầy đủ kèm độ lệch chuẩn, bỏ ma sát thì sao |

Các mục khác (chi tiết Golf VII, trễ của hệ thử, độ nhạy đầy đủ, gần giới hạn bám) không còn slide riêng: trả lời miệng theo quyển, hoặc lấy lại từ bản 48 slide.

## 6. Template của trường

Dùng bản 16:9 tải từ trang trường: [PP temple size 16-9 HCMUT.pptx](https://hcmut.edu.vn/document/1775632501998_PP%20temple%20size%2016-9%20HCMUT.pptx). Khổ 13.33 × 7.5 in, trùng khổ slide hiện tại nên không phải đổi tỉ lệ hình.

| Phần | Dùng gì trong template |
|---|---|
| Bìa và slide cảm ơn | Bìa nền sáng, có logo ĐHQG và logo Bách khoa (template còn một bìa nền đen) |
| Slide nội dung và phụ lục | Nền trắng, hoa văn tam giác hai bên, một logo Bách khoa ở góc dưới phải, số trang ở giữa chân slide |
| Hai cột (slide 7) | Kiểu so sánh của template, tiêu đề cột nền xanh đậm |

- Bỏ thanh tên phần ở chân slide cũ; tên phần ghi chữ nhỏ phía trên tiêu đề.
- Hoa văn hai mép được làm mờ để chữ dễ đọc.
- Chữ trên template là tiếng Anh, đổi sang tên trường tiếng Việt.
- Màu của ba bộ điều khiển trên hình giữ nguyên.

## 7. Chỗ lý lẽ còn yếu

Nói ngắn, không giấu: các điểm này đều có trong quyển. Nói trước một câu đúng mức thì an toàn hơn bị hỏi ra.

| Mã | Chỗ yếu | Vì sao yếu | Câu nên nói | Không nên nói |
|---|---|---|---|---|
| Y1 | Map làm mốc bị thiệt vì ma sát (4.2.5, 4.7) | Map lệch 26.2 % trên CALIB phần lớn do ma sát khô và đoạn giữ chỉ 2 s: bỏ ma sát còn 6.0 %, giữ 4 s còn 5.9 %. Map cũng không có khối bù ma sát như ECU bán trên xe. | "Khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát cột lái. Bỏ ma sát ở cả ba bộ, MapPID vẫn giảm sai số của Map 3.46 và 3.38 lần." | "Bản đồ trên xe thật không thể đạt 10 %." |
| Y3 | Đối chiếu Golf VII (5.1) | Một xe, giả thiết đường khô, trên 0.2 g chỉ có 44 s. Độ cứng lốp nhận dạng chỉ bằng 40 % và 47 % của đề án. Không kiểm được cột lái, T_r và đường trơn. | "Số đo ủng hộ cấu trúc mô hình lốp và thân xe, chưa kiểm được cột lái và đường trơn." | "Mô hình đã được kiểm chứng bằng xe thật." |
| Y5 | Thử trên vi điều khiển (5.2) | Một chuỗi nhiễu, một bo mạch, chip chỉ chạy một tác vụ, xe vẫn là mô phỏng. | "Bước này kiểm tra mã chạy đúng và kịp thời gian, chưa phải thử trên hệ lái." | "Đã thử nghiệm thực tế." |
| Y6 | Các con số quy ước khi chọn tham số (4.2) | Sàn 1 %, tỉ số 2, hòa 3 % là đề án tự chọn. T_d của PID và MapPID là 23.3 ms, nằm sát cận dưới 20 ms của miền tìm. | "Đây là lựa chọn của đề án, áp dụng giống nhau cho cả ba bộ." | "Đây là bộ tham số tối ưu nhất." |
| Y7 | Mốc 10 % (1.7) | Suy từ ngưỡng đo khi người thử không lái xe. | "10 % là thước đo của đề án, chưa phải kết luận về cảm giác lái." | "Dưới 10 % thì người lái không nhận ra." |
| Y9 | Năm chuỗi nhiễu (4.3) | Cả năm lần chạy cùng một xe, chỉ khác nhiễu cảm biến. | "Độ lệch chuẩn cho biết kết quả có ổn định trước nhiễu, không phải giữa các xe." | "Kết quả đúng về mặt thống kê cho mọi xe." |
| Y10 | "Đường khô thì nhánh PID nghỉ" (3.5.3) | Chỉ đúng ở chỗ bản đồ khớp mục tiêu. Bản đồ đã bị chặn độ dốc nên ở cua gắt nhánh PID vẫn cấp thêm trên đường khô. | "Chỗ nào bản đồ đã đúng thì PID gần như không làm gì." | "Đường khô PID không can thiệp." |
| Y11 | Map vẫn trong mốc 10 % ở hai bậc đường trơn (slide 10) | Độ lệch −1.5 % và −6.4 % đều nhỏ hơn 10 %, nên có thể bị hỏi "vậy cần gì sửa". | "Ở hai bậc này Map vẫn trong mốc 10 %. Vấn đề là độ lệch lớn dần theo độ trơn và bản đồ không tự hết được. Trên vũng nước, trung bình lúc quá độ là 12.6 %. Hai bộ có phản hồi thì gần như không lệch." | "Map không đạt trên đường trơn." |

## 8. Các bước tiếp theo

1. Tân xem slide và lời nói, mở thử bằng PowerPoint thật.
2. Đọc thử có bấm giờ; quá 10 phút thì rút lời ở slide 9 và 12 trước.
3. Gửi thầy xem lại.
