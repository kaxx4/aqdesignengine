"""AquaTerra, Happy New Year 2027: feed + story (Workflow C).
Mechanism: 20 / 27 stacked full width, the zero is a window onto a real drive photo (two street dogs,
Natural City feeding drive, out/drives_nov2026/_src/904/p2.jpg), the 7 is the only coloured digit,
and the group's resolutions are stuck over the joins as badges.
Run:  PYTHONIOENCODING=utf-8 python scratchpad/aq_newyear_2027.py"""
import asyncio, base64, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
from boot import load
core = load("core"); B = load("build"); lay = load("layout"); sh = load("shapes"); dd = load("doodles")
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

INK, CREAM = core.INK, core.CREAM
PINK, MINT, LEMON, TOMATO, SKY, GRAPE, TEAL = core.ACCENTS
M, OUT = 64, "out/newyear_2027"
F = TTFont("engine/assets/fonts/NeutralFace-Bold.otf"); GS, CM = F.getGlyphSet(), F.getBestCmap()
PHOTO = "data:image/jpeg;base64," + base64.b64encode(open("out/drives_nov2026/_src/904/p2.jpg", "rb").read()).decode()


def digit(ch, x, y, w, h, fill, sw=0, photo=None, shadow=0):
    """One NeutralFace digit drawn as its own outline, fitted to a box."""
    g = GS[CM[ord(ch)]]; bp = BoundsPen(GS); g.draw(bp); x0, y0, x1, y1 = bp.bounds
    sp = SVGPathPen(GS); g.draw(sp); d = sp.getCommands()
    if photo:                                  # outer contour only: the counter becomes window too
        d = max((c + "Z" for c in d.split("Z") if c.strip()), key=len)
        cs = [c + "Z" for c in sp.getCommands().split("Z") if c.strip()]
        def box(c):
            import re
            n = [float(v) for v in re.findall(r"-?\d+\.?\d*", c)]; return max(n) - min(n)
        d = max(cs, key=box)
    sx, sy = w / (x1 - x0), h / (y1 - y0)
    tf = f"translate({-x0 * sx} {y1 * sy}) scale({sx} {-sy})"
    st = f'stroke="{INK}" stroke-width="{sw}" vector-effect="non-scaling-stroke" stroke-linejoin="round"' if sw else ""
    body = f'<path d="{d}" transform="translate({shadow} {shadow}) {tf}" fill="{INK}" {st}/>' if shadow else ""
    if photo:
        px, py, pw, ph = photo
        body += (f'<clipPath id="z{ch}"><path d="{d}" transform="{tf}"/></clipPath>'
                 f'<image href="{PHOTO}" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice" clip-path="url(#z{ch})"/>'
                 f'<path d="{d}" transform="{tf}" fill="none" {st}/>')
    else:
        body += f'<path d="{d}" transform="{tf}" fill="{fill}" {st}/>'
    return (f'<div data-tag="d{x}{y}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:5">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block">{body}</svg></div>')


PATHS = {"burst": lambda: sh.starburst(points=13, R=48, r=38), "scallop": lambda: sh.scallop(lobes=13, r=45),
         "blob": lambda: sh.blob(seed=7, lobes=8, r=46, wobble=.14), "capsule": lambda: sh.capsule(100, 50)}


async def badge(kind, fill, size, lines, rot, box):
    """box = label size in box units; checked against the silhouette, since fit_font is far more cautious than these shapes need."""
    px = box * size / (100 + 2 * sh.HALO)
    mm = await B.measure_text([{"text": t, "font": "d", "size": round(px), "weight": 800} for t in lines])
    room = size * 100 / (100 + 2 * sh.HALO) * (.80 if kind == "capsule" else .74)
    if max(m["w"] for m in mm) > room: print("  ! label does not fit", lines, max(m["w"] for m in mm), room)
    cy = 28 if kind == "capsule" else 54
    y0 = cy - (len(lines) - 1) * box * .56
    inner = "".join(sh.label(t, size=box, y=y0 + i * box * 1.12, fill=core.text_on(fill)) for i, t in enumerate(lines))
    return sh.sticker(PATHS[kind](), fill, size=size, rot=rot, inner=inner, shadow=True, detail="none")


async def build(name, W, H, story):
    top = core.STORY_SAFE[0] + 24 if story else 56
    cw, gap = 462, 28
    hy = top + 74
    m = await B.measure_text([{"text": "HAPPY NEW YEAR", "font": "d", "size": 100, "weight": 900}])
    hfs = int(100 * (W - 2 * M) / m[0]["glyph_w"])
    m = await B.measure_text([{"text": "HAPPY NEW YEAR", "font": "d", "size": hfs, "weight": 900}])
    dy = hy + int(hfs * 1.0) + 22
    dh = 500 if story else 424
    y2 = dy + dh + gap
    ly = y2 + dh + 44
    P, E = [], []
    P.append('<div style="position:absolute;inset:0;background:var(--bg)"></div>')
    P.append(B.logo(story=story)); E.append(("logo",) + B.logo_box(story=story))
    P.append(f'<div data-tag="head" style="position:absolute;left:{M}px;top:{hy}px;font-family:var(--d);font-weight:900;font-size:{hfs}px;'
             f'line-height:1;letter-spacing:0;color:{INK};white-space:nowrap;z-index:6">HAPPY NEW YEAR</div>')
    E.append(("head", M, hy, W - 2 * M, hfs))
    xs = (M, M + cw + gap)
    ph = dh * 1.36
    P += [digit("2", xs[0], dy, cw, dh, INK), digit("0", xs[1], dy, cw, dh, None, sw=9, photo=ZOOM(cw, dh)),
          digit("2", xs[0], y2, cw, dh, INK), digit("7", xs[1], y2, cw - 12, dh - 4, PINK, sw=9, shadow=12)]
    E += [(f"d{x}{y}", x, y, cw, dh) for x in xs for y in (dy, y2)]
    BD = [("burst", TOMATO, 300, ["SHOW", "UP"], -10, xs[0] - 34, dy + dh - 172, 16.5),
          ("capsule", SKY, 400, ["BRING A", "FRIEND"], -6, xs[0] + 196, y2 + dh - 196, 12.5),
          ("scallop", LEMON, 266, ["PET MORE", "DOGS"], 8, W - M - 222, dy + dh - 88, 12.5)]
    for i, (k, c, s, ls, rot, x, y, box) in enumerate(BD):
        P.append(f'<div data-tag="b{i}" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:12">{await badge(k, c, s, ls, rot, box)}</div>')
        E.append((f"b{i}", x, y, s, s))
    fs = 50 if story else 46
    P.append(f'<div data-tag="line" style="position:absolute;left:{M}px;top:{ly}px;font-family:var(--e);font-weight:600;font-size:{fs}px;line-height:1.1;'
             f'letter-spacing:-.02em;color:{INK};white-space:nowrap;z-index:6">resolutions, but make it a '
             f'<span style="font-family:var(--s);font-style:italic;font-weight:400;font-size:1.24em;letter-spacing:-.01em">group project.</span></div>')
    E.append(("line", M, ly, W - 2 * M, int(fs * 1.4)))
    fy = ly + 104 if story else H - 72
    P.append(f'<span data-tag="foot" style="position:absolute;left:{M}px;top:{fy}px;font-family:var(--m);font-weight:700;font-size:22px;color:{INK};z-index:6">@ngo.aquaterra</span>')
    E.append(("foot", M, fy, 260, 30))
    html = B.page(W, H, "var(--bg)", "".join(P), grain=False)
    digs = [f"d{x}{y}" for x in xs for y in (dy, y2)]
    await B.render(html, f"{OUT}/aquaterra-new-year-{name}.png", W, H, elements=E, containers=digs, page_bg="var(--bg)",
                   text_pairs=[("head", INK, "var(--bg)", hfs, True), ("line", INK, "var(--bg)", fs, True)], expect_hero=False,
                   # badges sit ON the digits by design; a capsule's square box reaches the line below, its shape does not
                   collision_ignore=[(d, b) for d in digs for b in ('b0', 'b1', 'b2')] + [('b1', 'line'), ('b1', 'foot')])


def ZOOM(w, h):
    k = 1.62                                   # the dog's face sits at (.57, .50) of the frame
    return (w * .5 - .57 * k * w, h * .5 - .50 * k * w * 4 / 3, w * k, w * k * 4 / 3)


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with B.session():
        await build("feed", *core.SIZES["feed"], False)
        await build("story", *core.SIZES["story"], True)

asyncio.run(main())
