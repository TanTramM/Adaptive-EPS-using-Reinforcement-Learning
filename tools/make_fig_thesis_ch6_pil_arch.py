"""Two architecture figures of the PIL setup for Section 6.2 of the thesis (PNG, Vietnamese labels, fonts sized for a 16 cm wide figure).

  Hinh_PIL_VongKin.png   closed loop in Simulink: which blocks are unchanged and which one calls the microcontroller
  Hinh_PIL_KienTruc.png  what happens in one 1 ms step: MATLAB side, serial link, firmware, controller code

The editable three-page draw.io version for the project folder is made by tools/make_fig_pil_drawio.py; these two are the thesis versions
(larger text, no footnotes, no SIL branch) and are drawn here directly.

Usage: C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/make_fig_thesis_ch6_pil_arch.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drawio_kit import Diagram

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, 'Documents', 'Thesis', 'figures')
WHITE, BLUE, ORANGE, GREEN, GREY = '#ffffff', '#dce8f8', '#fde9d0', '#e3f1dc', '#f2f2f2'


class Shift:
    """Draws on a Diagram with every x moved left by ox, so the canvas has no empty left margin."""

    def __init__(self, d, ox):
        self.d, self.ox = d, ox

    def block(self, x, y, w, h, lines, **kw):
        self.d.block(x - self.ox, y, w, h, lines, **kw)

    def frame(self, x, y, w, h, label=None, **kw):
        self.d.frame(x - self.ox, y, w, h, label, **kw)

    def line(self, pts, **kw):
        self.d.line([(a - self.ox, b) for a, b in pts], **kw)

    def text(self, x, y, s, **kw):
        self.d.text(x - self.ox, y, s, **kw)

    def dot(self, x, y):
        self.d.dot(x - self.ox, y)


def fig_loop():
    d = Diagram(1330, 770)
    g = Shift(d, 140)
    F = 22

    # chip and serial link (above the controller block)
    g.block(450, 20, 280, 82, ['STM32F411', 'ctrl_step', '(Map, PID, MapPID)'], fill=ORANGE, fs=F, bold_first=True)
    g.line([(560, 175), (560, 102)], arrow=True, dashed=True)
    g.line([(620, 102), (620, 175)], arrow=True, dashed=True)
    g.text(548, 134, 'yêu cầu', fs=20, ha='right', w=120)
    g.text(632, 134, 'trả lời', fs=20, ha='left', w=120)
    g.text(750, 60, 'UART', fs=20, ha='left', italic=True, w=160)

    # controller subsystem
    g.frame(320, 148, 432, 322, None, fill='#f4f8fd')
    g.block(490, 175, 240, 260, ['PIL_ctrl', 'MATLAB Function', '', 'gọi pil_step'], fill=BLUE, fs=F, bold_first=True)
    g.block(355, 353, 110, 50, ['Trễ 1 ms'], fill=BLUE, fs=20)
    for y, s in ((222, '$T_{s,m}$'), (274, '$v_m$'), (326, '$a_{y,m}$'), (378, '$T_{a,lim}$')):
        g.text(496, y - 15, s, fs=20, ha='left', w=80)

    # blocks that are not touched
    g.block(810, 255, 210, 130, ['Actuator', 'chặn $T_{a,max}$,', 'trễ động cơ'], fs=F, bold_first=True)
    g.block(770, 430, 150, 60, ['AssistLimit'], fs=F, bold_first=True)
    g.block(1120, 165, 230, 280, ['Plant', 'cột lái, lốp,', 'thân xe'], fs=23, bold_first=True)
    g.block(1100, 560, 230, 190, ['Sensors', 'nhiễu, lượng tử,', 'giữ mẫu'], fs=23, bold_first=True)

    # scenario inputs
    for x, s in ((1175, r'$\theta_1$'), (1235, r'$\mu$'), (1295, '$v$')):
        g.line([(x, 85), (x, 165)], arrow=True)
        g.text(x, 62, s, fs=26, w=50)

    # forward path
    g.line([(730, 300), (810, 300)], arrow=True)
    g.text(770, 270, '$T_{a,cmd}$', fs=24, w=100)
    g.line([(1020, 300), (1120, 300)], arrow=True)
    g.text(1060, 272, '$T_a$', fs=24, w=60)
    g.line([(795, 430), (795, 345), (810, 345)], arrow=True)
    g.text(805, 404, '$T_{a,max}$', fs=22, ha='left', w=100)

    # plant outputs into the sensors
    g.line([(1350, 258), (1440, 258), (1440, 715), (1330, 715)], arrow=True)
    g.text(1395, 232, '$T_s$', fs=24, w=50)
    g.line([(1350, 350), (1395, 350), (1395, 612), (1330, 612)], arrow=True)
    g.text(1368, 322, '$a_y$', fs=24, w=50)
    g.line([(1385, 662), (1330, 662)], arrow=True)
    g.text(1398, 662, '$v$', fs=24, ha='left', w=30)

    # measured signals back to the controller
    g.line([(1100, 612), (250, 612), (250, 326), (490, 326)], arrow=True)
    g.text(1040, 590, '$a_{y,m}$', fs=24, w=80)
    g.line([(1100, 662), (215, 662), (215, 274), (490, 274)], arrow=True)
    g.text(1040, 640, '$v_m$', fs=24, w=80)
    g.line([(1100, 715), (180, 715), (180, 222), (490, 222)], arrow=True)
    g.text(1040, 693, '$T_{s,m}$', fs=24, w=80)
    g.dot(845, 662)
    g.line([(845, 662), (845, 490)], arrow=True)

    # limited command back to the controller
    g.line([(1020, 345), (1060, 345), (1060, 548), (285, 548), (285, 378), (355, 378)], arrow=True)
    g.text(960, 524, '$T_{a,lim}$', fs=24, w=90)
    g.line([(465, 378), (490, 378)], arrow=True)
    return d


def fig_arch():
    d = Diagram(1100, 800)
    F = 22
    d.frame(20, 40, 1060, 270, None, fill=GREY)
    d.text(40, 62, 'Máy tính (MATLAB, Simulink)', fs=21, ha='left', bold=True, w=420)
    d.frame(20, 420, 1060, 375, None, fill='#fff8ee')
    d.text(300, 442, 'STM32F411 (firmware C, 100 MHz)', fs=21, ha='left', bold=True, w=440)

    d.block(50, 90, 440, 140, ['1. Gửi: PIL_ctrl, pil_serial', 'gom $T_{s,m}$, $v_m$, $a_{y,m}$, $T_{a,lim}$;', 'đổi float32, thêm CRC-16'],
            fill=BLUE, fs=F, bold_first=True)
    d.block(610, 90, 440, 140, ['5. Nhận: pil_serial, pil_step', 'kiểm CRC, đổi về double,', 'trả $T_{a,cmd}$ cho Simulink'], fill=BLUE, fs=F, bold_first=True)

    d.block(50, 330, 1000, 60, ['CP2102 (USB-UART), 921 600 baud, 8N1'], fs=F, bold_first=True)
    d.line([(270, 230), (270, 330)], arrow=True)
    d.text(285, 280, 'yêu cầu 26 byte', fs=20, ha='left', w=240)
    d.line([(830, 330), (830, 230)], arrow=True)
    d.text(845, 280, 'trả lời 20 byte', fs=20, ha='left', w=240)

    d.block(50, 470, 440, 120, ['2. Nhận: pil_app, pil_proto', 'ngắt USART2, vòng đệm,', 'tách gói, kiểm CRC'], fill=ORANGE, fs=F, bold_first=True)
    d.line([(270, 390), (270, 470)], arrow=True)
    d.block(50, 630, 440, 120, ['3. ctrl_step (thư mục PIL/c)', 'ctrl_map.c, ctrl_pid.c, ctrl_mappid.c,', 'ctrl_common.c, ctrl_params.h'], fill=GREEN, fs=F, bold_first=True)
    d.line([(270, 590), (270, 630)], arrow=True)
    d.block(610, 630, 440, 120, ['4. Trả lời: pil_proto', '$T_{a,cmd}$, số chu kỳ, CRC-16,', 'gửi từng byte qua USART2'], fill=ORANGE, fs=F, bold_first=True)
    d.line([(490, 690), (610, 690)], arrow=True)
    d.line([(830, 630), (830, 390)], arrow=True)

    d.text(655, 520, 'Truyền 26 byte: 0.28 ms\nTruyền 20 byte: 0.22 ms\nctrl_step: 5 đến 13 µs', fs=20, w=330)
    return d


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, d in (('Hinh_PIL_VongKin', fig_loop()), ('Hinh_PIL_KienTruc', fig_arch())):
        d.save_preview(os.path.join(OUT, name), scale=1.0, pdf=False)
        print('wrote', os.path.join(OUT, name + '.png'))


if __name__ == '__main__':
    main()
