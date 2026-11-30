"""STARRY NIGHT IMPACT CAROUSEL v5, the GIFT-BOX inspo (user, 2026-11-30: "use this inspo instead": a photo grid inside a rough hand-drawn ribbon with a bow, a bold headline above).
Same content as v4 (cover, one slide per Drive folder-B subfolder in date order, the medical camp, the closer), same Disco Diwali branding with NO blue (black ground, string lights, gold dust, grain), NeutralFace
type, red-copper heart and star stickers. Inspo mechanism: 2x2 photo cells divided by a crossing ribbon, an outer ribbon rectangle, a looped bow on top, a headline above the bow, small sparkles round the headline.
The ribbon is a red stroke roughened with an feTurbulence displacement so it reads as crayon (the inspo's look). Adaptations: the snowman and Santa clip-art are not used (no real asset; the format's copper heart
and star stickers take their corners); the inspo's multicolour letters become white with one gold line. Text never touches a photo: the headline sits above the bow, the handle below the box.
Slides with 3 photos (Pather Sathi 14 Dec, Amader Pradakhep) use a wide top cell and two below; the vertical ribbon then runs only between the bottom two.
Facts: only names and dates from the Drive folder names. No amount, no head-count. Consent caveat: nearly every frame shows children or private residents.
Run: PYTHONIOENCODING=utf-8 python scratchpad/dd_starry_impact_gift.py"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dd_starry_impact_carousel as pc
st, dd, B, cp, aq = pc.st, pc.dd, pc.B, pc.cp, pc.aq
W, H, GOLD, STROKE, N = pc.W, pc.H, pc.GOLD, pc.STROKE, pc.N
OUT = os.path.join(st.ROOT, "out", "discodiwali", "starry_impact_gift")
RED = "#d1352b"
X0, X1, Y0, Y1 = 96, 984, 396, 1160
XM, YM = (X0 + X1) // 2, (Y0 + Y1) // 2


def fit(txt, cap=100, width=920, k=0.68):
    return min(cap, int(width / (len(txt) * k)))


def gift(idx, line1, line2, photos, layout="2x2", kicker=False, sub=None):
    els, parts = [], [pc.ground().replace(f'<img data-tag="lights" src="{dd.uri("string_lights.png")}" style="position:absolute;left:160px;top:-53px;width:1045px;z-index:5">', ''),
                      '<svg width="0" height="0" style="position:absolute"><filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="7"/>'
                      '<feDisplacementMap in="SourceGraphic" scale="11"/></filter></svg>']
    if layout == "2x2":
        cells = [(X0, Y0, XM - X0, YM - Y0), (XM, Y0, X1 - XM, YM - Y0), (X0, YM, XM - X0, Y1 - YM), (XM, YM, X1 - XM, Y1 - YM)]
    else:
        cells = [(X0, Y0, X1 - X0, YM - Y0), (X0, YM, XM - X0, Y1 - YM), (XM, YM, X1 - XM, Y1 - YM)]
    for (key, i, fx, fy), (x, y, w, h) in zip(photos, cells):
        parts.append(f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;background:#000;z-index:12">'
                     f'<img src="{aq.uri(key, i, 1100)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div>')
    sw = 22
    vert = f"M{XM} {Y0}V{Y1}" if layout == "2x2" else f"M{XM} {YM}V{Y1}"
    parts.append(f'<svg data-tag="frame" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:20;filter:url(#rough)" viewBox="0 0 {W} {H}" fill="none" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
                 f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/><path d="{vert}M{X0} {YM}H{X1}"/>'
                 f'<path d="M{XM} {Y0}C{XM - 60} {Y0 - 40} {XM - 190} {Y0 - 110} {XM - 190} {Y0 - 40}C{XM - 190} {Y0 + 10} {XM - 80} {Y0 - 6} {XM} {Y0}"/>'
                 f'<path d="M{XM} {Y0}C{XM + 60} {Y0 - 40} {XM + 190} {Y0 - 110} {XM + 190} {Y0 - 40}C{XM + 190} {Y0 + 10} {XM + 80} {Y0 - 6} {XM} {Y0}"/>'
                 f'<path d="M{XM - 10} {Y0 - 8}L{XM - 70} {Y0 + 60}M{XM + 10} {Y0 - 8}L{XM + 70} {Y0 + 60}"/></svg>')
    def line(tag, txt, top, size, weight, h, color="#fff", ls="0"):
        parts.append(f'<div data-tag="{tag}" style="position:absolute;left:0;width:{W}px;top:{top}px;text-align:center;font-family:var(--d);font-weight:{weight};font-size:{size}px;line-height:1;'
                     f'text-transform:uppercase;white-space:nowrap;letter-spacing:{ls};color:{color};-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:40">{txt}</div>'); els.append((tag, 40, top, 1000, h))
    if kicker:                                                    # cover: small gold kicker over the big title
        line("l1", line1, 128, 42, 400, 44, GOLD, ".3em"); s2 = fit(line2, 120); line("l2", line2, 176, s2, 700, s2)
    elif line2:
        s1 = fit(line1, 100); line("l1", line1, 104, s1, 700, s1); line("l2", line2, 104 + s1 + 12, 40, 400, 42, GOLD, ".18em")
    else:
        s1 = fit(line1, 100); line("l1", line1, 150, s1, 700, s1)
    if sub:
        line("sub", sub, 1188, 38, 400, 40, "#fff", ".04em")
    # sparkles round the headline (the inspo's stars), gold, varied sizes, clear of the type
    for (x, y, sz, o) in [(34, 70, 44, 1), (100, 190, 24, .9), (958, 60, 34, 1), (990, 170, 22, .85), (22, 300, 20, .8), (1030, 300, 20, .8)]:
        parts.append(st.sparkle(x, y, sz, o))
    parts.append(f'<div data-tag="handle" style="position:absolute;left:0;width:{W}px;top:1238px;text-align:center;font-family:var(--d);font-weight:700;font-size:30px;letter-spacing:.14em;{STROKE}z-index:30">@NGO.AQUATERRA</div>')
    els.append(("handle", 340, 1238, 400, 32))
    parts.append(f'<div data-tag="idx" style="position:absolute;right:64px;top:30px;font-family:var(--d);font-weight:400;font-size:24px;letter-spacing:.2em;color:#f6dc9a;-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:41">{idx:02d} / {N:02d}</div>')
    els.append(("idx", W - 64 - 160, 30, 160, 26))
    # the ALL FOR CHARITY sticker (user, 2026-11-30): engine/assets/disco_diwali/live_badge.png on every slide, bottom-left over the box corner. The asset is SEMI-TRANSPARENT, so it
    # sits on an opaque black tile (on a photo or the red ribbon it would otherwise wash out, brand note in DISCO_DIWALI.md). It carries the word LIVE and a blue wordmark: supplied as is.
    bw = 160; bh = round(bw * 1005 / 1061)
    parts.append(f'<div data-tag="badge" style="position:absolute;left:14px;top:1030px;width:{bw}px;height:{bh}px;background:#000;border-radius:20px;transform:rotate(-6deg);'
                 f'box-shadow:4px 6px 0 rgba(0,0,0,.6);z-index:31"><img src="{dd.uri("live_badge.png")}" style="width:100%;height:100%;display:block"></div>')
    els.append(("badge", 6, 1022, bw + 16, bh + 16))
    star_x, star_y, star_s = (930, 1062, 110) if kicker else (880, 1040, 150)
    parts.append(f'<div data-tag="star" style="position:absolute;left:{star_x}px;top:{star_y}px;z-index:31">{cp.star(star_s, 10)}</div>'); els.append(("star", star_x, star_y, star_s + 20, star_s + 20))
    if not kicker:
        parts.append(f'<svg data-tag="arrow" style="position:absolute;left:770px;top:1214px;width:200px;height:80px;z-index:30" viewBox="0 0 200 90" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 12"><path d="M8 52C50 30 100 70 168 46"/></svg>'
                 f'<svg data-tag="arrowhead" style="position:absolute;left:905px;top:1232px;width:50px;height:50px;z-index:30" viewBox="0 0 60 60"><path d="M6 8L50 28L14 52Z" fill="{GOLD}" transform="rotate(-8 30 30)"/></svg>')
        els.append(("arrow", 770, 1214, 200, 80))
    return "".join(parts), els


JOBS = [
    (1, "The impact of", "Starry Night", [("sn", 8, 50, 50), ("ps21", 2, 50, 40), ("aim", 20, 50, 45), ("a", 6, 50, 50)], "2x2", True, "Where last year&rsquo;s revenue went"),
    (2, "Pather Sathi", "13 December 2025", [("ps13", 3, 50, 50), ("ps13", 6, 50, 50), ("ps13", 8, 50, 40), ("ps13", 13, 50, 55)], "2x2", False, None),
    (3, "Pather Sathi", "14 December 2025", [("ps14", 0, 50, 45), ("ps14", 2, 50, 45), ("ps14", 3, 50, 45)], "1+2", False, None),
    (4, "The Cookie Campaign", "December 2025", [("c_silver", 3, 50, 45), ("c_avani", 5, 50, 45), ("c_astit", 0, 50, 45), ("c_astit", 3, 50, 40)], "2x2", False, None),
    (5, "Aim Foundation", "17 December 2025", [("aim", 20, 50, 40), ("aim", 9, 50, 45), ("aim", 26, 50, 50), ("aim", 28, 50, 35)], "2x2", False, None),
    (6, "Amader Pradakhep", "20 December 2025", [("am", 0, 50, 50), ("am", 4, 50, 60), ("am", 5, 50, 50)], "1+2", False, None),
    (7, "Pather Sathi", "21 December 2025", [("ps21", 4, 50, 40), ("ps21", 2, 50, 40), ("ps21", 39, 50, 45), ("ps21", 6, 50, 40)], "2x2", False, None),
    (8, "And a medical camp", None, [("a", 6, 50, 40), ("a", 25, 50, 55), ("a", 8, 50, 50), ("a", 44, 50, 50)], "2x2", False, None),
    (9, "A party, well spent", None, [("a", 21, 50, 60), ("ps13", 13, 50, 55), ("aim", 21, 50, 45), ("sn", 1, 50, 45)], "2x2", False, None),
]


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with B.session():
        for (idx, l1, l2, photos, layout, kicker, sub) in JOBS:
            inner, els = gift(idx, l1, l2, photos, layout, kicker, sub)
            await B.render(B.page(W, H, "#000", inner, grain=False), os.path.join(OUT, f"slide_{idx:02d}.png"), W, H, elements=els, bleed_tags=("plate",), crop_tags=("plate", "frame"), page_bg="#000")
    print("done ->", OUT)
if __name__ == "__main__":
    asyncio.run(main())
