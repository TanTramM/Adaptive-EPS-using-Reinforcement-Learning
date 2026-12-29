# Lịch sử repo: máy nào làm gì

File này do `tools/update_repo_history.py` cập nhật (phần tự động đọc từ git log; phần ghi chú tay ở cuối). Laptop và PC dùng chung một file qua develop.

<!-- AUTO-BEGIN (tools/update_repo_history.py rewrites everything up to AUTO-END) -->

## Máy

- PC (máy bàn chính, tên máy DESKTOP-G6T192V): chạy phần lớn mô phỏng và viết bài; nhánh làm việc cuối cùng đã gộp vào develop (trước là main).
- laptop: chạy song song phần việc chia cho nó (MapPID, một nửa Map và PID khi so mặt Pareto chung), thường đẩy lên nhánh phụ rồi gộp.
- Commit trước 2026-10-22 chưa ghi máy (hiện "?"): lúc đó làm trên một máy; từ nay mọi commit có tag [PC] hoặc [laptop] ở đầu (tools/sync_repo.sh tự thêm).

## Lịch sử commit theo ngày (mới nhất trước; sinh tự động từ git log, 242 commit)


### 2026-12-30 (PC 3)

- 01:10 ce504141 [PC] PPT: them slide du phong 24 (so do xe Golf VII) va 25 (STM32F411), loi noi va giai thich
- 01:04 8062c5ec [PC] repo_history updated
- 01:04 07f401cc [PC] PPT: slide bao ve 23 trang theo flow moi, so do khoi lay tu de an, ly do giu ban do, loi noi kem giai thich tung slide

### 2026-12-28 (PC 2)

- 23:20 ce9a1232 [PC] Merge release/company-machine vao develop (giu nhanh release cho may cty)
- 23:20 a035cf8f [PC] MAIL: ban de an tot nghiep gui thay phan bien (22/12, ban repo khong co ngay sinh, dia chi) va nhat ky khung MAIL

### 2026-12-25 (? 15)

- 10:59 98677fc0 [?] [cloud] Slide bao ve ban 10 phut: 20 slide theo template cua truong
- 10:44 514d42c4 [?] [cloud] Ke hoach slide: ghi cach dung template 16:9 cua truong
- 10:37 63932274 [?] [cloud] Ke hoach slide bao ve ban 10 phut: 15 slide chinh, mach chuyen moi
- 10:03 b513d607 [?] [cloud] Slide bao ve: chi giu cac so chac chan o kich ban SLIP
- 09:58 ca1968f8 [?] [cloud] Slide bao ve: bo so hinh, so bang, so phuong trinh, chi de ten
- 09:55 2f752b0b [?] [cloud] Slide bao ve: rut gon phan noi con 33 slide, doi hinh phan vi dieu khien
- 08:59 5bcbe32f [?] [cloud] Slide bao ve: them cach lap bang ban dau cua Map
- 08:03 e1e0fd03 [?] [cloud] Slide bao ve: them cac phan hieu chinh, danh gia, thu nghiem, ket luan va phu luc
- 07:32 eff10ed3 [?] [cloud] Ke hoach slide 17-37: muc noi ky, gon, luot va cac cho ly le yeu
- 06:46 dcabdbbf [?] [cloud] Them slide khau bu som - tre pha va ba cai tien cua PID
- 06:36 dae30a27 [?] [cloud] Doi nhanh chinh main thanh develop trong script va quy tac
- 06:33 9daae725 [?] [cloud] Gom ve mot ban PPT_main, xoa cac ban cu va ban nhap
- 06:29 0dbe5778 [?] [cloud] Ban ghep chi gom cac phan da lam (slide 1-14)
- 04:41 76c0d466 [?] [cloud] Phan bo dieu khien: slide 11-14 theo kieu moi
- 04:35 c12b4a1f [?] [cloud] Slide 8-10: chi con hinh, phuong trinh va giai thich ky hieu

### 2026-12-24 (? 10)

- 10:56 22d0ab5f [?] [cloud] PPT 01: slide 10 giữ hình xe nhìn từ trên với mô hình xe đạp
- 10:51 b2c0c28c [?] [cloud] PPT 01: slide 8-10 dùng hình trong quyển đề án, chỉ slide 7 giữ hình 3D
- 10:47 9afec003 [?] [cloud] PPT 01: tách phần mô hình thành 4 slide (7-10), thêm hình 3D cột lái, bánh xe, thân xe
- 10:36 9e900863 [?] [cloud] PPT 01: dựng lại phần mô hình thành slide 7-8 theo bố cục mới
- 10:30 8024cd16 [?] [cloud] Gọi là "đề án tốt nghiệp" trong toàn repo; phần 00: hình 3D slide 2, chữ nhỏ hơn, thêm nội dung
- 10:05 94612f96 [?] [cloud] PPT 00: them slide 2 gioi thieu he thong lai, phan 00 gom 6 slide; FLOW 23 slide
- 09:37 3b835f82 [?] [cloud] PPT 00: dung lai 5 slide (bia, van de, de xuat) theo FLOW, bo cuc moi, part_00.py
- 09:33 c0a390a5 [?] [cloud] PPT: FLOW_BaoVe.md ghi moi slide noi gi, bo cot lay tu va thoi gian
- 09:32 140a3c4b [?] [cloud] PPT: rut FLOW_BaoVe.md con 22 slide chinh, khoang 17 phut, it so
- 09:30 ab559fe9 [?] [cloud] PPT: them FLOW_BaoVe.md, de xuat thu tu trinh bay (cho duyet, chua sua slide)

### 2026-12-18 (? 22, PC 2)

- 10:43 0747b571 [?] [cloud] PPT: doi Chay them thanh Thu nghiem (05_ThuNghiem), them ban ghep 99_BaoVe_Full va merge_parts.py
- 10:41 aef3ebce [?] [cloud] PPT: cong thuc kieu 4 (chu nghieng, chi so dung to hon) cho ca 7 phan, mathtext.py dung chung
- 10:34 bddb284d [?] [cloud] PPT: thu muc test/ cho thu nghiem, quy tac ten theo luan van, slide thu chi so duoi
- 10:21 b61a948d [?] [cloud] PPT 03_HieuChinh: 4 slide (12-15) kem pdf va loi noi
- 10:20 5ee24eea [?] Merge remote-tracking branch 'origin/release/company-machine' into release/company-machine
- 10:20 7a1b0f7d [?] [cloud] PPT 05_ChayThem: 3 slide (20-22) kem pdf va loi noi
- 10:19 a3febe78 [?] [cloud] PPT 06_KetLuan: slide 23-24 va 8 slide du phong (25-32), 13 cau hoi hoi dong, loi noi, nhat ky
- 10:19 2ebc0627 [?] [cloud] PPT 02_BoDieuKhien: dung lai bang part_02.py (bo chu dam lam nhan), pdf soat bang anh
- 10:18 f75ad8ce [?] [cloud] PPT phần 04 Đánh giá (slide 16-19)
- 10:13 501856bb [?] [cloud] QuyTac_PPT: viet lai gon, cap nhat toan bo quy tac lam ppt
- 10:12 18561825 [?] [cloud] PPT 02_BoDieuKhien: 4 slide (8-11) kem pdf va loi noi
- 10:09 966db161 [?] [cloud] PPT 00, 01: soat PDF bang anh, sua cong thuc slide 5-7, quy tac soat anh
- 10:02 f21ea467 [?] [cloud] PPT: cong thuc la chu co chi so duoi that, bo Equation goc; dung lai phan 00 va 01
- 09:20 e1a67a2f [?] [cloud] PPT 01_MoHinh: 4 slide mo hinh (slide 4-7) kem pdf va loi noi; build theo phan
- 09:09 e945f9cd [?] [cloud] PPT 00: co dong con 3 slide, them lai anh cot lai
- 08:59 1b25188f [?] [cloud] PPT 00: bo anh/hinh khong phai cua Tan va bang tong quan, quy tac khong lap
- 08:00 d40f4bee [?] [cloud] PPT: thu muc 00_DatVanDe_DeXuat (pptx+pdf+loinoi), cap nhat QuyTac_PPT
- 07:55 be677740 [?] [cloud] PPT phan 00: Dat van de + De xuat giai phap (slide 1-5) kem loi noi
- 07:53 d2a68a28 [?] [cloud] QuyTac_PPT: sua loi chinh ta
- 07:53 124630b2 [?] [cloud] QuyTac_PPT.md: gop quy tac lam slide bao ve vao mot file, tro tu CLAUDE.md va ke hoach
- 07:49 3bb6ee02 [?] [cloud] CompanyMachine: dung nhanh release/company-machine, merge qua lai voi main
- 07:43 e9f5973e [?] [cloud] CLAUDE.md: them che do CompanyMachine (commit+push moi luot de xem tren may cty)
- 01:04 682cba08 [PC] repo_history updated
- 01:04 bea5145b [PC] Khung PPT: kế hoạch thuyết trình bản 3, 15 phương án theme, đợt 1 slide 1-5 (theme 03) trong BaoVe_LuanVan_v3.pptx, mã build_v3.py và make_themes.py, nhật ký Lượt 8-10 và nén

### 2026-12-16 (? 4)

- 15:40 77817152 [?] [cloud] historychat_ppt: sua Luot 5
- 15:40 c3c1282d [?] [cloud] repo_history: ghi chu khung PPT
- 15:40 733aaa2b [?] [cloud] Khung PPT: ke hoach thuyet trinh, file PowerPoint bao ve (28 slide + 6 du phong), ma dung slide, nhat ky historychat_ppt
- 00:42 96ecf390 [?] Ignore personal assignment sheet; log history rewrite

### 2026-12-15 (laptop 2)

- 15:13 83f1596e [laptop] repo_history updated
- 15:13 734d6b0d [laptop] Thesis viet: chi tieu 1.7 (JND 10 %), Bang 4.7, gop Hinh 2.3 vet lop, bo chu thich MATLAB, dung lai luanvan 118 trang

### 2026-12-11 (PC 2)

- 02:39 ac561019 [PC] repo_history updated
- 02:39 71724437 [PC] Revise Vietnamese thesis after advisor comments, merge luanvan (116 pages), add review checks R0-R6

### 2026-12-10 (PC 1)

- 02:17 6b4e9c60 [PC] Complete English thesis draft (ch1-ch6, luanvan_eng) and standalone A/B/C reviewer report

### 2026-12-09 (PC 2)

- 01:01 c0e92b47 [PC] repo_history updated
- 01:01 ce5998ff [PC] Thesis eng: abstract_mix (nen Gemini), tao lai others.txt, dung luanvan_eng 13 trang; them thu muc Thesis/eng, viet va nhat ky cac khung

### 2026-12-07 (PC 2)

- 09:34 9bdd909a [PC] repo_history updated
- 09:34 f64341e9 [PC] Abstract: folder lam lai (claude, gemini, mix), xoa abstract cu va ch1_eng, nhat ky cac khung

### 2026-12-06 (laptop 2)

- 19:53 41c0514f [laptop] repo_history updated
- 19:53 2626d3ca [laptop] Thesis: section 4.8 sensitivity to vehicle parameters, line spacing 1.5 and captions kept with figures and tables (figure placement), Tom tat and Abstract revised after advisor comments, first page removed, draft/abstract folder

### 2026-12-05 (PC 2)

- 01:51 80b20a6f [PC] repo_history updated
- 01:51 f1be1db2 [PC] Luan van ban trinh thay (ch1-ch6 mix, Tom tat/Abstract, build_thesis), quet do nhay K3b (metrics, tom tat), hinh ch2/ch3, nhat ky cac khung

### 2026-12-04 (PC 2)

- 00:55 8e278b87 [PC] repo_history updated
- 00:54 9c57e26d [PC] Chapters 1-3 claude/gemini/mix drafts, chapter 2 figures for Eqs. 2.11-2.12 and caster, zero trail sentences; PIL saturation count and notes; K2 metric sensitivity and Robust_v2 results; session logs

### 2026-12-02 (PC 1)

- 00:12 8c200939 [PC] Snapshot 02/12: Chapter 1 rewritten, section 5.2 and PIL real-time ECU mode (code, results, figures), thesis plan with update log, K3 run plan and draft ranges, session logs

### 2026-11-29 (laptop 4)

- 13:29 b186b62a [laptop] repo_history updated
- 13:29 3c1b9794 [laptop] Documents/Shared reorganised (kehoach, quytac, phanbien, tiendo): standards and method merged, thesis plan and critique moved in, closed plans and old controller notes removed and summarised
- 12:56 35914efa [laptop] repo_history updated
- 12:56 e363676b [laptop] Thesis restructured into per-chapter folders (draft/others, ch1-ch6, ch5_1, ch5_2), chapter 1 rewritten, critique fixes; verification and old drafts removed; laptop backups zipped into backup/

### 2026-11-28 (? 1)

- 00:40 d230f620 [?] temp_tracking

### 2026-11-27 (PC 10, laptop 3)

- 22:21 d90d2718 [laptop] Thesis v3: chapters 4-6, appendices A-C, references, publications, biography assembled (luanvan_v3.txt); C1-C5 docx/pdf; luanvan.pdf replaced; thesis log compressed
- 22:21 5aada21d [laptop] repo_history updated
- 22:21 c3e07369 [laptop] VERIFY_P2: muc 6.2 PIL rieng (chi MIL so PIL), hinh kien truc PIL, cap nhat tracking
- 12:33 535c4426 [PC] repo_history updated
- 12:33 d559b583 [PC] References: add jkk_dataset_03 (no stated licence, repository must stay private); GOLF_B log compressed
- 12:30 d833d77c [PC] repo_history updated
- 12:30 e64ea521 [PC] References: add the extracted KIT dataset (CC BY-SA 4.0, DOI 10.35097/44a91t97pmnha1k9) with attribution
- 11:48 6c12f5a7 [PC] repo_history updated
- 11:47 970f9619 [PC] Thesis v3: six-chapter restructure per advisor comments, front matter and chapters 1-3 (docx, pdf), thesis chat log
- 11:39 42a09b88 [PC] repo_history updated
- 11:39 2bf6242b [PC] Thesis chapter 6: rewrite of the opening and the Golf section (way B, unfiltered), new Figure 6.1, standalone docx and pdf
- 10:48 23571c90 [PC] repo_history updated
- 10:48 4936c9ba [PC] Thesis verification: PIL sub-project on STM32F411, Chapter 6 standalone, Golf VII rerun (way B, unfiltered), KIT diagnostics, tracking logs

### 2026-11-20 (PC 2)

- 17:50 f9a05ad4 [PC] Results, history archive, VDB temp_test outputs
- 17:50 c2ea3562 [PC] Thesis: new title (target steering torque), Chuong 6 verification, front matter per sample, IEEE refs, review notes

### 2026-11-13 (? 3, laptop 1)

- 22:10 6d7081ff [laptop] Thesis: table alignment fix, trim analysis notes (@@END), 11 candidate figures, progress file
- 18:52 866290ae [?] Repo status summary 2026-11-13, tracking logs, plans and weekly report
- 18:37 8224d10d [?] Thesis data, models and scripts used by the thesis
- 18:32 b6be0188 [?] Thesis: complete draft (ch.6, front matter, appendices, renumbered refs)

### 2026-11-07 (PC 2)

- 09:39 6d3a8b01 [PC] VDB tyre: PID/MapPID SSW with and without Mz, detailed deviation analysis, Vietnamese report
- 01:07 45c5c5e9 [PC] VDB: restructure Model/, realistic VDB tyre (lag + Mz, bounded trail fit), SSW for Map/PID/MapPID, report

### 2026-11-06 (? 1, PC 4, laptop 2)

- 21:13 c0965373 [?] 6/11
- 20:13 a8e4b341 [laptop] VDB_TIRE: thu doi tung cong (31/31 ca cham DAT, 18 ca ghi nhan), 0 phat hien loi anh xa
- 20:11 075abf53 [laptop] VDB_BODY: thử đổi từng cổng (14/22 ĐẠT), 6 phát hiện
- 17:23 5db07431 [PC] repo_history updated
- 17:23 3b5769df [PC] Cap nhat tracking va ke hoach Plant_VDB cho may khac
- 16:27 03d17b68 [PC] repo_history updated
- 16:27 e4d93203 [PC] Plant_VDB: kiem tra theo rui ro (muc 11), sua a_y g chuan, them script check/audit/compare

### 2026-10-31 (? 1)

- 00:57 0334a3d3 [?] 31-10

### 2026-10-28 (PC 2)

- 01:40 320bbd02 [PC] repo_history updated
- 01:40 ec0feef5 [PC] Mục 2-3 tiếng Anh và Việt, Fig 3-6 vẽ lại (một khối controller, T_a,cmd), rule viết như người trong CLAUDE.md

### 2026-10-27 (PC 8, laptop 9)

- 23:38 4ef20a27 [PC] SSW for Map and MapPID on seeds 99999-99995
- 17:09 87bba469 [laptop] L8-L9 MapPID: margin xong, thiết kế cuối trên mặt đủ cổng, mappid.json
- 16:38 64ace583 [laptop] L7 pha 2 MapPID id 1-4 (w5-w8 lấy bản của PC)
- 16:48 31d53f44 [PC] PID SSW on seeds 99999-99995 (user change: common SSW seeds, no local SSW seeds)
- 07:31 ae72a782 [PC] pidbook log: summary table, pid.json book parameters
- 07:30 e0878032 [PC] PIDBOOK_PC_DONE
- 04:56 d5406e46 [laptop] L6 pha 1 MapPID id 1-4 hoàn tất
- 04:25 85487748 [laptop] chuẩn bị runner L6 seed chung MapPID
- 04:25 2dd90b8b [laptop] L3-L5 hoàn tất lưới và chọn tạm MapPID
- 04:01 9ead9946 [laptop] L3 tiến độ lưới MapPID sau một giờ
- 02:58 4aa5da5b [laptop] thêm runner bền bỉ cho lưới MapPID
- 02:57 bbfe1517 [laptop] L2 tham số hóa lại MapPID theo sách
- 02:55 dae597be [PC] PID book redesign code, test_pid PASS, pipeline and log
- 02:55 865b5716 [PC] PID book redesign: code (u2x via K,Ti,Td,N; Kaw=sqrt(Ki/Kd); Td<Ti gate), legacy results moved, pipeline
- 02:51 9c7040e6 [laptop] L1 lưu kết quả MapPID cũ
- 02:46 b24c77e2 [PC] PIDBOOK_PLAN_PUSHED flag
- 02:46 1ac2c697 [PC] PID book redesign plan and paper edits

### 2026-10-24 (? 1)

- 00:48 b8d6e1ae [?] 24-10

### 2026-10-23 (? 5, PC 16, laptop 7)

- 22:30 fdc5b066 [?] update 23/10
- 16:28 06544e15 [PC] repo_history updated
- 16:27 a98784b6 [PC] SSW (STEADY, SLIP, WEAVE) run on three controllers, SLIP v4, DREWS v3 plan and lock, repo_history and sync tools, cleanup of old scripts
- 12:13 2672ac7b [?] DREWS v3 rerun on the final designs: summary tables and black-and-white figures
- 10:37 3403405e [?] DREWS v2 all three controllers: combined long csv
- 04:36 3cc28d22 [PC] Pareto common PC: P6 report, figures, section 16, final done
- 04:35 bcd27693 [PC] Pareto common PC: DREWS v2 on final designs (P5), figures with final designs
- 04:25 a215c156 [PC] Pareto common PC: margins complete, final designs selected and written to json (P3, P4)
- 04:15 379aaa60 [laptop] Merge laptop L1 (Map tail margins)
- 04:15 b08946f7 [PC] Pareto common PC: P2 tail margins
- 04:02 1e53d4f1 [PC] Pareto common PC: P1 margin results
- 03:08 01051c69 [laptop] Pareto common (laptop): L1 Map tail margin done (17 points, 17 pass), MT_LAPTOP_DONE
- 03:02 bdeddda2 [PC] Pareto common PC P0: margin Mode/Rmax/Rmin/List, taillist, select; M_GO
- 02:58 ec102933 [laptop] Merge remote-tracking branch 'origin/auto/pareto-common' into auto/pareto-common-laptop
- 02:54 028de3b0 [?] Two-machine plan: final design picked on the common-seed fronts, then DREWS v2; prompts for two new frames
- 02:53 94dd2846 [laptop] Pareto common (laptop): log L1 start
- 02:41 4b649a63 [PC] Pareto common PC: log turn 10 (overnight plan outline)
- 02:38 b690b819 [PC] Pareto common PC: stopped and cleaned unintended margin run
- 02:29 e797d044 [PC] Pareto common PC: log turn 8
- 02:22 79b6f2dd [PC] Pareto common PC: log turn 7
- 02:18 33a4b40a [?] Add KeHoachMatlab.txt: run history, scripts, division of work, cleanup list
- 02:11 65e2adc8 [PC] Pareto common PC: status after phase 2, margin plan
- 02:05 38774083 [PC] Pareto common PC: phase 2 done, new search-flow figure
- 01:11 b37b361e [laptop] Pareto common (laptop): phase 2 (workers 7-10) done, P2_LAPTOP_DONE
- 00:38 86869a27 [laptop] Pareto common (laptop): merge P2_GO, start phase 2; log
- 00:40 14a98852 [PC] Pareto common PC: P2_GO (phase 1 complete on both machines)
- 00:40 729ace86 [laptop] Merge origin/auto/pareto-common-laptop (phase 1 Map/PID workers 7-10); marker files: laptop version
- 00:39 061ac842 [PC] Pareto common PC: phase 1 done on PC

### 2026-10-22 (? 15, PC 6, PC+laptop 1, laptop 7)

- 23:33 7e74177f [laptop] Pareto common (laptop): phase 1 of Map and PID (workers 7-10) done, P1_LAPTOP_DONE
- 23:07 72f17c82 [PC] Pareto common PC: paused by user request
- 23:04 6dfbe4ee [PC] Pareto common PC: log, stopped duplicate ids 7-10
- 22:59 72b660ad [PC] Pareto common PC: progress, take ids 7-10 locally
- 18:16 500874a7 [PC] Pareto common PC: stop for two-machine Map run; pipeline ids and sync points; csv snapshot
- 18:13 6daeff81 [laptop] Pareto common (laptop): pipeline honours MATLAB_TEMP from the environment (no D drive on the laptop); log
- 17:38 d7f1a70d [laptop] Merge origin/auto/pareto-common-laptop (MapPID 211 points x 5 seeds, margin, MAPPID_DONE)
- 17:38 c8aa6c4e [PC] Pareto common PC: progress snapshot (PID phase 1, Map)
- 17:05 de367522 [laptop] Pareto common (laptop): MapPID margin done, MAPPID_DONE; fix aggregate size error in compare_pareto_common.m line 162
- 16:29 51cf3261 [?] Pareto common: amendment A (noise-band set, 6 workers), code and plan
- 15:51 914aa71f [laptop] Pareto common (laptop): MapPID phase 2 done (211 points x 5 seeds), log
- 15:24 29effb6a [PC] Pareto common PC: partial Map results, pipeline script, log
- 12:38 94e2bff0 [laptop] Pareto common (laptop): MapPID phase 1 done (38 points x 5 seeds), pipeline script, log
- 11:56 376cd0ab [?] Pareto common: compare_pareto_common.m, figure script, check 2.3 PASS, CODE_READY
- 11:29 ed9e7249 [?] Plan v2: background-script waiting for cross-machine handoff
- 11:27 d91d3b8a [laptop] common log: laptop waiting mechanism for Pareto comparison
- 11:26 7a76e927 [?] Plan v2 content (previous commit kept v1 text by mistake): one candidate rule for all controllers
- 11:25 70c2b360 [?] Plan v2: common-seed Pareto comparison with one candidate rule for all three controllers
- 11:16 d32eef87 [PC+laptop] Plan: split common-seed Pareto comparison across PC (Map, PID) and laptop (MapPID)
- 11:13 fa937347 [?] Plan: common-seed Pareto front comparison of Map, PID, MapPID on CALIB v2 (seeds 99990-99994)
- 02:50 6f9d9c04 [?] MapPID plug-in: DREWS v2 seeds 99995-99999 done, summary, log
- 02:41 cfe11f73 [?] Merge origin/auto/drews-v2 (DREWS v2 locked) into auto/mappid-plug
- 02:41 c615d4be [?] MapPID plug-in: D and C done, report, log
- 02:23 55587d36 [?] MapPID plug-in: grid P1B1 done (598 points) and PID block chosen; fix run_mappid_plug_dc
- 01:33 6e5bfe4a [?] DREWS v2: PID and Map run on seeds 99995-99999 (Cases_v2), summary, log
- 01:12 e8cdefda [?] DREWS v2: five 60 s scoring cases, new report-only metrics, lock file (cases frozen)
- 00:57 091da63d [?] MapPID plug-in (PhuongPhap 15): run, select, check, D/C scripts, pipeline; MATLAB_TEMP override
- 00:53 f1ad8374 [?] Plans for overnight runs: MapPID plug-in on fixed Map (section 15), DREWS v2 overnight operation
- 00:48 abdd4c16 [?] update 22-10

### 2026-10-20 (? 9, laptop 1)

- 23:13 b7d62bba [?] MapPID: hand off stopped S1 attempt and resilient runner
- 11:06 00aa4ac3 [?] Audit complete Map2 margin failure and avoid empty margin pools
- 10:57 abade766 [?] Preserve completed independent Map2 grid and verified recovery history
- 10:40 10b6c463 [?] Recover native MATLAB crashes per worker without stopping healthy peers
- 10:34 f761c976 [?] Use RAM-sized ordered margin pools and verify six-variable selection
- 10:25 14ee16fd [?] Validate six-variable handoff provenance and clean orphaned batch engines
- 10:21 43f52af3 [?] Record five-worker launch and report six-variable starting regions
- 10:19 42ad506e [?] Add independent Map2 and MapPID6 search with resumable desktop handoff
- 02:18 54b12649 [?] Automate desktop S2 with ten percent RAM reserve
- 01:03 d2ef81d6 [laptop] Automate desktop Map handoff and laptop S1 to S2 continuation

### 2026-10-19 (? 2)

- 23:08 d8951682 [?] MapPID: make S2 handoff resumable
- 19:45 9c2f161f [?] update mappid scan

### 2026-10-18 (? 4)

- 17:20 fc52156f [?] MapPID: state before the restart from scratch (e_max 5 percent, 250 evaluations per chain, partial extension to 450 of chain 1; patternsearch dropped from selection pool)
- 10:41 44eb6fd0 [?] Logs: common turns 94-102, MapPID log; rule: write the log before committing
- 10:37 979abfd2 [?] Remove stray Fig4_pareto copies from the repo root (the maintained version is Figures/matlab/Fig4_pareto_package)
- 10:37 96254653 [?] CALIB v2 runs: Map, PID, MapPID tuned with the common optimisation method; paper/intro drafts, new figures, references

### 2026-10-17 (? 1)

- 10:18 e344b343 [?] Common multi-seed selection method: MapOpt run 2, MapPIDOpt, PIDOpt, DREWS on 5 scoring seeds, report

### 2026-10-16 (? 4)

- 17:38 a95a8a90 [?] Log: MapOpt name collision with the MapPID frame plan
- 17:38 fbd74d4f [?] MapOpt (Map re-optimised with the MapPID method), cross-seed CALIB table for Map, MapOpt, PID, PIDOpt, MapPID
- 15:03 83af5d99 [?] Snapshot before re-running Map, PID, MapPID with the simultaneous-optimisation method: PIDOpt, PIDLag, MapPIDLag work, QuyChuan and notes updates
- 14:51 ddb92247 [?] Paper drafts v6-v7 and figures for Map, PI, PID selected by the grid-sweep method

### 2026-10-14 (? 1)

- 02:17 2990a945 [?] add paper

### 2026-10-12 (? 1)

- 23:54 fcc3ae4c [?] Commit the work of the Map, PI, PID, SMC frames and the paper draft

### 2026-10-10 (? 6)

- 14:48 389508f3 [?] Snapshot before renaming CALIB/DRY/SLIP/WEAVE (work of the three frames)
- 10:26 3e1bb2a6 [?] Give PI its own color in compare plots, regenerate Map vs PI/SMC/ISMC comparisons and outline docx
- 09:47 63bcc495 [?] Add thesis and paper outline docx with current results
- 09:44 9bd39b0e [?] Add Architect_new.drawio: full closed-loop architecture (general controller using all measured signals)
- 09:19 d2efdcc4 [?] Update SMC, add ISMC, PI/Map test-case results, tracking logs
- 08:15 af84d5ba [?] clean up

### 2026-10-07 (? 2)

- 23:40 1d15600e [?] Refactoring
- 01:44 343c7468 [?] update pi 2k and map 2k

### 2026-10-04 (? 1)

- 23:14 89ac4aaa [?] Snapshot before rebuilding the closed-loop framework (Plant -> Sensors -> controller -> Actuator)

### 2026-10-03 (? 1)

- 01:09 1ac7e2e5 [?] update word

### 2026-10-02 (? 4)

- 19:29 360767a4 [?] Compare Map, PID and SMC pairwise under combined sensor noise
- 18:40 ca91f8f3 [?] Compare Map/PID/SMC per test case under sensor noise (level high)
- 17:03 7949f7fd [?] Add per-case Map/PID/SMC comparison charts (T_s, e_T, T_a)
- 16:47 8c8dd3d3 [?] update sensor

### 2026-09-29 (? 1)

- 00:28 f4c71b79 [?] update map

### 2026-09-26 (? 1)

- 03:23 9e44866b [?] update PID model

### 2026-09-24 (? 1)

- 02:35 a84f253a [?] update plant

### 2026-09-23 (? 1)

- 01:18 7d0259a9 [?] update cum 1 thanh xoan

### 2026-09-18 (? 2)

- 22:55 c9f89b50 [?] update doc
- 21:26 a9525543 [?] update plant and ref

### 2026-09-12 (? 2)

- 02:50 7e8b0752 [?] update model
- 02:50 0291112b [?] update code

### 2026-09-09 (? 1)

- 00:45 a07cdadc [?] update all plant s-func

### 2026-09-08 (? 1)

- 00:38 265d7a3a [?] update s-func steering

### 2026-09-05 (? 4)

- 09:50 2c73aa69 [?] update pacejka model
- 09:07 5277025e [?] update model
- 00:37 f1f72e6e [?] update json
- 00:25 584377df [?] Update USC, TB, AM

### 2026-09-04 (? 2)

- 23:07 889ba6fd [?] add references
- 20:10 cc54c7a7 [?] Update USC and TB

### 2026-08-27 (? 1)

- 22:54 59b8563d [?] no message

### 2026-08-22 (? 1)

- 00:33 266e4d5a [?] update note

### 2026-08-21 (? 1)

- 23:12 c8afe75e [?] init

### 2026-08-10 (? 1)

- 21:57 f5957e6f [?] Initial commit

<!-- AUTO-END -->

## Ghi chú tay (ai chạy gì, file kết quả ở đâu; thêm bằng --note)
- 2026-10-23 16:27 [PC] Gộp toàn bộ vào main, xóa nhánh phụ; thêm tools/update_repo_history.py và tools/sync_repo.sh. SSW (ba ca STEADY, SLIP, WEAVE) chạy xong trên PC: Result/Controllers/<Ctrl>/Cases_ssw/, tóm tắt Result/Compare/SSW_summary/.
- 2026-10-28 01:40 [PC] Viết lại Abstract, Introduction, mục 2 và 3 theo quy tắc viết như người; hình Fig 4-6 mới ở Figures/new/main/28-10/ (chưa đưa vào docx); paper_ENG.docx chưa gen do Word khóa file; PDF chưa xuất
- 2026-11-06 16:27 [PC] Chay lai baseline: make_plant_baseline; ket qua trong Result/PRSM/Plant_VDB, .mat khong commit
- 2026-11-06 17:23 [PC] Doc muc 0 cua historychat_common.md va khoi TIEP TUC TU MAY KHAC o dau KeHoach_Plant_VDB.txt
- 2026-11-20 17:39 [PC] luanvan.docx/pdf regenerated (101 pages); rebuild: bash tools/rebuild_thesis_v2.sh
- 2026-11-27 10:48 [PC] 2026-11-27: PIL (PIL/, ket qua PIL/results), Chuong 6 ban le (Documents/Thesis/Verification/chuong6_xacthuc.*), chay lai Golf cach B (Result/Verification/RealData/GolfB, nhat ky Tracking/historychat_golf_b.md co muc Lam tiep tren may khac). Khong co trong git: References/Dataset_JKK, Dataset_KIT, PIL/docs/backup, scratch.
- 2026-11-27 11:39 [PC] 2026-11-27: Chuong 6 ban le viet lai den het muc Golf (Documents/Thesis/Verification/chuong6_xacthuc.pdf). Viec cho sua: bo phan he so khong du lai (Tracking/historychat_golf_b.md).
- 2026-11-27 11:48 [PC] 2026-11-27: luan van ban sap xep lai 6 chuong, phan dau va Chuong 1-3 (Documents/Thesis/draft/v3/luanvan_v3_C1-C3.pdf, 52 trang); viec treo trong Tracking/historychat_thesis.md
- 2026-11-27 12:30 [PC] 2026-11-27: them References/Dataset_KIT (ban giai nen, 164 MB, CC BY-SA 4.0) vao git. Dataset_JKK chua day (nguon khong ghi giay phep), tai tu https://jkk-research.github.io/dataset/jkk_dataset_03/ va giai nen vao References/Dataset_JKK/jkk_dataset_03/.
- 2026-11-27 12:33 [PC] 2026-11-27: repo da chuyen RIENG TU; them References/Dataset_JKK/jkk_dataset_03 (58 MB, khong co giay phep dang lai: khong chuyen cong khai lai neu chua xoa khoi lich su).
- 2026-11-27 22:21 [laptop] Lượt 34 VERIFY_P2: Documents/Thesis/Verification/muc_6_2_pil.pdf; hình bằng tools/make_fig_thesis_ch6_pil_arch.py; kèm file dở của khung THESIS và GOLF_B
- 2026-11-29 12:56 [laptop] 2026-11-29 [laptop]: luan van tai cau truc (draft theo chuong, dung bang tools/build_thesis.py); ban sao luu laptop den 29/11 trong backup/*.zip
- 2026-11-29 13:29 [laptop] 2026-11-29 [laptop]: Documents/Shared gom lai thanh kehoach, quytac, phanbien, tiendo; file ke hoach cu xoa va tom tat trong Shared/tiendo/TienDo.md
- 2026-12-04 00:55 [PC] Robust_v2 (including raw 1 ms signals, about 0.9 GB) and MetricSens results in Result/Compare; chapter drafts in Documents/Thesis/draft
- 2026-12-05 01:51 [PC] Dung luanvan (98 trang) bang tools/build_thesis.py --docs. Tin hieu tho quet K3b (t0_*, ec_*) con tren PC, chua commit.
- 2026-12-06 19:53 [laptop] luanvan 112 trang dung bang tools/build_thesis.py --docs; muc 4.8 tinh tu Result/Compare/Robust_v2/*/*_metrics_*.csv; chua co tong hop K3b dang file (can tin hieu tho tren PC)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
- 2026-12-07 09:34 [PC] Chua chep abstract_mix vao others.txt, cho nguoi dung chot
- 2026-12-11 02:39 [PC] Luận văn Việt: sửa ch1-ch6, ghép viet/luanvan 116 trang. Chạy thêm R0-R6 (Result/Compare/Review, Result/Verification/RealData/GolfB/Review); tín hiệu thô *_sig/*_branch không commit, chỉ có trên PC.
- 2026-12-15 15:13 [laptop] Khung THESIS Luot 79; xem KeHoach_SuaLuanVan_11.12.md
- 2026-12-16 22:40 [cloud] Khung PPT (Claude cloud): thêm Documents/Thesis/viet/thuyet_trinh/ (KeHoach_ThuyetTrinh_BaoVe.md, BaoVe_LuanVan_TramMinhTan.pptx 28 slide + 6 dự phòng, bản PDF xem trước) và tools/ppt_baove/ (build.js pptxgenjs, eqs.py matplotlib; đường dẫn đang là /tmp/ppt của máy cloud). Phần tự động chưa dựng lại vì bản clone cloud là shallow (51 commit); lần sync_repo.sh kế tiếp trên PC/laptop sẽ dựng lại.
- 2026-12-18 01:04 [PC] Khung PPT: dựng đợt 1 slide 1-5 bằng tools/ppt_baove/build_v3.py ra Documents/Thesis/viet/thuyet_trinh/BaoVe_LuanVan_v3.pptx (chờ duyệt); 15 phương án theme trong thuyet_trinh/tt/Theme_15_phuong_an.pptx
- 2026-12-30 01:04 [PC] Slide bao ve 23 trang (Documents/Thesis/viet/thuyet_trinh/PPT_main), loi noi PPT_main_loinoi.md
- 2026-12-30 01:10 [PC] Them slide du phong 24-25 (Golf VII, STM32F411) vao PPT_main
