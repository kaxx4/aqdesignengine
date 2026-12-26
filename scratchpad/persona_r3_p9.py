"""persona_r3_p9 - Workflow A stress: the two archetypes never exercised in this run.
Persona: the events lead wants a 'what's on this month' list poster and a one-word
identity poster, typed straight into generate() with realistic (long) copy."""
import asyncio, os, sys, importlib.util, shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, "engine")
s = importlib.util.spec_from_file_location("engine", "engine/engine.py")
eng = importlib.util.module_from_spec(s); s.loader.exec_module(eng)
core = eng.core
VER = os.environ.get("P9_VER", "v1")
JOBS = [
  ("p9_list", "stacked_zones", dict(
      meta="events · this month", title="ways to show up", kicker_left="pick any.", kicker_right="all ages",
      rows=[("01","sunday food distribution",1),("02","tree planting with pather sathi",6),
            ("03","weekend workshop: climate basics for class 8",4),("04","clothes sorting",5),
            ("05","dog shelter visit",3)],
      band="no fees. ever.", footer="@ngo.aquaterra"), 0),      # pink hero -> lemon band
  ("p9_word", "giant_type", dict(
      meta="est. 2021 · kolkata", word="together", tags=["welfare","climate","education"],
      big="558 projects.<br>one city.", band="run by teenagers.",
      body="a youth movement that keeps showing up: food, trees, books and dogs, every week.",
      footer="@ngo.aquaterra"), 4),
]
async def main():
    for name, arch, c, ai in JOBS:
        rep = await eng.generate(name, arch, c, accent_idx=ai)
        last = rep["iters"][-1]
        print(f"[{name}] {arch} final_ok={rep['final_ok']} fill={last.get('fill')} issues={last.get('issues')}")
        shutil.copy(rep["png"], f"out/persona/r3/{name}_{VER}.png")
asyncio.run(main())
