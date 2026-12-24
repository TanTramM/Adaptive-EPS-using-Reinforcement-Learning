# Flow thuyết trình bảo vệ (bản rút gọn, 24/12/2026, chờ Tân duyệt)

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

## 3. Thứ tự đề xuất (bản rút gọn cho 20 phút)

22 slide chính, lời nói khoảng 17 phút, chừa khoảng 3 phút cho lúc nói chậm, chỉ hình và chuyển slide.

Nguyên tắc: chỉ nói ý chính; mỗi slide đọc **nhiều nhất hai con số**; số còn lại để trên slide cho hội đồng tự xem, hoặc đưa sang slide dự phòng.

| Mới | Slide | Người nghe đang hỏi | Lấy từ | Thời gian | Số được đọc |
|---|---|---|---|---|---|
| **Vấn đề** | | | | | |
| 1 | Bìa | | cũ 1 | 0:15 | |
| 2 | Hệ trợ lực lái điện | Hệ này chạy thế nào? | cũ 2 | 0:45 | |
| 3 | Trợ lực thừa | Có gì không ổn? | cũ 2 | 0:45 | |
| **Đề xuất** | | | | | |
| 4 | Mô-men lái mục tiêu | Nặng bao nhiêu là đúng? | cũ 7, cũ 3 | 0:50 | lệch không quá 10 % |
| 5 | Đề xuất MapPID | Làm sao đạt được? | cũ 3 | 1:00 | |
| **Mô hình** | | | | | |
| 6 | Mô hình đối tượng | Thử trên cái gì? | cũ 4 | 0:45 | |
| 7 | Lốp | Đường trơn tác động ra sao? | cũ 6 | 1:00 | phản lực giảm khoảng 14 % |
| **Bộ điều khiển** | | | | | |
| 8 | Map | Bản đồ lập thế nào? | cũ 8 | 0:50 | |
| 9 | Vì sao Map còn lệch | Dốc hơn không được sao? | cũ 9 | 0:50 | bù được 85 % |
| 10 | PID | Bỏ hẳn bản đồ thì sao? | cũ 10 | 0:30 | |
| 11 | MapPID | Ghép lại thì mỗi bên làm gì? | cũ 11 | 1:00 | |
| **Hiệu chỉnh** | | | | | |
| 12 | Cách chấm tham số | Thử bài nào, chấm gì? | cũ 12, 13 | 0:55 | |
| 13 | Cách chọn và kết quả | Chọn thế nào cho công bằng? | cũ 14, 15 | 0:55 | |
| **Đánh giá** | | | | | |
| 14 | Ba kịch bản | Thử bài mới chưa? | cũ 16 | 0:40 | |
| 15 | STEADY: đường khô | Lúc bình thường ra sao? | cũ 17 | 0:35 | |
| 16 | **SLIP: đường trơn** | Đường trơn thì sao? | cũ 18 | 1:15 | Map −14 %, MapPID gần 0 |
| 17 | WEAVE: đánh lái nhanh | Đánh lái nhanh thì sao? | cũ 19 | 0:35 | |
| 18 | Tổng hợp | Tóm lại hơn bao nhiêu? | cũ 19 | 0:55 | hơn Map 3.5 đến 6.5 lần; WEAVE kém PID 11 % |
| 19 | Vì sao hơn, có bền không | Có phải ăn may? | cũ 20, 21 | 0:55 | |
| **Thử nghiệm** | | | | | |
| 20 | Xe thật và vi điều khiển | Ra khỏi mô phỏng thì sao? | cũ 22 | 0:45 | không lỡ nhịp nào |
| **Kết luận** | | | | | |
| 21 | Kết luận, hạn chế, hướng phát triển | Nhớ điều gì? | cũ 23 | 0:55 | |
| 22 | Cảm ơn | | cũ 24 | 0:10 | |

Chuyển sang dự phòng (không nói, chỉ mở khi được hỏi): phương trình cột lái (cũ 5), kịch bản CALIB chi tiết (cũ 12), ràng buộc chi tiết (cũ 13), bảng tham số chọn được và độ lệch 26.2 % (cũ 15), bảng chỉ tiêu theo từng kịch bản và độ nhạy đầy đủ (cũ 20, 21).

## 4. Dẫn dắt từng phần

| Phần | Người nghe cần nhớ một điều | Câu nối sang phần sau |
|---|---|---|
| Vấn đề | Đường trơn làm vô-lăng nhẹ bất thường | "Vậy nặng bao nhiêu mới là đúng?" |
| Đề xuất | Giữ bản đồ, thêm PID, không cần biết đường trơn cỡ nào | "Muốn kiểm chứng thì cần một chiếc xe mô phỏng." |
| Mô hình | Đường trơn làm lực đẩy ngược lên vô-lăng giảm | "Bản đồ trên xe xử lý lượng giảm này ra sao?" |
| Bộ điều khiển | Bản đồ luôn còn lệch; khâu tích phân xóa được độ lệch đó | "So ba bộ thì phải chọn tham số công bằng." |
| Hiệu chỉnh | Ba bộ chấm cùng cách, chọn cùng quy tắc | "Giờ đem sang bài chưa gặp lần nào." |
| Đánh giá | Trên đường trơn Map không đạt, MapPID đạt | "Tới đây vẫn là mô phỏng." |
| Thử nghiệm | Mã chạy được trên chip thật; chưa thử trên xe | "Em xin tóm lại." |
| Kết luận | Trả lời lại đúng câu hỏi ở phần Vấn đề | |

## 5. Ví dụ cách nói ít số

**Slide 7 (lốp).** Trước: "ở 60 km/h, 0.3 g, khi hệ số bám giảm từ 0.8 xuống 0.35 thì mô-men phản lực giảm từ 7.64 xuống 6.59 N·m, tức 13.7 %". Sau: "Khi đường trơn đi, lực đẩy ngược lên vô-lăng giảm, trong ví dụ này khoảng 14 %."

**Slide 16 (SLIP).** Trước: đọc đủ −1.52, −6.42, −13.94, +0.13, +0.12 %. Sau: "Đường càng trơn thì Map càng nhẹ, tới mức trơn nhất nhẹ hơn mong muốn gần 14 %, không đạt. MapPID gần như không lệch."

**Slide 18 (tổng hợp).** Trước: 4.24, 3.51, 6.54 lần và 8.9, 1.6, 15.1 %. Sau: "So với bản đồ, sai số giảm từ 3.5 đến 6.5 lần. So với PID thì êm hơn, nhưng khi đánh lái nhanh bám kém hơn khoảng 11 %."

## 6. Nếu duyệt thì phải sửa gì

Tách cũ 2 thành hai slide; gộp và chuyển dự phòng theo bảng mục 3; dời bảng mục tiêu lên slide 4; viết lại toàn bộ lời nói theo nguyên tắc ít số; đánh lại số slide và số slide trong câu hỏi hội đồng; dựng lại các phần và bản ghép.

## 7. Lịch sử

- 24/12/2026: lập file theo yêu cầu của Tân (bản 26 slide, khoảng 21 phút).
- 24/12/2026 (Tân): rút còn 22 slide chính, khoảng 17 phút, chỉ nói ý chính, ít số. Thời gian là ước lượng, chưa tập nói thử.
