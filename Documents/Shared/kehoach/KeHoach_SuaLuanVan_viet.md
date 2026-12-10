# Kế hoạch sửa bản tiếng Việt theo phản biện và các lần chạy R0-R6

Lập 10/12/2026 15:20 (khung OVERALL), theo yêu cầu: làm bản tiếng Việt trước, dựa trên các lần chạy mới. Trạng thái: CHƯA SỬA GÌ, chờ người dùng duyệt và chốt mục 5.

**Cập nhật 10/12/2026 16:15 (khung THESIS), người dùng bảo "sửa lại các phần theo trong đó":** đã làm mục 2 cho Tóm tắt, ch1, ch3, ch4, ch5, ch6 và danh mục ký hiệu, theo phương án "Đề xuất" của V1-V5 (V1 a; V2 có; V3 chỉ viết số; V4 chỉ mục 2; V5 chưa đụng bản Anh). Mục 3 làm thành HAI bảng: Bảng 4.8 (CALIB: $c$, trễ) và Bảng 4.9 (ba kịch bản: $c$, trần), sinh bằng `tools/make_table_ch4_sensitivity.py`. Chưa làm: phụ lục (T12, chờ Q3), T14, mục 4. Dựng lại `viet/luanvan` 118 trang, Word 0 vấn đề. Chi tiết từng chỗ sửa ở `chN.md` mục "Sửa theo R1-R6". Sao lưu trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

## 0. Phạm vi, nguồn, nơi sửa

- Bản sửa: `Documents/Thesis/viet/`. Nguồn chương là `viet/draft/chN/chN_mix.txt` (ch1-ch6, sửa lần cuối 08/12, ch6 ngày 06/12), Tóm tắt và Abstract nằm trong `viet/draft/others/others.txt`. Dựng lại bằng `tools/build_thesis.py --lang viet --docs`. Không sửa tay `luanvan.docx`. Số mục của bản Việt trùng bản Anh, nên các mã việc T1-T17, P1-P7 của `KeHoach_SuaPhanBien_eng.md` dùng chung.
- Số liệu mới: `BaoCao_ChayThem_PhanBien_eng.md` (cùng thư mục) và các thư mục `Result/Compare/Review/`, `Result/Verification/RealData/GolfB/Review/`. Số có sẵn từ trước: `Result/Compare/Friction/` (lần chạy $T_f=0$ và phép thử thời gian giữ).
- Bản Việt hiện đã thận trọng hơn bản Anh ở nhiều chỗ. Mục 4.2.5 đã có phép thử $T_f=0$ trên CALIB, mục 4.4 đã ước lượng sai số khi bỏ đoạn bão hòa, mục 4.7 đã nói thứ tự độ ồn không cố định, còn mục 6.2 đã nêu các câu hỏi chưa tách (WEAVE, xung khi $\mu$ phục hồi, độ nhạy theo $c$). Các lần chạy mới trả lời đúng những câu hỏi đó, nên phần lớn việc sửa là thay câu "chưa kiểm chứng" bằng kết quả, và sửa hai lời giải thích bị số mới bác bỏ.
- Quy tắc áp dụng: `Documents/Shared/quytac/QuyTac_LuanVan.md`. Mọi số mới lấy từ file kết quả. Câu viết theo cách làm cuối cùng, không viết kiểu "chạy thêm sau phản biện". Bảng mới sinh từ csv.

## 1. Các lần chạy mới cho biết gì (điểm làm đổi lập luận)

| Mã | Câu hỏi | Kết quả | Hệ quả cho luận văn |
|---|---|---|---|
| R1 | MapPID kém PID ở WEAVE vì bộ hệ số hay vì nhánh bản đồ? | Tắt bản đồ trong MapPID ($M=0$): ở WEAVE sai số tăng 1.9 % so với MapPID, cao hơn PID 13.0 % (5/5 seed), f = 1.18-1.22. Ở SLIP, tắt bản đồ làm sai số tăng 13.1 % (5/5 seed), cao hơn PID 7.9 % | Khoảng kém ở WEAVE do độ lợi nhánh PID nhỏ hơn. Lợi thế ở SLIP do nhánh bản đồ. Hai câu "chưa tách" ở 4.6 và 6.2 thay bằng kết quả |
| R2 | Xung sai số khi $\mu$ phục hồi do khâu tích phân nạp lại chậm? | Ở 87 s: lệnh nằm ở trần trong 75 % (MapPID) và 78 % (PID) số mẫu tới đỉnh, khâu tích phân đạt 90 % mức thay đổi sau 0.055 và 0.069 s, đỉnh tới sau 0.066 s. Ở 66.5 s: đỉnh tới sau 1.21 s, chạm trần khoảng 30 %. Khi $T_f=0$, đỉnh ở cả hai thời điểm tăng gần gấp đôi (MapPID 1.90→3.62 và 3.39→6.06 N·m) | Lời giải thích "khâu tích phân nạp lại chậm" ở 4.5 không được số liệu ủng hộ. Ở 87 s, xung đi cùng lệnh chạm trần. Ở 66.5 s, cơ chế chưa rõ. Ma sát khô làm xung nhỏ đi, đúng với việc PID và MapPID kém đi ở SLIP khi $T_f=0$ |
| R3 | Trễ lớn hơn 1 ms có đổi kết luận? | CALIB seed 99990, trễ 0-10 ms: $\rho_{delay}$ (tỉ số $R$) lớn nhất 1.45 (MapPID, 10 ms), ở 2-3 ms là 1.06-1.10. Thứ hạng $R$ giữ nguyên. $S$ của MapPID tăng 75 %, của PID tăng 29 %; khoảng $S$ MapPID cao hơn PID trên CALIB giãn từ +2.2 % (0 ms) lên +38.6 % (10 ms) | Phép thử 1 ms ở 4.2.3 nay có kết quả ở khoảng trễ đo được trên hệ thử (2.1-2.8 ms, đỉnh 6 ms) và lớn hơn. Câu "chưa bao quát trễ lớn hơn" ở 5.2.4, 6.2 sửa theo |
| R4 | Kết luận phụ thuộc hệ số làm trơn $c$? | CALIB: $e_{rel,max}$ của Map là 6.0, 26.0, 55.5, 75.1 % với $c$ = 30, 100, 300, 1000 s/rad; PID và MapPID dưới 3.1 % ở mọi $c$. Ba kịch bản: $E_{RMS}$ của Map tăng 2-25 % khi $c$ lên 300-1000; tỉ số Map/MapPID 3.7-6.7, thứ hạng không đổi; Δ MapPID so với PID giống danh định | Việc Map không đạt ngưỡng 10 % trên CALIB phụ thuộc trực tiếp vào $c$ (với $c=30$ thì đạt). So sánh trên ba kịch bản không đổi thứ hạng. Mục 3.1.2, 4.2.5, 6.2 phải nói rõ |
| R5 | Trần $T_{a,max}$ ảnh hưởng bao nhiêu? | Trần phẳng 40 N·m: $E_{RMS}$ của PID và MapPID ở STEADY 0.250→0.112, ở SLIP 0.206→0.106 và 0.196→0.104; WEAVE không đổi; Map không đổi. Lợi thế SLIP của MapPID còn −2.0 ± 1.9 % (4/5 seed, tức hòa). Bỏ riêng độ lõm 20-25 km/h: STEADY 0.250→0.152, SLIP và WEAVE không đổi | Khoảng một nửa sai số toàn kịch bản của PID, MapPID ở SLIP và hơn một nửa ở STEADY nằm ở các đoạn chạm trần. Lợi thế SLIP của MapPID gắn với các đoạn này. Mục 4.4, 4.5, 4.7, 6.2 phải nói rõ |
| R6 | Lệch thang giữa hai kênh đo làm chệch nhận dạng Golf? | Bốn phép chia: hệ số thang $k_a$ = 0.85-0.92. Độ cứng nhận dạng chỉ bằng kênh $\gamma$: 51 400 và 50 000 N/rad (S0); hai kênh có $k_a$: 71 500 và 80 300 N/rad. NRMSE $a_y$ (dải 0.1-0.4 g): thông số luận văn 28.6-35.2 %, nhân $k_a$ còn 23.7-27.6 %, nhận dạng lại 16-22 %. NRMSE $\gamma$: thông số luận văn 8.2-11.7 %, nhận dạng chỉ $\gamma$ 7.3-9.1 %. $K_{us}$: luận văn 0.99, nhận dạng lại 1.31-2.13 độ/g | Câu "dự đoán $a_y$ cao hơn khoảng 18 %" có một phần (8-15 %) là lệch thang của kênh đo. Kết luận độ cứng thấp hơn nhiều bộ luận văn giữ nguyên với mọi cách nhận dạng (28-52 %). Trên kênh $\gamma$, thông số luận văn gần ngang bộ nhận dạng lại |

Số có sẵn trước, cũng đưa vào: với $T_f=0$ tỉ số $E_{RMS}$ Map/MapPID là 3.46, 2.32, 3.38 (so với 4.24, 3.51, 6.54); WEAVE quanh tâm của Map đổi từ +9.6 % sang −0.2 % khi bỏ ma sát (`Friction_SSW_whole.csv`, `Friction_SSW_windows.csv`). Phép thử thời gian giữ (`Hold/Map_hold_summary.txt`, 30 km/h, 0.3 g, không nhiễu): độ lệch ở cửa sổ 1 s cuối là 25.4 % khi giữ 2 s, 11.1 % khi giữ 3 s, 5.9 % khi giữ 4 s. Kế hoạch bản Anh ghi "giữ từ 3 s trở lên đạt 5.9 %" là sai: phải là từ 4 s.

## 2. Sửa theo chương

Cột "Nguồn" trỏ mục 1 hoặc mã việc của kế hoạch bản Anh.

### Tóm tắt (`others.txt`)

| Chỗ | Hiện viết | Sửa | Nguồn |
|---|---|---|---|
| Câu kết quả so với Map | "giảm sai số bám của Map thuần từ 3.5 đến 6.5 lần" | Giữ bội số, thêm vế: phần lớn khoảng cách đến từ việc khâu tích phân bù ma sát cột lái và phần bản đồ bị giới hạn độ dốc; phần do hệ số bám giảm nhỏ hơn | Friction, T1 |
| Câu so với PID | "độ ồn thấp hơn nhưng không bám tốt hơn một cách nhất quán" | Giữ, thêm lý do: khi đánh lái nhanh, MapPID kém hơn vì độ lợi nhánh PID nhỏ hơn | R1 |
| Câu Golf | "sai số hiệu dụng ... sau khi nhận dạng độ cứng lốp" | Thêm: hai kênh đo của xe lệch thang nhau, nên độ cứng nhận dạng có sai số theo kênh dùng | R6 |
| Câu PIL | "thứ tự sai số bám không đổi" | Thêm "với trễ đo được của hệ thử" | T11 |

Vẫn một đoạn, không thêm phần trăm (quy tắc Tóm tắt). Abstract tiếng Anh sửa theo khi làm bản Anh.

### Chương 1

| Mục | Sửa | Nguồn |
|---|---|---|
| 1.8, ý 2 | Thêm: khoảng cách với Map chủ yếu do bù ma sát khô và phần bản đồ bị giới hạn độ dốc; khác biệt với PID phụ thuộc kịch bản và gắn với độ lợi nhánh PID, nhánh bản đồ và các đoạn chạm trần trợ lực | R1, R5, Friction |
| 1.8, ý 3 | "củng cố độ tin cậy" đổi thành mức vừa phải: xác thực một phần (cấu trúc lốp và thân xe), độ cứng nhận dạng phụ thuộc kênh đo | R6, T10 |

### Chương 3

| Mục | Sửa | Nguồn |
|---|---|---|
| 3.1.2 (đoạn giải thích $c$) và Bảng 3.2 dòng $c$ | Giữ $c=100$; thêm một câu: kết quả độ nhạy theo $c$ ở mục 4.8 (hoặc mục mới, xem V1) | R4 |
| 3.2.3 (đoạn $T_{a,max}$) | Thêm một câu: trần thấp ở 20-25 km/h là hệ quả của $a_{y,max}<0.4$ g; ảnh hưởng của trần lên chỉ tiêu xét ở mục 4.8 | R5, T8 |
| 3.5.2 | Không đổi phương trình. Đoạn cuối ("khâu bão hòa chỉ tác động trong pha quá độ") thêm: các pha quá độ này chiếm phần lớn sai số toàn kịch bản (dẫn mục 4.4, 4.5) | R5 |
| 3.5.3 | Thêm một câu (T2): trong luận văn, bảng mô-men mục tiêu không khớp bản đồ đã giới hạn độ dốc, nên nhánh PID cấp thêm trợ lực ngay trên đường khô và cảm giác tĩnh của MapPID giống PID | T2 |

### Chương 4

| Mục | Hiện viết | Sửa | Nguồn |
|---|---|---|---|
| 4.2.3 | Phép thử chấp nhận chèn 1 ms trễ | Giữ phép thử. Thêm một câu dẫn tới kết quả trễ 2-10 ms ở mục 4.8 | R3 |
| 4.2.5, đoạn $T_f=0$ | "26.2 % thực chất là độ lệch quá độ tại cửa sổ đo" | Giữ, thêm hai câu: giữ 3 s và 4 s thì độ lệch (bản không nhiễu) còn 11.1 % và 5.9 %; với $c$ = 30, 300, 1000 s/rad thì $e_{rel,max}$ là 6.0, 55.5, 75.1 %. Kết luận: Map không đạt ngưỡng là do thời gian giữ 2 s và cách mô hình hóa ma sát, không phải do bản đồ. Không chọn lại Map | R4, Hold, T5 |
| 4.4, đoạn bão hòa | "nếu tách bỏ đoạn bão hòa ... 0.110 N·m" | Giữ, thêm số kiểm chứng: với trần phẳng 40 N·m, $E_{RMS}$ của PID và MapPID là 0.112 N·m; bỏ riêng độ lõm 20-25 km/h còn 0.152 N·m | R5 |
| 4.5, đoạn vũng nước | "khâu tích phân nạp lại ... luận văn chưa tiến hành thí nghiệm tách biệt" | Thay bằng kết quả R2: ở 87 s, khâu tích phân đổi xong trong khoảng 0.06 s, còn lệnh nằm ở trần trong khoảng 3/4 thời gian tới đỉnh; ở 66.5 s, đỉnh tới sau 1.2 s và cơ chế chưa rõ. Thêm: bỏ ma sát khô làm đỉnh gần gấp đôi | R2 |
| 4.5, câu tổng SLIP | "MapPID giảm $E_{RMS}$ của Map 3.51 lần" | Thêm: khoảng một nửa $E_{RMS}$ của PID và MapPID ở SLIP nằm ở các đoạn chạm trần (trần phẳng 40 N·m: 0.106 và 0.104 N·m) | R5 |
| 4.6, đoạn bậc gãy | "vùng chết kết hợp độ dốc cao ... có xu hướng làm trợ lực đổi theo bậc" | Thay bằng cơ chế ma sát đổi dấu khi vận tốc cột lái đảo chiều; dẫn số $T_f=0$: quanh tâm +9.6 % → −0.2 %, đổi làn khô −76.6 % → −24.3 % | T4, Friction |
| 4.6, đoạn cuối | "Luận văn chưa thực hiện thí nghiệm tách rời nguyên nhân ..." | Thay bằng R1: tắt bản đồ trong MapPID thì sai số WEAVE còn tăng 1.9 % và cao hơn PID 13.0 %, nên khoảng kém do độ lợi nhánh PID nhỏ hơn ($K_p$ 2.08 so với 2.90), không do nhánh bản đồ | R1 |
| 4.7, đoạn đầu | "giảm sai số bám $E_{RMS}$ của Map đi 4.24, 3.51, 6.54 lần" | Thêm tách nguồn sai số của Map: với $T_f=0$ các tỉ số còn 3.46, 2.32, 3.38; phần do hệ số bám đọc ở các cửa sổ thang bám (−1.5, −6.4, −13.9 %) và vũng nước | T3, Friction |
| 4.7, đoạn so với PID | (đã nói SLIP thấp hơn, WEAVE cao hơn) | Thêm nguyên nhân: SLIP nhờ nhánh bản đồ (tắt bản đồ thì sai số tăng 13 %) và lợi thế này còn −2.0 % (hòa) khi bỏ trần; WEAVE do độ lợi | R1, R5 |
| 4.8 | Độ nhạy theo thông số xe | Thêm phần độ nhạy theo giả thiết mô hình và điều kiện thử: một bảng gộp $c$ (R4), trễ (R3), trần (R5) cho ba bộ; vị trí theo V1 | R3, R4, R5 |
| 4.9 | Kết luận chương | Sửa theo các ý trên: nguồn sai số của Map, nguyên nhân khác biệt MapPID và PID, độ bền của thứ hạng theo $c$, trễ, trần | tổng hợp |

### Chương 5

| Mục | Hiện viết | Sửa | Nguồn |
|---|---|---|---|
| 5.1.3 | Nhận dạng đồng thời hai kênh, độ cứng 64 300 và 75 700 N/rad | Giữ cách làm chính, thêm đoạn ngắn: nhận dạng chỉ kênh $\gamma$ cho 51 400 và 50 000 N/rad; thêm hệ số thang $k_a$ cho kênh $a_y$ thì được $k_a$ 0.85-0.92 và 71 500, 80 300 N/rad. Mọi cách và mọi phép chia đều cho độ cứng bằng 28-52 % bộ luận văn | R6 |
| 5.1.4, đoạn hồi quy | "bộ thông số luận văn dự đoán $a_y$ cao hơn thực tế khoảng 18 %" | Thêm: khi nhân $k_a$, NRMSE $a_y$ của thông số luận văn còn 23.7-27.6 %, vẫn cao hơn bộ nhận dạng lại (16-22 %); trên kênh $\gamma$, thông số luận văn gần ngang bộ nhận dạng chỉ $\gamma$ (8.2-11.7 % so với 7.3-9.1 %). Có thể thêm bảng nhỏ bốn phép chia (V3) | R6, T10 |
| 5.1.5 | "bộ thông số này không đại diện cho chiếc xe được đo" | Giữ, nói rõ căn cứ: độ cứng và độ thiếu lái ($K_{us}$ 0.99 so với 1.31-2.13 độ/g) khác ở mọi cách nhận dạng; độ lệch $a_y$ một phần do kênh đo | R6 |
| 5.2.1 | "luận văn xếp phép thử này vào nhóm PIL" | Thêm: vòng thời gian thực có đường truyền nối tiếp bất đồng bộ, khác PIL khóa bước; thêm baud, trình biên dịch, mức tối ưu nếu lấy được từ `PIL/` | T11 |
| 5.2.4, đoạn cuối | "chỉ áp dụng cho mức trễ đo được ... chưa bao quát trường hợp trễ lớn hơn" | Thêm kết quả MIL trễ 2-10 ms (R3): $\rho_{delay}\le1.45$, thứ hạng $R$ không đổi, nhưng khoảng $S$ giữa MapPID và PID trên CALIB giãn rõ từ 8 ms | R3 |
| 5.3 | Kết luận chương | Sửa theo 5.1.5 và 5.2.4 | |

### Chương 6

| Mục | Sửa | Nguồn |
|---|---|---|
| 6.1 ý 3 | Thêm độ nhạy theo $c$ và thời gian giữ | R4, Hold |
| 6.1 ý 4 | Thêm nguồn sai số của Map và nguyên nhân khác biệt MapPID, PID; thêm vai trò của trần | R1, R5, Friction |
| 6.1 ý 5 | Thêm lệch thang hai kênh đo | R6 |
| 6.1 ý 6 | Thêm trễ 2-10 ms trong MIL | R3 |
| 6.1 đoạn "Tóm lại" | Giữ ý chính, thêm: lợi thế so với Map chủ yếu ở phần bù ma sát và phần bản đồ thiếu độ dốc | Friction |
| 6.2 ý 1 | Bỏ câu "$c=100$ chưa qua khảo sát độ nhạy", thay bằng kết quả R4 và giới hạn còn lại (ma sát có vùng dính chưa mô hình hóa; chưa kiểm dao động "hunting" và bộ giải khi $c$ lớn) | R4 |
| 6.2 ý 5 | Thêm số R5: khoảng một nửa sai số toàn kịch bản ở SLIP nằm ở các đoạn chạm trần, và lợi thế SLIP của MapPID phụ thuộc trần | R5 |
| 6.2 ý 7 | Viết lại: WEAVE đã tách được (độ lợi), xung ở 87 s đi cùng chạm trần; còn lại cơ chế ở 66.5 s và việc PID, MapPID kém đi ở SLIP khi $T_f=0$ | R1, R2 |
| 6.2 ý 8 | Thêm: MIL với trễ tới 10 ms giữ thứ hạng $R$; trễ thật trên ECU có nhiều tác vụ chưa thử | R3 |
| 6.2 | Thêm các giới hạn T14 không phụ thuộc lần chạy (buông tay, lệch thang cảm biến $a_y$, $T_{ref}$ tĩnh không sớm pha, lệch giữa Magic Formula và vệt khí nén) nếu V4 đồng ý; giữ số ý gọn | T14 |
| 6.3 hướng 3 | Phép thử $M=0$ đã làm: thay bằng hệ quả của nó (thêm sin chu kỳ ngắn hơn 1 s vào CALIB để chỉnh độ lợi nhánh PID); đổi số hướng nếu cần | R1 |

### Phụ lục, danh mục

- Phụ lục: thêm bảng 68 cửa sổ CALIB và 11 mức STEADY, hoặc bỏ câu hứa mốc thời gian (T12, P6); viết lại B.1, B.2 ở mức thuật toán (Q3 của kế hoạch bản Anh).
- Danh mục ký hiệu: thêm $k_a$ nếu dùng ở 5.1; tách hai nghĩa của $c$ (trọng số đặt và hệ số tanh).

## 3. Bảng và hình mới

| Bảng | Nội dung | Sinh từ |
|---|---|---|
| Bảng 4.8 (mới) | Độ nhạy theo giả thiết: $c$ = 30, 300, 1000 (CALIB $R$, $e_{rel,max}$; ba kịch bản $E_{RMS}$), trễ 0-10 ms ($\rho_{delay}$, $S$), trần phẳng 40 N·m và bỏ độ lõm ($E_{RMS}$, Δ MapPID so với PID) | `R4_CALIB_c.csv`, `R4_summary.csv`, `R3`, `R5_summary.csv` |
| Bảng 5.x (tùy chọn, V3) | Bốn phép chia × năm bộ thông số: NRMSE $a_y$, NRMSE $\gamma$, $k_a$ | `GolfReview_S*_metrics.csv` |

Không thêm hình. Số bảng chương 4 sau Bảng 4.7 không có bảng nào khác, nên không phải đánh số lại. Viết một script nhỏ sinh dòng bảng từ csv (đặt trong `Model/shared/Sim/script/` hoặc `tools/`), không gõ tay.

## 4. Việc của kế hoạch phản biện không do lần chạy (vẫn áp cho bản Việt)

Theo `KeHoach_SuaPhanBien_eng.md` mục 3. Áp cho bản Việt các việc: T6 (câu mục tiêu tự thích ứng, cần P1), T7 (dự trữ pha, cần P5), T9 (chỉ tiêu ồn, cần P3), T12 (phụ lục), T13 (câu Map không chạm giới hạn ở 4.8 so với Bảng 5.5), T15 (câu nhỏ: Valeo, $K_{aw}$, $\dot v\beta$), T16 (hình, dựng lại cho cả hai bản), nhóm 4 hình thức. T1-T5, T8, T10, T11, T14 đã gộp vào mục 2. Phần hậu xử lý P1, P3, P5 là phép tính trên dữ liệu có sẵn, không mô phỏng mới.

## 5. Cần người dùng chốt

- **V1. Vị trí phần độ nhạy mới.** (a) Mở rộng mục 4.8 thành "Độ nhạy theo thông số xe và giả thiết mô hình", thêm Bảng 4.8, không đổi số mục; (b) mục mới 4.9, kết luận chương thành 4.10 (phải sửa các chỗ dẫn "mục 4.9"); (c) đưa vào phụ lục. Đề xuất (a); kết quả nào trả lời một câu hỏi tại chỗ (4.5, 4.6) thì nêu tại chỗ, số đầy đủ ở Bảng 4.8.
- **V2. Tóm tắt.** Có thêm vế "phần lớn khoảng cách do bù ma sát và giới hạn độ dốc" vào câu bội số không? Đề xuất có, vì đó là chỗ phản biện bắt mạnh nhất.
- **V3. Bảng Golf bốn phép chia.** Thêm Bảng 5.x hay chỉ viết số trong đoạn? Đề xuất chỉ viết số trong đoạn (luận văn đã dài).
- **V4. Phạm vi.** Chỉ làm các việc do lần chạy (mục 2), hay làm cả mục 4 (cần thêm P1, P3, P5)? Đề xuất làm mục 2 trước, mục 4 nếu còn thời gian trước 14/12.
- **V5. Bản Anh.** Sau khi bản Việt xong, viết lại các mục đã sửa của bản Anh từ bản Việt (theo quy tắc bản Anh), hay giữ bản Anh như hiện tại?
- Còn treo từ kế hoạch cũ: Q3 (phụ lục B), Q4 (ngành, mã ngành, ngày cam đoan, lý lịch), Q5 (trạng thái bài JSTT), Q6 (câu RL).

## 6. Thứ tự làm (sau khi chốt)

1. Sinh Bảng 4.8 (và bảng Golf nếu V3) từ csv.
2. Sửa theo thứ tự ch4 → ch3 → ch5 → ch6 → ch1 → Tóm tắt, vì số chảy từ chương 4 ra.
3. Dựng lại `viet/luanvan`, kiểm PDF (dẫn chéo mục, bảng, phương trình; chú thích không tách khỏi bảng).
4. Ghi các chỗ sửa vào `chN.md` của từng chương và nhật ký; commit khi được bảo.
5. Bản Anh theo V5.

## 7. Góp ý viết tay của thầy trên bản in (10/12/2026, người dùng chốt; khung OVERALL)

Đã làm:
- Tóm tắt viết lại theo góp ý (tra bản đồ, thân xe quy về một bánh trước và một bánh sau, Map thuần, PID thuần, "Tuy nhiên, MapPID ồn hơn", thêm số; chỉ bàn độ bám). Abstract tiếng Anh viết lại theo đó, 264 từ.
- Phần mở đầu và tóm tắt song ngữ; cấu trúc `viet/draft/` giống `eng/draft/` (`0_phan_mo_dau/`, `abstract/`, `others.txt` dùng `@@INCLUDE`).
- Giữ hết nội dung, không bỏ mục 5.2.
- Đổi tiêu đề: 1.3 "Tình hình nghiên cứu hiện tại"; 2.4 "Mô hình động lực học ngang của thân xe"; 2.5 "Mô-men lái cần thiết"; 3.1 "Mô hình hệ thống"; Chương 4 "Mô phỏng trên MATLAB" (kèm dòng Chương 4 ở mục 1.9).

Còn làm (ghi chú, CHƯA sửa nội dung):
- Tên Chương 5 ĐÃ CHỐT và sửa (11/12): "Đối chiếu với dữ liệu đo và cài đặt trên vi điều khiển" (5.1 "Đối chiếu...", 5.2 "Cài đặt..."). Còn: thân bài bỏ chữ "thực nghiệm kiểm chứng", "xác thực", "kiểm chứng" theo tên mới (1.6.2, 1.7, 1.8, chương 5, chương 6).
- Bỏ HẾT mục "Kết luận chương" (2.8, 3.7, 4.9, 5.3). Mỗi mục cấp hai x.y kết thúc bằng 1-2 câu kết; tiểu mục x.y.z không có câu kết riêng. Ý trong các mục kết luận chương gom vào câu cuối của các mục x.y tương ứng (4.9 rải vào 4.2, 4.4-4.8; 5.3 vào 5.1, 5.2; 2.8, 3.7 chủ yếu tóm tắt nên phần lớn bỏ).
- Thân bài: đồng bộ chữ với tiêu đề mới ("một vết" -> cách nói tự nhiên; mục 2.5 dùng "mô-men lái cần thiết", chương 3 trở đi giữ "mô-men lái mục tiêu" và nói rõ quan hệ hai chữ).
- Bìa: điền chuyên ngành, mã ngành; dời dòng ngày tháng xuống cuối trang.
- Hình 2.4: ghi nguồn trong ngoặc vuông; ký hiệu "d" và chữ "Matlab" chờ người dùng giải thích.
- 5.1.5 "Nhận xét": giữ hay gộp, chờ chốt.
