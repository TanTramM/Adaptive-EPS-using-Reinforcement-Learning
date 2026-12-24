# Build part 00 (cover, problem, proposal: slides 1-6) of the defence deck. Usage: python part_00.py [out.pptx]
# Notes and 00_DatVanDe_DeXuat_loinoi.md both come from NOTES below. Order follows FLOW_BaoVe.md.
import os
import sys

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from build_v3 import (C, DRAFT, FONT, GREY, INK, L, MAP, MAPPID, NAVY, PALE, PID, R, SECTIONS, TALK,
                      box, line, rgb, style_run, summing, text)

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
NAME = "00_DatVanDe_DeXuat"
RED = "A6192E"
SOFT = "DDE3EB"
LEFT, RIGHT = 0.75, 12.58
MID = MSO_ANCHOR.MIDDLE

NOTES = {
    1: ("Trang bìa",
        "Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày đề án về bù trợ lực "
        "cho hệ thống trợ lực điện cột lái khi mặt đường thay đổi, dưới sự hướng dẫn của thầy Phùng Thanh Huy."),
    2: ("Hệ thống lái và trợ lực lái",
        "Trước hết em xin giới thiệu ngắn về hệ thống lái. Khi người lái xoay vô-lăng, chuyển động đi qua cột lái "
        "xuống cơ cấu bánh răng thanh răng rồi bẻ hai bánh trước. Ngược lại, mặt đường tác dụng lên bánh xe và "
        "đẩy ngược lên vô-lăng, nhờ vậy người lái cảm nhận được mặt đường. Vô-lăng phải nhẹ khi đỗ xe hay chạy chậm, nhưng "
        "phải đủ nặng khi chạy nhanh. Vì thế phần lớn xe du lịch hiện nay có một động cơ điện đánh lái cùng người lái, "
        "gọi là trợ lực lái điện. Đề án xét loại đặt động cơ ngay trên cột lái."),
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
        "Đề xuất của đề án là giữ nguyên bản đồ và khâu bù đã chỉnh trên xe, rồi mắc thêm một nhánh PID song song. "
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
    style_run(run, 28, NAVY, True)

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


def head(s, x, y, w, value):
    return text(s, x, y, w, 0.34, value, size=17, color=NAVY, bold=True)


def bullets(s, x, y, w, h, items, size=16, math=False):
    """Native PowerPoint bullets with a hanging indent."""
    shp = text(s, x, y, w, h, items, size=size, spacing=1.0, math=math)
    for i, p in enumerate(shp.text_frame.paragraphs):
        ppr = p._p.get_or_add_pPr()
        ppr.set("marL", str(Inches(0.2)))
        ppr.set("indent", str(-Inches(0.2)))
        if i:
            p.space_before = Pt(4)
        mark = etree.SubElement(ppr, qn("a:buChar"))
        mark.set("char", "•")
    return shp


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
    text(s, 1.0, 6.5, 11.3, 0.4, "Đề án tốt nghiệp, chuyên ngành Kỹ thuật Cơ điện tử. Tháng 12 năm 2026",
         size=16, color="C5D0E0")
    return s


def slide2(prs):
    s = page(prs, "Hệ thống lái và trợ lực lái", 0, 2)
    # 3D model rendered by render_steering_3d.py; anchors are fractions of the picture, from its top left corner
    px, py, pw = 0.72, 1.4, 7.0
    ph = pw * 1140 / 1500
    s.shapes.add_picture(os.path.join(ASSETS, "he_thong_lai_3D.png"), Inches(px), Inches(py), width=Inches(pw))
    for ax, ay, tx, ty, name, left in [(0.392, 0.097, 4.35, 1.80, "vô-lăng", False),
                                       (0.371, 0.241, 4.65, 2.55, "cột lái", False),
                                       (0.346, 0.425, 2.35, 4.30, "động cơ trợ lực", True),
                                       (0.443, 0.680, 3.95, 6.30, "thanh răng", False)]:
        x, y, color = px + ax * pw, py + ay * ph, NAVY if left else INK
        line(s, x, y, tx + (0.08 if left else -0.08), ty, color=GREY, width=1)
        box(s, x - 0.035, y - 0.035, 0.07, 0.07, fill=color, kind=MSO_SHAPE.OVAL)
        label(s, tx - 2.2 if left else tx, ty - 0.2, 2.2, 0.4, name, size=16, color=color, bold=left,
              align=R if left else L)
    label(s, 5.05, 5.55, 2.2, 0.4, "bánh trước", size=16)

    x, w = 7.9, RIGHT - 7.9
    head(s, x, 1.4, w, "Hai yêu cầu đối lập của vô-lăng")
    bullets(s, x, 1.78, w, 0.95, ["Đủ nhẹ khi đỗ xe và chạy chậm",
                                  "Đủ nặng khi chạy nhanh, để người lái cảm nhận được phản lực từ mặt đường"])
    line(s, x, 2.88, RIGHT, 2.88, color=PALE, width=0.75)
    head(s, x, 3.0, w, "Trợ lực lái điện (EPS)")
    bullets(s, x, 3.38, w, 1.5, ["Động cơ điện tạo mô-men hỗ trợ người lái, thay cho cụm trợ lực thủy lực",
                                 "Không cần bơm, dầu và ống dẫn nên gọn nhẹ, dễ bảo dưỡng",
                                 "Đặc tính trợ lực lập trình bằng phần mềm"])
    line(s, x, 4.98, RIGHT, 4.98, color=PALE, width=0.75)
    head(s, x, 5.1, w, "Vị trí đặt động cơ")
    bullets(s, x, 5.48, w, 1.3, ["Trên cột lái, trục bánh răng hoặc thanh răng",
                                 "Đề án xét kiểu cột lái (C\u2011EPS): đặt trong cabin nên không cần chống nước, "
                                 "hợp với xe có lực thanh răng nhỏ"])
    return s


def slide3(prs):
    s = page(prs, "Hệ thống trợ lực điện cột lái", 0, 3)
    s.shapes.add_picture(os.path.join(DRAFT, "ch1", "Hinh_1_1_EPAS_column.jpg"),
                         Inches(LEFT), Inches(1.5), width=Inches(6.2))
    text(s, LEFT, 6.23, 6.2, 0.25, "Ảnh: Samf4u, Wikimedia Commons, CC BY-SA 4.0, có thêm chú thích.",
         size=12, color=GREY)

    x, w = 7.4, RIGHT - 7.4
    head(s, x, 1.4, w, "Cân bằng mô-men khi xe giữ cua")
    label(s, x, 1.8, w, 0.6, "T_{s}   =   T_{r}   −   T_{a}", size=28, color=NAVY)
    for i, (sym, sub) in enumerate([("T_{s}", "mô-men thanh xoắn, phần tay người lái chịu"),
                                    ("T_{r}", "mô-men phản lực từ mặt đường lên cột lái"),
                                    ("T_{a}", "mô-men trợ lực, phần động cơ gánh")]):
        y = 2.5 + 0.34 * i
        label(s, x, y, 0.5, 0.34, sym, size=16, align=L)
        label(s, x + 0.5, y, w - 0.5, 0.34, sub, size=16, align=L)

    line(s, x, 3.7, RIGHT, 3.7, color=PALE, width=0.75)
    head(s, x, 3.82, w, "Bản đồ trợ lực quyết định phần động cơ gánh")
    label(s, x, 4.32, 0.4, 0.36, "T_{s}", size=16, align=L)
    label(s, x, 4.7, 0.4, 0.36, "v", size=16, align=L, math=True)
    line(s, x + 0.4, 4.5, x + 1.1, 4.5, arrow=True)
    line(s, x + 0.4, 4.88, x + 1.1, 4.88, arrow=True)
    block(s, x + 1.1, 4.3, 2.9, 0.78, ["Bản đồ trợ lực", "chỉnh sẵn cho đường khô"], size=16)
    line(s, x + 4.0, 4.69, x + 4.6, 4.69, arrow=True)
    label(s, x + 4.65, 4.51, 0.5, 0.36, "T_{a}", size=16)
    bullets(s, x, 5.22, w, 1.5, ["Bảng tra hai chiều, đầu vào là T_{s} và vận tốc xe",
                                 "Xe càng nhanh, bản đồ càng thoải: trợ lực giảm để tay lái nặng hơn",
                                 "Đi kèm khâu bù sớm – trễ pha để vòng điều khiển không rung"])
    return s


def slide4(prs):
    s = page(prs, "Trợ lực thừa khi mặt đường trơn", 0, 4)
    x0, h = 2.75, 0.68
    rows = [("Đường khô", 1.72, 3.3, 5.9), ("Đường trơn", 2.85, 2.15, 5.2)]
    for name, y, ts, ta in rows:
        label(s, LEFT, y, 1.9, h, name, size=18, color=NAVY, bold=True, align=L)
        box(s, x0, y, ts, h, fill=NAVY)
        label(s, x0, y, ts, h, "T_{s}  tay lái", size=16, color="FFFFFF")
        box(s, x0 + ts, y, ta, h, fill=SOFT)
        label(s, x0 + ts, y, ta, h, "T_{a}  động cơ", size=16, color=INK)
    dry_end, wet_end = x0 + 3.3 + 5.9, x0 + 2.15 + 5.2
    # total reaction torque above the dry bar
    line(s, x0, 1.52, dry_end, 1.52, color=GREY, width=1)
    for x in (x0, dry_end):
        line(s, x, 1.45, x, 1.59, color=GREY, width=1)
    box(s, 6.25, 1.34, 2.2, 0.36, fill="FFFFFF")
    label(s, 6.25, 1.34, 2.2, 0.36, "T_{r}  mặt đường", size=16, color=GREY)
    # what the driver loses, and how much the reaction dropped
    line(s, x0 + 3.3, 2.4, x0 + 3.3, 3.85, color=RED, width=1.5, dash=True)
    line(s, x0 + 3.3, 3.71, x0 + 2.15, 3.71, color=RED, width=1.75, arrow=True)
    label(s, x0 + 3.45, 3.56, 4.0, 0.34, "Vô-lăng nhẹ đi bất thường", size=16, color=RED, bold=True, align=L)
    line(s, dry_end, 2.4, dry_end, 3.5, color=GREY, width=1, dash=True)
    line(s, dry_end, 3.02, wet_end, 3.02, color=GREY, width=1.25, arrow=True)
    label(s, wet_end, 3.08, dry_end - wet_end, 0.36, "T_{r} giảm", size=16, color=GREY)
    text(s, x0, 3.98, 9.8, 0.25, "Hình minh họa, độ dài các thanh không theo tỉ lệ.", size=12, color=GREY)

    line(s, LEFT, 4.32, RIGHT, 4.32, color=PALE, width=0.75)
    w = 5.65
    head(s, LEFT, 4.44, w, "Vì sao bản đồ không xử lý được")
    bullets(s, LEFT, 4.82, w, 1.9, ["Chỉ nhận T_{s} và vận tốc xe, không có tín hiệu nào báo mặt đường trơn",
                                    "T_{s} nhỏ đi thì bản đồ cũng giảm trợ lực, nhưng chỉ bù được một phần",
                                    "Làm bản đồ dốc hơn thì bù tốt hơn, nhưng vòng điều khiển dễ dao động và "
                                    "khuếch đại nhiễu cảm biến"])
    x = RIGHT - 5.4
    head(s, x, 4.44, 5.4, "Hậu quả")
    bullets(s, x, 4.82, 5.4, 1.9, ["Người lái mất cảm giác mặt đường",
                                   "Người lái thiếu kinh nghiệm dễ đánh lái nhiều hơn mức cần trong khúc cua",
                                   "Tăng nguy cơ mất kiểm soát xe"])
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
    text(s, LEFT, 6.52, 7.0, 0.3, "Mỗi đường là một mức gia tốc ngang (g). Số liệu: Bảng 2.1 của đề án, theo [13].",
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
    bullets(s, x, 5.72, w, 1.1, ["Chênh lệch nhỏ nhất người lái nhận ra được là 10.2 đến 18 % [26]",
                                 "Phép đo ở trạng thái tĩnh, chưa phải khi lái"])
    return s


def slide6(prs):
    s = page(prs, "Cấu trúc đề xuất MapPID", 1, 6)
    y1, y2, xs = 1.8, 3.25, 9.3
    # the car's own controller, kept as it is
    label(s, LEFT, y1 - 0.25, 1.0, 0.5, "T_{s}, v", size=16, align=L, math=True)
    line(s, 1.6, y1, 5.6, y1, arrow=True)
    block(s, 5.6, y1 - 0.4, 2.9, 0.8, ["Bản đồ và khâu bù", "giữ nguyên"], color=MAP, size=16)
    line(s, 8.5, y1, xs, y1, color=MAP, width=1.75)
    line(s, xs, y1, xs, y2 - 0.925, color=MAP, width=1.75, arrow=True)
    summing(s, xs, y2 - 0.725)
    label(s, xs - 0.2, y2 - 0.925, 0.4, 0.4, "+", size=16)
    line(s, xs + 0.2, y2 - 0.725, xs + 1.0, y2 - 0.725, arrow=True)
    label(s, xs + 1.05, y2 - 0.975, 1.95, 0.5, "lệnh trợ lực", size=16, align=L)
    # the added feedback branch
    block(s, LEFT, y2 - 0.4, 2.6, 0.8, ["Mục tiêu", "theo v và a_{y}"], size=16, math=True)
    line(s, 3.35, y2, 4.3, y2, arrow=True)
    label(s, 3.38, y2 - 0.48, 0.75, 0.42, "T_{ref}", size=16)
    summing(s, 4.5, y2)
    label(s, 4.22, y2 + 0.13, 0.25, 0.35, "−", size=16)
    label(s, 4.55, y2 - 0.55, 0.25, 0.35, "+", size=16)
    line(s, 4.5, y1, 4.5, y2 - 0.2, arrow=True)
    label(s, 4.62, y1 + 0.42, 0.5, 0.42, "T_{s}", size=16)
    line(s, 4.7, y2, 5.6, y2, arrow=True)
    label(s, 4.85, y2 + 0.05, 0.6, 0.42, "e_{T}", size=16)
    block(s, 5.6, y2 - 0.4, 2.9, 0.8, ["PID", "nhánh thêm vào"], color=MAPPID, size=16)
    line(s, 8.5, y2, xs, y2, color=MAPPID, width=1.75)
    line(s, xs, y2, xs, y2 - 0.525, color=MAPPID, width=1.75, arrow=True)
    text(s, LEFT, 3.8, 11.8, 0.3, "v: vận tốc xe;  a_{y}: gia tốc ngang;  e_{T} = T_{s} − T_{ref}", size=14, color=GREY,
         math=True)

    bullets(s, LEFT, 4.2, RIGHT - LEFT, 0.6,
            ["Bản đồ lo phần trợ lực nền đã chỉnh cho đường khô; nhánh PID sửa phần lệch còn lại so với T_{ref}, "
             "không cần biết hệ số bám",
             "Mỗi xe chỉ cần chỉnh thêm bốn tham số PID và lập bảng mô-men lái mục tiêu"])
    y = 5.0
    line(s, LEFT, y, RIGHT, y, color=NAVY, width=1.25)
    cols = [(LEFT, 1.6), (2.4, 3.6), (6.1, 2.6), (8.9, 3.68)]
    rows = [("Bộ điều khiển", "Gồm", "Bám theo T_{ref}", "Vai trò trong so sánh", None),
            ("Map", "bản đồ và khâu bù", "không", "mốc: như trên xe hiện nay", MAP),
            ("PID", "PID, không có bản đồ", "có", "thay hẳn bản đồ", PID),
            ("MapPID", "bản đồ, khâu bù và nhánh PID", "có", "đề xuất của đề án", MAPPID)]
    for *cells, color in rows:
        for k, ((cx, cw), value) in enumerate(zip(cols, cells)):
            top = color is None
            label(s, cx, y, cw, 0.36, value, size=16, align=L, bold=top or k == 0,
                  color=NAVY if top else color if k == 0 else INK)
        y += 0.36
        strong = cells[0] in ("Bộ điều khiển", "MapPID")
        line(s, LEFT, y, RIGHT, y, color=NAVY if strong else PALE, width=1.25 if strong else 0.75)
    text(s, LEFT, 6.55, 11.8, 0.3, "Phạm vi: mô phỏng số và chạy mã trên vi điều khiển, chưa thử trên hệ lái hay xe thật.",
         size=14, color=GREY)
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
