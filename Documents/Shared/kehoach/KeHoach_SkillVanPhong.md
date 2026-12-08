# Kế hoạch: skill sửa văn tiếng Anh cho khỏi dấu hiệu văn AI (humanizer + trang Wikipedia)

Cập nhật lần cuối: 08/12/2026 13:53. Bản 1, chỉ là kế hoạch: chưa cài skill, chưa viết skill, chưa sửa văn bản nào. Mục 6 là các câu hỏi người dùng cần chốt trước khi làm bước 3.

---

## 0. Nguồn của kế hoạch

Một người bạn gợi ý hai mẹo:

1. Tải repo `humanizer` trên GitHub (https://github.com/blader/humanizer).
2. Cho Claude đọc trang Wikipedia "Signs of AI writing" (các dấu hiệu nhận ra bài do AI viết), tổng hợp lại rồi viết thành một skill để tránh các dấu hiệu đó.

Skill (kỹ năng) ở đây là một file hướng dẫn `SKILL.md` mà Claude Code nạp khi gặp đúng loại việc hoặc khi gõ `/<tên skill>`.

Hiện trạng ngày 08/12/2026:

- Repo `humanizer` đã nằm ở `humanizer/` (submodule ở gốc repo, commit `a32f244`, sau bản v4.0.0). Submodule mới được stage, chưa commit. Người dùng chỉ đọc, không push.
- Quy tắc văn phong bài báo tiếng Anh hiện nằm trong `CLAUDE.md`, mục "QUY TẮC VIẾT BÀI BÁO TIẾNG ANH" (nhóm A đến E). Mục đó dài và được nạp vào mọi phiên, kể cả phiên không viết bài.
- Đã có `tools/check_repeat.py` để dò từ lặp trong 100 từ (quy tắc D8).

Hai mẹo trên thật ra trùng nhau một phần: chính humanizer đã được dựng từ trang Wikipedia đó. Phần việc còn lại là lọc và bổ sung cho đúng loại văn của mình (bài báo kỹ thuật, mail gửi biên tập viên), vì humanizer viết cho văn chung (blog, bài giới thiệu sản phẩm, trả lời chat).

## 1. Humanizer là gì và dùng thế nào

**Nội dung.** Toàn bộ skill là một file `humanizer/SKILL.md` (bản 4.0.0, khoảng 500 dòng, giấy phép MIT). README nói rõ skill sửa văn cho người đọc, không nhằm qua mặt công cụ dò AI, và các công cụ dò vẫn báo AI với phần lớn văn đã sửa. Skill có 26 mẫu dấu hiệu chia sáu nhóm, xếp từ mạnh nhất xuống:

| Nhóm | Mẫu | Ý chính |
|---|---|---|
| A. Dàn dựng thay cho nói thẳng | §1-§5 | "not X but Y", câu chốt một dòng, câu nghe như châm ngôn, câu dẫn ("Let's dive in", "the hard part is"), cãi với người không ai nói |
| B. Nhịp theo khuôn | §6-§11 | bộ ba gượng, mở câu lặp, gạch dài khắp nơi, chồng từ rào đón, gạch nối sau danh từ, bị động thiếu chủ thể |
| C. Thổi phồng | §12-§18 | từ AI hay dùng (delve, pivotal, showcase...), phóng đại tầm quan trọng, "associated with" mơ hồ, đuôi "-ing" nông, giọng quảng cáo, dựa vào "experts say", né "is/has" ("serves as", "boasts") |
| D. Định dạng theo khuôn | §19-§21 | in đậm trang trí, tiêu đề viết hoa mọi chữ hay có emoji, ngoặc kép cong |
| E. Sót lại từ chat | §22-§25 | "I hope this helps", câu về giới hạn hiểu biết, câu đầu lặp tiêu đề, câu nói về chính văn bản |
| F. Viết sai người đọc | §26 | trả lời mà kể lại điều người đọc đã biết |

Quy tắc dùng mẫu: §1-§5 thấy một lần là sửa; mẫu ghi *weak alone* (§8-§11, §21) chỉ sửa khi cùng đoạn có dấu hiệu khác, vì người viết cẩn thận vẫn có thể dùng chúng có chủ ý.

**Quy trình của skill:** đọc hết văn bản, đánh dấu dấu hiệu, viết bản nháp, kiểm bản nháp không làm mất hay đổi số liệu, tên, trích dẫn, nhận định, rồi viết bản cuối.

**Ba chế độ:**

- Dán văn (mặc định): trả bản nháp đầu, danh sách dấu hiệu còn sót, bản cuối.
- File: đọc cả file từ đĩa, chỉ sửa văn xuôi, giữ nguyên code, lệnh, đường dẫn, dữ liệu, đích của liên kết, rồi báo đã xét bao nhiêu mục.
- Nhúng: khi việc khác gọi skill (viết commit, tài liệu) thì chỉ trả bản cuối.

**Mẫu giọng.** Đưa kèm hai, ba đoạn do chính mình viết thì skill bắt chước độ dài câu, cách chọn từ, dấu câu của mẫu; mẫu được ưu tiên hơn các quy tắc.

**Cài đặt trong Claude Code** (bản 2.1.142 trở lên):

```text
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

Cách khác là chép `SKILL.md` vào `.claude/skills/humanizer/` của repo (hiện repo chưa có thư mục `.claude/skills/`). Sau khi cài, gọi bằng `/humanizer` rồi dán văn, hoặc nói "Humanize the prose in <file>".

## 2. Trang Wikipedia "Signs of AI writing"

Trang: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (bản đọc ngày 08/12/2026, oldid 1389877657, khoảng 250 nghìn ký tự). Lần đọc tự động này chỉ lấy được nguyên văn các mục 1, 2, 6, 7, 8, 9; các mục 3.2-3.5, 4, 5, 10-13 mới thấy qua bản tóm tắt, mục 12 "Ineffective indicators" (dấu hiệu không có tác dụng) chưa đọc được. Bước 1 của kế hoạch phải đọc lại các mục này.

**Lời cảnh báo của chính trang** (cần giữ trong skill):

- Trang chỉ mô tả, không đặt quy tắc. Các dấu hiệu là "only potential signs of a problem, not the problem itself"; văn người viết cũng có chúng, vì mô hình học từ văn người.
- Trang khuyên không chỉ sửa cho hết dấu hiệu: "Please do not merely treat these signs as the problems to be fixed; that could just make detection harder."
- Công cụ dò như GPTZero, Pangram tốt hơn đoán mò nhưng sai không ít, và dễ bị đánh lừa khi diễn đạt lại.
- Người đọc phán theo cảm giác gần như đoán mò; văn người viết ngày càng nhiễm thói quen của AI.

**Phần trang có mà humanizer chưa có, và có liên quan tới bài báo, luận văn:**

| Mục trang | Dấu hiệu | Liên quan |
|---|---|---|
| 7.2, 7.3 | DOI hay ISBN không hợp lệ; DOI dẫn tới bài khác (trang có ví dụ hai trích dẫn IEEE bịa) | danh mục tài liệu bài báo và luận văn |
| 7.4 | trích sách không có số trang, hoặc trang đó không chứa điều được trích | khớp quy tắc "kiểm nguồn tại trang gốc" |
| 7.6 | đuôi `utm_source=chatgpt.com`, `utm_source=openai` trong đường link | link trong tài liệu tham khảo |
| 5.3 | chỗ giữ chỗ quên điền (`2025-XX-XX`, `INSERT_SOURCE_URL`) | bản nháp |
| 6 | Markdown lọt vào văn bản (`**`, `#`, `---`), mã `oaicite`, `contentReference` | văn chép từ chat sang `paper.txt` |
| 2.6, 13.3 | kết đoạn theo công thức ("In summary", "Overall", "Despite these challenges...") | đoạn kết từng mục, Conclusion |
| 3.1 | "Additionally" đứng đầu câu | khớp B6 |
| 13.8 | đổi từ đồng nghĩa liên tục để khỏi lặp (elegant variation) | đụng với D8, xem mục 3 |

Trang không có mục riêng cho văn học thuật hay kỹ thuật, và chỉ nhắc văn không phải tiếng Anh ở mức "mô hình bịa nhiều hơn ở ngôn ngữ ít dữ liệu".

## 3. Đối chiếu với quy tắc bài báo hiện có trong CLAUDE.md

**Đã trùng** (skill mới chỉ cần gộp, không thêm): C6 và §12 (danh sách từ AI); C7 và §8 (không gạch dài); C9 và §18 (dùng has, is); D4 và §1 (không "rather than", "not X but Y"); C4 và §4, §22 (câu dẫn rỗng); A2, B11 và §9 (rào đón có căn cứ); C5 và §6 (bộ ba); lời "không hứa qua công cụ dò AI" có ở cả CLAUDE.md lẫn README của humanizer.

**Chỗ vênh, cần chốt trước khi viết skill:**

1. **§11 bị động.** Humanizer khuyên dùng chủ động, nêu rõ ai làm. Bài báo cấm "we" (C8) nên phải dùng bị động có chủ ý ("The controllers were evaluated..."). Đề xuất: bỏ §11 khi sửa bài báo.
2. **§8 gạch ngang.** Humanizer bỏ cả gạch dài (—) lẫn gạch vừa (–). C7 giữ gạch vừa trong thuật ngữ (tire–road, lead–lag). Đề xuất: giữ ngoại lệ thuật ngữ.
3. **§25 câu nói về văn bản** ("The table below compares..."). A7 cấm trong Introduction, nhưng phần thân bài báo cần câu "Table 3 lists...", và D5 cho phép "as mentioned earlier". Đề xuất: áp §25 cho Introduction và mail; trong thân bài, câu dẫn hình, bảng được giữ nếu nói điều hình, bảng cho thấy.
4. **§12 từ có nghĩa kỹ thuật.** "robust" (robust control, độ bền vững), "key", "highlight", "enhance" có thể là thuật ngữ. Humanizer cũng giữ nghĩa kỹ thuật; skill cần ví dụ cụ thể của đề tài.
5. **D8 và elegant variation.** D8 cấm lặp một từ nội dung trong 100 từ; trang Wikipedia lại xếp việc đổi đồng nghĩa liên tục vào dấu hiệu AI (dù ghi là dấu hiệu cũ, người viết cũng hay làm). Ghi nhớ "Văn phong tự nhiên" đã nói chữa lặp bằng viết lại câu, không đổi từ máy móc. Đề xuất: giữ D8 như phép kiểm báo cáo, nhưng ghi rõ cách chữa ưu tiên là gộp hay viết lại câu, không thay đồng nghĩa.
6. **§26 viết sai người đọc.** Hợp với mail gửi biên tập viên (khung MAIL), không áp cho bài báo.

## 4. Phạm vi áp dụng

Áp cho văn tiếng Anh: `Documents/Paper/paper.txt`, Abstract tiếng Anh của luận văn, mail gửi JSTT (khung MAIL), báo cáo tiếng Anh trong `Documents/Report/`.

Không áp cho văn tiếng Việt của luận văn. Humanizer có nói mẫu "not X but Y" có ở mọi ngôn ngữ, nhưng danh sách từ và ví dụ đều là tiếng Anh. Làm bản tiếng Việt là việc riêng, chưa làm khi người dùng chưa yêu cầu (mục 6, câu Q3).

Skill không thay đổi nội dung kỹ thuật, ký hiệu, số liệu, trích dẫn, và vẫn tuân A5, A6: chỉ sửa đúng mục được yêu cầu, không tự sinh docx hay pdf.

## 5. Các bước

| Bước | Việc | Đầu ra | Xong khi |
|---|---|---|---|
| 1 | Đọc nguyên văn trang Wikipedia (oldid 1389877657), nhất là các mục chưa đọc được ở mục 2, cả mục 12 "Ineffective indicators" | bảng tổng hợp dấu hiệu bằng lời của mình, ghi mục nguồn | mọi mục của trang đã đọc nguyên văn |
| 2 | Thử humanizer gốc trên hai đoạn: Abstract và một đoạn Introduction của bài báo, chế độ dán văn, KHÔNG ghi vào `paper.txt` | bản trước và sau, danh sách chỗ humanizer sửa trái quy tắc bài báo | người dùng đọc và nhận xét |
| 3 | Viết skill riêng ở `.claude/skills/<tên>/SKILL.md` (tên ở Q1): phạm vi và thứ tự ưu tiên (nội dung kỹ thuật, rồi quy tắc tạp chí, rồi skill); các mẫu dấu hiệu đã lọc từ humanizer, bổ sung từ Wikipedia (mục 2) và quy tắc A-E chuyển từ CLAUDE.md; ví dụ lấy từ chính bài (các câu từng bị GPTZero gắn nhãn, trong `Tracking/historychat_paper.md`); quy trình bốn bước của humanizer; chế độ file giữ nguyên `$latex$`, dòng phương trình, dòng `[Hình ...]`, bảng; bước kiểm cuối chạy `tools/check_repeat.py`; dùng khối "Bản chính" của người dùng làm mẫu giọng | file skill, ghi nguồn humanizer (MIT, giữ thông báo bản quyền nếu chép nguyên văn) và Wikipedia (CC BY-SA, chỉ tóm tắt bằng lời mình) | skill tự chứa, không phụ thuộc thư mục `humanizer/` (laptop không có submodule) |
| 4 | (Tùy Q4) Script `tools/check_ai_tells.py`: quét danh sách từ, cụm và dấu (§12, C6, C8, C9, gạch dài, "In summary", "Additionally", Markdown lọt, `utm_source`), báo số dòng, không tự sửa | script và một lần chạy trên `paper.txt` | chạy được, báo đúng các chỗ đã cài sẵn để thử |
| 5 | Thử skill trên ba đoạn (Abstract, một đoạn Introduction, một mail) | bản trước và sau | không mất số liệu, ký hiệu, trích dẫn; người dùng đọc và duyệt. Điểm GPTZero chỉ để tham khảo, không phải tiêu chí đạt |
| 6 | (Chỉ khi người dùng đồng ý) Thu gọn mục "QUY TẮC VIẾT BÀI BÁO" trong CLAUDE.md thành vài dòng trỏ tới skill, để phiên không viết bài khỏi phải nạp cả mục | CLAUDE.md gọn hơn | người dùng duyệt bản sửa |

Rủi ro cần nói trước: skill không bảo đảm qua công cụ dò AI (cả humanizer lẫn trang Wikipedia đều nói vậy); E1 vẫn đúng: sửa vài chữ hay trộn hai bản AI không làm điểm dò thay đổi. Mục tiêu của skill là văn đọc tự nhiên và đúng, không phải điểm dò.

## 6. Câu hỏi cần người dùng chốt

- **Q1.** Tên skill (đề xuất `paper-style`) và ngôn ngữ phần thân skill (đề xuất tiếng Anh, vì skill sửa văn tiếng Anh và ví dụ là câu tiếng Anh; phần mô tả cho người đọc vẫn có thể tiếng Việt).
- **Q2.** Sáu chỗ vênh ở mục 3: đồng ý các đề xuất hay sửa.
- **Q3.** Có làm bản cho văn tiếng Việt của luận văn không (đề xuất: chưa).
- **Q4.** Có viết script ở bước 4 không.
- **Q5.** ĐÃ CHỐT 08/12/2026: cài. Plugin `humanizer@humanizer` 4.0.0 đã cài trên PC (phạm vi user); laptop chưa cài.
- **Q6.** Submodule `humanizer/` đang được stage: giữ để lần `sync_repo.sh` sau đẩy lên, hay gỡ khỏi git và chỉ để làm thư mục đọc trên máy này.
- **Q7.** ĐÃ CHỐT 08/12/2026: khung riêng, nhật ký `Tracking/historychat_humanizer.md`.

## 7. Nhật ký cập nhật

| Ngày giờ | Khung | Thay đổi |
|---|---|---|
| 08/12/2026 13:53 | (chưa gán) | Bản 1: đọc humanizer v4.0.0 và trang Wikipedia, lập kế hoạch sáu bước và bảy câu hỏi |
| 08/12/2026 13:58 | HUMANIZER | Cài plugin humanizer 4.0.0 trên PC; chốt Q5, Q7 |
