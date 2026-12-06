# AQ Design Engine — Vault

This vault reorganizes the AQ Poster Engine's documentation (`CLAUDE.md` + `brain/`) into an
atomized, cross-linked note network. It exists to make the engine's design rules easier to
navigate and edit in Obsidian than as a handful of giant source files. Nothing here changes the
engine itself — the source files in the repo remain the single source of truth.

Last audited: 2026-10-08.

> [!note] Resolved 2026-10-08: no conventions note was created. Home does not claim a CLAUDE.md mirror, so the owner's rule (create one only if Home claims one) does not apply. The operating reference here is the Manual (01-12), which mirrors the repo's `CLAUDE.md` only in part. The repo `CLAUDE.md` is newer (see the open list below).

## Start here
- New to the engine: [[01 The One Principle]], then [[04 Workflow A - Fresh Generation]] (generate a poster) or [[05 Workflow B - Reference Recreation]] (recreate a reference).
- Current status: the "Open conflicts and gaps" section below (audit 2026-10-08), with the dated build arc in [[Session Log]]. [[12 Current State]] and [[Engine State]] are superseded snapshots.
- Why a rule exists: [[Session Log]] (build arc) and [[Decisions Index]] (standing rulings).

## Manual
The 12-section operating manual (from `CLAUDE.md`): the one principle, the two workflows, the
looking gate, and everything needed to generate or recreate a poster.
→ [[Manual Index]]

## Brain
The reasoning docs, one note each:
- [[Engine]] — what the generator is and its six layers
- [[Engine State]] — superseded 2026-10-08 (undated snapshot; current status is in the list below)
- [[Taste]] — the decision cascade behind each piece
- [[Visual Review]] — the looking gate protocol
- [[Inspiration]] — reference teardowns
- [[Audit]] — superseded 2026-10-08 (undated gap analysis)
- [[Session Log]] — the full build arc and the lessons behind each rule
- [[Decisions Index]] — the standing-decisions log, split into atomic entries

## Bug Catalog
Every recurring visual failure class caught during the 44-sample recreation pass and the friendship_day carousel. Most are guarded by an encoded rule (mostly `engine/layout.py`; the exact guard for each is in [[10 The Bug Catalog]]). Some guards are opt-in or advisory. Two have no automatic gate: [[Nested doodles svg inherits the parent viewBox]] (discipline only) and [[Wide bottom-anchored child in rotated overflow parent renders blank]] (manual diagnostic only). Corrected 2026-10-08.
→ [[Bug Catalog Index]]

## Recreations
The 44 reference-poster recreations ("training" pass) — one note per sample, each with its full
composition description and outcome. This is the original set only (see the gap in the list below).
→ [[Recreations Index]]

## Open conflicts and gaps (audit 2026-10-08)
Resolved in the 2026-10-08 owner pass. Each resolution is written inline in the note named, with its evidence:
- Logo pill on dark/photo backgrounds: ALLOWED by owner ruling. [[Logo]], [[09 Brand Constants and Vocabulary]], [[Engine]] updated; the old rule is kept as history.
- Archetype status: `stacked_zones` IS wired (`engine/engine.py` lines 21 and 287, plus the shared `generate()` loop). 4 of 9 archetypes are wired. [[12 Current State]] and [[04 Workflow A - Fresh Generation]] corrected. [[Engine State]] was right.
- Collision auto-fix: encoded (`layout.collision_nudge`, `layout.py` line 251; `preflight(auto_nudge=True)`). [[Engine State]] line marked stale.
- Self-test count: `test_layout_rules.py` runs 86 assertions, all passing (2026-10-08). `test_collision_nudge.py` runs 9 of 9. The 28 (2026-08-03) and 21 (historical) counts are dated records. [[12 Current State]], [[08 Encoding A Fix]], [[Bundled the encoded rules into one gate + auto-enforcement (goal - raise generation confidence)|Bundled the encoded rules]].
- Recreation status: repo `brain/RECREATION_PROGRESS.md` has 43 rows `revisit-done` and row 40 `done`. "All 44 revisit-done" was wrong. [[Recreations Index]], [[12 Current State]].
- Carousel and story path: built (bespoke carousels, plus `engine/dispatch.py` `stories()`). Pinterest analysis is recorded. [[Open - next]] updated.
- Undated status snapshots retired to this note: [[12 Current State]], [[Engine State]], [[Audit]].
- Bug catalog guards: intro and rows corrected. `reconcile_boxes` is automatic; `wash_scan` is advisory. [[Bug Catalog Index]], [[10 The Bug Catalog]].
- Doodle helper: `dd.stamp()` is the only entry point, and the template uses it. [[06 The Bespoke Script]], [[09 Brand Constants and Vocabulary]].
- Engine FILES list and pipeline: corrected to what is in `engine/` on disk. `pieces.py` and `finish.py` are absent. [[Engine]].
- Manual 11 mapping: all ten mapped repo files exist. Unmapped repo files are listed. [[11 Repo Map and Brain Docs]].

Still open (needs the owner or an external source):
- Photo-carousel logo carve-out: repo `brain/DECISIONS.md` (session 2026-07-23) keeps a "bare mark, no pill" rule for real-photo carousels. Does it still stand under the pill ruling? [[Logo]]
- Sample 40 is `done`, not `revisit-done`. Does it need another revisit? [[Recreations Index]]
- Re-import: the repo holds 74 reference files and a queue of 74, and its `brain/` docs and self-tests have moved on. This vault covers the original 44. Owner decision. [[Recreations Index]], [[12 Current State]], [[11 Repo Map and Brain Docs]]
- Code defect, not a vault fix: `engine/archetypes.py` raises NameError on import (`os` is not imported), and nothing imports it. [[Engine State]]
- Undated rulings: Scope, Type, Voice, Logo and Open-next each have a source section in repo `brain/DECISIONS.md` that carries no date. Each note keeps one gap callout. [[Open - next]]
- Repo `CLAUDE.md` (outside this vault) still calls `stacked_zones` only "registered" (§4 and §12). Its §8 still cites `test_layout_rules.py` as 21 assertions, while §12 correctly gives 86 (the file runs 86). Repo-side corrections, not vault edits. (Corrected 2026-10-08: the earlier wording said the file cites 28.)

## How to find things
- Brand colours, fonts, canvas sizes, logo rule: [[09 Brand Constants and Vocabulary]] (logo pill: allowed by the 2026-10-08 ruling; see [[Logo]])
- Make a new poster (Workflow A): [[04 Workflow A - Fresh Generation]]; archetype status: 4 of 9 wired (see the list above)
- Recreate a reference (Workflow B): [[05 Workflow B - Reference Recreation]], then the bespoke template in [[06 The Bespoke Script]]
- Place a doodle without losing its colour: [[Stroke-drawn doodles silently discard the requested colour]]
- Which automatic checks run, and which are advisory: [[07 The Gate Stack]]
- Turn a visual catch into a rule: [[08 Encoding A Fix]]
- Did a failure already happen, and what guards it: [[10 The Bug Catalog]] and [[Bug Catalog Index]]
- Why a rule exists, dated: [[Session Log]] (newest entry 2026-08-03) and [[Decisions Index]]
- Audience, voice and the six layers: [[Engine]]
- What is still open: [[Open - next]], and the list above

## Stress-test fixes (2026-10-08)
- [[06 The Bespoke Script]]: the doodle helper still used the silent `try/except TypeError` pattern. Replaced with `dd.stamp()` as the bug note says.
- [[09 Brand Constants and Vocabulary]]: the doodle instruction now names `dd.stamp()`.
- [[07 The Gate Stack]] and [[10 The Bug Catalog]]: added `invisible_craft_scan` and the four bug entries that were missing from the table.
- This Home note: the bug-catalog sentence overstated the guards. The 2026-10-08 owner pass corrected it again (see the Bug Catalog section above).
- Wikilink scan (first pass): 117 notes, 0 broken links, all notes reachable from Home. No note carries YAML frontmatter, so no `updated:` field was needed.
