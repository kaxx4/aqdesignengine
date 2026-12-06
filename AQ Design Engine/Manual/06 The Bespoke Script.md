# 6. The Bespoke Script

Copy this into the scratchpad as `gen_<slug8>_vN.py`. It is the exact shape used for all 44
recreations, updated to call the standing gate (§7).

> [!note] Resolved 2026-10-08: the template below now uses `dd.stamp()`, as [[Stroke-drawn doodles silently discard the requested colour]] and [[Doodles - chips]] require (verified in this file). The template's margin and render call were also out of date with the repo's current template (`M` now 64, to match `build.M`; the render call now passes `elements=`, which runs the reconciliation). Repo `CLAUDE.md` §6 is the fuller copy.

```python
import asyncio, os, sys, importlib.util
# Repo root from THIS FILE's location — never an absolute path. A hardcoded
# root has broken something five times now; it reached 50 files before a sweep.
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n+".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); lay = load("layout")
W, H = core.SIZES["feed"]; M = 64          # feed canvas is 1080x1350 — NEVER assume taller (M=64 matches build.M)
A = core.ACCENTS                            # A[0..6]: pink,mint,lemon,tomato,sky,grape,teal
elements = []                               # keep a bbox (x,y,w,h) per placed element, IN SYNC

# doodle() helper — ALWAYS via dd.stamp(). Never hand-roll `try: fn(fill=..) except TypeError`:
# ring/arrow/squiggle/zigzag/spiral are stroke-drawn and reject fill=, so that pattern silently
# drops the colour. stamp() resolves the colour kwarg by introspection (globe's colours are intrinsic).
def doodle(kind, x, y, size, fill, rot=0, z=7, style="clean"):
    inner = dd.stamp(kind, fill, rot=rot, style=style)
    return f'<div style="position:absolute;top:{y}px;left:{x}px;width:{size}px;height:{size}px;z-index:{z}">{inner}</div>'

# --- build each element as an absolutely-positioned div/svg, and APPEND ITS TRUE BBOX ---
# CRITICAL: when you move an element's CSS x/y, update its elements.append((x,y,w,h)) too.
# A stale bbox makes bounds_check/collision_check silently miss real bugs (sample 6).
hero = doodle("globe", 270, 540, 520, A[4])           # heroes fill a real fraction of the frame
elements.append((270, 540, 520, 520))
# ... every other element, each with a matching elements.append(...) ...

footer = f'<span style="position:absolute;bottom:52px;left:{M}px;font-family:var(--m);font-weight:700;font-size:13px;color:var(--ink);z-index:20">@ngo.aquaterra</span>'
elements.append((M, H-70, 300, 20))

# --- assemble, GATE, render ---
inner = "".join([f'<div style="position:absolute;inset:0;background:var(--bg)"></div>', hero, footer])
html = B.page(W, H, "var(--bg)", inner, grain=False)   # grain=True adds photo-grain overlay

# color_pairs: (label, fill) or (label, fill, surface) for every shape whose fill could vanish
color_pairs = [("hero_bg", A[4], "var(--bg)")]

# ONE gate call before render. clean==False means a real bug — fix before rendering.
pf = lay.preflight(W, H, elements, html=html, color_pairs=color_pairs,
                   page_bg="var(--bg)", core=core, expect_hero=True)

async def main():
    slug = "8988345ad4963e"                              # first ~14 chars of the reference hash
    os.makedirs(f"out/versions/{slug}", exist_ok=True)
    # Pass elements= (and the rest). Without it, reconcile_boxes never runs and an element
    # built but never appended to `elements` is invisible to every check (session 10f).
    await B.render(html, f"out/versions/{slug}/v2.png", W, H,
                   elements=elements, color_pairs=color_pairs,
                   page_bg="var(--bg)", expect_hero=True)  # css_var_check auto-runs here
    print("done")
asyncio.run(main())
```
Run with `PYTHONIOENCODING=utf-8 python gen_<slug8>_vN.py` (the utf-8 flag matters for the ✓/⚠
glyphs on Windows). Then **Read the rendered PNG and run the looking gate (§3).**

## See also
- [[05 Workflow B - Reference Recreation]]
- [[07 The Gate Stack]]

[[Manual Index]]
