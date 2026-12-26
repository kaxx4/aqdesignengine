"""Self-test for engine/brainweb.py. Each assertion reproduces a failure the web exists to prevent.
Runs entirely in a temp dir — never touches the real ledger.

Run:  PYTHONIOENCODING=utf-8 python scratchpad/test_brainweb.py
"""
import os, sys, tempfile, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
spec = importlib.util.spec_from_file_location("brainweb", os.path.join(ROOT, "engine", "brainweb.py"))
bw = importlib.util.module_from_spec(spec); spec.loader.exec_module(bw)

n = 0
def ok(cond, msg):
    global n
    n += 1
    if not cond:
        print(f"FAIL {n}: {msg}"); sys.exit(1)

tmp = tempfile.mkdtemp()
bw.BRAIN = os.path.join(tmp, "brain"); bw.PUB = os.path.join(bw.BRAIN, "web"); bw.PRIV = os.path.join(bw.BRAIN, "_private")
bw.LEDGERS = {"public": os.path.join(bw.PUB, "ledger.jsonl"), "private": os.path.join(bw.PRIV, "ledger.jsonl")}
os.makedirs(bw.BRAIN)
open(os.path.join(bw.BRAIN, "VOICE.md"), "w").write("# VOICE\n\nNever guilt-trip a donor and never savior-frame the children we work with, ever.\n")
open(os.path.join(bw.BRAIN, "GAPS.md"), "w").write("# GAPS\n\nSee [[voice]] and [[nothing_like_it_xyz]] [[CLAIMS]] for more.\n")

# 1. a claim is stored once; re-asserting it reinforces instead of duplicating
i, st = bw.add_claim("The website is ngoaquaterra.com and the handle is ngo.aquaterra", "fact", "VOICE", ["brand"])
ok(st == "new", "first claim is new")
i2, st2 = bw.add_claim("The website is ngoaquaterra.com and the handle is ngo.aquaterra", "fact", "VOICE")
ok(i2 == i and st2 == "reinforced", "exact re-assertion reinforces")
i3, st3 = bw.add_claim("website is ngoaquaterra.com and the handle is ngo.aquaterra on instagram", "fact", "VOICE")
ok(i3 == i and st3 == "reinforced-similar", "near-duplicate reinforces the original, not a second claim")
S = bw.load()
ok(len(bw.live(S)) == 1 and S["claims"][i]["reinforce"] >= 2, "one live claim carrying the reinforcement")

# 2. retrieval finds claims AND prose, and a pull is recorded as a use
res = bw.query("website handle")
ok(any(c["id"] == i for c in res["claims"]), "query finds the claim")
res = bw.query("guilt-trip savior-frame children")
ok(any("VOICE.md" in p[0] for p in res["passages"]), "query finds the prose passage")
ok(bw.load()["claims"][i]["uses"] >= 1, "retrieval logged a use")

# 3. feedback moves weight; a claim rejected twice with no support is retired, reversibly
j, _ = bw.add_claim("Posters should use glossy chrome gradients for depth", "design", "VOICE", conf=0.6)
w0 = bw.weight(bw.load()["claims"][j])
bw.feedback(j, "reject", "chrome is banned for AQ")
ok(bw.weight(bw.load()["claims"][j]) < w0, "reject lowers weight")
bw.feedback(j, "reject", "still banned")
S = bw.load()
ok(S["claims"][j]["retired"] and j not in bw.live(S), "twice-rejected claim is retired by heal")
bw._append("public", dict(op="unretire", ref=j))
ok(not bw.load()["claims"][j]["retired"], "retirement is reversible")

# 4. a corrupt ledger line is quarantined; the web still loads
with open(bw.LEDGERS["public"], "a") as f:
    f.write("{not json at all\n")
S = bw.load()
ok(S["bad"] == 1 and i in S["claims"], "corrupt line skipped, rest intact")
bw.heal(quiet=True)
ok(os.path.isfile(bw.LEDGERS["public"] + ".bad"), "corrupt line quarantined to .bad")

# 5. derived view is rebuilt after deletion
p = os.path.join(bw.PUB, "CLAIMS.md")
os.remove(p); bw.heal(quiet=True)
ok(os.path.isfile(p) and i in open(p, encoding="utf-8").read(), "CLAIMS.md regenerated from the ledger")

# 6. a gate rule that keeps firing opens a gap claim (self-opened, once)
for _ in range(bw.RULE_PRESSURE_N):
    bw.log_gate(["collision"], ctx="t")
bw.heal(quiet=True); bw.heal(quiet=True)
gaps = [c for c in bw.live(bw.load()).values() if c["kind"] == "gap" and "collision" in c["tags"]]
ok(len(gaps) == 1, "noisy gate rule opened exactly one gap")

# 7. a claim whose home doc vanished is re-homed, not orphaned
k, _ = bw.add_claim("Shikshaq uses a black background with orange neon accents", "design", "DELETED_DOC", ["shikshaq"])
ok(bw.load()["claims"][k]["home"] in bw.doc_stems(), "orphaned home repaired to an existing doc")

# 8. a supersede cycle is cut
bw._append("public", dict(op="supersede", old=i, new=k))
bw._append("public", dict(op="supersede", old=k, new=i))
bw.heal(quiet=True)
S = bw.load()
ok(not (S["claims"][i]["superseded_by"] and S["claims"][k]["superseded_by"]), "supersede cycle cut")

# 9. broken wikilinks: case-only is fixable, unknown is reported not guessed, dry run changes nothing
tg = {t: (s, kd) for _, _, t, s, kd in bw.broken_links()}
ok(tg["voice"] == ("VOICE", "case"), "case-only break has a safe fix")
ok(tg["nothing_like_it_xyz"][0] is None, "unknown target is not guessed")
ok("CLAIMS" not in tg, "a link to a generated note (brain/web/CLAIMS.md) is not broken")
before = open(os.path.join(bw.BRAIN, "GAPS.md")).read()
bw.heal(check=True, quiet=True)
ok(open(os.path.join(bw.BRAIN, "GAPS.md")).read() == before, "heal --check edits nothing")
bw.heal(apply_docs=True, quiet=True)
after = open(os.path.join(bw.BRAIN, "GAPS.md")).read()
ok("[[VOICE]]" in after and "[[nothing_like_it_xyz]]" in after, "apply-docs fixes safe links only")

# 10. private claims never land in the public ledger or CLAIMS.md
pc, _ = bw.add_claim("Internal figure that must not be published anywhere", "fact", "VOICE", private=True)
ok(pc not in open(bw.LEDGERS["public"], encoding="utf-8").read(), "private claim kept out of public ledger")
ok(pc not in open(os.path.join(bw.PUB, "CLAIMS.md"), encoding="utf-8").read(), "private claim kept out of CLAIMS.md")

# 11. telemetry cannot break a caller (unwritable ledger path)
bw.LEDGERS = {"public": os.path.join(tmp, "brain", "VOICE.md", "x", "ledger.jsonl"), "private": bw.LEDGERS["private"]}
bw.log_gate(["bounds"]); bw.log_use("cdeadbeef")
ok(True, "log_gate/log_use swallow write errors")

# 12. the PUBLIC digest never prints private claims (it once leaked a price and a phone number)
pc2, _ = bw.add_claim("Secret sponsor price is Rs 99,999 and phone +91 9000000000 is private", "fact", "VOICE", conf=0.9, private=True)
bw.digest()
pub_digest = open(os.path.join(bw.PUB, "DIGEST.md"), encoding="utf-8").read()
ok("99,999" not in pub_digest and pc2 not in pub_digest, "public DIGEST.md carries no private claim text")
ok("99,999" in bw.digest(write=False, private=True), "the private digest does carry it")

# ---- 13. the 2026-12-25 audit. Every one of these was reproduced against the old module first ----
pub = lambda: open(bw.LEDGERS["public"], encoding="utf-8").read()

bw.LEDGERS = {"public": os.path.join(bw.PUB, "ledger.jsonl"), "private": os.path.join(bw.PRIV, "ledger.jsonl")}
a1, _ = bw.add_claim("The headline partner fee is Rs 5k", "fact", "VOICE")
_, st = bw.add_claim("The headline partner fee is Rs 5k", "fact", "VOICE", tags=["riya-negotiation"], private=True)
ok("ALREADY PUBLIC" in st and "riya-negotiation" not in pub(),
   "re-asserting a public claim with --private does not publish its private tags")
a2, st = bw.add_claim("The headline partner fee is Rs 9L", "fact", "VOICE", private=True)
ok(a2 != a1 and "9L" not in pub(), "a private claim differing only in its NUMBER is a new private claim")
for bad in (lambda: bw.feedback("cdeadbeef", "reject", "Mr Sen paid 9L"), lambda: bw.link(a1, "cdeadbeef", "x")):
    try: bad(); raised = False
    except KeyError: raised = True
    ok(raised and "Mr Sen" not in pub(), "a mistyped claim id is an error, not a line in the public ledger")
bw.link(a1, a2, "Riya came through")
ok("Riya came" not in pub() and a2 not in pub(), "a link that touches a private claim stays private")

e1, _ = bw.add_claim("Do use emoji in captions", "rule", "VOICE")
e2, st = bw.add_claim("Do not use emoji in captions", "rule", "VOICE", supersedes=e1)
S = bw.load()
ok(st == "new" and S["claims"][e1]["superseded_by"] == e2 and e2 in bw.live(S),
   "a correction that only adds NOT replaces the old rule (it was swallowed as a duplicate)")
s1, _ = bw.add_claim("The evening had 12 food stalls", "fact", "VOICE")
s2, st = bw.add_claim("The evening had 45 food stalls", "fact", "VOICE", supersedes=s1)
ok(st == "new" and s1 not in bw.live(bw.load()), "a correction that only changes a number replaces the old one")
_, st = bw.add_claim("The evening had 12 food stalls", "fact", "VOICE")
ok("SUPERSEDED" in st and s1 not in bw.live(bw.load()) and s2 in bw.live(bw.load()), "an old document read again does not bring back the fact it was corrected from")
bw.add_claim("The evening had 12 food stalls", "fact", "VOICE", supersedes=s2)
ok(s1 in bw.live(bw.load()) and s2 not in bw.live(bw.load()), "saying plainly that it replaces the correction does")

r1, _ = bw.add_claim("Headlines may use lens flare for energy", "design", "VOICE", conf=0.5)
bw.feedback(r1, "reject", "no"); bw.feedback(r1, "reject", "still no")
_, st = bw.add_claim("Headlines may use lens flare for energy", "design", "VOICE")
ok("RETIRED" in st and r1 not in bw.live(bw.load()), "typing a twice-rejected claim again does not revive it, and says so")
bw._append("public", dict(op="unretire", ref=r1)); bw.heal(quiet=True)
ok(r1 in bw.live(bw.load()), "unretire survives the next heal (the reject count re-retired it at once)")

with open(bw.LEDGERS["public"], "a", encoding="utf-8") as f:
    f.write('{"op":"reinforce","ts":1.0}\n{"op":"use","ref":"x","ts":"soon"}\n{"op":"claim","id":"c1","te')   # torn, no newline
t1, _ = bw.add_claim("Volunteers bring their own water bottles", "fact", "VOICE")
ok(t1 in bw.live(bw.load()), "a claim appended after a torn line survives, and malformed records stop nothing")
line = [l for l in pub().splitlines() if '"op":"fb"' in l][-1]
rej = lambda: sum(c["reject"] for c in bw.load()["claims"].values())
before_n = rej()
with open(bw.LEDGERS["public"], "a", encoding="utf-8") as f: f.write(line + "\n")
ok(rej() == before_n, "one event that a union merge kept twice counts once")

p1, _ = bw.add_claim("Sunday classes start from the north gate of the park near the lake", "fact", "VOICE", private=True)
bw._append("public", dict(op="claim", id="cpublic01", text="Sunday classes start from the north gate of the park near the lake side", kind="fact", home="VOICE", tags=[], src="", conf=.9))
bw.heal(quiet=True)
ok("cpublic01" in bw.live(bw.load()), "heal never replaces a public claim with a private one other clones cannot see")

page = open(os.path.join(bw.PUB, "CLAIMS.md"), encoding="utf-8").read()
real, bw._now = bw._now, lambda: real_now + 40 * 86400
real_now = real(); bw.heal(quiet=True); bw._now = real
ok(open(os.path.join(bw.PUB, "CLAIMS.md"), encoding="utf-8").read() == page,
   "CLAIMS.md does not change when nothing but the date has (it was a 594-line diff on every brief)")

inbox = os.path.join(bw.PRIV, "inbox")
ids = [bw.add_inbox(f"dump {k}") for k in range(3)]
os.remove(os.path.join(inbox, ids[0] + ".md"))
fourth = bw.add_inbox("dump 3")
ok(fourth not in ids and open(os.path.join(inbox, ids[2] + ".md"), encoding="utf-8").read() == "dump 2",
   "deleting an old inbox dump never makes a new one overwrite another")

print(f"ALL {n} ASSERTIONS PASSED")
