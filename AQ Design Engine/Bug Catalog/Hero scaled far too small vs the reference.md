# Hero scaled far too small vs the reference

**Seen in:** 42

**Encoded guard:** `layout.dominance_check` (opt-in)

This failure class was caught by eye during the 44-sample Workflow B recreation pass. It has a rule
(see Encoded guard above), but that guard is opt-in and does not run unless a caller passes it. The
rule came from the "encode the fix" loop in [[08 Encoding A Fix]]. (Corrected 2026-10-08: the
earlier wording said "automated".)

## Samples where this was seen
[[Sample 42]]

## See also
- [[10 The Bug Catalog]]
- [[Bug Catalog Index]]
