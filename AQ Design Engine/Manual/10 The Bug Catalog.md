# 10. The Bug Catalog

Each row is a flaw caught by eye during the 44-sample pass. Most rows are now guarded by a rule. A guard marked advisory, opt-in, manual, discipline or "none automated" is not a hard automatic gate (checked 2026-10-08). Full stories in
`brain/DECISIONS.md`.

| Failure class | Seen in (samples) | Encoded guard |
|---|---|---|
| Element clips off-canvas | 6, 9, 10 | `layout.bounds_check` |
| Doodle/badge dropped over text or shape | 26, 27, 32 | `layout.collision_check` |
| Shape fill == page bg → invisible | 21 | `layout.invisible_color_check` |
| Text stroke ≈ bg → invisible outline | 24 | `layout.invisible_color_check` |
| `var(--typo)` → element renders transparent | 32 | `layout.css_var_check` (auto in `render`) |
| Text overflows a star/burst's narrow waist | 19, 44 | `layout.star_text_width` (helper; not called by `preflight` or `render`, so not an automatic gate) |
| Hero scaled far too small vs. reference | 42 | `layout.dominance_check` (opt-in) |
| Wide `bottom:`-anchored child in rotated overflow parent renders BLANK | 7 | `layout.antipattern_scan` (manual) + rule: anchor wide content with `top:` |
| Stale bbox tuple hides a real off-canvas/collision | 6 | `reconcile.reconcile_boxes` (AUTO in `build.render` when `elements=` is passed; checked 2026-10-08). Discipline still applies: update `elements.append` whenever you move CSS |
| Dead half the reference fills | 15, 25, 30, 31, 39 | `preview.critique` dead_quadrant/sparse + "scale up before filler" |
| One flat color floods the field | (batch) | `preview.critique` flat_dominant (>52%) |
| Cramming a pile into one corner starves other quadrants | 87525f70 | `layout.quadrant_fill_check` (overlap LOCAL, fill GLOBAL) |

## Added after the 44-sample pass (friendship_day carousel, 2026-08-02/03)

These were caught in production work, not in the reference recreation pass, so they are listed separately.

| Failure class | Seen in | Encoded guard |
|---|---|---|
| Ink outline and hard shadow on an ink field, so the craft layer is invisible | friendship_day 01, 08 | `layout.invisible_craft_scan` (advisory, in `preflight`) + rule: outline colour is a per-slide token |
| A nested `doodles.py` svg inherits the parent art svg's viewBox, rendering about 3x oversized | friendship_day 06 | none automated (discipline rule: call `doodle()` only at the HTML layer) |
| Faint low-opacity rings, hatch or checker fields read as dirt | friendship_day, all slides | `layout.wash_scan` (advisory, in `preflight`; checked 2026-10-08) + the looking gate. The rule itself: decoration is solid, never a wash |
| Stroke-drawn doodles silently keep their hard-coded default colour | friendship_day; earlier bespoke scripts | `doodles.stamp()` (self-test: `scratchpad/test_doodle_stamp.py`) |

Collision AUTO-nudge is encoded: `layout.collision_nudge` repositions the later-placed element of a
colliding pair away from the earlier (anchor) one, opt-in via `preflight(..., auto_nudge=True)`.
Self-test: `scratchpad/test_collision_nudge.py`. (Session 9; see `brain/DECISIONS.md`.)

## See also
- [[Bug Catalog Index]]
- [[Decisions Index]]

[[Manual Index]]
