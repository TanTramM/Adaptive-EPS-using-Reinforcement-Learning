"""Draw.io thesis figure for Eqs. (2.11) and (2.12): lever arm of the front lateral force about the steering axis at two slip angles,
(a) very small and (b) larger, with the contact centre P and the steering axis point A aligned vertically.  Writes the editable .drawio
source to Documents/Thesis/figures together with a colour PNG (used in the thesis document) rendered by matplotlib from the same
primitives; draw.io's own export may differ slightly.  Schematic, no numbers: force position follows Eq. (2.12), adhesion/sliding shape
follows the brush model (parabolic pressure).

Usage: python -I -X utf8 tools/make_fig_thesis_ch2_eqs_drawio.py [--lang viet|eng] [--out DIR]   (default: Vietnamese labels, Documents/Thesis/figures)
"""
import html
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_fig_thesis_ch2_trail_drawio import GREY, INK, OUT, Fig, arc

NAME = 'Hinh_2_canh_tay_don'
RED = '#9e0509'
ADH = '#d1e0f7'
SLI = '#f5bd85'
HATCH = '#8c4d14'
DARK = '#404047'
LABELS = {
    'viet': {'a': '(a)  Góc trượt rất nhỏ:  ', 'b': '(b)  Góc trượt lớn hơn:  ', 'travel': 'chiều xe chạy', 'plane': 'mặt phẳng bánh',
             'adh': 'vùng bám', 'sli': 'vùng trượt', 'limit': 'giới hạn ma sát'},
    'eng': {'a': '(a)  Very small slip angle:  ', 'b': '(b)  Larger slip angle:  ', 'travel': 'direction of travel', 'plane': 'wheel plane',
            'adh': 'adhesion region', 'sli': 'sliding region', 'limit': 'friction limit'},
}
L = LABELS['viet']


class TexFig(Fig):
    """same primitives, but $..$ is LaTeX (draw.io typesets \\(..\\) with MathJax)"""

    @staticmethod
    def _math(s):
        return ''.join(html.escape(part) if i % 2 == 0 else '\\(' + html.escape(part) + '\\)' for i, part in enumerate(s.split('$')))


def footprint(f, X, Y, a, k, S):
    """lateral deflection line over the contact length 2a (no patch outline); sliding part orange and hatched, adhesion part blue"""
    q = lambda u: S * min(1.5 * k * (1 - u), 0.75 * (1 - u * u))
    xt = 2 * k - 1
    seg = lambda u0, u1, n=60: [(X(a * (u0 + (u1 - u0) * i / n)), Y(q(u0 + (u1 - u0) * i / n))) for i in range(n + 1)]
    adh = seg(xt, 1.0) + [(X(a * xt), Y(0))]
    sli = seg(-1.0, xt) + [(X(a * xt), Y(0))]
    f.poly(adh, fill=ADH, stroke='none', lw=0)
    f.poly(sli, fill=SLI, stroke='none', lw=0)
    f.hatch(sli, -45, 12, lw=1.0, color=HATCH)
    return q, seg


def lever_arm():
    W, H = 1000, 900
    f = TexFig(W, H)
    s = W / 343.0                                      # pixels per drawing unit
    X = lambda x: (x + 178) * s
    a, t0, ec, S = 75, 25, 112, 48                     # half contact length, trail at zero slip, mechanical trail, deflection scale

    panels = (  # k (share of the sliding limit), baseline y, title, force length, force width, dimension row
        (0.05, 197, L['a'] + '$t_p \\approx t_0$', 36, 6.0, -30),
        (0.50, 635, L['b'] + '$t_p = t_0 - \\Delta$', 55, 9.0, -52),
    )
    for i, (k, y0, title, flen, fw, r1) in enumerate(panels):
        Y = lambda y, y0=y0: y0 - y * s
        tp = t0 * (1 - k)
        r0, r2 = r1 - 11, r1 - 28                      # rows of t0 and of e_c + t_p
        f.text(15, 24 if i == 0 else 415, title, fs=30, ha='left', bold=True)
        q, seg = footprint(f, X, Y, a, k, S)
        f.line([(X(a * u / 60), Y(S * 0.75 * (1 - (u / 60) ** 2))) for u in range(-60, 61)], lw=2.0, color='#595959', dash='2 4')
        f.line(seg(-1.0, 1.0, 160), lw=3.6)
        f.line([(X(-83), Y(0)), (X(ec + 27), Y(0))], lw=1.6, color=GREY, dash='20 5 4 5')
        # velocity vector, parallel to the deflection line in the adhesion region
        th = math.atan(S * 1.5 * k / a)
        vx, vy = 70 * math.cos(th), -70 * math.sin(th)
        f.line([(X(0), Y(0)), (X(vx), Y(vy))], lw=3.2, arrow=True)
        f.text(X(vx + 7), Y(vy - 5), '$v$', fs=32, ha='left')
        # lateral force
        f.line([(X(-tp), Y(0)), (X(-tp), Y(flen))], lw=fw, color=RED, arrow=True)
        if i == 0:
            f.line([(X(100), Y(50)), (X(158), Y(50))], lw=4.6, arrow=True)
            if L is LABELS['viet']:
                f.text(X(129), Y(62), L['travel'], fs=27)
            else:                                      # longer text: right-aligned with the arrow tip so it stays inside the frame
                f.text(X(158), Y(62), L['travel'], fs=27, ha='right')
            f.text(X(-88), Y(0), L['plane'], fs=27, ha='right', color=GREY)
            f.text(X(-tp + 4), Y(27), '$F_y$', fs=36, ha='left', color=RED)
            f.text(X(48), Y(35), L['adh'], fs=26)
            f.line([(X(42), Y(30)), (X(34), Y(3))], lw=1.0)
        else:
            f.line(arc(X(0), Y(0), 44 * s, 0, -math.degrees(th)), lw=1.8)
            f.text(X(50 * math.cos(th / 2)), Y(-50 * math.sin(th / 2)), '$\\alpha$', fs=34, ha='left')
            f.text(X(-tp - 7), Y(50), '$F_y$', fs=38, ha='right', color=RED)
            f.text(X(-105), Y(42), L['sli'], fs=26)
            f.line([(X(-96), Y(37)), (X(-56), Y(13))], lw=1.0)
            f.text(X(86), Y(43), L['adh'], fs=26)
            f.line([(X(76), Y(38)), (X(42), Y(10))], lw=1.0)
            f.text(X(31), Y(55), L['limit'], fs=24)
            f.line([(X(24), Y(50.5)), (X(18), Y(34.8))], lw=1.0)
        # contact centre, steering axis point and aligning torque (clockwise)
        f.circle(X(0), Y(0), 8, fill=INK)
        f.text(X(3), Y(9), '$P$', fs=34, ha='left')
        f.circle(X(ec), Y(0), 13, fill='#ffffff', stroke=RED, lw=3.0)
        f.line([(X(ec - 4.5), Y(0)), (X(ec + 4.5), Y(0))], lw=2.4, color=RED)
        f.line([(X(ec), Y(4.5)), (X(ec), Y(-4.5))], lw=2.4, color=RED)
        f.text(X(ec - 4), Y(12), '$A$', fs=34, ha='right', color=RED)
        f.line(arc(X(ec), Y(0), 19 * s, 75, -62), lw=4.2, color=RED, arrow=True)
        f.text(X(ec + 22), Y(15), '$T_z$', fs=38, ha='left', color=RED)
        # extension lines
        f.line([(X(-tp), Y(-2)), (X(-tp), Y(r2 - 5))], lw=1.3, color='#262626', dash='2 3')
        f.line([(X(0), Y(-4)), (X(0), Y(r0 - 4))], lw=1.4, color='#262626')
        f.line([(X(-t0), Y(r1)), (X(-t0), Y(r0 - 4))], lw=1.4, color='#262626')
        f.line([(X(ec), Y(-6)), (X(ec), Y(r2 - 5))], lw=1.4, color='#262626')
        # row 1: t_p (dark), the part lost to the slip angle (hatched), and e_c
        h = 4.5
        f.poly([(X(-tp), Y(r1 + h)), (X(0), Y(r1 + h)), (X(0), Y(r1 - h)), (X(-tp), Y(r1 - h))], fill=DARK, lw=1.5)
        if i == 1:
            box = [(X(-t0), Y(r1 + h)), (X(-tp), Y(r1 + h)), (X(-tp), Y(r1 - h)), (X(-t0), Y(r1 - h))]
            f.poly(box, lw=1.5)
            f.hatch(box, -45, 8, lw=1.2, color=INK)
            f.text(X(-t0 - 4), Y(r1), '$\\Delta$', fs=34, ha='right')
        f.text(X(-tp / 2 + (3 if i else 0)), Y(r1 + 11), '$t_p$', fs=34)
        f.line([(X(0), Y(r1)), (X(ec), Y(r1))], lw=2.0, both=True)
        f.text(X(ec / 2 + 6), Y(r1 + 9), '$e_c$', fs=34)
        # row 0: t0
        f.line([(X(-t0), Y(r0)), (X(0), Y(r0))], lw=2.0, both=True)
        f.text(X(-t0 - 4), Y(r0 - 2), '$t_0$', fs=34, ha='right')
        # row 2: total lever arm
        f.line([(X(-tp), Y(r2)), (X(ec), Y(r2))], lw=2.6, color=RED, both=True)
        f.text(X((ec - tp) / 2 + 6), Y(r2 + 9), '$e_c + t_p$', fs=34, color=RED)
    f.line([(15, 386), (W - 15, 386)], lw=1.2, color='#bfbfbf')
    return f


if __name__ == '__main__':
    lang = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else 'viet'
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else OUT
    L = LABELS[lang]
    fig = lever_arm()
    fig.save_drawio(os.path.join(out, NAME + '.drawio'))
    fig.save_preview(os.path.join(out, NAME + '_drawio.png'), dpi=170)
    print('wrote', NAME)
