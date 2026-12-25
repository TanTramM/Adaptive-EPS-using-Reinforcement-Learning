# Part 01 of the defence deck: plant model. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
import math
import os

from lxml import etree
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from common import C, DRAFT, GREY, INK, L, NAVY, PALE, R, TALK, box, line, rgb, text
from part_00 import ASSETS, LEFT, RED, RIGHT, block, bullets, head, label, page


NOTES = [
    ("Mô hình đối tượng",
     "Để so các bộ điều khiển, em cần một chiếc xe mô phỏng. Mô hình gồm ba cụm nối thành vòng: cột lái, lốp và "
     "thân xe. Người lái xoay vô-lăng thì cột lái quay, bánh trước bẻ góc, lốp sinh lực ngang và xe vào cua. "
     "Đường màu đỏ là đường mà mặt đường tác động lên tay người lái: hệ số bám chỉ đi vào lốp, làm mô-men "
     "phản lực thay đổi, rồi truyền ngược lên cột lái. Bộ điều khiển không đo được hệ số bám, nó chỉ biết mô-men "
     "trên cột lái, vận tốc và gia tốc ngang. Sau đây em xin đi vào từng cụm."),
    ("Mô hình cột lái",
     "Cụm thứ nhất là cột lái. Giữa vô-lăng và trục lái dưới có một thanh xoắn, là lò xo K trên hình. Tay người lái càng "
     "nặng thì thanh này xoắn càng nhiều, nên cảm biến đo độ xoắn là biết mô-men trên tay lái. Trục lái dưới chịu "
     "bốn thứ: mô-men từ tay lái và từ động cơ đẩy đi, mô-men phản lực mặt đường cùng ma sát cản lại. Thông số lấy "
     "từ một công trình đã nhận dạng trên xe thật. Điều cần nhớ ở đây là cột lái rất dễ dao động, vì "
     "vậy bản đồ trợ lực luôn phải đi kèm một khâu bù."),
    ("Mô hình lốp",
     "Cụm thứ hai là lốp, nơi duy nhất hệ số bám đi vào mô hình. Thứ nhất, bánh xe trượt càng nhiều thì lực "
     "ngang càng tăng, nhưng tới một mức thì bão hòa, và đường trơn thì mức đó thấp hơn hẳn. Thứ hai, lực ngang "
     "không đặt đúng tâm vết tiếp xúc mà lệch về sau một đoạn gọi là vệt lốp. So hình b với hình c, lốp trượt nhiều thì "
     "đoạn này ngắn lại. "
     "Lực ngang nhân với cánh tay đòn cho mô-men phản lực. Vì cả hai cùng giảm "
     "nên đường trơn làm mô-men phản lực giảm mạnh. Ví dụ xe giữ cùng một khúc cua ở 60 km/h, "
     "tức lực ngang không đổi, thì chỉ riêng cánh tay đòn ngắn lại đã làm mô-men phản lực giảm khoảng 14 %."),
    ("Mô hình thân xe",
     "Cụm thứ ba là thân xe. Em dùng mô hình xe đạp, tức là gộp hai bánh mỗi cầu thành một bánh ở giữa. Lực ngang ở "
     "hai cầu làm xe dịch ngang và quay quanh trục đứng. Khi xe dịch ngang và quay thì góc trượt ở mỗi bánh cũng đổi theo, "
     "nên lực ngang của lốp phải tính lại liên tục. Gia tốc ngang tính được ở đây chính là đại lượng dùng để tra mô-men lái mục tiêu. "
     "Mô hình chỉ dùng cho chạy bình thường, không dùng khi xe gần mất ổn định hay phanh gấp. "
     "Mô hình thân xe là cụm cuối, em xin nói nhanh phần nằm giữa bộ điều khiển và chiếc xe."),
    ("Động cơ, cảm biến và giới hạn trợ lực",
     "Giữa bộ điều khiển và xe còn ba khâu, dùng chung cho cả ba bộ. Thứ nhất, lệnh trợ lực bị chặn ở một giới hạn theo vận tốc. "
     "Giới hạn này tính từ nhu cầu giữ cua lớn nhất trên đường khô cộng phần ma sát, khoảng 5.7 đến 9.8 N·m, nên là giới hạn của "
     "mô hình chứ không phải của một động cơ cụ thể. Thứ hai, động cơ đáp ứng trễ một chút, hằng số thời gian khoảng 1.6 ms. "
     "Thứ ba, cảm biến có nhiễu, có bước nhảy và cập nhật theo chu kỳ: mô-men mỗi 1 ms, vận tốc và gia tốc ngang mỗi 10 ms. "
     "Bộ điều khiển chỉ thấy tín hiệu đo này, còn khi chấm điểm thì em dùng tín hiệu thật. Giới hạn trợ lực sẽ gặp lại ở "
     "phần đánh giá. Có đủ mô hình rồi, em xin sang phần bộ điều khiển."),
]

def picture(s, name, x, y, w):
    return s.shapes.add_picture(os.path.join(ASSETS, name), Inches(x), Inches(y), width=Inches(w))


def thesis_figure(s, folder, name, x, y, w, crop_top=0.0):
    """Figure of the thesis, optionally without its top part; returns the height in inches."""
    pic = s.shapes.add_picture(os.path.join(DRAFT, folder, name), Inches(x), Inches(y))
    h = w * pic.height * (1 - crop_top) / pic.width
    pic.crop_top = crop_top
    pic.width, pic.height = Inches(w), Inches(h)
    return h


# ---------------------------------------------------------------- slides
def plant(prs):
    s = page(prs, "Mô hình đối tượng", 2)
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
             ["Lực ngang của lốp làm xe dịch ngang và quay",
              "Cho gia tốc ngang a_{y} để tra mô-men mục tiêu"])]):
        x = LEFT + i * (w + 0.335)
        head(s, x, 4.48, w, name)
        bullets(s, x, 4.86, w, 1.5, items)
    text(s, LEFT, 6.48, RIGHT - LEFT, 0.3,
         "Bộ điều khiển chỉ nhận T_{s}, v và a_{y} qua cảm biến có nhiễu, không đo μ. Góc vô-lăng được cho trước, "
         "không mô hình hóa người lái.", size=14, color=GREY, math=True)
    return s


def formulas(s, x, y, groups, right=RIGHT):
    """groups: (label, [equations]) with the equations at 18 pt; returns the y below the last one."""
    for name, eqs in groups:
        text(s, x, y, right - x, 0.3, name, size=16, color=GREY, math=True)
        y += 0.32
        for eq in eqs:
            label(s, x, y, right - x, 0.42, eq, size=18, color=NAVY, align=L, math=True)
            y += 0.42
        y += 0.14
    return y


def symbols(s, x, y, rows, col=1.25, pitch=0.36, rule=True):
    """Thin rule (optional), then one line per symbol: symbol, meaning."""
    if rule:
        line(s, x, y, RIGHT, y, color=PALE, width=0.75)
        y += 0.1
    for sym, meaning in rows:
        label(s, x, y, col, pitch, sym, size=16, color=NAVY, align=L, math=True)
        label(s, x + col, y, RIGHT - x - col, pitch, meaning, size=16, align=L, math=True)
        y += pitch
    assert y < 6.85, y


def column(prs):
    s = page(prs, "Mô hình cột lái", 2)
    thesis_figure(s, "ch2", "Hinh_2_2_Column.png", 0.95, 1.35, 4.25, crop_top=0.095)
    text(s, LEFT, 6.55, 4.65, 0.25, "Hình 2.1 của đề án", size=12, color=GREY, align=C)
    x = 6.2
    y = formulas(s, x, 1.45, [
        ("Mô-men thanh xoắn", ["T_{s} = K · (θ_{1} − θ_{2})"]),
        ("Cân bằng mô-men trên trục lái dưới",
         ["J_{col} · d²θ_{2}/dt² = T_{s} + T_{a} − T_{r} − C_{col} · dθ_{2}/dt − T_{f} · tanh(c · dθ_{2}/dt)"])])
    symbols(s, x, y + 0.1, [("θ_{1}, θ_{2}", "góc vô-lăng, góc trục lái dưới"),
                            ("K", "độ cứng thanh xoắn"),
                            ("T_{a}", "mô-men trợ lực của động cơ"),
                            ("T_{r}", "mô-men phản lực mặt đường"),
                            ("J_{col}, C_{col}", "quán tính, hệ số cản của cột lái"),
                            ("T_{f}", "mô-men ma sát khô"),
                            ("c", "hệ số làm trơn của hàm tanh")])
    return s


def tyre(prs):
    s = page(prs, "Mô hình lốp", 2)
    h = thesis_figure(s, "ch2", "Hinh_2_3_Vet_lop.png", LEFT - 0.05, 1.95, 5.85)
    text(s, LEFT, 2.0 + h, 5.75, 0.25, "Hình 2.3 của đề án, không theo tỉ lệ", size=12, color=GREY, align=C)
    x = 6.9
    y = formulas(s, x, 1.35, [
        ("Lực ngang (Magic Formula)", ["F_{y} = D · sin{C · arctan[B · α − E · (B · α − arctan(B · α))]}",
                                       "D = μ · F_{z},   B = C_{α} / (C · D)"]),
        ("Vệt lốp", ["t_{p} = max(0, t_{0} − t_{0} · C_{α} · |tan α| / (3 · μ · F_{z}))"]),
        ("Mô-men phản lực về trục lái", ["T_{r} = F_{yf} · (e_{c} + t_{p}) / n_{st}"])])
    symbols(s, x, y, [("α, C_{α}", "góc trượt, độ cứng góc trượt"),
                      ("μ, F_{z}", "hệ số bám, tải thẳng đứng"),
                      ("D, B", "đỉnh lực ngang, hệ số độ cứng"),
                      ("C, E", "hệ số hình dạng, hệ số độ cong"),
                      ("t_{0}, e_{c}", "vệt lốp khi chưa trượt, cánh tay đòn cơ khí"),
                      ("F_{yf}, n_{st}", "lực ngang cầu trước, tỉ số truyền lái")], pitch=0.34)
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


def body(prs):
    s = page(prs, "Mô hình thân xe", 2)
    px, py, pw = 0.62, 1.95, 6.6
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
    text(s, LEFT, 6.1, 6.4, 0.25, "Hình minh họa, các góc được phóng to", size=12, color=GREY, align=C)

    x = 7.6
    y = formulas(s, x, 1.35, [
        ("Chuyển động ngang và chuyển động quay", ["m · a_{y} = F_{yf} + F_{yr},   a_{y} = v · (dβ/dt + γ)",
                                                   "I_{z} · dγ/dt = l_{f} · F_{yf} − l_{r} · F_{yr}"]),
        ("Góc trượt của bánh trước và bánh sau", ["α_{f} = δ_{f} − β − l_{f} · γ / v", "α_{r} = −β + l_{r} · γ / v"])])
    symbols(s, x, y, [("m, I_{z}", "khối lượng, mô-men quán tính của xe"),
                      ("v, a_{y}", "vận tốc xe, gia tốc ngang"),
                      ("β, γ", "góc trượt hông, tốc độ quay của xe"),
                      ("F_{yf}, F_{yr}", "lực ngang cầu trước, cầu sau"),
                      ("l_{f}, l_{r}", "khoảng cách từ trọng tâm tới hai cầu"),
                      ("δ_{f}", "góc bẻ bánh trước")], col=1.1)
    return s


def actuator_sensor(prs):
    s = page(prs, "Động cơ, cảm biến và giới hạn trợ lực", 2)
    y, h, mid = 1.45, 0.78, 1.84
    # signal chain from the command back to the controller
    label(s, LEFT, mid - 0.2, 0.85, 0.4, "T_{a,cmd}", size=16, align=L)
    for x, w, name in ((2.2, 1.9, "Giới hạn trợ lực"), (5.1, 1.5, "Động cơ"), (7.45, 1.7, ["Cột lái, lốp,", "thân xe"]),
                       (10.45, 1.2, "Cảm biến")):
        block(s, x, y, w, h, name, size=16)
    for x1, x2, sym in ((1.6, 2.2, ""), (4.1, 5.1, "T_{a,lim}"), (6.6, 7.45, "T_{a}"), (9.15, 10.45, "T_{s}, v, a_{y}"),
                        (11.65, 12.1, "")):
        line(s, x1, mid, x2, mid, arrow=True)
        label(s, x1, mid - 0.42, x2 - x1 - 0.05, 0.38, sym, size=16, math=True)
    label(s, 12.13, mid - 0.2, 0.45, 0.4, "y_{m}", size=16, align=L)
    text(s, LEFT, 2.4, RIGHT - LEFT, 0.3, "T_{a,cmd}: lệnh của bộ điều khiển;  y_{m}: tín hiệu đo đưa về bộ điều khiển",
         size=14, color=GREY)
    line(s, LEFT, 2.85, RIGHT, 2.85, color=PALE, width=0.75)
    formulas(s, LEFT, 3.0, [
        ("Giới hạn trợ lực (3.14), (3.17)", ["|T_{a,lim}| ≤ T_{a,max}(v)",
                                             "T_{a,max}(v) = max[T_{r}(v, a_{y}, μ = 0.8) − T_{ref}(v, a_{y})] + T_{f}"]),
        ("Động cơ trợ lực (3.9)", ["τ_{m} · dT_{a}/dt + T_{a} = T_{a,lim}"]),
        ("Cảm biến (3.10)", ["y_{m} = Δ · round[(x + n) / Δ],  giữ nguyên trong mỗi chu kỳ T_{u}"])], right=7.2)
    symbols(s, 7.45, 3.0, [("T_{a,max}(v)", "trợ lực lớn nhất ở vận tốc v"),
                           ("T_{r} − T_{ref}", "nhu cầu trợ lực khi giữ cua"),
                           ("T_{f}", "phần dự phòng cho ma sát khô"),
                           ("τ_{m}", "hằng số thời gian của động cơ"),
                           ("x, n", "tín hiệu thật (T_{s}, v hoặc a_{y}), nhiễu"),
                           ("Δ, T_{u}", "bước lượng tử, chu kỳ cập nhật")], col=1.45, rule=False)
    return s


SLIDES = (plant, column, tyre, body, actuator_sensor)
