"""Shikshaq ORGANIC carousels (7 x 6 slides, 1080x1350). Plan: brain/SHIKSHAQ_ORGANIC.md.

  C1 what       What is Shikshaq (define first, correct on slide 4, never lead with the myth)
  C2 why        Who we are and why we built it (the SEM 8 survey, ruled publishable 2026-12-20)
  C3 howto      How to find a tutor in three steps (+ papers as the bonus slide)
  C4 tutors     Teach on Shikshaq (teachers mode, orange)
  L1 tricks     Maths tricks that feel illegal      (LEARN pillar: no promotion, no URL)
  L2 mnemonics  Mnemonics that actually stick       (LEARN)
  L3 study      How to study when you really don't want to (LEARN)

Facts: 661 papers and 157 teachers (owner, 2026-12-20), research figures from sk.FACTS["research"]. LEARN posts carry
numbers that are arithmetic, not claims; each carousel passes them to copy_gate as extra_ok, listed beside the copy.
Run:  PYTHONIOENCODING=utf-8 python -u scratchpad/shik_organic_carousels.py [slug ...]
"""
import sys, asyncio
from shik_organic_kit import *   # noqa: F401,F403  (the kit sets the cwd and confirms the facts)

N = 6
T, P_ = F["teachers"], F["papers"]
IND, ORG, INK, PAGE = "var(--indigo)", "var(--orange)", "var(--ink)", "var(--page)"


def ar(c, side="left"):
    return sk.art(sk.swipe_arrow(c), f"{side}:64px;bottom:56px")


# ═════ C1 what ══════════════════════════════════════════════════════════════════════════════════
def c1():
    s = []
    s.append(feed([("bone", pad(head(1, N) + H("Shikshaq is where you find your", "tutor.", 124, top=170, maxw=920)
                                + P("Connecting every student in Kolkata to teachers.", 40, 44)), 860),
                   ("indigo", pad(sk.place(sk.pchip("the short version", -4, "bone", 44), "left:64px;top:96px")
                                  + sk.art(sk.mascot("orange", cls="", size=330), "right:-20px;bottom:-60px") + ar("#fff"), "0"), None)]))
    s.append(feed([("bone", pad(head(2, N) + H("Two things", "live here.", 112, "papers", top=34)), 410),
                   ("peach", pad(EB("for finding a tutor") + W_(f"{T} tutors across Kolkata.", 68, top=14, maxw=700)
                                 + P("Search. Read the profile. Message them on WhatsApp.", 32, 18, 640)
                                 + char("cap", 230, "right:60px;top:70px"), "50px 64px"), 450),
                   ("lav", pad(EB("for practice", "var(--indigo-deep)") + W_(f"{P_} board papers.", 68, top=14, maxw=700)
                               + P("ICSE, CBSE and ISC. Free to read.", 32, 18, 640)
                               + char("notebook", 220, "right:70px;top:60px"), "50px 64px"), None)]))
    sw = ["Maths", "English", "Hindi", "Chemistry", "Biology", "Accounts", "Computers", "Psychology",
          "Class IV to XII", "ICSE", "ISC", "CBSE", "State board", "your area"]
    tilts = [-5, 4, -2, 6, -4, 3, -6, 5, -3, 4, -5, 2, -4, 6]
    s.append(feed([("bone", pad(head(3, N) + H("Find a tutor by", "anything.", 124, "papers", top=90)
                                + chips(sw, "bone", 42, 20, tilts, top=56)), 1030),
                   ("dark", slab(W_("Subject. Class. Board. Area.", 60, PAGE, 0) + ar(PAGE, "right"), "70px 64px"), None)]))
    s.append(feed([("mint", pad(head(4, N) + BIG("Not a charity.", 150, 130) + BIG("Not a class.", 150, 34)
                                + H("A place to find your", "tutor.", 96, "", top=50, maxw=900)), 920),
                   ("orange", slab(W_("Made by AquaTerra, an NGO whose team are students. Built for every school student in Kolkata.",
                                     46, INK, 0, 920), "64px 64px"), None)]))
    s.append(feed([("bone", pad(head(5, N) + BIG("Free.", 250, 130) + H("No", "commission.", 108, "mint", top=30)
                                + P("Fees go straight to your tutor. Shikshaq has no role in payments.", 36, 40, 760)
                                + sk.place(sk.pchip("for families", 6, "dark", 40), "right:64px;top:170px")), 900),
                   ("indigo", slab(W_("Tutors set their own rate and keep all of it.", 58, "#fff", 0, 880), "64px 64px"), None)]))
    s.append(feed([("peach", pad(head(6, N) + H("Your tutor is one search", "away.", 124, top=150, maxw=940)
                                 + P("Search by subject, class, board and area.", 38, 44, 620)
                                 + char("star", 210, "right:70px;bottom:60px")), 880),
                   ("dark", slab(W_("Save this. Send it to whoever still asks around.", 46, PAGE, 0, 560)
                                + sk.place(url(), "right:64px;top:50%;transform:translateY(-50%)"), "64px 64px"), None)]))
    copy = ["Shikshaq is where you find your", "tutor.", "Connecting every student in Kolkata to teachers.", "the short version",
            "Two things", "live here.", "for finding a tutor", f"{T} tutors across Kolkata.", "Search. Read the profile. Message them on WhatsApp.",
            "for practice", f"{P_} board papers.", "ICSE, CBSE and ISC. Free to read.", "Find a tutor by", "anything.", *sw,
            "Subject. Class. Board. Area.", "Not a charity.", "Not a class.", "A place to find your",
            "Made by AquaTerra, an NGO whose team are students. Built for every school student in Kolkata.", "Free.", "No", "commission.",
            "Fees go straight to your tutor. Shikshaq has no role in payments.", "for families", "Tutors set their own rate and keep all of it.",
            "Your tutor is one search", "away.", "Search by subject, class, board and area.", "Save this. Send it to whoever still asks around."]
    return "what", s, copy, ()


# ═════ C2 why ═══════════════════════════════════════════════════════════════════════════════════
def c2():
    s = []
    s.append(feed([("dark", pad(head(1, N, True, PAGE) + H("Finding a tutor in Kolkata meant", "asking around.", 112, top=170, maxw=940, color=PAGE)
                                + P("Aunties. Group chats. School notice boards.", 40, 44, color=PAGE)), 860),
                   ("bone", slab(W_("So we built one place to look.", 66, INK, 0, 600)
                                + char("kulhad", 250, "right:80px;top:50%;margin-top:-125px") + ar(INK), "64px 64px"), None)]))
    s.append(feed([("lav", pad(head(2, N) + EB("who we are", "var(--indigo-deep)", 110)
                               + H("We are AquaTerra, an NGO whose team are", "students.", 106, "papers", top=20, maxw=940)
                               + P("In Kolkata since 2021. Shikshaq is built by our team.", 38, 40)), 900),
                   ("indigo", pad(chips(["students", "Kolkata", "since 2021"], "bone", 42, 20, [-4, 3, -2])
                                  + sk.art(sk.mascot("orange", cls="", size=300), "right:40px;bottom:-70px") + ar("#fff"), "80px 64px"), None)]))
    s.append(feed([("bone", pad(head(3, N) + EB(f"we surveyed {R['survey_n']} people", "var(--indigo-deep)", 110)
                                + BIG(f"{R['hard_pct']}%", 300, 20, IND)
                                + P(f"rated finding a tutor {R['hard_threshold']} or more out of {R['hard_scale']} for difficulty.", 56, 36, 900, INK, 600)), 940),
                   ("indigo", slab(W_("Not a few people. Most of them.", 56, "#fff", 0)
                                  + P(f"Source: our own survey, {R['survey_n']} people.", 30, 18, color="#fff"), "64px 64px"), None)]))
    s.append(feed([("bone", pad(head(4, N) + EB("and the scary one", top=110) + BIG(f"{R['unchecked_pct']}%", 340, 20, "var(--orange-deep)")
                                + P("had hired a tutor with no checks at all.", 60, 36, 860, INK, 600)), 940),
                   ("orange", slab(W_("No background check. No reviews. Just a number someone forwarded.", 46, INK, 0, 900), "64px 64px"), None)]))
    s.append(feed([("mint", pad(head(5, N) + H("So we built", "Shikshaq.", 130, "dark", top=110)
                                + chips(["every tutor checked", "selected by our team", "free for families", "no commission for tutors"],
                                        "bone", 44, 20, [0, 0, 0, 0], top=60)), 920),
                   ("dark", slab(W_("Not everyone who applies is listed. That is the point.", 50, PAGE, 0, 900), "64px 64px"), None)]))
    s.append(feed([("bone", pad(head(6, N) + EB("what changed", "var(--indigo-deep)", 100)
                                + f'<div style="display:flex;gap:40px;margin-top:30px">'
                                  f'<div style="flex:1;background:var(--muted);border-radius:40px;padding:40px">{BIG(f"{R["search_days_before"]} days", 120, 0, "var(--text2)")}'
                                  f'{P("average tutor search, before", 32, 20, color="var(--text2)")}</div>'
                                  f'<div style="flex:1;background:var(--indigo-tint);border-radius:40px;padding:40px">{BIG(f"{R["search_hours_after"]} hours", 120, 0, "var(--indigo-deep)")}'
                                  f'{P("or less, after launch", 32, 20, color="var(--indigo-deep)")}</div></div>'
                                + P("Same city. Same exams. Less asking around.", 40, 50, color=INK, weight=600)), 920),
                   ("indigo", slab(W_("Try it yourself.", 64, "#fff", 0) + sk.place(url(tone="white"), "right:64px;top:50%;transform:translateY(-50%)"), "64px 64px"), None)]))
    copy = ["Finding a tutor in Kolkata meant", "asking around.", "Aunties. Group chats. School notice boards.", "So we built one place to look.",
            "who we are", "We are AquaTerra, an NGO whose team are", "students.", "In Kolkata since 2021. Shikshaq is built by our team.",
            "students", "Kolkata", "since 2021", f"we surveyed {R['survey_n']} people", f"{R['hard_pct']}%",
            f"rated finding a tutor {R['hard_threshold']} or more out of {R['hard_scale']} for difficulty.", "Not a few people. Most of them.",
            f"Source: our own survey, {R['survey_n']} people.", "and the scary one", f"{R['unchecked_pct']}%", "had hired a tutor with no checks at all.",
            "No background check. No reviews. Just a number someone forwarded.", "So we built", "Shikshaq.",
            "every tutor checked", "selected by our team", "free for families", "no commission for tutors",
            "Not everyone who applies is listed. That is the point.", "what changed", f"{R['search_days_before']} days", "average tutor search, before",
            f"{R['search_hours_after']} hours", "or less, after launch", "Same city. Same exams. Less asking around.", "Try it yourself."]
    return "why", s, copy, ()


# ═════ C3 howto ═════════════════════════════════════════════════════════════════════════════════
def c3():
    s = []
    s.append(feed([("bone", pad(head(1, N) + H("How to find a tutor in", "three steps.", 124, "papers", top=170, maxw=900)
                                + P("No group chat required.", 40, 44)
                                + sk.place(sk.pchip("save this", -5, "dark", 40), "right:64px;top:150px")), 820),
                   ("indigo", pad(sk.art(sk.mascot("orange", cls="", size=360), "right:-30px;bottom:-80px") + ar("#fff"), "0"), None)]))
    s.append(feed([("lav", pad(head(2, N) + EB("step 01", "var(--indigo-deep)", 80) + H("Search by what you", "need.", 116, "papers", top=14)
                               + f'<div style="margin-top:56px">{search_bar()}</div>'
                               + chips(["Maths", "Class X", "ICSE", "your area"], "bone", 38, 18, top=34)), 1000),
                   ("dark", slab(W_("Subject, class, board and area. Mix and match.", 54, PAGE, 0, 900), "64px 64px"), None)]))
    s.append(feed([("peach", pad(head(3, N) + EB("step 02", top=60) + H("Read the", "profile.", 112, top=14)
                                 + f'<div style="margin-top:40px">{profile_card([("Subjects", 300), ("Classes", 220), ("Boards", 260), ("Experience", 200), ("Qualifications", 240), ("Reviews", 280)])}</div>'), 1060),
                   ("orange", slab(W_("Experience, qualifications and reviews, before you message anyone.", 42, INK, 0, 940), "56px 64px"), None)]))
    s.append(feed([("mint", pad(head(4, N) + EB("step 03", "var(--ink)", 60) + H("Message them", "yourself.", 112, "dark", top=14)
                                + bubble("Hi! I found you on Shikshaq. Do you teach Class X ICSE Maths?", "right", "bone", 36, 760, "you, for example")
                                + f'<div style="margin-top:44px">{wa_button()}</div>'), 1000),
                   ("dark", slab(W_("One tap on the profile opens WhatsApp.", 54, PAGE, 0, 900), "64px 64px"), None)]))
    s.append(feed([("bone", pad(head(5, N) + H("Fees and timing? Sort them", "directly.", 116, top=170, maxw=940)
                                + P("Shikshaq takes no commission on your fees.", 40, 44)
                                + char("clock", 200, "right:70px;bottom:50px")), 900),
                   ("indigo", slab(W_("You pay your tutor. That is it.", 60, "#fff", 0), "64px 64px"), None)]))
    s.append(feed([("lav", pad(head(6, N) + EB("bonus round", "var(--indigo-deep)", 110) + H("Need practice? Past papers", "too.", 116, "papers", top=14, maxw=940)
                               + P(f"{P_} board papers across ICSE, CBSE and ISC.", 38, 40)
                               + chips([f"first {F['free_questions']} questions need no account"], "bone", 36, top=36)), 900),
                   ("dark", slab(W_("Tutors and papers, one site.", 54, PAGE, 0, 520) + sk.place(url(), "right:64px;top:50%;transform:translateY(-50%)"), "64px 64px"), None)]))
    copy = ["How to find a tutor in", "three steps.", "No group chat required.", "save this", "step 01", "Search by what you", "need.",
            "Subject, class, board, area", "Search", "Maths", "Class X", "ICSE", "your area", "Subject, class, board and area. Mix and match.",
            "step 02", "Read the", "profile.", "Subjects", "Classes", "Boards", "Experience", "Qualifications", "Reviews",
            "Experience, qualifications and reviews, before you message anyone.", "step 03", "Message them", "yourself.",
            "Hi! I found you on Shikshaq. Do you teach Class X ICSE Maths?", "you, for example", "Message on WhatsApp",
            "One tap on the profile opens WhatsApp.", "Fees and timing? Sort them", "directly.", "Shikshaq takes no commission on your fees.",
            "You pay your tutor. That is it.", "bonus round", "Need practice? Past papers", "too.", f"{P_} board papers across ICSE, CBSE and ISC.",
            f"first {F['free_questions']} questions need no account", "Tutors and papers, one site."]
    return "howto", s, copy, ()


# ═════ C4 tutors ════════════════════════════════════════════════════════════════════════════════
def c4():
    s = []
    s.append(feed([("peach", pad(head(1, N) + H("You can explain algebra to a sleepy", "Class IX.", 116, top=170, maxw=960)
                                 + P("Getting found is the hard part. That part is on us.", 40, 44)), 860),
                   ("orange", pad(sk.place(sk.pchip("for tutors", -4, "bone", 46), "left:64px;top:90px")
                                  + char("book", 280, "right:60px;bottom:30px") + ar(INK), "0"), None)]))
    s.append(feed([("bone", pad(head(2, N) + BIG("Free to list.", 168, 150) + H("Keep", "all of it.", 116, "mint", top=40)
                                + P("You set your own rate. Shikshaq takes no commission.", 38, 44)), 900),
                   ("dark", slab(W_("Your rate. Your students. Your fee.", 56, PAGE, 0, 900), "64px 64px"), None)]))
    s.append(feed([("bone", pad(head(3, N) + EB("how you get listed", top=60) + H("Three steps. One", "form.", 104, top=10)
                                + '<div style="display:grid;gap:18px;margin-top:40px">'
                                + step("01", "Fill a form", "At shikshaq.in. Tell us what and who you teach.")
                                + step("02", "We check", "Our team runs a background check.")
                                + step("03", "You are listed", "Our team selects who goes live.") + "</div>"), 1070),
                   ("orange", slab(W_("Not everyone who applies is listed.", 50, INK, 0, 940), "52px 64px"), None)]))
    s.append(feed([("mint", pad(head(4, N) + H("Students message you on", "WhatsApp.", 112, "dark", top=120, maxw=940)
                                + bubble("Hello! Do you teach Class XII ISC Chemistry?", "left", "bone", 38, 760, "a parent, for example")
                                + P("Real people, straight to your phone.", 38, 40, color=INK, weight=600)), 940),
                   ("dark", slab(W_("No middleman. No sold leads.", 58, PAGE, 0), "64px 64px"), None)]))
    s.append(feed([("peach", pad(head(5, N) + H("A profile parents can actually", "read.", 112, top=120, maxw=940)
                                 + chips(["subjects", "classes", "boards", "area", "experience", "qualifications", "reviews"], "bone", 40, 18, top=60)), 900),
                   ("orange", slab(W_("ICSE, ISC, CBSE and State board. Classes IV to XII.", 48, INK, 0, 900), "64px 64px"), None)]))
    s.append(feed([("bone", pad(head(6, N) + H("Apply at", "shikshaq.in", 124, top=170)
                                + P("Know a good tutor? Recommend them on Shikshaq.", 40, 44, 640)
                                + char("star", 220, "right:70px;bottom:60px")), 860),
                   ("dark", slab(W_("Teach on Shikshaq.", 64, PAGE, 0, 520) + sk.place(url(), "right:64px;top:50%;transform:translateY(-50%)"), "64px 64px"), None)]))
    copy = ["You can explain algebra to a sleepy", "Class IX.", "Getting found is the hard part. That part is on us.", "for tutors",
            "Free to list.", "Keep", "all of it.", "You set your own rate. Shikshaq takes no commission.", "Your rate. Your students. Your fee.",
            "how you get listed", "Three steps. One", "form.", "Fill a form", "At shikshaq.in. Tell us what and who you teach.", "We check",
            "Our team runs a background check.", "You are listed", "Our team selects who goes live.", "Not everyone who applies is listed.",
            "Students message you on", "WhatsApp.", "Hello! Do you teach Class XII ISC Chemistry?", "a parent, for example",
            "Real people, straight to your phone.", "No middleman. No sold leads.", "A profile parents can actually", "read.",
            "subjects", "classes", "boards", "area", "experience", "qualifications", "reviews",
            "ICSE, ISC, CBSE and State board. Classes IV to XII.", "Apply at", "shikshaq.in",
            "Know a good tutor? Recommend them on Shikshaq.", "Teach on Shikshaq."]
    return "tutors", s, copy, ()


# ═════ LEARN: shared slide shape (no promotion: logo in the header only, no URL, no product claim) ═══
def learn_slide(i, eb, title, big, body, foot, fill, foot_fill, big_size=150, ch=None, ebc="var(--indigo-deep)"):
    top = (head(i, N) + EB(eb, ebc, 90, 36) + W_(title, 84, INK, 12) + BIG(big, int(big_size * 1.22), 56, IND if fill != "lav" else "var(--indigo-deep)")
           + P(body, 44, 50, 920, INK))
    fg = {"indigo": "#fff", "dark": PAGE, "orange": INK}[foot_fill]
    foot_html = W_(foot, 42, fg, 0, 700 if ch else 940)
    if ch:   # the prop rides in the footer slab, clear of the type; its silhouette must hold on that ground
        ground = {"indigo": sk.C["indigo"], "dark": sk.C["panel"], "orange": sk.C["orange"]}[foot_fill]
        assert sk.character_ok(ch, ground), f"{ch} is lost on {foot_fill}"
        foot_html += char(ch, 200, "right:56px;top:50%;margin-top:-100px")
    return feed([(fill, pad(top), 980), (foot_fill, slab(foot_html, "56px 64px"), None)])


def l1():
    s = [feed([("bone", pad(head(1, N) + H("Maths tricks that feel", "illegal.", 132, top=170)
                            + P("Totally legal. Try them on tonight's homework.", 40, 44)), 840),
               ("indigo", pad(char("calculator", 300, "right:60px;bottom:30px") + ar("#fff"), "0"), None)])]
    s.append(learn_slide(2, "trick 01", "Times 11", "23 \u00d7 11 = 253", "Split the digits. Put their sum in the middle: 2, then 2 + 3, then 3.",
                         "Sum of 10 or more? Carry the 1. 75 \u00d7 11 = 825.", "bone", "indigo", ch="pencil"))
    s.append(learn_slide(3, "trick 02", "Squares ending in 5", "35\u00b2 = 1225", "Multiply the first digit by the next number: 3 \u00d7 4 = 12. Then write 25 after it.",
                         "65\u00b2? 6 \u00d7 7 = 42, so 4225.", "lav", "dark"))
    s.append(learn_slide(4, "trick 03", "The percent swap", "8% of 50 = 50% of 8", "Swap the numbers when one side is easier. Half of 8 is 4.",
                         "18% of 50? Same as 50% of 18, which is 9.", "bone", "orange", big_size=118, ch="notebook"))
    s.append(learn_slide(5, "trick 04", "The 9 times table on your fingers", "9 \u00d7 4 = 36",
                         "Hold up ten fingers. Fold down the 4th. Count the fingers left of the fold (3) and right of it (6).",
                         "Works from 9 \u00d7 1 to 9 \u00d7 10.", "lav", "indigo"))
    s.append(feed([("bone", pad(head(6, N) + H("Save this for the next", "maths test.", 124, "papers", top=170, maxw=920)
                                + P("Which one did you not know? Tell us in the comments.", 40, 44)), 900),
                   ("dark", pad(char("star", 220, "right:70px;top:40px") + W_("Send it to your study group.", 56, PAGE, 0, 600), "64px 64px"), None)]))
    copy = ["Maths tricks that feel", "illegal.", "Totally legal. Try them on tonight's homework.", "trick 01", "Times 11", "23 \u00d7 11 = 253",
            "Split the digits. Put their sum in the middle: 2, then 2 + 3, then 3.", "Sum of 10 or more? Carry the 1. 75 \u00d7 11 = 825.",
            "trick 02", "Squares ending in 5", "35\u00b2 = 1225", "Multiply the first digit by the next number: 3 \u00d7 4 = 12. Then write 25 after it.",
            "65\u00b2? 6 \u00d7 7 = 42, so 4225.", "trick 03", "The percent swap", "8% of 50 = 50% of 8",
            "Swap the numbers when one side is easier. Half of 8 is 4.", "18% of 50? Same as 50% of 18, which is 9.", "trick 04",
            "The 9 times table on your fingers", "9 \u00d7 4 = 36",
            "Hold up ten fingers. Fold down the 4th. Count the fingers left of the fold (3) and right of it (6).", "Works from 9 \u00d7 1 to 9 \u00d7 10.",
            "Save this for the next", "maths test.", "Which one did you not know? Tell us in the comments.", "Send it to your study group."]
    # arithmetic, checked by hand: 23x11=253, 75x11=825, 35^2=1225, 65^2=4225, 0.08x50=4, 0.18x50=9, 9x4=36
    nums = (23, 11, 253, 2, 3, 10, 1, 75, 825, 5, 35, 1225, 4, 12, 25, 65, 6, 7, 42, 4225, 8, 50, 18, 9, 36)
    assert 23 * 11 == 253 and 75 * 11 == 825 and 35 ** 2 == 1225 and 65 ** 2 == 4225 and 9 * 4 == 36 and .18 * 50 == 9
    return "tricks", s, copy, nums


def l2():
    s = [feed([("bone", pad(head(1, N) + H("Mnemonics that actually", "stick.", 132, "papers", top=170)
                            + P("Five memory hooks from the syllabus.", 40, 44)), 840),
               ("orange", pad(char("bulb", 300, "right:70px;bottom:30px") + ar(INK), "0"), None)])]
    s.append(learn_slide(2, "physics", "The rainbow, in order", "VIBGYOR", "Violet, indigo, blue, green, yellow, orange, red.",
                         "Red bends least, violet bends most. That is why they line up.", "bone", "dark", 150, ch="globe"))
    s.append(learn_slide(3, "trigonometry", "Sine, cosine, tangent", "SOH CAH TOA",
                         "Sine is opposite over hypotenuse. Cosine is adjacent over hypotenuse. Tangent is opposite over adjacent.",
                         "Say it like a name. It sticks faster.", "lav", "dark", 150))
    s.append(learn_slide(4, "chemistry", "Redox", "OIL RIG", "Oxidation Is Loss of electrons. Reduction Is Gain of electrons.",
                         "Both happen together. One loses, the other gains.", "bone", "indigo", 160, ch="flask"))
    s.append(learn_slide(5, "maths", "The order of operations", "BODMAS",
                         "Brackets, Orders, then Division and Multiplication, then Addition and Subtraction.",
                         "Divide and multiply left to right. Add and subtract left to right.", "lav", "orange", 150))
    s.append(feed([("bone", pad(head(6, N) + EB("geography", "var(--indigo-deep)", 80) + W_("The planets, from the Sun", 72, INK, 10)
                                + H("My Very Educated Mother Just Served Us", "Noodles.", 92, "papers", top=40, maxw=960)
                                + P("Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.", 36, 40, 900, INK)), 1000),
                   ("dark", slab(W_("Got a better one? Drop it in the comments.", 46, PAGE, 0, 940), "56px 64px"), None)]))
    copy = ["Mnemonics that actually", "stick.", "Five memory hooks from the syllabus.", "physics", "The rainbow, in order", "VIBGYOR",
            "Violet, indigo, blue, green, yellow, orange, red.", "Red bends least, violet bends most. That is why they line up.",
            "trigonometry", "Sine, cosine, tangent", "SOH CAH TOA",
            "Sine is opposite over hypotenuse. Cosine is adjacent over hypotenuse. Tangent is opposite over adjacent.",
            "Say it like a name. It sticks faster.", "chemistry", "Redox", "OIL RIG",
            "Oxidation Is Loss of electrons. Reduction Is Gain of electrons.", "Both happen together. One loses, the other gains.",
            "maths", "The order of operations", "BODMAS", "Brackets, Orders, then Division and Multiplication, then Addition and Subtraction.",
            "Divide and multiply left to right. Add and subtract left to right.", "geography", "The planets, from the Sun",
            "My Very Educated Mother Just Served Us", "Noodles.", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.",
            "Got a better one? Drop it in the comments."]
    return "mnemonics", s, copy, ()


def l3():
    s = [feed([("dark", pad(head(1, N, True, PAGE) + H("How to study when you really", "don't want to.", 120, top=170, maxw=960, color=PAGE)
                            + P("Five tricks. Zero lectures.", 40, 44, color=PAGE)), 860),
               ("bone", pad(char("backpack", 290, "right:70px;bottom:30px") + ar(INK), "0"), None)])]
    s.append(learn_slide(2, "trick 01", "The two minute start", "Just 2 minutes.",
                         "Tell yourself you will only study for 2 minutes. Starting is the hard part. Once you start, carrying on is easier.",
                         "Set a timer. Open the book. That is the whole trick.", "bone", "dark", 130, ch="clock"))
    s.append(learn_slide(3, "trick 02", "25 on, 5 off", "25 / 5", "Study for 25 minutes. Break for 5. After four rounds, take a longer break.",
                         "Phone in another room for the 25. Yes, really.", "lav", "indigo", 190))
    s.append(learn_slide(4, "trick 03", "Close the book", "Say it back.",
                         "Read a page, close the book, explain it out loud. If you get stuck, that is the part to read again.",
                         "Explaining it to a friend counts. So does explaining it to your cat.", "bone", "orange", 150, ch="book"))
    s.append(learn_slide(5, "trick 04", "Space it out", "Day 1, 3, 7",
                         "Revise a chapter the day you learn it, again two days later, then again at the end of the week.",
                         "A little, often, beats a lot the night before.", "lav", "indigo", 170))
    s.append(feed([("bone", pad(head(6, N) + EB("trick 05", "var(--indigo-deep)", 80) + W_("Sleep is revision", 72, INK, 10)
                                + H("Your brain files what you learned while you", "sleep.", 104, "papers", top=40, maxw=960)
                                + P("An all nighter skips that step. Sleep, then revise in the morning.", 38, 40, 900, INK)), 1000),
                   ("dark", slab(W_("Send this to the friend who says they will start tomorrow.", 44, PAGE, 0, 940), "56px 64px"), None)]))
    copy = ["How to study when you really", "don't want to.", "Five tricks. Zero lectures.", "trick 01", "The two minute start", "Just 2 minutes.",
            "Tell yourself you will only study for 2 minutes. Starting is the hard part. Once you start, carrying on is easier.",
            "Set a timer. Open the book. That is the whole trick.", "trick 02", "25 on, 5 off", "25 / 5",
            "Study for 25 minutes. Break for 5. After four rounds, take a longer break.", "Phone in another room for the 25. Yes, really.",
            "trick 03", "Close the book", "Say it back.",
            "Read a page, close the book, explain it out loud. If you get stuck, that is the part to read again.",
            "Explaining it to a friend counts. So does explaining it to your cat.", "trick 04", "Space it out", "Day 1, 3, 7",
            "Revise a chapter the day you learn it, again two days later, then again at the end of the week.",
            "A little, often, beats a lot the night before.", "trick 05", "Sleep is revision", "Your brain files what you learned while you",
            "sleep.", "An all nighter skips that step. Sleep, then revise in the morning.",
            "Send this to the friend who says they will start tomorrow."]
    return "study", s, copy, (1, 2, 3, 5, 7, 25)


BUILDS = [c1, c2, c3, c4, l1, l2, l3]


async def main(only):
    for b in BUILDS:
        slug, slides, copy, nums = b()
        if only and slug not in only:
            continue
        gate_copy(copy, nums)
        jobs = [(body, f"{OUT}/carousel-{slug}-{k:02d}.png", FEED, False) for k, body in enumerate(slides, 1)]
        await render_all(jobs, sheet=f"{OUT}/_sheet-carousel-{slug}.png", cols=6)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
