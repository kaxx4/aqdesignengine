"""Merry Miracles 2026 Day 1 CAROUSEL (5 slides, 1080x1350), in the user's inspo language: deep-red ground, serif script + display
caps, tilted photos, film strip, sparkles. Real drive photos only. Volunteers: headcount only (8), no names/handles/phones.
ADAPTATIONS: dark-red ground = tomato darkened; Instrument Serif italic once per slide; cream logo pill (section 9);
fake ornaments from inspo swapped for sparkle/star doodles + tape."""
import asyncio, base64, os, sys, importlib.util
_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")): _r = os.path.dirname(_r)
os.chdir(_r); sys.path.insert(0, os.path.join(_r, "engine"))
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join("engine", n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); tex = load("tex")
W, H = core.SIZES["feed"]; M = 64; A = core.ACCENTS
SRC = "/tmp/claude-0/s/759263268896/scratchpad/mm/src/"
RED = "#6B1514"; CREAM = core.CREAM; INK = core.INK; LEM = A[2]
def b64(n): return "data:image/jpeg;base64," + base64.b64encode(open(f"{SRC}{n:02d}.jpg", "rb").read()).decode()

class S:
    def __init__(s, idx, total=5):
        s.p = [f'<div style="position:absolute;inset:0;background:{RED}"></div>', B.logo(dark=True)]
        s.e = [("logo",) + B.logo_box(dark=True)]
        s.p.append(f'<span data-tag="idx" style="position:absolute;right:{M}px;top:62px;font-family:var(--m);font-weight:700;font-size:16px;letter-spacing:.12em;color:{CREAM};z-index:20">{idx:02d} / {total:02d}</span>')
        s.e.append(("idx", W - M - 90, 60, 90, 22)); s.tp = []
    def ph(s, tag, n, x, y, w, h, pos="50% 50%", rot=0, z=5, border=8, shadow=True):
        s.e.append((tag, x, y, w, h))
        sh = f"box-shadow:10px 10px 0 {INK};" if shadow else ""
        s.p.append(f'<div data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};transform:rotate({rot}deg);background:{CREAM};padding:{border}px;box-sizing:border-box;{sh}">'
                   f'<div style="width:100%;height:100%;overflow:hidden;background:#222"><img src="{b64(n)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block"></div></div>')
    def strip(s, name, photos, x, y, w=300, h=1070):
        s.e.append((name, x, y, w, h))
        s.p.append(f'<div data-tag="{name}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{CREAM};border:4px solid {INK};box-shadow:10px 10px 0 {INK};z-index:4;box-sizing:border-box"></div>')
        n = len(photos); fh = (h - 36 - (n - 1) * 12) // n
        for i, (pn, pos) in enumerate(photos):
            s.ph(f"{name}_f{i}", pn, x + 16, y + 18 + i * (fh + 12), w - 32, fh, pos, z=6, border=0, shadow=False)
        s.p.append(tex.tape(x + 60, y - 22, w=170, h=44, rot=-4, color="#F2E9C9", z=12)); s.e.append((f"{name}_tape", x + 60, y - 22, 170, 44))
        return fh
    def d(s, kind, x, y, sz, fill, rot=0):
        tag = f"d_{kind}_{x}_{y}"; s.e.append((tag, x, y, sz, sz))
        s.p.append(f'<div data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;z-index:9">{dd.stamp(kind, fill, rot=rot)}</div>')
    def txt(s, tag, html, x, y, w, h, style, z=8):
        s.e.append((tag, x, y, w, h))
        s.p.append(f'<div data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:0;z-index:{z};{style}">{html}</div>')
    def chip(s, t, bg, x, y):
        w = int(len(t) * 12.4 + 34); fg = core.text_on(bg); tag = f"chip_{x}_{y}"; s.e.append((tag, x, y, w, 44))
        s.p.append(f'<span data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;font-family:var(--m);font-weight:700;font-size:17px;letter-spacing:.1em;padding:8px 14px;background:{bg};color:{fg};border:3px solid {INK};box-shadow:4px 4px 0 {INK};z-index:9;white-space:nowrap">{t}</span>')
        return w
    def footer(s, t="@ngo.aquaterra"):
        s.txt("foot", f'<span style="font-size:15px">{t}</span>', M, H - 64, 300, 20, f"font-family:var(--m);font-weight:700;letter-spacing:.08em;color:{CREAM}")
    def html(s): return B.page(W, H, RED, "".join(s.p), grain=False)

def serif(t, size, color=LEM): return f'font-family:var(--s);font-style:italic;font-size:{size}px;line-height:1;color:{color}'
def disp(size, color=CREAM, lh=.92): return f'font-family:var(--d);font-size:{size}px;line-height:{lh};color:{color};letter-spacing:-.01em'
slides = []

# 1 COVER
s = S(1)
s.txt("merry", "Merry", M, 104, 330, 150, f"font-size:130px;{serif('', 130)}")
s.txt("miracles", "MIRACLES", M, 236, 620, 112, f"font-size:122px;white-space:nowrap;{disp(122, lh=.9)}")
x = M
for t, bg in [("DAY 1", LEM), ("10.12.2026", CREAM), ("SALTLAKE", A[4])]: x += s.chip(t, bg, x, 392) + 16
s.ph("photoA", 32, 64, 480, 600, 360, "50% 60%", -2, 5); s.ph("photoB", 15, 112, 830, 560, 340, "50% 50%", 1.5, 6)
s.strip("strip", [(3, "50% 45%"), (12, "50% 50%"), (17, "50% 55%"), (26, "50% 55%")], 716, 130, 300, 1070)
s.d("sparkle", 560, 122, 70, CREAM); s.d("star", 624, 388, 56, LEM, 12); s.d("sparkle", 1000, 1210, 50, LEM); s.d("sparkle", 690, 1210, 44, CREAM)
s.txt("stat", "Shawls, socks, mufflers, blankets and essential toiletries, handed out by 8 volunteers.", M, 1196, 600, 80, f"font-family:var(--m);font-weight:700;font-size:19px;line-height:1.4;color:{CREAM}")
slides.append(s)

# 2 WHAT WENT OUT
s = S(2)
s.chip("WHAT WENT OUT", LEM, M, 130)
s.txt("h", "SHAWLS.<br>SOCKS.<br>MUFFLERS.<br>BLANKETS.", M, 200, 600, 400, f"font-size:104px;white-space:nowrap;{disp(104)}")
s.txt("sub", "+ essential toiletries", M, 640, 560, 70, f"font-size:60px;{serif('', 60)}")
s.ph("p1", 13, 700, 230, 320, 380, "50% 50%", 3, 5); s.ph("p2", 16, 110, 740, 800, 440, "50% 42%", -2, 6)
s.d("sparkle", 600, 140, 70, CREAM); s.d("star", 930, 690, 60, LEM, 10); s.d("sparkle", 940, 1190, 56, CREAM)
s.footer(); slides.append(s)

# 3 PACKED
s = S(3)
s.txt("serif", "Packed", M, 130, 520, 140, f"font-size:128px;{serif('', 128)}")
s.txt("h", "BY HAND", M, 258, 700, 130, f"font-size:128px;white-space:nowrap;{disp(128, lh=.9)}")
s.ph("p1", 36, 64, 480, 520, 640, "50% 40%", -2.5, 5); s.ph("p2", 35, 520, 560, 500, 600, "50% 45%", 2.5, 6)
s.txt("cap", "Every bundle made up before the drive, so each one reached someone ready to use.", M, 1200, 700, 70, f"font-family:var(--m);font-weight:700;font-size:19px;line-height:1.4;color:{CREAM}")
s.d("sparkle", 760, 140, 80, CREAM); s.d("star", 870, 300, 56, LEM, 12); s.d("sparkle", 920, 1210, 50, LEM)
slides.append(s)

# 4 EIGHT VOLUNTEERS + strip
s = S(4)
s.txt("n", "8", M, 170, 400, 420, f"font-size:440px;white-space:nowrap;{disp(440, LEM, lh=.85)}")
s.txt("v", "VOLUNTEERS", M, 600, 600, 100, f"font-size:84px;white-space:nowrap;{disp(84, lh=.9)}")
s.txt("serif", "one evening in", M, 710, 600, 80, f"font-size:60px;white-space:nowrap;{serif('', 64)}")
s.txt("serif2", "Saltlake", M, 780, 600, 120, f"font-size:112px;{disp(112, lh=.9)}")
x = M
for t, bg in [("DAY 1", LEM), ("10.12.2026", CREAM)]: x += s.chip(t, bg, x, 960) + 16
s.strip("strip", [(24, "50% 50%"), (18, "50% 55%"), (25, "50% 50%"), (31, "50% 55%")], 716, 130, 300, 1070)
s.d("sparkle", 520, 160, 64, CREAM); s.d("star", 600, 480, 56, LEM, 8); s.d("sparkle", 560, 1100, 60, CREAM)
s.footer(); slides.append(s)

# 5 THANK YOU
s = S(5)
s.txt("serif", "Thank you", M, 130, 700, 150, f"font-size:128px;{serif('', 128)}")
s.txt("h", "TO OUR 8", M, 262, 900, 120, f"font-size:116px;white-space:nowrap;{disp(116, lh=.9)}")
s.txt("h2", "VOLUNTEERS", M, 372, 900, 120, f"font-size:116px;white-space:nowrap;{disp(116, lh=.9)}")
s.ph("p1", 22, 64, 560, 640, 620, "50% 50%", -2, 5); s.ph("p2", 34, 560, 640, 460, 540, "50% 50%", 3, 6)
s.d("sparkle", 840, 250, 90, CREAM); s.d("star", 940, 470, 60, LEM, 12); s.d("sparkle", 720, 540, 50, LEM)
s.footer("@ngo.aquaterra"); slides.append(s)

async def main():
    os.makedirs("out/versions/mm_carousel", exist_ok=True)
    tp = lambda a, b: []
    async with B.session():
        for i, s in enumerate(slides, 1):
            print("--- slide", i)
            await B.render(s.html(), f"out/versions/mm_carousel/v1_{i}.png", W, H, elements=s.e, containers=("strip",), page_bg=RED, margin=40)
asyncio.run(main())
