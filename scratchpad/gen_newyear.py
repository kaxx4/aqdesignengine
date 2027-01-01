"""AQ happy new year poster (Workflow A, number_hero). The year is the hero numeral, the serif accent word is 'new'."""
import asyncio, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "engine"))
from boot import load
eng = load("engine")
ACCENT = int(os.environ.get("NY_ACCENT", "2"))
content = dict(
    meta="team aquaterra · kolkata", kicker="here's to",
    number="2027",
    label='happy<br><span style="display:inline-block;margin-top:14px"><span style="font-family:var(--s);font-style:italic;text-transform:none;color:var(--tomato)">new</span> year.</span>',
    chips=["here we go again", "more good, together"], band="see you on the ground.",
    body="thank you for every drive, every hand, every hour.", footer="@ngo.aquaterra")

async def main():
    async with eng.B.session():
        rep = await eng.generate("new_year_2027", "number_hero", content, accent_idx=ACCENT)
        print(rep["final_ok"], rep["issues"], rep["density"], rep["png"])
asyncio.run(main())
