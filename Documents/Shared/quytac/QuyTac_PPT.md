# Quy tắc làm slide bảo vệ đề án (PPT)

Lập 18/12/2026 theo yêu cầu người dùng (Tân), viết lại gọn 18/12 sau khi chốt thêm nhiều quy tắc trong lúc dựng phần 00-02. Đây là NƠI DUY NHẤT ghi quy tắc làm PPT; nếu kế hoạch hay nhật ký ghi khác thì file này thắng. Quy tắc chung của repo vẫn theo `Tracking/CLAUDE.md`. Quy tắc mới chốt thì sửa đúng mục liên quan và thêm một dòng vào mục 10.

## 1. Phạm vi và cấu trúc thư mục

- Slide bảo vệ đề án bản tiếng Việt đã nộp (`96ecf39`), thuyết trình 20-25 phút (kế hoạch 29 slide, 23 phút; được phép ít slide hơn nếu gộp được, xem mục 3).
- Mỗi phần nội dung một thư mục `Documents/Thesis/viet/thuyet_trinh/NN_<tên>/` (NN = 00, 01, 02... tăng dần; giống `draft/` của đề án nhưng chia theo nội dung, không theo chương), trong đó đúng ba file cùng tên:
  - `NN_<tên>.pptx` (slide; định dạng .pptx, không .ppt vì python-pptx không ghi được),
  - `NN_<tên>.pdf` (bản xem thử, sinh ngay sau khi dựng),
  - `NN_<tên>_loinoi.md` (script tập nói, lời nói từng slide).
- Đã có: `00_DatVanDe_DeXuat/` (slide 1-6, dựng lại 24/12 bằng `part_00.py` theo `FLOW_BaoVe.md`; các phần 03-06 chưa đánh lại số), `01_MoHinh/` (slide 7-10, dựng lại 24/12 bằng `part_01.py`), `02_BoDieuKhien/` (slide 11-14, dựng lại 25/12 bằng `part_02.py`), `03_HieuChinh/` (12-15), `04_DanhGia/` (16-19), `05_ThuNghiem/` (20-22), `06_KetLuan/` (23-24, dự phòng 25-32). Số slide nối tiếp giữa các phần; kế hoạch `KeHoach_ThuyetTrinh_BaoVe.md` được đánh số lại cho phần nào vừa dựng. Phần chưa dựng giữ số cũ trong kế hoạch.
- **Bản ghép (Tân, 25/12):** `thuyet_trinh/99_BaoVe_Full/99_BaoVe_Full.pptx` và `.pdf` chỉ gồm các phần đã dựng theo bố cục mới (hiện 00-02, slide 1-14), để xem một file thay vì từng file. Dựng xong phần nào thì thêm vào `DONE` trong `tools/ppt_baove/merge_parts.py`, chạy lại rồi `soffice --headless --convert-to pdf`. Không sửa tay.
- **Thử nghiệm:** mọi thứ thử (slide thử, so sánh kiểu chữ, kiểu công thức, bố cục, phương án chưa chốt) đặt trong `Documents/Thesis/viet/thuyet_trinh/test/` (pptx và pdf xem thử; mã dựng ở `tools/ppt_baove/test_*.py`). KHÔNG đặt thử nghiệm vào thư mục các phần `NN_<tên>/`. Chốt phương án rồi mới sửa mã chính, dựng lại các phần, và ghi lý do vào mục 10.
- `tt/` chỉ chứa 15 phương án theme (`Theme_15_phuong_an.pptx`). Mã dựng ở `tools/ppt_baove/` (`build_v3.py`, `make_themes.py`). Khung PPT chỉ ghi nhật ký `Tracking/historychat_ppt.md` và hai thư mục này.
- File cũ không dùng nữa: `BaoVe_LuanVan_TramMinhTan.pptx` và pdf xem trước, `BaoVe_LuanVan_v3.pptx` (đợt 1 cũ), `build.js`, `eqs.py`.

## 2. Quy trình làm một phần

1. **Kế hoạch trước, slide sau.** Sửa mục slide tương ứng trong `KeHoach_ThuyetTrinh_BaoVe.md`: mỗi slide có "Trên slide" và "Lời nói". Dòng "Lời nói" phải là MỘT đoạn nằm trong cặp nháy kép `"..."` (mã đọc Notes bằng cách này). Notes của slide đọc thẳng từ kế hoạch, KHÔNG gõ lại trong mã. (Từ 24/12, phần dựng lại 00, 01, 02 theo `FLOW_BaoVe.md`, lời nói nằm trong `NOTES` của `part_NN.py`.)
2. Đối chiếu MỌI số, số phương trình, số hình với `luanvan.txt` trước khi đưa lên slide.
3. Mỗi phần một file mã `tools/ppt_baove/part_NN.py` (hàm dùng chung ở `build_v3.py`, `part_00.py`, `part_01.py`; lời nói nằm trong `NOTES` của file phần); dựng: `python tools/ppt_baove/part_NN.py` (mặc định ghi vào `thuyet_trinh/NN_<tên>/NN_<tên>.pptx`).
4. Sinh PDF: `soffice --headless --convert-to pdf NN_<tên>.pptx` trong thư mục phần đó.
5. **Soát PDF bằng ẢNH, không bằng trích chữ** (xem mục 7), sửa, dựng lại, soát lại.
6. Sinh `NN_<tên>_loinoi.md` từ "Lời nói" trong kế hoạch.
7. Ghi mục "Lượt N" vào `historychat_ppt.md` (và TRẠNG THÁI HIỆN TẠI), cập nhật mục 1 của file này nếu thêm phần, rồi commit và push (mục 8).
8. Báo người dùng: nêu nội dung từng slide, lỗi đã sửa, và việc chưa soát được (PowerPoint thật). Người dùng duyệt thì làm phần tiếp.

Sửa tay trên pptx sẽ MẤT khi dựng lại, nên mọi sửa đổi làm trong mã hoặc trong kế hoạch.

## 3. Nội dung

- **Slide chi tiết từng cụm (Tân, 25/12): chỉ có hình, phương trình và giải thích ký hiệu.** Không thêm gạch đầu dòng diễn giải, bảng thông số, ví dụ số, phạm vi áp dụng; người đọc xem bản thuyết minh. Diễn giải để trong lời nói. Chỉ đưa hình, bảng thật sự có ý nghĩa, quan trọng; mỗi slide một hình (ví dụ phần 02 bỏ Hình 3.2 và Bảng 3.3). Tránh câu tối nghĩa kiểu "chuyển động của xe quay lại lốp".
- **Hình (Tân, 24/12):** hình 3D chỉ dùng cho phần giới thiệu (phần 00) và slide 7 tổng quan mô hình. Từ slide chi tiết trở đi dùng ĐÚNG hình trong quyển đề án, ghi số hình; không vẽ thêm hình hay đồ thị không có trong quyển. Ngoại lệ Tân chốt: slide 10 dùng hình xe nhìn từ trên tự vẽ, vì quyển không có hình mô hình thân xe (Hình 2.2 chỉ là bánh trước).
- **Gọi là "đề án tốt nghiệp" (gọn: "đề án"), KHÔNG gọi là "luận văn"** (Tân, 24/12), trên slide, lời nói và mọi tài liệu trong repo.
- **Tên phần, tên slide và thuật ngữ dùng đúng chữ trong đề án thuyết minh** (Tân, 18/12): chữ nào đề án gọi thế nào thì slide gọi thế đó, không tự đặt tên mới (ví dụ phần "Chạy thêm" nghe lạ nên đã đổi thành "Thử nghiệm", lấy từ tên Chương 5).
- Mạch nói một câu: bản đồ trợ lực không biết mặt đường nên đường trơn thì vô-lăng nhẹ đi; đề án giữ bản đồ và mắc thêm nhánh PID song song; dựng mô hình, thiết kế ba bộ điều khiển, chọn tham số cả ba theo cùng một cách, so trên các kịch bản mới.
- Tám phần, thanh tiến trình ở chân slide báo đang ở phần nào: Vấn đề, Đề xuất, Mô hình, Bộ điều khiển, Hiệu chỉnh, Đánh giá, Thử nghiệm, Kết luận.
- **Mọi con số phải có trong đề án đã nộp**, ghi rõ mục/bảng/hình nguồn trong kế hoạch. Không đưa số tự tính thêm (bản 2 từng có góc trượt, vệt lốp ở mu 0.5, T_r ở 0.1 g: đã bỏ). Muốn thêm số mới thì chạy lại trên mô hình và báo người dùng trước. Không dùng hình không có trong đề án đã nộp (ví dụ hình F_y, T_r theo góc trượt).
- Kết luận chính là MapPID so với Map; so với PID thì nói thẳng chỗ MapPID kém (WEAVE: E_RMS kém 10.9 %), không nói quá (xem `QuyTac_LuanVan.md`).
- **Chỉ dùng hình do Tân tự vẽ hoặc tự làm** (hình MATLAB, hình sơ đồ của đề án, sơ đồ hình khối dựng trong PPT). KHÔNG đưa ảnh/hình của người khác, trừ MỘT ngoại lệ: ảnh cụm cột lái Hình 1.1 (Wikimedia CC BY-SA, Tân đồng ý dùng; ghi nguồn dưới ảnh). KHÔNG vẽ đường cong "minh họa" không lấy từ dữ liệu.
- **Không đưa tổng quan nghiên cứu của người khác lên slide** (bảng các hướng đã có, tên tác giả, trục ngưỡng của nghiên cứu khác): để trong quyển thuyết minh, hội đồng hỏi thì trả lời miệng. Nguồn mốc 10 % nói miệng.
- **Cô đọng, ít slide:** hình vừa phải, không chiếm cả slide; gộp các ý cùng mạch vào một slide, ít slide hơn kế hoạch cũng được (phần 00 từ 5 xuống 3, phần 01 từ 5 xuống 4).
- **Không lặp giữa các phần và trong một phần:** phần 00 chỉ nêu ý tưởng (sơ đồ rút gọn, không số liệu kết quả); chi tiết MapPID ở phần Bộ điều khiển (slide 11 chỉ nói đặc tính xác lập, không nhắc lại ý tưởng đã nói ở slide 3); định nghĩa chỉ tiêu ε_w ở phần Đánh giá; một hình đã dùng ở phần này thì phần khác không dùng lại; công thức đã có ở slide trước thì chỉ trỏ lại (ví dụ `T_s = T_r − T_a` chỉ viết ở slide 2).
- **Thứ tự trong một phần đi theo đường của tín hiệu hoặc của lập luận** để người nghe không bị lạc (ví dụ phần mô hình: toàn hệ → cột lái → lốp → mô-men mục tiêu).
- Slide cảm ơn ghi bài JSTT là bản thảo chưa công bố. Chưa có logo trường trong repo: không tự vẽ logo.
- Repo là PUBLIC: không đưa thông tin cá nhân (ngày sinh, nơi sinh, địa chỉ) vào slide hay file nào.
- Câu hỏi hội đồng (13 câu) chép lại sau khi xong slide.

## 4. Phong cách (tự nhiên, không giống AI)

- **Tiêu đề là cụm danh từ ngắn** như đề mục đề án ("Cột lái", "Lốp: hệ số bám đi lên tay lái"). Ý chính nằm trong lời nói, hoặc nhiều nhất một câu ngắn cuối slide.
- **Mỗi slide một hình hoặc một bảng là chính.** Chữ trên slide chỉ là từ khóa; giải thích nằm trong Notes.
- **Cấm:** thẻ màu bo góc, vòng tròn đánh số, huy hiệu số, ô "số to" lặp khắp nơi, chữ đậm làm nhãn đầu dòng, chữ dày đặc, tiêu đề là câu dài đầy số.
- Số quan trọng đặt trong bảng hoặc ghi ngay trên hình. Sơ đồ vẽ bằng hình khối của PowerPoint. Hình đặt dưới tiêu đề, có chú thích nhỏ "Hình x.y của đề án" bên dưới (chú thích KHÔNG được đè lên hình: tính chiều cao hình = rộng × cao/rộng ảnh gốc).
- Hình nào chữ trục quá nhỏ khi chiếu thì vẽ lại bằng MATLAB cỡ chữ lớn hơn (báo trước khi vẽ).

## 5. Theme, font, công thức

- Theme 03 (Tân chốt): bìa nền navy `0B2545`, vạch vàng `F2A900`; slide nội dung nền trắng, tiêu đề navy, chữ `222222`, chữ phụ `6B7280`, đường kẻ nhạt `C9CED6`. Ba bộ điều khiển giữ đúng màu hình MATLAB: Map `0072BD`, PID `D95319`, MapPID `77AC30`; không dùng màu khác. Không dùng màu phong thủy, không dùng màu chói.
- **Font: Calibri cho mọi chữ** (đặt cả latin, ea, cs, sym và ngôn ngữ vi-VN). Không dùng Georgia, Trebuchet MS (thiếu 92/148 chữ Việt có dấu). Đổi font phải kiểm bảng ký tự (cmap, fontTools) đủ 148 chữ Việt có dấu TRƯỚC.
- **Công thức là chữ thường có chỉ số dưới thật, KHÔNG dùng Equation gốc/OMML** (trên máy Tân Equation hiện `T_r` có gạch dưới) và KHÔNG dùng công thức dạng ảnh. Trong mã viết `T_{r}`: hàm `text()` đổi thành chỉ số dưới thật (baseline); hàm `equation()` ghép từ các phần tử `mrun`, `msub`, `mfrac`. Phân số viết một dòng `a / (b)`.
- KHÔNG dùng ký tự chỉ số Unicode (ᵣ, ₛ, ₀...) vì Calibri thiếu, PowerPoint lấy font khác bù. KHÔNG dùng dấu chấm/hai chấm kết hợp trên chữ (θ̈, θ̇): hiển thị lệch; viết đạo hàm là `dθ_{2}/dt`, `d²θ_{2}/dt²`.
- **Kiểu công thức (Tân chốt 18/12, kiểu 4 trong `test/test_chiso_duoi.pptx`):** chữ cái biến nghiêng (T, μ, v, a...), chỉ số đứng, cỡ chỉ số bằng 1.15 lần cỡ do PowerPoint tự thu (≈ 0.77 cỡ chữ chính, để cùng đậm nhạt với chữ chính); tên hàm và viết tắt nhiều chữ (tanh, sgn, RMS, max) đứng; đơn vị đứng. Mã nằm trong `tools/ppt_baove/mathtext.py`, mọi phần dùng chung.
- Công thức có khoảng trắng quanh `=`, `+`, `−`, `≤` và quanh dấu nhân `·` giữa các đại lượng (`C_{col} · dθ_{2}/dt`), không để dính chữ (`tanα`, `nstFyf`).
- Cỡ chữ công thức cùng một slide nên bằng nhau (khoảng 18-22), công thức dài thì giảm cỡ để vừa MỘT dòng.

## 6. Bố cục

- Chân slide dành cho thanh tiến trình (từ y ≈ 6.8 in trở xuống): nội dung kết thúc trước y ≈ 6.7 in, không sát thanh.
- Khối chữ đặt đủ cao để không xuống dòng ngoài ý muốn; chữ chú thích cỡ 10-14, chữ chính 15-22. Bố cục mới của phần 00 (24/12): tiêu đề slide 28, tiêu đề mục 17, chữ chính 16 dạng gạch đầu dòng, công thức chính 28, chú thích 12-14.
- Khi hình rộng toàn slide (Hình 3.5, 3.6) đặt rộng khoảng 9.6 in và căn giữa để còn chỗ cho công thức và bảng bên dưới.

## 7. Soát

- **Soát PDF bằng ẢNH, không bằng trích chữ (Tân chốt):** xuất từng trang ra PNG (khoảng 110 dpi, `pdftoppm -r 110 -png`) và NHÌN từng trang: chỉ số dưới đúng chưa, chữ tràn hay xuống dòng ngoài ý muốn không, hình lệch hay bị chú thích đè không, chữ sát hoặc chồng lên thanh tiến trình không. PDF phải giống slide. Mỗi lần sửa mã thì soát lại các trang bị ảnh hưởng, và sinh lại pptx, pdf của các phần đã có nếu sửa hàm dùng chung.
- Cloud chỉ có LibreOffice (Carlito thay Calibri, cùng độ rộng chữ), nên PDF cloud dùng để xem bố cục; chưa so được với PowerPoint thật. Báo người dùng mở pptx bằng PowerPoint đối chiếu.
- Trên PC khi soát bằng PowerPoint: không gọi `$app.Quit()` nếu người dùng đang mở file.

## 8. Làm việc ở chế độ CompanyMachine

Người dùng chỉ pull repo để xem (máy công ty không chạy local): mỗi lượt xong việc commit và push nhánh `release/company-machine` (xem `Tracking/CLAUDE.md`, mục CompanyMachine); không push `main`. Cuối câu trả lời nêu thư mục phần vừa làm và hash commit. Commit chỉ gồm file mình đã đổi; thông điệp commit có tag `[cloud]`.

## 9. Số liệu đã kiểm khớp đề án (18/12)

K = 143.24; T_f = 2 N·m; m = 1573 kg; τ_m = 1.592 ms; chu kỳ riêng 0.174 s, tỉ số cản 0.17; Bảng 2.1 1.0-3.4 N·m; T_r 7.64 → 6.59 N·m (−13.7 %) khi μ 0.8 → 0.35 ở 60 km/h, 0.3 g; 60 km/h: mục tiêu 2.1 → 2.8, T_r 2.67 → 7.64 khi a_y 0.1 → 0.3 g; giới hạn trợ lực 5.7-9.8 N·m; độ dốc tự nhiên 7.87-16.22, K_max = 6.77, vùng chết 0.3 N·m; bản đồ bù 85 %, ΔT_s = −0.158 N·m (−5.6 % mục tiêu); cT_f/K = 1.4 s. Số kết quả chính lấy từ Bảng 4.5 của `luanvan.txt`.

## 10. Lịch sử sửa file này

- 18/12/2026: lập file (gộp từ kế hoạch bản 3 mục 1, nhật ký PPT Lượt 6-10); font Arial → Calibri, theme 03.
- 18/12/2026: thư mục theo phần `NN_<tên>/` (pptx + pdf + loinoi.md); chỉ dùng hình của Tân (ngoại lệ ảnh Hình 1.1); không đưa tổng quan nghiên cứu; cô đọng, không lặp; công thức là chữ có chỉ số dưới thật, bỏ Equation gốc; soát PDF bằng ảnh.
- 18/12/2026: viết lại gọn file; thêm quy trình làm một phần, quy tắc bố cục, chế độ CompanyMachine, quy tắc ký hiệu (không chấm trên chữ, khoảng trắng quanh toán tử), thêm phần 02 (slide 8-11).
- 18/12/2026 (Tân): mọi thử nghiệm đặt trong `thuyet_trinh/test/` (mục 1); tên phần/slide dùng đúng chữ trong đề án thuyết minh. Thử chỉ số dưới: `test/test_chiso_duoi.pptx`.
- 18/12/2026 (Tân): chốt kiểu công thức 4 (chữ nghiêng, chỉ số đứng to hơn); dựng lại cả 7 phần bằng `mathtext.py`.
- 18/12/2026 (Tân): phần "Chạy thêm" đổi thành "Thử nghiệm" (thư mục `05_ThuNghiem/`, slide 20 "Nguyên nhân chênh lệch giữa các bộ"); thêm bản ghép `99_BaoVe_Full/`.
- 24/12/2026 (Tân): thứ tự và nội dung nói theo `thuyet_trinh/FLOW_BaoVe.md` (23 slide chính, nói ý chính, ít số). Phần 00 dựng lại thành 6 slide (slide 2 giới thiệu hệ thống lái cho người chưa biết) với bố cục mới: tiêu đề không gạch chân vàng, không vạch vàng cạnh chữ, chân trang là hàng chữ tên phần thay cho thanh chấm tròn. Bố cục này chờ Tân duyệt rồi mới áp cho phần khác.
- 24/12/2026 (Tân): đổi "luận văn" thành "đề án tốt nghiệp" / "đề án" trong toàn repo. Phần 00: slide 2 dùng hình 3D kiểu CAD (`tools/ppt_baove/assets/he_thong_lai_3D.png`, mã vẽ `render_steering_3d.py`, chạy bằng Blender `bpy`); chữ nhỏ lại và thêm nội dung vì Tân thấy chữ to, ít nội dung. Chờ duyệt rồi mới áp dụng cho phần 01-06.
- 24/12/2026 (Tân): phần 01 dựng lại theo bố cục phần 00 và FLOW, còn 2 slide (7 Mô hình đối tượng, 8 Lốp và mô-men phản lực mặt đường), lời nói nằm trong `part_01.py`. Sơ đồ cột lái và giới hạn trợ lực đưa sang slide dự phòng khi làm phần 06.
- 24/12/2026 (Tân): phần 01 tách thành 4 slide vì bản 2 slide quá chung chung: 7 tổng quan (không công thức), 8 cột lái, 9 lốp, 10 thân xe, mỗi slide có hình. Hình 3D vẽ bằng `render_steering_3d.py` (PART = column, tyre, car), lưu ở `tools/ppt_baove/assets/`. Slide phần chi tiết: mỗi cụm một slide có hình, không gộp. FLOW thành 25 slide chính.
- 24/12/2026 (Tân): slide 8-10 đổi sang hình trong quyển (slide 8: Hình 2.1, slide 9: Hình 2.3); slide 7 và 10 giữ hình tự vẽ (thay cho dòng trên về hình của phần 01).
- 25/12/2026 (Tân): slide 8-10 rút còn hình, phương trình, giải thích ký hiệu.
- 25/12/2026 (Tân): phần 02 dựng lại thành slide 11-14 cùng kiểu slide 8-10; chỉ đưa hình, bảng quan trọng.
- 25/12/2026 (Tân): mỗi lần xong một phần thì ghép lại bản tổng gồm các phần đã làm.
