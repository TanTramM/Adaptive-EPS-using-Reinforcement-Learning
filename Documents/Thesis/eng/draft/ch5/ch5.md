# Chương 5 (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II). Nguồn nội dung: `viet/draft/ch5/ch5_mix.txt` (5.1 và 5.2 đã gộp trong một file; hai thư mục `ch5_1`, `ch5_2` của bản eng để trống, chưa dùng).

## Hiện trạng (10/12/2026)

- Có `ch5_claude.txt/.docx/.pdf` (b1, 12 trang, 0 vấn đề, các trang đầy 82-93 %). Chưa có `_gemini`, `_mix`.
- Viết lại theo ý, không bám câu bản Việt, bỏ nhãn ‹n›. Giữ đề mục 5.1.1-5.1.5, 5.2.1-5.2.4, 5.3, Bảng 5.1-5.6, mọi số liệu (kiểm tự động: không số nào của bản Việt bị mất, trừ độ rộng hình), trích dẫn [29], [31], [32], dẫn chéo mục 2.x, 3.x, 4.3, 4.7 và (4.10), (4.12).
- Không có phương trình đánh số trong chương.

## Hình cho b3 (chưa chèn)

| Hình | Vị trí chèn | Ảnh gốc |
|---|---|---|
| 5.1 Golf VII, đoạn 30 s | cuối 5.1.4, sau đoạn "Figure 5.1 shows" | `viet/draft/ch5/Hinh_XacThuc_Golf.png` (14.0 cm) |
| 5.2 Cấu trúc hệ thử | sau đoạn "On the test setup, the microcontroller plays the role" | `Hinh_PIL_CauTrucECU.png` (12.6 cm) |
| 5.3 Bố trí thực tế | sau đoạn "The C code for the microcontroller" | `STM32_PIL.jpg` (4.8 cm) |
| 5.4 Đường đi của một lệnh, trễ D | sau đoạn "Data flow in both directions" | `Hinh_PIL_HaiLuong.png` (12.6 cm) |
| 5.5 Hiệu mô-men trợ lực MapPID, WEAVE | sau đoạn "Compared with MIL without delay" | `Hinh_PIL_SaiLechVongKin.png` (12.6 cm) |

Chữ trong ảnh có thể còn tiếng Việt; kiểm và relabel khi chèn. Chú thích bản Việt nằm trong `ch5_mix.txt` (dòng `[Hình 5.n: ...]`).

## Chỗ khác bản Việt, và việc kiểm cho b3

- Chú thích Bảng 5.6: bản Việt chỉ nói Δ là độ lệch của RT so với MIL có trễ; bản Anh thêm "the MIL columns are the runs without delay". Suy ra từ số: 1.0589/1.0579 = +0.09 %, không phải +0.02 %, và đoạn văn nêu "0.09 đến 5.5 % so với MIL không trễ". Kiểm lại với `PIL/results/` trước khi giữ.
- Bản Việt dùng dấu trừ "−" trong Bảng 5.6 và số âm; bản Anh dùng dấu gạch nối ASCII.
- Bản Việt ‹59› nói chip dùng "số thực dấu phẩy động độ chính xác đơn"; bản Anh giữ ý này.
- Kiểm số liệu Bảng 5.1-5.6 và các số trong văn bản với dữ liệu gốc (`PIL/results/`, kết quả nhận dạng Golf); kiểm [29], [31], [32] (nhóm JKK, thông số Golf VII).
- Mục 5.2 có kế hoạch "04/12 quyết định giữ hay bỏ 5.2" trong `viet/draft/ch5/ch5_2/ch5_2.md`; bản Anh viết đủ cả 5.2 theo bản Việt hiện hành, nếu bỏ 5.2 thì viết lại mở đầu và 5.3.
- Humanizer chạy ở b3.

## b3 `ch5_mix` (10/12/2026 01:41, khung THESIS)

Nền `ch5_gemini.txt`; script `mix5.py` (30 chỗ sửa và chèn hình) rồi `mix5b.py` (6 chỗ humanizer) trong scratchpad; dời Hình 5.2 xuống sau đoạn phần cứng để trang 6 không hở. `ch5_mix.txt/.docx/.pdf`: 12 trang, các trang đầy 84-93 %, trang cuối 58 %, 0 vấn đề. Không số nào của bản Gemini bị mất (so tự động).

### Đã kiểm tại nguồn
- Bảng 5.4, 5.5, 5.6 và mọi số trong 5.2: đúng với `PIL/results/rt_ecu/` (`PIL_RT_summary`, `_same_input`, `_saturation`, `_vs_MIL` `_s99999.csv`, `PIL_ecu_sil_error.csv`): 1 501 408 nhịp, 0 nhịp lỡ; 15.1 µs, 17.4 µs; 19 trên 882 009 bước, lớn nhất 3.5 ms; dùng lại mẫu 1.6-2.6 %; 4.6e-12, 1.3e-6, 1.4e-3 (0.015 % của 9.41 N·m), 8.4e-7, 9.3e-4, Map 18 nhịp biên dương; trễ 2.47 ms = 0.50 + 0.01 + 1.47 + 0.49; hai lần chạy bị chạy lại (hai file `_rejected1`). Bảng 5.4 lấy từ thư mục `rt_ecu` (thư mục `rt` cũ cho 4.68/8.56/12.86 µs, không dùng).
- Chú thích Bảng 5.6 "cột MIL là bản không trễ" đúng. Thứ hạng và hai lần chạy lặp SLIP (1.7 %, 1.9 %) đúng.
- 5.1: Bảng 5.1-5.3, 0.28/0.48 m/s², độ dốc 1.03/1.18/0.91/0.99, bốn cách chia 0.025-0.029 g và 0.044-0.051 g, độ nhạy ≤ 0.15 điểm (thực 0.14), 40/47 %: đúng với `Result/Verification/RealData/GolfB/`. 0.77-0.82 và 9-26 % số 0 ở kênh yaw: đúng với `GolfB_channels.txt` (8899/35 766 … 360/3 864). Đoạn 30 s của Hình 5.1: chạy lại script MATLAB in ra Dr002 62A, 37-79 km/h, 0.36 g, 0.200 m/s².
- [29] trang JKK: Golf VII Variant 1.4 TSI, ghi mỗi 10 ms, Dr001-Dr003 là người lái chuyên nghiệp; "naturalistic driving"; KHÔNG ghi tình trạng mặt đường, không có thông số xe. [31] auto-data: 2635 mm, 1293 kg. [32] ADAC: 2620 mm, 1357 kg (EU).

### Bảng thay đổi so với `_gemini`
| Chỗ | Gemini | Mix | Lý do |
|---|---|---|---|
| 5.1.1 | "public road measurements ... ordinary dry-road driving" | "public data set ... naturalistic driving"; thêm câu bộ dữ liệu không công bố thông số xe và tình trạng mặt đường | trang [29] không nói đường khô hay đường công cộng |
| 5.1.2 | "verified to match ... identically" | "agrees ... to rounding error" | sai lệch thực 1e-15 |
| 5.1.3 | "curb mass plus driver ... drawn from specifications" | m, L đặt từ phiên bản gần nhất, khối lượng cộng người lái và thiết bị; "road is taken as dry" | 1380 kg không có trong nguồn, là giá trị giả định |
| 5.1.3 | "represent ... potentially absorbing", "confirming insensitivity" | "are effective values ... may include", "depend little" | nói quá |
| 5.1.4 | "confirming that tire slip cannot be omitted", "due to an internal mismatch" | nêu số, "points to a mismatch" | nói quá; nguyên nhân chưa xác định |
| 5.1.4 | "representative ... confirms ... tracks closely" | "Figure 5.1 shows ..." | đoạn chọn theo luật, không phải đại diện |
| 5.1.5 | "On dry pavement", "corroborate", "demonstrate ... indispensable", "on dry roads" | bỏ "dry", "support", "is also needed", "road assumed dry" | như trên |
| 5.2 | "Beyond plant fidelity", "proofs", "leaves ... intact ... noise flip", "aligning with", "prove consistent", "instead of substituting" | viết lại thường | nói quá, từ cấm |
| 5.3 | "Dry-road", "corroborate", "confirming", "executed reliably", "confirms numerical fidelity" | "Road measurements", "support", "so", "ran", câu nêu đúng điều đã đo | nói quá |
| Humanizer | 5 mệnh đề -ing, "relative to" | tách câu, "compared with" | rule C9, D2 |

### Hình (đã chèn)
| Hình | File | Cách làm |
|---|---|---|
| 5.1 | `Fig_5_1_Golf.png` | chạy lại `tools/make_fig_thesis_5_1.m` (bản chép trong scratchpad, nhãn Anh, không ghi đè `GolfB_S0_slopes.csv`) |
| 5.2, 5.4, 5.5 | `Fig_5_2_ECU.png`, `Fig_5_4_Timing.png`, `Fig_5_5_Diff.png` | chạy lại `tools/make_fig_thesis_pil_ecu.m` với nhãn Anh; hình 5.4 trục dưới ghi "Chip" cho khỏi đè đường |
| 5.3 | `Fig_5_3_Board.jpg` | ảnh gốc, thay ba ô chú thích tiếng Việt bằng tiếng Anh (Pillow) |

### Câu hỏi cho bản Việt (chưa sửa)
- ‹1›-‹2›, ‹53›, ‹57›, ‹123›: bản Việt ghi "đường khô" như sự kiện; trang JKK không ghi tình trạng mặt đường. Đề nghị ghi "giả định đường khô ($\mu=1$)".
- ‹26›: 1380 kg không trùng nguồn nào (auto-data 1293, ADAC 1357 kg); câu hiện nói đúng là đã cộng người lái và thiết bị, nên giữ nhưng có thể nêu rõ là giá trị giả định.
