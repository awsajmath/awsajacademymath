#!/usr/bin/env python3
"""The student sheet: the challenge problem comes before the exit ticket (audit 2, no. 23, 27 Dec).

A challenge with no room on the You Do pages had a page of its own after the exit ticket, half of it empty. Here the exit
ticket moves under it, on the same last page, at the size it had. The room it leaves goes to the You Do problems: a page
with only one problem takes the last row of the page before it, when that page has three or more rows. Then every picture on
those pages grows into its box (balance_rows.js) and sheet.pdf is printed again (fit.py). Words, numbers, answers and the
number of pages do not change (4 sheets with an exit ticket alone on its page get one page less).

  python3 challenge_above_exit.py [slug ...]      python3 challenge_above_exit.py --check      1 if a sheet has a problem after its exit ticket"""
import glob, json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

B = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(B)
sys.path[:0] = [os.path.join(B, 'lesson_challenge'), B]
import extra_new as XN, fit as F
PAGE = '<div class="pbody fill"'
HIGH = re.compile(r'^<div style="height:([\d.]+)px"')
QS = re.compile(r'data-q="([\w-]+)"')


def after(x):
    """the challenge that is printed after the exit ticket"""
    e = x.rfind('data-q="exit')
    return next((m[1] for m in QS.finditer(x) if m[1].startswith('youdo') and m.start() > e), None) if e > 0 else None


def body(x, at):
    a = x.rindex(PAGE, 0, at); return x.index('>', a) + 1, F.end_of(x, a) - len('</div>')


def blocks(s):
    i, out = 0, []
    while (i := s.find('<div', i)) >= 0: j = F.end_of(s, i); out.append(s[i:j]); i = j
    return out


high = lambda b: float(HIGH.match(b)[1])
tall = lambda b, h: HIGH.sub(f'<div style="height:{h:.3f}px"', b)
def fill(bs, h):
    k = h / sum(map(high, bs)); return [tall(b, high(b) * k) for b in bs]


def move(x):
    """the sheet with the exit ticket under the challenge; the problems on the pages that changed"""
    q = after(x); e = x.rfind('data-q="exit'); (a, z), (c, d) = body(x, e), body(x, x.index(f'data-q="{q}"'))
    P, Q = blocks(x[a:z]), blocks(x[c:d]); full = sum(map(high, P))
    assert len(Q) == 1 and 'data-q="exit' in P[-1] and all(map(HIGH.match, P + Q)), 'not the pages this script knows'
    ex = P.pop(); ch = Q[0]; h = high(ex); P = [p for p in P if QS.search(p)]
    if 'data-q="youdo' in ''.join(P) or 'sec-youdo' in x[:a]: ch = re.sub(r'<div class="bar sec-youdo">.*?</div>', '', ch, count=1, flags=re.S)
    full = max(full, 950.48)
    if 'class="cut"' in ex and h > .6 * full: h = full / 2
    if not P:                                                         # the exit ticket stood alone on its page: one page less
        full = max(full, 950.48); h = min(h, full / 2); i = x.rindex('<div class="page">', 0, c)
        return x[:a] + tall(ch, full - h) + tall(ex, h) + x[z:i] + x[F.end_of(x, i):], [q]
    last = tall(ch, full - h) + tall(ex, h); parts = []
    if len(P) == 1:
        b = x.rfind(PAGE, 0, x.rindex(PAGE, 0, a))
        if b >= 0:
            b0, b1 = body(x, b + len(PAGE) + 1); R = blocks(x[b0:b1])
            if len(R) > 2 and all(map(HIGH.match, R)) and re.search(r'data-q="(?:youdo|wedo)', R[-1]) and high(R[-1]) < .62 * full:
                P.insert(0, R.pop()); parts = [(b0, b1, ''.join(fill(R, full)))]
    n = [high(p) for p in P]; P = fill(P, full)
    for s, t, new in sorted(parts + [(a, z, ''.join(P)), (c, d, last)], reverse=True): x = x[:s] + new + x[t:]
    pages = [body(x, x.index(f'data-q="{QS.search(P[-1])[1]}"'))] + ([body(x, x.index(f'data-q="{QS.search(parts[0][2])[1]}"'))] if parts else [])
    return x, [y for s, t in pages for y in QS.findall(x[s:t]) if not y.startswith('exit')] + [q]


def one(s):
    p = os.path.join(LES, s, 'sheet.html'); x = open(p, encoding='utf-8').read()
    if not after(x): return None
    try: y, qs = move(x)
    except AssertionError as e: return s, str(e)
    open(p, 'w', encoding='utf-8').write(y); return s, qs


def main():
    S = [a for a in sys.argv[1:] if a[0] != '-'] or sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(LES, '*', 'sheet.html')))
    if '--check' in sys.argv:
        bad = [s for s in S if after(open(os.path.join(LES, s, 'sheet.html'), encoding='utf-8').read())]
        print(f'{len(bad)} sheets with a problem after the exit ticket', *bad[:10]); sys.exit(bool(bad))
    keep = {}
    for s in S:
        x = open(os.path.join(LES, s, 'sheet.html'), encoding='utf-8').read(); keep[s] = {q: x[slice(*XN.cell_at(x, q))] for q in QS.findall(x) if q.startswith('exit')}
    R = [r for r in map(one, S) if r]; done = {s: q for s, q in R if isinstance(q, list)}
    for s, q in R:
        if s not in done: print('  NOT DONE', s, q)
    A = [f'{os.path.join(LES, s, "sheet.html")}@{",".join(q)}' for s, q in done.items()]
    run = lambda a: subprocess.run(['node', os.path.join(B, 'balance_rows.js'), *a], capture_output=True, text=True)
    for more in ([], ['--grow']):
        for r in ThreadPoolExecutor(4).map(lambda a: run(more + a), [A[i::4] for i in range(4) if A[i::4]]):
            if r.returncode: print(r.stderr[-600:])
            for l in r.stdout.splitlines():
                if 'STILL OVER' in l and not l.rstrip().endswith('OVER: -'): print('  ', l.replace(LES + '/', ''))
    for s in done:                                                     # the exit ticket stays as it was: --grow makes every picture on a page larger
        p = os.path.join(LES, s, 'sheet.html'); x = open(p, encoding='utf-8').read()
        for q, c in keep[s].items(): a, z = XN.cell_at(x, q); x = x[:a] + c + x[z:]
        open(p, 'w', encoding='utf-8').write(x)
    with ProcessPoolExecutor(4) as ex: bad = [r for r in ex.map(F.prints, [(s, 'sheet.html') for s in done], chunksize=4) if r]
    print(len(done), 'sheets,', len(done) - len(bad), 'printed'); [print('  NOT PRINTED', b) for b in bad]


if __name__ == '__main__': main()
