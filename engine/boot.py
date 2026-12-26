"""AQ ENGINE — boot: the two things every other module needs before it can do anything.

    load(name)          one engine module, loaded once per process
    launch(pw, **kw)    one chromium, whatever revision this machine happens to have

WHY load() IS CACHED. Every module used to carry its own copy of a spec_from_file_location
loader, and none of them registered what they loaded. So `engine.py`'s build, `dispatch.py`'s
build and a script's build were three separate modules with three separate `_SESSION`s, and
`async with B.session()` in a script did not reach a generate() call inside it. Three of those
copies (metrics, whitespace, archetypes) had also been broken by a search-and-replace, so the
modules had raised NameError on import for months without anything noticing.

WHY launch() EXISTS. Playwright pins one browser revision per release. A machine whose browser
was installed by a different release (a cloud container, CI cache, an upgraded pip package)
fails every render with "Executable doesn't exist", although a perfectly good chromium is
sitting next to the path it looked at. launch() finds that one instead of giving up.
"""
import glob, importlib.util, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load(name):
    """engine/<name>.py as a module. The same object every time within one process."""
    key = "aq_engine." + name
    if key in sys.modules:
        return sys.modules[key]
    path = os.path.join(HERE, name + ".py")
    if not os.path.exists(path):
        raise ImportError(f"no engine module '{name}' (looked for {path})")
    spec = importlib.util.spec_from_file_location(key, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[key] = mod
    try:
        spec.loader.exec_module(mod)
    except BaseException:
        del sys.modules[key]
        raise
    return mod


def find_chromium():
    """Path of any usable chromium on this machine, newest Playwright build first, or None."""
    roots = [os.environ.get("PLAYWRIGHT_BROWSERS_PATH"),
             os.path.expanduser("~/.cache/ms-playwright"),
             os.path.expanduser("~/Library/Caches/ms-playwright"),
             os.path.join(os.environ.get("LOCALAPPDATA", ""), "ms-playwright")]
    pats = ["chromium_headless_shell-*/*/chrome-headless-shell",
            "chromium_headless_shell-*/*/chrome-headless-shell.exe",
            "chromium_headless_shell-*/*/headless_shell",
            "chromium-*/*/chrome", "chromium-*/*/chrome.exe",
            "chromium-*/*/*.app/Contents/MacOS/*"]
    rev = lambda p: int(re.search(r"chromium(?:_headless_shell)?-(\d+)", p).group(1))
    for root in roots:
        if root and os.path.isdir(root):
            hits = [p for pat in pats for p in glob.glob(os.path.join(root, pat)) if os.path.isfile(p)]
            if hits:
                return max(hits, key=lambda p: (rev(p), "headless_shell" in p))
    for exe in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "msedge"):
        if shutil.which(exe):
            return shutil.which(exe)
    return None


async def launch(pw, **kw):
    """`pw.chromium.launch()` that survives a browser-revision mismatch.

    AQ_CHROMIUM (or the older CHR) forces a specific binary. Otherwise Playwright's own
    pinned build is used, and only when that is not installed does find_chromium() decide."""
    forced = os.environ.get("AQ_CHROMIUM") or os.environ.get("CHR")
    if forced:
        return await pw.chromium.launch(executable_path=forced, **kw)
    try:
        return await pw.chromium.launch(**kw)
    except Exception as e:
        if "Executable doesn't exist" not in str(e):
            raise
        exe = find_chromium()
        if not exe:
            raise RuntimeError("no chromium found. Run `python -m playwright install chromium`, "
                               "or set AQ_CHROMIUM to a chrome/chromium binary.") from e
        return await pw.chromium.launch(executable_path=exe, **kw)
