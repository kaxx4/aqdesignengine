"""Self-tests for engine/runqueue.py — the recreation run's resume mechanism.

This is the command CLAUDE.md tells EVERY session to run on entry, so a defect here
is invisible and total: it does not error, it just quietly hands out the wrong work.

THE BUG (session 10f). `record()` wrote status "in_progress" whenever a score missed
the accept line, so "attempted, did not converge" and "a session is working on this
right now" became the same value. `nxt()` resumes in-progress work before starting
anything new, and returns the FIRST such entry — so with 36 of them, every new window
got the same stuck poster and the 26 never-touched references were unreachable through
the documented entry point. The run sat at 3 done of 74 while 36 had been worked.

Run:  PYTHONIOENCODING=utf-8 python scratchpad/test_runqueue.py
"""
import importlib.util, io, json, os, sys, tempfile

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE = os.path.join(os.getcwd(), "engine")

_s = importlib.util.spec_from_file_location("runqueue", os.path.join(ENGINE, "runqueue.py"))
rq = importlib.util.module_from_spec(_s); _s.loader.exec_module(rq)

N = 0


def ok(cond, msg):
    global N
    assert cond, "FAILED: " + msg
    N += 1
    print(f"  ok {N}: {msg}")


import contextlib


def run(fn, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*a)
    return buf.getvalue()


# ── the derivation, on the exact data shape that caused the jam ─────────────
ok(rq._status({"status": "in_progress", "score": 0.34}) == "attempted",
   "a recorded score above the line is ATTEMPTED, not in-progress")
ok(rq._status({"status": "in_progress", "score": None}) == "in_progress",
   "claimed with no score yet really is in-progress — a genuine interruption")
ok(rq._status({"status": "pending", "score": None}) == "pending",
   "pending is untouched")
ok(rq._status({"status": "done", "score": 0.11}) == "done",
   "done is untouched")

# ── next() must advance ─────────────────────────────────────────────────────
_tmp = tempfile.mkdtemp(prefix="aq_q_")
_real = rq.QPATH
rq.QPATH = os.path.join(_tmp, "q.json")
try:
    # the historical state: many finished-but-unconverged attempts, plus untouched work
    rq._save({"accept_score": 0.16, "items": {
        "aaaaaaaaaaaaaa": {"file": "a.jpg", "status": "in_progress", "score": 0.34,
                           "iters": 3, "note": "did not converge"},
        "bbbbbbbbbbbbbb": {"file": "b.jpg", "status": "in_progress", "score": 0.25,
                           "iters": 2, "note": "closer"},
        "cccccccccccccc": {"file": "c.jpg", "status": "pending", "score": None,
                           "iters": 0, "note": ""},
    }})
    out = run(rq.nxt)
    ok("NEXT cccccccccccccc" in out,
       "next() reaches the NEVER-TOUCHED poster instead of re-opening an old attempt")
    ok("RESUME" not in out,
       "...and does not call a finished attempt an interruption")

    # having claimed it, next() must now resume it — that IS a real interruption
    out = run(rq.nxt)
    ok("RESUME cccccccccccccc" in out,
       "a poster claimed by next() and not yet recorded IS resumed")

    # record it above the line: it becomes `attempted`, not a permanent claim
    run(rq.record, "cccccccccccccc", "0.40", "2", "tried")
    q = rq._load()
    ok(q["items"]["cccccccccccccc"]["status"] == "attempted",
       "record() above the accept line writes `attempted`, not `in_progress`")

    # nothing pending left: fall back to the attempt CLOSEST to converging
    out = run(rq.nxt)
    ok("RETRY bbbbbbbbbbbbbb" in out,
       "with nothing new left, next() returns the closest unconverged attempt (0.25)")
    ok("0.25" in out and "accept 0.16" in out,
       "...and shows how far it has to go, so the choice is legible")

    # and a converging score really does finish
    run(rq.record, "bbbbbbbbbbbbbb", "0.12", "4", "converged")
    ok(rq._load()["items"]["bbbbbbbbbbbbbb"]["status"] == "done",
       "record() at or under the accept line marks it done")

    # status() must not report finished attempts as live work
    st = run(rq.status)
    ok("IN-PROGRESS 0" in st,
       "status() reports no live work when every attempt has been recorded")
    ok("attempted, above the line: 2" in st,
       "...and counts the attempts separately, with the closest named")
finally:
    rq.QPATH = _real
    import shutil
    shutil.rmtree(_tmp, ignore_errors=True)

# ── the docstring must name a file that exists ──────────────────────────────
# Every command in it read `engine/queue.py` — a file that does not exist and must
# not, because a module named queue.py in engine/ shadows the stdlib and broke every
# bespoke script once already (CLAUDE.md §10). Copy-pasting from the docs failed.
doc = rq.__doc__ or ""
# Check the COMMAND lines, not the whole docstring — the note explaining this fix
# quotes the bad path on purpose, and a substring test over the lot fails on its own
# explanation. (Same shape as the pass-banner check that counted its own matcher.)
cmds = [l.strip() for l in doc.split("\n") if l.strip().startswith("python ")]
ok(cmds, "the docstring lists runnable commands at all")
ok(all("engine/runqueue.py" in c for c in cmds),
   f"every command names the real file, not engine/queue.py ({len(cmds)} commands)")
ok(os.path.exists(os.path.join(ENGINE, "runqueue.py"))
   and not os.path.exists(os.path.join(ENGINE, "queue.py")),
   "and on disk it really is runqueue.py, with no stdlib-shadowing queue.py beside it")

# ── A PENDING POSTER BEATS A PENDING MOCKUP (session 10f, day two) ──────────
# Taking pending in key order was fine until the last unstarted POSTER was consumed.
# After that all 22 remaining pending entries were mockups or sheets — which the
# protocol says to crop and usually PARK — while 23 attempted posters sat with real
# scores, the closest 0.009 from accepting. `next` would have handed every session an
# unscorable mockup and left the convergeable work unreachable: the same jam as the
# status conflation above, with a different cause.
ok(rq._kind("25143d758ea743") == "poster" and rq._kind("114f2b19c46119") == "mockup",
   "the queue can read a reference's KIND from the style bank")
ok(rq._kind("definitely-not-a-slug") is None,
   "...and an unknown slug degrades to None rather than raising")

_tmp2 = tempfile.mkdtemp(prefix="aq_q2_")
_real2 = rq.QPATH
rq.QPATH = os.path.join(_tmp2, "q.json")
try:
    # the mockup sorts FIRST by key, so key order alone would pick it
    rq._save({"accept_score": 0.16, "items": {
        "114f2b19c46119": {"file": "a.jpg", "status": "pending", "score": None,
                           "iters": 0, "note": ""},
        "25143d758ea743": {"file": "b.jpg", "status": "pending", "score": None,
                           "iters": 0, "note": ""},
    }})
    out = run(rq.nxt)
    ok("NEXT 25143d758ea743" in out,
       "next() picks the pending POSTER over a pending mockup that sorts before it")

    rq._save({"accept_score": 0.16, "items": {
        "114f2b19c46119": {"file": "a.jpg", "status": "pending", "score": None,
                           "iters": 0, "note": ""},
    }})
    out = run(rq.nxt)
    ok("NEXT 114f2b19c46119" in out,
       "a mockup-only queue still hands the mockup out — nothing is skipped")
    ok("compare.crop" in out and "MOCKUPS" in out,
       "...with the crop-first instruction attached, so step 0 is not a surprise")

    # a bank that cannot be read must not stop the run
    _saved_bank, rq._BANK = rq._BANK, {}
    out = run(rq.nxt)
    ok("RESUME 114f2b19c46119" in out or "NEXT" in out,
       "with no bank data at all, next() still returns work")
    rq._BANK = _saved_bank
finally:
    rq.QPATH = _real2
    shutil.rmtree(_tmp2, ignore_errors=True)

# ── CONCURRENT WRITERS AND CRASHES (2026-12-25) ─────────────────────────────
# Twelve sessions recording twelve different posters at once kept FOUR of the results: each one
# loaded the file, changed its own row and wrote the whole thing back over the others. And a
# process killed half way through that write left a truncated file every later command died on.
import json as _json, subprocess as _sp
_tmp3 = tempfile.mkdtemp(prefix="aq_q3_")
_q = os.path.join(_tmp3, "q.json")
_real3 = rq.QPATH
try:
    rq.QPATH = _q
    rq._save({"accept_score": 0.16, "items": {
        f"s{i}": {"file": f"{i}.jpg", "status": "pending", "score": None, "iters": 0, "note": ""}
        for i in range(12)}})
    _code = ("import sys; sys.path.insert(0, 'engine'); import runqueue as r; r.QPATH = sys.argv[1]; "
             "sys.exit(r.main(['record', sys.argv[2], '0.2', '3', 'an', 'unquoted', 'note']))")
    _ps = [_sp.Popen([sys.executable, "-c", _code, _q, f"s{i}"], stdout=_sp.DEVNULL) for i in range(12)]
    _rcs = [p.wait() for p in _ps]
    _items = rq._load()["items"]
    ok(_rcs == [0] * 12 and all(v["score"] == 0.2 for v in _items.values()),
       "12 processes recording at once keep all 12 results")
    ok(_items["s0"]["note"] == "an unquoted note",
       "an unquoted note is kept whole (its second word used to be stored as the render path)")

    _before = open(_q, encoding="utf-8").read()
    try:
        rq._save({"items": {"s0": {"score": float("nan")}}})
    except ValueError:
        pass
    ok(open(_q, encoding="utf-8").read() == _before,
       "a save that fails half way leaves the old queue intact")
    ok(rq.main(["record", "s0", "nan", "5"]) == 2 and rq.main(["record"]) == 2,
       "a non-finite score or missing arguments is a usage error, not corrupt JSON or a traceback")
finally:
    rq.QPATH = _real3
    shutil.rmtree(_tmp3, ignore_errors=True)

print(f"\nALL {N} ASSERTIONS PASSED")
