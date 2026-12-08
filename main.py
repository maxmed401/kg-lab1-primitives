"""КГ ЛР1 — побудова простих графічних примітивів (варіант 1)."""

from __future__ import annotations

import math
import os

from PIL import Image, ImageDraw, ImageFont

FONT = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 18)
W, H = 800, 600
BG = (15, 23, 42)
GRID = (30, 41, 59)


def grid(draw: ImageDraw.ImageDraw) -> None:
    for x in range(0, W, 50):
        draw.line((x, 0, x, H), fill=GRID)
    for y in range(0, H, 50):
        draw.line((0, y, W, y), fill=GRID)


def polygon(cx: float, cy: float, r: float, n: int, start: float = -90.0):
    return [(cx + r * math.cos(math.radians(start + i * 360 / n)),
             cy + r * math.sin(math.radians(start + i * 360 / n))) for i in range(n)]


def main() -> None:
    os.makedirs("results", exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    grid(d)

    # 1. Точка (центр сцени)
    d.ellipse((396, 296, 404, 304), fill=(239, 68, 68))

    # 2. Лінія (лівий нижній → правий верхній кут)
    d.line((50, 550, 750, 50), fill=(34, 197, 94), width=3)

    # 3. Трикутник (синій, напівпрозорий)
    tri = [(400, 110), (320, 250), (480, 250)]
    d.polygon(tri, fill=(59, 130, 246, 180), outline=(147, 197, 253))
    d.text((395, 265), "трикутник", font=FONT, fill=(147, 197, 253))

    # 4. П'ятикутник (жовтий, напівпрозорий)
    pent = polygon(620, 390, 80, 5)
    d.polygon(pent, fill=(250, 204, 21, 170), outline=(253, 224, 71))
    d.text((585, 480), "п'ятикутник", font=FONT, fill=(253, 224, 71))

    # 5. Вершини примітивів
    for p in tri + pent:
        d.ellipse((p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3), fill=(255, 255, 255))

    d.text((20, 20), "ЛР1 · базові примітиви · Кулинич Д. А., КН-2528Б",
           font=FONT, fill=(148, 163, 184))
    img.save("results/primitives.png")
    print("point:", (400, 300))
    print("line:", (50, 550), "->", (750, 50))
    print("triangle:", tri)
    print("pentagon:", [(round(x), round(y)) for x, y in pent])
    print("saved results/primitives.png")


if __name__ == "__main__":
    main()
