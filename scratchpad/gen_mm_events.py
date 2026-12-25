"""Merry Miracles drive carousels (one per drive) in the 'UNORDERED' inspo layout: a full-bleed grainy photo, a left-aligned white
type block (spaced date, one huge wide title, lowercase subtitle, a two-ended info row). Starry Night kept: lockup header, stars, pill, noise layer.
Headcount only, never names or handles. Big title is NeutralFace Bold (caps only); the lowercase subtitle is Eina SemiBold.
ADAPTATION: the inspo's '7 PM / 02 AM' row carries location (left) and volunteer headcount (right)."""
import asyncio, os, sys, html
_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")): _r = os.path.dirname(_r)
os.chdir(_r); sys.path.insert(0, os.path.join(_r, "engine"))
import sn_poster as sp
from PIL import ImageFont
_ff = sp._fontface
def _ff2():
    eina = "file://" + os.path.join(sp.FONTS, "Eina02-SemiBold.ttf")
    return _ff() + f"@font-face{{font-family:'EINA';src:url('{eina}');font-weight:600}}"
sp._fontface = _ff2
W, H = sp.SIZES["feed"]; SB = "/tmp/claude-0/s/759263268896/scratchpad/"
NFB = ImageFont.truetype(os.path.join(sp.FONTS, "NeutralFace-Bold.otf"), 100)
X0, BW = 110, 860
def fit_size(text, width, cap):
    return min(cap, width / (NFB.getlength(text) / 100) * 1.1)
def t(txt): return html.escape(txt)
def slide(src, focus, date, title, sub, left, right, dim=.5):
    date = date or ''
    ph = f"file://{src}"
    tsz = fit_size(title, BW, 150)
    parts = [
        f'<img src="{ph}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{focus};z-index:0">',
        f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.1) 22%,rgba(0,0,0,{dim}) 52%,rgba(0,0,0,.82) 100%);z-index:1"></div>',
        sp.stars(W, H), sp.title(dx=-18 * .17, dy=-50, k=.17, deco=False, z=25)]
    y = 672
    if date: parts.append(f'<div style="position:absolute;left:{X0}px;top:{y}px;width:{BW}px;z-index:12;font-family:NF;font-weight:400;font-size:66px;line-height:1;'
                 f'color:#fff;display:flex;justify-content:space-between;letter-spacing:{sp.TRACK}">' + "".join(f'<span>{d}</span>' for d in date.split()) + '</div>')
    parts.append(f'<div style="position:absolute;left:{X0 - 4}px;top:{y + 84}px;width:{BW + 8}px;z-index:12;font-family:NF;font-weight:700;font-size:{tsz:.0f}px;line-height:1;'
                 f'color:#fff;white-space:nowrap;letter-spacing:{sp.TRACK}">{t(title)}</div>')
    ty = y + 84 + tsz * 0.92 + 14
    parts.append(f'<div style="position:absolute;left:{X0}px;top:{ty:.0f}px;width:{BW}px;z-index:12;font-family:EINA;font-weight:600;font-size:46px;line-height:1.08;'
                 f'letter-spacing:-.02em;color:#fff">{t(sub)}</div>')
    nl = 1 + len(sub) // 30
    ry = 1070
    parts.append(f'<div style="position:absolute;left:{X0}px;top:{ry}px;width:{BW}px;z-index:12;font-family:NF;font-weight:400;font-size:38px;line-height:1;'
                 f'color:#fff;display:flex;justify-content:space-between;letter-spacing:.04em"><span>{t(left)}</span><span>{t(right)}</span></div>')
    parts.append(sp.footer_strip(H, W))
    return parts
def ev(key, dd, loc, n, drive, cover, stat, third, thank, s2, s3, sub1="distribution drive", folder=None, dts=None):
    d3 = dd.replace(".", " ")[:-2] if False else None
    return dict(key=key, dd=dd, loc=loc, n=n, sub1=sub1, cover=cover, stat=stat, third=third, thank=thank, s2=s2, s3=s3, folder=folder or key)
STAT = ("what went out", "shawls, socks, mufflers and essential toiletries")
BY = ("by hand", "every bundle, handed over one by one")
E = [
 dict(key="saltlake", folder="mm", dd="10 12 26", loc="SALTLAKE", n=8, sub1="distribution drive",
      photos=[(15,"50% 30%"),(13,"50% 35%"),(26,"50% 40%"),(22,"50% 40%")], s2=("what went out","shawls, socks, mufflers, blankets and essential toiletries"), s3=BY, ddshort="10.12"),
 dict(key="bangur", folder="mm2", dd="12 12 26", loc="BANGUR", n=4, sub1="distribution drive",
      photos=[(15,"50% 30%"),(10,"50% 45%"),(24,"50% 50%"),(27,"50% 45%")], s2=STAT, s3=BY, ddshort="12.12"),
 dict(key="bhawanipur", folder="mm3/bhawanipur", dd="13 12 26", loc="BHAWANIPUR", n=5, sub1="distribution drive",
      photos=[(3,"50% 40%"),(13,"50% 45%"),(14,"50% 45%"),(12,"50% 50%")], s2=STAT, s3=BY, ddshort="13.12"),
 dict(key="laketown", folder="mm3/laketown", dd="13 12 26", loc="LAKETOWN", n=5, sub1="distribution drive",
      photos=[(22,"50% 40%"),(26,"50% 40%"),(16,"50% 40%"),(36,"50% 40%")], s2=STAT, s3=BY, ddshort="13.12"),
 dict(key="pather_sathi_day1", folder="mm3/ps1", dd="19 12 26", loc="PATHER SATHI", n=4, sub1="day 1, christmas tree of wishes",
      photos=[(10,"50% 45%"),(11,"50% 50%"),(12,"50% 45%"),(9,"50% 40%")], s2=("tree of wishes","kids painted handprints on chart paper and wrote their wishes beside them"), s3=("handprints","chart paper, paints, brushes and markers"), ddshort="19.12"),
 dict(key="pather_sathi_day2", folder="mm3/ps2", dd="20 12 26", loc="PATHER SATHI", n=5, sub1="day 2, cards and carols",
      photos=[(13,"50% 50%"),(29,"50% 50%"),(41,"50% 50%"),(18,"50% 50%")], s2=("cards and carols","greeting cards, carols and chocolates as a christmas treat"), s3=("a christmas treat","the kids sang carols and got chocolates"), ddshort="20.12"),
 dict(key="old_age_home_day3", folder="mm3/oldage", dd="21 12 26", loc="SANDHYA MITRA", n=5, sub1="day 3, old age home visit",
      photos=[(29,"50% 40%"),(44,"50% 40%"),(10,"50% 40%"),(33,"50% 50%")], s2=("apples for all","shared among the residents"), s3=("quality time","spent with the residents"), ddshort="21.12"),
 dict(key="central_kolkata_22", folder="mm3/dist22", dd="22 12 26", loc="CENTRAL KOLKATA", n=2, sub1="distribution drive",
      photos=[(38,"50% 45%"),(15,"50% 55%"),(3,"50% 45%"),(28,"50% 45%")], s2=STAT, s3=("packed and ready","new market, park circus, central and moulali"), ddshort="22.12"),
 dict(key="snehaneer_day5", folder="mm3/orph", dd="23 12 26", loc="SNEHANEER HOME", n=1, sub1="day 5, orphanage visit",
      photos=[(13,"50% 50%"),(20,"50% 50%"),(22,"50% 50%"),(23,"50% 50%")], s2=("tree and gifts","decorated a christmas tree and donated it with gifts and food packets"), s3=("fun and games","played games with the kids"), ddshort="23.12"),
 dict(key="topsia_day6", folder="mm3/topsia", dd="24 12 26", loc="TOPSIA", n=3, sub1="day 6, drawing competition",
      photos=[(20,"50% 50%"),(14,"50% 50%"),(4,"50% 50%"),(23,"50% 50%")], s2=("drawing competition","for the children, followed by chocolates"), s3=("chocolates","for every child"), ddshort="24.12"),
 dict(key="shikshayatan_day4", folder="mm3/college", dd="22 12 26", loc="SHRI SHIKSHAYATAN", n=2, sub1="day 4, collab with the college",
      photos=[(15,"50% 50%"),(12,"50% 50%"),(27,"50% 50%"),(10,"50% 40%")], s2=("collab","with shri shikshayatan college"), s3=("the visit","shri shikshayatan college"), ddshort="22.12"),
]
def build(e):
    d = SB + e["folder"] + ("/src/" if e["folder"].startswith("mm3") else "/src/")
    P = [(f"{d}{i:02d}.jpg", f) for i, f in e["photos"]]
    vol = lambda n: f"{n} VOLUNTEER" + ("" if n == 1 else "S")
    to = "to our volunteer" if e["n"] == 1 else f"to our {e['n']} volunteers"
    return [
        slide(*P[0], e["dd"], "MERRY MIRACLES", e["sub1"], e["loc"], vol(e["n"])),
        slide(*P[1], "", e["s2"][0].upper(), e["s2"][1], e["loc"], ""),
        slide(*P[2], "", e["s3"][0].upper(), e["s3"][1], e["loc"], ""),
        slide(*P[3], "", "THANK YOU", to, "MERRY MIRACLES", "")]
async def main(only=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"]); pg = await br.new_page(device_scale_factor=2)
        for e in E:
            if only and e["key"] not in only: continue
            od = f"out/merry_miracles_events/{e['key']}"; os.makedirs(od, exist_ok=True); os.makedirs("out/versions/mm_events", exist_ok=True)
            for i, parts in enumerate(build(e), 1):
                hp = os.path.abspath(f"out/versions/mm_events/{e['key']}_{i}.html"); open(hp, "w", encoding="utf-8").write(sp.page(W, H, "".join(parts)))
                await pg.set_viewport_size({"width": W, "height": H}); await pg.goto("file://" + hp)
                await pg.wait_for_function("window.__ready===1"); await pg.wait_for_timeout(400)
                await pg.screenshot(path=f"{od}/{i:02d}.png", clip={"x": 0, "y": 0, "width": W, "height": H})
            print("saved", e["key"])
        await br.close()
asyncio.run(main(sys.argv[1:] or None))
