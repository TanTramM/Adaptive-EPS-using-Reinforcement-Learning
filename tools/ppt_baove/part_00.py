# Part 00 of the defence deck: problem, motivation, survey, problem statement. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from pptx.enum.shapes import MSO_SHAPE

from common import (C, GREY, INK, L, LEFT, NAVY, PALE, R, RED, RIGHT, SOFT, box, bullets, caption, head, label, layout, line, page,
                    picture, set_title, symbols, table, text, thesis_figure)

NOTES = [
    ("Trang bìa",
     "Kính chào quý Thầy Cô trong Hội đồng. Em là Trầm Minh Tân. Em xin trình bày đề án về bù trợ lực cho hệ thống trợ lực điện cột lái "
     "khi mặt đường thay đổi, do thầy Phùng Thanh Huy hướng dẫn."),
    ("Trợ lực thừa trên đường trơn",
     "Khi xe vào cua, mặt đường đẩy ngược lên vô-lăng. Động cơ điện trên cột lái gánh bớt một phần, tay người lái chịu phần còn lại. "
     "Động cơ gánh bao nhiêu thì tra từ một bản đồ trợ lực, chỉnh sẵn cho đường khô. Khi đường trơn, lực đẩy ngược giảm. Bản đồ không có tín hiệu "
     "nào báo đường trơn, nên vẫn giúp nhiều hơn mức cần. Vô-lăng nhẹ đi bất thường, người lái dễ đánh lái quá tay trong khúc cua. "
     "Hiện tượng này gọi là trợ lực thừa. Vậy chỉnh lại bản đồ có hết không?"),
    ("Vì sao bản đồ không tự sửa được",
     "Câu trả lời là không hết được. Khi tay lái nhẹ đi, bản đồ cũng giảm trợ lực theo, nhưng chỉ bù được một phần. Ví dụ ở 60 km/h, khi hệ số bám giảm "
     "từ 0.8 xuống 0.35, bản đồ bù được 85 %, phần còn lại làm tay lái nhẹ đi 5.6 %. Muốn bù nhiều hơn thì bản đồ phải dốc hơn, mà dốc hơn thì "
     "hệ lái dễ rung và nhiễu bị phóng to. Nghĩa là đây là giới hạn của chính cách làm bằng bản đồ, không phải do chỉnh chưa khéo. "
     "Nhưng bản đồ cũng là phần đã tốn nhiều công chỉnh trên xe, nên em muốn giữ lại. Vậy các nghiên cứu trước đã làm thế nào?"),
    ("Các hướng nghiên cứu đã có",
     "Có ba hướng chính. Hướng thứ nhất chỉnh trợ lực theo mặt đường, bằng nhiều bản đồ hoặc cộng thêm dòng bù, nhưng phải nhận dạng mặt đường hoặc "
     "ước lượng hệ số bám. Hướng thứ hai dùng điều khiển mờ, tập trung vào ổn định, chưa nhắm vào phần lệch do đường trơn. "
     "Hướng thứ ba đưa mô-men tay lái vào vòng kín, gần với đề án nhất. Tuy nhiên các công trình này hoặc bám theo chính bản đồ, hoặc bỏ hẳn bản đồ."),
    ("Khoảng trống và bài toán",
     "Như vậy, trong các tài liệu em đã khảo sát, còn thiếu ba điều: một cách không cần biết hệ số bám; một cách vừa giữ bản đồ vừa có mục tiêu lái riêng; "
     "và một phép so công bằng giữa các kiểu điều khiển trên đường trơn. Từ đó em đặt bài toán: giữ mô-men tay lái sát mức người lái ưa thích "
     "khi mặt đường thay đổi, không dùng hệ số bám và không sửa bản đồ. Mức ưa thích này lấy từ một bảng đã công bố, tra theo vận tốc và gia tốc ngang, "
     "hai đại lượng đo được sẵn trên xe."),
]


def cover(prs):
    s = prs.slides.add_slide(layout(prs, "Bìa"))
    text(s, 1.67, 1.75, 10.0, 0.35, "ĐỀ ÁN TỐT NGHIỆP", size=18, color=GREY, align=C)
    set_title(s, ["Bù trợ lực cho hệ thống", "trợ lực điện cột lái (C\u2011EPS)", "trong điều kiện mặt đường thay đổi"], 32, align=C)
    for i, (role, name) in enumerate([("Học viên:", "Trầm Minh Tân"), ("Giảng viên hướng dẫn:", "TS. Phùng Thanh Huy")]):
        y = 4.3 + 0.42 * i
        label(s, 3.4, y, 3.1, 0.4, role, size=20, color=GREY, align=R)
        label(s, 6.65, y, 4.5, 0.4, name, size=20, color=INK, bold=True, align=L)
    text(s, 1.67, 5.45, 10.0, 0.35, "Chuyên ngành Kỹ thuật Cơ điện tử. Tháng 12 năm 2026", size=16, color=GREY, align=C)
    return s


def over_assist(prs):
    s = page(prs, "Trợ lực thừa trên đường trơn", "Vấn đề")
    # 3D model rendered by render_steering_3d.py; anchors are fractions of the picture, from its top left corner
    px, py, pw = 0.6, 1.3, 5.3
    ph = pw * 1140 / 1500
    picture(s, "he_thong_lai_3D.png", px, py, pw)
    for ax, ay, tx, ty, name, left in [(0.392, 0.097, 3.35, 1.6, "vô-lăng", False),
                                       (0.346, 0.425, 1.95, 3.35, "động cơ trợ lực", True),
                                       (0.443, 0.680, 3.45, 5.05, "thanh răng", False)]:
        x, y, color = px + ax * pw, py + ay * ph, NAVY if left else INK
        line(s, x, y, tx + (0.08 if left else -0.08), ty, color=GREY, width=1)
        box(s, x - 0.035, y - 0.035, 0.07, 0.07, fill=color, kind=MSO_SHAPE.OVAL)
        label(s, tx - 1.9 if left else tx, ty - 0.2, 1.9, 0.4, name, size=16, color=color, bold=left, align=R if left else L)

    x0, h = 6.3, 0.62
    head(s, x0, 1.3, RIGHT - x0, "Khi giữ cua:  T_{s} = T_{r} − T_{a}")
    text(s, x0, 1.68, RIGHT - x0, 0.6, ["T_{s}: mô-men trên tay lái,  T_{r}: mặt đường đẩy ngược lên", "T_{a}: động cơ gánh, tra từ bản đồ trợ lực"],
         size=16, spacing=1.05)
    for name, y, ts, ta in (("Đường khô", 2.8, 2.2, 3.9), ("Đường trơn", 3.85, 1.45, 3.4)):
        label(s, x0, y - 0.32, 2.5, 0.3, name, size=16, color=NAVY, bold=True, align=L)
        box(s, x0, y, ts, h, fill=NAVY)
        label(s, x0, y, ts, h, "T_{s} tay lái", size=16, color="FFFFFF")
        box(s, x0 + ts, y, ta, h, fill=SOFT)
        label(s, x0 + ts, y, ta, h, "T_{a} động cơ", size=16)
    line(s, x0 + 2.2, 3.42, x0 + 2.2, 4.82, color=RED, width=1.5, dash=True)
    line(s, x0 + 2.2, 4.68, x0 + 1.45, 4.68, color=RED, width=1.75, arrow=True)
    label(s, x0 + 2.32, 4.52, 3.5, 0.34, "Vô-lăng nhẹ đi bất thường", size=16, color=RED, bold=True, align=L)
    line(s, x0 + 6.1, 3.42, x0 + 6.1, 4.47, color=GREY, width=1, dash=True)
    line(s, x0 + 6.1, 4.16, x0 + 4.85, 4.16, color=GREY, width=1.25, arrow=True)
    label(s, x0 + 4.85, 3.8, 1.25, 0.34, "T_{r} giảm", size=16, color=GREY)
    text(s, x0, 4.98, 6.2, 0.25, "Hình minh họa, độ dài các thanh không theo tỉ lệ.", size=12, color=GREY)
    line(s, LEFT, 5.42, RIGHT, 5.42, color=PALE, width=0.75)
    bullets(s, LEFT, 5.55, RIGHT - LEFT, 1.1, [
        "Bản đồ trợ lực chỉ nhận T_{s} và vận tốc xe, được chỉnh sẵn cho đường khô",
        "Đường trơn thì T_{r} giảm, bản đồ không biết nên vẫn giúp quá mức cần: trợ lực thừa",
        "Người lái mất cảm giác mặt đường, dễ đánh lái quá tay trong khúc cua"], size=18)
    return s


def map_limit(prs):
    s = page(prs, "Vì sao bản đồ không tự sửa được", "Động lực")
    w = 5.6
    h = thesis_figure(s, "ch3", "Hinh_3_4_Ts_static_Map.png", LEFT - 0.05, 1.45, w, top=0.0515)
    caption(s, LEFT, 1.55 + h, w, "Mô-men tay lái khi giữ cua ở ba hệ số bám, 60 km/h")
    x, w = 6.95, RIGHT - 6.95
    head(s, x, 1.4, w, "Đường trơn thì tay lái luôn nhẹ đi một phần")
    label(s, x, 1.8, w, 0.6, "ΔT_{s} = ΔT_{r} / (1 + s),   s ≤ K_{max}", size=24, color=NAVY, align=L, math=True)
    text(s, x, 2.45, w, 0.3, "s: độ dốc của bản đồ,  K_{max}: độ dốc lớn nhất cho phép", size=16, color=GREY, math=True)
    line(s, x, 2.95, RIGHT, 2.95, color=PALE, width=0.75)
    head(s, x, 3.07, w, "Ví dụ: 60 km/h, 0.3 g, μ từ 0.8 xuống 0.35")
    symbols(s, x, 3.45, [("13.7 %", "mức giảm của phản lực mặt đường"), ("85 %", "phần giảm mà bản đồ tự bù được"),
                         ("5.6 %", "tay lái vẫn nhẹ hơn mục tiêu")], col=1.0, rule=False)
    line(s, x, 4.72, RIGHT, 4.72, color=PALE, width=0.75)
    head(s, x, 4.84, w, "Không thể chỉ làm bản đồ dốc hơn")
    bullets(s, x, 5.22, w, 1.45, ["Dốc hơn thì hệ lái dễ rung, nhiễu bị phóng to",
                                  "Đây là giới hạn của cách làm, không phải lỗi chỉnh",
                                  "Bản đồ đã tốn nhiều công chỉnh trên xe, nên giữ lại"], size=17)
    return s


def survey(prs):
    s = page(prs, "Các hướng nghiên cứu đã có", "Khảo sát")
    table(s, 1.45, (4.5, 3.6, 3.73), [
        ("Hướng", "Cách làm", "Còn vướng gì với bài toán này"),
        (["Chỉnh trợ lực theo mặt đường", [("Li và Xia 2012, Fan 2014, Li 2020, Li 2023", GREY, False)]],
         "Nhiều bản đồ cho nhiều loại đường, hoặc cộng thêm dòng bù", "Phải nhận dạng mặt đường hoặc ước lượng hệ số bám"),
        (["Điều khiển mờ, mờ nơ-ron", [("Saifia 2015, Nguyen 2025", GREY, False)]],
         "Ổn định hóa và bám trên mô hình phi tuyến của hệ lái", "Chưa nhắm vào phần lệch mô-men do đường trơn"),
        (["Phản hồi mô-men lái", [("Zhao 2011, Lee 2018, Lee 2021", GREY, False)]],
         "Đo mô-men tay lái rồi điều khiển vòng kín", "Bám theo mô-men của chính bản đồ, hoặc thay hẳn bản đồ")],
        pitch=1.2, head_pitch=0.5, size=18)
    text(s, LEFT, 5.8, RIGHT - LEFT, 0.4, "Hướng thứ ba gần với đề án nhất, nhưng chưa vừa giữ bản đồ vừa có mục tiêu lái riêng.",
         size=18, color=NAVY, bold=True)
    return s


def problem(prs):
    s = page(prs, "Khoảng trống và bài toán", "Đặt bài toán")
    y = table(s, 1.4, (5.9, 5.93), [
        ("Còn thiếu (trong các tài liệu đã khảo sát)", "Đề án làm"),
        ("Phải biết mặt đường trơn cỡ nào", "Phản hồi từ độ lệch ở tay lái, không dùng hệ số bám"),
        ("Chưa vừa giữ bản đồ vừa có mục tiêu lái riêng", "Mắc nhánh PID song song với bản đồ (MapPID)"),
        ("Chưa có phép so chung trên lốp phi tuyến và đường trơn", "So ba bộ cùng mô hình, cùng cách chọn tham số")],
        pitch=0.62, head_pitch=0.5, size=18)
    y += 0.35
    head(s, LEFT, y, 11.8, "Bài toán")
    label(s, LEFT, y + 0.36, 11.83, 0.6, "Giữ T_{s} sát T_{ref} khi mặt đường thay đổi", size=28, color=NAVY, bold=True, align=L)
    bullets(s, LEFT, y + 1.08, RIGHT - LEFT, 1.2, [
        "T_{ref}: mô-men lái người lái ưa thích, tra theo vận tốc và gia tốc ngang, đo được sẵn trên xe",
        "Không dùng hệ số bám μ, không sửa bản đồ và khâu bù đã chỉnh"], size=18)
    return s


SLIDES = (cover, over_assist, map_limit, survey, problem)
