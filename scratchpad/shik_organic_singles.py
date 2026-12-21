"""Shikshaq ORGANIC single posters (16, 1080x1350). Plan: brain/SHIKSHAQ_ORGANIC.md.

ADS (the Shikshaq pillar, fun and organic, not paid): aunty, sum, fee, papers, tutors157, teachers
LEARN / RELATE (no promotion: logo only, no URL, no product claim): snooze, starterpack, petrichor, pi, algebra,
  fewer, chai, onechapter, handwriting, riddle

Every fact on a LEARN poster is general knowledge checked by hand (noted beside it); their numerals go to copy_gate
as extra_ok. Run:  PYTHONIOENCODING=utf-8 python -u scratchpad/shik_organic_singles.py [slug ...]
"""
import sys, asyncio
from shik_organic_kit import *   # noqa: F401,F403

T, P_ = F["teachers"], F["papers"]
IND, INK, PAGE = "var(--indigo)", "var(--ink)", "var(--page)"
MID = "right:64px;top:50%;transform:translateY(-50%)"


def top(label, inner, color=None, on_dark=False):
    """A single poster's top row: logo + a small label, then the content."""
    c = f"color:{color};" if color else ""
    return (f'<div style="display:flex;justify-content:space-between;align-items:center">{sk.logo(on_dark, 56)}'
            f'<span class="eyelab" style="font-size:26px;{c}">{label}</span></div>{inner}')


def tile(ch, label, fill="var(--card)"):
    return (f'<div style="background:{fill};border-radius:40px;box-shadow:var(--ring-card);padding:26px 20px 30px;display:flex;'
            f'flex-direction:column;align-items:center;gap:14px;text-align:center">{sk.character(ch, 150)}'
            f'<span style="font-family:Archivo;font-weight:800;font-size:32px;letter-spacing:-.04em;line-height:1.05">{label}</span></div>')


def ads():
    out = {}
    out["aunty"] = (feed([("peach", pad(top("for parents", H("The aunty network is not a", "search engine.", 112, top=150, maxw=960)
                                                + P("Search tutors by subject, class, board and area.", 40, 44, 600))
                                            + char("kulhad", 210, "right:70px;bottom:40px")), 900),
                          ("dark", slab(W_("Shikshaq is.", 72, PAGE, 0) + sk.place(url(), MID), "64px 64px"), None)]),
                    ["for parents", "The aunty network is not a", "search engine.", "Search tutors by subject, class, board and area.",
                     "Shikshaq is.", "shikshaq.in"])
    mark = sk.mark("Tuesday?", "").replace('class="mark "', f'class="mark" style="background:{MATHS["solid"]};color:{MATHS["badge"]}"')
    out["sum"] = (feed([("bone", pad(top("maths", f'<h1 style="font-weight:400;font-size:128px;line-height:1.02;letter-spacing:-.05em;'
                                                   f'margin-top:170px;max-width:960px">Stuck on the same sum since {mark}</h1>'
                                                   + P("Find a Maths tutor who explains it the way you get it.", 40, 44, 640), MATHS["text"])
                                     + char("calculator", 240, "right:80px;bottom:50px")), 900),
                        ("orange", slab(W_("Search Maths. Pick your class and board.", 50, INK, 0, 520) + sk.place(url(tone="darkb"), MID), "64px 64px"), None)]),
                  ["maths", "Stuck on the same sum since", "Tuesday?", "Find a Maths tutor who explains it the way you get it.",
                   "Search Maths. Pick your class and board.", "shikshaq.in"])
    out["fee"] = (feed([("bone", pad(top("no commission", H("Your tutor's fee goes to your", "tutor.", 120, "mint", top=150, maxw=960)
                                     + BIG("All of it.", 230, 50)))
                         , 900),
                        ("indigo", slab(W_("Shikshaq takes no commission. Free for families to use.", 52, "#fff", 0, 900), "64px 64px"), None)]),
                  ["no commission", "Your tutor's fee goes to your", "tutor.", "All of it.", "Shikshaq takes no commission. Free for families to use."])
    out["papers"] = (feed([("lav", pad(top("past papers", BIG(f"{P_}", 300, 100, "var(--indigo-deep)")
                                           + H("past papers.", "Zero excuses.", 120, "papers", top=56, br=True)
                                           + P(f"ICSE, CBSE and ISC. The first {F['free_questions']} questions need no account.", 38, 40, 760), "var(--indigo-deep)")
                                       + char("notebook", 240, "right:70px;top:170px")), 980),
                           ("indigo", slab(W_("Free to read.", 64, "#fff", 0) + sk.place(url(tone="white"), MID), "64px 64px"), None)]),
                     ["past papers", f"{P_}", "past papers.", "Zero excuses.", f"ICSE, CBSE and ISC. The first {F['free_questions']} questions need no account.",
                      "Free to read.", "shikshaq.in"])
    out["tutors157"] = (feed([("bone", pad(top("in Kolkata", BIG(f"{T}", 360, 110, "var(--orange-deep)")
                                               + H("tutors. One tap to", "WhatsApp.", 112, "dark", top=56, maxw=940)))
                                + sk.art(sk.mascot("orange", cls="", size=230), "right:60px;top:200px"), 940),
                              ("orange", slab(W_("Search. Read the profile. Message them yourself.", 50, INK, 0, 560)
                                              + sk.place(url(tone="darkb"), MID), "64px 64px"), None)]),
                        ["in Kolkata", f"{T}", "tutors. One tap to", "WhatsApp.", "Search. Read the profile. Message them yourself.", "shikshaq.in"])
    out["teachers"] = (feed([("peach", pad(top("for tutors", H("Your students already know you are good. Now parents can", "find you.", 98, top=120, maxw=960)
                                               + P("Free to list. You set your rate and keep all of it.", 40, 44, 700)))
                               + char("cap", 200, "right:70px;bottom:40px"), 960),
                             ("dark", slab(W_("Apply at shikshaq.in", 60, PAGE, 0, 560) + sk.place(url("Apply"), MID), "64px 64px"), None)]),
                       ["for tutors", "Your students already know you are good. Now parents can", "find you.",
                        "Free to list. You set your rate and keep all of it.", "Apply at shikshaq.in", "Apply"])
    return {k: (b, c, ()) for k, (b, c) in out.items()}


def learn():
    out = {}
    # RELATE: the snooze. Numerals are clock times, not claims.
    out["snooze"] = (feed([("bone", pad(top("relatable", H("The study plan vs", "the clock.", 112, "papers", top=110)
                                              + bubble("I will start studying at 7. Promise.", "right", "lav", 40, 760, "me, 6:58")
                                              + bubble("7:01", "left", "dark", 40, 400, "the clock")
                                              + bubble("Okay. 8 then. A round number.", "right", "lav", 40, 760, "me"))), 1040),
                           ("indigo", slab(W_("Tag the friend who starts at a round number.", 46, "#fff", 0, 940), "56px 64px"), None)]),
                     ["relatable", "The study plan vs", "the clock.", "I will start studying at 7. Promise.", "me, 6:58", "7:01", "the clock",
                      "Okay. 8 then. A round number.", "me", "Tag the friend who starts at a round number."], (7, 6, 58, "01", 8))
    # LEARN: what goes in the bag. A calculator is NOT on the list (not allowed in most school board exam halls).
    grid = (f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:50px">'
            + tile("warning", "admit card, checked twice") + tile("pencil", "two pens, one pencil") + tile("ruler", "a scale")
            + tile("compass", "geometry box") + tile("clock", "a watch") + tile("bulb", "a calm head") + "</div>")
    out["starterpack"] = (feed([("lav", pad(top("exam season", H("Exam hall", "starter pack.", 116, "papers", top=60) + grid, "var(--indigo-deep)")), 1110),
                                ("dark", slab(W_("Save this for the night before.", 50, PAGE, 0), "48px 64px"), None)]),
                          ["exam season", "Exam hall", "starter pack.", "admit card, checked twice", "two pens, one pencil", "a scale",
                           "geometry box", "a watch", "a calm head", "Save this for the night before."], ())
    # LEARN: petrichor (noun), the smell of rain on dry ground; coined 1964 by Bear and Thomas. Correct.
    out["petrichor"] = (feed([("bone", pad(top("word of the day", EB("noun", "var(--indigo-deep)", 150)
                                                + BIG("Petrichor", 190, 10) + P("/\u02c8pe.tr\u026a.k\u0254\u02d0r/", 36, 20, color="var(--text2)")
                                                + H("The smell of rain on", "dry ground.", 100, "mint", top=50, maxw=940)))
                                + char("globe", 200, "right:70px;bottom:60px"), 960),
                              ("indigo", slab(W_("Kolkata, after the first shower of the monsoon. That smell has a name.", 46, "#fff", 0, 940), "56px 64px"), None)]),
                        ["word of the day", "noun", "Petrichor", "/\u02c8pe.tr\u026a.k\u0254\u02d0r/", "The smell of rain on", "dry ground.",
                         "Kolkata, after the first shower of the monsoon. That smell has a name."], ())
    # LEARN: 22/7 = 3.142857..., pi = 3.14159...; Pi Approximation Day is 22 July (22/7 in day/month). Correct.
    assert abs(22 / 7 - 3.142857) < 1e-6
    out["pi"] = (feed([("bone", pad(top("maths", H("Forget Pi Day. In India, 22/7 is", "22 July.", 104, "papers", top=110, maxw=960)
                                        + P("22/7 is the fraction most of us learned for pi.", 40, 44, 800)
                                        + '<div style="display:flex;gap:24px;margin-top:50px">'
                                        + f'<div style="flex:1;background:var(--indigo-tint);border-radius:40px;padding:36px">{EB("22 / 7", "var(--indigo-deep)", 0)}{BIG("3.142857", 78, 14, "var(--indigo-deep)")}</div>'
                                        + f'<div style="flex:1;background:var(--muted);border-radius:40px;padding:36px">{EB("pi", "var(--text2)", 0)}{BIG("3.14159", 78, 14)}</div></div>', MATHS["text"])), 1000),
                       ("dark", slab(W_("Close enough for Class VIII. Not close enough for Class XII.", 44, PAGE, 0, 940), "56px 64px"), None)]),
                 ["maths", "Forget Pi Day. In India, 22/7 is", "22 July.", "22/7 is the fraction most of us learned for pi.", "22 / 7", "3.142857",
                  "pi", "3.14159", "Close enough for Class VIII. Not close enough for Class XII."], (22, 7, 3.142857, 3.14159))
    # LEARN: "algebra" from Arabic al-jabr, "restoring broken parts", in al-Khwarizmi's 9th century book. Correct.
    out["algebra"] = (feed([("bone", pad(top("word history", EB("did you know", "var(--indigo-deep)", 100)
                                              + H("Algebra comes from the Arabic", "al-jabr.", 108, "papers", top=14, maxw=960)
                                              + P("It means \u201crestoring broken parts\u201d. It is from the title of a book by the mathematician al-Khwarizmi, written in the 9th century.", 40, 44, 680)))
                              + char("book", 210, "right:70px;bottom:50px"), 960),
                            ("orange", slab(W_("So every equation you balance is, technically, a repair job.", 46, INK, 0, 940), "56px 64px"), None)]),
                      ["word history", "did you know", "Algebra comes from the Arabic", "al-jabr.",
                       "It means \u201crestoring broken parts\u201d. It is from the title of a book by the mathematician al-Khwarizmi, written in the 9th century.",
                       "So every equation you balance is, technically, a repair job."], (9,))
    out["fewer"] = (feed([("bone", pad(top("grammar", H("Fewer or", "less?", 130, "papers", top=130)
                                            + '<div style="display:grid;gap:22px;margin-top:56px">'
                                            + step("A", "Fewer: things you can count", "fewer mistakes, fewer marks lost, fewer pens")
                                            + step("B", "Less: things you cannot count", "less time, less water, less stress") + "</div>")), 1000),
                          ("dark", slab(W_("Quick test: you can count marks, so it is fewer marks.", 46, PAGE, 0, 940), "56px 64px"), None)]),
                    ["grammar", "Fewer or", "less?", "A", "Fewer: things you can count", "fewer mistakes, fewer marks lost, fewer pens", "B",
                     "Less: things you cannot count", "less time, less water, less stress", "Quick test: you can count marks, so it is fewer marks."], ())
    out["chai"] = (feed([("peach", pad(top("this or that", H("Before an exam:", "chai or coffee?", 120, top=150, maxw=960)
                                            + '<div style="max-width:620px">' + chips(["chai", "coffee", "just water, I am nervous"], "bone", 46, 22, [-4, 3, -2], top=60) + "</div>"))
                           + char("kulhad", 240, "right:70px;bottom:40px"), 920),
                          ("orange", slab(W_("Vote in the comments. We are counting.", 54, INK, 0, 900), "64px 64px"), None)]),
                   ["this or that", "Before an exam:", "chai or coffee?", "chai", "coffee", "just water, I am nervous",
                    "Vote in the comments. We are counting."], ())
    out["onechapter"] = (feed([("mint", pad(top("tiny goal", BIG("One chapter.", 170, 130)
                                                 + H("Not the whole", "syllabus.", 120, "dark", top=40)
                                                 + P("Finish one. Tick it off. That is a good day.", 40, 50, 760, INK))), 980),
                               ("dark", sk.art(sk.blob("great", 220), "right:70px;top:50%;margin-top:-110px")
                                + slab(W_("Save this for the day it feels like too much.", 46, PAGE, 0, 640), "56px 64px"), None)]),
                         ["tiny goal", "One chapter.", "Not the whole", "syllabus.", "Finish one. Tick it off. That is a good day.",
                          "Save this for the day it feels like too much."], ())
    neat = (f'<div style="flex:1;background:var(--card);border-radius:40px;box-shadow:var(--ring-card);padding:40px">{EB("page 1", "var(--text2)", 0, 28)}'
            f'<p style="font-family:Archivo;font-weight:500;font-size:52px;letter-spacing:-.03em;line-height:1.15;margin-top:20px">Neat. Calm. Margins drawn.</p></div>')
    mess = (f'<div style="flex:1;background:var(--orange-tint);border-radius:40px;padding:40px;transform:rotate(-4deg)">{EB("last 10 minutes", "var(--orange-deep)", 0, 28)}'
            f'<p style="font-family:Archivo;font-weight:800;font-stretch:62%;font-size:60px;letter-spacing:-.02em;line-height:1;margin-top:20px;transform:skewX(-12deg)">'
            f'a doctor\u2019s prescription</p></div>')
    out["handwriting"] = (feed([("bone", pad(top("relatable", H("Your handwriting in an", "exam.", 120, "papers", top=130)
                                                  + f'<div style="display:flex;gap:30px;margin-top:60px">{neat}{mess}</div>')), 980),
                                ("indigo", slab(W_("Tip: write the answer number big. The examiner will thank you.", 44, "#fff", 0, 940), "56px 64px"), None)]),
                          ["relatable", "Your handwriting in an", "exam.", "page 1", "Neat. Calm. Margins drawn.", "last 10 minutes",
                           "a doctor\u2019s prescription", "Tip: write the answer number big. The examiner will thank you."], (1, 10))
    out["riddle"] = (feed([("lav", pad(top("brain break", H("What has keys but cannot open a", "lock?", 124, "papers", top=170, maxw=960)
                                            + P("Think for ten seconds before you swipe your eyes down.", 38, 44, 700), "var(--indigo-deep)"))
                            + char("star", 200, "right:70px;bottom:50px"), 900),
                           ("dark", slab(W_("A piano.", 96, PAGE, 0) + P("Too easy? Send us a harder one.", 36, 16, color=PAGE), "56px 64px"), None)]),
                     ["brain break", "What has keys but cannot open a", "lock?", "Think for ten seconds before you swipe your eyes down.",
                      "A piano.", "Too easy? Send us a harder one."], ())
    return out


async def main(only):
    items = {**ads(), **learn()}
    jobs = []
    for k, (body, copy, nums) in items.items():
        if only and k not in only:
            continue
        gate_copy(copy, nums)
        jobs.append((body, f"{OUT}/single-{k}.png", FEED, False))
    await render_all(jobs, sheet=None if only else f"{OUT}/_sheet-singles.png", cols=8, cell=260)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
