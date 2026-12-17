"""STARRY NIGHT MEME TEMPLATES (owner-directed, 2026-12-17).

TEMPLATE 1: the perforated stamp (photo in a cream stamp + paperclip, caption on a fade at the photo's foot, title, gift pile,
footer pill). Scripts: scratchpad cap_post(); not yet ported here.

TEMPLATE 2 (this module): the meme IS the poster.
  * the photo runs edge to edge and top to bottom (cover-cropped, sharpened), so the sides touch the post
  * the caption is typed straight on the photo in NeutralFace bold, white, with a hard ink outline: no panel, no blur, no band
  * the lights garland stays in the top corners, the small Starry Night title sits above the footer pill, the footer pill stays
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


def template2(photo_png, rows, top, size=72, fade=True):
    """HTML body for template 2. `photo_png` is the 1080x1350 file from prep_photo; `rows` are the caption lines (UPPERCASE)."""
    ph = f'<img src="file:///{photo_png}" style="position:absolute;left:0;top:0;width:{W_}px;height:{H_}px;z-index:0">'
    if fade:    # only a foot fade so the small title and the pill read; nothing behind the caption
        ph += (f'<div style="position:absolute;left:0;top:960px;width:{W_}px;height:390px;z-index:1;'
               f'background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.6) 70%,rgba(0,0,0,.7))"></div>')
    txt = "".join(f'<div style="font-family:NF;font-weight:700;font-size:{size}px;letter-spacing:{sn.TRACK};line-height:1.12;color:#fff;'
                  f'text-align:center;white-space:nowrap;-webkit-text-stroke:8px #000;paint-order:stroke fill">{r}</div>' for r in rows)
    cap = f'<div style="position:absolute;left:0;width:{W_}px;top:{top}px;z-index:12">{txt}</div>'
    return "".join([ph, sn.lights_top(W_, center=False), cap, sn.title(dy=1055 - 71, k=.24, z=14), sn.footer_strip(H_, W_, bottom=12)])


def render_template2(photo, rows, top, out, size=72, crop=None, noise=False):
    tmp = os.path.join(tempfile.mkdtemp(), "p.png")
    prep_photo(photo, tmp, crop)
    body = template2(tmp.replace("\\", "/"), rows, top, size)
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
