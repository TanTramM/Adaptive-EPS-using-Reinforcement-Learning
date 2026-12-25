# Part 02 of the defence deck: controllers. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
import os

from pptx import Presentation
from pptx.util import Inches

from common import C, GREY, INK, L, MAP, MAPPID, NAVY, PALE, PID, line, text
from part_00 import LEFT, RIGHT, block, bullets, head, label, page
from part_01 import formulas, symbols, thesis_figure

BUILD = {"Map": MAP, "PID": PID, "MapPID": MAPPID}    # controller colours, as in the MATLAB figures

NOTES = [
    ("Hiệu chỉnh bản đồ trên đường khô",
     "Bộ thứ nhất là Map, tức bản đồ trợ lực như trên xe hiện nay. Bản đồ cần một bảng ban đầu: ở mỗi vận tốc, khi tay lái "
     "chịu chừng này thì động cơ phải cấp chừng nào. Trên xe thật bảng này được chỉnh bằng thực nghiệm, còn em tính ngược từ "
     "mô hình trên đường khô. Chọn một vận tốc và một gia tốc ngang. Tra bảng mục tiêu được mô-men tay lái mong muốn. Cũng từ "
     "gia tốc ngang đó, suy ra lực ngang cầu trước, rồi góc trượt, vệt lốp và mô-men phản lực. Phần chênh giữa phản lực và mục "
     "tiêu là trợ lực động cơ phải cấp. Ví dụ ở 60 km/h và 0.1 g: mục tiêu 2.1, phản lực 2.67, nên cần trợ 0.57 N·m. Ở 0.3 g: "
     "mục tiêu 2.8, phản lực 7.64, nên cần trợ 4.84 N·m. Làm vậy cho 17 vận tốc và cả dải gia tốc ngang thì được bảng ban đầu."),
    ("Bảng tra trợ lực và trần độ dốc",
     "Mỗi chấm đen trên hình là một điểm vừa tính ở slide trước, tại 60 km/h. Nếu nối thẳng qua mọi chấm thì bản đồ rất dốc, "
     "vì mục tiêu tăng rất chậm còn phản lực tăng nhanh. Bản đồ dốc quá thì vòng điều khiển dễ dao động và khuếch đại nhiễu, "
     "vì vậy độ dốc bị chặn ở K max, là đường màu xanh. Phần tô màu cam là chỗ bản đồ cấp thiếu so với nhu cầu. Quanh tâm "
     "lái có vùng chết 0.3 N·m, ở đó bản đồ không trợ lực, để nhiễu cảm biến không làm giật lệnh khi đi thẳng. Làm như vậy ở "
     "17 vận tốc, ghép lại thành bảng tra hai chiều theo vận tốc và mô-men tay lái, lái trái thì đổi dấu. Sau bản đồ còn có "
     "khâu bù sớm pha và trễ pha, em xin nói ngay sau đây."),
    ("Khâu bù sớm – trễ pha",
     "Bản đồ chỉ cho biết cần trợ bao nhiêu, còn khâu bù quyết định lực đó tới sớm hay muộn. Có hai khâu mắc nối tiếp. "
     "Khâu sớm pha đưa lệnh đi trước một chút, bù phần chậm của động cơ để hãm dao động của cột lái, nhưng nó phóng to nhiễu "
     "cảm biến, riêng khâu này tới 20 lần. Khâu trễ pha làm ngược lại: lệnh đổi từ từ nên gợn nhiễu bị làm nhỏ, đổi lại lệnh "
     "tới chậm hơn. Hai khâu không triệt tiêu nhau vì mỗi khâu tác dụng mạnh nhất ở một tốc độ thay đổi khác nhau, như bảng "
     "bên dưới. Ví dụ đánh lái từ tốn thì lệnh còn khoảng 97 %, còn ở khoảng 10 lần mỗi giây, là vùng cột lái dao động, lệnh "
     "được đưa đi trước. Khi giữ yên vô-lăng thì khâu bù cho đúng giá trị của bản đồ. Bốn hằng số thời gian được chọn cùng K max "
     "ở bước hiệu chỉnh, và MapPID giữ nguyên chúng."),
    ("Sai lệch tĩnh của Map",
     "Bản đồ chỉnh cho đường khô, vậy ra đường trơn thì sao? Khi giữ cua, mô-men tay lái cộng trợ lực của bản đồ phải bằng "
     "mô-men phản lực. Cùng một khúc cua, đường trơn làm phản lực giảm, thì mô-men tay lái giảm theo một lượng bằng độ giảm "
     "đó chia cho một cộng độ dốc bản đồ. Độ dốc đã bị chặn ở K max nên lượng giảm này không bao giờ về 0. Ví dụ ở 60 km/h "
     "và 0.3 g, hệ số bám giảm từ 0.8 xuống 0.35 thì bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 % so với mục tiêu. "
     "Trên hình, đường chấm nằm dưới đường mục tiêu màu đen là vì vậy. Còn đường liền vọt lên ở cua gắt là do bản đồ cấp "
     "thiếu như slide trước. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa."),
    ("Bộ điều khiển PID",
     "Bộ thứ hai bỏ hẳn bản đồ, dùng PID bám thẳng mô-men mục tiêu. Sai số là mô-men tay lái đo được trừ mô-men mục tiêu. "
     "Sai số dương nghĩa là tay lái đang nặng hơn mong muốn, nên bộ điều khiển tăng trợ lực. Khâu tích phân làm sai số về 0 "
     "khi giữ cua, và có thêm phần chống bão hòa để không cộng dồn khi lệnh đã chạm giới hạn. Khâu vi phân chỉ lấy trên mô-men đo "
     "và có lọc, để lệnh không giật khi mục tiêu thay đổi. Cách này hết lệch, nhưng khi giữ cua thì khâu tích phân phải tự "
     "gánh toàn bộ trợ lực, vì không còn bản đồ."),
    ("Ba cải tiến của bộ PID",
     "Bộ PID của đề án không phải công thức PID cơ bản trong sách, mà dùng ba cải tiến quen thuộc khi triển khai thực tế. "
     "Thứ nhất, khâu vi phân chỉ lấy đạo hàm của mô-men đo, không lấy đạo hàm của mục tiêu. Mục tiêu tính từ cảm biến nên nhảy "
     "từng nấc; nếu đạo hàm cả sai số thì một nấc 0.2 N·m sinh ra một xung lệnh khoảng 6 N·m. Thứ hai, khâu vi phân đi qua bộ lọc "
     "bậc nhất, để nhiễu không bị khuếch đại vô hạn. Thứ ba, chống bão hòa tích phân kiểu tính ngược: khi lệnh bị chặn ở giới hạn "
     "trợ lực, phần bị chặn được trả về khâu tích phân để nó không cộng dồn. Ngoài ra dấu sai số đảo so với sách, vì tăng trợ lực "
     "làm mô-men tay lái giảm. MapPID dùng đúng cấu trúc PID này, chỉ khác bộ tham số. Bốn tham số phải chọn là "
     "K p, T i, T d và hệ số lọc N."),
    ("Bộ điều khiển MapPID",
     "Đây là bộ đề xuất của đề án. Bản đồ và khâu bù giữ nguyên, mắc thêm một nhánh PID song song, rồi cộng hai lệnh lại. "
     "Khi giữ cua, sai số về 0 và nhánh PID cấp đúng phần còn thiếu: nhu cầu trợ lực trừ đi phần bản đồ đã cấp. Ở chỗ bản đồ "
     "khớp nhu cầu trên đường khô, phần này bằng 0, bản đồ gánh hết. Đường trơn thì phản lực giảm, phần này âm, tức là "
     "nhánh PID rút bớt đúng lượng trợ lực thừa mà không cần biết hệ số bám. Chỗ bản đồ bị chặn độ dốc thì nó dương, bù phần "
     "thiếu. Có một mặt trái là gần giới hạn bám, tay lái được giữ đúng mục tiêu nên cảm giác nhẹ đi báo sắp trượt có thể bị "
     "che, đề án chưa khảo sát vùng này. Cả ba bộ đều có tham số phải chọn, và phần tiếp theo là cách chọn sao cho công bằng."),
]


def caption(s, x, y, w, value):
    text(s, x, y, w, 0.25, value, size=12, color=GREY, align=C)


def map_points(prs):
    s = page(prs, "Hiệu chỉnh bản đồ trên đường khô", 3)
    # how one point of the first table is obtained
    block(s, 0.75, 1.68, 1.95, 0.8, ["Chọn một điểm", "(v, a_{y})"], size=16, math=True)
    block(s, 3.6, 1.35, 2.7, 0.62, "Bảng mục tiêu (Bảng 2.1)", size=16)
    block(s, 3.6, 2.19, 2.7, 0.62, "Mô hình giữ cua, μ = 0.8", size=16, math=True)
    block(s, 7.45, 1.68, 1.6, 0.8, "Lấy hiệu", size=16)
    block(s, 10.25, 1.68, 2.33, 0.8, ["Một điểm của", "bảng ban đầu"], size=16, color=MAP)
    line(s, 2.7, 2.08, 3.15, 2.08)
    line(s, 3.15, 1.66, 3.15, 2.50)
    line(s, 3.15, 1.66, 3.6, 1.66, arrow=True)
    line(s, 3.15, 2.50, 3.6, 2.50, arrow=True)
    for y, sym, to in ((1.66, "T_{ref}", 1.90), (2.50, "T_{r}", 2.26)):
        line(s, 6.3, y, 6.9, y)
        line(s, 6.9, y, 6.9, to)
        line(s, 6.9, to, 7.45, to, arrow=True)
        label(s, 6.3, y - 0.38, 0.6, 0.36, sym, size=16, math=True)
    line(s, 9.05, 2.08, 10.25, 2.08, arrow=True)
    label(s, 9.05, 1.68, 1.2, 0.36, "T_{s,cal}, T_{a,cal}", size=16, math=True)
    line(s, LEFT, 3.0, RIGHT, 3.0, color=PALE, width=0.75)
    formulas(s, LEFT, 3.14, [
        ("Lưới hiệu chỉnh (3.16)", ["v = 20, 25, …, 100 km/h",
                                    "a_{y} = 0.1 g đến a_{y,lim}(v), bước 0.005 g",
                                    "a_{y,lim}(v) = min[a_{y,max}(v, 0.8), 0.4 g]"]),
        ("Mô-men phản lực khi giữ cua", ["F_{yf} = m · a_{y} · l_{r} / (l_{f} + l_{r})",
                                         "T_{r} = F_{yf} · (e_{c} + t_{p}) / n_{st}"])], right=6.6)
    x = 6.9
    y = formulas(s, x, 3.14, [
        ("Điểm hiệu chỉnh (3.18), (3.19)", ["T_{s,cal} = T_{ref}(v, a_{y})",
                                            "T_{a,cal} = T_{r}(v, a_{y}, μ = 0.8) − T_{ref}(v, a_{y})"])])
    symbols(s, x, y - 0.04, [("a_{y,max}", "gia tốc ngang lớn nhất trên đường khô"),
                             ("F_{yf}", "lực ngang cầu trước, từ đó ra góc trượt"),
                             ("t_{p}, e_{c}", "vệt lốp, cánh tay đòn cơ khí"),
                             ("m, l_{f}, l_{r}", "khối lượng xe, vị trí trọng tâm"),
                             ("n_{st}", "tỉ số truyền lái")], col=1.45, pitch=0.34)
    return s


def map_controller(prs):
    s = page(prs, "Bảng tra trợ lực và trần độ dốc", 3)
    w = 5.55
    h = thesis_figure(s, "ch3", "Hinh_3_3_Map_60.png", LEFT - 0.05, 1.5, w)
    caption(s, LEFT, 1.6 + h, w, "Hình 3.3 của đề án, tại 60 km/h")
    x = 6.7
    y = formulas(s, x, 1.35, [
        ("Vùng chết quanh tâm lái", ["M = 0  khi  |T_{s}| ≤ T_{s0}"]),
        ("Chặn độ dốc bản đồ (3.20)", ["M_{k} = max{0, min[T_{a,k}, M_{k−1} + K_{max} · (T_{s,k} − T_{s,k−1})]}"]),
        ("Hai chiều đánh lái (3.21)", ["M(v, −T_{s}) = −M(v, T_{s})"])])
    symbols(s, x, y + 0.1, [("T_{s,k}, T_{a,k}", "điểm hiệu chỉnh thứ k"),
                            ("M_{k}", "trợ lực của bản đồ tại điểm k"),
                            ("T_{s0}", "nửa bề rộng vùng chết, 0.3 N·m"),
                            ("K_{max}", "độ dốc lớn nhất cho phép")])
    return s


def table(s, y, widths, rows, pitch=0.36, size=16, x0=LEFT, head_pitch=None, center=()):
    """Plain table: navy rules above and below, pale rules between rows; the first row is the header.
    center: columns whose cells are centred (numbers). A cell named Map, PID or MapPID gets the colour
    of that controller."""
    x1 = x0 + sum(widths)
    line(s, x0, y, x1, y, color=NAVY, width=1.25)
    for i, row in enumerate(rows):
        x, h = x0, head_pitch or pitch if i == 0 else pitch
        for k, (w, cell) in enumerate(zip(widths, row)):
            named = cell in BUILD
            label(s, x + 0.05, y, w - 0.1, h, cell, size=size, bold=i == 0 or named,
                  color=BUILD[cell] if named else NAVY if i == 0 else INK, align=C if k in center else L, math=True)
            x += w
        y += h
        end = i == len(rows) - 1
        line(s, x0, y, x1, y, color=NAVY if end or i == 0 else PALE, width=1.25 if end or i == 0 else 0.75)
    assert y < 6.85, y
    return y


def compensator(prs):
    s = page(prs, "Khâu bù sớm – trễ pha", 3)
    text(s, LEFT, 1.3, 5.6, 0.3, "Hàm truyền mỗi khâu (2.18)", size=16, color=GREY)
    label(s, LEFT, 1.62, 5.6, 0.42, "G_{i}(s) = (τ_{i,in} · s + 1) / (τ_{i,out} · s + 1)", size=18, color=NAVY,
          align=L, math=True)
    text(s, 6.9, 1.3, 5.6, 0.3, "Mắc nối tiếp sau bản đồ", size=16, color=GREY)
    label(s, 6.9, 1.62, 5.6, 0.42, "u_{map} = G_{1}(s) · G_{2}(s) · M(v, T_{s})", size=18, color=NAVY, align=L, math=True)
    line(s, LEFT, 2.2, RIGHT, 2.2, color=PALE, width=0.75)
    for x, name, value, items in [
            (LEFT, "Khâu 1: sớm pha", "τ_{1,in} = 29.8 ms  >  τ_{1,out} = 1.49 ms",
             ["Đưa lệnh đi trước, hãm dao động cột lái", "Phóng to nhiễu nhanh, tối đa 20 lần"]),
            (6.9, "Khâu 2: trễ pha", "τ_{2,in} = 35.6 ms  <  τ_{2,out} = 93.6 ms",
             ["Làm nhỏ gợn nhiễu nhanh, còn 0.38 lần", "Đổi lại lệnh trợ lực tới chậm hơn"])]:
        head(s, x, 2.32, 5.6, name)
        label(s, x, 2.68, 5.6, 0.42, value, size=18, color=NAVY, align=L, math=True)
        bullets(s, x, 3.14, 5.6, 0.7, items)
    text(s, LEFT, 4.05, 11.8, 0.3, "Tác dụng chung của hai khâu, với giá trị của bộ Map (Bảng 2.2 của đề án)",
         size=14, color=GREY)
    table(s, 4.42, (3.3, 3.2, 5.33), [
        ("Lệnh thay đổi", "Tình huống", "Khâu bù làm gì"),
        ("Không đổi", "Giữ yên vô-lăng khi vào cua đều", "Giữ đúng giá trị của bản đồ"),
        ("Chậm, 1 lần trong 2 giây", "Đánh lái từ tốn", "Giữ gần đủ (khoảng 97 %), tới chậm khoảng 0.03 giây"),
        ("Khá nhanh, 2 lần mỗi giây", "Đánh lái dồn dập", "Còn khoảng 76 % giá trị"),
        ("Nhanh, khoảng 10 lần mỗi giây", "Cột lái dao động", "Đưa lệnh đi trước để hãm dao động"),
        ("Rất nhanh", "Nhiễu cảm biến", "Phóng to nhiều nhất khoảng 7.6 lần")])
    return s


def map_static_error(prs):
    s = page(prs, "Sai lệch tĩnh của Map", 3)
    w = 5.75
    h = thesis_figure(s, "ch3", "Hinh_3_4_Ts_static_Map.png", LEFT - 0.05, 1.55, w, crop_top=0.0515)
    caption(s, LEFT, 1.65 + h, w, "Hình 3.4 của đề án, tại 60 km/h")
    x = 7.0
    y = formulas(s, x, 1.45, [
        ("Cân bằng khi giữ cua", ["T_{s} + M(v, T_{s}) = T_{r}(v, a_{y}, μ)"]),
        ("Khi hệ số bám giảm, cùng v và a_{y}", ["ΔT_{s} = ΔT_{r} / (1 + s),   0 ≤ s ≤ K_{max}",
                                               "|ΔT_{s}| ≥ |ΔT_{r}| / (1 + K_{max})"])])
    symbols(s, x, y + 0.1, [("M(v, T_{s})", "trợ lực của bản đồ"),
                            ("ΔT_{s}", "thay đổi mô-men thanh xoắn"),
                            ("ΔT_{r}", "thay đổi mô-men phản lực"),
                            ("s", "độ dốc trung bình của bản đồ"),
                            ("K_{max}", "độ dốc lớn nhất cho phép")])
    return s


def loop_slide(prs, title, png, fig, groups, rows, col, split=6.9, w=10.4):
    """Closed-loop diagram of the thesis on top, equations bottom left, symbols bottom right."""
    s = page(prs, title, 3)
    h = thesis_figure(s, "ch3", png, (13.333 - w) / 2, 1.2, w)
    caption(s, LEFT, 1.2 + h + 0.02, RIGHT - LEFT, fig)
    y = 1.2 + h + 0.34
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    formulas(s, LEFT, y + 0.1, groups, right=split - 0.2)
    symbols(s, split, y + 0.1, rows, col=col, pitch=0.34, rule=False)
    return s


def pid_controller(prs):
    return loop_slide(prs, "Bộ điều khiển PID", "Hinh_3_5_PID.png", "Hình 3.5 của đề án", [
        ("Ba thành phần của lệnh trợ lực", ["u_{P} = K_{p} · e_{T},   e_{T} = T_{s,m} − T_{ref}",
                                            "u_{I} = ∫(K_{i} · e_{T} + K_{aw} · ΔT_{a}) dt",
                                            "u_{D} = K_{d} · dT_{s,f}/dt"])],
        [("e_{T}", "sai số mô-men"),
         ("K_{p}, K_{i}, K_{d}", "hệ số tỉ lệ, tích phân, vi phân"),
         ("T_{s,m}, T_{s,f}", "mô-men đo, mô-men đo sau lọc"),
         ("ΔT_{a}, K_{aw}", "phần lệnh bị chặn, hệ số chống bão hòa")], col=1.45, w=9.9)


def pid_changes(prs):
    s = page(prs, "Ba cải tiến của bộ PID", 3)
    table(s, 1.45, (2.25, 2.55, 4.05, 2.98), [
        ("Khâu", "PID thường (2.19)", "PID của đề án", "Để làm gì"),
        ("Sai số", "e = y_{sp} − y", "e_{T} = T_{s,m} − T_{ref}", "tăng trợ lực làm T_{s} giảm"),
        ("Vi phân", "K_{d} · de/dt", "K_{d} · dT_{s,f}/dt   (c = 0)", "T_{ref} nhảy nấc không tạo xung"),
        ("Lọc vi phân", "không có", "τ_{f} · dT_{s,f}/dt + T_{s,f} = T_{s,m}", "hạn chế khuếch đại nhiễu"),
        ("Tích phân", "∫K_{i} · e dt", "∫(K_{i} · e_{T} + K_{aw} · ΔT_{a}) dt", "không cộng dồn khi bị chặn")],
        pitch=0.56)
    symbols(s, LEFT, 4.65, [("y_{sp}, y", "giá trị đặt, giá trị đo"),
                            ("τ_{f} = T_{d} / N", "hằng số thời gian lọc, N là hệ số lọc"),
                            ("ΔT_{a} = T_{a,lim} − T_{a,cmd}", "phần lệnh bị giới hạn trợ lực chặn lại"),
                            ("K_{aw} = 1 / √(T_{i} · T_{d})", "hệ số chống bão hòa tích phân"),
                            ("K_{i} = K_{p} / T_{i},  K_{d} = K_{p} · T_{d}", "bốn tham số cần chọn là K_{p}, T_{i}, T_{d} và N")], col=3.4)
    return s


def mappid_controller(prs):
    return loop_slide(prs, "Bộ điều khiển MapPID", "Hinh_3_6_MapPID.png", "Hình 3.6 của đề án", [
        ("Lệnh trợ lực", ["T_{a,cmd} = u_{map} + u_{PID}"]),
        ("Nhánh PID khi giữ cua (e_{T} = 0)", ["u_{PID,ss} = T_{r}(v, a_{y}, μ) − T_{ref} − M(v, T_{ref})"])],
        [("u_{map}", "lệnh của bản đồ và khâu bù"),
         ("u_{PID}", "lệnh của nhánh PID"),
         ("T_{r} − T_{ref}", "trợ lực cần có để đạt mục tiêu"),
         ("M(v, T_{ref})", "trợ lực bản đồ đã cấp")], col=1.45)


SLIDES = (map_points, map_controller, compensator, map_static_error, pid_controller, pid_changes, mappid_controller)
