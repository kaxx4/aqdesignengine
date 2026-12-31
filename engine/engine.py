import os, sys
# AQ ENGINE — single entry point. Everything is a DIRECT OUTCOME of encoded rules here.
# No hand-tuning per piece. You give it (intent, archetype, content); it produces + self-corrects
# using ONLY encoded rules. If a piece is wrong, we fix the RULE here, never the individual output.
import asyncio, io, math, re
from functools import lru_cache
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boot import load as _load
core=_load("core"); B=_load("build"); dd=_load("doodles"); audit=_load("audit"); rc=_load("reconcile"); T=_load("tex"); rm=_load("ref_metrics"); pv=_load("preview")
W,H=core.SIZES["feed"]; M=64; UNIT=8
INK_ON=getattr(core,"INK_ON",set())
def snap(v): return round(v/UNIT)*UNIT
NUM_PAD = 32          # px of block around a fitted number (glyphs sat flush on the block edge)
STAR_REACH = 72       # px the corner star reaches INTO a block; the number never enters it

# rule (2026-12-06): text that must fit a box is FITTED BY THE BROWSER, not by a char-count
# guess. Any element with data-fit="<max width px>" (and optional data-fit-h="<max ink height>")
# shrinks until its painted width fits, and grows (to 1.6x) until it fills — capped by height.
# A parent with data-hug="<pad>" then narrows to the fitted child, and a .corner-star sibling
# is moved onto that parent's new top-right corner.
FIT_JS = r'''
() => {
  const out = [];
  // PAINTED top/bottom of single-line type, in page px. The line box says nothing useful about
  // a numeral at line-height .75: "15K" was centred by its box and sat flush on the block's top
  // edge with 70px of air under it. Canvas metrics give the ink; a zero-size inline-block gives
  // the baseline to hang them on.
  const paint = el => {
    const cs = getComputedStyle(el), cx = document.createElement('canvas').getContext('2d');
    cx.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    const m = cx.measureText(cs.textTransform === 'uppercase' ? el.textContent.toUpperCase() : el.textContent);
    const s = document.createElement('span'); s.style.cssText = 'display:inline-block;width:0;height:0';
    el.appendChild(s); const base = s.getBoundingClientRect().bottom; s.remove();
    return {top: base - m.actualBoundingBoxAscent, bottom: base + m.actualBoundingBoxDescent}; };
  const oneLine = el => getComputedStyle(el).whiteSpace === 'nowrap';
  for (const el of document.querySelectorAll('[data-fit]')) {
    const maxW = +el.dataset.fit, maxH = +(el.dataset.fitH || 1e9);
    let fs = parseFloat(getComputedStyle(el).fontSize);
    const ink = () => { const r = document.createRange(); r.selectNodeContents(el); const p = oneLine(el) && paint(el);
                        return [r.getBoundingClientRect().width, p ? p.bottom - p.top : el.getBoundingClientRect().height]; };
    // data-fit-group: siblings in a LIST share one size, so they only shrink (never grow) and
    // all take the smallest (round 3: one long row label would otherwise set its own size)
    const lim = el.dataset.fitGroup ? fs : fs * 1.6;
    while (fs < lim) { el.style.fontSize = (fs + 4) + 'px'; const [w, h] = ink();
                       if (w > maxW || h > maxH) { el.style.fontSize = fs + 'px'; break; } fs += 4; }
    // shrink on HEIGHT too: a three-line title used to run out of the bottom of its card
    let [w, h] = ink();
    while ((w > maxW || h > maxH) && fs > +(el.dataset.fitMin || 40)) { fs -= 4; el.style.fontSize = fs + 'px'; [w, h] = ink(); }
    const box = el.parentElement;
    if (box && box.dataset.hug !== undefined) {
      const pad = +box.dataset.hug;
      const newW = Math.ceil(w + 2 * pad + 24);   // +24: the 8px hard text-shadow and rounding
      if (newW < box.getBoundingClientRect().width) box.style.width = newW + 'px';
      // hug HEIGHT as well, off the PAINTED glyphs, with the same air above and below
      const bTop = box.getBoundingClientRect().top;
      el.style.top = Math.round(parseFloat(getComputedStyle(el).top) + bTop + pad - paint(el).top) + 'px';
      const newH = Math.ceil(paint(el).bottom - bTop + pad);
      if (newH < box.getBoundingClientRect().height) box.style.height = newH + 'px';
      const star = [...document.querySelectorAll('[data-tag="corner-star"]')][0];
      if (star) { const b = box.getBoundingClientRect(), s = star.getBoundingClientRect();
                  const nr = document.createRange(); nr.selectNodeContents(el);
                  star.style.left = Math.min(Math.max(b.right - s.width * 0.45, nr.getBoundingClientRect().right + 8), innerWidth - s.width - 16) + 'px';
                  // a one-digit number makes a narrow block, and the star followed its corner
                  // straight onto the kicker above it: drop it below the kicker instead
                  const k = document.querySelector('[data-tag="kicker"]');
                  if (k) { const kr = document.createRange(); kr.selectNodeContents(k);
                    const kb = kr.getBoundingClientRect(), s2 = star.getBoundingClientRect();
                    if (s2.left < kb.right + 12 && s2.top < kb.bottom + 4) star.style.top = Math.round(kb.bottom + 4) + 'px'; } }
    }
    out.push({fs, w: Math.round(w), maxW, group: el.dataset.fitGroup || null, tag: el.closest('[data-tag]').dataset.tag,
              over: w > maxW + 2 || h > maxH + 2});   // still too big at its smallest size: a hard fault, see _dom_issues
  }
  const groups = {};
  for (const el of document.querySelectorAll('[data-fit-group]')) {
    const g = el.dataset.fitGroup, f = parseFloat(el.style.fontSize || getComputedStyle(el).fontSize);
    groups[g] = Math.min(groups[g] ?? 1e9, f); }
  for (const el of document.querySelectorAll('[data-fit-group]')) el.style.fontSize = groups[el.dataset.fitGroup] + 'px';
  // STACK (rule 2026-12-06): data-below="<tag>:<gap>" puts an element <gap>px under the
  // painted bottom of the LAST element tagged <tag>. Fixed y-positions let a label that grew
  // with density run straight into the chips row. data-after="<tag>" sits it to the right.
  const bottomOf = t => { const els = [...document.querySelectorAll(`[data-tag="${t}"]`)];
    return Math.max(...els.map(e => { if (oneLine(e)) return paint(e).bottom; const r = document.createRange(); r.selectNodeContents(e);
      // the PAINTED text (range) or the box, whichever reaches lower. Choosing the box when
      // the element had a child (a coloured full stop) measured a .82 line box that ends
      // above the descenders, so the tags sat on the 'g' (round 3, 2026-12-06)
      return Math.max(r.getBoundingClientRect().bottom, e.getBoundingClientRect().bottom); })); };
  const stack = extra => { for (const el of document.querySelectorAll('[data-below]')) {
    let [t, gap] = el.dataset.below.split(':');
    // '<n>em' = a gap in units of the TARGET's font size: a descender grows with the type,
    // so a fixed 40px let the 'g' of a 300px word touch the tags below it (round 3)
    if (gap.endsWith('em')) { const tg = document.querySelector(`[data-tag="${t}"]`);
      gap = parseFloat(gap) * parseFloat(getComputedStyle(tg).fontSize); }
    const host = el.offsetParent || document.body, hostTop = host.getBoundingClientRect().top;
    el.style.top = Math.round(bottomOf(t) - hostTop + (+gap) + (el.dataset.flex !== undefined ? extra : 0)) + 'px';
    if (el.dataset.after) { const prev = el.previousElementSibling;
      if (prev) el.style.left = Math.round(prev.getBoundingClientRect().right - host.getBoundingClientRect().left + 40) + 'px'; }
  } };
  stack(0);
  // The stack must END above the footer band (or whatever is marked data-floor). Too tall: data-give type shrinks (to 60% at most).
  // Too short: the spare is shared between the data-flex gaps, so it is not dumped in one hole.
  const floor = document.querySelector('[data-floor]') || document.querySelector('[data-tag="bandbox"]'), last = document.querySelector('[data-last]');
  if (floor && last) {
    const room = () => floor.getBoundingClientRect().top - 40 - last.getBoundingClientRect().bottom;
    const give = [...document.querySelectorAll('[data-give]')].map(e => [e, parseFloat(getComputedStyle(e).fontSize)]);
    for (let k = 1; k <= 8 && room() < 0; k++) { give.forEach(([e, f]) => e.style.fontSize = f * (1 - k * .05) + 'px'); stack(0); }
    const steps = new Set([...document.querySelectorAll('[data-flex]')].map(e => e.dataset.below.split(':')[0])).size;
    if (steps && room() > 0) stack(Math.min(44, room() / steps));
  }
  // OVERLAP (Workflow A never checked its own type against itself: "STAGE 1: collision audit"
  // was a comment with no code under it). Painted text boxes that intersect are reported.
  const boxes = [];
  for (const el of document.querySelectorAll('[data-tag]')) {
    const tag = el.dataset.tag, isText = OVERLAP_TEXT.includes(tag);
    if (!isText && !OVERLAP_ART.includes(tag)) continue;
    const r = document.createRange(); r.selectNodeContents(el);
    let b = isText ? r.getBoundingClientRect() : el.getBoundingClientRect(), top = b.top, bot = b.bottom;
    if (isText) { const f = parseFloat(getComputedStyle(el).fontSize);
      if (oneLine(el)) { const p = paint(el); top = p.top; bot = p.bottom; } else { top += f * .2; bot -= f * .2; } }
    boxes.push({tag, el, isText, l: b.left, r: b.right, t: top, b: bot}); }
  const overlaps = [];
  boxes.forEach((a, i) => boxes.slice(i + 1).forEach(c => {
    const pair = [a.tag, c.tag];
    if (pair.includes('bandbox') && (pair.includes('band') || pair.includes('footer'))) return;
    if ((!a.isText && !c.isText) || a.el.contains(c.el) || c.el.contains(a.el)) return;
    const ox = Math.min(a.r, c.r) - Math.max(a.l, c.l), oy = Math.min(a.b, c.b) - Math.max(a.t, c.t);
    if (ox > 6 && oy > 6) overlaps.push(`${a.tag}x${c.tag}`); }));
  return {fits: out, overlaps};
}
'''.replace("OVERLAP_TEXT", repr(["number", "label", "body", "chip", "kicker", "title", "big", "top", "meta", "footer",
                                 "band", "gtags", "orbitlabel"])).replace("OVERLAP_ART", repr(["corner-star", "logo", "bandbox"]))
def cs(n): return B.colspan(W,n)

# ═══════════════ ENCODED RULES (the engine's knowledge, not the LLM's) ═══════════════

ARCHETYPE_PROFILES = {
  # per-archetype gate calibration — different geometries have different natural density
  "number_hero": dict(fill_min=0.34, max_density=3),
  "radial_orbit": dict(fill_min=0.26, max_density=4),
  "giant_type": dict(fill_min=0.24, max_density=2, exempt_flat=True),   # the dark ink base is its signature
  "stacked_zones": dict(fill_min=0.30, max_density=2),
}
RULES = {
  # measured reference targets
  "targets": dict(contrast=0.26, ink=0.11, sat=0.31, hisat=0.31, dom_cov=0.46),
  # composition gates
  "fill_min":0.34, "fill_max":0.82, "contrast_min":0.22, "quad_min":0.12,
  # craft constants
  "shadow":"6px 6px 0 var(--ink)", "outline":"4px solid var(--ink)", "radius":"14px",
  # accent rotation (functional: punctuation only)
  "accents":core.ACCENTS,
  # halftone: photos only (flat on solids) — enforced in tex.py
  # type scale floors by role. A feed post is read ~390px wide, i.e. at 0.36x: the old
  # meta 14 / chip 17 / footer 12 landed at 4-6px on a phone, which nobody can read.
  "fs":{"number":300,"body":30,"meta":20,"chip":25},
  # snarky chip bank (voice)
  "snark":["no fees, obviously","cv? never met her","run by literal teenagers",
           "show up. that's the ask","impact as a side effect","1,200 of us, still unhinged",
           "peer pressure but wholesome","not a boring ngo, promise"],
}

# ── ENCODED HELPERS (every visual element built from rules, identical everywhere) ──
def R_chip(txt,accent,x,y,rot=0,below=None,after=None,right=None,flex=False):
    """`right` anchors the chip's RIGHT edge that many px from the canvas edge, so a long
    label grows inward instead of off the page."""
    fg=core.text_on(accent)
    stack=(f' data-below="{below}"' if below else '')+(f' data-after="{after}"' if after else '')+(' data-flex' if flex else '')
    return (f'<div class="measure" data-tag="chip"{stack} style="position:absolute;top:{snap(y)}px;{f"right:{right}px" if right is not None else f"left:{snap(x)}px"};'
            f'background:{accent};color:{fg};font-family:var(--e);font-weight:600;font-size:{RULES["fs"]["chip"]}px;'
            f'padding:11px 20px;border-radius:999px;white-space:nowrap;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);'
            f'transform:rotate({rot}deg);z-index:11;line-height:1.15">{txt}</div>')
def R_doodle(kind,x,y,size,accent,rot=0,style="rough",tag="doodle",ink=None):
    # rule: ALWAYS via dd.stamp() — the old try/except-TypeError ladder silently dropped the
    # colour on the 5 stroke-drawn doodles (CLAUDE.md §10). Found again in Workflow A, 2026-12-06.
    inner=dd.stamp(kind, accent, rot=rot, style=style, ink=ink)
    return f'<div class="measure" data-tag="{tag}" style="position:absolute;top:{snap(y)}px;left:{snap(x)}px;width:{size}px;height:{size}px;z-index:6">{inner}</div>'
def R_logo(dark=False): return B.logo(dark=dark, y=52)      # one logo rule: cream pill on dark / saturated
def R_meta(txt, color="var(--ink)"): return f'<span data-tag="meta" style="position:absolute;top:{snap(58)}px;right:{M}px;font-family:var(--m);font-weight:700;font-size:{RULES["fs"]["meta"]}px;letter-spacing:.1em;text-transform:uppercase;white-space:nowrap;color:{color};z-index:20">{txt}</span>'
def corner_w(meta): return max(320, int(len(meta)*RULES["fs"]["meta"]*.7) + M + 48)
def R_corner(bg, meta):
    """Top-right colour mass, for density 2. Returns (html, meta colour): the meta label sits on
    it, so the label is coloured for what is actually BEHIND it, not for the field, and the mass
    is wide enough to hold all of it (a mono label is .7em a character with its tracking)."""
    return (f'<div style="position:absolute;top:0;right:0;width:{corner_w(meta)}px;height:240px;background:{bg};border-radius:0 0 0 50%;'
            f'border-bottom:5px solid var(--ink);border-left:5px solid var(--ink);z-index:1"></div>'), core.text_on(bg)
def R_footer(txt, color="var(--ink3)", bottom=52, align="left"):
    pos = {"left": f"left:{M}px", "right": f"right:{M}px", "center": "left:0;right:0;text-align:center"}[align]
    return f'<span data-tag="footer" style="position:absolute;bottom:{bottom}px;{pos};font-family:var(--m);font-weight:700;font-size:{RULES["fs"]["meta"]}px;color:{color};z-index:20">{txt}</span>'
def R_band(h, bg, txt, footer, fs=48, align="left"):
    """The bottom colour band every archetype uses for mass: headline and footer INSIDE it, both
    in the measured colour for that band, so neither can drift onto the wrong ground."""
    fg = core.text_on(bg) if bg.startswith("#") else core.CREAM
    return (f'<div data-tag="bandbox" style="position:absolute;bottom:0;left:0;right:0;height:{h}px;background:{bg};border-top:5px solid var(--ink);z-index:2"></div>'
            f'<div data-tag="band" data-fit="{cs(6)}" data-fit-h="{h-110}" data-fit-group="band" style="position:absolute;bottom:72px;left:{M}px;width:{cs(6)}px;text-align:{align};'
            f'font-family:var(--d);font-weight:900;font-size:{fs}px;line-height:.92;letter-spacing:-.02em;text-transform:uppercase;color:{fg};z-index:11">{txt}</div>'
            + R_footer(footer, fg, 28, align))

# ── ENCODED ARCHETYPE GENERATORS (structure = rule, not improvisation) ──
def _wheel(accent):
    """offset -> accent. Every supporting colour is relative to the CHOSEN hero, never a fixed
    index: frozen supports made every accent_idx read as the same design recoloured (session 6)."""
    i = RULES["accents"].index(accent)
    return lambda off: RULES["accents"][(i+off) % len(RULES["accents"])]

def _fill(css): return f'<div style="position:absolute;inset:0;{css}"></div>'

def archetype_number_hero(content, accent, density=0):
    """density 0..3 — the engine escalates it when preview flags 'sparse'. Higher density = bigger
    number, footer band, corner mass.
    field: "cream" (default) or "accent" (the ground IS the accent, for pieces whose signature is
    one saturated field; flat, because halftone is for photos only and it ran through small type). On an accent field the hero block and the band invert
    to ink: the mid-luminance ground has no contrast of its own to lend them."""
    sat = content.get("field","cream") == "accent"
    A = _wheel(accent)
    fg, num_shadow = ("#fff", "var(--ink)") if sat else core.display_on(accent)
    onfield = core.text_on(accent) if sat else "var(--ink)"
    num_fs = RULES["fs"]["number"] + density*40           # STARTING size only: FIT_JS decides the real one
    star = 128 + density*10
    block_w = 5 + min(density,1)                           # rule: widen accent block
    block_h = 340 + density*20
    corner, meta_fg = R_corner(A(2), content["meta"]) if density>=2 else ("", onfield)
    # rule (2026-12-31): the line above the number stops short of the corner mass. The mass is decoration, so no
    # gate measures type running over its outline.
    kicker_w = W-corner_w(content["meta"])-M-24 if density>=2 else cs(6)
    band = R_band(180+density*20, core.INK if sat else A(1), content.get("band","every number is a person."), content["footer"]) if density>=1 else ''
    return "".join([
      _fill(f"background:{accent}" if sat else "background:var(--bg)"), corner,
      R_logo(dark=sat), R_meta(content["meta"], meta_fg),
      f'<div class="measure" data-tag="kicker" data-fit="{kicker_w}" data-fit-group="kicker" data-fit-min="30" style="position:absolute;top:{snap(200)}px;left:{M}px;font-family:var(--d);font-weight:900;font-size:48px;white-space:nowrap;text-transform:uppercase;color:{onfield};z-index:6">{content["kicker"]}</div>',
      # rule (2026-12-06, persona run): the number is NESTED in its block and FITTED in the
      # browser, never sized by a density constant. A fixed 340px "4,000+" ran 60px off-canvas
      # while generate() printed final_ok=True; a short "4K+" left 40% of the block dead. The
      # number shrinks to fit the block's room (minus the corner star's reach), never grows past
      # the block's height, and the block HUGS the fitted number so no dead slab is left over.
      f'<div class="measure" data-tag="numblock" data-hug="{NUM_PAD}" style="position:absolute;top:{snap(300)}px;left:{M-8}px;width:{cs(block_w)}px;height:{block_h}px;background:{"var(--ink)" if sat else accent};box-shadow:12px 12px 0 {A(3) if sat else "var(--ink)"};z-index:3">'
      f'<div class="measure" data-tag="number" data-fit="{cs(block_w)-2*NUM_PAD-STAR_REACH}" data-fit-h="{block_h-2*NUM_PAD}" style="position:absolute;top:{NUM_PAD}px;left:{NUM_PAD}px;white-space:nowrap;font-family:var(--d);font-weight:900;font-size:{num_fs}px;line-height:.75;letter-spacing:-.06em;color:{fg};text-shadow:8px 8px 0 {num_shadow};z-index:5">{content["number"]}</div></div>',
      # STACKED below: each row hangs off the painted bottom of the one above (data-below).
      # data-give may shrink when the stack is too tall for the band; data-flex takes up spare.
      f'<div class="measure" data-tag="label" data-below="numblock:44" data-give data-flex style="position:absolute;top:{snap(300+block_h+30)}px;left:{M}px;width:{cs(6)}px;font-family:var(--d);font-weight:900;font-size:{92+density*10}px;line-height:.85;text-transform:uppercase;color:{onfield};z-index:6">{content["label"]}</div>',
      R_chip(content["chips"][0], A(4), M, 900, -2, below="label:48", flex=True),
      R_chip(content["chips"][1], A(5), M+330, 904, 3, below="label:52", after="chip", flex=True),
      # accent tick connecting label to chips (kills the disconnected feel)
      f'<div data-below="label:20" style="position:absolute;top:{snap(880)}px;left:{M}px;width:70px;height:8px;background:{A(3)};z-index:5"></div>',
      # rule: doodles come in a SIZE PAIR (§9 "mix 60px and 160px")
      R_doodle("star", 860, 300-int(star*0.55), star, A(5), -12, tag="corner-star"),
      R_doodle("sparkle", 952, 176, 58, A(3), 15),
      # rule: body copy ALWAYS renders — dropping it at density>=1 left a dead cream strip
      # between the chips row and the footer band (caught by eye, 2026-07-21).
      f'<div class="measure" data-tag="body" data-below="chip:40" data-flex data-last style="position:absolute;top:{snap(1060)}px;left:{M}px;width:{cs(6)}px;font-family:var(--e);font-weight:600;font-size:{RULES["fs"]["body"]}px;line-height:1.35;color:{onfield if sat else "var(--ink2)"};z-index:11">{content["body"]}</div>',
      band or R_footer(content["footer"], onfield if sat else "var(--ink3)"),
    ])

ORBIT_FS, ORBIT_FIT = 24, 0.82        # the type size a sticker is sized for, and how much of its width the label may use

@lru_cache(maxsize=None)
def _display_font(): return ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fonts", "NeutralFace-Bold.otf"), 100)
def word_w(word, fs): return _display_font().getlength(word.upper()) * fs / 100

def archetype_radial_orbit(content, accent, density=0):
    """Radial: focal centre + orbiting stickers. From density 1 the orbit becomes a solid accent
    DISC and the headline moves into a footer band. Without them the cream ground stayed over
    52% of the canvas at every density, so this archetype could never pass its own gate."""
    A = _wheel(accent)
    cx = W//2
    items = content["orbit"]; n = len(items)
    solid = density >= 1
    band_h = 236 if solid else 0
    # rule (2026-12-06): the ORBIT is solved to fit between the top line and the bottom headline.
    top, bot = 56+76+24, H - (band_h+40 if solid else 120+104+24)
    cy = (top+bot)//2
    reach = min((bot-top)//2, W//2-M//2)
    # rule (2026-12-31): the stickers are as big as their longest WORD needs at ORBIT_FS (labels wrap, words do not),
    # as long as neighbours stay apart and the centre keeps its room. "food distribution" used to run out of its circle.
    d0 = 128+density*14
    longest = max(word_w(w, ORBIT_FS) for lab,_ in items for w in re.split(r"\s+|(?<=-)", re.sub("<[^>]+>", " ", lab)) if w)
    while (d0*0.92*ORBIT_FIT < longest and 2*(reach-1.14*(d0+4))-40 >= 320
           and 2*(reach-0.57*(d0+4))*math.sin(math.pi/n) >= 1.03*(d0+4)+16):
        d0 += 4
    d_big = int(d0*1.14)                                       # largest sticker
    r = reach - d_big//2
    focal_d = min(420+density*24, 2*(r-d_big//2) - 40)         # clear of every sticker
    field = (f'<div style="position:absolute;top:{cy-r}px;left:{cx-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;'
             f'background:{accent};border:5px solid var(--ink);box-shadow:10px 10px 0 var(--ink);z-index:1"></div>') if solid else ''
    focal = (f'<div style="position:absolute;top:{cy-focal_d//2}px;left:{cx-focal_d//2}px;width:{focal_d}px;height:{focal_d}px;'
           f'border-radius:50%;background:var(--ink);border:5px solid var(--ink);box-shadow:0 0 0 14px var(--bg),0 0 0 18px var(--ink);'
           f'z-index:8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{focal_d//22}px">'
           f'<span data-tag="kicker" style="font-family:var(--m);font-weight:700;font-size:{RULES["fs"]["meta"]+2}px;letter-spacing:.1em;margin-bottom:10px;white-space:nowrap;text-transform:uppercase;color:{core.on_dark(A(2),20)}">{content["kicker"]}</span>'
           # the circle's usable waist; FIT_JS decides the size inside it
           f'<span class="measure" data-tag="number" data-fit="{int(focal_d*0.76)}" data-fit-h="{int(focal_d*0.36)}" style="font-family:var(--d);font-weight:900;font-size:170px;line-height:.8;letter-spacing:-.04em;white-space:nowrap;color:{core.on_dark(A(2),170)}">{content["number"]}</span>'
           f'<span data-tag="label" style="font-family:var(--d);font-weight:900;font-size:42px;line-height:1;white-space:nowrap;text-transform:uppercase;color:{core.CREAM}">{content["label"]}</span></div>')
    orb = ""
    for i,(lab,ai) in enumerate(items):
        ang = (i/n)*2*math.pi - math.pi/2
        x, y = int(cx+r*math.cos(ang)), int(cy+r*math.sin(ang))
        col = RULES["accents"][ai]
        # rule: orbit stickers alternate scale — identical diameters are the literal
        # "bingo-card uniformity" failure preview.critique flags.
        d = int(d0 * (1.14 if i%2==0 else 0.92))
        spoke = 'stroke-width="5"' if solid else 'stroke-width="2.5" stroke-dasharray="3 10"'
        orb += (f'<svg style="position:absolute;inset:0;width:100%;height:100%;z-index:2;pointer-events:none" xmlns="http://www.w3.org/2000/svg"><line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="#0A0A0A" {spoke}/></svg>'
                f'<div style="position:absolute;top:{y-d//2}px;left:{x-d//2}px;width:{d}px;height:{d}px;border-radius:50%;background:{col};border:4px solid var(--ink);box-shadow:5px 5px 0 var(--ink);z-index:6;display:flex;align-items:center;justify-content:center">'
                f'<span data-tag="orbitlabel" data-fit="{int(d*ORBIT_FIT)}" data-fit-h="{int(d*0.66)}" data-fit-group="orbit" data-fit-min="20" style="width:{int(d*ORBIT_FIT)}px;text-align:center;line-height:1;font-family:var(--d);font-weight:900;font-size:32px;text-transform:uppercase;color:{core.text_on(col)}">{lab}</span></div>')
    # rule (2026-12-06): NO unlabeled corner mass (it read as stray debris). The chips take two
    # opposite corners the circle leaves free, so neither half of the poster is bare.
    low = bot-60 if solid else 210
    return "".join([
      _fill("background:var(--bg)"), R_logo(), R_meta(content["meta"]),
      f'<div style="position:absolute;top:{snap(56)}px;left:0;right:0;text-align:center;z-index:9"><span data-tag="top" style="font-family:var(--s);font-style:italic;font-size:56px;white-space:nowrap;color:var(--ink)">{content["top"]}</span></div>' if len(content["meta"]) <= 17 else
      f'<div style="position:absolute;top:{snap(100)}px;left:{M}px;z-index:9"><span data-tag="top" style="font-family:var(--s);font-style:italic;font-size:56px;white-space:nowrap;color:var(--ink)">{content["top"]}</span></div>',
      field, orb, focal,
      R_chip(content["chips"][0], A(3), M, 200, -4),
      R_chip(content["chips"][1], A(4), 0, low, 4, right=M),
      R_band(band_h, core.INK, content["big"], content["footer"], fs=64, align="center") if solid else
      f'<div class="measure" data-tag="big" style="position:absolute;bottom:{snap(120)}px;left:{M}px;right:{M}px;text-align:center;font-family:var(--d);font-weight:900;font-size:52px;text-transform:uppercase;letter-spacing:-.03em;color:var(--ink);z-index:9;line-height:.95">{content["big"]}</div>'
      + R_footer(content["footer"], align="center"),
    ])

def archetype_giant_type(content, accent, density=0):
    """One giant word fills the frame's full width.
    field: "ink" (default, dark dominant base — the shipped signature) or "cream" (light dominant
    base — for references like DRÖM: giant word as the ONLY major ink mass, cut-paper objects
    scattered on a light ground). Same masses either way; only the base + text colours swap."""
    light = content.get("field","ink") == "cream"
    A = _wheel(accent)
    onfield = "var(--ink)" if light else core.CREAM
    tags = "".join(
        f'<span style="display:inline-block;font-family:var(--m);font-weight:700;font-size:{RULES["fs"]["meta"]+2}px;letter-spacing:.08em;text-transform:uppercase;color:{core.text_on(c)};background:{c};padding:10px 16px;border-radius:8px;margin:0 12px 12px 0;{"border:3px solid var(--ink)" if light else ""}">{t}</span>'
        for t, c in zip(content.get("tags",[])[:3], (A(2),A(3),A(5))))
    leftmass = (f'<div data-tag="mass" style="position:absolute;top:{snap(120)}px;left:{snap(60)}px;width:200px;height:170px;border-radius:16px;transform:rotate(-6deg);background:{A(3)};border:5px solid var(--ink);z-index:1"></div>')
    # the right-hand mass hangs UNDER the word, in the column the tags and body leave free. Fixed
    # at top:360 it sat behind the word's last letters, in the same accent as the word's full stop.
    d = 380 + density*80
    rightmass = (f'<div data-below="title:0.12em" style="position:absolute;top:{snap(700)}px;right:{-60-density*40}px;width:{d}px;height:{d}px;'
               f'border-radius:50%;background:{A(4)};border:5px solid var(--ink);z-index:1"></div>')
    # rule (round 3): the hero word starts below the left mass, clear of the ascenders it paints
    # above a .82 line box. At top:240 the mass clipped the 't' of 'together'.
    title_top = snap(120 + 170 + 88)
    corner, meta_fg = R_corner(A(1), content["meta"]) if density>=2 else ("", onfield)
    n = max(len(content["word"]), 1)
    band = R_band(200, accent, content.get("band",""), content["footer"], fs=52) if density>=1 else ''
    return "".join([
      _fill(f'background:{"var(--bg)" if light else "var(--ink)"}'),
      # (two 3px rings at 27% alpha sat here: they ran through the logo and the hero word and
      #  read as dirt, the catalogued faint-wash defect. Round 3, 2026-12-06: removed.)
      leftmass, rightmass,
      # rule: the size-pair doodles every archetype carries (§9), in the band beside the left mass
      R_doodle("sparkle", 912, 146, 72, A(4), 12, ink=core.outline_of(core.CREAM if light else core.INK)),
      R_doodle("star", 640-density*50, 120, 150+density*30, A(5), -14, ink=core.outline_of(core.CREAM if light else core.INK)),
      corner, R_logo(dark=not light), R_meta(content["meta"], meta_fg),
      # the word is FITTED to the column (data-fit), so a five-letter word is as giant as a nine
      f'<div class="measure" data-tag="title" data-give data-fit="{cs(6)}" data-fit-h="430" style="position:absolute;top:{title_top}px;left:{M}px;white-space:nowrap;font-family:var(--s);font-style:italic;font-size:{min(360, int(cs(6)/n*1.75))}px;line-height:.82;color:{onfield};z-index:6">{content["word"]}<span style="color:{A(2)}">.</span></div>',
      f'<div data-tag="gtags" data-below="title:0.16em" data-flex style="position:absolute;top:{snap(640)}px;left:{M}px;width:{cs(4)}px;z-index:7">{tags}</div>',
      f'<div class="measure" data-tag="body" data-below="gtags:24" data-flex data-last style="position:absolute;top:{snap(760)}px;left:{M}px;width:{cs(4)-30}px;font-family:var(--e);font-weight:600;font-size:{RULES["fs"]["body"]}px;line-height:1.4;color:{"var(--ink2)" if light else core.CREAM};z-index:6">{content["body"]}</div>',
      f'<div class="measure" data-tag="big" data-floor style="position:absolute;bottom:{240 if density>=1 else 110}px;left:{M}px;font-family:var(--d);font-weight:900;font-size:64px;line-height:.92;text-transform:uppercase;letter-spacing:-.03em;color:{"var(--ink)" if light else core.on_dark(A(2),64)};z-index:11">{content["big"]}</div>',
      band or R_footer(content["footer"], onfield),
    ])

def archetype_stacked_zones(content, accent, density=0):
    """Title card, two chips, then a list of colour rows in an ink panel, over a footer band.
    The ROW HEIGHT IS SOLVED from the room that is left: rows were a fixed 92px, so a four-item
    list left a 360px slab of empty colour under it (scale up before filler, §9)."""
    rows = content["rows"]                       # (tag, label, accent_idx)
    n = len(rows); A = _wheel(accent)
    gap, pad = 16, 24
    title_h = 260 if n <= 6 else 200
    # rule (2026-12-31): only the brief's own words are printed. Two stock phrases stood in for missing chips, so a
    # poster for dated drives said "ongoing". No chips, no strip left for them.
    chips = list(content.get("chips") or (content.get("kicker_left"), content.get("kicker_right"))) + [None, None]
    header_top = snap(136); list_top = header_top + title_h + (96 if any(chips) else 40)
    band_h = 190
    room = H - band_h - 40 - list_top
    row_h = min(150, (room - 2*pad - (n-1)*gap)//n)
    list_h = n*row_h + (n-1)*gap + 2*pad
    band_h = H - list_top - list_h - 40          # whatever is left belongs to the band
    pill_x = M + 20 + row_h + 14
    pill_w = M + cs(6) - 20 - pill_x             # inside the panel, 20px clear each side
    # one long label may not shrink the whole list to 22px: past 30 characters the rows wrap instead
    wrap = "normal" if max(len(l) for _, l, _ in rows) > 30 else "nowrap"
    rows_html = ""
    for i,(tag,label,ai) in enumerate(rows):
        y = list_top + pad + i*(row_h+gap)
        tagcol, col = RULES["accents"][(ai+3)%7], RULES["accents"][ai]
        rows_html += (
          f'<div style="position:absolute;top:{y}px;left:{M+20}px;width:{row_h}px;height:{row_h}px;background:{tagcol};'
          f'border-radius:16px;border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;'
          f'font-family:var(--d);font-weight:900;font-size:{int(row_h*.36)}px;color:{core.text_on(tagcol)};z-index:6">{tag}</div>'
          f'<div class="measure" data-tag="row" style="position:absolute;top:{y}px;left:{pill_x}px;width:{pill_w}px;height:{row_h}px;background:{col};'
          f'border-radius:999px;border:4px solid var(--ink);display:flex;align-items:center;padding:0 36px;'
          f'font-family:var(--d);font-weight:900;font-size:{int(row_h*.36)}px;text-transform:uppercase;color:{core.text_on(col)};z-index:6;line-height:1">'
          f'<span data-fit="{int(pill_w)-80}" data-fit-h="{row_h-28}" data-fit-group="rows" data-fit-min="22" style="white-space:{wrap}">{label}</span></div>'
        )
    return "".join([
      _fill("background:var(--bg)"),
      # rule (round 3): the panel is exactly the content width. It was cs(6)+row_h+28, which ran
      # the panel and every pill past the right margin to the canvas edge.
      f'<div data-tag="listpanel" style="position:absolute;top:{list_top}px;left:{M}px;width:{cs(6)}px;height:{list_h}px;background:var(--ink);border-radius:24px;z-index:2"></div>',
      R_logo(), R_meta(content["meta"]),
      f'<div style="position:absolute;top:{header_top}px;left:{M}px;width:{cs(6)}px;height:{title_h}px;background:{accent};border-radius:24px;border:5px solid var(--ink);box-shadow:8px 8px 0 var(--ink);z-index:3;display:flex;align-items:center;padding:0 32px">'
      f'<span class="measure" data-tag="title" data-fit="{int(cs(6)-64-10)}" data-fit-h="{title_h-48}" style="font-family:var(--d);font-weight:900;font-size:110px;line-height:.92;letter-spacing:-.03em;text-transform:uppercase;color:{core.text_on(accent)}">{content["title"]}</span></div>',
      R_doodle("star", cs(6)-40, header_top-50, 110, A(5), -10),
      R_chip(chips[0], A(3), M, list_top-74, -3) if chips[0] else "",
      R_chip(chips[1], A(4), 0, list_top-70, 3, right=M) if chips[1] else "",
      rows_html,
      # the band's colour is DERIVED from the hero's, never equal to it: two big fields of one
      # hue flood the piece, and neither fill nor quadrant numbers can see that.
      R_band(band_h, A(2), content.get("band",""), content["footer"]),
    ])

ARCHETYPES={"number_hero":archetype_number_hero,"radial_orbit":archetype_radial_orbit,"giant_type":archetype_giant_type,"stacked_zones":archetype_stacked_zones}

# What each archetype cannot be built without. Checked BEFORE anything renders: a brief with a
# missing key used to die on a bare KeyError from the middle of an f-string.
REQUIRED = {
  "number_hero":   ("meta", "kicker", "number", "label", "chips", "body", "footer"),
  "giant_type":    ("meta", "word", "big", "body", "footer"),
  "radial_orbit":  ("meta", "top", "kicker", "number", "label", "orbit", "chips", "big", "footer"),
  "stacked_zones": ("meta", "title", "rows", "footer"),
}
OPTIONAL = {
  "number_hero":   ("band", "field"),
  "giant_type":    ("tags", "band", "field"),
  "radial_orbit":  (),
  "stacked_zones": ("chips", "kicker_left", "kicker_right", "band"),     # kicker_left / kicker_right: the older name for the two chips
}
MAY_BE_BLANK = {"meta", "kicker", "label", "body", "big", "footer"}     # "" leaves the line out on purpose; the hero cannot be blank
COUNTS = {"chips": (2, 2), "orbit": (3, 10), "rows": (2, 8)}
FIELDS = {"number_hero": ("cream", "accent"), "giant_type": ("ink", "cream")}

def check_content(archetype, content):
    """Raise ValueError naming everything wrong with a brief, all at once."""
    if archetype not in ARCHETYPES:
        raise ValueError(f"unknown archetype '{archetype}'. Choose from: {', '.join(ARCHETYPES)}")
    bad = [f"missing '{k}'" for k in REQUIRED[archetype]
           if not content.get(k) and not (content.get(k) == "" and k in MAY_BE_BLANK)]
    for k, (lo, hi) in COUNTS.items():
        if k in REQUIRED[archetype] and content.get(k) and not lo <= len(content[k]) <= hi:
            bad.append(f"'{k}' needs {lo if lo == hi else f'{lo} to {hi}'} items, got {len(content[k])}")
    # a field this layout never reads is a phrase that would go missing from the poster without a word
    bad += [f"'{k}' is not used by this layout (it takes {', '.join(REQUIRED[archetype] + OPTIONAL[archetype])})"
            for k in content if k not in REQUIRED[archetype] + OPTIONAL[archetype] and content[k]]
    if archetype == "stacked_zones" and len(content.get("chips") or ()) > 2:
        bad.append(f"'chips' takes up to 2 items, got {len(content['chips'])}")
    f = content.get("field")
    if f and f not in FIELDS.get(archetype, ()):
        bad.append(f"field='{f}' is not one of {FIELDS.get(archetype, ())}")
    if bad:
        raise ValueError(f"{archetype} brief: " + "; ".join(bad))

# TYPE whose loss or escape fails the piece outright. "spilling" by HEIGHT is not in here: a
# tight display line-height always paints taller than its line box.
TEXT_TAGS = {"number","label","body","chip","kicker","title","top","big","band","footer","meta","row","orbitlabel"}

def _dom_issues(dom, overlaps, fits=()):
    out = [f"too big:{f['tag']}" for f in fits if f["over"]]      # fitted type that did not fit even at its smallest
    for kind in ("clipped", "spilling", "off_canvas"):
        for f in dom.get(kind, []):
            if str(f[0]).split(" ")[0] in TEXT_TAGS and not (kind == "spilling" and f[1] == "height"):
                out.append(f"{kind}:{f[0]}")
    return out + [f"overlap:{p}" for p in overlaps]

# ── THE PIPELINE (single call; every stage encoded) ──
async def generate(name, archetype, content, accent_idx=0):
    """Render, gate and self-correct one piece into out/<name>.png; returns the report.
    Holds one browser for every attempt, and reuses an open `B.session()` when there is one."""
    check_content(archetype, content)
    accent = RULES["accents"][accent_idx]
    prof = ARCHETYPE_PROFILES[archetype]
    async with B.session() as sess:
        return await _generate_loop(name, archetype, content, accent, prof, await sess.page(W, H))

async def _attempt(pg, archetype, content, accent, prof, density):
    """One density: render it and judge it. Returns (iteration record, png bytes)."""
    # rule: grain is ALWAYS on for Workflow A output — the 0.06-opacity turbulence overlay is
    # the cheapest encoded depth cue; matte-flat fields were the recurring "flat" eye-catch.
    html = B.page(W, H, "var(--bg)", ARCHETYPES[archetype](content, accent, density), grain=True)
    await pg.set_content(html, wait_until="load")
    await B._settle(pg)                                        # fonts + images, not a blind sleep
    fit = await pg.evaluate(FIT_JS)                            # measured fit, before the shot
    # rule (2026-12-06): Workflow A runs the MEASURED tier too. generate() used to judge
    # only pixel fill/contrast, so a hero number 60px off-canvas came back final_ok=True.
    dom = await rc.measure_dom(pg, W, H, margin=M, bleed_tags=())
    png = await pg.locator(".p").screenshot()
    crit = pv.critique(io.BytesIO(png))
    # rule: the flat-field exemption belongs to one signature (giant_type's dark ink base), not to
    # the whole archetype: field=="cream" has no reason to be flat-exempt (session 5).
    field = content.get("field")
    if field == "accent" or (prof.get("exempt_flat") and field != "cream"):
        crit["issues"] = [(c,m) for c,m in crit["issues"] if c != "flat_dominant"]
    codes = [c for c,_ in crit["issues"]]
    # The gate's own floors are a little stricter than preview's, and a piece that failed only on
    # one of them reported ok=False with an EMPTY issue list and no escalation. Name the reason.
    hard = []
    for bad, code in ((crit["fill"] < prof["fill_min"], "sparse"), (crit["fill"] > RULES["fill_max"], "crammed"),
                      (crit["contrast"] < RULES["contrast_min"], "flat"),
                      (min(crit["quads"].values()) < RULES["quad_min"], "dead_quadrant")):
        if bad:
            hard.append(code)
            if code not in codes:
                codes.append(code)
    dom_issues = _dom_issues(dom, fit["overlaps"], fit["fits"])
    # rule: flat_dominant is part of the PASS/FAIL gate, not only an escalation trigger (session 5)
    # preview's own floors ("sparse" under .32, "uniform") are advisory: each archetype has its own fill floor
    ok = not dom_issues and "flat_dominant" not in codes and not hard     # lost/escaping/colliding TEXT is a hard fail
    return dict(iter=density, density=density, ok=bool(ok), fill=float(crit["fill"]),
                issues=codes+dom_issues, dom_issues=dom_issues, fits=fit["fits"]), png

async def _generate_loop(name, archetype, content, accent, prof, pg):
    report = {"name": name, "archetype": archetype, "iters": []}
    shots, density = {}, 0
    while density not in shots:
        rec, shots[density] = await _attempt(pg, archetype, content, accent, prof, density)
        report["iters"].append(rec)
        if rec["ok"]:
            break
        # ENCODED fix, no hand-editing: density adds mass (bigger hero, band, corner), which answers
        # an empty quadrant and an over-dominant field alike; crammed takes it away. A density that
        # has been tried ends the loop: `crammed` at 0 used to re-render one image to exhaustion.
        if {"sparse","dead_quadrant","flat_dominant"} & set(rec["issues"]) and density < prof["max_density"]:
            density += 1
        elif "crammed" in rec["issues"] and density > 0:
            density -= 1
    # Ship the BEST attempt, not the last one. When nothing passed, the last was simply whatever
    # density the loop ran out on, even if an earlier one had fewer faults.
    best = min(report["iters"], key=lambda r: (not r["ok"], len(r["dom_issues"]), len(r["issues"]), -r["fill"]))
    os.makedirs("out", exist_ok=True)
    report["png"] = f"out/{name}.png"
    with open(report["png"], "wb") as f:
        f.write(shots[best["density"]])
    report.update(final_ok=best["ok"], density=best["density"], issues=best["issues"])
    # STAGE 5: reference-metric drift ADVISORY (targets from RULES["targets"], §7c) — logged on
    # EVERY run so dom_cov/sat/contrast drift is visible per-generation, not only in batch audits.
    # Advisory only: vdr under-reads on flat-vector output (known metric limitation), so this
    # never gates — it informs the looking gate.
    try:
        rmx=rm.analyze(report["png"])
        t=RULES["targets"]
        report["ref_metrics"]={k:round(float(rmx[k]),3) for k in ("dom_cov","mean_sat","contrast","ink","vdr")}
        report["ref_drift"]={k:round(float(rmx[k])-t[tk],3) for k,tk in
                             (("dom_cov","dom_cov"),("mean_sat","sat"),("contrast","contrast"),("ink","ink"))}
    except Exception as e:
        report["ref_metrics_error"]=str(e)
    # STAGE 6: LOOKING GATE is executed by the operator (LLM VIEWS png) — hard requirement, logged
    report["looking_required"]=True
    return report

if __name__=="__main__":
    async def demo():
        content=dict(meta="health · free camps", kicker="we checked",
            number="1.6k", label='people, free.<br>no <span style="font-family:var(--s);font-style:italic;text-transform:none;color:var(--tomato)">questions.</span>',
            chips=["blood pressure, sugar, eyes","run by student volunteers"],
            body="free health checkups in communities that don't get them. organised by teenagers, backed by real doctors.",
            footer="@ngo.aquaterra")
        rep=await generate("ENG_medical","number_hero",content,accent_idx=3)
        import json; print(json.dumps(rep,indent=2))
    asyncio.run(demo())
