# Nhật ký khung HUMANIZER (mở 08/12/2026)

Việc của khung: skill sửa văn tiếng Anh cho khỏi dấu hiệu văn AI (plugin humanizer và skill riêng cho bài báo). Kế hoạch: `Documents/Shared/kehoach/KeHoach_SkillVanPhong.md`. Khung này chỉ ghi file nhật ký, file kế hoạch đó và skill của mình.

## TRẠNG THÁI HIỆN TẠI

- Plugin `humanizer@humanizer` 4.0.0 đã cài trên PC, phạm vi user (dùng được ở mọi project), đang bật. Laptop chưa cài.
- Repo `humanizer/` ở gốc repo luận văn là submodule để đọc (commit `a32f244`), đang stage, chưa commit. Plugin cài từ GitHub, không phụ thuộc thư mục này.
- Kế hoạch bản 1 đã viết. Chưa viết skill riêng. Đã thử humanizer trên Abstract bản mix: `Documents/Thesis/draft/abstract/abstract_humanizer.{txt,docx,pdf}`, chờ người dùng duyệt; `abstract_mix` và `others.txt` giữ nguyên.
- Treo: các câu Q1-Q4, Q6 ở mục 6 của kế hoạch; dòng `git submodule update --init --recursive` trong `tools/sync_repo.sh` chưa thêm.

## BẢN NÉN

Nén lần cuối: Lượt 0 (chưa nén).

## NHẬT KÝ NGUYÊN VĂN

### Lượt 1 (08/12/2026)
Người dùng hỏi cách biến một repo tài liệu khác thành submodule. Trả lời lệnh `git submodule add`, lưu ý `tools/sync_repo.sh` không cập nhật submodule nên `git add -A` có thể ghi con trỏ cũ.

### Lượt 2 (08/12/2026)
Thêm https://github.com/blader/humanizer.git làm submodule `humanizer/` ở gốc repo. Chỉ stage, không commit.

### Lượt 3 (08/12/2026)
Người dùng nói chỉ đọc, không cần push. Không commit, không push.

### Lượt 4 (08/12/2026)
Người dùng đưa hai mẹo của bạn (tải humanizer; tổng hợp trang Wikipedia "Signs of AI writing" thành skill). Đọc `SKILL.md`, `README.md`, `AGENTS.md` và trang Wikipedia (một số mục chỉ đọc được bản tóm tắt). Viết `Documents/Shared/kehoach/KeHoach_SkillVanPhong.md`: sáu bước, sáu chỗ vênh với quy tắc A-E, bảy câu hỏi.

### Lượt 5 (08/12/2026 13:58)
Người dùng bảo cài plugin, chỉ cách dùng, và ghi lịch sử chat này vào file tracking riêng. Chạy `claude plugin marketplace add blader/humanizer` rồi `claude plugin install humanizer@humanizer` (CLI 2.1.283): thành công; gói chỉ có skill, không có hook. Tạo file nhật ký này, thêm một dòng đăng ký trong `Tracking/CLAUDE.md`, cập nhật Q5, Q7 của kế hoạch. Chưa chạy thử `/humanizer`.

### Lượt 6 (08/12/2026 14:00)
Người dùng bảo thử với abstract mix và gen PDF mới. Gọi skill `humanizer:humanizer`; văn bản vốn ít dấu hiệu, sửa chủ yếu nhịp: bớt "so" (4 còn 1), tách E3, E5, E6, E7, E8. Chỉ sửa phần tiếng Anh, phần Tóm tắt giữ nguyên. Ghi bản thử thành `abstract_humanizer.*` (2 trang, đã xem trang Abstract). Số từ 279 so với 273 của bản mix, cả hai vượt mức 250.

### Lượt 7 (08/12/2026)
Người dùng hỏi sao không dùng cho tiếng Việt. Đính chính: dùng được một phần (mẫu cấu trúc), không dùng được danh sách từ và quy tắc dấu câu tiếng Anh. Chưa chạy trên Tóm tắt.
