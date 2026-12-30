"""Self-test for the rules encoded from the 2026-12-06 persona run (four simulated requests,
built by Sonnet agents, reviewed by eye). Every assertion reproduces a fault that shipped
with a CLEAN or PASS verdict in that run.

Run:  PYTHONIOENCODING=utf-8 python -u scratchpad/test_persona_rules.py
"""
import asyncio, importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ENG = os.path.join(ROOT, "engine")
sys.path.insert(0, ENG)


def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENG, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


core = load("core"); B = load("build"); rc = load("reconcile"); eng = load("engine")
N = 0


def ok(cond, msg):
    global N
    N += 1
    if not cond:
        raise AssertionError(f"assertion {N} FAILED: {msg}")
    print(f"  ok {N:2d}  {msg}")


# 1-4  display type keeps its craft layer: white + ink shadow where white clears 3:1
mint, lemon = core.ACCENTS[1], core.ACCENTS[2]
ok(core.text_on(mint) == core.INK, "text_on(mint) is ink (the body-copy rule, unchanged)")
ok(core.display_on(mint) == (core.PAPER, core.INK),
   "display_on(mint) = white + ink shadow (ink-on-ink shadow smeared the hero numeral)")
ok(core.display_on(lemon) == (core.INK, core.CREAM),
   "display_on(lemon) = ink + CREAM shadow (white on lemon is 1.56:1)")
ok(all(core.contrast(*[core.display_on(a)[0], a]) >= 3.0 for a in core.ACCENTS),
   "display_on clears the 3:1 large-text floor on every accent")
ok(core.display_on(core.INK) == (core.PAPER, core.CREAM),
   "display_on(INK) gives a CREAM shadow (an ink shadow on a black slab is invisible, round 2)")

# 5  Workflow A no longer decides text colour from the hand-kept INK_ON set
src = open(os.path.join(ENG, "engine.py"), encoding="utf-8").read()
ok(not re.search(r"in INK_ON", src),
   "engine.py never decides a text colour with `in INK_ON` (white on pink was 3.14:1)")

# 6  R_doodle actually applies the colour to a STROKE doodle
ok("#FF4D8C" in eng.R_doodle("ring", 0, 0, 80, "#FF4D8C"),
   "R_doodle('ring', pink) is pink (the try/except ladder dropped stroke colours)")

# 7-8  nested text inside a DECLARED container is not UNTRACKED; elsewhere it still is
measured = [("div", 300, 300, 200, 80)]   # deep inside the card, far from its origin
declared = [("card", 100, 100, 500, 400)]
ok(not rc.reconcile_boxes(measured, declared, containers=("card",))["untracked"],
   "text nested in a declared container is accounted for (14 false UNTRACKED lines on a story)")
ok(rc.reconcile_boxes(measured, declared)["untracked"],
   "the same box with NO container declared is still reported (a doodle in a headline box)")

# 9-10  dark-ground logo is the brand's cream pill, and its box is exposed
dark = B.logo(dark=True)
ok(core.CREAM in dark and "border-radius:999px" in dark,
   "logo(dark=True) renders the cream pill (it only added a drop-shadow)")
ok(B.logo_box(dark=False)[2] == round(32 * 1332 / 225),
   "logo_box() returns the wordmark's real width (agents read logo.png with PIL)")


async def browser_checks():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await load("boot").launch(p); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        html = B.page(1080, 1920, "var(--bg)",
                      '<div data-tag="cta" style="position:absolute;top:1800px;left:64px;'
                      'font-size:40px">VOLUNTEER WITH US</div>'
                      '<div data-tag="mid" style="position:absolute;top:900px;left:64px;'
                      'font-size:40px">safe line</div>')
        await pg.set_content(html, wait_until="load")
        d = await rc.measure_dom(pg, 1080, 1920)
        await b.close()
    tags = [t for t, *_ in d["story_unsafe"]]
    ok("cta" in tags, "story text under Instagram's reply bar is reported (whole CTA shipped there)")
    ok("mid" not in tags, "story text in the middle of the canvas is not reported")

    # 13-15  a long hero number FITS its block and the gate is honest about it
    content = dict(meta="test", kicker="we planted", number="4,000,000+", label="SAPLINGS",
                   chips=["a", "b"], band="band", body="body", footer="@ngo.aquaterra")
    rep = await eng.generate("_test_persona_fit", "number_hero", content,
                             accent_idx=core.ACCENTS.index(core.accent_for("welfare")))
    last = rep["iters"][-1]
    fit = last["fits"][0]
    ok(fit["w"] <= fit["maxW"], f"a 10-char number is fitted to its block ({fit['w']} <= {fit['maxW']}px)")
    ok(not any(i.startswith(("off_canvas", "clipped")) for i in last["issues"]),
       "no hero text is off-canvas or clipped (4,000+ ran 60px off while final_ok was True)")
    ok("png" in rep and "final_ok" in rep, "generate() always reports png + final_ok (it crashed on the break path)")
    try:
        os.remove(rep["png"])
    except OSError:
        pass



# ---- round 3 (2026-12-06): a story, a LinkedIn card, two untried Workflow A archetypes ----
lay = load("layout")
mint_ = core.ACCENTS[1]
ok(core.is_large(150, bold=False) and core.is_large(24, bold=False) and not core.is_large(20, bold=True),
   "large text is >=24px at any weight (a 150px regular serif word was held to 4.5:1); a 20px bold label is not")
ok(not lay.text_contrast_check([("accent", core.CREAM, mint_, 150, False)], "var(--bg)", core),
   "cream serif accent word on mint at 150px regular passes the large floor (3.78:1)")
ok(lay.text_contrast_check([("label", core.CREAM, mint_, 16, False)], "var(--bg)", core),
   "the same pair at 16px still fails (the relief stays narrow)")
safe_fill = [(0, 220, 1080, 1420)]               # a story that fills exactly the visible band
ok(not lay.quadrant_fill_check(1080, 1920, safe_fill, min_frac=0.35, y0=220, y1=1640),
   "story quadrants are judged inside Instagram's visible band (mandated empty bottom flagged as dead)")
ok(lay.quadrant_fill_check(1080, 1920, [(0, 220, 1080, 600)], min_frac=0.35, y0=220, y1=1640),
   "a story that leaves its visible lower half empty is still reported")
ok(B.logo_box(story=True)[1] >= core.STORY_SAFE[0] and B.logo_box(dark=True, story=True)[1] >= core.STORY_SAFE[0] and 'data-tag="logo"' in B.logo(),
   "story logo sits below the profile bar, and the light logo is tagged for the gate")
gz = eng.archetype_giant_type(dict(meta="m", word="together", tags=["a"], big="b", band="x",
                                   body="body", footer="f"), core.ACCENTS[4], 1)
ok(not re.search(r"solid #[0-9A-Fa-f]{6}[0-7][0-9A-Fa-f]", gz),
   "giant_type draws no faint low-alpha rings (they ran through the logo and the word as dirt)")
sz_content = dict(meta="m", title="ways to show up", rows=[("01", "sunday food distribution", 1),
                  ("02", "weekend workshop: climate basics for class 8", 4)], band="no fees.", footer="@ngo.aquaterra")
sz = eng.archetype_stacked_zones(sz_content, core.ACCENTS[0], 0)
lemon_band = core.ACCENTS[2]
foot = re.search(r'data-tag="footer" style="[^"]*?;color:([^;"]+)', sz).group(1)
ok(f"background:{lemon_band}" in sz and foot == core.text_on(lemon_band),
   "stacked_zones footer on its band is measured (white at 70% on lemon was unreadable)")
ok('data-tag="listpanel" style="position:absolute;top:' in sz and f"width:{eng.cs(6)}px" in sz,
   "stacked_zones list panel is the content width (it ran past the right margin)")


async def round3_browser():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await load("boot").launch(p); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        img = f'<img src="{core.PHOTOS["food"]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
        await pg.set_content(B.page(1080, 1920, "var(--bg)", img + B.logo(dark=True, story=True)), wait_until="load")
        on_photo = await rc.measure_dom(pg, 1080, 1920)
        await pg.set_content(B.page(1080, 1920, "var(--bg)", B.logo(dark=True)), wait_until="load")
        on_cream = await rc.measure_dom(pg, 1080, 1920)
        await pg.set_viewport_size({"width": 1080, "height": 1350})
        await pg.set_content(B.page(1080, 1350, "var(--bg)", eng.archetype_stacked_zones(sz_content, core.ACCENTS[0], 0)), wait_until="load")
        await pg.evaluate("document.fonts.ready.then(()=>1)"); await pg.evaluate(eng.FIT_JS)
        sizes = await pg.evaluate("[...document.querySelectorAll('[data-fit-group=rows]')].map(e=>getComputedStyle(e).fontSize)")
        await pg.set_content(B.page(1080, 1350, "var(--bg)", gz), wait_until="load")
        await pg.evaluate("document.fonts.ready.then(()=>1)"); await pg.evaluate(eng.FIT_JS)
        g = await pg.evaluate("""() => { const t=document.querySelector('[data-tag="title"]'), r=document.createRange();
            // the PAINTED bottom of the word, not its box: the box ends well below the 'g' here
            const cs=getComputedStyle(t), cx=document.createElement('canvas').getContext('2d');
            cx.font=`${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
            const s=document.createElement('span'); s.style.cssText='display:inline-block;width:0;height:0'; t.appendChild(s);
            const ink=s.getBoundingClientRect().bottom+cx.measureText(t.textContent).actualBoundingBoxDescent; s.remove();
            r.selectNodeContents(t); const tb=r.getBoundingClientRect(), m=document.querySelector('[data-tag="mass"]').getBoundingClientRect(),
            tg=document.querySelector('[data-tag="gtags"]').getBoundingClientRect();
            return {tTop:tb.top, tBot:ink, mBot:m.bottom, tagTop:tg.top, fs:parseFloat(getComputedStyle(t).fontSize)}; }""")
        tex_ = load("tex")
        panel = ('<svg data-tag="panelsvg" width="1080" height="400" style="position:absolute;left:0;top:0">'
                 f'<rect width="1080" height="400" fill="{core.ACCENTS[6]}"/></svg>'
                 f'<div style="position:absolute;left:0;top:0;width:1080px;height:400px;{tex_.grid_lines("#0A0A0A", step=40, width=2)}"></div>')
        await pg.set_content(B.page(1080, 1350, "var(--bg)", panel), wait_until="load")
        gridded = await rc.measure_dom(pg, 1080, 1350)
        await b.close()
    ok(not gridded["buried_text"], "a panel under its own see-through GRID texture is not 'buried' (a LinkedIn card blamed the logo)")
    ok(not on_photo["invisible_fill"], "the cream logo pill on a full-bleed PHOTO is not called invisible (an <img> is a backing)")
    ok(any(t == "logo" for t, *_ in on_cream["invisible_fill"]),
       "the same pill with no photo under it, on the cream page, is still reported")
    ok(len(set(sizes)) == 1 and len(sizes) == 2, f"list rows share ONE fitted size ({sizes})")
    ok(float(sizes[0][:-2]) >= 36, f"a 44-character row label wraps instead of shrinking the whole list to 22px ({sizes[0]})")
    ok(g["tTop"] - g["mBot"] >= 0, f"the hero word starts below the left mass (mass bottom {g['mBot']:.0f}, word {g['tTop']:.0f})")
    ok(g["tagTop"] - g["tBot"] >= 0.15 * g["fs"], "the tags clear the word by a gap that scales with its size (the 'g' touched them)")


asyncio.run(browser_checks())
asyncio.run(round3_browser())
print(f"\nALL {N} ASSERTIONS PASSED")
