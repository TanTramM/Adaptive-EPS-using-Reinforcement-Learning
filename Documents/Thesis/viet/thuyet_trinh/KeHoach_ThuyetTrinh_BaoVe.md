# Kế hoạch slide bảo vệ luận văn (20-25 phút)

Viết cho: Tân, để dựng slide PowerPoint và tập nói khi bảo vệ.
Nguồn: `Documents/Thesis/viet/luanvan.txt` trên repo (commit `96ecf39`, bản nộp 118 trang). Các con số lấy từ bản này, kèm số mục, bảng, hình để Tân tra lại. Riêng vài số ví dụ ở slide 5 (đánh dấu "tính thêm") là tôi tính lại từ chính các phương trình và Bảng 3.2 của luận văn. Các số trùng với luận văn (7.64, 6.59, 2.67 N·m) khớp đúng.

**Bản sửa 2 (16/12, theo góp ý của Tân):** phần đặt vấn đề gộp lại còn bìa và một slide. Phần mô hình hóa tăng từ 2 lên 5 slide, giải thích từng khối và có ví dụ số. Khâu bù sớm – trễ pha gộp vào slide dựng bản đồ. Từ slide 9 trở đi số slide giữ nguyên như bản 1.

---

## Ý tưởng chính và cách phân bổ thời gian

**Câu chuyện xuyên suốt (một câu):** bản đồ trợ lực cố định không tự khử được trợ lực thừa khi mặt đường trơn; mắc thêm một nhánh PID song song bám theo mô-men lái mục tiêu sẽ khử được sai lệch đó mà không cần biết hệ số bám và không phải sửa bản đồ. Để so sánh công bằng, cả ba bộ được chọn tham số theo cùng một quy trình, rồi đánh giá trên các kịch bản độc lập.

**Nguyên tắc để không lan man:**
- Mỗi slide có MỘT thông điệp, viết thành câu khẳng định ở tiêu đề. Ví dụ, thay vì đặt tiêu đề "Kết quả SLIP", hãy viết "Khi μ giảm, Map để vô-lăng nhẹ đi 13.9 %, còn MapPID giữ trong 0.2 %".
- Chương 2 (cơ sở lý thuyết) không có slide riêng. Công thức nào cần thì lồng vào phần mô hình hóa (B), vì chương 3 dùng lại đúng các phương trình đó.
- Bốn phần chính (mô hình, thuật toán, hiệu chỉnh, đánh giá) chiếm khoảng 19 trên 23 phút.
- Mọi nhận định "tốt hơn" đều kèm con số và điều kiện. Không nói MapPID "tốt hơn PID" một cách chung chung (xem phần Câu hỏi hội đồng, câu 2).

**Phân bổ (mục tiêu 23 phút):**

| Phần | Slide | Thời gian | Tỉ lệ |
|---|---|---|---|
| A. Đặt vấn đề và mục tiêu | 1-2 | 1.5 phút | 7 % |
| **B. Mô hình hóa hệ thống** | 3-7 | **4.5 phút** | 20 % |
| **C. Thuật toán điều khiển** | 8-12 | **5.0 phút** | 22 % |
| **D. Phương pháp hiệu chỉnh (calib)** | 13-18 | **5.0 phút** | 22 % |
| **E. Đánh giá** | 19-24 | **4.5 phút** | 20 % |
| F. Dữ liệu xe thật và vi điều khiển | 25-26 | 1.5 phút | 6 % |
| G. Kết luận | 27-28 | 1.0 phút | 4 % |
| **Tổng** | 28 slide | **23 phút** | |

---

## A. Đặt vấn đề và mục tiêu (slide 1-2, 1.5 phút)

### Slide 1. Trang bìa (10 giây)
- Tên đề tài: BÙ TRỢ LỰC CHO HỆ THỐNG TRỢ LỰC ĐIỆN CỘT LÁI (C-EPS) TRONG ĐIỀU KIỆN MẶT ĐƯỜNG THAY ĐỔI.
- Học viên, GVHD TS. Phùng Thanh Huy, ngành Kỹ thuật Cơ điện tử, ngày bảo vệ.
- Không làm slide mục lục riêng. Nếu muốn, để một dòng nhỏ cuối bìa: "Vấn đề · Mô hình · Thuật toán · Hiệu chỉnh · Đánh giá · Kết luận".

### Slide 2. Trợ lực thừa, khoảng trống và mục tiêu (1.3 phút)
**Thông điệp:** bản đồ trợ lực không biết mặt đường nên khi μ giảm vẫn cấp trợ lực như đường khô; luận văn giữ bản đồ và mắc thêm một nhánh PID song song để khử sai lệch này mà không cần biết μ.

Chia slide làm ba cột, mỗi cột tối đa ba dòng:

| Vấn đề | Khoảng trống | Mục tiêu và chỉ tiêu |
|---|---|---|
| ECU (Electronic Control Unit) tra bản đồ theo $T_s$ và $v$, không có thông tin μ | Hiệu chỉnh theo mặt đường [1,10,11,13] cần ước lượng μ | Mắc song song nhánh PID với bản đồ sẵn có (MapPID), so với Map và PID |
| μ giảm thì mô-men phản lực $T_r$ giảm, bản đồ chỉ bù một phần, vô-lăng nhẹ đi (trợ lực thừa) | Phản hồi mô-men lái [3,7,8] hoặc bám đầu ra bản đồ, hoặc thay hẳn bản đồ | Đạt khi $|\epsilon_w|\le10\,\%$ ở các đoạn giữ cua có μ giảm, không dùng μ |
| | Chưa có so sánh đồng bộ ba cấu trúc trên lốp phi tuyến | Mốc 10 % từ ngưỡng phân biệt JND (Just Noticeable Difference) [21]: 10.2 đến 18 % |

- Câu mở để nói (khoảng 20 giây): "Hơn 77 % va chạm liên quan thời tiết xảy ra khi trời mưa [9]. Trên đường trơn, bản đồ trợ lực vẫn cấp mức hỗ trợ như đường khô, nên vô-lăng nhẹ bất thường. Đó là trợ lực thừa."
- Không giảng từng công trình trong Bảng 1.1. Nếu hội đồng hỏi thì mở slide dự phòng.
- Câu chuyển sang phần B: "Để thấy vì sao μ làm vô-lăng nhẹ đi, em đi qua mô hình hệ thống."

---

## B. Mô hình hóa hệ thống (slide 3-7, 4.5 phút)

Đây là phần khó hiểu nhất với người nghe, nên trình bày theo dòng nhân quả: từ góc vô-lăng tới lực ở lốp, rồi quay ngược lên tay lái. Mỗi slide trả lời một câu hỏi và có một ví dụ số. Dùng cùng một điểm làm việc xuyên suốt năm slide là **60 km/h, 0.3 g**, để người nghe theo được con số từ slide này sang slide khác.

### Slide 3. Bức tranh tổng thể: một vòng kín cột lái, lốp, thân xe (1 phút)
**Thông điệp:** μ không đo được và chỉ tác động vào khối lốp; ảnh hưởng của nó lên tay lái đi qua mô-men phản lực $T_r$.
- Hình 3.1 chiếm 2/3 slide. Tô màu theo dòng tín hiệu: xanh là đường đi xuống (vô-lăng tới lốp), đỏ là đường quay về (lốp tới tay lái), μ là mũi tên vàng chỉ vào khối lốp.
- Nói theo đúng trình tự sáu bước, chỉ tay vào hình:
  1. Góc vô-lăng $\theta_1$ là đầu vào cho trước.
  2. Thanh xoắn bị xoắn, sinh mô-men thanh xoắn $T_s=K(\theta_1-\theta_2)$ (2.2). Đây là mô-men người lái cảm nhận và cũng là tín hiệu ECU đo.
  3. Trục lái dưới quay góc $\theta_2$, bánh trước bẻ góc $\delta_f=\theta_2/n_{st}$ (2.4), với $n_{st}=16$.
  4. Lốp có góc trượt $\alpha_f$, sinh lực ngang $F_{yf}$. Xe quay vòng, sinh $a_y$ và $\gamma$.
  5. Lực ngang đặt cách trục quay một cánh tay đòn, tạo $T_r$ đẩy ngược lên cột lái.
  6. ECU đo $T_s$, $v$, $a_y$ và cấp mô-men trợ lực $T_a$ vào cột lái.
- Ở góc slide: "4 biến trạng thái: $\theta_2$, $\dot\theta_2$, $\beta$, $\gamma$. Bộ điều khiển chỉ đo $T_s$, $v$, $a_y$."
- Câu phải nói rõ: "Đầu vào là góc vô-lăng chứ không phải lực tay. Nếu đặt lực tay làm đầu vào thì $T_s$ xác lập luôn bằng lực tay, không phụ thuộc trợ lực, và hiện tượng trợ lực thừa sẽ không nhìn thấy được. Đổi lại, mô hình chưa có phản xạ của người lái."

### Slide 4. Khối cột lái: các mô-men tác động lên trục lái (1 phút)
**Thông điệp:** ở trạng thái đứng yên, $T_s=T_r-T_a$; trợ lực càng nhiều thì tay lái càng nhẹ, và cột lái tự nó là một hệ dễ dao động.
- Hình 2.1 (sơ đồ cơ khí cột lái) bên trái. Bên phải, phương trình (3.1) viết to, mỗi số hạng gắn một nhãn:

  $$J_{col}\ddot\theta_2=\underbrace{T_s}_{\text{tay lái}}+\underbrace{T_a}_{\text{động cơ}}-\underbrace{T_r}_{\text{mặt đường}}-\underbrace{C_{col}\dot\theta_2}_{\text{cản nhớt}}-\underbrace{T_f\tanh(c\dot\theta_2)}_{\text{ma sát khô}}$$

- Ba ví dụ số để nói:
  - **Độ xoắn:** $K=143.24$ N·m/rad, nên $T_s=2.8$ N·m tương ứng thanh xoắn chỉ xoắn khoảng 1.1°.
  - **Cân bằng tĩnh** (3.8): ở 60 km/h, 0.3 g, đường khô, $T_r=7.64$ N·m. Muốn người lái chỉ cảm nhận $T_{ref}=2.80$ N·m thì động cơ phải cấp $T_a=7.64-2.80=4.84$ N·m.
  - **Dễ dao động:** chu kỳ riêng $2\pi\sqrt{J_{col}/K}=0.174$ s (khoảng 5.7 Hz), tỉ số cản chỉ 0.17. Vì vậy Map cần khâu bù sớm pha (slide 8).
- Ma sát khô: biên độ $T_f=2$ N·m [2], làm trơn bằng $\tanh$ với $c=100$ s/rad (đạt 96 % biên độ ở 0.02 rad/s) để bộ giải ổn định. Nói một câu: "Số hạng này lát nữa giải thích phần lớn sai lệch của Map."
- Nguồn thông số: $K$, $J_{col}$, $C_{col}$, $T_f$ lấy từ nhận dạng trên xe thật của Lee và cộng sự [2].

### Slide 5. Khối lốp: μ đi lên tay lái qua hai cơ chế (1.2 phút) — slide quan trọng nhất phần B
**Thông điệp:** ở cùng gia tốc ngang, lực ngang cầu trước gần như không đổi, nên μ làm $T_r$ giảm chủ yếu vì vệt lốp $t_p$ co ngắn lại; còn khi giữ nguyên góc lái thì μ còn làm giảm luôn lực ngang và gia tốc ngang.
- Bên trái: Hình 2.3 (vệt lốp, mô hình lông bàn chải) và Hình 2.4 (góc caster, $e_c$).
- Bên phải, ba công thức theo thứ tự:
  1. Lực ngang Magic Formula (2.9), (2.10): đỉnh $D=\mu F_z$, độ dốc ban đầu $C_\alpha$.
  2. Vệt lốp (3.2): $t_p=\max\!\left(0,\ t_0-\dfrac{t_0C_{\alpha f}|\tan\alpha_f|}{3\mu F_{zf}}\right)$, với $t_0=25$ mm. μ nằm ở mẫu số, nên μ càng nhỏ thì $t_p$ co càng nhanh.
  3. Mô-men phản lực (3.4): $T_r=\dfrac{(e_c+t_p)\,F_{yf}}{n_{st}}$, với $e_c=23$ mm.
- **Ví dụ số chính (tính thêm, từ phương trình luận văn):** 60 km/h, 0.3 g. Cân bằng quay vòng cố định $F_{yf}=m\,a_y\,l_r/(l_f+l_r)=2729$ N cho mọi μ.

| μ | Lực ngang đỉnh $\mu F_{zf}$ (N) | Góc trượt $\alpha_f$ | Vệt lốp $t_p$ (mm) | $T_r$ (N·m) |
|---|---|---|---|---|
| 0.8 (khô) | 7278 | 1.00° | 21.8 | **7.64** |
| 0.5 | 4549 | 1.06° | 19.6 | 7.26 |
| 0.35 | 3184 | 1.28° | 15.7 | **6.59** |

  Cách nói: "Lực ngang vẫn là 2729 N, nhưng ở μ = 0.35 lốp đã dùng tới 86 % khả năng bám, góc trượt tăng, vệt lốp co từ 21.8 xuống 15.7 mm. Cánh tay đòn ngắn lại nên $T_r$ giảm 13.7 %."
- **So sánh để thấy vì sao cua mạnh mới rõ:** cùng 60 km/h nhưng chỉ 0.1 g, $T_r$ là 2.67 / 2.63 / 2.59 N·m, gần như không đổi vì lốp còn xa giới hạn bám.
- **Cơ chế thứ hai (khi giữ nguyên góc lái, như trong kịch bản SLIP):** đỉnh $\mu F_z$ giảm nên lực ngang, $a_y$ và cả $T_{ref}$ cùng giảm. Mục tiêu tự dịch theo chuyển động thật của xe.
- Rút gọn của luận văn (nói một câu): bỏ chuyển tải, camber, trượt dọc; $C=1.3$, $E=-1$ là bộ minh họa của Pacejka [18]; $t_0$ và $e_c$ do luận văn chọn, nên được xét độ nhạy ở slide 24.

### Slide 6. Khối thân xe, động cơ và cảm biến (40 giây)
**Thông điệp:** thân xe dùng mô hình xe đạp với lực lốp phi tuyến; động cơ và cảm biến được mô hình hóa đủ để nhiễu đo đi vào vòng kín như trên xe thật.
- Ba khối nhỏ cạnh nhau:
  1. **Thân xe** (3.5)-(3.7): $a_y=(F_{yf}+F_{yr})/m$, $\dot\beta=a_y/v-\gamma$, $I_z\dot\gamma=l_fF_{yf}-l_rF_{yr}$. Tải tĩnh $F_{zf}=9097$ N, $F_{zr}=6334$ N (xe 1573 kg, Rajamani [17]). Hợp lệ khi $|\delta_f|$, $|\beta|\le10°$ và $a_y\le0.4$ g.
  2. **Động cơ** (3.9): khâu quán tính bậc nhất, $\tau_m=1.592$ ms (băng thông 100 Hz [2]).
  3. **Cảm biến** (3.10): nhiễu Gauss, lượng tử hóa, giữ mẫu. $T_s$: 0.01 N·m, 1 ms; $v$: 1 km/h, 10 ms; $a_y$: 0.01 g, 10 ms (Bảng 3.1).
- Ví dụ vì sao phải có cảm biến: nhiễu $T_s$ khoảng 0.01 N·m đi vào bộ điều khiển, nên bộ nào có độ lợi cao thì $T_a$ rung nhiều hơn. Đó chính là chỉ tiêu độ ồn $S$ ở slide 15, và là lý do bản đồ có vùng chết 0.3 N·m.
- Nói thẳng một câu: "Bộ thông số là tổng hợp từ [2], [17], [18] và vài giá trị em chọn, không thuộc một xe cụ thể, nên kết quả định lượng chỉ gắn với mô hình này."

### Slide 7. Mô-men lái mục tiêu và giới hạn trợ lực (50 giây)
**Thông điệp:** cả ba bộ dùng chung một mục tiêu $T_{ref}(v,a_y)$ để dựng bản đồ, làm giá trị đặt và chấm điểm, và chung một giới hạn $T_{a,max}(v)$.
- Bảng 2.1 dạng heatmap nhỏ (mô-men ưa thích theo $v$ và $a_y$, từ 1.0 đến 3.4 N·m, nguồn Li và Xia [13]).
- Công thức: $T_{ref}=\operatorname{sgn}(a_y)\,\widehat T(v,|a_y|)$ (3.11), sai số bám $e_T=T_s-T_{ref}$ (3.13).
- Cách luận văn bổ sung (không thuộc [13]): thêm điểm 0 tại $a_y=0$, nội suy PCHIP thành bảng 17×17, đối xứng lẻ, kẹp ngoài dải 20-100 km/h, 0-0.4 g.
- Giới hạn trợ lực (3.17): nhu cầu lớn nhất trên đường khô cộng $T_f$. Kết quả: lớn nhất 9.8 N·m ở 30 km/h, 8.5 N·m ở 100 km/h, 5.7 N·m ở 20 km/h.
- Ví dụ để nói: "Ở 60 km/h, khi $a_y$ tăng từ 0.1 lên 0.3 g thì mục tiêu chỉ tăng từ 2.1 lên 2.8 N·m, trong khi $T_r$ tăng từ 2.67 lên 7.64 N·m. Phần chênh này là trợ lực mà bộ điều khiển phải cấp." Câu này dẫn thẳng sang slide bản đồ.

---

## C. Thuật toán điều khiển (slide 8-12, 5 phút) — TRỌNG TÂM 1

Thứ tự: dựng Map → chứng minh Map không khử được sai lệch → PID → MapPID → so sánh. Mạch logic này là xương sống của bài, nên mỗi slide phải nối sang slide sau bằng một câu.

### Slide 8. Map: bản đồ tính ngược từ đường khô, trần độ dốc và khâu bù (1.3 phút)
**Thông điệp:** bản đồ được tính ngược từ mục tiêu trên đường khô, nhưng phải cắt độ dốc ở $K_{max}$ và thêm khâu bù sớm – trễ pha để vòng kín không dao động và không khuếch đại nhiễu.
- Hình 3.3 (dựng bản đồ ở 60 km/h) bên trái: chấm là điểm hiệu chỉnh, đường là bản đồ sau khi cắt dốc, vùng tô nhạt là phần thiếu trợ lực. Hình 3.2 (vòng kín Map) nhỏ bên phải.
- Ba bước dựng bản đồ, mỗi bước một dòng:
  1. Điểm hiệu chỉnh (3.18)-(3.19): $T_{s,cal}=T_{ref}$, $T_{a,cal}=T_r(v,a_y,0.8)-T_{ref}$. Đây chính là phép tính 7.64 − 2.80 = 4.84 N·m ở slide 4, lặp trên lưới 17 vận tốc, $a_y$ bước 0.005 g.
  2. Vùng chết $T_{s0}=0.3$ N·m (gấp 28.8 lần độ lệch chuẩn nhiễu) và trần độ dốc (3.20): $\bar M_k=\max(0,\min(T_{a,cal,k},\ \bar M_{k-1}+K_{max}\Delta T_s))$.
  3. Bảng tra hai chiều, đối xứng lẻ (3.21).
- Ví dụ cần nói: "Độ dốc tự nhiên mà điểm hiệu chỉnh đòi hỏi là 7.87 đến 16.22. Trần chọn được là $K_{max}=6.77$, nên ở 60 km/h, 0.4 g bản đồ chỉ cấp 5.46 N·m so với yêu cầu 7.02 N·m." Lý do có trần: độ dốc bản đồ chính là độ lợi vòng kín (mục 2.6).
- Khâu bù (3.22), một dòng: $\tau_{out}\dot y+y=\tau_{in}\dot x+x$; sớm pha (29.8 / 1.49 ms) giúp cột lái tỉ số cản 0.17 bớt dao động, trễ pha (35.6 / 93.6 ms) giảm khuếch đại nhiễu; độ lợi tĩnh bằng 1 nên không đổi đặc tính tĩnh của bản đồ.

### Slide 9. Vì sao bản đồ cố định không khử được trợ lực thừa (1.2 phút) — slide then chốt
**Thông điệp:** với mọi bản đồ có trần độ dốc hữu hạn, khi μ giảm thì vô-lăng chắc chắn nhẹ đi một lượng $\Delta T_r/(1+\bar s)$.
- Công thức lớn ở giữa slide (3.24): $\Delta e_T=\Delta T_s=\dfrac{\Delta T_r}{1+\bar s}$, với $0\le\bar s\le K_{max}$.
- Suy ra: $|\Delta T_s|\ge|\Delta T_r|/(1+K_{max})$. Muốn giảm sai lệch phải tăng $K_{max}$, nhưng tăng $K_{max}$ thì vấp giới hạn ổn định và nhiễu.
- Hình 3.4 ($T_s$ xác lập của Map ở ba hệ số bám).
- Ví dụ số cần nói: "60 km/h, 0.3 g, μ từ 0.8 xuống 0.35: $T_r$ giảm 1.047 N·m. Bản đồ bù được 85 %, còn lại $-0.158$ N·m trên tay lái, bằng 5.6 % mục tiêu."
- Câu nối sang slide sau: "Nếu phản hồi sai số qua một khâu tích phân thì sai lệch xác lập về 0 bất kể độ dốc bản đồ."

### Slide 10. PID phản hồi mô-men lái (50 giây)
**Thông điệp:** PID bám trực tiếp $T_{ref}$, khâu tích phân khử sai lệch xác lập, nhưng phải tự tạo toàn bộ trợ lực.
- Hình 3.5.
- Ba thành phần (3.25)-(3.28): $u_P=K_pe_T$; $u_I=\int(K_ie_T+K_{aw}\Delta T_a)\,d\tau$; $u_D=K_d\dot T_{s,f}$ trên tín hiệu đo đã lọc.
- Ba cải tiến thực tế (mục 2.7.2, 3.4.2), mỗi cái một dòng:
  - Vi phân chỉ trên $T_{s,m}$ ($c=0$), không đạo hàm $T_{ref}$.
  - Lọc bậc nhất $\tau_f=T_d/N$.
  - Chống bão hòa tính ngược, $K_{aw}=1/\sqrt{T_iT_d}$ (3.30).
- Chỉ bốn tham số cần chỉnh: $K_p$, $T_i$, $T_d$, $N$.
- Lý do chọn PID: đã có tiền lệ trong vòng mô-men EPS [3,7], và có thể ghép song song mà không thay toàn bộ bộ điều khiển. Nói thẳng: PID không phải bộ phản hồi tối ưu nhất ([7] cho thấy lead-lag tốt hơn PID); trọng tâm là cấu trúc ghép song song.

### Slide 11. MapPID đề xuất (1.2 phút) — slide quan trọng nhất phần C
**Thông điệp:** giữ nguyên bản đồ và khâu bù đã hiệu chỉnh, cộng thêm nhánh PID song song; nhánh PID chỉ gánh phần bản đồ không tự làm được.
- Hình 3.6 lớn.
- Công thức (3.31): $T_{a,cmd}=u_{map}+u_{PID}$.
- Đặc tính xác lập (3.33): $u_{PID,ss}=T_r(v,a_y,\mu)-T_{ref}-M(v,T_{ref})$.
- Giải thích bằng ví dụ (đây là phần hội đồng dễ nhớ nhất):
  - Ở điểm bản đồ khớp đường khô: $u_{PID,ss}=T_r(\mu)-T_r(0.8)$. Trên đường khô bằng 0; khi μ giảm thì âm, đúng bằng lượng $T_r$ bị sụt. Nghĩa là nhánh PID rút bớt đúng phần trợ lực thừa.
  - Ở vùng bản đồ bị cắt dốc: $u_{PID,ss}$ bù thêm phần trợ lực bản đồ còn thiếu.
  - So với PID độc lập ($M=0$): khâu tích phân phải gánh toàn bộ $T_r-T_{ref}$.
- Hai lưu ý cần nói (để hội đồng không bắt lỗi):
  - Kết luận xác lập cần vòng kín ổn định và động cơ không bão hòa.
  - Mặt trái (mục 3.5.2): gần giới hạn bám, $a_y$ bão hòa nên $T_{ref}$ đứng yên, nhánh PID giữ $T_s$ không đổi, che mất tín hiệu "vô-lăng nhẹ đi báo sắp trượt". Luận văn chưa khảo sát vùng này.
- Tích hợp vào xe có sẵn (mục 3.5.3): cần hai bước, là lập bảng mục tiêu khớp bản đồ đường khô của xe và chỉnh bốn tham số nhánh PID.

### Slide 12. So sánh cấu trúc ba bộ (30 giây)
**Thông điệp:** ba bộ dùng chung giới hạn, động cơ, cảm biến; khác nhau duy nhất ở cách tính $T_{a,cmd}$.
- Bảng 3.3 rút gọn, bốn hàng: tín hiệu đo | bản đồ và khâu bù | khâu tích phân | tham số phải chỉnh | thay đổi $T_s$ khi μ giảm ($\Delta T_r/(1+\bar s)$ với Map, bằng 0 với PID và MapPID).
- Câu chuyển: "Để so sánh công bằng thì ba bộ phải được chọn tham số theo cùng một quy trình. Đó là phần tiếp theo."

---

## D. Phương pháp hiệu chỉnh tham số (slide 13-18, 5 phút) — TRỌNG TÂM 2

### Slide 13. Tổng quan quy trình hiệu chỉnh (40 giây)
**Thông điệp:** một quy trình chung cho cả ba bộ: cùng kịch bản, cùng chỉ tiêu, cùng ràng buộc, cùng quy tắc chọn; tham số chốt xong mới đánh giá.
- Vẽ một sơ đồ luồng ngang (tự vẽ, luận văn không có hình này):
  `Lưới tìm (thô → mịn, seed cục bộ)` → `Sàng lọc tuyến tính 68 điểm làm việc` → `Mô phỏng CALIB 5 seed chung` → `Mặt Pareto safe/full` → `Phép thử nhiễu loạn phi tuyến` → `Chọn theo J = R̄·S̄` → `Khóa tham số` → `Đánh giá trên 3 kịch bản mới, 5 seed mới`
- Biến cần chỉnh: Map có 2 biến ngoài ($K_{max}$, $g_{min}$ của khâu trễ pha); PID và MapPID mỗi bộ 4 biến ($K_p$, $T_i$, $T_d$, $N$). Ở MapPID, bản đồ và khâu bù giữ nguyên như Map.
- Tách seed: hiệu chỉnh dùng 99990-99994, đánh giá dùng 99995-99999.

### Slide 14. Kịch bản hiệu chỉnh CALIB (50 giây)
**Thông điệp:** CALIB 140 s phủ ba chế độ của bài toán: giữ cua, lái liên tục, đổi μ.
- Đồ thị góc vô-lăng và vận tốc theo thời gian của CALIB, tô màu ba nhóm cửa sổ (nếu không có sẵn, dùng Bảng 4.1 và Bảng A.1).
- Bảng 4.1 rút gọn:

| Nhóm | Nội dung | Số cửa sổ |
|---|---|---|
| static | giây cuối của mỗi đoạn giữ cua 0.10/0.20/0.30 g, 9 vận tốc 20-100 km/h | 26 |
| dyn | 2 s vào mỗi mức + sin chu kỳ 2 s (0.30 g) và 1 s (0.15 g) từ 40 km/h | 26 + 14 |
| mu | 60 km/h, 0.30 g, μ = 0.8 → 0.35 → 0.8 | 2 |

- Ví dụ để nói: "Sin chu kỳ 2 s và 1 s tức 0.5 và 1 Hz, nằm trong dải lái thường 0.2 đến 2 Hz [15]."

### Slide 15. Hai chỉ tiêu tối ưu R, S và điều kiện giữ cua e_rel (1 phút)
**Thông điệp:** R đo sai số bám theo phần trăm mục tiêu, S đo độ ồn trợ lực trên 5 Hz; hai chỉ tiêu này đối nghịch nhau.
- Sai số bám từng nhóm (4.1): $R_g=100\cdot\mathrm{RMS}_g(e_T)/\mathrm{mean}_g|T_{ref}|$.
- Gộp ba nhóm bằng trung bình nhân có sàn 1 % (4.2): $R=\left[\prod_g\max(R_g,1)\right]^{1/3}$.
  - Ví dụ giải thích vì sao trung bình nhân: nhóm dyn dài 87 s, static 26 s, mu chỉ 4 s. Nếu cộng thì nhóm mu gần như bị bỏ qua. Với trung bình nhân, giảm bất kỳ nhóm nào 10 % thì R giảm 3.4 %.
- Độ ồn (4.3)-(4.4): lọc thông thấp bậc nhất 5 Hz ($\tau_S=31.83$ ms) trên $T_a$, rồi lấy RMS của phần dư. Lưu ý: S gồm cả nhiễu lẫn phần tần số cao khi đảo lái gấp.
- Điều kiện giữ cua (4.5), (4.7): $e_{rel}$ là độ lệch trung bình tương đối lớn nhất trên 26 cửa sổ static, lấy seed xấu nhất, phải $\le 10\,\%$.
- Mỗi ứng viên chạy 5 seed rồi lấy trung bình $\bar R$, $\bar S$ (4.6).

### Slide 16. Ba lớp ràng buộc (50 giây)
**Thông điệp:** ứng viên phải qua ba lớp: cấu trúc, tuyến tính hóa, nhiễu loạn phi tuyến.
- Trình bày thành ba khối dọc:
  1. **Cấu trúc:** $T_d<T_i$; ở 2 Hz, khâu trễ pha và bộ lọc vi phân phải giữ biên độ $\ge 1/\sqrt2$ (−3 dB), tức $\tau_f\le 79.6$ ms.
  2. **Tuyến tính hóa:** 68 mô hình (17 vận tốc × 4 điểm làm việc, có động cơ và 1 ms trễ dự phòng). Dự trữ pha $\ge 30°$, dự trữ độ lợi $\ge 2$ ([22]: 30-45°, 1.7-4.0). Riêng khâu bù Map: dự trữ pha $\ge 45°$ theo [2].
  3. **Phi tuyến:** chạy lại CALIB với độ lợi động cơ ×2 và thêm 1 ms trễ: $\rho_{gain}=R_{gain}/R_{nom}\le2$, $\rho_{delay}\le2$ (4.8).
- Ví dụ để nói: "Trễ đo trên vi điều khiển là 2.1 đến 2.8 ms, lớn hơn 1 ms dự phòng, nên em chạy thêm trễ tới 10 ms: cả ba bộ vẫn ổn định, $\rho_{delay}\le1.45$."

### Slide 17. Tìm kiếm trên lưới và chọn trên mặt Pareto (1 phút)
**Thông điệp:** tập ứng viên không bị trội ở cả R và S tạo thành mặt Pareto; điểm cuối được chọn bằng tích $J=\bar R\bar S$.
- Hình 4.1 (mặt Pareto ba bộ, điểm đặc là full, điểm rỗng là safe, vòng tròn đen là điểm chọn).
- Bên phải, ba ý:
  - **Tìm kiếm:** lưới thô → mịn, mỗi bộ một seed cục bộ riêng (00000, 10000, 30000). Chọn lưới thay cho tối ưu gradient vì hàm mục tiêu có điểm gãy (vùng chết, bão hòa, điều kiện loại cứng) và cần kết quả tái lập được. Map có thêm vòng trong: chọn bốn hằng số thời gian khâu bù để cực tiểu độ lợi tần số cao $K_{max}\tau_{1,in}\tau_{2,in}/(\tau_{1,out}\tau_{2,out})$.
  - **Hai mặt Pareto:** safe (chỉ ổn định và bền vững) và full (thêm $e_{rel,max}\le10\,\%$). Chọn trên full; nếu full rỗng mới lùi về safe.
  - **Quy tắc chọn:** $J=\bar R\bar S$ nhỏ nhất (4.9); các điểm trong 3 % quanh $J$ nhỏ nhất xem như hòa, ưu tiên dự trữ pha lớn hơn.
- Ví dụ vì sao dùng tích: không phụ thuộc đơn vị, không cần đặt trọng số; giảm R 10 % có giá trị như giảm S 10 %. Trên đồ thị log-log, điểm chọn là tiếp điểm của mặt Pareto với đường dốc −1.
- Bảng đếm ứng viên (Phụ lục B):

| Bộ | Mô phỏng cục bộ | Vào tập seed chung | Qua điều kiện giữ cua | Mặt safe | Mặt full |
|---|---|---|---|---|---|
| Map | 149 | 80 | 17 | 58 | **0** |
| PID | 184 | 134 | 99 | 44 | 31 |
| MapPID | 225 | 187 | 142 | 33 | 22 |

### Slide 18. Kết quả hiệu chỉnh và vì sao Map lệch 26.2 % (1 phút)
**Thông điệp:** PID và MapPID chọn được trên mặt full; Map phải chọn trên mặt safe, và phần lớn độ lệch 26.2 % của Map đến từ ma sát khô cột lái chứ không phải từ bản đồ.
- Bảng 4.2 rút gọn (chỉ hàng chính) và Bảng 4.3:

| | Map | PID | MapPID |
|---|---|---|---|
| Tham số | $K_{max}=6.77$ | $K_p=2.90$, $T_i=34.2$ ms, $T_d=23.3$ ms, $N=19.3$ | $K_p=2.08$, $T_i=24.0$ ms, $T_d=23.3$ ms, $N=14.2$ |
| $\bar R$ (%) | 12.1 | 3.22 | **2.53** |
| $\bar S$ (N·m) | **0.440** | 0.778 | 0.795 |
| $J$ | 5.31 | 2.51 | **2.01** |
| $e_{rel,max}$ (%) | 26.2 | 2.09 | 1.81 |
| Mặt chọn | safe | full | full |

- Giải thích 26.2 % bằng ba phép thử (mục 4.2.5), mỗi phép một dòng:
  - Đặt $T_f=0$: còn 6.01 %, sát mức tính tĩnh 5.73 %.
  - Giữ cua 2 s / 3 s / 4 s: 25.4 % / 11.1 % / 5.9 %. Ma sát làm cột lái hồi chậm, hằng số thời gian khoảng $cT_f/K=1.4$ s.
  - Đổi hệ số làm trơn $c$ = 30 / 300 / 1000 s/rad: 6.0 / 56.0 / 75.7 %, trong khi PID và MapPID không quá 3.6 %.
- Câu kết: "Phần do bản đồ chỉ khoảng 6 %, dưới ngưỡng. Khâu tích phân của PID và MapPID tự bù ma sát mà không cần biết $T_f$."
- Lưu ý trung thực: $T_d$ của PID và MapPID nằm sát cận dưới 20 ms của miền tìm.

---

## E. Đánh giá (slide 19-24, 4.5 phút) — TRỌNG TÂM 3

### Slide 19. Ba kịch bản đánh giá và chỉ tiêu (50 giây)
**Thông điệp:** tham số đã khóa, đánh giá trên ba kịch bản 100 s độc lập với CALIB, mỗi kịch bản chạy 5 seed nhiễu mới.
- Bảng 4.4 rút gọn:

| Kịch bản | Nội dung |
|---|---|
| STEADY | đường khô, 11 mức giữ cua ở 25/45/65/85 km/h, 0.15 đến 0.38 g |
| SLIP | giảm, tăng tốc 90 → 45 → 90 km/h; thang μ 0.8 → 0.5 → 0.33 → 0.24 → 0.8 ở 60 km/h; vũng nước μ = 0.2 dài 2 s ở 80 km/h |
| WEAVE | quanh tâm 95 km/h; hai lần chuyển làn đôi (lần hai có vũng 0.4 s); sin chu kỳ ngắn dần đến 0.67 s; μ = 0.3 |

- Ba chỉ tiêu:
  - $E_{RMS}$ (4.10), đơn vị N·m, trên toàn kịch bản.
  - $\epsilon_w$ (4.11), độ lệch có dấu từng cửa sổ: âm nghĩa là vô-lăng nhẹ hơn mục tiêu (trợ lực thừa).
  - $\Delta(A,B)$ (4.12), so theo từng cặp seed để triệt phần nhiễu chung.

### Slide 20. STEADY: đường khô (50 giây)
**Thông điệp:** trên đường khô, PID và MapPID giữ cua sát mục tiêu; Map lệch ở tải cao vì trần độ dốc, nhưng êm hơn khi tải nhẹ và đi thẳng.
- Hình 4.2.
- Số cần nói:
  - Map: ở 45 km/h, 0.35 g, cuối đoạn giữ 4 s vẫn nặng hơn mục tiêu 32.3 % (tính tĩnh dự báo 29.47 %). Lưu ý 0.35 g nằm ngoài dải hiệu chỉnh 0.1-0.3 g; trong dải đó lệch lớn nhất là 9.53 %.
  - PID, MapPID: $|\epsilon_w|<0.43\,\%$ ở cả 11 cửa sổ.
  - Đi thẳng (95-100 s): độ lệch chuẩn $T_s$ của Map 0.003 N·m, PID 0.11, MapPID 0.13 N·m (do vùng chết của bản đồ).
- Lưu ý khi nói: $E_{RMS}$ của PID và MapPID (0.25 N·m) chủ yếu do một lần chạm trần $T_{a,max}$ ở giây 9-10 (chiếm 81 % tổng bình phương sai số). Với trần phẳng 40 N·m, giá trị này còn 0.112 N·m.

### Slide 21. SLIP: hệ số bám giảm, kết quả quan trọng nhất (1.2 phút)
**Thông điệp:** khi μ giảm từng bậc, Map để vô-lăng nhẹ dần tới −13.9 % (không đạt), còn PID và MapPID giữ trong 0.25 % mà không cần biết μ.
- Hình 4.4 (thang hệ số bám: $T_s$, $T_a$, μ).
- Bảng 4.7, để to, đây là bảng chấm theo chỉ tiêu ở slide 2:

| $\epsilon_w$ (%) | Map | PID | MapPID |
|---|---|---|---|
| μ = 0.5 | −1.52 | −0.15 | −0.16 |
| μ = 0.33 | −6.42 | −0.02 | −0.05 |
| μ = 0.24 | **−13.94** | +0.13 | +0.12 |
| $|\epsilon_w|\le10\,\%$ | **Không đạt** | Đạt | Đạt |
| Không dùng μ | Đạt | Đạt | Đạt |

- Nói: "Chiều lệch của Map khớp đúng công thức (3.24) ở slide 9. Trên Hình 4.4b có thể thấy hai bộ phản hồi đã rút bớt trợ lực đúng như (3.33)."
- Thêm một dòng: vũng nước μ = 0.2: Map −12.56 %, PID −0.84 %, MapPID −0.51 %.
- Một dòng về đoạn tăng giảm tốc: Map lệch +11.6 % / −9.3 % theo chiều đổi vận tốc; khi $T_f=0$ thì còn +1.49 / +0.59 %, nên nguyên nhân là ma sát.

### Slide 22. WEAVE: đánh lái liên tục (50 giây)
**Thông điệp:** khi lái liên tục, hai bộ phản hồi bám sát hơn Map nhiều; MapPID kém PID khoảng 11 % về sai số nhưng ồn ít hơn 15 %.
- Hình 4.5.
- Số cần nói: ở 70 km/h, chu kỳ 3.33 / 1.25 / 0.67 s, RMS sai số của Map 1.71 / 2.35 / 2.64 N·m; PID 0.169 / 0.276 / 0.462; MapPID 0.182 / 0.309 / 0.522.
- Giải thích khoảng kém bằng phép tắt nhánh bản đồ ($M=0$): $E_{RMS}$ còn tăng thêm 1.9 % và cao hơn PID 13.0 %, vậy khoảng kém do $K_p$ của nhánh PID nhỏ hơn (2.08 so với 2.90), không do nhánh bản đồ.
- Lưu ý trung thực: chu kỳ 0.67 s (1.5 Hz) nhanh hơn sin nhanh nhất của CALIB (1 s), nên ở đây hai bộ chạy ngoài dải đã dùng để hiệu chỉnh.

### Slide 23. Tổng hợp ba kịch bản (1 phút)
**Thông điệp:** MapPID giảm sai số bám của Map 3.5 đến 6.5 lần, đổi lại độ ồn tăng; so với PID thì êm hơn ở cả ba kịch bản, còn sai số bám hơn hay kém tùy kịch bản.
- Bảng 4.5 (trung bình 5 seed):

| Kịch bản | Bộ | $E_{RMS}$ (N·m) | $S$ (N·m) |
|---|---|---|---|
| STEADY | Map / PID / MapPID | 1.059 / 0.250 / 0.250 | 0.198 / 0.565 / 0.515 |
| SLIP | Map / PID / MapPID | 0.690 / 0.206 / 0.196 | 0.203 / 0.490 / 0.482 |
| WEAVE | Map / PID / MapPID | 1.451 / 0.200 / 0.222 | 0.290 / 0.890 / 0.756 |

- Bảng 4.6 (MapPID so với PID, theo cặp seed): $E_{RMS}$ STEADY +0.09 % (ngang), SLIP −4.64 %, WEAVE +10.93 %; $S$ −8.9 / −1.6 / −15.1 %.
- Tỉ số giảm so với Map: 4.24 (STEADY), 3.51 (SLIP), 6.54 (WEAVE).
- Câu trung thực nên nói (hội đồng sẽ đánh giá cao): "Khoảng một nửa sai số của Map ở STEADY và WEAVE là phần ma sát khô mà khâu tích phân tự bù. Khi bỏ ma sát ở cả ba bộ, các tỉ số còn 3.46, 2.32 và 3.38 lần. Như vậy MapPID vẫn tốt hơn Map nhiều lần, nhưng một phần lợi thế không đến từ chuyện μ."
- Gợi ý đồ họa: biểu đồ cột hai trục ($E_{RMS}$ và $S$) theo ba kịch bản, ba màu cố định cho Map, PID, MapPID trong toàn bộ slide.

### Slide 24. Độ nhạy theo cánh tay đòn của lốp (40 giây)
**Thông điệp:** khi $t_0$ hoặc $e_c$ lệch khỏi giá trị dùng để dựng bản đồ, Map lệch rất nhiều, còn PID và MapPID vẫn giữ cua dưới 0.7 %; thứ hạng ba bộ không đổi.
- Bảng 4.8 rút gọn, chỉ cột $|\epsilon_w|_{max}$:

| Biến thể | Map | PID | MapPID |
|---|---|---|---|
| Danh định | 9.53 % | 0.70 % | 0.64 % |
| $t_0$ +25 % | 54.27 % | 0.70 % | 0.64 % |
| $e_c$ +50 % | 102.15 % | 0.70 % | 0.64 % |
| $t_0$ −50 % | 13.69 % | 0.70 % | 0.64 % |

- Một dòng: $E_{RMS}$ của PID và MapPID vẫn tăng khi cánh tay đòn dài ra (chạm $T_{a,max}$ nhiều hơn), nhưng thứ hạng giữ nguyên.

---

## F. Dữ liệu xe thật và vi điều khiển (slide 25-26, 1.5 phút)

### Slide 25. Đối chiếu mô hình lốp, thân xe với số đo Golf VII (45 giây)
**Thông điệp:** cấu trúc mô hình lốp và thân xe bám được số đo của một xe thật, nhưng bộ thông số mô phỏng không phải của chiếc xe đó.
- Hình 5.1.
- Số cần nói: dải 0.1-0.4 g, NRMSE của $a_y$ là 20.6 % (thông số nhận dạng), 35.2 % (thông số luận văn), 67.5 % (mô hình động học bỏ lốp). Sai số $a_y$ 0.025-0.029 g qua bốn cách chia tệp.
- Độ cứng lốp nhận dạng chỉ bằng 40 % và 47 % bộ thông số luận văn.
- Giới hạn: không đối chiếu được phương trình cột lái và $T_r$ (dữ liệu không có mô-men trợ lực); chỉ có đường khô.
- Dùng chữ "đối chiếu" hoặc "thử nghiệm với dữ liệu đo", không dùng "kiểm chứng".

### Slide 26. Cài đặt trên vi điều khiển STM32F411 (45 giây)
**Thông điệp:** mã C của ba bộ chạy kịp chu kỳ 1 ms, tính đúng lệnh, và giữ nguyên thứ hạng sai số bám như mô phỏng.
- Hình 5.2 (cấu trúc hệ thử) và ảnh Hình 5.3 nhỏ.
- Ba con số:
  - 0 nhịp lỡ trên 1 501 408 nhịp; thời gian tính lớn nhất 15.1 µs (1.5 % chu kỳ).
  - Lệnh trên chip lệch bản số thực kép không quá $1.4\times10^{-3}$ N·m (0.015 % biên độ).
  - Trễ hiệu dụng 2.1 đến 2.8 ms; thứ hạng $E_{RMS}$ giữ nguyên ở cả 15 lần chạy.
- Giới hạn: đây là PIL (Processor-In-the-Loop), không phải HIL hay xe thật; một seed, một bo mạch.

---

## G. Kết luận (slide 27-28, 1 phút)

### Slide 27. Kết luận, hạn chế, hướng phát triển (55 giây)
- **Kết luận (3 dòng):**
  1. Chứng minh bằng cân bằng tĩnh: bản đồ có trần độ dốc không tự khử được trợ lực thừa; nhánh tích phân khử được (3.24), (3.33).
  2. Cùng một quy trình hiệu chỉnh trên mặt Pareto, MapPID giảm $E_{RMS}$ của Map 3.5 đến 6.5 lần và đạt chỉ tiêu 10 % ở mọi bậc μ, không cần biết μ, không sửa bản đồ.
  3. So với PID đứng riêng: êm hơn ở cả ba kịch bản, sai số bám ngang (STEADY), tốt hơn (SLIP), kém hơn (WEAVE).
- **Hạn chế (3 dòng, chọn ba cái quan trọng nhất trong tám cái ở mục 6.2):** chỉ mô phỏng trên một bộ thông số, góc vô-lăng đặt trước, chưa thử trên xe; Map mốc chưa có khối bù ma sát như ECU thương mại; $T_{a,max}$ suy từ mô hình, không phải động cơ thật.
- **Hướng phát triển (3 dòng):** HIL và nhận dạng trên xe cụ thể; thêm sin nhanh hơn 1 s vào CALIB để chỉnh lại nhánh PID; nhánh PID thích nghi theo tải và μ.

### Slide 28. Cảm ơn và mời hội đồng đặt câu hỏi (5 giây)
- Thêm một dòng nhỏ: bài báo JSTT đang chuẩn bị (mục Danh mục công trình).

---

## Slide dự phòng (đặt sau slide cảm ơn, chỉ mở khi được hỏi)

| Slide dự phòng | Dùng khi bị hỏi về | Nội dung |
|---|---|---|
| B1 | thông số mô hình | Bảng 3.2 đầy đủ, ghi rõ cột "nguồn / chọn / tính" |
| B2 | cảm biến | Bảng 3.1 |
| B3 | các công trình liên quan | Bảng 1.1 đầy đủ (chín công trình và hạn chế) |
| B4 | cửa sổ CALIB | Bảng A.1 |
| B5 | miền tìm kiếm | Bảng B.1 và bảng đếm ứng viên |
| B6 | tham số đầy đủ | Bảng 4.2 đầy đủ ($K_i$, $K_d$, $\tau_f$, $K_{aw}$) |
| B7 | ma sát, $c$, $T_f=0$ | ba phép thử ở slide 18 với số chi tiết |
| B8 | trần $T_{a,max}$ | kết quả trần phẳng 40 N·m: STEADY 0.112, SLIP 0.106 / 0.104 N·m, Δ SLIP −2.0 ± 1.9 % (hòa) |
| B9 | trễ | Bảng 5.6 và kết quả trễ 10 ms ($\rho_{delay}\le1.45$) |
| B10 | Golf VII chi tiết | Bảng 5.2, 5.3 |

---

## Gợi ý dựng slide

- **Ba màu cố định** cho ba bộ trên mọi hình, bảng, biểu đồ (ví dụ Map xám, PID xanh dương, MapPID đỏ). Hội đồng sẽ nhận ra bộ nào mà không cần đọc chú giải.
- **Tiêu đề là câu khẳng định** (xem "Thông điệp" của từng slide). Có thể chép gần nguyên văn.
- **Mỗi slide tối đa một hình lớn, ba gạch đầu dòng, một công thức chính.** Phần chi tiết để trong lời nói hoặc slide dự phòng.
- **Số trang trên slide** để hội đồng hỏi "slide 17" cho nhanh.
- **Hình lấy lại từ luận văn**, nhưng tăng cỡ chữ trục lên ít nhất 18 pt. Các hình cần dùng: 2.1, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4, 3.6, 4.1, 4.2, 4.4, 4.5, 5.1, 5.2. Hình duy nhất phải vẽ mới là sơ đồ luồng quy trình hiệu chỉnh ở slide 13.
- **Thuật ngữ:** viết tắt nào cũng giải thích ở lần đầu (EPS, C-EPS, ECU, PID, JND, CALIB, PIL, RMS). Thống nhất với luận văn: "trợ lực thừa", "hệ số bám", "mô-men thanh xoắn", "mô-men lái mục tiêu".
- **Tập nói:** bấm giờ từng phần. Phần A không được quá 1.5 phút. Nếu phần B vượt 5 phút thì bớt lời ở slide 6, đừng cắt slide 5.

**Phương án rút còn 20 phút (bỏ khoảng 3 phút):** không cắt phần mô hình hóa. Bỏ slide 12 (nói một câu ở cuối slide 11); gộp slide 6 vào slide 3 (chỉ nêu động cơ và cảm biến bằng một dòng); slide 24 chỉ nói một câu; gộp slide 25 và 26 thành một slide.

---

## Câu hỏi hội đồng dễ hỏi và ý trả lời

1. **"Map lệch 26 % có phải do em chọn Map yếu để MapPID trông tốt hơn?"**
   Ba bộ dùng chung quy trình chọn tham số. Không có bộ Map nào trong miền tìm kiếm vừa bền vững vừa giữ cua dưới 10 % (mặt full rỗng). Phần lớn 26.2 % là do ma sát khô cột lái: khi $T_f=0$ còn 6.0 %, khi giữ cua 4 s còn 5.9 %. Khi bỏ ma sát ở cả ba bộ, MapPID vẫn giảm sai số của Map 2.3 đến 3.5 lần. Map trong luận văn chưa có khối bù ma sát như ECU thương mại; luận văn đã nêu điều này ở mục 6.2.

2. **"Vậy MapPID có tốt hơn PID không?"**
   Không vượt trội nhất quán. MapPID êm hơn PID ở cả ba kịch bản (−8.9, −1.6, −15.1 %). Sai số bám thì ngang ở STEADY, tốt hơn 4.6 % ở SLIP, kém 10.9 % ở WEAVE. Khoảng kém ở WEAVE là do $K_p$ nhánh PID nhỏ hơn (phép tắt bản đồ). Lợi thế ở SLIP gắn với các đoạn chạm giới hạn trợ lực, vì với trần phẳng 40 N·m thì hai bộ hòa. Ưu điểm thực tế của MapPID: giữ bản đồ đã hiệu chỉnh trên xe, chỉ thêm bốn tham số.

3. **"Sao không ước lượng μ như các nghiên cứu khác?"**
   Vì mục tiêu là không cần khâu nhận dạng mặt đường. Khâu tích phân khử sai lệch xác lập với mọi μ, theo (3.33).

4. **"Mô-men lái mục tiêu lấy từ đâu, có đáng tin không?"**
   Từ bảng mô-men vô-lăng ưa thích của Li và Xia [13], có xu hướng khớp số đo trên xe [16]; chỉ cần $v$ và $a_y$ có sẵn trên xe. Hạn chế: bảng tĩnh nhưng dùng làm giá trị đặt tức thời; $a_y$ chịu ảnh hưởng mặt đường dốc ngang (dốc 2 % tạo khoảng 0.02 g, ứng với $T_{ref}$ 0.24 đến 0.72 N·m).

5. **"Mốc 10 % ở đâu ra?"**
   Từ JND của Deborne [21]: 10.2 đến 18 % tùy mức mô-men và chiều quay. Luận văn lấy 10 %, thấp hơn mọi giá trị đo. Lưu ý JND đo khi xe đứng yên, nên đây là thước đo định lượng, không phải kết luận về cảm giác lái.

6. **"Tại sao dùng tìm kiếm trên lưới mà không dùng GA, PSO, gradient?"**
   Hàm mục tiêu có điểm gãy không khả vi (vùng chết, bão hòa, điều kiện loại cứng), và lưới cho kết quả tái lập được. Lưới thô rồi mịn, sau đó đánh giá lại trên 5 seed chung.

7. **"Tại sao chọn theo tích $J=\bar R\bar S$?"**
   Không phụ thuộc đơn vị, không cần trọng số tùy ý; giảm 10 % R tương đương giảm 10 % S. Ngưỡng hòa 3 % là lựa chọn của luận văn.

8. **"Năm seed có ý nghĩa gì?"**
   Chỉ thay chuỗi nhiễu cảm biến trên cùng một xe, nên cho biết thứ hạng có ổn định trước nhiễu hay không, không đại diện cho các xe khác. Độ nhạy theo thông số xe được xét riêng ở mục 4.8.

9. **"Giữ $T_s$ bằng mục tiêu có làm người lái mất cảm giác sắp trượt không?"**
   Có thể, gần giới hạn bám (mục 3.5.2). Khi μ giảm với góc lái giữ nguyên thì $a_y$ giảm nên vô-lăng vẫn nhẹ đi theo; nhưng khi lốp cận bão hòa mà đánh thêm lái thì tín hiệu này bị che. Luận văn chưa khảo sát; hướng xử lý là giới hạn biên độ bù hoặc mục tiêu có xét độ bám.

10. **"$T_{a,max}$ chỉ 9.8 N·m, trong khi động cơ thật 40 đến 95 N·m?"**
    Giới hạn này suy từ nhu cầu đường khô của mô hình, dùng chung cho cả ba bộ. Với trần phẳng 40 N·m: sai số của PID và MapPID giảm khoảng một nửa, và lợi thế của MapPID so với PID ở SLIP không còn. Thứ hạng so với Map không đổi.

11. **"Mô hình đã kiểm tra trên xe thật chưa?"**
    Chỉ phần lốp và thân xe, với dữ liệu công khai Golf VII trên đường khô. Cột lái và $T_r$ chưa đối chiếu được vì dữ liệu không có mô-men trợ lực. Bộ thông số mô phỏng không phải của Golf (độ cứng lốp nhận dạng chỉ 40 và 47 %).

12. **"Trễ thật trên ECU lớn hơn thì sao?"**
    Trên hệ thử đo được 2.1 đến 2.8 ms. Trong mô phỏng một seed, trễ tới 10 ms cả ba bộ vẫn ổn định và giữ thứ hạng R, nhưng khoảng độ ồn giữa MapPID và PID giãn rõ từ 8 ms.

13. **"Tại sao PID mà không dùng điều khiển trượt, LQR, mờ?"**
    Trọng tâm là cấu trúc ghép song song vào bản đồ sẵn có, không phải tối ưu thuật toán phản hồi. PID đã dùng trong vòng mô-men EPS [3,7], chỉ có bốn tham số và cài lên ECU dễ (15.1 µs trên STM32F411). Thay nhánh PID bằng bộ khác là hướng mở.
