#!/usr/bin/env python3
"""Audit every landed paper (lessons/papers/<slug>/*.json: warm-up, homework, exit) for answer boxes (Tim, 5 Dec, night,
"Homework and warm-up papers: fraction answers, buttons"):
  double   an answer place drawn in the picture (data-q boxes, or a picture students write on, data-write) AND a separate answer box for the same answer
  fsingle  a fraction answer (a/b, or a mixed number) drawn as one single box (in the picture or as the answer line)
  python3 lessons/_kit/warmup/audit_answers.py [--list]      exit 1 when any is left
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
PAPERS = os.environ.get('PAPERS') or os.path.join(ROOT, 'lessons', 'papers')
FRAC = re.compile(r'^\s*(?:\d+\s+)?\d+\s*/\s*\d+\s*$')


def items(d):
    for s in d.get('sections') or [{'items': d.get('items') or []}]:
        for it in s.get('items') or []:
            yield it


def slots(svg):
    """the answer slots drawn in a picture: data-q boxes, a fraction slot (data-qf) counts once"""
    qf = len(re.findall(r'data-qf="', svg or ''))
    q = len(re.findall(r'<rect\b[^>]*\bdata-q="', svg or ''))
    return q, qf


def has_separate(it):
    """the paper player draws its own answer box for this item (paper.js card)"""
    if it.get('choices') or it.get('kind') == 'circle' or (it.get('work') or '').strip(): return False
    if it.get('inline_answer'): return False
    return True


def audit():
    out = {'double': [], 'fsingle': []}
    n = 0
    for slug in sorted(os.listdir(PAPERS)):
        d = os.path.join(PAPERS, slug)
        if not os.path.isdir(d) or slug == 'fluency': continue
        for f in sorted(os.listdir(d)):
            if not f.endswith('.json') or f == 'parts.json': continue
            P = json.load(open(os.path.join(d, f), encoding='utf-8'))
            for it in items(P):
                n += 1
                where = f'{slug}/{f} #{it.get("n")}'
                svg = it.get('svg') or ''
                q, qf = slots(svg)
                ans = str(it.get('paper_answer') or it.get('answer') or '')
                write = 'data-write="1"' in svg
                if (q or qf or write) and has_separate(it): out['double'].append(where)
                isfr = FRAC.match(ans) and not it.get('choices')
                if isfr:
                    # in the picture: a fraction answer needs a fraction slot (data-qf), not one plain box
                    if q and not qf: out['fsingle'].append(where + ' (one box in the picture)')
                    elif not q and not qf and has_separate(it) and not (it.get('kind') == 'fraction' and it.get('frac_boxes')):
                        out['fsingle'].append(where + ' (one answer box)')
    return n, out


if __name__ == '__main__':
    n, out = audit()
    print(f'{n} items; double (picture box + separate box): {len(out["double"])}; fraction as one box: {len(out["fsingle"])}')
    if '--list' in sys.argv:
        for k, v in out.items():
            for x in v: print(f'  {k}: {x}')
    sys.exit(1 if any(out.values()) else 0)
