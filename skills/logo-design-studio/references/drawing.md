# Drawing in SVG

Numbers assume a mark drawn on a 200-unit square. They are starting points from practice, not laws.

## Construction
- Solid black fills. No strokes, gradients, filters, text or white shapes laid on top. Use real holes (`fill-rule="evenodd"`).
- Circles are arcs (`A`), not many short lines. Straight lines sit on deliberate angles: 0, 15, 30, 45, 60, 90. A line at 43 degrees looks like an error.
- Few points. If a path has more than about 60 steps, it is probably a sketch: redraw it.
- One or two corner radii in the whole mark. For parallel curves, outer radius = inner radius + thickness.
- Symmetrical shapes: draw half and calculate the mirror.
- Repeated parts are truly identical, or clearly different. Nearly equal looks like a mistake.

## Weight and space
- Black parts at least 14 units wide, gaps at least 10 to 12. Under that they vanish at small sizes.
- A gap that runs along a shape keeps one width.
- At most two different gap widths, and clearly different.
- Where two black areas connect, the join is a black part like any other: at least 14 wide. Areas that only touch at a point tear in print and embroidery. Counterchange (colours swapping over a line) creates such points at both ends of the line, so thicken them or open a clear gap. `check.py` reports this as `joint`.
- When two paths meet on a flat edge, overlap them by 2 units so no hairline shows between them.
- Look at the white shapes alone. They should be as good as the black ones.

## Correcting what is mathematically right but looks wrong
- **Round and pointed forms** look smaller than flat ones. Let them go 1 to 3% past the line.
- **Straight into curve**: a plain rounded end seems to swell or pinch where it begins. Ease in with a longer curve.
- **Horizontal bars** look thicker than vertical ones of the same width. Thin them a little.
- **White on black** looks heavier. The reversed version may need parts 1 to 2% thinner.
- **Centre by weight**, not by outline. Then trust your eye over the number.
- **Sharp inner corners** fill with ink. Open them slightly.

## Working method
1. Say the construction in words: "circle radius 90, cut at 45 degrees, right half moved 24 along the cut".
2. Write the path by hand, or calculate it.
3. Render at 800 px and look. Then at 32 and 16.
4. Zoom to 4x on every join and look for specks, bumps and notches.
5. Compare with the version before. Polishing often makes a mark worse; keep both.
6. Every few rounds, view it upside down, mirrored, blurred, and next to four professional marks at the same size. If yours is the one that looks amateur, find out exactly why.

## Signs of a machine-drawn logo
Every line the same thickness with round ends. Objects placed side by side. Tiny leftovers where shapes were subtracted. Details that vanish at 32 px. Perfect symmetry with no point of interest. Smooth but lifeless curves. Fix the cause, not the symptom.
