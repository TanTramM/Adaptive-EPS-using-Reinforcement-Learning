# Quy tắc làm slide bảo vệ đề án (PPT)

Lập 18/12/2026 theo yêu cầu người dùng (Tân), viết lại gọn 18/12 sau khi chốt thêm nhiều quy tắc trong lúc dựng phần 00-02. Đây là NƠI DUY NHẤT ghi quy tắc làm PPT; nếu kế hoạch hay nhật ký ghi khác thì file này thắng. Quy tắc chung của repo vẫn theo `Tracking/CLAUDE.md`. Quy tắc mới chốt thì sửa đúng mục liên quan và thêm một dòng vào mục 10.

## 1. Phạm vi và cấu trúc thư mục

- Slide bảo vệ đề án bản tiếng Việt đã nộp (`96ecf39`), thuyết trình 10 phút, 10-15 slide chính, phần còn lại xuống phụ lục (góp ý của thầy hướng dẫn, 25/12).
- **MỘT bản tổng duy nhất `PPT_main`, kèm thư mục theo phần (Tân, 25/12).** `Documents/Thesis/viet/thuyet_trinh/` có:
  - `PPT_main.pptx` và `PPT_main.pdf`: bộ slide đầy đủ,
  - `PPT_main_loinoi.md`: lời nói từng slide,
  - `FLOW_BaoVe.md`: thứ tự, ý chính và mức nói từng slide,
  - năm thư mục `00_DatVanDe`, `01_PhuongPhap`, `02_ThucHien_KetQua`, `03_KetLuan`, `04_DuPhong`, mỗi thư mục một file pptx cùng tên. Các file này do cùng một lệnh dựng sinh ra nên luôn khớp `PPT_main`, số slide cũng là số trong `PPT_main`.
- KHÔNG tạo file v1, v2, bản nháp hay thư mục thử nghiệm trong repo. Cần thử phương án thì làm ở ngoài repo và gửi ảnh qua khung chat; chốt rồi mới sửa mã.
- `PPT_main` có 25 slide (bản 29/12): 1-16 là phần nói (10 phút), 17-25 là dự phòng. Bản 20 slide ngày 25/12 xem trong git tại commit `ce9a123`. Bản 48 slide xem trong git tại commit `b513d60`. Bản cũ và kế hoạch cũ `KeHoach_ThuyetTrinh_BaoVe.md` (có 13 câu hỏi hội đồng) xem trong git tại commit `0dbe577`.
- Mã ở `tools/ppt_baove/`: `build_main.py` (dựng cả bộ), `part_00.py` đến `part_04.py` (nội dung và lời nói từng phần), `make_template.py` (rút gọn template của trường), `render_slip_zoom.py` (hình đường trơn dần, slide 11), `matlab_assets.m` (dự trữ ổn định, Bode, ảnh Simulink), `common.py` và `mathtext.py` (hàm dùng chung), `render_steering_3d.py` và `assets/` (hình 3D). Khung PPT chỉ ghi nhật ký `Tracking/historychat_ppt.md`.

## 2. Quy trình làm một phần

1. Chốt ý từng slide trong `FLOW_BaoVe.md`.
2. Đối chiếu MỌI số, số phương trình, số hình với `luanvan.txt` trước khi đưa lên slide.
3. Viết `part_NN.py` (các hàm slide, `SLIDES`, `NOTES`), thêm vào `PARTS` trong `build_main.py`.
4. Dựng: `python tools/ppt_baove/build_main.py` (ghi pptx, lời nói và pdf).
5. **Soát PDF bằng ẢNH, không bằng trích chữ** (xem mục 7), sửa, dựng lại, soát lại.
6. Ghi mục "Lượt N" vào `historychat_ppt.md`, rồi commit và push (mục 8).
7. Báo người dùng: nội dung từng slide, lỗi đã sửa, việc chưa soát được (PowerPoint thật). Người dùng duyệt thì làm phần tiếp.

Sửa tay trên pptx sẽ MẤT khi dựng lại, nên mọi sửa đổi làm trong mã.

## 3. Nội dung

- **Slide phương pháp có một đến ba phương trình chính (thầy hướng dẫn, 28/12), theo `FLOW_BaoVe.md`.** Quy tắc cũ cho slide chi tiết từng cụm (Tân, 25/12): chỉ có hình, phương trình và giải thích ký hiệu. Không thêm gạch đầu dòng diễn giải, bảng thông số, ví dụ số, phạm vi áp dụng; người đọc xem bản thuyết minh. Diễn giải để trong lời nói. Chỉ đưa hình, bảng thật sự có ý nghĩa, quan trọng; mỗi slide một hình (ví dụ phần 02 bỏ Hình 3.2 và Bảng 3.3). Tránh câu tối nghĩa kiểu "chuyển động của xe quay lại lốp".
- **Hình (Tân, 24/12):** hình 3D chỉ dùng cho phần giới thiệu (phần 00) và slide tổng quan mô hình (slide 6 của bản 29/12). Từ slide chi tiết trở đi dùng ĐÚNG hình trong quyển đề án, chú thích bằng tên hình; không vẽ thêm hình hay đồ thị không có trong quyển. Ngoại lệ Tân chốt: slide 10 dùng hình xe nhìn từ trên tự vẽ, vì quyển không có hình mô hình thân xe (Hình 2.2 chỉ là bánh trước).
- **Gọi là "đề án tốt nghiệp" (gọn: "đề án"), KHÔNG gọi là "luận văn"** (Tân, 24/12), trên slide, lời nói và mọi tài liệu trong repo.
- **Tên phần, tên slide và thuật ngữ dùng đúng chữ trong đề án thuyết minh** (Tân, 18/12): chữ nào đề án gọi thế nào thì slide gọi thế đó, không tự đặt tên mới (ví dụ phần "Chạy thêm" nghe lạ nên đã đổi thành "Thử nghiệm", lấy từ tên Chương 5).
- Mạch nói một câu: bản đồ trợ lực không biết mặt đường nên đường trơn thì vô-lăng nhẹ đi; đề án giữ bản đồ và mắc thêm nhánh PID song song; dựng mô hình, thiết kế ba bộ điều khiển, chọn tham số cả ba theo cùng một cách, so trên các kịch bản mới.
- Tên phần của câu chuyện ghi chữ nhỏ phía trên tiêu đề: Vấn đề, Động lực, Khảo sát, Đặt bài toán, Phương pháp, Thực hiện và kết quả, Kết quả tổng thể, Hạn chế và tương lai.
- **Mọi con số phải có trong đề án đã nộp**, ghi rõ mục/bảng/hình nguồn trong kế hoạch. Không đưa số tự tính thêm (bản 2 từng có góc trượt, vệt lốp ở mu 0.5, T_r ở 0.1 g: đã bỏ). Muốn thêm số mới thì chạy lại trên mô hình và báo người dùng trước. Không dùng hình không có trong đề án đã nộp (ví dụ hình F_y, T_r theo góc trượt). Ngoại lệ (29/12): slide dự phòng 19 có dự trữ ổn định và đồ thị Bode tính thêm từ mô hình, ghi rõ "tính thêm từ mô hình"; slide 21, 22 là ảnh Simulink của đề án.
- Kết luận chính là MapPID so với Map; so với PID thì nói thẳng chỗ MapPID kém (WEAVE: E_RMS kém 10.9 %), không nói quá (xem `QuyTac_LuanVan.md`).
- **Chỉ dùng hình do Tân tự vẽ hoặc tự làm** (hình MATLAB, hình sơ đồ của đề án, sơ đồ hình khối dựng trong PPT). KHÔNG đưa ảnh/hình của người khác, trừ MỘT ngoại lệ: ảnh cụm cột lái Hình 1.1 (Wikimedia CC BY-SA, Tân đồng ý dùng; ghi nguồn dưới ảnh). KHÔNG vẽ đường cong "minh họa" không lấy từ dữ liệu.
- **Mạch chuyện (thầy hướng dẫn, 25/12):** vấn đề, động lực, khảo sát và đặt đầu bài, phương pháp, các việc đã làm và kết quả tương ứng, kết quả tổng thể và ý nghĩa, hạn chế, tương lai. Có MỘT slide khảo sát (ba hướng, ghi tên tác giả và năm) và MỘT slide khoảng trống; bảng đầy đủ để trong quyển.
- **Cô đọng, ít slide:** hình vừa phải, không chiếm cả slide; gộp các ý cùng mạch vào một slide, ít slide hơn kế hoạch cũng được (phần 00 từ 5 xuống 3, phần 01 từ 5 xuống 4).
- **Không lặp giữa các phần và trong một phần:** phần 00 chỉ nêu ý tưởng (sơ đồ rút gọn, không số liệu kết quả); chi tiết MapPID ở phần Bộ điều khiển (slide 11 chỉ nói đặc tính xác lập, không nhắc lại ý tưởng đã nói ở slide 3); định nghĩa chỉ tiêu ε_w ở phần Đánh giá; một hình đã dùng ở phần này thì phần khác không dùng lại; công thức đã có ở slide trước thì chỉ trỏ lại (ví dụ `T_s = T_r − T_a` chỉ viết ở slide 2).
- **Thứ tự trong một phần đi theo đường của tín hiệu hoặc của lập luận** để người nghe không bị lạc (ví dụ phần mô hình: toàn hệ → cột lái → lốp → mô-men mục tiêu).
- Slide cảm ơn ghi bài JSTT là bản thảo đã nộp, đang phản biện (đổi 29/12). Logo trường lấy từ template chính thức, không tự vẽ.
- Repo là PUBLIC: không đưa thông tin cá nhân (ngày sinh, nơi sinh, địa chỉ) vào slide hay file nào.
- Câu hỏi hội đồng (13 câu) chép lại sau khi xong slide.

- **Ít bảng số chi tiết, chỉ đưa các số quan trọng (Tân, 25/12).** Slide kết quả là một hình trong quyển kèm vài số cần nhớ; bảng đầy đủ để ở phụ lục.

## 4. Phong cách (tự nhiên, không giống AI)

- **Tiêu đề là cụm danh từ ngắn** như đề mục đề án ("Cột lái", "Lốp: hệ số bám đi lên tay lái"). Ý chính nằm trong lời nói, hoặc nhiều nhất một câu ngắn cuối slide.
- **Mỗi slide một hình hoặc một bảng là chính.** Chữ trên slide chỉ là từ khóa; giải thích nằm trong Notes.
- **Cấm:** thẻ màu bo góc, vòng tròn đánh số, huy hiệu số, ô "số to" lặp khắp nơi, chữ đậm làm nhãn đầu dòng, chữ dày đặc, tiêu đề là câu dài đầy số.
- Số quan trọng đặt trong bảng hoặc ghi ngay trên hình. Sơ đồ vẽ bằng hình khối của PowerPoint. Hình đặt dưới tiêu đề, có chú thích nhỏ là tên hình (không ghi số hình) bên dưới (chú thích KHÔNG được đè lên hình: tính chiều cao hình = rộng × cao/rộng ảnh gốc).
- Hình nào chữ trục quá nhỏ khi chiếu thì vẽ lại bằng MATLAB cỡ chữ lớn hơn (báo trước khi vẽ).

## 5. Theme, font, công thức

- **Template 16:9 của trường** (`assets/template_hcmut.pptx`, thay theme 03 từ 25/12): bìa nền sáng có hai logo, slide nội dung nền trắng có hoa văn mờ và logo Bách khoa góc dưới phải, tiêu đề xanh đậm `1F3864`, chữ `222222`, chữ phụ `5F6875`, đường kẻ nhạt `C9CED6`. Ba bộ điều khiển giữ đúng màu hình MATLAB: Map `0072BD`, PID `D95319`, MapPID `77AC30`; không dùng màu khác. Không dùng màu phong thủy, không dùng màu chói.
- **Font: Calibri cho mọi chữ** (đặt cả latin, ea, cs, sym và ngôn ngữ vi-VN). Không dùng Georgia, Trebuchet MS (thiếu 92/148 chữ Việt có dấu). Đổi font phải kiểm bảng ký tự (cmap, fontTools) đủ 148 chữ Việt có dấu TRƯỚC.
- **Công thức là chữ thường có chỉ số dưới thật, KHÔNG dùng Equation gốc/OMML** (trên máy Tân Equation hiện `T_r` có gạch dưới) và KHÔNG dùng công thức dạng ảnh. Trong mã viết `T_{r}`: hàm `text()` đổi thành chỉ số dưới thật (baseline); hàm `equation()` ghép từ các phần tử `mrun`, `msub`, `mfrac`. Phân số viết một dòng `a / (b)`.
- KHÔNG dùng ký tự chỉ số Unicode (ᵣ, ₛ, ₀...) vì Calibri thiếu, PowerPoint lấy font khác bù. KHÔNG dùng dấu chấm/hai chấm kết hợp trên chữ (θ̈, θ̇): hiển thị lệch; viết đạo hàm là `dθ_{2}/dt`, `d²θ_{2}/dt²`.
- **Kiểu công thức (Tân chốt 18/12, kiểu 4 trong `test/test_chiso_duoi.pptx`):** chữ cái biến nghiêng (T, μ, v, a...), chỉ số đứng, cỡ chỉ số bằng 1.15 lần cỡ do PowerPoint tự thu (≈ 0.77 cỡ chữ chính, để cùng đậm nhạt với chữ chính); tên hàm và viết tắt nhiều chữ (tanh, sgn, RMS, max) đứng; đơn vị đứng. Mã nằm trong `tools/ppt_baove/mathtext.py`, mọi phần dùng chung.
- Công thức có khoảng trắng quanh `=`, `+`, `−`, `≤` và quanh dấu nhân `·` giữa các đại lượng (`C_{col} · dθ_{2}/dt`), không để dính chữ (`tanα`, `nstFyf`).
- Cỡ chữ công thức cùng một slide nên bằng nhau (khoảng 18-22), công thức dài thì giảm cỡ để vừa MỘT dòng.

## 6. Bố cục

- Chân slide dành cho số trang (giữa) và logo (phải): nội dung kết thúc trước y ≈ 6.75 in.
- Khối chữ đặt đủ cao để không xuống dòng ngoài ý muốn; chữ chú thích cỡ 10-14, chữ chính 15-22. Bố cục mới của phần 00 (24/12): tiêu đề slide 28, tiêu đề mục 17, chữ chính 16 dạng gạch đầu dòng, công thức chính 28, chú thích 12-14.
- Khi hình rộng toàn slide (Hình 3.5, 3.6) đặt rộng khoảng 9.6 in và căn giữa để còn chỗ cho công thức và bảng bên dưới.

## 7. Soát

- **Soát PDF bằng ẢNH, không bằng trích chữ (Tân chốt):** xuất từng trang ra PNG (khoảng 110 dpi, `pdftoppm -r 110 -png`) và NHÌN từng trang: chỉ số dưới đúng chưa, chữ tràn hay xuống dòng ngoài ý muốn không, hình lệch hay bị chú thích đè không, chữ sát hoặc chồng lên thanh tiến trình không. PDF phải giống slide. Mỗi lần sửa mã thì soát lại các trang bị ảnh hưởng, và sinh lại pptx, pdf của các phần đã có nếu sửa hàm dùng chung.
- Cloud chỉ có LibreOffice (Carlito thay Calibri, cùng độ rộng chữ), nên PDF cloud dùng để xem bố cục; chưa so được với PowerPoint thật. Báo người dùng mở pptx bằng PowerPoint đối chiếu.
- Trên PC, `build_main.py` xuất PDF bằng PowerPoint thật; không gọi `Quit()` nếu người dùng đang mở file (mã đã làm vậy). Đóng `PPT_main.pptx` trước khi dựng.

## 8. Làm việc ở chế độ CompanyMachine

Người dùng chỉ pull repo để xem (máy công ty không chạy local): mỗi lượt xong việc commit và push nhánh `release/company-machine` (xem `Tracking/CLAUDE.md`, mục CompanyMachine); không push `develop`. Cuối câu trả lời nêu thư mục phần vừa làm và hash commit. Commit chỉ gồm file mình đã đổi; thông điệp commit có tag `[cloud]`.

## 9. Số liệu đã kiểm khớp đề án (18/12)

K = 143.24; T_f = 2 N·m; m = 1573 kg; τ_m = 1.592 ms; chu kỳ riêng 0.174 s, tỉ số cản 0.17; Bảng 2.1 1.0-3.4 N·m; T_r 7.64 → 6.59 N·m (−13.7 %) khi μ 0.8 → 0.35 ở 60 km/h, 0.3 g; 60 km/h: mục tiêu 2.1 → 2.8, T_r 2.67 → 7.64 khi a_y 0.1 → 0.3 g; giới hạn trợ lực 5.7-9.8 N·m; độ dốc tự nhiên 7.87-16.22, K_max = 6.77, vùng chết 0.3 N·m; bản đồ bù 85 %, ΔT_s = −0.158 N·m (−5.6 % mục tiêu); cT_f/K = 1.4 s. Số kết quả chính lấy từ Bảng 4.5 của `luanvan.txt`.

## 10. Lịch sử sửa file này

- 18/12/2026: lập file (gộp từ kế hoạch bản 3 mục 1, nhật ký PPT Lượt 6-10); font Arial → Calibri, theme 03.
- 18/12/2026: thư mục theo phần `NN_<tên>/` (pptx + pdf + loinoi.md); chỉ dùng hình của Tân (ngoại lệ ảnh Hình 1.1); không đưa tổng quan nghiên cứu; cô đọng, không lặp; công thức là chữ có chỉ số dưới thật, bỏ Equation gốc; soát PDF bằng ảnh.
- 18/12/2026: viết lại gọn file; thêm quy trình làm một phần, quy tắc bố cục, chế độ CompanyMachine, quy tắc ký hiệu (không chấm trên chữ, khoảng trắng quanh toán tử), thêm phần 02 (slide 8-11).
- 18/12/2026 (Tân): mọi thử nghiệm đặt trong `thuyet_trinh/test/` (mục 1); tên phần/slide dùng đúng chữ trong đề án thuyết minh. Thử chỉ số dưới: `test/test_chiso_duoi.pptx`.
- 18/12/2026 (Tân): chốt kiểu công thức 4 (chữ nghiêng, chỉ số đứng to hơn); dựng lại cả 7 phần bằng `mathtext.py`.
- 18/12/2026 (Tân): phần "Chạy thêm" đổi thành "Thử nghiệm" (thư mục `05_ThuNghiem/`, slide 20 "Nguyên nhân chênh lệch giữa các bộ"); thêm bản ghép `99_BaoVe_Full/`.
- 24/12/2026 (Tân): thứ tự và nội dung nói theo `thuyet_trinh/FLOW_BaoVe.md` (25 slide chính, nói ý chính, ít số). Phần 00 dựng lại thành 6 slide (slide 2 giới thiệu hệ thống lái cho người chưa biết) với bố cục mới: tiêu đề không gạch chân vàng, không vạch vàng cạnh chữ, chân trang là hàng chữ tên phần thay cho thanh chấm tròn. Bố cục này chờ Tân duyệt rồi mới áp cho phần khác.
- 24/12/2026 (Tân): đổi "luận văn" thành "đề án tốt nghiệp" / "đề án" trong toàn repo. Phần 00: slide 2 dùng hình 3D kiểu CAD (`tools/ppt_baove/assets/he_thong_lai_3D.png`, mã vẽ `render_steering_3d.py`, chạy bằng Blender `bpy`); chữ nhỏ lại và thêm nội dung vì Tân thấy chữ to, ít nội dung. Chờ duyệt rồi mới áp dụng cho phần 01-06.
- 24/12/2026 (Tân): phần 01 dựng lại theo bố cục phần 00 và FLOW, còn 2 slide (7 Mô hình đối tượng, 8 Lốp và mô-men phản lực mặt đường), lời nói nằm trong `part_01.py`. Sơ đồ cột lái và giới hạn trợ lực đưa sang slide dự phòng khi làm phần 06.
- 24/12/2026 (Tân): phần 01 tách thành 4 slide vì bản 2 slide quá chung chung: 7 tổng quan (không công thức), 8 cột lái, 9 lốp, 10 thân xe, mỗi slide có hình. Hình 3D vẽ bằng `render_steering_3d.py` (PART = column, tyre, car), lưu ở `tools/ppt_baove/assets/`. Slide phần chi tiết: mỗi cụm một slide có hình, không gộp. FLOW thành 25 slide chính.
- 24/12/2026 (Tân): slide 8-10 đổi sang hình trong quyển (slide 8: Hình 2.1, slide 9: Hình 2.3); slide 7 và 10 giữ hình tự vẽ (thay cho dòng trên về hình của phần 01).
- 25/12/2026 (Tân): slide 8-10 rút còn hình, phương trình, giải thích ký hiệu.
- 25/12/2026 (Tân): phần 02 dựng lại thành slide 11-14 cùng kiểu slide 8-10; chỉ đưa hình, bảng quan trọng.
- 25/12/2026 (Tân): mỗi lần xong một phần thì ghép lại bản tổng gồm các phần đã làm.
- 25/12/2026 (Tân): xóa hết bản cũ, bản nháp, thư mục theo phần; chỉ còn một bản `PPT_main` (thay các dòng trên về thư mục phần, bản ghép và thư mục thử nghiệm).
- 25/12/2026 (Tân): phần thuật toán phải nói rõ khâu bù sớm – trễ pha và chỗ PID của đề án khác PID thường; đây là nội dung quan trọng, không được lược.
- 25/12/2026 (Tân): phần còn lại phải đủ nội dung như thuyết minh; `FLOW_BaoVe.md` ghi rõ mức nói từng mục (KỸ, GỌN, LƯỚT). Chỗ lý lẽ còn yếu thì nói ngắn, vẫn giữ một câu đúng mức như trong đề án. Cập nhật kế hoạch, Tân duyệt rồi mới dựng PPT.
- 25/12/2026 (Tân): ít bảng số chi tiết, chỉ nêu số quan trọng; chia lại thư mục theo phần, thêm `07_PhuLuc`, rồi ghép tất cả vào `PPT_main` (thay dòng trên về việc bỏ thư mục theo phần).
- 25/12/2026 (Tân): bài còn dài, bớt lý thuyết phụ ở phần nói (chuyển xuống phụ lục); không dùng hình nhiễu dày đặc khó đọc như Hình 5.5.
- 25/12/2026 (Tân): trên slide không ghi số hình, số bảng, số mục, số phương trình hay "của đề án" để đối chiếu với quyển; chỉ ghi tên hình, tên phương trình. Nguồn số liệu ngoài ghi bằng tên, không ghi [số].
- 25/12/2026 (Tân): số nào chưa chắc chắn thì bỏ hẳn khỏi slide, chỉ đưa số đã chắc.
- 25/12/2026 (thầy hướng dẫn góp ý, Tân bảo lên lại kế hoạch): bài nói 10 phút, 10-15 slide chính, còn lại xuống phụ lục; phải thấy rõ mạch chuyện và ý nghĩa; có slide khảo sát và khoảng trống (thay quy tắc 18/12 không đưa tổng quan nghiên cứu); dùng template của trường (sẽ thay theme 03 khi dựng lại). Kế hoạch ở `FLOW_BaoVe.md`, `PPT_main` chưa sửa.
- 25/12/2026 (Tân): làm lại còn khoảng 20 slide theo template của trường: 15 slide nói, 5 slide dự phòng (thay 34 slide phụ lục trong kế hoạch); năm thư mục phần.
- 29/12/2026 (Tân): dựng lại theo `FLOW_BaoVe.md` viết sau góp ý của thầy hướng dẫn: 25 slide (16 nói, 7 dự phòng), thêm bài toán điều khiển, vòng kín đầy đủ, luật điều khiển, ổn định và cài đặt số, hai slide Simulink; đưa lại bậc μ = 0.24.
- 30/12/2026 (Tân): bỏ bậc μ = 0.24 khỏi slide 11 vì ngoài miền áp dụng của mô hình; mốc 10 % chỉ dùng cho giữ cua ổn định trên đường trơn, vũng nước so bằng RMS; slide vẫn phải cho thấy ưu thế của hai bộ có PID.

**Sơ đồ khối (Tân chốt 30/12/2026):** không tự vẽ lại sơ đồ khối điều khiển bằng hình khối PowerPoint; dùng đúng hình sơ đồ của quyển (`Documents/Thesis/viet/draft/ch3/`). Riêng sơ đồ mô hình đối tượng tự vẽ có kèm ảnh 3D được giữ. Cần nói điều quyển không vẽ (đường chống bão hòa, vòng hở) thì ghi bằng công thức hoặc một dòng chữ. Mục này thay mọi quy định khác ở trên nếu mâu thuẫn.
