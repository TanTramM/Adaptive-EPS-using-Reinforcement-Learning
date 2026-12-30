# -*- coding: utf-8 -*-
"""Phần "Giải thích, nếu bị hỏi" ghi dưới lời nói của từng slide trong PPT_main_loinoi.md (không đưa vào Notes của slide).
Khóa là số slide trong PPT_main; đổi thứ tự slide thì đổi khóa ở đây. Dấu [ngoài quyển]: số tính thêm, không có trong quyển."""

EXPLAIN = {
    2: """
- `T_s = T_r − T_a`: tay người lái chịu (`T_s`) bằng phản lực mặt đường (`T_r`) trừ phần động cơ gánh (`T_a`).
- Đường trơn: `T_r` giảm, `T_a` vẫn tra theo bản đồ đường khô, nên vô-lăng nhẹ đi quá mức.
""",
    3: """
- `ΔT_s = ΔT_r / (1 + s_m)`: tay lái lệch bằng phần phản lực giảm, chia cho một cộng độ dốc bản đồ `s_m`.
- Lấy từ đâu: trừ hai phương trình cân bằng tĩnh trước và sau khi đường trơn.
- Đúng khi nào: đang giữ cua, bỏ ma sát khô, động cơ chưa chạm giới hạn.
- **Độ dốc** là tay lái thêm 1 N·m thì trợ lực tăng thêm bao nhiêu. Dốc quá thì vòng kín dễ mất ổn định, nên bị chặn.
""",
    4: """
- Khi nói về khoảng trống, luôn kèm "trong các tài liệu em đã khảo sát". Không nói "nghiên cứu đầu tiên".
""",
    5: """
- **Nhiễu tải:** tác động từ ngoài làm lệch đầu ra mà bộ điều khiển không đo được. Ở đây là thay đổi của phản lực do hệ số bám.
- **Mốc 10 % ở đâu ra?** Thấp hơn chênh lệch nhỏ nhất người lái nhận ra được (10.2-18 %, đo khi không lái xe). Là thước đo của đề án, không nói "dưới 10 % thì không ai nhận ra".
- **Vì sao giữ bản đồ?** Xem slide 14.
""",
    6: """
- Bốn trạng thái: góc và vận tốc góc cột lái, góc trượt thân xe, vận tốc quay thân xe.
- Cột lái dao động riêng khoảng 5.7 Hz (chu kỳ 0.174 s), tỉ số cản 0.17, tức tắt chậm.
- Hệ số bám đi vào lốp ở đỉnh lực ngang và vệt lốp, nên đổi phản lực rồi mới lên tay lái.
""",
    7: """
- **Đi một vòng:** mục tiêu trừ mô-men đo ra sai số, PID tính lệnh, cộng với nhánh Map, qua giới hạn, động cơ, xe, cảm biến rồi về.
- **Phản hồi âm:** `e_T = T_s − T_ref`. Tay lái nặng hơn mục tiêu thì tăng trợ lực, `T_s` giảm về mục tiêu.
- **Mục tiêu phụ thuộc `a_y`, mà `a_y` là đầu ra của xe, vậy có thêm một vòng?** Đúng. Mô phỏng phi tuyến đã có vòng này. Sàng lọc tuyến tính chỉ xét vòng qua `T_s`; tính thêm đường này thì dự trữ pha là Map 45.5°, PID 47.3°, MapPID 38.4°, vẫn ổn định [ngoài quyển].
- **Hình thiếu gì** (biết trước để trả lời): không vẽ đường chống bão hòa; hai chỗ rẽ (`v_m`, `T_s,m` lên nhánh Map) không có chấm nối; khối động cơ ghi "Motor".
""",
    8: """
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
""",
    9: """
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
""",
    10: """
- **R** là sai số bám, **S** là độ giật nhanh của mô-men trợ lực, **J = R·S**: càng nhỏ càng cân bằng, không phải tự đặt trọng số.
- **Mặt Pareto:** các bộ tham số mà muốn bám tốt hơn thì phải chịu giật hơn.
- **Vì sao Map không đạt 10 % trên bài này?** Phần lớn do ma sát khô và đoạn giữ cua chỉ 2 s; bỏ ma sát còn 6.0 %. Map ở đây chưa có khối bù ma sát như ECU bán trên xe.
""",
    11: """
- Số trên slide là độ lệch có dấu của tay lái so với mục tiêu, tính ở 2 s cuối mỗi bậc; âm nghĩa là nhẹ hơn mục tiêu.
- PID và MapPID không dùng hệ số bám; khâu tích phân tự bù.
- **−12.6 % ở vũng nước có phải vượt mốc 10 % không?** Đó là trung bình cả đoạn quá độ 2 s. Mốc 10 % chỉ chấm lúc giữ cua đã ổn định, nên em dùng số này để so ba bộ, không chấm đạt hay không đạt.
- **Ở vũng nước xe có trượt không?** Góc trượt thân xe chỉ tới khoảng 3° [ngoài quyển], còn trong miền áp dụng 10° của mô hình.
- **Quyển còn bậc μ = 0.24 (−13.94 %), sao không đưa lên slide?** Quyển ghi mô hình chỉ áp dụng khi góc trượt thân xe không quá 10°. Ở bậc đó góc này tới khoảng 16° [ngoài quyển], tức xe đã gần mất ổn định, nên em không dùng làm bằng chứng.
- **Vậy Map có đạt mốc 10 % trên đường trơn không?** Ở hai bậc 0.5 và 0.33 thì đạt. Không nói "Map không đạt"; nói Map lệch tăng theo độ trơn, còn hai bộ có PID lệch nhỏ hơn nhiều lần.
- **Vì sao cua gắt Map lại nặng hơn?** Bản đồ bị chặn độ dốc nên cấp thiếu; đây không phải trợ lực thừa. Không chấm đạt hay không đạt, vì mốc 10 % đặt cho đường trơn.
""",
    12: """
- **MapPID có tốt hơn PID không?** Không hơn mọi mặt: ít giật hơn, bám ngang khi giữ cua, hơn 4.6 % khi đổi hệ số bám, kém 10.9 % khi lái nhanh.
- Kém khi lái nhanh do độ lợi nhánh PID của MapPID nhỏ hơn, không do bản đồ.
""",
    13: """
- Số đo xe Golf VII chỉ ủng hộ cấu trúc lốp và thân xe (giả thiết đường khô); không nói "mô hình đã được kiểm chứng".
- STM32 chạy bộ điều khiển thật, xe vẫn mô phỏng trên máy tính (PIL); không nói "đã thử nghiệm thực tế".
""",
    14: """
**Sao không làm PID thay hẳn ngay từ đầu, giữ bản đồ làm gì?**

- Trong dải thiết kế, đủ tín hiệu, PID bám gần bằng MapPID. Nói thẳng điều đó.
- PID cần mô-men mục tiêu: `a_y` lấy từ ESC qua mạng trên xe, và PID chỉ thiết kế cho 20-100 km/h.
- Giữ bản đồ thì ngắt nhánh PID vẫn còn trợ lực, và không phải chỉnh lại toàn bộ trợ lực.
- **Logic ngắt nhánh PID chưa thiết kế, chưa mô phỏng**: là khả năng của cấu trúc và hướng phát triển.
- PID muốn có dự phòng cũng phải mang theo một bản đồ, tức lại thành MapPID.
- Không nói "giữ bản đồ thì bám tốt hơn" hay "giữ được cảm giác lái": khi nhánh PID chạy, mô-men giữ cua do mục tiêu quyết định.
""",
    15: """
- Gần giới hạn bám, `a_y` không tăng nữa nên mục tiêu đứng yên, tay lái không nhẹ đi để báo sắp trượt. Đề án chưa khảo sát vùng này.
""",
    17: """
- Bảng mô-men ưa thích theo vận tốc và gia tốc ngang; mốc 10 % xem slide 5.
""",
    18: """
- Mô hình xe đạp chỉ đúng khi góc trượt nhỏ, không dùng khi xe đã trượt.
""",
    19: """
- **Có một hàm truyền của đối tượng không?** Không, đối tượng phi tuyến; mỗi điểm giữ cua có một bản tuyến tính riêng.
- **Đã chứng minh ổn định chưa?** Chỉ kiểm trên 68 điểm và các bài lái đã chọn, không phải chứng minh toàn cục.
- **Vì sao MapPID dự trữ thấp hơn PID?** Hai nhánh cùng khuếch đại `T_s`; vẫn trên ngưỡng 30° và 2. Số dự trữ là [ngoài quyển].
""",
    20: """
- Công thức và câu hỏi về lấy mẫu: xem slide 9. Công thức Tustin chưa có trên slide, chỉ có ở mục slide 9 của file này.
- `T_i ≥ 10 ms` và `Δt·K_aw < 2` đều đạt (24 ms và 0.04).
""",
    21: """
- Tập đi một vòng tín hiệu trong model khoảng một phút, không đọc mã.
""",
    22: """
- Trong model mục tiêu tên là `T_d_ref`, slide ghi `T_ref`.
""",
    23: """
- Map lệch 25.4 % khi giữ cua 2 s nhưng 5.9 % khi giữ 4 s: là do ma sát khô làm về cân bằng chậm.
""",
    24: """
- **Số đo lấy ở đâu?** Bộ số đo công khai của trung tâm JKK, Đại học Széchenyi István: xe Golf VII Variant 1.4 TSI, không kèm thông số xe và mặt đường.
- **Vì sao chỉ kiểm lốp và thân xe?** Bộ số đo không có mô-men cột lái và phản lực theo cách đề án cần, cũng không có đường trơn.
- **Thông số xe lấy đâu?** Chiều dài cơ sở 2.63 m theo tài liệu; khối lượng 1380 kg, vị trí trọng tâm và quán tính là giả định; độ cứng lốp nhận dạng bằng bình phương tối thiểu.
- **Giả định sai thì sao?** Đổi khối lượng ±10 %, trọng tâm, quán tính ±20 % rồi nhận dạng lại: NRMSE dải gộp đổi không quá 0.15 điểm.
- **Vì sao bỏ dải dưới 0.1 g?** Tín hiệu đo quá nhỏ nên NRMSE cao ở mọi mô hình.
- **Sai số 20.6 % có lớn không?** Đề án không đặt ngưỡng đạt; ý nghĩa là so với 67.5 % khi bỏ mô hình lốp.
""",
    25: """
- **PIL khác HIL chỗ nào?** PIL: chỉ bộ xử lý là phần cứng thật, trao đổi số liệu qua cổng nối tiếp. HIL còn có cảm biến, cơ cấu chấp hành hoặc tín hiệu điện thật.
- **Chip:** STM32F411VET6, ARM Cortex-M4, 100 MHz, số thực đơn 32 bit; ngắt định thời 1 kHz.
- **Mã C:** viết tay theo phương trình sai phân; bảng tra và hệ số xuất tự động từ tệp tham số.
- **Vì sao lệnh trên chip khác máy tính một chút?** Chip dùng số thực đơn, máy tính dùng số thực kép.
- **Sao sai số tăng khi chạy thời gian thực?** Do trễ đường truyền; so với mô phỏng có cùng trễ thì gần như trùng.
- Không nói "đã thử nghiệm thực tế" hay "đã chạy trên xe".
""",
}
