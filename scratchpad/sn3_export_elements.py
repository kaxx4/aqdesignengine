"""Export every Starry Night 3.0 element as a TRANSPARENT, auto-cropped PNG, for the owner to assemble
by hand (owner, 2026-11-30: "keep saving them as pngs to an output file, I'll assemble something on my
design and hand you a starting point"). Output: out/starry_night/elements/ (+ _contact_sheet.jpg).
Each element renders alone on a transparent 1080-wide canvas through Playwright (omit_background),
then is cropped to its own pixels plus a margin. Rendered at 2x, so files are print-friendly.
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_export_elements.py [name-prefix ...]"""
import asyncio, os, shutil, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import starrynight as sn
import sn_kit2 as k2
import sn_kit3 as k3
import sn_candy as cd
import sn_globe as sg
import sn_bento as bt
from playwright.async_api import async_playwright

OUT = os.path.join(ROOT, "out", "starry_night", "elements")
A = os.path.join(ROOT, "engine", "assets", "starry_night")
C = cd


def job(h=1080):
    p = sn.Poster(77, h=h); p.ground = "transparent"; return p


def make():
    J = {}
    def add(name, h=1080):
        def deco(fn):
            J[name] = (fn, h); return fn
        return deco
    add("ribbon_full")(lambda p: cd.gift_ribbon(p, 40, 50, 1.0))
    add("ribbon_bow_only")(lambda p: cd.gift_ribbon(p, -150, 100, 1.2, straps=False))
    for i, (cols, st) in enumerate([((C.CANDY_RED, C.CANDY_GREEN), C.CANDY_GREEN), ((C.CANDY_PINK, C.CANDY_RED), C.CANDY_RED),
                                    ((C.CANDY_GREEN, C.CANDY_PINK), C.CANDY_PINK)]):
        add(f"peppermint_{i+1}")(lambda p, cols=cols, st=st, i=i: cd.peppermint(p, 540, 540, 420, cols, st, rot=i * 9, seed=i))
    add("candy_cane_red_pink")(lambda p: cd.cane(p, 340, 80, 900))
    add("candy_cane_red_green")(lambda p: cd.cane(p, 340, 80, 900, a=C.CANDY_RED, b=C.CANDY_GREEN, seed=1))
    for i, col in enumerate((C.CANDY_PINK, C.CANDY_GREEN, C.CANDY_RED)):
        add(f"ticket_{i+1}")(lambda p, col=col, i=i: cd.ticket(p, 120, 360, 840, 330, col, seed=i))
    for i, col in enumerate((C.CANDY_RED, C.CANDY_LIME, C.CANDY_PINK, C.CANDY_WHITE, C.CANDY_GREEN)):
        add(f"fairy_light_{i+1}")(lambda p, col=col, i=i: cd.fuzzy(p, 540, 540, 300, col, seed=i))
    add("light_strand", 600)(lambda p: cd.strand(p, [(60, 300), (190, 180), (330, 320), (470, 420), (610, 300), (750, 170), (890, 300), (1000, 400), (1020, 330)], r=60))
    for i, col in enumerate((k3.TOMATO, k3.COBALT, k3.PINE, k3.BLUSH)):
        add(f"bauble_{i+1}")(lambda p, col=col, i=i: k3.spray_ball(p, 240, 300, 600, col, seed=i))
    add("star_gold")(lambda p: k2.facet_star(p, 540, 540, 250, sn.GOLD))
    add("star_pink")(lambda p: k2.facet_star(p, 540, 540, 250, sn.PINK, rot=8))
    add("snow_globe")(lambda p: k3.snow_globe(p, 540, 430, 330))
    add("snow_globe_candy", 1350)(lambda p: sg.snow_globe(p, 60, 60, 2.6))
    add("holo_star")(lambda p: k3.holo_star(p, 540, 520, 380))
    add("holo_gem")(lambda p: k3.gem(p, 540, 520, 700))
    add("wordmark_bold_red")(lambda p: k2.wordmark(p, 50, 980, 120, tilt=-3))
    add("wordmark_bold_green", 1080)(lambda p: k2.wordmark(p, 50, 980, 120, stripe=sn.GREEN, depth="#0B3A24", tilt=-3))
    add("pixel_tree", 1350)(lambda p: k3.pixel_tree(p, 540, 160, 900, 1080, block=24, seed=7, gems=16))
    # the bento set (owner reference, 2026-11-30), in the reference's own palette
    add("bento_holly")(lambda p: bt.holly(p, 60, 80, 2.4))
    add("bento_starburst")(lambda p: bt.starburst(p, 40, 60, 2.4))
    add("bento_ornament")(lambda p: bt.ornament(p, 60, 40, 2.4))
    add("bento_snowman", 1350)(lambda p: bt.snowman(p, 60, 80, 2.6))
    add("bento_candy_cane", 1350)(lambda p: bt.candy_cane(p, 40, 120, 2.6))
    for v in (1, 2, 3):
        add(f"bento_gift_{v}")(lambda p, v=v: bt.gift(p, 60, 0, 2.4, variant=v))
    add("bento_bulb_lights")(lambda p: bt.bulb_lights(p, 20, 60, 2.0))
    add("bento_tree", 1350)(lambda p: bt.small_tree(p, 80, 40, 2.6))
    add("bento_santa", 1350)(lambda p: bt.santa(p, 40, 60, 2.0))
    add("bento_santa_rays", 1350)(lambda p: bt.santa(p, 40, 60, 2.0, rays=True))
    return J


def crop(path, pad=24):
    im = Image.open(path).convert("RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()
    if bb:
        x0, y0, x1, y1 = bb
        im = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))
    im.save(path)


async def main(want):
    os.makedirs(OUT, exist_ok=True)
    jobs = {k: v for k, v in make().items() if not want or any(k.startswith(w) for w in want)}
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(device_scale_factor=2)
        for name, (fn, h) in jobs.items():
            p = job(h); fn(p)
            html = p.html().replace("<body>", '<body style="margin:0;background:transparent">')
            await pg.set_viewport_size({"width": sn.W, "height": h})
            await pg.set_content(html); await pg.wait_for_timeout(250)
            out = os.path.join(OUT, name + ".png")
            await pg.screenshot(path=out, omit_background=True, clip={"x": 0, "y": 0, "width": sn.W, "height": h})
            crop(out); print("saved", name)
        await b.close()
    # the snowflakes and the pattern tiles already exist as PNGs: copy them in so one folder has everything
    for f in sorted(os.listdir(os.path.join(A, "flakes"))):
        shutil.copy(os.path.join(A, "flakes", f), os.path.join(OUT, "snowflake_" + f.split("_")[1]))
    for f in sorted(os.listdir(os.path.join(A, "patterns"))):
        shutil.copy(os.path.join(A, "patterns", f), os.path.join(OUT, "pattern_" + f))
    # contact sheet on the night ground so white and pale pieces show
    files = sorted(f for f in os.listdir(OUT) if f.endswith(".png"))
    cell, cols = 300, 6; rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cell, rows * cell), (11, 20, 16, 255))
    for i, f in enumerate(files):
        im = Image.open(os.path.join(OUT, f)).convert("RGBA"); im.thumbnail((cell - 30, cell - 30))
        sheet.alpha_composite(im, ((i % cols) * cell + (cell - im.width) // 2, (i // cols) * cell + (cell - im.height) // 2))
    sheet.convert("RGB").save(os.path.join(OUT, "_contact_sheet.jpg"), quality=88)
    print(len(files), "pngs in", OUT)

asyncio.run(main(sys.argv[1:]))
