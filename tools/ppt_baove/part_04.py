# Part 04 of the defence deck: backup slides, shown only when asked. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
from pptx.util import Inches, Pt

from common import (C, FONT, GREY, INK, L, LEFT, NAVY, PALE, RIGHT, bullets, caption, formulas, head, label, line, page, rgb, symbols,
                    table, text, thesis_figure)

BACKUP = "Dự phòng"
NOTES = [
    ("Mô-men lái mục tiêu",
     "Dùng khi hỏi mục tiêu lấy ở đâu, vì sao 10 %. Bảng của Li và Xia cho biết người lái thích vô-lăng nặng bao nhiêu theo vận tốc và gia tốc ngang. "
     "Mốc 10 % thấp hơn chênh lệch nhỏ nhất người lái nhận ra được trong phép đo tĩnh của Deborne, nên là thước đo của đề án, chưa phải kết luận về cảm giác lái."),
    ("Phương trình và thông số mô hình",
     "Dùng khi hỏi về mô hình. Hệ số bám đi vào lốp ở hai chỗ: đỉnh lực ngang và vệt lốp. Đường trơn thì cánh tay đòn ngắn lại nên phản lực giảm. "
     "Mô hình thân xe chỉ đúng khi góc trượt nhỏ, không dùng khi xe đã trượt."),
    ("Khâu bù và luật điều khiển PID",
     "Dùng khi hỏi sâu về thuật toán. Khâu sớm pha đưa lệnh đi trước để hãm dao động cột lái nhưng phóng to nhiễu, khâu trễ pha kéo nhiễu xuống. Khi giữ yên "
     "vô-lăng, khâu bù giữ đúng giá trị bản đồ. Vi phân chỉ trên mô-men đo: nếu lấy trên cả sai số, một nấc nhảy 0.2 N·m của mục tiêu sinh xung lệnh khoảng 6 N·m."),
    ("Cách chọn và giá trị tham số",
     "Dùng khi hỏi tham số chọn thế nào. Các ngưỡng là lựa chọn của đề án và áp dụng giống nhau cho cả ba bộ. T d của PID và MapPID nằm sát cận dưới của miền tìm."),
    ("Kết quả chi tiết và vai trò của ma sát khô",
     "Dùng khi hỏi vì sao Map lệch nhiều. Ma sát khô làm cột lái về cân bằng chậm: giữ cua 2 giây thì lệch 25.4 %, giữ 4 giây còn 5.9 %. Map trong đề án chưa có "
     "khối bù ma sát như bộ điều khiển thương mại. Năm chuỗi nhiễu cho biết kết quả ổn định trước nhiễu, không phải giữa các xe."),
]


def target_torque(prs):
    s = page(prs, "Mô-men lái mục tiêu", BACKUP)
    # Table 2.1 of the thesis, from [13]
    data = CategoryChartData()
    data.categories = ["20", "40", "60", "80", "100"]
    series = [("0.4 g", (1.8, 2.4, 2.9, 3.3, 3.4), "0B2545"), ("0.3 g", (1.6, 2.3, 2.8, 3.1, 3.3), "3E5C86"),
              ("0.2 g", (1.5, 2.0, 2.4, 2.8, 3.0), "5F7BA3"), ("0.1 g", (1.0, 1.7, 2.1, 2.3, 2.6), "8296B2")]
    for name, values, _ in series:
        data.add_series(name, values)
    text(s, LEFT, 1.45, 7.2, 0.35, "Mô-men vô-lăng người lái ưa thích (N·m)", size=16, color=INK)
    chart = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(LEFT - 0.1), Inches(1.85), Inches(7.2),
                               Inches(4.35), data).chart
    chart.has_legend = chart.has_title = False
    chart.font.size, chart.font.name = Pt(14), FONT
    chart.font.color.rgb = rgb(GREY)
    va, ca = chart.value_axis, chart.category_axis
    va.minimum_scale, va.maximum_scale, va.major_unit = 0, 4, 1
    va.major_gridlines.format.line.color.rgb = rgb("E4E8EE")
    va.major_gridlines.format.line.width = Pt(0.75)
    va.format.line.fill.background()
    va.tick_labels.number_format, va.tick_labels.number_format_is_linked = "0", False
    ca.format.line.color.rgb = rgb(PALE)
    ca.major_tick_mark = va.major_tick_mark = XL_TICK_MARK.NONE
    for sr, (name, _, color) in zip(chart.plots[0].series, series):
        sr.smooth = False
        sr.format.line.color.rgb = rgb(color)
        sr.format.line.width = Pt(2.25)
        sr.marker.style, sr.marker.size = XL_MARKER_STYLE.CIRCLE, 6
        sr.marker.format.fill.solid()
        sr.marker.format.fill.fore_color.rgb = rgb(color)
        sr.marker.format.line.color.rgb = rgb(color)
        lab = sr.points[4].data_label
        lab.position = XL_LABEL_POSITION.ABOVE if name == "0.4 g" else XL_LABEL_POSITION.RIGHT
        run = lab.text_frame.paragraphs[0].add_run()
        run.text = name
        run.font.size, run.font.name, run.font.bold = Pt(14), FONT, True
        run.font.color.rgb = rgb(color)
    text(s, LEFT, 6.2, 7.0, 0.3, "Vận tốc xe (km/h)", size=14, color=GREY, align=C)
    text(s, LEFT, 6.52, 7.0, 0.3, "Mỗi đường là một mức gia tốc ngang (g). Số liệu theo Li và Xia (2012).",
         size=12, color=GREY)

    x, w = 8.1, RIGHT - 8.1
    head(s, x, 1.4, w, "Người lái muốn vô-lăng nặng bao nhiêu")
    bullets(s, x, 1.78, w, 1.6, ["Xe càng nhanh, cua càng gắt thì vô-lăng càng nên nặng",
                                 "Mục tiêu T_{ref} tra từ bảng theo hai đại lượng đo được sẵn trên xe: "
                                 "vận tốc và gia tốc ngang"])
    line(s, x, 3.42, RIGHT, 3.42, color=PALE, width=0.75)
    head(s, x, 3.54, w, "Yêu cầu khi giữ cua trên đường trơn")
    label(s, x, 3.94, w, 0.6, "|ε_{w}| ≤ 10 %", size=28, color=NAVY, align=L)
    text(s, x, 4.6, w, 0.6, ["ε_{w}: độ lệch của T_{s} so với T_{ref}, tính theo % của T_{ref}.",
                             "Dấu âm là vô-lăng nhẹ hơn mục tiêu."], size=14, color=GREY, spacing=1.05)
    line(s, x, 5.22, RIGHT, 5.22, color=PALE, width=0.75)
    head(s, x, 5.34, w, "Vì sao chọn 10 %")
    bullets(s, x, 5.72, w, 1.1, ["Chênh lệch nhỏ nhất người lái nhận ra được là 10.2 đến 18 % (Deborne, 2014)",
                                 "Phép đo ở trạng thái tĩnh, chưa phải khi lái"])
    return s


def model(prs):
    s = page(prs, "Phương trình và thông số mô hình", BACKUP)
    x2 = 6.95
    y1 = formulas(s, LEFT, 1.3, [
        ("Cột lái", ["T_{s} = K · (θ_{1} − θ_{2})",
                     "J_{col} · d²θ_{2}/dt² = T_{s} + T_{a} − T_{r}",
                     "                    − C_{col} · dθ_{2}/dt − T_{f} · tanh(c · dθ_{2}/dt)"]),
        ("Thân xe (mô hình xe đạp)", ["m · a_{y} = F_{yf} + F_{yr},   a_{y} = v · (dβ/dt + γ)", "I_{z} · dγ/dt = l_{f} · F_{yf} − l_{r} · F_{yr}"])],
        right=x2 - 0.15)
    y2 = formulas(s, x2, 1.3, [
        ("Lốp (Magic Formula và vệt lốp)", ["F_{y} = D · sin{C · arctan[B · α − E · (B · α − arctan(B · α))]}", "D = μ · F_{z}",
                                            "t_{p} = max(0, t_{0} − t_{0} · C_{α} · |tan α| / (3 · μ · F_{z}))"]),
        ("Mô-men phản lực mặt đường", ["T_{r} = F_{yf} · (e_{c} + t_{p}) / n_{st}"])])
    y = max(y1, y2) + 0.02
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    y += 0.1
    for x, rows in ((LEFT, [("K", "độ cứng thanh xoắn, 143.24 N·m/rad"), ("J_{col}, C_{col}", "0.11 kg·m²,  1.35 N·m·s/rad"),
                            ("T_{f}", "ma sát khô, 2 N·m"), ("m, I_{z}", "1573 kg,  2873 kg·m²"), ("l_{f}, l_{r}", "1.1 m,  1.58 m")]),
                    (x2, [("C_{α}", "độ cứng góc trượt mỗi cầu, 160 000 N/rad"), ("t_{0}, e_{c}", "0.025 m,  0.023 m (t_{0} do đề án chọn)"),
                          ("n_{st}", "tỉ số truyền lái, 16"), ("μ", "đường khô 0.8, đường trơn 0.2 đến 0.5"),
                          ("T_{a,max}(v)", "giới hạn trợ lực, 5.7 đến 9.8 N·m")])):
        for i, (sym, value) in enumerate(rows):
            label(s, x, y + 0.36 * i, 1.35, 0.36, sym, size=16, color=NAVY, align=L, math=True)
            label(s, x + 1.35, y + 0.36 * i, 4.4, 0.36, value, size=16, align=L, math=True)
    return s


def control_laws(prs):
    s = page(prs, "Khâu bù và luật điều khiển PID", BACKUP)
    w = 8.6
    h = thesis_figure(s, "ch3", "Hinh_3_6_MapPID.png", (13.333 - w) / 2, 1.2, w)
    caption(s, LEFT, 1.2 + h, RIGHT - LEFT, "Sơ đồ vòng kín của bộ MapPID")
    y, x2 = 1.55 + h, 6.95
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    formulas(s, LEFT, y + 0.08, [
        ("Khâu bù sớm – trễ pha", ["G_{i}(s) = (τ_{i,in} · s + 1) / (τ_{i,out} · s + 1)", "u_{map} = G_{1}(s) · G_{2}(s) · M(v, T_{s})"])], right=x2 - 0.2)
    bullets(s, LEFT, y + 1.35, 5.9, 0.9, ["Sớm pha: 29.8 ms và 1.49 ms, hãm dao động, phóng nhiễu tối đa 20 lần",
                                         "Trễ pha: 35.6 ms và 93.6 ms, làm nhỏ nhiễu nhanh còn 0.38 lần"])
    formulas(s, x2, y + 0.08, [
        ("Nhánh PID", ["u_{P} = K_{p} · e_{T},   u_{D} = K_{d} · dT_{s,f}/dt", "u_{I} = ∫(K_{i} · e_{T} + K_{aw} · ΔT_{a}) dt"])])
    bullets(s, x2, y + 1.35, RIGHT - x2, 0.9, ["T_{s,f}: mô-men đo sau bộ lọc, τ_{f} = T_{d} / N",
                                               "ΔT_{a}: phần lệnh bị giới hạn trợ lực chặn lại, K_{aw} = 1 / √(T_{i} · T_{d})"])
    return s


def parameters(prs):
    s = page(prs, "Cách chọn và giá trị tham số", BACKUP)
    x = 7.3
    head(s, LEFT, 1.35, 6.1, "Loại dần, rồi lấy bộ có J = R · S nhỏ nhất")
    y = table(s, 1.75, (1.95, 4.2), [
        ("Bước", "Điều kiện"),
        ("Cấu trúc", "T_{d} < T_{i}; khâu lọc giữ được thao tác lái nhanh"),
        ("Ổn định", "68 điểm làm việc: dự trữ pha ≥ 30°, dự trữ độ lợi ≥ 2"),
        ("Phép thử phi tuyến", "Gấp đôi độ lợi động cơ, thêm 1 ms trễ: R không tăng quá 2 lần"),
        ("Giữ cua", "Lệch lớn nhất ≤ 10 % (Map không đạt, bỏ điều kiện này)")], pitch=0.6, head_pitch=0.42)
    formulas(s, LEFT, y + 0.15, [
        ("Hai chỉ tiêu", ["R_{g} = 100 · RMS(e_{T}) / mean(|T_{ref}|)", "S = RMS(T_{a} − T_{a,LP}),  T_{a,LP}: T_{a} qua bộ lọc 5 Hz"])], right=x - 0.3)
    text(s, LEFT, y + 1.4, 6.1, 0.3, "R: trung bình nhân của R_{g} ở ba nhóm giữ cua, đánh lái, đổi μ.", size=14, color=GREY, math=True)
    table(s, 1.4, (2.0, 1.1, 1.05, 1.13), [
        ("", "Map", "PID", "MapPID"),
        ("K_{max}", "6.77", "–", "6.77"),
        ("Vùng chết (N·m)", "0.300", "–", "0.300"),
        ("τ_{1,in}, τ_{1,out} (ms)", "29.8, 1.49", "–", "29.8, 1.49"),
        ("τ_{2,in}, τ_{2,out} (ms)", "35.6, 93.6", "–", "35.6, 93.6"),
        ("K_{p}", "–", "2.90", "2.08"),
        ("T_{i} (ms)", "–", "34.2", "24.0"),
        ("T_{d} (ms)", "–", "23.3", "23.3"),
        ("N", "–", "19.3", "14.2"),
        ("Lệch giữ cua (%)", "26.2", "2.09", "1.81")], pitch=0.46, x0=x, center=(1, 2, 3))
    text(s, x, 6.08, RIGHT - x, 0.5, "26.2 % của Map phần lớn do ma sát khô: bỏ ma sát thì còn 6.0 %.", size=14, color=GREY)
    return s


def details(prs):
    s = page(prs, "Kết quả chi tiết và vai trò của ma sát khô", BACKUP)
    y = table(s, 1.4, (2.3, 1.15, 1.75, 1.6), [
        ("Bài lái", "Bộ", "E_{RMS} (N·m)", "S (N·m)"),
        ("Giữ cua đường khô", "Map", "1.0585 ± 0.0007", "0.1982 ± 0.0009"), ("(STEADY)", "PID", "0.2496 ± 0.0039", "0.565 ± 0.004"),
        ("", "MapPID", "0.2498 ± 0.0049", "0.515 ± 0.006"),
        ("Đánh lái liên tục", "Map", "1.4510 ± 0.0001", "0.2896 ± 0.0006"), ("(WEAVE)", "PID", "0.200 ± 0.004", "0.890 ± 0.004"),
        ("", "MapPID", "0.222 ± 0.006", "0.756 ± 0.007")], pitch=0.44, center=(2, 3))
    text(s, LEFT, y + 0.08, 6.8, 0.3, "Trung bình ± độ lệch chuẩn trên năm chuỗi nhiễu.", size=14, color=GREY)
    bullets(s, LEFT, y + 0.55, 6.6, 1.6, [
        "Giữ cua đường khô: riêng giây thứ 9 đến 10 lệnh chạm giới hạn, chiếm 81 % tổng bình phương sai số của PID và MapPID",
        "Cua gắt 45 km/h, 0.35 g: tay lái của Map nặng hơn mục tiêu 32 %, phần lớn do bản đồ bị chặn độ dốc"])
    x = 8.0
    head(s, x, 1.35, RIGHT - x, "Map lệch khi giữ cua (30 km/h, 0.30 g)")
    y = table(s, 1.75, (3.2, 1.38), [
        ("Trường hợp", "Lệch (%)"), ("Có ma sát, giữ 2 s", "25.4"), ("Có ma sát, giữ 3 s", "11.1"), ("Có ma sát, giữ 4 s", "5.9"),
        ("Bỏ ma sát, giữ 2 s", "6.0")], pitch=0.42, x0=x, center=(1,))
    head(s, x, y + 0.2, RIGHT - x, "MapPID giảm sai số bám của Map")
    table(s, y + 0.6, (1.8, 1.39, 1.39), [("Bài lái", "Có ma sát", "Bỏ ma sát"), ("Giữ cua", "4.24 lần", "3.46 lần"),
                                          ("Đánh lái", "6.54 lần", "3.38 lần")], pitch=0.42, x0=x, center=(1, 2))
    return s


SLIDES = (target_torque, model, control_laws, parameters, details)
