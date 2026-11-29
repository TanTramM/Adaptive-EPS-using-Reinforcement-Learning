# Kế hoạch: Phần ngoài chương

Nguồn: `others.txt` (sửa ở đây). `others.docx`, `others.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only others`.

## Nội dung
Khối `@@PART` trong `others.txt`: front_head (bìa, trang xác nhận, nhiệm vụ, cảm ơn, tóm tắt, abstract, cam đoan), lists (viết tắt, ký hiệu), pubs (công trình), refs (`số nháp || văn bản IEEE`), appA, appB (phụ lục), bio (lý lịch).

## Việc còn lại
- Người dùng điền các ô `[điền]` (chuyên ngành, mã ngành, ngày giao và hoàn thành, ngày sinh, nơi sinh, địa chỉ, đào tạo, tên khoa, hội đồng).
- Quyết định có đưa bản thảo JSTT chưa công bố vào danh mục công trình.
- Viết lại Tóm tắt và Abstract sau cùng (một đoạn, không số liệu trong Abstract nếu theo quy tắc mới); cập nhật theo quyết định giữ hay bỏ mục 5.2.
- Phụ lục A, bảng B.2 chưa đối chiếu hết từng ô với csv; Phụ lục B chưa chạy thử từng tên script; đường dẫn JTEKT trong danh mục đã chuyển hướng (www.jtekt.co.jp/products/bearing/en/p/field/automotive-aftermarket/steering/).
- Số tài liệu: nguồn ghi số nháp; `build_thesis.py` đánh lại theo thứ tự trích đầu tiên; tài liệu nháp 27 và 30 hiện không được trích.
