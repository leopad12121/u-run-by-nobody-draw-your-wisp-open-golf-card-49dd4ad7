"""Typeset the Wisp Open golf card over the AI-painted scene.

The image model painted the night links and the wisp golfer
with a blank cream signboard; every letter and numeral is
typeset here so the name, holes and byte counts stay crisp
and readable at a glance, as the judge brief demands.
"""

from PIL import Image, ImageDraw, ImageFont

SRC = "media-generation-square-editorial-illustration-0-10bfe313-7da7-4767-8f8e-bfcc6656540e.webp"
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (24, 52, 38)
RED = (196, 44, 36)
FAINT = (96, 116, 100)

# Hole number -> program size in bytes (bytes are the strokes).
HOLES = [
    (1, 97), (2, 168), (3, 152), (4, 161), (5, 238),
    (6, 214), (7, 312), (8, 181), (9, 402), (10, 341),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def main():
    img = Image.open(SRC).convert("RGB").resize((1024, 1024))
    d = ImageDraw.Draw(img)

    # Signboard interior, measured from the painted scene.
    left, right = 104, 920
    title_y = 632

    d.text((left, title_y + 6), "THE WISP OPEN",
           font=font(SANS, 28), fill=RED)
    name = "leopad-gao"
    nf = font(SERIF, 46)
    nw = d.textlength(name, font=nf)
    d.text((right - nw, title_y - 8), name, font=nf, fill=INK)
    d.line([(left, title_y + 48), (right, title_y + 48)],
           fill=INK, width=3)

    # Two columns of five holes: number, dotted leader, bytes.
    # Row pitch is tight: the painted board is only ~300px tall,
    # and the total band must land inside it, not below it.
    col_x = [left, 548]
    row_y = title_y + 56
    row_h = 32
    for i, (hole, size) in enumerate(HOLES):
        x = col_x[i // 5]
        y = row_y + (i % 5) * row_h
        d.text((x, y), f"Hole {hole}", font=font(SANS_R, 27),
               fill=INK)
        label = f"{size} B"
        lf = font(SANS, 31)
        lw = d.textlength(label, font=lf)
        end = x + 330
        d.text((end - lw, y - 3), label, font=lf, fill=INK)
        dots_y = y + 27
        dot_x = x + 140
        while dot_x < end - lw - 14:
            d.ellipse([dot_x, dots_y, dot_x + 4, dots_y + 4],
                      fill=FAINT)
            dot_x += 14

    total = sum(size for _, size in HOLES)
    foot_y = row_y + 5 * row_h + 2
    d.line([(left, foot_y), (right, foot_y)], fill=INK, width=3)
    d.text((left, foot_y + 8), "10 holes solved · bytes are strokes",
           font=font(SANS_R, 24), fill=FAINT)
    tot = f"TOTAL  {total:,} bytes"
    tf = font(SANS, 32)
    tw = d.textlength(tot, font=tf)
    d.text((right - tw, foot_y + 5), tot, font=tf, fill=RED)

    # Quantize to stay comfortably inside the 1 MiB gate; the
    # painted scene is mostly flat colour and loses nothing.
    img = img.quantize(colors=256, method=Image.MEDIANCUT)
    img.save(OUT, optimize=True)
    print(OUT, img.size, total)


if __name__ == "__main__":
    main()
