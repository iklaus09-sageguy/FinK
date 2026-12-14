#!/usr/bin/env python3
"""Gera ícone e tela de abertura do FinK dentro da pasta res do projeto Android."""
import os, sys, glob
from PIL import Image, ImageDraw

TEAL = (15, 123, 108)
DARK = (9, 84, 74)
WHITE = (255, 255, 255)
AMBER = (251, 191, 36)
SS = 4  # supersampling

def mark(draw, S, scale=1.0, cx=0.5, cy=0.5):
    """Desenha o K branco com uma moeda âmbar na ponta do braço."""
    def P(x, y):
        return ((cx + (x - 0.5) * scale) * S, (cy + (y - 0.5) * scale) * S)
    w = 0.095 * scale * S
    segs = [((0.38, 0.27), (0.38, 0.73)), ((0.38, 0.52), (0.66, 0.27)), ((0.38, 0.52), (0.67, 0.73))]
    for a, b in segs:
        pa, pb = P(*a), P(*b)
        draw.line([pa, pb], fill=WHITE, width=int(w))
        for p in (pa, pb):
            draw.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=WHITE)
    c = P(0.70, 0.25)
    r = 0.06 * scale * S
    draw.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=AMBER)

def canvas(size, bg=None):
    S = size * SS
    img = Image.new("RGBA", (S, S), bg if bg else (0, 0, 0, 0))
    return img, ImageDraw.Draw(img), S

def finish(img, size):
    return img.resize((size, size), Image.LANCZOS)

def legacy(size, round_=False):
    img, d, S = canvas(size)
    if round_:
        d.ellipse([0, 0, S, S], fill=TEAL)
    else:
        d.rounded_rectangle([0, 0, S, S], radius=int(S * 0.22), fill=TEAL)
    mark(d, S, scale=1.15)
    return finish(img, size)

def foreground(size):
    img, d, S = canvas(size)
    mark(d, S, scale=1.0)
    return finish(img, size)

def splash(w, h):
    side = max(w, h)
    img = Image.new("RGBA", (side * 1, side * 1), TEAL + (255,))
    d = ImageDraw.Draw(img)
    mark(d, side, scale=0.42)
    return img.crop(((side - w) // 2, (side - h) // 2, (side - w) // 2 + w, (side - h) // 2 + h))

def main(res):
    dens = {"mdpi": (48, 108), "hdpi": (72, 162), "xhdpi": (96, 216), "xxhdpi": (144, 324), "xxxhdpi": (192, 432)}
    for name, (leg, fg) in dens.items():
        d = os.path.join(res, "mipmap-" + name)
        os.makedirs(d, exist_ok=True)
        legacy(leg).save(os.path.join(d, "ic_launcher.png"))
        legacy(leg, True).save(os.path.join(d, "ic_launcher_round.png"))
        foreground(fg).save(os.path.join(d, "ic_launcher_foreground.png"))
    vals = os.path.join(res, "values")
    os.makedirs(vals, exist_ok=True)
    with open(os.path.join(vals, "ic_launcher_background.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0F7B6C</color>\n</resources>\n')
    n = 0
    for p in glob.glob(os.path.join(res, "drawable*", "splash.png")):
        w, h = Image.open(p).size
        splash(w, h).convert("RGB").save(p)
        n += 1
    print("icones gerados; splash substituidas:", n)

if __name__ == "__main__":
    main(sys.argv[1])
