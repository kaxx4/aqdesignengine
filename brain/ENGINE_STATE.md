# AQ ENGINE — current encoded state (single source of truth for what's RULE vs still-manual)

## ENTRY POINT
engine.py → generate(name, archetype, content, accent_idx) → runs full self-correcting pipeline.
Everything a design needs comes from encoded RULES, not LLM improvisation. Inputs (archetype, content,
accent) are choices; all CORRECTION is rule-driven.

## PIPELINE STAGES (encoded)
1. Structure: `ARCHETYPES[archetype](content, accent, density)` — grid-snapped, rule-built elements.
2. Render (Playwright @2x).
3. Numeric gate: preview.critique() — fill, contrast, quadrant balance, uniformity.
4. Per-archetype gate: ARCHETYPE_PROFILES[archetype] (fill_min, max_density) — different geometries,
   different natural density.
5. ENCODED self-correction: sparse/dead-quadrant → escalate density (bigger hero, accent blocks,
   footer band, corner mass); crammed → reduce. Loops to profile max. NO hand-editing.
6. LOOKING GATE ([[VISUAL_REVIEW]]): operator LLM VIEWS the png, scores every principle, fixes RULES
   if a visual problem isn't caught by numerics. Hard requirement; nothing ships unseen.

## ENCODED RULES (in engine.py RULES + ARCHETYPE_PROFILES)
- reference targets (contrast .26, ink .11, sat .31, dom_cov .46)
- gates: fill 0.34-0.82 (per-archetype override), contrast>0.22, every quadrant>0.12
- craft constants: 6px ink shadow, 4px ink outline, snap-8 grid
- halftone: photos only (flat on solids) — enforced in tex.py
- type scale floors by role; accent rotation (punctuation only)
- snark bank (voice); chip/doodle/logo/meta/footer built from R_ helpers (identical everywhere)

## ARCHETYPES ENCODED (self-correcting)
- number_hero ✓ (density 0-3: number size, accent block width, footer band, corner; NEW: `field`
  param — "cream" default or "accent" for a single saturated dominant field, textured via
  tex.halftone_gradient, for reference signatures like GLASSDOOR "WE WON" that a cream-only base
  structurally could not reach. See [[DECISIONS]] "accent-flood field mode".)
- radial_orbit ✓ (density 0-4: focal size, orbit size, corner; airier floor 0.26) — FIXED this session:
  the density>=2 corner-mass circle was positioned `left:-60px` (deliberately bled off-canvas) which
  read as stray/disconnected debris (no orbit line, no label) rather than an intentional bleed. Clamped
  to `left:0px` + reduced to 220px so its full bounding box stays on-canvas. Verified by regenerating
  community.png and pixel-cropping the bottom-left corner — circle now renders fully, no clipping.
- giant_type ✓ (dark ink base is an intentional signature, exempt from flat_dominant; NEW: `field`
  param mirrors number_hero — "ink" default or "cream" for a light-dominant giant-word signature like
  DRÖM, where the word is the only major ink mass against a huge light field.)
- stacked_zones ✓ NEW THIS SESSION (density 0-2: row height, footer band). Top-down pill-row list
  archetype — accent title card + kicker chips + an ink container of colored index-chip/label-pill
  rows. Matches the EVENTS-CALENDAR-style references that NONE of the other 3 archetypes could ever
  reach (they're all single-focal geometries; this is a genuinely different reading axis). First-pass
  convergence error ≈0.345 against R3-10 (better than either prior per-sample convergence run) — see
  [[INSPIRATION]] R3-10 entry for full detail. This is the first of the 5 remaining archetype stubs in
  archetypes.py (diagonal_cascade, off_frame_bleed, scatter_collage, isometric_grid, corner_anchor
  still pending) to get wired into the real self-correcting pipeline.

## TEMPLATE-LEVEL FIX (session 5): flat_dominant now actually gates generation
Cross-archetype finding from the 44-sample batch: dom_cov ran +0.13 to +0.24 over target on EVERY
archetype — a shared-rule bug, not a per-sample one. Root-caused through 3 measured iterations (see
[[DECISIONS]] "flat_dominant: from computed-but-inert to actually wired" for the full story):
`flat_dominant` was computed by preview.critique() but never included in engine.generate()'s pass/fail
gate (`arch_ok`), so it silently did nothing for the whole life of the engine so far. Now included in
`arch_ok` (with the existing exempt_flat/field=="accent" carve-outs preserved). Re-ran the full 44-sample
batch after the real fix: mean error 0.85→0.838 (8 improved, 2 correctly now flagged NEEDS-LOOK instead
of silently shipping flat, 34 unchanged/already-healthy). This is a genuine template-level improvement —
every future generation across all 4 archetypes benefits, not just the samples in this batch.

## FULL-BATCH v1 PASS (session 5) — every reference sample regenerated
Ran batch_versions.py: writes a v1 recreation for EVERY file in training_samples/reference_posters/
into out/versions/<slug>/v1.png (44/44 done, none skipped). Numeric error (vs the 5-metric convergence
sum used throughout this session) across all 44: mean 0.85, median 0.742, min 0.135, max 1.96 — much
higher on average than the hand-picked deep-convergence samples (0.3-0.6), because these are single-pass
heuristic-content generations with no iteration, exactly as expected for a first full-coverage sweep.
- Best v1s (error <0.3): bf31ba4914 (.135), abb2ab5d11 (.261), 29c6a85891 (.265 — the already-converged
  "We Won" sample), b075bc30db (.27) — mostly number_hero/giant_type hitting archetype-appropriate refs.
- Worst v1s (error >1.3): b2d4cc55d7 (1.96), ffc106f26f (1.83), cfec9bd415 (1.69), 67805068 (1.55),
  e9d82bbdf0 (1.46), d375fd7dbc (1.44), a99a4af4ca (1.39), 1d518d2bc5 (1.35 — DRÖM, already tracked).
  Diagnosed the worst (b2d4cc55d7): target has vdr≈0.99, ink≈0.62 — near-full-canvas dense dark/colorful
  connected mass. This is a STRUCTURAL ceiling: no current archetype (all built around clean separation +
  a light cream/dark-ink base with accents as punctuation) can ever produce that signature. Needs
  scatter_collage (dense overlapping cards/objects, no clean-separation constraint) — confirmed candidate
  for the next new-archetype build, same pattern as stacked_zones unlocking the calendar-style refs.
- This full sweep is intentionally SHALLOW (v1 per sample, heuristic content, no per-sample iteration).
  Deep convergence (v2/v3+, rule diagnosis, targeted fixes) continues selectively on top of this baseline
  — see the sample-specific entries below and in [[INSPIRATION]].

## REFERENCE-CONVERGENCE LOG ([[INSPIRATION]] has full detail per sample)
- Sample #6 GLASSDOOR "WE WON" (29c6a858911dab0fa25ef134785d64ba.jpg): PLATEAUED, total error ≈0.56
  (dom_cov/mean_sat/ink/contrast all within ~0.05 of target; residual driven by vdr proxy — a bbox-
  crudeness limit, not a design gap, per SESSION_LOG's own caveat that some residuals are metric-
  fidelity limits). Unlocked the `field="accent"` capability above and caught+fixed a real meta-text
  contrast bug (white text inherited over the lemon corner block regardless of what was actually
  behind it) — this is the first encoded instance of the "dark-on-dark contrast pre-check" pending item.
- Sample R2-1 DRÖM (1d518d2bc5d3dd93934dbea4cf14984d.jpg): PLATEAUED at iteration 1. Unlocked
  giant_type's `field="cream"` mode (mirror of number_hero's fix). Caught+fixed a second instance of
  the same bug class: a text color hardcoded against the OLD base's contrast (lemon payoff line, fine
  on ink/illegible on cream). Residual: mean_sat/hi_sat_frac run ~.14 hot because the scattered accent
  masses are larger/more saturated than DRÖM's actual objects — real, traceable, not yet fixed (would
  need a size/saturation cap on leftmass/rightmass/lowmass when field=="cream"); vdr gap is a proxy
  artifact (thin cursive word barely registers on the dark-mask bbox method either reference-side or
  ours) not chased further.
- STANDING PRINCIPLE now proven twice: check for a hardcoded dominant-field color FIRST before treating
  a metric gap as a styling problem — it may be a structural ceiling, not a tuning issue. And: every
  field-mode addition must re-audit ALL text colors in the archetype, not just the obvious ones — both
  sessions this pass missed one hidden text color on the first attempt, only caught by looking.
- FULL LOOKING-GATE PASS COMPLETED (this session) on all 44 generated samples in out/converge/ (see
  batch_converge.py at repo root — maps every reference file to a best-fit archetype via ref_metrics
  heuristics, generates through the real engine.generate() pipeline, no hand-tuning). Reviewed all 44
  individually against the full principle checklist (legibility, hierarchy, balance, contrast, craft,
  density). Result: 43/44 clean on first full-batch look; the 1 defect found (radial_orbit focal-number
  overflow, sample 05/index 5, "1.2K") was fixed as an encoded rule (see radial_orbit auto-fit note
  above) and the ENTIRE batch was regenerated and re-reviewed clean. No other legibility, contrast,
  craft-layer, or off-canvas issues found across number_hero (12 samples: cream/accent fields, 3
  accent rotations), giant_type (21 samples: cream/ink fields), radial_orbit (11 samples). Known,
  accepted limitation: GIANT_WORDS/NUMBER_STATS content banks are small (4 and 10 entries) so exact
  wording repeats across the 44 batch samples — this is a content-variety gap in the demo script
  batch_converge.py, not an engine defect; the engine itself renders each repeat correctly with
  different accents/fields/densities.
- Remaining 42 reference samples: not yet run through the deeper reference-convergence loop (metric
  gap measurement vs the specific reference, iterative rule tuning toward that reference's signature —
  see the sample #6/R2-1 entries above). The 44-sample batch above is a BROADER but SHALLOWER pass
  (archetype-fit + looking gate only, no per-sample metric convergence). Filenames are NOT mapped to
  [[INSPIRATION]] teardown numbers except #6 and R2-1 (now recorded). Mapping the rest is prerequisite
  work before continuing the loop — teardowns exist but the file<->teardown correspondence was lost
  from the original chat session. Partial mapping recorded in passing this cycle (not yet run):
  487e8003509b031fab66b15b992c50c5.jpg = R2-12 DIRTYBARN x GRAZIA "plastic matters" (busy bento/collage,
  archetype not encoded); 51010a5e1a5625cd72aa26fed559bc1b.jpg = R3-5 road-sign sticker sheet (collage,
  not encoded); 620d62f101b97c666749fa48d17d26c8.jpg = R3-3 CLASSICO greatest nights (tilted flyer-stack
  collage, not encoded); 091944e282ce11698315cf95a78615e2.jpg = R3-10 events calendar (pill-row stack,
  stacked_zones-ish, not encoded); 502e07d0ebae6cb98924795f0df95826.jpg = editorial big-serif-stack
  ("pltm", grid paper bg) — not yet matched to any named teardown, resembles the quieter web/editorial
  group (#12-13,15-16,19) but is its own layout (paragraph-scale stacked serif, not one giant word);
  3bb3f9582d5cac37437cb9e049cf5c4a.jpg = a moodboard/polaroid-pile photo (black bg, "Design Project
  Brief" doc + portfolio polaroids) — no existing teardown, not yet classified. All five of these need
  either a new archetype (bento/collage/stacked-pill-row) or don't fit the current 3 encoded archetypes
  at all — deferred until the collage/stacked-zones archetypes are wired.

## STILL MANUAL / PENDING (honest)
- 4 of 9 archetype names wired into self-correction (number_hero, radial_orbit, giant_type, stacked_zones).
  The `ARCHETYPES` registry in `engine/engine.py` holds exactly these four (checked 2026-10-08). The 9 names are
  these four plus the five pending below.
  Remaining: diagonal_cascade, off_frame_bleed, scatter_collage, isometric_grid, corner_anchor — these
  would cover the busy/collage references (DIRTYBARN x GRAZIA, road-sign sticker sheet, CLASSICO
  flyer-stacks, OVERFLOW isometric keycaps) that no current archetype can reach.
- Fix-rules cover sparse/crammed/dead-quadrant. Now also covers one contrast-vs-actual-background case
  (number_hero meta/corner) and one text-overflow case (radial_orbit focal number auto-fits by
  character count now — found generating a 44-sample batch pass: "1.2K" (4 chars) spilled past the
  focal circle edge because font-size was fixed for 3-char numbers like "534". Still to encode
  generally: flatness (add ink), uniformity (vary scale + overlap), and text-overflow in the OTHER
  archetypes (encoded 2026-12-06 and 2026-12-26: `engine.FIT_JS` fits the hero number, title and list rows in the browser, and
  overlapping type fails the piece).
- Looking gate runs when view tool is available; when down, engine flags looking_required and will
  NOT self-certify.
- Collision auto-fix: encoded (verified 2026-10-08). `layout.collision_nudge()` nudges overlapping elements apart. It is opt-in: a script passes `auto_nudge=True` to `layout.preflight()` and adopts the returned positions. `build.render()` does not take it (corrected 2026-12-26: it would score positions the page was not drawn with). `engine.generate()` measures overlapping type on the page itself and does not nudge.

> [!note] Resolved 2026-10-08: this file is the canonical archetype roadmap (owner ruling). Code agrees: `engine/engine.py` ARCHETYPES registers exactly number_hero, radial_orbit, giant_type and stacked_zones; `engine/archetypes.py` holds stubs for the five pending names above, plus radial_orbit, stacked_zones and a stub keyed `giant_type_hero` (number_hero has no stub). `card_grid_board`, `sticker_pile` and `photo_card_stack` appear in no engine module, so they are off the canonical roadmap. [[GENERATION_MAP]] (build order) and [[VISUAL_DNA]] §8 are aligned to this list. Adding any of the three off-roadmap names is an owner decision; their demand evidence stays in [[VISUAL_DNA]] §8.

## PRINCIPLE
If any output quality depends on LLM judgment rather than an encoded rule, that's a bug in the ENGINE.
Fix the rule here, never the individual output.

## See also
The "exact wording repeats across the 44 batch" finding above is exactly the failure [[VOICE]]
(copy) and [[IDEATION]] (topic/idea variety) exist to close, for every surface, not just posters.
Both are specs, not yet encoded — [[CONTENT_SYSTEM]] §3 states plainly what's built vs. spec
across the whole content system; §4 there has the dependency-ordered build plan, same spirit as
this file's own "still manual / pending" list.

## CURRENT MODULE MAP (checked against disk 2026-12-26)
Present in `engine/`: `boot.py` (shared module loader, chromium launcher), `engine.py` (generate, ARCHETYPES, rule_fixes), `archetypes.py` (pending geometry), `build.py` (page, render gate, measure_free, html_from_spec), `layout.py` (checks, preflight, collision_nudge), `audit.py`, `preview.py` (critique), `metrics.py` and `ref_metrics.py`, `reconcile.py` (DOM measurement), `rhythm.py` (snap), `tex.py` (grain, cutpaper, crosshatch; halftone_fill returns a flat fill by house rule), `shapes.py` (sticker), `doodles.py` (sparkle and the doodle pack), `core.py` (tokens, SIZES, ACCENTS), `vision.py`, `whitespace.py`, `stylebank.py`, `dispatch.py`, `discodiwali.py`, `shikshaq.py`, `starrynight.py` and the `sn_*.py` Starry Night modules, `deckkit.py`, `runqueue.py`, `compare.py`, `brainweb.py`, `figread.py`.
Not present: `pieces.py` (named in the retired ENGINE.md FILES list); `finish.py` and its helpers; `engine/autofill.py` (its functions `density_map`, `dead_zones_merged` and `autofill_piece` have no definition anywhere in the repo; the DECISIONS entry that describes it is historical, and `build.measure_free()` is the measured-placement helper that does exist); `ledger.py` (spec only, see [[GENERATION_MAP]] §5).

---

## CREATIVE DOCTRINE (moved from ENGINE.md, 2026-10-08)

Moved from the retired [[ENGINE]] (its creative body, minus the stale FILES list, so this file holds the rules). Headings are demoted one level. Three corrections were made in the move (the helper line, the brand-memory callout and the pipeline label), and each is marked inline.

### THE ONE PRINCIPLE (read first)
**Every feature is a per-piece decision, chosen only when it serves that piece. NOTHING is enforced on every design.** Not dividers, not stat-rows, not doodles, not even spacing, not background geometry. Variety across pieces comes from making DIFFERENT choices — including subtraction. The engine offers a menu; it never force-feeds the whole menu. Force-feeding = boredom.

When building a piece, you DECIDE per layer what to include and what to leave out. A tidy divided stack and an asymmetric one-giant-focal piece with no dividers are both valid.

### DEFINITIONS
- **RHYTHM** = the felt pattern of emphasis and pause as the eye moves through a piece. Made by ANY of: size jumps (huge→tiny), spacing (tight cluster→big breath), repetition/echo, weight shifts, color beats, alignment changes. Even spacing is only ONE way; uneven/syncopated is often better. Rhythm can be one dominant focal with quiet around it, OR a run of repeated beats. Goal = intentional pattern by varied means — NOT a fixed band+divider template.
- **FRAMING** = how the composition is bounded and held: where edges, containers, breathing room sit. Decisions: full-bleed vs margin-framed; photo in hard border vs bleeding off-page; color block cropping type; negative space as frame; an element deliberately breaking the frame. Framing sets the stage; rhythm moves within it.

### THE 6 LAYERS (build bottom-up; each layer's features are OPTIONAL per piece)
0. **CANVAS** — size (feed 1080×1350 / story 1080×1920 / square 1080×1080); base (cream #F4EFE0 / ink #0A0A0A / one accent flood); texture (grain almost always; + optional halftone/color-wash). Never flat white.
1. **STRUCTURE / FRAMING** — pick the dominant move + framing: photo-hero, type-hero, big-number, torn/diagonal split, quote-card, meme, chip-scatter, manifesto-list, row-rhythm stack, focal-portrait. ONE move leads.
2. **PHOTO** — none / full-bleed / cut-out-tilted-framed / in-a-shape. Real assets only. Chunky white+ink border + hard shadow when framed. Scrim when text overlaps.
3. **TYPE** — headline NeutralFace 900 UPPERCASE; ≤1 Instrument Serif italic accent word; body Eina lowercase (short); labels JetBrains Mono UPPERCASE. Numbers can be heroes. Clear size cadence.
4. **ELEMENTS (energy)** — OPTIONAL: doodles (0–3, clean/rough, AQ-specific globe/leaf/paw/tree for fingerprint), snarky chips (dry lowercase asides in accent pills), micro-chips, stickers, dividers/rules, corner marks, background geometry. Use FEWER, intentional. Skip entirely on dense pieces.
5. **BRAND FURNITURE** — logo (bare colored wordmark, NO pill, light zones only; on dark pieces put it in a light top-bar/footer). handle. soft CTA. ≥1 fingerprint (real number/name/project).

### RHYTHM & FRAMING AS A MENU (not a rule)
`rhythm.py` offers an even-cadence band engine — use it WHEN a piece wants an even beat. Do NOT use it every time. Other rhythm tools: one giant focal + quiet space; syncopated/uneven gaps; repeated echo beats; a single color doing the pulsing. Dividers (`rule()`) are ONE optional way to mark a beat — reach for them occasionally, not by default.

### COLOR
7 accents, FREE rotation per piece (not category-locked — that's the website's rule, not social's). One accent leads per piece; teal #0E7C86 is the 7th, canon. Ink text on lemon/sky/mint-bright; white on the rest. No gradients. ~90% cream+ink / accents for the rest.

### VOICE (see brand memory for full banned list)

> [!note] Resolved 2026-10-08: "brand memory" points to [[VOICE]] §9 (the do-not-say list), which holds the banned-phrase material. The AQ-specific banned list is sourced in [[AQ_FACTS]] §12 (aq-master-brief).
Lowercase, dry, Hinglish ok, honest-as-warmth, never preachy. Soft CTAs only. No em dashes. No emojis on graphics (use ★/doodles). First names/handles only. ≥1 real fingerprint per piece.
**Full system (lane x audience x channel x intent, extends this single-register summary to every AQ surface): [[VOICE]]. Node map: [[CONTENT_SYSTEM]] §6.**

### PIPELINE (every piece) — manual authoring path; the encoded path is PIPELINE STAGES above
`author a spec` → `html_from_spec` → **`render()` runs `audit.py` (overlap + margin gate)** → if issues, fix placement (use `measure_free()` to find REAL gaps) → re-audit → ship. Never ship with overlaps. Intended overlaps (chip-on-photo) are whitelisted in audit.py.


### EXPANDED TECHNIQUE MENU (from board teardown — see [[INSPIRATION]] for the full breakdown)
All OPTIONAL, per-piece. Pick a few that serve the piece; never all.
- FRAMING: object-as-frame · map/diagram-as-layout · off-frame/bleed type (override safe-margin on purpose) · torn-paper note · signpost-pole · rounded-card container · two-zone color split.
- BACKGROUNDS (never flat): photo-bg+scrim · halftone everywhere · organic blobs edge-to-edge · pattern blocks (checkerboard/grid) · line-doodles drawn into the air · risograph grain · floating primary geometric shapes.
- TYPE: sticker-label staggered words · giant-serif hero · graffiti/marker display · angled solid type-blocks · numbered index · off-frame giant word · script/wave wordmark · repeating-text tape ribbon.
- FILL/ENERGY: varied-size doodle orbit · marker-scribble loops · speech-bubble tags w/ tails · starburst option badges · scalloped brand stickers · sticker-pile overlap on focal · repeated accent-shape motif · confetti bits · one leading hand-drawn arrow · big outline character bleeding off-edge.


### DESIGN REGISTERS (pick ONE per piece — this is how we get variety without chaos)
AQ flexes across registers; choosing a different one each time IS the variety strategy:
- (a) CLEAN-EDITORIAL: ruled header/footer, 1-2 accents, big sans headline w/ highlighter-block keyword, sparse doodles, one illustration. (carousels, credible content)
- (b) LOUD-SCRAPBOOK: maximal, per-letter multicolor bouncy type, marker annotations everywhere, faint bg letters, nothing empty. (youth-energy hype)
- (c) BENTO-GRID: multiple items as rounded cards on ink base, ONE recurring motif as glue, halftone photos, condensed headlines. (multi-event "this week at AQ")
- (d) STICKER-KIT: varied-font sticker pile (script/mono/keycap/name-badge) on neutral cream, unified by white cut-outline. (voice/phrase posts)
- (e) Y2K-EDGY: acid accents + pixel font + chrome 3D on ink, bento cards. (events like Disco Diwali)
- (f) MATISSE CUT-PAPER: flat organic shapes, NO black outlines, hand-cut irregular letters, type-sandwich or scattered-word framing. Warm, artsy, human. (welfare/community warmth, arts). A softer alt to heavy-outline sticker style.
Also: tonal sticker coloring (2-3 shades of ONE hue) reads more designed than all-rainbow — use it.

### CAROUSEL BLUEPRINT (from Chuckle deck; the scaffold for multi-slide)
- Rounded-card slide frames, consistent across slides = cohesion.
- ALTERNATE full-accent slides and cream/white slides = rhythm across the deck.
- One highlighter-block keyword per headline (clashing accent).
- Retro/real photos in rounded white frames; sticker-logo slap on slides; big accent-square stats.
- First slide = scroll-stopper (loud); interior = readable; last = CTA/recruit.

### TYPE-HERO VOCABULARY (vary per piece so headlines never repeat)
marker-lowercase · per-letter-multicolor-bouncy · ransom/patchwork · puffy-3D-bubble · glossy-script-sticker w/ crop-marks · baseline-chaos overlap · liquify/warp · squished-heavy-condensed · wide-tracked bubbly · highlighter-block keyword · pixel/8-bit accent · words nested between big letters · isometric-3D-keycap letters.


### EVENT/PARTY PLAYBOOK (Classico/Mershe/Brewdowner cluster — for Disco Diwali, Paradox, Starry Nights)
ink or one-flat-accent base · fanned tilted flyer-stack OR bento cards · oval/scalloped stamp callouts for key info · gag/humor objects for personality · echoed/offset title for motion · themed motif as glue (music notes, flowers) · duotone-tint photo cut-outs · mono meta in corners · 3-color discipline even when loud.

### SCHEDULE DEVICE (from Events Calendar ref — directly usable for AQ drive/event lists)
Rounded pill-row stack on ink: rounded display header card → "IN <MONTH>" pill row → stack of date-rows, each = colored number-pill + colored label-pill (per-row accent pair) → footer split-pill + URL/CTA + star gap-fillers. Super clean + fun for "this month's drives/events."

### MORE FRAMING/TYPE OPTIONS (round-3 adds)
Framing: net/string container drawn over object cluster · envelope-spilling-flyers reveal · themed cut-out pile (ONE theme unifies chaos) · type-sandwich (title top+bottom around center art) · scattered-word all-over balance · single-hero-illustration + whitespace (a valid CALM register — not everything must be maximal).
Type: ghosted repeat-word bg (texture + branding at once) · echoed/offset duplicate title (motion) · hand-cut paper letters · overlapping-flat-shape multiply color-mixing.
Principle: a THEME unifies a chaotic pile — pick ONE per collage. Duotone-tinting photo cut-outs unifies a busy piece.

### THE ANTI-EMPTY DEPTH LAW (learned: pieces kept reading "too empty")
Every dense piece = 4–5 stacked layers, and the BACKGROUND is never plain:
1. active background (texture/pattern/blobs/photo + faint line-doodles drawn into the air across the WHOLE field)
2. mid-layer objects at VARIED sizes (mix ~60px and ~160px, not uniform) filling every dead zone
3. gap-filler marks in every negative-space patch (scan all quadrants; no dead patch > ~200px)
4. focal (headline / sticker-label type)
5. foreground stickers/bubbles overlapping even the focal
Background-layer shapes/marks may sit BEHIND text (low z-index, not audited). Foreground doodles/chips/bubbles MUST dodge text (tagged .measure, audited). NEXT ENGINE UPGRADE: auto-place fillers in measured free zones so density isn't manual whack-a-mole.

### LAYER 4.5 — EYE CANDY (BRAND-NATIVE richness — adaptive, never imported)
CRITICAL: eye candy must be expressed through AQ's OWN visual language, NOT generic design tricks. AQ is FLAT bold color + THICK ink outlines + cream/ink base + hand-drawn energy + print texture. Chrome gradients, glossy speculars, glassmorphism, soft blurred shadows, 3D-extrude-with-light = WRONG, they break AQ's identity. Do NOT use them.

AQ's richness comes from MORE OF WHAT AQ ALREADY IS:
- DEPTH via HARD-OFFSET INK SHADOW (flat, chunky) — not soft/glossy drop-shadows. And via LAYERED FLAT CUT-PAPER stacking (offset flat copies), not 3D light models.
- TEXTURE via HALFTONE dots inside fills + GRAIN + RISO grit — not gradient-mesh sheen.
- LIFT via THICK BLACK OUTLINES doing the work — not speculars/highlights.
- ENERGY via per-letter color, marker scribbles, doodle density, more flat elements — AQ's "more" is more flat stuff + texture, never gloss.
- PUNCH via BOLD FLAT COLOR CONTRAST (e.g. neon-on-ink, accent-on-cream) — not chrome.
- SHIMMER via hand-drawn INK sparks/stars — not white glassy glints.

THE EYE-CANDY PASS (run after composing, all brand-native):
1. Give the focal + key stickers HARD ink offset shadow (6px) + thick outline. 2. Put halftone/grain INSIDE flat fills (no dead-flat). 3. Add layered cut-paper depth to 1-2 hero shapes. 4. One BOLD-COLOR-CONTRAST hero (not a chrome object). 5. Sprinkle hand-drawn ink sparks + doodles in gaps. If it looks glossy/3D/SaaS, it's off-brand — flatten back to ink+halftone.
Helpers: the named helpers do not all exist. Checked 2026-10-08: `grain` (tex.py), `cutpaper` and `crosshatch` (tex.py), `sticker` (shapes.py) and `sparkle` (doodles.py) exist. `finish.py` does not exist, so `grain_layer`, `halftone_in`, `cutpaper_stack`, `hardshadow_text`, `rich_panel` and `spark` are not in the engine. The brand-native rules still hold; build them from the existing helpers or add them as new code.

### EYE CANDY IS MODE-CONDITIONAL (from "Architecture of Attraction" analysis)
CORE PRINCIPLE: eye candy is a STRUCTURAL ASSET deployed differently per mode, never a global "make it richer" dial. The rule is CONTROLLED IMBALANCE — decoration deviates from the rigid grid, then RESOLVES back into a structured unit. Structure (ACC) = skeleton; eye candy = muscle/skin; the tension between them is the delight. Uncontrolled decoration = cognitive overload + distrust.

FIVE DEPLOYMENT MODES (pick per piece; each gives decoration a specific JOB):
1. GRID-GOVERNED POP (events: Disco Diwali, Starry, Paradox): rigid grid holds text/dates; eye candy (halftone, bursts, lightning, jagged lines) deployed as FRAMING ELEMENTS that CONTAIN a zone — "everything inside this border is the same chaotic zone." Decoration frames text, doesn't spread across whole design. Convey NO info itself.
2. MINIMALISM FILTER (ventures, credible: ShikshAq, About, process): grid IS the hero; extreme negative-space management; decoration reduced to functional enhancement + ONE accent color reserved for CTA only. Negative space is structural MATERIAL that gives content weight. (This is the Functional Saturation rule made visual.)
3. TYPOGRAPHIC ARCHITECTURE (headlines, brand: milestone, myth, stat): hierarchy set BEFORE images; decoration applied to LETTERFORMS themselves (color-in-letters, pop outline, non-linear paths, per-letter treatment). The word becomes an illustration. Each letter = a contained, modular graphic asset.
4. DATA NARRATIVE (schedules, timelines, recaps): grid NON-NEGOTIABLE, data aligns perfectly; decoration ONLY as directional cues — colored flags per type, connecting arrows/lines showing flow, icons as bullets. Flair DIRECTS movement + highlights the date, never replaces or distracts from the data point.
5. COMPOSITIONAL ASSEMBLAGE (collage, moodboard, "this week", scrapbook): implied Z-pattern reading flow; elements in groups drawing the eye across; delight comes from JUXTAPOSITION (realistic object next to abstract doodle) + overlapping + varying scale for depth. Every element = a "discovered artifact" arranged into a story. NOTE: this mode often has NO single shine-hero — density of equal-weight elements IS the effect (confirmed by corpus: maximal-collage pieces run one_shine_hero=false).

KEY CORRECTIONS this locks in:
- "Every piece needs ONE hero" is register-dependent — TRUE for modes 1-4, often FALSE for mode 5 (assemblage), where equal-weight density is the point.
- Eye candy must FRAME/CONTAIN/DIRECT, not just fill. Ask "what structural JOB does this decoration do?" before adding it.
- Controlled Imbalance: place a big playful element OFF-center, then re-establish balance with a structured block below/beside it. Never random.

### EYE CANDY IS RELATIONAL, NOT ADDITIVE (the real unlock)
The recurring "eye candy still feels flat" problem is NOT solved by adding more techniques/stickers/textures. Richness comes from how elements RELATE to each other physically. Three relational qualities:
1. DEPTH LAYERING / OCCLUSION: elements deliberately tuck BEHIND and IN FRONT of each other (sticker corner slides under headline; badge covers a photo edge; number sits half-behind a block). Intentional overlap = real depth. FLAT = everything on one plane. NB: accidental collision (my 15K over its own label) is the failure mode — overlap must be DESIGNED (big element clearly in front, small clearly behind, with a shadow/outline selling the layer order).
2. SCALE DRAMA BETWEEN NEIGHBORS: put a HUGE element right next to a TINY one. Even weighting = boring. The violent size contrast between adjacent elements IS the eye candy. (ref: giant Q keycap beside tiny letters; 300px number beside 14px label.)
3. REACTIVE PLACEMENT: elements ENGAGE neighbors — an arrow points AT something, a sticker sits ON a corner, text WRAPS an object, a doodle leans AGAINST a letter. Decorations must not float independently in their own zone; they must acknowledge what's next to them.

RULE: after composing + eye-candy pass, do a RELATIONAL pass — (a) pick 2-3 element pairs and make one clearly overlap the other with correct z-order + shadow selling the depth; (b) ensure at least one violent scale jump between neighbors; (c) make every decoration point at / sit on / lean against something real. If elements only float in separate zones, it will read flat no matter how textured.

### MANDATORY PREVIEW STEP (never ship an image without self-reviewing it first)
The collision auditor only catches overlaps + margins. It does NOT catch compositional basics that make a piece look wrong: dead quadrants, sparseness, over-cramming, bingo-card uniformity, flatness. These slipped through repeatedly (roadsign bingo-card, giantserif dead-right-half).
RULE: after EVERY render, run preview.critique() BEFORE showing the user. It flags:
- dead_quadrant: a quarter of the canvas nearly empty → spread elements there
- sparse (fill<0.32): scale elements up / add mass (NOT just filler — resize first)
- crammed (fill>0.85): remove/shrink
- flat (contrast<0.20): add dark type / bolder color
- uniform: even grid spacing+size → vary scale + add overlap (kills bingo-card look)
If any flag fires, FIX and re-render before showing. Target: fill 0.45-0.75, contrast >0.22, all 4 quadrants >0.12, non-uniform.
