"""Starry Night teaser stories: one real photo per story, no event name, no facts.
Language per brain/STARRY_NIGHT.md section 0 (kit assets as they are, NeutralFace tight tracking, difference
layer on top). Photo sits between the stars overlay and the lights, faded into the black ground."""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import sn_poster as sn

ROOT = sn.ROOT
OUT = os.path.join(ROOT, "out", "starry_night", "teasers")
Wd, Ht = sn.SIZES["story"]

def photo(name, top, h, pos, bright=1.0, z=2):
    src = "file:///" + os.path.join(OUT, "photos", name)
    m = "linear-gradient(to bottom,transparent 0,#000 16%,#000 66%,transparent 94%)"
    return (f'<div style="position:absolute;left:0;top:{top}px;width:{Wd}px;height:{h}px;z-index:{z};'
            f'-webkit-mask-image:{m};mask-image:{m}"><img src="{src}" style="width:100%;height:100%;object-fit:cover;'
            f'object-position:{pos};filter:brightness({bright}) contrast(1.05)"></div>')

# (photo, top, height, focus, brightness, headline, subline)
JOBS = {
  "t1_lookup":  ("p1.jpg", 90, 1480, "50% 40%", 1.0, "LOOK UP.", "YOU'LL KNOW WHY."),
  "t2_hands":   ("p2.jpg", 90, 1480, "50% 55%", 1.1, "MADE BY HAND.", "LIT BY ALL OF US."),
  "t4_loud":    ("p4.jpg", 400, 1020, "42% 50%", 1.15, "BRING YOUR LOUDEST.", "THE SKY CAN TAKE IT."),
  "t5_sky":     ("p5.jpg", 400, 1020, "50% 50%", 1.1, "ONE SKY. ALL OF US.", "SEE YOU UNDER IT."),
  "t6_topstar": ("p2.jpg", 110, 1560, "58% 35%", 1.15, "THE STAR GOES ON TOP.", "THE REST IS A SURPRISE."),
  "t7_headsup": ("p6.jpg", 400, 1020, "30% 50%", 1.15, "HEADS UP.", "SOMETHING'S LIGHTING UP."),
  "t8_sound":   ("p7.jpg", 400, 1020, "45% 50%", 1.45, "THE SKY HAS A SOUNDTRACK.", "SOUND CHECK: DONE."),
  "t9_count":   ("p8.jpg", 170, 1380, "50% 22%", 1.2, "COUNT THE STARS.", "WE DARE YOU."),
  "t10_up":     ("p9.jpg", 150, 1360, "50% 35%", 1.2, "UP YOU GO.", "FEET OFF THE GROUND."),
  "t11_lights":  ("p10.jpg", 150, 1360, "50% 30%", 1.3, "LIGHTS UP.", "HANDS UP TOO."),
  "t12_sing":    ("p11.jpg", 150, 1360, "50% 30%", 1.5, "SING IT LOUD.", "THE SKY'S LISTENING."),
  "t13_rise":    ("p12.jpg", 150, 1360, "50% 35%", 1.4, "RISE.", "WITH A LITTLE HELP."),
  "t14_allon":   ("p13.jpg", 150, 1360, "50% 30%", 1.4, "ALL THE LIGHTS ARE ON.", "ARE YOU?"),
  "t15_spot":    ("p14.jpg", 150, 1360, "50% 40%", 1.5, "FIND YOUR SPOT.", "THE SKY HAS ROOM FOR ALL."),
  "t16_decks":   ("p15.jpg", 400, 1020, "50% 50%", 1.4, "WHO'S ON THE DECKS?", "YOU'LL FIND OUT SOON."),
  "t17_person":  ("p16.jpg", 400, 1020, "52% 40%", 1.3, "BRING YOUR PERSON.", "THE SKY'S BETTER IN TWOS."),
  "t18_squad":   ("p17.jpg", 430, 900, "50% 50%", 1.3, "BRING THE SQUAD.", "ALL OF IT."),
  "t19_time":    ("p18.jpg", 400, 1020, "50% 50%", 1.4, "LOSE TRACK OF TIME.", "WE ALREADY DID."),
  "t3_glow":    ("p3.jpg", 150, 1500, "50% 50%", 1.3, "THE GLOW IS BACK.", "KEEP AN EYE ON THE SKY."),
}

def build(key):
    p, top, h, pos, br, head, sub = JOBS[key]
    hy = 1530 if key == "t3_glow" else 1488
    return "".join([sn.stars(Wd, Ht), photo(p, top, h, pos, br), sn.lights_top(Wd),
                    sn.line(head, hy, min(820, 62 * len(head)), bold=True), sn.line(sub, hy + 92, min(620, 36 * len(sub))), sn.gift_pile(Ht, Wd)])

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
