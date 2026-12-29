# Part 01 of the defence deck: method (slides 6-9). Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from pptx.enum.shapes import MSO_SHAPE

from common import (C, GREY, L, LEFT, MAP, MAPPID, NAVY, PALE, RED, RIGHT, block, box, bullets, head, label, line, page,
                    picture, symbols, table, text, thesis_figure)

STEP = "Phương pháp"
NOTES = [
    ("Mô hình đối tượng",
     "Đối tượng gồm ba cụm nối vòng: cột lái, lốp và thân xe, tổng cộng bốn trạng thái, lốp và phản lực là phi tuyến. Đường đỏ cho thấy "
     "hệ số bám đi vào lốp, đổi phản lực, rồi lên tay lái. Cột lái là một vật quay có quán tính, cản và ma sát khô. Lốp theo công thức "
     "Magic Formula, lực lớn nhất tỉ lệ với hệ số bám. Thân xe là mô hình xe đạp. Cột lái tự dao động chu kỳ khoảng 0.17 giây và tắt chậm, "
     "nên bộ điều khiển phải hãm dao động."),
    ("Đề xuất MapPID",
     "Đây là vòng kín đầy đủ, đúng như trong đề án. Nhánh Map là bản đồ và khâu bù, giữ nguyên. Nhánh PID là phần thêm vào: lấy mô-men đo "
     "được trừ mô-men mục tiêu tính từ vận tốc và gia tốc ngang. Hai nhánh cộng lại, qua khâu giới hạn, đến động cơ rồi vào xe, cảm biến đo "
     "lại và khép vòng. Tay lái nặng hơn mục tiêu thì tăng trợ lực, mô-men giảm, nên phản hồi là âm. Khi lệnh chạm giới hạn, phần bị cắt "
     "được đưa về khâu tích phân để nó không cộng dồn."),
    ("Luật điều khiển",
     "Nhánh bản đồ có hai khâu bù: sớm pha để bớt rung, trễ pha để bớt nhiễu. Nhánh PID thì P đáp theo sai số, I khử phần lệch do đường trơn, "
     "D hãm dao động cột lái. PID này khác PID cơ bản ở ba chỗ: vi phân chỉ lấy trên mô-men đo, vi phân có lọc, và chống bão hòa tích phân. "
     "Điểm chính là phương trình dưới cùng: khi giữ cua, sai số bằng không, nên nhánh PID ra đúng phần chênh giữa phản lực, mục tiêu và bản đồ. "
     "Đường trơn thì con số này âm, chính là phần trợ lực thừa bị rút đi. Điều kiện là hệ ổn định và động cơ chưa chạm giới hạn."),
    ("Ổn định và cài đặt số",
     "Thiết kế không dựa vào thử sai. Công thức trên là vòng hở khi xe đang giữ cua: để xét ổn định, em cắt vòng, đưa một dao động "
     "nhỏ vào và xem sau một vòng nó lớn và chậm bao nhiêu. Kiểm ở 68 trạng thái giữ cua, yêu cầu còn dự trữ cả về khuếch đại lẫn chậm trễ, "
     "sau đó thử lại trên mô hình phi tuyến đầy đủ. Bộ điều khiển tính mỗi một mili giây, đúng như mã trên chip. Vậy chọn tham số thế nào để so công bằng?"),
]


def plant_model(prs):
    s = page(prs, "Mô hình đối tượng", STEP)
    top, mid, bottom, low = 1.8, 2.62, 3.44, 3.84
    for x, w, name, png, pw, ratio in [(2.35, 2.3, "Cột lái", "cot_lai_3D.png", 1.2, 1),
                                       (5.95, 2.5, "Lốp", "banh_xe_3D.png", 1.2, 1),
                                       (9.75, 2.0, "Thân xe", "than_xe_3D.png", 1.85, 0.625)]:
        block(s, x, top, w, bottom - top, "")
        picture(s, png, x + (w - pw) / 2, top + 0.03 + (1.2 - pw * ratio) / 2, pw)
        label(s, x, bottom - 0.4, w, 0.36, name, size=18, color=NAVY, bold=True)
    # inputs of the column
    label(s, LEFT, 2.1, 1.0, 0.36, "góc lái θ_{1}", size=16, align=L, math=True)
    line(s, 1.8, 2.28, 2.35, 2.28, arrow=True)
    label(s, LEFT, 2.78, 1.05, 0.36, "trợ lực T_{a}", size=16, align=L, math=True)
    line(s, 1.8, 2.96, 2.35, 2.96, arrow=True)
    # column -> tyre -> body
    line(s, 4.65, mid, 5.95, mid, arrow=True)
    label(s, 4.65, mid - 0.4, 1.25, 0.36, "góc bánh xe", size=16)
    line(s, 8.45, mid, 9.75, mid, arrow=True)
    label(s, 8.45, mid - 0.4, 1.25, 0.36, "lực ngang", size=16)
    line(s, 11.75, mid, 12.2, mid, arrow=True)
    label(s, 12.22, mid - 0.18, 0.36, 0.36, "a_{y}", size=16, math=True)
    # speed to tyre and body
    label(s, 8.0, 1.24, 1.6, 0.34, "vận tốc v", size=16, math=True, align=L)
    line(s, 7.85, 1.3, 7.85, top, arrow=True)
    line(s, 7.85, 1.6, 10.75, 1.6)
    line(s, 10.75, 1.6, 10.75, top, arrow=True)
    # body motion back to the tyre
    line(s, 10.75, bottom, 10.75, low)
    line(s, 10.75, low, 7.85, low)
    line(s, 7.85, low, 7.85, bottom, arrow=True)
    label(s, 8.0, low + 0.02, 2.6, 0.34, "chuyển động của xe", size=16)
    # path of the friction coefficient up to the driver's hand
    label(s, 4.45, 1.24, 1.93, 0.34, "hệ số bám μ", size=16, color=RED, bold=True, align=L, math=True)
    line(s, 6.5, 1.3, 6.5, top, color=RED, width=2, arrow=True)
    line(s, 6.5, bottom, 6.5, low, color=RED, width=2)
    line(s, 6.5, low, 4.1, low, color=RED, width=2)
    line(s, 4.1, low, 4.1, bottom, color=RED, width=2, arrow=True)
    label(s, 4.1, low + 0.02, 2.4, 0.34, "phản lực T_{r}", size=16, color=RED, bold=True, math=True)
    line(s, 2.85, bottom, 2.85, low + 0.3, color=RED, width=2, arrow=True)
    label(s, LEFT, low - 0.06, 2.0, 0.36, "tay lái cảm nhận T_{s}", size=16, color=RED, bold=True, align=L, math=True)
    # one group of equations under each block
    line(s, LEFT, 4.45, RIGHT, 4.45, color=PALE, width=0.75)
    for x, w, name, eqs in [
            (LEFT, 4.0, "Cột lái", ["T_{s} = K · (θ_{1} − θ_{2})", "J_{col} · d²θ_{2}/dt² = T_{s} + T_{a} − T_{r}",
                                    "          − C_{col} · dθ_{2}/dt − T_{f} · tanh(c · dθ_{2}/dt)"]),
            (4.95, 4.15, "Lốp: Magic Formula", ["F_{y} = D · sin(C · atan(B·α − E·(B·α − atan(B·α))))",
                                                "D = μ · F_{z}",
                                                "T_{r} = F_{yf} · (e_{c} + t_{p}) / n_{st}"]),
            (9.3, 3.28, "Thân xe: mô hình xe đạp", ["m · a_{y} = F_{yf} + F_{yr}", "I_{z} · dγ/dt = l_{f}·F_{yf} − l_{r}·F_{yr}",
                                                    "a_{y} = v · (dβ/dt + γ)"])]:
        head(s, x, 4.55, w, name)
        for i, eq in enumerate(eqs):
            label(s, x, 4.92 + 0.38 * i, w + 0.05, 0.38, eq, size=15, color=NAVY, align=L, math=True)
    text(s, LEFT, 6.3, RIGHT - LEFT, 0.35, "Bốn trạng thái θ_{2}, dθ_{2}/dt, β, γ. Cột lái có chu kỳ dao động riêng 0.174 s, tỉ số cản 0.17: "
         "tắt chậm, vòng điều khiển phải hãm dao động.", size=15, color=GREY, math=True)
    return s


def proposal_loop(prs):
    s = page(prs, "Đề xuất MapPID", STEP)
    h = thesis_figure(s, "ch3", "Hinh_3_6_MapPID.png", LEFT, 1.45, RIGHT - LEFT)
    y = 1.45 + h + 0.2
    text(s, LEFT, y, RIGHT - LEFT, 0.7, "Nhánh Map giữ nguyên, nhánh PID thêm vào. e_{T} = T_{s,m} − T_{ref}; tay lái nặng hơn mục tiêu "
         "(e_{T} > 0) thì tăng trợ lực: phản hồi âm.", size=16, math=True)
    text(s, LEFT, y + 0.6, RIGHT - LEFT, 0.35, "Chống bão hòa (không vẽ trong hình): khâu tích phân nhận thêm K_{aw} · (T_{a,lim} − T_{a,cmd}).",
         size=16, color=GREY, math=True)
    return s


def control_law(prs):
    s = page(prs, "Luật điều khiển", STEP)
    w, x2 = 5.65, 6.93
    for x, name, color in ((LEFT, "Nhánh bản đồ: giữ nguyên", MAP), (x2, "Nhánh PID: thêm vào", MAPPID)):
        box(s, x, 1.4, w, 0.5, fill=NAVY)
        label(s, x + 0.15, 1.4, w - 0.3, 0.5, name, size=18, color="FFFFFF", bold=True, align=L)
    # left: the map branch in words and equations
    label(s, LEFT, 2.05, w, 0.45, "u_{map}: bảng M(v, T_{s}), rồi qua G_{1}(s) và G_{2}(s)", size=18, color=NAVY, align=L, math=True)
    label(s, LEFT, 2.52, w, 0.45, "G_{i}(s) = (τ_{i,in} · s + 1) / (τ_{i,out} · s + 1)", size=18, color=NAVY, align=L, math=True)
    bullets(s, LEFT, 3.05, w, 1.9, [
        "M: bảng tra theo v và T_{s}, độ dốc không quá K_{max} = 6.77",
        "G_{1}: sớm pha (29.8 ms và 1.49 ms), hãm dao động cột lái",
        "G_{2}: trễ pha (35.6 ms và 93.6 ms), làm nhỏ nhiễu nhanh"], size=16)
    # right: PID
    label(s, x2, 2.05, w, 0.45, "u_{PID} = K_{p}·e_{T} + ∫(K_{i}·e_{T} + K_{aw}·ΔT_{a}) dt + K_{d}·dT_{s,f}/dt", size=18, color=NAVY,
          align=L, math=True)
    label(s, x2, 2.52, w, 0.4, "K_{i} = K_{p} / T_{i},   K_{d} = K_{p} · T_{d}", size=16, color=NAVY, align=L, math=True)
    bullets(s, x2, 3.05, w, 1.9, [
        "Vi phân lấy trên T_{s} đo, không lấy trên e_{T}: mục tiêu nhảy thì lệnh không giật",
        "Vi phân qua bộ lọc hằng số thời gian τ_{f} = T_{d} / N: nhiễu ít bị phóng to",
        "Chống bão hòa, K_{aw} = 1 / √(T_{i}·T_{d}): lệnh bị chặn thì tích phân không cộng dồn"], size=16)
    # steady state: the key argument
    line(s, LEFT, 5.05, RIGHT, 5.05, color=PALE, width=0.75)
    head(s, LEFT, 5.15, RIGHT - LEFT, "Giữ cua, đã xác lập (hệ ổn định, động cơ chưa chạm giới hạn)")
    label(s, LEFT, 5.55, RIGHT - LEFT, 0.55, "e_{T} = 0,     u_{PID} = T_{r} − T_{ref} − M(v, T_{ref})", size=26, color=NAVY, bold=True,
          align=L, math=True)
    text(s, LEFT, 6.2, RIGHT - LEFT, 0.5, "Bản đồ khớp mục tiêu trên đường khô thì trên đường trơn (cùng v, a_{y}) u_{PID} = T_{r,trơn} − T_{r,khô} "
         "< 0: đúng phần trợ lực thừa được rút đi.", size=16, math=True)
    return s


def stability_digital(prs):
    s = page(prs, "Ổn định và cài đặt số", STEP)
    head(s, LEFT, 1.35, RIGHT - LEFT, "Vòng hở tuyến tính hóa tại một điểm giữ cua")
    label(s, LEFT, 1.8, RIGHT - LEFT, 0.55, "L(s) = [s_{m}·G_{1}·G_{2} + C_{PID}] · G_{m} · e^{−sΔt} · (−G)", size=24, color=NAVY, align=L,
          math=True)
    for x, rows in [(LEFT, [("s_{m}·G_{1}·G_{2}", "nhánh bản đồ và khâu bù (PID: bỏ)"),
                            ("C_{PID}(s)", "nhánh PID (Map: bỏ)"),
                            ("e^{−sΔt}", "trễ tính toán 1 ms")]),
                    (7.2, [("G_{m}(s)", "động cơ, chậm khoảng 1.6 ms"),
                           ("G(s)", "cột lái và xe, từ T_{a} đến T_{s}"),
                           ("dấu trừ", "trợ lực tăng thì T_{s} giảm")])]:
        symbols(s, x, 2.55, rows, col=1.7, pitch=0.38, rule=False)
    line(s, LEFT, 4.0, RIGHT, 4.0, color=PALE, width=0.75)
    w = 6.2
    head(s, LEFT, 4.15, w, "Sàng lọc ứng viên")
    bullets(s, LEFT, 4.55, w, 2.2, [
        "68 điểm giữ cua: 17 vận tốc (20-100 km/h) × 4 mức gia tốc ngang",
        "Dự trữ độ lợi ≥ 2: tăng khuếch đại cả vòng đến 2 lần vẫn ổn định",
        "Dự trữ pha ≥ 30°: còn chịu thêm được chậm trễ (khâu bù của Map: ≥ 45°)",
        "Thử lại trên mô hình phi tuyến: gấp đôi độ lợi động cơ, hoặc thêm 1 ms trễ; sai số bám tăng không quá 2 lần"], size=16)
    x = 7.2
    head(s, x, 4.15, RIGHT - x, "Cài đặt số: mỗi Δt = 1 ms tính một lần")
    table(s, 4.55, (2.0, RIGHT - x - 2.0), [
        ("Khâu", "Cách tính trên chip"),
        ("Tích phân", "Euler tiến: cộng dồn từng bước"),
        ("Vi phân có lọc", "sai phân lùi: mẫu này trừ mẫu trước"),
        ("Sớm và trễ pha", "Tustin: trung bình hai mẫu"),
        ("Tín hiệu vào", "T_{s} mới mỗi 1 ms; v, a_{y} mỗi 10 ms")], pitch=0.4, x0=x, size=15)
    return s


SLIDES = (plant_model, proposal_loop, control_law, stability_digital)
