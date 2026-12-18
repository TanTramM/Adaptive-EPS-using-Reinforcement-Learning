# Test slide: so sánh các cách viết chỉ số dưới. Usage: python test_chiso_duoi.py
# Output: Documents/Thesis/viet/thuyet_trinh/test/test_chiso_duoi.pptx
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v3 as b
from pptx import Presentation
from pptx.util import Inches

OUT = os.path.join(b.TALK, "test", "test_chiso_duoi.pptx")
FORMULAS = [
    "T_{a,cal} = T_{r}(μ = 0.8) − T_{ref}",
    "u_{PID,ss} = T_{r}(v, a_{y}, μ) − T_{ref} − M(v, T_{ref})",
]
# (nhãn, hệ số cỡ chỉ số, chỉ số đậm, chữ cái chính nghiêng)
# PowerPoint tự thu chỉ số còn khoảng 2/3 cỡ, nên hệ số 1.0 là cách đang dùng (chỉ số ~0.67)
VARIANTS = [
    ("0. Hiện tại: chỉ số tự thu 2/3", 1.0, False, False),
    ("1. A: bù cỡ ×1.15 (chỉ số ~0.77)", 1.15, False, False),
    ("2. A+B: ×1.15 và chỉ số đậm", 1.15, True, False),
    ("3. A mạnh hơn: ×1.30 (chỉ số ~0.87)", 1.30, False, False),
    ("4. C: chữ cái nghiêng, chỉ số đứng, ×1.15", 1.15, False, True),
]


def formula(s, x, y, w, text, size, k, sub_bold, italic):
    shp = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(0.6))
    tf = shp.text_frame
    tf.word_wrap = True
    for m in (tf.margin_left, tf.margin_right, tf.margin_top, tf.margin_bottom):
        pass
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    for i, piece in enumerate(re.split(r"_\{(.*?)\}", text)):
        if not piece:
            continue
        if i % 2:
            r = p.add_run(); r.text = piece
            b.style_run(r, size * k, b.INK, sub_bold, False)
            r._r.get_or_add_rPr().set("baseline", "-25000")
        elif italic:
            for j, seg in enumerate(re.split(r"([A-Za-zμ]+)", piece)):
                if not seg:
                    continue
                r = p.add_run(); r.text = seg
                # chữ cái nghiêng, trừ tên hàm/viết tắt nhiều chữ không nằm trong ví dụ này
                b.style_run(r, size, b.INK, False, j % 2 == 1)
        else:
            r = p.add_run(); r.text = piece
            b.style_run(r, size, b.INK, False, False)


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    s = b.new_slide(prs)
    b.text(s, 0.7, 0.42, 11.9, 0.62, "Thử nghiệm: cách viết chỉ số dưới", size=32, color=b.NAVY, bold=True)
    b.box(s, 0.7, 1.14, 0.9, 0.06, fill=b.GOLD)
    y = 1.55
    for label, k, bold, ital in VARIANTS:
        b.text(s, 0.7, y, 3.6, 0.9, label, size=13, color=b.GREY)
        formula(s, 4.4, y - 0.08, 8.3, FORMULAS[0], 22, k, bold, ital)
        formula(s, 4.4, y + 0.38, 8.3, FORMULAS[1], 22, k, bold, ital)
        b.line(s, 0.7, y + 0.95, 12.6, y + 0.95, color=b.PALE, width=0.75)
        y += 1.05
    b.text(s, 0.7, 6.9, 12, 0.3, "Mở bằng PowerPoint thật để chọn; bản PDF do LibreOffice thu chỉ số khác PowerPoint.", size=12, color=b.GREY)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print(OUT)


main()
