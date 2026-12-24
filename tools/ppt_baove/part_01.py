# Build part 01 (plant model: slides 7-8) of the defence deck. Usage: python part_01.py [out.pptx]
# Same layout as part_00.py; order follows FLOW_BaoVe.md. Notes and 01_MoHinh_loinoi.md come from NOTES below.
import os
import sys

from pptx import Presentation
from pptx.util import Inches

from build_v3 import DRAFT, GREY, L, NAVY, PALE, R, TALK, box, line, text
from part_00 import LEFT, RED, RIGHT, block, bullets, head, label, page

NAME = "01_MoHinh"
FIRST = 7

NOTES = {
    7: ("Mô hình đối tượng",
        "Để so các bộ điều khiển, em cần một chiếc xe mô phỏng. Mô hình gồm ba khối nối thành vòng: cột lái, lốp và "
        "thân xe. Người lái xoay vô-lăng thì cột lái quay, bánh trước bẻ góc, lốp sinh lực ngang và xe vào cua. "
        "Đường màu đỏ là đường mà mặt đường tác động lên tay người lái: hệ số bám chỉ đi vào khối lốp, làm mô-men "
        "phản lực thay đổi, rồi truyền ngược lên cột lái. Bộ điều khiển không đo được hệ số bám, nó chỉ biết mô-men "
        "trên cột lái, vận tốc và gia tốc ngang. Góc vô-lăng được cho trước, em chưa mô hình hóa phản xạ của "
        "người lái. Phần quan trọng nhất là khối lốp, em xin nói kỹ hơn."),
    8: ("Lốp và mô-men phản lực mặt đường",
        "Mô-men phản lực bằng lực ngang ở bánh trước nhân với cánh tay đòn, rồi chia cho tỉ số truyền lái. Đường trơn "
        "làm giảm cả hai. Một là lốp bám kém nên lực ngang lớn nhất tạo được nhỏ đi. Hai là lực ngang không đặt "
        "đúng tâm vết tiếp xúc mà lệch về phía sau một đoạn, gọi là vệt lốp. Lốp trượt nhiều thì đoạn này ngắn lại, "
        "như hình dưới so với hình trên, và đường càng trơn thì nó ngắn lại càng nhanh. Trong ví dụ này xe vẫn giữ cùng một "
        "khúc cua nên lực ngang không đổi, phần giảm là do cánh tay đòn ngắn đi, khoảng 14 %. "
        "Vậy bản đồ trợ lực xử lý lượng giảm này thế nào, em xin sang phần bộ điều khiển."),
}


def slide7(prs):
    s = page(prs, "Mô hình đối tượng", 2, 7)
    top, mid, bottom, low = 1.98, 2.4, 2.82, 3.36
    for x, w, name in [(2.35, 2.3, "Cột lái"), (5.95, 2.5, "Lốp"), (9.75, 1.95, "Thân xe")]:
        block(s, x, top, w, bottom - top, name, size=18)
    # inputs of the column
    label(s, LEFT, 1.98, 0.9, 0.36, "góc lái θ_{1}", size=16, align=L)
    line(s, 1.75, 2.16, 2.35, 2.16, arrow=True)
    label(s, LEFT, 2.46, 0.98, 0.36, "trợ lực T_{a}", size=16, align=L)
    line(s, 1.75, 2.64, 2.35, 2.64, arrow=True)
    # column -> tyre -> body
    line(s, 4.65, mid, 5.95, mid, arrow=True)
    label(s, 4.8, mid - 0.38, 0.9, 0.34, "θ_{2}", size=16)
    line(s, 8.45, mid, 9.75, mid, arrow=True)
    label(s, 8.5, mid - 0.38, 1.1, 0.34, "F_{yf}, F_{yr}", size=16)
    line(s, 11.7, mid, 12.2, mid, arrow=True)
    label(s, 12.22, mid - 0.18, 0.36, 0.36, "a_{y}", size=16)
    # speed to tyre and body
    label(s, 8.0, 1.3, 1.6, 0.34, "vận tốc v", size=16, math=True, align=L)
    line(s, 7.85, 1.36, 7.85, top, arrow=True)
    line(s, 7.85, 1.68, 10.72, 1.68)
    line(s, 10.72, 1.68, 10.72, top, arrow=True)
    # yaw rate and sideslip back to the tyre
    line(s, 10.72, bottom, 10.72, low)
    line(s, 10.72, low, 7.85, low)
    line(s, 7.85, low, 7.85, bottom, arrow=True)
    label(s, 8.6, low - 0.36, 1.3, 0.34, "β, γ", size=16, math=True)
    # path of the friction coefficient up to the driver's hand
    label(s, 4.45, 1.3, 1.93, 0.34, "hệ số bám μ", size=16, color=RED, bold=True, align=R, math=True)
    line(s, 6.5, 1.36, 6.5, top, color=RED, width=2, arrow=True)
    line(s, 6.5, bottom, 6.5, low, color=RED, width=2)
    line(s, 6.5, low, 4.1, low, color=RED, width=2)
    line(s, 4.1, low, 4.1, bottom, color=RED, width=2, arrow=True)
    label(s, 4.15, low + 0.02, 2.4, 0.34, "phản lực T_{r}", size=16, color=RED, bold=True)
    line(s, 2.85, bottom, 2.85, low + 0.2, color=RED, width=2, arrow=True)
    label(s, LEFT, low - 0.2, 2.0, 0.36, "tay lái cảm nhận T_{s}", size=16, color=RED, bold=True, align=L)

    line(s, LEFT, 3.86, RIGHT, 3.86, color=PALE, width=0.75)
    w = 3.72
    columns = [("Cột lái",
                ["J_{col} · d²θ_{2}/dt² = T_{s} + T_{a} − T_{r}", "        − C_{col} · dθ_{2}/dt − T_{f} · tanh(c · dθ_{2}/dt)"],
                ["T_{s} = K(θ_{1} − θ_{2}): đại lượng cảm biến đo",
                 "Thông số nhận dạng trên xe thật [2]; dễ dao động, tỉ số cản chỉ 0.17"]),
               ("Lốp",
                ["F_{y} = D · sin{C · arctan[B · α", "        − E(B · α − arctan(B · α))]},  D = μ · F_{z}"],
                ["Magic Formula: lực ngang tăng theo góc trượt α rồi bão hòa",
                 "Khối duy nhất nhận hệ số bám μ"]),
               ("Thân xe",
                ["m · a_{y} = F_{yf} + F_{yr}", "I_{z} · dγ/dt = l_{f} · F_{yf} − l_{r} · F_{yr}"],
                ["Mô hình xe đạp hai bậc tự do: chuyển động ngang β và quay γ",
                 "Vận tốc dọc không đổi, gia tốc ngang đến 0.4 g"])]
    for i, (name, eq, items) in enumerate(columns):
        x = LEFT + i * (w + 0.335)
        head(s, x, 3.98, w, name)
        text(s, x, 4.36, w + 0.2, 0.62, eq, size=14, color=NAVY, spacing=1.05, math=True)
        bullets(s, x, 5.06, w, 1.15, items, math=True)
    text(s, LEFT, 6.3, RIGHT - LEFT, 0.5,
         ["Bộ điều khiển chỉ nhận T_{s}, v và a_{y} qua cảm biến có nhiễu, không đo μ. Động cơ trợ lực là khâu quán tính bậc nhất, "
          "băng thông 100 Hz.", "Góc vô-lăng được cho trước, không mô hình hóa người lái."],
         size=14, color=GREY, spacing=1.0, math=True)
    return s


def slide8(prs):
    s = page(prs, "Lốp và mô-men phản lực mặt đường", 2, 8)
    # panels (b) and (c) of figure 2.3
    pic = s.shapes.add_picture(os.path.join(DRAFT, "ch2", "Hinh_2_3_Vet_lop.png"), 0, 0)
    pic.crop_left = 0.405
    w = 5.3
    pic.left, pic.top, pic.width = Inches(LEFT - 0.05), Inches(1.4), Inches(w)
    pic.height = Inches(w * 1530 / (2850 * (1 - pic.crop_left)))
    text(s, LEFT, 6.3, 5.4, 0.5, ["Vết tiếp xúc nhìn từ trên. A: trục quay đứng của bánh, P: tâm vết tiếp xúc.",
                                  "Hình 2.3 của đề án, không theo tỉ lệ."], size=12, color=GREY, spacing=1.0)

    x = 6.55
    w = RIGHT - x
    head(s, x, 1.4, w, "Mô-men phản lực quy về trục lái")
    label(s, x, 1.78, w, 0.55, "T_{r}  =  F_{yf} · (e_{c} + t_{p}) / n_{st}", size=24, color=NAVY, align=L)
    text(s, x, 2.38, w, 0.3, "F_{yf}: lực ngang cầu trước;  e_{c} + t_{p}: cánh tay đòn;  n_{st}: tỉ số truyền lái", size=14,
         color=GREY)
    line(s, x, 2.8, RIGHT, 2.8, color=PALE, width=0.75)

    head(s, x, 2.92, w, "Đường trơn làm giảm T_{r} theo hai cách")
    bullets(s, x, 3.32, w, 1.5,
            ["Lực ngang lớn nhất tỉ lệ với hệ số bám: D = μ · F_{z}",
             "Vệt lốp t_{p} co ngắn khi lốp trượt, đường càng trơn thì co càng nhanh; phần cơ khí e_{c} không đổi"], math=True)
    line(s, x, 4.6, RIGHT, 4.6, color=PALE, width=0.75)

    head(s, x, 4.72, w, "Ví dụ: 60 km/h, giữ cua 0.3 g")
    full = 3.75
    for y, mu, value in [(5.14, "μ = 0.8", 7.64), (5.58, "μ = 0.35", 6.59)]:
        dry = value > 7
        label(s, x, y, 1.0, 0.34, mu, size=16, align=L, math=True)
        box(s, x + 1.05, y, full * value / 7.64, 0.34, fill=NAVY if dry else RED)
        label(s, x + 1.13, y, 2.6, 0.34, "T_{r} = %.2f N·m" % value, size=16, color="FFFFFF", align=L)
    label(s, x + 1.05 + full + 0.1, 5.58, 1.1, 0.34, "−13.7 %", size=16, color=RED, bold=True, align=L)
    text(s, x, 6.08, w, 0.6, "Cùng 0.3 g nên lực ngang bằng nhau: phần giảm này là do cánh tay đòn ngắn lại.", size=16,
         spacing=1.0)
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, NAME, NAME + ".pptx")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in enumerate((slide7, slide8), FIRST):
        make(prs).notes_slide.notes_text_frame.text = NOTES[number][1]
    prs.save(out)
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("# 01 Mô hình hệ thống: lời nói (script thuyết trình)\n\n"
                f"File slide: `{NAME}.pptx` (slide 7-8). Lời nói cũng nằm trong Notes của từng slide. "
                "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.\n")
        for number, (title, talk) in NOTES.items():
            f.write(f'\n## Slide {number}. {title}\n\n"{talk}"\n')
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
