# Luận văn bản sắp xếp lại sáu chương (theo góp ý của thầy): phần đầu, Chương 1 đến 5

Nguồn: `front_head.txt`, `lists.txt` (từ viết tắt, ký hiệu), `ch1.txt` đến `ch5.txt`. `draft/v2/` và `luanvan.*` giữ nguyên.

Dựng (từ gốc repo): `python -I -X utf8 tools/build_thesis_v3.py [N]` (N = chương cuối đưa vào, mặc định tất cả; `3` dựng lại bản C1-C3), rồi `tools/txt2docx.py <txt> <docx> --thesis`, rồi
`tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx`. Đầu ra: `luanvan_v3_C1-C<N>.txt/.docx/.pdf` (bản `C1-C3` giữ nguyên như đã gửi thầy; bản mới nhất `C1-C5` cũng được chép ra `Documents/Thesis/luanvan.pdf` và `luanvan.docx`, bản bảy chương cũ sao lưu ở `Desktop/Adaptive-EPS_backup_2026-11-27_luanvan_v2_truoc_thay_v3/`).

Chưa có: Chương 6, tài liệu tham khảo, phụ lục, danh mục công trình, lý lịch. Việc treo và quyết định: `Tracking/historychat_thesis.md`.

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

## Chương 4 lấy từ draft/v2 (viết 2026-11-27)

| Mục mới | Nguồn trong draft/v2 |
|---|---|
| mở đầu chương | ch4: đoạn mở đầu; ch5a: đoạn mở đầu (hai câu hỏi) |
| 4.1 Thiết lập mô phỏng | ch4: 4.1 |
| 4.2 (đoạn dẫn), 4.2.1, 4.2.2 | ch4: đoạn mở đầu thứ hai, 4.2.1, 4.2.2 |
| 4.2.3 Ràng buộc và điều kiện chấp nhận | ch4: 4.3 |
| 4.2.4 Tìm tham số và chọn điểm cuối | ch4: 4.4 |
| 4.2.5 Kết quả hiệu chỉnh | ch4: 4.5 (kể cả phần ảnh hưởng của ma sát khô) |
| 4.3 Kịch bản và chỉ tiêu đánh giá | ch5a: 5.1.1, 5.1.2 |
| 4.4, 4.5, 4.6 | ch5a: 5.2 (STEADY), 5.3 (SLIP), 5.4 (WEAVE; có phép tách nhánh bản đồ) |
| 4.7 Tổng hợp | ch5a: 5.5 (cả tỉ lệ trợ lực ngược) |
| 4.8.1 đến 4.8.3 | ch5b: 5.6.1 đến 5.6.3 |
| 4.9 Kết luận chương | ch4: 4.6; ch5b: 5.7 (gộp) |

Đổi số: phương trình (5.1) đến (5.3) thành (4.10) đến (4.12); hình 5.1 đến 5.8 thành 4.4 đến 4.11 (file ảnh giữ tên `Hinh_5_x_*.png`, nhãn trong chú thích đã đổi); bảng 5.1 đến 5.5 thành 4.5 đến 4.9. Tham chiếu sang Chương 2 và 3 đã đổi theo bản v3: (2.19) thành (3.13), (2.20) thành (3.14), (2.23) thành (3.17), (2.24) thành (3.9), (3.15) thành (3.31), (3.14) thành (3.30) và (3.33), (3.18) thành (3.34), (3.7) thành (3.24), (3.11) thành (3.28), (3.21) thành (3.37); Bảng 2.2 thành Bảng 3.1, Bảng 2.3 thành Bảng 3.2, Bảng 3.1 thành Bảng 3.3; mục 7.2, 7.3 thành 6.2, 6.3.

Khác bản v2 (có chủ ý): (1) phương trình (4.2) viết lại không dùng ngoặc nhọn thoát `\{ \}` vì bản cũ hiển thị sai; (2) mục 4.2.3 ghi thêm rằng ngưỡng e_rel ban đầu là 5 % rồi nâng lên 10 % và cả ba bộ được tìm lại từ đầu (theo `Documents/Shared/PhuongPhap_TimThamSo.txt` mục 13; người dùng cần xác nhận câu này); (3) câu "độ lệch lớn của Map là điều phép so sánh muốn cho thấy" đổi thành lời nói rõ giới hạn của cấu trúc Map trong các điều kiện đã đặt; (4) Hình 4.2 (`Hinh_4_2_Flow.png`) vẽ lại bằng `tools/make_fig_thesis_add.m` (`sel='4A'`) với nhãn mới ("kịch bản", "động cơ", số mục 4.2.x), nhãn nằm ở `tools/make_fig_thesis_add_labels.json`.

## Chương 5 ghép từ hai bản lẻ (2026-11-27)

| Mục mới | Nguồn |
|---|---|
| mở đầu chương, 5.1.1 đến 5.1.5 | `draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt` (khung GOLF_B): mở đầu, 6.1.1 (tách thành 5.1.1 bộ số đo và 5.1.2 phương pháp), 6.1.2, 6.1.3, 6.1.4 |
| 5.2.1 đến 5.2.4 | `Documents/Thesis/Verification/muc_6_2_pil.txt` (khung VERIFY_P2): 6.2.1 tách thành 5.2.1 phần cứng và 5.2.2 cách chạy, 6.2.2 tách thành 5.2.3 phát lại hở và 5.2.4 vòng kín |
| 5.3 Kết luận chương | ch6.txt 6.3, đoạn hai viết lại vì câu "tái tạo tới sai số làm tròn của số thực kép" dựa vào phép so SIL đã bỏ |

Hai file nguồn của hai khung kia KHÔNG sửa. Hình 5.1 trỏ thẳng tới `cho_gop/.../Hinh_6_1_Golf.png` (nơi `tools/make_fig_thesis_ch6_golf.m` ghi ra); Hình 5.2 là `Figures/STM32_PIL.jpg`; Hình 5.3, 5.4 là `figures/Hinh_PIL_VongKin.png`, `Hinh_PIL_KienTruc.png` (`tools/make_fig_thesis_ch6_pil_arch.py`, đã đổi nhãn "trễ motor" thành "trễ động cơ"); Hình 5.5 là `figures/Hinh_6_5_PIL_SLIP.png` (`tools/make_fig_thesis_ch6_pil.m`, nhãn "cả chuỗi" thành "cả kịch bản"). Số tài liệu bản nháp 29 đến 32 thành 27 đến 30.

Đổi số và tham chiếu: Hình 6.1 đến 6.5 thành 5.1 đến 5.5 (ảnh board lên trước vì được nhắc trước); Bảng 6.1 đến 6.5 thành 5.1 đến 5.5; (2.12) thành (3.4); mục 2.3.3, 2.4 thành 3.1.2; "như Chương 2" thành Bảng 3.2; (3.5)-(3.6) thành (3.22), (3.23); (3.14) chống bão hòa thành (3.30), (3.33); (5.1) thành (4.10); (5.3) thành (4.12); Bảng 2.2 thành Bảng 3.1; (2.24) thành (3.9); Bảng 5.5 (quy ước 5 %) thành mục 4.8.3; mục 5.6 thành 4.8; mục 7.2 thành 6.2; Chương 5 (mô phỏng) thành Chương 4. Thuật ngữ: chuỗi thành kịch bản, motor thành động cơ, lead-lag thành sớm – trễ pha, vận tốc (góc) yaw thành tốc độ quay quanh trục đứng (tốc độ yaw), góc bánh $\delta$ thành $\delta_f$, thêm định nghĩa $L=l_f+l_r$ ở lần dùng đầu.

## Số tài liệu (số nháp trong refs_ieee.txt -> số trong bản này, theo thứ tự xuất hiện)

1->1, 2->2, 4->3, 3->4, 5 đến 15 giữ nguyên, 18->16, 16->17, 17->18, 24->19, 21->20, 22->21, 23->22, 19->23, 20->24, 25->25, 26->26, 29->27, 30->28, 31->29, 32->30.

## Thuật ngữ đã thống nhất (áp tiếp cho Chương 6)

motor -> động cơ (trợ lực); mô-men mục tiêu -> mô-men lái mục tiêu; khâu bù lead-lag -> khâu bù sớm – trễ pha (lead-lag chỉ ghi lần đầu);
ca, chuỗi mô phỏng -> kịch bản (kịch bản hiệu chỉnh, kịch bản đánh giá); độ bám R -> chỉ tiêu sai số bám R; sai lệch mô-men e_T -> sai số bám mô-men;
độ êm -> độ ồn. "Chuỗi nhiễu" (chuỗi số ngẫu nhiên của cảm biến) vẫn dùng.

## Chương 1 đến 5 đã dẫn các mục sau, Chương 6 và phụ lục phải có

6.2 (giới hạn của mô hình và của kết quả: Chương 4 dẫn tới đây về
kích thích chu kỳ 0.67 s chưa có trong CALIB, về mức ±20 % và các ngưỡng do luận văn chọn); 6.3 (hướng phát triển: phép thử đặt bảng của bản đồ bằng không trong MapPID để kiểm giả thuyết hệ số PID khác PID riêng, mục 4.6);
Phụ lục C.3 (chi tiết lưới tìm kiếm, Chương 4 dẫn tới ở mục 4.2.4).
