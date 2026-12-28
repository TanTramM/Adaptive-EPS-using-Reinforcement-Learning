# Part 03 of the defence deck: overall result, limits, closing. Built by build_main.py.
# Speaker notes are in NOTES below. Order follows FLOW_BaoVe.md.
from common import C, GREY, LEFT, PALE, RIGHT, bullets, head, layout, line, page, set_title, table, text

NOTES = [
    ("Kết quả tổng thể và ý nghĩa",
     "Quay lại đúng ba điều còn thiếu lúc đầu. Không cần biết hệ số bám: tay lái vẫn lệch không quá 0.16 % khi giữ cua trên đường trơn. "
     "Vừa giữ bản đồ vừa có mục tiêu riêng: sai số giảm 4.2 và 6.5 lần mà bản đồ không sửa gì. Có phép so chung: PID một mình cũng bám tốt, "
     "còn MapPID êm hơn và giữ được bản đồ. Về ý nghĩa, cách này thêm được vào bộ điều khiển sẵn có bằng phần mềm, dùng các tín hiệu đã có trên xe, "
     "không cần khâu nhận dạng mặt đường."),
    ("Hạn chế và hướng phát triển",
     "Đề án còn hạn chế. Kết quả mới dừng ở mô phỏng với một bộ thông số xe và chạy mã trên vi điều khiển, chưa thử trên hệ lái thật. "
     "Chưa có người lái trong vòng. Và gần giới hạn bám, giữ tay lái đúng mục tiêu có thể che mất dấu hiệu lốp sắp trượt. "
     "Hướng tiếp theo là nhận dạng một xe cụ thể rồi thử trên bàn thử phần cứng, đưa mô hình người lái vào, và chỉnh lại nhánh PID cho thao tác nhanh."),
    ("Cảm ơn",
     "Em xin cảm ơn quý Thầy Cô đã lắng nghe. Em kính mời Hội đồng đặt câu hỏi ạ."),
]


def overall(prs):
    s = page(prs, "Kết quả tổng thể và ý nghĩa", "Kết quả tổng thể")
    y = table(s, 1.4, (4.6, 7.23), [
        ("Còn thiếu lúc đầu", "Đề án trả lời"),
        ("Phải biết mặt đường trơn cỡ nào", "Không dùng hệ số bám, tay lái lệch không quá 0.16 % khi giữ cua trên đường trơn"),
        ("Chưa vừa giữ bản đồ vừa có mục tiêu riêng", "Bản đồ giữ nguyên, sai số bám giảm 4.2 và 6.5 lần so với chỉ có bản đồ"),
        ("Chưa có phép so chung", "PID một mình cũng bám tốt; MapPID êm hơn 8.9 % và 15.1 %, giữ được bản đồ")],
        pitch=0.72, head_pitch=0.48, size=18)
    y += 0.3
    head(s, LEFT, y, RIGHT - LEFT, "Ý nghĩa")
    bullets(s, LEFT, y + 0.42, RIGHT - LEFT, 2.0, [
        "Thêm được vào bộ điều khiển sẵn có bằng phần mềm, không bỏ công chỉnh bản đồ",
        "Chỉ dùng tín hiệu sẵn có trên xe: mô-men tay lái, vận tốc, gia tốc ngang; không cần khâu nhận dạng mặt đường",
        "Ít phụ thuộc thông số lốp, và đủ nhẹ để chạy trên vi điều khiển (khoảng 1.5 % chu kỳ)"], size=18)
    return s


def limits(prs):
    s = page(prs, "Hạn chế và hướng phát triển", "Hạn chế và tương lai")
    x2, w = 6.98, 5.55
    for x, name, items in [
            (LEFT, "Hạn chế", ["Mô phỏng với một bộ thông số xe, chưa thử trên hệ lái hay xe thật",
                               "Bộ Map làm mốc chưa có phần bù ma sát như bộ điều khiển thương mại",
                               "Góc vô-lăng đặt trước, chưa có người lái trong vòng",
                               "Gần giới hạn bám, giữ tay lái đúng mục tiêu có thể che dấu hiệu lốp sắp trượt"]),
            (x2, "Hướng phát triển", ["Nhận dạng thông số một xe cụ thể, thử trên bàn thử phần cứng (HIL)",
                                      "Đưa mô hình người lái vào vòng điều khiển",
                                      "Thêm thao tác lái nhanh vào bài hiệu chỉnh để chọn lại nhánh PID",
                                      "Nhánh PID thích nghi theo tải và mặt đường"])]:
        head(s, x, 1.55, w, name)
        bullets(s, x, 2.05, w, 4.3, items, size=20)
    line(s, 6.66, 1.55, 6.66, 6.3, color=PALE, width=0.75)
    return s


def thanks(prs):
    s = prs.slides.add_slide(layout(prs, "Bìa"))
    set_title(s, ["Em xin cảm ơn quý Thầy Cô", "đã lắng nghe"], 34, align=C)
    text(s, 1.67, 3.95, 10.0, 0.45, "Kính mời Hội đồng đặt câu hỏi", size=22, color=GREY, align=C)
    text(s, 3.0, 5.2, 7.33, 0.95, "Công trình liên quan: M. T. Tram and T. H. Phung, “Plug-in steering-torque feedback for column electric power steering "
         "with a calibrated assist map”, bản thảo cho Tạp chí Khoa học và Công nghệ (JSTT), chưa công bố.", size=14, color=GREY, align=C)
    return s


SLIDES = (overall, limits, thanks)
