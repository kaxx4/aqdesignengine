"""Rebuild engine/assets/meme_font/MemeFont.ttf from the owner's specimen sheet
(engine/assets/meme_font/specimen.webp, supplied 2026-12-20). The sheet shows a-z, ' . and 0-9
in white with a black outline. Each white glyph is traced to a vector outline. Missing from the
sheet and drawn by hand here: comma, hyphen, space. Uppercase maps onto the lowercase glyphs
(the face has no capitals, like the meme it comes from).
Run:  python engine/meme_font_build.py
"""
import os, numpy as np, cv2
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "meme_font", "specimen.webp")
OUT = os.path.join(HERE, "assets", "meme_font", "MemeFont.ttf")
BASE = 329          # baseline row in the sheet (bottom of the x-height letters)
S = 500 / 43.0      # font units per sheet pixel: x-height = 500
UP = 4              # trace at 4x for smooth curves
SIDE = 45           # side bearing, units

def load():
    im = np.array(Image.open(SRC).convert("RGB"))
    m = (im.min(2) > 215).astype(np.uint8)
    m[:230] = 0; m[470:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    comps = [(st[i, 0], st[i, 1], st[i, 2], st[i, 3], i) for i in range(1, n) if st[i, 4] > 25]
    return m, lab, comps

def trace(mask, x0, y0):
    """mask: 0/1 array of a glyph region whose top-left is sheet (x0,y0). Returns contours in sheet px."""
    big = cv2.resize(mask.astype(np.float32), None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), 1.6)
    bw = (big > 0.5).astype(np.uint8)
    cs, hier = cv2.findContours(bw, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for i, c in enumerate(cs):
        if cv2.contourArea(c) < 6 * UP * UP: continue
        c = cv2.approxPolyDP(c, 1.1, True)[:, 0, :].astype(float) / UP
        hole = hier[0][i][3] != -1
        out.append((c + [x0, y0], hole))
    return out

def build():
    m, lab, comps = load()
    row1 = sorted([c for c in comps if c[1] < 380 or (c[1] < 450 and False)], key=lambda c: c[0])
    row1 = [c for c in comps if c[1] < 380]
    row2 = sorted([c for c in comps if c[1] >= 380], key=lambda c: c[0])
    row1.sort(key=lambda c: c[0])
    # merge the dot into its stem for i and j (dots are the comps at y=270 with height 8)
    dots = [c for c in row1 if c[3] == 8 and c[1] == 270]
    stems = [c for c in row1 if c not in dots]
    letters = {}
    names = "abcdefghijklmnopqrstuvwxyz"
    # stems in x order; i and j are the two narrow ones at x 269 and 282
    stems.sort(key=lambda c: c[0])
    assert len(stems) == 26, len(stems)
    for ch, c in zip(names, stems):
        ids = [c[4]]
        if ch in "ij":
            ids += [d[4] for d in dots if abs(d[0] - c[0]) < 4]
        letters[ch] = ids
    row2.sort(key=lambda c: c[0])
    # row 2: ' . 1 2 3 4 5 6 7 8 9 0   (second tuple is '.', y=443)
    quote = [c for c in row2 if c[1] == 383 and c[2] <= 6][0]
    period = [c for c in row2 if c[1] == 443][0]
    digs = [c for c in row2 if c[2] > 10]
    digs.sort(key=lambda c: c[0])
    assert len(digs) == 10, len(digs)
    letters["'"] = [quote[4]]; letters["."] = [period[4]]
    for ch, c in zip("1234567890", digs): letters[ch] = [c[4]]
    glyphs = {}
    for ch, ids in letters.items():
        mask = np.isin(lab, ids).astype(np.uint8)
        ys, xs = np.where(mask)
        x0, x1, y0, y1 = xs.min() - 3, xs.max() + 4, ys.min() - 3, ys.max() + 4
        cons = trace(mask[y0:y1, x0:x1], x0, y0)
        glyphs[ch] = (cons, xs.min(), xs.max() + 1)
    return glyphs

def to_glyph(cons, left, right, base=BASE):
    pen = TTGlyphPen(None)
    for pts, hole in cons:
        P = [((x - left) * S + SIDE, (base - y) * S) for x, y in pts]
        a = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
        cw = a < 0                     # y-up: negative area = clockwise
        want_cw = not hole             # TrueType: outer clockwise, holes counter-clockwise
        if cw != want_cw: P = P[::-1]
        pen.moveTo((round(P[0][0]), round(P[0][1])))
        for p in P[1:]: pen.lineTo((round(p[0]), round(p[1])))
        pen.closePath()
    adv = round((right - left) * S + 2 * SIDE)
    return pen.glyph(), adv

def rect(x0, y0, x1, y1):
    return [(np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], float), False)]

_NAMES = {"'": "quotesingle", ".": "period", "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine"}

def main():
    g = build()
    order = [".notdef", "space"]
    table, adv = {}, {}
    pen = TTGlyphPen(None); table[".notdef"] = pen.glyph(); adv[".notdef"] = 500
    table["space"] = TTGlyphPen(None).glyph(); adv["space"] = 260
    cmap = {32: "space"}
    for ch, (cons, l, r) in g.items():
        name = _NAMES.get(ch, ch)
        table[name], adv[name] = to_glyph(cons, l, r, 451 if ch in "'.1234567890" else BASE)
        order.append(name); cmap[ord(ch)] = name
        if ch.isalpha(): cmap[ord(ch.upper())] = name
    # comma: the period's dot plus a tail
    pc, pl, pr = g["."]
    dot = pc[0][0]
    cx0, cx1 = dot[:, 0].min(), dot[:, 0].max(); cy1 = dot[:, 1].max()
    tail = np.array([[cx1 - 1.5, cy1 - 2], [cx1 + 0.5, cy1 - 2], [cx0 + 1.5, cy1 + 7], [cx0 - 0.5, cy1 + 7]], float)
    cons = list(pc) + [(tail, False)]
    table["comma"], adv["comma"] = to_glyph(cons, pl, pr, 451); order.append("comma"); cmap[44] = "comma"
    # hyphen
    table["hyphen"], adv["hyphen"] = to_glyph(rect(0, 305, 14, 311), 0, 14); order.append("hyphen"); cmap[45] = "hyphen"
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf({n: table[n] for n in order})
    fb.setupHorizontalMetrics({n: (adv[n], 0) for n in order})
    fb.setupHorizontalHeader(ascent=860, descent=-300)
    fb.setupNameTable({"familyName": "MemeFont", "styleName": "Regular"})
    fb.setupOS2(sTypoAscender=860, sTypoDescender=-300, usWinAscent=900, usWinDescent=320)
    fb.setupPost()
    fb.save(OUT)
    print("wrote", OUT, len(order), "glyphs")

if __name__ == "__main__":
    main()
