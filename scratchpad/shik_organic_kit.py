"""The ORGANIC kit: the blocks every Shikshaq organic post is composed from (feed, story, cover, WhatsApp DP).

Read brain/SHIKSHAQ.md and brain/SHIKSHAQ_ORGANIC.md first. This file only COMPOSES engine/shikshaq.py builders; it
re-derives none of them. Bone ground, 64px-rounded panels that differ by fill, Archivo 400 setup + 800 payoff on a
marker highlight, Geist body, the site's mascots and the school-object characters, one tilted chip per idea.

Canvas rules encoded here (the gate also measures them):
  feed   1080x1350
  story  1080x1920, every word and the logo inside y 220..1640 (STORY-UNSAFE)
  cover  1080x1920 highlight cover: ONE centred icon, no title text (the highlight's name is written by Instagram)
  dp     1080x1080 WhatsApp group DP: everything inside the inscribed circle (CIRCLE-CROP)
"""
import os, sys, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "engine"))
import shikshaq as sk

OUT = "out/shikshaq/organic"
FEED, STORY, SQ = sk.SIZES["feed"], sk.SIZES["story"], sk.SIZES["square"]

# owner rulings, 2026-12-20 (recorded in the brainweb ledger): 661 papers, 157 teachers, survey figures publishable
sk.confirm("papers", 661, "owner, 2026-12-20")
F = sk.FACTS
R = F["research"]
MATHS = sk.subject_palette("Maths")


# ── type blocks ─────────────────────────────────────────────────────────────────────────────────
def pad(inner, p="56px 64px"):
    return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'


def slab(inner, p="56px 64px"):
    """A saturated footer slab: its line sits on the slab's vertical centre, never stranded at the top of a tall slab."""
    return (f'<div style="position:relative;height:100%;padding:{p};display:flex;flex-direction:column;justify-content:center">'
            f'{inner}</div>')


def H(plain, payoff="", size=116, tone="", top=0, maxw=None, br=False, color=None):
    """The headline device: one family, one size, 400 setup then the 800 payoff on a marker."""
    mw = f"max-width:{maxw}px;" if maxw else ""
    c = f"color:{color};" if color else ""
    sep = "<br>" if br else " "
    m = sk.mark(payoff, tone) if payoff else ""
    if color and tone in ("", "mint"):       # a coloured headline must not recolour an ink-on-orange/mint marker
        m = m.replace('<b class="mark', '<b style="color:var(--ink)" class="mark', 1)
    pay = f"{sep}{m}" if payoff else ""
    return (f'<h1 style="font-weight:400;font-size:{size}px;line-height:1.02;letter-spacing:-.05em;margin-top:{top}px;{mw}{c}">'
            f'{plain}{pay}</h1>')


def BIG(text, size=220, top=0, color=None):
    c = f"color:{color};" if color else ""
    return f'<h1 style="font-weight:800;font-size:{size}px;line-height:.9;letter-spacing:-.06em;margin-top:{top}px;{c}">{text}</h1>'


def P(text, size=36, top=36, maxw=880, color="var(--prose)", weight=500):
    return (f'<p style="font-size:{size}px;line-height:1.42;color:{color};margin-top:{top}px;max-width:{maxw}px;'
            f'font-weight:{weight}">{text}</p>')


def EB(text, color="var(--orange-deep)", top=0, size=32):
    return f'<p style="font-family:Geist;font-weight:600;font-size:{size}px;color:{color};margin-top:{top}px">{text}</p>'


def W_(text, size=60, color="inherit", top=0, maxw=900):
    """A heavy line of type for a saturated slab (white on indigo, ink on orange, page on dark)."""
    return (f'<p style="font-family:Archivo;font-weight:800;font-size:{size}px;letter-spacing:-.045em;line-height:1.04;'
            f'color:{color};margin-top:{top}px;max-width:{maxw}px">{text}</p>')


def chips(items, tone="bone", size=34, gap=16, tilts=None, top=0, wrap=True):
    """A row of poster chips. Chips inside a row of comparable items never tilt (crisp skeleton)."""
    tilts = tilts or [0] * len(items)
    inner = "".join(sk.pchip(t, a, tone, size) for t, a in zip(items, tilts))
    return f'<div style="display:flex;flex-wrap:{"wrap" if wrap else "nowrap"};gap:{gap}px;margin-top:{top}px">{inner}</div>'


def url(text="shikshaq.in", size=38, tone="go", style=""):
    return (f'<span class="pill {tone}" data-tap style="height:{int(size*2.5)}px;padding:0 {int(size*1.25)}px;font-size:{size}px;'
            f'font-weight:800;{style}">{text}</span>')


def wa_button(text="Message on WhatsApp", size=34):
    return (f'<span class="pill wa" data-tap style="height:{int(size*2.6)}px;padding:0 {int(size*1.3)}px;font-size:{size}px;font-weight:800">'
            f'{sk.icon("arrow", int(size*1.1), "currentColor", 2.6)}{text}</span>')


def step(num, title, text, fill="var(--card)", ring=True, size=44):
    """A numbered row card: the steps slab, at poster scale."""
    rg = "box-shadow:var(--ring-card);" if ring else ""
    return (f'<div style="display:flex;gap:30px;align-items:flex-start;background:{fill};border-radius:40px;padding:34px 40px;{rg}">'
            f'<span style="flex:none;width:84px;height:84px;border-radius:26px;background:var(--panel);color:var(--page);display:grid;'
            f'place-items:center;font-family:Archivo;font-weight:800;font-size:40px;letter-spacing:-.04em">{num}</span>'
            f'<div><p style="font-family:Archivo;font-weight:800;font-size:{size}px;letter-spacing:-.045em;line-height:1.05">{title}</p>'
            f'<p style="font-size:30px;line-height:1.4;color:var(--prose);margin-top:10px">{text}</p></div></div>')


def bubble(text, side="left", tone="bone", size=36, maxw=760, who=None):
    """A chat bubble (the WhatsApp conversation device rebuilt in Shikshaq tokens: no green screens)."""
    bg = {"bone": "var(--card)", "mint": "var(--mint)", "peach": "var(--orange-tint)", "lav": "var(--indigo-tint)",
          "dark": "var(--panel)"}[tone]
    fg = "var(--page)" if tone == "dark" else "var(--ink)"
    al = "flex-start" if side == "left" else "flex-end"
    r = "40px 40px 40px 12px" if side == "left" else "40px 40px 12px 40px"
    w = (f'<span style="font-family:Geist;font-weight:700;font-size:24px;color:var(--text3);margin:0 14px 8px">{who}</span>'
         if who else "")
    return (f'<div style="display:flex;flex-direction:column;align-items:{al};margin-top:22px">{w}'
            f'<div style="max-width:{maxw}px;background:{bg};color:{fg};border-radius:{r};padding:26px 34px;font-size:{size}px;'
            f'line-height:1.35;font-weight:500;box-shadow:var(--ring-card)">{text}</div></div>')


def profile_card(rows, size=30):
    """A GENERIC tutor profile: real product FIELDS, no invented person. The avatar is the site's striped placeholder."""
    av = ('<span class="avatar" style="width:96px;height:96px;font-size:96px;margin:0"><i style="font-size:36px">?</i></span>')
    r = "".join(f'<div class="cardrow" style="padding:13px 0;border-top:2px solid var(--hairline)">'
                f'<span style="font-size:{size}px;color:var(--text2);font-weight:600">{k}</span>'
                f'<span style="height:22px;width:{w}px;border-radius:999px;background:var(--muted)"></span></div>' for k, w in rows)
    return (f'<div style="background:var(--card);border-radius:44px;padding:40px 44px;box-shadow:var(--ring-card)">'
            f'<div style="display:flex;align-items:center;gap:28px;margin-bottom:18px">{av}<div>'
            f'<span style="display:block;height:30px;width:300px;border-radius:999px;background:var(--muted)"></span>'
            f'<span style="display:block;height:22px;width:200px;border-radius:999px;background:var(--muted);margin-top:16px"></span>'
            f'</div></div>{r}</div>')


def search_bar(placeholder="Subject, class, board, area", size=34):
    return (f'<div style="display:flex;align-items:center;gap:20px;height:{int(size*3.2)}px;padding:0 14px 0 40px;border-radius:40px;'
            f'background:var(--card);box-shadow:var(--ring-card);color:var(--text2);font-size:{size}px">'
            f'{sk.icon("search", int(size*1.2), "currentColor", 2.4)}<span style="flex:1;min-width:0">{placeholder}</span>'
            f'<span class="pill go" data-tap style="height:{int(size*2.3)}px;padding:0 {int(size*1.1)}px;font-size:{size}px">Search</span></div>')


def char(name, size, style, rot=None):
    return sk.art(sk.character(name, size, rot), style)


# ── canvases ────────────────────────────────────────────────────────────────────────────────────
def feed(panels):
    return sk.poster(panels, *FEED)


def head(i, n, on_dark=False, color=None):
    return sk.slide_header(i, n, on_dark, color)


def story_head(label, i=None, n=None, on_dark=False, color=None):
    """The story's top row: logo + series label. Sits at y>=232, under Instagram's profile bar."""
    c = f"color:{color};" if color else ""
    idx = f" \u00b7 {i:02d} / {n:02d}" if i else ""
    return (f'<div style="display:flex;justify-content:space-between;align-items:center">{sk.logo(on_dark, 56)}'
            f'<span class="eyelab" style="font-size:26px;{c}">{label}{idx}</span></div>')


def story(top_fill, top_html, bottom_fill, bottom_html, top_h=1000):
    """A story: two panels. The TOP panel's content starts at y 232 (padding 208 inside a panel at y 24);
    the BOTTOM panel's content must end by y 1640, so its builder pads 280+ at the bottom."""
    return sk.poster([(top_fill, top_html, top_h), (bottom_fill, bottom_html, None)], *STORY)


def spad(inner, top=208, bottom=60, side=64):
    return f'<div style="position:relative;height:100%;padding:{top}px {side}px {bottom}px">{inner}</div>'


def cover(fill, icon_html, ring="var(--card)"):
    """A highlight cover: one icon, centred on a disc, on a full-bleed fill. No text (Instagram writes the name)."""
    fills = {"bone": "var(--card)", "indigo": "var(--indigo)", "orange": "var(--orange)", "dark": "var(--panel)",
             "peach": "var(--orange-tint)", "lav": "var(--indigo-tint)", "mint": "var(--mint)"}
    disc = (f'<div style="position:absolute;left:50%;top:50%;width:760px;height:760px;margin:-380px 0 0 -380px;border-radius:50%;'
            f'background:{ring};display:grid;place-items:center">{icon_html}</div>')
    return f'<div class="pp" data-fill="{fill}" style="inset:0;border-radius:0;background:{fills[fill]}">{disc}</div>'


def dp(fill, inner):
    """A WhatsApp group DP: a full-bleed square, content centred, inside the circle the app shows."""
    fills = {"bone": "var(--card)", "indigo": "var(--indigo)", "orange": "var(--orange)", "dark": "var(--panel)",
             "peach": "var(--orange-tint)", "lav": "var(--indigo-tint)", "mint": "var(--mint)"}
    fg = "color:#fff;" if fill == "indigo" else ("color:var(--page);" if fill == "dark" else "")
    return (f'<div class="pp" data-fill="{fill}" style="inset:0;border-radius:0;background:{fills[fill]};{fg}">'
            f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;'
            f'text-align:center">{inner}</div></div>')


# ── rendering ───────────────────────────────────────────────────────────────────────────────────
def gate_copy(strings, extra_ok=()):
    errs, warns = sk.copy_gate(strings, extra_ok=extra_ok)
    for w in warns:
        print("[copy] note:", w)
    if errs:
        raise sk.ShikshaqError("copy gate failed:\n  " + "\n  ".join(errs))


async def render_all(jobs, sheet=None, cols=None, cell=300):
    """jobs: [(body, out_png, (W,H), circle)]. One browser; every piece gated; optional contact sheet."""
    res = []
    async with sk.session() as s:
        for body, out, (w, h), circle in jobs:
            html = sk.doc(body, kind="poster", W=w, H=h, title=os.path.basename(out))
            res.append(await s.render(html, out, w, h, kind="poster", circle=circle, name=os.path.basename(out)[:-4]))
    if sheet:
        sk.contact_sheet([r.png for r in res], sheet, cols=cols, cell=cell)
    bad = [(r.png, r.hard) for r in res if not r.clean]
    print(f"{len(res) - len(bad)}/{len(res)} CLEAN")
    for p, h in bad:
        print("  NOT CLEAN", p, h[:3])
    return res
