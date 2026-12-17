import sys, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

L = PP_ALIGN.LEFT; C = PP_ALIGN.CENTER
SCHOOL = "Trường Đại học Bách khoa – ĐHQG-HCM"
T2 = ["Bù trợ lực cho hệ thống trợ lực điện cột lái (C\u2011EPS)", "trong điều kiện mặt đường thay đổi"]
T3 = ["Bù trợ lực cho hệ thống", "trợ lực điện cột lái (C\u2011EPS)", "trong điều kiện mặt đường thay đổi"]
INFO = ["Học viên: Trầm Minh Tân", "Giảng viên hướng dẫn: TS. Phùng Thanh Huy"]
DATE = "Tháng 12 năm 2026"
THANK = "Xin cảm ơn quý Thầy Cô"
ASK = "Kính mời Hội đồng đặt câu hỏi"
rgb = RGBColor.from_string

class Deck:
    def __init__(self, head, body):
        self.p = Presentation(); self.p.slide_width = Inches(13.333); self.p.slide_height = Inches(7.5)
        self.head, self.body = head, body
        # theme fonts, so new text boxes use the same family
        for rel in self.p.slide_master.part.rels.values():
            if rel.reltype.endswith("/theme"):
                part = rel.target_part; root = etree.fromstring(part.blob)
                for tag, f in (("a:majorFont", head), ("a:minorFont", body)):
                    for e in root.iter(qn(tag)):
                        for c in ("a:latin", "a:ea", "a:cs"):
                            e.find(qn(c)).set("typeface", f)
                part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    def slide(self, bg="FFFFFF"):
        s = self.p.slides.add_slide(self.p.slide_layouts[6])
        f = s.background.fill; f.solid(); f.fore_color.rgb = rgb(bg); return s
    def rect(self, s, x, y, w, h, color=None, line=None, lw=1):
        r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        if color: r.fill.solid(); r.fill.fore_color.rgb = rgb(color)
        else: r.fill.background()
        if line: r.line.color.rgb = rgb(line); r.line.width = Pt(lw)
        else: r.line.fill.background()
        st = r._element.find(qn("p:style"))
        if st is not None: r._element.remove(st)   # no theme shadow
    def text(self, s, x, y, w, h, lines, size, color, head=False, bold=False, align=L, anchor=MSO_ANCHOR.TOP, ls=1.1):
        font = self.head if head else self.body
        tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
        tf.word_wrap = True; tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for i, ln in enumerate(lines if isinstance(lines, list) else [lines]):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align; p.line_spacing = ls
            r = p.add_run(); r.text = ln; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = rgb(color)
            rp = r._r.get_or_add_rPr(); rp.set("lang", "vi-VN")
            for tag in ("a:latin", "a:ea", "a:cs", "a:sym"):
                etree.SubElement(rp, qn(tag)).set("typeface", font)

def t01(d):  # white, navy rules
    s = d.slide(); d.rect(s,0,0,13.333,.14,"1F3864")
    d.text(s,1,.8,11,.4,SCHOOL,16,"1F3864"); d.rect(s,1,1.3,11.33,.02,"1F3864")
    d.text(s,1,2.2,11.6,2,T2,34,"1F3864",head=True,bold=True); d.rect(s,1,4.55,2,.04,"A6192E")
    d.text(s,1,4.9,11,1.4,INFO+[DATE],18,"333333",ls=1.3)
    s = d.slide(); d.rect(s,0,0,13.333,.14,"1F3864")
    d.text(s,0,2.6,13.333,1,THANK,44,"1F3864",head=True,bold=True,align=C); d.rect(s,5.67,3.9,2,.04,"A6192E")
    d.text(s,0,4.3,13.333,.6,ASK,22,"333333",align=C)
def t02(d):  # minimal teal
    s = d.slide(); d.rect(s,.9,1.5,1,.08,"0F766E")
    d.text(s,.9,1.9,11.8,2,T2,34,"111827",head=True)
    d.text(s,.9,5,10,1,INFO,18,"374151",ls=1.3); d.text(s,.9,6.6,10,.4,SCHOOL+"  ·  "+DATE,14,"6B7280")
    s = d.slide(); d.rect(s,.9,2.4,1,.08,"0F766E")
    d.text(s,.9,2.9,11,1,THANK,44,"111827",head=True); d.text(s,.9,4.3,11,.6,ASK,22,"374151")
def t03(d):  # navy background, gold
    s = d.slide("0B2545"); d.rect(s,.8,1.7,.09,2.4,"F2A900")
    d.text(s,1.2,1.7,11.6,2.4,T2,34,"FFFFFF",head=True,bold=True,anchor=MSO_ANCHOR.MIDDLE)
    d.text(s,1.2,4.9,10,1,INFO,18,"D6E0F0",ls=1.3); d.text(s,1.2,6.5,10,.4,SCHOOL+"  ·  "+DATE,14,"9DB4D6")
    s = d.slide("0B2545"); d.text(s,0,2.6,13.333,1,THANK,44,"FFFFFF",head=True,bold=True,align=C)
    d.rect(s,6.17,3.9,1,.07,"F2A900"); d.text(s,0,4.3,13.333,.6,ASK,22,"D6E0F0",align=C)
def t04(d):  # left panel
    def panel(s): d.rect(s,0,0,3.6,7.5,"134E4A")
    s = d.slide(); panel(s)
    d.text(s,.5,.8,2.8,1.2,["Đại học Bách khoa","ĐHQG-HCM"],18,"FFFFFF",ls=1.3)
    d.text(s,.5,6.2,2.8,.8,["Luận văn thạc sĩ",DATE],14,"CCE7E4",ls=1.3)
    d.text(s,4.3,1.6,8.5,2.6,T3,34,"134E4A",head=True,bold=True); d.rect(s,4.3,4.6,1.2,.05,"C2410C")
    d.text(s,4.3,5,8.5,1.2,INFO,18,"374151",ls=1.35)
    s = d.slide(); panel(s)
    d.text(s,4.3,2.6,8.5,1,THANK,42,"134E4A",head=True,bold=True); d.rect(s,4.3,3.9,1.2,.05,"C2410C")
    d.text(s,4.3,4.3,8.5,.6,ASK,22,"374151")
def t05(d):  # warm cream
    s = d.slide("F7F3EC"); d.text(s,1,.8,11,.4,SCHOOL,16,"7A5C45"); d.rect(s,1,1.3,11.33,.015,"7A5C45")
    d.text(s,1,2.2,11.6,2,T2,34,"3B2A20",head=True)
    d.text(s,1,5,10,1,INFO,18,"5A4636",ls=1.35); d.text(s,1,6.5,8,.4,DATE,14,"7A5C45")
    s = d.slide("F7F3EC"); d.rect(s,1,1.3,11.33,.015,"7A5C45")
    d.text(s,0,2.7,13.333,1,THANK,44,"3B2A20",head=True,align=C); d.text(s,0,4.3,13.333,.6,ASK,22,"5A4636",align=C)
    d.rect(s,1,6.3,11.33,.015,"7A5C45")
def t06(d):  # top blue band holding the title
    s = d.slide(); d.rect(s,0,0,13.333,4.4,"1D4E89")
    d.text(s,1,.6,11,.4,SCHOOL,16,"CFE0F5"); d.text(s,1,1.6,11.8,2.2,T2,34,"FFFFFF",head=True,bold=True)
    d.text(s,1,5.1,11,1,INFO,19,"1F2937",ls=1.35); d.text(s,1,6.6,8,.4,DATE,14,"6B7280")
    s = d.slide(); d.rect(s,0,0,13.333,4.4,"1D4E89")
    d.text(s,0,1.8,13.333,1,THANK,44,"FFFFFF",head=True,bold=True,align=C); d.text(s,0,5.4,13.333,.6,ASK,24,"1D4E89",align=C)
def t07(d):  # classic thesis cover, centred, double frame
    def frame(s): d.rect(s,.35,.35,12.63,6.8,line="003A70",lw=2.25); d.rect(s,.48,.48,12.37,6.54,line="003A70",lw=.75)
    s = d.slide(); frame(s)
    d.text(s,0,.95,13.333,.9,["ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH","TRƯỜNG ĐẠI HỌC BÁCH KHOA"],17,"003A70",bold=True,align=C,ls=1.2)
    d.text(s,0,2.35,13.333,.4,"LUẬN VĂN THẠC SĨ",18,"A6192E",align=C)
    d.text(s,.8,2.95,11.73,1.6,T2,32,"003A70",head=True,bold=True,align=C)
    d.text(s,0,5,13.333,1,INFO,18,"222222",align=C,ls=1.3); d.text(s,0,6.4,13.333,.4,DATE,14,"444444",align=C)
    s = d.slide(); frame(s)
    d.text(s,0,2.7,13.333,1,THANK,44,"003A70",head=True,bold=True,align=C); d.text(s,0,4.2,13.333,.6,ASK,22,"222222",align=C)
def t08(d):  # bottom band
    def band(s): d.rect(s,0,6.3,13.333,1.2,"0369A1"); d.rect(s,0,6.22,13.333,.08,"F59E0B")
    s = d.slide(); band(s); d.text(s,1,1.3,11.8,2.2,T2,34,"0C2D48",head=True)
    d.text(s,1,4.2,11,1,INFO,19,"374151",ls=1.35); d.text(s,1,6.72,11,.4,SCHOOL+"  ·  "+DATE,16,"FFFFFF")
    s = d.slide(); band(s); d.text(s,0,2.2,13.333,1,THANK,46,"0C2D48",head=True,align=C)
    d.text(s,0,3.8,13.333,.6,ASK,22,"374151",align=C)
def t09(d):  # charcoal, orange
    s = d.slide("202124"); d.text(s,1,.8,11,.4,SCHOOL,16,"A0A4AA")
    d.text(s,1,2.1,11.8,2,T2,34,"FFFFFF",head=True); d.rect(s,1,4.4,11.33,.025,"E8710A")
    d.text(s,1,5,10,1,INFO,18,"D5D8DC",ls=1.35); d.text(s,1,6.6,8,.4,DATE,14,"A0A4AA")
    s = d.slide("202124"); d.text(s,1,2.6,11,1,THANK,44,"FFFFFF",head=True); d.rect(s,1,3.95,11.33,.025,"E8710A")
    d.text(s,1,4.4,11,.6,ASK,22,"E8710A")
def t10(d):  # light grey, red corner block
    s = d.slide("F4F4F5"); d.rect(s,0,0,.45,2.6,"9B1C1C"); d.rect(s,0,0,2.6,.45,"9B1C1C")
    d.text(s,1.3,1.2,11,.4,SCHOOL,16,"52525B"); d.text(s,1.3,2.3,11.6,2,T2,32,"18181B",head=True,bold=True)
    d.text(s,1.3,4.8,10,1,INFO,18,"3F3F46",ls=1.35); d.text(s,1.3,6.5,8,.4,DATE,14,"71717A")
    s = d.slide("F4F4F5"); d.rect(s,12.88,4.9,.45,2.6,"9B1C1C"); d.rect(s,10.73,7.05,2.6,.45,"9B1C1C")
    d.text(s,0,2.6,13.333,1,THANK,42,"18181B",head=True,bold=True,align=C); d.text(s,0,4.2,13.333,.6,ASK,22,"9B1C1C",align=C)

def t11(d):  # deep red, gold bar
    s = d.slide("6B0F1A"); d.rect(s,.8,1.7,.09,2.4,"E9B949")
    d.text(s,1.2,1.7,11.6,2.4,T2,34,"FFFFFF",head=True,bold=True,anchor=MSO_ANCHOR.MIDDLE)
    d.text(s,1.2,4.9,10,1,INFO,18,"FBE9E7",ls=1.3); d.text(s,1.2,6.5,10,.4,SCHOOL+"  ·  "+DATE,14,"E9B949")
    s = d.slide("6B0F1A"); d.text(s,0,2.6,13.333,1,THANK,44,"FFFFFF",head=True,bold=True,align=C)
    d.rect(s,6.17,3.9,1,.07,"E9B949"); d.text(s,0,4.3,13.333,.6,ASK,22,"FBE9E7",align=C)
def t12(d):  # dark earth brown, cream and gold
    s = d.slide("3B2414"); d.text(s,1,.8,11,.4,SCHOOL,16,"E0B35A"); d.rect(s,1,1.3,11.33,.02,"E0B35A")
    d.text(s,1,2.2,11.6,2,T2,34,"FFF6E3",head=True)
    d.text(s,1,5,10,1,INFO,18,"EAD9BC",ls=1.35); d.text(s,1,6.4,8,.4,DATE,14,"E0B35A")
    s = d.slide("3B2414"); d.rect(s,1,1.3,11.33,.02,"E0B35A")
    d.text(s,0,2.7,13.333,1,THANK,44,"FFF6E3",head=True,align=C); d.text(s,0,4.3,13.333,.6,ASK,22,"E0B35A",align=C)
    d.rect(s,1,6.3,11.33,.02,"E0B35A")
def t13(d):  # red top band on white
    s = d.slide(); d.rect(s,0,0,13.333,4.4,"8E1B1B"); d.rect(s,0,4.4,13.333,.09,"E9B949")
    d.text(s,1,.6,11,.4,SCHOOL,16,"FBE9E7"); d.text(s,1,1.6,11.8,2.2,T2,34,"FFFFFF",head=True,bold=True)
    d.text(s,1,5.1,11,1,INFO,19,"1F2937",ls=1.35); d.text(s,1,6.6,8,.4,DATE,14,"6B7280")
    s = d.slide(); d.rect(s,0,0,13.333,4.4,"8E1B1B"); d.rect(s,0,4.4,13.333,.09,"E9B949")
    d.text(s,0,1.8,13.333,1,THANK,44,"FFFFFF",head=True,bold=True,align=C); d.text(s,0,5.4,13.333,.6,ASK,24,"8E1B1B",align=C)
def t14(d):  # thesis cover on deep red, gold frame
    def frame(s): d.rect(s,.35,.35,12.63,6.8,line="E9B949",lw=2.25); d.rect(s,.48,.48,12.37,6.54,line="E9B949",lw=.75)
    s = d.slide("5C0A12"); frame(s)
    d.text(s,0,.95,13.333,.9,["ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH","TRƯỜNG ĐẠI HỌC BÁCH KHOA"],17,"F6E3AE",bold=True,align=C,ls=1.2)
    d.text(s,0,2.35,13.333,.4,"LUẬN VĂN THẠC SĨ",18,"E9B949",align=C)
    d.text(s,.8,2.95,11.73,1.6,T2,32,"FFFFFF",head=True,bold=True,align=C)
    d.text(s,0,5,13.333,1,INFO,18,"FFFFFF",align=C,ls=1.3); d.text(s,0,6.4,13.333,.4,DATE,14,"F6E3AE",align=C)
    s = d.slide("5C0A12"); frame(s)
    d.text(s,0,2.7,13.333,1,THANK,44,"FFFFFF",head=True,bold=True,align=C); d.text(s,0,4.2,13.333,.6,ASK,22,"E9B949",align=C)
def t15(d):  # dark plum, orange
    s = d.slide("32163F"); d.text(s,1,.8,11,.4,SCHOOL,16,"C9B3D6")
    d.text(s,1,2.1,11.8,2,T2,34,"FFFFFF",head=True); d.rect(s,1,4.4,11.33,.04,"F28C28")
    d.text(s,1,5,10,1,INFO,18,"E9DDF0",ls=1.35); d.text(s,1,6.5,8,.4,DATE,14,"C9B3D6")
    s = d.slide("32163F"); d.text(s,1,2.6,11,1,THANK,44,"FFFFFF",head=True); d.rect(s,1,3.95,11.33,.04,"F28C28")
    d.text(s,1,4.4,11,.6,ASK,22,"F28C28")

THEMES = [("01_TrangNavy","Cambria","Calibri",t01),("02_ToiGian","Segoe UI Semibold","Segoe UI",t02),
 ("03_NenNavy","Calibri","Calibri",t03),("04_DaiTrai","Cambria","Arial",t04),("05_Kem","Palatino Linotype","Palatino Linotype",t05),
 ("06_BangTren","Arial","Arial",t06),("07_BiaLuanVan","Times New Roman","Times New Roman",t07),("08_BangDay","Calibri Light","Calibri",t08),
 ("09_XamThan","Segoe UI Light","Segoe UI",t09),("10_GocDo","Tahoma","Tahoma",t10),
 ("11_DoDo","Cambria","Calibri",t11),("12_NauDat","Palatino Linotype","Palatino Linotype",t12),("13_BangDo","Arial","Arial",t13),
 ("14_BiaDo","Times New Roman","Times New Roman",t14),("15_TimMan","Segoe UI Semibold","Segoe UI",t15)]
d = Deck("Calibri", "Calibri")
for k, (name, h, b, fn) in enumerate(THEMES, 1):
    d.head, d.body = h, b
    first = len(d.p.slides)
    fn(d)
    fonts = h if h == b else f"{h} + {b}"
    for s in list(d.p.slides)[first:]:
        d.rect(s, .12, 7.14, 4.2, .28, "FFFFFF", line="999999")
        tb_font, d.body = d.body, "Arial"
        d.text(s, .22, 7.19, 4.1, .2, f"Phương án {k:02d}: {fonts}", 11, "333333")
        d.body = tb_font
d.p.save(sys.argv[1])
print(len(d.p.slides))
