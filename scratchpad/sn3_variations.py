"""STARRY NIGHT 3.0: announcement-poster variations, feed 1080x1350, built on engine/starrynight.py.
(The first round, before the layered module and the fresh-font hero, is sn3_variations_v1.py.)

Every poster is the module's FOUR LAYERS (owner 2026-11-30: "work in layers like DD"):
BASE (ground + pattern) -> ELEMENTS (grainy objects) -> LOCKUP (the hero lettering) -> INFO -> FINISH.
The hero is the fresh-font lettering (`sn.hero`, owner: "modify the logo with fresh fonts just keeping
the vibe ... making it the hero with tons of elements"); `sn.garnish` adds the elements around it.
Inspo map: crystal<-1, lights<-2, pile<-3, bento<-4, hohoho<-5; night, candy and knit are our own.
Copy carries no unconfirmed fact (date TBA). Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_variations.py [names]"""
import asyncio, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
import starrynight as sn
from starrynight import W, H, RED, PINK, GREEN, DEEP, GOLD, CREAM, WHITE, BLACK, NIGHT
OUT = os.path.join(ROOT, "out", "starry_night", "v_hero"); SAMPLES = os.path.join(ROOT, "sample_outputs", "starry_night")
F = sn.FACTS


def info(p, y, color=WHITE, date_color=GOLD):
    p.date(0, y, W, 48, color=date_color)
    p.text("cta", f"{F['edition']} · {F['cta']}", 0, y + 66, W, 22, color, align="center", weight=400, ls=0.08)
    p.credit(H - 76, color=color)


def shade(p, h=150, a=.85):
    p.add(f'<div data-tag="footshade" style="position:absolute;left:0;right:0;bottom:0;height:{h}px;background:linear-gradient(transparent,rgba(5,5,5,{a}) 60%);z-index:17"></div>')


def night():
    p = sn.Poster(11); p.base(NIGHT, "starfield", fade="center")
    box = sn.hero(p, 100, 880, 290)
    sn.garnish(p, box, density=1.0, seed=1)
    for (x, y, d, a, b) in [(-70, 1060, 300, GOLD, RED), (820, 1080, 300, PINK, "#B34BD8")]:
        sn.bauble(p, x, y, d, a, b, cap=False, z=6)
    sn.gift(p, 330, 1150, 240, 190, GREEN, "#0B6B3A", rot=-8, z=7); sn.star(p, 610, 1120, 200, PINK, RED, n=6, rot=10, z=7)
    sn.chalk_loop(p, 540, 1220, 330, 90, -6)
    shade(p); info(p, box[1] + box[3] + 10); p.finish(); return p


def crystal():
    p = sn.Poster(12); p.base(BLACK, "vignette", fade=None)
    sn.prism_tree(p, apex=(540, 720)); sn.asterisk(p, 540, 625, 70)
    sn.hero(p, 50, 600, 80, tilt=0)
    p.text("kicker", F["edition"], 660, 150, 370, 24, align="right", weight=400, ls=0.1)
    p.date(660, 190, 370, 50, align="right")
    p.text("cta", F["cta"], 660, 266, 370, 20, align="right", weight=400, ls=0.08)
    p.text("side", F["cause"], 1010, 560, 300, 24, font="e", weight=400, ls=0.08, extra="transform:rotate(90deg);transform-origin:0 0;", h=28)
    for (x, y, s) in [(700, 420, 40), (900, 360, 30), (120, 600, 46), (330, 660, 28), (860, 600, 36)]:
        sn.sparkle(p, x, y, s)
    shade(p, 150, .8); p.credit(H - 70); p.finish(); return p


def lights():
    p = sn.Poster(13); p.base(BLACK, "none", fade=None)
    sn.wire(p, [(-40, 1200), (160, 1080), (380, 1180), (560, 1290), (760, 1130), (940, 1060), (1120, 1220), (1000, 1400), (760, 1340)])
    for (x, y, d, a, b) in [(-90, 1090, 300, "#FF6A1A", RED), (430, 1150, 240, PINK, "#B34BD8"), (860, 1060, 290, "#3C6BF0", "#0E2470")]:
        sn.bauble(p, x, y, d, a, b, z=5)
    for i, (x, y) in enumerate([(300, 1060), (660, 1060), (990, 1230), (190, 1250), (580, 1260), (40, 1040)]):
        a, b = [(GOLD, "#FF6A1A"), (RED, "#9C0F22"), (GREEN, "#2A62C9"), (PINK, "#B34BD8")][i % 4]
        sn.bulb(p, x, y, 130, a, b, rot=(-1) ** i * 30, z=6)
    box = sn.hero(p, 130, 820, 260)
    sn.garnish(p, box, density=1.2, seed=3, wire_on=True)
    y = box[1] + box[3] + 10
    p.date(0, y, W, 46, color=GOLD)
    p.text("cta", f"{F['edition']} · {F['cta']}", 0, y + 64, W, 22, align="center", weight=400, ls=0.08)
    p.add(f'<div data-tag="creditpill" style="position:absolute;left:300px;top:1268px;width:480px;height:44px;border-radius:22px;background:{BLACK};z-index:21"></div>')
    p.credit(1277, size=18); p.finish(); return p


def pile():
    p = sn.Poster(14); p.base(NIGHT, "starfield", fade="center")
    p.corners(("ngo.aquaterra", "edition 3.0", F["cause"], "&lt; date tba &gt;"))
    sn.hero(p, 150, 780, 130, tilt=-2)
    p.text("cta", F["cta"], 0, 690, W, 24, align="center", weight=400, ls=0.12)
    p.svg(300, 800, 480, 480, f'<circle cx="240" cy="240" r="170" fill="none" stroke="{GREEN}" stroke-width="70" stroke-dasharray="40 14" filter="url(#soft)" opacity=".8"/>', z=4)
    sn.gift(p, 130, 870, 330, 230, GREEN, "#0B6B3A", rot=-12, z=5); sn.gift(p, 640, 790, 260, 300, PINK, RED, rot=14, z=5)
    sn.bauble(p, 180, 980, 320, GOLD, RED, cap=False, z=6); sn.bauble(p, 700, 1000, 210, GOLD, RED, cap=False, z=6)
    sn.star(p, 470, 870, 260, PINK, RED, n=6, z=7, rot=8, inner=0.5); sn.star(p, 70, 760, 170, PINK, RED, rot=-14, z=7)
    sn.chalk_loop(p, 430, 1030, 260, 110, -18); sn.chalk_loop(p, 720, 950, 120, 170, 25, w=3.5)
    p.els.append(("pile", 70, 760, 910, 520)); p.finish(); return p


def candy():
    p = sn.Poster(15); p.base(BLACK, "candy", fade="top")
    box = sn.hero(p, 110, 860, 470, glow="rgba(0,0,0,.95)")
    sn.garnish(p, box, density=0.8, seed=5, hang=False, wire_on=True)
    sn.candy(p, 880, 1000, 300, rot=14, z=9); sn.star(p, 60, 1010, 190, GOLD, "#E08A00", rot=-12, z=9)
    info(p, box[1] + box[3] + 10); p.finish(); return p


def knit():
    p = sn.Poster(16); p.base(BLACK, "knit", fade="center")
    box = sn.hero(p, 110, 860, 360, palette="evergreen", glow="rgba(0,0,0,.95)")
    sn.garnish(p, box, density=0.6, seed=6, hang=True, wire_on=False)
    sn.star(p, 860, 220, 170, GOLD, "#E08A00", rot=12, z=8)
    p.add('<div data-tag="infoband" style="position:absolute;left:180px;top:960px;width:720px;height:200px;border-radius:30px;background:#050505;z-index:19"></div>')
    p.add('<div data-tag="creditpill" style="position:absolute;left:290px;top:1262px;width:500px;height:46px;border-radius:23px;background:#050505;z-index:19"></div>')
    info(p, 990); p.finish(); return p


def hohoho():
    p = sn.Poster(17); p.base(DEEP, "hoho", fade=None, size=280, rows=((50, 40), (500, 300), (50, 560)))
    p.add(f'<div data-tag="band" style="position:absolute;left:-40px;top:800px;width:1160px;height:450px;background:{BLACK};border-top:6px solid {CREAM};'
          f'border-bottom:6px solid {CREAM};transform:rotate(-4deg);z-index:18"></div>')
    sn.hero(p, 70, 560, 850, tilt=-4)
    sn.gift(p, 700, 60, 200, 160, RED, "#B0101F", rot=8, z=8, string=GOLD); sn.bauble(p, 900, 90, 170, RED, "#9C0F22", z=8)
    sn.star(p, 560, 640, 150, GOLD, "#E08A00", rot=-10, z=8); sn.candy(p, 900, 1080, 200, rot=16, z=21)
    p.date(640, 930, 400, 40, align="left", color=GOLD, extra="transform:rotate(-4deg);")
    p.text("kicker", F["edition"], 640, 990, 400, 22, CREAM, weight=400, ls=0.1, extra="transform:rotate(-4deg);")
    p.text("cta", F["cta"], 640, 1024, 400, 20, CREAM, weight=400, ls=0.06, extra="transform:rotate(-4deg);")
    p.credit(H - 66, color=CREAM, size=18); p.finish(vignette=0.3); return p


def bento():
    p = sn.Poster(18); p.base(BLACK, "none", fade=None)
    for (x, y, w, h, c) in [(0, 0, 360, 340, PINK), (360, 0, 720, 340, RED), (720, 340, 360, 620, DEEP),
                            (0, 960, 360, 390, RED), (360, 960, 400, 390, PINK), (760, 960, 320, 390, CREAM)]:
        p.add(f'<div data-tag="tile" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};z-index:1"></div>')
    sn.bauble(p, 70, 70, 230, WHITE, "#7A4BD8", z=6)
    p.svg(560, 20, 300, 300, f'<polygon points="{sn._star_pts(150, 150, 148, 40, 12)}" fill="#C9B8FF" filter="url(#grain)"/>', z=5)
    for (x, y, s) in [(420, 60, 70), (900, 80, 50), (470, 240, 40), (960, 250, 60), (770, 900, 30)]:
        sn.sparkle(p, x, y, s)
    sn.hero(p, 40, 640, 430, tilt=-2)
    p.text("kicker", F["edition"], 60, 900, 600, 22, weight=400, ls=0.1)
    sn.candy(p, 820, 400, 480, rot=8)
    sn.gift(p, 50, 1000, 260, 170, "#C9B8FF", "#8E6BFF", rot=-6); sn.gift(p, 70, 1150, 230, 170, CREAM, "#E9C8B0", rot=5, string=RED)
    for i, (x, y) in enumerate([(380, 1040), (470, 980), (560, 1120), (650, 1030), (420, 1200), (530, 1260), (660, 1220)]):
        a, b = [(RED, "#9C0F22"), (WHITE, "#C9B8FF"), (DEEP, "#0B2A1F")][i % 3]
        sn.bulb(p, x, y, 100, a, b, rot=(-1) ** i * 25)
    ink = "#0A0A0A"
    p.text("date", "&lt; DATE<br>TBA &gt;", 790, 1000, 270, 46, ink, h=110, extra="white-space:normal;")
    p.text("cta", "TICKET SALES<br>OPEN SOON", 790, 1130, 270, 22, ink, weight=400, h=54, extra="white-space:normal;")
    p.text("credit", "BROUGHT TO YOU BY<br>NGO.AQUATERRA", 790, 1250, 270, 16, ink, ls=0.06, h=40, extra="white-space:normal;")
    p.finish(vignette=0); return p


ALL = {"a_night": night, "b_crystal": crystal, "c_lights": lights, "d_pile": pile,
       "e_candy": candy, "f_knit": knit, "g_hohoho": hohoho, "h_bento": bento}


async def main(names):
    os.makedirs(OUT, exist_ok=True); os.makedirs(SAMPLES, exist_ok=True)
    async with sn.B.session():
        for n in names:
            print("\n====", n); p = ALL[n](); png = os.path.join(OUT, n + ".png")
            await p.render(png)
            Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(SAMPLES, "hero_" + n + ".jpg"), quality=88)
    files = [os.path.join(SAMPLES, "hero_" + n + ".jpg") for n in ALL]
    ims = [Image.open(f) for f in files if os.path.exists(f)]
    w, h = 480, 600; sheet = Image.new("RGB", (w * 4 + 50, h * 2 + 30), "#222")
    for i, im in enumerate(ims):
        sheet.paste(im.resize((w, h)), (10 + (i % 4) * (w + 10), 10 + (i // 4) * (h + 10)))
    sheet.save(os.path.join(OUT, "contact.jpg"), quality=85)


if __name__ == "__main__":
    want = sys.argv[1:] or list(ALL)
    asyncio.run(main([n for n in ALL if any(n.startswith(x) for x in want)]))
