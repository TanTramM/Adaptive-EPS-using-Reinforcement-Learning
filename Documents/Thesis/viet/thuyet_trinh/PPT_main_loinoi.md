# Lời nói (script thuyết trình)

File slide: `PPT_main.pptx`. Lời nói cũng nằm trong Notes của từng slide. Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình. Phần trong ngoặc kép là lời nói; phần "Giải thích" để đọc hiểu, không đọc ra khi trình bày.

# Vấn đề, khảo sát, bài toán

## Slide 1. Trang bìa

"Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày đề án bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, do thầy Phùng Thanh Huy hướng dẫn."

## Slide 2. Trợ lực thừa trên đường trơn

"Khi xe vào cua, mặt đường đẩy ngược lên vô-lăng. Động cơ điện trên cột lái gánh bớt một phần, tay người lái chịu phần còn lại. Động cơ gánh bao nhiêu thì tra từ một bản đồ trợ lực, chỉnh sẵn cho đường khô. Khi đường trơn, lực đẩy ngược giảm, mà bản đồ không có tín hiệu nào báo đường trơn, nên vẫn giúp nhiều hơn mức cần. Vô-lăng nhẹ đi bất thường, người lái dễ đánh lái quá tay. Đó là trợ lực thừa. Vậy chỉnh lại bản đồ có hết không?"

**Giải thích, nếu bị hỏi**

- `T_s = T_r − T_a`: tay người lái chịu (`T_s`) bằng phản lực mặt đường (`T_r`) trừ phần động cơ gánh (`T_a`).
- Đường trơn: `T_r` giảm, `T_a` vẫn tra theo bản đồ đường khô, nên vô-lăng nhẹ đi quá mức.

## Slide 3. Vì sao bản đồ không tự sửa được

"Câu trả lời là không. Lấy hai phương trình cân bằng trước và sau khi đường trơn rồi trừ nhau, độ lệch ở tay lái bằng độ giảm của phản lực chia cho một cộng độ dốc bản đồ. Độ lệch chỉ về không khi độ dốc vô hạn, mà độ dốc bị chặn vì ổn định. Ví dụ hệ số bám từ 0.8 xuống 0.35, bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 %. Đây là giới hạn của cấu trúc. Vậy các nghiên cứu trước làm thế nào?"

**Giải thích, nếu bị hỏi**

- `ΔT_s = ΔT_r / (1 + s_m)`: tay lái lệch bằng phần phản lực giảm, chia cho một cộng độ dốc bản đồ `s_m`.
- Lấy từ đâu: trừ hai phương trình cân bằng tĩnh trước và sau khi đường trơn.
- Đúng khi nào: đang giữ cua, bỏ ma sát khô, động cơ chưa chạm giới hạn.
- **Độ dốc** là tay lái thêm 1 N·m thì trợ lực tăng thêm bao nhiêu. Dốc quá thì vòng kín dễ mất ổn định, nên bị chặn.

## Slide 4. Khảo sát và khoảng trống

"Có ba hướng. Hướng thứ nhất chỉnh trợ lực theo mặt đường, nhưng phải nhận dạng mặt đường hoặc ước lượng hệ số bám. Hướng thứ hai dùng điều khiển mờ, lo ổn định, chưa nhắm vào phần lệch do đường trơn. Hướng thứ ba đưa mô-men tay lái vào vòng kín, gần đề án nhất, nhưng hoặc bám theo chính bản đồ, hoặc bỏ hẳn bản đồ. Trong các tài liệu em đã khảo sát, chưa có cách vừa giữ bản đồ, vừa có mục tiêu riêng, vừa không cần hệ số bám."

**Giải thích, nếu bị hỏi**

- Khi nói về khoảng trống, luôn kèm "trong các tài liệu em đã khảo sát". Không nói "nghiên cứu đầu tiên".

## Slide 5. Bài toán điều khiển

"Từ đó em đặt bài toán. Đo được mô-men tay lái, vận tốc và gia tốc ngang. Không đo được hệ số bám, nó làm phản lực đổi, giống một nhiễu tải. Điều khiển mô-men trợ lực, có giới hạn theo vận tốc. Yêu cầu khi giữ cua là tay lái lệch mục tiêu không quá 10 %, và giữ bản đồ sẵn có. Lý do: mục tiêu lái cần gia tốc ngang lấy từ bộ ổn định điện tử và chỉ có trong một dải vận tốc, còn bản đồ chỉ cần mô-men và vận tốc, nên vẫn làm nền được khi thiếu mục tiêu. Muốn khử một nhiễu gần hằng mà không đo nó thì cần khâu tích phân."

**Giải thích, nếu bị hỏi**

- **Nhiễu tải:** tác động từ ngoài làm lệch đầu ra mà bộ điều khiển không đo được. Ở đây là thay đổi của phản lực do hệ số bám.
- **Mốc 10 % ở đâu ra?** Thấp hơn chênh lệch nhỏ nhất người lái nhận ra được (10.2-18 %, đo khi không lái xe). Là thước đo của đề án, không nói "dưới 10 % thì không ai nhận ra".
- **Vì sao giữ bản đồ?** Xem slide 14.

# Phương pháp

## Slide 6. Mô hình đối tượng

"Đối tượng gồm ba cụm nối vòng: cột lái, lốp và thân xe, tổng cộng bốn trạng thái, lốp và phản lực là phi tuyến. Đường đỏ cho thấy hệ số bám đi vào lốp, đổi phản lực, rồi lên tay lái. Cột lái là một vật quay có quán tính, cản và ma sát khô. Lốp theo công thức Magic Formula, lực lớn nhất tỉ lệ với hệ số bám. Thân xe là mô hình xe đạp. Cột lái tự dao động chu kỳ khoảng 0.17 giây và tắt chậm, nên bộ điều khiển phải hãm dao động."

**Giải thích, nếu bị hỏi**

- Bốn trạng thái: góc và vận tốc góc cột lái, góc trượt thân xe, vận tốc quay thân xe.
- Cột lái dao động riêng khoảng 5.7 Hz (chu kỳ 0.174 s), tỉ số cản 0.17, tức tắt chậm.
- Hệ số bám đi vào lốp ở đỉnh lực ngang và vệt lốp, nên đổi phản lực rồi mới lên tay lái.

## Slide 7. Đề xuất MapPID

"Đây là vòng kín đầy đủ, đúng như trong đề án. Nhánh Map là bản đồ và khâu bù, giữ nguyên. Nhánh PID là phần thêm vào: lấy mô-men đo được trừ mô-men mục tiêu tính từ vận tốc và gia tốc ngang. Hai nhánh cộng lại, qua khâu giới hạn, đến động cơ rồi vào xe, cảm biến đo lại và khép vòng. Tay lái nặng hơn mục tiêu thì tăng trợ lực, mô-men giảm, nên phản hồi là âm. Khi lệnh chạm giới hạn, phần bị cắt được đưa về khâu tích phân để nó không cộng dồn."

**Giải thích, nếu bị hỏi**

- **Đi một vòng:** mục tiêu trừ mô-men đo ra sai số, PID tính lệnh, cộng với nhánh Map, qua giới hạn, động cơ, xe, cảm biến rồi về.
- **Phản hồi âm:** `e_T = T_s − T_ref`. Tay lái nặng hơn mục tiêu thì tăng trợ lực, `T_s` giảm về mục tiêu.
- **Mục tiêu phụ thuộc `a_y`, mà `a_y` là đầu ra của xe, vậy có thêm một vòng?** Đúng. Mô phỏng phi tuyến đã có vòng này. Sàng lọc tuyến tính chỉ xét vòng qua `T_s`; tính thêm đường này thì dự trữ pha là Map 45.5°, PID 47.3°, MapPID 38.4°, vẫn ổn định [ngoài quyển].
- **Hình thiếu gì** (biết trước để trả lời): không vẽ đường chống bão hòa; hai chỗ rẽ (`v_m`, `T_s,m` lên nhánh Map) không có chấm nối; khối động cơ ghi "Motor".

## Slide 8. Luật điều khiển

"Nhánh bản đồ có hai khâu bù: sớm pha để bớt rung, trễ pha để bớt nhiễu. Nhánh PID thì P đáp theo sai số, I khử phần lệch do đường trơn, D hãm dao động cột lái. PID này khác PID cơ bản ở ba chỗ: vi phân chỉ lấy trên mô-men đo, vi phân có lọc, và chống bão hòa tích phân. Điểm chính là phương trình dưới cùng: khi giữ cua, sai số bằng không, nên nhánh PID ra đúng phần chênh giữa phản lực, mục tiêu và bản đồ. Đường trơn thì con số này âm, chính là phần trợ lực thừa bị rút đi. Điều kiện là hệ ổn định và động cơ chưa chạm giới hạn."

**Giải thích, nếu bị hỏi**

**Nhánh bản đồ**

- **Bảng M:** nhận vận tốc và mô-men tay lái, trả mô-men trợ lực. Độ dốc không quá `K_max = 6.77`.
- **Khâu bù** `(τ_in·s + 1)/(τ_out·s + 1)`: tín hiệu đổi chậm thì độ lợi bằng 1, nên trợ lực khi giữ cua không đổi; chỉ tác động lên phần đổi nhanh.
- **Sớm pha G1** (29.8 ms, 1.49 ms, `τ_in > τ_out`): phản ứng theo cả tốc độ thay đổi, bù độ chậm của vòng nên bớt rung. Bù tối đa khoảng 65° quanh 24 Hz, đổi lại phóng to phần rất nhanh tới 20 lần [ngoài quyển].
- **Trễ pha G2** (35.6 ms, 93.6 ms, `τ_in < τ_out`): làm nhỏ phần đổi nhanh còn khoảng 0.38 lần, chậm thêm tối đa khoảng 27° quanh 3 Hz [ngoài quyển].
- **Vì sao đã sớm pha còn trễ pha?** Sớm pha phóng to nhiễu cảm biến, trễ pha kéo bớt lại; hai khâu đặt ở hai dải tần khác nhau.

**Nhánh PID**

- **P** đáp theo sai số hiện tại. **I** cộng dồn sai số, chỉ dừng khi sai số bằng 0, nên khử được lệch do đường trơn mà không cần biết hệ số bám. **D** phản ứng theo tốc độ đổi của mô-men đo, hãm dao động cột lái.
- **Vi phân lấy trên `T_s` đo:** mục tiêu đổi theo `a_y` từng nấc 10 ms; đạo hàm một cái nấc ra xung nhọn làm động cơ giật.
- **Lọc vi phân** `τ_f = T_d/N` (23.3 ms / 14.2 = 1.64 ms): đạo hàm phóng to nhiễu, bộ lọc chặn mức phóng to. `N` càng lớn lọc càng ít.
- **Chống bão hòa:** lệnh vượt giới hạn thì tích phân vẫn cộng dồn, lúc hết bị chặn trợ lực vọt quá. Lấy phần bị cắt (`T_a,lim − T_a,cmd`), nhân `K_aw`, đưa ngược vào tích phân. `K_aw = 1/√(T_i·T_d)`, khoảng 42.

**Phương trình xác lập:** giữ cua thì `e_T = 0`, nên `u_PID = T_r − T_ref − M(v, T_ref)`: nhánh PID chỉ bù phần bản đồ chưa làm được; đường trơn thì số này âm, tức rút bớt trợ lực thừa.

## Slide 9. Ổn định và cài đặt số

"Thiết kế không dựa vào thử sai. Công thức trên là vòng hở khi xe đang giữ cua: để xét ổn định, em cắt vòng, đưa một dao động nhỏ vào và xem sau một vòng nó lớn và chậm bao nhiêu. Kiểm ở 68 trạng thái giữ cua, yêu cầu còn dự trữ cả về khuếch đại lẫn chậm trễ, sau đó thử lại trên mô hình phi tuyến đầy đủ. Bộ điều khiển tính mỗi một mili giây, đúng như mã trên chip. Vậy chọn tham số thế nào để so công bằng?"

**Giải thích, nếu bị hỏi**

**Công thức vòng hở.** Cắt vòng, đưa một dao động nhỏ vào, xem sau một vòng nó lớn và chậm bao nhiêu. Nếu quay về không nhỏ đi và chậm đúng nửa chu kỳ thì nó tự nuôi mình, tức mất ổn định. `[…]` là hai nhánh cộng lại; `G_m` là động cơ; `e^(−sΔt)` là trễ 1 ms; `−G` là cột lái và xe (trợ lực tăng thì `T_s` giảm); `s` là biến Laplace.

**Sàng lọc**

- 68 điểm: xe phi tuyến nên lấy gần đúng tuyến tính quanh 17 vận tốc × 4 mức gia tốc ngang.
- Dự trữ độ lợi ≥ 2: khuếch đại cả vòng tăng đến 2 lần vẫn ổn định.
- Dự trữ pha ≥ 30°: còn chịu thêm chậm trễ bằng 30/360 chu kỳ; MapPID 39° ứng với khoảng 4 ms [ngoài quyển].
- Thử lại phi tuyến vì bản tuyến tính bỏ qua ma sát khô và giới hạn trợ lực.

**Cài đặt số, công thức**

- Tích phân, Euler tiến: `u_I[k+1] = u_I[k] + Δt·(K_i·e_T[k] + K_aw·ΔT_a[k])`. Cộng diện tích hình chữ nhật; đủ sát khi `Δt/T_i ≤ 0.1` (ở đây 0.04).
- Vi phân có lọc, sai phân lùi: `u_D[k] = a·u_D[k−1] + b·(T_s[k] − T_s[k−1])`, `a = τ_f/(τ_f+Δt)`, `b = K_d/(τ_f+Δt)`. `a` luôn giữa 0 và 1 nên ổn định, không dao động giả.
- Sớm, trễ pha, Tustin (hình thang): `(2τ_out+Δt)·y[k] = (2τ_out−Δt)·y[k−1] + (2τ_in+Δt)·x[k] − (2τ_in−Δt)·x[k−1]`. Giữ khâu ổn định với mọi `Δt`, độ lợi tĩnh đúng bằng 1.

**Câu dễ bị hỏi**

- **Vì sao 1 ms?** Tần số cắt cao nhất khoảng 27 Hz, lấy mẫu 1000 Hz nhanh hơn khoảng 37 lần [ngoài quyển].
- **Trễ 1 ms ảnh hưởng bao nhiêu?** Ở 27 Hz làm mất gần 10° pha; bước sàng lọc đã tính.
- **Sàng lọc liên tục mà chip chạy rời rạc?** Sàng lọc chỉ để loại nhanh; mô phỏng chấm kết quả và mã trên chip chạy bản rời rạc.
- **`τ_f` = 1.64 ms gần bằng `Δt`?** Không còn sát bản liên tục nhưng vẫn ổn định; kết quả đo trên chính bản rời rạc.
- **`v`, `a_y` 10 ms thì sao?** Giữ nguyên giá trị giữa hai lần; `a_y` chỉ đi vào mục tiêu, không qua khâu vi phân.
- **Lọc chống chồng phổ?** Chưa mô hình; trên hệ thật phải thêm và tính trễ của nó.

# Thực hiện và kết quả

## Slide 10. Chọn tham số cho ba bộ

"Trên cùng chiếc xe em so ba bộ: Map chỉ có bản đồ, PID thay hẳn bản đồ, và MapPID là đề xuất. Ba bộ dùng chung bài lái 140 giây và chung quy tắc: loại bộ dễ mất ổn định, rồi lấy bộ cân bằng nhất giữa bám sát và êm, tức tích J nhỏ nhất. MapPID 2.01, PID 2.51, Map 5.31. Riêng Map không có bộ nào vừa qua phép thử bền vững vừa lệch dưới 10 % trên bài này. Sau bước này tham số được khóa lại, đem sang các bài lái mới."

**Giải thích, nếu bị hỏi**

- **R** là sai số bám, **S** là độ giật nhanh của mô-men trợ lực, **J = R·S**: càng nhỏ càng cân bằng, không phải tự đặt trọng số.
- **Mặt Pareto:** các bộ tham số mà muốn bám tốt hơn thì phải chịu giật hơn.
- **Vì sao Map không đạt 10 % trên bài này?** Phần lớn do ma sát khô và đoạn giữ cua chỉ 2 s; bỏ ma sát còn 6.0 %. Map ở đây chưa có khối bù ma sát như ECU bán trên xe.

## Slide 11. Kết quả khi đường trơn dần

"Đây là kết quả quan trọng nhất. Xe giữ cua ở 60 km/h, góc vô-lăng không đổi, mặt đường trơn dần qua hai bậc. Trên hình, đường xanh dương là Map, cam là PID, xanh lá là MapPID, nét đứt là mục tiêu. Tay lái của Map nhẹ dần so với mục tiêu: 1.5 %, rồi 6.4 %, càng trơn càng lệch, đúng như công thức ở phần đầu. Thêm nhánh PID thì tay lái bám lại mục tiêu: lệch không quá 0.16 %, dù không biết hệ số bám. Đi qua vũng nước dài 2 giây, tay lái của Map nhẹ hơn mục tiêu trung bình 12.6 %, còn MapPID chỉ 0.51 %; sai số hiệu dụng cũng nhỏ hơn khoảng 8 lần. Trên đường khô khi cua gắt, bản đồ bị chặn độ dốc nên Map nặng hơn mục tiêu 32.3 %, còn hai bộ có PID lệch dưới 0.05 %."

**Giải thích, nếu bị hỏi**

- Số trên slide là độ lệch có dấu của tay lái so với mục tiêu, tính ở 2 s cuối mỗi bậc; âm nghĩa là nhẹ hơn mục tiêu.
- PID và MapPID không dùng hệ số bám; khâu tích phân tự bù.
- **−12.6 % ở vũng nước có phải vượt mốc 10 % không?** Đó là trung bình cả đoạn quá độ 2 s. Mốc 10 % chỉ chấm lúc giữ cua đã ổn định, nên em dùng số này để so ba bộ, không chấm đạt hay không đạt.
- **Ở vũng nước xe có trượt không?** Góc trượt thân xe chỉ tới khoảng 3° [ngoài quyển], còn trong miền áp dụng 10° của mô hình.
- **Quyển còn bậc μ = 0.24 (−13.94 %), sao không đưa lên slide?** Quyển ghi mô hình chỉ áp dụng khi góc trượt thân xe không quá 10°. Ở bậc đó góc này tới khoảng 16° [ngoài quyển], tức xe đã gần mất ổn định, nên em không dùng làm bằng chứng.
- **Vậy Map có đạt mốc 10 % trên đường trơn không?** Ở hai bậc 0.5 và 0.33 thì đạt. Không nói "Map không đạt"; nói Map lệch tăng theo độ trơn, còn hai bộ có PID lệch nhỏ hơn nhiều lần.
- **Vì sao cua gắt Map lại nặng hơn?** Bản đồ bị chặn độ dốc nên cấp thiếu; đây không phải trợ lực thừa. Không chấm đạt hay không đạt, vì mốc 10 % đặt cho đường trơn.

## Slide 12. Kết quả khi giữ cua và đánh lái nhanh

"Hai bài còn lại là giữ cua trên đường khô và đánh lái liên tục. So với Map, MapPID giảm sai số bám 4.2 lần và 6.5 lần. Khoảng một nửa sai số của Map do ma sát khô ở cột lái; bỏ ma sát ở cả ba bộ, MapPID vẫn giảm 3.5 và 3.4 lần. Đổi lại trợ lực ồn hơn Map. So với PID, MapPID êm hơn 8.9 % và 15.1 %, bám ngang nhau khi giữ cua, nhưng kém 10.9 % khi đánh lái nhanh."

**Giải thích, nếu bị hỏi**

- **MapPID có tốt hơn PID không?** Không hơn mọi mặt: ít giật hơn, bám ngang khi giữ cua, hơn 4.6 % khi đổi hệ số bám, kém 10.9 % khi lái nhanh.
- Kém khi lái nhanh do độ lợi nhánh PID của MapPID nhỏ hơn, không do bản đồ.

## Slide 13. Kiểm tra độ tin cậy

"Em kiểm lại ba việc. Một, tăng cánh tay đòn của lốp, thông số đề án tự chọn, thêm 25 %: Map lệch từ 9.5 % lên hơn 54 %, MapPID vẫn 0.64 %. Hai, em thử mô hình với số đo công khai của xe Golf VII: có lốp sai 20.6 %, bỏ lốp sai 67.5 %, nên phần lốp là cần. Ba, chạy mã C trên STM32: hơn một triệu rưỡi nhịp không lỡ nhịp nào, tính lâu nhất 15 micrô giây trong chu kỳ 1 mili giây."

**Giải thích, nếu bị hỏi**

- Số đo xe Golf VII chỉ ủng hộ cấu trúc lốp và thân xe (giả thiết đường khô); không nói "mô hình đã được kiểm chứng".
- STM32 chạy bộ điều khiển thật, xe vẫn mô phỏng trên máy tính (PIL); không nói "đã thử nghiệm thực tế".

# Kết quả tổng thể, hạn chế, tương lai

## Slide 14. Kết quả tổng thể và ý nghĩa

"Quay lại ba điều còn thiếu lúc đầu. Không cần biết hệ số bám: tay lái lệch không quá 0.16 % khi giữ cua trên đường trơn. Giữ được bản đồ mà vẫn có mục tiêu riêng: sai số giảm 4.2 và 6.5 lần, bản đồ không sửa gì. Có phép so chung ba bộ cùng một quy tắc: PID một mình cũng bám tốt, còn MapPID ít giật hơn. Vì sao không làm PID thay hẳn bản đồ? PID chỉ làm việc khi có mô-men mục tiêu; giữ bản đồ thì ngắt nhánh PID vẫn còn trợ lực. Đây là khả năng của cấu trúc, em chưa mô phỏng việc chuyển đổi. Cái mất là bám kém PID khi đánh lái nhanh. Về ý nghĩa, cách này thêm được bằng phần mềm, dùng tín hiệu sẵn có trên xe, không cần nhận dạng mặt đường."

**Giải thích, nếu bị hỏi**

**Sao không làm PID thay hẳn ngay từ đầu, giữ bản đồ làm gì?**

- Trong dải thiết kế, đủ tín hiệu, PID bám gần bằng MapPID. Nói thẳng điều đó.
- PID cần mô-men mục tiêu: `a_y` lấy từ ESC qua mạng trên xe, và PID chỉ thiết kế cho 20-100 km/h.
- Giữ bản đồ thì ngắt nhánh PID vẫn còn trợ lực, và không phải chỉnh lại toàn bộ trợ lực.
- **Logic ngắt nhánh PID chưa thiết kế, chưa mô phỏng**: là khả năng của cấu trúc và hướng phát triển.
- PID muốn có dự phòng cũng phải mang theo một bản đồ, tức lại thành MapPID.
- Không nói "giữ bản đồ thì bám tốt hơn" hay "giữ được cảm giác lái": khi nhánh PID chạy, mô-men giữ cua do mục tiêu quyết định.

## Slide 15. Hạn chế và hướng phát triển

"Đề án còn hạn chế. Kết quả mới dừng ở mô phỏng một bộ thông số xe và mã trên vi điều khiển, chưa thử trên hệ lái thật. Chưa có người lái trong vòng. Gần giới hạn bám, giữ tay lái đúng mục tiêu có thể che dấu hiệu lốp sắp trượt. Hướng tiếp theo là nhận dạng một xe cụ thể rồi thử trên bàn thử, thêm mô hình người lái, chỉnh lại nhánh PID cho thao tác nhanh, và thiết kế việc chuyển êm về bản đồ khi mất gia tốc ngang hoặc ra ngoài dải mục tiêu."

**Giải thích, nếu bị hỏi**

- Gần giới hạn bám, `a_y` không tăng nữa nên mục tiêu đứng yên, tay lái không nhẹ đi để báo sắp trượt. Đề án chưa khảo sát vùng này.

## Slide 16. Cảm ơn

"Em xin cảm ơn quý Thầy Cô đã lắng nghe. Em kính mời Hội đồng đặt câu hỏi ạ."

# Dự phòng

## Slide 17. Mô-men lái mục tiêu

"Dùng khi hỏi mục tiêu lấy ở đâu, vì sao 10 %. Bảng của Li và Xia cho biết người lái thích vô-lăng nặng bao nhiêu theo vận tốc và gia tốc ngang. Mốc 10 % thấp hơn chênh lệch nhỏ nhất người lái nhận ra được trong phép đo tĩnh của Deborne, nên là thước đo của đề án, chưa phải kết luận về cảm giác lái."

**Giải thích, nếu bị hỏi**

- Bảng mô-men ưa thích theo vận tốc và gia tốc ngang; mốc 10 % xem slide 5.

## Slide 18. Phương trình và thông số mô hình

"Dùng khi hỏi về mô hình. Hệ số bám đi vào lốp ở hai chỗ: đỉnh lực ngang và vệt lốp. Đường trơn thì cánh tay đòn ngắn lại nên phản lực giảm. Mô hình thân xe chỉ đúng khi góc trượt nhỏ, không dùng khi xe đã trượt."

**Giải thích, nếu bị hỏi**

- Mô hình xe đạp chỉ đúng khi góc trượt nhỏ, không dùng khi xe đã trượt.

## Slide 19. Vòng hở và dự trữ ổn định

"Dùng khi hỏi hàm truyền và dự trữ ổn định. Đối tượng phi tuyến nên không có một hàm truyền duy nhất; tuyến tính hóa quanh từng điểm giữ cua. Số trên bảng là nhỏ nhất trên 68 điểm, tính thêm từ mô hình. Kể cả đường gia tốc ngang vào mô-men mục tiêu thì dự trữ pha chỉ giảm vài độ, hệ vẫn ổn định. Đây là kiểm tra tại các điểm đã chọn, không phải chứng minh ổn định toàn cục."

**Giải thích, nếu bị hỏi**

- **Có một hàm truyền của đối tượng không?** Không, đối tượng phi tuyến; mỗi điểm giữ cua có một bản tuyến tính riêng.
- **Đã chứng minh ổn định chưa?** Chỉ kiểm trên 68 điểm và các bài lái đã chọn, không phải chứng minh toàn cục.
- **Vì sao MapPID dự trữ thấp hơn PID?** Hai nhánh cùng khuếch đại `T_s`; vẫn trên ngưỡng 30° và 2. Số dự trữ là [ngoài quyển].

## Slide 20. Bộ điều khiển rời rạc và trễ

"Dùng khi hỏi lấy mẫu và rời rạc hóa. Chu kỳ một mili giây nhanh hơn tần số cắt lớn nhất khoảng 37 lần. Bộ lọc vi phân 1.64 mili giây gần bằng chu kỳ, nhưng sai phân lùi luôn ổn định, và mô phỏng cũng như mã trên chip đều chạy đúng bản rời rạc. Trên hệ thật cần thêm lọc chống chồng phổ và tính trễ của nó vào vòng."

**Giải thích, nếu bị hỏi**

- Công thức và câu hỏi về lấy mẫu: xem slide 9. Công thức Tustin chưa có trên slide, chỉ có ở mục slide 9 của file này.
- `T_i ≥ 10 ms` và `Δt·K_aw < 2` đều đạt (24 ms và 0.04).

## Slide 21. Mô hình Simulink: vòng kín

"Dùng khi hỏi Simulink. Đi một vòng: góc lái và hệ số bám vào khối Plant, qua khối Sensors, vào MapPID, ra lệnh, qua khối giới hạn và động cơ rồi về Plant. Khối Delay_ctrl và Gain_act dùng cho phép thử thêm trễ và tăng độ lợi; bình thường không trễ, độ lợi bằng một."

**Giải thích, nếu bị hỏi**

- Tập đi một vòng tín hiệu trong model khoảng một phút, không đọc mã.

## Slide 22. Mô hình Simulink: khối MapPID

"Trong khối MapPID: nhánh bản đồ ở trên, khối Reference tính mục tiêu, Sum_eT ra sai số, rồi ba khâu P, I, D, phần chống bão hòa, và Sum_Ta cộng hai nhánh. Trong model mục tiêu có tên T_d_ref, trên slide ghi T_ref."

**Giải thích, nếu bị hỏi**

- Trong model mục tiêu tên là `T_d_ref`, slide ghi `T_ref`.

## Slide 23. Tham số và kết quả chi tiết

"Dùng khi hỏi tham số, sai số, hoặc vì sao Map lệch nhiều. Ma sát khô làm cột lái về cân bằng chậm: giữ cua 2 giây thì lệch 25.4 %, giữ 4 giây còn 5.9 %. Giây thứ 9 đến 10 của bài đường khô lệnh chạm giới hạn, chiếm 81 % tổng bình phương sai số của PID và MapPID. Cua gắt 45 km/h, 0.35 g, tay lái của Map nặng hơn mục tiêu 32 % vì bản đồ bị chặn độ dốc."

**Giải thích, nếu bị hỏi**

- Map lệch 25.4 % khi giữ cua 2 s nhưng 5.9 % khi giữ 4 s: là do ma sát khô làm về cân bằng chậm.

## Slide 24. Thử mô hình với số đo xe Golf VII

"Dùng khi hỏi phần thử với số đo thật. Số đo công khai của một xe Golf VII. Em đưa đúng góc bánh trước và vận tốc xe đã chạy vào mô hình lốp và thân xe, rồi so gia tốc ngang tính được với số đo. Độ cứng lốp nhận dạng trên ba tệp, chấm trên hai tệp khác. Ở dải 0.1 đến 0.4 g sai số là 20.6 % với thông số của xe, 35.2 % với thông số đề án, và 67.5 % nếu bỏ mô hình lốp."

**Giải thích, nếu bị hỏi**

- **Số đo lấy ở đâu?** Bộ số đo công khai của trung tâm JKK, Đại học Széchenyi István: xe Golf VII Variant 1.4 TSI, không kèm thông số xe và mặt đường.
- **Vì sao chỉ kiểm lốp và thân xe?** Bộ số đo không có mô-men cột lái và phản lực theo cách đề án cần, cũng không có đường trơn.
- **Thông số xe lấy đâu?** Chiều dài cơ sở 2.63 m theo tài liệu; khối lượng 1380 kg, vị trí trọng tâm và quán tính là giả định; độ cứng lốp nhận dạng bằng bình phương tối thiểu.
- **Giả định sai thì sao?** Đổi khối lượng ±10 %, trọng tâm, quán tính ±20 % rồi nhận dạng lại: NRMSE dải gộp đổi không quá 0.15 điểm.
- **Vì sao bỏ dải dưới 0.1 g?** Tín hiệu đo quá nhỏ nên NRMSE cao ở mọi mô hình.
- **Sai số 20.6 % có lớn không?** Đề án không đặt ngưỡng đạt; ý nghĩa là so với 67.5 % khi bỏ mô hình lốp.

## Slide 25. Chạy trên vi điều khiển STM32F411

"Dùng khi hỏi phần STM32. Chip chạy mã C của bộ điều khiển theo ngắt một mili giây, máy tính mô phỏng xe, cảm biến và động cơ. Tính lâu nhất 15 micrô giây, không lỡ nhịp nào. Lệnh trên chip lệch rất nhỏ so với bản tính trên máy. Đường truyền có trễ nên sai số tăng vài phần trăm, thứ hạng ba bộ vẫn giữ. Đây là bộ xử lý trong vòng mô phỏng, chưa phải thử trên xe."

**Giải thích, nếu bị hỏi**

- **PIL khác HIL chỗ nào?** PIL: chỉ bộ xử lý là phần cứng thật, trao đổi số liệu qua cổng nối tiếp. HIL còn có cảm biến, cơ cấu chấp hành hoặc tín hiệu điện thật.
- **Chip:** STM32F411VET6, ARM Cortex-M4, 100 MHz, số thực đơn 32 bit; ngắt định thời 1 kHz.
- **Mã C:** viết tay theo phương trình sai phân; bảng tra và hệ số xuất tự động từ tệp tham số.
- **Vì sao lệnh trên chip khác máy tính một chút?** Chip dùng số thực đơn, máy tính dùng số thực kép.
- **Sao sai số tăng khi chạy thời gian thực?** Do trễ đường truyền; so với mô phỏng có cùng trễ thì gần như trùng.
- Không nói "đã thử nghiệm thực tế" hay "đã chạy trên xe".
