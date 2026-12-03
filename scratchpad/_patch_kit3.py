"""One-off patch for engine/sn_kit3.py (kept as a file: bash heredocs with quotes fail in this shell)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = os.path.join(ROOT, "engine", "sn_kit3.py")
s = open(f, encoding="utf-8").read()
R = [
    ('def _spray_filter(p, color, freq=1.25, seed=3):', 'def _spray_filter(p, color, freq=0.42, seed=3):'),
    ('<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="t"/>',
     '<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="1" seed="{seed}" result="t"/>'),
    ('hi_f = _spray_filter(p, "#FFFFFF", freq=1.5,', 'hi_f = _spray_filter(p, "#FFFFFF", freq=0.5,'),
    ('lt_f = _spray_filter(p, _mix(color, "#FFFFFF", .28), freq=1.1,', 'lt_f = _spray_filter(p, _mix(color, "#FFFFFF", .28), freq=0.38,'),
    ('capf = _spray_filter(p, SHADE[CREAM2], freq=1.6, seed=13)', 'capf = _spray_filter(p, SHADE[CREAM2], freq=0.6, seed=13)'),
    ('<radialGradient id="{g1}" cx=".66" cy=".3" r=".95"><stop offset=".38"', '<radialGradient id="{g1}" cx=".74" cy=".22" r="1.08"><stop offset=".42"'),
    ('sc = "".join(f" Q{cx0 + cw*(i+0.5)/5:.1f} {cy0+ch*1.35:.1f} {cx0 + cw*(i+1)/5:.1f} {cy0+ch:.1f}" for i in range(5))',
     'sc = "".join(f" Q{cx0 + cw - cw*(i+0.5)/5:.1f} {cy0+ch*1.35:.1f} {cx0 + cw - cw*(i+1)/5:.1f} {cy0+ch:.1f}" for i in range(5))'),
    ("V{cy0+ch:.1f}{sc} V{cy0:.1f}Z\" fill=\"{CREAM2}\"/>'", "V{cy0+ch:.1f}{sc} Z\" fill=\"{CREAM2}\"/>'"),
    ("rows = max(2, round(h / (dmin * 0.75)))", "rows = max(2, round(h / (dmin * 0.82)))"),
    ("cols = max(2, round(w / (dmin * 0.85)))", "cols = max(2, round(w / (dmin * 1.0)))"),
    ("cx = x0 + off + i * w / cols + r.randint(-20, 20) - d / 2", "cx = x0 + off + (i + 0.5) * w / cols + r.randint(-60, 60) - d / 2"),
    ("cy = y0 + j * h / rows + r.randint(-16, 16) - d * 0.15", "cy = y0 + j * h / rows + r.randint(-40, 40) - d * 0.1"),
    ("((top + h * 0.38, w * 0.62, h * 0.06, -7), (top + h * 0.66, w * 0.72, h * 0.07, 5))",
     "((top + h * 0.34, w * 0.36, h * 0.05, -7), (top + h * 0.62, w * 0.56, h * 0.06, 5))"),
]
for a, b in R:
    assert a in s, a[:60]
    s = s.replace(a, b)

s += r'''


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
'''
open(f, "w", encoding="utf-8").write(s)

t = os.path.join(ROOT, "scratchpad", "sn3_kit3_test.py")
s = open(t, encoding="utf-8").read()
s = s.replace("k3.spray_pile(p, (90, 40, 900, 1200), seed=3, dmin=240, dmax=300)", "k3.spray_pile(p, (40, 60, 1000, 1220), seed=3, dmin=300, dmax=360)")
s = s.replace("k3.pixel_tree(p, 540, 690, 760, 600, block=20, seed=7, gems=13)", "k3.pixel_tree(p, 470, 660, 820, 680, block=22, seed=7, gems=14)")
s = s.replace("    k3.spray_ball(p, 840, 1150, 230, k3.COBALT, z=20, seed=2, rot=10)", "    k3.snow_globe(p, 900, 1120, 135, z=22, seed=4)")
open(t, "w", encoding="utf-8").write(s)
print("patched")
