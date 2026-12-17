"""Merry Miracles 2026 Day 1 carousel from the 'dublon' inspo: a flat cobalt panel floating over the SAME photo blown up full-bleed,
an egg-shaped photo window, small bold caps top-left, a stacked caps block bottom-left beside one big lowercase word, a spaced-caps
collab line + logo. Kept from Starry Night: the owner's lockup as header (as exported, scaled), stars, glow sparkles, gold starburst, the
difference-blend noise layer. Real drive photos only; no volunteer names (headcount only).
ADAPTATIONS: big lowercase word is Eina SemiBold (NeutralFace is caps-only); the inspo's 'in collaboration with' line carries the
cause line 'YOUR TICKET SUPPORTS CHILDREN'S EDUCATION AND WELFARE' + the AQUATERRA mark (kit/footer_aq.png)."""
import asyncio, os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "card"   # card | nocard | nolights
_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")): _r = os.path.dirname(_r)
os.chdir(_r); sys.path.insert(0, os.path.join(_r, "engine"))
import sn_poster as sp
_ff = sp._fontface
def _ff2():
    eina = "file://" + os.path.join(sp.FONTS, "Eina02-SemiBold.ttf")
    return _ff() + f"@font-face{{font-family:'EINA';src:url('{eina}');font-weight:600}}"
sp._fontface = _ff2
W, H = sp.SIZES["feed"]; SRC = "/tmp/claude-0/s/759263268896/scratchpad/mm/src/"
def spark(x, y, sz, col, rot=0, z=14):
    return (f'<svg style="position:absolute;left:{x - sz / 2:.0f}px;top:{y - sz / 2:.0f}px;z-index:{z};transform:rotate({rot}deg);'
            f'filter:drop-shadow(0 0 {sz * .35:.0f}px {col})" width="{sz}" height="{sz}" viewBox="0 0 24 24">'
            f'<path d="M12 0C12.9 7.4 16.6 11.1 24 12 16.6 12.9 12.9 16.6 12 24 11.1 16.6 7.4 12.9 0 12 7.4 11.1 11.1 7.4 12 0Z" fill="{col}"/></svg>')
COBALT = sp.RED; CREAM = "#FFFFFF"
PX, PY, PW, PH = 99, 135, 882, 1050          # the panel (inspo: ~12-88% wide, 10-92% tall)
OX, OY, OW, OH = (160, 300, 760, 615) if MODE != 'nocard' else (205, 372, 670, 520)          # the egg window
def lines(txt_lines, x, y, size, lh=1.04, weight=700, color=CREAM, align="left", w=None, extra=""):
    t = "<br>".join(l for l in txt_lines)
    wid = f"width:{w}px;" if w else ""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;{wid}font-family:NF;font-weight:{weight};font-size:{size}px;line-height:{lh};'
            f'letter-spacing:{sp.TRACK};color:{color};text-align:{align};z-index:12;white-space:nowrap;{extra}">{t}</div>')
def slide(photo, focus, top, stack, big, bgfocus="50% 50%", seed=1, bsize=100, zoom=1, zorg="50% 50%"):
    ph = f"file://{SRC}{photo:02d}.jpg"
    parts = [
        f'<img src="{ph}" style="position:absolute;left:-40px;top:-40px;width:{W + 80}px;height:{H + 80}px;object-fit:cover;object-position:{bgfocus};filter:blur(3px) saturate(.5) brightness({.35 if MODE != 'nocard' else .18});z-index:0">',
        f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 85%,rgba(0,0,0,.4) 100%);z-index:1"></div>',
        sp.stars(W, H), ("<div style=\"position:absolute;inset:0;z-index:2\">" + sp.lights_top(W, center=False) + "</div>") if MODE != "nolights" else "",
        f'<div style="position:absolute;left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;background:{COBALT if MODE != "nocard" else "transparent"};z-index:3;box-shadow:{"0 14px 40px rgba(0,0,0,.35)" if MODE != "nocard" else "none"}"></div>',
        f'<div style="position:absolute;left:{OX}px;top:{OY}px;width:{OW}px;height:{OH}px;z-index:4;overflow:hidden;border-radius:50% 50% 47% 53% / 44% 46% 54% 56%;{'box-shadow:0 0 0 6px #F0C04A;' if MODE == 'nocard' else ''}">'
        f'<img src="{ph}" style="width:100%;height:100%;object-fit:cover;object-position:{focus};display:block;transform:scale({zoom});transform-origin:{zorg}"></div>',
        sp.title(dx=-18 * .15, dy=-57, k=.15, deco=False, z=25),
        lines(top, 150, 165, 46 if MODE != 'nocard' else 60, lh=1.02),
        lines(stack, 150, 1050 - len(stack) * 41, 40, lh=1.02),
        f'<div style="position:absolute;left:150px;top:1065px;font-family:NF;font-weight:900;font-size:{bsize}px;line-height:.98;letter-spacing:{sp.TRACK};color:{CREAM};text-align:left;z-index:12;white-space:nowrap">{"<br>".join(l for l in big)}</div>',
        sp.footer_strip(H, W),
        spark(70, 330, 34, "#FFFFFF"), spark(1015, 700, 28, "#FFE27A"), spark(60, 1010, 24, "#FFE27A"), spark(1020, 1285, 40, "#FFFFFF"),
        sp.img("starburst_gold.png", 842, 215, w=110, z=13)]
    return parts
S = [
    slide(15, "50% 22%", ["10TH DECEMBER 2026", "DISTRIBUTION DRIVE", "SALTLAKE"], ["AQUATERRA", "PRESENTS:", "DAY 1"], ["MERRY MIRACLES"], bsize=80),
    slide(13, "50% 30%", ["WHAT WENT OUT", "10TH DECEMBER", "SALTLAKE"], ["SHAWLS, SOCKS,", "MUFFLERS, BLANKETS", "AND ESSENTIAL"], ["TOILETRIES"], seed=2),
    slide(36, "50% 70%", ["MERRY MIRACLES", "DAY 1", "SALTLAKE"], ["EVERY BUNDLE,", "MADE UP", "BEFORE IT WENT OUT"], ["BY HAND"], seed=3, zoom=1.55, zorg="50% 62%"),
    slide(26, "50% 42%", ["10TH DECEMBER 2026", "ONE EVENING IN", "SALTLAKE"], ["DISTRIBUTION DRIVE", "MERRY MIRACLES", "DAY 1"], ["8 VOLUNTEERS"], seed=4),
    slide(22, "50% 38%", ["THANK YOU", "TO OUR", "8 VOLUNTEERS"], ["MERRY MIRACLES", "DAY 1", "10TH DECEMBER"], ["THANK YOU"], seed=5)]
async def main():
    from playwright.async_api import async_playwright
    od = "out/merry_miracles_day1_carousel_sn_panel" + {"card": "", "nocard": "_nocard", "nolights": "_nolights"}[MODE]; os.makedirs(od, exist_ok=True); os.makedirs("out/versions/mm_day1", exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"]); pg = await br.new_page(device_scale_factor=2)
        for i, parts in enumerate(S, 1):
            hp = os.path.abspath(f"out/versions/mm_day1/snpanel_{i}.html"); open(hp, "w", encoding="utf-8").write(sp.page(W, H, "".join(parts)))
            await pg.set_viewport_size({"width": W, "height": H}); await pg.goto("file://" + hp)
            await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{od}/{i:02d}.png", clip={"x": 0, "y": 0, "width": W, "height": H}); print("saved", i)
        await br.close()
asyncio.run(main())
