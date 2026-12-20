"""Shikshaq ORGANIC stories: 5 highlight series x 11 (an opener + 10), 7 highlight covers, 4 WhatsApp group DPs.
Plan: brain/SHIKSHAQ_ORGANIC.md.

  faq      parents' and students' questions        (papers mode: lavender + indigo)
  how      how it works, step by step               (indigo + dark)
  tutors   for tutors                               (teachers mode: peach + orange)
  about    who we are and why we built it           (dark + mint + bone; the SEM 8 survey)
  study    study snacks: ten tips, NO promotion     (bone + every slab)

Stories are 1080x1920 and keep every word and the logo inside y 220..1640 (gate STORY-UNSAFE). The characters sit
partly in the bottom chrome band on purpose: decoration may go where the reply bar is, words may not.
Covers carry ONE centred icon and no title (Instagram writes the name). DPs pass CIRCLE-CROP.
Run:  PYTHONIOENCODING=utf-8 python -u scratchpad/shik_organic_stories.py [faq how tutors about study covers dps]
"""
import sys, asyncio
from shik_organic_kit import *   # noqa: F401,F403

T, P_ = F["teachers"], F["papers"]
INK, PAGE = "var(--ink)", "var(--page)"
FG = {"indigo": "#fff", "dark": PAGE, "orange": INK, "mint": INK, "bone": INK, "peach": INK, "lav": INK}
GROUND = {"indigo": sk.C["indigo"], "dark": sk.C["panel"], "orange": sk.C["orange"], "bone": sk.C["card"],
          "peach": sk.C["orange_tint"] if "orange_tint" in sk.C else sk.C["card"], "lav": sk.C["card"], "mint": sk.C["card"]}


def answer(text, fill, size=80, sub=None, ch=None, extra=""):
    """The answer slab. Its words end by y 1640 (300px pad at the bottom); the prop sits in the chrome band below."""
    inner = W_(text, size, FG[fill], 0, 950) + (P(sub, 38, 22, 900, FG[fill], 600) if sub else "") + extra
    if ch:
        assert sk.character_ok(ch, GROUND[fill]), f"{ch} is lost on {fill}"
        inner += char(ch, 230, "right:60px;bottom:30px")
    return slab(inner, "60px 64px 320px")


def q_story(label, i, n, top_fill, plain, pay, tone, ans_fill, ans, size=120, sub=None, visual="", ch=None, ans_size=80,
            eb=None, ebc="var(--indigo-deep)", on_dark=False, top_h=1080):
    hc = PAGE if on_dark else None
    top = spad(story_head(label, i, n, on_dark, PAGE if on_dark else None)
               + (EB(eb, ebc, 120) if eb else "")
               + H(plain, pay, size, tone, top=30 if eb else 170, maxw=960, color=hc) + visual)
    return story(top_fill, top, ans_fill, answer(ans, ans_fill, ans_size, sub, ch), top_h)


def opener(label, top_fill, plain, pay, tone, ans_fill, ans, mascot_html, on_dark=False):
    top = spad(story_head(label, on_dark=on_dark, color=PAGE if on_dark else None)
               + H(plain, pay, 150, tone, top=220, maxw=960, color=PAGE if on_dark else None))
    bot = slab(W_(ans, 60, FG[ans_fill], 0, 700) + sk.art(mascot_html, "right:40px;bottom:-40px"), "60px 64px 320px")
    return story(top_fill, top, ans_fill, bot, 1040)


# ═════ the five series: (body, copy) per story ════════════════════════════════════════════════════
def faq():
    L, n = "FAQ", 10
    s = [(opener(L, "lav", "Questions we get", "a lot.", "papers", "indigo", "Tap through. Ten answers, plain words.",
                 sk.mascot("orange", cls="", size=320)),
          ["Questions we get", "a lot.", "Tap through. Ten answers, plain words."])]
    rows = [
        ("lav", "What is", "Shikshaq?", "papers", "indigo", "Where you find your tutor.", "Connecting every student in Kolkata to teachers.", "", "pencil"),
        ("bone", "Which classes and", "boards?", "papers", "dark", "Classes IV to XII.", "ICSE, ISC, CBSE and State board.", "", "backpack"),
        ("lav", "Which", "subjects?", "papers", "indigo", "And more as tutors join.", None,
         chips(["Maths", "English", "Hindi", "Chemistry", "Biology", "Accounts", "Computers", "Psychology"], "bone", 44, 18, top=60), None),
        ("bone", "Which parts of", "Kolkata?", "papers", "orange", "Across Kolkata.", "Filter by your locality to see tutors near you.", "", "globe"),
        ("mint", "Who made it? Is it a", "charity?", "dark", "dark", "Made by AquaTerra, an NGO whose team are students.",
         "Not a charity. Not a class. A place to find your tutor.", "", "star"),
        ("lav", "How do I pick the right", "tutor?", "papers", "indigo", "Filter, then read.",
         "Subject, class, board and area. Then the profile and the reviews.", "", "compass"),
        ("bone", "How do I contact a", "tutor?", "papers", "dark", "You message them yourself.", "One tap on the profile opens WhatsApp.",
         f'<div style="margin-top:70px">{wa_button()}</div>', "pencil"),
        ("lav", "Do I pay", "Shikshaq?", "papers", "orange", "No.", "Fees are between you and the tutor. Shikshaq takes no commission.", "", "notebook"),
        ("bone", "Are the tutors", "checked?", "papers", "indigo", "Yes.", "Tutors apply through a form. Our team checks their background and selects who is listed.", "", "warning"),
        ("lav", "Are the past papers", "free?", "papers", "dark", "Free to read.",
         f"{P_} papers, ICSE, CBSE and ISC. The first {F['free_questions']} questions need no account.", "", "notebook"),
    ]
    for k, (tf, pl, py, tone, af, a, sub, vis, ch) in enumerate(rows, 1):
        s.append((q_story(L, k, n, tf, pl, py, tone, af, a, 128, sub, vis, ch, 72 if len(a) < 30 else 60, eb=f"question {k:02d}"),
                  [pl, py, a, sub or "", f"question {k:02d}", "Message on WhatsApp" if vis.startswith('<div style="margin-top:70px">') else "",
                   *(["Maths", "English", "Hindi", "Chemistry", "Biology", "Accounts", "Computers", "Psychology"] if k == 3 else [])]))
    return s


def how():
    L, n = "how it works", 10
    s = [(opener(L, "bone", "Shikshaq in ten", "taps.", "papers", "indigo", "Swipe slowly. Or fast. We do not judge.",
                 sk.mascot("indigo", cls="", size=320)),
          ["Shikshaq in ten", "taps.", "Swipe slowly. Or fast. We do not judge."])]
    tog = ('<div class="toggle" style="margin-top:70px;padding:10px;gap:6px">'
           '<span class="on" style="height:96px;padding:0 48px;font-size:40px">Teachers</span>'
           '<span style="height:96px;padding:0 48px;font-size:40px">Past papers</span></div>')
    rows = [
        ("Open", "shikshaq.in", "On your phone or your laptop.", f'<div style="margin-top:70px">{url(size=44)}</div>', "dark", None),
        ("Choose Teachers or", "Past papers.", "Two modes, one switch.", tog, "indigo", None),
        ("Pick a", "subject.", "Maths, English, Chemistry and more.", chips(["Maths", "English", "Chemistry"], "bone", 46, 18, top=70), "dark", "pencil"),
        ("Pick your", "class.", "Anything from IV to XII.", chips(["IV", "VI", "IX", "X", "XII"], "bone", 46, 18, top=70), "indigo", None),
        ("Pick your", "board.", "ICSE, ISC, CBSE or State board.", chips(["ICSE", "ISC", "CBSE", "State board"], "bone", 46, 18, top=70), "dark", "compass"),
        ("Add your", "area.", "So the tutors you see are near you.", f'<div style="margin-top:70px">{search_bar("your locality", 38)}</div>', "indigo", None),
        ("Open a", "profile.", "Experience, qualifications and reviews.", "", "dark", "book"),
        ("Tap", "WhatsApp.", "It opens a chat with the tutor.", f'<div style="margin-top:70px">{wa_button()}</div>', "indigo", None),
        ("Say", "hi.", "Say who it is for, the class and the board.",
         bubble("Hi! I found you on Shikshaq. Do you teach Class IX ICSE Chemistry?", "right", "bone", 40, 820, "you, for example"), "dark", "kulhad"),
        ("Agree the fee and", "timing.", "Directly with the tutor. Shikshaq takes no commission.", "", "indigo", "trophy"),
    ]
    for k, (pl, py, a, vis, af, ch) in enumerate(rows, 1):
        tf = "lav" if k % 2 else "bone"
        s.append((q_story(L, k, n, tf, pl, py, "papers", af, a, 132, None, vis, ch, 58, eb=f"step {k:02d}"),
                  [pl, py, a, f"step {k:02d}", "shikshaq.in", "Teachers", "Past papers", "Maths", "English", "Chemistry", "ICSE", "ISC", "CBSE",
                   "State board", "your locality", "Search", "Message on WhatsApp", "you, for example",
                   "Hi! I found you on Shikshaq. Do you teach Class IX ICSE Chemistry?", "IV", "VI", "IX", "X", "XII"]))
    return s


def tutors():
    L, n = "for tutors", 10
    s = [(opener(L, "peach", "Teach? This one is for", "you.", "", "orange", "Ten answers for tutors.",
                 sk.blob("good", 300)),
          ["Teach? This one is for", "you.", "Ten answers for tutors."])]
    rows = [
        ("What is Shikshaq for a", "tutor?", "A profile where students and parents search for you.", None, "orange", "cap"),
        ("Does it cost to", "list?", "No. Free to list.", None, "dark", "star"),
        ("Do you take a", "cut?", "No.", "You set your own rate and keep all of it.", "orange", "trophy"),
        ("Who contacts", "me?", "Real students and parents.", "They message you on WhatsApp.", "dark", "kulhad"),
        ("How do I", "apply?", "Fill out a form at shikshaq.in.", None, "orange", "pencil"),
        ("What happens", "next?", "Our team runs a background check.", None, "dark", "warning"),
        ("Does every applicant get", "listed?", "No.", "Our team selects who is listed. Not everyone who applies is listed.", "orange", "notebook"),
        ("What goes on my", "profile?", "Subjects, classes, boards, area, experience and qualifications.", None, "dark", "book"),
        ("Which boards and", "classes?", "ICSE, ISC, CBSE and State board.", "Classes IV to XII.", "orange", "clock"),
        ("Know a good", "tutor?", "Recommend them on Shikshaq.", None, "dark", "star"),
    ]
    for k, (pl, py, a, sub, af, ch) in enumerate(rows, 1):
        tf = "peach" if k % 2 else "bone"
        s.append((q_story(L, k, n, tf, pl, py, "", af, a, 128, sub, "", ch, 72 if len(a) < 30 else 58, eb=f"question {k:02d}", ebc="var(--orange-deep)"),
                  [pl, py, a, sub or "", f"question {k:02d}"]))
    return s


def about():
    L, n = "about us", 10
    s = [(opener(L, "dark", "Hi. We are", "AquaTerra.", "", "mint", "An NGO whose team are students.",
                 sk.mascot("orange", cls="", size=320), on_dark=True),
          ["Hi. We are", "AquaTerra.", "An NGO whose team are students."])]

    def stat(k, num, label, af, src):
        top = spad(story_head(L, k, n) + EB(f"our survey of {R['survey_n']} people", "var(--indigo-deep)", 160)
                   + BIG(num, 330, 30, "var(--indigo)") + P(label, 64, 40, 940, INK, 600))
        return story("bone", top, af, answer(src, af, 64), 1180)

    s.append((q_story(L, 1, n, "bone", "Since 2021, in", "Kolkata.", "", "dark", "Shikshaq is built by our team.", 132, ch="globe"),
              ["Since 2021, in", "Kolkata.", "Shikshaq is built by our team."]))
    s.append((q_story(L, 2, n, "mint", "Why", "Shikshaq?", "dark", "dark", "Finding a tutor meant asking around.",
                      132, "Aunties. Group chats. School notice boards.", ch="kulhad"),
              ["Why", "Shikshaq?", "Finding a tutor meant asking around.", "Aunties. Group chats. School notice boards."]))
    s.append((q_story(L, 3, n, "bone", "So we", "asked.", "papers", "indigo", f"We surveyed {R['survey_n']} people.", 150, ch="pencil"),
              ["So we", "asked.", f"We surveyed {R['survey_n']} people."]))
    s.append((stat(4, f"{R['hard_pct']}%", f"rated finding a tutor {R['hard_threshold']} or more out of {R['hard_scale']} for difficulty.", "indigo",
                   "Not a few people. Most of them."),
              [f"our survey of {R['survey_n']} people", f"{R['hard_pct']}%",
               f"rated finding a tutor {R['hard_threshold']} or more out of {R['hard_scale']} for difficulty.", "Not a few people. Most of them."]))
    s.append((stat(5, f"{R['unchecked_pct']}%", "had hired a tutor with no checks at all.", "orange", "No background check. No reviews. Just a forwarded number."),
              [f"our survey of {R['survey_n']} people", f"{R['unchecked_pct']}%", "had hired a tutor with no checks at all.",
               "No background check. No reviews. Just a forwarded number."]))
    s.append((q_story(L, 6, n, "mint", "So we built one place to", "look.", "dark", "dark", "Every tutor checked and selected by our team.", 132, ch="star"),
              ["So we built one place to", "look.", "Every tutor checked and selected by our team."]))
    s.append((q_story(L, 7, n, "bone", "Free for", "families.", "mint", "indigo", "Tutors keep all of their fee.", 140, "Shikshaq takes no commission.", ch="trophy"),
              ["Free for", "families.", "Tutors keep all of their fee.", "Shikshaq takes no commission."]))
    vis = (f'<div style="display:flex;gap:30px;margin-top:70px">'
           f'<div style="flex:1;background:var(--muted);border-radius:44px;padding:44px">{BIG(f"{R["search_days_before"]} days", 100, 0, "var(--text2)")}{P("before", 38, 16, color="var(--text2)")}</div>'
           f'<div style="flex:1;background:var(--indigo-tint);border-radius:44px;padding:44px">{BIG(f"{R["search_hours_after"]} hours", 100, 0, "var(--indigo-deep)")}{P("or less, after", 38, 16, color="var(--indigo-deep)")}</div></div>')
    s.append((q_story(L, 8, n, "bone", "The average tutor", "search.", "papers", "dark", "Same city. Less asking around.", 112, visual=vis.replace("margin-top:70px", "margin-top:50px")),
              ["The average tutor", "search.", f"{R['search_days_before']} days", "before", f"{R['search_hours_after']} hours", "or less, after",
               "Same city. Less asking around."]))
    s.append((q_story(L, 9, n, "mint", "Built by students, for every school", "student.", "dark", "orange", "Classes IV to XII, across Kolkata.", 120, ch="cap"),
              ["Built by students, for every school", "student.", "Classes IV to XII, across Kolkata."]))
    s.append((q_story(L, 10, n, "bone", "Your", "turn.", "", "dark", "Search at shikshaq.in", 170, "Tell a friend who is still asking around.",
                      f'<div style="margin-top:70px">{url(size=44)}</div>'),
              ["Your", "turn.", "Search at shikshaq.in", "Tell a friend who is still asking around.", "shikshaq.in"]))
    return s


def study():
    """LEARN pillar: general study advice, no brand claim, no URL (the logo is the only mark)."""
    L, n = "study snacks", 10
    s = [(opener(L, "bone", "Study snacks. Small,", "useful.", "papers", "dark", "Ten tips. One per tap.", sk.character("bulb", 300)),
          ["Study snacks. Small,", "useful.", "Ten tips. One per tap."])]
    rows = [
        ("Keep water on your", "desk.", "Thirst is a distraction you can fix in one sip.", "indigo", "bulb"),
        ("One tab", "open.", "Close everything except the one thing you are studying.", "dark", "notebook"),
        ("Teach it to", "someone.", "Explain the chapter out loud. The gaps show up fast.", "orange", "book"),
        ("25 on,", "5 off.", "Study for 25 minutes, rest for 5, repeat.", "dark", "clock"),
        ("Write it, do not just", "read it.", "Writing the key points makes you think about them.", "indigo", "pencil"),
        ("Try an old paper", "early.", "It shows you what the exam actually asks.", "orange", "notebook"),
        ("Sleep", "counts.", "Your brain files the day's learning while you sleep.", "indigo", "star"),
        ("Hard subject", "first.", "Do the toughest one when you are freshest.", "dark", "compass"),
        ("Keep a done", "list.", "Not just a to do list. Watch it grow.", "orange", "trophy"),
        ("Breathe before you", "begin.", "Four slow breaths. Then read every question once.", "indigo", "bulb"),
    ]
    for k, (pl, py, a, af, ch) in enumerate(rows, 1):
        tf = ["bone", "lav", "mint", "peach"][k % 4]
        tone = {"bone": "papers", "lav": "papers", "mint": "dark", "peach": ""}[tf]
        s.append((q_story(L, k, n, tf, pl, py, tone, af, a, 140, None, "", ch, 58, eb=f"tip {k:02d}"),
                  [pl, py, a, f"tip {k:02d}"]))
    return s, (25, 5)


def covers():
    """One centred icon per highlight. No text, except the FAQ question mark, which IS the icon."""
    q = ('<span style="font-family:Archivo;font-weight:800;font-size:460px;line-height:1;letter-spacing:-.06em;color:var(--indigo)">?</span>')
    return [("faq", cover("lav", q)), ("how", cover("indigo", sk.character("compass", 470, 0))),
            ("tutors", cover("orange", sk.character("cap", 470, 0))), ("about", cover("dark", sk.mascot("orange", cls="", size=520), "var(--orange-tint)")),
            ("study", cover("mint", sk.character("bulb", 470, 0))), ("papers", cover("indigo", sk.character("notebook", 470, 0))),
            ("start", cover("peach", sk.character("star", 470, 0)))]


def dps():
    def name(t, color):
        return (f'<p style="font-family:Archivo;font-weight:800;font-size:84px;letter-spacing:-.05em;line-height:1;margin-top:34px;color:{color}">{t}</p>')
    return [("brand", dp("dark", sk.mascot("orange", cls="", size=300) + f'<div style="margin-top:46px">{sk.logo(True, 110)}</div>'), ["Shikshaq"]),
            ("tutors", dp("orange", sk.character("cap", 340, 0) + name("Tutors", INK) + f'<div style="margin-top:24px">{sk.logo(False, 64)}</div>'), ["Tutors"]),
            ("parents", dp("peach", sk.character("kulhad", 340, 0) + name("Parents", INK) + f'<div style="margin-top:24px">{sk.logo(False, 64)}</div>'), ["Parents"]),
            ("study", dp("indigo", sk.character("bulb", 340, 0) + name("Study squad", "#fff") + f'<div style="margin-top:24px">{sk.logo(True, 64)}</div>'), ["Study squad"])]


async def main(only):
    want = set(only) or {"faq", "how", "tutors", "about", "study", "covers", "dps"}
    for key, fn in (("faq", faq), ("how", how), ("tutors", tutors), ("about", about), ("study", study)):
        if key not in want:
            continue
        out = fn()
        items, nums = out if isinstance(out, tuple) else (out, ())
        gate_copy([c for _, cp in items for c in cp], nums)
        jobs = [(body, f"{OUT}/story-{key}-{k:02d}.png", STORY, False) for k, (body, _) in enumerate(items)]
        await render_all(jobs, sheet=f"{OUT}/_sheet-story-{key}.png", cols=11, cell=200)
    if "covers" in want:
        await render_all([(b, f"{OUT}/cover-{k}.png", STORY, True) for k, b in covers()], sheet=f"{OUT}/_sheet-covers.png", cols=7, cell=220)
    if "dps" in want:
        d = dps()
        gate_copy([c for *_, cp in d for c in cp])
        await render_all([(b, f"{OUT}/dp-{k}.png", SQ, True) for k, b, _ in d], sheet=f"{OUT}/_sheet-dps.png", cols=4, cell=300)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
