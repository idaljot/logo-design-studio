#!/usr/bin/env python3
"""Files a client needs, from one approved black SVG.

  export.py mark.svg OUTDIR --name acme --colour "#7A2E12" [--small mark-small.svg]

Writes black, white and colour SVGs, a square app icon, PNGs and favicon.ico.
--small is a simplified drawing for 16 to 32 px, if the full mark clogs there.
"""
import argparse, io, os
from PIL import Image
from common import inner, recolour, cairosvg

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("mark"); p.add_argument("out"); p.add_argument("--name", default="logo"); p.add_argument("--colour", "--color", default="#000000"); p.add_argument("--small")
a = p.parse_args(); os.makedirs(a.out, exist_ok=True); vb, b = inner(a.mark); svb, sb = inner(a.small or a.mark)
svg = lambda v, body: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v}"><title>{a.name}</title>{body}</svg>'
for k, c in (("black", "#000000"), ("white", "#ffffff"), ("colour", a.colour)):
    t = svg(vb, recolour(b, c)); open(f"{a.out}/{a.name}-{k}.svg", "w").write(t)
    for z in (512, 2048): cairosvg.svg2png(bytestring=t.encode(), write_to=f"{a.out}/{a.name}-{k}-{z}.png", output_width=z, output_height=z)
icon = lambda v, body, r: svg("0 0 100 100", f'<rect width="100" height="100" rx="{r}" fill="{a.colour}"/><svg x="17" y="17" width="66" height="66" viewBox="{v}">{recolour(body, "#ffffff")}</svg>')
open(f"{a.out}/{a.name}-app-icon.svg", "w").write(icon(vb, b, 0))
for z in (180, 192, 512, 1024): cairosvg.svg2png(bytestring=icon(vb, b, 0).encode(), write_to=f"{a.out}/{a.name}-app-icon-{z}.png", output_width=z, output_height=z)
ims = [Image.open(io.BytesIO(cairosvg.svg2png(bytestring=icon(svb, sb, 18).encode(), output_width=z, output_height=z))) for z in (48, 32, 16)]
ims[0].save(f"{a.out}/favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)], append_images=ims[1:])
print(f"{len(os.listdir(a.out))} files in {a.out}")
