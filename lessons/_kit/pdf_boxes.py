#!/usr/bin/env python3
"""Do two boxes meet in a printed PDF? (Audit 3.0, 29 Dec 2026: page 3 of three lesson PDFs was printed over itself and no check saw it.)
Reads every PDF of the lessons and papers. A box is a frame with a line round it, as WeasyPrint draws it. Boxes may stand beside each
other or one inside the other; two boxes that cross are a fault, and so is a box that runs off the page.

  python3 lessons/_kit/pdf_boxes.py                 every PDF of the site
  python3 lessons/_kit/pdf_boxes.py FILE.pdf ...    these
  python3 lessons/_kit/pdf_boxes.py --known         write pdf_boxes.json: the pages that have a fault now. They stay on the list until they are
                                                    mended, and do not stop a publish; a new page, or one that got worse, does. Run it
                                                    after mending, and commit the file. Do not use it to let a new fault through.

Needs PyMuPDF (pip install pymupdf). It is one part of before_publish.py ("pdf")."""
import json, os, re, sys, subprocess
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MEET = 3          # points (about 1 mm): lines that touch or share an edge are not a fault
KNOWN = os.path.join(ROOT, 'lessons', '_kit', 'pdf_boxes.json')
SMALL = 60, 28    # smaller boxes are answer boxes and picture parts, not frames


def red(c): return bool(c) and c[0] > .7 and c[1] < .3 and c[2] < .3


def frames(page, whole=None):
    """the frames on a page: filled rings (an outer and an inner outline), as WeasyPrint draws a border; only the part that is
    printed (a grid is cut at its frame). A red ring on a key marks an answer and may lie over its choice.
    whole: a list that gets the full size of each, with the part that is cut off"""
    out, clip = [], []                                             # clip: (level, box) of what cuts the drawing now
    for g in page.get_cdrawings(extended=True):
        while clip and clip[-1][0] >= g['level']: clip.pop()
        if g['type'] == 'group': continue
        x0, y0, x1, y1 = g['scissor'] if g['type'] == 'clip' else g['rect']
        full = (x0, y0, x1, y1)
        for _, c in clip[-1:]: x0, y0, x1, y1 = max(x0, c[0]), max(y0, c[1]), min(x1, c[2]), min(y1, c[3])
        if g['type'] == 'clip': clip.append((g['level'], (x0, y0, x1, y1))); continue
        ring = g['type'] == 'f' and g.get('even_odd') and len(g['items']) >= 2 or g['type'] == 's' and g['items'][0][0] == 're' and len(g['items']) == 1
        if not ring or min(full[2] - full[0] - SMALL[0], full[3] - full[1] - SMALL[1]) < 0: continue
        if whole is not None: whole.append(full)
        if min(x1 - x0 - SMALL[0], y1 - y0 - SMALL[1]) >= 0 and not red(g.get('fill') or g.get('color')) and (x0, y0, x1, y1) not in out: out.append((x0, y0, x1, y1))
    return out


def crossing(a, b):
    """how far (points) one box would have to move to stand beside the other or inside it; 0 when it already does"""
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    if w <= MEET or h <= MEET: return 0
    out = lambda p, q: max(q[0] - p[0], q[1] - p[1], p[2] - q[2], p[3] - q[3])      # how far p sticks out of q
    d = min(w, h, max(0, out(a, b)), max(0, out(b, a)))
    return d if d > MEET else 0


def look(f):
    """[(page, what is wrong)] of one PDF, how many pages and frames were read"""
    import pymupdf
    L, n, k = [], 0, 0
    try:
        with pymupdf.open(os.path.join(ROOT, f)) as d:
            if not len(d): return f, [(0, 'it has no pages')], 0, 0
            for i, p in enumerate(d, 1):
                A = []; F, n = frames(p, A), n + 1; k += len(F); W, H = p.rect.width, p.rect.height
                hit = [(a, b, c) for x, a in enumerate(F) for b in F[x + 1:] for c in [crossing(a, b)] if c]
                if hit:
                    L.append((i, f'two boxes are printed on top of each other ({max(c for *_, c in hit) / 72 * 25.4:.0f} mm)'))
                off = [a for a in A if a[0] < -MEET or a[1] < -MEET or a[2] > W + MEET or a[3] > H + MEET]
                if off: L.append((i, 'a box runs off the page'))
    except Exception as e: return f, [(0, f'it can not be opened: {type(e).__name__} {e}')], n, k
    return f, L, n, k


def pdfs():
    out = subprocess.run(['git', 'ls-files', '-z', '*.pdf'], cwd=ROOT, capture_output=True, text=True).stdout.split('\0')
    return [f for f in out if f and '/_kit/' not in f and not f.startswith(('handoff/', 'old/', 'preview/')) and os.path.exists(os.path.join(ROOT, f))]


def faults(files=None):
    """([(file, page, what is wrong)], {files, pages, frames})"""
    files = pdfs() if files is None else files; L, n = [], {'files': 0, 'pages': 0, 'frames': 0}
    with ProcessPoolExecutor() as x:
        for f, bad, p, k in x.map(look, files, chunksize=20):
            n['files'] += 1; n['pages'] += p; n['frames'] += k; L += [(f, i, w) for i, w in bad]
    return L, n


def known():
    try: return json.load(open(KNOWN, encoding='utf-8'))
    except FileNotFoundError: return {}


mm = lambda w: int((re.search(r'\((\d+) mm\)', w) or [0, 999])[1])      # (off the page has no size: 999)


def new(L):
    """the faults that are not on the list, or got worse by more than 1 mm"""
    K = known(); return [(f, i, w) for f, i, w in L if mm(w) > K.get(f, {}).get(f'{i} {w.split(" (")[0]}', -9) + 1]


if __name__ == '__main__':
    A = sys.argv[1:]; L, n = faults([os.path.relpath(os.path.abspath(f), ROOT) for f in A if f != '--known'] or None)
    for f, i, w in L: print(f'{f} page {i}: {w}')
    if '--known' in A:
        D = {}
        for f, i, w in L: D.setdefault(f, {})[f'{i} {w.split(" (")[0]}'] = mm(w)
        open(KNOWN, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{json.dumps(k)}: {json.dumps(v)}' for k, v in sorted(D.items())) + '\n}\n')
    print(f'pdf: {n["files"]} PDFs read, {n["pages"]} pages, {n["frames"]} boxes, {len(L)} pages with a fault, {len(new(L))} of them not on the list'); sys.exit(1 if new(L) else 0)
