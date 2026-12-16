"""Merry Miracles 2026 Day 1 CAROUSEL (5 slides) in the STARRY NIGHT design language (brain/STARRY_NIGHT.md s0).
Kit used as-is (stars, lights, tree, snowman, gift pile, perforated stamps + paperclip, NeutralFace lines, difference-blend noise).
NOT used: the 'starry Night 3.0' lockup (another event; never rebuilt). Title = plain white NeutralFace (candy stripes are reserved for the SN logo).
Footer pill: AQUATERRA mark only (the strip's LIVE mark belongs to the SN event). Volunteers: headcount only, no names/handles/phones."""
import asyncio, os, sys
_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")): _r = os.path.dirname(_r)
os.chdir(_r); sys.path.insert(0, os.path.join(_r, "engine"))
import sn_poster as sp
W, H = sp.SIZES["feed"]; SRC = "/tmp/claude-0/s/759263268896/scratchpad/mm/src/"
CANDY = "background:repeating-linear-gradient(45deg,#E2303F 0 9px,#fff 9px 18px);-webkit-background-clip:text;background-clip:text;color:transparent;"
def word(text, cy, width, stripes=(), bold=True, cx=540):
    # owner rule (2026-12-16): the candy stripe lives ONLY on the Starry Night logo; every other title is plain white
    return sp.line(text, cy, width, bold=bold, cx=cx)
def footer(t="MERRY MIRACLES<br>DAY 1"):
    w, h = 600, 80
    return (f'<div style="position:absolute;left:{(W-w)//2}px;top:{H-h-14}px;width:{w}px;height:{h}px;box-sizing:border-box;display:flex;align-items:center;'
            f'justify-content:space-between;padding:0 36px;border-radius:999px;background:#141414;border:3px solid #C9A24B;z-index:30">'
            f'<div style="font-family:NF;font-weight:700;font-size:23px;line-height:1.14;white-space:nowrap;letter-spacing:{sp.TRACK};color:#E9E9E9">{t}</div>'
            f'<img src="{sp._url("footer_aq.png")}" style="position:static;height:46px;width:auto"></div>')
PAPER = "#F4F0E6"; GLOW = "filter:drop-shadow(0 0 22px rgba(201,162,75,.45)) drop-shadow(5px 8px 0 rgba(0,0,0,.6));"
def _img(n, w, h, focus):
    return f'<img src="file://{SRC}{n:02d}.jpg" style="display:block;width:{w}px;height:{h}px;object-fit:cover;object-position:{focus}">'
def tape(x, y, rot=-4):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:130px;height:38px;background:rgba(236,224,176,.88);transform:rotate({rot}deg);'
            f'box-shadow:0 1px 3px rgba(0,0,0,.35);z-index:2"></div>')
def st(n, cx, cy, iw, ih, rot, focus="50% 50%", clip=None, z=10):
    """A polaroid: cream frame, thick bottom, photo inside, a strip of tape on top."""
    w, h = iw + 40, ih + 110
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px;background:{PAPER};'
            f'transform:rotate({rot}deg);z-index:{z};{GLOW}">'
            f'<div style="position:absolute;left:20px;top:20px">{_img(n, iw, ih, focus)}</div>{tape(w // 2 - 65, -16, -4 if rot < 0 else 4) if clip else ""}</div>')
def strip(photos, cx, cy, fw, fh, rot, z=10, tp=True):
    """A photo-booth strip: cream, frames stacked top to bottom with even gaps, one tape piece."""
    n = len(photos); w = fw + 36; h = n * fh + (n + 1) * 14 + 40
    fr = "".join(f'<div style="position:absolute;left:18px;top:{14 + i * (fh + 14)}px">{_img(pn, fw, fh, pos)}</div>' for i, (pn, pos) in enumerate(photos))
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px;background:{PAPER};'
            f'transform:rotate({rot}deg);z-index:{z};{GLOW}">{fr}{tape(w // 2 - 65, -16, -3) if tp else ""}</div>')
K = 0.2   # the owner's lockup (starry over Night 3.0), exported assets as-is, scaled as one block to sit top centre
def logo(): return sp.title(dx=-18 * K, dy=-41, k=K, deco=False, z=25)
base = lambda: [sp.stars(W, H), sp.lights_top(W, center=False), logo()]

import random
def snow(seed, n=170):
    """Soft snow speckle, behind everything but the stars: deterministic per slide."""
    r = random.Random(seed); d = []
    for _ in range(n):
        x, y, rad, a = r.uniform(0, W), r.uniform(0, H), r.choice([1.2, 1.6, 2.2, 3.0]), r.uniform(.25, .7)
        d.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" fill="#fff" fill-opacity="{a:.2f}"/>')
    return f'<svg style="position:absolute;left:0;top:0;z-index:2" width="{W}" height="{H}">{"".join(d)}</svg>'
def spark(x, y, sz, col, rot=0, z=6):
    return (f'<svg style="position:absolute;left:{x - sz / 2:.0f}px;top:{y - sz / 2:.0f}px;z-index:{z};transform:rotate({rot}deg);'
            f'filter:drop-shadow(0 0 {sz * .35:.0f}px {col})" width="{sz}" height="{sz}" viewBox="0 0 24 24">'
            f'<path d="M12 0C12.9 7.4 16.6 11.1 24 12 16.6 12.9 12.9 16.6 12 24 11.1 16.6 7.4 12.9 0 12 7.4 11.1 11.1 7.4 12 0Z" fill="{col}"/></svg>')
def sparkles(seed, keep, n=14):
    """Twinkles in the gaps: rejection-sampled against the slide's keep-out boxes (text, photos, logo, pile)."""
    r = random.Random(seed); out = []; tries = 0
    while len(out) < n and tries < 4000:
        tries += 1; x, y = r.uniform(30, W - 30), r.uniform(20, H - 20); sz = r.choice([16, 22, 30, 42, 56])
        if any(k[0] - sz < x < k[2] + sz and k[1] - sz < y < k[3] + sz for k in keep): continue
        if any(abs(x - o[0]) < 90 and abs(y - o[1]) < 90 for o in out): continue
        out.append((x, y, sz, r.choice(["#FFFFFF", "#FFE27A", "#C9A24B", "#FFFFFF"]), r.uniform(-15, 15)))
    return "".join(spark(*o) for o in out)
def burst(x, y, w, rot=0, z=6, op=1):
    """The owner's gold starburst (kit), as an accent."""
    return sp.img("starburst_gold.png", x, y, w=w, rot=rot, z=z, opacity=op)
LOGO_K = (430, 30, 650, 180); PILE = (0, 1090, W, H)
slides = []
# 1 COVER
slides.append(base() + [word("MERRY", 240, 400, (1, 3)), word("MIRACLES", 345, 640, (0, 2, 5, 7)),
    sp.img("tree.png", 36, 190, h=150, z=3), sp.img("snowman.png", 118, 262, h=78, z=3),
    sp.line("DISTRIBUTION DRIVE · SALTLAKE", 440, 640, bold=False), sp.line("10TH DECEMBER 2026", 495, 540, bold=True),
    st(32, 250, 830, 310, 340, -6, "50% 60%", clip=1), st(15, 550, 875, 310, 340, 4, "50% 50%", clip=1, z=11), strip([(3, "50% 45%"), (12, "50% 50%"), (17, "50% 55%")], 885, 830, 200, 130, 3, z=26),
    sp.gift_pile(H, W), sp.footer_strip(H, W)])
# 2 WHAT WENT OUT
slides.append(base() + [sp.line("WHAT WENT OUT", 232, 360, bold=False),
    word("SHAWLS.", 322, 560, (1, 4)), word("SOCKS.", 438, 480), word("MUFFLERS.", 554, 720, (0, 3, 6)), word("BLANKETS.", 670, 720, (2, 5, 8)),
    sp.line("+ ESSENTIAL TOILETRIES", 765, 640, bold=True),
    st(13, 290, 1000, 280, 260, -4, "50% 50%", clip=1), st(16, 790, 1015, 280, 260, 3, "50% 42%", clip=1, z=11),
    sp.gift_pile(H, W), sp.footer_strip(H, W)])
# 3 PACKED BY HAND
slides.append(base() + [word("PACKED", 272, 640, (0, 2, 4)), word("BY HAND", 414, 660),
    sp.line("EVERY BUNDLE, MADE UP BY HAND", 517, 700, bold=False),
    st(36, 290, 850, 340, 400, -4, "50% 40%", clip=1), st(35, 780, 880, 340, 400, 3, "50% 45%", clip=1, z=11),
    sp.gift_pile(H, W), sp.footer_strip(H, W)])
# 4 EIGHT VOLUNTEERS
slides.append(base() + [word("8", 365, 340, (0,), cx=290), word("VOLUNTEERS", 620, 500, cx=290),
    sp.line("ONE EVENING IN", 705, 400, bold=False, cx=290), sp.line("SALTLAKE", 775, 470, bold=True, cx=290),
    sp.line("10TH DECEMBER 2026", 850, 440, bold=False, cx=290),
    sp.img("tree.png", 50, 915, h=170, z=3), sp.img("snowman.png", 142, 997, h=88, z=3),
    strip([(26, "50% 55%"), (18, "50% 55%"), (25, "50% 50%"), (31, "50% 55%")], 790, 600, 250, 200, 2), sp.gift_pile(H, W), sp.footer_strip(H, W)])
# 5 THANK YOU
slides.append(base() + [word("THANK YOU", 255, 760), sp.line("TO OUR 8", 370, 380, bold=False), word("VOLUNTEERS", 490, 900, (0, 2, 4, 6, 8)),
    st(22, 300, 810, 340, 360, -5, "50% 50%", clip=1), st(34, 760, 850, 340, 360, 4, "50% 50%", clip=1, z=11),
    sp.gift_pile(H, W), sp.footer_strip(H, W)])

EXTRA = [  # (snow seed, sparkle keep-outs, [(x, y, w, rot)] gold starbursts)
    (11, [LOGO_K, (140, 190, 950, 560), (30, 610, 1060, 1100), PILE, (20, 170, 270, 350)], [(735, 150, 120, 0)]),
    (22, [LOGO_K, (60, 190, 1020, 800), (40, 800, 1040, 1200), PILE], [(110, 400, 110, 0)]),
    (33, [LOGO_K, (180, 190, 900, 560), (60, 580, 1020, 1110), PILE], [(70, 300, 120, 0)]),
    (44, [LOGO_K, (20, 150, 590, 900), (630, 130, 950, 1070), (40, 900, 270, 1100), PILE], [(430, 150, 110, 0)]),
    (55, [LOGO_K, (80, 190, 1000, 590), (100, 620, 980, 1130), PILE], [(770, 320, 100, 0)])]
for sl, (seed, keep, bursts) in zip(slides, EXTRA):
    sl += [snow(seed), sparkles(seed, keep + [(b[0], b[1], b[0] + b[2], b[1] + b[2]) for b in bursts])] + [burst(*b) for b in bursts]
async def main():
    from playwright.async_api import async_playwright
    od = "out/merry_miracles_day1_carousel_starry_night"; os.makedirs(od, exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"]); pg = await br.new_page(device_scale_factor=2)
        for i, parts in enumerate(slides, 1):
            hp = os.path.abspath(f"out/versions/mm_day1/sn_c{i}.html"); open(hp, "w", encoding="utf-8").write(sp.page(W, H, "".join(parts)))
            await pg.set_viewport_size({"width": W, "height": H}); await pg.goto("file://" + hp)
            await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{od}/0{i}.png", clip={"x": 0, "y": 0, "width": W, "height": H}); print("saved", i)
        await br.close()
asyncio.run(main())
