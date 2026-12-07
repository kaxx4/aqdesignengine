"""STARRY NIGHT 3.0 reveal carousel: the Disco Diwali four-slide reveal (It's happening / the cause / Block your
calendar / the venue map) rebuilt in the Starry Night kit. Same grammar as sn_poster (owner's lockups, gift pile,
footer pill, difference-blend noise on top); no new kit art is drawn.

ADAPTATIONS (recorded per CLAUDE.md section 2/5):
  - the reference's top-left 'ALL FOR CHARITY' badge is dropped: the footer pill already carries the owner's
    'Your ticket supports Children's Education and Welfare' line on every slide.
  - the reference's Google-Maps screenshot is replaced by a flat SCHEMATIC map (real-assets-only rule: no fake UI
    screenshots). Street names are the ones printed on the reference slide for the same venue.
  - the reference's copper calendar/pin ornaments become kit candy canes (calendar) and a flat pin (map).
Photos are never committed: set CAR_PHOTOS from a local folder (see the scratchpad driver); with None the
ground is the owner's pure black."""
import os
import sn_poster as sn
from sn_poster import W, SIZES, line, title, stars, lights_top, gift_pile, footer_strip, link_pill, img

CAR_PHOTOS = {"charity": None, "location": None, "thumbs": []}   # each: (file, focus) or None


def _box(x, y, w, h, inner="", style="", z=10):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};{style}">{inner}</div>'


def _photo_css(spec):
    name, focus = spec
    return f"url('file:///{os.path.join(sn.PHOTOS, name).replace(chr(92), '/')}') {focus.split()[0]} {focus.split()[1]}/cover"


def _ground(Wd, Ht, spec, dim=0):
    return sn.photo_bg(Wd, Ht, spec[0], spec[1], dim) if spec else ""


def _frame(Wd, Ht, ground, lights_dy, *middle):
    return "".join([ground, stars(Wd, Ht), lights_top(Wd, dy=lights_dy), *middle, gift_pile(Ht, Wd), footer_strip(Ht, Wd)])


# 1 ── IT'S HAPPENING ─────────────────────────────────────────────────────────────────────────────
def happening():
    Wd, Ht = SIZES["feed"]
    cards = []
    shadow = "box-shadow:0 14px 34px rgba(0,0,0,.55);border:5px solid #fff;border-radius:26px;overflow:hidden;box-sizing:border-box"
    ch = CAR_PHOTOS["charity"]
    left_bg = f"background:{_photo_css(ch)};" if ch else "background:#1b1b1b;"
    cards.append(_box(120, 668, 250, 300,
        f'<div style="position:absolute;inset:0;background:rgba(0,0,0,.35)"></div>'
        f'<div style="position:absolute;left:16px;top:50px;right:8px;font-family:NF;font-weight:700;font-size:35px;line-height:.95;'
        f'letter-spacing:-0.02em;color:#fff;transform:rotate(-6deg);transform-origin:0 0">YOUR TICKET<br>SUPPORTS</div>',
        left_bg + shadow + ";transform:rotate(-9deg)", z=11))
    thumbs = (CAR_PHOTOS["thumbs"] + [None, None])[:2]
    for i, (x, y, rot) in enumerate(((372, 690, 1), (614, 670, 8))):
        bg = f"background:{_photo_css(thumbs[i])};filter:blur(9px);" if thumbs[i] else "background:#222;"
        cards.append(_box(x, y, 250, 300,
            f'<div style="position:absolute;inset:-20px;{bg}"></div><div style="position:absolute;inset:0;background:rgba(0,0,0,.45)"></div>'
            f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:NF;font-weight:700;'
            f'font-size:170px;color:#fff;letter-spacing:-0.02em">?</div>',
            shadow + f";transform:rotate({rot}deg)", z=12 + i))
    return Wd, Ht, _frame(Wd, Ht, "", 0, title(k=.42, dy=-10),
        line("IT'S", 470, 220, bold=True), line("HAPPENING.", 585, 960, bold=True),
        *cards, link_pill(1062, "SWIPE FOR THE REVEAL", w=560))


# 2 ── THE CAUSE ──────────────────────────────────────────────────────────────────────────────────
def cause():
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, _ground(Wd, Ht, CAR_PHOTOS["charity"]), -40,
        line("YOUR TICKET", 390, 900, bold=True), line("SUPPORTS", 520, 900, bold=True),
        line("CHILDREN'S EDUCATION", 650, 820, bold=True), line("& WELFARE", 716, 400, bold=True),
        title(k=.34, dy=752))


# 3 ── BLOCK YOUR CALENDAR ────────────────────────────────────────────────────────────────────────
def calendar(F=sn.FACTS):
    Wd, Ht = SIZES["feed"]
    ink, blue, tint = "#1B1B1B", "#5B6CD8", "#DCE1FF"
    hours = "".join(
        f'<div style="position:absolute;left:34px;top:{y}px;font-family:NF;font-weight:400;font-size:28px;color:#6B6B6B;letter-spacing:-0.02em">{t}</div>'
        f'<div style="position:absolute;left:150px;right:0;top:{y + 18}px;height:2px;background:#DADADA"></div>'
        for t, y in (("4 PM", 112), ("5 PM", 200), ("6 PM", 288)))
    event = _box(150, 158, 760, 300,
        f'<div style="font-family:NF;font-weight:700;font-size:46px;line-height:1;color:#2F3B9E;letter-spacing:-0.02em;margin:26px 0 0 26px">STARRY NIGHT 3.0</div>'
        f'<div style="font-family:NF;font-weight:400;font-size:26px;line-height:1.1;color:#4A4F7A;letter-spacing:-0.02em;margin:12px 0 0 26px">{F["venue"]}</div>'
        f'<div style="font-family:NF;font-weight:700;font-size:34px;line-height:1;color:{blue};letter-spacing:-0.02em;margin:16px 0 0 26px">{F["time"]}</div>',
        f"background:{tint};border-left:7px solid {blue};border-radius:10px 0 0 0;box-sizing:border-box", z=3)
    card = _box(70, 672, 940, 390,
        f'<div style="position:absolute;left:34px;top:30px;font-family:NF;font-weight:700;font-size:40px;color:{ink};letter-spacing:-0.02em">MON, 28 DEC 2026</div>{hours}{event}',
        f"background:#fff;border:3px solid #C9A24B;border-radius:34px;overflow:hidden;box-sizing:border-box", z=14)
    rings = img("candy_cane.png", 640, 622, h=100, rot=0, z=16) + img("candy_cane.png", 820, 622, h=100, rot=0, z=16)
    return Wd, Ht, _frame(Wd, Ht, "", -40, title(k=.3, dy=-6),
        line("BLOCK YOUR", 352, 800, bold=True), line("CALENDAR", 458, 700, bold=True),
        line("THREE DAYS AFTER CHRISTMAS", 536, 700), line("THREE DAYS BEFORE NEW YEAR'S EVE", 582, 860),
        card, rings)


# 4 ── THE VENUE ──────────────────────────────────────────────────────────────────────────────────
def _map():
    road = "#fff"
    def r(x1, y1, x2, y2, w): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{road}" stroke-width="{w}" stroke-linecap="round"/>'
    def t(x, y, s, rot=0, size=15, c="#8A8578"):
        return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" font-family="NF" font-weight="700" font-size="{size}" '
                f'fill="{c}" letter-spacing="0.5">{s}</text>')
    blocks = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#E3DFD3"/>' for x, y, w, h in (
        (20, 20, 170, 120), (20, 190, 170, 130), (240, 20, 170, 120), (240, 190, 170, 130),
        (560, 20, 140, 120), (560, 190, 140, 130), (750, 20, 190, 120), (750, 190, 190, 130)))
    park = '<rect x="240" y="190" width="150" height="100" rx="8" fill="#BFD8B8"/>'
    svg = (f'<svg width="920" height="340" viewBox="0 0 960 340" style="display:block;position:static"><rect width="960" height="340" fill="#F1EEE4"/>{blocks}{park}'
           + r(0, 165, 960, 165, 22) + r(470, 0, 470, 340, 34) + r(215, 0, 215, 340, 16) + r(725, 0, 725, 340, 16) + r(0, 60, 960, 60, 12) + r(0, 280, 960, 280, 12)
           + t(488, 40, "CHOWRINGHEE RD", 90, 17) + t(30, 158, "BISHOP LEFROY RD", 0, 17) + t(520, 300, "SUBURBAN HOSPITAL RD", 0, 15)
           + '</svg>')
    return svg


def location(F=sn.FACTS):
    Wd, Ht = SIZES["feed"]
    pin = ('<svg style="position:absolute;left:0;top:0" width="120" height="150" viewBox="0 0 120 150">'
           '<path d="M60 146C60 146 8 88 8 56a52 52 0 0 1 104 0c0 32-52 90-52 90z" fill="#E2303F" stroke="#fff" stroke-width="7"/>'
           '<circle cx="60" cy="56" r="20" fill="#fff"/></svg>')
    mp = _box(74, 190, 930, 340,
        _map().replace('width="920"', 'width="930"'),
        "border:5px solid #fff;border-radius:30px;overflow:hidden;box-sizing:border-box;box-shadow:0 14px 34px rgba(0,0,0,.55);transform:rotate(-3deg)", z=14)
    return Wd, Ht, _frame(Wd, Ht, _ground(Wd, Ht, CAR_PHOTOS["location"], .45), -40,
        mp, _box(430, 258, 120, 150, pin, "transform:rotate(-3deg)", z=16),
        line("60, CHOWRINGHEE", 700, 900, bold=True), line("BANQUETS", 808, 640, bold=True),
        line("60, CHOWRINGHEE ROAD, BISHOP LEFROY RD,", 890, 820), line("KOLKATA, WEST BENGAL 700020", 934, 560),
        line("ON THE ROOFTOP", 1000, 400, bold=True))


sn.KINDS.update({"car_happening": happening, "car_cause": cause, "car_calendar": calendar, "car_location": location})

if __name__ == "__main__":
    import sys, asyncio
    asyncio.run(sn.render(sys.argv[1:] or ["car_happening", "car_cause", "car_calendar", "car_location"]))
