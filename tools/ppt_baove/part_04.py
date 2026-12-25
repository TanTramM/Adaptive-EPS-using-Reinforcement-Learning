# Part 04 of the defence deck: evaluation. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import GREY, INK, L, MAP, MAPPID, NAVY, PALE, PID, line, text
from part_00 import LEFT, RIGHT, bullets, head, label, page
from part_01 import formulas, symbols, thesis_figure
from part_02 import caption, table

NOTES = [
    ("Ba kịch bản đánh giá",
     "Tham số đã khóa, em so ba bộ trên ba bài lái mới, mỗi bài 100 giây, không trùng đoạn nào với CALIB. STEADY là giữ cua trên đường khô. "
     "SLIP là bài chính, có đường trơn dần theo bậc và một vũng nước. WEAVE là đánh lái liên tục, càng về sau càng nhanh. Mỗi bài chạy với "
     "năm chuỗi nhiễu mới. Năm lần chạy này vẫn là cùng một chiếc xe, nên chỉ cho biết kết quả có ổn định trước nhiễu cảm biến hay không."),
    ("Chỉ tiêu đánh giá",
     "Em dùng ba chỉ tiêu. E RMS là sai số bám của cả bài, đơn vị N·m. Epsilon w là độ lệch lúc giữ cua, tính theo phần trăm của mục tiêu và có "
     "dấu. Xin quý Thầy Cô để ý dấu này: dương là tay lái nặng hơn mục tiêu, âm là nhẹ hơn, tức là trợ lực thừa. Yêu cầu là không quá 10 %, "
     "đây là thước đo của đề án, chưa phải kết luận về cảm giác lái. Độ ồn S thì định nghĩa như phần hiệu chỉnh."),
    ("STEADY: quay vòng ổn định trên đường khô",
     "Trên đường khô, đường nét đứt là mục tiêu, đường màu là tay lái thật. PID và MapPID gần như nằm trên mục tiêu. Map bám tốt ở các mức cua nhẹ, "
     "nhưng cua gắt thì nặng hơn mục tiêu, ví dụ ở 45 km/h và 0.35 g là nặng hơn 32 %. Phần lớn là do bản đồ bị chặn độ dốc nên cấp thiếu "
     "trợ lực; mức 0.35 g này cũng nằm ngoài dải đã hiệu chỉnh. Bù lại, khi đi thẳng thì Map êm nhất. Như vậy ngay trên đường khô "
     "bản đồ cũng đã có giới hạn."),
    ("SLIP: thay đổi vận tốc và hệ số bám",
     "Đây là toàn bộ bài SLIP, vùng xám là lúc đường trơn. Bài có ba đoạn: giảm rồi tăng tốc trong cua, đường trơn dần theo bậc, và một vũng "
     "nước dài 2 giây. Qua vũng nước, tay lái của Map nhẹ hơn mục tiêu 12.6 %, hai bộ kia dưới 1 %. Khi đường khô trở lại, cả ba bộ đều vọt một "
     "nhịp, Map vọt nhiều nhất. Với PID và MapPID, nhịp vọt sau vũng nước chủ yếu do lệnh trợ lực chạm giới hạn. Còn nhịp vọt ở giây 66.5, sau đoạn trơn dần, "
     "đề án chưa xác định được cơ chế. Phần quan trọng nhất là đoạn trơn dần, em xin phóng to ở slide sau."),
    ("SLIP: thang hệ số bám",
     "Đây là kết quả chính của đề án. Xe giữ cua ở 60 km/h, góc vô-lăng không đổi, còn mặt đường trơn dần qua bốn bậc. Đường nét đứt là mục tiêu. "
     "Đường màu xanh dương của Map tách dần khỏi mục tiêu: nhẹ hơn 1.5 %, rồi 6.4 %, rồi 13.9 %, vượt mốc 10 %. Đó chính là trợ lực thừa. PID và "
     "MapPID nằm sát mục tiêu, lệch không quá 0.25 %. Hình ở giữa cho thấy vì sao: khi đường trơn, hai bộ có phản hồi tự rút bớt trợ lực nhiều "
     "hơn Map. Không bộ nào biết hệ số bám là bao nhiêu."),
    ("WEAVE: đánh lái liên tục",
     "Bài thứ ba là đánh lái liên tục. Map không theo được dạng sóng của mục tiêu, một phần vì ma sát đổi chiều mỗi lần đảo lái. PID và MapPID "
     "bám được cả bài, kể cả trên đường trơn. Ở bài này MapPID kém PID, và em xin nói thẳng: sai số cả bài cao hơn 10.9 %, đánh lái càng nhanh "
     "thì càng kém. Nguyên nhân là nhánh PID của MapPID có độ lợi nhỏ hơn, vì khi hiệu chỉnh đã có bản đồ gánh phần nền."),
    ("Tổng hợp kết quả",
     "Gộp ba bài lại. So với Map, MapPID giảm sai số bám 4.24 lần ở STEADY, 3.51 lần ở SLIP và 6.54 lần ở WEAVE, mà không sửa bản đồ. Cái giá phải trả "
     "là trợ lực ồn hơn, từ khoảng 0.2 đến 0.3 lên 0.5 đến 0.8 N·m. Em cũng xin nói rõ: khoảng một nửa sai số của Map ở STEADY và WEAVE là do "
     "ma sát khô của cột lái, và bộ Map ở đây chưa có phần bù ma sát. Nếu bỏ ma sát ở cả ba bộ thì MapPID vẫn giảm sai số 3.46, 2.32 và 3.38 lần. "
     "Riêng về trợ lực thừa trên đường trơn thì bằng chứng là thang hệ số bám em vừa trình bày, không phải con số cả bài này."),
    ("MapPID so với PID",
     "Câu hỏi tự nhiên là: PID đã bám tốt, sao phải giữ bản đồ? Thứ nhất, trợ lực êm hơn ở cả ba bài, rõ nhất là 8.9 % và 15.1 %. Thứ hai, bản đồ "
     "đã chỉnh trên xe được giữ lại, PID chỉ thêm vào. Về sai số bám thì không có bộ nào hơn hẳn: ngang nhau ở STEADY, kém 10.9 % ở WEAVE. Ở "
     "SLIP, MapPID thấp hơn 4.6 %, nhưng khác biệt này gắn với giới hạn trợ lực, nới giới hạn ra thì hai bộ ngang nhau, nên em không xem là ưu "
     "điểm. Em đã thử tắt nhánh bản đồ để tách nguyên nhân: khoảng kém ở WEAVE là do độ lợi nhánh PID, không do bản đồ."),
    ("Độ nhạy theo cánh tay đòn của lốp",
     "Cánh tay đòn của lốp gồm hai kích thước mà đề án phải tự chọn, vì không có số đo. Nên em thử đổi từng cái rồi chạy lại, tham số ba bộ giữ "
     "nguyên. Chỉ cần dài thêm 25 %, Map lệch từ 9.5 % lên hơn 54 %, vì bản đồ không biết phản lực đã khác. PID và MapPID không đổi. Thứ hạng sai "
     "số với Map giữ nguyên ở mọi lần thử. Có một điểm phải nói: sai số cả bài của PID và MapPID vẫn tăng khi cánh tay đòn dài ra, vì động cơ "
     "chạm giới hạn nhiều hơn. Tới đây vẫn là mô phỏng, phần sau em đối chiếu với số đo thật và chạy trên vi điều khiển."),
]


def controllers(s, x, y, rows, col=1.3, pitch=0.36):
    """One line per controller, name in its own colour; returns the y below."""
    for name, value in rows:
        color = {"Map": MAP, "PID": PID, "MapPID": MAPPID}.get(name, INK)
        label(s, x, y, col, pitch, name, size=16, color=color, bold=color != INK, align=L)
        label(s, x + col, y, RIGHT - x - col, pitch, value, size=16, align=L, math=True)
        y += pitch
    return y


def result(prs, title, png, fig, groups, w=7.65, top=1.3, x=8.75):
    """Response figure of the thesis on the left, the few numbers to remember on the right."""
    s = page(prs, title, 5)
    h = thesis_figure(s, "ch4", png, LEFT - 0.1, top, w)
    caption(s, LEFT, top + h + 0.03, w - 0.1, fig)
    y = 1.35
    for i, (name, rows) in enumerate(groups):
        if i:
            line(s, x, y, RIGHT, y, color=PALE, width=0.75)
            y += 0.12
        head(s, x, y, RIGHT - x, name)
        y += 0.41
        if isinstance(rows, list):
            y = controllers(s, x, y, rows)
        else:
            lines = rows.count("\n") + 1
            text(s, x, y + 0.02, RIGHT - x, 0.28 * lines, rows.split("\n"), size=16, math=True, spacing=1.0)
            y += 0.27 * lines + 0.05
        y += 0.13
    assert y < 6.9, y
    return s


def scenarios(prs):
    s = page(prs, "Ba kịch bản đánh giá", 5)
    y = table(s, 1.45, (1.6, 6.5, 3.73), [
        ("Kịch bản", "Nội dung", "Xem gì"),
        ("STEADY", "Quay vòng ổn định trên đường khô: 11 mức giữ cua từ 0.15 đến 0.38 g, vận tốc 25 đến 85 km/h",
         "Giữ cua có đúng mục tiêu"),
        ("SLIP", "Giảm rồi tăng tốc trong cua; hệ số bám giảm theo bậc 0.8, 0.5, 0.33, 0.24; vũng nước dài 2 s, μ = 0.2",
         "Đường trơn có làm tay lái nhẹ đi"),
        ("WEAVE", "Đánh lái quanh tâm, chuyển làn đôi, hình sin nhanh dần tới chu kỳ 0.67 s, đánh lái trên đường trơn μ = 0.3",
         "Có theo kịp thao tác nhanh")], pitch=0.95, head_pitch=0.45)
    bullets(s, LEFT, y + 0.3, RIGHT - LEFT, 1.2, [
        "Mỗi kịch bản dài 100 s, không trùng đoạn nào với CALIB; tham số ba bộ giữ nguyên",
        "Ba bộ nhận cùng góc vô-lăng, cùng xe, cùng giới hạn trợ lực",
        "Năm chuỗi nhiễu mới: cho biết kết quả có ổn định trước nhiễu cảm biến, không phải giữa các xe"])
    return s


def metrics(prs):
    s = page(prs, "Chỉ tiêu đánh giá", 5)
    x = 7.1
    formulas(s, LEFT, 1.45, [
        ("Sai số bám của cả kịch bản (N·m) (4.10)", ["E_{RMS} = RMS(e_{T}),   từ 2 s đến 100 s"]),
        ("Độ lệch khi giữ cua (%) (4.11)", ["ε_{w} = 100 · sgn(T_{ref}) · mean(e_{T}) / mean(|T_{ref}|)"]),
        ("Độ ồn mô-men trợ lực (N·m) (4.4)", ["S = RMS(T_{a} − T_{a,LP})"])], right=x - 0.2)
    symbols(s, x, 1.45, [("e_{T}", "sai số mô-men, T_{s} − T_{ref}"),
                         ("sgn(T_{ref})", "dấu của mục tiêu (cua trái hay cua phải)"),
                         ("mean", "trung bình trong đoạn giữ cua đang xét"),
                         ("T_{a,LP}", "phần chậm của T_{a}, qua bộ lọc 5 Hz")], col=1.45, rule=False)
    y = 4.35
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    for x, name, value in ((LEFT, "ε_{w} > 0", "Tay lái nặng hơn mục tiêu"),
                           (4.75, "ε_{w} < 0", "Tay lái nhẹ hơn mục tiêu: trợ lực thừa"),
                           (9.1, "|ε_{w}| ≤ 10 %", "Đạt yêu cầu khi đường trơn")):
        label(s, x, y + 0.2, 4.2, 0.5, name, size=22, color=NAVY, align=L)
        text(s, x, y + 0.75, 4.2, 0.3, value, size=16)
    return s


def steady(prs):
    return result(prs, "STEADY: quay vòng ổn định trên đường khô", "Hinh_4_4_STEADY.png",
                  "Hình 4.2 của đề án. Nét đứt: T_{ref}. Hình (b): 45 km/h, 0.35 g.", [
                      ("Sai số bám E_{RMS} (N·m)", [("Map", "1.059"), ("PID", "0.250"), ("MapPID", "0.250")]),
                      ("Lệch ở 45 km/h, 0.35 g", [("Map", "+32.3 %"), ("PID", "dưới 0.05 %"), ("MapPID", "dưới 0.05 %")]),
                      ("Nhận xét về Map", "Cua gắt: bản đồ bị chặn độ dốc nên\ntay lái nặng hơn mục tiêu\nĐi thẳng: êm nhất trong ba bộ")])


def slip(prs):
    return result(prs, "SLIP: thay đổi vận tốc và hệ số bám", "Hinh_4_6_SLIP.png",
                  "Hình 4.3 của đề án. Nét đứt: T_{ref}. Vùng xám: đường trơn. Hình (b): vũng nước.", [
                      ("Sai số bám E_{RMS} (N·m)", [("Map", "0.690"), ("PID", "0.206"), ("MapPID", "0.196")]),
                      ("Độ lệch trong vũng nước", [("Map", "−12.6 %"), ("PID", "−0.84 %"), ("MapPID", "−0.51 %")]),
                      ("Khi đường khô trở lại", "Cả ba bộ vọt một nhịp, Map nhiều nhất.\nPID, MapPID sau vũng nước: chủ yếu\ndo lệnh chạm giới hạn trợ lực")])


def friction_steps(prs):
    s = page(prs, "SLIP: thang hệ số bám", 5)
    w = 7.35
    h = thesis_figure(s, "ch4", "Hinh_5_4_SlipStair.png", LEFT - 0.1, 1.35, w)
    caption(s, LEFT, 1.4 + h, w - 0.1, "Hình 4.4 của đề án. 60 km/h, góc vô-lăng không đổi.")
    x = 8.35
    head(s, x, 1.35, RIGHT - x, "Độ lệch khi giữ cua ε_{w} (%)")
    y = table(s, 1.83, (1.08, 1.05, 1.0, 1.1), [
        ("μ", "Map", "PID", "MapPID"),
        ("0.5", "−1.52", "−0.15", "−0.16"),
        ("0.33", "−6.42", "−0.02", "−0.05"),
        ("0.24", "−13.94", "+0.13", "+0.12"),
        ("≤ 10 %", "Không đạt", "Đạt", "Đạt")], pitch=0.42, x0=x, center=(1, 2, 3))
    bullets(s, x, y + 0.25, RIGHT - x, 2.4, [
        "Đường càng trơn, tay lái của Map càng nhẹ: trợ lực thừa",
        "PID và MapPID tự rút bớt trợ lực, tay lái giữ đúng mục tiêu",
        "Không bộ nào biết hệ số bám"])
    return s


def weave(prs):
    return result(prs, "WEAVE: đánh lái liên tục", "Hinh_4_8_WEAVE.png",
                  "Hình 4.5 của đề án. Nét đứt: T_{ref}. Vùng xám: đường trơn. Hình (b): chuyển làn.", [
                      ("Sai số bám E_{RMS} (N·m)", [("Map", "1.451"), ("PID", "0.200"), ("MapPID", "0.222")]),
                      ("Riêng đoạn nhanh nhất, chu kỳ 0.67 s", [("Map", "2.64"), ("PID", "0.462"), ("MapPID", "0.522")]),
                      ("MapPID kém PID 10.9 %", "Nhánh PID của MapPID có độ lợi nhỏ hơn:\nK_{p} = 2.08 so với 2.90")])


def summary(prs):
    s = page(prs, "Tổng hợp kết quả", 5)
    x0, widths = LEFT, (1.75, 1.35, 1.35, 1.35, 2.2, 1.27, 1.27, 1.29)
    label(s, x0 + 1.75, 1.35, 6.25, 0.42, "Sai số bám E_{RMS} (N·m)", size=17, color=NAVY, bold=True)
    label(s, x0 + 8.0, 1.35, 3.83, 0.42, "Độ ồn S (N·m)", size=17, color=NAVY, bold=True, math=True)
    y = table(s, 1.8, widths, [
        ("Kịch bản", "Map", "PID", "MapPID", "MapPID giảm so với Map", "Map", "PID", "MapPID"),
        ("STEADY", "1.059", "0.250", "0.250", "4.24 lần", "0.198", "0.565", "0.515"),
        ("SLIP", "0.690", "0.206", "0.196", "3.51 lần", "0.203", "0.490", "0.482"),
        ("WEAVE", "1.451", "0.200", "0.222", "6.54 lần", "0.290", "0.890", "0.756")],
        pitch=0.52, head_pitch=0.62, center=range(1, 8))
    y += 0.3
    w = 5.6
    head(s, LEFT, y, w, "MapPID so với Map")
    bullets(s, LEFT, y + 0.38, w, 1.6, ["Sai số bám giảm 3.5 đến 6.5 lần, bản đồ giữ nguyên",
                                        "Đổi lại trợ lực ồn hơn"])
    x = 6.98
    head(s, x, y, w, "Vai trò của ma sát khô cột lái")
    bullets(s, x, y + 0.38, w, 1.9, ["Chiếm khoảng một nửa sai số của Map ở STEADY và WEAVE",
                                     "Bỏ ma sát ở cả ba bộ, MapPID vẫn giảm sai số 3.46, 2.32 và 3.38 lần"])
    return s


def against_pid(prs):
    s = page(prs, "MapPID so với PID", 5)
    y = table(s, 1.45, (1.6, 2.3, 2.3, 5.63), [
        ("Kịch bản", "Sai số bám E_{RMS}", "Độ ồn S", "Giải thích về sai số bám"),
        ("STEADY", "ngang nhau", "−8.9 %", "Khâu tích phân của cả hai bộ đều đưa sai lệch về 0"),
        ("SLIP", "−4.6 %", "−1.6 %", "Gắn với giới hạn trợ lực: nới giới hạn thì hai bộ ngang nhau"),
        ("WEAVE", "+10.9 %", "−15.1 %", "Nhánh PID của MapPID có độ lợi nhỏ hơn")],
        pitch=0.52, center=(1, 2))
    text(s, LEFT, y + 0.08, 11.8, 0.3, "Dấu âm: MapPID nhỏ hơn PID. Tính theo từng cặp chuỗi nhiễu (Bảng 4.6 của đề án).", size=14, color=GREY)
    y += 0.65
    head(s, LEFT, y, 5.6, "Giữ bản đồ được gì")
    bullets(s, LEFT, y + 0.38, 5.6, 1.6, ["Trợ lực êm hơn PID ở cả ba kịch bản",
                                          "Bản đồ đã chỉnh trên xe vẫn dùng được, chỉ thêm bốn tham số PID và bảng mục tiêu",
                                          "Bản đồ gánh phần nền, PID sửa phần còn lệch"])
    head(s, 6.98, y, 5.6, "Không hơn ở điểm nào")
    bullets(s, 6.98, y + 0.38, 5.6, 1.6, ["Sai số bám không tốt hơn PID một cách nhất quán",
                                          "Đánh lái càng nhanh, MapPID càng kém PID"])
    return s


def sensitivity(prs):
    s = page(prs, "Độ nhạy theo cánh tay đòn của lốp", 5)
    y = formulas(s, LEFT, 1.4, [("Mô-men phản lực mặt đường", ["T_{r} = F_{yf} · (e_{c} + t_{p}) / n_{st},   t_{p} giảm dần từ t_{0} khi lốp trượt"])],
                 right=RIGHT)
    text(s, LEFT, y - 0.02, 11.8, 0.3, "t_{0} và e_{c} do đề án chọn vì không có số đo, nên thử đổi từng đại lượng, tham số ba bộ giữ nguyên.",
         size=16)
    label(s, LEFT + 4.4, y + 0.42, 7.43, 0.38, "Độ lệch giữ cua lớn nhất ở STEADY, đến 0.25 g (%)", size=17, color=NAVY, bold=True)
    y = table(s, y + 0.84, (4.4, 2.47, 2.48, 2.48), [
        ("Cánh tay đòn", "Map", "PID", "MapPID"),
        ("Danh định", "9.53", "0.70", "0.64"),
        ("t_{0} tăng 25 %", "54.3", "0.70", "0.64"),
        ("e_{c} tăng 25 %", "55.6", "0.70", "0.64")], pitch=0.46, center=(1, 2, 3))
    bullets(s, LEFT, y + 0.3, RIGHT - LEFT, 1.5, [
        "Bản đồ không biết phản lực đã đổi nên Map lệch rất mạnh; khâu tích phân của PID và MapPID tự bù",
        "Map luôn có sai số bám lớn nhất ở mọi lần thử",
        "Sai số cả kịch bản của PID và MapPID vẫn tăng khi cánh tay đòn dài ra, vì động cơ chạm giới hạn nhiều hơn"])
    return s


SLIDES = (scenarios, metrics, steady, slip, friction_steps, weave, summary, against_pid, sensitivity)
