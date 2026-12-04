# Nhật ký khung VERIFY_P1 (xác thực đối tượng bằng số đo xe thật, mục 5.1 của luận văn)

Nguồn mục 5.1: `Documents/Thesis/draft/ch5/ch5_1/` (kế hoạch `ch5_1.md`). Code: `Model/validation/RealData/script/`. Kết quả: `Result/Verification/RealData/`. Dữ liệu: `References/Dataset_JKK/jkk_dataset_03/`, `References/Dataset_KIT/` (đã vào git, repo phải giữ riêng tư). Các đường dẫn `Documents/Thesis/Verification/...` trong lượt cũ không còn.

---

## TRẠNG THÁI HIỆN TẠI (2026-12-04, sau Lượt 46)

- **Mục 5.1 chỉ còn xe Golf VII**, bản rút gọn 04/12, 4 trang: `draft/ch5/ch5_1/ch5_1.txt/.docx/.pdf`; md đã viết lại (`ch5_1.md`: mạch nội dung, số chính kèm file, số đã bỏ để trả lời hội đồng, câu dễ gặp, việc còn lại). Cấu trúc 5.1.1-5.1.5, Bảng 5.1-5.3, Hình 5.1 (đoạn 30 s, `tools/make_fig_thesis_5_1.m`). Mục 5.2 đánh số tiếp từ Bảng 5.4, Hình 5.2.
- Số chính (gộp 0.1-0.4 g): NRMSE a_y/yaw 20.6/11.9 % (thông số Golf), 35.2/8.3 % (thông số luận văn), 67.5/22.5 % (động học); e_RMS a_y 0.025-0.029 và 0.044-0.051 g; độ cứng 64 300/75 700 so với 160 000 N/rad; độ dốc a_y 1.03 và 1.18.
- Trong chữ đã bỏ: lốp tuyến tính, độ cứng theo kênh và theo cách chia, đoạn dài hai cảm biến (còn một câu). `ch5.txt` mục 5.3 không phải sửa.
- Dựng bản lẻ: `build_thesis.py` không chạy được (chương 1-3 chỉ còn bản `_claude/_gemini/_mix`); dùng `txt2docx.py --thesis` và `docx2pdf_word.py` trên bản chép đã đổi số tài liệu 29, 31, 32 thành 27, 28, 29. Không ghi đè `luanvan.*`.
- Việc treo: (1) người dùng duyệt 5.1; (2) khung THESIS bỏ câu "không phân biệt được lốp Magic Formula với lốp tuyến tính" ở `ch6.txt` dòng 15, dựng lại ch5 và cả quyển; (3) đề mục 5.1.x khác mục lục duyệt 26/11, chờ người dùng; (4) chưa commit.
- Bẫy: setup_paths.m không thêm `Model/validation/RealData/script`; Dr004 trở đi của JKK có góc bánh bằng không; a_y JKK tính bằng g; `python -I` cần thêm `-X utf8`; không dùng heredoc cho chuỗi tiếng Việt có dấu gạch ngược; trong ô bảng dùng `\abs{}`; máy không có pdftoppm (xem PDF bằng PyMuPDF); nhiều khung ghi cùng lúc nên chỉ commit file của mình, không dùng sync_repo.sh.

---

## BẢN NÉN

Nén lần cuối: Lượt 46 (2026-12-04; bản đầy đủ trước khi nén: `C:/Users/Admin/Desktop/Adaptive-EPS_backup_2026-12-04_historychat_verify_p1/`; lần trước: Lượt 22 và 12, bản ở Desktop/Adaptive-EPS_backup_2026-11-25_ và _2026-11-19_historychat_verify_p1/)

**Lượt 1-3 (2026-11-17): Golf JKK.** Tạo TheoDoi_KiemChung.md (giao thức đặt trước: chia tập theo file, tiền xử lý 20 Hz lọc 3 Hz, giả định thông số, ngưỡng T1-T4). Code: sim_cum23.m (Cụm 2+3 viết thuần; test_sim_cum23 so Tires.mdl + Bike2DOF.mdl, sai lệch 1e-15, PASS), load_jkk, golf_params (m 1380, L 2.63, l_f 0.45 L, Iz = m l_f l_r, n_st 15.6: giả định từ handoff), identify_cum23 (lsqnonlin), run_identify (tệp khớp Dr001_62A_M7A, Dr002_M6A, Dr003_M6A), run_evaluate (tệp kiểm tra Dr002_62A_M7A, Dr003_62A_M7A), diag_floor, run_sensitivity, diag_thesis_plant, diag_lag, run_deviation. Nhận dạng C_alpha_f 68 473, C_alpha_r 83 684 N/rad mỗi cầu, K_us 2.06 độ/g. T1 (NRMSE a_y 0.1-0.2 g ≤ 15 %) không đạt (25.6 %, khoảng tin cậy 18.6-34.0); T2-T4 đạt. Tuyến tính cho cùng NRMSE; dịch thời gian ±0.3 s không cải thiện; độ nhạy m ±10 %, l_f/L 0.40-0.50, Iz ±20 %: NRMSE 25.6-25.7 %, K_us luôn 2.06. Plant luận văn so với Golf: K_us 0.99, a_y NRMSE 54.4 %, yaw 12.9 %. Người dùng chốt kế hoạch hai phần (Phần 1 dữ liệu, Phần 2 STM32 PIL; bỏ P2, P3, P5-P8; bản cũ sao lưu Desktop/Adaptive-EPS_backup_2026-11-17_KeHoach_KiemChung_truoc_2_phan/) và BỎ NGƯỠNG sau khi thấy kết quả (TheoDoi 4.6 ghi số cũ, lý do, ngày). Sai số tuyệt đối a_y 0.19-0.27 m/s2 mọi dải, nhỏ hơn độ lệch a_y so với v·r (0.27-0.50 m/s2).

**Lượt 4-5 (2026-11-18): bộ KIT.** Tìm thêm dữ liệu: chỉ KIT "Multi-Surface Driving Maneuvers" (IONIQ 5, CC BY-SA 4.0, DOI 10.35097/44a91t97pmnha1k9) khả dụng; Mendeley không tải được, OpenLKA và comma kém phù hợp. Giải nén vào References/Dataset_KIT; 41 tệp, 13 tệp dynamic (867 s), có delta_stm_rad, a_y_ra, w_z_cor, v_x_cor, v_y_cor, F_trl, F_trr, beta_cog (một số tệp); v ≤ 16 m/s, a_y tới 1.25 g, góc bánh tới 35 độ; parameter.m: m 2254, L 3.0, l_f 1.563, l_r 1.437, Iz 2193, C_f = C_r 234 008 N/rad (hiểu là mỗi cầu), mu nhựa 1.1, đá lát 0.7. Giao thức KIT ghi trước (TheoDoi mục 9). sim_cum23 thêm độ trễ lốp p.sigma (test vẫn PASS); load_kit, run_kit (đệm KIT_segments.mat, khoảng 3 phút). Kết quả (mục 10): A0 a_y 0.94 m/s2, NRMSE 18.5 % [14.9-22.2], yaw 4.5 độ/s (13.8 %); A1 (σ 0.609 m), tuyến tính, động học như nhau: không phân biệt lốp và độ trễ; không có căn cứ đổi plant sang bản có độ trễ (đổi thì phải tìm lại từ CALIB). B0 khớp trên trainB: 12.9 %.

**Lượt 6-7 (2026-11-18): thông số Golf và chốt A0.** Thông số biến thể gần nhất (Golf VII Variant 1.4 TSI 150 PS 7-DSG): auto-data 2635 mm, 1293 kg; ADAC 2620 mm, 1357 kg (EU, gồm người lái); giả định khớp dưới 1 %, không chạy lại; phân bố tải cầu không có nguồn (TheoDoi mục 11; luận văn phải ghi "phiên bản gần nhất"). Người dùng chốt kết quả chính của KIT là A0; B0, B1 không dùng (TheoDoi 9.6); giữ A1, tuyến tính, động học, độ nhạy làm so sánh. Người dùng từng đề nghị chỉ lấy phần đẹp của mỗi bộ: đã từ chối, đề xuất chọn trước theo dải luận văn kèm bảng đầy đủ (người dùng chưa quyết).

**Lượt 8-12 (2026-11-18/19): bản thử 5.7, phần T_r, phản biện đầu.** Bản thử `Documents/Thesis/Verification/muc_5_7_kiemchung_thu.txt/.docx/.pdf` (thay mục 5.7 VDB; docx, pdf đã xóa 2026-11-25, txt còn); hình MATLAB nhãn tiếng Việt qua `plot_verification_thesis.m` (Hinh_KiemChung_KIT, _Golf, _TanXa). Rủi ro phản biện đã nêu: vòng tròn khớp hệ số (KIT A0 không khớp, Golf khớp trên tệp khác, động học 139.5 %); readme KIT không nói nguồn C_f. Phần 1c T_r (KeHoach 1.10, TheoDoi 12-13): `load_kit_tr`, `tr_thesis`, `test_tr_thesis` (PASS; chỉ so |α_f| < 0.6 rad vì khối dùng sgn·tan), `run_kit_tr`, `paired_kit_tr`; v ≥ 20 km/h, khớp 418 s, kiểm 129 s; khớp e_c 0.060, t_0 0.086 m (số luận văn 0.023, 0.025 cho NRMSE 68 %); M_w nhựa: luận văn khớp 16.2 % [10.3-28.6], cánh tay đòn hằng 27.0 %, tuyến tính 16.1 %; hiệu +10.9 [3.8; 19.7]; cả chuỗi 29.0, 29.8, 28.6 %; cánh tay đòn đo 0.144 → 0.124 → 0.098 m theo độ trượt chuẩn hóa; trên một mặt đường công thức bằng đường thẳng hai tham số (độ dốc 0.577), điểm chặn và phụ thuộc μ chưa kiểm. Lượt 12: phản biện giả định đầu (PhanBien_GiaDinh.md, sau thay bằng PhanBien_LuanVan.md); nén nhật ký lần đầu.

**Lượt 13-17 (2026-11-20): ghép Chương 6, phản biện mới, quy tắc luận văn, tên đề tài, A1-A2.** Ghép bản thử thành `draft/v2/ch6.txt` (xác thực) và `ch7.txt` (kết luận), bỏ mục VDB; số tài liệu: nháp Rajamani [16], Pacejka [17] thành luanvan Rajamani [17], Pacejka [18], KIT [27], JKK [28], auto-data [29], ADAC [30], VDB [31] (đã mở sách kiểm Rajamani PT (3.23) tr. 56-57 và Pacejka PT (7.7) tr. 341); trang JKK: người lái chuyên nghiệp có chứng chỉ, không nêu tuyến, giấy phép, năm; FHWA "over 77 percent ... rain or mist" đúng. `Documents/Thesis/PhanBien_LuanVan.md` (A1-A3, B1-B16, C, D, E). Lượt 15: `QuyTac_VietLuanVan.md` theo luận văn mẫu; txt2docx.py thêm @@L, @@TWOCOL, @@KV, @@BORDER, @@SECTION plain, thẻ <b>, <i>; build_thesis_v2.py đọc front_head, pubs, bio, refs_ieee (IEEE). Lượt 16: tên đề tài tiếng Việt thầy chốt "Điều khiển trợ lực lái điện cột lái theo mô-men lái mục tiêu khi hệ số bám mặt đường thay đổi"; tên tiếng Anh do mình dịch, chờ thầy duyệt. Lượt 17: A1 (renumber_thesis_refs.py quét tới @@END), A2 (ma sát tanh chỉ làm chậm khi bản đồ phẳng; `run_hold_check.m`, `tools/make_friction_decay.py`: cửa sổ 30 km/h, 0.30 g về 5.73 % từ giây 4; đổi "sai số xác lập" của e_rel thành "sai lệch giữ cua"); luanvan 102 trang. Sao lưu: Desktop/Adaptive-EPS_backup_2026-11-20_luanvan_truoc_chuong6_xacthuc/.

**Lượt 18-23 (2026-11-25): bỏ T_r, viết lại 6.1.** Bỏ phần xác thực T_r (độ lớn do e_c, t_0 tự chọn; công thức ngang đường thẳng, 16.2 so với 16.1 %; code giữ làm dự phòng, TheoDoi mục 13). Làm Chương 6 bản lẻ (không gộp khi chưa được bảo). IONIQ 5 (thông số tác giả): 18.5 % toàn bộ, 26.8 % trong vùng góc nhỏ, 15.5 % ngoài; nguyên nhân thông số tác giả thiếu tính không đủ lái, sai số tăng theo vận tốc (tỉ số 1.04 xuống 0.73); B0 khớp lại giảm sai số yaw trong vùng 17.6 xuống 4.1 %. Giả thiết góc nhỏ nằm ở góc trượt, chiếu lực bánh trước, v_y. Bài học: người dùng muốn bản lẻ, không tự gộp; "viết lại doc, pdf" của một phần là làm phần đó.

**Lượt 24-30 (2026-11-27, PC): mục 5.1 bản sáu chương.** Khung VERIFY_P2 và GOLF_B đã chạy lại Golf cách B (không lọc, 20-100 km/h, 0.4 g). Bỏ hệ số không đủ lái (K_us Golf 1.31-2.51, đối tượng 0.99; chỉ dùng khi bảo vệ), giữ một câu giới hạn. Viết bản riêng 5.1, chạy IONIQ cùng luật Golf (gộp 135 s: tác giả 14.9/7.8 %, luận văn 18.1/13.5 %, động học 15.9/8.0 %; 53 % mẫu góc bánh trên 10°). Người dùng chê Hình 5.1 theo thời gian đè đường; chốt BỎ IONIQ (tốc độ thấp, động học gần ngang, ít số đo), viết lại 5.1 chỉ Golf.

**Lượt 31-41 (2026-11-28/29, laptop).** Dựng lại file của PC từ bản xuất hội thoại; viết lại chữ 5.1 (40 và 47 % độ cứng; câu giới hạn dựa Bảng 5.2). Người dùng thấy hình theo thời gian trực quan hơn tán xạ: Hình 5.1 là đoạn 30 s chọn theo luật cố định, hai ô (góc bánh; a_y đo và mô hình thông số xe); độ dốc a_y 1.025/1.180, yaw 0.911/0.987 trong GolfB_S0_slopes.csv. Dọn file Chương 6 cũ. Repo tái cấu trúc: nguồn ở `draft/ch5/ch5_1/`, kế hoạch chung ở `Documents/Shared/`.

---

## NHẬT KÝ NGUYÊN VĂN

### Lượt 42 (2026-11-29, laptop) - Người dùng: "đang làm tới đâu rồi"

- Chỉ đọc (git, nhật ký, ch5_1.txt và ch5_1.md) và báo tình trạng; không sửa file luận văn.

### Lượt 43 (2026-12-04, PC) - Người dùng: "đã chạy các phần đến đâu, gồm những phần nào, trả lời được câu hỏi gì, riêng phần verify plant, theo update mới nhất"

- Chỉ đọc và báo. ch5_1.txt không đổi từ 29/11 (PDF xuất lại 02/12); 5.3 trong ch5.txt dùng đúng số Golf của 5.1. luanvan.txt hiện chỉ có tới Chương 2 (khung THESIS đang dựng bản mix) nên chưa chứa 5.1. Đề mục 5.1.x khác mục lục duyệt 26/11 (KeHoach_LuanVan mục 5 đang chờ người dùng).

### Lượt 44 (2026-12-04, PC) - Người dùng: "bỏ được phần lốp tuyến tính và hai kênh đo không, chỉ giữ kết quả ủng hộ mô hình"

- Chỉ trả lời. Đề xuất: bỏ cột tuyến tính (gộp thành một câu giới hạn: số đo nằm ở vùng lốp gần tuyến tính); hai kênh đo rút còn một câu vì cần để giải thích yaw của thông số luận văn tốt hơn; bỏ đoạn độ cứng theo kênh và đổi giả định; giữ động học, bốn cách chia (gộp vào câu), kết quả thông số luận văn. Không khuyên chỉ giữ kết quả thuận (hội đồng thấy yaw 8.3 so với 11.9 trong bảng). Chờ người dùng bảo.

### Lượt 45 (2026-12-04, PC) - Người dùng: "làm đi, xuất lại pdf"

- Rút gọn ch5_1.txt theo đề xuất Lượt 44; dựng ch5_1.docx/.pdf (4 trang, Word 0 vấn đề, đã xem trang). KHÔNG chạy build_thesis (thiếu ch1.txt, và tránh ghi đè luanvan.txt của khung THESIS). Cập nhật ch5_1.md. ch5.txt (5.3) không phải sửa; ch6.txt dòng 15 còn câu "số đo không phân biệt được lốp Magic Formula với lốp tuyến tính" (khung THESIS sửa). ch5.docx/.pdf chưa dựng lại. Sao lưu: Desktop/Adaptive-EPS_backup_2026-12-04_truoc_rut_gon_5_1. Chưa commit.

### Lượt 46 (2026-12-04, PC) - Người dùng: "viết lại md cho phần này, gen lại word và pdf sao cho hợp lí"

- Viết lại `draft/ch5/ch5_1/ch5_1.md` (file, câu hỏi, mạch nội dung, hình bảng, số chính kèm file, số đã bỏ để trả lời hội đồng, câu dễ gặp, việc còn lại, bẫy). Chỉnh bố cục ch5_1.txt không đổi số: đoạn bốn cách chia đứng ngay sau kết quả gộp; đoạn độ dốc trước đoạn dẫn Hình 5.1; 5.1.5 tách mỗi ý một đoạn. Dựng lại ch5_1.docx/.pdf (4 trang, Word 0 vấn đề, đã xem trang). Sao lưu: Desktop/Adaptive-EPS_backup_2026-12-04_truoc_viet_lai_md_5_1. Chưa commit. Đã nén nhật ký ở lượt này (sao lưu Desktop/Adaptive-EPS_backup_2026-12-04_historychat_verify_p1/).
