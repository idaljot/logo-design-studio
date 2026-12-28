#!/usr/bin/env python3
"""Finds pictures that look like your mark in a folder of reference logos.

  similar.py mark.svg REFERENCE_FOLDER [--top 8] [--sheet out.png]

Compares the outline and the white drawing inside it, in four rotations and mirrored,
and looks for your mark drawn in white inside another shape.
Plain discs, squares and diamonds score high against every other one, and a real
neighbour can score lower, so always use --sheet with --top 16 or more and look.
Bring your own references (screenshots, downloads, logo sets you may use). Nothing is bundled.
A clean result only means nothing in THAT folder looks alike. It is not a trademark search.
"""
import argparse, hashlib, os, sys, tempfile
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
from common import cropped

N = 64
def prep(path, auto=True):
    """(outline filled in, the white drawing inside it)"""
    b = cropped(path, N, .04, auto); m = np.pad(b > .5, 16); r = 9
    near = nd.distance_transform_edt(~m) <= r; full = nd.binary_fill_holes(nd.distance_transform_edt(near) > r)[16:-16, 16:-16] | (b > .5)
    return nd.gaussian_filter(full.astype(float), 1.2), nd.gaussian_filter(np.clip(full - b, 0, 1), 1.3)
def norm(v):
    v = v.reshape(len(v), -1).astype(np.float32); v = v - v.mean(1, keepdims=True); n = np.linalg.norm(v, axis=1, keepdims=True)
    return v / np.maximum(n, 1e-6)

def library(folder, skip):
    """Prepared pictures for a folder, kept in the temp directory so that only the first run is slow."""
    fs = sorted(os.path.join(r, f) for r, _, g in os.walk(folder) for f in g if f.lower().endswith((".svg", ".png", ".jpg", ".jpeg", ".webp")))
    fs = [f for f in fs if os.path.abspath(f) != os.path.abspath(skip)]
    key = lambda f: f"{os.path.abspath(f)}|{os.path.getmtime(f):.0f}|{os.path.getsize(f)}"
    store = os.path.join(tempfile.gettempdir(), "logo-similar-" + hashlib.sha1(os.path.abspath(folder).encode()).hexdigest()[:12] + ".npz"); have = {}
    if os.path.exists(store):
        try:
            z = np.load(store, allow_pickle=False); have = dict(zip(z["k"].tolist(), zip(z["a"], z["b"])))
        except Exception: have = {}
    todo = [f for f in fs if key(f) not in have]
    if len(todo) > 200: print(f"preparing {len(todo)} pictures, about {len(todo) // 50 + 1} seconds, once per folder", flush=True)
    bad = 0
    for f in todo:
        try: a, b = prep(f)
        except (SystemExit, Exception): bad += 1; continue
        have[key(f)] = (a.astype(np.float16), b.astype(np.float16))
    ok = [f for f in fs if key(f) in have]
    if not ok: sys.exit("No readable pictures in that folder.")
    A, B = np.stack([have[key(f)][0] for f in ok]), np.stack([have[key(f)][1] for f in ok])
    if todo: np.savez_compressed(store, k=np.array([key(f) for f in ok]), a=A, b=B)
    return ok, A, B, bad

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mark"); p.add_argument("folder"); p.add_argument("--top", type=int, default=8); p.add_argument("--sheet")
    a = p.parse_args(); m = prep(a.mark, False); files, A, B, bad = library(a.folder, a.mark)
    turn = lambda v: np.stack([np.rot90(w, k) for w in (v, v[:, ::-1]) for k in range(4)])
    v, w = turn(m[0]), turn(m[1]); nA, nB = norm(A), norm(B)
    mine, theirs = m[1].mean() > .02, B.reshape(len(B), -1).astype(np.float32).mean(1)
    shape = norm(v) @ nA.T
    white = np.where(theirs > .02, norm(w) @ nB.T, 0) if mine else np.repeat((theirs <= .02)[None].astype(float), 8, 0)
    score = (.35 * shape + .65 * white).max(0)
    neg = np.where(theirs > .05, (norm(v - w) @ nB.T).max(0), 0)      # yours, drawn in white inside theirs
    score = np.maximum(score, neg * .9); order = np.argsort(-score); out = [(float(score[i]), files[i]) for i in order]
    print(f"compared with {len(out)} pictures ({bad} unreadable). Scores only sort: open the sheet and judge by eye.")
    for s, q in out[:a.top]: print(f"  {s:.2f}  {'LOOK FIRST' if s >= .85 else ''}  {q}")
    if a.sheet:
        z = 190; T = [a.mark] + [q for _, q in out[:a.top]]; im = Image.new("L", (z * len(T), z + 24), 255); d = ImageDraw.Draw(im)
        for i, q in enumerate(T):
            im.paste(Image.fromarray((255 - cropped(q, z - 24, 0, bool(i)) * 255).astype(np.uint8)), (i * z + 12, 12))
            d.text((i * z + 12, z + 4), "YOURS" if not i else f"{out[i-1][0]:.2f} {os.path.basename(q)[:20]}", fill=0)
        im.save(a.sheet); print(a.sheet)
