# SHIKSHAQ ORGANIC: the Instagram plan and its kit (built 2026-12-20)

Scope: organic Instagram and WhatsApp content for Shikshaq, in the Shikshaq language (`brain/SHIKSHAQ.md`), built
through `engine/shikshaq.py`. No paid ads. Nothing posts automatically: every piece is a PNG plus a caption a person
copies into Instagram.

## 0. What exists and how to rebuild it

| Surface | Count | Script | Output (`out/shikshaq/organic/`, gitignored) |
|---|---|---|---|
| Carousels, 6 slides each | 7 (4 Shikshaq, 3 learn) | `scratchpad/shik_organic_carousels.py` | `carousel-{what,why,howto,tutors,tricks,mnemonics,study}-NN.png` |
| Single posters, 1080x1350 | 16 (6 Shikshaq, 10 learn/relate) | `scratchpad/shik_organic_singles.py` | `single-*.png` |
| Story series for highlights | 5 x 11 (opener + 10) | `scratchpad/shik_organic_stories.py` | `story-{faq,how,tutors,about,study}-NN.png` |
| Highlight covers | 7 | same, `covers` | `cover-{start,faq,how,tutors,about,study,papers}.png` |
| WhatsApp group DPs, 1080 square | 4 | same, `dps` | `dp-{brand,tutors,parents,study}.png` |
| Batch 2 (weeks 5 to 8): carousels + singles | 3 learn carousels (pairs, divisible, science) + 14 singles (8 learn, 6 relate) | `scratchpad/shik_organic_batch2.py` | `carousel-{pairs,divisible,science}-NN.png`, `single-*.png`, `_sheet-singles-batch2.png` |
| Captions, alt text, 8-week calendar | 40 posts | `scratchpad/shik_organic_captions.py` | `schedule.md` |

Shared helpers live in `scratchpad/shik_organic_kit.py` (it confirms the paper count at 661, per the owner on 2026-12-20).
Run any script with `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python scratchpad/<script>.py [subset]`. Each one gates every
piece and writes a `_sheet-*.png` contact sheet. Look at the sheet; the gate alone has passed visibly wrong posters.

## 1. Pillars and the ratio

| Pillar | Share | What it is | Examples |
|---|---|---|---|
| LEARN | ~45% | useful school content that does not mention Shikshaq | maths tricks, mnemonics, word of the day, grammar, riddles |
| RELATE | ~25% | student and parent life, made to be tagged and saved | study plan vs the clock, exam starter pack, chai or coffee |
| SHIKSHAQ | ~30% | what it is, why it exists, how to use it, tutors | the explainer carousels and the six "ad" posters |

Reasoning (a widely held view, not a measured law): brand guides converge on 70/30 to 80/20 value to promotion, and the
accounts people follow for fun (Duolingo is the standard case) earn reach through personality and relatable humour,
then spend it on the product. The calendar enforces a 35% ceiling for SHIKSHAQ posts in code. The first month sits at the
ceiling (7 of 20) because it is a launch month: the account has to say what it is. Batch 2 (2026-12-21) was LEARN and
RELATE only, with the three reserve Shikshaq posters filling the Shikshaq slots: over 8 weeks the run is **10 of 40
(25%)**, under the 30% target. A batch 3 can carry Shikshaq posts again, at most 2 per week.

Rules the pieces follow:
- LEARN and RELATE posts carry the logo and nothing else of the product: no URL and no call to action. Their ask is a save,
  a tag or a comment, because those are what the feed rewards.
- Every number on a SHIKSHAQ post traces to `sk.FACTS`. Every number on a LEARN post is arithmetic or a dated fact,
  passed explicitly as `extra_ok` and noted next to its poster in the script.
- Fees are never quoted. The line is "Shikshaq takes no commission", which is the fact.

## 2. Highlights (navigation, not an archive)

Pin in this order: **Start here, FAQ, How it works, For tutors, About, Study snacks, Papers.** Highlights work as the
profile's menu, so each one answers one question. Covers carry one centred icon and no text, because Instagram prints
the highlight name under the circle.

| Highlight | Stories | Cover |
|---|---|---|
| Start here | about 00 to 03, then how 00 and the c1 carousel shared to story | star |
| FAQ | faq 00 to 10 | question mark |
| How it works | how 00 to 10 | compass |
| For tutors | tutors 00 to 10 | cap |
| About | about 00 to 10 | mascot |
| Study snacks | study 00 to 10 | bulb |
| Papers | reshare `single-papers` and new paper stories as they come | notebook |

Stories keep text inside the safe band (220px clear at the top, 280 at the bottom), which the gate now enforces.

## 3. WhatsApp group DPs

`dp-brand` for the official broadcast or community, `dp-tutors` for the tutor group, `dp-parents` for parent groups and
`dp-study` for a student study group. WhatsApp crops a square to a circle; the gate checks every word and the logo inside it.

## 4. The calendar

Eight weeks, five posts a week (Mon, Tue, Thu, Fri, Sat) at **19:30 IST**. That time is a default for students after
tuition, not a measured best; replace it with the account's own Insights once there are four weeks of data. Each week
also runs one story series, which then gets pinned into its highlight. The full slot list, captions and alt text are in
`schedule.md`, generated from `CALENDAR` in the captions script. Weeks 5 to 8 run no new story
series: reshare the day's LEARN post to story with a poll or quiz sticker, and keep the highlights pinned. The reserve is
empty; the three posters once held there (`s-sum`, `s-tutors157`, `s-teachers`) now sit in weeks 5, 6 and 8.

Caption rules (checked): at most 900 characters, at most 8 hashtags (always `#Shikshaq #Kolkata` first), no dashes,
every number traced.

## 5. Before anything is posted (a person does these)

1. **Re-read the live counts.** `FACTS` dates from 2026-11-27, so 157 tutors and 661 papers may have moved.
2. **Fact-check the LEARN posts** (pi, algebra's etymology, petrichor, the mnemonics). They are standard school facts,
   but they go out under the brand. Batch 2 adds claims that need the most care: Howrah Bridge has no nuts and bolts
   (riveted, opened 1943), salary from Latin *salarium* / *sal* (the poster already says the link is disputed), a Venus
   day of about 243 Earth days against a year of about 225, the octopus's three hearts, and sunlight taking about
   8 minutes 20 seconds over about 15 crore km.
3. The tutor-side lines ("Not everyone who applies is listed", "our team runs a background check") come from the
   October campaign brief. Confirm that they still describe the process.

## 6. Rules this run encoded (also in `brain/SHIKSHAQ.md` section 10)

STORY-UNSAFE, CIRCLE-CROP and PANEL-OVERFLOW gate checks; copy gate fixes for decimals (87.5 is one number), ordinal
labels ("tip 3", and from batch 2 "pair 01" and "rule 03"), and "not everyone" read as a negation rather than social proof. All of them are asserted in
`scratchpad/test_shikshaq.py`.

## 7. Sources for the strategy

[Gain: Duolingo social strategy](https://blog.gainapp.com/duolingo-social-media-strategy) ·
[Brand24: Duolingo](https://brand24.com/blog/duolingo-social-media-strategy) ·
[ContentGrip: Duolingo viral strategy](https://www.contentgrip.com/duolingo-viral-strategy) ·
[Later: Instagram content strategy](https://later.com/blog/instagram-content-strategy) ·
[Lilach Bullock: ideal ratio of feed posts](https://www.lilachbullock.com/ideal-ratio-instagram-feed-posts) ·
[PostSyncer: Instagram strategy](https://postsyncer.com/blog/instagram-content-strategy) ·
[Sked: highlight covers](https://skedsocial.com/blog/how-to-create-and-add-instagram-highlight-covers) ·
[HubSpot: highlight covers](https://blog.hubspot.com/marketing/5-instagram-highlight-covers) ·
[Testimonial.to: highlights](https://testimonial.to/resources/highlights-on-instagram) ·
[Shopify: highlight covers](https://www.shopify.com/blog/instagram-highlight-covers)
