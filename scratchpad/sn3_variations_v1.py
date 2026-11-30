"""STARRY NIGHT 3.0 (2026): six announcement-poster variations, feed 1080x1350.

Brief (owner, 2026-11-30): "build 5-6 variations out of your understanding trying to imitate the
posters ... use your learnings [from Disco Diwali]". Identity: brain/STARRY_NIGHT.md.
Wordmark: engine/assets/starry_night/wordmark_v0_alpha.png (the owner's lettering, black keyed out;
never rebuilt from a font). Inspos: training_samples/starry_night/inspo_1..5_*.jpg.

  v1 crystal  <- inspo 1: one faceted prism tree rising from the bottom edge, asterisk star on top
  v2 lights   <- inspo 2: grainy baubles and bulbs tangled in a grey wire, a black clearing for the title
  v3 pile     <- inspo 3: overlapping grainy pile, white chalk loops, snowflakes, labels in four corners
  v4 bento    <- inspo 4: a grid of tiles, one icon each, the wordmark owns the big black tile
  v5 hohoho   <- inspo 5: giant tilted type on deep green, the wordmark on a black sticker card
  v6 candy    <- the wordmark itself: candy-cane stripes bleed in from the top and fade to black

Disco Diwali learnings applied: ink ground only; ONE hero (the wordmark, owner lettering, never a
font); title and type never touch; announcement copy carries NO unconfirmed fact (date, venue, DJ,
price are all TBA); "BROUGHT TO YOU BY NGO.AQUATERRA" on every creative; JPEG samples, not 2x PNGs.
Adaptations (sec 2 ladder): the inspos' Santa, snowman and skater figures are not built (no real
asset); inspo 1's green-dominant tree takes the wordmark's red; corner labels are AQ copy.
Run: PYTHONIOENCODING=utf-8 python scratchpad/sn3_variations.py [v1 v2 ...]"""
import asyncio, base64, io, math, os, random, sys, importlib.util
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ENGINE = os.path.join(ROOT, "engine"); sys.path.insert(0, ENGINE)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
B = load("build")
W, H = 1080, 1350
OUT = os.path.join(ROOT, "out", "starry_night", "v_announce")
SAMPLES = os.path.join(ROOT, "sample_outputs", "starry_night")

NIGHT, BLACK, WHITE = "#0B0B12", "#050505", "#FFFFFF"
RED, PINK, GREEN, DEEP, GOLD, CREAM, WIRE = "#E8253A", "#FF7EB0", "#12A85A", "#0E3B2C", "#FFC21A", "#F6EEDC", "#8E8E93"

_WM = None
def wordmark_uri():
    global _WM
    if _WM is None:
        im = Image.open(os.path.join(ENGINE, "assets", "starry_night", "wordmark_v0_alpha.png")); im.thumbnail((1400, 1400))
        b = io.BytesIO(); im.save(b, "PNG"); _WM = "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
    return _WM
WM_RATIO = 1411 / 1674


class Poster:
    def __init__(self, seed):
        self.parts, self.els, self.rnd, self.uid = [], [], random.Random(seed), 0
    def add(self, html, el=None):
        self.parts.append(html)
        if el: self.els.append(el)
    def id(self, p="g"):
        self.uid += 1; return f"{p}{self.uid}"
    def wordmark(self, x, y, w, z=20, label="wordmark"):
        h = round(w * WM_RATIO)
        self.add(f'<img data-tag="{label}" src="{wordmark_uri()}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}">',
                 (label, x, y, w, h))
        return h
    def text(self, label, s, x, y, w, size, color=WHITE, font="d", weight=900, align="left", ls=0.04, z=22, extra="", h=None):
        h = h or round(size * 1.15)
        self.add(f'<div data-tag="{label}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-family:var(--{font});font-weight:{weight};'
                 f'font-size:{size}px;line-height:1.15;letter-spacing:{ls}em;color:{color};text-align:{align};white-space:nowrap;z-index:{z};{extra}">{s}</div>',
                 (label, x, y, w, h))
    def svg(self, x, y, w, h, body, z=6, vb=None, tag="decor", rot=0):
        vb = vb or f"0 0 {w} {h}"
        tr = f"transform:rotate({rot}deg);" if rot else ""
        self.add(f'<svg data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};overflow:visible;{tr}" viewBox="{vb}">{body}</svg>')
    def html(self, bg):
        return B.page(W, H, bg, DEFS + "".join(self.parts), grain=False)


# shared filters: grain = the stippled-gradient look of inspos 2-4 (noise displaces the gradient's
# own pixels, so every colour boundary dissolves into speckle); chalk = a rough hand line.
DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        '<filter id="grain" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="22" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<filter id="grainS" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="5" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<filter id="chalk" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="8" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<filter id="dots" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.7" numOctaves="1" seed="2" result="n"/>'
        '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  16 0 0 0 -7.6" result="m"/>'
        '<feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'
        '<filter id="soft"><feGaussianBlur stdDeviation="18"/></filter>'
        '</defs></svg>')


# ── grainy objects (all drawn in their own svg; size = bounding square) ──────────────────────
def radial(p, gid, stops, fx=0.35, fy=0.3):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<radialGradient id="{gid}" cx="0.5" cy="0.5" r="0.62" fx="{fx}" fy="{fy}">{s}</radialGradient>'

def stipple(p, shape, rim, fx=0.35, fy=0.3, hi=WHITE):
    """The inspos' airbrush: a stippled RIM in a second colour and a stippled HIGHLIGHT, both drawn as
    dot fields (noise-thresholded) whose density follows a radial gradient. `shape` has FILL in it."""
    a, b = p.id("r"), p.id("h")
    return (f'<defs><radialGradient id="{a}" cx=".5" cy=".5" r=".62" fx="{fx}" fy="{fy}"><stop offset=".45" stop-color="{rim}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{rim}" stop-opacity="1"/></radialGradient>'
            f'<radialGradient id="{b}" cx="{fx}" cy="{fy}" r=".38"><stop offset="0" stop-color="{hi}" stop-opacity="1"/><stop offset="1" stop-color="{hi}" stop-opacity="0"/></radialGradient></defs>'
            f'<g filter="url(#dots)">{shape.replace("FILL", f"url(#{a})")}{shape.replace("FILL", f"url(#{b})")}</g>')

RIMS = {RED: "#3A1BB8", "#9C0F22": "#2A0FA0", GOLD: RED, "#E08A00": "#B0101F", GREEN: "#0E2A88", PINK: "#7A2BD8",
        "#0B6B3A": "#062F7A", "#7A4BD8": "#1E1E8C", "#2A62C9": "#0A1660", "#3C5BD0": "#0A1660", "#B34BD8": "#2A1A8C",
        "#0E2470": "#05082A", "#B0101F": "#3A0A60", "#8E6BFF": "#2A1A8C", "#E9C8B0": "#C86A8A", "#0B2A1F": "#020A08", "#C9B8FF": "#6A4BD8"}
def rim_of(c): return RIMS.get(c, "#1A1A60")

def bauble(p, x, y, d, c1, c2, c3=WHITE, z=6, cap=True, rot=0):
    g = p.id()
    body = (f'<defs>{radial(p, g, [(0, c3), (0.35, c1), (1, c2)])}</defs>'
            f'<g filter="url(#grain)"><circle cx="{d/2}" cy="{d/2}" r="{d/2-8}" fill="url(#{g})"/></g>'
            + stipple(p, f'<circle cx="{d/2}" cy="{d/2}" r="{d/2-8}" fill="FILL"/>', rim_of(c2)))
    if cap:
        cw = d * 0.18
        body += f'<rect x="{d/2-cw/2}" y="{-cw*0.55}" width="{cw}" height="{cw*0.75}" rx="{cw*0.15}" fill="#BDBDC2" filter="url(#grainS)"/>'
    p.svg(x, y, d, d, body, z=z, rot=rot)

def bulb(p, x, y, s, c1, c2, rot=0, z=7):
    g = p.id()
    w, h = s * 0.5, s
    path = f"M{w/2} 0 C{w*0.95} {h*0.35} {w} {h*0.75} {w/2} {h} C0 {h*0.75} {w*0.05} {h*0.35} {w/2} 0Z"
    body = (f'<defs>{radial(p, g, [(0, WHITE), (0.3, c1), (1, c2)], 0.4, 0.75)}</defs>'
            f'<g filter="url(#grainS)"><path d="{path}" fill="url(#{g})"/></g>'
            + stipple(p, f'<path d="{path}" fill="FILL"/>', rim_of(c2), 0.4, 0.7) +
            f'<rect x="{w*0.3}" y="{h-2}" width="{w*0.4}" height="{w*0.32}" rx="3" fill="#BDBDC2"/>')
    p.svg(x, y, w, h + w * 0.3, body, z=z, rot=rot)

def star_pts(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n); rr = R if i % 2 == 0 else r
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return " ".join(pts)

def gstar(p, x, y, d, c1, c2, n=5, z=7, rot=0, inner=0.45):
    g = p.id()
    body = (f'<defs>{radial(p, g, [(0, WHITE), (0.3, c1), (1, c2)], 0.5, 0.5)}</defs>'
            f'<g filter="url(#grain)"><polygon points="{star_pts(d/2, d/2, d/2-6, d/2*inner, n)}" fill="url(#{g})"/></g>'
            + stipple(p, f'<polygon points="{star_pts(d/2, d/2, d/2-6, d/2*inner, n)}" fill="FILL"/>', rim_of(c2), 0.5, 0.5))
    p.svg(x, y, d, d, body, z=z, rot=rot)

def gift(p, x, y, w, h, c1, c2, z=7, rot=0, string=WHITE):
    g = p.id()
    body = (f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<g filter="url(#grain)"><rect x="6" y="6" width="{w-12}" height="{h-12}" rx="{min(w,h)*0.08}" fill="url(#{g})"/></g>'
            + stipple(p, f'<rect x="6" y="6" width="{w-12}" height="{h-12}" rx="{min(w,h)*0.08}" fill="FILL"/>', rim_of(c2), 0.75, 0.75) +
            f'<g filter="url(#chalk)" stroke="{string}" stroke-width="3" fill="none" stroke-linecap="round">'
            f'<path d="M{w*0.42} 10 L{w*0.46} {h-10}"/><path d="M10 {h*0.52} L{w-10} {h*0.44}"/>'
            f'<path d="M{w*0.44} {h*0.48} c-30 -40 -60 -10 -30 8 z"/><path d="M{w*0.44} {h*0.48} c30 -40 60 -10 30 8 z"/></g>')
    p.svg(x, y, w, h, body, z=z, rot=rot)

def candy(p, x, y, s, z=7, rot=0, a=RED, b=WHITE):
    w = s * 0.55
    path = f"M{w*0.22} {s-12} L{w*0.22} {s*0.3} C{w*0.22} {s*0.02} {w*0.8} {s*0.02} {w*0.8} {s*0.3}"
    body = (f'<g filter="url(#grainS)"><path d="{path}" stroke="{b}" stroke-width="{w*0.3}" fill="none" stroke-linecap="round"/>'
            f'<path d="{path}" stroke="{a}" stroke-width="{w*0.3}" fill="none" stroke-dasharray="{w*0.16} {w*0.16}"/></g>')
    p.svg(x, y, w, s, body, z=z, rot=rot)

def sparkle(p, x, y, s, c=WHITE, z=8, fill=True):
    d = f"M{s/2} 0 C{s*0.55} {s*0.42} {s*0.58} {s*0.45} {s} {s/2} C{s*0.58} {s*0.55} {s*0.55} {s*0.58} {s/2} {s} C{s*0.45} {s*0.58} {s*0.42} {s*0.55} 0 {s/2} C{s*0.42} {s*0.45} {s*0.45} {s*0.42} {s/2} 0Z"
    st = f'fill="{c}"' if fill else f'fill="none" stroke="{c}" stroke-width="2.5"'
    p.svg(x, y, s, s, f'<path d="{d}" {st} filter="url(#chalk)"/>', z=z)

def snowflake(p, x, y, s, c=WHITE, z=8):
    r = s / 2; segs = []
    for k in range(6):
        a = math.radians(k * 60); ex, ey = r + r*0.95*math.cos(a), r + r*0.95*math.sin(a)
        segs.append(f"M{r} {r} L{ex:.1f} {ey:.1f}")
        for t in (0.45, 0.7):
            bx, by = r + r*t*math.cos(a), r + r*t*math.sin(a)
            for side in (-1, 1):
                b2 = a + side * math.radians(40); L = r * 0.25
                segs.append(f"M{bx:.1f} {by:.1f} L{bx + L*math.cos(b2):.1f} {by + L*math.sin(b2):.1f}")
    p.svg(x, y, s, s, f'<path d="{" ".join(segs)}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" fill="none" filter="url(#chalk)"/>', z=z)

def speckle(p, n, color=WHITE, z=3, rmax=2.4, op=0.85, box=(0, 0, W, H)):
    x0, y0, x1, y1 = box; r = p.rnd
    dots = "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(0.6, rmax):.1f}" opacity="{r.uniform(0.35, 1):.2f}"/>' for _ in range(n))
    p.svg(0, 0, W, H, f'<g fill="{color}" opacity="{op}">{dots}</g>', z=z, tag="speckle")

def chalk_loop(p, cx, cy, rx, ry, rot, z=9, w=4):
    p.svg(0, 0, W, H, f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="none" stroke="{WHITE}" stroke-width="{w}" filter="url(#chalk)"/>', z=z, tag="loop")

def credit(p, y, color=WHITE, x=0, w=W, align="center", size=20):
    p.text("credit", "BROUGHT TO YOU BY NGO.AQUATERRA", x, y, w, size, color, align=align, ls=0.08)


# ── v1 crystal ───────────────────────────────────────────────────────────────────────────────
def v1():
    p = Poster(1)
    p.add('<div data-tag="ground" style="position:absolute;inset:0;background:radial-gradient(120% 80% at 85% 20%,#3a3a40 0%,#141416 45%,#050505 100%);z-index:0"></div>')
    speckle(p, 260, op=0.35, rmax=1.4)
    wmh = p.wordmark(56, 72, 540)
    p.text("kicker", "THE THIRD EDITION", 640, 150, 384, 26, align="right")
    p.text("date", "&lt; DATE TBA &gt;", 640, 196, 384, 54, align="right", ls=0.02)
    p.text("cta", "TICKET SALES OPEN SOON", 640, 276, 384, 22, align="right", font="d", weight=400)
    p.text("side", "all for charity", 1000, 520, 300, 26, font="e", weight=400, ls=0.06, extra="transform:rotate(90deg);transform-origin:0 0;", h=30)
    # faceted prism tree: rows of trapezoids split into facets, each a soft 3-stop gradient
    apex, base_y, base_w = (540, 690), H + 40, 1360
    rows, body, defs = 5, "", ""
    cols = [GREEN, RED, WHITE, GOLD, "#0B7A3E", PINK]
    for i in range(rows):
        t0, t1 = i / rows, (i + 1) / rows
        y0, y1 = apex[1] + (base_y - apex[1]) * t0, apex[1] + (base_y - apex[1]) * t1
        w0, w1 = base_w * t0, base_w * t1
        n = 1 + i * 2
        for k in range(n):
            a0, a1 = k / n, (k + 1) / n
            xs = [540 - w0/2 + w0*a0, 540 - w0/2 + w0*a1, 540 - w1/2 + w1*a1, 540 - w1/2 + w1*a0]
            gid = p.id("f")
            c = [p.rnd.choice(cols) for _ in range(3)]
            defs += (f'<linearGradient id="{gid}" x1="{p.rnd.random():.2f}" y1="0" x2="{p.rnd.random():.2f}" y2="1">'
                     f'<stop offset="0" stop-color="{c[0]}"/><stop offset="0.5" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></linearGradient>')
            body += f'<polygon points="{xs[0]:.0f},{y0:.0f} {xs[1]:.0f},{y0:.0f} {xs[2]:.0f},{y1:.0f} {xs[3]:.0f},{y1:.0f}" fill="url(#{gid})"/>'
            mx0, my0 = (xs[0]+xs[1]+xs[2]+xs[3])/4, (y0+y1)/2
            for (ax, ay), (bx2, by2), op in [((xs[0], y0), (xs[3], y1), .28), ((xs[1], y0), (xs[2], y1), .0), ((xs[3], y1), (xs[2], y1), .0), ((xs[0], y0), (xs[1], y0), .35)]:
                shade = "#000" if op == .28 else WHITE
                if op: body += f'<polygon points="{ax:.0f},{ay:.0f} {bx2:.0f},{by2:.0f} {mx0:.0f},{my0:.0f}" fill="{shade}" opacity="{op}"/>'
            # bevel: a lighter inner facet makes each cell read as cut glass
            mx, my = (xs[0]+xs[1]+xs[2]+xs[3])/4, (y0+y1)/2
            body += (f'<polygon points="{(xs[0]+mx)/2:.0f},{(y0+my)/2:.0f} {(xs[1]+mx)/2:.0f},{(y0+my)/2:.0f} {(xs[2]+mx)/2:.0f},{(y1+my)/2:.0f} {(xs[3]+mx)/2:.0f},{(y1+my)/2:.0f}" '
                     f'fill="{WHITE}" opacity="0.18"/>')
    p.svg(0, 0, W, H, f'<defs>{defs}<filter id="prism"><feGaussianBlur stdDeviation="5"/></filter></defs>'
          f'<g filter="url(#prism)">{body}</g><g opacity="0.7">{body}</g>', z=5, tag="tree")
    p.els.append(("tree", 0, 690, W, H - 690))
    # asterisk star: six lozenge petals
    cx, cy, R = 540, 590, 74
    pet = ""
    for k in range(6):
        gid = p.id("s")
        pet += (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="{WHITE}"/><stop offset="1" stop-color="{RED}"/></linearGradient></defs>'
                f'<path d="M0 0 L{R*0.28} {-R*0.55} L0 {-R} L{-R*0.28} {-R*0.55}Z" fill="url(#{gid})" transform="translate({cx} {cy}) rotate({k*60})"/>')
    p.svg(0, 0, W, H, pet, z=8, tag="star")
    p.els.append(("star", cx - R, cy - R, 2 * R, 2 * R))
    credit(p, H - 70, color=WHITE)
    p.add(f'<div data-tag="footshade" style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(transparent,rgba(0,0,0,.75));z-index:15"></div>')
    return p


# ── v2 lights ────────────────────────────────────────────────────────────────────────────────
def v2():
    p = Poster(2)
    p.add(f'<div style="position:absolute;inset:0;background:{BLACK};z-index:0"></div>')
    r = p.rnd
    # the wire: a smooth tangle through the top and bottom bands
    def wire(pts):
        d = f"M{pts[0][0]} {pts[0][1]}"
        for (ax, ay), (bx, by) in zip(pts[1::2], pts[2::2]):
            d += f" Q{ax} {ay} {bx} {by}"
        return d
    top = [(-40, 120), (200, -40), (360, 160), (520, 330), (700, 140), (900, -30), (1000, 200), (1120, 300), (1000, 340)]
    bot = [(-40, 1200), (160, 1080), (380, 1180), (560, 1290), (760, 1130), (940, 1060), (1120, 1220), (1000, 1400), (760, 1340)]
    for pts in (top, bot):
        p.svg(0, 0, W, H, f'<path d="{wire(pts)}" stroke="{WIRE}" stroke-width="16" fill="none" stroke-linecap="round" filter="url(#grainS)"/>', z=4, tag="wire")
    combos = [(PINK, "#7A4BD8"), (GREEN, "#2A62C9"), (GOLD, "#3C5BD0"), ("#FF6A1A", RED), (PINK, "#B34BD8"), ("#3C6BF0", "#0E2470")]
    spots = [(-60, -90, 300), (380, 20, 220), (820, -100, 300), (-90, 1090, 300), (430, 1150, 240), (860, 1060, 290)]
    for (x, y, d), (c1, c2) in zip(spots, combos):
        bauble(p, x, y, d, c1, c2, z=5, rot=r.uniform(-25, 25))
    bcols = [(GOLD, "#FF6A1A"), (RED, "#9C0F22"), (GREEN, "#2A62C9"), (PINK, "#B34BD8"), ("#FF9A3C", RED)]
    bspots = [(260, 0), (640, 170), (720, -20), (980, 110), (60, 200), (300, 1060), (660, 1060), (990, 1230), (190, 1250), (580, 1260), (40, 1040)]
    for i, (x, y) in enumerate(bspots):
        c1, c2 = bcols[i % len(bcols)]
        bulb(p, x, y, r.choice([110, 130, 150]), c1, c2, rot=r.uniform(-70, 70), z=6)
    p.els.append(("pile_top", 0, 0, W, 320)); p.els.append(("pile_bottom", 0, 1045, W, H - 1045))
    p.wordmark(190, 330, 700)
    p.text("date", "&lt; DATE TBA &gt;", 0, 935, W, 44, align="center", ls=0.02)
    p.text("cta", "THE THIRD EDITION · TICKET SALES OPEN SOON", 0, 995, W, 22, align="center", weight=400)
    p.add(f'<div data-tag="creditpill" style="position:absolute;left:300px;top:1268px;width:480px;height:44px;border-radius:22px;background:{BLACK};z-index:21"></div>')
    credit(p, 1277, size=18)
    return p


# ── v3 pile ──────────────────────────────────────────────────────────────────────────────────
def v3():
    p = Poster(3)
    p.add(f'<div style="position:absolute;inset:0;background:{NIGHT};z-index:0"></div>')
    speckle(p, 900, op=0.7, rmax=2.0)
    p.text("tl", "ngo.aquaterra", 56, 52, 300, 26, font="e", weight=700, ls=0.01)
    p.text("tr", "edition 3.0", 724, 52, 300, 26, font="e", weight=700, align="right", ls=0.01)
    p.text("bl", "all for charity", 56, H - 86, 300, 26, font="e", weight=700, ls=0.01)
    p.text("br", "&lt; date tba &gt;", 724, H - 86, 300, 26, font="e", weight=700, align="right", ls=0.01)
    p.wordmark(200, 120, 680)
    p.text("cta", "TICKET SALES OPEN SOON", 0, 712, W, 24, align="center", weight=400, ls=0.1)
    # the pile (z order back to front) under the title
    p.svg(300, 800, 480, 480, f'<circle cx="240" cy="240" r="170" fill="none" stroke="{GREEN}" stroke-width="70" stroke-dasharray="40 14" filter="url(#soft)" opacity=".8"/>', z=4, tag="wreath")
    gift(p, 130, 880, 330, 230, GREEN, "#0B6B3A", rot=-12, z=5)
    gift(p, 640, 790, 260, 300, PINK, RED, rot=14, z=5)
    bauble(p, 180, 990, 330, GOLD, RED, cap=False, z=6)
    bauble(p, 700, 1010, 210, GOLD, RED, cap=False, z=6)
    gstar(p, 470, 880, 260, PINK, RED, n=6, z=7, rot=8, inner=0.5)
    gstar(p, 80, 780, 170, PINK, RED, n=5, z=7, rot=-14)
    p.els.append(("pile", 80, 780, 900, 540))
    chalk_loop(p, 430, 1040, 260, 110, -18)
    chalk_loop(p, 720, 960, 120, 170, 25, w=3.5)
    for (x, y, s) in [(70, 300, 110), (900, 330, 90), (120, 640, 70), (930, 700, 80), (880, 1180, 80)]:
        snowflake(p, x, y, s)
    for (x, y, s) in [(170, 740, 46), (980, 560, 40), (40, 520, 36), (520, 1220, 40), (860, 120, 34), (160, 140, 30)]:
        sparkle(p, x, y, s, fill=False)
    for (x, y) in [(330, 700), (960, 860), (60, 1150), (640, 1270), (1000, 1020)]:
        p.svg(x, y, 26, 26, f'<circle cx="13" cy="13" r="10" fill="none" stroke="{WHITE}" stroke-width="2.5" filter="url(#chalk)"/>', z=8)
    return p


# ── v4 bento ─────────────────────────────────────────────────────────────────────────────────
def v4():
    p = Poster(4)
    tiles = [  # x, y, w, h, colour
        (0, 0, 360, 340, PINK), (360, 0, 720, 340, RED),
        (0, 340, 720, 620, BLACK), (720, 340, 360, 620, DEEP),
        (0, 960, 360, 390, RED), (360, 960, 400, 390, PINK), (760, 960, 320, 390, CREAM)]
    for (x, y, w, h, c) in tiles:
        p.add(f'<div data-tag="tile" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};z-index:1"></div>')
    speckle(p, 160, color=WHITE, op=0.5, rmax=1.8, box=(0, 0, W, H))
    bauble(p, 70, 70, 230, WHITE, "#7A4BD8", c3=WHITE, z=6, rot=-8)
    # burst star tile
    p.svg(560, 20, 300, 300, f'<polygon points="{star_pts(150, 150, 148, 40, 12)}" fill="#C9B8FF" filter="url(#grain)"/>', z=5)
    for (x, y, s) in [(420, 60, 70), (900, 80, 50), (470, 240, 40), (960, 250, 60)]:
        sparkle(p, x, y, s)
    p.wordmark(60, 400, 600)
    p.text("kicker", "THE THIRD EDITION", 60, 905, 600, 24, align="left", ls=0.1, weight=400)
    candy(p, 820, 400, 480, z=6, rot=8)
    for (x, y, s) in [(760, 380, 34), (1010, 900, 30), (770, 880, 24)]:
        sparkle(p, x, y, s)
    gift(p, 50, 1000, 260, 170, "#C9B8FF", "#8E6BFF", rot=-6, z=6)
    gift(p, 70, 1150, 230, 170, CREAM, "#E9C8B0", rot=5, z=6, string=RED)
    # string of bulbs on the pink tile
    p.svg(360, 960, 400, 390, f'<path d="M20 120 C120 20 200 220 300 110 S 380 260 380 300 M30 260 C120 180 220 360 360 290" stroke="#5A1A2A" stroke-width="5" fill="none"/>', z=5)
    for i, (x, y) in enumerate([(380, 1040), (470, 980), (560, 1120), (650, 1030), (420, 1200), (530, 1260), (660, 1220)]):
        c1, c2 = [(RED, "#9C0F22"), (WHITE, "#C9B8FF"), (DEEP, "#0B2A1F")][i % 3]
        bulb(p, x, y, 100, c1, c2, rot=p.rnd.uniform(-40, 40), z=6)
    p.text("date", "&lt; DATE<br>TBA &gt;", 790, 1000, 270, 46, color="#0A0A0A", ls=0.0, h=110, extra="white-space:normal;")
    p.text("cta", "TICKET SALES<br>OPEN SOON", 790, 1130, 270, 22, color="#0A0A0A", weight=400, h=54, extra="white-space:normal;")
    p.text("credit", "BROUGHT TO YOU BY<br>NGO.AQUATERRA", 790, 1250, 270, 16, color="#0A0A0A", ls=0.06, h=40, extra="white-space:normal;")
    return p


# ── v5 hohoho ────────────────────────────────────────────────────────────────────────────────
def v5():
    p = Poster(5)
    p.add(f'<div style="position:absolute;inset:0;background:{DEEP};z-index:0"></div>')
    speckle(p, 700, color=CREAM, op=0.9, rmax=2.6)
    for i, (x, y) in enumerate([(-30, 0), (180, 400), (-60, 820)]):
        p.add(f'<div data-tag="ho" style="position:absolute;left:{x}px;top:{y}px;font-family:var(--d);font-weight:900;font-size:430px;line-height:.82;'
              f'letter-spacing:-0.04em;color:{CREAM};transform:rotate(-12deg);transform-origin:0 0;z-index:3">HO</div>')
    # black sticker card, cream keyline + hard shadow (the craft layer), holding the wordmark
    cx, cy, cw, chh = 380, 300, 640, 640
    p.add(f'<div data-tag="card" style="position:absolute;left:{cx}px;top:{cy}px;width:{cw}px;height:{chh}px;background:{BLACK};border:6px solid {CREAM};'
          f'border-radius:32px;box-shadow:14px 14px 0 #061f17;transform:rotate(5deg);z-index:10"></div>')
    p.els.append(("card", cx, cy, cw, chh))
    p.wordmark(cx + 50, cy + 60, cw - 100, z=12)
    p.text("date", "&lt; DATE TBA &gt;", cx + 40, cy + 520, cw - 80, 40, align="center", ls=0.02, z=12, extra="transform:rotate(5deg);")
    gift(p, 640, 20, 200, 160, RED, "#B0101F", rot=8, z=8, string=GOLD)
    bauble(p, 860, 60, 190, RED, "#9C0F22", c3="#FF8A8A", z=8, rot=-10)
    gstar(p, 200, 1000, 150, GOLD, "#E08A00", z=8, rot=-10)
    for (x, y, s) in [(560, 1040, 70), (60, 560, 60), (980, 980, 60), (500, 220, 50)]:
        sparkle(p, x, y, s, c=CREAM)
    p.text("cta", "THE THIRD EDITION · TICKET SALES OPEN SOON", 0, H - 120, W, 22, color=CREAM, align="center", weight=400)
    credit(p, H - 76, color=CREAM)
    p.add(f'<div data-tag="footshade" style="position:absolute;left:0;right:0;bottom:0;height:170px;background:linear-gradient(transparent,{DEEP} 45%);z-index:14"></div>')
    return p


# ── v6 candy ─────────────────────────────────────────────────────────────────────────────────
def v6():
    p = Poster(6)
    p.add(f'<div style="position:absolute;inset:0;background:{BLACK};z-index:0"></div>')
    p.add(f'<div data-tag="stripes" style="position:absolute;left:0;top:0;width:{W}px;height:760px;z-index:1;'
          f'background:repeating-linear-gradient(-45deg,{RED} 0 70px,{WHITE} 70px 140px);'
          f'-webkit-mask-image:linear-gradient(#000 0%,#000 30%,transparent 100%);mask-image:linear-gradient(#000 0%,#000 30%,transparent 100%)"></div>')
    p.svg(0, 0, W, 760, f'<rect width="{W}" height="760" fill="#000" opacity=".0"/>', z=2)
    speckle(p, 500, color=WHITE, op=0.6, rmax=1.6, box=(0, 600, W, H))
    speckle(p, 1400, color="#7A0010", op=0.55, rmax=1.6, box=(0, 0, W, 600))
    p.wordmark(140, 330, 800)
    p.text("date", "&lt; DATE TBA &gt;", 0, 1030, W, 50, align="center", ls=0.02, extra=f"color:{GOLD};")
    p.text("kicker", "THE THIRD EDITION", 0, 1105, W, 26, align="center", ls=0.14, weight=400)
    p.text("cta", "TICKET SALES OPEN SOON", 0, 1150, W, 22, align="center", weight=400, ls=0.1)
    credit(p, H - 80)
    return p


ALL = {"v1_crystal": v1, "v2_lights": v2, "v3_pile": v3, "v4_bento": v4, "v5_hohoho": v5, "v6_candy": v6}


async def main(names):
    os.makedirs(OUT, exist_ok=True); os.makedirs(SAMPLES, exist_ok=True)
    async with B.session():
        for name in names:
            p = ALL[name]()
            png = os.path.join(OUT, name + ".png")
            print(f"\n==== {name}")
            await B.render(p.html(BLACK), png, W, H, elements=p.els, page_bg=BLACK,
                           bleed_tags=("tree", "pile_top", "pile_bottom", "pile", "decor", "speckle", "loop", "wire", "star"))
            im = Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS)
            im.save(os.path.join(SAMPLES, name + ".jpg"), quality=88)


if __name__ == "__main__":
    want = sys.argv[1:] or list(ALL)
    names = [n for n in ALL if any(n.startswith(w) for w in want)]
    asyncio.run(main(names))
