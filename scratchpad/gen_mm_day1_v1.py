"""Merry Miracles 2026 Day 1: Distribution Drive, Saltlake, 10.12.2026 (Workflow C, real photos).
Inspo: Christmas photo-strip collage (dark red ground, serif script + condensed title, tilted photos, film strip).
ADAPTATIONS (recorded): dark-red ground is the Christmas season ground (tomato darkened), cream logo pill per section 9;
Instrument Serif italic used ONCE ('Merry'); fake ornaments/clip/gift from inspo swapped for sparkle doodles + AQ tape;
phone numbers from the brief are NOT printed (private); counts quoted exactly as given (8 volunteers)."""
import asyncio, base64, os, sys, importlib.util
_r = os.path.abspath(__file__)
while _r != os.path.dirname(_r) and not os.path.exists(os.path.join(_r, "CLAUDE.md")): _r = os.path.dirname(_r)
os.chdir(_r); sys.path.insert(0, os.path.join(_r, "engine"))
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join("engine", n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
core = load("core"); B = load("build"); dd = load("doodles"); tex = load("tex")
W, H = core.SIZES["feed"]; M = 64; A = core.ACCENTS
SRC = "/tmp/claude-0/s/759263268896/scratchpad/mm/src/"
RED = "#6B1514"; CREAM = core.CREAM; INK = core.INK
def b64(n):
    return "data:image/jpeg;base64," + base64.b64encode(open(f"{SRC}{n:02d}.jpg","rb").read()).decode()
els = []
def ph(tag, n, x, y, w, h, pos, rot=0, z=5, border=8, shadow=True):
    els.append((tag, x, y, w, h))
    sh = f"box-shadow:10px 10px 0 {INK};" if shadow else ""
    return (f'<div data-tag="{tag}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};'
            f'transform:rotate({rot}deg);background:{CREAM};padding:{border}px;box-sizing:border-box;{sh}">'
            f'<div style="width:100%;height:100%;overflow:hidden;background:#222"><img src="{b64(n)}" '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block"></div></div>')
def doodle(kind, x, y, s, fill, rot=0, z=9):
    els.append((f"d_{kind}_{x}", x, y, s, s))
    return f'<div data-tag="d_{kind}_{x}" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:{z}">{dd.stamp(kind, fill, rot=rot)}</div>'
parts = [f'<div style="position:absolute;inset:0;background:{RED}"></div>']
parts.append(B.logo(dark=True)); els.append(("logo",) + B.logo_box(dark=True))
# title
parts.append(f'<div data-tag="merry" style="position:absolute;left:{M}px;top:104px;font-family:var(--s);font-style:italic;font-size:130px;line-height:1;color:{A[2]};z-index:8">Merry</div>')
els.append(("merry", M, 112, 290, 150))
parts.append(f'<div data-tag="miracles" style="position:absolute;left:{M}px;top:236px;font-family:var(--d);font-size:122px;line-height:.9;color:{CREAM};z-index:8;white-space:nowrap;letter-spacing:-.01em">MIRACLES</div>')
els.append(("miracles", M, 250, 610, 112))
# chips
def chip(t, bg, x, y, rot=0):
    fg = core.text_on(bg)
    return f'<span data-tag="chip_{x}" style="position:absolute;left:{x}px;top:{y}px;font-family:var(--m);font-weight:700;font-size:17px;letter-spacing:.1em;padding:8px 14px;background:{bg};color:{fg};border:3px solid {INK};box-shadow:4px 4px 0 {INK};z-index:9;white-space:nowrap">{t}</span>'
cx = [("DAY 1", A[2]), ("10.12.2026", CREAM), ("SALTLAKE", A[4])]
x = M
for t, bg in cx:
    parts.append(chip(t, bg, x, 392)); w = int(len(t)*12.4+34); els.append((f"chip_{x}", x, 392, w, 44)); x += w + 16
# photos
parts.append(ph("photoA", 32, 64, 480, 600, 360, "50% 60%", rot=-2, z=5))
parts.append(ph("photoB", 15, 112, 830, 560, 340, "50% 50%", rot=1.5, z=6))
# strip
SX, SY, SW, SH = 716, 130, 300, 1070
els.append(("strip", SX, SY, SW, SH))
parts.append(f'<div data-tag="strip" style="position:absolute;left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;background:{CREAM};border:4px solid {INK};box-shadow:10px 10px 0 {INK};z-index:4;box-sizing:border-box"></div>')
for i, (n, pos) in enumerate([(3, "50% 45%"), (12, "50% 50%"), (17, "50% 55%"), (26, "50% 55%")]):
    parts.append(ph(f"frame{i}", n, SX + 16, SY + 18 + i*261, SW - 32, 249, pos, z=6, border=0, shadow=False))
parts.append(tex.tape(SX + 60, SY - 22, w=170, h=44, rot=-4, color="#F2E9C9", z=12))
els.append(("tape", SX + 60, SY - 22, 170, 44))
# sparkles
for k, x, y, s, c, r in [("sparkle", 560, 122, 70, CREAM, 0), ("sparkle", 14, 520, 0, CREAM, 0)]:
    if s: parts.append(doodle(k, x, y, s, c, r))
parts.append(doodle("star", 624, 388, 56, A[2], 12))
parts.append(doodle("sparkle", 1000, 1210, 50, A[2], 0))
parts.append(doodle("sparkle", 690, 1210, 44, CREAM, 0))
# copy
stat = "Shawls, socks, mufflers, blankets and essential toiletries, handed out in Saltlake."
parts.append(f'<div data-tag="stat" style="position:absolute;left:{M}px;top:1196px;width:600px;font-family:var(--m);font-weight:700;font-size:19px;line-height:1.4;color:{CREAM};z-index:8">{stat}</div>')
els.append(("stat", M, 1196, 600, 54))
vols = [("Debangan Das","debangxnn_"),("Sunayna Kundu","_sun4yna"),("Adhiraj Chattoraj","adhi1iiii"),("Kashvi Sikaria","kashvi_hu_ladle"),
        ("Kush Goyal","kushgoyal27"),("Akansha Jaiswal","_akansha.-.18"),("Shuvam Singh","_sh3uv0am._"),("Paarth Jhawer","paarth_jhawer")]
row = " ".join(f'<span style="white-space:nowrap">{n} <b style="color:{A[2]}">@{h}</b>{"" if i==len(vols)-1 else " &nbsp;·"}</span>' for i, (n, h) in enumerate(vols))
parts.append(f'<div data-tag="vols" style="position:absolute;left:{M}px;top:1262px;width:{W-2*M}px;font-family:var(--m);font-size:12.5px;line-height:1.5;color:{CREAM};z-index:8"><span style="letter-spacing:.14em;font-weight:700">8 VOLUNTEERS &nbsp;/&nbsp;</span> {row}</div>')
els.append(("vols", M, 1262, W-2*M, 40))
html = B.page(W, H, RED, "".join(parts), grain=False)
text_pairs = [("merry", A[2], RED, 150, False), ("miracles", CREAM, RED, 150, True), ("stat", CREAM, RED, 19, True), ("vols", CREAM, RED, 12.5, False)]
async def main():
    os.makedirs("out/versions/mm_day1", exist_ok=True)
    await B.render(html, "out/versions/mm_day1/v1.png", W, H, elements=els, text_pairs=text_pairs,
                   containers=("strip",), page_bg=RED, margin=40)
asyncio.run(main())
