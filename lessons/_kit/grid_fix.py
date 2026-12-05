"""Whole, equal calc-grid squares on published pages (Tim, 4 Dec: "uneven calc grids on student sheets").

The calc grids (.cell.calcA .cgrid and .cell.mstep > .mgrid) were a gradient tiled every --csq from the box's top left,
cut wherever the box ended: a thin part column at the right edge and at each .cmulti divider (it read as a double line)
and a part row at the bottom. render_sheet2.py now draws them with background-repeat: round (a whole number of
squares across and down), each square's line on its right and bottom edge, and the grid 0.3 mm under the cell border.

This script gives the pages already published the same CSS without building them again (a full render drifts their
content): it swaps the two old grid rules in each saved page that draws a grid and re-prints the page's PDF from the
saved HTML with answer_boxes.reprint (the sheet builder's own WeasyPrint set-up).

    python3 lessons/_kit/grid_fix.py --list              the pages it would change
    python3 lessons/_kit/grid_fix.py [-j N] [PATH ...]   change and re-print (default: every lesson page but strand-measurement)
"""
import os, re, sys, glob
from concurrent.futures import ProcessPoolExecutor

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)

GRAD_OLD = re.compile(r"linear-gradient\(#b9cde2 0\.3mm, transparent 0\.3mm\), linear-gradient\(90deg, #b9cde2 0\.3mm, transparent 0\.3mm\);"
                      r"(\s*)background-size: var\(--csq\) var\(--csq\); background-position: -0\.3mm -0\.3mm;")
GRAD_NEW = (r"linear-gradient(to top, #b9cde2 0.3mm, transparent 0.3mm), linear-gradient(to left, #b9cde2 0.3mm, transparent 0.3mm);"
            r"\1background-size: var(--csq) var(--csq); background-repeat: round; background-position: 0 0;")


def swap(h):
    """the two grid rules (.cgrid, .mgrid), whatever else a page's copy of them holds (a saved page may say 1px)."""
    def rule(m):
        r = m.group(0)
        if not GRAD_OLD.search(r): return r
        r = GRAD_OLD.sub(GRAD_NEW, r)
        if ".cgrid" in m.group(1):
            r = r.replace("background-color: #fff;", "background-color: #fff; margin: 0 -0.3mm -0.3mm 0;", 1)
        else:
            r = r.replace("width: calc(60% - 3.5mm); margin: -2.5mm 0 0 3mm;", "width: calc(60% - 3.2mm); margin: -2.5mm -0.3mm -0.3mm 3mm;", 1)
        return r
    return re.sub(r"(\.cell\.calcA \.cgrid|\.cell\.mstep > \.mgrid) \{[^}]*\}", rule, h)


USES = re.compile(r'class="(?:cgrid|mgrid)"')


def targets(paths):
    if not paths:
        paths = glob.glob(os.path.join(ROOT, "lessons", "**", "*.html"), recursive=True)
    out = []
    for p in sorted(paths):
        if "strand-measurement" in p or "/_kit/" in p or "/_pp/" in p:
            continue
        h = open(p, encoding="utf-8").read()
        if USES.search(h) and GRAD_OLD.search(h):
            out.append(p)
    return out


def one(p):
    import answer_boxes as AB
    from weasyprint.text.fonts import FontConfiguration
    h = open(p, encoding="utf-8").read()
    h2 = swap(h)
    if h2 == h:
        return p, None, None
    pdf = os.path.splitext(p)[0] + ".pdf"
    open(p, "w", encoding="utf-8", newline="").write(h2)
    if not os.path.exists(pdf):                 # a page with no PDF of its own: the HTML is all there is
        return p, (0, 0), (0, 0)
    size0 = os.path.getsize(pdf)
    try:
        o, n = AB.reprint(p, FontConfiguration())
    except Exception as e:                      # leave the page as it was
        open(p, "w", encoding="utf-8", newline="").write(h)
        return p, None, f"ERROR {type(e).__name__}: {e}"
    return p, (o, n), (size0, os.path.getsize(pdf))


def main(argv):
    j = 1
    if argv[:1] == ["-j"]:
        j, argv = int(argv[1]), argv[2:]
    if argv[:1] == ["--list"]:
        for p in targets(argv[1:]): print(os.path.relpath(p, ROOT))
        return 0
    ts = targets([os.path.abspath(a) for a in argv])
    bad = 0
    with ProcessPoolExecutor(j) as ex:
        for p, pages, sizes in ex.map(one, ts):
            rel = os.path.relpath(p, ROOT)
            if pages is None:
                print(rel, sizes or "unchanged"); bad += bool(sizes); continue
            flag = "OK" if pages[0] == pages[1] else "PAGE COUNT CHANGED"
            bad += flag != "OK"
            print(rel, f"pages {pages[0]}->{pages[1]}", f"bytes {sizes[0]}->{sizes[1]}", flag, flush=True)
    print(f"{len(ts)} pages, {bad} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
