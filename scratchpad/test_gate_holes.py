"""Self-test for the holes the 2026-12-26 audit found in the measuring modules: layout, reconcile,
vision, preview, tex, shapes. Each one is a case the module got wrong while reporting nothing (or a
control beside it, so the fix stays narrow).

Run:  python scratchpad/test_gate_holes.py
"""
import asyncio, io, os, re, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "engine"))
import numpy as np
from PIL import Image
from boot import load, launch

lay, rec, vis, pv, tex, sh, core, dd = (load(n) for n in
    ("layout", "reconcile", "vision", "preview", "tex", "shapes", "core", "doodles"))
W, H = 1080, 1350
TMP = tempfile.mkdtemp(prefix="aq_holes_")
N = 0


def ok(cond, msg):
    global N
    N += 1
    assert cond, f"assertion {N} FAILED: {msg}"
    print(f"  ok {N:2d}  {msg}")


# ── layout ────────────────────────────────────────────────────────────────────────────────
v = lay.css_var_check
ok(v('<style>:root{--brand-deep:#123}</style><p style="color:var(--brand-deep)">') == [],
   "a defined hyphenated variable is not reported as undefined")
ok(v('<p style="color:var(--ink-typo)">', core) == ["--ink-typo"],
   "a misspelt hyphenated variable is reported (it was read as --ink, which exists)")
ok(v('<p style="color:var(--accent,#FF4D8C)">') == [], "a variable with a fallback renders, so it is not a fault")

wash = lambda css: lay.wash_scan(f'<div style="position:absolute;inset:0;{css}"></div>')
ok(all(wash(f(opacity=.15)) for f in (tex.stripes, tex.crosshatch, tex.dot_grid, tex.grid_lines, tex.concentric)),
   "a faint field made with tex.*(opacity=.15) is a wash (the scan only read the CSS opacity property)")
ok(not wash(tex.stripes()) and not wash(tex.stripes(opacity=.15) + ";mix-blend-mode:multiply"),
   "a solid field and a blended photo screen are not")

ok(lay.reading_order_check([("showing", 48, 600, 400, 80), ("up", 500, 600, 300, 80), ("again", 48, 720, 400, 80)]) == [],
   "a sentence that wraps like ordinary text is not a column trap")
ok(lay.reading_order_check([("a", 48, 672, 400, 80), ("b", 560, 772, 400, 80), ("c", 48, 872, 400, 80)]),
   "the shipped trap (parts 1 and 3 share an edge, 2 sits between) still fails")

pos, un = lay.scatter_solve([("leaf", 120, 120), ("leaf", 120, 120), ("star", 150, 150)], W, H)
ok(len({(round(p[1]), round(p[2])) for p in pos}) == 3 and not un, "two objects with one name get two places")
ok(lay.scatter_solve([("band", 1200, 100)], W, H)[1] == ["band"], "an object wider than the canvas is unplaced, not put at x=-148")

ok(lay.resolve_label_z([("A", (20, 10, 30, 20), 0), ("B", (0, 0, 200, 60), 1), ("C", (130, 0, 400, 60), 2)])[1] == [],
   "a pile that some order does solve is solved, not called unresolved")
_pile = [("photo", (0, 0, 200, 200), 3), ("tile", (40, 40, 150, 150), 6), ("pill", (150, 150, 120, 60), 9), ("chip", (0, 150, 60, 60), 12)]
_z, _un = lay.resolve_label_z(_pile)
ok(len(_un) == 1 and max(_z.values()) <= 13, f"two labels that cannot both be read do not climb over the readable ones ({_z}, {_un})")
ok(lay.resolve_label_z([("A", (0, 0, 100, 40), 0), ("B", (0, 0, 100, 40), 1)])[1],
   "two labels on one spot are still unresolved")

els = [("chip", 100, 100, 200, 60), ("card", 60, 300, 900, 500), ("title", 140, 340, 400, 80), ("chip", 180, 120, 200, 60)]
moved, left = lay.collision_nudge(els, W, H, containers=("card",))
ok(moved[0] == els[0] and moved[2] == els[2] and not left, "a nudge moves the later of two like-named chips, and nothing out of its card")
band, _ = lay.collision_nudge([("a", 100, 400, 300, 200), ("band", 0, 500, 1080, 120)], W, H)
ok(band[1][1] == 0, "a full-width band is not nudged off the side")

src = lay.img_src_check
ok(src("<img alt=x>") and src("<img src=''>") and src('<img src="">'), "an <img> with no src, or an empty one in either quote, is reported")
ok(not src('<img data-src="x.png" src="data:image/png;base64,AA">'), "data-src is not src")

pf = lay.preflight(W, H, [("pill", -40, 100, 1200, 80), ("tag", 1000, 200, 200, 60)], bleed_tags=("pill",))
ok([b[0] for b in pf["off_canvas"]] == [1], "with bleed_tags the off-canvas report still names the right element")
pf = lay.preflight(W, H, [("a", 64, 64, 100, 100)], core=core, page_bg="var(--bg)", text_pairs=[
    ("rgb", "rgb(255,255,255)", "var(--bg)"), ("typo", "#0A0A0A", "var(--papr)"), ("fine", "#0A0A0A")])
ok(pf["contrast_not_checked"] == ["rgb", "typo"] and pf["clean"], "a text pair the contrast check cannot read is named, not passed in silence")

# ── vision ────────────────────────────────────────────────────────────────────────────────
rng = np.random.default_rng(0)
a = np.full((1500, 1200, 3), (150, 190, 230), np.uint8)
a[750:] = rng.integers(0, 255, (750, 1200, 3), np.uint8)
im = Image.fromarray(a)
plain, turned = os.path.join(TMP, "plain.png"), os.path.join(TMP, "exif6.png")
im.save(plain)
ex = Image.Exif(); ex[0x0112] = 6
im.transpose(Image.Transpose.ROTATE_90).save(turned, exif=ex)            # how a phone stores a portrait shot
xy = lambda p, **k: [(s["x"], s["y"]) for s in vis.plan_spots(p, W, H, n=3, **k)]
ok(xy(plain) == xy(turned), "a phone photo is analysed the way up the browser draws it")
an = vis.analyze(plain, W, H)
ok(vis.plan_spots(plain, W, H, exclude=[(64.0, 56.0, 180.5, 32.0)]), "an exclude box may hold floats (rotated_bbox returns them)")
ok(vis.free_grid(an, exclude=[(-200, 0, 100, 1350)]).sum() == vis.free_grid(an).sum(), "an exclude box off the canvas excludes nothing")

# ── preview: which colour is the ground ───────────────────────────────────────────────────
frame = Image.new("RGB", (W, H), "#F4EFE0")
frame.paste("#0A0A0A", (0, 0, W, 24)); frame.paste("#0A0A0A", (0, H - 24, W, H))
frame.paste("#0A0A0A", (0, 0, 24, H)); frame.paste("#0A0A0A", (W - 24, 0, W, H))
frame.save(os.path.join(TMP, "frame.png"))
c = pv.critique(os.path.join(TMP, "frame.png"))
ok(c["fill"] < .2 and "crammed" not in [k for k, _ in c["issues"]], f"an empty page with an ink frame reads as empty (fill {c['fill']:.2f}, was .93 'crammed')")

# ── tex and shapes, static half ───────────────────────────────────────────────────────────
ok('"' not in tex.grain(), "tex.grain() carries no double quote: it ended the style attribute it was pasted into")
ok("#0A0A0A80 0 " in tex.stripes("#0A0A0A", opacity=.5), "a six-digit colour still renders in the same form as ever")
ok(sh.fit_font(100, 20, "starburst", 200) == sh.fit_font(100, 20, "burst", 200), "'starburst', the name shapes uses, has its narrow waist")
arc = lambda r: re.search(r'id="(arc\w+)"', sh.text_on_arc("GO TEAM", r=r, fill="#000")).group(1)
ok(arc(20) != arc(40), "one text on two arcs gets two paths (the second was drawn on the first one's radius)")


async def browser():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await launch(p)
        pg = await b.new_page(viewport={"width": W, "height": H})

        async def dom(inner):
            await pg.set_content(f'<style>*{{box-sizing:border-box;margin:0}}</style><div class="p" style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#F4EFE0">{inner}</div>')
            return await rec.measure_dom(pg, W, H)
        lid = '<div data-tag="lid" style="position:absolute;left:80px;top:180px;width:700px;height:300px;background:#0E7C86;z-index:5"></div>'
        box = 'data-tag="t" style="position:absolute;left:100px;top:200px;width:600px;font-size:60px"'
        r = await dom(f'<div {box}><span>SIGN UPS OPEN</span></div>{lid}')
        ok(any(x[0] == "t" for x in r["buried_text"]), "text inside a <span> can be buried too (only bare text nodes counted)")
        r = await dom('<div data-tag="slab" style="position:absolute;left:100px;top:200px;width:600px;height:200px;overflow:hidden;background:#fff">'
                      '<p style="position:absolute;top:-40px;left:20px;font-size:40px">its time</p></div>')
        ok(r["clipped"], "a <p> sliced off by its slab is reported (only div and span were measured)")
        long = "lorem ipsum dolor sit amet " * 40
        r = await dom(f'<div data-tag="card" style="position:absolute;left:64px;right:64px;top:100px;height:200px;font-size:40px">{long}'
                      '<i style="position:absolute;right:-10px;top:-10px;width:40px;height:40px;background:red"></i></div>')
        ok(("card", "height") in [x[:2] for x in r["spilling"]], "a badge hanging 10px off the side does not hide 700px of overflow below")
        r = await dom('<div data-tag="title" style="position:absolute;left:100px;top:200px;width:300px;height:60px;font-size:60px">volunteer sign ups are open now</div>')
        honest = [("title", 100, 200, 300, 60)]
        ok(rec.suppress_handled(r, honest + [("panel", 0, 700, 1080, 600)])["spilling"], "declaring an unrelated panel does not excuse an oversize title")
        art = lambda rot, k="star": f'<div data-tag="{k}" style="position:absolute;left:300px;top:300px;width:120px;height:120px">{dd.stamp(k, "#FFC700", rot=rot)}</div>'
        ok(not (await dom(art(12) + art(-8, "heart")))["spilling"], "a doodle tilted inside its own square box is not an oversize element")
        big = '<div data-tag="card" style="position:absolute;left:300px;top:300px;width:120px;height:120px"><svg width="400" height="400" style="display:block"></svg></div>'
        ok((await dom(big))["spilling"], "an svg three times its box still is")
        got = max(x[2] for x in r["spilling"])
        ok(not rec.suppress_handled(r, [("title", 100, 200, 300, got)])["spilling"], "declaring the title at its real size still does")

        async def bg(css):
            await pg.set_content(f'<style>{core.ROOT}</style><div id=x style="width:200px;height:200px;{css};z-index:7"></div>')
            return await pg.evaluate("getComputedStyle(document.getElementById('x')).backgroundImage + '|' + getComputedStyle(document.getElementById('x')).zIndex")
        bad = [(f.__name__, col) for f in (tex.stripes, tex.crosshatch, tex.dot_grid, tex.grid_lines, tex.rays, tex.concentric)
               for col in ("#000", "var(--ink)", "black", "rgb(10,10,10)") if (await bg(f(color=col))).startswith("none")]
        ok(not bad, f"every field texture draws in any CSS colour, not only #RRGGBB {bad}")
        ok(not (await bg(tex.grain())).startswith("none") and (await bg(tex.grain())).endswith("|7"), "grain draws, and leaves the styles after it alone")

        svg = lambda i, h: f'<svg id={i} width=200 height=100 viewBox="0 0 100 50">{h}</svg>'
        async def dark(doc):
            await pg.set_content(f'<body style="margin:0;background:#fff">{doc}')
            return int((np.asarray(Image.open(io.BytesIO(await pg.locator("#b").screenshot())).convert("L")) < 128).sum())
        one, two = await dark(svg("b", sh.hatch(10, 10, 80, 30))), await dark(svg("a", sh.hatch(10, 10, 10, 10)) + svg("b", sh.hatch(10, 10, 80, 30)))
        ok(one == two, f"a second hatch is not clipped to the first one's box ({one} dark px alone, {two} after another)")
        await pg.set_content(f'<div id=s>{sh.sticker(sh.capsule(), "#3DA9FC", size=300)}</div>')
        d = await pg.evaluate("""() => { const p = [...document.querySelectorAll('#s path')].map(e => e.getBoundingClientRect());
            const big = p.reduce((a, r) => r.width * r.height > a.width * a.height ? r : a), inner = p.reduce((a, r) => r.width < a.width ? r : a);
            return Math.abs((big.top + big.bottom) / 2 - (inner.top + inner.bottom) / 2) }""")
        ok(d < 8, f"a capsule's inner line is centred in the capsule ({d:.0f}px off; it hid under the bottom edge)")
        await b.close()


asyncio.run(browser())
print(f"\nALL {N} ASSERTIONS PASSED")
