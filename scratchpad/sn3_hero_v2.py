"""STARRY NIGHT 3.0 announcement, v2: poster "a" redone from zero on kit v2 (engine/sn_kit2.py).
Owner (2026-11-30): a's direction but more happening and better made; keep the crystal tree; d's
soft blurry objects; our own winter elements; a deeper background like last year's 2.0 (deep green,
big spotlight glows, snow) plus d's starfield; a bolder, sexier wordmark.
Layers: BASE (deep green gradient + spotlights + starfield + bokeh + clearing) -> ELEMENTS (prism
tree, faceted stars and flakes, airbrush orbs hung and blurred near) -> LOCKUP (sn_kit2.wordmark)
-> INFO (date line top, CTA + credit pills bottom) -> FINISH.
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_hero_v2.py"""
import asyncio, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import starrynight as sn
import sn_winter as wi
import sn_kit2 as k2
from starrynight import W, H, RED, PINK, GREEN, GOLD, ICE, WHITE
F = sn.FACTS
OUT = os.path.join(ROOT, "out", "starry_night", "v2"); SAMPLES = os.path.join(ROOT, "sample_outputs", "starry_night")


def build():
    p = sn.Poster(21)
    # BASE
    wi.deep_base(p, motif_op=0.0, clear=(540, 470, 520, 360))
    p.add(f'<div data-tag="pattern" style="position:absolute;inset:0;z-index:2;opacity:.8;'
          f'-webkit-mask-image:radial-gradient(55% 40% at 50% 36%,transparent 35%,#000 80%);mask-image:radial-gradient(55% 40% at 50% 36%,transparent 35%,#000 80%)">'
          f'{p._pat_starfield(n=60)}</div>')
    k2.bokeh(p, n=34, seed=9)
    # ELEMENTS: the crystal tree rises from the bottom, a cut-gem star crowns it
    sn.prism_tree(p, apex=(540, 860), base_w=1100, rows=5, z=6)
    k2.facet_star(p, 540, 840, 64, GOLD, z=9)
    # hung orbs, cropped by the top edge, at three depths
    k2.hang_orb(p, 40, 40, 170, RED, z=8)
    k2.hang_orb(p, 860, 10, 200, GREEN, z=8)
    k2.hang_orb(p, 250, -60, 120, GOLD, z=7)
    k2.hang_orb(p, 700, -40, 110, PINK, z=7)
    # faceted stars and flakes in the margins, varied sizes
    k2.facet_star(p, 1000, 800, 44, PINK, rot=12, z=9)
    k2.facet_star(p, 90, 640, 38, GOLD, rot=-14, z=9)
    k2.facet_flake(p, 150, 900, 70, ICE, rot=8, z=9)
    k2.facet_flake(p, 940, 920, 56, ICE, rot=-6, z=9)
    # near objects: big and out of focus at the bottom corners
    k2.orb(p, -120, 1060, 360, RED, cap=False, blur=6, z=12)
    k2.orb(p, 860, 1120, 330, GOLD, cap=False, blur=7, z=12)
    k2.facet_star(p, 1010, 1010, 90, PINK, rot=20, z=12, blur=4)
    # LOCKUP
    box = k2.wordmark(p, 70, 940, 190, tilt=-3)
    # INFO
    p.add('<div data-tag="infopanel" style="position:absolute;left:230px;top:1105px;width:620px;height:205px;border-radius:34px;'
          'background:rgba(4,9,6,.9);border:2px solid rgba(255,226,122,.45);z-index:21"></div>')
    p.date(230, 1125, 620, 46, color=GOLD, z=22)
    p.text("cta", f"{F['edition']} · {F['cta']}", 230, 1190, 620, 20, align="center", weight=400, ls=0.08)
    p.credit(1250, size=17, x=230, w=620)
    p.finish(film=0.08, vignette=0.5)
    return p


async def main():
    os.makedirs(OUT, exist_ok=True)
    p = build()
    async with sn.B.session():
        await p.render(os.path.join(OUT, "announce_v2.png"))
    Image.open(os.path.join(OUT, "announce_v2.png")).convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(SAMPLES, "v2_announce.jpg"), quality=90)

asyncio.run(main())
