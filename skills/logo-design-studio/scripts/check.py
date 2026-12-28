#!/usr/bin/env python3
"""Measures what the eye misses. It cannot tell you whether a mark is good.

  check.py a.svg b.svg ...

pieces/slivers  separate black parts, and specks nobody meant to draw
thin black/gap  narrowest black part and white gap, % of the mark's size (aim: 6+ and 5+)
joint           narrowest neck holding two big black parts together, % (aim: 6+).
                Near 0 means they only touch at a point
16px            how much of the silhouette survives in a browser tab (aim: 0.90+)
centre          how far the visual weight sits from the middle, % (a hint, not a rule)
"""
import re, sys
import numpy as np
from scipy import ndimage as nd
from PIL import Image
from common import ink, raster, bounds

def narrowest(mask, scale):
    """Width at which one real strip of the shape disappears (at least 0.5% of the mark in one piece).
    Corner tips are lost too, but each is small, so they do not count."""
    m = np.pad(mask, 1); d = nd.distance_transform_edt(m); lim = scale * scale * .005
    for r in range(3, int(scale * .25), 2):
        lost = m & (nd.distance_transform_edt(~(d > r)) > r)
        lab, n = nd.label(lost)
        if n and nd.sum(lost, lab, range(1, n + 1)).max() > lim: return 200 * r / scale
    return 50.0

def joint(mask, scale):
    """Width of the neck at which one black piece falls apart into two big ones. None if it never does."""
    d = nd.distance_transform_edt(np.pad(mask, 1)); big = scale * scale * .01
    def count(k):
        lab, n = nd.label(k); return int((nd.sum(k, lab, range(1, n + 1)) > big).sum()) if n else 0
    start = count(d > 0)
    for r in range(1, int(scale * .12)):
        if count(d > r) > start: return 200 * r / scale
    return None

def check(f):
    t = open(f, encoding="utf8").read(); m = ink(f, 800); x0, y0, x1, y1 = bounds(m); S = max(x1 - x0, y1 - y0)
    lab, n = nd.label(m); areas = nd.sum(m, lab, range(1, n + 1)); hl, hn = nd.label(~m); ha = nd.sum(~m, hl, range(1, hn + 1))
    lim = S * S * .0006; sl = int((areas < lim).sum() + (ha < lim).sum())
    hull = np.zeros_like(m); hull[y0:y1, x0:x1] = True
    gap = narrowest(~m & hull, S)
    small = np.array(Image.fromarray(raster(f, 16)).resize((800, 800), Image.BICUBIC)) < 128
    hold = (small & m).sum() / max(1, (small | m).sum())
    cy, cx = nd.center_of_mass(m); off = 100 * np.hypot(cx - (x0 + x1) / 2, cy - (y0 + y1) / 2) / S
    flags = [n_ for n_, r in (("live text", r"<text"), ("picture inside", r"<image"), ("stroke", r"stroke(-width)?="), ("gradient", r"Gradient"),
             ("filter/mask", r"<(filter|mask|clipPath)"), ("white shape instead of a hole", r'fill="(#fff|#ffffff|white)"')) if re.search(r, t, re.I)]
    jw = joint(m, S)
    pts = len(re.findall(r"[MLHVCSQTA]", " ".join(re.findall(r'\sd="([^"]+)"', t)), re.I))
    print(f"{f}\n  pieces {n}  slivers {sl}  thin black {narrowest(m, S):.0f}%  thin gap {gap:.0f}%  joint {"none" if jw is None else f"{jw:.0f}%"}  16px {hold:.2f}  centre {off:.0f}%  path steps {pts}"
          + (f"\n  FIX: {', '.join(flags)}" if flags else "") + ("\n  LOOK: weak joint. Separate the parts clearly, or make the join thicker" if jw is not None and jw < 6 else "")
          + ("\n  LOOK: specks found, zoom in" if sl else "")
          + ("\n  LOOK: over 120 path steps, probably a sketch: redraw with true arcs" if pts > 120 else ""))

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"): sys.exit(__doc__)
    for f in sys.argv[1:]: check(f)
