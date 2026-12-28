# Kế hoạch và hiện trạng luận văn

**Cập nhật lần cuối: 22/12/2026 12:48** (chi tiết ở mục 7).

**Quy tắc cập nhật (áp dụng từ 30/11/2026, mọi khung):** mỗi lần sửa file này phải (1) sửa dòng "Cập nhật lần cuối"; (2) thêm một dòng mới lên đầu bảng ở mục 7, gồm ngày giờ dạng dd/mm/yyyy HH:MM lấy từ đồng hồ máy, khung nào, đổi gì; (3) không sửa hay xóa dòng cũ của mục 7. Đọc bản trên đĩa trước khi sửa vì nhiều khung cùng dùng.

File duy nhất ghi kế hoạch chung của luận văn (gộp 29/11/2026 từ dàn ý, tiến độ và kế hoạch góp ý cũ). Việc của từng chương ghi ở `Documents/Thesis/draft/<thư mục>/<tên>.md`. Quy tắc viết ở `Tracking/CLAUDE.md`. Phản biện giả định: `Documents/Shared/phanbien/PhanBien_LuanVan.md`.

## 1. Cấu trúc thư mục

```
Documents/Thesis/
  luanvan.txt / .docx / .pdf   bản duy nhất của cả luận văn (sinh ra, không sửa tay)
  figures/                     hình và csv của luận văn
  draft/
    others/                    bìa, tóm tắt, danh mục, công trình, tài liệu, phụ lục, lý lịch
    ch1/ ch2/ ch3/ ch4/ ch6/   mỗi thư mục đúng bốn file: <tên>.md .txt .docx .pdf
    ch5/                       ch5.* (mở đầu và 5.3) cùng hai thư mục con ch5_1/ và ch5_2/ cùng cấu trúc
```

Dựng: `C:/Users/ADMIN/anaconda3/python.exe -I -X utf8 tools/build_thesis.py` (chỉ ghép `luanvan.txt`); thêm `--docs` để xuất Word, PDF từng thư mục và cả luận văn (cần Word, vài phút); `--only ch1,luanvan` để xuất một phần. Số tài liệu trong nguồn là số nháp (khối `refs` của `others.txt`), script đánh lại theo thứ tự trích.

## 2. Hiện trạng (cập nhật 02/12/2026 00:12)

- Bản sáu chương đầy đủ; bản cả quyển `luanvan.docx/.pdf` dựng 29/11 14:07, khoảng 96 trang, Word 0 vấn đề.
- Đã làm theo góp ý: tên đề tài mới và họ Trầm; bỏ mục độ bền vững và hình rối; Chương 5 chỉ còn Golf và PIL chạy chờ từng bước; phản biện B1, B2, B3, B6, B9, B16 đã sửa chữ.
- Chương 1 viết lại gọn tối 29/11 theo góp ý "ngôn ngữ dài dòng": 8 trang (cũ 10), đóng góp đứng trước cấu trúc luận văn. Mới có ở `draft/ch1/`, CHƯA ghép vào `luanvan.docx/.pdf`.
- Tóm tắt và Chương 2-6 chưa rút gọn theo góp ý trên.
- Đã commit hiện trạng 02/12/2026 trên PC (chưa push), gồm Chương 1 mới, mục 5.2 bản chạy như ECU, mã và kết quả PIL, nhật ký các khung, bảng nháp K3.

## 3. Góp ý buổi báo cáo 28/11 và việc còn mở

| Gói | Góp ý | Trạng thái | Nơi ghi chi tiết | Vào luận văn |
|---|---|---|---|---|
| 11/12/2026 11:11 | THESIS (laptop) | Lề theo BIỂU MẪU 4 (trái 3, phải 1.5, trên dưới 2 cm); đầu đoạn văn thụt 1 cm (thầy yêu cầu); dời Hình 3.3, 4.4, 4.5 cho bớt khoảng trống. `viet/luanvan` 116 trang, 0 vấn đề, 0 chú thích tách; dựng lại sáu bản mix lẻ. Chưa commit. |
| 11/12/2026 10:58 | THESIS (laptop) | Phần lý lịch làm theo BIỂU MẪU 4 ("PHẦN LÝ LỊCH TRÍCH NGANG" lề trái, ngày sinh và nơi sinh một dòng, hai đề mục quá trình). `viet/luanvan` 117 trang, 0 vấn đề. Lề đo từ ảnh `luanvan_mau.pptx`: trên, dưới khoảng 3 cm, trái cộng phải khoảng 5.5 cm; CHƯA đổi, chờ người dùng. Chưa commit. |
| 11/12/2026 10:52 | THESIS (laptop) | Theo BIỂU MẪU 4: bìa và trang 1 đúng cỡ chữ (chưa có trang công trình hoàn thành và tờ nhiệm vụ); căn đều hai bên cho gạch đầu dòng, tài liệu tham khảo, chú thích bảng (chỉ chú thích hình căn giữa); gạch đầu dòng trong chương giãn 1.5 (trước 1.1). `viet/luanvan` 117 trang, Word 0 vấn đề, 0 chú thích tách. Chưa commit. |
| 11/12/2026 10:14 | THESIS (laptop) | Bản Việt: thay hết "một vết" (ch3, ch5, ch6, tờ nhiệm vụ trong `others.txt`) bằng "mô hình xe đạp" hoặc "thân xe"; sửa mục lục dòng Chương 5 bị đẩy dấu chấm và số trang xuống hàng riêng (`txt2docx.py`: kiểu TOC1 có lề phải 2 cm, "VI ĐIỀU KHIỂN" giữ liền). `viet/luanvan` 116 trang, Word 0 vấn đề. Chưa commit. |
| 06/12/2026 19:50 | THESIS (laptop) | Sửa Tóm tắt và Abstract theo `Documents/Thesis/GopYCuaThay.txt` (tra bản đồ thay "đổi", bỏ "người lái nhận trợ lực", nêu mục đích nhánh PID, "Map thuần", "mô hình xe đạp", "tuy nhiên độ ồn", gộp câu 8 và 9 kèm số 15.1 µs, 0.025-0.029 g); bỏ trang "Công trình được hoàn thành tại" khỏi `others.txt`; thêm thư mục `draft/abstract/` (txt đánh số câu, md dàn ý, docx, pdf; bản duyệt, nguồn vẫn là `others.txt`). `luanvan` 112 trang, Word 0 vấn đề, 0 chú thích tách. Chưa commit. |
| K1 | Vi điều khiển chưa chạy thời gian thực, đo thời gian trên chip | chip chạy phần điều khiển của ECU theo thời gian thực, đo xong 01/12; 02/12 người dùng chốt giữ 5.2, làm gọn khoảng 5 trang và sửa sáu điểm tự phản biện (VERIFY_P2 Lượt 65), hạn tối 03/12; chưa sửa; bỏ 5.2 chỉ khi không kịp (xét 04/12) | `PIL/docs/KeHoach_PIL.md` mục 11, `draft/ch5/ch5_2/ch5_2.md` | 5.2 |
| K2 | Phương pháp đánh giá, chênh lệch có ý nghĩa không | đã chốt phần chính 29/11; khung ROBUST đang làm (người dùng báo 02/12) | `Documents/Shared/kehoach/KeHoach_DoNhay_K2K3.md` | thay mục 4.3 |
| K3 | Độ nhạy theo thông số xe, khoảng có nguồn | kế hoạch chạy K3-0 đến K3-8 thêm 01/12 (mục 6 của file chi tiết); đề xuất PC và năm seed, chờ người dùng chốt; chưa tìm nguồn, chưa chạy | như trên | mục mới trước kết luận Chương 4 |
| K4 | Repo chia sẻ cho thầy | chưa làm: repo mới sinh bằng script từ danh sách file; không đưa `References/` (bộ JKK không giấy phép, PDF có bản quyền) và `Tracking/` | đây | Phụ lục B (đường dẫn, nếu muốn) |
| K5 | Chương 1 và các loại EPS | viết lại gọn 29/11, chờ người dùng đọc | `draft/ch1/ch1.md` | chưa ghép bản mới |

Các khung nộp bản lẻ viết đúng định dạng `ch*.txt`; khung THESIS ghép vào thư mục chương tương ứng.

## 4. Lịch

- 02/12: K2 nộp; 03/12: K3 (trưa), K1 (tối) nộp.
- 04/12: quyết định 5.2, ghép, viết lại Tóm tắt và Abstract, rà soát cuối, gửi thầy kèm repo (K4).
- 05-11/12 sửa theo thầy; 11/12 nộp quyển; 14/12 hạn cuối.

## 5. Việc người dùng

Đọc Chương 1 bản mới (`draft/ch1/ch1.pdf`); các ô `[điền]` (xem `draft/others/others.md`); đơn đổi tên đề tài phải khớp tên mới; cho biết có đổi đề mục Chương 5, 6 theo mục lục duyệt 26/11 không.

## 6. Mục lục duyệt ngày 26/11 (tham chiếu)

C1 Tổng quan; C2 Cơ sở lý thuyết; C3 Mô hình hóa hệ thống và đề xuất MapPID; C4 Mô phỏng và đánh giá; C5 Thực nghiệm kiểm chứng (5.1.1 Dữ liệu thử nghiệm, 5.1.2 Phương pháp kiểm chứng, 5.1.3 Kết quả Golf, 5.1.5 Nhận xét; 5.2.1 Cấu hình thử nghiệm, 5.2.2 Vòng hở và thời gian tính, 5.2.3 Vòng kín, 5.2.4 Nhận xét; 5.3); C6 Kết luận và hướng phát triển (6.2 Hạn chế của đề tài). Đề mục Chương 5, 6 hiện tại còn khác danh sách này; Chương 1 đã đổi theo ý người dùng ngày 29/11.

## 7. Nhật ký cập nhật (mới nhất ở trên)

| Ngày giờ | Khung | Thay đổi |
|---|---|---|
| 22/12/2026 12:48 | MAIL | Thầy phản biện nhắc: bài chỉ là đề án, gửi là luận văn thạc sĩ thì bị chấm theo kiểu luận văn nên điểm thấp. Bản Việt đổi "luận văn thạc sĩ" thành "đề án tốt nghiệp" (đúng tên ở BIỂU MẪU 4, 5 của trường): bìa, phụ bìa, tờ Nhiệm vụ, Tóm tắt, Lời cam đoan, mục lục và mọi chỗ "luận văn" trong ch1-ch6, others (129 chỗ; "thesis" trong Abstract, Acknowledgements, Declaration thành "project"). Tên file, thư mục, script giữ nguyên. Dựng lại còn 117 trang. Bản gửi thầy: `Desktop\Gui_PhanBien\DeAn_TotNghiep_TramMinhTan.pdf` (ngoài repo). Bản trên đĩa còn ngày sinh và địa chỉ ở lý lịch, chưa commit. Bản eng chưa đổi theo. |
| 22/12/2026 12:33 | MAIL | Sửa lỗi bản Việt theo rà soát trước khi gửi thầy phản biện (người dùng bảo sửa hết lỗi nên sửa, bỏ qua lỗi nhỏ): Bảng 4.7 (chấm theo chỉ tiêu 1.7) dời ra cuối mục 4.7 nên thứ tự bảng là 4.5, 4.6, 4.7, 4.8; "đối chiếu" mô hình với dữ liệu xe thật đổi thành "thử nghiệm" ở ch1 (1.6.2, 1.7, 1.8, 1.9), ch4 (4.1, hết 4.8), ch6, Tóm tắt, Nhiệm vụ, Phụ lục B (góp ý thầy 12/11; giữ "đối chiếu" nghĩa là so với ở ch3, ch4); Danh mục ký hiệu thêm l_f, l_r, F_z, e_c, t_p, t_0, e_eff, tau_m, Delta, sigma, T_u; Danh mục công trình ghi bài JSTT "in review" (QuyTac_LuanVan.md mục 3 thêm quy ước này). Dựng lại luanvan 118 trang. Bản trên đĩa còn ngày sinh và địa chỉ ở lý lịch (để gửi thầy), chưa commit; trước khi commit phải trả hai dòng đó về bản sạch. |
| 11/12/2026 15:42 | THESIS | Chỉ tiêu đánh giá (góp ý thầy 11/12): 1.7 đổi tên "Phương pháp nghiên cứu và chỉ tiêu đánh giá", đạt khi $|\varepsilon_w| \le$ 10 % theo JND [26]; Chương 4 bỏ giải thích JND lặp, thêm Bảng 4.7 chấm đạt/không đạt; 6.1, 6.2 sửa theo; gộp Hình 2.3 vệt lốp (bánh xe + cánh tay đòn), caster thành Hình 2.4 ở 2.3.4; bỏ "Hình vẽ bằng MATLAB" ở mọi chú thích. viet/luanvan 118 trang, 0 vấn đề. |
| 11/12/2026 14:58 | THESIS | Góp ý thầy 11/12 (trừ ý đầu bài, bàn sau): "vệt khí nén" -> "vệt lốp" (16 chỗ); Hình caster lên đầu 2.3.3 (nay Hình 2.3), hình cánh tay đòn thành Hình 2.4 ở cuối 2.3.4; bỏ Hình 2.5 và đoạn giải thích nó; 1.7 thêm cách chạy MATLAB R2023a/Simulink và nguồn dữ liệu JKK (Golf VII); tên Chương 4 "MÔ PHỎNG VÀ ĐÁNH GIÁ"; tên Chương 5 "THỬ NGHIỆM VỚI DỮ LIỆU ĐO VÀ CÀI ĐẶT TRÊN VI ĐIỀU KHIỂN". viet/luanvan 116 trang, 0 vấn đề. |
| 11/12/2026 11:28 | THESIS | Rà soát trích dẫn bản Việt: bỏ nguồn thừa, thêm nguồn thiếu, sửa câu gán nguồn sai; luanvan 116 trang, 32 tài liệu. Bản eng chưa sửa theo. |
| 10/12/2026 16:31 | THESIS (PC) | Bản tiếng Việt sửa theo góp ý duyệt: bớt khẳng định ở chỗ một seed (4.5 xung 87 s, trễ 10 ms ở 4.8, 5.2.4, 5.3, 6.1, 6.2), 3.5.2 "khoảng một nửa trở lên", 6.1 ý bốn tách hai đoạn và ghi "theo $E_{RMS}$ khi $T_f=0$", 6.2 giới hạn 1 tách đoạn ma sát, 4.9 và 5.3 chẻ câu chấm phẩy, Tóm tắt rút còn 356 âm tiết. `viet/luanvan` 119 trang, Word 0 vấn đề. Chưa commit. |
| 10/12/2026 16:15 | THESIS (PC) | Bản tiếng Việt sửa theo `KeHoach_SuaLuanVan_viet.md` mục 2 (số R1-R6, Friction, Hold): Tóm tắt, 1.8, 3.1.2, 3.2.3, 3.5.2, 3.5.3, 4.2.3, 4.2.5, 4.4-4.9 (4.8 đổi tên, thêm Bảng 4.8, 4.9), 5.1.3-5.3, 6.1-6.3, danh mục ký hiệu ($c$, $k_a$, $K_{us}$); V1-V5 theo phương án "Đề xuất". `viet/luanvan` 118 trang, Word 0 vấn đề. Chưa sửa phụ lục (chờ Q3), chưa đụng bản Anh. Chưa commit. |
| 10/12/2026 01:48 | THESIS (PC) | Bản tiếng Anh: b3 `_mix` cho ch4, ch5, ch6 (kiểm số và nguồn, humanizer, chèn hình, hình ch5 vẽ lại nhãn Anh), dịch Phụ lục A, B vào `eng/draft/others/others.txt` (phần PIL của Phụ lục B theo mã chạy như ECU hiện hành); `eng/luanvan_eng` 109 trang, Word 0 vấn đề, sáu chương đều `_mix`. Chưa commit. |
| 05/12/2026 09:37 | THESIS (laptop) | Theo thầy: giãn dòng 1.5 (`txt2docx.py --thesis`), chú thích hình, bảng không bị tách và không vắt trang (keep-together); dời Bảng 1.1, 4.2, 4.4, Hình 3.1, 4.4, 4.5, 5.3, 5.5 để bớt khoảng trống. `luanvan` 113 trang, Word 0 vấn đề, kiểm trong Word: 0 chú thích bị tách. Quy tắc ghi vào `Tracking/CLAUDE.md`. Chưa commit. |
| 05/12/2026 09:20 | THESIS (laptop) | K3 ghép bản ngắn: mục 4.8 "Độ nhạy theo thông số xe" trong `ch4_mix.txt` (chở đầy, $t_0$, $e_c$ ±25, ±50 %; Bảng 4.7; số tính từ `Result/Compare/Robust_v2/<biến thể>/*_metrics_*.csv`, không cần tín hiệu thô), kết luận chương thành 4.9; sửa câu trỏ ở ch1 (1.9), ch3, ch4 (4.3, 4.7), ch6 (6.1, 6.2 thứ ba, thứ tư). Dựng lại `luanvan` (101 trang, Word 0 vấn đề) và bốn bản mix lẻ. Chưa commit. |
| 04/12/2026 21:56 | ROBUST | K3 mở rộng đang chạy: R0, R1 đạt (xe danh định chạy lại lệch 0), đã khởi 120 lượt quét t_0, e_c; sửa quy tắc đọc biên (chỉ 8 cửa sổ giữ cua đường khô ≤ 0.25 g) trước khi đọc kết quả quét. |
| 04/12/2026 21:36 | ROBUST | K3 mở rộng: lên kế hoạch quét trail lốp t_0 và trail caster e_c ở ±25, ±50 % (8 biến thể × 3 bộ × 5 seed), tải giữ biến thể chở 5 người đã chạy; kế hoạch ở `KeHoach_DoNhay_K2K3.md` mục 5.10 và 7. Chưa chạy. |
| 02/12/2026 23:20 | COMMON | Chương 1 viết lại theo ý người dùng: thêm dẫn nhập dưới 1.1, nối câu liền mạch (9 trang); dựng lại `ch1.docx/.pdf`; chưa ghép cả quyển, chưa commit. |
| 02/12/2026 23:03 | ROBUST | K2 xong: bản lẻ `Result/Compare/Robust_v2/banle/K2_phuongphap.txt` (mục 4.3 mới: hai trục bám và ồn, quy tắc năm seed, mốc JND [26] và mốc 0.2/0.3 N·m [7], [2]; phần thêm cho 4.7 với Bảng 4.7, Hình 4.6) và `banle/K2_cau_de_xuat.txt`; số ở `Result/Compare/MetricSens/`. MapPID và PID chênh dưới 0.062 điểm % ở cửa sổ giữ (khoảng 1/190 ngưỡng); Map lệch vượt hoặc trong dải ngưỡng ở ba cửa sổ. Ghép K2 làm số bảng, hình của K3 dời +1. Chờ khung THESIS ghép. |
| 02/12/2026 01:42 | ROBUST | K3-7 xong: bản lẻ mục 4.8 ở `Result/Compare/Robust_v2/banle/K3_donhay.txt` (chở đầy năm người; thứ tự so sánh ba bộ giữ nguyên; Map lệch giữ cua tới 83.64 %; PID, MapPID tăng sai số chủ yếu khi chạm $T_{a,max}$ danh định), câu đề xuất cho 1.6.2, 6.1, 6.2 ở `banle/K3_cau_de_xuat.txt`. Chờ khung THESIS ghép; nguồn EU 1230/2012 chờ người dùng kiểm. |
| 02/12/2026 01:40 | ROBUST | K3-5, K3-6 xong: chạy đủ 5 seed, R1-R3 đạt; bảng tổng hợp và hình ở `Result/Compare/Robust_v2/`. Đang viết bản lẻ (K3-7). |
| 02/12/2026 00:39 | ROBUST | K3-4 đạt (R1 trùng `Cases_ssw`, lệch 0); K3-5 đang chạy seed 99995-99998 trên PC. |
| 02/12/2026 00:19 | ROBUST | K3-3, K3-4: mã `robust2_*.m`, R0 đạt; đang chạy seed 99999 để kiểm R1. |
| 02/12/2026 00:14 | ROBUST | K3-2: người dùng duyệt bảng giá trị K3; chỉ chạy `load_full` (chở 5 người); bỏ áp suất lốp, ma sát cột lái, tổ hợp xấu, ghi là giới hạn. |
| 02/12/2026 00:12 | COMMON | K1: người dùng chốt phương án B cho mục 5.2; cập nhật mục 2 và dòng K1; commit hiện trạng. |
| 02/12/2026 00:10 | COMMON | K2: ghi khung ROBUST đang làm (người dùng báo). |
| 02/12/2026 00:10 | ROBUST | K3-1: tìm nguồn bảng 3.2, bản nháp `Result/Compare/Robust_v2/Robust2_ranges.csv`; ma sát cột lái không có nguồn (bỏ, ghi giới hạn); chờ người dùng quyết vị trí tải, áp suất lốp và duyệt (K3-2). |
| 02/12/2026 00:06 | ROBUST | K3-0: người dùng chốt máy chạy PC (TEMP, bộ đệm ổ D) và đủ 5 seed 99995-99999 cho mọi biến thể (mục 5.6, 5.8 của `KeHoach_DoNhay_K2K3.md`). |
| 01/12/2026 10:36 | COMMON | K3: thêm kế hoạch chạy (mục 6 của `KeHoach_DoNhay_K2K3.md`), cập nhật dòng K3 ở mục 3. |
| 30/11/2026 22:34 | COMMON | Đặt quy tắc ghi ngày giờ và mở bảng này; cập nhật mục 2 (Chương 1 viết lại, chưa ghép, chưa commit), trạng thái K1, K2, K3, K5 ở mục 3 theo nhật ký các khung ngày 29/11, thêm việc đọc Chương 1 ở mục 5. |
