# HOME — the AQ_CODEBASE brain

Last reviewed: 2026-10-08. Start here.

This folder is a plain-Markdown brain inside the AQ poster-engine repo. It works in Obsidian and in any Markdown reader.
Double-bracket links point to notes in this folder. Paths in `backticks` point outside it (repo code, source documents) and are not links.
Notes in this folder have no YAML frontmatter, so there are no `updated:` fields. Dates are written in the text.

---

## 1. Route by question (each answer is at most 3 hops from here)

| Question | Go to | Then |
|---|---|---|
| What is this brain, and which doc owns which surface? | [[CONTENT_SYSTEM]] (hub and node map) | the owning doc for that surface |
| What does the poster engine do today, and what is still manual? | [[ENGINE_STATE]] (single source of truth) | [[ENGINE]] (superseded 2026-10-08; its creative rules now sit in [[ENGINE_STATE]]) |
| Has this failure happened before, and what guards it? | [[BUG_CATALOG]] | [[DECISIONS]] |
| Why does a rule exist? | [[DECISIONS]] (running log) | [[SESSION_LOG]] (the feedback that shaped the engine) |
| How is a generated image judged? | [[VISUAL_REVIEW]] (the looking gate) | [[TASTE]] (decision cascade and craft layer) |
| What did the 44 reference posters teach? | [[VISUAL_DNA]] | [[INSPIRATION]] and the batch files [[batch_01]] to [[batch_06]] |
| What is the route to autonomous generation? | [[GENERATION_MAP]] (build order) | [[VISUAL_DNA]] §9 |
| How do I recreate a reference poster? | [[RECREATION_PROTOCOL]] (the loop) | [[RECREATION_PROGRESS]] (status), [[RECREATION_AUDIT]] (per-sample notes) |
| How do I make a real-photo carousel? | [[CAROUSEL_PLAYBOOK]] | [[VISUAL_REVIEW]] |
| How do I run the weekly internal roundup? | [[DISPATCH_PLAYBOOK]] | [[VISUAL_REVIEW]] |
| What is the voice, and what must never be said? | [[VOICE]] (§9 is the do-not-say list) | [[AQ_FACTS]] for real numbers |
| What should we post next? | [[IDEATION]] (pillars, post types, rotation) | [[VOICE]] |
| Brochures, catalogs, impact reports? | [[BROCHURE_CATALOG]] (spec only; for a sponsor deck see [[SPONSOR_DECKS]]) | [[CONTENT_SYSTEM]] §4 (build order) |
| Which number or fact can I use? | [[AQ_FACTS]] (sourced fact bank) | never invent one; gaps are in [[GAPS]] |
| What events has AQ run, when, where, with whom? | [[EVENTS]] (timeline, built from the events dump) | [[CLAIMS]] for the sourced atoms behind each line |
| How do I build a sponsor deck or stall pitch? | [[SPONSOR_DECKS]] (slide order, pitch angles, measured design) | private pricing: `python engine/brainweb.py query pricing` |
| What does the brain know right now, and what is unsettled? | [[CLAIMS]] (generated, graph view) and [[DIGEST]] | `python engine/brainweb.py brief` |
| How many recreations are done, and where is the queue? | [[RECREATION_PROGRESS]] (44 rows) | `RECREATION_QUEUE.json` (74 entries, a data file in this folder). Read the §4 conflicts first. |
| Who approves a post before it goes out? | [[GAPS]] #2 | Open. No owner is named anywhere in the brain. |
| Which donor-era copy is retired, and why? | [[VOICE]] §4 (the "donors" row was removed) | [[AQ_FACTS]] §8 for the revenue basis. Stale copy is flagged in [[BROCHURE_CATALOG]] §2 and [[VOICE]] §10. |
| When do facts go stale? | [[AQ_FACTS]] (refresh discipline, top of file) | [[GAPS]] #10: nothing flags stale figures yet. |
| What is the status of the Emami CSR proposal? | [[AQ_FACTS]] §9 (dated 30 March 2026) | Status is not recorded anywhere. See §4. |
| Why was a decision made, and where is it written down? | [[DECISIONS]] (running log; topic list below) | [[SESSION_LOG]] for the feedback behind it. |
| What is still open? | [[GAPS]] (open questions) | the note that raised each one |

---

## 2. Area map

### Poster engine (feed, story, square)
- [[ENGINE_STATE]]: the encoded pipeline, the rules, and the pending list.
- [[ENGINE]]: superseded 2026-10-08 by [[ENGINE_STATE]]. Kept as a snapshot.
- [[TASTE]]: the decision cascade and the non-negotiable craft layer.
- [[VISUAL_REVIEW]]: the looking gate. Numbers are proxies, and a person or agent must look.
- [[BUG_CATALOG]]: every past failure and its guard, one row each.
- [[DECISIONS]] and [[SESSION_LOG]]: the rulings, and the reasons behind them.
- [[AUDIT]]: an early self-audit (2026-07-14). Historical; see §4.

### Reference corpus and recreation
- [[VISUAL_DNA]]: what all 44 references taught, including the reachability findings.
- [[INSPIRATION]]: layer-by-layer teardowns of earlier reference boards.
- [[batch_01]], [[batch_02]], [[batch_03]], [[batch_04]], [[batch_05]] and [[batch_06]] (in `dna/`): per-poster teardowns behind [[VISUAL_DNA]].
- [[RECREATION_PROTOCOL]]: the convergent loop, written for a non-expert operator.
- [[RECREATION_PROGRESS]]: the 44-row status table. 43 rows are `revisit-done` and 1 is `done`.
- [[RECREATION_AUDIT]]: per-sample composition audits. It is long (about 3,300 lines), so search it by sample id.
- [[GENERATION_MAP]]: the architecture and build order for autonomous generation.

### Formats and surfaces
- [[CAROUSEL_PLAYBOOK]]: real-photo carousels, built.
- [[DISPATCH_PLAYBOOK]]: the internal weekly roundup, built.
- [[BROCHURE_CATALOG]]: multi-page print and PDF formats, spec only.
- [[IDEATION]]: Instagram and LinkedIn post ideas, spec only.
- [[VOICE]]: the voice system across lanes, audiences, channels and intents, spec only.

### Content facts and open questions
- [[AQ_FACTS]]: the sourced fact bank behind the truth ladder. Extend it; do not duplicate it.
- [[GAPS]]: the open and resolved questions for the content system.

### Hubs
- [[CONTENT_SYSTEM]]: the index of every content surface and its node map (§6).
- This note: the entry point for the whole folder.

---

### Finding a decision in DECISIONS

[[DECISIONS]] has no index. These are its section names, grouped by question:

- Why number_hero has an accent-flood field: "number_hero: accent-flood field mode (2026-07-14)".
- Why accent_flood_check stays manual-only: "accent_coverage / accent_flood_check" (session 9).
- Why flat_dominant gates generation: "flat_dominant: from computed-but-inert to actually wired" (session 5).
- Why stacked_zones exists: "stacked_zones: 4th archetype, top-down pill-row list" (2026-07-14).
- Why giant_type has a light field: "giant_type: light-dominant field mode" (2026-07-14).
- The bespoke recreation method: "Bespoke one-off recreation methodology (session 7)".
- The 44-sample sweep result: "Session 2026-07-25d — FULL SWEEP COMPLETE: 44/44 references recreated".
- Voice and content-system changes: the entries dated 2026-08-26 under "## Voice".
- The website as source of truth: "SESSION 10 (2026-09-19)".

## 3. Built vs. spec, in short

- **Built and running:** the poster and story engine. Four archetypes are wired into self-correction (`number_hero`, `radial_orbit`, `giant_type`, `stacked_zones`). The real-photo carousel pipeline (`engine/vision.py`). All 44 reference recreations (of the 74 files in the corpus; see §4), though most are shallow passes (see [[RECREATION_PROGRESS]]).
- **Spec only, not encoded:** [[VOICE]], [[IDEATION]], [[BROCHURE_CATALOG]]. In [[GENERATION_MAP]], the copywriter, director and ledger layers are not built. The modules `engine/copy.py`, `engine/director.py` and `engine/ledger.py` do not exist.
- Do not treat a spec as "the engine already does this." [[CONTENT_SYSTEM]] §3 says the same.

---

## 4. Known conflicts and gaps

Status as of 2026-10-08. Each item is also flagged inside the note where it occurs. "Resolved" items keep their evidence in the note named. "Still open" items need a person or a live system, and the reason is given.

- **Resolved: archetype roadmap.** [[ENGINE_STATE]] is the canonical list. Code agrees: `engine/engine.py` registers four archetypes, and `engine/archetypes.py` stubs the five pending ones. `card_grid_board`, `sticker_pile` and `photo_card_stack` appear in no engine module, so they are off the roadmap. [[GENERATION_MAP]] and [[VISUAL_DNA]] §8 are aligned. Adding any of the three is an owner decision.
- **Resolved: reachability headline.** [[VISUAL_DNA]] §0 now says about 14% fully reachable (6 of 44) and about 32% fully or partly (14 of 44), in place of "roughly a fifth". Its own table gives those counts.
- **Resolved: ENGINE retired.** [[ENGINE]] is superseded by [[ENGINE_STATE]]. Its creative rules moved there. Its FILES list is dropped because `pieces.py` does not exist.
- **Resolved: autofill.py.** Not in `engine/`, and its functions (`density_map`, `dead_zones_merged`, `autofill_piece`) have no definition anywhere in the repo. The [[DECISIONS]] entry is marked. It has not been rebuilt.
- **Resolved: MEMORY.md location.** The rule is in `C:/Users/kanis/.claude/projects/C--Users-kanis-Desktop-AquaTerra-AQ-POSTER-ENGINE-AQ-CODEBASE/memory/` (index `MEMORY.md`; entry "Public repo, no photos" points to `project_public_repo_no_photos.md`, which records the user's confirmation on 2026-08-08). The current project folder's MEMORY.md does not hold it. The rule covers commits to the public repo. [[CONTENT_SYSTEM]] §5 is narrowed to match.
- **Resolved: "students 14–19".** Sourced in `aq-master-brief.md` line 70 and `AquaTerra_Customers.md` line 7.
- **Resolved: source filenames.** [[AQ_FACTS]] now cites the names on disk (`.docx` for the Shikshaq documents and the Emami proposal, `AQ _NDA.pdf`, and the `Frame 87.pdf` path).
- **Resolved: corpus size.** 74 files on disk in `training_samples/reference_posters/`, and 74 entries in `RECREATION_QUEUE.json`. [[RECREATION_PROGRESS]] is a 44-row legacy view.
- **Resolved: what "done" means.** Code defines done as score at or below 0.16 (`engine/runqueue.py:212`, matching [[RECREATION_PROTOCOL]] ACCEPTANCE). The queue has 5 done. `revisit-done` in [[RECREATION_PROGRESS]] is a manual label with no code meaning. `RECREATION_QUEUE.json` is the canonical tracker, since `runqueue.py` reads it.
- **Resolved: minimum posting rate.** 3-4 feed posts a week, stretch 5 (`aq-master-brief.md` lines 272-273). The 3-5 wording in [[GAPS]] #8 and [[IDEATION]] was not supported by the sources, and the Virality Plan has no count line.
- **Resolved: Emami proposal file.** The `.docx` is on disk. No `.txt` exists.
- **Still open (needs owner): membership count.** [[AQ_FACTS]] §1 gives ~1,100 (2025) and 850+ active (2026). §9 gives 1,050+ in the CSR pitch and ~1,100-1,200 org-wide. [[VOICE]] uses "1,200" as an example with no source. The sources do not define "member" or "active", so only the owner can pick the count.
- **Still open (needs someone to read a document): workshop count.** [[AQ_FACTS]] §3 gives 450+ environmental workshops across 13 schools, from the CIS PDF. The CIS PDF is image-only and its scope sentence could not be read here. The ledger gives about 250 (2021-2025), and `welfare_projects_rows.csv` has 291 workshop rows (2021-2026).
- **Still open (needs an external person): Emami proposal status.** The brain records the date (30 March 2026) and the content, not whether it was sent, answered or followed up.
- **Still open: fact refresh.** The 12-month refresh rule in [[AQ_FACTS]] cannot be applied to rows dated "standing" or "multiple", and nothing flags it. See [[GAPS]] #10.
- **Stale: the "donors" audience.** Removed in [[VOICE]] §4 and [[AQ_FACTS]] §8 (0% individual donations). Still used in [[BROCHURE_CATALOG]] §2 and [[VOICE]] §10 example 4. Each is flagged in place.
- **Historical: [[AUDIT]].** A 2026-07-14 snapshot. Check the later notes before acting on it.
- **Outside this folder (needs owner action): `CLAUDE.md` §12.** Exact correction: replace "Workflow A: 3 archetypes fully self-correcting (`number_hero`, `radial_orbit`, `giant_type`); `stacked_zones` registered." with "Workflow A: 4 archetypes fully self-correcting (`number_hero`, `radial_orbit`, `giant_type`, `stacked_zones`), matching `engine/engine.py` ARCHETYPES and [[ENGINE_STATE]]." The §12 line on collision auto-nudge is already correct.

---

## 5. Outside this folder (paths, not links)

- `CLAUDE.md` at the repo root: the operating manual. §11 is the repo map, and §12 is the current state.
- `AGENTS.md` at the repo root: a pointer to `CLAUDE.md`.
- `engine/`: the code. `training_samples/reference_posters/`: the 74 references. `out/`: generated output.
- `RECREATION_QUEUE.json`, `STYLE_BANK.json` and `style_judgments/*.json` are data files in this folder. They are not Markdown, so they are not linked here.
- Source documents (not in this folder):
  - `Desktop/Working Files/AquaTerra/AQ Content dump/`: `aq-master-brief.md`, `AquaTerra_Revenue_Streams.md`, `AquaTerra_Operating_Model.md`, `AquaTerra_Journey_2021_2026.md`, `AquaTerra_Customers.md`, `AquaTerra_Emami_CSR_Proposal_Revised.docx`.
  - `Desktop/Working Files/Shikshaq/SEM 8 GP/Project Memory consolidated/`: `Shikshaq_UX_Graduation_Project.md`, `Shikshaq_Data_Requirements_Report.docx`.

---

## 6. Maintenance rules for this folder

- Never delete or rename a note. Retire a note by adding `status: superseded` at the top and linking its replacement.
- Mark a contradiction with `> [!warning] Conflict:` and name both notes. Mark a missing fact with `> [!todo] Gap:`.
- Mark a historical snapshot with `> [!warning] Historical:` or `> [!warning] Stale:`.
- Link to notes in this folder with double-bracket links. Keep references to outside files as backtick paths.
- Every note should be reachable from this home note.
