# Part 07 of the defence deck: appendix, shown only when the committee asks. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import C, GREY, INK, L, NAVY, PALE, first, line, text
from part_00 import LEFT, RIGHT, bullets, head, label, page
from part_01 import actuator_sensor
from part_02 import BUILD, map_static_error, table
from part_03 import tuning_metrics
from part_04 import metrics

NOTES = [
    ("Danh mục phụ lục",
     "Slide này để tra nhanh khi trả lời câu hỏi. Khi đang trình chiếu, bấm vào tên mục, hoặc gõ số slide rồi Enter để nhảy tới."),
    ("Thông số mô hình",
     "Các thông số cột lái lấy từ công trình đã nhận dạng trên xe thật [2]. Khối lượng, mô-men quán tính, kích thước xe và độ cứng lốp lấy từ [17]. Hai hệ số "
     "hình dạng lốp lấy từ ví dụ trong [18], chưa khớp cho một lốp cụ thể. Tỉ số truyền, vệt lốp và cánh tay đòn do đề án chọn."),
    ("Động cơ, cảm biến và giới hạn trợ lực",
     "Giữa bộ điều khiển và xe còn ba khâu, dùng chung cho cả ba bộ. Thứ nhất, lệnh trợ lực bị chặn ở một giới hạn theo vận tốc. "
     "Giới hạn này tính từ nhu cầu giữ cua lớn nhất trên đường khô cộng phần ma sát, khoảng 5.7 đến 9.8 N·m, nên là giới hạn của "
     "mô hình chứ không phải của một động cơ cụ thể. Thứ hai, động cơ đáp ứng trễ một chút, hằng số thời gian khoảng 1.6 ms. "
     "Thứ ba, cảm biến có nhiễu, có bước nhảy và cập nhật theo chu kỳ: mô-men mỗi 1 ms, vận tốc và gia tốc ngang mỗi 10 ms. "
     "Bộ điều khiển chỉ thấy tín hiệu đo này, còn khi chấm điểm thì em dùng tín hiệu thật."),
    ("Sai lệch tĩnh của Map",
     "Bản đồ chỉnh cho đường khô, vậy ra đường trơn thì sao? Khi giữ cua, mô-men tay lái cộng trợ lực của bản đồ phải bằng "
     "mô-men phản lực. Cùng một khúc cua, đường trơn làm phản lực giảm, thì mô-men tay lái giảm theo một lượng bằng độ giảm "
     "đó chia cho một cộng độ dốc bản đồ. Độ dốc đã bị chặn ở K max nên lượng giảm này không bao giờ về 0. Ví dụ ở 60 km/h "
     "và 0.3 g, hệ số bám giảm từ 0.8 xuống 0.35 thì bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 % so với mục tiêu. "
     "Trên hình, đường chấm nằm dưới đường mục tiêu màu đen là vì vậy. Còn đường liền vọt lên ở cua gắt là do bản đồ cấp "
     "thiếu vì độ dốc bị chặn. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa."),
    ("Chỉ tiêu hiệu chỉnh",
     "Em chấm mỗi bộ tham số bằng hai điểm. R là sai số bám: sai số mô-men chia cho mục tiêu, tính riêng cho ba nhóm giữ cua, đánh lái và "
     "đổi mặt đường, rồi lấy trung bình nhân để ba nhóm có trọng số ngang nhau. R nhỏ là tay lái sát mục tiêu. S là độ ồn: phần dao động "
     "nhanh trên 5 Hz của mô-men trợ lực, nhanh hơn thao tác của người lái nên chỉ gây rung. S nhỏ là trợ lực êm. Hai điểm này kéo ngược "
     "nhau: phản hồi càng mạnh thì bám càng sát, nhưng nhiễu cảm biến cũng bị phóng to theo. Ngoài ra em xét riêng sai lệch lớn nhất khi "
     "giữ cua. Mỗi bộ tham số chạy với năm chuỗi nhiễu rồi lấy trung bình."),
    ("Chỉ tiêu đánh giá",
     "Em dùng ba chỉ tiêu. E RMS là sai số bám của cả bài, đơn vị N·m. Epsilon w là độ lệch lúc giữ cua, tính theo phần trăm của mục tiêu và có "
     "dấu. Xin quý Thầy Cô để ý dấu này: dương là tay lái nặng hơn mục tiêu, âm là nhẹ hơn, tức là trợ lực thừa. Yêu cầu là không quá 10 %, "
     "đây là thước đo của đề án, chưa phải kết luận về cảm giác lái. Độ ồn S thì định nghĩa như phần hiệu chỉnh."),
    ("So sánh cấu trúc ba bộ điều khiển",
     "Giới hạn trợ lực, động cơ và cảm biến dùng chung, nên khác biệt ở kết quả chỉ đến từ cách tính lệnh trợ lực."),
    ("Tham số của ba bộ điều khiển",
     "Phần bản đồ của Map và MapPID trùng nhau vì MapPID giữ nguyên bản đồ. Thời gian vi phân 23.3 ms nằm sát cận dưới 20 ms của miền tìm, nên kết quả chọn có "
     "phụ thuộc miền tìm. Đây là bộ tốt nhất theo quy tắc của đề án, trong miền tìm này."),
    ("Ảnh hưởng của ma sát khô cột lái",
     "Bảng trái trả lời vì sao Map lệch 26.2 % khi hiệu chỉnh. Ma sát làm cột lái về cân bằng chậm, nên giữ cua càng lâu thì độ lệch càng nhỏ, về sát mức 5.73 % của "
     "phân tích tĩnh. Bảng phải cho thấy nếu bỏ ma sát ở cả ba bộ thì MapPID vẫn giảm sai số nhiều lần so với Map. Độ lệch của Map cũng phụ thuộc hệ số làm "
     "trơn c của mô hình ma sát: 6.0 % khi c bằng 30 và 75.7 % khi c bằng 1000."),
    ("Ảnh hưởng của giới hạn trợ lực",
     "Khi thay bảng giới hạn bằng một trần phẳng 40 N·m, sai số cả kịch bản của PID và MapPID giảm khoảng một nửa hoặc hơn. Tức là phần lớn sai số của hai bộ này nằm ở "
     "vài đoạn quá độ khi lệnh chạm giới hạn, ví dụ ở STEADY một giây duy nhất chiếm 81 % tổng bình phương sai số. Khi đó lợi thế của MapPID ở SLIP cũng không còn."),
    ("Kết quả đầy đủ trên ba kịch bản",
     "Độ lệch chuẩn tính trên năm chuỗi nhiễu của cùng một xe, nên cho biết kết quả ổn định trước nhiễu, không phải biến thiên giữa các xe."),
    ("Độ nhạy đầy đủ theo cánh tay đòn",
     "Độ lệch giữ cua của PID và MapPID không đổi, nhưng sai số cả kịch bản SLIP tăng khi cánh tay đòn dài ra, tới khoảng ba lần khi e c tăng 50 %, vì bảng giới hạn trợ "
     "lực được tính cho giá trị danh định. Các mức này chỉ để xem độ nhạy, không phải dải đo trên xe."),
    ("Chi tiết đối chiếu với xe Golf VII",
     "Kênh gia tốc ngang và kênh tốc độ quay của xe tự lệch thang nhau khoảng 8 đến 15 %, nên bộ thông số đề án tốt hơn ở kênh này nhưng kém hơn ở kênh kia. "
     "Dải trên 0.2 g chỉ có 44 giây. Dữ liệu không ghi trạng thái mặt đường, đề án giả thiết là đường khô."),
    ("Trễ của hệ thử vi điều khiển",
     "Trễ D tính từ lúc lấy mẫu mô-men tới lúc lệnh tính từ mẫu đó tác dụng lên xe mô phỏng. Phần lớn là trễ đường truyền và chờ nhịp của hệ thử, thời gian tính trên chip chỉ "
     "0.01 ms. Mô phỏng với trễ cố định tới 10 ms thì cả ba bộ vẫn ổn định và giữ thứ hạng sai số bám."),
    ("Sai số bám trên vi điều khiển và trong mô phỏng",
     "Phép thử này chỉ dùng một chuỗi nhiễu nên số khác chút ít so với trung bình năm chuỗi ở phần đánh giá. Sai số tăng nhẹ do trễ của hệ thử. Thứ hạng ba bộ giữ nguyên."),
    ("Mô-men lái mục tiêu gần giới hạn bám",
     "Khi hệ số bám giảm mà góc lái giữ nguyên, gia tốc ngang giảm nên mục tiêu giảm theo, tay lái vẫn nhẹ đi một phần. Nhưng khi lốp gần giới hạn bám mà người lái "
     "đánh thêm lái, gia tốc ngang không tăng nữa, mục tiêu đứng yên, nên cảm giác nhẹ tay báo sắp trượt có thể bị che. Đề án chưa khảo sát vùng này."),
]


def grid(s, x, y, w, rows, cols, pitch=0.345, size=14):
    """Symbol, meaning, value rows without rules."""
    for row in rows:
        cx = x
        for k, (cw, cell) in enumerate(zip(cols, row)):
            label(s, cx, y, cw, pitch, cell, size=size, color=NAVY if k == 0 else INK, align=L, math=True)
            cx += cw
        y += pitch
    return y


def index(prs):
    s = page(prs, "Danh mục phụ lục", None)
    base, col = first["slide"] + len(prs.slides) - 1, 5.8
    items = [title for title, _ in NOTES[1:]]
    half = (len(items) + 1) // 2
    for i, name in enumerate(items):
        x, y = LEFT + (i // half) * 6.1, 1.5 + (i % half) * 0.58
        label(s, x, y, 0.6, 0.45, str(base + 1 + i), size=18, color=NAVY, bold=True, align=L)
        label(s, x + 0.6, y, col - 0.6, 0.45, name, size=18, align=L)
    text(s, LEFT, 6.4, 11.8, 0.3, "Khi trình chiếu: bấm vào tên mục, hoặc gõ số slide rồi Enter.", size=14, color=GREY)
    return s


def link_index(slides):
    """Make every entry of the index slide a link to its slide (called when all slides exist)."""
    shapes = [shp for shp in slides[0].shapes if shp.has_text_frame and shp.text_frame.text in {t for t, _ in NOTES[1:]}]
    for shp, target in zip(shapes, slides[1:], strict=True):
        shp.click_action.target_slide = target


def parameters(prs):
    s = page(prs, "Thông số mô hình", None)
    cols, x2 = (0.95, 3.35, 1.5), 6.85
    head(s, LEFT, 1.35, 5.6, "Cột lái, động cơ")
    y = grid(s, LEFT, 1.73, 5.6, [("K", "độ cứng thanh xoắn", "143.24 N·m/rad"), ("J_{col}", "quán tính cột lái", "0.11 kg·m²"),
                                 ("C_{col}", "hệ số cản", "1.35 N·m·s/rad"), ("T_{f}", "ma sát khô", "2 N·m"),
                                 ("c", "hệ số làm trơn của hàm tanh (chọn)", "100 s/rad"), ("n_{st}", "tỉ số truyền lái (chọn)", "16"),
                                 ("τ_{m}", "hằng số thời gian động cơ", "1.592 ms"), ("T_{a,max}", "giới hạn trợ lực, 20 đến 100 km/h", "5.7–9.8 N·m")], cols)
    head(s, LEFT, y + 0.2, 5.6, "Cảm biến: bước lượng tử, độ lệch chuẩn nhiễu, chu kỳ")
    grid(s, LEFT, y + 0.58, 5.6, [("T_{s}", "0.01 N·m;  0.01 N·m;  1 ms", ""), ("v", "1.0 km/h;  0.38 km/h;  10 ms", ""),
                                 ("a_{y}", "0.01 g;  0.01 g;  10 ms", "")], (0.95, 4.6, 0.2))
    head(s, x2, 1.35, 5.7, "Thân xe")
    y = grid(s, x2, 1.73, 5.7, [("m", "khối lượng xe", "1573 kg"), ("I_{z}", "mô-men quán tính trục đứng", "2873 kg·m²"),
                               ("l_{f}, l_{r}", "trọng tâm tới cầu trước, cầu sau", "1.1 m, 1.58 m")], cols)
    head(s, x2, y + 0.2, 5.7, "Lốp")
    grid(s, x2, y + 0.58, 5.7, [("C_{αf}, C_{αr}", "độ cứng góc trượt mỗi cầu", "160 000 N/rad"), ("C, E", "hệ số hình dạng, độ cong", "1.3, −1"),
                               ("t_{0}", "vệt lốp khi chưa trượt (chọn)", "0.025 m"), ("e_{c}", "cánh tay đòn cơ khí", "0.023 m"),
                               ("μ", "đường khô; đường trơn", "0.8;  0.2–0.5")], cols)
    text(s, LEFT, 6.5, 11.8, 0.3, "Theo Bảng 3.1 và 3.2 của đề án.", size=12, color=GREY)
    return s


def structures(prs):
    s = page(prs, "So sánh cấu trúc ba bộ điều khiển", None)
    y = table(s, 1.45, (3.7, 2.6, 2.6, 2.93), [
        ("", "Map", "PID", "MapPID"),
        ("Tín hiệu đo dùng", "T_{s}, v", "T_{s}, v, a_{y}", "T_{s}, v, a_{y}"),
        ("Bản đồ và khâu bù", "có", "không", "có, như Map"),
        ("Khâu tích phân, chống bão hòa", "không", "có", "có, trên toàn lệnh"),
        ("Tham số phải chọn", "K_{max}, mức làm chậm của khâu trễ pha", "K_{p}, T_{i}, T_{d}, N", "K_{p}, T_{i}, T_{d}, N"),
        ("T_{s} đổi khi μ giảm, cùng a_{y}", "ΔT_{r} / (1 + s)", "0", "0"),
        ("Trợ lực nền trên đường khô do", "bản đồ", "khâu tích phân", "bản đồ, PID bù phần dư")], pitch=0.62, head_pitch=0.45)
    text(s, LEFT, y + 0.1, 11.8, 0.3, "Theo Bảng 3.3 của đề án. Hai hàng cuối tính khi giữ cua, động cơ chưa chạm giới hạn, bỏ qua ma sát khô.",
         size=12, color=GREY)
    return s


def controller_parameters(prs):
    s = page(prs, "Tham số của ba bộ điều khiển", None)
    table(s, 1.4, (2.5, 1.25, 1.25, 1.25), [
        ("", "Map", "PID", "MapPID"),
        ("K_{max}", "6.77", "–", "6.77"),
        ("T_{s0} (N·m)", "0.300", "–", "0.300"),
        ("τ_{1,in}, τ_{1,out} (ms)", "29.8, 1.49", "–", "29.8, 1.49"),
        ("τ_{2,in}, τ_{2,out} (ms)", "35.6, 93.6", "–", "35.6, 93.6"),
        ("K_{p}", "–", "2.90", "2.08"),
        ("T_{i} (ms)", "–", "34.2", "24.0"),
        ("T_{d} (ms)", "–", "23.3", "23.3"),
        ("N", "–", "19.3", "14.2"),
        ("K_{i} (1/s)", "–", "84.9", "86.7"),
        ("K_{d} (s)", "–", "0.0677", "0.0485"),
        ("K_{aw} (1/s)", "–", "35.4", "42.3")], pitch=0.4, center=(1, 2, 3))
    text(s, LEFT, 6.35, 6.2, 0.25, "Bảng 4.2 của đề án", size=12, color=GREY)
    x = 7.6
    head(s, x, 1.4, RIGHT - x, "Miền tìm kiếm")
    y = table(s, 1.8, (1.6, 1.6, 1.6), [
        ("", "Cận dưới", "Cận trên"), ("K_{max}", "1", "30"), ("K_{p}", "0.01", "30"), ("T_{i}", "2 ms", "10 s"),
        ("T_{d}", "20 ms", "796 ms"), ("N", "8", "20")], pitch=0.4, x0=x, center=(1, 2))
    head(s, x, y + 0.3, RIGHT - x, "Số điểm trên mặt Pareto")
    bullets(s, x, y + 0.68, RIGHT - x, 1.5, ["Map: 58 điểm đạt ổn định, không điểm nào đạt thêm mốc 10 %",
                                             "PID: 31 điểm đạt mọi điều kiện", "MapPID: 22 điểm đạt mọi điều kiện"])
    return s


def dry_friction(prs):
    s = page(prs, "Ảnh hưởng của ma sát khô cột lái", None)
    head(s, LEFT, 1.45, 5.6, "Độ lệch giữ cua của Map trên CALIB")
    y = table(s, 1.88, (4.1, 1.4), [
        ("Trường hợp", "Độ lệch (%)"),
        ("Có ma sát, giữ cua 2 s", "25.4"),
        ("Có ma sát, giữ cua 3 s", "11.1"),
        ("Có ma sát, giữ cua 4 s", "5.9"),
        ("Bỏ ma sát, giữ cua 2 s", "6.0"),
        ("Phân tích tĩnh", "5.73")], pitch=0.44, center=(1,))
    text(s, LEFT, y + 0.1, 5.5, 0.5, ["Ba hàng đầu: 30 km/h, 0.30 g, không nhiễu.", "Hàng thứ tư: trung bình năm chuỗi nhiễu."], size=14, color=GREY)
    x = 7.1
    head(s, x, 1.45, RIGHT - x, "MapPID giảm sai số E_{RMS} của Map")
    y = table(s, 1.88, (1.88, 1.8, 1.8), [
        ("Kịch bản", "Có ma sát", "Bỏ ma sát"), ("STEADY", "4.24 lần", "3.46 lần"), ("SLIP", "3.51 lần", "2.32 lần"),
        ("WEAVE", "6.54 lần", "3.38 lần")], pitch=0.44, x0=x, center=(1, 2))
    bullets(s, x, y + 0.3, RIGHT - x, 2.4, ["Ma sát không đổi điểm cân bằng, chỉ làm cột lái về cân bằng chậm",
                                            "Khâu tích phân của PID và MapPID tự bù phần này",
                                            "Map trong đề án chưa có khối bù ma sát"])
    return s


def assist_limit(prs):
    s = page(prs, "Ảnh hưởng của giới hạn trợ lực", None)
    head(s, LEFT, 1.45, 11.8, "Sai số bám E_{RMS} (N·m) với hai kiểu giới hạn")
    y = table(s, 1.88, (2.4, 2.35, 2.35, 2.35, 2.38), [
        ("Kịch bản", "PID, T_{a,max}(v)", "PID, 40 N·m", "MapPID, T_{a,max}(v)", "MapPID, 40 N·m"),
        ("STEADY", "0.250", "0.112", "0.250", "0.112"),
        ("SLIP", "0.206", "0.106", "0.196", "0.104")], pitch=0.5, center=(1, 2, 3, 4))
    bullets(s, LEFT, y + 0.35, RIGHT - LEFT, 2.8, [
        "T_{a,max}(v) suy từ nhu cầu giữ cua trên đường khô, từ 5.7 đến 9.8 N·m, dùng chung cho ba bộ",
        "Ở STEADY, riêng giây thứ 9 đến 10 chạm giới hạn, chiếm 81 % tổng bình phương sai số của PID và MapPID",
        "Với trần 40 N·m, hai bộ ngang nhau ở SLIP: lợi thế 4.6 % của MapPID gắn với giới hạn trợ lực",
        "Nhịp vọt sau vũng nước (giây 87) của PID và MapPID: lệnh nằm ở giới hạn trong khoảng 3/4 thời gian tới đỉnh",
        "Nhịp vọt ở giây 66.5: đề án chưa xác định được cơ chế"])
    return s


def full_results(prs):
    s = page(prs, "Kết quả đầy đủ trên ba kịch bản", None)
    y = table(s, 1.45, (1.9, 1.9, 4.0, 4.03), [
        ("Kịch bản", "Bộ", "E_{RMS} (N·m)", "S (N·m)"),
        ("STEADY", "Map", "1.0585 ± 0.0007", "0.1982 ± 0.0009"), ("", "PID", "0.2496 ± 0.0039", "0.565 ± 0.004"),
        ("", "MapPID", "0.2498 ± 0.0049", "0.515 ± 0.006"),
        ("SLIP", "Map", "0.6895 ± 0.0001", "0.2028 ± 0.0009"), ("", "PID", "0.206 ± 0.001", "0.490 ± 0.006"),
        ("", "MapPID", "0.196 ± 0.002", "0.482 ± 0.007"),
        ("WEAVE", "Map", "1.4510 ± 0.0001", "0.2896 ± 0.0006"), ("", "PID", "0.200 ± 0.004", "0.890 ± 0.004"),
        ("", "MapPID", "0.222 ± 0.006", "0.756 ± 0.007")], pitch=0.45, center=(2, 3))
    text(s, LEFT, y + 0.1, 11.8, 0.3, "Bảng 4.5 của đề án. Trung bình ± độ lệch chuẩn trên năm chuỗi nhiễu.", size=12, color=GREY)
    return s


def full_sensitivity(prs):
    s = page(prs, "Độ nhạy đầy đủ theo cánh tay đòn", None)
    label(s, LEFT + 2.2, 1.35, 4.8, 0.38, "Độ lệch giữ cua lớn nhất ở STEADY (%)", size=16, color=NAVY, bold=True)
    label(s, LEFT + 7.0, 1.35, 4.83, 0.38, "Sai số bám E_{RMS} ở SLIP (N·m)", size=16, color=NAVY, bold=True)
    y = table(s, 1.75, (2.2, 1.6, 1.6, 1.6, 1.6, 1.6, 1.63), [
        ("Cánh tay đòn", "Map", "PID", "MapPID", "Map", "PID", "MapPID"),
        ("Danh định", "9.53", "0.70", "0.64", "0.690", "0.206", "0.196"),
        ("t_{0} −50 %", "13.69", "0.70", "0.64", "0.681", "0.105", "0.102"),
        ("t_{0} −25 %", "6.42", "0.70", "0.64", "0.642", "0.133", "0.125"),
        ("t_{0} +25 %", "54.27", "0.70", "0.64", "0.809", "0.306", "0.298"),
        ("t_{0} +50 %", "99.53", "0.70", "0.64", "1.036", "0.414", "0.409"),
        ("e_{c} −50 %", "13.41", "0.70", "0.64", "0.681", "0.093", "0.093"),
        ("e_{c} −25 %", "6.30", "0.70", "0.64", "0.599", "0.118", "0.112"),
        ("e_{c} +25 %", "55.60", "0.70", "0.64", "0.967", "0.387", "0.381"),
        ("e_{c} +50 %", "102.15", "0.70", "0.64", "1.372", "0.620", "0.611")], pitch=0.44, center=range(1, 7))
    text(s, LEFT, y + 0.1, 11.8, 0.3, "Bảng 4.8 của đề án. Độ lệch giữ cua lấy trên các mức đến 0.25 g.", size=12, color=GREY)
    return s


def golf_details(prs):
    s = page(prs, "Chi tiết đối chiếu với xe Golf VII", None)
    head(s, LEFT, 1.4, 5.6, "Hai bộ thông số")
    y = table(s, 1.8, (2.0, 1.95, 1.6), [
        ("", "Xe Golf", "Đề án"), ("m (kg)", "1380 (giả định)", "1573"), ("C_{αf} (N/rad)", "64 300", "160 000"),
        ("C_{αr} (N/rad)", "75 700", "160 000"), ("μ", "1", "1")], pitch=0.42, center=(1, 2))
    bullets(s, LEFT, y + 0.3, 5.55, 2.4, ["Ba tệp để nhận dạng độ cứng lốp, hai tệp khác để chấm",
                                          "Đổi m, trọng tâm, I_{z} rồi nhận dạng lại: sai số đổi không quá 0.15 điểm phần trăm",
                                          "Đường khô, một xe, trên 0.2 g chỉ có 44 s"])
    x = 6.85
    head(s, x, 1.4, RIGHT - x, "Sai số chuẩn hóa NRMSE của a_{y}, trong ngoặc: của γ (%)")
    table(s, 1.86, (1.55, 1.4, 1.4, 1.38), [
        ("Dải", "Xe Golf", "Đề án", "Bỏ lốp"), ("dưới 0.1 g", "64.3 (40.5)", "69.8 (48.7)", "94.6 (76.3)"),
        ("0.1–0.2 g", "26.7 (12.5)", "44.7 (8.8)", "83.9 (23.9)"), ("0.2–0.3 g", "14.6 (10.9)", "25.0 (7.1)", "50.1 (19.1)"),
        ("0.3–0.4 g", "9.1 (12.1)", "22.1 (9.4)", "45.8 (25.7)"), ("0.1–0.4 g", "20.6 (11.9)", "35.2 (8.3)", "67.5 (22.5)")],
        pitch=0.42, x0=x, center=(1, 2, 3))
    text(s, x, 4.48, RIGHT - x, 0.6, ["Theo Bảng 5.2 và 5.3 của đề án. Dưới 0.1 g sai số cao vì tín hiệu đo rất nhỏ."], size=12, color=GREY)
    return s


def pil_delay(prs):
    s = page(prs, "Trễ của hệ thử vi điều khiển", None)
    head(s, LEFT, 1.45, 5.0, "Trễ trung bình 2.47 ms gồm")
    table(s, 1.88, (3.67, 1.33), [("Thành phần", "ms"), ("Chờ nhịp của chip", "0.50"), ("Tính trên chip", "0.01"),
                                  ("Truyền hai chiều", "1.47"), ("Chờ bước mô phỏng", "0.49")], pitch=0.46, center=(1,))
    x = 6.6
    head(s, x, 1.45, RIGHT - x, "Ảnh hưởng của trễ")
    bullets(s, x, 1.88, RIGHT - x, 2.6, ["Trễ trung bình từng lần chạy 2.1 đến 2.8 ms, lớn nhất 6 ms",
                                         "So với mô phỏng không trễ, sai số bám trên hệ thử tăng 0.09 đến 5.5 %",
                                         "Mô phỏng với trễ cố định tới 10 ms: cả ba bộ vẫn ổn định và giữ thứ hạng R trên CALIB"])
    return s


def pil_errors(prs):
    s = page(prs, "Sai số bám trên vi điều khiển và trong mô phỏng", None)
    for i, (name, color) in enumerate(BUILD.items()):
        label(s, LEFT + 2.23 + 3.2 * i, 1.35, 3.2, 0.4, name, size=17, color=color, bold=True)
    y = table(s, 1.78, (2.23,) + (1.6,) * 6, [
        ("E_{RMS} (N·m)",) + ("Mô phỏng", "Chip") * 3,
        ("STEADY", "1.0579", "1.0589", "0.2493", "0.2520", "0.2497", "0.2538"),
        ("SLIP", "0.6895", "0.6922", "0.2053", "0.2140", "0.1976", "0.2050"),
        ("WEAVE", "1.4509", "1.4531", "0.2036", "0.2136", "0.2244", "0.2363")], pitch=0.5, center=range(1, 7))
    text(s, LEFT, y + 0.1, 11.8, 0.3, "Theo Bảng 5.6 của đề án. Một chuỗi nhiễu, mô phỏng không trễ.", size=12, color=GREY)
    bullets(s, LEFT, y + 0.65, RIGHT - LEFT, 1.8, [
        "Thứ hạng sai số bám giống mô phỏng ở cả 15 lần chạy",
        "Đưa trễ đo được vào mô phỏng thì sai số bám chỉ còn lệch không quá 1.7 %",
        "Thời gian tính lâu nhất: Map 10.6 µs, PID 6.9 µs, MapPID 15.1 µs"])
    return s


def near_limit(prs):
    s = page(prs, "Mô-men lái mục tiêu gần giới hạn bám", None)
    for y, name, items in [
            (1.5, "Hệ số bám giảm, góc lái giữ nguyên",
             ["Gia tốc ngang giảm nên T_{ref} giảm theo", "Tay lái vẫn nhẹ đi tương ứng với chuyển động thật của xe"]),
            (3.1, "Lốp gần giới hạn bám, người lái đánh thêm lái",
             ["Gia tốc ngang không tăng nữa nên T_{ref} gần như đứng yên",
              "Nhánh PID giữ nguyên mô-men tay lái, dấu hiệu nhẹ tay báo sắp trượt có thể bị che"]),
            (4.7, "Hướng xử lý",
             ["Giới hạn biên độ bù của nhánh PID, hoặc dùng mục tiêu có xét độ bám", "Đề án chưa khảo sát vùng này"])]:
        if y > 2:
            line(s, LEFT, y - 0.14, RIGHT, y - 0.14, color=PALE, width=0.75)
        head(s, LEFT, y, 11.8, name)
        bullets(s, LEFT, y + 0.42, RIGHT - LEFT, 0.9, items, size=18)
    text(s, LEFT, 6.4, 11.8, 0.3, "Mục 3.5.2 của đề án.", size=12, color=GREY)
    return s


SLIDES = (index, parameters, actuator_sensor, map_static_error, tuning_metrics, metrics, structures, controller_parameters, dry_friction, assist_limit, full_results, full_sensitivity,
          golf_details, pil_delay, pil_errors, near_limit)
