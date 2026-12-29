"""STARRY NIGHT 3.0: the owner's direction (2026-11-30), as a format module.

Source of truth: training_samples/starry_night/ref_sn20_poster.webp (the owner's poster) plus the owner's
own asset exports in "SN assets/", copied into engine/assets/starry_night/kit/. The owner re-textured my
bento elements ("slight texture added ... we're going to be using mine"), so the KIT PNGs are used as they
are; sn_rough.rough() is only for a new piece the owner has not textured yet (the gold starburst).

THE STACK (bottom to top), as the owner built it:
  1. pure black ground
  2. STARS overlay (tiny gold stars, full bleed)
  3. art: lights in the top corners, the "starry" lockup, the built "Night 3.0" title, tree + snowman,
     the gift pile bleeding off the bottom, the footer strip (ALL FOR CHARITY / LIVE / AQUATERRA)
  4. info type in NeutralFace, centred: two regular lines, then two bold lines. Tracking is TIGHTER than
     the face's default (owner: "neutral face spacing less").
  5. the owner's noise + glitch-line layer with mix-blend-mode DIFFERENCE on top of everything. On black it
     adds the speckle and the streaks; on white type it bites dark specks out. That is why the type in the
     reference looks printed, not typed. Never drop this layer.

The title is the owner's: two exported lockups, "starry" and "Night 3.0" (gold star and sideways 3.0
included). Owner, 2026-11-30: "just use my assets for the starry night text bit". Never rebuild it.

Coordinates are on the 1080x1350 feed canvas, measured off the 1600x2000 reference (x 0.675)."""
import asyncio, os, html as _html, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(ROOT, "engine", "assets", "starry_night", "kit")
FONTS = os.path.join(ROOT, "engine", "assets", "fonts")
W = 1080
SIZES = {"a3": (1080, 1527), "a3_land": (1527, 1080), "feed": (1080, 1350), "story": (1080, 1920), "square": (1080, 1080)}

RED = "#E2303F"          # candy stripe red, sampled off the reference (217,66,81 under the noise layer)
WHITE = "#FFFFFF"

# The facts on the owner's poster. They came from the owner's own design, not from me; every kind reads them
# from here and nowhere else.
FACTS = {"time": "4 PM TO 9 PM", "venue": "60, CHOWRINGHEE BANQUETS, ROOFTOP", "venue_short": "60, CHOWRINGHEE BANQUETS", "year": "2026", "date": "28TH DECEMBER", "cause": "YOUR TICKET SUPPORTS CHILDREN'S EDUCATION AND WELFARE",
         "soon": "TICKET SALES OPEN SOON", "more": "MORE DETAILS TO FOLLOW"}


def _url(name):
    return "file:///" + os.path.join(KIT, name).replace("\\", "/")


_SIZE_CACHE = {}
def _asset_size(name):
    if name not in _SIZE_CACHE:
        from PIL import Image
        _SIZE_CACHE[name] = Image.open(os.path.join(KIT, name)).size
    return _SIZE_CACHE[name]


def img(name, x, y, w=None, h=None, rot=0, z=5, flip=False, opacity=1, extra=""):
    """Place a kit PNG so its (already cropped) content fills width w (or height h) at x, y."""
    iw, ih = _asset_size(name)
    if w is None: w = h * iw / ih
    if h is None: h = w * ih / iw
    tf = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<img src="{_url(name)}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;'
            f'transform:{tf};z-index:{z};opacity:{opacity};{extra}">')


# ── the title: the owner's two lockups ───────────────────────────────────────────────────────────
BLOCK = (26, 71, 1036, 783)                  # the title block's ink box in feed coordinates (tree .. 3.0)
BLOCK_C = ((BLOCK[0] + BLOCK[2]) / 2, (BLOCK[1] + BLOCK[3]) / 2)


def title(dx=0, dy=0, k=1.0, deco=True, z=8, tree=True, black=False):
    """'starry' over 'Night 3.0' (the owner's exports, star and 3.0 included), with the tree and snowman to
    the left of Night. Laid out in feed coordinates exactly as the poster, then moved by (dx, dy) and scaled
    by k about the block's top centre, so every kind keeps the same lockup relationship."""
    parts = [img(_black_fill("lockup_starry.png") if black else "lockup_starry.png", 80, 71, w=764, z=1),
             img(_black_fill("lockup_night.png") if black else "lockup_night.png", 297, 398, w=739, z=2)]
    if deco:
        parts += ([img("tree.png", 26, 432, h=344, z=1)] if tree else []) + [img("snowman.png", 200, 611, h=165, z=3)]
    return (f'<div style="position:absolute;left:0;top:0;width:{W}px;height:800px;z-index:{z};'
            f'transform-origin:540px 71px;transform:translate({dx}px,{dy}px) scale({k})">{"".join(parts)}</div>')


# ── shared layers ─────────────────────────────────────────────────────────────────────────────────
def _fontface():
    nf = "file:///" + os.path.join(FONTS, "NeutralFace.otf").replace("\\", "/")
    nfb = "file:///" + os.path.join(FONTS, "NeutralFace-Bold.otf").replace("\\", "/")
    return (f"@font-face{{font-family:'NF';src:url('{nf}');font-weight:400}}"
            f"@font-face{{font-family:'NF';src:url('{nfb}');font-weight:700}}"
            )


TRACK = "-0.02em"   # owner: tighter than NeutralFace's default


def line(text, cy, width, bold=False, z=12, rich=None, cx=540, bw=W):
    """One centred info line, fitted in the browser to `width` px of ink (data-fit), centred on cy."""
    wgt = 700 if bold else 400
    return (f'<div class="fit" data-w="{width}" data-cy="{cy}" style="position:absolute;left:{cx - bw // 2}px;width:{bw}px;text-align:center;'
            f'font-family:NF;font-weight:{wgt};letter-spacing:{TRACK};color:#fff;white-space:nowrap;line-height:1;z-index:{z}">'
            f'{rich if rich is not None else _html.escape(text)}</div>')


def heart(x, y, s, z=12):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:{z}" width="{s}" height="{s}" viewBox="0 0 24 24">'
            f'<path d="M12 21.3 3.5 13A5.4 5.4 0 0 1 12 6.1a5.4 5.4 0 0 1 8.5 6.9z" fill="#fff"/></svg>')


FIT_JS = """
document.fonts.ready.then(()=>{document.querySelectorAll('.fit').forEach(e=>{
  const want=+e.dataset.w, cy=+e.dataset.cy; e.style.fontSize='100px';
  const r=document.createRange(); r.selectNodeContents(e); let w=r.getBoundingClientRect().width;
  e.style.fontSize=(100*want/w)+'px'; const b=r.getBoundingClientRect(); e.style.top=(cy-b.height/2)+'px';
  const hb=e.nextElementSibling; if(hb&&hb.dataset.after){const rr=r.getBoundingClientRect();
    hb.style.left=(rr.right+ +hb.dataset.gap)+'px'; hb.style.top=(rr.top+rr.height*.5-hb.getBoundingClientRect().height/2)+'px';}
});window.__ready=1});
"""


def page(Wd, Ht, body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{_fontface()}'
            f'html,body{{margin:0;background:#000}}.c{{position:relative;width:{Wd}px;height:{Ht}px;overflow:hidden;background:#000}}'
            f'img{{display:block;transform-origin:50% 50%}}</style></head><body><div class="c">{body}'
            + ('' if '<!--no-noise-->' in body else f'<img src="{_url("diff_layer.jpg")}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:difference;z-index:50">') +
            f'</div><script>{FIT_JS}</script></body></html>')


PHOTOS = os.path.join(ROOT, "engine", "assets", "starry_night", "photos")
BG_PHOTO = None      # (file, focus, dim): set to put a real event photo under everything (owner, 2026-12-04)


def photo_bg(Wd, Ht, name, focus="50% 50%", dim=.62):
    """A real Starry Night photo as the ground: full-bleed, then a black scrim so the white type and the title keep
    their contrast (heavier at the middle where the type sits, lighter at the top and bottom edges)."""
    src = "file:///" + os.path.join(PHOTOS, name).replace("\\", "/")
    base = (f'<img src="{src}" style="position:absolute;left:0;top:0;width:{Wd}px;height:{Ht}px;object-fit:cover;'
            f'object-position:{focus};z-index:0">')
    if dim <= 0:
        return base          # the photo as it is: fully opaque, no scrim (owner, 2026-12-04)
    return (base +
            f'<div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(0,0,0,{dim - .12:.2f}) 0%,'
            f'rgba(0,0,0,{dim + .1:.2f}) 40%,rgba(0,0,0,{dim + .1:.2f}) 70%,rgba(0,0,0,{dim - .05:.2f}) 100%)"></div>')


# ── the stamp: a perforated cream frame for a photo (owner inspo, 2026-12-04) ───────────────────────
STAMP_CREAM = "#F4F0E6"


def _stamp_mask(w, h, r=19, step=58):
    """An alpha mask: the full rectangle with a half-circle bitten out every `step` px along all four edges."""
    nx, ny = round(w / step), round(h / step); cs = []
    for i in range(nx + 1):
        x = i * w / nx; cs += [(x, 0), (x, h)]
    for j in range(1, ny):
        y = j * h / ny; cs += [(0, y), (w, y)]
    d = f"M0 0H{w}V{h}H0Z " + " ".join(f"M{x - r:.1f} {y:.1f}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z" for x, y in cs)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><path fill-rule="evenodd" d="{d}" fill="black"/></svg>'
    return "data:image/svg+xml," + urllib.parse.quote(svg)


def paperclip(x, y, rot):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:30;transform:rotate({rot}deg);filter:drop-shadow(3px 5px 0 rgba(0,0,0,.55))" '
            f'width="120" height="230" viewBox="0 0 60 115" fill="none" stroke-linecap="round">'
            f'<path d="M20 78V22a13 13 0 0 1 26 0v66a20 20 0 0 1-40 0V30" stroke="#E9E9E9" stroke-width="5"/>'
            f'<path d="M20 78V22a13 13 0 0 1 26 0v66a20 20 0 0 1-40 0V30" stroke="#8d8d8d" stroke-width="1.5"/></svg>')


def stamp(photo, cx, cy, iw, ih, rot, focus="50% 50%", pad=58, clip=None, z=10, paper=None):
    """A photo (absolute path) in a perforated stamp, centred on (cx, cy), inner photo iw x ih, tilted `rot` degrees.
    clip=(rot, dx, dy) adds a paperclip near the top-right corner, nudged by (dx, dy)."""
    w, h = iw + 2 * pad, ih + 2 * pad; m = _stamp_mask(w, h); x, y = cx - w / 2, cy - h / 2
    ph = "file:///" + photo.replace("\\", "/")
    out = (f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;z-index:{z};transform:rotate({rot}deg);'
           f'filter:drop-shadow(0 0 22px rgba(201,162,75,.45)) drop-shadow(5px 8px 0 rgba(0,0,0,.6))">'
           f'<div style="width:{w}px;height:{h}px;background:{paper or STAMP_CREAM};-webkit-mask:url(\'{m}\');mask:url(\'{m}\')"></div>'
           f'<img src="{ph}" style="position:absolute;left:{pad}px;top:{pad}px;width:{iw}px;height:{ih}px;object-fit:cover;object-position:{focus}"></div>')
    if clip:
        out += paperclip(x + w - 150 + clip[1], y - 70 + clip[2], clip[0])
    return out


def stars(Wd, Ht):
    return (f'<img src="{_url("stars_overlay.png")}" style="position:absolute;left:0;top:0;width:{Wd}px;height:{Ht}px;object-fit:cover;z-index:1">')


def lights_top(Wd, dy=0, center=True):
    """The owner's garland across the top: three copies of the lights cluster, turned so the wire runs along
    the edge and into the top-right corner."""
    return (img("lights.png", -95, -120 + dy, w=330, rot=78, z=4)
            + (img("lights.png", 430, -190 + dy, w=360, rot=-96, z=4) if center else "")   # the top-centre cluster sits behind a small logo
            + img("lights.png", Wd - 250, -70 + dy, w=360, rot=12, z=4)
            + img("lights.png", Wd - 200, 170 + dy, w=300, rot=104, z=4))


def _outline(px=4, color="#FFFFFF"):
    """A hard outline traced round an image's alpha: eight unblurred drop-shadows (CSS filter, applied before the rotate)."""
    offs = [(px, 0), (-px, 0), (0, px), (0, -px), (px * .7, px * .7), (-px * .7, px * .7), (px * .7, -px * .7), (-px * .7, -px * .7)]
    return "filter:" + " ".join(f"drop-shadow({x:.1f}px {y:.1f}px 0 {color})" for x, y in offs) + ";"


GIFT_EDGE = _outline(4)   # owner, 2026-12-03: "give the gifts border"


def gift_pile(Ht, Wd=W, edge=None):
    """The pile bleeding off the bottom (reference: top of the pile at 82% of the height). Canes stand
    BEHIND the gifts, holly sits ON them."""
    b = Ht
    return "".join([
        img("candy_cane.png", 30, b - 215, h=210, rot=-8, z=20, extra=edge or ""),
        img("candy_cane.png", 350, b - 250, h=185, rot=-4, z=20, extra=edge or ""),
        img("candy_cane.png", 548, b - 240, h=180, rot=6, z=20, flip=True, extra=edge or ""),
        img("candy_cane.png", Wd - 230, b - 215, h=220, rot=8, z=20, extra=edge or ""),
        img("gift_2.png", -70, b - 120, w=240, rot=-4, z=21, extra=edge or GIFT_EDGE),
        img("gift_3.png", 100, b - 185, w=320, rot=3, z=22, extra=edge or GIFT_EDGE),
        img("gift_1.png", 400, b - 210, w=300, rot=-3, z=22, extra=edge or GIFT_EDGE),
        img("gift_2.png", 630, b - 195, w=310, rot=4, z=21, extra=edge or GIFT_EDGE),
        img("gift_1.png", Wd - 200, b - 135, w=270, rot=-6, z=22, extra=edge or GIFT_EDGE),
        img("holly.png", 180, b - 240, w=150, rot=-12, z=24),
        img("holly.png", Wd - 345, b - 225, w=150, rot=10, z=24),
    ])


def footer_strip(Ht, Wd=W, text=None, bottom=14):
    """The footer pill: the owner's strip, rebuilt so its left cell can carry a longer line (owner, 2026-12-04:
    'Your ticket supports Children's Education and Health' replaces 'All for charity'). The LIVE and AQUATERRA
    marks are crops of the owner's own strip (kit/footer_live.png, footer_aq.png), not redrawn; the frame is the
    strip's: near-black fill, thin gold keyline, full pill radius."""
    text = text or FACTS["cause"]
    w, h = 860, 104
    h_svg = f'<img src="{_url("footer_heart.png")}" style="display:inline-block;position:static;height:24px;width:auto;vertical-align:-3px;margin-left:9px">'  # the strip's own heart
    rows = ("YOUR TICKET SUPPORTS", "CHILDREN'S EDUCATION", "AND WELFARE") if text == FACTS["cause"] else (text,)
    lines = "<br>".join(_html.escape(t) for t in rows) + h_svg   # the owner's own white heart, cropped from the strip (kit/footer_heart.png)
    return (f'<div style="position:absolute;left:{(Wd - w) // 2}px;top:{Ht - h - bottom}px;width:{w}px;height:{h}px;box-sizing:border-box;'
            f'display:flex;align-items:center;justify-content:space-between;padding:0 38px 0 40px;border-radius:999px;'
            f'background:#141414;border:3px solid #C9A24B;z-index:30">'
            f'<div style="font-family:NF;font-weight:700;font-size:23px;line-height:1.14;letter-spacing:{TRACK};color:#E9E9E9;text-align:center;'
            f'white-space:nowrap">{lines}</div>'
            f'<img src="{_url("footer_live.png")}" style="position:static;height:70px;width:auto">'
            f'<img src="{_url("footer_aq.png")}" style="position:static;height:50px;width:auto"></div>')


# ── kinds ─────────────────────────────────────────────────────────────────────────────────────────
import datetime as _dt
EVENT_DAY = _dt.date(2026, 12, 28)          # FACTS["date"] as a date, for the countdown


def link_pill(cy, text="LINK IN BIO", z=14, arrow="right", w=380):
    """A 'link in bio' pill in the footer pill's language: translucent dark glass, thin gold keyline, NeutralFace bold."""
    h = 62
    d = "M12 5v14M6 13l6 6 6-6" if arrow == "down" else "M5 12h14M13 6l6 6-6 6"
    return (f'<div style="position:absolute;left:{W // 2 - w // 2}px;top:{cy - h // 2}px;width:{w}px;height:{h}px;box-sizing:border-box;'
            f'display:flex;align-items:center;justify-content:center;gap:14px;border-radius:999px;'
            f'background:rgba(120,112,138,.55);border:2px solid #C9A24B;font-family:NF;font-weight:700;font-size:30px;'
            f'letter-spacing:{TRACK};color:#fff;line-height:1;z-index:{z}">'
            f'<span>{_html.escape(text)}</span>'
            f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" '
            f'stroke-linejoin="round"><path d="{d}"/></svg></div>')


def _heart_after(size=40, gap=10):
    return f'<div data-after="1" data-gap="{gap}" style="position:absolute;width:{size}px;height:{size}px;z-index:12">{heart(0, 0, size)}</div>'


def _frame(Wd, Ht, *middle, pile=True):
    return "".join([(photo_bg(Wd, Ht, *BG_PHOTO) if BG_PHOTO else ""), stars(Wd, Ht), lights_top(Wd), *middle] + ([gift_pile(Ht, Wd), footer_strip(Ht, Wd)] if pile else []))


def announce(F=FACTS):
    """The owner's poster, rebuilt, in its TEASER state (owner, 2026-12-01): the bold 'ticket sales open soon', 'more details to follow' and a link-in-bio pill. Time, date and venue are held back; they stay in FACTS for the other kinds."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(),
        line(F["soon"], 868, 780, bold=True),
        line(F["more"], 933, round(649 * len(F["more"]) / 24)),
        link_pill(1008))


def wa_poster(F=FACTS):
    """WhatsApp share poster: the teaser feed poster with a LINK BELOW pill (a WhatsApp forward has no bio; the link goes in the message under the image)."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(),
        line(F["soon"], 868, 780, bold=True),
        line(F["more"], 933, round(649 * len(F["more"]) / 24)),
        link_pill(1008, "LINK BELOW", arrow="down"))


def save_the_date(F=FACTS):
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(),
        line("SAVE THE DATE", 846, 420), line(F["date"], 922, 700, bold=True),
        line(f'{F["time"]}  /  {F["venue"]}', 995, 800))


def countdown(F=FACTS, days=None):
    """Title shrunk to the top so a giant day count can be the hero."""
    days = days if days is not None else (EVENT_DAY - _dt.date.today()).days
    if days < 0:
        raise ValueError(f"countdown: {F['date']} was {-days} day(s) ago")
    Wd, Ht = SIZES["feed"]
    unit = "DAY TO GO" if days == 1 else "DAYS TO GO"
    hero = [line(str(days), 715, 150 * len(str(days)), bold=True), line(unit, 860, 470, bold=True)] if days else [line("TODAY", 780, 640, bold=True)]
    return Wd, Ht, _frame(Wd, Ht, title(dy=-10, k=.72), *hero,
        line(f'{F["date"]}  /  {F["venue"]}', 928, 760))


def _col(icon, cx, h, top, bold, regular, size=34):
    """One info column: an icon (the kit's own look, edged like the gifts) over a bold line and a regular line, centred on cx."""
    iw, ih = _asset_size(icon)
    w = h * iw / ih
    tx = (f'font-family:NF;letter-spacing:{TRACK};color:#fff;white-space:nowrap;line-height:1;font-size:{size}px;'
          f'position:absolute;left:{cx - 540}px;width:{W}px;text-align:center;z-index:12;')
    y1 = top + h + 52
    return (img(icon, cx - w / 2, top + (h - h) / 2, h=h, z=11, extra=GIFT_EDGE)
            + f'<div style="{tx}top:{y1}px;font-weight:700">{_html.escape(bold)}</div>'
            + f'<div style="{tx}top:{y1 + size + 14}px;font-weight:700">{_html.escape(regular)}</div>')


def details(F=FACTS):
    """The when and where: calendar, clock and map pin over the date, time and venue (owner, 2026-12-05: 28 December 2026,
    4 PM to 9 PM, 60 Chowringhee Banquets). Title shrunk to the top like the countdown; three columns under it."""
    Wd, Ht = SIZES["feed"]
    t = F["time"].split(" TO ")
    return Wd, Ht, _frame(Wd, Ht, title(dy=-10, k=.72),
        _col("icon_calendar.png", 190, 205, 680, F["date"], F["year"]),
        _col("icon_clock.png", 540, 205, 680, t[0], "TO " + t[1]),
        _col("icon_pin.png", 880, 205, 680, F["venue_short"].rsplit(" ", 1)[0], F["venue_short"].rsplit(" ", 1)[1]))


def venue(F=FACTS):
    """Where and when, with the real place: the owner's photo of the courtyard in a stamp, and the owner's Google Calendar
    screenshot (MON 28, 4 to 9 PM, 60 Chowringhee Banquets) redrawn as a kit-style card lying across the stamp's edge."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(dy=-15, k=.52),
        stamp(os.path.join(PHOTOS, "venue_60_chowringhee.jpg"), 300, 790, 380, 480, -4, focus="50% 42%", clip=(-12, -330, 40)),
        img("icon_card_calendar.png", 540, 505, w=478, rot=3, z=14, extra=GIFT_EDGE))


def tickets_open(F=FACTS):
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(),
        line("TICKETS ARE OPEN", 850, 700, bold=True), line("LINK IN BIO", 918, 300),
        line(f'{F["date"]}  /  {F["time"]}', 975, 560), line(F["venue"], 1022, 470))


def early_bird(F=FACTS, price="RS 650", opens="8TH DECEMBER", time="6 PM", head="EARLY BIRD TICKETS"):
    """Early bird ticket sale (owner, 2026-12-07: price 600rs per spot, changed to 650 the same day, date 8/12/2026, 6 PM; first called "phase 1", corrected to
    "early bird" the same day). The date and time are read as when the sale opens, since the event itself is FACTS["date"];
    price, sale date and time are arguments, not facts of the event."""
    Wd, Ht = SIZES["feed"]
    sale = f"ON SALE {opens}" + (f" \u00b7 {time}" if time else "")
    return Wd, Ht, _frame(Wd, Ht, title(),
        line(head, 866, 720, bold=True),
        line(price, 940, 170 * len(price) / 3.2, bold=True),
        line("PER SPOT", 998, 200, bold=True),
        line(sale, 1052, 600, rich=_on_sale(opens, time)))


def _on_sale(opens, time=""):
    day, rest = opens.split(" ")[0], " ".join(opens.split(" ")[1:])
    t = f' &middot; <b style="font-weight:700">{_html.escape(time)}</b>' if time else ""
    return f'ON SALE <b style="font-weight:700">{_html.escape(day)}</b> {_html.escape(rest)}{t}'


def early_bird_story(F=FACTS, price="RS 650", opens="8TH DECEMBER", time="6 PM", head="EARLY BIRD TICKETS"):
    """9:16 early bird story, laid out like story(): title below the lights, copy under it, the band ~1420-1680 left clear
    for Instagram's link sticker, footer pill lifted off the bottom edge. No link-in-bio pill: no link was given."""
    Wd, Ht = SIZES["story"]
    sale = f"ON SALE {opens}" + (f" \u00b7 {time}" if time else "")
    return Wd, Ht, "".join([(photo_bg(Wd, Ht, *BG_PHOTO) if BG_PHOTO else ""), stars(Wd, Ht), lights_top(Wd), title(dy=230, k=1.0),
        line(head, 1128, 860, bold=True),
        line(price, 1232, 170 * len(price) / 3.2 * 1.2, bold=True),
        line("PER SPOT", 1306, 250, bold=True),
        line(sale, 1372, 720, rich=_on_sale(opens, time)),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])


def _qr_card(cx, top, size=600, pad=22):
    """The payment QR on a white card with the kit's gold keyline. The QR (kit/qr_early_bird.png) is the owner's HDFC SmartHub
    merchant code rebuilt module-for-module from their screenshot (61x61 grid, 4-module quiet zone) and decodes to the identical payload.
    Pure black on white; verified by decode after render."""
    return (f'<div style="position:absolute;left:{cx - size // 2}px;top:{top}px;width:{size}px;height:{size}px;box-sizing:border-box;'
            f'padding:{pad}px;background:#fff;border:6px solid #C9A24B;border-radius:34px;z-index:14">'
            f'<img src="{_url("qr_early_bird.png")}" style="position:static;width:100%;height:100%;image-rendering:pixelated;display:block"></div>')


GOLD = "#F0C04A"      # the bright gold of the kit's starburst; the card keyline stays #C9A24B


def _info_row(icon, text, cy, size=30, z=12):
    """One info row: a kit icon then NeutralFace regular text, the pair centred on the canvas (the Disco Diwali payment poster's date / venue / time block)."""
    ih = size + 6
    if icon is None:      # a continuation line with no icon
        return (f'<div style="position:absolute;left:0;width:{W}px;top:{cy - ih // 2}px;height:{ih}px;display:flex;align-items:center;justify-content:center;'
                f'font-family:NF;font-weight:400;font-size:{size}px;letter-spacing:{TRACK};color:#fff;white-space:nowrap;line-height:1;z-index:{z}">{_html.escape(text)}</div>')
    iw = ih * _asset_size(icon)[0] / _asset_size(icon)[1]
    return (f'<div style="position:absolute;left:0;width:{W}px;top:{cy - ih // 2}px;height:{ih}px;display:flex;align-items:center;justify-content:center;gap:12px;'
            f'font-family:NF;font-weight:400;font-size:{size}px;letter-spacing:{TRACK};color:#fff;white-space:nowrap;line-height:1;z-index:{z}">'
            f'<img src="{_url(icon)}" style="position:static;height:{ih}px;width:{iw:.0f}px"><span>{_html.escape(text)}</span></div>')


def early_bird_pay(F=FACTS, price="RS 650", slots=60, payee="TERRAROOTS"):
    """Early bird PAYMENT QR poster, in the standard Starry Night frame (owner, 2026-12-08: the Disco Diwali payment poster was given only as the
    reference for the INFORMATION: SCAN TO PAY, early bird + slots, price, QR, payee, date / venue / time; "don't change anything in the footer",
    keep the gift boxes, use the same Starry Night branding). So the frame is `_frame`'s: stars, lights (top-centre cluster dropped, owner), the full
    gift pile and the footer strip untouched; the title is small at the top so the QR can be large. Feed 1080x1350 (also the WhatsApp size).
    The QR is the owner's merchant code (kit/qr_early_bird.png, rebuilt module-for-module, decodes to the identical payload)."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, "".join([stars(Wd, Ht), lights_top(Wd, center=False), title(dy=-6, k=.32),
        line(f"EARLY BIRD \u00b7 {slots} SLOTS", 342, 640, bold=True),
        line(f"{price} PER SLOT", 402, 480, bold=True),
        _qr_card(Wd // 2, 438, size=480, pad=20),
        line(payee, 944, 230, bold=True),
        _info_row("icon_calendar.png", F["date"] + " " + F["year"], 982, size=26),
        _info_row("icon_pin.png", F["venue_short"], 1014, size=26),
        _info_row(None, "ON THE ROOFTOP, UNDER THE SKY", 1044, size=26),
        _info_row("icon_clock.png", F["time"], 1076, size=26),
        gift_pile(Ht, Wd), footer_strip(Ht, Wd)])


def _phase_lines(price, day, month, time, head, extra, story):
    """The three loud lines (head, date, price), PER SPOT, and an optional extra line (spot count), for feed or story."""
    when = f"ON THE {day} {month}" + (f", {time}" if time else "")
    if story:
        dy = -40 if extra else 0
        out = [line(head, 820 + dy, 940, bold=True), line(when, 965 + dy, 900, bold=True),
               line(price, 1168 + dy, 960, bold=True), line("PER SPOT", 1332 + dy, 360, bold=True)]
        if extra:
            out.append(line(extra, 1396, 300, bold=True))
        return out
    dy = -18 if extra else 0
    out = [line(head, 494 + dy, 840, bold=True), line(when, 622 + dy, 860, bold=True),
           line(price, 816 + dy, 940, bold=True), line("PER SPOT", 976 + dy, 330, bold=True)]
    if extra:
        out.append(line(extra, 1052, 280, bold=True))
    return out


def phase1(F=FACTS, price="RS 750", day="11TH", month="DECEMBER", time="6 PM", head="PHASE ONE", extra=None):
    """Phase 1 ticket sale (owner, 2026-12-10: Rs 750, on sale 11/12/2026, 6 PM), laid out like the owner's Disco Diwali phase-one poster:
    the headline, the date and the price are the three loud lines, the logo steps back. Type only, in NeutralFace; none of that poster's ground,
    ticket art or logo is used. The photo ground, when wanted, is BG_PHOTO."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(dy=-30, k=.4, deco=False, tree=False), *_phase_lines(price, day, month, time, head, extra, False))


def phase1_story(F=FACTS, price="RS 750", day="11TH", month="DECEMBER", time="6 PM", head="PHASE ONE", extra=None):
    """9:16 cut: same lines, the band ~1420-1680 left clear for Instagram's link sticker."""
    Wd, Ht = SIZES["story"]
    return Wd, Ht, "".join([(photo_bg(Wd, Ht, *BG_PHOTO) if BG_PHOTO else ""), stars(Wd, Ht), lights_top(Wd), title(dy=60, k=.68, deco=False, tree=False),
        *_phase_lines(price, day, month, time, head, extra, True), gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])


def phase2(F=FACTS): return phase1(F, price="RS 850", day="14TH", head="PHASE TWO")
def phase2_story(F=FACTS): return phase1_story(F, price="RS 850", day="14TH", head="PHASE TWO")


# Phase 3 (owner, 2026-12-19): Rs 900 per spot, on the 20th of December, 6 PM onwards
def phase3(F=FACTS): return phase1(F, price="RS 900", day="20TH", time="6 PM ONWARDS", head="PHASE THREE")
def phase3_story(F=FACTS): return phase1_story(F, price="RS 900", day="20TH", time="6 PM ONWARDS", head="PHASE THREE")


def community_phase(F=FACTS):
    """Community phase (owner, 2026-12-10: Rs 700, 11th December, 50 spots). No sale time was given, so none is shown."""
    return phase1(F, price="RS 700", time="", head="COMMUNITY PHASE", extra="50 SPOTS")


def community_phase_story(F=FACTS):
    return phase1_story(F, price="RS 700", time="", head="COMMUNITY PHASE", extra="50 SPOTS")


def sold_out(F=FACTS):
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(),
        line("SOLD OUT", 870, 640, bold=True), line(f'SEE YOU ON {F["date"]}', 965, 600))   # the footer carries the cause line


def group_full(F=FACTS, n=1):
    """WhatsApp 'group N is full' poster: the Disco Diwali sold-out beat (small group tag, huge IS FULL, a wink line, details to follow) in the Starry Night kit."""
    Wd, Ht = SIZES["feed"]
    return Wd, Ht, _frame(Wd, Ht, title(),
        line(f"GROUP {n}", 828, 250, bold=True),
        line("IS FULL", 928, 600, bold=True),
        line("THAT WAS FAST. YOU DID THIS.", 1038, 600, bold=True),
        line(F["more"], 1090, 400))


def story(F=FACTS):
    """9:16, in the teaser state of the announcement (owner, 2026-12-04): title pushed down below the lights, the
    bold 'ticket sales open soon' and 'more details to follow' with air round them, the band ~1420-1680 left clear
    for Instagram's link sticker, with the link-in-bio pill just above it (owner, 2026-12-04), and the footer pill
    lifted a little off the bottom edge."""
    Wd, Ht = SIZES["story"]
    return Wd, Ht, "".join([(photo_bg(Wd, Ht, *BG_PHOTO) if BG_PHOTO else ""), stars(Wd, Ht), lights_top(Wd), title(dy=230, k=1.0),
        line(F["soon"], 1180, 860, bold=True),
        line(F["more"], 1262, round(649 * len(F["more"]) / 24 * 1.12)),
        link_pill(1376), gift_pile(Ht, Wd), footer_strip(Ht, Wd, bottom=52)])


def _black_fill(name):
    """The kit lockup with every white (bright, low-saturation) pixel turned black and the reds and gold left
    alone: 'fill the starry night logo black' (owner, 2026-12-18). Cached beside the kit as <name>_blk.png."""
    import numpy as np
    from PIL import Image
    out = name.replace(".png", "_blk.png")
    dst = os.path.join(ROOT, "engine", "assets", "starry_night", "kit", out)
    if not os.path.exists(dst):
        a = np.array(Image.open(os.path.join(ROOT, "engine", "assets", "starry_night", "kit", name)).convert("RGBA")).astype(float)
        rgb = a[..., :3]; mx, mn = rgb.max(-1), rgb.min(-1)
        sat = (mx - mn) / (mx + 1e-6)
        k = np.clip((mn - 120) / 135, 0, 1) * np.clip(1 - sat * 3, 0, 1)
        a[..., :3] = rgb * (1 - k)[..., None]
        Image.fromarray(a.astype("uint8"), "RGBA").save(dst)
    return out


def _ink_outline(html, px=5):
    """White lettering needs an edge on a white ground: a hard ink outline traced round the title (the kit's own
    white fill stays untouched)."""
    sh = " ".join(f"drop-shadow({dx}px {dy}px 0 #0A0A0A)" for dx, dy in ((px, 0), (-px, 0), (0, px), (0, -px)))
    return f'<div style="filter:{sh};position:absolute;inset:0;z-index:8">{html}</div>'


def wa_dp(F=FACTS, label=None, photo=None, white=False, ground=None):
    """WhatsApp group DP: a square the app crops to a CIRCLE. The title shrunk to sit between the two borders the
    poster has (the garland along the top, the gift pile along the bottom), centred on the block's real centre
    (531, 427: tree to 3.0, starry top to Night bottom, 1010x712). Owner, 2026-12-03: "give the top and bottom
    border of elements to the pfp". The circle crop eats the corners, so both borders are pulled in toward the
    middle and the title keeps every corner inside r=540."""
    Wd, Ht = SIZES["square"]
    k = .62                                   # half-diagonal 618*.62 = 383, well inside r=540 and clear of both borders
    cy = 520
    return Wd, Ht, "".join([('<div style="position:absolute;inset:0;background:#fff;z-index:0"></div>' if white else f'<div style="position:absolute;inset:0;background:{ground};z-index:0"></div>' if ground else photo_bg(Wd, Ht, *photo) if photo else ""), stars(Wd, Ht), lights_top(Wd, dy=95), gift_pile(Ht, Wd, edge=_outline(4, "#0A0A0A") if white else None),
                            title(dx=(540 - BLOCK_C[0]) * k, dy=cy - 71 - (BLOCK_C[1] - 71) * k, k=k, black=True) if white
                            else title(dx=(540 - BLOCK_C[0]) * k, dy=cy - 71 - (BLOCK_C[1] - 71) * k, k=k)]
                           + ([line(label, 783, 220, bold=True).replace("color:#fff", "color:#0A0A0A" if white else "color:#fff")] if label else []))


def wa_dp_stall(F=FACTS):
    """WhatsApp DP for the Starry Night stall: the group DP with a bold STALL line under the title (owner, 2026-12-17)."""
    return wa_dp(F, label="STALL")


def wa_dp_stall_photo(F=FACTS):
    """The stall DP over the owner's Starry Night 2.0 crowd photo (owner confirmed showing the crowd, 2026-12-18), under a black
    scrim so the title and STALL keep their contrast (owner, 2026-12-17: "use any photo of the stalls")."""
    return wa_dp(F, label="STALL", photo=("stall_sn2_crowd.jpg", "50% 50%", .4))


def wa_dp_stall_white(F=FACTS):
    """The stall DP on a plain white ground (owner, 2026-12-18: "make the bg white"). The kit's title and the
    STALL line are white-on-black by design, so the title is filled black (the kit lockup, whites turned black), the gifts get a black border, and STALL turns ink; the noise
    layer still runs on top (it inverts on white)."""
    return wa_dp(F, label="STALL", white=True)


TEAM_RED = "#B5121B"     # candy red, deepened so the kit's red candy stripes and bulbs still read against it


def wa_dp_team(F=FACTS):
    """WhatsApp DP for the Starry Night team group: the group DP on a red ground (owner, 2026-12-18), with a
    TEAM line under the title like the stall DP."""
    return wa_dp(F, label="TEAM", ground=TEAM_RED)


def welcome(F=FACTS):
    """A3 portrait (1:1.414) welcome poster: the owner's stack with the title at the top and WELCOME as the single bold
    line under it. Time, venue and date are left out on purpose (owner, 2026-12: a welcome poster carries no event
    details); the footer strip already carries the charity line."""
    Wd, Ht = SIZES["a3"]
    return Wd, Ht, _frame(Wd, Ht, title(dy=55), line("WELCOME", 1060, 640, bold=True))


def _pile_wide(Hp, Wp):
    """The gift pile for a landscape card: the kit's gifts, canes (behind) and holly (on top), repeated along the width,
    low enough (about 200 px) to leave a landscape card its middle. Inked edges, as on a white ground."""
    ink = _outline(4, "#0A0A0A"); out = []
    for i, x in enumerate(range(-50, Wp, 175)):
        out.append(img("candy_cane.png", x + 70, Hp - 150 - (i % 2) * 14, h=135, rot=(-8, 6, -4, 8)[i % 4], flip=i % 3 == 1, z=20, extra=ink))
    for i, x in enumerate(range(-50, Wp, 175)):
        g = ("gift_2.png", "gift_3.png", "gift_1.png")[i % 3]
        out.append(img(g, x, Hp - 92 - (i % 2) * 24, w=215, rot=(-4, 3, -3, 4)[i % 4], z=22, extra=ink))
    for i, x in enumerate(range(30, Wp, 350)):
        out.append(img("holly.png", x, Hp - 150, w=105, rot=(-12, 10)[i % 2], z=24))
    return "".join(out)


def _card(inner, Wd, Ht, pile=True):
    """The printed stall-sign card shared by the A3 landscape signs: white card, black pinstripe frame, rounded panel with the garland in the
    corners, the black title, inked gift pile and the LIVE / AQUATERRA pill. `inner(Wp, Hp)` returns the middle (the sign's own copy)."""
    inset, band = 14, 64
    px, py = inset + band, inset + band
    Wp, Hp = Wd - 2 * px, Ht - 2 * py
    ink = "#0A0A0A"
    frame = (f'<div style="position:absolute;left:{inset}px;top:{inset}px;right:{inset}px;bottom:{inset}px;background:{ink};'
             f'background-image:repeating-linear-gradient(90deg,transparent 0 34px,rgba(255,255,255,.3) 34px 36px)"></div>')
    pill = (f'<div style="position:absolute;left:{Wp // 2 - 215}px;top:{Hp - 118}px;width:430px;height:82px;box-sizing:border-box;border-radius:999px;'
            f'background:#141414;border:3px solid #C9A24B;display:flex;align-items:center;justify-content:space-evenly;z-index:30">'
            f'<img src="{_url("footer_live.png")}" style="position:static;height:56px;width:auto"><img src="{_url("footer_aq.png")}" style="position:static;height:40px;width:auto"></div>')
    panel = (f'<div style="position:absolute;left:{px}px;top:{py}px;width:{Wp}px;height:{Hp}px;background:#fff;border-radius:46px;overflow:hidden;z-index:2">'
             + lights_top(Wp, center=False) + title(dx=Wp // 2 - 531, dy=34, k=.34, black=True) + inner(Wp, Hp) + _pile_wide(Hp, Wp) + pill + '</div>')
    return Wd, Ht, "<!--no-noise-->" + '<div style="position:absolute;inset:0;background:#fff;z-index:0"></div>' + frame + panel


def _black(h):
    return h.replace("color:#fff", "color:#0A0A0A")


def sign_period_pain(F=FACTS, photo=None):
    """A3 LANDSCAPE stall sign in the printed stall-sign format (the Photobooth sign, photographed on the day). Owner, 2026-12-28:
    "A3 landscape and keep it simple with just the name of the stall". The name is the only copy: no tagline, price or rule is
    printed. `photo` (absolute path) fills a round photo slot above the name, as on the Photobooth sign; there is no Period Pain
    Simulator photo in the repo, so by default the name takes that room."""
    Wd, Ht = SIZES["a3_land"]
    def inner(Wp, Hp):
        circle = ""
        if photo:
            d = 330
            circle = (f'<div style="position:absolute;left:{Wp // 2 - d // 2}px;top:268px;width:{d}px;height:{d}px;border-radius:50%;'
                      f'border:5px solid #0A0A0A;box-sizing:border-box;overflow:hidden;z-index:10">'
                      f'<img src="file:///{photo.replace(chr(92), "/")}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>')
        ys = (650, 760, 760) if photo else (450, 592, 900)
        return circle + _black(line("PERIOD PAIN", ys[0], ys[2] if not photo else 760, bold=True, cx=Wp // 2, bw=Wp)) + \
            _black(line("SIMULATOR", ys[1], ys[2] if not photo else 760, bold=True, cx=Wp // 2, bw=Wp))
    return _card(inner, Wd, Ht)


def _no_entry_sign(cx, cy, d):
    """The prohibition sign in the kit's candy red, with the kit's own candy cane lying across it as the bar (the joke), inked like the
    gifts. Not in the owner's kit as a shape, so it is plain geometry; only the cane is the owner's art."""
    r = d / 2; ring = d * .105
    svg = (f'<svg style="position:absolute;left:{cx - r}px;top:{cy - r}px;z-index:10" width="{d}" height="{d}" viewBox="0 0 {d} {d}">'
           f'<circle cx="{r}" cy="{r}" r="{r - 3}" fill="#0A0A0A"/><circle cx="{r}" cy="{r}" r="{r - 3 - 4}" fill="{RED}"/>'
           f'<circle cx="{r}" cy="{r}" r="{r - 4 - ring}" fill="#fff"/></svg>')
    ch = d * .98
    cane = img("candy_cane.png", cx - ch * 337 / 554 / 2, cy - ch / 2 - 22, h=ch, rot=55, z=12, extra=_outline(4, "#0A0A0A"))
    return svg + cane


def sign_no_entry(F=FACTS):
    """A3 LANDSCAPE joke sign, same printed card as the stall signs (owner, 2026-12-28: "a funny signage that says no entry").
    The no-entry symbol is barred by a candy cane; the gag line is invented copy, makes no claim about the event."""
    Wd, Ht = SIZES["a3_land"]
    def inner(Wp, Hp):
        return (_no_entry_sign(290, 560, 340)
                + _black(line("NO ENTRY", 470, 640, bold=True, cx=840, bw=Wp))
                + _black(line("EVEN SANTA HAD TO", 580, 560, bold=True, cx=840, bw=Wp))
                + _black(line("USE THE OTHER DOOR.", 645, 560, bold=True, cx=840, bw=Wp)))
    return _card(inner, Wd, Ht)


KINDS = {"sign_no_entry": sign_no_entry, "sign_period_pain": sign_period_pain, "welcome": welcome, "announce": announce, "save_the_date": save_the_date, "countdown": countdown,
         "details": details, "venue": venue, "tickets_open": tickets_open, "early_bird": early_bird,
         "early_bird_story": early_bird_story, "phase1": phase1, "phase1_story": phase1_story, "phase2": phase2, "phase2_story": phase2_story, "phase3": phase3, "phase3_story": phase3_story, "community_phase": community_phase, "community_phase_story": community_phase_story, "early_bird_pay": early_bird_pay, "sold_out": sold_out, "story": story, "wa_dp": wa_dp, "wa_dp_stall": wa_dp_stall, "wa_dp_stall_photo": wa_dp_stall_photo, "wa_dp_stall_white": wa_dp_stall_white, "wa_dp_team": wa_dp_team,
         "wa_poster": wa_poster, "group_full": group_full}


async def render(kinds=None, out_dir=None, scale=2):
    from playwright.async_api import async_playwright
    from boot import launch
    out_dir = os.path.abspath(out_dir or os.path.join(ROOT, "out", "starry_night", "sn3"))
    os.makedirs(os.path.join(out_dir, "_html"), exist_ok=True); done, missing = [], []
    async with async_playwright() as pw:
        br = await launch(pw, args=["--allow-file-access-from-files", "--no-sandbox"]); pg = await br.new_page(device_scale_factor=scale)
        for k in (kinds or KINDS):
            try: Wd, Ht, body = KINDS[k]()
            except ValueError as e: missing.append(f"{k} ({e})"); continue
            hp = os.path.join(out_dir, "_html", k + ".html"); open(hp, "w", encoding="utf-8").write(page(Wd, Ht, body))
            await pg.set_viewport_size({"width": Wd, "height": Ht}); await pg.goto("file:///" + hp.replace("\\", "/"))
            await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(400)
            bad = await pg.evaluate("()=>[...document.images].filter(i=>!i.naturalWidth).map(i=>decodeURIComponent(i.src))")
            if bad:
                missing += [f"{k} needs {os.path.basename(b)}" for b in bad]; continue
            out = os.path.join(out_dir, k + ".png"); await pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": Wd, "height": Ht})
            done.append(out); print("saved", out)
        await br.close()
    if missing:      # used to save a poster with a broken-image icon in it, and exit 0
        raise RuntimeError("not rendered: " + "; ".join(missing) + ". (The owner's photos are git-ignored: copy them into engine/assets/starry_night/photos/.)")
    return done


if __name__ == "__main__":
    import sys
    import sn_carousel, sn_poster as _sn          # noqa: F401  registers the carousel kinds on the imported module, not on __main__
    bad = [k for k in sys.argv[1:] if k not in _sn.KINDS]
    if bad:
        sys.exit(f"unknown kind(s) {bad}. Known: {', '.join(sorted(_sn.KINDS))}")
    try:
        asyncio.run(_sn.render(sys.argv[1:] or list(KINDS)))
    except RuntimeError as e:                     # missing photos: a sentence, not a traceback
        sys.exit(str(e))
