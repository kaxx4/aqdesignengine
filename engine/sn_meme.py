"""STARRY NIGHT MEME TEMPLATES (owner-directed, 2026-12-17).

TEMPLATE 1: the perforated stamp (photo in a cream stamp + paperclip, caption on a fade at the photo's foot, title, gift pile,
footer pill). Scripts: scratchpad cap_post(); not yet ported here.

TEMPLATE 2 (this module): the meme IS the poster.
  * the photo runs edge to edge and top to bottom (cover-cropped, sharpened), so the sides touch the post
  * the caption is typed straight on the photo in NeutralFace bold, white, with a hard ink outline: no panel, no blur, no band
  * NO lights garland (owner, 2026-12-18: only the logo and the pill): the small Starry Night title sits above the footer pill, the footer pill stays; lights=True brings the garland back
  * everything else is dropped (no gift pile, no stamp, no stars)
  * the owner's noise/glitch difference layer is OFF by default here: on a photo it draws dark streak lines the owner rejected
    (pass noise=True to bring it back)
Usage:
    import sn_meme; sn_meme.render_template2("photo.png", ["LINE ONE", "LINE TWO"], top=700, out="out/x.png")
The photo should already be clean of its old caption; the template only crops and lays type."""
import asyncio, os, re, tempfile
from PIL import Image, ImageFilter
import sn_poster as sn

W_, H_ = sn.SIZES["feed"]


def prep_photo(src, dst, crop=None, sharpen=True):
    """Cover-crop `src` to 1080x1350 (centred), optionally trimming a source border first, and sharpen the upscale."""
    im = Image.open(src).convert("RGB")
    if crop:
        im = im.crop(crop)
    w, h = im.size
    k = max(W_ / w, H_ / h)
    im = im.resize((round(w * k), round(h * k)), Image.LANCZOS)
    if sharpen:
        im = im.filter(ImageFilter.UnsharpMask(2, 90, 2))
    l = (im.width - W_) // 2
    im.crop((l, 0, l + W_, H_)).save(dst)
    return dst


def template2(photo_png, rows, top, size=72, fade=True, lights=False, title_top=False, extra=""):
    """HTML body for template 2. `photo_png` is the 1080x1350 file from prep_photo; `rows` are the caption lines (UPPERCASE)."""
    ph = f'<img src="file:///{photo_png}" style="position:absolute;left:0;top:0;width:{W_}px;height:{H_}px;z-index:0">'
    if fade:    # only a foot fade so the small title and the pill read; nothing behind the caption
        ph += (f'<div style="position:absolute;left:0;top:960px;width:{W_}px;height:390px;z-index:1;'
               f'background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.6) 70%,rgba(0,0,0,.7))"></div>')
    txt = "".join(f'<div style="font-family:NF;font-weight:700;font-size:{size}px;letter-spacing:{sn.TRACK};line-height:1.12;color:#fff;'
                  f'text-align:center;white-space:nowrap;-webkit-text-stroke:8px #000;paint-order:stroke fill">{r}</div>' for r in rows)
    cap = f'<div style="position:absolute;left:0;width:{W_}px;top:{top}px;z-index:12">{txt}</div>'
    return "".join([ph, (sn.lights_top(W_, center=False) if lights else ""), cap, extra, (sn.title(dy=-31, k=.2, z=14) if title_top else sn.title(dy=1055 - 71, k=.24, z=14)), sn.footer_strip(H_, W_, bottom=12)])


def render_template2(photo, rows, top, out, size=72, crop=None, noise=False, lights=False, title_top=False, extra="", fade=True, prepped=False):
    tmp = photo if prepped else os.path.join(tempfile.mkdtemp(), "p.png")
    if not prepped:
        prep_photo(photo, tmp, crop)
    body = template2(tmp.replace("\\", "/"), rows, top, size, fade=fade, lights=lights, title_top=title_top, extra=extra)
    name = "_t2_" + os.path.basename(out)
    sn.KINDS[name] = lambda: (W_, H_, body)
    orig = sn.page
    if not noise:
        sn.page = lambda Wd, Ht, b: re.sub(r'<img[^>]*diff_layer[^>]*>', '', orig(Wd, Ht, b))
    try:
        d = os.path.dirname(os.path.abspath(out)); os.makedirs(d, exist_ok=True)
        asyncio.run(sn.render([name], out_dir=d, scale=1))
        os.replace(os.path.join(d, name + ".png"), out)
    finally:
        sn.page = orig
        del sn.KINDS[name]


# ── the EYE TEST layout (inspo: a cream "eye test" post, banana swapped for any cut-out) ────────────────────
ANSWER_COLOURS = {"BLUE": "#3DA9FC", "YELLOW": "#FFC700", "RED": "#E2303F", "GREEN": "#00E5A0", "PINK": "#FF4D8C", "PURPLE": "#7E5BFF", "TOMATO": "#FF4D2E"}


def eye_test(cutout_png, answers, title="EYE TEST", cut_h=600, light=False, big=None):
    """Black Starry Night ground, stars, small title lockup on top, big headline, a cut-out hero, then colour-coded answer rows
    (a solid colour block with the colour word, then the verdict). `answers` = [(COLOUR WORD, text), ...]; the block takes the
    brand accent for the word and ink or white type by measured contrast. Footer pill kept. No lights, no noise layer."""
    import core
    from PIL import Image
    big = light if big is None else big   # the larger headline/answer sizes (the white edition started them)
    eina = "file:///" + os.path.join(sn.FONTS, "Eina01-Regular.ttf").replace("\\", "/")
    einab = "file:///" + os.path.join(sn.FONTS, "Eina02-SemiBold.ttf").replace("\\", "/")
    css = (f"<style>@font-face{{font-family:'EN';src:url('{eina}');font-weight:400}}"
           f"@font-face{{font-family:'EN';src:url('{einab}');font-weight:700}}</style>")
    w, h = Image.open(cutout_png).size
    cw = round(cut_h * w / h)
    hero_top = 318 if not big else 312
    fg = "#0A0A0A" if light else "#fff"
    hero = (f'<img src="file:///{cutout_png}" style="position:absolute;left:{(W_-cw)//2}px;top:{hero_top}px;width:{cw}px;height:{cut_h}px;z-index:5;'
            f'filter:drop-shadow(0 10px 30px rgba(0,0,0,.6))">')
    head = (f'<div style="position:absolute;left:0;width:{W_}px;top:{214 if big else 196}px;text-align:center;z-index:6;font-family:NF;font-weight:700;font-size:{84 if big else 112}px;'
            f'letter-spacing:{sn.TRACK};line-height:1;color:{fg}">{title}</div>')
    rows = ""
    for i, (word, text) in enumerate(answers):
        fill = ANSWER_COLOURS[word]
        ink = core.text_on(fill)
        rows += (f'<div style="display:flex;align-items:center;gap:22px;margin-top:{0 if i == 0 else (16 if big else 12)}px">'
                 f'<div style="font-family:NF;font-weight:400;font-size:{50 if big else 40}px;letter-spacing:{sn.TRACK};line-height:1;color:{ink};background:{fill};padding:12px 22px 9px;white-space:nowrap">{word}:</div>'
                 f'<div style="font-family:EN;font-weight:400;font-size:{46 if big else 36}px;line-height:1.1;color:{fg};white-space:nowrap">{text}</div></div>')
    block = f'<div style="position:absolute;left:{80 if big else 96}px;top:{hero_top + cut_h + (22 if big else 26)}px;z-index:6">{rows}</div>'
    ground = plate = stars = ""
    if light:   # white ground (owner, 2026-12-18); the title lockup is white, so it rides on an ink plate
        ground = f'<div style="position:absolute;inset:0;background:#fff;z-index:0"></div>'
        plate = f'<div style="position:absolute;left:{W_//2-150}px;top:26px;width:300px;height:166px;background:#0A0A0A;border-radius:30px;z-index:13"></div>'
    else:
        stars = sn.stars(W_, H_)
    return "".join([css, ground, stars, plate, sn.title(dy=-31, k=.2, z=14), head, hero, block, sn.footer_strip(H_, W_, bottom=12)])


def render_eye_test(cutout, answers, out, title="EYE TEST", noise=False, light=False, big=None, cut_h=600):
    body = eye_test(cutout.replace("\\", "/"), answers, title, cut_h=cut_h, light=light, big=big)
    name = "_eye_" + os.path.basename(out)
    sn.KINDS[name] = lambda: (W_, H_, body)
    orig = sn.page
    if not noise:
        sn.page = lambda Wd, Ht, b: re.sub(r'<img[^>]*diff_layer[^>]*>', '', orig(Wd, Ht, b))
    try:
        d = os.path.dirname(os.path.abspath(out)); os.makedirs(d, exist_ok=True)
        asyncio.run(sn.render([name], out_dir=d, scale=1))
        os.replace(os.path.join(d, name + ".png"), out)
    finally:
        sn.page = orig
        del sn.KINDS[name]


# ── TEMPLATE 2, CUT-OUT EDITION: a meme whose subject has a plain ground becomes a cut-out on the black Starry Night sky ──────
def cutout_meme(cutout_png, rows, top, hero_top=225, hero_w=1040, size=84):
    """Black ground + stars, small title at the top, the cut-out as large as the frame allows (sides near the edges), the caption
    typed straight over it in NeutralFace bold (white, ink outline), footer pill. No lights, no noise layer."""
    from PIL import Image
    w, h = Image.open(cutout_png).size
    hh = round(hero_w * h / w)
    hero = (f'<img src="file:///{cutout_png}" style="position:absolute;left:{(W_-hero_w)//2}px;top:{hero_top}px;width:{hero_w}px;height:{hh}px;z-index:5">')
    txt = "".join(f'<div style="font-family:NF;font-weight:700;font-size:{size}px;letter-spacing:{sn.TRACK};line-height:1.1;color:#fff;text-align:center;'
                  f'white-space:nowrap;-webkit-text-stroke:9px #000;paint-order:stroke fill">{r}</div>' for r in rows)
    cap = f'<div style="position:absolute;left:0;width:{W_}px;top:{top}px;z-index:12">{txt}</div>'
    return "".join([sn.stars(W_, H_), sn.title(dy=-31, k=.2, z=14), hero, cap, sn.footer_strip(H_, W_, bottom=12)])


def render_cutout_meme(cutout, rows, top, out, noise=False, **kw):
    body = cutout_meme(cutout.replace("\\", "/"), rows, top, **kw)
    name = "_cut_" + os.path.basename(out)
    sn.KINDS[name] = lambda: (W_, H_, body)
    orig = sn.page
    if not noise:
        sn.page = lambda Wd, Ht, b: re.sub(r'<img[^>]*diff_layer[^>]*>', '', orig(Wd, Ht, b))
    try:
        d = os.path.dirname(os.path.abspath(out)); os.makedirs(d, exist_ok=True)
        asyncio.run(sn.render([name], out_dir=d, scale=1))
        os.replace(os.path.join(d, name + ".png"), out)
    finally:
        sn.page = orig
        del sn.KINDS[name]


def render_body(body, out, noise=False):
    """Render any hand-built body (1080x1350) through the Starry Night page, noise layer off unless asked."""
    name = "_body_" + os.path.basename(out)
    sn.KINDS[name] = lambda: (W_, H_, body)
    orig = sn.page
    if not noise:
        sn.page = lambda Wd, Ht, b: re.sub(r'<img[^>]*diff_layer[^>]*>', '', orig(Wd, Ht, b))
    try:
        d = os.path.dirname(os.path.abspath(out)); os.makedirs(d, exist_ok=True)
        asyncio.run(sn.render([name], out_dir=d, scale=1))
        os.replace(os.path.join(d, name + ".png"), out)
    finally:
        sn.page = orig
        del sn.KINDS[name]


# ---------------------------------------------------------------------------
# THE MEME FONT (owner, 2026-12-20): "use this font ... next time I ask for the special meme
# font, use this". Traced from the owner's specimen sheet (engine/assets/meme_font/specimen.webp)
# into engine/assets/meme_font/MemeFont.ttf by engine/meme_font_build.py. Lowercase only (capitals
# map onto the same glyphs), digits, ' . , - . White fill with a heavy black outline, typed straight
# on the picture. No ? ! : ; (not on the sheet): reword or ask the owner for the glyph.
# ---------------------------------------------------------------------------
def meme_font_css():
    import base64
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "meme_font", "MemeFont.ttf")
    b = base64.b64encode(open(p, "rb").read()).decode()
    return "@font-face{font-family:MF;src:url(data:font/ttf;base64," + b + ")}"

def meme_lines(lines, top, size=150, gap=1.12, stroke=11, x=540, w=None):
    """Centred meme-font caption, one div per line. Returns html for template2(extra=...)."""
    out = "<style>" + meme_font_css() + "</style>"
    for i, t in enumerate(lines):
        out += (f'<div style="position:absolute;left:{x}px;top:{top + round(i * size * gap)}px;'
                f'transform:translateX(-50%);z-index:12;font-family:MF;font-size:{size}px;line-height:1;'
                f'color:#fff;-webkit-text-stroke:{stroke}px #000;paint-order:stroke fill;letter-spacing:-0.03em;white-space:nowrap">{t}</div>')
    return out
