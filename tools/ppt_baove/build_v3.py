# Build the defence deck (version 3, theme 03), one file per part. Usage: python build_v3.py <part> [out.pptx]
import copy
import os
import re
import sys

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DRAFT = os.path.join(ROOT, "Documents", "Thesis", "viet", "draft")
TALK = os.path.join(ROOT, "Documents", "Thesis", "viet", "thuyet_trinh")
PLAN = os.path.join(TALK, "KeHoach_ThuyetTrinh_BaoVe.md")

NAVY, GOLD, INK, GREY, PALE = "0B2545", "F2A900", "222222", "6B7280", "C9CED6"
MAP, PID, MAPPID = "0072BD", "D95319", "77AC30"
FONT = "Calibri"
L, C, R = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
SECTIONS = ["Vấn đề", "Đề xuất", "Mô hình", "Bộ điều khiển", "Hiệu chỉnh", "Đánh giá",
            "Chạy thêm", "Kết luận"]

NS_M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS_A14 = "http://schemas.microsoft.com/office/drawing/2010/main"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"

rgb = RGBColor.from_string


def read_notes():
    """Speaker notes come from the plan file, so there is only one source."""
    text = open(PLAN, encoding="utf-8").read()
    notes = {}
    for block in re.split(r"\n#### Slide ", text)[1:]:
        number = int(re.match(r"\d+", block).group())
        found = re.search(r'\*\*Lời nói:\*\* "(.*?)"\s*(?:\n|$)', block, re.S)
        if found:
            notes[number] = found.group(1)
    return notes


# ---------------------------------------------------------------- basic shapes
def no_style(shape):
    style = shape._element.find(qn("p:style"))
    if style is not None:
        shape._element.remove(style)


def box(s, x, y, w, h, fill=None, line=None, lw=1.0, kind=MSO_SHAPE.RECTANGLE):
    shp = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(lw)
    else:
        shp.line.fill.background()
    no_style(shp)
    return shp


def line(s, x1, y1, x2, y2, color=INK, width=1.25, arrow=False, dash=False):
    con = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                 Inches(x2), Inches(y2))
    con.line.color.rgb = rgb(color)
    con.line.width = Pt(width)
    no_style(con)
    ln = con.line._get_or_add_ln()
    if dash:
        etree.SubElement(ln, qn("a:prstDash")).set("val", "dash")
    if arrow:
        end = etree.SubElement(ln, qn("a:tailEnd"))
        end.set("type", "triangle")
        end.set("w", "med")
        end.set("len", "med")
    return con


def style_run(run, size, color, bold=False, italic=False):
    f = run.font
    f.size, f.bold, f.italic = Pt(size), bold, italic
    f.color.rgb = rgb(color)
    rpr = run._r.get_or_add_rPr()
    rpr.set("lang", "vi-VN")
    for tag in ("a:latin", "a:ea", "a:cs", "a:sym"):
        etree.SubElement(rpr, qn(tag)).set("typeface", FONT)


def text(s, x, y, w, h, lines, size=18, color=INK, bold=False, italic=False, align=L,
         anchor=MSO_ANCHOR.TOP, spacing=1.1):
    """lines: str, or list of paragraphs; a paragraph is str or [(text, color, bold), ...]."""
    shp = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, para in enumerate(lines if isinstance(lines, list) else [lines]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment, p.line_spacing = align, spacing
        for seg in (para if isinstance(para, list) else [(para, color, bold)]):
            # "T_{r}" is written as a real subscript run: Unicode subscript letters are
            # missing from Calibri, so they would fall back to another font.
            for k, piece in enumerate(re.split(r"_\{(.*?)\}", seg[0])):
                if not piece:
                    continue
                run = p.add_run()
                run.text = piece
                style_run(run, size, seg[1], seg[2], italic)
                if k % 2:
                    run._r.get_or_add_rPr().set("baseline", "-25000")
    return shp


# ---------------------------------------------------------------- equations
def mrun(t, upright=False):
    return ("run", t, upright)


def msub(base, sub, upright_sub=False):
    return ("sub", base, sub, upright_sub)


def mfrac(num, den):
    return ("frac", num, den)


def build_math(parent, items, size, color):
    def run(el, t, upright):
        r = etree.SubElement(el, "{%s}r" % NS_M)
        if upright:
            rpr = etree.SubElement(r, "{%s}rPr" % NS_M)
            etree.SubElement(rpr, "{%s}sty" % NS_M).set("{%s}val" % NS_M, "p")
        a = etree.SubElement(r, qn("a:rPr"))
        a.set("lang", "en-US")
        a.set("sz", str(int(size * 100)))
        a.set("i", "0" if upright else "1")
        fill = etree.SubElement(a, qn("a:solidFill"))
        etree.SubElement(fill, qn("a:srgbClr")).set("val", color)
        etree.SubElement(a, qn("a:latin")).set("typeface", "Cambria Math")
        etree.SubElement(r, "{%s}t" % NS_M).text = t

    for it in items:
        if it[0] == "run":
            run(parent, it[1], it[2])
        elif it[0] == "frac":
            node = etree.SubElement(parent, "{%s}f" % NS_M)
            build_math(etree.SubElement(node, "{%s}num" % NS_M), it[1], size, color)
            build_math(etree.SubElement(node, "{%s}den" % NS_M), it[2], size, color)
        else:
            node = etree.SubElement(parent, "{%s}sSub" % NS_M)
            run(etree.SubElement(node, "{%s}e" % NS_M), it[1], False)
            run(etree.SubElement(node, "{%s}sub" % NS_M), it[2], it[3])


def _math_text(items):
    """Flatten math items to text where subscripts are written T_{r} (see text())."""
    out = ""
    for it in items:
        if it[0] == "run":
            out += f" {it[1]} " if it[1] in ("=", "+", "−", "≤") else it[1]
        elif it[0] == "frac":
            num, den = _math_text(it[1]), _math_text(it[2])
            num = f"({num})" if len(it[1]) > 1 else num
            den = f"({den})" if len(it[2]) > 1 else den
            out += f"{num} / {den}"
        else:
            out += f"{it[1]}_{{{it[2]}}}"
    return out


def equation(s, x, y, w, h, items, plain, size=24, color=INK, align="centerGroup"):
    """Formula as normal text with real subscript runs (Tan, 18/12: the native equation showed
    up as T_r with underscores in his PowerPoint, so formulas are plain text with baseline
    subscripts, identical everywhere). `plain` is kept for old callers and not used."""
    return text(s, x, y, w, h, _math_text(items), size=size, color=color,
                align=C if align == "centerGroup" else L, anchor=MSO_ANCHOR.MIDDLE)


# ---------------------------------------------------------------- page parts
def new_slide(prs, bg="FFFFFF"):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(bg)
    return s


def header(s, title, section, number):
    text(s, 0.7, 0.42, 11.9, 0.62, title, size=32, color=NAVY, bold=True)
    box(s, 0.7, 1.14, 0.9, 0.06, fill=GOLD)
    # where we are in the talk, drawn as a road with one stop per part
    x0, step, y = 1.0, 1.5, 6.93
    line(s, x0, y, x0 + step * section, y, color=NAVY, width=1.5)
    line(s, x0 + step * section, y, x0 + step * 7, y, color=PALE, width=1.5, dash=True)
    for i, name in enumerate(SECTIONS):
        cx = x0 + step * i
        if i == section:
            box(s, cx - 0.09, y - 0.09, 0.18, 0.18, fill=GOLD, kind=MSO_SHAPE.OVAL)
        else:
            box(s, cx - 0.055, y - 0.055, 0.11, 0.11, fill=NAVY if i < section else "FFFFFF",
                line=NAVY if i < section else PALE, kind=MSO_SHAPE.OVAL)
        text(s, cx - 0.72, y + 0.14, 1.44, 0.22, name, size=11,
             color=NAVY if i == section else GREY, bold=i == section, align=C)
    text(s, 12.35, 7.05, 0.6, 0.25, str(number), size=12, color=GREY, align=R)


def block(s, x, y, w, h, label, color=INK, size=17):
    box(s, x, y, w, h, fill="FFFFFF", line=color, lw=1.75)
    text(s, x, y, w, h, label, size=size, color=color, align=C, anchor=MSO_ANCHOR.MIDDLE,
         spacing=1.0)


def summing(s, cx, cy, r=0.2):
    box(s, cx - r, cy - r, 2 * r, 2 * r, fill="FFFFFF", line=INK, lw=1.5, kind=MSO_SHAPE.OVAL)


# ---------------------------------------------------------------- slides
def slide01(prs):
    s = new_slide(prs, NAVY)
    box(s, 0.8, 1.7, 0.09, 2.4, fill=GOLD)
    text(s, 1.2, 1.7, 11.6, 2.4,
         ["Bù trợ lực cho hệ thống trợ lực điện cột lái (C\u2011EPS)",
          "trong điều kiện mặt đường thay đổi"],
         size=34, color="FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 1.2, 4.85, 10, 1.0,
         ["Học viên: Trầm Minh Tân", "Giảng viên hướng dẫn: TS. Phùng Thanh Huy"],
         size=19, color="D6E0F0", spacing=1.3)
    text(s, 1.2, 6.45, 11, 0.4,
         "Luận văn Thạc sĩ Kỹ thuật Cơ điện tử  ·  Trường Đại học Bách khoa, ĐHQG-HCM  ·  12/2026",
         size=14, color="9DB4D6")
    return s


def slide02(prs):
    # Part 00 condensed to 3 slides (Tan, 18/12): photo, map and the over-assist chain on one slide.
    s = new_slide(prs)
    header(s, "Trợ lực thừa khi mặt đường trơn", 0, 2)
    photo = os.path.join(DRAFT, "ch1", "Hinh_1_1_EPAS_column.jpg")
    s.shapes.add_picture(photo, Inches(0.7), Inches(1.55), width=Inches(5.0))
    text(s, 0.7, 5.35, 5.0, 0.22, "Ảnh: Samf4u, Wikimedia Commons, CC BY-SA 4.0; chú thích thêm.",
         size=10, color=GREY)

    x0 = 6.3
    text(s, x0, 1.45, 6.3, 0.4, "Bộ điều khiển trên xe hiện nay", size=18, color=NAVY, bold=True)
    equation(s, x0, 1.95, 0.7, 0.45, [msub("T", "s")], "T_s", size=20)
    text(s, x0, 2.5, 0.7, 0.45, "v", size=20, italic=True, align=C, anchor=MSO_ANCHOR.MIDDLE)
    line(s, x0 + 0.7, 2.18, x0 + 1.35, 2.18, arrow=True)
    line(s, x0 + 0.7, 2.72, x0 + 1.35, 2.72, arrow=True)
    box(s, x0 + 1.35, 1.9, 3.2, 1.1, fill="FFFFFF", line=INK, lw=1.5)
    text(s, x0 + 1.35, 1.9, 3.2, 1.1, [[("Bản đồ trợ lực", NAVY, True)], "chỉnh sẵn trên đường khô"],
         size=16, align=C, anchor=MSO_ANCHOR.MIDDLE, spacing=1.15)
    line(s, x0 + 4.55, 2.45, x0 + 5.25, 2.45, arrow=True)
    equation(s, x0 + 5.25, 2.2, 0.7, 0.5, [msub("T", "a")], "T_a", size=20)
    box(s, x0, 3.25, 0.07, 0.4, fill=GOLD)
    text(s, x0 + 0.2, 3.25, 6.0, 0.4, "Không biết mặt đường khô hay trơn", size=18, color=NAVY,
         bold=True, anchor=MSO_ANCHOR.MIDDLE)

    line(s, x0, 3.95, 12.65, 3.95, color=PALE, width=1)
    text(s, x0, 4.1, 6.3, 0.9,
         [[("Đường trơn: μ giảm  →  T_{r} giảm  →  bản đồ chỉ bù một phần", INK, False)],
          [("→  T_{s} giảm: vô-lăng nhẹ đi (trợ lực thừa)", "A6192E", True)]],
         size=17, spacing=1.3)
    text(s, x0, 5.25, 2.6, 0.5, "Cân bằng tĩnh của cột lái", size=15, color=GREY,
         anchor=MSO_ANCHOR.MIDDLE)
    equation(s, x0 + 2.6, 5.15, 3.4, 0.7,
             [msub("T", "s"), mrun("=", True), msub("T", "r"), mrun("−", True), msub("T", "a")],
             "T_s = T_r − T_a", size=26, color=NAVY)
    return s


def slide03(prs):
    s = new_slide(prs)
    header(s, "Đề xuất MapPID: giữ bản đồ, thêm nhánh PID", 1, 3)
    # upper branch: the car's own map (kept)
    y1, y2 = 2.25, 4.55
    equation(s, 0.6, y1 - 0.28, 1.1, 0.55,
             [msub("T", "s"), mrun(", ", True), mrun("v")], "T_s, v", size=22)
    line(s, 1.75, y1, 2.9, y1, arrow=True)
    block(s, 2.9, y1 - 0.55, 2.9, 1.1, ["Bản đồ + khâu bù", "(giữ nguyên)"], color=MAP, size=18)
    equation(s, 6.0, y1 - 0.6, 1.0, 0.5, [msub("u", "map", True)], "u_map", size=20, color=MAP)
    line(s, 5.8, y1, 7.3, y1, color=MAP, width=2)
    line(s, 7.3, y1, 7.3, 3.2, color=MAP, width=2, arrow=True)
    summing(s, 7.3, 3.4)
    text(s, 7.1, 3.18, 0.4, 0.4, "+", size=22, align=C, anchor=MSO_ANCHOR.MIDDLE)
    line(s, 7.5, 3.4, 8.55, 3.4, arrow=True, width=1.75)
    equation(s, 7.55, 2.85, 1.0, 0.5, [msub("T", "a,cmd", True)], "T_a,cmd", size=20)

    # lower branch: feedback on the steering torque (added)
    block(s, 0.7, y2 + 0.75, 2.75, 0.85, ["Mô-men mục tiêu", "theo vận tốc, gia tốc ngang"], size=15)
    line(s, 1.85, y2 + 0.75, 1.85, y2, color=INK)
    line(s, 1.85, y2, 2.9, y2, arrow=True)
    equation(s, 1.9, y2 + 0.08, 0.8, 0.45, [msub("T", "ref", True)], "T_ref", size=18)
    summing(s, 3.1, y2)
    text(s, 2.9, y2 - 0.22, 0.4, 0.4, "−", size=20, align=C, anchor=MSO_ANCHOR.MIDDLE)
    equation(s, 2.0, y2 - 0.78, 0.6, 0.45, [msub("T", "s")], "T_s", size=18)
    line(s, 2.55, y2 - 0.55, 3.1, y2 - 0.55)
    line(s, 3.1, y2 - 0.55, 3.1, y2 - 0.2, arrow=True)
    line(s, 3.3, y2, 4.4, y2, arrow=True)
    equation(s, 3.4, y2 - 0.55, 0.8, 0.45, [msub("e", "T")], "e_T", size=20)
    block(s, 4.4, y2 - 0.55, 1.9, 1.1, "PID", color=MAPPID, size=24)
    equation(s, 6.35, y2 - 0.55, 0.95, 0.45, [msub("u", "PID", True)], "u_PID", size=20,
             color=MAPPID)
    line(s, 6.3, y2, 7.3, y2, color=MAPPID, width=2)
    line(s, 7.3, y2, 7.3, 3.6, color=MAPPID, width=2, arrow=True)
    box(s, 0.55, 3.72, 6.95, 2.6, line=MAPPID, lw=1.0).line.dash_style = 7
    text(s, 4.3, 5.85, 3.0, 0.3, "nhánh thêm vào", size=15, color=MAPPID, bold=True, align=R)

    equation(s, 8.9, 1.75, 3.9, 0.7,
             [msub("e", "T"), mrun("=", True), msub("T", "s"), mrun("−", True),
              msub("T", "ref", True)], "e_T = T_s − T_ref", size=26, color=NAVY)
    points = [("Giữ nguyên bản đồ và khâu bù", "phần đã chỉnh trên xe không bị bỏ"),
              ("Nhánh PID bám mô-men mục tiêu", "khâu tích phân khử phần lệch còn lại"),
              ("Không cần biết hệ số bám μ", "chỉ dùng vận tốc và gia tốc ngang")]
    for i, (head, sub) in enumerate(points):
        y = 2.7 + i * 0.95
        box(s, 8.95, y + 0.05, 0.07, 0.75, fill=GOLD)
        text(s, 9.15, y, 3.8, 0.4, head, size=18, color=NAVY, bold=True)
        text(s, 9.15, y + 0.45, 3.8, 0.4, sub, size=14, color=GREY)
    line(s, 8.95, 5.6, 12.65, 5.6, color=PALE, width=1)
    text(s, 8.95, 5.7, 1.6, 0.5, "Mục tiêu", size=16, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
    equation(s, 10.2, 5.65, 2.4, 0.6,
             [mrun("|", True), msub("ε", "w"), mrun("| ≤ 10 %", True)], "|ε_w| ≤ 10 %",
             size=24, color=NAVY)
    text(s, 8.95, 6.2, 3.8, 0.3, "giữ cua trên đường trơn; so với Map và PID", size=13,
         color=GREY)
    return s



# ---------------------------------------------------------------- part 01: model
def slide04(prs):
    s = new_slide(prs)
    header(s, "Mô hình đối tượng", 2, 4)
    fig = os.path.join(DRAFT, "ch3", "Hinh_2_1_Plant.png")
    s.shapes.add_picture(fig, Inches(0.9), Inches(1.5), width=Inches(11.5))
    text(s, 0.9, 5.5, 11.5, 0.25, "Hình 3.1 của luận văn", size=10, color=GREY, align=R)
    cols = [("Đầu vào", ["góc vô-lăng θ_{1}, vận tốc v,", "hệ số bám μ"]),
            ("Bộ điều khiển đo", ["T_{s}, vận tốc, gia tốc ngang; cảm biến có", "nhiễu, lượng tử, chu kỳ cập nhật"]),
            ("Thân xe, động cơ", ["xe đạp 2 bậc tự do, m = 1573 kg, đến 0.4 g;", "động cơ bậc nhất, τ = 1.592 ms"])]
    for i, (head, body) in enumerate(cols):
        x = 0.9 + i * 3.95
        box(s, x, 5.85, 0.07, 0.8, fill=GOLD)
        text(s, x + 0.2, 5.8, 3.65, 0.3, head, size=15, color=NAVY, bold=True)
        text(s, x + 0.2, 6.12, 3.65, 0.6, body, size=13, color=GREY, spacing=1.0)
    return s


def slide05(prs):
    s = new_slide(prs)
    header(s, "Cột lái", 2, 5)
    fig = os.path.join(DRAFT, "ch2", "Hinh_2_2_Column.png")
    s.shapes.add_picture(fig, Inches(1.3), Inches(1.4), height=Inches(4.85))
    text(s, 1.0, 6.3, 4.4, 0.22, "Hình 2.1 của luận văn", size=10, color=GREY, align=C)

    x0 = 6.0
    text(s, x0, 1.55, 6.6, 0.35, "Cân bằng mô-men trên trục lái dưới (3.1)", size=16, color=GREY)
    equation(s, x0, 1.95, 6.6, 0.7,
             [msub("J", "col", True), mrun(" · d²θ"), msub("", "2"), mrun("/dt²"), mrun("=", True),
              msub("T", "s"), mrun("+", True), msub("T", "a"), mrun("−", True), msub("T", "r"),
              mrun("−", True), msub("C", "col", True), mrun(" · dθ"), msub("", "2"),
              mrun("/dt"), mrun("−", True), msub("T", "f"), mrun(" · tanh(c · dθ", True),
              msub("", "2"), mrun("/dt)", True)],
             "J_col θ̈2 = T_s + T_a − T_r − C_col θ̇2 − T_f tanh(c θ̇2)", size=18, color=NAVY,
             align="left")
    text(s, x0, 2.95, 6.6, 0.35, "Mô-men thanh xoắn, đại lượng bộ điều khiển đo (2.2)", size=16,
         color=GREY)
    equation(s, x0, 3.35, 6.6, 0.6,
             [msub("T", "s"), mrun("=", True), mrun("K"), mrun("(", True), msub("θ", "1"),
              mrun("−", True), msub("θ", "2"), mrun(")", True)],
             "T_s = K(θ1 − θ2)", size=18, color=NAVY, align="left")
    line(s, x0, 4.3, 12.65, 4.3, color=PALE, width=1)
    rows = [("K = 143.24 N·m/rad, ma sát khô 2 N·m", "thông số nhận dạng trên xe thật [2]"),
            ("Chu kỳ riêng 0.174 s, tỉ số cản 0.17", "cột lái dễ dao động: bản đồ cần khâu bù"),
            ("Ma sát khô viết bằng hàm tanh", "làm trơn để bộ giải số chạy ổn định")]
    for i, (head, sub) in enumerate(rows):
        y = 4.5 + i * 0.72
        text(s, x0, y, 6.6, 0.35, head, size=17, color=INK)
        text(s, x0, y + 0.33, 6.6, 0.3, sub, size=13, color=GREY)
    return s


def slide06(prs):
    s = new_slide(prs)
    header(s, "Lốp: hệ số bám đi lên tay lái", 2, 6)
    fig = os.path.join(DRAFT, "ch2", "Hinh_2_3_Vet_lop.png")
    s.shapes.add_picture(fig, Inches(0.7), Inches(1.55), width=Inches(6.6))
    text(s, 0.7, 5.15, 6.6, 0.22, "Hình 2.3 của luận văn (vệt lốp, mô hình lông bàn chải)", size=10,
         color=GREY, align=C)

    x0 = 7.75
    text(s, x0, 1.5, 5.0, 0.3, "1. Đỉnh lực ngang tỉ lệ với μ (2.9)", size=15, color=GREY)
    equation(s, x0, 1.82, 5.0, 0.55,
             [mrun("D"), mrun("=", True), mrun("μ · "), msub("F", "z")], "D = μ F_z", size=22,
             color=NAVY, align="left")
    text(s, x0, 2.55, 5.0, 0.3, "2. Vệt lốp co ngắn khi trượt, μ ở mẫu số (3.2)", size=15,
         color=GREY)
    equation(s, x0, 2.85, 5.0, 0.95,
             [msub("t", "p"), mrun("=", True), mrun("max", True), mrun("(0, ", True),
              msub("t", "0"), mrun("−", True),
              mfrac([msub("t", "0"), mrun(" · "), msub("C", "αf"), mrun(" · |tan ", True), msub("α", "f"),
                     mrun("|", True)],
                    [mrun("3 · μ · ", True), msub("F", "zf")]),
              mrun(")", True)],
             "t_p = max(0, t_0 − t_0 C_αf |tan α_f| / (3 μ F_zf))", size=16, color=NAVY,
             align="left")
    text(s, x0, 3.95, 5.0, 0.3, "3. Mô-men phản lực về trục lái (3.3), (3.4)", size=15,
         color=GREY)
    equation(s, x0, 4.25, 5.0, 0.85,
             [msub("T", "r"), mrun("=", True),
              mfrac([msub("e", "c"), mrun("+", True), msub("t", "p")], [msub("n", "st", True)]),
              mrun(" · "), msub("F", "yf")],
             "T_r = (e_c + t_p) / n_st · F_yf", size=22, color=NAVY, align="left")

    line(s, 0.7, 5.6, 12.65, 5.6, color=PALE, width=1)
    text(s, 0.7, 5.75, 11.9, 0.4,
         [[("Ví dụ 60 km/h, 0.3 g:  ", GREY, False), ("μ 0.8 → 0.35  ⇒  T_{r} 7.64 → 6.59 N·m (−13.7 %)", INK, True)]],
         size=18)
    text(s, 0.7, 6.2, 11.9, 0.3,
         "Vệt lốp t_{0} = 0.025 m và phần cơ khí của cánh tay đòn 0.023 m do luận văn chọn; độ nhạy theo hai đại lượng này ở phần Chạy thêm.",
         size=13, color=GREY)
    return s


def slide07(prs):
    s = new_slide(prs)
    header(s, "Mô-men lái mục tiêu và giới hạn trợ lực", 2, 7)
    text(s, 0.7, 1.5, 5.6, 0.35, "Mô-men vô-lăng người lái ưa thích (N·m) [13]", size=15,
         color=GREY)
    data = [["", "20", "40", "60", "80", "100 km/h"],
            ["0.1 g", "1.0", "1.7", "2.1", "2.3", "2.6"],
            ["0.2 g", "1.5", "2.0", "2.4", "2.8", "3.0"],
            ["0.3 g", "1.6", "2.3", "2.8", "3.1", "3.3"],
            ["0.4 g", "1.8", "2.4", "2.9", "3.3", "3.4"]]
    widths = (1.0, 0.8, 0.8, 0.8, 0.8, 1.3)
    y = 1.95
    line(s, 0.7, y, 6.2, y, color=NAVY, width=1.5)
    for i, row in enumerate(data):
        x = 0.7
        for j, cell in enumerate(row):
            hl = (i in (1, 3) and j == 3)
            text(s, x, y, widths[j], 0.5, cell, size=15 if i == 0 else 17,
                 color=GREY if i == 0 or j == 0 else (NAVY if hl else INK), bold=hl,
                 align=L if j == 0 else C, anchor=MSO_ANCHOR.MIDDLE)
            x += widths[j]
        y += 0.5
        line(s, 0.7, y, 6.2, y, color=PALE if i < 4 else NAVY, width=1 if i < 4 else 1.5)
    text(s, 0.7, 4.65, 5.6, 0.6, ["Hàng: gia tốc ngang. Cột: vận tốc. Thêm điểm 0 khi đi thẳng,", "nội suy thành bảng mịn."],
         size=13, color=GREY)

    x0 = 7.0
    text(s, x0, 1.5, 5.7, 0.3, "Mô-men lái mục tiêu (3.11)", size=15, color=GREY)
    equation(s, x0, 1.82, 5.7, 0.6,
             [msub("T", "ref", True), mrun("=", True), mrun("sgn", True), mrun("(", True),
              msub("a", "y"), mrun(")", True), mrun(" · T\u0302"), mrun("(", True), mrun("v"),
              mrun(", |", True), msub("a", "y"), mrun("|)", True)],
             "T_ref = sgn(a_y) T̂(v, |a_y|)", size=22, color=NAVY, align="left")
    text(s, x0, 2.65, 5.7, 0.3, "Giới hạn trợ lực (3.17)", size=15, color=GREY)
    text(s, x0, 2.95, 5.7, 0.8,
         [[("Nhu cầu lớn nhất trên đường khô + ma sát khô", INK, False)],
          [("5.7 – 9.8 N·m theo vận tốc", GREY, False)]], size=17, spacing=1.2)

    line(s, 0.7, 5.2, 12.65, 5.2, color=PALE, width=1)
    text(s, 0.7, 5.35, 11.9, 0.45,
         [[("60 km/h, gia tốc ngang 0.1 → 0.3 g:  ", GREY, False), ("mục tiêu 2.1 → 2.8 N·m", NAVY, True),
           ("   nhưng   ", GREY, False), ("T_{r} 2.67 → 7.64 N·m", INK, True)]], size=18)
    text(s, 0.7, 5.85, 11.9, 0.35, "Phần chênh là trợ lực bộ điều khiển phải cấp.", size=16,
         color=INK)
    text(s, 0.7, 6.25, 11.9, 0.3,
         "Bảng mục tiêu và giới hạn trợ lực dùng chung cho cả ba bộ: dựng bản đồ, giá trị đặt, chấm điểm.",
         size=13, color=GREY)
    return s


# ---------------------------------------------------------------- part 02: controllers
def slide08(prs):
    s = new_slide(prs)
    header(s, "Map: dựng bản đồ từ đường khô", 3, 8)
    fig = os.path.join(DRAFT, "ch3", "Hinh_3_3_Map_60.png")
    s.shapes.add_picture(fig, Inches(0.7), Inches(1.45), height=Inches(4.95))
    text(s, 0.7, 6.45, 6.0, 0.22, "Hình 3.3 của luận văn, tại 60 km/h", size=10, color=GREY)

    x0 = 7.3
    steps = [("Tính ngược trên đường khô (3.19)", "T_{a,cal} = T_{r}(μ = 0.8) − T_{ref}",
              "muốn tay lái đúng mục tiêu thì động cơ cấp phần còn lại"),
             ("Vùng chết và trần độ dốc (3.20)", "T_{s0} = 0.3 N·m,  K_{max} = 6.77",
              "độ dốc tự nhiên 7.87 – 16.22 quá lớn: vòng kín dao động, khuếch đại nhiễu"),
             ("Khâu bù sớm – trễ pha (3.22)", "τ_{out} dy/dt + y = τ_{in} dx/dt + x",
              "độ lợi tĩnh bằng 1, không đổi bản đồ ở xác lập")]
    for i, (head, formula, sub) in enumerate(steps):
        y = 1.55 + i * 1.6
        box(s, x0, y + 0.05, 0.07, 1.25, fill=GOLD)
        text(s, x0 + 0.2, y, 5.2, 0.35, f"{i + 1}. {head}", size=16, color=NAVY, bold=True)
        text(s, x0 + 0.2, y + 0.45, 5.2, 0.4, formula, size=18, color=INK)
        text(s, x0 + 0.2, y + 0.9, 5.2, 0.55, sub, size=13, color=GREY)
    return s


def slide09(prs):
    s = new_slide(prs)
    header(s, "Vì sao Map không khử được trợ lực thừa", 3, 9)
    x0 = 0.7
    text(s, x0, 1.5, 5.8, 0.3, "Hiệu hai trạng thái cân bằng của Map (3.24)", size=15, color=GREY)
    equation(s, x0, 1.9, 5.8, 0.8,
             [msub("ΔT", "s"), mrun("=", True), mfrac([msub("ΔT", "r")], [mrun("(1 + s)", True)])],
             "", size=28, color=NAVY, align="left")
    text(s, x0, 2.85, 5.8, 0.7,
         ["s: độ dốc trung bình của bản đồ giữa hai trạng thái, 0 ≤ s ≤ K_{max}.",
          "Đường trơn thì ΔT_{r} < 0, nên T_{s} luôn giảm ít nhất |ΔT_{r}| / (1 + K_{max})."],
         size=14, color=GREY, spacing=1.2)
    line(s, x0, 3.85, 6.5, 3.85, color=PALE, width=1)
    text(s, x0, 4.0, 5.8, 0.3, "Ví dụ 60 km/h, 0.3 g, μ 0.8 → 0.35", size=15, color=GREY)
    rows = [("ΔT_{r}", "−1.047 N·m", "(−13.7 %)"),
            ("Bản đồ bù", "85 %", ""),
            ("ΔT_{s}", "−0.158 N·m", "(−5.6 % mục tiêu)")]
    for i, (a, b, c) in enumerate(rows):
        y = 4.45 + i * 0.5
        text(s, x0, y, 1.9, 0.4, a, size=18, color=INK, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x0 + 1.9, y, 1.9, 0.4, b, size=18, color=NAVY, bold=True,
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, x0 + 3.8, y, 2.2, 0.4, c, size=14, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x0, 6.1, 5.8, 0.5, "Nâng K_{max} để giảm thêm thì vướng ổn định và nhiễu.", size=15,
         color=INK)

    fig = os.path.join(DRAFT, "ch3", "Hinh_3_4_Ts_static_Map.png")
    s.shapes.add_picture(fig, Inches(7.0), Inches(1.5), width=Inches(5.6))
    text(s, 7.0, 6.2, 5.6, 0.22, "Hình 3.4 của luận văn: T_{s} xác lập của Map ở ba hệ số bám",
         size=10, color=GREY, align=C)
    return s


def slide10(prs):
    s = new_slide(prs)
    header(s, "PID phản hồi mô-men lái", 3, 10)
    fig = os.path.join(DRAFT, "ch3", "Hinh_3_5_PID.png")
    s.shapes.add_picture(fig, Inches(1.9), Inches(1.4), width=Inches(9.6))
    text(s, 1.9, 4.75, 9.6, 0.22, "Hình 3.5 của luận văn", size=10, color=GREY, align=R)
    cols = [("Tỉ lệ (3.25)", "u_{P} = K_{p} e_{T}"),
            ("Tích phân, chống bão hòa (3.26)", "u_{I} = ∫(K_{i} e_{T} + K_{aw} ΔT_{a}) dτ"),
            ("Vi phân có lọc, chỉ trên T_{s} đo (3.27)", "u_{D} = K_{d} dT_{s,f}/dt")]
    xs = (0.9, 3.6, 8.2)
    ws = (2.5, 4.4, 4.2)
    for (head, f), x, w in zip(cols, xs, ws):
        text(s, x, 5.15, w, 0.3, head, size=13, color=GREY)
        text(s, x, 5.5, w, 0.45, f, size=18, color=NAVY)
    line(s, 0.9, 6.1, 12.65, 6.1, color=PALE, width=1)
    text(s, 0.9, 6.2, 11.7, 0.4,
         [[("Bốn tham số chỉnh: K_{p}, T_{i}, T_{d}, N.   ", INK, True),
           ("Ở xác lập, khâu tích phân phải gánh toàn bộ trợ lực vì không còn bản đồ.", GREY, False)]],
         size=15)
    return s


def slide11(prs):
    s = new_slide(prs)
    header(s, "MapPID và đặc tính xác lập", 3, 11)
    fig = os.path.join(DRAFT, "ch3", "Hinh_3_6_MapPID.png")
    s.shapes.add_picture(fig, Inches(1.9), Inches(1.4), width=Inches(9.6))
    text(s, 1.9, 4.5, 9.6, 0.22, "Hình 3.6 của luận văn", size=10, color=GREY, align=R)
    text(s, 0.9, 4.8, 3.6, 0.3, "Lệnh tổng (3.31)", size=13, color=GREY)
    text(s, 0.9, 5.08, 3.6, 0.4, "T_{a,cmd} = u_{map} + u_{PID}", size=18, color=NAVY)
    text(s, 4.9, 4.8, 7.8, 0.3, "Nhánh PID ở xác lập, vòng kín ổn định, động cơ chưa bão hòa (3.33)",
         size=13, color=GREY)
    text(s, 4.9, 5.08, 7.8, 0.4, "u_{PID,ss} = T_{r}(v, a_{y}, μ) − T_{ref} − M(v, T_{ref})", size=18,
         color=NAVY)
    rows = [("Đường khô, bản đồ khớp", "0", "bản đồ gánh hết"),
            ("μ giảm", "T_{r}(μ) − T_{r}(0.8) < 0", "rút bớt đúng phần trợ lực thừa"),
            ("Bản đồ bị cắt dốc", "> 0", "bù phần bản đồ thiếu")]
    widths = (3.4, 4.2, 4.1)
    y = 5.65
    line(s, 0.9, y - 0.03, 12.6, y - 0.03, color=NAVY, width=1.25)
    for i, row in enumerate(rows):
        x = 0.9
        for j, cell in enumerate(row):
            text(s, x + 0.05, y, widths[j] - 0.1, 0.32, cell, size=15,
                 color=INK if j < 2 else GREY, bold=(j == 1), anchor=MSO_ANCHOR.MIDDLE)
            x += widths[j]
        y += 0.34
        line(s, 0.9, y, 12.6, y, color=PALE if i < 2 else NAVY, width=1 if i < 2 else 1.25)
    return s


PARTS = {
    "00": ("00_DatVanDe_DeXuat", (slide01, slide02, slide03), 1),
    "01": ("01_MoHinh", (slide04, slide05, slide06, slide07), 4),
    "02": ("02_BoDieuKhien", (slide08, slide09, slide10, slide11), 8),
}


def main():
    """Usage: python build_v3.py <part> [out.pptx]; part = 00, 01, ... (see PARTS)."""
    part = sys.argv[1] if len(sys.argv) > 1 else "00"
    name, makers, first = PARTS[part]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(TALK, name, name + ".pptx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    notes = read_notes()
    for number, make in enumerate(makers, first):
        s = make(prs)
        s.notes_slide.notes_text_frame.text = notes[number]
    prs.save(out)
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
