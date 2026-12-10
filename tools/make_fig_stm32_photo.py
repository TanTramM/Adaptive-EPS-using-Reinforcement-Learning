"""Annotated photo of the PIL bench (thesis Fig. 5.3).

Source:  Documents/Thesis/viet/draft/ch5/STM32_PIL_goc.png  (portrait photo)
Output:  Documents/Thesis/viet/draft/ch5/STM32_PIL.jpg      (rotated, cropped, labelled)
Edits to the picture itself: 90 deg rotation, crop, mild brightening, laptop stickers painted over.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "Documents" / "Thesis" / "viet" / "draft" / "ch5"
CROP = (380, 20, 2470, 1320)  # in the rotated photo
FONT = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 48)

# label text, box centre, point on the object (output pixel coordinates)
LABELS = [
    ("Hai dây UART (PA2, PA3)", (610, 78), (760, 245)),
    ("Mạch CP2102 (USB – UART)", (1300, 78), (1195, 292)),
    ("Bo STM32F411E-Discovery", (500, 680), (410, 565)),
    ("Cáp USB của ST-LINK\n(cấp nguồn, nạp)", (1365, 735), (885, 745)),
    ("Bộ chia USB", (1760, 1190), (1760, 1070)),
    ("Máy tính mô phỏng\nđối tượng", (520, 960), (700, 1170)),
]


def paint_over(img, box, ref_x):
    """Replace box with the row-wise median colour of the plain area ref_x."""
    a = np.asarray(img).astype(float)
    x0, y0, x1, y1 = box
    row = np.median(a[y0:y1, ref_x[0]:ref_x[1]], axis=1)
    noise = np.random.default_rng(0).normal(0.0, 2.0, (y1 - y0, x1 - x0, 1))
    patch = np.clip(row[:, None, :] + noise, 0, 255).astype(np.uint8)
    mask = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(mask).rectangle((5, 5, x1 - x0 - 6, y1 - y0), fill=255)
    img.paste(Image.fromarray(patch), (x0, y0), mask.filter(ImageFilter.GaussianBlur(3)))


def main():
    img = Image.open(FIG_DIR / "STM32_PIL_goc.png").convert("RGB")
    img = img.transpose(Image.ROTATE_270).crop(CROP)
    paint_over(img, (264, 1160, 505, 1300), (540, 640))
    img = img.point(lambda v: int(round(255 * (v / 255.0) ** 0.85)))

    draw = ImageDraw.Draw(img)
    for text, (cx, cy), target in LABELS:
        l, t, r, b = draw.multiline_textbbox((0, 0), text, font=FONT, align="center", spacing=6)
        w, h = r - l, b - t
        box = (cx - w / 2 - 18, cy - h / 2 - 14, cx + w / 2 + 18, cy + h / 2 + 14)
        draw.line([(cx, cy), target], fill=(255, 205, 0), width=7)
        draw.ellipse((target[0] - 12, target[1] - 12, target[0] + 12, target[1] + 12),
                     fill=(255, 205, 0), outline=(0, 0, 0), width=3)
        draw.rounded_rectangle(box, radius=12, fill=(255, 255, 255), outline=(0, 0, 0), width=4)
        draw.multiline_text((cx - w / 2 - l, cy - h / 2 - t), text, font=FONT, fill=(0, 0, 0),
                            align="center", spacing=6)

    img.save(FIG_DIR / "STM32_PIL.jpg", quality=92)
    print(img.size)


if __name__ == "__main__":
    main()
