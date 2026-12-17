# Build the defence deck (version 3, theme 03). Usage: python build_v3.py [out.pptx]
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
            run = p.add_run()
            run.text = seg[0]
            style_run(run, size, seg[1], seg[2], italic)
    return shp


# ---------------------------------------------------------------- equations
def mrun(t, upright=False):
    return ("run", t, upright)


def msub(base, sub, upright_sub=False):
    return ("sub", base, sub, upright_sub)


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
        else:
            node = etree.SubElement(parent, "{%s}sSub" % NS_M)
            run(etree.SubElement(node, "{%s}e" % NS_M), it[1], False)
            run(etree.SubElement(node, "{%s}sub" % NS_M), it[2], it[3])


def equation(s, x, y, w, h, items, plain, size=24, color=INK, align="centerGroup"):
    """Native PowerPoint equation, stored the way PowerPoint itself stores it."""
    shp = text(s, x, y, w, h, plain, size=size, color=color, anchor=MSO_ANCHOR.MIDDLE)
    fallback = copy.deepcopy(shp._element)
    p = shp.text_frame.paragraphs[0]._p
    for r in p.findall(qn("a:r")):
        p.remove(r)
    holder = etree.SubElement(p, "{%s}m" % NS_A14, nsmap={"a14": NS_A14, "m": NS_M})
    para = etree.SubElement(holder, "{%s}oMathPara" % NS_M)
    ppr = etree.SubElement(para, "{%s}oMathParaPr" % NS_M)
    etree.SubElement(ppr, "{%s}jc" % NS_M).set("{%s}val" % NS_M, align)
    build_math(etree.SubElement(para, "{%s}oMath" % NS_M), items, size, color)

    tree = shp._element.getparent()
    alt = etree.Element("{%s}AlternateContent" % NS_MC, nsmap={"mc": NS_MC, "a14": NS_A14})
    tree.replace(shp._element, alt)
    choice = etree.SubElement(alt, "{%s}Choice" % NS_MC)
    choice.set("Requires", "a14")
    choice.append(shp._element)
    etree.SubElement(alt, "{%s}Fallback" % NS_MC).append(fallback)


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
    s = new_slide(prs)
    header(s, "Trợ lực điện kiểu cột lái (C\u2011EPS)", 0, 2)
    photo = os.path.join(DRAFT, "ch1", "Hinh_1_1_EPAS_column.jpg")
    s.shapes.add_picture(photo, Inches(0.7), Inches(1.5), width=Inches(6.4))
    text(s, 0.7, 6.34, 6.4, 0.22, "Ảnh: Samf4u, Wikimedia Commons, CC BY-SA 4.0; chú thích thêm.",
         size=10, color=GREY)

    text(s, 7.7, 1.75, 5.0, 0.4, "Bộ điều khiển trên xe hiện nay", size=20, color=NAVY, bold=True)
    # inputs -> assist map -> motor torque
    equation(s, 7.55, 2.7, 0.75, 0.5, [msub("T", "s")], "T_s", size=22)
    text(s, 7.55, 3.55, 0.75, 0.5, "v", size=22, italic=True, align=C, anchor=MSO_ANCHOR.MIDDLE)
    line(s, 8.3, 2.95, 9.0, 2.95, arrow=True)
    line(s, 8.3, 3.8, 9.0, 3.8, arrow=True)
    box(s, 9.0, 2.5, 2.6, 1.85, fill="FFFFFF", line=INK, lw=1.75)
    # schematic assist curves inside the block
    line(s, 9.35, 3.75, 11.3, 3.75, color=GREY, width=1)
    line(s, 9.55, 3.9, 9.55, 2.7, color=GREY, width=1)
    for top, col in ((2.72, NAVY), (3.05, "5B7DB1"), (3.35, "9DB4D6")):
        line(s, 9.85, 3.75, 10.45, (3.75 + top) / 2 + 0.1, color=col, width=2)
        line(s, 10.45, (3.75 + top) / 2 + 0.1, 11.15, top, color=col, width=2)
    text(s, 9.0, 4.0, 2.6, 0.3, "bản đồ trợ lực", size=15, align=C)
    line(s, 11.6, 3.4, 12.25, 3.4, arrow=True)
    equation(s, 12.25, 3.15, 0.65, 0.5, [msub("T", "a")], "T_a", size=22)

    text(s, 7.7, 4.85, 5.0, 0.6,
         ["T\u209b: mô-men đo trên thanh xoắn, v: vận tốc xe", "Tra bảng, chỉnh sẵn trên đường khô"],
         size=16, color=GREY, spacing=1.25)
    box(s, 7.7, 5.75, 0.07, 0.45, fill=GOLD)
    text(s, 7.9, 5.75, 4.9, 0.45, "Không có thông tin về mặt đường", size=22, color=NAVY,
         bold=True, anchor=MSO_ANCHOR.MIDDLE)
    return s


def slide03(prs):
    s = new_slide(prs)
    header(s, "Trợ lực thừa khi mặt đường trơn", 0, 3)
    # cause and effect chain
    steps = [("Đường trơn", "hệ số bám μ giảm"),
             ("Đường đẩy lại yếu đi", "mô-men phản lực T\u1d63 giảm"),
             ("Trợ lực giảm chưa đủ", "bản đồ chỉ bù một phần"),
             ("Vô-lăng nhẹ đi", "mô-men tay lái T\u209b giảm")]
    for i, (head, sub) in enumerate(steps):
        x = 0.7 + i * 3.17
        col = "A6192E" if i == 3 else NAVY
        line(s, x, 1.6, x + 2.55, 1.6, color=col, width=2.5)
        text(s, x, 1.72, 2.6, 0.4, head, size=18, color=col, bold=True)
        text(s, x, 2.14, 2.6, 0.3, sub, size=15, color=GREY)
        if i < 3:
            line(s, x + 2.65, 1.6, x + 3.05, 1.6, color=GREY, width=1.5, arrow=True)

    text(s, 0.7, 3.05, 3.6, 0.3, "Cân bằng tĩnh của cột lái", size=16, color=GREY)
    equation(s, 3.9, 2.85, 3.4, 0.7,
             [msub("T", "s"), mrun("=", True), msub("T", "r"), mrun("−", True), msub("T", "a")],
             "T_s = T_r − T_a", size=28, color=NAVY)
    text(s, 7.8, 3.05, 4.9, 0.3, "Người lái cảm nhận phần động cơ không gánh.", size=16,
         color=GREY)

    rows = [("Hướng đã có", "Nghiên cứu tiêu biểu", "Còn thiếu"),
            ("Đổi bản đồ theo mặt đường", "Li & Xia 2012, Fan 2014, Li 2020, Li 2023",
             "Phải ước lượng hệ số bám"),
            ("Phản hồi mô-men thay hẳn bản đồ", "Lee 2018, Lee 2021",
             "Bỏ bản đồ đã chỉnh sẵn"),
            ("PID bám đầu ra của bản đồ", "Zhao 2011",
             "Không bám mô-men người lái cần")]
    widths = (3.7, 4.5, 3.75)
    y = 4.0
    line(s, 0.7, y, 12.65, y, color=NAVY, width=1.5)
    for i, row in enumerate(rows):
        x = 0.7
        h = 0.45 if i == 0 else 0.6
        for j, cell in enumerate(row):
            text(s, x + 0.05, y, widths[j] - 0.1, h, cell, size=14 if i == 0 else 17,
                 color=GREY if i == 0 or j == 1 else INK, bold=j == 0 and i > 0,
                 anchor=MSO_ANCHOR.MIDDLE)
            x += widths[j]
        y += h
        line(s, 0.7, y, 12.65, y, color=PALE if i < 3 else NAVY, width=1 if i < 3 else 1.5)
    return s


def slide04(prs):
    s = new_slide(prs)
    header(s, "Đề xuất MapPID: giữ bản đồ, thêm nhánh PID", 1, 4)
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
        y = 2.85 + i * 1.15
        box(s, 8.95, y + 0.05, 0.07, 0.75, fill=GOLD)
        text(s, 9.15, y, 3.8, 0.4, head, size=18, color=NAVY, bold=True)
        text(s, 9.15, y + 0.45, 3.8, 0.4, sub, size=14, color=GREY)
    return s


def slide05(prs):
    s = new_slide(prs)
    header(s, "Ba bộ đem so và chỉ tiêu đạt", 1, 5)

    def mini(x0, name, col, caption, use_map, use_pid):
        text(s, x0, 1.45, 3.6, 0.45, name, size=26, color=col, bold=True)
        y = 2.45
        line(s, x0, y, x0 + 0.45, y, arrow=True)
        if use_map and not use_pid:
            block(s, x0 + 0.45, y - 0.35, 1.7, 0.7, "Bản đồ", color=col)
            line(s, x0 + 2.15, y, x0 + 3.05, y, arrow=True)
        elif use_pid and not use_map:
            block(s, x0 + 0.45, y - 0.35, 1.7, 0.7, "PID", color=col)
            line(s, x0 + 2.15, y, x0 + 3.05, y, arrow=True)
        else:
            block(s, x0 + 0.45, y - 0.35, 1.7, 0.7, "Bản đồ", color=MAP)
            block(s, x0 + 0.45, y + 0.5, 1.7, 0.7, "PID", color=col)
            line(s, x0 + 0.22, y, x0 + 0.22, y + 0.85)
            line(s, x0 + 0.22, y + 0.85, x0 + 0.45, y + 0.85, arrow=True)
            line(s, x0 + 2.15, y, x0 + 2.45, y)
            summing(s, x0 + 2.6, y, 0.15)
            text(s, x0 + 2.45, y - 0.17, 0.3, 0.3, "+", size=16, align=C, anchor=MSO_ANCHOR.MIDDLE)
            line(s, x0 + 2.15, y + 0.85, x0 + 2.6, y + 0.85)
            line(s, x0 + 2.6, y + 0.85, x0 + 2.6, y + 0.15, arrow=True)
            line(s, x0 + 2.75, y, x0 + 3.05, y, arrow=True)
        equation(s, x0 + 3.0, y - 0.25, 0.55, 0.5, [msub("T", "a")], "T_a", size=20)
        text(s, x0, 3.8, 3.7, 0.35, caption, size=16, color=GREY)

    mini(0.7, "Map", MAP, "như xe hiện nay", True, False)
    mini(4.9, "PID", PID, "phản hồi mô-men thay bản đồ", False, True)
    mini(9.1, "MapPID", MAPPID, "bản đồ và PID song song (đề xuất)", True, True)
    text(s, 0.7, 4.25, 11.9, 0.3, "Cùng một mô hình xe, cùng một quy trình chọn tham số.",
         size=18, color=INK)
    line(s, 0.7, 4.7, 12.65, 4.7, color=PALE, width=1)

    text(s, 0.7, 4.85, 3.7, 0.35, "Đạt khi giữ cua trên đường trơn", size=17, color=NAVY,
         bold=True)
    equation(s, 0.7, 5.25, 3.0, 0.6,
             [mrun("|", True), msub("ε", "w"), mrun("|≤10 %", True)], "|ε_w| ≤ 10 %",
             size=30, color=NAVY)
    text(s, 0.7, 5.95, 3.7, 0.5, "độ lệch mô-men tay lái so với mục tiêu; không được dùng μ",
         size=13, color=GREY)

    # threshold a driver can feel, measured values on one axis
    x0, per, y = 4.95, 0.37, 5.75          # inches per percent
    box(s, x0, y - 0.28, 10 * per, 0.28, fill="FCEBC0")
    text(s, x0, y - 0.27, 10 * per, 0.26, "vùng đạt", size=13, color=NAVY, align=C)
    line(s, x0, y, x0 + 20 * per, y, color=INK, width=1.25)
    for v in (0, 5, 10, 15, 20):
        line(s, x0 + v * per, y, x0 + v * per, y + 0.08, color=INK, width=1)
        text(s, x0 + v * per - 0.35, y + 0.12, 0.7, 0.22, f"{v} %", size=12, color=GREY,
             align=C)
    line(s, x0 + 10 * per, y - 0.45, x0 + 10 * per, y, color=GOLD, width=3)
    for v in (10.2, 11.2, 12.7, 13.3, 14.8, 18.0):
        box(s, x0 + v * per - 0.065, y - 0.2, 0.13, 0.13, fill=NAVY, kind=MSO_SHAPE.OVAL)
    text(s, x0 + 10.2 * per, y - 0.85, 4.0, 0.5,
         ["người lái bắt đầu nhận ra: 10.2 – 18 %", "(Deborne và cộng sự, đo trên vô-lăng)"],
         size=13, color=INK, spacing=1.0)
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, "BaoVe_LuanVan_v3.pptx")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    notes = read_notes()
    for number, make in enumerate((slide01, slide02, slide03, slide04, slide05), 1):
        s = make(prs)
        s.notes_slide.notes_text_frame.text = notes[number]
    prs.save(out)
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
