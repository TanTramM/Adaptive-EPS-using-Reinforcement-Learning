# Kế hoạch sửa bản tiếng Anh theo hai bản phản biện

Lập 10/12/2026 (khung OVERALL). Trạng thái: CHƯA SỬA GÌ, chờ người dùng chốt các câu hỏi ở mục 4.

## 0. Nguồn, cách kiểm, nơi sửa

- Hai bản phản biện (đều đọc `luanvan_eng.pdf` 109 trang, dựng 10/12/2026 01:48):
  - `Documents/Thesis/eng/phan_bien_luanvan_eng_claude.md` (gọi tắt **CL**): 6 mục A, 26 mục B, 19 mục C.
  - `Documents/Thesis/eng/phan_bien_luanvan_eng.md` (gọi tắt **GE**, Gemini): 6 mục A, 10 mục B, 7 nhóm C.
- Cách kiểm: đọc lại toàn bộ `eng/luanvan_eng.txt` (nguồn của bản PDF đó); mở Hình 2.1, 3.4, 3.6, 4.2; đọc các kết quả đã chạy ở `Result/Compare/Friction/` (`Friction_answers.txt`, `Friction_SSW_whole.csv`, `Friction_SSW_windows.csv`, `Hold/Map_hold_summary.txt`); đối chiếu ghi chú kiểm nguồn trong `Documents/Shared/phanbien/PhanBien_LuanVan.md`; tính lại các phép tính tay mà hai bản nêu.
- Nơi sửa: `luanvan_eng` dựng từ `eng/draft/<chương>/<chương>_mix.txt`, `abstract/abstract_mix.txt` và `others/others.txt`, nên mọi sửa nội dung vào các file đó (giữ văn phong nền Gemini, chỉ thay cụm tối thiểu), rồi dựng lại bằng `tools/build_thesis.py --lang eng --docs`. Bản `_claude` của bước b1 không phải nơi sửa.
- Bản tiếng Việt `viet/` có cùng nội dung: các sửa về số, lập luận và tuyên bố cũng phải đưa sang đó (câu hỏi Q2). Cập nhật 10/12 15:20: người dùng chọn làm bản Việt trước; kế hoạch riêng ở `KeHoach_SuaLuanVan_viet.md` (cùng thư mục). Sửa một chỗ sai ở mục 2.2 và T5: độ lệch 5.9 % đạt khi giữ 4 s (giữ 3 s còn 11.1 %), không phải "từ 3 s trở lên".

## 1. Kết luận chung

Hai bản phản biện trùng nhau ở phần lõi, và phần lõi đó đúng. Có bốn điểm nặng nhất:

1. Hệ số "MapPID giảm sai số của Map 3,5 đến 6,5 lần" chủ yếu đo phần MapPID bù **ma sát khô cột lái** và phần **map bị cắt độ dốc**. Phần khắc phục trợ lực thừa khi μ giảm chiếm ít trong con số đó. Dữ liệu có sẵn xác nhận điều này (mục 2.2).
2. Câu "MapPID giữ nguyên cảm giác lái đường khô của map" trái với chính thiết kế. Bảng $T_{ref}$ không khớp với map đã cắt, nên nhánh PID thêm trợ lực ngay trên đường khô (mục 3.5.2 tự thừa nhận). Mục 3.5.3 lại nêu điều kiện ngược lại.
3. Map trượt cổng $e_{rel}\le10\%$ chủ yếu vì hai lựa chọn của luận văn: hệ số làm trơn $c$ của hàm tanh và thời gian giữ 2 s của CALIB. Dữ liệu có sẵn cho thấy giữ từ 3 s trở lên thì thiết kế Map đã chọn đạt khoảng 6 %.
4. Abstract và mục 6.1 nói mạnh hơn dữ liệu ở ba chỗ: "quieter in every case", phần kiểm chứng Golf, và phần PIL.

Không chỗ nào trong bốn điểm này buộc phải chọn lại tham số. Có thể sửa bằng văn bản, bằng số có sẵn và vài phép hậu xử lý. Phần chạy thêm là tùy chọn (mục 3, nhóm 3).

## 2. Đối chiếu từng ý

### 2.1. Ý sai hoặc nói quá (không sửa, hoặc chỉ sửa nhẹ)

| Mục | Phản biện nói | Thực tế | Xử lý |
|---|---|---|---|
| GE A2 | Hình 2.1 vẽ $T_r$ và $F_{load}$ cùng chiều dương | Sai. Trên hình, $T_r$ và $T_f$ quay ngược chiều $\theta_2$, và $F_{load}$ hướng sang trái, ngược chiều $x_r$ | Không sửa chiều. Chỉ xem lại nhãn $n_{st}$ đặt trên bánh răng (nhỏ, C) |
| CL B3 | Số FHWA 77 % "rain or mist" có thể sai | Sai. Trang FHWA ghi "over 77 percent ... during rain or mist conditions" (đã kiểm, `PhanBien_LuanVan.md` dòng 8 và 219) | Không sửa |
| GE A1 | Câu Abstract "quieter in every case" là "sai sự thật" | Nói quá. Câu này đúng nghĩa đen cho ba ca chấm (Bảng 4.5, 4.6), nhưng dễ hiểu sai: trên CALIB thứ tự ngược lại, ở SLIP chênh nhỏ, và một trong ba lần RT đảo thứ tự | Vẫn sửa câu (việc T1), nhưng không phải vì sai số liệu |
| CL B19 | Ở SLIP, chênh 1,6 % là hòa theo quy ước (4.12) | Sai số học. Độ phân tán giữa các seed là 1,2 % và 1,5 %, đều nhỏ hơn 1,6 %. Theo cặp seed, MapPID thấp hơn ở cả 5 seed | Như trên |
| GE B6.1 | "Biên độ nhảy tối đa $NK_p\Delta T_{s,m}$" mâu thuẫn với rời rạc Euler lùi | Không mâu thuẫn, vì đó là cận trên. Sau rời rạc, bước nhảy thật là $NK_p/(1+\Delta t/\tau_f)$, nhỏ hơn cận | Chỉ thêm phương trình sai phân vào phụ lục (T12) |
| GE B7.2 | 882 009 bước host và 900 831 ngắt "không đồng nhất" | Hai số đếm hai thứ khác nhau: bước host được chấm từ 2 s, còn ngắt đếm cả 100 s, ở hai phía khác nhau | Thêm một mệnh đề giải thích (T11) |
| CL B5 | Phần phạm vi chưa nói người lái là đầu vào góc hở | Mục 1.6.2 đã nói. Chỉ thiếu câu nêu hệ quả: luận văn không thể hiện được rủi ro người lái đánh quá tay | Thêm nửa câu (T14) |
| GE A6 | Độ cứng nhận dạng ($561$ N/deg mỗi lốp) "phi vật lý" | Nói quá. Mục 5.1.3 đã nói đây là giá trị hiệu dụng, gồm cả độ mềm của cơ cấu lái. Phần đúng là độ chệch do khớp hai kênh lệch thang đo (xem CL B24) | Xử lý trong T10 |
| GE A3 | Lỗi an toàn "ASIL-D chí mạng" | Mức ASIL là lời khẳng định không có căn cứ. Phần đúng: mô hình góc vô-lăng cho trước không xét được trường hợp buông tay và nguy cơ tự đánh lái | Đưa vào giới hạn 6.2 và hướng phát triển (T14), không chạy thêm |
| GE C4 (một ý) | Chỗ dây $T_{s,m}$ cắt dây $e_T$ ở Hình 3.6 không có cầu nhảy | Hình đã có cầu nhảy | Không sửa ý này. Các ý khác của C4 thì đúng (T16) |
| CL A1 (độ lớn) | Sai số do μ "nhỏ hơn cả chục lần" sai số đường khô | Nói quá: phép so sánh đặt 1,56 N·m trợ lực thiếu (ở 0,4 g, ngoài dải thiết kế) cạnh 0,158 N·m sai lệch $T_s$. Trong dải 0,1-0,3 g, sai số tĩnh đường khô lớn nhất là 5,73 % (30 km/h, 0,3 g), ngang sai số do μ trong ví dụ 3.3.4 (5,6 %) | Ý chính của A1 vẫn đúng (mục 2.2) |
| CL A6 (nguyên nhân) | Map lệch pha trong WEAVE là do mô-men vô-lăng đi trước $a_y$ một cách vật lý | Dữ liệu chỉ ra nguyên nhân chính là ma sát khô (mục 2.2). Ý chung "$T_{ref}$ tĩnh dùng tức thời phạt phần sớm pha bình thường" vẫn đúng ở các đoạn lái nhanh | Đưa vào giới hạn (T4, T14) |

### 2.2. Dữ liệu có sẵn làm rõ các chỗ tranh chấp

Tất cả số dưới đây là trung bình 5 seed 99995-99999 trong `Result/Compare/Friction/`, trừ khi ghi khác.

- **Ma sát khô quyết định sai số của Map** (`Friction_SSW_whole.csv`). Khi đặt $T_f=0$, $E_{RMS}$ của Map giảm từ 1,0585 xuống 0,533 N·m ở STEADY (−49,6 %), từ 0,689 xuống 0,603 N·m ở SLIP (−12,6 %), và từ 1,451 xuống 0,710 N·m ở WEAVE (−51,0 %). Tỷ số Map/MapPID khi $T_f=0$ là 3,46, 2,32 và 3,38, so với 4,24, 3,51 và 6,54 khi có ma sát. Điều này xác nhận CL A1, CL A3 và GE B3.
- **WEAVE** (`Friction_SSW_windows.csv`). Cửa sổ quanh tâm của Map đổi từ +9,6 % sang −0,2 % khi bỏ ma sát, và cửa sổ đổi làn khô từ −76,6 % sang −24,3 %. Vậy GE A5 đúng: dạng bậc thang và sớm pha là ma sát đổi dấu khi vận tốc cột lái đảo chiều. Giải thích trong mục 4.6 ("vùng chết cộng độ dốc map lớn") sai, và GE A5 cũng đúng khi tính độ dốc map ở điểm làm việc đó chỉ khoảng 0,07.
- **Khi $T_f=0$, PID và MapPID lại kém đi ở SLIP** (+26,9 % và +32,6 %). Hiện chưa có giải thích. Nếu đưa các số $T_f=0$ vào bài thì phải nêu điều này, có thể là vì ma sát giảm chấn các gai lúc μ trở lại 0,8.
- **Thời gian giữ** (`Hold/Map_hold_summary.txt`; thiết kế Map đã chọn, 30 km/h, 0,3 g). Trong các cửa sổ 1 s sau khi hết dốc, sai lệch là 58,3, 25,4, 11,1, 5,9 rồi 5,7 %. Bản lý tưởng không có ma sát luôn là 5,73 %. Vậy CL A3 đúng: với thời gian giữ từ 3 s trở lên, thiết kế đã chọn đạt cổng 10 %. Kết quả này chỉ có cho thiết kế đã chọn, không cho các ứng viên khác.
- **Hình 3.4 (60 km/h).** Dưới 0,1 g, Map nhẹ hơn $T_{ref}$ khoảng 0,25-0,3 N·m, tức trợ lực thừa ngay trên đường khô. Trên 0,33 g, Map nặng hơn tới khoảng 1,5 N·m. Trong 0,1-0,3 g, sai lệch đường khô rất nhỏ, còn sai lệch do μ = 0,35 lên tới khoảng 0,15 N·m ở 0,3 g. CL A1 đúng ở hai đầu của dải, nói quá ở giữa dải.
- **Đoạn 0-0,1 g của $T_{ref}$.** Ở 60 km/h và 0,05 g, $T_{ref}\approx1{,}36$ N·m, lớn hơn $T_r\approx1{,}33$ N·m (suy từ nghiệm của Map trên Hình 3.4), nên muốn bám thì phải có trợ lực âm. GE B3 đúng. Đây là phần nội suy PCHIP do luận văn thêm, và WEAVE quanh tâm (0,05 g) rơi đúng vào đó.
- **Hình 3.6.** Không có $H_v$, $v_m$ không nối từ plant, và khâu giới hạn không nhận $v_m$. GE C4 đúng ở các ý này.
- **Hình 4.2.** Chú giải vẽ $T_s$ màu xanh dương, nhưng khung PID vẽ màu cam và khung MapPID màu xanh lá. GE C5 đúng.
- **Phép tính tay đã kiểm lại.** Các phép sau đều khớp: $K_{us}$ tăng từ 0,00176 lên 0,00365 (GE A6); đỉnh lực của Magic Formula ở 6,3° và vệt khí nén về 0 ở 7,8° khi μ = 0,8 (CL B9); bộ lọc cao bậc 1 ở 5 Hz giữ 19,6 % biên độ ở 1 Hz, 28,7 % ở 1,5 Hz và 37 % ở 2 Hz (GE B5, CL B13); độ lợi tần số cao khoảng 59 với PID và 52 với Map (CL A5).

### 2.3. Phân loại mọi mục (mục trùng được gộp)

Đ = đúng; Đ1P = đúng một phần; S = sai. Cột "Việc" trỏ tới mục 3.

| Mục | Nội dung | Đánh giá | Việc |
|---|---|---|---|
| CL A1, GE B1 | Map sai ngay trên đường khô; câu "giữ nguyên cảm giác đường khô" mâu thuẫn với 3.5.2 và 3.5.3; tỷ số 3,5-6,5 lần đo thứ khác | Đ (độ lớn nói quá, xem 2.1) | T1, T2, T3 |
| GE B1 ý 2-3 | Vùng chết của Map mất tác dụng khi đi thẳng (độ lệch $T_s$ 0,13 so với 0,003 N·m); nếu có bảng $T_{ref}$ khớp map thì PID đứng riêng cũng giữ được cảm giác đó | Đ | T2 |
| CL A2, CL B6, CL B1 | "$T_{ref}$ tự thích ứng theo μ" sai trong vùng lốp tuyến tính; lập luận về tín hiệu cảnh báo ở 3.5.2 không đứng | Đ1P: nên xếp B. Cần định lượng | T6, P1 |
| CL A3 | $c=100$ và giữ 2 s tạo ra 26,2 %; nguy cơ dao động "hunting" (khâu I cộng ma sát Coulomb); Map được chọn từ mặt Pareto vi phạm cổng | Đ (dữ liệu Hold xác nhận) | T5, T14, R4 |
| CL A4 | PM 30° cho mọi bộ nhưng thiết kế Map lấy 45° | Đ | T7, P5 |
| CL A5 | $S$ lớn so với $T_{ref}$, không có ngưỡng tuyệt đối, không báo độ gợn của $T_s$ | Đ1P: số đúng; câu "0,8 N·m cảm nhận rõ" không có nguồn | T9, P3 |
| CL A6 | $T_{ref}$ tĩnh dùng tức thời phạt phần sớm pha | Đ1P (xem 2.1) | T4, T14 |
| GE A3 | Không xét buông tay; khâu I có thể gây tự đánh lái; đường nghiêng ngang | Đ1P: là giới hạn, không phải lỗi | T14 |
| GE A4, CL B7, CL B22 | Trần $T_{a,max}$ nhân tạo, ở 20-25 km/h thấp hơn ở 100 km/h; chi phối 81 % và 95 % bình phương sai số | Đ | T8, P2, R5 |
| GE A5 | Giải thích sai hiện tượng bậc thang của Map trong WEAVE | Đ | T4 |
| GE A6, CL B24 | Khớp đồng thời hai kênh lệch thang ($a_y\approx0{,}79\,v\gamma$) làm chệch độ cứng; với kênh $\gamma$, tham số của luận văn khớp tốt hơn | Đ1P. Đúng: hai kênh lệch thang, và câu "tham số luận văn đoán cao $a_y$ 18 %" gần như chỉ là độ lệch thang đó (độ dốc của $\gamma$ là 0,99, còn $a_y/v\gamma$ là 0,77-0,82). Chưa được dữ liệu ủng hộ: "kênh $a_y$ kéo độ cứng xuống", vì lần khớp chỉ kênh $\gamma$ trước đây (`GolfB_channels.txt`, 27/11) còn cho độ cứng thấp hơn (51 000 và 50 000 N/rad). "Phi vật lý" là nói quá | T10, R6 |
| GE A6 ý 4 | Cảm biến $a_y$ lệch khoảng 20 % thì $T_{ref}$ của PID và MapPID cũng lệch theo | Đ | T14 |
| CL B2 | Hai cơ chế trợ lực thừa (tải nặng nhất, bù một phần) đặt cạnh nhau | Đ | T15 |
| CL B4 | "eliminates steady-state error" quá rộng | Đ | T15 |
| CL B8 | Valeo dưới 0,008 N·m nhưng bảng ghi 0,01 "converted by K" mà không có phép đổi | Đ | T15 (kiểm lại nguồn [20]) |
| CL B9 | Magic Formula ghép với vệt khí nén của mô hình chổi: đỉnh 6,3° so với 7,8° | Đ | T14, P7 |
| CL B10 | $c=0$ chỉ bỏ bước nhảy khỏi khâu D; P và I vẫn nhận bước nhảy 0,12-0,36 N·m của $T_{ref}$ | Đ | T9, T14 |
| CL B11 | $K_{aw}$ không xác định khi $T_d\to0$ | Đ1P: cận $T_d\ge20$ ms đã chặn | T15 |
| CL B12 | Số tham số chỉnh không bằng nhau | Đ | T14 |
| CL B13, GE B5 | $S$ dùng lọc bậc 1 nên tính cả phần lái hợp lệ | Đ | T9, P4 |
| CL B14, CL B25, GE B6.2 | Thử trễ 1 ms không phân biệt được gì; trễ đo được 2,1-2,8 ms (đỉnh 6 ms); (4.8) không ràng buộc $S$ | Đ | T11, R3 |
| CL B15, CL B16 | $T_d$, $\tau_f$ sát biên; vùng tìm có $T_i<10$ ms ngoài miền rời rạc hợp lệ | Đ | T14 |
| CL B17 | Bảng $T_{ref}$ lấy từ một bài hội nghị 4 trang | Đ1P: mục 2.5 đã bàn một phần | T14 |
| CL B18, GE B9 | Phụ lục trỏ tới kho riêng; hứa mốc thời gian chính xác nhưng không có; thiếu 11 mức của STEADY | Đ | T12, P6 |
| CL B19, GE A1 | Abstract "quieter in every case" | Đ1P (xem 2.1) | T1 |
| CL B20 | STEADY không thuần "steady": một lần bão hòa, ba mức ngoài dải | Đ | T8, P2 |
| CL B21, GE B8 | Gai lúc μ trở lại và việc MapPID kém PID trong WEAVE chưa được thử tách; ablation rẻ nhưng bị đẩy sang hướng phát triển | Đ | R1, R2 |
| CL B23 | Abstract trình bày phần kiểm chứng Golf mạnh hơn dữ liệu | Đ | T1, T10 |
| CL B26 | Giữ 9-26 % mẫu có $\gamma$ đúng bằng 0 | Đ (chỉ ảnh hưởng dải dưới 0,1 g) | T10 |
| GE B2 | Tổng quan mỏng (9 công trình, 30 tài liệu) | Đ1P: là nhận xét chủ quan; chỉ thêm tài liệu nào đã có PDF và đã đọc | T17 (tùy chọn) |
| GE B4 | Khâu lead vi phân đầu ra map, vốn nhảy khi $v_m$ đổi | Đ (ảnh hưởng nhỏ) | T14 |
| GE B6.3 | Đoạn đổi tốc độ của SLIP trái giả thiết tốc độ không đổi | Đ1P: $\dot v\beta\approx0{,}02$ m/s², nhỏ so với $a_y\approx2$ m/s² | T15 |
| GE B7 | Gọi PIL chưa chuẩn (vòng bất đồng bộ); thiếu baud, trình biên dịch, mức tối ưu | Đ | T11 |
| GE B10 | "Map never saturates" (4.8) so với 18 ngắt chạm giới hạn (Bảng 5.5) | Đ: hai câu đếm hai biến khác nhau | T13 |
| CL C1-C19, GE C1-C7 | Hình thức | Phần lớn Đ (trừ các ý ở 2.1) | Nhóm 4 |

## 3. Việc sửa

### Nhóm 1. Sửa lập luận và tuyên bố (văn bản và số có sẵn; bắt buộc trước khi nộp)

- **T1. Abstract, 1.8, 3.7, 4.9, 6.1.** Viết lại các câu nói quá:
  - So với Map: nêu rằng phần lớn khoảng cách đến từ việc bù ma sát cột lái và bù phần map bị cắt, còn phần do μ giảm thì nhỏ hơn.
  - So với PID: "lower assist-torque noise in all three test scenarios, by a small margin in SLIP, with the reverse order on CALIB"; độ bám hòa, tốt hơn và kém hơn ở ba ca tương ứng.
  - Golf: "the single-track structure fits after re-identifying cornering stiffness; the thesis parameter set over-predicts $a_y$ by about 18 %".
  - PIL: kết quả chỉ đúng với bàn thử và khoảng trễ đã đo.
  - Abstract vẫn là một đoạn, không thêm số mới ngoài số đã chốt (Q7).
- **T2. Định vị lại MapPID** (1.4, 1.5, 1.8, 3.5.1-3.5.3, 3.6, 6.1):
  - Trong luận văn này, bảng $T_{ref}$ không khớp với map đã cắt, nên nhánh PID cũng thêm trợ lực trên đường khô. Do đó cảm giác tĩnh của MapPID giống PID.
  - Các lợi ích còn lại của việc giữ Map: map gánh phần trợ lực nền, nên độ lợi PID nhỏ hơn ($K_p$ 2,08 so với 2,90); map có thể làm phương án dự phòng khi nhánh PID hay cảm biến $a_y$ hỏng, nhưng luận văn chưa thiết kế phần này.
  - Nêu cái giá phải trả: vùng chết mất tác dụng khi đi thẳng (độ lệch $T_s$ 0,13 so với 0,003 N·m); thời gian tính trên chip 14,5 so với 6,8 µs.
  - Bỏ hoặc sửa mọi câu "preserving the dry-road map/feel" cho đúng: map được giữ nguyên về phần mềm, cảm giác tĩnh thì không.
- **T3. Tách nguồn sai số của Map** (4.2.5, 4.7, có thể thêm một bảng nhỏ). Đưa vào các số $T_f=0$ của mục 2.2 (đã là lần chạy chính thức, mục 4.2.5 và 4.5 đã dùng một phần), kèm tỷ số 3,46, 2,32 và 3,38, và nêu việc PID, MapPID kém đi ở SLIP khi $T_f=0$. Phần do μ thì báo bằng các cửa sổ bậc thang (−1,5, −6,4, −13,9 %) và vũng nước.
- **T4. Sửa giải thích WEAVE** (4.6). Thay câu "dead zone combined with a steep map gain" bằng cơ chế ma sát đổi dấu khi vận tốc cột lái đảo chiều, dẫn số cửa sổ quanh tâm và đổi làn khi $T_f=0$. Thêm một câu: ở các đoạn chu kỳ ngắn, một phần sai lệch còn đến từ việc $T_{ref}$ tĩnh không có sớm pha (CL A6).
- **T5. Thời gian giữ** (4.2.5, 6.2). Báo kết quả `Map_hold_summary.txt`: thiết kế đã chọn đạt khoảng 5,9 % khi giữ từ 3 s trở lên. Vì vậy việc Map không đạt cổng gắn với thời gian giữ 2 s của CALIB và với $c$. Không đổi cổng hay chọn lại Map; chỉ nói rõ hệ quả của lựa chọn.
- **T6. Câu "$T_{ref}$ tự thích ứng"** (3.2.1, 3.5.2, 4.3). Sửa thành: khi lốp còn tuyến tính, $a_y$ gần như không đổi theo μ ở góc lái cố định, nên $T_{ref}$ không đổi và MapPID kéo vô-lăng về cảm giác đường khô ở cùng $a_y$. $T_{ref}$ chỉ giảm khi lốp gần bão hòa. Dẫn số $a_y$ và $T_{ref}$ trên bậc thang μ (P1). Câu "the wheel still lightens" sửa lại theo số đó.
- **T7. Ngưỡng dự trữ pha** (4.2.3, 4.2.5). Báo PM thực tế của ba thiết kế đã chọn (P5). Nói rõ: sàng lọc chung dùng 30°, riêng khâu bù của Map thiết kế ở 45° theo [2], nên Map bị ràng buộc chặt hơn. Thêm việc này vào giới hạn.
- **T8. Trần $T_{a,max}$** (3.2.3, 4.4, 4.8, 6.2):
  - Giải thích vì sao trần ở 20-25 km/h thấp hơn ở 100 km/h: giới hạn góc nhỏ 10° của mô hình chặn $a_{y,max}$ ở tốc độ thấp. Đây là hệ quả của cách đặt trần, không phải đặc tính của động cơ thật.
  - Báo $E_{RMS}$ khi bỏ đoạn bão hòa, và tách các mức trong dải và ngoài dải của STEADY (P2).
- **T9. Chỉ tiêu ồn** (4.2.2, 4.3, 4.7). Nói rõ $S$ gồm cả phần lái hợp lệ (19,6 % ở 1 Hz, 28,7 % ở 1,5 Hz). Báo thêm RMS gợn của $T_s$ (P3), là thứ người lái cảm nhận. Nếu không tìm được nguồn cho ngưỡng cảm nhận rung vô-lăng thì ghi rõ là chưa có ngưỡng tuyệt đối. Nêu nguồn ồn từ bước lượng tử của $T_{ref}$ đi qua P và I (CL B10).
- **T10. Phần Golf** (5.1.2, 5.1.4, 5.1.5, 5.3). Nêu rằng khớp đồng thời hai kênh lệch thang 0,77-0,82 có thể làm chệch độ cứng; tham số của luận văn khớp kênh $\gamma$ tốt hơn; kết luận "tham số luận văn không mô tả xe này" phụ thuộc vào việc tin kênh nào. Tách riêng hoặc ghi chú nhóm mẫu $\gamma=0$ ở dải dưới 0,1 g (CL B26). Nếu chạy R6 thì báo cả hai kết quả.
- **T11. Phần PIL** (5.2.1, 5.2.2, 5.2.4, 5.3):
  - Gọi cấu hình là "real-time processor-in-the-loop with asynchronous serial link" và nói khác PIL khóa bước (lockstep).
  - Thêm baud, cỡ gói, trình biên dịch, mức tối ưu và FPU (lấy từ `PIL/docs/` và cấu hình CubeIDE).
  - Giải thích hai số 882 009 bước và 900 831 ngắt; giải thích vì sao tải CPU lớn hơn thời gian tính (gồm cả phần gửi UART).
  - Nêu trễ thử ở mục 4.2.3 (1 ms) nhỏ hơn trễ đo được (2,1-2,8 ms).
  - Câu "does not change the comparisons" sửa thành "on this bench".
- **T12. Phụ lục:**
  - Tạo bảng 68 cửa sổ CALIB, hoặc sửa câu ở 4.2.1 ("exact timestamps appear in Appendix A"), và thêm bảng 11 mức của STEADY (P6).
  - Viết lại B.1 và B.2 ở mức thuật toán và tham số, theo Q3; bỏ các chi tiết nội bộ (tên file theo đánh số chương cũ, `NoiDay.md`, `cum23`).
  - Thêm phương trình sai phân của khâu I, bộ lọc D, khâu chống bão hòa và cặp Tustin (GE B6.1).
- **T13. Câu "Map never saturates"** (4.8). Ghi rõ biến được đếm ($|T_a|\ge0{,}98\,T_{a,max}$ sau động cơ) và phân biệt với số ngắt chạm giới hạn của lệnh ở Bảng 5.5.
- **T14. Bổ sung giới hạn và hướng phát triển (6.2, 6.3)**, mỗi ý một câu, không lặp số đã có:
  - buông tay, cầm hờ, tự đánh lái và phát hiện buông tay (GE A3);
  - dao động "hunting" khi có ma sát Coulomb thật (CL A3);
  - lệch thang cảm biến $a_y$ (GE A6);
  - $T_{ref}$ tĩnh không sớm pha (CL A6);
  - ồn lượng tử của $T_{ref}$ qua P và I (CL B10);
  - khâu lead vi phân bước của $v_m$ (GE B4);
  - lệch giữa Magic Formula và vệt khí nén (CL B9);
  - $T_d$, $\tau_f$ sát biên và vùng tìm có $T_i<10$ ms (CL B15, B16);
  - số tham số chỉnh không bằng nhau (CL B12);
  - tính đại diện của bảng [13] (CL B17);
  - hệ quả của góc vô-lăng cho trước (CL B5).
- **T15. Sửa câu nhỏ.** "eliminates" thành "can remove" (1.4); tách hai cơ chế trợ lực thừa (1.2); phép đổi độ phân giải Valeo, đọc lại nguồn [20] trước khi viết (3.1.3); cận $T_d\ge20$ ms giữ $K_{aw}$ hữu hạn (3.4.2); câu $\dot v\beta$ nhỏ trong SLIP (4.3).
- **T16. Hình** (dựng lại bằng `tools/make_fig_*`):
  - Hình 3.2, 3.5, 3.6: thêm $H_v$, nối $v_m$ từ plant, cho khâu giới hạn nhận $v_m$; tùy chọn vẽ đường chống bão hòa.
  - Hình 3.1: ký hiệu vectơ $[\cdot,\cdot]^T$, gắn nhãn $T_s$ ở mũi tên ra.
  - Hình 4.2, 4.3, 4.5: chú giải đúng màu từng khung, phóng to chữ.
  - Hình 3.4, 5.5: bỏ tiêu đề MATLAB trong khung; trục Hình 3.4 bắt đầu từ 0 hoặc sửa câu "whole range".
  - Hình 5.2, 5.4: nhãn $T_{s,m}$, $v_m$, $a_{y,m}$, $T_{a,lim}$.
  - Hình 2.1: xem lại nhãn $n_{st}$.
- **T17 (tùy chọn). Tổng quan.** Chỉ thêm tài liệu đã có PDF trong `References/` và đã đọc. Không thêm theo trí nhớ.

### Nhóm 2. Hậu xử lý dữ liệu đã có (không mô phỏng mới)

- **P1.** $a_y$, $T_{ref}$ và $T_s$ trung bình trên từng bậc μ của SLIP: lấy từ file tín hiệu danh định của các bộ (tìm trong `Result/Controllers/*/Cases/` hoặc `Result/Compare/`). Phục vụ T6.
- **P2.** $E_{RMS}$ bỏ khoảng bão hòa cộng 1 s; tách các mức trong và ngoài dải 0,1-0,3 g của STEADY. Phục vụ T8.
- **P3.** RMS gợn của $T_s$ (phần dư qua lọc cao 5 Hz) cho ba bộ và ba ca. Phục vụ T9.
- **P4.** $S$ tính lại bằng bộ lọc bậc cao hơn, chỉ để báo cáo, không đổi điểm đã chọn. Phục vụ T9.
- **P5.** PM và GM thực tế của ba thiết kế đã chọn, lấy từ file sàng lọc trong `Result/Controllers/*/Calib_v2/`. Phục vụ T7.
- **P6.** Bảng cửa sổ CALIB và bảng các mức STEADY sinh từ `make_cases`. Phục vụ T12.
- **P7 (tùy chọn).** Hình $T_r(\alpha)$ ở vài giá trị μ. Phục vụ T14.

Mọi bảng mới đều sinh từ csv bằng script, không gõ tay.

### Nhóm 3. Chạy thêm (chỉ báo cáo, không chọn lại tham số; cần người dùng chốt, Q1)

Theo quy tắc của repo: viết kế hoạch chạy (code, seed, chỉ tiêu) TRƯỚC khi chạy, và không lấy lần chạy cũ làm căn cứ. Kế hoạch chi tiết: `KeHoach_ChayThem_PhanBien_eng.md` (cùng thư mục, lập 10/12/2026).

- **R1.** Thử tách nhánh map: chạy WEAVE 5 seed với PID mang tham số của MapPID ($M=0$). Tách phần do tham số với phần do tương tác giữa map và PID (CL 6.3, GE B8).
- **R2.** Ghi $u_I$, $u_{map}$, $u_{PID}$ của MapPID trong SLIP (seed 99999) để kiểm cơ chế gai lúc μ trở lại (CL B21).
- **R3.** Trễ 2, 3 và 6 ms trên CALIB (seed 99990) cho ba thiết kế đã chọn; báo $\rho$ và $S$ (CL B14, B25, GE B6.2).
- **R4.** Độ nhạy theo $c$ (ví dụ 300 và 1000 s/rad) cho Map trên CALIB: chỉ báo $e_{rel}$ và $R$ của thiết kế đã chọn (CL A3). Cần kiểm solver khi $c$ lớn.
- **R5.** Trần $T_{a,max}$ nới rộng (ví dụ 40 N·m) trên STEADY và SLIP, 5 seed, ba bộ. Kiểm xem thứ hạng có giữ không (GE A4, CL B7).
- **R6.** Nhận dạng Golf chỉ với kênh $\gamma$, hoặc thêm hệ số thang của $a_y$ làm ẩn; dùng các script có sẵn trong `Model/validation/RealData/script` (GE A6, CL B24).

### Nhóm 4. Hình thức (C)

- Bìa: điền ngành và mã ngành; Lời cam đoan: điền ngày; Lý lịch: điền thông tin (Q4).
- Trang trắng viii; tên Chương 5 thống nhất giữa 1.9 và đầu chương (cân nhắc bỏ chữ "Experimental", CL C15).
- Danh mục ký hiệu: tách ký hiệu $c$ (trọng số đặt và hệ số tanh); thêm $e_c$, $t_p$, $t_0$, $e_{eff}$, $F_{zf}$, $F_{zr}$, $B$, $C$, $D$, $E$, $\tau_m$, $f_m$, $l_f$, $l_r$; thay chữ "as the original quantity" bằng đơn vị; ghi rõ các nghĩa của $\Delta$; thống nhất $T_{a,ref}$ và $T_{a,lim}$.
- Danh mục viết tắt: thêm PI, PI-D, LQG, CPU, NHTSA; giữ hay bỏ RL theo Q6.
- Bảng 4.5: thống nhất số chữ số thập phân (khớp Bảng 4.7). Bảng 5.5: nới cột để tiêu đề không ngắt giữa từ. Bảng 5.6: thêm cột "MIL with delay". Bảng 5.2: chú thích vì sao μ = 1.
- Tham chiếu: (3.23) thành (3.22) ở B.3; "It" thành "$T_t$" ở 2.7.2; bỏ trích dẫn [19] cho tính duy nhất của nghiệm ở 3.3.4 (thay bằng lý luận một dòng); "cannot be removed" thành "cannot be fully removed" (3.3.4); "Kim and Song (2002)" ghi rõ "as reviewed in [7]".
- Chương 2: các khâu theo $s$ ((2.3), (2.18)) với Chương 3 theo thời gian: thống nhất, hoặc thêm một câu nói lý do.
- Tài liệu:
  - [30]: đổi sang bản in MIT Press 2018 nếu PDF trong `References/` là bản đó và số trang khớp.
  - [6]: thêm ngày truy cập.
  - [21]: bỏ chữ "(copy of the datasheet...)", tìm đường dẫn của Bosch nếu có.
  - [22], [28]: giữ, trừ khi có nguồn gốc đã đọc.
  - Danh mục công bố: ghi đúng trạng thái bài, viết tên tạp chí bằng tiếng Anh (Q5).
- Công cụ dựng (`tools/txt2docx.py` hoặc `build_thesis.py`): khoảng trắng không ngắt trước "%", và gạch nối không ngắt trong số âm khi xuất docx. Không đổi file txt, vì quy tắc chữ dùng gạch ASCII. Đường dẫn và tên hàm ở Phụ lục B dùng phông đơn cách.

## 4. Câu hỏi cần người dùng chốt

- **Q1. Phạm vi.** Chỉ làm nhóm 1, 2 và 4 (kịp hạn nộp 11/12), hay làm thêm một phần nhóm 3 (R1-R6, dời về hạn 14/12)? Đề xuất: R1 và R2 (rẻ, trả lời hai câu hỏi mà luận văn tự để ngỏ), còn lại để vào giới hạn.
- **Q2. Bản Việt.** Có đưa các sửa nội dung sang `viet/` cùng lúc không, và khung nào làm?
- **Q3. Phụ lục B.** Công bố đường dẫn mã, ghi "cung cấp khi có yêu cầu", hay viết lại ở mức thuật toán?
- **Q4. Thông tin cá nhân.** Ngành, mã ngành, ngày ký cam đoan, lý lịch.
- **Q5. Bài báo JSTT.** Trạng thái hiện tại (đã nộp chưa, có mã bài chưa)? Nếu chưa nộp thì giữ hay bỏ mục công bố?
- **Q6.** Giữ hay bỏ câu về học tăng cường (RL) ở 6.3 và dòng RL trong danh mục viết tắt?
- **Q7.** Có đưa các số khi $T_f=0$ (tỷ số 3,46, 2,32 và 3,38) vào Abstract không, hay chỉ để ở Chương 4 và 6?

## 5. Thứ tự đề xuất

1. Chốt Q1-Q7.
2. Nhóm 2 (P1-P6): sinh số và bảng từ dữ liệu có sẵn.
3. Nhóm 1 theo thứ tự chương 3 → 4 → 5 → 6 → 1 → Abstract (số chảy từ trong ra ngoài), rồi T12-T16.
4. Nhóm 3, nếu được chốt: viết kế hoạch chạy, chạy, rồi đưa vào T3, T4, T8, T10.
5. Nhóm 4, dựng lại `luanvan_eng`, kiểm PDF (trang, bảng, hình, tham chiếu chéo), chạy humanizer trên các đoạn đã viết lại.
6. Ghi nhật ký, commit khi được bảo.
