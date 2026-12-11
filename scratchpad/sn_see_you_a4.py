"""STARRY NIGHT A4 poster: Nandu Jee in a Santa cap, Nandu Jee cutout peeping over the WhatsApp QR card, "spotted: starry night 3.0" + tagline + WhatsApp group QR (user, 2026-12-10; first draft said "SEE YOU THERE!").
Starry Night language (brain/STARRY_NIGHT.md s0): kit stars, lights, title, gift pile, footer strip, difference-noise layer on top.
Mechanism: Nandu Jee, cut out with rembg (pip install rembg onnxruntime; u2net downloads on first run), peeps over the top edge of the QR card; card and peeker tilt together. A4 = 1080x1527 css px, rendered 2.2963x = 2480x3507.
Adaptations: the cap is drawn (kit/santa_cap.png, flat + sn_rough edges) because the owner has no cap export; photo is user-supplied, consent unconfirmed.
Run: CHR=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python scratchpad/sn_see_you_a4.py"""
import asyncio, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn
from PIL import Image
SRC = os.path.join(ROOT, "engine", "assets", "img", "events", "nandu-jee", "01_nandu-jee-googly-eyes.jpg")
OUT = os.path.join(ROOT, "out", "starry_night", "a4"); os.makedirs(OUT, exist_ok=True)
# --- the cutout: rembg (u2net) lifts Nandu off the shelves; cached in out/ (gitignored; the source photo's consent is unconfirmed) ---
CUT = os.path.join(OUT, "nandu_cut.png")
if not os.path.exists(CUT):
    from rembg import remove, new_session
    remove(Image.open(SRC), session=new_session("u2net")).save(CUT)
import numpy as np
CROP = (125, 168, 340, 345)                          # head, hands and elbows; everything below the chin goes behind the QR card
cut = np.array(Image.open(CUT).convert("RGBA"))
yy, xx = np.mgrid[0:cut.shape[0], 0:cut.shape[1]]
junk = (yy > 308) & ((xx < 205) | (xx > 268)) & (cut[..., :3].sum(-1) < 150)       # dark shelf scraps the matte left beside the neck
cut[junk, 3] = 0
import cv2
# u2net leaves a soft halo of shelf and fridge round the figure; the white outline below would trace it. Harden the matte, keep the one
# connected figure, eat the fringe, then soften one pixel so the edge is not a staircase.
m = (cut[..., 3] > 140).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
# the matte also punched a hole through the green eyeball: close small enclosed holes (a real gap between arm and body is bigger and stays)
n2, lab2, st2, _ = cv2.connectedComponentsWithStats(1 - m)
for i in range(1, n2):
    x0, y0, w0, h0, a0 = st2[i]
    if a0 < 1400 and x0 > 0 and y0 > 0 and x0 + w0 < m.shape[1] and y0 + h0 < m.shape[0]:
        m[lab2 == i] = 1
m = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=1)
cut[..., :3] = np.array(Image.open(SRC).convert("RGB"))     # rembg blacks the RGB wherever its own alpha was low; the photo's colour is the truth
cut[..., 3] = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8) * 255).astype(np.uint8)
peek = os.path.join(OUT, "nandu_peek.png")
Image.fromarray(cut).crop(CROP).resize(((CROP[2] - CROP[0]) * 3, (CROP[3] - CROP[1]) * 3), Image.LANCZOS).save(peek)

S = 1.6                                              # source px -> css px
PW, PH = (CROP[2] - CROP[0]) * S, (CROP[3] - CROP[1]) * S
CLEAN = len(sys.argv) > 3 and sys.argv[3] == "clean"      # A3 request: no Nandu, no tagline, so the QR takes the room
CARD_CX, CARD_TOP, CARD = (540, 380, 660) if CLEAN else (540, 618, 500)
TUCK = 26                                             # how far Nandu sinks behind the card's top edge
left, top = CARD_CX - PW / 2, CARD_TOP + TUCK - PH
cap_w = 124 * S; cap_h = cap_w * 781 / 1153
bx, by = .389 * cap_w, .84 * cap_h
hx, hy = (234 - CROP[0]) * S, (236 - CROP[1]) * S      # head centre / hairline in the peeker's box
tilt = 3
peeker = (f'<div style="position:absolute;left:{left:.0f}px;top:{top:.0f}px;width:{PW:.0f}px;height:{PH:.0f}px;z-index:13;'
          f'transform-origin:{PW / 2:.0f}px {CARD_TOP + CARD / 2 - top:.0f}px;transform:rotate({tilt}deg)">'
          f'<img src="file:///{peek}" style="position:absolute;left:0;top:0;width:{PW:.0f}px;height:{PH:.0f}px;{sn._outline(3)}">'
          f'<img src="{sn._url("santa_cap.png")}" style="position:absolute;left:{hx - bx:.0f}px;top:{hy - by:.0f}px;width:{cap_w:.0f}px;height:{cap_h:.0f}px;'
          f'transform:rotate(-7deg);transform-origin:{bx:.0f}px {by:.0f}px;z-index:5;{sn._outline(3)}"></div>')

QR = os.path.join(ROOT, "out", "whatsapp_group_qr.png")   # the WhatsApp group link; kept out of engine/ because the repo is public
def qr_card(cx, top, size, pad=10):
    return (f'<div style="position:absolute;left:{cx - size // 2}px;top:{top}px;width:{size}px;height:{size}px;box-sizing:border-box;padding:{pad}px;'
            f'background:#fff;border:6px solid #C9A24B;border-radius:30px;z-index:14;transform:rotate({tilt}deg)">'
            f'<img src="file:///{QR}" style="position:static;width:100%;height:100%;image-rendering:pixelated;display:block"></div>')

W, H = sn.SIZES["a4"]
body = sn._frame(W, H, sn.title(dy=40, k=.3), "" if CLEAN else peeker, qr_card(CARD_CX, CARD_TOP, CARD),
    sn.line("", 1140 if CLEAN else 1207, 880, rich=f'<span style="color:{sn.GOLD}">spotted: starry night 3.0</span>'),
    "" if CLEAN else sn.line("", 1259, 540, rich="<i>YOU KNOW YOU'LL BE THERE. XOXO...</i>"), holly=False, center_lights=False)

PXW, TAG = (int(sys.argv[1]), sys.argv[2]) if len(sys.argv) > 2 else (2480, "a4")   # e.g. `... 3508 a3`: same 1:1.4142 layout, more pixels
async def main():
    from playwright.async_api import async_playwright
    hp = os.path.join(OUT, "see_you_a4.html"); open(hp, "w", encoding="utf-8").write(sn.page(W, H, body))
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"], executable_path=os.environ.get("CHR"))
        pg = await br.new_page(device_scale_factor=PXW / W, viewport={"width": W, "height": H})
        await pg.goto("file:///" + hp); await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT, f"see_you_{TAG}.png"), clip={"x": 0, "y": 0, "width": W, "height": H}); await br.close()
    print("saved", os.path.join(OUT, f"see_you_{TAG}.png"))
asyncio.run(main())
