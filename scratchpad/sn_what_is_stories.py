"""WHAT IS STARRY NIGHT: 4-slide story explainer in the owner-approved Starry Night language (sn_poster kit).
Facts: FACTS (3.0 date/time/venue/cause) + brain/SPONSORSHIP_DECKS.md (2024: 550+ guests, Rs3L; 2.0 Dec 2025: 550+, Rs6.7L).
Photos: SN 24 (Dec 2024) frames from the public Drive folder, copied to the git-ignored engine/assets/starry_night/photos/; frames with no clear faces only (apparent minors, no consent record), under a heavy scrim.
Story safe zone: nothing important above y=220 or below y=1640 (footer pile is the owner's own bleed)."""
import os, sys, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn
F = sn.FACTS; Wd, Ht = sn.SIZES["story"]

def base(*mid, k=.56, dy=170, pile=True, bg=""):
    return "".join([bg, sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=dy, k=k), *mid]
                   + ([sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)] if pile else []))

def s1():
    return Wd, Ht, "".join([sn.photo_bg(Wd, Ht, "sn24_crowd.jpg", "50% 50%", .42), sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=230),
        sn.line("SO, WHAT IS", 330, 330),
        sn.line("A CHRISTMAS CARNIVAL", 1180, 860, bold=True),
        sn.line("THAT RAISES MONEY FOR CHILDREN", 1262, 820),
        sn.line("SWIPE", 1400, 180, bold=True),
        sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)])

def s2():
    return Wd, Ht, base(
        sn.line("IT IS A FUNDRAISER", 800, 760, bold=True),
        sn.line("THROWN BY NGO AQUATERRA", 880, 700),
        sn.line("MUSIC. LIGHTS. FRIENDS.", 1050, 640, bold=True),
        sn.line("A NIGHT OUT THAT DOES SOME GOOD", 1130, 780),
        sn.line("COME FOR THE PARTY", 1300, 640, bold=True),
        sn.line("STAY FOR THE CAUSE", 1378, 600),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_a.jpg", "50% 40%", .46))

def s3():
    return Wd, Ht, base(
        sn.line("THIS IS ITS THIRD YEAR", 800, 700, bold=True),
        sn.line("DECEMBER 2024", 920, 380), sn.line("550+ GUESTS  /  RS 3L RAISED", 985, 700, bold=True),
        sn.line("DECEMBER 2025  (2.0)", 1110, 520), sn.line("550+ GUESTS  /  RS 6.7L RAISED", 1175, 760, bold=True),
        sn.line("DECEMBER 2026  (3.0)", 1300, 560), sn.line("YOU ARE HERE", 1368, 420, bold=True),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_b.jpg", "40% 50%", .46))

def s4():
    return Wd, Ht, base(
        sn.line("STARRY NIGHT 3.0", 790, 520),
        sn.line(F["date"], 880, 740, bold=True),
        sn.line(F["time"], 975, 480, bold=True),
        sn.line(F["venue"], 1060, 820),
        sn.line(F["soon"], 1220, 800, bold=True),
        sn.link_pill(1340),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_c.jpg", "50% 35%", .46))

sn.KINDS.update({"what_1": s1, "what_2": s2, "what_3": s3, "what_4": s4})
if __name__ == "__main__":
    out = os.path.join(ROOT, "out", "starry_night", "what_is")
    asyncio.run(sn.render(["what_1", "what_2", "what_3", "what_4"], out_dir=out))
