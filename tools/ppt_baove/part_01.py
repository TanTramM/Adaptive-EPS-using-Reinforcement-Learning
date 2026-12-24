# Build part 01 (plant model: slides 7-10) of the defence deck. Usage: python part_01.py [out.pptx]
# Same layout as part_00.py; order follows FLOW_BaoVe.md. Notes and 01_MoHinh_loinoi.md come from NOTES below.
import math
import os
import sys

from lxml import etree
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from build_v3 import DRAFT, GREY, INK, L, NAVY, PALE, R, TALK, box, line, rgb, text
from part_00 import ASSETS, LEFT, RED, RIGHT, block, bullets, head, label, page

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
        "Cụm thứ nhất là cột lái. Giữa vô-lăng và trục lái dưới có một thanh xoắn, là lò xo K trên hình. Tay người lái càng "
        "nặng thì thanh này xoắn càng nhiều, nên cảm biến đo độ xoắn là biết mô-men trên tay lái. Trục lái dưới chịu "
        "bốn thứ: mô-men từ tay lái và từ động cơ đẩy đi, mô-men phản lực mặt đường cùng ma sát cản lại. Thông số lấy "
        "từ một công trình đã nhận dạng trên xe thật. Điều cần nhớ ở đây là cột lái rất dễ dao động, vì "
        "vậy bản đồ trợ lực luôn phải đi kèm một khâu bù."),
    9: ("Mô hình lốp",
        "Cụm thứ hai là lốp, nơi duy nhất hệ số bám đi vào mô hình. Thứ nhất, bánh xe trượt càng nhiều thì lực "
        "ngang càng tăng, nhưng tới một mức thì bão hòa, và đường trơn thì mức đó thấp hơn hẳn. Thứ hai, lực ngang "
        "không đặt đúng tâm vết tiếp xúc mà lệch về sau một đoạn gọi là vệt lốp. So hình b với hình c, lốp trượt nhiều thì "
        "đoạn này ngắn lại. "
        "Lực ngang nhân với cánh tay đòn cho mô-men phản lực. Vì cả hai cùng giảm "
        "nên đường trơn làm mô-men phản lực giảm mạnh. Ví dụ xe giữ cùng một khúc cua ở 60 km/h, "
        "tức lực ngang không đổi, thì chỉ riêng cánh tay đòn ngắn lại đã làm mô-men phản lực giảm khoảng 14 %."),
    10: ("Mô hình thân xe",
         "Cụm thứ ba là thân xe. Em dùng mô hình xe đạp, tức là gộp hai bánh mỗi cầu thành một bánh ở giữa. Lực ngang ở "
         "hai cầu làm xe dịch ngang và quay quanh trục đứng. Chuyển động này lại làm thay đổi góc trượt của lốp, nên ba "
         "cụm nối thành một vòng kín. Gia tốc ngang tính được ở đây chính là đại lượng dùng để tra mô-men lái mục tiêu. "
         "Mô hình chỉ dùng cho chạy bình thường, không dùng khi xe gần mất ổn định hay phanh gấp. "
         "Có mô hình rồi, em xin sang phần bộ điều khiển."),
}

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
    thesis_figure(s, "ch2", "Hinh_2_2_Column.png", 1.05, 1.35, 4.1, crop_top=0.095)
    text(s, LEFT, 6.38, 5.3, 0.45, ["Hình 2.1 của đề án. K: thanh xoắn;  T_{a}: động cơ;  T_{r}: mặt đường;", "T_{f}: ma sát khô;  x_{r}: dịch chuyển thanh răng."],
         size=12, color=GREY, spacing=1.0, math=True)

    x = 6.6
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
    h = thesis_figure(s, "ch2", "Hinh_2_3_Vet_lop.png", LEFT - 0.05, 1.35, 6.7)
    text(s, LEFT, 1.35 + h + 0.03, 6.6, 0.25, "Hình 2.3 của đề án: vệt lốp theo mô hình lông bàn chải, không theo tỉ lệ.",
         size=12, color=GREY)
    y = 5.42
    line(s, LEFT, y - 0.05, 7.35, y - 0.05, color=PALE, width=0.75)
    head(s, LEFT, y + 0.03, 6.6, "Ví dụ: 60 km/h, giữ cua 0.3 g")
    full = 3.9
    for top, mu, value in [(y + 0.45, "μ = 0.8", 7.64), (y + 0.85, "μ = 0.35", 6.59)]:
        dry = value > 7
        label(s, LEFT, top, 1.0, 0.33, mu, size=16, align=L, math=True)
        box(s, LEFT + 1.05, top, full * value / 7.64, 0.33, fill=NAVY if dry else RED)
        label(s, LEFT + 1.13, top, 2.6, 0.33, "T_{r} = %.2f N·m" % value, size=16, color="FFFFFF", align=L)
    label(s, LEFT + 1.05 + full + 0.12, y + 0.85, 1.1, 0.33, "−13.7 %", size=16, color=RED, bold=True, align=L)

    x = 7.85
    w = RIGHT - x
    head(s, x, 1.4, w, "1. Lực ngang bị giới hạn")
    label(s, x, 1.76, w, 0.42, "F_{yf} lớn nhất  =  μ · F_{z}", size=18, color=NAVY, align=L, math=True)
    bullets(s, x, 2.22, w, 0.8, ["Tính bằng Magic Formula: tăng theo góc trượt α rồi bão hòa, đường trơn thì bão hòa sớm hơn"], math=True)
    line(s, x, 2.96, RIGHT, 2.96, color=PALE, width=0.75)
    head(s, x, 3.08, w, "2. Cánh tay đòn ngắn lại")
    label(s, x, 3.44, w, 0.42, "cánh tay đòn  =  e_{c} + t_{p}", size=18, color=NAVY, align=L)
    bullets(s, x, 3.9, w, 1.0, ["Vệt lốp t_{p} co lại khi lốp trượt, đường càng trơn co càng nhanh", "Phần cơ khí e_{c} không đổi"])
    line(s, x, 4.95, RIGHT, 4.95, color=PALE, width=0.75)
    head(s, x, 5.07, w, "3. Mô-men phản lực giảm theo")
    label(s, x, 5.43, w, 0.42, "T_{r}  =  F_{yf} · (e_{c} + t_{p}) / n_{st}", size=18, color=NAVY, align=L)
    bullets(s, x, 5.92, w, 0.9, ["Ở ví dụ bên, cùng 0.3 g nên lực ngang bằng nhau, phần giảm là do cánh tay đòn"])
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
