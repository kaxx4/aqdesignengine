"""STARRY NIGHT IMPACT CAROUSEL, 6 slides 1080x1350, AQ house style (cream ground, welfare = mint, NeutralFace, real photos only).
Brief (user, 2026-11-30): "make a carousel in the impact created using the revenue from starry nights last year", photos from two Drive folders, use the attached inspo.
Inspo mechanism taken (Workflow C): a 2x2 of photos whose facing edges are TORN, one line of spaced caps riding an S-curve through the gap and up the right edge, a handle at the
bottom centre, a dashed swipe arrow, a cut-out tree bottom-left and a sticker on a photo corner. Adaptations: fortune cookie -> AQ star doodle; the cut-out photo of a tree -> the engine's `tree` doodle
(real-assets-only: no stock cut-outs); the inspo's red -> the welfare department's mint (core.accent_for); text red-on-cream -> mint with a cream stroke so it survives crossing a photo.
Copy: describes the photo it sits on. NO figures: no rupee amount, no head-count, no "X children" exists in the supplied material, so none is printed. The funding link (Starry Night revenue -> these
projects) is the USER'S statement, not something the folders prove; an amount slide is the missing piece. Photo sources: Drive `1I8_xdb1O...` (62 stills, a medical camp and school visit) and
`18Aqj5ex...` (Pather Sathi 13/14/21 Dec 2025, Aim Foundation 17 Dec 2025, Amader Pradakhep 20 Dec 2025). Cover also uses a Starry Night frame from the `SN 24` folder.
Consent caveat: nearly every frame shows children; there is no consent record in the repo. Check with the partner organisations before posting.
Run: PYTHONIOENCODING=utf-8 python scratchpad/aq_starry_impact_carousel.py"""
import asyncio, base64, io, os, random, sys, importlib.util
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine"); sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); tex = load("tex")
W, H = core.SIZES["feed"]; M = 64
A = core.ACCENTS
MINT = core.accent_for("welfare")
CREAM, INK = "#F4EFE0", "#0A0A0A"
SP = "/tmp/claude-0/-home-user-aqdesignengine/d97c83e4-e42c-5d0c-953f-a1bebdeb468c/scratchpad"
SRC = {"sn": f"{SP}/starry/sn24/src_images", "a": f"{SP}/impact/a2", "ps13": f"{SP}/impact/b_ps1213/src_images", "ps21": f"{SP}/impact/b_ps1221/src_images",
       "aim": f"{SP}/impact/b_aim1217/src_images", "am": f"{SP}/impact/b_amader1220/src_images"}
OUT = "out/aq_starry_impact"
N = 6


def uri(key, i, px=1000):
    im = Image.open(os.path.join(SRC[key], f"{i:02d}.jpg")).convert("RGB"); im.thumbnail((px, px))
    b = io.BytesIO(); im.save(b, "JPEG", quality=85)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def torn(w, h, top=False, bottom=False, seed=1):
    rnd = random.Random(seed); pts = []
    for x in range(0, w + 1, 14):
        pts.append((x, 6 + rnd.random() * 22 if top else 0))
    for x in range(w, -1, -14):
        pts.append((x, h - 6 - rnd.random() * 22 if bottom else h))
    return "clip-path:polygon(" + ",".join(f"{a}px {b:.0f}px" for a, b in pts) + ");"


def cell(key, i, x, y, w, h, top, bottom, seed, fx=50, fy=50, z=10):
    # the wrapper carries the hard offset ink shadow, the child carries the jagged clip: the shadow follows the torn edge
    return (f'<div data-tag="frame" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};filter:drop-shadow(6px 7px 0 {INK})">'
            f'<div data-tag="frame" style="position:absolute;inset:0;overflow:hidden;background:#000;{torn(w, h, top, bottom, seed)}">'
            f'<img src="{uri(key, i)}" style="width:100%;height:100%;object-fit:cover;object-position:{fx}% {fy}%"></div></div>')


def doodle(kind, x, y, size, fill, rot=0, z=30):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;z-index:{z}">{dd.stamp(kind, fill, rot=rot)}</div>'


def chrome(idx, arc, arc_size=46, path=None, star=True):
    els, p = [], []
    path = path or "M 24 890 C 250 700 450 640 640 662 C 860 688 990 520 1012 118"
    p.append(f'<svg data-tag="arc" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:30" viewBox="0 0 {W} {H}"><defs><path id="ap" d="{path}"/></defs>'
             f'<text style="font-family:var(--d);font-weight:900;font-size:{arc_size}px;letter-spacing:11px;text-transform:uppercase" fill="{MINT}" stroke="{CREAM}" stroke-width="9" paint-order="stroke fill">'
             f'<textPath href="#ap" startOffset="1%" textLength="1320" lengthAdjust="spacing">{arc}</textPath></text></svg>')
    els.append(("arc", 24, 110, 990, 790))
    p.append(f'<div data-tag="handle" style="position:absolute;left:0;width:{W}px;top:1226px;text-align:center;font-family:var(--m);font-weight:700;font-size:26px;letter-spacing:.06em;color:{INK};z-index:30">@NGO.AQUATERRA</div>')
    els.append(("handle", 340, 1226, 400, 30))
    p.append(f'<div data-tag="idx" style="position:absolute;right:{M}px;top:66px;font-family:var(--m);font-weight:700;font-size:20px;letter-spacing:.14em;color:{INK};z-index:30">{idx:02d} / {N:02d}</div>')
    els.append(("idx", W - M - 120, 66, 120, 24))
    p.append(f'<svg data-tag="arrow" style="position:absolute;left:770px;top:1196;width:200px;height:90px;z-index:30" viewBox="0 0 200 90" fill="none" stroke="{MINT}" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 12"><path d="M8 52C50 30 100 70 168 46"/></svg>'
             .replace("top:1196;", "top:1190px;"))
    p.append(f'<svg data-tag="arrowhead" style="position:absolute;left:905px;top:1210px;width:56px;height:56px;z-index:30" viewBox="0 0 60 60"><path d="M6 8L50 28L14 52Z" fill="{MINT}" transform="rotate(-8 30 30)"/></svg>')
    els.append(("arrow", 770, 1190, 200, 90))
    p.append(doodle("tree", 22, 1090, 230, MINT, 0, 31)); els.append(("tree", 22, 1090, 230, 230))
    if star:
        p.append(doodle("star", 895, 1050, 110, A[2], 12, 31)); els.append(("star", 895, 1050, 130, 130))
    return "".join(p), els


def grid_slide(idx, arc, photos, arc_size=46, path=None, layout="2x2"):
    """photos: 4 x (key, i, fx, fy). Top row tears at the bottom, bottom row tears at the top, so the torn edges face the arc."""
    cw, ch = 408, 440
    if layout == "2x2":
        spots = [(112, 130, cw, ch, False, True), (560, 130, cw, ch, False, True), (112, 690, cw, ch, True, False), (560, 690, cw, ch, True, False)]
    else:                                                   # "1+2": a wide top frame and two below
        spots = [(112, 130, 856, 420, False, True), (112, 700, cw, 430, True, False), (560, 700, cw, 430, True, False)]
    cells = "".join(cell(k, i, x, y, w, h, t, b, 3 + 5 * n, fx, fy) for n, ((k, i, fx, fy), (x, y, w, h, t, b)) in enumerate(zip(photos, spots)))
    chr_, els = chrome(idx, arc, arc_size, path)
    return f'<div style="position:absolute;inset:0;{tex.paper_fibre(0.05)}z-index:1"></div>' + cells + B.logo(False, M, 56) + chr_, els


SLIDES = [
    lambda: grid_slide(1, "Starry Night became this", [("sn", 8, 50, 50), ("ps21", 2, 50, 40), ("aim", 20, 50, 45), ("a", 6, 50, 50)], 44),
    lambda: grid_slide(2, "December at Pather Sathi", [("ps21", 4, 50, 40), ("ps13", 3, 50, 50), ("ps21", 39, 50, 45), ("ps21", 6, 50, 40)], 44),
    lambda: grid_slide(3, "Santa masks at Aim Foundation", [("aim", 20, 50, 40), ("aim", 9, 50, 45), ("aim", 26, 50, 50), ("aim", 28, 50, 35)], 40),
    lambda: grid_slide(4, "Amader Pradakhep", [("am", 0, 50, 50), ("am", 4, 50, 60), ("am", 5, 50, 50)], 66, layout="1+2"),
    lambda: grid_slide(5, "And a medical camp", [("a", 6, 50, 40), ("a", 25, 50, 55), ("a", 8, 50, 50), ("a", 44, 50, 50)], 58),
    lambda: grid_slide(6, "A party, well spent", [("a", 21, 50, 60), ("ps13", 13, 50, 55), ("aim", 21, 50, 45), ("sn", 1, 50, 45)], 58),
]


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with B.session():
        for k, fn in enumerate(SLIDES, 1):
            inner, els = fn()
            html = B.page(W, H, "var(--bg)", inner, grain=False)
            await B.render(html, f"{OUT}/slide_{k:02d}.png", W, H, elements=els, page_bg="var(--bg)", crop_tags=("frame",),
                           text_pairs=[("handle", INK, "var(--bg)", 26, True), ("idx", INK, "var(--bg)", 20, True)])
    print("done")
if __name__ == "__main__":
    asyncio.run(main())
