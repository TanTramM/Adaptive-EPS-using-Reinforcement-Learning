"""Dựng bộ slide bảo vệ vào thuyet_trinh/:
- PPT_main.pptx, PPT_main.pdf, PPT_main_loinoi.md: bản ghép đủ mọi phần;
- NN_<TenPhan>/NN_<TenPhan>.pptx: từng phần, số trang như trong PPT_main.
Usage: python tools/ppt_baove/build_main.py   (PDF cần soffice trong PATH; không có thì chỉ ghi pptx và lời nói).
Thêm phần mới: viết part_NN.py có SLIDES và NOTES (cùng thứ tự) rồi thêm vào PARTS."""
import os
import shutil
import subprocess
import uuid

from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Inches

import part_00
import part_01
import part_02
import part_03
import part_04
import part_05
import part_06
import part_07
from common import TALK, first

PARTS = (("00_DatVanDe_DeXuat", "Vấn đề và đề xuất", part_00), ("01_MoHinh", "Mô hình", part_01),
         ("02_BoDieuKhien", "Bộ điều khiển", part_02), ("03_HieuChinh", "Hiệu chỉnh", part_03),
         ("04_DanhGia", "Đánh giá", part_04), ("05_ThuNghiem", "Thử nghiệm", part_05),
         ("06_KetLuan", "Kết luận", part_06), ("07_PhuLuc", "Phụ lục", part_07))
NAME = "PPT_main"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"


def new_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    return prs


def add_part(prs, part):
    """Append the slides of one part with their notes; returns the new slides."""
    slides = []
    for make, (_, words) in zip(part.SLIDES, part.NOTES, strict=True):
        slide = make(prs)
        slide.notes_slide.notes_text_frame.text = words
        slides.append(slide)
    if hasattr(part, "link_index"):
        part.link_index(slides)
    return slides


def add_sections(prs, groups):
    """Name the parts as PowerPoint sections (groups: name, slides)."""
    ext = etree.SubElement(etree.SubElement(prs.part._element, qn("p:extLst")), qn("p:ext"))
    ext.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    sections = etree.SubElement(ext, "{%s}sectionLst" % NS_P14, nsmap={"p14": NS_P14})
    for name, slides in groups:
        node = etree.SubElement(sections, "{%s}section" % NS_P14)
        node.set("name", name)
        node.set("id", "{%s}" % str(uuid.uuid5(uuid.NAMESPACE_URL, name)).upper())
        ids = etree.SubElement(node, "{%s}sldIdLst" % NS_P14)
        for slide in slides:
            etree.SubElement(ids, "{%s}sldId" % NS_P14).set("id", str(slide.slide_id))


def main():
    prs, groups, number = new_deck(), [], 1
    talk = ["# Lời nói (script thuyết trình)\n\n"
            f"File slide: `{NAME}.pptx`. Lời nói cũng nằm trong Notes của từng slide. "
            "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.\n"]
    for folder, name, part in PARTS:
        first["slide"] = 1
        groups.append((name, add_part(prs, part)))
        single = new_deck()
        first["slide"] = number
        add_part(single, part)
        os.makedirs(os.path.join(TALK, folder), exist_ok=True)
        single.save(os.path.join(TALK, folder, folder + ".pptx"))
        talk.append(f"\n# {name}\n")
        for title, words in part.NOTES:
            talk.append(f'\n## Slide {number}. {title}\n\n"{words}"\n')
            number += 1
    add_sections(prs, groups)
    out = os.path.join(TALK, NAME + ".pptx")
    prs.save(out)
    with open(os.path.join(TALK, NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("".join(talk))
    print(out, len(prs.slides))
    if shutil.which("soffice"):
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", TALK, out], check=True)


if __name__ == "__main__":
    main()
