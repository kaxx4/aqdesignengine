"""STARRY NIGHT 3.0: the candy SNOW GLOBE (owner reference, 2026-11-30: "a snowglobe element exactly like
these in our color"). Traced from the reference on its own 400 x 500 frame:

  GLASS   a sphere (centre 205,195, r 178) whose inside shows the room behind it: red on the left, deep
          green on the right, snow at a window. Rim light, a bright arc top-left, a window glare top-right.
  INSIDE  a big tiered tree (star, red baubles, snow dots), two small trees, two snow-roofed houses seen
          three-quarter (one cream, one red, lit windows, chimneys), a gift, a snow mound, falling snow.
  BASE    three stacked red cylinders (collar, flared skirt, foot), glossy streaks on the lit left,
          sprayed maroon shade on the right.

Material = the house SPRAY language (sn_kit3): flat matte colour, shaded only by stipple whose density
follows a gradient. Colours are the candy palette (sn_candy), not the reference's teal: teal snow became
cream-white with a pink shade, teal roofs became snow.
Draw with snow_globe(p, x, y, scale). The frame's top-left lands at (x, y)."""
import math, random
from starrynight import W
from sn_kit3 import _spray_filter, _mix
from sn_candy import CANDY_RED, CANDY_PINK, CANDY_GREEN, CANDY_WHITE

MAROON, GREEN_DEEP, GREEN_LIT, GOLD, CREAM, LIT = "#6A0F1E", "#0E4430", "#2F9C60", "#FFC21A", "#F6E6CC", "#FFD98A"
CX, CY, R = 205, 195, 178


class _G:
    """Small builder so every gradient + spray pass gets unique ids."""
    def __init__(self, p, scale):
        self.p, self.s, self.k = p, scale, 0

    def gid(self):
        self.k += 1; return self.p.id("gl")

    def lin(self, x1, y1, x2, y2, stops):
        g = self.gid(); st = "".join(f'<stop offset="{o}" stop-color="#000" stop-opacity="{a}"/>' for o, a in stops)
        return g, f'<linearGradient id="{g}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" gradientUnits="userSpaceOnUse">{st}</linearGradient>'

    def rad(self, cx, cy, r, stops):
        g = self.gid(); st = "".join(f'<stop offset="{o}" stop-color="#000" stop-opacity="{a}"/>' for o, a in stops)
        return g, f'<radialGradient id="{g}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">{st}</radialGradient>'

    def spray(self, color, shape, grad, seed=0):
        """`shape` is SVG with the literal FILL where the gradient goes. Stipple size stays ~1 screen px
        whatever the scale, because the noise frequency is in frame units."""
        gid, gdef = grad
        f = _spray_filter(self.p, color, freq=round(0.5 * self.s, 3), seed=70 + seed)
        return f'<defs>{gdef}</defs><g filter="url(#{f})">{shape.replace("FILL", f"url(#{gid})")}</g>'


def _poly(*pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def _star(cx, cy, r, inner=.45, n=5):
    return _poly(*[(cx + (r if i % 2 == 0 else r * inner) * math.cos(math.radians(-90 + i * 180 / n)),
                    cy + (r if i % 2 == 0 else r * inner) * math.sin(math.radians(-90 + i * 180 / n))) for i in range(2 * n)])


def _tree(g, cx, top, tiers, seed=0, baubles=True):
    """Tiered fir: each tier a triangle with a scalloped hem; the left half is lit, a spray of deep green
    under each hem sets it off the tier below."""
    out = ""
    for i, (t, b, hw) in enumerate(tiers):
        hem = [(cx + hw - k * hw / 3, b + (5 if k % 2 else 0)) for k in range(7)]
        out += f'<polygon points="{_poly((cx, top + t), *hem)}" fill="{CANDY_GREEN}"/>'
        out += f'<polygon points="{_poly((cx, top + t), (cx, b + 3), *hem[3:])}" fill="{GREEN_LIT}"/>'
        out += g.spray(GREEN_DEEP, f'<polygon points="{_poly((cx, top + t), *hem)}" fill="FILL"/>',
                       g.lin(0, top + t, 0, b + 5, [(0, 0), (.55, 0), (1, .85)]), seed=i + seed)
    if baubles:
        r = random.Random(seed)
        for (t, b, hw) in tiers:
            for _ in range(3):
                y = r.uniform(top + t + (b - top - t) * .45, b - 4); span = hw * (y - top - t) / (b - top - t) * .8
                x = cx + r.uniform(-span, span)
                out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.choice([3.6, 4.4, 5.2])}" fill="{CANDY_RED}"/>'
            for _ in range(2):
                y = r.uniform(top + t + 8, b - 3); span = hw * (y - top - t) / (b - top - t) * .8
                out += f'<circle cx="{cx + r.uniform(-span, span):.1f}" cy="{y:.1f}" r="2.4" fill="{CANDY_WHITE}"/>'
    return out


def _house(g, front, side, wall, side_wall, roof_plane, chimney, windows, door, seed=0):
    """A three-quarter house: gable front, receding side wall, a snow-covered roof plane, a chimney."""
    cx, cy, cw, ch = chimney
    out = f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="{CANDY_RED}"/><rect x="{cx - 2}" y="{cy - 4}" width="{cw + 4}" height="6" fill="{CANDY_WHITE}"/>'
    out += f'<polygon points="{_poly(*side)}" fill="{side_wall}"/><polygon points="{_poly(*front)}" fill="{wall}"/>'
    out += g.spray(MAROON if wall == CANDY_RED else "#C9A98A", f'<polygon points="{_poly(*side)}" fill="FILL"/>',
                   g.lin(0, min(y for _, y in side), 0, max(y for _, y in side), [(0, .7), (1, .15)]), seed=seed)
    out += f'<polygon points="{_poly(*roof_plane)}" fill="{CANDY_WHITE}"/>'
    out += g.spray("#E7B9C9", f'<polygon points="{_poly(*roof_plane)}" fill="FILL"/>',
                   g.lin(roof_plane[0][0], 0, roof_plane[2][0], 0, [(0, 0), (.6, .2), (1, .7)]), seed=seed + 1)
    ft = [p for p in front if p[1] == min(q[1] for q in front)][0]                        # gable peak
    eaves = sorted(front, key=lambda p: p[1])[1:3]
    for e in eaves:
        out += f'<line x1="{ft[0]}" y1="{ft[1]}" x2="{e[0]}" y2="{e[1]}" stroke="{CANDY_WHITE}" stroke-width="6" stroke-linecap="round"/>'
    for (x, y, w, h) in windows:
        out += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{LIT}"/>'
                f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" stroke="{MAROON}" stroke-width="1.4"/>'
                f'<line x1="{x}" y1="{y + h / 2}" x2="{x + w}" y2="{y + h / 2}" stroke="{MAROON}" stroke-width="1.4"/>')
    if door:
        x, y, w, h = door; out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w / 2}" fill="{CANDY_GREEN}"/>'
    return out


def _cyl(cx, ytop, rxt, ry, h, rxb):
    """The front (side) face of a tapered cylinder, and its top ellipse."""
    yb = ytop + h
    side = (f"M{cx - rxt} {ytop} L{cx - rxb} {yb} A{rxb} {ry} 0 0 0 {cx + rxb} {yb} "
            f"L{cx + rxt} {ytop} A{rxt} {ry} 0 0 1 {cx - rxt} {ytop} Z")
    return side, (cx, ytop, rxt, ry)


def snow_globe(p, x=0, y=0, scale=1.0, z=10, seed=3):
    g = _G(p, scale); r = random.Random(seed); clip = p.id("glc")
    s = f'<defs><clipPath id="{clip}"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath></defs>'

    # ── INSIDE THE GLASS (clipped to the sphere) ─────────────────────────────────────────────────
    room = f'<rect x="0" y="0" width="400" height="400" fill="{CANDY_RED}"/>'
    room += g.spray(MAROON, '<rect x="0" y="0" width="400" height="400" fill="FILL"/>', g.rad(40, 30, 260, [(0, .55), (.6, 0)]), seed=1)
    room += g.spray(CANDY_PINK, '<rect x="0" y="0" width="400" height="400" fill="FILL"/>', g.rad(120, 260, 160, [(0, .5), (1, 0)]), seed=2)
    room += f'<polygon points="{_poly((262, 0), (400, 0), (400, 400), (244, 400))}" fill="{GREEN_DEEP}"/>'
    room += f'<polygon points="{_poly((300, 0), (338, 0), (326, 400), (286, 400))}" fill="{CANDY_GREEN}"/>'
    room += g.spray(CANDY_WHITE, f'<polygon points="{_poly((338, 0), (400, 0), (400, 400), (326, 400))}" fill="FILL"/>',
                    g.lin(400, 0, 330, 160, [(0, .75), (1, 0)]), seed=3)                 # snow on the window
    trees = _tree(g, 112, 150, [(22, 192, 16), (42, 214, 24), (66, 238, 30)], seed=5, baubles=False)
    trees += _tree(g, 300, 160, [(22, 204, 15), (44, 228, 22), (68, 252, 28)], seed=7, baubles=False)
    trees += f'<rect x="186" y="228" width="12" height="30" fill="#6B3A22"/>'
    trees += _tree(g, 192, 72, [(14, 128, 34), (40, 166, 52), (72, 204, 68), (106, 244, 84)], seed=9)
    trees += f'<polygon points="{_star(192, 80, 15)}" fill="{GOLD}"/><polygon points="{_star(192, 80, 6)}" fill="#FFF1B8"/>'
    back_snow = "M20 286 C90 246 170 246 240 254 C300 260 350 250 395 270 L395 400 L20 400 Z"
    snow = f'<path d="{back_snow}" fill="#F7E3EA"/>'
    snow += g.spray("#E9AFC3", f'<path d="{back_snow}" fill="FILL"/>', g.lin(0, 250, 0, 300, [(0, .1), (1, .55)]), seed=4)
    houses = _house(g, front=[(137, 252), (159, 216), (181, 252), (181, 300), (137, 300)],
                    side=[(80, 252), (137, 252), (137, 300), (80, 300)], wall=CREAM, side_wall="#E9D2B0",
                    roof_plane=[(159, 216), (101, 216), (74, 254), (139, 254)], chimney=(112, 196, 11, 24),
                    windows=[(146, 262, 14, 14), (164, 262, 12, 14), (90, 264, 14, 13), (112, 264, 14, 13)],
                    door=(160, 280, 12, 20), seed=11)
    houses += _house(g, front=[(232, 262), (253, 228), (274, 262), (274, 312), (232, 312)],
                     side=[(274, 262), (330, 262), (330, 312), (274, 312)], wall=CANDY_RED, side_wall="#C21A2E",
                     roof_plane=[(253, 228), (308, 228), (334, 264), (272, 264)], chimney=(292, 208, 11, 24),
                     windows=[(239, 272, 13, 14), (283, 274, 14, 13), (306, 274, 14, 13)], door=(256, 290, 12, 22), seed=13)
    front_snow = "M20 318 C80 294 140 302 196 302 C252 302 300 318 395 306 L395 400 L20 400 Z"
    fsnow = f'<path d="{front_snow}" fill="{CANDY_WHITE}"/>'
    fsnow += g.spray("#EDB3C6", f'<path d="{front_snow}" fill="FILL"/>', g.lin(0, 300, 0, 372, [(0, 0), (.5, .2), (1, .75)]), seed=6)
    gift = (f'<rect x="191" y="285" width="26" height="20" fill="{CANDY_RED}"/><rect x="188" y="280" width="32" height="8" fill="#F0384C"/>'
            f'<rect x="201" y="280" width="6" height="25" fill="{GOLD}"/><rect x="188" y="282" width="32" height="4" fill="{GOLD}"/>'
            f'<ellipse cx="200" cy="277" rx="6" ry="4" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
            f'<ellipse cx="209" cy="277" rx="6" ry="4" fill="none" stroke="{GOLD}" stroke-width="2.4"/>')
    flakes = ""
    for _ in range(46):
        a, d = r.uniform(0, 2 * math.pi), R * math.sqrt(r.uniform(0, 1)) * .95
        fx, fy = CX + d * math.cos(a), CY + d * math.sin(a)
        if fy > 300: continue
        flakes += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{r.choice([2, 2.6, 3.4, 4.6, 6])}" fill="#fff" opacity="{r.uniform(.75, 1):.2f}"/>'
    s += f'<g clip-path="url(#{clip})">{room}{snow}{trees}{houses}{fsnow}{gift}{flakes}</g>'

    # ── THE GLASS ───────────────────────────────────────────────────────────────────────────────
    rim = p.id("glr")
    s += (f'<defs><radialGradient id="{rim}" cx="{CX}" cy="{CY}" r="{R}" gradientUnits="userSpaceOnUse">'
          f'<stop offset=".72" stop-color="#E6FBFF" stop-opacity="0"/><stop offset=".93" stop-color="#E6FBFF" stop-opacity=".28"/>'
          f'<stop offset="1" stop-color="#FFFFFF" stop-opacity=".6"/></radialGradient></defs>'
          f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#{rim})"/>'
          f'<circle cx="{CX}" cy="{CY}" r="{R - 1.5}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="3"/>')
    def arc(a0, a1, rr, w, op):
        x0, y0 = CX + rr * math.cos(math.radians(a0)), CY + rr * math.sin(math.radians(a0))
        x1, y1 = CX + rr * math.cos(math.radians(a1)), CY + rr * math.sin(math.radians(a1))
        return (f'<path d="M{x0:.1f} {y0:.1f} A{rr} {rr} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="#fff" '
                f'stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round"/>')
    s += arc(196, 246, R - 16, 9, .9) + arc(252, 262, R - 16, 9, .9) + arc(150, 186, R - 12, 4, .55) + arc(30, 70, R - 14, 5, .45)
    s += (f'<path d="M292 42 Q338 58 362 98 L340 150 Q312 112 276 96 Z" fill="#fff" opacity=".32"/>'
          f'<path d="M262 104 Q300 118 330 160 L318 196 Q290 152 252 138 Z" fill="#fff" opacity=".18"/>')

    # ── THE BASE (drawn after the glass so its collar covers the sphere's bottom) ───────────────
    # proportions from the reference: base is ~30% of the height, a low collar the glass sits INTO
    for (ytop, rxt, ry, h, rxb, top_fill, sd) in ((410, 158, 26, 24, 158, "#B8162B", 21),     # foot
                                                  (344, 116, 20, 62, 150, "#A3132A", 23),     # skirt
                                                  (322, 106, 17, 22, 110, None, 25)):         # collar (top hidden by the glass)
        side, (ex, ey, erx, ery) = _cyl(205, ytop, rxt, ry, h, rxb)
        if top_fill: s += f'<ellipse cx="{ex}" cy="{ey}" rx="{erx}" ry="{ery}" fill="{top_fill}"/>' + g.spray(MAROON, f'<ellipse cx="{ex}" cy="{ey}" rx="{erx}" ry="{ery}" fill="FILL"/>',
                     g.rad(ex + 20, ey - 6, erx * .9, [(0, .85), (.6, .3), (1, 0)]), seed=sd) if top_fill else ""
        s += f'<path d="{side}" fill="{CANDY_RED}"/>'
        s += g.spray(MAROON, f'<path d="{side}" fill="FILL"/>', g.lin(205 - rxb, 0, 205 + rxb, 0, [(0, .15), (.35, 0), (.6, .25), (1, .95)]), seed=sd + 1)
        s += g.spray(MAROON, f'<path d="{side}" fill="FILL"/>', g.lin(0, ytop, 0, ytop + h + ry, [(0, 0), (.6, 0), (1, .6)]), seed=sd + 2)
        s += g.spray(CANDY_PINK, f'<path d="{side}" fill="FILL"/>', g.lin(205 - rxb, 0, 205, 0, [(0, 0), (.25, .7), (.5, 0)]), seed=sd + 3)
        # glossy streak on the lit left
        lx0, lx1 = 205 - rxt * .72, 205 - rxb * .72
        s += (f'<path d="M{lx0:.1f} {ytop + ry * .75:.1f} L{lx1:.1f} {ytop + h + ry * .55:.1f}" stroke="#fff" stroke-opacity=".85" '
              f'stroke-width="{3.2 if h > 40 else 2.6}" stroke-linecap="round"/>')
        s += (f'<path d="M{205 - rxb * .9:.1f} {ytop + h + ry * .3:.1f} A{rxb} {ry} 0 0 0 {205 - rxb * .35:.1f} {ytop + h + ry * .92:.1f}" '
              f'fill="none" stroke="#FF8FA2" stroke-opacity=".9" stroke-width="2"/>')
    p.svg(0, 0, W, p.H, f'<g transform="translate({x} {y}) scale({scale})">{s}</g>', z=z, tag="decor")
