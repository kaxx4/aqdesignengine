"""MERRY MIRACLES SEASON 4 hamper card, LANDSCAPE v3. 7x5in, colour on photo paper, sits on top of a hamper.
Canvas 1050x750 CSS px at scale 2 = 2100x1500 px = 300 dpi. Run: PYTHONIOENCODING=utf-8 python scratchpad/gen_mm4_card_landscape.py
v3 brief (2026-12-08): number removed; email + insta in a small corner line; more Christmas elements from the Starry Night kit
(tree, snowman, candy canes, holly, gold starburst, light garland; the lavender gifts are skipped, they are not Christmas colours);
standard Christmas colours: red MIRACLES, green MERRY and frame, gold pill. Ground stays pure white to save ink.
Adaptation: Christmas red #D42426 / green #165B33 are card-local tokens (the AQ tomato is orange, which the owner rejected here)."""
import asyncio, os, sys, base64, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ED = os.path.join(os.getcwd(), "engine"); sys.path.insert(0, ED)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ED, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build")
W, H = 1050, 750
INK = core.INK; RED = "#D42426"; GREEN = "#165B33"; GOLD = core.ACCENTS[2]
KIT = os.path.join(ED, "assets", "starry_night", "kit")
def uri(n): return "data:image/png;base64," + base64.b64encode(open(os.path.join(KIT, n + ".png"), "rb").read()).decode()
from PIL import Image
els = []; P = []
def art(n, x, y, w, rot=0, z=7):
    iw, ih = Image.open(os.path.join(KIT, n + ".png")).size; h = round(w * ih / iw)
    P.append(f'<img data-tag="{n}{x}" src="{uri(n)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">')
    els.append((f"{n}{x}", x, y, w, h)); return h

async def main():
    async with B.session():
        LX, LW = 64, 560
        m = await B.measure_text([dict(text="MIRACLES", font="d", size=100, weight=900)], W, H)
        mir = LW / m[0]["text_w"] * 100 * 0.98; mer = mir * 0.93
        P.append(f'<div data-tag="frame" style="position:absolute;inset:22px;border:5px solid {GREEN};border-radius:30px;z-index:1"></div>')
        lh = 70; lw = round(lh * B.LOGO_RATIO)
        P.append(f'<img data-tag="logo" src="{core.LOGO}" style="position:absolute;left:{LX}px;top:56px;height:{lh}px;z-index:20">'); els.append(("logo", LX, 56, lw, lh))
        P.append(f'<div data-tag="eyebrow" style="position:absolute;left:{LX}px;top:150px;font-family:var(--m);font-weight:700;font-size:14px;letter-spacing:.2em;color:{INK};z-index:6">A GIFT FROM TEAM AQUATERRA</div>'); els.append(("eyebrow", LX, 150, 340, 20))
        t1 = 190
        P.append(f'<div data-tag="merry" style="position:absolute;left:{LX}px;top:{t1}px;font-family:var(--d);font-weight:900;font-size:{mer:.0f}px;line-height:.9;color:{GREEN};-webkit-text-stroke:3px {INK};paint-order:stroke fill;text-shadow:5px 6px 0 {INK};z-index:6">MERRY</div>')
        els.append(("merry", LX, t1 + 10, round(mer * 2.55), round(mer * .72)))
        t2 = t1 + round(mer * .86)
        P.append(f'<div data-tag="mir" style="position:absolute;left:{LX}px;top:{t2}px;font-family:var(--d);font-weight:900;font-size:{mir:.0f}px;line-height:.9;color:{RED};-webkit-text-stroke:3px {INK};paint-order:stroke fill;text-shadow:5px 6px 0 {INK};z-index:6">MIRACLES</div>')
        els.append(("mir", LX, t2 + 10, LW, round(mir * .72)))
        by = t2 + round(mir * .86) + 20
        P.append(f'<div data-tag="season" style="position:absolute;left:{LX+4}px;top:{by}px;width:200px;padding:8px 0;text-align:center;background:{GOLD};border:4px solid {INK};border-radius:999px;box-shadow:5px 6px 0 {INK};font-family:var(--d);font-weight:900;font-size:30px;letter-spacing:.06em;color:{INK};transform:rotate(-3deg);z-index:8">SEASON 4</div>')
        els.append(("season", LX, by - 6, 214, 66))
        # Christmas set, left-bottom: canes, starburst, holly
        art("candy_cane", 64, 500, 84, -8); art("candy_cane", 150, 516, 74, 10)
        art("starburst_gold", 268, 490, 150)
        art("holly", 438, 520, 168, -6)
        # right block: lights garland corner, message, snowman + tree
        RX, RW = 660, 330
        art("lights", 884, 36, 118, 0)
        P.append(f'<div data-tag="serif" style="position:absolute;left:{RX}px;width:{RW}px;top:150px;text-align:center;font-family:var(--s);font-style:italic;font-size:52px;line-height:1.05;color:{INK};z-index:6">wrapped<br>in <span style="color:{RED}">warmth</span></div>')
        els.append(("serif", RX + 40, 150, RW - 80, 114))
        P.append(f'<div data-tag="body" style="position:absolute;left:{RX}px;width:{RW}px;top:282px;text-align:center;font-family:var(--e);font-size:20px;line-height:1.35;text-wrap:balance;color:{INK};z-index:6">packed with care by our volunteers. may this winter feel a little softer for you.</div>')
        els.append(("body", RX, 282, RW, 82))
        art("snowman", 668, 438, 140); art("tree", 820, 410, 190)
        # corner contact, small
        P.append(f'<div data-tag="contact" style="position:absolute;left:{LX}px;bottom:44px;font-family:var(--m);font-weight:700;font-size:13px;letter-spacing:.04em;line-height:1.5;color:{INK};z-index:8">@ngo.aquaterra &nbsp;·&nbsp; www.ngoaquaterra.com<br>ngo.aquaterra@gmail.com</div>')
        els.append(("contact", LX, H - 44 - 40, 340, 40))
        html = B.page(W, H, "#fff", "".join(P), grain=False)
        tp = [("headline", INK, "#fff", 120, True), ("body", INK, "#fff", 20, False), ("contact", INK, "#fff", 13, True)]
        out = "out/merry_miracles_s4/hamper_card_7x5_landscape_v4.png"
        await B.render(html, out, W, H, elements=els, text_pairs=tp, containers=("frame",), page_bg="#fff", expect_hero=True)
        print("done", out)
asyncio.run(main())
