"""Self-test for the Starry Night kinds (engine/sn_poster.py, sn_carousel.py, sn_icons.py).

Found by the 2026-12-26 audit: with the owner's git-ignored photos missing, a poster was saved with a
broken-image icon in it and the command exited 0; the countdown printed "-2 DAYS TO GO"; the SOLD OUT
sash covered the first letters of EARLY BIRD; the sold-out poster set one line at under 10px.

Run:  python scratchpad/test_starry_night.py
"""
import asyncio, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "engine"))
import sn_carousel, sn_poster as sn
import sn_icons
from boot import launch

N = 0


def ok(cond, msg):
    global N
    N += 1
    assert cond, f"assertion {N} FAILED: {msg}"
    print(f"  ok {N:2d}  {msg}")


def refusal(fn, *a, **k):
    try:
        fn(*a, **k)
    except (ValueError, RuntimeError) as e:
        return str(e)
    return ""


ok("ago" in refusal(sn.countdown, days=-2), "a countdown to a day that has passed is refused")
ok("TODAY" in sn.countdown(days=0)[2] and "DAYS TO GO" not in sn.countdown(days=0)[2], "on the day it says TODAY, not '0 DAYS TO GO'")
ok("DAY TO GO" in sn.countdown(days=1)[2] and "DAYS TO GO" in sn.countdown(days=2)[2], "1 DAY, 2 DAYS")
ok("GROUP['photo']" in refusal(sn_carousel.theme_dress), "theme_dress without its photo says which setting to fill in (it was a raw TypeError)")
_p = dict(sn_carousel.GROUP); sn_carousel.GROUP["photo"] = ("party.jpg", "50% 50%")
ok("party.jpg" in sn_carousel.theme_dress()[2] and "party.jpg" in sn_carousel.theme_launch(sn_carousel.GROUP)[2], "with a photo, both theme posters build")
sn_carousel.GROUP.update(_p)
ok("nope" in refusal(lambda: asyncio.run(sn_icons.build(only=["nope"]))), "an unknown icon name is refused, not skipped with exit 0")
r = subprocess.run([sys.executable, "engine/sn_poster.py", "nope"], capture_output=True, text=True, encoding="utf-8")
ok(r.returncode == 1 and "car_calendar" in r.stderr and "Traceback" not in r.stderr, "an unknown kind lists the known ones, the carousel's included")

PAINTED = """() => [...document.querySelectorAll('body *')].filter(e => !/SCRIPT|STYLE/.test(e.tagName) && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(e => {
  const r = document.createRange(); r.selectNodeContents(e); const b = r.getBoundingClientRect(); return [e.textContent.trim(), b.left, b.top, b.right, b.bottom]; })"""


async def main():
    from playwright.async_api import async_playwright
    out = tempfile.mkdtemp(prefix="aq_sn_")
    have = os.path.join(sn.PHOTOS, "_missing_on_purpose.jpg")
    sn.KINDS["_test_missing"] = lambda: (1080, 1350, f'<img src="file://{have}">')
    try:
        await sn.render(["_test_missing", "sold_out"], out_dir=out, scale=1); msg = ""
    except RuntimeError as e:
        msg = str(e)
    del sn.KINDS["_test_missing"]
    ok("_missing_on_purpose.jpg" in msg and not os.path.exists(os.path.join(out, "_test_missing.png")), "a poster whose photo is missing is not saved, and the run fails naming the file")
    ok(os.path.exists(os.path.join(out, "sold_out.png")), "the other posters in that run are still made")

    async with async_playwright() as p:
        br = await launch(p, args=["--allow-file-access-from-files"]); pg = await br.new_page()

        async def painted(kind):
            w, h, body = sn.KINDS[kind]()
            path = os.path.join(out, kind + ".html"); open(path, "w", encoding="utf-8").write(sn.page(w, h, body))
            await pg.set_viewport_size({"width": w, "height": h}); await pg.goto("file://" + path)
            await pg.wait_for_function("window.__ready===1")
            return await pg.evaluate(PAINTED)
        small = [(t[:30], round(b - top)) for t, l, top, r, b in await painted("sold_out") if b - top < 18]
        ok(not small, f"sold_out sets nothing under 18px {small}")
        lines = {t: (l, top) for t, l, top, r, b in await painted("story_early_sold")}
        box = await pg.evaluate("""() => { const b = [...document.images].find(i => i.src.includes('sold_out_banner')).getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom] }""")
        l, top = lines["EARLY BIRD"]
        edge = box[3] - (box[3] - box[1]) * .43 * (l - box[0]) / (box[2] - box[0])     # the sash's lower edge climbs 43% of its height, left to right
        ok(top > edge - 6, f"EARLY BIRD starts below the sash ({top:.0f} against its edge at {edge:.0f})")
        await br.close()


asyncio.run(main())
print(f"\nALL {N} ASSERTIONS PASSED")
