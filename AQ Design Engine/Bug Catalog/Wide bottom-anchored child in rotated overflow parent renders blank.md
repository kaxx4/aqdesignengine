# Wide bottom-anchored child in rotated overflow parent renders blank

**Seen in:** 7

**Encoded guard:** `layout.antipattern_scan` (manual) + rule: anchor wide content with `top:`

This failure class was caught by eye during the 44-sample Workflow B recreation pass. It has a rule
(see Encoded guard above), but that guard is manual, so it is not an automatic gate. The rule came
from the "encode the fix" loop in [[08 Encoding A Fix]]. (Corrected 2026-10-08: the earlier wording
said "automated".)

## Samples where this was seen
[[Sample 07]]

## See also
- [[10 The Bug Catalog]]
- [[Bug Catalog Index]]
