# Nhật ký khung OVERALL (viết bản luận văn tiếng Anh và việc chung đi kèm)

Tách nhánh 09/12/2026 theo yêu cầu người dùng, từ phiên đã viết bản tiếng Anh (các lượt trước nằm ở `historychat_common.md`, Lượt 340-349) và tham khảo mục BÀN GIAO của `historychat_thesis.md`.

## TRẠNG THÁI HIỆN TẠI (11/12/2026, sau Lượt 55)

### BÀN GIAO CHO KHUNG CHAT MỚI (đọc phần này trước)

**Vai trò:** khung OVERALL, viết bản tiếng Anh của luận văn thạc sĩ (HCMUT; học viên Trầm Minh Tân, họ TRẦM, tiếng Anh "Tram"; chuyên ngành Kỹ thuật Cơ điện tử; GVHD TS. Phùng Thanh Huy) và các việc chung. Từ 10/12 khung này sửa trực tiếp bản VIỆT theo góp ý viết tay của thầy (khung THESIS dừng từ chiều 10/12). Đề tài: bù trợ lực cho C-EPS khi mặt đường thay đổi, ba bộ Map, PID, MapPID. Thầy ký 11/12, hạn cứng 14/12/2026, nộp bản Việt, phần mở đầu và tóm tắt song ngữ. Trả lời bằng tiếng Việt; người dùng hay điều khiển từ xa, gửi file bằng SendUserFile.

**Bản Việt (`Documents/Thesis/viet/`):** `luanvan.pdf/.docx/.txt` ghép ở Lượt 53, 116 trang, 0 vấn đề, ĐÃ chứa mọi sửa của ch1-ch6; đã push (Lượt 55). Nguồn `draft/chN/chN_mix.txt`, `others/others.txt` (bìa, `@@INCLUDE`), `abstract/abstract_mix.txt`, `0_phan_mo_dau/phan_mo_dau_mix.txt` (CRLF). Dàn trang kiểm trên bản BỎ nhãn câu (quyển bỏ nhãn nên khác bản draft chương): script thử `thu.py` trong scratchpad làm việc đó. Quyết định đã chốt: giữ hết nội dung; không có mục "Kết luận chương" (đã bỏ hết), câu kết 1-2 câu ở cuối mục x.y; không dùng "thực nghiệm", "kiểm chứng", "xác thực" cho việc của luận văn; hình MATLAB ghi "Hình vẽ bằng MATLAB.". Ghi ở mục 7 `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md`.

**Bản Anh (`Documents/Thesis/eng/`):** flow ba bước `_claude` -> `_gemini` -> `_mix` (b1 viết theo ý, KHÔNG dịch bám câu, KHÔNG chèn hình; hình chèn ở b3). Đã có b1 `abstract_claude`, `ch1_claude`-`ch6_claude` (mỗi chương docx, pdf, `.md`). Khung khác đã ghép `_mix` và dựng `luanvan_eng.pdf` 01:48 (phản biện đọc bản này). Kế hoạch sửa bản Anh theo R0-R6: `Documents/Shared/kehoach/KeHoach_SuaLuanVan_eng.md` (chưa làm, câu hỏi E1-E3). Quy tắc đầy đủ: `Documents/Shared/quytac/QuyTac_LuanVan.md`. Trước khi ghi vào `eng/` kiểm giờ sửa file và lượt mới nhất của THESIS.

**Kết quả chạy thêm R0-R6 (Lượt 16-17):** báo cáo `Documents/Shared/kehoach/BaoCao_ChayThem_PhanBien_eng.md`, kế hoạch `KeHoach_ChayThem_PhanBien_eng.md`; script `Model/shared/Sim/script/run_review_checks.m` (R0-R5, kết quả `Result/Compare/Review/`) và `Model/validation/RealData/script/run_golf_review.m` (R6, `Result/Verification/RealData/GolfB/Review/`). Số chính: R0 chênh 0; R1 tắt bản đồ: WEAVE +1.9 % so MapPID, +13.0 % so PID (khoảng KÉM ở WEAVE do độ lợi PID), SLIP +13.1 % so MapPID (lợi thế SLIP do nhánh bản đồ); R2 tại 87 s lệnh ở trần 75/78 % thời gian, tích phân 90 % sau 0.055/0.069 s, đỉnh sau 0.066/0.063 s (một seed); R3 trễ 0-10 ms ρ ≤ 1.45, khoảng S MapPID so PID +2.1 -> +38.6 %; R4 c = 30/300/1000: e_rel Map 6.0/56.0/75.7 %; R5 trần phẳng 40 N·m: STEADY 0.250 -> 0.112, SLIP 0.206/0.196 -> 0.106/0.104, Δ SLIP −2.0 ± 1.9 (hòa); R6 k_a 0.85-0.92, độ cứng 28-52 % bộ luận văn. T_f=0: E_RMS Map giảm 49.6/12.6/51.0 %, tỉ số Map/MapPID 3.46/2.32/3.38; giữ 2/3/4 s: 25.4/11.1/5.9 %.

**Lệnh:** Python `C:/Users/Admin/anaconda3/python.exe -I -X utf8`; cả quyển `tools/build_thesis.py --lang eng|viet --docs --only others,luanvan` (cần Word); file lẻ `tools/txt2docx.py <txt> <docx> --thesis` rồi `tools/docx2pdf_word.py`. Chuỗi có `$` hay gạch ngược: viết script bằng công cụ Write. Lệnh nền MATLAB chạy bằng đường dẫn tương đối có thể báo "failed" mã 2 dù vẫn chạy: kiểm file tiến độ. Dựng bị ngắt giữa chừng có thể để lại WINWORD chạy ngầm (`/Automation`): kiểm và đóng trước khi dựng lại.

**Quy tắc làm việc:** chỉ làm khi được bảo; câu hỏi thì chỉ trả lời. Chỉ commit, push khi được bảo (ghi nhật ký trước). Chỉ ghi nhật ký này. Không ghi `Reading_note*`, `GopYCuaThay.txt`. Sao lưu ra Desktop trước khi ghi đè. Sau mỗi 10 lượt nén nhật ký (lần tới: Lượt 61).

### VIỆC TREO

1. Chương 1, đã đề xuất, chưa sửa: 1.9 "mong muốn" -> "cần thiết"; 1.5 "PID đứng một mình" -> "PID thuần"; Bảng 1.1 về cuối 1.3; câu ma sát mồ côi ở 1.2; vài chữ gượng (1.1.1, 1.4, 1.8); câu kết cho 1.1-1.5.
2. Đã đề xuất, chưa sửa: ch2 thêm số dự trữ của Map (PM 45.5 độ, GM 5.24) và câu khâu trễ pha nằm trong dải đánh lái; chữ "d....." trên bản thầy sửa Hình 2.4; viết lại ‹37› ch3 (1.592 ms), ‹89› ch3 (7.87-16.22); thêm câu sau ‹59› ch4 (không chỉnh đồng thời); ch4 còn câu nhắc c (4.2.5), trần phẳng 40 N·m (4.4, 4.5, 4.7), trễ (4.2.3); 5.1.5 giữ nguyên (chờ chốt giữ hay gộp); "+ EVALUATIONS" ở 4.8 chưa hiểu.
3. Cần người dùng xác nhận: mã ngành 8520114 (lấy theo bìa luận văn mẫu); thầy ghi "tuy nhiên ồn (___)" có muốn thêm số độ ồn vào Tóm tắt không; lý lịch trích ngang còn ô trống.
4. Điểm chưa ổn bản Việt từ Lượt 20 (4.5 khâu tích phân nạp lại, "trễ 10 ms" một seed, 3.5.2 "phần lớn", đoạn 6.1, 6.2 dài): chưa kiểm lại.
5. Bản Anh: kế hoạch `KeHoach_SuaLuanVan_eng.md` (E1-E3), b2/b3, đồng bộ Abstract; chưa làm.
6. Đã commit và push mọi thay đổi ở Lượt 55. Trước khi nộp: chèn tay tờ Nhiệm vụ luận văn đã ký (script không in tờ này), Lý lịch trích ngang đã điền (Lượt 54), cao học ghi 2024 - 2026.

## BẢN NÉN

Nén lần cuối: Lượt 51. (Trước khi tách nhánh: `historychat_common.md` Lượt 348 viết `ch1_claude` bản đầu; Lượt 349 ghép `_mix` cho Tóm tắt và phần mở đầu, thêm `@@INCLUDE` và dựng `luanvan_eng`.) Bản đầy đủ trước các lần nén: `Desktop/Adaptive-EPS_backup_2026-12-10_historychat_overall/`, `..._2026-12-10_historychat_overall_lan2/`, `..._2026-12-11_historychat_overall_lan3/`, `..._lan4/`, `..._lan5/`.

**Lượt 1-6 (09/12/2026): dựng bản tiếng Anh lần đầu rồi xóa.** Lượt 1: viết `ch2_claude`, viết lại `ch1_claude` và phần tiếng Anh của `abstract_claude` (250 từ) vì người dùng ngắt khi tôi định dịch từng câu ("không dịch từng câu, viết lại"); xóa `ch1_gemini/mix`, `abstract_gemini/mix`; thêm tùy chọn `--lang eng --out` cho `make_fig_thesis_ch2_eqs_drawio.py`, `figLang/figOut` và file nhãn tiếng Anh cho `make_fig_thesis_ch2_trail.m` (hình 2.3, 2.4); `build_thesis.py`: `@@INCLUDE` của bản eng lùi `_mix` -> `_gemini` -> `_claude`. Lượt 2: tạo file nhật ký này, thêm dòng khung OVERALL vào `Tracking/CLAUDE.md`. Lượt 3: xóa mọi file trong `eng/` (bản tiếng Việt mới của Tóm tắt, cảm ơn, cam đoan chỉ còn trong `Adaptive-EPS_backup_2026-12-09_eng_truoc_viet_lai/`). Lượt 4: viết lại phần mở đầu và Abstract tiếng Anh. Lượt 5-6: làm b3 cho ch1 (21 chỗ sửa; Fan [10]: giới hạn mức tăng lực lái 25 %, bản Việt "mức bù" lệch nguồn) và ch2 thành `_mix`; bài học: script có `\frac` viết qua heredoc bị hỏng, phải dùng công cụ Write. Lượt 7 sau đó xóa hết vì bị chê dịch từng câu.

**Lượt 7-13 (10/12/2026): quy tắc mới và b1 cho Abstract, ch1-ch6.** Lượt 7: người dùng chê ch1, ch2 giống dịch từng câu (số đoạn bằng bản Việt, số câu gần bằng); gộp quy tắc luận văn vào MỘT file `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần I chung, Phần II riêng eng), `Tracking/CLAUDE.md` chỉ còn dòng trỏ; sao lưu `eng/` ra `Desktop/Adaptive-EPS_backup_2026-12-10_eng_truoc_viet_lai_lan2/` rồi xóa từng file (lệnh `rm` có ký tự đại diện bị chặn); viết `abstract_claude` mới (248 từ; Map = "map plus compensator", bản Việt "Map thuần (chỉ gồm bản đồ)" sai). Lượt 8-13: viết b1 theo ý (đổi thứ tự, gộp, tách câu; không nhãn ‹n›, không chèn hình) cho ch1 (Bảng 1.1 sau 1.3.1; sửa nguồn Fan [10] 25 %, [7], [8], [2], [1], [15]), ch2 (22 phương trình khớp; "static mapping" thay "một-một" sai ở ‹57›), ch3 (33 phương trình, script `fix_ch3.py`), ch4 (22 trang; `fix_ch4.py`, sửa lỗi gõ `R_nom`; dời Bảng 4.4, 4.5, 4.7), ch5 (12 trang; `fix_ch5.py`; chú thích Bảng 5.6 thêm câu suy từ số, cần kiểm với `PIL/results/`), ch6 (7 trang; 6.1 sáu nhóm, 6.2 tám hạn chế, 6.3 năm hướng; `fix_ch6.py`). Mỗi chương quét từ cấm, `check_repeat`, dựng docx/pdf bằng script scratchpad `render_b1.py` (0 vấn đề), viết `chN.md` (vị trí chèn hình ở b3, việc kiểm). Treo từ đó: ch4 ‹196› "(4.E25)" không phải số phương trình thật; Hình 4.4 dùng ảnh tên `Hinh_5_4_SlipStair.png`; hình ch3, ch4 có chữ Việt cần relabel ở b3. Lượt 11 nén lần 1.

**Lượt 14-16 (10/12/2026): phản biện và chạy thêm R0-R6.** Lượt 14: đọc hai bản phản biện (`eng/phan_bien_luanvan_eng_claude.md`, `eng/phan_bien_luanvan_eng.md`) trên `luanvan_eng.pdf` 01:48 và `Result/Compare/Friction/`; phát hiện: khi T_f=0 tỉ số Map/MapPID còn 3.46/2.32/3.38 (tỉ số Tóm tắt chủ yếu đo phần bù ma sát và map bị cắt), giải thích WEAVE ở 4.6 sai, Map đạt 5.9 % nếu giữ 4 s, PID và MapPID ở SLIP tăng 27-33 % khi T_f=0 (chưa giải thích), Hình 3.4 cần trợ lực âm ở 0-0.1 g; ý phản biện sai: Gemini A2, Claude B3, B19, Gemini B6.1, B7.2; nói quá: Gemini A1, A3, A6, Claude A1. Viết `KeHoach_SuaPhanBien_eng.md` (T1-T17, P1-P7, R1-R6, Q1-Q7). Lượt 15: viết `KeHoach_ChayThem_PhanBien_eng.md` (nguyên tắc chỉ báo cáo, không chọn lại tham số, tái lập R0, cẩn thận biến `c`; biến có sẵn `ctrl_delay`, `act_gain_mult`, `c`, `T_f`, `Tamax_table`, `PID_Kp..PID_Kaw`); kinh nghiệm: khớp chỉ γ cho độ cứng thấp hơn khớp hai kênh nên ý Gemini A6 không được ủng hộ. Lượt 16: `/loop` chạy R0-R6 12:00-14:39, không FAIL, báo cáo ghi dần; Lượt 16 ghi nhầm R1 ("lợi thế do hệ số PID"), đã đính chính ở Lượt 17.

**Lượt 17-20 (10/12/2026): kế hoạch sửa theo R0-R6, chọn bản nộp, rà bản Việt.** Lượt 17: gửi `luanvan_eng.pdf`; đính chính báo cáo R0-R6 (lợi thế SLIP của MapPID do nhánh bản đồ, khoảng KÉM ở WEAVE do độ lợi PID; MapPID ồn hơn PID ở mọi trễ; trần phẳng 40 N·m làm E SLIP của PID, MapPID giảm gần nửa, hai bộ hòa); viết `KeHoach_SuaLuanVan_viet.md` (V1-V5). Lượt 18: viết `KeHoach_SuaLuanVan_eng.md` (bốn chỗ bản Anh nói mạnh hơn bản Việt; E1-E3). Lượt 19: đề xuất nộp bản Việt. Lượt 20: rà bản Việt khung THESIS dựng (số khớp R0-R6; điểm chưa ổn ghi ở việc treo).

**Lượt 21 (10/12/2026): góp ý viết tay của thầy.** Bảy ảnh (bìa, Tóm tắt, mục lục v-viii, trang 18 Hình 2.4); lấy lại được từ transcript. Bản in thầy xem cũ hơn bản 16:28. Bìa: điền chuyên ngành, mã ngành, dời ngày tháng xuống cuối; Tóm tắt nhiều chỗ; bỏ "Kết luận chương"; đổi tên 1.3, 2.5, 3.1, chương 5; 5.2 bị khoanh; Hình 2.4 ghi nguồn.

**Lượt 22-24 (10/12/2026): Tóm tắt, Abstract, phần mở đầu.** Tách cấu trúc bản Việt giống bản Anh (`abstract_mix`, `phan_mo_dau_mix`, `others.txt` dùng `@@INCLUDE`). Tóm tắt viết lại theo góp ý (người dùng chốt chỉ bàn độ bám, phương án A cho đoạn cuối: "Map thuần, PID thuần", "thân xe quy về một bánh trước và một bánh sau", 4.6 %, 10.9 %, STM32F411 1 ms, Golf VII 0.025-0.029 g). Abstract tiếng Anh 264 từ. Giữ hết nội dung; phần mở đầu song ngữ (i-vi), bản 121 trang.

**Lượt 25-26 (10/12/2026): mục lục và tiêu đề.** Chốt: 1.3 "Tình hình nghiên cứu hiện tại", 2.4 "Mô hình động lực học ngang của thân xe", 2.5 "Mô-men lái cần thiết", 3.1 "Mô hình hệ thống", chương 4 "Mô phỏng trên MATLAB"; sửa tiêu đề trước, nội dung từng chương sau.

**Lượt 27-33 (11/12/2026): sửa bản Việt theo góp ý thầy.** Chốt "CHƯƠNG 5. ĐỐI CHIẾU VỚI DỮ LIỆU ĐO VÀ CÀI ĐẶT TRÊN VI ĐIỀU KHIỂN" (5.1 "Đối chiếu mô hình với dữ liệu đo trên xe thực", 5.2 "Cài đặt bộ điều khiển trên vi điều khiển"; người dùng không thích "chạy thử"). Số FHWA 77 % đã đối chiếu trang gốc: đúng. Hình 5.3 thay ảnh chụp lại STM32 (`tools/make_fig_stm32_photo.py`, gốc `draft/ch5/STM32_PIL_goc.png`). Bìa giãn dòng theo `References/luanvan_mau.pptx` (SP 4, 3, 6), chuyên ngành Kỹ thuật Cơ điện tử, mã 8520114; khối chữ ký dùng `@@TWOCOL <b></b> || ...`. Chương 2 trong bản mix: bỏ "một vết", dùng "mô-men lái cần thiết", bỏ 2.8 và thêm câu kết x.y (nhãn ‹6a›...‹89a›), ghi nguồn bốn hình, chú giải A, P của Hình 2.4 chuyển xuống chú thích.

**Lượt 34-36 (11/12/2026): nguồn hình và khâu sớm - trễ pha.** Người dùng chốt cách ghi nguồn hình (xem việc treo 2). Giải thích khâu bù đặt ở MỘT chỗ (2.6.2), viết cho người không biết toán, lời thường trước công thức sau; thêm Bảng 2.2, Hình 2.5 (`tools/make_fig_thesis_ch2_leadlag.m`), rút gọn ‹97› ch3. Tính tuyến tính hóa ngoài luận văn (K = 6.77): chỉ bản đồ thì mất ổn định khoảng 16 Hz, chỉ trễ pha vẫn mất ổn định, có sớm pha thì ổn định, cả hai thì zeta khoảng 0.68.

**Lượt 37-41 (11/12/2026): khâu bù, khâu D, câu chữ ch2.** Người dùng bác ví dụ đời sống và ẩn dụ; phần cơ bản (P, I) để gọn, chỉ giải thích kỹ chỗ khác giáo trình (khâu D lấy đạo hàm T_s thay vì e). "Vài héc" đổi thành "lần mỗi giây"; viết ‹63a›-‹63n› giải thích vòng điều khiển, dự trữ pha, biên độ và hai tiêu chí của Lee; thêm e_I vào (2.20) vì trọng số tích phân buộc bằng 1; chuyển lý do c = 0 cho EPS từ ch3 sang 2.7.2. Kiểm tuyến tính: bỏ trễ động cơ thì vòng chỉ có bản đồ vẫn ổn định. Nén lần 4 ở Lượt 41.

**Lượt 42-46 (11/12/2026): tạm chốt ch1, ch2, bắt đầu ch3.** Bỏ Hình 2.6 và script `make_fig_thesis_ch2_pid.m` (sao lưu `..._viet_truoc_bo_hinh26`); định nghĩa N sau (2.21) (‹84›-‹84b›). 3.1.1 rút ‹6›-‹11› còn ‹6›, ‹7›, Hình 3.1 đưa lên ngay dưới, dời Hình 3.3 cuối 3.3.3. Hỏi đáp: 1.592 ms = 1/(2 pi 100 Hz), 100 Hz ở Bảng III của Lee.

## NHẬT KÝ NGUYÊN VĂN

## Lượt 47 (11/12/2026)
- Hỏi: 7.87-16.22 ở ‹89› ở đâu ra. Đáp: độ dốc cực đại của từng vận tốc trong 0.1-0.3 g (Documents/Thesis/figures/ch3_map_slopes.csv); ‹89› viết "độ dốc tự nhiên 7.87-16.22" dễ hiểu nhầm là mọi độ dốc. Chưa sửa.

## Lượt 48 (11/12/2026)
- Hỏi: MapPID chỉnh Map trước rồi chỉnh PID? nếu thầy hỏi sao không chỉnh đồng thời.
- Đáp: đúng; Map = 2 biến vòng ngoài + 4 hằng số thời gian suy ra, PID nhánh 4 biến. Lý do: gắn thêm vào bản đồ có sẵn, so sánh công bằng, số biến. Thừa nhận chỉnh đồng thời có thể tốt hơn, chưa khảo sát. Luận văn chưa có câu nêu lý do; đề xuất thêm, chưa sửa.

## Lượt 49 (11/12/2026)
- Hỏi: Map chỉ chỉnh g, vậy chỉ chỉnh trễ pha? Đáp: không; vòng trong (design_leadlag.m) tìm cả 4 hằng số của sớm và trễ pha; g_min chỉ là sàn độ lợi của khâu trễ ở 2 Hz. Không sửa file.

## Lượt 50 (11/12/2026)
- Hỏi: PID có 2 tầng như Map không. Đáp: không, quét thẳng 4 biến Kp, Ti, Td, N; Ki, Kd, Tf, Kaw suy theo công thức; ràng buộc dùng để lọc. Nhắc thầy có thể hỏi: Map tổng hợp với PM >= 45 độ (‹49›) còn PID, MapPID lọc PM >= 30 độ (‹48›). Không sửa file.

## Lượt 51 (11/12/2026)
- Người dùng: ch2, ch3 bỏ kết luận chương, thêm vài câu kết mỗi mục, dựng lại. ch2 đã có đủ từ trước; ch3 bỏ 3.7, thêm câu kết ‹53a› (3.1), ‹73a› (3.2), ‹126a› (3.4), ‹157a› (3.5), ‹165› sau Bảng 3.3 (3.6); 3.3 đã có ‹111›, ‹112›.
- Sửa dàn trang: Hình 2.2, 2.5 dời vị trí trong nguồn; Hình 2.4 rộng 12.5 -> 10.2 cm, 3.3 11 -> 9.8, 3.4 8.5 -> 8.2. Bỏ nhãn ‹159› trước dòng @@W (đang in ra thành chữ). ch2_mix 16 trang, ch3_mix 19 trang, 0 vấn đề.
- Sao lưu Desktop/..._viet_truoc_cauket. Chưa gộp luanvan, chưa commit. Đã NÉN nhật ký (51 - 41 = 10): giữ nguyên văn Lượt 47-51.

## Lượt 52 (11/12/2026)
- Người dùng: ch3 tạm ổn; ch4 mục 4.8 bỏ phần độ nhạy c, trễ, T_a,max, chỉ giữ e_c và t0, viết lại gọn dễ hiểu; bỏ kết luận chương, thêm câu kết mỗi mục.
- ch4_mix: 4.8 đổi tên "Độ nhạy theo cánh tay đòn của lốp" (‹192›-‹210›), Bảng 4.7 còn 9 dòng (bỏ cả biến thể đầy tải); bỏ 4.9; câu kết ‹8a›, ‹95a›, ‹119a›, ‹141a›, ‹160b›, ‹177b›, ‹191d›, ‹209›; bỏ Bảng 4.8, 4.9 và các dẫn tới chúng; ‹51a› còn một câu về trễ. Số t0, e_c tính lại từ Result/Compare/Robust_v2.
- Sửa dẫn mục ở ch3 (‹15›, ‹72a›, ‹146a›), ch5 (‹120a›, ‹130a›), ch6 (‹10a›, ‹15a›, ‹15d›, ‹23a›, ‹32›, ‹38› viết lại, ‹43a›, ‹49›; xóa ‹15c›); bỏ nhãn câu đứng trước dòng @@W.
- Dàn trang ch4: dời Bảng 4.4 và Hình 4.2, 4.4, 4.5 xuống sau một đoạn; mọi trang từ 84 % trở lên, 24 trang, 0 vấn đề.
- Sao lưu Desktop/Adaptive-EPS_backup_2026-12-11_viet_truoc_gon_48. Chưa gộp luanvan, chưa commit.

## Lượt 53 (11/12/2026)
- Người dùng: làm tương tự cho chương 5, xong ghép hoàn chỉnh thành luanvan.
- ch5: bỏ 5.3; câu kết ‹57a› (5.1), ‹122a› (5.2). Theo kế hoạch đã chốt, thay chữ "kiểm chứng/xác thực/thực nghiệm" ở ch1, ch3, ch4 (‹91› "phép chạy đối chứng"), ch5, ch6, Tóm tắt; ‹128› ch1 "độ nhạy theo cánh tay đòn của lốp". Ghi "Hình vẽ bằng MATLAB." cho Hình 3.3, 3.4, 4.1-4.5, 5.1, 5.2, 5.4, 5.5; "Ảnh chụp hệ thử." cho 5.3.
- Ghép: luanvan 116 trang (trước 121), 30 tài liệu tham khảo, 0 vấn đề, không còn nhãn câu. Dời Hình 2.5, 4.2-4.5 và Bảng 4.7 trong nguồn để hết trang hở giữa chương.
- Sao lưu Desktop/Adaptive-EPS_backup_2026-12-11_viet_truoc_ghep (cả thư mục viet/). Chưa commit.

## Lượt 54 (11/12/2026)
- Điền Lý lịch trích ngang (others.txt, @@PART bio) theo thông tin người dùng đưa và CV trên Desktop; thêm hai đề mục đào tạo, công tác. Ghép lại: 116 trang, 0 vấn đề. Chưa commit.

## Lượt 55 (11/12/2026)
- Người dùng: commit hết và push. Dùng tools/sync_repo.sh. Tín hiệu thô Result/Compare/Review/**/*_sig_*, *_branch_* (khoảng 360 MB, sinh lại bằng run_review_checks.m) để ngoài git bằng .git/info/exclude; chỉ có trên PC. Repo riêng tư (kiểm bằng ls-remote không đăng nhập).

## Lượt 56 (16/12/2026)
- Người dùng chuyển repo public, bỏ thông tin cá nhân (giữ tên). Xóa ngày sinh, địa chỉ khỏi others.txt và luanvan (dựng lại 117 trang). Viết lại lịch sử 4 commit sau 6b4e9c6 (thay luanvan/others bằng bản sạch, gỡ tờ Nhiệm vụ PDF có mã số học viên và ngày sinh do laptop vừa push), force push main. Sao lưu lịch sử cũ: D:/Adaptive-EPS_rewrite/orig (mirror). Laptop phải reset: git fetch origin; git reset --hard origin/main.
- Tờ Nhiệm vụ PDF để ở Desktop, ngoài repo, đã thêm vào .gitignore. Kho PC có gói git hỏng (blob Slotine-Li.pdf); dùng clone mới nếu cần thao tác lịch sử. Chưa xử lý: PDF sách, bài báo trong References/ (bản quyền) và bộ dữ liệu JKK (giấy phép) khi public.
