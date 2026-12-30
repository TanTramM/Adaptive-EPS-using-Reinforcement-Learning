# Part 02 of the defence deck: work done and its results (slides 10-13). Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import (C, GREY, L, LEFT, MAP, MAPPID, NAVY, PID, R, RIGHT, bullets, caption, head, label, page, picture, table, text,
                    thesis_figure)

STEP = "Thực hiện và kết quả"
NOTES = [
    ("Chọn tham số cho ba bộ",
     "Trên cùng chiếc xe em so ba bộ: Map chỉ có bản đồ, PID thay hẳn bản đồ, và MapPID là đề xuất. Ba bộ dùng chung bài lái 140 giây "
     "và chung quy tắc: loại bộ dễ mất ổn định, rồi lấy bộ cân bằng nhất giữa bám sát và êm, tức tích J nhỏ nhất. MapPID 2.01, PID 2.51, "
     "Map 5.31. Riêng Map không có bộ nào vừa qua phép thử bền vững vừa lệch dưới 10 % trên bài này. Sau bước này tham số được khóa lại, "
     "đem sang các bài lái mới."),
    ("Kết quả khi đường trơn dần",
     "Đây là kết quả quan trọng nhất. Xe giữ cua ở 60 km/h, góc vô-lăng không đổi, mặt đường trơn dần qua hai bậc. Trên hình, đường xanh "
     "dương là Map, cam là PID, xanh lá là MapPID, nét đứt là mục tiêu. Tay lái của Map nhẹ dần so với mục tiêu: 1.5 %, rồi 6.4 %, càng "
     "trơn càng lệch, đúng như công thức ở phần đầu. Thêm nhánh PID thì tay lái bám lại mục tiêu: lệch không quá 0.16 %, dù không biết "
     "hệ số bám. Đi qua vũng nước dài 2 giây, tay lái của Map nhẹ hơn mục tiêu trung bình 12.6 %, "
     "còn MapPID chỉ 0.51 %; sai số hiệu dụng cũng nhỏ hơn khoảng 8 lần. Trên đường khô khi cua gắt, bản đồ bị chặn độ dốc nên Map nặng hơn mục tiêu 32.3 %, còn hai bộ "
     "có PID lệch dưới 0.05 %."),
    ("Kết quả khi giữ cua và đánh lái nhanh",
     "Hai bài còn lại là giữ cua trên đường khô và đánh lái liên tục. So với Map, MapPID giảm sai số bám 4.2 lần và 6.5 lần. Khoảng một nửa "
     "sai số của Map do ma sát khô ở cột lái; bỏ ma sát ở cả ba bộ, MapPID vẫn giảm 3.5 và 3.4 lần. Đổi lại trợ lực ồn hơn Map. "
     "So với PID, MapPID êm hơn 8.9 % và 15.1 %, bám ngang nhau khi giữ cua, nhưng kém 10.9 % khi đánh lái nhanh."),
    ("Kiểm tra độ tin cậy",
     "Em kiểm lại ba việc. Một, tăng cánh tay đòn của lốp, thông số đề án tự chọn, thêm 25 %: Map lệch từ 9.5 % lên hơn 54 %, MapPID vẫn "
     "0.64 %. Hai, em thử mô hình với số đo công khai của xe Golf VII: có lốp sai 20.6 %, bỏ lốp sai 67.5 %, nên phần lốp là cần. "
     "Ba, chạy mã C trên STM32: hơn một triệu rưỡi nhịp không lỡ nhịp nào, tính lâu nhất 15 micrô giây trong chu kỳ 1 mili giây."),
]


def tuning(prs):
    s = page(prs, "Chọn tham số cho ba bộ", STEP)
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
        "Map: không bộ nào vừa qua phép thử bền vững vừa giữ cua trong 10 %, nên bỏ điều kiện này cho Map"], size=16)
    return s


def slippery(prs):
    s = page(prs, "Kết quả khi đường trơn dần", STEP)
    # stored run of the thesis figure, drawn by render_slip_zoom.py with a closer torque axis
    w = 5.75
    pic = picture(s, "slip_zoom.png", LEFT - 0.05, 1.35, w)
    caption(s, LEFT, 1.42 + pic.height / 914400, w, "Giữ cua ở 60 km/h, góc vô-lăng không đổi. Trục mô-men được phóng to.")
    x = 6.95
    head(s, x, 1.4, RIGHT - x, "Giữ cua, đã ổn định: lệch so với mục tiêu (%)")
    y = table(s, 1.82, (2.43, 1.05, 1.05, 1.1), [
        ("Mặt đường", "Map", "PID", "MapPID"),
        ("μ = 0.5", "−1.52", "−0.15", "−0.16"),
        ("μ = 0.33", "−6.42", "−0.02", "−0.05"),
        ("Đường khô, cua gắt", "+32.3", "< 0.05", "< 0.05")], pitch=0.41, x0=x, center=(1, 2, 3), size=17)
    text(s, x, y + 0.05, RIGHT - x, 0.3, "Âm là nhẹ hơn mục tiêu. Cua gắt: 45 km/h, 0.35 g.", size=13, color=GREY)
    head(s, x, y + 0.45, RIGHT - x, "Qua vũng nước 2 s ở 80 km/h (quá độ)")
    y = table(s, y + 0.87, (2.43, 1.05, 1.05, 1.1), [
        ("μ từ 0.8 xuống 0.2", "Map", "PID", "MapPID"),
        ("Lệch trung bình (%)", "−12.6", "−0.84", "−0.51"),
        ("Sai số RMS (N·m)", "0.38", "0.09", "0.05")], pitch=0.41, x0=x, center=(1, 2, 3), size=17)
    bullets(s, x, y + 0.2, RIGHT - x, 1.4, [
        "Có nhánh PID, tay lái giữ sát mục tiêu mà không cần biết hệ số bám",
        "Qua vũng nước, Map nhẹ đi 12.6 %, MapPID chỉ 0.51 %"], size=17)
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
    h = thesis_figure(s, "ch4", "Hinh_4_8_WEAVE.png", x, 1.35, w, top=0.083, left=0.672)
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
        (["Thử với số đo xe thật", [("số đo công khai, xe Golf VII", GREY, False)]],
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


SLIDES = (tuning, slippery, dry_and_fast, checks)
