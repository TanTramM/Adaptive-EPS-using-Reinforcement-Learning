# Kế hoạch slide bảo vệ luận văn (bản 3, 18/12/2026)

**Quy tắc làm slide (font, màu, phong cách, quy trình) nằm ở `Documents/Shared/quytac/QuyTac_PPT.md`; mục 1 dưới đây chỉ là lý do, nếu khác thì theo file đó (font nay là Calibri, theme 03).**

Viết cho: Tân, để duyệt từng phần trước khi dựng slide, và để tập nói.

Nguồn số liệu: `Documents/Thesis/viet/luanvan.txt` (bản đã nộp). Mỗi số trong file này có ghi mục, bảng hoặc hình của luận văn để tra lại. Bản này bỏ hết các số "tính thêm" của bản 2 (góc trượt, vệt lốp ở μ = 0.5, T_r ở 0.1 g), vì chúng chưa có trong luận văn và chưa chạy lại trên mô hình. Bản 1 và bản 2 vẫn còn trong lịch sử git.

---

## 1. Bản cũ hỏng ở đâu, bản này sửa thế nào

**Lỗi font.** Bản cũ dùng Cambria cho tiêu đề và Calibri cho chữ, còn công thức thì vẽ thành ảnh bằng một font khác (STIX). Chữ tiếng Việt có dấu bị vỡ khi mở bằng LibreOffice, và công thức trông lạc kiểu so với chữ xung quanh. Bản mới:
- Dùng một font cho mọi chữ: **Arial**. Font này có đủ dấu tiếng Việt trên mọi máy Windows và trên máy chiếu của trường.
- Công thức gõ bằng **Equation gốc của PowerPoint** (Cambria Math), sửa được trong PowerPoint, cùng cỡ với chữ. Không dùng ảnh công thức nữa.
- Xem thử bằng chính PowerPoint (xuất PDF qua PowerPoint), không dùng LibreOffice.

**Trông như AI làm.** Bản cũ có các dấu hiệu sau: tiêu đề là câu dài đầy số liệu, slide nào cũng có thẻ màu bo góc với vòng tròn đánh số 1, 2, 3, ô "số to" (4.24×, ≤ 10 %) lặp lại khắp nơi, chữ đậm làm nhãn đầu dòng, và chữ dày đặc. Bản mới:
- **Tiêu đề là cụm danh từ ngắn**, như đề mục luận văn ("Mô hình lốp", "Kết quả kịch bản SLIP"). Ý chính của slide nằm trong lời nói, hoặc nhiều nhất một câu ngắn ở cuối slide.
- **Mỗi slide một hình hoặc một bảng là chính.** Chữ trên slide chỉ là từ khóa, tối đa 3–4 dòng. Phần giải thích nằm trong Notes (lời nói).
- **Bỏ thẻ màu, vòng tròn đánh số, ô số to, chữ đậm làm nhãn.** Số quan trọng đặt trong bảng hoặc ghi ngay trên hình.
- **Màu:** nền trắng, chữ đen xám, một màu xanh đậm cho tiêu đề và đường kẻ. Ba bộ điều khiển giữ đúng màu của hình MATLAB trong luận văn: Map xanh dương, PID cam, MapPID xanh lá. Không dùng màu nào khác.
- **Hình lấy từ luận văn** (`Documents/Thesis/viet/draft/chN/`), đặt to. Hình nào chữ trục quá nhỏ khi chiếu thì vẽ lại bằng MATLAB với cỡ chữ lớn hơn (báo trước khi vẽ).

**Cách làm:** dựng từng phần theo mục 3 dưới đây. Xong phần nào thì gửi Tân bản PDF xuất từ PowerPoint, Tân duyệt rồi mới làm phần sau. Mã dựng viết lại bằng Python (`python-pptx`, có sẵn trên PC), không dùng `build.js` của máy cloud nữa.

---

## 2. Mạch trình bày và thời gian

Mạch nói một câu: *bản đồ trợ lực không biết mặt đường nên khi đường trơn thì vô-lăng nhẹ đi; luận văn giữ bản đồ và mắc thêm một nhánh PID song song; để thấy nhánh này có tác dụng thật, em dựng mô hình xe, thiết kế ba bộ điều khiển, chọn tham số cả ba theo cùng một cách, rồi so trên các kịch bản mới.*

| Phần | Nội dung | Slide | Thời gian |
|---|---|---|---|
| A | Vấn đề | 1–3 | 2.0 phút |
| B | Giải pháp đề xuất và cách đánh giá | 4–5 | 1.5 phút |
| C | Mô hình hệ thống | 6–10 | 4.0 phút |
| D | Ba bộ điều khiển | 11–14 | 4.0 phút |
| E | Chọn tham số (hiệu chỉnh) | 15–19 | 4.5 phút |
| F | Đánh giá và kết quả | 20–24 | 4.0 phút |
| G | Các phần chạy thêm | 25–27 | 2.0 phút |
| H | Kết luận | 28–29 | 1.0 phút |
| | **Tổng** | **29 slide** | **23 phút** |

Thứ tự này khác bản 2 ở chỗ: giải pháp MapPID được nêu sớm (phần B), ngay sau vấn đề, để hội đồng biết từ đầu luận văn đề xuất gì. Phần thuật toán (D) quay lại giải thích kỹ MapPID sau khi đã có mô hình.

---

## 3. Từng slide

Quy ước: **Trên slide** là những gì hiện trên màn hình. **Lời nói** là kịch bản gợi ý, viết theo văn nói, đưa vào Notes của slide. Tân sửa lời theo cách nói của mình; con số thì giữ đúng.

### PHẦN A. VẤN ĐỀ

#### Slide 1. Trang bìa (15 giây)
**Trên slide:** logo trường; tên đề tài "Bù trợ lực cho hệ thống trợ lực điện cột lái (C-EPS) trong điều kiện mặt đường thay đổi"; học viên Trầm Minh Tân; GVHD TS. Phùng Thanh Huy; ngành Kỹ thuật Cơ điện tử; tháng 12/2026. Nền trắng, không ảnh.

**Lời nói:** "Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày luận văn về bù trợ lực cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."

#### Slide 2. Hệ thống lái trợ lực điện kiểu cột lái (40 giây)
**Trên slide:**
- Trái: ảnh cụm cột lái (Hình 1.1).
- Phải: một sơ đồ nhỏ vẽ bằng hình khối PowerPoint: `T_s, v → [Bản đồ trợ lực] → T_a`, kèm chú thích "ECU tra bảng theo mô-men thanh xoắn và vận tốc".
- Một dòng dưới: "Không có thông tin về mặt đường."

**Lời nói:** "Trên xe du lịch, động cơ điện của hệ trợ lực thường gắn ngay trên cột lái như ảnh này. Bộ điều khiển đo mô-men trên thanh xoắn, tức lực tay người lái, và vận tốc xe, rồi tra một bảng gọi là bản đồ trợ lực để ra mô-men động cơ cần cấp. Bản đồ này được chỉnh trên xe thật cho đường khô. Điểm em muốn nhấn là bản đồ chỉ biết hai đại lượng đó, nó không biết mặt đường đang khô hay trơn."

#### Slide 3. Trợ lực thừa khi mặt đường trơn (1 phút)
**Trên slide:**
- Giữa: chuỗi nhân quả vẽ bằng hình khối, một hàng ngang: `μ giảm → mô-men phản lực T_r giảm → bản đồ vẫn cấp gần như cũ → mô-men tay lái T_s giảm`.
- Dưới chuỗi: công thức cân bằng tĩnh của cột lái `T_s = T_r − T_a` (3.8).
- Dưới cùng, bảng ba dòng rất gọn về các hướng đã có (Bảng 1.1 rút gọn):

| Hướng đã có | Còn thiếu |
|---|---|
| Đổi bản đồ theo mặt đường [1, 10, 11, 13] | Phải ước lượng μ |
| Phản hồi mô-men thay hẳn bản đồ [7, 8] | Bỏ bản đồ đã chỉnh sẵn |
| PID bám đầu ra bản đồ [3] | Không bám mô-men người lái cần |

**Lời nói:** "Khi xe vào cua, mặt đường đẩy ngược lên cột lái một mô-men phản lực T_r. Ở trạng thái đứng yên, mô-men người lái cảm nhận bằng T_r trừ mô-men trợ lực. Khi đường trơn, T_r giảm. Bản đồ có giảm trợ lực theo, nhưng chỉ bù được một phần, nên mô-men trên tay lái giảm xuống, vô-lăng nhẹ đi bất thường. Hiện tượng này gọi là trợ lực thừa. Người lái ít kinh nghiệm dễ đánh lái quá tay ở khúc cua. Các nghiên cứu trước giải quyết theo ba hướng. Hướng thứ nhất đổi bản đồ theo mặt đường, nhưng phải ước lượng được hệ số bám. Hướng thứ hai dùng phản hồi mô-men để thay hẳn bản đồ, nên bỏ mất phần đã chỉnh sẵn trên xe. Hướng thứ ba có PID nhưng lại bám theo chính đầu ra của bản đồ."

### PHẦN B. GIẢI PHÁP ĐỀ XUẤT

#### Slide 4. Ý tưởng MapPID (50 giây)
**Trên slide:**
- Hình lớn: sơ đồ khối rút gọn của MapPID vẽ lại bằng hình khối (không dùng Hình 3.6 đầy đủ ở đây): nhánh trên `Bản đồ + khâu bù` (giữ nguyên), nhánh dưới `PID` nhận `e_T = T_s − T_ref`, hai nhánh cộng lại ra `T_a,cmd`. Khối `T_ref(v, a_y)` vẽ riêng.
- Ba dòng chữ bên phải:
  - Giữ nguyên bản đồ và khâu bù đã chỉnh
  - Thêm nhánh PID bám mô-men lái mục tiêu T_ref
  - Không cần biết hệ số bám μ

**Lời nói:** "Luận văn đề xuất cấu trúc MapPID. Bản đồ và khâu bù của xe giữ nguyên, vẫn cấp phần trợ lực nền. Em mắc thêm một nhánh PID song song. Nhánh này so mô-men đo trên thanh xoắn với một mô-men lái mục tiêu, là mô-men mà người lái nên cảm nhận ở vận tốc và gia tốc ngang hiện tại. Phần sai lệch nào bản đồ không tự khử được thì khâu tích phân của PID khử. Mục tiêu chỉ cần vận tốc và gia tốc ngang, hai tín hiệu có sẵn trên xe, nên không cần biết hệ số bám."

#### Slide 5. Mục tiêu và cách đánh giá (40 giây)
**Trên slide:**
- Trên: "So sánh ba bộ trên cùng mô hình, cùng cách chọn tham số: **Map** (bản đồ + khâu bù), **PID** (phản hồi thay bản đồ), **MapPID** (đề xuất)." Ba tên viết đúng màu của từng bộ.
- Giữa: chỉ tiêu đạt: `|ε_w| ≤ 10 %` ở các đoạn giữ cua khi μ giảm, không dùng μ. Ghi nguồn: "ngưỡng phân biệt mô-men trên vô-lăng 10.2–18 % [21]".
- Dưới: lộ trình một hàng: `Mô hình → Thiết kế ba bộ → Chọn tham số chung → Đánh giá → Chạy thêm`.

**Lời nói:** "Để biết giữ bản đồ được gì và mất gì, em so MapPID với hai bộ còn lại: Map là bản đồ cộng khâu bù như trên xe hiện nay, PID là phản hồi mô-men thay hẳn bản đồ. Cả ba chạy trên cùng một mô hình và được chọn tham số theo cùng một quy trình. Thước đo chính là độ lệch có dấu giữa mô-men tay lái và mục tiêu, tính theo phần trăm, ở các đoạn giữ cua khi hệ số bám giảm. Bộ nào giữ độ lệch này không quá 10 % thì đạt. Mốc 10 % lấy từ ngưỡng phân biệt mô-men của Deborne: người lái nhận ra chênh lệch từ khoảng 10 đến 18 %, nên 10 % là mức người lái gần như không phân biệt được. Phần còn lại em trình bày theo thứ tự trên màn hình."

### PHẦN C. MÔ HÌNH HỆ THỐNG

#### Slide 6. Sơ đồ tổng thể của đối tượng (50 giây)
**Trên slide:**
- Hình 3.1 chiếm gần hết slide.
- Một dòng dưới: "Vào: góc vô-lăng θ₁, vận tốc v, hệ số bám μ. Bộ điều khiển chỉ đo T_s, v, a_y. Bốn biến trạng thái θ₂, θ̇₂, β, γ."

**Lời nói:** "Đối tượng gồm ba khối nối vòng kín: cột lái, lốp và thân xe. Góc vô-lăng làm xoắn thanh xoắn, trục lái dưới quay làm bánh trước bẻ góc, lốp sinh lực ngang, xe quay vòng. Lực ngang ở bánh trước lại tạo mô-men phản lực đẩy ngược lên cột lái. Hệ số bám chỉ đi vào khối lốp, và từ đó lên tay lái qua mô-men phản lực. Em chọn góc vô-lăng làm đầu vào chứ không phải lực tay. Nếu đặt lực tay làm đầu vào thì mô-men thanh xoắn luôn bằng lực tay, không phụ thuộc trợ lực, và hiện tượng trợ lực thừa sẽ không thấy được. Đổi lại, mô hình chưa có phản xạ của người lái."

#### Slide 7. Cột lái (50 giây)
**Trên slide:**
- Trái: Hình 2.1 (sơ đồ cơ khí cột lái).
- Phải: phương trình (3.1) `J_col θ̈₂ = T_s + T_a − T_r − C_col θ̇₂ − T_f tanh(c θ̇₂)` và (2.2) `T_s = K(θ₁ − θ₂)`.
- Ba dòng thông số: "K = 143.24 N·m/rad, T_f = 2 N·m [2]"; "Chu kỳ riêng 0.174 s, tỉ số cản 0.17"; "Đứng yên: T_s = T_r − T_a".

**Lời nói:** "Phương trình cột lái là cân bằng mô-men trên trục lái dưới: mô-men thanh xoắn và mô-men trợ lực, trừ mô-men phản lực mặt đường, trừ cản nhớt và ma sát khô. Thông số cột lái lấy từ nhận dạng trên xe thật của Lee và cộng sự. Em làm trơn ma sát khô bằng hàm tanh để bộ giải số chạy ổn định. Với bộ thông số này, cột lái có tỉ số cản chỉ 0.17, tức là rất dễ dao động, nên bản đồ phải đi kèm khâu bù. Số hạng ma sát khô lát nữa sẽ giải thích phần lớn sai lệch của Map."

#### Slide 8. Lốp và mô-men phản lực (1 phút 10 giây). Slide quan trọng nhất phần C
**Trên slide:**
- Trái: Hình 2.3 (vệt lốp, mô hình lông bàn chải).
- Phải, ba công thức theo thứ tự: lực ngang Magic Formula với đỉnh `D = μF_z` (2.9); vệt lốp (3.2) `t_p = max(0, t₀ − t₀C_αf|tan α_f| / (3μF_zf))`; mô-men phản lực (3.4) `T_r = (e_c + t_p)F_yf / n_st`.
- Dưới: một dòng ví dụ: "60 km/h, 0.3 g: μ 0.8 → 0.35 thì T_r 7.64 → 6.59 N·m (−13.7 %)" (mục 3.3.4).

**Lời nói:** "Đây là chỗ hệ số bám đi lên tay lái, qua hai đường. Thứ nhất, lực ngang của lốp có đỉnh bằng μ nhân tải, nên đường trơn thì lốp chỉ tạo được ít lực ngang hơn. Thứ hai, lực ngang không đặt đúng tâm bánh mà lệch về phía sau một đoạn gọi là vệt lốp. Khi lốp trượt nhiều, vệt lốp co ngắn lại, và μ nằm ở mẫu số nên đường càng trơn thì vệt lốp co càng nhanh. Mô-men phản lực bằng lực ngang nhân cánh tay đòn, gồm phần cơ khí e_c và vệt lốp. Ví dụ ở 60 km/h, 0.3 g, khi hệ số bám giảm từ 0.8 xuống 0.35 thì mô-men phản lực giảm từ 7.64 xuống 6.59 N·m, tức 13.7 %. Hai kích thước t₀ và e_c do em chọn vì không có số đo của một xe cụ thể, nên ở cuối em có chạy thêm phép thử độ nhạy theo hai đại lượng này."

#### Slide 9. Thân xe, động cơ, cảm biến (40 giây)
**Trên slide:** ba cột chữ thường, không thẻ màu:
- Thân xe: mô hình xe đạp, lực lốp phi tuyến; xe 1573 kg [17]; hợp lệ đến 0.4 g.
- Động cơ: khâu quán tính bậc nhất, τ_m = 1.592 ms [2].
- Cảm biến: nhiễu, lượng tử, chu kỳ cập nhật. Bảng 3.1 thu nhỏ (T_s 0.01 N·m, 1 ms; v 1 km/h, 10 ms; a_y 0.01 g, 10 ms).

**Lời nói:** "Thân xe dùng mô hình xe đạp hai bánh quen thuộc, nhưng lực lốp lấy từ Magic Formula để có giới hạn bám. Động cơ trợ lực là khâu quán tính bậc nhất. Em mô hình hóa cảm biến khá kỹ, có nhiễu, lượng tử hóa và chu kỳ cập nhật, vì nhiễu đo mô-men đi thẳng vào bộ điều khiển. Bộ nào có độ lợi cao thì mô-men trợ lực rung nhiều hơn, và đó là lý do em đo thêm chỉ tiêu độ ồn ở phần sau. Bộ thông số này tổng hợp từ nhiều nguồn, không thuộc một xe cụ thể, nên kết quả định lượng chỉ gắn với mô hình này."

#### Slide 10. Mô-men lái mục tiêu và giới hạn trợ lực (50 giây)
**Trên slide:**
- Trái: Bảng 2.1 dạng bảng màu nhạt (mô-men vô-lăng ưa thích theo v và a_y, 1.0–3.4 N·m, Li và Xia [13]).
- Phải: `T_ref = sgn(a_y) T̂(v, |a_y|)` (3.11), `e_T = T_s − T_ref` (3.13); dòng "T_a,max(v) = nhu cầu lớn nhất trên đường khô + T_f: 5.7–9.8 N·m" (3.17).
- Một dòng dưới: "Dùng chung cho cả ba bộ: dựng bản đồ, giá trị đặt, chấm điểm."

**Lời nói:** "Mô-men lái mục tiêu lấy từ bảng mô-men vô-lăng mà người lái ưa thích theo vận tốc và gia tốc ngang, của Li và Xia. Em thêm điểm 0 ở gia tốc ngang bằng 0 và nội suy thành bảng mịn. Bảng này dùng cho ba việc: dựng bản đồ của Map, làm giá trị đặt cho PID, và chấm điểm cả ba bộ. Giới hạn trợ lực cũng dùng chung, tính bằng nhu cầu lớn nhất trên đường khô cộng thêm ma sát. Một ví dụ để thấy bài toán: ở 60 km/h, khi gia tốc ngang tăng từ 0.1 lên 0.3 g, mục tiêu chỉ tăng từ 2.1 lên 2.8 N·m, trong khi mô-men phản lực tăng từ 2.67 lên 7.64 N·m. Phần chênh này là trợ lực mà bộ điều khiển phải cấp."

### PHẦN D. BA BỘ ĐIỀU KHIỂN

#### Slide 11. Map: dựng bản đồ từ đường khô (1 phút)
**Trên slide:**
- Trái: Hình 3.3 (bản đồ ở 60 km/h).
- Phải, ba bước, mỗi bước một dòng:
  1. Tính ngược trên đường khô: `T_s,cal = T_ref`, `T_a,cal = T_r(μ = 0.8) − T_ref` (3.18–3.19)
  2. Vùng chết 0.3 N·m, trần độ dốc `K_max = 6.77` (3.20)
  3. Khâu bù sớm – trễ pha `τ_out ẏ + y = τ_in ẋ + x` (3.22), độ lợi tĩnh bằng 1

**Lời nói:** "Bản đồ được dựng bằng cách tính ngược trên đường khô: ở mỗi vận tốc và gia tốc ngang, muốn tay lái đúng bằng mục tiêu thì động cơ phải cấp T_r trừ T_ref. Nối các điểm đó lại là ra bản đồ, chính là các chấm trên hình. Nhưng độ dốc của bản đồ cũng là độ lợi của vòng kín. Độ dốc tự nhiên cần tới 7.87 đến 16.22, quá lớn, vòng kín sẽ dao động và khuếch đại nhiễu. Vì vậy bản đồ bị chặn ở độ dốc tối đa K_max, chọn được là 6.77, nên ở tải lớn bản đồ cấp thiếu, là vùng tô màu trên hình. Sau bản đồ là khâu sớm pha để cột lái bớt dao động và khâu trễ pha để bớt nhiễu. Cả hai có độ lợi tĩnh bằng 1 nên không đổi bản đồ ở trạng thái xác lập."

#### Slide 12. Vì sao Map không khử được trợ lực thừa (1 phút)
**Trên slide:**
- Trái: công thức lớn (3.24) `ΔT_s = ΔT_r / (1 + s̄)`, `0 ≤ s̄ ≤ K_max`.
- Dưới công thức: bảng hai cột nhỏ, ví dụ 60 km/h, 0.3 g, μ 0.8 → 0.35 (mục 3.3.4): ΔT_r = −1.047 N·m; bản đồ bù 85 %; ΔT_s = −0.158 N·m (−5.6 % mục tiêu).
- Phải: Hình 3.4 (T_s xác lập của Map ở ba μ).

**Lời nói:** "Lấy hiệu hai trạng thái cân bằng của Map ở cùng vận tốc và gia tốc ngang, em được công thức này: mô-men tay lái thay đổi bằng thay đổi của T_r chia cho một cộng độ dốc bản đồ. Vì độ dốc bị chặn ở K_max nên khi đường trơn, tay lái luôn nhẹ đi ít nhất một lượng như vậy. Không bản đồ nào có độ dốc hữu hạn khử hết được. Với ví dụ lúc nãy, bản đồ bù được 85 % lượng giảm của T_r, còn lại 0.158 N·m trên tay lái, bằng 5.6 % mục tiêu. Muốn nhỏ hơn thì phải tăng K_max, nhưng lại vướng ổn định và nhiễu. Ngược lại, nếu phản hồi sai số qua một khâu tích phân thì sai lệch xác lập về 0, bất kể bản đồ dốc bao nhiêu. Đó là lý do có hai bộ tiếp theo."

#### Slide 13. PID phản hồi mô-men lái (40 giây)
**Trên slide:**
- Trên: Hình 3.5.
- Dưới: (3.25)–(3.27) `u_P = K_p e_T`, `u_I = ∫(K_i e_T + K_aw ΔT_a)dτ`, `u_D = K_d Ṫ_s,f`.
- Một dòng: "Bốn tham số chỉnh: K_p, T_i, T_d, N."

**Lời nói:** "Bộ PID bám trực tiếp mô-men lái mục tiêu. Em dùng ba cải tiến quen thuộc trong sách của Åström: khâu vi phân chỉ lấy trên mô-men đo để không giật khi mục tiêu đổi, có lọc bậc nhất, và có chống bão hòa tích phân kiểu tính ngược. Chỉ còn bốn tham số phải chỉnh. Nhược điểm là ở trạng thái xác lập, khâu tích phân phải tự gánh toàn bộ trợ lực, vì không còn bản đồ."

#### Slide 14. MapPID và đặc tính xác lập (1 phút 10 giây). Slide quan trọng nhất phần D
**Trên slide:**
- Trên: Hình 3.6.
- Dưới, hai công thức: `T_a,cmd = u_map + u_PID` (3.31); `u_PID,ss = T_r(v, a_y, μ) − T_ref − M(v, T_ref)` (3.33).
- Bảng ba dòng nhỏ:

| Trường hợp | u_PID ở xác lập |
|---|---|
| Đường khô, bản đồ khớp | 0 |
| μ giảm | T_r(μ) − T_r(0.8) < 0: rút bớt đúng phần trợ lực thừa |
| Bản đồ bị cắt dốc | > 0: bù phần bản đồ thiếu |

**Lời nói:** "MapPID cộng đầu ra bản đồ với đầu ra nhánh PID. Nếu vòng kín ổn định và động cơ không bão hòa, khâu tích phân chỉ dừng khi sai số bằng 0, và lúc đó đầu ra nhánh PID bằng biểu thức này. Đọc biểu thức theo ba trường hợp. Trên đường khô, ở chỗ bản đồ khớp điểm hiệu chỉnh, nhánh PID bằng 0, bản đồ gánh hết. Khi μ giảm, nhánh PID âm, đúng bằng lượng T_r bị sụt, tức là nó rút bớt đúng phần trợ lực thừa. Ở vùng bản đồ bị cắt dốc, nhánh PID dương, bù phần bản đồ thiếu. Có một mặt trái em đã nêu trong luận văn: gần giới hạn bám, gia tốc ngang không tăng nữa nên mục tiêu đứng yên, nhánh PID giữ tay lái không đổi, và tín hiệu vô-lăng nhẹ báo sắp trượt có thể bị che. Luận văn chưa khảo sát vùng này. Ba bộ dùng chung giới hạn, động cơ và cảm biến, chỉ khác cách tính lệnh trợ lực. Để so công bằng thì phải chọn tham số cả ba theo cùng một cách, đó là phần tiếp theo."

### PHẦN E. CHỌN THAM SỐ (HIỆU CHỈNH)

#### Slide 15. Quy trình chung cho ba bộ (40 giây)
**Trên slide:**
- Sơ đồ luồng một hàng, vẽ bằng hình khối, nét mảnh, không đánh số: `Lưới tham số` → `Sàng lọc tuyến tính` → `Mô phỏng CALIB, 5 seed` → `Mặt Pareto (R, S)` → `Thử nhiễu loạn` → `Chọn J = R̄·S̄` → `Khóa tham số` → `Đánh giá trên kịch bản mới`.
- Hai dòng dưới: "Biến chỉnh: Map có K_max, g_min; PID và MapPID có K_p, T_i, T_d, N (MapPID giữ nguyên bản đồ của Map)." và "Seed chọn tham số 99990–99994, seed đánh giá 99995–99999."

**Lời nói:** "Cả ba bộ đi qua cùng một quy trình. Em quét tham số trên lưới, loại nhanh những bộ không ổn định bằng mô hình tuyến tính hóa, rồi mô phỏng những bộ còn lại trên một kịch bản hiệu chỉnh tên là CALIB, mỗi bộ chạy năm chuỗi nhiễu. Từ đó lập mặt Pareto giữa sai số bám và độ ồn, thử thêm nhiễu loạn, và chọn một điểm theo cùng một quy tắc. Tham số khóa xong mới đem đánh giá trên các kịch bản khác hẳn, với chuỗi nhiễu khác hẳn. Map có hai biến chỉnh, PID và MapPID mỗi bộ bốn biến. Ở MapPID, bản đồ lấy nguyên của Map, chỉ chỉnh nhánh PID."

#### Slide 16. Kịch bản hiệu chỉnh CALIB (40 giây)
**Trên slide:**
- Trên: hình CALIB theo thời gian 140 s, ba hàng: góc vô-lăng, vận tốc, μ. **Hình này luận văn chưa có, cần vẽ mới bằng MATLAB từ `make_cases.m`** (chỉ đọc dữ liệu ca, không chạy mô phỏng). Tô nền ba nhóm cửa sổ static, dyn, mu.
- Dưới: Bảng 4.1 rút gọn ba dòng (static 26 cửa sổ; dyn 26 + 14; mu 2).

**Lời nói:** "CALIB dài 140 s, gồm chín khối vận tốc từ 20 đến 100 km/h. Trong mỗi khối có các bậc giữ cua từ 0.1 đến 0.3 g, từ 40 km/h có thêm đánh lái hình sin chu kỳ 2 s và 1 s, và ở 60 km/h có một bậc hệ số bám giảm từ 0.8 xuống 0.35 rồi trở lại. Như vậy kịch bản phủ đủ ba chế độ: giữ cua, lái liên tục và đổi mặt đường. Kịch bản này chỉ dùng để chọn tham số, không dùng để chấm kết quả cuối."

#### Slide 17. Chỉ tiêu và ràng buộc (1 phút)
**Trên slide:** hai cột.
- Trái, chỉ tiêu:
  - Sai số bám: `R_g = 100 RMS_g(e_T) / mean_g|T_ref|` (4.1), gộp ba nhóm `R = [∏ max(R_g, 1)]^(1/3)` (4.2)
  - Độ ồn: `S` = RMS phần T_a trên 5 Hz (4.4)
  - Giữ cua: `e_rel,max ≤ 10 %` trên 26 cửa sổ static (4.5), (4.7)
- Phải, ràng buộc:
  - Cấu trúc: T_d < T_i; khâu lọc giữ biên độ ≥ 1/√2 ở chu kỳ 0.5 s
  - Tuyến tính: 68 điểm làm việc, dự trữ pha ≥ 30°, dự trữ độ lợi ≥ 2 [22]
  - Phi tuyến: độ lợi động cơ ×2, thêm 1 ms trễ, R tăng không quá 2 lần (4.8)

**Lời nói:** "Có hai chỉ tiêu ngược nhau. R là sai số bám tính theo phần trăm mục tiêu, cho từng nhóm static, dyn và mu, rồi gộp bằng trung bình nhân. Em dùng trung bình nhân vì nhóm mu chỉ dài 4 s so với 87 s của nhóm dyn; nếu cộng thì nhóm mu gần như không có tiếng nói. S là độ ồn, tức phần mô-men trợ lực dao động nhanh hơn 5 Hz, phần mà người lái cảm thấy như rung. Độ lợi cao thì bám tốt nhưng ồn hơn. Ngoài ra bộ tham số phải giữ cua lệch không quá 10 %, cùng mốc với chỉ tiêu đánh giá. Về ràng buộc, có ba lớp: điều kiện cấu trúc, ổn định trên 68 mô hình tuyến tính hóa, và một phép thử phi tuyến là nhân đôi độ lợi động cơ và thêm 1 ms trễ."

#### Slide 18. Mặt Pareto và điểm chọn (50 giây)
**Trên slide:**
- Trái: Hình 4.1 (mặt Pareto ba bộ).
- Phải: `J = R̄ · S̄ → min` (4.9); bảng đếm ứng viên (Phụ lục B):

| Bộ | Qua giữ cua | Mặt safe | Mặt full |
|---|---|---|---|
| Map | 17 | 58 | 0 |
| PID | 99 | 44 | 31 |
| MapPID | 142 | 33 | 22 |

**Lời nói:** "Trên hình, mỗi chấm là một bộ tham số đã mô phỏng. Mặt safe chỉ có các điều kiện ổn định, mặt full thêm điều kiện giữ cua 10 %. Em chọn trên mặt full theo tích R nhân S nhỏ nhất. Em dùng tích vì nó không phụ thuộc đơn vị và không cần đặt trọng số: giảm R 10 % có giá trị như giảm S 10 %. Bảng bên phải cho thấy một điều quan trọng: Map có 17 bộ giữ cua đạt 10 %, nhưng cả 17 đều trượt phép thử phi tuyến, nên mặt full của Map rỗng và Map phải chọn trên mặt safe."

#### Slide 19. Tham số chọn được và vì sao Map lệch 26.2 % (1 phút)
**Trên slide:**
- Trái: Bảng 4.3 rút gọn:

| | Map | PID | MapPID |
|---|---|---|---|
| R̄ (%) | 12.1 | 3.22 | 2.53 |
| S̄ (N·m) | 0.440 | 0.778 | 0.795 |
| e_rel,max (%) | 26.2 | 2.09 | 1.81 |
| Mặt chọn | safe | full | full |

- Phải: bảng nhỏ "Độ lệch giữ cua của Map" (mục 4.2.5): tính tĩnh 5.73 %; T_f = 0: 6.01 %; giữ 2 s / 3 s / 4 s: 25.4 / 11.1 / 5.9 %.
- Ghi chú nhỏ dưới: "Tham số đầy đủ ở Bảng 4.2 (slide dự phòng)."

**Lời nói:** "Sau khi chọn, MapPID có sai số bám nhỏ nhất, Map êm nhất nhưng lệch giữ cua tới 26.2 %. Con số 26.2 lớn hơn nhiều so với 5.73 % mà phân tích tĩnh dự báo, nên em chạy thêm để tìm nguyên nhân. Bỏ ma sát khô thì còn 6 %, sát mức tĩnh. Kéo dài đoạn giữ cua từ 2 s lên 4 s thì cũng về 5.9 %. Nghĩa là ma sát khô làm cột lái hồi về cân bằng chậm, hằng số thời gian khoảng 1.4 s, ngang với đoạn giữ 2 s, nên lúc đo thì Map chưa kịp về. Phần do bản đồ chỉ khoảng 6 %, dưới ngưỡng. PID và MapPID có khâu tích phân nên tự bù ma sát mà không cần biết T_f. Em cũng lưu ý T_d của hai bộ phản hồi nằm sát cận dưới của miền tìm."

### PHẦN F. ĐÁNH GIÁ VÀ KẾT QUẢ

#### Slide 20. Ba kịch bản đánh giá (40 giây)
**Trên slide:**
- Bảng 4.4 rút gọn ba dòng: STEADY (đường khô, 11 mức giữ cua, 25–85 km/h, 0.15–0.38 g); SLIP (đổi vận tốc, thang μ 0.8 → 0.5 → 0.33 → 0.24, vũng nước μ = 0.2); WEAVE (lượn, chuyển làn đôi, chu kỳ ngắn dần tới 0.67 s, đường μ = 0.3).
- Dòng dưới: ba chỉ tiêu `E_RMS` (4.10), `ε_w` có dấu, âm là vô-lăng nhẹ (4.11), `Δ(A, B)` theo cặp seed (4.12). "Mỗi kịch bản 100 s, 5 seed mới."

**Lời nói:** "Tham số đã khóa được đem chạy trên ba kịch bản mới, mỗi kịch bản 100 s, năm chuỗi nhiễu mới. STEADY là giữ cua trên đường khô. SLIP là đổi vận tốc và hệ số bám khi đang cua, kịch bản này trực tiếp nhắm vào trợ lực thừa. WEAVE là đánh lái liên tục. Em dùng ba chỉ tiêu: sai số hiệu dụng trên cả kịch bản, độ lệch có dấu trong từng đoạn giữ cua, với dấu âm là vô-lăng nhẹ hơn mục tiêu, và chênh lệch giữa hai bộ tính theo từng cặp seed để triệt phần nhiễu chung."

#### Slide 21. STEADY: giữ cua trên đường khô (50 giây)
**Trên slide:**
- Hình 4.2 chiếm phần lớn slide.
- Hai dòng: "Map ở 45 km/h, 0.35 g: nặng hơn mục tiêu 32.3 % (tính tĩnh 29.47 %, do trần độ dốc)." và "PID, MapPID: |ε_w| < 0.43 % ở cả 11 mức."

**Lời nói:** "Trên đường khô, PID và MapPID kéo mô-men tay lái về sát mục tiêu ở cả 11 mức giữ cua, lệch dưới 0.43 %. Map lệch lớn ở tải cao: ở 45 km/h, 0.35 g, cuối đoạn giữ vẫn nặng hơn mục tiêu 32.3 %, gần với 29.47 % mà tính tĩnh dự báo, nên nguyên nhân là bản đồ bị cắt dốc. Mức 0.35 g này nằm ngoài dải 0.1 đến 0.3 g dùng khi chọn tham số; trong dải đó Map lệch lớn nhất 9.53 %. Bù lại, Map êm hơn khi đi thẳng nhờ vùng chết: độ lệch chuẩn mô-men tay lái chỉ 0.003 N·m, so với khoảng 0.1 N·m của hai bộ phản hồi."

#### Slide 22. SLIP: hệ số bám giảm (1 phút 10 giây). Kết quả chính
**Trên slide:**
- Trái: Hình 4.4 (thang hệ số bám).
- Phải: Bảng 4.7:

| ε_w (%) | Map | PID | MapPID |
|---|---|---|---|
| μ = 0.5 | −1.52 | −0.15 | −0.16 |
| μ = 0.33 | −6.42 | −0.02 | −0.05 |
| μ = 0.24 | −13.94 | +0.13 | +0.12 |
| \|ε_w\| ≤ 10 % | Không đạt | Đạt | Đạt |

- Dòng dưới: "Vũng nước μ = 0.2: Map −12.56 %, PID −0.84 %, MapPID −0.51 %."

**Lời nói:** "Đây là kết quả chính. Ở 60 km/h, giữ nguyên góc lái, hệ số bám giảm từng bậc. Mô-men tay lái của Map tụt dần dưới mục tiêu: lệch âm 1.5, 6.4 rồi 13.9 %, tức vô-lăng nhẹ dần, đúng chiều công thức em đưa ra ở phần Map. Ở μ bằng 0.24, Map vượt mốc 10 % nên không đạt. PID và MapPID nằm chồng lên mục tiêu, lệch không quá 0.25 % ở mọi seed, mà không dùng thông tin hệ số bám. Ở hình b có thể thấy mô-men trợ lực của hai bộ này nhỏ hơn của Map ở các bậc μ thấp, tức là chúng đã rút bớt trợ lực đúng như biểu thức xác lập. Đi qua vũng nước cũng cho kết quả cùng chiều."

#### Slide 23. WEAVE: đánh lái liên tục (40 giây)
**Trên slide:**
- Hình 4.5.
- Bảng nhỏ RMS sai số ở 70 km/h (N·m): chu kỳ 3.33 / 1.25 / 0.67 s: Map 1.71 / 2.35 / 2.64; PID 0.169 / 0.276 / 0.462; MapPID 0.182 / 0.309 / 0.522.

**Lời nói:** "Khi đánh lái liên tục, hai bộ phản hồi bám sát dạng mục tiêu, còn Map lệch nhiều, một phần lớn cũng do ma sát khô. Giữa hai bộ phản hồi thì MapPID kém PID một chút, và khoảng kém tăng khi chu kỳ lái ngắn lại. Ở chu kỳ 0.67 s, tức 1.5 Hz, cả hai đang chạy ngoài dải đã dùng khi chọn tham số, vì sin nhanh nhất trong CALIB là chu kỳ 1 s."

#### Slide 24. Tổng hợp ba kịch bản (1 phút)
**Trên slide:**
- Bảng 4.5 dạng hai biểu đồ cột (biểu đồ PowerPoint gốc, sửa số được): trái E_RMS, phải S; trục ngang ba kịch bản; ba màu của ba bộ.
- Dưới: Bảng 4.6 một dòng mỗi kịch bản: MapPID so với PID: E_RMS +0.09 / −4.64 / +10.93 %; S −8.90 / −1.63 / −15.09 %.

**Lời nói:** "Tổng hợp lại, MapPID giảm sai số bám của Map 4.24 lần ở STEADY, 3.51 lần ở SLIP và 6.54 lần ở WEAVE, đổi lại độ ồn tăng từ khoảng 0.2 lên 0.5 đến 0.76 N·m. So với PID đứng riêng, MapPID êm hơn ở cả ba kịch bản. Về sai số bám thì ngang nhau ở STEADY, tốt hơn 4.6 % ở SLIP và kém 10.9 % ở WEAVE. Em không kết luận MapPID tốt hơn PID một cách chung chung. Ưu điểm thực tế của MapPID là giữ được bản đồ đã chỉnh sẵn và chỉ thêm bốn tham số."

### PHẦN G. CÁC PHẦN CHẠY THÊM

#### Slide 25. Chạy thêm để tìm nguyên nhân (1 phút)
**Trên slide:** một bảng ba cột, mỗi dòng một câu hỏi:

| Câu hỏi | Phép chạy thêm | Kết quả |
|---|---|---|
| Sai số của Map do μ hay do ma sát? | Bỏ ma sát khô (T_f = 0) ở cả ba bộ | Tỉ số giảm sai số còn 3.46 / 2.32 / 3.38 lần |
| MapPID kém PID ở WEAVE vì đâu? | Tắt nhánh bản đồ (M = 0) | Vẫn cao hơn PID 13.0 %: do K_p nhánh PID nhỏ hơn (2.08 so với 2.90) |
| Lợi thế SLIP của MapPID có vững không? | Trần trợ lực phẳng 40 N·m | Chênh còn −2.0 ± 1.9 %: hai bộ ngang nhau |
| Trễ thật lớn hơn 1 ms thì sao? | Lệnh trễ tới 10 ms | Cả ba ổn định, ρ_delay ≤ 1.45 |

(Nguồn: mục 4.2.3, 4.6, 4.7.)

**Lời nói:** "Ngoài các kịch bản chính, em chạy thêm một số phép thử để kiểm nguyên nhân, không để chọn tham số. Thứ nhất, khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát khô mà khâu tích phân tự bù. Bỏ ma sát ở cả ba bộ thì MapPID vẫn tốt hơn Map 2.3 đến 3.5 lần, nhưng em nói thẳng là một phần lợi thế không đến từ hệ số bám. Thứ hai, khi tắt nhánh bản đồ thì MapPID ở WEAVE còn kém PID hơn, nên khoảng kém là do độ lợi nhánh PID nhỏ hơn. Thứ ba, lợi thế 4.6 % ở SLIP gắn với các đoạn chạm giới hạn trợ lực; nâng giới hạn lên 40 N·m thì hai bộ ngang nhau. Cuối cùng, cho lệnh trễ tới 10 ms cả ba vẫn ổn định."

#### Slide 26. Độ nhạy theo cánh tay đòn của lốp (40 giây)
**Trên slide:**
- Biểu đồ cột (PowerPoint gốc) từ Bảng 4.8: |ε_w|max của ba bộ ở danh định, t₀ ±25 %, ±50 %, e_c ±25 %, ±50 %; đường ngang nét đứt 10 %.
- Một dòng: "Map: 9.53 % → trên 54 % khi t₀ hoặc e_c tăng 25 %. PID, MapPID: 0.70 % và 0.64 % ở mọi biến thể."

**Lời nói:** "t₀ và e_c là hai kích thước em tự chọn, nên em đổi từng cái một thêm bớt 25 và 50 % rồi chạy lại. Map rất nhạy: chỉ cần tăng 25 % là lệch giữ cua hơn 54 %, vì bản đồ không biết mô-men phản lực đã đổi. PID và MapPID không đổi, 0.70 và 0.64 %, vì khâu tích phân tự bù. Thứ hạng ba bộ giữ nguyên ở mọi biến thể."

#### Slide 27. Dữ liệu xe thật và chạy trên vi điều khiển (1 phút)
**Trên slide:** hai nửa.
- Trái, "Đối chiếu với số đo Golf VII [20]": Hình 5.1 nhỏ; một dòng: "NRMSE a_y (0.1–0.4 g): 20.6 % thông số nhận dạng, 35.2 % thông số luận văn, 67.5 % mô hình bỏ lốp."
- Phải, "PIL trên STM32F411": ảnh Hình 5.3 nhỏ; ba dòng: "Chu kỳ 1 ms: 0 nhịp lỡ trên 1 501 408 nhịp"; "Thời gian tính lớn nhất 15.1 µs"; "Thứ hạng E_RMS giữ nguyên ở 15 lần chạy".

**Lời nói:** "Em có hai phần kiểm thêm ngoài mô phỏng. Thứ nhất, em đối chiếu phần lốp và thân xe với bộ số đo công khai của một xe Volkswagen Golf VII trên đường khô. Mô hình có lốp bám số đo tốt hơn hẳn mô hình bỏ lốp, nhưng độ cứng lốp nhận dạng chỉ bằng 40 đến 47 % bộ thông số của luận văn, nên bộ thông số mô phỏng không phải của xe này. Dữ liệu không có mô-men trợ lực nên chưa đối chiếu được cột lái. Thứ hai, em viết mã C cho ba bộ và chạy trên vi điều khiển STM32F411, nối với mô hình xe trên máy tính. Chip chạy kịp chu kỳ 1 ms, không lỡ nhịp nào, và thứ hạng ba bộ giữ như mô phỏng. Đây là thử nghiệm bộ xử lý trong vòng mô phỏng, chưa phải bàn thử phần cứng hay xe thật."

### PHẦN H. KẾT LUẬN

#### Slide 28. Kết luận, hạn chế, hướng phát triển (1 phút)
**Trên slide:** ba cột chữ thường, mỗi cột ba dòng, không thẻ màu.
- Kết luận:
  - Bản đồ có trần độ dốc không tự khử được trợ lực thừa; khâu tích phân khử được (3.24), (3.33)
  - MapPID giảm E_RMS của Map 3.5–6.5 lần, đạt ≤ 10 % ở mọi bậc μ, không dùng μ, không sửa bản đồ
  - So với PID: êm hơn; sai số bám ngang, tốt hơn hoặc kém hơn tùy kịch bản
- Hạn chế:
  - Một bộ thông số mô phỏng, góc vô-lăng đặt trước, chưa thử trên xe
  - Map chưa có khối bù ma sát như ECU thương mại
  - T_a,max suy từ mô hình
- Hướng phát triển:
  - Nhận dạng trên một xe cụ thể, thử trên bàn HIL
  - Thêm kích thích nhanh hơn vào CALIB
  - Nhánh PID thích nghi theo tải và μ

**Lời nói:** "Em xin tóm lại ba điều. Một, bản đồ có độ dốc hữu hạn thì không tự khử được trợ lực thừa, còn khâu tích phân thì khử được. Hai, với cùng một quy trình chọn tham số, MapPID giảm sai số bám của Map từ 3.5 đến 6.5 lần, đạt chỉ tiêu 10 % ở mọi bậc hệ số bám, mà không cần biết hệ số bám và không sửa bản đồ. Ba, so với PID thì MapPID êm hơn, còn sai số bám hơn hay kém tùy kịch bản. Hạn chế lớn nhất là mọi kết quả còn trên một bộ thông số mô phỏng và chưa thử trên xe. Hướng tiếp theo là nhận dạng trên một xe cụ thể và thử trên bàn thử phần cứng."

#### Slide 29. Cảm ơn (10 giây)
**Trên slide:** "Em xin cảm ơn quý Thầy Cô đã lắng nghe." Một dòng nhỏ: công trình liên quan (bản thảo JSTT, chưa công bố; sửa nếu đã có thư chấp nhận).

**Lời nói:** "Em xin cảm ơn quý Thầy Cô đã lắng nghe, kính mời Hội đồng đặt câu hỏi."

---

## 4. Slide dự phòng (sau slide cảm ơn, chỉ mở khi được hỏi)

| Slide | Khi bị hỏi về | Nội dung |
|---|---|---|
| D1 | nguồn thông số | Bảng 3.2 đầy đủ |
| D2 | các công trình liên quan | Bảng 1.1 đầy đủ |
| D3 | miền tìm kiếm | Bảng B.1 và bảng đếm ứng viên |
| D4 | tham số đầy đủ | Bảng 4.2 |
| D5 | cửa sổ CALIB | Bảng A.1 |
| D6 | giới hạn trợ lực, trễ | Trần phẳng 40 N·m (STEADY 0.112, SLIP 0.106 / 0.104 N·m); trễ PIL 2.1–2.8 ms |
| D7 | Golf chi tiết | Bảng 5.2, 5.3 |
| D8 | mặt trái của MapPID gần giới hạn bám | mục 3.5.2, một đoạn chữ |

---

## 5. Câu hỏi hội đồng dễ hỏi

Giữ nguyên 13 câu của bản 2 (trong lịch sử git, commit `733aaa2`), sẽ chép lại vào đây sau khi Tân duyệt xong các slide, để số slide trong câu trả lời khớp với bản mới.

---

## 6. Thứ tự dựng và duyệt

| Đợt | Slide | Cần làm thêm ngoài chép hình |
|---|---|---|
| 1 | 1–5 (A, B) | Vẽ sơ đồ bản đồ (slide 2), chuỗi nhân quả (slide 3), sơ đồ MapPID rút gọn (slide 4) bằng hình khối PowerPoint |
| 2 | 6–10 (C) | Gõ công thức bằng Equation; Bảng 2.1 dạng bảng màu nhạt |
| 3 | 11–14 (D) | |
| 4 | 15–19 (E) | Vẽ hình CALIB bằng MATLAB (hỏi trước khi chạy); sơ đồ luồng slide 15 |
| 5 | 20–24 (F) | Biểu đồ cột PowerPoint gốc cho slide 24 |
| 6 | 25–29 (G, H) và dự phòng | Biểu đồ slide 26; chép lại câu hỏi hội đồng vào mục 5 |

Sau mỗi đợt: xuất PDF bằng PowerPoint, gửi Tân xem, sửa theo góp ý, Tân duyệt rồi mới sang đợt sau.
