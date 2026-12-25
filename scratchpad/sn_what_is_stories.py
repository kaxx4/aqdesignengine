"""WHAT IS STARRY NIGHT: 4-slide story explainer in the owner-approved Starry Night language (sn_poster kit).
Facts: FACTS (3.0 date/time/venue/cause). Owner removed guest counts and amounts raised (2026-12-19): none are printed.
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
        sn.line("THIS IS ITS THIRD YEAR", 840, 700, bold=True),
        sn.line("DECEMBER 2024", 960, 480),
        sn.line("DECEMBER 2025  (2.0)", 1050, 600),
        sn.line("DECEMBER 2026  (3.0)", 1140, 620),
        sn.line("YOU ARE HERE", 1240, 480, bold=True),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_b.jpg", "40% 50%", .46))

def s4():
    return Wd, Ht, base(
        sn.line("STARRY NIGHT 3.0", 850, 520),
        sn.line(F["date"], 940, 740, bold=True),
        sn.line(F["time"], 1035, 480, bold=True),
        sn.line(F["venue"], 1120, 820),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_c.jpg", "50% 35%", .46))

def s_who():
    return Wd, Ht, base(
        sn.line("WHO IS BEHIND IT?", 800, 700, bold=True),
        sn.line("NGO AQUATERRA", 900, 600, bold=True),
        sn.line("A STUDENT-LED NGO IN KOLKATA", 985, 800),
        sn.line("BY STUDENTS, FOR THE CAUSE", 1130, 740),
        sn.line("@NGO.AQUATERRA", 1280, 520, bold=True),
        bg=sn.photo_bg(Wd, Ht, "sn24_crowd.jpg", "18% 50%", .46))

def s_cause():
    return Wd, Ht, base(
        sn.line("WHAT IS IT ALL FOR?", 800, 700, bold=True),
        sn.line("ALL FOR CHARITY", 930, 760, bold=True),
        sn.line("YOUR TICKET SUPPORTS", 1060, 640),
        sn.line("CHILDREN'S EDUCATION AND WELFARE", 1140, 860, bold=True),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_a.jpg", "80% 60%", .46))

def s_more():
    return Wd, Ht, base(
        sn.line("STARRY NIGHT 3.0", 850, 520),
        sn.line(F["more"], 950, 760, bold=True),
        sn.line("FOLLOW FOR UPDATES", 1060, 560),
        sn.line("@NGO.AQUATERRA", 1150, 560, bold=True),
        bg=sn.photo_bg(Wd, Ht, "sn24_dance.jpg", "50% 40%", .50))

def s_help():
    return Wd, Ht, base(
        sn.line("HOW CAN YOU HELP?", 800, 700, bold=True),
        sn.line("COME TO THE NIGHT", 930, 640, bold=True),
        sn.line("BRING A FRIEND", 1030, 500),
        sn.line("SHARE THE WORD", 1130, 500),
        sn.line("EVERY TICKET SUPPORTS THE CAUSE", 1270, 800),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_a.jpg", "10% 50%", .48))

def s_when():
    return Wd, Ht, base(
        sn.line("WHEN?", 820, 300, bold=True),
        sn.line(F["date"], 960, 840, bold=True),
        sn.line(F["time"], 1070, 560, bold=True),
        sn.line("2026", 1170, 200),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_c.jpg", "20% 60%", .48))

def s_where():
    return Wd, Ht, base(
        sn.line("WHERE?", 820, 340, bold=True),
        sn.line("60, CHOWRINGHEE BANQUETS", 960, 860, bold=True),
        sn.line("ROOFTOP", 1060, 320),
        sn.line("KOLKATA", 1160, 280),
        bg=sn.photo_bg(Wd, Ht, "sn24_crowd.jpg", "85% 50%", .48))

def s_count():
    days = max((sn.EVENT_DAY - __import__("datetime").date.today()).days, 0)
    unit = "DAY TO GO" if days == 1 else "DAYS TO GO"
    return Wd, Ht, base(
        sn.line(str(days), 920, 200 * len(str(days)), bold=True),
        sn.line(unit, 1150, 520, bold=True),
        sn.line(F["date"], 1260, 560),
        bg=sn.photo_bg(Wd, Ht, "sn24_tree_b.jpg", "70% 50%", .48))

ORDER = ["what_%d" % i for i in range(1, 11)]
sn.KINDS.update({"what_1": s1, "what_2": s2, "what_3": s_who, "what_4": s3, "what_5": s_cause, "what_6": s_help,
                 "what_7": s_when, "what_8": s_where, "what_9": s_count, "what_10": s_more})
if __name__ == "__main__":
    out = os.path.join(ROOT, "out", "starry_night", "what_is")
    asyncio.run(sn.render(ORDER, out_dir=out))
