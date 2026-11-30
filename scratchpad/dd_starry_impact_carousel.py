"""STARRY NIGHT IMPACT CAROUSEL in the DISCO DIWALI branding, 6 slides 1080x1350 (v2 of aq_starry_impact_carousel.py).
User (2026-11-30): "just like the inspo, i dont want pictures to be visible behind the text. use disco diwali branding".
Inspo rule taken literally: the arc text rides ONLY on clear ground. The photo grid is 760px wide (x 160..920) so a 160px margin is left either side; the text climbs the left margin, runs along the
gap between the torn rows, and rises up the right margin. `check_clear()` samples the text path and RAISES if any glyph box comes within 10px of a photo rectangle, so it cannot regress.
Branding: ink ground with the navy-gold diya plate fading to black, string lights, gold dust, grain, NeutralFace white type, red-copper metal heart and star stickers (dd_copper). No lockup, mask or
LIVE badge (another event). Copy describes the photo; no figure, no head-count (none supplied). The funding link is the user's statement. Consent caveat: nearly every frame shows children.
Run: PYTHONIOENCODING=utf-8 python scratchpad/dd_starry_impact_carousel.py"""
import asyncio, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dd_starry_throwback as st
import aq_starry_impact_carousel as aq          # photo sources, torn(), uri()  (its main() is guarded below)
_SP = aq.SP
aq.SRC.update({"ps14": f"{_SP}/impact/b_ps1214/src_images", "c_silver": f"{_SP}/impact/c_silver/src_images", "c_avani": f"{_SP}/impact/c_avani/src_images", "c_astit": f"{_SP}/impact/c_astit/src_images"})
dd, B, cp, W, H, GOLD = st.dd, st.B, st.cp, st.W, st.H, st.GOLD
OUT = os.path.join(st.ROOT, "out", "discodiwali", "starry_impact")
N = 9
CW, TOP_Y, TOP_H, BOT_Y, BOT_H, X0, X1 = 360, 110, 430, 680, 430, 130, 890
BASE = 628                                                     # arc baseline in the gap band (top photos end 540, bottom photos start 680)
PATH = f"M 58 950 C 62 780 84 {BASE} 170 {BASE} L 840 {BASE} C 980 {BASE} 1040 560 1040 150"
STROKE = "color:#fff;-webkit-text-stroke:4px #000;paint-order:stroke fill;"


def bez(p0, p1, p2, p3, n=40):
    return [tuple((1 - t) ** 3 * p0[i] + 3 * (1 - t) ** 2 * t * p1[i] + 3 * (1 - t) * t * t * p2[i] + t ** 3 * p3[i] for i in (0, 1)) for t in [k / n for k in range(n + 1)]]


def path_points():
    return (bez((58, 950), (62, 780), (84, BASE), (170, BASE)) + [(x, BASE) for x in range(170, 841, 20)]
            + bez((840, BASE), (980, BASE), (1040, 560), (1040, 150), n=80))


def check_clear(rects, glyph=34, margin=10):
    """The glyph footprint, not a circle: caps stand on the path on its LEFT-hand side of travel (text "up") and hang ~6px below it. Every sampled glyph point must stay
    `margin` px clear of every photo rect. Returns the tightest clearance; raises below `margin`."""
    pts = path_points(); worst = 1e9
    for k, (px, py) in enumerate(pts):
        a, b = pts[max(k - 1, 0)], pts[min(k + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy) or 1
        nx, ny = dy / ln, -dx / ln                              # text-up normal
        for f in (-0.15, 0, .25, .5, .75, 1.0):
            qx, qy = px + nx * glyph * f, py + ny * glyph * f
            for (x, y, w, h) in rects:
                ddx = max(x - qx, 0, qx - (x + w)); ddy = max(y - qy, 0, qy - (y + h))
                worst = min(worst, math.hypot(ddx, ddy))
    if worst < margin:
        raise SystemExit(f"ARC TEXT TOO CLOSE TO A PHOTO: clearance {worst:.0f}px < {margin}px")
    return worst


def cell(key, i, x, y, w, h, top, bottom, seed, fx, fy, z=10):
    cream = "#f1ead8"
    edge = f"drop-shadow(2px 0 0 {cream}) drop-shadow(-2px 0 0 {cream}) drop-shadow(0 2px 0 {cream}) drop-shadow(0 -2px 0 {cream})"
    return (f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};filter:{edge}">'
            f'<div data-tag="frame" style="position:absolute;inset:0;overflow:hidden;background:#000;{aq.torn(w, h, top, bottom, seed)}">'
            f'<img src="{aq.uri(key, i)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div></div>')


def slide(idx, arc, photos, size=46, layout="2x2"):
    if layout == "2x2":
        spots = [(X0, TOP_Y, CW, TOP_H, False, True), (X1 - CW, TOP_Y, CW, TOP_H, False, True), (X0, BOT_Y, CW, BOT_H, True, False), (X1 - CW, BOT_Y, CW, BOT_H, True, False)]
    else:
        spots = [(X0, TOP_Y, X1 - X0, TOP_H, False, True), (X0, BOT_Y, CW, BOT_H, True, False), (X1 - CW, BOT_Y, CW, BOT_H, True, False)]
    cells = "".join(cell(k, i, x, y, w, h, t, b, 3 + 5 * n, fx, fy) for n, ((k, i, fx, fy), (x, y, w, h, t, b)) in enumerate(zip(photos, spots)))
    clear = check_clear([(x, y, w, h) for (x, y, w, h, _, _) in spots], glyph=size * .72)
    els = []
    parts = [ground(), cells]
    parts.append(f'<svg data-tag="arc" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:30" viewBox="0 0 {W} {H}"><defs><path id="ap" d="{PATH}"/></defs>'
                 f'<text style="font-family:var(--d);font-weight:700;font-size:{size}px;letter-spacing:10px;text-transform:uppercase" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke fill">'
                 f'<textPath href="#ap" startOffset="1%" textLength="1380" lengthAdjust="spacing">{arc}</textPath></text></svg>')
    els.append(("arc", 18, 120, 1000, 860))
    parts.append(f'<div data-tag="handle" style="position:absolute;left:0;width:{W}px;top:1228px;text-align:center;font-family:var(--d);font-weight:700;font-size:30px;letter-spacing:.14em;{STROKE}z-index:30">@NGO.AQUATERRA</div>')
    els.append(("handle", 340, 1228, 400, 32))
    parts.append(f'<div data-tag="idx" style="position:absolute;right:64px;top:50px;font-family:var(--d);font-weight:400;font-size:26px;letter-spacing:.2em;color:#f6dc9a;-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:30">{idx:02d} / {N:02d}</div>')
    els.append(("idx", W - 64 - 170, 50, 170, 28))
    parts.append(f'<svg data-tag="arrow" style="position:absolute;left:770px;top:1196px;width:200px;height:90px;z-index:30" viewBox="0 0 200 90" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 12"><path d="M8 52C50 30 100 70 168 46"/></svg>'
                 f'<svg data-tag="arrowhead" style="position:absolute;left:905px;top:1216px;width:56px;height:56px;z-index:30" viewBox="0 0 60 60"><path d="M6 8L50 28L14 52Z" fill="{GOLD}" transform="rotate(-8 30 30)"/></svg>')
    els.append(("arrow", 770, 1196, 200, 90))
    parts.append(f'<div data-tag="heart" style="position:absolute;left:14px;top:1050px;z-index:31">{cp.heart(210, 8)}</div>'); els.append(("heart", 14, 1050, 210, 190))
    parts.append(f'<div data-tag="star" style="position:absolute;left:872px;top:1018px;z-index:31">{cp.star(150, 10)}</div>'); els.append(("star", 872, 1018, 150, 150))
    return "".join(parts), els, clear


def ground():
    """Disco Diwali ground with NO blue (user, 2026-11-30: "remove the blue shades"): pure black, string lights, gold dust, film grain. The navy diya plate is left out."""
    return ('<div data-tag="plate" style="position:absolute;inset:0;z-index:0;background:#000"></div>'
            f'<img data-tag="lights" src="{dd.uri("string_lights.png")}" style="position:absolute;left:160px;top:-53px;width:1045px;z-index:5">'
            f'<img data-tag="plate" src="{dd.uri("sparkles.png")}" style="position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;z-index:30;mix-blend-mode:screen;opacity:.55;pointer-events:none">'
            f'<img data-tag="plate" src="{dd.uri("grain.png")}" style="position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;z-index:31;mix-blend-mode:screen;opacity:.35;pointer-events:none">')


def polaroid(key, i, x, y, w, h, rot, z, fx=50, fy=50, pad=14, foot=48):
    return (f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#f1ead8;border:2px solid #000;transform:rotate({rot}deg);'
            f'box-shadow:6px 8px 0 rgba(255,255,255,.12);z-index:{z}"><div data-tag="frame" style="position:absolute;left:{pad - 2}px;top:{pad - 2}px;width:{w - 2 * pad}px;height:{h - pad - foot}px;overflow:hidden;background:#000">'
            f'<img src="{aq.uri(key, i, 1100)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div></div>')


def cover():
    """Slide 1. Three tilted print frames up top (the party, then two places it went), all type on clear ground BELOW them, never over a photo."""
    els, parts = [], [ground()]
    parts += [polaroid("sn", 8, 70, 190, 420, 520, -7, 12, 50, 50), polaroid("aim", 20, 590, 205, 420, 520, 7, 13, 50, 40), polaroid("ps21", 2, 330, 120, 420, 540, 2, 14, 50, 40)]
    def line(tag, txt, top, size, weight, h, ls="0"):
        parts.append(f'<div data-tag="{tag}" style="position:absolute;left:0;width:{W}px;top:{top}px;text-align:center;font-family:var(--d);font-weight:{weight};font-size:{size}px;line-height:1;'
                     f'text-transform:uppercase;white-space:nowrap;letter-spacing:{ls};{STROKE}z-index:40">{txt}</div>'); els.append((tag, 40, top, 1000, h))
    line("kicker", "The impact of", 800, 38, 400, 40, ".3em")
    line("title", "Starry Night", 850, 118, 700, 122)
    line("sub", "Where last year&rsquo;s revenue went", 996, 40, 400, 42, ".04em")
    parts.append(f'<div data-tag="gold" style="position:absolute;left:{W // 2 - 90}px;top:1062px;width:180px;height:4px;background:{GOLD};z-index:40"></div>'); els.append(("gold", W // 2 - 90, 1062, 180, 4))
    parts.append(f'<div data-tag="handle" style="position:absolute;left:0;width:{W}px;top:1228px;text-align:center;font-family:var(--d);font-weight:700;font-size:30px;letter-spacing:.14em;{STROKE}z-index:30">@NGO.AQUATERRA</div>')
    els.append(("handle", 340, 1228, 400, 32))
    parts.append(f'<div data-tag="idx" style="position:absolute;right:64px;top:50px;font-family:var(--d);font-weight:400;font-size:26px;letter-spacing:.2em;color:#f6dc9a;-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:41">01 / {N:02d}</div>')
    els.append(("idx", W - 64 - 170, 50, 170, 28))
    parts.append(f'<svg data-tag="arrow" style="position:absolute;left:770px;top:1196px;width:200px;height:90px;z-index:30" viewBox="0 0 200 90" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 12"><path d="M8 52C50 30 100 70 168 46"/></svg>'
                 f'<svg data-tag="arrowhead" style="position:absolute;left:905px;top:1216px;width:56px;height:56px;z-index:30" viewBox="0 0 60 60"><path d="M6 8L50 28L14 52Z" fill="{GOLD}" transform="rotate(-8 30 30)"/></svg>')
    els.append(("arrow", 770, 1196, 200, 90))
    parts.append(f'<div data-tag="heart" style="position:absolute;left:34px;top:1040px;z-index:31">{cp.heart(200, 8)}</div>'); els.append(("heart", 34, 1040, 200, 180))
    return "".join(parts), els, 99



SLIDES = [
    # one slide per subfolder of Drive folder B, in date order (user, 2026-11-30: "make a separate slide for every subfolder from folder B"); the Cookie Campaign folder
    # holds four sub-subfolders (Barrackpore is empty), its photos are the door-to-door hand-offs
    (2, "Pather Sathi, 13 Dec", [("ps13", 3, 50, 50), ("ps13", 6, 50, 50), ("ps13", 8, 50, 40), ("ps13", 13, 50, 55)], 44, "2x2"),
    (3, "Pather Sathi, 14 Dec", [("ps14", 0, 50, 45), ("ps14", 2, 50, 45), ("ps14", 3, 50, 45)], 44, "1+2"),
    (4, "The Cookie Campaign", [("c_silver", 3, 50, 45), ("c_avani", 5, 50, 45), ("c_astit", 0, 50, 45), ("c_astit", 3, 50, 40)], 46, "2x2"),
    (5, "Aim Foundation, 17 Dec", [("aim", 20, 50, 40), ("aim", 9, 50, 45), ("aim", 26, 50, 50), ("aim", 28, 50, 35)], 42, "2x2"),
    (6, "Amader Pradakhep, 20 Dec", [("am", 0, 50, 50), ("am", 4, 50, 60), ("am", 5, 50, 50)], 40, "1+2"),
    (7, "Pather Sathi, 21 Dec", [("ps21", 4, 50, 40), ("ps21", 2, 50, 40), ("ps21", 39, 50, 45), ("ps21", 6, 50, 40)], 44, "2x2"),
    (8, "And a medical camp", [("a", 6, 50, 40), ("a", 25, 50, 55), ("a", 8, 50, 50), ("a", 44, 50, 50)], 58, "2x2"),
    (9, "A party, well spent", [("a", 21, 50, 60), ("ps13", 13, 50, 55), ("aim", 21, 50, 45), ("sn", 1, 50, 45)], 58, "2x2"),
]


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with B.session():
        inner, els, _ = cover()
        await B.render(B.page(W, H, "#000", inner, grain=False), os.path.join(OUT, "slide_01.png"), W, H, elements=els, bleed_tags=("plate",), crop_tags=("plate", "frame"), page_bg="#000")
        print("[cover] rendered")
        for (idx, arc, photos, size, layout) in SLIDES:
            inner, els, clear = slide(idx, arc, photos, size, layout)
            print(f"[slide {idx}] arc clearance from photos: {clear:.0f}px")
            await B.render(B.page(W, H, "#000", inner, grain=False), os.path.join(OUT, f"slide_{idx:02d}.png"), W, H, elements=els, bleed_tags=("plate",), crop_tags=("plate", "frame"), page_bg="#000")
    print("done ->", OUT)
if __name__ == "__main__":
    asyncio.run(main())
