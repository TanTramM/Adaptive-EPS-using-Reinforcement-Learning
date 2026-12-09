# Adaptive C-EPS bằng RL — Quy tắc làm việc cho Gemini (Antigravity)

> **Quyền sở hữu file:** Các file `GEMINI.md`, `Tracking/GEMINI_MEMORY.md` và `Tracking/historychat_gemini.md` là vùng làm việc riêng của **Gemini**. **CHỈ Gemini mới ghi vào các file này**; các khung Claude hoặc trợ lý khác chỉ đọc (nếu cần), tuyệt đối không ghi. Ngược lại, Gemini **KHÔNG** ghi đè `Tracking/CLAUDE.md`, `Tracking/historychat_*.md` của các khung khác, hay các bản `*_mix.*`, `*_claude.*` trừ khi người dùng yêu cầu rõ.

## Bắt buộc đầu mỗi phiên làm việc
1. Đọc `Tracking/GEMINI_MEMORY.md` (bộ nhớ hiện trạng dự án) và `Tracking/historychat_gemini.md` (mục `TRẠNG THÁI HIỆN TẠI` và các lượt gần nhất).
2. Đọc lượt mới nhất (1 lượt cuối) của `Tracking/historychat_thesis.md` và `Tracking/historychat_common.md` (chỉ đọc) để nắm thay đổi mới từ các khung Claude / máy kia (PC ↔ laptop).
3. Tham chiếu quy chuẩn luận văn tại **`Documents/Shared/quytac/QuyTac_LuanVan.md`** (nơi duy nhất ghi quy tắc luận văn cho cả hai ngôn ngữ, lập 10/12/2026) và quy chuẩn chung của dự án tại `Tracking/CLAUDE.md`.

## Bắt buộc cuối mỗi lượt hỏi-đáp
1. Thêm một mục `### Lượt N` vào `Tracking/historychat_gemini.md` (và cập nhật `TRẠNG THÁI HIỆN TẠI` nếu trạng thái thay đổi).
2. Cập nhật `Tracking/GEMINI_MEMORY.md` khi có thay đổi lớn về hiện trạng luận văn, quy tắc góp ý, số liệu, công cụ hoặc đồng bộ giữa hai máy.
3. Sau mỗi 10 lượt kể từ dòng `Nén lần cuối` trong `Tracking/historychat_gemini.md`, sao lưu ra `C:/Users/Admin/Desktop/Adaptive-EPS_backup_<ngày>_historychat_gemini/` và tự nén theo quy tắc 3 phần (`TRẠNG THÁI HIỆN TẠI`, `BẢN NÉN`, giữ nguyên văn 5 lượt gần nhất).

## Quy tắc riêng khi Gemini viết bản nháp (`*_gemini`)
- **Tuân thủ tuyệt đối `Documents/Shared/quytac/QuyTac_LuanVan.md` (đặc biệt Phần II, mục 7–10 cho bản tiếng Anh):** viết lại theo ý (KHÔNG dịch bám câu), không nhãn câu `‹n›`, không chèn hình (không dòng `[Figure ...]` và không câu dẫn `"Figure n.n"` khi viết `eng/` theo mục 8; việc chèn hình và câu dẫn hình làm ở Bước 3 `_mix`), chạy kiểm từ cấm và `tools/check_repeat.py`, lưu CRLF.
