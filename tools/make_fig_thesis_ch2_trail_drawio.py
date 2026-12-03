"""Draw.io line drawings for thesis Sections 2.3.3-2.3.4: caster (mechanical trail e_c) and pneumatic trail t_p.

Writes Documents/Thesis/figures/Hinh_2_Caster.drawio and Hinh_2_VetKhiNen.drawio (editable sources).  A matplotlib preview of the same
primitives is written to the folder given as first argument (optional); draw.io's own export may differ slightly.
Force distribution of the second figure: brush tyre model with parabolic pressure, Pacejka (2006), Section 3.2, Eqs. (3.4)-(3.8).

Usage: python -I -X utf8 tools/make_fig_thesis_ch2_trail_drawio.py [preview_dir]
"""
import html
import math
import os
import re
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, 'Documents', 'Thesis', 'figures')
INK = '#111111'
GREY = '#555555'
AXIS = '#8b0000'


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []

    def poly(self, pts, fill='#ffffff', stroke=INK, lw=2.0):
        self.items.append(('poly', pts, fill, stroke, lw))

    def line(self, pts, lw=2.0, color=INK, arrow=False, both=False, dash=None):
        self.items.append(('line', pts, lw, color, arrow, both, dash))

    def circle(self, cx, cy, r, fill='#ffffff', stroke=INK, lw=2.0):
        self.items.append(('circle', cx, cy, r, fill, stroke, lw))

    def text(self, x, y, s, fs=24, ha='center', color=INK, bold=False):
        self.items.append(('text', x, y, s, fs, ha, color, bold))

    # -------------------------------------------------------------- helpers
    def hatch(self, pts, angle, step, lw=1.0, color=GREY):
        """parallel hatch lines clipped to a polygon"""
        a = math.radians(angle)
        c, s = math.cos(a), math.sin(a)
        rot = [(x * c + y * s, -x * s + y * c) for x, y in pts]
        ys = [p[1] for p in rot]
        y = min(ys) + step / 2
        while y < max(ys):
            xs = []
            for (x1, y1), (x2, y2) in zip(rot, rot[1:] + rot[:1]):
                if (y1 <= y < y2) or (y2 <= y < y1):
                    xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for xa, xb in zip(xs[::2], xs[1::2]):
                if xb - xa > 2:
                    self.line([(xa * c - y * s, xa * s + y * c), (xb * c - y * s, xb * s + y * c)], lw=lw, color=color)
            y += step

    # -------------------------------------------------------------- draw.io
    @staticmethod
    def _math(s):
        out = []
        for i, part in enumerate(s.split('$')):
            if i % 2 == 0:
                out.append(html.escape(part))
                continue
            t = re.sub(r'\\(alpha)', r'\1', part)
            t = re.sub(r'_\{([^}]*)\}', r'_(\1)', t)
            out.append('`' + html.escape(t) + '`')
        return ''.join(out)

    def save_drawio(self, path):
        cells = []

        def add(attr, geo):
            cells.append('<mxCell id="c%d" %s parent="1">%s</mxCell>' % (len(cells) + 2, attr, geo))

        def vertex(val, style, x, y, w, h):
            add('value="%s" style="%s" vertex="1"' % (html.escape(val, quote=True), style),
                '<mxGeometry x="%.1f" y="%.1f" width="%.1f" height="%.1f" as="geometry"/>' % (x, y, w, h))

        for it in self.items:
            k = it[0]
            if k == 'poly':
                _, pts, fill, stroke, lw = it
                xs, ys = zip(*pts)
                x0, y0, w, h = min(xs), min(ys), max(max(xs) - min(xs), 1), max(max(ys) - min(ys), 1)
                coords = ','.join('[%.4f,%.4f]' % ((x - x0) / w, (y - y0) / h) for x, y in pts)
                vertex('', 'shape=mxgraph.basic.polygon;polyCoords=[%s];polyline=0;html=1;fillColor=%s;strokeColor=%s;strokeWidth=%.1f;'
                       % (coords, fill, stroke, lw), x0, y0, w, h)
            elif k == 'circle':
                _, cx, cy, r, fill, stroke, lw = it
                vertex('', 'ellipse;html=1;fillColor=%s;strokeColor=%s;strokeWidth=%.1f;' % (fill, stroke, lw), cx - r, cy - r, 2 * r, 2 * r)
            elif k == 'line':
                _, pts, lw, color, arrow, both, dash = it
                st = 'html=1;rounded=0;strokeColor=%s;strokeWidth=%.1f;endArrow=%s;startArrow=%s;endFill=1;startFill=1;endSize=%d;startSize=%d;' % (
                    color, lw, 'block' if arrow or both else 'none', 'block' if both else 'none', int(6 + lw), int(6 + lw))
                if dash:
                    st += 'dashed=1;dashPattern=%s;fixDash=1;' % dash
                mid = ''.join('<mxPoint x="%.1f" y="%.1f"/>' % p for p in pts[1:-1])
                add('value="" style="%s" edge="1"' % st,
                    '<mxGeometry relative="1" as="geometry"><mxPoint x="%.1f" y="%.1f" as="sourcePoint"/><mxPoint x="%.1f" y="%.1f" as="targetPoint"/>%s</mxGeometry>'
                    % (pts[0] + pts[-1] + (('<Array as="points">%s</Array>' % mid) if mid else '',)))
            elif k == 'text':
                _, x, y, s, fs, ha, color, bold = it
                val = self._math(s)
                if bold:
                    val = '<b>%s</b>' % val
                w = max(40, int(len(re.sub(r'[$\\{}_]', '', s)) * fs * 0.55) + 20)
                x0 = x - w / 2 if ha == 'center' else (x if ha == 'left' else x - w)
                vertex(val, 'text;html=1;strokeColor=none;fillColor=none;align=%s;verticalAlign=middle;whiteSpace=nowrap;fontFamily=Times New Roman;'
                       'fontColor=%s;fontSize=%d;' % (ha, color, fs), x0, y - fs * 0.75, w, fs * 1.5)
        xml = ('<mxfile host="drawio"><diagram name="Page-1" id="fig"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" page="1" pageWidth="%d" '
               'pageHeight="%d" math="1" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel></diagram></mxfile>'
               % (self.w, self.h, '\n'.join(cells)))
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(xml)

    # -------------------------------------------------------------- preview
    def save_preview(self, path, dpi=140):
        plt.rcParams.update({'font.family': 'Times New Roman', 'mathtext.fontset': 'stix'})
        fig = plt.figure(figsize=(self.w / 100, self.h / 100), dpi=100)
        ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, self.w); ax.set_ylim(self.h, 0); ax.axis('off')
        for z, it in enumerate(self.items):
            k = it[0]
            if k == 'poly':
                _, pts, fill, stroke, lw = it
                ax.add_patch(Polygon(pts, closed=True, fc=fill, ec=stroke, lw=lw * 0.72, zorder=z))
            elif k == 'circle':
                _, cx, cy, r, fill, stroke, lw = it
                ax.add_patch(Circle((cx, cy), r, fc=fill, ec=stroke, lw=lw * 0.72, zorder=z))
            elif k == 'line':
                _, pts, lw, color, arrow, both, dash = it
                ls = (0, tuple(float(v) / lw for v in dash.split())) if dash else '-'
                xs, ys = zip(*pts)
                ax.plot(xs, ys, color=color, lw=lw * 0.72, ls=ls, zorder=z, solid_capstyle='butt', dash_capstyle='butt')
                heads = ([(pts[-2], pts[-1])] if arrow or both else []) + ([(pts[1], pts[0])] if both else [])
                for p, q in heads:
                    d = math.hypot(q[0] - p[0], q[1] - p[1])
                    p = (q[0] - (q[0] - p[0]) / d, q[1] - (q[1] - p[1]) / d)
                    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>,head_length=%.1f,head_width=%.1f' % (0.55 + 0.1 * lw, 0.25 + 0.05 * lw),
                                                 mutation_scale=12, color=color, lw=0.8, shrinkA=0, shrinkB=0, zorder=z + 0.5))
            elif k == 'text':
                _, x, y, s, fs, ha, color, bold = it
                ax.text(x, y, s, ha=ha, va='center', fontsize=fs * 0.72, color=color, fontweight='bold' if bold else 'normal', zorder=z)
        fig.savefig(path, dpi=dpi, facecolor='white')
        plt.close(fig)


def arc(cx, cy, r, th0, th1, n=40):
    """arc points, angles in degrees measured counter-clockwise on screen"""
    return [(cx + r * math.cos(math.radians(th0 + (th1 - th0) * i / n)), cy - r * math.sin(math.radians(th0 + (th1 - th0) * i / n))) for i in range(n + 1)]


# ====================================================================== figure 1: caster, side view
def caster():
    f = Fig(940, 780)
    cx, cy, R, yg, nu = 430, 405, 220, 610, math.radians(18)
    tan = math.tan(nu)
    ax_x = lambda y: cx + (y - cy) * tan
    xA, xP = ax_x(yg), cx
    tyre = [(x, min(y, yg)) for x, y in arc(cx, cy, R, 0, 360, 144)[:-1]]
    f.poly(tyre, fill='#d4d4d4', lw=2.5)
    f.circle(cx, cy, 182, fill='none', stroke='#777777', lw=1.0)
    f.circle(cx, cy, 148, fill='#ffffff', lw=2.0)
    f.circle(cx, cy, 134, fill='none', stroke='#999999', lw=1.0)
    for k in range(5):
        t = 90 + 72 * k + 36
        for off in (-7, 7):
            f.line([arc(cx, cy, 34, t + off * 2.4, t + off * 2.4, 1)[0], arc(cx, cy, 134, t + off * 0.7, t + off * 0.7, 1)[0]], lw=1.2, color='#999999')
    f.circle(cx, cy, 34, fill='#eeeeee', stroke='#777777', lw=1.5)
    # ground
    f.line([(90, yg), (850, yg)], lw=2.5)
    for x in range(100, 850, 18):
        f.line([(x, yg + 2), (x - 11, yg + 15)], lw=1.0, color=GREY)
    # vertical through the wheel centre and steering axis
    f.line([(cx, 100), (cx, 668)], lw=1.8, color=GREY, dash='9 6')
    f.line([(ax_x(92), 92), (ax_x(655), 655)], lw=3.2, color=AXIS, dash='20 5 4 5')
    f.circle(cx, cy, 6, fill=INK)
    # caster angle
    f.line(arc(cx, cy, 285, 90, 108), lw=1.8, both=True)
    f.text(384, 62, 'góc caster', fs=26)
    # labels
    f.text(262, 215, 'trục quay đứng', fs=26, ha='right', color=AXIS)
    f.line([(268, 215), (ax_x(215) - 4, 215)], lw=1.0, color=AXIS)
    f.text(520, 108, 'phương thẳng đứng qua tâm bánh', fs=24, ha='left')
    f.line([(514, 112), (cx + 3, 160)], lw=1.0, color=GREY)
    f.line([(690, 320), (850, 320)], lw=3.0, arrow=True)
    f.text(770, 292, 'chiều xe chạy', fs=24)
    # contact points and dimension e_c
    f.circle(xP, yg, 7, fill='#ffffff', lw=2.5)
    f.circle(xA, yg, 7, fill=AXIS, stroke=AXIS, lw=2.5)
    f.text(xP - 22, yg + 34, '$P$', fs=28)
    f.text(xA + 26, yg + 34, '$A$', fs=28)
    f.line([(xA, yg + 20), (xA, 690)], lw=1.0)
    f.line([(xP, 668), (xP, 690)], lw=1.0)
    yd = 678
    f.line([(xP - 62, yd), (xP, yd)], lw=2.2, arrow=True)
    f.line([(xA + 62, yd), (xA, yd)], lw=2.2, arrow=True)
    f.line([(xP, yd), (xA, yd)], lw=2.2)
    f.text(xA + 76, yd, '$e_c$  (thành phần cơ khí)', fs=26, ha='left')
    f.text(90, 726, '$A$: trục quay đứng cắt mặt đường', fs=24, ha='left')
    f.text(90, 758, '$P$: tâm vùng tiếp xúc của lốp', fs=24, ha='left')
    return f


# ====================================================================== figure 2: pneumatic trail, plan view of the contact patch
def brush(k):
    """normalised lateral force per unit length (mu*Fz = 1, half length 1), resultant and trail; k = theta_y*|tan alpha|"""
    q = lambda x: min(1.5 * k * (1 - x), 0.75 * (1 - x * x))
    force = 3 * k - 3 * k * k + k ** 3
    trail = (1 - k) ** 3 / (1 - k + k * k / 3) / 3
    return q, max(-1.0, 2 * k - 1), force, trail


def rounded_rect(x0, y0, x1, y1, r):
    return (arc(x1 - r, y0 + r, r, 90, 0, 10) + arc(x1 - r, y1 - r, r, 0, -90, 10) + arc(x0 + r, y1 - r, r, -90, -180, 10) + arc(x0 + r, y0 + r, r, 180, 90, 10))


def patch_panel(f, y0, k, title, head, xP=480, a=220, S=130):
    q, xt, force, trail = brush(k)
    slope = 1.5 * k * S / a
    alpha = math.degrees(math.atan(slope))
    xA = xP + 1.35 * a
    xF = xP - trail * a
    Y = lambda u: y0 - S * q(u)
    f.text(60, y0 - head, title, fs=26, ha='left', bold=True)
    f.poly(rounded_rect(xP - a, y0 - 105, xP + a, y0 + 105, 62), fill='#f4f4f4', stroke='#444444', lw=1.8)
    seg = lambda u0, u1, n=40: [(xP + a * (u0 + (u1 - u0) * i / n), Y(u0 + (u1 - u0) * i / n)) for i in range(n + 1)]
    adh = seg(xt, 1.0) + [(xP + a * xt, y0)]
    sli = seg(-1.0, xt) + [(xP + a * xt, y0)]
    f.poly(adh, fill='#d3e3f7', stroke='none', lw=0)
    f.poly(sli, fill='#f6c79a', stroke='none', lw=0)
    f.hatch(sli, 45, 11, color='#7a4410')
    f.hatch(sli, -45, 11, color='#7a4410')
    for i in range(-8, 9, 2):
        u = i / 10.0
        if S * q(u) > 16:
            f.line([(xP + a * u, y0 - 2), (xP + a * u, Y(u) + 2)], lw=1.4, color='#33557f', arrow=True)
    f.line([(xP + a * xt, y0), (xP + a * xt, Y(xt))], lw=1.2, color=INK, dash='4 3')
    f.line(seg(-1.0, 1.0, 120), lw=3.6)
    # wheel plane, velocity and slip angle
    f.line([(150, y0), (915, y0)], lw=1.6, color=GREY, dash='20 5 4 5')
    f.text(60, y0 + 24, 'mặt phẳng bánh', fs=22, ha='left', color=GREY)
    L = 250
    end = (xP + L * math.cos(math.radians(alpha)), y0 + L * math.sin(math.radians(alpha)))
    f.line([(xP, y0), end], lw=2.6, arrow=True)
    f.text(end[0] + 20, end[1] + 6, '$v$', fs=30)
    rr = 150 if alpha < 15 else 122
    f.line(arc(xP, y0, rr, 0, -alpha), lw=1.5)
    if alpha < 15:
        f.text(xP + 145, y0 + 46, '$\\alpha$', fs=28)
    else:
        f.text(xP + 148, y0 + 32, '$\\alpha$', fs=28)
    # resultant force
    top = y0 - 262 * force
    f.line([(xF, y0), (xF, top)], lw=6.0, color='#b00020', arrow=True)
    f.text(xF - 34, top + 14, '$F_y$', fs=30, color='#b00020')
    f.circle(xP, y0, 6, fill=INK)
    f.text(xP - 18, y0 + 22, '$P$', fs=26)
    # steering axis and aligning torque
    f.circle(xA, y0, 13, fill='#ffffff', stroke=AXIS, lw=2.5)
    f.line([(xA - 13, y0), (xA + 13, y0)], lw=1.8, color=AXIS)
    f.line([(xA, y0 - 13), (xA, y0 + 13)], lw=1.8, color=AXIS)
    f.text(xA, y0 - 32, '$A$', fs=28, color=AXIS)
    f.line(arc(xA, y0, 52, 70, -55), lw=2.6, color=AXIS, arrow=True)
    f.text(xA + 82, y0 - 38, '$T_z$', fs=30, color=AXIS)
    # region labels
    xs = xP + a * (-1 + xt) / 2
    f.text(190, y0 - 96, 'vùng trượt', fs=24, ha='right')
    f.line([(194, y0 - 92), (max(xs, xP - a + 34), y0 - 18)], lw=1.0)
    xa = xP + a * (max(xt, -0.2) + 0.75) / 2
    f.text(760, y0 - 100, 'vùng bám', fs=24, ha='left')
    f.line([(754, y0 - 96), (xa, y0 - 0.5 * S * q((xa - xP) / a))], lw=1.0)
    # dimensions
    y1, y2 = y0 + 150, y0 + 192
    f.line([(xF, y0 + 4), (xF, y2 + 10)], lw=1.0, dash='5 4')
    f.line([(xP, y0 + 36), (xP, y1 + 10)], lw=1.0)
    f.line([(xA, y0 + 16), (xA, y2 + 10)], lw=1.0)
    if xP - xF < 70:
        f.line([(xF - 48, y1), (xF, y1)], lw=2.0, arrow=True)
        f.line([(xP + 48, y1), (xP, y1)], lw=2.0, arrow=True)
        f.line([(xF, y1), (xP, y1)], lw=2.0)
        f.text(xF - 72, y1, '$t_p$', fs=28)
        f.line([(xP + 48, y1), (xA, y1)], lw=2.0, arrow=True)
    f.text((xP + xA) / 2 + 20, y1 - 17, '$e_c$', fs=28)
    f.line([(xF, y2), (xA, y2)], lw=2.0, both=True)
    f.text((xF + xA) / 2, y2 - 17, '$e_c + t_p$', fs=28)


def trail():
    f = Fig(1120, 965)
    f.line([(880, 62), (1050, 62)], lw=3.0, arrow=True)
    f.text(965, 34, 'chiều xe chạy', fs=24)
    patch_panel(f, 235, 0.15, '(a)  Góc trượt nhỏ: phần lớn vết còn bám, $t_p$ dài', 185)
    patch_panel(f, 735, 0.55, '(b)  Góc trượt lớn: vùng trượt rộng, $t_p$ ngắn lại', 262)
    f.text(985, 385, '$T_z = F_y(e_c + t_p)$', fs=28)
    return f


if __name__ == '__main__':
    prev = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fig in (('Hinh_2_Caster', caster()), ('Hinh_2_VetKhiNen', trail())):
        fig.save_drawio(os.path.join(OUT, name + '.drawio'))
        if prev:
            fig.save_preview(os.path.join(prev, name + '_drawio.png'))
        print('wrote', name)
