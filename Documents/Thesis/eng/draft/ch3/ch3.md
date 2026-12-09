# Chương 3 (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II). Nguồn nội dung: `viet/draft/ch3/ch3_mix.txt`.

## Hiện trạng (10/12/2026)

- Có `ch3_claude.txt/.docx/.pdf` (b1, 18 trang, 0 vấn đề, 6 500 từ), `ch3_gemini` (b2) và `ch3_mix` (b3 10/12/2026, khung THESIS, 20 trang, 0 vấn đề; xem mục b3 cuối file).
- Viết lại theo ý, không bám câu bản Việt (đổi thứ tự trong đoạn, gộp và tách câu, bỏ nhãn ‹n›). Giữ đề mục 3.1-3.7, 33 phương trình (3.1)-(3.33): dòng ascii và LaTeX khớp bản Việt (so tự động), Bảng 3.1-3.3, mọi số liệu (Bảng 3.2, 6.77, 0.3 N·m, 85 %, 0.158 N·m, 9.8, 8.5, 5.7 N·m, 7.87-16.22, ...), tài liệu [1], [2], [4], [7], [13], [16]-[24], dẫn chéo mục (1.1.2, 1.2, 1.4, 1.6.2, 2.x, 3.x, 4.1, 4.2, 4.2.3-4.2.5, 4.6, 4.8, 6.2).
- Bước 1-3 của mục 3.3.2 viết là "Step 1, 2, 3" với nhãn đậm bằng dấu phẩy (không dùng gạch dài).
- Không chèn hình (b1): chưa có câu dẫn "Figure 3.n", và các câu trong bản Việt chỉ dẫn hình (minh họa tại 60 km/h, phần tô nhạt, đường chống bão hòa không vẽ) đã bỏ khỏi văn bản; b3 phải thêm lại khi chèn hình.

## Hình cần chèn ở b3

Ảnh gốc ở `viet/draft/ch3/` (nhãn tiếng Việt, phải làm bản tiếng Anh; bản tiếng Anh làm trong phiên cũ không còn):

- Hình 3.1: `Hinh_2_1_Plant.png`, sơ đồ khối của đối tượng, sau đoạn "Because of this physical loop ..." (mục 3.1.1) hoặc cuối 3.1.1.
- Hình 3.2: `Hinh_3_1_Map.png`, sơ đồ vòng kín của Map, đầu mục 3.3 (sau đoạn mở đầu).
- Hình 3.3: `Hinh_3_3_Map_60.png`, dựng bản đồ ở 60 km/h, cuối mục 3.3.2 (sau (3.21)); thêm câu dẫn ở "Step 1" (minh họa ở 60 km/h) và "Step 2" (phần tô nhạt).
- Hình 3.4: `Hinh_3_4_Ts_static_Map.png`, Ts xác lập của Map ở ba hệ số bám, sau ví dụ 60 km/h và 0.3 g (mục 3.3.4).
- Hình 3.5: `Hinh_3_5_PID.png`, sơ đồ PID, cuối mục 3.4.2 (sau đoạn chống bão hòa); thêm câu dẫn "The closed loop of the PID is shown in Figure 3.5".
- Hình 3.6: `Hinh_3_6_MapPID.png`, sơ đồ MapPID, sau (3.32) và câu "The signal $u_{map}$ ..." (mục 3.5.1).
- Chú thích: lấy ý từ chú thích bản Việt (Hình 3.1-3.6 trong `ch3_mix.txt`); đánh số hình theo thứ tự chèn.
- Bố cục: Bảng 3.3 hiện bắt đầu trang 18 (trang 17 đầy 69 %), nên khi thêm hình phải dựng lại và kiểm khoảng trống.

## Việc kiểm cho b3

- Số phương trình và trang của nguồn [2], [13], [16], [17], [24], các con số nguồn [18], [20]-[23] lấy theo bản Việt đã kiểm; chưa mở lại `References/`.
- Số liệu mục 3.2.3, 3.3.1, 3.3.2, 3.3.4 (9.8 / 8.5 / 5.7 N·m, 7.87-16.22, 6.77, 85 %, 0.158 N·m ...) lấy theo bản Việt, chưa tính lại từ `Result/`.
- Dấu e_T ở mục 3.4.2 ngược với (2.19) của Chương 2: bản Việt đã nói rõ ("the sign of the error is the opposite of the convention in (2.19)"), bản tiếng Anh giữ.
- Mục 4.8 (độ nhạy theo t_0, e_c) và 4.6: dẫn chéo lấy theo bản Việt, phải khớp khi viết Chương 4.
- Bản Việt ‹155›-‹157› nói "Map đại diện cho bản đồ và khâu bù đã cài sẵn trên ECU xe": giữ.

## b3 `ch3_mix` (10/12/2026 01:16, khung THESIS)

Nền: `ch3_gemini.txt`; script `scratchpad/mix3.py` (40 phép thay có assert đúng một lần, giữ CRLF) rồi `figpos3b.py` dời Hình 3.3 xuống sau đoạn Step 1; Bảng 3.3 đổi `@@W 24 22 26 28` thành `@@W 21 33 20 26` cho bảng vừa trang 19.

**Nguồn đã mở lại và kết quả:**
- [2] Lee: Bảng III (ω_m 100 Hz, τ_s0 2 Nm, ma sát 2 Nm), PT (14) (K 143.24, J2 0.11, C2 1.35, xe Hyundai i30), nhận dạng ở điều kiện "lift-on and free-handle" (bánh trước nhấc lên VÀ buông vô-lăng), III.A (vùng chết, giảm K_v theo tốc độ, đỗ xe cần trợ lực lớn), III.D (thiết kế khâu bù ở trường hợp xấu nhất là trạng thái đỗ xe có độ dốc lớn nhất). Khớp.
- [1]: vùng chết 2 N·m (dòng "hand torque less than 2 N·m"), đặc tính truyền thống thiết kế theo tải cầu trước lớn nhất và hệ số bám cao. Khớp.
- [7]: Kim và Song (2002) đề xuất mô-men lái mục tiêu với "a simple PI controller" (mục 1); mô-men hàm phụ cộng vào mô-men chính của bản đồ và khâu ổn định (mục 1, Hình 2); so sánh PID + DOB, lead–lag + DOB, LQG là THỬ TRÊN XE (Genesis, trạng thái đỗ xe), không phải "bench".
- [4] Zhao: vòng trong PID cho Tm bám mô-men trợ lực tính từ đường đặc tính. Khớp; nhưng PID ở [4] là vòng mô-men động cơ, không phải phản hồi mô-men lái.
- [13] Li–Xia tr. 404: Bảng 4 (60 km/h: 2.1 ở 0.1 g, 2.8 ở 0.3 g), trợ lực = mô-men không trợ lực trừ mô-men lý tưởng. Khớp.
- [16] Rajamani tr. 48 (đã kiểm ở ch2); [17] Pacejka Bảng 4.2 tr. 196 (PDF tr. 211): pCy1 = 1.3, pEy1 = −1, "hypothetical parameter values", "not attempted to find a best fit". Khớp; [18] Ren–Deng: tỉ số truyền 16.5, 24.7, 19. Khớp.
- [24] Åström–Hägglund: tr. 1 "sufficient for many control problems, particularly when process dynamics are benign and the performance requirements are modest"; tr. 63 giao điểm duy nhất khi hai đặc tính tĩnh đơn điệu; tr. 74 bộ điều khiển với b, c khác nhau đáp ứng nhiễu tải và nhiễu đo như nhau; tr. 76-77 độ lợi tần số cao của khâu D bị giới hạn ở K N. Khớp.
- [20] Nexteer: "standard CEPS ... delivering 40–95 Nm of assist"; [21] Valeo: "Torque Resolution < 0.008 Nm (at 2Nm/°)". Khớp.
- [23] Ragab (arXiv): có câu tốc độ OBD-II thường ở dạng số nguyên km/h; KHÔNG có con số σ 0.37-0.38 km/h. Bài chỉ cho đường phương sai lắp từ dữ liệu cảm biến bánh xe thụ động tới khoảng 52 km/h: σ² = 0.3095 e^(−0.1241 v) + 0.1477 e^(−0.0009149 v) (km/h)², tính ra σ ≈ 0.380 ở 40 km/h, 0.377 ở 50 km/h (0.367 nếu ngoại suy tới 100 km/h).
- Số liệu tính lại từ `Model/shared/data/map.json`, `ref.json` và công thức (3.2)-(3.4), (3.20), (3.23): 60 km/h (T_ref 2.1→2.8, T_r 2.67→7.64, trợ lực thêm 4.27 N·m; 0.4 g: bản đồ 5.46 so với 7.02 N·m), độ dốc tự nhiên cực đại 7.87 (70 km/h) đến 16.22 (25 km/h), T_a,max 9.80 (30 km/h), 8.52 (100), 5.74 (20); dốc ngang 2 %: T_ref 0.24 (20 km/h), 0.72 (100); bước 0.01 g làm T_ref nhảy 0.12-0.36 N·m; ví dụ μ 0.8→0.35 ở 60 km/h, 0.3 g: T_r 7.640→6.593 (−1.047, 13.7 %), T_s 2.807→2.649 (−0.158), bù 85 %. Khớp hết.

**Các chỗ sửa so với `ch3_gemini`:**

| Mục | Gemini | `ch3_mix` | Lý do |
|---|---|---|---|
| 3.1.1 | "relies strictly on three measured inputs" | "uses at most three measured inputs" | Map chỉ dùng $T_s$, $v$ (Bảng 3.3) |
| 3.1.2 | "setting c = 100 s/rad" | "the coefficient c = 100 s/rad (Table 3.2)" | giá trị do luận văn chọn |
| 3.1.2 | "masking over-assist completely", "grip limit", "grip drops", "Neither omission ... all three caveats" | viết lại, "adhesion limit", "friction drop", "None of the three simplifications" | từ cấm grip; "neither" sai số lượng (ba hạn chế) |
| 3.1.2 | "covers routine driving maneuvers instead of limit-handling instability ..." | "covers normal driving; operation near the stability limit and hard braking or acceleration fall outside it" | văn rõ hơn |
| 3.1.3 | "measured noise σ of 0.37 to 0.38 km/h [23]" | σ lấy từ đường phương sai [23] lắp tới khoảng 50 km/h, khoảng 0.38 km/h ở 40-50 km/h | [23] không ghi sẵn con số; đây là số tính từ đường lắp |
| 3.1.4 | "[2] ... with the steering wheel released" | "on a Hyundai i30 with the front wheels lifted off the ground and the steering wheel released" | [2] nhận dạng ở lift-on và free-handle |
| 3.2.1 | "would integrate that offset and pull the steering wheel toward it" | "would then pull $T_s$ toward this false target" | nói rõ đại lượng bị kéo |
| 3.2.3 | "Nexteer C-EPS units deliver 40 to 95 N·m [20] to cover heavy parking loads [2]" | "The standard C-EPS of Nexteer delivers 40 to 95 N·m of assist [20], a capacity sized for high loads such as parking, where the largest assist torque is needed [2]" | đúng chữ "standard CEPS ... of assist" của [20], đúng ý [2] III.A |
| 3.3.1 | "high-grip, heavy-load design basis noted in [1]" | "according to [1], conventional assist characteristics are designed for high adhesion and full load" | đúng chữ [1]; từ cấm grip |
| 3.3.2 | "0.3 N·m provides a margin of 28.8 times" | "the thesis chooses 0.3 N·m, which is 28.8 times ..." | lựa chọn của luận văn |
| 3.3.2 | "establishes a single worst-case gain for compensator synthesis [2, III.D]" | "the largest loop gain does not change with speed, and the compensator can be designed for this single worst case, as in [2, III.D]" | [2] thiết kế ở trường hợp xấu nhất (đỗ xe) |
| 3.3.4 | "the unique intersection ... [24, 3.2, p. 63]" | thêm "unique because both characteristics are monotone" | đúng điều kiện ở tr. 63 |
| 3.3.4 | "Over-assist is therefore structural: no static map ..." | "Over-assist therefore cannot be removed by any static map whose slope is bounded by a finite $K_{max}$" | humanizer (câu kiểu châm ngôn) |
| 3.4.1 | "established precedent in EPS torque feedback [4,7]" | "used before in EPS torque loops, for the motor assist torque in [4] and for the steering torque in the vehicle comparison of [7]" | [4] dùng PID cho mô-men động cơ |
| 3.4.1 | "Kim and Song ... with a PI loop" | "... with a simple PI controller as the feedback law" | đúng chữ [7] |
| 3.4.1 | "PID suffices when plant dynamics are benign" | thêm "and the performance requirements are modest" | đủ điều kiện ở [24, tr. 1] |
| 3.4.1 | "bench results in [7] found lower tracking error from a frequency-domain lead–lag design" | "In the vehicle tests of [7], run at standstill with a disturbance observer in each loop, a lead–lag compensator also gave a smaller tracking error than PID" | [7] thử trên xe, không phải bench; cả hai có DOB |
| 3.4.2 | "is essential", "acts precisely as a load disturbance" | "matters even more", "acts as a load disturbance" | bỏ từ nói quá |
| 3.4.2 | "caps the initial impulse ... at $NK_p\Delta T_{s,m}$ [24, pp. 76-77]" | "limits its high-frequency gain to $NK_p$ [24, pp. 76-77], so a step moves $u_D$ by at most $NK_p\Delta T_{s,m}$" | [24] nói giới hạn độ lợi; bước nhảy là hệ quả |
| 3.5.1 | "matches production EPS software architecture" | "matches the usual structure of EPS controllers, in which the torque of auxiliary functions is added to the main assist torque ..." | đúng chữ [7] ("Generally ... added") |
| 3.7 | "static analysis confirmed" | "static analysis showed" | bỏ nói quá |
| nhiều chỗ | mệnh đề "-ing" gắn đuôi (enabling, forcing, generating, allowing, causing, making, giving) | viết lại bằng "so", mệnh đề chính | humanizer, rule D2 |

**Hình (ảnh tiếng Anh từ `relabel4.py`, đã sửa hai lỗi: chữ $T_{ref}$ bị cắt đầu ở Hình 3.5, vết dấu tiếng Việt dưới "Nonlinear C-EPS plant" ở Hình 3.6):** 3.1 `Fig_3_1_Plant.png` cuối 3.1.1 (câu dẫn "As Figure 3.1 shows"); 3.2 `Fig_3_2_Map_loop.png` sau đoạn mở 3.3; 3.3 `Fig_3_3_Map_60.png@11` sau đoạn Step 1 (câu dẫn ở đoạn mở 3.3.2 và "shaded area in Figure 3.3" ở Step 2); 3.4 `Fig_3_4_Ts_static_Map.png@8.5` sau đoạn sau (3.24) (câu dẫn chuyển lên đoạn đó để hình không để trống trang; câu "An analytical case ..." đổi thành "gives the size of this error"); 3.5 `Fig_3_5_PID.png` cuối 3.4.2; 3.6 `Fig_3_6_MapPID.png` sau (3.32). Chú thích theo ý bản Việt; chú thích Hình 3.4 dẫn Section 4.2.5 (nơi Bảng 4.2 cho K_max).

**Dựng:** `ch3_mix` 20 trang, các trang 81-92 %, trang cuối 45 %, 0 vấn đề; `check_repeat` chỉ còn cặp thuật ngữ và cặp giữa chú thích với thân bài. `luanvan_eng` 98 trang, 0 vấn đề (ch1-3 mix, ch4-6 gemini).

**Chờ người dùng:** bản Việt ‹43› ghi σ vận tốc 0.37-0.38 km/h "[23]" (nguồn không ghi sẵn số này); ‹47› [2] nhận dạng còn ở điều kiện nhấc bánh trước; ‹114› "[4,7] tiền lệ phản hồi mô-men" ([4] là vòng mô-men động cơ). Nhãn "Motor" ở Hình 3.2, 3.5, 3.6 vẫn treo như ch1, ch2.
