# Tiến độ viết lại luận văn (bản v2, rút gọn) - 2026-11-13
Sao lưu bản trước khi cắt: C:/Users/Admin/Desktop/Adaptive-EPS_backup_2026-11-13_luanvan_truoc_cat_v2/ (luanvan_truoc_cat.txt, docx, pdf, figures)
Cách làm: đọc từng chương của luanvan.txt (bản 115 trang), viết bản rút gọn vào draft/v2/<phần>.txt, cuối cùng ghép thành luanvan.txt.
Quy ước: GIỮ số phương trình (không đánh số lại) để không sai tham chiếu chéo; hình và bảng đánh số theo bản mới (xem bảng đổi số ở cuối file này).
Trạng thái: (cập nhật khi xong từng phần)

## Cập nhật 2026-11-13 23:40 (Lượt 108, khung VDB_TIRE)
- XONG lần 1: viết lại ch1..ch6 (draft/v2/*.txt), phụ lục (appC.txt + bảng sinh trong tools/build_thesis_v2.py), ghép bằng `bash tools/rebuild_thesis_v2.sh` (build + đánh số lại tài liệu tham khảo), kiểm bằng scratchpad/check_thesis.py (hình, bảng, phương trình, mục, trích dẫn: 0 lỗi thật), dựng docx (`txt2docx.py ... --thesis`) và pdf (`docx2pdf_word.py ... --fields --save-docx`): 102 trang (bản cũ 115). Hình mới đã sao sang figures/ với tên theo số mới, hình cũ ở figures/old_v1/.
- Phân bố trang: phần đầu 17, Ch1 9, Ch2 14, Ch3 13, Ch4 10, Ch5 24 (5.6 chiếm 5), Ch6 4, tài liệu 3, phụ lục 6, lý lịch 1. Mục tiêu ghi chú là 75 trang nên CẦN CẮT THÊM (lần 2): (a) 5.6 còn khoảng 3 trang (bỏ Hình 5.10, bỏ Bảng 5.5, rút 5.6.1, 5.6.3); (b) 5.1, 5.5, 5.7.2, 5.8 rút chữ; (c) Ch1, Ch2, Ch3, Ch4 rút thêm 15-20 % chữ và thu nhỏ hình; (d) phụ lục: bỏ A.2 và B.1, giữ A.1 gọn, B.2, C; (e) mục lục chỉ tới cấp 2 (sửa txt2docx); (f) rút danh mục ký hiệu.
- Sau khi cắt: chạy lại rebuild, check_thesis, txt2docx, docx2pdf_word; cập nhật nhật ký Lượt 108, TienDo_tam.txt, bộ nhớ.

## Kết thúc Lượt 108 (2026-11-14 00:30)
- Bản v2 cuối: luanvan.docx, luanvan.pdf 97 trang (Word 0 vấn đề). Lần cắt thứ hai (pass2_a, pass2_b ở scratchpad của phiên) chỉ rút nhẹ từng đoạn (bớt khoảng 1500 chữ); bỏ phụ lục A.2 và B (theo seed); mục lục cấp 2; bảng B.1 tách thành B.1-B.3. Muốn rút thêm phải bỏ hẳn đoạn hoặc hình (xem TienDo_tam.txt mục CHƯA LÀM).
- Dựng lại: `bash tools/rebuild_thesis_v2.sh`, rồi txt2docx --thesis và docx2pdf_word --fields --save-docx.
