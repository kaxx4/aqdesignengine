"""Shikshaq, Happy New Year 2027: feed + story. Mechanism: the date you get wrong every January.
A giant 2026 on a ruled answer sheet, the last digit crossed out in pen and a 7 written beside it.
Run:  PYTHONIOENCODING=utf-8 python scratchpad/shik_newyear_2027.py"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk

L1, L2 = "You will write 2026", "at least once this week."
PAY, SUB = "Happy new year.", "Cross it out. Write 7. Carry on."
errs, _ = sk.copy_gate([L1, L2, PAY, SUB, "Date", "1 January"], extra_ok=("7", "1"))
assert not errs, errs
PEN = "#D74242"                       # the clock character's red, already in CHAR_PALETTE


def sheet(w, h, top, fs, year_y):
    """Ruled sheet: year baseline sits on a rule. Year is set in measured-width Archivo."""
    step = 92
    base = year_y + fs * .70
    first = base % step
    rules = "".join(f'<div style="position:absolute;left:0;right:0;top:{first + i * step:.0f}px;height:3px;background:var(--hair,#E7DFD5)"></div>'
                    for i in range(int(h // step) + 1) if first + i * step > top and first + i * step < h - 50)
    return rules, base


def build(W, H, split, story=False):
    pad = 64
    pw = W - 48
    t0 = 200 if story else 52         # stories: the profile bar covers the top
    hs = 88
    fs = 318
    yy = t0 + (500 if story else 440)
    rules, base = sheet(pw, split, t0 + 320, fs, yy)
    six = '<span id="six" style="color:#B9B0A6">6</span>'
    year = (f'<div data-lowcontrast style="position:absolute;left:{pad - 14}px;top:{yy - fs * .135:.0f}px;font-family:Archivo;font-weight:800;'
            f'font-size:{fs}px;line-height:1;letter-spacing:-.05em;white-space:nowrap">202{six}</div>')
    x6, w6 = YX
    cap = fs * .70
    # pen strokes: two quick slashes through the 6, then the 7
    top6 = base - cap
    sx = x6 + w6 + 52
    pen = (f'<svg data-deco style="position:absolute;left:0;top:0;overflow:visible" width="{pw}" height="{split}" fill="none" stroke="{PEN}" '
           f'stroke-width="20" stroke-linecap="round" stroke-linejoin="round">'
           f'<path d="M{x6 + 6} {base - 40} C{x6 + w6 * .3} {base - cap * .42} {x6 + w6 * .62} {base - cap * .7} {x6 + w6 + 8} {top6 + 10}"/>'
           f'<path d="M{x6 + 20} {base - 2} C{x6 + w6 * .45} {base - cap * .32} {x6 + w6 * .8} {base - cap * .55} {x6 + w6 + 22} {top6 + 64}"/>'
           f'<path stroke-width="30" d="M{sx} {top6 - 6} C{sx + 50} {top6 - 20} {sx + 110} {top6 - 12} {sx + 166} {top6 - 24} '
           f'C{sx + 112} {top6 + 70} {sx + 76} {top6 + 150} {sx + 60} {base + 6}"/></svg>')
    top = (f'<div style="position:absolute;inset:0;overflow:hidden">{rules}'
           f'<div style="position:absolute;left:{pad}px;top:{t0}px">{sk.logo(False, 60)}</div>'
           f'<h1 style="position:absolute;left:{pad}px;top:{t0 + 112}px;font-weight:400;font-size:{hs}px;line-height:1.02;letter-spacing:-.05em;white-space:nowrap">'
           f'{L1}<br><b style="font-weight:800">{L2}</b></h1>'
           f'<p style="position:absolute;left:{pad}px;top:{base - 276 - 47:.0f}px;font-family:Geist;font-weight:600;font-size:32px;color:var(--ink2,#6F675F)">Date: 1 January</p>'
           f'{year}{pen}</div>')
    ph = H - 48 - split
    by, hs2, ms = (70, 160, 430) if story else (50, 126, 262)
    hb = by + int(hs2 * 1.88)
    look = sk.mascot("orange", cls="", size=ms)          # eyes up, at the correction
    for a, b in (('cx="37" cy="45"', 'cx="36" cy="38"'), ('cx="65" cy="45"', 'cx="64" cy="38"'),
                 ('cx="38" cy="42"', 'cx="37" cy="35"'), ('cx="66" cy="42"', 'cx="65" cy="35"')):
        assert a in look; look = look.replace(a, b)
    mpos = f"right:{pad - 24}px;bottom:-70px" if story else f"right:{pad}px;top:{by + 30}px"
    bottom = (f'<div style="position:absolute;inset:0;overflow:hidden">'
              f'<h2 style="position:absolute;left:{pad}px;top:{by}px;font-weight:800;font-size:{hs2}px;line-height:.94;letter-spacing:-.05em;white-space:nowrap">Happy<br>new year.</h2>'
              f'<p style="position:absolute;left:{pad}px;top:{hb + 26}px;font-size:{50 if story else 42}px;font-weight:500;color:#fff">{SUB}</p>'
              f'<p style="position:absolute;left:{pad}px;top:{hb + (120 if story else 104)}px;font-size:{38 if story else 32}px;font-weight:700;color:#fff">{sk.FACTS["site"]}</p>'
              + sk.art(look, mpos)
              + '</div>')
    return sk.doc(sk.poster([("bone", top, split), ("indigo", bottom, None)], W, H), kind="poster", W=W, H=H, title="Happy new year 2027")


YX = (700, 200)


async def main():
    global YX
    os.makedirs("out/newyear_2027", exist_ok=True)
    async with sk.session() as s:
        for name, (W, H), split, story in (("feed", sk.SIZES["feed"], 838, False), ("story", sk.SIZES["story"], 1030, True)):
            # measure where the 6 really is, then draw the pen on it
            pg = await s._b.new_page(viewport={"width": W, "height": H})
            await pg.set_content(build(W, H, split, story)); await pg.evaluate("document.fonts.ready")
            r = await pg.evaluate("()=>{const a=document.getElementById('six').getBoundingClientRect();return [a.left-24,a.width]}")
            await pg.close(); YX = (round(r[0]) + 6, round(r[1]) - 6); print(name, YX)
            await s.render(build(W, H, split, story), f"out/newyear_2027/shikshaq-new-year-{name}.png", W, H, scale=2)

asyncio.run(main())
