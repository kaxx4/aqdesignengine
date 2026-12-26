"""Persona test r1/p4 -- Workflow C, LinkedIn 1200x628, dept=welfare.
Brief: "550+ welfare projects in five years, 10 lakh raised. clean, credible, not too insta-y".

STYLE 80cb7ed71a8cc9 (seed 11): stacked-caps headline LEFT, one thick winding ribbon RIGHT,
smiling starburst doodles clipped onto its bends.

RE-PROPORTION. The task note called the reference portrait. It is not: it measures 1199x675
(1.78:1), landscape, so it is already near LinkedIn's 1200x628 (1.91:1) and no re-proportioning of the
MECHANISM is needed (design.py printed no RE-PROPORTION block, correctly). Only the height shrinks
by 7%: the ribbon's three horizontal runs + two U-turns are kept, spaced to 628 instead of 675.
compare.geometry of the reference: bbox x .074-.970 / y 0-.999, centroid (.569,.540), coverage .416.
Mine is built to the same split: headline in the left ~45%, ribbon bleeding off top and bottom.

ADAPTATIONS (precedence ladder, CLAUDE.md s2):
 * Recipe says "exactly three colours (ink, ribbon, one warm accent)" yet also "two more accent
   colours" for the bursts. Self-contradictory. Built: ink + mint ribbon (fixed by
   accent_for('welfare')) + lemon + pink bursts = 4 hues. One over the stated count; the spirit
   (a disciplined, flat, three-weight palette) is kept.
 * Recipe's tagline is "the only other type on the page"; the brief needs a credibility line
   (programmes) and the URL footer, so there are three small type items, all lowercase Eina/mono.
 * Instrument Serif: ONE accent word ("five"), per s9, not a serif headline.
 * Craft layer (ink outline + hard shadow) put on the ribbon and bursts although the reference is flat
   vector: s9 'craft layer always on'.
"""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); lay = load("layout")
shapes = load("shapes"); tex = load("tex")

VERSION = os.environ.get("P4_V", "v1")
W, H = core.SIZES["linkedin"]          # 1200 x 628
M = 64
A = core.ACCENTS
GREEN = core.accent_for("welfare")     # #1B8A5A
LEMON, PINK = A[2], A[0]
INK = core.INK

LOGO_W = round(1332 / 225 * 32)        # logo.png aspect, drawn at height 32
COL_R = 540                            # right edge of the headline column

# ---------------------------------------------------------------- 1. MEASURE FIRST
async def measure():
    items = [
        {"text": "550+",     "font": "d", "size": 100, "weight": 900, "line_height": 0.86},
        {"text": "WELFARE",  "font": "d", "size": 100, "weight": 900, "line_height": 0.86},
        {"text": "PROJECTS", "font": "d", "size": 100, "weight": 900, "line_height": 0.86},
        {"text": 'in <span style="font-family:var(--s);font-style:italic;font-weight:400">five</span> years, ₹10 lakh+ raised.',
         "font": "e", "size": 30, "weight": 700, "line_height": 1.15},
        {"text": "teaching workshops, worksheets, food, plantation and animal welfare.",
         "font": "e", "size": 19, "weight": 500, "line_height": 1.35, "max_width": COL_R - M},
        {"text": "@ngo.aquaterra  ·  ngoaquaterra.com", "font": "m", "size": 13, "weight": 700},
    ]
    return await B.measure_text(items, W, H)

async def main():
    async with B.session():
        m = await measure()
        for it, r in zip(("num", "welfare", "projects", "tag", "desc", "foot"), m):
            print(it, {k: r[k] for k in ("w", "h", "text_w", "glyph_w", "glyph_h", "lines")})
        build(m)
        await go()

# ---------------------------------------------------------------- 2. LAYOUT
state = {}
def build(m):
    num, wel, pro, tag, desc, foot = m
    col_w = COL_R - M
    # one shared font-size for the two words; numeral bigger. Scale from MEASURED width.
    s_word = int(100 * min(col_w / wel["text_w"], col_w / pro["text_w"]) * 0.98)
    s_num = int(100 * (col_w * 0.80) / num["text_w"])
    s_num = min(s_num, 190)
    state.update(s_word=s_word, s_num=s_num, ratio_num=num, ratio_w=wel, ratio_p=pro, tag=tag, desc=desc, foot=foot)

async def go():
    s_word, s_num = state["s_word"], state["s_num"]
    # re-measure at the real sizes (glyph box is the TRUE painted box)
    items = [
        {"text": "550+",     "font": "d", "size": s_num,  "weight": 900, "line_height": 0.86},
        {"text": "WELFARE",  "font": "d", "size": s_word, "weight": 900, "line_height": 0.86},
        {"text": "PROJECTS", "font": "d", "size": s_word, "weight": 900, "line_height": 0.86},
    ]
    n, w, p = await B.measure_text(items, W, H)
    print("sized", s_num, s_word, n["glyph_w"], n["glyph_h"], w["glyph_w"], w["glyph_h"], p["glyph_w"], p["glyph_h"])

    elements = []
    parts = []

    # ---- logo (top-left, every slide)
    logo_y = 40
    parts.append(B.logo(y=logo_y))
    elements.append(("logo", M, logo_y, LOGO_W, 32))

    # ---- headline: three stacked caps lines, flowed off the measured glyph boxes
    GAP = 14
    y = 112
    num_y = y
    parts.append(f'<div class="measure" data-tag="num" style="position:absolute;left:{M}px;top:{num_y}px;'
                 f'font-family:var(--d);font-weight:900;font-size:{s_num}px;line-height:.86;color:{INK};'
                 f'white-space:nowrap;z-index:6">550+</div>')
    elements.append(("num", M, num_y, n["glyph_w"], n["glyph_h"]))
    y = num_y + n["h"] + GAP - 8
    wel_y = y
    parts.append(f'<div class="measure" data-tag="welfare" style="position:absolute;left:{M}px;top:{wel_y}px;'
                 f'font-family:var(--d);font-weight:900;font-size:{s_word}px;line-height:.86;color:{INK};'
                 f'white-space:nowrap;z-index:6">WELFARE</div>')
    elements.append(("welfare", M, wel_y, w["glyph_w"], w["glyph_h"]))
    y = wel_y + w["h"] + 8
    pro_y = y
    parts.append(f'<div class="measure" data-tag="projects" style="position:absolute;left:{M}px;top:{pro_y}px;'
                 f'font-family:var(--d);font-weight:900;font-size:{s_word}px;line-height:.86;color:{INK};'
                 f'white-space:nowrap;z-index:6">PROJECTS</div>')
    elements.append(("projects", M, pro_y, p["glyph_w"], p["glyph_h"]))
    y = pro_y + p["h"] + 18

    # ---- tagline (one serif accent word) + programmes line
    tag, desc, foot = state["tag"], state["desc"], state["foot"]
    tag_y = y
    parts.append(f'<div class="measure" data-tag="tagline" style="position:absolute;left:{M}px;top:{tag_y}px;'
                 f'font-family:var(--e);font-weight:700;font-size:30px;line-height:1.15;color:{INK};white-space:nowrap;z-index:6">'
                 f'in <span style="font-family:var(--s);font-style:italic;font-weight:400">five</span> years, ₹10 lakh+ raised.</div>')
    elements.append(("tagline", M, tag_y, tag["text_w"], tag["h"]))
    desc_y = tag_y + tag["h"] + 8
    parts.append(f'<div class="measure" data-tag="desc" style="position:absolute;left:{M}px;top:{desc_y}px;width:{COL_R-M}px;'
                 f'font-family:var(--e);font-weight:500;font-size:19px;line-height:1.35;color:var(--ink3);z-index:6">'
                 f'teaching workshops, worksheets, food, plantation and animal welfare.</div>')
    elements.append(("desc", M, desc_y, COL_R - M, desc["h"]))
    print("block bottom", desc_y + desc["h"])

    # ---- footer
    foot_y = H - 62
    parts.append(f'<span class="measure" data-tag="foot" style="position:absolute;left:{M}px;top:{foot_y}px;'
                 f'font-family:var(--m);font-weight:700;font-size:13px;color:var(--ink3);z-index:20;white-space:nowrap">'
                 f'@ngo.aquaterra  ·  ngoaquaterra.com</span>')
    elements.append(("foot", M, foot_y, foot["text_w"], foot["h"]))

    # ---- the ribbon: one thick S, three runs and two U-turns, bleeding off top and bottom.
    # Own <svg> sized to its box (600..1200 x 0..628) so declared bbox == drawn box.
    RB_X, RB_W = 600, 600
    import math
    R = 94; yA, yB, yC = 68, 256, 444
    def arc(cx, cy, a0, a1, n):
        # angles in degrees, screen coords (y down); returns n+1 points along the arc
        return [(cx + R * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                 cy + R * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    pts = [(775, -140), (775, -80)]
    pts += arc(775 + R, yA - R, 180, 90, 4)[:-1]          # entry quarter-turn: heading down -> east
    pts += [(869, yA), (940, yA)]
    pts += arc(1010, yA + R, -90, 90, 8)                  # right U-turn: east -> west
    pts += [(930, yB), (860, yB)]
    pts += arc(800, yB + R, -90, -270, 8)                 # left U-turn: west -> east
    pts += [(870, yC), (940, yC)]
    pts += arc(1010, yC + R, -90, 0, 4)                   # exit quarter-turn: east -> down
    pts += [(1104, 640), (1104, 720)]
    # drop near-duplicates created where an arc meets a run
    clean = []
    for q in pts:
        if not clean or math.hypot(q[0] - clean[-1][0], q[1] - clean[-1][1]) > 6:
            clean.append(q)
    pts = clean
    d = shapes.ribbon(pts, width=96, samples=28)
    ribbon = (f'<svg class="measure" data-tag="ribbon" viewBox="{RB_X} 0 {RB_W} {H}" width="{RB_W}" height="{H}" '
              f'style="position:absolute;left:{RB_X}px;top:0;z-index:3;overflow:hidden" xmlns="http://www.w3.org/2000/svg">'
              f'<path d="{d}" fill="{INK}" transform="translate(5,6)"/>'
              f'<path d="{d}" fill="{GREEN}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></svg>')
    parts.append(ribbon)
    elements.append(("ribbon", RB_X, 0, RB_W, H))

    # ---- smiling starbursts clipped onto the bends
    def face(sw=3.2):
        return (f'<path d="M33,47 Q39,40 45,47" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>'
                f'<path d="M55,47 Q61,40 67,47" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>'
                f'<path d="M36,58 Q50,72 64,58" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>')
    def burst(x, y, size, fill, rot, tag):
        svg = shapes.sticker(shapes.starburst(points=9, R=48, r=27), fill, size=size, halo=False, shadow=True,
                             rot=rot, inner=face(), detail="none")
        rx, ry, rw, rh = lay.rotated_bbox(x, y, size, size, rot)
        elements.append((tag, rx, ry, rw, rh))
        return (f'<div class="dood measure" data-tag="{tag}" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;z-index:8">{svg}</div>')
    parts.append(burst(606, 56, 168, LEMON, -10, "burst1"))
    parts.append(burst(992, 404, 150, PINK, 12, "burst2"))

    inner = f'<div style="position:absolute;inset:0;background:var(--bg)"></div>' + "".join(parts)
    html = B.page(W, H, "var(--bg)", inner, grain=False)

    color_pairs = [("ribbon", GREEN, "var(--bg)"), ("burst1", LEMON, "var(--bg)"), ("burst2", PINK, "var(--bg)")]
    text_pairs = [("num", INK, "var(--bg)", s_num, True),
                  ("welfare", INK, "var(--bg)", s_word, True),
                  ("projects", INK, "var(--bg)", s_word, True),
                  ("tagline", INK, "var(--bg)", 30, True),
                  ("desc", "var(--ink3)", "var(--bg)", 19, False),
                  ("foot", "var(--ink3)", "var(--bg)", 13, True)]
    ignore = {frozenset({"burst1", "ribbon"}), frozenset({"burst2", "ribbon"})}
    out = f"out/persona/r1/p4_{VERSION}.png"
    await B.render(html, out, W, H, elements=elements, color_pairs=color_pairs, text_pairs=text_pairs,
                   collision_ignore=ignore, containers=(), bleed_tags=("ribbon",), page_bg="var(--bg)",
                   expect_hero=False, margin=40)
    print("done", out)

asyncio.run(main())
