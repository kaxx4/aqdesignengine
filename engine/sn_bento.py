"""STARRY NIGHT 3.0: the BENTO element set (owner reference, 2026-11-30: a nine-cell Christmas bento,
"build these individual elements exactly like the reference"). Holly, starburst + sparkles, ornament,
snowman, candy cane, gift boxes, a tangle of bulb lights, a small tree, Santa.

These keep the REFERENCE's palette (tomato red, hot pink, lavender, cream, deep green, maroon), as asked,
and the house SPRAY material: flat matte shapes shaded only by stipple whose density follows a gradient
(sn_globe._G does the gradient + spray bookkeeping). Each element is drawn in its own small frame and
placed with (x, y, scale), so it can be exported alone or dropped onto a poster."""
import math, random
from starrynight import W
from sn_globe import _G, _poly, _star

RED, PINK, LAV, CREAM, GREEN, MAROON, WHITE = "#FF4B1F", "#F784DE", "#A79CF4", "#FCE3D2", "#0F4D3C", "#6E1430", "#FFFFFF"
LAV_DEEP, GREEN_LIT, BROWN = "#7F74E2", "#1D6B50", "#B4532A"


def _place(p, x, y, scale, body, z):
    p.svg(0, 0, W, p.H, f'<g transform="translate({x} {y}) scale({scale})">{body}</g>', z=z, tag="decor")


def sparkle_path(x, y, rx, ry=None):
    """The concave four-point sparkle the reference scatters everywhere."""
    ry = ry or rx
    return f"M{x} {y - ry} Q{x} {y} {x + rx} {y} Q{x} {y} {x} {y + ry} Q{x} {y} {x - rx} {y} Q{x} {y} {x} {y - ry} Z"


def _shade_radial(g, color, shape, cx, cy, r, inner=.45, outer=.9, seed=0):
    """Stipple that is clear at (cx, cy) and dense at radius r: the round-object shading."""
    return g.spray(color, shape, g.rad(cx, cy, r, [(0, 0), (inner, 0), (1, outer)]), seed=seed)


# ── 1. HOLLY ───────────────────────────────────────────────────────────────────────────────────
def _leaf(bx, by, ang, L, Wd, spikes=6):
    a = math.radians(ang); dx, dy, nx, ny = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    def side(sgn):
        pts = []
        for i in range(2 * spikes + 1):
            t = i / (2 * spikes); w = Wd * math.sin(math.pi * t) ** .7 * (1.0 if i % 2 else .7)
            pts.append((bx + t * L * dx + sgn * w * nx, by + t * L * dy + sgn * w * ny))
        return pts
    right, left = side(1), side(-1)
    tip = (bx + L * dx, by + L * dy)
    return right, left, tip


def holly(p, x=0, y=0, scale=1.0, z=8, seed=1):
    g = _G(p, scale); r = random.Random(seed); s = ""
    for k, (ang, L) in enumerate(((198, 175), (-18, 170), (100, 150))):
        right, left, tip = _leaf(200, 185, ang, L, 50)
        s += f'<polygon points="{_poly(*right, *reversed(left))}" fill="{GREEN}"/>'
        s += f'<polygon points="{_poly(*right, (200, 185))}" fill="{GREEN_LIT}"/>'
        s += f'<line x1="200" y1="185" x2="{200 + (tip[0] - 200) * .86:.1f}" y2="{185 + (tip[1] - 185) * .86:.1f}" stroke="#2E8A66" stroke-width="3" stroke-linecap="round"/>'
        for _ in range(7):
            t, o = r.uniform(.25, .85), r.uniform(-22, 22); a = math.radians(ang)
            s += f'<circle cx="{200 + t * L * math.cos(a) - o * math.sin(a):.1f}" cy="{185 + t * L * math.sin(a) + o * math.cos(a):.1f}" r="{r.choice([1.6, 2.2])}" fill="{PINK}"/>'
    for i, (bx, by) in enumerate(((176, 178), (226, 172), (204, 220))):
        s += f'<circle cx="{bx}" cy="{by}" r="29" fill="{RED}"/>'
        s += _shade_radial(g, MAROON, f'<circle cx="{bx}" cy="{by}" r="29" fill="FILL"/>', bx - 10, by - 10, 42, .45, .8, seed=i)
        s += f'<circle cx="{bx + 4}" cy="{by - 18}" r="3.2" fill="{MAROON}"/>'
    _place(p, x, y, scale, s, z)


# ── 2. STARBURST + SPARKLES ────────────────────────────────────────────────────────────────────
def starburst(p, x=0, y=0, scale=1.0, z=8, seed=2, gold=False):
    """gold=True: the Starry Night poster's i-dot (owner SN 3.0 poster, 2026-11-30): yellow body, orange depth, cream tips."""
    g = _G(p, scale); r = random.Random(seed)
    LAV, LAV_DEEP, PINK = (("#F9B514", "#E9721C", "#FFE7A0") if gold else (globals()["LAV"], globals()["LAV_DEEP"], globals()["PINK"]))
    outer = [185, 150, 176, 138, 192, 158, 150, 182, 142, 168]
    pts = []
    for i in range(20):
        a = math.radians(-90 + i * 18 + (r.uniform(-5, 5) if i % 2 == 0 else 0))
        rr = outer[i // 2] if i % 2 == 0 else 62
        pts.append((210 + rr * math.cos(a), 205 + rr * math.sin(a)))
    star = f'<polygon points="{_poly(*pts)}" fill="FILL"/>'
    s = f'<path d="{sparkle_path(52, 196, 84, 58)}" fill="{WHITE}"/>'
    s += g.spray(PINK, f'<path d="{sparkle_path(52, 196, 84, 58)}" fill="FILL"/>', g.lin(0, 140, 140, 260, [(0, 0), (.55, 0), (1, .6)]), seed=1)
    s += star.replace("FILL", LAV)
    s += g.spray(WHITE, star, g.rad(170, 160, 200, [(0, .85), (.5, .2), (1, 0)]), seed=2)
    s += g.spray(LAV_DEEP, star, g.rad(250, 260, 170, [(0, .55), (.7, 0)]), seed=3)
    s += f'<path d="{sparkle_path(338, 312, 62, 76)}" fill="{WHITE}"/>'
    s += g.spray(PINK, f'<path d="{sparkle_path(338, 312, 62, 76)}" fill="FILL"/>', g.lin(300, 260, 380, 380, [(0, 0), (.5, 0), (1, .7)]), seed=4)
    for (sx, sy, sr) in ((108, 38, 16), (318, 36, 13), (300, 112, 28), (128, 352, 28), (372, 186, 12)):
        s += f'<path d="{sparkle_path(sx, sy, sr)}" fill="{WHITE}"/>'
    _place(p, x, y, scale, s, z)


# ── 3. ORNAMENT ────────────────────────────────────────────────────────────────────────────────
def ornament(p, x=0, y=0, scale=1.0, z=8, seed=3):
    g = _G(p, scale); r = random.Random(seed); clip = p.id("orn")
    cx, cy, R = 200, 228, 158
    top = [(30, 60), (370, 60), (370, 112)]
    for i, xx in enumerate(range(362, 30, -26)):
        top.append((xx - 13, 112 + r.uniform(34, 78) * (1 if i % 2 == 0 else 0)) if i % 2 == 0 else (xx, 112))
    top += [(30, 112)]
    bot = [(30, 400), (370, 400), (370, 330)]
    for i, xx in enumerate(range(362, 30, -26)):
        bot.append((xx - 13, 330 - r.uniform(48, 90)) if i % 2 == 0 else (xx, 330))
    bot += [(30, 330)]
    band = "M28 292 C120 250 250 220 380 112"
    inside = (f'<polygon points="{_poly(*top)}" fill="{RED}"/><polygon points="{_poly(*bot)}" fill="{RED}"/>'
              f'<path d="{band}" stroke="{LAV}" stroke-width="58" fill="none"/>')
    inside += g.spray(MAROON, f'<path d="{band}" stroke="FILL" stroke-width="58" fill="none"/>', g.lin(28, 0, 380, 0, [(0, .95), (.3, .6), (.55, 0)]), seed=1)
    inside += g.spray(WHITE, f'<path d="{band}" stroke="FILL" stroke-width="58" fill="none"/>', g.lin(28, 0, 380, 0, [(.55, 0), (.8, .55), (1, .2)]), seed=2)
    s = (f'<defs><clipPath id="{clip}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>'
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{WHITE}"/><g clip-path="url(#{clip})">{inside}</g>')
    s += _shade_radial(g, LAV, f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="FILL"/>', cx - 70, cy - 80, R * 1.3, .68, .6, seed=3)
    s += (f'<g transform="rotate(-14 200 62)"><rect x="160" y="34" width="80" height="58" rx="10" fill="{MAROON}"/>'
          f'<ellipse cx="200" cy="36" rx="40" ry="10" fill="#8C2244"/></g>')
    _place(p, x, y, scale, s, z)


# ── 4. SNOWMAN ─────────────────────────────────────────────────────────────────────────────────
def snowman(p, x=0, y=0, scale=1.0, z=8):
    g = _G(p, scale); s = ""
    for i, (cx, cy, R) in enumerate(((205, 292, 106), (200, 140, 72))):
        s += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{WHITE}"/>'
        s += _shade_radial(g, LAV, f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="FILL"/>', cx - R * .35, cy - R * .35, R * 1.35, .5, .9, seed=i)
    s += (f'<path d="M142 92 C146 46 254 46 258 92 Z" fill="{LAV}"/>'
          f'<rect x="136" y="82" width="128" height="26" rx="13" fill="{LAV_DEEP}"/>')
    s += g.spray(WHITE, '<path d="M142 92 C146 46 254 46 258 92 Z" fill="FILL"/>', g.rad(180, 60, 70, [(0, .6), (1, 0)]), seed=5)
    s += (f'<circle cx="180" cy="132" r="7.5" fill="{MAROON}"/><circle cx="222" cy="130" r="7.5" fill="{MAROON}"/>'
          f'<polygon points="194,138 112,160 194,172" fill="{RED}"/><polygon points="194,157 112,160 194,172" fill="#E0360F"/>'
          f'<path d="M178 176 Q200 192 224 170" stroke="{MAROON}" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    for (bx, by) in ((158, 244), (150, 296), (160, 350)):
        s += f'<circle cx="{bx}" cy="{by}" r="10" fill="{MAROON}"/>'
    _place(p, x, y, scale, s, z)


# ── 5. CANDY CANE ──────────────────────────────────────────────────────────────────────────────
def candy_cane(p, x=0, y=0, scale=1.0, z=8):
    g = _G(p, scale); m = p.id("ccm")
    d = "M262 372 L262 150 C262 50 120 50 120 150 L120 188"
    tube = f'<path d="{d}" stroke="#fff" stroke-width="64" fill="none" stroke-linecap="round"/>'
    stripes = "".join(f'<rect x="{-200 + i * 58}" y="-100" width="30" height="700" fill="{RED}" transform="rotate(38 200 200)"/>' for i in range(14))
    s = f'<defs><mask id="{m}" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="420">{tube}</mask></defs>'
    s += f'<g transform="rotate(14 200 210)"><g mask="url(#{m})"><rect x="0" y="0" width="400" height="420" fill="{WHITE}"/>{stripes}'
    s += g.spray(PINK, '<rect x="0" y="0" width="400" height="420" fill="FILL"/>', g.lin(0, 0, 400, 0, [(0, 0), (.57, 0), (.578, .85), (.645, 0), (1, 0)]), seed=1)   # a strip on the stem's left edge only: a gradient PADS past its end stops
    s += g.spray(MAROON, '<rect x="0" y="0" width="400" height="420" fill="FILL"/>', g.lin(88, 0, 128, 0, [(0, .6), (1, 0)]), seed=3)
    s += '</g></g>'
    _place(p, x, y, scale, s, z)


# ── 6. GIFT BOX ────────────────────────────────────────────────────────────────────────────────
GIFTS = {   # top, left face, right face, ribbon, side-spray colour
    1: ("#C6A3F3", "#A99CF4", "#DDB0F0", CREAM, RED),
    2: ("#B7ACF7", "#9C92EE", "#C9A3E6", GREEN, RED),
    3: (CREAM, "#E2D3F4", "#F6D3E3", PINK, LAV),
}


def _pom(g, cx, cy, R, seed=0):
    pts = [(cx + R * (1 + .14 * (k % 2)) * math.cos(math.radians(k * 15)), cy + R * (1 + .14 * (k % 2)) * math.sin(math.radians(k * 15))) for k in range(24)]
    shape = f'<polygon points="{_poly(*pts)}" fill="FILL"/>'
    return shape.replace("FILL", CREAM) + _shade_radial(g, PINK, shape, cx - 10, cy - 10, R * 1.3, .55, .55, seed=seed)


def gift(p, x=0, y=0, scale=1.0, z=8, variant=1, tilt=-6):
    g = _G(p, scale); top_c, l_c, r_c, rib, sp = GIFTS[variant]
    cx, cy, sz = 200, 200, 150; a, b = sz * .87, sz * .5
    N, E, C, Wp = (cx, cy - 2 * b), (cx + a, cy - b), (cx, cy), (cx - a, cy - b)
    Cb, Wb, Eb = (cx, cy + sz), (cx - a, cy - b + sz), (cx + a, cy - b + sz)
    mid = lambda P, Q: ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    faces = {"top": (N, E, C, Wp), "left": (Wp, C, Cb, Wb), "right": (C, E, Eb, Cb)}
    s = ""
    for name, col in (("left", l_c), ("right", r_c), ("top", top_c)):
        cid = p.id("gf"); pts = _poly(*faces[name])
        s += f'<defs><clipPath id="{cid}"><polygon points="{pts}"/></clipPath></defs><polygon points="{pts}" fill="{col}"/><g clip-path="url(#{cid})">'
        if name == "top":
            for P, Q in ((mid(N, Wp), mid(E, C)), (mid(N, E), mid(Wp, C))):
                s += f'<line x1="{P[0]}" y1="{P[1]}" x2="{Q[0]}" y2="{Q[1]}" stroke="{rib}" stroke-width="24"/>'
        else:
            P = mid(Wp, C) if name == "left" else mid(C, E)
            s += f'<line x1="{P[0]}" y1="{P[1] - 20}" x2="{P[0]}" y2="{P[1] + sz + 20}" stroke="{rib}" stroke-width="24"/>'
            ys = min(q[1] for q in faces[name]); ye = max(q[1] for q in faces[name])
            s += g.spray(sp, f'<polygon points="{pts}" fill="FILL"/>', g.lin(0, ys, 0, ye, [(0, 0), (.6, 0), (1, .5)]), seed=3 if name == "left" else 4)
        s += '</g>'
    s += _pom(g, cx, cy - b - 18, 40, seed=7)
    _place(p, x, y, scale, f'<g transform="rotate({tilt} 200 220)">{s}</g>', z)


# ── 7. BULB LIGHTS ─────────────────────────────────────────────────────────────────────────────
WIRE = ("M40 370 C90 330 120 300 110 260 C100 220 60 230 75 255 C90 280 150 270 170 230 C190 190 160 150 200 140 "
        "C240 130 260 180 290 170 C320 160 300 120 330 110 C360 100 390 140 380 170 C370 200 330 200 345 230 "
        "C360 260 420 250 440 280 C460 310 430 350 400 350 C370 350 360 320 330 330 C300 340 300 380 260 380")
BULBS = [(40, 370, 150, RED), (75, 255, 200, CREAM), (170, 230, -40, LAV), (200, 140, -110, GREEN), (290, 170, 70, RED),
         (330, 110, -70, CREAM), (380, 170, 10, RED), (345, 230, 160, LAV), (440, 280, 20, CREAM), (330, 330, 95, GREEN),
         (260, 380, 175, LAV)]


def bulb_lights(p, x=0, y=0, scale=1.0, z=8):
    g = _G(p, scale)
    s = f'<path d="{WIRE}" stroke="{MAROON}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    body = "M-25 -14 C-36 -44 -20 -76 0 -86 C20 -76 36 -44 25 -14 Z"
    for i, (bx, by, ang, col) in enumerate(BULBS):
        inner = f'<rect x="-12" y="-16" width="24" height="20" rx="4" fill="{BROWN}"/><path d="{body}" fill="{col}"/>'
        if col == CREAM:
            inner += f'<polygon points="-10,-58 -2,-50 -10,-42 -18,-50" fill="{RED}"/><polygon points="10,-36 17,-29 10,-22 3,-29" fill="{RED}"/>'
        shade = WHITE if col in (RED, GREEN, LAV) else LAV
        inner += g.spray(shade, f'<path d="{body}" fill="FILL"/>', g.lin(-30, -80, 30, -10, [(0, .9), (.45, .1), (1, 0)]), seed=i)
        s += f'<g transform="translate({bx} {by}) rotate({ang + 90})">{inner}</g>'
    _place(p, x, y, scale, s, z)


# ── 8. SMALL TREE ──────────────────────────────────────────────────────────────────────────────
def small_tree(p, x=0, y=0, scale=1.0, z=8, seed=8):
    g = _G(p, scale); r = random.Random(seed)
    s = f'<rect x="184" y="370" width="34" height="74" fill="#7A3524"/>'
    s += g.spray(RED, '<rect x="184" y="370" width="34" height="74" fill="FILL"/>', g.lin(0, 370, 0, 444, [(0, .9), (1, .1)]), seed=1)
    tiers = [(60, 150, 62), (110, 218, 96), (162, 292, 126), (220, 378, 156)]
    for i, (t, b, hw) in enumerate(reversed(tiers)):
        n = 3 + (len(tiers) - 1 - i)
        d = f"M200 {t} L{200 + hw} {b} "
        for k in range(n):
            x0 = 200 + hw - 2 * hw * k / n; x1 = 200 + hw - 2 * hw * (k + 1) / n
            d += f"Q{(x0 + x1) / 2:.1f} {b + 26} {x1:.1f} {b} "
        d += "Z"
        s += f'<path d="{d}" fill="{GREEN}"/>'
        s += g.spray("#09302A", f'<path d="{d}" fill="FILL"/>', g.lin(0, t, 0, b + 26, [(0, 0), (.6, 0), (1, .7)]), seed=2 + i)
    for (y0, hw0, y1, hw1) in ((128, 40, 168, 70), (196, 70, 248, 104), (262, 98, 330, 140)):
        s += f'<path d="M{200 - hw0} {y0} Q200 {y1 + 18} {200 + hw1} {y1}" stroke="{MAROON}" stroke-width="3" fill="none"/>'
    for _ in range(30):
        yy = r.uniform(80, 380); s += f'<circle cx="{200 + r.uniform(-1, 1) * (yy - 60) * .42:.1f}" cy="{yy:.1f}" r="1.8" fill="{PINK}"/>'
    for i, (bx, by) in enumerate(((176, 128), (226, 140), (150, 196), (206, 186), (250, 222), (128, 262), (188, 250), (262, 284),
                                  (100, 340), (160, 322), (228, 334), (300, 350))):
        s += f'<circle cx="{bx}" cy="{by}" r="{12 if i % 3 else 14}" fill="{(PINK, CREAM, WHITE, RED)[i % 4]}"/>'
    s += f'<polygon points="{_star(200, 54, 30, .5)}" fill="{CREAM}" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"/>'
    _place(p, x, y, scale, f'<g transform="rotate(-7 200 440)">{s}</g>', z)


# ── 9. SANTA ───────────────────────────────────────────────────────────────────────────────────
def _cloud(cx, cy, rx, ry, n, bump, rot=0):
    pts = []
    for k in range(n * 6):
        a = math.radians(rot + k * 360 / (n * 6)); w = 1 + bump * abs(math.sin(math.radians(k * 360 / (n * 6) * n / 2)))
        pts.append((cx + rx * w * math.cos(a), cy + ry * w * math.sin(a)))
    return f'<polygon points="{_poly(*pts)}" fill="FILL"/>'


def santa(p, x=0, y=0, scale=1.0, z=8, rays=False):
    g = _G(p, scale); s = ""
    if rays:
        rp = []
        for i in range(32):
            a = math.radians(i * 360 / 32); rr = 300 if i % 2 == 0 else 120
            rp.append((250 + rr * math.cos(a), 250 + rr * math.sin(a)))
        s += f'<polygon points="{_poly(*rp)}" fill="{LAV}"/>'
    coat = "M40 540 C40 420 110 360 250 356 C390 360 460 420 460 540 Z"
    s += f'<path d="{coat}" fill="{RED}"/>'
    s += g.spray(MAROON, f'<path d="{coat}" fill="FILL"/>', g.lin(40, 0, 460, 0, [(0, .55), (.25, 0), (.75, 0), (1, .55)]), seed=1)
    s += g.spray(PINK, f'<path d="{coat}" fill="FILL"/>', g.lin(0, 356, 0, 540, [(0, .45), (.3, 0)]), seed=2)
    ruff = _cloud(250, 366, 118, 42, 9, .18)
    s += ruff.replace("FILL", PINK)
    s += f'<circle cx="250" cy="512" r="11" fill="{MAROON}"/>'
    s += '<ellipse cx="250" cy="222" rx="74" ry="78" fill="#F59BD3"/>'
    beard = ("M132 250 C128 320 160 396 206 430 C228 446 272 446 294 430 C340 396 372 320 368 250 "
             "C340 280 300 286 284 272 C266 288 234 288 216 272 C200 286 160 280 132 250 Z")
    s += f'<path d="{beard}" fill="{WHITE}"/>'
    s += g.spray(LAV, f'<path d="{beard}" fill="FILL"/>', g.rad(250, 290, 190, [(0, 0), (.55, .1), (1, .85)]), seed=3)
    for (cx, cy, sg) in ((218, 334, 1), (282, 334, -1), (230, 378, 1), (270, 382, -1), (250, 412, 1), (196, 296, 1), (304, 296, -1)):
        s += (f'<path d="M{cx} {cy} c{6 * sg} -8 {16 * sg} -2 {14 * sg} 8 c{-2 * sg} 9 {-14 * sg} 10 {-16 * sg} 0 '
              f'c{-1 * sg} -7 {6 * sg} -9 {9 * sg} -4" stroke="{PINK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    s += f'<path d="M234 300 Q250 312 266 300" stroke="{MAROON}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    for sg in (1, -1):
        must = f'M250 262 C{250 + 34 * sg} 234 {250 + 86 * sg} 236 {250 + 108 * sg} 272 C{250 + 80 * sg} 280 {250 + 48 * sg} 290 250 280 Z'
        s += f'<path d="{must}" fill="{WHITE}"/>'
        s += g.spray(LAV, f'<path d="{must}" fill="FILL"/>', g.lin(250, 0, 250 + 108 * sg, 0, [(0, 0), (.6, .1), (1, .7)]), seed=4 + (sg > 0))
        s += f'<path d="M{250 + 14 * sg} 214 q{14 * sg} 10 {28 * sg} 0" stroke="{MAROON}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        s += (f'<path d="M{250 + 10 * sg} 196 C{250 + 22 * sg} 176 {250 + 54 * sg} 176 {250 + 64 * sg} 194 '
              f'C{250 + 46 * sg} 190 {250 + 28 * sg} 192 {250 + 10 * sg} 202 Z" fill="{WHITE}"/>')
    s += f'<ellipse cx="250" cy="246" rx="18" ry="15" fill="#F59BD3" stroke="{MAROON}" stroke-width="3"/>'
    hat = "M150 132 C160 40 300 20 360 70 C410 110 430 170 436 226 C410 200 380 150 340 132 Z"
    s += f'<path d="{hat}" fill="{RED}"/>'
    s += g.spray(MAROON, f'<path d="{hat}" fill="FILL"/>', g.lin(150, 0, 436, 0, [(.55, 0), (1, .7)]), seed=6)
    band = _cloud(250, 140, 112, 30, 10, .16)
    s += band.replace("FILL", WHITE) + _shade_radial(g, PINK, band, 220, 128, 130, .4, .7, seed=7)
    pom = _cloud(432, 240, 34, 34, 7, .14)
    s += pom.replace("FILL", WHITE) + _shade_radial(g, LAV, pom, 424, 230, 44, .35, .8, seed=8)
    _place(p, x, y, scale, s, z)
