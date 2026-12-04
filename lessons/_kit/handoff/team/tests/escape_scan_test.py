"""Escape scan (guide3 read, 4 Dec): no built page may show an escaped entity as text.

    python3 lessons/_kit/handoff/team/tests/escape_scan_test.py          # every lessons/<slug>/{index,sheet,extra,group}.html
    python3 lessons/_kit/handoff/team/tests/escape_scan_test.py SLUG ...  # only these lessons

A sign written "&lt;" in a def and escaped twice on the way to the page reaches the page as "&amp;lt;", and the slide
then shows the literal text "&lt;" where "<" belongs (31 pages built by an older renderer did this, e.g.
g3-compare-decimals slide 6). The check fails on "&amp;lt;", "&amp;gt;", "&amp;amp;", "&amp;nbsp;" and "&amp;quot;"
anywhere in the page text, the window.LESSON data included. It also fails on the visible text "Write or =" or
"Circle or =" (a raw "<" lost from a prompt). Exit code 0 when there are 0 failures.
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
BAD = re.compile(r"&amp;(?:lt|gt|amp|nbsp|quot);")
LOST = re.compile(r"\b(?:Write|Circle)\s+or\s+=")


def pages(slugs):
    if slugs:
        for s in slugs:
            yield from sorted(glob.glob(os.path.join(ROOT, "lessons", s, "*.html")))
    else:
        yield from sorted(glob.glob(os.path.join(ROOT, "lessons", "*", "*.html")))


def visible(h):
    h = re.sub(r"<(script|style|svg|template)\b.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r"<(?![A-Za-z/!?])", "&lt;", h)          # a "<" that cannot open a tag is text, as the browser shows it
    return re.sub(r"<[^>]+>", " ", h)


def main(argv):
    fails, n = [], 0
    for p in pages([a for a in argv if not a.startswith("-")]):
        if os.path.basename(p) not in ("index.html", "sheet.html", "extra.html", "group.html", "cards.html"):
            continue
        n += 1
        h = open(p, encoding="utf-8", errors="replace").read()
        rel = os.path.relpath(p, ROOT)
        for m in BAD.finditer(h):
            fails.append(f"{rel}: double-escaped {m.group(0)!r} near {h[max(0, m.start() - 40):m.end() + 20]!r}")
            break
        m = LOST.search(visible(h))
        if m:
            fails.append(f"{rel}: lost sign: {m.group(0)!r}")
    for f in fails:
        print("FAIL", f)
    print(f"escape_scan_test: {n} pages, {len(fails)} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
