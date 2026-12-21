"""Shikshaq ORGANIC batch 2 (2026-12-21): LEARN and RELATE only, for weeks 5 to 8. Plan: brain/SHIKSHAQ_ORGANIC.md.

The first month ran at the 35% promo ceiling, so this batch carries no new Shikshaq posts: the three reserve posters
fill the Shikshaq slots and the cumulative share drops to 10 of 40 (25%).

  carousels (6 slides): pairs (look-alike English words), divisible (divisibility rules), science (facts that sound fake)
  singles, LEARN:  skyblue, sunlight, ephemeral, palindrome, ieeg, n1089, howrah, salary
  singles, RELATE: phone, tuitiontypes, nightbefore, important, rainday, resultday

LEARN and RELATE posts carry the logo only: no URL, no product claim. Every fact is general knowledge checked by hand
and noted beside its poster; arithmetic is asserted in code and its numerals go to copy_gate as extra_ok.
Run:  PYTHONIOENCODING=utf-8 python -u scratchpad/shik_organic_batch2.py [slug ...]
"""
import sys, asyncio
from shik_organic_kit import *   # noqa: F401,F403  (sets the cwd and confirms the facts)
from shik_organic_carousels import learn_slide, ar, N
from shik_organic_singles import top, tile

IND, INK, PAGE = "var(--indigo)", "var(--ink)", "var(--page)"
GR = {"indigo": sk.C["indigo"], "dark": sk.C["panel"], "orange": sk.C["orange"], "bone": sk.C["card"]}


def cover(title_plain, payoff, sub, fill, ch, tone="", arrow="#fff"):
    assert sk.character_ok(ch, GR[fill]), f"{ch} is lost on {fill}"
    return feed([("bone", pad(head(1, N) + H(title_plain, payoff, 128, tone, top=170, maxw=940) + P(sub, 40, 44)), 840),
                 (fill, pad(char(ch, 300, "right:60px;bottom:30px") + ar(arrow), "0"), None)])


# ═════ carousels ════════════════════════════════════════════════════════════════════════════════
def pairs():
    s = [cover("Words that look alike and are", "not.", "Five pairs that cost marks in English papers.", "orange", "book", "papers", INK)]
    s.append(learn_slide(2, "pair 01", "affect or effect", "affect / effect", "Affect is the action. Effect is the result. The rain affected the match; the effect was a draw.",
                         "Memory hook: A for action, E for end result.", "bone", "indigo", 92, ch="pencil"))
    s.append(learn_slide(3, "pair 02", "its or it\u2019s", "its / it\u2019s", "It\u2019s means it is. Its means belonging to it. It\u2019s raining, and the cat is licking its paw.",
                         "Can you say \u201cit is\u201d instead? Then it needs the apostrophe.", "lav", "dark", 110))
    s.append(learn_slide(4, "pair 03", "stationary or stationery", "stationary / stationery", "Stationary means not moving. Stationery is pens, paper and envelopes.",
                         "E for envelope: stationery is the one you buy.", "bone", "orange", 74, ch="notebook"))
    s.append(learn_slide(5, "pair 04", "principal or principle", "principal / principle", "The principal runs the school. A principle is a rule you live by.",
                         "The principal is your pal. Maybe.", "lav", "indigo", 78))
    s.append(learn_slide(6, "pair 05", "lose or loose", "lose / loose", "Lose means to stop having something. Loose means not tight.",
                         "Which one gets you every time? Tell us in the comments.", "bone", "dark", 110))
    copy = ["Words that look alike and are", "not.", "Five pairs that cost marks in English papers.",
            "pair 01", "affect or effect", "affect / effect", "Affect is the action. Effect is the result. The rain affected the match; the effect was a draw.",
            "Memory hook: A for action, E for end result.", "pair 02", "its or it\u2019s", "its / it\u2019s",
            "It\u2019s means it is. Its means belonging to it. It\u2019s raining, and the cat is licking its paw.",
            "Can you say \u201cit is\u201d instead? Then it needs the apostrophe.", "pair 03", "stationary or stationery", "stationary / stationery",
            "Stationary means not moving. Stationery is pens, paper and envelopes.", "E for envelope: stationery is the one you buy.",
            "pair 04", "principal or principle", "principal / principle", "The principal runs the school. A principle is a rule you live by.",
            "The principal is your pal. Maybe.", "pair 05", "lose or loose", "lose / loose", "Lose means to stop having something. Loose means not tight.",
            "Which one gets you every time? Tell us in the comments."]
    return "pairs", s, copy, ()


def divisible():
    # arithmetic, asserted: 471/3=157, 316/4=79, 5832/9=648, 2728/11=248, 7128 digit sum 18
    assert 471 == 3 * 157 and 4 + 7 + 1 == 12 and 316 == 4 * 79 and 5832 == 9 * 648 and 5 + 8 + 3 + 2 == 18
    assert 2728 == 11 * 248 and 2 + 2 == 4 and 7 + 8 == 15 and 15 - 4 == 11 and 7128 % 9 == 0 and 7 + 1 + 2 + 8 == 18
    s = [cover("Divisible or not? Know in", "three seconds.", "Four rules. No long division.", "indigo", "calculator")]
    s.append(learn_slide(2, "rule 01", "Dividing by 3", "471 \u00f7 3?", "Add the digits: 4 + 7 + 1 = 12. 12 divides by 3, so 471 does too.",
                         "471 \u00f7 3 = 157.", "bone", "indigo", 150, ch="pencil"))
    s.append(learn_slide(3, "rule 02", "Dividing by 4", "316 \u00f7 4?", "Look at the last two digits only. 16 divides by 4, so 316 does too.",
                         "316 \u00f7 4 = 79.", "lav", "dark", 150))
    s.append(learn_slide(4, "rule 03", "Dividing by 9", "5832 \u00f7 9?", "Add the digits: 5 + 8 + 3 + 2 = 18. 18 divides by 9, so 5832 does too.",
                         "5832 \u00f7 9 = 648.", "bone", "orange", 140, ch="notebook"))
    s.append(learn_slide(5, "rule 04", "Dividing by 11", "2728 \u00f7 11?",
                         "Add every other digit: 2 + 2 = 4, and 7 + 8 = 15. The difference is 11. If the difference is 0 or divides by 11, so does the number.",
                         "2728 \u00f7 11 = 248.", "lav", "indigo", 130))
    s.append(learn_slide(6, "your turn", "Is 7128 divisible by 9?", "7128 \u00f7 9?", "Use rule 03. Answer in the comments before you read the footer.",
                         "Yes. 7 + 1 + 2 + 8 = 18.", "bone", "dark", 140))
    copy = ["Divisible or not? Know in", "three seconds.", "Four rules. No long division.",
            "rule 01", "Dividing by 3", "471 \u00f7 3?", "Add the digits: 4 + 7 + 1 = 12. 12 divides by 3, so 471 does too.", "471 \u00f7 3 = 157.",
            "rule 02", "Dividing by 4", "316 \u00f7 4?", "Look at the last two digits only. 16 divides by 4, so 316 does too.", "316 \u00f7 4 = 79.",
            "rule 03", "Dividing by 9", "5832 \u00f7 9?", "Add the digits: 5 + 8 + 3 + 2 = 18. 18 divides by 9, so 5832 does too.", "5832 \u00f7 9 = 648.",
            "rule 04", "Dividing by 11", "2728 \u00f7 11?",
            "Add every other digit: 2 + 2 = 4, and 7 + 8 = 15. The difference is 11. If the difference is 0 or divides by 11, so does the number.",
            "2728 \u00f7 11 = 248.", "your turn", "Is 7128 divisible by 9?", "7128 \u00f7 9?",
            "Use rule 03. Answer in the comments before you read the footer.", "Yes. 7 + 1 + 2 + 8 = 18."]
    nums = (471, 3, 4, 7, 1, 12, 157, 316, 16, 79, 5832, 9, 5, 8, 2, 18, 648, 2728, 11, 15, 0, 248, 7128)
    return "divisible", s, copy, nums


def science():
    # facts: an octopus has three hearts; botanically a banana is a berry and a strawberry is not; Venus turns once in
    # about 243 Earth days and orbits the Sun in about 225; sound needs a medium, so space is silent; ice is less dense than water.
    assert 243 > 225
    s = [cover("Science facts that sound", "fake.", "All five are true. Check them in your textbook.", "dark", "bulb", "papers", PAGE)]
    s.append(learn_slide(2, "biology", "Count the hearts", "Three.", "An octopus has three hearts. Two pump blood through the gills, one through the body.",
                         "Its blood is blue, too.", "bone", "indigo", 170, ch="star"))
    s.append(learn_slide(3, "botany", "Fruit, technically", "Banana: berry.", "A berry grows from one flower with the seeds inside. A banana fits. A strawberry, seeds outside, does not.",
                         "Strawberry: not a berry. Botany is like that.", "lav", "dark", 120))
    s.append(learn_slide(4, "space", "A very long day", "Day > year.", "Venus takes about 243 Earth days to turn once, and about 225 to go round the Sun.",
                         "So on Venus, your birthday comes before tomorrow.", "bone", "orange", 150, ch="globe"))
    s.append(learn_slide(5, "physics", "Space is silent", "No sound.", "Sound travels by shaking air, water or solids. Space has almost nothing to shake.",
                         "Every space movie explosion is, scientifically, wrong.", "lav", "indigo", 150))
    s.append(learn_slide(6, "chemistry", "Why ice floats", "Ice < water.", "Water expands as it freezes, so ice is lighter than the same amount of water.",
                         "Save this. Quiz someone at dinner.", "bone", "dark", 150))
    copy = ["Science facts that sound", "fake.", "All five are true. Check them in your textbook.",
            "biology", "Count the hearts", "Three.", "An octopus has three hearts. Two pump blood through the gills, one through the body.",
            "Its blood is blue, too.", "botany", "Fruit, technically", "Banana: berry.",
            "A berry grows from one flower with the seeds inside. A banana fits. A strawberry, seeds outside, does not.",
            "Strawberry: not a berry. Botany is like that.", "space", "A very long day", "Day > year.",
            "Venus takes about 243 Earth days to turn once, and about 225 to go round the Sun.", "So on Venus, your birthday comes before tomorrow.",
            "physics", "Space is silent", "No sound.", "Sound travels by shaking air, water or solids. Space has almost nothing to shake.",
            "Every space movie explosion is, scientifically, wrong.", "chemistry", "Why ice floats", "Ice < water.",
            "Water expands as it freezes, so ice is lighter than the same amount of water.", "Save this. Quiz someone at dinner."]
    return "science", s, copy, (243, 225)


CAROUSELS = [pairs, divisible, science]


# ═════ singles ══════════════════════════════════════════════════════════════════════════════════
def two_cards(a_label, a_text, b_label, b_text):
    a = (f'<div style="flex:1;background:var(--card);border-radius:40px;box-shadow:var(--ring-card);padding:40px">{EB(a_label, "var(--text2)", 0, 28)}'
         f'<p style="font-family:Archivo;font-weight:600;font-size:48px;letter-spacing:-.03em;line-height:1.12;margin-top:20px">{a_text}</p></div>')
    b = (f'<div style="flex:1;background:var(--indigo-tint);border-radius:40px;padding:40px">{EB(b_label, "var(--indigo-deep)", 0, 28)}'
         f'<p style="font-family:Archivo;font-weight:600;font-size:48px;letter-spacing:-.03em;line-height:1.12;margin-top:20px">{b_text}</p></div>')
    return f'<div style="display:flex;gap:30px;margin-top:60px">{a}{b}</div>'


def singles():
    out = {}
    # LEARN: shorter (blue) wavelengths scatter more in air (Rayleigh scattering); at sunset light crosses more air and the blue scatters out.
    out["skyblue"] = (feed([("bone", pad(top("science", H("Why is the sky", "blue?", 140, "papers", top=150)
                                              + P("Sunlight holds every colour. Air scatters short blue light far more than long red light, "
                                                  "so blue reaches your eyes from every part of the sky.", 42, 50, 680, INK)))
                              + char("globe", 190, "right:70px;bottom:60px"), 980),
                             ("orange", slab(W_("At sunset the light crosses more air, the blue scatters away, and the Hooghly gets the orange.", 44, INK, 0, 940), "56px 64px"), None)]),
                       ["science", "Why is the sky", "blue?", "Sunlight holds every colour. Air scatters short blue light far more than long red light, "
                        "so blue reaches your eyes from every part of the sky.",
                        "At sunset the light crosses more air, the blue scatters away, and the Hooghly gets the orange."], ())
    # LEARN: Sun to Earth about 150 million km = 15 crore km; light takes about 8 min 20 s.
    out["sunlight"] = (feed([("lav", pad(top("space", BIG("8m 20s", 200, 140, "var(--indigo-deep)")
                                              + H("The sunlight on your desk left the Sun", "8 minutes ago.", 92, "papers", top=50, maxw=960)
                                              + P("It crosses about 15 crore kilometres to reach you. That takes about 8 minutes and 20 seconds.", 40, 44, 800, INK),
                                              "var(--indigo-deep)")), 1000),
                              ("dark", slab(W_("Never look straight at it, though. Old news still burns.", 46, PAGE, 0, 940), "56px 64px"), None)]),
                        ["space", "8m 20s", "The sunlight on your desk left the Sun", "8 minutes ago.",
                         "It crosses about 15 crore kilometres to reach you. That takes about 8 minutes and 20 seconds.",
                         "Never look straight at it, though. Old news still burns."], (8, 15, 20))
    # LEARN: ephemeral (adjective), lasting a very short time.
    out["ephemeral"] = (feed([("bone", pad(top("word of the day", EB("adjective", "var(--indigo-deep)", 150)
                                                + BIG("Ephemeral", 186, 10) + P("/\u026a\u02c8fem.\u0259r.\u0259l/", 36, 20, color="var(--text2)")
                                                + H("Lasting a very", "short time.", 100, "mint", top=50, maxw=940)))
                                + char("clock", 200, "right:70px;bottom:60px"), 960),
                               ("indigo", slab(W_("Like the last phuchka on the plate.", 52, "#fff", 0, 940), "56px 64px"), None)]),
                         ["word of the day", "adjective", "Ephemeral", "/\u026a\u02c8fem.\u0259r.\u0259l/", "Lasting a very", "short time.",
                          "Like the last phuchka on the plate."], ())
    # LEARN: a palindrome reads the same both ways; Malayalam, level, radar, refer all do.
    out["palindrome"] = (feed([("lav", pad(top("words", H("Read it backwards:", "Malayalam.", 118, "papers", top=160, maxw=960)
                                                + P("A palindrome reads the same in both directions. So do level, radar and refer.", 42, 50, 860, INK)
                                                + '<div style="max-width:900px">' + chips(["level", "radar", "refer", "madam"], "bone", 46, 22, top=60) + "</div>",
                                                "var(--indigo-deep)")), 980),
                               ("orange", slab(W_("Know a longer one? Put it in the comments.", 50, INK, 0, 940), "56px 64px"), None)]),
                          ["words", "Read it backwards:", "Malayalam.", "A palindrome reads the same in both directions. So do level, radar and refer.",
                           "level", "radar", "refer", "madam", "Know a longer one? Put it in the comments."], ())
    # LEARN: i.e. = id est, "that is"; e.g. = exempli gratia, "for example". Kolkata is the capital of West Bengal.
    out["ieeg"] = (feed([("bone", pad(top("grammar", H("i.e. or", "e.g.?", 140, "papers", top=130)
                                           + '<div style="display:grid;gap:22px;margin-top:56px">'
                                           + step("i.e.", "that is: the exact thing", "our state capital, i.e. Kolkata")
                                           + step("e.g.", "for example: one of many", "a sweet, e.g. a rosogolla") + "</div>")), 1000),
                          ("dark", slab(W_("Memory hook: e.g. is example given. i.e. is in essence.", 46, PAGE, 0, 940), "56px 64px"), None)]),
                    ["grammar", "i.e. or", "e.g.?", "i.e.", "that is: the exact thing", "our state capital, i.e. Kolkata", "e.g.",
                     "for example: one of many", "a sweet, e.g. a rosogolla", "Memory hook: e.g. is example given. i.e. is in essence."], ())
    # LEARN: the 1089 trick. 532 reversed 235; 532 - 235 = 297; 297 + 792 = 1089.
    assert 532 - 235 == 297 and 297 + 792 == 1089
    out["n1089"] = (feed([("bone", pad(top("maths magic", H("Most 3 digit numbers end at", "1089.", 100, "papers", top=60, maxw=960)
                                            + '<div style="display:grid;gap:16px;margin-top:40px">'
                                            + step("A", "Pick 532. Reverse it: 235.", "first and last digits must differ by 2 or more", size=36)
                                            + step("B", "Take the smaller from the bigger.", "532 take away 235 is 297", size=36)
                                            + step("C", "Reverse that and add.", "297 + 792 = 1089", size=36) + "</div>", MATHS["text"])), 1110),
                           ("indigo", slab(W_("Try it with your own number. Tell us if it breaks.", 46, "#fff", 0, 940), "56px 64px"), None)]),
                     ["maths magic", "Most 3 digit numbers end at", "1089.", "A", "Pick 532. Reverse it: 235.", "first and last digits must differ by 2 or more",
                      "B", "Take the smaller from the bigger.", "532 take away 235 is 297", "C", "Reverse that and add.", "297 + 792 = 1089",
                      "Try it with your own number. Tell us if it breaks."], (3, 1089, 532, 235, 2, 297, 792))
    # LEARN: Howrah Bridge (Rabindra Setu) is a riveted cantilever bridge built without nuts and bolts; opened 1943.
    out["howrah"] = (feed([("peach", pad(top("kolkata", H("Howrah Bridge has no nuts and", "bolts.", 120, top=150, maxw=960)
                                              + P("It is held together by rivets. It opened in 1943 and still carries the city across the Hooghly every day.", 42, 50, 680, INK)))
                             + char("ruler", 200, "right:70px;bottom:60px"), 980),
                            ("dark", slab(W_("Next time you cross it, count the rivets. Actually, do not.", 46, PAGE, 0, 940), "56px 64px"), None)]),
                      ["kolkata", "Howrah Bridge has no nuts and", "bolts.",
                       "It is held together by rivets. It opened in 1943 and still carries the city across the Hooghly every day.",
                       "Next time you cross it, count the rivets. Actually, do not."], ())
    # LEARN: "salary" from Latin salarium, linked to sal (salt). The soldiers-paid-in-salt story is disputed, so it is not claimed.
    out["salary"] = (feed([("bone", pad(top("word history", EB("did you know", "var(--indigo-deep)", 100)
                                             + H("Salary comes from the Latin for", "salt.", 116, "papers", top=14, maxw=960)
                                             + P("The Latin word salarium is linked to sal, which means salt. Historians still argue about exactly why.", 40, 44, 700)))
                             + char("kulhad", 210, "right:70px;bottom:50px"), 960),
                            ("orange", slab(W_("So \u201cworth your salt\u201d is older than your first pay slip.", 46, INK, 0, 940), "56px 64px"), None)]),
                      ["word history", "did you know", "Salary comes from the Latin for", "salt.",
                       "The Latin word salarium is linked to sal, which means salt. Historians still argue about exactly why.",
                       "So \u201cworth your salt\u201d is older than your first pay slip."], ())

    # RELATE
    out["phone"] = (feed([("bone", pad(top("relatable", H("Just checking one", "notification.", 112, "papers", top=110)
                                            + bubble("I will just check one thing. Then study.", "right", "lav", 40, 760, "me, 8:00")
                                            + bubble("47 minutes later", "left", "dark", 40, 520, "the clock")
                                            + bubble("Why is the chapter still on page 1?", "right", "lav", 40, 760, "me"))), 1040),
                          ("indigo", slab(W_("Phone in another room. Every time.", 50, "#fff", 0, 940), "56px 64px"), None)]),
                    ["relatable", "Just checking one", "notification.", "I will just check one thing. Then study.", "me, 8:00", "47 minutes later",
                     "the clock", "Why is the chapter still on page 1?", "me", "Phone in another room. Every time."], (8, "00", 47, 1))
    grid = (f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:50px">'
            + tile("notebook", "here for the notes") + tile("kulhad", "brought the snacks") + tile("warning", "\u201cwill this come in the exam?\u201d")
            + tile("star", "did the homework early") + tile("backpack", "forgot the copy again") + tile("bulb", "asks the sum they know") + "</div>")
    out["tuitiontypes"] = (feed([("peach", pad(top("relatable", H("Types of students in", "tuition.", 116, top=60) + grid)), 1110),
                                 ("dark", slab(W_("Tag the one who is all six.", 50, PAGE, 0), "48px 64px"), None)]),
                           ["relatable", "Types of students in", "tuition.", "here for the notes", "brought the snacks", "\u201cwill this come in the exam?\u201d",
                            "did the homework early", "forgot the copy again", "asks the sum they know", "Tag the one who is all six."], ())
    out["nightbefore"] = (feed([("bone", pad(top("relatable", H("The night before the exam vs", "the holidays.", 110, "papers", top=120, maxw=960)
                                                  + two_cards("night before", "Brain at full speed. Syllabus at full size.",
                                                              "first day off", "All the time in the world. Zero thoughts."))), 1000),
                                ("orange", slab(W_("Same brain. Explain that.", 54, INK, 0, 940), "56px 64px"), None)]),
                          ["relatable", "The night before the exam vs", "the holidays.", "night before", "Brain at full speed. Syllabus at full size.",
                           "first day off", "All the time in the world. Zero thoughts.", "Same brain. Explain that."], ())
    out["important"] = (feed([("lav", pad(top("relatable", H("When the teacher says", "\u201cthis will come in the exam.\u201d", 104, "papers", top=130, maxw=960)
                                               + '<div style="max-width:900px">' + chips(["pens out", "highlighter out", "the back bench wakes up"], "bone", 46, 22, [-3, 2, -2], top=60) + "</div>",
                                               "var(--indigo-deep)"))
                              + char("pencil", 220, "right:70px;bottom:50px"), 980),
                             ("dark", slab(W_("And then it was not on the paper. Or was it?", 46, PAGE, 0, 940), "56px 64px"), None)]),
                       ["relatable", "When the teacher says", "\u201cthis will come in the exam.\u201d", "pens out", "highlighter out",
                        "the back bench wakes up", "And then it was not on the paper. Or was it?"], ())
    out["rainday"] = (feed([("bone", pad(top("kolkata", H("Rain in Kolkata.", "School or not?", 112, "papers", top=110)
                                              + bubble("Is there school tomorrow?", "right", "lav", 40, 700, "you")
                                              + bubble("Someone ask the class teacher", "left", "bone", 40, 700, "the back bench")
                                              + bubble("My mother says go.", "right", "lav", 40, 700, "the monitor"))), 1040),
                            ("indigo", slab(W_("The group chat knows nothing. The group chat knows it all.", 46, "#fff", 0, 940), "56px 64px"), None)]),
                      ["kolkata", "Rain in Kolkata.", "School or not?", "Is there school tomorrow?", "you", "Someone ask the class teacher", "the back bench",
                       "My mother says go.", "the monitor", "The group chat knows nothing. The group chat knows it all."], ())
    out["resultday"] = (feed([("peach", pad(top("relatable", H("Result day. A relative, before saying", "hello:", 108, top=140, maxw=960)
                                                 + bubble("So, how much did you get?", "left", "bone", 48, 760, "every family function")))
                              + char("kulhad", 230, "right:70px;bottom:50px"), 980),
                             ("orange", slab(W_("Smile. Offer a sweet. Change the subject.", 50, INK, 0, 940), "56px 64px"), None)]),
                       ["relatable", "Result day. A relative, before saying", "hello:", "So, how much did you get?", "every family function",
                        "Smile. Offer a sweet. Change the subject."], ())
    return out


async def main(only):
    for b in CAROUSELS:
        slug, slides, copy, nums = b()
        if only and slug not in only:
            continue
        gate_copy(copy, nums)
        jobs = [(body, f"{OUT}/carousel-{slug}-{k:02d}.png", FEED, False) for k, body in enumerate(slides, 1)]
        await render_all(jobs, sheet=f"{OUT}/_sheet-carousel-{slug}.png", cols=6)
    jobs = []
    for k, (body, copy, nums) in singles().items():
        if only and k not in only:
            continue
        gate_copy(copy, nums)
        jobs.append((body, f"{OUT}/single-{k}.png", FEED, False))
    if jobs:
        await render_all(jobs, sheet=None if only else f"{OUT}/_sheet-singles-batch2.png", cols=7, cell=260)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
