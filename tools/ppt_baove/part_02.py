# Build part 02 (controllers: slides 11-14) of the defence deck. Usage: python part_02.py [out.pptx]
# Same layout as part_01.py; order follows FLOW_BaoVe.md. Notes and 02_BoDieuKhien_loinoi.md come from NOTES below.
import os
import sys

from pptx import Presentation
from pptx.util import Inches

from build_v3 import C, GREY, PALE, TALK, line, text
from part_00 import LEFT, RIGHT, page
from part_01 import formulas, symbols, thesis_figure

NAME = "02_BoDieuKhien"
FIRST = 11

NOTES = {
    11: ("Bộ điều khiển Map",
         "Bộ thứ nhất là Map, tức bản đồ trợ lực như trên xe hiện nay. Em dựng bản đồ bằng cách tính ngược trên đường khô: "
         "muốn tay lái nặng đúng bằng mục tiêu thì động cơ phải cấp phần còn lại, là mô-men phản lực trừ mô-men mục tiêu. "
         "Mỗi chấm đen trên hình là một điểm tính ngược như vậy. Nếu nối thẳng qua mọi chấm thì bản đồ rất dốc, mà bản đồ dốc "
         "quá thì vòng điều khiển dễ dao động và khuếch đại nhiễu. Vì vậy độ dốc bị chặn ở K max, là đường màu xanh. Phần tô "
         "màu cam là chỗ bản đồ cấp thiếu so với nhu cầu. Sau bản đồ có khâu bù sớm pha và trễ pha để cột lái bớt dao động; "
         "khi giữ cua thì khâu bù này không làm đổi giá trị của bản đồ."),
    12: ("Sai lệch tĩnh của Map",
         "Bản đồ chỉnh cho đường khô, vậy ra đường trơn thì sao? Khi giữ cua, mô-men tay lái cộng trợ lực của bản đồ phải bằng "
         "mô-men phản lực. Cùng một khúc cua, đường trơn làm phản lực giảm, thì mô-men tay lái giảm theo một lượng bằng độ giảm "
         "đó chia cho một cộng độ dốc bản đồ. Độ dốc đã bị chặn ở K max nên lượng giảm này không bao giờ về 0. Ví dụ ở 60 km/h "
         "và 0.3 g, hệ số bám giảm từ 0.8 xuống 0.35 thì bản đồ bù được 85 %, tay lái vẫn nhẹ đi 5.6 % so với mục tiêu. "
         "Trên hình, đường chấm nằm dưới đường mục tiêu màu đen là vì vậy. Còn đường liền vọt lên ở cua gắt là do bản đồ cấp "
         "thiếu như slide trước. Muốn hết lệch thì cần khâu tích phân: còn lệch là còn sửa."),
    13: ("Bộ điều khiển PID",
         "Bộ thứ hai bỏ hẳn bản đồ, dùng PID bám thẳng mô-men mục tiêu. Sai số là mô-men tay lái đo được trừ mô-men mục tiêu. "
         "Sai số dương nghĩa là tay lái đang nặng hơn mong muốn, nên bộ điều khiển tăng trợ lực. Khâu tích phân làm sai số về 0 "
         "khi giữ cua, và có thêm phần chống bão hòa để không cộng dồn khi lệnh đã chạm giới hạn. Khâu vi phân chỉ lấy trên mô-men đo "
         "và có lọc, để lệnh không giật khi mục tiêu thay đổi. Cách này hết lệch, nhưng khi giữ cua thì khâu tích phân phải tự "
         "gánh toàn bộ trợ lực, vì không còn bản đồ."),
    14: ("Bộ điều khiển MapPID",
         "Đây là bộ đề xuất của đề án. Bản đồ và khâu bù giữ nguyên, mắc thêm một nhánh PID song song, rồi cộng hai lệnh lại. "
         "Khi giữ cua, sai số về 0 và nhánh PID cấp đúng phần còn thiếu: nhu cầu trợ lực trừ đi phần bản đồ đã cấp. Ở chỗ bản đồ "
         "khớp nhu cầu trên đường khô, phần này bằng 0, bản đồ gánh hết. Đường trơn thì phản lực giảm, phần này âm, tức là "
         "nhánh PID rút bớt đúng lượng trợ lực thừa mà không cần biết hệ số bám. Chỗ bản đồ bị chặn độ dốc thì nó dương, bù phần "
         "thiếu. Có một mặt trái là gần giới hạn bám, tay lái được giữ đúng mục tiêu nên cảm giác nhẹ đi báo sắp trượt có thể bị "
         "che, đề án chưa khảo sát vùng này. Cả ba bộ đều có tham số phải chọn, và phần tiếp theo là cách chọn sao cho công bằng."),
}


def caption(s, x, y, w, value):
    text(s, x, y, w, 0.25, value, size=12, color=GREY, align=C)


def slide11(prs):
    s = page(prs, "Bộ điều khiển Map", 3, 11)
    w = 5.55
    h = thesis_figure(s, "ch3", "Hinh_3_3_Map_60.png", LEFT - 0.05, 1.5, w)
    caption(s, LEFT, 1.6 + h, w, "Hình 3.3 của đề án, tại 60 km/h")
    x = 6.7
    y = formulas(s, x, 1.35, [
        ("Điểm tính ngược trên đường khô", ["T_{s,cal} = T_{ref}(v, a_{y})",
                                           "T_{a,cal} = T_{r}(v, a_{y}, μ = 0.8) − T_{ref}(v, a_{y})"]),
        ("Chặn độ dốc bản đồ", ["M_{k} = max{0, min[T_{a,k}, M_{k−1} + K_{max} · (T_{s,k} − T_{s,k−1})]}"]),
        ("Khâu bù sớm – trễ pha", ["τ_{out} · dy/dt + y = τ_{in} · dx/dt + x"])])
    symbols(s, x, y, [("T_{ref}", "mô-men lái mục tiêu"),
                      ("T_{s,k}, T_{a,k}", "điểm tính ngược thứ k"),
                      ("M_{k}", "trợ lực của bản đồ tại điểm k"),
                      ("K_{max}", "độ dốc lớn nhất cho phép"),
                      ("x, y", "tín hiệu vào, ra của mỗi khâu bù"),
                      ("τ_{in}, τ_{out}", "sớm pha: τ_{in} > τ_{out}; trễ pha: τ_{in} < τ_{out}")], pitch=0.34)
    return s


def slide12(prs):
    s = page(prs, "Sai lệch tĩnh của Map", 3, 12)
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


def loop_slide(prs, title, number, png, fig, groups, rows, col, split=6.9, w=10.4):
    """Closed-loop diagram of the thesis on top, equations bottom left, symbols bottom right."""
    s = page(prs, title, 3, number)
    h = thesis_figure(s, "ch3", png, (13.333 - w) / 2, 1.2, w)
    caption(s, LEFT, 1.2 + h + 0.02, RIGHT - LEFT, fig)
    y = 1.2 + h + 0.34
    line(s, LEFT, y, RIGHT, y, color=PALE, width=0.75)
    formulas(s, LEFT, y + 0.1, groups, right=split - 0.2)
    symbols(s, split, y + 0.1, rows, col=col, pitch=0.34, rule=False)
    return s


def slide13(prs):
    return loop_slide(prs, "Bộ điều khiển PID", 13, "Hinh_3_5_PID.png", "Hình 3.5 của đề án", [
        ("Ba thành phần của lệnh trợ lực", ["u_{P} = K_{p} · e_{T},   e_{T} = T_{s,m} − T_{ref}",
                                            "u_{I} = ∫(K_{i} · e_{T} + K_{aw} · ΔT_{a}) dt",
                                            "u_{D} = K_{d} · dT_{s,f}/dt"])],
        [("e_{T}", "sai số mô-men"),
         ("K_{p}, K_{i}, K_{d}", "hệ số tỉ lệ, tích phân, vi phân"),
         ("T_{s,m}, T_{s,f}", "mô-men đo, mô-men đo sau lọc"),
         ("ΔT_{a}, K_{aw}", "phần lệnh bị chặn, hệ số chống bão hòa")], col=1.45, w=9.9)


def slide14(prs):
    return loop_slide(prs, "Bộ điều khiển MapPID", 14, "Hinh_3_6_MapPID.png", "Hình 3.6 của đề án", [
        ("Lệnh trợ lực", ["T_{a,cmd} = u_{map} + u_{PID}"]),
        ("Nhánh PID khi giữ cua (e_{T} = 0)", ["u_{PID,ss} = T_{r}(v, a_{y}, μ) − T_{ref} − M(v, T_{ref})"])],
        [("u_{map}", "lệnh của bản đồ và khâu bù"),
         ("u_{PID}", "lệnh của nhánh PID"),
         ("T_{r} − T_{ref}", "trợ lực cần có để đạt mục tiêu"),
         ("M(v, T_{ref})", "trợ lực bản đồ đã cấp")], col=1.45)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TALK, NAME, NAME + ".pptx")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for number, make in enumerate((slide11, slide12, slide13, slide14), FIRST):
        make(prs).notes_slide.notes_text_frame.text = NOTES[number][1]
    prs.save(out)
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), NAME + "_loinoi.md"), "w", encoding="utf-8") as f:
        f.write("# 02 Bộ điều khiển: lời nói (script thuyết trình)\n\n"
                f"File slide: `{NAME}.pptx` (slide 11-14). Lời nói cũng nằm trong Notes của từng slide. "
                "Tập nói: giữ ý chính, đổi câu chữ theo cách nói của mình.\n")
        for number, (title, talk) in NOTES.items():
            f.write(f'\n## Slide {number}. {title}\n\n"{talk}"\n')
    print(out, len(prs.slides))


if __name__ == "__main__":
    main()
