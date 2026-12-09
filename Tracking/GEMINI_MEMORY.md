# GEMINI MEMORY — Adaptive C-EPS bằng Học tăng cường

> **Cập nhật lần cuối:** 2026-12-10 02:10 (PC)  
> **Quyền ghi:** **CHỈ GEMINI MỚI GHI VÀO FILE NÀY.** Khung Claude / trợ lý khác chỉ đọc, không sửa.  
> **Nhật ký phiên đi kèm:** `Tracking/historychat_gemini.md`.

---

## 1. Thông tin chung & Bố trí hai máy (PC ↔ Laptop)

- **Đề tài:** Luận văn Thạc sĩ (HCMUT, GVHD: TS. Phùng Thanh Huy / Dr. Phung Thanh Huy, HV: **Trầm Minh Tân / Tram Minh Tan** — **họ Trầm / Tram, tuyệt đối KHÔNG viết Trần / Tran**; tiếng Anh không dùng đại từ chỉ giới tính cho GVHD) — *"Bù trợ lực cho hệ thống trợ lực điện cột lái (C-EPS) trong điều kiện mặt đường thay đổi"* (`AN ASSIST COMPENSATION STRATEGY FOR COLUMN-TYPE ELECTRIC POWER STEERING (C-EPS) UNDER VARYING ROAD CONDITIONS`).
- **Ngôn ngữ giao tiếp & tài liệu:** Tiếng Việt (trừ ký hiệu kỹ thuật, biến code `.m`, phần Abstract/bài báo tiếng Anh).
- **Đồng bộ hai máy qua git (`main`):**
  - **PC** (`C:\Users\Admin\OneDrive\Desktop\git\Adaptive-EPS-using-Reinforcement-Learning`): chạy mô phỏng MATLAB/Simulink nặng (đợt quét độ nhạy K3b `Robust_v2`), chạy PIL trên STM32F411, và là nơi Gemini tạo bộ `ch1_gemini`–`ch6_gemini`. Lưu ý git trên PC nằm ở `C:\Program Files\Git\cmd\git.exe` (không mặc định trong PATH PowerShell); Python ở `C:\Users\Admin\anaconda3\python.exe`.
  - **Tín hiệu thô K3b (`Robust_v2/t0_*`, `ec_*`: `*_sig_*.csv` và `sig1ms/`, ~4 GB):** giữ cục bộ trên PC (đã loại qua `.git/info/exclude` vì giới hạn push 2 GB GitHub); các file `*_metrics_*.csv` và file tóm tắt đã đẩy lên git để laptop tính bảng độ nhạy không cần tín hiệu thô.
  - **Laptop:** biên tập luận văn (`ch*_mix`), tích hợp K3 bản ngắn (`4.8`), chỉnh định dạng theo góp ý thầy, viết `ch1_eng`, sửa Tóm tắt/Abstract (`draft/abstract/`), xuất `luanvan.docx/.pdf`.
- **Commit mới nhất trên `main`:**
  - `f1be1db2` / `80b20a6f` (2026-12-05 01:51, `[PC]`): Bản trình thầy (`ch1`–`ch6` `_mix`, `build_thesis.py`, Tóm tắt/Abstract), quét độ nhạy K3b (metrics + tóm tắt), hình Ch. 2/Ch. 3, bản `ch1`–`ch6` `_gemini`.
  - `2626d3ca` / `41c0514f` (2026-12-06 19:53, `[laptop]`): Mục `4.8` độ nhạy thông số xe (`Bảng 4.7`), giãn dòng 1.5 & giữ chú thích liền hình/bảng (`txt2docx.py`, dời 8 khối hình/bảng), `ch1_eng`, sửa Tóm tắt & Abstract theo `GopYCuaThay.txt`, bỏ trang `"Công trình được hoàn thành tại"`, tạo thư mục `draft/abstract/`, dựng `luanvan` 112 trang.

---

## 2. Hiện trạng luận văn (tính đến 2026-12-08)

- **Bố cục HAI BẢN NGÔN NGỮ (tái cấu trúc 08/12/2026):** `Documents/Thesis/` chia thành `Documents/Thesis/viet/` (bản tiếng Việt đầy đủ `draft/` và `luanvan.*`, không đụng tới trừ khi yêu cầu) và `Documents/Thesis/eng/` (cùng cây thư mục, đang xây dựng bản luận văn tiếng Anh mới; trong `eng/draft/` có `0_phan_mo_dau/` cho Lời cảm ơn + Lời cam đoan hai ngôn ngữ và `abstract/` cho Tóm tắt + Abstract hai ngôn ngữ). Dựng toàn văn bằng `tools/build_thesis.py --lang viet|eng` (mặc định `viet`).
- **Bản tiếng Anh đang triển khai (`Documents/Thesis/eng/draft/`):**
  - `eng/draft/0_phan_mo_dau/`: đã hoàn tất `phan_mo_dau_claude.*`, `phan_mo_dau_gemini.*`, và **`phan_mo_dau_mix.*`** (4 trang).
  - `eng/draft/abstract/`: đã làm lại theo `Documents/Shared/quytac/QuyTac_LuanVan.md` (10/12/2026, viết lại theo ý không dịch bám câu, 1 đoạn 150–250 từ): `abstract_claude.*` (248 từ) và **`abstract_gemini.{txt,docx,pdf}`** (1 trang, **247 từ**, CRLF, 0 lặp trong 100 từ theo `check_repeat.py`, 0 từ cấm/AI-tell/ký hiệu/`%`, `problems: 0`, giữ đúng "map with its compensator" thay vì "plain map alone" và kết quả so sánh PID/Map khớp `ch4_mix`/`ch5_mix`), chờ khung THESIS kiểm nguồn & ghép `abstract_mix.*`.
  - `eng/draft/ch1/`: đã làm lại theo `Documents/Shared/quytac/QuyTac_LuanVan.md` (10/12/2026, viết lại theo ý không bám câu, không nhãn câu, không chèn hình và không dẫn `"Figure 1.1"`/`[6]` theo mục 8): `ch1_claude.*` (11 trang, 3 832 từ) và **`ch1_gemini.{txt,docx,pdf}`** (10 trang, 3 269 từ, CRLF, `problems: 0`, giữ đủ đề mục `1.1`–`1.9`, mọi trích dẫn `[1]`–`[5]`, `[7]`–`[18]` và dẫn chéo khớp 100 %, giữ các điểm chính xác theo nguồn gốc `rain or mist`, Li & Xia `presents a table`, `[11]` hai phương án thay thế, Fan `[10]` `capping the increase in steering effort at 25 %`, `[8]` `nominal rack force from a linear tire model`, `Table 1.1` căn `@@W 14 19 27 18 22` trọn trang 5 không bẻ chữ `ADAMS/Car`/`compensation`, 0 từ cấm/dấu `—`/chữ Việt), chờ khung THESIS kiểm/humanizer, chèn Hình 1.1 và ghép `ch1_mix.*`.
  - `eng/draft/ch2/`: đã làm lại theo `Documents/Shared/quytac/QuyTac_LuanVan.md` (10/12/2026, viết lại theo ý không bám câu, không nhãn câu, không chèn hình và không dẫn `"Figure 2.n"` theo mục 8): `ch2_claude.*` (10 trang, 3 332 từ) và **`ch2_gemini.{txt,docx,pdf}`** (**9 trang**, 2 909 từ, CRLF, `problems: 0`, giữ đủ đề mục `2.1`–`2.8`, khớp 100 % cả 22 phương trình `(2.1)`–`(2.22)` và đủ 45 trích dẫn nháp kèm số mục/PT/trang gốc, `Table 2.1`, giữ đủ mọi điểm chính xác nguồn trong `ch2.md`: `"static mapping"`, `"proposed by several research groups on the basis of many experiments"`, `"cannot settle"`, `"sometimes called PI-D"`, không thêm ý quán tính cho `c=0`, `"does not weaken the phase lead"`, `"tuned by experiments on the real car"`, `"common rule of thumb"`, 0 từ cấm/dấu `—`/chữ Việt), chờ khung THESIS kiểm/humanizer, chèn 4 hình và ghép `ch2_mix.*`.
  - `eng/draft/ch3/`: đã làm lại theo `Documents/Shared/quytac/QuyTac_LuanVan.md` (10/12/2026, viết lại theo ý không bám câu, không nhãn câu, không dòng `[Figure ...]` và không dẫn `"Figure 3.n"` theo mục 8): `ch3_claude.*` (18 trang, 6 549 từ) và **`ch3_gemini.{txt,docx,pdf}`** (**17 trang**, 5 481 từ, CRLF, `problems: 0`, giữ đủ đề mục `3.1`–`3.7`, khớp 100 % cả 33 phương trình `(3.1)`–`(3.33)`, đủ 25 trích dẫn nháp và mọi dẫn chéo, `Table 3.1`–`3.3`, sửa lỗi dịch `"at standstill"` ở mục `3.5.2` của bản nền thành `"in steady state"` và bỏ cụm dẫn hình thừa ở `3.3.4`, 0 từ cấm/dấu `—`/chữ Việt), chờ khung THESIS kiểm/humanizer, chèn 6 hình và ghép `ch3_mix.*`.
  - `eng/draft/ch4/`: đã có `ch4_claude.*` (22 trang, 8 916 từ) và **`ch4_gemini.{txt,docx,pdf}`** (**20 trang**, 6 897 từ, CRLF, `problems: 0`, viết lại theo ý không bám câu theo `QuyTac_LuanVan.md`, đã bỏ sạch mọi câu dẫn `"Figure 4.n"` còn sót ở bản nền theo mục 8, giữ đủ đề mục `4.1`–`4.9`, khớp 100 % cả 12 phương trình `(4.1)`–`(4.12)`, đủ 62 hàng dữ liệu của 7 bảng `Table 4.1`–`4.7` — nới cột `Windows` của `Table 4.1` thành `@@W 17 32 13 26 12` để không bẻ chữ — đủ 12 trích dẫn nháp kèm số mục/PT/trang gốc và mọi dẫn chéo, 0 từ cấm/dấu `—`/chữ Việt), chờ khung THESIS kiểm/humanizer, chèn 5 hình và ghép `ch4_mix.*`.
  - `eng/draft/ch5/`: đã có `ch5_claude.*` (12 trang, 4 609 từ) và **`ch5_gemini.{txt,docx,pdf}`** (**10 trang**, 3 513 từ, CRLF, `problems: 0`, mọi trang đầy 79 %–93 %, viết lại theo ý không bám câu theo `QuyTac_LuanVan.md`, bỏ sạch 5 câu dẫn `"Figure 5.1"`–`"Figure 5.5"` còn sót ở bản nền theo mục 8, giữ đủ đề mục `5.1.1`–`5.1.5`, `5.2.1`–`5.2.4`, `5.3`, khớp 100 % cả 39 hàng dữ liệu của 6 bảng `Table 5.1`–`5.6` — nới cột `Controller` của `Table 5.6` thành `@@W 13 15 12 12 13 11 11 13` — đủ 3 trích dẫn `[29]`, `[31]`, `[32]` và mọi dẫn chéo, 0 từ cấm/dấu `—`), chờ khung THESIS kiểm/humanizer, chèn 5 hình và ghép `ch5_mix.*`.
  - `eng/draft/ch6/`: đã có `ch6_claude.*` (7 trang, 2 762 từ) và **`ch6_gemini.{txt,docx,pdf}`** (**6 trang**, 2 104 từ, CRLF, `problems: 0`, mọi trang đầy 83 %–93 %, viết lại theo ý không bám câu theo `QuyTac_LuanVan.md`, giữ đủ `6.1` 6 nhóm kết quả + đoạn chốt, `6.2` 8 hạn chế, `6.3` 5 hướng phát triển, khớp 100 % 10 trích dẫn, 100 % dẫn chéo và 0 số liệu thiếu, giữ `"shows"` thay vì `"proves"` theo `ch6.md`, bỏ `"serve as"`, 0 từ cấm/dấu `—`/chữ Việt), chờ khung THESIS kiểm/humanizer và ghép `ch6_mix.*`. (**Đã hoàn tất Bước 2 `b2 _gemini` cho trọn bộ `abstract` + `ch1`–`ch6` tiếng Anh!**)
  - `eng/luanvan_eng.{txt,docx,pdf}`: đã dựng bản toàn văn **109 trang PDF** (bìa, i–xiv, tr. 1–94, đủ `abstract_mix` + `ch1_mix`–`ch6_mix` + Phụ lục A, B) bởi khung THESIS; đã có thêm bản nhận xét phản biện độc lập 3 cấp A/B/C tại **`Documents/Thesis/eng/phan_bien_luanvan_eng.md`** (Lượt 26, gồm 6 mục Cấp A, 10 mục Cấp B, 7 nhóm Cấp C).
- **Bản tiếng Việt trình thầy (`Documents/Thesis/viet/luanvan.txt/.docx/.pdf`):** **112 trang**, Word 0 vấn đề, 0 chú thích bị tách, 30 tài liệu tham khảo IEEE, đã sửa sạch mọi chỗ `Trần/Tran` thành `Trầm/Tram` (kể cả `M. T. Tram` trong danh mục công trình).
- **Nguồn ghép (`tools/build_thesis.py`):** `SOURCES = {'ch1': 'ch1_mix', ..., 'ch6': 'ch6_mix'}` + `draft/others/others.txt` (tự động xóa nhãn câu `‹n›` và bỏ trang `NHIỆM VỤ LUẬN VĂN`).
- **Cấu trúc các chương hiện hành trên bản `_mix` trong `viet/draft/`:**
  - **Phần đầu (`others.txt` + bản duyệt `draft/abstract/`):** Đã bỏ trang `"CÔNG TRÌNH ĐƯỢC HOÀN THÀNH TẠI"` (`@@SECTION plain`) → sau bìa là `Lời cảm ơn` (trang `i`). Tóm tắt và Abstract trong `draft/abstract/` tách theo cấu trúc `abstract_claude.*` (361/258 từ), `abstract_gemini.*` (329/244 từ, 8 câu `‹1›`–`‹8›` và `‹E1›`–`‹E8›`, đã áp dụng đủ 6 góp ý của thầy trong `GopYCuaThay.txt`), chờ ghép `abstract_mix.*` rồi chép vào nguồn thật `others.txt`.
  - **Chương 1 (`ch1_mix`):** `ch1_mix` đã dời `Bảng 1.1` sau `‹78›` và cập nhật `1.9` nhắc độ nhạy thông số xe. (Bản dịch tiếng Anh `ch1_eng.txt/.docx/.pdf` do laptop tạo ngày 06/12 đã được xóa theo yêu cầu người dùng).
  - **Chương 2 (`ch2_mix`):** Hình 2.2 dùng ảnh mới `Figures/main/Fig_3_Tire_force.png`; Hình 2.3 & 2.4 cũ đã gộp thành 1 Hình 2.3 mới (`Hinh_2_canh_tay_don_drawio.png`, bỏ khung xám vết tiếp xúc), Hình 2.5 cũ thành 2.4; bản chép hình + `.drawio` đặt thêm trong `draft/ch2/`. Đã giải thích rõ khâu vi phân `c=0` và cập nhật `(2.13)` có `T_z/n_st`.
  - **Chương 3 (`ch3_mix`):** 33 phương trình `(3.1)`–`(3.33)`; đã xử lý 13 góp ý ở `Reading_note_c3.txt`, dời `Hình 3.1` sau `‹14›`, cập nhật câu trỏ ở `‹26›` nối sang độ nhạy `4.8`.
  - **Chương 4 (`ch4_mix`):** Đã thêm mục **`4.8. Độ nhạy theo thông số xe`** (`Bảng 4.7`, 9 biến thể: chở đầy 5 người và `t_0`, `e_c` ở ±25 %, ±50 %; giữ nguyên tham số 3 bộ, `T_ref`, `T_a,max`, 5 seed 99995–99999); kết luận chương chuyển thành **`4.9. Kết luận chương`**. Đã dời `Bảng 4.2`, `Bảng 4.4`, `Hình 4.4`, `Hình 4.5`.
    - *Kết quả chốt mục 4.8:* Trên 8 cửa sổ STEADY ≤ 0.25 g, `|ε_w|_max` của Map tăng từ `9.53 %` (danh định) lên `66.30 %` (chở đầy), `54.27 / 99.53 %` (`t_0` +25/+50 %), `55.60 / 102.15 %` (`e_c` +25/+50 %), và `-13.69 / -13.41 %` (ở -50 %); ngược lại PID ≤ `0.70 %` và MapPID ≤ `0.64 %` ở cả 9 biến thể (ở cửa sổ 0.35–0.38 g tối đa `3.99 / 3.40 %` vs Map `117.78 %`). `E_RMS` toàn kịch bản của PID/MapPID tăng khi tải/`t_0`/`e_c` tăng (+56–62 % STEADY ở +50 %, ~3× SLIP ở `e_c` +50 %) chủ yếu do tăng thời gian chạm giới hạn `T_a,max` danh định (chở đầy SLIP: mẫu chạm trần + 1 s sau chiếm `95.2 %` PID và `94.7 %` MapPID). WEAVE đổi ≤ `1.7 %` (PID/MapPID) và ≤ `6 %` (Map). Thứ tự so sánh mục 4.7 giữ nguyên ở cả 9 biến thể; `S` của MapPID thấp hơn PID ở mọi biến thể và mọi kịch bản.
  - **Chương 5 (`ch5_mix`):** Gồm `5.1` (xác thực Golf VII JKK trên đường khô: `e_RMS` `a_y` = `0.025`–`0.029 g` nhận dạng ngoài mẫu, `0.044`–`0.051 g` thông số luận văn; `C_af`, `C_ar` = `40 %`, `47 %` thông số luận văn; mô hình động học NRMSE `67.5 %` vs `20.6 %`) và `5.2` (PIL thời gian thực `rt_ecu` trên STM32F411: 15 lần chạy / `1 501 408` nhịp không lỡ nhịp, tính+chặn tối đa `15.1 µs` trong chu kỳ `1 ms`, sai lệch cùng đầu vào `≤ 1.4×10⁻³ N·m`, trễ hiệu dụng trung bình `2.1`–`2.8 ms` / cực đại `6 ms`, thứ tự `E_RMS` giữ nguyên, `S` chỉ đảo `1/3` lần chạy SLIP nơi chênh ~`1 %`). Đã dời `Hình 5.3`, `Hình 5.5`.
  - **Chương 6 (`ch6_mix`):** Đã cập nhật số liệu `5.2` thời gian thực (`rt_ecu`), bỏ câu lốp tuyến tính ở `6.1`, bổ sung tóm tắt `4.8` ở `6.1` (`‹15a›`) và cập nhật hạn chế `Thứ ba`, `Thứ tư` ở `6.2`.

---

## 3. Hiện trạng bộ bản `_gemini` (do Gemini tạo)

- Đã hoàn thiện đủ 6 chương `ch1_gemini` đến `ch6_gemini` (`.txt`, `.docx`, `.pdf`) vào ngày 04/12/2026:
  - `draft/ch1/ch1_gemini.*` (9 trang)
  - `draft/ch2/ch2_gemini.*` (đã cập nhật theo `Reading_note_c2.txt`: bỏ dẫn đầu chương, Hình 2.2 mới, PT (2.13) có `T_z/n_st`, giải thích 4 ý `c=0`)
  - `draft/ch3/ch3_gemini.*` (17 trang, đã áp dụng đủ 13 điểm `Reading_note_c3.txt`, 33 PT `(3.1)`–`(3.33)`, khung chờ `[Hình 3.3]` cho hình 60 km/h)
  - `draft/ch4/ch4_gemini.*` (19 trang, đã khớp số PT Chương 3 mới; **chưa có mục 4.8 độ nhạy thông số xe** của đợt laptop 05/12 và chưa dựng lại theo giãn dòng 1.5 mới của `txt2docx.py`)
  - `draft/ch5/ch5_gemini.*` (12 trang, đã gộp `5.1` + `5.2` và cập nhật `5.3` theo số liệu `rt_ecu`)
  - `draft/ch6/ch6_gemini.*` (6 trang, đã cập nhật số liệu `5.2` `rt_ecu` và bỏ câu lốp tuyến tính; **chưa cập nhật dẫn chiếu mục 4.8** của đợt laptop 05/12)
- Lưu ý: khi dựng lại bất kỳ bản `_gemini` nào từ 05/12 trở đi, `tools/txt2docx.py --thesis` đã tự động áp dụng **giãn dòng 1.5** và **keep-together** cho mọi chú thích hình/bảng!

---

## 4. Quy tắc & Góp ý bắt buộc phải nhớ

### 4.1. Góp ý của GVHD (05–06/12/2026, `Documents/Thesis/GopYCuaThay.txt`)
1. **Trang đầu:** Bỏ trang `"CÔNG TRÌNH ĐƯỢC HOÀN THÀNH TẠI"`; ngay sau bìa là `Lời cảm ơn`.
2. **Định dạng luận văn:** Giãn dòng **1.5** (đã cài sẵn trong `txt2docx.py --thesis`); chú thích hình luôn nằm **dưới hình**, chú thích bảng **trên bảng**; **tuyệt đối không để chú thích tách khỏi hình/bảng hoặc vắt qua hai trang** (`keep_with_next` + `keep_together`); nếu bị đẩy gây khoảng trống lớn thì dời vị trí khối hình/bảng trong nguồn (sau lần nhắc đầu, không chen giữa câu dẫn và phương trình).
3. **Văn phong Tóm tắt & Abstract:**
   - Không dùng `"đổi"` cho bản đồ trợ lực và không trộn từ Anh–Việt (như *"từ map"*): dùng *"tra một bản đồ trợ lực theo mô-men thanh xoắn và vận tốc xe để xác định mô-men trợ lực"* / *"sets the assist torque from an assist map of..."*.
   - Không nói *"người lái nhận trợ lực thừa"* (cột lái nhận, không phải người lái): dùng *"động cơ vẫn cấp trợ lực thừa, vô-lăng nhẹ hơn cần thiết"* / *"the motor still gives excess assist and the wheel feels too light"*.
   - Phải nêu ngắn mục đích mắc song song nhánh PID: *"để kéo mô-men thanh xoắn về mô-men lái mục tiêu"*.
   - Trong Tóm tắt/Abstract: đổi *"thân xe một vết"* → *"thân xe theo mô hình xe đạp"* (*"bicycle-model vehicle body"*); gọi *"Map thuần"* (*"plain Map"*, chỉ dùng ở Tóm tắt/Abstract, trong các chương vẫn gọi `Map`).
   - Thay *"với cái giá là độ ồn"* → *"tuy nhiên độ ồn mô-men trợ lực tăng"* (*"but its assist-torque noise is higher"*).
   - Gộp kết quả vi điều khiển và xác thực xe thực, dẫn chứng số cụ thể (`15.1 µs` trong chu kỳ `1 ms`, `0.025` đến `0.029 g`).

### 4.2. Quy tắc biên tập & kỹ thuật chung của người dùng
- **Không tự ý chạm bản của khung khác:** Chỉ sửa `*_gemini.*` (hoặc đúng file người dùng chỉ định); không sửa `*_mix.*`, `*_claude.*`, `Tracking/CLAUDE.md`, `Tracking/historychat_*.md` (ngoài `historychat_gemini.md`) khi chưa được yêu cầu.
- **Văn phong bản `_gemini`:** Bỏ đoạn dẫn kiểu mục lục đầu chương (vào thẳng mục `X.1.`); mượt mà, tự nhiên, tránh dấu gạch dài `—` (dùng en-dash `–` cho cặp từ), không dùng từ `CAN` (dùng *"mạng truyền thông trên xe"*), dùng `$0$` cho số 0 đứng độc lập trong câu văn, không bịa số liệu hay trích dẫn, luôn giữ số trích dẫn nháp khớp `others.txt` trong file `.txt`.
- **Quy chuẩn duy nhất cho luận văn (lập 10/12/2026):** `Documents/Shared/quytac/QuyTac_LuanVan.md` (gộp quy tắc cho cả `viet/` và `eng/`, flow 3 bước `b1 _claude` → `b2 _gemini` → `b3 _mix`, mục 7 viết lại theo ý không dịch bám câu, mục 8 không chèn hình ở b1/b2 — để b3 `_mix` chèn hình & câu dẫn, mục 10 từ cấm & thuật ngữ nhất quán, chạy `tools/check_repeat.py`, lưu CRLF).
- **Kiểm tra sau khi xuất:** Luôn kiểm `problems: 0` từ `docx2pdf_word.py` và mở đọc trực quan các trang PDF (không gãy chú thích, không tràn bảng, công thức sạch).

---

## 5. Việc còn mở (tham khảo khi người dùng cần)

- Duyệt bản Tóm tắt & Abstract mới (`draft/abstract/abstract.pdf`) — cân nhắc rút gọn nếu trường yêu cầu chặt ≤ 250 từ (hiện Việt ~368 từ, Anh ~262 từ).
- Điền các ô `[điền]` ở bìa, nhiệm vụ, lý lịch trong `others.txt`.
- Nếu người dùng muốn đồng bộ bản `_gemini` với đợt laptop 05–06/12: ghép mục `4.8` (`Bảng 4.7`) vào `ch4_gemini`, cập nhật câu trỏ ở `ch6_gemini`, và dựng lại toàn bộ `ch*_gemini` theo giãn dòng 1.5 mới.
- Nếu cần sinh repo chia sẻ cho thầy (K4): loại `References/` (JKK không ghi giấy phép, PDF bản quyền) và `Tracking/`.
- Khi trả board STM32: nạp lại Flash gốc `PIL/docs/backup/board_flash_original.bin`.
