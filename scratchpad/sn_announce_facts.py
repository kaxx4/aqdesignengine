"""Starry Night 3.0 stories with the date, time and place announced (owner facts in sn_poster.FACTS: 28 December 2026,
4 PM to 9 PM, 60 Chowringhee Banquets). One real photo per story, the owner's title lockup, a caption, and the owner's
three-column details block (calendar, clock, pin icons from the kit). Run: python scratchpad/sn_announce_facts.py [key ...]"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import sn_poster as sn

OUT = os.path.join(sn.ROOT, "out", "starry_night", "announce")
Wd, Ht = sn.SIZES["story"]
F = sn.FACTS

def photo(name, top, h, pos, bright=1.0, z=2):
    src = "file:///" + os.path.join(OUT, "photos", name)
    m = "linear-gradient(to bottom,transparent 0,#000 18%,#000 72%,transparent 97%)"
    return (f'<div style="position:absolute;left:0;top:{top}px;width:{Wd}px;height:{h}px;z-index:{z};'
            f'-webkit-mask-image:{m};mask-image:{m}"><img src="{src}" style="width:100%;height:100%;object-fit:cover;'
            f'object-position:{pos};filter:brightness({bright}) contrast(1.05)"></div>')

# key: (photo, focus, brightness, caption)
JOBS = {
  "f1_stars":   ("a2.jpg", "35% 55%", 1.2, "UNDER A SKY OF STARS."),
  "f2_astro":   ("a4.jpg", "62% 50%", 1.7, "OUT OF THIS WORLD."),
  "f3_hands":   ("a5.jpg", "50% 50%", 1.5, "HANDS UP. WE'RE BACK."),
  "f4_people":  ("a6.jpg", "50% 50%", 1.3, "FIND YOUR PEOPLE."),
  "f5_noise":   ("a7.jpg", "40% 50%", 1.4, "MAKE SOME NOISE."),
  "f6_lifted":  ("a1.jpg", "50% 45%", 1.35, "GET LIFTED."),
}

def build(key):
    p, pos, br, cap = JOBS[key]
    t = F["time"].split(" TO ")
    v1, v2 = F["venue_short"].rsplit(" ", 1)
    top, h = 90 + 400, 840
    return "".join([sn.stars(Wd, Ht), photo(p, top, h, pos, br), sn.lights_top(Wd), sn.title(dy=20, k=.62),
        sn.line(cap, 1372, min(860, 58 * len(cap)), bold=True),
        sn._col("icon_calendar.png", 190, 92, 1432, F["date"], F["year"], size=30),
        sn._col("icon_clock.png", 540, 92, 1432, t[0], "TO " + t[1], size=30),
        sn._col("icon_pin.png", 880, 92, 1432, v1, v2, size=30),
        sn.gift_pile(Ht, Wd)])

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
