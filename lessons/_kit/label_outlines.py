#!/usr/bin/env python3
"""Numbers with a white outline under them (paint-order="stroke") print as white blobs: the printer ignores paint-order and paints
the outline over the number. Protractors printed with no numbers. This draws such a label as two texts, the outline first, then the
number, in the printed pages (sheets, Extra Practice, cards, assessments). render_sheet_weasy.py does the same for new pages.

  python3 lessons/_kit/label_outlines.py [--check] [page.html ...]     then re-print the changed files and look at the PDF
"""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render_sheet_weasy as RW

ROOT = os.path.dirname(HERE)
PO = re.compile(r'\s*(?:paint-order="stroke[^"]*"|style="paint-order:\s*stroke[^"]*")')


def fix(h):
    def one(rx, tag):
        def f(m):
            attrs, body = m.group(1) + m.group(2), m.group(3)
            line = f'<{tag}{attrs}>{body}</{tag}>'
            plain = re.sub(r'\s(?:stroke|stroke-width|stroke-linejoin|stroke-linecap|stroke-opacity)="[^"]*"', '', attrs)
            two = f'<{tag}{plain}>{body}</{tag}>'
            return line if m.string.startswith(two, m.end()) else line + two      # already drawn twice
        return lambda s: rx.sub(f, s)
    h = one(RW.PAINT_ORDER_G_RE, 'g')(h)
    return one(RW.PAINT_ORDER_RE, 'text')(h)


def main():
    check = '--check' in sys.argv
    files = [a for a in sys.argv[1:] if a.endswith('.html')] or sorted(
        f for p in ('*/sheet.html', '*/extra.html', '*/cards.html', 'tests/*/*.html') for f in glob.glob(os.path.join(ROOT, p)))
    n = 0
    for f in files:
        h = open(f, encoding='utf-8', newline='').read()
        if not PO.search(h): continue
        x = fix(h); left = len(PO.findall(x))
        if left: print('NOT FIXED', os.path.relpath(f), left)
        n += 1; print(os.path.relpath(f))
        if not check and x != h: open(f, 'w', encoding='utf-8', newline='').write(x)
    print(n, 'pages with outlined labels' if check else 'pages changed')
    sys.exit(1 if check and n else 0)


if __name__ == '__main__': main()
