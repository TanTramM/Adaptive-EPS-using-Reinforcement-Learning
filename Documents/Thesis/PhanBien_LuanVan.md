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
