"""Seamless CANDY pattern tile for Starry Night 3.0 (owner, 2026-11-30: "make a repeatable pattern with
elements like these": peppermint swirls with a star centre, candy canes, ticket stubs, fuzzy sprayed
fairy lights on a thin wire, snow speckle, on near-black).

How it stays seamless: the tile is 1080 square. Every mark whose reach crosses an edge is drawn AGAIN one
tile-width away on the other side (and diagonally at corners); the page clips each copy, so the halves
meet across the join. The wire is a periodic wave (its period IS the tile width), so it leaves the right
edge at exactly the height it enters the left.
Exports: engine/assets/starry_night/patterns/tile_candy.png (on ground) + tile_candy_marks.png (transparent),
copies into out/starry_night/elements/, and checks in out/starry_night/pattern/ (3x3 repeat, a 4:5 fill).
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_candy_tile.py"""
import asyncio, math, os, random, shutil, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import starrynight as sn
import sn_candy as cd
import sn_flakes as fl
from playwright.async_api import async_playwright

T = 1080
GROUND = "#0C0F0E"                      # near-black, a hair of green so it sits with the night palette
PT = os.path.join(ROOT, "engine", "assets", "starry_night", "patterns")
CHK = os.path.join(ROOT, "out", "starry_night", "pattern")
EL = os.path.join(ROOT, "out", "starry_night", "elements")


def copies(cx, cy, reach):
    """Every offset at which this mark must also be drawn so it wraps across the tile edges."""
    xs = [0] + ([T] if cx - reach < 0 else []) + ([-T] if cx + reach > T else [])
    ys = [0] + ([T] if cy - reach < 0 else []) + ([-T] if cy + reach > T else [])
    return [(dx, dy) for dx in xs for dy in ys]


# hand-composed layout on a 4x4 rhythm, nudged off-grid so it never reads as a grid.
# (kind, centre x, centre y, size, rotation, variant)
LAYOUT = [
    ("mint", 150, 150, 118, 0, 0), ("cane", 420, 120, 250, 24, 0), ("ticket", 700, 205, 250, -14, 0), ("mint", 960, 90, 92, 30, 2),
    ("flake", 300, 330, 46, 10, 1), ("cane", 930, 400, 230, -32, 1), ("mint", 560, 470, 104, 15, 1), ("flake", 780, 560, 40, 0, 4),
    ("ticket", 170, 560, 230, 18, 1), ("flake", 450, 640, 34, 20, 2), ("mint", 330, 800, 110, 45, 2), ("cane", 640, 790, 240, 14, 0),
    ("ticket", 890, 930, 240, 8, 2), ("flake", 90, 920, 44, 30, 6), ("flake", 520, 1010, 30, 0, 3), ("mint", 70, 730, 80, 10, 0),
]
MINTS = [((cd.CANDY_RED, cd.CANDY_GREEN), cd.CANDY_GREEN), ((cd.CANDY_PINK, cd.CANDY_RED), cd.CANDY_RED),
         ((cd.CANDY_GREEN, cd.CANDY_PINK), cd.CANDY_PINK)]
TICKETS = [cd.CANDY_PINK, cd.CANDY_GREEN, cd.CANDY_RED]


def build(transparent=False):
    p = sn.Poster(91, h=T)
    if transparent:
        p.ground = "transparent"
    else:
        p.base(GROUND, "none", fade=None)
    r = random.Random(4)
    # 1. snow speckle (behind everything), wrapped
    specks = ""
    for _ in range(260):
        x, y, s, o = r.uniform(0, T), r.uniform(0, T), r.uniform(.8, 2.6), r.uniform(.3, .9)
        for dx, dy in copies(x, y, s + 1):
            specks += f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="{s:.1f}" fill="#fff" opacity="{o:.2f}"/>'
    p.svg(0, 0, T, T, specks, z=2, tag="decor")
    # 2. two fairy-light wires, each a periodic wave so the ends meet across the left/right join
    for base_y, amp, phase, seed in ((300, 70, 0.0, 10), (700, 60, 2.1, 30)):
        n = 8                                         # 8 steps per period (even, so the Q pairs line up)
        pts = [(-T / n + i * T / n, base_y + amp * math.sin(phase + 2 * math.pi * (i - 1) / n)) for i in range(n + 3)]
        cd.strand(p, pts, r=40, z=5, seed=seed)
    # 3. the candy marks, wrapped
    flakes = ""
    for kind, x, y, s, rot, v in LAYOUT:
        if kind == "flake":
            for dx, dy in copies(x, y, s * 1.1):
                flakes += fl.flake_svg(x + dx, y + dy, s, design=[1, 2, 3, 4, 5, 6][v - 1], rot=rot, glow=False)
            continue
        reach = {"mint": s * 1.08, "cane": s * 0.62, "ticket": s * 0.6}[kind]
        for dx, dy in copies(x, y, reach):
            if kind == "mint":
                cols, st = MINTS[v]
                cd.peppermint(p, x + dx, y + dy, s, cols, st, rot=rot, seed=v, z=8)
            elif kind == "cane":
                a, b = (cd.CANDY_RED, cd.CANDY_PINK) if v == 0 else (cd.CANDY_RED, cd.CANDY_GREEN)
                cd.cane(p, x + dx - s * 0.2, y + dy - s * 0.5, s, a=a, b=b, rot=rot, seed=v, z=8)
            else:
                w, h = s, s * 0.39
                cd.ticket(p, x + dx - w / 2, y + dy - h / 2, w, h, TICKETS[v], rot=rot, seed=v, z=8)
    p.svg(0, 0, T, T, f'<defs>{fl.FLAKE_DEFS}</defs>{flakes}', z=7, tag="decor")
    return p


async def shot(pg, p, out, transparent):
    html = p.html().replace("<body>", '<body style="margin:0;background:transparent">')
    await pg.set_viewport_size({"width": T, "height": T})
    await pg.set_content(html); await pg.wait_for_timeout(300)
    await pg.screenshot(path=out, omit_background=transparent, clip={"x": 0, "y": 0, "width": T, "height": T})


async def main():
    for d in (PT, CHK, EL): os.makedirs(d, exist_ok=True)
    a, b = os.path.join(PT, "tile_candy.png"), os.path.join(PT, "tile_candy_marks.png")
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page()
        await shot(pg, build(False), a, False)
        await shot(pg, build(True), b, True)
        await br.close()
    shutil.copy(a, os.path.join(EL, "pattern_tile_candy.png")); shutil.copy(b, os.path.join(EL, "pattern_tile_candy_marks.png"))
    t = Image.open(a).convert("RGB")
    rep = Image.new("RGB", (3 * T, 3 * T))
    for i in range(3):
        for j in range(3): rep.paste(t, (i * T, j * T))
    rep.resize((1200, 1200), Image.LANCZOS).save(os.path.join(CHK, "candy_3x3.jpg"), quality=88)
    # seam close-up: the 4-tile corner join at full size
    rep.crop((T - 300, T - 300, T + 300, T + 300)).save(os.path.join(CHK, "candy_seam.jpg"), quality=90)
    # a 4:5 poster filled at a smaller scale (tile at 540) so it reads as a pattern
    small = t.resize((540, 540), Image.LANCZOS); fill = Image.new("RGB", (1080, 1350))
    for i in range(2):
        for j in range(3): fill.paste(small, (i * 540, j * 540))
    fill.save(os.path.join(CHK, "candy_fill_4x5.jpg"), quality=88)
    print("ok")

asyncio.run(main())
