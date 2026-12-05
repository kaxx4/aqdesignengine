"""STARRY NIGHT 3.0: candy elements (owner reference, 2026-11-30: peppermint swirls with a star in the
middle, striped candy canes, ticket stubs, fuzzy sprayed fairy lights on a thin wire, on near-black).
Same SPRAY material as sn_kit3 (flat colour, stipple whose density follows a gradient).
Every function draws onto a starrynight.Poster at absolute coordinates."""
import math, random
from starrynight import W
from sn_kit3 import _spray_filter, _mix, _pts

CANDY_RED, CANDY_PINK, CANDY_GREEN, CANDY_WHITE, CANDY_LIME = "#E8253A", "#F49AB8", "#1E7A4A", "#FFF8F2", "#9BD34A"


def peppermint(p, cx, cy, R, colors=(CANDY_RED, CANDY_GREEN), star=CANDY_GREEN, z=8, rot=0, seed=0):
    """A peppermint swirl: curved pinwheel wedges in alternating colours with white gaps, a white
    centre with a star, sprayed shade on the far side and a sprayed white highlight."""
    n = 14; body = ""; twist = math.radians(38)
    for k in range(n):
        a0 = math.radians(rot) + k * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n * 0.62
        def pt(a, rr): return (cx + rr * math.cos(a), cy + rr * math.sin(a))
        i0, i1 = pt(a0 + twist * 0.1, R * 0.3), pt(a1 + twist * 0.1, R * 0.3)
        o0, o1 = pt(a0 + twist, R * 0.98), pt(a1 + twist, R * 0.98)
        c0, c1 = pt(a0 + twist * 0.45, R * 0.7), pt(a1 + twist * 0.45, R * 0.7)
        col = colors[k % len(colors)]
        body += (f'<path d="M{i0[0]:.1f} {i0[1]:.1f} Q{c0[0]:.1f} {c0[1]:.1f} {o0[0]:.1f} {o0[1]:.1f} '
                 f'A{R*0.98:.1f} {R*0.98:.1f} 0 0 1 {o1[0]:.1f} {o1[1]:.1f} Q{c1[0]:.1f} {c1[1]:.1f} {i1[0]:.1f} {i1[1]:.1f} Z" fill="{col}"/>')
    sh = _spray_filter(p, "#3A0A1E", seed=21 + seed % 4); hi = _spray_filter(p, "#FFFFFF", freq=0.5, seed=23 + seed % 4)
    g1, g2 = p.id("pm"), p.id("ph")
    svg = (f'<defs><radialGradient id="{g1}" cx="{cx - R*0.4:.0f}" cy="{cy - R*0.4:.0f}" r="{R*2.1:.0f}" gradientUnits="userSpaceOnUse">'
           f'<stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>'
           f'<radialGradient id="{g2}" cx="{cx - R*0.35:.0f}" cy="{cy - R*0.38:.0f}" r="{R*0.45:.0f}" gradientUnits="userSpaceOnUse">'
           f'<stop offset="0" stop-color="#000" stop-opacity=".8"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
           f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{CANDY_WHITE}"/>{body}'
           f'<circle cx="{cx}" cy="{cy}" r="{R*0.32:.1f}" fill="{CANDY_WHITE}"/>'
           f'<polygon points="{_pts(cx, cy + R*0.02, R*0.22, R*0.09)}" fill="{star}"/>'
           f'<g filter="url(#{sh})"><circle cx="{cx}" cy="{cy}" r="{R*1.03:.1f}" fill="url(#{g1})"/></g>'
           f'<g filter="url(#{hi})"><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#{g2})"/></g>')
    p.svg(0, 0, W, p.H, svg, z=z, tag="decor")


def cane(p, x, y, s, a=CANDY_RED, b=CANDY_PINK, z=8, rot=0, seed=0):
    """Candy cane: a fat white tube with two interleaved stripe colours, sprayed shade on the right."""
    w = s * 0.5; sw = w * 0.34
    path = f"M{x + w*0.25:.1f} {y + s - sw/2:.1f} L{x + w*0.25:.1f} {y + s*0.32:.1f} C{x + w*0.25:.1f} {y + s*0.02:.1f} {x + w*0.85:.1f} {y + s*0.02:.1f} {x + w*0.85:.1f} {y + s*0.3:.1f}"
    d = sw * 0.42
    sh = _spray_filter(p, "#5A0A1A", seed=27 + seed % 4); g = p.id("cn")
    svg = (f'<defs><linearGradient id="{g}" x1="{x:.0f}" y1="0" x2="{x + w:.0f}" y2="0" gradientUnits="userSpaceOnUse">'
           f'<stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></linearGradient></defs>'
           f'<g transform="rotate({rot} {x + w/2:.0f} {y + s/2:.0f})">'
           f'<path d="{path}" stroke="{CANDY_WHITE}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round"/>'
           f'<path d="{path}" stroke="{a}" stroke-width="{sw:.1f}" fill="none" stroke-dasharray="{d:.1f} {d*2:.1f}"/>'
           f'<path d="{path}" stroke="{b}" stroke-width="{sw:.1f}" fill="none" stroke-dasharray="{d*0.5:.1f} {d*2.5:.1f}" stroke-dashoffset="{-d*1.6:.1f}"/>'
           f'<g filter="url(#{sh})"><path d="{path}" stroke="url(#{g})" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round"/></g></g>')
    p.svg(0, 0, W, p.H, svg, z=z, tag="decor")


def ticket(p, x, y, w, h, color=CANDY_PINK, z=8, rot=0, seed=0, text="ADMIT ONE"):
    """A ticket stub: notched both ends, a perforation line, sprayed shade, optional small type."""
    n = h * 0.16; px = x + w * 0.72
    path = (f"M{x:.1f} {y:.1f} H{x + w:.1f} V{y + h/2 - n:.1f} A{n:.1f} {n:.1f} 0 0 0 {x + w:.1f} {y + h/2 + n:.1f} V{y + h:.1f} "
            f"H{x:.1f} V{y + h/2 + n:.1f} A{n:.1f} {n:.1f} 0 0 0 {x:.1f} {y + h/2 - n:.1f} Z")
    sh = _spray_filter(p, _mix(color, "#000000", .55), seed=31 + seed % 4); g = p.id("tk")
    txt = (f'<text x="{x + w*0.36:.1f}" y="{y + h*0.58:.1f}" text-anchor="middle" style="font-family:var(--d);font-weight:900;letter-spacing:.08em" '
           f'font-size="{h*0.17:.1f}" fill="{_mix(color, "#000000", .6)}">{text}</text>') if text else ""
    svg = (f'<defs><linearGradient id="{g}" x1="0" y1="{y:.0f}" x2="0" y2="{y + h:.0f}" gradientUnits="userSpaceOnUse">'
           f'<stop offset=".4" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></linearGradient></defs>'
           f'<g transform="rotate({rot} {x + w/2:.0f} {y + h/2:.0f})"><path d="{path}" fill="{color}"/>'
           f'<g filter="url(#{sh})"><path d="{path}" fill="url(#{g})"/></g>'
           f'<path d="M{px:.1f} {y + 6:.1f} V{y + h - 6:.1f}" stroke="#1A0A10" stroke-width="3" stroke-dasharray="7 7" opacity=".55"/>{txt}</g>')
    p.svg(0, 0, W, p.H, svg, z=z, tag="decor")


def fuzzy(p, cx, cy, r, color=CANDY_RED, z=9, seed=0):
    """A fairy light seen out of focus: a small solid core and a SPRAYED halo whose stipple thins out."""
    f = _spray_filter(p, color, freq=0.5, seed=41 + seed % 6); g = p.id("fz")
    svg = (f'<defs><radialGradient id="{g}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">'
           f'<stop offset="0" stop-color="#000" stop-opacity="1"/><stop offset=".45" stop-color="#000" stop-opacity=".9"/>'
           f'<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
           f'<g filter="url(#{f})"><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{g})"/></g>'
           f'<circle cx="{cx}" cy="{cy}" r="{r*0.26:.1f}" fill="{_mix(color, "#FFFFFF", .35)}"/>')
    p.svg(0, 0, W, p.H, svg, z=z, tag="decor")


def strand(p, pts, colors=(CANDY_RED, CANDY_LIME, CANDY_PINK, CANDY_WHITE, CANDY_GREEN), r=34, z=9, seed=0):
    """A thin dark wire through `pts` (smooth), with fuzzy lights hung along it."""
    d = f"M{pts[0][0]} {pts[0][1]}" + "".join(f" Q{a[0]} {a[1]} {b[0]} {b[1]}" for a, b in zip(pts[1::2], pts[2::2]))
    p.svg(0, 0, W, p.H, f'<path d="{d}" stroke="#5A1A2A" stroke-width="2.4" fill="none"/>', z=z - 1, tag="decor")
    for i, (x, y) in enumerate(pts):
        fuzzy(p, x, y, r * (0.8 + 0.4 * ((i * 37) % 10) / 10), colors[i % len(colors)], z=z, seed=seed + i)


# ── the gift ribbon (owner reference, 2026-11-30: "generate a ribbon asset exactly like this, just the
# ribbon"). Traced from the reference on its own 1000 x 970 frame: two crossing straps, a two-loop bow,
# a round knot, two tails. Colour: a pink strap that a sprayed RED and a sprayed MAROON darken where the
# bow shades it, exactly the reference's three-tone airbrush.
RIB_PINK, RIB_RED, RIB_MAROON = "#F2B4C8", "#E3233A", "#5A0E1A"


def _band(p, d, width, base, layers, grad, cap="butt"):
    """One ribbon band: a base stroke, then sprayed layers. `layers` = [(colour, [(offset, alpha)...])],
    the alpha stops run along `grad` = (x1, y1, x2, y2), so the spray thickens where alpha is high."""
    out = f'<path d="{d}" stroke="{base}" stroke-width="{width}" fill="none" stroke-linecap="{cap}" stroke-linejoin="round"/>'
    for i, (col, stops) in enumerate(layers):
        g = p.id("rb"); f = _spray_filter(p, col, freq=0.45, seed=51 + i)
        st = "".join(f'<stop offset="{o}" stop-color="#000" stop-opacity="{a}"/>' for o, a in stops)
        out += (f'<defs><linearGradient id="{g}" x1="{grad[0]}" y1="{grad[1]}" x2="{grad[2]}" y2="{grad[3]}" gradientUnits="userSpaceOnUse">{st}</linearGradient></defs>'
                f'<g filter="url(#{f})"><path d="{d}" stroke="url(#{g})" stroke-width="{width}" fill="none" stroke-linecap="{cap}" stroke-linejoin="round"/></g>')
    return out


def gift_ribbon(p, x=0, y=0, scale=1.0, z=8, straps=True):
    """The ribbon, drawn in the reference's 1000x970 frame, placed at (x, y) and scaled."""
    R, Rd, M, P = RIB_RED, RIB_RED, RIB_MAROON, RIB_PINK
    s = ""
    if straps:
        # horizontal strap: maroon at the far left, pink, then darkening into the bow's shadow
        s += _band(p, "M-20 178 L1020 392", 62, P, [(R, [(0, .9), (.12, .6), (.22, 0), (.38, 0), (.55, .95), (1, .7)]),
                                                   (M, [(0, .95), (.1, .4), (.2, 0), (.5, 0), (.62, .9), (.7, .4), (1, .2)])], (-20, 178, 1020, 392))
        # vertical strap: pink at the top, red then maroon under the bow, pink again below
        s += _band(p, "M792 -20 L632 990", 92, P, [(R, [(0, 0), (.14, .2), (.26, .95), (.5, .95), (.66, .6), (.76, 0), (1, 0)]),
                                                  (M, [(0, 0), (.2, 0), (.3, .9), (.42, .7), (.52, 0), (1, 0)])], (792, -20, 632, 990))
    # left loop (behind the knot), right loop, then the tails, then the knot on top
    s += _band(p, "M716 318 C640 190 520 150 470 200 C420 250 470 320 560 350 C620 370 680 360 716 345", 58, R,
               [(P, [(0, 0), (.35, .9), (.55, .8), (.75, 0), (1, 0)]), (M, [(0, .7), (.18, 0), (.8, 0), (.95, .6), (1, .8)])], (716, 318, 470, 220))
    s += _band(p, "M748 340 C830 300 960 300 985 380 C1005 460 930 540 860 520 C800 500 770 430 752 370", 58, R,
               [(P, [(0, 0), (.4, 0), (.6, .95), (.85, .6), (1, 0)]), (M, [(0, .6), (.15, 0), (.85, 0), (1, .7)])], (748, 340, 985, 520))
    s += _band(p, "M700 352 C620 380 480 360 330 318", 52, P,
               [(R, [(0, .95), (.45, .6), (.7, 0), (1, 0)]), (M, [(0, .8), (.2, 0), (1, 0)])], (700, 352, 330, 318))
    s += '<polygon points="306,292 342,296 330,318 344,342 308,346 318,318" fill="#F2B4C8"/>'
    s += _band(p, "M722 378 C705 470 640 560 690 712", 54, R,
               [(P, [(0, 0), (.5, 0), (.75, .9), (1, .95)]), (M, [(0, .85), (.25, .3), (.4, 0), (1, 0)])], (722, 378, 690, 712))
    s += '<polygon points="660,700 718,722 710,742 682,728" fill="#F2B4C8"/>'
    g = p.id("kn"); kf = _spray_filter(p, RIB_MAROON, freq=0.5, seed=59); kh = _spray_filter(p, RIB_PINK, freq=0.5, seed=61)
    s += (f'<defs><radialGradient id="{g}" cx="760" cy="315" r="70" gradientUnits="userSpaceOnUse"><stop offset=".25" stop-color="#000" stop-opacity=".9"/>'
          f'<stop offset=".7" stop-color="#000" stop-opacity="0"/></radialGradient>'
          f'<radialGradient id="{g}b" cx="700" cy="380" r="80" gradientUnits="userSpaceOnUse"><stop offset=".2" stop-color="#000" stop-opacity=".9"/>'
          f'<stop offset=".8" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
          f'<circle cx="730" cy="342" r="50" fill="{RIB_RED}"/><g filter="url(#{kh})"><circle cx="730" cy="342" r="50" fill="url(#{g})"/></g>'
          f'<g filter="url(#{kf})"><circle cx="730" cy="342" r="52" fill="url(#{g}b)"/></g>')
    p.svg(0, 0, W, p.H, f'<g transform="translate({x} {y}) scale({scale})">{s}</g>', z=z, tag="decor")
