# Abstract (bản tiếng Anh)

Quy tắc: `Documents/Shared/quytac/QuyTac_LuanVan.md` (Phần II, mục 7-8).

## Hiện trạng (10/12/2026)

- Có `abstract_claude` (b1), `abstract_gemini` (b2), `abstract_mix` (b3, 248 từ, nền là bản Gemini; `luanvan_eng` ghép `abstract_mix`).
- Việc đã làm ở b3: kiểm khẳng định với ch4 (3.5-6.5 lần = 3.51, 4.24, 6.54; MapPID êm hơn PID ở cả ba kịch bản, kém chính xác hơn ở WEAVE, ngang STEADY, tốt hơn SLIP) nên "less accurate in one" đúng.

## Các chỗ sửa so với `abstract_gemini`

| Gemini | Mix | Lý do |
|---|---|---|
| "assist map ... with a lead–lag compensator" | "..., followed by a lead–lag compensator" | khâu bù mắc nối tiếp sau bản đồ (mục 3.3) |
| "It pulls ..." | "The branch pulls ..." | đại từ rõ chủ thể |
| "match the tire and vehicle-body dynamics" | "agree with" | không nói quá |
| "quieter across all three but less accurate in one" + dấu chấm phẩy | tách câu | humanizer, một ý một câu |
| "so the motor over-assists and the wheel feels too light" | bỏ vế sau | giữ ≤ 250 từ |

## Việc còn lại
- 15.1 µs, 0.025-0.029 g chưa kiểm với `Result/` (số từ bản Việt; chương 5 chưa viết lại).
- Bản Việt gọi "Map thuần (chỉ bản đồ)" nhưng Map có khâu bù: hỏi người dùng có sửa bản Việt không.

## Humanizer (10/12/2026, chạy skill đầy đủ)
- Rà §1-§26: không còn not X but Y, closer, triad, gạch dài, bold. Chỉ sửa 2 chỗ: "three new scenarios" thành "three held-out scenarios"; "quieter in all three" thành "quieter in every case" (bỏ tham chiếu mơ hồ "all three"). 248 từ, check_repeat sạch.

## Kiểm số với kết quả gốc (10/12/2026)
- 15.1 µs: ĐÚNG. `PIL/results/rt_ecu/PIL_RT_summary_s99999.csv`, cột Ctrl_max_us, chín lần chạy chính: Map 10.64, PID 6.90, MapPID 15.07 µs (lớn nhất 15.07 làm tròn 15.1; trung bình 10.1 / 6.8 / 14.5 khớp Bảng 5.4 bản Việt). 15 lần chạy, 1 501 408 nhịp, 0 nhịp lỡ (Chip_deadline_miss). Chu kỳ 1 ms nên khoảng 1.5 %.
- Cùng thứ tự sai số bám: ĐÚNG. `PIL/results/PIL_ranking_s99999.csv`: ở chế độ pil, thứ tự E_RMS của STEADY, SLIP, WEAVE trùng MIL (SameAsMIL = 1 cả 12 hàng trừ mil_delay1ms cũng bằng 1).
- 0.025 đến 0.029 g: ĐÚNG. `Result/Verification/RealData/GolfB/GolfB_compare.csv`, cột ay_err_rms_0p1_0p4g_ms2 chia 9.80665, model fit (độ cứng nhận dạng), bốn cách chia S0-S3: 0.0289, 0.0271, 0.0262, 0.0246 g, tức 0.025 đến 0.029 g. Thông số luận văn: 0.044 đến 0.051 g (không đưa vào abstract).
- Lưu ý: bản `rt` (không ECU) cho 4.68 / 8.56 / 12.86 µs; số trong abstract và Bảng 5.4 lấy từ `rt_ecu` (đường chạy có khung ECU). Khi viết ch5 phải ghi rõ cấu hình nào.
