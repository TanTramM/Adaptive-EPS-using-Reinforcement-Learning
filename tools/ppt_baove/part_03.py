# Part 03 (Hiệu chỉnh, slides 12-15) of the defence deck. Helpers copied from build_v3.py (do not edit that file).
# Usage: python part_03.py [out.pptx]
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
            pieces = re.split(r"([_^])\{(.*?)\}", seg[0])
            for k in range(0, len(pieces), 3):
                for j, piece in enumerate(pieces[k:k + 3]):
                    if j == 1 or not piece:
                        continue
                    run = p.add_run()
                    run.text = piece
                    style_run(run, size, seg[1], seg[2], italic)
                    if j == 2:
                        run._r.get_or_add_rPr().set("baseline", "-25000" if pieces[k + 1] == "_" else "30000")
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
NAME, FIRST = "03_HieuChinh", 12

TALK_TEXT = {
    12: ("Quy trình hiệu chỉnh và kịch bản CALIB (1 phút)",
         "Cả ba bộ đi qua cùng một quy trình. Em quét tham số trên lưới, loại nhanh những bộ không ổn định bằng "
         "mô hình tuyến tính hóa, rồi mô phỏng những bộ còn lại trên một kịch bản hiệu chỉnh tên là CALIB, mỗi bộ "
         "chạy năm chuỗi nhiễu. Từ đó lập mặt Pareto giữa sai số bám và độ ồn, thử thêm nhiễu loạn, và chọn một "
         "điểm theo cùng một quy tắc. Tham số khóa xong mới đem đánh giá trên các kịch bản khác hẳn, với chuỗi nhiễu "
         "khác hẳn. Map có hai biến chỉnh, PID và MapPID mỗi bộ bốn biến; ở MapPID bản đồ lấy nguyên của Map, chỉ "
         "chỉnh nhánh PID. CALIB dài 140 s, gồm chín khối vận tốc từ 20 đến 100 km/h. Trong mỗi khối có các bậc "
         "giữ cua từ 0.1 đến 0.3 g, từ 40 km/h có thêm đánh lái hình sin chu kỳ 2 s và 1 s, và ở 60 km/h có một bậc "
         "hệ số bám giảm từ 0.8 xuống 0.35 rồi trở lại. Tổng cộng 68 cửa sổ chấm điểm, chia thành ba nhóm: giữ cua, "
         "lái liên tục và đổi mặt đường. Kịch bản này chỉ dùng để chọn tham số, không dùng để chấm kết quả cuối."),
    13: ("Chỉ tiêu và ràng buộc (1 phút)",
         "Có hai chỉ tiêu ngược nhau. R là sai số bám tính theo phần trăm mục tiêu, cho từng nhóm static, dyn và mu, "
         "rồi gộp bằng trung bình nhân. Em dùng trung bình nhân vì nhóm mu chỉ dài 4 s so với 87 s của nhóm dyn; nếu "
         "cộng thì nhóm mu gần như không có tiếng nói. S là độ ồn, tức phần mô-men trợ lực dao động nhanh hơn 5 Hz, "
         "phần mà người lái cảm thấy như rung. Độ lợi cao thì bám tốt nhưng ồn hơn. Ngoài ra bộ tham số phải giữ cua "
         "lệch không quá 10 %, cùng mốc với chỉ tiêu đánh giá. Về ràng buộc có ba lớp: điều kiện cấu trúc, ổn định "
         "trên 68 mô hình tuyến tính hóa với dự trữ pha tối thiểu 30 độ và dự trữ độ lợi tối thiểu 2, và một phép thử "
         "phi tuyến là nhân đôi độ lợi động cơ hoặc thêm 1 ms trễ, trong đó sai số R không được tăng quá hai lần."),
    14: ("Mặt Pareto và điểm chọn (50 giây)",
         "Trên hình, mỗi chấm là một bộ tham số đã mô phỏng. Mặt safe chỉ có các điều kiện ổn định, mặt full thêm "
         "điều kiện giữ cua 10 %. Em chọn trên mặt full theo tích R nhân S nhỏ nhất, vòng tròn đen trên hình. Em dùng "
         "tích vì nó không phụ thuộc đơn vị và không cần đặt trọng số: giảm R 10 % có giá trị như giảm S 10 %. Bảng "
         "bên phải cho thấy một điều quan trọng: Map có 17 bộ giữ cua đạt 10 %, nhưng cả 17 đều trượt phép thử phi "
         "tuyến, nên mặt full của Map rỗng và Map phải chọn trên mặt safe. PID và MapPID thì có 31 và 22 điểm trên "
         "mặt full."),
    15: ("Tham số chọn được và vì sao Map lệch 26.2 % (1 phút 10 giây)",
         "Sau khi chọn, MapPID có sai số bám nhỏ nhất, Map êm nhất nhưng lệch giữ cua tới 26.2 %. Con số này lớn hơn "
         "nhiều so với 5.73 % mà phân tích tĩnh dự báo, nên em chạy thêm để tìm nguyên nhân. Bỏ ma sát khô thì còn "
         "6 %, sát mức tĩnh. Kéo dài đoạn giữ cua từ 2 s lên 4 s thì cũng về 5.9 %. Nghĩa là ma sát khô làm cột lái "
         "hồi về cân bằng chậm, hằng số thời gian khoảng 1.4 s, ngang với đoạn giữ 2 s, nên lúc đo thì Map chưa kịp "
         "về. Phần do bản đồ chỉ khoảng 6 %, dưới ngưỡng 10 %. PID và MapPID có khâu tích phân nên tự bù ma sát mà "
         "không cần biết trước giá trị của nó. Em cũng lưu ý T_d của hai bộ phản hồi nằm sát cận dưới 20 ms của miền "
         "tìm, nên kết quả phụ thuộc có điều kiện vào biên này."),
}


def table(s, x, y, widths, rows, size=14, row_h=0.34, head_color=GREY, bold_first=False,
          aligns=None, rules=()):
    """Plain table: top and bottom rules in navy, light rules between rows, header row in grey.
    rules: row indexes (after the header) that get a navy rule above them."""
    total = sum(widths)
    line(s, x, y, x + total, y, color=NAVY, width=1.25)
    for i, row in enumerate(rows):
        xx = x
        for j, cell in enumerate(row):
            al = (aligns[j] if aligns else (L if j == 0 else C))
            text(s, xx + 0.05, y + i * row_h, widths[j] - 0.1, row_h, cell, size=size,
                 color=head_color if i == 0 else INK, bold=(bold_first and j == 0 and i > 0),
                 align=al, anchor=MSO_ANCHOR.MIDDLE)
            xx += widths[j]
        last = i == len(rows) - 1
        if i + 1 in rules:
            line(s, x, y + (i + 1) * row_h, x + total, y + (i + 1) * row_h, color=NAVY, width=1.0)
        else:
            line(s, x, y + (i + 1) * row_h, x + total, y + (i + 1) * row_h,
                 color=NAVY if last else PALE, width=1.25 if last else 1)
    return y + len(rows) * row_h


def slide12(prs):
    s = new_slide(prs)
    header(s, "Quy trình hiệu chỉnh và kịch bản CALIB", 4, 12)
    steps = [["Lưới", "tham số"], ["Sàng lọc", "tuyến tính"], ["Mô phỏng", "CALIB, 5 seed"],
             ["Mặt Pareto", "(R, S)"], ["Thử", "nhiễu loạn"], ["Chọn", "J = R · S"],
             ["Khóa", "tham số"], ["Đánh giá,", "kịch bản mới"]]
    w, gap, x0, y, h = 1.3, 0.2, 0.7, 1.55, 0.85
    for i, label in enumerate(steps):
        x = x0 + i * (w + gap)
        block(s, x, y, w, h, label, color=NAVY if i < 7 else GOLD, size=13)
        if i < 7:
            line(s, x + w + 0.01, y + h / 2, x + w + gap - 0.01, y + h / 2, color=NAVY, width=1.25,
                 arrow=True)
    text(s, 0.7, 2.65, 11.9, 0.35,
         "Biến chỉnh: Map có K_{max}, g_{min}; PID và MapPID có K_{p}, T_{i}, T_{d}, N (MapPID giữ nguyên bản đồ của Map).",
         size=15, color=INK)
    text(s, 0.7, 3.05, 11.9, 0.3, "Seed chọn tham số 99990 – 99994, seed đánh giá 99995 – 99999.",
         size=14, color=GREY)

    text(s, 0.7, 3.65, 8, 0.3, "CALIB: 140 s, chín khối vận tốc 20 – 100 km/h, 68 cửa sổ chấm điểm (Bảng 4.1)",
         size=15, color=NAVY, bold=True)
    rows = [("Kích thích", "Điều kiện danh định", "Số cửa sổ", "Nhóm"),
            ("Bậc, phần giữ", "0.10, 0.20, 0.30 g ở 30 – 100 km/h (20 km/h: 0.10, 0.18 g)", "26", "static"),
            ("Bậc, phần vào", "2 s đầu của mỗi mức", "26", "dyn"),
            ("Lái liên tục", "từ 40 km/h: chu kỳ 2 s ở 0.30 g, chu kỳ 1 s ở 0.15 g", "14", "dyn"),
            ("Đổi hệ số bám", "60 km/h, 0.30 g, μ = 0.8 → 0.35 → 0.8", "2", "mu")]
    table(s, 0.7, 4.1, (2.2, 6.9, 1.4, 1.4), rows, size=15, row_h=0.46, aligns=(L, L, C, C))
    return s


def slide13(prs):
    s = new_slide(prs)
    header(s, "Chỉ tiêu và ràng buộc", 4, 13)
    text(s, 0.7, 1.45, 6.0, 0.3, "Chỉ tiêu", size=17, color=NAVY, bold=True)
    items = [("Sai số bám của nhóm g (4.1)", "R_{g} = 100 · RMS_{g}(e_{T}) / mean_{g}|T_{ref}|"),
             ("Gộp ba nhóm, mỗi R_{g} chặn dưới 1 % (4.2)", "R = (R_{static} · R_{dyn} · R_{mu})^{1/3}"),
             ("Độ ồn: phần T_{a} trên 5 Hz (4.4)", "S = RMS(T_{a} − T_{a,LP})"),
             ("Giữ cua, 26 cửa sổ static, xấu nhất trong 5 seed (4.5), (4.7)", "e_{rel,max} ≤ 10 %")]
    for i, (lab, f) in enumerate(items):
        y = 1.9 + i * 1.12
        text(s, 0.7, y, 6.0, 0.3, lab, size=13, color=GREY)
        text(s, 0.7, y + 0.34, 6.0, 0.45, f, size=19, color=NAVY)

    line(s, 6.95, 1.5, 6.95, 6.3, color=PALE, width=1)
    text(s, 7.2, 1.45, 5.4, 0.3, "Ràng buộc", size=17, color=NAVY, bold=True)
    cons = [("Cấu trúc", ["T_{d} < T_{i}", "khâu lọc giữ biên độ ≥ 1/√2 ở chu kỳ 0.5 s"]),
            ("Tuyến tính hóa", ["68 điểm làm việc, 17 vận tốc", "dự trữ pha ≥ 30°, dự trữ độ lợi ≥ 2"]),
            ("Phi tuyến (4.8)", ["độ lợi động cơ × 2, hoặc thêm 1 ms trễ", "R tăng không quá 2 lần"])]
    for i, (head, lines_) in enumerate(cons):
        y = 1.9 + i * 1.5
        box(s, 7.2, y + 0.04, 0.07, 1.1, fill=GOLD)
        text(s, 7.45, y, 5.1, 0.3, head, size=15, color=GREY)
        text(s, 7.45, y + 0.38, 5.1, 0.8, lines_, size=17, color=INK, spacing=1.2)
    return s


def slide14(prs):
    s = new_slide(prs)
    header(s, "Mặt Pareto và điểm chọn", 4, 14)
    fig = os.path.join(DRAFT, "ch4", "Hinh_4_3_Pareto.png")
    wf = 6.5
    s.shapes.add_picture(fig, Inches(0.7), Inches(1.45), width=Inches(wf))
    text(s, 0.7, 1.45 + wf * 1019 / 1343 + 0.06, wf, 0.22,
         "Hình 4.1 của luận văn: R, S là trung bình năm seed; vòng tròn đen là điểm chọn",
         size=10, color=GREY)

    x0 = 7.6
    text(s, x0, 1.55, 5.0, 0.3, "Quy tắc chọn (4.9)", size=15, color=GREY)
    text(s, x0, 1.95, 5.0, 0.5, "J = R · S → min", size=26, color=NAVY)
    text(s, x0, 2.65, 5.0, 0.7,
         ["Chọn trên mặt full; mặt full rỗng thì lùi về mặt safe.",
          "Không phụ thuộc đơn vị, không cần trọng số."], size=14, color=GREY, spacing=1.2)
    text(s, x0, 3.65, 5.0, 0.3, "Số ứng viên (Bảng B.2)", size=15, color=GREY)
    rows = [("Bộ", "Qua giữ cua 10 %", "Mặt safe", "Mặt full"),
            ("Map", "17", "58", "0"),
            ("PID", "99", "44", "31"),
            ("MapPID", "142", "33", "22")]
    table(s, x0, 4.0, (1.2, 1.8, 1.0, 1.0), rows, size=15, row_h=0.42)
    text(s, x0, 5.85, 5.0, 0.7, "17 bộ của Map qua ngưỡng giữ cua đều trượt phép thử phi tuyến nên Map chọn trên mặt safe.",
         size=15, color=INK, spacing=1.15)
    return s


def slide15(prs):
    s = new_slide(prs)
    header(s, "Tham số chọn được", 4, 15)
    text(s, 0.7, 1.45, 6.4, 0.3, "Bảng 4.2 và 4.3 rút gọn (CALIB, trung bình 5 seed)", size=14, color=GREY)
    rows = [("", "Map", "PID", "MapPID"),
            ("K_{max}", "6.77", "–", "6.77"),
            ("K_{p}", "–", "2.90", "2.08"),
            ("T_{i} (ms)", "–", "34.2", "24.0"),
            ("T_{d} (ms)", "–", "23.3", "23.3"),
            ("N", "–", "19.3", "14.2"),
            ("R (%)", "12.1", "3.22", "2.53"),
            ("S (N·m)", "0.440", "0.778", "0.795"),
            ("J (% · N·m)", "5.31", "2.51", "2.01"),
            ("e_{rel,max} (%)", "26.2", "2.09", "1.81"),
            ("Mặt chọn", "safe", "full", "full")]
    table(s, 0.7, 1.85, (2.2, 1.4, 1.4, 1.4), rows, size=15, row_h=0.4, rules=(6,))

    x0 = 7.6
    text(s, x0, 1.45, 5.0, 0.55, "Vì sao Map lệch 26.2 % khi giữ cua (mục 4.2.5)", size=15, color=NAVY, bold=True)
    rows2 = [("Phép chạy Map", "Độ lệch"),
             ("Phân tích tĩnh, bỏ ma sát khô", "5.73 %"),
             ("CALIB, giữ 2 s, có ma sát khô", "26.2 %"),
             ("CALIB, T_{f} = 0", "6.01 %"),
             ("30 km/h, 0.30 g, giữ 2 s", "25.4 %"),
             ("giữ 3 s", "11.1 %"),
             ("giữ 4 s", "5.9 %")]
    table(s, x0, 2.1, (3.7, 1.3), rows2, size=15, row_h=0.4, aligns=(L, C), rules=(4,))
    text(s, x0, 5.1, 5.0, 1.4,
         ["Ma sát khô làm cột lái hồi về cân bằng chậm, c T_{f} / K = 1.4 s, ngang đoạn giữ 2 s: đó là độ lệch quá độ.",
          "PID và MapPID có khâu tích phân nên tự bù."],
         size=14, color=GREY, spacing=1.2)
    text(s, 0.7, 6.35, 6.4, 0.3, "T_{d} của PID và MapPID sát cận dưới 20 ms của miền tìm.", size=12, color=GREY)
    return s


MAKERS = (slide12, slide13, slide14, slide15)


def write_script(path):
    out = ["# 03 Hiệu chỉnh: lời nói (script thuyết trình)", "",
           "File slide: `03_HieuChinh.pptx` (slide 12-15, khoảng 4 phút). Thứ tự: quy trình và CALIB → chỉ tiêu "
           "và ràng buộc → mặt Pareto → tham số chọn được và độ lệch 26.2 % của Map. Lời nói cũng nằm trong Notes. "
           "Tập nói: giữ đúng con số, đổi câu chữ theo cách nói của mình.", ""]
    for n in sorted(TALK_TEXT):
        title, body = TALK_TEXT[n]
        out += [f"## Slide {n}. {title}", "", f'"{body}"', ""]
    open(path, "w", encoding="utf-8").write("\n".join(out))


def main():
    base = os.path.join(TALK, NAME)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(base, NAME + ".pptx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in enumerate(MAKERS, FIRST):
        s = make(prs)
        s.notes_slide.notes_text_frame.text = TALK_TEXT[number][1]
    prs.save(out)
    write_script(os.path.join(os.path.dirname(out), NAME + "_loinoi.md"))
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
