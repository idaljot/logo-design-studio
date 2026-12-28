#!/usr/bin/env python3
"""Sketching machine: simple forms put through classic modernist operations.

  form_lab.py OUTDIR                                   every form x every operation, plus sheet.png
  form_lab.py OUTDIR --forms circle,diamond --ops slip,counter,stripes --angle 45
  form_lab.py --list

Use it to see a territory quickly, never to pick a finished logo. Results are generic by
nature: someone has drawn most of them before. Take a principle, add the idea that belongs
to this client, redraw it with true arcs, then run similar.py.
"""
import argparse, math, os, sys
from common import need
need(("shapely", "shapely"))
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union as union
from shapely import affinity as A

O = (100, 100)
disc = lambda r=90, x=100, y=100: Point(x, y).buffer(r, quad_segs=48)
rot = lambda g, a, o=O: A.rotate(g, a, origin=o)
size = lambda g, k, o=O: A.scale(g, k, k, origin=o)
move = A.translate
side = lambda a=0: rot(box(-400, -400, 100, 600), a)      # half plane left of a line through the centre

FORMS = {
 "circle": lambda: disc(),
 "square": lambda: box(18, 18, 182, 182),
 "diamond": lambda: rot(box(36, 36, 164, 164), 45),
 "triangle": lambda: Polygon([(100, 14), (192, 174), (8, 174)]),
 "semicircle": lambda: move(disc(92, 100, 140).intersection(box(0, 0, 200, 140)), 0, 6),
 "quarter": lambda: disc(170, 185, 185).intersection(box(0, 0, 185, 185)),
 "arch": lambda: union([disc(72, 100, 86), box(28, 86, 172, 186)]),
 "drop": lambda: union([disc(66, 100, 122), Polygon([(100, 10), (44, 87), (156, 87)])]),
 "lens": lambda: disc(110, 40, 100).intersection(disc(110, 160, 100)),
 "stadium": lambda: union([disc(52, 62), disc(52, 138), box(62, 48, 138, 152)]),
 "ring": lambda: disc().difference(disc(46)),
 "cross": lambda: union([box(70, 14, 130, 186), box(14, 70, 186, 130)]),
}
def nested(f, n=5):
    g = f
    for i in range(1, n): g = g.symmetric_difference(size(f, 1 - i / n))
    return g
def bars(n=5, a=0, w=.5):
    p = 200 / n; return rot(union([box(-100, i * p, 300, i * p + p * w) for i in range(-n, 2 * n)]), a)
OPS = {
 "solid":     ("the plain form", lambda f, a: f),
 "cut":       ("one slice removed", lambda f, a: f.difference(rot(box(-100, 88, 300, 112), a))),
 "cut-off":   ("cropped by an edge", lambda f, a: f.intersection(rot(box(-100, 62, 300, 300), a))),
 "split":     ("two halves, small gap", lambda f, a: f.difference(rot(box(93, -100, 107, 300), a))),
 "slip":      ("halves shifted along the cut", lambda f, a: union([move(f.intersection(side(a)), -math.sin(math.radians(a)) * -16, math.cos(math.radians(a)) * -16),
                                          move(f.difference(side(a)), -math.sin(math.radians(a)) * 16, math.cos(math.radians(a)) * 16)])),
 "nest":      ("rings of itself", lambda f, a: nested(f)),
 "nest-slip": ("rings, one half a band out of step", lambda f, a: union([nested(f).intersection(side(a)), f.difference(nested(f)).difference(side(a))])),
 "counter":   ("half black on white, half white on black", lambda f, a: box(4, 4, 196, 196).intersection(side(a)).symmetric_difference(size(f, .72))),
 "stripes":   ("half solid, half stripes", lambda f, a: f.intersection(union([side(a), bars(6, a)]))),
 "stripe-shift": ("stripes trade places at the middle", lambda f, a: union([f.intersection(bars(5, a)).intersection(side(a)), f.difference(bars(5, a)).difference(side(a))])),
 "repeat":    ("three steps", lambda f, a: move(size(f, .5), -48, -48).symmetric_difference(size(f, .5)).symmetric_difference(move(size(f, .5), 48, 48))),
 "overlay":   ("two overlap, shared part flips", lambda f, a: move(size(f, .68), -28, 28).symmetric_difference(move(size(f, .68), 28, -28))),
 "mirror":    ("two face each other", lambda f, a: union([(h := move(size(f, .62), -40, 0).difference(box(97, -50, 300, 300))), A.scale(h, -1, 1, origin=O)])),
 "hold":      ("big form makes room for a small one", lambda f, a: f.difference(move(size(f, .52), 34, 34)).union(move(size(f, .32), 34, 34))),
 "bite":      ("a round bite out of one corner", lambda f, a: f.difference(disc(52, 158, 48))),
 "window":    ("the form cut out of a square", lambda f, a: box(8, 8, 192, 192).difference(size(f, .74))),
 "lattice":   ("windows on a grid", lambda f, a: f.difference(union([box(14 + 45 * i, 14 + 45 * j, 38 + 45 * i, 38 + 45 * j) for i in range(4) for j in range(4)]))),
 "radiate":   ("wedges from the centre", lambda f, a: f.difference(union([Polygon([O, (100 + 300 * math.cos(math.radians(k - 9)), 100 + 300 * math.sin(math.radians(k - 9))), (100 + 300 * math.cos(math.radians(k + 9)), 100 + 300 * math.sin(math.radians(k + 9)))]) for k in range(0, 360, 45)]))),
 "bloom":     ("four around a centre, mirrored (no hooks)", lambda f, a: union([rot(move(size(f, .44), 0, -52), k) for k in (0, 90, 180, 270)])),
 "stairs":    ("edge turned into steps", lambda f, a: f.intersection(union([box(0, 200 - 34 * (i + 1), 200 - 34 * i, 200) for i in range(6)]))),
}
def write(path, g):
    g = g.buffer(0); d = ""
    for p in getattr(g, "geoms", [g]):
        if p.geom_type != "Polygon" or p.area < 12: continue
        for r in (p.exterior, *p.interiors): d += "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in list(r.coords)[:-1]) + "Z"
    if not d: return False
    x0, y0, x1, y1 = g.bounds; s = max(x1 - x0, y1 - y0) * 1.12
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{(x0+x1-s)/2:.2f} {(y0+y1-s)/2:.2f} {s:.2f} {s:.2f}"><path fill="#000" fill-rule="evenodd" d="{d}"/></svg>'); return True

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out", nargs="?"); p.add_argument("--forms", default="all"); p.add_argument("--ops", default="all"); p.add_argument("--angle", type=float, default=0); p.add_argument("--list", action="store_true")
    a = p.parse_args()
    if a.list or not a.out:
        print("forms:", ", ".join(FORMS)); print("operations:"); [print(f"  {k:13s}{v[0]}") for k, v in OPS.items()]; sys.exit()
    F = list(FORMS) if a.forms == "all" else a.forms.split(","); P = list(OPS) if a.ops == "all" else a.ops.split(",")
    for x in F + P:
        if x not in FORMS and x not in OPS: sys.exit(f"Unknown: {x}. Try --list.")
    os.makedirs(a.out, exist_ok=True); done = []
    for f in F:
        for o in P:
            q = f"{a.out}/{f}--{o}.svg"
            if write(q, OPS[o][1](FORMS[f](), a.angle)): done.append(q)
    from common import cairosvg, inner
    z, c = 92, min(len(P), 21) if len(P) > 1 else 8; o = ""
    for i, q in enumerate(done):
        vb, s = inner(q); x, y = (i % c) * (z + 26), (i // c) * (z + 34)
        o += f'<svg x="{x+13}" y="{y+8}" width="{z}" height="{z}" viewBox="{vb}">{s}</svg><text x="{x+13}" y="{y+z+20}" font-family="sans-serif" font-size="8" fill="#888">{os.path.basename(q)[:-4]}</text>'
    W, H = c * (z + 26), -(-len(done) // c) * (z + 34)
    cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{o}</svg>'.encode(), write_to=f"{a.out}/sheet.png")
    print(f"{len(done)} sketches, {a.out}/sheet.png")
