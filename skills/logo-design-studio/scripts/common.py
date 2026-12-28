"""Shared helpers: load an SVG as a square black/white picture."""
import io, os, re, sys

def need(*mods):
    miss = []
    for m, pip in mods:
        try: __import__(m)
        except ImportError: miss.append(pip)
    if miss:
        sys.exit("Missing packages. Run: pip install " + " ".join(miss))

need(("cairosvg", "cairosvg"), ("numpy", "numpy"), ("PIL", "pillow"), ("scipy", "scipy"))
import cairosvg, numpy as np
from PIL import Image

def raster(path, size=800):
    """Grey picture (255 = paper). SVG or any image Pillow can read; transparency becomes white."""
    if path.lower().endswith(".svg"):
        im = Image.open(io.BytesIO(cairosvg.svg2png(url=path, output_width=size))).convert("RGBA")
    else:
        im = Image.open(path).convert("RGBA")
    if max(im.size) > size * 4: im.thumbnail((size * 4, size * 4))
    bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("L")
    side = max(im.size); sq = Image.new("L", (side, side), 255)
    sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    return np.array(sq.resize((size, size), Image.LANCZOS))

def ink(path, size=800, auto=False):
    """Black areas. auto: for photos/colour references, whichever side of the middle grey is not the paper."""
    r = raster(path, size)
    if not auto: return r < 128
    edge = np.median(np.concatenate([r[0], r[-1], r[:, 0], r[:, -1]])); lo, hi = np.percentile(r, [1, 99]); mid = (float(lo) + float(hi)) / 2
    return r < mid if edge >= mid else r > mid

def bounds(mask):
    y, x = np.where(mask)
    if not len(x): sys.exit("The drawing is empty.")
    return x.min(), y.min(), x.max() + 1, y.max() + 1

def cropped(path, size=96, pad=0.0, auto=False):
    """Ink cropped to its own bounds, centred in a square, scaled to size. Values 0..1."""
    m = ink(path, 700, auto); x0, y0, x1, y1 = bounds(m); c = m[y0:y1, x0:x1].astype(np.uint8) * 255
    side = int(max(c.shape) * (1 + 2 * pad)); sq = np.zeros((side, side), np.uint8)
    oy, ox = (side - c.shape[0]) // 2, (side - c.shape[1]) // 2
    sq[oy:oy + c.shape[0], ox:ox + c.shape[1]] = c
    return np.array(Image.fromarray(sq).resize((size, size), Image.LANCZOS)) / 255.0

def inner(path):
    """(viewBox, markup) of an SVG, for placing it inside another SVG."""
    s = open(path, encoding="utf8").read()
    vb = re.search(r'viewBox="([^"]+)"', s)
    if not vb: sys.exit(f"{path}: add a viewBox first.")
    return vb.group(1), re.sub(r"^.*?<svg[^>]*>", "", s, count=1, flags=re.S).rsplit("</svg>", 1)[0]

def recolour(markup, colour):
    m = re.sub(r'\sfill="(?!none)[^"]*"', "", markup)
    return f'<g fill="{colour}">{m}</g>'
