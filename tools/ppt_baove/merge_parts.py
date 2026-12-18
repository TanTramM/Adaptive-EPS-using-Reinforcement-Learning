"""Ghép các phần 00-06 thành một bộ: thuyet_trinh/99_BaoVe_Full/99_BaoVe_Full.pptx (+ pdf).
Usage: python merge_parts.py   (soffice sinh pdf sau đó). Chỉ copy hình, Notes, nền, hình khối."""
import copy
import glob
import io
import os

from pptx import Presentation
from pptx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TALK = os.path.join(ROOT, "Documents", "Thesis", "viet", "thuyet_trinh")
OUT = os.path.join(TALK, "99_BaoVe_Full", "99_BaoVe_Full.pptx")
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def main():
    files = sorted(glob.glob(os.path.join(TALK, "0?_*", "0?_*.pptx")))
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
