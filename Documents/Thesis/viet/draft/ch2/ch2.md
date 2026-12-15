# Kế hoạch: Chương 2

Nguồn: `ch2.txt` (sửa ở đây). `ch2.docx`, `ch2.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch2`.

## Đề mục
- CHƯƠNG 2. CƠ SỞ LÝ THUYẾT
- 2.1. Cấu tạo hệ thống lái trợ lực điện cột lái
- 2.2. Động lực học cột lái
- 2.3. Mô hình lốp và mô-men phản lực mặt đường
- 2.3.1. Góc trượt và tải trọng tĩnh của bánh xe
- 2.3.2. Lực ngang theo công thức Magic Formula
- 2.3.3. Vệt khí nén và cánh tay đòn hiệu dụng
- 2.3.4. Mô-men phản lực mặt đường
- 2.4. Mô hình động lực học ngang một vết
- 2.5. Mô-men lái mong muốn của người lái
- 2.6. Bản đồ trợ lực và khâu bù sớm – trễ pha
- 2.7. Bộ điều khiển PID
- 2.7.1. Cấu trúc cơ bản
- 2.7.2. Các cải tiến khi triển khai thực tế
- 2.8. Kết luận chương

## Hình và bảng
- Hình 2.1: Sơ đồ cơ khí của cột lái
- Hình 2.2: Hình chiếu bằng của bánh trước
- Bảng 2.1: Mô-men vô-lăng lý tưởng mà người lái ưa thích (N·m), lấy từ Bảng 4 của [13]

## Ghi chú
Cơ sở lý thuyết từ tài liệu đã công bố; phần của luận văn ở Chương 3 và 4. Công thức có số phương trình và trang của nguồn, đã kiểm ở bản gốc trong `References/`.

## Việc còn lại
- Hình 2.2 vẽ mũi tên F_yf ngược chiều khi alpha_f > 0 (phải hướng về phía bánh đang chỉ); cùng ảnh với `Figures/main/Fig_3_Tire_force.png`. Sửa sau khi thầy xem.
- Nhãn "Motor" còn trong Hình 1.1, 2.1 và sơ đồ vòng kín Chương 3 (thuật ngữ đang dùng là "động cơ").

## Sửa theo góp ý thầy 11/12 (11/12/2026 14:58)

- "vệt lốp" (8 chỗ); Hình caster dời lên đầu 2.3.3 (Hình 2.3, thêm câu ‹32a›, bỏ ‹42›); hình cánh tay đòn thành Hình 2.4, đặt cuối 2.3.4; bỏ Hình 2.5 và đoạn ‹62q›-‹62t›.

## Sửa theo chỉ tiêu 1.7 và gộp hình (11/12/2026 15:42)

- Gộp hình bánh xe nhìn từ bên cạnh (vẽ mới, `tools/make_fig_thesis_ch2_tire.py`) với hình cánh tay đòn thành Hình 2.3 (a), (b), (c), đặt sau (2.12) ở 2.3.3; thay ‹32a› bằng ‹32b›-‹32d› (mô hình lông bàn chải [17, tr. 93-94]); ‹33›, ‹39› dẫn "Hình 2.3b và 2.3c".
- Hình caster thành Hình 2.4, đặt sau (2.13) ở 2.3.4, thêm ‹42›; bỏ "Hình vẽ bằng MATLAB" trong chú thích.
- Bảng 2.2 dời lên trước ‹62n› để không trống trang.
