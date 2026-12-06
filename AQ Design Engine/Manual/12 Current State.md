# 12. Current State

> [!warning] Superseded 2026-10-08: this page is an undated snapshot and is retired. The current status is in [[Home]] ("Open conflicts and gaps", audit 2026-10-08), with the dated build arc in [[Session Log]]. It is kept for reference; corrections below are dated inline.

> [!note] Resolved 2026-10-08: `stacked_zones` IS wired. Evidence: `engine/engine.py` line 21 (`ARCHETYPE_PROFILES`, max_density 2), line 287 (`ARCHETYPES` dispatch), and `generate()` lines 302-360, whose self-correction loop runs for every archetype in the dispatch. The earlier "registered but not yet self-correcting" line was wrong.

- Workflow A: 4 archetypes fully self-correcting (`number_hero`, `radial_orbit`, `giant_type`, `stacked_zones`; corrected 2026-10-08). Pending: 5 more (`diagonal_cascade`, `off_frame_bleed`, `scatter_collage`, `isometric_grid`, `corner_anchor`). Their geometry is in `engine/archetypes.py`, but that module raises NameError on import (`os` is not imported; checked 2026-10-08) and nothing imports it. Wiring also needs the looking gate.

> [!note] Resolved 2026-10-08: the status is 43 rows `revisit-done` and row 40 ([[Sample 40]]) `done`, per repo `brain/RECREATION_PROGRESS.md` (checked 2026-10-08). The "all 44 revisit-done" claim was wrong. Still open for the owner: whether row 40 needs another revisit (see [[Home]]).

> [!todo] Gap, still open: this vault covers only the original 44 references. The repo holds 74 reference files in `training_samples/reference_posters/`, and `brain/RECREATION_QUEUE.json` tracks 74. Re-import is an owner decision.

- Workflow B: 44 rows in `brain/RECREATION_PROGRESS.md`: 43 `revisit-done`, row 40 `done` (corrected 2026-10-08).
- Gate stack: the §10 guards are encoded in `layout.py`; `preflight` bundles them; `css_var_check`
  auto-runs in `render`; `render(..., elements=…)` runs the full preflight at render time. Self-tests:
  `scratchpad/test_layout_rules.py` (86 assertions; run 2026-10-08, all passing; the 28 count was the 2026-08-03 rebuild per [[Session Log]]) + `scratchpad/test_collision_nudge.py` (9 assertions; run 2026-10-08, 9/9 passing), each reproduces a real historical bug.
- Craft-layer guard: `layout.invisible_craft_scan` (advisory, wired into `preflight`, added 2026-08-03; see [[Ink outline and hard shadow on an ink field (craft layer invisible)]]).
- Collision auto-nudge is now encoded (§10) — no pending fix-rules remain from the §10 catalog.
- The looking gate is only as good as the checklist + the eye. It runs EVERY time; that is its value.
  **Keep converting each new visual catch into an encoded rule (§8).**

## See also
- [[Engine State]]
- [[Session Log]]

[[Manual Index]]
