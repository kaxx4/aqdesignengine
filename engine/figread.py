"""figread — read a Figma .fig file without Figma: node tree, text, colours, fonts, images.

A .fig is a ZIP: canvas.fig (the document), meta.json, thumbnail.png and images/<sha1> (the
raster assets, which are almost all of the file's weight). canvas.fig is "fig-kiwi": an 8-byte
magic, a uint32 version, then length-prefixed chunks — chunk 1 is a Kiwi BINARY SCHEMA, chunk 2
the document encoded against it; each chunk is raw-deflate or (newer files) zstd. Kiwi is simple
enough to decode in ~80 lines, and the schema travels inside the file, so a format change in
Figma changes the schema, not this code.

    python engine/figread.py parse  FILE.fig OUT.json     # once; slow on a big file (minutes)
    python engine/figread.py outline OUT.json             # pages, top-level frames, sizes
    python engine/figread.py text    OUT.json [--frame NAME]  # every text run, reading order
    python engine/figread.py style   OUT.json             # fonts, solid colours by area
    python engine/figread.py image   FILE.fig HASH OUTDIR # pull ONE embedded image out
    python engine/figread.py frames  FILE.fig OUTDIR      # just the zip's thumbnail + meta

It never extracts the whole archive: the images are GBs. Hashes in the JSON are the zip's
images/<hash> names, so any image a frame uses can be fetched on demand.
"""
import json, os, struct, sys, zipfile, zlib
from collections import Counter, defaultdict

NATIVE = ["bool", "byte", "int", "uint", "float", "string", "int64", "uint64"]


class Buf:
    def __init__(self, b):
        self.b, self.i = b, 0

    def byte(self):
        v = self.b[self.i]; self.i += 1; return v

    def uint(self):
        r = s = 0
        while True:
            c = self.b[self.i]; self.i += 1
            r |= (c & 127) << s; s += 7
            if c < 128:
                return r

    def int(self):
        v = self.uint()
        return ~(v >> 1) if v & 1 else v >> 1

    def uint64(self):
        # Kiwi caps a 64-bit varint at 9 bytes and takes the 9th byte WHOLE (8 bits, no
        # continuation flag). Reading it as unbounded LEB128 over-reads by up to two bytes and
        # every field after it is misaligned — found the hard way on a stroke seed.
        r = s = 0
        while True:
            c = self.b[self.i]; self.i += 1
            if s >= 56:
                return r | (c << s)
            r |= (c & 127) << s; s += 7
            if c < 128:
                return r

    def int64(self):
        v = self.uint64()
        return ~(v >> 1) if v & 1 else v >> 1

    def float(self):
        b = self.b
        if b[self.i] == 0:
            self.i += 1; return 0.0
        bits = struct.unpack_from("<I", b, self.i)[0]; self.i += 4
        bits = ((bits << 23) | (bits >> 9)) & 0xFFFFFFFF
        return struct.unpack("<f", struct.pack("<I", bits))[0]

    def string(self):
        j = self.b.index(0, self.i)
        s = bytes(self.b[self.i:j]).decode("utf-8", "replace"); self.i = j + 1
        return s


def _decompress(chunk):
    if chunk[:4] == b"\x28\xb5\x2f\xfd":
        try:
            import zstandard
        except ImportError:
            raise SystemExit("this .fig uses zstd: pip install zstandard")
        return zstandard.ZstdDecompressor().decompressobj().decompress(chunk)
    return zlib.decompress(chunk, -15)


def read_canvas(raw):
    if raw[:8] != b"fig-kiwi":
        raise ValueError("not a fig-kiwi canvas")
    pos, chunks = 12, []
    while pos + 4 <= len(raw):
        n = struct.unpack_from("<I", raw, pos)[0]; pos += 4
        chunks.append(raw[pos:pos + n]); pos += n
    schema = Buf(_decompress(chunks[0]))
    defs = []
    for _ in range(schema.uint()):
        name = schema.string(); kind = schema.byte(); fields = []
        for _ in range(schema.uint()):
            fname = schema.string(); t = schema.int(); arr = schema.byte(); val = schema.uint()
            fields.append((fname, NATIVE[~t] if t < 0 else t, bool(arr), val))
        defs.append((name, kind, fields))
    root = next(i for i, d in enumerate(defs) if d[0] == "Message")
    return defs, root, Buf(_decompress(chunks[1]))


def _value(defs, t, buf):
    if isinstance(t, str):
        return (buf.byte() != 0 if t == "bool" else buf.byte() if t == "byte" else buf.int() if t == "int"
                else buf.uint() if t == "uint" else buf.int64() if t == "int64" else buf.uint64() if t == "uint64"
                else buf.float() if t == "float" else buf.string())
    name, kind, fields = defs[t]
    if kind == 0:                                   # enum
        v = buf.uint()
        return next((f[0] for f in fields if f[3] == v), v)
    if kind == 1:                                   # struct
        return {f[0]: _field(defs, f, buf) for f in fields}
    out = {}                                        # message
    while True:
        fid = buf.uint()
        if fid == 0:
            return out
        f = next(f for f in fields if f[3] == fid)
        out[f[0]] = _field(defs, f, buf)


def _field(defs, f, buf):
    _, t, arr, _ = f
    if not arr:
        return _value(defs, t, buf)
    n = buf.uint()
    if t == "byte":
        v = bytes(buf.b[buf.i:buf.i + n]); buf.i += n; return v
    return [_value(defs, t, buf) for _ in range(n)]


def _hex(c):
    return "#%02X%02X%02X" % tuple(round(max(0, min(1, c.get(k, 0))) * 255) for k in "rgb")


def _guid(g):
    return f"{g['sessionID']}:{g['localID']}" if g else None


def parse(path):
    z = zipfile.ZipFile(path)
    meta = json.loads(z.read("meta.json"))
    defs, root, buf = read_canvas(z.read("canvas.fig"))
    msg = _value(defs, root, buf)
    nodes = []
    for n in msg.get("nodeChanges", []):
        fills = [dict(type=p.get("type"), color=_hex(p["color"]) if p.get("color") else None,
                      opacity=p.get("opacity", 1), visible=p.get("visible", True),
                      image=(p.get("image") or {}).get("hash", b"").hex() or None)
                 for p in n.get("fillPaints", [])]
        strokes = [_hex(p["color"]) for p in n.get("strokePaints", []) if p.get("color")]
        t = n.get("transform") or {}
        nodes.append(dict(
            id=_guid(n.get("guid")), parent=_guid((n.get("parentIndex") or {}).get("guid")),
            pos=(n.get("parentIndex") or {}).get("position"), type=n.get("type"), name=n.get("name"),
            w=(n.get("size") or {}).get("x"), h=(n.get("size") or {}).get("y"),
            x=t.get("m02"), y=t.get("m12"), text=(n.get("textData") or {}).get("characters"),
            font=(n.get("fontName") or {}).get("family"), style=(n.get("fontName") or {}).get("style"),
            fsize=n.get("fontSize"), fills=fills, strokes=strokes, radius=n.get("cornerRadius"),
            visible=n.get("visible", True), opacity=n.get("opacity", 1),
            layout=n.get("stackMode"), gap=n.get("stackSpacing"),
            effects=[e.get("type") for e in n.get("effects", [])]))
    return dict(meta=meta, nodes=nodes)


def tree(doc):
    kids = defaultdict(list)
    by = {n["id"]: n for n in doc["nodes"]}
    for n in doc["nodes"]:
        kids[n["parent"]].append(n)
    for k in kids.values():
        k.sort(key=lambda n: n["pos"] or "")
    return by, kids


def pages(doc):
    by, kids = tree(doc)
    return [(c, kids[c["id"]]) for d in doc["nodes"] if d["type"] == "DOCUMENT" for c in kids[d["id"]]
            if c["type"] == "CANVAS"], kids


def descend(kids, n):
    for c in kids.get(n["id"], []):
        yield c
        yield from descend(kids, c)


def _runs(kids, n, x=0, y=0):
    """(abs_y, abs_x, node) for every VISIBLE text at or under n. x/y in a .fig are parent-relative, and hiding a
    frame hides its children. (Rotated/scaled parents: translation only.)"""
    if not n["visible"]:
        return
    x, y = x + (n["x"] or 0), y + (n["y"] or 0)
    if n["type"] == "TEXT" and n["text"]:
        yield y, x, n
    for c in kids.get(n["id"], []):
        yield from _runs(kids, c, x, y)


def outline(doc, limit=40):
    pgs, kids = pages(doc)
    for p, tops in pgs:
        print(f"PAGE {p['name']!r}: {len(tops)} top-level nodes")
        for n in tops[:limit]:
            tx = sum(1 for d in descend(kids, n) if d["type"] == "TEXT")
            print(f"  {n['type']:10} {str(n['name'])[:44]:44} {n['w'] and int(n['w'])}x{n['h'] and int(n['h'])}"
                  f" at ({n['x'] and int(n['x'])},{n['y'] and int(n['y'])})  text-runs={tx}")
        if len(tops) > limit:
            print(f"  ... {len(tops) - limit} more")


def texts(doc, frame=None):
    pgs, kids = pages(doc)
    for p, tops in pgs:
        for n in tops:
            if frame and frame.lower() not in str(n["name"]).lower():
                continue
            runs = [d for _, _, d in sorted(_runs(kids, n), key=lambda r: (round(r[0] / 40), r[1]))]
            if runs:
                print(f"\n## {p['name']} / {n['name']}  ({n['type']}, {n['w'] and int(n['w'])}x{n['h'] and int(n['h'])})")
                for d in runs:
                    print("  " + " ".join(d["text"].split()))


def style(doc):
    fonts, cols = Counter(), Counter()
    for n in doc["nodes"]:
        if n["type"] == "TEXT" and n["font"]:
            fonts[(n["font"], n["style"])] += len(n["text"] or "")
        if n["type"] in ("FRAME", "RECTANGLE", "ROUNDED_RECTANGLE", "ELLIPSE") and n["w"]:
            for f in n["fills"]:
                if f["type"] == "SOLID" and f["visible"] and f["color"]:
                    cols[f["color"]] += int(n["w"] * n["h"] * f["opacity"])
    print("FONTS (by characters of text):")
    for (f, s), c in fonts.most_common(12):
        print(f"  {c:7} {f} / {s}")
    tot = sum(cols.values()) or 1
    print("SOLID COLOURS (by painted area, nested overlap counts twice):")
    for c, a in cols.most_common(16):
        print(f"  {c}  {100 * a / tot:5.1f}%")


def image(path, h, outdir):
    z = zipfile.ZipFile(path)
    os.makedirs(outdir, exist_ok=True)
    data = z.read("images/" + h)
    ext = "png" if data[:4] == b"\x89PNG" else "jpg" if data[:2] == b"\xff\xd8" else "webp" if data[8:12] == b"WEBP" else "bin"
    p = os.path.join(outdir, f"{h[:12]}.{ext}")
    open(p, "wb").write(data); print(p, len(data) // 1024, "KB")


def sheets(path, jpath, outdir, pages=None, per=20, cols=5):
    """Contact sheets of the raster images a .fig actually USES, so a model can look at them.

    Near-identical images (8x8 average-hash within 3 bits) collapse to one cell with a duplicate
    count; every cell is labelled #n, and the manifest says which pages and top-level frames use
    it. Reads only the images the node tree references (a .fig often carries 2x that). Slow on
    big files — each image is decoded once — so run it in the background."""
    import io
    from PIL import Image, ImageDraw
    Image.MAX_IMAGE_PIXELS = None
    doc = json.load(open(jpath, encoding="utf-8"))
    pgs, kids = globals()["pages"](doc)
    use = {}
    for p, tops in pgs:
        if pages and p["name"] not in pages:
            continue
        for n in tops:
            for d in [n] + list(descend(kids, n)):
                for fl in d["fills"]:
                    if fl.get("image"):
                        u = use.setdefault(fl["image"], {"pages": set(), "frames": []})
                        u["pages"].add(p["name"])
                        if n["name"] not in u["frames"] and len(u["frames"]) < 3:
                            u["frames"].append(n["name"])
    z = zipfile.ZipFile(path)
    items, seen = [], []
    for k, (h, u) in enumerate(use.items()):
        try:
            im = Image.open(io.BytesIO(z.read("images/" + h)))
            w, hh = im.size
            if im.format == "JPEG":
                im.draft("RGB", (256, 256))
            im = im.convert("RGBA")
            bg = Image.new("RGBA", im.size, (235, 235, 235, 255)); bg.alpha_composite(im); im = bg.convert("RGB")
            im.thumbnail((230, 230))
            g = im.convert("L").resize((8, 8)); px = list(g.getdata()); m = sum(px) / 64
            bits = [1 if v > m else 0 for v in px]
        except Exception:
            continue
        dup = next((s for s in seen if sum(a != b for a, b in zip(s["bits"], bits)) <= 3), None)
        if dup:
            dup["dupes"] += 1; continue
        it = dict(hash=h, w=w, h=hh, pages=sorted(u["pages"]), frames=u["frames"], dupes=0, bits=bits, im=im)
        seen.append(it); items.append(it)
        if k % 100 == 0:
            print(k, "/", len(use), "unique so far", len(items), flush=True)
    os.makedirs(outdir, exist_ok=True)
    man = []
    for s in range(0, len(items), per):
        chunk = items[s:s + per]
        rows = (len(chunk) + cols - 1) // cols
        sh = Image.new("RGB", (cols * 240, rows * 262), (255, 255, 255)); dr = ImageDraw.Draw(sh)
        for j, it in enumerate(chunk):
            x, y = (j % cols) * 240, (j // cols) * 262
            sh.paste(it["im"], (x + 5 + (230 - it["im"].width) // 2, y + 3))
            dr.text((x + 6, y + 240), f"#{s + j + 1}  {it['w']}x{it['h']}", fill=(0, 0, 0))
        fn = f"sheet_{s // per + 1:03d}.jpg"; sh.save(os.path.join(outdir, fn), quality=82)
        man.append(dict(file=fn, items=[dict(n=s + j + 1, hash=it["hash"], w=it["w"], h=it["h"], pages=it["pages"],
                                              frames=it["frames"], dupes=it["dupes"]) for j, it in enumerate(chunk)]))
    json.dump(man, open(os.path.join(outdir, "manifest.json"), "w"), indent=1)
    print(len(use), "referenced ->", len(items), "unique ->", len(man), "sheets in", outdir)


def main(a):
    c = a[0] if a else ""
    if c == "sheets":
        sheets(a[1], a[2], a[3], a[a.index("--pages") + 1].split(",") if "--pages" in a else None)
        return
    if c == "parse":
        d = parse(a[1]); json.dump(d, open(a[2], "w", encoding="utf-8"), ensure_ascii=False)
        print(len(d["nodes"]), "nodes ->", a[2])
    elif c == "outline": outline(json.load(open(a[1], encoding="utf-8")))
    elif c == "text":
        texts(json.load(open(a[1], encoding="utf-8")), a[a.index("--frame") + 1] if "--frame" in a else None)
    elif c == "style": style(json.load(open(a[1], encoding="utf-8")))
    elif c == "image": image(a[1], a[2], a[3])
    elif c == "frames":
        z = zipfile.ZipFile(a[1]); os.makedirs(a[2], exist_ok=True)
        for n in ("thumbnail.png", "meta.json"):
            open(os.path.join(a[2], n), "wb").write(z.read(n))
        print("wrote thumbnail + meta;", sum(1 for i in z.namelist() if i.startswith("images/")), "images in archive")
    else:
        print(__doc__)


if __name__ == "__main__":
    for _f in (sys.stdout, sys.stderr):
        try: _f.reconfigure(encoding="utf-8")
        except Exception: pass
    _need = {"parse": 3, "outline": 2, "text": 2, "style": 2, "image": 4, "frames": 3, "sheets": 4}
    if len(sys.argv) - 1 < _need.get(sys.argv[1] if len(sys.argv) > 1 else "", 99):
        raise SystemExit(__doc__)
    try:
        main(sys.argv[1:])
    except (OSError, KeyError, zipfile.BadZipFile, ValueError) as e:
        raise SystemExit(f"figread: {e}")
