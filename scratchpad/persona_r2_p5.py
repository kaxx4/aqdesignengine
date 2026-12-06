"""Persona test r2/p5 -- Workflow C, STORY 1080x1920, dept=welfare.
Brief: "story for insta about our sunderbans medical camps, want people to donate / volunteer
for the next one".  Facts used (sourced): 12 field visits, 95 volunteers, 1,600+ medical
checkups, Rs 105,000+ donations.  No dates, venues or other numbers.

STYLE 2022ebef4ffad5 (seed 21): three IDENTICAL cards cascade-stacked, back copies offset AWAY
from the front card, tucked into a half-open envelope, ringed by object stickers on a grainy
solid ground.

compare.geometry of the reference (736x1308, so SAME frame as a story; coords are fractions):
  bbox x .056-.991 / y .090-.964, margins L .056 R .009 T .090 B .036, centroid (.50,.535),
  coverage .50, vertical ratio 2.54:1.  Stack+envelope occupy y .26-.76 (rows 3-8 of the grid are
  solid in columns 1-7); title sits y .09-.20; footer y .88-.96.

ADAPTATIONS (precedence ladder, CLAUDE.md s2):
 * IG STORY SAFE ZONE (core.STORY_SAFE 220 top / 280 bottom). The reference puts its title at
   y=.09 (173px) and its reservations footer at y=.88-.96 (1690-1840px): BOTH inside Instagram's
   covered strips. Everything is re-flowed into 220..1640: title y .17-.28, stack+envelope
   y .33-.73, CTA y .77-.84. The vertical ratio goes from 2.54:1 to ~1.1:1 (a less top-heavy
   frame) -- stated, not hidden.
 * Ground is the fixed welfare mint (#1B8A5A), not the reference's red. Cards stay black-on-white.
 * "Three identical event cards": each shows the same stat headline "1,600+ CHECKUPS" + the same
   real Sundarban photo (core.PHOTOS['edu'], ink-treated, captioned SUNDERBANS only -- NOT as a
   medical camp).  The reference's 'illustration' slot = that photo.
 * Reference's drink/disco-ball/bottle stickers (object stickers) = the three FACT stickers
   (95 volunteers, 12 field visits, Rs 105,000+) + two doodles (medical plus, mangrove leaf).
 * Colour count: mint ground + white + sky + cream + lemon + pink + tomato + ink = 8 vs the
   recipe's "one hero colour for the ground". Over the stated count; spirit kept (every hue is
   punctuation, ground is the only flood).
 * Instrument Serif: ONE accent word ("you").
"""
import asyncio, os, sys, importlib.util, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); lay = load("layout")
shapes = load("shapes"); tex = load("tex")

VERSION = os.environ.get("P5_V", "v1")
W, H = core.SIZES["story"]              # 1080 x 1920
M = 64
A = core.ACCENTS
GREEN = core.accent_for("welfare")      # #1B8A5A
PINK, LEMON, TOMATO, SKY = A[0], A[2], A[3], A[4]
INK, CREAM, PAPER = core.INK, core.CREAM, core.PAPER
SAFE_T, SAFE_B = core.STORY_SAFE
LIM_B = H - SAFE_B                      # 1640

def dood(kind, x, y, size, fill, rot=0, z=9, tag="dood"):
    return (f'<div class="measure" data-tag="{tag}" style="position:absolute;top:{y}px;left:{x}px;width:{size}px;height:{size}px;'
            f'z-index:{z}">{dd.stamp(kind, fill, rot=rot)}</div>')

def sticker_div(svg, x, y, size, tag, z=10):
    return (f'<div class="measure" data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;'
            f'width:{size}px;height:{size}px;z-index:{z}">{svg}</div>')

# ---------------------------------------------------------------- 1. MEASURE
TITLE1, TITLE2_PLAIN = "THE NEXT CAMP", "NEEDS"
TITLE2_HTML = ('NEEDS <span style="font-family:var(--s);font-style:italic;font-weight:400;'
               'text-transform:none">you</span>')
CARD_T = "1,600+ CHECKUPS"
async def measure():
    d = lambda t, s=100, w=900, **k: dict(text=t, font="d", size=s, weight=w, line_height=.88, **k)
    items = [
        d(TITLE1), d(TITLE2_HTML),                                   # 0,1
        d(CARD_T),                                                   # 2
        d("DONATE", 46), d("VOLUNTEER", 46),                         # 3,4
        dict(text="@ngo.aquaterra  ·  ngoaquaterra.com", font="m", size=22, weight=700),  # 5
        dict(text="SUNDERBANS MEDICAL CAMPS", font="m", size=18, weight=700, letter_spacing="0.14em"),  # 6
        dict(text="SUNDERBANS", font="m", size=16, weight=700, letter_spacing="0.1em"),   # 7
        d("95", 100, 800), d("VOLUNTEERS", 100, 800),               # 8,9
        d("12", 100, 800), d("FIELD", 100, 800),             # 10,11
        d("₹105,000+", 100, 800), d("DONATED", 100, 800), d("VISITS", 100, 800),          # 12,13,14
    ]
    return await B.measure_text(items, W, H)

# ---------------------------------------------------------------- 2. BUILD
async def main():
    async with B.session():
        m = await measure()
        names = "t1 t2 card ch_d ch_v foot eyebrow cap n95 volu n12 fld rs don vis".split()
        for n, r in zip(names, m):
            print(n, {k: round(r[k], 1) if isinstance(r[k], float) else r[k]
                      for k in ("w", "h", "text_w", "glyph_w", "glyph_h", "lines")})
        await build(dict(zip(names, m)))

async def build(m):
    elements, parts = [], []
    ignore = set()
    def ign(*labels):
        import itertools
        for a, b in itertools.combinations(labels, 2):
            ignore.add(frozenset({a, b}))

    # ---- ground
    parts.append(f'<div style="position:absolute;inset:0;background:{GREEN}"></div>')
    parts.append(f'<div style="position:absolute;inset:0;{tex.grain(0.22, 0.9, 2)};'
                 f'mix-blend-mode:multiply;z-index:1"></div>')

    # ---- top row: logo (dark pill, the NEW helper) + eyebrow, both below the 220 safe line
    LOGO_Y = SAFE_T + 20                                    # 240
    parts.append(B.logo(dark=True, x=M, y=LOGO_Y))
    lb = B.logo_box(dark=True, x=M, y=LOGO_Y)
    elements.append(("logo",) + tuple(lb))
    eb = m["eyebrow"]
    eb_y = lb[1] + (lb[3] - eb["h"]) // 2
    parts.append(f'<span class="measure" data-tag="eyebrow" style="position:absolute;right:{M}px;top:{eb_y}px;'
                 f'font-family:var(--m);font-weight:700;font-size:18px;letter-spacing:.14em;color:{INK};'
                 f'white-space:nowrap;z-index:12">SUNDERBANS MEDICAL CAMPS</span>')
    elements.append(("eyebrow", W - M - eb["text_w"], eb_y, eb["text_w"], eb["h"]))

    # ---- title: two lines, sized from the MEASURED width (column left of the burst)
    COL_W = 690
    s1 = 100 * COL_W / m["t1"]["text_w"]
    s2 = 100 * COL_W / m["t2"]["text_w"]
    s_t = int(min(s1, s2))
    it = await B.measure_text([
        dict(text=TITLE1, font="d", size=s_t, weight=900, line_height=.88),
        dict(text=TITLE2_HTML, font="d", size=s_t, weight=900, line_height=.88)], W, H)
    t1, t2 = it
    print("title size", s_t, t1["glyph_w"], t1["glyph_h"], t2["glyph_w"], t2["glyph_h"])
    ty = lb[1] + lb[3] + 40
    for tag, html, tm, y in (("title1", TITLE1, t1, ty), ("title2", TITLE2_HTML, t2, ty + t1["h"] + 2)):
        parts.append(f'<div class="measure" data-tag="{tag}" style="position:absolute;left:{M}px;top:{y}px;'
                     f'font-family:var(--d);font-weight:900;font-size:{s_t}px;line-height:.88;color:{INK};'
                     f'white-space:nowrap;z-index:12">{html}</div>')
        elements.append((tag, M, y, tm["glyph_w"], int(s_t * (1.2 if tag == "title2" else 1.1))))
    title_bottom = ty + t1["h"] + 2 + t2["h"]

    # ---- the three identical cards (back -> front), offset AWAY from the front card
    CW, CH = 620, 440
    def card(tag, x, y, rot, z):
        pad = 22
        t_s = int(100 * (CW - 2 * pad) / m["card"]["text_w"] * 0.98)
        t_h = int(t_s * .88)
        ph_y = pad + t_h + 14
        ph_h = CH - ph_y - pad
        cap = m["cap"]
        html = (f'<div class="measure" data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;'
                f'width:{CW}px;height:{CH}px;background:{PAPER};border:5px solid {INK};'
                f'box-shadow:10px 10px 0 {INK};transform:rotate({rot}deg);z-index:{z}">'
                f'<div style="position:absolute;left:{pad-5}px;top:{pad-5}px;font-family:var(--d);font-weight:900;'
                f'font-size:{t_s}px;line-height:.88;color:{INK};white-space:nowrap">{CARD_T}</div>'
                f'<div style="position:absolute;left:{pad-5}px;top:{ph_y-5}px;width:{CW-2*pad}px;height:{ph_h}px;'
                f'border:4px solid {INK};overflow:hidden">'
                f'{tex.photo_ink(core.PHOTOS["edu"], "width:100%;height:100%", focus="50% 35%")}'
                f'<span style="position:absolute;left:10px;top:10px;background:{CREAM};color:{INK};'
                f'border:3px solid {INK};border-radius:999px;padding:5px 14px;font-family:var(--m);'
                f'font-weight:700;font-size:16px;letter-spacing:.1em;white-space:nowrap">SUNDERBANS</span>'
                f'</div></div>')
        return html
    # front card low-right; mid card up-left of it; back card up-right of it
    stack_top = title_bottom + 112
    F = (310, stack_top + 250, 2)
    Mi = (96, stack_top + 120, -4)
    K = (372, stack_top, 3)
    parts.append(card("card_k", K[0], K[1], K[2], 3))
    parts.append(card("card_m", Mi[0], Mi[1], Mi[2], 4))
    parts.append(card("card_f", F[0], F[1], F[2], 5))
    for tag, c in (("card_k", K), ("card_m", Mi), ("card_f", F)):
        elements.append((tag,) + tuple(lay.rotated_bbox(c[0], c[1], CW, CH, c[2])))
    ign("card_k", "card_m", "card_f")

    # ---- the half-open envelope (z above the cards): left + right sky flaps, bottom cream
    EW, EH = 840, 360
    EX, EY = 120, F[1] + 250
    s = 8
    svg = (f'<svg width="{EW+s+8}" height="{EH+s+8}" viewBox="-4 -4 {EW+s+8} {EH+s+8}" style="overflow:visible" '
           f'xmlns="http://www.w3.org/2000/svg">'
           f'<polygon points="0,0 {EW/2},{EH/2} {EW},0 {EW},{EH} 0,{EH}" fill="{INK}" transform="translate({s},{s})"/>'
           f'<polygon points="0,0 {EW/2},{EH/2} 0,{EH}" fill="{SKY}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
           f'<polygon points="{EW},0 {EW/2},{EH/2} {EW},{EH}" fill="{SKY}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
           f'<polygon points="0,{EH} {EW/2},{EH/2} {EW},{EH}" fill="{CREAM}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
           f'</svg>')
    parts.append(f'<div class="measure" data-tag="envelope" style="position:absolute;left:{EX}px;top:{EY}px;'
                 f'width:{EW}px;height:{EH}px;z-index:6">{svg}</div>')
    elements.append(("envelope", EX, EY, EW + s, EH + s))
    ign("envelope", "card_k", "card_m", "card_f")

    # ---- fact stickers (shapes.sticker + fit_font) and two doodles
    def badge(kind_key, path, fill, size, rot, lines, tag, x, y, z=10):
        """lines: [(m_key, text, y, max_box)] each fitted to the silhouette."""
        inner, ok_all = "", True
        for key, text, ly, mx in lines:
            box, fits = shapes.fit_font(m[key]["text_w"], 100, kind_key, size, max_box=mx)
            ok_all &= fits
            inner += shapes.label(text, size=box, y=ly, fill=INK, weight=800)
        if not ok_all:
            print("WARN label does not fit", tag)
        svg = shapes.sticker(path, fill, size=size, rot=rot, inner=inner, detail="none", shadow=True)
        d = int(size * 1.12); o = (d - size) // 2
        elements.append((tag, x - o, y - o, d, d))
        return sticker_div(svg, x, y, size, tag, z)

    BS = 270
    bx, by = W - M - BS + 6, lb[1] + lb[3] + 30
    parts.append(badge("burst", shapes.starburst(10, 48, 33), LEMON, BS, 8,
                       [("n95", "95", 52, 30), ("volu", "VOLUNTEERS", 70, 12)], "burst95", bx, by))
    SS = 250
    sx, sy = M + 8, Mi[1] - SS + 30
    parts.append(badge("scallop", shapes.scallop(12, 46), PAPER, SS, -8,
                       [("n12", "12", 46, 26), ("fld", "FIELD", 62, 15), ("vis", "VISITS", 77, 15)], "visits12", sx, sy))
    RS = 290
    rx, ry = W - RS - 52, EY + EH - RS + 70
    parts.append(badge("shield", shapes.shield(100, 100), PINK, RS, 6,
                       [("rs", "₹105,000+", 46, 15), ("don", "DONATED", 66, 12)], "donate105", rx, ry))
    parts.append(dood("plus", 24, EY + EH - 150, 190, TOMATO, rot=-10, z=11, tag="plus"))
    elements.append(("plus", 14, EY + EH - 160, 215, 215))
    parts.append(dood("leaf", 18, EY - 70, 150, LEMON, rot=-18, z=11, tag="leaf"))
    elements.append(("leaf", 8, EY - 80, 185, 185))
    ign("burst95", "eyebrow"); ign("visits12", "card_m"); ign("donate105", "envelope")
    ign("plus", "envelope"); ign("leaf", "envelope", "card_m"); ign("leaf", "visits12")
    ign("burst95", "card_k")

    # ---- footer: two pill CTAs + handle line, all inside 1640
    cy = EY + EH + 54
    chips = []
    cx = M
    for tag, txt, key, bg in (("chip_d", "DONATE", "ch_d", LEMON), ("chip_v", "VOLUNTEER", "ch_v", PAPER)):
        pw = int(m[key]["text_w"]) + 2 * 34 + 6
        ph = int(m[key]["h"]) + 2 * 14 + 6
        chips.append((tag, txt, bg, cx, cy, pw, ph))
        cx += pw + 26
    for tag, txt, bg, x, y, pw, ph in chips:
        parts.append(f'<div class="measure" data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;'
                     f'width:{pw}px;height:{ph}px;background:{bg};border:3px solid {INK};border-radius:999px;'
                     f'box-shadow:5px 5px 0 {INK};display:flex;align-items:center;justify-content:center;z-index:12">'
                     f'<span style="font-family:var(--d);font-weight:900;font-size:46px;line-height:.88;color:{INK};'
                     f'white-space:nowrap">{txt}</span></div>')
        elements.append((tag, x, y, pw, ph))
    ph = chips[0][-1]
    foot = m["foot"]
    fy = cy + ph + 22
    parts.append(f'<span class="measure" data-tag="foot" style="position:absolute;left:{M}px;top:{fy}px;'
                 f'font-family:var(--m);font-weight:700;font-size:22px;color:{INK};z-index:12;white-space:nowrap">'
                 f'@ngo.aquaterra  ·  ngoaquaterra.com</span>')
    elements.append(("foot", M, fy, foot["text_w"], foot["h"]))
    print("layout: title bottom", title_bottom, "| stack top", stack_top, "| envelope", EY, EY + EH,
          "| chips", cy, cy + ph, "| foot bottom", fy + foot["h"], "| limit", LIM_B)

    inner = "".join(parts)
    html = B.page(W, H, GREEN, inner, grain=False)

    color_pairs = [("burst95", LEMON, GREEN, True), ("visits12", PAPER, GREEN, True),
                   ("donate105", PINK, SKY, True), ("envelope", SKY, GREEN, True),
                   ("card_f", PAPER, GREEN, True)]
    text_pairs = [("title", INK, GREEN, s_t, True), ("eyebrow", INK, GREEN, 18, True),
                  ("foot", INK, GREEN, 22, True), ("chip_d", INK, LEMON, 46, True),
                  ("chip_v", INK, PAPER, 46, True), ("card_title", INK, PAPER, 70, True),
                  ("burst_label", INK, LEMON, 24, True), ("shield_label", INK, PINK, 24, True),
                  ("scallop_label", INK, PAPER, 24, True)]
    containers = ("card_k", "card_m", "card_f", "envelope")
    cascade = [(K[0], K[1], CW, CH), (Mi[0], Mi[1], CW, CH), (F[0], F[1], CW, CH)]
    slug_dir = "out/persona/r2"
    os.makedirs(slug_dir, exist_ok=True)
    await B.render(html, f"{slug_dir}/p5_{VERSION}.png", W, H, elements=elements,
                   color_pairs=color_pairs, text_pairs=text_pairs, containers=containers,
                   collision_ignore=frozenset(ignore), cascade_stacks=[cascade],
                   page_bg=GREEN, expect_hero=True)
    print("done")

asyncio.run(main())
