# Part 06 of the defence deck: conclusion. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from pptx.util import Inches

import mathtext
from common import L, NAVY, PALE, line, rgb, style_run, text
from part_00 import LEFT, MID, RIGHT, bullets, head, page

NOTES = [
    ("Kết luận",
     "Em xin tóm lại. Bản đồ trợ lực cố định không giữ được độ nặng tay lái khi đường trơn: đường càng trơn thì tay lái càng nhẹ, 1.5 % rồi 6.4 %. "
     "Thêm một nhánh PID song song thì tay lái giữ sát mục tiêu, lệch không quá 0.16 % ở các bậc đó, mà không cần biết hệ số bám và không sửa bản đồ. "
     "Đổi lại trợ lực ồn hơn so với chỉ dùng bản đồ. So với PID đứng riêng, MapPID êm hơn, còn sai số bám thì ngang nhau khi giữ cua và kém hơn khi đánh lái nhanh. "
     "Cuối cùng, số đo trên xe thật ủng hộ cấu trúc mô hình lốp và thân xe, và mã điều khiển chạy đúng, kịp thời gian trên vi điều khiển."),
    ("Hạn chế và hướng phát triển",
     "Hạn chế lớn nhất là mọi so sánh ba bộ đều nằm trên một bộ thông số mô phỏng, chưa thử trên hệ lái hay xe thật. Bộ Map dùng làm mốc chưa có phần bù "
     "ma sát. Góc vô-lăng được đặt trước, chưa có người lái trong vòng. Và gần giới hạn bám, việc giữ chặt mục tiêu có thể che mất cảm giác tay lái nhẹ đi "
     "báo lốp sắp trượt. Từ đó, hướng tiếp theo là nhận dạng thông số của một xe cụ thể và thử trên bàn thử phần cứng, đưa mô hình người lái vào, thêm thao tác "
     "nhanh vào bài hiệu chỉnh, cho nhánh PID thích nghi theo tải và độ bám, và lặp lại quy trình trên nhiều loại xe."),
    ("Cảm ơn",
     "Em xin cảm ơn quý Thầy Cô đã lắng nghe. Em kính mời Hội đồng đặt câu hỏi ạ."),
]


def conclusion(prs):
    s = page(prs, "Kết luận", 7)
    w, x2 = 5.6, 6.98
    for x, y, name, items in [
            (LEFT, 1.5, "Bản đồ cố định (Map)",
             ["Không tự khử được trợ lực thừa vì độ dốc bản đồ có giới hạn",
              "Đường càng trơn tay lái càng nhẹ: 1.5 % ở μ = 0.5, 6.4 % ở μ = 0.33"]),
            (x2, 1.5, "Bộ đề xuất MapPID",
             ["Lệch không quá 0.16 % ở cùng các bậc này, không cần biết hệ số bám",
              "Sai số bám giảm 4.2 lần (STEADY) và 6.5 lần (WEAVE) so với Map, bản đồ giữ nguyên",
              "Đổi lại trợ lực ồn hơn Map"]),
            (LEFT, 4.15, "MapPID so với PID",
             ["Trợ lực êm hơn 8.9 % (STEADY) và 15.1 % (WEAVE)",
              "Sai số bám ngang nhau ở STEADY, kém 10.9 % ở WEAVE"]),
            (x2, 4.15, "Thử nghiệm",
             ["Số đo xe Golf VII ủng hộ cấu trúc mô hình lốp và thân xe",
              "Mã C chạy đúng và kịp chu kỳ 1 ms trên vi điều khiển"])]:
        head(s, x, y, w, name)
        bullets(s, x, y + 0.42, w, 1.9, items, size=18, math=True)
    line(s, LEFT, 3.95, RIGHT, 3.95, color=PALE, width=0.75)
    return s


def limits(prs):
    s = page(prs, "Hạn chế và hướng phát triển", 7)
    x2 = 6.98
    head(s, LEFT, 1.5, 5.6, "Hạn chế")
    bullets(s, LEFT, 1.92, 5.6, 4.6, [
        "Một bộ thông số mô phỏng, chưa thử trên hệ lái hay xe thật",
        "Map làm mốc chưa có phần bù ma sát như bộ điều khiển thương mại",
        "Góc vô-lăng đặt trước, chưa có người lái trong vòng",
        "Gần giới hạn bám, giữ chặt mục tiêu có thể che dấu hiệu lốp sắp trượt",
        "Giới hạn trợ lực suy từ mô hình, không phải của một động cơ cụ thể"], size=18)
    line(s, 6.66, 1.5, 6.66, 6.4, color=PALE, width=0.75)
    head(s, x2, 1.5, 5.6, "Hướng phát triển")
    bullets(s, x2, 1.92, 5.6, 4.6, [
        "Nhận dạng thông số một xe cụ thể, thử trên bàn thử phần cứng (HIL)",
        "Đưa mô hình người lái vào vòng điều khiển",
        "Thêm thao tác lái nhanh hơn vào kịch bản hiệu chỉnh",
        "Nhánh PID thích nghi theo tải và mặt đường",
        "Lặp lại quy trình trên nhiều loại xe"], size=18)
    return s


def thanks(prs):
    s = prs.slides.add_slide(prs.slide_layouts[5])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(NAVY)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(1.0), Inches(2.55), Inches(11.3), Inches(1.2)
    tf = t.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MID
    tf.paragraphs[0].alignment = L
    mathtext.add_runs(tf.paragraphs[0], "Em xin cảm ơn quý Thầy Cô đã lắng nghe", 38, "FFFFFF", True, False, style_run)
    line(s, 1.0, 4.05, 12.3, 4.05, color="5B7193", width=0.75)
    text(s, 1.0, 4.3, 11.3, 0.45, "Kính mời Hội đồng đặt câu hỏi", size=22, color="C5D0E0")
    text(s, 1.0, 6.2, 11.3, 0.7, "Công trình liên quan: M. T. Tram and T. H. Phung, “Plug-in steering-torque feedback for column electric power steering "
         "with a calibrated assist map”, bản thảo cho Tạp chí Khoa học và Công nghệ (JSTT), chưa công bố.", size=14, color="C5D0E0")
    return s


SLIDES = (conclusion, limits, thanks)
