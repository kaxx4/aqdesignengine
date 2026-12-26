"""Exports (engine/sn_flakes.py):
  engine/assets/starry_night/flakes/flake_1..6.png   transparent, 600x600, one crystal snowflake each
  engine/assets/starry_night/patterns/tile_green.png  seamless 600x600 tile on deep green
  engine/assets/starry_night/patterns/tile_marks.png  the same marks on TRANSPARENT, to lay over any ground
plus checks in out/starry_night/pattern/: a flake sheet, the tile repeated 3x3 (seams), and a poster fill.
Uses Playwright directly because transparency needs screenshot(omit_background=True).
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_flakes_and_tile.py"""
import asyncio, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_flakes as fl
from playwright.async_api import async_playwright

A = os.path.join(ROOT, "engine", "assets", "starry_night")
FL, PT, CHK = os.path.join(A, "flakes"), os.path.join(A, "patterns"), os.path.join(ROOT, "out", "starry_night", "pattern")
for d in (FL, PT, CHK): os.makedirs(d, exist_ok=True)


def page(svg, w, h):
    return (f'<!DOCTYPE html><html><head><style>html,body{{margin:0;background:transparent}}</style></head>'
            f'<body><div style="width:{w}px;height:{h}px">{svg}</div></body></html>')


async def shot(pg, svg, w, h, out, transparent=True):
    await pg.set_viewport_size({"width": w, "height": h})
    await pg.set_content(page(svg, w, h))
    await pg.screenshot(path=out, omit_background=transparent, clip={"x": 0, "y": 0, "width": w, "height": h})


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page()
        for d in fl.DESIGNS:
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600"><defs>{fl.FLAKE_DEFS}</defs>'
                   f'{fl.flake_svg(300, 300, 270, design=d)}</svg>')
            await shot(pg, svg, 600, 600, os.path.join(FL, f"flake_{d}.png"))
        await shot(pg, fl.pattern_svg(600, ground="#0B2618"), 600, 600, os.path.join(PT, "tile_green.png"), transparent=False)
        await shot(pg, fl.pattern_svg(600, transparent=True), 600, 600, os.path.join(PT, "tile_marks.png"))
        await b.close()
    # checks
    sheet = Image.new("RGBA", (1800, 1200), (11, 38, 24, 255))
    for i, d in enumerate(fl.DESIGNS):
        im = Image.open(os.path.join(FL, f"flake_{d}.png")); sheet.alpha_composite(im, ((i % 3) * 600, (i // 3) * 600))
    sheet.convert("RGB").resize((900, 600)).save(os.path.join(CHK, "flake_sheet.jpg"), quality=88)
    t = Image.open(os.path.join(PT, "tile_green.png")).convert("RGB")
    rep = Image.new("RGB", (1800, 1800))
    for i in range(3):
        for j in range(3): rep.paste(t, (i * 600, j * 600))
    rep.resize((900, 900)).save(os.path.join(CHK, "tile_3x3.jpg"), quality=88)
    print("ok")

asyncio.run(main())
