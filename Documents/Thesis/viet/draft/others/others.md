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

## Danh mục tài liệu dùng chung cũ (từ `Documents/Shared/References.txt`)

Số [n] ở đây là số mà các ghi chú cũ trong `Documents/` và vài script dẫn tới; KHÁC số tài liệu của luận văn (khối `refs` trong `others.txt`).

```text
================================================================================
DANH MỤC TÀI LIỆU THAM KHẢO - DÙNG CHUNG TOÀN LUẬN VĂN
================================================================================
Quy ước: [n] trong mọi file .txt của Documents/ khớp đúng số ở đây. Mỗi nguồn 1 dòng, không giải thích thêm; xem giải thích dùng ở đâu, dùng cho gì tại chỗ trích dẫn trong từng file (đặc biệt Documents/Plant/plant.txt mục cuối "Nguồn trích dẫn", và các chỗ ghi "Tự chọn(n)" trong Documents/Plant/plant.txt mục 6).
--------------------------------------------------------------------------------
[1] Lee, D., Kim, K.-S., Kim, S. (2018). "Controller Design of an Electric Power Steering System." IEEE Transactions on Control Systems Technology. File: References/Controller Design of an Electric Power Steering System.pdf.
[2] Pacejka, H.B. (2006). "Tyre and Vehicle Dynamics." 2nd ed. Elsevier. File: References/Tyre and Vehicle Dynamics.pdf.
[3] Rajamani, R. (2012). "Vehicle Dynamics and Control." 2nd ed. Springer (Mechanical Engineering Series). File: References/Vehicle Dynamics and Control, 2nd Edition (Rajamani).pdf.
[4] Li, Y., Yang, Z., Zhai, D., He, J., Fan, J. (2023). "Study on Control Strategy of Electric Power Steering for Commercial Vehicle Based on Multi-Map." World Electric Vehicle Journal, 14, 33. File: References/Study on Control Strategy of Electric Power Steering for Commercial Vehicle Based on Multi-Map.pdf.
[5] Li, Q., Xia, C. "Research of Electric Power Steering System Assistance Characteristic Based on The Identification of The Road." File: References/Research of Electric Power Steering System Assistance Characteristic Based on The Identification of The Road.pdf.
[6] Ren, X.A., Deng, Z.X. (2014). "Research on Ideal Steering Wheel Effort Characteristics of Driver." China Mechanical Engineering, 25(16), 2261-2265. File: References/Research on Ideal Steering Wheel Effort Characteristics of Driver.pdf.
[7] Valeo. "Torque and/or angle sensor" (catalogue của nhà sản xuất, độ phân giải mô-men và góc). https://www.valeo.com/en/catalogue/cda/torque-and-or-angle-sensors/.
[8] Bosch Motorsport. "Steering Wheel Angle Sensor LWS" (datasheet, 27/01/2026, độ phân giải góc và tốc độ góc, chu kỳ CAN 10 ms). bosch-motorsport.com.
[9] Bosch Motorsport. "Acceleration Sensor MM5.10" (datasheet, 18/08/2020, độ phân giải gia tốc và tốc độ quay). bosch-motorsport.com.
[10] Ragab, H., Givigi, S., Noureldin, A. "Automotive Speed Estimation: Sensor Types and Error Characteristics from OBD-II to ADAS." arXiv:2501.00242.
[11] Seborg, D. E., Edgar, T. F., Mellichamp, D. A., Doyle III, F. J. "Process Dynamics and Control", 4th ed., Wiley, 2017 (mục 14.7, tr. 256-257: độ dự trữ biên, độ dự trữ pha, trễ thêm lớn nhất; mục 17.4, tr. 313: bộ lấy mẫu cộng khâu giữ bậc không tương đương trễ nửa chu kỳ). References/Process Dynamics and Control, 4th Edition (Seborg, Edgar, Mellichamp, Doyle).pdf.
[12] Slotine, J.-J. E., Li, W. "Applied Nonlinear Control", Prentice Hall, 1991 (mục 7.1.3, tr. 285-288: luật u = u_hat - k sgn(s), k = F + eta, hệ số dự trữ độ lợi beta; mục 7.5: các nguồn bất định). References/Applied Nonlinear Control (Slotine and Li).pdf.
[13] Nguyen, H. Q., Vu, V. T., Sename, O. "Combining adaptive neural-fuzzy inference system with field-oriented control strategy for electric power steering system in cars", Advances in Mechanical Engineering, 2025, 17(9), 1-34, DOI 10.1177/16878132251369152 (phương trình (12): T_a,max theo T_r,max và T_d,max; (14): T_a,max không vượt K_t i_m I_max). References/Combining adaptive neural-fuzzy inference system with field-oriented control strategy for electric power steering system in cars.pdf.
[14] Yong W. (2019). "Research on the method of electric power steering for driving quality." PhD dissertation, Jilin University, China. [Trích gián tiếp qua Nguyen 2025 tr. 19 (dải lái 0.2-2.0 Hz, không vượt 5.0 Hz); không có bản gốc, người dùng chốt coi như trích như Nguyen.]
[15] Pang, X. D., Tan, H. Z., Durlach, N. I. (1991). "Manual discrimination of force using active finger motion." Perception & Psychophysics, 49(6), 531-540. File: References/Manual discrimination of force using active finger motion.pdf. [JND lực khoảng 7 % ở 2.5-10 N, ngón tay.]
[16] Deborne, R., Khouri Silva, S., Kemeny, A. (2014). "Steering Wheel Torque Rendering: Measure of Driver Discrimination Capabilities." SAE Technical Paper 2014-01-0447, doi:10.4271/2014-01-0447. File: References/Steering Wheel Torque Rendering - Measure of Driver Discrimination Capabilities.pdf. [JND mô-men vô-lăng 10.2-18 % ở 1, 3, 5 N.m, 18 người, không lái.]
[17] Bosch Motorsport. "Inertial Measurement Unit MM5.10-R" (datasheet 68922379) và "Calibration Sheet 68924043 Acceleration Sensor MM5.10-R" (tốc độ cập nhật CAN 100 Hz hoặc 200 Hz). bosch-motorsport.com. [Mới đọc qua kết quả tìm kiếm; đường dẫn tải trực tiếp trả 404; chưa có file.]
[18] Heinrich, F., Kaste, J., Kabil, S. G., Sanne, M., Kucukay, F., Henze, R., Axmann, J. (2022). "Methods for modeling the steering wheel torque of a steer-by-wire vehicle." Automotive and Engine Technology 7, 53-64, doi:10.1007/s41104-021-00093-2. File: References/Methods for modeling the steering wheel torque of a steer-by-wire vehicle.pdf. [Ngưỡng xúc giác mô-men vô-lăng 0.44-0.58 N.m, tr. 3.]
[19] Buschardt, B. (2003). "Synthetische Lenkmomente." Dissertation, Technische Universität Berlin. [Trích gián tiếp qua Heinrich 2022 (nguồn của ngưỡng 0.44-0.58 N.m); không có bản gốc.]
[20] Åström, K. J., Hägglund, T. (1995). "PID Controllers: Theory, Design, and Tuning." 2nd ed. Instrument Society of America (mục 3.4, tr. 73-77: trọng số giá trị đặt b, c, c = 0 thường dùng để tránh xung điều khiển khi giá trị đặt đổi, dạng PI-D; giới hạn độ lợi cao tần của khâu D bằng bộ lọc bậc 1, Eq. 3.22, N thường 8-20). File: References/PID Controllers.pdf.
================================================================================
```

## Sửa theo R1-R6 (10/12/2026 16:09, khung THESIS)

Theo `Documents/Shared/kehoach/KeHoach_SuaLuanVan_viet.md` (V1-V5 lấy phương án "Đề xuất"). Số từ `Result/Compare/Review/`, `Result/Compare/Friction/`, `Result/Verification/RealData/GolfB/Review/`; báo cáo `BaoCao_ChayThem_PhanBien_eng.md`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-10_viet_truoc_sua_R1R6/`.

| Chỗ | Sửa | Nguồn |
|---|---|---|
| Tóm tắt | Thêm: khoảng cách với Map một phần lớn do bù ma sát khô và giới hạn độ dốc, phần do hệ số bám nhỏ hơn (V2); MapPID kém PID khi đánh lái nhanh vì độ lợi nhánh PID nhỏ hơn; thứ tự sai số không đổi "ở trễ đo được của hệ thử"; hai kênh đo lệch thang nên độ cứng phụ thuộc kênh | Friction, R1, R6, T11 |
| Danh mục ký hiệu | Thêm $c$ (hai nghĩa: hệ số tanh, trọng số đặt ở 2.7.2), $k_a$, $K_{us}$ | R4, R6 |

Tóm tắt dài thêm khoảng 60 âm tiết (nay 420 âm tiết, một đoạn, không phần trăm). Phụ lục (T12, Q3) chưa sửa: chờ người dùng chốt Q3. "Map thuần (chỉ gồm bản đồ)" vẫn còn (câu hỏi cũ).

## Sửa theo góp ý duyệt (10/12/2026 16:31, khung THESIS)

Theo danh sách góp ý người dùng gửi sau đợt R1-R6: bớt khẳng định ở chỗ chỉ có một seed, tách đoạn dài, rút Tóm tắt. Không thêm số mới.

| Chỗ | Sửa |
|---|---|
| Tóm tắt | Rút từ khoảng 420 xuống 356 âm tiết; câu cuối tách thành câu vi điều khiển và câu số đo xe; "phần do hệ số bám giảm nhỏ hơn" → "bên cạnh phần do hệ số bám giảm" (không có số nên viết nhẹ) |

Bỏ khi rút gọn: "(chỉ gồm bản đồ)" sau "Map thuần", "khâu bù sớm – trễ pha", "theo mô hình xe đạp", "vì độ lợi nhánh PID nhỏ hơn", vế lệch thang hai kênh đo, "lốp bão hòa". Bản ABSTRACT tiếng Anh chưa sửa theo.

## Rà soát trích dẫn (11/12/2026 11:28, khung THESIS)

Số ở đây là số NHÁP của khối `refs`. Bản trước khi sửa: `Desktop/Adaptive-EPS_backup_2026-12-11_truoc_ra_soat_trichdan/`.

- Bỏ khỏi danh mục: 27 (Vehicle Dynamics Blockset), 30 (bộ số đo KIT), không chỗ nào trích. Bỏ trích 20 (Nexteer) ở mục 6.2 (trang sản phẩm không nói điều của câu đó).
- Thêm: 33 (datasheet STM32F411, 5.2.1), 34 (Miettinen 1998, mặt Pareto, 1.7; mới kiểm thông tin thư mục, chưa đọc sách). Thêm vị trí: [16, mục 4.1.5] cho (2.7)-(2.8), [25, mục 14.7] cho dự trữ biên, [24, tr. 96-98] cho rời rạc hóa.
- Sửa nội dung gán sai hoặc quá: Fan [10] 25 %; độ dốc và nhiễu [2,7] (1.2, 2.6.1); "ánh xạ một-một" (2.6.1); Bảng 2.1 so với [18]; sigma vận tốc [23]; điều kiện nhận dạng của [2]; PID ở [4,7] (1.5); đường khô và 1380 kg (5.1); điều kiện Delta t K_aw < 2 là phân tích của luận văn (4.1).
- Sửa thêm: tác giả 18 là X. N. Ren (Ren Xianan), đường dẫn JTEKT mới; Phụ lục B "(3.23)" thành "(3.22)".
- Chưa làm: bản `eng/` chưa nhận các sửa này; Phụ lục B.2 còn tả bộ script PIL cũ.
