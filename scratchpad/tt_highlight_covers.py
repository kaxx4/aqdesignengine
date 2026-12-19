"""TerraThon highlight covers v2 (user, 2026-12-19): NO stickers, NO StretchPro. Black ground, the highlight's name only,
NeutralFace 900 uppercase, white, fitted large and centred inside Instagram's circle crop (centre 1080x1080 of 1080x1920).
Line breaks are chosen per name to give the largest type that fits a 720px-wide, 640px-tall box.
Run: python scratchpad/tt_highlight_covers.py -> out/collaterals/highlight_covers/NN_slug.png + _sheet_circle_preview.png
"""
import asyncio, base64, itertools, math, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
W, H = 1080, 1920
NAMES = ["Stalls at Starry Night 3.0", "Everything at Starry Night 3.0", "Merry Miracles 26", "Disco Diwali 3.0", "Disco Diwali 23",
 "Mini Fete 23", "Football Fundraiser 24", "Merry Miracles 23", "Paradox 2.0", "Disco Diwali 2.0", "Disco Diwali 1.0",
 "Basketball Fundraiser 24", "Merry Miracles", "Starry Night 1.0", "Terrathon 2.0", "Paradox 3.0", "Punjabi Night",
 "Merry Miracles 25", "Starry Night 2.0", "Why Events", "Welfare Report", "Meet The Team", "Paradox 2026", "Paradox 2023",
 "Paradox 2024", "Paradox 2025"]
font = base64.b64encode(open("engine/assets/fonts/NeutralFace-Bold.otf", "rb").read()).decode()
CSS = f"@font-face{{font-family:NF;font-weight:900;src:url(data:font/otf;base64,{font})}}*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000;width:{W}px;height:{H}px}}#t{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;display:flex;flex-direction:column;align-items:center;justify-content:center;font:900 100px/1.02 NF;color:#F5F5F5;text-transform:uppercase;text-align:center;letter-spacing:-.01em;-webkit-text-stroke:.1em #0396FF;paint-order:stroke fill;stroke-linejoin:round}}#t span{{white-space:nowrap;display:block}}"
def splits(words):
    n = len(words)
    for k in range(0, min(n, 3)):
        for cuts in itertools.combinations(range(1, n), k):
            idx = [0, *cuts, n]; yield [" ".join(words[a:b]) for a, b in zip(idx, idx[1:])]
FIT = """async ([cands, bw, bh]) => { const t = document.getElementById('t'); let best = null;
 for (const lines of cands) { t.innerHTML = lines.map(l => `<span>${l}</span>`).join(''); t.style.fontSize = '100px';
  const sp = [...t.children]; const w = Math.max(...sp.map(s => { const r = document.createRange(); r.selectNodeContents(s); return r.getBoundingClientRect().width; }));
  const h = 100 * 1.02 * lines.length; const px = Math.min(100 * bw / w, 100 * bh / h, 230);
  if (!best || px > best.px + .5) best = {px, lines}; }
 t.innerHTML = best.lines.map(l => `<span>${l}</span>`).join(''); t.style.fontSize = best.px + 'px';
 const r = document.createRange(); r.selectNodeContents(t); const b = r.getBoundingClientRect(); return {px: Math.round(best.px), lines: best.lines, box: [b.left, b.top, b.right, b.bottom]}; }"""
async def main():
    d = "out/collaterals/highlight_covers"; os.makedirs(d, exist_ok=True); bad = []
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": W, "height": H})
        await pg.set_content(f"<style>{CSS}</style><div id=t></div>"); await pg.evaluate("document.fonts.ready")
        for i, n in enumerate(NAMES, 1):
            r = await pg.evaluate(FIT, [list(splits(n.upper().split())), 740, 610])
            x0, y0, x1, y1 = r["box"]
            if max(math.hypot(x - 540, y - 960) for x in (x0, x1) for y in (y0, y1)) > 490: bad.append((n, r["box"]))
            slug = re.sub(r"[^a-z0-9]+", "_", n.lower()).strip("_")
            await pg.screenshot(path=f"{d}/{i:02d}_{slug}.png"); print(i, n, r["px"], r["lines"])
        await br.close()
    print("GATE", "clean" if not bad else bad)
    fs = sorted(f for f in os.listdir(d) if f[0].isdigit()); c, cell, pad = 6, 300, 24
    sh = Image.new("RGB", (c * (cell + pad) + pad, math.ceil(len(fs) / c) * (cell + pad) + pad), (40, 40, 40))
    for k, f in enumerate(fs):
        im = Image.open(f"{d}/{f}").convert("RGB").crop((0, 420, 1080, 1500)).resize((cell, cell), Image.LANCZOS)
        m = Image.new("L", (cell, cell), 0); ImageDraw.Draw(m).ellipse((0, 0, cell - 1, cell - 1), fill=255)
        sh.paste(im, (pad + k % c * (cell + pad), pad + k // c * (cell + pad)), m)
    sh.save(f"{d}/_sheet_circle_preview.png")
asyncio.run(main())
