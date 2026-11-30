"""STARRY NIGHT IMPACT CAROUSEL v6, gift-box inspo, Disco Diwali branding with NO blue ground (black, gold dust, grain; no string lights on these slides).
User (2026-11-30): "place it [the ALL FOR CHARITY badge] on the top left corner, remove the tag from the bottom and adjust the placement of every element, make the cover slide look different from the other slides".
Content slides: badge top-left, the headline (name in white, date in gold) in the band to its right, the bow and the ribbon box below, which is taller now that the bottom handle is gone. 2x2 photo cells inside a rough red
crayon ribbon (feTurbulence displacement) with a crossing ribbon and looped bow; 3-photo slides use a wide top cell and two below. COVER is its own composition: a fan of three tilted print frames with a crayon bow
across the middle one, then a giant two-line STARRY / NIGHT title on clear ground, the subtitle in gold, the star sticker bottom-right.
No text ever touches a photo. The badge asset is semi-transparent so it sits on an opaque black tile; it carries the word LIVE and a blue wordmark, supplied as is. Facts: names and dates from the Drive folder names; no
amount, no head-count. Consent caveat: nearly every frame shows children or private residents. Run: PYTHONIOENCODING=utf-8 python scratchpad/dd_starry_impact_gift.py"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dd_starry_impact_carousel as pc
st, dd, B, cp, aq = pc.st, pc.dd, pc.B, pc.cp, pc.aq
W, H, GOLD, N = pc.W, pc.H, pc.GOLD, pc.N
OUT = os.path.join(st.ROOT, "out", "discodiwali", "starry_impact_gift")
RED = "#d1352b"
X0, X1, Y0, Y1 = 96, 984, 330, 1236
XM, YM = (X0 + X1) // 2, (Y0 + Y1) // 2
BW = 170; BH = round(BW * 1005 / 1061)                       # badge top-left
BAND_X, BAND_W = 230, 800                                    # headline band to the right of the badge


def fit(txt, cap=100, width=780, k=0.68):
    return min(cap, int(width / (len(txt) * k)))


def ground():
    g = pc.ground()
    return g.replace(f'<img data-tag="lights" src="{dd.uri("string_lights.png")}" style="position:absolute;left:160px;top:-53px;width:1045px;z-index:5">', "")


ROUGH = ('<svg width="0" height="0" style="position:absolute"><filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="7"/>'
         '<feDisplacementMap in="SourceGraphic" scale="11"/></filter></svg>')


def tline(tag, txt, left, width, top, size, weight, h, els, parts, color="#fff", ls="0", z=40):
    parts.append(f'<div data-tag="{tag}" style="position:absolute;left:{left}px;width:{width}px;top:{top}px;text-align:center;font-family:var(--d);font-weight:{weight};font-size:{size}px;line-height:1;'
                 f'text-transform:uppercase;white-space:nowrap;letter-spacing:{ls};color:{color};-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:{z}">{txt}</div>')
    els.append((tag, left + 20, top, width - 40, h))


def badge(els, parts):
    parts.append(f'<div data-tag="badge" style="position:absolute;left:30px;top:30px;width:{BW}px;height:{BH}px;background:#000;border-radius:20px;transform:rotate(-4deg);'
                 f'box-shadow:4px 6px 0 rgba(0,0,0,.6);z-index:41"><img src="{dd.uri("live_badge.png")}" style="width:100%;height:100%;display:block"></div>')
    els.append(("badge", 22, 24, BW + 16, BH + 16))


def idx_tag(idx, els, parts):
    parts.append(f'<div data-tag="idx" style="position:absolute;right:40px;top:22px;font-family:var(--d);font-weight:400;font-size:24px;letter-spacing:.2em;color:#f6dc9a;-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:41">{idx:02d} / {N:02d}</div>')
    els.append(("idx", W - 40 - 160, 22, 160, 26))


def arrow(els, parts, x=560, y=1262):
    parts.append(f'<svg data-tag="arrow" style="position:absolute;left:{x}px;top:{y}px;width:200px;height:70px;z-index:30" viewBox="0 0 200 90" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 12"><path d="M8 52C50 30 100 70 168 46"/></svg>'
                 f'<svg data-tag="arrowhead" style="position:absolute;left:{x + 135}px;top:{y + 18}px;width:46px;height:46px;z-index:30" viewBox="0 0 60 60"><path d="M6 8L50 28L14 52Z" fill="{GOLD}" transform="rotate(-8 30 30)"/></svg>')
    els.append(("arrow", x, y, 200, 70))


def sparkles(parts, pts):
    for (x, y, sz, o) in pts:
        parts.append(st.sparkle(x, y, sz, o))


def gift(idx, line1, line2, photos, layout="2x2", stat=None):
    els, parts = [], [ground(), ROUGH]
    if layout == "2x2":
        cells = [(X0, Y0, XM - X0, YM - Y0), (XM, Y0, X1 - XM, YM - Y0), (X0, YM, XM - X0, Y1 - YM), (XM, YM, X1 - XM, Y1 - YM)]
    else:
        cells = [(X0, Y0, X1 - X0, YM - Y0), (X0, YM, XM - X0, Y1 - YM), (XM, YM, X1 - XM, Y1 - YM)]
    for (key, i, fx, fy), (x, y, w, h) in zip(photos, cells):
        parts.append(f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;background:#000;z-index:12">'
                     f'<img src="{aq.uri(key, i, 1100)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div>')
    vert = f"M{XM} {Y0}V{Y1}" if layout == "2x2" else f"M{XM} {YM}V{Y1}"
    parts.append(f'<svg data-tag="frame" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:20;filter:url(#rough)" viewBox="0 0 {W} {H}" fill="none" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round">'
                 f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/><path d="{vert}M{X0} {YM}H{X1}"/>'
                 f'<path d="M{XM} {Y0}C{XM - 60} {Y0 - 40} {XM - 190} {Y0 - 110} {XM - 190} {Y0 - 40}C{XM - 190} {Y0 + 10} {XM - 80} {Y0 - 6} {XM} {Y0}"/>'
                 f'<path d="M{XM} {Y0}C{XM + 60} {Y0 - 40} {XM + 190} {Y0 - 110} {XM + 190} {Y0 - 40}C{XM + 190} {Y0 + 10} {XM + 80} {Y0 - 6} {XM} {Y0}"/>'
                 f'<path d="M{XM - 10} {Y0 - 8}L{XM - 70} {Y0 + 60}M{XM + 10} {Y0 - 8}L{XM + 70} {Y0 + 60}"/></svg>')
    # headline band to the right of the badge: name white, date gold
    s1 = fit(line1, 96)
    if line2:
        tline("l1", line1, BAND_X, BAND_W, 64, s1, 700, s1, els, parts)
        s2 = min(36, int(BAND_W * 0.95 / (len(line2.replace("&middot;", ".")) * 0.66)))
        tline("l2", line2, BAND_X, BAND_W, 64 + s1 + 12, s2, 400, s2 + 2, els, parts, GOLD, ".1em")
    else:
        tline("l1", line1, BAND_X, BAND_W, 92, s1, 700, s1, els, parts)
    if stat:                                                     # a one-line figure strip under the box, left of the swipe arrow, from the site's project pages
        parts.append(f'<div data-tag="stat" style="position:absolute;left:64px;top:1262px;width:480px;text-align:left;font-family:var(--d);font-weight:700;font-size:30px;line-height:1;text-transform:uppercase;white-space:nowrap;letter-spacing:.04em;color:#fff;-webkit-text-stroke:4px #000;paint-order:stroke fill;z-index:40">{stat}</div>'); els.append(("stat", 64, 1262, 480, 32))
    badge(els, parts)
    if idx != LAST:                                                  # the last slide has nothing to swipe to (user, 2026-11-30: "remove the arrow from the last slide")
        arrow(els, parts)
    parts.append(f'<div data-tag="star" style="position:absolute;left:880px;top:1150px;z-index:31">{cp.star(150, 10)}</div>'); els.append(("star", 880, 1150, 170, 170))
    sparkles(parts, [(240, 216, 22, .9), (1000, 226, 26, 1), (36, 262, 24, .85), (1040, 286, 18, .8)])
    return "".join(parts), els


def stats_slide(title, sub, items, photos=(("a", 12, 50, 45), ("a", 43, 50, 55), ("a", 57, 50, 45)), gold_tail=None):
    """A numbers slide in the COVER's family (user, 2026-12-01: "3rd slide looks weird": the first version had no photo, numerals touching the ribbon and labels at uneven heights): the title in the band beside the
    badge, a fan of three tilted prints with the crayon bow, then the four figures in a 2x2 on clear black below, numerals aligned across each row. Figures from the project's page (ngoaquaterra.com/projects/512)."""
    els, parts = [], [ground(), ROUGH]
    fan = [(photos[0], 40, 340, 360, 440, -8, 12), (photos[1], 680, 330, 360, 440, 8, 13), (photos[2], 360, 305, 360, 460, 1.5, 14)]
    for (key, i, fx, fy), x, y, w, h, rot, z in [(f[0], *f[1:]) for f in fan]:
        parts.append(f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#f1ead8;border:2px solid #000;transform:rotate({rot}deg);'
                     f'box-shadow:6px 8px 0 rgba(255,255,255,.12);z-index:{z}"><div data-tag="frame" style="position:absolute;left:12px;top:12px;width:{w - 24}px;height:{h - 62}px;overflow:hidden;background:#000">'
                     f'<img src="{aq.uri(key, i, 1100)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div></div>')
    bx, by = 540, 322
    parts.append(f'<svg data-tag="frame" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:30;filter:url(#rough)" viewBox="0 0 {W} {H}" fill="none" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round">'
                 f'<path d="M{bx} {by}C{bx - 60} {by - 40} {bx - 190} {by - 110} {bx - 190} {by - 40}C{bx - 190} {by + 10} {bx - 80} {by - 6} {bx} {by}"/>'
                 f'<path d="M{bx} {by}C{bx + 60} {by - 40} {bx + 190} {by - 110} {bx + 190} {by - 40}C{bx + 190} {by + 10} {bx + 80} {by - 6} {bx} {by}"/>'
                 f'<path d="M{bx - 10} {by - 8}L{bx - 80} {by + 90}M{bx + 10} {by - 8}L{bx + 80} {by + 90}"/></svg>')
    s1 = fit(title, 96)
    html_title = title.replace(gold_tail, f'<span style="color:{GOLD}">{gold_tail}</span>') if gold_tail else title   # the edition number in gold, as on the divider it replaces
    tline("l1", html_title, BAND_X, BAND_W, 64, s1, 700, s1, els, parts)
    tline("l2", sub, BAND_X, BAND_W, 64 + s1 + 12, 36, 400, 38, els, parts, GOLD, ".18em")
    # the four figures: numeral and label share one row baseline across both columns
    for k, (num, label) in enumerate(items):
        col, row = k % 2, k // 2
        left, y = 40 + col * 500, 880 + row * 190
        tline(f"n{k}", num, left, 500, y, 110, 700, 96, els, parts, GOLD)
        tline(f"c{k}", label, left, 500, y + 112, 28, 400, 62 if "<br>" in label else 30, els, parts, "#fff", ".06em")
    badge(els, parts); arrow(els, parts)
    sparkles(parts, [(250, 226, 24, .9), (1010, 240, 28, 1), (30, 300, 20, .85), (60, 830, 20, .8), (1030, 850, 22, .85), (990, 1250, 24, .9)])
    return "".join(parts), els


def cover(photos, kicker="The impact of", lines=("Starry", "Night"), sub="Where last year&rsquo;s revenue went", dy=0):
    """A different composition from the gift-box slides: a fan of three tilted prints, a crayon bow across the middle one, a giant two-line title on clear ground below."""
    els, parts = [], [ground(), ROUGH]
    fan = [(photos[0], 40, 250 + dy, 410, 520, -8, 12), (photos[1], 630, 236 + dy, 410, 520, 8, 13), (photos[2], 335, 190 + dy, 410, 540, 1.5, 14)]
    for (key, i, fx, fy), x, y, w, h, rot, z in [(f[0], *f[1:]) for f in fan]:
        parts.append(f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#f1ead8;border:2px solid #000;transform:rotate({rot}deg);'
                     f'box-shadow:6px 8px 0 rgba(255,255,255,.12);z-index:{z}"><div data-tag="frame" style="position:absolute;left:12px;top:12px;width:{w - 24}px;height:{h - 62}px;overflow:hidden;background:#000">'
                     f'<img src="{aq.uri(key, i, 1100)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div></div>')
    bx, by = 540, 205 + dy                                           # the bow ties the fan together, on top of the middle print's top edge
    parts.append(f'<svg data-tag="frame" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:30;filter:url(#rough)" viewBox="0 0 {W} {H}" fill="none" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round">'
                 f'<path d="M{bx} {by}C{bx - 60} {by - 40} {bx - 190} {by - 110} {bx - 190} {by - 40}C{bx - 190} {by + 10} {bx - 80} {by - 6} {bx} {by}"/>'
                 f'<path d="M{bx} {by}C{bx + 60} {by - 40} {bx + 190} {by - 110} {bx + 190} {by - 40}C{bx + 190} {by + 10} {bx + 80} {by - 6} {bx} {by}"/>'
                 f'<path d="M{bx - 10} {by - 8}L{bx - 80} {by + 90}M{bx + 10} {by - 8}L{bx + 80} {by + 90}"/></svg>')
    size = 200 if lines == ("Starry", "Night") else fit(max(lines, key=len), 200, 920)    # long titles shrink to the width, the default stays at the cover's 200
    step = int(size * 0.84)
    if sub:                                                      # the cover: kicker 820, title 872 / 1040, subtitle 1240
        ky, t1y = 820, 872
    else:                                                        # no subtitle (the closer): the title block sits low so its last line ends near 1230
        t1y = 1230 - int(size * 0.8) - step
        ky = t1y - 52
    tline("kicker", kicker, 0, W, ky, 40, 400, 42, els, parts, GOLD, ".34em")
    tline("t1", lines[0], 0, W, t1y, size, 700, int(size * .8), els, parts)
    tline("t2", lines[1], 0, W, t1y + step, size, 700, int(size * .8), els, parts)
    if sub:
        tline("sub", sub, 0, W, 1240, 36, 400, 38, els, parts, "#fff", ".04em")
    badge(els, parts)
    parts.append(f'<div data-tag="star" style="position:absolute;left:900px;top:92px;z-index:31">{cp.star(120, 10)}</div>'); els.append(("star", 900, 92, 140, 140))
    sparkles(parts, [(250, 90, 30, 1), (340, 40, 20, .85), (760, 70, 26, .9), (36, 250, 22, .8), (1030, 440, 20, .8), (28, 900, 22, .8), (1030, 880, 26, .9)])
    return "".join(parts), els


def divider(title, number, photos, lines=()):
    """Chapter divider built on the COVER's composition (user, 2026-11-30: "it still looks weird, make it look like the cover slide"): the same fan of three tilted prints, the crayon bow tied over the middle
    one, the star and sparkles, then the name in white and the edition number in gold stacked below in the cover's big title style. All type sits on clear ground below the prints."""
    els, parts = [], [ground(), ROUGH]
    fan = [(photos[0], 40, 250, 410, 520, -8, 12), (photos[1], 630, 236, 410, 520, 8, 13), (photos[2], 335, 190, 410, 540, 1.5, 14)]
    for (key, i, fx, fy), x, y, w, h, rot, z in [(f[0], *f[1:]) for f in fan]:
        parts.append(f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#f1ead8;border:2px solid #000;transform:rotate({rot}deg);'
                     f'box-shadow:6px 8px 0 rgba(255,255,255,.12);z-index:{z}"><div data-tag="frame" style="position:absolute;left:12px;top:12px;width:{w - 24}px;height:{h - 62}px;overflow:hidden;background:#000">'
                     f'<img src="{aq.uri(key, i, 1100)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div></div>')
    bx, by = 540, 205
    parts.append(f'<svg data-tag="frame" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:30;filter:url(#rough)" viewBox="0 0 {W} {H}" fill="none" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round">'
                 f'<path d="M{bx} {by}C{bx - 60} {by - 40} {bx - 190} {by - 110} {bx - 190} {by - 40}C{bx - 190} {by + 10} {bx - 80} {by - 6} {bx} {by}"/>'
                 f'<path d="M{bx} {by}C{bx + 60} {by - 40} {bx + 190} {by - 110} {bx + 190} {by - 40}C{bx + 190} {by + 10} {bx + 80} {by - 6} {bx} {by}"/>'
                 f'<path d="M{bx - 10} {by - 8}L{bx - 80} {by + 90}M{bx + 10} {by - 8}L{bx + 80} {by + 90}"/></svg>')
    s1 = fit(title, 200, 900)                                    # the name fills the width like the cover's STARRY / NIGHT
    ty, s2, gap = (826, 200, 14) if lines else (850, 230, 24)   # no fact lines: the plain cover-style divider as it was before the fact lines were added
    tline("title", title, 0, W, ty, s1, 700, s1, els, parts)
    ny = ty + s1 + gap
    tline("num", number, 0, W, ny, s2, 700, s2 - 40, els, parts, GOLD)
    # supported facts from the project's own page on ngoaquaterra.com (projects/512 and projects/516), read 2026-11-30; no figure is invented
    for k, (txt, col) in enumerate(lines):
        tline(f"fact{k}", txt, 0, W, ny + int(s2 * 0.82) + 34 + k * 46, 34 if k == 0 else 30, 400, 38, els, parts, col, ".06em")
    badge(els, parts)
    parts.append(f'<div data-tag="star" style="position:absolute;left:900px;top:92px;z-index:31">{cp.star(120, 10)}</div>'); els.append(("star", 900, 92, 140, 140))
    sparkles(parts, [(250, 90, 30, 1), (340, 40, 20, .85), (760, 70, 26, .9), (36, 250, 22, .8), (1030, 440, 20, .8), (28, 900, 22, .8), (1030, 880, 26, .9)])
    return "".join(parts), els


JOBS = [
    # The user's nine Instagram links (2026-11-30) are AQ's own posts and name the entries. Merry Miracles was a SERIES: 13 Dec cards (Pather Sathi), 14 Dec Sunderbans 8.0 + cards again, 15 Dec cookie distribution,
    # 17 Dec Santa masks, 20 Dec wishing tree (Amader Pradakhep), 21 Dec stories and posters (Pather Sathi). The post and the site disagree on numbering and on the Sundarbans date, so NO Day N label and NO date on the
    # camp slide. Headlines name the activity the caption describes; the gold line gives place and date from the caption (Aim Foundation from the site, /520).
    # Sundarbans 8.0 photos: the 20 frames from AQ's own post of 14 Dec 2025 (screenshots the user supplied 2026-12-01), cropped to the photo
    (2, "A medical camp", "120+ check-ups", [("sn8", 7, 50, 40), ("sn8", 2, 50, 40), ("sn8", 14, 50, 45), ("sn8", 12, 50, 40)], "2x2"),
    (3, "The camp team", "Sundarbans 8.0", [("sn8", 3, 50, 40), ("sn8", 9, 50, 40), ("sn8", 10, 50, 40), ("sn8", 19, 50, 70)], "2x2"),
    (4, "With the kids", "Sundarbans 8.0", [("sn8", 6, 50, 45), ("sn8", 4, 50, 40), ("sn8", 15, 50, 45), ("sn8", 17, 50, 50)], "2x2"),
    (5, "Making Christmas cards", "Pather Sathi &middot; 13 December 2025", [("ps13", 3, 50, 50), ("ps13", 6, 50, 50), ("ps13", 8, 50, 40), ("ps13", 13, 50, 55)], "2x2", "35 kids &middot; 4 volunteers"),
    (6, "More Christmas cards", "Pather Sathi &middot; 14 December 2025", [("ps14", 0, 50, 45), ("ps14", 2, 50, 45), ("ps14", 3, 50, 45)], "1+2", "35+ kids &middot; 5 volunteers"),
    (7, "The cookie campaign", "15 December 2025", [("c_avani", 5, 50, 45), ("c_avani", 11, 50, 45), ("c_astit", 0, 50, 45), ("c_astit", 3, 50, 40)], "2x2", "20 cookies at each stop"),
    (8, "Santa mask workshop", "Aim Foundation &middot; 17 December 2025", [("aim", 20, 50, 40), ("aim", 9, 50, 45), ("aim", 26, 50, 50), ("aim", 28, 50, 35)], "2x2", "3 kids &middot; 3 volunteers"),
    (9, "Winter camp", "Science City &middot; 19 December 2025", [("sc", 0, 50, 50), ("sc", 1, 50, 50), ("sc", 2, 50, 50), ("sc", 3, 50, 45)], "2x2", "with @vjmkolkata"),
    (9, "Science City tour", "20 December 2025", [("sc2", 0, 50, 45), ("sc2", 1, 50, 55), ("sc2", 2, 50, 35), ("sc2", 3, 50, 50)], "2x2", "400 children"),
    (9, "The wishing tree", "Amader Pradakhep &middot; 20 December 2025", [("am", 0, 50, 50), ("am", 4, 50, 60), ("am", 5, 50, 50)], "1+2", "25 kids &middot; 5 volunteers"),
    (10, "Christmas stories", "Pather Sathi &middot; 21 December 2025", [("ps21", 4, 50, 40), ("ps21", 2, 50, 40), ("ps21", 39, 50, 45), ("ps21", 6, 50, 40)], "2x2", "35 kids &middot; 5 volunteers"),
    (11, "A party, well spent", None, [("a", 21, 50, 60), ("ps13", 13, 50, 55), ("aim", 21, 50, 45), ("sn", 1, 50, 45)], "2x2"),
]

aq.SRC.update({"sn8": f"{aq.SP}/impact/sn8/src_images", "sc": f"{aq.SP}/impact/sc/src_images", "sc2": f"{aq.SP}/impact/sc2/src_images"})   # screenshots of AQ's own Instagram posts of 19 and 20 Dec 2025, cropped to the photo
CLOSER_PHOTOS = [("a", 21, 50, 60), ("sn", 1, 50, 45), ("aim", 21, 50, 45)]      # the camp team, the Starry Night party, the Santa masks
COVER_PHOTOS = [("ps13", 3, 50, 50), ("sn", 8, 50, 50), ("aim", 20, 50, 40)]      # a Merry Miracles Day 1 frame, a Starry Night party frame, a Merry Miracles 3 mask: kept-entry photos only


def sequence():
    camp = [j for j in JOBS if j[1] in ("A medical camp", "The camp team", "With the kids")]
    closer = [j for j in JOBS if j[1] == "A party, well spent"]
    folderb = [j for j in JOBS if j not in camp and j not in closer]
    # slides 2 and 3 merged (user, 2026-12-01: "mix the 2nd and 3rd slide and remove the 3rd slide"): the divider's look (name white, 8.0 gold, its river-sunset fan) on the numbers slide's layout
    return ([("cover",),
             ("stats", "Sundarbans 8.0", "by the numbers", [("120+", "medical checkups"), ("4", "qualified doctors"), ("15", "volunteers"), ("25K+", "donated medicines<br>and stationery")],
              (("sn8", 18, 50, 50), ("sn8", 1, 50, 40), ("sn8", 8, 50, 50)), "8.0")] + [("gift",) + j[1:] for j in camp]
            # the Merry Miracles chapter slide uses slide 2's layout (user, 2026-12-01: "use the layout of the 2nd slide"). Four counts, each from ONE event's own page or post and labelled with it; none is a total
            + [("stats", "Merry Miracles 2.0", "by the numbers", [("400", "children, Science City"), ("35", "kids made cards"), ("25", "kids, wishing tree"), ("20", "cookies at each stop")],
                 (("ps14", 2, 50, 45), ("aim", 9, 50, 45), ("ps13", 3, 50, 50)), "2.0")] + [("gift",) + j[1:] for j in folderb] + [("closer",)])


SEQ = sequence()
LAST = len(SEQ)


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with B.session():
        for n, item in enumerate(SEQ, 1):
            if item[0] == "cover":
                inner, els = cover(COVER_PHOTOS)
            elif item[0] == "closer":
                inner, els = cover(CLOSER_PHOTOS, "Starry Night", ("A party,", "well spent"), None, 90)
            elif item[0] == "divider":
                inner, els = divider(item[1], item[2], item[3], item[4])
            elif item[0] == "stats":
                inner, els = stats_slide(item[1], item[2], item[3], item[4], item[5])
            else:
                l1, l2, photos, layout = item[1:5]
                inner, els = gift(n, l1, l2, photos, layout, item[5] if len(item) > 5 else None)
            await B.render(B.page(W, H, "#000", inner, grain=False), os.path.join(OUT, f"slide_{n:02d}.png"), W, H, elements=els, bleed_tags=("plate",), crop_tags=("plate", "frame"), page_bg="#000")
    print("done ->", OUT, len(SEQ), "slides")
if __name__ == "__main__":
    asyncio.run(main())
