# Kế hoạch và hiện trạng luận văn

File duy nhất ghi kế hoạch chung của luận văn (gộp 29/11/2026 từ dàn ý, tiến độ và kế hoạch góp ý cũ). Việc của từng chương ghi ở `draft/<thư mục>/<tên>.md`. Quy tắc viết ở `Tracking/CLAUDE.md`. Phản biện giả định: `PhanBien_LuanVan.md`.

## 1. Cấu trúc thư mục

```
Documents/Thesis/
  luanvan.txt / .docx / .pdf   bản duy nhất của cả luận văn (sinh ra, không sửa tay)
  KeHoach_LuanVan.md           file này
  PhanBien_LuanVan.md
  figures/                     hình và csv của luận văn
  draft/
    others/                    bìa, tóm tắt, danh mục, công trình, tài liệu, phụ lục, lý lịch
    ch1/ ch2/ ch3/ ch4/ ch6/   mỗi thư mục đúng bốn file: <tên>.md .txt .docx .pdf
    ch5/                       ch5.* (mở đầu và 5.3) cùng hai thư mục con ch5_1/ và ch5_2/ cùng cấu trúc
```

Dựng: `C:/Users/ADMIN/anaconda3/python.exe -I -X utf8 tools/build_thesis.py` (chỉ ghép `luanvan.txt`); thêm `--docs` để xuất Word, PDF từng thư mục và cả luận văn (cần Word, vài phút); `--only ch1,luanvan` để xuất một phần. Số tài liệu trong nguồn là số nháp (khối `refs` của `others.txt`), script đánh lại theo thứ tự trích.

## 2. Hiện trạng (29/11)

Bản sáu chương đầy đủ, khoảng 96 trang, Word 0 vấn đề. Đã làm theo góp ý: tên đề tài mới và họ Trầm; bỏ mục độ bền vững và hình rối; Chương 5 chỉ còn Golf và PIL chờ từng bước; Chương 1 viết lại (tình hình, khoảng trống, mục tiêu, phạm vi, phương pháp, đóng góp, cấu trúc); phản biện B1, B2, B3, B6, B9, B16 đã sửa chữ.

## 3. Góp ý buổi báo cáo 28/11 và việc còn mở

| Gói | Góp ý | Trạng thái | Nơi ghi chi tiết | Vào luận văn |
|---|---|---|---|---|
| K1 | Vi điều khiển chưa chạy thời gian thực, đo thời gian trên chip | chờ làm; quyết định giữ hay bỏ 5.2 ngày 04/12 | `PIL/docs/KeHoach_PIL.md` mục 11, `draft/ch5/ch5_2/ch5_2.md` | 5.2 |
| K2 | Phương pháp đánh giá, chênh lệch có ý nghĩa không | kế hoạch xong, chờ chốt | `Documents/Shared/KeHoach_DoNhay_K2K3.md` | thay mục 4.3 |
| K3 | Độ nhạy theo thông số xe, khoảng có nguồn | kế hoạch xong, chờ chốt | như trên | mục mới trước kết luận Chương 4 |
| K4 | Repo chia sẻ cho thầy | chưa làm: repo mới sinh bằng script từ danh sách file; không đưa `References/` (bộ JKK không giấy phép, PDF có bản quyền) và `Tracking/` | đây | Phụ lục B (đường dẫn, nếu muốn) |
| K5 | Chương 1 và các loại EPS | xong (chờ người dùng đọc) | `draft/ch1/ch1.md` | đã vào |

Các khung nộp bản lẻ viết đúng định dạng `ch*.txt`; khung THESIS ghép vào thư mục chương tương ứng.

## 4. Lịch

- 02/12: K2 nộp; 03/12: K3 (trưa), K1 (tối) nộp.
- 04/12: quyết định 5.2, ghép, viết lại Tóm tắt và Abstract, rà soát cuối, gửi thầy kèm repo (K4).
- 05-11/12 sửa theo thầy; 11/12 nộp quyển; 14/12 hạn cuối.

## 5. Việc người dùng

Các ô `[điền]` (xem `draft/others/others.md`); đơn đổi tên đề tài phải khớp tên mới; cho biết có đổi đề mục Chương 5, 6 theo mục lục duyệt 26/11 không.

## 6. Mục lục duyệt ngày 26/11 (tham chiếu)

C1 Tổng quan; C2 Cơ sở lý thuyết; C3 Mô hình hóa hệ thống và đề xuất MapPID; C4 Mô phỏng và đánh giá; C5 Thực nghiệm kiểm chứng (5.1.1 Dữ liệu thử nghiệm, 5.1.2 Phương pháp kiểm chứng, 5.1.3 Kết quả Golf, 5.1.5 Nhận xét; 5.2.1 Cấu hình thử nghiệm, 5.2.2 Vòng hở và thời gian tính, 5.2.3 Vòng kín, 5.2.4 Nhận xét; 5.3); C6 Kết luận và hướng phát triển (6.2 Hạn chế của đề tài). Đề mục Chương 5, 6 hiện tại còn khác danh sách này; Chương 1 đã đổi theo ý người dùng ngày 29/11.
