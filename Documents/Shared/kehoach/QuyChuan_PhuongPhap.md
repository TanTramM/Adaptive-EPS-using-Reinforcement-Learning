# Quy chuẩn thiết kế, đánh giá và phương pháp tìm tham số

Gộp 2026-11-29 từ `QuyChuan.txt` (BẮT BUỘC khi thiết kế hoặc chỉnh bộ điều khiển) và `PhuongPhap_TimThamSo.txt`; nội dung giữ nguyên văn. Ghi chú cũ nói "QuyChuan mục x" là Phần A, "PhuongPhap_TimThamSo mục x" là Phần B. Nếu hai phần mâu thuẫn thì Phần A ưu tiên.

## Phần A. Quy chuẩn

```text
==============================================================================================================================================================================================
QUY CHUẨN THIẾT KẾ VÀ ĐÁNH GIÁ CHUNG CHO MỌI BỘ ĐIỀU KHIỂN (Map, PI, PID, SMC, RL) - phiên bản 6, 2026-10-17 (CALIB v2 thay CALIB v1; R là trung bình nhân ba nhóm; trước đó v5: 6.2 J = R x S cộng ràng buộc dải lái)
==============================================================================================================================================================================================
Văn bản này là quy chuẩn bắt buộc: MỖI LẦN thiết kế hoặc chỉnh một bộ điều khiển (Map, PI, PID, SMC là điều khiển trượt, RL là học tăng cường) đều phải tuân theo, kể cả khi làm ở khung chat
khác. Mục đích: kết quả so sánh giữa các bộ không phụ thuộc vào việc người làm chọn ngưỡng nào, đo bằng cách nào, hay chỉnh công sức nhiều ít khác nhau. Nguyên nhân ra đời: quy tắc cũ chỉ
ghi con số (sai số xác lập <= 3 %) mà không ghi CÁCH ĐO, nên khung PI/PID đo bằng mô phỏng ở cửa sổ cua 0.35 g còn khung Map dùng định nghĩa giải tích trên dải 0.1-0.3 g; hai định nghĩa khác
nhau cho kết quả không so được.
Cách dùng: đọc trước khi bắt đầu thiết kế; ghi vào file kế hoạch của bộ điều khiển (Documents/Notes/Controllers/DieuKhien_<Ctrl>.txt) mọi lựa chọn mà quy chuẩn để mở, TRƯỚC khi chạy mô phỏng
chọn tham số; báo ngay nếu phát hiện cần sai khác. Nếu quy chuẩn này mâu thuẫn với mục "Quy tắc chọn tham số và so sánh" của Tracking/CLAUDE.md thì quy chuẩn này ưu tiên (mục đó là bản tóm
tắt). Mục nào đề xuất nhưng chưa chốt số được đánh dấu [CẦN CHỐT] và phải được người dùng chốt trước khi dùng cho bộ điều khiển đầu tiên.
Quy ước từ viết tắt dùng trong văn bản: PRSM = Plant (đối tượng, mô hình xe và cột lái), Reference (giá trị đặt mô-men tay lái), Sensors (cảm biến), Actuator (motor trợ lực): mọi phần của
vòng kín trừ bộ điều khiển. CALIB = ca thử dùng để chọn tham số. DRY, SLIP, WEAVE = ba ca thử chuẩn dùng để chấm điểm; EDGE = ca thứ tư chỉ báo cáo cho vùng cực trên 0.3 g (CALIB v2 không có cửa sổ trong vùng này). RMS = căn bậc hai của trung bình bình phương. PM, GM = độ dự trữ pha và độ dự trữ biên (mức an toàn ổn định). ESC = hệ thống cân bằng điện tử cung cấp a_y và v
qua mạng CAN.
==============================================================================================================================================================================================
PHẦN 1 - NGUYÊN TẮC
==============================================================================================================================================================================================
1.1. Chốt trước, ghi lại: mọi cổng, ngưỡng, lưới tham số, quy tắc chọn được viết ra TRƯỚC khi chạy mô phỏng chọn tham số. Sau khi đã thấy kết quả mà buộc phải đổi thì ghi trung thực lý do,
thời điểm, và báo độ nhạy của kết luận với thay đổi đó cho mọi bộ.
1.2. Một chỉ tiêu, một hàm: mỗi chỉ tiêu ở Phần 4 chỉ được tính bằng MỘT hàm trong Model/Sim/script (hoặc Model/common) dùng chung cho mọi bộ điều khiển; không bộ nào được tự định nghĩa lại.
Mọi chỉ tiêu tính trên tín hiệu THẬT của mô hình (T_s, e_T, T_a thật), không phải tín hiệu bộ điều khiển đo qua cảm biến.
1.3. Tách ca thiết kế và ca chấm điểm: chọn tham số chỉ trên ca CALIB (và, riêng với RL, trên tập kịch bản huấn luyện riêng, mục 3.3); DRY, SLIP, WEAVE chỉ để chấm điểm, không bao giờ được dùng
để chỉnh.
1.4. Công bằng nghĩa là cùng luật chơi, không phải cùng cấu trúc: mỗi bộ ở dạng tốt nhất hợp lý của nó, được chỉnh bằng cùng cổng, cùng ca, cùng cách chọn, cùng độ mịn lưới (hoặc cùng ngân
sách thử). Khác biệt cấu trúc (tín hiệu đọc, có khâu tích phân hay không, số tham số) là thứ đem ra so, không phải thiên lệch cần xóa; phải được ghi trong bảng ở mục 7.2.
1.5. Không thêm phần ngoài lõi cho bộ nào (mục 2.4). Thứ gì một bộ được thêm thì bộ khác cũng được thêm, hoặc không bộ nào có.
==============================================================================================================================================================================================
PHẦN 2 - MÔI TRƯỜNG VÀ GIAO DIỆN
==============================================================================================================================================================================================
2.1. Cùng PRSM cho mọi bộ: model PRSM không bộ điều khiển nào được sửa. Chu kỳ điều khiển 1 ms cho mọi bộ; bộ nào cần chu kỳ khác (ví dụ RL chạy chậm hơn) phải giải thích và báo kèm.
2.2. Tín hiệu được đọc (đã qua khối Sensors có lượng tử, chu kỳ cập nhật, nhiễu khi có seed): T_s, theta1 (góc vô-lăng), theta2_dot (tốc độ cột lái), v, gamma (tốc độ quay thân xe), a_y.
Không được đọc hệ số bám mu, beta, T_d (mô-men tay người), hay bất kỳ trạng thái nội của mô hình. Bộ điều khiển tự tính e_T = T_s - T_d,ref nếu cần (khối Reference dùng chung). Ngoài ra bộ
điều khiển được đọc hai tín hiệu của môi trường: T_a_lim (lệnh sau khi chặn, từ Actuator) và T_a_max (giới hạn trợ lực T_a,max(v) của vận tốc đo, từ AssistLimit); đây là thông số cài đặt mà
ECU biết, không phải trạng thái của mô hình, và mọi bộ được đọc như nhau.
2.3. Giới hạn T_a,max(v) nằm ở khối AssistLimit (Model/PRSM/AssistLimit): MỘT bảng duy nhất, đã gồm dự phòng F = T_f = 2.0 N.m (ma sát khô Coulomb của cột lái, params.json): T_a,max = nhu
cầu lớn nhất + F, sau Slotine và Li [12] mục 7.1.3 (7.14)-(7.15) k = F + eta với F là cận của sai số mô hình, mục 7.5 liệt kê ma sát trong các nguồn bất định; gain margin beta = 1 vì khối
Actuator coi độ lợi motor bằng 1; eta thuộc thiết kế bộ điều khiển nên không cộng vào kích thước motor; Nguyen et al. [13] phương trình (14) đòi khả năng motor không nhỏ hơn nhu cầu. F = T_f
là lựa chọn của tác giả (người dùng chốt 2026-10-09); độ nhạy báo ở F = 1 và 3 N.m. Phép chặn và trễ motor 100 Hz nằm ở khối Actuator, nhận T_a_max làm đầu vào. Bộ điều khiển KHÔNG tự chặn
T_a, không mô hình motor và không giữ bản sao riêng của bảng T_a,max; khối Actuator trả T_a_lim để dùng cho chống bão hòa; bộ nào cần giá trị giới hạn (SMC đặt độ lợi, RL chuẩn hóa hành
động) khai báo cổng vào tên T_a_max, build_closed_loop nối theo tên.
2.4. Phần lõi được phép của từng loại (mọi thứ ngoài bảng này là phần ngoài lõi và bị CẤM cho mọi bộ):
- Map: bảng trợ lực tra theo T_s và v, vùng chết, giới hạn độ dốc K_max, rồi khâu bù lead-lag gồm khâu lead (sớm pha) nối tiếp khâu lag (hạ độ lợi tần số cao); độ lợi DC của cả hai bằng 1
  nên không đổi sai số xác lập (nguồn [1] mục III.A phương trình (16) và III.D; thêm khâu lag ngày 2026-10-11).
- PI, PID: khâu tỷ lệ, tích phân, vi phân có bộ lọc bậc 1 hằng số Tf (vi phân lấy trên T_s đo), chống bão hòa tích phân tính ngược, tối đa lập lịch theo v.
- MapPID (bộ thứ năm, người dùng chốt 2026-10-13): HỢP của lõi Map và lõi PID, hai nhánh song song cùng đọc tín hiệu đo, lệnh T_a = u_map + u_PID; khâu lead-lag chỉ nằm trên nhánh Map (áp lên PID
  là phần ngoài lõi); chống bão hòa tính ngược trên TỔNG lệnh với Kaw = Ki / (Kp + K) (trùng luật Ki / Kp của PID khi K = 0, xác định cả khi Kp = 0); mỗi nhánh giữ đúng giới hạn lõi của bộ gốc,
  không thêm phần nào khác.
- SMC: mặt trượt, luật chuyển, khâu tích phân, đạo hàm T_s đo qua lọc bậc 1 (giống PID, người dùng chốt 2026-10-09, lý do ở DieuKhien_SMC.txt mục A3).
- RL: lịch sử quan sát (số bước n_hist), chuẩn hóa quan sát, co giãn và làm mượt hành động. Hàm thưởng chỉ dùng khi huấn luyện; khi chấm điểm agent chạy tất định (không nhiễu khám phá).
2.5. Cấm cho mọi bộ: lọc đo T_s đặt trước bộ điều khiển, bộ lọc chặn (notch), feedforward theo góc hoặc tốc độ vô-lăng, đọc mu hoặc mô hình plant để bù. (Người dùng chốt 2026-10-08: quá phức
tạp.) Bộ lọc nằm BÊN TRONG một khâu của lõi (bộ lọc của khâu D, cực p của khâu lead, lọc ước lượng đạo hàm của SMC) là một phần của khâu đó, được phép.
==============================================================================================================================================================================================
PHẦN 3 - CA THỬ VÀ SEED
==============================================================================================================================================================================================
3.1. Ca thiết kế CALIB v2 (Model/Sim/script/make_cases.m, make_cases('CALIB'); người dùng chốt 2026-10-17, thay ca 117 s ba khối 20, 60, 100 km/h, từ nay gọi CALIB v1), CHUNG cho mọi bộ, 140
s, MỘT ca liền: tốc độ tăng 20, 30, ..., 100 km/h (chín khối, bước đều 10 km/h; đổi tốc độ ngay trong đoạn thẳng nối hoặc trong lúc lái sin), đường khô mu 0.8 trừ một bậc mu ở khối 60 km/h.
Mỗi đoạn lộ một cơ chế của bộ điều khiển (lý do từng đoạn: Tracking/historychat_testcase.md Lượt 6-10). (A) Bậc thang giữ cua MỘT chiều đi lên, mức a_y 0.1, 0.2, 0.3 g (20 km/h chỉ 0.10 và
0.18 g vì Plant chỉ tới khoảng 0.2 g); mỗi mức 3 s: dốc 1 s, lắng 1 s, cửa sổ 1 s. Cửa sổ static_* là 1 s cuối (sai số xác lập: vào cổng e_rel và nhóm static); cửa sổ trans_* là đoạn dốc
cộng 1 s đầu (quá độ: nhóm dyn). Đây là phép thử bậc góc vô-lăng chuẩn của tài liệu EPS (mô-men xác lập sau một bậc góc, ví dụ Multi-Map WEVJ 2023, Fan SAE 2014-01-0083); kích thích thật là
GÓC vô-lăng vòng hở và tốc độ, a_y chỉ là nhãn để chọn góc (bảng góc xác lập), bộ điều khiển không thấy a_y mục tiêu. (B) Từ 40 km/h trở lên, ngay sau mức cao nhất: sin qua 0 bắt đầu từ đỉnh
(cos, liên tục với mức giữ, không về 0), 0.5 Hz 1.25 chu kỳ biên bằng mức cao nhất (0.3 g), kết thúc ở điểm qua 0, rồi sin 1 Hz 3.5 chu kỳ biên 0.15 g (cùng tốc độ đổi a_y đỉnh 0.94 g/s),
kết thúc ở 0. Tốc độ tăng 10 km/h TRONG 6 s sin (0.46 m/s^2 trung bình) nên sin làm luôn đoạn đổi tốc độ; nhãn v là tốc độ lúc bắt đầu sin. Cửa sổ sine_v<v>_f0p5 là chu kỳ đầu (2 s),
sine_v<v>_f1 là ba chu kỳ (3 s); nhóm dyn. Sin qua 0 là chỗ duy nhất đo vùng chết quanh 0 và việc đổi dấu của trợ lực; 1 Hz có tiền lệ ở Nguyen 2025 kịch bản 3. Dưới 40 km/h KHÔNG có sin:
người lái vòng hở cần 80-144 độ vô-lăng, T_s bị mô-men quán tính cột lái chi phối và e_T bằng 170-560 % T_d,ref với MỌI bộ (đo 2026-10-17 trên PIDOpt, MapPIDOpt, MapOpt), sin ở đó không nói
gì về bộ điều khiển và chỉ làm nhóm dyn mất độ nhạy tham số; sau mức giữ cao nhất a_y về 0 trong 1 s và tốc độ đổi trong 3 s đi thẳng. (C) Bậc mu ở 60 km/h, trong mức 0.3 g (mức sâu nhất mà
người lái vòng hở theo được, dùng 86 % độ bám): mu 0.8 -> 0.35 trong 6 s -> 0.8, giữ thêm 4 s; hai cửa sổ mu_drop và mu_rise là 2 s sau mỗi bậc (đo đáp ứng, không phải xác lập). Map một mình
(không phản hồi) mất khoảng 7 % T_d,ref ở đó (đo); mu 0.35 không có trong DRY, SLIP, WEAVE. Có 68 cửa sổ: 26 static, 26 trans, 14 sine, 2 mu; 2 s đầu không chấm, đuôi 2 s đi thẳng; mọi mốc
cửa sổ là số nguyên giây. Bỏ so với CALIB v1: cửa sổ 0.4 g (ext_*; vùng cực thuộc ca EDGE), chỉnh lái nhỏ (small_*), sin quanh mức không qua 0, bậc đi xuống và đổi chiều, ramp-steer (tương
đương sin tần số thấp). Ca CALIB không đổi nếu không có lý do ghi rõ cho mọi bộ.
3.2. Ca chấm điểm DRY, SLIP, WEAVE (người dùng chốt 2026-10-10, thay sáu ca TC1-TC6 cũ; ba ca mới chỉ ghép lại các đoạn của sáu ca cũ, cùng tốc độ, mức a_y và mu, không thêm tình huống mới;
định nghĩa trong make_cases.m và Documents/Thesis/cases.txt). Mỗi ca trả lời MỘT câu hỏi. DRY (mu = 0.8 không đổi, 129 s): đường khô, ba bậc a_y 0.1-0.3 g ở 20, 40, 60, 80, 100 km/h; hỏi sai
số tĩnh có gần không không; chỉ tiêu chính max |e_rel| theo mục 4.4 (cũ TC1). SLIP (63 s): mu đổi khi đang cua, ba cảnh nối nhau bằng đoạn đi thẳng (đổi tốc độ 0.2 s cho mỗi km/h, tối thiểu 4
s, để gia tốc dọc không quá 2.2 m/s2), theo thứ tự pud (80 km/h, đổi làn 0.2 g, vũng nước 0.4 s), up (60 km/h, 0.15 g, mu 0.3 -> 0.8), down (100 km/h, 0.3 g, mu 0.8 -> 0.3; bản đầu 0.35 g, đổi
2026-10-11 để ca nằm trong vùng thường), trong đó down vẫn ĐẶT CUỐI (ở 0.35 g xe trượt mà người lái vòng hở không thoát được, cảnh sau nó nổ số; ở 0.3 g xe còn ổn định nhưng thứ tự giữ
nguyên); hỏi trợ lực có còn đúng khi độ bám đổi không; chỉ tiêu chính là chỉ tiêu trợ lực thừa của mục 4.5 (cũ TC4, TC6, TC3). WEAVE (61 s): lái liên tục, mu không đổi trong từng cảnh: slal
(50 km/h, mu 0.8, sin 0.15 g 0.25 Hz), lane (80 km/h, mu 0.3, một chu kỳ 0.1 g), ice (100 km/h, mu 0.2, sin 0.15 g 0.3 Hz); hỏi có bám khi đang đánh lái và có êm không; chỉ tiêu chính RMS e_T
trong cửa sổ, kèm S, TV và trợ lực ngược (cũ TC5 và các đoạn lái của TC2). Hành trình hỗn hợp 150 s (cũ TC2) bỏ khỏi phần chấm điểm vì chồng chéo với ba ca kia. EDGE (87 s, thêm 2026-10-11,
CHỈ BÁO CÁO, không là cổng và không vào điểm): vùng cực trên 0.3 g, đường khô mu 0.8, ba cảnh giữ cua 0.35 g rồi 0.4 g ở 40, 60, 100 km/h (mỗi bậc 5 s, cửa sổ 1 s cuối, đổi chiều trái-phải-trái)
và một cảnh lái sin 60 km/h nền 0.2 g biên 0.2 g (0 đến 0.4 g) 0.25 Hz ba chu kỳ; chỉ tiêu mục 4.10. Báo cáo theo từng ca, không cộng gộp điểm giữa các ca. Lý do đổi: sáu ca chồng chéo và khó
đọc; chưa ca nào được công bố ra ngoài.
RAMP (308.6 s, thêm 2026-10-11, CHỈ BÁO CÁO, không là cổng, không vào điểm và KHÔNG đổi CALIB): đổi tốc độ khi xe đang cua trên đường khô mu 0.8, như phanh hoặc tăng ga trong khúc cua. Ba cảnh
nối nhau bằng đoạn đi thẳng, giữ a_y ở lo 0.15 g, mid 0.225 g, hi 0.275 g (trái, phải, trái): từ 100 km/h giữ a_y 4 s, rồi tốc độ giảm xuống v_min và tăng lại 100 km/h với gia tốc dọc trung
bình 0.5 m/s2 (đỉnh 0.79 m/s2 vì đường cong (1 - cos)). v_min là tốc độ thấp nhất mà mức a_y còn dưới 98 % giới hạn Plant (plant_limits.json, mu 0.8), làm tròn lên 0.5 km/h: 20, 21.5 và 24
km/h. Hỏi: khi tốc độ đổi, sai số mô-men có còn nhỏ và như nhau ở hai chiều không (không có trễ do ma sát khô của cột lái). Cửa sổ <cảnh>_dn và <cảnh>_up là cả đoạn giảm và đoạn tăng; báo
e_rel có dấu từng cửa sổ, RMS e_T, S, TV như EDGE. Lý do thêm: CALIB chỉ có ba tốc độ nên không thấy vùng 25-45 km/h, 0.25-0.3 g, nơi bản đồ trợ lực cần độ dốc vượt K_max (khung Map thấy Map K
6 lệch +13 % ở DRY v40a0p3r); sửa riêng CALIB cho vùng đó bị coi là chỉnh cho riêng Map, và nếu sửa thì phải quét đều mỗi bước 10 km/h, nên người dùng chốt giữ CALIB, ghi đây là hạn chế đã
biết, và để RAMP lộ hiện tượng này như một ca chấm báo cáo áp cho mọi bộ như nhau. Mọi bộ đều chọn tham số trên CALIB theo cùng quy tắc nên RAMP không thiên vị bộ nào. Tên gọi tắt cả bộ ca:
DREWS = DRY, RAMP, SLIP, EDGE, WEAVE.
3.2A. Bộ ca chấm DREWS v2 (chốt 2026-10-22, khung TESTCASE dựng theo Documents/Shared/KeHoach_DREWS_v2.txt; thay bộ năm ca DRY, RAMP, SLIP, WEAVE, EDGE của mục 3.2, từ nay gọi là DREWS v1; v1 giữ
trong make_cases('DREWS_V1') và thư mục kết quả Cases/, để tái lập kết quả cũ). Lý do thay: bộ v1 có sáu điểm yếu. (1) DRY dùng đúng tốc độ (20-100 km/h) và mức giữ cua (0.1, 0.2, 0.3 g) của CALIB
v2, nên chọn tham số và chấm điểm trên cùng điều kiện; (2) SLIP (mu 0.8 xuống 0.3 ở 0.3 g, 100 km/h) gần trùng bước mu của CALIB (0.8 xuống 0.35 ở 0.3 g, 60 km/h); (3) thời lượng lẻ và không đều
(DRY 129 s, RAMP 308.6 s, SLIP 63 s, WEAVE 61 s), nên trọng số ngầm không đều; (4) RAMP, EDGE ghi 'chỉ báo cáo' còn ba ca kia 'chấm điểm' mà không có lý do; (5) cửa sổ chấm thừa kế từ ca cũ, không
thiết kế cho từng câu hỏi; (6) chưa đo nặng tay, nhẹ tay theo thời gian, bão hòa và thời gian hồi phục.
Nguyên tắc v2: năm ca, tên giữ nguyên (DRY, RAMP, SLIP, EDGE, WEAVE), MỖI CA ĐÚNG 60,000 s (lưới 1 ms, 60001 mẫu; tổng 300 s), cả năm ca đều chấm, EDGE ghi rõ là ngoài vùng thiết kế (trên 0.3 g);
mỗi ca hỏi một câu gắn với một tình huống lái; tổ hợp (tốc độ, mức a_y, mu, tần số) nằm ngoài lưới CALIB v2 (riêng RAMP dùng 0.2 g, một mức của CALIB, nhưng với tốc độ đổi liên tục mà CALIB không
có; SLIP, EDGE, WEAVE dùng vài tốc độ trùng lưới CALIB như kế hoạch 1.3-1.5 đã chọn, nhưng khác mức a_y, mu hoặc tần số); kích thích là góc vô-lăng vòng hở theo bảng góc ổn định như CALIB (a_y chỉ
là nhãn của góc); không đánh lái sin dưới 40 km/h; đổi tốc độ 0.2 s cho mỗi km/h, tối thiểu 4 s; tải bám |a_y|/mu tối đa 0.75 ở cảnh có bước mu.
Bảng năm ca (a_y > 0 là rẽ trái; cửa sổ đặt tên theo Tracking/CLAUDE.md; seed chấm 99995-99999, cùng cho mọi bộ):
  DRY    60 s  mu 0.8. 2 s đi thẳng 25 km/h, rồi bốn khối 11 s ở 25, 45, 75, 95 km/h (đổi tốc độ 4, 6, 4 s giữa các khối). Mỗi khối: 0.15 g trái (vào 1 s, lắng 2 s, cửa sổ 1 s), về 0 trong 1.5 s,
         0.25 g phải (cùng cấu trúc), về 0 trong 1.5 s. Cửa sổ v25a0p15l, v25a0p25r, ..., v95a0p25r (8). Câu hỏi: sai số tĩnh ở tốc độ và mức không dùng để chọn tham số. Chỉ tiêu chính: max |e_rel|.
  RAMP   60 s  mu 0.8, giữ cua 0.2 g trái một chiều. 0-3 s đi thẳng 90 km/h; 3-4 s vào cua; 4-7 s giữ 90; 7-27 s giảm 90 xuống 40 km/h; 27-31 s giữ 40; 31-51 s tăng 40 lên 90; 51-58 s giữ 90; 58-60 s về 0.
         Cửa sổ mid_h1 [5,7], mid_dn [7,27], mid_h2 [28,31], mid_up [31,51], mid_h3 [53,58]. Câu hỏi: bám khi giá trị đặt đổi liên tục theo tốc độ (đỉnh gia tốc dọc 1.1 m/s2 của đường (1 - cos)).
  SLIP   60 s  ba cảnh (46 s) nối bằng đoạn đi thẳng (14 s). drop: 70 km/h, 0.2 g trái, mu 0.8 xuống 0.5 tại 6 s (tải bám 0.40); pud: 85 km/h, 0.15 g phải, vũng nước mu 0.2 trong 1 s tại 6 s rồi 0.8
         (tải bám 0.75); rise: 55 km/h, 0.2 g trái, mu 0.4 lên 0.8 tại 6 s (tải bám 0.50 trước bước). Cửa sổ <cảnh>_pre [5,6], <cảnh>_in [6,8] (sau bước), <cảnh>_rec [6,12] (hồi phục). Câu hỏi: nhẹ tay khi mu
         giảm, nặng tay và hồi phục khi mu tăng.
  EDGE   60 s  mu 0.8, ngoài vùng thiết kế. e50: 50 km/h 0.35 g trái 5 s rồi 0.38 g 5 s; e80: 80 km/h phải, cùng cấu trúc; e65: 65 km/h vào cua nhanh tới 0.35 g trong 0.5 s (từ 2.5 s), giữ 4 s. Cửa sổ
         v50a0p35l, v50a0p38l, v80a0p35r, v80a0p38r (1 s cuối mỗi bậc), v65in [2.5,4.5], v65a0p35l. Câu hỏi: hành vi gần giới hạn trợ lực, khi bão hòa.
  WEAVE  60 s  ba cảnh (48 s) + đoạn đi thẳng (12 s). ctr: 100 km/h, mu 0.8, lái quanh tâm 0.05 g, 0.2 Hz, 4 chu kỳ (20 s); dlc: 80 km/h, mu 0.8, đổi làn kép 0.25 g, 0.6 Hz, 2 chu kỳ; mu3: 60 km/h,
         mu 0.3, lượn 0.15 g, 0.75 Hz, 5 chu kỳ (6.67 s), tải bám 0.5. Cửa sổ ctr [3,22], dlc (đúng hai chu kỳ), mu3 (từ 0.5 s sau khi vào sin). Neo theo tinh thần ISO 13674-1 (lái quanh tâm) và ISO 3888
         (đổi làn kép); References/ chưa có văn bản ISO nên KHÔNG trích số của chuẩn.
Chỉ tiêu thêm (mục 2.2 của kế hoạch, run_cases.m, cột mới ở CUỐI bảng metrics, giữ nguyên các cột cũ; tính trên t >= 2 s từ T_s và T_d,ref thật; chỉ BÁO CÁO, không là cổng): MaxAbs_Ts_Nm = max
|T_s|; MaxOver_Nm = max(|T_s| - |T_d,ref|); Heavy_s = thời gian |T_s| > 1.1 |T_d,ref| (nặng tay); MinRatio = min |T_s|/|T_d,ref|; Light_s = thời gian |T_s| < 0.9 |T_d,ref| (nhẹ tay); RevPeak_Nm =
đỉnh T_a ngược dấu T_s (trợ lực ngược, cùng điều kiện |T_s| >= 0.5 N.m như Rev_pct); Sat_pct = % thời gian |T_a| >= 0.98 T_a,max; Recovery_s (cửa sổ có nhãn kết thúc _rec) = thời gian từ bước mu tới
khi |e_T| < 10 % |T_d,ref| và giữ liên tục 1 s (NaN = không đạt trong cửa sổ, không đặt số). Lựa chọn khi cài (ghi trước khi chốt): MinRatio, Heavy_s, Light_s chỉ tính ở mẫu có |T_d,ref| > 0.5 N.m
(dưới ngưỡng này tỉ số là nhiễu); MaxAbs_Ts_Nm và MaxOver_Nm tính trên mọi mẫu. Ngưỡng 10 % và 0.9 / 1.1 là ngưỡng người lái phân biệt được (cùng căn cứ với e_rel, Deborne 2014). Báo trung bình và
độ lệch năm seed theo từng ca, không gộp thành một điểm tổng có trọng số; so theo cặp, chênh dưới 5 % hoặc dưới độ lệch giữa các seed thì coi là ngang nhau (mục 6.4). Chặn trên mô-men tay do
AssistLimit dùng chung (|T_a| <= T_a,max) chỉ lập luận trong bài, không có cổng (nhật ký COMMON Lượt 207).
Kiểm khả thi trước khi chốt (Model/Sim/script/check_drews.m, chạy với PID chỉ để vòng kín chạy được; ghi ở Result/Compare/DREWS_v2_check/): thời lượng đúng 60.000 s cả năm ca; ở mọi cửa sổ giữ (DRY,
RAMP, SLIP, EDGE) trung bình a_y thực khác a_y đặt dưới 1 % (đo 0.0-0.9 %); đỉnh a_y thực trong cửa sổ có bước mu hay vào nhanh lệch tới +10.5 % (vũng nước, xe vọt khi mu thấp), +3.5 % (rise) và
dưới 1 % ở các cửa sổ còn lại; tải bám lớn nhất của a_y đặt: DRY 0.31, RAMP 0.25, SLIP 0.75 (vũng nước), EDGE 0.475, WEAVE 0.50, đều dưới 0.86; a_y lớn nhất Plant ở 25 km/h là 0.31 g nên DRY 0.25 g
dùng 81 % giới hạn Plant; góc vô-lăng lớn nhất 130 độ (DRY, 25 km/h, 0.25 g). TRUNG THỰC: ở hai cảnh sin nhanh, đỉnh a_y thực nhỏ hơn đỉnh đặt 11.7 % (dlc, 0.6 Hz) và 12.7 % (mu3, 0.75 Hz), vượt mức
10 % của kế hoạch 1.6; nguyên nhân là động học xe (người lái vòng hở dùng bảng góc ổn định, a_y thật bị trễ ở tần số này), giống nhau cho mọi bộ, không phải lỗi dựng; không bù biên độ để khỏi chỉnh
ca; a_y chỉ là nhãn của góc vô-lăng. Ở cảnh ctr biên độ 0.05 g đã cho T_d,ref đỉnh khoảng 1.7 N.m, lớn hơn vùng chết 0.3 N.m của Map nên cảnh này không đo riêng vùng chết.
Giữ v1: make_cases('DREWS_V1'), run_cases(ctrl, seed, 'V1') ghi vào Cases/; mặc định (không tham số hoặc 'V2') là DREWS v2, ghi vào Cases_v2/ (result_dir(ctrl, 'CasesV2')); run_cases bản v2 không
ghi vào Cases/. make_pair_comparisons, plot_compare_cases, make_paper_figures và reproduce_map gọi bản v1 tường minh. Kết quả DRY, SLIP, WEAVE, EDGE, RAMP v1 vẫn so được với nhau nhưng KHÔNG so được
với v2. Khóa ca: Documents/Shared/DREWS_v2_LOCKED.txt (ngày giờ, mã băm SHA-256 của make_cases.m và run_cases.m); sau khi chốt không sửa ca; lỗi dựng phát hiện sau đó thì dừng, ghi nhật ký, và nếu
sửa thì chạy lại cho cả ba bộ.
3.3. Seed: mỗi bộ chọn tham số trên CALIB bằng MỘT seed local đầu dải của mình (Map 00000, PI và PID 10000, SMC 20000, MapPID 30000, MapPIDLag 50000, RL dải huấn luyện riêng chưa gán); chạy DRY,
SLIP, WEAVE (và EDGE) riêng lẻ bằng cảm biến lý tưởng và seed local đó; khi so sánh nhiều bộ dùng seed chung 99999 (make_pair_comparisons) rồi xóa các file *_s99999.* do lệnh so sánh sinh ra trong
thư mục Cases của từng bộ. RL: tập kịch bản huấn luyện phải tách rời khỏi CALIB và DRY, SLIP, WEAVE (kịch bản, tốc độ, mu, nhiễu khác), seed huấn luyện khác seed chấm. Với các điểm chung kết của
mục 6.2 chạy thêm MỘT seed thứ hai cùng dải của bộ đó để ước độ lệch giữa seed; nếu chênh lệch R giữa hai seed lớn hơn 5 % thì nó thay ngưỡng hòa 5 % của mục 6.4.
==============================================================================================================================================================================================
PHẦN 4 - CHỈ TIÊU (mỗi chỉ tiêu một hàm; mô tả thủ tục đo)
==============================================================================================================================================================================================
Trạng thái cột "hàm": CÓ = đã có trong Model; CẦN VIẾT = quy chuẩn yêu cầu nhưng chưa có hàm.
4.1. R (độ bám, %): sai số tương đối của e_T = T_s - T_d,ref trên ba nhóm cửa sổ của CALIB v2: static (static_*, 26 cửa sổ), dyn (trans_* và sine_*, 40 cửa sổ), mu (mu_drop, mu_rise, 2 cửa
sổ). R_g = 100 x RMS(e_T trên các cửa sổ của nhóm g) / trung bình |T_d,ref| trên các cửa sổ đó (một mẫu thuộc hai cửa sổ cùng nhóm, ví dụ cuối sin và đầu bậc kế, chỉ tính một lần). R = TRUNG
BÌNH NHÂN của ba R_g, mỗi R_g bị chặn dưới ở 1 % (R_FLOOR trong calib_score.m; khoảng hai đến ba bước T_s, dưới độ phân giải cảm biến thì không được thưởng): giảm cùng tỉ lệ ở nhóm nào cũng
làm R giảm cùng tỉ lệ, nhóm lớn (dyn khoảng 20 %) không nuốt nhóm nhỏ (static 1-2 %), và cùng dạng không thứ nguyên với J = R x S. Thay trung bình đều bốn nhóm của CALIB v1 (người dùng chốt
2026-10-17). Đo độ nhạy 2026-10-17 trên PIDOpt, cảm biến lý tưởng, từng tham số +-20 %: Kp đổi R 7-8 % (nhóm static 12-14 %), Ki 3-8 % (cổng e_rel nhạy nhất: +147 % khi Ki x0.8), Kd và Tf
dưới 1 % (hai tham số này chủ yếu lộ ra qua S và TV: S đổi 0.4-0.5 %, TV 0.5-2.4 %, so với độ lệch seed của S khoảng 0.1 %); độ lệch seed của R 3 %. Bỏ 2 s đầu của ca. Với DRY, SLIP, WEAVE
báo thêm RMS e_T toàn ca (N.m) và lớn nhất của |e_T|. Hàm: calib_run.m (toàn ca: m.R, m.Rg, m.RgNm), calib_score.m, calib_block_scores.m (theo khối tốc độ); Gates.mdl chưa cập nhật (NW = 32
< 68 cửa sổ, không dùng trong CALIB). Trạng thái: CÓ (2026-10-17, test_calib PASS 33 kiểm).
4.2. S (độ ồn, N.m): RMS của T_a sau khi lọc cao qua 5 Hz (lọc thông cao bậc 1: a = dt/(1/(2 pi 5) + dt), hp = T_a - lọc thông thấp(T_a)) trên toàn ca, bỏ 2 s đầu; đo phần mô-men trợ lực dao
động nhanh mà lệnh lái (dưới khoảng 2 Hz) không giải thích được, chủ yếu là nhiễu cảm biến bị khuếch đại. Hàm: calib_run.m, calib_block_scores.m. Trạng thái: CÓ.
4.3. TV (tổng biến thiên của T_a, N.m/s) = tổng |T_a[k] - T_a[k-1]| chia cho thời gian chấm. S_cmd: như S nhưng trên lệnh T_a_cmd của bộ điều khiển (cho thấy bang-bang mà giới hạn T_a,max che
đi). Trạng thái: CÓ.
4.4. Độ chính xác tĩnh e_rel (%): e_rel = 100 x |trung bình e_T| / trung bình |T_d,ref| trên TỪNG cửa sổ static của CALIB v2 (26 cửa sổ: 2 ở 20 km/h, 3 ở mỗi tốc độ 30-100 km/h, a_y 0.1-0.3
g), lấy giá trị lớn nhất; cũng báo có dấu (âm = trợ lực thừa, tay lái nhẹ hơn mong muốn; dương = tay lái nặng hơn). Cửa sổ đo là 1 s cuối của mức 3 s, tức 2 s sau khi dốc xong: bộ cần lâu
hơn 2 s để lắng (tích phân chậm, Ki thấp; Map ở 30-50 km/h, 0.3 g) bị tính vào sai số, và đó là chủ ý (đo 2026-10-17: PIDOpt lắng trong 2 s, trôi trong cửa sổ không quá 4 % T_d,ref; Map ở 30
km/h, 0.3 g chưa lắng sau 9 s, sai số xác lập 16 % so với 43 % đo ở cửa sổ; 40 km/h 9 % so với 32 %; 60 km/h -4 %; 100 km/h +2 %). Hệ quả cần biết: sai số xác lập của Map ở 30-40 km/h, 0.3 g
là do cấu trúc (độ dốc K bị chặn bởi ổn định, đã thấy ở DRY 40 km/h +13 %), nên cổng 5 % có thể không đạt với Map ở đó; xử theo mục 5.6 (khung Map). Không bộ nào được miễn một cửa sổ. Hằng
số EREL_DEN_FLOOR trong calib_score.m (sàn mẫu số, 0 = tắt) để dành nếu người dùng chốt sàn 0.06 N.m cho cửa sổ 0.1 g ở 20 km/h (ngưỡng 5 % chỉ 0.05 N.m, ngang độ phân giải a_y); chưa bật.
Hàm: calib_run.m (m.erel, m.erelWin, m.erelSigned, m.erelLabel), calib_block_scores.m. Trạng thái: CÓ (2026-10-17).
4.5. Chỉ tiêu trợ lực thừa (chỉ ca SLIP (các cảnh down, pud, up)): (a) sai số xác lập sau khi mu đổi, có dấu, tính theo % T_d,ref, trên cửa sổ ổn định sau đổi mu (dương = tay lái nặng hơn mong
muốn, âm = trợ lực thừa); (b) đỉnh |e_T| trong 2 s sau thời điểm đổi mu; (c) thời gian hồi phục: từ thời điểm đổi mu tới khi |e_T| < 0.1 N.m và giữ như vậy 1 s; (d) đỉnh |T_a|. Trạng thái: (a)
CÓ (cột Mean_eT_signed_pct_of_Tdref của run_make_cases.m); (b), (c), (d) CẦN VIẾT.
4.6. Trợ lực ngược chiều: tỉ lệ thời gian chấm mà |T_s| >= 0.5 N.m và T_a ngược dấu T_s (bộ điều khiển đẩy ngược chiều tay người). Quan trọng với SMC và RL. CHỈ BÁO CÁO, KHÔNG CÒN LÀ CỔNG từ 2026-10-11
(trước đó cổng <= 1 %, người dùng chốt 2026-10-09; xem nhật ký thay đổi). Hàm: calib_run.m (m.rev), gates_fcn.m (revFrac). Trạng thái: CÓ.
4.7. Nỗ lực điều khiển: RMS và lớn nhất của |T_a|; báo cáo, không làm cổng. Trạng thái: CÓ (run_make_cases.m).
4.8. Độ bền (báo cáo, không làm cổng ở phiên bản 1): chạy DRY, SLIP, WEAVE với sai lệch tham số plant +-20 % từng tham số một (J_col, C_col, K, T_f, e_p0) và thêm trễ thuần cảm biến 1, 2, 5
ms; báo R, S và có ổn định hay không; điểm so sánh là mức suy giảm so với bản danh định. Đặc biệt cần cho SMC (được cho là bền) và RL (khả năng tổng quát hóa). Trạng thái: CẦN VIẾT (con số
+-20 % và các mức trễ [CẦN CHỐT]).
4.9. Khả năng hiện thực: số tham số chỉnh, số phép tính mỗi chu kỳ (bậc bảng, số khối, kích thước mạng với RL), bộ nhớ trạng thái. Báo cáo, không làm cổng.
4.10. Ca EDGE (chỉ báo cáo, mục 3.2): e_rel có dấu từng cửa sổ giữ cua 0.35 và 0.4 g (dương = thiếu trợ lực), RMS e_T toàn ca và ở cửa sổ sin, S, TV, đỉnh |T_a| tính bằng % của T_a,max(v) (gần
100 % nghĩa là chạm giới hạn trợ lực), tỉ lệ trợ lực ngược. Hàm: run_cases.m (cột Mean_eT_signed_pct_of_Tdref, S_Nm, Rev_pct, Peak_Ta_pct_of_Tamax). Không có ngưỡng; không dùng để chọn tham
số.
==============================================================================================================================================================================================
PHẦN 5 - CỔNG CỨNG CHUNG (điểm tham số không qua cổng thì bị loại trước khi chọn)
==============================================================================================================================================================================================
5.1. Ổn định: không phân kỳ ở mọi ca CALIB và DRY, SLIP, WEAVE.
5.2. Dự trữ ổn định đo bằng MÔ PHỎNG, áp chung cho mọi bộ (kể cả SMC và RL không tuyến tính hóa được): chạy lại CALIB với (a) độ lợi của Actuator nhân đôi và (b) thêm một trễ thuần bằng MỘT chu
kỳ điều khiển (1 ms) giữa bộ điều khiển và Actuator; cả hai lần phải còn ổn định. Mất ổn định = có tín hiệu không hữu hạn, hoặc R (mục 4.1) tăng hơn gấp đôi so với lần chạy danh định (gấp đôi là
lựa chọn của tác giả, báo độ nhạy 1.5-3 lần). Nguồn khái niệm: Seborg et al. [11] mục 14.7 (tr. 256-257): độ dự trữ biên GM là hệ số mà độ lợi vòng có thể tăng trước khi mất ổn định, trễ thêm lớn
nhất bằng PM x pi / (180 x omega_g) (phương trình 14-63), khuyến nghị GM 1.7-4.0 và PM 30-45 độ; mục 17.4 (tr. 313): bộ lấy mẫu cộng khâu giữ bậc không tương đương một trễ bằng nửa chu kỳ lấy
mẫu. Con số 1 ms = một chu kỳ điều khiển = 2 lần trễ nửa chu kỳ là LỰA CHỌN của tác giả (người dùng chốt 2026-10-09): dự phòng cho trễ chưa mô hình hóa (thời gian tính, truyền tin, vòng dòng
motor), báo độ nhạy ở 0.5 ms và 2-5 ms. Ngưỡng tính bằng thời gian chứ không bằng độ vì trễ ngoài đời là thời gian tuyệt đối (cùng PM 45 độ, PID băng thông 115 rad/s chịu được 6.8 ms còn PI băng
thông 7 rad/s chịu được 112 ms). Với bộ có mô hình tuyến tính (Map, PI, PID) vẫn tính PM, GM trên hai mặt đường (k_r = 30 và 0) chỉ để BÁO CÁO, không còn là cổng (hàm pi_margins.m, pid_margins.m,
design_lead.m). Trạng thái: CẦN VIẾT: khối trễ thuần và hệ số độ lợi trên đường bộ điều khiển -> Actuator trong build_closed_loop, và hàm chạy CALIB với hai thay đổi đó.
5.3. Độ chính xác tĩnh: e_rel <= 10 % theo mục 4.4 trên mọi cửa sổ static (26 cửa sổ 0.1-0.3 g của CALIB v2), cả hai dấu. NGƯỠNG HIỆN HÀNH LÀ 10 % (người dùng chốt 2026-10-18, đổi từ 5 %; 5 % chốt
  2026-10-11, trước đó 3 %). 10 % bằng JND (just noticeable difference, độ chênh nhỏ nhất người lái phân biệt được) nhỏ nhất đo được của mô-men vô-lăng (Deborne 2014, xem phần NGUỒN bên dưới), nên là
  cổng "sai số xác lập không vượt ngưỡng cảm nhận". TRUNG THỰC: đổi 5 % sang 10 % được làm SAU KHI thấy Map kẹt ở cổng 5 % (một cửa sổ 20 km/h, 0.18 g, sàn cảm biến), tức là lần thứ năm đổi cổng sau khi thấy
  kết quả; vì vậy ba bộ Map, PID, MapPID đều được tìm lại từ đầu với 10 % (không giữ lại kết quả 5 %), và báo cáo phải nêu điều này cùng độ nhạy ở 5 %. Ngưỡng này dùng NHƯ NHAU ở hai chỗ: ràng buộc c4 khi
  tìm (e_rel - 10 <= 0) và cổng ở mọi seed khi chọn. Xem Documents/Shared/PhuongPhap_TimThamSo.txt mục 13 để biết trình tự chạy lại.
5.4. Bang-bang: CHỈ BÁO CÁO, KHÔNG CÒN LÀ CỔNG từ 2026-10-11 (người dùng chốt). Đo bằng cách chạy CALIB ba lần (cảm biến lý tưởng và hai seed có nhiễu cùng dải), tỉ lệ mẫu từ 2 s mà |T_a_cmd|
chạm giới hạn T_a,max(v) của Actuator; báo f lý tưởng, f có nhiễu, Delta = trung bình của (f có nhiễu - f lý tưởng) trên hai seed và độ phân tán |Delta1 - Delta2|, cùng S_cmd và TV. Trước đây là
cổng Delta <= 1 % (1 % tự chọn, không có nguồn). Hàm: calib_bangbang.m (CÓ), chỉ đo cho điểm đã chọn. Điểm chọn không bị ảnh hưởng vì J = R x S đã phạt độ ồn (mục 9.5).
5.5. Trợ lực ngược chiều: KHÔNG phải cổng từ 2026-10-11; chỉ báo cáo tỉ lệ mục 4.6 cho mọi bộ ở CALIB và ở các ca DRY, SLIP, WEAVE, EDGE (cột Rev_pct), kèm độ nhạy: điểm chọn đổi thế nào nếu
đặt lại cổng rev <= 1 % hoặc <= 5 % (tính lại từ dữ liệu quét).
5.6. Thứ tự ưu tiên của các cổng (người dùng chốt 2026-10-09): (1) ổn định và độ dư (5.1, 5.2); (2) độ chính xác tĩnh (5.3). Bang-bang (5.4) và trợ lực ngược chiều (5.5) đã bỏ khỏi danh sách cổng ngày 2026-10-11 (chỉ báo cáo).
Nguyên tắc xếp: cổng bảo đảm phép đo còn hợp lệ đứng trước cổng dùng chính phép đo đó; lệnh T_a nhảy +-T_a,max mỗi 1 ms không thực hiện được trên motor thật và mô hình chưa có vòng dòng điện,
nên độ chính xác đo trên một thiết kế bang-bang không đáng tin. Nhãn an toàn hay thoải mái không được dùng vì chỉ là cách gọi của tác giả. Nếu một bộ không có điểm nào qua mọi cổng ở một vùng
thì bỏ cổng thấp nhất, chọn điểm vi phạm ít nhất (e_rel lớn nhất nhỏ nhất; với bang-bang là chênh lệch tỉ lệ chạm giới hạn nhỏ nhất) và ghi bộ X không đạt cổng Y ở vùng Z; KHÔNG miễn cổng
riêng cho bộ nào. Báo thêm một dòng độ nhạy: nếu đặt độ chính xác lên trên bang-bang thì điểm chọn của bộ đó đổi thế nào (tính lại từ dữ liệu quét).
==============================================================================================================================================================================================
PHẦN 6 - QUY TẮC CHỌN THAM SỐ
==============================================================================================================================================================================================
6.1. Quét một lưới tham số (hoặc, với RL, một tập ứng viên). Lưới phải ghi cơ sở của từng cận min max và độ phân giải, cận lưới ưu tiên lấy từ biên khả thi tuyến tính hoặc vật lý chứ không
đặt tay; điểm chọn nằm ở biên lưới thì phải mở rộng lưới một bước (quy tắc hai giai đoạn đặt trước: thô rồi mịn quanh điểm tốt nhất) và kiểm độ phân giải bằng cách giảm nửa bước quanh điểm
chọn: R và S đổi dưới 5 % thì lưới đủ mịn.
Ngoại lệ có ghi (người dùng chốt 2026-10-13): MapPID có chín tham số nên được chọn bằng TỐI ƯU ĐỒNG THỜI thay cho lưới (systune lấy điểm xuất phát, surrogateopt tìm toàn cục, patternsearch
  tinh chỉnh; mục tiêu J = R x S; ràng buộc khai báo riêng: ổn định tuyến tính trên 68 mô hình: khi tìm chỉ cần PM > 0 và GM từ 1, điểm cuối PM từ 30 độ và GM từ 2 (người dùng chốt 2026-10-13
  sau lần chọn đầu dùng 15 độ, 1.5; 30 độ là đầu dưới khoảng Seborg 14.7; cổng thật vẫn là mô phỏng), dải lái, e_rel; ngân sách khoảng 800 lần CALIB, ngang PID 824 lần). Kiểm chứng thay cho
  kiểm nửa bước của lưới: ít nhất ba điểm xuất phát hội tụ cùng vùng (J chênh dưới 3 %), không điểm khả thi lân cận nào có J nhỏ hơn, J đổi dưới 5 % ở seed thứ hai; báo vùng tối ưu (mọi điểm
  có J trong 5 %), không chỉ một điểm. Map, PI, PID giữ điểm đã chọn bằng lưới; cả bốn bộ được chấm trên cùng CALIB, DRY, RAMP, SLIP, EDGE, WEAVE, cùng seed.
6.2. Chọn điểm chạy DRY, SLIP, WEAVE (phiên bản 5, sửa ngày 2026-10-11): trong các điểm qua cổng cứng (ổn định có độ dư 5.2, độ chính xác tĩnh 5.3) VÀ qua ràng buộc dải lái dưới đây, chọn
điểm có J = R x S nhỏ nhất (hàm pick_by_balance.m, a = 1; báo độ nhạy a = 0.5 và 2, và điểm mà quy tắc cũ 'R trong 5 % của R nhỏ nhất, rồi S nhỏ nhất' sẽ chọn, hàm pick_by_tolerance.m). J
đổi 1 % êm lấy 1 % bám, không đơn vị, không phụ thuộc một điểm cực trị nên không nhảy khi lưới đổi. KHÔNG dùng ngưỡng S_max chung và KHÔNG dùng quy tắc khuỷu để chọn (khuỷu chỉ để vẽ mặt
Pareto). RÀNG BUỘC DẢI LÁI (người dùng chốt 2026-10-11): mọi khâu lọc hoặc làm chậm nằm bên trong bộ điều khiển phải giữ độ lợi tại 2 Hz (12.57 rad/s) không nhỏ hơn 1/căn 2 (-3 dB); 2 Hz là
cận trên của dải đánh lái của người, 0.2-2.0 Hz, không quá 5 Hz (Nguyen, Vu, Sename 2025, tr. 19, trích Yong 2019), còn -3 dB là định nghĩa thông thường của băng thông nên không phải số tự
chọn. Áp cho từng bộ: Map = độ lợi của khâu lag (lead là khâu sớm pha, không tính); PID = bộ lọc Tf của khâu D; SMC = lớp biên hoặc bộ lọc nếu có; bộ không có hàm truyền (RL): đo bằng mô
phỏng với lệnh T_s dạng sin 2 Hz. Lý do thêm: nếu không có ràng buộc này J giảm đơn điệu khi khâu lag sâu hơn vì làm chậm hạ S nhanh hơn R tăng (Map: J nhỏ nhất theo mức g_min = 10.6 ở 1.0,
6.74 ở 0.7, 5.11 ở 0.25 là cận lưới của lag p1 >= 3 rad/s; R 25.9 % lên 37.7 %, vũng nước -87 % lên -122 %), tức J thưởng đúng sự chậm trái mục tiêu bám. Bám vẫn là ưu tiên một, được bảo vệ
bằng ràng buộc này chứ không bằng dung sai 5 %. Hàm dùng chung: Model/common/pick_by_balance.m.
6.3. Kết luận chính của một phép so sánh là so cả mặt Pareto (R, S) của các bộ trên cùng trục, không phải so một điểm: mặt của A nằm hẳn dưới mặt của B thì A tốt hơn với mọi quy tắc chọn;
hai mặt cắt nhau thì báo A tốt hơn khi ưu tiên êm, B khi ưu tiên bám, kèm điểm cắt; hai mặt trùng nhau một đoạn thì nói là cùng đánh đổi và bộ nào chỉ kéo dài thêm; dải S không chồng nhau
thì nói thẳng là không so trực tiếp được.
6.4. Ngưỡng hòa 5 %: chênh lệch nhỏ hơn 5 % (hoặc nhỏ hơn độ phân tán giữa các seed nếu lớn hơn) coi là ngang nhau, không nói bộ nào hơn.
6.5. Số bậc theo vận tốc (Map hai K_max, PI_2K, PID lập lịch): bản nhiều bậc chỉ được giữ nếu R giảm ít nhất 5 % mà S không tăng so với bản một bậc của chính bộ đó, đo trên CALIB; không đạt thì
ghi là kết quả âm và dùng bản một bậc cho so sánh chính.
6.6. Riêng RL: tham số được chọn là checkpoint (số bước huấn luyện) và trọng số hàm thưởng; huấn luyện ít nhất 3 seed huấn luyện khác nhau, báo trung bình và độ phân tán; ngưỡng hòa không
nhỏ hơn độ phân tán giữa các seed; báo ngân sách huấn luyện (số bước, thời gian) và số cấu hình đã thử, ngang nhau về công sức thiết kế với các bộ khác càng tốt (báo rõ nếu không); chạy
agent tất định khi chấm điểm.
6.7. Báo số ứng viên đã mô phỏng của mỗi bộ (PI 59, PID 90 theo lần quét cũ) để người đọc thấy công sức thiết kế có ngang nhau không. Với Map lead-lag báo RIÊNG hai số: số giá trị K đã mô
  phỏng trên CALIB (tham số chỉnh bằng mô phỏng) và số bộ (z, p, z1, p1) đã xét ở bước thiết kế tuyến tính (không mô phỏng vòng kín).
==============================================================================================================================================================================================
PHẦN 7 - BÁO CÁO VÀ QUY TRÌNH
==============================================================================================================================================================================================
7.1. Mỗi bộ điều khiển có một file kế hoạch và nhật ký Documents/Notes/Controllers/DieuKhien_<Ctrl>.txt: ghi quy tắc đặt trước (trích từ quy chuẩn này kèm mọi lựa chọn để mở), lưới và cơ sở
của lưới, kết quả quét, điểm chọn, ngoại lệ so với quy chuẩn (nếu có) kèm lý do trung thực.
7.2. Bảng khác biệt cấu trúc trong luận văn: với mỗi bộ ghi tín hiệu đọc (T_s, v, a_y qua T_d,ref...), có khâu tích phân hay không, số tham số chỉnh, số ứng viên đã thử, ngoại lệ so với quy
chuẩn. Đây là thứ giúp người đọc hiểu một bộ hơn bộ khác vì cấu trúc hay vì chỉnh.
7.3. Báo cáo kết quả theo ba nhóm ca chấm DRY, SLIP, WEAVE (mục 3.2) kèm bảng từng ca, và ca EDGE (chỉ báo cáo) tách riêng; với nhóm đổi mu dùng chỉ tiêu mục 4.5;
không lấy trung bình giữa các nhóm. Báo cùng lúc R, S, TV, S_cmd, độ chính xác tĩnh, trợ lực ngược chiều, bang-bang cho mọi bộ.
7.4. Kết quả so sánh nhiều bộ: Result/Compare/<A>_vs_<B>/ bằng seed chung 99999 (make_pair_comparisons) và hình mặt Pareto chồng nhau. Kết luận trong luận văn viết theo dạng đánh đổi và khác
biệt cấu trúc, không viết "bộ này chỉnh tốt hơn" khi khác biệt đến từ cấu trúc.
7.5. Thay đổi quy chuẩn: chỉ người dùng được duyệt; mỗi thay đổi ghi vào phần "Nhật ký thay đổi" cuối file này kèm ngày, lý do, và danh sách bộ điều khiển phải chọn lại hoặc chạy lại; áp
dụng đồng thời cho mọi bộ.
==============================================================================================================================================================================================
PHẦN 8 - HIỆN TRẠNG ÁP DỤNG (cập nhật mỗi khi đổi)
==============================================================================================================================================================================================
- 2026-10-17, phiên bản 6: mã đã cập nhật (make_cases.m buildCALIB v2 và assemble; calib_score.m; calib_block_scores.m; calib_run.m; test_calib.m PASS 33 kiểm; run_pi_sweep, run_pi_fine,
  run_pid_sweep, run_smc_sweep, run_ismc_sweep, run_calib_sweep của Map bỏ nhóm small và ext; chú thích '9 cửa sổ static' trong các hàm *_eval đổi thành 26). Kết quả CALIB và Cases cũ của
  MỌI bộ chọn trên CALIB v1 nên không so với v2 được; việc tìm và chọn lại do khung của từng bộ làm (Map, PI/PID, SMC/ISMC, MapPID, MapPIDLag, MapOpt, PIDOpt, MapPIDOpt, PIDLag). Chưa chạy
  lại tìm tham số nào. Chưa cập nhật: Gates.mdl (không dùng trong CALIB), tools/build_*_report*.py và build_map_txt.py (mô tả CALIB v1 của các báo cáo đã gửi).
- Cập nhật 2026-10-09 (T_a,max): đã thêm dự phòng F = T_f vào make_ta_max.m và ref.json; tách khối AssistLimit (build_assistlimit, test_assistlimit PASS); Actuator đổi giao diện sang In
  T_a_cmd, T_a_max (test_actuator PASS); build_closed_loop nối T_a_max (kiểm bằng bộ điều khiển tạm: nhận T_a_max theo tên, Actuator chặn đúng); test_tk PASS (29 kiểm), test_gates PASS. Chưa
  chạy lại bất kỳ ca nào của bộ điều khiển.
- Phiên bản 2 (2026-10-09): ca TK, R, e_rel, thứ tự cổng đã chốt. Đã cập nhật mã: test_cases.m (buildTK), tk_run.m, tk_block_scores.m, gates_fcn.m, build_gates.m, test_gates.m. CHƯA CHẠY lại
  bất kỳ mô phỏng nào; Gates.mdl phải dựng lại bằng build_gates(true) (hai đầu ra mới refWin, cntWin) rồi chạy test_gates.
- Chưa làm: (a) cổng độ dư mục 5.2 (khối trễ thuần và hệ số độ lợi trong build_closed_loop, hàm chạy); (b) chỉ tiêu trợ lực thừa 4.5 (b, c, d); (c) báo độ bền 4.8; (d) cơ sở của lưới và quy
  tắc hai giai đoạn 6.1 cho từng bộ; (e) chỉnh sửa các script còn dùng TK cũ (khối 28 s, tốc độ 30/60/100, cửa sổ steady_v, R tính N.m): run_pi_sweep, run_pid_sweep, run_pi_2k_tk, select_pi,
  select_pid, design_map, map_tk_erel, run_mapll_sweep.
- Bộ phải chọn lại theo bản này: Map, PI, PID (PI_2K và Map hai bậc đã bỏ, chỉ giữ một dòng kết quả âm). Kết quả đã có của các bộ này được chọn trên TK cũ nên không dùng để so sánh nữa.
- Còn mở: mức sai lệch tham số và các mức trễ của mục 4.8 (chỉ báo cáo, không làm cổng).
- 2026-10-10, phiên bản 3 (người dùng chốt): ca TK đổi tên CALIB; sáu ca TC1-TC6 thay bằng ba ca DRY, SLIP, WEAVE (mục 3.2); hàm tk_* đổi thành calib_*, test_cases thành make_cases, run_test_cases thành run_cases; kết quả đặt trong Result/Controllers/<Ctrl>/{Design,Calib,Cases} với tên file theo quy tắc đặt tên của Tracking/CLAUDE.md; trường dữ liệu TK_* trong data/*.json đổi thành CALIB_*. Cổng, ngưỡng, quy tắc chọn tham số (chạy trên CALIB, nội dung ca không đổi) KHÔNG đổi, nên không bộ nào phải chọn lại tham số; chỉ chấm lại trên ba ca mới. Các mục lịch sử bên dưới giữ tên cũ (TK, TC1-TC6).
- 2026-10-11, phiên bản 4: mã đã cập nhật (make_cases.m: CALIB với ext_*, ba ca chấm, EDGE; calib_run.m: e_ext; run_cases.m); test_calib PASS (30 kiểm). EDGE đã chạy cho Map (s00000) và
  PID (s10000), chưa chạy cho PI, SMC, ISMC. Kết quả CALIB và Cases của mọi bộ chọn trên định nghĩa cũ (11 cửa sổ) CHƯA tính lại; Map làm lại trước (khung Map).
==============================================================================================================================================================================================
PHẦN 9 - NGUỒN CỦA CÁC MỐC VÀ VIỆC CÒN LẠI (phiên bản 5, 2026-10-11)
==============================================================================================================================================================================================
Dàn ý do khung Linear đề xuất và người dùng duyệt ngày 2026-10-11; khung COMMON tìm nguồn trong References/ và trên mạng. Mỗi mốc có một trong ba nhãn: [NGUỒN] đã kiểm trong file gốc hoặc
nguồn công khai đã mở được (ghi trang hoặc đường dẫn); [GIẢI THÍCH] suy ra được từ vật lý, dữ liệu hoặc thống kê, không phải chọn tay; [CẦN NGUỒN] chưa tìm được hoặc chưa mở được bản gốc, kèm
hướng xử lý. Các Phần 1-8 giữ nguyên cho tới khi khung Linear làm lại các mục đánh dấu "VIỆC CỦA LINEAR"; mục nào ở đây mâu thuẫn với Phần 1-8 thì Phần 9 ưu tiên sau khi người dùng duyệt kết
quả.
9.1. Môi trường (Phần 2 của dàn ý)
- Chu kỳ điều khiển 1 ms: [NGUỒN] Nguyen, Vu, Sename (2025), References/Combining adaptive neural-fuzzy inference system with field-oriented control strategy for electric power steering system in cars.pdf, trang 32 của PDF: ECU EPS của Bosch và Nexteer dùng vi điều khiển 200-300 MHz, "supporting
  control loops below 1 ms", và tốc độ điều khiển 1 kHz là mức "required in EPS applications". Lee 2018 không nêu chu kỳ (đã tìm trong PDF, không có). Bỏ phương án dự phòng "tỉ lệ với cộng
  hưởng 6.2 Hz".
- Dự phòng F = T_f = 2 N.m: [NGUỒN] Slotine và Li mục 7.1.3 (cận bất định), T_f từ Lee 2018 Bảng III; băng thông motor 100 Hz: [NGUỒN] Lee 2018 Bảng III. Không đổi.
- Nhiễu cảm biến sigma = 1 bước lượng tử: [NGUỒN GIÁN TIẾP] độ phân giải và độ chính xác lấy từ datasheet cảm biến (Valeo cho mô-men và góc, Bosch LWS cho góc vô-lăng, Bosch MM5.10-R cho a_y
  và gamma, Ragab và cộng sự cho tốc độ xe; References.txt [7]-[10], [17]); người dùng chốt 2026-10-11 coi các số trích từ datasheet là đã có nguồn và đúng. Tôi chưa mở được bản datasheet gốc
  để đối chiếu từng số (đường dẫn tải trả 404, tìm kiếm không nêu mật độ nhiễu), nên ghi rõ đây là nguồn người dùng bảo đảm.
- Chu kỳ cập nhật v, a_y, gamma = 10 ms: [NGUỒN GIÁN TIẾP] datasheet Bosch (LWS: chu kỳ CAN 10 ms; MM5.10-R: tốc độ cập nhật CAN 100 Hz hoặc 200 Hz, bảng hiệu chuẩn 68924043); người dùng chốt
  2026-10-11 coi các số trích từ datasheet là đã có nguồn và đúng. Riêng chu kỳ của tín hiệu tốc độ xe qua ESC không có bảng thông điệp CAN công khai để đối chiếu; vẫn ghi theo datasheet.
  Không cần báo độ nhạy riêng cho mốc này.
- Phần lõi từng bộ và danh sách cấm: không số, giữ (mục 2.4, 2.5).
9.2. Ca thử và seed (Phần 3 của dàn ý)
- Dải a_y của CALIB và EDGE (0.1-0.3 g và 0.4 g): [NGUỒN] bảng T_d,ref của Li và Xia (Bảng 4, tới 0.4 g) và [GIẢI THÍCH] giới hạn Plant (data/plant_limits.json). Tốc độ 20, 60, 100 km/h:
  [GIẢI THÍCH] phủ dải 20-100 km/h. Bậc mu 0.8 -> 0.6 trong dải 0.2-0.8: [GIẢI THÍCH]. Seed 10000, 99999: quy ước, không ảnh hưởng kết quả. Không đổi.
9.3. Chỉ tiêu (Phần 4 của dàn ý)
- Lọc cao của S ở 5 Hz: [NGUỒN] Nguyen, Vu, Sename (2025), trang 19 của PDF (trích luận án Yong W., Jilin University, 2019): tài xế lái ở tần số khoảng 0.2-2.0 Hz và không vượt 5.0 Hz, dải
  hay gặp nhất là 0.2-1.0 Hz. Vậy 5 Hz là cận trên của dải lái của người, nên S chỉ đo dao động nằm ngoài dải lái; mốc 2 Hz dùng ở Map (g_min) là cận trên của dải lái thường gặp. Đã có nguồn,
  không cần đổi số.
- Trọng số bằng nhau của 4 nhóm R: [GIẢI THÍCH] không ưu tiên nhóm nào, báo độ nhạy +-50 %. Bỏ 2 s đầu ca: [GIẢI THÍCH] thời gian quá độ khởi động.
- Ngưỡng |T_s| >= 0.5 N.m của chỉ tiêu trợ lực ngược (chỉ báo cáo): [NGUỒN GIÁN TIẾP] Heinrich và cộng sự (2022), Automotive and Engine Technology 7, 53-64, doi:10.1007/s41104-021-00093-2,
  trang 3 của PDF: "a range of 0.44-0.58 Nm was identified as the perceptible tactile threshold", trích Buschardt (2003), luận án "Synthetische Lenkmomente", TU Berlin (chưa đọc bản gốc, cách
  trích như Nguyen trích Yong). 0.5 N.m nằm trong dải 0.44-0.58 N.m nên là mốc có nguồn; báo thêm độ nhạy ở 0.3 và 1.0 N.m.
9.4. Cổng (Phần 5 của dàn ý)
- Độ dư độ lợi x2: [NGUỒN] Seborg mục 14.7 (GM khuyến nghị 1.7-4.0); độ dư trễ +1 ms: [NGUỒN] Seborg mục 17.4 (lấy mẫu và giữ tương đương trễ dt/2) cộng [GIẢI THÍCH] một chu kỳ trễ tính toán
  của bộ điều khiển số. Đã có, không đổi.
- Định nghĩa mất ổn định (5.2): GIỮ NGUYÊN "R tăng hơn 2 lần so với danh định" (người dùng chốt 2026-10-12, không đổi). Đề xuất tiêu chí không số theo Seborg Chương 11 (tín hiệu không hữu
  hạn, biên độ |e_T| tăng dần, lệnh bám giới hạn liên tục) đã được cài thử và bỏ: đo trên điểm đối chứng cố ý xấu (PI Kp 30 Ki 2000, R tăng 2.36 lần; PID Kp 40 Ki 2000, R tăng 2.57 lần) cả
  hai vẫn qua, vì mô-men bị chặn bởi T_a,max và có chống bão hòa nên mô phỏng không phát nổ; tiêu chí chỉ bắt được nổ số. Con số 2 là lựa chọn của tác giả, báo độ nhạy 1.5, 2, 3
  (calib_margin.m có sẵn).
- Không bang-bang (ngưỡng 1 %): [CẦN NGUỒN] không có tài liệu nêu ngưỡng. Đề xuất thay bằng mốc thống kê [GIẢI THÍCH]: loại điểm khi chênh lệch Delta = f_có nhiễu - f_lý tưởng lớn hơn độ phân
  tán giữa các seed của Delta đo được trên chính điểm đó (cần seed thứ hai cùng dải, QuyChuan 3.3); báo thêm độ nhạy ở 1 %. VIỆC CỦA LINEAR: tính độ phân tán seed cho các điểm chung kết.
- Sai số tĩnh e_rel <= 5 %: [NGUỒN] Deborne, Khouri Silva, Kemeny (2014), SAE Technical Paper 2014-01-0447, doi:10.4271/2014-01-0447, mục Conclusion (trang 5): ngưỡng phân biệt (JND) của
  mô-men vô-lăng đo trên 18 người (22-56 tuổi), ở 1, 3, 5 N.m, xác suất đúng 79.4 %, ngoài lúc lái: theo chiều kim đồng hồ từ 14.8 % (1 N.m) xuống 10.2 % (5 N.m), ngược chiều từ 18 % xuống
  12.7 %, JND giảm khi mô-men tăng. Mô-men tham chiếu của ta nằm trong 1.0-3.4 N.m nên JND tương ứng khoảng 10-18 %; 5 % thấp hơn nửa JND nhỏ nhất đo được nên sai số tĩnh dưới ngưỡng cảm nhận.
  Bài chỉ đo lúc không lái và mô-men tĩnh, chưa đo khi đang lái, ghi trong hạn chế. Tài liệu phụ: Pang, Tan, Durlach (1991), Perception & Psychophysics 49(6), 531-540, trang 1: JND lực khoảng
  7 % ở 2.5-10 N bằng ngón tay (đã đọc bản PDF). Giữ 5 %, báo độ nhạy 3 % và 10 % (10 % bằng JND nhỏ nhất của vô-lăng).
9.5. Quy tắc chọn (Phần 6 của dàn ý)
- Ràng buộc tích phân PID Ti >= Pu/2 và PI Ti >= Pu/1.2: [NGUỒN] Seborg Bảng 12.7 (trang 227 của PDF, phương pháp chu kỳ liên tục của Ziegler và Nichols; Kcu và Pu đo từ mô hình). Bộ lọc đạo
  hàm Tf >= 0.1 Td: [NGUỒN] Seborg phương trình 8-12 (trang 141: hằng số alpha thường 0.05-0.2, hay dùng 0.1). Map PM >= 45 độ: [NGUỒN] Seborg mục 14.7 (PM 30-45 độ), chỉ là công cụ thiết kế,
  không còn là cận lưới. Các mục này đã kiểm trong References/Process Dynamics and Control, 4th Edition (Seborg, Edgar, Mellichamp, Doyle).pdf.
- Điểm chọn cực tiểu J = R x S: [GIẢI THÍCH] trao đổi phần trăm ngang nhau, không phụ thuộc đơn vị. Ngưỡng hòa thay 5 % bằng độ phân tán giữa các seed: [GIẢI THÍCH] thống kê. Lập lịch theo
  vận tốc chỉ giữ khi R giảm hơn ngưỡng hòa mà S không tăng. Cận lưới mở rộng tới khi một cổng chặn hoặc R phẳng; so mặt Pareto và báo số ứng viên: giữ, không số.
- Ràng buộc dải lái (mục 6.2, thêm 2026-10-11): [GIẢI THÍCH] và [NGUỒN] Nguyen 2025 tr. 19 (dải lái 0.2-2.0 Hz); mốc -3 dB là định nghĩa băng thông. VIỆC CỦA LINEAR và SMC: kiểm điểm đã chọn
  (PID: Tf của khâu D có giữ độ lợi >= 0.707 tại 2 Hz không; SMC: lớp biên hoặc bộ lọc nếu có) và chọn lại nếu vi phạm; Map đã làm.
- VIỆC CỦA LINEAR (a) KHÔNG ĐỔI: giữ tiêu chí R tăng hơn 2 lần (người dùng chốt 2026-10-12, xem trên); đã xong: (b) tính độ phân tán seed cho cổng bang-bang
  và ngưỡng hòa; (c) chọn lại điểm PI, PID theo quy tắc J = R x S và ràng buộc Ti, Tf trên CALIB mới; (d) báo độ nhạy e_rel 3 % và 10 %, ngưỡng rev 0.3 và 1.0 N.m. Các mốc cảm biến (sigma, chu
  kỳ cập nhật) đã có nguồn, không còn trong danh sách việc.
9.6. Báo cáo và nhật ký thay đổi (Phần 7 của dàn ý)
- Giữ. Ghi phiên bản 5 là MỘT lần đổi duy nhất, nêu rõ làm sau khi thấy kết quả của phiên bản 4 (PI, PID chạy lại trên CALIB v4), kèm độ nhạy ở các mốc cũ (e_rel 3 % và 5 %, rev 1 % và 5 %,
  quy tắc R trong 5 %).

==============================================================================================================================================================================================
NHẬT KÝ THAY ĐỔI QUY CHUẨN
==============================================================================================================================================================================================
- 2026-10-22, DREWS v2 (người dùng chốt hướng trong nhật ký COMMON Lượt 208-210, khung TESTCASE dựng và chốt ca ngày 2026-10-22 trên nhánh auto/drews-v2): bộ năm ca chấm điểm DRY, RAMP, SLIP, EDGE,
  WEAVE thay bằng bộ v2, mỗi ca đúng 60 s, điều kiện ngoài lưới CALIB v2, thêm chỉ tiêu nặng tay, nhẹ tay, trợ lực ngược, bão hòa, hồi phục (mục 3.2A). Lý do: sáu điểm yếu của bộ v1 (mục 3.2A). Đây
  là lần đổi ca chấm TRƯỚC khi chạy bất kỳ bộ nào trên v2, nhưng SAU khi đã có kết quả DREWS v1 của Map, PID và các bộ khác; ca v2 không được chỉnh theo hướng làm bộ nào tốt hơn. Kết quả DREWS v1
  (thư mục Cases/) giữ nguyên để tái lập và không so được với v2. Phải chạy lại DREWS (năm seed 99995-99999): mọi bộ có điểm chọn; PC chạy PID và Map, laptop chạy MapPID. Phần chọn tham số (CALIB
  v2) không đổi.
- 2026-10-17, phiên bản 6 (người dùng chốt trong phiên khung TESTCASE, sau khi bàn từng đoạn, Tracking/historychat_testcase.md Lượt 1-10): CALIB v1 (117 s, ba khối 20, 60, 100 km/h, bốn nhóm
  R) thay bằng CALIB v2 (140 s, chín khối 20-100 km/h bước 10, 68 cửa sổ; mục 3.1); R đổi từ trung bình đều bốn nhóm sang trung bình nhân ba nhóm static, dyn, mu với sàn 1 % mỗi nhóm (mục
  4.1); cổng e_rel lấy trên 26 cửa sổ (mục 4.4, 5.3). Lý do: (1) CALIB v1 không phân biệt được Kp (92 % trong 120 thiết kế tốt nhất của MapPIDOpt có Kp dưới 0.1, R và S trùng nhau, MapPID
  Lượt 12); (2) thiếu tốc độ giữa 20 và 60 km/h (Map sai +11.5-13 % ở DRY 40 km/h mà cổng không thấy); (3) bậc mu 0.6 gần như không đổi T_r; (4) nhóm dyn (khoảng 29 %) lấn át static (1-1.5
  %) trong trung bình cộng; (5) bước tốc độ không đều bị phản biện; (6) thầy yêu cầu thời lượng ca là số chẵn. Kiểm chứng đã làm (scratch, 2026-10-17): các khối tốc độ độc lập (ca liền so
  với khối chạy riêng: chênh tối đa 2e-5 N.m với cảm biến lý tưởng, bằng độ lệch seed khi có nhiễu); sin ở 20 và 30 km/h bị loại vì e_T bằng 170-560 % T_d,ref với mọi bộ; bậc mu đặt ở 0.3 g
  vì ở 0.2 g Map chỉ đổi 1-3 %; độ nhạy PIDOpt như mục 4.1; 20 thiết kế top của MapOpt, PIDOpt, MapPIDOpt xếp hạng khác nhau giữa khối 20 km/h và khối 60/100 km/h (Spearman J 0.0-0.7), nên
  giữ khối 20 km/h. ĐÂY LÀ LẦN ĐỔI CA THỬ SAU KHI ĐÃ THẤY KẾT QUẢ của phương pháp nhiều seed; báo cáo phải nêu điều đó. Ảnh hưởng: MỌI kết quả CALIB cũ (Calib/, design trong *.json) của Map,
  PI, PID, SMC, ISMC, MapPID, MapPIDLag, MapOpt, PIDOpt, MapPIDOpt, PIDLag là CALIB v1 và không so được với v2; các bộ phải tìm và chọn lại theo phương pháp của mình. DRY, RAMP, SLIP, WEAVE,
  EDGE KHÔNG đổi (thiết kế lại sau theo người dùng). Cần người dùng chốt thêm: sàn 0.06 N.m cho cổng e_rel ở 20 km/h; tông 1 Hz giữ hay bỏ nếu cần thêm thời gian. Cảnh báo cho khung Map:
  cổng e_rel 5 % có thể không đạt ở 30-40 km/h, 0.3 g do cấu trúc (mục 4.4).
  Đo thêm cùng ngày (scratch/smoke_mapK.m, MapOpt lần 2 giữ lead và lag, K đổi): e_rel 45 % ở K 6, 5.4 % ở K 8, 5.2 % ở K 10, 4.95 % ở K 12, 4.8 % ở K 14, 4.7 % ở K 16, nhưng PM tuyến tính
  tụt từ 30.1 độ (K 6) xuống 28.2 độ (K 12) và 25.3 độ (K 16); tức cổng e_rel 5 % trên CALIB v2 đòi K khoảng 12 trở lên và phải thiết kế lại khâu lead và lag để giữ PM từ 30 độ; không chứng
  minh là không đạt. Việc của khung Map.
- 2026-10-16 (MapPIDLag, người dùng chốt): thêm bộ MapPIDLag (Map cộng PID, rồi TỔNG lệnh qua một khâu lag, bỏ lead; bảy tham số) vào quy chuẩn: token MapPIDLag, dải seed 50000-59999 (3.3),
  chọn bằng tối ưu đồng thời như MapPID (ngoại lệ 6.1: surrogateopt x3 rồi patternsearch x3, điểm cuối PM từ 30 độ, GM từ 2, dải lái, e_rel, calib_margin; p1/z1 tới 1 để tối ưu tự tắt được lag).
  Chống bão hòa tích phân tính trên lệnh SAU khâu lag. Đối chứng PID có lag (PIDLag) và PID tối ưu lại (PIDOpt) do khung Linear làm cùng phương pháp. Không bộ nào khác phải chạy lại. Đề xuất sau
  khi đã thấy khâu lead của MapPID nằm ở cận dưới (z 5, p/z 1.2). Kế hoạch ở DieuKhien_MapPIDLag.txt.
- 2026-10-13 (MapPID, người dùng chốt): thêm bộ MapPID (Map cộng PID) vào quy chuẩn: lõi ở 2.4, dải seed 30000-39999 ở 3.3, phương pháp chọn bằng tối ưu đồng thời ở 6.1 (ngoại lệ có ghi). Cổng
  "đáng giá" chỉ BÁO CÁO, không là cổng (người dùng chốt). MapPID chỉ vào bài báo, không vào luận văn. Ảnh hưởng: không bộ nào khác phải chạy lại (Map, PI, PID giữ điểm); MapPID có lợi thế phương
  pháp (tối ưu đồng thời), người dùng quyết định không nêu riêng; kế hoạch ở DieuKhien_MapPID.txt.
- 2026-10-11 (cùng ngày, lần bốn): thêm ca RAMP (mục 3.2) vào make_cases() (năm ca: DRY, RAMP, SLIP, WEAVE, EDGE), CHỈ BÁO CÁO; CALIB giữ nguyên. Người dùng bác phương án thêm cửa sổ static ở
  40 km/h vào CALIB vì giống chỉnh riêng cho Map (nếu sửa thì phải quét mỗi bước 10 km/h). Ảnh hưởng: MỌI bộ chạy thêm RAMP khi chạy run_cases (308.6 s mô phỏng); không cổng, không điểm chọn
  nào đổi; run_cases.m và make_pair_comparisons.m lấy ca từ make_cases() nên tự thêm RAMP.
- 2026-10-11, bổ sung phiên bản 5 (người dùng chốt, sau khi chọn lại Map theo J = R x S): mục 6.2 viết lại: chọn điểm cực tiểu J = R x S (thay quy tắc 'R trong 5 % rồi S nhỏ nhất' ở thân văn
  bản, vốn mâu thuẫn với 9.5) cộng RÀNG BUỘC DẢI LÁI: khâu lọc hoặc làm chậm trong bộ điều khiển giữ độ lợi >= 0.707 (-3 dB) tại 2 Hz. Lý do: trên Map, J = R x S không có cực tiểu bên trong
  (cực tiểu mỗi mức g_min: 10.6, 8.26, 7.30, 6.74, 6.31, 5.98, 5.67, 5.51, 5.11 tại g_min 1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.25, dừng ở cận lưới lag), điểm J (g_min 0.25, K 5.8) làm R
  25.6 % lên 37.7 %, trợ lực thừa trên vũng nước -87 % lên -122 %. Với ràng buộc, Map chọn g_min 0.7, K 6 (R 27.05 %, S 0.249, J 6.74, e_rel 3.17 %); điểm cũ theo quy tắc 5 % là g_min 0.7, K
  8.5. ĐÂY LÀ LẦN THỨ TƯ ĐỔI QUY TẮC SAU KHI THẤY KẾT QUẢ (e_rel 3 -> 5 %, rev, bang-bang, và ràng buộc này), đưa ra sau khi thấy J suy biến trên Map; báo cáo phải nêu và báo điểm chọn khi
  không có ràng buộc (g_min 0.25, K 5.8) và theo quy tắc 5 %. Ảnh hưởng: PI, PID, SMC, ISMC kiểm ràng buộc trên điểm đã chọn (PI không có khâu lọc nên đạt; PID: Tf; SMC: lớp biên). PHÁT HIỆN
  KÈM THEO (Map, ca DRY): cửa sổ static của CALIB chỉ ở 20, 60, 100 km/h nên cổng e_rel không thấy sai số ở tốc độ khác; Map K 6 có e_rel CALIB 3.17 % nhưng ca DRY v40a0p3r +13.0 % (K 8:
  +0.5 %) vì độ dốc K giới hạn bảng ở 40 km/h; khung COMMON xét có thêm cửa sổ static ở 40 hoặc 80 km/h không.
- 2026-10-11 (cùng ngày, lần ba): người dùng chốt các số trích từ datasheet cảm biến (độ phân giải, nhiễu sigma = 1 bước, chu kỳ cập nhật 1 ms và 10 ms) là đã có nguồn và đúng; mục 9.1 đổi
  nhãn sang [NGUỒN GIÁN TIẾP] và bỏ yêu cầu báo độ nhạy sigma và chu kỳ ESC. Còn [CẦN NGUỒN]: chỉ ngưỡng bang-bang (đã đề xuất mốc thống kê).
- 2026-10-11, bổ sung phiên bản 5 (người dùng chốt, sau khi khung Linear đo độ phân tán seed): bang-bang (mục 5.4) đổi từ CỔNG sang CHỈ BÁO CÁO; thứ tự cổng còn ổn định có độ dư > độ chính
  xác tĩnh. Lý do: ngưỡng 1 % không có nguồn; quy tắc thống kê đề xuất ở 9.4 (Delta lớn hơn độ phân tán seed) loại HẾT mọi điểm PID đo được (Delta 0.02-0.63 % mẫu, dương và ổn định giữa
  hai seed, độ phân tán 0.004-0.08 %), tức không phân biệt được; quy tắc Delta <= f lý tưởng là tự chế. Kiểm tra tác động trên dữ liệu có sẵn: PI, PID: mọi finalist đo được (Delta <= 0.63
  %) qua ngưỡng 1 % nên bỏ cổng không đổi điểm chọn; Map (55 điểm qua e_rel <= 5 % ở bảng quét chính và quét vượt cận): quy tắc J = R x S chọn cùng điểm có và không có cổng (các điểm rớt
  cổng 1 % có S 0.66-0.91, J lớn hơn nhiều). THAY ĐỔI NÀY LÀ LẦN THỨ BA ĐỔI CỔNG SAU KHI THẤY KẾT QUẢ (e_rel 3 % sang 5 %, rev, bang-bang), nhưng điểm chọn không đổi. Ảnh hưởng mã:
  select_pi.m, select_pid.m (đo bang-bang chỉ cho điểm chọn); cần cập nhật tương tự select_map.m, design_map.m, run_calib_sweep.m (Map) và select_smc.m, run_smc_sweep.m, select_ismc.m,
  run_ismc_sweep.m (SMC, ISMC) khi các khung đó làm.
- 2026-10-11 (cùng ngày, sau khi người dùng thêm ba bài vào References/): đã đọc SAE 2014-01-0447 (Deborne và cộng sự: JND mô-men vô-lăng 10.2-18 %), Pang và cộng sự 1991 (JND lực 7 %) và
  Heinrich và cộng sự 2022 (ngưỡng xúc giác 0.44-0.58 N.m, trích Buschardt 2003). Hai mốc đổi nhãn: e_rel 5 % thành [NGUỒN], ngưỡng rev 0.5 N.m thành [NGUỒN GIÁN TIẾP]. Luận án Yong 2019 (dải
  lái 0.2-2.0 Hz) và Buschardt 2003 được coi là đã có theo cách trích gián tiếp qua Nguyen 2025 và Heinrich 2022. Còn [CẦN NGUỒN]: sigma cảm biến, chu kỳ ESC của tín hiệu tốc độ xe, ngưỡng
  bang-bang.
- 2026-10-11, phiên bản 5 (người dùng duyệt dàn ý do khung Linear đề xuất; khung COMMON tìm nguồn): thêm Phần 9 gắn nhãn [NGUỒN], [GIẢI THÍCH], [CẦN NGUỒN] cho từng mốc (1 ms, 10 ms, 5 Hz,
  e_rel 5 %, mất ổn định, bang-bang, Ti, Tf, PM). Đã có nguồn mới: chu kỳ 1 ms và dải lái 0.2-2.0 Hz (không quá 5 Hz) từ Nguyen 2025; JND lực 7 % (Pang 1991); định nghĩa ổn định (Seborg Chương
  11). Còn [CẦN NGUỒN]: sigma cảm biến, chu kỳ ESC của tín hiệu tốc độ, ngưỡng rev 0.5 N.m, ngưỡng bang-bang. Chưa đổi mã hay kết quả; việc làm lại của Linear nằm ở 9.5.
- 2026-10-11, bổ sung phiên bản 4 (người dùng chốt, sau khi làm lại PI và PID trên CALIB mới): trợ lực ngược chiều (mục 4.6, 5.5) đổi từ CỔNG <= 1 % sang CHỈ BÁO CÁO; thứ tự cổng còn ổn
  định và độ dư > không bang-bang > độ chính xác. Lý do: ngưỡng 1 % là tự chọn, không có nguồn; trên lưới PI và PID rev nhỏ nhất vẫn khoảng 1.4 % (không điểm nào qua), và rev đếm cả những
  lúc T_a đổi dấu trễ hơn T_s khi lái sin hoặc đổi mu nên có phần là hệ quả của trễ, không riêng lỗi bộ điều khiển (nhận định này chưa kiểm theo từng cửa sổ); cổng làm kẹp Ki ở khoảng 3 và
  loại điểm có R nhỏ nhất (PID: R 19.2 % tại Ki 8, rev 7.7 %, bị loại, so với R 24.5 % được chọn). THAY ĐỔI NÀY LÀM SAU KHI ĐÃ THẤY kết quả (không điểm nào qua rev <= 1 %), và là lần thứ
  hai đổi cổng sau khi thấy kết quả trong ngày (lần một: e_rel 3 % -> 5 %), nên báo cáo phải nêu điều đó cùng độ nhạy ở cổng rev <= 1 %, <= 5 % và không cổng. Ảnh hưởng: áp dụng cho MỌI
  bộ; điểm đã chọn của Map, PI, PID, SMC, ISMC bằng quy tắc có cổng rev phải chọn lại từ dữ liệu quét (chọn lại bằng cách lọc bảng quét, nhưng điểm chung kết mới cần chạy lại bang-bang và
  độ dư; điểm nằm ở biên lưới phải mở rộng lưới theo 6.1). Rev vẫn được báo cáo ở bốn ca.
- 2026-10-11, phiên bản 4 (người dùng chốt, kế hoạch làm lại Map): (1) CALIB giữ nguyên ca nhưng hai cửa sổ 0.4 g chuyển sang nhóm ext_*, ngoài R và ngoài cổng e_rel (9 cửa sổ static 0.1-0.3
  g); thêm chỉ tiêu báo cáo e_ext có dấu; (2) SLIP, cảnh down: 0.35 g -> 0.3 g; (3) ca mới EDGE (vùng cực, chỉ báo cáo, mục 3.2 và 4.10) gộp vào make_cases() (bốn ca), run_cases.m thêm cột
  S_Nm, Rev_pct, Peak_Ta_pct_of_Tamax. Ảnh hưởng: R và e_rel đổi định nghĩa nên MỌI bảng quét và điểm chọn cũ của Map, PI, PID, SMC, ISMC (chọn trên định nghĩa 11 cửa sổ) lỗi thời và phải chọn lại trên
  CALIB mới (CHƯA CHẠY, chờ người dùng); kết quả DRY, SLIP, WEAVE cũ của SLIP/down không còn so được. Bản 3 ghi 'không bộ nào phải chọn lại' nay bị thay bằng dòng này.
  Lý do (người dùng chốt 2026-10-11): vùng lái thường quan trọng hơn vùng cực, kỹ sư thật không đánh đổi ổn định và độ êm ở vùng lái thường vì vùng cực; bảng T_d,ref gần phẳng ở 0.3-0.4 g
  (60 km/h tăng 2.8 -> 2.9 N.m; Ren và Deng 2014 cũng thấy mô-men tăng chậm dần tới hằng số) nên Map cần độ dốc rất lớn, vượt trần ổn định K_stab = 9.5 (tính giải tích: e_rel ở 0.4 g còn 42
  % tại K = 9.5 và 10 % tại K = 30). THAY ĐỔI NÀY LÀM SAU KHI ĐÃ THẤY e_rel 57 % của Map ở 0.4 g, nên báo cáo phải nêu điều đó cùng độ nhạy: cổng 3 % và 5 % trên 0.1-0.3 g, và kết quả ca
  EDGE của MỌI bộ. Ngưỡng e_rel 3 % và các ngưỡng 1 % (trợ lực ngược, bang-bang) KHÔNG đổi trong lần này. Phương án đã bàn và bác: trung bình có trọng số cho e_rel (che cửa sổ xấu, thêm hai
  tham số tự chọn); cắt bảng T_d,ref ở 0.3 g (phải tính lại T_a,max và chạy lại mọi thứ); Map hai bậc K theo a_y (K cao không vượt K_stab, CALIB không còn ca để chọn K đó).
- 2026-10-11, bổ sung phiên bản 4 (người dùng chốt: Map làm theo bài báo [1], lead-lag đầy đủ): mục 2.4 phần lõi của Map thêm khâu lag (nối tiếp khâu lead, độ lợi DC bằng 1); mục 6.7 báo
  riêng số K đã mô phỏng và số bộ (z, p, z1, p1) xét ở bước thiết kế tuyến tính. Lý do: [1] III.A phương trình (16) và III.D dùng lead-lag (lead tăng pha tối đa khoảng 55 độ, lag hạ độ lợi
  tần số cao); trên mô hình tuyến tính tại 60 km/h, 0.2 g, lead-lag K = 10 đạt PM 45.4 độ với độ lợi tần số cao 87 so với 188 của lead K = 6.75 (nhiễu lệnh 0.75 so 1.46 N.m). Thay đổi này
  làm sau khi đã thấy Map chỉ lead kém PI ở 5 trong 6 ca cũ, nên báo cáo phải nêu điều đó và giữ bản chỉ lead như một biến thể đối chứng chạy trên cùng CALIB. Ảnh hưởng: chỉ Map phải làm lại
  bước thiết kế khâu bù, dựng model, quét K và chạy ca; các bộ khác không phải chọn lại vì thay đổi này.
- 2026-10-11, bổ sung phiên bản 4 (người dùng chốt, khi bắt đầu làm lại Map lead-lag): cổng độ chính xác tĩnh e_rel đổi từ 3 % sang 5 % (mục 5.3), trên 9 cửa sổ static 0.1-0.3 g. Lý do: cả 3
  % và 5 % đều tự chọn, không có nguồn ngoài; 5 % nằm trong dải độ nhạy mà quy chuẩn đã bắt báo; theo tính toán giải tích trên Map, với 5 % khoảng K thấp nhất cho phép là khoảng 5.5 thay vì
  khoảng 6.25 với 3 %, và hai cổng 3 % (độ chính xác) và 1 % (trợ lực ngược) chỉ để lại một khe rất hẹp. THAY ĐỔI NÀY LÀM SAU KHI ĐÃ THẤY kết quả của Map (không K nào đạt 3 % cùng 1 % trợ
  lực ngược), nên báo cáo phải nêu và báo độ nhạy ở 3 % và 10 %. Ngưỡng 1 % của bang-bang không đổi (người dùng chốt giữ bang-bang 1 %); trợ lực ngược không còn là cổng (xem mục 4.6, 5.5 và bullet
  đầu của phiên bản 4). Ảnh hưởng: áp dụng cho MỌI bộ; các điểm đã chọn với cổng 3 % có thể đổi (cổng nới ra), cần chọn lại từ dữ liệu quét khi chọn lại với R mới (khung COMMON và các khung PI, PID, SMC).
- 2026-10-08, phiên bản 1: lập văn bản từ các quy tắc đã chốt trong Tracking/CLAUDE.md (bỏ S_max chung, chọn R trong 5 % rồi S nhỏ nhất, cổng không bang-bang, không phần ngoài lõi, giữ 6 TC)
  và bổ sung theo đề xuất của người dùng sau khi phát hiện hai khung đo sai số xác lập khác nhau: thủ tục đo cho mọi chỉ tiêu, dự trữ ổn định bằng mô phỏng cho SMC và RL, chỉ tiêu trợ lực
  thừa, trợ lực ngược chiều, độ bền, quy tắc cho RL, cơ sở của lưới, báo cáo theo ba nhóm ca. Bộ phải chọn lại khi áp dụng đầy đủ: Map, PI, PID.
- 2026-10-09, phiên bản 2 (người dùng chốt trong phiên khung Linear, ghi đè phiên bản 1; bản cũ chưa vào git, chỉ có bản sao tạm): (1) ca TK dựng lại theo vùng làm việc của xe: khối
  20/60/100 km/h, a_y 0.1-0.4 g, nền sin 0.1/0.2 g, thêm bậc mu 0.8 -> 0.6 -> 0.8 ở khối 60 km/h, 117 s; (2) R gộp thành MỘT số, trung bình đều bốn nhóm R_g tương đối theo T_d,ref (static,
  dyn, small, mu); (3) e_rel lớn nhất trên 11 cửa sổ static, cả hai dấu, không miễn bộ nào; (4) cổng dự trữ ổn định đo bằng mô phỏng cho mọi bộ: độ lợi x2 và trễ thêm 1 ms, PM/GM tuyến tính
  chỉ báo cáo (nguồn Seborg [11]); (5) trợ lực ngược <= 1 % thành cổng; (6) thứ tự cổng: ổn định, trợ lực ngược, bang-bang, chính xác, không có nhãn an toàn/thoải mái, kèm quy tắc chung khi
  không điểm nào qua mọi cổng; (7) quy tắc chọn giữ A (R trong 5 % rồi S nhỏ nhất) cộng so mặt Pareto; (8) seed thứ hai cho điểm chung kết. Phải chọn lại: Map, PI, PID.
- 2026-10-09, bổ sung mục 2.4 (người dùng chốt trong phiên khung SMC): PID và SMC đều lấy đạo hàm sai số bằng vi phân T_s đo qua lọc bậc 1 hằng số Tf, không dựng lại từ K (theta1_dot -
  theta2_dot); ước lượng ngoài vòng kín cho thấy cách dựng qua góc nhiễu hơn khoảng 25 lần do cảm biến theta1 thô hơn (DieuKhien_SMC.txt mục A3). SMC bỏ "bộ lọc ước lượng đạo hàm theta1"
  khỏi lõi. PID không đổi (đã vi phân trên T_s đo). Không bộ nào phải chọn lại vì thay đổi này.
- 2026-10-09, bổ sung phiên bản 2 (người dùng chốt): T_a,max = nhu cầu + F (F = T_f, Slotine và Li [12], Nguyen et al. [13]); tách khối AssistLimit khỏi Actuator; bộ điều khiển được đọc
  T_a_max và T_a_lim (2.2, 2.3). Ảnh hưởng: mọi bộ điều khiển và kết quả cũ phải chạy lại (đã xóa sạch); ref.txt mục 1.5 và Bảng 3 đã cập nhật.
- 2026-10-10, phiên bản 3 (người dùng chốt): ca TK đổi tên CALIB; sáu ca TC1-TC6 thay bằng ba ca DRY, SLIP, WEAVE (mục 3.2); hàm tk_* đổi thành calib_*, test_cases thành make_cases, run_test_cases thành run_cases; kết quả đặt trong Result/Controllers/<Ctrl>/{Design,Calib,Cases} với tên file theo quy tắc đặt tên của Tracking/CLAUDE.md; trường dữ liệu TK_* trong data/*.json đổi thành CALIB_*. Cổng, ngưỡng, quy tắc chọn tham số (chạy trên CALIB, nội dung ca không đổi) KHÔNG đổi, nên không bộ nào phải chọn lại tham số; chỉ chấm lại trên ba ca mới. Các mục lịch sử bên dưới giữ tên cũ (TK, TC1-TC6).
```

## Phần B. Phương pháp tìm tham số

```text
==============================================================================================================================================================================================
PHƯƠNG PHÁP TÌM THAM SỐ BỘ ĐIỀU KHIỂN BẰNG surrogateopt TRÊN CA CALIB v2, CHỌN TRÊN NHIỀU SEED
==============================================================================================================================================================================================
Tài liệu này mô tả từng bước, tiến trình, công thức và cơ sở của phương pháp dùng chung để tìm tham số cho các bộ điều khiển của đề tài (Map, PID, MapPID): tìm toàn cục bằng một bộ tối ưu duy nhất (surrogateopt), lấy nhóm 20 thiết kế tốt nhất, chọn lại trên năm seed khác, rồi kiểm và chấm trên các ca kiểm tra. Các con số minh họa lấy từ bộ PID (kết quả trên CALIB v2, ngày 2026-10-18). Những điểm CHƯA CHỐT được đánh dấu [CHƯA CHỐT] và gom lại ở mục 10.

CẬP NHẬT 2026-10-19 (người dùng chốt): phương pháp surrogateopt mô tả ở các mục 5, 6, 7 và 11 KHÔNG CÒN DÙNG. Ba bộ Map, PID, MapPID được chạy lại bằng QUÉT LƯỚI trên CALIB, lọc cổng, chọn trên mặt Pareto, theo kế hoạch chi tiết ở MỤC 13 (cuối tài liệu). Vẫn dùng: mục 3 (biến và hộp, Bảng 2), mục 4 (đánh giá một thiết kế, ràng buộc, seed), mục 8 (calib_margin, DREWS, so cặp). Các mục 5-7, 9-11 giữ lại làm hồ sơ của cách đã thử.

Từ viết tắt dùng trong tài liệu, giải thích một lần ở đây. CALIB: ca mô phỏng dùng để hiệu chỉnh tham số, phiên bản 2 (CALIB v2), 140 s. DREWS: bộ năm ca chấm điểm (DRY đường khô, RAMP đổi vận tốc, SLIP đổi hệ số bám, EDGE vùng cực, WEAVE lái liên tục), chỉ dùng để báo cáo, không bao giờ dùng để chọn tham số. Seed: số khởi tạo bộ sinh nhiễu của cảm biến, cùng một seed cho đúng cùng một chuỗi nhiễu. PM (phase margin, độ dự trữ pha) và GM (gain margin, độ dự trữ độ lợi): hai thước đo độ xa của vòng điều khiển tới mất ổn định, tính trên mô hình tuyến tính. RMS (root mean square): căn bậc hai của trung bình bình phương. RBF (radial basis function): hàm cơ sở xuyên tâm, một họ hàm dùng để nội suy.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
1. Mục đích và phạm vi
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Mỗi bộ điều khiển có một số tham số cần chỉnh: Map có 5 (độ dốc K và hai khâu bù lead–lag), PID có 4 (Kp, Ki, Kd và hằng số lọc Tf), MapPID có 9 (gộp hai nhóm trên). Mỗi bộ tham số cho một lần mô phỏng CALIB tốn khoảng 25–35 s, hàm mục tiêu có nhiễu (do nhiễu cảm biến) và không có đạo hàm. Với 9 biến thì quét lưới cần hàng tỉ tổ hợp, không khả thi, nên cần một bộ tối ưu dùng ít lần thử.

Yêu cầu của phương pháp: (a) cùng một quy trình, cùng ngân sách và cùng cổng cho mọi bộ để so sánh công bằng; (b) kết quả không phụ thuộc vào một seed nhiễu may mắn; (c) có số liệu hội tụ để chứng minh điểm tìm được không phải do may; (d) mọi con số của quy trình có cơ sở hoặc được ghi rõ là lựa chọn của tác giả.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
2. Tiến trình tổng thể
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Quy trình gồm sáu bước, tóm tắt ở Hình 1 và Bảng 1. Bước 2 (đánh giá một thiết kế) được bộ tối ưu ở bước 3 gọi lặp lại ở mỗi lần thử.

  [Hình 1: Tiến trình tìm và chọn tham số. Bước 2 được bước 3 gọi ở mỗi lần thử. | Figures/new/Fig_search_flow.png]

  Bảng 1: Các bước, dữ liệu dùng và số lần mô phỏng CALIB (ví dụ PID)
  Bước | Việc làm | Seed nhiễu | Số lần mô phỏng
  1 | Chuẩn hóa biến, đặt hộp tìm kiếm | không | 0
  2 | Đánh giá một thiết kế: sàng lọc tuyến tính, mô phỏng CALIB, tính R, S, J, e_rel | seed của lệnh gọi | 1 mỗi lần gọi
  3 | Tìm toàn cục: ba chuỗi độc lập, mỗi chuỗi 200 lần thử (PID; Map 250, MapPID 450) | x0000 (PID: 10000) | tối đa 600
  4 | Lấy nhóm top 20 thiết kế khả thi, khác nhau, J nhỏ nhất | x0000 (dùng số đã có) | 0
  5 | Chọn: 20 thiết kế chạy lại trên 5 seed, lấy J trung bình nhỏ nhất | x0001–x0005 (PID: 10001–10005) | 100
  6 | Kiểm độ dư ổn định, rồi chấm các ca DREWS | 99999–99995 | 2 + 5 ca × 5 seed

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
3. Bước 1: Biến thiết kế và hộp tìm kiếm
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Bộ tối ưu làm việc trên biến chuẩn hóa u_i trong khoảng [0, 1]. Mỗi biến thật x_i với cận dưới a_i và cận trên b_i được suy ra theo thang logarit, vì các tham số trải nhiều bậc độ lớn (ví dụ Ki từ 0.1 đến 2000 1/s) và thang logarit đối xử công bằng với mọi bậc. Nhờ chuẩn hóa, cùng một cài đặt của bộ tối ưu dùng được cho mọi bộ điều khiển.

  (1)  x_i = 10^( log10(a_i) + u_i * ( log10(b_i) - log10(a_i) ) )
  [ x_i=10^{\,\mathrm{log}_{10}a_i+u_i\left(\mathrm{log}_{10}b_i-\mathrm{log}_{10}a_i\right)} ]

Hai biến có quy tắc riêng để cho phép giá trị bằng 0: khi u nhỏ hơn 0.01 thì Kd = 0 (bộ PID không có khâu vi phân) và, với MapPID, K = 0 (không còn nhánh Map). Với khâu lead và lag, mã dùng hai biến cho mỗi khâu: không điểm z (rad/s) và tỉ số cực trên không điểm (p/z cho lead, p1/z1 cho lag). Tỉ số bằng 1 nghĩa là khâu đó bị tắt, nên bộ tối ưu có thể tự bỏ lead hoặc lag nếu chúng không có ích.

  Bảng 2: Hộp tìm kiếm của ba bộ điều khiển (thang log trừ khi ghi khác)
  Bộ điều khiển | Biến | Khoảng | Ghi chú
  PID | Kp | 0.001 – 30 | hệ số tỉ lệ
  PID | Ki | 0.1 – 2000 1/s | hệ số tích phân
  PID | Kd | 0 hoặc 0.0001 – 2 s | u < 0.01 cho Kd = 0
  PID | Tf | 1 – 79.6 ms | hằng số lọc của khâu D
  Map | K | 5 – 16 (đổi từ 7 – 16 ngày 2026-10-18) | độ dốc bảng; cận 7 cũ suy ra từ cổng e_rel 5 %; với 10 % hạ xuống 5 (đo cũ: e_rel 45 % ở K 6; lần thử với 0.1 – 16 không có thiết kế khả thi nào trong 250 lần), xem mục 13.2
  Map, MapPID | z | 5 – 500 rad/s | không điểm khâu lead
  Map, MapPID | p/z | 1 – min(300, 3142/z) | cực lead không vượt tần số Nyquist (π/Ts = 3142 rad/s)
  Map, MapPID | z1 | 8 – 120 rad/s | không điểm khâu lag
  Map, MapPID | p1/z1 | từ max(0.1, 3/z1) đến 1 (thang tuyến tính) | giữ p1 từ 3 rad/s trở lên
  MapPID | K | 0 hoặc 0.1 – 16 | u < 0.01 cho K = 0
  MapPID | Kp, Ki, Kd, Tf | như PID | nhánh PID

Cơ sở của các cận: cận trên của Tf là 79.6 ms, bằng 1/(2π × 2 Hz); đây là giá trị mà khâu lọc bậc nhất có độ lợi 0.707 (−3 dB) tại 2 Hz, cận trên của dải người lái đánh lái (0.2 – 2 Hz, Nguyen, Vu, Sename 2025 trích Yong 2019). Cận dưới 1 ms là chu kỳ điều khiển. Các cận còn lại là phán đoán của tác giả dựa trên lưới quét cũ, được mở rộng (hộp rộng) để bộ tối ưu không bị chặn; kết quả chạm cận nào thì được báo cáo (xem bước 6).

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
4. Bước 2: Đánh giá một thiết kế trên CALIB v2
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
4.1. Ca CALIB v2

CALIB v2 là một ca mô phỏng liền dài 140 s, chung cho mọi bộ, mô phỏng người lái vòng hở (góc vô-lăng được định trước, không phụ thuộc bộ điều khiển) trên đường khô (hệ số bám μ = 0.8) trừ một đoạn bậc μ. Tốc độ xe tăng 20, 30, …, 100 km/h (chín khối, mỗi khối một tốc độ). Mỗi khối gồm: bậc thang giữ cua một chiều đi lên ở gia tốc ngang 0.1, 0.2, 0.3 g (mỗi mức 3 s: dốc 1 s, lắng 1 s, đo 1 s cuối), rồi (từ 40 km/h) hai đoạn sin qua 0 ở 0.5 Hz và 1 Hz. Ở khối 60 km/h có thêm bậc hệ số bám μ từ 0.8 xuống 0.35 rồi trở lại. Có 68 cửa sổ đo: 26 cửa sổ tĩnh (static, 1 s cuối của mỗi mức giữ), 26 cửa sổ quá độ (trans), 14 cửa sổ sin (sine) và 2 cửa sổ μ (mu). Giá trị tham chiếu của mô-men vô-lăng T_d,ref(v, a_y) lấy từ Bảng 4 của nguồn tham chiếu (mô-men vô-lăng ưa thích của người lái theo tốc độ và gia tốc ngang). Hình 2 vẽ ca này.

  [Hình 2: Ca CALIB v2: tốc độ, nhãn gia tốc ngang và góc vô-lăng theo thời gian. Vùng xám nhạt: các cửa sổ tĩnh; vùng xám đậm: hai cửa sổ bậc μ. | Figures/matlab/Fig_opt_search_package/Fig_calib_case.png]

Cơ sở: bậc thang góc vô-lăng là phép thử chuẩn của tài liệu EPS (mô-men xác lập sau một bậc góc); sin qua 0 đo vùng chết quanh 0 và việc đổi dấu của trợ lực; bậc μ đo khả năng bù khi hệ số bám đổi. Dưới 40 km/h không có sin vì người lái vòng hở phải đánh 80–144 độ vô-lăng, mô-men quán tính cột lái chi phối nên sai số e_T lên tới 170–560 % T_d,ref với mọi bộ điều khiển (đo ngày 2026-10-17). Kích thích thật là góc vô-lăng, gia tốc ngang chỉ là nhãn để chọn góc.

4.2. Các chỉ tiêu

Sai số bám tại mỗi thời điểm:

  (2)  e_T(t) = T_s(t) - T_d,ref( v(t), a_y(t) )
  [ e_T(t)=T_s(t)-T_{d,ref}\left(v(t),a_y(t)\right) ]

trong đó T_s là mô-men xoắn thanh xoắn (đại lượng đo được, đại diện cho cảm giác ở vô-lăng), v là tốc độ xe và a_y là gia tốc ngang; ở đây T_s, v và a_y là giá trị THẬT của mô phỏng (không phải giá trị đo có nhiễu), để việc chấm không bị sai lệch của cảm biến.

Độ bám R được tính riêng cho ba nhóm cửa sổ W_g (static, dyn = trans + sine, mu), rồi lấy trung bình nhân:

  (3)  R_g = 100 * RMS_{W_g}( e_T ) / mean_{W_g}( |T_d,ref| )
  [ R_g=100\,\dfrac{\mathrm{RMS}_{W_g}(e_T)}{\mathrm{mean}_{W_g}\left(|T_{d,ref}|\right)} ]

  (4)  R = ( R'_static * R'_dyn * R'_mu )^(1/3),   R'_g = max(R_g, 1 %)
  [ R=\left(R'_{static}\,R'_{dyn}\,R'_{mu}\right)^{1/3},\qquad R'_g=\max(R_g,\,1\,\%) ]

Cơ sở: trung bình nhân làm cho giảm cùng một tỉ lệ ở nhóm nào cũng làm R giảm cùng tỉ lệ, nên nhóm lớn (dyn, khoảng 20 %) không nuốt nhóm nhỏ (static, 1–2 %), và cùng dạng không thứ nguyên với J (phương trình 6). Sàn 1 % cho mỗi nhóm tương ứng khoảng hai đến ba bước phân giải của cảm biến mô-men (T_s có độ phân giải 0.01 N·m, tức 0.3–1 % của T_d,ref); sai số dưới mức đó nằm dưới độ phân giải nên không được thưởng. Ngày 2026-10-17, khung TESTCASE chuyển từ trung bình đều bốn nhóm (CALIB v1) sang trung bình nhân ba nhóm này.

Độ ồn S là RMS của mô-men trợ lực T_a sau khi lọc cao qua tần số 5 Hz, trên toàn ca, bỏ 2 s đầu. Trong đó T_a,lp là T_a qua bộ lọc thông thấp bậc nhất tần số cắt f_c = 5 Hz, T_a,lp[k] = T_a,lp[k-1] + a (T_a[k] - T_a,lp[k-1]) với a = dt / (1/(2 pi f_c) + dt) và dt là bước thời gian; phần T_a - T_a,lp là phần dao động nhanh:

  (5)  S = RMS( T_a - T_a,lp )
  [ S=\mathrm{RMS}\left(T_a-T_{a,lp}\right) ]

Cơ sở: dải đánh lái của người là 0.2 – 2 Hz, không quá 5 Hz (Nguyen, Vu, Sename 2025), nên phần T_a dao động nhanh trên 5 Hz không thể do lệnh lái giải thích; chủ yếu là nhiễu cảm biến bị bộ điều khiển khuếch đại.

Hàm mục tiêu là tích của hai chỉ tiêu:

  (6)  J = R * S
  [ J=R\cdot S ]

Cơ sở: J là tích hai đại lượng không thứ nguyên (R tính bằng %, S tính bằng N·m, nhưng tỉ lệ tương đối giữa hai điểm không phụ thuộc đơn vị), nên 1 % êm hơn đổi lấy đúng 1 % bám kém hơn; không có trọng số tự chọn, không phụ thuộc điểm cực trị nên không nhảy khi lưới hay hộp đổi. Cần nhớ: J thưởng cho S nhỏ, nên bộ điều khiển gần như tắt trợ lực cũng có J nhỏ; điều này được chặn bằng các ràng buộc ở mục 4.3 (xem mục 9 về ví dụ).

Sai số xác lập tương đối trên từng cửa sổ tĩnh w, rồi lấy giá trị lớn nhất:

  (7)  e_rel = max_w { 100 * | mean_w( e_T ) | / mean_w( |T_d,ref| ) }
  [ e_{rel}=\max_{w}\ \left\{100\,\dfrac{\left|\mathrm{mean}_w(e_T)\right|}{\mathrm{mean}_w\left(|T_{d,ref}|\right)}\right\} ]

4.3. Ràng buộc

Một thiết kế x chỉ được xem là khả thi khi vector ràng buộc c(x) không dương ở mọi thành phần. Ràng buộc đầu tiên dùng phép sàng lọc tuyến tính trên 68 mô hình tuyến tính hóa của plant (17 tốc độ từ 20 đến 100 km/h × 4 điểm làm việc), tính độ dư pha và độ dư độ lợi của vòng điều khiển; thiết kế không ổn định thì không cần mô phỏng (tiết kiệm 25–35 s).

  (8)  PM = 180 deg + arg L( j w_c )  với |L( j w_c )| = 1;   GM = 1 / |L( j w_180 )|  với arg L( j w_180 ) = -180 deg
  [ \mathrm{PM}=180^\circ+\mathrm{arg}\,L(j\omega_c)\quad\text{với}\quad|L(j\omega_c)|=1,\qquad \mathrm{GM}=\dfrac{1}{|L(j\omega_{180})|}\quad\text{với}\quad\mathrm{arg}\,L(j\omega_{180})=-180^\circ ]

  (9)  | H_lag( j 2 pi 2 Hz ) | = | ( 1 + j w / z1 ) / ( 1 + j w / p1 ) | >= 1/sqrt(2)
  [ \left|H_{lag}(j\,2\pi\cdot 2\,\mathrm{Hz})\right|=\left|\dfrac{1+j\omega/z_1}{1+j\omega/p_1}\right|\ge\dfrac{1}{\sqrt{2}} ]

  (10)  c(x) = [ PM_min - PM,  GM_min - GM,  1/sqrt(2) - |H_lag|,  e_rel - e_max ]  <=  0
  [ c(x)=\left[\mathrm{PM}_{min}-\mathrm{PM},\ \ \mathrm{GM}_{min}-\mathrm{GM},\ \ \tfrac{1}{\sqrt{2}}-|H_{lag}|,\ \ e_{rel}-e_{max}\right]\le 0 ]

Cơ sở và giá trị: (a) PM_min = 30 độ và GM_min = 2: đầu dưới của khoảng khuyến nghị PM 30–45 độ và GM 1.7–4 (Seborg, Edgar, Mellichamp, Doyle, ấn bản 4, mục 14.7); trong mã, Map và MapPID áp 30 độ và 2 ngay lúc tìm, còn PID áp PM lớn hơn 0 và GM từ 1 lúc tìm rồi lọc 30 độ và 2 ở bước 4 (không ảnh hưởng kết quả PID vì nghiệm có PM khoảng 50 độ). (b) Phương trình (9): khâu làm chậm (lag, hoặc bộ lọc của khâu D) không được hạ độ lợi tại 2 Hz xuống dưới −3 dB; không có ràng buộc này thì J giảm đơn điệu khi khâu lag sâu hơn, vì làm chậm hạ S nhanh hơn làm tăng R, tức J thưởng đúng sự chậm trái mục tiêu bám (đo trên Map ở CALIB v1: J giảm 10.6 → 5.1 khi lag sâu dần). (c) e_max = 10 % (người dùng chốt 2026-10-18, đổi từ 5 %): bằng độ chênh nhỏ nhất người lái phân biệt được (JND, just noticeable difference) đo bởi Deborne, Khouri Silva và Kemeny (2014): 10.2 % – 14.8 % theo chiều kim đồng hồ và 12.7 % – 18 % ngược chiều ở 1–5 N·m, đo lúc đứng yên; nghĩa là cổng này chỉ đòi sai số xác lập dưới ngưỡng cảm nhận, không đòi bám sát hơn. Trung thực: ngưỡng được đổi sau khi thấy Map kẹt ở 5 % (mục 13), nên cả ba bộ được tìm lại từ đầu với 10 %.

Hàm mục tiêu và ràng buộc được giao cho bộ tối ưu dạng: cực tiểu log J(x) với c(x) ≤ 0. Lấy logarit để các thiết kế có J khác nhau nhiều bậc không làm lệch mô hình thay thế. Thiết kế bị sàng lọc tuyến tính loại ngay (không mô phỏng) nhận giá trị phạt log 30 và ràng buộc vi phạm.

4.4. Nhiễu cảm biến và seed

Chuỗi cảm biến của mô hình: giá trị thật, cộng nhiễu trắng (độ lệch chuẩn bằng một bước lượng tử, riêng tốc độ xe lấy 0.38 km/h theo phép đo thực), qua bộ lượng tử hóa theo độ phân giải của cảm biến (T_s 0.01 N·m, a_y 0.01 g, tốc độ 1 km/h, góc vô-lăng 0.1 độ) rồi giữ bậc không theo chu kỳ cập nhật (1 ms cho T_s và góc, 10 ms cho tốc độ và a_y). Seed chọn chuỗi nhiễu cho từng lần mô phỏng; không có seed nghĩa là cảm biến lý tưởng, nhưng quy trình này luôn dùng nhiễu.

Mỗi bộ điều khiển có dải seed riêng (PID 10000–19999, Map 0–9999, MapPID 30000–39999): seed đầu dải (x0000) dùng để TÌM, năm seed kế (x0001–x0005) dùng để CHỌN, và năm seed 99999–99995 dùng để CHẤM, chung cho mọi bộ.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
5. Bước 3: Tìm toàn cục bằng surrogateopt
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
5.1. Vì sao chọn surrogateopt

Mỗi lần đánh giá (bước 2) tốn 25–35 s, hàm mục tiêu có nhiễu, không có đạo hàm và có ràng buộc phi tuyến, miền tìm bị chặn bằng hộp. surrogateopt (Global Optimization Toolbox của MATLAB) được thiết kế cho đúng loại bài toán này: hàm tốn thời gian, không cần đạo hàm, hỗ trợ cận và ràng buộc phi tuyến. Phương pháp dựa trên mô hình thay thế bằng RBF của Gutmann (2001) và cách chọn điểm thử của Regis và Shoemaker (2007), trong đó Regis và Shoemaker chứng minh hội tụ xác suất tới cực tiểu toàn cục dưới các điều kiện kỹ thuật nhẹ và so sánh trên 17 bài toán đa cực trị. Các thuật toán khác thường cần nhiều lần thử hơn (thuật toán di truyền, tối ưu bầy đàn) hoặc cần đạo hàm (fmincon); đây là nhận định chung chưa thử trên mô hình của đề tài.

5.2. Cách hoạt động (theo tài liệu MATLAB)

surrogateopt luân phiên hai pha. Pha "dựng mô hình thay thế": thử một số điểm trong hộp (điểm đầu tiên theo dãy gần-ngẫu-nhiên, tức dãy phân bố đều có độ lệch thấp), rồi nội suy các giá trị J bằng RBF bậc ba có phần tuyến tính:

  (11)  s(u) = sum_i lambda_i * |u - u_i|^3 + c^T u + c_0
  [ s(u)=\sum_{i}\lambda_i\,\left|u-u_i\right|^{3}+c^{T}u+c_0 ]

trong đó u_i là các điểm đã thử, hệ số lambda_i, c, c_0 chọn sao cho s đi qua mọi điểm đã thử. Pha "tìm cực tiểu": sinh vài nghìn điểm ngẫu nhiên quanh điểm tốt nhất hiện có (incumbent), chấm điểm từng điểm bằng hàm hợp thành (merit) cân bằng giữa giá trị mô hình thấp và độ xa các điểm đã thử, rồi mô phỏng thật điểm có hàm hợp thành tốt nhất và cập nhật mô hình:

  (12)  S_n(u) = ( s(u) - s_min ) / ( s_max - s_min ),   D_n(u) = ( d_max - d(u) ) / ( d_max - d_min ),   f_merit(u) = w * S_n(u) + ( 1 - w ) * D_n(u)
  [ S_n(u)=\dfrac{s(u)-s_{min}}{s_{max}-s_{min}},\qquad D_n(u)=\dfrac{d_{max}-d(u)}{d_{max}-d_{min}},\qquad f_{merit}(u)=w\,S_n(u)+(1-w)\,D_n(u) ]

trong đó d(u) là khoảng cách từ u tới điểm đã thử gần nhất, và trọng số w quay vòng theo dãy 0.3, 0.5, 0.8, 0.95: w lớn thiên về cực tiểu của mô hình (khai thác), w nhỏ thiên về chỗ chưa thử (khám phá). Theo bảng bộ lấy mẫu của tài liệu MATLAB (bài toán có cận), với w = 0.8 và 0.95, bộ lấy mẫu của surrogateopt dùng các hướng dò kiểu OrthoMADS và kiểu GPS (generalized pattern search) quanh điểm tốt nhất, tức là đã có sẵn một phần tinh chỉnh cục bộ bên trong. Bán kính lấy mẫu bắt đầu bằng 0.2 cỡ hộp, nhân đôi sau ba lần thành công (tối đa 0.8) và giảm một nửa sau max(5, n) lần thất bại; khi mọi điểm mẫu quá gần các điểm đã thử, thuật toán quay lại pha dựng mô hình từ các điểm ngẫu nhiên mới (reset). Với ràng buộc phi tuyến, khi điểm tốt nhất hiện có chưa khả thi thì thuật toán ưu tiên điểm vi phạm ít ràng buộc nhất; khi đã có điểm khả thi thì bỏ qua điểm không khả thi.

Cài đặt trong mã (optimize_pid.m, optimize_map.m, optimize_mappid.m): MinSurrogatePoints = 30, nghĩa là 30 điểm đầu của mỗi chuỗi chỉ dùng để dựng mô hình; MaxFunctionEvaluations bằng mặc định của MATLAB max(200, 50 × số biến) mỗi chuỗi, tức PID 200, Map 250, MapPID 450 (từ 2026-10-18; trước đó 250 cho mọi bộ); không chạy song song bên trong một chuỗi (mỗi chuỗi một tiến trình MATLAB); ghi một dòng csv ở mỗi lần đánh giá và một file checkpoint, nên chạy dở được thì chạy tiếp được.

5.3. Ba chuỗi độc lập

surrogateopt không đảm bảo tìm đúng cực tiểu toàn cục trong số lần hữu hạn, và kết quả phụ thuộc vào các điểm khởi đầu. Vì vậy mỗi bộ điều khiển chạy ba chuỗi độc lập, nghĩa là ba lần chạy surrogateopt hoàn chỉnh, không dùng thông tin của nhau, khác nhau ở 30 điểm khởi đầu: chuỗi 1 dùng thiết kế mặc định của surrogateopt (dãy tất định, lần nào chạy cũng cho đúng 30 điểm đó); chuỗi 2 và 3 tự rút 30 điểm khởi đầu bằng rand(30, n) sau khi đặt rng(1000 + chỉ số chuỗi) (bộ sinh số ngẫu nhiên của MATLAB, cùng hạt giống cho đúng cùng dãy số). Đây là hạt giống của bộ tối ưu, khác hoàn toàn với seed nhiễu cảm biến ở mục 4.4; cả ba chuỗi đều tìm trên cùng seed nhiễu x0000. Nếu không đặt hạt giống riêng thì ba chuỗi sẽ giống nhau và không kiểm chứng được gì (đã gặp ở lần chạy đầu, ghi ở DieuKhien_MapPID.txt F15).

Tiêu chí hội tụ: J tốt nhất của ba chuỗi chênh nhau dưới 3 %. Nếu không đạt thì mỗi chuỗi chạy thêm 150 lần từ checkpoint, tối đa một lần, rồi báo kết quả dù hội tụ hay không (đặt trước khi chạy, KeHoach_ChonNhieuSeed.txt H9).

5.4. Kết quả minh họa (PID)

Hình 3 vẽ kết quả ba chuỗi của PID trên CALIB v2. Ba chuỗi đều có điểm khả thi đầu tiên ở các lần khác nhau (lần 4, 41 và 92: trước đó mọi thiết kế bị loại) và hạ J xuống gần cùng mức: J tốt nhất sau 250 lần là 2.4720, 2.4753 và 2.4540, chênh nhau 0.9 % (dưới ngưỡng 3 %). Các điểm đã thử trên mặt phẳng (S, R) tập trung thành một dải hẹp quanh S ≈ 0.85 N·m, R ≈ 2.9 %.

  [Hình 3: Giai đoạn tìm toàn cục (surrogateopt) của PID, ba chuỗi, lần 1–250. (a) J tốt nhất tính đến lần thử đó. (b) Các thiết kế đã thử trên mặt phẳng (S, R); chấm xám nhạt: vi phạm ràng buộc. | Figures/matlab/Fig_opt_search_package/Fig_surrogateopt.png]

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
6. Bước 4: Nhóm top 20
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Gộp mọi lần đánh giá của ba chuỗi ở seed x0000. Giữ các thiết kế khả thi (có mô phỏng, thỏa mọi thành phần của c, và PM, GM ở bước chọn cuối). Xếp theo J ở seed x0000 từ nhỏ đến lớn và lấy 20 thiết kế "khác nhau": hai thiết kế u và u' coi là khác nhau khi

  (13)  max_i | u_i - u'_i |  >=  delta
  [ \max_{i}\left|u_i-u'_i\right|\ \ge\ \delta ]

Giá trị hiện hành delta = 0.02 [CHƯA CHỐT]: đề xuất nâng lên 0.1 (đặt trước khi thấy kết quả). Lý do: với delta = 0.02, 20 thiết kế top của Map chỉ khác nhau chút ít (K từ 11.2 đến 12.4, z và z1 gần như cố định), tức gần như một thiết kế; khi thiết kế đó trượt cổng ở seed khác thì không còn thiết kế dự phòng. Số 20 là lựa chọn của tác giả: đủ để có vài vùng khác nhau mà vẫn chạy được trên năm seed (100 lần mô phỏng, khoảng một giờ cho một MATLAB).

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
7. Bước 5: Chọn trên 5 seed
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Mỗi trong 20 thiết kế của nhóm top được mô phỏng lại trên CALIB ở năm seed x0001–x0005. Với mỗi thiết kế tính J ở từng seed, trung bình và độ lệch chuẩn mẫu:

  (14)  J_k = R_k * S_k,   J_tb = ( 1/5 ) * sum_{k=1..5} J_k,   sigma_J = sqrt( sum_{k=1..5} ( J_k - J_tb )^2 / ( 5 - 1 ) )
  [ J_k=R_k\,S_k,\qquad J_{tb}=\dfrac{1}{5}\sum_{k=1}^{5}J_k,\qquad \sigma_J=\sqrt{\dfrac{\sum_{k=1}^{5}\left(J_k-J_{tb}\right)^{2}}{5-1}} ]

Cổng: e_rel ≤ e_max ở MỌI seed trong năm seed (không phải ở trung bình). Trong các thiết kế qua cổng, thiết kế được chọn là thiết kế có J_tb nhỏ nhất. Hai thiết kế hòa khi J_tb của nó chênh J_tb nhỏ nhất ít hơn độ lệch chuẩn của nó:

  (15)  J_tb,i - J_tb,min  <  sigma_J,i
  [ J_{tb,i}-J_{tb,min}<\sigma_{J,i} ]

Khi (15) đúng, thiết kế i được coi là hòa với thiết kế tốt nhất; trong nhóm hòa, chọn thiết kế có PM lớn nhất.

Cơ sở: (a) Seed x0000 KHÔNG tính vào trung bình vì nhóm top đã được lọc ra nhờ J thấp ở chính seed đó, nên J ở x0000 lạc quan (thiên lệch chọn lọc); các seed x0001–x0005 chưa từng được dùng để lọc nên cho ước lượng không thiên lệch. (b) Quy tắc hòa dùng độ lệch chuẩn giữa các seed làm thước đo: chênh lệch nhỏ hơn dao động do nhiễu thì không có cơ sở nói thiết kế nào tốt hơn, nên chọn thiết kế có dự trữ ổn định lớn hơn. (c) Tỉ lệ một seed tìm trên năm seed chọn là lựa chọn của tác giả. (d) Đo mức thiên lệch bằng hệ số tương quan hạng Spearman giữa J ở x0000 và J_tb trên 20 thiết kế: giá trị gần 1 nghĩa là chọn trên một seed đủ tốt, gần 0 nghĩa là chọn trên một seed gần như ngẫu nhiên (MapPID trên CALIB v1: 0.43).

Hình 4 vẽ J ở năm seed, trung bình và độ lệch chuẩn của 20 thiết kế PID. Độ lệch chuẩn giữa các seed là khoảng 0.082, tức 3.3 % của J_tb, lớn hơn chênh lệch giữa nhiều thiết kế đứng đầu; thiết kế đứng thứ nhất có J_tb = 2.4797 và PM 49.9 độ, thiết kế đứng thứ tư có J_tb = 2.4821 và PM 50.7 độ; chúng hòa theo (15) nên chọn thiết kế thứ tư vì PM lớn hơn.

  [Hình 4: Giai đoạn chọn của PID: J của 20 thiết kế nhóm top ở năm seed chọn, trung bình ± độ lệch chuẩn, và thiết kế được chọn. | Figures/matlab/Fig_opt_search_package/Fig_selection_5seeds.png]

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
8. Bước 6: Kiểm và chấm
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
8.1. Kiểm độ dư ổn định bằng mô phỏng (calib_margin)

Chạy lại CALIB ở seed x0001 với hai thay đổi, mỗi lần một thay đổi: (a) độ lợi của khâu motor nhân đôi; (b) thêm một trễ thuần 1 ms (một chu kỳ điều khiển) giữa bộ điều khiển và motor.

  (16)  R_gain / R <= 2   và   R_delay / R <= 2
  [ \dfrac{R_{gain}}{R}\le 2\quad\text{và}\quad\dfrac{R_{delay}}{R}\le 2 ]

Mất ổn định được định nghĩa là có tín hiệu không hữu hạn, hoặc R tăng hơn gấp đôi so với lần chạy danh định. Thiết kế không qua thì lấy thiết kế kế tiếp theo thứ tự xếp. Cơ sở: độ dư ổn định phải đo được cho mọi bộ, kể cả bộ không tuyến tính hóa được (SMC, RL), nên dùng chung một phép thử mô phỏng; GM là hệ số mà độ lợi vòng có thể tăng trước khi mất ổn định, và trễ thêm lớn nhất bằng

  (17)  tau_max = PM * pi / ( 180 * w_g )
  [ \tau_{max}=\dfrac{\mathrm{PM}\cdot\pi}{180\,\omega_g} ]

(Seborg và cộng sự, phương trình 14-63). Hệ số 2 và trễ 1 ms là lựa chọn của tác giả: 1 ms bằng một chu kỳ điều khiển, dự phòng cho trễ chưa mô hình hóa (thời gian tính, truyền tin, vòng dòng motor); báo độ nhạy ở các mức khác.

8.2. Báo cáo kèm theo (không phải cổng)

Với thiết kế được chọn: J_tb ± sigma_J, R, S, TV (tổng biến thiên của T_a), e_rel lớn nhất, PM, GM, độ lợi cao tần của vòng điều khiển, tỉ lệ bang-bang (lệnh chạm giới hạn trợ lực), tỉ lệ trợ lực ngược chiều tay người, các cận của hộp mà thiết kế chạm (nếu có), hạng của nó ở seed x0000 và hệ số tương quan hạng của bước 5, vùng tối ưu (các thiết kế nhóm top có J_tb nằm trong 5 % của nhỏ nhất).

8.3. Chấm trên các ca DREWS

Thiết kế được chọn chạy năm ca DREWS ở năm seed 99999–99995 (các seed này không bao giờ dùng để chọn); báo trung bình và độ lệch chuẩn của RMS e_T, S, TV, trợ lực ngược và e_rel lớn nhất của từng ca. Hai bộ A và B được so sánh theo cặp trên cùng seed: với mỗi chỉ tiêu m tính hiệu ở từng seed rồi trung bình và độ lệch chuẩn của hiệu.

  (18)  Delta_k = m_A,k - m_B,k;   | mean( Delta_k ) | < max( 5 % , std( Delta_k ) )
  [ \Delta_k=m_{A,k}-m_{B,k};\qquad \left|\mathrm{mean}(\Delta_k)\right|<\max\left(5\,\%,\ \mathrm{std}(\Delta_k)\right) ]

Nếu bất đẳng thức thứ hai của (18) đúng thì A và B được coi là ngang nhau về chỉ tiêu m, và không nói bộ nào hơn.

Cơ sở: so theo cặp loại bỏ phần dao động chung do cùng chuỗi nhiễu; ngưỡng hòa lấy số lớn hơn giữa 5 % (lựa chọn của tác giả) và độ phân tán giữa các seed. Mọi con số N·m báo cáo được làm tròn về 0.01 N·m, vì độ phân giải cảm biến mô-men là 0.01 N·m; chênh lệch nhỏ hơn mức đó được ghi là "dưới 0.01 N·m", không đưa ra như một số.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
9. Kết quả minh họa và các giới hạn đã biết
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
9.1. Thiết kế PID được chọn (CALIB v2)

  Bảng 3: Thiết kế PID được chọn và các chỉ tiêu (trung bình của năm seed chọn)
  Đại lượng | Giá trị
  Kp | 3.58
  Ki | 117.6 1/s
  Kd | 0.086 s
  Tf | 1.05 ms
  J_tb ± sigma_J | 2.48 ± 0.08
  R (trung bình năm seed) | 2.93 %
  S (trung bình năm seed) | 0.85 N·m
  e_rel lớn nhất (mọi cửa sổ, mọi seed) | 1.82 %
  PM, GM | 50.7 độ, 5.16
  Hạng ở seed tìm | 4 trong 20

Ghi chú: Tf = 1.05 ms sát cận dưới của hộp (1 ms); khoảng 24 % vùng tối ưu nằm trong 5 % của cận dưới (đã nêu ở nhật ký khung Linear), chưa xử lý.

9.2. Ví dụ về kẽ hở của J và vai trò của ràng buộc

Khi bỏ cổng e_rel khỏi quy trình, điểm có J nhỏ nhất của PID trong các lần đánh giá đã có là Kp = 0.001, Ki = 0.1, Kd = 0 (gần như tắt điều khiển): R = 77.6 %, S = 0.011 N·m, J = 0.829 (nhỏ hơn thiết kế được chọn 2.48) nhưng e_rel = 158 %. Nghĩa là J = R·S không tự đảm bảo bám; bám chỉ được bảo vệ bởi cổng e_rel (phần xác lập) và ràng buộc dải lái. Vì vậy cổng e_rel là bắt buộc, và con số e_max cần được chọn có cơ sở (mục 10).

9.3. Giới hạn của phương pháp

(a) surrogateopt không có bảo đảm hội tụ trong số lần thử hữu hạn: bằng chứng hội tụ ở đây là ba chuỗi cùng về J gần nhau (5.4), không phải một chứng minh. (b) Quy trình chỉ khảo sát những thiết kế bộ tối ưu đã thử; mặt Pareto (R, S) vẽ từ các lần đánh giá là mặt "phụ phẩm", dày quanh cực tiểu J và thưa ở hai đầu, không dùng làm bằng chứng so sánh giữa các bộ. (c) Chọn trên CALIB chỉ với các chuỗi nhiễu khác nhau của cùng một ca; không kiểm trên tình huống lái khác (đó là việc của các ca DREWS ở bước 6). (d) Mô hình tuyến tính của sàng lọc chỉ gần đúng; cổng quyết định thật là mô phỏng.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
10. Các điểm chưa chốt và tham số có cơ sở yếu
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Bảng 4: Tham số của quy trình, cơ sở, và trạng thái
  Tham số | Giá trị | Cơ sở | Trạng thái
  Bộ tối ưu | surrogateopt | Hàm tốn thời gian, không đạo hàm, có nhiễu và ràng buộc; Regis và Shoemaker 2007 | Chọn
  Số chuỗi, số lần thử mỗi chuỗi | 3; PID 200, Map 250, MapPID 450 | Ba chuỗi để kiểm hội tụ (chọn của tác giả); số lần thử = mặc định MATLAB max(200, 50 × số biến) | Chốt 2026-10-18
  Số điểm khởi đầu | 30 | Mặc định của MATLAB là max(2n, 20); đặt 30 để mô hình ban đầu đủ điểm | Chọn
  Ngưỡng hội tụ ba chuỗi | 3 % | Chọn của tác giả | Chọn
  e_max (cổng sai số xác lập) | 10 % | Bằng JND nhỏ nhất (Deborne và cộng sự 2014, đo lúc đứng yên); 5 % cũ là một nửa JND, hệ số 1/2 tự chọn | Chốt 2026-10-18, tìm lại cả ba bộ
  Khoảng cách tối thiểu của nhóm top | 0.02 (hiện hành) hoặc 0.1 | Tránh 20 thiết kế gần như trùng nhau | [CHƯA CHỐT]
  Số thiết kế nhóm top | 20 | Chọn của tác giả | Chọn
  Số seed chọn | 5 | Chọn của tác giả; đủ để ước độ lệch chuẩn | Chọn
  PM, GM tối thiểu | 30 độ, 2 | Seborg và cộng sự, mục 14.7 | Chọn
  Độ lợi khâu làm chậm tại 2 Hz | ≥ 0.707 | Dải lái 0.2–2 Hz (Nguyen và cộng sự 2025); −3 dB là định nghĩa băng thông | Chọn
  Độ dư ổn định bằng mô phỏng | độ lợi ×2, trễ 1 ms, R không tăng quá 2 lần | Seborg 14.7; hệ số 2 và 1 ms là lựa chọn của tác giả | Chọn
  Ngưỡng hòa khi so hai bộ | max(5 %, std của hiệu) | 5 % tự chọn; std là độ phân tán thật | Chọn
  Giai đoạn tinh chỉnh cục bộ (patternsearch) | Bỏ | Cải thiện chỉ 0.03–0.7 % (Hình 5, phụ lục), dưới độ lệch chuẩn giữa các seed khoảng 3.3 %; surrogateopt đã có dò cục bộ bên trong | Chốt 2026-10-18: không chạy patternsearch, không viết refine_*.m mới

Đã chốt ngày 2026-10-18: e_max = 10 %, bỏ patternsearch, tìm lại từ đầu cả Map, PID, MapPID (trình tự ở mục 13). Còn [CHƯA CHỐT]: delta của nhóm top và việc thay con số 20 bằng một mốc J (ví dụ mọi thiết kế có J trong 5 % của nhỏ nhất, sau khi loại bản sao); trong lúc chưa chốt, các khung giữ quy tắc hiện hành (20 thiết kế khác nhau, delta = 0.02) và LƯU mọi lần đánh giá để đổi quy tắc sau không cần mô phỏng lại phần tìm. Phải ghi QuyChuan.txt (đã ghi mục 5.3) và KeHoach_ChonNhieuSeed.txt.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
11. Phụ lục: Vì sao không dùng thêm patternsearch
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Phiên bản đầu của quy trình chạy thêm patternsearch (tìm theo mẫu, một bộ tối ưu cục bộ không cần đạo hàm) sau surrogateopt: bắt đầu từ thiết kế khả thi tốt nhất của chuỗi, thử các điểm lân cận theo 2n hướng (tăng và giảm từng biến), lưới ban đầu 0.05 cỡ hộp, nhận ngay điểm tốt hơn đầu tiên, thu nhỏ lưới một nửa khi không có điểm nào tốt hơn, dừng khi lưới dưới 0.02 hoặc hết 60 lần. Trên PID, giai đoạn này làm 26–59 lần đánh giá mỗi chuỗi và chỉ cải thiện J từ 2.4735 xuống 2.4569 (chuỗi 1, 0.7 %), từ 2.4759 xuống 2.4586 (chuỗi 2, 0.7 %) và từ 2.4557 xuống 2.4549 (chuỗi 3, 0.03 %), đều dưới độ lệch chuẩn giữa các seed (khoảng 3.3 %) nên không phân biệt được ở bước chọn. Phần lớn các điểm dò xấu hơn điểm xuất phát (Hình 5). Vì vậy giai đoạn này được bỏ để quy trình gọn hơn (bớt khoảng 140 lần mô phỏng mỗi bộ); các lần đánh giá cũ vẫn được giữ làm bằng chứng.

  [Hình 5: Giai đoạn tinh chỉnh cục bộ (patternsearch) của PID. (a) J của từng lần thử và J tốt nhất tính đến lúc đó. (b) Các điểm dò trên mặt phẳng (S, R) và thiết kế cuối cùng được chọn. | Figures/matlab/Fig_opt_search_package/Fig_patternsearch.png]

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
12. Tài liệu tham khảo
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
[1] R. G. Regis, C. A. Shoemaker (2007). A stochastic radial basis function method for the global optimization of expensive functions. INFORMS Journal on Computing, 19(4), 497–509. doi:10.1287/ijoc.1060.0182
[2] H.-M. Gutmann (2001). A radial basis function method for global optimization. Journal of Global Optimization, 19, 201–227. (Trích theo tài liệu MathWorks; chưa kiểm số DOI.)
[3] M. J. D. Powell (1992). The theory of radial basis function approximation in 1990. Trong W. A. Light (chủ biên), Advances in Numerical Analysis, Volume 2: Wavelets, Subdivision Algorithms, and Radial Basis Functions, Clarendon Press, tr. 105–210. (Trích theo tài liệu MathWorks.)
[4] MathWorks. Surrogate Optimization Algorithm. Global Optimization Toolbox documentation. https://www.mathworks.com/help/gads/surrogate-optimization-algorithm.html (đọc ngày 2026-10-18).
[5] D. E. Seborg, T. F. Edgar, D. A. Mellichamp, F. J. Doyle III. Process Dynamics and Control, 4th Edition, Wiley. Mục 14.7 (dự trữ biên và dự trữ pha, phương trình 14-63).
[6] A. Deborne, M. Khouri Silva, A. Kemeny (2014). Steering wheel torque rendering: measure of driver discrimination capabilities. SAE Technical Paper 2014-01-0447. doi:10.4271/2014-01-0447
[7] Nguyen, Vu, Sename (2025). Combining adaptive neural-fuzzy inference system with field-oriented control strategy for electric power steering system in cars. Advances in Mechanical Engineering. (Dải đánh lái của người 0.2–2.0 Hz, không quá 5 Hz; chưa ghi số tập và trang.)

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
13. KẾ HOẠCH CHẠY LẠI BẰNG QUÉT LƯỚI CHO CẢ BA BỘ (người dùng chốt 2026-10-19, thay kế hoạch surrogateopt ngày 2026-10-18; khung Linear (PID), khung Map và khung MapPID đọc mục này rồi làm đúng theo thứ tự)
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Quyết định của người dùng: (1) BỎ surrogateopt và patternsearch; trở lại ý tưởng ban đầu: quét lưới thuần trên CALIB, lọc bằng cổng, vẽ mặt Pareto (R, S), chọn trên mặt Pareto; (2) quét ĐỦ biến: Map 5 biến (K, z, p/z, z1, p1/z1; không còn g_min và quy tắc "độ lợi cao tần nhỏ nhất"), PID 4 biến (Kp, Ki, Kd, Tf), MapPID 9 biến (5 + 4, quét luân phiên theo khối vì một lưới 9 chiều không mô phỏng nổi); (3) e_max = 10 % (giữ quyết định 2026-10-18); (4) tìm lại từ đầu cả ba bộ, không dùng kết quả cũ nào (kể cả lần chạy surrogateopt với e_max 10 % của khung Linear và khung Map ngày 2026-10-18). Lý do: lưới tất định (cùng lưới cho cùng đáp án), không có biến nào do tác giả khóa sẵn, và quy tắc lưới viết trước, dùng chung cho cả ba bộ, nên số điểm qua cổng ít hay nhiều là do cơ chế (ổn định, cổng e_rel), không do tác giả chọn điểm.

Các số của quy tắc do khung COMMON đề xuất ngày 2026-10-19 (người dùng chưa đổi; muốn đổi thì đổi TRƯỚC khi chạy, không đổi sau khi thấy kết quả): lưới thô 4 mức mỗi biến kể cả hai đầu hộp; lưới mịn lặp 3 mức mỗi biến, bước bắt đầu bằng nửa bước thô và giảm một nửa tới khi dưới 0.02; hòa khi J chênh dưới 3 %; kiểm năm seed chỉ để báo cáo.

13.0. Quy tắc chung cho cả ba khung
- Đầu phiên đọc: mục 13 này, mục 3 (hộp biến, Bảng 2), mục 4 (đánh giá một thiết kế, ràng buộc c1-c4, seed), mục 8 (calib_margin, DREWS) của tài liệu này, QuyChuan.txt mục 5.3, và nhật ký của khung mình. Các mục 5, 6, 7, 11 (surrogateopt, nhóm top 20, chọn trên 5 seed, patternsearch) KHÔNG còn dùng.
- Ghi một mục Lượt vào nhật ký của khung mình TRƯỚC khi chạy (bộ nào, giờ bắt đầu, số điểm lưới thô dự kiến) và SAU mỗi giai đoạn (số điểm đã đánh giá, số điểm mô phỏng thật, số điểm qua cổng, J tốt nhất, thiết kế tốt nhất).
- Không đổi: ca CALIB v2 (140 s, 68 cửa sổ, kể cả cửa sổ 20 km/h), J = R × S, PM_min 30 độ, GM_min 2, độ lợi lag 0.707 tại 2 Hz, e_max 10 %, calib_margin, dải seed (tìm x0000, kiểm x0001-x0005, chấm 99995-99999). Các thứ này chỉ đổi khi người dùng bảo.
- Không quá ba tiến trình MATLAB chạy cùng lúc trên cả máy (RAM). Thứ tự: PID, rồi Map, rồi MapPID (MapPID cần thiết kế đã chọn của PID và Map làm điểm xuất phát). Khung sau chỉ bắt đầu khi khung trước đã xong bước chọn (C). Không dừng hay xóa việc của khung khác.
- Mỗi lần mô phỏng: MATLAB mở với -softwareopengl, TEMP và TMP ở D:/MatlabTemp, Simulink.sdi.clear sau mỗi mô phỏng (hàm *_eval.m đã làm). Chạy nền bằng tools/jobs (job_lib_patient.sh chờ đủ RAM trước khi mở MATLAB và tự chạy lại khi bị dừng); theo dõi ở scratch/jobs/*_status.txt.

13.1. Chuẩn bị chung (khung Linear làm, vì PID chạy trước; khung Map và MapPID dùng lại, không viết lại)
A. Sửa ba hàm đánh giá (mỗi bộ một hàm; các hàm này đã có sàng lọc tuyến tính, mô phỏng CALIB và bộ nhớ đệm csv, nên dùng lại nguyên):
 - Model/Controllers/PIDLag/script/pidlag_eval.m dòng 23: erelMax = 5 thành 10, PMmin = 0 thành 30, GMmin = 1 thành 2 (để PID sàng lọc giống Map và MapPID, không mô phỏng những điểm chắc chắn trượt cổng 30 độ và 2; hàm dùng chung với bộ PIDLag, PIDLag không có trong bài báo nên chấp nhận); sửa chú thích dòng 8-10.
 - Model/Controllers/Map/script/map_opt_eval.m dòng 21: erelMax = 5 thành 10; chú thích dòng 8.
 - Model/Controllers/MapPID/script/mappid_eval.m dòng 24: erelMax = 5 thành 10; chú thích dòng 10.
 Mỗi hàm tính c4 = e_rel - erelMax và GHI c1-c4 vào csv; bước chọn lọc theo các cột này, nên phải sửa ở đây.
B. Viết hai hàm dùng chung trong Model/common/ (tiếng Anh, tên = tên hàm), dùng cho cả ba bộ:
 - grid_search.m: grid_search(spec, workerId, nWorkers). spec gồm: name (tên bộ), n (số biến), u2x (hàm u -> x), evalFcn (hàm đánh giá, gọi evalFcn(x, seed, csvFile)), seed (seed tìm x0000), outDir, tag (tên lần quét, ví dụ 'grid' hoặc 'S1A1'), free (chỉ số các biến được quét), u0 (vector u đầy đủ, giá trị của các biến bị khóa và điểm xuất phát), hStart (bước mịn đầu: 1/6 cho lần quét có lưới thô, 1/12 cho lần quét chỉ có lưới mịn), coarse (true hay false). Mỗi tiến trình ghi một file <Ctrl>_CALIB_<tag>_w<k>_s<seed>.csv (k = workerId).
 - select_pareto.m: gộp mọi file <Ctrl>_CALIB_*_w*_s<seed>.csv của một bộ, lọc, vẽ Pareto, chọn (bước C), ghi <Ctrl>_CALIB_pareto_s<seed>.csv, <Ctrl>_CALIB_pick_s<seed>.csv và hình <Ctrl>_CALIB_pareto_s<seed>.png.
C. Logic của grid_search (viết đúng như sau, không thêm bớt):
 1. Lưới thô (nếu coarse = true): mỗi biến tự do lấy 4 giá trị u = 0, 1/3, 2/3, 1 (hai đầu hộp có mặt, nên các trạng thái "tắt" đều có trong lưới: Kd = 0 ở u = 0, không lead ở p/z: u = 0, không lag ở p1/z1: u = 1, nhánh Map tắt ở K của MapPID: u = 0); các biến bị khóa giữ u0. Số điểm 4^(số biến tự do).
 2. Lưới mịn lặp: tâm c = điểm khả thi (c1-c4 không dương) có J nhỏ nhất trong mọi điểm đã đánh giá của lần quét này; chưa có điểm khả thi thì lấy điểm có tổng phần vi phạm dương của c1-c4 nhỏ nhất. Lưới 3 giá trị c - h, c, c + h cho mỗi biến tự do, cắt về [0, 1], bỏ điểm trùng: tối đa 3^(số biến tự do) điểm. Sau khi đánh giá: nếu tâm mới khác tâm cũ thì lặp lại với cùng h; nếu không đổi thì h = h/2. Dừng khi h < 0.02, hoặc sau 6 lưới mịn, tùy cái nào trước. h bắt đầu bằng hStart.
 3. Mọi điểm (thô và mịn) đánh giá bằng evalFcn: sàng lọc tuyến tính trước (khoảng 0.1 s); chỉ điểm qua sàng lọc mới mô phỏng CALIB (18-75 s). Điểm đã có trong bất kỳ file csv nào của lần quét đó thì không đánh giá lại.
 4. Chia việc cho nhiều tiến trình: trong mỗi lưới (thô, hoặc một lưới mịn), các điểm chưa đánh giá được xếp theo thứ tự cố định (thứ tự của ndgrid), tiến trình k lấy các điểm thứ k, k + nWorkers, k + 2 nWorkers...; xong phần của mình thì CHỜ (kiểm lại mỗi 30 s) tới khi mọi điểm của lưới đó có trong các file csv rồi mới tính tâm cho lưới tiếp theo. Mọi tiến trình tính cùng một tâm vì cùng đọc cùng dữ liệu. Chạy lại sau khi bị dừng: đọc csv, bỏ qua điểm đã có, tiếp tục (resumable).
 5. In một dòng mỗi lưới: tag, loại lưới, h, số điểm, số mô phỏng, số khả thi, J tốt nhất, tâm (dạng x).
D. Logic của select_pareto (bước chọn, chung cho cả ba bộ):
 1. Pool = mọi điểm có mô phỏng (simulated = 1) và c1, c2, c3, c4 đều không dương (tức PM từ 30 độ, GM từ 2, độ lợi lag từ 0.707 tại 2 Hz, e_rel từ 10 % trở xuống trên 26 cửa sổ static của CALIB v2).
 2. Mặt Pareto (R, S): các điểm của pool không bị điểm nào khác của pool trội hơn (điểm khác có R không lớn hơn và S không lớn hơn, ít nhất một nhỏ hơn hẳn).
 3. Chọn: điểm có J = R × S nhỏ nhất (điểm này luôn nằm trên mặt Pareto). Hòa: các điểm Pareto có J từ 1.03 J_min trở xuống coi là ngang nhau (3 % là độ lệch chuẩn giữa các seed của J đo được ở PID, 3.3 %), chọn điểm có PM tuyến tính lớn nhất.
 4. calib_margin ở seed x0001 (độ lợi motor x2, trễ +1 ms, R không tăng quá 2 lần); không qua thì lấy điểm kế tiếp theo J (vẫn trong pool), lặp tới khi qua.
 5. Báo cáo (không đổi điểm chọn): chạy thêm CALIB ở năm seed x0001-x0005 cho điểm được chọn và bốn điểm Pareto có J nhỏ kế tiếp (25 mô phỏng), báo J trung bình, độ lệch chuẩn, e_rel lớn nhất ở mọi seed; nếu điểm được chọn có e_rel vượt 10 % ở seed nào thì GHI RA, không tự đổi điểm, chờ người dùng quyết.
 6. Ghi data/<ctrl>.json trường design (giữ thiết kế cũ trong trường design_emax5 một lần), hình Pareto: mọi điểm mô phỏng (xám), điểm qua cổng (đen), mặt Pareto (đường), điểm chọn (tam giác).
E. Viết tools/jobs/grid_pipeline.sh <ctrl> theo mẫu tools/jobs/map_opt_pipeline.sh: bước kiểm (một lần evalFcn trên một thiết kế đã biết, so với csv cũ đã sao lưu), ba tiến trình grid_search song song (workerId 1, 2, 3, nWorkers 3, cách nhau 150 s), select_pareto, rồi chấm DREWS (load_<ctrl>; run_scoring_seeds('<Ctrl>', 99995:99999)). Mỗi bước có file đánh dấu đã xong trong scratch/jobs để chạy lại bỏ qua bước đã xong.

13.2. Dọn kết quả cũ (mỗi khung làm cho bộ của mình, trước khi chạy)
- Sao lưu rồi xóa trong Result/Controllers/<Ctrl>/Calib_v2/: mọi file <Ctrl>_CALIB_opt*, <Ctrl>_CALIB_ref*, <Ctrl>_CALIB_top*, <Ctrl>_CALIB_best*, <Ctrl>_CALIB_pick*, *_ckpt.mat. Nơi sao lưu: C:/Users/Admin/Desktop/Adaptive-EPS_backup_2026-10-19_<Ctrl>_surrogateopt/. Riêng Map: checkpoint ở D:/MatlabTemp/map_ckpt/ (ngoài repo), sao lưu rồi xóa ở đó.
- Sao lưu rồi xóa các file DREWS ở seed 99995-99999 của bộ đó trong Result/Controllers/<Ctrl>/Cases/ (run_scoring_seeds bỏ qua seed đã có file).
- Xóa các file đánh dấu của các pipeline cũ trong scratch/jobs/ (map_*, mp_*, p_*, pid_* đuôi _done.txt, _chain_*.txt, _failed.txt, _master_*.txt) của bộ đó.
- Sao lưu Model/data/<ctrl>.json (không xóa).

13.3. PID (khung Linear; 4 biến; seed tìm 10000, seed kiểm 10001-10005)
A. Làm 13.1 (sửa ba hàm đánh giá, viết grid_search.m, select_pareto.m, grid_pipeline.sh) và 13.2.
B. Quét: spec name 'PID', n 4, u2x @pid_u2x, evalFcn @(x, s, f) pidlag_eval('PID', x, s, f), seed 10000, tag 'grid', free 1:4, coarse true, hStart 1/6. Lưới thô 4^4 = 256 điểm; mỗi lưới mịn tối đa 81 điểm.
C. Chọn: select_pareto (13.1.D).
D. Chấm: load_pid; run_scoring_seeds('PID', 99995:99999).
E. Ước lượng (35 s mỗi mô phỏng, giả sử khoảng 3/4 số điểm qua sàng lọc): khoảng 250-750 lần đánh giá, khoảng 2-7 giờ cho một MATLAB, khoảng 1-2 giờ với ba tiến trình. Đây là ước lượng, ghi số thật vào nhật ký.
F. Báo: số điểm thô, số lưới mịn và h cuối, số mô phỏng, số điểm qua cổng, thiết kế chọn (Kp, Ki, Kd, Tf), R, S, J, PM, GM, e_rel lớn nhất và cửa sổ của nó, kết quả năm seed (13.1.D.5), biến nào nằm ở đầu hộp (u = 0 hay 1; Tf sát 1 ms là chu kỳ điều khiển, không mở được), hình Pareto.

13.4. Map (khung Map; 5 biến; seed tìm 00000, seed kiểm 00001-00005) [ĐÃ THAY bằng mục 14 ngày 2026-10-21: Map hai biến K, g_min, lưới thô 13 mức; phần dưới chỉ giữ làm hồ sơ]
A. Làm 13.2. Sửa cận dưới của K: 7 thành 5, ở Model/Controllers/Map/script/map_u2x.m dòng 8 và map_x2u.m dòng 6 (hai file phải giống nhau), sửa chú thích đầu map_u2x.m. Cơ sở: cận 7 suy ra từ cổng 5 %; đo cũ e_rel 45 % ở K 6, và lần thử với hộp 0.1-16 không có điểm khả thi nào trong 250 lần, nên dưới 5 gần như chắc chắn không qua cổng 10 %.
B. Quét: spec name 'Map', n 5, u2x @map_u2x, evalFcn @map_opt_eval, seed 0, tag 'grid', free 1:5, coarse true, hStart 1/6. Lưới thô 4^5 = 1024 điểm; mỗi lưới mịn tối đa 243 điểm. Dùng grid_search.m và select_pareto.m của 13.1, không viết lại. KHÔNG dùng select_map.m, select_map_multiseed.m, run_calib_sweep.m, sweep_leadlag.m (cách cũ).
C. Chọn và D. Chấm: như PID, với 'Map' và load_map.
E. Ước lượng: khoảng 1000-2500 lần đánh giá, khoảng 8-20 giờ cho một MATLAB, khoảng 3-7 giờ với ba tiến trình.
F. Báo như PID, thêm: K chọn so với cận 5, lead hay lag có bị tắt (p/z = 1, p1/z1 = 1), e_rel ở cửa sổ static_v20_apos0p18g (lần trước 4.55-5.76 %, chỗ Map kẹt ở cổng 5 %).

13.5. MapPID (khung MapPID; 9 biến = khối A gồm K, z, p/z, z1, p1/z1 và khối B gồm Kp, Ki, Kd, Tf; seed tìm 30000, seed kiểm 30001-30005) [ĐÃ THAY bằng mục 15 ngày 2026-10-22; phần dưới chỉ giữ làm hồ sơ]
A. Làm 13.2. Bắt đầu khi PID và Map đã xong bước chọn (cần hai thiết kế đó).
B. Quét luân phiên theo khối từ HAI điểm xuất phát (mỗi lần quét một khối là một lần gọi grid_search với free = khối đó, các biến còn lại khóa ở u0):
 - S1 "xuất phát từ PID": u0 khối B = pid_x2u của thiết kế PID đã chọn; khối A tắt nhánh Map: u K = 0, u z = 0.5, u p/z = 0, u z1 = 0.5, u p1/z1 = 1. Thứ tự: quét khối A (coarse true, hStart 1/6, tag 'S1A1'), rồi khối B với khối A khóa ở kết quả (coarse true, tag 'S1B1'), rồi khối A (coarse false, hStart 1/12, tag 'S1A2'), rồi khối B (coarse false, hStart 1/12, tag 'S1B2'), cứ thế.
 - S2 "xuất phát từ Map": u0 khối A = mappid_x2u của thiết kế Map đã chọn (5 biến đầu); khối B gần như tắt: u Kp = 0, u Ki = 0, u Kd = 0, u Tf = 0.5. Thứ tự: khối B trước (coarse true, tag 'S2B1'), rồi khối A (coarse true, tag 'S2A1'), rồi B, A (coarse false, hStart 1/12), cứ thế.
 - Dừng một xuất phát khi hai lần quét khối liên tiếp không đổi điểm tốt nhất, hoặc sau tổng cộng 6 lần quét khối (3 vòng), tùy cái nào trước. Mỗi lần quét khối lấy điểm tốt nhất (J nhỏ nhất trong điểm khả thi) của lần quét trước làm u0. Vì mỗi lần quét chỉ giữ hoặc giảm J ở seed tìm, kết quả của S1 không tệ hơn PID và của S2 không tệ hơn Map (gần đúng, vì "PID tắt" là Kp 0.001, Ki 0.1, không đúng bằng 0).
 - spec: name 'MapPID', n 9, u2x @mappid_u2x, evalFcn @mappid_eval, seed 30000. Lưới thô khối A 4^5 = 1024, khối B 4^4 = 256; lưới mịn tối đa 243 và 81.
C. Chọn: select_pareto trên MỌI điểm của cả hai xuất phát (mọi tag). Báo thêm: thiết kế tốt nhất và J của S1 và của S2; nếu chênh từ 3 % trở lên thì báo "có ít nhất hai vùng", chọn theo 13.1.D như thường, không bỏ kết quả xuất phát kia.
D. Chấm: load_mappid; run_scoring_seeds('MapPID', 99995:99999).
E. Ước lượng: mỗi xuất phát khoảng 2500-3500 lần đánh giá; hai xuất phát khoảng 50 giờ cho một MATLAB, khoảng 15-20 giờ với ba tiến trình. Nếu quá lâu, báo người dùng trước khi cắt bớt; không tự giảm số mức lưới.
F. Báo như Map và PID, thêm: nhánh Map có bị tắt không (K = 0), PID có gần như tắt không, lead hay lag có bị tắt, tức thiết kế chọn có suy biến thành Map hay PID thuần không.

13.6. Sau khi cả ba bộ xong (khung COMMON)
So mặt Pareto của ba bộ trên cùng hình (QuyChuan: kết luận chính là so cả mặt Pareto); so cặp Map với PID, Map với MapPID, PID với MapPID trên seed 99995-99999 theo (18) (make_pair_comparisons); báo số điểm đã đánh giá, số mô phỏng thật và số điểm qua cổng của từng bộ (cùng quy tắc lưới, nên khác nhau là do cơ chế); độ nhạy: thiết kế chọn của mỗi bộ có qua e_max 5 % không. Số liệu cũ (lưới tay của bài báo, surrogateopt) không dẫn trong bài; phần phương pháp và kết quả của bài báo chỉ viết lại khi đã có đủ ba bộ.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
14. MAP HAI BIẾN (K, g_min) TRÊN LƯỚI THÔ 13 MỨC, CÙNG PHƯƠNG PHÁP QUÉT VỚI PID (người dùng chốt 2026-10-21, THAY mục 13.4; khung Map đọc mục này rồi làm đúng theo thứ tự)
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

14.0. Lý do và nguyên tắc
Người dùng chốt 2026-10-21 (nhật ký COMMON Lượt 186-196): Map phải được thiết kế như kỹ sư hiệu chỉnh một chiếc xe mới, không biết gì trước: KHÔNG dùng bất kỳ kết quả nào của CALIB v1 hay
của các lần chạy trước (Map K 6 trong map.json, lưới Map5 'grid', TwoParam, TwoParamDense 17 x 17, hàng K = 6, baseline_legacy, cận K 5-16). Map giữ HAI biến quét (K, g_min) như bài báo;
lead-lag bên trong vẫn tổng hợp bằng design_leadlag. Map và PID dùng CÙNG một phương pháp lấy điểm: grid_search.m, thang log trên một hộp rộng đặt theo ý nghĩa vật lý, lưới thô các mức u đều
nhau, lưới mịn ba mức quanh tâm, cùng quy tắc chọn tâm và cùng select_pareto. PID quét bốn biến nên nhiều công sức hơn Map một chút; điều này được chấp nhận và báo số biến của mỗi bộ trong
bài. PID KHÔNG chạy lại (kết quả 2026-10-19 giữ nguyên).
Bốn ràng buộc giữ nguyên cho mọi bộ, chia hai loại. Cổng AN TOÀN: PM >= 30 độ và GM >= 2 trên 68 mô hình tuyến tính, độ lợi khâu lag >= 0.707 tại 2 Hz, calib_margin (R không tăng quá 2 lần
khi độ lợi motor x2 hoặc thêm trễ 1 ms). Cổng CHẤT LƯỢNG: e_rel <= 10 % trên 26 cửa sổ static. Nếu Map không có điểm nào qua cổng chất lượng thì chọn trong các điểm qua đủ cổng an toàn và
báo thẳng là trượt e_rel (do cấu trúc không tích phân); không bao giờ chọn điểm trượt cổng an toàn.

14.1. Biến và hộp (đặt trước, không dựa kết quả)
- K: 1 đến 30, thang log: K = 10^(log10(1) + u (log10(30) - log10(1))) = 30^u. Cùng độ rộng với hộp Kp của PID (1e-3 đến 30 là 4.5 bậc; ở đây 1.5 bậc vì K là độ dốc bản đồ, đơn vị N.m/N.m,
  dưới 1 là trợ lực nhỏ hơn mô-men tay).
- g_min: 0.70711 đến 1, thang log: g_min = 10^(log10(1/sqrt(2)) + u (0 - log10(1/sqrt(2)))). Cận dưới là ràng buộc độ lợi 0.707 tại 2 Hz (Nguyen 2025), cận trên 1 là tắt lag (u = 1 thì
  useLag = false, chỉ còn lead).
- Ts0 (vùng chết) đọc map.json design.Ts0 (0.3 N.m, tham số cấu trúc, không quét); đặc tính tĩnh đọc map.json calibration qua calibrate_map_cached (sinh từ ref.json và plant_limits.json,
  không phải kết quả CALIB).
- Lead-lag bên trong: design_leadlag(Gj, w, K, g_min < 1, [g_min 12.57]) với 68 mô hình (17 tốc độ x 4 điểm làm việc), cận và lưới bên trong giữ nguyên như hiện có (z 5-500, p/z 1.2-300, p
  <= 3142, z1 8-120, p1/z1 0.1-0.9, p1 >= 3; PM >= 45, GM >= 2 với bốn độ dốc). Đây là luật thiết kế, không phải kết quả.

14.2. Đánh giá một cặp (viết Model/Controllers/Map/script/map2_eval.m, dạng map2_eval(x, seed, csvFile) với x = [K, g_min])
1. Tổng hợp lead-lag. Nếu D.ok = 0: ghi một dòng simulated = 0, synth_ok = 0, J = Inf, c1 = c2 = c3 = c4 = Inf, không mô phỏng.
2. Tính ràng buộc tuyến tính ngoài trên 68 mô hình: c1 = 30 - PM, c2 = 2 - GM, c3 = 0.70711 - lagGain2Hz (lagGain2Hz = |(1 + j 12.57/z1)/(1 + j 12.57/p1)|, bằng 1 khi tắt lag). Nếu một trong
   ba > 0: ghi dòng simulated = 0, không mô phỏng.
3. Mô phỏng CALIB v2 seed 0 (calib_run('Model_Map', 0, vars)): R, S, TV, e_rel lớn nhất, rev. Ghi J = R x S (luôn hữu hạn khi đã mô phỏng, KHÁC PID ở chỗ không đặt J = Inf khi trượt e_rel;
   cột c4 = e_rel - 10 đã mang thông tin cổng).
4. calib_margin('Model_Map', 1, vars) (seed 1, như map_grid_spec hiện có): ghi ratio_gain, ratio_delay, pass_margin. Gain trượt thì calib_margin bỏ phép trễ (ratio_delay = NaN), chấp nhận.
   Lý do đo margin ở mọi điểm đã mô phỏng: quy tắc chọn tâm R2 và chọn dự phòng (14.4, 14.5) cần biết điểm nào an toàn; PID không cần vì PID có điểm qua đủ cổng ngay ở lưới thô.
5. Simulink.sdi.clear sau mỗi mô phỏng. Nạp load_map và Map_calibration_override một lần mỗi phiên MATLAB (như mapMargin trong map_grid_spec.m).
- Cột csv, theo thứ tự: K, g_min, seed, J, R_pct, S_Nm, TV, erel_pct, rev_pct, PM_deg, GM, HF, lagGain2Hz, simulated, c1, c2, c3, c4, synth_ok, z, p, z1, p1, ratio_gain, ratio_delay,
  pass_margin, seconds. Hai cột đầu là biến (grid_search và select_pareto đọc theo spec.vn = {'K','g_min'}).

14.3. Lưới
- Lưới thô 13 mức mỗi biến: u = 0, 1/12, 2/12, ..., 1 (13 x 13 = 169 cặp). Lý do viết trong bài: cùng bậc ngân sách lưới thô với PID (4^4 = 256 điểm; Map 13^2 = 169; 7 mức cho 49, 25 mức cho
  625); lưới 13 mức chứa lưới 4 và 7 mức (lồng nhau). KHÔNG viện dẫn dữ liệu của các lần chạy trước để biện hộ con số này.
- Lưới mịn: makeLocalGrid hiện có (tâm cộng trừ h mỗi biến, 3 x 3 = 9 điểm), hStart = 1/24 (bằng nửa bước lưới thô, CÙNG quy tắc với PID: hStart 1/6 bằng nửa bước 1/3), tâm không đổi thì h
  chia đôi, dừng khi h < 0.02 hoặc đủ 6 lớp.
- Sửa Model/common/grid_search.m cho tương thích ngược (PID không đổi hành vi): thêm trường tùy chọn spec.coarseLevels (mặc định [0 1/3 2/3 1]) và spec.centerFcn (mặc định là bestCenter hiện
  có). Kiểm: gọi grid_search với spec PID trên csv PID đã có (mọi điểm đã có trong csv nên không mô phỏng lại) phải in đúng tâm và số liệu cũ; nếu không chắc thì chỉ đọc lại code, KHÔNG chạy lại PID.

14.4. Tâm lưới mịn (spec.centerFcn của Map, viết ở cuối map2_grid_spec.m)
- R1 (giống PID): trong các điểm simulated = 1, c1, c2, c3, c4 <= 0, J hữu hạn: lấy J nhỏ nhất.
- R2 (chỉ khi R1 rỗng): trong các điểm simulated = 1, c1, c2, c3 <= 0, pass_margin = 1: lấy J nhỏ nhất.
- R3 (khi R1 và R2 đều rỗng): dừng, ghi báo cáo vô nghiệm (số cặp tổng hợp hỏng, trượt tuyến tính, trượt margin, ratio_gain nhỏ nhất và cặp đạt nó), không chạy lưới mịn, không chọn, báo người dùng.
- Ghi vào log mỗi lớp: quy tắc nào được dùng (R1 hay R2) và tâm.

14.5. Chọn (select_pareto.m hiện có, không viết lại)
- Nếu có điểm thỏa R1: select_pareto với spec.erelMax = 10 (y như PID).
- Nếu không: select_pareto với spec.erelMax = Inf (chọn trong các điểm qua cổng an toàn tuyến tính; calib_margin xét theo thứ tự J như PID), gắn nhãn "an toàn, trượt e_rel" trong báo cáo và
  trong map.json (trường x_design_note).
- spec.marginFcn của Map2 ĐỌC kết quả margin đã ghi trong csv của điểm đó (không mô phỏng lại); chỉ chạy calib_margin thật nếu điểm không có trong csv. Hòa 3 % thì lấy PM lớn hơn (đã có
  trong select_pareto).
- Năm seed 1-5 chỉ báo cáo (select_pareto đã có bước pareto_check). writeJson = true chỉ sau khi sao lưu map.json (14.7); spec.toDesign trả struct design giống mapDesign trong map_grid_spec.m
  (Ts_ctrl, Ts0, Kmax, lead.z, lead.p, lag.z1, lag.p1; lag tắt thì z1 = p1). Sau khi ghi: load_map rồi test_map phải PASS.

14.6. Tên, thư mục, seed
- spec.name 'Map', spec.vn {'K','g_min'}, spec.n 2, spec.u2x @map2_u2x, spec.x2u @map2_x2u (viết mới, hai file khớp nhau theo 14.1), spec.evalFcn @map2_eval, spec.seed 0, spec.seed0 0,
  spec.seeds 1:5, spec.tag 'grid2', spec.free 1:2, spec.u0 [0.5 0.5], spec.coarse true, spec.coarseLevels (0:12)/12, spec.hStart 1/24, PMfin 30, GMfin 2.
- spec.outDir = fullfile(result_dir('Map', 'Calib'), 'Grid2'): thư mục RIÊNG, vì select_pareto đọc mọi file Map_CALIB_*_w*_s00000.csv trong outDir và sẽ lẫn với lưới Map5 cũ nếu để chung.
- Seed: tìm 00000, margin 00001, báo cáo 00001-00005. KHÔNG chạy DREWS (người dùng sẽ làm DREWS mới sau, 2026-10-21).

14.7. Chuẩn bị
1. Đọc Tracking/CLAUDE.md, nhật ký khung Map (TRẠNG THÁI và lượt cuối), mục này. COMMON đã dừng mọi MATLAB và tiến trình giám sát lúc 2026-10-21 (Lượt 188); kiểm lại không còn tiến trình nào
   trước khi chạy.
2. Sao lưu ra C:/Users/Admin/Desktop/Adaptive-EPS_backup_2026-10-21_Map_truoc_grid2/: toàn bộ Result/Controllers/Map/Calib_v2 và Model/data/map.json. KHÔNG xóa kết quả cũ (giữ làm hồ sơ),
   không dùng chúng làm cache hay để chọn.
3. Kiểm bộ đánh giá (chỉ để bắt lỗi code, không vào lưới): chạy map2_eval cho K = 6.687403049764, g_min = 0.707106781187, ghi ra scratch/map2_eval_check.csv (KHÔNG ghi vào Grid2). Kỳ vọng
   (Map2 dense, cùng luật và cùng CALIB v2): R khoảng 12.42 %, S khoảng 0.4365, e_rel khoảng 28.2 %, ratio_gain khoảng 1.87. Lệch quá 1 % thì dừng, tìm lỗi.
4. Kiểm map2_u2x(map2_x2u(x)) = x và 13 mức K, g_min in ra đúng hộp.

14.8. Chạy (viết tools/jobs/map2_grid_pipeline.sh theo mẫu grid_pipeline.sh và job_lib_patient.sh)
- Bước: check (14.7.3) -> các worker run_map2_grid(id, n) -> select (14.5) -> báo cáo năm seed -> load_map; test_map. KHÔNG chạy run_scoring_seeds (DREWS làm sau). Dấu xong ở scratch/jobs/map2_*; chạy tiếp
  được khi bị dừng (csv từng worker, bỏ qua điểm đã có).
- Số MATLAB: 3; được lên tối đa 5 nếu guard_ram.ps1 giữ RAM dưới 90 %. TEMP và TMP = D:/MatlabTemp. Lỗi heap khi thoát MATLAB vô hại nếu csv đã ghi; lỗi thực thi (không phải từ chối vật lý)
  ghi riêng, chạy lại điểm đó, không coi là trượt cổng.
- Ước lượng (chưa đo): 169 cặp thô, K lớn tổng hợp hỏng nhiều (rẻ, không mô phỏng); mỗi cặp mô phỏng tối đa 4 lần (khoảng 440 s); lưới mịn tối đa khoảng 3 lớp x 9. Khoảng 4-6 giờ với 3
  MATLAB, 3-4 giờ với 5. Ghi số thật vào nhật ký.

14.9. Báo cáo (nhật ký khung Map và một file Result/Controllers/Map/Calib_v2/Grid2/Map_CALIB_grid2_report_s00000.csv)
- Số cặp: thô, mịn, tổng hợp hỏng, trượt tuyến tính, đã mô phỏng, qua e_rel, qua margin, qua cả hai. Quy tắc tâm đã dùng ở mỗi lớp (R1, R2), h cuối.
- Thiết kế chọn: K, g_min, z, p, z1, p1; R, S, J, TV, e_rel lớn nhất và cửa sổ của nó, PM, GM, HF, ratio_gain, ratio_delay; năm seed (trung bình, độ lệch, e_rel lớn nhất); có nằm ở đầu hộp
  không (K = 1 hay 30, g_min = 0.707 hay 1); nhãn đạt đủ cổng hay "an toàn, trượt e_rel".
- Hình Pareto (R, S) của các điểm an toàn, tô màu theo e_rel.
- KHÔNG làm: không chạy MapPID, không sửa PRSM, CALIB, gate hay PID, không dùng csv cũ để chọn. Xong thì báo người dùng và dừng.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
15. MAPPID "CẮM PID VÀO MAP CÓ SẴN" (phương án A, bước đầu của quét luân phiên; người dùng chốt 2026-10-22; khung MapPID chạy trên LAPTOP qua đêm; thay mục 13.5)
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

15.0. Câu hỏi và nguyên tắc
Câu hỏi của bài: một Map có sẵn (đã chọn ở mục 14, an toàn nhưng trượt e_rel) được cắm thêm một vòng PID bám T_d,ref thì đạt gì so với Map đứng một mình và PID đứng một mình. Khối Map (5
tham số) KHÓA đúng bằng map.json design hiện hành (K 6.77455395155, lead z 33.50093752 p 673.2661083, lag z1 28.12757927 p1 10.68848012, Ts0 0.3; ghi 2026-10-22 00:34 bởi khung Map, nhật ký
Map Lượt 460). Chỉ quét khối PID 4 biến (Kp, Ki, Kd, Tf) bằng ĐÚNG phương pháp và hộp của PID (grid_search.m, lưới thô 4 mức, hStart 1/6, tâm R1 như PID, select_pareto erelMax 10, hòa 3 %
lấy PM lớn hơn, calib_margin theo thứ tự J). Đủ bốn cổng (PM >= 30, GM >= 2, lag >= 0.707 tại 2 Hz, e_rel <= 10 %, calib_margin). Đây là bước 1 của quét luân phiên khối (mục 13.5, xuất phát
S2); các bước sau (khóa PID, quét lại khối Map) chưa làm đêm nay. Không dùng kết quả MapPID cũ nào (S1, S2, sáu biến, surrogateopt) làm cache, tâm hay để chọn.

15.1. Biến, hộp, seed
- x = [K, z, p/z, z1, p1/z1, Kp, Ki, Kd, Tf] của mappid_eval (Kaw = Ki/(Kp + K), quy ước sẵn có). Năm biến đầu cố định = map.json design (p/z = p/z của lead, p1/z1 = p1/z1 của lag); spec.free = 6:9.
- Hộp khối PID: đúng hộp trong mappid_u2x (Kp 1e-3-30 log, Ki 0.1-2000 log, Kd 0 hoặc 1e-4-2 log, Tf 1-79.6 ms log) = hộp của PID đứng một mình.
- Kiểm trước: mappid_u2x(u0) phải trả đúng năm tham số Map của map.json (sai lệch tương đối < 1e-9); nếu không thì dừng, sửa, ghi nhật ký.
- Seed: tìm 30000, margin 30001, báo cáo 30001-30005, DREWS v2 99995-99999.

15.2. Thư mục và mã
- outDir = fullfile(result_dir('MapPID', 'Calib'), 'PlugPlay') (thư mục RIÊNG: Calib_v2 gốc còn csv S1A1... của lần cũ, select_pareto đọc mọi file MapPID_CALIB_*_w*_s30000.csv trong outDir).
- Viết run_mappid_plug(workerId, nWorkers): spec như run_mappid_grid nhưng name 'MapPID', tag 'P1B1', free 6:9, u0 từ map.json design (không dùng file pick của Map vì Map ghi ở Calib_v2/Grid2),
coarse true, hStart 1/6, seed 30000. Viết select_mappid_plug(writeJson): như select_mappid_pareto (marginGate, toDesign giữ Kaw = Ki/(Kp + K)) với outDir PlugPlay, bỏ phần báo hai vùng
S1/S2. Ghi mappid.json chỉ sau khi sao lưu bản cũ ra Desktop/Adaptive-EPS_backup_2026-10-22_MapPID_truoc_plug/; sau đó load_mappid và test_mappid phải PASS.
- Không sửa grid_search.m, select_pareto.m, mappid_eval.m, PRSM, CALIB, gate. Nếu buộc phải sửa dùng chung thì phải tương thích ngược và ghi nhật ký.

15.3. Thứ tự chạy (pipeline tools/jobs/mappid_plug_pipeline.sh theo mẫu grid_pipeline.sh, job_lib_patient.sh)
1. check: kiểm 15.1 và chạy mappid_eval một điểm (Map khóa, PID = pid.json design) ghi ra scratch, không ghi vào PlugPlay.
2. grid: các worker run_mappid_plug(id, n). Lưới thô 4^4 = 256 điểm, lưới mịn tối đa 6 lớp x 81 điểm.
3. select: select_mappid_plug(true) (năm seed 30001-30005 chỉ báo cáo).
4. D, mốc không chỉnh: x = [Map khóa, Kp Ki Kd Tf của pid.json design]; mappid_eval seed 30000 + calib_margin seed 30001; ghi Result/Controllers/MapPID/Calib_v2/PlugPlay/MapPID_CALIB_plugD_s30000.csv
(có thể trượt cổng; đó là kết quả, không sửa).
5. C, cắm vào Map khác không chỉnh lại: giữ khối PID của thiết kế vừa chọn, thay khối Map bằng ba Map lấy từ Result/Controllers/Map/Calib_v2/Grid2 (dòng an toàn đã mô phỏng): K 5.4772 g_min
0.7492 (lần chọn đầu), K gần 6.31 g_min 0.7071, và một cặp qua e_rel nhưng trượt margin (J nhỏ nhất trong nhóm đó); lấy z, p, z1, p1 đúng từ csv. Mỗi Map: mappid_eval seed 30000 + calib_margin
seed 30001; ghi MapPID_CALIB_plugC_s30000.csv; không chọn lại.
6. DREWS v2 cho MapPID (mục 15.5).
Dấu xong mỗi bước ở scratch/jobs/mappid_plug_*; chạy tiếp được khi bị dừng (csv từng worker, bỏ qua điểm đã có).

15.4. Vận hành không người (laptop 32 GB, người dùng đi ngủ)
- Số worker: 4; guard_ram.ps1 (giữ 10 % RAM trống) chạy suốt; job_lib_patient.sh chờ RAM và tự chạy lại worker bị guard dừng hoặc chết. TEMP và TMP = D:/MatlabTemp nếu có ổ D, không thì một
thư mục tạm trên ổ có nhiều chỗ trống nhất; Simulink.sdi.clear sau mỗi mô phỏng.
- Tự sửa lỗi: lỗi thực thi (heap native khi thoát, lỗi đọc csv đang ghi, mất worker) thì chạy lại đúng điểm hoặc worker, không coi là trượt cổng; lỗi mã thì sửa đúng chỗ rồi chạy tiếp, ghi
lỗi và cách sửa vào historychat_mappid.md. Mỗi khoảng 30 phút kiểm tiến độ (số điểm csv tăng, MATLAB sống, RAM), nếu đứng yên quá 45 phút thì dừng worker đó và chạy lại.
- Điều kiện dừng thật: không có điểm nào qua đủ cổng sau lưới thô và mịn (báo, không nới cổng); mã dùng chung cần đổi theo cách không tương thích ngược; RAM không đủ cho 1 worker. Khi đó ghi
nhật ký, commit, push, dừng.
- Không đổi cổng, hộp, quy tắc chọn sau khi thấy số.

15.5. DREWS v2 cho MapPID và đồng bộ với PC
- PC chạy khung TESTCASE (Documents/Shared/KeHoach_DREWS_v2.txt); khi ca đã chốt, PC push nhánh auto/drews-v2 có file Documents/Shared/DREWS_v2_LOCKED.txt.
- Laptop làm trên nhánh auto/mappid-plug. Sau bước 5: cứ 15 phút git fetch origin; khi origin/auto/drews-v2 có DREWS_v2_LOCKED.txt thì git merge origin/auto/drews-v2 (các file khác nhau,
không mong có xung đột; có xung đột thì KHÔNG tự giải quyết trong Model/Sim, dừng và báo), rồi load_mappid; run_cases v2 cho 'MapPID' với seed 99995-99999 (đúng lệnh mà KeHoach_DREWS_v2 mục
3.6 và QuyChuan ghi). Chờ tối đa 8 giờ; quá thì bỏ bước này, ghi nhật ký.
- Cuối cùng (và sau mỗi mốc lớn: xong lưới, xong chọn): commit các file mã, json, csv, png kết quả và nhật ký lên nhánh auto/mappid-plug rồi push. Không push lên main; người dùng gộp buổi sáng.

15.6. Báo (nhật ký khung MapPID và Result/Controllers/MapPID/Calib_v2/PlugPlay/MapPID_CALIB_plug_report_s30000.csv)
Số điểm thô, mịn, mô phỏng, qua cổng; thiết kế chọn (Kp, Ki, Kd, Tf, Kaw), R, S, J, TV, e_rel lớn nhất và cửa sổ, PM, GM, HF, ratio_gain, ratio_delay; năm seed; biến ở đầu hộp; so với Map (J
5.30, e_rel 26.0 %) và PID (J 2.486, e_rel 2.18 %) trên CALIB; kết quả D và C; DREWS v2 xong chưa.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
16. THIẾT KẾ CUỐI CHỌN TRÊN MẶT ĐO Ở NĂM SEED CHUNG 99990-99994 (khung PARETO-PC, 2026-10-23; quy tắc ở KeHoachMatlab.txt mục 10.1, viết trước khi có kết quả margin)
Quy tắc (cơ học, giống nhau cho ba bộ): chờ mọi margin xong; dùng mặt đủ cổng nếu còn điểm, nếu rỗng thì dùng mặt an toàn và gắn nhãn "safe, fails e_rel"; trên mặt đó lấy J = R_tb x S_tb nhỏ
nhất (trung bình năm seed), các điểm có J không quá 1.03 J_min coi là hòa và lấy điểm có biên pha tuyến tính PM lớn nhất. Cổng, hộp, lưới, tập dự tuyển, luật dải nhiễu không đổi. Mã:
compare_pareto_common('select'); kết quả: Result/Compare/Pareto_common/ParetoCommon_select.csv và ParetoCommon_select_report.csv.

Số điểm (ứng viên / trong tập theo dải nhiễu / qua e_rel / trên mặt an toàn / trên mặt đủ cổng / trượt margin ở mặt an toàn và đủ cổng): Map 149 / 80 / 17 / 58 / 0 / 20 và 17; PID 168 / 105
/ 60 / 35 / 22 / 0 và 0; MapPID 211 / 118 / 117 / 48 / 48 / 1 và 1. Mặt đủ cổng của Map RỖNG: cả 17 điểm qua e_rel đều trượt calib_margin (nhân đôi độ lợi làm R tăng quá 2 lần), nên Map được
chọn trên mặt an toàn, đúng như đã làm ở mục 14.

Thiết kế cuối. Map (mặt an toàn, nhãn "safe, fails e_rel"): K 6.77455395, g_min 0.707106781, R_tb 12.07 %, S_tb 0.4397 N.m, J 5.308, e_rel lớn nhất 26.2 %; TRÙNG điểm tạm cũ. PID (mặt đủ
cổng): Kp 3.50257675, Ki 111.317364, Kd 0.108116388, Tf 0.00120006484, R_tb 3.00 %, S_tb 0.847 N.m, J 2.539, PM 50.5 độ. MapPID (mặt đủ cổng): khối Map khóa như Map, Kp 1.48352279, Ki
73.68063, Kd 0.0469733968, Tf 0.0020740482, R_tb 2.729 %, S_tb 0.7656 N.m, J 2.0895, PM 39.5 độ.

So với điểm tạm cũ: MapPID tạm cũ có J 2.112 (R_tb 2.664, S_tb 0.7927), nằm trên cả hai mặt, kém điểm mới 1 % (dưới ngưỡng hòa 5 %); PID tạm cũ (Tf 0.00144) KHÔNG ổn định ở seed chung (R vô
hạn ở 3 trên 5 seed, J 18.6, không nằm trên mặt nào) nên được thay bằng điểm cùng Kp, Ki, Kd nhưng Tf 0.0012. Độ nhạy: quy tắc cũ 5 % trên mặt đủ cổng chọn PID R_tb 2.39, S_tb 1.31 và MapPID
R_tb 2.47, S_tb 0.831.

S nhỏ nhất của mặt theo mức R (N.m; ngoặc: bộ có S thấp nhất, "~" là hòa dưới 5 % hoặc dưới độ lệch giữa các seed). Mặt đủ cổng, R_tb tối đa 2.5 / 3 / 4 / 6 / 10 / 14 / 20 %: Map không có
điểm ở mọi mức; PID 1.306 / 0.847 / 0.732 / 0.643 / 0.643 / 0.514 / 0.440; MapPID 0.831 / 0.745 / 0.661 / 0.642 / 0.568 / 0.439 / 0.439; bộ thấp nhất: MapPID, MapPID, MapPID, MapPID ~ PID,
MapPID, MapPID, MapPID ~ PID. Mặt an toàn: Map chỉ có điểm từ R_tb 14 % trở lên (0.429 ở mức 14, 0.404 ở mức 20; các điểm này đều trượt e_rel), còn PID và MapPID như trên.

Kết luận theo QuyChuan 6.3: trong vùng R_tb tới 14 % MapPID nằm dưới PID (êm hơn 10-36 % ở các mức 2.5-4, 10 và 14 %), hòa ở khoảng R 6 %; Map không có điểm nào đạt cổng e_rel nên không so
được trên mặt đủ cổng; trên mặt an toàn Map êm hơn ở R_tb từ 14 % nhưng R_tb khi đó đã gấp 4-5 lần hai bộ kia và e_rel vượt 10 %. Hình: Result/Compare/Pareto_common/ParetoCommon_safe.png và
ParetoCommon_full.png (sao = thiết kế cuối); bảng: ParetoCommon_table_safe.csv và ParetoCommon_table_full.csv.

DREWS v2 trên thiết kế cuối (năm seed chấm 99995-99999, RMS e_T tổng ca DRY / SLIP / WEAVE, N.m): Map 1.163 / 0.501 / 1.452; PID 0.308 / 0.074 / 0.184; MapPID 0.317 / 0.081 / 0.223; S (N.m):
Map 0.200 / 0.187 / 0.245; PID 0.647 / 0.558 / 1.055; MapPID 0.406 / 0.366 / 0.631. Map có e_rel +14.9 % ở DRY v25a0p25r và +23 đến +47 % ở EDGE 0.35-0.38 g (đúng nhãn trượt e_rel). Chỉ báo
cáo, không là cổng. Bản cũ của PID và MapPID nằm ở Result/Controllers/<Ctrl>/Cases_v2/pre_pareto/ (Map không đổi).

Giới hạn (ghi trung thực): (1) margin chỉ đo ở seed 99990 (calib_margin một seed); (2) MapPID đã được quét với khối Map khóa bằng Map tạm cũ; vì Map cuối TRÙNG điểm đó nên MapPID cuối vẫn là
"cắm PID vào đúng Map cuối", nhưng PID chưa được chỉnh lại cùng Map (không quét luân phiên); (3) thiết kế chọn trên năm seed chung nên R_tb, S_tb có sai số lấy mẫu (độ lệch giữa seed: Rsd
0.03-0.09 %, Ssd 0.002-0.004); (4) chỉ các điểm trong lưới và tập dự tuyển đã khóa, không có điểm ngoài lưới; (5) ca DREWS chỉ báo cáo; (6) Map thất bại cổng e_rel và calib_margin ở mọi điểm
qua e_rel, nên kết luận về Map là kết luận trên mặt an toàn.
```
