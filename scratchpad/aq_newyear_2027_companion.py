"""Companion art piece for the New Year 2027 posts (CLAUDE.md standing rule): one mark per day of the year."""
import asyncio, math, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
from boot import load
core = load("core"); B = load("build")
W, H, COLS, R, S = 1200, 1700, 15, 21, 60
x0, y0 = (W - (COLS - 1) * S) / 2, 110
out = []
for n in range(365):
    x, y = x0 + n % COLS * S, y0 + n // COLS * S
    a = 2 * math.pi * (n + 1) / 365
    first = n == 0
    out.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{core.ACCENTS[3] if first else "none"}" stroke="{core.ACCENTS[3] if first else core.INK}" stroke-width="1.4"/>')
    if first: continue
    if n == 364: out.append(f'<circle cx="{x}" cy="{y}" r="{R - 4}" fill="{core.INK}"/>'); continue
    r = R - 4
    out.append(f'<path d="M{x} {y}V{y - r}A{r} {r} 0 {int(a > math.pi)} 1 {x + r * math.sin(a):.2f} {y - r * math.cos(a):.2f}Z" fill="{core.INK}"/>')
t = lambda x, s, a: f'<text x="{x}" y="{H - 62}" text-anchor="{a}" font-size="21" fill="{core.INK}" style="font-family:var(--m);font-weight:500">{s}</text>'
svg = f'<svg width="{W}" height="{H}" style="position:absolute;inset:0">{"".join(out)}{t(x0 - R, "2027", "start")}{t(x0 + 14 * S + R, "1 / 365", "end")}</svg>'
asyncio.run(B.render(B.page(W, H, "var(--bg)", svg, grain=False), "sample_outputs/new_year_2027/companion_first_mark.png", W, H))
