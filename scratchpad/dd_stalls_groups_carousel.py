"""DISCO DIWALI 3.0 recap carousels in the DISCO DIWALI FORMAT (user, 2026-11-27: "disco diwali themed").

Two carousels from the Drive folder "Disco Diwali 3.0": THE STALLS (8 slides) and THE PEOPLE (7 slides). The first build used the generic AQ
photo-carousel look (cool tints, AQ wordmark pill); this one uses the format in brain/DISCO_DIWALI.md: ink ground, navy photo grade, gold and
off-white type in NeutralFace, the hand-lettered title lockup and copper mask on the covers, the LIVE badge, string lights, gold dust, film grain,
gold-bordered frames and the lotus-diya plate.

MECHANISM: two slide layouts alternate so the swipe has a pulse.
  BLEED  the photo owns the canvas (navy grade, light scrim), name + one caption line in a bottom band.
  FRAME  the photo sits in a gold border with corner brackets on the lotus-diya plate; same bottom band.
Covers copy the approved "callout" cover: badge, copper mask, lockup as the hero, then the headline and two gold frames.

ADAPTATIONS (CLAUDE.md sec 2 ladder): the format's R1 (ink ground, own palette) is a recorded exception to the AQ house style. R2 (one hero = the
lockup) holds on covers and bends on photo slides, where the photo is the hero, as in the callout and window carousels. Rule 11 (text budget) is why
a photo slide carries one name and one short line. No date, time, price, venue or lineup appears (none was supplied for a recap). The index tag
NN / NN is true by construction. Stall names are read off the signs in the photos.

CONSENT: several people in these photos look like minors and none has a consent record. Check before any public post.

Run: PYTHONIOENCODING=utf-8 python scratchpad/dd_stalls_groups_carousel.py [stalls|groups]  ->  out/dd26_batch/dd_themed/<set>/slide_NN.png (+ sheet)
"""
import asyncio, importlib.util, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
spec = importlib.util.spec_from_file_location("discodiwali", os.path.join(ROOT, "engine", "discodiwali.py"))
dd = importlib.util.module_from_spec(spec); spec.loader.exec_module(dd)
B, GROUND, OFFWHITE, GOLD, GL = dd.B, dd.GROUND, dd.OFFWHITE, dd.GOLD, dd.Poster.GL
OUT = os.path.join(ROOT, "out", "dd26_batch", "dd_themed")
SRC = os.path.join(ROOT, "out", "dd26_batch")
ST = lambda n: os.path.join(SRC, "stage", "dd26_stalls", "src_images", n)
GR = lambda n: os.path.join(SRC, "stage", "dd26_groups", "src_images", n)
RAW = lambda *p: os.path.join(SRC, *p)
W, H = 1080, 1350
LINE = "#E8C063"                                     # the format's lifted gold: a hairline on a dark photo needs the lighter value
ASSET_BBOX = {"title_lockup.png": (265, 315, 1983, 1315), "mask_copper.png": (157, 211, 1563, 1135)}
BRIEF = dict(edition="Masquerade Sangeet Edition", status="Ticket sales open soon")
SOLID = "-webkit-text-stroke:2px {c};"


class Slide:
    def __init__(self):
        self.p = dd.Poster("poster_ref", BRIEF, "feed")
        self.p.parts.clear(); self.p.elements.clear()
        self.P = self.p.parts
        self.frames = []

    # ---- grounds ----------------------------------------------------------------------------------------------------------------
    def photo_ground(self, photo, focus="50% 50%", bright=.92, navy=.34, shade=.86):
        """Full-bleed photo, graded navy, with a heavy bottom shade (the name band) and a light top shade (badge + lights)."""
        self.P.append(f'<div style="position:absolute;inset:0;background:{GROUND}"></div>')
        self.P.append(f'<img data-tag="photo" src="{dd.photo_uri(photo)}" style="position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;'
                      f'object-position:{focus};z-index:1;filter:contrast(1.1) saturate(1.0) brightness({bright})">')
        self.P.append(f'<div data-tag="plate" style="position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,#0A1E7A,#050A33);'
                      f'mix-blend-mode:multiply;opacity:{navy}"></div>')
        self.P.append(f'<div data-tag="plate" style="position:absolute;inset:0;z-index:3;background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,0) 20%,'
                      f'rgba(0,0,0,0) 56%,rgba(0,0,0,{shade * .55:.2f}) 76%,rgba(0,0,0,{shade}) 100%)"></div>')

    def cover_ground(self, photo, focus="50% 50%", bright=.7):
        self.P.append(f'<div style="position:absolute;inset:0;background:{GROUND}"></div>')
        self.P.append(f'<img data-tag="photo" src="{dd.photo_uri(photo)}" style="position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;'
                      f'object-position:{focus};z-index:1;filter:contrast(1.1) saturate(.95) brightness({bright})">')
        self.P.append('<div data-tag="plate" style="position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,#0A1E7A,#050A33);'
                      'mix-blend-mode:multiply;opacity:.5"></div>')
        self.P.append('<div data-tag="plate" style="position:absolute;inset:0;z-index:3;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,'
                      'rgba(0,0,0,0) 28%,rgba(0,0,0,0) 62%,rgba(0,0,0,.6) 100%)"></div>')

    def plate_ground(self):
        """The lotus-diya plate on ink: gold-and-navy corners, black centre (format rule 3)."""
        self.P.append(f'<div style="position:absolute;inset:0;background:{GROUND}"></div>')
        self.p.img("bg_diya_portrait.jpg", 0, 0, W, H, z=1, tag="plate", extra="object-fit:cover;")

    # ---- furniture --------------------------------------------------------------------------------------------------------------
    def lights(self):
        self.p.img("string_lights.png", 160, -53, 1045, z=5, tag="lights")

    def placed(self, name, vx, vy, vw, z, tag, extra=""):
        x0, y0, x1, y1 = ASSET_BBOX[name]
        k = vw / (x1 - x0)
        fw = {"title_lockup.png": 2000, "mask_copper.png": 1680}[name]
        self.p.img(name, round(vx - x0 * k), round(vy - y0 * k), round(fw * k), z=z, tag=tag, extra=extra)
        self.p.box(tag, vx, vy, vw, round((y1 - y0) * k))

    def badge(self, x, y, w=236):
        self.p.img("live_badge.png", x, y, w, z=8, tag="badge"); self.p.box("badge", x, y, w, round(w * 1005 / 1061))

    def mask(self, x, y, w):
        self.placed("mask_copper.png", x, y, w, 6, "mask", "filter:drop-shadow(0 8px 26px rgba(0,0,0,.6));")

    def title(self, x, y, w):
        self.placed("title_lockup.png", x, y, w, 9, "title")

    def text(self, label, html, cx, cy, w, h, css):
        self.p.raw(label, html, cx, cy, w, h, "font-family:var(--d);text-transform:uppercase;" + css, z=12)

    def index(self, i, n):
        self.text("index", f"{i:02d} / {n:02d}", W - 64 - 70, 40, 140, 30,
                  f"font-weight:700;font-size:26px;letter-spacing:.2em;color:{GL};text-shadow:0 2px 12px rgba(0,0,0,.85)")

    def band(self, name, cap):
        """The bottom band: a short gold rule, the name, one caption line (two at most). Centred, NeutralFace, the format's off-white + lifted gold."""
        self.P.append(f'<div data-tag="rule" style="position:absolute;left:{W // 2 - 40}px;top:1100px;width:80px;height:3px;background:{LINE};z-index:12"></div>')
        self.p.box("rule", W // 2 - 40, 1100, 80, 3)
        self.text("name", name, W // 2, 1166, 940, 72,
                  f"font-weight:900;font-size:68px;letter-spacing:.02em;color:{OFFWHITE};{SOLID.format(c=OFFWHITE)}text-shadow:0 3px 18px rgba(0,0,0,.9)")
        self.text("caption", cap, W // 2, 1240, 900, 78,
                  f"font-weight:700;font-size:27px;line-height:1.3;letter-spacing:.12em;text-indent:.12em;color:{GL};white-space:normal;text-align:center;width:900px;"
                  f"text-shadow:0 2px 12px rgba(0,0,0,.9)")

    def frame(self, label, photo, x, y, w, h, focus="50% 50%", bright=1.0, navy=.2, brackets=False):
        self.P.append(
            f'<div data-tag="{label}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border:3px solid {LINE};'
            f'background:#000;z-index:10;overflow:hidden;box-shadow:0 14px 36px rgba(0,0,0,.65)">'
            f'<img src="{dd.photo_uri(photo)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{focus};'
            f'filter:contrast(1.1) saturate(1.05) brightness({bright})">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0A1E7A,#050A33);mix-blend-mode:multiply;opacity:{navy}"></div></div>')
        self.p.box(label, x, y, w, h)
        self.frames.append(label)
        if brackets:       # four L-shaped corners standing off the frame: the format's viewfinder reticle, scaled up to hold a photo
            o, arm, s = 18, 40, []
            for cx, cy, dx, dy in ((x - o, y - o, 1, 1), (x + w + o, y - o, -1, 1), (x - o, y + h + o, 1, -1), (x + w + o, y + h + o, -1, -1)):
                s.append(f'<path d="M{cx + dx * arm} {cy} L{cx} {cy} L{cx} {cy + dy * arm}" fill="none" stroke="{LINE}" stroke-width="3" stroke-linecap="square"/>')
            self.P.append(f'<svg data-tag="brackets" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;z-index:11;pointer-events:none">{"".join(s)}</svg>')

    def finish(self):
        self.p.overlays()
        return B.page(W, H, GROUND, "".join(self.P), grain=False)


# ---- slide builders -----------------------------------------------------------------------------------------------------------
def cover(headline, ground, gfocus, fa, fb, fa_focus="50% 40%", fb_focus="50% 50%"):
    s = Slide()
    s.cover_ground(ground, gfocus)
    s.mask(450, 96, 566); s.badge(64, 70)
    s.title(64, 330, 952)
    s.text("cue", "SWIPE&nbsp;&nbsp;&rarr;", W - 64 - 110, 62, 220, 34,
           f"font-weight:700;font-size:26px;letter-spacing:.24em;color:{GL};text-shadow:0 2px 12px rgba(0,0,0,.8)")
    s.text("headline", headline, W // 2, 948, 940, 96,
           f"font-weight:900;font-size:92px;letter-spacing:.02em;color:{OFFWHITE};{SOLID.format(c=OFFWHITE)}text-shadow:0 4px 20px rgba(0,0,0,.9)")
    s.text("edition", "MASQUERADE SANGEET EDITION", W // 2, 1018, 700, 34,
           f"font-weight:700;font-size:28px;letter-spacing:.2em;text-indent:.2em;color:{GL};text-shadow:0 2px 14px rgba(0,0,0,.9)")
    s.frame("fA", fa, 64, 1070, 440, 210, fa_focus)
    s.frame("fB", fb, 576, 1070, 440, 210, fb_focus, bright=1.12)
    return s


def bleed(i, n, photo, focus, name, cap, bright=.92, navy=.34):
    s = Slide()
    s.photo_ground(photo, focus, bright, navy)
    s.lights(); s.badge(64, 52, 170); s.index(i, n); s.band(name, cap)
    return s


def framed(i, n, photo, focus, name, cap, bright=1.0):
    s = Slide()
    s.plate_ground()
    s.lights(); s.badge(64, 52, 170); s.index(i, n)
    s.frame("photo_frame", photo, 110, 236, 860, 830, focus, bright, brackets=True)
    s.band(name, cap)
    return s


# ---- the two sets ---------------------------------------------------------------------------------------------------------------
def stalls():
    n = 8
    return [
        cover("THE STALLS", RAW("stalls", "artily", "04.jpg"), "50% 45%", ST("gajra.jpg"), ST("unbasic.jpg"), "50% 38%", "50% 45%"),
        bleed(2, n, ST("mod.jpg"), "50% 50%", "Mad Over Donuts", "the sign glowing over a dark counter", bright=1.05, navy=.2),
        framed(3, n, ST("chetan.jpg"), "50% 45%", "Chetan Kala", "crochet flowers and plush toys under a marigold garland"),
        bleed(4, n, ST("unbasic.jpg"), "50% 40%", "Unbasic", "beaded cherries, stars and jellyfish on black cloth", navy=.3),
        framed(5, n, ST("meetcute.jpg"), "50% 50%", "Meet Cute", "noodles, momos and spices lined up in trays"),
        bleed(6, n, ST("diyas.jpg"), "50% 55%", "Bedazzling", "rows of clay diyas beside sheets of gem stickers", navy=.3),
        framed(7, n, ST("eloza.jpg"), "50% 50%", "Eloza", "bracelets and rings on pink and cream trays"),
        bleed(8, n, ST("kulfi.jpg"), "50% 45%", "Bombay Kulfi", "a smile behind the counter", bright=.95, navy=.34),
    ]


def groups():
    n = 7
    return [
        cover("THE PEOPLE", RAW("groups", "dslr", "09.jpg"), "50% 40%", GR("trio.jpg"), GR("hug.jpg"), "50% 30%", "50% 40%"),
        bleed(2, n, GR("pair.jpg"), "50% 40%", "Two of a kind", "leaning in at the Eloza stall", bright=.98),
        framed(3, n, GR("thumbs.jpg"), "50% 55%", "Thumbs up", "under the marigold garlands at Eloza"),
        bleed(4, n, GR("hug.jpg"), "50% 40%", "Mid-laugh", "a hug against the coloured wall", bright=1.0, navy=.3),
        framed(5, n, GR("nandu.jpg"), "50% 55%", "Nandu Jee", "the food stall pair, peace sign up"),
        bleed(6, n, GR("huddle.jpg"), "50% 40%", "Heads together", "over the table, kurtas and stoles on", bright=.98),
        framed(7, n, GR("backs.jpg"), "50% 60%", "Under the lights", "backs to the camera, red, teal and pink kurtas"),
    ]


async def render_set(name, slides):
    out = os.path.join(OUT, name); os.makedirs(out, exist_ok=True)
    async with B.session():
        for i, s in enumerate(slides, 1):
            html = s.finish()
            labels = {e[0] for e in s.p.elements}
            pairs = [("title", "mask"), ("mask", "badge"), ("title", "badge"), ("cue", "mask"), ("cue", "badge")]
            for a in s.frames:
                for b in s.frames:
                    if a < b:
                        pairs.append((a, b))
            ignore = [pr for pr in pairs if pr[0] in labels and pr[1] in labels]
            text_pairs = [(lab, OFFWHITE, GROUND, 27, True) for lab in ("name", "headline") if lab in labels]
            await B.render(html, os.path.join(out, f"slide_{i:02d}.png"), W, H, elements=s.p.elements, collision_ignore=ignore, text_pairs=text_pairs,
                           bleed_tags=("title", "plate", "sparkles", "grain", "mask", "photo", "lights"),
                           crop_tags=("plate", "sparkles", "grain", "photo", "mask", "lights") + tuple(s.frames), page_bg=GROUND)
    from PIL import Image
    n = len(slides)
    ims = [Image.open(os.path.join(out, f"slide_{i:02d}.png")).convert("RGB").resize((360, 450)) for i in range(1, n + 1)]
    cols = 4; rows = (n + cols - 1) // cols
    sh = Image.new("RGB", (cols * 366, rows * 456), (40, 40, 40))
    for i, im in enumerate(ims):
        sh.paste(im, ((i % cols) * 366, (i // cols) * 456))
    sh.save(os.path.join(out, "sheet.jpg"), quality=88)
    print(f"{name} done ->", out)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    async def main():
        if which in ("all", "stalls"):
            await render_set("stalls", stalls())
        if which in ("all", "groups"):
            await render_set("groups", groups())
    asyncio.run(main())
