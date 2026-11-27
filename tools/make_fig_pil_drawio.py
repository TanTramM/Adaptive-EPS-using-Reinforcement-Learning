"""Block diagrams of the final PIL setup, one editable draw.io file with three pages.

  page 1: closed loop in Simulink (Model_<Ctrl>_PIL), one wire per signal
  page 2: code layers of one 1 ms step, PC and STM32F411
  page 3: sequence of the exchange between MATLAB and the microcontroller, the C files that run, build and flash

Writes PIL/docs/SoDo_PIL.drawio; an existing file is NOT overwritten (a numbered copy is written instead) unless --force is given,
so that a hand-edited diagram is never lost. --preview <folder> also writes PNG previews (matplotlib) to that folder.

Usage: C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/make_fig_pil_drawio.py [--force] [--preview <folder>]
"""
import os
import re
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drawio_kit import Diagram

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WHITE, BLUE, ORANGE, GREEN, GREY = '#ffffff', '#dce8f8', '#fde9d0', '#e3f1dc', '#f2f2f2'


def page_loop():
    d = Diagram(1520, 850)
    d.text(40, 30, 'Vòng kín PIL trong Simulink (bước 1 ms)', fs=20, ha='left', bold=True, w=435)

    # ---- chip and serial link
    d.block(480, 20, 220, 72, ['STM32F411', 'ctrl_step', '(Map, PID, MapPID)'], fill=ORANGE, fs=17, bold_first=True)
    d.line([(560, 170), (560, 92)], arrow=True, dashed=True)
    d.line([(620, 92), (620, 170)], arrow=True, dashed=True)
    d.text(550, 116, 'yêu cầu 26 byte', fs=16, ha='right', w=150)
    d.text(630, 116, 'trả lời 20 byte', fs=16, ha='left', w=150)
    d.text(716, 56, 'UART qua CP2102', fs=16, ha='left', italic=True, w=160)

    # ---- controller subsystem
    d.frame(330, 142, 372, 316, None, fill='#f4f8fd')
    d.block(500, 170, 180, 260, ['PIL_ctrl', 'MATLAB Function', '', 'gọi pil_step'], fill=BLUE, fs=17, bold_first=True)
    d.block(370, 353, 80, 50, ['Trễ 1 ms'], fill=BLUE, fs=16)
    for y, s in ((222, '$T_s$'), (274, '$v$'), (326, '$a_y$'), (378, '$T_{a,lim}$')):
        d.text(506, y - 13, s, fs=16, ha='left', w=60)
    d.text(515, 478, 'Khối bộ điều khiển: chỉ ruột khối này bị thay', fs=15, italic=True, w=360)

    # ---- unchanged blocks
    d.block(800, 260, 190, 120, ['Actuator', 'chặn theo $T_{a,max}$', '+ trễ motor'], fs=17, bold_first=True)
    d.block(720, 430, 140, 60, ['AssistLimit'], fs=17, bold_first=True)
    d.block(1120, 160, 220, 280, ['Plant', 'cột lái, lốp,', 'thân xe'], fs=18, bold_first=True)
    d.block(1100, 560, 220, 200, ['Sensors', 'nhiễu, lượng tử,', 'giữ mẫu'], fs=18, bold_first=True)

    # ---- scenario inputs (from the top)
    for x, s in ((1175, r'$\theta_1$'), (1230, r'$\mu$'), (1285, '$v$')):
        d.line([(x, 80), (x, 160)], arrow=True)
        d.text(x, 64, s, fs=20, w=40)

    # ---- forward path
    d.line([(680, 300), (800, 300)], arrow=True)
    d.text(751, 282, '$T_{a,cmd}$', fs=19, w=80)
    d.line([(990, 300), (1120, 300)], arrow=True)
    d.text(1075, 282, '$T_a$', fs=19, w=50)
    d.line([(745, 430), (745, 340), (800, 340)], arrow=True)
    d.text(752, 404, '$T_{a,max}$', fs=19, ha='left', w=80)

    # ---- plant outputs to sensors (inputs on the right side of the sensor block)
    d.line([(1340, 253), (1450, 253), (1450, 710), (1320, 710)], arrow=True)
    d.text(1392, 235, '$T_s$', fs=19, w=50)
    d.line([(1340, 347), (1400, 347), (1400, 610), (1320, 610)], arrow=True)
    d.text(1370, 329, '$a_y$', fs=19, w=50)
    d.line([(1385, 660), (1320, 660)], arrow=True)
    d.text(1396, 660, '$v$', fs=19, ha='left', w=30)

    # ---- measured signals back to the controller (sensor outputs on the left side)
    d.line([(1100, 610), (250, 610), (250, 326), (500, 326)], arrow=True)
    d.text(1055, 592, '$a_{y,m}$', fs=19, w=70)
    d.line([(1100, 660), (215, 660), (215, 274), (500, 274)], arrow=True)
    d.text(1055, 642, '$v_m$', fs=19, w=70)
    d.line([(1100, 710), (180, 710), (180, 222), (500, 222)], arrow=True)
    d.text(1055, 692, '$T_{s,m}$', fs=19, w=70)
    d.dot(785, 660)
    d.line([(785, 660), (785, 490)], arrow=True)

    # ---- limited command back to the controller (one-sample delay inside the controller block)
    d.line([(990, 340), (1030, 340), (1030, 545), (285, 545), (285, 378), (370, 378)], arrow=True)
    d.text(940, 527, '$T_{a,lim}$', fs=19, w=70)
    d.line([(450, 378), (500, 378)], arrow=True)

    d.text(40, 792, 'Xanh: phần được thay. Cam: chip thật. Trắng: giữ nguyên như MIL, tính bằng số thực kép trong Simulink.', fs=16, ha='left', w=900)
    d.text(40, 822, 'Không vẽ: Reference_true (chỉ để chấm điểm), Delay_ctrl (0 s) trước Actuator, Gain_act (hệ số 1) sau Actuator, tín hiệu không dùng.',
           fs=16, ha='left', w=1100)
    return d


def page_layers():
    d = Diagram(2200, 720)
    d.text(560, 62, 'Các lớp code của một bước k: hàng trên là đường đi, hàng dưới là đường về', fs=22, ha='left', bold=True, w=900)

    d.frame(20, 130, 815, 500, None, fill=GREY)
    d.frame(1080, 130, 1100, 500, None, fill='#fff8ee')
    d.text(40, 612, 'Máy tính (MATLAB, Simulink)', fs=17, ha='left', bold=True, w=300)
    d.text(1100, 612, 'STM32F411 (firmware C, 100 MHz)', fs=17, ha='left', bold=True, w=330)

    d.block(40, 30, 320, 66, ['run_pil_cases.m', 'run_cases, sim()'], fill=WHITE, fs=17, bold_first=True)
    d.line([(135, 96), (135, 160)], arrow=True)
    d.text(145, 112, 'chạy model', fs=15, ha='left', italic=True, w=110)

    # ---- request row
    top = 160
    d.block(40, top, 200, 110, ['1. PIL_ctrl', 'MATLAB Function', 'gom u, gọi pil_step'], fill=BLUE, fs=16, bold_first=True)
    d.block(300, top, 230, 110, ['2. pil_step.m', 'tăng k,', 'chọn chế độ'], fill=BLUE, fs=16, bold_first=True)
    d.block(590, top, 230, 110, ['3. pil_serial.m: pack', 'double → float32', 'pil_crc16.m'], fill=BLUE, fs=16, bold_first=True)
    d.block(1100, top, 230, 110, ['4. USART2_IRQHandler', 'cất byte vào', 'vòng đệm 256 byte'], fill=ORANGE, fs=16, bold_first=True)
    d.block(1380, top, 230, 110, ['5. pil_app_poll', 'pil_rx_feed: tìm A5 5A,', 'kiểm CRC'], fill=ORANGE, fs=16, bold_first=True)
    d.block(1660, top, 220, 110, ['6. handle', 'PING, INIT, STEP', 'đọc bộ đếm DWT'], fill=ORANGE, fs=16, bold_first=True)
    d.block(1950, top, 210, 110, ['7. ctrl_step', 'ctrl.c: chọn', 'Map, PID, MapPID'], fill=GREEN, fs=16, bold_first=True)

    # ---- reply row
    bot = 480
    d.block(40, bot, 200, 110, ['12. Simulink', 'nhận $T_{a,cmd}$,', 'tính bước kế'], fill=BLUE, fs=16, bold_first=True)
    d.block(300, bot, 230, 110, ['11. pil_step.m', 'ghi $T_a$, số chu kỳ,', 'thời gian'], fill=BLUE, fs=16, bold_first=True)
    d.block(590, bot, 230, 110, ['10. pil_serial.m: unpack', 'kiểm CRC,', 'float32 → double'], fill=BLUE, fs=16, bold_first=True)
    d.block(1100, bot, 230, 110, ['9. uart_write', 'gửi từng byte'], fill=ORANGE, fs=16, bold_first=True)
    d.block(1380, bot, 230, 110, ['8. pil_rep_build', '$T_a$, số chu kỳ, CRC'], fill=ORANGE, fs=16, bold_first=True)

    d.block(890, top, 140, 430, ['CP2102', 'USB–UART', '', '921 600', '8N1'], fill=WHITE, fs=17, bold_first=True)

    y1, y2 = top + 55, bot + 55
    for a, b in ((240, 300), (530, 590), (820, 890), (1030, 1100), (1330, 1380), (1610, 1660)):
        d.line([(a, y1), (b, y1)], arrow=True)
    d.line([(1880, y1), (1950, y1)], arrow=True, both=True)
    d.text(560, y1 - 16, 'pil', fs=16, w=40, bold=True)
    d.text(855, y1 - 34, '26\nbyte', fs=15, w=60)
    d.text(1065, y1 - 34, '26\nbyte', fs=15, w=60)

    d.line([(1770, top + 110), (1770, y2), (1610, y2)], arrow=True)
    d.text(1780, 390, '$T_a$, số chu kỳ', fs=16, ha='left', w=140)
    for a, b in ((1380, 1330), (1100, 1030), (890, 820), (590, 530), (300, 240)):
        d.line([(a, y2), (b, y2)], arrow=True)
    d.text(855, y2 - 34, '20\nbyte', fs=15, w=60)
    d.text(1065, y2 - 34, '20\nbyte', fs=15, w=60)

    # ---- SIL branch (no serial link)
    d.block(300, 330, 230, 90, ['SIL: MEX ctrl_mex.c', 'ctrl_sil_d, ctrl_sil_s', 'cùng mã C, trên máy tính'], fill=GREEN, fs=16, bold_first=True)
    d.line([(415, top + 110), (415, 330)], arrow=True, dashed=True)
    d.line([(415, 420), (415, bot)], arrow=True, dashed=True)
    d.text(425, 300, 'sil_d, sil_s', fs=15, ha='left', w=110)
    d.text(705, 350, 'Đầu và cuối lần chạy:\nbegin: mở cổng, PING, INIT\nend: đóng cổng', fs=15, w=240)

    d.block(1890, 330, 275, 260, ['PIL/c/', 'ctrl_map.c: bảng, lead-lag', 'ctrl_pid.c: PID', 'ctrl_mappid.c: hai nhánh',
                                  'ctrl_common.c: tra bảng,', 'hàm truyền rời rạc', 'ctrl_params.h: tham số'], fill=GREEN, fs=16, bold_first=True)
    d.line([(2055, top + 110), (2055, 330)], arrow=True)

    d.text(40, 660, 'Thời gian mỗi bước: 26 byte đi khoảng 0.28 ms và 20 byte về khoảng 0.22 ms (tính từ baud); ctrl_step trên chip 5 đến 13 µs (đo); '
           'cả vòng gửi nhận đo được khoảng 1.9 đến 2.0 ms.', fs=16, ha='left', w=1500)
    d.text(40, 692, 'Simulink đứng chờ trong lúc đó (không thời gian thực). Thư mục PIL/c/ dùng chung cho MEX (SIL) và firmware (PIL).', fs=16,
           ha='left', w=1100)
    return d


def page_sequence():
    d = Diagram(2340, 1590)
    d.text(40, 18, 'MATLAB và vi điều khiển trao đổi thế nào, file C nào chạy (đọc từ trên xuống theo thời gian)', fs=21, ha='left', bold=True, w=1100)
    d.text(325, 52, 'Máy tính (MATLAB)', fs=18, bold=True, w=260)
    d.text(1255, 52, 'STM32F411 (firmware C)', fs=18, bold=True, w=300)

    a, b, c, m, p, f = 180, 470, 880, 1140, 1400, 1640      # lifelines: pil_step, pil_serial, interrupt, main loop, protocol, controller
    t_top, t_end = 160, 1570

    # ---- phase frames, then lifelines (so that blocks and arrows are drawn above them)
    for y, h in ((172, 118), (300, 322), (634, 806), (1452, 112)):
        d.frame(20, y, 1740, h, None, fill='#fbfbfb')
    for x in (a, b, c, m, p, f):
        d.line([(x, t_top), (x, t_end)], dashed=True, lw=1.0, color='#999999')
    for y, s in ((190, '0. Bật nguồn board (một lần)'), (320, '1. Đầu lần chạy: InitFcn gọi pil_step(\'begin\', id)'),
                 (653, '2. Mỗi bước k (100 001 lần trong một ca 100 s)'), (1471, '3. Cuối lần chạy: StopFcn gọi pil_step(\'end\')')):
        d.text(32, y, s, fs=16, ha='left', bold=True, w=430)

    for x, w, lines, fill in ((a, 240, ['pil_step.m', 'MATLAB', 'giữ k, chế độ, nhật ký'], BLUE),
                              (b, 240, ['pil_serial.m', 'pil_crc16.m', '.NET SerialPort'], BLUE),
                              (c, 240, ['pil_app.c', 'USART2_IRQHandler', '(hàm ngắt)'], ORANGE),
                              (m, 240, ['main.c + pil_app.c', 'pil_app_poll, handle,', 'uart_write'], ORANGE),
                              (p, 220, ['pil_proto.c', 'pil_rx_feed,', 'pil_rep_build'], ORANGE),
                              (f, 220, ['ctrl.c', 'ctrl_map.c, ctrl_pid.c,', 'ctrl_mappid.c'], GREEN)):
        d.block(x - w / 2, 76, w, 84, lines, fill=fill, fs=16, bold_first=True)
    d.text(675, 118, 'CP2102\nUSB ↔ UART\n921 600 8N1', fs=15, italic=True, w=150)

    def msg(x1, x2, y, label, lx=None, w=None, dashed=False):
        d.line([(x1, y), (x2, y)], arrow=True, dashed=dashed)
        d.text(lx if lx is not None else (x1 + x2) / 2, y - 12, label, fs=15, w=w or max(abs(x2 - x1) - 8, 60))

    def act(x, y, w, h, lines, fill=WHITE):
        d.block(x - w / 2, y, w, h, lines, fill=fill, fs=15)

    # ---- 0. power on
    act(m, 205, 440, 74, ['main.c: HAL_Init, SystemClock_Config', 'pil_app_init(): clock 100 MHz, DWT, USART2', 'while(1) pil_app_poll(): chờ byte'], ORANGE)

    # ---- 1. begin
    msg(a, b, 362, "open('COM3')")
    msg(b, c, 407, 'PING, 26 byte')
    msg(c, m, 407, 'vòng đệm')
    msg(m, b, 455, 'trả lời 20 byte: OK, tần số lõi', lx=675, w=390)
    msg(a, b, 505, "init(id)")
    msg(b, c, 505, 'INIT, 26 byte')
    msg(c, m, 505, 'vòng đệm')
    msg(m, f, 548, 'ctrl_init(id): xóa trạng thái', lx=1270, w=250)
    msg(m, b, 597, 'trả lời 20 byte: OK', lx=675, w=390)
    d.text(1425, 380, 'PING và INIT cũng đi qua\npil_proto.c như ở mục 2', fs=14, italic=True, ha='left', w=210)

    # ---- 2. one step
    msg(a, b, 698, "step(k, u)")
    act(b, 712, 230, 46, ['pack: float32 + CRC'], BLUE)
    msg(b, c, 792, 'STEP, 26 byte (sp.Write)', lx=675, w=390)
    act(c, 806, 210, 58, ['mỗi byte một ngắt:', 'cất vào vòng đệm'], ORANGE)
    msg(c, m, 896, 'lấy từng byte, xen kẽ ngắt')
    msg(m, p, 946, 'pil_rx_feed(byte)')
    msg(p, m, 984, 'đủ 26, CRC đúng', dashed=True)
    act(m, 998, 220, 40, ['handle: c0 = DWT'], ORANGE)
    msg(m, f, 1068, 'ctrl_step(&in)', lx=1270, w=250)
    msg(f, m, 1108, '$T_a$', lx=1270, w=250, dashed=True)
    act(m, 1122, 220, 40, ['c1 = DWT'], ORANGE)
    msg(m, p, 1198, 'rep_build(T_a, c1 − c0)')
    msg(p, m, 1232, '20 byte', dashed=True)
    msg(m, b, 1272, 'uart_write: 20 byte', lx=675, w=390)
    act(b, 1286, 230, 46, ['readExact, unpack'], BLUE)
    msg(b, a, 1364, '$T_a$, số chu kỳ')
    act(a, 1378, 240, 52, ['ghi nhật ký,', 'trả $T_a$ cho Simulink'], BLUE)
    d.block(640, 1330, 470, 66, ['Quá 0.5 s, sai CRC hoặc sai lệnh:', 'xóa bộ đệm, gửi lại một lần;', 'vẫn hỏng thì dừng và báo bước k'], fill='#ffffff', fs=15,
            dashed=True)

    # ---- 3. end
    msg(a, b, 1522, "close(): đóng COM3")
    act(m, 1496, 380, 52, ['chip không nhận gì thêm,', 'vẫn ở vòng chờ pil_app_poll()'], ORANGE)

    # ---- file list and build
    d.frame(1790, 76, 530, 900, None, fill='#fff8ee')
    d.text(1808, 100, 'File C trên chip', fs=18, ha='left', bold=True, w=300)
    files = [('f411/Core/Startup/startup_stm32f411vetx.s', 'bảng vector, khởi động, gọi main'),
             ('f411/Core/Src/main.c (CubeMX sinh)', 'gọi pil_app_init và pil_app_poll'),
             ('f411/Core/Src/pil_app.c (viết tay)', 'clock, DWT, UART, hàm ngắt, xử lý lệnh'),
             ('f411/Core/Src/stm32f4xx_*.c, f411/Drivers/', 'phần HAL và hệ thống'),
             ('c/pil_proto.c, .h', 'khung gói tin, CRC, tách gói'),
             ('c/ctrl.c, ctrl_api.h, ctrl_impl.h', 'giao diện chung, chọn bộ'),
             ('c/ctrl_map.c, ctrl_pid.c, ctrl_mappid.c', 'ba bộ điều khiển'),
             ('c/ctrl_common.c, .h', 'tra bảng, hàm truyền rời rạc'),
             ('c/ctrl_params.h', 'tham số, sinh bởi export_ctrl_params.m')]
    for i, (name, role) in enumerate(files):
        y = 148 + 90 * i
        d.block(1808, y, 494, 72, [name, role], fill=GREEN if name.startswith('c/ctrl') else ORANGE, fs=15, bold_first=True)

    d.frame(1790, 1000, 530, 440, None, fill=GREY)
    d.text(1808, 1024, 'Build và nạp (làm trước khi chạy)', fs=18, ha='left', bold=True, w=420)
    steps = [['1. export_ctrl_params.m', 'ghi c/ctrl_params.h'],
             ['2. CubeIDE biên dịch f411/ và thư mục liên kết c/', '-O2, real_t = float, thạch anh HSE 8 MHz'],
             ['3. nạp f411.elf qua ST-LINK', 'cáp mini-USB trên board'],
             ["4. pil_ping('COM3')", 'kiểm đường dữ liệu qua CP2102']]
    for i, s in enumerate(steps):
        y = 1052 + 76 * i
        d.block(1808, y, 494, 60, s, fill=WHITE, fs=15, bold_first=True)
        if i:
            d.line([(2055, y - 16), (2055, y)], arrow=True)
    d.text(1808, 1392, 'SIL: build_ctrl_mex.m biên dịch các file ctrl*.c cùng\nctrl_mex.c (không có pil_proto.c) cho máy tính.', fs=15, ha='left', w=500)
    return d


def main(argv):
    force = '--force' in argv
    preview = argv[argv.index('--preview') + 1] if '--preview' in argv else None
    pages = [('1. Vòng kín Simulink', page_loop()), ('2. Các lớp code', page_layers()), ('3. MATLAB và vi điều khiển', page_sequence())]

    diagrams = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, (name, d) in enumerate(pages, 1):
            f = os.path.join(tmp, 'p%d.drawio' % i)
            d.save_drawio(f)
            body = re.search(r'<diagram [^>]*>(.*)</diagram>', open(f, encoding='utf-8').read(), re.S).group(1)
            diagrams.append('<diagram name="%s" id="p%d">%s</diagram>' % (name, i, body))
            if preview:
                d.save_preview(os.path.join(preview, 'SoDo_PIL_p%d' % i), scale=1.0, pdf=False)

    out = os.path.join(REPO, 'PIL', 'docs', 'SoDo_PIL.drawio')
    n = 0
    while os.path.exists(out) and not force:
        n += 1
        out = os.path.join(REPO, 'PIL', 'docs', 'SoDo_PIL_%d.drawio' % n)
    open(out, 'w', encoding='utf-8', newline='').write('<mxfile host="drawio">%s</mxfile>' % ''.join(diagrams))
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1:])
