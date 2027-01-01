"""Self-test for Workflow A as a whole: engine/boot.py, engine.generate() and generate.py's own jobs.

Each assertion is something generate() did wrong before 2026-12-26, seen in seven test pieces:
the numeral sat flush on the top edge of its block; the corner star landed on the kicker; two lines
of type overlapped and nothing looked; a piece that never passed shipped whichever density came
last; the same density was rendered again and again; a brief with a missing key died on a KeyError.

Run:  python scratchpad/test_workflow_a.py
"""
import asyncio, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path[:0] = [ROOT, os.path.join(ROOT, "engine")]
import boot
import generate as G

eng, B, core = G.eng, boot.load("build"), boot.load("core")
OUT = "_test_wfa_"
N = 0


def ok(cond, msg):
    global N
    N += 1
    assert cond, f"assertion {N} FAILED: {msg}"
    print(f"  ok {N:2d}  {msg}")


def refusal(archetype, content):
    try:
        eng.check_content(archetype, content)
    except ValueError as e:
        return str(e)
    return ""


JOBS = {a: c for _, a, c, _ in G.JOBS}
HERO, ORBIT = JOBS["number_hero"], JOBS["radial_orbit"]

# ── boot ──────────────────────────────────────────────────────────────────────────────────
ok(boot.load("core") is boot.load("core") and eng.B is B, "one engine module, one object: a session opened by a script is the one generate() sees")
try:
    boot.load("nope"); msg = ""
except ImportError as e:
    msg = str(e)
ok("nope" in msg and "aq_engine.nope" not in sys.modules, "a wrong module name says which file it looked for")
ok(all(boot.load(n[:-3]) for n in sorted(os.listdir("engine")) if n.endswith(".py")),
   "every module in engine/ imports (metrics, whitespace and archetypes raised NameError for months)")

# ── a brief is checked before anything renders ────────────────────────────────────────────
m = refusal("number_hero", dict(HERO, number="", chips=["one"]))
ok("missing 'number'" in m and "'chips' needs 2 items, got 1" in m, "every fault in a brief is named at once")
ok(not refusal("number_hero", dict(HERO, body="")) and "missing 'body'" in refusal("number_hero", {k: v for k, v in HERO.items() if k != "body"}),
   "a line left out on purpose (\"\") is a valid brief; a line forgotten is not")
ok("unknown archetype" in refusal("numberhero", HERO) and "field='blue'" in refusal("number_hero", dict(HERO, field="blue")),
   "a misspelt archetype or field is refused by name")
ok(not any(refusal(a, c) for _, a, c, _ in G.JOBS), "every job in generate.py is a valid brief")
LIST = dict(meta="january · drives", title="where to<br>show up.", rows=[("04", "blankets, sudder street", 1), ("11", "teaching, khidirpur", 4)], footer="@ngo.aquaterra")
ok("'chips' is not used" in refusal("giant_type", dict(JOBS["giant_type"], chips=["a", "b"])) and "'chips' takes up to 2" in refusal("stacked_zones", dict(LIST, chips=["a", "b", "c"])),
   "a field the layout never reads is refused, not dropped without a word")
html = eng.archetype_stacked_zones(LIST, core.ACCENTS[3])
ok('data-tag="chip"' not in html, "the list poster prints no chip nobody wrote (it said 'pick any.' and 'ongoing')")
html = eng.archetype_stacked_zones(dict(LIST, chips=["sign up", "bring water"]), core.ACCENTS[3])
ok("sign up" in html and "bring water" in html, "and it prints the two it was given")

GEOMETRY = """() => { const q = t => document.querySelector(`[data-tag="${t}"]`), R = t => q(t).getBoundingClientRect(), n = q('number');
  const cs = getComputedStyle(n), cx = document.createElement('canvas').getContext('2d'); cx.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
  const m = cx.measureText(n.textContent), s = document.createElement('span'); s.style.cssText = 'display:inline-block;width:0;height:0';
  n.appendChild(s); const base = s.getBoundingClientRect().bottom; s.remove();
  const k = document.createRange(); k.selectNodeContents(q('kicker')); const kb = k.getBoundingClientRect(), st = R('corner-star'), b = R('numblock');
  const nr = document.createRange(); nr.selectNodeContents(n);
  return {above: base - m.actualBoundingBoxAscent - b.top, below: b.bottom - base - m.actualBoundingBoxDescent,
          starOnKicker: st.left < kb.right && st.top < kb.bottom && st.bottom > kb.top, starOnNumber: st.left < nr.getBoundingClientRect().right} }"""


async def main():
    from playwright.async_api import async_playwright

    # ── a browser from another Playwright release still starts ────────────────────────────
    forced = {k: os.environ.pop(k, None) for k in ("AQ_CHROMIUM", "CHR")}
    async with async_playwright() as p:
        class Pinned:                      # what an upgraded pip package does: its own revision is not there
            tried = 0
            async def launch(self, executable_path=None, **kw):
                Pinned.tried += 1
                if not executable_path:
                    raise RuntimeError("BrowserType.launch: Executable doesn't exist at /x/chromium-9999/chrome")
                return await p.chromium.launch(executable_path=executable_path, **kw)
        br = await boot.launch(type("P", (), {"chromium": Pinned()})())
        ok(br.is_connected() and Pinned.tried == 2, "a browser-revision mismatch falls back to the chromium that is installed")
        await br.close()
    os.environ.update({k: v for k, v in forced.items() if v})

    async with B.session() as sess:
        pg = await sess.page(1080, 1350)

        async def lay(content, density, acc=1):
            await pg.set_content(B.page(1080, 1350, "var(--bg)", eng.archetype_number_hero(content, core.ACCENTS[acc], density)), wait_until="load")
            await B._settle(pg)
            fit = await pg.evaluate(eng.FIT_JS)
            return fit, await pg.evaluate(GEOMETRY)

        # ── the painted numeral, not its line box, is centred in the block ────────────────
        for num in ("15K", "7", "4,000+"):
            fit, g = await lay(dict(HERO, number=num), 1)
            ok(abs(g["above"] - g["below"]) <= 6 and g["above"] >= 24,
               f"{num!r} has the same air above and below it ({g['above']:.0f} / {g['below']:.0f}px)")
            ok(not g["starOnKicker"] and not g["starOnNumber"], f"the corner star clears the kicker and {num!r}")
            ok(not fit["overlaps"], f"no type overlaps with {num!r}")

        # ── and type that DOES overlap is a hard failure ──────────────────────────────────
        await pg.set_content(B.page(1080, 1350, "var(--bg)",
            '<div data-tag="title" style="position:absolute;left:64px;top:200px;font-size:90px;white-space:nowrap">show up</div>'
            '<div data-tag="body" style="position:absolute;left:64px;top:240px;font-size:40px;white-space:nowrap">that is the ask</div>'), wait_until="load")
        fit = await pg.evaluate(eng.FIT_JS)
        ok(fit["overlaps"] == ["titlexbody"] and eng._dom_issues({}, fit["overlaps"]) == ["overlap:titlexbody"], "overlapping type is found and fails the piece")

        # ── long orbit labels stay inside their stickers, and one that cannot is a hard failure ─
        async def orbit(labels, density=1):
            c = dict(ORBIT, orbit=[(t, i % 7) for i, t in enumerate(labels)])
            await pg.set_content(B.page(1080, 1350, "var(--bg)", eng.archetype_radial_orbit(c, core.ACCENTS[1], density)), wait_until="load")
            await B._settle(pg)
            fit = await pg.evaluate(eng.FIT_JS)
            return fit, await pg.evaluate('''() => [...document.querySelectorAll('[data-tag="orbitlabel"]')].filter(e => { const r = document.createRange(); r.selectNodeContents(e);
                const t = r.getBoundingClientRect(), c = e.parentElement.getBoundingClientRect(); return t.left < c.left + 6 || t.right > c.right - 6 || t.top < c.top + 6 || t.bottom > c.bottom - 6; }).length''')
        for labels in (("teaching workshops", "trees", "food distribution", "beach clean-ups"),
                       ("teaching workshops", "trees", "food distribution", "beach clean-ups", "blood donation camp", "dogs", "clothes", "health", "sports day", "art")):
            fit, out = await orbit(labels)
            ok(not out and not eng._dom_issues({}, fit["overlaps"], fit["fits"]), f"{len(labels)} orbit labels wrap inside their circles, nothing overlaps")
        fit, out = await orbit(("internationalisation", "trees", "food", "dogs", "clothes", "health", "art", "sport", "books", "camps"))
        ok("too big:orbitlabel" in eng._dom_issues({}, fit["overlaps"], fit["fits"]), "a label that cannot fit fails the piece instead of running over the ring")

        # ── the line above the number stops before the corner mass ────────────────────────
        await lay(dict(HERO, meta="welfare · blankets", kicker="on one night we gave out"), 2, 0)
        right = await pg.evaluate('''() => { const r = document.createRange(); r.selectNodeContents(document.querySelector('[data-tag="kicker"]')); return r.getBoundingClientRect().right }''')
        ok(right <= 1080 - eng.corner_w("welfare · blankets") - 16, f"a long line above the number ends at {right:.0f}px, clear of the corner block")

        # ── the loop: never the same density twice, and the best attempt is the one shipped ─
        real_attempt, seen = eng._attempt, []
        script = {0: (["sparse"], []), 1: (["sparse", "overlap:titlexbody"], ["overlap:titlexbody"]), 2: (["crammed"], [])}

        async def scripted(pg, archetype, content, accent, prof, density):
            seen.append(density)
            issues, dom = script[density]
            return dict(iter=density, density=density, ok=False, fill=.3, issues=issues, dom_issues=dom, fits=[]), PNG[density]
        import io
        from PIL import Image
        PNG = {}
        for d in range(3):
            buf = io.BytesIO(); Image.new("RGB", (108, 135), (d * 60, 0, 0)).save(buf, "PNG"); PNG[d] = buf.getvalue()
        eng._attempt = scripted
        rep = await eng.generate(OUT + "loop", "number_hero", HERO, accent_idx=1)
        eng._attempt = real_attempt
        ok(seen == [0, 1, 2], f"each density is tried once ({seen}): crammed after sparse used to bounce between two renders")
        ok(rep["density"] in (0, 2) and not rep["final_ok"] and open(rep["png"], "rb").read() == PNG[rep["density"]],
           "when nothing passes, the attempt with the fewest faults ships, not the last or the one with colliding type")

        # ── every archetype, both grounds, through the real pipeline ──────────────────────
        jobs = list(G.JOBS) + [("cream", "giant_type", dict(JOBS["giant_type"], field="cream", word="together"), 0),
                               ("sat", "number_hero", dict(HERO, field="accent", number="7"), 4),
                               ("nobody", "number_hero", dict(HERO, body=""), 2)]
        for name, archetype, content, acc in jobs:
            rep = await eng.generate(OUT + name, archetype, content, accent_idx=acc)
            ok(rep["final_ok"], f"{name} ({archetype}) passes its own gate {rep['issues']}")
            small = [f["fs"] for f in rep["iters"][-1]["fits"] if f["fs"] < 20]
            ok(not small, f"{name}: no fitted type under 20px, about 7px on a phone {small}")


try:
    asyncio.run(main())
finally:
    for f in os.listdir("out") if os.path.isdir("out") else ():
        if f.startswith(OUT):
            os.remove(os.path.join("out", f))
print(f"\nALL {N} ASSERTIONS PASSED")
