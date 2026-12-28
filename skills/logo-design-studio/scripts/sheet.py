#!/usr/bin/env python3
"""Contact sheet: every mark large, at 48/32/16 px, and reversed.

  sheet.py out.png a.svg b.svg ...            normal sheet, labelled with file names
  sheet.py --blind DIR a.svg b.svg ...        shuffled, renamed 1..n in DIR, sheet.png inside,
                                              key written OUTSIDE it as DIR-key.json
"""
import argparse, io, json, os, random, shutil
from common import inner, recolour, cairosvg, np, Image

def cut_off(f):
    """True if the drawing runs outside its own viewBox."""
    vb, s = inner(f); x, y, w, h = map(float, vb.replace(",", " ").split())
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x-w/2} {y-h/2} {2*w} {2*h}">{s}</svg>'
    a = np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=400, output_height=400))).convert("RGBA"))[..., 3] > 128
    a[99:301, 99:301] = False; return a.sum() > 20

def sheet(out, files, cols=4, big=280, labels=None):
    for f in files:
        if cut_off(f): print(f"WARNING: {f} runs outside its viewBox and is cut off")
    cw, ch, o = big + 40, big + 105, ""
    for i, f in enumerate(files):
        vb, s = inner(f); x, y = (i % cols) * cw, (i // cols) * ch
        put = lambda z, dx, dy, body: f'<svg x="{x+dx}" y="{y+dy}" width="{z}" height="{z}" viewBox="{vb}">{body}</svg>'
        o += put(big, 20, 15, s) + put(48, 22, big + 32, s) + put(32, 82, big + 40, s) + put(16, 126, big + 48, s)
        o += f'<rect x="{x+156}" y="{y+big+28}" width="56" height="56"/>' + put(44, 162, big + 34, recolour(s, "#fff"))
        t = labels[i] if labels else os.path.splitext(os.path.basename(f))[0]
        o += f'<text x="{x+222}" y="{y+big+62}" font-family="sans-serif" font-size="15" fill="#777">{t}</text>'
    W, H = cw * cols, ch * -(-len(files) // cols)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>{o}</svg>'
    cairosvg.svg2png(bytestring=svg.encode(), write_to=out)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+"); p.add_argument("--blind", metavar="DIR"); p.add_argument("--cols", type=int, default=4)
    a = p.parse_args()
    if a.blind:
        f = a.files[:]; random.shuffle(f); shutil.rmtree(a.blind, ignore_errors=True); os.makedirs(a.blind)
        for i, s in enumerate(f, 1): shutil.copy(s, f"{a.blind}/{i}.svg")
        json.dump({i: s for i, s in enumerate(f, 1)}, open(a.blind.rstrip("/") + "-key.json", "w"), indent=1)
        sheet(f"{a.blind}/sheet.png", [f"{a.blind}/{i}.svg" for i in range(1, len(f) + 1)], a.cols)
        print(f"{a.blind}/sheet.png  (key: {a.blind.rstrip('/')}-key.json, do not show reviewers)")
    else:
        sheet(a.files[0], a.files[1:], min(a.cols, len(a.files) - 1)); print(a.files[0])
