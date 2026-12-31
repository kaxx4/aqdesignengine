"""Starry Night 3.0 thank-you post for DJ Max (feed 1080x1350).
Three of the folder's photos (centre one larger), uncropped (full 9:16 frame), plain (white keyline, no stamp frame, no clip), the small title lockup
at the top, THANK YOU, + a lavender glow DJ MAX. as the hero word (the owner's glow-word treatment), the standard
gift pile and footer strip. No details that were not supplied (no date, venue, handle)."""
import os, sys, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn

Wd, Ht = sn.SIZES["feed"]


def glow_word(word, cy, width, color="#DCCBFF", glowrgb="150,100,255"):
    return (f'<div class="fit" data-w="{width}" data-cy="{cy}" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
            f'font-family:NF;font-weight:700;letter-spacing:-0.03em;color:{color};white-space:nowrap;line-height:1;z-index:12;'
            f'text-shadow:0 0 22px rgba({glowrgb},.85),0 0 60px rgba({glowrgb},.6),0 0 120px rgba({glowrgb},.45)">{word}</div>')


def photo(name, x, y, w, h, focus="50% 40%", glow="150,100,255"):
    src = "file:///" + os.path.join(sn.PHOTOS, name).replace("\\", "/")
    return (f'<img src="{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;object-fit:cover;'
            f'object-position:{focus};border:5px solid #fff;border-radius:20px;z-index:10;box-shadow:0 0 38px rgba({glow},.65),0 0 110px rgba({glow},.4)">')


def sparkle(cx, cy, size, color="#FFE9A8", rot=0, op=1):
    """A four-point twinkle with a soft halo, centred on (cx, cy)."""
    return (f'<svg width="{size}" height="{size}" viewBox="-50 -50 100 100" style="position:absolute;left:{cx - size / 2}px;top:{cy - size / 2}px;'
            f'transform:rotate({rot}deg);opacity:{op};z-index:14;filter:drop-shadow(0 0 6px {color}) drop-shadow(0 0 16px {color})">'
            f'<path d="M0,-50 C4,-12 12,-4 50,0 C12,4 4,12 0,50 C-4,12 -12,4 -50,0 C-12,-4 -4,-12 0,-50Z" fill="{color}"/></svg>')


def left_lights():
    return sn.img("lights.png", -95, -120, w=330, rot=78, z=4)


def mirror_lights():
    """The left garland, replicated on the right as an exact mirror image."""
    return f'<div style="position:absolute;inset:0;transform:scaleX(-1);z-index:4;pointer-events:none">{left_lights()}</div>'


def thank_dj_max():
    glow = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 80% 20% at 50% 80%,rgba(70,40,140,.5),rgba(40,20,90,.18) 55%,transparent 80%)"></div>'
    beam = ('<div style="position:absolute;left:300px;top:250px;width:480px;height:760px;z-index:1;'
            'background:radial-gradient(ellipse 50% 50% at 50% 50%,rgba(130,80,255,.38),transparent 72%)"></div>')
    twinkles = "".join([sparkle(352, 305, 46), sparkle(726, 312, 34, "#DCCBFF", 15), sparkle(86, 402, 30, "#FFE9A8", 0, .9),
                        sparkle(992, 862, 34, "#FFE9A8", 10), sparkle(118, 1000, 30, "#DCCBFF"), sparkle(958, 1000, 38, "#FFE9A8", 20),
                        sparkle(120, 1088, 22, "#FFE9A8"), sparkle(962, 1092, 24, "#DCCBFF")])
    return Wd, Ht, "".join([glow, beam, twinkles, sn.stars(Wd, Ht), left_lights(), mirror_lights(), sn.title(dx=(540 - 558), dy=-34, k=.34, deco=False),
        photo("dj_mic_full.jpg", 96, 413, 250, 444, glow="255,170,60"), photo("dj_purple_full.jpg", 360, 315, 360, 640), photo("dj_lav_full.jpg", 734, 413, 250, 444, glow="120,170,255"),
        glow_word("THANK YOU, DJ MAX.", 1048, 900),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=14)])


sn.KINDS["thank_dj_max"] = thank_dj_max
if __name__ == "__main__":
    asyncio.run(sn.render(["thank_dj_max"], out_dir=os.path.join(ROOT, "out", "starry_night", "djmax")))
