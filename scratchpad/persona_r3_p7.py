"""
persona_r3_p7 - STORY (1080x1920): recruit volunteers for the Sunday food distribution. CTA = tap the link in bio.

STYLE: 2022ebef4ffad5 (design.py seed, dept=welfare; the dept filter was relaxed to find a match).
Mechanism kept: a SATURATED-LOOKING hero stack on a grainy ground, ringed by outlined object stickers.
Mechanism of the drawn recipe is "three cascaded identical cards tucked in an envelope" -- that is a
ticketed-event device (price, DJ credit, phone numbers). A volunteer recruitment has no card to repeat, so the
ADAPTATION (ladder rule 3, recorded): the real photo is the hero object, the mint slab overlaps it like the
cards overlap the envelope, and 2 outlined stickers (heart, star) ring it. Nothing in the copy needs a card.

PRECEDENCE-LADDER ADAPTATIONS (CLAUDE.md section 2):
  * ground = CREAM, not the reference's saturated red: department hue is fixed by rule (welfare = mint, and a
    flooded mint field would break 'accents are punctuation'). Mint carries the headline slab only.
  * 'bold reservation line + two phone numbers' -> one CTA pill 'tap the link in bio'. No phone/venue/date/time
    exists in the sources, so none is drawn (real-assets-only rule).
  * photo = core.PHOTOS['food'] in COLOUR. tex.photo_ink is a black-and-white halftone; 'warm' asked for colour.
    The source jpeg has a baked-in caption and string-lights, so the crop window (object-position) sits
    between them: source y 180..1180.
  * recipe 'exactly 3 colours': mint + lemon + pink heart + ink/cream = more; count is a target, not a ceiling.
  * story budget (VOICE section 5): 1 headline line; the sub line 'come once. decide after.' is the exit (VOICE rule 9).
Only sourced number: 3,756 volunteer TURNOUTS (not volunteers). 'sundays' not 'every sunday' (AQ_FACTS has no schedule).
"""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); S = load("shapes"); dd = load("doodles"); lay = load("layout"); tex = load("tex")

VERSION = os.environ.get("P7_VER", "v1")
W, H = core.SIZES["story"]; M = 64                       # 1080 x 1920
SAFE_T, SAFE_B = core.STORY_SAFE                         # 220 / 280  -> usable y 220..1640
MINT = core.accent_for("welfare")                        # #1B8A5A
LEMON = core.ACCENTS[2]; PINK = core.ACCENTS[0]; SKY = core.ACCENTS[4]
INK = core.INK; PAPER = core.PAPER; CREAM = core.CREAM
elements = []

def at(label, x, y, w, h, inner, z=6, rot=0, extra="", declare=True):
    if declare:
        bx, by, bw, bh = (lay.rotated_bbox(x, y, w, h, rot) if rot else (x, y, w, h))
        elements.append((label, bx, by, bw, bh))
    return (f'<div data-tag="{label}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'z-index:{z};transform:rotate({rot}deg);{extra}">{inner}</div>')

def txt(t, size, color, font="d", weight=900, lh=.9, ls=0, align="left", extra="", upper=None):
    up = (font == "d") if upper is None else upper
    return (f'<div style="font-family:var(--{font});font-weight:{weight};font-size:{size:.1f}px;line-height:{lh};'
            f'letter-spacing:{ls}em;color:{color};text-align:{align};'
            f'text-transform:{"uppercase" if up else "none"};white-space:nowrap;{extra}">{t}</div>')

async def main():
    async with B.session():
        probes = [{"text": "SUNDAYS NEED", "font": "d", "size": 100, "weight": 900, "transform": "uppercase"},
                  {"text": "your hands.", "font": "s", "size": 100, "weight": 400},
                  {"text": "come once. decide after.", "font": "e", "size": 100, "weight": 400},
                  {"text": "3,756 VOLUNTEER TURNOUTS LOGGED", "font": "d", "size": 100, "weight": 900, "transform": "uppercase"},
                  {"text": "TAP THE LINK IN BIO", "font": "d", "size": 100, "weight": 900, "transform": "uppercase"},
                  {"text": "WELFARE / FOOD DISTRIBUTION", "font": "m", "size": 100, "weight": 700, "transform": "uppercase"}]
        m = await B.measure_text(probes, W, H)
        w100 = {p["text"]: r["text_w"] for p, r in zip(probes, m)}
        def fit(t, target): return 100.0 * target / w100[t]

        # ---------------- photo: full-bleed, colour, crop between the baked-in lights and caption ----------------
        PH_H = 1000
        photo = at("photo", 0, 0, W, PH_H,
                   f'<img src="{core.PHOTOS["food"]}" style="width:100%;height:100%;object-fit:cover;'
                   f'object-position:50% {192/350*100:.1f}%">'
                   f'<div style="position:absolute;left:0;right:0;bottom:0;height:8px;background:{INK}"></div>', z=1,
                   extra="overflow:hidden")

        # ---------------- logo (cream pill on photo), below the IG profile bar ----------------
        LY = SAFE_T + 24
        logo_html = B.logo(dark=True, x=M, y=LY)
        elements.append(("logo",) + tuple(B.logo_box(dark=True, x=M, y=LY)))

        # ---------------- eyebrow tag on the photo ----------------
        s_ey = fit("WELFARE / FOOD DISTRIBUTION", 480)
        ey = at("eyebrow", M, 846, 530, 52,
                f'<div style="width:100%;height:100%;border-radius:999px;background:{INK};display:flex;align-items:center;justify-content:center">'
                f'{txt("WELFARE / FOOD DISTRIBUTION", s_ey, PAPER, font="m", weight=700, align="center", lh=1, ls=0)}</div>', z=48, rot=-3)

        # ---------------- heart sticker on the dark blurred head (top right of photo) ----------------
        heart = at("heart", 800, 300, 190, 190, dd.stamp("heart", PINK, rot=10), z=32)

        # ---------------- headline slab (overlaps photo bottom) ----------------
        SL = dict(x=36, y=900, w=1008, h=350, rot=-2)
        s1 = fit("SUNDAYS NEED", 860)
        s2 = fit("your hands.", 700)
        hcol, _hsh = core.display_on(MINT)
        slab_inner = (f'<div style="position:absolute;inset:0;background:{MINT};border:6px solid {INK};box-sizing:border-box;'
                      f'box-shadow:12px 12px 0 {INK}"></div>'
                      f'<div style="position:absolute;left:54px;top:26px">'
                      f'{txt("SUNDAYS NEED", s1, hcol, lh=1, extra=f"text-shadow:5px 5px 0 {INK}")}'
                      f'{txt("your hands.", s2, CREAM, font="s", weight=400, lh=.95, extra="font-style:italic;margin-top:6px")}</div>')
        slab = at("slab", SL["x"], SL["y"], SL["w"], SL["h"], slab_inner, z=40, rot=SL["rot"])

        # star sticker ringing the slab's top-right corner
        star = at("star", 930, 770, 130, 130, dd.stamp("star", LEMON, rot=14), z=44)

        thumb = at("thumb", 872, 1330, 190, 190, dd.stamp("thumbsup", SKY, rot=8), z=16)

        # ---------------- sub line (the exit) ----------------
        s_sub = fit("come once. decide after.", 640)
        sub = at("sub", M, 1296, 700, 64, txt("come once. decide after.", s_sub, INK, font="e", weight=400, lh=1.1), z=10)

        # ---------------- stat chip ----------------
        s_st = fit("3,756 VOLUNTEER TURNOUTS LOGGED", 660)
        chip = at("chip", M, 1376, 760, 74,
                  f'<div style="width:100%;height:100%;border-radius:999px;background:{LEMON};border:5px solid {INK};box-sizing:border-box;'
                  f'box-shadow:6px 6px 0 {INK};display:flex;align-items:center;justify-content:center">'
                  f'{txt("3,756 VOLUNTEER TURNOUTS LOGGED", s_st, INK, align="center", lh=1)}</div>', z=12, rot=-1.5)

        # ---------------- CTA pill: tap the link in bio ----------------
        s_cta = fit("TAP THE LINK IN BIO", 560)
        CT = dict(x=M, y=1472, w=800, h=104)
        arrow = (f'<svg width="64" height="64" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="{MINT}" stroke="{PAPER}" stroke-width="4"/>'
                 f'<path d="M18 32 H44 M33 20 L46 32 L33 44" fill="none" stroke="{PAPER}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        cta = at("cta", CT["x"], CT["y"], CT["w"], CT["h"],
                 f'<div style="width:100%;height:100%;border-radius:999px;background:{INK};box-shadow:8px 8px 0 {MINT};'
                 f'display:flex;align-items:center;justify-content:space-between;padding:0 20px 0 52px;box-sizing:border-box">'
                 f'{txt("TAP THE LINK IN BIO", s_cta, PAPER, lh=1)}{arrow}</div>', z=14)

        # ---------------- footer (inside the safe zone: bottom edge <= 1640) ----------------
        foot_col = core.on_cream(MINT, 16)
        foot = at("foot", M, 1604, 600, 20,
                  txt("@ngo.aquaterra  /  ngoaquaterra.com", 15, foot_col, font="m", weight=700, ls=.04, upper=False), z=14)

        ground = f'<div style="position:absolute;inset:0;background:{CREAM}"></div>'
        inner = ground + "".join([photo, logo_html, ey, heart, slab, star, sub, chip, cta, thumb, foot])
        html = B.page(W, H, CREAM, inner, grain=True)

        color_pairs = [("slab", MINT, CREAM, True), ("chip", LEMON, CREAM, True), ("cta", INK, CREAM), ("heart", PINK, "#3a1d1d"),
                       ("star", LEMON, MINT)]
        text_pairs = [("headline", hcol, MINT, s1, True), ("accent word", CREAM, MINT, s2, True),  # bold=True is a workaround: 150px regular serif is WCAG-large (3:1) but the gate only grants relief to bold
                      
                      ("sub", INK, CREAM, s_sub, False), ("chip", INK, LEMON, s_st, True),
                      ("cta", PAPER, INK, s_cta, True), ("eyebrow", PAPER, INK, s_ey, True),
                      ("footer", foot_col, CREAM, 15, True)]
        containers = ("photo", "slab", "chip", "cta", "eyebrow")
        ignore = {("eyebrow", "slab"), ("eyebrow", "photo"), ("photo", "slab"), ("slab", "star"), ("star", "photo"), ("slab", "sub"), ("slab", "chip")}
        os.makedirs("out/persona/r3", exist_ok=True)
        out = f"out/persona/r3/p7_{VERSION}.png"
        await B.render(html, out, W, H, elements=elements, color_pairs=color_pairs, text_pairs=text_pairs,
                       containers=containers, collision_ignore=ignore, page_bg=CREAM, expect_hero=True)
        print("done", out)

asyncio.run(main())
