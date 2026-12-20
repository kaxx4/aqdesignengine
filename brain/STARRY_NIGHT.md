# STARRY NIGHT 3.0 (2026): the format

## 0. THE STARRY NIGHT DESIGN LANGUAGE (owner-approved, 2026-11-30). READ THIS FIRST.
Owner: "whenever I say starry nights design language, use this design." This section SUPERSEDES the
proposals in sections 1-9 below (kept as history). Build with **`engine/sn_poster.py`**:
`python engine/sn_poster.py [kind ...]` renders to `out/starry_night/sn3/<kind>.png` (2x).

**Source of truth:** the owner's poster `training_samples/starry_night/ref_sn20_poster.webp` and the
owner's own exports in `engine/assets/starry_night/kit/` (copied from the owner's "SN assets" folder).
**Use the owner's assets as they are. Never rebuild the title or re-draw an element the kit has.**

| Layer (bottom to top) | What | Kit file |
|---|---|---|
| ground | pure black | - |
| stars | tiny gold stars, full bleed | `stars_overlay.png` |
| lights | the owner's bulb garland, top corners and down the right edge | `lights.png` |
| title | "starry" over "Night 3.0" (gold star and sideways 3.0 included), tree + snowman left of Night; moves and scales as ONE block | `lockup_starry.png`, `lockup_night.png`, `tree.png`, `snowman.png` |
| info | NeutralFace, centred: regular lines then bold lines; tracking TIGHTER than default (owner: "neutral face spacing less", `TRACK = -0.02em`) | fonts in `engine/assets/fonts/` |
| pile | gifts bleeding off the bottom; canes BEHIND the gifts, holly ON them | `gift_1..3.png`, `candy_cane.png`, `holly.png` |
| footer | ALL FOR CHARITY / LIVE / AQUATERRA strip, bottom centre | `footer_strip.png` |
| top | the owner's noise + glitch-line layer, `mix-blend-mode: difference`. Specks the black, bites the white type. NEVER drop it. | `diff_layer.jpg` |

**Texture rule.** The owner re-textured my bento elements and uses theirs: every colour EDGE is
jittered (outline and inner seams), fills stay flat. For a NEW element with no owner export, run
`engine/sn_rough.py` (`rough(img)`, tuned against the owner's gift) so it matches the set.

**Kinds built** (`sn_poster.KINDS`): announce (the owner's poster), venue (2026-12-05: the owner's venue photo in a perforated stamp + their Google Calendar screenshot redrawn as a kit-style card, `kit/icon_card_calendar.png` via `sn_icons.py card_calendar`; the photo lives in the git-ignored `engine/assets/starry_night/photos/venue_60_chowringhee.jpg`), details (2026-12-05: calendar, clock and map-pin icons over date, time, venue; icons are drawn by `engine/sn_icons.py` in the kit's palette and roughened with `sn_rough`, saved as `kit/icon_*.png`; the pin column prints `FACTS["venue_short"]` exactly as the owner supplied it, without ROOFTOP), save_the_date, countdown (day count
computed from `EVENT_DAY`), tickets_open, sold_out, story (9:16, link-sticker band left clear), wa_dp
(square, title centred inside the circle crop). Not yet: carousel, a separate WhatsApp poster.
**Facts** live only in `sn_poster.FACTS` (4 PM TO 9 PM (owner correction 2026-12-05, was 5 PM; 2026 year added), 60, CHOWRINGHEE BANQUETS, ROOFTOP (owner correction 2026-12-01, was Sky Turf), 28TH DECEMBER (owner correction 2026-12-01, was 26th), ALL FOR
CHARITY), taken from the owner's poster. Change them there.

Status: **format module built, 8 announcement variations rendered, awaiting owner pick** (2026-11-30).
Module `engine/starrynight.py`; posters `scratchpad/sn3_variations.py`; JPEGs `sample_outputs/starry_night/hero_*.jpg`.
Owner ruling: Starry Night 3.0 gets its OWN identity, not AQ house style and not Disco Diwali.
First deliverable: announcement poster, feed 1080x1350. No event facts are confirmed: every
date, venue, DJ and price is a placeholder (`DATE TBA`) until the owner gives it.

## 1. Wordmark (owner draft)
`engine/assets/starry_night/wordmark_v0.webp`, 1674x1411, RGB, **no transparency** (black is
baked in, so it only sits cleanly on a pure-black ground until a transparent PNG/SVG exists).
- "starry / night 3.0", two lines.
- Three letter treatments mixed on purpose: white blackletter lowercase (s, a, g, t), rough
  white hand-marker caps (N, Y), candy-cane red/white diagonal stripes with a glitter grain
  (t, R, R, i, h, 3.0).
- A yellow star is the dot of the i. "3.0" is stacked vertically at the end of line 2.

## 2. Inspiration (owner: "my absolute faves", 5 images, in `training_samples/starry_night/inspo_1..5_*.jpg`, numbered as below)
| # | What it is | What to take |
|---|---|---|
| 1 | Crystal Christmas tree (Sheerin) | charcoal ground with a soft vignette; one huge faceted tree in green/red/white prism gradients; an asterisk star on top; small clean grotesk type; date in brackets `< 2024 >`; vertical side label |
| 2 | Baubles and string lights | black ground; airbrushed GRAINY-GRADIENT baubles and bulbs; a grey wire tangled through everything |
| 3 | Stars, gifts, baubles (Polya) | near-black ground with snow speckle; grainy red/pink/green objects in an overlapping pile; white chalk loops orbiting the pile; hand-drawn snowflakes and 4-point sparkles; tiny labels in all four corners |
| 4 | Christmas bento grid | flat tiles (red, pink, lavender, holly green, cream) each holding one icon: candy cane, bauble, gifts, lights, tree; stipple grain |
| 5 | "ho ho ho" | deep green ground; giant tilted cream type as the hero; snow speckle; red gift and bauble |

**The thread through all five:** a dark ground, objects shaded with a grainy/stippled gradient
(not flat, not glossy), snow speckle, white hand-drawn line accents, and type that is either
huge or tiny, never medium.

## 3. Proposed identity (awaiting approval)
- **Ground:** near-black night (`#0B0B12`) with fine white snow speckle. Pure black wherever the
  v0 wordmark sits, until a transparent file exists.
- **Palette:** snow white, candy red (from the wordmark), pink, holly green, star yellow (used
  ONCE per piece, like the star on the i).
- **Signature move:** grainy-gradient ornaments (baubles, stars, gifts, bulbs), made in SVG as a
  radial gradient with a noise-dithered edge, so the look is a rule, not hand-painted.
- **Line layer:** white chalk loops, hand-drawn snowflakes, 4-point sparkles.
- **Type:** the wordmark is the hero. Info in a small clean grotesk; dates in brackets
  `< DATE TBA >`; tiny labels in the corners. "BROUGHT TO YOU BY NGO.AQUATERRA" on every creative.
- **Not used:** Santa, snowmen and people figures (no real asset; would need illustration).

## 4. Announcement poster v1 (plan)
Wordmark top-centre at hero scale; below it an overlapping pile of grainy baubles, stars and
gifts tangled in a string-light wire with a white chalk loop orbiting it (inspos 2 + 3); corner
labels; `< DATE TBA >`; AQ credit line.

## 5. The format module (`engine/starrynight.py`, 2026-11-30)
Owner: "work in layers like DD, a bg pattern, styled elements and everything else". A poster is
BASE (z 0-3: ground + pattern `snow|starfield|candy|knit|hoho|vignette|none`, faded by `fade=`
`center|top|bottom|edges`) -> ELEMENTS (z 4-16: `bauble bulb star gift candy sparkle snowflake ring
chalk_loop wire prism_tree asterisk`, plus `garnish()` which hangs baubles, threads a light wire
through the line gap and scatters sparkles AROUND the hero, never on it) -> LOCKUP (z 18-21) ->
INFO (z 22+: `date`, `credit`, `corners`, `text`) -> FINISH (z 30: film grain + vignette).
`FACTS` is the only source of printed claims (date is TBA).

**The grainy-gradient look is a rule:** every object is a radial gradient, displaced by noise
(`#grain`), plus two STIPPLED layers (`#dots`: noise thresholded into dots) for a rim in a second
colour and a highlight. A smooth gradient alone read as glossy 3D, not as the inspos' airbrush.

## 6. Logo marks
- **Owner's draft, cut and recoloured** (`build_marks()` -> `engine/assets/starry_night/marks/`):
  classic, evergreen, gold, frost (stripes recoloured, white/star/glitter kept), oneline,
  no_suffix (3.0 ERASED not cropped: the Y overhangs), three (the candy 3.0, used by `stamp()`).
- **Fresh-font hero** (owner: "modify the logo with fresh fonts just keeping the vibe ... making it
  the hero with tons of elements"): `hero(p, x, w, y, palette=classic|evergreen|frost|gold|rose)`.
  Same recipe as the draft: blackletter lowercase (Old English Text MT), marker caps (Ink Free, thickened
  with a same-paint stroke and the chalk filter), candy-stripe pattern fills, a yellow star as the dot
  of a dotless i, 3.0 in candy marker. Width-driven: the font size is solved from fontTools advances.
  **Fonts are Windows system fonts and are NOT in this public repo** (licence); they load from
  C:/Windows/Fonts at render time. Lessons: the owner's VERTICAL 3.0 stack fell apart at font size
  (the 3 landed on the Y, the dot vanished), so 3.0 is set on line 2; place info from the hero's
  returned box (`box[1] + box[3]`), never a fixed y: three posters collided before that.

## 7. The 8 variations (announcement, feed)
a_night (starfield, hanging baubles, wire) · b_crystal (inspo 1 prism tree) · c_lights (inspo 2) ·
d_pile (inspo 3, corner labels) · e_candy (stripes fade from top) · f_knit (sweater argyle, evergreen
palette, credit on a pill: bare text on the knit was weak) · g_hohoho (inspo 5, hero on a tilted
black band) · h_bento (inspo 4). First round without the module: `scratchpad/sn3_variations_v1.py`.

## 8. Kit v2 and the redesigned announcement (2026-11-30, owner feedback on the 8)
Owner: a's direction but more happening and better made; keep the crystal tree; d's soft blurry
objects; our own winter elements; a deeper bg like last year's 2.0 (deep green, big spotlight glows,
snow speckle with tiny trees; shared in chat only); the wordmark bolder and sexier; then the same
use cases as Disco Diwali (announce, save the date, countdown, tickets open, sold out, story, WA
poster, WA DP, carousel).
- `engine/sn_winter.py`: a 14-icon winter set (bell, mitten, mug, holly, pinecone, stocking,
  snowglobe, skate, moon, icicles, gingerbread, candle, pine, crystal) and `deep_base()` (5 layers).
  Looked at on a sheet and judged clip-art (small cartoon details, emoji proportions); kept for
  small accents only, NOT the hero language. The tiled motif layer read as wallpaper: off (motif_op=0).
- `engine/sn_kit2.py` is the hero language: TWO materials only, FACETED CRYSTAL (`facet_star`,
  `facet_flake`, the prism tree) and AIRBRUSH GLOW (`orb`, `bokeh`); one light from the top-left;
  coloured rims, never grey; depth by focus (near = big + blurred). `wordmark()` is the bold lockup:
  emboldened strokes, tracking .93, a gloss sheen, a stacked-drop-shadow 3D candy-red extrusion, a glow.
- Announcement v2: `scratchpad/sn3_hero_v2.py` -> `sample_outputs/starry_night/v2_announce.jpg`.
  Lessons: top text on hung ornaments is unreadable, so the top belongs to ornaments and ALL info
  goes in one dark panel at the foot; a soft glow behind the i-star read as a muddy blob, so it is
  a small pale disc now.

## 9. Kit v3 (2026-11-30): the spray material, the pixel hero tree, the snow globe
More owner references: `inspo_6_bauble_pile` ("this style of elements"), a pixel/glitch tree with
holo gems ("a sexy beautiful hero element", AI-made, direction only, not on disk), a photo-collage
tree (for the throwback/recap posters, not on disk), `inspo_8_gift_box_hero` (a giant open gift
box with patterned numerals bursting out: for us 3.0), and "a beautiful snow globe as well".
- `engine/sn_kit3.py`: `spray_ball`, `spray_pile`, `pixel_tree`, `gem`, `holo_star`, `snow_globe`.
- **SPRAY is a real stochastic threshold**: a dot appears where the shape's gradient ALPHA beats a
  noise field (feComposite arithmetic A - noise, then a steep alpha ramp, then flood). So stipple
  DENSITY follows the gradient, the way an airbrush does. The v2 `#dots` filter only masked colour
  at a fixed density and read as a smooth gradient. Lessons from the test against the reference:
  noise at baseFrequency 1.25 is too fine (reads smooth); 0.42 with ONE octave gives the visible
  grain; the shadow gradient's centre must sit toward the light (.74, .22) or every ball gets a
  dark outline all round; the cap path's scallops must run back toward the start point.
- Samples: `sample_outputs/starry_night/v3_spray_pile.jpg`, `v3_pixel_tree_hero.jpg`.

## 10. Meme templates (owner, 2026-12-17)
Template 1 = the perforated stamp (photo in a cream stamp with a paperclip, caption on a fade at the foot of the photo, gift pile, footer pill).
Template 2 = `engine/sn_meme.py`: the meme is the poster. Photo edge to edge, caption in NeutralFace bold typed straight on the photo (white, hard ink outline, no panel or blur behind it), lights garland, small title above the footer pill, footer pill kept. No gift pile, no stamp, no stars, and the difference-noise layer OFF (it drew dark streaks on photos the owner rejected; `noise=True` restores it). Example: `scratchpad/sn_meme_template2_example.py`.
Limit: a meme's old caption can only be erased cleanly on flat backgrounds; on busy art it leaves a faint smear, so start from a clean copy of the meme where one exists.

## 11. The special meme font (owner, 2026-12-20)

When the owner asks for "the meme font", "the special meme font" or "the og meme font", use **MemeFont**: traced from their specimen sheet (`engine/assets/meme_font/specimen.webp`) into `engine/assets/meme_font/MemeFont.ttf` by `engine/meme_font_build.py` (re-run it to rebuild). Use it through `sn_meme.meme_lines(lines, top, size=..., stroke=...)`, which returns html for `template2(extra=...)`: white fill, heavy black outline, typed straight on the picture, no panel.
Facts: lowercase only (capitals map to the same glyphs), digits, `' . , -` (the comma and hyphen are drawn by hand, they are not on the sheet). Missing: `? ! : ;` and accents, so reword the copy or ask the owner for the glyph. It is a narrow face: about 124px fits a 20 character line in 1080px, with `letter-spacing:-0.03em`. Worked example: the two Doraemon posts of 2026-12-20 (`post_dora_sleep`, `post_dora_enemy`).
