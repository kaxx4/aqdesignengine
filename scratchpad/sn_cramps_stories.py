"""Starry Night 3.0 stories for the period pain simulator teaser (2 slides, 1080x1920).
Slide 1: 'what if you could feel the CRAMPS?' (red glow hero, gold starburst, sparkles, swipe cue).
Slide 2: the activity: owner photo in a ring over a dimmed zoom of itself, name + tagline.
Reuses sn_poster's title/line/lights_top/gift_pile/footer_strip; the difference-blend noise layer stays on top.
Story safe zone: type stays between y 220 and 1640 (footer pill sits in the bottom band by design)."""
import os, sys, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn

Wd, Ht = sn.SIZES["story"]
SPARK = "file:///" + os.path.join(ROOT, "out/starry_night/cramps/sparkle.png")


def head():
    # small title, no tree/snowman, centred (block without deco spans x 80..1036 -> centre 558)
    k = .34
    return sn.title(dx=(540 - 558) * 1.0, dy=150 - 71, k=k, deco=False)


def spark(x, y, s, rot=0, op=1):
    return f'<img src="{SPARK}" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);opacity:{op};z-index:9">'


def red_line(text, cy, width):
    return (f'<div class="fit" data-w="{width}" data-cy="{cy}" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
            f'font-family:NF;font-weight:700;letter-spacing:-0.03em;color:#FF3344;white-space:nowrap;line-height:1;z-index:12;'
            f'text-shadow:0 0 22px rgba(255,40,60,.85),0 0 60px rgba(255,30,50,.6),0 0 120px rgba(255,20,40,.45)">{text}</div>')


def cramps():
    glow = ('<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 38% at 50% 52%,rgba(140,8,24,.55),rgba(60,0,10,.25) 55%,transparent 80%)"></div>')
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(),
        sn.line("WHAT IF YOU", 650, 700, bold=True), sn.line("COULD FEEL THE", 770, 950, bold=True),
        red_line("CRAMPS?", 1010, 960),
        sn.line("SWIPE TO TRY IT", 1520, 400, cx=290),
        sn.link_pill(1376, "LINK IN BIO"),
        sn.img("starburst_gold.png", 640, 1450, w=380, rot=-4, z=10),
        spark(520, 1560, 100, 8), spark(940, 1290, 70, 0), spark(990, 1620, 100, 12), spark(800, 1420, 50, 0), spark(560, 1480, 56, 0, .9),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def pain(photo="period_pain", lines=("PERIOD PAIN SIMULATOR", "A LITTLE PAIN,", "A LOT MORE PERSPECTIVE"), widths=(820, 440, 590)):
    src = "file:///" + os.path.join(sn.PHOTOS, photo + ".jpg").replace("\\", "/")
    bgsrc = src.replace(photo + ".jpg", photo + "_bg.jpg")
    bg = (f'<img src="{bgsrc}" style="position:absolute;left:-120px;top:0;width:1320px;height:1920px;object-fit:cover;object-position:35% 50%;filter:blur(5px) brightness(.55) saturate(.9);z-index:0">'
          '<div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,.35) 35%,rgba(0,0,0,.5) 75%,rgba(0,0,0,.7))"></div>')
    d, cy = 600, 745
    ring = (f'<div style="position:absolute;left:{540 - d // 2 - 52}px;top:{cy - d // 2 - 52}px;width:{d + 104}px;height:{d + 104}px;border-radius:50%;box-sizing:border-box;border:2px solid rgba(255,255,255,.55);z-index:9"></div>'
            f'<div style="position:absolute;left:{540 - d // 2 - 28}px;top:{cy - d // 2 - 28}px;width:{d + 56}px;height:{d + 56}px;border-radius:50%;background:#0b0905;z-index:9"></div>'
            f'<div style="position:absolute;left:{540 - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;border-radius:50%;box-sizing:border-box;border:6px solid #fff;overflow:hidden;z-index:10">'
            f'<img src="{src}" style="width:100%;height:100%;object-fit:cover;transform:none"></div>')
    snow = f'<img src="{sn._url("stars_overlay.png")}" style="position:absolute;left:0;top:0;width:{Wd}px;height:{Ht}px;object-fit:cover;z-index:11;opacity:.9">'
    return Wd, Ht, "".join([bg, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(), ring, snow,
        sn.line(lines[0], 1130, widths[0], bold=True),
        sn.line(lines[1], 1208, widths[1], bold=True), sn.line(lines[2], 1266, widths[2], bold=True),
        sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def hot_choc():
    return pain("hot_chocolate", ("HOT CHOCOLATE STATION", "COLD HANDS, WARM HEARTS,", "ENDLESS CHOCOLATE."), (820, 640, 520))


def comfort(top="YOUR PERSONAL CUP OF", word="COMFORT.", color="#FFD7A3", glowrgb="255,170,70"):
    glow = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 30% at 50% 52%,rgba(120,60,10,.5),rgba(50,22,0,.2) 55%,transparent 80%)"></div>'
    amber = (f'<div class="fit" data-w="960" data-cy="1010" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
             f'font-family:NF;font-weight:700;letter-spacing:-0.03em;color:{color};white-space:nowrap;line-height:1;z-index:12;'
             f'text-shadow:0 0 22px rgba({glowrgb},.85),0 0 60px rgba({glowrgb},.6),0 0 120px rgba({glowrgb},.45)">{word}</div>')
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(),
        sn.line(top, 770, 900, bold=True), amber,
        sn.line("SWIPE TO TRY IT", 1250, 440), sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def toasty():
    return comfort("LET\u2019S GET A LITTLE", "TOASTY.", "#FF9A2E", "255,140,30")


def smores():
    return pain("smores", ("S\u2019MORES", "TOASTED MARSHMALLOWS.", "ZERO REGRETS."), (380, 640, 470))


def london():
    glow = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 26% at 50% 46%,rgba(140,8,24,.5),rgba(60,0,10,.22) 55%,transparent 80%)"></div>'
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(),
        sn.line("A LITTLE", 640, 640, bold=True), red_line("LONDON,", 860, 960),
        sn.line("RIGHT HERE.", 1065, 800, bold=True),
        sn.line("SWIPE TO EXPLORE", 1235, 460), sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def borough():
    return pain("borough", ("BOROUGH MARKET", "YOUR FAVOURITE FOOD FINDS,", "ALL IN ONE PLACE."), (800, 640, 430))


def rever():
    src = "file:///" + os.path.join(sn.PHOTOS, "rever.jpg").replace("\\", "/")
    d, cy = 600, 760
    card = (f'<div style="position:absolute;left:{540 - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;border-radius:70px;box-sizing:border-box;'
            f'border:6px solid #fff;overflow:hidden;z-index:10;box-shadow:0 0 110px rgba(200,20,30,.35)"><img src="{src}" style="width:100%;height:100%;object-fit:cover"></div>')
    return Wd, Ht, "".join([sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(), card,
        sn.line("BY REVER", 1190, 640, bold=True), sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def snowfall():
    import random
    rnd = random.Random(7); out = []
    for i in range(34):
        x, y, r = rnd.randint(20, 1060), rnd.randint(380, 1700), rnd.choice([4, 5, 6, 8, 10, 14, 18])
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{r * 2}px;height:{r * 2}px;border-radius:50%;background:#fff;opacity:{rnd.choice([.45, .6, .8])};filter:blur({r / 5:.1f}px);z-index:11"></div>')
    return "".join(out)


def slant_line(text, cy, width, skew=-12):
    """Stall name in the slanted display treatment: NeutralFace bold sheared (skewX) about its own centre."""
    return (f'<div class="fit" data-w="{width}" data-cy="{cy}" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
            f'font-family:NF;font-weight:700;letter-spacing:-0.03em;color:#fff;white-space:nowrap;line-height:1;z-index:12;'
            f'transform:skewX({skew}deg);transform-origin:50% 50%">{text}</div>')


TF_JS = ('<script>(function(){var t=setInterval(function(){if(window.__ready===1){clearInterval(t);'
         'document.querySelectorAll("[data-tf]").forEach(function(e){e.style.transform=e.dataset.tf;});}},30);})();</script>')


def name_line(text, cy, width, tf="perspective(900px) rotateX(-24deg) scaleY(1.1)"):
    """The stall name in the vendor slides' keystone warp: wider at the top than the bottom (measured off the owner's slides:
    bottom edge ~89% of the top edge), so verticals fan out, left stems lean back and right stems lean forward.
    Fitted flat first, then warped (the warp is applied after the fit measures the text)."""
    return sn.line(text, cy, width, bold=True).replace('<div class="fit"', f'<div data-tf="{tf}" class="fit"', 1)


def vendor(name, name_w, photo, desc, desc_w, glow="200,40,20"):
    src = "file:///" + os.path.join(sn.PHOTOS, photo + ".jpg").replace("\\", "/")
    d, cy = 480, 1000
    disc = (f'<div style="position:absolute;left:{540 - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;z-index:10;'
            f'box-shadow:0 0 90px 20px rgba({glow},.5)"><img src="{src}" style="width:100%;height:100%;object-fit:cover"></div>')
    return Wd, Ht, "".join([sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), sn.title(dx=9, dy=150 - 71, k=.34), snowfall(), disc,
        name_line(name, 605, name_w), TF_JS, sn.line(desc, 1295, desc_w, bold=True), sn.link_pill(1376, "LINK IN BIO"),
        sn.footer_strip(Ht, Wd, bottom=52)])


def cravella():
    return vendor("CRAVE\u2019LLA", 940, "cravella", "DESSERT STALL", 330, "170,30,20")


def artily_v():
    return vendor("ARTILY", 900, "artily2", "FOOD AND BEVERAGE STALL", 560)


def rever_v():
    return vendor("REVER", 900, "rever2", "FOOD AND DESSERT STALL", 520)


def artily():
    src = "file:///" + os.path.join(sn.PHOTOS, "artily.jpg").replace("\\", "/")
    d, cy = 640, 760
    disc = (f'<div style="position:absolute;left:{540 - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;z-index:10;'
            f'box-shadow:0 0 120px rgba(160,80,20,.35)"><img src="{src}" style="width:100%;height:100%;object-fit:cover"></div>')
    return Wd, Ht, "".join([sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(), disc,
        sn.line("BY ARTILY", 1190, 720, bold=True), sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


sn.KINDS.update({"cramps_story_3": comfort, "cramps_story_4": hot_choc, "cramps_story_5": artily, "cramps_story_6": toasty, "cramps_story_7": smores, "cramps_story_8": london, "cramps_story_9": borough, "cramps_story_10": rever, "cramps_story_11": cravella, "cramps_story_12": artily_v, "cramps_story_13": rever_v})
sn.KINDS.update({"cramps_story_1": cramps, "cramps_story_2": pain})

def glow_word(word, cy, width, color, glowrgb, size_hint=None):
    return (f'<div class="fit" data-w="{width}" data-cy="{cy}" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
            f'font-family:NF;font-weight:700;letter-spacing:-0.03em;color:{color};white-space:nowrap;line-height:1;z-index:12;'
            f'text-shadow:0 0 22px rgba({glowrgb},.85),0 0 60px rgba({glowrgb},.6),0 0 120px rgba({glowrgb},.45)">{word}</div>')


def hero(top, word, color, glowrgb, cue, haze, top_w=900):
    glow = f'<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 30% at 50% 52%,rgba({haze},.5),rgba({haze},.18) 55%,transparent 80%)"></div>'
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(),
        sn.line(top, 770, top_w, bold=True), glow_word(word, 1010, 960, color, glowrgb),
        sn.line(cue, 1250, 520), sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def sugar():
    return hero("SUGAR, SPIN,", "REPEAT.", "#FFB3E0", "255,110,200", "SWIPE TO SPIN ONE", "150,30,110", 760)


def japan():
    return hero("A LITTLE SLICE OF", "JAPAN.", "#FF8FA8", "255,50,90", "SWIPE TO ROLL IN", "140,8,30", 900)


def pockets():
    return hero("LITTLE POCKETS OF", "HAPPINESS.", "#FFD27A", "255,170,40", "SWIPE TO PEEK INSIDE", "120,70,5", 900)


def on_house():
    glow = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 34% at 50% 55%,rgba(150,30,110,.5),rgba(90,10,70,.18) 55%,transparent 80%)"></div>'
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(),
        sn.line("SINCE IT\u2019S CHRISTMAS SEASON,", 650, 900, bold=True), sn.line("WE\u2019RE KEEPING IT", 740, 600, bold=True),
        glow_word("ON THE", 900, 960, "#FFB3E0", "255,110,200"), glow_word("HOUSE.", 1110, 960, "#FFB3E0", "255,110,200"),
        sn.link_pill(1376, "LINK IN BIO"),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def cotton():
    return pain("cotton_candy", ("DIY COTTON CANDY", "MAKE YOUR OWN LITTLE", "CLOUD OF HAPPINESS."), (840, 660, 590))


def sushi():
    return pain("sushi", ("SUSHI", "HAPPINESS,", "ROLLED FRESH."), (330, 320, 400))


def dimsum():
    return pain("dimsum", ("DIMSUMS", "FOLDED WITH LOVE,", "FILLED WITH FLAVOUR."), (480, 470, 600))


sn.KINDS.update({"cramps_story_14": sugar, "cramps_story_15": cotton, "cramps_story_16": on_house, "cramps_story_17": japan,
                 "cramps_story_18": sushi, "cramps_story_19": pockets, "cramps_story_20": dimsum})


def neon(text, cy, width):
    return sn.line(text, cy, width).replace('color:#fff', 'color:#FFEE33;text-shadow:0 0 14px rgba(255,230,40,.9),0 0 40px rgba(255,210,0,.6)', 1)


def gossip():
    d, cy = 600, 745
    ring = (f'<div style="position:absolute;left:{540 - d // 2 - 52}px;top:{cy - d // 2 - 52}px;width:{d + 104}px;height:{d + 104}px;border-radius:50%;box-sizing:border-box;border:2px solid rgba(255,255,255,.55);z-index:9"></div>'
            f'<div style="position:absolute;left:{540 - d // 2 - 28}px;top:{cy - d // 2 - 28}px;width:{d + 56}px;height:{d + 56}px;border-radius:50%;background:#0b0905;z-index:9"></div>'
            f'<div style="position:absolute;left:{540 - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;border-radius:50%;box-sizing:border-box;border:6px solid #fff;background:#050505;z-index:10"></div>')
    snow = f'<img src="{sn._url("stars_overlay.png")}" style="position:absolute;left:{540 - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;object-fit:cover;border-radius:50%;z-index:11;opacity:.9">'
    return Wd, Ht, "".join([sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(), ring, snow,
        neon("spotted:", 700, 330), neon("you.", 810, 170),
        sn.line("GOSSIP GIRL", 1130, 700, bold=True),
        sn.line("THE ONLY PLACE WHERE EVERYONE\u2019S", 1208, 860, bold=True), sn.line("THE MAIN CHARACTER.", 1266, 560, bold=True),
        sn.link_pill(1376, "LINK IN BIO"), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def xoxo():
    glow = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 26% at 50% 40%,rgba(120,100,0,.5),rgba(60,50,0,.18) 55%,transparent 80%)"></div>'
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), head(),
        glow_word("XOXO.", 760, 960, "#FFE45C", "255,215,0"),
        sn.line("YOU KNOW YOU", 985, 760, bold=True), sn.line("WANT TO.", 1085, 480, bold=True),
        sn.line("SWIPE TO SEE", 1235, 440), sn.link_pill(1376, "LINK IN BIO"), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])


def proof():
    return hero("PROOF THAT WE WERE", "HERE.", "#DCCBFF", "150,100,255", "SWIPE TO SEE", "70,40,140", 960)


def spicy():
    return hero("IT\u2019S ABOUT TO GET", "SPICY.", "#FF4A2E", "255,50,20", "SWIPE TO SEE", "140,20,0", 900)


def photobooth():
    return pain("photobooth", ("PHOTOBOOTH", "BAD POSES, GOOD MEMORIES,", "UNLIMITED RETAKES."), (760, 780, 520))


def nandu():
    return pain("nandu", ("NANDU JI", "ON THE HOUSE", "KEEPING AN EYE ON THE FUN"), (430, 560, 660))


sn.KINDS.update({"cramps_story_21": proof, "cramps_story_22": photobooth, "cramps_story_23": spicy,
                 "cramps_story_24": nandu, "cramps_story_25": xoxo, "cramps_story_26": gossip})

if __name__ == "__main__":
    out = os.path.join(ROOT, "out", "starry_night", "cramps")
    asyncio.run(sn.render(["cramps_story_%d"%i for i in [24]], out_dir=out))
