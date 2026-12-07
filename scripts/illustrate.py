"""Regenera as capas editoriais com Pillow (opcional, fora do build)."""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "app/static/images"
OUT.mkdir(parents=True, exist_ok=True)
rng = random.Random(24)
w, h = 1000, 780
img = Image.new("RGB", (w, h), "#193c36")
draw = ImageDraw.Draw(img)
# Sol impresso com hachuras horizontais.
for y in range(80, 365, 4):
    radius = (142**2 - (y - 222) ** 2) ** 0.5 if abs(y - 222) <= 142 else 0
    draw.line((672 - radius, y, 672 + radius, y), fill="#d4d0a0", width=2)
# Cada curva corresponde a uma secção horizontal de um relevo imaginado.
for i in range(200):
    t = i / 199
    points = []
    for x in range(-4, w + 5, 4):
        a = x / w
        ridge = 190 * math.exp(-(((a - 0.41 + 0.10 * t) / 0.21) ** 2))
        ridge += 100 * math.exp(-(((a - 0.82 - 0.10 * t) / 0.24) ** 2))
        wave = math.sin(10 * a + 5 * t) * 31 + math.sin(23 * a - 6 * t) * 14
        y = 463 + 430 * t - (1 - 0.28 * t) * ridge + wave + 25 * math.sin(7 * t + 4 * a)
        points.append((x, y))
    draw.polygon([*points, (w, h + 100), (-4, h + 100)], fill="#203f36")
    draw.line(
        points, fill=tuple(int(v * (1 - 0.28 * t)) for v in (203, 211, 171)), width=2
    )
for _ in range(65000):
    x, y = rng.randrange(w), rng.randrange(h)
    rgb = img.getpixel((x, y))
    shift = rng.choice([-8, 8])
    img.putpixel((x, y), tuple(max(0, min(255, v + shift)) for v in rgb))
img.save(OUT / "relief.webp", quality=89)
# Disco e sulcos de um vinil para o estudo musical.
img = Image.new("RGB", (900, 520), "#d6ad82")
d = ImageDraw.Draw(img)
for r in range(330, 0, -1):
    color = ("#273534", "#40504b", "#34433d", "#293c39")[r % 4]
    d.ellipse((565 - r, 290 - r, 565 + r, 290 + r), fill=color)
d.ellipse((470, 195, 660, 385), fill="#bc7754")
d.ellipse((554, 279, 576, 301), fill="#ded0b0")
img.save(OUT / "music.webp", quality=86)
