# Text overflows a star or burst's narrow waist

**Seen in:** 19, 44

**Encoded guard:** `layout.star_text_width` (a helper; `preflight` and `render` do not call it, so it is not an automatic gate)

This failure class was caught by eye during the 44-sample Workflow B recreation pass. It has a helper
(see Encoded guard above), but nothing calls it automatically. The helper came from the "encode the
fix" loop in [[08 Encoding A Fix]]. (Corrected 2026-10-08: the earlier wording said "automated".)

## Samples where this was seen
[[Sample 19]], [[Sample 44]]

## See also
- [[10 The Bug Catalog]]
- [[Bug Catalog Index]]
