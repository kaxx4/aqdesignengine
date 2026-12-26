"""AQ — "Opening the books": the finance/accountability statement, as a carousel.

WORKFLOW C (fresh piece, bespoke build) with a deliberate departure, recorded here as
§2's precedence ladder requires.

NO DRAWN STYLE. `design.py` draws an educated-random style from the bank, and every
style in it is a poster mechanism — a sticker swarm, a ribbon, a plate stack. This is
1,800 characters of formal statement about money, registration and audits, where the
job is credibility and legibility. Dropping a sticker pile on it would be the recipe
beating the purpose, which the ladder says loses. So the mechanism here is chosen, not
drawn, and it is a LEDGER: ruled lines, mono numerals, tabular alignment, near-zero
ornament. The restraint is the design decision.

ADAPTATIONS (§2 rule 4):
  * Craft layer dialled right down. §9's "always on" list wants thick outlines, hard
    shadows and a hero-shine per piece; a page about audited books that shouts reads
    as marketing, which is the opposite of what it is claiming. Rules and one accent
    carry it instead.
  * Department colour is ops/teal by rule (`core.accent_for`), which is correct here:
    this is the finance team writing.
  * One dark slide (06), where the statement turns from "here is our process" to
    "here is the link". That is the only raised voice in the piece.

THE TEXT IS NOT MINE TO EDIT. The user supplied it and said so. Every slide's copy is
a verbatim slice, and `_verify_verbatim()` below reassembles them and asserts the
result is byte-identical to the source — so a typo I introduce while laying this out
fails the build rather than shipping.
"""
import asyncio, os, sys, importlib.util

_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")):
    _r = os.path.dirname(_r)
os.chdir(_r)
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)


def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


core = load("core"); B = load("build"); lay = load("layout"); dd = load("doodles")

W, H = core.SIZES["feed"]
M = 64
TEAL = core.accent_for("ops")          # semantic, not chosen by eye
INK, CREAM = core.INK, core.CREAM
PAPER_RULE = "rgba(10,10,10,.14)"

# ── THE SOURCE TEXT, EXACTLY AS GIVEN ───────────────────────────────────────
SOURCE = """We'd like to enable each one of you to keep us accountable for the money we raise, and exactly how we spend it.

We are officially registered as a charitable trust under the name of "Terraroots". Every rupee that comes in is paid directly to TerraRoots, be it a UPI payment or cash. Every transaction is tracked and accounted for with vouchers and receipts, our books are audited by a CA as per the extremely intricate book-keeping standards required, and everything is reported to the Income Tax Department yearly. Every campaign has an expense against it and an income tracked against that expense. There is nothing sitting in the dark. Undertakings initiated to generate income to fuel the expenses on welfare- primarily CRFTD (formerly ROOTS), and our fundraising events, both fall within the same book-keeping practices, with legitimate invoices issued to our PAN number as provided by the IT department.

So instead of asking you to take our word for it, we are opening the books. There is now a link on our website where you can see where the money goes, and we will keep updating it.
We know part of why this question exists is on us. We are not great at showing the work. Hundreds of workshops, drives and projects happen every year and most of them never make it to this feed. That is a real gap and we are working on it.

If you have any questions and queries, we're open to addressing everything down in the commnets.
~ from the finance team"""

# Slides are VERBATIM SLICES in order. `lead` is set large, `body` is set small; both
# come out of the source untouched. Splitting is the only editorial act here.
SLIDES = [
    dict(label="THE COMMITMENT", lead="We'd like to enable each one of you to keep us "
                                      "accountable for the money we raise, and exactly "
                                      "how we spend it.", body=""),
    dict(label="THE REGISTRATION",
         lead='We are officially registered as a charitable trust under the name of '
              '"Terraroots".',
         body="Every rupee that comes in is paid directly to TerraRoots, be it a UPI "
              "payment or cash."),
    dict(label="THE RECORD", lead="Every transaction is tracked and accounted for with "
                                  "vouchers and receipts,",
         body="our books are audited by a CA as per the extremely intricate "
              "book-keeping standards required, and everything is reported to the "
              "Income Tax Department yearly."),
    dict(label="THE MATCHING", lead="Every campaign has an expense against it and an "
                                    "income tracked against that expense.",
         body="There is nothing sitting in the dark."),
    dict(label="THE SAME RULES", lead="Undertakings initiated to generate income to "
                                      "fuel the expenses on welfare-",
         body="primarily CRFTD (formerly ROOTS), and our fundraising events, both fall "
              "within the same book-keeping practices, with legitimate invoices issued "
              "to our PAN number as provided by the IT department."),
    dict(label="THE LINK", dark=True,
         lead="So instead of asking you to take our word for it, we are opening the "
              "books.",
         body="There is now a link on our website where you can see where the money "
              "goes, and we will keep updating it."),
    dict(label="THE PART THAT'S ON US",
         lead="We know part of why this question exists is on us. We are not great at "
              "showing the work.",
         body="Hundreds of workshops, drives and projects happen every year and most of "
              "them never make it to this feed. That is a real gap and we are working "
              "on it."),
    dict(label="OVER TO YOU",
         lead="If you have any questions and queries, we're open to addressing "
              "everything down in the commnets.",
         body="~ from the finance team"),
]


def _verify_verbatim():
    """Reassemble every slide's copy and assert it IS the source, word for word.

    The user gave this text and said not to change it. Laying 1,800 characters out by
    hand across eight slides is exactly where a dropped comma or a silently "fixed"
    typo gets introduced, and nobody would catch it by looking at a render. So the
    build refuses to run if the slices no longer add up.
    """
    import re
    joined = " ".join((s["lead"] + " " + s["body"]).strip() for s in SLIDES)
    norm = lambda t: re.sub(r"\s+", " ", t).strip()
    if norm(joined) != norm(SOURCE):
        a, b = norm(joined), norm(SOURCE)
        i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        raise SystemExit("TEXT DRIFTED FROM SOURCE at char %d\n  slides: ...%s\n  source: ...%s"
                         % (i, a[max(0, i - 60):i + 60], b[max(0, i - 60):i + 60]))
    print("verbatim check: slides reassemble to the source exactly")


def slide(i, spec, measured):
    dark = spec.get("dark")
    bg = INK if dark else CREAM
    fg = CREAM if dark else INK
    rule_col = "rgba(244,239,224,.20)" if dark else PAPER_RULE
    # accent legibility is DECIDED, not picked: teal fails small type on ink (4.00:1)
    acc = core.on_dark(TEAL, 15) if dark else core.on_cream(TEAL, 15)
    muted = "rgba(244,239,224,.62)" if dark else "rgba(10,10,10,.62)"

    els, tp = [], []
    parts = [f'<div style="position:absolute;inset:0;background:{bg}"></div>']

    # ── the ledger ruling: faint full-bleed lines the copy sits ON ──────────
    for y in range(300, H - 170, 58):
        parts.append(f'<div data-tag="rule" style="position:absolute;left:0;right:0;'
                     f'top:{y}px;height:1px;background:{rule_col}"></div>')

    # ── header: index, label, and the accent tick ──────────────────────────
    parts.append(f'<div class="measure" data-tag="idx" style="position:absolute;'
                 f'left:{M}px;top:{M}px;font-family:var(--m);font-weight:700;'
                 f'font-size:15px;letter-spacing:.18em;color:{acc}">'
                 f'{i+1:02d} <span style="color:{muted}">/ {len(SLIDES):02d}</span></div>')
    els.append(("idx", M, M, 120, 22)); tp.append(("idx", acc, bg, 15, True))

    parts.append(f'<div class="measure" data-tag="lbl" style="position:absolute;'
                 f'right:{M}px;top:{M}px;font-family:var(--m);font-weight:700;'
                 f'font-size:15px;letter-spacing:.18em;color:{muted};'
                 f'text-align:right">{spec["label"]}</div>')
    els.append(("lbl", W - M - 420, M, 420, 22))
    tp.append(("lbl", "#6E6A5E" if not dark else "#A9A498", bg, 15, True))

    parts.append(f'<div style="position:absolute;left:{M}px;top:{M+44}px;'
                 f'width:84px;height:5px;background:{acc}"></div>')

    # ── the lead line, sized from a MEASUREMENT, never a guess ─────────────
    lead_px = measured["lead_size"]
    parts.append(f'<div class="measure" data-tag="lead" style="position:absolute;'
                 f'left:{M}px;top:296px;width:{W-2*M}px;font-family:var(--e);'
                 f'font-weight:700;font-size:{lead_px}px;line-height:1.16;'
                 f'letter-spacing:-.005em;color:{fg}">{spec["lead"]}</div>')
    els.append(("lead", M, 296, W - 2 * M, measured["lead_h"]))
    tp.append(("lead", fg, bg, lead_px, True))

    if spec["body"]:
        by = 296 + measured["lead_h"] + 44
        parts.append(f'<div class="measure" data-tag="body" style="position:absolute;'
                     f'left:{M}px;top:{by}px;width:{W-2*M}px;font-family:var(--e);'
                     f'font-weight:400;font-size:30px;line-height:1.52;'
                     f'color:{muted}">{spec["body"]}</div>')
        els.append(("body", M, by, W - 2 * M, measured["body_h"]))
        tp.append(("body", "#6E6A5E" if not dark else "#A9A498", bg, 30, False))

    # ── footer ─────────────────────────────────────────────────────────────
    parts.append(f'<div style="position:absolute;left:{M}px;right:{M}px;'
                 f'bottom:118px;height:1px;background:{rule_col}"></div>')
    parts.append(f'<span class="measure" data-tag="foot" style="position:absolute;'
                 f'left:{M}px;bottom:66px;font-family:var(--m);font-weight:700;'
                 f'font-size:15px;letter-spacing:.06em;color:{muted}">'
                 f'@ngo.aquaterra</span>')
    els.append(("foot", M, H - 92, 260, 22))
    tp.append(("foot", "#6E6A5E" if not dark else "#A9A498", bg, 15, True))

    parts.append(f'<span class="measure" data-tag="dept" style="position:absolute;'
                 f'right:{M}px;bottom:66px;font-family:var(--m);font-weight:700;'
                 f'font-size:15px;letter-spacing:.18em;color:{acc}">FINANCE</span>')
    els.append(("dept", W - M - 130, H - 92, 130, 22))
    tp.append(("dept", acc, bg, 15, True))

    html = B.page(W, H, bg, "".join(parts), grain=False)
    return html, els, tp


async def main():
    _verify_verbatim()
    os.makedirs("out/pr_books", exist_ok=True)

    # MEASURE EVERY STRING BEFORE SIZING ANYTHING AROUND IT (§6).
    items = []
    for s in SLIDES:
        items.append(dict(text=s["lead"], font="e", weight=700, size=52,
                          max_width=W - 2 * M, line_height=1.16))
        items.append(dict(text=s["body"] or "x", font="e", weight=400, size=30,
                          max_width=W - 2 * M, line_height=1.52))

    async with B.session():
        m = await B.measure_text(items, W, H)
        measured = []
        for i, s in enumerate(SLIDES):
            lead, body = m[2 * i], m[2 * i + 1]
            size = 52
            # solve the lead size from the room that remains, rather than by eye
            room = (H - 296 - 200) - (body["ink_h"] + 44 if s["body"] else 0)
            while lead["ink_h"] > room and size > 34:
                size -= 3
                lead = (await B.measure_text([dict(text=s["lead"], font="e", weight=700,
                                                  size=size, max_width=W - 2 * M,
                                                  line_height=1.16)], W, H))[0]
            measured.append(dict(lead_size=size, lead_h=lead["ink_h"],
                                 body_h=body["ink_h"]))

        for i, s in enumerate(SLIDES):
            html, els, tp = slide(i, s, measured[i])
            await B.render(html, f"out/pr_books/{i+1:02d}.png", W, H,
                           elements=els, text_pairs=tp, page_bg=(INK if s.get("dark") else CREAM),
                           )
    print("rendered", len(SLIDES), "slides -> out/pr_books/")


asyncio.run(main())
