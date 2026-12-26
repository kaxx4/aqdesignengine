"""
persona_r2_p6 - SQUARE post (Instagram + WhatsApp): recap of the Clothes Collection Drive.

STYLE: 29c6a858911dab (style bank, seed 5). Reference is itself square (736x734), so the canvas filter
was NOT relaxed and its fractions are real build targets: content bbox x .011-.998 / y .024-.993,
coverage .457, centroid (.47,.58), vertical ratio 3.2:1 (heavy bottom: two slabs at y .46-.94).
Mechanism: a speech-bubble badge at top, a hand-drawn arrow, a giant two-slab black headline, and
sticker doodles overlapping the slabs, on a dotted saturated ground.

PRECEDENCE-LADDER ADAPTATIONS (CLAUDE.md section 2):
  * ground = core.accent_for('content') = grape #7E5BFF (the reference's green is its own brand colour).
  * recipe "one saturated ground, black slabs, WHITE accents only": mine adds lemon + sky for the
    stickers (colour count is a target not a ceiling; the stickers carry the three real stats).
  * recipe "hand in a starburst" -> a starburst holding the numeral 145 (no hand doodle exists, and the
    stat is the better content). "speech bubble made of dots" -> a lemon speech bubble holding 40+.
  * badge "award copy" -> the drive's name (no award exists; none invented). Date tag -> RECAP (no date
    is sourced, so none is drawn).
  * reference slab words are 2-3 letters; ours are '2,500+ KG' / 'COLLECTED', so the slabs run ~830px wide.
Only sourced numbers: 4 months, 145 volunteers, 40+ locations, 2,500+ kg.
"""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); S = load("shapes"); dd = load("doodles"); lay = load("layout"); tex = load("tex")

VERSION = os.environ.get("P6_VER", "v1")
W, H = core.SIZES["square"]; M = 64                    # 1080 x 1080
GRAPE = core.accent_for("content")                     # #7E5BFF
LEMON = core.ACCENTS[2]; SKY = core.ACCENTS[4]
INK = core.INK; PAPER = core.PAPER; CREAM = core.CREAM
DOT = "#6C47EE"                                        # a deeper grape for the dot texture (solid, not a wash)
elements = []

def at(label, x, y, w, h, inner, z=6, rot=0, extra="", declare=True):
    if declare:
        bx, by, bw, bh = (lay.rotated_bbox(x, y, w, h, rot) if rot else (x, y, w, h))
        elements.append((label, bx, by, bw, bh))
    return (f'<div data-tag="{label}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'z-index:{z};transform:rotate({rot}deg);{extra}">{inner}</div>')

def txt(t, size, color, font="d", weight=900, lh=.9, ls=0, align="left", extra=""):
    return (f'<div style="font-family:var(--{font});font-weight:{weight};font-size:{size:.1f}px;line-height:{lh};'
            f'letter-spacing:{ls}em;color:{color};text-align:{align};'
            f'text-transform:{"none" if font in ("s","m","e") else "uppercase"};white-space:nowrap;{extra}">{t}</div>')

async def main():
    async with B.session():
        probes = ["2,500+ KG", "COLLECTED", "COLLECTION", "CLOTHES", "DRIVE", "RECAP", "40+ LOCATIONS", "VOLUNTEERS",
                  "MONTHS", "145", "4"]
        m = await B.measure_text([{"text": t, "font": "d", "size": 100, "weight": 900, "transform": "uppercase"}
                                  for t in probes], W, H)
        w100 = {t: r["text_w"] for t, r in zip(probes, m)}
        gh100 = {t: r["glyph_h"] for t, r in zip(probes, m)}
        def fit(t, target): return 100.0 * target / w100[t]

        # ---------------- slabs (the hero) ----------------
        S1 = dict(x=48, y=456, w=860, h=196, rot=-2)
        s1 = fit("2,500+ KG", 720)                                   # 135px
        S2 = dict(x=186, y=632, w=856, h=182, rot=1.5)
        s2 = fit("COLLECTED", 736)                                   # 113px
        tcol, _tsh = core.display_on(INK)                            # white on the black slab
        gh1 = gh100["2,500+ KG"] * s1 / 100
        slab1 = at("slab1", S1["x"], S1["y"], S1["w"], S1["h"],
                   f'<div style="position:absolute;inset:0;background:{INK}"></div>'
                   f'<div style="position:absolute;left:50px;top:50%;transform:translateY(-52%)">{txt("2,500+ KG", s1, tcol, lh=1)}</div>',
                   z=20, rot=S1["rot"])
        slab2 = at("slab2", S2["x"], S2["y"], S2["w"], S2["h"],
                   f'<div style="position:absolute;inset:0;background:{INK}"></div>'
                   f'<div style="position:absolute;left:56px;top:50%;transform:translateY(-52%)">{txt("COLLECTED", s2, tcol, lh=1)}</div>',
                   z=22, rot=S2["rot"])

        # ---------------- speech-bubble badge (top) ----------------
        BD = dict(x=48, y=128, w=700, h=286, rot=-5)
        bpath = "M 24 0 H 676 Q 700 0 700 24 V 214 Q 700 238 676 238 H 190 L 120 286 L 130 238 H 24 Q 0 238 0 214 V 24 Q 0 0 24 0 Z"
        s_b = 76
        badge_inner = (f'<svg width="720" height="300" viewBox="-10 -4 720 300" style="position:absolute;left:-10px;top:-4px;overflow:visible">'
                       f'<path d="{bpath}" fill="{INK}" transform="translate(12,12)"/>'
                       f'<path d="{bpath}" fill="{PAPER}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/></svg>'
                       f'<div style="position:absolute;left:44px;top:30px">'
                       f'{txt("CLOTHES", s_b*0.62, INK, lh=1, extra="letter-spacing:.02em")}'
                       f'{txt("COLLECTION", s_b, INK, lh=.9)}{txt("DRIVE", s_b, INK, lh=.9)}</div>')
        badge = at("badge", BD["x"], BD["y"], BD["w"], BD["h"], badge_inner, z=40, rot=BD["rot"])
        # RECAP tag, overlapping the badge's top-right corner (the reference's 2025 tag)
        s_tag = fit("RECAP", 150)
        TG = dict(x=668, y=92, w=190, h=76, rot=8)
        tag = at("tag", TG["x"], TG["y"], TG["w"], TG["h"],
                 f'<div style="width:100%;height:100%;border-radius:999px;background:{LEMON};border:5px solid {INK};box-sizing:border-box;'
                 f'box-shadow:5px 5px 0 {INK};display:flex;align-items:center;justify-content:center">'
                 f'{txt("RECAP", s_tag*0.8, INK, align="center", lh=1)}</div>', z=48, rot=TG["rot"])

        # ---------------- hand-drawn arrow: badge -> headline ----------------
        AR = dict(x=760, y=186, w=190, h=270)
        arrow_svg = (f'<svg width="190" height="270" viewBox="0 0 190 270" style="overflow:visible">'
                     f'<path d="M6 30 C 70 6, 150 22, 146 86 C 143 130, 84 128, 92 90 C 99 58, 150 70, 154 128 C 157 168, 120 196, 74 232" '
                     f'fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<path d="M70 196 L 70 240 L 112 232" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        arrow = at("arrow", AR["x"], AR["y"], AR["w"], AR["h"], arrow_svg, z=30)

        # ---------------- starburst: 145 volunteers ----------------
        SB = 250; SBx, SBy = 812, 372
        num_col, num_sh = core.display_on(SKY)                       # ink numeral, cream offset on sky
        burst_svg = S.sticker(S.starburst(14, 48, 38), SKY, size=SB, shadow=True, detail="none")
        s_n = fit("145", 104)
        burst = at("burst", SBx, SBy, SB, SB,
                   burst_svg + f'<div style="position:absolute;left:0;right:0;top:46%;transform:translateY(-50%);text-align:center">'
                   + txt("145", s_n, num_col, align="center", lh=1, extra=f"text-shadow:3px 3px 0 {num_sh}") + '</div>', z=34)
        s_vp = fit("VOLUNTEERS", 190)
        vp = at("vol_pill", 826, 584, 224, 58,
                f'<div style="width:100%;height:100%;border-radius:999px;background:{INK};display:flex;align-items:center;justify-content:center">'
                f'{txt("VOLUNTEERS", s_vp, PAPER, align="center", lh=1)}</div>', z=44, rot=-4)

        # ---------------- ring chart: 4 months ----------------
        RG = 236; RGx, RGy = 36, 760
        hole_col, hole_sh = core.display_on(GRAPE)                   # the numeral sits on the grape ground in the hole
        ring_svg = (f'<svg width="{RG}" height="{RG}" viewBox="-8 -8 116 116" style="overflow:visible">'
                    f'<circle cx="54" cy="55" r="50" fill="{INK}"/>'
                    f'<circle cx="50" cy="50" r="50" fill="{LEMON}" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M50 50 L50 0 A50 50 0 0 1 93.3 75 Z" fill="{SKY}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                    f'<circle cx="50" cy="50" r="27" fill="{GRAPE}" stroke="{INK}" stroke-width="5"/></svg>')
        s_4 = 104
        ring = at("ring", RGx, RGy, RG, RG,
                  ring_svg + f'<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center">'
                  + txt("4", s_4, hole_col, align="center", lh=1, extra=f"text-shadow:4px 4px 0 {hole_sh}") + '</div>', z=36)
        s_mp = fit("MONTHS", 148)
        mp = at("mon_pill", 88, 962, 196, 56,
                f'<div style="width:100%;height:100%;border-radius:999px;background:{INK};display:flex;align-items:center;justify-content:center">'
                f'{txt("MONTHS", s_mp, PAPER, align="center", lh=1)}</div>', z=44, rot=-5)

        # ---------------- speech bubble: 40+ locations ----------------
        BB = dict(x=488, y=838, w=530, h=150, rot=-3)
        bb_path = "M 26 0 H 480 Q 506 0 506 26 V 100 Q 506 126 480 126 H 120 L 70 164 L 78 126 H 26 Q 0 126 0 100 V 26 Q 0 0 26 0 Z"
        s_bb = fit("40+ LOCATIONS", 410)
        bb_col, bb_sh = core.display_on(LEMON)
        bubble = at("bubble", BB["x"], BB["y"], BB["w"], BB["h"],
                    f'<svg width="530" height="170" viewBox="-6 -6 530 172" style="position:absolute;left:-6px;top:-6px;overflow:visible">'
                    f'<path d="{bb_path}" fill="{INK}" transform="translate(9,10)"/>'
                    f'<path d="{bb_path}" fill="{LEMON}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></svg>'
                    f'<div style="position:absolute;left:0;top:0;width:506px;height:126px;display:flex;align-items:center;justify-content:center">'
                    f'{txt("40+ LOCATIONS", s_bb, bb_col, align="center", lh=1)}</div>', z=38, rot=BB["rot"])

        # ---------------- star ----------------
        star = at("star", 300, 836, 112, 112, dd.stamp("star", LEMON, rot=12), z=38)

        # ---------------- logo + footer ----------------
        logo_html = B.logo(dark=True, x=M, y=56)
        lb = B.logo_box(dark=True, x=M, y=56)
        elements.append(("logo",) + tuple(lb))
        foot_col = core.on_ground(INK, GRAPE, 16)
        foot = at("foot", W - M - 330, 1020, 330, 22,
                  txt("@ngo.aquaterra  /  ngoaquaterra.com", 15, foot_col, font="m", weight=700, align="right", extra="letter-spacing:.04em"), z=50)

        ground = (f'<div style="position:absolute;inset:0;background-color:{GRAPE};'
                  f'{tex.dot_grid(DOT, size=26, dot=9)}"></div>')
        inner = ground + "".join([logo_html, badge, tag, arrow, slab1, slab2, burst, vp, ring, mp, bubble, star, foot])
        html = B.page(W, H, GRAPE, inner, grain=False)

        color_pairs = [("slab1", INK, GRAPE), ("slab2", INK, GRAPE), ("burst", SKY, GRAPE), ("bubble", LEMON, GRAPE),
                       ("ring", LEMON, GRAPE), ("star", LEMON, GRAPE), ("logo", CREAM, GRAPE)]
        text_pairs = [
            ("slab1 type", tcol, INK, s1, True), ("slab2 type", tcol, INK, s2, True),
            ("badge type", INK, PAPER, s_b, True), ("recap", INK, LEMON, s_tag * .8, True),
            ("145", num_col, SKY, s_n, True), ("volunteers pill", PAPER, INK, s_vp, True),
            ("4", hole_col, GRAPE, s_4, True), ("months pill", PAPER, INK, s_mp, True),
            ("40+ locations", bb_col, LEMON, s_bb, True),
            ("footer", foot_col, GRAPE, 15, True),
        ]
        containers = ("slab1", "slab2", "badge", "burst", "ring", "bubble", "tag", "vol_pill", "mon_pill")
        ignore = {("slab1", "slab2"), ("badge", "tag"), ("burst", "slab1"), ("burst", "vol_pill"), ("vol_pill", "slab1"),
                  ("vol_pill", "slab2"), ("ring", "slab2"), ("mon_pill", "ring"), ("bubble", "slab2"), ("badge", "arrow"),
                  ("tag", "arrow"), ("arrow", "slab1"), ("star", "slab2"), ("burst", "arrow"), ("tag", "badge")}
        os.makedirs("out/persona/r2", exist_ok=True)
        out = f"out/persona/r2/p6_{VERSION}.png"
        await B.render(html, out, W, H, elements=elements, color_pairs=color_pairs, text_pairs=text_pairs,
                       containers=containers, collision_ignore=ignore, page_bg=GRAPE, expect_hero=True)
        print("done", out)

asyncio.run(main())
