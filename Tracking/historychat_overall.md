# Nhật ký khung OVERALL (viết bản luận văn tiếng Anh và việc chung đi kèm)

Tách nhánh 09/12/2026 theo yêu cầu người dùng, từ phiên đã viết bản tiếng Anh (các lượt trước nằm ở `historychat_common.md`, Lượt 340-349) và tham khảo mục BÀN GIAO của `historychat_thesis.md`.

## TRẠNG THÁI HIỆN TẠI (09/12/2026, sau Lượt 4)

### BÀN GIAO CHO KHUNG CHAT MỚI (đọc phần này trước)

**Vai trò:** khung OVERALL, viết bản tiếng Anh của luận văn thạc sĩ (HCMUT; học viên Trầm Minh Tân, họ TRẦM, tiếng Anh "Tram"; GVHD TS. Phùng Thanh Huy). Đề tài: bù trợ lực cho C-EPS khi mặt đường thay đổi, ba bộ Map, PID, MapPID (không còn RL). Theo nhật ký THESIS: hạn nộp 11/12, hạn cứng 14/12/2026. Trả lời người dùng bằng tiếng Việt.

**`Documents/Thesis/eng/` (làm lại từ đầu từ Lượt 3):** mới có `draft/0_phan_mo_dau/phan_mo_dau_claude.*` (Acknowledgements, Declaration; chỉ tiếng Anh, khớp từng câu với `viet`) và `draft/abstract/abstract_claude.*` (chỉ tiếng Anh, 250 từ). Mọi phần khác chưa có, kể cả `others.txt` nên chưa dựng được `luanvan_eng`. Không dựa vào trạng thái cũ ở Lượt 1-2. Phần tiếp theo chờ người dùng giao.

**Cách viết (người dùng chốt 09/12, sau khi ngắt lúc tôi định dịch từng câu):** KHÔNG dịch bám câu. Đọc nguồn `viet/draft/chN/chN_mix.txt` để lấy nội dung, số, trích dẫn, rồi viết lại thành văn tiếng Anh tự nhiên (được gộp, tách, đổi thứ tự trong đoạn). Không gắn nhãn ‹n›. Chỉ lời cảm ơn và lời cam đoan giữ hai bản khớp nhau. Giữ số đề mục, phương trình, hình, bảng để dẫn chéo không gãy.

**Quy trình một chương:** đọc `viet/.../chN_mix.txt` và `chN.md` -> kiểm claim, số trang, số phương trình tại `References/` (hoặc `Result/`) -> hình có chữ Việt thì sinh bản tiếng Anh -> viết `eng/draft/chN/chN_claude.txt` (CRLF) -> quét từ cấm, `tools/check_repeat.py` -> xuất docx, pdf -> dựng lại `luanvan_eng` -> viết `chN.md` (kể cả chỗ cố ý khác bản Việt) -> ghi nhật ký. Người dùng sẽ nhờ Gemini làm `_gemini`, sau đó ghép `_mix` khi được bảo.

**Văn tiếng Anh:** không "we/our/us/here/now/just/very/quite/whereas", không gạch dài; gạch ngang trong thuật ngữ vẫn giữ (lead–lag, tire–road); ít mệnh đề phân từ; không nói quá điều dữ liệu hỗ trợ (một xe mô phỏng). Chạy humanizer CHỈ khi được bảo. Chi tiết: mục quy tắc luận văn và quy tắc văn tiếng Anh trong `Tracking/CLAUDE.md`.

**Lệnh:**
- Python: `C:/Users/Admin/anaconda3/python.exe -I -X utf8`.
- Cả quyển: `... tools/build_thesis.py --lang eng --docs --only others,luanvan` (cần Word).
- Một file lẻ: `... tools/txt2docx.py <txt> <docx> --thesis` rồi `... tools/docx2pdf_word.py <docx> <pdf>`.
- Bản tiếng Anh: chương lấy `_mix`, thiếu thì `_gemini`, rồi `_claude`; dòng `@@INCLUDE` trong `others.txt` cũng lùi như vậy.
- Hình chương 2 tiếng Anh: xem `eng/draft/ch2/ch2.md` (hai script có thêm tùy chọn tiếng Anh).
- Chuỗi có `$` hay gạch ngược: viết script bằng công cụ Write, không nhét vào lệnh shell.

**Quy tắc làm việc:** chỉ làm khi được bảo; câu hỏi thì chỉ trả lời. Chỉ commit, push khi được bảo (ghi nhật ký trước, `bash tools/sync_repo.sh "..."`). Chỉ ghi nhật ký này; nhật ký khung khác chỉ đọc, đầu mỗi lần làm đọc 1 lượt mới nhất của `historychat_thesis.md`. Khung THESIS cũng từng sửa `eng/` (đã ghép `ch1_mix` lúc 00:31 ngày 09/12): trước khi ghi vào `eng/` kiểm giờ sửa file. Không ghi `Reading_note*`, `GopYCuaThay.txt`. Sao lưu ra Desktop trước khi xóa (`eng/` chưa vào git). Sau mỗi 10 lượt thì nén nhật ký.

**Bản sao lưu cũ:** `Desktop/Adaptive-EPS_backup_2026-12-09_eng_truoc_viet_lai/` = `eng/` trước đợt viết lại 09/12; là nơi còn giữ bản tiếng Việt mới của Tóm tắt, cảm ơn, cam đoan (không có trong `viet/`). Chỉ lấy lại khi người dùng bảo.

### VIỆC TREO

1. Làm lại bản tiếng Anh từ đầu (chờ người dùng bảo từng phần).
2. Bản `viet` chưa sửa các chỗ lệch nguồn đã phát hiện; `viet/draft/others/others.txt` còn tóm tắt cũ ("Map thuần (chỉ gồm bản đồ)" là sai) và địa chỉ JTEKT [5] cũ. Bảng chỗ lệch nằm trong `ch1.md`, `ch2.md` đã xóa (bản trong bản sao lưu cũ có thể không đủ). Hỏi người dùng trước khi sửa.
3. Bìa tiếng Anh: tên chuyên ngành, mã ngành; lý lịch: ngày sinh, nơi sinh, địa chỉ, quá trình đào tạo.

## BẢN NÉN

Nén lần cuối: Lượt 0. (Trước khi tách nhánh: `historychat_common.md` Lượt 348 viết `ch1_claude` bản đầu; Lượt 349 ghép `_mix` cho Tóm tắt và phần mở đầu, thêm `@@INCLUDE` và dựng `luanvan_eng`.)

## NHẬT KÝ NGUYÊN VĂN

### Lượt 1 - Viết Chương 2 và viết lại Chương 1, Abstract (09/12/2026)
- Người dùng: "tương tự, viết tiếp chương 2 bản claude"; ngắt khi tôi định dịch từng câu: "không dịch từng câu, viết lại chứ, làm lại cho tất cả, kể cả abstract, chỉ mở đầu và cam đoan là giống nhau thôi, làm lại cả claude cho c1 và abstract, xóa bản mix và gemini đi, tôi làm lại sau".
- Sao lưu `eng/`, xóa `ch1_gemini.*`, `ch1_mix.*`, `abstract_gemini.*`, `abstract_mix.*` (phần mở đầu giữ nguyên).
- Viết lại `ch1_claude`, phần tiếng Anh của `abstract_claude` (250 từ; phần tiếng Việt giữ chữ, bỏ nhãn ‹n›), viết mới `ch2_claude`.
- Hình 2.3, 2.4 tiếng Anh: thêm `--lang eng --out` cho `make_fig_thesis_ch2_eqs_drawio.py` (bản Việt sinh lại giống hệt từng điểm ảnh); thêm `figLang`, `figOut` cho `make_fig_thesis_ch2_trail.m` và file nhãn `make_fig_thesis_ch2_trail_labels_eng.json`.
- `build_thesis.py`: `@@INCLUDE` của bản eng lùi `_mix` -> `_gemini` -> `_claude`.
- Dựng lại: `luanvan_eng` 42 trang, 0 vấn đề, không sót nhãn.

### Lượt 2 - Tạo khung OVERALL và bàn giao (09/12/2026)
- Người dùng: viết file theo dõi riêng, đặt là khung overall, tách từ khung THESIS, kèm prompt để làm tiếp ở khung khác.
- Tạo file này; thêm một dòng về khung OVERALL vào `Tracking/CLAUDE.md`; cập nhật `eng/draft/ch1/ch1.md`, `abstract/abstract.md` cho đúng hiện trạng; lưu ghi nhớ "viết lại, không dịch từng câu". Chưa commit.

### Lượt 3 - Xóa toàn bộ bản tiếng Anh (09/12/2026)
- Người dùng: "xem như hiện tại phần eng chưa có gì, xóa hết trước, khỏi sao lưu".
- Xóa mọi file trong `Documents/Thesis/eng/` (không nằm trong git), giữ khung thư mục; không sao lưu mới. Không đụng `viet/` và `tools/` (các tùy chọn tiếng Anh thêm ở Lượt 1 vẫn còn).
- Trước khi xóa đã kiểm: các câu tiếng Việt mới của Tóm tắt, cảm ơn, cam đoan không có trong `viet/` nhưng có đủ trong bản sao lưu cũ trên Desktop.

### Lượt 4 - Viết lại phần mở đầu và Abstract tiếng Anh (09/12/2026)
- Người dùng: viết lại phần mở đầu bằng tiếng Anh gồm hai phần như tiếng Việt, không có abstract, giống từng câu; Abstract viết mới, đủ ý là được.
- Tạo hai thư mục file ở trên (txt, docx, pdf, md); Word 0 vấn đề, 2 trang và 1 trang. Số trong Abstract đã đối chiếu `ch4_mix`, `ch5_mix`. Không dựng `luanvan_eng`, chưa commit.
