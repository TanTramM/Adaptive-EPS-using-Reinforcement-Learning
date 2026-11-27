# Nhật ký khung THESIS (chỉnh sửa nội dung luận văn theo góp ý của thầy)

## TRẠNG THÁI HIỆN TẠI (2026-11-27, sau Lượt 13)

- Cấu trúc sáu chương theo mục lục đã duyệt (Lượt 10). Nguồn mới ở `Documents/Thesis/draft/v3/` (`front_head.txt`, `lists.txt`, `ch1.txt` đến `ch3.txt`, `README.md`), dựng bằng `tools/build_thesis_v3.py` rồi `txt2docx.py --thesis` và `docx2pdf_word.py --fields --save-docx`. Đầu ra `luanvan_v3_C1-C3.docx/.pdf` (52 trang: phần đầu, Chương 1 đến 3). `draft/v2/` và `luanvan.*` chưa đụng.
- Chương 4 đến 6, danh mục tài liệu, phụ lục, công trình, lý lịch CHƯA làm (người dùng muốn thầy xem từng đợt).
- Mục lục đã duyệt phần còn lại: C4 MÔ PHỎNG VÀ ĐÁNH GIÁ (4.1 thiết lập; 4.2 hiệu chỉnh tham số 4.2.1-4.2.5; 4.3 kịch bản và chỉ tiêu; 4.4-4.6 ba kịch bản; 4.7 tổng hợp; 4.8 độ bền vững 4.8.1-4.8.3; 4.9 kết luận), C5 THỰC NGHIỆM KIỂM CHỨNG (5.1.1-5.1.5 xác thực mô hình; 5.2.1-5.2.4 PIL; 5.3), C6 KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN (6.1, 6.2 hạn chế, 6.3), phụ lục A-C.

### VIỆC TREO (nhắc lại để không quên)

1. Sửa hình SAU KHI thầy xem (người dùng chốt Lượt 13): Hình 2.2 vẽ mũi tên F_yf ngược chiều khi alpha_f > 0 (phải hướng về phía bánh đang chỉ), cùng ảnh với `Figures/main/Fig_3_Tire_force.png` của bài báo; nhãn "Motor" còn trong Hình 1.1, 2.1, 3.5, 3.9, 3.10 (thuật ngữ mới là "động cơ").
2. Khi làm Chương 5 (người dùng bảo ghi lại, sửa sau): đề mục 5.1 là "Xác thực mô hình bằng dữ liệu đo trên xe thực", không dùng "Kiểm chứng" (QuyTac_VietLuanVan.md 6.8).
3. Chương 4 đến 6 phải có các mục mà Chương 1 đến 3 đã dẫn: 4.1, 4.2.3-4.2.5, 4.6, 4.7, 4.8, 5.1, 5.2, 6.2 (danh sách ở `draft/v3/README.md`); áp bảng thuật ngữ thống nhất trong README.
4. Chương 5 mới lấy phần xác thực từ bản lẻ của khung VERIFY_P2 (đang viết lại, chờ) và phần PIL (bản cứu ở Desktop/Adaptive-EPS_backup_2026-11-25_chuong6_truoc_6_2/muc_6_2_khoi_phuc.txt nếu bản lẻ mất mục 6.2).
5. Phản biện giả định còn chạm Chương 1-3, người dùng chưa yêu cầu: B1, B2 (mục tiêu tính từ a_y đo; bảng xác lập dùng làm mục tiêu động), B3 (Map không bù ma sát; câu "kết quả về cấu trúc" ở phần hiệu chỉnh), B6 (xóa tín hiệu cảnh báo mất bám).

## BẢN NÉN

Nén lần cuối: Lượt 8 (khung mới tạo ở Lượt 13, gộp luôn khi tạo).

- Lượt 1-3: đọc repo, nhật ký, md luận văn; nhận góp ý của thầy (bỏ chữ "đặt vấn đề", "lí do chọn đề tài" ở đề mục, không bỏ nội dung; chuẩn hóa thuật ngữ; lý thuyết của người khác vào chương 2, phần của mình vào chương 3 và 4; 4+5 gộp thành mô phỏng, 6 thành thực nghiệm). Người dùng ở máy công ty không vào được GitHub: gửi file kết quả lên khung chat.
- Lượt 4-8: phân tích, đề xuất thứ tự việc; yêu cầu tách rõ lý thuyết và phần mình làm, đề mục tự nhiên, chuyên nghiệp, không đặt câu hỏi, tham khảo luận văn thạc sĩ Bách khoa; bản 7 chương bị chê quá dài. Lỗi: lần đầu không search khi được gợi ý tham khảo luận văn mẫu.

## NHẬT KÝ NGUYÊN VĂN

### Lượt 9 (2026-11-27) - Người dùng: "quá dài, gom 5 6 chương; trong ref đâu có luận văn mẫu, lấy đâu ra?"
- Gom còn 6 chương. Kiểm nguồn: `References/luanvan_mau.pptx` (34 ảnh một luận văn thạc sĩ Bách khoa TP.HCM bảo vệ 6/2026), tạo trên máy này 2026-11-20, vào git ở commit c2ea3562.

### Lượt 10 (2026-11-27) - Người dùng: viết đề mục từng chương, mục; tự nhiên, chuyên nghiệp; tìm thêm mục lục luận văn Bách khoa
- Đưa mục lục sáu chương đầy đủ; tham khảo mục lục luận văn BK TP.HCM (mẫu 2026; điện tử 2013; kỹ thuật lạnh 2017) và BK Hà Nội (2010) từ trang chia sẻ. Người dùng duyệt ở lượt sau.

### Lượt 11 (2026-11-27) - Người dùng: "làm, từ đầu tới hết chương 2 trước, phần còn lại không ghi vào docx và pdf"
- Viết `draft/v3` (phần đầu, Chương 1, Chương 2), `tools/build_thesis_v3.py`; kiểm công thức gốc tại PDF (Lee 2018, Li 2023, Li và Xia, Pacejka, Rajamani, Åström). PDF 30 trang, Word 0 vấn đề. Chương 2 chỉ còn lý thuyết của người khác. Thêm PIL vào 1.5-1.8. Sửa bảng viết tắt vỡ (nguồn luanvan.* hiện tại cũng lỗi: `tools/build_thesis_v2.py` chèn dòng "NRMSE |" thiếu khoảng trắng) và chú thích hướng đo góc trượt.
- Bài học: heredoc qua Bash làm mất dấu gạch ngược; script có LaTeX viết bằng công cụ Write.

### Lượt 12 (2026-11-27) - Người dùng: đề mục 1.2.2 "Điều kiện mặt đường ướt và trơn trong khai thác" nghe kì
- Đổi thành "Ảnh hưởng của mặt đường ướt và trơn đến cảm giác lái"; dựng lại, gửi file.

### Lượt 13 (2026-11-27) - Người dùng quyết 5 điểm; "làm xong thì làm tiếp chương 3, xong thì push lên lại"
- (1) Tóm tắt, Abstract: thêm đúng một câu "đã được kiểm chứng" trên vi điều khiển (người dùng: "chỉ nói được verify thôi"). (2) Hình: sửa sau khi thầy xem. (3) Đề mục 5.1: sửa khi làm Chương 5. (4) Sửa B7 (bỏ "giữ nguyên cảm giác lái", nói rõ mỗi xe cần bốn tham số của nhánh PID và bảng mô-men lái mục tiêu khớp bản đồ) và FHWA "khi mưa hoặc mưa phùn" (đã kiểm trang FHWA: "during rain or mist conditions"). (5) Tạo nhật ký này, thêm một dòng vào Tracking/CLAUDE.md.
- Viết `draft/v3/ch3.txt` (21 trang, 37 phương trình, 10 hình, 3 bảng): mô hình, mô-men lái mục tiêu, giới hạn, Map, PID, MapPID, so sánh; nêu rõ phần của luận văn. Sửa khi chuyển: câu tỉ số truyền 16 "sát biên dưới dải đo" sai (16 thấp hơn giá trị nhỏ nhất khoảng 3 %, phản biện C1); đổi ký hiệu e_p0 (cánh tay đòn tổng) thành e_c + t_0 để không trùng ký hiệu của tài liệu [1]; giải thích 0.0104 N·m gồm lượng tử hóa. PDF 52 trang, Word 0 vấn đề; đã xem từng trang chương 3.
- Commit và push CHỈ file của khung này (draft/v3, build_thesis_v3.py, nhật ký, Tracking/CLAUDE.md), không dùng sync_repo.sh vì khung khác đang sửa dở Chương 6 (Verification, cho_gop, ba script trong tools/).
