# 11. Repo Map and Brain Docs

- `CLAUDE.md` — this manual (read on entry).
- `generate.py` — Workflow A entrypoint: edit `JOBS`, run `python generate.py`.
- `engine/` — the generation library:
  - `core.py` (brand tokens, fonts, photos, `SIZES`, `LOGO`, `GRAIN`) · `build.py` (`page`,
    `render`, element helpers, the render+audit gate) · `doodles.py` (icon vocabulary) ·
    `layout.py` (generalized pre-render checks + `preflight` — §7a) · `audit.py` (DOM margin/overlap
    gate) · `preview.py` (pixel critique) · `ref_metrics.py` / `metrics.py` (metric targets) ·
    `reconcile.py` (headless DOM measurement) · `rhythm.py` (8px snap) · `tex.py` (textures) ·
    `whitespace.py` · `engine.py` (Workflow A: ARCHETYPES + self-correction) · `archetypes.py`
    (geometry for pending archetypes).
- `brain/` — the full reasoning: `TASTE.md`, `VISUAL_REVIEW.md` (looking-gate protocol), `ENGINE.md`,
  `ENGINE_STATE.md`, `DECISIONS.md` (standing rulings + every encoded fix), `INSPIRATION.md`
  (reference teardowns), `RECREATION_AUDIT.md` (per-sample composition descriptions + outcomes),
  `RECREATION_PROGRESS.md` (44-row status table), `AUDIT.md`.
- `training_samples/reference_posters/` — the 44 references. `out/versions/<slug>/` — recreation
  iterations. `out/` — fresh generations. `sample_outputs/` — example engine outputs.

> [!note] Checked 2026-10-08 against the repo on disk. All ten mapped files below exist in `brain/`. The repo has since added files this vault does not map: `CAROUSEL_PLAYBOOK.md`, `DISPATCH_PLAYBOOK.md`, `CONTENT_SYSTEM.md`, `VOICE.md`, `IDEATION.md`, `BROCHURE_CATALOG.md`, `AQ_FACTS.md`, `GAPS.md`, `GENERATION_MAP.md`, `RECREATION_PROTOCOL.md`, `VISUAL_DNA.md`, `HOME.md`, `RECREATION_QUEUE.json` and `STYLE_BANK.json`. `engine/` also has modules the list above omits: `dispatch.py` (DISPATCH roundup), `compare.py`, `runqueue.py`, `shapes.py`, `stylebank.py`, `vision.py`. `RECREATION_PROGRESS.md` still has 44 rows; the queue (`RECREATION_QUEUE.json`) tracks 74.

## Vault mapping (repo file -> vault note)
Matched by file name, so confirm against the repo if they drift:
- `TASTE.md` -> [[Taste]]
- `VISUAL_REVIEW.md` -> [[Visual Review]]
- `ENGINE.md` -> [[Engine]]
- `ENGINE_STATE.md` -> [[Engine State]]
- `DECISIONS.md` -> [[Decisions Index]] (split into atomic notes under `Brain/Decisions/`)
- `INSPIRATION.md` -> [[Inspiration]]
- `RECREATION_AUDIT.md` -> [[Recreations Index]] and the `Recreations/Sample NN` notes
- `RECREATION_PROGRESS.md` -> the status column of [[Recreations Index]]
- `AUDIT.md` -> [[Audit]]
- `SESSION_LOG.md` -> [[Session Log]]
- §10 bug catalog -> [[Bug Catalog Index]] and [[10 The Bug Catalog]]

## See also
- [[Manual Index]]
- [[Decisions Index]]
- [[Recreations Index]]
- [[Bug Catalog Index]]

[[Manual Index]]
