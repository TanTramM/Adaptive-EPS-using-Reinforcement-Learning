# Luận văn bản sắp xếp lại sáu chương (theo góp ý của thầy): phần đầu, Chương 1 đến 3

Nguồn: `front_head.txt`, `lists.txt` (từ viết tắt, ký hiệu), `ch1.txt`, `ch2.txt`, `ch3.txt`. `draft/v2/` và `luanvan.*` giữ nguyên.

Dựng (từ gốc repo): `python -I -X utf8 tools/build_thesis_v3.py`, rồi `tools/txt2docx.py <txt> <docx> --thesis`, rồi
`tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx`. Đầu ra: `luanvan_v3_C1-C3.txt/.docx/.pdf`.

Chưa có: Chương 4 đến 6, tài liệu tham khảo, phụ lục, danh mục công trình, lý lịch. Việc treo và quyết định: `Tracking/historychat_thesis.md`.

## Chương 3 lấy từ draft/v2

| Mục mới | Nguồn trong draft/v2 |
|---|---|
| 3.1.1 Cấu trúc tổng thể | ch2: 2.1; ch3: đoạn mở đầu |
| 3.1.2 Liên kết cột lái, lốp và thân xe | ch2: 2.2 (ma sát tanh, góc vô-lăng), 2.3 (chặn vệt khí nén, hình lực theo góc trượt), 2.4, 2.5 |
| 3.1.3 Động cơ trợ lực và cảm biến | ch2: 2.8 |
| 3.1.4 Thông số mô hình | ch2: bảng thông số và các đoạn nguồn tham số |
| 3.2 Mô-men lái mục tiêu, giới hạn trợ lực | ch2: 2.6, 2.7 |
| 3.3 Map | ch3: 3.1, 3.2 |
| 3.4 PID | ch3: 3.3.1, 3.3.3 (phần cấu hình; phần lý thuyết đã ở 2.7) |
| 3.5 đến 3.7 | ch3: 3.4, 3.5, 3.6 |

Ký hiệu đổi: cánh tay đòn tổng ở góc trượt bằng không viết là `e_c + t_0` (bản cũ dùng `e_p0`, trùng ký hiệu vệt khí nén của tài liệu [1]).

## Số tài liệu (số nháp trong refs_ieee.txt -> số trong bản này, theo thứ tự xuất hiện)

1->1, 2->2, 4->3, 3->4, 5 đến 15 giữ nguyên, 18->16, 16->17, 17->18, 24->19, 21->20, 22->21, 23->22, 19->23, 20->24.

## Thuật ngữ đã thống nhất (áp tiếp cho Chương 4 đến 6)

motor -> động cơ (trợ lực); mô-men mục tiêu -> mô-men lái mục tiêu; khâu bù lead-lag -> khâu bù sớm – trễ pha (lead-lag chỉ ghi lần đầu);
ca, chuỗi mô phỏng -> kịch bản (kịch bản hiệu chỉnh, kịch bản đánh giá); độ bám R -> chỉ tiêu sai số bám R; sai lệch mô-men e_T -> sai số bám mô-men;
độ êm -> độ ồn.

## Chương 1 đến 3 đã dẫn các mục sau, Chương 4 đến 6 phải có

4.1 (rời rạc hóa, chu kỳ 1 ms); 4.2.3 (ràng buộc ổn định, T_d < T_i, hình sin chu kỳ 0.5 s); 4.2.4 và 4.2.5 (chọn K_max = 6.77, bốn hằng số
thời gian, ảnh hưởng của ma sát); 4.7 (tỉ lệ trợ lực ngược); 4.6, 4.8 (đóng góp ở 1.5); 5.1 (xác thực), 5.2 (PIL); 6.2 (giới hạn của mô hình).
