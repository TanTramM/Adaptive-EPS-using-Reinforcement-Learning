"""Thesis Figure 2.3 (Vietnamese): pneumatic trail, physical picture and lever arm.

(a) side view of the rolling wheel: tread elements on the rim, contact length 2a (drawn here,
    after Pacejka, Tyre and Vehicle Dynamics, Fig. 3.2, p. 94; brush tyre model);
(b), (c) top view of the contact patch at a very small and a larger slip angle, with t_p, e_c, A, T_z:
    the existing drawing Hinh_2_canh_tay_don_drawio.png, panel labels (a), (b) repainted as (b), (c).
Illustration, not to scale.
Usage: python -I tools/make_fig_thesis_ch2_tire.py
"""
import io
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch
from PIL import Image, ImageDraw, ImageFont

plt.rcParams.update({'font.family': 'Times New Roman', 'mathtext.fontset': 'stix', 'font.size': 12.5})
RED, TIRE, GREY = '#9b0d0d', '#3a3a3a', '#8a8a8a'
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Documents', 'Thesis', 'viet', 'draft', 'ch2')
ARM = os.path.join(D, 'Hinh_2_canh_tay_don_drawio.png')
OUT = os.path.join(D, 'Hinh_2_3_Vet_lop.png')
BOLD = 'C:/Windows/Fonts/timesbd.ttf'


def arrow(ax, p, q, color='k', lw=1.2, style='-|>', ms=10):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color, lw=lw, shrinkA=0, shrinkB=0))


def side_view():
    fig, ax = plt.subplots(figsize=(3.7, 5.1))
    R, A = 1.7, 0.55
    h = np.sqrt(R ** 2 - A ** 2)
    th = np.linspace(0, 2 * np.pi, 721)
    ax.fill(R * np.cos(th), np.maximum(h + R * np.sin(th), 0), color=TIRE)    # flattened in the contact patch
    ax.add_patch(Circle((0, h), 0.62 * R, color='#b9bcc2'))
    ax.add_patch(Circle((0, h), 0.18 * R, color='#7d8088'))
    for t in np.linspace(0, 2 * np.pi, 48, endpoint=False):                 # tread elements
        c, s = np.cos(t), np.sin(t)
        if h + 0.97 * R * s < 0.02:
            continue
        ax.plot([0.80 * R * c, 0.97 * R * c], [h + 0.80 * R * s, h + 0.97 * R * s], color='#d8d8d8', lw=0.8)
    ax.plot([-2.2, 2.2], [0, 0], color='k', lw=1.0)
    for xx in np.arange(-2.1, 2.2, 0.22):
        ax.plot([xx, xx - 0.14], [0, -0.14], color=GREY, lw=0.6)
    ax.plot([-A, A], [0, 0], color=RED, lw=3)
    ax.plot(0, 0, 'o', color='k', ms=4)
    ax.text(0.07, 0.08, '$P$', ha='left', va='bottom', color='white')
    arrow(ax, (-A, -0.42), (A, -0.42), lw=0.9, style='<|-|>', ms=8)
    ax.text(0, -0.52, 'vết tiếp xúc dài $2a$', ha='center', va='top')
    r = 0.95 * R / 2
    ax.add_patch(Arc((0, h), 2 * r, 2 * r, theta1=20, theta2=110, color='white', lw=1.1))
    arrow(ax, (r * np.cos(np.radians(25)), h + r * np.sin(np.radians(25))),
          (r * np.cos(np.radians(15)), h + r * np.sin(np.radians(15))), 'white', ms=8)
    arrow(ax, (0.35, h + R + 0.3), (1.75, h + R + 0.3), 'k', lw=1.4)
    ax.text(1.83, h + R + 0.3, '$v$', va='center')
    ax.annotate('phần tử gai lốp', xy=(-0.88 * R * np.cos(np.radians(40)), h + 0.88 * R * np.sin(np.radians(40))),
                xytext=(-2.2, 4.4), arrowprops=dict(arrowstyle='-', lw=0.6), ha='left')
    ax.text(-2.2, 5.15, '(a)  Nhìn từ bên cạnh', fontsize=12.5, fontweight='bold', va='top')
    ax.set_xlim(-2.25, 2.25)
    ax.set_ylim(-0.95, 5.25)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.subplots_adjust(0, 0, 1, 1)
    buf = io.BytesIO()
    fig.savefig(buf, dpi=300, facecolor='white')
    plt.close(fig)
    buf.seek(0)
    return Image.open(buf).convert('RGB')


def relabel(im):
    """Repaint the panel labels (a), (b) of the lever-arm drawing as (b), (c)."""
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, 50)
    for y0, new in [(15, '(b)'), (675, '(c)')]:
        d.rectangle((25, y0, 100, y0 + 58), fill='white')
        d.text((29, y0 + 2), new, font=f, fill='black')
    return im


side = side_view()
arm = relabel(Image.open(ARM).convert('RGB'))
s = arm.height / side.height
side = side.resize((round(side.width * s), arm.height), Image.LANCZOS)
gap = 40
out = Image.new('RGB', (side.width + gap + arm.width, arm.height), 'white')
out.paste(side, (0, 0))
out.paste(arm, (side.width + gap, 0))
out.save(OUT, dpi=(300, 300))
print('written', OUT, out.size)
