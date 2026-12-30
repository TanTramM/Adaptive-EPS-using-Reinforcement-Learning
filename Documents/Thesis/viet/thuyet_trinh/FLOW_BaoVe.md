# Flow thuyết trình bảo vệ (bản 10 phút)

Viết lại ngày 29/12/2026 theo góp ý của thầy hướng dẫn (25/12 và 28/12).

**Trạng thái: ĐÃ DỰNG ngày 29/12/2026.** `PPT_main` là bản 25 slide theo kế hoạch này (16 nói, 9 dự phòng), đã xuất PDF bằng PowerPoint và soát ảnh từng slide. Chưa đọc bấm giờ, chưa chạy Simulink trên laptop mang đi. Bản 20 slide ngày 25/12 xem trong git tại commit `ce9a123`.

## 1. Góp ý của thầy và cách xử lý

| Góp ý | Bản 20 slide hiện tại | Kế hoạch này |
|---|---|---|
| Mạch chuyện: vấn đề, động lực, khảo sát và đặt đầu bài, phương pháp, đã làm gì và kết quả, ý nghĩa, hạn chế, tương lai | Đã theo | Giữ mạch, gộp khảo sát với khoảng trống (slide 4) |
| Làm rõ vấn đề, tăng ý nghĩa | Đã có, đầu bài còn nói bằng lời | Slide 5 phát biểu bài toán điều khiển: biết gì, không biết gì, điều khiển gì, đạt khi nào |
| 10 phút nhưng thấy rõ phương pháp và tính khoa học | **Còn thiếu.** Slide 6, 7 chủ yếu là chữ; chưa có vòng kín, phân tích ổn định hay lấy mẫu | Bốn slide phương pháp 6-9, thêm slide 9 về ổn định và rời rạc hóa |
| Slide có một chút toán | Phương trình nằm ở phần dự phòng | Mỗi slide 3, 5, 6, 8, 9 có một đến ba phương trình chính |
| Hội đồng hỏi sâu điều khiển, hàm truyền, lấy mẫu | Chỉ có một slide dự phòng về khâu bù | Slide 9, dự phòng 19 và 20, nhóm câu hỏi A |
| Hội đồng hỏi chỗ dễ hiểu sai, nhầm lẫn | Có bảng chỗ yếu | Nhóm câu hỏi B, mục 6 |
| Rà lại sơ đồ khối | Chưa rà | Đã rà, lỗi ở mục 5 |
| Chuẩn bị Simulink, không chỉ code | Chưa có | Dự phòng 21, 22 và phần mở model trực tiếp, mục 7 |
| Script để nói | Đã có | Viết lại cùng lúc với slide |
| Cập nhật thông tin tòa soạn, sửa nộp vòng 2 | Slide cảm ơn ghi "chưa công bố" | Việc của khung MAIL và PAPER; slide chỉ sửa trạng thái bài, mục 8 |

## 2. Câu chuyện

**Cả bài trong một câu:** bản đồ trợ lực không biết đường trơn nên vô-lăng nhẹ đi bất thường; đề án giữ nguyên bản đồ, mắc thêm một nhánh PID để kéo mô-men tay lái về mức mong muốn mà không cần biết hệ số bám.

| Phần | Người nghe đang hỏi | Slide | Thời gian |
|---|---|---|---|
| Vấn đề, động lực | Chuyện gì đang sai, sao không chỉnh lại bản đồ? | 1-3 | 1 phút 35 giây |
| Khảo sát, đặt bài toán | Người ta làm sao rồi, còn thiếu gì? | 4-5 | 1 phút 15 giây |
| Phương pháp | Em làm thế nào, có cơ sở không? | 6-9 | 2 phút 45 giây |
| Đã thực hiện và kết quả | Ra sao, có đáng tin không? | 10-13 | 3 phút |
| Ý nghĩa, hạn chế, tương lai | Vậy được gì, còn thiếu gì? | 14-16 | 1 phút 5 giây |

Tổng khoảng 9 phút 40 giây, là ước lượng, phải đọc bấm giờ. So với bản cũ, phần phương pháp dài thêm khoảng một phút, lấy từ khảo sát, kết quả phụ và kiểm chứng.

## 3. Slide nói (1-16)

14 slide nội dung, cộng bìa và cảm ơn. Chữ trên slide ít; câu in nghiêng là câu nối.

### Vấn đề, khảo sát, bài toán

| Slide | Giây | Trên slide | Nói gì |
|---|---|---|---|
| 1. Bìa | 15 | Như cũ | Chào hội đồng, tên, tên đề tài. |
| 2. Trợ lực thừa trên đường trơn | 45 | Như cũ: hình 3D, `T_s = T_r − T_a`, hai thanh đường khô và đường trơn | Mặt đường đẩy ngược lên vô-lăng, động cơ gánh một phần theo bản đồ chỉnh cho đường khô. Đường trơn thì phản lực giảm, bản đồ không biết, vô-lăng nhẹ bất thường. *Chỉnh lại bản đồ có hết không?* |
| 3. Vì sao bản đồ không tự sửa được | 35 | Hình đặc tính tĩnh; `ΔT_s = ΔT_r / (1 + s_m)`, `s_m ≤ K_max`; ví dụ 60 km/h, 0.3 g | Từ cân bằng tĩnh, độ lệch chỉ về 0 khi độ dốc vô hạn, mà độ dốc bị chặn vì ổn định. Ví dụ μ từ 0.8 xuống 0.35: bản đồ bù 85 %, tay lái vẫn nhẹ 5.6 %. Đây là giới hạn của cấu trúc, không phải lỗi chỉnh. *Các nghiên cứu trước xử lý thế nào?* |
| 4. Khảo sát và khoảng trống | 40 | Một bảng ba hàng: hướng, cách làm, còn thiếu (mục 4) | Hướng một cần nhận dạng mặt đường; hướng hai lo ổn định; hướng ba gần nhất nhưng bám theo chính bản đồ hoặc bỏ hẳn bản đồ. Còn thiếu: cách vừa giữ bản đồ, vừa có mục tiêu riêng, vừa không cần hệ số bám. |
| 5. Bài toán điều khiển | 35 | Bảng nhỏ: đo được `T_s, v, a_y` · không biết `μ` · điều khiển `T_a`, chặn bởi `T_a,max(v)` · sai số `e_T = T_s − T_ref(v, a_y)` · đạt khi lệch không quá 10 % lúc giữ cua · giữ bản đồ (còn trợ lực khi mất `a_y` hoặc ngoài dải mục tiêu) | Phát biểu đúng một bài toán bám giá trị đặt có nhiễu tải chưa biết: phản lực mặt đường là nhiễu, hệ số bám làm nó đổi. *Muốn khử nhiễu hằng mà không đo nó thì cần khâu tích phân.* |

### Phương pháp

| Slide | Giây | Trên slide | Nói gì |
|---|---|---|---|
| 6. Mô hình đối tượng | 35 | Sơ đồ ba khối (như cũ), dưới mỗi khối một phương trình: `J_col·d²θ₂/dt² = T_s + T_a − T_r − …`; `F_y = Magic Formula(α, μ·F_z)`; `m·a_y = F_yf + F_yr` | Mô hình phi tuyến bốn trạng thái. Hệ số bám vào lốp, đổi phản lực, rồi lên tay lái. Cột lái tự dao động khoảng 0.17 giây một chu kỳ và tắt chậm (tỉ số cản 0.17), nên bộ điều khiển phải hãm dao động. |
| 7. Đề xuất MapPID | 45 | Sơ đồ vòng kín MapPID của quyển (Hình 3.6), một dòng về chống bão hòa | Đi theo đường tín hiệu một vòng. Nhánh trên giữ nguyên. Nhánh dưới so mô-men đo với mục tiêu. Tay lái nặng hơn mục tiêu thì tăng trợ lực, nên phản hồi là âm. |
| 8. Luật điều khiển | 45 | `u_map`: bản đồ → sớm pha → trễ pha; `u_PID = K_p·e_T + ∫(K_i·e_T + K_aw·ΔT_a)dt + K_d·dT_s,f/dt`; khi xác lập `e_T = 0`, `u_PID = T_r − T_ref − M(v, T_ref)` | Ba chỗ khác PID cơ bản: vi phân trên tín hiệu đo, lọc vi phân, chống bão hòa. Phương trình cuối là ý chính: đường trơn thì nhánh PID ra số âm, đúng bằng phần trợ lực thừa. Điều kiện: hệ ổn định và động cơ chưa chạm giới hạn. |
| 9. Ổn định và cài đặt số | 40 | Công thức vòng hở `L(s)` và nghĩa từng phần; dưới trái: 68 điểm, dự trữ pha ≥ 30°, dự trữ độ lợi ≥ 2, thử lại phi tuyến; dưới phải: một bảng cách rời rạc và chu kỳ tín hiệu | Cắt vòng, đưa dao động nhỏ vào, xem sau một vòng lớn và chậm bao nhiêu. Kiểm ở 68 điểm, thử lại phi tuyến, chip tính mỗi 1 ms. |

### Đã thực hiện và kết quả

| Slide | Giây | Trên slide | Nói gì |
|---|---|---|---|
| 10. Chọn tham số cho ba bộ | 35 | Hình mặt Pareto; bảng R, S, J | Ba bộ Map, PID, MapPID: cùng xe, cùng bài lái 140 s, cùng quy tắc, chọn `J = R·S` nhỏ nhất. MapPID 2.01, PID 2.51, Map 5.31. Nói luôn: Map không có bộ nào vừa bền vững vừa lệch dưới 10 % trên bài này. *Khóa tham số, đem sang bài lái mới.* |
| 11. Kết quả khi đường trơn dần | 65 | Giữ cua: μ = 0.5, 0.33, đường khô cua gắt. Vũng nước so bằng RMS | **Slide quan trọng nhất, nói chậm.** Map lệch −1.5 %, −6.4 %, càng trơn càng lệch; có nhánh PID thì không quá 0.16 %. Vũng nước (không trượt): lệch −12.6, −0.84, −0.51 %; RMS 0.38, 0.09, 0.05 N·m. Không nói Map vượt mốc 10 % ở vũng nước hay đường khô: mốc chỉ chấm lúc giữ cua ổn định trên đường trơn. |
| 12. Giữ cua và đánh lái nhanh | 45 | Bảng sai số và độ ồn; hình chuyển làn | So với Map: sai số giảm 4.2 và 6.5 lần; khoảng một nửa sai số của Map do ma sát khô, bỏ ma sát vẫn giảm khoảng 3.4 lần. So với PID: êm hơn 8.9 % và 15.1 %, nhưng kém 10.9 % khi đánh lái nhanh. |
| 13. Kiểm tra độ tin cậy | 35 | Ba dòng: đổi thông số lốp, thử với số đo xe Golf VII, chạy trên STM32F411 | Mỗi dòng một câu. Nêu đúng mức: số đo xe ủng hộ cấu trúc lốp và thân xe; chip chạy kịp 15.1 µs trong 1 ms, xe vẫn là mô phỏng. |

### Kết luận

| Slide | Giây | Trên slide | Nói gì |
|---|---|---|---|
| 14. Kết quả tổng thể và ý nghĩa | 35 | Ba điều còn thiếu ở slide 4, mỗi điều một câu trả lời kèm số; một dòng giữ bản đồ được gì, mất gì so với PID | Không cần hệ số bám; giữ được bản đồ, thêm bằng phần mềm với tín hiệu sẵn có trên xe; có phép so ba bộ cùng quy tắc. |
| 15. Hạn chế và hướng phát triển | 25 | Hai cột, mỗi cột ba dòng | Mới là mô phỏng một xe và mã trên chip; chưa có người lái trong vòng; gần giới hạn bám có thể che dấu hiệu sắp trượt. Hướng: nhận dạng một xe rồi thử trên bàn thử, thêm người lái, thêm thao tác nhanh vào bài hiệu chỉnh, chuyển êm về bản đồ khi mất `a_y`. |
| 16. Cảm ơn | 5 | | |

Quá giờ thì rút lời ở slide 12 và 13 trước, không rút 7-9 và 11.

## 4. Nội dung slide 4

Trên slide ghi tên tác giả và năm. Khi nói thêm "trong các tài liệu em đã khảo sát".

| Hướng | Cách làm | Còn thiếu với bài toán này |
|---|---|---|
| Hiệu chỉnh trợ lực theo mặt đường (Li và Xia 2012; Fan 2014; Li 2020, 2023) | Nhiều bản đồ, hoặc cộng thêm dòng bù | Phải nhận dạng mặt đường hoặc ước lượng hệ số bám |
| Điều khiển mờ, mờ nơ-ron (Saifia 2015; Nguyen 2025) | Ổn định hóa và bám trên mô hình phi tuyến | Chưa nhắm vào phần lệch do đường trơn |
| Phản hồi mô-men lái (Zhao 2011; Lee 2018, 2021) | Đo mô-men, đưa vào vòng kín | Bám theo chính bản đồ, hoặc thay hẳn bản đồ |

Khoảng trống thứ ba, chưa có phép so chung ba kiểu điều khiển trên lốp phi tuyến và đường trơn, ghi thành một dòng dưới bảng.

## 5. Kết quả rà sơ đồ khối và ký hiệu

**Tân chốt 30/12: slide dùng đúng sơ đồ của quyển, không vẽ lại; bảng dưới chỉ để biết trước chỗ có thể bị hỏi.** Rà ba sơ đồ vòng kín trong quyển, các sơ đồ trên slide và mô hình Simulink. **Dấu và chiều tín hiệu đều đúng:** `e_T = T_s − T_ref`, tăng trợ lực thì `T_s` giảm, nên phản hồi là âm. Các chỗ còn thiếu trong sơ đồ:

| Chỗ | Vấn đề | Cách sửa trên slide |
|---|---|---|
| Sơ đồ rút gọn MapPID (slide 6 cũ) | Không phải vòng kín: thiếu khâu giới hạn, động cơ, xe, cảm biến; không thấy vi phân lấy từ `T_s` | Thay bằng sơ đồ vòng kín đầy đủ ở slide 7 |
| Sơ đồ vòng kín MapPID của quyển | Thiếu chấm nối ở chỗ rẽ `T_s,m` lên nhánh bản đồ và chỗ rẽ `v_m`; `v_m` không rõ từ đâu ra | Thêm chấm nối; cho `v` đi qua khối cảm biến |
| Khâu giới hạn (cả ba sơ đồ) | Giới hạn phụ thuộc vận tốc nhưng không vẽ tín hiệu vào | Thêm `T_a,max(v_m)` |
| Đường chống bão hòa | Quyển ghi "không vẽ trong hình" | Vẽ `ΔT_a = T_a,lim − T_a,cmd` về khâu tích phân |
| Chữ "Motor", chữ quá nhỏ khi chiếu | Lẫn tiếng Anh, không đọc được | Ghi "Động cơ"; vẽ bằng hình khối PowerPoint |
| Ký hiệu `s` | Slide 3 dùng `s` là độ dốc bản đồ, slide 7 cũ dùng `s` là biến Laplace | Độ dốc luôn viết `s_m`; `s` chỉ dành cho Laplace |
| `u_map = G₁(s)·G₂(s)·M(v, T_s)` | Nhân hàm truyền với một hàm phi tuyến là viết tắt không chặt | Vẽ thành chuỗi khối: bản đồ → `G₁(s)` → `G₂(s)` |
| `K`, `K_max`, `K_p` | Ba đại lượng khác nhau dễ lẫn: độ cứng thanh xoắn, trần độ dốc, độ lợi PID | Chú thích ngay cạnh công thức |

Quyển đã nộp không sửa. Nếu bị hỏi về chấm nối hay đường chống bão hòa thì trả lời theo chú thích hình trong quyển.

## 6. Câu hỏi có thể gặp

Dấu **[ngoài quyển]** là số tính từ mã và dữ liệu thiết kế, không có trong quyển: chỉ dùng khi trả lời và nói rõ như vậy.

### Nhóm A. Điều khiển, hàm truyền, lấy mẫu

| Câu hỏi | Ý trả lời |
|---|---|
| Hàm truyền của đối tượng là gì? (mở slide 19) | Đối tượng phi tuyến nên không có một hàm truyền duy nhất. Tuyến tính hóa quanh từng điểm giữ cua, vào `T_a`, ra `T_s`, bốn trạng thái. Nếu coi mặt đường như một lò xo `k_r`: `G(s) = −K / (J_col·s² + C_col·s + K + k_r)`. Dấu âm vì trợ lực tăng thì tay lái nhẹ. |
| Hệ kín có ổn định không, chứng minh thế nào? | Kiểm bằng dự trữ ổn định trên 68 mô hình tuyến tính, rồi mô phỏng phi tuyến với độ lợi động cơ gấp đôi và thêm trễ. Đây là kiểm tra trên các điểm và bài lái đã chọn, **không phải chứng minh ổn định toàn cục** kiểu Lyapunov. |
| Dự trữ của bộ đã chọn là bao nhiêu? | Dự trữ pha nhỏ nhất: Map 45.5°, PID 50.8°, MapPID 39.0°. Dự trữ biên độ: 5.2, 6.2, 3.1 lần. **[ngoài quyển]** MapPID thấp hơn PID vì hai nhánh cùng khuếch đại `T_s`; vẫn trên ngưỡng 30° và 2. |
| Vì sao lấy mẫu 1 ms, có đủ nhanh không? | 1 kHz là mức tài liệu nêu cho EPS. Tần số cắt lớn nhất của ba bộ khoảng 27 Hz **[ngoài quyển]**, tức lấy mẫu nhanh hơn khoảng 37 lần. |
| Rời rạc hóa thế nào? | Tích phân Euler tiến, vi phân sai phân lùi, khâu bù Tustin. Phương trình sai phân ở dự phòng 20. Hai điều kiện `T_i ≥ 10 ms` và `Δt·K_aw < 2` đều đạt (24 ms và 0.04). |
| Bộ lọc vi phân 1.64 ms gần bằng chu kỳ 1 ms, có còn đúng không? | Ở mức này bộ lọc số không còn sát bộ lọc liên tục. Nhưng sai phân lùi luôn ổn định, và mọi mô phỏng, mã trên chip đều chạy đúng bản rời rạc, nên kết quả không dựa vào phép xấp xỉ. Chỉ bước sàng lọc dùng dạng liên tục. |
| `T_i` và `T_d` gần bằng nhau (24.0 và 23.3 ms), PID thường lấy `T_i` lớn hơn nhiều? | Khi đó hai điểm không của PID là cặp phức ở khoảng 6.7 Hz, gần dao động riêng của cột lái 5.7 Hz **[ngoài quyển]**, nên có tác dụng hãm dao động này. Giá trị do tìm trên lưới; `T_d` sát cận dưới 20 ms, đã nêu là hạn chế. |
| `v`, `a_y` cập nhật 10 ms, `T_s` 1 ms thì sao? | Đã mô hình bằng khâu giữ bậc không. `a_y` chỉ đi vào mục tiêu, không đi vào vi phân, nên nấc nhảy không gây xung vi phân. |
| Có lọc chống chồng phổ không? | Mô hình cảm biến chưa có; nhiễu được cộng thẳng vào mẫu. Trên hệ thật cần thêm và phải tính trễ của nó vào vòng. |
| Trễ bao nhiêu thì mất ổn định? | Mô phỏng một chuỗi nhiễu: tới 10 ms cả ba bộ vẫn ổn định. Tuyến tính thì thận trọng hơn, MapPID chỉ chịu thêm khoảng 4 ms **[ngoài quyển]**, vì mô hình tuyến tính bỏ ma sát khô, vốn góp phần hãm dao động. Trễ đo trên hệ thử trung bình 2.1-2.8 ms, lớn nhất 6 ms. |
| Vì sao tích phân khử được lệch do đường trơn? | Phản lực đổi là nhiễu tải; khi giữ cua nó gần hằng. Tích phân chỉ dừng khi `e_T = 0`. Cần hệ ổn định và động cơ chưa chạm giới hạn. |

### Nhóm B. Chỗ dễ hiểu sai hoặc bị vặn

| Câu hỏi | Ý trả lời | Không nên nói |
|---|---|---|
| Mục tiêu `T_ref` phụ thuộc `a_y`, mà `a_y` là đầu ra của xe. Vậy có thêm một vòng phản hồi? | Đúng. Mô phỏng phi tuyến có đủ vòng này nên kết quả đã gồm nó. Bước sàng lọc tuyến tính chỉ xét vòng qua `T_s`; tính lại có thêm đường này (khâu giữ 10 ms) thì dự trữ pha nhỏ nhất là Map 45.5°, PID 47.3° (giảm 3.5°), MapPID 38.4° (giảm 0.6°), dự trữ độ lợi không đổi, cả ba vẫn ổn định **[ngoài quyển]**. | "`T_ref` là tín hiệu đặt từ ngoài." |
| Sao không làm PID thay hẳn ngay từ đầu, giữ bản đồ làm gì? | Trong dải thiết kế, đủ tín hiệu, PID bám gần bằng MapPID. Nhưng PID cần mô-men mục tiêu: `a_y` lấy từ ESC qua mạng trên xe, PID chỉ thiết kế cho 20-100 km/h. Giữ bản đồ thì ngắt nhánh PID vẫn còn trợ lực, và không phải chỉnh lại toàn bộ trợ lực. Logic ngắt **chưa thiết kế, chưa mô phỏng** (hướng phát triển). PID muốn dự phòng cũng phải mang theo một bản đồ. | "Giữ bản đồ thì bám tốt hơn", "giữ được cảm giác lái", "đã an toàn khi mất tín hiệu". |
| MapPID có tốt hơn PID không? | Không hơn ở mọi mặt. Êm hơn ở cả ba bài; bám ngang ở giữ cua, hơn 4.6 % khi đường trơn, kém 10.9 % khi đánh lái nhanh. Cái được chính là giữ bản đồ. | "MapPID là tốt nhất." |
| Em chọn Map yếu để so cho dễ? | Ba bộ cùng quy trình. Map lệch 26.2 % trên bài hiệu chỉnh phần lớn do ma sát khô và chỉ giữ cua 2 giây: bỏ ma sát còn 6.0 %. Map ở đây chưa có khối bù ma sát như ECU bán trên xe. | "Bản đồ trên xe thật không đạt 10 %." |
| `ΔT_s = ΔT_r/(1 + s_m)` lấy ở đâu, đúng khi nào? | Trừ hai phương trình cân bằng tĩnh trước và sau khi đường trơn. Đúng khi giữ cua, bỏ ma sát khô, động cơ chưa bão hòa. | |
| Đường khô thì nhánh PID có nghỉ không? | Chỉ ở chỗ bản đồ khớp mục tiêu. Bản đồ bị chặn độ dốc nên cua gắt PID vẫn cấp thêm. Muốn giữ cảm giác lái của xe có sẵn thì phải lập bảng mục tiêu khớp bản đồ xe đó. | "Đường khô PID không can thiệp." |
| Giữ tay lái đúng mục tiêu có làm mất cảm giác sắp trượt? | Có thể, ở gần giới hạn bám: `a_y` không tăng nữa nên mục tiêu đứng yên. Đề án chưa khảo sát vùng này. | "Lái an toàn hơn." |
| Mốc 10 % ở đâu ra? | Thấp hơn chênh lệch nhỏ nhất người lái nhận ra được, 10.2-18 %, đo khi không lái xe. Là thước đo của đề án. | "Dưới 10 % thì không ai nhận ra." |
| Đã kiểm chứng trên xe thật chưa? | Số đo công khai của một xe Golf VII, giả thiết đường khô, chỉ ủng hộ cấu trúc lốp và thân xe. Cột lái, phản lực và đường trơn chưa kiểm được. | "Mô hình đã được kiểm chứng." |
| Chạy trên chip có phải thử nghiệm thực tế? | Không. Chip chạy bộ điều khiển thật, xe vẫn mô phỏng trên máy tính (PIL). | "Đã thử nghiệm thực tế." |
| Giới hạn trợ lực 9.8 N·m quá nhỏ so với động cơ thật? | Suy từ nhu cầu đường khô của mô hình, chung cho cả ba bộ. Đổi thành 40 N·m thì sai số của PID và MapPID giảm khoảng một nửa ở bài đường trơn, và hai bộ ngang nhau ở đó. | |
| Năm chuỗi nhiễu có đủ kết luận? | Chỉ cho biết thứ hạng ổn định trước nhiễu cảm biến trên một xe, không đại diện cho xe khác. | "Đúng về mặt thống kê." |
| Vì sao PID, không dùng trượt, LQR, mờ? | Trọng tâm là cách ghép vào bản đồ có sẵn. PID có bốn tham số, đã được dùng cho vòng mô-men của EPS. Thay nhánh này bằng bộ khác là hướng mở. | "PID là tối ưu." |

## 7. Slide dự phòng và Simulink

| Slide | Nội dung | Dùng cho |
|---|---|---|
| 17. Mô-men lái mục tiêu | Đồ thị bảng ưa thích, mốc 10 % | Nhóm B |
| 18. Phương trình và thông số mô hình | Phương trình ba cụm và thông số | Hỏi mô hình |
| 19. Vòng hở và dự trữ ổn định | Công thức `L(s)` và ký hiệu, bảng dự trữ, đồ thị Bode tại điểm khó nhất của MapPID (ghi "tính thêm từ mô hình") | Nhóm A |
| 20. Bộ điều khiển rời rạc và trễ | Ba phương trình sai phân bên dưới; chu kỳ từng tín hiệu; trễ đo trên hệ thử | Nhóm A |
| 21. Mô hình Simulink: vòng kín | Ảnh `Model_MapPID` cấp ngoài cùng | Nhóm A |
| 22. Mô hình Simulink: khối MapPID | Ảnh bên trong khối, bảng tên khối ứng với sơ đồ vòng kín | Nhóm A |
| 23. Tham số và kết quả chi tiết | Bảng tham số, bảng kết quả, trường hợp bỏ ma sát | Nhóm B |
| 24. Thử mô hình với số đo xe Golf VII | Hình đo và mô hình, cách thử, bảng NRMSE dải 0.1-0.4 g (chương 5) | Nhóm B |
| 25. Chạy trên STM32F411 | Cấu trúc hệ thử, bảng thời gian trên chip, lệnh chip so số thực kép, trễ (chương 5) | Nhóm B |

Phương trình cho slide 20, đúng như trong Simulink và mã C:

- `u_I[k+1] = u_I[k] + Δt·(K_i·e_T[k] + K_aw·(T_a,lim[k] − T_a,cmd[k]))`
- `u_D[k] = a·u_D[k−1] + b·(T_s,m[k] − T_s,m[k−1])`, với `a = τ_f/(τ_f + Δt)`, `b = K_d/(τ_f + Δt)`
- `T_a,cmd[k] = u_map[k] + K_p·e_T[k] + u_I[k] + u_D[k]`

**Mở Simulink trực tiếp.** Model đã có sẵn, không phải làm mới: `Model/original/Controllers/{Map,PID,MapPID}/Model_*.mdl`, các khối con đặt tên theo đại lượng trong quyển.

1. Mở `Model_MapPID` bằng MATLAB R2023a trên laptop sẽ mang đi, chạy thử một lần đủ 100 giây.
2. So từng khối với sơ đồ slide 7; tên nào khác thì ghi ra (trong model mục tiêu tên là `T_d_ref`, slide ghi `T_ref`).
3. Tập đi đường tín hiệu trong model khoảng một phút, không đọc mã.
4. Lưu sẵn kết quả chạy và ảnh chụp, phòng khi MATLAB không mở được lúc bảo vệ.

## 8. Đã chốt khi dựng

Tân bảo "làm lại slide hoàn chỉnh theo flow này" (29/12), nên ba đề nghị của kế hoạch được áp dụng. Muốn đổi thì nói:

1. Bậc μ = 0.24 đã bỏ khỏi slide 11 (Tân chốt 30/12): quyển ghi mô hình chỉ áp dụng khi góc trượt thân xe không quá 10°, còn ở bậc đó góc này tới khoảng 16° (dữ liệu Simulink đã lưu, chuỗi nhiễu 99999). Quyển đã nộp vẫn in −13.94 %; nếu bị hỏi thì trả lời như ở lời nói slide 11.
2. Tổng 23 slide, hơn kế hoạch một slide: ảnh Simulink tách hai slide (21, 22) cho đọc được.
3. Slide 19 có số và đồ thị ngoài quyển (dự trữ ổn định, Bode), ghi "tính thêm từ mô hình". Mã tính: `tools/ppt_baove/matlab_assets.m`.

## 9. Việc còn lại

1. Đọc lời nói bấm giờ. Ước lượng theo số âm tiết: 7,5 phút ở nhịp 3,5 âm tiết/giây, 8,7 phút ở nhịp 3,0, chưa tính lúc chỉ hình và chuyển slide.
2. Mở `Model_MapPID` trên laptop mang đi và chạy đủ 100 giây (mục 7). Trên PC đã chạy lại: `E_RMS` = 0.2498 N·m, khớp quyển. Ảnh slide 21, 22 là bố cục đã sắp lại; mở model thật thì khối nằm khác và có chỗ đè nhau.
3. Gửi thầy `PPT_main` cùng `PPT_main_loinoi.md`.

Template của trường, cách dựng và quy tắc trình bày giữ như `Documents/Shared/quytac/QuyTac_PPT.md`.

## 10. Không nói

"Giảm tai nạn", "lái an toàn hơn", "nghiên cứu đầu tiên", "dùng được ngay cho mọi xe", "tối ưu nhất". Đề án chưa thử với người lái hay xe thật nên không có căn cứ.
