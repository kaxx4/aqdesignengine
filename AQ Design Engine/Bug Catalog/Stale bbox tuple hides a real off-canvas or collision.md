# Stale bbox tuple hides a real off-canvas or collision

**Seen in:** 6

**Encoded guard:** `reconcile.reconcile_boxes` (AUTO in `build.render` when `elements=` is passed; checked 2026-10-08). It compares declared tuples with what the browser drew. Discipline still applies: update `elements.append` whenever you move CSS.

This failure class was caught by eye during the 44-sample Workflow B recreation pass and is now
guarded by an automated rule in `engine/layout.py` (or `engine/preview.py` / `engine/build.py` as
noted), per the "encode the fix" loop in [[08 Encoding A Fix]].

## Samples where this was seen
[[Sample 06]]

## See also
- [[10 The Bug Catalog]]
- [[Bug Catalog Index]]
