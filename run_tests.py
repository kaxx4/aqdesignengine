#!/usr/bin/env python3
"""Run every engine self-test in parallel and say, in one table, what passed.

    python run_tests.py              all of scratchpad/test_*.py
    python run_tests.py layout shik  only suites whose name contains one of these words
    python run_tests.py -j 2         at most two at a time (default: one per CPU, up to 4)

Exits 1 if a suite fails OR if running the tests changed a tracked file: a suite that writes to
the brain's ledger or the style bank as a side effect has broken something even when it passes.
"""
import argparse, concurrent.futures as cf, glob, hashlib, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = 600


def run(path):
    t = time.time()
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
    try:
        p = subprocess.run([sys.executable, path], cwd=ROOT, env=env, timeout=TIMEOUT,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        rc, out = p.returncode, p.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired as e:
        rc, out = -1, (e.stdout or b"").decode("utf-8", "replace") + f"\nTIMED OUT after {TIMEOUT}s"
    return os.path.basename(path)[5:-3], rc, out, time.time() - t


def tree_state():
    """{tracked file: content hash} of everything that differs from HEAD."""
    try:
        names = subprocess.run(["git", "diff", "--name-only", "-z", "HEAD"], cwd=ROOT,
                               capture_output=True).stdout.decode().split("\0")
    except OSError:
        return {}
    out = {}
    for n in filter(None, names):
        p = os.path.join(ROOT, n)
        out[n] = hashlib.sha1(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else None
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("only", nargs="*", help="run suites whose name contains any of these")
    ap.add_argument("-j", type=int, default=min(4, os.cpu_count() or 1), help="how many at once")
    a = ap.parse_args()
    suites = [p for p in sorted(glob.glob(os.path.join(ROOT, "scratchpad", "test_*.py")))
              if not a.only or any(w in os.path.basename(p) for w in a.only)]
    if not suites:
        sys.exit(f"no suite matches {a.only}")
    before, t0, failed, total = tree_state(), time.time(), [], 0
    with cf.ThreadPoolExecutor(a.j) as ex:
        for name, rc, out, secs in ex.map(run, suites):
            last = next((l.strip() for l in reversed(out.splitlines()) if l.strip()), "")
            n = re.search(r"(\d+)(?:/\d+)? (?:assertions )?passed", last, re.I)
            total += int(n.group(1)) if n and rc == 0 else 0
            print(f"{'ok  ' if rc == 0 else 'FAIL'} {name:22} {secs:5.1f}s  {last[:90]}", flush=True)
            if rc:
                failed.append((name, out))
    for name, out in failed:
        print(f"\n──── {name} " + "─" * 50 + "\n" + "\n".join(out.splitlines()[-25:]))
    after = tree_state()
    dirty = sorted(n for n in before.keys() | after.keys() if before.get(n) != after.get(n))
    if dirty:
        print("\nFAIL: the tests changed tracked files: " + ", ".join(dirty))
    print(f"\n{len(suites)-len(failed)}/{len(suites)} suites, {total} assertions, {time.time()-t0:.0f}s")
    sys.exit(bool(failed or dirty))


if __name__ == "__main__":
    main()
