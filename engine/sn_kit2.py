"""STARRY NIGHT 3.0 KIT v2 (owner, 2026-11-30): "the wordmark can be much bolder and sexier; the
elements need to be much more professionally designed ... design this from zero".

What the v1 kit got wrong (looked at the icon sheet): small cartoon details, emoji proportions, a
wallpaper pattern. What the owner's favourites do instead, and what this kit encodes:
  1. FEW, LARGE, SIMPLE silhouettes, cropped by the frame. No outlines, no fiddly detail.
  2. TWO material languages only: FACETED CRYSTAL (the prism tree the owner liked: hard light/dark
     planes) and AIRBRUSH GLOW (d_pile's soft grainy orbs). Everything is one or the other.
  3. ONE light, top-left. Light facets face it; shadow facets carry a COLOURED rim (blue on gold,
     violet on red), never grey.
  4. DEPTH by focus: near objects big and blurred, mid objects sharp, far ones tiny bokeh.
  5. The wordmark is heavier (emboldened strokes, tighter tracking), extruded in 3D candy-red depth,
     glossed, and lit by a glow, so it reads as an object, not as typing.
"""
import math, random
import starrynight as sn
from starrynight import W, RED, PINK, GREEN, GOLD, WHITE, ICE, _font, LINE1, LINE2, _star_pts

LIGHT = math.radians(-135)          # light from the top-left


def _shade(c, k):
    """Mix colour c toward white (k>0) or a deep tone (k<0)."""
    r, g, b = (int(c[i:i+2], 16) for i in (1, 3, 5))
    t = (255, 255, 255) if k > 0 else (8, 6, 30)
    k = abs(k)
    return "#%02X%02X%02X" % tuple(round(v + (tv - v) * k) for v, tv in zip((r, g, b), t))


def _lit(angle_of_normal):
    """0..1, how much a facet whose outward normal points at `angle` faces the light."""
    return 0.5 + 0.5 * math.cos(angle_of_normal - LIGHT)


# ── FACETED CRYSTAL ────────────────────────────────────────────────────────────────────────────
def facet_star(p, cx, cy, R, color=GOLD, n=5, rot=0, inner=0.42, z=8, blur=0, glow=True):
    """A cut-gem star: every arm is two triangles meeting on the ridge, each lit by the one light."""
    pts, body, rid = [], "", p.id("fs")
    a0 = math.radians(-90 + rot)
    for i in range(2 * n):
        a = a0 + i * math.pi / n; rr = R if i % 2 == 0 else R * inner
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a), a))
    for i in range(0, 2 * n, 2):
        tip, left, right = pts[i], pts[i - 1], pts[(i + 1) % (2 * n)]
        for side, (ox, oy, oa) in ((-1, left), (1, right)):
            normal = tip[2] + side * math.pi / 2.6
            k = _lit(normal) * 1.3 - 0.55
            col = _shade(color, max(-0.75, min(0.75, k)))
            body += f'<polygon points="{cx:.1f},{cy:.1f} {tip[0]:.1f},{tip[1]:.1f} {ox:.1f},{oy:.1f}" fill="{col}"/>'
    gb, hb = p.id("fsg"), p.id("fsh")          # per-star filter ids: a shared id makes the first star's blur win
    glow_html = (f'<circle cx="{cx}" cy="{cy}" r="{R*0.9}" fill="{color}" opacity=".45" filter="url(#{gb})"/>' if glow else "")
    fl = f'style="filter:blur({blur}px)"' if blur else ""
    p.svg(0, 0, W, p.H, f'<defs><filter id="{gb}" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{R*0.3:.0f}"/></filter>'
          f'<filter id="{hb}" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="{R*0.06:.0f}"/></filter></defs>'
          f'<g {fl}>{glow_html}<g filter="url(#grainS)">{body}</g>'
          f'<circle cx="{cx - R*0.18:.0f}" cy="{cy - R*0.2:.0f}" r="{R*0.1:.0f}" fill="#fff" opacity=".85" filter="url(#{hb})"/></g>', z=z, tag="decor")


def facet_flake(p, cx, cy, R, color=ICE, rot=0, z=8, blur=0):
    """A crystal snowflake: six long rhombus arms with side spurs, each split into a lit and a shadow plane."""
    body = ""
    for k in range(6):
        a = math.radians(rot + k * 60 - 90)
        for (L, wd, off) in ((R, R * 0.13, 0), (R * 0.42, R * 0.08, R * 0.5)):
            for sgn in ((0,) if off == 0 else (-1, 1)):
                b = a + sgn * math.radians(55) if off else a
                bx, by = cx + off * math.cos(a), cy + off * math.sin(a)
                tx, ty = bx + L * math.cos(b), by + L * math.sin(b)
                mx, my = bx + L * 0.45 * math.cos(b), by + L * 0.45 * math.sin(b)
                lx, ly = mx + wd * math.cos(b - math.pi / 2), my + wd * math.sin(b - math.pi / 2)
                rx, ry = mx + wd * math.cos(b + math.pi / 2), my + wd * math.sin(b + math.pi / 2)
                for (sx, sy, nrm) in ((lx, ly, b - math.pi / 2), (rx, ry, b + math.pi / 2)):
                    col = _shade(color, max(-0.6, min(0.85, _lit(nrm) * 1.4 - 0.5)))
                    body += f'<polygon points="{bx:.1f},{by:.1f} {sx:.1f},{sy:.1f} {tx:.1f},{ty:.1f}" fill="{col}"/>'
    fl = f'style="filter:blur({blur}px)"' if blur else ""
    p.svg(0, 0, W, p.H, f'<g {fl}><circle cx="{cx}" cy="{cy}" r="{R*0.7}" fill="{color}" opacity=".25" filter="url(#isoft)"/>{body}'
          f'<circle cx="{cx}" cy="{cy}" r="{R*0.1}" fill="#fff"/></g>', z=z, tag="decor")


# ── AIRBRUSH GLOW ──────────────────────────────────────────────────────────────────────────────
RIM = {RED: "#3A1BB8", GOLD: "#D2263A", GREEN: "#1438A8", PINK: "#5B2BD8", ICE: "#2A2AB0", "#C9A6FF": "#2A1A8C"}


def orb(p, x, y, d, color=RED, cap=True, z=7, blur=0, rot=0):
    """A bauble done properly: base sphere, coloured rim light on the shadow side, a soft key light,
    a crisp window reflection, a metal cap with bands. Stippled, not smooth."""
    g, rim, hi, cp = p.id("ob"), p.id("or"), p.id("oh"), p.id("oc")
    r = d / 2 - 6
    rimc = RIM.get(color, "#1A1A60")
    body = (f'<defs><radialGradient id="{g}" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="{_shade(color, .35)}"/>'
            f'<stop offset=".55" stop-color="{color}"/><stop offset="1" stop-color="{_shade(color, -.55)}"/></radialGradient>'
            f'<radialGradient id="{rim}" cx=".38" cy=".34" r=".72"><stop offset=".62" stop-color="{rimc}" stop-opacity="0"/><stop offset="1" stop-color="{rimc}"/></radialGradient>'
            f'<radialGradient id="{hi}" cx=".34" cy=".3" r=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{cp}" x1="0" x2="1"><stop offset="0" stop-color="#6E6E78"/><stop offset=".35" stop-color="#F2F2F5"/>'
            f'<stop offset=".6" stop-color="#9A9AA6"/><stop offset="1" stop-color="#4A4A55"/></linearGradient></defs>'
            f'<g filter="url(#grain)"><circle cx="{d/2}" cy="{d/2}" r="{r}" fill="url(#{g})"/></g>'
            f'<g filter="url(#dots)"><circle cx="{d/2}" cy="{d/2}" r="{r}" fill="url(#{rim})"/><circle cx="{d/2}" cy="{d/2}" r="{r}" fill="url(#{hi})"/></g>'
            f'<path d="M{d*0.27:.0f} {d*0.36:.0f} Q{d*0.3:.0f} {d*0.22:.0f} {d*0.44:.0f} {d*0.2:.0f}" stroke="#fff" stroke-width="{d*0.035:.1f}" '
            f'stroke-linecap="round" fill="none" opacity=".85"/>')
    if cap:
        cw = d * 0.2
        body += (f'<rect x="{d/2-cw/2:.1f}" y="{-cw*0.45:.1f}" width="{cw:.1f}" height="{cw*0.7:.1f}" rx="{cw*0.12:.1f}" fill="url(#{cp})"/>'
                 f'<rect x="{d/2-cw/2:.1f}" y="{cw*0.08:.1f}" width="{cw:.1f}" height="{cw*0.08:.1f}" fill="#3A3A44" opacity=".6"/>'
                 f'<circle cx="{d/2}" cy="{-cw*0.6:.1f}" r="{cw*0.22:.1f}" fill="none" stroke="#C9C9D2" stroke-width="{cw*0.08:.1f}"/>')
    fl = f"filter:blur({blur}px);" if blur else ""
    tr = f"transform:rotate({rot}deg);" if rot else ""
    p.add(f'<svg data-tag="decor" style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:{z};overflow:visible;{fl}{tr}" '
          f'viewBox="0 0 {d} {d}">{body}</svg>')


def hang_orb(p, x, y, d, color, **kw):
    p.svg(x + d / 2 - 1.5, -10, 3, y + 10 - d * 0.2, f'<rect width="3" height="{y + 10}" fill="#C9C9D2" opacity=".7"/>', z=kw.get("z", 7) - 1)
    orb(p, x, y, d, color, **kw)


def bokeh(p, n=30, seed=4, colors=("#FFE6A8", "#BFF5D6", "#FFFFFF", "#FFB3C1"), z=4):
    r = random.Random(seed); out = ""
    for _ in range(n):
        rr = r.uniform(10, 46)
        out += f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, p.H):.0f}" r="{rr:.0f}" fill="{r.choice(colors)}" opacity="{r.uniform(.08, .28):.2f}"/>'
    p.svg(0, 0, W, p.H, f'<defs><filter id="bk"><feGaussianBlur stdDeviation="6"/></filter></defs><g filter="url(#bk)">{out}</g>', z=z, tag="pattern")


# ── THE BOLD WORDMARK ──────────────────────────────────────────────────────────────────────────
def wordmark(p, x, w, y, stripe=RED, depth="#6A0716", z=20, tilt=-3, glow="rgba(255,190,120,.35)", track=0.93):
    """v2 lettering: same recipe as the owner's draft (blackletter + marker + candy + star i),
    made BOLD (same-paint strokes thicken every glyph, tighter tracking), GLOSSY (a white sheen on
    the upper half of each line) and EXTRUDED (stacked hard drop-shadows build a 3D candy-red block)."""
    def adv(ch, f): return _font(f)[1][ch] * track
    l1 = sum(adv(c, f) for c, f, _ in LINE1)
    tsize = 0.56
    l2 = sum(adv(c, f) for c, f, _ in LINE2) + 0.04 + sum(_font("snmk")[1][c] for c in "3.0") * tsize + 0.1
    F = w / max(l1, l2); h = 2.12 * F
    cid, gl = p.id("cc"), p.id("gl")
    defs = (f'<pattern id="{cid}" width="{0.2*F:.1f}" height="{0.2*F:.1f}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="{0.2*F:.1f}" height="{0.2*F:.1f}" fill="#FFF8F0"/><rect width="{0.1*F:.1f}" height="{0.2*F:.1f}" fill="{stripe}"/></pattern>'
            f'<linearGradient id="{gl}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
            f'<stop offset=".45" stop-color="#fff" stop-opacity=".0"/></linearGradient>')
    body, sheen = "", ""

    def line(seq, base_y, x0):
        nonlocal body, sheen
        cx = x0
        for ch, f, fill in seq:
            paint = f"url(#{cid})" if fill == "c" else "#FFFFFF"
            size = F * (1.08 if f == "snmk" else 1.0)
            sw = 0.1 * F if f == "snmk" else 0.035 * F
            filt = ' filter="url(#chalk)"' if f == "snmk" else ""
            t = f'x="{cx:.1f}" y="{base_y:.1f}" font-family="{f}" font-size="{size:.1f}"'
            body += f'<text {t} fill="{paint}" stroke="{paint}" stroke-width="{sw:.1f}" stroke-linejoin="round"{filt}>{ch}</text>'
            sheen += f'<text {t} fill="url(#{gl})" stroke="url(#{gl})" stroke-width="{sw:.1f}" stroke-linejoin="round">{ch}</text>'
            if ch == "ı":
                sx, sy = cx + _font(f)[1][ch] * F * 0.5, base_y - 0.68 * F
                body += (f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{0.09*F:.1f}" fill="#FFE27A" opacity=".35"/>'
                         f'<polygon points="{_star_pts(sx, sy, 0.13*F, 0.055*F)}" fill="{GOLD}" stroke="#FFF2B0" stroke-width="2"/>')
            cx += adv(ch, f) * F
        return cx

    line(LINE1, 0.86 * F, 0)
    end2 = line(LINE2, 1.78 * F, 0.04 * F)
    t = f'x="{end2 + 0.1*F:.1f}" y="{1.66*F:.1f}" font-family="snmk" font-size="{tsize*F:.1f}"'
    body += f'<text {t} fill="url(#{cid})" stroke="url(#{cid})" stroke-width="{0.07*F:.1f}" stroke-linejoin="round" filter="url(#chalk)">3.0</text>'
    # extrusion: a stack of hard shadows down-right, deepening, then a soft glow behind everything
    steps = max(6, int(F / 28))
    ext = " ".join(f"drop-shadow({1.4:.1f}px {1.8:.1f}px 0 {_shade(depth, -0.06 * i)})" for i in range(steps))
    glow_css = f" drop-shadow(0 0 34px {glow})" if glow else ""
    p.add(f'<svg data-tag="lockup" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;z-index:{z};overflow:visible;'
          f'transform:rotate({tilt}deg);filter:{ext}{glow_css}" viewBox="0 0 {w} {h:.0f}"><defs>{defs}</defs>{body}{sheen}</svg>',
          ("lockup", x, y, w, round(h + steps * 1.8)))
    return (x, y, w, round(h + steps * 1.8))
