#!/usr/bin/env python3
"""Two gut checks in one picture: would you wear it, would a bored child doodle it?

  wear_test.py out.png a.svg b.svg ...      (up to 8 marks, in columns)

Rows: cap, T-shirt, app icon and browser tab, pen doodles on lined paper.
The doodles are your own shapes drawn shakily. If they are still recognisable, the idea
is in the shape and not in the precision.
"""
import io, sys
import numpy as np
from scipy import ndimage as nd
from PIL import Image
from common import inner, recolour, cairosvg, cropped

CAP = '<path fill="#1b1b1d" d="M52 214C48 104 106 34 200 32C294 34 352 104 348 214C300 196 252 188 200 188C148 188 100 196 52 214Z"/><path fill="#2a2a2d" d="M200 22a10 7 0 0 1 0 14a10 7 0 0 1 0-14Z"/><path fill="#101012" d="M52 214C100 194 148 186 200 186C252 186 300 194 348 214C378 232 388 252 380 268C330 244 266 234 200 234C134 234 70 244 20 268C12 252 22 232 52 214Z"/>'
TEE = '<path fill="#ece8e0" d="M138 20C160 44 240 44 262 20L330 48L388 128L332 168L306 138L308 380L92 380L94 138L68 168L12 128L70 48Z"/><path fill="none" stroke="#cfc9bd" stroke-width="4" d="M138 20C160 52 240 52 262 20"/>'

def doodle(path, z, rng, fill):
    m = np.pad(cropped(path, 220), 20); n = m.shape[0]
    noise = lambda s, k: nd.gaussian_filter(rng.standard_normal((n, n)), s) * k
    yy, xx = np.mgrid[:n, :n].astype(float); pen = np.zeros((n, n))
    for _ in range(2):
        w = nd.map_coordinates(m, [yy + noise(22, 210), xx + noise(22, 210)], order=1) > .5
        pen = np.maximum(pen, nd.gaussian_filter((nd.binary_dilation(w, iterations=2) ^ w).astype(float), .7))
    if fill: pen = np.maximum(pen, w * (((xx * .8 + yy * 1.1 + noise(14, 40)) % 9) < 4.5) * .75)
    im = Image.fromarray((np.clip(pen * 1.4, 0, 1) * 255).astype(np.uint8)).rotate(float(rng.uniform(-10, 10)))
    return im.resize((z, z), Image.LANCZOS)

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    out, files = sys.argv[1], sys.argv[2:10]; W, H = 280 * len(files), 1030; s = ""
    for i, f in enumerate(files):
        vb, b = inner(f); x = 280 * i + 10
        put = lambda X, Y, z, c: f'<svg x="{X}" y="{Y}" width="{z}" height="{z}" viewBox="{vb}">{recolour(b, c)}</svg>'
        s += f'<svg x="{x}" y="20" width="260" height="190" viewBox="0 10 400 290">{CAP}{put(146, 68, 108, "#fff")}</svg>'
        s += f'<svg x="{x}" y="225" width="260" height="260" viewBox="0 0 400 400">{TEE}{put(140, 104, 120, "#111")}</svg>'
        s += f'<rect x="{x+20}" y="510" width="96" height="96" rx="22" fill="#111"/>{put(x+36, 526, 64, "#fff")}<rect x="{x+136}" y="540" width="116" height="34" rx="9" fill="#e9eaed"/>{put(x+146, 549, 16, "#111")}<rect x="{x+170}" y="553" width="64" height="8" rx="4" fill="#b9bcc2"/>'
        s += f'<rect x="{x}" y="640" width="260" height="350" fill="#fdfcf7" stroke="#dad6ca"/>' + "".join(f'<path d="M{x} {668+22*j}h260" stroke="#bfd3ea"/>' for j in range(15)) + f'<path d="M{x+32} 640v350" stroke="#e7a6a6"/><text x="{x+130}" y="1018" text-anchor="middle" font-family="sans-serif" font-size="20">{i+1}</text>'
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{s}</svg>'.encode()))).convert("RGB")
    for i, f in enumerate(files):
        rng = np.random.default_rng(i + 3)
        for dx, dy, z, fl in ((40, 655, 120, 1), (170, 668, 78, 0), (176, 762, 66, 1), (44, 788, 86, 0), (128, 846, 122, 1), (48, 896, 72, 1)):
            im.paste((31, 58, 147), (280 * i + 10 + dx, dy), doodle(f, z, rng, fl))
    im.save(out); print(out)
