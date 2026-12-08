"""MERRY MIRACLES SEASON 4 hamper card, LANDSCAPE. 7x5in, colour on photo paper, sits on top of a hamper.
Canvas 1050x750 CSS px at scale 2 = 2100x1500 px = 300 dpi. Run: PYTHONIOENCODING=utf-8 python scratchpad/gen_mm4_card_landscape.py
Adaptations (user brief): pure white ground to save ink; no item list (contents vary); logo large; contact strip with handle, web, email, phone."""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ED = os.path.join(os.getcwd(), "engine"); sys.path.insert(0, ED)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ED, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles")
W, H = 1050, 750
A = core.ACCENTS; INK = core.INK
els = []; P = []
def dood(kind, x, y, s, c, rot=0):
    P.append(f'<div data-tag="{kind}{x}" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:7">{dd.stamp(kind, c, rot=rot)}</div>')
    els.append((f"{kind}{x}", x, y, s, s))

async def main():
    async with B.session():
        LX, LW = 64, 540                      # left block
        m = await B.measure_text([dict(text="MIRACLES", font="d", size=100, weight=900)], W, H)
        mir = LW / m[0]["text_w"] * 100 * 0.98; mer = mir * 0.93
        P.append(f'<div data-tag="frame" style="position:absolute;inset:22px;border:5px solid {INK};border-radius:30px;z-index:1"></div>')
        lh = 70; lw = round(lh * B.LOGO_RATIO)
        P.append(f'<img data-tag="logo" src="{core.LOGO}" style="position:absolute;left:{LX}px;top:56px;height:{lh}px;z-index:20">'); els.append(("logo", LX, 56, lw, lh))
        P.append(f'<div data-tag="eyebrow" style="position:absolute;left:{LX}px;top:150px;font-family:var(--m);font-weight:700;font-size:14px;letter-spacing:.2em;color:{INK};z-index:6">A GIFT FROM TEAM AQUATERRA</div>'); els.append(("eyebrow", LX, 150, 340, 20))
        t1 = 190
        P.append(f'<div data-tag="merry" style="position:absolute;left:{LX}px;top:{t1}px;font-family:var(--d);font-weight:900;font-size:{mer:.0f}px;line-height:.9;color:{INK};z-index:6">MERRY</div>')
        els.append(("merry", LX, t1 + 10, round(mer * 2.55), round(mer * .72)))
        t2 = t1 + round(mer * .86)
        P.append(f'<div data-tag="mir" style="position:absolute;left:{LX}px;top:{t2}px;font-family:var(--d);font-weight:900;font-size:{mir:.0f}px;line-height:.9;color:{A[3]};-webkit-text-stroke:3px {INK};paint-order:stroke fill;text-shadow:5px 6px 0 {INK};z-index:6">MIRACLES</div>')
        els.append(("mir", LX, t2 + 10, LW, round(mir * .72)))
        by = t2 + round(mir * .86) + 18
        P.append(f'<div data-tag="season" style="position:absolute;left:{LX+4}px;top:{by}px;width:200px;padding:8px 0;text-align:center;background:{A[2]};border:4px solid {INK};border-radius:999px;box-shadow:5px 6px 0 {INK};font-family:var(--d);font-weight:900;font-size:30px;letter-spacing:.06em;color:{INK};transform:rotate(-3deg);z-index:8">SEASON 4</div>')
        els.append(("season", LX, by - 6, 214, 66))
        # right block
        RX, RW = 650, 340
        P.append(f'<div data-tag="serif" style="position:absolute;left:{RX}px;width:{RW}px;top:150px;text-align:center;font-family:var(--s);font-style:italic;font-size:52px;line-height:1.05;color:{INK};z-index:6">wrapped<br>in <span style="color:{core.on_cream(A[3],52)}">warmth</span></div>')
        els.append(("serif", RX + 40, 150, RW - 80, 114))
        P.append(f'<div data-tag="body" style="position:absolute;left:{RX}px;width:{RW}px;top:288px;text-align:center;font-family:var(--e);font-size:20px;line-height:1.35;text-wrap:balance;color:{INK};z-index:6">packed with care by our volunteers. may this winter feel a little softer for you.</div>')
        els.append(("body", RX, 288, RW, 82))
        dood("tree", RX + 6, 56, 84, A[1], -6); dood("star", RX + 130, 48, 66, A[2], 10); dood("heart", RX + 236, 62, 54, A[0], 10)
        dood("sparkle", RX + 270, 386, 54, A[4], 0); dood("heart", RX + 20, 396, 48, A[0], -10); dood("leaf", RX + 150, 394, 52, A[1], 20)
        # contact strip, 2x2
        cx, cy, cw, ch = 64, 506, W - 128, 178
        rows = [("INSTAGRAM", "@ngo.aquaterra"), ("WEBSITE", "www.ngoaquaterra.com"), ("EMAIL", "ngo.aquaterra@gmail.com"), ("CALL / WHATSAPP", "9266735325")]
        cell = lambda a, b, bd: f'<div style="padding:{"14px 24px" };{bd}"><div style="font-family:var(--m);font-weight:700;font-size:12px;letter-spacing:.14em;color:{INK}">{a}</div><div style="font-family:var(--m);font-weight:700;font-size:26px;margin-top:6px;color:{INK}">{b}</div></div>'
        bds = ["border-bottom:2px solid " + INK + ";border-right:2px solid " + INK, "border-bottom:2px solid " + INK, "border-right:2px solid " + INK, ""]
        inner = "".join(cell(a, b, bds[i]) for i, (a, b) in enumerate(rows))
        P.append(f'<div data-tag="contact" style="position:absolute;left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;background:#fff;border:4px solid {INK};border-radius:22px;box-shadow:6px 7px 0 {A[4]};z-index:8;overflow:hidden">{inner}</div>')
        els.append(("contact", cx, cy, cw, ch))
        html = B.page(W, H, "#fff", "".join(P), grain=False)
        tp = [("headline", INK, "#fff", 120, True), ("body", INK, "#fff", 20, False), ("contact", INK, "#fff", 26, True)]
        out = "out/merry_miracles_s4/hamper_card_7x5_landscape_v2.png"
        await B.render(html, out, W, H, elements=els, text_pairs=tp, containers=("contact", "frame"), page_bg="#fff", expect_hero=True)
        print("done", out)
asyncio.run(main())
