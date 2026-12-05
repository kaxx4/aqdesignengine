"""STARRY NIGHT 3.0 FORMAT MODULE (2026-11-30). Operator doc: brain/STARRY_NIGHT.md.

Built like discodiwali.py: a poster is FOUR LAYERS, each in its own z-band, so a variation swaps
one layer without re-deciding the others (owner, 2026-11-30: "work in layers like DD, a bg pattern,
styled elements and everything else"):

  z 0-3    BASE      ground colour + a background PATTERN, faded away from the type zone
  z 4-12   ELEMENTS  the styled objects: grainy baubles, bulbs, stars, gifts, candy canes, the
                     prism tree, chalk loops, snowflakes, sparkles, the light wire
  z 18-21  LOCKUP    one wordmark MARK (the owner's lettering or a variant cut from it)
  z 22-29  INFO      type: kicker, < DATE >, CTA, corner labels, the AQ credit
  z 30-31  FINISH    film grain + vignette over everything

Rules (from Disco Diwali, applied):
  R1 ink grounds only (night / black / deep green); never cream as a ground.
  R2 ONE hero: the lockup. Giant display type (the HO HO HO base) is a pattern, never a second title.
  R3 a pattern lives at the edges and fades toward the type zone (`fade=`).
  R4 no unconfirmed fact: date, venue, DJ, price are TBA until the owner gives them. `FACTS` is the
     only source of printed claims.
  R5 "BROUGHT TO YOU BY NGO.AQUATERRA" on every creative (`Poster.credit`).
  R6 the lettering is never rebuilt from a font: every mark is cut or recoloured from the owner's
     wordmark file (owner granted full edit rights, 2026-11-30).
"""
import base64, io, math, os, random, importlib.util
from PIL import Image
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets", "starry_night")
MARKS = os.path.join(ASSETS, "marks")
_spec = importlib.util.spec_from_file_location("build", os.path.join(HERE, "build.py"))
B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)

W, H = 1080, 1350
NIGHT, BLACK, WHITE = "#0B0B12", "#050505", "#FFFFFF"
RED, PINK, GREEN, DEEP, GOLD, CREAM, WIRE, ICE = "#E8253A", "#FF7EB0", "#12A85A", "#0E3B2C", "#FFC21A", "#F6EEDC", "#8E8E93", "#7FD3FF"

FACTS = {"event": "STARRY NIGHT", "edition": "THE THIRD EDITION", "date": "DATE TBA",
         "cta": "TICKET SALES OPEN SOON", "cause": "all for charity", "credit": "BROUGHT TO YOU BY NGO.AQUATERRA"}


# ═══════════════════════════════ MARKS (lockup variants) ═══════════════════════════════════════
SRC = os.path.join(ASSETS, "wordmark_v0_alpha.png")
L1, L2, THREE = (0, 0, 1674, 694), (0, 706, 1592, 1411), (1398, 766, 1592, 1320)

def _recolour(im, target):
    """Swap the candy-cane RED for another colour, keeping white, the yellow star and the glitter."""
    a = np.array(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r - np.maximum(g, b)) / 255.0                     # 0 on white/black/yellow, ~0.8 on red
    w = np.clip((red - 0.25) / 0.35, 0, 1)[..., None]
    t = np.array([int(target[i:i+2], 16) for i in (1, 3, 5)], float)
    lum = (r / 255.0)[..., None]                             # the glitter lives in the red's brightness
    a[..., :3] = a[..., :3] * (1 - w) + (t * (0.55 + 0.45 * lum)) * w
    return Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA")

def build_marks(force=False):
    """Cut every lockup variant from the owner's wordmark into engine/assets/starry_night/marks/."""
    os.makedirs(MARKS, exist_ok=True)
    src = Image.open(SRC).convert("RGBA")
    def save(name, im):
        p = os.path.join(MARKS, name + ".png")
        if force or not os.path.exists(p): im.crop(im.getchannel("A").getbbox()).save(p)
    save("classic", src)
    save("evergreen", _recolour(src, GREEN))
    save("gold", _recolour(src, GOLD))
    save("frost", _recolour(src, ICE))
    # one line: starry + night + 3.0 turned upright, for footers, landscape and the WhatsApp DP
    l1, l2 = src.crop(L1), src.crop((0, 706, 1340, 1411))
    three = src.crop(THREE).rotate(90, expand=True)          # the stacked 3.0 laid on its side
    gap = 70; h = max(l1.height, l2.height)
    one = Image.new("RGBA", (l1.width + gap + l2.width + gap + three.width, h), (0, 0, 0, 0))
    one.alpha_composite(l1, (0, h - l1.height)); one.alpha_composite(l2, (l1.width + gap, h - l2.height))
    one.alpha_composite(three, (l1.width + gap + l2.width + gap, h - three.height - 40))
    save("oneline", one)
    ns = src.copy(); ns.paste((0, 0, 0, 0), (THREE[0] - 10, 706, src.width, src.height))
    save("no_suffix", ns)                                     # without 3.0 (erased, not cropped: the Y overhangs)
    save("three", src.crop(THREE).rotate(90, expand=True))    # the candy 3.0 laid flat, the stamp's core

MARK_NAMES = ("classic", "evergreen", "gold", "frost", "oneline", "no_suffix", "three")  # see build_marks
_cache = {}
def mark(name, px=1400):
    if (name, px) not in _cache:
        build_marks()
        im = Image.open(os.path.join(MARKS, name + ".png")); r = im.height / im.width; im.thumbnail((px, px))
        b = io.BytesIO(); im.save(b, "PNG")
        _cache[(name, px)] = ("data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), r)
    return _cache[(name, px)]


# ═══════════════════════════════ SVG FILTERS ═══════════════════════════════════════════════════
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
        '<filter id="igrain" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.45" numOctaves="2" seed="4" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<filter id="isoft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="7"/></filter>'
        '<filter id="film"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="11"/><feColorMatrix type="saturate" values="0"/></filter>'
        '</defs></svg>')


class Poster:
    def __init__(self, seed=0, h=H):
        self.H, self.parts, self.els, self.rnd, self.uid = h, [], [], random.Random(seed), 0
    def add(self, html, el=None):
        self.parts.append(html)
        if el: self.els.append(el)
    def id(self, p="g"):
        self.uid += 1; return f"{p}{self.uid}"
    def svg(self, x, y, w, h, body, z=6, tag="decor", rot=0, vb=None):
        tr = f"transform:rotate({rot}deg);" if rot else ""
        self.add(f'<svg data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};overflow:visible;{tr}" '
                 f'viewBox="{vb or f"0 0 {w} {h}"}">{body}</svg>')

    # ── LAYER 0: BASE ────────────────────────────────────────────────────────────────────────
    def base(self, ground=NIGHT, pattern="snow", fade="center", **kw):
        """ground + pattern. fade: 'center' (clear oval for the type), 'top' (pattern only at the
        top), 'bottom', 'edges', or None. Patterns: snow, starfield, candy, knit, hoho, vignette, none."""
        self.ground = ground
        self.add(f'<div data-tag="ground" style="position:absolute;inset:0;background:{ground};z-index:0"></div>')
        masks = {"center": "radial-gradient(60% 45% at 50% 46%,transparent 30%,#000 85%)",
                 "top": "linear-gradient(#000 0%,#000 30%,transparent 62%)",
                 "bottom": "linear-gradient(transparent 45%,#000 85%)",
                 "edges": "radial-gradient(75% 60% at 50% 50%,transparent 55%,#000 100%)", None: "none"}
        m = masks[fade]
        mask = f"-webkit-mask-image:{m};mask-image:{m};" if fade else ""
        inner = getattr(self, "_pat_" + pattern)(**kw)
        self.add(f'<div data-tag="pattern" style="position:absolute;inset:0;z-index:1;{mask}">{inner}</div>')

    def _dots(self, n, color=WHITE, rmax=2.4, op=0.85, box=None):
        x0, y0, x1, y1 = box or (0, 0, W, self.H); r = self.rnd
        d = "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(0.6, rmax):.1f}" opacity="{r.uniform(0.35, 1):.2f}"/>' for _ in range(n))
        return f'<svg style="position:absolute;inset:0" width="{W}" height="{self.H}"><g fill="{color}" opacity="{op}">{d}</g></svg>'
    def _pat_none(self): return ""
    def _pat_snow(self, n=900, color=WHITE): return self._dots(n, color, 2.0, 0.75)
    def _pat_vignette(self, light="#3a3a40"):
        return (f'<div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 85% 18%,{light} 0%,#141416 45%,#050505 100%)"></div>'
                + self._dots(260, WHITE, 1.4, 0.35))
    def _pat_starfield(self, n=46):
        r, out = self.rnd, self._dots(700, WHITE, 1.8, 0.6)
        g = ""
        for _ in range(n):
            x, y, s = r.uniform(0, W), r.uniform(0, self.H), r.choice([18, 26, 34, 46])
            k = r.random()
            if k < 0.5: g += _sparkle_path(x, y, s, fill=False)
            elif k < 0.8: g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s/4:.0f}" fill="none" stroke="#fff" stroke-width="2.2"/>'
            else: g += _flake_path(x, y, s * 1.8)
        return out + f'<svg style="position:absolute;inset:0" width="{W}" height="{self.H}"><g filter="url(#chalk)">{g}</g></svg>'
    def _pat_candy(self, a=RED, b=WHITE, band=70):
        return (f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(-45deg,{a} 0 {band}px,{b} {band}px {2*band}px)"></div>'
                + self._dots(1600, "#7A0010", 1.6, 0.55))
    def _pat_knit(self, a=RED, b=DEEP, c=CREAM, cell=90):
        """Christmas-sweater argyle: diamonds in two colours with a cream cross-stitch."""
        h2 = cell / 2
        pat = (f'<pattern id="knit" width="{cell}" height="{cell}" patternUnits="userSpaceOnUse">'
               f'<rect width="{cell}" height="{cell}" fill="{b}"/><polygon points="{h2},0 {cell},{h2} {h2},{cell} 0,{h2}" fill="{a}"/>'
               f'<path d="M0 0 L{cell} {cell} M{cell} 0 L0 {cell}" stroke="{c}" stroke-width="2.5" stroke-dasharray="7 7"/></pattern>')
        return (f'<svg style="position:absolute;inset:0" width="{W}" height="{self.H}"><defs>{pat}</defs>'
                f'<rect width="{W}" height="{self.H}" fill="url(#knit)" filter="url(#grainS)"/></svg>' + self._dots(500, WHITE, 1.6, 0.5))
    def _pat_hoho(self, color=CREAM, size=300, rows=((40, 30), (470, 330), (40, 630)), word="HO"):
        out = self._dots(700, color, 2.6, 0.9)
        for (x, y) in rows:
            out += (f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:var(--d);font-weight:900;font-size:{size}px;line-height:.82;'
                    f'letter-spacing:-0.04em;color:{color};transform:rotate(-12deg);transform-origin:0 100%">{word}</div>')
        return out

    # ── LAYER 1: ELEMENTS (module functions below take the poster) ───────────────────────────
    # ── LAYER 2: LOCKUP ──────────────────────────────────────────────────────────────────────
    def lockup(self, name, x, y, w, z=20, glow=None, rot=0):
        uri, r = mark(name); h = round(w * r)
        fx = f"filter:drop-shadow(0 0 18px {glow}) drop-shadow(0 0 40px {glow});" if glow else ""
        tr = f"transform:rotate({rot}deg);" if rot else ""
        self.add(f'<img data-tag="lockup" src="{uri}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};{fx}{tr}">',
                 ("lockup", x, y, w, h))
        return h
    def stamp(self, cx, cy, d, ring=RED, z=20, text=None):
        """Round badge: the candy 3.0 in a black disc, arc text, a yellow star. A variant mark."""
        uri, r = mark("three", 600); tw = d * 0.46; th = tw * r
        text = text or f"{FACTS['event']} · {FACTS['edition']} · "
        R = d / 2 - d * 0.09
        body = (f'<defs><path id="arc{cx}{cy}" d="M{d/2-R} {d/2} a{R} {R} 0 1 1 {2*R} 0 a{R} {R} 0 1 1 {-2*R} 0"/></defs>'
                f'<circle cx="{d/2}" cy="{d/2}" r="{d/2-4}" fill="{BLACK}" stroke="{ring}" stroke-width="{d*0.02}"/>'
                f'<circle cx="{d/2}" cy="{d/2}" r="{d/2-d*0.17}" fill="none" stroke="{WHITE}" stroke-width="2" stroke-dasharray="4 8"/>'
                f'<text style="font-family:var(--d);font-weight:900;letter-spacing:.12em" font-size="{d*0.062}" fill="{WHITE}">'
                f'<textPath href="#arc{cx}{cy}" textLength="{2*math.pi*R*0.97:.0f}">{text * 2}</textPath></text>'
                f'<image href="{uri}" x="{d/2-tw/2}" y="{d/2-th/2}" width="{tw}" height="{th}"/>'
                f'<polygon points="{_star_pts(d/2, d/2-th*1.05, d*0.06, d*0.025)}" fill="{GOLD}"/>')
        self.svg(cx - d/2, cy - d/2, d, d, body, z=z, tag="stamp")
        self.els.append(("stamp", cx - d/2, cy - d/2, d, d))

    # ── LAYER 3: INFO ────────────────────────────────────────────────────────────────────────
    def text(self, label, s, x, y, w, size, color=WHITE, font="d", weight=900, align="left", ls=0.04, z=22, extra="", h=None):
        h = h or round(size * 1.15)
        self.add(f'<div data-tag="{label}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-family:var(--{font});font-weight:{weight};'
                 f'font-size:{size}px;line-height:1.15;letter-spacing:{ls}em;color:{color};text-align:{align};white-space:nowrap;z-index:{z};{extra}">{s}</div>',
                 (label, x, y, w, h))
    def date(self, x, y, w, size=50, align="center", color=WHITE, **kw):
        self.text("date", f"&lt; {FACTS['date']} &gt;", x, y, w, size, color, align=align, ls=0.02, **kw)
    def credit(self, y, color=WHITE, x=0, w=W, align="center", size=20):
        self.text("credit", FACTS["credit"], x, y, w, size, color, align=align, ls=0.08)
    def corners(self, labels, color=WHITE, size=26, m=56):
        tl, tr, bl, br = labels
        for lab, s, x, y, al in [("tl", tl, m, 52, "left"), ("tr", tr, W - m - 400, 52, "right"),
                                 ("bl", bl, m, self.H - 86, "left"), ("br", br, W - m - 400, self.H - 86, "right")]:
            if s: self.text(lab, s, x, y, 400, size, color, font="e", weight=700, align=al, ls=0.01)

    # ── LAYER 4: FINISH ──────────────────────────────────────────────────────────────────────
    def finish(self, film=0.10, vignette=0.45):
        self.add(f'<svg data-tag="finish" style="position:absolute;inset:0;z-index:30;mix-blend-mode:screen;opacity:{film};pointer-events:none" width="{W}" height="{self.H}">'
                 f'<rect width="{W}" height="{self.H}" filter="url(#film)"/></svg>')
        if vignette:
            self.add(f'<div data-tag="finish" style="position:absolute;inset:0;z-index:31;pointer-events:none;'
                     f'background:radial-gradient(85% 70% at 50% 50%,transparent 60%,rgba(0,0,0,{vignette}) 100%)"></div>')

    def html(self):
        body = "".join(self.parts)
        fonts = font_css() if 'font-family="sn' in body else ""
        return B.page(W, self.H, getattr(self, "ground", BLACK), fonts + DEFS + body, grain=False)

    async def render(self, out_png, **kw):
        kw.setdefault("bleed_tags", ("tree", "pile", "decor", "pattern", "stamp", "band"))
        await B.render(self.html(), out_png, W, self.H, elements=self.els, page_bg=getattr(self, "ground", BLACK), **kw)


# ═══════════════════════════════ ELEMENTS ══════════════════════════════════════════════════════
def _star_pts(cx, cy, R, r, n=5, rot=-90):
    return " ".join(f"{cx + (R if i % 2 == 0 else r)*math.cos(math.radians(rot + i*180/n)):.1f},"
                    f"{cy + (R if i % 2 == 0 else r)*math.sin(math.radians(rot + i*180/n)):.1f}" for i in range(n * 2))
def _sparkle_path(x, y, s, c=WHITE, fill=True):
    h = s / 2
    d = (f"M{x} {y-h} C{x+s*0.05} {y-s*0.08} {x+s*0.08} {y-s*0.05} {x+h} {y} C{x+s*0.08} {y+s*0.05} {x+s*0.05} {y+s*0.08} {x} {y+h} "
         f"C{x-s*0.05} {y+s*0.08} {x-s*0.08} {y+s*0.05} {x-h} {y} C{x-s*0.08} {y-s*0.05} {x-s*0.05} {y-s*0.08} {x} {y-h}Z")
    return f'<path d="{d}" ' + (f'fill="{c}"/>' if fill else f'fill="none" stroke="{c}" stroke-width="2.4"/>')
def _flake_path(cx, cy, s, c=WHITE):
    r = s / 2; segs = []
    for k in range(6):
        a = math.radians(k * 60)
        segs.append(f"M{cx:.0f} {cy:.0f} L{cx + r*0.95*math.cos(a):.1f} {cy + r*0.95*math.sin(a):.1f}")
        for t in (0.45, 0.7):
            bx, by = cx + r*t*math.cos(a), cy + r*t*math.sin(a)
            for side in (-1, 1):
                b2 = a + side * math.radians(40)
                segs.append(f"M{bx:.1f} {by:.1f} L{bx + r*0.25*math.cos(b2):.1f} {by + r*0.25*math.sin(b2):.1f}")
    return f'<path d="{" ".join(segs)}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" fill="none"/>'

RIMS = {RED: "#3A1BB8", "#9C0F22": "#2A0FA0", GOLD: RED, "#E08A00": "#B0101F", GREEN: "#0E2A88", PINK: "#7A2BD8",
        "#0B6B3A": "#062F7A", "#7A4BD8": "#1E1E8C", "#2A62C9": "#0A1660", "#3C5BD0": "#0A1660", "#B34BD8": "#2A1A8C",
        "#0E2470": "#05082A", "#B0101F": "#3A0A60", "#8E6BFF": "#2A1A8C", "#E9C8B0": "#C86A8A", "#0B2A1F": "#020A08", "#C9B8FF": "#6A4BD8"}
def _radial(gid, stops, fx=0.35, fy=0.3):
    return (f'<radialGradient id="{gid}" cx="0.5" cy="0.5" r="0.62" fx="{fx}" fy="{fy}">'
            + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>')
def _stipple(p, shape, rim, fx=0.35, fy=0.3, hi=WHITE):
    """The inspos' airbrush: a stippled RIM and a stippled HIGHLIGHT, dot fields whose density follows a radial gradient."""
    a, b = p.id("r"), p.id("h")
    return (f'<defs><radialGradient id="{a}" cx=".5" cy=".5" r=".62" fx="{fx}" fy="{fy}"><stop offset=".45" stop-color="{rim}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{rim}" stop-opacity="1"/></radialGradient>'
            f'<radialGradient id="{b}" cx="{fx}" cy="{fy}" r=".38"><stop offset="0" stop-color="{hi}"/><stop offset="1" stop-color="{hi}" stop-opacity="0"/></radialGradient></defs>'
            f'<g filter="url(#dots)">{shape.replace("FILL", f"url(#{a})")}{shape.replace("FILL", f"url(#{b})")}</g>')

def bauble(p, x, y, d, c1, c2, c3=WHITE, z=6, cap=True, rot=0):
    g = p.id(); shape = f'<circle cx="{d/2}" cy="{d/2}" r="{d/2-8}" fill="FILL"/>'
    body = (f'<defs>{_radial(g, [(0, c3), (0.35, c1), (1, c2)])}</defs><g filter="url(#grain)">{shape.replace("FILL", f"url(#{g})")}</g>'
            + _stipple(p, shape, RIMS.get(c2, "#1A1A60")))
    if cap:
        cw = d * 0.18
        body += f'<rect x="{d/2-cw/2}" y="{-cw*0.55}" width="{cw}" height="{cw*0.75}" rx="{cw*0.15}" fill="#BDBDC2" filter="url(#grainS)"/>'
    p.svg(x, y, d, d, body, z=z, rot=rot)

def bulb(p, x, y, s, c1, c2, rot=0, z=7):
    g = p.id(); w, h = s * 0.5, s
    shape = f'<path d="M{w/2} 0 C{w*0.95} {h*0.35} {w} {h*0.75} {w/2} {h} C0 {h*0.75} {w*0.05} {h*0.35} {w/2} 0Z" fill="FILL"/>'
    body = (f'<defs>{_radial(g, [(0, WHITE), (0.3, c1), (1, c2)], 0.4, 0.75)}</defs><g filter="url(#grainS)">{shape.replace("FILL", f"url(#{g})")}</g>'
            + _stipple(p, shape, RIMS.get(c2, "#1A1A60"), 0.4, 0.7)
            + f'<rect x="{w*0.3}" y="{h-2}" width="{w*0.4}" height="{w*0.32}" rx="3" fill="#BDBDC2"/>')
    p.svg(x, y, w, h + w * 0.3, body, z=z, rot=rot)

def star(p, x, y, d, c1, c2, n=5, z=7, rot=0, inner=0.45):
    g = p.id(); shape = f'<polygon points="{_star_pts(d/2, d/2, d/2-6, d/2*inner, n)}" fill="FILL"/>'
    p.svg(x, y, d, d, f'<defs>{_radial(g, [(0, WHITE), (0.3, c1), (1, c2)], 0.5, 0.5)}</defs><g filter="url(#grain)">{shape.replace("FILL", f"url(#{g})")}</g>'
          + _stipple(p, shape, RIMS.get(c2, "#1A1A60"), 0.5, 0.5), z=z, rot=rot)

def gift(p, x, y, w, h, c1, c2, z=7, rot=0, string=WHITE):
    g = p.id(); shape = f'<rect x="6" y="6" width="{w-12}" height="{h-12}" rx="{min(w,h)*0.08}" fill="FILL"/>'
    body = (f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<g filter="url(#grain)">{shape.replace("FILL", f"url(#{g})")}</g>' + _stipple(p, shape, RIMS.get(c2, "#1A1A60"), 0.75, 0.75)
            + f'<g filter="url(#chalk)" stroke="{string}" stroke-width="3" fill="none" stroke-linecap="round">'
            f'<path d="M{w*0.42} 10 L{w*0.46} {h-10}"/><path d="M10 {h*0.52} L{w-10} {h*0.44}"/>'
            f'<path d="M{w*0.44} {h*0.48} c-30 -40 -60 -10 -30 8 z"/><path d="M{w*0.44} {h*0.48} c30 -40 60 -10 30 8 z"/></g>')
    p.svg(x, y, w, h, body, z=z, rot=rot)

def candy(p, x, y, s, z=7, rot=0, a=RED, b=WHITE):
    w = s * 0.55; path = f"M{w*0.22} {s-12} L{w*0.22} {s*0.3} C{w*0.22} {s*0.02} {w*0.8} {s*0.02} {w*0.8} {s*0.3}"
    p.svg(x, y, w, s, f'<g filter="url(#grainS)"><path d="{path}" stroke="{b}" stroke-width="{w*0.3}" fill="none" stroke-linecap="round"/>'
          f'<path d="{path}" stroke="{a}" stroke-width="{w*0.3}" fill="none" stroke-dasharray="{w*0.16} {w*0.16}"/></g>', z=z, rot=rot)

def sparkle(p, x, y, s, c=WHITE, z=8, fill=True):
    p.svg(x, y, s, s, f'<g filter="url(#chalk)">{_sparkle_path(s/2, s/2, s, c, fill)}</g>', z=z)

def snowflake(p, x, y, s, c=WHITE, z=8):
    p.svg(x, y, s, s, f'<g filter="url(#chalk)">{_flake_path(s/2, s/2, s, c)}</g>', z=z)

def ring(p, x, y, s, c=WHITE, z=8):
    p.svg(x, y, s, s, f'<circle cx="{s/2}" cy="{s/2}" r="{s/2-3}" fill="none" stroke="{c}" stroke-width="2.5" filter="url(#chalk)"/>', z=z)

def chalk_loop(p, cx, cy, rx, ry, rot, z=9, w=4, c=WHITE):
    p.svg(0, 0, W, p.H, f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="none" stroke="{c}" stroke-width="{w}" filter="url(#chalk)"/>', z=z)

def wire(p, pts, z=4, w=16, c=WIRE):
    d = f"M{pts[0][0]} {pts[0][1]}" + "".join(f" Q{a[0]} {a[1]} {b[0]} {b[1]}" for a, b in zip(pts[1::2], pts[2::2]))
    p.svg(0, 0, W, p.H, f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" filter="url(#grainS)"/>', z=z)

def prism_tree(p, apex=(540, 690), base_w=1360, rows=5, z=5, cols=(GREEN, RED, WHITE, GOLD, "#0B7A3E", PINK)):
    """Inspo 1's faceted glass tree: rows of trapezoid cells, each a 3-stop gradient with bevel facets."""
    base_y, body, defs = p.H + 40, "", ""
    for i in range(rows):
        y0, y1 = apex[1] + (base_y - apex[1]) * i / rows, apex[1] + (base_y - apex[1]) * (i + 1) / rows
        w0, w1 = base_w * i / rows, base_w * (i + 1) / rows; n = 1 + i * 2
        for k in range(n):
            a0, a1 = k / n, (k + 1) / n
            xs = [apex[0] - w0/2 + w0*a0, apex[0] - w0/2 + w0*a1, apex[0] - w1/2 + w1*a1, apex[0] - w1/2 + w1*a0]
            gid = p.id("f"); c = [p.rnd.choice(cols) for _ in range(3)]
            defs += (f'<linearGradient id="{gid}" x1="{p.rnd.random():.2f}" y1="0" x2="{p.rnd.random():.2f}" y2="1"><stop offset="0" stop-color="{c[0]}"/>'
                     f'<stop offset="0.5" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></linearGradient>')
            body += f'<polygon points="{xs[0]:.0f},{y0:.0f} {xs[1]:.0f},{y0:.0f} {xs[2]:.0f},{y1:.0f} {xs[3]:.0f},{y1:.0f}" fill="url(#{gid})"/>'
            mx, my = sum(xs) / 4, (y0 + y1) / 2
            body += f'<polygon points="{xs[0]:.0f},{y0:.0f} {xs[3]:.0f},{y1:.0f} {mx:.0f},{my:.0f}" fill="#000" opacity=".28"/>'
            body += f'<polygon points="{xs[0]:.0f},{y0:.0f} {xs[1]:.0f},{y0:.0f} {mx:.0f},{my:.0f}" fill="#fff" opacity=".35"/>'
    p.svg(0, 0, W, p.H, f'<defs>{defs}<filter id="prism"><feGaussianBlur stdDeviation="5"/></filter></defs>'
          f'<g filter="url(#prism)">{body}</g><g opacity="0.7">{body}</g>', z=z, tag="tree")
    p.els.append(("tree", 0, apex[1], W, p.H - apex[1]))

def asterisk(p, cx, cy, R, z=8):
    pet = ""
    for k in range(6):
        gid = p.id("s")
        pet += (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="{WHITE}"/>'
                f'<stop offset="1" stop-color="{RED}"/></linearGradient></defs>'
                f'<path d="M0 0 L{R*0.28} {-R*0.55} L0 {-R} L{-R*0.28} {-R*0.55}Z" fill="url(#{gid})" transform="translate({cx} {cy}) rotate({k*60})"/>')
    p.svg(0, 0, W, p.H, pet, z=z, tag="decor")
    p.els.append(("star", cx - R, cy - R, 2 * R, 2 * R))


if __name__ == "__main__":
    build_marks(force=True); print("marks:", sorted(os.listdir(MARKS)))


# ═══════════════════════════════ HERO LETTERING (fresh fonts, owner 2026-11-30) ═════════════════
# "modify the logo with fresh fonts just keeping the vibe ... making it the hero, with tons of
# elements". The vibe is the owner's mix: blackletter lowercase + hand-marker caps + candy-cane
# fills + a yellow star for the i's dot + a stacked 3.0. Set here from two Windows system fonts:
# Old English Text MT (blackletter) and Ink Free (marker). They are NOT copied into this PUBLIC
# repo (licence): they load from C:/Windows/Fonts at render time. Rasterised posters are fine.
FONT_FILES = {"snbl": "OLDENGL.TTF", "snmk": "Inkfree.ttf"}
_fonts = {}
def _font(key):
    if key not in _fonts:
        from fontTools.ttLib import TTFont
        path = os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts", FONT_FILES[key])
        if not os.path.exists(path):
            raise FileNotFoundError(f"{FONT_FILES[key]} not installed; the hero lettering needs it (see brain/STARRY_NIGHT.md)")
        t = TTFont(path); cm, hm, upm = t.getBestCmap(), t["hmtx"], t["head"].unitsPerEm
        adv = {ch: hm[cm[ord(ch)]][0] / upm for ch in "staRYNıghrnyi3.0 " if ord(ch) in cm}
        _fonts[key] = (base64.b64encode(open(path, "rb").read()).decode(), adv)
    return _fonts[key]

def font_css():
    return "<style>" + "".join(f'@font-face{{font-family:{k};src:url(data:font/ttf;base64,{_font(k)[0]})}}' for k in FONT_FILES) + "</style>"

# letter recipe: (char, font, fill) ; fill: 'w' white, 'c' candy. Mirrors the owner's draft.
LINE1 = [("s", "snbl", "w"), ("t", "snbl", "c"), ("a", "snbl", "w"), ("R", "snmk", "c"), ("R", "snmk", "c"), ("Y", "snmk", "w")]
LINE2 = [("N", "snmk", "w"), ("ı", "snbl", "c"), ("g", "snbl", "w"), ("h", "snbl", "c"), ("t", "snbl", "w")]
PALETTES = {"classic": (RED, WHITE, WHITE), "evergreen": (GREEN, WHITE, WHITE), "frost": (ICE, WHITE, WHITE),
            "gold": (GOLD, WHITE, WHITE), "rose": (PINK, WHITE, WHITE), "inverse": (RED, WHITE, RED)}

def hero(p, x, w, y, palette="classic", z=20, tilt=-3, glow=None):
    """The lettering lockup. Returns its box (x, y, w, h). Width-driven: F (the font size) is solved
    from the measured advances so the lockup is exactly `w` wide."""
    stripe, base, solid = PALETTES[palette]
    def width(line): return sum(_font(f)[1][ch] for ch, f, _ in line)
    tsize = 0.56                                              # 3.0 set on line 2 in candy marker, raised
    three_w = sum(_font('snmk')[1][c] for c in '3.0') * tsize + 0.08
    span = max(width(LINE1), width(LINE2) + 0.04 + three_w)
    F = w / span; h = 2.12 * F
    cid = p.id("candy")
    defs = (f'<pattern id="{cid}" width="{0.2*F:.1f}" height="{0.2*F:.1f}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="{0.2*F:.1f}" height="{0.2*F:.1f}" fill="{base}"/><rect width="{0.1*F:.1f}" height="{0.2*F:.1f}" fill="{stripe}"/></pattern>')
    out = ""
    def glyphs(line, base_y, x0):
        nonlocal out
        cx = x0
        for ch, f, fill in line:
            paint = f"url(#{cid})" if fill == "c" else solid if fill == "w" else fill
            size = F * (1.06 if f == "snmk" else 1.0)
            stroke = f'stroke="{paint}" stroke-width="{0.07*F:.1f}" stroke-linejoin="round" filter="url(#chalk)"' if f == "snmk" else (
                     'filter="url(#grainS)"' if fill == "c" else "")
            out += f'<text x="{cx:.1f}" y="{base_y:.1f}" font-family="{f}" font-size="{size:.1f}" fill="{paint}" {stroke}>{ch}</text>'
            if ch == "ı":                                     # the yellow star is the dot of the i
                out += f'<polygon points="{_star_pts(cx + _font(f)[1][ch]*F*0.5, base_y - 0.66*F, 0.1*F, 0.04*F)}" fill="{GOLD}"/>'
            cx += _font(f)[1][ch] * F
        return cx
    glyphs(LINE1, 0.86 * F, 0)
    end2 = glyphs(LINE2, 1.78 * F, 0.04 * F)
    out += (f'<text x="{end2 + 0.08*F:.1f}" y="{1.66*F:.1f}" font-family="snmk" font-size="{tsize*F:.1f}" fill="url(#{cid})" '
            f'stroke="url(#{cid})" stroke-width="{0.045*F:.1f}" stroke-linejoin="round" filter="url(#chalk)">3.0</text>')
    fx = f"filter:drop-shadow(0 0 22px {glow});" if glow else ""
    p.add(f'<svg data-tag="lockup" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;z-index:{z};overflow:visible;'
          f'transform:rotate({tilt}deg);{fx}" viewBox="0 0 {w} {h:.0f}"><defs>{defs}</defs>{out}</svg>', ("lockup", x, y, w, round(h)))
    return (x, y, w, round(h))

def garnish(p, box, density=1.0, palette=(RED, GOLD, GREEN, PINK), seed=0, hang=True, wire_on=True):
    """'Tons of elements' around the hero, never on it: hanging baubles above, a light wire behind the
    line gap, stars and sparkles in the margins, gifts and a candy cane at the foot."""
    x, y, w, h = box; r = random.Random(seed)
    cols = [(RED, "#9C0F22"), (GOLD, "#E08A00"), (GREEN, "#0B6B3A"), (PINK, "#B34BD8"), ("#3C6BF0", "#0E2470")]
    if hang:                                                  # baubles on strings from the top edge
        for i, fx in enumerate([0.06, 0.3, 0.55, 0.8, 0.98][:max(2, int(5 * density))]):
            bx = x + w * fx - 60; d = r.choice([110, 140, 170]); by = max(-20, y - d - r.randint(30, 140))
            p.svg(bx + d/2 - 2, -10, 4, by + 12, f'<rect width="4" height="{by+12}" fill="#BDBDC2"/>', z=5)
            c1, c2 = cols[i % len(cols)]; bauble(p, bx, by, d, c1, c2, z=6)
    if wire_on:                                               # the wire threads the line gap, behind the type
        gy = y + h * 0.46
        pts = [(x - 120, gy + 40), (x + w*0.2, gy - 50), (x + w*0.4, gy + 30), (x + w*0.6, gy + 80), (x + w*0.8, gy - 20), (x + w*1.0, gy - 60), (x + w + 140, gy + 30)]
        wire(p, pts, z=15, w=10)
        for i, t in enumerate([0.0, 0.18, 0.36, 0.54, 0.72, 0.9, 1.05]):
            c1, c2 = cols[i % len(cols)]
            bulb(p, x + w*t - 30, gy + r.randint(-40, 40), 96, c1, c2, rot=r.uniform(-35, 35), z=16)
    for _ in range(int(14 * density)):                        # sparkles and rings in the margins
        sx, sy = r.uniform(30, W - 80), r.uniform(30, p.H - 80)
        if x - 40 < sx < x + w + 40 and y - 40 < sy < y + h + 40: continue
        (sparkle if r.random() < 0.7 else ring)(p, sx, sy, r.choice([26, 36, 48, 64]))
