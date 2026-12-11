"""Clean, crop and compress generated banners into assets/banners/<ID>.jpg.
- SIDE / EDIT / COLL: cut off flat padding bands at the bottom (generator filled the size with solid colour)
- BANNER: keep only the photo part on the right (the page puts the headline in its own coloured block)
- everything: max size per type, progressive JPEG q80
usage: python3 -I tools/process_banners.py <folder with ID.jpg files>"""
import json, os, sys
from PIL import Image, ImageFilter, ImageOps, ImageStat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]
OUT = os.path.join(ROOT, "assets", "banners"); os.makedirs(OUT, exist_ok=True)
M = {m["id"]: m for m in json.load(open(os.path.join(ROOT, "docs", "banners", "banner-manifest.json")))}
MAXW = {"SLIDE": 1920, "HERO": 1920, "SIDE": 800, "BANNER": 1200, "EDIT": 900, "COLL": 900, "SQUARE": 1000, "OG": 1200, "MAIN": 1400}


def energy_rows(edges):
    w, h = edges.size
    return [ImageStat.Stat(edges.crop((2, y, w - 2, y + 1))).mean[0] for y in range(h)]


def energy_cols(edges):
    w, h = edges.size
    return [ImageStat.Stat(edges.crop((x, 2, x + 1, h - 2))).mean[0] for x in range(w)]


def trim_bottom(im):
    """Return the y where a flat band starts at the bottom (or the full height)."""
    g = im.convert("L").resize((im.width // 4, im.height // 4)).filter(ImageFilter.FIND_EDGES)
    e = energy_rows(g); h = len(e); y = h - 3  # skip the edge-filter border rows
    small = im.resize((im.width // 4, im.height // 4))
    cstd = [max(ImageStat.Stat(small.crop((2, r, small.width - 2, r + 1))).stddev) for r in range(h)]
    # walk up while the rows have almost no detail (flat or smooth gradient) or almost one colour (textured fill)
    while y > h * 0.45 and (sum(e[max(0, y - 2):y + 1]) / 3 < 2.0 or max(cstd[max(0, y - 2):y + 1]) < 20):
        y -= 1
    cut = (y + 1) * 4 - 12  # a little extra so no thin line of the fill is left
    return cut if im.height - cut > im.height * 0.05 else im.height


def trim_left(im):
    """Return the x where the photo starts after a flat/blurred left block (or 0)."""
    g = im.convert("L").resize((im.width // 4, im.height // 4)).filter(ImageFilter.FIND_EDGES)
    e = energy_cols(g); w = len(e); x = 2  # skip the edge-filter border columns
    while x < w * 0.7 and sum(e[x:x + 3]) / 3 < 3.0:
        x += 1
    return x * 4 if x * 4 > im.width * 0.08 else 0


report = []
for sid, m in sorted(M.items()):
    p = os.path.join(SRC, f"{sid}.jpg")
    if not os.path.exists(p):
        report.append((sid, "MISSING")); continue
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); note = []
    if m["type"] in ("SIDE", "EDIT", "COLL"):
        cut = trim_bottom(im)
        if cut < im.height:
            note.append(f"cut bottom {im.height - cut}px"); im = im.crop((0, 0, im.width, cut))
    if m["type"] == "BANNER":
        x = trim_left(im)
        if x:
            note.append(f"kept photo from x={x}"); im = im.crop((x, 0, im.width, im.height))
    mw = MAXW[m["type"]]
    if im.width > mw:
        im = im.resize((mw, round(im.height * mw / im.width)), Image.LANCZOS)
    out = os.path.join(OUT, f"{sid}.jpg")
    im.save(out, "JPEG", quality=80, optimize=True, progressive=True)
    report.append((sid, f"{im.width}x{im.height} {os.path.getsize(out)//1024}KB " + ", ".join(note)))
for r in report:
    print(*r)
print("total", sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, "KB")
