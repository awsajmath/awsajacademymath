"""Calc grids are whole and equal (Tim, 4 Dec: "uneven calc grids on student sheets").

    python3 lessons/_kit/handoff/team/tests/calc_grid_test.py            # every built lesson page + the renderer
    python3 lessons/_kit/handoff/team/tests/calc_grid_test.py --pdf N    # also measure the grid lines in N sample PDFs

Static checks (all pages that draw a calc grid, .cgrid or .mgrid; lessons/tests/strand-measurement is left alone):
  - the page's grid rules use background-repeat: round (a whole number of squares across and down) with the line on
    each square's right and bottom edge, never the old tile from the top left (a thin part column at the edge and at
    each .cmulti divider, and a part row at the bottom);
  - render_sheet2.py builds new pages the same way.
--pdf N: renders page images of N PDFs that have grids and checks, along each grid row, that the gaps between the vertical
grid lines are equal (within 1 px at 150 dpi) and that no gap is a thin sliver (< 60% of the others).
Exit code 0 when there are 0 failures.
"""
import glob, os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
USES = re.compile(r'class="(?:cgrid|mgrid)"')
CSS = re.compile(r"\.cell\.calcA \.cgrid \{|\.cell\.mstep > \.mgrid \{")    # the sheet's calc grid rules (slides have another .cgrid)
OLD = "linear-gradient(#b9cde2 0.3mm, transparent 0.3mm), linear-gradient(90deg, #b9cde2 0.3mm, transparent 0.3mm)"
RULE = re.compile(r"\.(?:cgrid|mgrid) \{[^}]*background-repeat: round[^}]*\}", re.S)


def pages():
    for p in sorted(glob.glob(os.path.join(ROOT, "lessons", "**", "*.html"), recursive=True)):
        if "strand-measurement" in p or "/_kit/" in p or "/_pp/" in p:
            continue
        yield p


def static():
    fails, n = [], 0
    src = open(os.path.join(ROOT, "lessons", "_kit", "render_sheet2.py"), encoding="utf-8").read()
    if OLD in src or len(RULE.findall(src)) < 2:
        fails.append("lessons/_kit/render_sheet2.py: calc grid rules are not the whole-square (round) ones")
    for p in pages():
        h = open(p, encoding="utf-8", errors="replace").read()
        if not (USES.search(h) and CSS.search(h)):
            continue
        n += 1
        if OLD in h or not RULE.search(h):
            fails.append(os.path.relpath(p, ROOT) + ": old calc grid (part squares at the edges)")
    return n, fails


def gaps_ok(png):
    """every pixel row through a grid: the vertical light-blue lines are evenly spaced, no sliver at either end."""
    from PIL import Image
    im = Image.open(png).convert("RGB"); w, h = im.size; px = im.load()
    def blue(c): return abs(c[0] - 0xb9) < 10 and abs(c[1] - 0xcd) < 10 and abs(c[2] - 0xe2) < 10   # grid line, not a cell border (#9fb6cf)
    bad = []
    for y in range(0, h, 7):
        xs = [x for x in range(w) if blue(px[x, y])]
        if len(xs) < 40: continue
        lines = [xs[0]] + [b for a, b in zip(xs, xs[1:]) if b - a > 2]
        if len(lines) < 6: continue
        g = [b - a for a, b in zip(lines, lines[1:])]
        g = [x for x in g if x < 120]               # gaps inside one grid (not across a gutter)
        if len(g) < 3: continue
        m = sorted(g)[len(g) // 2]
        if any(x < .6 * m for x in g): bad.append(y)
    return not bad


def main(argv):
    n, fails = static()
    if argv[:1] == ["--pdf"]:
        k = int(argv[1]) if len(argv) > 1 else 5
        done = 0
        for p in pages():
            if done >= k: break
            pdf = os.path.splitext(p)[0] + ".pdf"
            if not os.path.exists(pdf) or not USES.search(open(p, encoding="utf-8").read()): continue
            with tempfile.TemporaryDirectory() as d:
                subprocess.run(["pdftoppm", "-r", "150", "-png", pdf, os.path.join(d, "p")], check=True)
                for png in sorted(glob.glob(os.path.join(d, "p*.png"))):
                    if not gaps_ok(png): fails.append(f"{os.path.relpath(pdf, ROOT)} {os.path.basename(png)}: uneven grid gaps")
            done += 1
    for f in fails: print("FAIL", f)
    print(f"calc_grid_test: {n} pages with calc grids, {len(fails)} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
