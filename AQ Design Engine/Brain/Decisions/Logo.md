# Logo

> [!note] Resolved 2026-10-08: owner ruling. On dark/photo backgrounds a PILL IS ALLOWED. [[09 Brand Constants and Vocabulary]] was right, and this note's "NO pill" rule is superseded on that point. The pre-ruling rule is kept below as dated history.
> Evidence: the repo's `CLAUDE.md` §9 also says "a pill on dark/photo backgrounds". In code, `engine/build.py` `logo()` draws the bare wordmark (with a drop-shadow when `dark=True`) and no pill helper exists, so the pill is permitted but not yet built.

- Use the REAL colored wordmark (assets/logo.png). NEVER reconstruct it from text/star.
- NEVER white-invert it.
- Bare logo on LIGHT zones. On dark/photo pieces a pill is allowed (ruling 2026-10-08).
- Still standing, not overruled: repo `brain/DECISIONS.md`, session 2026-07-23 section (line ~580), says real-photo carousels use a "bare mark, no pill/border" treatment, kept legible by a drop-shadow. The 2026-10-08 ruling does not address that carve-out. See the owner list on [[Home]].

> [!todo] Gap: the date of the original rule is not recorded. Source located: repo `brain/DECISIONS.md`, section "## Logo" (line 14), which is undated.

## History (superseded 2026-10-08)
- Pre-ruling rule: NEVER wrap it in a pill/box. Bare logo, on LIGHT zones only. On dark/photo pieces, place it in a light top-bar or footer (not floating on dark).

## See also
- [[Decisions Index]]
- [[09 Brand Constants and Vocabulary]] (states the pill rule; matches this ruling)
- [[Outline colour is a per-slide token, not a constant]] (uses the light-zone logo rule)
- [[Engine]] (layer 5: bare wordmark on light zones; pill allowed on dark/photo)
