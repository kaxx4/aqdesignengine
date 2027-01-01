"""STARRY NIGHT 3.0 reveal carousel: the Disco Diwali four-slide reveal (It's happening / the cause / Block your
calendar / the venue map) rebuilt in the Starry Night kit. Same grammar as sn_poster (owner's lockups, gift pile,
footer pill, difference-blend noise on top); no new kit art is drawn.

ADAPTATIONS (recorded per CLAUDE.md section 2/5):
  - the reference's top-left 'ALL FOR CHARITY' badge is dropped: the footer pill already carries the owner's
    'Your ticket supports Children's Education and Welfare' line on every slide.
  - the venue map is the Disco Diwali carousel's own map card (engine/assets/disco_diwali/map_60_chowringhee.jpg,
    same venue), used as the owner asked.
  - the reference's copper calendar/pin ornaments become kit candy canes (calendar).
Photos are never committed: set CAR_PHOTOS from a local folder (see the scratchpad driver); with None the
ground is the owner's pure black."""
import os
import sn_poster as sn
from sn_poster import SIZES, line, title, stars, lights_top, gift_pile, footer_strip, link_pill, img

CAR_PHOTOS = {"charity": None, "location": None}   # each: (file, focus) or None
CAR_THUMBS = []    # PNG paths of slides 2-4, in order: the cards on slide 1 are literal copies of them


def _box(x, y, w, h, inner="", style="", z=10):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};{style}">{inner}</div>'


def _photo_css(spec):
    name, focus = spec
    return f"url('file:///{os.path.join(sn.PHOTOS, name).replace(chr(92), '/')}') {focus.split()[0]} {focus.split()[1]}/cover"


def _ground(Wd, Ht, spec, dim=0):
    return sn.photo_bg(Wd, Ht, spec[0], spec[1], dim) if spec else ""


def _frame(Wd, Ht, ground, lights_dy, *middle):
    return "".join([ground, stars(Wd, Ht), lights_top(Wd, dy=lights_dy, center=False), *middle, gift_pile(Ht, Wd), footer_strip(Ht, Wd)])


# 1 ── IT'S HAPPENING ─────────────────────────────────────────────────────────────────────────────
def happening():
    Wd, Ht = SIZES["feed"]
    shadow = "box-shadow:0 14px 34px rgba(0,0,0,.55);border:5px solid #fff;border-radius:26px;overflow:hidden;box-sizing:border-box;background:#111"
    cards = []
    for i, (x, y, rot) in enumerate(((168, 654, -8), (404, 668, 1), (640, 650, 8))):
        src = ("file:///" + CAR_THUMBS[i].replace(chr(92), "/")) if i < len(CAR_THUMBS) else ""
        inner = (f'<img src="{src}" style="position:absolute;left:-12px;top:-12px;width:calc(100% + 24px);height:calc(100% + 24px);object-fit:cover;filter:blur(9px)">' if src else "") + (
            '<div style="position:absolute;inset:0;background:rgba(0,0,0,.35)"></div>'
            '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:NF;font-weight:700;'
            'font-size:190px;color:#fff;letter-spacing:-0.02em;line-height:1">?</div>')
        cards.append(_box(x, y, 272, 340, inner, shadow + f";transform:rotate({rot}deg)", z=11 + i))
    return Wd, Ht, _frame(Wd, Ht, "", 0, title(k=.42, dy=-10, deco=False),
        line("IT'S", 440, 200, bold=True), line("HAPPENING.", 574, 960, bold=True),
        *cards, link_pill(1062, "SWIPE FOR THE REVEAL", w=560))


# 2 ── THE CAUSE ──────────────────────────────────────────────────────────────────────────────────
def cause():
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, _ground(Wd, Ht, CAR_PHOTOS["charity"]), -40,
        title(k=.3, dy=-6, deco=False),
        line("YOUR TICKET", 440, 900, bold=True), line("SUPPORTS", 575, 900, bold=True),
        line("CHILDREN'S EDUCATION", 715, 820, bold=True), line("& WELFARE", 785, 400, bold=True))


# 3 ── BLOCK YOUR CALENDAR ────────────────────────────────────────────────────────────────────────
def calendar(F=sn.FACTS):
    Wd, Ht = SIZES["feed"]
    ink, blue, tint = "#1B1B1B", "#5B6CD8", "#DCE1FF"
    hours = "".join(
        f'<div style="position:absolute;left:34px;top:{y}px;font-family:NF;font-weight:400;font-size:28px;color:#6B6B6B;letter-spacing:-0.02em">{t}</div>'
        f'<div style="position:absolute;left:150px;right:0;top:{y + 18}px;height:2px;background:#DADADA"></div>'
        for t, y in (("4 PM", 112), ("5 PM", 200), ("6 PM", 288)))
    event = _box(150, 130, 760, 300,
        f'<div style="font-family:NF;font-weight:700;font-size:46px;line-height:1;color:#2F3B9E;letter-spacing:-0.02em;margin:26px 0 0 26px">STARRY NIGHT 3.0</div>'
        f'<div style="font-family:NF;font-weight:400;font-size:26px;line-height:1.1;color:#4A4F7A;letter-spacing:-0.02em;margin:12px 0 0 26px">{F["venue"]}</div>'
        f'<div style="font-family:NF;font-weight:700;font-size:34px;line-height:1;color:{blue};letter-spacing:-0.02em;margin:16px 0 0 26px">{F["time"]}</div>',
        f"background:{tint};border-left:7px solid {blue};border-radius:10px 0 0 0;box-sizing:border-box", z=3)
    card = _box(70, 672, 940, 390,
        f'<div style="position:absolute;left:34px;top:30px;font-family:NF;font-weight:700;font-size:40px;color:{ink};letter-spacing:-0.02em">MON, 28 DEC 2026</div>{hours}{event}',
        "background:#fff;border:3px solid #C9A24B;border-radius:34px;overflow:hidden;box-sizing:border-box", z=14)
    rings = img("candy_cane.png", 640, 622, h=100, rot=0, z=16) + img("candy_cane.png", 820, 622, h=100, rot=0, z=16)
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.3, dy=-6, deco=False),
        line("BLOCK YOUR", 352, 800, bold=True), line("CALENDAR", 458, 700, bold=True),
        line("THREE DAYS AFTER CHRISTMAS", 536, 700), line("THREE DAYS BEFORE NEW YEAR'S EVE", 582, 860),
        card, rings)


# 4 ── THE VENUE ──────────────────────────────────────────────────────────────────────────────────
MAP = "file:///" + os.path.join(sn.ROOT, "engine", "assets", "disco_diwali", "map_60_chowringhee.jpg").replace(chr(92), "/")


def location(F=sn.FACTS):
    """The venue slide. The map is the Disco Diwali carousel's own card (same venue, owner's instruction 2026-12-07)."""
    Wd, Ht = SIZES["feed"]
    mp = _box(110, 292, 860, 405,
        f'<img src="{MAP}" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover">',
        "border:5px solid #fff;border-radius:30px;overflow:hidden;box-sizing:border-box;box-shadow:0 14px 34px rgba(0,0,0,.55);transform:rotate(-3deg)", z=14)
    return Wd, Ht, _frame(Wd, Ht, _ground(Wd, Ht, CAR_PHOTOS["location"], .45), -40,
        title(k=.3, dy=-6, deco=False), mp,
        line("60, CHOWRINGHEE", 775, 860, bold=True), line("BANQUETS", 872, 560, bold=True),
        line("60, CHOWRINGHEE ROAD, BISHOP LEFROY RD,", 944, 780), line("KOLKATA, WEST BENGAL 700020", 984, 520),
        line("ON THE ROOFTOP", 1044, 380, bold=True))


def wa_details(F=sn.FACTS):
    """WhatsApp 'when and where' poster (Disco Diwali reference: weekday, huge date, time, map card, venue, address, rooftop),
    in the Starry Night kit: black ground, the bare lockup on top, the map card from the Disco Diwali carousel."""
    Wd, Ht = SIZES["feed"]
    mp = _box(250, 560, 580, 272,
        f'<img src="{MAP}" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover">',
        "border:5px solid #fff;border-radius:28px;overflow:hidden;box-sizing:border-box;box-shadow:0 14px 34px rgba(0,0,0,.55);transform:rotate(-3deg)", z=14)
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.34, dy=-4, deco=False),
        line("MONDAY", 368, 280), line("28 DECEMBER", 446, 840, bold=True),
        line(f"2026  \u00b7  {F['time']}", 518, 580, bold=True), mp,
        line("60, CHOWRINGHEE", 902, 740, bold=True), line("BANQUETS", 978, 490, bold=True),
        line("ON THE ROOFTOP", 1056, 350, bold=True))


def story_details(F=sn.FACTS):
    """Story with the details in: the teaser story plus weekday and date, time and venue between the title and the
    link pill (the band ~1420-1680 stays clear for Instagram's link sticker). 'Ticket sales open soon' stays."""
    Wd, Ht = SIZES["story"]
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=170, k=1.0),
        line("MONDAY, 28 DECEMBER", 1068, 880, bold=True),
        line(f"2026  \u00b7  {F['time']}", 1141, 660, bold=True),
        line(F["venue"], 1206, 880),
        line(F["soon"], 1290, 620, bold=True),
        link_pill(1376), gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])

THEME = {"name": ("WINTER", "WHIMSICAL"), "photo": None}   # photo: (file in sn.PHOTOS, "cx% cy%" focus) or None; never committed


def theme_launch(T=None, F=None, dress=None):
    """THEME LAUNCH poster (owner, 2026-12-08), from a red Christmas 'snow-globe' inspo: the photo in a tilted round window on
    the left (gold keyline and glow), the theme name on the right, the event details along the bottom. ADAPTATIONS: red argyle ground -> the owner's black + stars; script title ->
    NeutralFace (the only face); the inspo's gingerbread man, cats and ribbon are not in the kit, not redrawn."""
    T = T or THEME
    F = dict(F or sn.FACTS, weekday="MONDAY")
    Wd, Ht = SIZES["feed"]; d, px, top, R = 570, 22, 336, 846          # R: centre x of the right column
    ph = T["photo"]
    if not ph:
        raise ValueError("theme_dress / theme_launch need a photo: set sn_carousel.GROUP['photo'] or THEME['photo'] = (file in photos/, 'cx% cy%')")
    a, b = T["name"]
    L = lambda *x, **k: line(*x, cx=R, **k)
    if dress:
        frame = sn.stamp(os.path.join(sn.PHOTOS, ph[0]), 540, 640, 570, 410, -3, focus="50% 32%", pad=46, z=10, paper="#FFFFFF")
        return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.3, dy=-2, deco=False),
            line(f"{a} {b} EDITION", 326, 520, bold=True), frame,
            line("DRESS CODE", 978, 270, bold=True),
            line(dress, 1048, 520, bold=True).replace("RED", '<span style="color:#FF3B3B">RED</span>', 1))   # RED in red, the rest white
    src = "file:///" + os.path.join(sn.PHOTOS, ph[0]).replace(chr(92), "/")
    inner = (f'<img src="{src}" style="position:absolute;left:50%;top:50%;width:{ph[2] if len(ph) > 2 else 150}%;height:auto;'
             f'transform:translate(-{ph[1].split()[0]},-{ph[1].split()[1]})">')
    ring = _box(px, top, d, d, inner,
        "border-radius:50%;overflow:hidden;box-sizing:border-box;border:7px solid #C9A24B;background:#111;transform:rotate(-7deg);"
        "box-shadow:0 0 0 12px rgba(201,162,75,.18),0 0 70px 14px rgba(255,214,120,.28)", z=10)
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.3, dy=-2, deco=False),
        ring, img("candy_cane.png", 650, 395, h=110, rot=-18, z=11),
        img("holly.png", 650, 790, w=110, rot=-10, z=11), img("holly.png", 905, 780, w=115, rot=12, z=11, flip=True),
        L(a, 552, 270, bold=True), L(b, 636, 390, bold=True), L("EDITION", 716, 240, bold=True),
        line(f"{F['weekday']}, 28 DECEMBER  \u00b7  {F['time']}", 984, 740, bold=True),
        line(F["venue_short"], 1028, 560), line("ROOFTOP, UNDER THE SKY", 1068, 440, bold=True))


GROUP = {"name": ("WINTER", "WHIMSICAL"), "photo": None}


def theme_dress():
    """theme_launch with a group photo and the dress code line (owner, 2026-12-08)."""
    return theme_launch(GROUP, dress="RED & WHITE")

def story_early_sold(F=sn.FACTS, label="EARLY BIRD", label_cy=None, details=True, label_w=560, dy=0):
    """Story: the owner's 'SOLD OUT' sash (kit/sold_out_banner.png, 2026-12-08) across the early-bird story. No price is shown: none has been given.
    The logo is shrunk and lifted so the sash, which is thick, lands below it, and every line sits below the sash (it used to cover the 'EA' of EARLY BIRD
    and the foot of the logo). That leaves about 1600 to 1680 clear, so put Instagram's link sticker on the gifts or leave it off."""
    Wd, Ht = SIZES["story"]
    if label_cy is None:      # the default EARLY BIRD story: every line below the sash (main's fix, covered by test_starry_night)
        return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=36, k=.7, deco=False),
            img("sold_out_banner.png", -30, 580, w=1140, z=40, extra="filter:drop-shadow(0 14px 0 rgba(0,0,0,.5));"),
            line(label, 1345, label_w, bold=True),
            line("MONDAY, 28 DECEMBER", 1432, 800, bold=True),
            line(F["time"], 1490, 340, bold=True),
            line(F["venue_short"], 1540, 600),
            gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=100, k=.85, deco=False),
        img("sold_out_banner.png", -30, 572, w=1140, z=40, extra="filter:drop-shadow(0 14px 0 rgba(0,0,0,.5));"),
        line(label, label_cy, label_w, bold=True),
        *([line("MONDAY, 28 DECEMBER", 1334 + dy, 800, bold=True), line(F["time"], 1394 + dy, 340, bold=True), line(F["venue_short"], 1450 + dy, 600)] if details else []),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])

def story_phase1_sold(F=sn.FACTS):
    """Phase 1 SOLD OUT story (owner, 2026-12-10): the early-bird sold-out layout with the owner's sash and a PHASE 1 label."""
    return story_early_sold(F, label="PHASE 1", label_cy=1250)


def phase1_sold(F=sn.FACTS, label="PHASE 1", details=True, label_w=340, dy=0):
    """Phase 1 SOLD OUT feed poster: the same sash across the lockup and the label, scaled to the 1080x1350 frame."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=-52, k=.46, deco=False),
        img("sold_out_banner.png", -30, 262, w=1140, z=40, extra="filter:drop-shadow(0 12px 0 rgba(0,0,0,.5));"),
        line(label, (960 if not details else 948) + dy, label_w, bold=True),
        *([line("MONDAY, 28 DECEMBER", 1004 + dy // 2, 540, bold=True), line(F["time"], 1045 + dy // 3, 230, bold=True), line(F["venue_short"], 1082 + dy // 5, 380)] if details else []),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])

def phase2_sold(F=sn.FACTS):
    """Phase 2 SOLD OUT feed poster (owner, 2026-12-12): the phase 1 sold-out layout with a PHASE 2 label; date, time and venue kept (owner), price and sale date left out."""
    return phase1_sold(F, label="PHASE 2")

def story_phase2_sold(F=sn.FACTS):
    return story_early_sold(F, label="PHASE 2", label_cy=1262, label_w=500, dy=22)

def surprise_sold(F=sn.FACTS):
    """SURPRISE PHASE SOLD OUT feed poster (owner, 2026-12-27): the phase sold-out layout, label SURPRISE PHASE; no price (none given)."""
    return phase1_sold(F, label="SURPRISE PHASE", label_w=560, dy=22)

def story_surprise_sold(F=sn.FACTS):
    return story_early_sold(F, label="SURPRISE PHASE", label_w=600)      # the default layout: every line below the sash

def phase3_sold(F=sn.FACTS):
    """Phase 3 SOLD OUT feed poster (owner, 2026-12-19): the phase 2 sold-out layout; the label reads LAST PHASE (owner, 2026-12-22)."""
    return phase1_sold(F, label="LAST PHASE", label_w=480)

def story_phase3_sold(F=sn.FACTS):
    return story_early_sold(F, label="LAST PHASE", label_cy=1276, label_w=560, dy=22)
sn.KINDS.update({"phase3_sold": phase3_sold, "story_phase3_sold": story_phase3_sold})


def dj_reveal(photo="dj_santa.jpg", focus="50% 40%", head="DJ REVEAL SOON", note=None, box=(520, 520)):
    """'DJ REVEAL SOON' teaser (owner, 2026-12-08): the owner's Santa-at-the-decks cut-out (kit/santa_dj.png) as the hero under the small
    lockup, the line below it. Date, time and venue sit under the line (owner: keep location details). No lineup."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.34, dy=-4, deco=False),
        sn.stamp(os.path.join(sn.PHOTOS, photo), 540, 624, box[0], box[1], -3, focus=focus, pad=34, z=10, paper="#FFFFFF"),   # owner photo, kept out of the repo like the theme photos
        line(head, 985, min(620, 56*len(head)), bold=True),
        *([line(note, 1050, 460, bold=True)] if note else
          [line("MONDAY, 28 DECEMBER  \u00b7  4 PM TO 9 PM", 1042, 620, bold=True), line("60, CHOWRINGHEE BANQUETS", 1080, 440)]))


def dj_reveal_story(photo="dj_santa.jpg", focus="50% 40%", head="DJ REVEAL SOON", note=None, box=(570, 570)):
    """Story cut of the DJ reveal poster: the same photo stamp, headline and details, with the band ~1420-1680 kept clear for Instagram's link sticker."""
    Wd, Ht = SIZES["story"]
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=20, k=.6, deco=False),
        sn.stamp(os.path.join(sn.PHOTOS, photo), 540, 872, box[0], box[1], -3, focus=focus, pad=38, z=10, paper="#FFFFFF"),
        line(head, 1299, min(780, 56*len(head)), bold=True),
        *([line(note, 1376, 520, bold=True)] if note else
          [line("MONDAY, 28 DECEMBER  \u00b7  4 PM TO 9 PM", 1370, 740, bold=True), line("60, CHOWRINGHEE BANQUETS", 1416, 540)]),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])


def diy_shades(): return dj_reveal("shades.jpg", "50% 50%", "DIY SUNGLASSES", "BLING YOUR OWN SHADES")
def diy_shades_story(): return dj_reveal_story("shades.jpg", "50% 50%", "DIY SUNGLASSES", "BLING YOUR OWN SHADES")
def pain_sim(): return dj_reveal("pain_sim.jpg", "50% 50%", "PERIOD PAIN SIMULATOR", "TRY IT BEFORE YOU JUDGE IT")
def pain_sim_story(): return dj_reveal_story("pain_sim.jpg", "50% 50%", "PERIOD PAIN SIMULATOR", "TRY IT BEFORE YOU JUDGE IT")
def cravella(): return dj_reveal("cravella.jpg", "50% 50%", "CRAVE'LLA", "SWEET ENDINGS UNDER THE STARS", (610, 414))
def cravella_story(): return dj_reveal_story("cravella.jpg", "50% 50%", "CRAVE'LLA", "SWEET ENDINGS UNDER THE STARS", (650, 441))
def _badge(photo, cx, cy, d, z=10):
    """A round brand badge placed as it is (circle-clipped, nothing redrawn), for a stall that supplies its own logo (owner, 2026-12-10)."""
    u = "file:///" + os.path.join(sn.PHOTOS, photo).replace("\\", "/")
    return (f'<div style="position:absolute;left:{cx - d // 2}px;top:{cy - d // 2}px;width:{d}px;height:{d}px;border-radius:50%;'
            f'background:url({u}) center/cover;box-shadow:0 0 0 6px #fff,0 0 46px rgba(255,214,170,.28);z-index:{z}"></div>')

def cravella_logo():
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.34, dy=-4, deco=False), _badge("cravella_logo.jpg", 540, 640, 540),
        line("CRAVE\u2019LLA", 985, 520, bold=True),
        line("SWEET ENDINGS UNDER THE STARS", 1050, 560))

def cravella_logo_story():
    Wd, Ht = SIZES["story"]
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=20, k=.6, deco=False), _badge("cravella_logo.jpg", 540, 900, 600),
        line("CRAVE\u2019LLA", 1299, 560, bold=True),
        line("SWEET ENDINGS UNDER THE STARS", 1370, 600), gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])

def badge_poster(photo, head, tag):
    """A stall's own round logo placed as supplied, its name and one line below (owner, 2026-12-10)."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.34, dy=-4, deco=False), _badge(photo, 540, 640, 540),
        line(head, 980, min(440, 60 * len(head)), bold=True), line(tag, 1054, 540))

def badge_story(photo, head, tag):
    Wd, Ht = SIZES["story"]
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=20, k=.6, deco=False), _badge(photo, 540, 900, 600),
        line(head, 1294, min(470, 62 * len(head)), bold=True), line(tag, 1376, 580), gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])

def artily(): return badge_poster("artily_logo.jpg", "ARTILY", "SIPS CRAFTED BY HAND")
def artily_story(): return badge_story("artily_logo.jpg", "ARTILY", "SIPS CRAFTED BY HAND")

def touchup(): return dj_reveal("touchup.jpg", "50% 50%", "TOUCH UP STATION", "TOP UP YOUR SPARKLE", (540, 464))
def touchup_story(): return dj_reveal_story("touchup.jpg", "50% 50%", "TOUCH UP STATION", "TOP UP YOUR SPARKLE", (600, 516))
def charm(): return dj_reveal("charm.jpg", "50% 50%", "DIY BRACELET", "STRING YOUR OWN STARS", (540, 466))
def charm_story(): return dj_reveal_story("charm.jpg", "50% 50%", "DIY BRACELET", "STRING YOUR OWN STARS", (600, 518))
def _velvet(Wd, Ht, w, top):
    """The inspo photo on a flat velvet-red ground. Its LEFT and BOTTOM edges are the canvas edge (the arm comes in from off-canvas, so the hand is
    attached to something); only its top and right edges fade into the ground (owner, 2026-12-15: 'fix the hand')."""
    h = round(w * 595 / 435)
    src = "file:///" + os.path.join(sn.PHOTOS, "santa_tray.jpg").replace("\\", "/")
    fade = "linear-gradient(180deg,transparent,#000 12%),linear-gradient(270deg,transparent,#000 18%)"
    return (f'<div style="position:absolute;inset:0;background:rgb(84,3,6);z-index:0"></div>'
            f'<img src="{src}" style="position:absolute;left:0;top:{top}px;width:{w}px;height:{h}px;z-index:1;'
            f'-webkit-mask-image:{fade};-webkit-mask-composite:source-in;mask-image:{fade};mask-composite:intersect">')

def charm_tray(story=False):
    """DIY bracelet charms (owner inspo, 2026-12-15): the gloved Santa hand presenting a tray on red velvet, a large round of real charms on the tray,
    the lockup and two lines above."""
    Wd, Ht = SIZES["story" if story else "feed"]
    if story:
        return Wd, Ht, "".join([_velvet(Wd, Ht, 900, 570), stars(Wd, Ht), lights_top(Wd), title(dy=20, k=.6, deco=False),
            line("DIY BRACELET CHARMS", 562, 900, bold=True), line("PICK A CHARM, TELL A STORY", 636, 680),
            _badge("charm_disc.jpg", 600, 945, 500), gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])
    return Wd, Ht, "".join([_velvet(Wd, Ht, 890, 250), stars(Wd, Ht), lights_top(Wd), title(k=.34, dy=-4, deco=False),
        line("DIY BRACELET CHARMS", 344, 640, bold=True), line("PICK A CHARM, TELL A STORY", 408, 520),
        _badge("charm_disc.jpg", 560, 650, 440), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def charm_tray_story(): return charm_tray(True)

def _bow(knot_y, w, z=20, bow=True):
    """A red satin bow with a ribbon running up from the knot (drawn here: the kit has no bow). Centred on the canvas; `knot_y` is the knot's centre."""
    sc = w / 600.0
    top = round(knot_y - (117 + 90) * sc)
    g = ('<defs><linearGradient id="rb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F03040"/><stop offset=".55" stop-color="#C8101F"/><stop offset="1" stop-color="#7E0610"/></linearGradient>'
         '<linearGradient id="rd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A30C18"/><stop offset="1" stop-color="#5E040C"/></linearGradient></defs>')
    L = ('M300 110 C250 20 110 0 70 60 C40 110 130 150 300 118 Z')
    R = ('M300 110 C350 20 490 0 530 60 C560 110 470 150 300 118 Z')
    li = 'M300 112 C240 62 150 46 108 76 C150 112 230 118 300 114 Z'
    ri = 'M300 112 C360 62 450 46 492 76 C450 112 370 118 300 114 Z'
    tl = 'M285 120 C255 160 210 200 156 232 L176 254 L204 238 L214 258 C252 230 286 190 306 130 Z'
    tr = 'M315 120 C345 160 390 200 444 232 L424 254 L396 238 L386 258 C348 230 314 190 294 130 Z'
    body = (f'<rect x="272" y="-90" width="56" height="196" fill="url(#rb)"/><path d="{tl}" fill="url(#rd)"/><path d="{tr}" fill="url(#rd)"/>'
            f'<path d="{L}" fill="url(#rb)"/><path d="{R}" fill="url(#rb)"/><path d="{li}" fill="url(#rd)" opacity=".7"/><path d="{ri}" fill="url(#rd)" opacity=".7"/>'
            '<rect x="268" y="90" width="64" height="54" rx="14" fill="url(#rb)"/>'
            '<path d="M120 62 C170 30 240 38 280 68" stroke="#fff" stroke-opacity=".35" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M480 62 C430 30 360 38 320 68" stroke="#fff" stroke-opacity=".35" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M284 -80 L284 90" stroke="#fff" stroke-opacity=".28" stroke-width="3"/>')
    if not bow:     # owner: 'remove the bow' -- the ribbon alone is the hanger
        body = ('<rect x="280" y="-90" width="40" height="210" fill="url(#rb)"/><path d="M292 -80 L292 110" stroke="#fff" stroke-opacity=".28" stroke-width="3"/>')
    return (f'<svg viewBox="0 -90 600 350" style="position:absolute;left:{540 - w // 2}px;top:{top}px;width:{w}px;height:{round(350 * sc)}px;z-index:{z};'
            f'filter:drop-shadow(0 10px 14px rgba(0,0,0,.45))" xmlns="http://www.w3.org/2000/svg">{g}{body}</svg>')

def _snow(cx, cy, d, z, n=70, seed=7):
    """Snowfall inside the glass: soft white flakes of mixed size, clipped to the circle, over the photo and under the glints."""
    import random
    rnd = random.Random(seed); r = d // 2; fl = []
    for _ in range(n):
        sz = rnd.choice([3, 4, 5, 6, 8, 10, 14]); x = rnd.uniform(0, d - sz); y = rnd.uniform(0, d - sz)
        fl.append(f'<i style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{sz}px;height:{sz}px;border-radius:50%;background:#fff;opacity:{rnd.uniform(.55, .95):.2f};filter:blur({0 if sz < 6 else 1}px);box-shadow:0 0 {sz}px rgba(255,255,255,.7)"></i>')
    return (f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;z-index:{z + 1};pointer-events:none">' + "".join(fl) + '</div>')

def _bauble(cx, cy, d, photo, z=10, alpha=1.0, cap=True, snow=False):
    """A glass ornament with a real photo inside it (drawn here): silver cap, sheen and rim light over the photo."""
    u = ("file:///" + os.path.join(sn.PHOTOS, photo).replace("\\", "/")) if photo else ""
    r = d // 2
    inner = round(d * .92)
    cap_w = round(d * .17)
    return "".join([
        "" if not cap else f'<div style="position:absolute;left:{cx - cap_w // 2}px;top:{cy - r - round(cap_w * .55)}px;width:{cap_w}px;height:{round(cap_w * .62)}px;border-radius:8px 8px 4px 4px;'
        f'background:linear-gradient(90deg,#8E949B,#F4F6F8 35%,#B7BDC4 60%,#6E747B);z-index:{z + 2};box-shadow:0 4px 8px rgba(0,0,0,.4)"></div>',
        f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;z-index:{z};'
        f'background:rgba(255,255,255,.07);border:3px solid rgba(255,255,255,.6);box-sizing:border-box;box-shadow:0 0 70px rgba(255,200,190,.22),0 22px 40px rgba(0,0,0,.4)"></div>',
        f'<div style="position:absolute;left:{cx - inner // 2}px;top:{cy - inner // 2}px;width:{inner}px;height:{inner}px;border-radius:50%;z-index:{z + 1};'
        f'background:url({u}) center/cover;opacity:{alpha};box-sizing:border-box;border:6px solid #fff;box-shadow:0 14px 34px rgba(0,0,0,.65),0 0 0 2px rgba(0,0,0,.35)"></div>',
        f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;z-index:{z + 1};'
        f'background:radial-gradient(circle at 28% 20%,rgba(255,255,255,.5) 0,transparent 9%),radial-gradient(circle at 76% 82%,rgba(255,255,255,.3) 0,transparent 6%)"></div>'] + ([_snow(cx, cy, round(d * .92), z)] if snow else []))   # two small glints only: the photo stays fully opaque

def _red(Wd, Ht, photo=None, opacity=.4, black=False):
    """The red ground; with `photo`, a real photo laid over it at `opacity` (owner, 2026-12-15: the centre image becomes the background, made transparent)."""
    base = '<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse at 50% 46%,#B30E1C 0,#8B0A14 45%,#4A0309 100%)"></div>'
    if black:
        base = '<div style="position:absolute;inset:0;z-index:0;background:#000"></div>'
    if not photo:
        return base
    u = "file:///" + os.path.join(sn.PHOTOS, photo).replace("\\", "/")
    return base + f'<img src="{u}" style="position:absolute;left:0;top:0;width:{Wd}px;height:{Ht}px;object-fit:cover;object-position:50% 55%;opacity:{opacity};z-index:0">'

def ornament_poster(story, bg, inner, head, tag, head_w=700, tag_w=520, sh=700, st=520, extra=None, ribbon=True):
    """The ornament layout (owner, 2026-12-15): black ground, a transparent photo over it, the ribbon behind the lockup, a glass ornament with an
    opaque photo at its centre, then the headline and one line. `sh`/`st` are the story widths. `extra` is an optional bold line between the
    headline and the one-liner; with it the feed ornament rises 18px and the three lines tighten so they still clear the candy-cane pile."""
    Wd, Ht = SIZES["story" if story else "feed"]
    if story:
        lines = ([line(head, 1470, sh, bold=True), line(extra, 1546, 470, bold=True), line(tag, 1614, st)] if extra
                 else [line(head, 1480, sh, bold=True), line(tag, 1552, st)])
        return Wd, Ht, "".join([_red(Wd, Ht, bg, .42, black=True), stars(Wd, Ht), lights_top(Wd, center=False), title(dy=20, k=.6, deco=False), (_bow(672, 640, z=6, bow=False) if ribbon else ''),
            _bauble(540, 1065, 720, inner), *lines, gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])
    up = 18 if extra else 0
    lines = ([line(head, 984, round(head_w * .9), bold=True), line(extra, 1046, 330, bold=True), line(tag, 1090, round(tag_w * .84))] if extra
             else [line(head, 1022, head_w, bold=True), line(tag, 1080, tag_w)])
    return Wd, Ht, "".join([_red(Wd, Ht, bg, .42, black=True), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False), (_bow(380 - up, 480, z=6, bow=False) if ribbon else ''),
        _bauble(540, 690 - up, 570, inner), *lines, gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def charm_bauble(story=False):
    """DIY bracelet charms on the ornament layout."""
    return ornament_bigtext(story, "charm.jpg", "charm_disc.jpg", "DIY BRACELET CHARMS", "PICK A CHARM, TELL A STORY")

def nandu_bauble(story=False):
    """Nandu Ji on the ornament layout (owner, 2026-12-15: 'similarly make for nanduji')."""
    return ornament_bigtext(story, "nandu.jpg", "nandu.jpg", "NANDU JI", "KEEPING AN EYE ON THE FUN", extra="ON THE HOUSE", up=22)

def nandu_bauble_story(): return nandu_bauble(True)

def charm_bauble_story(): return charm_bauble(True)

def dj_nandu(): return dj_reveal("nandu.jpg", "50% 45%", "NANDU JI", "KEEPING AN EYE ON THE FUN")
def dj_nandu_story(): return dj_reveal_story("nandu.jpg", "50% 45%", "NANDU JI", "KEEPING AN EYE ON THE FUN")

def _gossip(Wd, Ht, y1, y2, w1, w2, story):
    """'Gossip' flash-screen teaser (owner, 2026-12-10): a black screen, one glowing yellow lowercase title and a white italic sign-off, in the manner of a TV title card.
    The yellow line carries the event name, so the lockup is left out; lights, stars, candy-cane pile and footer strip stay."""
    eina = "file:///" + os.path.join(sn.FONTS, "Eina01-Regular.ttf").replace("\\", "/")
    css = f"<style>@font-face{{font-family:'EN';src:url('{eina}')}}</style>"
    glow = "color:#FFD21E;text-shadow:0 0 6px rgba(255,200,0,.9),0 0 22px rgba(255,190,0,.55),0 0 54px rgba(255,170,0,.35);"
    yel = (f'<div class="fit" data-w="{w1}" data-cy="{y1}" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
           f'font-family:EN;font-weight:400;{glow}white-space:nowrap;line-height:1;z-index:12">spotted: starry night 3.0</div>')
    sig = (f'<div class="fit" data-w="{w2}" data-cy="{y2}" style="position:absolute;left:{540 - sn.W // 2}px;width:{sn.W}px;text-align:center;'
           f'font-family:NF;font-weight:700;font-style:italic;color:#fff;white-space:nowrap;line-height:1;z-index:12">You know you\u2019ll be there. XOXO...</div>')
    parts = [css, stars(Wd, Ht), lights_top(Wd), yel, sig]
    return Wd, Ht, "".join(parts + ([gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)] if story else [gift_pile(Ht, Wd), footer_strip(Ht, Wd)]))

def gossip(): return _gossip(*SIZES["feed"], 610, 705, 900, 520, False)
def gossip_story(): return _gossip(*SIZES["story"], 880, 990, 900, 520, True)

# the stall posters on the ornament layout (owner, 2026-12-15): one photo, one headline, one line each
_ORN = {"pain_orn": ("pain_sim.jpg", "pain_sim.jpg", "PERIOD PAIN SIMULATOR", "TRY IT BEFORE YOU JUDGE IT", 520, 520, 880, 680),
        "gossip_orn": (None, "gossip_disc.jpg", "GOSSIP GIRL", "SPOTTED: YOU, HAVING A GREAT TIME", 440, 540, 600, 760),
        "shades_orn": ("shades.jpg", "shades.jpg", "DIY SUNGLASSES", "BLING YOUR OWN SHADES", 540, 480, 780, 640),
        "smores_orn": ("smores.jpg", "smores.jpg", "S'MORES STATION", "YOU'LL WANT S'MORE", 560, 480, 820, 640),
        "booth_orn": ("photobooth.jpg", "photobooth.jpg", "PHOTOBOOTH", "STRIKE A POSE, KEEP THE STRIP", 520, 600, 760, 700),
        "matcha_orn": ("matcha.jpg", "matcha_disc.jpg", "MATCHA", "WHISK UP SOME MAGIC", 340, 520, 440, 640),
        "tiramisu_orn": ("tiramisu.jpg", "tiramisu_disc.jpg", "TIRAMISU", "A PICK-ME-UP UNDER THE STARS", 380, 560, 480, 700),
        "cookie_orn": ("cookie.jpg", "cookie_disc.jpg", "COOKIE TIN", "TRIPLE CHOCOLATE STRAWBERRY", 420, 600, 560, 720),
        "hoodie_orn": ("hoodie.jpg", "hoodie_disc.jpg", "CUSTOM MERCH", "HOODIES + TSHIRTS, MADE FOR YOU", 520, 600, 640, 720),
        "mirror_orn": ("mirror_tree.jpg", "mirror_tree_disc.jpg", "TOUCH UP STATION", "TOP UP YOUR SPARKLE", 560, 460, 820, 600)}
_NO_RIBBON = {"hoodie_orn"}  # owner asked for the merch poster without the ribbon (2026-12-17)
def text_poster(story, bg, head, tag):
    """Text-first variant of the ornament family (owner, 2026-12-17: no bulb, 'main focus on the text'): the photo as a dimmed ground, the
    headline split over two huge lines, the one-liner under it. No ornament, cap or ribbon."""
    Wd, Ht = SIZES["story" if story else "feed"]
    a, b = head.split(" ", 1)
    y0, gap, w1, wt, yt = (700, 230, 900, 780, 1170) if story else (470, 210, 860, 760, 900)
    return Wd, Ht, "".join([_red(Wd, Ht, bg, .6, black=True), stars(Wd, Ht), lights_top(Wd, center=False), title(dy=20, k=.6, deco=False) if story else title(k=.34, dy=-4, deco=False),
        line(a, y0, w1, bold=True), line(b, y0 + gap, w1, bold=True), line(tag, yt, wt),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52) if story else footer_strip(Ht, Wd)])
def ornament_bigtext(story, bg, inner, head, tag, extra=None, up=0, tag_bold=False, bgo=.42):
    """THE ornament layout (owner, 2026-12-17, applied to every stall poster): glass circle with the photo and snow inside it, no cap and no ribbon,
    the headline set big below it and one line under that. `extra` is an optional bold line between them (Nandu Ji's 'ON THE HOUSE')."""
    Wd, Ht = SIZES["story" if story else "feed"]
    hw = min(880 if not story else 960, 78 * len(head)); tw = min(680 if not story else 760, 24 * len(tag))
    two = tag.split('|') if '|' in tag else None   # a one-liner set as two bold lines (owner, 2026-12-17: 'bold and visible')
    if story:
        c = _bauble(540, 1000 - up, 720, inner, cap=False, snow=True); t, f = title(dy=20, k=.6, deco=False), footer_strip(Ht, Wd, bottom=52)
        ys = (1520, 1572, 1624) if two and len(two) == 3 else (1530, 1584)
        lines = ([line(head, 1405, round(hw * .9), bold=True), line(extra, 1492, 580, bold=True), line(tag, 1566, round(tw * .9))] if extra else
                 [line(head, 1440, hw, bold=True)] + [line(r, y, round(30 * len(r)), bold=True) for r, y in zip(two, ys)] if two else [line(head, 1445, hw, bold=True), line(tag, 1545, tw)])
    else:
        if two and len(two) == 3: up = max(up, 28)    # three bold rows: lift the circle so they clear the candy-cane pile
        c = _bauble(540, 625 - up, 560, inner, cap=False, snow=True); t, f = title(k=.34, dy=-4, deco=False), footer_strip(Ht, Wd)
        lines = ([line(head, 938, round(hw * .86), bold=True), line(extra, 1012, 460, bold=True), line(tag, 1078, round(tw * .8))] if extra else
                 [line(head, 910, min(hw, 480), bold=True)] + [line(r, y, round(22 * len(r)), bold=True) for r, y in zip(two, (993, 1040, 1087))] if two and len(two) == 3 else
                 [line(head, 942, hw if len(head) > 12 else (700 if len(head) > 9 else (470 if len(head) > 6 else 340)), bold=True), line(two[0], 1026, round(26.4 * len(two[0])), bold=True), line(two[1], 1068, round(26.4 * len(two[1])), bold=True)] if two else [line(head, 975, hw, bold=True), line(tag, 1062, tw)])
    return Wd, Ht, "".join([_red(Wd, Ht, bg, bgo, black=True), stars(Wd, Ht), lights_top(Wd, center=False), t, c, *lines, gift_pile(Ht, Wd), f])
_BIG_TEXT = set(_ORN)
def _orn(k, story):
    if k in _BIG_TEXT: return ornament_bigtext(story, _ORN[k][0], _ORN[k][1], _ORN[k][2], _ORN[k][3])
    bg, inner, h, t, hw, tw, sh, st = _ORN[k]
    return ornament_poster(story, bg, inner, h, t, hw, tw, sh, st, ribbon=k not in _NO_RIBBON)
def _reg_orn():
    for k in _ORN:
        sn.KINDS[k] = (lambda k=k: _orn(k, False)); sn.KINDS[k + "_story"] = (lambda k=k: _orn(k, True))

# ── Period Pain Simulator carousel (owner, 2026-12-17) ───────────────────────────────────────────────
def pain_car1():
    """Slide 1, the hook: 'WHAT IF YOU COULD FEEL THE CRAMPS?' on a black ground with a deep red glow, 'CRAMPS?' huge in candy red on a gold starburst."""
    Wd, Ht = SIZES["feed"]
    red = 'style="color:#FF3B45;text-shadow:0 0 38px rgba(255,59,69,.75),0 0 90px rgba(255,59,69,.45)"'
    return Wd, Ht, "".join(['<div style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 85% 55% at 50% 50%,#6B0F1C 0,#2A050B 48%,#000 82%)"></div>', stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        img("starburst_gold.png", 560, 800, w=430, rot=-8, z=4, opacity=.95),
        line("WHAT IF YOU", 410, 560, bold=True), line("COULD FEEL THE", 500, 760, bold=True),
        line("", 700, 960, bold=True, z=14, rich=f'<span {red}>CRAMPS?</span>'),
        line("SWIPE TO TRY IT", 975, 400, cx=330), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def pain_car2():
    """Slide 2: the Period Pain Simulator ornament poster with its one-liner swapped."""
    return ornament_bigtext(False, "pain_sim.jpg", "pain_sim.jpg", "PERIOD PAIN SIMULATOR", "A LITTLE PAIN,|A LOT MORE PERSPECTIVE")
sn.KINDS.update({"pain_car1": pain_car1, "pain_car2": pain_car2})

# ── Hot Chocolate Station by Artily carousel (owner, 2026-12-17) ─────────────────────────────────────
def _hc_ground(Wd, top=380, h=620):
    return ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
            f'<div style="position:absolute;left:0;top:{top}px;width:1080px;height:{h}px;background:radial-gradient(ellipse at 50% 50%,rgba(200,110,50,.50) 0,rgba(200,110,50,.14) 48%,transparent 72%);z-index:1"></div>')

def hc_car1():
    """Slide 1, the hook: 'YOUR PERSONAL CUP OF COMFORT.' on black with a cocoa glow, 'COMFORT.' huge in warm cream. The brand is held back for slide 3 (the reveal)."""
    Wd, Ht = SIZES["feed"]
    warm = 'style="color:#FFD7A3;text-shadow:0 0 36px rgba(255,170,90,.8),0 0 90px rgba(255,150,70,.45)"'
    return Wd, Ht, "".join([_hc_ground(Wd, 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("YOUR PERSONAL CUP OF", 545, 860, bold=True),
        line("", 725, 960, bold=True, z=14, rich=f'<span {warm}>COMFORT.</span>'),
        line("SWIPE TO TRY IT", 910, 380), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def hc_car3():
    """Slide 3, the reveal: the stall is by Artily. Their own round badge, placed as supplied."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([_hc_ground(Wd, 400, 700), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        _badge("artily_logo.jpg", 540, 660, 480), line("BY ARTILY", 1000, 560, bold=True),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def hc_car2():
    """Slide 2: the ornament layout with the owner's hot chocolate photo (ground + inside the glass)."""
    return ornament_bigtext(False, "hotchoc.jpg", "hotchoc_disc.jpg", "HOT CHOCOLATE STATION", "COLD HANDS, WARM HEARTS,|ENDLESS CHOCOLATE.")
sn.KINDS.update({"hc_car1": hc_car1, "hc_car2": hc_car2, "hc_car3": hc_car3})

# ── Borough Market by Rever Cafe carousel (owner, 2026-12-17) ────────────────────────────────────────
def _card(photo, cx, cy, side, z=10):
    """A brand tile placed as supplied (not circle-clipped: Rever's wordmark runs edge to edge), rounded, white edge."""
    u = "file:///" + os.path.join(sn.PHOTOS, photo).replace("\\", "/")
    return (f'<div style="position:absolute;left:{cx - side // 2}px;top:{cy - side // 2}px;width:{side}px;height:{side}px;border-radius:38px;'
            f'background:url({u}) center/cover;box-shadow:0 0 0 6px #fff,0 0 60px rgba(255,60,60,.35);z-index:{z}"></div>')

def _bm_ground(top=380, h=640):
    return ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
            f'<div style="position:absolute;left:0;top:{top}px;width:1080px;height:{h}px;background:radial-gradient(ellipse at 50% 50%,rgba(230,40,50,.42) 0,rgba(230,40,50,.12) 48%,transparent 72%);z-index:1"></div>')

def bm_car1():
    """Slide 1, the hook: 'A LITTLE LONDON, RIGHT HERE.' on black with a red glow, 'LONDON,' huge."""
    Wd, Ht = SIZES["feed"]
    red = 'style="color:#FF3B45;text-shadow:0 0 38px rgba(255,59,69,.75),0 0 90px rgba(255,59,69,.45)"'
    return Wd, Ht, "".join([_bm_ground(430, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("A LITTLE", 470, 520, bold=True), line("", 650, 960, bold=True, z=14, rich=f'<span {red}>LONDON,</span>'),
        line("RIGHT HERE.", 835, 720, bold=True), line("SWIPE TO EXPLORE", 950, 400),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def bm_car2():
    """Slide 2: the ornament layout with the owner's chocolate-dipped strawberry photo."""
    return ornament_bigtext(False, "strawberry.jpg", "strawberry.jpg", "BOROUGH MARKET", "YOUR FAVOURITE FOOD FINDS,|ALL IN ONE PLACE.")

def bm_car3():
    """Slide 3, the reveal: by Rever. The owner's tile, as supplied."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([_bm_ground(400, 700), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        _card("rever.jpg", 540, 640, 520), line("BY REVER", 1000, 520, bold=True), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
sn.KINDS.update({"bm_car1": bm_car1, "bm_car2": bm_car2, "bm_car3": bm_car3})

# ── S'mores station by Artily carousel (owner, 2026-12-17) ───────────────────────────────────────────
def sm_car1():
    """Slide 1, the hook: "LET'S GET A LITTLE TOASTY." on black with an ember glow, 'TOASTY.' huge."""
    Wd, Ht = SIZES["feed"]
    fire = 'style="color:#FF9A3C;text-shadow:0 0 36px rgba(255,140,40,.85),0 0 90px rgba(255,110,20,.5)"'
    ground = ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div><div style="position:absolute;left:0;top:430px;width:1080px;height:620px;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(255,110,20,.45) 0,rgba(255,110,20,.13) 48%,transparent 72%);z-index:1"></div>')
    return Wd, Ht, "".join([ground, stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("LET\u2019S GET A LITTLE", 520, 860, bold=True), line("", 700, 960, bold=True, z=14, rich=f'<span {fire}>TOASTY.</span>'),
        line("SWIPE TO TRY IT", 885, 380), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def sm_car2():
    """Slide 2: the ornament layout with the owner's s'mores fire-bowl photo."""
    return ornament_bigtext(False, "smores.jpg", "smores.jpg", "S\u2019MORES", "TOASTED MARSHMALLOWS.|ZERO REGRETS.")
sn.KINDS.update({"sm_car1": sm_car1, "sm_car2": sm_car2, "sm_car3": hc_car3})

# ── Photobooth carousel (owner, 2026-12-17) ──────────────────────────────────────────────────────────
def pb_car1():
    """Slide 1, the hook: 'PROOF THAT WE WERE HERE.' on black with a flash-lavender glow, 'HERE.' huge."""
    Wd, Ht = SIZES["feed"]
    flash = 'style="color:#E4D9FF;text-shadow:0 0 36px rgba(170,140,255,.9),0 0 90px rgba(150,120,255,.55)"'
    ground = ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div><div style="position:absolute;left:0;top:430px;width:1080px;height:620px;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(150,110,255,.42) 0,rgba(150,110,255,.12) 48%,transparent 72%);z-index:1"></div>')
    return Wd, Ht, "".join([ground, stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("PROOF THAT WE WERE", 520, 860, bold=True), line("", 690, 800, bold=True, z=14, rich=f'<span {flash}>HERE.</span>'),
        line("SWIPE TO SEE", 870, 340), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def pb_car2():
    """Slide 2: the ornament layout with the owner's photobooth-strip photo."""
    return ornament_bigtext(False, "photobooth.jpg", "photobooth.jpg", "PHOTOBOOTH", "BAD POSES, GOOD MEMORIES,|UNLIMITED RETAKES.", bgo=.2)
sn.KINDS.update({"pb_car1": pb_car1, "pb_car2": pb_car2})

# ── Nandu Ji carousel (owner, 2026-12-17) ────────────────────────────────────────────────────────────
def nj_car1():
    """Slide 1, the hook: "IT'S ABOUT TO GET SPICY." on black with a chilli-red glow, 'SPICY.' huge."""
    Wd, Ht = SIZES["feed"]
    chilli = 'style="color:#FF4A2E;text-shadow:0 0 36px rgba(255,70,40,.85),0 0 90px rgba(255,50,20,.5)"'
    ground = ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div><div style="position:absolute;left:0;top:430px;width:1080px;height:620px;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(255,60,30,.42) 0,rgba(255,60,30,.12) 48%,transparent 72%);z-index:1"></div>')
    return Wd, Ht, "".join([ground, stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("IT\u2019S ABOUT TO GET", 520, 860, bold=True), line("", 700, 940, bold=True, z=14, rich=f'<span {chilli}>SPICY.</span>'),
        line("SWIPE TO SEE", 885, 340), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
sn.KINDS.update({"nj_car1": nj_car1})

# ── Gossip Girl carousel (owner, 2026-12-17) ─────────────────────────────────────────────────────────
def gg_car1():
    """Slide 1, the hook: 'XOXO. YOU KNOW YOU WANT TO.' on black, 'XOXO.' huge in the glowing yellow of the flash-screen teaser."""
    Wd, Ht = SIZES["feed"]
    yel = 'style="color:#FFE45C;text-shadow:0 0 34px rgba(255,220,40,.85),0 0 90px rgba(255,200,20,.5)"'
    ground = ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div><div style="position:absolute;left:0;top:400px;width:1080px;height:620px;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(255,210,40,.34) 0,rgba(255,210,40,.10) 48%,transparent 72%);z-index:1"></div>')
    return Wd, Ht, "".join([ground, stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("", 560, 900, bold=True, z=14, rich=f'<span {yel}>XOXO.</span>'),
        line("YOU KNOW YOU", 760, 640, bold=True), line("WANT TO.", 850, 440, bold=True), line("SWIPE TO SEE", 965, 340),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def gg_car2():
    """Slide 2: the ornament layout with the glowing 'spotted: you.' disc in the glass, on the plain black ground."""
    return ornament_bigtext(False, None, "gossip_disc.jpg", "GOSSIP GIRL", "THE ONLY PLACE WHERE EVERYONE\u2019S|THE MAIN CHARACTER.")
sn.KINDS.update({"gg_car1": gg_car1, "gg_car2": gg_car2})

# ── DIY Sunglasses carousel (owner, 2026-12-17) ──────────────────────────────────────────────────────
def ds_car1():
    """Slide 1, the hook: 'SHADE? MAKE IT YOURS.' on black with a hot-pink glow, 'SHADE?' huge."""
    Wd, Ht = SIZES["feed"]
    pink = 'style="color:#FF5CB8;text-shadow:0 0 36px rgba(255,80,180,.85),0 0 90px rgba(255,60,160,.5)"'
    ground = ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div><div style="position:absolute;left:0;top:400px;width:1080px;height:620px;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(255,80,180,.40) 0,rgba(255,80,180,.12) 48%,transparent 72%);z-index:1"></div>')
    return Wd, Ht, "".join([ground, stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("", 560, 900, bold=True, z=14, rich=f'<span {pink}>SHADE?</span>'),
        line("MAKE IT YOURS.", 770, 760, bold=True), line("SWIPE TO SEE", 900, 340),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def ds_car2():
    """Slide 2: the ornament layout with the owner's decorated-sunglasses photo."""
    return ornament_bigtext(False, "shades.jpg", "shades.jpg", "DIY SUNGLASSES", "DESIGN THE PAIR|THAT SCREAMS YOU.", bgo=.3)
sn.KINDS.update({"ds_car1": ds_car1, "ds_car2": ds_car2})

# ── Touch-up Mirror carousel (owner, 2026-12-17) ─────────────────────────────────────────────────────
def tm_car1():
    """Slide 1, the hook: 'MIRROR, MIRROR, ONE MORE CHECK.' on black with a rose-gold glow, 'CHECK.' huge."""
    Wd, Ht = SIZES["feed"]
    rose = 'style="color:#FFC9B8;text-shadow:0 0 36px rgba(255,170,150,.85),0 0 90px rgba(255,150,130,.5)"'
    ground = ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div><div style="position:absolute;left:0;top:430px;width:1080px;height:620px;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(255,170,150,.40) 0,rgba(255,170,150,.12) 48%,transparent 72%);z-index:1"></div>')
    return Wd, Ht, "".join([ground, stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("MIRROR, MIRROR, ONE MORE", 520, 900, bold=True), line("", 700, 860, bold=True, z=14, rich=f'<span {rose}>CHECK.</span>'),
        line("SWIPE TO SEE", 885, 340), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def tm_car2():
    """Slide 2: the ornament layout with the owner's tree-and-mirror photo."""
    return ornament_bigtext(False, "mirror_tree.jpg", "mirror_tree_disc.jpg", "TOUCH-UP MIRROR", "BECAUSE THE CAMERA|IS ALWAYS WATCHING.", bgo=.3)
sn.KINDS.update({"tm_car1": tm_car1, "tm_car2": tm_car2})

# ── DIY Hoodie carousel (owner, 2026-12-17) ──────────────────────────────────────────────────────────
def _glow(rgb, top=430, h=620, a=.42):
    return ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
            f'<div style="position:absolute;left:0;top:{top}px;width:1080px;height:{h}px;background:radial-gradient(ellipse at 50% 50%,rgba({rgb},{a}) 0,rgba({rgb},{a * .3:.2f}) 48%,transparent 72%);z-index:1"></div>')

def dh_car1():
    """Slide 1, the hook: 'OFF THE RACK? NEVER HEARD OF HER.' on black with an ice-blue glow, 'NEVER HEARD OF HER.' huge."""
    Wd, Ht = SIZES["feed"]
    ice = 'style="color:#8FE6FF;text-shadow:0 0 34px rgba(110,220,255,.85),0 0 90px rgba(90,200,255,.5)"'
    return Wd, Ht, "".join([_glow("110,220,255", 440), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("OFF THE RACK?", 500, 700, bold=True),
        line("", 650, 900, bold=True, z=14, rich=f'<span {ice}>NEVER HEARD</span>'), line("", 770, 600, bold=True, z=14, rich=f'<span {ice}>OF HER.</span>'),
        line("SWIPE TO SEE", 905, 340), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def dh_car2():
    """Slide 2: the ornament layout with the owner's hoodie image (a catalogue mockup, so no stall photo)."""
    return ornament_bigtext(False, "hoodie.jpg", "hoodie_disc.jpg", "DIY HOODIE", "CREATE IT.|CUSTOMISE IT.|CLAIM IT.")

def dh_car3():
    """Slide 3, the reveal: by Unbasic. The owner's logo as supplied, its black ground screened away so it sits on the glow."""
    Wd, Ht = SIZES["feed"]
    u = "file:///" + os.path.join(sn.PHOTOS, "unbasic.jpg").replace("\\", "/")
    logo = f'<img src="{u}" style="position:absolute;left:60px;top:500px;width:960px;z-index:10;mix-blend-mode:screen">'
    return Wd, Ht, "".join([_glow_ground("255,110,190", 440, 600), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("BY", 470, 150, bold=True), logo, gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
sn.KINDS.update({"dh_car1": dh_car1, "dh_car2": dh_car2, "dh_car3": dh_car3})

# ── DIY Hoodie by Unbasic carousel (owner, 2026-12-17) ───────────────────────────────────────────────
def _glow_ground(rgb, top=430, h=620):
    return ('<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
            f'<div style="position:absolute;left:0;top:{top}px;width:1080px;height:{h}px;background:radial-gradient(ellipse at 50% 50%,rgba({rgb},.40) 0,rgba({rgb},.12) 48%,transparent 72%);z-index:1"></div>')

# ── DIY Cotton Candy carousel (owner, 2026-12-17). Slide 2 waits for a real stall photo (real-assets rule). ──
_CC = 'style="color:#FFB3DC;text-shadow:0 0 34px rgba(255,120,200,.85),0 0 90px rgba(255,110,190,.5)"'

def cc_car1():
    """Slide 1, the hook: 'SUGAR, SPIN, REPEAT.' on black with a candy-pink glow, 'REPEAT.' huge."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([_glow_ground("255,120,200", 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("SUGAR, SPIN,", 520, 760, bold=True),
        line("", 700, 940, bold=True, z=14, rich=f'<span {_CC}>REPEAT.</span>'),
        line("SWIPE TO SPIN ONE", 905, 420), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

def cc_car2():
    """Slide 2: the ornament layout with the owner's cotton-candy photo."""
    return ornament_bigtext(False, "cotton.jpg", "cotton_disc.jpg", "DIY COTTON CANDY", "MAKE YOUR OWN LITTLE|CLOUD OF HAPPINESS.")

def cc_car3():
    """Slide 3, the gift: it is Christmas season, so the stall is on the house."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([_glow_ground("255,120,200", 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("SINCE IT'S CHRISTMAS SEASON,", 440, 780, bold=True), line("WE'RE KEEPING IT", 528, 640, bold=True),
        line("", 690, 960, bold=True, z=14, rich=f'<span {_CC}>ON THE</span>'), line("", 905, 960, bold=True, z=14, rich=f'<span {_CC}>HOUSE.</span>'),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
sn.KINDS.update({"cc_car1": cc_car1, "cc_car2": cc_car2, "cc_car3": cc_car3})

# ── Artily stall poster on the ornament layout (owner, 2026-12-18): the real Artily badge, 'FOOD AND BEVERAGE STALL' below ──
def artily_orn(): return ornament_bigtext(False, None, "artily_logo.jpg", "ARTILY", "FOOD AND BEVERAGE STALL")
def artily_orn_story(): return ornament_bigtext(True, None, "artily_logo.jpg", "ARTILY", "FOOD AND BEVERAGE STALL")
sn.KINDS.update({"artily_orn": artily_orn, "artily_orn_story": artily_orn_story})

# ── Artily 'frame' poster (owner, 2026-12-18): the perspective-frame layout of the supplied gig-poster reference
#    (huge stretched side numerals, a receding title, a photo window), in the Starry Night kit. The side numerals read
#    '3' and '0' (Starry Night 3.0). Palette: a candy red-orange field with ink type, so the type meets contrast on it.
def _frame_poster(name, logo, label, contain=False, story=False):
    """name=None gives the logo-only variant (owner, 2026-12-18: 'use only the logos'): no heading, the logo circle large and centred."""
    Wd, Ht = SIZES["story" if story else "feed"]
    ink = "#FFFFFF"
    if story:   # 1080x1920, type clear of Instagram's top 220 / bottom 280
        fx0, fy0, fx1, fy1 = (260, 920, 820, 1480) if name else (140, 640, 940, 1440)
    else:
        fx0, fy0, fx1, fy1 = (300, 596, 780, 1076) if name else (190, 300, 890, 1000)
    def _px(pts): return ",".join(" ".join(c + "px" for c in pt.split()) for pt in pts.split(","))
    def poly(pts, col, z=1):
        return f'<div style="position:absolute;inset:0;background:{col};clip-path:polygon({_px(pts)});z-index:{z}"></div>'
    cy = (fy0 + fy1) // 2
    field = "".join([
        poly("0 0,1080 0,1080 1350,0 1350", "#000000"),
        f'<div style="position:absolute;inset:0;z-index:3;background:radial-gradient(ellipse 600px 560px at 540px {cy}px,rgba(232,65,47,.50) 0,rgba(232,65,47,.18) 45%,transparent 72%)"></div>'])
    import random
    rnd = random.Random(11); fl = []
    for _ in range(170):   # snowfall over the whole ground: soft flakes of mixed size, a few big and blurred for depth
        sz = rnd.choice([3, 4, 5, 6, 8, 10, 14, 20]); x = rnd.uniform(0, Wd - sz); y = rnd.uniform(0, Ht - 120)
        fl.append(f'<i style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{sz}px;height:{sz}px;border-radius:50%;background:#fff;opacity:{rnd.uniform(.5, .95):.2f};'
                  f'filter:blur({0 if sz < 6 else (1 if sz < 14 else 3)}px);box-shadow:0 0 {sz}px rgba(255,255,255,.7)"></i>')
    snow = f'<div style="position:absolute;inset:0;z-index:4;pointer-events:none">{"".join(fl)}</div>'
    def tall(ch, x, y, fs, sx):
        return (f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:NF;font-weight:700;font-size:{fs}px;line-height:1;color:{ink};'
                f'transform-origin:0 0;transform:scaleX({sx});z-index:6;white-space:nowrap">{ch}</div>')
    ph = "file:///" + os.path.join(sn.PHOTOS, logo).replace("\\", "/")
    photo = (f'<div style="position:absolute;left:{fx0}px;top:{fy0}px;width:{fx1 - fx0}px;height:{fy1 - fy0}px;z-index:5;background:#000;border-radius:50%;overflow:hidden;box-shadow:0 0 0 6px #fff,0 0 70px 14px rgba(232,65,47,.75)">'
             f'<img src="{ph}" style="width:100%;height:100%;object-fit:{"contain" if contain else "cover"};object-position:50% 50%"></div>')
    head = (f'<div style="position:absolute;left:0;top:{685 if story else 418}px;width:1080px;text-align:center;font-family:NF;font-weight:700;font-size:{min(178, round(178 * 6.2 / len(name or "x")))}px;line-height:1;color:{ink};'
            f'transform-origin:50% 100%;transform:perspective(520px) rotateX(-26deg) scaleX(1.12) scaleY(1.45);z-index:6;white-space:nowrap;letter-spacing:-0.02em">{name}</div>')
    k = .42 if story else .3
    lock = title(dx=9, dy=(250 if story else 40) - 71, k=k, deco=True, z=8)
    def t(txt, cy, w, cx, bold=True):
        return line(txt, cy, w, bold=bold, rich=f'<span style="color:{ink}">{txt}</span>', cx=cx)
    info = "".join([t(label, (1535 if name else 1530) if story else (1158 if name else 1100), min(640, 27 * len(label)), 540)])
    return Wd, Ht, "".join([field, stars(Wd, Ht), snow, sn.img("lights.png", Wd - 215, -60, w=300, rot=12, z=4) + sn.img("lights.png", -85, -60, w=300, rot=-12, z=4, flip=True), photo, head if name else '',
        lock, info, (link_pill(1628) if story else ''), footer_strip(Ht, Wd, bottom=52 if story else 22)])

def artily_frame(): return _frame_poster("ARTILY", "artily_logo.jpg", "FOOD AND BEVERAGE STALL")
def artily_logo_frame(): return _frame_poster(None, "artily_logo.jpg", "FOOD AND BEVERAGE STALL")
def cravella_frame(): return _frame_poster(None, "cravella_logo.jpg", "DESSERT STALL")
def meetcute_frame(): return _frame_poster(None, "meetcute.jpg", "FOOD STALL")
def fuelup_frame(): return _frame_poster(None, "fuelup.jpg", "FOOD STALL")
def unbasic_frame(): return _frame_poster(None, "unbasic.jpg", "DIY HOODIE AND T-SHIRT STALL", contain=True)
def nandu_frame(): return _frame_poster("NANDU JI", "nandu.jpg", "FOOD STALL")
def subway_frame(): return _frame_poster("SUBWAY", "subway.jpg", "FOOD STALL")
def pizzahut_frame(): return _frame_poster("PIZZA HUT", "pizzahut.jpg", "FOOD STALL")
def rever_frame(): return _frame_poster(None, "rever.jpg", "FOOD AND DESSERT STALL")
def bombaykulfi_frame(): return _frame_poster("BOMBAY KULFI", "bombaykulfi.jpg", "DESSERT STALL")
def artadda_frame(): return _frame_poster("ART ADDA", "artadda_logo.jpg", "DIY CHARMS AND TOTE BAGS STALL")
def artadda_logo_frame(): return _frame_poster(None, "artadda_logo.jpg", "DIY CHARMS AND TOTE BAGS STALL")
def biteclub_frame(): return _frame_poster("BITE CLUB", "biteclub_logo.jpg", "FOOD STALL")
def biteclub_logo_frame(): return _frame_poster(None, "biteclub_logo.jpg", "FOOD STALL")
sn.KINDS.update({"artily_frame": artily_frame, "artily_logo_frame": artily_logo_frame, "cravella_frame": cravella_frame, "meetcute_frame": meetcute_frame, "fuelup_frame": fuelup_frame, "unbasic_frame": unbasic_frame, "nandu_frame": nandu_frame, "rever_frame": rever_frame, "subway_frame": subway_frame, "pizzahut_frame": pizzahut_frame, "bombaykulfi_frame": bombaykulfi_frame, "artadda_frame": artadda_frame, "artadda_logo_frame": artadda_logo_frame, "biteclub_frame": biteclub_frame, "biteclub_logo_frame": biteclub_logo_frame})

_FRAMES = {"artily": ("ARTILY", "artily_logo.jpg", "FOOD AND BEVERAGE STALL", False),
           "cravella": ("CRAVE'LLA", "cravella_logo.jpg", "DESSERT STALL", False), "meetcute": ("MEET CUTE", "meetcute.jpg", "FOOD STALL", False),
           "fuelup": ("FUEL UP", "fuelup.jpg", "FOOD STALL", False), "unbasic": ("UNBASIC", "unbasic.jpg", "DIY HOODIE AND T-SHIRT STALL", True),
           "rever": ("REVER", "rever.jpg", "FOOD AND DESSERT STALL", False), "subway": ("SUBWAY", "subway.jpg", "FOOD STALL", False),
           "pizzahut": ("PIZZA HUT", "pizzahut.jpg", "FOOD STALL", False),
           "bombaykulfi": ("BOMBAY KULFI", "bombaykulfi.jpg", "DESSERT STALL", False),
           "biteclub": ("BITE CLUB", "biteclub_logo.jpg", "FOOD STALL", False),
           "artadda": ("ART ADDA", "artadda_logo.jpg", "DIY CHARMS AND TOTE BAGS STALL", False),
           "shimmerpops": ("SHIMMER POPS", "shimmerpops.jpg", "NAIL ART STALL BY JG", False)}
_STALLS = {"fuelup": ("fuelup.jpg", "FOOD STALL", False), "unbasic": ("unbasic.jpg", "DIY HOODIE AND T-SHIRT STALL", True),
           "bombaykulfi": ("bombaykulfi.jpg", "DESSERT STALL", False), "biteclub": ("biteclub_logo.jpg", "FOOD STALL", False),
           "artadda": ("artadda_logo.jpg", "DIY CHARMS AND TOTE BAGS STALL", False), "artily": ("artily_logo.jpg", "FOOD AND BEVERAGE STALL", False),
           "cravella": ("cravella_logo.jpg", "DESSERT STALL", False), "meetcute": ("meetcute.jpg", "FOOD STALL", False),
           "rever": ("rever.jpg", "FOOD AND DESSERT STALL", False), "subway": ("subway.jpg", "FOOD STALL", False),
           "pizzahut": ("pizzahut.jpg", "FOOD STALL", False), "nandu": ("nandu.jpg", "FOOD STALL", False)}
# one uniform logo-only feed poster per stall, for the all-stalls PDF (owner, 2026-12-25)
sn.KINDS.update({f"{k}_stall_logo": (lambda a=v: _frame_poster(None, a[0], a[1], a[2])) for k, v in _STALLS.items()})
# named photo stalls for the all-stalls PDF (owner list, 2026-12-25); the sunglasses crop leaves out the lines of copy that do not suit a school audience
_STALL_NAMED = {"nandu": ("NANDU JI", "nandu.jpg", "FOOD STALL"), "diysunglasses": ("DIY SUNGLASSES", "shades_clean.jpg", "DIY STALL"),
                "cottoncandy": ("COTTON CANDY", "cotton.jpg", "DESSERT STALL"), "photobooth": ("PHOTOBOOTH", "photobooth.jpg", "PHOTO STALL"),
                "shimmerpops": ("SHIMMER POPS", "shimmerpops.jpg", "NAIL ART STALL BY JG")}
sn.KINDS.update({f"{k}_stall_named": (lambda a=v: _frame_poster(a[0], a[1], a[2])) for k, v in _STALL_NAMED.items()})
# the two attractions the all-attractions list needed (owner, 2026-12-25): DIY charms (Art Adda's stall) and press-ons + face glitter (the nail-art photo)
def charms_pdf(): return ornament_bigtext(False, "charm.jpg", "charm_disc.jpg", "DIY CHARMS", "PICK A CHARM, TELL A STORY")
def pressons_pdf(): return ornament_bigtext(False, "shimmerpops.jpg", "shimmerpops.jpg", "PRESS-ONS AND FACE GLITTER", "A LITTLE SPARKLE|GOES A LONG WAY.", bgo=.3)
sn.KINDS.update({"charms_pdf": charms_pdf, "pressons_pdf": pressons_pdf})
# a story for every page of the Reasons PDF (owner, 2026-12-25: 'give me the stories to all'): the same ornament layout, story canvas
_REASON_STORIES = {
    "pain": (None, "pain_sim.jpg", "pain_sim.jpg", "PERIOD PAIN SIMULATOR", "A LITTLE PAIN,|A LOT MORE PERSPECTIVE", {}),
    "gossip": (None, None, "gossip_disc.jpg", "GOSSIP GIRL", "THE ONLY PLACE WHERE EVERYONE\u2019S|THE MAIN CHARACTER.", {}),
    "shades": (None, "shades.jpg", "shades.jpg", "DIY SUNGLASSES", "DESIGN THE PAIR|THAT SCREAMS YOU.", {"bgo": .3}),
    "mirror": (None, "mirror_tree.jpg", "mirror_tree_disc.jpg", "TOUCH-UP MIRROR", "BECAUSE THE CAMERA|IS ALWAYS WATCHING.", {"bgo": .3}),
    "pressons": (None, "shimmerpops.jpg", "shimmerpops.jpg", "PRESS-ONS AND FACE GLITTER", "A LITTLE SPARKLE|GOES A LONG WAY.", {"bgo": .3}),
    "smores": (None, "smores.jpg", "smores.jpg", "S\u2019MORES", "TOASTED MARSHMALLOWS.|ZERO REGRETS.", {}),
    "booth": (None, "photobooth.jpg", "photobooth.jpg", "PHOTOBOOTH", "BAD POSES, GOOD MEMORIES,|UNLIMITED RETAKES.", {"bgo": .2}),
    "matcha": (None, "matcha.jpg", "matcha_disc.jpg", "MATCHA", "WHISK UP SOME MAGIC", {}),
    "tiramisu": (None, "tiramisu.jpg", "tiramisu_disc.jpg", "TIRAMISU", "A PICK-ME-UP UNDER THE STARS", {}),
    "cookie": (None, "cookie.jpg", "cookie_disc.jpg", "COOKIE TIN", "TRIPLE CHOCOLATE STRAWBERRY", {}),
    "hoodie": (None, "hoodie.jpg", "hoodie_disc.jpg", "DIY HOODIE", "CREATE IT.|CUSTOMISE IT.|CLAIM IT.", {}),
    "charms": (None, "charm.jpg", "charm_disc.jpg", "DIY CHARMS", "PICK A CHARM, TELL A STORY", {}),
    "sushi": (None, "sushi.jpg", "sushi_disc.jpg", "SUSHI", "HAPPINESS,|ROLLED FRESH.", {"bgo": .34}),
    "dimsum": (None, "dimsum.jpg", "dimsum_disc.jpg", "DIMSUMS", "FOLDED WITH LOVE,|FILLED WITH FLAVOUR.", {"bgo": .18}),
    "cotton": (None, "cotton.jpg", "cotton_disc.jpg", "DIY COTTON CANDY", "MAKE YOUR OWN LITTLE|CLOUD OF HAPPINESS.", {}),
    "borough": (None, "strawberry.jpg", "strawberry.jpg", "BOROUGH MARKET", "YOUR FAVOURITE FOOD FINDS,|ALL IN ONE PLACE.", {}),
    "hotchoc": (None, "hotchoc.jpg", "hotchoc_disc.jpg", "HOT CHOCOLATE STATION", "COLD HANDS, WARM HEARTS,|ENDLESS CHOCOLATE.", {}),
    "sundae": (None, "sundae.jpg", "sundae_disc.jpg", "SUNDAE", "YOUR SWEETEST LITTLE|ESCAPE AWAITS.", {"bgo": .3}),
    "waffles": (None, "waffle.jpg", "waffle_disc.jpg", "WAFFLES", "A LITTLE GOLDEN GOODNESS|IN EVERY BITE.", {"bgo": .3}),
}
sn.KINDS.update({f"reason_{k}_story": (lambda a=v: ornament_bigtext(True, a[1], a[2], a[3], a[4], **a[5])) for k, v in _REASON_STORIES.items()})
sn.KINDS.update({f"{k}_stall_named_story": (lambda a=v: _frame_poster(a[0], a[1], a[2], False, story=True)) for k, v in _STALL_NAMED.items()})
sn.KINDS.update({f"{k}_frame_story": (lambda a=v: _frame_poster(a[0], a[1], a[2], a[3], story=True)) for k, v in _FRAMES.items()})

# ── Dimsums carousel (owner, 2026-12-18). Slide 2 waits for a real dimsum photo (real-assets rule); slide 3 is Rever's tile. ──
def dim_car1():
    """Slide 1, the hook: 'LITTLE POCKETS OF HAPPINESS.' on black with a steamer-gold glow, 'HAPPINESS.' huge."""
    Wd, Ht = SIZES["feed"]
    gold = 'style="color:#FFD27A;text-shadow:0 0 34px rgba(255,180,70,.85),0 0 90px rgba(255,170,60,.5)"'
    return Wd, Ht, "".join([_glow_ground("255,170,60", 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("LITTLE POCKETS OF", 520, 760, bold=True),
        line("", 700, 960, bold=True, z=14, rich=f'<span {gold}>HAPPINESS.</span>'),
        line("SWIPE TO PEEK INSIDE", 905, 460), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
def dim_car2():
    """Slide 2: the ornament layout with the owner's dimsum photo."""
    return ornament_bigtext(False, "dimsum.jpg", "dimsum_disc.jpg", "DIMSUMS", "FOLDED WITH LOVE,|FILLED WITH FLAVOUR.", bgo=.18, up=40)
def dim_car3(): return bm_car3()
sn.KINDS.update({"dim_car1": dim_car1, "dim_car2": dim_car2, "dim_car3": dim_car3})

# ── Sushi carousel (owner, 2026-12-18): slide 3 is Rever's tile, as in the Borough Market and Dimsums carousels ──
def sushi_car1():
    """Slide 1, the hook: 'A LITTLE SLICE OF JAPAN.' on black with a sakura-red glow, 'OF JAPAN.' huge."""
    Wd, Ht = SIZES["feed"]
    pink = 'style="color:#FF8FA3;text-shadow:0 0 34px rgba(255,80,110,.85),0 0 90px rgba(255,70,100,.5)"'
    return Wd, Ht, "".join([_glow_ground("255,70,100", 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("A LITTLE SLICE OF", 520, 780, bold=True),
        line("", 700, 740, bold=True, z=14, rich=f'<span {pink}>JAPAN.</span>'),
        line("SWIPE TO ROLL IN", 905, 380), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
def sushi_car2():
    """Slide 2: the ornament layout with the owner's sushi photo."""
    return ornament_bigtext(False, "sushi.jpg", "sushi_disc.jpg", "SUSHI", "HAPPINESS,|ROLLED FRESH.", bgo=.34, up=30)
def sushi_car3(): return bm_car3()
sn.KINDS.update({"sushi_car1": sushi_car1, "sushi_car2": sushi_car2, "sushi_car3": sushi_car3})

# ── Five WhatsApp posters: the last few phases are remaining (owner, 2026-12-19), with the LINK BELOW pill ──
def _wa_last(rows, photo=None, focus="50% 50%", dim=.62, glow=None):
    """rows = [(text, width, glow?)] set big and bold; date and venue under them; the LINK BELOW pill, as the other WhatsApp poster."""
    Wd, Ht = SIZES["feed"]
    bg = sn.photo_bg(Wd, Ht, photo, focus, dim) if photo else ""
    g = glow or "255,120,90"
    hot = f'style="color:#fff;text-shadow:0 0 30px rgba({g},.9),0 0 80px rgba({g},.55)"'
    out, y = [], 470
    for text, w, hl in rows:
        out.append(line("", y + 0, w, bold=True, z=14, rich=(f'<span {hot}>{text}</span>' if hl else text)) if hl else line(text, y, w, bold=True))
        y += round(w * .17) + 36
    return Wd, Ht, "".join([bg, stars(Wd, Ht), lights_top(Wd), title(dy=-30, k=.4, deco=False, tree=False), *out,
        line("MONDAY, 28 DECEMBER", 930, 520, bold=True), line("4 PM TO 9 PM  /  60 CHOWRINGHEE BANQUETS", 972, 700),
        link_pill(1048, "LINK BELOW", arrow="down"), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])

_WL = [("LAST FEW", 700, False), ("PHASES", 860, True), ("REMAINING", 860, False)]
def wa_last_1(): return _wa_last(_WL)
def wa_last_2(): return _wa_last(_WL, "IMG_9939.jpg")
def wa_last_3(): return _wa_last(_WL, "IMG_9990.jpg")
def wa_last_4(): return _wa_last(_WL, "IMG_9981.jpg")
def wa_last_5(): return _wa_last(_WL, "IMG_2857.jpg", "50% 35%")
sn.KINDS.update({f"wa_last_{i}": f for i, f in enumerate([wa_last_1, wa_last_2, wa_last_3, wa_last_4, wa_last_5], 1)})

# ── Sundae carousel (owner, 2026-12-19): slide 3 is Bombay Kulfi's logo tile ──
def sundae_car1():
    """Slide 1, the hook: "LIFE'S BETTER WITH SPRINKLES." on black with a berry glow, 'SPRINKLES.' huge."""
    Wd, Ht = SIZES["feed"]
    pk = 'style="color:#FFB0CF;text-shadow:0 0 34px rgba(255,90,150,.85),0 0 90px rgba(255,80,140,.5)"'
    return Wd, Ht, "".join([_glow_ground("255,80,140", 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("LIFE'S BETTER WITH", 520, 780, bold=True),
        line("", 700, 960, bold=True, z=14, rich=f'<span {pk}>SPRINKLES.</span>'),
        line("SWIPE FOR SOMETHING SWEET", 905, 620), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
def sundae_car2():
    """Slide 2: the ornament layout with the owner's sundae photo."""
    return ornament_bigtext(False, "sundae.jpg", "sundae_disc.jpg", "SUNDAE", "YOUR SWEETEST LITTLE|ESCAPE AWAITS.", bgo=.3, up=30)
def sundae_car3():
    """Slide 3, the reveal: by Bombay Kulfi. The owner's logo as supplied, in the same card as Rever's tile."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([_bm_ground(400, 700), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        _card("bombaykulfi.jpg", 540, 640, 520), line("BY BOMBAY KULFI", 1000, 640, bold=True), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
sn.KINDS.update({"sundae_car1": sundae_car1, "sundae_car2": sundae_car2, "sundae_car3": sundae_car3})

# ── Waffles carousel (owner, 2026-12-19): slide 3 is Fuel Up's logo tile ──
def waf_car1():
    """Slide 1, the hook: "WAFFLES, ANYONE?" on black with a golden glow, 'WAFFLES,' huge."""
    Wd, Ht = SIZES["feed"]
    gd = 'style="color:#FFD36B;text-shadow:0 0 34px rgba(255,180,40,.85),0 0 90px rgba(255,160,20,.5)"'
    return Wd, Ht, "".join([_glow_ground("255,170,30", 440, 620), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        line("", 560, 940, bold=True, z=14, rich=f'<span {gd}>WAFFLES,</span>'),
        line("ANYONE?", 760, 700, bold=True),
        line("SWIPE FOR A BITE", 925, 420), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
def waf_car2():
    """Slide 2: the ornament layout with the owner's waffle photo."""
    return ornament_bigtext(False, "waffle.jpg", "waffle_disc.jpg", "WAFFLES", "A LITTLE GOLDEN GOODNESS|IN EVERY BITE.", bgo=.3, up=30)
def waf_car3():
    """Slide 3, the reveal: by Fuel Up. The owner's logo as supplied, in the same card as Rever's tile."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([_bm_ground(400, 700), stars(Wd, Ht), lights_top(Wd, center=False), title(k=.34, dy=-4, deco=False),
        _card("fuelup.jpg", 540, 640, 520), line("BY FUEL UP", 1000, 520, bold=True), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
sn.KINDS.update({"waf_car1": waf_car1, "waf_car2": waf_car2, "waf_car3": waf_car3})

# ── DJ launch poster (owner, 2026-12-20): DJ Max, the booked artist's own press photos, faded into the black ground ──
def dj_launch(story=False, photo="dj_max_cut.png", glow="255,150,40", name="DJ MAX", fx=.54):
    """Hero photo of the DJ (agency press shot, black studio ground) feathered into the black Starry Night ground, 'SPECIAL GUEST'
    over the glowing name, then the real date, time and venue. No stats or bios: only what the owner confirmed."""
    Wd, Ht = SIZES["story" if story else "feed"]
    k = 1.0 if not story else 1.25
    pw = round(830 if not story else 1320); ph = round(pw * 2 / 3)
    py = 215 if not story else 360
    src = "file:///" + os.path.join(sn.PHOTOS, photo).replace(chr(92), "/")
    mask = "linear-gradient(180deg,#000 0,#000 46%,transparent 90%)"
    hw = 1170 if not story else 1720; hh = round(hw * 2 / 3); hy = (262 if not story else 410) + (22 if not story else 30)     # the cut-out, big and low; the type stays put and the jersey fades under it
    hero = (f'<img src="{src}" style="position:absolute;left:{round(Wd/2 - hw*fx)}px;top:{hy}px;width:{hw}px;height:{hh}px;object-fit:cover;z-index:6;'
            f'-webkit-mask-image:{mask};mask-image:{mask}">')
    hot = 'style="color:#fff;text-shadow:0 0 26px rgba(255,255,255,.55)"'      # all type is plain white; only the DJ logo carries the warm glow
    base = py + ph
    gl = (f'<div style="position:absolute;left:0;top:{py}px;width:{Wd}px;height:{ph}px;z-index:1;'
          f'background:radial-gradient(ellipse at 50% 45%,rgba({glow},.40) 0,rgba({glow},.12) 50%,transparent 72%)"></div>')
    # the type lives in the empty side columns around the head (owner, 2026-12-20): ON THE DECKS left, the numbers and credits right;
    # the DJ's own logo is the base of the stack under the cut-out, with the booking house's logos under it
    dy = 0 if not story else 190
    LX, RX = 215, 915; rd = 56
    lw = (470 if not story else 560); lh = round(lw * 3171 / 7676)
    ly = (800 if not story else 1240) + (36 if not story else 36)
    lsrc = "file:///" + os.path.join(sn.PHOTOS, "max_logo2.png").replace(chr(92), "/")
    logo = (f'<img src="{lsrc}" style="position:absolute;left:{(Wd - lw)//2}px;top:{ly}px;width:{lw}px;height:{lh}px;z-index:14;'
            f'filter:drop-shadow(0 0 18px rgba({glow},.95)) drop-shadow(0 0 46px rgba({glow},.6))">')
    names = [("YO YO HONEY SINGH", 290), ("TALWIINDER", 222), ("KING", 106), ("ADITYA RIKHARI", 250)]
    LM, RM = 64, Wd - 64                      # left-aligned column off the left margin, right-aligned column off the right margin
    def L(text, cy, w_, **kw): return line(text, cy, w_, z=14, cx=LM + w_ // 2, **kw)
    # one paragraph, one type size, right-aligned off the right margin (a single fitted block, so every line shares the size)
    para = "<br>".join(["HAS SHARED", "THE STAGE WITH"] + [n for n, _ in names])
    pw_ = 285
    credits = line("", 585 + dy, pw_, bold=True, z=14, cx=RM - pw_ // 2,
                   rich=f'<span style="display:inline-block;text-align:right;line-height:1.5">{para}</span>')
    rows = [line("ON THE DECKS", ly - 38, 440, bold=True, z=14), logo,
            L("", 362 + dy, 305, bold=True, rich=f'<span {hot}>1579+</span>'), L("SHOWS", 446 + dy, 195, bold=True), credits]
    strip_y = ly + lh + 44
    # the booking house's own logos (the owner's Drive folder, white on transparent), as a quiet strip under the venue
    marks = [("ye_logo.png", 2858, 1550), ("talents_logo.png", 299, 152)]
    hs = {"ye_logo.png": 56, "yours_logo.png": 30, "talents_logo.png": 54, "experiences_logo.png": 44}
    ws = [round(hs[n] * w_ / h_) for n, w_, h_ in marks]; gap = 40
    x = (Wd - (sum(ws) + gap * max(len(ws) - 1, 0))) // 2; strip = []
    for (n, w_, h_), wm in zip(marks, ws):
        u = "file:///" + os.path.join(sn.PHOTOS, n).replace(chr(92), "/")
        strip.append(f'<img src="{u}" style="position:absolute;left:{x}px;top:{strip_y - hs[n]//2}px;width:{wm}px;height:{hs[n]}px;z-index:14;opacity:.92">')
        x += wm + gap
    rows += strip
    if story: rows.append(sn.link_pill(strip_y + 84, "LINK IN BIO"))
    crowd = "file:///" + os.path.join(sn.PHOTOS, "casa_crowd.jpg").replace(chr(92), "/")
    cw = 1560; chh = round(cw * 1125 / 2000); cy0 = py - 40 if not story else py - 60
    fade = "linear-gradient(180deg,transparent 0,#000 24%,#000 70%,transparent 100%)"
    ground = (f'<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
              f'<div style="position:absolute;left:{(Wd - cw)//2}px;top:{cy0}px;width:{cw}px;height:{chh}px;z-index:1;overflow:hidden;'
              f'-webkit-mask-image:{fade};mask-image:{fade}"><img src="{crowd}" style="position:absolute;left:-3%;top:-3%;width:106%;height:106%;'
              f'object-fit:cover;filter:blur(5px) brightness(.9) saturate(1.2)">'
              f'<img src="{crowd}" style="position:absolute;left:-1%;top:-3%;width:106%;height:106%;object-fit:cover;filter:blur(16px) brightness(1.15) saturate(1.3);mix-blend-mode:screen;opacity:.55">'
              f'<img src="{crowd}" style="position:absolute;left:-5%;top:-2%;width:106%;height:106%;object-fit:cover;filter:blur(9px);opacity:.28"></div>')
    return Wd, Ht, "".join([ground, gl, stars(Wd, Ht), lights_top(Wd, center=False),
        title(k=.34 * k, dy=-4, deco=False), hero, *rows, gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=(52 if story else 14))])
def dj_launch_story(**kw): return dj_launch(True, **kw)
sn.KINDS.update({"dj_launch": dj_launch, "dj_launch_story": dj_launch_story})

# ── DJ teaser (owner, 2026-12-20): the DJ is announced after Phase 2 ends, so nothing about the DJ is shown ──
def dj_teaser(story=False):
    """The owner's Santa-at-the-decks photo full-bleed under the lockup, with 'the DJ will be revealed after Phase 2'. No name, logo, stat or date."""
    Wd, Ht = SIZES["story" if story else "feed"]
    k = 1.0 if not story else 1.25
    pink = 'style="color:#fff;text-shadow:0 0 30px rgba(255,70,70,.95),0 0 80px rgba(255,60,60,.6)"'
    src = "file:///" + os.path.join(sn.PHOTOS, "dj_tease.jpg").replace(chr(92), "/")
    if story:
        photo = sn.photo_bg(Wd, Ht, "dj_tease.jpg", "50% 50%", 0)
    else:      # feed: the photo at 80% so the DJ console shows above the footer pile and the face clears the lockup; the dark sides fade out
        m = "linear-gradient(90deg,transparent 0,#000 14%,#000 86%,transparent 100%)"
        photo = (f'<img src="{src}" style="position:absolute;left:108px;top:-190px;width:864px;height:1536px;z-index:0;'
                 f'-webkit-mask-image:{m};mask-image:{m}">')
    base = 700 if not story else 1290
    shade = ('<div style="position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,rgba(0,0,0,.5) 0,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 100%)"></div>'
             f'<div style="position:absolute;left:0;top:{base - 70}px;width:{Wd}px;height:300px;z-index:2;'
             'background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.72) 0,rgba(0,0,0,.45) 55%,rgba(0,0,0,0) 80%)"></div>')
    return Wd, Ht, "".join([photo, shade, stars(Wd, Ht), lights_top(Wd, center=False),
        title(k=.34 * k, dy=-4, deco=False),
        line("THE DJ WILL BE REVEALED", base, 700, bold=True, z=14),
        line("", base + 100, 820, bold=True, z=14, rich=f'<span {pink}>AFTER PHASE 3</span>'),
        line("STAY TUNED", base + 178, 300, z=14),
        *([sn.link_pill(base + 262, "LINK IN BIO")] if story else []),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=(52 if story else 14))])
def dj_teaser_story(): return dj_teaser(True)
sn.KINDS.update({"dj_teaser": dj_teaser, "dj_teaser_story": dj_teaser_story})

ORDER = ["car_happening", "car_calendar", "car_location", "car_cause"]     # the cause slide closes the carousel (owner, 2026-12-07)
sn.KINDS.update({"car_happening": happening, "car_cause": cause, "car_calendar": calendar, "car_location": location, "wa_details": wa_details, "story_details": story_details, "theme_launch": theme_launch, "theme_dress": theme_dress, "story_early_sold": story_early_sold, "story_phase1_sold": story_phase1_sold, "phase1_sold": phase1_sold, "phase2_sold": phase2_sold, "surprise_sold": surprise_sold, "story_surprise_sold": story_surprise_sold, "story_phase2_sold": story_phase2_sold, "dj_reveal": dj_reveal, "dj_reveal_story": dj_reveal_story, "dj_nandu": dj_nandu, "diy_shades": diy_shades, "cravella": cravella, "artily": artily, "charm": charm, "charm_tray": charm_tray, "charm_bauble": charm_bauble, "nandu_bauble": nandu_bauble, "nandu_bauble_story": nandu_bauble_story, "charm_bauble_story": charm_bauble_story, "charm_tray_story": charm_tray_story, "charm_story": charm_story, "touchup": touchup, "touchup_story": touchup_story, "artily_story": artily_story, "cravella_logo": cravella_logo, "cravella_logo_story": cravella_logo_story, "cravella_story": cravella_story, "pain_sim": pain_sim, "pain_sim_story": pain_sim_story, "gossip": gossip, "gossip_story": gossip_story, "diy_shades_story": diy_shades_story, "dj_nandu_story": dj_nandu_story})

_reg_orn()

if __name__ == "__main__":
    import sys, asyncio
    asyncio.run(sn.render(sys.argv[1:] or ORDER))

# ---- Surprise Phase pass carousel (owner, 2026-12-21): the original WhatsApp-poster template (_wa_last): big bold rows, date and venue, LINK BELOW pill ----
def _wa_last_y(rows, ys, photo=None, focus="50% 50%", dim=.62):
    """_wa_last with explicit row centres (rows differ in height, so the stepped spacing of _wa_last does not fit)."""
    Wd, Ht = SIZES["feed"]
    bg = sn.photo_bg(Wd, Ht, photo, focus, dim) if photo else ""
    hot = 'style="color:#fff;text-shadow:0 0 30px rgba(255,120,90,.9),0 0 80px rgba(255,120,90,.55)"'
    out = [line("", y, w, bold=True, z=14, rich=f'<span {hot}>{t}</span>') if hl else line(t, y, w, bold=True) for (t, w, hl), y in zip(rows, ys)]
    return Wd, Ht, "".join([bg, stars(Wd, Ht), lights_top(Wd), title(dy=-30, k=.4, deco=False, tree=False), *out,
        line("MONDAY, 28 DECEMBER", 930, 520, bold=True), line("4 PM TO 9 PM  /  60 CHOWRINGHEE BANQUETS", 972, 700),
        link_pill(1048, "LINK BELOW", arrow="down"), gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
def sp_car1():
    """Slide 1 (owner, 2026-12-21): the real group-chat requests for passes (phone numbers covered), then the line they lead into."""
    from PIL import Image
    Wd, Ht = SIZES["feed"]
    out, y = [], 424
    for n, rot in zip(range(1, 6), (-1.2, 1.0, -.8, 1.2, -1.0)):
        u = "file:///" + os.path.join(sn.PHOTOS, f"chat{n}.png").replace(chr(92), "/")
        iw, ih = Image.open(os.path.join(sn.PHOTOS, f"chat{n}.png")).size
        w = round(iw * 1.42); h = round(ih * 1.42)
        x = 64 if n % 2 else Wd - 64 - w
        out.append(f'<img src="{u}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:12;border-radius:16px;'
                   f'transform:rotate({rot}deg);box-shadow:0 8px 0 rgba(0,0,0,.55)">')
        y += h + 10
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd), title(dy=-30, k=.34, deco=False, tree=False),
        line("", 360, 640, bold=True, rich='<span style="display:inline-block;text-align:center;line-height:1.2">SINCE YOU GUYS ARE ASKING<br>FOR MORE PASSES..</span>'), *out, gift_pile(Ht, Wd), footer_strip(Ht, Wd)])
_SP2 = ([("SURPRISE PHASE", 860, False), ("\u20b9900", 560, True), ("21.12.26", 440, False)], [490, 660, 818])
def sp_car2(): return _wa_last_y(*_SP2, "IMG_9939.jpg")      # the crowd photo ground (owner, 2026-12-21: change the bg)
sn.KINDS.update({"sp_car1": sp_car1, "sp_car2": sp_car2})


# ── Merry Christmas greeting (owner, 2026-12-24): wishes from the AquaTerra LIVE team, in the Starry Night language. ──
_GLOW = "text-shadow:0 0 30px rgba(255,214,140,.75),0 0 80px rgba(255,190,90,.40)"

_SANTA_SVG = (
    '<svg viewBox="0 0 180 200" width="100%" height="100%">'
    '<path d="M28 82 Q40 6 112 18 Q150 26 150 82Z" fill="#D8271F"/>'
    '<path d="M112 18 Q150 26 150 82 L118 82 Q124 38 112 18Z" fill="#B01E18"/>'
    '<circle cx="140" cy="20" r="15" fill="#fff"/>'
    '<rect x="20" y="72" width="140" height="26" rx="13" fill="#fff"/>'
    '<path d="M38 96 Q38 130 52 148 Q90 188 128 148 Q142 130 142 96Z" fill="#F2C2A0"/>'
    '<path d="M22 112 Q14 170 54 186 Q90 204 126 186 Q166 170 158 112 Q150 138 128 144 Q90 128 52 144 Q30 138 22 112Z" fill="#fff"/>'
    '<path d="M52 146 Q70 130 90 142 Q110 130 128 146 Q112 162 90 156 Q68 162 52 146Z" fill="#F4F4F4"/>'
    '<ellipse cx="90" cy="130" rx="11" ry="9" fill="#E8907A"/>'
    '<circle cx="68" cy="112" r="5" fill="#1B1B1B"/><circle cx="112" cy="112" r="5" fill="#1B1B1B"/>'
    '<circle cx="58" cy="128" r="8" fill="#F08A86" opacity=".7"/><circle cx="122" cy="128" r="8" fill="#F08A86" opacity=".7"/>'
    '</svg>')

def xmas_greeting(story=False):
    Wd, Ht = SIZES["story" if story else "feed"]
    if story:
        dy, k, ys = 120, .56, (1220, 1362, 1500, 1580)
    else:
        dy, k, ys = -12, .34, (730, 860, 972, 1040)
    # a flat Santa sticker (no Santa sticker exists in the owner's kit; the kit's Santa cut-out is reserved for the DJ reveal)
    sh = 480 if story else 318
    deco = [f'<div style="position:absolute;left:{(Wd - sh * .9) / 2:.0f}px;top:{645 if story else 322}px;width:{sh * .9:.0f}px;height:{sh}px;z-index:26;transform:rotate(-5deg);{sn._outline(5)}">{_SANTA_SVG}</div>']
    def big(txt, cy, w):
        return line(txt, cy, w, bold=True, rich=f'<span style="{_GLOW}">{txt}</span>')
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd, center=False), title(k=k, dy=dy, deco=True),
        big("MERRY", ys[0], 600 if story else 460), big("CHRISTMAS", ys[1], 920 if story else 840),
        line("WISHING YOU LIGHT, LOVE AND JOY", ys[2], 820 if story else 680),
        line("FROM THE AQUATERRA LIVE TEAM", ys[3], 820 if story else 660, bold=True),
        *deco,
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52 if story else 22)])

sn.KINDS.update({"xmas_greeting": xmas_greeting, "xmas_greeting_story": lambda: xmas_greeting(story=True)})
