"""Starry Night 3.0 thank-you post for DJ Max (feed 1080x1350).
Two of the folder's photos in the owner's perforated stamp frames (sn.stamp, paperclip on one), the title lockup scaled
down at the top, THANK YOU, + a lavender glow DJ MAX. as the hero word (the owner's glow-word treatment), the standard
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


def thank_dj_max():
    p = lambda n: os.path.join(sn.PHOTOS, n)
    glow = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 80% 22% at 50% 78%,rgba(70,40,140,.5),rgba(40,20,90,.18) 55%,transparent 80%)"></div>'
    return Wd, Ht, "".join([glow, sn.stars(Wd, Ht), sn.lights_top(Wd, center=False), sn.title(dy=-8, k=.46),
        sn.stamp(p("dj_mic.jpg"), 320, 630, 290, 310, -5, focus="50% 40%", pad=40, clip=(14, 100, 5)),
        sn.stamp(p("dj_purple.jpg"), 760, 640, 290, 310, 4, focus="50% 40%", pad=40),
        sn.line("THANK YOU", 895, 540, bold=True), glow_word("DJ MAX.", 1012, 640),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=14)])


sn.KINDS["thank_dj_max"] = thank_dj_max
if __name__ == "__main__":
    asyncio.run(sn.render(["thank_dj_max"], out_dir=os.path.join(ROOT, "out", "starry_night", "djmax")))
