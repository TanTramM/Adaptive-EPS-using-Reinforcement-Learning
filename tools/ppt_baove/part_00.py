# Build part 00 (cover, problem, proposal: slides 1-6) of the defence deck. Usage: python part_00.py [out.pptx]
# Notes and 00_DatVanDe_DeXuat_loinoi.md both come from NOTES below. Order follows FLOW_BaoVe.md.
import os
import sys

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

from build_v3 import (C, DRAFT, FONT, GREY, INK, L, MAP, MAPPID, NAVY, PALE, PID, R, SECTIONS, TALK,
                      box, line, rgb, style_run, summing, text)

NAME = "00_DatVanDe_DeXuat"
RED = "A6192E"
SOFT = "DDE3EB"
LEFT, RIGHT = 0.75, 12.58
MID = MSO_ANCHOR.MIDDLE

NOTES = {
    1: ("Trang bìa",
        "Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày luận văn về bù trợ lực "
        "cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."),
    2: ("Hệ thống lái và trợ lực lái",
        "Trước hết em xin giới thiệu ngắn về hệ thống lái. Khi người lái xoay vô-lăng, chuyển động đi qua cột lái "
        "xuống cơ cấu bánh răng thanh răng rồi bẻ hai bánh trước. Ngược lại, mặt đường tác dụng lên bánh xe và "
        "đẩy ngược lên vô-lăng, nhờ vậy người lái cảm nhận được mặt đường. Vô-lăng phải nhẹ khi đỗ xe hay chạy chậm, nhưng "
        "phải đủ nặng khi chạy nhanh. Vì thế phần lớn xe du lịch hiện nay có một động cơ điện đánh lái cùng người lái, "
        "gọi là trợ lực lái điện. Luận văn xét loại đặt động cơ ngay trên cột lái."),
    3: ("Hệ thống trợ lực điện cột lái",
        "Đây là một cụm cột lái thật, với động cơ trợ lực ở bên phải. Khi xe vào cua, mô-men mặt đường đẩy ngược "
        "lên cột lái em gọi là mô-men phản lực. Động cơ gánh bớt một phần, phần còn lại là "
        "phần người lái cảm nhận trên tay. Động cơ gánh bao nhiêu thì bộ điều khiển tra từ một bản đồ trợ lực, "
        "dựa vào lực tay đo được trên cột lái và vận tốc xe. Bản đồ này được chỉnh sẵn cho đường khô."),
    4: ("Trợ lực thừa khi mặt đường trơn",
        "Vấn đề xuất hiện khi đường trơn. Hàng trên là lúc đường khô: động cơ và người lái chia nhau mô-men "
        "phản lực. Hàng dưới là lúc đường trơn: mô-men phản lực giảm đi. Bản đồ không có tín hiệu nào "
        "báo đường trơn, nó chỉ thấy lực tay nhỏ đi nên giảm trợ lực một phần, không đủ. Kết quả là vô-lăng nhẹ đi "
        "bất thường, và người lái dễ đánh lái quá tay trong khúc cua. Đó là hiện tượng trợ lực thừa. "
        "Vậy vô-lăng nặng bao nhiêu mới là đúng?"),
    5: ("Mô-men lái mục tiêu",
        "Em lấy mốc từ một bảng đã công bố, cho biết người lái thích vô-lăng nặng bao nhiêu. Xe càng nhanh, cua "
        "càng gắt thì vô-lăng càng nên nặng. Giá trị này là mô-men lái mục tiêu, và chỉ cần hai đại lượng đo được "
        "sẵn trên xe là vận tốc và gia tốc ngang. Từ đó em đặt ra yêu cầu: khi giữ cua trên đường trơn, vô-lăng "
        "không được lệch khỏi mục tiêu quá 10 %. Mốc này thấp hơn mức chênh lệch nhỏ nhất mà người lái nhận ra được "
        "trong phép đo em tham khảo."),
    6: ("Cấu trúc đề xuất MapPID",
        "Đề xuất của luận văn là giữ nguyên bản đồ và khâu bù đã chỉnh trên xe, rồi mắc thêm một nhánh PID song song. "
        "Nhánh này so mô-men đo trên tay lái với mục tiêu, còn lệch thì còn sửa, nên không cần biết mặt đường trơn "
        "cỡ nào. Em gọi cấu trúc này là MapPID. Để biết giữ bản đồ được gì và mất gì, em so nó với hai bộ khác: Map, "
        "tức chỉ có bản đồ như trên xe hiện nay, và PID thay hẳn bản đồ. Ba bộ chạy trên cùng mô hình xe và "
        "chọn tham số theo cùng một cách. Muốn so được thì trước hết cần một mô hình xe, đó là phần tiếp theo."),
}


# ---------------------------------------------------------------- page parts
def page(prs, title, section, number):
    """White page: real title placeholder, plain list of parts at the bottom."""
    s = prs.slides.add_slide(prs.slide_layouts[5])
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(LEFT), Inches(0.45), Inches(RIGHT - LEFT), Inches(0.7)
    tf = t.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MID
    tf.paragraphs[0].alignment = L
    run = tf.paragraphs[0].add_run()
    run.text = title
    style_run(run, 32, NAVY, True)

    line(s, LEFT, 6.95, RIGHT, 6.95, color=PALE, width=0.75)
    x = LEFT
    for i, name in enumerate(SECTIONS):
        w = 0.082 * len(name) + 0.42
        text(s, x, 7.03, w, 0.25, name, size=12, color=NAVY if i == section else GREY, bold=i == section)
        x += w
    text(s, RIGHT - 0.6, 7.03, 0.6, 0.25, str(number), size=12, color=GREY, align=R)
    return s


def label(s, x, y, w, h, value, size=18, color=INK, bold=False, align=C, spacing=1.0, math=False):
    return text(s, x, y, w, h, value, size=size, color=color, bold=bold, align=align, anchor=MID,
                spacing=spacing, math=math)


def block(s, x, y, w, h, value, color=INK, size=18, math=False):
    box(s, x, y, w, h, fill="FFFFFF", line=color, lw=1.5)
    label(s, x, y, w, h, value, size=size, color=color, math=math)


# ---------------------------------------------------------------- slides
def slide1(prs):
    s = prs.slides.add_slide(prs.slide_layouts[5])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(NAVY)
    text(s, 1.0, 0.75, 11, 0.8, [[("Đại học Quốc gia Thành phố Hồ Chí Minh", "C5D0E0", False)],
                                 [("Trường Đại học Bách khoa", "FFFFFF", True)]], size=18, spacing=1.15)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(1.0), Inches(2.35), Inches(11.3), Inches(1.75)
    tf = t.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MID
    for i, row in enumerate(["Bù trợ lực cho hệ thống trợ lực điện cột lái (C\u2011EPS)",
                             "trong điều kiện mặt đường thay đổi"]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment, p.line_spacing = L, 1.1
        run = p.add_run()
        run.text = row
        style_run(run, 38, "FFFFFF", True)
    line(s, 1.0, 4.45, 12.3, 4.45, color="5B7193", width=0.75)
    text(s, 1.0, 4.75, 2.6, 0.9, ["Học viên", "Giảng viên hướng dẫn"], size=20, color="C5D0E0", spacing=1.25)
    text(s, 3.75, 4.75, 6, 0.9, ["Trầm Minh Tân", "TS. Phùng Thanh Huy"], size=20, color="FFFFFF", spacing=1.25)
    text(s, 1.0, 6.5, 11.3, 0.4, "Luận văn thạc sĩ, chuyên ngành Kỹ thuật Cơ điện tử. Tháng 12 năm 2026",
         size=16, color="C5D0E0")
    return s


def slide2(prs):
    s = page(prs, "Hệ thống lái và trợ lực lái", 0, 2)
    cx, rack = 3.75, 5.6
    # steering wheel, column, rack and the two front wheels
    line(s, cx, 2.15, cx, rack, color=INK, width=4.5)
    box(s, cx - 1.05, 1.75, 2.1, 0.75, line=INK, lw=6, kind=MSO_SHAPE.OVAL)
    line(s, cx - 1.0, 2.13, cx + 1.0, 2.13, color=INK, width=4.5)
    line(s, 1.6, rack, 5.9, rack, color=INK, width=4.5)
    box(s, cx - 0.75, rack - 0.17, 1.5, 0.34, fill="FFFFFF", line=INK, lw=2)
    for x in (1.6, 5.9):
        wheel = box(s, x - 0.22, rack - 0.62, 0.44, 1.24, fill=GREY, kind=MSO_SHAPE.ROUNDED_RECTANGLE)
        wheel.rotation = 14
    # assist motor on the column
    box(s, cx - 0.28, 3.45, 0.56, 0.7, fill="FFFFFF", line=NAVY, lw=2)
    box(s, cx + 0.28, 3.55, 1.1, 0.5, fill=NAVY)
    label(s, cx + 1.5, 3.55, 2.0, 0.5, "động cơ điện", size=18, color=NAVY, bold=True, align=L)
    label(s, cx + 1.25, 1.88, 1.5, 0.5, "vô-lăng", size=18, align=L)
    label(s, cx + 0.2, 4.55, 1.5, 0.4, "cột lái", size=18, align=L)
    label(s, cx - 1.5, rack + 0.25, 3.0, 0.4, "bánh răng, thanh răng", size=18)
    label(s, 0.95, rack + 0.7, 1.4, 0.4, "bánh trước", size=18)
    line(s, cx - 0.55, 5.2, cx - 0.55, 2.75, color=RED, width=2, arrow=True)
    label(s, LEFT, 3.55, 2.3, 0.7, ["mặt đường", "đẩy ngược lên"], size=18, color=RED, align=R)

    x = 7.9
    text(s, x, 1.6, 4.68, 0.4, "Vô-lăng cần", size=20, color=NAVY, bold=True)
    text(s, x, 2.05, 4.68, 1.6, ["nhẹ khi đỗ xe, chạy chậm", "đủ nặng khi chạy nhanh,",
                                 "để cảm nhận được mặt đường"], size=20, spacing=1.2)
    line(s, x, 3.6, RIGHT, 3.6, color=PALE, width=0.75)
    text(s, x, 3.8, 4.68, 0.4, "Trợ lực lái điện (EPS)", size=20, color=NAVY, bold=True)
    text(s, x, 4.25, 4.68, 0.8, ["động cơ điện đánh lái cùng", "người lái, điều khiển bằng phần mềm"], size=20,
         spacing=1.2)
    line(s, x, 5.4, RIGHT, 5.4, color=PALE, width=0.75)
    text(s, x, 5.62, 4.68, 0.8, ["Luận văn xét loại đặt động cơ", "trên cột lái (C\u2011EPS)."], size=20, spacing=1.2)
    return s


def slide3(prs):
    s = page(prs, "Hệ thống trợ lực điện cột lái", 0, 3)
    s.shapes.add_picture(os.path.join(DRAFT, "ch1", "Hinh_1_1_EPAS_column.jpg"),
                         Inches(LEFT), Inches(1.5), width=Inches(6.2))
    text(s, LEFT, 6.23, 6.2, 0.25, "Ảnh: Samf4u, Wikimedia Commons, CC BY-SA 4.0, có thêm chú thích.",
         size=12, color=GREY)

    x = 7.5
    text(s, x, 1.45, 5.1, 0.4, "Khi xe giữ cua", size=20, color=NAVY, bold=True)
    label(s, x, 1.95, 5.08, 0.8, "T_{s}   =   T_{r}   −   T_{a}", size=34, color=NAVY)
    for i, (head, sub) in enumerate([("T_{s}", "phần tay người lái chịu"),
                                     ("T_{r}", "mặt đường đẩy ngược lên cột lái"),
                                     ("T_{a}", "phần động cơ gánh")]):
        y = 2.9 + 0.42 * i
        label(s, x, y, 0.6, 0.4, head, size=18, align=L)
        label(s, x + 0.6, y, 4.5, 0.4, sub, size=18, align=L)

    line(s, x, 4.4, RIGHT, 4.4, color=PALE, width=0.75)
    text(s, x, 4.55, 5.1, 0.4, "Động cơ gánh bao nhiêu?", size=20, color=NAVY, bold=True)
    label(s, x, 5.2, 0.5, 0.4, "T_{s}", size=20, align=L)
    label(s, x, 5.65, 0.5, 0.4, "v", size=20, align=L, math=True)
    line(s, x + 0.5, 5.42, x + 1.1, 5.42, arrow=True)
    line(s, x + 0.5, 5.87, x + 1.1, 5.87, arrow=True)
    block(s, x + 1.1, 5.1, 2.9, 1.08, ["Bản đồ trợ lực", "chỉnh sẵn cho đường khô"], size=17)
    line(s, x + 4.0, 5.64, x + 4.55, 5.64, arrow=True)
    label(s, x + 4.58, 5.42, 0.5, 0.4, "T_{a}", size=20)
    text(s, x, 6.3, 5.1, 0.3, "v: vận tốc xe", size=14, color=GREY, math=True)
    return s


def slide4(prs):
    s = page(prs, "Trợ lực thừa khi mặt đường trơn", 0, 4)
    x0, h = 2.75, 0.95
    rows = [("Đường khô", 1.95, 3.3, 5.9), ("Đường trơn", 3.65, 2.15, 5.2)]
    for name, y, ts, ta in rows:
        label(s, LEFT, y, 1.9, h, name, size=22, color=NAVY, bold=True, align=L)
        box(s, x0, y, ts, h, fill=NAVY)
        label(s, x0, y, ts, h, "T_{s}  tay lái", size=20, color="FFFFFF")
        box(s, x0 + ts, y, ta, h, fill=SOFT)
        label(s, x0 + ts, y, ta, h, "T_{a}  động cơ", size=20, color=INK)
    dry_end, wet_end = x0 + 3.3 + 5.9, x0 + 2.15 + 5.2
    # total reaction torque above the dry bar
    line(s, x0, 1.72, dry_end, 1.72, color=GREY, width=1)
    for x in (x0, dry_end):
        line(s, x, 1.65, x, 1.79, color=GREY, width=1)
    box(s, 6.25, 1.52, 2.2, 0.4, fill="FFFFFF")
    label(s, 6.25, 1.52, 2.2, 0.4, "T_{r}  mặt đường", size=18, color=GREY)
    # what the driver loses, and how much the reaction dropped
    line(s, x0 + 3.3, 2.9, x0 + 3.3, 5.05, color=RED, width=1.5, dash=True)
    line(s, x0 + 3.3, 4.85, x0 + 2.15, 4.85, color=RED, width=1.75, arrow=True)
    text(s, x0, 5.1, 5.6, 0.4, "Vô-lăng nhẹ đi bất thường", size=20, color=RED, bold=True)
    line(s, dry_end, 2.9, dry_end, 4.6, color=GREY, width=1, dash=True)
    line(s, dry_end, 4.12, wet_end, 4.12, color=GREY, width=1.25, arrow=True)
    label(s, wet_end, 4.18, dry_end - wet_end, 0.4, "T_{r} giảm", size=18, color=GREY)
    text(s, x0, 5.95, 9.8, 0.4, "Bản đồ chỉ nhận T_{s} và vận tốc xe, không có tín hiệu nào báo mặt đường trơn.",
         size=20)
    text(s, x0, 6.45, 9.8, 0.3, "Hình minh họa, độ dài các thanh không theo tỉ lệ.", size=12, color=GREY)
    return s


def slide5(prs):
    s = page(prs, "Mô-men lái mục tiêu", 1, 5)
    # Table 2.1 of the thesis, from [13]
    data = CategoryChartData()
    data.categories = ["20", "40", "60", "80", "100"]
    series = [("0.4 g", (1.8, 2.4, 2.9, 3.3, 3.4), "0B2545"), ("0.3 g", (1.6, 2.3, 2.8, 3.1, 3.3), "3E5C86"),
              ("0.2 g", (1.5, 2.0, 2.4, 2.8, 3.0), "5F7BA3"), ("0.1 g", (1.0, 1.7, 2.1, 2.3, 2.6), "8296B2")]
    for name, values, _ in series:
        data.add_series(name, values)
    text(s, LEFT, 1.45, 7.2, 0.35, "Mô-men vô-lăng người lái ưa thích (N·m)", size=18, color=INK)
    chart = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(LEFT - 0.1), Inches(1.85), Inches(7.2),
                               Inches(4.35), data).chart
    chart.has_legend = chart.has_title = False
    chart.font.size, chart.font.name = Pt(16), FONT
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
        run.font.size, run.font.name, run.font.bold = Pt(16), FONT, True
        run.font.color.rgb = rgb(color)
    text(s, LEFT, 6.2, 7.0, 0.3, "Vận tốc xe (km/h)", size=16, color=GREY, align=C)
    text(s, LEFT, 6.52, 7.0, 0.3, "Mỗi đường là một mức gia tốc ngang (g). Số liệu: Bảng 2.1 của luận văn, theo [13].",
         size=12, color=GREY)

    x = 8.45
    text(s, x, 1.85, 4.13, 1.3, ["Xe càng nhanh, cua càng gắt", "thì vô-lăng càng nên nặng."], size=20,
         spacing=1.15)
    text(s, x, 2.85, 4.13, 0.8, ["Mục tiêu T_{ref} tra theo vận tốc", "và gia tốc ngang của xe."], size=20,
         spacing=1.15)
    line(s, x, 4.0, RIGHT, 4.0, color=PALE, width=0.75)
    text(s, x, 4.2, 4.13, 0.4, "Yêu cầu khi giữ cua trên đường trơn", size=18, color=NAVY, bold=True)
    label(s, x, 4.7, 4.13, 0.7, "|ε_{w}| ≤ 10 %", size=34, color=NAVY, align=L)
    text(s, x, 5.55, 4.13, 0.7, ["ε_{w}: độ lệch của T_{s} so với T_{ref},", "dấu âm là vô-lăng nhẹ hơn mục tiêu"],
         size=16, color=GREY, spacing=1.1)
    return s


def slide6(prs):
    s = page(prs, "Cấu trúc đề xuất MapPID", 1, 6)
    y1, y2, xs = 1.95, 3.6, 9.6
    # the car's own controller, kept as it is
    label(s, LEFT, y1 - 0.25, 1.0, 0.5, "T_{s}, v", size=20, align=L, math=True)
    line(s, 1.6, y1, 5.6, y1, arrow=True)
    block(s, 5.6, y1 - 0.48, 2.9, 0.96, ["Bản đồ và khâu bù", "giữ nguyên"], color=MAP)
    line(s, 8.5, y1, xs, y1, color=MAP, width=1.75)
    line(s, xs, y1, xs, y2 - 1.02, color=MAP, width=1.75, arrow=True)
    summing(s, xs, y2 - 0.82)
    label(s, xs - 0.2, y2 - 1.04, 0.4, 0.4, "+", size=20)
    line(s, xs + 0.2, y2 - 0.82, xs + 1.0, y2 - 0.82, arrow=True)
    label(s, xs + 1.05, y2 - 1.07, 1.95, 0.5, "lệnh trợ lực", size=18, align=L)
    # the added feedback branch
    block(s, LEFT, y2 - 0.48, 2.6, 0.96, ["Mục tiêu", "theo v và a_{y}"], math=True)
    line(s, 3.35, y2, 4.3, y2, arrow=True)
    label(s, 3.38, y2 - 0.48, 0.75, 0.42, "T_{ref}", size=18)
    summing(s, 4.5, y2)
    label(s, 4.22, y2 + 0.13, 0.25, 0.35, "−", size=18)
    label(s, 4.55, y2 - 0.55, 0.25, 0.35, "+", size=16)
    line(s, 4.5, y1, 4.5, y2 - 0.2, arrow=True)
    label(s, 4.62, y1 + 0.42, 0.5, 0.42, "T_{s}", size=18)
    line(s, 4.7, y2, 5.6, y2, arrow=True)
    label(s, 4.85, y2 + 0.05, 0.6, 0.42, "e_{T}", size=18)
    block(s, 5.6, y2 - 0.48, 2.9, 0.96, ["PID", "nhánh thêm vào"], color=MAPPID)
    line(s, 8.5, y2, xs, y2, color=MAPPID, width=1.75)
    line(s, xs, y2, xs, y2 - 0.62, color=MAPPID, width=1.75, arrow=True)
    text(s, LEFT, 4.22, 11.8, 0.3, "v: vận tốc xe;  a_{y}: gia tốc ngang;  e_{T} = T_{s} − T_{ref}", size=14, color=GREY,
         math=True)

    text(s, LEFT, 4.75, 11.8, 0.35, "Ba bộ điều khiển được so sánh", size=20, color=NAVY, bold=True)
    y = 5.2
    line(s, LEFT, y, RIGHT, y, color=NAVY, width=1.25)
    for name, made, role, color in [("Map", "bản đồ và khâu bù", "như trên xe hiện nay", MAP),
                                    ("PID", "PID, không có bản đồ", "thay hẳn bản đồ", PID),
                                    ("MapPID", "bản đồ, khâu bù và nhánh PID", "đề xuất của luận văn", MAPPID)]:
        label(s, LEFT, y, 1.8, 0.45, name, size=18, color=color, bold=True, align=L)
        label(s, 2.6, y, 5.2, 0.45, made, size=18, align=L)
        label(s, 8.3, y, 4.2, 0.45, role, size=18, align=L)
        y += 0.45
        line(s, LEFT, y, RIGHT, y, color=NAVY if name == "MapPID" else PALE, width=1.25 if name == "MapPID" else 0.75)
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, NAME, NAME + ".pptx")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in enumerate((slide1, slide2, slide3, slide4, slide5, slide6), 1):
        make(prs).notes_slide.notes_text_frame.text = NOTES[number][1]
    prs.save(out)
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("# 00 Đặt vấn đề và đề xuất: lời nói (script thuyết trình)\n\n"
                f"File slide: `{NAME}.pptx` (slide 1-6, có trang bìa). Lời nói cũng nằm trong Notes của từng slide. "
                "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.\n")
        for number, (title, talk) in NOTES.items():
            f.write(f'\n## Slide {number}. {title}\n\n"{talk}"\n')
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
