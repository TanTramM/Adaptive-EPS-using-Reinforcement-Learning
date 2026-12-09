# Chương 1 (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II). Nguồn nội dung: `viet/draft/ch1/ch1_mix.txt`.

## Hiện trạng (10/12/2026)

- Có `ch1_claude` (b1), `ch1_gemini` (b2), `ch1_mix` (b3, xem cuối file).
- Viết lại theo ý, không bám câu bản Việt. Khác bản Việt: hai đoạn mở 1.1 viết gọn lại, mục 1.1.1 tách ý "cấu hình" rồi "chọn cột lái", mục 1.2 đổi thứ tự (thống kê, cơ chế lốp, hệ quả, nguyên nhân điều khiển, giới hạn độ dốc), đoạn 1.3.3 gộp các nghiên cứu theo nhánh. Số đoạn và số câu khác bản Việt. Giữ số đề mục, Bảng 1.1 (9 dòng), tài liệu [1]-[5], [7]-[18], mọi dẫn chéo mục (2.1, 2.2, 2.5, 3.1.4, 3.2.1, 3.2.3, 3.3.4, 3.5.2, 3.5.3, 4.2.1, Chương 3 đến 6).
- Bảng 1.1 đặt sau mục 1.3.1 (trước 1.3.2) vì ở các vị trí khác trang đứng trước bị trống 75-90 %. Bảng cao gần một trang, nên khi b3 đổi chữ phải dựng lại để kiểm.

## Hình cần chèn ở b3 (b1 không chèn)

- Hình 1.1 (Cụm cột lái trợ lực điện, ảnh `Hinh_1_1_EPAS_column.jpg` có chú thích tiếng Anh, nguồn Samf4u, Wikimedia Commons, CC BY-SA 4.0 [6]). Chèn sau đoạn thứ ba của 1.1.1 (câu "The thesis studies the column configuration..."), kèm một câu dẫn: động cơ hình trụ ở bên phải nối vào cột lái qua hộp giảm tốc, phía vô-lăng bên trái. Ảnh hiện trong thư mục có chữ Việt hay không phải kiểm: nếu còn chữ Việt thì làm bản tiếng Anh (xem cách làm ở hình ch2).
- Tài liệu [6] chưa được trích vì chưa có hình; chèn hình thì [6] mới xuất hiện trong danh mục.

## Việc kiểm cho b3

- Fan [10]: "capping the increase in steering effort at 25 %". Bản Việt ‹50›, ‹70› ghi "giới hạn mức bù ở 25 %": nguồn là giới hạn mức tăng lực lái. Hỏi người dùng có sửa bản Việt không.
- JTEKT [5] là trang web, chưa kiểm câu "cabin" và "so sánh pinion êm hơn column".
- FHWA 77 % [9] giữ theo bản Việt, chưa mở lại nguồn.
- Bản Việt ‹128›/mục 1.9 Chương 4 còn nhắc "độ nhạy theo thông số xe": kiểm với Chương 4 hiện hành.
- Các số CALIB (140 s, 9 vận tốc, 0.1-0.3 g, chu kỳ 2 s và 1 s, trên 5 Hz) lấy từ bản Việt; kiểm lại với Chương 4 khi viết.
- Bản Việt dùng chữ "dòng bù" cho compensating current: bản tiếng Anh dùng "compensating current".

## b3 `ch1_mix` (10/12/2026, khung THESIS)

- Nền: `ch1_gemini` (giữ câu chữ Gemini). 11 trang, 0 vấn đề, các trang đầy 88-91 %. `luanvan_eng` đã dựng lại với `ch1_mix`.
- Chèn Hình 1.1 (ảnh đã có nhãn tiếng Anh, không cần làm lại) sau đoạn C-EPS của 1.1.1, kèm câu dẫn; [6] nay được trích.
- Bảng 1.1 dời lên ngay sau đoạn đầu của 1.3.1 (thử bốn vị trí; vị trí cũ cuối 1.3.1 để trang 5 trống 59 %). Ô của Fan dùng dấu cách không ngắt trong "25 %".
- Nguồn đã kiểm: [7] (tr. 1: map quyết định phần lớn trợ lực, "most affects" cảm giác lái; ba thành phần, logic phụ "generally added"; Kim và Song 2002 đề xuất đầu tiên với PI; mục 4.3 Bảng 4: thử ở trạng thái đỗ, lead-lag + DOB trong 0.1 N·m, so với PID + DOB và LQG), [10] (tr. 6: hệ số tăng lực lái giới hạn 25 % "so as not to compromise ease of steering"; mô hình được kiểm bằng thử trên xe có cảm biến SG-310, không phải bàn thử), [11] (hai chiến lược riêng; chiến lược bù dòng làm đáp ứng quá độ kém đi), [14] (mục 5-6: bản điều khiển bão hòa gây chattering), [15] (mục rủi ro: tính toán nặng, phụ thuộc hiệu chỉnh tập luật, thay đổi bám đường "may affect the robustness"), FHWA [9] (trang web: "Over 77 percent ... during rain or mist", trung bình 2019-2023), JTEKT [5] (trang web: column trong cabin, không cần chống nước, "in principle for light, compact and medium cars"; pinion "calmness" so với column; dual pinion tự do lắp đặt, công suất lớn; rack cho "medium-to large-sized vehicles").

| Gemini | Mix | Lý do |
|---|---|---|
| "For larger mid-size and full-size vehicles with stricter steering-quality targets" | "For mid-size and large vehicles that require better steering performance" | JTEKT: medium-to-large |
| "judges road grip" và các chữ "grip" khác | road surface, low-friction, adhesion limit, friction changes, tire–road friction | quy tắc văn (không dùng grip) |
| (không có) | câu dẫn và Hình 1.1 | b3 chèn hình |
| "never operates by itself"; "is always paired with it" | "does not operate by itself"; "accompanies it" | không khẳng định tuyệt đối |
| "A full production EPS controller includes" | "A conventional EPS controller generally consists of" | đúng chữ của [7] |
| "FHWA attribute over 77 % ... to rain or mist" | "over 77 % ... happen during rain or mist" | nguồn chỉ nói xảy ra lúc mưa, không nói nguyên nhân |
| "oversteer the handwheel" | "turn the handwheel further than the corner requires" | oversteer là thuật ngữ quay vòng thừa, sai nghĩa |
| Bảng, Fan: "bench check of plant model" | "vehicle test to validate the plant model" | [10] thử trên xe |
| Bảng, Saifia: "saturation induces vibration" | "the saturated-control variant chatters" | [14] |
| Bảng và 1.3.2, Nguyen: "sensitivity to friction changes", "may lose robustness" | "road-adhesion changes may affect robustness" | đúng mức của [15] |
| "outperforming both PID and linear optimal designs" | "better than a PID controller and a linear quadratic Gaussian (LQG) controller" | [7] Bảng 4 |
| "No published study compares" | "The surveyed literature contains no study that compares" | chỉ nói trong phạm vi đã khảo sát |
| "production EPS controllers routinely sum auxiliary torque functions onto their output" | "conventional EPS controllers generally add the torque of auxiliary functions to the main assist from these two blocks" | đúng [7] |
| "generalize across platforms" | "are the parts that may carry over to other vehicles" | không nói quá (một xe mô phỏng) |
| "reinforces the credibility"; "Three main contributions emerge"; "forms the focus" | "supports"; "The thesis makes three main contributions"; "is the subject" | humanizer |

## Việc còn lại sau b3
- Hỏi người dùng có sửa bản Việt ‹50›, ‹70› (Fan: giới hạn mức TĂNG LỰC LÁI 25 %, không phải mức bù).
- Mục 1.9 nhắc "sensitivity to vehicle parameters" ở Chương 4: kiểm khi Chương 4 viết lại xong.
