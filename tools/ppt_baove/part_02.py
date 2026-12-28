# Part 02 of the defence deck: work done and its results. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import (GREY, L, LEFT, MAP, MAPPID, NAVY, PALE, PID, R, RED, RIGHT, C, block, bullets, caption, head, label, line, page,
                    picture, table, text, thesis_figure)

STEP = "Thực hiện và kết quả"
NOTES = [
    ("Mô hình và cách so sánh",
     "Việc thứ nhất, em dựng mô hình xe phi tuyến gồm ba cụm nối vòng: cột lái, lốp và thân xe. Đường màu đỏ cho thấy hệ số bám đi vào lốp, làm phản lực "
     "thay đổi, rồi truyền lên tay lái. Trên cùng chiếc xe này em so ba bộ: Map chỉ có bản đồ, PID thay hẳn bản đồ, và MapPID là đề xuất. "
     "Có bộ PID đứng riêng để biết giữ lại bản đồ thì được gì và mất gì."),
    ("Chọn tham số công bằng",
     "Việc thứ hai là chọn tham số. Cả ba bộ dùng chung một bài lái 140 giây và một quy tắc: loại các bộ dễ mất ổn định, rồi lấy bộ cân bằng nhất giữa "
     "bám sát và êm, tức tích J nhỏ nhất. MapPID có J là 2.01, so với 2.51 của PID và 5.31 của Map. Riêng Map không có điểm nào giữ cua lệch dưới 10 % "
     "trên bài này, nên em chọn theo điều kiện ổn định. Sau bước này tham số được khóa lại và đem sang các bài lái mới."),
    ("Kết quả trên đường trơn",
     "Đây là kết quả quan trọng nhất. Xe giữ cua ở 60 km/h, góc vô-lăng không đổi, mặt đường trơn dần. Tay lái của Map nhẹ dần so với mục tiêu: "
     "1.5 %, rồi 6.4 %. PID và MapPID lệch không quá 0.16 %. Khi đi qua một vũng nước dài 2 giây, tính trung bình lúc quá độ, Map nhẹ hơn 12.6 %, "
     "hai bộ kia dưới 1 %. Em xin nói rõ: ở hai bậc giữ cua, Map vẫn nằm trong mốc 10 %, nhưng đường càng trơn thì càng lệch và bản đồ không tự hết được. "
     "Em cũng chỉ xét các bậc mà xe còn giữ được cua."),
    ("Kết quả khi giữ cua và đánh lái nhanh",
     "Hai bài lái còn lại là giữ cua trên đường khô và đánh lái liên tục. So với Map, MapPID giảm sai số bám 4.2 lần và 6.5 lần. Khoảng một nửa sai số của Map "
     "là do ma sát khô ở cột lái; khi bỏ ma sát ở cả ba bộ, MapPID vẫn giảm được khoảng 3.4 lần. Đổi lại trợ lực ồn hơn Map. "
     "So với PID, MapPID êm hơn 8.9 % và 15.1 %. Sai số bám ngang nhau khi giữ cua, nhưng khi đánh lái nhanh thì MapPID kém 10.9 %, vì nhánh PID của nó "
     "có độ lợi nhỏ hơn."),
    ("Kiểm tra độ tin cậy",
     "Việc cuối là kiểm lại. Một, em đổi thông số lốp mà đề án phải tự chọn: cánh tay đòn tăng 25 % thì Map lệch từ 9.5 % lên hơn 54 %, còn MapPID vẫn 0.64 %. "
     "Hai, em đối chiếu với số đo công khai của một xe Golf VII: có lốp thì sai 20.6 %, bỏ lốp thì sai 67.5 %, nên phần lốp là cần thiết. "
     "Ba, em chạy mã C trên vi điều khiển STM32: hơn một triệu rưỡi nhịp không lỡ nhịp nào, tính lâu nhất 15 micrô giây trong chu kỳ 1 mili giây."),
]


def plant(prs):
    s = page(prs, "Mô hình và cách so sánh", STEP)
    top, mid, bottom, low = 1.8, 2.62, 3.44, 3.84
    for x, w, name, png, pw, ratio in [(2.35, 2.3, "Cột lái", "cot_lai_3D.png", 1.2, 1),
                                       (5.95, 2.5, "Lốp", "banh_xe_3D.png", 1.2, 1),
                                       (9.75, 2.0, "Thân xe", "than_xe_3D.png", 1.85, 0.625)]:
        block(s, x, top, w, bottom - top, "")
        picture(s, png, x + (w - pw) / 2, top + 0.03 + (1.2 - pw * ratio) / 2, pw)
        label(s, x, bottom - 0.4, w, 0.36, name, size=18, color=NAVY, bold=True)
    # inputs of the column
    label(s, LEFT, 2.1, 1.0, 0.36, "góc lái θ_{1}", size=16, align=L)
    line(s, 1.8, 2.28, 2.35, 2.28, arrow=True)
    label(s, LEFT, 2.78, 1.05, 0.36, "trợ lực T_{a}", size=16, align=L)
    line(s, 1.8, 2.96, 2.35, 2.96, arrow=True)
    # column -> tyre -> body
    line(s, 4.65, mid, 5.95, mid, arrow=True)
    label(s, 4.65, mid - 0.4, 1.25, 0.36, "góc bánh xe", size=16)
    line(s, 8.45, mid, 9.75, mid, arrow=True)
    label(s, 8.45, mid - 0.4, 1.25, 0.36, "lực ngang", size=16)
    line(s, 11.75, mid, 12.2, mid, arrow=True)
    label(s, 12.22, mid - 0.18, 0.36, 0.36, "a_{y}", size=16)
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
    label(s, 4.45, 1.24, 1.93, 0.34, "hệ số bám μ", size=16, color=RED, bold=True, align=R, math=True)
    line(s, 6.5, 1.3, 6.5, top, color=RED, width=2, arrow=True)
    line(s, 6.5, bottom, 6.5, low, color=RED, width=2)
    line(s, 6.5, low, 4.1, low, color=RED, width=2)
    line(s, 4.1, low, 4.1, bottom, color=RED, width=2, arrow=True)
    label(s, 4.1, low + 0.02, 2.4, 0.34, "phản lực T_{r}", size=16, color=RED, bold=True)
    line(s, 2.85, bottom, 2.85, low + 0.3, color=RED, width=2, arrow=True)
    label(s, LEFT, low - 0.06, 2.0, 0.36, "tay lái cảm nhận T_{s}", size=16, color=RED, bold=True, align=L)

    y = table(s, 4.5, (1.9, 4.9, 5.03), [
        ("Bộ điều khiển", "Gồm", "Để biết điều gì"),
        ("Map", "bản đồ và khâu bù", "Mốc so sánh: chỉ có bản đồ thì lệch bao nhiêu"),
        ("PID", "PID thay hẳn bản đồ", "Bỏ bản đồ thì được gì, mất gì"),
        ("MapPID", "bản đồ, khâu bù và nhánh PID", "Đề xuất của đề án")], pitch=0.44, size=18)
    text(s, LEFT, y + 0.08, RIGHT - LEFT, 0.3, "Ba bộ chạy trên cùng một xe mô phỏng, cùng góc vô-lăng, cùng nhiễu cảm biến. Bộ điều khiển không đo μ.",
         size=14, color=GREY, math=True)
    return s


def tuning(prs):
    s = page(prs, "Chọn tham số công bằng", STEP)
    w = 6.3
    h = thesis_figure(s, "ch4", "Hinh_4_3_Pareto.png", LEFT - 0.05, 1.4, w)
    caption(s, LEFT, 1.45 + h, w, "Mỗi điểm là một bộ tham số. Vòng tròn đen là thiết kế được chọn.")
    x = 7.45
    head(s, x, 1.4, RIGHT - x, "Một quy tắc cho cả ba bộ")
    bullets(s, x, 1.8, RIGHT - x, 1.9, [
        "Cùng một bài lái 140 s, chín vận tốc từ 20 đến 100 km/h, có đoạn đổi hệ số bám",
        "Loại các bộ dễ mất ổn định",
        "Lấy bộ có J = R · S nhỏ nhất: vừa bám sát vừa êm"], size=17)
    y = table(s, 3.75, (2.33, 0.9, 0.9, 1.0), [
        ("", "Map", "PID", "MapPID"),
        ("Sai số bám R (%)", "12.1", "3.22", "2.53"),
        ("Độ ồn S (N·m)", "0.440", "0.778", "0.795"),
        ("J = R · S", "5.31", "2.51", "2.01")], pitch=0.42, x0=x, center=(1, 2, 3), size=17)
    bullets(s, x, y + 0.2, RIGHT - x, 1.2, [
        "MapPID giữ nguyên bản đồ của Map, chỉ chọn bốn tham số PID",
        "Map: không có điểm nào giữ cua trong 10 %, nên chọn theo điều kiện ổn định"], size=16)
    return s


def slippery(prs):
    s = page(prs, "Kết quả trên đường trơn", STEP)
    # stored run of the thesis figure, drawn by render_slip_zoom.py with a closer torque axis
    w = 5.75
    pic = picture(s, "slip_zoom.png", LEFT - 0.05, 1.35, w)
    caption(s, LEFT, 1.42 + pic.height / 914400, w, "Giữ cua ở 60 km/h, góc vô-lăng không đổi. Trục mô-men được phóng to.")
    x = 6.95
    head(s, x, 1.4, RIGHT - x, "Tay lái lệch so với mục tiêu (%), âm là nhẹ hơn")
    y = table(s, 1.85, (2.43, 1.05, 1.05, 1.1), [
        ("Mặt đường", "Map", "PID", "MapPID"),
        ("μ = 0.5", "−1.52", "−0.15", "−0.16"),
        ("μ = 0.33", "−6.42", "−0.02", "−0.05"),
        ("Vũng nước, μ = 0.2", "−12.6", "−0.84", "−0.51")], pitch=0.5, x0=x, center=(1, 2, 3), size=18)
    text(s, x, y + 0.08, RIGHT - x, 0.3, "Vũng nước dài 2 s ở 80 km/h: trung bình trong lúc quá độ.", size=14, color=GREY)
    bullets(s, x, y + 0.6, RIGHT - x, 2.3, [
        "Đường càng trơn, tay lái của Map càng nhẹ",
        "PID và MapPID giữ sát mục tiêu mà không cần biết hệ số bám",
        "Chỉ xét các bậc mà xe còn giữ được cua"], size=18)
    return s


def dry_and_fast(prs):
    s = page(prs, "Kết quả khi giữ cua và đánh lái nhanh", STEP)
    label(s, LEFT + 2.1, 1.35, 3.9, 0.36, "Sai số bám E_{RMS} (N·m)", size=17, color=NAVY, bold=True)
    label(s, LEFT + 6.0, 1.35, 2.85, 0.36, "Độ ồn trợ lực S (N·m)", size=17, color=NAVY, bold=True, math=True)
    y = table(s, 1.75, (2.1, 0.95, 0.95, 1.0, 1.0, 0.9, 0.9, 1.05), [
        ("Bài lái", "Map", "PID", "MapPID", "Giảm", "Map", "PID", "MapPID"),
        ("Giữ cua đường khô", "1.059", "0.250", "0.250", "4.2 lần", "0.198", "0.565", "0.515"),
        ("Đánh lái liên tục", "1.451", "0.200", "0.222", "6.5 lần", "0.290", "0.890", "0.756")],
        pitch=0.5, center=range(1, 8), size=17)
    text(s, LEFT, y + 0.06, 8.8, 0.3, "Giảm: MapPID so với Map. Trung bình năm chuỗi nhiễu cảm biến.", size=14, color=GREY)
    y += 0.6
    w, x2 = 4.2, LEFT + 4.55
    head(s, LEFT, y, w, "MapPID so với Map")
    bullets(s, LEFT, y + 0.4, w, 2.3, ["Bám sát hơn 4.2 và 6.5 lần, bản đồ giữ nguyên",
                                       "Khoảng một nửa sai số của Map do ma sát cột lái; bỏ ma sát vẫn giảm 3.5 và 3.4 lần",
                                       "Đổi lại trợ lực ồn hơn"], size=17)
    head(s, x2, y, w, "MapPID so với PID")
    bullets(s, x2, y + 0.4, w, 2.3, ["Êm hơn 8.9 % và 15.1 %", "Giữ cua: bám ngang nhau", "Đánh lái nhanh: bám kém hơn 10.9 %, vì nhánh PID có độ lợi nhỏ hơn"],
            size=17)
    # change of lane, column (b) of the figure
    x, w = 10.0, 2.55
    h = thesis_figure(s, "ch4", "Hinh_4_8_WEAVE.png", x, 1.35, w, top=0.055, left=0.672)
    for k, (name, color) in enumerate((("Map", MAP), ("PID", PID), ("MapPID", MAPPID))):
        label(s, x + 1.45, 1.52 + k * h * 0.318, 0.95, 0.28, name, size=14, color=color, bold=True, align=R)
    text(s, x - 0.1, 1.4 + h, w + 0.1, 0.45, ["Mô-men tay lái (N·m) khi chuyển làn.", "Nét đứt: mục tiêu."], size=12, color=GREY, align=C, spacing=1.0)
    return s


def checks(prs):
    s = page(prs, "Kiểm tra độ tin cậy", STEP)
    y = table(s, 1.4, (3.7, 4.5, 3.63), [
        ("Kiểm gì", "Kết quả", "Cho biết"),
        (["Đổi thông số lốp", [("cánh tay đòn tăng 25 %", GREY, False)]],
         ["Map lệch từ 9.5 % lên hơn 54 %", "MapPID vẫn 0.64 %"], "MapPID ít phụ thuộc thông số lốp"),
        (["Đối chiếu xe thật", [("số đo công khai, xe Golf VII", GREY, False)]],
         ["Sai số gia tốc ngang: có lốp 20.6 %,", "bỏ lốp 67.5 %"], "Phần lốp trong mô hình là cần thiết"),
        (["Chạy trên vi điều khiển", [("mã C, chip STM32F411", GREY, False)]],
         ["0 nhịp lỡ trong hơn 1.5 triệu nhịp", "Tính lâu nhất 15.1 µs, chu kỳ là 1000 µs"], "Chạy đúng và kịp thời gian")],
        pitch=0.82, head_pitch=0.46, size=17)
    h = 6.42 - y - 0.15
    w = h * 2090 / 1300
    thesis_figure(s, "ch5", "STM32_PIL.jpg", LEFT, y + 0.2, w)
    caption(s, LEFT, y + 0.23 + h, w, "Hệ thử trên vi điều khiển")
    x = LEFT + w + 0.5
    head(s, x, y + 0.3, RIGHT - x, "Chưa kiểm được")
    bullets(s, x, y + 0.7, RIGHT - x, 1.5, ["Số đo xe thật chỉ có đường khô, chưa có mô-men trên cột lái",
                                            "Trên vi điều khiển, chiếc xe vẫn là mô phỏng trên máy tính"], size=17)
    return s


SLIDES = (plant, tuning, slippery, dry_and_fast, checks)
