# Part 04 of the defence deck: backup slides 17-25, shown only when asked. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
from pptx.util import Inches, Pt

from common import (C, FONT, GREY, INK, L, LEFT, MAP, MAPPID, NAVY, PALE, RIGHT, block, bullets, caption, formulas, head, label, line, page,
                    picture, rgb, summing, symbols, table, text, thesis_figure)

BACKUP = "Dự phòng"
NOTES = [
    ("Mô-men lái mục tiêu",
     "Dùng khi hỏi mục tiêu lấy ở đâu, vì sao 10 %. Bảng của Li và Xia cho biết người lái thích vô-lăng nặng bao nhiêu theo vận tốc và gia tốc ngang. "
     "Mốc 10 % thấp hơn chênh lệch nhỏ nhất người lái nhận ra được trong phép đo tĩnh của Deborne, nên là thước đo của đề án, chưa phải kết luận về cảm giác lái."),
    ("Phương trình và thông số mô hình",
     "Dùng khi hỏi về mô hình. Hệ số bám đi vào lốp ở hai chỗ: đỉnh lực ngang và vệt lốp. Đường trơn thì cánh tay đòn ngắn lại nên phản lực giảm. "
     "Mô hình thân xe chỉ đúng khi góc trượt nhỏ, không dùng khi xe đã trượt."),
    ("Vòng hở và dự trữ ổn định",
     "Dùng khi hỏi hàm truyền và dự trữ ổn định. Đối tượng phi tuyến nên không có một hàm truyền duy nhất; tuyến tính hóa quanh từng điểm giữ cua. "
     "Số trên bảng là nhỏ nhất trên 68 điểm, tính thêm từ mô hình. Kể cả đường gia tốc ngang vào mô-men mục tiêu thì dự trữ pha chỉ giảm "
     "vài độ, hệ vẫn ổn định. Đây là kiểm tra tại các điểm đã chọn, không phải chứng minh ổn định toàn cục."),
    ("Bộ điều khiển rời rạc và trễ",
     "Dùng khi hỏi lấy mẫu và rời rạc hóa. Chu kỳ một mili giây nhanh hơn tần số cắt lớn nhất khoảng 37 lần. Bộ lọc vi phân 1.64 mili giây "
     "gần bằng chu kỳ, nhưng sai phân lùi luôn ổn định, và mô phỏng cũng như mã trên chip đều chạy đúng bản rời rạc. Trên hệ thật cần thêm "
     "lọc chống chồng phổ và tính trễ của nó vào vòng."),
    ("Mô hình Simulink: vòng kín",
     "Dùng khi hỏi Simulink. Đi một vòng: góc lái và hệ số bám vào khối Plant, qua khối Sensors, vào MapPID, ra lệnh, qua khối giới hạn và động cơ "
     "rồi về Plant. Khối Delay_ctrl và Gain_act dùng cho phép thử thêm trễ và tăng độ lợi; bình thường không trễ, độ lợi bằng một."),
    ("Mô hình Simulink: khối MapPID",
     "Trong khối MapPID: nhánh bản đồ ở trên, khối Reference tính mục tiêu, Sum_eT ra sai số, rồi ba khâu P, I, D, phần chống bão hòa, "
     "và Sum_Ta cộng hai nhánh. Trong model mục tiêu có tên T_d_ref, trên slide ghi T_ref."),
    ("Tham số và kết quả chi tiết",
     "Dùng khi hỏi tham số, sai số, hoặc vì sao Map lệch nhiều. Ma sát khô làm cột lái về cân bằng chậm: giữ cua 2 giây thì lệch 25.4 %, "
     "giữ 4 giây còn 5.9 %. Giây thứ 9 đến 10 của bài đường khô lệnh chạm giới hạn, chiếm 81 % tổng bình phương sai số của PID và MapPID. "
     "Cua gắt 45 km/h, 0.35 g, tay lái của Map nặng hơn mục tiêu 32 % vì bản đồ bị chặn độ dốc."),
    ("Thử mô hình với số đo xe Golf VII",
     "Dùng khi hỏi phần thử với số đo thật. Số đo công khai của một xe Golf VII. Em đưa đúng góc bánh trước và vận tốc xe đã chạy vào mô hình "
     "lốp và thân xe, rồi so gia tốc ngang tính được với số đo. Độ cứng lốp nhận dạng trên ba tệp, chấm trên hai tệp khác. Ở dải 0.1 đến 0.4 g "
     "sai số là 20.6 % với thông số của xe, 35.2 % với thông số đề án, và 67.5 % nếu bỏ mô hình lốp."),
    ("Chạy trên vi điều khiển STM32F411",
     "Dùng khi hỏi phần STM32. Chip chạy mã C của bộ điều khiển theo ngắt một mili giây, máy tính mô phỏng xe, cảm biến và động cơ. Tính lâu nhất "
     "15 micrô giây, không lỡ nhịp nào. Lệnh trên chip lệch rất nhỏ so với bản tính trên máy. Đường truyền có trễ nên sai số tăng vài phần trăm, "
     "thứ hạng ba bộ vẫn giữ. Đây là bộ xử lý trong vòng mô phỏng, chưa phải thử trên xe."),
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


def linear_loop(prs):
    s = page(prs, "Vòng hở và dự trữ ổn định", BACKUP)
    head(s, LEFT, 1.35, 5.5, "Vòng hở tuyến tính hóa")
    label(s, LEFT, 1.8, 5.55, 0.5, "L(s) = [s_{m}·G_{1}·G_{2} + C_{PID}] · G_{m} · e^{−sΔt} · (−G)", size=20, color=NAVY, align=L, math=True)
    symbols(s, LEFT, 2.5, [
        ("C_{PID}(s)", "K_{p} + K_{i}/s + K_{d}·s / (τ_{f}·s + 1)"),
        ("G_{1}, G_{2}", "khâu sớm pha và trễ pha của bản đồ"),
        ("s_{m}", "độ dốc của bản đồ tại điểm làm việc"),
        ("G_{m}(s)", "động cơ, 1 / (τ_{m}·s + 1), τ_{m} = 1.592 ms"),
        ("G(s)", "từ T_{a} đến T_{s}: cột lái và xe")], col=1.2, pitch=0.34, rule=False)
    y = table(s, 4.3, (1.3, 1.35, 1.35, 1.5), [
        ("Bộ", "Dự trữ pha", "Dự trữ độ lợi", "Tần số cắt"),
        ("Map", "45.5°", "5.2", "18.5 Hz"),
        ("PID", "50.8°", "6.2", "16.4 Hz"),
        ("MapPID", "39.0°", "3.1", "26.6 Hz")], pitch=0.4, center=(1, 2, 3), size=16)
    text(s, LEFT, y + 0.06, 5.5, 0.55, "Nhỏ nhất trên 68 điểm (tần số cắt: lớn nhất). Kể thêm đường a_{y} → T_{ref}: dự trữ pha "
         "45.5°, 47.3°, 38.4°. Tính thêm từ mô hình.", size=13, color=GREY, math=True)
    w = 5.95
    pic = picture(s, "bode_vong_ho.png", RIGHT - w, 1.5, w)
    caption(s, RIGHT - w, 1.58 + pic.height / 914400, w, "Vòng hở tại điểm khó nhất của MapPID: 100 km/h, đường khô, gần đi thẳng.")
    return s


def discrete(prs):
    s = page(prs, "Bộ điều khiển rời rạc và trễ", BACKUP)
    head(s, LEFT, 1.35, 7.0, "Phương trình sai phân, Δt = 1 ms")
    y = formulas(s, LEFT, 1.8, [
        ("Tích phân, Euler tiến, có chống bão hòa",
         ["u_{I}[k+1] = u_{I}[k] + Δt·(K_{i}·e_{T}[k] + K_{aw}·(T_{a,lim}[k] − T_{a,cmd}[k]))"]),
        ("Vi phân có lọc, sai phân lùi trên mô-men đo",
         ["u_{D}[k] = a·u_{D}[k−1] + b·(T_{s,m}[k] − T_{s,m}[k−1])", "a = τ_{f} / (τ_{f} + Δt),   b = K_{d} / (τ_{f} + Δt)"]),
        ("Lệnh trợ lực", ["T_{a,cmd}[k] = u_{map}[k] + K_{p}·e_{T}[k] + u_{I}[k] + u_{D}[k]"])], right=7.55)
    text(s, LEFT, y + 0.05, 6.8, 0.3, "Khâu sớm và trễ pha rời rạc hóa theo Tustin.", size=16)
    x = 7.85
    head(s, x, 1.35, RIGHT - x, "Chu kỳ và trễ")
    y = table(s, 1.8, (2.75, 1.98), [
        ("Tín hiệu", "Giá trị"),
        ("Bộ điều khiển, T_{s,m}", "1 ms"),
        ("v_{m}, a_{y,m}", "10 ms, giữ giá trị"),
        ("Trễ khi sàng lọc", "1 ms"),
        ("Trễ đo, trung bình", "2.1-2.8 ms"),
        ("Trễ đo, lớn nhất", "6 ms")], pitch=0.42, x0=x, size=17)
    bullets(s, x, y + 0.2, RIGHT - x, 2.3, [
        "τ_{f} = 1.64 ms gần chu kỳ 1 ms: sai phân lùi vẫn ổn định, mô phỏng và mã C đều chạy bản rời rạc",
        "T_{i} ≥ 10 ms và Δt·K_{aw} < 2 đều đạt (MapPID: 24 ms và 0.04)",
        "Trên hệ thật cần thêm lọc chống chồng phổ"], size=16)
    return s


def simulink_loop(prs):
    s = page(prs, "Mô hình Simulink: vòng kín", BACKUP)
    w = 9.9
    picture(s, "simulink_vong_kin.png", (13.333 - w) / 2, 1.3, w)
    text(s, LEFT, 6.45, RIGHT - LEFT, 0.3, "Model_MapPID, khối sắp lại cho dễ đọc, dây giữ nguyên. Delay_ctrl, Gain_act: cho phép thử bền vững (bình thường 0 s, 1).",
         size=13, color=GREY, align=C)
    return s


def simulink_mappid(prs):
    s = page(prs, "Mô hình Simulink: khối MapPID", BACKUP)
    w = 8.55
    picture(s, "simulink_mappid.png", LEFT - 0.1, 1.3, w)
    x = 9.55
    head(s, x, 1.4, RIGHT - x, "Tương ứng với sơ đồ vòng kín")
    y = 1.95
    for blocks, meaning in [("Cal T_a_map, Cal u_map", "bản đồ và khâu bù"), ("Reference", "mô-men mục tiêu T_d_ref"),
                            ("Sum_eT", "sai số e_T"), ("Prod_P, Int_uI, Sum_d", "ba khâu P, I, D"),
                            ("Sum_aw, Prod_Kaw", "chống bão hòa tích phân"), ("Sum_Ta", "cộng hai nhánh")]:
        label(s, x, y, RIGHT - x, 0.3, blocks, size=15, color=NAVY, bold=True, align=L)
        label(s, x, y + 0.3, RIGHT - x, 0.3, meaning, size=15, align=L)
        line(s, x, y + 0.68, RIGHT, y + 0.68, color=PALE, width=0.75)
        y += 0.76
    return s


def params_results(prs):
    s = page(prs, "Tham số và kết quả chi tiết", BACKUP)
    y = table(s, 1.35, (2.2, 1.0, 0.9, 1.0), [
        ("Tham số", "Map", "PID", "MapPID"),
        ("K_{max}", "6.77", "–", "6.77"),
        ("Vùng chết (N·m)", "0.300", "–", "0.300"),
        ("τ_{1,in}, τ_{1,out} (ms)", "29.8, 1.49", "–", "29.8, 1.49"),
        ("τ_{2,in}, τ_{2,out} (ms)", "35.6, 93.6", "–", "35.6, 93.6"),
        ("K_{p}", "–", "2.90", "2.08"),
        ("T_{i} (ms)", "–", "34.2", "24.0"),
        ("T_{d} (ms)", "–", "23.3", "23.3"),
        ("N", "–", "19.3", "14.2"),
        ("Lệch giữ cua (%)", "26.2", "2.09", "1.81")], pitch=0.45, center=(1, 2, 3), size=15)
    text(s, LEFT, y + 0.08, 5.1, 0.5, "26.2 % của Map phần lớn do ma sát khô: bỏ ma sát còn 6.0 %. Tính từ bài hiệu chỉnh.", size=13, color=GREY)
    x = 6.35
    y = table(s, 1.35, (2.1, 0.9, 1.6, 1.63), [
        ("Bài lái", "Bộ", "E_{RMS} (N·m)", "S (N·m)"),
        ("Giữ cua đường khô", "Map", "1.0585 ± 0.0007", "0.198 ± 0.001"), ("", "PID", "0.2496 ± 0.0039", "0.565 ± 0.004"),
        ("", "MapPID", "0.2498 ± 0.0049", "0.515 ± 0.006"),
        ("Đánh lái liên tục", "Map", "1.4510 ± 0.0001", "0.290 ± 0.001"), ("", "PID", "0.200 ± 0.004", "0.890 ± 0.004"),
        ("", "MapPID", "0.222 ± 0.006", "0.756 ± 0.007")], pitch=0.4, x0=x, center=(2, 3), size=15)
    text(s, x, y + 0.04, 6.2, 0.28, "Trung bình ± độ lệch chuẩn trên năm chuỗi nhiễu.", size=13, color=GREY)
    y += 0.45
    head(s, x, y, 3.0, "Map lệch, 30 km/h, 0.30 g")
    head(s, x + 3.2, y, 3.0, "MapPID giảm sai số Map")
    table(s, y + 0.38, (2.15, 0.9), [
        ("Trường hợp", "Lệch (%)"), ("Ma sát, giữ 2 s", "25.4"), ("Ma sát, giữ 4 s", "5.9"),
        ("Bỏ ma sát, giữ 2 s", "6.0")], pitch=0.36, x0=x, center=(1,), size=15)
    table(s, y + 0.38, (0.9, 1.06, 1.06), [("Bài lái", "Có ma sát", "Bỏ ma sát"), ("Giữ cua", "4.24 lần", "3.46 lần"),
                                          ("Đánh lái", "6.54 lần", "3.38 lần")], pitch=0.36, x0=x + 3.2, center=(1, 2), size=15)
    return s


def golf_test(prs):
    s = page(prs, "Thử mô hình với số đo xe Golf VII", BACKUP)
    w = 6.3
    h = thesis_figure(s, "ch5", "Hinh_XacThuc_Golf.png", LEFT, 1.4, w)
    caption(s, LEFT, 1.45 + h, w, "Đoạn 30 s của tệp kiểm tra: góc bánh trước đưa vào, gia tốc ngang đo và mô hình.")
    x = 7.25
    head(s, x, 1.4, RIGHT - x, "Cách thử")
    bullets(s, x, 1.8, RIGHT - x, 1.9, [
        "Đưa δ_{f} và v đo được vào mô hình lốp và thân xe, so a_{y} và tốc độ quay γ",
        "Nhận dạng độ cứng lốp trên 3 tệp, chấm trên 2 tệp khác, giả thiết đường khô",
        "NRMSE: sai số hiệu dụng chia giá trị hiệu dụng của số đo"], size=15)
    y = table(s, 3.85, (2.1, 1.61, 1.62), [
        ("a_{y}, 0.1-0.4 g", "NRMSE a_{y}", "NRMSE γ"),
        ("Thông số của xe", "20.6 %", "11.9 %"),
        ("Thông số đề án", "35.2 %", "8.3 %"),
        ("Không có mô hình lốp", "67.5 %", "22.5 %")], pitch=0.4, x0=x, center=(1, 2), size=16)
    text(s, x, y + 0.15, RIGHT - x, 0.9, "Độ cứng lốp của xe chỉ bằng 40 % và 47 % thông số đề án: số đo ủng hộ cấu trúc mô hình, "
         "không ủng hộ bộ số. Chưa kiểm được cột lái, phản lực và đường trơn.", size=15)
    return s


def pil_test(prs):
    s = page(prs, "Chạy trên vi điều khiển STM32F411", BACKUP)
    w = 7.2
    h = thesis_figure(s, "ch5", "Hinh_PIL_CauTrucECU.png", LEFT, 1.4, w)
    y = table(s, 1.6 + h, (3.6, 1.2, 1.2, 1.2), [
        ("Trên chip (chín lần chạy)", "Map", "PID", "MapPID"),
        ("Số nhịp lỡ", "0", "0", "0"),
        ("Tính lâu nhất (µs)", "10.6", "6.9", "15.1"),
        ("Đến khi có lệnh, lâu nhất (µs)", "12.9", "9.4", "17.4"),
        ("Tải vi xử lý (%)", "3.6", "3.3", "4.1")], pitch=0.34, center=(1, 2, 3), size=15)
    x = 8.15
    head(s, x, 1.4, RIGHT - x, "Kết quả")
    bullets(s, x, 1.85, RIGHT - x, 4.6, [
        "PIL: chip chạy bộ điều khiển thật, xe, cảm biến, động cơ mô phỏng trên máy tính",
        "1 501 408 nhịp của 15 lần chạy, không lỡ nhịp nào",
        "Lệnh trên chip so với số thực kép: lệch lớn nhất 1.4·10^{-3} N·m",
        "Trễ đường truyền trung bình 2.1-2.8 ms, lớn nhất 6 ms",
        "So với mô phỏng không trễ: E_{RMS} tăng 0.09 đến 5.5 %",
        "Đưa đúng trễ đã đo vào mô phỏng: E_{RMS} lệch không quá 1.7 %",
        "Thứ tự sai số bám của ba bộ giữ nguyên"], size=16)
    return s


SLIDES = (target_torque, model, linear_loop, discrete, simulink_loop, simulink_mappid, params_results, golf_test, pil_test)
