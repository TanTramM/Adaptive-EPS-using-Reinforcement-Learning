"""Dựng bộ slide bảo vệ duy nhất: thuyet_trinh/PPT_main.pptx, PPT_main.pdf, PPT_main_loinoi.md.
Usage: python tools/ppt_baove/build_main.py   (PDF cần soffice trong PATH; không có thì chỉ ghi pptx và lời nói).
Thêm phần mới: viết part_NN.py có SLIDES và NOTES rồi thêm vào PARTS."""
import os
import shutil
import subprocess

from pptx import Presentation
from pptx.util import Inches

import part_00
import part_01
import part_02
from common import TALK

PARTS = (part_00, part_01, part_02)
NAME = "PPT_main"


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    talk = ["# Lời nói (script thuyết trình)\n\n"
            f"File slide: `{NAME}.pptx`. Lời nói cũng nằm trong Notes của từng slide. "
            "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.\n"]
    number = 0
    for part in PARTS:
        for make in part.SLIDES:
            number += 1
            title, words = part.NOTES[number]
            make(prs).notes_slide.notes_text_frame.text = words
            talk.append(f'\n## Slide {number}. {title}\n\n"{words}"\n')
    out = os.path.join(TALK, NAME + ".pptx")
    prs.save(out)
    with open(os.path.join(TALK, NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("".join(talk))
    print(out, len(prs.slides))
    if shutil.which("soffice"):
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", TALK, out], check=True)


if __name__ == "__main__":
    main()
