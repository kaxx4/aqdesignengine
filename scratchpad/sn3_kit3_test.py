"""Kit v3 checks: (1) the spray bauble pile against inspo_6 on its own dusty-blue ground,
(2) the pixel hero tree on the deep night ground with the bold wordmark.
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_kit3_test.py"""
import asyncio, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import starrynight as sn
import sn_winter as wi
import sn_kit2 as k2
import sn_kit3 as k3
from starrynight import W, H, GOLD
OUT = os.path.join(ROOT, "out", "starry_night", "v3")


def pile():
    p = sn.Poster(31); p.base(k3.GROUND6, "none", fade=None)
    k3.spray_pile(p, (0, 30, 1080, 1300), seed=3, dmin=330, dmax=390)
    return p


def hero():
    p = sn.Poster(32)
    wi.deep_base(p, motif_op=0.0, clear=(540, 330, 520, 300))
    k2.bokeh(p, n=30, seed=5)
    k2.wordmark(p, 110, 860, 60, tilt=-3)
    k3.pixel_tree(p, 470, 660, 820, 680, block=22, seed=7, gems=14)
    k3.spray_ball(p, 40, 1170, 210, k3.TOMATO, z=20, seed=1, rot=-8)
    k3.snow_globe(p, 900, 1120, 135, z=22, seed=4)
    k3.spray_ball(p, 210, 1240, 150, k3.BLUSH, z=21, seed=3)
    p.finish(film=0.07, vignette=0.4)
    return p


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with sn.B.session():
        for name, fn in (("pile", pile), ("hero", hero)):
            png = os.path.join(OUT, name + ".png")
            await fn().render(png)
            Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(OUT, name + ".jpg"), quality=90)

asyncio.run(main())
