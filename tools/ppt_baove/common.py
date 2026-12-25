# Shared helpers and colours of the defence deck.
import os

from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

import mathtext

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DRAFT = os.path.join(ROOT, "Documents", "Thesis", "viet", "draft")
TALK = os.path.join(ROOT, "Documents", "Thesis", "viet", "thuyet_trinh")
ASSETS = os.path.join(HERE, "assets")
TEMPLATE = os.path.join(ASSETS, "template_hcmut.pptx")    # made by make_template.py from the official file

NAVY, INK, GREY, PALE = "1F3864", "222222", "5F6875", "C9CED6"    # NAVY: title colour of the template
RED, SOFT = "A6192E", "DDE3EB"
MAP, PID, MAPPID = "0072BD", "D95319", "77AC30"
BUILD = {"Map": MAP, "PID": PID, "MapPID": MAPPID}    # controller colours, as in the MATLAB figures
FONT = "Calibri"
L, C, R = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
MID = MSO_ANCHOR.MIDDLE
LEFT, RIGHT, BOTTOM = 0.75, 12.58, 6.75
first = {"slide": 1}    # deck number of the first slide in the file being built (set by build_main.py)

rgb = RGBColor.from_string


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
         anchor=MSO_ANCHOR.TOP, spacing=1.1, math=False):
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
            mathtext.add_runs(p, seg[0], size, seg[1], seg[2], italic, style_run, math)
    return shp


# ---------------------------------------------------------------- pages
def layout(prs, name):
    return next(l for l in prs.slide_layouts if l.name == name)


def set_title(s, rows, size, align=L):
    tf = s.shapes.title.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MID
    for i, row in enumerate(rows):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment, p.line_spacing = align, 1.05
        mathtext.add_runs(p, row, size, NAVY, True, False, style_run)


def page(prs, title, step):
    """Content page of the school template. step: part of the story, shown in small type above the title."""
    s = prs.slides.add_slide(layout(prs, "Nội dung"))
    text(s, LEFT, 0.27, 8, 0.26, step, size=14, color=GREY)
    set_title(s, [title], 30)
    text(s, 6.17, 7.0, 1.0, 0.26, str(first["slide"] + len(prs.slides) - 1), size=12, color=GREY, align=C)
    return s


# ---------------------------------------------------------------- blocks of text
def label(s, x, y, w, h, value, size=18, color=INK, bold=False, align=C, spacing=1.0, math=False):
    return text(s, x, y, w, h, value, size=size, color=color, bold=bold, align=align, anchor=MID,
                spacing=spacing, math=math)


def head(s, x, y, w, value):
    return text(s, x, y, w, 0.34, value, size=17, color=NAVY, bold=True, math=True)


def bullets(s, x, y, w, h, items, size=16, math=True):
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


def summing(s, cx, cy, r=0.2):
    box(s, cx - r, cy - r, 2 * r, 2 * r, fill="FFFFFF", line=INK, lw=1.5, kind=MSO_SHAPE.OVAL)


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
    assert y < BOTTOM + 0.05, y


def table(s, y, widths, rows, pitch=0.36, size=16, x0=LEFT, head_pitch=None, center=()):
    """Plain table: navy rules above and below, pale rules between rows; the first row is the header.
    center: columns whose cells are centred (numbers). A cell named Map, PID or MapPID gets the colour
    of that controller."""
    x1 = x0 + sum(widths)
    line(s, x0, y, x1, y, color=NAVY, width=1.25)
    for i, row in enumerate(rows):
        x, h = x0, head_pitch or pitch if i == 0 else pitch
        for k, (w, cell) in enumerate(zip(widths, row)):
            named = isinstance(cell, str) and cell in BUILD
            label(s, x + 0.05, y, w - 0.1, h, cell, size=size, bold=i == 0 or named,
                  color=BUILD[cell] if named else NAVY if i == 0 else INK, align=C if k in center else L, math=True)
            x += w
        y += h
        end = i == len(rows) - 1
        line(s, x0, y, x1, y, color=NAVY if end or i == 0 else PALE, width=1.25 if end or i == 0 else 0.75)
    assert y < BOTTOM + 0.05, y
    return y


# ---------------------------------------------------------------- figures
def caption(s, x, y, w, value):
    text(s, x, y, w, 0.25, value, size=12, color=GREY, align=C)


def picture(s, name, x, y, w):
    return s.shapes.add_picture(os.path.join(ASSETS, name), Inches(x), Inches(y), width=Inches(w))


def thesis_figure(s, folder, name, x, y, w, top=0.0, left=0.0, right=0.0):
    """Figure of the thesis scaled to width w; top, left, right: fractions cut away. Returns the height in inches."""
    pic = s.shapes.add_picture(os.path.join(DRAFT, folder, name), Inches(x), Inches(y))
    h = w * pic.height * (1 - top) / (pic.width * (1 - left - right))
    pic.crop_top, pic.crop_left, pic.crop_right = top, left, right
    pic.width, pic.height = Inches(w), Inches(h)
    return h
