"""Three memes in the owner-approved STARRY NIGHT language (CLAUDE.md standing rule, brain/STARRY_NIGHT.md s0).
Built from engine/sn_poster.py primitives: black ground, gold stars, owner's lights, NeutralFace, gift pile,
difference noise layer on top. Meme art is the user's own images (derived assets via scratchpad prep).
Adaptations: footer strip omitted (it carries a ticket claim, not true of a meme); gift outline (white 4px) reused as the
cutout/panel edge so black art reads on the black ground."""
import asyncio, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_poster as sn
A = os.path.join(ROOT, "out", "starry_night", "memes", "assets")
OUT = os.path.join(ROOT, "out", "starry_night", "memes")
def u(n): return "file:///" + os.path.join(A, n).replace("\\", "/")
GOLD = "#C9A24B"
Wd, Ht = 1080, 1350

def fit(text, cx, cy, w, bold=True, stroke=0, z=12, color="#fff"):
    st = f"-webkit-text-stroke:{stroke}px #000;paint-order:stroke fill;" if stroke else ""
    return (f'<div class="fit" data-w="{w}" data-cy="{cy}" style="position:absolute;left:{cx-540}px;width:{Wd}px;text-align:center;'
            f'font-family:NF;font-weight:{700 if bold else 400};letter-spacing:{sn.TRACK};color:{color};white-space:nowrap;line-height:1;'
            f'z-index:{z};{st}">{text}</div>')

def cat():
    s = 680 / 736; x, y = 200, 335; h = 805 * s
    ph = (f'<div style="position:absolute;left:{x}px;top:{y}px;width:680px;height:{h:.0f}px;border-radius:26px;overflow:hidden;'
          f'border:4px solid {GOLD};box-sizing:border-box;z-index:10"><img src="{u("cat.png")}" style="width:100%;height:100%"></div>')
    # caption in the photo sits at x 62-637, y 497-575 (of 736x805): new line directly below it, same width
    txt = fit("FOR STARRY NIGHT", x + 350 * s, y + 625 * s, 575 * s, stroke=14, z=11)
    return "".join([sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(k=.4, dy=-46, z=8), ph, txt, sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd)])

def tada():
    box = (505, 475, 465, 565)   # x, y, w, h
    bx, by, bw, bh = box
    mh = 520; mw = mh * 289 / 437
    man = (f'<img src="{u("man.png")}" style="position:absolute;left:{bx-28-mw:.0f}px;top:{by+bh-mh+34}px;height:{mh}px;z-index:10;'
           f'{sn._outline(4)}">')
    panel = (f'<div style="position:absolute;left:{bx}px;top:{by}px;width:{bw}px;height:{bh}px;background:{sn.RED};z-index:9;'
             f'border:4px solid #fff;box-sizing:border-box"></div>')
    rows = 6; top = by + 56; step = (bh - 90) / rows
    texts = "".join(fit("STARRY NIGHT", bx + bw / 2, top + step * (i + .5), 390, z=11) for i in range(rows))
    cap = fit("&ldquo;WHAT DO YOU WANT FOR CHRISTMAS?&rdquo;", 500, 372, 680, bold=True, z=12)
    holly = sn.img("holly.png", bx - 62, by - 62, w=150, rot=-14, z=13)
    return "".join([sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(k=.4, dy=-46, z=8), cap, panel, texts, holly, man, sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd)])

def seagull():
    cw = 520; g = 14; x0 = (Wd - 2 * cw - g) // 2; ch = cw * 400 / 711; y0 = 468
    cells = ""
    for i in range(4):
        r, c = divmod(i, 2); hh = [398, 393, 392, 394][i] * cw / 711
        cells += (f'<div style="position:absolute;left:{x0 + c * (cw + g)}px;top:{y0 + r * (ch + g):.0f}px;width:{cw}px;height:{hh:.0f}px;'
                  f'border:3px solid {GOLD};box-sizing:border-box;overflow:hidden;z-index:10"><img src="{u(f"sea{i+1}.png")}" style="width:100%;height:100%"></div>')
    return "".join([sn.stars(Wd, Ht), sn.lights_top(Wd), sn.title(k=.5, z=8), cells, sn.gift_pile(Ht, Wd), sn.footer_strip(Ht, Wd)])

JOBS = {"cat": cat, "tada": tada, "seagull": seagull}

def main():
    os.makedirs(os.path.join(OUT, "_html"), exist_ok=True)
    for k, fn in JOBS.items():
        open(os.path.join(OUT, "_html", k + ".html"), "w", encoding="utf-8").write(sn.page(Wd, Ht, fn()))
    import subprocess
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});"
          "const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});"
          f"for(const k of {list(JOBS)!r}){{await pg.goto('file://{OUT}/_html/'+k+'.html');await pg.waitForFunction('window.__ready===1');await pg.waitForTimeout(500);"
          f"await pg.screenshot({{path:'{OUT}/sn_meme_'+k+'.png'}});console.log(k)}}await b.close()}})()")
    subprocess.run(["node", "-e", js], check=True)
main()
