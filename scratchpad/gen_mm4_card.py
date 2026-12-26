"""MERRY MIRACLES SEASON 4 hamper card. 5x7in portrait, printed in colour on photo paper, sits on top of a gift hamper.
Canvas 750x1050 CSS px at scale 2 = 1500x2100 px = 300 dpi at 5x7in. Run: PYTHONIOENCODING=utf-8 python scratchpad/gen_mm4_card.py
Adaptations (user brief, 2026-12-08): ground is PURE WHITE (paper, no fill) not cream, to save ink; accents are small and solid.
No item list on purpose (hamper contents vary). Logo is large and centred top. Contact block carries handle, web, email, phone."""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ED = os.path.join(os.getcwd(), "engine"); sys.path.insert(0, ED)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ED, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles")
W, H = 750, 1050
A = core.ACCENTS; INK = core.INK
els = []; P = []
def dood(kind, x, y, s, c, rot=0):
    P.append(f'<div data-tag="{kind}{x}" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:7">{dd.stamp(kind, c, rot=rot)}</div>')
    els.append((f"{kind}{x}", x, y, s, s))

async def main():
    async with B.session():
        m = await B.measure_text([
            dict(text="MIRACLES", font="d", size=100, weight=900),
            dict(text="MERRY", font="d", size=100, weight=900),
            dict(text="wrapped in warmth", font="s", size=60)], W, H)
        mir = 620 / m[0]["text_w"] * 100; mer = mir * 0.93
        P.append(f'<div data-tag="frame" style="position:absolute;inset:22px;border:5px solid {INK};border-radius:30px;z-index:1"></div>')
        lh = 66; lw = round(lh * B.LOGO_RATIO); lx = (W - lw) // 2
        P.append(f'<img data-tag="logo" src="{core.LOGO}" style="position:absolute;left:{lx}px;top:64px;height:{lh}px;z-index:20">'); els.append(("logo", lx, 64, lw, lh))
        P.append(f'<div data-tag="eyebrow" style="position:absolute;left:0;width:{W}px;top:158px;text-align:center;font-family:var(--m);font-weight:700;font-size:15px;letter-spacing:.2em;color:{INK};z-index:6">A GIFT FROM TEAM AQUATERRA</div>'); els.append(("eyebrow", 190, 158, 370, 20))
        t1 = 215
        P.append(f'<div data-tag="merry" style="position:absolute;left:0;width:{W}px;top:{t1}px;text-align:center;font-family:var(--d);font-weight:900;font-size:{mer:.0f}px;line-height:.9;color:{INK};z-index:6">MERRY</div>')
        els.append(("merry", 120, t1 + 14, W - 240, round(mer * .72)))
        t2 = t1 + round(mer * .86)
        P.append(f'<div data-tag="mir" style="position:absolute;left:0;width:{W}px;top:{t2}px;text-align:center;font-family:var(--d);font-weight:900;font-size:{mir:.0f}px;line-height:.9;color:{A[3]};-webkit-text-stroke:3px {INK};paint-order:stroke fill;text-shadow:5px 6px 0 {INK};z-index:6">MIRACLES</div>')
        els.append(("mir", 65, t2 + 12, 620, round(mir * .72)))
        by = t2 + round(mir * .86) + 22
        P.append(f'<div data-tag="season" style="position:absolute;left:{W//2-110}px;top:{by}px;width:220px;padding:10px 0;text-align:center;background:{A[2]};border:4px solid {INK};border-radius:999px;box-shadow:5px 6px 0 {INK};font-family:var(--d);font-weight:900;font-size:34px;letter-spacing:.06em;color:{INK};transform:rotate(-3deg);z-index:8">SEASON 4</div>')
        els.append(("season", W//2-118, by - 6, 236, 74))
        sy = by + 112
        P.append(f'<div data-tag="serif" style="position:absolute;left:0;width:{W}px;top:{sy}px;text-align:center;font-family:var(--s);font-style:italic;font-size:46px;line-height:1.1;color:{INK};z-index:6">wrapped in <span style="color:{core.on_cream(A[3],46)}">warmth</span></div>')
        els.append(("serif", 200, sy, 350, 52))
        P.append(f'<div data-tag="body" style="position:absolute;left:130px;width:490px;top:{sy+62}px;text-align:center;font-family:var(--e);font-size:22px;line-height:1.35;color:{INK};z-index:6">packed with care by our volunteers. may this winter feel a little softer for you.</div>')
        els.append(("body", 150, sy + 62, 450, 56))
        # doodles in the free zones, mixed sizes
        dood("star", 86, by - 8, 84, A[2], 10); dood("sparkle", W - 170, by - 4, 76, A[4], 0)
        dy = sy + 150
        dood("tree", 78, dy, 104, A[1], -6); dood("heart", 214, dy + 30, 62, A[0], -10)
        dood("sparkle", 330, dy + 14, 70, A[2], 0); dood("heart", 440, dy + 30, 62, A[0], 10)
        dood("leaf", 560, dy + 24, 70, A[1], 20)
        # contact card
        cy = 800; ch = 190; cx = 70; cw = W - 140
        rows = [("INSTAGRAM", "@ngo.aquaterra"), ("WEBSITE", "www.ngoaquaterra.com"), ("EMAIL", "ngo.aquaterra@gmail.com"), ("CALL / WHATSAPP", "9266735325")]
        inner = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:7px 0;{"border-top:2px solid "+INK if i else ""}"><span style="font-family:var(--m);font-weight:700;font-size:12px;letter-spacing:.14em;color:{INK}">{a}</span><span style="font-family:var(--m);font-weight:700;font-size:21px;color:{INK}">{b}</span></div>' for i, (a, b) in enumerate(rows))
        P.append(f'<div data-tag="contact" style="position:absolute;left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px;padding:12px 26px;background:#fff;border:4px solid {INK};border-radius:22px;box-shadow:6px 7px 0 {A[4]};z-index:8">{inner}</div>')
        els.append(("contact", cx, cy, cw, ch))
        html = B.page(W, H, "#fff", "".join(P), grain=False)
        tp = [("headline", INK, "#fff", 140, True), ("body", INK, "#fff", 20, False), ("contact", INK, "#fff", 21, True)]
        out = "out/merry_miracles_s4/hamper_card_5x7_v2.png"
        await B.render(html, out, W, H, elements=els, text_pairs=tp, containers=("contact", "frame"), page_bg="#fff", expect_hero=True)
        print("done", out)
asyncio.run(main())
