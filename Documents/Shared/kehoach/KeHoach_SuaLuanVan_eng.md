# Kế hoạch sửa bản tiếng Anh theo phản biện và các lần chạy R0-R6

Lập 10/12/2026 15:45 (khung OVERALL), theo yêu cầu "làm tương tự cho bản tiếng Anh". Đây là bản song song với `KeHoach_SuaLuanVan_viet.md` (cùng thư mục). Trạng thái: CHƯA SỬA GÌ, chờ người dùng duyệt và chốt mục 5.

## 0. Phạm vi, nguồn, nơi sửa

- Bản sửa: `Documents/Thesis/eng/`. Bản `luanvan_eng` dựng từ `eng/draft/chN/chN_mix.txt`, `eng/draft/abstract/abstract_mix.txt` và `eng/draft/others/others.txt` bằng `tools/build_thesis.py --lang eng --docs --only others,luanvan`. Mọi sửa vào `_mix`. Không sửa `_claude`, `_gemini` (quy tắc b3).
- Số mục, bảng, phương trình của bản Anh trùng bản Việt, nên bảng sửa theo chương dưới đây khớp từng dòng với kế hoạch bản Việt. Hình đánh số khác tên file (bản Anh: Figure 4.2 STEADY, 4.3 SLIP, 4.4 thang bám, 4.5 WEAVE), nhưng không hình nào phải đổi do lần chạy.
- Số liệu: như kế hoạch bản Việt, mục 1 (bảng R1-R6) và đoạn số có sẵn ngay sau bảng (lần chạy $T_f=0$, thời gian giữ: 5.9 % khi giữ 4 s, 11.1 % khi giữ 3 s). Không lặp lại ở đây.
- Cách viết: theo `QuyTac_LuanVan.md` Phần II. Câu mới viết thẳng bằng tiếng Anh theo ý của mục, không dịch từng câu từ bản Việt đã sửa. Giữ câu chữ Gemini ở phần không đổi; chỉ viết lại câu hoặc đoạn có nội dung đổi. Từ cấm: we, our, us, here, now, just, very, quite, whereas, rather than, boost, serves as, Consequently; không gạch dài. Sau khi sửa, chạy humanizer trên các đoạn đã viết lại, chạy `tools/check_repeat.py`, và ghi bảng các chỗ sửa vào `eng/draft/chN/chN.md`.

## 1. Khác biệt riêng của bản Anh so với bản Việt

Phần lớn câu của bản Anh trùng ý bản Việt. Bốn chỗ dưới đây nói mạnh hơn bản Việt, nên phải sửa thêm (ngoài các việc do lần chạy):

| Chỗ | Bản Anh hiện viết | Bản Việt tương ứng | Sửa |
|---|---|---|---|
| Abstract | "Compared with PID alone, it was quieter in every case but less accurate in one." | "cho độ ồn thấp hơn nhưng không bám tốt hơn một cách nhất quán" | Viết theo ý bản Việt, thêm lý do của R1 (xem mục 2) |
| 1.8, ý 1 | "preserving the dry-road map and lead–lag compensator" | "giữ nguyên bản đồ cùng khâu bù" | Map được giữ nguyên về phần mềm, cảm giác tĩnh trên đường khô thì không (T2) |
| 1.8, ý 3 | "supports the credibility of the simulation comparison by checking the tire–body equations" | "củng cố độ tin cậy ... xác thực một phần" | Nói rõ chỉ xác thực một phần, và độ cứng nhận dạng phụ thuộc kênh đo (R6) |
| 5.2.4, đầu đoạn kết luận | "Running the controllers on the microcontroller does not change the comparisons of Section 4.7" | "Các kết luận so sánh ở mục 4.7 vẫn được bảo toàn" | Thêm "on this bench, within the measured delay"; nối với kết quả trễ 2-10 ms (R3) |

## 2. Sửa theo chương

Cột "Nguồn" trỏ mục 1 của kế hoạch bản Việt (R1-R6, Friction, Hold) hoặc mã việc T của `KeHoach_SuaPhanBien_eng.md`.

### Abstract (`abstract_mix.txt`)

| Câu hiện có | Sửa | Nguồn |
|---|---|---|
| "MapPID cut the tracking error of Map by 3.5 to 6.5 times, though the assist torque grew noisier." | Giữ bội số. Thêm vế: most of the gap comes from integral action offsetting column friction and the slope-limited part of the map; the share caused by falling friction is smaller | Friction, T1 |
| "Compared with PID alone, it was quieter in every case but less accurate in one." | Thay: lower assist-torque noise in the three test scenarios but no consistent tracking advantage; the lag in fast steering traces to the smaller gains of its PID branch | R1, T1 |
| "On a microcontroller, all three met the 1 ms sampling period ... with the same error ranking." | Thêm: at the delay measured on the bench | T11 |
| "Dry-road data from one car agree with the tire and vehicle-body dynamics (... after cornering-stiffness identification)." | Thêm: the lateral-acceleration and yaw-rate channels of the car disagree in scale, so the identified stiffness depends on the channel used | R6 |

Abstract vẫn một đoạn, không quá 250 từ, không phần trăm mới (quy tắc trang đầu). Abstract hiện đã khoảng 248 từ, nên thêm ý nào phải bớt chữ ở câu khác (ví dụ rút câu mở đầu về độ dốc map và câu Golf). Kiểm số từ sau khi sửa.

### Chapter 1

| Mục | Sửa | Nguồn |
|---|---|---|
| 1.8, ý 1 | Bỏ "preserving the dry-road map"; nói map được giữ nguyên trong phần mềm, còn cảm giác tĩnh do bảng mục tiêu quyết định | T2 |
| 1.8, ý 2 | Thêm: the gap to Map mainly reflects friction compensation and slope clipping; the difference from PID depends on the scenario and traces to PID gains, the map branch, and assist-limit episodes | R1, R5, Friction |
| 1.8, ý 3 | Như mục 1 ở trên | R6 |

### Chapter 3

| Mục | Sửa | Nguồn |
|---|---|---|
| 3.1.2 và Table 3.2 (dòng $c$) | Thêm một câu dẫn tới độ nhạy theo $c$ ở 4.8 | R4 |
| 3.2.3 | Thêm: the low limit at 20-25 km/h follows from $a_{y,max}<0.4$ g; its effect on the metrics is examined in 4.8 | R5, T8 |
| 3.5.2, đoạn "saturation acts only in transients" | Thêm: these transients carry most of the whole-scenario error (Sections 4.4, 4.5) | R5 |
| 3.5.3 | Thêm câu T2: the target table does not match the slope-limited map, so the PID branch adds assist on dry roads and MapPID's static feel equals that of PID | T2 |

### Chapter 4

| Mục | Bản Anh hiện viết | Sửa | Nguồn |
|---|---|---|---|
| 4.2.3 | Acceptance test with 1 ms extra delay | Giữ; thêm câu dẫn tới kết quả 2-10 ms ở 4.8 | R3 |
| 4.2.5, đoạn cuối | "The 26.2 % figure is therefore the offset of a transient that is still decaying at the window" | Giữ; thêm: holding 3 s and 4 s leaves 11.1 % and 5.9 % (noise-free); with $c$ = 30, 300, 1000 s/rad, $e_{rel,max}$ is 6.0, 55.5, 75.1 %. Map misses the gate because of the 2 s hold and the friction model, not the map itself. Không chọn lại Map | R4, Hold, T5 |
| 4.4, đoạn bão hòa | (ước lượng 0.110 N·m khi bỏ đoạn bão hòa) | Thêm số kiểm chứng: flat 40 N·m limit gives 0.112 N·m for both; removing only the 20-25 km/h dip gives 0.152 N·m | R5 |
| 4.5, đoạn vũng nước | "the assist is briefly too small while the integrator recharges ... (no separate experiment was run to isolate this mechanism)" | Thay bằng R2: at 87 s the integrator completes 90 % of its change within about 0.06 s while the command sits at the limit for about three quarters of the rise; at 66.5 s the peak comes after 1.2 s and the mechanism stays open; removing dry friction nearly doubles both peaks | R2 |
| 4.5, câu tổng SLIP | "MapPID cuts Map's $E_{RMS}$ by 3.51 times" | Thêm: about half of the PID and MapPID error in SLIP falls in limit episodes (flat limit: 0.106 and 0.104 N·m) | R5 |
| 4.6, đoạn đầu | "a central dead zone combined with a steep map slope ..." | Thay bằng cơ chế ma sát đổi dấu khi vận tốc cột lái đảo chiều; số $T_f=0$: on-center +9.6 % → −0.2 %, dry lane change −76.6 % → −24.3 % | T4, Friction |
| 4.6, đoạn cuối | "No dedicated test isolated why MapPID trails PID in WEAVE." | Thay bằng R1: with the map disabled ($M=0$), MapPID's WEAVE error rises a further 1.9 % and sits 13.0 % above PID, so the lag comes from the lower PID gains ($K_p$ 2.08 against 2.90), not from the map branch | R1 |
| 4.7, đoạn đầu | "cuts Map's tracking error $E_{RMS}$ by 4.24 times ... 6.54 times" | Thêm tách nguồn sai số: with $T_f=0$ the ratios fall to 3.46, 2.32, 3.38; friction-induced offsets read from the stair windows (−1.5, −6.4, −13.9 %) and the puddle | T3, Friction |
| 4.7, đoạn so với PID | "matches ... trims it modestly in SLIP, and trails in WEAVE" | Thêm nguyên nhân: SLIP advantage from the map branch (13 % worse without it) and it shrinks to a tie (−2.0 %) without the limit; WEAVE lag from gains | R1, R5 |
| 4.8 | Sensitivity to the vehicle parameters | Thêm phần độ nhạy theo giả thiết mô hình và Table 4.8 ($c$, trễ, trần), theo V1 của bản Việt | R3, R4, R5 |
| 4.9 | Chapter conclusion | Sửa theo các ý trên | tổng hợp |

### Chapter 5

| Mục | Bản Anh hiện viết | Sửa | Nguồn |
|---|---|---|---|
| 5.1.3 | Joint two-channel fit, 64 300 and 75 700 N/rad | Thêm: yaw-rate-only fit gives 51 400 and 50 000 N/rad; adding a scale factor $k_a$ on $a_y$ gives $k_a$ 0.85-0.92 and 71 500, 80 300 N/rad; every fit and split yields 28-52 % of the thesis stiffness | R6 |
| 5.1.4, đoạn hồi quy | "the thesis parameters overpredict $a_y$ by roughly 18 %" | Thêm: scaled by $k_a$, the thesis set still gives 23.7-27.6 % NRMSE on $a_y$ against 16-22 % for refitted sets; on $\gamma$ it is close to the yaw-only fit (8.2-11.7 % against 7.3-9.1 %) | R6, T10 |
| 5.1.5 | "overpredict lateral acceleration by roughly 18 % and do not describe this specific car" | Giữ kết luận, đổi căn cứ: stiffness and understeer gradient ($K_{us}$ 0.99 against 1.31-2.13 deg/g) differ under every fit; part of the $a_y$ gap is the sensor scale | R6 |
| 5.2.1 | "the thesis classifies this test as PIL" | Thêm: real-time loop with an asynchronous serial link, unlike lockstep PIL; baud, compiler, optimization level nếu lấy được từ `PIL/` | T11 |
| 5.2.4, đoạn kết luận | "does not change the comparisons of Section 4.7" | Như mục 1 | R3 |
| 5.2.4, đoạn cuối | "remain valid strictly inside the measured test-bench delay band ... do not generalize to longer latencies" | Thêm kết quả MIL 2-10 ms: $\rho_{delay}\le1.45$, $R$ ranking unchanged, but the $S$ gap between MapPID and PID on CALIB widens from 8 ms | R3 |
| 5.3 | Chapter conclusion | Sửa theo 5.1.5 và 5.2.4 | |

### Chapter 6

| Mục | Sửa | Nguồn |
|---|---|---|
| 6.1 "Third" | Thêm độ nhạy theo $c$ và thời gian giữ | R4, Hold |
| 6.1 "Fourth" | Thêm nguồn sai số của Map, nguyên nhân khác biệt MapPID và PID, vai trò của trần | R1, R5, Friction |
| 6.1 "Fifth" | Thêm lệch thang hai kênh đo | R6 |
| 6.1 "Sixth" | Thêm trễ 2-10 ms trong MIL | R3 |
| 6.1 đoạn tổng | Thêm: the advantage over Map lies mostly in friction and slope compensation | Friction |
| 6.2 "First" | Bỏ "Smoothing factor $c=100$ s/rad ... was fixed without a sensitivity sweep", thay bằng kết quả R4; còn lại: stiction not modeled, hunting and solver behavior at large $c$ not checked | R4 |
| 6.2 "Fifth" | Thêm số R5 | R5 |
| 6.2 "Seventh" | Viết lại: WEAVE lag isolated (gains); 87 s spike coincides with the limit; open: the 66.5 s mechanism and why PID and MapPID worsen in SLIP at $T_f=0$ | R1, R2 |
| 6.2 "Eighth" | Thêm: MIL with up to 10 ms delay keeps the $R$ ranking; real ECU latency with other tasks untested | R3 |
| 6.2 | Thêm giới hạn T14 nếu V4 đồng ý | T14 |
| 6.3 "Third" | Phép thử $M=0$ đã làm: thay bằng hệ quả (CALIB with sine periods shorter than 1 s to retune PID gains); đổi số hướng nếu cần | R1 |

### Phụ lục, danh mục, `others.txt`

- Như bản Việt: bảng cửa sổ CALIB và mức STEADY hoặc bỏ câu hứa (T12); Appendix B ở mức thuật toán; thêm $k_a$ vào danh mục ký hiệu nếu dùng; tách hai nghĩa của $c$.
- Danh mục hình thức riêng của bản Anh: nhóm 4 của `KeHoach_SuaPhanBien_eng.md` (bìa, danh mục viết tắt, Table 4.5, 5.5, 5.6, tài liệu [6], [21], [30]).

## 3. Bảng mới

Table 4.8 cùng nội dung với Bảng 4.8 bản Việt, sinh từ cùng csv bằng cùng script (thêm tùy chọn ngôn ngữ cho tiêu đề cột). Bảng Golf bốn phép chia theo V3 của bản Việt.

## 4. Việc không do lần chạy

Như mục 4 kế hoạch bản Việt (T6, T7, T9, T12, T13, T15, T16, nhóm 4), áp cho `_mix` của bản Anh.

## 5. Cần người dùng chốt

- V1-V4 của kế hoạch bản Việt áp chung cho hai bản (vị trí phần độ nhạy, Tóm tắt và Abstract, bảng Golf, phạm vi).
- **E1. Thứ tự.** (a) Sửa bản Việt xong rồi mới sửa bản Anh theo cùng nội dung; (b) sửa hai bản song song theo từng chương. Đề xuất (b): mỗi chương sửa bản Việt trước rồi bản Anh ngay, để số và lập luận khớp, và kịp hạn 14/12.
- **E2. Cách viết.** (a) Sửa thẳng `_mix`, chỉ viết lại câu hoặc đoạn có nội dung đổi, rồi humanizer trên các đoạn đó; (b) chạy lại ba bước b1-b3 (Claude, Gemini, mix) cho các đoạn đổi. Đề xuất (a), vì phần đổi nhỏ so với cả chương và không đủ thời gian cho ba bước.
- **E3. Abstract.** Có thêm câu lệch thang hai kênh đo của Golf vào Abstract không, hay chỉ để ở Chương 5 và 6? Đề xuất chỉ để ở Chương 5 và 6, giữ Abstract dưới 250 từ.

## 6. Thứ tự làm (sau khi chốt)

1. Sinh Table 4.8 (hai ngôn ngữ) từ csv.
2. Theo E1: từng chương ch4 → ch3 → ch5 → ch6 → ch1 → Abstract.
3. Quét từ cấm, `check_repeat.py`, humanizer trên đoạn đã viết lại; ghi bảng chỗ sửa vào `chN.md`.
4. Dựng lại `luanvan_eng`, kiểm PDF (dẫn chéo, bảng, chú thích không tách khỏi bảng, số trang).
5. Ghi nhật ký; commit khi được bảo.
