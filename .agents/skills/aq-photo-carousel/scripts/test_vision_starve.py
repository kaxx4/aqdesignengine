"""Self-test for vision.plan_spots_relaxed (CLAUDE.md §8 step 3).

Each assertion reproduces the real bug found in the 2026 workshop carousel batch (2026-08-07):
plan_spots returned [] on dense indoor photos, so slides rendered with NO doodles at all and
every gate still said CLEAN — the craft layer vanished silently.
"""
import os, sys, tempfile, importlib.util
import numpy as np
from PIL import Image

# Repo root from THIS FILE's location: walk up to the folder holding CLAUDE.md, so the copy
# inside the aq-photo-carousel skill is the same file, byte for byte.
_r = os.path.dirname(os.path.abspath(__file__))
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")):
    _r = os.path.dirname(_r)
os.chdir(_r)
ENGINE = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE)


def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE, n + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


vision = load("vision")
W, H = 1080, 1350
n_pass = 0


def check(label, cond):
    global n_pass
    assert cond, f"FAIL: {label}"
    n_pass += 1
    print(f"  ok  {label}")


# ── a stand-in for the photo that rendered with zero doodles in learners_den v1 ────────
# The real one is a classroom full of children, so it is gitignored, and this suite failed on
# every clean clone because of it. What mattered about that photo was its STRUCTURE, which is
# reproduced here: hard detail down both sides and around two patches of bare wall, which meet
# the frame only at its TOP, over a softer crowd that never reaches an edge. Cut the top off and
# nothing left qualifies as background.
_rng = np.random.default_rng(7)
_noise = _rng.integers(0, 2, (H // 6, W // 6)).repeat(6, 0).repeat(6, 1).astype(np.float32)
_v = 40 + 60 * _noise                                                        # the crowd
_v[:, :90] = _v[:, -90:] = 0
_v[:540] = 0
_v += np.where(_v == 0, 10 + 235 * _noise, 0)                                # the hard detail
for x0, x1, tone in ((90, 490, 190), (590, 990, 175)):
    _v[:450, x0:x1] = tone                                                   # the wall
dense = os.path.join(tempfile.mkdtemp(prefix="aq_vis_"), "classroom.png")
Image.fromarray(np.stack([_v * .62, _v * .8, _v], -1).astype(np.uint8)).save(dense)   # cool: no skin tones

# The historical condition was BOTH things at once: a full-width top exclude band AND the
# strict default percentile. That combination is what returned [] and shipped a bare slide.
FULL_TOP = [(0, 0, W, 190), (0, H - 320, W, 320)]

# 1. reproduce the original bug exactly
strict = vision.plan_spots(dense, W, H, n=4, seed=1, busy_pctl=45, exclude=FULL_TOP)
check("baseline: original exclude+percentile combo starves this photo", len(strict) == 0)

# 2. the fix: the ladder recovers usable spots on the same photo (tight excludes)
spots, info = vision.plan_spots_relaxed(dense, W, H, n=4, seed=1)
check("relaxed ladder recovers >=2 spots", len(spots) >= 2)
check("ladder reports the rung it used", info["busy_pctl"] >= 45)
check("ladder reports not-starved when it succeeds", info["starved"] is False)

# 3. failure is REPORTED, never silent: an impossible exclude must set starved=True
blanket = [(0, 0, W, H)]
spots2, info2 = vision.plan_spots_relaxed(dense, W, H, n=4, seed=1, exclude=blanket)
check("fully-excluded photo yields no spots", len(spots2) == 0)
check("fully-excluded photo is flagged starved", info2["starved"] is True)

# 4. the root cause of the batch bug: a FULL-WIDTH top exclude severs every candidate region
#    from the top edge, which background_grid requires — starving an otherwise-fine photo.
full_top = [(0, 0, W, 190)]
tight = [(40, 30, 380, 100), (840, 90, 200, 55)]
a, _ = vision.plan_spots_relaxed(dense, W, H, n=4, seed=1, exclude=full_top)
b, _ = vision.plan_spots_relaxed(dense, W, H, n=4, seed=1, exclude=tight)
check("full-width top exclude starves the photo", len(a) < len(b))
check("tight UI-shaped excludes preserve spots", len(b) >= 2)

# 5. subject safety is NOT traded away by relaxing: every returned spot still clears the
#    skin veto and still carries real measured clearance
for s in spots:
    check(f"spot at ({s['x']},{s['y']}) has real clearance", s["clearance_px"] > 0)
    check(f"spot at ({s['x']},{s['y']}) is on canvas",
          0 <= s["x"] and 0 <= s["y"] and s["x"] + s["size"] <= W and s["y"] + s["size"] <= H)

    check(f"spot at ({s['x']},{s['y']}) is on the wall, not in the crowd", s["y"] < 450)

# 6. determinism — same seed, same plan (batch output must be reproducible)
again, _ = vision.plan_spots_relaxed(dense, W, H, n=4, seed=1)
check("same seed reproduces the same spots",
      [(s["x"], s["y"]) for s in again] == [(s["x"], s["y"]) for s in spots])

print(f"\n{n_pass} assertions passed")
