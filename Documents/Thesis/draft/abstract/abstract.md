# Tóm tắt và Abstract: dàn ý và việc còn lại

Bản duyệt từng câu của Tóm tắt và Abstract. `abstract.txt` là bản CHÉP có đánh số câu (‹n› tiếng Việt, ‹En› tiếng Anh) để góp ý theo số; nguồn thật của luận văn vẫn là hai khối `@@H TÓM TẮT` và `@@H ABSTRACT` trong `../others/others.txt`. Sửa chữ xong thì sửa ở `others.txt`, rồi sinh lại thư mục này (không sửa riêng hai nơi). `abstract.docx`, `abstract.pdf` dựng từ `abstract.txt`.

Quy tắc: mỗi bên MỘT đoạn khoảng 150-250 từ, không công thức, ký hiệu, trích dẫn, phần trăm (bội số và đơn vị đo được); không trộn từ Việt và Anh trong cùng câu ngoài tên riêng (C-EPS, Map, PID, MapPID, Pareto).

## Dàn ý (8 câu)

| Câu | Việc của câu |
|---|---|
| 1 | Bối cảnh: C-EPS, bộ điều khiển thông thường tra bản đồ trợ lực theo mô-men thanh xoắn và vận tốc xe |
| 2 | Giới hạn của bản đồ: không có mô-men lái mục tiêu, chỉ bù một phần khi hệ số bám giảm |
| 3 | Vì sao không tăng độ dốc được và hậu quả: trên mặt trơn động cơ vẫn cấp trợ lực thừa, vô-lăng nhẹ hơn cần thiết |
| 4 | Đề xuất MapPID và mục đích nhánh PID song song: kéo mô-men thanh xoắn về mô-men lái mục tiêu |
| 5 | Mô-men mục tiêu lấy từ vận tốc và gia tốc ngang đo trên xe, không cần ước lượng hệ số bám, không sửa bản đồ |
| 6 | Cách đánh giá: mô hình phi tuyến, ba bộ Map thuần, PID, MapPID, một quy tắc chọn tham số trên mặt Pareto, ba kịch bản khác kịch bản hiệu chỉnh |
| 7 | Kết quả mô phỏng: giảm sai số bám của Map thuần 3.5 đến 6.5 lần, nhưng độ ồn tăng; so với PID êm hơn nhưng không bám tốt hơn nhất quán |
| 8 | Chạy thời gian thực trên vi điều khiển (gộp câu 8 và 9 cũ) và phạm vi xác thực của số đo một xe, kết luận thuộc một xe mô phỏng |

## Góp ý của thầy (`Documents/Thesis/GopYCuaThay.txt`) và cách xử lý

| Góp ý | Xử lý |
|---|---|
| [1] "đổi" sai vì bộ điều khiển không đổi; "từ map" cũng không được, không trộn Anh và Việt | "tra một bản đồ trợ lực theo mô-men thanh xoắn và vận tốc xe để xác định mô-men trợ lực"; Abstract: "sets the assist torque from an assist map of ..." |
| [3] người lái không nhận trợ lực, đó là cột lái | "động cơ vẫn cấp trợ lực thừa, vô-lăng nhẹ hơn cần thiết"; Abstract: "the motor still gives excess assist and the wheel feels too light" |
| [4] đề xuất nhánh PID song song để làm gì | Câu 4 nêu mục đích: kéo mô-men thanh xoắn về mô-men lái mục tiêu |
| [6] "thân xe một vết" nghe lạ; thêm "thuần" | "thân xe theo mô hình xe đạp" (cùng cách gọi ở mục 2.4); "ba bộ Map thuần (chỉ gồm bản đồ), PID và MapPID"; Abstract: "bicycle-model vehicle body", "the plain Map" |
| [7] "với cái giá là độ ồn" thành "tuy nhiên, ồn..." | "tuy nhiên độ ồn mô-men trợ lực tăng"; Abstract: "but its assist-torque noise is higher" |
| 8 và 9 gộp, dẫn vài con số | Câu 8 gộp, kèm 15.1 µs trong chu kỳ 1 ms và 0.025 đến 0.029 g |
| Bỏ trang "Công trình được hoàn thành tại" | Đã bỏ khỏi `others.txt` (phần `front_head`); sau bìa là Lời cảm ơn |

Ghi chú về "Map thuần": chỉ dùng trong Tóm tắt và Abstract, các chương vẫn gọi "Map".

## Số dùng trong hai đoạn

| Số | Nguồn |
|---|---|
| 3.5 đến 6.5 lần | Chương 4, mục 4.7: 4.24 (STEADY), 3.51 (SLIP), 6.54 (WEAVE) |
| 15.1 µs, chu kỳ 1 ms | Chương 5, mục 5.2.2: thời gian tính và chặn lâu nhất của MapPID, 15 lần chạy, không lỡ nhịp |
| 0.025 đến 0.029 g | Chương 5, mục 5.1.4: sai số hiệu dụng của gia tốc ngang khi nhận dạng độ cứng lốp trên dữ liệu độc lập (0.044 đến 0.051 g với thông số của luận văn) |

## Việc còn lại

- Người dùng góp ý từng câu theo số; sửa ở `others.txt`, sinh lại thư mục này và `luanvan`.
- Bản tiếng Việt khoảng 368 từ (trước 324), bản Anh 262 từ (trước 249): vượt mức 250 vì thêm mục đích nhánh PID và số liệu; cân nhắc rút nếu mẫu yêu cầu chặt.
- Còn các ô `[điền]` trong trang bìa và nhiệm vụ (xem `../others/others.md`).
