# Script phụ chép vào git để làm tiếp trên máy khác (2026-11-27, khung GOLF_B chép)

Hai file dưới đây trước đó chỉ nằm ngoài git (thư mục tạm của phiên chat và `scratch/`). Chép nguyên văn, không sửa.

| File | Dùng làm gì | Khung gốc | Lưu ý khi chạy ở máy khác |
|---|---|---|---|
| `make_ch6_standalone.py` | sinh `Documents/Thesis/Verification/chuong6_xacthuc.txt` từ nguồn `Documents/Thesis/draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt` | VERIFY_P2 | sửa biến `R` (đường dẫn gốc repo đang ghi cứng) |
| `board_run.m` | đo thời gian mỗi bước của `Model_<Ctrl>_PIL` ở ba chế độ sil_d, sil_s, pil trên board | PIL_SIM | chép vào `scratch/` rồi chạy (script tính đường dẫn từ đó); cổng COM3 ghi cứng |
