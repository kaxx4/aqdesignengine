"""Shikshaq organic run (2026-12-20): captions, alt text and the 8-week schedule for every feed post.

Every caption and alt line goes through sk.copy_gate (no dashes, no superlatives, every number traced to
FACTS or declared below as arithmetic). Writes out/shikshaq/organic/schedule.md. Nothing is posted:
a person copies each caption into Instagram by hand. Strategy and reasoning: brain/SHIKSHAQ_ORGANIC.md.

    python scratchpad/shik_organic_captions.py
"""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, "engine")
import shikshaq as sk

sk.confirm("papers", 661, "owner, 2026-12-20")
OUT = "out/shikshaq/organic"
MAX_CHARS, MAX_TAGS = 900, 8
BASE = ["#Shikshaq", "#Kolkata"]

# key -> (pillar, files, caption, alt, extra tags, arithmetic numbers on the piece)
POSTS = {
    "c1-what": ("SHIKSHAQ", "carousel-what-01..06",
        "Shikshaq, the short version.\n\nA place to find a tutor in Kolkata. Search by subject, class, board and area, "
        "read the profile, then message the tutor yourself on WhatsApp. Families pay nothing to use it and tutors "
        "keep all of their fee.\n\nWe also keep 661 board papers for practice, free to read.\n\nSave this and send it "
        "to whoever is still asking around.",
        "Six slides explaining Shikshaq: a tutor directory and a past paper library for Kolkata, free for families.",
        ["#KolkataTutors", "#HomeTuition", "#ICSE", "#CBSE"], ()),
    "c2-why": ("SHIKSHAQ", "carousel-why-01..06",
        "Why we built Shikshaq.\n\nFinding a tutor in Kolkata meant asking around: aunties, group chats, school "
        "notice boards. So we surveyed 80 people. 87.5% rated finding a tutor 3 or more out of 5 for difficulty, "
        "and 85% had hired a tutor with no checks at all.\n\nSo we built one place to look. Every tutor is checked "
        "and selected by our team. The average tutor search went from 11 days to 48 hours or less.\n\nWe are "
        "AquaTerra, an NGO whose team are students.",
        "Six slides: the survey numbers behind Shikshaq and what changed after it launched.",
        ["#KolkataParents", "#Education", "#AquaTerra"], ()),
    "c3-howto": ("SHIKSHAQ", "carousel-howto-01..06",
        "How to find a tutor in three steps. No group chat required.\n\n1. Search by what you need: subject, class, "
        "board, area.\n2. Read the profile: experience, qualifications and reviews.\n3. Message them yourself. One "
        "tap opens WhatsApp.\n\nFees and timing you sort directly with the tutor. Shikshaq takes no commission.\n\n"
        "Save this for the next time someone asks you for a number.",
        "Six slides showing the three steps to find a tutor on Shikshaq, with a search bar and a profile card.",
        ["#KolkataTutors", "#HomeTuition", "#StudentLife"], ()),
    "c4-tutors": ("SHIKSHAQ", "carousel-tutors-01..06",
        "For tutors. You can explain algebra to a sleepy Class IX. Getting found is the hard part, and that part "
        "is on us.\n\nFree to list. You set your own rate and keep all of it. Students and parents message you on "
        "WhatsApp, with no middleman and no sold leads. Not everyone who applies is listed: our team runs a "
        "background check and selects who goes live.\n\nApply at shikshaq.in. Know a good tutor? Send them this.",
        "Six slides for tutors: free to list, keep your whole fee, and the three steps to get listed.",
        ["#TutorsOfKolkata", "#TeachersOfInstagram", "#HomeTuition"], ()),
    "l1-tricks": ("LEARN", "carousel-tricks-01..06",
        "Maths tricks that feel illegal. Totally legal.\n\nTimes 11, squares ending in 5, the percent swap and the "
        "9 times table on your fingers. Try them on tonight's homework, then tell us which one you did not know.\n\n"
        "Send it to your study group.",
        "Six slides of mental maths tricks, each with a worked example.",
        ["#MathsTricks", "#StudyTips", "#ICSE", "#CBSE"], (11, 5, 9)),
    "l2-mnemonics": ("LEARN", "carousel-mnemonics-01..06",
        "Mnemonics that actually stick. VIBGYOR, SOH CAH TOA, OIL RIG, BODMAS and the planets from the Sun.\n\n"
        "Got a better one? Drop it in the comments.",
        "Six slides of memory hooks from the school syllabus across physics, trigonometry, chemistry, maths and geography.",
        ["#StudyTips", "#BoardExams", "#Science"], ()),
    "l3-study": ("LEARN", "carousel-study-01..06",
        "How to study when you really do not want to. Five tricks, zero lectures.\n\nThe two minute start, 25 on "
        "and 5 off, close the book and say it back, space it out, and sleep as revision.\n\nSend this to the friend "
        "who says they will start tomorrow.",
        "Six slides of study habits: a short start, timed blocks, recall, spacing and sleep.",
        ["#StudyTips", "#StudyMotivation", "#BoardExams"], (2, 25, 5)),
    "s-aunty": ("SHIKSHAQ", "single-aunty",
        "The aunty network is not a search engine. Shikshaq is.\n\nSearch tutors by subject, class, board and area "
        "at shikshaq.in.",
        "Poster: the aunty network is not a search engine. A kulhad of chai sits beside the line.",
        ["#KolkataParents", "#KolkataTutors"], ()),
    "s-sum": ("SHIKSHAQ", "single-sum",
        "Stuck on the same sum since Tuesday? Find a Maths tutor who explains it the way you get it. Search Maths, "
        "pick your class and board at shikshaq.in.",
        "Poster: stuck on the same sum since Tuesday, with a calculator character.",
        ["#Maths", "#KolkataTutors"], ()),
    "s-fee": ("SHIKSHAQ", "single-fee",
        "Your tutor's fee goes to your tutor. All of it.\n\nShikshaq takes no commission, and it is free for "
        "families to use.",
        "Poster in heavy type: your tutor's fee goes to your tutor, all of it.",
        ["#TutorsOfKolkata", "#HomeTuition"], ()),
    "s-papers": ("SHIKSHAQ", "single-papers",
        "661 past papers. Zero excuses.\n\nICSE, CBSE and ISC board papers, free to read at shikshaq.in. The first "
        "2 questions need no account.",
        "Poster: 661 past papers, zero excuses, with a notebook character.",
        ["#BoardExams", "#PastPapers", "#ICSE", "#CBSE"], ()),
    "s-tutors157": ("SHIKSHAQ", "single-tutors157",
        "157 tutors in Kolkata. One tap to WhatsApp.\n\nSearch, read the profile, message them yourself.",
        "Poster: 157 tutors, one tap to WhatsApp, with the orange mascot.",
        ["#KolkataTutors", "#HomeTuition"], ()),
    "s-teachers": ("SHIKSHAQ", "single-teachers",
        "For tutors: your students already know you are good. Now parents can find you.\n\nFree to list. You set "
        "your rate and keep all of it. Apply at shikshaq.in.",
        "Poster for tutors: parents can find you now, with a graduation cap character.",
        ["#TutorsOfKolkata", "#TeachersOfInstagram"], ()),
    "s-snooze": ("RELATE", "single-snooze",
        "The study plan vs the clock. Tag the friend who starts at a round number.",
        "A chat between a student and the clock: I will start at 7, then okay, 8, a round number.",
        ["#StudentLife", "#Relatable"], (7, 8, 6, 58, 1)),
    "s-starterpack": ("RELATE", "single-starterpack",
        "Exam hall starter pack. Admit card checked twice, two pens and one pencil, a scale, a geometry box, a "
        "watch and a calm head.\n\nSave this for the night before.",
        "A grid of six exam hall essentials drawn as small characters.",
        ["#BoardExams", "#StudentLife"], ()),
    "s-petrichor": ("LEARN", "single-petrichor",
        "Word of the day: petrichor. The smell of rain on dry ground.\n\nKolkata, after the first shower of the "
        "monsoon. That smell has a name.",
        "Dictionary style poster for the word petrichor, with a globe character.",
        ["#WordOfTheDay", "#English", "#Monsoon"], ()),
    "s-pi": ("LEARN", "single-pi",
        "Forget Pi Day. In India, 22/7 is 22 July.\n\n22/7 is the fraction most of us learned for pi: close "
        "enough for Class VIII, not close enough for Class XII.",
        "Poster comparing 22 over 7, which is 3.142857, with pi, which is 3.14159.",
        ["#Maths", "#FunFacts"], (22, 7, 3.142857, 3.14159)),
    "s-algebra": ("LEARN", "single-algebra",
        "Algebra comes from the Arabic al jabr, meaning restoring broken parts. It is from the title of a book by "
        "the mathematician al Khwarizmi, written in the 9th century.\n\nSo every equation you balance is, "
        "technically, a repair job.",
        "Word history poster: algebra comes from the Arabic al jabr.",
        ["#Maths", "#FunFacts", "#History"], (9,)),
    "s-fewer": ("LEARN", "single-fewer",
        "Fewer or less? Fewer for things you can count: fewer mistakes, fewer marks lost. Less for things you "
        "cannot: less time, less water, less stress.\n\nQuick test: you can count marks, so it is fewer marks.",
        "Grammar poster with two answer cards: fewer for countable things, less for uncountable ones.",
        ["#English", "#Grammar"], ()),
    "s-chai": ("RELATE", "single-chai",
        "Before an exam: chai or coffee? Or just water, because you are nervous. Vote in the comments, we are counting.",
        "This or that poster: chai, coffee, or just water before an exam.",
        ["#StudentLife", "#Kolkata"], ()),
    "s-onechapter": ("RELATE", "single-onechapter",
        "One chapter. Not the whole syllabus. Finish one, tick it off. That is a good day.\n\nSave this for the "
        "day it feels like too much.",
        "Poster in heavy type: one chapter, not the whole syllabus.",
        ["#StudyMotivation", "#BoardExams"], ()),
    "s-handwriting": ("RELATE", "single-handwriting",
        "Your handwriting in an exam: page 1, neat and calm with margins drawn. The last 10 minutes, a doctor's "
        "prescription.\n\nTip: write the answer number big. The examiner will thank you.",
        "Two cards compare neat handwriting on page one with rushed writing in the last ten minutes.",
        ["#StudentLife", "#BoardExams"], (1, 10)),
    "s-riddle": ("LEARN", "single-riddle",
        "Brain break: what has keys but cannot open a lock? Think for ten seconds before you swipe your eyes down.\n\n"
        "Answer on the poster. Too easy? Send us a harder one.",
        "Riddle poster: what has keys but cannot open a lock. The answer, a piano, sits in the footer.",
        ["#Riddles", "#BrainTeaser"], ()),
    # ── batch 2 (2026-12-21): weeks 5 to 8, LEARN and RELATE only ──
    "l4-pairs": ("LEARN", "carousel-pairs-01..06",
        "Words that look alike and are not. Five pairs that cost marks in English papers: affect and effect, its "
        "and it's, stationary and stationery, principal and principle, lose and loose.\n\nEach slide has a memory "
        "hook. Save it for the next essay.",
        "Six slides on confusable English word pairs, each with a meaning, an example and a memory hook.",
        ["#English", "#Grammar", "#ICSE", "#CBSE"], ()),
    "l5-divisible": ("LEARN", "carousel-divisible-01..06",
        "Divisible or not? Know in three seconds. Four rules, no long division: add the digits for 3 and 9, "
        "check the last two digits for 4, and alternate the digits for 11.\n\nLast slide is your turn. Answer in "
        "the comments before you read the footer.",
        "Six slides of divisibility rules for 3, 4, 9 and 11, each with a worked example, and a practice question.",
        ["#MathsTricks", "#Maths", "#ICSE", "#CBSE"], (3, 9, 4, 11)),
    "l6-science": ("LEARN", "carousel-science-01..06",
        "Science facts that sound fake. An octopus has three hearts. A banana is a berry and a strawberry is not. "
        "A day on Venus is longer than its year. Space is silent. Ice floats because water expands as it "
        "freezes.\n\nAll five are true. Quiz someone at dinner.",
        "Six slides of surprising school science facts across biology, botany, space, physics and chemistry.",
        ["#Science", "#FunFacts", "#StudyTips"], ()),
    "s-skyblue": ("LEARN", "single-skyblue",
        "Why is the sky blue? Air scatters short blue light far more than long red light, so blue reaches you "
        "from every part of the sky.\n\nAt sunset the light crosses more air and the blue scatters away. That is "
        "why the Hooghly turns orange in the evening.",
        "Science poster: why the sky is blue, with a globe character.",
        ["#Science", "#Physics", "#FunFacts"], ()),
    "s-sunlight": ("LEARN", "single-sunlight",
        "The sunlight on your desk left the Sun about 8 minutes and 20 seconds ago. It crossed about 15 crore "
        "kilometres to get there.\n\nOld news, still bright. Never look straight at it.",
        "Space poster: sunlight takes 8 minutes 20 seconds to reach Earth.",
        ["#Science", "#Space", "#FunFacts"], (8, 20, 15)),
    "s-ephemeral": ("LEARN", "single-ephemeral",
        "Word of the day: ephemeral. Lasting a very short time.\n\nLike the last phuchka on the plate. Use it in "
        "your next essay and watch the teacher look up.",
        "Dictionary style poster for the word ephemeral.",
        ["#WordOfTheDay", "#English", "#Vocabulary"], ()),
    "s-palindrome": ("LEARN", "single-palindrome",
        "Read it backwards: Malayalam. A palindrome reads the same in both directions. So do level, radar and "
        "refer.\n\nKnow a longer one? Put it in the comments.",
        "Word poster: Malayalam is a palindrome, the same read forwards and backwards.",
        ["#English", "#WordPlay", "#FunFacts"], ()),
    "s-ieeg": ("LEARN", "single-ieeg",
        "i.e. or e.g.? i.e. means that is: the exact thing. Our state capital, i.e. Kolkata. e.g. means for "
        "example: one of many. A sweet, e.g. a rosogolla.\n\nMemory hook: e.g. is example given, i.e. is in essence.",
        "Grammar poster comparing i.e. and e.g. with one example each.",
        ["#English", "#Grammar"], ()),
    "s-n1089": ("LEARN", "single-n1089",
        "Maths magic. Pick a 3 digit number whose first and last digits differ by 2 or more. Reverse it, take the "
        "smaller from the bigger, then reverse the answer and add.\n\nYou land on 1089. Try it and tell us if it "
        "breaks.",
        "Maths trick poster: a worked example from 532 to 1089 in three steps.",
        ["#MathsTricks", "#Maths", "#BrainTeaser"], (3, 2, 1089, 532)),
    "s-howrah": ("LEARN", "single-howrah",
        "Howrah Bridge has no nuts and bolts. It is held together by rivets. It opened in 1943 and still carries "
        "the city across the Hooghly every day.\n\nNext time you cross it, look up.",
        "Kolkata poster: Howrah Bridge is held together by rivets, not nuts and bolts.",
        ["#HowrahBridge", "#KolkataHistory", "#FunFacts"], ()),
    "s-salary": ("LEARN", "single-salary",
        "Salary comes from the Latin salarium, linked to sal, meaning salt. Historians still argue about exactly "
        "why.\n\nSo worth your salt is older than your first pay slip.",
        "Word history poster: salary comes from the Latin word for salt.",
        ["#WordHistory", "#English", "#FunFacts"], ()),
    "s-phone": ("RELATE", "single-phone",
        "I will just check one notification. Then study.\n\n47 minutes later: why is the chapter still on page 1?\n\n"
        "Fix: phone in another room. Every time.",
        "Relatable poster: checking one notification turns into 47 minutes.",
        ["#StudentLife", "#StudyTips"], (47, 1)),
    "s-tuitiontypes": ("RELATE", "single-tuitiontypes",
        "Types of students in tuition. Here for the notes, brought the snacks, asks if it will come in the exam, did "
        "the homework early, forgot the copy again, asks the sum they already know.\n\nTag the one who is all six.",
        "A grid of six tuition student types, each a small character with a label.",
        ["#StudentLife", "#Tuition"], ()),
    "s-nightbefore": ("RELATE", "single-nightbefore",
        "The night before the exam: brain at full speed, syllabus at full size. The first day of the holidays: all "
        "the time in the world, zero thoughts.\n\nSame brain. Explain that.",
        "Two cards compare the night before an exam with the first day of the holidays.",
        ["#StudentLife", "#BoardExams"], ()),
    "s-important": ("RELATE", "single-important",
        "When the teacher says this will come in the exam, the highlighter comes out and the back bench wakes up.\n\n"
        "And then it was not on the paper. Or was it?",
        "Relatable poster: the class reacts when the teacher says this will come in the exam.",
        ["#StudentLife", "#SchoolLife"], ()),
    "s-rainday": ("RELATE", "single-rainday",
        "Rain in Kolkata. School or not?\n\nThe group chat knows nothing. The group chat knows it all.",
        "A group chat on a rainy night: is there school tomorrow?",
        ["#KolkataRains", "#StudentLife", "#Monsoon"], ()),
    "s-resultday": ("RELATE", "single-resultday",
        "Result day. A relative, before saying hello: so, how much did you get?\n\nOur advice: smile, offer a "
        "sweet, change the subject.",
        "Relatable poster: at every family function on result day, a relative asks how much you got.",
        ["#StudentLife", "#BoardExams"], ()),
}

# 8 weeks x 5 posts at 19:30 IST. Weeks 5 to 8 (batch 2) are LEARN and RELATE, with the three batch 1 reserve
# Shikshaq posters in the Fri/Sat Shikshaq slots, so the run stays at 10 of 40 Shikshaq posts (25%).
CALENDAR = [
    ("W1 Mon", "c1-what"), ("W1 Tue", "s-petrichor"), ("W1 Thu", "l1-tricks"), ("W1 Fri", "s-aunty"), ("W1 Sat", "s-snooze"),
    ("W2 Mon", "c2-why"), ("W2 Tue", "s-pi"), ("W2 Thu", "l2-mnemonics"), ("W2 Fri", "s-starterpack"), ("W2 Sat", "s-papers"),
    ("W3 Mon", "c3-howto"), ("W3 Tue", "s-algebra"), ("W3 Thu", "l3-study"), ("W3 Fri", "s-chai"), ("W3 Sat", "s-riddle"),
    ("W4 Mon", "s-fewer"), ("W4 Tue", "c4-tutors"), ("W4 Thu", "s-onechapter"), ("W4 Fri", "s-handwriting"), ("W4 Sat", "s-fee"),
    ("W5 Mon", "l4-pairs"), ("W5 Tue", "s-skyblue"), ("W5 Thu", "s-phone"), ("W5 Fri", "s-sum"), ("W5 Sat", "s-palindrome"),
    ("W6 Mon", "l5-divisible"), ("W6 Tue", "s-ephemeral"), ("W6 Thu", "s-tuitiontypes"), ("W6 Fri", "s-n1089"), ("W6 Sat", "s-tutors157"),
    ("W7 Mon", "l6-science"), ("W7 Tue", "s-howrah"), ("W7 Thu", "s-nightbefore"), ("W7 Fri", "s-ieeg"), ("W7 Sat", "s-rainday"),
    ("W8 Mon", "s-sunlight"), ("W8 Tue", "s-important"), ("W8 Thu", "s-salary"), ("W8 Fri", "s-resultday"), ("W8 Sat", "s-teachers"),
]
STORIES = {"W1": "about (Sun to Tue), faq (Wed to Sat)", "W2": "how", "W3": "study", "W4": "tutors",
           **{f"W{n}": "no new series: reshare the day's LEARN post to story with a poll or quiz sticker; highlights stay pinned" for n in (5, 6, 7, 8)}}


def check():
    errs = []
    for k, (pillar, _, cap, alt, tags, nums) in POSTS.items():
        e, _ = sk.copy_gate([cap, alt], extra_ok=nums)
        errs += [f"{k}: {x}" for x in e]
        tagline = BASE + tags
        if len(cap) + 2 + len(" ".join(tagline)) > MAX_CHARS:
            errs.append(f"{k}: caption over {MAX_CHARS} chars")
        if len(tagline) > MAX_TAGS:
            errs.append(f"{k}: {len(tagline)} hashtags, limit {MAX_TAGS}")
    sched = [k for _, k in CALENDAR]
    assert len(set(sched)) == len(sched), "a post is scheduled twice"
    assert set(sched) <= set(POSTS), "the calendar names a post with no caption"
    promo = sum(POSTS[k][0] == "SHIKSHAQ" for k in sched)
    if promo / len(sched) > 0.35:
        errs.append(f"calendar is {promo}/{len(sched)} Shikshaq posts, over the 35% ceiling")
    return errs, promo, len(sched)


def write():
    errs, promo, n = check()
    if errs:
        raise sk.ShikshaqError("captions failed:\n  " + "\n  ".join(errs))
    L = ["# Shikshaq organic: schedule and captions", "",
         f"Generated by `scratchpad/shik_organic_captions.py`. 19:30 IST. {promo} of {n} scheduled posts are about "
         "Shikshaq. Nothing posts automatically; copy each caption by hand.", ""]
    for slot, k in CALENDAR:
        pillar, files, cap, alt, tags, _ = POSTS[k]
        if slot.endswith("Mon"):
            L += [f"## Week {slot[1]}", f"Stories this week: {STORIES[slot[:2]]}", ""]
        L += [f"### {slot} 19:30 . {k} ({pillar})", f"Files: `{files}`", "", cap, "", " ".join(BASE + tags), "",
              f"Alt text: {alt}", ""]
    reserve = [k for k in POSTS if k not in {k for _, k in CALENDAR}]
    L += ["## Reserve (captioned, not scheduled)", ""]
    for k in reserve:
        pillar, files, cap, alt, tags, _ = POSTS[k]
        L += [f"### {k} ({pillar})", f"Files: `{files}`", "", cap, "", " ".join(BASE + tags), "", f"Alt text: {alt}", ""]
    os.makedirs(OUT, exist_ok=True)
    open(f"{OUT}/schedule.md", "w").write("\n".join(L))
    print(f"schedule.md: {n} scheduled ({promo} Shikshaq), {len(reserve)} in reserve, every caption CLEAN")


if __name__ == "__main__":
    write()
