"""Layout check for unit tests and diagnostic rungs (called by render_test.py after it prints them).

It runs check_layout.check_sheet (the lesson sheets' rules, measured on the real WeasyPrint boxes) on each printed
test, keeps the rules that apply to a test and adds the test rules:

  kept from check_layout.py: overflow, box-size, box-shape, num-size, center, split, space, grid, calc, box-fit,
                             numbers, text (banned words, US money words, UK spelling, em dash), slash fractions
  not applied (lesson-only):  exit ticket, self-check, link (player teacher wording), the lesson page caps
  test rules:   pages      at most 3 pages (FAIL); K-G2 over the design's 2 pages: WARN; a diagnostic rung 1 page
                key        the key printed on the same page plan as the test (same page count)
                one-cell   every item is one numbered cell, numbered 1, 2, 3 ... (no item split over pages)
"""
import os, re, sys
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import check_layout as CL
import render_sheet_weasy as RW
import render_sheet2 as R2
from tests import items as IT

SKIP = {'exit', 'selfcheck', 'link'}


def _pseudo_lesson(r):
    """the lesson-shaped dict check_sheet reads: grade, and the items as 'youdo' (their data-q is youdo-<i>)."""
    ys = []
    for it in r['its']:
        p = {k: v for k, v in it.items() if k in ('prompt', 'svg', 'work', 'a', 'wide', 'calc', 'multistep')}
        if re.search(r'\(\d+, \d+\)', p.get('prompt') or ''): p.setdefault('multistep', False)     # as render_test.item_cell: points on a graph need no grid paper
        p['prompt'] = IT.strip_keys(p.get('prompt', '')); p['work'] = IT.strip_keys(p.get('work', ''))
        ys.append(p)
    return dict(grade=r['grade'], youdo=ys, wedo=[], ido=[], exit=[], prereq=[], title='', wrm='')


def check_one(r):
    L = _pseudo_lesson(r)
    F = []
    doc = r.get('doc')
    if doc is None:
        return dict(name=f"{r['unit']} {r['test']}", findings=[dict(level='FAIL', page=0, label='', rule='print', msg='no document')], pages=0, cap=r['cap'])
    try:
        F = [f for f in CL.check_sheet(L, RW, R2, doc, r['rep'], r['html']) if f['rule'] not in SKIP and f['rule'] != 'pages']
    except Exception as e:
        import traceback
        F = [dict(level='FAIL', page=0, label='', rule='check', msg=f'{type(e).__name__}: {e}')]
        traceback.print_exc()
    # an exponent (10<sup>3</sup>) is small on purpose: check_layout reads it as a small digit beside the boxes
    for f in F:
        if f['rule'] == 'num-size' and f['label'].startswith('You Do '):
            k = int(f['label'].split()[-1]) - 1
            if 0 <= k < len(r['its']) and '<sup>' in (r['its'][k].get('work', '') + r['its'][k].get('prompt', '')):
                f['level'] = 'WARN'; f['msg'] += ' (an exponent: small on purpose)'
    n = len(doc.pages)
    if n > r['cap']:
        F.append(dict(level='FAIL', page=0, label='', rule='pages', msg=f'{n} pages, cap {r["cap"]}'))
    elif n > r.get('design', r['cap']):
        F.append(dict(level='WARN', page=0, label='', rule='pages', msg=f'{n} pages, the design table says {r["design"]} (big K-G2 type)'))
    if r.get('rep', {}).get('overflow'):
        pass                                           # (check_sheet reports it)
    kd = r.get('kdoc')
    if kd is None: F.append(dict(level='FAIL', page=0, label='', rule='key', msg='no answer key printed'))
    elif len(kd.pages) != n: F.append(dict(level='WARN', page=0, label='', rule='key', msg=f'key has {len(kd.pages)} answer pages, test has {n}'))
    # QC 15 Dec: a last page with one question on it, mostly empty (render_test.balance should have evened it out)
    mp = [m for m in r['rep'].get('map', []) if m['q'].startswith('youdo-')]
    if n > 1 and mp:
        last = [m for m in mp if m['p'] == n - 1]
        if len(last) == 1 and last[0]['b'] - last[0]['t'] < .5:
            F.append(dict(level='WARN', page=n, label='', rule='last-page', msg='the last page holds one question and is mostly empty'))
    # QC 15 Dec: a wide picture (number line, ruler, track, bar model) shrunk into a half-width cell
    import render_test as RT
    for i, it in enumerate(r['its']):
        hit = [m for m in mp if m['q'] == f'youdo-{i}']
        if hit and hit[0]['r'] - hit[0]['l'] < .6 and RT.wide_pic(str(it.get('svg') or '') + str(it.get('work') or '')):
            F.append(dict(level='WARN', page=hit[0]['p'] + 1, label=f'You Do {i + 1}', rule='pic-size',
                          msg='a wide picture in a half-width cell (it is hard to read)'))
    # every item cell is there once, in order
    got = [m['q'] for m in r['rep'].get('map', []) if m['q'].startswith('youdo-')]
    want = [f'youdo-{i}' for i in range(len(r['its']))]
    if sorted(set(got), key=lambda q: int(q.split('-')[1])) != want:
        F.append(dict(level='FAIL', page=0, label='', rule='one-cell', msg=f'items on the pages {sorted(set(got))} do not match the test ({len(want)} items)'))
    return dict(name=f"{r['unit']} {r['test']}", findings=F, pages=n, cap=r['cap'], items=len(r['its']))


def check_all(report):
    return [check_one(r) for r in report]


def n_fail(res):
    return sum(1 for r in res if any(f['level'] == 'FAIL' for f in r['findings']))


def summary(res):
    nf = n_fail(res)
    nw = sum(1 for r in res if not any(f['level'] == 'FAIL' for f in r['findings']) and r['findings'])
    return f'{len(res) - nf - nw} PASS, {nw} WARN only, {nf} FAIL of {len(res)} printed tests and rungs'


def report_text(res):
    out = ['Layout check']
    for r in res:
        F = CL._merge([dict(f) for f in r['findings']])
        nf = sum(1 for f in F if f['level'] == 'FAIL'); nw = len(F) - nf
        st = 'FAIL' if nf else ('WARN' if nw else 'PASS')
        out.append(f"{st}  {r['name']}  ({r['pages']}/{r['cap']} pages, {r.get('items', '?')} items)  {nf} FAIL, {nw} WARN")
        for f in F:
            n = f"  (x{f['n']})" if f.get('n', 1) > 1 else ''
            out.append(f"  {f['level']:<4}  p{f['page'] or '-':<2}  {f['rule']:<9}  {f['label'] or '-':<12}  {f['msg']}{n}")
    out.append(summary(res))
    return '\n'.join(out)
