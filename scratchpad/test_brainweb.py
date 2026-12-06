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
open(os.path.join(bw.BRAIN, "GAPS.md"), "w").write("# GAPS\n\nSee [[voice]] and [[nothing_like_it_xyz]] for more.\n")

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

print(f"ALL {n} ASSERTIONS PASSED")
