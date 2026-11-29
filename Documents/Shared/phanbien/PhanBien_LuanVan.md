# PHẢN BIỆN GIẢ ĐỊNH LUẬN VĂN (bản đọc lại từ đầu, 2026-11-20)

Đóng vai thầy phản biện, đọc toàn bộ `Documents/Thesis/luanvan.txt` hiện tại. Bản này có bảy chương, 100 trang, gồm bìa, lời cam đoan, tóm tắt tiếng Việt và tiếng Anh, danh mục ký hiệu và viết tắt, Chương 1 đến 7, danh mục công trình, tài liệu [1]-[32], phụ lục A-C và lý lịch.

Đọc độc lập, không dựa vào bản nhận xét trước.

Ba thông tin được kiểm lại tại nguồn gốc trong lúc đọc:
- Trang FHWA [9]: con số 77 % đúng.
- Trang JKK [28]: không nêu mã tuyến, giấy phép hay năm công bố.
- Sách Pacejka [18], trang 341: phương trình (7.7) đúng như luận văn dẫn.

**Mức độ:**
- **A**: sai sự kiện, sai kiến thức, hoặc lỗi kỹ thuật của bản dựng. Phải sửa trước khi nộp.
- **B**: lập luận yếu, nói quá dữ liệu, hoặc câu hỏi phản biện gần như chắc chắn gặp. Nên sửa câu chữ, thêm phân tích hoặc chuẩn bị câu trả lời.
- **C**: hình thức, trích dẫn, số liệu nhỏ.

Vị trí ghi theo số mục của luận văn hiện tại.

---

## 0. Mười điểm nguy hiểm nhất

| # | Điểm | Mức | Mục |
|---|---|---|---|
| 1 | Phụ lục C dẫn hai bộ dữ liệu bằng số [29], [30], nhưng hai số này hiện là auto-data và ADAC | A | A1 |
| 2 | Gọi là "sai số xác lập do ma sát khô" trong khi mô hình ma sát tanh không có ma sát ở trạng thái cân bằng | A | A2 |
| 3 | Mục tiêu tính từ a_y đo: mặt đường có độ dốc ngang hoặc thân xe lắc làm cảm biến báo a_y ≠ 0 khi đi thẳng, nên PID và MapPID tạo mô-men kéo lệch tay lái | B | B1 |
| 4 | Bảng mô-men ưa thích ở trạng thái xác lập bị dùng làm mục tiêu tức thời, và vùng dưới 0.1 g là phần nội suy do luận văn tự thêm | B | B2 |
| 5 | Map làm mốc không có logic bù ma sát, trong khi Chương 1 nói EPS thật có | B | B3 |
| 6 | Người lái là nguồn góc cứng vô hạn, có thể phóng đại các quá độ mô-men (vọt 6 N·m, trợ lực ngược 24 %, đỉnh khi bám trở lại) | B | B4 |
| 7 | Trợ lực ngược tới 24 % thời gian và đỉnh mô-men khi hệ số bám trở lại: chưa phân tích, liên quan an toàn | B | B5 |
| 8 | "Giữ nguyên cảm giác lái" và "mỗi xe chỉ cần chỉnh bốn tham số" mâu thuẫn với chính mục 3.4.3 và 5.2 | B | B7 |
| 9 | Hai xe thật lệch xe đại diện gấp 2–3 lần (Chương 6), trong khi độ bền chỉ xét ±20 % | B | B10 |
| 10 | Họ tên trên bìa và tên đề tài cần đối chiếu với giấy tờ chính thức | A | A3 |

---

## A. Sai sự kiện, sai kiến thức, lỗi bản dựng

### A1. Phụ lục C dẫn sai số tài liệu
- **ĐÃ XỬ LÝ (2026-11-20):** `draft/v2/appC.txt` viết "hai bộ dữ liệu ở Chương 6", không còn số; `tools/renumber_thesis_refs.py` giờ quét cả phần sau danh mục tài liệu đến `@@END` (thử bằng dẫn giả [40]: dừng và báo lỗi). [29], [30] còn lại duy nhất ở Bảng 6.2 là đúng.
- **ĐÃ SỬA 2026-11-20 (Lượt 15):** Phụ lục C viết "hai bộ dữ liệu của Chương 6", không còn số. Quy tắc mới trong `QuyTac_VietLuanVan.md` mục 5: không ghi số tài liệu ở phần đầu và phụ lục.
- **Vị trí:** C.1, câu "Số đo của hai bộ dữ liệu [29], [30] nằm ngoài kho mã".
- **Vấn đề:** trong danh mục cuối, [29] là auto-data.net và [30] là ADAC. Hai bộ dữ liệu thật là [27] (KIT) và [28] (JKK).
- **Nguyên nhân:** script `tools/renumber_thesis_refs.py` chỉ đánh số lại từ "CHƯƠNG 1." đến "TÀI LIỆU THAM KHẢO". Phụ lục nằm sau nên giữ nguyên số của bản nháp.
- **Sửa (chọn một):**
  - (a) Bỏ số trong phụ lục, viết "hai bộ dữ liệu của Chương 6". Cách này gọn và không vỡ khi đánh số lại.
  - (b) Sửa script để quét cả phụ lục.
- **Kiểm thêm:** các phụ lục khác hiện không có dẫn nào khác.

### A2. "Sai số xác lập do ma sát khô" không khớp với mô hình ma sát của chính luận văn
- **ĐÃ XỬ LÝ (2026-11-20), phương án A và B:** đổi "sai số xác lập/tĩnh" của e_rel thành "sai lệch giữ cua" (mục 1.7, 4.2, 4.5, 7.1, ký hiệu, Phụ lục C); sửa câu "kết quả về cấu trúc" ở 4.5; thêm cơ chế (ma sát tanh làm cột lái về cân bằng chậm, c·T_f/K = 1.4 s ở chỗ bản đồ phẳng), bảng STEADY theo thời gian (`tools/make_friction_decay.py`, hằng số thời gian 0.7-1.3 s) và phép giữ dài (`Model/shared/Sim/script/run_hold_check.m`, kết quả `Result/Compare/Friction/Hold/`): cửa sổ 30 km/h, 0.30 g của Map 25.4 % (seed 99990: 26.05 %) ở h = 1 s rồi 11.1, 5.91, 5.73 % ở h = 2, 3, 4 s; T_f = 0 cho 5.73 % ngay từ đầu. Thêm giới hạn về hệ số c ở 7.2. Chưa chạy lại 25 cửa sổ còn lại và không chọn lại Map; chưa thử theo c (phương án C).
- **Vị trí:** mục 4.5 (sai số tĩnh 26.2 % của Map, còn 6.0 % khi T_f = 0); 5.3 (độ lệch đổi dấu ở SLIP); 7.1 nội dung thứ ba; tóm tắt tiếng Việt ("sai số xác lập lớn của Map chủ yếu do ... ma sát khô") và Abstract.
- **Vấn đề kiến thức:** ma sát được mô hình bằng T_f·tanh(c·θ̇₂) (PT 2.1). Ở trạng thái cân bằng thật (θ̇₂ = 0), số hạng này bằng không. Mục 2.5 cũng tự viết rằng ở cân bằng các số hạng cản và ma sát triệt tiêu (PT 2.16). Vậy ma sát tanh **không thể** gây sai số ở trạng thái xác lập. Điểm cân bằng có ma sát và không có ma sát là một.
- **Giải thích có thể:** trong cửa sổ chấm (giây cuối của đoạn giữ 2–4 s), cột lái chưa xác lập. Quanh vận tốc bằng không, hàm tanh tác dụng như một bộ cản rất lớn: c·T_f = 200 N·m·s/rad, gấp 150 lần C_col (mục 2.2). Khi bản đồ phẳng (vùng chết, hoặc trên điểm hiệu chỉnh cuối), độ cứng phục hồi chỉ còn khoảng K = 143 N·m/rad. Hằng số thời gian bò về cân bằng vì vậy cỡ 200/143 ≈ 1.4 s, cùng bậc với thời gian giữ. Đây là ước lượng của người phản biện, cần kiểm. Mục 5.2 cũng tự nhận "cửa sổ 1 s cuối đoạn giữ 4 s chưa chứng tỏ một trạng thái xác lập thật".
- **Vì sao quan trọng:**
  - e_rel là "cổng độ chính xác tĩnh" (mục 4.2.2, 4.3), và Map bị loại khỏi mặt full vì cổng này (mục 4.5). Nếu e_rel thật ra đo tốc độ bò về cân bằng dưới ma sát, thì cách diễn giải "Map không chính xác tĩnh" là sai tên.
  - Trên xe thật, ma sát Coulomb có vùng dính, nên có sai số trễ thật. Kết luận định tính có thể vẫn đúng ngoài đời, nhưng không đúng theo cơ chế mô hình đang có.
- **Sửa:**
  - Đổi "sai số xác lập/tĩnh" thành "sai lệch trong cửa sổ giữ cua", ở 4.2.2, 4.5, 5.3, 7.1 và hai bản tóm tắt.
  - Thêm một câu giải thích cơ chế: ma sát dạng tanh làm chậm quá trình về cân bằng.
  - Nếu còn thời gian: chạy Map với đoạn giữ dài hơn (ví dụ 10 s) ở cửa sổ xấu nhất (30 km/h, 0.30 g) để xác nhận sai lệch giảm dần về mức của phân tích tĩnh.

### A3. Họ tên và tên đề tài
- **CẬP NHẬT 2026-11-20 (Lượt 16):** thầy chốt tên tiếng Việt là phương án 1 ("Điều khiển trợ lực lái điện cột lái theo mô-men lái mục tiêu khi hệ số bám mặt đường thay đổi") và bảo chỉnh tên tiếng Anh. Luận văn đã dùng tên mới ở bìa và trang nhiệm vụ; tên tiếng Anh là bản dịch sát tên Việt do mình đề xuất, chờ thầy duyệt. Gạch đầu dòng dưới đây về tên đề tài cũ không còn đúng; vấn đề họ tên vẫn còn.
- Bìa, lời cam đoan, danh mục công trình và lý lịch ghi "Trần Minh Tân". Ghi chú làm việc gần đây ghi họ "Trầm". Cần đối chiếu căn cước hoặc quyết định giao đề tài rồi sửa thống nhất mọi chỗ.
- Tên trên bìa ("Trợ lực lái điện cột lái với nhánh phản hồi mô-men ghép song song bản đồ trợ lực") khác tên đăng ký, vốn có "học tăng cường". Nếu đơn điều chỉnh tên (hạn 27/11) chưa được duyệt, hội đồng sẽ hỏi.

---

## B. Lập luận và kiến thức dễ bị hỏi

### B1. Mục tiêu tính từ a_y đo bị ảnh hưởng bởi độ dốc ngang mặt đường và lắc thân xe (điểm mới, nặng)
- **Vấn đề:** cảm biến gia tốc của hệ ổn định điện tử đo lực quán tính riêng, gồm cả thành phần trọng lực khi mặt đường có độ dốc ngang hoặc khi thân xe lắc. Mặt đường có độ dốc ngang để thoát nước (thường vài phần trăm). Khi đó cảm biến báo a_y khoảng 0.02 g dù xe đi thẳng; ngoài ra cảm biến còn có độ lệch không.
- **Hệ quả bằng số của luận văn:**
  - Theo Bảng 2.1 và (2.18), T_ref đi từ 0 lên 1.0–2.6 N·m khi a_y đi từ 0 lên 0.1 g, tức độ dốc khoảng 10–26 N·m/g.
  - Vậy 0.02 g sai lệch cho T_ref khoảng 0.2–0.5 N·m. Con số này lớn hơn vùng chết T_s0 = 0.3 N·m của Map, và cùng bậc với ngưỡng 10 % của mục tiêu.
  - Khâu tích phân của PID và MapPID sẽ ép T_s về giá trị này khi đi thẳng, tức người lái cảm thấy tay lái bị kéo lệch.
  - Map không dùng a_y nên không bị.
  - Mô hình không có độ dốc mặt đường hay độ lệch cảm biến (Bảng 2.2 chỉ có nhiễu trắng), nên mô phỏng không thể thấy hiện tượng này.
- **Hướng xử lý:**
  - Tối thiểu: ghi thành giới hạn ở 7.2.
  - Tốt hơn: nêu hướng tính T_ref từ v·γ (gia tốc hướng tâm suy từ tốc độ quay quanh trục đứng, không chứa trọng lực), có cảm biến sẵn trong hệ ổn định điện tử.
  - Liên quan an toàn chức năng: nhánh PID dựa vào một tín hiệu của hệ khác qua CAN; khi tín hiệu hỏng hoặc kẹt thì bộ điều khiển tạo mô-men sai. Bản đồ không có rủi ro này.

### B2. Bảng mô-men xác lập dùng làm mục tiêu động; vùng dưới 0.1 g là dữ liệu tự thêm
- **Vấn đề:**
  - Bảng 2.1 [13] là mô-men vô-lăng ưa thích khi quay vòng ổn định. Luận văn dùng T_ref(v, a_y(t)) làm mục tiêu tức thời ở mọi chuỗi, cả lái liên tục.
  - a_y trễ sau góc lái (qua động học quay quanh trục đứng và lốp). Vì vậy mục tiêu này đòi mô-men vô-lăng trễ theo a_y, trong khi cảm giác lái tốt trên xe thật thường cho mô-men đi cùng hoặc đi trước góc lái.
  - Dưới 0.1 g, mục tiêu là đoạn nội suy từ điểm không do luận văn thêm (mục 2.6). Đoạn "quanh tâm" của WEAVE (0.05 g) và mọi lúc đi gần thẳng đều được chấm theo dữ liệu tự đặt này.
- **Hệ quả:** Map lệch −76.6 % ngay trên đường khô trong cửa sổ chuyển làn (mục 5.4), và tỉ số 6.54 lần ở WEAVE phản ánh một phần cách định nghĩa mục tiêu.
- **Sửa:**
  - Viết rõ ở 2.6 và 5.4 rằng dùng mục tiêu xác lập cho chuyển động động và cho vùng dưới 0.1 g là lựa chọn của luận văn, chưa có nguồn.
  - Mọi câu về WEAVE nên ghi "theo mục tiêu của luận văn", không khái quát sang cảm giác lái.

### B3. Map làm mốc không có bù ma sát; câu "kết quả về cấu trúc" nói quá
- **Hai sự thật trong chính luận văn:**
  - Mục 1.2.1 viết bộ điều khiển EPS thông thường có thêm logic phụ cho giảm chấn, quán tính và ma sát [7].
  - Map của luận văn chỉ có bản đồ và khâu lead-lag.
- **Hệ quả:** phần lớn lợi thế ở cửa sổ giữ cua của MapPID so với Map đến từ khâu tích phân làm thay việc bù ma sát (mục 4.5: 26.2 % còn 6.0 % khi T_f = 0; mục 5.3: độ lệch đổi dấu biến mất khi T_f = 0).
- **Câu nói quá:** mục 4.5 viết "không tồn tại bộ tham số nào vừa ổn định vững vừa có sai số tĩnh dưới 10 %: đó là kết quả về cấu trúc, không do cách chọn". Thực ra kết quả có điều kiện theo:
  - miền tìm kiếm (Bảng 4.2);
  - phép thử chấp nhận ρ ≤ 2 do luận văn đặt;
  - T_s0 cố định;
  - việc không có bù ma sát;
  - và A2.
- **Sửa:**
  - Đổi thành "trong miền tìm kiếm và với các ràng buộc đã đặt, không tìm được...".
  - Ghi ở 3.1 và 7.2 rằng Map là mốc không có logic bù ma sát và giảm chấn.
- **Gợi ý câu trả lời:** lợi ích chắc chắn của MapPID là khử sai lệch do hệ số bám (PT 3.8 so với 3.21). Lợi ích này không phụ thuộc ma sát.

### B4. Người lái là nguồn góc cứng: ảnh hưởng lên các chỉ tiêu quá độ chưa được bàn
- **Vấn đề:** mục 2.2 và 7.2 có nêu giới hạn này, nhưng chỉ nói "không có phản ứng hiệu chỉnh". Một nguồn góc cứng vô hạn đẩy toàn bộ dao động của trục lái dưới vào mô-men thanh xoắn; tay người thật có độ mềm và độ cản nên hấp thụ một phần.
- **Các số có thể bị ảnh hưởng:** Map vọt 6.06 N·m so với mục tiêu 2.51 N·m (mục 5.2); đỉnh 12.78 N·m của Map và 6.69 N·m của MapPID khi bám trở lại (mục 5.3); trợ lực ngược 23 % (mục 5.5); độ ồn S.
- **Sửa:** thêm một câu ở 7.2 nói rõ các chỉ tiêu quá độ và S có thể bị phóng đại so với khi có tay người, chiều và mức chưa biết.

### B5. Trợ lực ngược và đỉnh mô-men khi hệ số bám trở lại: chưa phân tích, liên quan an toàn
- **Trợ lực ngược:** motor cản tay người lái 4–24 % thời gian ở PID và MapPID (mục 5.5, Hình 5.7). Luận văn ghi "nguyên nhân chưa được phân tích". Đây là câu gần như chắc chắn bị hỏi.
- **Đỉnh khi bám trở lại:** MapPID lên 6.69 N·m so với mục tiêu 3.30 N·m (mục 5.3). Khâu tích phân đã rút trợ lực cho mặt trơn, nên khi bám trở lại tay lái đột ngột nặng gấp đôi. Với người lái thật đây có thể là bất ngờ nguy hiểm. Luận văn chỉ nêu "cách đọc", chưa kiểm.
- **Sửa:**
  - Dùng bản ghi sẵn có xem trợ lực ngược xảy ra ở pha nào (sau đảo chiều lái, khi T_ref trễ sau T_s?).
  - Viết vài câu có số liệu cho cả hai hiện tượng.
  - Nêu hướng giảm (giới hạn tốc độ thay đổi của nhánh PID, hoặc cổng phạt trợ lực ngược) ở 7.3.

### B6. Bộ điều khiển xóa tín hiệu cảnh báo mất bám
- **Vấn đề:** gần giới hạn bám, vô-lăng tự nhẹ đi là tín hiệu báo lốp sắp trượt (mục 1.2.2 dẫn [10]). MapPID đưa T_s về T_ref(a_y). Khi a_y bão hòa ở μg mà người lái vẫn đánh thêm, mục tiêu đứng yên và nhánh PID rút trợ lực để giữ mô-men, nên tín hiệu nhẹ đi biến mất.
- **Mâu thuẫn trong Chương 1:** chương này chỉ nêu mặt hại của vô-lăng nhẹ (người lái bẻ quá tay), không nêu mặt lợi (cảnh báo).
- **Sửa:**
  - Thêm một đoạn quan điểm thiết kế ở 1.2 hoặc 3.4: luận văn giữ quan hệ mô-men theo gia tốc ngang thực.
  - Nêu cách [10] giới hạn mức bù ở 25 % để không làm mất cảm giác.
  - Ghi giới hạn ở 7.2.

### B7. Hai câu nói quá về cảm giác lái và số tham số phải chỉnh
- **Vị trí:** tóm tắt, 1.4, 1.6.1, 1.8.
- **Câu thứ nhất, "giữ nguyên cảm giác lái do bản đồ và khâu bù tạo ra" (1.4).** Mâu thuẫn với chính luận văn:
  - Mục 3.4.3: bản đồ không trung hòa với động học của nhánh PID.
  - Mục 5.2: khi đi thẳng, T_s của MapPID dao động với độ lệch chuẩn 0.13 N·m, so với 0.003 N·m của Map.
  - Độ ồn S tăng 2–3 lần (Bảng 5.2).
  - Cái được giữ nguyên là bản đồ (phần mềm đã hiệu chỉnh), không phải cảm giác lái.
- **Câu thứ hai, "mỗi xe chỉ cần chỉnh bốn tham số".** Mục 3.4.3 nói mô-men mục tiêu phải tái tạo mô-men xác lập trên đường khô của chính bản đồ xe đó, tức T_ref + M(T_ref) = T_r,khô; nếu không, nhánh PID làm đổi cảm giác tĩnh ngay trên đường khô. Vậy mỗi xe còn cần một bảng mục tiêu khớp với bản đồ, việc này cần mô hình T_r hoặc số đo.
- **Sửa:** "giữ nguyên bản đồ và khâu bù"; "bốn tham số của nhánh PID, cùng một bảng mô-men mục tiêu khớp với bản đồ của xe".

### B8. Độ ồn S chưa có tiêu chí chấp nhận
- **Số liệu:** S của PID và MapPID là 0.48–0.89 N·m (Bảng 5.2), trong khi mô-men mục tiêu chỉ 1.0–3.4 N·m.
- **Nguyên nhân có thể:** thời gian vi phân nằm sát cận dưới 20 ms (mục 4.5). τ_f chỉ 1.2–1.6 ms, gần bằng một chu kỳ điều khiển. Độ lợi tần số cao của khâu vi phân K_p·N là 2.90 × 19.3 ≈ 56 (PID) và 2.08 × 14.2 ≈ 30 (MapPID). Vậy một bước lượng tử 0.01 N·m của T_s làm u_D nhảy khoảng 0.3–0.56 N·m.
- **Câu phản biện sẽ hỏi:**
  - "Mức này có chấp nhận được không, theo tiêu chuẩn nào?"
  - "Người lái cảm nhận T_s, tại sao đo ồn trên T_a?"
- **Sửa:**
  - Báo thêm thành phần nhanh của T_s nếu bản ghi đủ dày.
  - Nói thẳng rằng không có ngưỡng chấp nhận cho S, và rằng việc chọn T_d sát cận dưới có thể đã đẩy S lên.

### B9. Giới hạn trợ lực nhân tạo định hình kết quả
- **Số liệu:** T_a,max chỉ 5.7–9.8 N·m (mục 2.7), so với 40–95 N·m của sản phẩm thật [20].
- **Ảnh hưởng:**
  - Một lần chạm giới hạn chiếm 81 % tổng bình phương sai lệch của PID và MapPID ở STEADY (mục 5.2).
  - Mức tăng 71.7–76.6 % ở mục 5.6 cũng được giải thích bằng việc chạm giới hạn.
- **Sửa:** thêm một câu ở 5.2 và 5.6 nói rõ các số đó phụ thuộc vào cách đặt giới hạn.
- **Gợi ý câu trả lời:** giới hạn chung cho cả ba bộ nên không đổi thứ hạng; độ lớn thì có đổi.

### B10. Độ bền ±20 % so với mức khác biệt giữa các xe thật mà Chương 6 cho thấy
- **CẬP NHẬT 2026-11-25 (áp dụng cho bản lẻ `Verification/chuong6_xacthuc.*`, chưa gộp vào luận văn):** phần T_r đã bỏ khỏi Chương 6, nên bản mới không còn con số "ba lần". Mục 6.1.5 và 7.2 nay ghi: mức ±20 % của e_c, t_0 ở mục 5.6 chỉ đo độ nhạy quanh số đã chọn, không bao trùm khác biệt cánh tay đòn giữa các xe. Biến thể "xe có T_r gấp ba" vẫn là việc có thể làm nếu muốn trả lời câu hỏi này bằng số.
- **Số liệu Chương 6:** hệ số không đủ lái của Golf là 2.06 độ/g, so với 0.99 của xe luận văn. Cánh tay đòn mô-men phản hồi của IONIQ 5 gấp khoảng ba lần số của Chương 2.
- **Vấn đề:** mục 5.6 chỉ đổi ±20 %. Sai lệch ở cửa sổ giữ cua của Map tỉ lệ với ΔT_r (PT 3.8), và T_a,max cũng tính từ T_r, nên độ lớn các kết quả Chương 5 chắc chắn đổi khi đổi xe.
- **Câu phản biện sẽ hỏi:** "các con số 4.24, 3.51, 6.54 lần có ý nghĩa gì với xe thật?"
- **Sửa:**
  - Tối thiểu: đã ghi ở 7.2 thứ tư. Nên thêm vào 5.6 một câu nối sang Chương 6.
  - Nếu còn thời gian: một biến thể "xe có T_r lớn gấp ba", dựng lại bản đồ và T_a,max cho xe đó, rồi so thứ hạng.

### B11. Sàng lọc tuyến tính: ma sát tanh được tuyến tính hóa thế nào?
- **Vị trí:** mục 4.3 (68 đối tượng tuyến tính hóa, dự trữ pha 30°, dự trữ độ lợi 2).
- **Vấn đề:** độ dốc của T_f·tanh(c·θ̇₂) là 200 N·m·s/rad tại vận tốc không, và gần không khi đang quay. Dự trữ ổn định phụ thuộc mạnh vào điểm tuyến tính hóa này, nhưng luận văn không nói đã chọn điểm nào.
- **Sửa:** ghi một câu về cách xử lý ma sát khi tuyến tính hóa.

### B12. Tính mới và phạm vi tổng quan
- **Vấn đề:** MapPID là cấu trúc hai bậc tự do kinh điển: bản đồ làm phần truyền thẳng, PID làm phản hồi bám mục tiêu. Phản hồi bám mô-men mục tiêu bằng PI đã có từ Kim và Song (2002), như chính [7] dẫn. Bảng 1.1 chỉ có chín công trình.
- **Phần thiếu:** nhóm ước lượng giới hạn bám từ mô-men lái hoặc mô-men tự lựa. Đây là hướng trực tiếp dùng chính hiện tượng mà luận văn khai thác. Ví dụ công trình của nhóm Gerdes về ước lượng góc trượt và giới hạn bám từ mô-men lái (Hsu và cộng sự, IEEE TCST, khoảng 2010); **cần kiểm tại nguồn trước khi trích**.
- **Sửa:**
  - Câu khoảng trống ở 1.4 đã viết thận trọng ("trong các tài liệu đã khảo sát"); giữ cách viết đó.
  - Thêm một đoạn về nhóm ước lượng bám, và nói vì sao luận văn không đi hướng đó: không cần ước lượng μ.

### B13. Thước đo diễn giải dùng không nhất quán
- **Vấn đề:** luận văn dùng ngưỡng phân biệt 10.2–18 % [26] để đọc độ lệch của Map (mục 5.2, 5.3), nhưng không áp cùng thước cho PID và MapPID.
- **Hệ quả:** theo chính thước đó, chênh lệch E_RMS giữa MapPID và PID là 4.6 % ở SLIP và 10.9 % ở WEAVE, đều dưới hoặc sát ngưỡng dưới. Vậy hai bộ có thể không phân biệt được với người lái. Điều này hợp với kết luận "không bám tốt hơn một cách nhất quán".
- **Sửa:** viết thẳng một câu như vậy ở 5.5.

### B14. Kịch bản đổi hệ số bám
- **Vấn đề:** μ đổi tức thời và cùng lúc ở hai cầu (Bảng 5.1). Trên đường thật, bánh trước vào vũng nước trước bánh sau một khoảng L/v (khoảng 0.12 s ở 80 km/h). Trường hợp chỉ bánh trước mất bám là trường hợp làm T_r đổi mạnh nhất.
- **Sửa:** ghi thành giới hạn ở 7.2.

### B15. Chương 6 (xác thực): các điểm phản biện vẫn có thể hỏi
- **CẬP NHẬT 2026-11-25 (bản lẻ `Verification/chuong6_xacthuc.*`, chưa gộp):** các điểm về T_r (đường thẳng hai tham số, khoảng tin cậy năm đoạn, đơn vị độ dốc 0.577 m, tỉ số 0.175 m) không còn áp dụng vì phần T_r đã bỏ. Câu "sai số dải trên 6 m/s² do lốp bão hòa sớm" đã sửa: ở dải đó mô hình động học sai ít hơn (1.25 so với 1.39 m/s²). Số mô hình tuyến tính trong bảng mốc đã sửa theo csv (IONIQ 5: 18.6 %, yaw 14.0 %; Golf yaw 18.1 %).
Phần lớn đã được viết thật trong chương. Cần chuẩn bị trả lời các điểm sau:

1. **Thứ tự chương.** Xác thực đối tượng nằm sau chương kết quả dùng đối tượng đó. Gợi ý trả lời: xác thực không đổi thiết kế hay kết quả; nó cho biết phạm vi tin cậy của phương trình.
2. **Ý chính phải giữ đúng mức.**
   - IONIQ 5 không kiểm lốp, vì mô hình động học cũng cho kết quả ngang bằng.
   - Golf có khớp độ cứng lốp.
   - Với T_r, trên một mặt đường công thức luận văn tương đương một đường thẳng hai tham số.
   - Chương đã viết các điểm này; tóm tắt và Chương 7 không được nói mạnh hơn.
3. **I_z của IONIQ 5 nhỏ bất thường** (điểm mới). Tác giả cho I_z = 2193 kg·m², trong khi m·l_f·l_r = 5063 kg·m². Chỉ số động I_z/(m·l_f·l_r) = 0.43, trong khi xe du lịch thường gần 1. Phép độ nhạy cho thấy a_y không nhạy với I_z (mục 6.3). Nhưng lực ngang cầu trước ở (6.5) dùng I_z·γ̇ và chưa được thử độ nhạy theo I_z.
4. **Các điểm chưa kiểm độc lập:**
   - Đòn bẩy cảm biến 2.395 m (lấy từ tác giả, nhưng đã so với nhiều giá trị khác).
   - Tỉ số 0.175 m.
   - Cách tác giả suy ra góc lái hiệu dụng `delta_stm`: luận văn đã ghi là không có thông tin.
5. **Khoảng tin cậy** tính từ 12 đoạn (a_y) và 5 đoạn (T_r) có thể hẹp hơn thực tế. Ghi số đoạn cạnh mỗi khoảng.
6. **Cảm biến gia tốc ở cả hai bộ đo cả trọng lực do lắc thân**, và luận văn không hiệu chỉnh. Ở IONIQ 5 tới 1.2 g, thành phần này có thể cùng bậc với sai số 0.095 g. Cùng cơ chế với B1.
7. **IONIQ 5 có thể dùng EPS kiểu thanh răng chứ không phải kiểu cột lái** (cần kiểm). Không ảnh hưởng phần lốp và thân xe, nhưng nên một câu nói rõ lực thanh giằng không phụ thuộc kiểu EPS.

### B16. Hai mô hình lốp không nhất quán
- **Vấn đề:** lực ngang theo Magic Formula đạt đỉnh ở 6.3° (μ = 0.8). Vệt khí nén theo công thức rút từ mô hình brush (mô hình lốp dạng chổi) về không ở 7.8° (mục 2.3.3). Trong mô hình brush, hai điểm này trùng nhau.
- **Sửa:** luận văn đã nêu hai con số; nên gọi thẳng đây là ghép hai mô hình, và nói hệ quả của việc ghép.

---

## C. Hình thức, trích dẫn, số nhỏ

1. **Tỉ số truyền lái (2.3.1).** Câu "16 cùng bậc và sát biên dưới của dải đo (16.5; 24.7; 19)": 16 nhỏ hơn giá trị nhỏ nhất nên nằm ngoài dải. Sửa thành "thấp hơn giá trị nhỏ nhất đo được khoảng 3 %".
2. **FHWA (1.2.2):** con số đúng. Trang ghi "over 77 percent ... during rain or mist conditions", nên dịch sát là "khi mưa hoặc mưa phùn".
3. **Tốc độ của IONIQ 5 (6.2):** chữ viết "tốc độ đến 50 km/h", nhưng Bảng 6.1 ghi 4–16 m/s (tới khoảng 58 km/h). Sửa cho khớp, ví dụ "tác giả mô tả tới 50 km/h, số đo có đoạn tới 16 m/s".
4. **Sutton và Barto [32]:** đang dẫn bản nháp 2015. Bản in chính thức là ấn bản thứ hai, MIT Press, 2018.
5. **Danh mục ký hiệu thiếu** t_0, e_c, e_eff, t_p, α_sl, σ (chiều dài thả lỏng). Đây là các ký hiệu dùng nhiều ở Chương 2 và Chương 6; script dựng luận văn đã bỏ chúng để rút gọn.
6. **Danh mục công trình** ghi một bản thảo "chưa công bố". Kiểm quy định của trường xem có được liệt kê không.
7. **Các ô còn để trống:** chuyên ngành, mã số, bản nhiệm vụ, lý lịch.
8. **Đơn vị độ dốc (6.5):** "độ dốc 0.577 m" thực chất có đơn vị m trên một đơn vị tan α. Có thể viết "0.577 m (theo |tan α_f|)".

---

## D. Câu hỏi bảo vệ dự kiến và hướng trả lời

1. **"Đi thẳng trên đường có độ dốc ngang thì MapPID có kéo lệch tay lái không?"**
   Có thể có (B1). Trả lời bằng giới hạn và hướng dùng v·γ.
2. **"Sai số tĩnh của Map do ma sát, nhưng ma sát tanh bằng không ở cân bằng?"**
   Thừa nhận đó là sai lệch trong cửa sổ chưa xác lập (A2).
3. **"Map không có bù ma sát thì so có công bằng không?"**
   Map là mốc dưới. Lợi ích chắc chắn của MapPID là khử sai lệch do hệ số bám (B3).
4. **"Tại sao dùng bảng xác lập làm mục tiêu khi lái liên tục?"**
   Lựa chọn của luận văn, chưa có nguồn, nên kết luận về WEAVE chỉ theo mục tiêu đó (B2).
5. **"Trợ lực ngược 24 % thời gian có nguy hiểm không? Đỉnh 6.7 N·m khi bám trở lại?"** Cần có số liệu phân tích trước buổi bảo vệ (B5).
6. **"MapPID có che mất cảnh báo mất bám không?"** Nêu quan điểm thiết kế (B6).
7. **"Mỗi xe chỉ bốn tham số, vậy bảng mục tiêu lấy ở đâu?"** Trả lời theo mục 3.4.3 (B7).
8. **"Xe thật lệch gấp ba, thứ hạng còn giữ không?"** Chưa thử; mục 5.6 chỉ ±20 % (B10).
9. **"Độ ồn 0.5–0.9 N·m có chấp nhận được không?"** Không có ngưỡng; T_d sát cận dưới (B8).
10. **"Chương 6 thật sự kiểm được gì của mô hình?"**
    Hình học và thân xe ở tốc độ thấp. Độ cứng lốp ở vùng gần tuyến tính (có khớp). Chiều giảm của cánh tay đòn mô-men theo góc trượt. Chưa kiểm vùng bão hòa, hệ số bám thấp và cột lái.

---

## E. Việc nên làm, xếp theo ưu tiên (chưa làm; chờ chọn)

1. **Sửa A1** (phụ lục dẫn sai số): bỏ số trong phụ lục. Năm phút.
2. **Sửa câu chữ A2, B3, B7, B13, C1–C4:** đổi "sai số xác lập" thành "sai lệch trong cửa sổ giữ cua", bỏ "kết quả về cấu trúc", bỏ "giữ nguyên cảm giác lái", thêm điều kiện cho "bốn tham số". Khoảng một giờ, rồi dựng lại.
3. **Thêm giới hạn ở 7.2** cho B1 (độ dốc ngang, độ lệch cảm biến), B2, B4, B6, B14. Một đoạn ngắn.
4. **Đối chiếu A3** (họ tên, tên đề tài) với giấy tờ.
5. **Phân tích từ bản ghi sẵn có:** pha xảy ra trợ lực ngược và đỉnh khi bám trở lại (B5); thành phần nhanh của T_s (B8). Khoảng nửa ngày.
6. **Kiểm nguồn:** Hsu và cộng sự (B12); kiểu EPS của IONIQ 5 (B15.7). Sửa trích dẫn Sutton–Barto (C4).
7. **Tùy chọn, tốn công:**
   - Chạy Map với đoạn giữ 10 s để kiểm A2.
   - Độ nhạy I_z trong phép kiểm T_r (B15.3).
   - Biến thể xe có T_r gấp ba (B10).
   - Đây là phép thử thêm, không chỉnh tham số bộ điều khiển đã chốt.

---

## Phụ lục: câu hỏi phản biện và cách trả lời (bản 10/2026, gộp 2026-11-29)

Chép nguyên văn từ `Documents/Shared/PhanBien.txt`; tên ca và số liệu là của thời điểm viết, kiểm lại với luận văn hiện tại trước khi dùng.

```text
==============================================================================================================================================================================================
CÂU HỎI PHẢN BIỆN VÀ CÁCH TRẢ LỜI
==============================================================================================================================================================================================
GHI CHÚ 2026-10-10: tên ca trong file này (TK, TC1-TC6) là tên CŨ; từ 2026-10-10 dùng CALIB, DRY, SLIP, WEAVE (bảng đổi tên ở Tracking/CLAUDE.md, mục 5 phần Làm một bộ điều khiển). Số liệu giữ nguyên như lúc viết.
File dùng chung cho toàn luận văn, chia section theo chương. Mỗi mục gồm: câu hỏi hội đồng có thể đặt, câu trả lời ngắn (nói miệng được trong 30 giây), cơ sở và số liệu kèm theo để trả lời khi
bị hỏi sâu, và điểm yếu thật cần thừa nhận. Nguyên tắc: không chối điểm yếu đã biết, nêu rõ nó ảnh hưởng tới kết luận nào và đã kiểm tra độ nhạy ra sao. Cập nhật dần sau mỗi lần phản biện với
người hướng dẫn hoặc khi phát hiện thêm điểm yếu.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Mục lục các section
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
P. Mô hình đối tượng (Plant)           - chương plant.txt
R. Giá trị đặt và giới hạn trợ lực     - chương ref.txt
M. Bản đồ trợ lực truyền thống (Map)   - chương map.txt
T. Ca thử và chỉ tiêu đánh giá         - chương TestCases.txt
C. Bộ điều khiển PI, PID, SMC           - đang làm (C1 PID cũ đã xóa; C2-C5 PI/PID mới; SMC chưa)
L. Học tăng cường (RL)                 - đang làm (chương rl.txt chưa viết)
G. Câu hỏi chung toàn luận văn         - phạm vi, đóng góp, tính mới

==============================================================================================================================================================================================
P. MÔ HÌNH ĐỐI TƯỢNG (PLANT)
==============================================================================================================================================================================================
P1. Cánh tay đòn của mô-men phản hồi: vì sao tách độ lệch caster khỏi pneumatic trail, và các con số 48 mm, 25 mm lấy ở đâu?
Câu hỏi có thể đặt: "Mô-men phản hồi trên tay lái tính bằng lực bên nhân một khoảng lệch $e_p$. Em lấy khoảng lệch này từ đâu? Khi lốp trượt hoàn toàn thì mô-men phản hồi có về không không?
Con số 48 mm có nguồn không, hay em chọn để kết quả đẹp?"
Trả lời ngắn: Khoảng lệch gồm hai phần theo đúng [2] (PT 1.14) và [4] (PT 3-4): độ lệch caster $e_c$ là hình học của trụ quay lái, cố định; pneumatic trail $t$ là do áp suất phân bố trên vết
tiếp xúc, co dần về không khi lốp trượt. Mô hình chỉ cho phần pneumatic co lại, nên khi lốp bão hòa mô-men phản hồi không về không mà còn $e_c F_{yf}/n_{st}$. Tổng 48 mm và tỉ lệ chia 25/23 mm
đều là tự chọn vì không có số đo của một xe cụ thể; vì vậy độ lớn của trợ lực thừa được báo cáo kèm độ nhạy trên toàn dải, không dựa vào một con số.
Cơ sở:
Cấu trúc. [2] mục 1.3 PT (1.14) viết mô-men quanh trụ quay lái với cánh tay đòn gồm chiều dài caster và pneumatic trail. [4] mục 2 PT (3) viết $T_z = F_Y(e_m + e_p)$, nêu rõ độ lệch cơ khí
$e_m$ là hằng số, và PT (4) co theo góc trượt và hệ số bám chỉ áp cho $e_p$ khí nén. Mô hình dùng đúng cấu trúc này: $e_p = e_c + \max(0, t_0 - \ldots)$ (PT (17) plant.txt).
Pneumatic trail. [2] mục 3.2 PT (3.13): ở góc trượt bằng không bằng một phần ba nửa chiều dài vết tiếp xúc, và bằng không khi trượt hoàn toàn (PT (3.13a)); mục 1.2: khoảng một phần tư chiều
dài vết tiếp xúc. Với nửa vết tiếp xúc 50-70 mm cho 17-35 mm; chọn giá trị giữa $t_0 = 25$ mm theo quy tắc đặt ra trước khi chạy mô phỏng.
Tổng 48 mm. Tự chọn(3), từ hai ước lượng cùng cho dải 30-60 mm: pneumatic trail cộng caster, và mô-men phản hồi vài N.m ứng với lực bên vài nghìn N. Mô-men phản hồi tỉ lệ thuận với tổng này
nên độ lớn của $T_r$ chỉ đúng về bậc độ lớn.
Độ nhạy (plant.txt Bảng 6, mô phỏng hở vòng, 0.2 g, $\mu$ từ 0.8 xuống 0.3): $t_0 = 0$ (toàn caster) mô-men cảm biến giảm 0.8-2.7%; dải của [2] (17-35 mm) giảm 6-13%; $t_0 = 25$ mm (chọn) giảm
9-10%; $t_0 = 48$ mm (toàn pneumatic) giảm 18%. Chiều của hiện tượng (mô-men giảm khi $\mu$ giảm) không phụ thuộc $t_0$.
Điểm yếu thật: tỉ lệ caster/pneumatic không có nguồn đo; nửa vết tiếp xúc 50-70 mm là ước lượng thông thường, không có trong tài liệu tham khảo. Nếu có thông số hình học treo của một xe cụ thể
thì thay vào là chốt được. Không có số đo nào cho nên không được nói "con số này đúng", chỉ được nói "kết luận định tính không đổi trên toàn dải".
Ảnh hưởng tới kết quả (đã chạy lại toàn bộ): khi lốp bão hòa mô-men phản hồi không còn mất hẳn, nên các ca nguy hiểm nhẹ đi rõ rệt so với bản đầu gộp caster vào phần co lại. TC3 (μ giảm khi
cua gấp 100 km/h): $e_{rel}$ từ -99.99% xuống -14.1%; TC4 (vũng nước): từ -98.8% xuống -83.6%; TC2 (cua 0.25 g, μ = 0.3): từ -7.85% xuống -3.5%; mô phỏng hở vòng 0.2 g: từ 18% xuống 9-10%.
Giới hạn trợ lực $T_{a,max}$ tăng 6-16% (+0.92 N.m từ 30 km/h trở lên, ví dụ 6.1 lên 7.0 N.m ở 60 km/h) vì $T_r$ ở 0.4 g tăng từ 9.0 lên 9.9 N.m; độ dốc tự nhiên của bản đồ trong vùng 0.1-0.3 g tăng tới 17.9 nên
$K_{max}$ đổi từ 10 sang 18 và khâu lead thiết kế lại (bản đó chưa có motor; khi thêm motor bản đồ được chia hai bậc, $K_{max}$ = 8 và 6, xem map.txt mục 2.5).
Nếu bị hỏi vì sao bản đầu làm khác: bản đầu gộp caster vào $e_{p0}$ và chỉ nêu đó là hạn chế, vì mọi kịch bản lúc đó nằm trong vùng chưa trượt hoàn toàn, nơi cách gộp không ảnh hưởng. Khi thêm
các ca nguy hiểm (lốp bão hòa) thì giả thiết này trở nên quyết định, nên đã tách lại theo [2], [4] và chạy lại toàn bộ. Trả lời thẳng, không chối: đây là chỗ phát hiện và sửa, không phải chỗ
che.

==============================================================================================================================================================================================
R. GIÁ TRỊ ĐẶT VÀ GIỚI HẠN TRỢ LỰC
==============================================================================================================================================================================================
(chưa có câu hỏi)

==============================================================================================================================================================================================
M. BẢN ĐỒ TRỢ LỰC TRUYỀN THỐNG (MAP)
==============================================================================================================================================================================================
M1. Bản đồ hiệu chỉnh ở đường khô, ca TC1 là đường khô, sao $T_s$ vẫn vọt lố so với $T_{d,ref}$ khi vào bậc đánh lái?

Trả lời ngắn: hiệu chỉnh của bản đồ là hiệu chỉnh tĩnh, nó bảo đảm $T_s = T_{d,ref}$ khi xe đã ổn định, không bảo đảm trong lúc đang đánh lái. Đỉnh là đáp ứng quá độ, một đỉnh rồi tắt,
không dao động, và trạng thái xác lập về đúng giá trị đặt.

Cơ sở và số liệu: ở trạng thái xác lập vận tốc góc của trục bằng không nên ma sát khô và quán tính không còn trong phương trình cân bằng $T_s = T_r - T_a$ (map.txt mục 2.3), nên hiệu chỉnh
tĩnh đúng; ở các cửa sổ giữ góc của TC1 sai số không quá 0.069 N.m (2.1% giá trị đặt, lớn nhất ở 100 km/h, 0.3 g). Khi vào bậc đánh lái đầu tiên (20 km/h, giá trị đặt 1.0 N.m) $T_s$ lên
4.38 N.m rồi về 1.00 N.m sau 1 s đến 2 s. Tách nguyên nhân bằng ba lần chạy cùng ca: bỏ ma sát khô thì đỉnh còn 2.39 N.m, tức ma sát chiếm hơn một nửa; không có trợ lực thì đỉnh 8.07 N.m
và xác lập 2.70 N.m, tức bản đồ đã giảm đỉnh đi một nửa; phần còn lại do quán tính của cột lái, độ trễ của khâu bù và motor, và trợ lực chạm $T_{a,max}$ = 3.74 N.m ở 20 km/h tại đúng lúc
đỉnh.

Điểm yếu thật: không thể có bản đồ tĩnh nào bám tuyệt đối trong lúc đang đánh lái, vì bản đồ chỉ biết giá trị $T_s$ hiện tại, không biết ma sát hay gia tốc; xe thật bù bằng các khâu bù ma
sát, bù quán tính và giảm chấn, các khâu mà [1], [4], [5] không mô tả nên không được đưa vào (map.txt mục 2.8). Vì vậy chỉ tiêu chính của luận văn lấy ở các cửa sổ xác lập chứ không phải
RMS toàn ca, và sai số quá độ này chung cho mọi bộ điều khiển. Không được nói bản đồ bám tuyệt đối; chỉ được nói bám đúng ở trạng thái xác lập trong vùng lái thường ngày (từ 30 km/h, tới
0.3 g).

==============================================================================================================================================================================================
T. CA THỬ VÀ CHỈ TIÊU ĐÁNH GIÁ
==============================================================================================================================================================================================
(chưa có câu hỏi)

==============================================================================================================================================================================================
C. BỘ ĐIỀU KHIỂN PID, SMC
==============================================================================================================================================================================================
C1. PID ở chu kỳ 1 ms được chỉnh thế nào, và PID dùng để so sánh với Map và RL đã được chỉnh công bằng chưa?
Câu hỏi có thể đặt: "Em nói PID chỉnh bằng Ziegler-Nichols. Ở 1 ms quy tắc đó cho gì? Em chỉnh PID theo tiêu chí nào, có cố tình làm PID yếu hay mạnh hơn Map không?"
Trả lời ngắn: Ziegler-Nichols không dùng được ở 1 ms (độ lợi tới hạn cỡ 2000-4000, cho Kp cỡ 2458 và T_a đảo chiều từng mẫu). PID được chỉnh bằng pidtune trên ĐÚNG mô hình tuyến tính đã dùng
để thiết kế khâu lead của Map, cùng tiêu chí độ dự trữ pha ít nhất 45 độ theo [1], và cùng tần số cắt với vòng Map ở độ dốc lớn nhất (286 rad/s). Hai bộ điều khiển vì vậy nhanh như nhau, có
độ dự trữ tương đương (PID 54.0 độ, 6.60 lần; Map 45.8 độ, 6.12 lần) và độ lợi cao tần ngang nhau (cỡ 156 và 153); khác biệt kết quả đến từ cấu trúc, không từ việc một bên được chỉnh mạnh
hơn.
Cơ sở:
ZN: find_ultimate_gain.m ở 1 ms, 20 km/h, mu = 0.2, a_y = 0.1 g: tắt dần đến Kp = 1024, duy trì dao động ở Kp = 4096, Pu = 4.0 ms. Hệ số ZN Kp = 2458, Ki = 1.2e6 chạy 6 ca: TV(T_a) 2774-5191
N.m/s (Result/PID/TestCases_ZN1ms/).
Chỉnh mới (tune_pid.m, DieuKhien_PID.txt mục 8.2): G1 = K/(J s^2 + C s + K + k_r) và G0 (k_r = 0), giữ bậc không 1 ms; pidtune('PIDF', 286.2 rad/s, PhaseMargin 45) cho Kp = 16.48, Ki =
266.9, Kd = 0.203, T_filt = 1.452 ms; dạng rời rạc Euler tiến của pidtune trùng với cài đặt trong Simulink. Độ dự trữ kiểm trên cả G1 và G0.
Điểm yếu thật: mô hình thiết kế tuyến tính bỏ qua ma sát khô và phi tuyến lốp (Map cũng thế); tần số cắt bằng Map là một lựa chọn, bản bảo thủ 143 rad/s chưa chạy; chưa có nhiễu cảm biến;
T_a của PID có gợn và gai khi mu nhảy bậc (DieuKhien_PID.txt 8.4).


C2. Thầy hướng dẫn nói "muốn bám nhanh thì tăng $K_p$": vì sao PI không chỉ việc tăng $K_p$ cho nhanh?
Câu hỏi có thể đặt: "Muốn bám nhanh thì tăng $K_p$, sao em không tăng, hoặc làm một bộ $K_p$ lớn hẳn dùng khi cần bám nhanh và một bộ $K_p$ vừa dùng khi bình thường?"
Trả lời ngắn: với đối tượng này, $K_p$ không phải đòn bẩy chính của tốc độ. Tần số cắt của vòng PI xấp xỉ $\omega_c \approx K_i \cdot G(0)$ (với $G(0)$ = 0.83 là độ lợi tĩnh từ $T_a$ sang
$T_s$), tức do khâu tích phân quyết định; $K_p \cdot G(0)$ chỉ cỡ 0.2 nên phần P đóng góp ít. Muốn nâng tốc độ phải nâng $K_i$, mà $K_i$ bị cộng hưởng của cột lái (khoảng 6.3 Hz) chặn qua độ
dự trữ biên. Nâng $K_p$ quá khoảng 0.4 thì vòng cắt qua 1 lần thứ hai ngay sau đỉnh cộng hưởng, độ dự trữ pha tụt dưới 45 độ và dao động xuất hiện.
Cơ sở (mô phỏng giấy bằng mô hình tuyến tính $G(s) = K/(J_{col}s^2 + C_{col}s + K + k_r)$ nhân trễ motor 100 Hz, giữ mẫu 1 ms và trễ 1 mẫu tính toán; script tạm, sẽ đo lại trên PRSM khi làm
B1): $\omega_n$ = 39.7 rad/s, $\zeta$ = 0.155, đỉnh $|G|$ = 2.70 (8.6 dB) tại 38.7 rad/s. Với $K_i$ = 8: $\omega_c \approx$ 8 x 0.83 = 6.6 rad/s (số thiết kế cũ 7 rad/s), $|L(j7)|$ =
sqrt(0.95^2 + 0.21^2) = 0.97. Bước đánh lái 1 N.m, $K_i$ = 8, mô phỏng từng bước 1 ms: $K_p$ = 0.25, 0.5, 1, 2, 4 cho thời gian về dưới 0.05 N.m lần lượt 625, 708, 971, 2763 ms và phân kỳ;
nhanh hơn ở 50 ms đầu (e_T = 0.659, 0.471, 0.155) nhưng rung do cộng hưởng và T_a ở bước đầu = $K_p$ x e_T (4 N.m ở $K_p$ = 4, gần $T_{a,max}$). Số cũ: nâng $K_p$ từ 0.124 lên 0.303 ở
$\omega_c$ = 6 chỉ giảm R 4 % (1.225 xuống 1.177).
Điểm yếu thật: các con số trên là phân tích tuyến tính giữ góc vô-lăng và mô phỏng giấy, chưa gồm ma sát khô, bão hòa $T_{a,max}$ và nhiễu; trần $K_p$ phụ thuộc $K_i$ và cổng PM >= 45 độ là
quy ước thực hành ([1] mục III.D), GM >= 2 là lựa chọn của tác giả; lời thầy đúng cho đối tượng có băng thông thấp hơn cộng hưởng rất nhiều, không đúng khi cộng hưởng nằm gần tần số cắt như
ở đây.
C3. Cộng hưởng, băng thông, độ dự trữ pha (PM) và độ dự trữ biên (GM) có nghĩa gì với PI, nhìn ở nhịp 1 ms?
Câu hỏi có thể đặt: "Cộng hưởng ở đâu ra, băng thông là gì, PM và GM ảnh hưởng thế nào đến PI của em, cho ví dụ cụ thể?"
Trả lời ngắn: cột lái là khối quán tính nhỏ nối vô-lăng bằng thanh xoắn rất cứng, tắt dần yếu, nên có tần số riêng $\omega_n = \sqrt{(K + k_r)/J_{col}}$ = 39.7 rad/s (6.3 Hz) và khuếch đại
2.7 lần ở đó. Băng thông là tốc độ thay đổi nhanh nhất vòng kín còn bám được, xấp xỉ tần số cắt $\omega_c$ (nơi độ lợi vòng hở bằng 1). PM là số độ trễ pha còn dư tại $\omega_c$ trước khi
phản hồi âm thành dương, đổi sang thời gian là PM/$\omega_c$: PI ở 7 rad/s chịu thêm cỡ 0.1 s trễ, Map ở khoảng 148 rad/s chỉ cỡ 5 ms. GM là hệ số nhân độ lợi còn dư trước khi mất ổn định;
với PI, trễ pha của khâu I dời điểm pha -180 độ xuống sát đỉnh cộng hưởng nên GM giảm từ 14 (chỉ P, $K_p$ = 0.22) còn khoảng 1.8-2.2 ($K_i$ = 8).
Cơ sở (mô phỏng giấy từng bước 1 ms, bước 1 N.m): chỉ P ($K_p$ = 0.25) sai số xác lập còn 0.829 = 1/(1 + 0.25 x 0.83), P một mình không triệt sai số tĩnh; $K_p$ = 0.25, $K_i$ = 8 về 0 sau
khoảng 0.5 s (gần 3/$\omega_c$ = 0.43 s), phần I bằng phần P sau $T_i = K_p/K_i$ = 31 ms. Chỉ P: $K_p$ = 1 có PM 20 độ, $\omega_c$ = 52 rad/s, chịu thêm 6.8 ms trễ (mô phỏng thêm 4 ms: dao
động còn 0.004, 6 ms: 0.155); phân kỳ ở khoảng $K_p$ = 3.1-3.3 (GM 3.1 ở $K_p$ = 1). $K_p$ = 0.25 và $K_i$ tăng: 4 và 8 êm, 12 rung nhẹ, 16 rung mạnh, 24 phân kỳ, tức mất ổn định ở khoảng
gấp đôi $K_i$ = 8, khớp GM khoảng 1.8-2.2.
Điểm yếu thật: đây là mô hình giấy một bậc tự do giữ góc, hai giá trị $k_r$ (30 và 0), chưa chạy trên PRSM; mô hình trễ (ZOH cộng 1 mẫu) lệch nhẹ so với thiết kế cũ (GM 2.36 và 2.02). Giải
thích GM ở bản nháp đầu (phía giảm độ lợi, ổn định có điều kiện) sai và đã đính chính: GM nhỏ của PI là dự trữ phía tăng độ lợi.
C4. Nếu PI không đạt thì vì sao cần PID, và PID có chắc cải thiện không?
Câu hỏi có thể đặt: "Em dừng ở PI hay làm tiếp PID? Thêm khâu vi phân để làm gì, và nó có bù được cái PI thiếu không?"
Trả lời ngắn: PI chỉ có hai tham số ($K_p$, $K_i$) và cả hai bị cộng hưởng chặn (mục C2, C3), nên băng thông của PI bị trần cứng khoảng 7 rad/s trong thiết kế cũ, chậm hơn Map nhiều lần ở
bám động (R 1.105 so với 0.716 trên ca TK). Khâu vi phân D đáp ứng theo tốc độ đổi của $T_s$, cộng pha dương vào đúng vùng gần cộng hưởng nên có thể làm giảm chấn và cho phép nâng $\omega_c$
mà vẫn giữ PM >= 45 độ; đó là lý do duy nhất để thêm D. Đây mới là GIẢ THUYẾT, chưa kiểm tra; cái giá chắc chắn là D khuếch đại nhiễu cảm biến tỷ lệ $K_d/T_{filt}$ (PID cũ ở 286 rad/s cho
$T_a$ bang-bang khi có nhiễu, TV 2000-2500 N.m/s).
Cơ sở: cổng chuyển sang PID phải viết TRƯỚC khi chạy PI, cùng quy tắc chọn với Map (khuỷu Pareto của R theo S): chỉ làm PID nếu không điểm PI nào đạt đồng thời R <= 1.02 x R_Map và S <=
S_Map trên ca TK (kết quả cũ thỏa cổng này). Quyết định phải xét cả hai kết quả: trên ca TK PI kém Map về R, nhưng trên ca chuẩn cũ (nhiễu, 5 hạt giống) PI có RMS e_T nhỏ hơn Map ở TC1-TC5
(0.499 so với 0.602 ở TC1, 0.674 so với 1.706 ở TC5) và lớn hơn ở TC6 (0.071 so với 0.012); trợ lực thừa sau khi mu giảm ở TC3 là -0.13 % so với -14.12 % của Map. Phương án thay thế rẻ hơn
D: bộ lọc chặn (notch) quanh 35-39 rad/s hoặc feedforward theo góc/tốc độ vô-lăng (không đợi sai số), giải quyết đúng chỗ PI yếu (đánh lái nhanh, các đỉnh nhọn ở TC1 do $T_a$ chạm $T_{a,max}$
ở 20 km/h).
Điểm yếu thật: số liệu so sánh trên là của lần thiết kế cũ (đã xóa, sao lưu), phải đo lại khi làm lại; chưa biết D có nâng được $\omega_c$ hay không; GM >= 2 chặn PI là ngưỡng tự chọn (nguồn
[1] chỉ đòi PM), hạ ngưỡng sẽ cho PI nhanh hơn nên cần thử trước khi kết luận "PI không đủ".
C5. Có thể dùng hai bộ ($K_p$ lớn khi cần bám nhanh, $K_p$ vừa khi bình thường) không?
Câu hỏi có thể đặt: "Gợi ý của thầy là một bộ $K_p$ lớn khi cần nhanh và một bộ vừa khi bình thường. Em đã thử chưa, nó lợi gì?"
Trả lời ngắn: về lý thuyết được, nhưng lợi nhỏ vì bộ "lớn" vẫn phải ổn định riêng: trần $K_p$ là khoảng 0.4-0.5 nếu $K_i$ nhỏ và khoảng 0.25-0.3 nếu $K_i$ = 8, tức bộ nhanh chỉ hơn bộ thường
cỡ gấp đôi và phải đi kèm $K_i$ nhỏ (chậm triệt sai số tĩnh). Lúc cần nhanh (đánh lái gấp) lại là lúc kích cộng hưởng, nên chính lúc đó dễ rung; khi $T_a$ chạm $T_{a,max}$ thì tăng $K_p$ vô
ích; $K_p$ lớn khuếch đại nhiễu $T_s$ sang $T_a$ ($K_p$ x 0.0104 N.m); và cần luật chuyển bộ dựa trên tín hiệu đo (|e_T|, tốc độ vô-lăng) kèm trễ lặp để không giật. Biến thể hai bộ theo tốc
độ xe (v <= 60 và v >= 65 km/h, nội suy tuyến tính) đã làm ở lần cũ, tương tự Map hai bậc.
Cơ sở: mô phỏng giấy $K_i$ = 8 (mục C2): $K_p$ = 0.25 về dưới 0.05 N.m sau 625 ms, $K_p$ = 1 sau 971 ms (rung), $K_p$ = 2 sau 2763 ms; tức tăng $K_p$ làm nhanh 50 ms đầu nhưng làm xác lập
chậm hơn. Cổng PM >= 45 độ tuyến tính loại $K_p$ = 0.5 ở $K_i$ = 8 (giao cắt thứ hai có PM 25 độ ở đường khô và 20 độ ở $k_r$ = 0).
Điểm yếu thật: chưa đo trên PRSM; nếu hai bộ chỉ cải thiện R vài phần trăm (bằng cỡ độ lệch giữa các hạt giống) thì không đáng thêm độ phức tạp; nên kiểm bằng cổng nhận 2K viết trước (R giảm
quá một ngưỡng mà S không tăng).

==============================================================================================================================================================================================
L. HỌC TĂNG CƯỜNG (RL)
==============================================================================================================================================================================================
L1. Tín hiệu nào cho agent biết hệ số bám $\mu$ đã đổi, và ở dải làm việc nào?
Câu hỏi có thể đặt: "Em nói RL thích ứng được khi $\mu$ đổi mà không cần ước lượng $\mu$. Vậy agent dựa vào tín hiệu nào để biết $\mu$ đổi? Bản đồ tra bảng không biết thì RL biết bằng cách
nào?"
Trả lời ngắn: Trong vùng lái nhẹ (dưới khoảng 0.15 g) gia tốc ngang và tốc độ quay thân xe gần như không đổi khi $\mu$ đổi, nên không có tín hiệu cảnh báo sớm nào; tín hiệu duy nhất đổi rõ
là mô-men cảm biến $T_s$, tức sai số $e_T$ đã xảy ra, và ở vùng này agent phản ứng sau như một bộ điều khiển phản hồi thông thường. Dấu vết của $\mu$ trong $a_y$ chỉ rõ khi xe chạy gần giới
hạn bám (từ khoảng 0.25 g), đúng vùng mà trợ lực thừa nguy hiểm; chỗ khác biệt thật của RL so với bản đồ nằm ở vùng này và ở khả năng bám khi độ lợi của plant thay đổi theo vận tốc.
Cơ sở:
Phép đo (kết quả Result/RL/Step2/RL_mu_trace_steady_state.csv và .png; script đo đã bị xóa cùng code RL, cần viết lại nếu muốn chạy lại): trạng thái xác lập của plant hở vòng ($T_a = 0$), giữ nguyên góc vô-lăng đã đặt để
được gia tốc ngang cho trước trên đường khô ($\mu = 0.8$), rồi cho $\mu$ xuống 0.3 và giải lại trạng thái xác lập. Phương trình dùng là bản độc lập của test_model_rl_s.m, không phải mô hình
Simulink.
Độ đổi tương đối của $a_y$ ở 40 km/h: +0.05% (0.10 g), -0.4% (0.20 g), -1.1% (0.25 g), -3.4% (0.30 g). Ở 100 km/h: +0.2% (0.10 g), -1.3% (0.20 g), -3.6% (0.25 g), -7.9% (0.30 g). Dưới 0.15 g
độ đổi nhỏ hơn 0.25%, thấp hơn mức nhiễu của cảm biến gia tốc nên coi như không có thông tin.
Tốc độ quay thân xe $\gamma$ không thêm thông tin ở trạng thái xác lập: $a_y = v\gamma$ nên hai đại lượng đổi cùng tỉ lệ (hai cột trùng nhau đến $10^{-12}$ %). $\gamma$ chỉ có ích trong giai
đoạn chuyển tiếp, khi $eta$ còn biến thiên và $a_y = v(\doteta + \gamma)$.
Mô-men cảm biến $T_s$ đổi mạnh hơn $a_y$ từ 7 đến 30 lần ở mọi điểm đo: -1.8% (0.05 g), -9.3% (0.20 g), -25.4% (0.30 g) ở 40 km/h; -1.6%, -10.0%, -24.3% ở 100 km/h. Nhưng $T_s$ đi vào bài
toán qua $e_T = T_s - T_{d,ref}$, tức là sai số đã xảy ra, nên khai thác nó là phản hồi sau, cùng bản chất với khâu tích phân của PID.
Thang thời gian (mô phỏng Model_RL_s, 40 km/h, 0.2 g, $T_a = 0$, $\mu$ từ 0.8 xuống 0.3): $T_s$ đạt 63% giá trị mới sau 1.30 s, 90% sau 3.07 s, 98% sau 5.27 s. Chậm vì $T_s = K(       heta_1
-        heta_2)$ phải đợi trục lái $    heta_2$ dịch chuyển, dù công thức mô-men tự chỉnh phụ thuộc $\mu$ tức thì. Không đo được hằng số thời gian của $a_y$ ở điểm này vì nó chỉ đổi 0.35%.
Hệ quả cho thiết kế: lập luận "agent suy ra $\mu$ từ $a_y$ và $\gamma$" chỉ đúng ở vùng gần giới hạn bám; ở dải lái bình thường lợi thế của RL không thể là biết $\mu$ sớm hơn, mà phải được
chứng minh bằng các chỉ tiêu khác (bám khi độ lợi plant đổi theo vận tốc và biên độ lái, xử lý bão hòa $T_{a,max}$, độ rung $TV(T_a)$).
Điểm yếu thật: (1) mới đo ở trạng thái xác lập và một điểm chuyển tiếp ($T_s$, 0.2 g); chưa đo thang thời gian của $a_y$ ở vùng gần giới hạn, nơi dấu vết lớn. (2) Khi chưa huấn luyện thì
chưa biết agent có tận dụng được dấu vết 1-8% của $a_y$ hay không; nếu không, kết quả có thể chỉ ngang PID. (3) Lúc đầu tôi đã nêu sai rằng $T_s$ phản ứng trong vài ms và $a_y$ đổi rõ ở mọi
dải; phép đo bác bỏ cả hai, nên các lập luận cũ về cửa sổ nhìn lại của agent dựa trên hai điều đó cần được xét lại theo số liệu này.
L2. PID chỉnh cùng tiêu chí với Map đã gần xóa hết trợ lực thừa, vậy RL còn mang lại gì?
Câu hỏi có thể đặt: "Kết quả của chính em cho thấy PID thắng Map ở mọi chỉ tiêu bám và trợ lực thừa gần 0 ở mọi ca. Vậy tại sao cần RL?"
Trả lời ngắn: Đây là câu hỏi quan trọng nhất của luận văn và hiện CHƯA có câu trả lời được kiểm chứng. Về bám, PID gần như không chừa chỗ cho RL (RMS e_T 0.001-0.04 N.m ở TC2-TC6). Chỗ còn
lại là độ êm của mô-men trợ lực: Map êm hơn PID 1.7-25 lần (TV(T_a)), PID có gợn và gai chạm giới hạn khi mu nhảy bậc. RL chỉ có đóng góp nếu đạt mức bám gần PID với độ êm gần Map, hoặc bền
hơn PID khi có nhiễu cảm biến và sai lệch tham số. Nếu không, kết luận trung thực là RL không hơn PID trong bài toán này.
Cơ sở: Result/Compare/Map_vs_PID/, cùng 6 ca, cùng chu kỳ 1 ms, chưa có nhiễu. RMS e_T Map so với PID: TC2 0.836 và 0.022; TC3 0.396 và 0.008; TC4 0.868 và 0.044; TC5 1.707 và 0.030. Trợ lực
thừa: TC3 -14.08% và -0.0003%; TC4 trong vũng nước -83.6% và -1.06%. TV(T_a) Map so với PID: TC4 3.20 và 11.38; TC5 2.96 và 10.33; TC6 0.018 và 0.459 N.m/s.
Điểm yếu thật: mục tiêu ban đầu "RL khắc phục trợ lực thừa của Map" vẫn đúng nhưng yếu, vì PID cũng khắc phục được; dấu vết của mu trong a_y rất nhỏ ở dải lái nhẹ (L1) nên RL không có thông
tin sớm hơn PID; chưa đo ảnh hưởng của nhiễu, nơi PID với độ lợi cao có thể kém đi.


==============================================================================================================================================================================================
G. CÂU HỎI CHUNG TOÀN LUẬN VĂN
==============================================================================================================================================================================================
(chưa có câu hỏi)
==============================================================================================================================================================================================
```
