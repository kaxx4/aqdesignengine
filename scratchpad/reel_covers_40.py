"""40 reel covers (1080x1920): 40 different DSLR frames, each full bleed, one copper sticker in each EXTREME corner, no text or branding.
Photos: a Drive folder's DSLR set, chosen by LOOKING for variety (subject, colour, framing; at most 3 DJ and 2 hug shots). Source frames are only 1620x1080, so a 9:16 crop is upscaled ~1.8x (Lanczos + light unsharp).
Per photo, the crop window is chosen by edge-energy x saturation with a centre prior (a heuristic, verified on the contact sheets).
Stickers: 4 of the 5 copper stickers per cover, the omitted one and the corner order rotating so neighbours never share a layout.
CONSENT: many frames show apparent minors; there is no consent record (brain/DISCO_DIWALI.md). Check before posting.
Usage: python scratchpad/reel_covers_40.py <dir with <id>.jpg> <pick.txt> <outdir>  (FOCUS overrides below are x%% per file id)"""
import asyncio, base64, importlib.util, io, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ED = os.path.join(ROOT, "engine"); sys.path.insert(0, ED)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ED, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
B = load("build")
W, H = 1080, 1920; EDGE = 14
SRC, PICK, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
START = int(os.environ.get("START", 0))   # continue numbering (and the sticker rotation) after an earlier batch
FOCUS = {"1HVOew4lSvVpYXr1cWQOQMhRo2sAjyx9E": (44.0, 50.0)}   # id -> (x%, y%) overrides, set after looking at the contact sheets (the boy sat left of the auto window)
STK = ["heart", "star", "diya", "calendar", "pin"]; SZ = {"heart": 330, "star": 270, "diya": 320, "calendar": 290, "pin": 230}
def png_uri(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
_cache = {}
def sticker(name):
    if name not in _cache:
        im = Image.open(os.path.join(ROOT, "sample_outputs", "disco_diwali_stickers", f"copper_{name}.png")).convert("RGBA")
        w = SZ[name]; h = round(im.height * w / im.width)
        _cache[name] = (png_uri(im.resize((700, round(im.height * 700 / im.width)), Image.LANCZOS)), w, h)
    return _cache[name]
def focus(path):
    im = Image.open(path).convert("RGB"); w, h = im.size
    t = im.resize((w // 4, h // 4)); a = np.asarray(t.convert("L"), dtype=float); sat = np.asarray(t.convert("HSV"), dtype=float)[:, :, 1] / 255
    gy, gx = np.gradient(a); e = np.hypot(gx, gy) * (0.4 + sat)
    th, tw = e.shape; win = int(th * W / H)
    if win >= tw: return 50.0, 50.0
    col = e.sum(0); cs = np.concatenate([[0], np.cumsum(col)]); best, bx = -1, 0
    for x in range(0, tw - win + 1):
        centre = x + win / 2; prior = np.exp(-((centre - tw / 2) / (tw * 0.42)) ** 2)
        s = (cs[x + win] - cs[x]) * (0.6 + 0.4 * prior)
        if s > best: best, bx = s, x
    return 100.0 * bx / (tw - win), 50.0
def photo_uri(path):
    im = Image.open(path).convert("RGB"); sc = max(W / im.width, H / im.height) * 1.0
    big = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    b = io.BytesIO(); big.save(b, "JPEG", quality=90); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
def cover(i, pid):
    path = os.path.join(SRC, pid + ".jpg"); fx, fy = FOCUS.get(pid, focus(path))
    ph = (f'<img data-tag="photo" src="{photo_uri(path)}" style="position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;object-position:{fx:.1f}% {fy:.1f}%;'
          f'filter:contrast(1.05) saturate(1.05) brightness(1.04)">')
    omit = i % 5; use = [s for k, s in enumerate(STK) if k != omit]
    r = (i // 5) % 4; use = use[r:] + use[:r]            # corner order rotates too
    html, els = "", []
    for pos, name in zip(("tl", "tr", "bl", "br"), use):
        u, w, h = sticker(name); x = EDGE if pos[1] == "l" else W - EDGE - w; y = EDGE if pos[0] == "t" else H - EDGE - h
        html += f'<img data-tag="s_{pos}" src="{u}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;z-index:20;filter:drop-shadow(0 12px 18px rgba(0,0,0,.6))">'
        els.append((f"s_{pos}", x, y, w, h))
    return ph + html, els
async def main():
    ids = open(PICK).read().split(); os.makedirs(OUT, exist_ok=True); tmp = os.path.join(OUT, "_png"); os.makedirs(tmp, exist_ok=True)
    async with B.session():
        for i, pid in enumerate(ids, START):
            inner, els = cover(i, pid); p = os.path.join(tmp, f"{i + 1:02d}.png")
            await B.render(B.page(W, H, "#000", inner, grain=False), p, W, H, elements=els, bleed_tags=("photo",), crop_tags=("photo",), page_bg="#000")
            Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(OUT, f"cover_{i + 1:02d}.jpg"), quality=90)
    for s in range(0, len(ids), 10):
        sh = Image.new("RGB", (5 * 300, 2 * 540), (30, 30, 30)); dr = ImageDraw.Draw(sh)
        for k in range(10):
            if s + k >= len(ids): break
            n = START + s + k + 1
            im = Image.open(os.path.join(OUT, f"cover_{n:02d}.jpg")).resize((290, 516)); x, y = (k % 5) * 300 + 5, (k // 5) * 540 + 5
            sh.paste(im, (x, y)); dr.rectangle((x, y, x + 30, y + 18), fill=(0, 0, 0)); dr.text((x + 3, y + 3), str(n), fill=(255, 255, 0))
        sh.save(os.path.join(tmp, f"sheet_{START // 10 + s // 10}.jpg" if START == 0 else f"sheet_from{START + 1}.jpg"), quality=85)
    print("done ->", OUT)
asyncio.run(main())
