"""AQ happy-new-year poster for the Starry Night 3.0 stalls (feed 1080x1350), Workflow C, kept simple on purpose.
Mechanism: one giant three-line NF headline fitted to the full measure, one lemon starburst carrying the year, one serif
accent phrase ("thank you", the single Instrument Serif use) and a short lowercase line of thanks. Cream ground, ink type,
accents as punctuation only. Adaptation: the starburst is the year sticker; doodles are engine doodles placed in measured free zones."""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
from boot import load
core = load("core"); B = load("build"); dd = load("doodles"); lay = load("layout"); shapes = load("shapes")

W, H = core.SIZES["feed"]; M = 64
A = core.ACCENTS; INK = core.INK
PINK, LEMON, SKY, MINT = A[0], A[2], A[4], A[1]
elements = []


def doodle(kind, x, y, size, fill, rot=0, z=7, tag=None):
    elements.append((tag or kind, x, y, size, size))
    return (f'<div data-tag="{tag or kind}" style="position:absolute;top:{y}px;left:{x}px;width:{size}px;height:{size}px;z-index:{z};'
            f'filter:drop-shadow(0 4px 0 {INK})">{dd.stamp(kind, fill, rot=rot)}</div>')


async def build(slug="stalls", line=None):
    elements.clear()
    line = line or "to every stall that showed up at starry night 3.0. here's to a new year with you."
    # solve the headline size so HAPPY fills the measure exactly
    probe = await B.measure_text([{"text": "HAPPY", "font": "d", "size": 400, "weight": 900, "line_height": .8, "letter_spacing": "-.03em"}])
    fs = int(400 * (W - 2 * M) / probe[0]["glyph_w"])
    INKH = round(fs * .888)
    LH = INKH + 22   # a real gap between lines: the old .8 pitch fused NEW into HAPPY and YEAR into NEW
    lines = ["HAPPY", "NEW", "YEAR"]
    m = await B.measure_text([{"text": t, "font": "d", "size": fs, "weight": 900, "line_height": .8, "letter_spacing": "-.03em"} for t in lines])
    top = 150
    out = []
    for i, (t, mm) in enumerate(zip(lines, m)):
        y = top + i * LH
        lx = M - 8 + (15 if t == "YEAR" else 0)   # the Y's diagonal overshoots its box: optical alignment with H and N
        out.append(f'<div data-tag="h{i}" style="position:absolute;left:{lx}px;top:{y}px;font-family:var(--d);font-weight:900;font-size:{fs}px;'
                   f'line-height:.8;letter-spacing:-.03em;color:{INK};white-space:nowrap;z-index:6">{t}</div>')
        elements.append((f"h{i}", lx, y, round(mm["glyph_w"] * .94), INKH))
    head_bottom = top + 2 * LH + INKH

    # year sticker, beside NEW in the free right-hand column
    new_w = round(m[1]["glyph_w"])
    SZ = 250
    sx = W - M - SZ + 8
    sy = top + LH + (INKH - SZ) // 2
    fit = shapes.fit_font(150, 100, "starburst", SZ) if hasattr(shapes, "fit_font") else 20
    path = shapes.starburst(points=12, R=48, r=40)
    inner = shapes.label("2027", size=19, y=56, fill=INK)
    sticker = (f'<div data-tag="year" style="position:absolute;left:{sx}px;top:{sy}px;width:{SZ}px;height:{SZ}px;z-index:9">'
               + shapes.sticker(path, LEMON, size=SZ, shadow=True, rot=8, inner=inner) + '</div>')
    elements.append(("year", sx, sy, SZ, SZ))

    # thanks block
    ty = head_bottom + 40
    thanks = (f'<div data-tag="thanks" style="position:absolute;left:{M}px;top:{ty}px;font-family:var(--s);font-style:italic;font-size:110px;'
              f'line-height:1;color:{core.on_cream(PINK, 110)};z-index:6">thank you</div>')
    elements.append(("thanks", M, ty, 470, 110))
    body_y = ty + 128
    body = (f'<div data-tag="body" style="position:absolute;left:{M}px;top:{body_y}px;width:{W - 2 * M - 40}px;font-family:var(--e);font-size:36px;'
            f'line-height:1.25;text-wrap:balance;color:{INK};z-index:6">{line}</div>')
    elements.append(("body", M, body_y, W - 2 * M - 40, 90))
    footer = (f'<span data-tag="footer" style="position:absolute;bottom:52px;left:{M}px;font-family:var(--m);font-weight:700;font-size:15px;'
              f'letter-spacing:.08em;color:{core.INK3 if hasattr(core, "INK3") else INK};z-index:20">@ngo.aquaterra</span>')
    elements.append(("footer", M, H - 72, 220, 22))
    kick = B.kicker_tr("starry night 3.0")
    elements.append(("kicker", W - M - 200, 62, 200, 18))
    lb = B.logo_box()
    elements.append(("logo",) + tuple(lb))

    dood = "".join([doodle("sparkle", 860, 690, 130, SKY, 0), doodle("star", 800, 820, 90, MINT, 12),
                    doodle("heart", 900, ty + 20, 100, PINK, -10)])
    inner_html = "".join([f'<div style="position:absolute;inset:0;background:var(--bg)"></div>', B.logo(), kick, "".join(out), sticker, thanks, body, dood, footer])
    html = B.page(W, H, "var(--bg)", inner_html, grain=False)
    os.makedirs("out/aq_new_year", exist_ok=True)
    await B.render(html, f"out/aq_new_year/new_year_{slug}.png", W, H, elements=elements, page_bg="var(--bg)", expect_hero=True,
                   text_pairs=[("head", INK, "var(--bg)", fs, True), ("thanks", core.on_cream(PINK, 110), "var(--bg)", 110, False), ("body", INK, "var(--bg)", 36, False)])
    print("fs", fs, "LH", LH, "head_bottom", head_bottom, "thanks_y", ty, "body_y", body_y)


STALLS = {
    "artily": "<b style='font-weight:700'>artily</b>, for the stall and for all the matchas and drinks you served at starry night 3.0. here's to a new year with you.",
    "trevor": "<b style='font-weight:700'>trevor</b>, for the stall and for the chocolate, strawberries, dim sums and sushi at starry night 3.0. here's to a new year with you.",
}


async def main():
    async with B.session():
        await build()                                  # the all-stalls version
        for slug, line in STALLS.items():
            await build(slug, line)

asyncio.run(main())
