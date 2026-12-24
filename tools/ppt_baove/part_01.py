# Build part 01 (plant model: slides 7-10) of the defence deck. Usage: python part_01.py [out.pptx]
# Same layout as part_00.py; order follows FLOW_BaoVe.md. Notes and 01_MoHinh_loinoi.md come from NOTES below.
import math
import os
import sys

from lxml import etree
from pptx import Presentation
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from build_v3 import C, FONT, GREY, INK, L, NAVY, PALE, R, TALK, box, line, rgb, text
from part_00 import ASSETS, LEFT, RED, RIGHT, SOFT, block, bullets, head, label, page

NAME = "01_MoHinh"
FIRST = 7

NOTES = {
    7: ("Mô hình đối tượng",
        "Để so các bộ điều khiển, em cần một chiếc xe mô phỏng. Mô hình gồm ba cụm nối thành vòng: cột lái, lốp và "
        "thân xe. Người lái xoay vô-lăng thì cột lái quay, bánh trước bẻ góc, lốp sinh lực ngang và xe vào cua. "
        "Đường màu đỏ là đường mà mặt đường tác động lên tay người lái: hệ số bám chỉ đi vào lốp, làm mô-men "
        "phản lực thay đổi, rồi truyền ngược lên cột lái. Bộ điều khiển không đo được hệ số bám, nó chỉ biết mô-men "
        "trên cột lái, vận tốc và gia tốc ngang. Sau đây em xin đi vào từng cụm."),
    8: ("Mô hình cột lái",
        "Cụm thứ nhất là cột lái. Giữa vô-lăng và trục lái dưới có một thanh xoắn, là thanh màu đỏ. Tay người lái càng "
        "nặng thì thanh này xoắn càng nhiều, nên cảm biến đo độ xoắn là biết mô-men trên tay lái. Trục lái dưới chịu "
        "bốn thứ: mô-men từ tay lái và từ động cơ đẩy đi, mô-men phản lực mặt đường cùng ma sát cản lại. Thông số lấy "
        "từ một công trình đã nhận dạng trên xe thật. Điều cần nhớ ở đây là cột lái rất dễ dao động, vì "
        "vậy bản đồ trợ lực luôn phải đi kèm một khâu bù."),
    9: ("Mô hình lốp",
        "Cụm thứ hai là lốp, nơi duy nhất hệ số bám đi vào mô hình. Hình bên trái: bánh xe trượt càng nhiều thì lực "
        "ngang càng tăng, nhưng tới một mức thì bão hòa, và đường trơn thì mức đó thấp hơn hẳn. Hình giữa: lực ngang "
        "không đặt đúng tâm vết tiếp xúc mà lệch về sau một đoạn gọi là vệt lốp, lốp trượt nhiều thì đoạn này ngắn lại. "
        "Lực ngang nhân với cánh tay đòn cho mô-men phản lực ở hình bên phải. Vì cả hai cùng giảm "
        "nên đường trơn làm mô-men phản lực giảm mạnh. Ví dụ xe giữ cùng một khúc cua ở 60 km/h, "
        "tức lực ngang không đổi, thì chỉ riêng cánh tay đòn ngắn lại đã làm mô-men phản lực giảm khoảng 14 %."),
    10: ("Mô hình thân xe",
         "Cụm thứ ba là thân xe. Em dùng mô hình xe đạp, tức là gộp hai bánh mỗi cầu thành một bánh ở giữa. Lực ngang ở "
         "hai cầu làm xe dịch ngang và quay quanh trục đứng. Chuyển động này lại làm thay đổi góc trượt của lốp, nên ba "
         "cụm nối thành một vòng kín. Gia tốc ngang tính được ở đây chính là đại lượng dùng để tra mô-men lái mục tiêu. "
         "Mô hình chỉ dùng cho chạy bình thường, không dùng khi xe gần mất ổn định hay phanh gấp. "
         "Có mô hình rồi, em xin sang phần bộ điều khiển."),
}

# Table 3.2 of the thesis
F_ZF, C_ALPHA, SHAPE, CURVE = 9097.46, 160000.0, 1.3, -1.0
E_C, T_0, N_ST = 0.023, 0.025, 16


def lateral_force(alpha, mu):
    """Magic Formula, eq. (2.9) and (2.10), front axle, N."""
    d = mu * F_ZF
    x = C_ALPHA / (SHAPE * d) * alpha
    return d * math.sin(SHAPE * math.atan(x - CURVE * (x - math.atan(x))))


def reaction_torque(alpha, mu):
    """Eq. (3.2) to (3.4), N.m."""
    trail = max(0.0, T_0 - T_0 * C_ALPHA * math.tan(alpha) / (3 * mu * F_ZF))
    return lateral_force(alpha, mu) * (E_C + trail) / N_ST


def picture(s, name, x, y, w):
    return s.shapes.add_picture(os.path.join(ASSETS, name), Inches(x), Inches(y), width=Inches(w))


def leader(s, ax, ay, tx, ty, value, left=False, color=INK, w=2.6, bold=False):
    """Dot on the picture, thin line, label beside its end."""
    line(s, ax, ay, tx + (0.08 if left else -0.08), ty, color=GREY, width=1)
    box(s, ax - 0.035, ay - 0.035, 0.07, 0.07, fill=color, kind=MSO_SHAPE.OVAL)
    label(s, tx - w if left else tx, ty - 0.2, w, 0.4, value, size=16, color=color, bold=bold, align=R if left else L,
          math=True)


def curves(s, x, y, w, h, fn, top, unit):
    """Native chart of fn(alpha, mu) for three friction levels, slip angle 0 to 12 degrees."""
    data = XyChartData()
    levels = [(0.8, NAVY), (0.5, "5F7BA3"), (0.3, RED)]
    for mu, _ in levels:
        sr = data.add_series("μ = %.1f" % mu)
        for i in range(121):
            sr.add_data_point(i / 10, round(fn(math.radians(i / 10), mu), 4))
    chart = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(x), Inches(y), Inches(w), Inches(h),
                               data).chart
    chart.has_legend = chart.has_title = False
    chart.font.size, chart.font.name = Pt(12), FONT
    chart.font.color.rgb = rgb(GREY)
    va, ca = chart.value_axis, chart.category_axis
    va.minimum_scale, va.maximum_scale, va.major_unit = 0, top, unit
    ca.minimum_scale, ca.maximum_scale, ca.major_unit = 0, 12, 3
    ca.has_major_gridlines = False
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = rgb("E4E8EE")
    va.format.line.fill.background()
    ca.format.line.color.rgb = rgb(PALE)
    ca.major_tick_mark = va.major_tick_mark = XL_TICK_MARK.NONE
    for sr, (mu, color) in zip(chart.plots[0].series, levels):
        sr.smooth = False
        sr.marker.style = XL_MARKER_STYLE.NONE
        sr.format.line.color.rgb = rgb(color)
        sr.format.line.width = Pt(2.25)
        lab = sr.points[104].data_label
        lab.position = XL_LABEL_POSITION.ABOVE
        run = lab.text_frame.paragraphs[0].add_run()
        run.text = ("μ = %.1f" % mu)
        run.font.size, run.font.name, run.font.bold = Pt(13), FONT, True
        run.font.color.rgb = rgb(color)


# ---------------------------------------------------------------- slides
def slide7(prs):
    s = page(prs, "Mô hình đối tượng", 2, 7)
    top, mid, bottom, low = 1.8, 2.62, 3.44, 3.84
    for x, w, name, png, pw, ratio in [(2.35, 2.3, "Cột lái", "cot_lai_3D.png", 1.2, 1),
                                       (5.95, 2.5, "Lốp", "banh_xe_3D.png", 1.2, 1),
                                       (9.75, 2.0, "Thân xe", "than_xe_3D.png", 1.85, 0.625)]:
        block(s, x, top, w, bottom - top, "")
        picture(s, png, x + (w - pw) / 2, top + 0.03 + (1.2 - pw * ratio) / 2, pw)
        label(s, x, bottom - 0.4, w, 0.36, name, size=18, color=NAVY, bold=True)
    # inputs of the column
    label(s, LEFT, 2.1, 1.0, 0.36, "góc lái θ_{1}", size=16, align=L)
    line(s, 1.8, 2.28, 2.35, 2.28, arrow=True)
    label(s, LEFT, 2.78, 1.05, 0.36, "trợ lực T_{a}", size=16, align=L)
    line(s, 1.8, 2.96, 2.35, 2.96, arrow=True)
    # column -> tyre -> body
    line(s, 4.65, mid, 5.95, mid, arrow=True)
    label(s, 4.65, mid - 0.4, 1.25, 0.36, "góc bánh xe", size=16)
    line(s, 8.45, mid, 9.75, mid, arrow=True)
    label(s, 8.45, mid - 0.4, 1.25, 0.36, "lực ngang", size=16)
    line(s, 11.75, mid, 12.2, mid, arrow=True)
    label(s, 12.22, mid - 0.18, 0.36, 0.36, "a_{y}", size=16)
    # speed to tyre and body
    label(s, 8.0, 1.24, 1.6, 0.34, "vận tốc v", size=16, math=True, align=L)
    line(s, 7.85, 1.3, 7.85, top, arrow=True)
    line(s, 7.85, 1.6, 10.75, 1.6)
    line(s, 10.75, 1.6, 10.75, top, arrow=True)
    # body motion back to the tyre
    line(s, 10.75, bottom, 10.75, low)
    line(s, 10.75, low, 7.85, low)
    line(s, 7.85, low, 7.85, bottom, arrow=True)
    label(s, 8.0, low + 0.02, 2.6, 0.34, "chuyển động của xe", size=16)
    # path of the friction coefficient up to the driver's hand
    label(s, 4.45, 1.24, 1.93, 0.34, "hệ số bám μ", size=16, color=RED, bold=True, align=R, math=True)
    line(s, 6.5, 1.3, 6.5, top, color=RED, width=2, arrow=True)
    line(s, 6.5, bottom, 6.5, low, color=RED, width=2)
    line(s, 6.5, low, 4.1, low, color=RED, width=2)
    line(s, 4.1, low, 4.1, bottom, color=RED, width=2, arrow=True)
    label(s, 4.1, low + 0.02, 2.4, 0.34, "phản lực T_{r}", size=16, color=RED, bold=True)
    line(s, 2.85, bottom, 2.85, low + 0.3, color=RED, width=2, arrow=True)
    label(s, LEFT, low - 0.06, 2.0, 0.36, "tay lái cảm nhận T_{s}", size=16, color=RED, bold=True, align=L)

    line(s, LEFT, 4.36, RIGHT, 4.36, color=PALE, width=0.75)
    w = 3.72
    for i, (name, items) in enumerate([
            ("Cột lái: nối tay người lái với bánh xe",
             ["Tay người lái và động cơ cùng xoay trục lái, mặt đường đẩy ngược lại",
              "Cho biết T_{s}, độ nặng mà tay lái cảm nhận"]),
            ("Lốp: nối xe với mặt đường",
             ["Bánh bẻ góc thì lốp sinh lực ngang, kéo xe vào cua",
              "Đường trơn thì lốp bám kém, phản lực lên tay lái giảm"]),
            ("Thân xe: chuyển động của xe",
             ["Lực ngang làm xe dịch ngang và quay, rồi chuyển động này tác động trở lại lốp",
              "Cho gia tốc ngang a_{y} để tra mô-men mục tiêu"])]):
        x = LEFT + i * (w + 0.335)
        head(s, x, 4.48, w, name)
        bullets(s, x, 4.86, w, 1.5, items)
    text(s, LEFT, 6.48, RIGHT - LEFT, 0.3,
         "Bộ điều khiển chỉ nhận T_{s}, v và a_{y} qua cảm biến có nhiễu, không đo μ. Góc vô-lăng được cho trước, "
         "không mô hình hóa người lái.", size=14, color=GREY, math=True)
    return s


def slide8(prs):
    s = page(prs, "Mô hình cột lái", 2, 8)
    px, py, pw = 0.95, 1.2, 5.1
    picture(s, "cot_lai_3D.png", px, py, pw)
    at = lambda u, v: (px + u * pw, py + v * pw)
    leader(s, *at(0.375, 0.13), 3.55, 1.65, "vô-lăng, góc θ_{1}")
    leader(s, *at(0.438, 0.362), 3.9, 2.4, "thanh xoắn, độ cứng K", color=RED, bold=True)
    leader(s, *at(0.605, 0.49), 4.6, 3.3, "trục lái dưới, góc θ_{2}", w=1.9)
    leader(s, *at(0.41, 0.60), 2.35, 4.75, "động cơ, T_{a}", left=True, color=NAVY, bold=True, w=1.6)
    leader(s, *at(0.70, 0.925), 3.7, 6.2, "mặt đường, T_{r}", left=True, w=2.0)
    text(s, LEFT, 6.55, 5.3, 0.25, "Vỏ cột lái được bỏ đi để thấy thanh xoắn.", size=12, color=GREY)

    x = 6.75
    w = RIGHT - x
    head(s, x, 1.4, w, "Cảm biến đo mô-men trên tay lái")
    label(s, x, 1.76, w, 0.46, "T_{s} = K · (θ_{1} − θ_{2})", size=20, color=NAVY, align=L, math=True)
    bullets(s, x, 2.28, w, 0.6, ["Tay lái càng nặng thì thanh xoắn càng nhiều"])
    line(s, x, 2.72, RIGHT, 2.72, color=PALE, width=0.75)

    head(s, x, 2.84, w, "Cân bằng mô-men trên trục lái dưới")
    label(s, x, 3.2, w, 0.46, "J_{col} · d²θ_{2}/dt² = T_{s} + T_{a} − T_{r} − C_{col} · dθ_{2}/dt − T_{f} · tanh(c · dθ_{2}/dt)",
          size=16, color=NAVY, align=L, math=True)
    parts = [("T_{s} + T_{a}", "tay lái và động cơ cùng xoay trục"), ("T_{r}", "mặt đường đẩy ngược lại"),
             ("C_{col}, T_{f}", "cản nhớt và ma sát khô của cơ cấu")]
    for i, (sym, sub) in enumerate(parts):
        label(s, x, 3.7 + 0.32 * i, 1.15, 0.32, sym, size=16, align=L)
        label(s, x + 1.2, 3.7 + 0.32 * i, w - 1.2, 0.32, sub, size=16, align=L)

    y = 4.86
    line(s, x, y, RIGHT, y, color=NAVY, width=1.25)
    cells = [("K", "143.24", "N·m/rad"), ("J_{col}", "0.11", "kg·m²"), ("C_{col}", "1.35", "N·m·s/rad"), ("T_{f}", "2", "N·m")]
    cw = w / 4
    for i, (sym, value, unit) in enumerate(cells):
        label(s, x + i * cw, y + 0.03, cw, 0.32, sym, size=16, color=NAVY, bold=True, math=True)
        label(s, x + i * cw, y + 0.36, cw, 0.32, value, size=16)
        label(s, x + i * cw, y + 0.64, cw, 0.28, unit, size=13, color=GREY)
    line(s, x, y + 0.97, RIGHT, y + 0.97, color=NAVY, width=1.25)
    bullets(s, x, 5.93, w, 0.9, ["Thông số nhận dạng trên xe thật [2]",
                                 "Tỉ số cản chỉ 0.17, dễ dao động: bản đồ trợ lực cần khâu bù"])
    return s


def slide9(prs):
    s = page(prs, "Mô hình lốp", 2, 9)
    w, gap = 3.72, 0.335
    xs = [LEFT + i * (w + gap) for i in range(3)]
    for x, name in zip(xs, ["1. Lực ngang bị giới hạn", "2. Cánh tay đòn ngắn lại", "3. Mô-men phản lực giảm"]):
        head(s, x, 1.35, w, name)
    for x, title, fn, top, unit in [
            (xs[0], "Lực ngang cầu trước F_{yf} (kN)", lambda a, m: lateral_force(a, m) / 1000, 8, 2),
            (xs[2], "Mô-men phản lực T_{r} (N·m)", reaction_torque, 16, 4)]:
        text(s, x, 1.7, w, 0.28, title, size=14, color=GREY)
        curves(s, x - 0.1, 1.98, w + 0.15, 2.5, fn, top, unit)
        text(s, x, 4.42, w, 0.26, "Góc trượt của bánh trước (độ)", size=12, color=GREY, align=C)

    # contact patch seen from above, travelling to the right
    x = xs[1]
    centre, pivot = x + 1.75, x + 3.35
    text(s, x, 1.7, w, 0.28, "Vết tiếp xúc nhìn từ trên, xe chạy sang phải", size=14, color=GREY)
    for y, name, trail in [(2.62, "trượt ít", 0.95), (4.0, "trượt nhiều", 0.35)]:
        box(s, centre - 1.2, y - 0.2, 2.4, 0.4, fill=SOFT, kind=MSO_SHAPE.OVAL)
        line(s, centre - 1.35, y, pivot, y, color=GREY, width=1, dash=True)
        line(s, centre - trail, y, centre - trail, y - 0.55, color=RED, width=2.5, arrow=True)
        label(s, centre - trail + 0.07, y - 0.62, 0.5, 0.32, "F_{yf}", size=14, color=RED, align=L)
        box(s, centre - 0.045, y - 0.045, 0.09, 0.09, fill=INK, kind=MSO_SHAPE.OVAL)
        box(s, pivot - 0.07, y - 0.07, 0.14, 0.14, fill="FFFFFF", line=INK, lw=1.5, kind=MSO_SHAPE.OVAL)
        box(s, centre - trail, y + 0.27, trail, 0.1, fill=RED)
        box(s, centre, y + 0.27, pivot - centre, 0.1, fill=NAVY)
        label(s, centre - trail - 0.5, y + 0.15, 0.42, 0.32, "t_{p}", size=14, color=RED, align=R)
        label(s, centre, y + 0.37, pivot - centre, 0.28, "e_{c}", size=14, color=NAVY)
        label(s, x + 2.2, y - 0.62, 1.52, 0.3, name, size=14, bold=True, align=R)

    line(s, LEFT, 4.76, RIGHT, 4.76, color=PALE, width=0.75)
    label(s, xs[0], 4.84, w, 0.4, "F_{yf} lớn nhất  =  μ · F_{z}", size=18, color=NAVY, align=L, math=True)
    label(s, xs[1], 4.84, w, 0.4, "cánh tay đòn  =  e_{c} + t_{p}", size=18, color=NAVY, align=L)
    label(s, xs[2], 4.84, w, 0.4, "T_{r}  =  F_{yf} · (e_{c} + t_{p}) / n_{st}", size=18, color=NAVY, align=L)
    bullets(s, xs[0], 5.3, w, 1.2, ["Tính bằng Magic Formula: tăng theo góc trượt rồi bão hòa",
                                    "Đường trơn thì bão hòa sớm hơn, ở mức thấp hơn"])
    bullets(s, xs[1], 5.3, w, 1.2, ["Vệt lốp t_{p} co lại khi lốp trượt, đường càng trơn co càng nhanh",
                                    "Phần cơ khí e_{c} không đổi"])
    bullets(s, xs[2], 5.3, w, 1.2, ["60 km/h, 0.3 g: μ từ 0.8 xuống 0.35 thì T_{r} từ 7.64 xuống 6.59 N·m (−13.7 %)",
                                    "Cùng 0.3 g nên lực ngang bằng nhau, phần giảm này là do cánh tay đòn"], math=True)
    text(s, LEFT, 6.6, RIGHT - LEFT, 0.25,
         "Đường cong vẽ từ PT (2.9), (2.10), (3.2) đến (3.4) với thông số Bảng 3.2 của đề án. n_{st}: tỉ số truyền lái. "
         "Hình giữa không theo tỉ lệ.",
         size=12, color=GREY)
    return s


def turn_arrow(s, cx, cy, r, start, end, color):
    """Circular arc from start to end degrees (counter-clockwise, 0 = right) with an arrow head."""
    pts = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
           for a in [start + (end - start) * i / 24 for i in range(25)]]
    fb = s.shapes.build_freeform(Inches(pts[0][0]), Inches(pts[0][1]))
    fb.add_line_segments([(Inches(a), Inches(b)) for a, b in pts[1:]], close=False)
    shp = fb.convert_to_shape()
    shp.fill.background()
    shp.shadow.inherit = False
    shp.line.color.rgb, shp.line.width = rgb(color), Pt(2)
    etree.SubElement(shp.line._get_or_add_ln(), qn("a:tailEnd")).set("type", "triangle")


def slide10(prs):
    s = page(prs, "Mô hình thân xe", 2, 10)
    px, py, pw = 0.62, 2.15, 6.6
    ph = pw * 600 / 1300
    picture(s, "than_xe_tren.png", px, py, pw).rotation = 180
    cy = py + ph / 2
    scale = pw * (1287 - 12) / 1300 / 4.6            # inches per metre, the drawn body is about 4.6 m long
    mid = px + pw / 2
    cg = mid + 0.25 * scale
    front, rear = cg + 1.1 * scale, cg - 1.58 * scale
    line(s, rear - 0.75, cy, front + 1.3, cy, color=GREY, width=1, dash=True)
    line(s, rear, cy, front, cy, color=INK, width=3)
    for x, tilt in ((rear, 0), (front, -18)):
        wheel = box(s, x - 0.45, cy - 0.15, 0.9, 0.3, fill="3A414C", kind=MSO_SHAPE.ROUNDED_RECTANGLE)
        wheel.rotation = tilt
    t = math.radians(18)
    # steering angle
    line(s, front, cy, front + 1.35 * math.cos(t), cy - 1.35 * math.sin(t), color=GREY, width=1, dash=True)
    label(s, front + 0.98, cy - 0.36, 0.4, 0.34, "δ_{f}", size=16)
    # lateral forces
    line(s, front, cy, front - 1.15 * math.sin(t), cy - 1.15 * math.cos(t), color=RED, width=2.5, arrow=True)
    label(s, front - 0.3, cy - 1.36, 0.6, 0.36, "F_{yf}", size=18, color=RED, bold=True, align=L)
    line(s, rear, cy, rear, cy - 1.15, color=RED, width=2.5, arrow=True)
    label(s, rear + 0.08, cy - 1.32, 0.6, 0.36, "F_{yr}", size=18, color=RED, bold=True, align=L)
    # speed, sideslip and yaw at the centre of gravity
    b = math.radians(14)
    line(s, cg, cy, cg + 1.15 * math.cos(b), cy - 1.15 * math.sin(b), color=NAVY, width=2.5, arrow=True)
    label(s, cg + 0.98, cy - 0.66, 0.4, 0.34, "v", size=18, color=NAVY, bold=True, align=L, math=True)
    label(s, cg + 0.62, cy - 0.01, 0.3, 0.3, "β", size=16, color=NAVY, math=True)
    turn_arrow(s, cg, cy, 0.5, 45, 155, NAVY)
    label(s, cg - 0.2, cy - 0.88, 0.4, 0.36, "γ", size=18, color=NAVY, bold=True, math=True)
    box(s, cg - 0.08, cy - 0.08, 0.16, 0.16, fill="FFFFFF", line=INK, lw=2, kind=MSO_SHAPE.OVAL)
    # distances to the axles
    yd = py + ph + 0.22
    for x in (rear, cg, front):
        line(s, x, cy + 0.2, x, yd + 0.08, color=GREY, width=0.75)
    for x1, x2, sym in ((cg, rear, "l_{r}"), (cg, front, "l_{f}")):
        line(s, (x1 + x2) / 2, yd, x1, yd, color=GREY, width=1, arrow=True)
        line(s, (x1 + x2) / 2, yd, x2, yd, color=GREY, width=1, arrow=True)
        label(s, (x1 + x2) / 2 - 0.3, yd + 0.03, 0.6, 0.34, sym, size=16)
    text(s, LEFT, 1.4, 6.3, 0.6, "Mô hình xe đạp: gộp hai bánh mỗi cầu thành một bánh ở giữa xe", size=16)
    text(s, LEFT, 6.1, 6.4, 0.5, ["β: góc trượt hông;  γ: tốc độ quay quanh trục đứng;  δ_{f}: góc bẻ bánh trước.",
                                  "Hình minh họa, các góc được phóng to, xe chạy sang phải."], size=12, color=GREY, spacing=1.0,
         math=True)

    x = 7.75
    w = RIGHT - x
    head(s, x, 1.4, w, "Lực ngang làm xe dịch ngang và quay")
    label(s, x, 1.76, w, 0.42, "m · a_{y} = F_{yf} + F_{yr}", size=18, color=NAVY, align=L, math=True)
    label(s, x, 2.16, w, 0.42, "I_{z} · dγ/dt = l_{f} · F_{yf} − l_{r} · F_{yr}", size=18, color=NAVY, align=L, math=True)
    bullets(s, x, 2.66, w, 0.6, ["a_{y}: gia tốc ngang, dùng để tra mô-men lái mục tiêu"])
    line(s, x, 3.3, RIGHT, 3.3, color=PALE, width=0.75)
    head(s, x, 3.42, w, "Chuyển động của xe quay lại lốp")
    label(s, x, 3.78, w, 0.42, "α_{f} = δ_{f} − β − l_{f} · γ / v", size=18, color=NAVY, align=L, math=True)
    bullets(s, x, 4.26, w, 0.6, ["α_{f}: góc trượt bánh trước, quyết định lực ngang, nên ba cụm nối thành vòng kín"])
    line(s, x, 5.0, RIGHT, 5.0, color=PALE, width=0.75)
    head(s, x, 5.12, w, "Phạm vi dùng được")
    bullets(s, x, 5.5, w, 1.3, ["Vận tốc dọc không đổi, góc nhỏ (không quá 10°)",
                                "Bỏ qua thân xe nghiêng và chuyển tải",
                                "Không xét phanh gấp hay xe sắp mất ổn định"])
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, NAME, NAME + ".pptx")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in enumerate((slide7, slide8, slide9, slide10), FIRST):
        make(prs).notes_slide.notes_text_frame.text = NOTES[number][1]
    prs.save(out)
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("# 01 Mô hình hệ thống: lời nói (script thuyết trình)\n\n"
                f"File slide: `{NAME}.pptx` (slide 7-10). Lời nói cũng nằm trong Notes của từng slide. "
                "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.\n")
        for number, (title, talk) in NOTES.items():
            f.write(f'\n## Slide {number}. {title}\n\n"{talk}"\n')
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
