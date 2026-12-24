# Flow thuyết trình bảo vệ (bản đề xuất, 24/12/2026, chờ Tân duyệt)

File này chỉ trả lời một việc: **nói gì trước, nói gì sau, và vì sao**. Người nghe được giả định là chưa biết đề tài. Duyệt xong flow mới sửa slide; hiện chưa slide nào bị đổi.

Quy ước: "cũ N" là số slide trong `99_BaoVe_Full.pptx` hiện tại.

## 1. Câu chuyện trong sáu câu

1. Động cơ điện giúp người lái đánh lái, mức giúp được tra từ một bản đồ chỉnh sẵn cho đường khô.
2. Gặp đường trơn, bản đồ vẫn giúp nhiều hơn mức cần, nên vô-lăng nhẹ đi bất thường.
3. Luận văn muốn giữ vô-lăng nặng đúng mức người lái mong đợi mà không cần biết đường trơn cỡ nào.
4. Cách làm: giữ nguyên bản đồ, mắc thêm một nhánh PID để sửa phần lệch còn lại (MapPID).
5. Để biết cách này có tốt thật không, so nó với bản đồ đứng một mình (Map) và PID đứng một mình, cùng mô hình xe, cùng cách chọn tham số.
6. Kết quả: MapPID giữ đúng mục tiêu trên đường trơn, Map thì không; so với PID thì MapPID êm hơn nhưng không phải lúc nào cũng bám tốt hơn.

## 2. Thứ tự hiện tại vướng ở đâu

| Chỗ vướng | Người nghe bị gì |
|---|---|
| Cũ 2 vừa giới thiệu hệ trợ lực vừa nêu trợ lực thừa | Chưa biết bình thường hệ chạy thế nào đã phải hiểu lúc nó sai |
| Cũ 3 dùng "mô-men lái mục tiêu" và mốc 10 %, nhưng cũ 7 mới nói mục tiêu lấy ở đâu | Nghe lời giải khi chưa rõ thế nào là "đúng" |
| Cũ 7 (mục tiêu) nằm trong phần Mô hình | Mục tiêu là yêu cầu đặt ra, không phải một phần của xe |
| Cũ 12 nói mặt Pareto, R, S và ba nhóm; cũ 13 mới định nghĩa | Gặp ký hiệu trước khi được giải thích |
| Cũ 15 báo Map lệch 26.2 %, cũ 17 báo 9.53 % và 32.30 % | Tưởng số mâu thuẫn. Thật ra khác điều kiện: CALIB giữ cua 2 s; STEADY giữ 4 s, và 32.30 % ở mức 0.35 g |
| Cũ 19 gộp WEAVE với bảng tổng hợp | Kết quả quan trọng nhất bị chen vào nửa slide |
| Cũ 20, 21 mang nhãn "Thử nghiệm" | Trong luận văn đây là nội dung Chương 4 (Đánh giá); Chương 5 mới là Thử nghiệm |

## 3. Thứ tự đề xuất

26 slide chính (hiện là 24), khoảng 21-22 phút.

| Mới | Slide | Người nghe đang hỏi | Lấy từ | Thời gian |
|---|---|---|---|---|
| **Vấn đề** | | | | |
| 1 | Bìa | | cũ 1 | 0:15 |
| 2 | Hệ trợ lực lái điện | Hệ này là gì, chạy thế nào? | cũ 2, nửa trên | 0:55 |
| 3 | Trợ lực thừa khi mặt đường trơn | Vậy có gì không ổn? | cũ 2, nửa dưới | 0:50 |
| **Đề xuất** | | | | |
| 4 | Mô-men lái mục tiêu và chỉ tiêu | Vô-lăng nặng bao nhiêu là đúng? | cũ 7 (bảng) + mốc 10 % của cũ 3 | 0:55 |
| 5 | Đề xuất MapPID | Làm sao đạt được? Chứng minh thế nào? | cũ 3 | 1:00 |
| **Mô hình** | | | | |
| 6 | Mô hình đối tượng | Thử trên cái gì? | cũ 4 | 0:45 |
| 7 | Cột lái | Tay lái nặng nhẹ do đâu? | cũ 5 | 0:40 |
| 8 | Lốp | Đường trơn tác động lên tay lái ra sao? | cũ 6 | 1:05 |
| **Bộ điều khiển** | | | | |
| 9 | Map: dựng bản đồ từ đường khô | Bản đồ trên xe lập thế nào? | cũ 8 + ví dụ 60 km/h của cũ 7 | 1:00 |
| 10 | Vì sao Map không khử được trợ lực thừa | Chỉnh bản đồ dốc hơn không được sao? | cũ 9 | 0:55 |
| 11 | PID phản hồi mô-men lái | Bỏ hẳn bản đồ thì sao? | cũ 10 + giới hạn trợ lực của cũ 7 | 0:35 |
| 12 | MapPID và đặc tính xác lập | Ghép hai cái thì mỗi bên làm gì? | cũ 11 | 1:00 |
| **Hiệu chỉnh** | | | | |
| 13 | Kịch bản hiệu chỉnh CALIB | Chỉnh tham số trên bài thử nào? | cũ 12, phần bảng | 0:45 |
| 14 | Chỉ tiêu và ràng buộc | Chấm điểm bằng gì? | cũ 13 | 1:00 |
| 15 | Quy trình và điểm chọn | Chọn ra một bộ thế nào? | sơ đồ của cũ 12 + cũ 14 | 0:55 |
| 16 | Tham số chọn được | Ra kết quả gì? | cũ 15, bảng trái | 0:45 |
| **Đánh giá** | | | | |
| 17 | Ba kịch bản đánh giá | Có công bằng không? Thử bài mới chưa? | cũ 16 | 0:40 |
| 18 | STEADY: đường khô | Lúc bình thường ba bộ ra sao? | cũ 17 | 0:45 |
| 19 | SLIP: hệ số bám giảm | Đường trơn thì sao? **(kết quả chính)** | cũ 18 | 1:10 |
| 20 | WEAVE: đánh lái liên tục | Đánh lái nhanh thì sao? | cũ 19, nửa trái | 0:35 |
| 21 | Tổng hợp ba kịch bản | Tóm lại bộ nào hơn, hơn bao nhiêu? | cũ 19, nửa phải | 0:50 |
| 22 | Nguyên nhân chênh lệch giữa các bộ | Vì sao hơn? | cũ 20 | 0:55 |
| 23 | Độ nhạy theo cánh tay đòn của lốp | Thông số tự chọn mà sai thì sao? | cũ 21 | 0:40 |
| **Thử nghiệm** | | | | |
| 24 | Dữ liệu xe thật và vi điều khiển | Ra khỏi mô phỏng thì sao? | cũ 22 | 1:05 |
| **Kết luận** | | | | |
| 25 | Kết luận, hạn chế, hướng phát triển | Nhớ điều gì? | cũ 23 | 1:00 |
| 26 | Cảm ơn | | cũ 24 | 0:10 |

Slide dự phòng cũ 25-32 thành 27-34, nội dung giữ nguyên.

## 4. Dẫn dắt từng phần

Mỗi phần ghi: điều người nghe cần nắm, từ mới được giới thiệu, và câu nối sang phần sau.

### Vấn đề (slide 1-3)

- **Slide 2.** Kể lúc bình thường: xe vào cua, mặt đường đẩy ngược lên cột lái mô-men phản lực `T_r`. Động cơ gánh một phần là `T_a`, tay người lái gánh phần còn lại là `T_s = T_r − T_a`. `T_a` được tra từ bản đồ trợ lực.
- **Slide 3.** Kể lúc đường trơn: `T_r` giảm, bản đồ chỉ giảm trợ lực theo một phần, nên `T_s` giảm và vô-lăng nhẹ đi. Đến đây mới gọi tên: trợ lực thừa.
- **Từ mới:** thanh xoắn, `T_s`, `T_a`, `T_r`, bản đồ trợ lực, hệ số bám μ, trợ lực thừa.
- **Câu nối:** "Nói vô-lăng nhẹ bất thường thì phải có mốc: nặng bao nhiêu mới là đúng?"

### Đề xuất (slide 4-5)

- **Slide 4.** Mốc là bảng mô-men vô-lăng người lái ưa thích, tra theo vận tốc và gia tốc ngang. Ví dụ ở 60 km/h, 0.3 g là 2.8 N·m. Đạt khi lệch không quá 10 % lúc giữ cua trên đường trơn; mốc này thấp hơn mọi ngưỡng phân biệt đo được trong tài liệu [21] (nhỏ nhất 10.2 %).
- **Slide 5.** Giữ bản đồ, thêm nhánh PID so `T_s` với `T_ref` rồi sửa phần lệch. Không cần biết μ. Cuối slide có một dòng lộ trình: dựng mô hình, thiết kế ba bộ, chọn tham số cùng một cách, so trên kịch bản mới.
- **Từ mới:** `T_ref`, sai số `e_T`, ε_w, Map, PID, MapPID.
- **Câu nối:** "Muốn so ba bộ thì trước hết cần một chiếc xe mô phỏng có mặt đường thay đổi được."

### Mô hình (slide 6-8)

- Đi từ toàn cảnh, vào cột lái (nơi đo `T_s`), rồi tới lốp (nơi μ đi vào). Slide 8 quan trọng nhất: ở 60 km/h, 0.3 g, μ từ 0.8 xuống 0.35 thì `T_r` từ 7.64 xuống 6.59 N·m.
- Không nói trước kết quả ở đây. Hai câu "sẽ giải thích sai lệch của Map" (cũ 5) và "có phép thử độ nhạy" (cũ 6) bỏ khỏi lời nói, để dành tới slide 22, 23.
- **Từ mới:** ma sát khô, vệt lốp, cánh tay đòn.
- **Câu nối:** "Đường trơn làm `T_r` giảm 13.7 %. Bản đồ trên xe xử lý lượng giảm này thế nào?"

### Bộ điều khiển (slide 9-12)

- Bốn slide là một chuỗi lập luận: bản đồ lập ra sao → vì sao nó luôn còn lệch → bỏ bản đồ dùng PID thì hết lệch nhưng PID phải gánh toàn bộ trợ lực → ghép lại thì bản đồ gánh phần nền, PID sửa phần lệch.
- Slide 9 mở bằng ví dụ 60 km/h: gia tốc ngang từ 0.1 lên 0.3 g thì mục tiêu chỉ tăng 2.1 → 2.8 N·m, còn `T_r` tăng 2.67 → 7.64 N·m. Phần chênh là việc của động cơ.
- Slide 12 bỏ đoạn "mặt trái gần giới hạn bám" khỏi lời nói, chuyển sang phần hạn chế ở slide 25 (đã có slide dự phòng riêng).
- **Từ mới:** độ dốc bản đồ `K_max`, vùng chết, khâu bù, khâu tích phân, trạng thái xác lập.
- **Câu nối:** "Ba bộ đã có, nhưng mỗi bộ đều có tham số phải chọn. Chọn lệch tay thì phép so sánh mất công bằng."

### Hiệu chỉnh (slide 13-16)

- Theo đúng thứ tự mục 4.2 của luận văn: bài thử → cách chấm → cách chọn → kết quả. Sơ đồ quy trình dời xuống slide 15, khi các từ trong sơ đồ đều đã được giải thích.
- Slide 16 giữ số 26.2 % của Map và nói một câu nguyên nhân: đoạn giữ cua của CALIB chỉ 2 s, ma sát khô làm cột lái chưa kịp về cân bằng; giữ 4 s thì còn 5.9 %. Bảng chi tiết đã có ở slide dự phòng (cũ 26).
- **Từ mới:** CALIB, seed (chuỗi nhiễu), R, S, mặt Pareto.
- **Câu nối:** "Tham số đã khóa. Giờ đem cả ba sang những bài chưa gặp lần nào."

### Đánh giá (slide 17-23)

- Từ dễ đến khó: đường khô → đường trơn → đánh lái nhanh → tổng hợp → vì sao → có bền không.
- Slide 18 cần nói rõ chiều lệch: trên đường khô tải cao, Map làm vô-lăng **nặng** hơn mục tiêu vì bản đồ bị chặn độ dốc; sang slide 19 đường trơn thì vô-lăng **nhẹ** hơn. Không nói rõ thì người nghe dễ rối.
- Slide 19 là đích của cả bài: ở μ = 0.24 Map lệch −13.94 %, không đạt; PID +0.13 % và MapPID +0.12 %, đạt. Nói chậm, dừng một nhịp.
- Slide 21 nói thẳng: so với Map thì sai số giảm 4.24, 3.51 và 6.54 lần; so với PID thì êm hơn ở cả ba kịch bản nhưng ở WEAVE sai số kém 10.9 %.
- **Từ mới:** STEADY, SLIP, WEAVE, E_RMS.
- **Câu nối:** "Tới đây tất cả vẫn là mô phỏng. Phần cuối kiểm hai thứ ngoài mô phỏng."

### Thử nghiệm và Kết luận (slide 24-26)

- Slide 24: mô hình lốp, thân xe đối chiếu với số đo xe Golf VII; mã C của ba bộ chạy trên STM32F411 không lỡ nhịp nào. Nói rõ giới hạn: chưa thử trên hệ lái thật.
- Slide 25 trả lời lại đúng câu hỏi ở slide 3 và 4: trên đường trơn vô-lăng có giữ được độ nặng mong đợi không, có cần biết μ không. Sau đó tới hạn chế và hướng phát triển.

## 5. Nếu duyệt thì phải sửa gì

- **Tách:** cũ 2 thành slide 2 và 3; cũ 19 thành slide 20 và 21.
- **Dời:** bảng mục tiêu của cũ 7 lên slide 4, các ý còn lại của cũ 7 sang slide 9 và 11; sơ đồ quy trình của cũ 12 xuống slide 15.
- **Bớt:** bảng "Vì sao Map lệch 26.2 %" ở cũ 15 (trùng với slide dự phòng cũ 26).
- **Đổi nhãn thanh tiến trình:** cũ 20, 21 từ "Thử nghiệm" sang "Đánh giá"; slide 4 thuộc "Đề xuất".
- **Đánh lại số:** slide 2 trở đi, số slide trong 13 câu hỏi hội đồng, lời nói, kế hoạch; dựng lại các phần và bản ghép.
- Các slide còn lại giữ nguyên hình và số liệu, chỉ sửa lời nói cho khớp câu nối.

## 6. Lịch sử

- 24/12/2026: lập file theo yêu cầu của Tân. Mọi số lấy từ luận văn đã nộp. Thời gian là ước lượng, chưa tập nói thử.
