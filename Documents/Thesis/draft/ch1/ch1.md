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
Li và Xia (2012) [13] | Hiệu chỉnh trợ lực | Chọn đường đặc tính trợ lực theo mặt đường nhận dạng bằng mạng nơ-ron BP | Mô phỏng ADAMS/Car | Cần nhận dạng mặt đường; chỉ chọn trong các đường lập sẵn
Li và cộng sự (2023) [1] | Hiệu chỉnh trợ lực | Nhiều bản đồ theo tải trục trước và hệ số bám, mô-men cản lái xác định bằng mạng nơ-ron BP | Đồng mô phỏng TruckSim và Simulink | Cần tải trục và hệ số bám; chưa có kiểm chứng thực nghiệm
Fan và cộng sự (2014) [10] | Bù dòng động cơ | Hệ số bù từ hệ số ma sát ước lượng và vận tốc, tính bằng logic mờ, giới hạn 25 % | Mô phỏng Simulink; thử vật lý để kiểm chứng mô hình | Cần ước lượng hệ số ma sát; hệ số bù không gắn với mô-men lái mục tiêu
Li và cộng sự (2020) [11] | Hiệu chỉnh trợ lực, bù dòng động cơ | Hệ số trợ lực theo mô-men cản lái; dòng bù theo hệ số bám | Đồng mô phỏng TruckSim và Simulink | Cần hệ số bám; dòng bù làm đáp ứng quá độ xấu đi
Saifia và cộng sự (2015) [14] | Điều khiển mờ | Mô hình mờ Takagi-Sugeno của EPS, ổn định hóa khi dòng động cơ bị giới hạn | Mô phỏng | Lực ngang lốp tuyến tính theo góc trượt; tập trung ổn định hóa; bão hòa gây rung
Nguyen và cộng sự (2025) [15] | Điều khiển mờ nơ-ron | ANFIS kết hợp điều khiển hướng trường | Mô phỏng ba kịch bản | Tác giả nêu độ phức tạp tính toán và ảnh hưởng của hệ số bám tới độ bền vững
Zhao và cộng sự (2011) [4] | Phản hồi mô-men lái | PID bám mô-men trợ lực do đường đặc tính yêu cầu; hiệu chỉnh động đường đặc tính | Mô phỏng và thử trên xe | Bám mô-men do bản đồ yêu cầu, không phải mô-men người lái cần cảm nhận; không xét hệ số bám
Lee và cộng sự (2018) [8] | Phản hồi mô-men lái | Điều khiển trượt thích nghi bám mô-men lái mục tiêu | Mô phỏng CarSim và HILS | Lực thanh răng danh định từ lốp tuyến tính; thay thế bản đồ
Lee và cộng sự (2021) [7] | Phản hồi mô-men lái | Phản hồi mô-men lái mục tiêu lập từ lực thanh răng, thiết kế theo miền tần số, bộ quan sát nhiễu | Mô phỏng và thử trên xe ở trạng thái đỗ | Kiểm chứng ở xe đỗ; thay thế bản đồ

1

## Bố cục đã chốt (29/11)
Đóng góp đứng ngay trước cấu trúc luận văn; mọi mục khác đứng trước đóng góp. 1.4 ba khoảng trống, 1.8 ba đóng góp trỏ về khoảng trống.

## Biến thể câu không có PIL (dùng nếu bỏ mục 5.2)
- 1.6.2, câu đầu: "Kết quả về bộ điều khiển thu được bằng mô phỏng trên máy tính; thử nghiệm trên vi điều khiển, trên hệ lái thật hay trên xe thật không thuộc phạm vi luận văn."
- 1.7, đoạn đầu: "Luận văn dùng mô hình hóa và mô phỏng, kết hợp đối chiếu một phần mô hình với số đo." (giữ câu "Trước hết, ..."); đoạn cuối bỏ câu về mã C trên STM32F411.
- 1.8, đóng góp thứ ba: "Xác thực một phần phương trình của đối tượng bằng số đo trên xe thật (Chương 5)."
- 1.9: "Chương 5 trình bày việc xác thực mô hình bằng số đo trên xe thật."

## Việc còn lại
- Phản biện B12: đoạn về nhóm ước lượng giới hạn bám từ mô-men lái chưa viết (cần nguồn đã đọc).
