# Build part 05 (Chạy thêm, slides 20-22) of the defence deck. Helpers copied from build_v3.py so parallel threads do not collide. Usage: python part_05.py [out.pptx]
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


def read_notes_unused():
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


# ---------------------------------------------------------------- notes (single source for Notes and _loinoi.md)
NOTES = {
    20: ("Chạy thêm để tìm nguyên nhân (1 phút)",
         "Ngoài các kịch bản chính, em chạy thêm một số phép thử để kiểm nguyên nhân, không dùng để chọn tham số. "
         "Thứ nhất, khoảng một nửa sai số của Map ở STEADY và WEAVE là do ma sát khô của cột lái mà khâu tích phân tự bù. "
         "Cột xanh là tỉ số sai số của Map so với MapPID: 4.24, 3.51 và 6.54 lần. Bỏ ma sát khô ở cả ba bộ thì còn 3.46, 2.32 và 3.38 lần. "
         "MapPID vẫn tốt hơn Map nhiều lần, nhưng em nói thẳng là một phần lợi thế không đến từ hệ số bám. "
         "Thứ hai, khi tắt nhánh bản đồ thì MapPID ở WEAVE vẫn kém PID 13.0 %, nên khoảng kém là do độ lợi nhánh PID nhỏ hơn, 2.08 so với 2.90. "
         "Thứ ba, lợi thế 4.6 % ở SLIP gắn với các đoạn lệnh chạm giới hạn trợ lực; nâng giới hạn lên 40 N·m thì hai bộ ngang nhau. "
         "Cuối cùng, cho lệnh trễ tới 10 ms trong mô phỏng thì cả ba vẫn ổn định."),
    21: ("Độ nhạy theo cánh tay đòn của lốp (40 giây)",
         "Vệt lốp t₀ và phần cơ khí e_c của cánh tay đòn là hai kích thước em tự chọn, vì không có số đo. "
         "Em đổi từng đại lượng một, thêm bớt 25 và 50 %, rồi chạy lại ba kịch bản. "
         "Biểu đồ là độ lệch giữ cua lớn nhất của ba bộ. Map rất nhạy: chỉ cần tăng 25 % là lệch hơn 54 %, tăng 50 % thì khoảng 100 %, "
         "vì bản đồ chỉ nhận mô-men xoắn và vận tốc nên không biết mô-men phản lực đã đổi. Giảm 50 % thì Map cũng vượt ngưỡng 10 %, ở 13.7 và 13.4 %. "
         "PID và MapPID không đổi, 0.70 và 0.64 %, vì khâu tích phân tự bù. "
         "Thứ hạng ba bộ giữ nguyên ở mọi biến thể. Một lưu ý: sai số toàn kịch bản của PID và MapPID vẫn tăng khi cánh tay đòn dài hơn, vì động cơ chạm giới hạn trợ lực thường hơn."),
    22: ("Dữ liệu xe thật và chạy trên vi điều khiển (1 phút)",
         "Em có hai phần kiểm thêm ngoài mô phỏng. Thứ nhất, em đối chiếu phần lốp và thân xe với bộ số đo công khai của một xe Volkswagen Golf VII trên đường khô. "
         "Ở dải 0.1 đến 0.4 g, sai số chuẩn hóa của gia tốc ngang là 20.6 % với thông số nhận dạng trên xe, 35.2 % với thông số của luận văn, và 67.5 % nếu bỏ lốp. "
         "Mô hình có lốp bám số đo tốt hơn hẳn, nhưng độ cứng lốp nhận dạng chỉ bằng 40 đến 47 % bộ thông số của luận văn, nên bộ thông số mô phỏng không đại diện cho xe này. "
         "Dữ liệu không có mô-men trợ lực và không có mặt trơn nên chưa đối chiếu được cột lái. "
         "Thứ hai, em viết mã C cho ba bộ và chạy trên vi điều khiển STM32F411, nối với mô hình xe trên máy tính. "
         "Trong 15 lần chạy, 1 501 408 nhịp 1 ms, chip không lỡ nhịp nào, thời gian tính lớn nhất 15.1 micro giây. "
         "Với trễ đo được 2.1 đến 2.8 ms, thứ hạng ba bộ theo sai số bám giữ như mô phỏng. "
         "Đây là thử nghiệm bộ xử lý trong vòng mô phỏng, chưa phải bàn thử phần cứng hay xe thật."),
}


# ---------------------------------------------------------------- slides
def slide20(prs):
    s = new_slide(prs)
    header(s, "Chạy thêm để tìm nguyên nhân", 6, 20)
    # left: grouped bars, E_RMS(Map) / E_RMS(MapPID), drawn with shapes from the text of section 4.7
    text(s, 0.7, 1.45, 5.9, 0.6,
         ["Sai số của Map do μ hay do ma sát khô?", "E_{RMS} của Map chia E_{RMS} của MapPID (lần)"],
         size=15, color=GREY, spacing=1.15)
    base, scale = 5.55, 0.5          # inches per unit of ratio
    left = 1.15
    data = [("STEADY", 4.24, 3.46), ("SLIP", 3.51, 2.32), ("WEAVE", 6.54, 3.38)]
    for t in (0, 2, 4, 6):
        yy = base - t * scale
        line(s, left - 0.1, yy, 6.5, yy, color=PALE, width=0.75)
        text(s, 0.7, yy - 0.11, 0.3, 0.22, str(t), size=11, color=GREY, align=R)
    for i, (name, full, nof) in enumerate(data):
        gx = left + 0.2 + i * 1.75
        for k, (val, fill, ln) in enumerate(((full, MAPPID, None), (nof, "FFFFFF", MAPPID))):
            x = gx + k * 0.6
            box(s, x, base - val * scale, 0.5, val * scale, fill=fill, line=ln, lw=1.75)
            text(s, x - 0.15, base - val * scale - 0.3, 0.8, 0.26, f"{val:.2f}", size=13,
                 color=INK, align=C)
        text(s, gx - 0.1, base + 0.1, 1.4, 0.28, name, size=14, color=INK, align=C)
    line(s, left - 0.1, base, 6.5, base, color=INK, width=1.25)
    box(s, 1.2, 6.2, 0.22, 0.2, fill=MAPPID)
    text(s, 1.5, 6.17, 1.9, 0.26, "mô hình đầy đủ", size=13, color=INK)
    box(s, 3.5, 6.2, 0.22, 0.2, fill="FFFFFF", line=MAPPID, lw=1.75)
    text(s, 3.8, 6.17, 2.7, 0.26, "bỏ ma sát khô (T_{f} = 0)", size=13, color=INK)

    # right: the other three checks, one row each
    x0 = 7.2
    rows = [("MapPID kém PID ở WEAVE vì đâu?", "Tắt nhánh bản đồ (M = 0)",
             "Vẫn cao hơn PID 13.0 %: do K_{p} nhánh PID nhỏ hơn (2.08 so với 2.90)"),
            ("Lợi thế ở SLIP có vững không?", "Trần trợ lực phẳng 40 N·m",
             "Chênh còn −2.0 ± 1.9 %: hai bộ ngang nhau"),
            ("Trễ thật lớn hơn 1 ms thì sao?", "Lệnh trễ tới 10 ms (MIL, một seed)",
             "Cả ba ổn định, ρ_{delay} ≤ 1.45")]
    line(s, x0, 1.55, 12.65, 1.55, color=NAVY, width=1.5)
    for i, (q, run, res) in enumerate(rows):
        y = 1.7 + i * 1.65
        text(s, x0, y, 5.4, 0.32, q, size=16, color=NAVY, bold=True)
        text(s, x0, y + 0.4, 5.4, 0.3, run, size=14, color=GREY)
        text(s, x0, y + 0.78, 5.4, 0.6, res, size=16, color=INK, spacing=1.05)
        line(s, x0, y + 1.5, 12.65, y + 1.5, color=PALE if i < 2 else NAVY,
             width=1 if i < 2 else 1.5)
    text(s, 0.7, 6.5, 11.9, 0.26, "Mục 4.2.3, 4.6, 4.7 của luận văn. Các phép chạy này để kiểm nguyên nhân, không dùng chọn tham số.",
         size=11, color=GREY)
    return s


def slide21(prs):
    s = new_slide(prs)
    header(s, "Độ nhạy theo cánh tay đòn của lốp", 6, 21)
    text(s, 0.7, 1.4, 11.9, 0.3,
         "Độ lệch giữ cua lớn nhất |ε_{w}|_{max} (%), mỗi lần đổi một đại lượng, tám cửa sổ giữ cua đến 0.25 g",
         size=15, color=GREY)
    variants = ["danh định", "t_{0} −50 %", "t_{0} −25 %", "t_{0} +25 %", "t_{0} +50 %",
                "e_{c} −50 %", "e_{c} −25 %", "e_{c} +25 %", "e_{c} +50 %"]
    mp = [9.53, 13.69, 6.42, 54.27, 99.53, 13.41, 6.30, 55.60, 102.15]
    base, top, vmax = 5.75, 2.35, 110.0
    sc = (base - top) / vmax
    left, right = 1.35, 12.65
    for t in (0, 25, 50, 75, 100):
        yy = base - t * sc
        line(s, left, yy, right, yy, color=PALE, width=0.75)
        text(s, 0.7, yy - 0.11, 0.5, 0.22, str(t), size=11, color=GREY, align=R)
    gw = (right - left) / 9
    for i, name in enumerate(variants):
        gx = left + i * gw
        bw = 0.3
        x = gx + (gw - 3 * bw - 0.08) / 2
        for k, (val, col) in enumerate(((mp[i], MAP), (0.70, PID), (0.64, MAPPID))):
            h = max(val * sc, 0.025)
            box(s, x + k * (bw + 0.04), base - h, bw, h, fill=col)
        text(s, gx, base - max(mp[i], 10.0) * sc - 0.3, gw, 0.26, f"{mp[i]:.1f}", size=12, color=MAP, bold=True,
             align=C)
        text(s, gx, base + 0.08, gw, 0.28, name, size=12, color=INK, align=C)
    line(s, left, base, right, base, color=INK, width=1.25)
    ty = base - 10 * sc
    line(s, left, ty, right, ty, color="A6192E", width=1.5, dash=True)
    # legend
    lx = 1.35
    for name, col in (("Map", MAP), ("PID", PID), ("MapPID", MAPPID)):
        box(s, lx, 1.93, 0.22, 0.2, fill=col)
        text(s, lx + 0.3, 1.9, 1.0, 0.26, name, size=13, color=INK)
        lx += 1.25
    line(s, lx + 0.1, 2.03, lx + 0.5, 2.03, color="A6192E", width=1.5, dash=True)
    text(s, lx + 0.6, 1.9, 1.4, 0.26, "ngưỡng 10 %", size=13, color="A6192E")
    text(s, 0.7, 6.1, 11.95, 0.3,
         "PID 0.70 % và MapPID 0.64 % ở mọi biến thể (cột sát trục). Thứ hạng ba bộ giữ nguyên.",
         size=15, color=INK)
    text(s, 0.7, 6.5, 11.9, 0.26, "Bảng 4.8 của luận văn, trung bình năm seed.", size=11, color=GREY)
    return s


def slide22(prs):
    s = new_slide(prs)
    header(s, "Dữ liệu xe thật và vi điều khiển", 6, 22)
    # left: Golf VII
    text(s, 0.7, 1.4, 5.6, 0.32, "Đối chiếu với số đo xe Golf VII [20]", size=16, color=NAVY, bold=True)
    fig = os.path.join(DRAFT, "ch5", "Hinh_XacThuc_Golf.png")
    s.shapes.add_picture(fig, Inches(0.7), Inches(1.85), width=Inches(4.8))
    text(s, 0.7, 5.15, 4.8, 0.22, "Hình 5.1 của luận văn", size=10, color=GREY)
    text(s, 0.7, 5.42, 5.6, 0.26, "NRMSE gia tốc ngang, dải 0.1 – 0.4 g (%)", size=13, color=GREY)
    bars = [("Thông số nhận dạng trên xe", 20.6, NAVY), ("Thông số của luận văn", 35.2, NAVY),
            ("Mô hình bỏ lốp (động học)", 67.5, GREY)]
    for i, (name, val, col) in enumerate(bars):
        y = 5.78 + i * 0.34
        text(s, 0.7, y, 2.55, 0.26, name, size=13, color=INK, anchor=MSO_ANCHOR.MIDDLE)
        box(s, 3.3, y + 0.02, val * 0.04, 0.22, fill=col)
        text(s, 3.3 + val * 0.04 + 0.08, y, 0.8, 0.26, f"{val:.1f}", size=13, color=INK,
             anchor=MSO_ANCHOR.MIDDLE)
    line(s, 6.55, 1.45, 6.55, 6.6, color=PALE, width=1)
    # right: PIL
    x0 = 7.0
    text(s, x0, 1.4, 5.6, 0.32, "Chạy trên vi điều khiển STM32F411", size=16, color=NAVY, bold=True)
    photo = os.path.join(DRAFT, "ch5", "STM32_PIL.jpg")
    s.shapes.add_picture(photo, Inches(x0), Inches(1.85), width=Inches(5.0))
    text(s, x0, 5.2, 5.0, 0.22, "Hình 5.3 của luận văn", size=10, color=GREY)
    facts = ["Chu kỳ 1 ms: 0 nhịp lỡ trên 1 501 408 nhịp",
             "Thời gian tính lớn nhất 15.1 µs, tải 4.1 % ở MapPID",
             "Thứ hạng E_{RMS} giữ nguyên ở 15 lần chạy, trễ đo 2.1 – 2.8 ms"]
    for i, f in enumerate(facts):
        text(s, x0, 5.5 + i * 0.34, 5.7, 0.3, f, size=15, color=INK)
    text(s, x0, 6.58, 5.7, 0.24, "Chip thật, xe vẫn là mô hình số: PIL, chưa phải HIL hay xe thật.",
         size=11, color=GREY)
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, "05_ChayThem", "05_ChayThem.pptx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in ((20, slide20), (21, slide21), (22, slide22)):
        s = make(prs)
        s.notes_slide.notes_text_frame.text = NOTES[number][1]
    prs.save(out)
    md = os.path.join(os.path.dirname(out), "05_ChayThem_loinoi.md")
    with open(md, "w", encoding="utf-8") as f:
        f.write("# 05 Chạy thêm: lời nói (script thuyết trình)\n\n"
                "File slide: `05_ChayThem.pptx` (slide 20-22, khoảng 2 phút 40 giây, không có slide bìa). "
                "Nối tiếp phần 04 (slide 16-19), sau phần này là kết luận. "
                "Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.\n")
        for number in (20, 21, 22):
            f.write(f'\n## Slide {number}. {NOTES[number][0]}\n\n"{NOTES[number][1]}"\n')
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
