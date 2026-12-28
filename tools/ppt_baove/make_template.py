"""Rút gọn template 16:9 của Trường Đại học Bách khoa thành assets/template_hcmut.pptx (chỉ cần chạy lại khi trường đổi mẫu).
Tải mẫu ở hcmut.edu.vn, trang Nhận diện thương hiệu, file "PP temple size 16-9 HCMUT.pptx".
Usage: python tools/ppt_baove/make_template.py <file mẫu>
Giữ hai bố cục: bìa (nền sáng, hai logo) và nội dung (nền trắng, một logo Bách khoa); tên trường đổi sang tiếng Việt."""
import copy
import io
import os
import sys

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Inches

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "template_hcmut.pptx")
SCHOOL = ("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH", "TRƯỜNG ĐẠI HỌC BÁCH KHOA")


def background(holder, blob, width=1920):
    """Use a picture (scaled down to `width` pixels) as the background of a layout or master."""
    im = Image.open(io.BytesIO(blob)).convert("RGB")
    im.thumbnail((width, width))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    buf.seek(0)
    _, rid = holder.part.get_or_add_image_part(buf)
    csld = holder._element.cSld
    if csld.bg is not None:
        csld.remove(csld.bg)
    bg = etree.fromstring(
        '<p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:bgPr>'
        f'<a:blipFill dpi="0" rotWithShape="1"><a:blip r:embed="{rid}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch>'
        '</a:blipFill><a:effectLst/></p:bgPr></p:bg>')
    csld.insert(0, bg)


def background_blob(holder):
    blip = holder._element.cSld.bg.find(".//" + qn("a:blip"))
    return holder.part.related_part(blip.get(qn("r:embed"))).blob


def main():
    prs = Presentation(sys.argv[1])
    slides = list(prs.slides)
    layouts = {l.name: l for l in prs.slide_layouts}
    cover, content = layouts["2_Title Slide"], layouts["Title Only"]
    cover_bg, content_bg = background_blob(cover), background_blob(slides[3])    # slide 4 of the sample: one logo
    logos = [(shp.image.blob, shp.left, shp.top, shp.width, shp.height) for shp in slides[0].shapes if shp.shape_type == 13]

    ids = prs.slides._sldIdLst
    for node in list(ids):
        prs.part.drop_rel(node.rId)
        ids.remove(node)
    for name, layout in layouts.items():
        if layout not in (cover, content):
            prs.slide_layouts.remove(layout)

    master = prs.slide_master
    old = [r for r, rel in master.part.rels.items() if rel.reltype.endswith("/image")]
    background(master, content_bg)
    for rid in old:
        master.part.drop_rel(rid)
    for shp in list(master.shapes):
        if not shp.is_placeholder:                 # grey vignette, hides the white page
            shp._element.getparent().remove(shp._element)

    old = [r for r, rel in cover.part.rels.items() if rel.reltype.endswith("/image")]
    background(cover, cover_bg)
    for rid in old:
        cover.part.drop_rel(rid)
    tree = cover.shapes._spTree
    for n, (blob, x, y, w, h) in enumerate(logos):
        # LayoutShapes has no add_picture: build the element from a scratch slide of the same file
        scratch = Presentation()
        pic = copy.deepcopy(scratch.slides.add_slide(scratch.slide_layouts[6]).shapes.add_picture(io.BytesIO(blob), x, y, w, h)._element)
        _, rid = cover.part.get_or_add_image_part(io.BytesIO(blob))
        pic.find(".//" + qn("a:blip")).set(qn("r:embed"), rid)
        pic.find(".//" + qn("p:cNvPr")).set("id", str(80 + n))
        tree.append(pic)
    for shp in cover.placeholders:
        if shp.placeholder_format.type == 4:       # subtitle: names are plain text boxes on the slide
            shp._element.getparent().remove(shp._element)
    for shp in cover.shapes:
        if shp.name == "TextBox 6":
            shp.left, shp.width = Inches(2.67), Inches(8.0)
            for p, value in zip(shp.text_frame.paragraphs, SCHOOL):
                p.runs[0].text = value
                for r in p.runs[1:]:
                    r._r.getparent().remove(r._r)

    # content page: title at the top, faded pattern behind the text
    for shp in list(content.placeholders):
        if shp.placeholder_format.type == 1:
            shp.left, shp.top, shp.width, shp.height = Inches(0.75), Inches(0.5), Inches(11.83), Inches(0.65)
        else:
            shp._element.getparent().remove(shp._element)
    for n, (y, w, h) in enumerate(((0, prs.slide_width, Inches(6.7)), (Inches(6.7), Inches(12.45), Inches(0.8)))):    # not over the logo
        content.shapes._spTree.insert(2, veil(90 + n, y, w, h))
    cover._element.cSld.set("name", "Bìa")
    content._element.cSld.set("name", "Nội dung")
    prs.save(OUT)


def veil(number, y, w, h):
    """Half-transparent white rectangle that fades the pattern behind the text."""
    return etree.fromstring(
        '<p:sp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
        f'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvSpPr><p:cNvPr id="{number}" name="Nen mo {number}"/><p:cNvSpPr/>'
        f'<p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="{y}"/>'
        f'<a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        '<a:solidFill><a:srgbClr val="FFFFFF"><a:alpha val="72000"/></a:srgbClr></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
        '<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="vi-VN"/></a:p></p:txBody></p:sp>')


if __name__ == "__main__":
    main()
