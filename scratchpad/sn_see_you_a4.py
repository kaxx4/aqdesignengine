"""STARRY NIGHT A4 poster: Nandu Jee in a Santa cap, "spotted: starry night 3.0" + tagline + WhatsApp group QR (user, 2026-12-10; first draft said "SEE YOU THERE!").
Starry Night language (brain/STARRY_NIGHT.md s0): kit stars, lights, title, gift pile, footer strip, difference-noise layer on top.
Mechanism reused from the `venue` kind: a perforated stamp holds a real photo, copy on the other side. A4 = 1080x1527 css px, rendered 2.2963x = 2480x3507.
Adaptations: the cap is drawn (kit/santa_cap.png, flat + sn_rough edges) because the owner has no cap export; photo is user-supplied, consent unconfirmed.
Run: CHR=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python scratchpad/sn_see_you_a4.py"""
import asyncio, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn
from PIL import Image
SRC = os.path.join(ROOT, "engine", "assets", "img", "events", "nandu-jee", "01_nandu-jee-googly-eyes.jpg")
OUT = os.path.join(ROOT, "out", "starry_night", "a4"); os.makedirs(OUT, exist_ok=True)
CROP = (50, 110, 430, 598)                         # 380x488 source px, head high with room for the cap
crop = os.path.join(OUT, "nandu_crop.png")
Image.open(SRC).crop(CROP).resize((760, 976), Image.LANCZOS).save(crop)

PAD, IW, IH = 50, 380, 488
f = IW / (CROP[2] - CROP[0])                       # source px -> stamp px
head_cx, band_cy = (234 - CROP[0]) * f, (236 - CROP[1]) * f
cap_w = 150 * IW / 460; cap_h = cap_w * 781 / 1153
bx, by = .389 * cap_w, .84 * cap_h                 # the cap band's centre inside the cap image
cap = (f'<img src="{sn._url("santa_cap.png")}" style="position:absolute;left:{PAD + head_cx - bx:.0f}px;top:{PAD + band_cy - by:.0f}px;'
       f'width:{cap_w}px;height:{cap_h:.0f}px;transform:rotate(-7deg);transform-origin:{bx:.0f}px {by:.0f}px;z-index:5;{sn.GIFT_EDGE}">')

QR = os.path.join(ROOT, "out", "whatsapp_group_qr.png")   # the WhatsApp group link; kept out of engine/ because the repo is public
def qr_card(cx, top, size, pad=10):
    return (f'<div style="position:absolute;left:{cx - size // 2}px;top:{top}px;width:{size}px;height:{size}px;box-sizing:border-box;padding:{pad}px;'
            f'background:#fff;border:6px solid #C9A24B;border-radius:30px;z-index:14;transform:rotate(3deg)">'
            f'<img src="file:///{QR}" style="position:static;width:100%;height:100%;image-rendering:pixelated;display:block"></div>')

W, H = sn.SIZES["a4"]
body = sn._frame(W, H, sn.title(dy=30, k=.38),
    sn.stamp(crop, 295, 850, IW, IH, -4, pad=PAD, overlay=cap),
    sn.line("", 570, 440, rich=f'<span style="color:{sn.GOLD}">spotted:<br>starry night<br>3.0</span>', cx=822),
    sn.line("", 708, 440, rich="<i>YOU KNOW YOU'LL BE THERE. XOXO...</i>", cx=822),
    qr_card(822, 755, 460), holly=False, center_lights=False)

async def main():
    from playwright.async_api import async_playwright
    hp = os.path.join(OUT, "see_you_a4.html"); open(hp, "w", encoding="utf-8").write(sn.page(W, H, body))
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"], executable_path=os.environ.get("CHR"))
        pg = await br.new_page(device_scale_factor=2480 / W, viewport={"width": W, "height": H})
        await pg.goto("file:///" + hp); await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT, "see_you_a4.png"), clip={"x": 0, "y": 0, "width": W, "height": H}); await br.close()
    print("saved", os.path.join(OUT, "see_you_a4.png"))
asyncio.run(main())
