"""Persona r1 / p1 — "plantation drive sign-ups are open, this Sunday, link in bio".
Workflow C (fresh poster, bespoke build). Style drawn: 841552212f857b (huge bubble-letter
headline over halftone colour-block shapes on black, ribbon banner, info box).

Reference measured (compare.geometry): coverage 0.814, centroid (0.531, 0.53), content bbox
full-bleed (0,0)-(0.998,0.999). Reference is 736x920 = the same 4:5 as the feed canvas, so it
scales by 1080/736 = 1.467 and its positions are used as proportions.

Adaptations (precedence ladder, section 2):
  * Ground is INK (the style is a black-ground poster; on_dark rules apply to accent type).
  * Hues: the reference uses FIVE (orange, green, yellow, pink, blue); the recipe says "four".
    Count is a target not a ceiling: events dept hue (sky) is fixed by rule and carries the big
    triangle, tomato blob, pink triangle, mint cloud (plants), lemon banner/squiggle = 5.
  * Halftone: section 9 says halftone only on photos, flat on solid colours; the recipe says the
    same dot screen on every shape. MECHANISM kept (one shared print texture, one shared dot
    screen on every shape, same pitch) but expressed as a darker-tone dot screen INSIDE each
    shape's edge, full-contrast and fading, which tex.py sanctions ("texture inside a shape").
  * Serif: one accent word only ("this"), Instrument Serif italic, per section 9.
  * Real facts only: 30+ drives, 4,000+ saplings planted across Kolkata. No date/time/venue.
"""
import asyncio, os, sys, importlib.util, math

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); lay = load("layout")
shapes = load("shapes"); tex = load("tex")

W, H = core.SIZES["feed"]; M = 64
A = core.ACCENTS
PINK, MINT, LEMON, TOMATO, SKY = A[0], A[1], A[2], A[3], A[4]
assert SKY == core.accent_for("events")
INK, PAPER = core.INK, core.PAPER
S = 1080 / 736.0                        # reference px -> canvas px
VERSION = os.environ.get("VER", "v1")

elements = []
def el(label, x, y, w, h): elements.append((label, int(x), int(y), int(w), int(h)))

def dark_of(hex_, amt=0.30):
    """Fill mixed toward ink: the halftone dot colour for a shape."""
    r, g, b = (int(hex_[i:i+2], 16) for i in (1, 3, 5))
    k = 1 - amt
    return "#%02x%02x%02x" % (round(r*k + 10*amt), round(g*k + 10*amt), round(b*k + 10*amt))

_uid = [0]
def ht_shape(tag, bbox, markup, fill, fade, z, stroke=0, pitch=9, dot=1.8):
    """A flat colour shape with a fading dot screen inside its own edge.
    markup: svg shapes in CANVAS coords (no fill attr). fade: (x1,y1,x2,y2) canvas coords,
    dots full at (x1,y1) and gone at (x2,y2)."""
    _uid[0] += 1; u = _uid[0]
    x, y, w, h = bbox
    sw = f'stroke="{fill}" stroke-width="{stroke}" stroke-linejoin="round"' if stroke else ""
    fx1, fy1, fx2, fy2 = fade
    return (f'<svg data-tag="{tag}" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" '
            f'style="position:absolute;left:{x}px;top:{y}px;z-index:{z};overflow:visible" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><clipPath id="c{u}">{markup}</clipPath>'
            f'<pattern id="p{u}" width="{pitch}" height="{pitch}" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">'
            f'<circle cx="{pitch/2}" cy="{pitch/2}" r="{dot}" fill="{dark_of(fill)}"/></pattern>'
            f'<linearGradient id="g{u}" gradientUnits="userSpaceOnUse" x1="{fx1}" y1="{fy1}" x2="{fx2}" y2="{fy2}">'
            f'<stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
            f'<mask id="m{u}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#g{u})"/></mask></defs>'
            f'<g fill="{fill}" {sw}>{markup}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#p{u})" clip-path="url(#c{u})" mask="url(#m{u})"/></svg>')

def poly(pts_ref):
    return '<polygon points="' + " ".join(f"{x*S:.0f},{y*S:.0f}" for x, y in pts_ref) + '"/>'

def doodle(kind, x, y, size, fill, rot=0, z=7):
    return (f'<div data-tag="doodle" style="position:absolute;top:{y}px;left:{x}px;width:{size}px;height:{size}px;z-index:{z}">'
            f'{dd.stamp(kind, fill, rot=rot)}</div>')

async def main():
    # ---- MEASURE the type before laying anything out ----------------------------------
    PRE = "SIGN-UPS OPEN"
    L1, L2 = "PLANT", "SUNDAY"
    BAN = "AQUATERRA PLANTATION DRIVES"
    I1, I2 = "30+ DRIVES. 4,000+ SAPLINGS", "PLANTED ACROSS KOLKATA"
    C1, C2 = "LINK IN BIO", "@ngo.aquaterra"
    ms = await B.measure_text([
        dict(text=L1, font="d", size=100, weight=900),
        dict(text=L2, font="d", size=100, weight=900),
        dict(text=PRE, font="d", size=100, weight=900),
        dict(text=BAN, font="d", size=100, weight=900),
        dict(text=I1, font="d", size=100, weight=900),
        dict(text=I2, font="d", size=100, weight=900),
        dict(text=C1, font="d", size=100, weight=900),
        dict(text=C2, font="m", size=100, weight=700),
        dict(text="this", font="s", size=100, style="italic"),
    ])
    tw = {k: m["text_w"] for k, m in zip(["l1", "l2", "pre", "ban", "i1", "i2", "c1", "c2", "this"], ms)}
    gh = {k: m["glyph_h"] for k, m in zip(["l1", "l2", "pre", "ban", "i1", "i2", "c1", "c2", "this"], ms)}
    fs = lambda key, width: width / tw[key] * 100       # font px so the string is `width` wide
    f_l1, f_l2 = fs("l1", 905), fs("l2", 940)
    f_pre = fs("pre", 420)
    f_ban = fs("ban", 800)
    f_i1, f_i2 = fs("i1", 740), fs("i2", 600)
    f_c1 = fs("c1", 330)
    f_c2 = fs("c2", 330)
    f_this = 100
    print("font px  l1 %.0f l2 %.0f pre %.0f ban %.0f i1 %.0f i2 %.0f c1 %.0f c2 %.0f" %
          (f_l1, f_l2, f_pre, f_ban, f_i1, f_i2, f_c1, f_c2))
    print("glyph_h/100px  l1 %s l2 %s" % (gh["l1"], gh["l2"]))

    out = []
    # ---- colour shapes (z 1-3) ------------------------------------------------------------
    # tomato splat, bleeds off top and right
    blob_pts = [(385,-10),(445,45),(405,78),(470,95),(410,140),(470,160),(335,235),(380,262),(470,258),
                (520,232),(560,262),(580,225),(650,215),(660,175),(750,165),(750,-10)]
    bx0, by0, bx1, by1 = 330*S, -20, 1100, 270*S
    out.append(ht_shape("blob", (int(bx0), -20, int(bx1-bx0), int(by1+20)), poly(blob_pts), TOMATO,
                        (1080, 0, 560, 420), 1, stroke=26))
    el("blob", bx0-10, 0, 1080-bx0+10, by1+10)
    # pink triangle behind the headline
    pk = [(500,452),(692,524),(522,792),(330,600)]
    out.append(ht_shape("tri_pink", (int(330*S), int(452*S), int((692-330)*S), int((792-452)*S)), poly(pk), PINK,
                        (900, 760, 560, 1100), 1, stroke=18))
    el("tri_pink", 330*S, 452*S, (692-330)*S, (792-452)*S)
    # sky (department) triangle, bleeds off right and bottom
    bl = [(706,468),(760,468),(760,940),(428,940),(470,822),(566,690)]
    out.append(ht_shape("tri_blue", (int(428*S), int(468*S), 1080-int(428*S), 1350-int(468*S)), poly(bl), SKY,
                        (1080, 760, 700, 1350), 1, stroke=18))
    el("tri_blue", 428*S, 468*S, 1080-428*S, 1350-468*S)
    # mint cloud, bleeds off the bottom
    circ = [(215,1215,92),(318,1150,88),(440,1140,82),(548,1205,88),(575,1295,92),(425,1305,100),(265,1305,100),(160,1280,82),(370,1215,112),(300,1230,100)]
    cm = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy, r in circ) + '<rect x="160" y="1250" width="420" height="140"/>'
    out.append(ht_shape("cloud", (70, 1048, 560, 330), cm, MINT, (130, 1350, 560, 1060), 1, pitch=9, dot=1.8))
    el("cloud", 70, 1048, 560, 302)
    # ---- lemon squiggle (stroke) -------------------------------------------------------------
    pts = []
    R, s = 46, 22
    for i in range(0, 241):
        t = i / 240 * 3.6 * 2 * math.pi
        pts.append((618 + s * t - R * math.sin(t), 1190 + R * math.cos(t) * 0.9))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    sq = (f'<svg data-tag="squiggle" viewBox="600 1100 500 160" width="500" height="160" '
          f'style="position:absolute;left:600px;top:1100px;z-index:3;overflow:visible" xmlns="http://www.w3.org/2000/svg">'
          f'<path d="{d}" fill="none" stroke="{LEMON}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    out.append(sq); el("squiggle", 600, 1100, 480, 160)
    # ---- mint rays top (three strokes) ---------------------------------------------------------
    rays = (f'<svg data-tag="rays" viewBox="330 60 120 110" width="120" height="110" style="position:absolute;left:330px;top:60px;z-index:4" xmlns="http://www.w3.org/2000/svg">'
            f'<g stroke="{MINT}" stroke-width="16" stroke-linecap="round">'
            f'<line x1="338" y1="108" x2="414" y2="76"/><line x1="352" y1="140" x2="440" y2="118"/><line x1="360" y1="164" x2="440" y2="164"/></g></svg>')
    out.append(rays); el("rays", 330, 60, 120, 110)

    # ---- logo on a cream pill (never white-inverted) ---------------------------------------
    out.append(f'<div data-tag="logo" style="position:absolute;left:{M}px;top:48px;width:253px;height:58px;border-radius:999px;'
               f'background:{core.CREAM};z-index:20;display:flex;align-items:center;justify-content:center">'
               f'<img src="{core.LOGO}" style="height:34px"></div>')
    el("logo", M, 48, 253, 58)

    # ---- pre-tag ---------------------------------------------------------------------------------
    out.append(f'<div data-tag="pretag" style="position:absolute;left:170px;top:178px;font-family:var(--d);font-weight:900;'
               f'font-size:{f_pre:.1f}px;line-height:1;color:#fff;white-space:nowrap;transform:rotate(-3deg);z-index:12">{PRE}</div>')
    el("pretag", 170, 178, 421, 71)

    # ---- lemon banner (slanted, bleeds off left) ----------------------------------------------------
    bn_w, bn_h = 1000, 128
    out.append(f'<div data-tag="banner" style="position:absolute;left:-30px;top:262px;width:{bn_w}px;height:{bn_h}px;background:{LEMON};'
               f'transform:rotate(-4deg);transform-origin:0 50%;z-index:11;display:flex;align-items:center;padding-left:{M+30+24}px">'
               f'<span data-tag="bantext" style="font-family:var(--d);font-weight:900;font-size:{f_ban:.1f}px;line-height:1;color:{INK};white-space:nowrap">{BAN}</span></div>')
    bb = lay.rotated_bbox(-30, 262, bn_w, bn_h, -4)
    el("banner", *bb)

    # ---- headline (huge white bubble caps, ink outline + hard drop) ------------------------------
    def head(text, f, x, y, rot, tag, w):
        return (f'<div data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;font-family:var(--d);font-weight:900;'
                f'font-size:{f:.1f}px;line-height:.82;color:#fff;white-space:nowrap;transform:rotate({rot}deg);z-index:14;'
                f'-webkit-text-stroke:10px {INK};paint-order:stroke fill;text-shadow:10px 12px 0 {INK}">{text}</div>')
    y1, y2 = 372, 664
    out.append(head(L1, f_l1, 88, y1, -3, "line1", 905))
    out.append(head(L2, f_l2, 70, y2, 2, "line2", 940))
    h1 = f_l1 * .82; h2 = f_l2 * .82
    el("line1", *lay.rotated_bbox(88, y1 + 8, 913, 266, -3))
    el("line2", *lay.rotated_bbox(70, y2 + 8, 945, 231, 2))

    # ---- the single serif accent word, tucked between the lines --------------------------------------
    out.append(f'<div data-tag="this" style="position:absolute;left:{W-64-330}px;top:574px;font-family:var(--s);font-style:italic;'
               f'font-size:{f_this}px;line-height:1;color:{LEMON};z-index:16;transform:rotate(-6deg);'
               f'-webkit-text-stroke:6px {INK};paint-order:stroke fill">this</div>')
    el("this", W-64-330, 574, 170, 136)

    # ---- info box (tomato, slanted) -------------------------------------------------------------------
    ix, iy, iw, ih = 182, 950, 800, 168
    out.append(f'<div data-tag="infobox" style="position:absolute;left:{ix}px;top:{iy}px;width:{iw}px;height:{ih}px;background:{TOMATO};'
               f'transform:rotate(-3deg);z-index:13;display:flex;flex-direction:column;justify-content:center;gap:10px;padding-left:44px;'
               f'box-shadow:12px 12px 0 {core.outline_of(INK)}">'
               f'<span data-tag="info1" style="font-family:var(--d);font-weight:900;font-size:{f_i1:.1f}px;line-height:1;color:{INK};white-space:nowrap">{I1}</span>'
               f'<span data-tag="info2" style="font-family:var(--d);font-weight:900;font-size:{f_i2:.1f}px;line-height:1;color:{INK};white-space:nowrap">{I2}</span></div>')
    el("infobox", *lay.rotated_bbox(ix, iy, iw, ih, -3))

    # ---- cloud text ------------------------------------------------------------------------------------
    out.append(f'<div data-tag="cloudtext" style="position:absolute;left:150px;top:1150px;width:370px;display:flex;flex-direction:column;'
               f'align-items:center;gap:14px;z-index:15;transform:rotate(-3deg)">'
               f'<span style="font-family:var(--d);font-weight:900;font-size:{f_c1:.1f}px;line-height:1;color:{core.text_on(MINT)};white-space:nowrap">{C1}</span>'
               f'<span style="font-family:var(--m);font-weight:700;font-size:{f_c2:.1f}px;line-height:1;color:{core.text_on(MINT)};white-space:nowrap">{C2}</span></div>')
    el("cloudtext", 150, 1150, 375, 128)

    # ---- sparkles (lemon) --------------------------------------------------------------------------------
    for lab, k, x, y, sz in [("sp1", "sparkle", M, 112, 84), ("sp2", "sparkle", 612, 118, 64),
                             ("sp3", "sparkle", M, 928, 90), ("sp4", "sparkle", M + 6, 1030, 66)]:
        out.append(doodle(k, x, y, sz, LEMON)); el(lab, x, y, sz, sz)

    # ---- footer line: AQ handle is inside the cloud; nothing else ------------------------------------------
    html = B.page(W, H, INK, "".join(out), grain=False)

    shape_labels = ["blob", "tri_pink", "tri_blue", "cloud", "squiggle", "rays"]
    top_labels = ["logo", "pretag", "banner", "line1", "line2", "this", "infobox", "cloudtext", "sp1", "sp2", "sp3", "sp4"]
    collision_ignore = {frozenset((a, b)) for a in shape_labels for b in top_labels + shape_labels if a != b}
    # by-design overlaps among type/furniture: banner kisses pretag/line1; line2 rests on infobox; this tucks between
    collision_ignore |= {frozenset(p) for p in [("pretag", "banner"), ("banner", "line1"), ("line1", "line2"),
                                                 ("line2", "infobox"),
                                                 ("sp1", "pretag"), ("sp2", "pretag"), ("sp3", "infobox"), ("sp4", "infobox"),
                                                 ("infobox", "cloudtext"), ("cloudtext", "squiggle")]}
    color_pairs = [("blob", TOMATO, INK), ("tri_pink", PINK, INK), ("tri_blue", SKY, INK), ("cloud", MINT, INK),
                   ("banner", LEMON, INK), ("infobox", TOMATO, INK), ("squiggle", LEMON, INK), ("rays", MINT, INK)]
    text_pairs = [("line1", PAPER, INK, int(f_l1), True), ("line2", PAPER, INK, int(f_l2), True),
                  ("pretag", PAPER, INK, int(f_pre), True),
                  ("banner", INK, LEMON, int(f_ban), True), ("infobox", INK, TOMATO, int(f_i2), True),
                  ("cloudtext", core.text_on(MINT), MINT, int(f_c2), True),
                  ("this", LEMON, INK, int(f_this), True)]
    containers = ("banner", "infobox", "cloud")
    bleed_tags = ("blob", "tri_blue", "cloud", "banner", "squiggle")
    reading_order = [("pretag",) + tuple(elements[[e[0] for e in elements].index("pretag")][1:]),
                     ("banner",) + tuple(elements[[e[0] for e in elements].index("banner")][1:]),
                     ("line1",) + tuple(elements[[e[0] for e in elements].index("line1")][1:]),
                     ("line2",) + tuple(elements[[e[0] for e in elements].index("line2")][1:]),
                     ("infobox",) + tuple(elements[[e[0] for e in elements].index("infobox")][1:])]
    if os.environ.get('DUMP'):
        open(os.environ['DUMP'],'w',encoding='utf-8').write(html); return
    pf = lay.preflight(W, H, elements, html=html, color_pairs=color_pairs, text_pairs=text_pairs,
                       containers=containers, collision_ignore=collision_ignore, reading_order=reading_order,
                       bleed_tags=bleed_tags, page_bg=INK, core=core, expect_hero=True)
    os.makedirs("out/persona/r1", exist_ok=True)
    B.containers = containers   # WORKAROUND: build._shoot references an undefined global `containers` (engine mid-edit)
    await B.render(html, f"out/persona/r1/p1_{VERSION}.png", W, H, elements=elements, color_pairs=color_pairs,
                   text_pairs=text_pairs, containers=containers, collision_ignore=collision_ignore,
                   reading_order=reading_order, bleed_tags=bleed_tags, page_bg=INK, expect_hero=True)
    print("done")

asyncio.run(main())
