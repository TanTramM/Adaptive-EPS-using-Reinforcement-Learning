"""Dựng bộ slide bảo vệ vào thuyet_trinh/:
- PPT_main.pptx, PPT_main.pdf, PPT_main_loinoi.md: bản ghép đủ mọi phần;
- NN_<TenPhan>/NN_<TenPhan>.pptx: từng phần, số trang như trong PPT_main.
Usage: python tools/ppt_baove/build_main.py   (PDF xuất bằng soffice nếu có trong PATH, không thì bằng PowerPoint; không có cả hai thì bỏ).
Thêm phần mới: viết part_NN.py có SLIDES và NOTES (cùng thứ tự) rồi thêm vào PARTS."""
import os
import shutil
import subprocess
import uuid

from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn

import part_00
import part_01
import part_02
import part_03
import part_04
from common import TALK, TEMPLATE, first
from explain import EXPLAIN

PARTS = (("00_DatVanDe", "Vấn đề, khảo sát, bài toán", part_00), ("01_PhuongPhap", "Phương pháp", part_01),
         ("02_ThucHien_KetQua", "Thực hiện và kết quả", part_02), ("03_KetLuan", "Kết quả tổng thể, hạn chế, tương lai", part_03),
         ("04_DuPhong", "Dự phòng", part_04))
NAME = "PPT_main"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"


def new_deck():
    prs = Presentation(TEMPLATE)
    prs.core_properties.title = "Bù trợ lực cho hệ thống trợ lực điện cột lái (C-EPS) trong điều kiện mặt đường thay đổi"
    prs.core_properties.author = prs.core_properties.last_modified_by = "Trầm Minh Tân"
    return prs


def add_part(prs, part):
    """Append the slides of one part with their notes; returns the new slides."""
    slides = []
    assert len(part.SLIDES) == len(part.NOTES), part.__name__    # zip(strict=True) needs Python 3.10
    for make, (_, words) in zip(part.SLIDES, part.NOTES):
        slide = make(prs)
        slide.notes_slide.notes_text_frame.text = words
        slides.append(slide)
    return slides


def add_sections(prs, groups):
    """Name the parts as PowerPoint sections (groups: name, slides)."""
    for old in prs.part._element.findall(qn("p:extLst")):
        prs.part._element.remove(old)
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


def export_pdf(path):
    """PDF through PowerPoint itself, so the pages look as they will on the defence screen; skipped without it."""
    try:
        import win32com.client
    except ImportError:
        return
    app = win32com.client.Dispatch("PowerPoint.Application")
    busy = app.Presentations.Count          # the user may have decks open: leave PowerPoint running then
    deck = app.Presentations.Open(path, ReadOnly=True, WithWindow=False)
    deck.SaveAs(os.path.splitext(path)[0] + ".pdf", 32)    # 32: ppSaveAsPDF
    deck.Close()
    if not busy:
        app.Quit()


def main():
    prs, groups, number = new_deck(), [], 1
    talk = ["# Lời nói (script thuyết trình)\n\n"
            f"File slide: `{NAME}.pptx`. Lời nói cũng nằm trong Notes của từng slide. "
            "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình. Phần trong ngoặc kép là lời nói; phần \"Giải thích\" để đọc hiểu, "
            "không đọc ra khi trình bày.\n"]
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
            if number in EXPLAIN:
                talk.append(f"\n**Giải thích, nếu bị hỏi**\n\n{EXPLAIN[number].strip()}\n")
            number += 1
    add_sections(prs, groups)
    out = os.path.join(TALK, NAME + ".pptx")
    prs.save(out)
    with open(os.path.join(TALK, NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("".join(talk))
    print(out, len(prs.slides))
    if shutil.which("soffice"):
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", TALK, out], check=True)
    else:
        export_pdf(out)


if __name__ == "__main__":
    main()
