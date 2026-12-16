"""Merry Miracles 2026 Day 1 CAROUSEL (5 slides) in the STARRY NIGHT design language (brain/STARRY_NIGHT.md s0).
Kit used as-is (stars, lights, tree, snowman, gift pile, perforated stamps + paperclip, NeutralFace lines, difference-blend noise).
NOT used: the 'starry Night 3.0' lockup (another event; never rebuilt). Title = NeutralFace with candy-stripe letters.
Footer pill: AQUATERRA mark only (the strip's LIVE mark belongs to the SN event). Volunteers: headcount only, no names/handles/phones."""
import asyncio, os, sys
_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")): _r = os.path.dirname(_r)
os.chdir(_r); sys.path.insert(0, os.path.join(_r, "engine"))
import sn_poster as sp
W, H = sp.SIZES["feed"]; SRC = "/tmp/claude-0/s/759263268896/scratchpad/mm/src/"
CANDY = "background:repeating-linear-gradient(45deg,#E2303F 0 9px,#fff 9px 18px);-webkit-background-clip:text;background-clip:text;color:transparent;"
def word(text, cy, width, stripes=(), bold=True, cx=540):
    rich = "".join(f'<span style="{CANDY}">{c}</span>' if i in stripes else c for i, c in enumerate(text))
    return sp.line(text, cy, width, bold=bold, rich=rich, cx=cx)
def footer(t="MERRY MIRACLES<br>DAY 1"):
    w, h = 600, 80
    return (f'<div style="position:absolute;left:{(W-w)//2}px;top:{H-h-14}px;width:{w}px;height:{h}px;box-sizing:border-box;display:flex;align-items:center;'
            f'justify-content:space-between;padding:0 36px;border-radius:999px;background:#141414;border:3px solid #C9A24B;z-index:30">'
            f'<div style="font-family:NF;font-weight:700;font-size:23px;line-height:1.14;white-space:nowrap;letter-spacing:{sp.TRACK};color:#E9E9E9">{t}</div>'
            f'<img src="{sp._url("footer_aq.png")}" style="position:static;height:46px;width:auto"></div>')
def st(n, cx, cy, iw, ih, rot, focus="50% 50%", clip=None, z=10):
    return sp.stamp(SRC + f"{n:02d}.jpg", cx, cy, iw, ih, rot, focus=focus, pad=44, clip=clip, z=z)
base = lambda: [sp.stars(W, H), sp.lights_top(W, center=False)]
slides = []
# 1 COVER
slides.append(base() + [word("MERRY", 235, 520, (1, 3)), word("MIRACLES", 392, 840, (0, 2, 5, 7)),
    sp.img("tree.png", 36, 150, h=170, z=3), sp.img("snowman.png", 128, 232, h=88, z=3),
    sp.line("DISTRIBUTION DRIVE · SALTLAKE", 495, 760, bold=False), sp.line("10TH DECEMBER 2026", 553, 640, bold=True),
    st(32, 330, 860, 340, 380, -4, "50% 60%"), st(15, 740, 890, 340, 380, 4, "50% 50%", clip=(-10, 10, 40), z=11),
    sp.gift_pile(H, W), footer()])
# 2 WHAT WENT OUT
slides.append(base() + [sp.line("WHAT WENT OUT", 215, 360, bold=False),
    word("SHAWLS.", 330, 560, (1, 4)), word("SOCKS.", 455, 480), word("MUFFLERS.", 580, 720, (0, 3, 6)), word("BLANKETS.", 705, 720, (2, 5, 8)),
    sp.line("+ ESSENTIAL TOILETRIES", 815, 640, bold=True),
    st(13, 300, 1070, 330, 330, -3, "50% 50%"), st(16, 760, 1090, 330, 330, 3, "50% 42%", clip=(-10, 10, 40), z=11)])
# 3 PACKED BY HAND
slides.append(base() + [word("PACKED", 250, 640, (0, 2, 4)), word("BY HAND", 392, 660),
    sp.line("EVERY BUNDLE, MADE UP BY HAND", 495, 700, bold=False),
    st(36, 300, 900, 380, 520, -3, "50% 40%"), st(35, 770, 950, 380, 520, 3, "50% 45%", clip=(-10, 10, 40), z=11)])
# 4 EIGHT VOLUNTEERS
slides.append(base() + [word("8", 330, 340, (0,), cx=290), word("VOLUNTEERS", 620, 500, cx=290),
    sp.line("ONE EVENING IN", 705, 400, bold=False, cx=290), sp.line("SALTLAKE", 775, 470, bold=True, cx=290),
    sp.line("10TH DECEMBER 2026", 850, 440, bold=False, cx=290),
    sp.img("tree.png", 50, 915, h=170, z=3), sp.img("snowman.png", 142, 997, h=88, z=3),
    st(26, 800, 420, 300, 340, 4, "50% 55%"), st(18, 790, 900, 300, 340, -3, "50% 55%", clip=(-10, 10, 40), z=11), sp.gift_pile(H, W), footer()])
# 5 THANK YOU
slides.append(base() + [word("THANK YOU", 235, 760), sp.line("TO OUR 8", 350, 380, bold=False), word("VOLUNTEERS", 470, 900, (0, 2, 4, 6, 8)),
    st(22, 330, 800, 340, 380, -4, "50% 50%"), st(34, 740, 840, 340, 380, 4, "50% 50%", clip=(-10, 10, 40), z=11),
    sp.gift_pile(H, W), footer()])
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
