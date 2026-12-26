"""Contact sheet of the Starry Night 3.0 winter icon set on the deep background (engine/sn_winter.py).
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_icon_sheet.py"""
import asyncio, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import starrynight as sn
import sn_winter as wi

p = sn.Poster(1)
wi.deep_base(p, clear=(540, 675, 10, 10))
for i, k in enumerate(wi.ICON_NAMES):
    x, y = 70 + (i % 4) * 250, 60 + (i // 4) * 320
    wi.icon(p, k, x, y, 180, halo=(i % 2 == 0))
    p.text("l" + k, k + (" · halo" if i % 2 == 0 else ""), x - 20, y + 212, 220, 20, font="m", weight=400, align="center")
wi.icon(p, "crystal", 830, 1020, 260, blur=7, op=.9)
p.text("lblur", "crystal · blur 7", 810, 1290, 300, 20, font="m", weight=400, align="center")


async def main():
    os.makedirs("out/starry_night", exist_ok=True)
    async with sn.B.session():
        await sn.B.render(p.html(), "out/starry_night/icon_sheet.png", sn.W, sn.H)
    Image.open("out/starry_night/icon_sheet.png").convert("RGB").resize((1080, 1350)).save("out/starry_night/icon_sheet.jpg", quality=88)

asyncio.run(main())
