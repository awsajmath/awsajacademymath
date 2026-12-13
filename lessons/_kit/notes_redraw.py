#!/usr/bin/env python3
"""Redraw the plain gray riyal notes already built into the lessons with the improved note (lessons.py _note; Ana 13 Dec).
Only lessons/<slug>/{index,sheet,extra,group}.html; assessments are left alone. Papers that change are re-printed.
    python3 -I lessons/_kit/notes_redraw.py [--no-pdf]"""
import glob, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(B, '..'))
sys.path.insert(0, B)
from lessons import _note
OLD = re.compile(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" rx="5" fill="#f4f4f4" stroke="#333" stroke-width="2"/>'
                 r'<text [^>]*font-family="Andika" font-weight="700" text-anchor="middle">QR ([\d,]+)</text>')
num = lambda s: int(float(s)) if float(s).is_integer() else float(s)


def main(pdf=True):
    files = n = 0; papers = []
    for f in sorted(glob.glob(os.path.join(SITE, '*', '*.html'))):
        if os.path.basename(f) not in ('index.html', 'sheet.html', 'extra.html', 'group.html'): continue
        h = open(f, encoding='utf-8').read()
        h2, k = OLD.subn(lambda m: (lambda x, y, w, hh: _note(x, y, m.group(5), w, hh))(*map(num, m.groups()[:4])), h)
        if not k: continue
        open(f, 'w', encoding='utf-8').write(h2); files += 1; n += k
        if os.path.basename(f) in ('sheet.html', 'extra.html'): papers.append(f)
    print(f'{n} notes redrawn in {files} files; {len(papers)} papers to re-print')
    if pdf and papers:
        from answer_boxes import reprint
        for p in papers:
            print(os.path.relpath(p, SITE), reprint(p), flush=True)


if __name__ == '__main__':
    main('--no-pdf' not in sys.argv)
