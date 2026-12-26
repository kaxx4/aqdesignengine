"""persona_r1_p2 - welfare impact post, Workflow A, number_hero. Facts: 30+ drives, 4,000+ saplings, Kolkata."""
import asyncio, os, sys, importlib.util, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ENGINE_DIR = os.path.join(ROOT, "engine"); sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); eng = load("engine")
VERSION = sys.argv[1] if len(sys.argv) > 1 else "v1"
accent_idx = core.ACCENTS.index(core.accent_for("welfare"))   # welfare -> mint -> 1
CONTENT = {
 "v1": dict(meta="welfare · plantation", kicker="we planted", number="4,000+",
      label='saplings across <span style="font-family:var(--s);font-style:italic;text-transform:none;color:var(--ink)">kolkata.</span>',
      chips=["30+ plantation drives","roots, not just trees"], band="every sapling is a promise.",
      body="plantation drives, run by hand, one sapling at a time.", footer="@ngo.aquaterra"),
  # v2: content-only. "4,000+" overflowed the block and canvas -> "4K+" (same fact). Band/footer text is
  # hard-coded white by the archetype (white on lemon fails contrast) -> wrapped in ink spans via content.
 "v2": dict(meta="welfare · plantation", kicker="we planted", number="4K+",
      label='saplings across <span style="font-family:var(--s);font-style:italic;text-transform:none;color:var(--ink)">kolkata.</span>',
      chips=["30+ plantation drives","4,000+ saplings, by hand"], band='<span style="color:var(--ink)">every sapling is a promise.</span>',
      body="plantation drives, run by hand, one sapling at a time.", footer='<span style="color:var(--ink)">@ngo.aquaterra</span>'),
}
async def main():
    rep = await eng.generate("persona_r1_p2", "number_hero", CONTENT[VERSION], accent_idx=accent_idx)
    print(rep)
    shutil.copy("out/persona_r1_p2.png", f"out/persona/r1b/p2_{VERSION}.png")
asyncio.run(main())
