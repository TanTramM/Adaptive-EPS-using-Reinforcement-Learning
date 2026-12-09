# Chương 6 (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II). Nguồn nội dung: `viet/draft/ch6/ch6_mix.txt`.

## Hiện trạng (10/12/2026)

- Có `ch6_claude.txt/.docx/.pdf` (b1, 7 trang, 0 vấn đề, ~2 760 từ, các trang đầy 89-93 %). Chưa có `_gemini`, `_mix`.
- Viết lại theo ý, bỏ nhãn ‹n›. Giữ 6.1 (sáu nhóm kết quả và đoạn tóm lại), 6.2 (tám hạn chế, mỗi hạn chế một đoạn), 6.3 (năm hướng). Giữ mọi số, trích dẫn [2], [3], [8], [17], [20], [26], [28] và dẫn chéo mục (script so số: không mất số nào). Chương không có hình, bảng, phương trình mới (chỉ dẫn lại (3.24), (3.33)).
- Một chỗ đổi nhẹ: bản Việt viết "phân tích cân bằng tĩnh chứng minh"; bản Anh viết "shows" cho đúng mức dữ liệu hỗ trợ.

## Việc kiểm cho b3

- Mọi số trong 6.1 phải khớp bản b3 của ch4, ch5 (đặc biệt 4.24, 3.51, 6.54; 26.2, 6.0 %; 15.1 µs; 1 501 408 nhịp): nếu b3 đổi số ở chương nào thì sửa theo.
- Mục 6.2, 6.3 dẫn mục 3.2.1, 3.5.2, 3.5.3, 4.2.3, 4.2.5, 4.4-4.8, 5.1, 5.2: giữ số mục đúng khi b3 chương đó.
- Hướng thứ tư (RL) và dòng "[8, p. 163]", "[28, Section 1.1, p. 2]": kiểm trang tại `References/`.
- Hạn chế thứ tám nhắc "Simulink"; kiểm cùng cách gọi với ch5 (MIL, PIL, HIL).
- Humanizer chạy ở b3.

## b3 `ch6_mix` (10/12/2026 01:44, khung THESIS)

Nền `ch6_gemini.txt`; script `mix6.py` trong scratchpad (23 chỗ) và 2 chỗ humanizer. `ch6_mix.txt/.docx/.pdf`: 6 trang, các trang đầy 89-93 %, trang cuối 81 %, 0 vấn đề. Không số nào của bản Gemini bị mất.

### Đã kiểm
- Mọi số của chương có trong ch2-ch5 bản mix (so tự động); riêng 9.5 % và 13.9 % là làm tròn của 9.53 % và -13.94 % (ch4 mục 4.4, 4.5); 150, 163 là của [8].
- [3] Mehrabi: tr. 12 (bản PDF tr. 32) có cảm biến tốc độ xe trong hệ EPS; Chương 4 là mô hình tay 3D thần kinh-cơ; Mục 5.4 "Driver-Specific EPS Characteristic Curves" với bốn nhóm người lái theo tuổi và giới. [8] Lee 2018: Mục 5 là HILS (CarMaker và phần cứng); tr. 163 (bản PDF tr. 7) cho lực thanh răng danh định 50-150 % với điều khiển trượt thích nghi. [28] Sutton-Barto mục 1.1, tr. 2: định nghĩa học tăng cường. [20] Nexteer 40-95 N·m (ch3).
- Ý diễn giải khớp ch4: 26.2 % → 6.01 % khi $T_f=0$; 81 % ở đoạn bão hòa 9-10 s; $T_d$ 23.3 ms sát biên 20 ms; ngưỡng hòa 3 %; trần nhiễu loạn 2 (ch4 gọi "perturbation cap of 2", Gemini gọi "acceptance ratio of 2" nên đã đổi tên cho khớp).

### Bảng thay đổi so với `_gemini`
| Chỗ | Gemini | Mix | Lý do |
|---|---|---|---|
| 6.1 mở | "spanned the complete workflow ... delivering" | hai câu thường | nói quá |
| 6.1 thứ nhất | "Every equation ... explicitly flagged" | "The equations cite their sources ... marked" | nói quá |
| 6.1 thứ ba | "pinpointing ... dominant driver" | "causes most of it" | nói quá, giữ đúng mức ch4 |
| 6.1 thứ tư | "these rankings held" | "changed little" | khớp ch4 4.8 |
| 6.1 thứ năm | "public dry-road recordings", "confirming the necessity" | "public road recordings", nêu số | trang JKK không ghi đường khô; nói quá |
| 6.1 thứ sáu, đoạn cuối | "executed reliably", "Relative to", "outperform" | "ran", "Compared with", "track better" | nói quá, rule C9 |
| 6.2 | "instead of" (4 chỗ), "grip", "dry pavement", "acceptance ratio of 2" | viết lại, "friction", "road assumed dry", "perturbation cap of 2" | rule D4, từ cấm, nguồn |
| 6.3 | "follow directly", "demonstrated steadier tracking", "promising", "road grip" | "follow", nêu đúng điều [8] làm, "one candidate", "road friction" | nói quá, từ cấm |
