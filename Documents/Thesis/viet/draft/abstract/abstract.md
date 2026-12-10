# Kế hoạch: Tóm tắt và Abstract

Nguồn thật của luận văn (từ 10/12/2026, tách giống bản eng): hai khối `@@H TÓM TẮT LUẬN VĂN THẠC SĨ` và `@@H ABSTRACT` trong `abstract_mix.txt`; `others/others.txt` chỉ có dòng `@@INCLUDE abstract/abstract_mix | TÓM TẮT LUẬN VĂN THẠC SĨ | ABSTRACT`. Tóm tắt trong `abstract_mix.txt` đã sửa theo góp ý viết tay của thầy (bản in tuần này); các bản `_claude`, `_gemini`, `_humanizer` bên dưới là bản cũ, không dùng để dựng. Thư mục này theo cấu trúc các chương: `abstract_claude.*` (bản của Claude, viết lại từ others 06/12/2026, có số câu ‹n› tiếng Việt, ‹En› tiếng Anh để góp ý theo số), `abstract_gemini.*` (Gemini sẽ làm), `abstract_mix.*` (ghép sau). Khi chốt bản mix thì chép vào `others.txt`.

Quy tắc: mỗi bên MỘT đoạn khoảng 150-250 từ, không công thức, ký hiệu, trích dẫn, phần trăm (bội số và đơn vị đo được); không trộn từ Việt và Anh trong cùng câu ngoài tên riêng (C-EPS, Map, PID, MapPID, Pareto).

## Dàn ý (8 câu)
1. Bối cảnh: C-EPS, bộ điều khiển thông thường tra bản đồ trợ lực theo mô-men thanh xoắn và vận tốc xe.
2. Giới hạn của bản đồ: không có mô-men lái mục tiêu, chỉ bù một phần khi hệ số bám giảm.
3. Vì sao không tăng độ dốc được và hậu quả: trên mặt trơn động cơ vẫn cấp trợ lực thừa.
4. Đề xuất MapPID và mục đích nhánh PID song song: kéo mô-men thanh xoắn về mô-men lái mục tiêu.
5. Mô-men mục tiêu lấy từ vận tốc và gia tốc ngang đo trên xe, không cần ước lượng hệ số bám, không sửa bản đồ.
6. Cách đánh giá: mô hình phi tuyến (thân xe theo mô hình xe đạp), ba bộ Map thuần, PID, MapPID, một quy tắc chọn tham số trên mặt Pareto, ba kịch bản khác kịch bản hiệu chỉnh.
7. Kết quả mô phỏng: giảm sai số bám của Map thuần 3.5 đến 6.5 lần, tuy nhiên độ ồn tăng; so với PID êm hơn nhưng không bám tốt hơn nhất quán.
8. Chạy thời gian thực trên vi điều khiển (gộp câu 8 và 9 cũ, kèm số) và phạm vi xác thực của số đo một xe; kết luận thuộc một xe mô phỏng.

## Góp ý của thầy (`Documents/Thesis/GopYCuaThay.txt`) và cách xử lý
- Bỏ trang "Công trình được hoàn thành tại", sau bìa là Lời cảm ơn: đã bỏ khỏi `others.txt` (06/12).
- [1] "đổi" sai vì bộ điều khiển không đổi; "từ map" cũng không được; không trộn Anh và Việt: câu 1 viết "tra một bản đồ trợ lực theo mô-men thanh xoắn và vận tốc xe để xác định mô-men trợ lực"; Abstract "sets the assist torque from an assist map of ...".
- [3] người lái không nhận trợ lực, đó là cột lái: câu 3 viết "động cơ vẫn cấp trợ lực thừa" (không nói người lái); Abstract "the motor still gives excess assist".
- [4] nhánh PID song song để làm gì: câu 4 nêu mục đích kéo mô-men thanh xoắn về mô-men lái mục tiêu.
- [6] "thân xe một vết" nghe lạ, thêm "thuần": "thân xe theo mô hình xe đạp" (cùng cách gọi mục 2.4), "ba bộ Map thuần (chỉ có bản đồ), PID và MapPID"; Abstract "bicycle-model vehicle body", "the plain Map". "Map thuần" chỉ dùng ở hai đoạn này, các chương vẫn gọi "Map".
- [7] "với cái giá là độ ồn" thành "tuy nhiên...": câu 7 viết "tuy nhiên độ ồn mô-men trợ lực tăng"; Abstract "but its assist-torque noise is higher".
- Gộp câu 8 và 9 kèm số: câu 8 mới nêu 15.1 µs trong chu kỳ 1 ms và 0.025 đến 0.029 g.

Khác bản trong others: bỏ ý "xếp hạng giữ nguyên khi đổi tải trọng, vệt khí nén, cánh tay đòn" và cụm "vô-lăng nhẹ hơn cần thiết"; không đổi nội dung nào khác.

## Số dùng
- 3.5 đến 6.5 lần: Chương 4, mục 4.7 (4.24 STEADY, 3.51 SLIP, 6.54 WEAVE).
- 15.1 µs trong chu kỳ 1 ms: Chương 5, mục 5.2.2 (bước tính và chặn lâu nhất của MapPID, 15 lần chạy, không lỡ nhịp).
- 0.025 đến 0.029 g: Chương 5, mục 5.1.4 (sai số hiệu dụng gia tốc ngang khi nhận dạng độ cứng lốp trên dữ liệu độc lập; 0.044 đến 0.051 g với thông số của luận văn).

## Việc còn lại
- 07/12/2026: đã có `abstract_gemini.*` và `abstract_mix.*` (nền Gemini, sửa câu 1, 2, 3, 5, 6, 7, 8 và E1, E3, E4, E5, E6, E7, E8; số kiểm lại ở ch5 câu ‹53›, ‹117›, Bảng thời gian tính). Còn: người dùng duyệt mix, chép vào `others.txt`, dựng lại `luanvan`.
- Độ dài bản mix: tiếng Việt 383 âm tiết (đếm theo khoảng trắng), tiếng Anh 273 từ, vượt mức 250 vì có mục đích nhánh PID và số liệu thầy yêu cầu; cân nhắc rút nếu mẫu chặt.
