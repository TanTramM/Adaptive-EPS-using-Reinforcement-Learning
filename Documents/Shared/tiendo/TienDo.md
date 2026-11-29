# Tiến độ các việc đã làm (tóm tắt các kế hoạch đã đóng)

Viết 2026-11-29 khi dọn `Documents/Shared/`. Mỗi mục thay một file kế hoạch cũ đã xóa; bản đầy đủ còn trong git (trước commit dọn thư mục, ví dụ `git show 35914ef:Documents/Shared/<tên file>`). Số ghi ở đây chỉ để tra, không dùng làm căn cứ cho thiết kế mới. Kế hoạch còn dùng ở `../kehoach/`; luận văn ở `Documents/Thesis/KeHoach_LuanVan.md`.

## Hướng đề tài

- Blueprint học tăng cường (`Blueprint_OverAssist_RL.txt`): đề tài không dùng học tăng cường; hướng cuối là so Map, PID, MapPID.
- Trạng thái repo 31/10 đến 13/11 (`TrangThai_Repo_2026-11-13.md`): bài báo đủ sáu mục ngày 31/10; tham số ba bộ chốt từ lần chạy PIDBOOK 27/10 (Map K_max 6.77, e_rel 26.2 %; PID K_p 2.90, T_i 34.2 ms, T_d 23.3 ms, N 19.3; MapPID K_p 2.08, T_i 24.0 ms, T_d 23.3 ms, N 14.2).

## Ca chấm và chọn tham số

| File cũ | Việc | Kết quả hoặc trạng thái | Còn dùng ở |
|---|---|---|---|
| KeHoach_DREWS_v2.txt, DREWS_v2_LOCKED.txt | Bộ năm ca chấm 60 s, đã khóa 22/10 | Đã chạy, sau đó thay bằng SSW | code `make_cases('DREWS_V2')`, `Cases_v2/` |
| KeHoach_DREWS_v3.txt | Năm ca 100 s | Thay bằng SSW | `Cases_v3/` |
| KeHoach_ChonNhieuSeed.txt | Tìm trên một seed, chọn trên năm seed | Phương pháp nay mô tả trong `kehoach/QuyChuan_PhuongPhap.md` | code `select_multiseed.m` |
| KeHoach_SoMatPareto.txt | So mặt Pareto ba bộ trên năm seed chung 99990-99994 | Đã chạy; thiết kế cuối ở mục 16 phần Phương pháp | `Result/Compare/Pareto_common/`, `compare_pareto_common.m` |
| KeHoachMatlab.txt | Nhật ký chạy Matlab tìm tham số (tới 23/10) | Đã xong phần chọn thiết kế | cùng thư mục kết quả trên |
| KeHoach_PID_Sach.txt | Thiết kế lại khâu PID theo Åström-Hägglund, chạy lại 27/10 | Tham số chốt 27/10 là kết quả của đợt này | `pid.json`, `mappid.json` |

## Kiểm tra thêm (một phần đã vào luận văn rồi bỏ)

| File cũ | Việc | Kết quả chính | Nơi có số |
|---|---|---|---|
| KeHoach_DoBenThamSo.txt | Độ bền khi tám nhóm tham số xe đổi ±20 % | Map cuối ở mọi điều kiện; PID, MapPID sai lệch tĩnh STEADY dưới 0.6 % (Map tới 92 %); E_RMS ở SLIP của PID, MapPID tăng tới 71.7 và 76.6 % khi khối lượng +20 %. Đã bỏ khỏi luận văn 28/11; thay bằng gói K3 | `Result/Compare/Robust/` |
| KeHoach_WEAVE_HaiNhanh.txt | Vì sao MapPID kém PID ở WEAVE | Kém 10.93 ± 1.06 %; nhánh Map rất nhỏ; ba phép chẩn đoán đóng tối đa 0.9 % khoảng cách; giả thuyết hệ số PID chưa kiểm. Đã bỏ khỏi luận văn 28/11 | `Result/Compare/PID_vs_MapPID/` |
| KeHoach_MaSatCotLai.txt | Map với ma sát khô T_f = 0 | Ma sát là nguyên nhân chính của e_rel 26.2 % (còn 6.0 %) và độ lệch đổi dấu ở SLIP (+11.6/−9.3 % còn +1.5/+0.6 %). Còn dùng ở mục 4.2.5 và 4.5 | `Result/Compare/Friction/`, `run_friction_check.m` |
| KeHoach_NguoiLai.txt | Người lái theo lực tay | Chạy xong 48 lần; không trả lời câu hỏi đề tài, không đưa vào hướng chính | `Model/original/PRSM/Driver/` |

## Vehicle Dynamics Blockset (VDB), đã bỏ khỏi luận văn

| File cũ | Việc | Kết quả chính |
|---|---|---|
| KeHoach_Plant_VDB.txt | Thay Plant bằng khối VDB | S1 khớp Plant dưới 0.11 % trên bảy ca; bảng ánh xạ cổng; xong phần chính 06/11 |
| ChayTu_VDB_IO.txt | Đổi từng cổng hai khối VDB | VDB_TIRE 31/31 ca đạt; VDB_BODY 14/22 đạt (lệch chỉ do F_zF, F_zR) |
| KeHoach_VDB_ThanXe.txt | Ba bộ trên thân xe VDB | Cùng giả thiết thì trùng Plant (lệch tối đa 0.06 % với thân, 1.35 % với lốp và thân); thêm độ trễ lốp đổi E_RMS −7.7 đến +5.0 %, thứ hạng giữ 10/12 ô |
| GhiChu_VDB_Tire_KhuatMat.txt | Điểm chưa rõ của khối lốp VDB | Dải thử hẹp; lốp có M_z không độc lập vì khớp theo phương trình vệt bánh của Plant |

Code và kết quả VDB còn ở `Model/VDB/` và `Result/PRSM/Plant_VDB/`.

## Kế hoạch và nhật ký thử của từng bộ điều khiển (đã đóng, xóa 2026-11-29)

Bản đầy đủ lấy bằng `git show 35914ef:<đường dẫn>`. Lý thuyết bản đồ trợ lực còn ở `Documents/Notes/Controllers/LyThuyet_Map.txt`.

| File cũ | Nội dung | Kết quả hoặc trạng thái |
|---|---|---|
| Notes/Controllers/DieuKhien_PI.txt | Lý thuyết PI, PID, giới hạn của PI, quy tắc so mặt Pareto (mục A9, B4), nhật ký 10/2026 | Chốt không dùng lọc notch và feedforward; quy tắc so cả mặt Pareto nay ở quy chuẩn |
| DieuKhien_Linear.txt | PI, PID làm lại từ 10/10 | Dẫn tới bộ PID tuyến tính; tham số cuối chốt ở đợt 27/10 |
| DieuKhien_Map.txt, KeHoach_Map2_Dense.md | Map lead-lag, lưới chọn và bản Map2 dày hơn (21/10) | Chọn theo quy chuẩn 6.2 với g_band 0.707 tại 2 Hz; thiết kế dùng trong luận văn là bản chốt 27/10 (K_max 6.77) |
| DieuKhien_MapOpt.txt | Map thuần tối ưu đồng thời năm tham số, nhiều seed | Chạy xong hai lần (16 và 17/10); không dùng trong luận văn |
| DieuKhien_MapPID.txt, DieuKhien_MapPIDLag.txt | MapPID, MapPIDOpt, MapPIDLag | MapPIDLag và Opt đã chạy, không đưa vào luận văn; MapPID cuối là bản chốt 27/10 |
| DieuKhien_SMC.txt | SMC, ISMC (điều khiển trượt) | Chạy thử 10/10; không đưa vào đề tài |

## Ghi chú khác đã xóa

| File cũ | Nội dung |
|---|---|
| Paper/Outline/dan_y_04.md, dan_y_05.md | Dàn ý mục 4 và 5 của bài báo (30/10); bài đã viết xong, nội dung ở `Outline/04_*`, `05_*` và `paper.txt` |
| history/.../3D_modelling_plan.txt | Kế hoạch mô phỏng 3D (09/11); dựng thử, không dùng |
| history/tools/jobs/MAPPID_LAPTOP.md | Bàn giao chạy MapPID sang laptop (19/10); xong |
| tools/handoff_2026-11-27/README.md | Hướng dẫn hai script chép tạm (`make_ch6_standalone.py`, `board_run.m` đo thời gian bước PIL); hai script còn trong thư mục đó, `make_ch6_standalone.py` ghi đường dẫn cũ |
