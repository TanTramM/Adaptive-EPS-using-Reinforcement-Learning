# Part 03 of the defence deck: tuning. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import C, GREY, L, NAVY, PALE, box, line, text
from part_00 import LEFT, RIGHT, SOFT, block, bullets, head, label, page
from part_01 import formulas, symbols, thesis_figure
from part_02 import caption, table

NOTES = [
    ("Kịch bản hiệu chỉnh CALIB",
     "Để chọn tham số công bằng, cả ba bộ chạy chung một bài lái dài 140 giây, tên là CALIB, đi qua chín vận tốc từ 20 đến 100 km/h. "
     "Bài này có đủ ba việc. Một là giữ cua, xem tay lái có về đúng mục tiêu không. Hai là đánh lái liên tục hình sin, xem có bám kịp "
     "không. Ba là đổi mặt đường: ở 60 km/h đang giữ cua thì hệ số bám rơi từ 0.8 xuống 0.35 rồi trở lại. "
     "Góc vô-lăng được đặt trước, giống nhau cho cả ba bộ. Bài này chỉ dùng để chọn tham số, không dùng để so kết quả cuối."),
    ("Chỉ tiêu hiệu chỉnh",
     "Em chấm mỗi bộ tham số bằng hai điểm. R là sai số bám: sai số mô-men chia cho mục tiêu, tính riêng cho ba nhóm giữ cua, đánh lái và "
     "đổi mặt đường, rồi lấy trung bình nhân để ba nhóm có trọng số ngang nhau. R nhỏ là tay lái sát mục tiêu. S là độ ồn: phần dao động "
     "nhanh trên 5 Hz của mô-men trợ lực, nhanh hơn thao tác của người lái nên chỉ gây rung. S nhỏ là trợ lực êm. Hai điểm này kéo ngược "
     "nhau: phản hồi càng mạnh thì bám càng sát, nhưng nhiễu cảm biến cũng bị phóng to theo. Ngoài ra em xét riêng sai lệch lớn nhất khi "
     "giữ cua. Mỗi bộ tham số chạy với năm chuỗi nhiễu rồi lấy trung bình."),
    ("Ràng buộc và cách chọn tham số",
     "Trước khi so điểm, mỗi bộ tham số phải qua các vòng loại. Vòng một xét cấu trúc: các khâu lọc không được làm chậm thao tác lái bình "
     "thường. Vòng hai xét ổn định trên 68 điểm làm việc, dự trữ pha ít nhất 30 độ và dự trữ độ lợi ít nhất 2. Vòng ba chạy lại mô phỏng "
     "đầy đủ khi tăng gấp đôi độ lợi động cơ, rồi khi thêm 1 ms trễ, sai số không được tăng quá hai lần. Cuối cùng là giữ cua lệch không "
     "quá 10 %. Trong những bộ còn lại, em lấy bộ có tích R nhân S nhỏ nhất, tức là cân bằng giữa bám sát và êm. Các ngưỡng này là lựa "
     "chọn của đề án và áp dụng giống nhau cho cả ba bộ. Riêng MapPID giữ nguyên bản đồ của Map, chỉ chọn bốn tham số PID."),
    ("Mặt Pareto và thiết kế được chọn",
     "Trên hình, mỗi điểm là một bộ tham số không thua bộ nào khác ở cả hai điểm R và S. Càng gần góc dưới bên trái càng tốt. Vòng tròn đen "
     "là thiết kế được chọn. MapPID có tích J nhỏ nhất, 2.01, so với PID 2.51 và Map 5.31. Điểm đặc là đạt mọi điều kiện, gọi là mặt full; điểm "
     "rỗng là chỉ đạt điều kiện ổn định, gọi là mặt safe. Map không có điểm đặc nào, nên phải chọn trong nhóm điểm rỗng. Ở đây em xin nói rõ: con số 26.2 % của Map "
     "phần lớn do ma sát khô của cột lái, làm tay lái về cân bằng chậm hơn hai giây giữ cua. Bỏ ma sát thì còn khoảng 6 %. Tham số của ba bộ "
     "từ đây được khóa lại, và em đem sang các bài lái mới."),
]


def calib(prs):
    s = page(prs, "Kịch bản hiệu chỉnh CALIB", 4)
    # speed blocks of Table A.1, to scale in time
    blocks = [(20, 2, 8), (30, 11, 20), (40, 23, 38), (50, 38, 53), (60, 53, 78), (70, 78, 93), (80, 93, 108),
              (90, 108, 123), (100, 123, 138)]
    scale, y = (RIGHT - LEFT) / 140, 1.85
    text(s, LEFT, 1.38, 8, 0.3, "Vận tốc của từng khối (km/h)", size=16, color=GREY)
    for v, a, b in blocks:
        box(s, LEFT + a * scale, y, (b - a) * scale, 0.62, fill=NAVY if v == 60 else SOFT, line="FFFFFF", lw=1.5)
        label(s, LEFT + a * scale, y, (b - a) * scale, 0.62, str(v), size=16, color="FFFFFF" if v == 60 else NAVY)
    line(s, LEFT, y + 0.72, RIGHT, y + 0.72, color=GREY, width=1)
    for t in range(0, 141, 20):
        x = LEFT + t * scale
        line(s, x, y + 0.72, x, y + 0.79, color=GREY, width=1)
        label(s, x - 0.5, y + 0.8, 1.0, 0.28, f"{t} s" if t in (0, 140) else str(t), size=14, color=GREY)
    text(s, LEFT, y + 1.14, RIGHT - LEFT, 0.3, "Theo Bảng A.1 của đề án. Khối 60 km/h (màu đậm) có thêm đoạn đổi hệ số bám.",
         size=14, color=GREY)
    table(s, 3.55, (2.6, 5.4, 3.83), [
        ("Việc phải làm", "Điều kiện", "Xem gì"),
        ("Giữ cua", "Gia tốc ngang 0.10 đến 0.30 g, giữ 2 s mỗi mức", "Tay lái có về đúng mục tiêu"),
        ("Đánh lái liên tục", "Hình sin chu kỳ 2 s và 1 s, từ 40 km/h trở lên", "Có bám kịp mục tiêu"),
        ("Đổi hệ số bám", "μ = 0.8 → 0.35 → 0.8 ở 60 km/h, đang giữ cua", "Đường trơn có làm tay lái nhẹ đi")], pitch=0.5)
    bullets(s, LEFT, 5.85, RIGHT - LEFT, 0.8, [
        "Cả ba bộ chạy cùng góc vô-lăng, cùng xe, cùng nhiễu cảm biến, chu kỳ điều khiển 1 ms",
        "Có 68 đoạn được chấm điểm, mỗi bộ tham số chạy với năm chuỗi nhiễu"])
    return s


def tuning_metrics(prs):
    s = page(prs, "Chỉ tiêu hiệu chỉnh", 4)
    formulas(s, LEFT, 1.45, [
        ("Sai số bám R (%) (4.1), (4.2)", ["R_{g} = 100 · RMS(e_{T}) / mean(|T_{ref}|)",
                                          "R = [max(R_{1}, 1) · max(R_{2}, 1) · max(R_{3}, 1)]^{1/3}"]),
        ("Độ ồn mô-men trợ lực S (N·m) (4.4)", ["S = RMS(T_{a} − T_{a,LP})"]),
        ("Sai lệch giữ cua lớn nhất (%) (4.5)", ["e_{rel} = 100 · max[|mean(e_{T})| / mean(|T_{ref}|)]"])], right=6.9)
    symbols(s, 7.1, 1.45, [("e_{T}", "sai số mô-men, T_{s} − T_{ref}"),
                           ("R_{1}, R_{2}, R_{3}", "R_{g} của ba nhóm: giữ cua, đánh lái, đổi μ"),
                           ("T_{a,LP}", "phần chậm của T_{a}, qua bộ lọc 5 Hz"),
                           ("RMS", "căn trung bình bình phương"),
                           ("mean", "trung bình trên các đoạn chấm điểm")], col=1.45, rule=False)
    y = 5.05
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    for x, name, value in ((LEFT, "R nhỏ", "Tay lái sát mục tiêu"), (4.75, "S nhỏ", "Trợ lực êm, ít rung"),
                           (8.75, "Hai điều này ngược nhau", "Bám sát hơn thì thường ồn hơn")):
        head(s, x, y + 0.15, 3.8, name)
        text(s, x, y + 0.53, 3.8, 0.3, value, size=16)
    return s


def selection(prs):
    s = page(prs, "Ràng buộc và cách chọn tham số", 4)
    w, gap, y, h = 2.6, 0.477, 1.45, 0.7
    steps = [("Cấu trúc", ["T_{d} < T_{i}", "Khâu lọc giữ được thao tác lái nhanh tới 2 lần mỗi giây"]),
             ("Ổn định tuyến tính", ["68 điểm làm việc", "Dự trữ pha ≥ 30°", "Dự trữ độ lợi ≥ 2"]),
             ("Phép thử phi tuyến", ["Gấp đôi độ lợi động cơ", "Thêm 1 ms trễ", "R không tăng quá 2 lần"]),
             ("Giữ cua", ["Sai lệch lớn nhất ≤ 10 %", "Đạt: vào mặt full", "Bỏ điều kiện này: mặt safe"])]
    for i, (name, items) in enumerate(steps):
        x = LEFT + i * (w + gap)
        block(s, x, y, w, h, name, color=NAVY)
        if i:
            line(s, x - gap, y + h / 2, x, y + h / 2, arrow=True)
        bullets(s, x, y + h + 0.16, w, 1.4, items)
    line(s, LEFT, 3.95, RIGHT, 3.95, color=PALE, width=0.75)
    head(s, LEFT, 4.1, 5.5, "Chọn trong các bộ còn lại (4.9)")
    label(s, LEFT, 4.5, 5.5, 0.6, "J = R · S  nhỏ nhất", size=26, color=NAVY, align=L, math=True)
    text(s, LEFT, 5.15, 5.5, 0.6, ["R, S: trung bình trên năm chuỗi nhiễu.",
                                   "Giảm R bao nhiêu phần trăm cũng đáng giá như giảm S bấy nhiêu."], size=14, color=GREY, math=True)
    x = 6.9
    head(s, x, 4.1, RIGHT - x, "Cùng một quy tắc cho cả ba bộ")
    bullets(s, x, 4.5, RIGHT - x, 1.9, [
        "Map: chọn K_{max} và mức làm chậm của khâu trễ pha",
        "PID: chọn K_{p}, T_{i}, T_{d}, N",
        "MapPID: giữ nguyên bản đồ và khâu bù của Map, chỉ chọn K_{p}, T_{i}, T_{d}, N",
        "Chọn trên mặt full; chỉ khi mặt full rỗng mới chọn trên mặt safe"])
    return s


def pareto(prs):
    s = page(prs, "Mặt Pareto và thiết kế được chọn", 4)
    w = 6.3
    h = thesis_figure(s, "ch4", "Hinh_4_3_Pareto.png", LEFT - 0.05, 1.4, w)
    caption(s, LEFT, 1.45 + h, w, "Hình 4.1 của đề án. Vòng tròn đen là thiết kế được chọn.")
    x = 7.45
    y = table(s, 1.5, (2.33, 0.9, 0.9, 1.0), [
        ("Trên CALIB", "Map", "PID", "MapPID"),
        ("Sai số bám R (%)", "12.1", "3.22", "2.53"),
        ("Độ ồn S (N·m)", "0.440", "0.778", "0.795"),
        ("J = R · S", "5.31", "2.51", "2.01"),
        ("Lệch giữ cua (%)", "26.2", "2.09", "1.81")], pitch=0.42, x0=x, center=(1, 2, 3))
    bullets(s, x, y + 0.25, RIGHT - x, 2.8, [
        "MapPID có J nhỏ nhất, bản đồ và khâu bù giữ nguyên",
        "Map không có điểm nào vừa qua phép thử phi tuyến vừa giữ cua trong 10 %, nên chọn trên mặt safe (điểm rỗng)",
        "26.2 % của Map phần lớn do ma sát khô làm cột lái về cân bằng chậm; bỏ ma sát thì còn 6.0 %"])
    return s


SLIDES = (calib, tuning_metrics, selection, pareto)
