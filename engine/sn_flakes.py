"""STARRY NIGHT 3.0: crystal snowflakes as reusable assets, and a SEAMLESS repeat pattern (owner,
2026-11-30: "let's build a repeatable bg pattern first, till then render the snow flakes as a png").

Snowflakes: six designs, each a 6-fold crystal whose every arm and spur is cut into a lit plane and a
shadow plane (light from the top-left), so they belong to the faceted-crystal language of the prism
tree. Pure SVG strings, no poster object needed, so the same flake can be a PNG asset, an element on a
poster, or a mark inside the pattern tile.

Pattern tile: a square that repeats in both directions with no seam. Every mark near an edge is drawn
again one tile-width away on the other side (and diagonally at corners), so the copies complete each
other across the join. The ground is flat (a gradient cannot tile); depth and spotlights belong to the
poster's own BASE layer on top of the tiled pattern.
"""
import math, random

LIGHT = math.radians(-135)
ICE, ICE_DEEP, SNOW = "#BFE6FF", "#3C6BF0", "#FFFFFF"


def _mix(c, t, k):
    a = [int(c[i:i+2], 16) for i in (1, 3, 5)]; b = [int(t[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def _plane(color, normal):
    lit = 0.5 + 0.5 * math.cos(normal - LIGHT)          # 0 (away) .. 1 (facing the light)
    return _mix(color, "#FFFFFF", (lit - 0.5) * 1.4) if lit > 0.5 else _mix(color, "#0A1240", (0.5 - lit) * 1.1)


# each design: list of (start along arm 0..1, length as fraction of R, angle off the arm in degrees, half-width as fraction of R)
# the first entry is always the main arm (start 0, angle 0)
DESIGNS = {
    1: [(0, 1.0, 0, .10), (.45, .34, 50, .06), (.70, .22, 48, .05)],                       # classic fern
    2: [(0, 1.0, 0, .12), (.35, .26, 60, .07), (.58, .30, 60, .07), (.80, .16, 60, .05)],  # three-step ladder
    3: [(0, 0.9, 0, .16), (.55, .40, 35, .08)],                                            # bold spear with long wings
    4: [(0, 1.0, 0, .07), (.30, .18, 70, .05), (.50, .24, 55, .05), (.72, .20, 40, .04), (.88, .10, 30, .03)],  # fine frond
    5: [(0, 0.78, 0, .20)],                                                                # simple star-crystal (six fat blades)
    6: [(0, 1.0, 0, .09), (.62, .30, 90, .06)],                                            # cross-bar flake
}


def flake_svg(cx, cy, R, design=1, color=ICE, rot=0, hub=True, glow=True):
    """SVG markup (no wrapper) for one faceted crystal snowflake centred at (cx, cy), radius R."""
    out = ""
    if glow:
        out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R*0.62:.1f}" fill="{color}" opacity=".22" filter="url(#flakeglow)"/>'
    for k in range(6):
        a = math.radians(rot + k * 60 - 90)
        for (s, L, ang, hw) in DESIGNS[design]:
            for sgn in ((0,) if ang == 0 else (-1, 1)):
                b = a + sgn * math.radians(ang)
                bx, by = cx + s * R * math.cos(a), cy + s * R * math.sin(a)
                tx, ty = bx + L * R * math.cos(b), by + L * R * math.sin(b)
                mx, my = bx + L * R * .42 * math.cos(b), by + L * R * .42 * math.sin(b)
                w = hw * R
                lx, ly = mx + w * math.cos(b - math.pi / 2), my + w * math.sin(b - math.pi / 2)
                rx, ry = mx + w * math.cos(b + math.pi / 2), my + w * math.sin(b + math.pi / 2)
                out += f'<polygon points="{bx:.1f},{by:.1f} {lx:.1f},{ly:.1f} {tx:.1f},{ty:.1f}" fill="{_plane(color, b - math.pi/2)}"/>'
                out += f'<polygon points="{bx:.1f},{by:.1f} {rx:.1f},{ry:.1f} {tx:.1f},{ty:.1f}" fill="{_plane(color, b + math.pi/2)}"/>'
    if hub:
        hx = " ".join(f"{cx + R*.16*math.cos(math.radians(rot + 30 + 60*i)):.1f},{cy + R*.16*math.sin(math.radians(rot + 30 + 60*i)):.1f}" for i in range(6))
        out += f'<polygon points="{hx}" fill="{_mix(color, "#FFFFFF", .55)}"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R*.06:.1f}" fill="#fff"/>'
    return out


FLAKE_DEFS = '<filter id="flakeglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>'


def _star(cx, cy, R, r, n=4):
    return " ".join(f"{cx + (R if i % 2 == 0 else r)*math.cos(math.radians(-90 + i*180/n)):.1f},"
                    f"{cy + (R if i % 2 == 0 else r)*math.sin(math.radians(-90 + i*180/n)):.1f}" for i in range(2 * n))


def pattern_svg(tile=600, seed=11, ground="#0B2618", density=1.0, transparent=False):
    """One seamless tile. Marks: crystal flakes (3 sizes), 4-point sparkles, gold dots, snow specks.
    Placed on a jittered grid (even coverage, no clumps), then wrapped across every edge."""
    r = random.Random(seed); T = tile
    marks = []                                    # (kind, x, y, size, extra)
    g = 4                                         # 4x4 cells -> 16 feature marks per tile
    for i in range(g):
        for j in range(g):
            x = (i + r.uniform(.15, .85)) * T / g; y = (j + r.uniform(.15, .85)) * T / g
            roll = r.random()
            if roll < .34:   marks.append(("flake", x, y, r.choice([34, 46, 58]), (r.choice([1, 2, 4, 6]), r.uniform(0, 60))))
            elif roll < .62: marks.append(("spark", x, y, r.choice([14, 20, 26]), None))
            elif roll < .80: marks.append(("gold", x, y, r.choice([4, 5, 7]), None))
            else:            marks.append(("tiny", x, y, r.choice([16, 22]), (r.choice([3, 5]), r.uniform(0, 60))))
    for _ in range(int(90 * density)):           # free snow specks fill the gaps
        marks.append(("speck", r.uniform(0, T), r.uniform(0, T), r.uniform(.8, 2.4), r.uniform(.35, .9)))

    def draw(kind, x, y, s, e):
        if kind == "flake":
            return flake_svg(x, y, s, design=e[0], rot=e[1], glow=False)
        if kind == "tiny":
            return flake_svg(x, y, s, design=e[0], rot=e[1], color="#E8F6FF", hub=False, glow=False)
        if kind == "spark":
            return f'<polygon points="{_star(x, y, s, s*.18)}" fill="#FFFFFF"/>'
        if kind == "gold":
            return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" fill="#FFC21A"/>'
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.1f}" fill="#fff" opacity="{e:.2f}"/>'

    body = ""
    for kind, x, y, s, e in marks:
        reach = s * 1.1 + 2
        xs = [x] + ([x + T] if x - reach < 0 else []) + ([x - T] if x + reach > T else [])
        ys = [y] + ([y + T] if y - reach < 0 else []) + ([y - T] if y + reach > T else [])
        for xx in xs:
            for yy in ys:
                body += draw(kind, xx, yy, s, e)
    bg = "" if transparent else f'<rect width="{T}" height="{T}" fill="{ground}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{T}" height="{T}" viewBox="0 0 {T} {T}">'
            f'<defs>{FLAKE_DEFS}</defs>{bg}{body}</svg>')
