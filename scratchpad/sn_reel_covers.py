"""NO title lockup and NO footer pill (owner, 2026-12-17): photo runs nearly full height and fades into the gift pile.
18 reel covers (1080x1920) in the STARRY NIGHT design language (brain/STARRY_NIGHT.md section 0).
Built from engine/sn_poster.py and the owner's kit as it is: stars overlay, lights garland, the 'starry / Night 3.0'
lockup with tree + snowman, the gift pile bleeding off the bottom, the footer strip, and the difference-blend noise layer on top.
Only the photo layer is new: a full-width photo in the top ~1330px that fades to the black ground, so the title sits on black
(the owner's poster is black-ground; a title on a busy photo is unreadable). Title at k=.72, inside the 4:5 grid-safe zone y 285..1635.
Photos: seven frames from the Starry Night event folder (Drive "Starry nights 23/12/24"), chosen by eye for subject and light variety.
Adaptations: no info lines (a cover carries the title only; facts stay in sn_poster.FACTS). CONSENT: some frames show apparent minors, no record.
Usage: python scratchpad/sn_reel_covers.py <dir of <id>.jpg DSLR frames> <outdir>"""
import asyncio, base64, io, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn

W, H = 1080, 1920
PH = 1760                       # photo band height; fades to black below ~880
K = 0.72; TOP = 1050            # title scale and where its ink box starts
SRC, OUT = sys.argv[1], sys.argv[2]
# (file, focus x%, focus y%) set after looking at the first render
SHOTS = [   # Drive folder "Starry nights 23/12/24" (the event's own DSLR + phone frames), chosen by eye
    (os.path.join(SRC, "1EYEJ9pSYeiBc8_ZipT4kG_pDRjkgq-kv.jpg"), 62, 50),   # DJ in the varsity jacket
    (os.path.join(SRC, "15OW6bf_tfSEfoOjtrM3egyERI1-zrje3.jpg"), 50, 35),   # fairy-light canopy
    (os.path.join(SRC, "1ZmrwXVkj6PnFlnqFEVCrmDGB5NajnzUd.jpg"), 50, 40),   # the tree at dusk
    (os.path.join(SRC, "1aqb7mosfdmmHoCbqbgrE1g5Th9E5P5vJ.jpg"), 50, 22),   # white boa by the tree
    (os.path.join(SRC, "1JdzO52cAlfX4oPolb6Xi-JWZexsepqzZ.jpg"), 50, 40),   # two friends laughing by the tree
    (os.path.join(SRC, "1B1SshDp-_dEGyH8DyOcRm6d50TQ67LJk.jpg"), 50, 50),   # the crowd under the lights
    (os.path.join(SRC, "1PO804KVv6WiIQkh01J7a2TqiOrytg9i5.jpg"), 50, 30),   # hanging stars over the turf
    (os.path.join(SRC, "1IUdPrei-28Lwtov7-fcWubpR7PmyqUZr.jpg"), 50, 35),   # friends gathered at the tree
    (os.path.join(SRC, "1sFClm0d88ltjeeUlLlEbfGIfFN8BnRDn.jpg"), 50, 60),   # two friends under the fairy-light canopy
    (os.path.join(SRC, "1XxAG5JI6x-lYfXdJcvu4YWzBgWcqAPHG.jpg"), 40, 50),   # two DJs in blue light
    (os.path.join(SRC, "1pLfjw3tjg8xTspIziTDmDiDfXIAqmgcn.jpg"), 50, 50),   # people decorating the tree
    (os.path.join(SRC, "1SZfcD1CCYlGIJoYQ2I-n-oNxOYOotwJE.jpg"), 50, 40),   # light canopy in mist
    (os.path.join(SRC, "1Xo6b_IZlyF-6i4HLkpR6vpkacQ12ctKA.jpg"), 50, 45),   # DJ in green light
    (os.path.join(SRC, "1Y2xbiIc4bzaBy-RvCiPpw2FaMmlD9OLs.jpg"), 50, 45),   # DJ in purple light
    (os.path.join(SRC, "1qoTabErRfnVfGyjrIdKRbFhlR5PzFOaD.jpg"), 50, 40),   # two friends by the tree and neon sign
    (os.path.join(SRC, "1JXw-tks4ow0y3Ak9rQFqxCO-wlqZbszR.jpg"), 50, 50),   # a guest photographing by the tree
    (os.path.join(SRC, "1_akLbtjXvz2oMS61nmrp-Z9p0nnV46Cs.jpg"), 50, 55),   # the group by the tree
    (os.path.join(SRC, "1YvyZXS63fYdWg8NXlAOgBY0RVsU58FGx.jpg"), 50, 50),   # the food stall
]
if os.environ.get("FOCUS"):   # "i:x:y,i:x:y" overrides
    for s in os.environ["FOCUS"].split(","):
        i, x, y = s.split(":"); SHOTS[int(i)] = (SHOTS[int(i)][0], float(x), float(y))


LIFT = {"1Xo6b_IZlyF-6i4HLkpR6vpkacQ12ctKA": 0.6}   # photo id -> gamma (<1 lifts shadows), for frames shot very dark


def band(path, fx, fy):
    im = Image.open(path).convert("RGB"); w, h = im.size
    g = LIFT.get(os.path.splitext(os.path.basename(path))[0])
    if g: im = im.point([round(255 * (i / 255) ** g) for i in range(256)] * 3)
    s = max(W / w, PH / h); nw, nh = round(w * s), round(h * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = round((nw - W) * fx / 100); y0 = round((nh - PH) * fy / 100)
    im = im.crop((x0, y0, x0 + W, y0 + PH))
    b = io.BytesIO(); im.save(b, "JPEG", quality=93)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def body(uri):
    fade = "linear-gradient(to bottom,#000 0,#000 78%,transparent 97%)"
    photo = (f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{PH}px;z-index:0;'
             f'-webkit-mask-image:{fade};mask-image:{fade}">'
             f'<img src="{uri}" style="width:100%;height:100%;filter:brightness(.82) contrast(1.05)"></div>'
             # a soft black top so the garland reads on any photo
             f'<div style="position:absolute;left:0;top:0;width:{W}px;height:260px;z-index:2;'
             f'background:linear-gradient(to bottom,rgba(0,0,0,.55),transparent)"></div>')
    return "".join([photo, sn.stars(W, H), sn.lights_top(W), sn.gift_pile(H, W)])


async def main():
    from playwright.async_api import async_playwright
    os.makedirs(os.path.join(OUT, "_html"), exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await br.new_page(device_scale_factor=2)
        await pg.set_viewport_size({"width": W, "height": H})
        ONLY = {int(x) for x in os.environ.get('ONLY', '').split(',') if x}
        for i, (p, fx, fy) in enumerate(SHOTS, 1):
            if ONLY and i not in ONLY: continue
            hp = os.path.join(OUT, "_html", f"sn_cover_{i}.html")
            open(hp, "w", encoding="utf-8").write(sn.page(W, H, body(band(p, fx, fy))))
            await pg.goto("file://" + hp); await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
            png = os.path.join(OUT, "_html", f"sn_cover_{i}.png")
            await pg.screenshot(path=png, clip={"x": 0, "y": 0, "width": W, "height": H})
            Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(OUT, f"sn_cover_{i}.jpg"), quality=95)
            print("saved", i)
        await br.close()
    if ONLY: return
    ims = [Image.open(os.path.join(OUT, f"sn_cover_{i}.jpg")).resize((360, 640)) for i in range(1, len(SHOTS) + 1)]
    sheet = Image.new("RGB", (360 * 4 + 50, 640 * 2 + 30), (30, 30, 30))
    for k, im in enumerate(ims): sheet.paste(im, (10 + (k % 4) * 370, 10 + (k // 4) * 650))
    sheet.save(os.path.join(OUT, "sheet.jpg"), quality=88)

asyncio.run(main())
