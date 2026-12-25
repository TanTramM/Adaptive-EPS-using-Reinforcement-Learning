"""Ghép các phần đã dựng theo kiểu mới thành một bộ: thuyet_trinh/99_BaoVe_Full/99_BaoVe_Full.pptx (+ pdf).
Usage: python merge_parts.py [00 01 ...]   (mặc định là DONE; soffice sinh pdf sau đó). Copy hình, biểu đồ, Notes, nền, hình khối."""
import copy
import glob
import io
import os
import sys

from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.parts.chart import ChartPart
from pptx.parts.embeddedpackage import EmbeddedXlsxPart

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TALK = os.path.join(ROOT, "Documents", "Thesis", "viet", "thuyet_trinh")
OUT = os.path.join(TALK, "99_BaoVe_Full", "99_BaoVe_Full.pptx")
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
DONE = ["00", "01", "02"]    # phần đã dựng theo bố cục mới; dựng xong phần nào thì thêm vào


def copy_chart(part, package):
    """Chép biểu đồ gốc (kèm bảng Excel nhúng) sang file ghép."""
    new = ChartPart.load(package.next_partname(ChartPart.partname_template), part.content_type, package, part.blob)
    xlsx = part.chart_workbook.xlsx_part
    if xlsx is not None:
        rid = new.relate_to(EmbeddedXlsxPart.new(xlsx.blob, package), RT.PACKAGE)
        new._element.find(qn("c:externalData")).set(qn("r:id"), rid)
    return new


def main():
    files = [glob.glob(os.path.join(TALK, p + "_*", p + "_*.pptx"))[0] for p in sys.argv[1:] or DONE]
    dest = Presentation(files[0])
    n = len(dest.slides)
    for f in files[1:]:
        for s in Presentation(f).slides:
            d = dest.slides.add_slide(dest.slide_layouts[6])
            src_c, dst_c = s._element.find(qn("p:cSld")), d._element.find(qn("p:cSld"))
            bg = src_c.find(qn("p:bg"))
            if bg is not None:
                dst_c.insert(0, copy.deepcopy(bg))
            for sh in list(d.shapes._spTree):
                if sh.tag in (qn("p:sp"), qn("p:pic"), qn("p:cxnSp"), qn("p:grpSp"), qn("p:graphicFrame")):
                    d.shapes._spTree.remove(sh)
            for el in s.shapes._spTree:
                if el.tag in (qn("p:sp"), qn("p:pic"), qn("p:cxnSp"), qn("p:grpSp"), qn("p:graphicFrame")):
                    d.shapes._spTree.append(copy.deepcopy(el))
            for rel in s.part.rels.values():
                if rel.reltype.endswith("/image"):
                    _, new_id = d.part.get_or_add_image_part(io.BytesIO(rel.target_part.blob))
                    for node in d._element.iter():
                        for k, v in list(node.attrib.items()):
                            if k == "{%s}embed" % R and v == rel.rId:
                                node.set(k, "TMP" + new_id)
            for node in d._element.iter(qn("c:chart")):
                chart = copy_chart(s.part.related_part(node.get(qn("r:id"))), d.part.package)
                node.set(qn("r:id"), d.part.relate_to(chart, RT.CHART))
            for node in d._element.iter():
                v = node.attrib.get("{%s}embed" % R)
                if v and v.startswith("TMP"):
                    node.set("{%s}embed" % R, v[3:])
            if s.has_notes_slide:
                d.notes_slide.notes_text_frame.text = s.notes_slide.notes_text_frame.text
            n += 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    dest.save(OUT)
    print(OUT, len(dest.slides))


main()
