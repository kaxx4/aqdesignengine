"""Companion art piece for the Shikshaq organic run (2026-12-20): 'Contiguous Hours'.
An evening, 16:00 to 23:00, drawn in five-minute cells that touch with no gap: 25 on, 5 off.
Philosophy: out/companion/shikshaq_organic_2026-12-20/philosophy.md. Renders a PNG and a PDF beside it."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out/companion/shikshaq_organic_2026-12-20")
FONTS = "/root/.claude/skills/synced/056ee5de-992b-41c8-83c6-47cd52369fd4_bb66b91d-95ef-42e6-a822-045af1f865d9/canvas-design/canvas-fonts"
S = 2                                    # supersample
W, H = 1600 * S, 2000 * S
BONE, CARD, REST, INK, MUTED = "#F9F5F1", "#F1EBE3", "#E9E1D6", "#1F1F1F", "#8A8178"
ORANGE, INDIGO = "#FF8000", "#4353FF"


def font(name, px):
    return ImageFont.truetype(os.path.join(FONTS, name), px * S)


mono, mono_s = font("GeistMono-Regular.ttf", 15), font("GeistMono-Regular.ttf", 12)
title = font("Jura-Light.ttf", 30)
serif = font("CrimsonPro-Italic.ttf", 30)

img = Image.new("RGB", (W, H), BONE)
d = ImageDraw.Draw(img)

# the grid: 8 hours x 12 five-minute cells, cells touch, no gap
M_L, M_T = 230 * S, 330 * S
COLS, ROWS = 12, 8
CW = (W - M_L - 150 * S) // COLS
CH = CW + 28 * S
R = CW // 2 - 4 * S
# per hour: what the study blocks were (None = no study that hour)
HOURS = [ORANGE, ORANGE, None, INDIGO, INDIGO, "mix", CARD, None]
PATTERN = [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0]        # 25 on, 5 off, twice an hour

gx0, gy0 = M_L, M_T
# the field behind the grid: the rest tone, one slab, so breaks read as ground
d.rounded_rectangle([gx0, gy0, gx0 + COLS * CW, gy0 + ROWS * CH], radius=R, fill=CARD)

def darker(hexc, f=0.9):
    h = hexc.lstrip("#"); return tuple(int(int(h[i:i + 2], 16) * f) for i in (0, 2, 4))

# slabs: same-colour rows fuse into ONE shape per half-hour; only its outer corners are rounded
RAD = 30 * S
SLABS = [(0, 0, 1, ORANGE), (1, 0, 1, ORANGE), (0, 3, 5, INDIGO), (1, 3, 4, INDIGO), (1, 5, 5, ORANGE),
         (0, 6, 6, REST), (1, 6, 6, REST)]          # (half, first row, last row, fill)
for half, r0, r1, fill in SLABS:
    x0 = gx0 + half * 6 * CW
    x1 = x0 + 5 * CW
    y0, y1 = gy0 + r0 * CH, gy0 + (r1 + 1) * CH
    d.rounded_rectangle([x0, y0, x1, y1], radius=RAD, fill=fill)
    # the pulse: a hairline at every five-minute cell, a breath darker than the slab
    for k in range(1, 5):
        d.line([(x0 + k * CW, y0 + RAD), (x0 + k * CW, y1 - RAD)], fill=darker(fill), width=S)
    for r in range(r0 + 1, r1 + 1):
        d.line([(x0 + RAD, gy0 + r * CH), (x1 - RAD, gy0 + r * CH)], fill=darker(fill), width=S)

# the one marker stroke: laid once, across 21:00, slightly off true
mk = Image.new("RGBA", (W, H), (0, 0, 0, 0))
md = ImageDraw.Draw(mk)
my = gy0 + 2 * CH + CH // 2
md.polygon([(gx0 + 18 * S, my - 30 * S), (gx0 + 7 * CW, my - 37 * S),
            (gx0 + 7 * CW + 6 * S, my + 27 * S), (gx0 + 22 * S, my + 33 * S)], fill=(255, 214, 10, 150))
img = Image.alpha_composite(img.convert("RGBA"), mk).convert("RGB")
d = ImageDraw.Draw(img)

# hour labels, left; minute ticks, top
for r in range(ROWS + 1):
    y = gy0 + r * CH
    d.line([(gx0 - 46 * S, y), (gx0 - 26 * S, y)], fill=MUTED, width=S)
    if r < ROWS:
        d.text((gx0 - 140 * S, y + CH // 2), f"{16 + r:02d}:00", font=mono, fill=INK if HOURS[r] else MUTED, anchor="lm")
for c in range(COLS + 1):
    x = gx0 + c * CW
    d.line([(x, gy0 - 46 * S), (x, gy0 - (34 if c % 6 else 22) * S)], fill=MUTED, width=S)
    if c % 3 == 0 and c < COLS:
        d.text((x, gy0 - 62 * S), f"{c * 5:02d}", font=mono_s, fill=MUTED, anchor="ms")

# title and index, top
d.text((M_L - 140 * S, 120 * S), "C O N T I G U O U S   H O U R S", font=title, fill=INK, anchor="ls")
d.text((W - 150 * S, 120 * S), "STUDY NO. 01", font=mono_s, fill=MUTED, anchor="rs")
d.line([(M_L - 140 * S, 150 * S), (W - 150 * S, 150 * S)], fill=INK, width=S)

# below: legend, ruler as scale bar, compass point, caption
by = gy0 + ROWS * CH + 170 * S
lx = M_L - 140 * S
for i, (col, lab) in enumerate(((ORANGE, "taught"), (INDIGO, "practised"), (REST, "rested"))):
    x = lx + i * 230 * S
    d.rounded_rectangle([x, by, x + 44 * S, by + 44 * S], radius=22 * S, fill=col)
    d.text((x + 62 * S, by + 22 * S), lab, font=mono, fill=INK, anchor="lm")

ry = by + 150 * S
rx0, rx1 = lx, lx + 6 * CW
d.line([(rx0, ry), (rx1, ry)], fill=INK, width=S)
for k in range(31):
    x = rx0 + k * (rx1 - rx0) // 30
    h = 18 if k % 5 == 0 else 9
    d.line([(x, ry), (x, ry - h * S)], fill=INK, width=S)
d.text((rx0, ry + 30 * S), "0", font=mono_s, fill=MUTED, anchor="lm")
d.text((rx1, ry + 30 * S), "30 MIN", font=mono_s, fill=MUTED, anchor="rm")

cx, cy = W - 150 * S - 22 * S, ry - 9 * S
d.ellipse([cx - 22 * S, cy - 22 * S, cx + 22 * S, cy + 22 * S], outline=INK, width=S)
d.ellipse([cx - 3 * S, cy - 3 * S, cx + 3 * S, cy + 3 * S], fill=INK)

d.line([(M_L - 140 * S, H - 190 * S), (W - 150 * S, H - 190 * S)], fill=INK, width=S)
d.text((M_L - 140 * S, H - 130 * S), "one chapter, then the next.", font=serif, fill=INK, anchor="ls")
d.text((W - 150 * S, H - 132 * S), "FIG. 1  AN EVENING IN FIVE MINUTE CELLS", font=mono_s, fill=MUTED, anchor="rs")

final = img.resize((W // S, H // S), Image.LANCZOS)
final.save(os.path.join(OUT, "contiguous_hours.png"))
final.save(os.path.join(OUT, "contiguous_hours.pdf"), resolution=150)
print("wrote", OUT)
