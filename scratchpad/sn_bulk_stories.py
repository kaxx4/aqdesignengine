"""Starry Night 3.0: 10 bulk stories (9:16), each carrying the event details AND the early bird info.

Every number comes from sn.FACTS (date, time, venue) or the EARLY_BIRD block below (owner, 2026-12-07: Rs 650 per
spot, on sale 8th December 2026 at 6 PM). Ten different layouts, one kit: the owner's lockup, lights, gift pile,
footer pill and difference-noise layer (via sn.page). Story safe zones: content stays between y 230 and 1400, the
link-sticker band 1420-1680 stays clear, the footer pill is lifted to bottom=52.

Run: python scratchpad/sn_bulk_stories.py [key ...]   ->  out/starry_night/bulk_stories/<key>.png"""
import asyncio, os, sys, html as _h, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import sn_poster as sn

F = sn.FACTS
OUT = os.path.join(sn.ROOT, "out", "starry_night", "bulk_stories")
Wd, Ht = sn.SIZES["story"]
EB = {"price": "RS 650", "unit": "PER SPOT", "opens": "8TH DECEMBER", "time": "6 PM"}
GOLD = "#C9A24B"
DAYS = (sn.EVENT_DAY - dt.date.today()).days
V1, V2 = F["venue_short"].rsplit(" ", 1)          # "60, CHOWRINGHEE" / "BANQUETS"  (the pin column's split)
VENUE = F["venue"]                                 # "60, CHOWRINGHEE BANQUETS, ROOFTOP"
T0, T1 = F["time"].split(" TO ")


def t(text, cy, size, bold=True, color="#fff", x=0, w=Wd, align="center", z=12, track=None, extra=""):
    """A line of NeutralFace at a FIXED font size, centred vertically on cy (line-height 1)."""
    return (f'<div style="position:absolute;left:{x}px;width:{w}px;top:{cy - size / 2:.0f}px;text-align:{align};font-family:NF;'
            f'font-weight:{700 if bold else 400};font-size:{size}px;letter-spacing:{track or sn.TRACK};color:{color};'
            f'white-space:nowrap;line-height:1;z-index:{z};{extra}">{text}</div>')


def glass(x, y, w, h, r=34, z=10, extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border-radius:{r}px;'
            f'background:rgba(120,112,138,.45);border:2px solid {GOLD};z-index:{z};{extra}"></div>')


def rule(y, w=360, z=11):
    return f'<div style="position:absolute;left:{(Wd - w) // 2}px;top:{y}px;width:{w}px;height:2px;background:{GOLD};z-index:{z}"></div>'


def on_sale(size, cy, short=False):
    b = lambda s: f'<b style="font-weight:700">{s}</b>'
    return t(f'ON SALE {b(EB["opens"])} &middot; {b(EB["time"])}', cy, size, bold=False)


def frame(*mid, k=None, dy=0, tk=1.0, pile=True):
    base = [sn.stars(Wd, Ht), sn.lights_top(Wd)]
    if tk:
        base.append(sn.title(dy=dy, k=tk))
    return "".join(base + list(mid) + ([sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)] if pile else []))


# ── 1. classic stack: the teaser story's rhythm, filled with the facts ─────────────────────────────
def s01():
    return frame(
        t(F["date"], 960, 92), t(f'{F["time"]} &middot; {F["year"]}', 1038, 50, bold=False),
        t(VENUE, 1098, 44, bold=False), rule(1146),
        t("EARLY BIRD TICKETS", 1206, 56), t(f'{EB["price"]} <span style="font-weight:400">{EB["unit"]}</span>', 1290, 96),
        on_sale(42, 1362), dy=130, tk=.84)


# ── 2. icon columns: calendar, clock, pin, then the early bird bar ────────────────────────────────
def s02():
    cols = "".join([sn._col("icon_calendar.png", 190, 150, 810, F["date"], F["year"], size=28),
                    sn._col("icon_clock.png", 540, 150, 810, T0, "TO " + T1, size=28),
                    sn._col("icon_pin.png", 870, 150, 810, V1, V2, size=28)])
    return frame(cols, glass(90, 1156, 900, 224),
                 t("EARLY BIRD TICKETS", 1206, 40), t(EB["price"] + f' <span style="font-size:48px">{EB["unit"]}</span>', 1280, 96),
                 on_sale(36, 1350), dy=70, tk=.7)


# ── 3. price hero: the early bird price is the loudest thing ──────────────────────────────────────
def s03():
    return frame(
        t("EARLY BIRD TICKETS", 900, 56), t(EB["price"], 1052, 250), t(EB["unit"], 1210, 60),
        on_sale(40, 1274), rule(1322, 300),
        t(f'{F["date"]} &middot; {F["time"]}', 1362, 38, bold=False), dy=90, tk=.72)


# ── 4. date hero ─────────────────────────────────────────────────────────────────────────────────
def s04():
    return frame(
        t("SAVE THE DATE", 770, 44, bold=False), t("28TH", 888, 190), t("DECEMBER", 1040, 130),
        t(f'{F["time"]} &middot; {F["year"]}', 1136, 46, bold=False),
        glass(120, 1200, 840, 180),
        t(f'EARLY BIRD {EB["price"]} {EB["unit"]}', 1256, 46), on_sale(38, 1330), dy=90, tk=.56)


# ── 5. countdown ─────────────────────────────────────────────────────────────────────────────────
def s05():
    unit = "DAY TO GO" if DAYS == 1 else "DAYS TO GO"
    return frame(
        t(str(DAYS), 905, 250), t(unit, 1042, 76),
        t(f'{F["date"]} &middot; {F["time"]}', 1112, 40, bold=False), t(VENUE, 1160, 36, bold=False), rule(1208),
        t(f'EARLY BIRD {EB["price"]} {EB["unit"]}', 1262, 48), on_sale(38, 1330), dy=60, tk=.6)


# ── 6. ticket stub: one glass ticket, details left, price right, perforation between ───────────────
def s06():
    x, y, w, h = 70, 930, 940, 470
    sx = 580                                   # the perforation
    notch = lambda cy: (f'<div style="position:absolute;left:{x + sx - 24}px;top:{cy - 24}px;width:48px;height:48px;border-radius:50%;'
                        f'background:#000;border:2px solid {GOLD};z-index:12"></div>')
    perf = f'<div style="position:absolute;left:{x + sx - 1}px;top:{y + 26}px;height:{h - 52}px;border-left:3px dashed {GOLD};z-index:11"></div>'
    L = lambda s, cy, sz, b=True: t(s, cy, sz, bold=b, x=x, w=sx, z=13)
    R = lambda s, cy, sz, b=True: t(s, cy, sz, bold=b, x=x + sx, w=w - sx, z=13)
    return frame(
        glass(x, y, w, h, r=40, extra="background:rgba(20,20,20,.82);"), perf, notch(y), notch(y + h),
        L("STARRY NIGHT 3.0", y + 70, 30, False), L(F["date"], y + 140, 62), L(F["time"], y + 214, 44, False),
        L(V1, y + 296, 40, False), L(V2 + ", ROOFTOP", y + 342, 40, False), L(F["year"], y + 410, 30, False),
        R("EARLY BIRD", y + 110, 40), R(EB["price"], y + 214, 78), R(EB["unit"], y + 300, 38),
        R(f'ON SALE {EB["opens"].split(" ")[0]}', y + 366, 28, False), R(f'{EB["opens"].split(" ")[1]} &middot; {EB["time"]}', y + 402, 28, False),
        dy=90, tk=.72)


# ── 7. when / where / how much: tiny gold label over a bold value ─────────────────────────────────
def s07():
    lab = lambda s, cy: t(s, cy, 28, bold=False, color=GOLD, track="0.12em")
    return frame(
        lab("WHEN", 800), t(F["date"], 858, 78), t(f'{F["time"]} &middot; {F["year"]}', 926, 44, bold=False),
        lab("WHERE", 1010), t(V1 + " " + V2, 1066, 50), t("ROOFTOP", 1124, 44, bold=False),
        lab("EARLY BIRD", 1210), t(f'{EB["price"]} <span style="font-weight:400;font-size:52px">{EB["unit"]}</span>', 1276, 96),
        on_sale(38, 1352), dy=60, tk=.64)


# ── 8. two dates: the sale opens, then the night ──────────────────────────────────────────────────
def s08():
    return frame(
        glass(90, 900, 900, 220), glass(90, 1160, 900, 230),
        t("EARLY BIRD OPENS", 950, 32, bold=False, color=GOLD, track="0.1em"), t(f'{EB["opens"]} &middot; {EB["time"]}', 1020, 70),
        t(f'{EB["price"]} {EB["unit"]}', 1084, 44, bold=False),
        t("THE NIGHT", 1208, 32, bold=False, color=GOLD, track="0.1em"), t(f'{F["date"]} &middot; {F["time"]}', 1272, 46),
        t(VENUE, 1346, 38, bold=False), dy=50, tk=.72)


# ── 9. small title, all type: the loudest info density of the set ─────────────────────────────────
def s09():
    return frame(
        t(F["date"], 700, 92), t(F["time"], 800, 76, bold=False), t(V1 + " " + V2, 892, 50), t("ROOFTOP &middot; " + F["year"], 960, 44, bold=False),
        rule(1018, 500),
        t("EARLY BIRD", 1084, 70), t(EB["price"], 1208, 190), t(EB["unit"], 1318, 56), on_sale(36, 1384), dy=100, tk=.42)


# ── 10. the early bird is the headline, details tucked into one ink slab ─────────────────────────
def s10():
    slab = ('<div style="position:absolute;left:70px;top:1190px;width:940px;height:196px;box-sizing:border-box;border-radius:30px;'
            f'background:#141414;border:3px solid {GOLD};z-index:10"></div>')
    return frame(
        t("EARLY BIRD", 790, 130), t("IS ON", 910, 130), on_sale(44, 1004),
        t(f'{EB["price"]} <span style="font-weight:400">{EB["unit"]}</span>', 1096, 88),
        slab, t(f'{F["date"]} &middot; {F["time"]}', 1246, 46), t(VENUE, 1326, 40, bold=False), dy=80, tk=.58)


STORIES = {f"s{i:02d}": fn for i, fn in enumerate([s01, s02, s03, s04, s05, s06, s07, s08, s09, s10], 1)}
NAMES = {"s01": "classic", "s02": "icons", "s03": "price_hero", "s04": "date_hero", "s05": "countdown", "s06": "ticket",
         "s07": "when_where", "s08": "two_dates", "s09": "type_only", "s10": "early_bird_headline"}


async def main(keys, scale=2):
    from playwright.async_api import async_playwright
    os.makedirs(os.path.join(OUT, "_html"), exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"], executable_path=os.environ.get("CHR"))
        pg = await br.new_page(device_scale_factor=scale)
        for k in keys:
            hp = os.path.join(OUT, "_html", f"{k}.html")
            open(hp, "w", encoding="utf-8").write(sn.page(Wd, Ht, STORIES[k]()))
            await pg.set_viewport_size({"width": Wd, "height": Ht}); await pg.goto("file:///" + hp)
            await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(400)
            # measured: any text wider than the canvas margin or clipped
            bad = await pg.evaluate("""()=>[...document.querySelectorAll('div')].filter(e=>e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())).map(e=>{
                const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();return [e.textContent.slice(0,30),Math.round(b.left),Math.round(b.right),Math.round(b.top),Math.round(b.bottom)]})
                .filter(a=>a[1]<48||a[2]>1032)""")
            for b in bad: print("  MARGIN", k, b)
            out = os.path.join(OUT, f"{k}_{NAMES[k]}.png")
            await pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": Wd, "height": Ht}); print("saved", out)
        await br.close()




# ══ PHOTO EDITION (owner, 2026-12-08): "keep the layout same, i like the first one, use photos in the bg, add the link pill" ══
# s01's classic stack over a real Starry Night photo (Dec 2024 set, kept git-ignored in engine/assets/starry_night/photos/),
# with the link-in-bio pill just above the clear link-sticker band. 10 photos, one layout.
PHOTO_JOBS = [  # (file, focus, dim): a mix on purpose: crowd, dance, portrait, tinsel, food, stalls, decor, one DJ
    ("bg_01.jpg", "50% 50%", .34), ("bg_02.jpg", "50% 50%", .34), ("bg_03.jpg", "50% 50%", .34), ("bg_04.jpg", "50% 50%", .34),
    ("bg_05.jpg", "50% 50%", .50), ("bg_06.jpg", "50% 50%", .40), ("bg_07.jpg", "50% 50%", .44), ("bg_08.jpg", "50% 50%", .36),
    ("bg_09.jpg", "50% 50%", .44), ("bg_10.jpg", "50% 50%", .30)]


PHASE1 = {"label": "PHASE 1 TICKETS", "price": "RS 750", "opens": "11TH DECEMBER", "time": "6 PM"}   # owner, 2026-12-10
PHASE1_JOBS = [("ph1_%02d.jpg" % n, "50% 50%", d) for n, d in enumerate([.34, .50, .30, .34, .40, .44, .34, .44, .46, .52], 1)]


PHASE2 = {"label": "PHASE 2 TICKETS", "price": "RS 850", "opens": "14TH DECEMBER", "time": "6 PM"}   # owner, 2026-12-12
PHASE2_JOBS = [("ph2_%02d.jpg" % n, "50% 50%", d) for n, d in enumerate([.46, .58, .40, .34, .40, .20, .50, .46, .34, .40], 1)]


LAST_JOBS = [("lf_%02d.jpg" % n, "50% 50%", d) for n, d in enumerate([.56, .48, .44, .44, .48, .50, .50, .44, .44, .48], 1)]


PHASE3_DIMS = [.40, .40, .38, .50, .42, .40, .42, .38, .40, .40]


def phase3_story(i):
    """Phase 3 (owner, 2026-12-19): Rs 900 per spot, 100 spots, on sale 20th December 6 PM."""
    name, focus, dim = "ph3_%02d.jpg" % (i + 1), "50% 50%", PHASE3_DIMS[i]
    body = [sn.photo_bg(Wd, Ht, name, focus, dim), sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=90, k=.84),
            t(F["date"], 905, 92), t(f'{F["time"]} &middot; {F["year"]}', 983, 50, bold=False),
            t(VENUE, 1043, 44, bold=False), rule(1091),
            t("PHASE 3 TICKETS", 1132, 56), t('RS 900 <span style="font-weight:400">PER SPOT</span>', 1210, 96),
            t("ONLY 100 SPOTS", 1278, 46),
            t('ON SALE <b style="font-weight:700">20TH DECEMBER</b> &middot; <b style="font-weight:700">6 PM</b>', 1338, 42, bold=False),
            sn.link_pill(1410), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)]
    return "".join(body)


FINAL_DIMS = [.40, .40, .40, .40, .42, .44, .40, .44, .50, .42]


def final_story(i):
    """Last phase (owner, 2026-12-21): last 40 slots, 22/12/26. Read as the sale date; price Rs 900 added by owner."""
    body = [sn.photo_bg(Wd, Ht, "fin_%02d.jpg" % (i + 1), "50% 50%", FINAL_DIMS[i]), sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=90, k=.84),
            t(F["date"], 905, 92), t(f'{F["time"]} &middot; {F["year"]}', 983, 50, bold=False),
            t(VENUE, 1043, 44, bold=False), rule(1091),
            t("LAST PHASE", 1132, 52), t("LAST 40 SLOTS", 1208, 96),
            t('RS 900 <span style="font-weight:400">PER SPOT</span>', 1282, 62),
            t('ON SALE <b style="font-weight:700">22ND DECEMBER</b>', 1342, 42, bold=False),
            sn.link_pill(1412), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)]
    return "".join(body)


SURPRISE_JOBS = [("lf_02.jpg", .42), ("ph3_10.jpg", .40), ("fin_10.jpg", .44), ("fin_06.jpg", .44), ("ph1_02.jpg", .46),
                 ("fin_04.jpg", .42), ("fin_07.jpg", .40), ("bg_05.jpg", .48), ("fin_08.jpg", .42), ("ph3_03.jpg", .42)]


def surprise_story(i):
    """Surprise phase (owner, 2026-12-27): only 10 spots, Rs 900 per spot, on sale 6 PM. No sale date was given, so none is shown."""
    name, dim = SURPRISE_JOBS[i]
    body = [sn.photo_bg(Wd, Ht, name, "50% 50%", dim), sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=90, k=.84),
            t(F["date"], 905, 92), t(f'{F["time"]} &middot; {F["year"]}', 983, 50, bold=False),
            t(VENUE, 1043, 44, bold=False), rule(1091),
            t("SURPRISE PHASE", 1140, 88), t("ONLY 10 SPOTS", 1220, 72),
            t('RS 900 <span style="font-weight:400">PER SPOT</span>', 1290, 62),
            t('ON SALE <b style="font-weight:700">6 PM</b>', 1348, 42, bold=False),
            sn.link_pill(1414), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)]
    return "".join(body)


def last_story(i):
    """Urgency story (owner, 2026-12-18): last few phases remaining. No price or phase number: none was given."""
    name, focus, dim = LAST_JOBS[i]
    body = [sn.photo_bg(Wd, Ht, name, focus, dim), sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=90, k=.84),
            t(F["date"], 905, 92), t(f'{F["time"]} &middot; {F["year"]}', 983, 50, bold=False),
            t(VENUE, 1043, 44, bold=False), rule(1091),
            t("TICKETS GOING FAST", 1148, 52), t("LAST FEW PHASES", 1226, 84), t("REMAINING", 1322, 84),
            sn.link_pill(1414), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)]
    return "".join(body)


def photo_story(i, tk=None, jobs=None):
    tk = tk or {"label": "EARLY BIRD TICKETS", "price": EB["price"], "opens": EB["opens"], "time": EB["time"]}
    name, focus, dim = (jobs or PHOTO_JOBS)[i]
    body = [sn.photo_bg(Wd, Ht, name, focus, dim), sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(dy=90, k=.84),
            t(F["date"], 905, 92), t(f'{F["time"]} &middot; {F["year"]}', 983, 50, bold=False),
            t(VENUE, 1043, 44, bold=False), rule(1091),
            t(tk["label"], 1148, 56), t(f'{tk["price"]} <span style="font-weight:400">{EB["unit"]}</span>', 1228, 96),
            t(f'ON SALE <b style="font-weight:700">{tk["opens"]}</b> &middot; <b style="font-weight:700">{tk["time"]}</b>', 1296, 42, bold=False), sn.link_pill(1380), sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd, bottom=52)]
    return "".join(body)


async def main_photo(keys=None, scale=1, phase1=False, phase2=False, last=False, phase3=False, final=False, surprise=False):
    from playwright.async_api import async_playwright
    out_dir = os.path.join(OUT, "surprise" if surprise else "final" if final else "phase3" if phase3 else "last" if last else "phase2" if phase2 else "phase1" if phase1 else "photo"); os.makedirs(os.path.join(out_dir, "_html"), exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"], executable_path=os.environ.get("CHR"))
        pg = await br.new_page(device_scale_factor=scale)
        for i in (keys if keys is not None else range(10)):
            hp = os.path.join(out_dir, "_html", f"p{i + 1:02d}.html")
            open(hp, "w", encoding="utf-8").write(sn.page(Wd, Ht, surprise_story(i) if surprise else final_story(i) if final else phase3_story(i) if phase3 else last_story(i) if last else photo_story(i, PHASE2, PHASE2_JOBS) if phase2 else photo_story(i, PHASE1, PHASE1_JOBS) if phase1 else photo_story(i)))
            await pg.set_viewport_size({"width": Wd, "height": Ht}); await pg.goto("file:///" + hp)
            await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
            out = os.path.join(out_dir, f"{'sur' if surprise else 'fin' if final else 'ph3' if phase3 else 'lf' if last else 'ph2' if phase2 else 'ph1' if phase1 else 'p'}{i + 1:02d}_photo.png")
            await pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": Wd, "height": Ht}); print("saved", out)
        await br.close()


if __name__ == "__main__":
    if sys.argv[1:2] == ["surprise"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1")), surprise=True))
    elif sys.argv[1:2] == ["final"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1")), final=True))
    elif sys.argv[1:2] == ["phase3"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1")), phase3=True))
    elif sys.argv[1:2] == ["last"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1")), last=True))
    elif sys.argv[1:2] == ["phase2"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1")), phase2=True))
    elif sys.argv[1:2] == ["phase1"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1")), phase1=True))
    elif sys.argv[1:2] == ["photo"]:
        asyncio.run(main_photo(scale=int(os.environ.get("SCALE", "1"))))
    else:
        asyncio.run(main(sys.argv[1:] or list(STORIES), scale=int(os.environ.get("SCALE", "1"))))
