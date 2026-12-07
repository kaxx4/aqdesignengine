"""AQ — "Opening the books": the finance statement as a SINGLE-SLIDE LETTER.

WORKFLOW C, with the mechanism chosen rather than drawn (§2's precedence ladder,
rule 3). Every style in the bank is a poster mechanism — a sticker swarm, a ribbon, a
plate stack — and this is 1,800 characters of formal statement about registration,
audits and money. A letter is the form the content already has: it opens with an
address to the reader, states its case in paragraphs, and signs off. The source text
literally ends "~ from the finance team".

ADAPTATIONS ON THE RECORD (§2 rule 4):
  * The craft layer is dialled almost off. §9 wants thick ink outlines, hard offset
    shadows and one hero-shine per piece. A page claiming audited books, shouting,
    reads as marketing — which is the opposite of the claim. A letterhead rule, one
    teal accent and a signature carry it.
  * Department colour is ops/teal BY RULE (`core.accent_for("ops")`) — the finance
    team is writing, so the hue is not a preference.
  * Instrument Serif is used for the signature line only. §9 allows <=1 accent use;
    a signature is the one place in a letter where a different hand is the point.

THE TEXT IS NOT MINE TO EDIT. The user supplied it and said so. The body is the source
string sliced into its own paragraphs and nothing else; `_verify_verbatim()` rebuilds
them and refuses to run if the result is not character-for-character the source. Two
things in it are the author's and are reproduced as given, NOT silently corrected:
"commnets", and the two spellings "Terraroots" / "TerraRoots".

THE SIZE IS SOLVED, NOT GUESSED (§6). 1,800 characters either fit a 1080x1350 page or
they do not, and the honest way to find out is to ask the font. `_fit()` walks the
body size down until the measured block fits the room actually left after the
letterhead and signature.
"""
import asyncio, os, sys, importlib.util, re

_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")):
    _r = os.path.dirname(_r)
os.chdir(_r)
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)


def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


core = load("core"); B = load("build"); lay = load("layout")

W, H = core.SIZES["feed"]
M = 78
TEAL = core.accent_for("ops")
INK, CREAM = core.INK, core.CREAM
# BODY INK, not a mid-grey. The first version set the body at #5E5A50 / weight 400 —
# 5.98:1, which passes AA and still reads thin and washed at 23px across 1,800
# characters. #2A2823 is 12.81:1, more than double, and Eina's real 600 replaces a
# 400 the eye was reading as faint.
BODY_INK = "#2A2823"                 # 12.81:1 on cream
MUTED = "#3A372F"                    # 10.34:1 — labels, still quieter than the body

# EINA HAS EXACTLY TWO WEIGHTS: 400 and 600 (core.FONTS). The lede asked for 700, so
# the browser was SYNTHESIZING a faux bold rather than loading a real face — asking a
# font for a weight it does not have is the same mistake as guessing a text dimension.
# Everything here now requests a weight that exists.
W_BODY, W_LEDE = 600, 600

SOURCE = """We'd like to enable each one of you to keep us accountable for the money we raise, and exactly how we spend it.

We are officially registered as a charitable trust under the name of "Terraroots". Every rupee that comes in is paid directly to TerraRoots, be it a UPI payment or cash. Every transaction is tracked and accounted for with vouchers and receipts, our books are audited by a CA as per the extremely intricate book-keeping standards required, and everything is reported to the Income Tax Department yearly. Every campaign has an expense against it and an income tracked against that expense. There is nothing sitting in the dark. Undertakings initiated to generate income to fuel the expenses on welfare- primarily CRFTD (formerly ROOTS), and our fundraising events, both fall within the same book-keeping practices, with legitimate invoices issued to our PAN number as provided by the IT department.

So instead of asking you to take our word for it, we are opening the books. There is now a link on our website where you can see where the money goes, and we will keep updating it.
We know part of why this question exists is on us. We are not great at showing the work. Hundreds of workshops, drives and projects happen every year and most of them never make it to this feed. That is a real gap and we are working on it.

If you have any questions and queries, we're open to addressing everything down in the commnets.
~ from the finance team"""

# The source's own paragraphs, in order. The LEDE is its opening line, set larger
# because a letter opens by addressing the reader; the SIGN-OFF is its last line,
# which the author already wrote as a signature. Nothing is added or reworded.
_paras = SOURCE.split("\n\n")
LEDE = _paras[0]
BODY = _paras[1:]
SIGN = BODY[-1].split("\n")[-1]                 # "~ from the finance team"
BODY[-1] = BODY[-1].rsplit("\n", 1)[0]          # the paragraph above it


def _verify_verbatim():
    rebuilt = "\n\n".join([LEDE] + BODY) + "\n" + SIGN
    norm = lambda t: re.sub(r"\s+", " ", t).strip()
    if norm(rebuilt) != norm(SOURCE):
        a, b = norm(rebuilt), norm(SOURCE)
        i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]),
                 min(len(a), len(b)))
        raise SystemExit(f"TEXT DRIFTED at char {i}\n  mine:   ...{a[max(0,i-70):i+70]}\n"
                         f"  source: ...{b[max(0,i-70):i+70]}")
    print("verbatim check: the letter reassembles to the source exactly")


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(lede_px, body_px, lede_h, body_hs, gap=26, top=252):
    LH_B = 1.60
    GAP = gap
    parts = [f'<div style="position:absolute;inset:0;background:{CREAM}"></div>']
    els, tp = [], []

    # ── letterhead ─────────────────────────────────────────────────────────
    parts.append(f'<img src="{core.LOGO}" style="position:absolute;left:{M}px;'
                 f'top:{M}px;height:34px;z-index:20">')
    els.append(("logo", M, M, 210, 34))
    parts.append(f'<div class="measure" data-tag="from" style="position:absolute;'
                 f'right:{M}px;top:{M+4}px;text-align:right;font-family:var(--m);'
                 f'font-weight:700;font-size:15px;letter-spacing:.2em;color:{TEAL}">'
                 f'FINANCE TEAM</div>')
    els.append(("from", W - M - 260, M + 4, 260, 22))
    tp.append(("from", core.on_cream(TEAL, 15), CREAM, 15, True))

    parts.append(f'<div style="position:absolute;left:{M}px;right:{M}px;top:{M+62}px;'
                 f'height:2px;background:{INK}"></div>')
    parts.append(f'<div style="position:absolute;left:{M}px;top:{M+62}px;width:112px;'
                 f'height:6px;background:{TEAL}"></div>')

    parts.append(f'<div class="measure" data-tag="subj" style="position:absolute;'
                 f'left:{M}px;top:{M+88}px;font-family:var(--m);font-weight:700;'
                 f'font-size:14px;letter-spacing:.2em;color:{MUTED}">'
                 f'ON WHERE THE MONEY GOES</div>')
    els.append(("subj", M, M + 88, 460, 20))
    tp.append(("subj", MUTED, CREAM, 14, True))

    # ── the lede ───────────────────────────────────────────────────────────
    parts.append(f'<div class="measure" data-tag="lede" style="position:absolute;'
                 f'left:{M}px;top:{top}px;width:{W-2*M}px;font-family:var(--e);'
                 f'font-weight:{W_LEDE};font-size:{lede_px}px;line-height:1.30;'
                 f'letter-spacing:-.004em;color:{INK}">{esc(LEDE)}</div>')
    els.append(("lede", M, top, W - 2 * M, lede_h))
    tp.append(("lede", INK, CREAM, lede_px, True))

    # ── the body paragraphs ────────────────────────────────────────────────
    y = top + lede_h + 34
    for i, (para, ph) in enumerate(zip(BODY, body_hs)):
        html_para = esc(para).replace("\n", "<br>")
        parts.append(f'<div class="measure" data-tag="p{i}" style="position:absolute;'
                     f'left:{M}px;top:{y}px;width:{W-2*M}px;font-family:var(--e);'
                     f'font-weight:{W_BODY};font-size:{body_px}px;'
                     f'line-height:{LH_B};color:{BODY_INK}">{html_para}</div>')
        els.append((f"p{i}", M, y, W - 2 * M, ph))
        tp.append((f"p{i}", BODY_INK, CREAM, body_px, True))
        y += ph + GAP

    # ── signature ──────────────────────────────────────────────────────────
    sig_y = H - M - 74
    parts.append(f'<div style="position:absolute;left:{M}px;top:{sig_y-26}px;'
                 f'width:64px;height:2px;background:{TEAL}"></div>')
    parts.append(f'<div class="measure" data-tag="sign" style="position:absolute;'
                 f'left:{M}px;top:{sig_y}px;font-family:var(--s);font-style:italic;'
                 f'font-size:34px;color:{INK}">{esc(SIGN)}</div>')
    els.append(("sign", M, sig_y, 460, 44))
    tp.append(("sign", INK, CREAM, 34, False))

    parts.append(f'<span class="measure" data-tag="handle" style="position:absolute;'
                 f'right:{M}px;top:{sig_y+14}px;font-family:var(--m);font-weight:700;'
                 f'font-size:15px;color:{MUTED}">@ngo.aquaterra</span>')
    els.append(("handle", W - M - 230, sig_y + 14, 230, 22))
    tp.append(("handle", MUTED, CREAM, 15, True))

    return B.page(W, H, CREAM, "".join(parts), grain=False), els, tp, y


async def main():
    _verify_verbatim()
    os.makedirs("out/pr_books", exist_ok=True)

    async with B.session():
        # SOLVE the size. Walk down until the whole letter clears the signature line.
        floor_y = H - M - 128
        chosen = None
        for body_px in range(27, 17, -1):
            lede_px = body_px + 9
            items = [dict(text=LEDE, font="e", weight=W_LEDE, size=lede_px,
                          max_width=W - 2 * M, line_height=1.30)]
            # MEASURE WHAT IS ACTUALLY RENDERED, breaks included. Flattening the
            # source's internal newline to a space measured ONE LINE SHORT, so that
            # paragraph drew 35px taller than declared and everything below it was
            # positioned into its last line. reconcile caught it as BBOX
            # UNDER-REPORTS. measure_text injects its `text` raw, so the same <br>
            # the render uses can simply be measured too.
            items += [dict(text=esc(p).replace("\n", "<br>"), font="e", weight=W_BODY,
                           size=body_px, max_width=W - 2 * M, line_height=1.60)
                      for p in BODY]
            m = await B.measure_text(items, W, H)
            lede_h, body_hs = m[0]["ink_h"], [x["ink_h"] for x in m[1:]]
            html, els, tp, end_y = build(lede_px, body_px, lede_h, body_hs)
            if end_y <= floor_y:
                # FILL, don't float. Taking the first size that FITS left ~300px dead
                # above the signature and ~230px under the letterhead, so the letter
                # sat in the middle of the page looking unfinished. Spend the slack on
                # the paragraph gaps — a letter breathes between paragraphs, not at
                # its foot.
                slack = floor_y - end_y
                gap = 26 + max(0, slack // max(1, len(BODY) + 1))
                html, els, tp, end_y = build(lede_px, body_px, lede_h, body_hs, gap=gap)
                chosen = (body_px, lede_px, html, els, tp, end_y, gap)
                break
        if not chosen:
            raise SystemExit("the letter does not fit at any size down to 18px — "
                             "it needs a taller canvas or fewer words, and I am not "
                             "allowed to cut words")
        body_px, lede_px, html, els, tp, end_y, gap = chosen
        print(f"solved: body {body_px}px, lede {lede_px}px, para gap {gap}px, "
              f"text ends at y={end_y} (floor {floor_y})")
        await B.render(html, "out/pr_books/letter.png", W, H,
                       elements=els, text_pairs=tp, page_bg=CREAM)
    print("wrote out/pr_books/letter.png")


asyncio.run(main())
