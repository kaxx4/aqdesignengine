"""Edge ROUGHEN for Starry Night elements (owner, 2026-11-30).

The owner re-exported my bento elements with "a slight texture added", and it is what makes the
set feel alive. Measured against the originals, that texture is NOT grain laid over the art: every
colour EDGE is jittered (outer silhouette AND the seams between faces, ribbons and bows), while
each flat fill stays flat. That is a displacement: each pixel samples its colour from a nearby
point given by a smooth random field.
Use the owner's textured exports where they exist (engine/assets/starry_night/kit/); use this only
for a new element that has no owner export yet, so it matches the set.

    rough(img, amp=0.007, feat=0.006, seed=0)
amp  = max shift as a fraction of the image's longer side (tuned by eye against the owner's gift: ~9px on 784)
feat = noise feature size, same unit (fine and spiky: ~2px on 784, never a soft wobble)."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates


def _field(h, w, sigma, rng):
    f = gaussian_filter(rng.standard_normal((h, w)), sigma)
    return np.clip(f / (f.std() + 1e-9), -2.5, 2.5) / 2.5      # std-normalised: max() left most of it near zero


def rough(img, amp=0.011, feat=0.0022, seed=0):
    im = img.convert("RGBA"); w, h = im.size; L = max(w, h)
    pad = int(amp * L * 2) + 2                                   # room so the edge can grow outward
    a = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.float32); a[pad:pad + h, pad:pad + w] = np.asarray(im, np.float32)
    H, W = a.shape[:2]; rng = np.random.default_rng(seed); sig = max(.6, feat * L)
    # two octaves: a fine nibble on a slightly larger wobble, like the owner's brush edge
    dx = (_field(H, W, sig, rng) * .7 + _field(H, W, sig * 3, rng) * .3) * amp * L
    dy = (_field(H, W, sig, rng) * .7 + _field(H, W, sig * 3, rng) * .3) * amp * L
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    out = np.stack([map_coordinates(a[..., c], [yy + dy, xx + dx], order=0, mode="constant") for c in range(4)], -1)
    res = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
    bb = res.getchannel("A").getbbox()
    return res.crop(bb) if bb else res


if __name__ == "__main__":
    import sys
    rough(Image.open(sys.argv[1]), *(float(v) for v in sys.argv[3:5])).save(sys.argv[2])
