# Chương 2 (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II). Nguồn nội dung: `viet/draft/ch2/ch2_mix.txt`.

## Hiện trạng (10/12/2026)

- Có `ch2_claude.txt/.docx/.pdf` (b1, 10 trang, 0 vấn đề, 3 330 từ), `ch2_gemini` (b2) và `ch2_mix.txt/.docx/.pdf` (b3, 10/12/2026, khung THESIS: 12 trang, 0 vấn đề, có Hình 2.1-2.4; xem mục b3 cuối file).
- Viết lại theo ý, không bám câu bản Việt (đổi thứ tự trong đoạn, gộp và tách câu, bỏ câu lặp). Giữ đề mục 2.1-2.8, 22 phương trình (2.1)-(2.22): dòng ascii và LaTeX đúng như bản Việt (đã so tự động, trừ chữ "khi" trong (2.17) đổi thành "for"), Bảng 2.1, mọi số mục, số phương trình và trang của nguồn [1], [2], [3], [7], [8], [13], [16], [17], [18], [24]. Dẫn chéo tới Chương 3: "(3.2) in Section 3.1.2" (mục 2.3.3) và "Section 3.4.2" (mục 2.7.2) phải khớp khi Chương 3 viết xong.
- Áp dụng sẵn các sửa nguồn của b3 trước: [13] "proposed by several research groups on the basis of many experiments"; tích phân "the control signal cannot settle"; không thêm ý "đầu ra thay đổi liên tục nhờ quán tính"; "sometimes called PI-D"; khâu trễ pha "does not weaken the phase lead"; "testing on the real vehicle" không dùng, [8] ghi "tuned by experiments on the real car"; [18] "agrees with"; "common rule of thumb"; bước lượng tử "comes from the quantization steps of the signal that generates the target steering torque".
- Bản đồ trợ lực gọi là "static mapping" (không "one-to-one"): bản Việt ‹57› ghi "ánh xạ một-một" nhưng (2.17) có vùng chết nên không một-một. Hỏi người dùng có sửa bản Việt không.

## Hình cần chèn ở b3 (b1 không chèn, nên chưa có câu dẫn "Figure n.n")

Ảnh đã có sẵn trong thư mục này: `Fig_2_1_Column.png`, `Fig_2_2_Tire_force.png`, `Fig_2_3_Lever_arm.png`, `Fig_2_4_Caster.png` (chữ tiếng Anh; Hình 2.1 còn nhãn "Motor", Hình 2.2 mũi tên F_yf ngược chiều khi alpha_f > 0, như bản Việt). Chú thích tiếng Anh lấy lại từ nghĩa chú thích bản Việt (`viet/draft/ch2/ch2_mix.txt`, Hình 2.1-2.4). Vị trí đề nghị (sau lần nhắc đầu tiên, tránh để trống trang):

- Hình 2.1: sau đoạn "Substituting (2.2) into (2.1) ..." ở mục 2.2; thêm câu dẫn "as illustrated in Figure 2.1" vào đoạn lập khối tương đương và dẫn từ mục 2.1 ("see the real unit in Figure 1.1") nếu Hình 1.1 đã chèn.
- Hình 2.2: cuối mục 2.3.1, sau "where $m$ is the total vehicle mass and $g$ is the gravitational acceleration"; thêm "Figure 2.2 shows ..." vào câu đầu mục 2.3.1.
- Hình 2.3: cuối mục 2.3.3, sau đoạn "Beyond the full-sliding angle ..."; thêm câu dẫn "Figure 2.3 compares the point of application and the lever arm at two slip angles" sau (2.12).
- Hình 2.4: ngay sau (2.13); thêm "as shown in Figure 2.4" vào câu "The steering axis leans backward by the caster angle".
- Lần dựng trước (Chương 2 bản cũ) đã dời Hình 2.2 xuống cuối 2.3.1 và Hình 2.4 lên sát (2.13) vì hai hình bị đẩy sang trang sau và để trống 40 % và 57 % trang; áp dụng lại ngay và dựng lại để kiểm.

## Việc kiểm cho b3

- Số phương trình, trang của nguồn lấy theo bản Việt (đã kiểm ở bản gốc `References/`); chưa mở lại.
- Dấu sai lệch: bản Việt (2.19) dùng $e=y_{sp}-y$, còn Chương 3 dùng $e_T=T_s-T_{ref}$ (ngược dấu); không sửa ở đây, ghi nhận để Chương 3.
- `check_repeat` chỉ báo lặp thuật ngữ (shaft, torque, angle, slip...).

## b3 `ch2_mix` (10/12/2026, khung THESIS)

Nền: `ch2_gemini.txt`; dựng bằng script scratchpad `mix2.py` (25 phép thay, mỗi phép phải gặp đúng một lần). Giữ 22 phương trình, Bảng 2.1, đề mục, trích dẫn của bản Gemini.

**Đã đọc lại nguồn gốc** (chữ trích từ PDF trong `References/`): [1] PT (3), (4) và ký hiệu $e_m$, $e_{p0}$, $k_\alpha$, $W$; [2] mục I, II.A (bốn khối, vít me, PT (1)-(8), (10)), III.A-D (PT (15), (16), vùng chết, $K_v$ giảm theo tốc độ, map thực tế cong mượt, hai điều kiện ổn định, thiết kế ở trạng thái đỗ, dự trữ pha > 45°, vị trí khâu trễ pha), IV.A (ma sát Coulomb, PT (32)); [3] tr. 12 (ba cảm biến, ECU, động cơ, hộp giảm tốc); [7] lực thanh răng; [8] bản đồ mục tiêu từ xe có cảm giác lái tốt, chỉnh tốn thời gian trên xe thật; [13] Bảng 4 và tr. 404; [16] PT (2.19)-(2.30), tr. 27-30; [17] PT (3.9), (3.12a), (3.13a) tr. 98 và (4.6)-(4.8) tr. 161, tên các hệ số B, C, D, E; [18] tóm tắt (ba xe, tăng chậm dần theo gia tốc ngang, gần tỉ lệ với tốc độ); [24] tr. 59, 64, 67, 69, 70, 73-77, 80-85. Dẫn chéo "(3.2) in Section 3.1.2", "Section 3.4.2", "Section 1.2", "Section 1.3.3" khớp `ch1_mix`, `ch3_claude`.

| # | Chỗ (bản Gemini) | Sửa | Lý do |
|---|---|---|---|
| 1 | 2.1 | thêm "Figure 1.1 shows a column of this type taken from a car." | Hình 1.1 đã chèn ở ch1 |
| 2 | 2.2 | câu dẫn Hình 2.1, chèn Hình 2.1 sau đoạn (2.2); bỏ mệnh đề "showing directly..." | chèn hình; humanizer (mệnh đề -ing) |
| 3 | 2.2 "leaving variations ... unrepresented" | "so changes in tire–road friction are left out of it" | humanizer |
| 4 | 2.3 "relative to the kingpin steering axis" | "about the steering axis" | từ cần tránh; một tên cho trục quay lái |
| 5 | 2.3.1 | "(Figure 2.2)" ở câu đầu, Hình 2.2 cuối mục | chèn hình |
| 6 | 2.3.2 "at a much smaller slip angle" | "the slip angle at the force peak falls in proportion to μ" | "much" nói quá; tỉ lệ suy trực tiếp từ (2.9)-(2.10): BCD không đổi, B tỉ lệ 1/μ |
| 7 | 2.3.3 "kingpin caster geometry", "at the exact same angle" | "caster geometry of the steering axis", "at the angle given by the same expression" | [17] tr. 98: góc trượt hoàn toàn có cùng biểu thức |
| 8 | 2.3.3 | câu dẫn và Hình 2.3 cuối mục | chèn hình |
| 9 | 2.3.4 | "(Figure 2.4)", Hình 2.4 ngay sau (2.13) | chèn hình |
| 10 | 2.3.4 "Notice that", "road-grip loss", "steep drop" | "The friction coefficient μ enters...", "a loss of tire–road friction", "the drop" | từ cấm "grip"; câu dẫn rỗng |
| 11 | 2.5 "The trend in Table 2.1 agrees with ... rises nearly proportionally with speed" | [18] tả riêng; "Table 2.1 changes in the same directions, although its growth with speed is slower than that" | Bảng 2.1 không tỉ lệ theo tốc độ (0.1 g: 1.0 N·m ở 20 km/h, 2.6 N·m ở 100 km/h) |
| 12 | 2.5 "not the only way ...; benchmark vehicles praised" | "Other studies define the steering-feel reference differently...", "cars with highly rated steering feel [8]", "rack force [7]" | humanizer (not-X); khớp [8], [7] |
| 13 | 2.6 "firmer steering at highway speed [2]" | "the driver needs a large assist torque when parking and less assist when driving fast" | [2] III.A chỉ nói cần ít trợ lực hơn, không nói "lái chắc hơn" |
| 14 | 2.6 "typically employ smoother curves [2] that are tuned by experiments on the real car [8]" | "have a smoother curved shape [2], and tuning them still takes time-consuming tests on real vehicles [8]" | đúng chữ [2], [8]; từ "employ" |
| 15 | 2.6 "Raising this slope ... magnifies sensor noise, making a stabilizing compensator essential [2, Sections I and III]" | bất ổn và rung theo [2, I]; nhiễu nhân theo cùng hệ số (lập luận của luận văn); cần khâu bù [2, III.A] | [2] không nói độ dốc khuếch đại nhiễu; chỉ nói khâu sớm pha tăng độ lợi tần cao (III.D) |
| 16 | 2.6 vị trí khâu trễ pha | thêm [2, Section III.D] | câu lấy từ [2] mà thiếu trích |
| 17 | 2.7.1 "remains the standard feedback law across industrial control" | "is by far the most common control algorithm, and most feedback loops use it or a minor variation of it" | đúng chữ [24, tr. 59] |
| 18 | 2.7.2 "Real controllers rarely use..." | "Expression (2.19) is seldom applied in practice as written..." | đúng chữ [24, tr. 70] |
| 19 | 2.7.2 "known as derivative kick [24, p. 74]" | trích [24] đặt sau quá độ lớn; "an effect often called derivative kick" không trích | [24] không dùng tên "derivative kick"; giữ tên vì ch3 mục 3.4.2 nhắc |
| 20 | 2.7.2 "c=0 ... instead of the full error" | "the derivative term acts on the measured output alone..." | humanizer |
| 21 | 2.7.2 "Typically, T_t sits between" | "It should be larger than T_d and smaller than T_i, and a suggested rule of thumb is..." | đúng chữ [24, tr. 85] |
| 22 | 2.8 câu đầu | "This chapter gathered the background used in the rest of the thesis." | bỏ câu khái quát |

Sau khi sửa: quét từ cấm (không còn), không gạch dài; `check_repeat` chỉ còn thuật ngữ và vài cặp trong chú thích hình. Dựng `ch2_mix.docx/.pdf`: 12 trang, các trang đầy 86-92 % (trang cuối 43 %), 0 vấn đề; đã xem ảnh trang 2, 4, 6, 7 (bốn hình, chú thích không tách). `luanvan_eng` dựng lại: 93 trang, 0 vấn đề.

**Treo, hỏi người dùng:**
- Bản Việt ‹55› cũng nói Bảng 2.1 "tương đồng" với [18] "gần như tỉ lệ thuận với vận tốc"; bảng không tỉ lệ. Có sửa bản Việt không?
- Bản Việt ‹62› gán "khuếch đại nhiễu cảm biến" cho [2, mục I và III]; [2] không nói vậy. Có sửa bản Việt không?
- Bản Việt ‹57› "ánh xạ một-một" (treo từ b1).
- Hình 2.2 mũi tên $F_{yf}$ (treo như bản Việt); nhãn "Motor" trong Hình 2.1 (thuật ngữ đang dùng: motor, khớp bản Anh).
