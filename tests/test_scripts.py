"""Runs every script once on simple shapes. Usage: python3 tests/test_scripts.py"""
import json, os, subprocess, sys, tempfile
ROOT = os.path.join(os.path.dirname(__file__), "..", "skills", "logo-design-studio", "scripts")
svg = lambda d, extra="": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><path fill="#000" fill-rule="evenodd" {extra} d="{d}"/></svg>'
RING = "M10 100A90 90 0 1 1 190 100A90 90 0 1 1 10 100ZM60 100A40 40 0 1 0 140 100A40 40 0 1 0 60 100Z"
STEPS = "M20 180V130H70V80H120V20H180V180Z"

def run(name, *a, ok=True):
    r = subprocess.run([sys.executable, os.path.join(ROOT, name), *a], capture_output=True, text=True)
    assert (r.returncode == 0) == ok, f"{name} {a}: {r.stdout}{r.stderr}"
    return r.stdout

with tempfile.TemporaryDirectory() as t:
    p = lambda n: os.path.join(t, n)
    open(p("ring.svg"), "w").write(svg(RING)); open(p("steps.svg"), "w").write(svg(STEPS))
    open(p("bad.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><path stroke="#000" stroke-width="9" fill="none" d="M20 20L180 180"/><text x="9" y="99">A</text></svg>')
    os.makedirs(p("refs")); open(p("refs/turned.svg"), "w").write(svg(STEPS, 'transform="rotate(90 100 100)"')); open(p("refs/ring.svg"), "w").write(svg(RING))

    run("sheet.py", p("s.png"), p("ring.svg"), p("steps.svg")); assert os.path.getsize(p("s.png")) > 1000
    run("sheet.py", "--blind", p("blind"), p("ring.svg"), p("steps.svg"))
    assert sorted(json.load(open(p("blind-key.json"))).values()) == sorted([p("ring.svg"), p("steps.svg")])
    assert not any("key" in f for f in os.listdir(p("blind")))

    out = run("check.py", p("ring.svg"), p("bad.svg")); assert "pieces 1  slivers 0  thin black 25%" in out or "thin black 2" in out, out
    assert "live text" in out and "stroke" in out

    open(p("point.svg"), "w").write(svg("M20 20H100V100H20ZM100 100H180V180H100Z"))
    assert "weak joint" in run("check.py", p("point.svg")) or "pieces 2" in run("check.py", p("point.svg"))
    open(p("neck.svg"), "w").write(svg("M20 20H102V98H180V180H98V102H20Z"))
    assert "weak joint" in run("check.py", p("neck.svg")); assert "weak joint" not in run("check.py", p("ring.svg"))
    open(p("cut.svg"), "w").write(svg("M20 20H300V100H20Z")); assert "cut off" in run("sheet.py", p("c.png"), p("cut.svg"))

    first = run("similar.py", p("steps.svg"), p("refs"), "--sheet", p("n.png")).splitlines()[1]
    assert "turned.svg" in first and "LOOK FIRST" in first, first      # finds a rotated copy

    run("form_lab.py", p("lab"), "--forms", "circle,square", "--ops", "slip,nest"); assert len(os.listdir(p("lab"))) == 5
    run("form_lab.py", p("x"), "--forms", "banana", ok=False)
    run("wear_test.py", p("w.png"), p("ring.svg")); assert os.path.getsize(p("w.png")) > 5000
    run("export.py", p("ring.svg"), p("out"), "--name", "acme", "--colour", "#123456")
    assert {"acme-black.svg", "acme-white.svg", "acme-colour.svg", "favicon.ico"} <= set(os.listdir(p("out")))
print("All scripts work.")
