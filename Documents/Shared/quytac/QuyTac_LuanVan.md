# Quy tắc viết đề án (bản tiếng Việt `viet/` và bản tiếng Anh `eng/`)

Lập 10/12/2026 theo yêu cầu người dùng: gộp quy tắc đề án từ `Tracking/CLAUDE.md` (mục QUY TẮC ĐỀ ÁN, gộp 29/11/2026), phần BÀN GIAO của `historychat_overall.md` và `historychat_thesis.md`, và các ghi nhớ về bản tiếng Anh. Mẫu: `References/luanvan_mau.pptx`. Đây là NƠI DUY NHẤT ghi quy tắc đề án; các file khác chỉ trỏ tới đây. Kế hoạch chung: `Documents/Shared/kehoach/KeHoach_LuanVan.md`; phản biện: `Documents/Shared/phanbien/PhanBien_LuanVan.md`; văn tiếng Anh: `Documents/Shared/kehoach/KeHoach_SkillVanPhong.md`.

---

# PHẦN I. CHUNG CHO CẢ HAI NGÔN NGỮ

## 1. Hai bản ngôn ngữ và dựng

- **Tên gọi (người dùng chốt 24/12/2026):** đây là "đề án tốt nghiệp", gọn là "đề án"; không viết "luận văn". Tên file cũ (`luanvan.*`, `QuyTac_LuanVan.md`...) giữ nguyên vì mã dựng trỏ tới.
- `Documents/Thesis/viet/` (draft/ và luanvan.*) và `Documents/Thesis/eng/` (cùng cây thư mục). Hình nằm ngay trong thư mục chương đang dùng (ch5_1, ch5_2 dùng hình ở ch5/).
- Lời cảm ơn, Tóm tắt/Abstract và Lời cam đoan có CẢ HAI ngôn ngữ. Trong `eng/draft/`: cảm ơn và cam đoan ở `0_phan_mo_dau/`, tóm tắt ở `abstract/`.
- Nguồn: `Documents/Thesis/<viet|eng>/draft/<others|ch1..ch6|ch5/ch5_1|ch5/ch5_2>/<tên>.txt`. Mỗi thư mục đúng các file `<tên>.md` (kế hoạch và việc còn lại của phần đó), `.txt`, `.docx`, `.pdf`; không tạo bản tạm kiểu `_v2`, `_old`.
- Dựng: `tools/build_thesis.py --lang viet|eng` (`--docs` xuất Word, PDF; `--only ch1,luanvan`). Bản eng ra `eng/luanvan_eng.*`; chương lấy `_mix`, thiếu thì `_gemini`, rồi `_claude`; ba phần hai ngôn ngữ được ghép vào `eng/draft/others/others.txt` bằng dòng `@@INCLUDE`, không chép chữ.
- Không sửa tay `luanvan.docx` (sinh từ draft). Khi người dùng bảo viết lại một phần và xuất Word, PDF thì chỉ làm bản của phần đó, không đổi phần khác.
- Cú pháp nguồn: mỗi đoạn MỘT dòng; công thức trong câu `$latex$`; phương trình hai dòng `(c.n)  ascii` và `[ latex ]`; hình `[Hình c.n: chú thích | đường dẫn@cm]` (eng: `[Figure n: ...]`); bảng `|` kèm `@@W`, `@@L13 - `; `@@SECTION`, `@@H`, `@@R`, `@@SP`. Đầu `tools/txt2docx.py` mô tả đủ. Script có LaTeX hay gạch ngược viết bằng công cụ Write, không heredoc.

## 2. Thứ tự và định dạng

- Thứ tự: bìa, trang xác nhận, nhiệm vụ (không số trang); lời cảm ơn, tóm tắt, abstract, cam đoan, mục lục, danh mục hình, bảng, viết tắt, ký hiệu (số La Mã); các chương; danh mục công trình; tài liệu tham khảo; phụ lục; lý lịch.
- A4, lề theo BIỂU MẪU 4: trái 3 cm, phải 1.5 cm, trên và dưới 2 cm; đầu mỗi đoạn văn thụt 1 cm (thầy yêu cầu 11/12/2026; câu viết tiếp sau phương trình không thụt); Times 13, giãn dòng 1.5 (thầy yêu cầu 05/12/2026); tiêu đề chương hoa đậm giữa trang mới; phương trình đánh số (chương.số); chú thích hình dưới, bảng trên; mục tới cấp 3.
- Bìa và trang 1 (phụ bìa) theo BIỂU MẪU 4 (`Documents/BIỂU MẪU 4_...doc`): cùng nội dung, có khung; ĐHQG 12, TRƯỜNG 13 đậm, họ tên 16 đậm, tên đề tài 20 đậm, chuyên ngành và mã ngành 16, ĐỀ ÁN TỐT NGHIỆP 20 đậm, địa danh và tháng 13. Chưa in trang "Công trình được hoàn thành tại" và tờ nhiệm vụ (người dùng chốt 11/12/2026).
- Văn xuôi, gạch đầu dòng, tài liệu tham khảo và chú thích BẢNG căn đều hai bên; chỉ chú thích HÌNH căn giữa (người dùng chốt 11/12/2026).
- KHÔNG chú thích nào bị tách khỏi hình hay bảng của nó hoặc vắt qua hai trang (thầy yêu cầu 05/12/2026; `txt2docx.py` đã đặt keep-with-next và keep-together). Hình hoặc bảng bị đẩy sang trang sau để lại khoảng trống lớn thì dời vị trí trong nguồn, vẫn sau lần nhắc đầu tiên, không chen giữa câu dẫn và phương trình.
- Số hình, bảng liên tục theo chương; mọi hình, bảng được nhắc trước khi xuất hiện.
- Đề mục là cụm danh từ nói thẳng đối tượng, không câu hỏi, không "đặt vấn đề".
- Trang đầu: Tóm tắt và Abstract mỗi bên MỘT đoạn khoảng 150-250 từ, không công thức, ký hiệu, trích dẫn, phần trăm (bội số được); không dòng từ khóa. Không bịa dữ liệu cá nhân hay hành chính: để ô `[điền]`.
- Chương 1: thực tiễn, tổng quan theo từng hướng (kết bằng hạn chế), khoảng trống, mục tiêu, đối tượng và phạm vi, phương pháp, rồi ĐÓNG GÓP ngay trước CẤU TRÚC ĐỀ ÁN.

## 3. Tài liệu tham khảo (IEEE)

Số trong nguồn là số nháp (khối `refs` trong `others.txt`); script đánh lại theo thứ tự trích. Không ghi [n] ở phần đầu và phụ lục. Chỉ ghi điều nguồn nói. Công trình chưa công bố ghi "not yet published"; công trình đã nộp tạp chí và đang phản biện ghi "in review" (người dùng chốt 22/12/2026). Tên file trong `References/` là tiêu đề bài; mở file lạ trước khi nói không có nguồn.

## 4. Nội dung

- Mọi số lấy từ file kết quả. Công thức và con số từ tài liệu phải kiểm tại bản gốc ở `References/` (nêu phương trình, trang, điểm khác gốc).
- Lập luận của đề án viết rõ là của đề án. Không nói quá điều dữ liệu hỗ trợ (một xe mô phỏng). "Xác thực" là so với số đo xe thật, "kiểm chứng" là phương trình được giải đúng.
- Không nhắc "bài báo" ngoài danh mục công trình và cam đoan. Không dùng lý lẽ "trước hay sau khi thấy kết quả".
- Người dùng thích bài gọn: bỏ hình và phép phụ không mang ý nghĩa. Gọn là bỏ ý lặp, KHÔNG chẻ câu vụn.

## 5. Văn phong

Tự nhiên, câu đủ ý có từ nối, không câu dẫn rỗng; thuật ngữ và viết tắt giải thích ngay lần đầu; số thập phân dùng dấu chấm; một tên cho một khái niệm (động cơ, kịch bản, mô-men lái mục tiêu, sớm – trễ pha). Mở chương bằng dẫn nhập.

## 6. Kiểm chéo trước khi giao

Sau khi sửa: mọi mục, hình, bảng, phương trình, tài liệu có đích; Word không báo vấn đề; đã xem ảnh các trang có hình và bảng.

---

# PHẦN II. RIÊNG BẢN TIẾNG ANH

## 7. Viết lại, KHÔNG dịch từng câu (người dùng chốt 09/12, nhắc lại 10/12/2026)

Áp dụng mọi chương và cả Abstract. Chỉ lời cảm ơn và lời cam đoan giữ khớp từng câu hai bản.

- Đọc `viet/draft/chN/chN_mix.txt` và `chN.md` để lấy NỘI DUNG, số liệu, trích dẫn, phương trình. Đặt nguồn Việt sang một bên, rồi tự tổ chức đoạn tiếng Anh theo ý của từng mục: gộp, tách, đổi thứ tự câu, bỏ câu lặp. Số đoạn và số câu KHÔNG cần bằng bản Việt (nếu bằng gần hết là dấu hiệu đang dịch bám).
- Không gắn nhãn ‹n›. Giữ số đề mục, phương trình, bảng, số liệu và tài liệu trích để dẫn chéo không gãy.
- Việc dịch bám câu từng xảy ra ở ch1, ch2 (10/12): b1 giữ khung bản Việt, Gemini giữ khung đó, b3 chỉ thay cụm tối thiểu.

## 8. Flow ba bước

| Bước | Ai | Việc |
|---|---|---|
| b1 `_claude` | Claude | viết bản nền theo mục 7; KHÔNG chèn hình |
| b2 `_gemini` | Gemini | viết lại cho văn phong hay, chi tiết hơn |
| b3 `_mix` | Claude | kiểm nguồn, sửa chỗ nói quá hoặc sai nguồn, humanizer, tái cấu trúc đoạn nếu bản nền còn lộ khung dịch, chèn hình; nền của `_mix` là bản Gemini |

- Phần mở đầu (cảm ơn, cam đoan) chỉ cần `_claude`, không qua ba bước.
- b1 không dòng `[Figure ...]`, không câu dẫn "Figure n.n"; ghi các hình cần chèn vào `chN.md`. Hình chèn ở b3, sau lần nhắc đầu tiên, theo quy tắc bố cục mục 2.
- b3 không sửa `_claude`, `_gemini`. Giữ câu chữ hay của Gemini; chỉ sửa nội dung khi nói quá hoặc sai nguồn, kèm bảng các chỗ sửa trong `chN.md`.
- Phân vai khung: OVERALL viết `_claude` và (khi được giao) `_mix`; THESIS làm `_mix` sau khi Gemini xong; trước khi ghi vào `eng/` kiểm giờ sửa file và lượt mới nhất của khung kia.

## 9. Quy trình một chương

Đọc `viet/.../chN_mix.txt` và `chN.md` -> kiểm claim, số trang, số phương trình tại `References/` (hoặc `Result/`) -> hình có chữ Việt thì sinh bản tiếng Anh -> viết `eng/draft/chN/chN_claude.txt` (CRLF) -> quét từ cấm, `tools/check_repeat.py` -> xuất docx, pdf (`txt2docx.py <txt> <docx> --thesis` rồi `docx2pdf_word.py`) -> viết `chN.md` (kể cả chỗ cố ý khác bản Việt) -> ghi nhật ký. Python: `C:/Users/Admin/anaconda3/python.exe -I -X utf8`.

## 10. Văn tiếng Anh

- Không dùng: we, our, us, here, now, just, very, quite, whereas, rather than, boost, serves as, Consequently; không gạch dài. Gạch ngang trong thuật ngữ vẫn giữ (lead–lag, tire–road).
- Ít mệnh đề phân từ; bị động chỉ khi có chủ ý; không nói quá điều dữ liệu hỗ trợ.
- Thuật ngữ một tên: torsion-bar torque, assist torque, assist map, lead–lag compensator, target steering torque, tire–road friction, over-assist, scenario, HIL.
- Humanizer (`humanizer:humanizer`) chạy ở b3 và khi được bảo, với ngoại lệ: giữ gạch nối trong thuật ngữ, giữ nhãn đậm của danh sách, giữ bị động có chủ ý. Chạy `tools/check_repeat.py` rồi tự đọc từng cặp được báo.
- Lấy từ bản gốc Việt rồi so nguồn: nếu bản Việt sai (ví dụ "ánh xạ một-một" của bản đồ trợ lực có vùng chết), ghi vào `chN.md` và hỏi người dùng có sửa bản Việt không.

## 11. Lệnh và việc làm

- Cả quyển: `... tools/build_thesis.py --lang eng --docs --only others,luanvan` (cần Word).
- Chỉ làm khi được bảo; chỉ commit, push khi được bảo, ghi nhật ký trước (`bash tools/sync_repo.sh "..."`).
- `eng/` chưa vào git: sao lưu ra Desktop trước khi xóa hàng loạt. Không ghi `Reading_note*`, `GopYCuaThay.txt` (file của người dùng).
