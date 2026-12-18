# Part 06 (Kết luận, slide 23-24 + dự phòng 25-32). Helpers copied from build_v3.py so parts can be built in parallel. Usage: python part_06.py [out.pptx]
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




# ---------------------------------------------------------------- table helper
def table(s, x, y, widths, rows, size=14, rowh=0.36, aligns=None, head_color=GREY,
          bold_cols=(), hl_rows=()):
    """Plain ruled table: header row grey, thin rules, closing rule navy. No cards."""
    total = sum(widths)
    line(s, x, y, x + total, y, color=NAVY, width=1.5)
    for i, row in enumerate(rows):
        cx = x
        for j, cell in enumerate(row):
            al = (aligns[j] if aligns else (L if j == 0 else C))
            hl = i in hl_rows
            text(s, cx + 0.05, y, widths[j] - 0.1, rowh, cell, size=size,
                 color=head_color if i == 0 else (NAVY if hl else INK),
                 bold=(hl or (j in bold_cols and i > 0)), align=al, anchor=MSO_ANCHOR.MIDDLE,
                 spacing=1.0)
            cx += widths[j]
        y += rowh
        line(s, x, y, x + total, y, color=PALE if i < len(rows) - 1 else NAVY,
             width=1 if i < len(rows) - 1 else 1.5)
    return y


def backup_tag(s):
    text(s, 10.9, 0.5, 1.75, 0.3, "Slide dự phòng", size=13, color=GREY, align=R)


def bullets(s, x, y, w, items, size=16, gap=0.14, bar=True, color=INK):
    """Short text lines each with a thin gold bar on the left (no number circles, no cards)."""
    for head, h in items:
        if bar:
            box(s, x, y + 0.04, 0.05, h - 0.1, fill=GOLD)
        text(s, x + 0.2, y, w - 0.2, h, head, size=size, color=color, spacing=1.05)
        y += h + gap
    return y


# ---------------------------------------------------------------- part 06: conclusion
def slide23(prs):
    s = new_slide(prs)
    header(s, "Kết luận, hạn chế, hướng phát triển", 7, 23)
    cols = [
        ("Kết luận", [
            ("Bản đồ có trần độ dốc không tự khử được trợ lực thừa; khâu tích phân khử được (3.24), (3.33)", 1.0),
            ("MapPID giảm E_{RMS} của Map 3.5 – 6.5 lần, đạt chỉ tiêu 10 % ở mọi bậc μ; không cần biết μ, không sửa bản đồ", 1.0),
            ("So với PID: êm hơn; sai số bám ngang, tốt hơn hoặc kém hơn tùy kịch bản", 0.7)]),
        ("Hạn chế", [
            ("Một bộ thông số mô phỏng, góc vô-lăng đặt trước; mới chạy ở mức PIL, chưa thử trên xe", 1.0),
            ("Map làm mốc chưa có khối bù ma sát như ECU thương mại", 0.7),
            ("Giới hạn trợ lực T_{a,max} suy từ mô hình, không phải một động cơ cụ thể", 0.7)]),
        ("Hướng phát triển", [
            ("Nhận dạng trên một xe cụ thể, thử trên bàn HIL", 0.7),
            ("Thêm kích thích nhanh hơn 1 s vào CALIB để chỉnh lại nhánh PID", 0.7),
            ("Nhánh PID thích nghi theo tải và hệ số bám", 0.7)]),
    ]
    for i, (head, items) in enumerate(cols):
        x = 0.7 + i * 4.2
        text(s, x, 1.55, 3.9, 0.4, head, size=22, color=NAVY, bold=True)
        line(s, x, 2.05, x + 3.7, 2.05, color=PALE, width=1)
        bullets(s, x, 2.3, 3.8, items, size=16, gap=0.3)
    line(s, 0.7, 6.0, 12.65, 6.0, color=PALE, width=1)
    text(s, 0.7, 6.1, 11.9, 0.5,
         "Mọi kết luận về bộ điều khiển gắn với mô hình xe có góc vô-lăng đặt trước; bộ thông số "
         "mô phỏng không phải của xe Golf VII dùng để đối chiếu.", size=14, color=GREY)
    return s


def slide24(prs):
    s = new_slide(prs, NAVY)
    box(s, 0.8, 2.0, 0.09, 2.2, fill=GOLD)
    text(s, 1.2, 2.0, 11.6, 1.3, "Em xin cảm ơn quý Thầy Cô đã lắng nghe", size=38, color="FFFFFF",
         bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 1.2, 3.4, 11, 0.8, "Kính mời Hội đồng đặt câu hỏi", size=24, color="D6E0F0",
         anchor=MSO_ANCHOR.MIDDLE)
    text(s, 1.2, 5.4, 11.2, 1.0,
         ["Công trình liên quan: M. T. Tram và T. H. Phung,",
          "“Plug-in steering-torque feedback for column electric power steering with a calibrated assist map”,",
          "bản thảo chuẩn bị cho Tạp chí Khoa học và Công nghệ (JSTT), chưa công bố."],
         size=14, color="9DB4D6", spacing=1.25)
    return s


# ---------------------------------------------------------------- part 06: backup slides
def slide25(prs):
    s = new_slide(prs)
    header(s, "Câu hỏi thường gặp", 7, 25)
    backup_tag(s)
    qs = [("Map lệch 26 %: có chọn Map yếu để MapPID đẹp hơn không?", "26"),
          ("MapPID có tốt hơn PID không?", "30"),
          ("Sao không ước lượng hệ số bám μ?", ""),
          ("Mô-men lái mục tiêu lấy từ đâu?", "7"),
          ("Mốc 10 % ở đâu ra?", ""),
          ("Sao tìm trên lưới, không GA, PSO, gradient?", "29"),
          ("Sao chọn theo tích J = R · S?", "29"),
          ("Năm seed có ý nghĩa gì?", ""),
          ("Giữ T_{s} theo mục tiêu có che tín hiệu sắp trượt không?", "32"),
          ("T_{a,max} chỉ 9.8 N·m so với động cơ thật 40 – 95 N·m?", "30"),
          ("Mô hình đã kiểm trên xe thật chưa?", "31"),
          ("Trễ thật trên ECU lớn hơn thì sao?", "30"),
          ("Sao PID, không dùng trượt, LQR, mờ?", "")]
    for k, (q, ref) in enumerate(qs):
        col, row = divmod(k, 7)
        x, y = 0.7 + col * 6.4, 1.55 + row * 0.7
        text(s, x, y, 0.45, 0.55, f"{k + 1}.", size=16, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 0.45, y, 4.55, 0.55, q, size=15, color=INK, anchor=MSO_ANCHOR.MIDDLE,
             spacing=1.0)
        text(s, x + 5.0, y, 0.95, 0.55, f"slide {ref}" if ref else "nói miệng", size=13,
             color=NAVY if ref else GREY, bold=bool(ref), align=R, anchor=MSO_ANCHOR.MIDDLE)
    return s


def slide26(prs):
    s = new_slide(prs)
    header(s, "Vì sao Map lệch 26.2 % trên CALIB", 7, 26)
    backup_tag(s)
    rows = [["Phép chạy lại", "Map", "PID", "MapPID"],
            ["Thiết kế chọn (T_{f} = 2 N·m, giữ 2 s)", "26.2 %", "2.1 %", "1.8 %"],
            ["Ma sát khô bằng 0 (T_{f} = 0)", "6.0 %", "", ""],
            ["Dự báo tĩnh (3.3.4), không ma sát", "5.73 %", "", ""]]
    table(s, 0.7, 1.55, (4.8, 1.3, 1.3, 1.3), rows, size=15, rowh=0.46)
    rows2 = [["Giữ cua 30 km/h, 0.30 g, không nhiễu", "2 s", "3 s", "4 s"],
             ["Độ lệch cửa sổ 1 s cuối, Map", "25.4 %", "11.1 %", "5.9 %"]]
    table(s, 0.7, 3.65, (4.8, 1.3, 1.3, 1.3), rows2, size=15, rowh=0.46)
    rows3 = [["Hệ số làm trơn c (s/rad)", "30", "300", "1000"],
             ["e_{rel,max} của Map", "6.0 %", "56.0 %", "75.7 %"]]
    table(s, 0.7, 4.95, (4.8, 1.3, 1.3, 1.3), rows3, size=15, rowh=0.46)
    text(s, 10.2, 1.55, 2.5, 0.4, "Hằng số thời gian", size=14, color=GREY)
    text(s, 10.2, 1.9, 2.5, 0.5, "cT_{f} / K = 1.4 s", size=22, color=NAVY, bold=True)
    text(s, 10.2, 2.55, 2.5, 2.2,
         ["cùng bậc với đoạn giữ 2 s: 26.2 % là độ lệch quá độ, chưa phải sai lệch xác lập.",
          "PID, MapPID không quá 3.6 % ở mọi c."], size=14, color=INK, spacing=1.2)
    text(s, 0.7, 6.25, 9.0, 0.3, "Mục 4.2.5 của luận văn.", size=12, color=GREY)
    return s


def slide27(prs):
    s = new_slide(prs)
    header(s, "Thông số mô hình (Bảng 3.2)", 7, 27)
    backup_tag(s)
    a = [["Ký hiệu", "Giá trị", "Nguồn"],
         ["K (N·m/rad)", "143.24", "[2]"],
         ["J_{col} (kg·m²)", "0.11", "[2]"],
         ["C_{col} (N·m·s/rad)", "1.35", "[2]"],
         ["T_{f} (N·m)", "2", "[2]"],
         ["c (s/rad)", "100", "chọn"],
         ["n_{st}", "16", "chọn"],
         ["f_{m} (Hz)", "100", "[2]"],
         ["τ_{m} (ms)", "1.592", "tính"],
         ["C, E (Magic Formula)", "1.3; −1", "[18]"],
         ["t_{0} (m)", "0.025", "chọn"],
         ["e_{c} (m)", "0.023", "tính"]]
    b = [["Ký hiệu", "Giá trị", "Nguồn"],
         ["m (kg)", "1573", "[17]"],
         ["I_{z} (kg·m²)", "2873", "[17]"],
         ["l_{f}; l_{r} (m)", "1.1; 1.58", "[17]"],
         ["C_{αf} = C_{αr} (N/rad)", "160 000", "[17]"],
         ["F_{zf} (N)", "9097.46", "tính"],
         ["F_{zr} (N)", "6333.67", "tính"],
         ["g (m/s²)", "9.81", "hằng số"],
         ["e_{c} + t_{0} (m)", "0.048", "chọn"],
         ["Cảm biến Δ, σ, T_{u}", "Bảng 3.1", "[24]–[26]"]]
    table(s, 0.7, 1.5, (2.6, 1.6, 1.4), a, size=14, rowh=0.4)
    table(s, 6.9, 1.5, (2.9, 1.6, 1.5), b, size=14, rowh=0.4)
    text(s, 6.9, 5.75, 5.9, 0.7,
         "“Chọn”: do luận văn chọn. “Tính”: tính từ các thông số khác. Các thông số cột lái lấy từ "
         "nhận dạng trên xe thật của [2].", size=12, color=GREY, spacing=1.15)
    return s


def slide28(prs):
    s = new_slide(prs)
    header(s, "Tham số ba bộ đã chọn (Bảng 4.2)", 7, 28)
    backup_tag(s)
    rows = [["Tham số", "Map", "PID", "MapPID"],
            ["K_{max}", "6.77", "–", "6.77"],
            ["T_{s0} (N·m)", "0.300", "–", "0.300"],
            ["τ_{1,in}; τ_{1,out} (ms)", "29.8; 1.49", "–", "29.8; 1.49"],
            ["τ_{2,in}; τ_{2,out} (ms)", "35.6; 93.6", "–", "35.6; 93.6"],
            ["K_{p}", "–", "2.90", "2.08"],
            ["T_{i} (ms)", "–", "34.2", "24.0"],
            ["T_{d} (ms)", "–", "23.3", "23.3"],
            ["N", "–", "19.3", "14.2"],
            ["K_{i} (s⁻¹)", "–", "84.9", "86.7"],
            ["K_{d} (s)", "–", "0.0677", "0.0485"],
            ["τ_{f} (ms)", "–", "1.21", "1.64"],
            ["K_{aw} (s⁻¹)", "–", "35.4", "42.3"]]
    table(s, 0.7, 1.5, (3.4, 1.6, 1.6, 1.6), rows, size=15, rowh=0.38)
    text(s, 9.2, 1.5, 3.5, 3.2,
         ["Sáu hàng đầu của Map và MapPID trùng nhau: nhánh bản đồ và khâu bù giữ nguyên.",
          "K_{aw} theo (3.30).", "Bốn tham số chỉnh của nhánh PID: K_{p}, T_{i}, T_{d}, N."],
         size=14, color=GREY, spacing=1.3)
    return s


def slide29(prs):
    s = new_slide(prs)
    header(s, "Miền tìm kiếm và cửa sổ CALIB", 7, 29)
    backup_tag(s)
    text(s, 0.7, 1.45, 5.4, 0.3, "Cận tìm kiếm vòng ngoài (Bảng B.1, thang logarit)", size=14, color=GREY)
    a = [["Bộ", "Biến", "Cận dưới", "Cận trên"],
         ["Map", "K_{max}", "1", "30"],
         ["Map", "g_{min}", "1/√2", "1"],
         ["PID, MapPID", "K_{p}", "0.01", "30"],
         ["PID, MapPID", "T_{i} (s)", "0.002", "10"],
         ["PID, MapPID", "T_{d} (s)", "0.020", "0.796"],
         ["PID, MapPID", "N", "8", "20"]]
    table(s, 0.7, 1.85, (1.6, 1.1, 1.3, 1.3), a, size=14, rowh=0.4)
    text(s, 0.7, 4.85, 5.3, 1.2,
         ["Lưới thô rồi mịn, đánh giá lại trên năm seed chung: hàm mục tiêu có điểm gãy "
          "(vùng chết, bão hòa, điều kiện loại cứng).",
          "Chọn theo J = R · S: không phụ thuộc đơn vị, không cần trọng số."],
         size=13, color=GREY, spacing=1.2)
    text(s, 6.9, 1.45, 5.8, 0.3, "Các khối của CALIB (Bảng A.1), 68 cửa sổ chấm điểm", size=14, color=GREY)
    b = [["Khối (km/h)", "Từ – đến (s)", "Mức giữ cua (g)", "Sin", "Cửa sổ"],
         ["20", "2 – 8", "0.10, 0.18", "không", "4"],
         ["30", "11 – 20", "0.10, 0.20, 0.30", "không", "6"],
         ["40", "23 – 38", "0.10, 0.20, 0.30", "có", "8"],
         ["50", "38 – 53", "0.10, 0.20, 0.30", "có", "8"],
         ["60", "53 – 78", "0.10, 0.20, 0.30", "có", "10"],
         ["70", "78 – 93", "0.10, 0.20, 0.30", "có", "8"],
         ["80", "93 – 108", "0.10, 0.20, 0.30", "có", "8"],
         ["90", "108 – 123", "0.10, 0.20, 0.30", "có", "8"],
         ["100", "123 – 138", "0.10, 0.20, 0.30", "có", "8"]]
    table(s, 6.9, 1.85, (1.15, 1.25, 1.85, 0.7, 0.85), b, size=13, rowh=0.4)
    text(s, 6.9, 5.95, 5.8, 0.5, "Khối 60 km/h có thêm hai cửa sổ đổi hệ số bám (μ = 0.8 → 0.35 → 0.8).",
         size=12, color=GREY)
    return s


def slide30(prs):
    s = new_slide(prs)
    header(s, "Giới hạn trợ lực và trễ", 7, 30)
    backup_tag(s)
    text(s, 0.7, 1.45, 5.9, 0.3, "Thay bảng T_{a,max} bằng trần phẳng 40 N·m", size=15, color=NAVY, bold=True)
    a = [["Kết quả", "PID", "MapPID"],
         ["E_{RMS}, STEADY (N·m)", "0.112", "0.112"],
         ["E_{RMS}, SLIP (N·m)", "0.106", "0.104"],
         ["Δ(MapPID, PID), SLIP", "−2.0 ± 1.9 %", ""]]
    table(s, 0.7, 1.9, (3.1, 1.4, 1.4), a, size=14, rowh=0.44)
    text(s, 0.7, 3.85, 5.9, 1.9,
         ["Thứ hạng so với Map không đổi; lợi thế của MapPID so với PID ở SLIP không còn "
          "(thấp hơn ở bốn trên năm seed).",
          "Bảng T_{a,max} của luận văn: 5.7 – 9.8 N·m theo vận tốc; động cơ Nexteer 40 – 95 N·m [28]."],
         size=14, color=INK, spacing=1.25)
    text(s, 7.1, 1.45, 5.6, 0.3, "Trễ", size=15, color=NAVY, bold=True)
    b = [["Trên chip STM32F411", "Map", "PID", "MapPID"],
         ["Tính và chặn, lớn nhất (µs)", "10.6", "6.9", "15.1"],
         ["Tải vi xử lý (%)", "3.6", "3.3", "4.1"],
         ["Nhịp lỡ", "0", "0", "0"]]
    table(s, 7.1, 1.9, (2.9, 0.9, 0.9, 0.95), b, size=13, rowh=0.44)
    text(s, 7.1, 3.85, 5.6, 2.2,
         ["Trễ hiệu dụng của hệ thử 2.1 – 2.8 ms, lớn nhất 6 ms.",
          "MIL một seed, lệnh trễ tới 10 ms: cả ba bộ ổn định, giữ thứ hạng R (ρ_{delay} ≤ 1.45); "
          "khoảng độ ồn S giữa MapPID và PID giãn rõ từ 8 ms."],
         size=14, color=INK, spacing=1.25)
    return s


def slide31(prs):
    s = new_slide(prs)
    header(s, "Đối chiếu với số đo Golf VII", 7, 31)
    backup_tag(s)
    text(s, 0.7, 1.45, 5.4, 0.3, "Hai bộ thông số (Bảng 5.2)", size=14, color=GREY)
    a = [["Thông số", "Của xe (Golf)", "Luận văn"],
         ["m (kg)", "1380", "1573"],
         ["l_{f}; l_{r} (m)", "1.18; 1.45", "1.10; 1.58"],
         ["I_{z} (kg·m²)", "2362", "2873"],
         ["C_{αf} (N/rad)", "64 300", "160 000"],
         ["C_{αr} (N/rad)", "75 700", "160 000"],
         ["μ", "1", "1"]]
    table(s, 0.7, 1.85, (1.9, 1.7, 1.5), a, size=14, rowh=0.42)
    text(s, 0.7, 4.95, 5.2, 0.9,
         "Của xe: m, l_{f}, I_{z} giả định; C_{α} nhận dạng. Độ cứng nhận dạng chỉ bằng 40 % và 47 % của luận văn.",
         size=12, color=GREY, spacing=1.15)
    text(s, 6.6, 1.45, 6.1, 0.3, "NRMSE (%) của a_{y}, trong ngoặc của γ (Bảng 5.3)", size=14, color=GREY)
    b = [["Dải", "Thời lượng (s)", "Của xe", "Luận văn", "Động học"],
         ["< 0.1 g", "2 806", "64.3 (40.5)", "69.8 (48.7)", "94.6 (76.3)"],
         ["0.1 – 0.2 g", "181", "26.7 (12.5)", "44.7 (8.8)", "83.9 (23.9)"],
         ["0.2 – 0.3 g", "35", "14.6 (10.9)", "25.0 (7.1)", "50.1 (19.1)"],
         ["0.3 – 0.4 g", "9", "9.1 (12.1)", "22.1 (9.4)", "45.8 (25.7)"],
         ["0.1 – 0.4 g", "225", "20.6 (11.9)", "35.2 (8.3)", "67.5 (22.5)"]]
    table(s, 6.6, 1.85, (1.25, 1.2, 1.2, 1.2, 1.25), b, size=12, rowh=0.46, hl_rows=(5,))
    text(s, 6.6, 4.8, 6.1, 1.2,
         "Dữ liệu không có mô-men trợ lực, nên chưa đối chiếu được cột lái và T_{r}; "
         "chỉ một xe, đường khô, gia tốc ngang chủ yếu dưới 0.2 g.", size=13, color=INK, spacing=1.2)
    return s


def slide32(prs):
    s = new_slide(prs)
    header(s, "Mặt trái gần giới hạn bám", 7, 32)
    backup_tag(s)
    bullets(s, 0.7, 1.7, 11.5,
            [("Gần giới hạn bám, gia tốc ngang không tăng theo góc lái nữa, nên mô-men mục tiêu đứng yên.", 0.9),
             ("Nhánh PID giữ T_{s} không đổi: tín hiệu vô-lăng nhẹ đi báo sắp trượt có thể bị che (mục 3.2.1, 3.5.2).", 0.9),
             ("Khi μ giảm mà góc lái giữ nguyên thì a_{y} giảm theo, vô-lăng vẫn nhẹ đi.", 0.9),
             ("Luận văn chưa khảo sát vùng này; hướng xử lý: giới hạn biên độ bù hoặc mục tiêu có xét độ bám.", 0.9)],
            size=20, gap=0.2)
    return s


# ---------------------------------------------------------------- speaker script
NOTES = {
    23: ("Kết luận, hạn chế, hướng phát triển (1 phút)",
         "Em xin tóm lại ba điều. Một, bản đồ có độ dốc hữu hạn thì không tự khử được trợ lực thừa, còn khâu tích phân thì khử được. Hai, với cùng một quy trình chọn tham số, MapPID giảm sai số bám của Map từ 3.5 đến 6.5 lần, đạt chỉ tiêu 10 % ở mọi bậc hệ số bám, mà không cần biết hệ số bám và không sửa bản đồ. Ba, so với PID thì MapPID êm hơn, còn sai số bám hơn hay kém tùy kịch bản. Hạn chế lớn nhất là mọi kết quả còn trên một bộ thông số mô phỏng, mới chạy đến mức PIL, chưa thử trên xe; bản đồ làm mốc cũng chưa có khối bù ma sát như ECU thương mại. Hướng tiếp theo là nhận dạng trên một xe cụ thể và thử trên bàn thử phần cứng, thêm kích thích nhanh hơn vào bước hiệu chỉnh, và làm nhánh PID thích nghi theo tải và hệ số bám."),
    24: ("Cảm ơn (10 giây)",
         "Em xin cảm ơn quý Thầy Cô đã lắng nghe, kính mời Hội đồng đặt câu hỏi. Bài báo gửi Tạp chí Khoa học và Công nghệ hiện là bản thảo, chưa công bố."),
    25: ("Dự phòng: câu hỏi thường gặp",
         "Slide này chỉ dùng khi hội đồng hỏi: mỗi câu trỏ tới slide dự phòng có số liệu. Câu trả lời đầy đủ nằm trong file lời nói."),
    26: ("Dự phòng: vì sao Map lệch 26.2 % (câu 1)",
         "Cả ba bộ dùng chung quy trình chọn tham số. Phần lớn 26.2 % là ma sát khô của cột lái: khi bỏ ma sát còn 6.0 %, sát mức 5.73 % của tính toán tĩnh. Hằng số thời gian tắt dần c nhân T_f chia K bằng 1.4 s, cùng bậc với đoạn giữ 2 s, nên đây là độ lệch quá độ: giữ 3 s còn 11.1 %, giữ 4 s còn 5.9 %. Hệ số làm trơn c đổi từ 30 lên 1000 thì độ lệch của Map đi từ 6.0 đến 75.7 %, còn PID và MapPID không quá 3.6 %. Em nói thẳng là Map làm mốc chưa có khối bù ma sát như ECU thương mại."),
    27: ("Dự phòng: thông số mô hình",
         "Bảng 3.2 của luận văn, ghi rõ nguồn. Các thông số cột lái lấy từ nhận dạng trên xe thật của Lee và cộng sự. Hệ số Magic Formula C và E là bộ giả định minh họa; vệt lốp, cánh tay đòn và tỉ số truyền lái do luận văn chọn."),
    28: ("Dự phòng: tham số ba bộ",
         "Bảng 4.2. Sáu hàng đầu của Map và MapPID trùng khít vì MapPID giữ nguyên bản đồ và khâu bù. Nhánh PID chỉ có bốn tham số chỉnh: K_p, T_i, T_d và N; các hệ số còn lại suy từ bốn tham số này."),
    29: ("Dự phòng: miền tìm kiếm và cửa sổ CALIB",
         "Bảng B.1 là cận tìm kiếm, bảng A.1 là các khối của CALIB với 68 cửa sổ chấm điểm. Em dùng lưới vì hàm mục tiêu có điểm gãy, và lưới cho kết quả tái lập được; tích R nhân S không phụ thuộc đơn vị."),
    30: ("Dự phòng: giới hạn trợ lực và trễ (câu 2, 10, 12)",
         "Giới hạn trợ lực của luận văn suy từ nhu cầu giữ cua trên đường khô, 5.7 đến 9.8 N·m, thấp hơn động cơ thật. Với trần phẳng 40 N·m, sai số của PID và MapPID giảm khoảng một nửa, và lợi thế của MapPID so với PID ở SLIP không còn: chênh lệch −2.0 ± 1.9 %. Thứ hạng so với Map không đổi. Về trễ, hệ thử đo được 2.1 đến 2.8 ms; trong mô phỏng một seed, lệnh trễ tới 10 ms cả ba bộ vẫn ổn định, khoảng độ ồn giữa MapPID và PID giãn rõ từ 8 ms. Chip tính một bước lâu nhất 15.1 µs, không lỡ nhịp nào."),
    31: ("Dự phòng: đối chiếu số đo Golf VII (câu 11)",
         "Em chỉ đối chiếu phần lốp và thân xe, với dữ liệu công khai của một xe Golf VII trên đường khô. Mô hình có lốp sai số 20.6 % ở gia tốc ngang, bộ thông số của luận văn 35.2 %, mô hình động học bỏ lốp 67.5 %. Dữ liệu không có mô-men trợ lực nên cột lái và T_r chưa đối chiếu được. Độ cứng lốp nhận dạng chỉ bằng 40 và 47 % bộ thông số luận văn, nên bộ thông số mô phỏng không phải của chiếc xe này."),
    32: ("Dự phòng: mặt trái gần giới hạn bám (câu 9)",
         "Có thể. Gần giới hạn bám, gia tốc ngang không tăng nữa nên mục tiêu đứng yên và nhánh PID giữ tay lái không đổi, tín hiệu vô-lăng nhẹ báo sắp trượt có thể bị che. Luận văn chưa khảo sát vùng này; hướng xử lý là giới hạn biên độ bù hoặc dùng mục tiêu có xét độ bám."),
}

QA = [
    ("Map lệch 26 % có phải do em chọn Map yếu để MapPID trông tốt hơn?",
     "Ba bộ dùng chung quy trình chọn tham số. Không có bộ Map nào trong miền tìm kiếm vừa bền vững vừa giữ cua dưới 10 %, nên mặt full rỗng và Map phải chọn trên mặt safe. Phần lớn 26.2 % là ma sát khô của cột lái: khi T_f = 0 còn 6.0 %, khi giữ 4 s còn 5.9 %. Bỏ ma sát ở cả ba bộ thì MapPID vẫn giảm sai số của Map 2.3 đến 3.5 lần. Map làm mốc chưa có khối bù ma sát như ECU thương mại; luận văn nêu điều này ở mục 6.2. (Slide 26.)"),
    ("Vậy MapPID có tốt hơn PID không?",
     "Không vượt trội nhất quán. MapPID êm hơn PID ở cả ba kịch bản (−8.9, −1.6, −15.1 %). Sai số bám thì ngang ở STEADY, tốt hơn 4.6 % ở SLIP, kém 10.9 % ở WEAVE. Khoảng kém ở WEAVE do K_p nhánh PID nhỏ hơn (2.08 so với 2.90), khi tắt bản đồ vẫn cao hơn PID 13.0 %. Lợi thế ở SLIP gắn với các đoạn chạm giới hạn trợ lực, vì với trần phẳng 40 N·m hai bộ ngang nhau. Ưu điểm thực tế của MapPID là giữ bản đồ đã hiệu chỉnh trên xe và chỉ thêm bốn tham số. (Slide 30.)"),
    ("Sao không ước lượng hệ số bám như các nghiên cứu khác?",
     "Vì mục tiêu là không cần khâu nhận dạng mặt đường. Khâu tích phân khử sai lệch xác lập với mọi μ, theo (3.33)."),
    ("Mô-men lái mục tiêu lấy từ đâu, có đáng tin không?",
     "Từ bảng mô-men vô-lăng người lái ưa thích của Li và Xia [13], có xu hướng khớp số đo trên xe [16]; chỉ cần vận tốc và gia tốc ngang sẵn có trên xe. Hạn chế: bảng tĩnh nhưng dùng làm giá trị đặt tức thời, và gia tốc ngang chịu ảnh hưởng của dốc ngang mặt đường (dốc 2 % tạo khoảng 0.02 g, ứng với T_ref từ 0.24 đến 0.72 N·m). (Slide 7.)"),
    ("Mốc 10 % ở đâu ra?",
     "Từ ngưỡng phân biệt (JND) của Deborne [21]: 10.2 đến 18 % tùy mức mô-men và chiều quay. Luận văn lấy 10 %, thấp hơn mọi giá trị đo. Ngưỡng này đo khi xe đứng yên, nên đây là thước đo định lượng của luận văn, không phải kết luận về cảm giác lái."),
    ("Tại sao dùng tìm kiếm trên lưới mà không dùng GA, PSO, gradient?",
     "Hàm mục tiêu có điểm gãy không khả vi (vùng chết, bão hòa, điều kiện loại cứng), và lưới cho kết quả tái lập được. Em tìm lưới thô rồi mịn, sau đó đánh giá lại trên năm seed chung. (Slide 29.)"),
    ("Tại sao chọn theo tích J = R · S?",
     "Tích không phụ thuộc đơn vị và không cần trọng số tùy ý: giảm 10 % R tương đương giảm 10 % S. Ngưỡng hòa 3 % là lựa chọn của luận văn. (Slide 29.)"),
    ("Năm seed có ý nghĩa gì?",
     "Chỉ thay chuỗi nhiễu cảm biến trên cùng một xe, nên cho biết thứ hạng có ổn định trước nhiễu hay không, không đại diện cho các xe khác. Độ nhạy theo thông số xe được xét riêng ở mục 4.8, với t_0 và e_c."),
    ("Giữ T_s bằng mục tiêu có làm người lái mất cảm giác sắp trượt không?",
     "Có thể, gần giới hạn bám (mục 3.5.2). Khi μ giảm với góc lái giữ nguyên thì gia tốc ngang giảm nên vô-lăng vẫn nhẹ đi theo; nhưng khi lốp cận bão hòa mà đánh thêm lái thì tín hiệu này bị che. Luận văn chưa khảo sát; hướng xử lý là giới hạn biên độ bù hoặc mục tiêu có xét độ bám. (Slide 32.)"),
    ("T_a,max chỉ 9.8 N·m, trong khi động cơ thật 40 đến 95 N·m?",
     "Giới hạn này suy từ nhu cầu đường khô của mô hình, dùng chung cho cả ba bộ. Với trần phẳng 40 N·m, sai số của PID và MapPID giảm khoảng một nửa, và lợi thế của MapPID so với PID ở SLIP không còn. Thứ hạng so với Map không đổi. (Slide 30.)"),
    ("Mô hình đã kiểm tra trên xe thật chưa?",
     "Chỉ phần lốp và thân xe, với dữ liệu công khai Golf VII trên đường khô. Cột lái và T_r chưa đối chiếu được vì dữ liệu không có mô-men trợ lực. Bộ thông số mô phỏng không phải của Golf (độ cứng lốp nhận dạng chỉ bằng 40 và 47 %). (Slide 31.)"),
    ("Trễ thật trên ECU lớn hơn thì sao?",
     "Trên hệ thử đo được 2.1 đến 2.8 ms. Trong mô phỏng một seed, trễ tới 10 ms cả ba bộ vẫn ổn định và giữ thứ hạng R, nhưng khoảng độ ồn giữa MapPID và PID giãn rõ từ 8 ms. Trễ thật trên ECU chạy nhiều tác vụ chưa được thử. (Slide 30.)"),
    ("Tại sao PID mà không dùng điều khiển trượt, LQR, mờ?",
     "Trọng tâm là cấu trúc ghép song song vào bản đồ sẵn có, không phải tối ưu thuật toán phản hồi. PID đã dùng trong vòng mô-men EPS [3, 7], chỉ có bốn tham số và cài lên ECU dễ (tính một bước lâu nhất 15.1 µs trên STM32F411). Thay nhánh PID bằng bộ khác là hướng mở."),
]


def write_script(path, first, last):
    out = ["# 06 Kết luận: lời nói (script thuyết trình)", "",
           "File slide: `06_KetLuan.pptx` (slide 23-24 chính, khoảng 1 phút; slide 25-32 dự phòng, chỉ mở khi được hỏi). "
           "Lời nói cũng nằm trong Notes. Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.", ""]
    for n in range(first, last + 1):
        title, talk = NOTES[n]
        out += [f"## Slide {n}. {title}", "", f"\"{talk}\"", ""]
    out += ["## 13 câu hỏi hội đồng và ý trả lời", "",
            "Số liệu đã đối chiếu với luận văn đã nộp. Số trong ngoặc là slide dự phòng chứa số liệu.", ""]
    for i, (q, a) in enumerate(QA, 1):
        out += [f"{i}. **\"{q}\"**", f"   {a}", ""]
    open(path, "w", encoding="utf-8").write("\n".join(out))


PARTS = {"06": ("06_KetLuan", (slide23, slide24, slide25, slide26, slide27, slide28, slide29,
                              slide30, slide31, slide32), 23)}


def main():
    name, makers, first = PARTS["06"]
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, name, name + ".pptx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in enumerate(makers, first):
        s = make(prs)
        talk = NOTES[number][1]
        if number == 25:
            talk += "\n\n" + "\n".join(f"{i}. {q} {a}" for i, (q, a) in enumerate(QA, 1))
        s.notes_slide.notes_text_frame.text = talk
    prs.save(out)
    write_script(out.replace(".pptx", "_loinoi.md"), first, first + len(makers) - 1)
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
