# Kế hoạch sửa luận văn theo góp ý của thầy ngày 11/12/2026

Lập: 11/12/2026 15:11 (khung THESIS). Áp dụng cho bản Việt `Documents/Thesis/viet/draft/`. Nguồn góp ý: ảnh ghi chú viết tay và `Documents/Thesis/GopYCuaThay.txt` (dòng 11-17).
Đã làm theo các câu đã chốt (xem mục 6, 11/12/2026 15:42). Mục nào ghi [CẦN CHỐT] thì chờ người dùng trả lời rồi mới làm.

## 1. Đã sửa (Lượt 75-76, 11/12)

| Góp ý | Đã làm |
|---|---|
| Không dùng "vệt khí nén" | Đổi thành "vệt lốp" ở 16 chỗ (ch2, ch3, ch4, ch5, ch6) |
| Đưa hình caster lên đầu 2.3.3 | Nay là Hình 2.3, có câu dẫn ‹32a›; hình cánh tay đòn thành Hình 2.4, đặt cuối 2.3.4 |
| Bỏ Hình 2.5 (Chương 2 không có biểu đồ) | Bỏ hình và đoạn ‹62q›-‹62t›; Bảng 2.2 giữ |
| 1.7 nói cách chạy MATLAB và nguồn dữ liệu | Thêm ‹107a›, ‹111a›, viết lại ‹112› kèm ‹112a›, ‹112b› (bộ JKK, Golf VII, 5 tệp) |
| Bỏ "trên MATLAB" ở tên Chương 4 | "MÔ PHỎNG VÀ ĐÁNH GIÁ" |
| "Đối chiếu" thành "thử nghiệm" | Tên Chương 5; sau đó cả 13 chỗ trong Chương 5 (hai chỗ nghĩa so sánh viết "thử nghiệm so với"). Phần này CHƯA dựng lại docx/pdf |

## 2. Mục tiêu và chỉ tiêu đánh giá: viết lại 1.7

Thầy yêu cầu: mục tiêu phải nói cải thiện trợ lực thừa thế nào, cải thiện bao nhiêu là đạt, chỉ tiêu ở đâu ra, vì sao đặt chỉ tiêu đó, cơ sở gì.

Nội dung dự kiến thêm vào 1.7 (giữ bốn bước hiện có, thêm phần chỉ tiêu):

1. **Đại lượng đo trợ lực thừa:** sai lệch có dấu $\varepsilon=(T_s-T_{ref})/T_{ref}$ trong các đoạn giữ cua; $\varepsilon<0$ là vô-lăng nhẹ hơn mức người lái ưa thích, tức trợ lực thừa.
2. **Hiện trạng:** bản đồ cố định (Map) làm vô-lăng nhẹ dần khi hệ số bám giảm. Số của Map ($-1.5$, $-6.4$, $-13.9$ % ở $\mu$ = 0.5, 0.33, 0.24; vũng nước $-12.6$ %) là kết quả mô phỏng của luận văn.
3. **Đạt khi nào:** phần sai lệch còn lại nhỏ đến mức người lái không nhận ra, $|\varepsilon|\le10\%$. Ở bậc trơn nhất, như vậy là phải giảm sai lệch từ 13.9 % xuống dưới 10 %, tức ít nhất khoảng 28 % so với Map.
4. **Cơ sở của mốc 10 %:** ngưỡng phân biệt JND của Deborne và cộng sự [26]: chiều kim đồng hồ 14.8 % (1 N·m) đến 10.2 % (5 N·m), ngược chiều 18 % đến 12.7 %. Luận văn lấy giá trị thấp nhất. Chính [26] nêu kết quả dùng để đánh giá luật điều khiển, "such as acceptable steady state error" (đã đọc tại PDF gốc).
5. **Vì sao mốc này chặt:** [26] đo tĩnh, người thử không lái xe; [26] cũng ghi người thử khó nhận ra hơn khi mô-men thử nhỏ hơn mô-men chuẩn, mà trợ lực thừa đúng là trường hợp này. Hai điều này đều cho thấy ngưỡng thật khi lái còn rộng hơn.
6. **Ràng buộc giữ lại:** bộ điều khiển không cần biết hệ số bám.

Người dùng đã chốt: BỎ ràng buộc "giữ nguyên nhánh bản đồ" khỏi danh sách chỉ tiêu; giữ ràng buộc "không cần biết hệ số bám".

Cần nói thật trong văn bản:
- Map ở −13.9 % vượt mốc 10 % nhưng vẫn nằm trong khoảng 10.2-18 % của [26]; ghi rõ luận văn chọn giá trị thận trọng nhất và lý do (ý 5).
- JND chỉ đo cho mô-men tĩnh, nên chỉ chấm đạt/không đạt ở cửa sổ giữ cua; đoạn đánh lái liên tục (WEAVE) và độ ồn $S$ chỉ so sánh, không chấm.
- Mốc 10 % đã có trước lần tìm tham số cuối (dùng ở 4.2.3); dùng nó để chấm trên đường trơn là cách trình bày, không đổi kết quả nào.

[CẦN CHỐT]
- 2a. Đổi tên 1.7 thành "Phương pháp nghiên cứu và chỉ tiêu đánh giá", hay để chỉ tiêu ở 1.5 "Mục tiêu..."? (Người dùng nói 1.7.)
- 2b. Số hiện trạng của Map (ý 2) là kết quả của Chương 4. Ghi số ngay ở 1.7, hay 1.7 chỉ nói định tính, số để ở 4.5 và 4.7?
- 2c. Cửa sổ chấm đạt/không đạt: ba bậc thang bám (2 s cuối mỗi bậc) và vũng nước? Vũng nước có cả quá độ (không phải sai lệch xác lập), nên có thể bỏ khỏi phần chấm.
- 2d. Ràng buộc "giữ bản đồ" bỏ khỏi chỉ tiêu, nhưng 1.4 (khoảng trống thứ hai ‹80›-‹85›, đoạn ‹86› "với yêu cầu giữ nguyên bản đồ") và 1.8 ‹115› vẫn nói về việc giữ bản đồ. Giữ nguyên các đoạn đó, hay sửa theo?
- 2e. Thêm bảng chấm đạt/không đạt ở 4.7 và một câu ở 6.1?

## 3. Mốc 10 % ở Chương 4: có nên bỏ?

Đề xuất: KHÔNG bỏ hết. Mốc 10 % là một điều kiện thật của quy trình chọn tham số: Map không có điểm nào vừa đạt 10 % vừa qua phép thử chấp nhận, nên phải chọn từ mặt "safe"; Bảng 4.3 và B.2 cũng đếm theo mốc này. Bỏ đi thì Chương 4 tả sai cách đã chọn tham số.

Cách làm đề xuất (chuyển phần cơ sở về 1.7, Chương 4 chỉ dẫn lại):

| Chỗ | Nội dung hiện tại | Đề xuất |
|---|---|---|
| 4.2.3 ‹52› | Điều kiện $e_{rel,max}\le10\%$ | Giữ, thêm "(chỉ tiêu ở mục 1.7)" |
| 4.2.3 ‹53›-‹54› | Giải thích JND và "ngưỡng tham khảo định hướng" | Bỏ, vì đã chuyển sang 1.7 |
| 4.2.4 ‹63›, 4.2.5 ‹70›, ‹71›, ‹94c› | Mặt full, Map không đạt 10 % | Giữ (là kết quả thật của quy trình) |
| 4.3 ‹119› | JND 10.2-18 % là "mốc tham khảo" | Viết lại thành mốc chấm đạt 10 % theo 1.7; hai cách nói hiện nay mâu thuẫn nhau |
| 4.4 ‹127› | So độ lệch STEADY với khoảng 10.2-18 % | Bỏ đoạn so JND; nếu giữ thì chỉ nói các mức 0.35-0.38 g nằm ngoài dải chấm 0.1-0.3 g |
| 4.5 ‹153› | −13.94 % "nằm trong khoảng" JND | Đổi thành "vượt mốc 10 %, không đạt" |
| 4.8 ‹196›, ‹200› | Mốc 10 % khi đổi $t_0$, $e_c$ | Giữ |
| 4.2.2 ‹29› | "giảm 10 %" (ví dụ về trung bình nhân) | Không liên quan, giữ |
| 6.1 ‹9›, ‹15e›; 6.2 ‹35›, ‹45› | Mốc 10 %, giới hạn của JND | Giữ; ‹45› đang gọi 10 % là "lựa chọn mang tính quy ước", sửa cho khớp cơ sở JND ở 1.7 |

[CẦN CHỐT] 3a. Đồng ý giữ mốc trong quy trình chọn tham số và chỉ bỏ các đoạn giải thích JND lặp lại (‹53›-‹54›, ‹127›) chứ?

## 4. Các việc còn treo (chưa sửa)

1. Dựng lại `viet/luanvan` và `ch5_mix.docx/pdf` sau khi đổi "thử nghiệm" trong Chương 5 (người dùng bảo chưa dựng).
2. [CẦN CHỐT] Hình đưa lên đầu 2.3.3: hình caster chỉ vẽ $e_c$, không vẽ vệt lốp $t_p$; nếu ý thầy là thấy vệt lốp trước khi phân tích lực thì phải là hình cánh tay đòn.
3. Trang 5 của [26] có bảng JND dạng ảnh, chưa đọc được giá trị ở 3 N·m (gần mức mô-men của đoạn $\mu$ = 0.24). Đọc ảnh trang trước khi viết 1.7.
4. Kiểm lại các số dùng cho chỉ tiêu (−13.94, −12.56, ±0.16, −0.84, −0.51 %) với file kết quả gốc trong `Result/`, không chỉ lấy từ văn bản Chương 4.
5. Danh sách trang in màu sẽ đổi sau khi dựng lại (hiện là 12 trang: 20, 35, 37, 55, 57, 70, 76, 78, 79, 81, 90, 94).
6. Bản tiếng Anh `eng/` chưa nhận các sửa của Lượt 71 (rà trích dẫn) và Lượt 75-76.
7. Việc cũ còn treo: Phụ lục B.2 tả script PIL cũ (`run_pil_all`, `analyze_pil`, `plot_pil`); ABSTRACT tiếng Anh chưa theo Tóm tắt mới; trang nhiệm vụ (BIỂU MẪU 5).
8. Chưa commit các thay đổi từ Lượt 54.

## 5. Thứ tự làm đề xuất (sau khi chốt)

1. Đọc ảnh trang 5 của [26] và kiểm số ở `Result/` (việc 4.3, 4.4).
2. Viết 1.7 (mục 2), sửa 1.4 và 1.8 nếu chốt 2d.
3. Sửa Chương 4 theo bảng mục 3, thêm bảng chấm ở 4.7, câu ở 6.1 và sửa 6.2 ‹45›.
4. Dựng lại toàn quyển và các chương, xem trang, dò lại trang in màu.
5. Ghi bảng sửa vào `chN.md`, `KeHoach_LuanVan.md` mục 7 và nhật ký.

## 6. Đã chốt và đã làm (11/12/2026 15:42, Lượt 79)

- 2a đồng ý đổi tên 1.7; 2b hiện trạng Map chỉ định tính; 2c bỏ vũng nước khỏi chấm đạt/không đạt; 2d sửa 1.4 (‹86›, ‹87›) và 1.8 (‹115›) bỏ ràng buộc giữ bản đồ; 2e thêm Bảng 4.7 chấm ở 4.7 và câu ‹13a› ở 6.1; 3a giữ mốc 10 % trong quy trình chọn tham số, bỏ ‹53›, ‹54›, ‹127›.
- Việc 4.2: thêm hình bánh xe giải thích vệt lốp, gộp với hình cánh tay đòn thành Hình 2.3 ở 2.3.3; hình caster thành Hình 2.4 ở 2.3.4. Bỏ "Hình vẽ bằng MATLAB" ở mọi chú thích.
- Việc 4.3, 4.4: đã đọc Bảng 2 trang 5 của [26] (3 N·m: 11.2 % và 13.3 %) và kiểm số ở `Result/Compare/Friction/Friction_SSW_windows.csv`.
- Việc 4.1, 4.5: đã dựng lại `viet/luanvan` (118 trang, 0 vấn đề) và `ch1`-`ch6` `_mix.docx/pdf`; in màu 12 trang PDF: 20, 36, 37, 55, 57, 70, 76, 78, 79, 81, 91, 95.
- Còn treo: khoảng trống thứ hai ở 1.4 (‹80›-‹85›) vẫn nói về việc giữ bản đồ trong tài liệu (chưa sửa, chờ người dùng); việc 4.6-4.8.
