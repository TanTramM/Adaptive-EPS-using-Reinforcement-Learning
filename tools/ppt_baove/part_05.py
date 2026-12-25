# Part 05 of the defence deck: measured car data and microcontroller. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import INK, L, NAVY, PALE, line, text
from part_00 import LEFT, RIGHT, bullets, head, label, page
from part_01 import thesis_figure
from part_02 import caption

NOTES = [
    ("Đối chiếu với dữ liệu đo trên xe thực",
     "Ở phần thử nghiệm, việc thứ nhất là đối chiếu phần lốp và thân xe với số đo công khai của một xe Volkswagen Golf VII. Em đưa góc bánh trước và vận tốc "
     "đo được vào mô hình, rồi so gia tốc ngang tính ra, là đường đỏ, với gia tốc ngang đo, là đường xám. Độ cứng lốp được nhận dạng trên các tệp khác "
     "với tệp dùng để chấm. Mô hình có lốp sai khoảng 21 %, còn bỏ lốp đi thì sai tới 67 %, nên phần lốp là cần thiết. Số đo này ủng hộ cấu trúc mô hình "
     "lốp và thân xe. Nó chưa kiểm được cột lái, mô-men phản lực và đường trơn, và bộ thông số mô phỏng của đề án không phải của chiếc xe này."),
    ("Cài đặt bộ điều khiển trên vi điều khiển",
     "Việc thứ hai là đưa ba bộ điều khiển xuống vi điều khiển thật, một chip STM32F411. Chip làm đúng phần việc của hộp điều khiển trên xe: tính mục tiêu, "
     "chạy bộ điều khiển, chặn giới hạn, mỗi 1 ms một lần. Máy tính đóng vai chiếc xe: mô phỏng cột lái, lốp, thân xe, cảm biến và động cơ theo thời gian "
     "thực. Hai bên trao đổi qua đường nối tiếp. Ảnh bên phải là hệ thử của em."),
    ("Kết quả trên vi điều khiển",
     "Kết quả: qua 15 lần chạy, hơn 1.5 triệu nhịp, chip không lỡ nhịp nào. Một lần tính lâu nhất là 15.1 micro giây, chỉ khoảng 1.5 % của chu kỳ 1 ms. "
     "Lệnh tính trên chip gần như trùng với bản tính trên máy tính. Hình bên trái là đường đi của một lệnh: máy tính gửi tín hiệu đo, chip chờ "
     "tới nhịp của mình, tính rồi gửi lệnh về. Cả vòng mất trung bình 2 đến 3 ms, gần hết là truyền và chờ, thời gian tính rất ngắn. "
     "Khi đưa trễ này vào mô phỏng thì kết quả hai bên gần như trùng nhau, tức là khác biệt do trễ truyền, không do mã. "
     "Thứ hạng sai số bám của ba bộ giữ nguyên. Bước này kiểm tra mã chạy đúng và kịp thời gian, chưa phải thử trên hệ lái thật."),
]


def facts(s, x, y, rows, col=1.75, pitch=0.62):
    """One key number per row: value, meaning (one or two lines)."""
    for value, meaning in rows:
        label(s, x, y, col, pitch, value, size=20, color=NAVY, bold=True, align=L)
        label(s, x + col, y, RIGHT - x - col, pitch, meaning, size=16, align=L, math=True)
        y += pitch
    return y


def golf(prs):
    s = page(prs, "Đối chiếu với dữ liệu đo trên xe thực", 6)
    w = 6.6
    h = thesis_figure(s, "ch5", "Hinh_XacThuc_Golf.png", LEFT - 0.05, 1.45, w)
    caption(s, LEFT, 1.5 + h, w, "Hình 5.1 của đề án. Xe Volkswagen Golf VII, số đo công khai [20].")
    x = 7.75
    head(s, x, 1.4, RIGHT - x, "Sai số gia tốc ngang, dải 0.1 đến 0.4 g")
    y = facts(s, x, 1.8, [("20.6 %", "có lốp, độ cứng lốp nhận dạng từ xe"),
                          ("35.2 %", "có lốp, thông số của đề án"),
                          ("67.5 %", "bỏ lốp, chỉ theo hình học lái")], col=1.3, pitch=0.42)
    text(s, x, y + 0.05, RIGHT - x, 0.3, "NRMSE: sai số RMS chia cho RMS của số đo.", size=14, color="6B7280")
    y += 0.5
    line(s, x, y, RIGHT, y, color=PALE, width=0.75)
    head(s, x, y + 0.12, RIGHT - x, "Kiểm được")
    bullets(s, x, y + 0.5, RIGHT - x, 0.4, ["Cấu trúc mô hình lốp và thân xe"])
    y += 1.0
    line(s, x, y, RIGHT, y, color=PALE, width=0.75)
    head(s, x, y + 0.12, RIGHT - x, "Chưa kiểm được")
    bullets(s, x, y + 0.5, RIGHT - x, 1.5, ["Cột lái, mô-men phản lực và đường trơn",
                                            "Thông số đề án không phải của xe này: độ cứng lốp nhận dạng chỉ bằng 40 % và 47 % của đề án"])
    return s


def pil_setup(prs):
    s = page(prs, "Cài đặt bộ điều khiển trên vi điều khiển", 6)
    w1, w2 = 6.5, 4.95
    h1 = thesis_figure(s, "ch5", "Hinh_PIL_CauTrucECU.png", LEFT - 0.05, 1.6, w1)
    caption(s, LEFT, 1.68 + h1, w1, "Hình 5.2 của đề án")
    h2 = thesis_figure(s, "ch5", "STM32_PIL.jpg", RIGHT - w2, 1.4, w2)
    caption(s, RIGHT - w2, 1.46 + h2, w2, "Hình 5.3 của đề án: hệ thử thực tế")
    y = 4.95
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    head(s, LEFT, y + 0.12, 5.6, "Vi điều khiển STM32F411: bộ điều khiển thật")
    bullets(s, LEFT, y + 0.5, 5.6, 1.2, ["Tính mục tiêu, chạy Map, PID hoặc MapPID, chặn giới hạn trợ lực",
                                         "Mã C, chu kỳ 1 ms theo bộ định thời của chip"])
    head(s, 7.05, y + 0.12, 5.5, "Máy tính: chiếc xe mô phỏng")
    bullets(s, 7.05, y + 0.5, 5.5, 1.2, ["Cột lái, lốp, thân xe, cảm biến và động cơ trợ lực",
                                         "Chạy theo thời gian thực, nối với chip qua đường nối tiếp"])
    return s


def pil_result(prs):
    s = page(prs, "Kết quả trên vi điều khiển", 6)
    w = 6.8
    h = thesis_figure(s, "ch5", "Hinh_PIL_HaiLuong.png", LEFT - 0.05, 1.65, w)
    caption(s, LEFT, 1.75 + h, w, "Hình 5.4 của đề án (sơ đồ minh họa): đường đi của một lệnh")
    x = 7.85
    facts(s, x, 1.4, [("0 nhịp lỡ", "trong 1 501 408 nhịp, 15 lần chạy"),
                      ("15.1 µs", "thời gian tính lâu nhất, chu kỳ là 1 ms"),
                      ("0.0014 N·m", "sai lệch lệnh lớn nhất so với bản tính trên máy tính"),
                      ("2.1–2.8 ms", "trễ trung bình của đường truyền hệ thử")], col=1.6, pitch=0.7)
    y = 5.4
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    bullets(s, LEFT, y + 0.15, RIGHT - LEFT, 1.2, [
        "Khác biệt với mô phỏng chủ yếu do trễ truyền, không do mã trên chip",
        "Thứ hạng sai số bám của ba bộ giữ như mô phỏng",
        "Xe vẫn là mô hình, một bo mạch, một chuỗi nhiễu: chưa phải thử trên hệ lái thật"])
    return s


SLIDES = (golf, pil_setup, pil_result)
