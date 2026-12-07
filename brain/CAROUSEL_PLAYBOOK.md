# PHOTO CAROUSEL PLAYBOOK — real-photo Workflow B, batch-of-many mode

Origin: `scratchpad/gen_sunderbans8_carousel_v1..v6.py` (session 2026-07-23). This is the
reference implementation for any future real-photo carousel (event recaps, camp trips, field
visits — anything built from actual AQ photos rather than illustrated archetypes). Read this
BEFORE starting a new carousel; copy v6's helper block wholesale rather than re-deriving it.

This exists because the next ask is 20-30 of these in a batch, not one-offs. Everything below is
either (a) a helper that must not be re-invented per-post, or (b) a mistake this session made once,
fixed, and should never re-occur.

## The helper block (copy verbatim from `gen_sunderbans8_carousel_v6.py`)
- `logo_pill()` — **bare logo, no pill/border/background.** 56px height, `drop-shadow(0 2px 6px
  rgba(0,0,0,.5))` for legibility against any photo tone. (Earlier iteration had it boxed in a
  cream pill — removed on request; a drop-shadow alone is enough contrast on real photos.)
- `dots(n, active, accent)` — carousel position dots; the ACTIVE dot takes that slide's rotating
  accent color, not a fixed white. Threads the one recurring UI element through the accent rotation.
- `scrim_bottom(h, tint)` / `scrim_top(h, tint)` — black gradient + an optional faint accent-color
  wash (`{tint}4D` fading to transparent) layered underneath. Gives every slide's dark band a hint
  of that slide's color instead of reading flat black across a 20-30 post batch.
- `sticker(txt, accent, x, y, rot)` — the mono-label pill chip (ink border, offset shadow — same
  craft language as `build.chip()`).
- `index_tag(page_index, total, accent)` — small "01 / 05" pill in the scrim corner. **This is the
  only numeric claim allowed to be invented-looking** because it's literally true (real carousel
  position) — never repurpose this slot for a fabricated stat.
- `filler_set(spots, slide_seed)` + `VOCAB` (16 doodles) + `ACCENT_ORDER` (7-accent rotation) +
  `SIZES` — the systematic variety engine. `spots` is the only hand-picked input (photo-dependent
  free-zone anchors); kind/color/size/rotation are ALL derived from `slide_seed` so no two slides
  reach for the same 3 doodles out of habit. `connector()` draws a dashed line between the first two
  spots per slide — ties the scatter into a small constellation, purely decorative, zero collision
  risk since it lives inside the same pre-verified empty zone.
- **No `frame_border()`.** It was tried (10px ink border around the whole canvas) and pulled on
  request — reads as a "boxed screenshot," not a poster, on full-bleed real photos. Do not re-add
  it to this carousel style. (It may still suit an illustrated/flat-vector archetype — that's a
  Workflow A question, not this playbook's.)

## Per-slide checklist (do this for every one of the 20-30 posts, every slide)
1. **Look at the photo first.** Identify the genuinely empty zone (sky, wall, ceiling) — this is
   the only manual step, because it's the one thing that depends on actual photo content.
2. **Estimate the face/subject bbox** in script-space (photo is `W×H` = 1080×1350, PNG output is
   2x that). Keep every filler, sticker, and index tag OUTSIDE that bbox — not just "near it."
   A chip that touches hair or a shoulder edge still reads as a collision at 1:1 zoom.
3. **Check margin, not just face-clearance.** A sticker chip is ~120-200px wide depending on text
   length; placed within ~150px of the right/bottom canvas edge it WILL clip (`FREE CHECK` instead
   of `FREE CHECKUP` was this exact bug). If the only clear zone is edge-adjacent, drop the sticker
   into the bottom scrim band instead (guaranteed dark, guaranteed full-width, zero subject risk)
   rather than fighting for space in a cluttered sky pocket.
4. **Don't stack fillers where they were already dense.** The Sunderbans sky (img1/img2) ended up
   crowded (5-6 doodles in one small pocket) because `filler_set` was handed too many spots for how
   little clear sky the photo actually had. Count the real free area first; 3-4 fillers reads as
   "constellation," 6+ in a small pocket reads as clutter.
5. **Sticker copy must describe THIS photo, not a generic mood-word.** "Every plate, every form" on
   a photo with neither plates nor forms visible was a real miss — the caption should survive
   someone comparing it side-by-side against the actual image. Prefer echoing/complementing an
   existing caption over duplicating it verbatim.
6. **Never let a sticker/tag invent a fact.** "day 1/8" implied an 8-day itinerary nothing
   established — swapped for the truthful, derivable "01 / 05" carousel-position tag. If a number
   isn't literally knowable from the shoot, don't put it in a chip.
7. Render → `Read` the PNG → walk this checklist against what you SEE, not what the code intended.
   The static preflight gate (`CLEAN ✓`) only catches off-canvas/undefined-var/named collisions in
   the manually-maintained bbox list — it does NOT know a chip sits on a face, because faces aren't
   tracked as elements. That check is only ever caught by looking.

## Failure classes found in the 2026 workshop batch (2026-08-07, 8 carousels from Drive photos)
These are additions to the per-slide checklist above — each was caught by the looking gate once
and is now either an encoded rule or a standing instruction.

8. **Never hand `plan_spots` a FULL-WIDTH top exclude band.** `background_grid` only keeps free
   regions that touch the top edge, so a `(0,0,W,190)` logo band severs every candidate region
   from that edge and starves the photo to zero spots (measured `free_fraction` 0.004). Exclude
   the logo box and the dots box *individually* — shape the exclusion like the UI, not like a
   stripe. Encoded as a self-test in `scratchpad/test_vision_starve.py`.
9. **Zero spots must never be silent.** `plan_spots` returning `[]` renders a slide with no craft
   layer at all, and every gate still prints CLEAN because nothing is off-canvas or colliding —
   nothing *exists*. Use **`vision.plan_spots_relaxed()`**, which escalates `busy_pctl`
   (45 → 55 → 65 → 75) before giving up and prints a `starved` warning when it still fails.
   Subject safety is unchanged at every rung — the topology test and skin veto still run.
10. **Pick the accent first, contrast second.** Passing `[accent, white, ink]` to `pick_visible`
    ranks purely by luminance delta, so every bright wall got near-black ink — and a thin dark
    stroke on textured concrete reads as *dirt*, not decoration (the §10 rule again). Test the
    accent alone against the local luminance; fall back to white/ink only if it fails.
11. **Doodles need the hard shadow on photos.** Without `drop-shadow`, a stroke doodle laid over a
    textured wall reads as a scuff on the photograph rather than an object placed on top of it.
12. **Hair is not background.** vision's skin veto protects faces, but dark smooth hair scores as
    low-busy background, so doodles land on a child's head and the gate says CLEAN. On tight
    portraits, pass a per-photo `extra_exclude` box. **Measure that box off a render — do not
    estimate it**; the first guess on `smile_notes_mba/01.jpg` started too far right and the
    doodles landed on hair a second time.
13. **Check the source photo for mirroring and bleed-through.** A Valentine's card slide shipped
    with its greeting reading backwards (reverse-side ink showing through the paper), and the
    caption pointed straight at it. Read any text visible IN the photo before writing copy about it.
14. **Cover and closer must not be the same frame.** Consecutive shots of one group (`03.jpg` /
    `04.jpg` on the footbridge set) read as a duplicate when used as cover and last slide. Pick
    from different moments, or drop one.

15. **Photo-poor events get a TYPE SLIDE, not padding.** Two 2026 workshops had 3 and 1 usable
    frames. The only honest options are a shorter carousel or a non-photographic slide — never a
    near-duplicate frame used twice, and never invented imagery (§9). `render_type_slide()` in
    `scratchpad/carousel_2026/build_carousel.py` is the pattern: cream ground, the row's OWN
    `key_statistic` set as the display hero, an accent block anchoring the lower band, the normal
    craft layer, and the same logo/dots/index/footer furniture as a photo slide. A 1-photo event
    becomes a legitimate 3-slide post.
16. **Space a type stack by the hero's MEASURED height, never a constant.** The body line is
    positioned at `hero_y + (line_count × font_size × line_height) + gap`. A fixed offset put the
    body on top of a 4-line hero's last line — the same §10 failure as the stacked plates.
17. **Put the big accent block where the type ISN'T.** Top-right looks natural but sits in the
    hero's column, so any wide statistic runs straight over it. Bottom band works: it anchors the
    empty lower half and collides with nothing.
18. **Do not whitelist a collision pair on a layout where nothing should overlap.** v1 of the type
    slide passed `collision_ignore={('hero','accent_field')}` "because they're layered" — which is
    exactly what hid the real overlap. Removing the whitelist made preflight report the genuine
    bug immediately. Whitelist only overlaps that are by DESIGN (tags-on-hero, sign piles).
19. **Read the gate's output, not your grep of it.** A doodle sitting inside the accent block was
    correctly reported as `collisions: [('accent_field','doodle3',58,58)]` and was missed only
    because the run was filtered for the wrong keyword. `preflight` prints `ISSUES:` — grep for
    that, or don't filter at all.

## Batch-of-many operating notes (for the 20-30 run)
- **One slug per event/post**, versioned the normal way (`out/versions/<slug>/vN/`). Don't reuse
  `slide_seed` values in a way that makes every post's rotation identical — vary the STARTING
  `slide_seed` per post (e.g. seed the first slide of post N at `N` instead of always `0`/`1`) so
  batch output doesn't visually repeat the same doodle-kind/accent pairing across posts even though
  each individual post is internally systematic.
- Keep the source photos for each post in its own `scratchpad/carousel_<slug>/src_images/` folder,
  mirroring this session's `scratchpad/carousel_sunderbans8/`.
- Every post still owes the full looking gate ([[VISUAL_REVIEW]]) AND the standing
  `/canvas-design` companion-art rule (CLAUDE.md preamble) — batch size does not waive either.
- If a NEW general failure class turns up during the batch (not covered by the checklist above),
  stop and add it here per CLAUDE.md §8 before continuing — that is what keeps the 30th post better
  than the 1st, instead of just as error-prone.

## See also
This playbook is the one surface where the wider voice system is already running, in practice:
§5 ("sticker copy must match the actual photo") and §6 ("never let a sticker/tag invent a fact")
map to [[VOICE]] §1.7 (copy must survive the photo) and to §1.5 and §2 (never fabricate a fact). The fingerprint rule is [[VOICE]] §1.6 — this
playbook did them first, by hand, before they had a name. [[IDEATION]] treats "always/usually a
carousel" as a post-type property (§5a) and points back here as the built implementation. Node
map: [[CONTENT_SYSTEM]] §6.

## Impact carousel from a funded-project photo dump (2026-11-30) — `scratchpad/aq_starry_impact_carousel.py`
Six AQ-house slides (cream, welfare mint) on a 2x2-torn-grid + arc-text inspo; JPEGs in `sample_outputs/aq_starry_impact/`. Method: a wrapper div carries `drop-shadow` and its child carries the jagged `clip-path`, so the hard ink shadow follows the torn edge; arc text is an SVG `textPath` on an S-curve with `textLength` so any caption spans the curve (short captions need a bigger font, or the letters spread). Lessons: (1) a photo's own banner outranks the folder you assumed: the "medical camp" frames read PATHER SATHI, so the slide was captioned for what is visible, not the trip name; (2) the Drive public-page scrape returns only the first page of a large folder: for 60+ items list through the Drive connector and pull stills with `drive.google.com/thumbnail?id=ID&sz=w1400`; (3) a funding claim (revenue -> projects) comes from the requester, not the photos, so no figure or head-count is printed: an amount slide needs the real number; (4) nearly every frame shows children: consent check with the partner organisations before posting.

**v2, Disco Diwali branding (2026-11-30, user: "i dont want pictures to be visible behind the text")**: `scratchpad/dd_starry_impact_carousel.py`, JPEGs in `sample_outputs/starry_impact/`. The AQ-cream v1 (`aq_starry_impact_carousel.py`, kept for its photo sources and `torn()`) ran its arc text OVER the photos. Rule now encoded: the grid is 760px wide so a margin is left each side; the text climbs the left margin, rides the gap band between the torn rows and rises up the right margin, and `check_clear()` RAISES if the glyph footprint comes within 10px of a photo. Lessons: (1) check the glyph FOOTPRINT (caps stand on the LEFT of the direction of travel and hang ~6px below), not a circle around the path: the circle version failed a layout that was visibly fine; (2) text rotating round a tight turn crowds on the inside of the curve (D/A, K/H collided), so the turn needs a wide radius, which costs margin: move the grid, not the text; (3) text on a path that starts at x=18 loses its first letters off the canvas because on a vertical run the glyphs extend to the LEFT of the path.
**v3 (2026-11-30, "make a cover slide, remove the blue shades")**: added a cover (three tilted print frames up top, the title block on clear black BELOW them, no text over a photo) so the carousel is 7 slides, and dropped the navy diya plate from every slide: ground is now pure black + string lights + gold dust + grain. `ground()` in `dd_starry_impact_carousel.py` is the no-blue Disco ground.
**v4 (2026-11-30, "a separate slide for every subfolder from folder B")**: 9 slides = cover + one slide per folder-B subfolder in date order (Pather Sathi 13/14/21 Dec, Cookie Campaign, Aim Foundation 17 Dec, Amader Pradakhep 20 Dec) + the medical camp + the closer. A subfolder can hold SUBFOLDERS: `Cookiw Campaign` showed 0 photos on a scrape because its images sit in four sub-subfolders (Barrackpore is empty), so list a folder through the Drive connector before calling it empty. Folder names carry the dates used in the captions. The Cookie Campaign frames are door-to-door hand-offs to private residents: captioned with the folder name only, no claim about what the campaign was.
**v5 (2026-11-30, "use this inspo instead")**: the arc-text torn grid was replaced by the GIFT-BOX inspo: `scratchpad/dd_starry_impact_gift.py` (imports the ground and photo loader from `dd_starry_impact_carousel.py`). 2x2 photo cells (3 photos = a wide top cell and two below) inside a red ribbon rectangle with a crossing ribbon and a looped bow, drawn as strokes through an `feTurbulence` displacement so it reads as crayon; headline (name in white, date in gold) above the bow so no text touches a photo; copper heart and star stickers on the bottom corners. Lessons: string lights crossing a thin gold date line made it unreadable, so these slides drop the lights and keep the gold dust; the cover keeps its bottom edge clear (no corner stickers or arrow) because its subtitle sits there; headline size is fitted to the width (`fit()`), not set per slide. The v4 arc-text script remains for its ground and photo sources.
**v5b (2026-11-30, "use the all for charity sticker")**: the ALL FOR CHARITY / LIVE / AQUATERRA badge (`engine/assets/disco_diwali/live_badge.png`) replaces the copper heart on every slide, bottom-left over the box corner at 160px, tilted -6 degrees, on an OPAQUE black tile (the asset is semi-transparent and washes out over a photo or the ribbon). It says LIVE and carries a blue wordmark: supplied as is, flagged to the user because the post is a throwback.
**v6 (2026-11-30, "badge top-left, remove the bottom tag, adjust every element, cover looks different")**: the badge moves to the top-left corner (170px, -4 degrees, opaque black tile), the bottom handle is gone, and every element is re-placed around that: on content slides the headline sits in a band to the RIGHT of the badge (name white, date gold, sized by `fit(width=780)`), which frees the top and lets the ribbon box grow from 764 to 906px tall; the swipe arrow moved left so it clears the corner star. The COVER is a separate composition (`cover()`): a fan of three tilted prints with a crayon bow across the middle one, then a two-line STARRY / NIGHT title at 200px on clear ground and a gold subtitle. When asked to make a cover "look different", change the composition (a fan, a giant title), not just the headline.
**v6b (2026-11-30, "remove slide numbers")**: the NN / 09 index tag is no longer drawn on any slide (the `idx_tag()` helper remains in `dd_starry_impact_gift.py`, uncalled). Dropping it also removes the playbook's "truthful index" element for this carousel.
**v7 (2026-11-30, "and more slides to the medical camp")**: the single medical-camp slide became three (8 check-ups at the table, 9 the camp team in the hall, 10 drawing with the kids) from Drive folder A, so the carousel is 11 slides; the old slide mixed in a school classroom and a river sunset that are not demonstrably part of the camp, so those frames are dropped. Pick camp frames from a contact sheet BY LOOKING: the same hall group photo exists in a dozen near-identical frames. The last-slide rule (`idx != LAST`) is derived from the job list, not hard-coded. The banner in the frames names the partner (Pather Sathi) and carries partial place text, which is not captioned.
**v8 (2026-11-30, "medical camp should go first")**: order is now cover, the three medical-camp slides (Drive folder A), the six slides of the folder titled "Merry Miracles 2025" (Drive folder B) in date order, then the closer. The link the user sent "to include" was folder B itself, already in the carousel: re-list a folder before assuming a pasted link is new (it had the same six subfolders). Folder B's own title, Merry Miracles 2025, is a campaign name the copy does not yet use.
**v9 (2026-11-30, "a slide for Sundarbans 8.0 and Merry Miracles 2.0 as a divider")**: two typographic chapter dividers (`divider()` in `dd_starry_impact_gift.py`): no photographs, the name in white, the edition number at 400px in gold, a crayon bow above, copper star and heart below, the badge top-left. The carousel is now 13 slides: cover, divider Sundarbans 8.0, the three medical-camp slides, divider Merry Miracles 2.0, the six folder-B slides, the closer. `sequence()` builds the order, so slide numbers (file names, the last-slide arrow rule) come from position, not from a hand-kept number. The user's "Sundarbans 8.0" confirms Drive folder A is that trip; "Merry Miracles 2.0" is the user's wording for the folder the Drive titles "Merry Miracles 2025". "Part one / Part two" kickers are structure, not facts.
**v9b (2026-11-30, "include photos as well, this looks weird, and remove part one part two")**: the type-only dividers were rejected: a typographic divider next to nine photo slides read as empty. Dividers now carry photographs: the name in the band beside the badge, the edition number at 400px in gold under it, a fan of three tilted prints with a crayon bow BELOW all the type (Sundarbans 8.0: river sunset, camp banner, check-up; Merry Miracles 2.0: tree drawing, selfie, group). The Part one / Part two kickers are gone. Rule of thumb: in a photo carousel every slide, dividers included, carries a photograph; keep it off the type by giving the type its own band.
**v9c (2026-11-30, "reduce the size of 8.0 and 2.0")**: the divider numerals drop from 400px to 280px; the fan moves up and in (a rotated 420px print at x=630 ran to the canvas edge, so the prints are 400px at x 44 / 616 and the middle one at x 340). Shrinking one element frees space: re-flow the neighbours rather than leaving a gap.
**v9d (2026-11-30, "it still looks weird, make it look like the cover slide")**: two rounds of bespoke divider layouts (type-only, then a type band plus a lower fan) were both rejected. The divider is now the COVER's composition re-used: same three-print fan at the same coordinates, the crayon bow over the middle print, the star and sparkles, the title stacked below (name in white sized to fill the width, edition number in gold at 230px). Lesson: a chapter divider in a series should be the cover template with new words and photos, not a new layout; reuse the coordinates instead of inventing a sibling.
**v10 (2026-11-30, user sent https://www.ngoaquaterra.com/projects)**: the site is a client-rendered app (curl returns a shell; load it in a headless browser). It supplied the missing real figures: the divider slides now carry a supported fact line each (Sundarbans 8.0: 120+ medical check-ups, 4 doctors, 15 volunteers; Merry Miracles: 35 kids made Christmas cards on day one at Pather Sathi, 4 volunteers). Facts are recorded in `brain/AQ_FACTS.md`. Place fact lines from the numeral's real glyph height (about 0.82 x font size), not its box, or they touch it.
**v11 (2026-11-30, "merry miracles and sundarbans entries only")**: the carousel is cut to the entries the site (`ngoaquaterra.com/projects`) actually names Merry Miracles or Sunderbans: Sunderbans 8.0 (/512), Merry Miracles Day 1 (/516), Day 2 (/517), Merry Miracles 3 (/520, the Aim Foundation Santa masks). Cookie Pass On, Stocking Decoration (Amader Pradakhep) and Art & Craft (21 Dec) are separate entries and are out, and so are their photos (even on the cover and divider: a frame from a dropped entry is still that entry). Slides carry the SITE's entry names and dates. The Drive folder title (Merry Miracles 2025) is broader than the site's entries: when a folder and the site disagree about what belongs to a campaign, the site's entry list is the source. 10 slides.
**v12 (2026-11-30, nine Instagram post links)**: the posts are AQ's own and show Merry Miracles was a SERIES that INCLUDES the cookie campaign (15 Dec), the Amader Pradakhep wishing tree (20 Dec) and the 21 Dec Pather Sathi stories, which the previous cut (by the website's titles alone) had wrongly removed: restored. Lessons: (1) check the org's own posts before cutting a campaign by the site's entry titles; the site and the posts disagree on numbering (second/third/Day 5/Merry Miracles 3) and on the Sundarbans date (13 vs 14 Dec), so slides carry NO ordinal and the camp slide carries NO date; (2) headlines name the activity the caption describes (Making Christmas cards, The cookie campaign, Santa mask workshop, The wishing tree, Christmas stories) with place and date in gold; (3) Instagram post pages expose caption and image in their og:meta without a login in a headless browser, except one that redirected to login. Not built: the 19 Dec Science City winter camp (no photos supplied) and the login-walled post.
**v13 (2026-11-30, "include stats and numbers")**: figures added, all from the project pages (ngoaquaterra.com/projects/512, 513, 515-523): a Sundarbans 8.0 'by the numbers' slide in the gift-box layout (120+ medical checkups, 4 qualified doctors, 15 volunteers, 25K+ in donated medicines and stationery, no currency symbol because the page gives none) and a one-line strip under each Merry Miracles slide (35 kids and 4 volunteers on 13 Dec, 35+ and 5 on 14 Dec, 20 cookies at each stop on 15 Dec, 3 and 3 at the Santa masks, 25 and 5 at the wishing tree, 35 and 5 on 21 Dec). Deliberately NOT done: any total across events (kids and volunteers would double-count and the activities differ), any Starry Night revenue figure (none exists in the repo or on the site). The 21 Dec and 20 Dec figures come from entries the site titles Art & Craft and Stocking Decoration, which the Instagram posts describe as Merry Miracles workshops.
**v14 (2026-12-01, screenshots of two Science City posts)**: two slides added in date order after the Santa masks (16 slides): Winter camp, Science City, 19 Dec (Day 7, with @vjmkolkata) and Science City tour, 20 Dec (Day 8, with 400 children, per the caption). Photos come from phone screenshots of the posts, so they are cropped to the photo only: the Instagram app viewer's counter pill, mute button and tag icon sit in the photo's corners (crop y 465..1190 of 1600), the Chrome viewer's carousel arrows sit mid-height at the side edges (crop x 72..648), and the letterboxed group photo is cropped to its own rectangle. The cover graphics (type baked into the photo) are not used, because no photo may sit behind type. Volunteer handles tagged in a caption are personal accounts and are not printed. The 20 Dec caption credits three partners (@vjmkolkata, @emami_foundation, @ngo.smilemakers); the slide shows none of them yet.
**v15 (2026-12-01, "3rd slide looks weird")**: the Sundarbans 8.0 numbers slide had no photo (every other slide has one), numerals touching the ribbon edge and labels at uneven heights because they were centred in boxes of different content. Rebuilt in the cover's family: title in the band beside the badge, a fan of three camp prints with the crayon bow, then the four figures in a 2x2 on clear black with numerals and labels on shared row baselines (110px numeral, 28px label). Lessons: a numbers slide in a photo carousel still needs a photo; set labels at a fixed offset under a fixed-height numeral, never centre them in a flex box; a long label wraps with <br> (a 27-character label at 28px overflowed the right edge); keep decorative stickers out of the title band (the first star landed on '8.0').
**v16 (2026-12-01, "make the second slide look the same like before; change the last slide and make it look like the cover slide")**: (1) the Sundarbans 8.0 divider drops its two fact lines and returns to the plain cover-style divider (title at 850, numeral 230px), because slide 3 now carries those figures; `divider()` switches metrics on whether it has fact lines. The Merry Miracles 2.0 divider (slide 7) still has its two lines, so the two dividers differ: say so if they should match. (2) The closer is built with `cover()` (now parametrised: kicker, two title lines, optional subtitle, vertical offset): fan of three prints (camp team, Starry Night party, Santa masks), crayon bow, star, kicker STARRY NIGHT in gold and the title A PARTY, / WELL SPENT sized to the width (135px, not the cover's 200); no subtitle, so the title block sits low and the fan is pushed down 90px to balance. The closer no longer takes the gift-box layout, so the swipe-arrow rule is moot.
**v17 (2026-12-01, "mix the 2nd and 3rd slide and remove the 3rd slide")**: the Sundarbans 8.0 divider and its numbers slide are ONE slide now (slide 2; the carousel is 15): the numbers layout (title band beside the badge, fan with the bow, four figures in a 2x2) carrying the divider's look (SUNDARBANS white, 8.0 gold via `gold_tail`, the river-sunset / banner / check-up fan). The 'divider' item type is still used by Merry Miracles 2.0 (now slide 6), so the two chapters no longer share a format: say so if they should.
**v18 (2026-12-01, two requests)**: (1) 'use the layout of the 2nd slide': the Merry Miracles 2.0 chapter slide (slide 6) now uses the numbers layout like slide 2 (title with gold 2.0, fan with the bow, four figures in a 2x2). Its four figures are each from ONE event and labelled with it (400 children at Science City, 35 kids made cards, 25 kids at the wishing tree, 20 cookies at each stop), never a total. (2) The user sent 20 screenshots of AQ's own Sundarbans 8.0 post (14 Dec 2025, 20-slide carousel of professional photos) with no text: read as 'use these for Sundarbans 8.0'. They replace the old phone photos on slide 2 and the three camp slides (A medical camp, The camp team, With the kids; 'Drawing with the kids' is renamed because the new frames show kids in class and at a doorway, not only drawing). Cropped to the photo only: y 385..1105 of the 1600px screenshot drops the counter pill, mute button, tag icon and baked AQUATERRA watermark; the group-at-sunset frame is cropped y 330..1105 to keep every face. The cover graphic (type baked into the photo) is not used. Unused frames: older woman in blue, a child receiving a tilak, a laughing woman, a dark volunteer portrait.
**v19 (2026-12-01, "the 2nd and 6th slide looked better before")**: both reverted. Slide 2 is the numbers slide with the ORIGINAL camp photos (river sunset, banner group, check-up) again; slide 6 is the cover-style Merry Miracles 2.0 divider with its two fact lines again, not the numbers layout the user had asked for one message earlier (they asked, saw it, and preferred the divider: when a requested change is rejected on sight, revert it without argument). Slides 3 to 5 keep the Sundarbans-post photos. The numbers-layout code for Merry Miracles is gone from `sequence()`; `stats_slide()` is still used by slide 2.
**v20 (2026-12-01, "make the sundarbans slide look like the merry miracles slide")**: slide 2 is the cover-style divider again, the same template as slide 6: SUNDARBANS in white, 8.0 in gold at 230px... (both chapter slides share `divider()` and its fact lines: 120+ medical checkups / 4 doctors and 15 volunteers; 35 kids made Christmas cards / day one at Pather Sathi and 4 volunteers). The 25K+ donations figure (currency not stated on the page) is no longer on any slide; it is in AQ_FACTS.md. The numbers-layout `stats_slide()` is now unused by the sequence.
