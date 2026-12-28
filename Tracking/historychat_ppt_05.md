# Nhật ký khung PPT phần 05 (Chạy thêm, slide 20-22)

## TRẠNG THÁI HIỆN TẠI
Phần 05 dựng xong: `Documents/Thesis/viet/thuyet_trinh/05_ChayThem/` (pptx, pdf, _loinoi.md), 3 slide, không bìa. Mã: `tools/ppt_baove/part_05.py` (chép helper từ build_v3.py, lời nói nằm trong mã, không đọc từ kế hoạch vì không được sửa kế hoạch). Chưa soát bằng PowerPoint thật.

### Lượt 1 (18/12/2026, cloud, CompanyMachine)
Tân chia mỗi phần một thread, phần 05 = slide 20-22. Đối chiếu số với luanvan.txt: Bảng 4.5, mục 4.6-4.8, Bảng 4.8, Bảng 5.3-5.4, mục 5.2.4 (đều khớp kế hoạch). Slide 20: biểu đồ cột (hình khối PPT) tỉ số E_RMS Map/MapPID 4.24/3.51/6.54 và 3.46/2.32/3.38 (T_f = 0) + ba dòng kiểm nguyên nhân (M = 0: +13.0 % so PID, K_p 2.08 vs 2.90; trần 40 N·m: −2.0 ± 1.9 %; trễ 10 ms: ρ_delay ≤ 1.45). Slide 21: biểu đồ cột Bảng 4.8 (9 biến thể × 3 bộ), đường nét đứt 10 %. Slide 22: Hình 5.1 + thanh NRMSE 20.6/35.2/67.5; Hình 5.3 + 3 dòng PIL (0 nhịp lỡ/1 501 408, 15.1 µs, tải 4.1 %, thứ hạng giữ qua 15 lần). Soát PDF bằng ảnh 110 dpi: sửa nhãn đè đường 10 % và chú thích đè chân biểu đồ ở slide 21, nhãn dòng cuối slide 22. Tiêu đề slide 22 rút còn "Dữ liệu xe thật và vi điều khiển". Kế hoạch giữ nguyên số cũ 25-27 (không sửa theo yêu cầu song song).
