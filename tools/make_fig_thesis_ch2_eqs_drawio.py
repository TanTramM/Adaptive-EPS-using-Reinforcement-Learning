"""Draw.io versions of the thesis figures for Eqs. (2.11) and (2.12), same content as make_fig_thesis_ch2_eqs.m (geometry) and
make_fig_thesis_ch2_pt212.m (two panels).  Writes the editable .drawio sources to Documents/Thesis/figures together with colour PNG
files (used in the thesis document) rendered by matplotlib from the same primitives; draw.io's own export may differ slightly.
Schematic, no numbers: force position follows Eq. (2.12), adhesion/sliding shape follows the brush model (parabolic pressure).

Usage: python -I -X utf8 tools/make_fig_thesis_ch2_eqs_drawio.py
"""
import html
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_fig_thesis_ch2_trail_drawio import AXIS, GREY, INK, OUT, Fig, arc, rounded_rect

RED = '#9e0509'
ADH = '#d1e0f7'
SLI = '#f5bd85'
HATCH = '#8c4d14'
PATCH = '#f2f2f2'
PXCM = 1000.0 / 14.0                                   # pixels per centimetre of the MATLAB layout


class TexFig(Fig):
    """same primitives, but $..$ is LaTeX (draw.io typesets \\(..\\) with MathJax)"""

    @staticmethod
    def _math(s):
        return ''.join(html.escape(part) if i % 2 == 0 else '\\(' + html.escape(part) + '\\)' for i, part in enumerate(s.split('$')))


def footprint(f, X, Y, a, b, r, k, S):
    """rounded contact patch with the lateral deflection line; sliding part orange and hatched, adhesion part blue"""
    r_px = X(r) - X(0)
    f.poly(rounded_rect(X(-a), Y(b), X(a), Y(-b), r_px), fill=PATCH, stroke='#4d4d4d', lw=1.8)
    q = lambda u: S * min(1.5 * k * (1 - u), 0.75 * (1 - u * u))
    xt = 2 * k - 1
    seg = lambda u0, u1, n=60: [(X(a * (u0 + (u1 - u0) * i / n)), Y(q(u0 + (u1 - u0) * i / n))) for i in range(n + 1)]
    adh = seg(xt, 1.0) + [(X(a * xt), Y(0))]
    sli = seg(-1.0, xt) + [(X(a * xt), Y(0))]
    f.poly(adh, fill=ADH, stroke='none', lw=0)
    f.poly(sli, fill=SLI, stroke='none', lw=0)
    f.hatch(sli, -45, 12, lw=1.0, color=HATCH)
    return q, seg


# ====================================================================== Eq. (2.11): lever arm of the lateral force
def geometry():
    f = TexFig(1000, 725)
    s = 13.8 / 410 * PXCM
    X = lambda x: 0.1 * PXCM + (x + 205) * s
    Y = lambda y: 0.09 * PXCM + (114 - y) * s
    a, b, k, alf, ec, tp = 78, 52, 0.32, math.radians(18), 112, 36
    S = math.tan(alf) * a / (1.5 * k)                  # deflection line in the adhesion region is parallel to v
    q, seg = footprint(f, X, Y, a, b, 30, k, S)
    f.line(seg(-1.0, 1.0, 160), lw=3.6)
    f.line([(X(-122), Y(0)), (X(146), Y(0))], lw=1.6, color=GREY, dash='20 5 4 5')
    f.text(X(-125), Y(0), 'mặt phẳng bánh', fs=27, ha='right', color=GREY)
    f.text(X(-90), Y(40), 'vùng trượt', fs=27, ha='right')
    f.line([(X(-88), Y(39)), (X(-58), Y(11))], lw=1.0)
    f.text(X(88), Y(46), 'vùng bám', fs=27, ha='left')
    f.line([(X(86), Y(40)), (X(45), Y(8))], lw=1.0)
    # lateral force
    f.line([(X(-tp), Y(0)), (X(-tp), Y(80))], lw=9.0, color=RED, arrow=True)
    f.text(X(-tp + 9), Y(73), '$F_y$', fs=40, ha='left', color=RED)
    # velocity and slip angle
    f.line([(X(0), Y(0)), (X(94 * math.cos(alf)), Y(-94 * math.sin(alf)))], lw=3.4, arrow=True)
    f.line(arc(X(0), Y(0), 62 * s, 0, -18), lw=1.8)
    f.text(X(68), Y(-9), '$\\alpha$', fs=34, ha='left')
    f.text(X(96), Y(-30), '$v$', fs=34, ha='left')
    # steering axis point and aligning torque (clockwise)
    f.circle(X(ec), Y(0), 14, fill='#ffffff', stroke=RED, lw=3.0)
    f.line([(X(ec - 5), Y(0)), (X(ec + 5), Y(0))], lw=2.4, color=RED)
    f.line([(X(ec), Y(5)), (X(ec), Y(-5))], lw=2.4, color=RED)
    f.circle(X(0), Y(0), 8, fill=INK)
    f.text(X(ec - 4), Y(13), '$A$', fs=36, ha='right', color=RED)
    f.text(X(4), Y(11), '$P$', fs=36, ha='left')
    f.line(arc(X(ec), Y(0), 26 * s, 75, -62), lw=4.2, color=RED, arrow=True)
    f.text(X(ec + 31), Y(18), '$T_z$', fs=40, ha='left', color=RED)
    # travel direction
    f.line([(X(130), Y(86)), (X(196), Y(86))], lw=4.6, arrow=True)
    f.text(X(163), Y(101), 'chiều xe chạy', fs=27)
    # dimensions
    f.line([(X(-tp), Y(-2)), (X(-tp), Y(-103))], lw=1.2, color='#333333', dash='2 3')
    f.line([(X(0), Y(-8)), (X(0), Y(-80))], lw=1.4, color='#333333')
    f.line([(X(ec), Y(-9)), (X(ec), Y(-103))], lw=1.4, color='#333333')
    f.line([(X(-tp - 22), Y(-73)), (X(-tp), Y(-73))], lw=2.0, arrow=True)
    f.line([(X(-tp), Y(-73)), (X(0), Y(-73))], lw=2.0)
    f.text(X(-tp + 18), Y(-63), '$t_p$', fs=35)
    f.line([(X(0), Y(-73)), (X(ec), Y(-73))], lw=2.0, both=True)
    f.text(X(ec / 2), Y(-63), '$e_c$', fs=35)
    f.line([(X(-tp), Y(-98)), (X(ec), Y(-98))], lw=2.0, both=True)
    f.text(X((ec - tp) / 2), Y(-88), '$e_c + t_p$', fs=35)
    f.text(500, 597, '$T_z = F_y\\,(e_c + t_p)$', fs=40)
    f.text(18, 664, '$A$: trục quay đứng cắt mặt đường', fs=25, ha='left')
    f.text(18, 699, '$P$: tâm vết tiếp xúc', fs=25, ha='left')
    return f


# ====================================================================== Eq. (2.12): pneumatic trail at two slip angles
def pneumatic():
    W, H = 16 * PXCM, 10.6 * PXCM
    f = TexFig(int(round(W)), int(round(H)))
    # header: Eq. (2.12) with the subtracted term marked as Delta
    ye = 74
    f.text(470, ye, '$t_p = t_0 -$', fs=40, ha='right')
    f.text(488, ye, '$\\mathrm{sgn}(\\alpha)$', fs=40, ha='left')
    f.text(702, ye - 29, '$t_0\\,C_\\alpha\\,\\tan\\alpha$', fs=38)
    f.line([(607, ye), (797, ye)], lw=2.2)
    f.text(702, ye + 30, '$3\\mu F_z$', fs=38)
    x0, x1, yb = 490, 797, ye + 64
    xm = (x0 + x1) / 2
    brace = (arc(x0 + 14, yb, 14, 180, 270, 8) + arc(xm - 14, yb + 28, 14, 90, 0, 8) + arc(xm + 14, yb + 28, 14, 180, 90, 8)
             + arc(x1 - 14, yb, 14, 270, 360, 8))
    f.line(brace, lw=2.4)
    f.text(xm, yb + 58, '$\\Delta$', fs=38)
    a, b, t0, Smu = 75, 40, 25, 48
    s = 7.75 / 214 * PXCM
    y0cm = 1.75
    ph = 7.75 * 134 / 214
    f.line([(8 * PXCM, H - (y0cm + ph + 0.75) * PXCM), (8 * PXCM, H - (y0cm - 1.05) * PXCM)], lw=1.2, color='#bfbfbf')
    heads = ['(a)  Góc trượt rất nhỏ', '(b)  Góc trượt lớn hơn']
    desc = ['Gần như cả vết còn bám, lực đặt xa $P$ nhất', 'Phía sau đã trượt, điểm đặt lực dịch về phía $P$']
    res = ['$\\Delta \\approx 0$,  nên  $t_p \\approx t_0$', '$t_p = t_0 - \\Delta$']
    for i, k in enumerate((0.05, 0.5)):
        left = (0.15 + i * 8.0) * PXCM
        X = lambda x, left=left: left + (x + 108) * s
        Y = lambda y: H - (y0cm * PXCM + (y + 79) * s)
        q, seg = footprint(f, X, Y, a, b, 16, k, Smu)
        slope = Smu * 1.5 * k / a
        th = math.atan(slope)
        f.line([(X(a * u / 60), Y(Smu * 0.75 * (1 - (u / 60) ** 2))) for u in range(-60, 61)], lw=2.0, color='#595959', dash='2 4')
        f.line(seg(-1.0, 1.0, 160), lw=3.6)
        f.line([(X(-a - 8), Y(0)), (X(a + 10), Y(0))], lw=1.4, color=GREY, dash='20 5 4 5')
        # velocity vector, parallel to the deflection line in the adhesion region
        f.line([(X(0), Y(0)), (X(70 * math.cos(th)), Y(-70 * math.sin(th)))], lw=3.2, arrow=True)
        f.text(X(70 * math.cos(th) + 7), Y(-70 * math.sin(th) - 5), '$v$', fs=32, ha='left')
        if i == 0:
            tp = t0
            f.line([(X(-tp), Y(0)), (X(-tp), Y(32))], lw=3.8, color=RED, arrow=True)
            f.text(X(-tp + 4), Y(22), '$F_y$', fs=34, ha='left', color=RED)
            f.text(X(42), Y(-17), 'vùng bám', fs=26)
            f.line([(X(42), Y(-11)), (X(42), Y(1))], lw=1.0)
        else:
            tp = t0 * (1 - k)
            f.line(arc(X(0), Y(0), 44 * s, 0, -math.degrees(th)), lw=1.8)
            f.text(X(50 * math.cos(th / 2)), Y(-50 * math.sin(th / 2)), '$\\alpha$', fs=32, ha='left')
            f.line([(X(-tp), Y(0)), (X(-tp), Y(52))], lw=8.0, color=RED, arrow=True)
            f.text(X(-tp - 7), Y(47), '$F_y$', fs=36, ha='right', color=RED)
            f.text(X(-85), Y(44), 'vùng trượt', fs=26)
            f.line([(X(-76), Y(38)), (X(-55), Y(14))], lw=1.0)
            f.text(X(84), Y(47), 'vùng bám', fs=26)
            f.line([(X(74), Y(42)), (X(42), Y(9))], lw=1.0)
            f.text(X(31), Y(53), 'giới hạn ma sát', fs=24)
            f.line([(X(24), Y(48.5)), (X(18), Y(34.6))], lw=1.0)
        f.circle(X(0), Y(0), 7, fill=INK)
        f.text(X(3), Y(9), '$P$', fs=32, ha='left')
        # bar: t0 split into t_p and Delta
        yb = -57
        f.line([(X(-tp), Y(0)), (X(-tp), Y(yb + 5))], lw=1.4, color='#262626', dash='2 3')
        f.line([(X(0), Y(-3)), (X(0), Y(yb + 5))], lw=1.4, color='#262626')
        f.line([(X(-t0), Y(yb + 5)), (X(-t0), Y(yb - 16))], lw=1.4, color='#262626')
        f.line([(X(0), Y(yb - 5)), (X(0), Y(yb - 16))], lw=1.4, color='#262626')
        f.poly([(X(-tp), Y(yb + 5)), (X(0), Y(yb + 5)), (X(0), Y(yb - 5)), (X(-tp), Y(yb - 5))], fill='#404047', lw=1.5)
        if t0 - tp > 0.5:
            box = [(X(-t0), Y(yb + 5)), (X(-tp), Y(yb + 5)), (X(-tp), Y(yb - 5)), (X(-t0), Y(yb - 5))]
            f.poly(box, lw=1.5)
            f.hatch(box, -45, 8, lw=1.2, color=INK)
            f.text(X(-t0 - 4), Y(yb), '$\\Delta$', fs=34, ha='right')
        f.text(X(4), Y(yb), '$t_p$', fs=34, ha='left')
        f.line([(X(-t0), Y(yb - 14)), (X(0), Y(yb - 14))], lw=2.0, both=True)
        f.text(X(4), Y(yb - 15), '$t_0$', fs=34, ha='left')
        xc = (4 + i * 8) * PXCM
        f.text(xc, H - (y0cm + ph + 0.4) * PXCM, heads[i], fs=30, bold=True)
        f.text(xc, H - (y0cm - 0.3) * PXCM, desc[i], fs=26)
        f.text(xc, H - (y0cm - 0.85) * PXCM, res[i], fs=29)
    f.text(W / 2, H - 0.22 * PXCM, '$\\mathrm{sgn}(\\alpha)\\,\\tan\\alpha = |\\tan\\alpha|$, nên $\\Delta$ không âm với cả hai chiều trượt; '
           '$\\mu$ càng nhỏ thì $\\Delta$ càng lớn.', fs=26)
    return f


if __name__ == '__main__':
    for name, fig, dpi in (('Hinh_2_PT211_canh_tay_don', geometry(), 170), ('Hinh_2_PT212_vat_ly', pneumatic(), 160)):
        fig.save_drawio(os.path.join(OUT, name + '.drawio'))
        fig.save_preview(os.path.join(OUT, name + '_drawio.png'), dpi=dpi)
        print('wrote', name)
