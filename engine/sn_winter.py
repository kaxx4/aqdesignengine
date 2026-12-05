"""STARRY NIGHT 3.0: the winter icon set and the DEEP background (owner, 2026-11-30).

- "generate our own set based on winter iconography", in the grainy + BLURRY look of d_pile.
- "have a deeper bg pattern as well", with last year's Starry Night 2.0 posters as reference
  (deep green-black ground, big soft spotlight glows, snow speckle with tiny trees).

Icons are drawn in a 100-unit box: one MAIN shape takes the grainy gradient plus the stipple rim and
highlight; DETAILS are flat or chalk. `halo=True` puts a blurred copy behind (d_pile's soft glow);
`blur=px` softens the whole icon for depth of field (big, near, out of focus)."""
import math, random
import starrynight as sn
from starrynight import RED, PINK, GREEN, GOLD, CREAM, WHITE, ICE, RIMS, W

ICE2, BRN1, BRN2, GB1, GB2 = "#3C6BF0", "#B87A4B", "#5A3418", "#D98A4A", "#7A3E16"
RIMS.update({"#B86A00": "#8A1A10", BRN2: "#1A0A05", "#9AA3B8": "#3A3F70", GB2: "#2A0A05", ICE2: "#0A1660", "#E08A00": "#B0101F"})
CH = 'filter="url(#chalk)" fill="none" stroke-linecap="round"'


def _flake_arms(cx=50, cy=50, R=46):
    arm = (f"M{cx-4} {cy} L{cx-6} {cy-R*0.55} L{cx-16} {cy-R*0.7} L{cx-5} {cy-R*0.72} L{cx} {cy-R} "
           f"L{cx+5} {cy-R*0.72} L{cx+16} {cy-R*0.7} L{cx+6} {cy-R*0.55} L{cx+4} {cy}Z")
    return "".join(f'<path d="{arm}" transform="rotate({k*60} {cx} {cy})" fill="FILL"/>' for k in range(6))


def _cone_scales():
    out = ""
    for y in range(22, 80, 10):
        e = abs(y - 50) * 0.12
        out += f'<path d="M{34+e} {y} Q42 {y+8} 50 {y} Q58 {y+8} {66-e} {y}" stroke="#2A140A" stroke-width="2.2" opacity=".7" {CH}/>'
    return out


GINGER = ("M50 8 C60 8 66 16 66 24 C66 30 63 34 60 36 L80 40 C88 42 88 52 80 52 L66 50 L70 76 L80 88 C84 94 76 98 72 94 "
          "L56 80 L50 82 L44 80 L28 94 C24 98 16 94 20 88 L30 76 L34 50 L20 52 C12 52 12 42 20 40 L40 36 C37 34 34 30 34 24 C34 16 40 8 50 8Z")

# kind: (main shape with FILL, default c1, c2, highlight fx, fy, details)
ICONS = {
    "bell": ('<path d="M50 14 C33 14 27 30 27 48 C27 64 20 70 14 76 L86 76 C80 70 73 64 73 48 C73 30 67 14 50 14Z" fill="FILL"/>', GOLD, "#B86A00", .38, .3,
             '<circle cx="50" cy="83" r="7" fill="#8A4A00"/><circle cx="50" cy="10" r="5" fill="none" stroke="#BDBDC2" stroke-width="3"/>'
             f'<path d="M22 70 Q50 63 78 70" stroke="#fff" stroke-width="2" opacity=".75" {CH}/>'),
    "mitten": ('<path d="M28 34 C28 16 58 14 60 30 L61 46 C68 38 82 40 80 54 C78 64 66 66 62 70 L62 80 L28 80 Z" fill="FILL"/>', RED, "#9C0F22", .35, .3,
               f'<rect x="24" y="76" width="42" height="17" rx="7" fill="{CREAM}" filter="url(#igrain)"/>'
               f'<path d="M33 48 L56 48 M33 58 L56 58" stroke="#fff" stroke-width="2.4" stroke-dasharray="3 4" {CH}/>'),
    "mug": ('<path d="M20 30 H70 V74 C70 82 64 86 56 86 H34 C26 86 20 82 20 74 Z" fill="FILL"/>', PINK, "#B34BD8", .3, .3,
            '<path d="M70 42 C90 40 90 72 70 68" stroke="#E06AA0" stroke-width="7" fill="none"/>'
            '<ellipse cx="45" cy="31" rx="25" ry="5" fill="#5A2E1E"/><rect x="36" y="25" width="8" height="7" rx="2" fill="#fff"/>'
            '<rect x="48" y="24" width="8" height="7" rx="2" fill="#fff"/>'
            f'<path d="M36 20 C30 13 42 9 36 1 M54 20 C48 13 60 9 54 1" stroke="#fff" stroke-width="2.6" {CH}/>'),
    "holly": ('<path d="M50 52 C40 36 30 40 16 30 C21 40 12 45 19 53 C28 50 36 60 50 52Z M50 52 C60 36 70 40 84 30 C79 40 88 45 81 53 C72 50 64 60 50 52Z" fill="FILL"/>',
              GREEN, "#0B6B3A", .5, .35,
              f'<circle cx="43" cy="58" r="8" fill="{RED}"/><circle cx="57" cy="58" r="8" fill="{RED}"/><circle cx="50" cy="67" r="8" fill="#C81A2E"/>'
              '<circle cx="40" cy="55" r="2.2" fill="#fff"/><circle cx="54" cy="55" r="2.2" fill="#fff"/><circle cx="47" cy="64" r="2.2" fill="#fff"/>'),
    "pinecone": ('<path d="M50 6 C70 20 76 46 70 66 C64 86 36 86 30 66 C24 46 30 20 50 6Z" fill="FILL"/>', BRN1, BRN2, .4, .3, _cone_scales()),
    "stocking": ('<path d="M36 10 H66 V52 C66 70 56 86 38 88 C22 90 14 78 20 68 C26 60 36 60 36 50 Z" fill="FILL"/>', RED, "#9C0F22", .4, .3,
                 f'<rect x="31" y="4" width="40" height="17" rx="7" fill="{CREAM}" filter="url(#igrain)"/>'
                 f'<path d="M24 70 C30 76 36 78 42 76 M46 30 L58 30 M46 40 L58 40" stroke="#fff" stroke-width="2.4" {CH}/>'),
    "snowglobe": ('<circle cx="50" cy="44" r="34" fill="FILL"/>', ICE, "#2A62C9", .35, .25,
                  f'<polygon points="50,22 62,44 56,44 66,60 34,60 44,44 38,44" fill="{GREEN}" opacity=".9"/>'
                  '<circle cx="36" cy="30" r="2" fill="#fff"/><circle cx="64" cy="34" r="2" fill="#fff"/><circle cx="58" cy="22" r="1.6" fill="#fff"/>'
                  f'<path d="M24 74 H76 L70 92 H30 Z" fill="{RED}" filter="url(#igrain)"/>'
                  f'<path d="M28 30 A26 26 0 0 1 46 16" stroke="#fff" stroke-width="3" opacity=".85" {CH}/>'),
    "skate": ('<path d="M30 10 H54 L56 50 C70 52 82 56 84 66 L84 74 H26 L28 50 Z" fill="FILL"/>', WHITE, "#9AA3B8", .35, .3,
              '<path d="M18 86 H86 C92 86 94 80 90 77" stroke="#C9CDD8" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
              '<path d="M34 74 V86 M76 74 V86" stroke="#C9CDD8" stroke-width="4"/>'
              f'<path d="M38 20 L48 26 M48 20 L38 26 M38 32 L48 38 M48 32 L38 38 M38 44 L48 50 M48 44 L38 50" stroke="{RED}" stroke-width="2.4" {CH}/>'),
    "moon": ('<path d="M60 8 A42 42 0 1 0 92 70 A34 34 0 1 1 60 8Z" fill="FILL"/>', GOLD, "#E08A00", .3, .5, ''),
    "icicles": ('<polygon points="4,8 96,8 92,15 86,52 80,15 71,15 65,38 59,15 51,15 45,72 39,15 31,15 25,46 19,15 11,15" fill="FILL"/>', ICE, ICE2, .5, .1,
                f'<path d="M4 9 Q50 2 96 9" stroke="#fff" stroke-width="4" {CH}/>'),
    "gingerbread": (f'<path d="{GINGER}" fill="FILL"/>', GB1, GB2, .4, .25,
                    '<circle cx="44" cy="22" r="2.6" fill="#fff"/><circle cx="56" cy="22" r="2.6" fill="#fff"/>'
                    f'<path d="M43 29 Q50 34 57 29 M22 46 Q26 42 30 46 M70 46 Q74 42 78 46 M38 78 Q42 74 46 78 M54 78 Q58 74 62 78" stroke="#fff" stroke-width="2.4" {CH}/>'
                    f'<circle cx="50" cy="48" r="3.2" fill="{RED}"/><circle cx="50" cy="60" r="3.2" fill="{GREEN}"/>'),
    "candle": ('<path d="M38 42 H62 V94 H38Z" fill="FILL"/>', RED, "#9C0F22", .35, .3,
               f'<path d="M50 6 C59 18 61 30 50 38 C39 30 41 18 50 6Z" fill="{GOLD}"/><path d="M50 18 C54 25 54 31 50 35 C46 31 46 25 50 18Z" fill="#fff"/>'
               f'<path d="M38 50 L62 58 M38 64 L62 72 M38 78 L62 86" stroke="#fff" stroke-width="3" opacity=".8" {CH}/>'),
    "pine": ('<polygon points="50,4 70,30 60,30 78,54 64,54 86,82 14,82 36,54 22,54 40,30 30,30" fill="FILL"/>', GREEN, "#0B6B3A", .45, .25,
             f'<rect x="44" y="81" width="12" height="14" fill="{BRN2}"/><circle cx="44" cy="40" r="3" fill="{GOLD}"/>'
             f'<circle cx="58" cy="62" r="3" fill="{RED}"/><circle cx="36" cy="70" r="3" fill="{PINK}"/><circle cx="62" cy="44" r="2.4" fill="#fff"/>'),
    "crystal": (_flake_arms(), ICE, ICE2, .5, .5, '<circle cx="50" cy="50" r="7" fill="#fff"/>'),
}
ICON_NAMES = tuple(ICONS)


def icon(p, kind, x, y, s, c1=None, c2=None, rot=0, blur=0, halo=False, z=7, op=1):
    main, d1, d2, fx, fy, details = ICONS[kind]
    c1, c2 = c1 or d1, c2 or d2
    g, a, b = p.id("ig"), p.id("ir"), p.id("ih")
    rim = RIMS.get(c2, "#1A1A60")
    body = (f'<defs><radialGradient id="{g}" cx=".5" cy=".5" r=".7" fx="{fx}" fy="{fy}"><stop offset="0" stop-color="#fff"/>'
            f'<stop offset=".3" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
            f'<radialGradient id="{a}" cx=".5" cy=".5" r=".7" fx="{fx}" fy="{fy}"><stop offset=".5" stop-color="{rim}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{rim}"/></radialGradient>'
            f'<radialGradient id="{b}" cx="{fx}" cy="{fy}" r=".35"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>')
    if halo:
        body += f'<g filter="url(#isoft)" opacity=".75">{main.replace("FILL", c1)}</g>'
    body += (f'<g filter="url(#igrain)">{main.replace("FILL", f"url(#{g})")}</g>'
             f'<g filter="url(#dots)">{main.replace("FILL", f"url(#{a})")}{main.replace("FILL", f"url(#{b})")}</g>{details}')
    tr = f"transform:rotate({rot}deg);" if rot else ""
    fl = f"filter:blur({blur}px);" if blur else ""
    p.add(f'<svg data-tag="decor" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:{z};'
          f'overflow:visible;opacity:{op};{tr}{fl}" viewBox="0 0 100 100">{body}</svg>')


def hang(p, kind, x, y, s, **kw):
    """An icon hung on a thread from the top edge."""
    p.svg(x + s / 2 - 1.5, -10, 3, y + 12, f'<rect width="3" height="{y+12}" fill="#BDBDC2" opacity=".8"/>', z=kw.get("z", 7) - 1, tag="decor")
    icon(p, kind, x, y, s, **kw)


# ── DEEP BACKGROUND: five layers, back to front ──────────────────────────────────────────────────
def deep_base(p, ground="#06130D", glow=("#1E7A4A", "#2FA866", "#B8283A"), seed=7, motif_op=0.22, clear=(540, 640, 430, 380)):
    """1 a vertical ground gradient (deep pine to black) · 2 big soft SPOTLIGHT glows (last year's look)
    · 3 a tiled field of tiny winter motifs (flake, pine, star), solid marks at low opacity, never a
    wash · 4 snowfall at three depths (fine dots, mid flakes, big out-of-focus bokeh) · 5 a dark
    clearing behind the type zone `clear=(cx, cy, rx, ry)`."""
    r = random.Random(seed); H = p.H
    p.ground = ground
    p.add(f'<div data-tag="ground" style="position:absolute;inset:0;z-index:0;background:linear-gradient(180deg,#0B2618 0%,{ground} 45%,#020604 100%)"></div>')
    blobs = ""
    for (cx, cy, rx, ry, c, o) in [(120, 140, 420, 260, glow[0], .55), (980, 300, 380, 300, glow[1], .35), (160, 1180, 520, 240, glow[1], .5),
                                   (960, 1260, 440, 220, glow[0], .5), (880, 760, 260, 200, glow[2], .22), (200, 700, 220, 180, glow[2], .14)]:
        blobs += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}"/>'
    p.add(f'<svg data-tag="pattern" style="position:absolute;inset:0;z-index:1" width="{W}" height="{H}">'
          f'<defs><filter id="spot" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter></defs>'
          f'<g filter="url(#spot)">{blobs}</g></svg>')
    tile = 120
    mot = (f'<pattern id="mot" width="{tile}" height="{tile}" patternUnits="userSpaceOnUse">'
           f'<g fill="#fff" stroke="#fff">'
           f'<polygon points="30,14 38,30 34,30 40,40 20,40 26,30 22,30" stroke="none"/>'
           f'<path d="M90 70 l0 -12 M90 70 l0 12 M90 70 l10 -6 M90 70 l-10 6 M90 70 l10 6 M90 70 l-10 -6" stroke-width="2" fill="none"/>'
           f'<polygon points="{sn._star_pts(84, 22, 6, 2.4)}" stroke="none"/><polygon points="{sn._star_pts(26, 92, 4, 1.6)}" stroke="none"/>'
           f'<circle cx="60" cy="56" r="1.8" stroke="none"/><circle cx="108" cy="104" r="1.4" stroke="none"/></g></pattern>')
    p.add(f'<svg data-tag="pattern" style="position:absolute;inset:0;z-index:2;opacity:{motif_op}" width="{W}" height="{H}">'
          f'<defs>{mot}</defs><rect width="{W}" height="{H}" fill="url(#mot)"/></svg>')
    fine = "".join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, H):.0f}" r="{r.uniform(.6, 1.8):.1f}" opacity="{r.uniform(.3, .9):.2f}"/>' for _ in range(900))
    bok = "".join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, H):.0f}" r="{r.uniform(8, 22):.0f}" opacity="{r.uniform(.12, .3):.2f}"/>' for _ in range(26))
    p.add(f'<svg data-tag="pattern" style="position:absolute;inset:0;z-index:3" width="{W}" height="{H}">'
          f'<defs><filter id="bokeh"><feGaussianBlur stdDeviation="5"/></filter></defs>'
          f'<g fill="#fff">{fine}</g><g fill="#DFF7E8" filter="url(#bokeh)">{bok}</g></svg>')
    cx, cy, rx, ry = clear
    p.add(f'<div data-tag="pattern" style="position:absolute;inset:0;z-index:3;'
          f'background:radial-gradient({rx}px {ry}px at {cx}px {cy}px,rgba(2,6,4,.78) 0%,rgba(2,6,4,.45) 55%,transparent 100%)"></div>')
