"""Starry Night info icons: calendar, clock, map pin. The owner's kit has no icon for these, so they are drawn here in
the kit's own palette (peach / lavender / pink / hot pink / candy red, sampled off gift_1..3 and candy_cane), then run
through sn_rough.rough() so their edges are jittered like the owner's textured exports, plus a periwinkle stipple that
thickens toward the bottom of each shape (the owner's gift faces do the same). Output: kit/icon_*.png.

    python engine/sn_icons.py          # rebuild the three PNGs"""
import asyncio, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sn_poster as sn
from sn_rough import rough

PEACH, LAV, PINK, HOT, RED, PERI, PURP = "#FDE3D2", "#E1D2F4", "#F5D3E3", "#F683DB", "#E2303F", "#B5A8F5", "#9B86E0"


def _calendar():
    return (f'<rect x="60" y="95" width="480" height="440" rx="44" fill="{PEACH}"/>'
            f'<path d="M60 215V139a44 44 0 0 1 44-44H496a44 44 0 0 1 44 44V215Z" fill="{HOT}"/>'
            f'<rect x="165" y="52" width="48" height="108" rx="24" fill="{LAV}"/><rect x="387" y="52" width="48" height="108" rx="24" fill="{LAV}"/>'
            f'<text x="300" y="187" text-anchor="middle" font-family="NF" font-weight="700" font-size="74" fill="{PEACH}" letter-spacing="3">DEC</text>'
            f'<text x="300" y="450" text-anchor="middle" font-family="NF" font-weight="700" font-size="220" fill="{RED}" letter-spacing="-6">28</text>')


def _clock():
    ticks = ""
    import math
    for i in range(12):
        a = math.radians(i * 30); big = i % 3 == 0
        r1, r2, w = (172, 205, 20) if big else (186, 205, 12)
        ticks += (f'<line x1="{300 + r1 * math.sin(a):.1f}" y1="{300 - r1 * math.cos(a):.1f}" x2="{300 + r2 * math.sin(a):.1f}" '
                  f'y2="{300 - r2 * math.cos(a):.1f}" stroke="{PURP}" stroke-width="{w}" stroke-linecap="round"/>')
    a = math.radians(120)           # 4 o'clock: the start time
    hx, hy = 300 + 112 * math.sin(a), 300 - 112 * math.cos(a)
    return (f'<circle cx="300" cy="300" r="262" fill="{HOT}"/><circle cx="300" cy="300" r="222" fill="{PEACH}"/>{ticks}'
            f'<line x1="300" y1="300" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{RED}" stroke-width="30" stroke-linecap="round"/>'
            f'<line x1="300" y1="300" x2="300" y2="150" stroke="{RED}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="300" cy="300" r="26" fill="{HOT}"/>')


def _pin():
    return (f'<polygon points="40,330 210,298 210,522 40,556" fill="{LAV}"/>'
            f'<polygon points="210,298 390,336 390,560 210,522" fill="{PEACH}"/>'
            f'<polygon points="390,336 560,298 560,526 390,560" fill="{PINK}"/>'
            f'<path d="M70 470C150 430 190 500 260 470S380 430 530 470" fill="none" stroke="{HOT}" stroke-width="20" stroke-linecap="round" opacity=".9"/>'
            f'<ellipse cx="300" cy="448" rx="78" ry="20" fill="{PERI}"/>'
            f'<path d="M300 452C228 362 188 300 188 222a112 112 0 0 1 224 0C412 300 372 362 300 452Z" fill="{RED}"/>'
            f'<circle cx="300" cy="222" r="44" fill="{PEACH}"/>')


def _card():
    """The owner's Google Calendar screenshot (MON 28, an event block 4 to 9 PM, 60 Chowringhee Banquets), redrawn in the kit's
    palette: same structure (weekday, big date, hour rows, one block), no Google colours or UI chrome. Type is large and the
    hour rows are cut to the two that matter (4 PM and 9 PM), because the first version's small type read as noise on a phone."""
    PLUM = "#2B1236"
    rows = ""
    for i in range(8):                                   # 3 PM .. 10 PM grid, labelled only at the event's start and end
        y = 262 + i * 54
        rows += f'<line x1="130" y1="{y}" x2="510" y2="{y}" stroke="{LAV}" stroke-width="4"/>'
    for hr, y in (("4 PM", 262 + 54), ("9 PM", 262 + 6 * 54)):
        rows += f'<text x="34" y="{y + 11}" font-family="NF" font-weight="700" font-size="32" fill="{PLUM}">{hr}</text>'
    star = "".join(f"{x},{y} " for x, y in [(452,306),(458,326),(478,328),(463,341),(468,361),(452,350),(436,361),(441,341),(426,328),(446,326)])
    return (f'<rect x="10" y="10" width="520" height="660" rx="38" fill="{PEACH}"/>'
            f'<text x="38" y="72" font-family="NF" font-weight="700" font-size="42" fill="{PLUM}" letter-spacing="3">MON</text>'
            f'<text x="500" y="78" text-anchor="end" font-family="NF" font-weight="700" font-size="38" fill="{PURP}" letter-spacing="2">DEC 2026</text>'
            f'<text x="32" y="208" font-family="NF" font-weight="700" font-size="138" fill="{RED}" letter-spacing="-4">28</text>'
            f'<line x1="30" y1="236" x2="510" y2="236" stroke="{LAV}" stroke-width="5"/>{rows}'
            f'<rect x="130" y="316" width="380" height="270" rx="22" fill="{HOT}"/>'
            f'<text x="152" y="372" font-family="NF" font-weight="700" font-size="40" fill="{PLUM}">STARRY NIGHT</text>'
            f'<text x="152" y="428" font-family="NF" font-weight="700" font-size="40" fill="{PLUM}">4 - 9 PM</text>'
            f'<text x="152" y="488" font-family="NF" font-weight="700" font-size="34" fill="{PLUM}">60 CHOWRINGHEE</text>'
            f'<text x="152" y="530" font-family="NF" font-weight="700" font-size="34" fill="{PLUM}">BANQUETS</text>'
            f'<polygon points="{star}" fill="#F5B731" transform="translate(0,212)"/>')


# name -> (builder, (w, h) of the svg, roughen amp). The card carries small type, so it is roughened less than the icons.
ICONS = {"calendar": (_calendar, (600, 600), .011), "clock": (_clock, (600, 600), .011), "pin": (_pin, (600, 600), .011),
         "card_calendar": (_card, (540, 680), .0022)}


def _stipple(im, seed):
    a = np.asarray(im, np.uint8).copy(); h, w = a.shape[:2]; rng = np.random.default_rng(seed)
    ys = np.linspace(0, 1, h)[:, None]
    p = np.clip((ys - .55) / .45, 0, 1) ** 1.4 * .6
    hit = (rng.random((h, w)) < p) & (a[..., 3] > 200)
    peri = np.array([181, 168, 245], np.float32)
    a[..., :3][hit] = (a[..., :3][hit] * .35 + peri * .65).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


async def build(out_dir=None, only=None):
    from playwright.async_api import async_playwright
    out_dir = out_dir or sn.KIT; done = []; only = only or list(ICONS)
    if set(only) - set(ICONS):
        raise ValueError(f"unknown icon(s) {sorted(set(only) - set(ICONS))}. Known: {', '.join(ICONS)}")
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"], executable_path=os.environ.get("CHR"))
        pg = await br.new_page(device_scale_factor=2, viewport={"width": 700, "height": 700})
        for k, (fn, (vw, vh), amp) in ICONS.items():
            if k not in only: continue
            html = (f'<!doctype html><html><head><style>{sn._fontface()}html,body{{margin:0;background:transparent}}</style></head>'
                    f'<body><svg width="{vw}" height="{vh}" viewBox="0 0 {vw} {vh}" xmlns="http://www.w3.org/2000/svg">{fn()}</svg></body></html>')
            hp = os.path.join(out_dir, f"_icon_{k}.html"); open(hp, "w").write(html)
            await pg.goto("file://" + hp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            png = os.path.join(out_dir, f"_icon_{k}.png"); await pg.screenshot(path=png, omit_background=True)
            im = Image.open(png).convert("RGBA"); os.remove(png); os.remove(hp)
            im = rough(_stipple(im, 7 + len(k)), amp=amp, seed=3)
            dst = os.path.join(out_dir, f"icon_{k}.png"); im.save(dst); done.append(dst); print("saved", dst, im.size)
        await br.close()
    return done


if __name__ == "__main__":
    asyncio.run(build(only=sys.argv[1:]))
