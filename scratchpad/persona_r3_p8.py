"""
persona_r3_p8 - LINKEDIN landscape (1200x628) credibility image for CSR partners: "what we have done since 2021".

STYLE: 67b12a3cd48f43 (style bank, `design.py --canvas linkedin --dept ops --n 3`, draw 2 of 3; the other draws were a
cursive-script wordmark and a pattern-bubble signpost, both too playful for a CSR audience).
Mechanism kept: a gridded accent block over the top ~48%, joined to a paper lower half by a wavy seam, one pill straddling
the seam, ink-on-paper only below it. Reference is 1.333:1, we are 1.911:1 -> re-solved by hand (design.py gives no
numbers for this canvas): hero numeral LEFT + headline RIGHT inside the block, three proof columns below.

PRECEDENCE-LADDER ADAPTATIONS (CLAUDE.md section 2):
  * block colour = core.accent_for('ops') teal #0E7C86 (reference's is its own brand colour).
  * recipe "giant pill CTA" -> a small ink pill "2021 - 2026" on the seam: this audience has no CTA to tap, and the
    pill is the mechanism's seam-straddler. Recipe "two sticker badges at its shoulders" DROPPED (brief: credible, not
    cute; VOICE.md corporate/CSR ceiling 1). "wavy or torn" seam kept but shallow (a 7px wave), not torn paper.
  * recipe "wordmark bottom-left + social icons" -> footer handle line only (no real icon asset).
  * recipe colour count is a target: teal + ink + cream + white; no extra accents.
  * LinkedIn is the one sentence-case channel (VOICE.md section 5): labels are sentence case; the hero + block headline
    stay NeutralFace uppercase (display type).
Only sourced numbers (welfare_projects_rows.csv, 558 rows, 2021-2026): 558 projects, 291 workshops, 126 return visits
to one partner (Pather Sathi), 3,756 volunteer TURNOUTS (qualifier travels with the number).
"""
import asyncio, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENGINE_DIR = os.path.join(os.getcwd(), "engine")
sys.path.insert(0, ENGINE_DIR)
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(ENGINE_DIR, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); lay = load("layout"); tex = load("tex")

VERSION = os.environ.get("P8_VER", "v1")
W, H = core.SIZES["linkedin"]; M = 64                      # 1200 x 628
TEAL = core.accent_for("ops"); INK = core.INK; CREAM = core.CREAM; PAPER = core.PAPER
GRIDC = "#0B6B74"                                          # a deeper teal for the ruled grid (solid, not an alpha wash)
SEAM = 314                                                 # mean y of the wavy seam
elements = []

def at(label, x, y, w, h, inner, z=6, extra="", declare=True):
    if declare:
        elements.append((label, x, y, w, h))
    return (f'<div data-tag="{label}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'z-index:{z};{extra}">{inner}</div>')

def txt(t, size, color, font="d", weight=900, lh=.9, ls=0, align="left", extra=""):
    tr = "none" if font in ("s", "m", "e") else "uppercase"
    return (f'<div style="font-family:var(--{font});font-weight:{weight};font-size:{size:.1f}px;line-height:{lh};'
            f'letter-spacing:{ls}em;color:{color};text-align:{align};text-transform:{tr};white-space:nowrap;{extra}">{t}</div>')

async def main():
    async with B.session():
        probes = [("558", "d", 100, 900, "uppercase"), ("WELFARE PROJECTS", "d", 100, 900, "uppercase"),
                  ("LOGGED SINCE 2021", "d", 100, 900, "uppercase"), ("3,756", "d", 100, 900, "uppercase"),
                  ("2021 - 2026", "d", 100, 900, "uppercase")]
        m = await B.measure_text([{"text": t, "font": f, "size": s, "weight": w, "transform": tr} for t, f, s, w, tr in probes], W, H)
        w100 = {p[0]: r["text_w"] for p, r in zip(probes, m)}
        gh100 = {p[0]: r["glyph_h"] for p, r in zip(probes, m)}
        def fit(t, target): return 100.0 * target / w100[t]

        # ---------------- the accent block (wavy seam, ink outline, hard shadow) ----------------
        a = 7
        seam = (f"M0 0 H{W} V{SEAM} C{W*0.83:.0f} {SEAM-a} {W*0.67:.0f} {SEAM+a} {W*0.5:.0f} {SEAM} "
                f"C{W*0.33:.0f} {SEAM-a} {W*0.17:.0f} {SEAM+a} 0 {SEAM} Z")
        BH = SEAM + 22
        block_svg = (f'<svg width="{W}" height="{BH}" viewBox="0 0 {W} {BH}" style="position:absolute;left:0;top:0;overflow:visible">'
                     f'<path d="{seam}" fill="{INK}" transform="translate(0,7)"/>'
                     f'<path d="{seam}" fill="{TEAL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg>'
                     f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{SEAM-14}px;{tex.grid_lines(GRIDC, step=40, width=2)}"></div>')
        block = at("top", 0, 0, W, BH, block_svg, z=2)

        # ---------------- logo (dark pill on the teal block) ----------------
        logo_html = B.logo(dark=True, x=M, y=44)
        lb = B.logo_box(dark=True, x=M, y=44)
        elements.append(("logo",) + tuple(lb))

        # ---------------- eyebrow ----------------
        eb_col = core.text_on(TEAL)
        eyebrow = at("eyebrow", 636, 52, 500, 26,
                     txt("COUNTED FROM OUR PROJECT LOG", 20, eb_col, font="m", weight=700, ls=.1, align="right"), z=8)

        # ---------------- hero numeral 558 ----------------
        hero_col, hero_sh = core.display_on(TEAL)
        s_h = fit("558", 372)
        hero_y = 100
        hero = at("hero", M, hero_y, 420, round(s_h),
                  txt("558", s_h, hero_col, lh=1, extra=f"text-shadow:5px 5px 0 {hero_sh}"), z=10)

        # ---------------- headline, right of the numeral ----------------
        s_a = fit("WELFARE PROJECTS", 576)
        s_b = fit("LOGGED SINCE 2021", 576)
        hl_x = 560
        h1 = at("hl1", hl_x, 128, 576, 64, txt("WELFARE PROJECTS", s_a, hero_col, lh=1), z=10)
        h2 = at("hl2", hl_x, 194, 576, 64, txt("LOGGED SINCE 2021", s_b, hero_col, lh=1), z=10)

        # ---------------- pill on the seam ----------------
        s_p = fit("2021 - 2026", 150)
        pill = at("pill", 900, SEAM - 30, 236, 56,
                  f'<div style="width:100%;height:100%;border-radius:999px;background:{INK};display:flex;align-items:center;'
                  f'justify-content:center;box-shadow:4px 4px 0 {GRIDC}">'
                  f'{txt("2021 - 2026", s_p, PAPER, align="center", lh=1, ls=.02)}</div>', z=30)

        # ---------------- three proof columns (equal cells, ink hairlines between) ----------------
        cols = [("291", "workshops", None),
                ("126", "return visits to one partner, Pather Sathi", None),
                ("3,756", "volunteer turnouts", "attendances, not unique people")]
        CELL = (W - 2 * M) / 3                                 # 357.3
        PAD = 32
        col_html, tps = [], []
        s_n = fit("3,756", 292)                                # same numeral size for all three
        num_col = INK
        ytop = 354
        for i, (num, lab, qual) in enumerate(cols):
            x = round(M + i * CELL + (PAD if i else 0))
            cw = round(CELL - (PAD if i else 0) - 8)
            col_html.append(at(f"rule{i}", x, ytop, 64, 6, f'<div style="width:100%;height:100%;background:{TEAL}"></div>', z=6))
            col_html.append(at(f"num{i}", x, ytop + 24, cw, 100, txt(num, s_n, num_col, lh=.8), z=6))
            col_html.append(at(f"lab{i}", x, ytop + 134, cw, 36 if qual else 72,
                               f'<div style="font-family:var(--e);font-weight:700;font-size:30px;line-height:1.2;color:{INK};'
                               f'width:{cw}px;white-space:normal">{lab}</div>', z=6))
            tps += [(f"num{i}", num_col, CREAM, s_n, True), (f"lab{i}", INK, CREAM, 30, True)]
            if qual:
                qcol = core.on_cream(core.ink_of(TEAL), 21)
                col_html.append(at(f"qual{i}", x, ytop + 174, cw, 28,
                                   f'<div style="font-family:var(--e);font-weight:700;font-size:21px;line-height:1.2;color:{qcol};white-space:nowrap">{qual}</div>', z=6))
                tps.append((f"qual{i}", qcol, CREAM, 21, True))
        for i in (1, 2):
            x = round(M + i * CELL)
            col_html.append(at(f"div{i}", x, ytop, 3, 192, f'<div style="width:100%;height:100%;background:{INK}"></div>', z=5))

        # ---------------- footer ----------------
        foot_col = core.on_cream(core.ink_of(TEAL), 18)
        foot = at("foot", M, 572, W - 2 * M, 22,
                  txt("@ngo.aquaterra  /  ngoaquaterra.com", 18, foot_col, font="m", weight=700, ls=.04), z=20)

        ground = f'<div style="position:absolute;inset:0;background:{CREAM}"></div>'
        inner = ground + "".join([block, logo_html, eyebrow, hero, h1, h2, pill] + col_html + [foot])
        html = B.page(W, H, CREAM, inner, grain=False)

        color_pairs = [("top", TEAL, CREAM, True), ("pill", INK, CREAM)]
        text_pairs = ([("hero", hero_col, TEAL, s_h, True), ("hl1", hero_col, TEAL, s_a, True), ("hl2", hero_col, TEAL, s_b, True),
                       ("eyebrow", eb_col, TEAL, 20, True), ("pill", PAPER, INK, s_p, True),
                       ("footer", foot_col, CREAM, 18, True)] + tps)
        containers = ("top",)
        ignore = {("pill", "top")}
        os.makedirs("out/persona/r3", exist_ok=True)
        out = f"out/persona/r3/p8_{VERSION}.png"
        await B.render(html, out, W, H, elements=elements, color_pairs=color_pairs, text_pairs=text_pairs,
                       containers=containers, collision_ignore=ignore, page_bg=CREAM, expect_hero=True)
        print("done", out)

asyncio.run(main())
