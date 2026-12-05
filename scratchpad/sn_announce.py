"""Starry Night 3.0 announcement-hype stories: one real photo per story, the owner's title lockup on top,
a hype headline, and the owner's own teaser line ('TICKET SALES OPEN SOON'). No date, venue or time: the owner's
current story state (2026-12-04) holds them back. Run: python scratchpad/sn_announce.py [key ...]"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import sn_poster as sn

OUT = os.path.join(sn.ROOT, "out", "starry_night", "announce")
Wd, Ht = sn.SIZES["story"]

def photo(name, top, h, pos, bright=1.0, z=2):
    src = "file:///" + os.path.join(OUT, "photos", name)
    m = "linear-gradient(to bottom,transparent 0,#000 18%,#000 70%,transparent 96%)"
    return (f'<div style="position:absolute;left:0;top:{top}px;width:{Wd}px;height:{h}px;z-index:{z};'
            f'-webkit-mask-image:{m};mask-image:{m}"><img src="{src}" style="width:100%;height:100%;object-fit:cover;'
            f'object-position:{pos};filter:brightness({bright}) contrast(1.05)"></div>')

# key: (photo, top, height, focus, brightness, headline, subline)
SOON = "TICKET SALES OPEN SOON"
JOBS = {
  "a1_shoulders": ("a1.jpg", 520, 1000, "50% 45%", 1.35, "IT'S OFFICIAL.", SOON),
  "a2_stars":     ("a2.jpg", 520, 1000, "35% 55%", 1.2, "THE SKY IS BACK.", SOON),
  "a3_spurs":     ("a3.jpg", 560, 940, "30% 50%", 1.3, "GET ON SOMEONE'S SHOULDERS.", SOON),
  "a4_astro":     ("a4.jpg", 560, 940, "62% 50%", 1.7, "SAVE YOUR NIGHT.", SOON),
  "a5_hands":     ("a5.jpg", 560, 940, "50% 50%", 1.5, "HANDS UP IF YOU'RE COMING.", SOON),
  "a6_purple":    ("a6.jpg", 560, 940, "50% 50%", 1.3, "BRING YOUR PEOPLE.", SOON),
  "a8_red":       ("a8.jpg", 520, 1000, "50% 40%", 1.5, "SEE YOU UNDER THE LIGHTS.", SOON),
  "a7_loud":      ("a7.jpg", 560, 940, "40% 50%", 1.4, "BRING YOUR LOUD.", SOON),
}

def build(key):
    p, top, h, pos, br, head, sub = JOBS[key]
    return "".join([sn.stars(Wd, Ht), photo(p, top, h, pos, br), sn.lights_top(Wd), sn.title(dy=30, k=.62),
                    sn.line(head, 1500, min(840, 58 * len(head)), bold=True),
                    sn.line(sub, 1592, 520), sn.gift_pile(Ht, Wd)])

async def main():
    from playwright.async_api import async_playwright
    os.makedirs(os.path.join(OUT, "_html"), exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files","--no-sandbox"])
        pg = await br.new_page(device_scale_factor=1)
        await pg.set_viewport_size({"width": Wd, "height": Ht})
        for k in (sys.argv[1:] or JOBS):
            hp = os.path.join(OUT, "_html", k + ".html"); open(hp, "w", encoding="utf-8").write(sn.page(Wd, Ht, build(k)))
            await pg.goto("file://" + hp); await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(OUT, k + ".png"), clip={"x": 0, "y": 0, "width": Wd, "height": Ht}); print("saved", k)
        await br.close()
asyncio.run(main())
