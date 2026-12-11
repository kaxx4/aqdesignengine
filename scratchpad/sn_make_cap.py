"""Builds engine/assets/starry_night/kit/santa_cap.png: a flat Santa cap in the kit's palette, edges roughened with
sn_rough so it sits with the owner's gifts. No owner export of a cap exists (santa_dj.png's hat is a photo fused to a face)."""
import asyncio, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
from PIL import Image
import sn_rough
OUT = os.path.join(ROOT, "engine", "assets", "starry_night", "kit", "santa_cap.png")
SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="600" height="520" viewBox="0 0 600 520">
<path d="M70 350 C70 180 210 62 365 78 C480 90 548 170 575 275 C525 300 490 330 478 352 Z" fill="#E2303F"/>
<path d="M300 100 C420 90 520 160 575 275 C525 300 490 330 478 352 C500 250 430 150 300 100Z" fill="#B8222F"/>
<path d="M120 230 C150 150 230 95 330 90" fill="none" stroke="#F06A74" stroke-width="14" stroke-linecap="round"/>
<rect x="30" y="335" width="470" height="120" rx="60" fill="#FFFFFF"/>
<path d="M60 420 Q265 450 470 420 Q440 452 265 456 Q90 452 60 420Z" fill="#DCDCE8"/>
<circle cx="578" cy="292" r="56" fill="#FFFFFF"/>
<path d="M545 300 Q585 345 625 300 Q618 330 585 345 Q552 335 545 300Z" fill="#DCDCE8"/>
</svg>"""
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--no-sandbox"], executable_path=os.environ.get("CHR"))
        pg = await br.new_page(device_scale_factor=2, viewport={"width": 700, "height": 560})
        await pg.set_content(f'<body style="margin:0;background:transparent">{SVG}</body>')
        await pg.screenshot(path="/tmp/cap_raw.png", omit_background=True, clip={"x": 0, "y": 0, "width": 640, "height": 520}); await br.close()
    im = Image.open("/tmp/cap_raw.png").convert("RGBA")
    im = sn_rough.rough(im, seed=3); im = im.crop(im.getbbox()); im.save(OUT); print("saved", OUT, im.size)
asyncio.run(main())
