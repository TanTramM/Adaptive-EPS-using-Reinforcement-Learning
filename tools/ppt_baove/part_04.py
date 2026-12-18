# Part 04 (Đánh giá, slides 16-19) of the defence deck. Helpers copied from build_v3.py; speaker script is defined here and written to 04_DanhGia_loinoi.md. Usage: python part_04.py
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




# ---------------------------------------------------------------- part 04: evaluation
def grid(s, x, y, widths, rows, rowh, size=15, head=None, first_grey=True, align_first=L):
    """Plain table: rules only. rows[0] is the header; head = colours of header cells."""
    total = sum(widths)
    line(s, x, y, x + total, y, color=NAVY, width=1.5)
    for i, row in enumerate(rows):
        cx = x
        for j, cell in enumerate(row):
            if i == 0:
                col = (head[j] if head else GREY)
                text(s, cx + 0.05, y, widths[j] - 0.1, rowh, cell, size=size, color=col,
                     bold=head is not None and j > 0, align=align_first if j == 0 else C,
                     anchor=MSO_ANCHOR.MIDDLE)
            else:
                text(s, cx + 0.05, y, widths[j] - 0.1, rowh, cell, size=size,
                     color=GREY if (j == 0 and first_grey) else INK, align=align_first if j == 0 else C,
                     anchor=MSO_ANCHOR.MIDDLE)
            cx += widths[j]
        y += rowh
        line(s, x, y, x + total, y, color=PALE if i < len(rows) - 1 else NAVY,
             width=1 if i < len(rows) - 1 else 1.5)
    return y


def figure(s, path, x, y, w, caption):
    from PIL import Image
    iw, ih = Image.open(path).size
    s.shapes.add_picture(path, Inches(x), Inches(y), width=Inches(w))
    h = w * ih / iw
    text(s, x, y + h + 0.05, w, 0.22, caption, size=10, color=GREY, align=R)
    return y + h


def slide16(prs):
    s = new_slide(prs)
    header(s, "Ba kịch bản đánh giá", 5, 16)
    rows = [["Kịch bản", "Điều kiện", "Thử điều gì"],
            ["STEADY", "Đường khô μ = 0.8; 11 mức giữ cua, 25 đến 85 km/h, 0.15 đến 0.38 g",
             "Bám mục tiêu ở tải lớn"],
            ["SLIP", "Giảm và tăng tốc; thang μ 0.8 → 0.5 → 0.33 → 0.24; vũng nước μ = 0.2",
             "Trợ lực thừa khi μ giảm"],
            ["WEAVE", "Quanh tâm, chuyển làn đôi, chu kỳ ngắn dần đến 0.67 s, đường μ = 0.3",
             "Đáp ứng động"]]
    y = grid(s, 0.7, 1.5, (1.5, 7.3, 3.1), rows, 0.56, size=16, first_grey=False)
    text(s, 0.7, y + 0.2, 11.9, 0.3, "Chỉ tiêu", size=15, color=GREY)
    m = [["E_{RMS} (4.10)", "N·m", "sai số hiệu dụng của mô-men lái trên cả kịch bản"],
         ["S (4.3, 4.4)", "N·m", "độ ồn: thành phần biến thiên nhanh của mô-men trợ lực"],
         ["ε_{w} (4.11)", "%", "độ lệch có dấu ở cửa sổ giữ cua; âm là vô-lăng nhẹ hơn mục tiêu"],
         ["Δ(A, B) (4.12)", "%", "chênh lệch hai bộ theo từng cặp seed, 100 · (E_{A} − E_{B}) / E_{B}"]]
    yy = y + 0.52
    for i, r in enumerate(m):
        text(s, 0.7, yy, 2.4, 0.4, r[0], size=17, color=NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        text(s, 3.1, yy, 0.7, 0.4, r[1], size=15, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
        text(s, 3.9, yy, 8.8, 0.4, r[2], size=16, anchor=MSO_ANCHOR.MIDDLE)
        yy += 0.44
    text(s, 0.7, 6.4, 11.9, 0.3,
         "Mỗi kịch bản 100 s, năm chuỗi nhiễu mới 99995 đến 99999, tách biệt với CALIB. Bảng 4.4 của luận văn.",
         size=13, color=GREY)
    return s


def slide17(prs):
    s = new_slide(prs)
    header(s, "STEADY: giữ cua trên đường khô", 5, 17)
    figure(s, os.path.join(DRAFT, "ch4", "Hinh_4_4_STEADY.png"), 0.7, 1.4, 7.2,
           "Hình 4.2 của luận văn (seed 99999)")
    x = 8.3
    text(s, x, 1.5, 4.4, 0.3, "Cuối đoạn giữ, ε_{w}", size=15, color=GREY)
    line(s, x, 1.9, 12.65, 1.9, color=NAVY, width=1.5)
    text(s, x, 2.0, 4.4, 0.3, "Map, 45 km/h, +0.35 g", size=16, color=MAP, bold=True)
    text(s, x, 2.32, 4.4, 0.55, "+32.30 %", size=30, color=MAP, bold=True)
    text(s, x, 2.95, 4.4, 0.55, "Tính tĩnh với K_{max} = 6.77 dự báo 29.47 %: nguyên nhân là trần độ dốc.",
         size=14, color=GREY)
    line(s, x, 3.7, 12.65, 3.7, color=PALE, width=1)
    text(s, x, 3.8, 4.4, 0.3, "PID và MapPID, cả 11 mức", size=16, color=INK, bold=True)
    text(s, x, 4.12, 4.4, 0.55, "|ε_{w}| < 0.43 %", size=30, color=NAVY, bold=True)
    line(s, x, 4.9, 12.65, 4.9, color=PALE, width=1)
    text(s, x, 5.0, 4.4, 1.2,
         "Trong dải 0.1 đến 0.3 g dùng khi chọn tham số, Map lệch nhiều nhất 9.53 %. Mức 0.35 g nằm ngoài dải đó.",
         size=14, color=GREY)
    return s


def slide18(prs):
    s = new_slide(prs)
    header(s, "SLIP: hệ số bám giảm", 5, 18)
    figure(s, os.path.join(DRAFT, "ch4", "Hinh_5_4_SlipStair.png"), 0.7, 1.4, 7.0,
           "Hình 4.4 của luận văn (60 km/h, seed 99999)")
    x = 8.0
    text(s, x, 1.5, 4.7, 0.3, "ε_{w} (%) theo bậc μ, Bảng 4.7", size=15, color=GREY)
    rows = [["", "Map", "PID", "MapPID"],
            ["μ = 0.5", "−1.52", "−0.15", "−0.16"],
            ["μ = 0.33", "−6.42", "−0.02", "−0.05"],
            ["μ = 0.24", "−13.94", "+0.13", "+0.12"],
            ["|ε_{w}| ≤ 10 %", "Không đạt", "Đạt", "Đạt"]]
    y = grid(s, x, 1.9, (1.45, 1.2, 1.0, 1.05), rows, 0.46, size=15, head=[GREY, MAP, PID, MAPPID])
    text(s, x, y + 0.3, 4.7, 0.3, "Vũng nước, 80 km/h, μ 0.8 → 0.2 trong 2 s", size=15, color=GREY)
    rows2 = [["ε_{w} (%)", "−12.56", "−0.84", "−0.51"]]
    grid(s, x, y + 0.65, (1.45, 1.2, 1.0, 1.05), rows2, 0.46, size=15)
    text(s, x, 5.7, 4.7, 0.6, "Cả ba bộ không dùng thông tin hệ số bám.", size=14, color=GREY)
    return s


def slide19(prs):
    s = new_slide(prs)
    header(s, "WEAVE và tổng hợp ba kịch bản", 5, 19)
    yb = figure(s, os.path.join(DRAFT, "ch4", "Hinh_4_8_WEAVE.png"), 0.7, 1.4, 6.0,
                "Hình 4.5 của luận văn (seed 99999)")
    text(s, 0.7, yb + 0.4, 6.0, 0.3, "RMS của e_{T}, chu kỳ 0.67 s, 70 km/h (N·m)", size=14, color=GREY)
    grid(s, 0.7, yb + 0.75, (1.5, 1.5, 1.5, 1.5),
         [["", "Map", "PID", "MapPID"]], 0.1, size=1) if False else None
    cols = (MAP, PID, MAPPID)
    for k, (v, c) in enumerate(zip(("2.64", "0.462", "0.522"), cols)):
        text(s, 0.7 + 1.9 * k, yb + 0.75, 1.9, 0.45, [[(("Map", "PID", "MapPID")[k] + "  ", c, True),
                                                       (v, INK, False)]], size=17,
             anchor=MSO_ANCHOR.MIDDLE)
    x = 7.2
    text(s, x, 1.5, 5.5, 0.3, "E_{RMS} / S (N·m), Bảng 4.5", size=15, color=GREY)
    rows = [["", "Map", "PID", "MapPID"],
            ["STEADY", "1.058 / 0.198", "0.250 / 0.565", "0.250 / 0.515"],
            ["SLIP", "0.689 / 0.203", "0.206 / 0.490", "0.196 / 0.482"],
            ["WEAVE", "1.451 / 0.290", "0.200 / 0.890", "0.222 / 0.756"]]
    y = grid(s, x, 1.9, (1.2, 1.45, 1.45, 1.45), rows, 0.44, size=15, head=[GREY, MAP, PID, MAPPID])
    text(s, x, y + 0.12, 5.55, 0.3,
         "MapPID giảm E_{RMS} của Map 4.24, 3.51 và 6.54 lần", size=15, color=INK)
    text(s, x, y + 0.65, 5.5, 0.3, "MapPID so với PID, theo cặp seed (%), Bảng 4.6", size=15, color=GREY)
    rows2 = [["", "STEADY", "SLIP", "WEAVE"],
             ["E_{RMS}", "+0.09", "−4.64", "+10.93"],
             ["S", "−8.90", "−1.63", "−15.09"]]
    y2 = grid(s, x, y + 1.0, (1.2, 1.45, 1.45, 1.45), rows2, 0.42, size=15)
    text(s, x, y2 + 0.15, 5.55, 0.6,
         "Êm hơn PID cả ba kịch bản; E_{RMS} kém 10.9 % ở WEAVE.", size=15,
         color=NAVY, bold=True)
    return s


NOTES = {
    16: "Tham số đã khóa được đem chạy trên ba kịch bản mới, mỗi kịch bản 100 s, năm chuỗi nhiễu mới, tách biệt với kịch bản hiệu chỉnh. STEADY là giữ cua trên đường khô ở 11 mức tải, để xem các bộ điều khiển bám mục tiêu thế nào khi tải lớn. SLIP là đổi vận tốc và hạ hệ số bám theo từng bậc rồi qua vũng nước, kịch bản này nhắm trực tiếp vào trợ lực thừa. WEAVE là đánh lái liên tục, chu kỳ rút ngắn dần tới 0.67 s. Em dùng bốn chỉ tiêu. E_RMS là sai số hiệu dụng của mô-men lái trên cả kịch bản. S là độ ồn, phần biến thiên nhanh của mô-men trợ lực. ε_w là độ lệch có dấu ở từng đoạn giữ cua, dấu âm nghĩa là vô-lăng nhẹ hơn mục tiêu, và được chấm theo mốc 10 %. Cuối cùng là chênh lệch giữa hai bộ, tính theo từng cặp seed để triệt phần nhiễu chung.",
    17: "Trên đường khô, PID và MapPID kéo mô-men tay lái về sát mục tiêu ở cả 11 mức giữ cua, độ lệch ở giây cuối dưới 0.43 %. Map lệch lớn ở tải cao: ở 45 km/h, 0.35 g, cuối đoạn giữ vẫn nặng hơn mục tiêu 32.30 %, rất gần 29.47 % mà tính tĩnh dự báo với trần độ dốc K_max bằng 6.77, nên nguyên nhân là bản đồ bị cắt dốc, động cơ cấp thiếu và người lái phải gánh phần còn lại. Cần nói rõ mức 0.35 g nằm ngoài dải 0.1 đến 0.3 g dùng khi chọn tham số; trong dải đó Map lệch nhiều nhất 9.53 %.",
    18: "Đây là kết quả chính. Ở 60 km/h, giữ nguyên góc lái, hệ số bám giảm từng bậc 0.5, 0.33, 0.24. Mô-men tay lái của Map tụt dần dưới mục tiêu: lệch âm 1.52, 6.42 rồi 13.94 %, tức vô-lăng nhẹ dần, đúng chiều công thức em đưa ra ở phần Map. Ở μ bằng 0.24, Map vượt mốc 10 % nên không đạt. PID và MapPID nằm chồng lên mục tiêu, lệch không quá 0.25 % ở mọi seed, mà không dùng thông tin hệ số bám. Ở hình dưới có thể thấy mô-men trợ lực của hai bộ này ít âm hơn Map ở các bậc μ thấp, tức là chúng chủ động rút bớt trợ lực đúng như biểu thức xác lập. Đi qua vũng nước μ bằng 0.2 ở 80 km/h cũng cho kết quả cùng chiều: Map lệch âm 12.56 %, PID 0.84 % và MapPID 0.51 %. Em lưu ý khi μ phục hồi đột ngột về 0.8 thì cả ba bộ đều có xung lớn, Map lớn nhất; luận văn chỉ giải thích được một phần xung này.",
    19: "Khi đánh lái liên tục, PID và MapPID bám sát dạng mục tiêu, còn Map lệch nhiều, phần lớn do ma sát khô cột lái đổi dấu mỗi khi vô-lăng đảo chiều. Giữa hai bộ phản hồi thì MapPID kém PID một chút, và khoảng kém tăng khi chu kỳ ngắn lại: ở chu kỳ 0.67 s, tức 1.5 Hz, RMS sai số là 0.462 với PID và 0.522 với MapPID, so với 2.64 của Map. Chu kỳ này nằm ngoài dải đã dùng khi chọn tham số, vì sin nhanh nhất trong kịch bản hiệu chỉnh có chu kỳ 1 s. Tổng hợp lại, MapPID giảm sai số bám của Map 4.24 lần ở STEADY, 3.51 lần ở SLIP và 6.54 lần ở WEAVE, đổi lại độ ồn S tăng từ khoảng 0.2 lên 0.48 đến 0.76 N·m. So với PID đứng riêng, MapPID êm hơn ở cả ba kịch bản, 8.9, 1.6 và 15.1 %, còn sai số bám thì ngang ở STEADY, tốt hơn 4.6 % ở SLIP và kém 10.9 % ở WEAVE. Em không kết luận MapPID tốt hơn PID một cách chung chung: ưu điểm của MapPID là giữ được bản đồ đã chỉnh sẵn và chỉ thêm nhánh PID bốn tham số.",
}
TIMES = {16: "40 giây", 17: "45 giây", 18: "1 phút 10 giây", 19: "1 phút 15 giây"}
TITLES = {16: "Ba kịch bản đánh giá", 17: "STEADY: giữ cua trên đường khô",
          18: "SLIP: hệ số bám giảm", 19: "WEAVE và tổng hợp ba kịch bản"}


def main():
    name = "04_DanhGia"
    folder = os.path.join(TALK, name)
    os.makedirs(folder, exist_ok=True)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in zip(range(16, 20), (slide16, slide17, slide18, slide19)):
        s = make(prs)
        s.notes_slide.notes_text_frame.text = NOTES[number]
    out = os.path.join(folder, name + ".pptx")
    prs.save(out)
    md = ["# 04 Đánh giá: lời nói (script thuyết trình)", "",
          "File slide: `04_DanhGia.pptx` (slide 16-19, khoảng 3 phút 40 giây, không có slide bìa). "
          "Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.", ""]
    for n in range(16, 20):
        md += [f"## Slide {n}. {TITLES[n]} ({TIMES[n]})", "", f'"{NOTES[n]}"', ""]
    open(os.path.join(folder, name + "_loinoi.md"), "w", encoding="utf-8").write("\n".join(md))
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
