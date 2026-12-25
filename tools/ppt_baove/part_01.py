# Part 01 of the defence deck: method. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import (INK, L, LEFT, MAP, MAPPID, NAVY, PALE, RIGHT, block, box, label, line, page, summing, table, text, GREY)

NOTES = [
    ("Đề xuất MapPID",
     "Đề xuất của em là giữ nguyên bản đồ và khâu bù làm phần trợ lực nền, rồi mắc thêm một nhánh PID song song. Nhánh này so mô-men tay lái đo được "
     "với mục tiêu, còn lệch thì còn sửa. Có ba trường hợp. Chỗ nào bản đồ đã đúng thì PID gần như không làm gì. Đường trơn thì PID tự rút bớt "
     "đúng phần trợ lực thừa. Còn ở cua gắt, bản đồ bị chặn độ dốc nên cấp thiếu, thì PID bù thêm. Vì chỉ nhìn vào độ lệch ở tay lái, nó không cần biết "
     "nguyên nhân là đường trơn hay do bản đồ."),
    ("Bên trong hai nhánh",
     "Nhánh bản đồ có hai điểm chính. Độ dốc bị chặn để hệ không rung. Sau bản đồ là khâu bù: sớm pha đưa lệnh đi trước để hãm dao động cột lái, "
     "trễ pha làm nhỏ nhiễu. Nhánh PID khác PID thường ở ba chỗ. Một, vi phân chỉ lấy trên mô-men đo, nên mục tiêu nhảy thì lệnh không giật. "
     "Hai, vi phân có lọc nên nhiễu không bị phóng to quá mức. Ba, khi động cơ chạm giới hạn thì tích phân không cộng dồn. "
     "Vậy làm sao biết cách này hơn thật?"),
]


def proposal(prs):
    s = page(prs, "Đề xuất MapPID", "Phương pháp")
    y1, y2, xs = 1.95, 3.6, 9.45
    # the car's own controller, kept as it is
    label(s, LEFT, y1 - 0.25, 1.0, 0.5, "T_{s}, v", size=18, align=L, math=True)
    line(s, 1.65, y1, 5.6, y1, arrow=True)
    block(s, 5.6, y1 - 0.45, 3.0, 0.9, ["Bản đồ và khâu bù", "giữ nguyên"], color=MAP, size=18)
    line(s, 8.6, y1, xs, y1, color=MAP, width=1.75)
    ym = (y1 + y2) / 2
    line(s, xs, y1, xs, ym - 0.2, color=MAP, width=1.75, arrow=True)
    summing(s, xs, ym)
    label(s, xs - 0.2, ym - 0.2, 0.4, 0.4, "+", size=16)
    line(s, xs + 0.2, ym, xs + 1.0, ym, arrow=True)
    label(s, xs + 1.08, ym - 0.25, 2.0, 0.5, "lệnh trợ lực", size=18, align=L)
    # the added feedback branch
    block(s, LEFT, y2 - 0.45, 2.6, 0.9, ["Mục tiêu", "theo v và a_{y}"], size=18, math=True)
    line(s, 3.35, y2, 4.3, y2, arrow=True)
    label(s, 3.38, y2 - 0.48, 0.75, 0.42, "T_{ref}", size=18)
    summing(s, 4.5, y2)
    label(s, 4.22, y2 + 0.13, 0.25, 0.35, "−", size=16)
    label(s, 4.55, y2 - 0.55, 0.25, 0.35, "+", size=16)
    line(s, 4.5, y1, 4.5, y2 - 0.2, arrow=True)
    label(s, 4.62, y1 + 0.42, 0.5, 0.42, "T_{s}", size=18)
    line(s, 4.7, y2, 5.6, y2, arrow=True)
    label(s, 4.85, y2 + 0.05, 0.6, 0.42, "e_{T}", size=18)
    block(s, 5.6, y2 - 0.45, 3.0, 0.9, ["PID", "nhánh thêm vào"], color=MAPPID, size=18)
    line(s, 8.6, y2, xs, y2, color=MAPPID, width=1.75)
    line(s, xs, y2, xs, ym + 0.2, color=MAPPID, width=1.75, arrow=True)
    text(s, LEFT, 4.2, 11.8, 0.3, "v: vận tốc xe;  a_{y}: gia tốc ngang;  e_{T} = T_{s} − T_{ref}: độ lệch ở tay lái", size=14, color=GREY, math=True)
    table(s, 4.65, (5.6, 6.23), [
        ("Khi giữ cua", "Nhánh PID làm gì"),
        ("Bản đồ đã đúng mục tiêu", "Gần như không làm gì, bản đồ gánh hết"),
        ("Đường trơn, bản đồ cấp thừa", "Rút bớt đúng phần trợ lực thừa"),
        ("Cua gắt, bản đồ bị chặn độ dốc nên cấp thiếu", "Bù thêm phần còn thiếu")], pitch=0.45, size=18)
    return s


def branches(prs):
    s = page(prs, "Bên trong hai nhánh", "Phương pháp")
    w, x2 = 5.65, 6.93
    for x, name, color, rows, foot in [
            (LEFT, "Nhánh bản đồ: giữ nguyên", MAP, [
                ("Bảng tra theo v và T_{s}", "trợ lực nền cho đường khô"),
                ("Chặn độ dốc K_{max}", "giữ vòng điều khiển không rung"),
                ("Khâu sớm pha", "đưa lệnh đi trước, hãm dao động cột lái"),
                ("Khâu trễ pha", "làm nhỏ nhiễu")],
             "u_{map} = G_{1}(s) · G_{2}(s) · M(v, T_{s})"),
            (x2, "Nhánh PID: khác PID thường ba chỗ", MAPPID, [
                ("Vi phân trên T_{s} đo", "mục tiêu nhảy thì lệnh không giật"),
                ("Lọc vi phân", "nhiễu ít bị phóng to"),
                ("Chống bão hòa tích phân", "chạm giới hạn thì không cộng dồn"),
                ("Tham số phải chọn", "K_{p}, T_{i}, T_{d}, N")],
             "u_{PID} = K_{p} · e_{T} + ∫(K_{i} · e_{T} + K_{aw} · ΔT_{a}) dt + K_{d} · dT_{s,f}/dt")]:
        box(s, x, 1.45, w, 0.52, fill=NAVY)
        label(s, x + 0.15, 1.45, w - 0.3, 0.52, name, size=18, color="FFFFFF", bold=True, align=L)
        y = 2.1
        for part, why in rows:
            label(s, x, y, 2.35, 0.7, part, size=17, bold=True, color=INK, align=L, math=True)
            label(s, x + 2.45, y, w - 2.45, 0.7, why, size=17, align=L, math=True)
            y += 0.7
            line(s, x, y, x + w, y, color=PALE, width=0.75)
        label(s, x, y + 0.2, w, 0.42, foot, size=16, color=NAVY, align=L, math=True)
    text(s, LEFT, 5.95, RIGHT - LEFT, 0.4, "Mỗi xe chỉ cần chỉnh thêm bốn tham số PID và lập bảng mô-men lái mục tiêu, bản đồ không phải làm lại.", size=18,
         color=NAVY, bold=True)
    return s


SLIDES = (proposal, branches)
