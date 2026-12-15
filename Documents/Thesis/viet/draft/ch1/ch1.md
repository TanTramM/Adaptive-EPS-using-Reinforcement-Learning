# Kế hoạch: Chương 1

Nguồn: `ch1.txt` (sửa ở đây). `ch1.docx`, `ch1.pdf` sinh bằng `python -I -X utf8 tools/build_thesis.py --docs --only ch1`.

## Đề mục
- CHƯƠNG 1. TỔNG QUAN
- 1.1. Hệ thống lái trợ lực điện trên ô tô
- 1.1.1. Cấu hình và phân loại
- 1.1.2. Bản đồ trợ lực trong bộ điều khiển EPS
- 1.2. Hiện tượng trợ lực thừa trên mặt đường trơn
- 1.3. Tình hình nghiên cứu
- 1.3.1. Hiệu chỉnh trợ lực theo điều kiện mặt đường
- 1.3.2. Điều khiển mờ và mờ nơ-ron
- 1.3.3. Điều khiển phản hồi mô-men lái
- 1.4. Khoảng trống nghiên cứu
- 1.5. Mục tiêu và hướng nghiên cứu
- 1.6. Đối tượng và phạm vi nghiên cứu
- 1.6.1. Đối tượng nghiên cứu
- 1.6.2. Phạm vi nghiên cứu
- 1.7. Phương pháp nghiên cứu
- 1.8. Đóng góp của luận văn
- 1.9. Cấu trúc luận văn

## Hình và bảng
- Hình 1.1: Cụm cột lái trợ lực điện
- Bảng 1.1: Các công trình liên quan và hạn chế đối với bài toán của luận văn
Tài liệu | Hướng | Phương pháp | Kiểm chứng | Hạn chế đối với bài toán
Li và Xia (2012) [13] | Hiệu chỉnh trợ lực | Chọn đường đặc tính theo mặt đường nhận dạng bằng mạng BP | Mô phỏng ADAMS/Car | Cần nhận dạng mặt đường; chỉ chọn trong các đường lập sẵn
Li và cộng sự (2023) [1] | Hiệu chỉnh trợ lực | Nhiều bản đồ theo tải trục trước và hệ số bám; mô-men cản lái từ mạng BP | Đồng mô phỏng TruckSim và Simulink | Cần tải trục và hệ số bám; chưa thử thực nghiệm
Fan và cộng sự (2014) [10] | Bù dòng động cơ | Hệ số bù logic mờ từ hệ số ma sát ước lượng và vận tốc, giới hạn 25 % | Mô phỏng Simulink; thử vật lý để kiểm mô hình | Cần ước lượng hệ số ma sát; không gắn với mô-men lái mục tiêu
Li và cộng sự (2020) [11] | Hiệu chỉnh trợ lực, bù dòng động cơ | Hệ số trợ lực theo mô-men cản lái; dòng bù theo hệ số bám | Đồng mô phỏng TruckSim và Simulink | Cần hệ số bám; đáp ứng quá độ xấu đi
Saifia và cộng sự (2015) [14] | Điều khiển mờ | Mô hình mờ Takagi-Sugeno; ổn định hóa khi dòng động cơ bị giới hạn | Mô phỏng | Lốp tuyến tính; tập trung ổn định hóa; bão hòa gây rung
Nguyen và cộng sự (2025) [15] | Điều khiển mờ nơ-ron | ANFIS kết hợp điều khiển hướng trường | Mô phỏng ba kịch bản | Tác giả nêu tính toán phức tạp và hệ số bám có thể ảnh hưởng độ bền vững
Zhao và cộng sự (2011) [4] | Phản hồi mô-men lái | PID bám mô-men trợ lực do đường đặc tính yêu cầu; chỉnh động đường đặc tính | Mô phỏng và thử trên xe | Bám mô-men do bản đồ yêu cầu; không xét hệ số bám
Lee và cộng sự (2018) [8] | Phản hồi mô-men lái | Điều khiển trượt thích nghi bám mô-men lái mục tiêu | Mô phỏng CarSim và HILS | Lực thanh răng danh định từ lốp tuyến tính; thay bản đồ
Lee và cộng sự (2021) [7] | Phản hồi mô-men lái | Bám mô-men lái mục tiêu lập từ lực thanh răng; thiết kế miền tần số; bộ quan sát nhiễu | Mô phỏng và thử trên xe đang đỗ | Thử trên xe đứng yên; thay bản đồ

1

## Bố cục đã chốt (29/11)
Đóng góp đứng ngay trước cấu trúc luận văn; mọi mục khác đứng trước đóng góp. 1.4 ba khoảng trống, 1.8 ba đóng góp trỏ về khoảng trống (đóng góp thứ ba củng cố phép so sánh của đóng góp thứ hai).

## Văn phong (sửa 02/12)
Thầy góp ý 29/11 là dài dòng; bản rút gọn 29/11 lại cắt câu vụn, người dùng không nhận (02/12). Cách viết hiện tại: câu đủ ý, nối bằng quan hệ nguyên nhân, tương phản, hệ quả; không lặp ý giữa các mục; mỗi mục mở sao cho người mới đọc hiểu được (1.1 có hai đoạn dẫn nhập trước 1.1.1). "Không cần ước lượng hệ số bám" chỉ nêu ở bài toán (1.4) và đóng góp (1.8); "bốn tham số" chỉ nêu ở 1.8.

## Biến thể câu không có PIL (dùng nếu bỏ mục 5.2)
- 1.6.2, gạch đầu dòng thứ nhất: "Bộ điều khiển được đánh giá bằng mô phỏng. Luận văn chưa thử trên vi điều khiển, trên hệ lái thật hay xe thật."
- 1.7, câu mở đầu: "Luận văn dùng mô hình hóa và mô phỏng, kết hợp đối chiếu một phần mô hình với số đo, theo bốn bước."
- 1.7, gạch đầu dòng thứ tư: đổi tên thành "Xác thực" và bỏ câu về mã C trên STM32F411.
- 1.8, đóng góp thứ ba: "Kiểm tra độ tin cậy của phép so sánh trên: xác thực một phần phương trình của đối tượng bằng số đo trên xe thật (Chương 5)."
- 1.9, Chương 5: "xác thực mô hình bằng số đo trên xe thật."

## Việc còn lại
- Phản biện B12: đoạn về nhóm ước lượng giới hạn bám từ mô-men lái chưa viết (cần nguồn đã đọc).

## Số câu tạm (02/12)
`ch1.txt`, `ch1.docx`, `ch1.pdf` đang có số câu ‹1›-‹131› để người dùng góp ý. PHẢI gỡ (mẫu "‹n› ") trước khi ghép vào `luanvan` và nộp.

## Sửa theo R1-R6 (10/12/2026 16:09, khung THESIS)

Theo `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md` (V1-V5 lấy phương án "Đề xuất"). Số từ `Result/Compare/Review/`, `Result/Compare/Friction/`, `Result/Verification/RealData/GolfB/Review/`; báo cáo `BaoCao_ChayThem_PhanBien_eng.md`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

| Chỗ | Sửa | Nguồn |
|---|---|---|
| 1.8 ‹118› | Khoảng cách với Map một phần lớn do bù ma sát khô và phần bản đồ thiếu độ dốc; khác biệt với PID gắn với độ lợi nhánh PID, nhánh bản đồ, đoạn chạm trần | R1, R5, Friction |
| 1.8 ‹119› | Bỏ "củng cố độ tin cậy"; xác thực một phần (lốp và thân xe), độ cứng phụ thuộc kênh đo | R6, T10 |

Không sửa trong đợt này: ‹50›, ‹70› (Fan [10]) và "Map thuần" (câu hỏi cũ).

## Sửa theo góp ý thầy 11/12 (11/12/2026 14:58)

- tên Chương 4, 5 ở 1.9; 1.7 thêm câu ‹107a›, ‹111a›, viết lại ‹112› và thêm ‹112a›, ‹112b› (nguồn dữ liệu JKK).

## Sửa theo chỉ tiêu 1.7 và gộp hình (11/12/2026 15:42)

- Tên mục 1.7 thành "Phương pháp nghiên cứu và chỉ tiêu đánh giá"; thêm ‹113a›-‹113l›: định nghĩa $\varepsilon_w$, hiện trạng Map (định tính), đạt khi $|\varepsilon_w| \le$ 10 % ở cửa sổ giữ cua khi hệ số bám giảm, cơ sở JND [26, Bảng 2, tr. 5], vì sao chọn mức chặt, giới hạn đo tĩnh, quá độ và độ ồn chỉ so sánh, ràng buộc không dùng hệ số bám.
- ‹86›, ‹87›, ‹115›: bỏ ràng buộc giữ nhánh bản đồ (giữ ý không cần biết hệ số bám). Khoảng trống thứ hai ‹80›-‹85› giữ nguyên.
