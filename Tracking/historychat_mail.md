# Nhật ký khung MAIL (viết mail trao đổi với biên tập viên bài báo JSTT)

Tạo 2026-12-06 theo yêu cầu người dùng. Khung này soạn mail gửi biên tập viên của tạp chí; chỉ ghi file này. Bài báo do khung PAPER làm (`Tracking/historychat_paper.md`, chỉ đọc). Quy tắc chung theo `Tracking/CLAUDE.md`; mail gửi ra ngoài viết bằng tiếng Anh, chỉ gửi khi người dùng duyệt từng bản.

## 1. TRẠNG THÁI HIỆN TẠI (2026-12-06)

- Bài: "Plug-In Steering-Torque Feedback for Column Electric Power Steering with a Calibrated Assist Map". Tác giả: Minh Tan Tram, Thanh Huy Phung (tên quốc tế chỉ dùng trong bài; HCMUT; e-mail tmtan.sdh241@hcmut.edu.vn, huypt@hcmut.edu.vn). Tạp chí: JSTT (Journal of Science and Technology in Transport, ĐH Công nghệ GTVT), loại Original Research Paper, single anonymized review, biên tập viên quyết định cuối cùng.
- Bản nộp: `Documents/Paper/PlugIn_Torque_Feedback_C-EPS_Assist_Map.docx/.pdf` (commit `c0965373`, 2026-11-06 21:13). Nội dung gốc là `Documents/Paper/paper_v3.txt` (Abstract 222 từ, Word đếm 8284 từ, 32 trang, Eq. (1)-(55), Bảng 1-14, Hình 1-14, 14 tài liệu). Hình nộp riêng: `Figures/main/Submission/` (14 hình, mỗi hình `.tif` và `.pdf`).
- Nộp 2026-10-31 (thư "[JSTT] Submission Acknowledgement" lúc 12:14 ngày 31/10/2026). Mã bài: submission 1657 (https://jstt.vn/index.php/en/authorDashboard/submission/1657), tài khoản tác giả tmtan99. Biên tập viên phụ trách: Binh, Pham Thai, jstt@utt.edu.vn (tên tạp chí trong thư: Journal of Science and Transport Technology).
- Tiến trình do người dùng kể: khoảng 1-2 tuần sau khi nộp thì vào Review Round 1; khoảng 1 tuần sau đó trang báo "One or more reviewers missed their deadline. The editorial team has been notified... You do not need to take any action at this time." Tới 2026-12-06 vẫn trạng thái đó, mục Review Discussions trống (chưa từng trao đổi). Bảo vệ luận văn còn khoảng 1 tháng (ngày chính xác chờ người dùng).
- Việc treo của bài (từ khung PAPER): bài không có bảng thông số xe; Introduction chưa định nghĩa C-EPS (Abstract có); giãn dòng 1.5 (checklist ghi đơn, Guide ghi kép); lỗi nhỏ Hình 6; khối "Ghi chú" trong `Outline/00_Abstract.md`. Nộp bằng bản v3 nên md Outline và `paper.txt` (v2, 11395 từ) chưa đồng bộ với bản nộp.
- Quy trình JSTT cần biết khi viết mail: nộp qua hệ thống trực tuyến; nếu khó thì gửi `jstt@utt.edu.vn` (còn `jstt_en@utt.edu.vn`); tác giả chuyển bản quyền cho JSTT; cập nhật tài liệu bổ sung thì nộp file mới hoàn chỉnh; tắt Track Changes. Chi tiết `Documents/Shared/quytac/JSTT_Rules.md` mục 10-11.

## 2. CÁC MỐC THỜI GIAN

| Ngày | Sự kiện | Nguồn |
|---|---|---|
| 2026-10-13 | Thầy gửi bản v5 (một cột, khuôn mẫu) | Documents/Paper/ |
| 2026-10-14 | Đối chiếu Guide for Authors và template JSTT, làm bản thử JSTT | historychat_common.md, Lượt 51-55 |
| 2026-10-18 | Tổng hợp quy tắc JSTT; chốt ưu tiên: checklist nộp bài, rồi Guide, rồi template | JSTT_Rules.md, Lượt 110-111 |
| 2026-10-19 | Thầy gửi bản v6 | Documents/Paper/ |
| 2026-10-23 | Mở khung PAPER, viết lại mục 1-3 | historychat_paper.md |
| 2026-10-26 | Thầy yêu cầu Abstract không số liệu; chốt bộ quy tắc văn phong | historychat_paper.md, Lượt 32 |
| 2026-10-27 | Lần chạy PIDBOOK: tham số chính thức của Map, PID, MapPID | historychat_paper.md |
| 2026-10-31 | Bài đủ sáu mục (v2, 40 trang); thầy yêu cầu giảm còn 8-9k từ; v3 8284 từ; kiểm Submission Requirements; xuất 14 hình nộp; commit `0334a3d` | historychat_paper.md, Lượt 152-164 |
| 2026-10-31 12:14 | Nộp lên JSTT, nhận thư Submission Acknowledgement (submission 1657, biên tập viên Pham Thai Binh) | ảnh thư người dùng gửi |
| khoảng 07-14/11 | Vào Review Round 1 | lời người dùng |
| khoảng 14-21/11 | Trang báo phản biện trễ hạn, ban biên tập đã được báo | ảnh trang tác giả |
| 2026-11-05 | Người dùng báo bài đã nộp, chuyển sang luận văn; thầy nhận xét nội dung "miễn cưỡng", cần hệ chuẩn mô phỏng | historychat_common.md, Lượt 248 |
| 2026-11-06 21:13 | Commit bản nộp `PlugIn_Torque_Feedback_C-EPS_Assist_Map.docx/.pdf` và `paper_v3.txt` | git `c0965373` |
| 2026-11-17 | Bỏ CarMaker, chuyển sang dữ liệu Golf và PIL STM32F411 (lý do thầy yêu cầu hệ chuẩn) | memory project_carmaker-xin-giay-phep |
| 2026-11-27 | Đổi tên đề tài, bỏ RL (liên quan lý lịch tác giả trong mail) | memory user_thesis-context |
| 2026-12-11 | Hạn nộp quyển luận văn | Tracking/CLAUDE.md, historychat_common.md |
| 2026-12-12 (thứ 7) | Báo cáo thầy 10h | memory project_weekly-report |
| 2026-12-14 | Hạn cuối luận văn; luận văn phải ghi bài báo trong danh mục công trình, kèm trạng thái đúng ("not yet published" nếu chưa được nhận) | Tracking/CLAUDE.md |

Lưu ý: bài nộp 31/10 nên file `PlugIn_...` commit 06/11 có thể là bản lưu lại sau khi nộp; bản gửi đi tương ứng `paper_Tan_Huy_v3` ngày 31/10. Đã giải đáp câu hỏi 2, 3 ở mục 3 (Lượt 2).

## 3. CÂU HỎI CHỜ NGƯỜI DÙNG (cần trước khi soạn mail)

1. Mục đích mail: hỏi tình trạng bài, trả lời yêu cầu sửa của biên tập viên, hay việc khác?
2. Mã bản thảo, ngày nộp, tên biên tập viên, e-mail nhận.
3. Tạp chí đã trả lời gì chưa (nhận bài, sàng lọc, phản biện, yêu cầu sửa)? Nếu có, dán nguyên văn thư.
4. Bản gửi đi là file nào (`PlugIn_...docx` ngày 06/11 hay bản khác)?
5. Người ký mail: học viên hay cả thầy (đồng tác giả, tác giả liên hệ)?

## 4. NHẬT KÝ NGUYÊN VĂN

- Lượt 1 (2026-12-06): người dùng mở khung, bảo đọc lịch sử và cập nhật hết thông tin, mốc thời gian. Đọc `historychat_paper.md`, các mục JSTT trong `historychat_common.md`, `JSTT_Rules.md`, `KeHoach_LuanVan.md`, git log của `Documents/Paper`. Tìm không thấy thư hay thông tin liên lạc nào với biên tập viên trong repo. Tạo file này với trạng thái, bảng mốc và năm câu hỏi ở mục 3. Chưa soạn mail, chưa sửa file nào khác ngoài dòng khai báo khung ở `Tracking/CLAUDE.md`.

- Lượt 2 (2026-12-06): người dùng gửi ảnh thư Acknowledgement (31/10/2026 12:14, submission 1657, biên tập viên Pham Thai Binh) và ảnh trang Review Round 1 "reviewers missed their deadline"; còn khoảng 1 tháng là bảo vệ; hỏi nên viết thế nào và xin kế hoạch. Cập nhật mục 1, 2 (ngày nộp đúng là 31/10, không phải 05/11). Trả lời: kế hoạch theo tuần (gửi hỏi lịch qua Add discussion trên OJS kèm trả lời thư, nhờ thầy liên hệ, nhắc lại sau khoảng 10 ngày, luận văn ghi "under review"), soạn bản nháp thư tiếng Anh và bản tiếng Việt ngắn. Chưa gửi gì, chờ người dùng điền ngày bảo vệ và duyệt.

- Lượt 3 (2026-12-06): người dùng cho biết chưa có ngày bảo vệ chính thức, nghe nói cuối tháng 12 đến đầu tháng 1; khi bảo vệ chỉ cần THƯ CHẤP NHẬN của bài. Viết lại thư: không ghi ngày cụ thể ("expected in late December 2026 or early January 2027"), nêu luận văn cần thư chấp nhận, xin thời gian dự kiến và hỏi có thể đẩy nhanh không, cam kết sửa trong vài ngày; không xin thẳng thư chấp nhận. Kế hoạch dồn lại: quyết định vòng 1 cần có khoảng giữa tháng 12 thì mới kịp sửa và nhận thư chấp nhận; chuẩn bị sẵn bản sửa (bảng thông số xe, định nghĩa C-EPS, đồng bộ v3) để nộp lại trong 2-3 ngày. Chưa gửi.

- Lượt 4 (2026-12-06): người dùng hỏi vì sao có câu đề nghị phản biện bổ sung. Giải thích: phản biện trễ hạn thì biên tập viên phải tìm người mới, có sẵn tên giúp nhanh hơn; Guide JSTT vốn yêu cầu ba phản biện đề xuất khi nộp. Nhưng chỉ nên giữ khi có sẵn 2-3 tên kèm email và không xung đột lợi ích; không có thì bỏ câu đó.

- Lượt 5 (2026-12-06): người dùng không có ai để đề xuất phản biện, muốn thư bớt tạo áp lực. Viết lại: bỏ câu đề xuất phản biện, bỏ "whether the review could be expedited" và "requires", chỉ báo bối cảnh luận văn rồi hỏi thời gian dự kiến nếu tiện; thêm câu "I fully understand that the timeline depends on the reviewers". Chưa gửi.

- Lượt 6 (2026-12-06): người dùng soạn thư trên Gmail cá nhân (trả lời thư Acknowledgement), muốn thêm đoạn giới thiệu vì không gửi từ mail HCMUT. Viết đoạn đầu: tên Minh Tan Tram, học viên cao học HCMUT, tác giả nộp bài 1657 (31/10/2026), gửi từ địa chỉ cá nhân gắn với tài khoản tmtan99, địa chỉ trường tmtan.sdh241@hcmut.edu.vn; rút "at HCMUT" khỏi đoạn ba để khỏi lặp; sửa "an master". Nhắc kiểm Gmail có đúng là mail đăng ký tài khoản không, CC thầy.

- Lượt 7 (2026-12-06): người dùng thấy câu nói về địa chỉ cá nhân thiếu chuyên nghiệp. Bỏ câu đó: thư trả lời trong chuỗi Acknowledgement nên đã nhận ra tác giả; đoạn đầu chỉ còn tên, học viên HCMUT, bài 1657 nộp 31/10/2026; mail trường để ở chữ ký.

- Lượt 8 (2026-12-06): người dùng hỏi gửi từ Gmail mà chữ ký ghi mail trường có được không. Trả lời: được, thông thường; chữ ký là thông tin liên lạc và đơn vị; biên tập viên trả lời về Gmail (địa chỉ nhận thư Acknowledgement) nên không lẫn.

- Lượt 9 (2026-12-06): người dùng gửi ảnh bản thư cuối trong Gmail (trả lời chuỗi Acknowledgement, không có đoạn giới thiệu, chữ ký có mail trường và "On behalf of co-author Dr. Thanh Huy Phung"). Duyệt: gửi được; nhắc CC thầy (ô người nhận chỉ có biên tập viên), bỏ dòng trống thừa, giữ tiêu đề "Re:". Sau khi gửi: đăng cùng nội dung vào Add discussion trên OJS; khoảng 14/12 chưa hồi âm thì nhắc một lần. Chờ người dùng báo đã gửi và ngày giờ gửi.
