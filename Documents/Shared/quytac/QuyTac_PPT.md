# Quy tắc làm slide bảo vệ luận văn (PPT)

Lập 18/12/2026 theo yêu cầu người dùng: gộp mọi quy tắc làm slide đã chốt rải rác (kế hoạch bản 3 mục 1, nhật ký `Tracking/historychat_ppt.md` Lượt 6-10, mã `tools/ppt_baove/build_v3.py`) vào MỘT file. Đây là NƠI DUY NHẤT ghi quy tắc làm PPT; nếu file khác (kế hoạch, nhật ký) ghi khác thì file này thắng. Quy tắc chung của repo vẫn theo `Tracking/CLAUDE.md`. Quy tắc mới chốt thì sửa file này và thêm một dòng vào mục 9.

## 1. Phạm vi và quy trình

- Slide bảo vệ luận văn bản tiếng Việt đã nộp (`96ecf39`), thuyết trình 20-25 phút, 29 slide (23 phút) + slide dự phòng.
- Thư mục: kế hoạch và file pptx ở `Documents/Thesis/viet/thuyet_trinh/`, mã dựng ở `tools/ppt_baove/`. Khung PPT chỉ ghi nhật ký `Tracking/historychat_ppt.md` và hai thư mục này.
- **Kế hoạch trước, slide sau:** `KeHoach_ThuyetTrinh_BaoVe.md` là nguồn duy nhất của nội dung. Mỗi slide có hai phần: "Trên slide" (chữ, hình hiện trên màn hình) và "Lời nói" (đưa vào Notes). Notes đọc thẳng từ file kế hoạch, KHÔNG gõ lại trong mã.
- **Dựng theo đợt, duyệt rồi mới làm tiếp (người dùng chốt 18/12):** 6 đợt theo thứ tự vấn đề -> giải pháp -> mô hình -> thuật toán -> hiệu chỉnh -> đánh giá -> chạy thêm. Xong một đợt thì gửi PDF xuất từ PowerPoint, người dùng duyệt rồi mới dựng đợt sau.
- Mỗi đợt thêm hàm `slideNN` vào `build_v3.py`; sửa tay trên pptx sẽ MẤT khi dựng lại, nên mọi sửa đổi làm trong mã.
- File cũ không dùng nữa: `BaoVe_LuanVan_TramMinhTan.pptx`, pdf xem trước, `build.js`, `eqs.py` (bản 2 bị chê lỗi font và trông như AI).

- **Chia thư mục theo phần nội dung, giống `draft/` của luận văn nhưng theo nội dung chứ không theo chương (người dùng chốt 18/12):** mỗi phần một thư mục `thuyet_trinh/NN_<tên>/` (NN = 00, 01, 02... tăng dần), trong đó đúng ba file cùng tên: `NN_<tên>.pptx` (slide), `NN_<tên>.pdf` (bản xem thử, sinh ngay sau khi dựng xong, gửi người dùng xem), `NN_<tên>_loinoi.md` (script tập nói). Định dạng .pptx (python-pptx không ghi được .ppt cũ). Số slide giữ theo số trong kế hoạch. Đã có: `00_DatVanDe_DeXuat/` (đặt vấn đề + đề xuất, slide 1-3), `01_MoHinh/` (mô hình, slide 4-7: toàn hệ → cột lái → lốp → mô-men mục tiêu). Số slide nối tiếp giữa các phần. Thư mục `tt/` giữ nguyên, chỉ chứa 15 phương án theme.
- **PDF xem thử:** xong phần nào sinh PDF phần đó ngay. Cloud chỉ có LibreOffice nên PDF cloud dùng để xem bố cục; công thức (Equation gốc) hiện thành chữ thường, font Calibri thay bằng Carlito. Bản soát chính thức vẫn là PDF xuất từ PowerPoint trên PC.

## 2. Nội dung

- Mạch nói một câu: bản đồ trợ lực không biết mặt đường nên đường trơn thì vô-lăng nhẹ đi; luận văn giữ bản đồ và mắc thêm nhánh PID song song; dựng mô hình, thiết kế ba bộ điều khiển, chọn tham số cả ba theo cùng một cách, so trên các kịch bản mới.
- Tám phần, thanh tiến trình ở chân slide báo đang ở phần nào: Vấn đề, Đề xuất, Mô hình, Bộ điều khiển, Hiệu chỉnh, Đánh giá, Chạy thêm, Kết luận.
- **Mọi con số phải có trong luận văn đã nộp (`luanvan.txt`), ghi rõ mục/bảng/hình nguồn trong kế hoạch.** Không đưa số tự tính thêm (bản 2 từng có góc trượt, vệt lốp ở mu 0.5, T_r ở 0.1 g: đã bỏ). Muốn thêm số mới thì chạy lại trên mô hình và báo người dùng trước.
- Kết luận chính là MapPID so với Map; so với PID thì nói thẳng chỗ MapPID kém (WEAVE: E_RMS kém 10.9 %), không nói quá (xem `QuyTac_LuanVan.md` phần chống nói quá).
- **Chỉ dùng hình do Tân tự vẽ hoặc tự làm** (hình MATLAB, sơ đồ của luận văn, hoặc sơ đồ hình khối dựng trong PPT). KHÔNG đưa ảnh hay hình của người khác, trừ ảnh cụm cột lái Hình 1.1 (Wikimedia CC BY-SA, Tân đồng ý dùng 18/12, ghi nguồn dưới ảnh); KHÔNG vẽ đường cong "minh họa" không lấy từ dữ liệu (Tân chốt 18/12).
- **Không đưa tổng quan nghiên cứu của người khác lên slide** (bảng các hướng đã có, tên tác giả): để trong quyển thuyết minh, hội đồng hỏi thì trả lời miệng. Phần 00 chỉ nói vấn đề và đề xuất của luận văn (Tân chốt 18/12).
- **Cô đọng, ít slide (Tân chốt 18/12):** hình vừa phải, không chiếm cả slide; gộp các ý cùng mạch vào một slide, được phép ít slide hơn kế hoạch. Phần 00 còn 3 slide (bìa; vấn đề: ảnh + bản đồ + chuỗi trợ lực thừa; đề xuất MapPID + mục tiêu 10 %).
- **Không lặp giữa các phần:** phần 00 chỉ nêu ý tưởng (sơ đồ rút gọn, không số liệu kết quả); chi tiết MapPID ở phần Bộ điều khiển, định nghĩa chỉ tiêu ε_w ở phần Đánh giá; hình nào đã dùng ở một phần thì phần khác không dùng lại (ví dụ Hình 3.3, 3.4 thuộc phần Bộ điều khiển).
- Slide cảm ơn ghi bài JSTT là bản thảo chưa công bố. Chưa có logo trường trong repo: không tự vẽ logo.
- Repo là PUBLIC: không đưa thông tin cá nhân (ngày sinh, nơi sinh, địa chỉ) vào slide hay file nào trong repo.
- Câu hỏi hội đồng (13 câu) chép lại sau khi xong slide.

## 3. Phong cách (tự nhiên, không giống AI)

- **Tiêu đề là cụm danh từ ngắn** như đề mục luận văn ("Mô hình lốp", "Kết quả kịch bản SLIP"). Ý chính nằm trong lời nói, hoặc nhiều nhất một câu ngắn cuối slide.
- **Mỗi slide một hình hoặc một bảng là chính.** Chữ trên slide chỉ là từ khóa, tối đa 3-4 dòng; giải thích nằm trong Notes.
- **Cấm:** thẻ màu bo góc, vòng tròn đánh số 1-2-3, huy hiệu số, ô "số to" lặp khắp nơi, chữ đậm làm nhãn đầu dòng, chữ dày đặc, tiêu đề là câu dài đầy số.
- Số quan trọng đặt trong bảng hoặc ghi ngay trên hình. Sơ đồ vẽ bằng hình khối của PowerPoint.
- Hình lấy từ luận văn (`Documents/Thesis/viet/draft/chN/`), đặt to. Hình nào chữ trục quá nhỏ khi chiếu thì vẽ lại bằng MATLAB cỡ chữ lớn hơn (báo trước khi vẽ).

## 4. Theme và font (người dùng chốt theme 03 ngày 18/12)

- Bìa nền navy `0B2545`, vạch vàng `F2A900`; slide nội dung nền trắng, tiêu đề navy, chữ `222222`, chữ phụ `6B7280`, đường kẻ nhạt `C9CED6`.
- Ba bộ điều khiển giữ đúng màu hình MATLAB trong luận văn: Map `0072BD`, PID `D95319`, MapPID `77AC30`. Không dùng màu khác.
- Không dùng màu chọn theo phong thủy, không dùng màu chói (người dùng loại 18/12). 15 phương án để tra lại: `thuyet_trinh/tt/Theme_15_phuong_an.pptx`, mã `make_themes.py`.
- **Font: Calibri cho mọi chữ** (đã đặt cả latin, ea, cs, sym và ngôn ngữ vi-VN). Không dùng Georgia, Trebuchet MS (thiếu 92/148 chữ có dấu tiếng Việt nên PowerPoint lấy font khác bù). Đổi font phải kiểm bảng ký tự (cmap, fontTools) đủ 148 chữ Việt có dấu TRƯỚC.
- Chỉ số dưới trong chữ thường cũng viết `T_{r}` trong mã (hàm `text` đổi thành chỉ số dưới thật); KHÔNG dùng ký tự chỉ số Unicode (ᵣ, ₛ...) vì Calibri thiếu, PowerPoint lấy font khác bù.
- Thứ tự trong một phần đi theo đường của tín hiệu hoặc của lập luận; không nhắc lại công thức đã có ở slide trước (chỉ trỏ lại).
- **Công thức viết bằng chữ thường có chỉ số dưới thật (Tân chốt 18/12), KHÔNG dùng Equation gốc/OMML** (trên máy Tân Equation hiện thành T_r có gạch dưới). Trong mã, `equation()` ghép chữ và đổi `T_{r}` thành chỉ số dưới thật (baseline). Phân số viết một dòng `a / b`. Không công thức dạng ảnh.

## 5. Dựng và kiểm

- Mã Python (`python-pptx`, lxml), chạy `python tools/ppt_baove/build_v3.py <phần> [out.pptx]` (phần = 00, 01..., bảng `PARTS` trong mã; mặc định ghi vào `thuyet_trinh/NN_<tên>/NN_<tên>.pptx`) trên PC (PowerPoint có sẵn). Cloud không có PowerPoint nên chỉ viết mã, không soát hình.
- **Soát bằng chính PowerPoint** (xuất PDF/ảnh qua PowerPoint), KHÔNG dùng LibreOffice để soát chính thức (LibreOffice làm vỡ công thức); cloud không có PowerPoint nên chỉ dùng LibreOffice sinh PDF xem thử bố cục. Lỗi thường gặp đã sửa: chữ xuống dòng sai, khung đè nút cộng, ký hiệu a_y.
- **Soát PDF bằng ẢNH, không bằng trích chữ (Tân chốt 18/12):** sau khi sinh PDF, xuất từng trang ra PNG (khoảng 110 dpi) và nhìn từng trang: công thức có chỉ số dưới đúng không, chữ có tràn hay xuống dòng ngoài ý muốn không, hình có lệch, chồng chữ không. PDF phải giống slide; chỉ nhìn văn bản trích ra là chưa đủ. Mỗi lần sửa mã thì soát lại các trang bị ảnh hưởng.
- Khi xuất ảnh bằng PowerShell: không gọi `$app.Quit()` nếu người dùng đang mở file.
- Mỗi lần xong đợt: ghi mục "Lượt N" vào `historychat_ppt.md`, cập nhật TRẠNG THÁI HIỆN TẠI, rồi commit (chế độ CompanyMachine thì push nhánh `release/company-machine`).

## 6. Dữ liệu và tham số được phép trích

Số liệu đã kiểm khớp luận văn (18/12): K = 143.24, T_f = 2, m = 1573, Bảng 2.1 1.0-3.4 N·m, tau_f <= 79.6 ms, PM >= 30 độ và GM >= 2 theo [22], cT_f/K = 1.4 s, rho_delay <= 1.45, 9.53 % ở 25 km/h 0.25 g, ngưỡng JND 10.2-18 %. Số kết quả chính lấy từ Bảng 4.5 (xem `thesis-status` trong bộ nhớ dự án hoặc `luanvan.txt`).

## 7. Việc còn treo

Đợt 1 (slide 1-5) chờ duyệt; đợt 2-6 chưa dựng; câu hỏi hội đồng; logo trường; ô [điền] lý lịch trích ngang trong luận văn.

## 8. Quy tắc chung vẫn áp dụng

Trả lời tiếng Việt; mọi viết tắt giải thích lần đầu; chỉ làm đúng việc được yêu cầu; không động `Reading_note*`, `GopYCuaThay.txt`; không sửa tay file docx/pptx sinh tự động.

## 9. Lịch sử sửa file này

- 18/12/2026: lập file, gộp từ kế hoạch bản 3 mục 1 và nhật ký PPT Lượt 6-10. Đổi so với kế hoạch bản 3: font Arial -> Calibri, màu "nền trắng một màu xanh" -> theme 03 (bìa navy + vạch vàng).
- 18/12/2026: thêm quy tắc chia file theo phần `NN_<tên>.pptx` kèm `_loinoi.md`.
- 18/12/2026: đổi sang cấu trúc `thuyet_trinh/NN_<tên>/` (pptx + pdf + loinoi.md); thêm quy tắc sinh PDF xem thử.
- 18/12/2026: thêm quy tắc chỉ dùng hình của Tân, không đưa tổng quan nghiên cứu, không lặp giữa các phần.
- 18/12/2026: cho dùng lại ảnh Hình 1.1; thêm quy tắc cô đọng, ít slide; phần 00 còn 3 slide.
- 18/12/2026: thêm phần 01 (slide 4-7), mã dựng theo phần, quy tắc chỉ số dưới và không nhắc lại công thức.
- 18/12/2026: bỏ Equation gốc, công thức là chữ có chỉ số dưới thật.
- 18/12/2026: thêm quy tắc soát PDF bằng ảnh.
