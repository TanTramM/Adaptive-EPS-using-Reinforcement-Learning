"""Vẽ phóng to mô-men tay lái ở đoạn đường trơn dần của SLIP cho slide 11, lưu vào assets/slip_zoom.png.
Cùng dữ liệu Simulink đã lưu của hình thang hệ số bám trong quyển (chuỗi nhiễu 99999, xem tools/make_fig_thesis_add.m phần 5C),
chỉ đổi thang trục; vẽ độ lớn |T_s| để đường thấp hơn nghĩa là tay lái nhẹ hơn.
Usage: python tools/ppt_baove/render_slip_zoom.py"""
import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import ASSETS, BUILD, INK, ROOT

plt.rcParams.update({"font.family": ["Carlito", "DejaVu Sans"], "font.size": 15, "mathtext.fontset": "custom",
                     "mathtext.it": "Carlito:italic", "mathtext.rm": "Carlito"})
T0, T1 = 48.0, 61.45    # hai bậc 0.5, 0.33; bậc 0.24 không đưa lên slide vì góc trượt thân xe vượt 10 độ


def read(name):
    path = os.path.join(ROOT, "Result", "Controllers", name, "Cases_ssw", f"{name}_SLIP_sig_s99999.csv")
    with open(path, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if T0 <= float(r["t"]) <= T1]
    return {k: [abs(float(r[k])) for r in rows] for k in ("t", "T_s", "T_d_ref", "mu")}


def main():
    fig, (top, low) = plt.subplots(2, 1, figsize=(5.9, 4.9), sharex=True, gridspec_kw={"height_ratios": [3, 1], "hspace": 0.12})
    for name, color in BUILD.items():
        data = read(name)
        top.plot(data["t"], data["T_s"], color="#" + color, lw=1.8, label=name)
    top.plot(data["t"], data["T_d_ref"], "--", color="#" + INK, lw=1.4, label="mục tiêu")
    low.plot(data["t"], data["mu"], color="#" + INK, lw=1.8)
    top.set_ylabel("Mô-men tay lái (N·m)")
    top.legend(loc="lower left", fontsize=14, frameon=True)
    low.set_ylabel("Hệ số bám")
    low.set_ylim(0, 1)
    low.set_yticks([0, 0.8], ["0", "0.8"], fontsize=13)
    for t, mu in ((53.9, "0.5"), (58.9, "0.33")):    # value written above each step
        low.text(t, float(mu) + 0.08, mu, ha="center", va="bottom", fontsize=13, color="#" + INK)
    low.set_xlabel("Thời gian (s)")
    low.set_xlim(T0, T1)
    for ax in (top, low):
        ax.grid(color="#E1E5EA", lw=0.8)
        ax.spines[["top", "right"]].set_visible(False)
    fig.align_ylabels()
    fig.savefig(os.path.join(ASSETS, "slip_zoom.png"), dpi=220, bbox_inches="tight", pad_inches=0.05)


if __name__ == "__main__":
    main()
