"""brainweb — the brain's self-healing, self-improving context web.

WHY THIS EXISTS. The brain (brain/*.md) is prose: good for reading, silent about what is
TRUE, what is USED, and what keeps going WRONG. Context fed in one session was re-derived
in the next. This module is the nervous system underneath the prose:

    INBOX   raw dumps, verbatim, immutable            brain/_private/inbox/   (gitignored)
    CLAIMS  atomic facts/rules/prefs, each with a     ledger.jsonl            (append-only)
            home doc, tags, source, confidence
    LEDGER  every use, approval, rejection and        ledger.jsonl            (append-only)
            gate hit — the learning signal
    WEB     claims + docs + [[wikilinks]] + tags,     derived, never hand-edited
            queried by query(), rendered to brain/web/CLAIMS.md (Obsidian graph view)

LEARNS (every use leaves a trace, and traces change behaviour):
    * query()/brief() log which claims were pulled      -> weight rises with use
    * fb approve/reject                                  -> weight moves; net-rejected claims
                                                            are retired (reversible)
    * build.render() logs every gate rule that fires     -> a rule firing again and again means
                                                            the upstream DEFAULT is wrong; heal()
                                                            opens a gap claim to encode it (§8)
    * reinforcement: re-asserting a known claim bumps it instead of duplicating it

HEALS (runs automatically after every write and at brief(); `heal --check` is a dry run):
    * derived files (CLAIMS.md, DIGEST.md) are rebuilt from the ledger — delete them, they return
    * corrupt ledger lines are quarantined to ledger.jsonl.bad, never fatal
    * near-duplicate claims merge into the earlier one (Jaccard >= .8), counts carried over
    * a claim whose home doc vanished is re-homed by token match, else parked in GAPS
    * supersede cycles are cut; a claim superseded by a retired claim is revived
    * unused claims decay (half-life 180d, floor .3) instead of being deleted
    * broken [[wikilinks]] in brain docs: case-only or unique >=.9 fuzzy matches are reported;
      `heal --apply-docs` rewrites them (never automatic — it edits tracked prose)

VISIBILITY. The repo is PUBLIC. Raw inbox dumps and anything claimed with --private live in
brain/_private/ (gitignored). Everything else is in brain/web/ and travels with the repo,
union-merged so two people's sessions never conflict (append-only JSONL).

Never raises into a caller: log_use()/log_gate() swallow every error, because telemetry must
not be able to break a render.

CLI:  python engine/brainweb.py {brief|query|inbox|claim|reinforce|fb|link|retire|unretire|
                                 filed|heal|digest|stats} ...
"""
import argparse, difflib, hashlib, json, math, os, re, sys, time
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAIN = os.environ.get("AQ_BRAIN_DIR") or os.path.join(ROOT, "brain")
PUB = os.path.join(BRAIN, "web")
PRIV = os.path.join(BRAIN, "_private")
LEDGERS = {"public": os.path.join(PUB, "ledger.jsonl"),
           "private": os.path.join(PRIV, "ledger.jsonl")}
KINDS = ("fact", "rule", "pref", "voice", "design", "gap", "decision", "person", "event", "source")
GENERATED = ("CLAIMS.md", "DIGEST.md", "HEAL_LOG.md")
HALF_LIFE_D = 180.0
DUP_JACCARD = 0.8
RULE_PRESSURE_N = 5          # same gate rule firing this often in 30d => the default is wrong
STOP = set("the and for are but not you with that this from have has was were will would can "
           "its into than then them they their there what when which who how why our out all any "
           "one two use used using per via too very just also more most some such only own same "
           "should could may might been being does did done each other about over under again".split())


# ---------------------------------------------------------------- low-level io
def _now():
    return time.time()


def _iso(t=None):
    return time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(t or _now()))


def _append(vis, rec):
    p = LEDGERS[vis]
    os.makedirs(os.path.dirname(p), exist_ok=True)
    rec.setdefault("ts", _now())
    line = (json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    with open(p, "a+b", buffering=0) as f:
        if f.seek(0, 2):
            f.seek(-1, 2)
            if f.read(1) != b"\n":          # torn last line (crash mid-append): do not glue onto it
                line = b"\n" + line
        f.write(line)


_NEEDS = dict(claim=("id", "text"), reinforce=("ref",), fb=("ref", "verdict"), use=("ref",), link=("a", "b"),
              retire=("ref",), unretire=("ref",), supersede=("old",), filed=("ref",), rehome=("ref", "home"),
              gate=("rules",), inbox=("id",))


def _valid(r):
    return (isinstance(r, dict) and isinstance(r.get("ts"), (int, float))
            and all(k in r for k in _NEEDS.get(r.get("op"), ("op",))))


def _read(vis):
    """Tolerant read: returns (records, bad_lines). A corrupt line never stops the web."""
    p = LEDGERS[vis]
    good, bad, seen = [], [], set()
    if not os.path.isfile(p):
        return good, bad
    with open(p, encoding="utf-8", errors="replace") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln in seen:         # merge=union keeps a line both sides carry: same event, count once
                continue
            seen.add(ln)
            try:
                r = json.loads(ln)
                if _valid(r):
                    r["_vis"] = vis
                    good.append(r)
                else:
                    bad.append(ln)
            except ValueError:
                bad.append(ln)
    return good, bad


def tokens(text):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9'\-]{2,}", text.lower()) if w not in STOP]


def _jac(a, b):
    a, b = set(tokens(a)), set(tokens(b))
    return len(a & b) / len(a | b) if a | b else 0.0


_FACT = re.compile(r"\d[\d.,]*|\b(?:no|not|never|nor|without|cannot|\w+n't)\b")


def _facts(text):
    """What tokens() throws away but which changes the meaning: numbers, negation, non-Latin words."""
    t = text.lower().replace("\u2019", "'")
    return sorted([x.rstrip(".,") for x in _FACT.findall(t)]
                  + [w for w in t.split() if any(ord(c) > 127 and c.isalpha() for c in w)])


def same_claim(a, b):
    return _facts(a) == _facts(b) and _jac(a, b) >= DUP_JACCARD


def _key(text):
    """The words that decide identity. Compare THIS across claims, not cid(): ids already in the
    ledger were hashed without _facts, and an id lookup alone would miss every one of them."""
    return tokens(text), _facts(text)


def cid(text):
    return "c" + hashlib.sha1(" ".join(tokens(text) + _facts(text)).encode("utf-8")).hexdigest()[:8]


# ---------------------------------------------------------------- replay -> state
def load():
    """Replay both ledgers into one state. Order = timestamp, so merged ledgers are stable."""
    recs, bad = [], 0
    for vis in LEDGERS:
        g, b = _read(vis)
        recs += g
        bad += len(b)
    recs.sort(key=lambda r: r.get("ts", 0))
    S = dict(claims={}, links=set(), gate=defaultdict(list), inbox={}, uses=0, bad=bad)
    for r in recs:
        op = r["op"]
        if op == "claim":
            c = S["claims"].get(r["id"])
            if c:                                   # re-assertion == reinforcement
                c["reinforce"] += 1
                c["last"] = r["ts"]
                c["tags"] = sorted(set(c["tags"]) | set(r.get("tags", [])))
                if r.get("conf", 0) > c["conf"]:
                    c["conf"] = r["conf"]
            else:
                S["claims"][r["id"]] = dict(
                    id=r["id"], text=r["text"], kind=r.get("kind", "fact"), home=r.get("home", ""),
                    tags=sorted(set(r.get("tags", []))), src=r.get("src", ""), conf=r.get("conf", 0.7),
                    vis=r["_vis"], born=r["ts"], last=r["ts"], reinforce=0, approve=0, reject=0,
                    uses=0, retired=None, superseded_by=None, filed=False, why_reject=[])
        elif op == "reinforce" and r["ref"] in S["claims"]:
            S["claims"][r["ref"]]["reinforce"] += r.get("n", 1)
            S["claims"][r["ref"]]["last"] = r["ts"]
        elif op == "fb" and r["ref"] in S["claims"]:
            c = S["claims"][r["ref"]]
            c["approve" if r["verdict"] == "approve" else "reject"] += 1
            c["last"] = r["ts"]
            if r["verdict"] == "reject" and r.get("why"):
                c["why_reject"].append(r["why"])
        elif op == "use":
            S["uses"] += 1
            c = S["claims"].get(r.get("ref"))
            if c:
                c["uses"] += 1
                c["last"] = max(c["last"], r["ts"])
        elif op == "link":
            S["links"].add((r["a"], r["b"], r.get("why", "")))
        elif op == "retire" and r["ref"] in S["claims"]:
            S["claims"][r["ref"]]["retired"] = r.get("why", "retired")
        elif op == "unretire" and r["ref"] in S["claims"]:
            S["claims"][r["ref"]].update(retired=None, reject=0)   # a pardon, or heal() re-retires it at once
        elif op == "supersede" and r["old"] in S["claims"]:
            x, hop = r.get("new"), set()             # latest supersede wins, so a cycle can never form
            while x in S["claims"] and x not in hop:
                hop.add(x)
                if S["claims"][x]["superseded_by"] == r["old"]:
                    S["claims"][x]["superseded_by"] = None
                    break
                x = S["claims"][x]["superseded_by"]
            S["claims"][r["old"]]["superseded_by"] = r.get("new")
        elif op == "filed" and r["ref"] in S["claims"]:
            S["claims"][r["ref"]]["filed"] = True
        elif op == "rehome" and r["ref"] in S["claims"]:
            S["claims"][r["ref"]]["home"] = r["home"]
        elif op == "gate":
            for rule in r.get("rules", []):
                S["gate"][rule].append(r["ts"])
        elif op == "inbox":
            S["inbox"][r["id"]] = r
    return S


def weight(c, now=None):
    now = now or _now()
    age_d = max(0.0, (now - c["last"]) / 86400.0)
    decay = max(0.3, 0.5 ** (age_d / HALF_LIFE_D))
    boost = 1 + 0.5 * math.log1p(c["reinforce"] + c["approve"] + 0.3 * c["uses"])
    return max(0.0, c["conf"] * boost * decay - 0.7 * c["reject"])


def live(S):
    return {i: c for i, c in S["claims"].items() if not c["retired"] and not c["superseded_by"]}


# ---------------------------------------------------------------- docs & wikilinks
_WL = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
_FENCE = re.compile(r"```.*?```", re.S)


def doc_files():
    out = []
    for d, ds, fs in os.walk(BRAIN):
        ds[:] = [x for x in ds if x not in ("_private", "__pycache__")]
        out += [os.path.join(d, f) for f in fs if f.endswith(".md") and f not in GENERATED]
    return sorted(out)


def doc_stems():
    return {os.path.splitext(os.path.basename(p))[0]: p for p in doc_files()}


def broken_links(stems=None):
    """[(file, line, target, suggestion|None, kind)] — 'case' is safe, 'fuzzy' is a unique >=.9 match."""
    stems = stems or doc_stems()
    low = {k.lower(): k for k in stems}
    generated = {os.path.splitext(f)[0] for f in GENERATED}      # [[CLAIMS]], [[DIGEST]]: real notes, in brain/web/
    out = []
    for p in doc_files():
        try:
            raw = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        masked = _FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), raw)
        for n, ln in enumerate(masked.split("\n"), 1):
            for m in _WL.finditer(ln):
                t = m.group(1).strip()
                if t in stems or t in generated:
                    continue
                if t.lower() in low:
                    out.append((p, n, t, low[t.lower()], "case"))
                    continue
                near = difflib.get_close_matches(t, list(stems), n=2, cutoff=0.9)
                out.append((p, n, t, near[0] if len(near) == 1 else None,
                            "fuzzy" if len(near) == 1 else "none"))
    return out


def passages():
    """Paragraph-level index of the prose brain: (path, line, text)."""
    out = []
    for p in doc_files():
        try:
            lines = open(p, encoding="utf-8", errors="replace").read().split("\n")
        except OSError:
            continue
        buf, start = [], 1
        for i, ln in enumerate(lines + [""], 1):
            if ln.strip():
                if not buf:
                    start = i
                buf.append(ln)
            elif buf:
                t = " ".join(buf)
                if len(t) > 40:
                    out.append((p, start, t))
                buf = []
    return out


# ---------------------------------------------------------------- retrieval
def query(text, n=8, log=True, S=None):
    """Claims + prose passages ranked by BM25-lite x claim weight, plus 1-hop neighbours
    (explicit links, shared home doc + tag). Pulling a claim counts as a use — retrieval is a signal."""
    S = S or load()
    qt = tokens(text)
    if not qt:
        return dict(claims=[], passages=[], neighbours=[])
    cl = live(S)
    pas = passages()
    docs = [(("c", i), tokens(c["text"] + " " + " ".join(c["tags"]) + " " + c["home"])) for i, c in cl.items()]
    docs += [(("p", k), tokens(p[2])) for k, p in enumerate(pas)]
    N = max(1, len(docs))
    df = Counter(t for _, tk in docs for t in set(tk))
    avg = sum(len(tk) for _, tk in docs) / N or 1

    def bm(tk):
        tf = Counter(tk)
        s = 0.0
        for t in set(qt):
            if t in tf:
                idf = math.log(1 + (N - df[t] + 0.5) / (df[t] + 0.5))
                s += idf * tf[t] * 2.2 / (tf[t] + 1.2 * (0.25 + 0.75 * len(tk) / avg))
        return s

    cs, ps = [], []
    for (k, i), tk in docs:
        s = bm(tk)
        if s <= 0:
            continue
        if k == "c":
            cs.append((s * (0.5 + weight(cl[i])), i))
        else:
            ps.append((s, i))
    cs.sort(reverse=True)
    ps.sort(reverse=True)
    hit = [cl[i] for _, i in cs[:n]]
    ids = {c["id"] for c in hit}
    nb = {}
    for a, b, why in S["links"]:
        for x, y in ((a, b), (b, a)):
            if x in ids and y in cl and y not in ids:
                nb[y] = cl[y]
    for c in hit:
        for o in cl.values():
            if o["id"] not in ids and o["id"] not in nb and c["home"] and o["home"] == c["home"] \
                    and set(o["tags"]) & set(c["tags"]):
                nb[o["id"]] = o
    if log:
        for c in hit:
            _append(c["vis"], dict(op="use", ref=c["id"], ctx="query"))
    return dict(claims=hit, passages=[pas[i] for _, i in ps[:max(3, n // 2)]],
                neighbours=list(nb.values())[:5])


# ---------------------------------------------------------------- writes
def add_inbox(text, source="", title="", ext="md"):
    d = os.path.join(PRIV, "inbox")
    os.makedirs(d, exist_ok=True)
    day = time.strftime("%Y-%m-%d")
    slug = re.sub(r"[^a-z0-9]+", "-", (title or source or "dump").lower()).strip("-")[:40] or "dump"
    n = max([int(m.group(1)) for m in (re.match(day + r"_(\d+)_", f) for f in os.listdir(d)) if m] or [0]) + 1
    while True:
        iid = f"{day}_{n:03d}_{slug}"
        try:
            with open(os.path.join(d, iid + "." + ext), "x", encoding="utf-8", newline="\n") as f:
                f.write(text)
            break
        except FileExistsError:
            n += 1
    _append("private", dict(op="inbox", id=iid, source=source, title=title, chars=len(text)))
    return iid


def add_claim(text, kind="fact", home="", tags=(), src="", conf=0.7, private=False, supersedes=None):
    """Returns (id, status). status: new | reinforced | reinforced-similar."""
    text = " ".join(text.split())
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}")
    if not text:
        raise ValueError("empty claim")
    S = load()
    cl = S["claims"]
    if supersedes and supersedes not in cl:
        raise ValueError(f"--supersedes {supersedes}: no such claim")
    i = cid(text)
    # exact wording first, dead claims included: a twice-rejected claim must not come back to life
    # just because someone typed it again
    dup = (cl.get(i) or next((o for o in cl.values() if _key(o["text"]) == _key(text)), None)
           or next((o for o in live(S).values()
                    if o["id"] != supersedes and same_claim(text, o["text"])), None))
    if dup:
        if _key(dup["text"]) == _key(text) and not (private and dup["vis"] == "public"):
            _append(dup["vis"], dict(op="claim", id=dup["id"], text=text, kind=kind, home=home, tags=list(tags), src=src, conf=conf))
            st = "reinforced"
        else:                                  # never write a --private text/tags/src into the public ledger
            _append(dup["vis"], dict(op="reinforce", ref=dup["id"]))
            st = "ALREADY PUBLIC" if private and dup["vis"] == "public" else "reinforced-similar"
        if dup["superseded_by"] and supersedes:         # "A is true again, and replaces B"
            _append(dup["vis"], dict(op="supersede", old=dup["id"], new=None))
        elif dup["superseded_by"]:                      # an old document read again must not undo the newer fact
            st += f" (still SUPERSEDED by {dup['superseded_by']}; add `--supersedes {dup['superseded_by']}` if this is true again)"
        if dup["retired"]:
            st += f" (still RETIRED: {dup['retired']}; `unretire {dup['id']}` brings it back)"
        i = dup["id"]
    else:
        _append("private" if private else "public",
                dict(op="claim", id=i, text=text, kind=kind, home=home, tags=list(tags), src=src, conf=conf))
        st = "new"
    if supersedes and supersedes != i:
        _append(cl[supersedes]["vis"], dict(op="supersede", old=supersedes, new=i))
    _auto()
    return i, st


def _vis_of(*refs):
    """Ledger for a record about these claims. Unknown ref -> KeyError (a typo used to put the `why` in the
    PUBLIC ledger); any private ref makes the whole record private."""
    cl = load()["claims"]
    for r in refs:
        if r not in cl:
            raise KeyError(f"no such claim: {r}")
    return "private" if any(cl[r]["vis"] == "private" for r in refs) else "public"


def feedback(ref, verdict, why=""):
    _append(_vis_of(ref), dict(op="fb", ref=ref, verdict=verdict, why=why))
    _auto()


def link(a, b, why=""):
    _append(_vis_of(a, b), dict(op="link", a=a, b=b, why=why))
    _auto()


def log_use(ref, ctx=""):
    """Telemetry hook. NEVER raises."""
    try:
        _append(_vis_of(ref), dict(op="use", ref=ref, ctx=ctx))
    except Exception:
        pass


def log_gate(rules, ctx=""):
    """Called by build.render with the names of every gate check that fired. NEVER raises."""
    try:
        rules = sorted(set(str(r) for r in rules))
        if rules:
            _append("public", dict(op="gate", rules=rules, ctx=ctx))
    except Exception:
        pass


# ---------------------------------------------------------------- healing
AUTO_HEAL = True      # a bulk ingest sets this False and calls heal() once at the end


def _auto():
    if AUTO_HEAL:
        heal(quiet=True)


def heal(check=False, apply_docs=False, quiet=False):
    """Repair what can be repaired mechanically. Returns a list of what it did / would do."""
    did = []
    S = load()
    cl = S["claims"]
    stems = doc_stems()

    def act(vis, rec, msg):
        did.append(msg)
        if not check:
            _append(vis, rec)

    # 1. corrupt ledger lines -> quarantine (once)
    for vis in LEDGERS:
        _, bad = _read(vis)
        if bad:
            bp = LEDGERS[vis] + ".bad"
            known = set(open(bp, encoding="utf-8").read().split("\n")) if os.path.isfile(bp) else set()
            fresh = [b for b in bad if b not in known]
            if fresh:
                did.append(f"quarantined {len(fresh)} corrupt ledger line(s) [{vis}]")
                if not check:
                    with open(bp, "a", encoding="utf-8") as f:
                        f.write("\n".join(fresh) + "\n")

    # 2. near-duplicates merge into the earlier claim
    ids = sorted(live(S), key=lambda i: cl[i]["born"])
    gone = set()
    for k, a in enumerate(ids):
        if a in gone:
            continue
        for b in ids[k + 1:]:
            if b in gone or a in gone or cl[a]["src"] == cl[b]["src"] == "auto" \
                    or not same_claim(cl[a]["text"], cl[b]["text"]):
                continue
            # a public claim must never be replaced by a private one: other clones cannot see it
            keep, drop = (b, a) if (cl[a]["vis"], cl[b]["vis"]) == ("private", "public") else (a, b)
            gone.add(drop)
            act(cl[drop]["vis"], dict(op="supersede", old=drop, new=keep), f"merged duplicate {drop} into {keep}")
            if not check:
                _append(cl[keep]["vis"], dict(op="reinforce", ref=keep, n=1 + cl[drop]["reinforce"]))

    # 3. home doc vanished -> re-home by token match, else park in GAPS
    for i, c in live(S).items():
        if i in gone or not c["home"] or c["home"] in stems:
            continue
        qt = set(tokens(c["text"] + " " + " ".join(c["tags"])))
        best, bs = "GAPS", 0.0
        for st in stems:
            s = len(qt & set(tokens(st.replace("_", " ")))) / (len(qt) or 1)
            if s > bs:
                best, bs = st, s
        act(c["vis"], dict(op="rehome", ref=i, home=best), f"re-homed {i}: '{c['home']}' gone -> {best}")

    # 4. supersede chains: cut cycles; revive a claim whose replacement was retired
    for i, c in cl.items():
        seen, cur = {i}, c["superseded_by"]
        while cur:
            if cur in seen:
                act(c["vis"], dict(op="supersede", old=i, new=None), f"cut supersede cycle at {i}")
                break
            seen.add(cur)
            cur = cl.get(cur, {}).get("superseded_by")
        n = cl.get(c["superseded_by"] or "")
        if n and n["retired"] and not c["retired"]:
            act(c["vis"], dict(op="supersede", old=i, new=None), f"revived {i}: its replacement was retired")

    # 5. net-rejected claims are retired (kept in the ledger; reversible with `unretire`)
    for i, c in live(S).items():
        if i not in gone and c["reject"] >= 2 and c["reject"] > c["approve"] + c["reinforce"]:
            act(c["vis"], dict(op="retire", ref=i, why="net-rejected: " + "; ".join(c["why_reject"][-2:])),
                f"retired {i} (rejected {c['reject']}x): {c['text'][:60]}")

    # 6. rule pressure: a gate rule firing again and again = the upstream default is wrong
    cut = _now() - 30 * 86400
    for rule, ts in S["gate"].items():
        n = sum(1 for t in ts if t >= cut)
        if n >= RULE_PRESSURE_N:
            text = (f"Gate rule '{rule}' keeps firing ({RULE_PRESSURE_N}+ times in 30 days): the default "
                    f"that produces it is wrong. Encode the fix upstream per CLAUDE.md section 8.")
            i = cid(text)
            if not any(c["src"] == "auto" and rule in c["tags"] for c in cl.values()):
                act("public", dict(op="claim", id=i, text=text, kind="gap", home="GAPS",
                                   tags=["rule-pressure", rule], src="auto", conf=0.9),
                    f"opened gap for noisy gate rule '{rule}' ({n} hits/30d)")

    # 7. broken wikilinks in prose
    bl = broken_links(stems)
    fixable = [b for b in bl if b[3]]
    if fixable:
        did.append(f"{len(fixable)} broken [[wikilink]](s) have a safe fix"
                   + (" (applied)" if apply_docs and not check else " (run `heal --apply-docs`)"))
    unfixable = [b for b in bl if not b[3]]
    if unfixable:
        did.append(f"{len(unfixable)} broken [[wikilink]](s) with no safe fix (see `digest`)")
    if apply_docs and not check and fixable:
        by = defaultdict(set)
        for p, n, t, s, k in fixable:
            by[p].add((t, s))
        log = []
        for p, fixes in by.items():
            try:
                with open(p, encoding="utf-8", newline="") as f:      # strict + newline="": never rewrite bytes we did not mean to
                    parts = re.split(r"(```.*?```)", f.read(), flags=re.S)
            except UnicodeDecodeError:
                did.append(f"skipped {os.path.relpath(p, ROOT)}: not valid UTF-8")
                continue
            for t, s in fixes:
                for k in range(0, len(parts), 2):                     # odd parts are code fences
                    parts[k] = re.sub(r"\[\[\s*" + re.escape(t) + r"\s*(?=[\]\|#])", "[[" + s, parts[k])
                log.append(f"- {_iso()} {os.path.relpath(p, ROOT)}: [[{t}]] -> [[{s}]]")
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write("".join(parts))
        os.makedirs(PUB, exist_ok=True)
        open(os.path.join(PUB, "HEAL_LOG.md"), "a", encoding="utf-8").write("\n".join(log) + "\n")

    # 8. derived files are always rebuilt from the ledger
    if not check:
        render_md()
    if did and not quiet:
        print("heal:" + ("  (dry run)" if check else ""))
        for d in did:
            print("  -", d)
    elif not quiet:
        print("heal: nothing to repair")
    return did


# ---------------------------------------------------------------- derived views
def render_md():
    """brain/web/CLAIMS.md — public claims grouped by home doc, each home a [[link]] so Obsidian's
    graph view draws the web. Pure function of the ledger: safe to delete."""
    S = load()
    cl = [c for c in live(S).values() if c["vis"] == "public"]
    by = defaultdict(list)
    for c in cl:
        by[c["home"] or "(unhomed)"].append(c)
    out = ["# CLAIMS — the atomic layer of the brain\n",
           "> Generated by `engine/brainweb.py` from `ledger.jsonl`. Do not edit; add with "
           "`python engine/brainweb.py claim`. Deleting this file is safe — it is rebuilt on the next write.\n",
           f"{len(cl)} live public claims. Private claims are in `brain/_private/` (gitignored).\n"]
    for h in sorted(by):
        out.append(f"\n## [[{h}]]\n" if h != "(unhomed)" else "\n## (unhomed)\n")
        for c in sorted(by[h], key=lambda c: (c["born"], c["id"])):
            tg = " ".join("#" + t.replace(" ", "-") for t in c["tags"])
            mark = "" if c["filed"] else " *(not yet folded into the doc)*"
            out.append(f"- `{c['id']}` **{c['kind']}** · {c['text']} {tg}{mark}")
    os.makedirs(PUB, exist_ok=True)
    open(os.path.join(PUB, "CLAIMS.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


def digest(write=True, private=False):
    """What the web wants done next. The PUBLIC digest (tracked, brain/web/DIGEST.md) lists only
    public claims: it once printed a private price and a phone number into a committed file,
    because it iterated every live claim. `private=True` writes the local-only twin."""
    S = load()
    want = "private" if private else "public"
    cl = {i: c for i, c in live(S).items() if c["vis"] == want}
    L = ["# DIGEST — what the web wants done next\n", f"_generated {_iso()}_\n"]
    ready = sorted((c for c in cl.values() if not c["filed"] and c["kind"] != "gap" and weight(c) >= 0.8),
                   key=lambda c: -weight(c))
    L.append(f"\n## Fold into prose ({len(ready)})\nHigh-weight claims not yet written into their home doc. "
             "Write them in, then `filed <id>`.\n")
    L += [f"- `{c['id']}` → [[{c['home'] or '?'}]]: {c['text'][:140]}" for c in ready[:25]]
    gaps = [c for c in cl.values() if c["kind"] == "gap"]
    L.append(f"\n## Open gaps ({len(gaps)})\n")
    L += [f"- `{c['id']}` {c['text'][:160]}" for c in gaps]
    cut = _now() - 30 * 86400
    L.append("\n## Gate rules firing (30d)\n")
    hot = sorted(((sum(1 for t in ts if t >= cut), r) for r, ts in S["gate"].items()), reverse=True)
    L += [f"- {n}x `{r}`" for n, r in hot[:10] if n] or ["- none"]
    stale = [c for c in cl.values() if (_now() - c["last"]) > 365 * 86400]
    L.append(f"\n## Stale >1y ({len(stale)}) — confirm or retire\n")
    L += [f"- `{c['id']}` {c['text'][:100]}" for c in stale[:10]]
    bl = [b for b in broken_links() if not b[3]]
    L.append(f"\n## Broken [[wikilinks]] with no safe fix ({len(bl)})\n")
    L += [f"- {os.path.relpath(p, ROOT)}:{n} `[[{t}]]`" for p, n, t, _, _ in bl[:15]]
    txt = "\n".join(L) + "\n"
    if write:
        d = PRIV if private else PUB
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "DIGEST.md"), "w", encoding="utf-8", newline="\n").write(txt)
    return txt


def brief():
    """The session-start read. Short on purpose: counts, what was just rejected, what is pending."""
    heal(quiet=True)
    S = load()
    cl = live(S)
    print(f"brainweb: {len(cl)} live claims ({sum(1 for c in cl.values() if c['vis']=='private')} private) · "
          f"{len(S['inbox'])} inbox dumps · {S['uses']} recorded uses · {len(S['links'])} explicit links")
    rej = [c for c in S["claims"].values() if c["why_reject"]]
    for c in sorted(rej, key=lambda c: -c["last"])[:3]:
        print(f"  REJECTED before: {c['text'][:90]}  -- {c['why_reject'][-1]}")
    unfiled = [c for c in cl.values() if not c["filed"] and c["kind"] != "gap" and weight(c) >= 0.8]
    if unfiled:
        print(f"  {len(unfiled)} strong claim(s) not yet folded into prose -> `brainweb.py digest`")
    for c in [c for c in cl.values() if c["kind"] == "gap"][:5]:
        print(f"  GAP {c['id']}: {c['text'][:110]}")
    if not cl:
        print("  (empty — feed it context: `brainweb.py inbox -` then `claim ...`)")


def stats():
    S = load()
    cl = live(S)
    print(json.dumps(dict(
        live=len(cl), retired=sum(1 for c in S["claims"].values() if c["retired"]),
        by_kind=dict(Counter(c["kind"] for c in cl.values())),
        by_home=dict(Counter(c["home"] or "-" for c in cl.values())),
        gate_rules=len(S["gate"]), uses=S["uses"], bad_lines=S["bad"]), indent=1))


# ---------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("brief")
    q = sp.add_parser("query"); q.add_argument("text", nargs="+"); q.add_argument("-n", type=int, default=8)
    i = sp.add_parser("inbox"); i.add_argument("file", help="path, or - for stdin")
    i.add_argument("--source", default=""); i.add_argument("--title", default="")
    c = sp.add_parser("claim"); c.add_argument("text")
    c.add_argument("--kind", default="fact", choices=KINDS); c.add_argument("--home", default="")
    c.add_argument("--tags", default=""); c.add_argument("--src", default="")
    c.add_argument("--conf", type=float, default=0.7); c.add_argument("--private", action="store_true")
    c.add_argument("--supersedes")
    for name in ("reinforce", "filed", "unretire"):
        sp.add_parser(name).add_argument("ref")
    f = sp.add_parser("fb"); f.add_argument("ref"); f.add_argument("verdict", choices=("approve", "reject"))
    f.add_argument("why", nargs="*")
    l = sp.add_parser("link"); l.add_argument("a"); l.add_argument("b"); l.add_argument("why", nargs="*")
    r = sp.add_parser("retire"); r.add_argument("ref"); r.add_argument("why", nargs="*")
    h = sp.add_parser("heal"); h.add_argument("--check", action="store_true")
    h.add_argument("--apply-docs", action="store_true")
    dg = sp.add_parser("digest"); dg.add_argument("--private", action="store_true")
    sp.add_parser("stats")
    for f in (sys.stdin, sys.stdout, sys.stderr):
        try: f.reconfigure(encoding="utf-8")
        except Exception: pass
    a = ap.parse_args(argv)
    try: _run(a)
    except (KeyError, ValueError, OSError) as e: ap.error(str(e.args[0]) if isinstance(e, KeyError) else str(e))


def _run(a):
    if a.cmd == "brief": brief()
    elif a.cmd == "query":
        res = query(" ".join(a.text), a.n)
        for c in res["claims"]:
            print(f"[{c['id']}] {c['kind']:8} w{weight(c):.2f} ({c['home'] or '-'}) {c['text']}")
        for p, n, t in res["passages"]:
            print(f"  doc {os.path.relpath(p, ROOT)}:{n}  {t[:150]}")
        for c in res["neighbours"]:
            print(f"  ~ related [{c['id']}] {c['text'][:110]}")
        if not (res["claims"] or res["passages"]): print("nothing found — a gap worth recording")
    elif a.cmd == "inbox":
        txt = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8", errors="replace").read()
        print(add_inbox(txt, a.source, a.title))
    elif a.cmd == "claim":
        i_, st = add_claim(a.text, a.kind, a.home, [t for t in a.tags.split(",") if t], a.src,
                           a.conf, a.private, a.supersedes)
        print(f"{i_} {st}")
    elif a.cmd == "reinforce": _append(_vis_of(a.ref), dict(op="reinforce", ref=a.ref)); _auto()
    elif a.cmd == "filed": _append(_vis_of(a.ref), dict(op="filed", ref=a.ref)); _auto()
    elif a.cmd == "unretire": _append(_vis_of(a.ref), dict(op="unretire", ref=a.ref)); _auto()
    elif a.cmd == "fb": feedback(a.ref, a.verdict, " ".join(a.why))
    elif a.cmd == "link": link(a.a, a.b, " ".join(a.why))
    elif a.cmd == "retire":
        _append(_vis_of(a.ref), dict(op="retire", ref=a.ref, why=" ".join(a.why) or "retired")); _auto()
    elif a.cmd == "heal": heal(check=a.check, apply_docs=a.apply_docs)
    elif a.cmd == "digest":
        digest(private=True)                    # local-only twin, always refreshed
        print(digest(private=a.private))
    elif a.cmd == "stats": stats()


if __name__ == "__main__":
    main()
