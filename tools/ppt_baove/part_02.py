# Part 02 (slides 8-11, "Bộ điều khiển"): own builder so other parts can be built in parallel.
# Usage: python part_02.py   -> writes thuyet_trinh/02_BoDieuKhien/02_BoDieuKhien.pptx and _loinoi.md
# Helpers come from build_v3.py (not edited). Notes are read from the plan; slide 11 adds one sentence.
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_v3 import *  # noqa: F401,F403
import build_v3 as b

NAME, FIRST = "02_BoDieuKhien", 8
EXTRA = {11: " Tóm lại ở trạng thái xác lập: khi μ giảm, Map lệch ΔT_s = ΔT_r chia (1 + độ dốc trung bình), "
              "còn PID và MapPID cho độ lệch bằng 0 (Bảng 3.3 của luận văn)."}


def row3(s, y, head, formula, sub, last=False):
    """One step of a list: name, formula, one grey line; a thin rule below, no bold label."""
    text(s, 7.3, y, 5.4, 0.3, head, size=15, color=GREY)
    text(s, 7.3, y + 0.34, 5.4, 0.42, formula, size=20, color=NAVY)
    text(s, 7.3, y + 0.82, 5.4, 0.55, sub, size=13, color=GREY)
    if not last:
        line(s, 7.3, y + 1.45, 12.65, y + 1.45, color=PALE, width=1)


def slide08(prs):
    s = new_slide(prs)
    header(s, "Map: dựng bản đồ từ đường khô", 3, 8)
    fig = os.path.join(DRAFT, "ch3", "Hinh_3_3_Map_60.png")
    s.shapes.add_picture(fig, Inches(0.7), Inches(1.45), height=Inches(4.95))
    text(s, 0.7, 6.45, 6.0, 0.22, "Hình 3.3 của luận văn, tại 60 km/h", size=10, color=GREY)
    row3(s, 1.5, "Tính ngược trên đường khô (3.19)", "T_{a,cal} = T_{r}(μ = 0.8) − T_{ref}",
         "tay lái đúng mục tiêu thì động cơ cấp phần còn lại")
    row3(s, 3.1, "Vùng chết và trần độ dốc (3.20)", "T_{s0} = 0.3 N·m,   K_{max} = 6.77",
         "độ dốc tự nhiên 7.87 – 16.22: vòng kín dao động, khuếch đại nhiễu")
    row3(s, 4.7, "Khâu bù sớm – trễ pha (3.22)", "τ_{out} · dy/dt + y = τ_{in} · dx/dt + x",
         "độ lợi tĩnh bằng 1, không đổi bản đồ ở xác lập", last=True)
    return s


def slide09(prs):
    s = new_slide(prs)
    header(s, "Vì sao Map không khử được trợ lực thừa", 3, 9)
    x0 = 0.7
    text(s, x0, 1.5, 5.8, 0.3, "Hiệu hai trạng thái cân bằng của Map (3.24)", size=15, color=GREY)
    equation(s, x0, 1.9, 5.8, 0.8,
             [msub("ΔT", "s"), mrun(" = ", True), mfrac([msub("ΔT", "r")], [mrun("(1 + s)", True)])],
             "", size=28, color=NAVY, align="left")
    text(s, x0, 2.85, 5.8, 0.7,
         ["s: độ dốc trung bình của bản đồ giữa hai trạng thái, 0 ≤ s ≤ K_{max}.",
          "Đường trơn thì ΔT_{r} < 0, nên T_{s} luôn giảm ít nhất |ΔT_{r}| / (1 + K_{max})."],
         size=14, color=GREY, spacing=1.2)
    line(s, x0, 3.85, 6.5, 3.85, color=PALE, width=1)
    text(s, x0, 4.0, 5.8, 0.3, "Ví dụ 60 km/h, 0.3 g, μ từ 0.8 xuống 0.35", size=15, color=GREY)
    rows = [("ΔT_{r}", "−1.047 N·m", "(−13.7 %)"),
            ("Bản đồ bù", "85 %", ""),
            ("ΔT_{s}", "−0.158 N·m", "(−5.6 % mục tiêu)")]
    for i, (a, v, c) in enumerate(rows):
        y = 4.45 + i * 0.5
        text(s, x0, y, 1.9, 0.4, a, size=18, color=INK, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x0 + 1.9, y, 1.9, 0.4, v, size=18, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x0 + 3.8, y, 2.2, 0.4, c, size=14, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x0, 6.1, 5.8, 0.4, "Nâng K_{max} để giảm thêm thì vướng ổn định và nhiễu.", size=15,
         color=INK)
    fig = os.path.join(DRAFT, "ch3", "Hinh_3_4_Ts_static_Map.png")
    s.shapes.add_picture(fig, Inches(7.0), Inches(1.5), width=Inches(5.6))  # 5.6 x 4.25 in
    text(s, 7.0, 5.85, 5.6, 0.22, "Hình 3.4 của luận văn: T_{s} xác lập của Map ở ba hệ số bám",
         size=10, color=GREY, align=C)
    return s


def slide10(prs):
    s = new_slide(prs)
    header(s, "PID phản hồi mô-men lái", 3, 10)
    s.shapes.add_picture(os.path.join(DRAFT, "ch3", "Hinh_3_5_PID.png"), Inches(1.9), Inches(1.4),
                         width=Inches(9.6))  # 9.6 x 3.31 in -> bottom 4.71
    text(s, 1.9, 4.75, 9.6, 0.22, "Hình 3.5 của luận văn", size=10, color=GREY, align=R)
    cols = [("Tỉ lệ (3.25)", "u_{P} = K_{p} · e_{T}"),
            ("Tích phân, chống bão hòa (3.26)", "u_{I} = ∫ (K_{i} · e_{T} + K_{aw} · ΔT_{a}) dτ"),
            ("Vi phân có lọc, chỉ trên T_{s} đo (3.27)", "u_{D} = K_{d} · dT_{s,f}/dt")]
    xs, ws = (0.9, 3.6, 8.2), (2.5, 4.4, 4.2)
    for (head, f), x, w in zip(cols, xs, ws):
        text(s, x, 5.15, w, 0.3, head, size=13, color=GREY)
        text(s, x, 5.5, w, 0.45, f, size=18, color=NAVY)
    line(s, 0.9, 6.1, 12.65, 6.1, color=PALE, width=1)
    text(s, 0.9, 6.2, 11.7, 0.4,
         "Bốn tham số chỉnh K_{p}, T_{i}, T_{d}, N. Ở xác lập, khâu tích phân phải gánh toàn bộ trợ "
         "lực vì không còn bản đồ.", size=15, color=INK)
    return s


def slide11(prs):
    s = new_slide(prs)
    header(s, "MapPID và đặc tính xác lập", 3, 11)
    s.shapes.add_picture(os.path.join(DRAFT, "ch3", "Hinh_3_6_MapPID.png"), Inches(2.2),
                         Inches(1.35), width=Inches(9.0))  # 9.0 x 2.89 in -> bottom 4.24
    text(s, 2.2, 4.27, 9.0, 0.22, "Hình 3.6 của luận văn", size=10, color=GREY, align=R)
    text(s, 0.9, 4.65, 3.6, 0.3, "Lệnh tổng (3.31)", size=13, color=GREY)
    text(s, 0.9, 4.93, 3.6, 0.4, "T_{a,cmd} = u_{map} + u_{PID}", size=18, color=NAVY)
    text(s, 4.9, 4.65, 7.8, 0.3, "Nhánh PID ở xác lập, vòng kín ổn định, động cơ chưa bão hòa (3.33)",
         size=13, color=GREY)
    text(s, 4.9, 4.93, 7.8, 0.4, "u_{PID,ss} = T_{r}(v, a_{y}, μ) − T_{ref} − M(v, T_{ref})", size=18,
         color=NAVY)
    rows = [("Đường khô, bản đồ khớp", "u_{PID,ss} = 0", "bản đồ gánh hết"),
            ("μ giảm", "u_{PID,ss} = T_{r}(μ) − T_{r}(0.8) < 0", "rút bớt đúng phần trợ lực thừa"),
            ("Bản đồ bị cắt dốc", "u_{PID,ss} > 0", "bù phần bản đồ thiếu")]
    widths = (3.0, 4.8, 3.9)
    y = 5.55
    line(s, 0.9, y - 0.03, 12.6, y - 0.03, color=NAVY, width=1.25)
    for i, row in enumerate(rows):
        x = 0.9
        for j, cell in enumerate(row):
            text(s, x + 0.05, y, widths[j] - 0.1, 0.32, cell, size=15,
                 color=INK if j < 2 else GREY, anchor=MSO_ANCHOR.MIDDLE)
            x += widths[j]
        y += 0.34
        line(s, 0.9, y, 12.6, y, color=PALE if i < 2 else NAVY, width=1 if i < 2 else 1.25)
    return s


def main():
    out_dir = os.path.join(TALK, NAME)
    os.makedirs(out_dir, exist_ok=True)
    notes = read_notes()
    for k, v in EXTRA.items():
        notes[k] = notes[k].rstrip() + v
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for n, make in enumerate((slide08, slide09, slide10, slide11), FIRST):
        make(prs).notes_slide.notes_text_frame.text = notes[n]
    prs.save(os.path.join(out_dir, NAME + ".pptx"))
    # script file: keep the title/time lines of the plan, replace the quoted speech by the final notes
    plan = open(PLAN, encoding="utf-8").read()
    old = open(os.path.join(out_dir, NAME + "_loinoi.md"), encoding="utf-8").read()
    for n in range(FIRST, FIRST + 4):
        pat = re.compile(r'(## Slide %d\..*?\n\n)"(.*?)"' % n, re.S)
        old = pat.sub(lambda m: m.group(1) + '"' + notes[n] + '"', old, count=1)
    open(os.path.join(out_dir, NAME + "_loinoi.md"), "w", encoding="utf-8").write(old)
    print("ok", len(prs.slides))


if __name__ == "__main__":
    main()
