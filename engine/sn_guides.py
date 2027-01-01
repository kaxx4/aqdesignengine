"""STARRY NIGHT 3.0 guide carousels (owner, 2026-12-25): four feed carousels built on the owner's kit, no new kit art.

  g_expect_1..7  WHAT TO EXPECT AT STARRY NIGHT        g_dj_1..7    KNOW YOUR DJ (DJ Max)
  g_menu_1..11   FOOD AND DRINKS WITH MENUS            g_shop_1..8  YOUR SHOPPING SPREE (time-wise calendar)

Every fact comes from the owner's own files: the guest-card itinerary (stall list, 4 PM / 5:30 PM / 6 PM), the menu PDF (every
price), the Max Smacks EPK and the owner's DJ Max one-pager. Nothing is invented: a stall with no price in the menu PDF shows its
items with no price (Cravella, Bombay Kulfi) and Unbasic shows none. Photos are never committed (sn_poster.PHOTOS, git-ignored).

ADAPTATIONS: brand names on the DJ slides are set as type, never as re-drawn logos; the 17-stall count is the number of stalls the
guest-card itinerary lists (Gossip Girl is listed apart, as an experience); the 1579+ shows figure is the owner's one-pager
(the EPK cover says 1500+)."""
import os
import sn_poster as sn
from sn_poster import SIZES, line, title, stars, lights_top, gift_pile, footer_strip, link_pill
import sn_carousel as car

W, H = SIZES["feed"]
GLOWS = {"gold": "255,190,70", "pink": "255,120,200", "red": "232,65,47", "ice": "120,190,255", "mint": "90,230,170", "violet": "170,130,255"}
TXT = {"gold": "#FFD27A", "pink": "#FFB3DC", "red": "#FF8A7A", "ice": "#BFE0FF", "mint": "#A6F2CF", "violet": "#D2C2FF"}


def _src(name): return "file:///" + os.path.join(sn.PHOTOS, name).replace(chr(92), "/")


def _hot(word, tone):
    g = GLOWS[tone]
    return f'<span style="color:{TXT[tone]};text-shadow:0 0 34px rgba({g},.85),0 0 90px rgba({g},.5)">{word}</span>'


def _ground(tone, top=430, h=620):
    return car._glow_ground(GLOWS[tone], top, h)


_S = {"on": False}      # story mode: the feed composition is centred in the story's safe band (owner, 2026-12-25: 'stories for all four carousels')
S_SCALE, S_DY = 1.08, 313   # feed y 340..1090 lands on 680..1490, clear of the profile bar (220) and the reply bar / pile (1670)


def _as_story(fn):
    _S["on"] = True
    try: return fn()
    finally: _S["on"] = False


def _frame(tone, *middle, glow=True, top=430, h=620):
    if _S["on"]:
        Hs = SIZES["story"][1]
        g = _ground(tone, round(S_DY + S_SCALE * top), round(S_SCALE * h)) if glow else '<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
        wrap = (f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:12;transform-origin:540px 0;'
                f'transform:translateY({S_DY}px) scale({S_SCALE})">{"".join(middle)}</div>')
        return W, Hs, "".join([g, stars(W, Hs), lights_top(W, dy=-40, center=False), title(k=.5, dy=170, deco=False), wrap, gift_pile(Hs, W), footer_strip(Hs, W, bottom=52)])
    g = _ground(tone, top, h) if glow else '<div style="position:absolute;inset:0;background:#000;z-index:0"></div>'
    return W, H, "".join([g, stars(W, H), lights_top(W, dy=-40, center=False), title(k=.3, dy=-6, deco=False), *middle, gift_pile(H, W), footer_strip(H, W)])


def _card(name, x, y, w, h, rot=0, focus="50% 50%", z=11):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};transform:rotate({rot}deg);box-sizing:border-box;'
            f'border:5px solid #fff;border-radius:26px;overflow:hidden;background:#111;box-shadow:0 14px 34px rgba(0,0,0,.55)">'
            f'<img src="{_src(name)}" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{focus}"></div>')


def _chips(rows, top, size=24, gap=16, z=14, tone=None):
    out = []
    for i, row in enumerate(rows):
        cs = "".join(f'<span style="display:inline-block;white-space:nowrap;box-sizing:border-box;border:3px solid rgba(255,255,255,.92);border-radius:999px;'
                     f'padding:8px 22px 7px;background:rgba(255,255,255,.09)">{c}</span>' for c in row)
        out.append(f'<div style="position:absolute;left:0;top:{top + i * (size + 21 + gap)}px;width:{W}px;display:flex;justify-content:center;gap:{gap}px;z-index:{z};'
                   f'font-family:NF;font-weight:700;font-size:{size}px;line-height:1;letter-spacing:-0.01em;color:#fff">{cs}</div>')
    return "".join(out)


def _sub(text, cy, size=36, z=12, bold=False):
    return line(text, cy, round(len(text) * size * .56), bold=bold, z=z)


# ── generic slides ────────────────────────────────────────────────────────────────────────────────
def cover(l1, hot, l2, tone, sub="SWIPE"):
    return _frame(tone, line(l1, 470, round(len(l1) * 62), bold=True), line("", 660, min(960, round(len(hot) * 150)), bold=True, z=14, rich=_hot(hot, tone)),
                  *([line(l2, 850, min(860, round(len(l2) * 46)), bold=True)] if l2 else []), _sub(sub, 960, 34))


def photo_slide(h1, hot, tone, photos, chips, sub=None, size=24, foot=None):
    """Headline (white line + glowing word), three tilted photo cards, then rows of pills."""
    xs = ((100, 596, -7), (410, 590, 1), (710, 598, 7)) if len(photos) == 3 else ((200, 590, -5), (590, 598, 5))
    cw = 262 if len(photos) == 3 else 290
    cards = [_card(f, x, y, cw, 262, rot, foc, 11 + i) for i, ((f, foc), (x, y, rot)) in enumerate(zip(photos, xs))]
    return _frame(tone, line(h1, 392, round(len(h1) * 54), bold=True), line("", 498, min(920, round(len(hot) * 80)), bold=True, z=14, rich=_hot(hot, tone)),
                  *([_sub(sub, 590, 30)] if sub else []), *([_sub(foot, 1080, 24)] if foot else []), *cards, _chips(chips, 880 if len(chips) >= 3 else 930, size, 14 if len(chips) > 3 else 16))


def big_slide(h1, big, h2, tone, rows=(), bigw=900):
    return _frame(tone, line(h1, 400, round(len(h1) * 56), bold=True), line("", 640, bigw, bold=True, z=14, rich=_hot(big, tone)),
                  line(h2, 870, round(len(h2) * 52), bold=True), *rows)


def cta(h1, d1, d2, tone="gold"):
    return _frame(tone, line(h1, 440, round(len(h1) * 60), bold=True), line("", 590, 760, bold=True, z=14, rich=_hot(d1, tone)),
                  line(d2, 730, 760, bold=True), _sub("60 CHOWRINGHEE BANQUETS, ROOFTOP", 840, 34), link_pill(940, "LINK IN BIO"))


# ── 1. WHAT TO EXPECT ─────────────────────────────────────────────────────────────────────────────
def expect1(): return cover("WHAT TO", "EXPECT", "AT STARRY NIGHT 3.0", "gold", "SWIPE FOR THE NIGHT AHEAD")
def expect2():
    return car.ornament_bigtext(_S["on"], "epk_portrait.jpg", "epk_portrait.jpg", "LIVE MUSIC", "DJ MAX ON THE DECKS|FROM 6 PM ONWARDS", bgo=.3)
def expect3():
    rows = [_chips([["EAT", "DIY", "PLAY"]], 940, 36, 18)]
    return big_slide("THERE ARE", "17", "STALLS TO EXPLORE", "pink", rows, bigw=420)
def expect4():
    return photo_slide("SO MUCH TO", "EAT.", "red", [("sushi.jpg", "50% 50%"), ("waffle.jpg", "50% 50%"), ("tiramisu.jpg", "50% 50%")],
                       [["PIZZA", "SUBS", "SUSHI", "DIMSUMS"], ["WAFFLES", "MAGGI", "MOMOS", "SUNDAES"], ["TIRAMISU", "PASTA", "HOT CHOCOLATE", "MATCHA"]], None)
def expect5():
    return photo_slide("MAKE IT", "YOURS.", "ice", [("shades_clean.jpg", "50% 50%"), ("charm.jpg", "50% 50%"), ("hoodie.jpg", "50% 50%")],
                       [["DIY SUNGLASSES", "DIY HOODIES AND TSHIRTS"], ["DIY CHARMS AND TOTE BAGS", "PRESS ON NAILS"], ["DIY COTTON CANDY", "GLITTER BAR"]], None)
def expect6():
    return photo_slide("STRIKE A POSE.", "PLAY.", "violet", [("photobooth.jpg", "50% 50%"), ("pain_sim.jpg", "50% 40%"), ("mirror_tree.jpg", "50% 50%")],
                       [["GOSSIP GIRL FROM 5:30 PM"], ["PHOTOBOOTH", "PERIOD PAIN SIMULATOR"], ["TOUCH UP MIRROR"]], None)
def expect7():
    return _frame("gold", line("EVERY TICKET", 410, 700, bold=True), line("", 540, 940, bold=True, z=14, rich=_hot("GIVES BACK.", "gold")),
                  line("YOUR TICKET SUPPORTS", 700, 700, bold=True), line("CHILDREN'S EDUCATION AND WELFARE", 770, 860, bold=True),
                  _sub("MON 28 DEC 2026  |  4 PM TO 9 PM", 880, 34), _sub("60 CHOWRINGHEE BANQUETS, ROOFTOP", 940, 30), link_pill(1010, "LINK IN BIO"))


# ── 2. KNOW YOUR DJ ───────────────────────────────────────────────────────────────────────────────
def dj1():
    mask = "linear-gradient(180deg,#000 0,#000 52%,transparent 92%)"
    hw = 1040; hh = round(hw * 1334 / 2000)
    hero = (f'<img src="{_src("dj_max_cut.png")}" style="position:absolute;left:{round(W / 2 - hw * .54)}px;top:395px;width:{hw}px;height:{hh}px;object-fit:cover;z-index:6;'
            f'-webkit-mask-image:{mask};mask-image:{mask}">')
    lw = 400; lh = round(lw * 578 / 1400)
    logo = (f'<img src="{_src("max_logo2.png")}" style="position:absolute;left:{(W - lw) // 2}px;top:880px;width:{lw}px;height:{lh}px;z-index:14;'
            f'filter:drop-shadow(0 0 18px rgba(255,150,40,.95)) drop-shadow(0 0 46px rgba(255,150,40,.6))">')
    return _frame("gold", line("KNOW YOUR DJ", 372, 720, bold=True, z=14), hero, logo, _sub("SWIPE TO MEET HIM", 1062, 28, z=14), top=420, h=700)
def dj2():
    return car.ornament_bigtext(_S["on"], "epk_portrait.jpg", "epk_portrait.jpg", "DJ MAX", "DJ. TURNTABLIST. PRODUCER.|8+ YEARS BEHIND THE DECKS.", bgo=.3)
def dj3():
    def stat(n, lab, x, y):
        return (line("", y, 360, bold=True, z=14, cx=x, rich=_hot(n, "gold")) + line(lab, y + 92, 330, bold=True, cx=x))
    return _frame("gold", line("MAX, BY THE", 395, 640, bold=True), line("", 500, 700, bold=True, z=14, rich=_hot("NUMBERS.", "gold")),
                  stat("1579+", "SHOWS", 300, 700), stat("30.1K", "FOLLOWERS", 780, 700), stat("45K+", "STREAMS", 300, 930), stat("2M+", "VIEWERSHIP", 780, 930))
def dj4():
    names = [["YO YO HONEY SINGH", "KING", "TALWIINDER"], ["ADITYA RIKHARI", "ANA LILLIA", "JILLIONAIRE"], ["SPACE MOTION", "YASHRAJ"]]
    return _frame("violet", line("HE HAS SHARED", 385, 640, bold=True), line("", 490, 640, bold=True, z=14, rich=_hot("THE STAGE.", "violet")),
                  _card("max_honey.jpg", 305, 580, 470, 340, -3, "50% 40%"), _chips(names, 945, 24, 14), glow=True)
def dj5():
    return photo_slide("BRANDS THAT", "BOOKED HIM.", "red", [("max_casa.jpg", "50% 50%"), ("max_rayban.jpg", "50% 50%")],
                       [["BMW", "RED BULL", "TINDER"], ["BACARDI", "RAY-BAN", "BEVERLY HILLS POLO CLUB"]], None)
def dj6():
    return photo_slide("FROM SUNBURN TO", "MAGNETIC FIELDS.", "ice", [("max_rayban.jpg", "50% 50%"), ("max_beach.jpg", "50% 50%")],
                       [["SUNBURN", "MAGNETIC FIELDS"], ["BANGKOK", "BALI", "DUBAI"]], None)
def dj7(): return cta("CATCH HIM LIVE", "6 PM ONWARDS", "MON 28 DECEMBER", "gold")


# ── 3. FOOD AND DRINKS WITH MENUS ─────────────────────────────────────────────────────────────────
def _row(item, price, fs, rh, note=None, center=False):
    n = f'<small style="display:block;font-size:{round(fs * .56)}px;font-weight:400;letter-spacing:.06em;opacity:.75;margin-top:2px">{note}</small>' if note else ""
    lead = '<i style="flex:1;border-bottom:2px dotted rgba(255,255,255,.38);margin:0 8px;transform:translateY(-6px)"></i>' if price else ""
    p = f'<b style="font-weight:700;white-space:nowrap">{price}</b>' if price else ""
    jc = "justify-content:center;" if center and not price else ""
    return (f'<div style="display:flex;align-items:baseline;{jc}min-height:{rh + (round(fs * .6) if note else 0)}px;font-family:NF;font-size:{fs}px;line-height:1.05;color:#fff;letter-spacing:-0.005em">'
            f'<span style="font-weight:400;white-space:nowrap">{item}{n}</span>{lead}{p}</div>')


def _sec(name, fs, first=False, note=None):
    n = f'<span style="float:right;font-weight:400;letter-spacing:.06em;opacity:.8">{note}</span>' if note else ""
    return (f'<div style="font-family:NF;font-weight:700;font-size:{fs - 3}px;letter-spacing:.16em;color:#fff;border-bottom:3px solid #fff;padding-bottom:7px;'
            f'margin:{0 if first else 22}px 0 8px">{name}{n}</div>')


def menu(name, logo, cols, fs=30, rh=46, top=520, contain=False, tone="red", suffix=" MENU", center=False, cards=(), extra=""):
    """cols = [[(section_or_None, note, [(item, price, note)])]] -> one or two columns of rows under the stall's logo and name."""
    n = len(name + suffix)
    nfs = min(78, round(660 / (n * .6)))
    head = (f'<div style="position:absolute;left:0;top:372px;width:{W}px;display:flex;justify-content:center;align-items:center;gap:26px;z-index:14">'
            f'<div style="width:132px;height:132px;border-radius:50%;overflow:hidden;background:#000;box-shadow:0 0 0 5px #fff,0 0 40px 8px rgba({GLOWS[tone]},.7);flex:none">'
            f'<img src="{_src(logo)}" style="width:100%;height:100%;object-fit:{"contain" if contain else "cover"}"></div>'
            f'<div style="font-family:NF;font-weight:700;font-size:{nfs}px;line-height:1;color:#fff;white-space:nowrap;letter-spacing:-0.02em">{name}{suffix}</div></div>')
    cw = 952 if len(cols) == 1 else 456
    bodies = []
    for ci, col in enumerate(cols):
        html = ""
        for si, (sec, note, rows) in enumerate(col):
            if sec: html += _sec(sec, fs, si == 0, note)
            html += "".join(_row(i, p, fs, rh, nt, center) for i, p, nt in rows)
        x = 64 + ci * (456 + 40)
        bodies.append(f'<div style="position:absolute;left:{x}px;top:{top}px;width:{cw}px;z-index:14">{html}</div>')
    return _frame(tone, head, *bodies, *[_card(f, x, y, w, h_, r) for f, x, y, w, h_, r in cards], extra, top=380, h=560)


def menu_cover(): return cover("EAT. SIP.", "REPEAT.", None, "red", "SWIPE FOR EVERY MENU")
def _artily(secs):
    return menu("ARTILY", "artily_logo.jpg", [secs], fs=36, rh=62, top=540)
def menu_artily1():
    return _artily([("ICED TEAS", None, [("BERRY ICED TEA", "RS. 200", None), ("LEMONGRASS ICED TEA", "RS. 200", None)]),
                    ("SPARKLING", None, [("LIME BOMB", "RS. 250", None), ("PINK PANTHER", "RS. 250", None)]),
                    ("MOJITO", None, [("CLASSIC MOJITO", "RS. 200", None), ("ORANGE MINT MOJITO", "RS. 200", None)])])
def menu_artily2():
    return _artily([("CONCEPTS", None, [("SALTED CARAMEL BROWNIE", "RS. 300", None), ("SALTED HOTGIRL MATCHA", "RS. 300", None), ("BLACKBERRY MATCHA", "RS. 300", None)]),
                    ("COFFEE", None, [("OG COLD COFFEE", "RS. 200", None)]),
                    ("HOT CHOCOLATE", None, [("OG HOT CHOCOLATE", "RS. 250", None), ("FORST & FUDGE", "RS. 300", None)])])
def menu_artily3():
    return _artily([("PANCAKES", None, [("NUTELLA PANCAKE", "RS. 250", None)]),
                    ("PASTA", None, [("AGLIO E OLIO", "RS. 300", None), ("ARRABIATA", "RS. 300", None), ("ALFREDO", "RS. 300", None), ("PINK SAUCE", "RS. 300", None)])])
def menu_cravella():
    rows = [(None, None, [(i, None, None) for i in ("COOKIE TIN", "TIRAMISU", "CHEESECAKE", "BROWNIES")])]
    return menu("CRAVE'LLA", "cravella_logo.jpg", [rows], fs=62, rh=118, top=570, center=True)
def menu_subway():
    return menu("SUBWAY", "subway.jpg", [[("VEG", "6 INCH (15 CM)", [("CLASSIC VEGGIE", "RS. 200", None), ("TANDOORI PANEER", "RS. 200", None)]),
        ("NON VEG", "6 INCH (15 CM)", [("CHICKEN SHEEKH", "RS. 200", None), ("SPICY CHICKEN", "RS. 200", None)]),
        ("SIDES", None, [("COOKIE", "RS. 100", None), ("CHICKEN MEATBALL", "RS. 150", None), ("CHICKEN CHUNKS (2 PCS)", "RS. 150", None)])]], fs=34, rh=52, top=530)
def menu_pizzahut():
    return menu("PIZZA HUT", "pizzahut.jpg", [[(None, None, [("MARGHERITA", "RS. 100", None), ("VEG PIZZA", "RS. 150", None), ("NON VEG PIZZA", "RS. 200", None), ("GARLIC BREAD", "RS. 150", None)])]],
                fs=58, rh=112, top=590)
def menu_rever():
    return menu("REVER", "rever.jpg", [[("APPETIZER", None, [("IN HOUSE NACHOS", "RS. 300", None), ("BOILED CORN CHAAT", "RS. 200", None)]),
        ("DIM SUM", "2 PCS / 4 PCS", [("WINTER CARROT CREAM CHEESE", "RS. 200 / 380", None), ("CRISTAL VEG", "RS. 160 / 300", None), ("TRUFFLE MUSHROOM", "RS. 200 / 380", None)]),
        ("SUSHI", "2 PCS / 4 PCS", [("AVOCADO CREAM CHEESE", "RS. 200 / 390", None), ("CRUNCHY TEMPURAS VEG", "RS. 160 / 300", None), ("HONEY CHILI CRUMBED FRIED COTTAGE CHEESE", "RS. 160 / 300", None)]),
        ("DESSERTS", None, [("FRESH STRAWBERRY HOT CHOCOLATE FONDUE", "RS. 250", None)])]], fs=25, rh=40, top=520)
def menu_fuelup():
    return menu("FUEL UP CAFE", "fuelup.jpg", [[(None, None, [("BELGIAN DARK", "RS. 200", None), ("BELGIAN MILK", "RS. 200", None), ("DARK AND WHITE", "RS. 200", None),
        ("KIT KAT CRUNCH", "RS. 250", None), ("CREAM AND STRAWBERRY", "RS. 250", None), ("DELICIOUS NUTELLA", "RS. 300", None), ("WAFFLE BOWL", "RS. 350", None)])]],
        fs=38, rh=64, top=530)
def menu_biteclub():
    L = [("MAGGI", None, [("VEG MAGGI", "RS. 140", None), ("CHEESE MAGGI", "RS. 120", None), ("CHEESE CORN MAGGI", "RS. 130", None), ("CHILLI GARLIC MAGGI", "RS. 140", None), ("PLAIN MAGGI", "RS. 110", None), ("MAKHANI MAGGI", "RS. 140", None)])]
    R = [("FRIES", None, [("FRIES", "RS. 90", None), ("PERI PERI FRIES", "RS. 100", None), ("CHEESY FRIES", "RS. 110", None)]),
         ("MOMOS", None, [("MOMOS", "RS. 90", None)]), ("COLD DRINKS", None, [("DIET COKE", "RS. 90", None)])]
    return menu("BITE CLUB", "biteclub_logo.jpg", [L, R], fs=29, rh=60, top=530)
def menu_nandu():
    return menu("NANDU JI", "nandu.jpg", [[(None, None, [("WAI WAI BHEL", None, None), ("CHIPS CHAAT", None, None)])]], fs=64, rh=130, top=590, center=True,
                extra=line("", 930, 820, bold=True, z=14, rich=_hot("ON THE HOUSE.", "pink")))
def menu_kulfi():
    rows = [(None, None, [("SUNDAES", None, None)])]
    return menu("BOMBAY KULFI", "bombaykulfi.jpg", [rows], fs=96, rh=130, top=560, center=True, cards=[("sundae.jpg", 270, 740, 540, 320, -3)])
def menu_end():
    return _frame("pink", line("ALSO", 410, 300, bold=True), line("", 540, 940, bold=True, z=14, rich=_hot("ON THE HOUSE.", "pink")),
                  line("NANDU JI", 700, 460, bold=True), line("DIY COTTON CANDY", 790, 780, bold=True), _sub("MON 28 DEC  |  4 PM TO 9 PM", 900, 34), link_pill(1000, "LINK IN BIO"))


# ── 4. YOUR SHOPPING SPREE (time-wise calendar) ───────────────────────────────────────────────────
def shop1(): return cover("YOUR SHOPPING", "SPREE.", "EVERY STALL, ONE ROUTE", "pink", "SWIPE FOR THE CALENDAR")
def _tlrows(ev, tfs=62, y0=565, pitch=140, tone="pink", nfs=40):
    """Timeline rows: a glowing label on the left, a dot on the spine, a name and one small line on the right."""
    rows = []
    for i, (t, a, b) in enumerate(ev):
        y = y0 + i * pitch
        rows.append(f'<div style="position:absolute;left:50px;top:{y + round((62 - tfs) * .5)}px;width:330px;text-align:right;white-space:nowrap;z-index:14;font-family:NF;font-weight:700;font-size:{tfs}px;line-height:1;color:{TXT[tone]};'
                    f'text-shadow:0 0 30px rgba({GLOWS[tone]},.8)">{t}</div>'
                    f'<div style="position:absolute;left:406px;top:{y + 4}px;width:30px;height:30px;border-radius:50%;background:#fff;box-shadow:0 0 22px rgba(255,255,255,.9);z-index:15"></div>'
                    f'<div style="position:absolute;left:468px;top:{y - 2}px;width:560px;z-index:14;font-family:NF;font-weight:700;font-size:{nfs}px;line-height:1.05;color:#fff">{a}'
                    f'<div style="font-weight:400;font-size:26px;margin-top:8px;letter-spacing:.02em;opacity:.85">{b}</div></div>')
    spine = f'<div style="position:absolute;left:419px;top:{y0 + 20}px;width:4px;height:{pitch * (len(ev) - 1)}px;background:rgba(255,255,255,.55);z-index:13"></div>'
    return rows + [spine]
def shop2():
    ev = [("4 - 9 PM", "ALL 17 STALLS", "OPEN THE WHOLE TIME"), ("5:30 - 8:30 PM", "GOSSIP GIRL", "GET SPOTTED ANYTIME"), ("6 - 8:30 PM", "DJ MAX", "ON THE DECKS")]
    return _frame("pink", line("THE NIGHT,", 392, 560, bold=True), line("", 490, 760, bold=True, z=14, rich=_hot("AT A GLANCE.", "pink")), *_tlrows(ev, tfs=40, y0=600, pitch=150))
def _route(t, hot, stops, n0, pitch=124, y0=640):
    ev, n = [], n0
    for a, b in stops:
        if a == "GOSSIP GIRL": ev.append(("GG", a, b))      # an act, not one of the 17 stalls
        else: ev.append((f"{n:02d}", a, b)); n += 1
    return _frame("pink", line(t, 380, 640, bold=True), line("", 506, min(760, round(len(hot) * 52)), bold=True, z=14, rich=_hot(hot, "pink")), *_tlrows(ev, y0=y0, pitch=pitch))
def shop3():
    return photo_slide("4 PM:", "STALLS OPEN.", "pink", [("sushi.jpg", "50% 50%"), ("shades_clean.jpg", "50% 50%"), ("waffle.jpg", "50% 50%")],
                       [["UNBASIC", "ART ADDA", "SHIMMER POPS BY JG", "DIY SUNGLASSES"], ["ARTILY", "CRAVELLA", "SUBWAY", "PIZZA HUT", "REVER"],
                        ["FUEL UP", "BITECLUB", "BOMBAY KULFI", "NANDU JI"], ["COTTON CANDY", "PHOTOBOOTH", "TOUCH UP MIRROR", "PERIOD PAIN SIMULATOR"]], None, size=18)
def route1(): return _route("4:00 - 4:40 PM", "SHOP FIRST.", [("UNBASIC", "START WITH THE SHOPPING"), ("ART ADDA", "CHARMS, KEY RINGS, TOTES"), ("SHIMMER POPS BY JG", "NAILS AND GLITTER ART"), ("DIY SUNGLASSES", "DECORATE YOUR OWN PAIR")], 1)
def route2(): return _route("4:40 - 5:20 PM", "MAKE IT.", [("DIY COTTON CANDY", "SPIN YOUR OWN, ON THE HOUSE"), ("PERIOD PAIN SIMULATOR", "TRY IT"), ("TOUCH UP MIRROR", "FIX YOUR LOOK"), ("PHOTOBOOTH", "TAKE YOUR STRIPS")], 5)
def route3(): return _route("5:20 - 6 PM", "EAT AND SIP.", [("PIZZA HUT", "A SLICE"), ("SUBWAY", "A SUB"), ("REVER", "SUSHI AND DIM SUM"), ("ARTILY", "ICED TEAS AND PANCAKES")], 9)
def route4(): return _route("8:30 - 9 PM", "THE LAST LAP.", [("FUEL UP CAFE", "HOT CHOCOLATE"), ("BITE CLUB", "MAGGI AND FRIES"), ("CRAVELLA", "TIRAMISU AND BROWNIES"), ("BOMBAY KULFI", "SUNDAES"), ("NANDU JI", "WAI WAI BHEL, ON THE HOUSE")], 13, pitch=104, y0=620)

def shop6():
    return photo_slide("5:30 PM:", "GOSSIP GIRL.", "violet", [("gossip_disc.jpg", "50% 50%")], [["SPOTTED: YOU"], ["FROM 5:30 PM ONWARDS"]], None) if False else \
        car.ornament_bigtext(_S["on"], None, "gossip_disc.jpg", "GOSSIP GIRL", "5:30 PM TO 8:30 PM|SPOTTED: YOU.")
def shop7():
    return car.ornament_bigtext(_S["on"], "epk_portrait.jpg", "epk_portrait.jpg", "DJ MAX", "STAY FOR THE FULL SET|6 PM TO 8:30 PM", bgo=.3)
def shop8(): return cta("SEE YOU THERE", "4 PM TO 9 PM", "MON 28 DECEMBER", "pink")


def cash_entry(bg=None):
    """Cash-entry poster (owner, 2026-12-26): 40 spots kept for walk-ins who missed a ticket, Rs. 900 a spot, cash, first come first served,
    from 4 PM till 6:30 PM (owner, 2026-12-27: it starts at 4 PM). Every figure is the owner's brief; nothing else (no gate or queue detail) is stated."""
    Wd, Ht, html = _frame("gold", line("MISSED A TICKET?", 392, 640, bold=True),
                  line("", 486, 900, bold=True, z=14, rich=_hot("WE SAVED 40 SPOTS.", "gold")),
                  line("", 668, 700, bold=True, z=14, rich=_hot("RS. 900", "gold")),
                  line("PER SPOT, CASH AT THE DOOR", 810, 820, bold=True),
                  line("FIRST COME, FIRST SERVED", 884, 700, bold=True),
                  line("", 968, 780, bold=True, z=14, rich=_hot("4 PM TO 6:30 PM ONLY", "gold")),
                  _sub("MON 28 DECEMBER  \u00b7  60 CHOWRINGHEE BANQUETS, ROOFTOP", 1056, 26), top=400, h=700, glow=not bg)
    if bg:      # a real photo as the ground (owner, 2026-12-26: the blurred pass-request chats); the black base div is swapped for it
        html = html.replace('<div style="position:absolute;inset:0;background:#000;z-index:0"></div>', sn.photo_bg(Wd, Ht, bg, "50% 50%", .32), 1)
    return Wd, Ht, html


# ── 5. EVENT GUIDE (owner, 2026-12-27: the Disco Diwali guide's rules, remade for Starry Night) ───────────────────────────────
# ADAPTATIONS: the rules are the Disco Diwali guide's own wording for the same venue, kept in meaning; the start time reads 4 PM, and the 'gates closed'
# time is left out (not given). Wristbands, ticket ID and the repurchase rule are CARRIED OVER and need the owner's confirmation for Starry Night.
def _rules(items, top=452, fs=26):
    rows = "".join(f'<div style="margin-bottom:18px"><b style="font-weight:700">{i}. {a}:</b> {b}</div>' for i, a, b in items)
    return (f'<div style="position:absolute;left:56px;top:{top}px;width:968px;box-sizing:border-box;padding:34px 38px 20px;border:3px solid #C9A24B;border-radius:34px;'
            f'background:rgba(0,0,0,.55);z-index:14;font-family:NF;font-weight:400;font-size:{fs}px;line-height:1.28;color:#fff;letter-spacing:-0.01em">{rows}</div>')
def ev1(): return cover("EVERYTHING YOU", "NEED TO KNOW.", "ABOUT STARRY NIGHT 3.0", "gold", "SWIPE FOR THE GUIDE")
def ev2(): return car.ornament_bigtext(_S["on"], "epk_portrait.jpg", "epk_portrait.jpg", "DJ MAX", "ON THE DECKS|6 PM TO 8:30 PM", bgo=.3)
def ev3():
    """Food & drinks as the stalls' own logo roundels (owner, 2026-12-27): eight logos (3 + 3 + 2), a gold ring on each. Nandu Ji (a photo, not a logo) and DIY Cotton Candy have no logo, so both are named in the footnote."""
    logos = [["subway.jpg", "pizzahut.jpg", "rever.jpg"], ["artily_logo.jpg", "fuelup.jpg", "biteclub_logo.jpg"], ["cravella_logo.jpg", "bombaykulfi.jpg"]]
    d, gap, pitch, y0 = 176, 36, 202, 462
    out = []
    for r, row in enumerate(logos):
        x0 = (W - (len(row) * d + (len(row) - 1) * gap)) // 2
        for c, f in enumerate(row):
            out.append(f'<div style="position:absolute;left:{x0 + c * (d + gap)}px;top:{y0 + r * pitch}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;background:#000;'
                       f'box-sizing:border-box;border:5px solid #C9A24B;box-shadow:0 0 34px rgba(255,190,70,.35);z-index:14">'
                       f'<img src="{_src(f)}" style="width:100%;height:100%;object-fit:cover"></div>')
    return _frame("gold", line("", 396, 760, bold=True, z=14, rich=_hot("FOOD & DRINKS", "gold")), *out,
                  _sub("NANDU JI AND DIY COTTON CANDY ARE ON THE HOUSE", 1092, 24))

def ev4():
    ev = [("4:00 PM", "STALLS OPEN", "UNTIL 9 PM"), ("5:30 PM", "GOSSIP GIRL", "UNTIL 8:30 PM"), ("6:00 PM", "DJ MAX", "UNTIL 8:30 PM"), ("9:00 PM", "THE NIGHT WRAPS", "SEE YOU THERE")]
    return _frame("gold", line("THE SCHEDULE", 392, 640, bold=True), *_tlrows(ev, tfs=40, y0=470, pitch=104, tone="gold", nfs=34),
                  line("PARKING", 930, 360, bold=True), _sub("NO PARKING AT THE VENUE", 1000, 34, bold=True))
def ev5():
    return _frame("gold", line("RULES & GUIDELINES", 392, 820, bold=True), _rules([
        (1, "WRISTBANDS", "OUR TEAM WILL GIVE YOU A WRISTBAND AT ENTRY. <b>LOSING OR REMOVING</b> IT MEANS BUYING AN ENTRY TICKET AGAIN"),
        (2, "TICKET ID", "ENTRY ONLY ON SHOWING THE <b>TICKET ID</b>. PLEASE <b>KEEP YOUR TICKET QR READY ON YOUR PHONE</b> BEFORE YOU REACH THE REGISTRATION DESK"),
        (3, "EVENT TIMING", "THE EVENT BEGINS AT <b>4 PM</b>. ARRIVE ON TIME TO MAKE THE MOST OF THE EVENING"),
        (4, "RESTRICTED ACCESS", "DO NOT ENTER AREAS OF THE BUILDING <b>BEYOND</b> THE VENUE WITHOUT APPROVAL")], fs=31), glow=False)
def ev6():
    return _frame("gold", line("RULES & GUIDELINES", 392, 820, bold=True), _rules([
        (5, "PROHIBITED ITEMS", "ALCOHOL, VAPES, E-CIGARETTES OR ANY INTOXICATING SUBSTANCES ARE STRICTLY PROHIBITED AND WILL BE <b>CONFISCATED</b> IF FOUND"),
        (6, "PERSONAL BELONGINGS", "WE HOLD <b>NO LIABILITY</b> FOR LOSS, THEFT OR DAMAGE. PLEASE TAKE CARE OF YOUR VALUABLES"),
        (7, "ASSISTANCE", "IF YOU FEEL UNCOMFORTABLE OR NEED HELP, APPROACH THE <b>SECURITY DESK</b> OR ANY CORE MEMBER"),
        (8, "STALLS", "THERE ARE FOOD AND ACCESSORY STALLS. <b>WE ADVISE CARRYING CASH</b>"),
        (9, "SECURITY", "THE SECURITY TEAM CAN REMOVE ANYONE NOT FOLLOWING THE GUIDELINES. WE ARE NOT RESPONSIBLE FOR UNOFFICIAL TICKET EXCHANGES VIA PERSONAL CHANNELS")], top=440, fs=28), glow=False)
def ev7(): return cta("SEE YOU THERE", "4 PM TO 9 PM", "MON 28 DECEMBER", "gold")


def _reg():
    sets = {"g_expect": [expect1, expect2, expect3, expect4, expect5, expect6, expect7], "g_dj": [dj1, dj2, dj3, dj4, dj5, dj6, dj7],
            "g_menu": [menu_cover, menu_artily1, menu_artily2, menu_artily3, menu_cravella, menu_subway, menu_pizzahut, menu_rever, menu_fuelup, menu_biteclub, menu_nandu, menu_kulfi, menu_end],
            "g_event": [ev1, ev2, ev3, ev4, cash_entry, ev5, ev6, ev7],
            "g_shop": [shop1, shop2, route1, route2, route3, shop6, shop7, route4, shop8]}
    for k, fns in sets.items():
        for i, f in enumerate(fns, 1):
            sn.KINDS[f"{k}_{i}"] = f
            sn.KINDS[f"{k}_{i}_story"] = (lambda f=f: _as_story(f))
    sn.KINDS["cash_entry"] = cash_entry
    sn.KINDS["cash_entry_story"] = lambda: _as_story(cash_entry)
    sn.KINDS["cash_entry_chats"] = lambda: cash_entry("cash_bg.jpg")
    sn.KINDS["cash_entry_chats_story"] = lambda: _as_story(lambda: cash_entry("cash_bg.jpg"))
    return {k: len(v) for k, v in sets.items()}
COUNTS = _reg()
