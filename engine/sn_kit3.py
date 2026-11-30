"""STARRY NIGHT 3.0 KIT v3 (owner, 2026-11-30).

1. SPRAY material ("this style of elements", inspo_6_bauble_pile): flat matte colour, shaded ONLY by
   sprayed stipple. The stipple DENSITY follows a gradient (a real stochastic threshold, not a dotted
   overlay at fixed density): dark speckle thickens toward the shadow side and OVERSPRAYS past the
   silhouette; a speckled white highlight sits toward the light; caps are cream, scalloped, with a
   thin gold ring. Light from the top-right, as in the reference.
2. HERO PIXEL TREE ("a sexy beautiful hero element", AI-made reference used as direction only):
   a voxel tree in dark teal with bright pops, glitch scanline streaks, holographic crystal gems,
   a holo star and an orbiting light ring that passes behind AND in front of the tree.
"""
import math, random
from starrynight import W

# palette sampled from the reference (inspo_6), plus the night accents
TOMATO, COBALT, PINE, BLUSH, CREAM2, GROUND6 = "#C8412C", "#2E69B0", "#2F7052", "#F2B7C6", "#F6D3AC", "#AABAD2"
SHADE = {TOMATO: "#5A0E12", COBALT: "#0E1F5A", PINE: "#0B2A22", BLUSH: "#A3485F", CREAM2: "#9A6A3A", "#E8B33A": "#7A3A0A"}


def _mix(c, t, k):
    a = [int(c[i:i+2], 16) for i in (1, 3, 5)]; b = [int(t[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def _spray_filter(p, color, freq=0.42, seed=3):
    """One filter per (colour): dots appear where the SHAPE'S ALPHA beats a noise field, so a gradient's
    alpha becomes stipple density. Output dots are fully opaque `color`."""
    reg = p.__dict__.setdefault("_spr", {})
    key = (color, freq, seed)
    if key in reg: return reg[key]
    fid = f"spr{len(reg)}"; reg[key] = fid
    p.add(f'<svg width="0" height="0" style="position:absolute"><defs><filter id="{fid}" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">'
          f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="1" seed="{seed}" result="t"/>'
          f'<feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  3.2 0 0 0 -1.1" result="n"/>'
          f'<feComposite in="SourceAlpha" in2="n" operator="arithmetic" k2="1" k3="-1" result="d"/>'
          f'<feComponentTransfer in="d" result="m"><feFuncA type="linear" slope="40"/></feComponentTransfer>'
          f'<feFlood flood-color="{color}"/><feComposite in2="m" operator="in"/></filter></defs></svg>')
    return fid


def spray_ball(p, x, y, d, color=TOMATO, cap=True, z=7, rot=0, seed=0, blur=0):
    """The reference bauble: flat base, density-driven shadow stipple with overspray, a lighter
    reflection patch, a speckled specular, a cream scalloped cap and a thin gold ring."""
    r = d / 2; g1, g2, g3 = p.id("sb"), p.id("sh"), p.id("sr")
    shade = SHADE.get(color, _mix(color, "#000000", .62))
    sh_f = _spray_filter(p, shade, seed=3 + seed % 5)
    hi_f = _spray_filter(p, "#FFFFFF", freq=0.5, seed=7 + seed % 5)
    lt_f = _spray_filter(p, _mix(color, "#FFFFFF", .28), freq=0.38, seed=11 + seed % 5)
    # light from the top-right: the gradient's centre sits there, alpha rises toward the far rim
    body = (f'<defs><radialGradient id="{g1}" cx=".74" cy=".22" r="1.08"><stop offset=".42" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="1"/></radialGradient>'
            f'<radialGradient id="{g2}" cx=".66" cy=".3" r=".2"><stop offset="0" stop-color="#000" stop-opacity=".95"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{g3}" cx=".62" cy=".36" r=".42"><stop offset="0" stop-color="#000" stop-opacity=".75"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{r}" cy="{r}" r="{r*0.97:.1f}" fill="{color}"/>'
            f'<g filter="url(#{lt_f})"><circle cx="{r}" cy="{r}" r="{r*0.97:.1f}" fill="url(#{g3})"/></g>'
            f'<g filter="url(#{sh_f})"><circle cx="{r}" cy="{r}" r="{r*1.05:.1f}" fill="url(#{g1})"/></g>'
            f'<g filter="url(#{hi_f})"><circle cx="{r}" cy="{r}" r="{r*0.97:.1f}" fill="url(#{g2})"/></g>')
    if cap:
        # cream crown: a domed top, a scalloped skirt that bites into the ball, a thin gold ring
        cw, ch = d * 0.25, d * 0.12; cx0, cy0 = r - cw / 2, -ch * 0.05
        sc = "".join(f" Q{cx0 + cw - cw*(i+0.5)/6:.1f} {cy0+ch*1.45:.1f} {cx0 + cw - cw*(i+1)/6:.1f} {cy0+ch:.1f}" for i in range(6))
        crown = f"M{cx0:.1f} {cy0+ch*0.35:.1f} Q{cx0:.1f} {cy0-ch*0.25:.1f} {r:.1f} {cy0-ch*0.25:.1f} Q{cx0+cw:.1f} {cy0-ch*0.25:.1f} {cx0+cw:.1f} {cy0+ch*0.35:.1f} V{cy0+ch:.1f}{sc} Z"
        capf = _spray_filter(p, SHADE[CREAM2], freq=0.6, seed=13)
        cg = p.id("cg")
        body += (f'<defs><linearGradient id="{cg}" x1="1" x2="0"><stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient></defs>'
                 f'<circle cx="{r}" cy="{cy0 - ch*1.05:.1f}" r="{ch*1.0:.1f}" fill="none" stroke="#D9B26A" stroke-width="{max(1.8, d*0.009):.1f}"/>'
                 f'<path d="{crown}" fill="{CREAM2}"/>'
                 f'<g filter="url(#{capf})"><path d="{crown}" fill="url(#{cg})"/></g>')
    tr = f"transform:rotate({rot}deg);" if rot else ""
    fl = f"filter:blur({blur}px);" if blur else ""
    p.add(f'<svg data-tag="decor" style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:{z};overflow:visible;{tr}{fl}" '
          f'viewBox="0 0 {d} {d}">{body}</svg>')


def spray_pile(p, box, n=14, colors=(TOMATO, COBALT, PINE, BLUSH), seed=2, dmin=200, dmax=300, z0=6):
    """The reference's composition: a packed, overlapping heap. Back rows first, so lower balls overlap."""
    x0, y0, w, h = box; r = random.Random(seed)
    rows = max(2, round(h / (dmin * 0.82)))
    k = 0
    for j in range(rows):
        cols = max(2, round(w / (dmin * 1.0)))
        off = (j % 2) * w / cols / 2
        for i in range(cols):
            d = r.randint(dmin, dmax)
            cx = x0 + off + (i + 0.5) * w / cols + r.randint(-60, 60) - d / 2
            cy = y0 + j * h / rows + r.randint(-40, 40) - d * 0.1
            spray_ball(p, round(cx), round(cy), d, colors[(i + j * 2 + seed) % len(colors)], z=z0 + j, seed=k, rot=r.randint(-12, 12))
            k += 1


# ── HERO: the pixel tree ─────────────────────────────────────────────────────────────────────────
DARKS = ("#0E2A30", "#123A40", "#0A1A22", "#1B4C52", "#081014", "#16343E")
POPS = ("#FFD21A", "#FF3B30", "#22D3EE", "#FF2FA8", "#FF8A00", "#2B6BFF", "#3BE07A", "#9B5CFF")


def _holo_defs(gid):
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".22" stop-color="#FFB8EC"/>'
            f'<stop offset=".45" stop-color="#9FF3FF"/><stop offset=".66" stop-color="#FFF4A8"/><stop offset=".85" stop-color="#C9B2FF"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>')


def gem(p, cx, cy, s, z=14, rot=0):
    """A holographic crystal drop: a rhombus cut into four facets, iridescent fill, hard white
    facet lines, a sparkle and a soft glow."""
    gid = p.id("hg"); w, h = s * 0.62, s
    T, Bt, L, R = (cx, cy - h * 0.42), (cx, cy + h * 0.58), (cx - w / 2, cy), (cx + w / 2, cy)
    C = (cx - w * 0.06, cy + h * 0.04)
    f = lambda *ps: " ".join(f"{a:.1f},{b:.1f}" for a, b in ps)
    body = (f'<defs>{_holo_defs(gid)}</defs>'
            f'<radialGradient id="{gid}h"><stop offset="0" stop-color="#BFEFFF" stop-opacity=".5"/><stop offset="1" stop-color="#BFEFFF" stop-opacity="0"/></radialGradient>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{w*0.95:.0f}" ry="{h*0.7:.0f}" fill="url(#{gid}h)"/>'
            f'<polygon points="{f(T, R, C)}" fill="url(#{gid})"/><polygon points="{f(T, L, C)}" fill="url(#{gid})" opacity=".8"/>'
            f'<polygon points="{f(L, Bt, C)}" fill="url(#{gid})" opacity=".65"/><polygon points="{f(R, Bt, C)}" fill="url(#{gid})" opacity=".92"/>'
            f'<polyline points="{f(T, C, Bt)}" stroke="#fff" stroke-width="1.6" fill="none" opacity=".9"/>'
            f'<polyline points="{f(L, C, R)}" stroke="#fff" stroke-width="1.2" fill="none" opacity=".7"/>'
            f'<polygon points="{f(T, R, Bt, L)}" fill="none" stroke="#fff" stroke-width="2"/>'
            f'<path d="M{cx + w*0.12:.1f} {cy - h*0.18:.1f} l0 -{s*0.14:.1f} M{cx + w*0.12 - s*0.07:.1f} {cy - h*0.18 - s*0.07:.1f} l{s*0.14:.1f} 0" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>')
    tr = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    p.svg(0, 0, W, p.H, f'<g{tr}>{body}</g>', z=z, tag="decor")


def holo_star(p, cx, cy, R, z=15):
    gid = p.id("hs"); pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36); rr = R if i % 2 == 0 else R * 0.42
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    facets = "".join(f'<polygon points="{cx},{cy} {pts[i][0]:.1f},{pts[i][1]:.1f} {pts[(i+1)%10][0]:.1f},{pts[(i+1)%10][1]:.1f}" fill="url(#{gid})" '
                     f'opacity="{.7 + .3*(i % 2)}"/>' for i in range(10))
    p.svg(0, 0, W, p.H, f'<defs>{_holo_defs(gid)}<radialGradient id="{gid}h"><stop offset="0" stop-color="#fff" stop-opacity=".45"/>'
          f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><circle cx="{cx}" cy="{cy}" r="{R*1.2}" fill="url(#{gid}h)"/>'
          f'{facets}<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="#fff" stroke-width="2.5"/>'
          f'<rect x="{cx - R*0.08:.1f}" y="{cy + R*0.42:.1f}" width="{R*0.16:.1f}" height="{R*0.5:.1f}" fill="#E8E8F2"/>', z=z, tag="decor")


def pixel_tree(p, cx, top, w, h, block=20, seed=5, tiers=4, z=9, gems=14, ring=True):
    """The voxel tree. Overlapping tiers flare outward; blocks are mostly dark teal, with colour pops
    (more on the lit left), glitch runs (a colour held for several blocks), micro 'data' lines, and
    scanline streaks that leave the silhouette. Returns the tree's box."""
    r = random.Random(seed); b = block
    rows = int(h * 0.86 / b); trunk_rows = int(h * 0.14 / b)
    cells, streaks = "", ""
    tier_rows = rows / tiers
    for j in range(rows):
        t = int(j // tier_rows); f = (j - t * tier_rows) / tier_rows
        half = (0.12 + 0.88 * (t + 1) / tiers) * w / 2 * (0.42 + 0.58 * f)
        half += r.choice([-1, 0, 0, 1]) * b
        n = max(1, int(2 * half / b)); x0 = cx - n * b / 2; y = top + j * b
        run_col, run_left = None, 0
        for i in range(n):
            if run_left > 0:
                col = run_col; run_left -= 1
            else:
                lit = 1 - i / max(1, n)
                pop = r.random() < 0.16 + 0.18 * lit
                col = r.choice(POPS) if pop else r.choice(DARKS)
                if pop and r.random() < 0.3:
                    run_col, run_left = col, r.randint(2, 5)
            cells += f'<rect x="{x0 + i*b:.0f}" y="{y:.0f}" width="{b}" height="{b}" fill="{col}"/>'
            if col in DARKS and r.random() < 0.07:
                for k in range(3):
                    cells += f'<rect x="{x0 + i*b + 2:.0f}" y="{y + 3 + k*6:.0f}" width="{b - 4}" height="2" fill="#22D3EE" opacity=".85"/>'
        if r.random() < 0.22:
            side = r.choice([-1, 1]); L = r.randint(60, 280)
            sx = (x0 - L - r.randint(0, 40)) if side < 0 else (x0 + n * b + r.randint(0, 40))
            streaks += f'<rect x="{sx:.0f}" y="{y + r.randint(2, b-6):.0f}" width="{L}" height="{r.choice([3, 4, 6])}" fill="{r.choice(("#22D3EE", "#FF2FA8", "#FFFFFF", "#9B5CFF"))}" opacity="{r.uniform(.5, .95):.2f}"/>'
    for j in range(trunk_rows):
        y = top + (rows + j) * b
        for i in range(-2, 2):
            cells += f'<rect x="{cx + i*b:.0f}" y="{y:.0f}" width="{b}" height="{b}" fill="{r.choice(("#2A1A5A", "#3A1E6E", "#1A1440", "#4A2A8A"))}"/>'
    shadow = f'<ellipse cx="{cx}" cy="{top + h}" rx="{w*0.45:.0f}" ry="{b*1.2:.0f}" fill="#000" opacity=".45" filter="url(#isoft)"/>'
    p.svg(0, 0, W, p.H, f'{shadow}<g filter="url(#isoft)" opacity=".35">{cells}</g>{cells}{streaks}', z=z, tag="tree")
    p.els.append(("tree", round(cx - w / 2), top, w, h))
    holo_star(p, cx, top - b * 1.4, b * 2.6, z=z + 3)
    for k in range(gems):
        yy = top + r.uniform(0.12, 0.9) * h * 0.86
        frac = (yy - top) / (h * 0.86)
        xx = cx + r.uniform(-1, 1) * w * 0.42 * (0.25 + 0.75 * frac)
        gem(p, round(xx), round(yy), r.randint(36, 70), z=z + 2, rot=r.randint(-12, 12))
    if ring:
        for (yy, rx, ry, rot) in ((top + h * 0.34, w * 0.36, h * 0.05, -7), (top + h * 0.62, w * 0.56, h * 0.06, 5)):
            for half, zz in (("back", z - 1), ("front", z + 4)):
                sweep = "M{:.0f} {:.0f} A{:.0f} {:.0f} 0 0 {} {:.0f} {:.0f}".format(cx - rx, yy, rx, ry, 1 if half == "back" else 0, cx + rx, yy)
                p.svg(0, 0, W, p.H, f'<g transform="rotate({rot} {cx} {yy})">'
                      f'<path d="{sweep}" stroke="#FF2FA8" stroke-width="9" fill="none" opacity=".5" filter="url(#isoft)"/>'
                      f'<path d="{sweep}" stroke="#7FF0FF" stroke-width="5" fill="none" opacity=".8"/>'
                      f'<path d="{sweep}" stroke="#FFFFFF" stroke-width="2.4" fill="none"/></g>', z=zz, tag="decor")
    return (round(cx - w / 2), top, w, h)



def _pts(cx, cy, R, rr):
    return " ".join(f"{cx + (R if i % 2 == 0 else rr) * math.cos(math.radians(-90 + i*36)):.1f},"
                    f"{cy + (R if i % 2 == 0 else rr) * math.sin(math.radians(-90 + i*36)):.1f}" for i in range(10))


def snow_globe(p, cx, cy, R, z=14, seed=3):
    """A glass globe: night-blue water, a snowy mound, layered pines with snow caps and a tiny gold star,
    suspended snow; glass shown by a rim light, a curved window reflection and a hot spot; a red base
    with a gold band, shaded with the spray material."""
    r = random.Random(seed); g, cl, bg_ = p.id("gw"), p.id("gc"), p.id("gb")
    sh = _spray_filter(p, "#3A0610", seed=17); bs = _spray_filter(p, "#FFFFFF", freq=0.5, seed=19)
    pines = ""
    for (px, ph, col) in ((-0.42, 0.55, "#1D4A3A"), (0.38, 0.62, "#1D4A3A"), (-0.12, 0.78, "#2F7052"), (0.16, 0.66, "#2F7052")):
        bx, base_y, hh = cx + px * R, cy + R * 0.42, ph * R
        for t in range(3):
            ty = base_y - hh + t * hh * 0.28; tw = hh * (0.26 + t * 0.12)
            pines += f'<polygon points="{bx:.0f},{ty:.0f} {bx + tw:.0f},{ty + hh*0.36:.0f} {bx - tw:.0f},{ty + hh*0.36:.0f}" fill="{col}"/>'
            pines += f'<polygon points="{bx:.0f},{ty:.0f} {bx + tw*0.42:.0f},{ty + hh*0.15:.0f} {bx - tw*0.42:.0f},{ty + hh*0.15:.0f}" fill="#F4F7FF"/>'
    snow = "".join(f'<circle cx="{cx + r.uniform(-.85, .85)*R:.0f}" cy="{cy + r.uniform(-.85, .5)*R:.0f}" r="{r.uniform(1.2, 3.6):.1f}" '
                   f'fill="#fff" opacity="{r.uniform(.55, 1):.2f}"/>' for _ in range(70))
    sx, sy = cx - 0.12 * R, cy + R * 0.42 - 0.78 * R - R * 0.07
    star = f'<polygon points="{_pts(sx, sy, R*0.07, R*0.03)}" fill="#FFD21A"/>'
    bw, bh = R * 1.25, R * 0.42; by = cy + R * 0.82
    base = f"M{cx - bw/2:.0f} {by:.0f} H{cx + bw/2:.0f} L{cx + bw*0.42:.0f} {by + bh:.0f} H{cx - bw*0.42:.0f} Z"
    body = (f'<defs><radialGradient id="{g}" cx=".45" cy=".35" r=".75"><stop offset="0" stop-color="#2E5FA8"/><stop offset=".6" stop-color="#16306A"/>'
            f'<stop offset="1" stop-color="#0A1638"/></radialGradient><clipPath id="{cl}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>'
            f'<linearGradient id="{bg_}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient></defs>'
            f'<ellipse cx="{cx}" cy="{by + bh}" rx="{bw*0.62:.0f}" ry="{R*0.08:.0f}" fill="#000" opacity=".5" filter="url(#isoft)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R*1.08:.0f}" fill="#9FD8FF" opacity=".18" filter="url(#isoft)"/>'
            f'<g clip-path="url(#{cl})"><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#{g})"/>{snow}'
            f'<ellipse cx="{cx}" cy="{cy + R*0.62:.0f}" rx="{R*1.05:.0f}" ry="{R*0.34:.0f}" fill="#EAF2FF"/>{pines}{star}'
            f'<ellipse cx="{cx}" cy="{cy + R*0.6:.0f}" rx="{R*0.9:.0f}" ry="{R*0.1:.0f}" fill="#fff" opacity=".7"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#DFF3FF" stroke-width="{max(2, R*0.025):.1f}" opacity=".75"/>'
            f'<path d="M{cx - R*0.78:.0f} {cy - R*0.05:.0f} A{R*0.8:.0f} {R*0.8:.0f} 0 0 1 {cx - R*0.1:.0f} {cy - R*0.78:.0f}" stroke="#fff" '
            f'stroke-width="{R*0.07:.1f}" stroke-linecap="round" fill="none" opacity=".55"/>'
            f'<circle cx="{cx - R*0.42:.0f}" cy="{cy - R*0.5:.0f}" r="{R*0.06:.1f}" fill="#fff"/>'
            f'<path d="M{cx + R*0.62:.0f} {cy + R*0.32:.0f} A{R*0.72:.0f} {R*0.72:.0f} 0 0 1 {cx + R*0.2:.0f} {cy + R*0.68:.0f}" stroke="#fff" '
            f'stroke-width="{R*0.03:.1f}" stroke-linecap="round" fill="none" opacity=".35"/>'
            f'<path d="{base}" fill="#C8412C"/><g filter="url(#{sh})"><path d="{base}" fill="url(#{bg_})"/></g>'
            f'<rect x="{cx - bw/2:.0f}" y="{by + bh*0.12:.0f}" width="{bw:.0f}" height="{bh*0.16:.0f}" fill="#E8B33A"/>')
    p.svg(0, 0, W, p.H, body, z=z, tag="decor")
    p.els.append(("globe", round(cx - R), round(cy - R), round(2 * R), round(2 * R + bh + R * 0.2)))
