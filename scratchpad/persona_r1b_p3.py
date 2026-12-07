"""
persona_r1_p3 - Instagram STORY: volunteers wanted for Sunday classes with kids (Pather Sathi).

STYLE: 620d62f101b97c66 (style bank) - a diagonal fan of overlapping cards on black, one badge
sticker pinned at a seam. Same frame as the reference (736x1308 = 9:16), so its fractions are real
build targets: content bbox x .037-.959, y .087-.966, coverage .568, centroid (.508,.501).

PRECEDENCE-LADDER ADAPTATIONS (CLAUDE.md section 2):
  * recipe: "exactly three flat colours + two photos". Mine: mint (welfare, fixed by rule), lemon,
    tomato, on black = 3 flat colours + black. ONE photo, not two: `edu` is the only education image
    in core.PHOTOS (real-assets-only), so the second photo card became the lemon "tag".
  * recipe: card text partly HIDDEN by the card in front (the reference's BAD IDEAS card). Dropped:
    a brand rule says every word is readable. The stats card sits behind the headline card but its
    copy is placed entirely in the visible strip.
  * recipe: "keep every card in one display face" - kept, plus the house's single serif accent word
    ("Sunday", Instrument Serif italic, the only serif in the piece).
  * reference footer sits to y=.966; mine ends ~.94 so it clears Instagram's reply bar (the engine
    has no story safe-zone rule - noted in the report).
  * the photo is NOT captioned as Pather Sathi; the oval/headline carry the programme name.
"""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); S = load("shapes"); dd = load("doodles"); lay = load("layout")
tex = load("tex")

VERSION = os.environ.get("P3_VER", "v1")
W, H = core.SIZES["story"]                 # 1080 x 1920
M = 64
MINT = core.accent_for("welfare")          # #1B8A5A, fixed by rule
LEMON = core.ACCENTS[2]; TOMATO = core.ACCENTS[3]
INK = core.INK; PAPER = core.PAPER; CREAM = core.CREAM
GROUND = INK
elements = []

def at(label, x, y, w, h, inner, z=6, rot=0, extra=""):
    bx, by, bw, bh = (lay.rotated_bbox(x, y, w, h, rot) if rot else (x, y, w, h))
    elements.append((label, bx, by, bw, bh))
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'z-index:{z};transform:rotate({rot}deg);{extra}">{inner}</div>')

def line(txt, size, color, font="d", weight=900, lh=0.9, ls=0, align="left", style="", extra=""):
    return (f'<div style="font-family:var(--{font});font-weight:{weight};font-size:{size:.1f}px;'
            f'line-height:{lh};letter-spacing:{ls}em;color:{color};text-align:{align};'
            f'text-transform:{"none" if font in ("s","m") else "uppercase"};white-space:nowrap;'
            f'font-style:{style or "normal"};{extra}">{txt}</div>')

async def main():
    async with B.session():
        # ---- measure everything we size from (never guess) ----
        probes = [
            ("VOLUNTEERS", "d"), ("WANTED FOR", "d"), ("PATHER SATHI", "d"),
            ("CLASSES WITH KIDS", "d"), ("BOOKS, STATIONERY,", "d"), ("LEARNING SUPPORT", "d"),
            ("160", "d"), ("VOLUNTEERS", "d"), ("65+", "d"), ("CHILDREN", "d"),
            ("EVERY SUNDAY,", "d"), ("FOR 2.5 YEARS.", "d"), ("DM US TO JOIN", "d"),
            ("VOLUNTEER WITH US", "d"), ("JOIN US", "d"),
        ]
        items = [{"text": t, "font": f, "size": 100, "weight": 900, "transform": "uppercase"} for t, f in probes]
        items.append({"text": "Sunday", "font": "s", "size": 100, "weight": 400, "style": "italic"})
        m = await B.measure_text(items, W, H)
        w100 = {}
        for (t, f), r in zip(probes, m): w100.setdefault(t, r["text_w"])
        w100["Sunday"] = m[-1]["text_w"]
        def fit(t, target): return 100.0 * target / w100[t]

        # =============== CARD 1: mint headline card (rotated -4) ===============
        C1 = dict(x=44, y=318, w=640, h=700, rot=-4)
        pad = 40; iw = C1["w"] - 2 * pad                 # 560
        s_head = fit("WANTED FOR", iw)                    # sized by the longer of the two head lines
        s_head = min(s_head, fit("VOLUNTEERS", iw))       # both lines at ONE size, both must fit
        s_oval = fit("PATHER SATHI", 300)
        s_serif = 118.0
        s_cls = fit("CLASSES WITH KIDS", 330)
        s_bot = min(fit("BOOKS, STATIONERY,", iw), fit("LEARNING SUPPORT", iw))
        head = (line("VOLUNTEERS", s_head, INK, lh=.88) + line("WANTED FOR", s_head, INK, lh=.88))
        head_h = s_head * .88 * 2
        oval_w, oval_h = 392, 104
        oval = (f'<div style="position:absolute;left:{pad-6}px;top:{pad+head_h+34}px;width:{oval_w}px;height:{oval_h}px;'
                f'border-radius:50%;background:{CREAM};display:flex;align-items:center;justify-content:center;'
                f'transform:rotate(-5deg);z-index:3">'
                f'{line("PATHER SATHI", s_oval, core.ink_of(MINT), align="center")}</div>')
        ser_top = pad + head_h + 34 + oval_h + 6
        serif = (f'<div style="position:absolute;right:{pad}px;top:{ser_top}px;text-align:right">'
                 f'{line("Sunday", s_serif, INK, font="s", weight=400, lh=.8, style="italic", align="right")}'
                 f'{line("CLASSES WITH KIDS", s_cls, INK, lh=1, align="right", extra="margin-top:24px")}</div>')
        bot = (f'<div style="position:absolute;left:{pad}px;bottom:{pad}px">'
               f'{line("BOOKS, STATIONERY,", s_bot, INK, lh=.9)}'
               f'{line("LEARNING SUPPORT", s_bot, INK, lh=.9)}'
               f'{line("AND YOU.", s_bot, INK, lh=.9)}</div>')
        c1_inner = (f'<div style="position:absolute;inset:0;background:{MINT}"></div>'
                    f'<div style="position:absolute;left:{pad}px;top:{pad}px">{head}</div>{oval}{serif}{bot}')
        c1 = at("c1", C1["x"], C1["y"], C1["w"], C1["h"], c1_inner, z=30, rot=C1["rot"], extra="overflow:hidden")

        # =============== CARD 2: lemon stats card, BEHIND card 1 (rot +2.5) ===============
        C2 = dict(x=640, y=392, w=396, h=520, rot=2.5)
        tx = 108                                         # copy starts past card 1's slanted edge
        tw = C2["w"] - tx - 24                           # ~264
        s_num = min(fit("160", tw), fit("65+", tw))
        s_lab = min(fit("VOLUNTEERS", tw), fit("CHILDREN", tw))
        stats = (f'<div style="position:absolute;left:{tx}px;top:84px">'
                 f'{line("160", s_num, INK, lh=.8)}{line("VOLUNTEERS", s_lab, INK, lh=1, extra="margin-top:6px")}'
                 f'{line("65+", s_num, INK, lh=.8, extra="margin-top:30px")}'
                 f'{line("CHILDREN", s_lab, INK, lh=1, extra="margin-top:6px")}</div>')
        c2_inner = f'<div style="position:absolute;inset:0;background:{LEMON}"></div>{stats}'
        c2 = at("c2", C2["x"], C2["y"], C2["w"], C2["h"], c2_inner, z=20, rot=C2["rot"], extra="overflow:hidden")

        # =============== CARD 3: the real photo, lowest in the fan (rot +2) ===============
        P = dict(x=118, y=968, w=904, h=580, rot=2)
        photo_inner = (f'<img src="{core.PHOTOS["edu"]}" style="width:100%;height:100%;object-fit:cover;'
                       f'object-position:50% 33%;display:block">')
        photo = at("photo", P["x"], P["y"], P["w"], P["h"], photo_inner, z=10, rot=P["rot"], extra="overflow:hidden")

        # =============== stickers pinned over the seams ===============
        # badge at the c1/c2 seam: scallop, tomato, label fitted from a measurement
        BD = 188
        lab_w100 = w100["JOIN US"]
        lab_fs, fits = S.fit_font(lab_w100, 100, "scallop", BD)
        badge_svg = S.sticker(S.scallop(12, 46), TOMATO, size=BD, outline=CREAM, halo=False, shadow=False, detail="none",
                              inner=S.label("JOIN US", size=lab_fs, y=57, fill=INK))
        badge = at("badge", 826, 262, BD, BD, badge_svg, z=60)
        print("badge label fits:", fits, "box size", round(lab_fs, 1))

        # lemon tag, bottom-left of the photo, like the reference's CLASSY NIGHTSS strip
        TG = dict(x=58, y=1410, w=398, h=150, rot=-6)
        s_tag = min(fit("EVERY SUNDAY,", TG["w"] - 52), fit("FOR 2.5 YEARS.", TG["w"] - 52))
        tag_inner = (f'<div style="position:absolute;inset:0;background:{LEMON}"></div>'
                     f'<div style="position:absolute;left:26px;top:22px">'
                     f'{line("EVERY SUNDAY,", s_tag, INK, lh=.95)}{line("FOR 2.5 YEARS.", s_tag, INK, lh=.95)}</div>')
        tag = at("tag", TG["x"], TG["y"], TG["w"], TG["h"], tag_inner, z=50, rot=TG["rot"], extra="overflow:hidden")

        # tomato ellipse, bottom-right: the call to action
        OV = dict(x=556, y=1500, w=472, h=150, rot=-4)
        s_ov = fit("DM US TO JOIN", OV["w"] - 150)
        ov_txt = core.text_on(TOMATO)
        ov_inner = (f'<div style="width:100%;height:100%;border-radius:50%;background:{TOMATO};display:flex;'
                    f'align-items:center;justify-content:center">{line("DM US TO JOIN", s_ov, ov_txt, align="center")}</div>')
        ov = at("oval", OV["x"], OV["y"], OV["w"], OV["h"], ov_inner, z=55, rot=OV["rot"])

        # =============== line doodles (cream outline), free in gaps ===============
        globe = at("globe", 878, 1340, 124, 124, dd.stamp("globe", PAPER), z=48)
        heart = at("heart", 700, 950, 104, 104, dd.stamp("heart", CREAM, rot=0), z=58)
        speech = at("speech", 64, 1586, 118, 118, dd.stamp("thumbsup", CREAM), z=48)

        # =============== header: three columns around the logo pill ===============
        import base64, io
        LH = 40; LWpx = round(LH * 1332 / 225)
        pill_w, pill_h = LWpx + 56, LH + 28
        px = (W - pill_w) // 2
        logo = at("logo", px, 112, pill_w, pill_h,
                  f'<div style="width:100%;height:100%;border-radius:999px;background:{CREAM};display:flex;'
                  f'align-items:center;justify-content:center"><img src="{core.LOGO}" style="height:{LH}px"></div>', z=70)
        lit = core.on_dark(MINT, 20)
        hl = at("hdr_l", M, 112, 250, 70,
                f'<div style="font-family:var(--e);font-weight:600;font-size:30px;color:{PAPER};line-height:1.05">Pather Sathi</div>'
                f'<div style="font-family:var(--e);font-size:22px;color:{PAPER};opacity:.85;margin-top:4px">Sunday classes</div>', z=70)
        hr = at("hdr_r", W - M - 250, 112, 250, 70,
                f'<div style="font-family:var(--e);font-weight:600;font-size:30px;color:{PAPER};line-height:1.05;text-align:right">2.5 years</div>'
                f'<div style="font-family:var(--e);font-size:22px;color:{PAPER};opacity:.85;margin-top:4px;text-align:right">every Sunday</div>', z=70)

        # =============== footer ===============
        s_foot = fit("VOLUNTEER WITH US", 560)
        fl = at("foot_l", M, 1708, 600, 112,
                f'{line("VOLUNTEER WITH US", s_foot, PAPER, lh=.95)}'
                f'<div style="font-family:var(--m);font-weight:700;font-size:24px;color:{lit};margin-top:10px;letter-spacing:.04em">DM @ngo.aquaterra</div>'
                f'<div style="font-family:var(--m);font-size:15px;color:{PAPER};opacity:.8;margin-top:8px;letter-spacing:.06em">SUNDAY EDUCATION PROGRAMME</div>',
                z=70)
        fr = at("foot_r", W - M - 330, 1782, 330, 28,
                f'<div style="font-family:var(--m);font-weight:700;font-size:18px;color:{PAPER};text-align:right;letter-spacing:.04em">ngoaquaterra.com</div>', z=70)

        inner = f'<div style="position:absolute;inset:0;background:{GROUND}"></div>' + "".join(
            [c1, c2, photo, badge, tag, ov, globe, heart, speech, logo, hl, hr, fl, fr])
        html = B.page(W, H, GROUND, inner, grain=False)

        # ---- declarations the gate cannot infer ----
        color_pairs = [("c1", MINT, GROUND), ("c2", LEMON, GROUND), ("oval", TOMATO, GROUND),
                       ("tag", LEMON, GROUND), ("badge", TOMATO, LEMON), ("logo_pill", CREAM, GROUND)]
        text_pairs = [
            ("c1 headline", INK, MINT, s_head, True), ("c1 bottom", INK, MINT, s_bot, True),
            ("c1 serif", INK, MINT, s_serif, False),
            ("oval word", core.ink_of(MINT), CREAM, s_oval, True),
            ("c2 numbers", INK, LEMON, s_num, True), ("c2 labels", INK, LEMON, s_lab, True),
            ("tag", INK, LEMON, s_tag, True), ("cta", ov_txt, TOMATO, s_ov, True),
            ("badge", INK, TOMATO, 24, True),
            ("hdr", PAPER, GROUND, 30, True), ("foot head", PAPER, GROUND, s_foot, True),
            ("foot handle", lit, GROUND, 24, True), ("foot small", PAPER, GROUND, 15, False),
            ("foot url", PAPER, GROUND, 18, True),
        ]
        containers = ("c1", "c2", "photo")
        ignore = {("c1", "c2"), ("c1", "photo"), ("c2", "photo"), ("badge", "c2"), ("tag", "photo"),
                  ("oval", "photo"), ("heart", "c1"), ("heart", "c2"), ("heart", "photo"),
                  ("globe", "photo"), ("tag", "c1"), ("tag", "speech"), ("badge", "c1")}
        cascade = [[(P["x"], P["y"], P["w"], P["h"]), (C2["x"], C2["y"], C2["w"], C2["h"]),
                    (C1["x"], C1["y"], C1["w"], C1["h"])]]

        os.makedirs("out/persona/r1", exist_ok=True)
        out = f"out/persona/r1b/p3_{VERSION}.png"
        await B.render(html, out, W, H, elements=elements, color_pairs=color_pairs, text_pairs=text_pairs,
                       containers=containers, collision_ignore=ignore, cascade_stacks=cascade,
                       page_bg=GROUND)
        print("done", out)

asyncio.run(main())
