"""Pack the Shikshaq organic run into out/shikshaq/Shikshaq_Organic_Pack.zip, in posting order. Run after the build scripts
and shik_organic_captions.py:  python scratchpad/shik_organic_pack.py"""
import os, sys, glob, shutil, zipfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, "scratchpad"); sys.path.insert(0, "engine")
import importlib.util as u
sp = u.spec_from_file_location("caps", "scratchpad/shik_organic_captions.py"); caps = u.module_from_spec(sp); sp.loader.exec_module(caps)
SRC = "out/shikshaq/organic"; ROOT = "Shikshaq_Organic_Pack"; OUT = f"out/shikshaq/{ROOT}"
shutil.rmtree(OUT, ignore_errors=True)
DAYS = {"Mon": "1Mon", "Tue": "2Tue", "Thu": "3Thu", "Fri": "4Fri", "Sat": "5Sat"}
NAMES = {"c1-what": "carousel_what-is-shikshaq", "c2-why": "carousel_why-we-built-it", "c3-howto": "carousel_how-to-find-a-tutor",
         "c4-tutors": "carousel_for-tutors", "l1-tricks": "carousel_maths-tricks", "l2-mnemonics": "carousel_mnemonics",
         "l3-study": "carousel_study-habits", "l4-pairs": "carousel_english-pairs",
         "l5-divisible": "carousel_divisibility-rules", "l6-science": "carousel_science-facts"}
def files_for(spec):
    stem = spec.split("..")[0]
    if stem.endswith("-01"):
        return sorted(glob.glob(f"{SRC}/{stem[:-3]}-[0-9][0-9].png"))
    return [f"{SRC}/{spec}.png"]
def caption_txt(k):
    pillar, files, cap, alt, tags, _ = caps.POSTS[k]
    return f"{cap}\n\n{' '.join(caps.BASE + tags)}\n\n---\nAlt text: {alt}\nPillar: {pillar}\n"
def post(folder, k):
    os.makedirs(folder)
    fs = files_for(caps.POSTS[k][1]); assert fs and all(os.path.exists(f) for f in fs), k
    for i, f in enumerate(fs, 1):
        shutil.copy(f, f"{folder}/slide-{i:02d}.png" if len(fs) > 1 else f"{folder}/post.png")
    open(f"{folder}/caption.txt", "w").write(caption_txt(k))
    return len(fs)
n = 0
for slot, k in caps.CALENDAR:
    w, d = slot.split()
    name = NAMES.get(k, "single_" + k[2:])
    n += post(f"{OUT}/01_Feed_Posts/Week{w[1]}/{DAYS[d]}_{name}", k)
sched = {k for _, k in caps.CALENDAR}
for i, k in enumerate([k for k in caps.POSTS if k not in sched], 1):
    n += post(f"{OUT}/01_Feed_Posts/Reserve/R{i}_single_{k[2:]}", k)
SER = [("about", "01_About"), ("faq", "02_FAQ"), ("how", "03_How-it-works"), ("study", "04_Study-snacks"), ("tutors", "05_For-tutors")]
for key, lab in SER:
    d = f"{OUT}/02_Story_Highlights/{lab}"; os.makedirs(d)
    for f in sorted(glob.glob(f"{SRC}/story-{key}-[0-9][0-9].png")):
        shutil.copy(f, f"{d}/story-{f[-6:-4]}.png"); n += 1
COV = [("start", "01_Start-here"), ("faq", "02_FAQ"), ("how", "03_How-it-works"), ("tutors", "04_For-tutors"),
       ("about", "05_About"), ("study", "06_Study-snacks"), ("papers", "07_Papers")]
os.makedirs(f"{OUT}/03_Highlight_Covers")
for k, lab in COV:
    shutil.copy(f"{SRC}/cover-{k}.png", f"{OUT}/03_Highlight_Covers/{lab}.png"); n += 1
os.makedirs(f"{OUT}/04_WhatsApp_DPs")
for k, lab in (("brand", "official-broadcast"), ("tutors", "tutors-group"), ("parents", "parents-group"), ("study", "study-squad")):
    shutil.copy(f"{SRC}/dp-{k}.png", f"{OUT}/04_WhatsApp_DPs/dp_{lab}.png"); n += 1
os.makedirs(f"{OUT}/05_Contact_Sheets")
for f in glob.glob(f"{SRC}/_sheet-*.png"):
    shutil.copy(f, f"{OUT}/05_Contact_Sheets/{os.path.basename(f)[1:]}")
shutil.copy(f"{SRC}/schedule.md", f"{OUT}/schedule.md")
open(f"{OUT}/README.txt", "w").write("""SHIKSHAQ ORGANIC PACK

01_Feed_Posts      40 posts in posting order (Week1 to Week8, Mon Tue Thu Fri Sat, 19:30 IST). 10 are about Shikshaq.
                   Each folder: the image(s) in swipe order + caption.txt (caption, hashtags, alt text).
02_Story_Highlights  5 series of 11 stories (story-00 is the opener). Post one series a week, then pin it.
                   Week 1: About + FAQ, Week 2: How it works, Week 3: Study snacks, Week 4: For tutors.
                   Weeks 5 to 8: no new series; reshare the day's learn post to story with a poll or quiz sticker.
03_Highlight_Covers  7 covers, numbered in pin order. "Start here" = About 00 to 03 + How it works 00.
04_WhatsApp_DPs    4 group pictures (square; WhatsApp crops to a circle, everything sits inside it).
05_Contact_Sheets  overview of everything at a glance.
schedule.md        the full calendar with every caption in one file.

BEFORE POSTING
1. Re-read the live counts on shikshaq.in (157 tutors, 661 papers were read on 2026-11-27).
2. Fact-check the learn posts (pi, algebra, petrichor, mnemonics, maths tricks; from week 5: Howrah Bridge,
   salary and salt, Venus, the octopus, sunlight timing).
3. Confirm the tutor vetting lines still describe the process.
Nothing here posts automatically.
""")
z = f"out/shikshaq/{ROOT}.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for dp, _, fs in os.walk(OUT):
        for f in sorted(fs):
            p = os.path.join(dp, f); zf.write(p, os.path.relpath(p, "out/shikshaq"))
print(n, "assets;", os.path.getsize(z) // 1024, "KB")
