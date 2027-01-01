#!/usr/bin/env python3
"""The printed pages of the challenge problems, after run.py (it leaves the list in /tmp/lc_fit.json):

  1. a problem that was added gets a row on its page when every row there stays at least ROW px high, else a page of its own:
     the empty back of the last sheet of paper (the upper half for You Do, because the exit ticket is cut off below)
  2. balance_rows.js gives each row the room it needs; a problem that still runs over its row moves to a page of its own too
  3. sheet.pdf and extra.pdf are printed again, and the lesson's sheetMap (where each problem sits) is measured again

    python3 fit.py [slug ...]        python3 fit.py --print [slug ...]   only step 3"""
import shutil, json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); LES = os.path.dirname(B)
sys.path[:0] = [HERE, B]
ROW = {1: 300, 0: 180}        # a page of its own costs no paper when the number of pages is odd
BLK = re.compile(r'<div style="height:([\d.]+)px" data-bi="(\d+)"[^>]*>')


def end_of(x, i):
    d = 0
    for m in re.finditer(r'<div\b|</div>', x[i:]):
        d += 1 if m[0] != '</div>' else -1
        if d == 0: return i + m.end()


def rows(x, q):
    """the rows of the page of problem q: [(start, height, has You Do problems, is new)], the start of its row"""
    at = x.index(f'data-q="{q}"'); a = x.rindex('<div class="pbody fill"', 0, at); z = end_of(x, a); out = []; i = x.index('>', a) + 1
    while (m := BLK.match(x, i)) and i < z:
        e = end_of(x, i); s = x[i:e]; out.append([i, float(m[1]), 'data-q="youdo' in s and 'data-level' not in m[0], 'data-new' in m[0], e]); i = e
    return out


def heights(x, hs):
    for i, h in sorted(hs, reverse=True): x = x[:i] + re.sub(r'^<div style="height:[\d.]+px"', f'<div style="height:{h:.3f}px"', x[i:i + 60]) + x[i + 60:]
    return x


def own_page(x, q, f):
    """the problem's row on a new last page"""
    r = next(r for r in rows(x, q) if x[r[0]:r[4]].count(f'data-q="{q}"')); blk = x[r[0]:r[4]]
    if len(re.findall(r'data-q="[\w-]+"', blk)) == 2:                  # half of a row: the other problem gets the whole row
        i = blk.rindex('<div', 0, blk.index(f'data-q="{q}"')); j = end_of(blk, i); c = blk[i:j]; wide = lambda t: t if re.search(r'class="[^"]*\bfull\b', t[:300]) else re.sub(r'class="([^"]*?)\bcell\b', r'class="\1cell full', t, count=1)
        k = blk[:i] + blk[j:]; at = k.rindex('<div', 0, k.index('data-q="')); x = x[:r[0]] + k[:at] + wide(k[at:]) + x[r[4]:]
        n = max(map(int, re.findall(r'data-bi="(\d+)"', x))) + 1; blk = f'<div style="height:200.000px" data-bi="{n}" class="blk  grow"><div class="row ">{wide(c)}</div></div>'
    elif len(rows(x, q)) > 1:
        x = x[:r[0]] + x[r[4]:]; y = re.findall(r'data-q="(youdo-\d+)"', x[:r[0]])
        if y: x = grow_back(x, y[-1])
    else: return x                                                     # it has the page for itself already
    a = x.rindex('<div class="page"'); z = end_of(x, a); pg = x[a:z]; n = int(re.search(r'class="pn[^"]*">(\d+)', pg)[1])
    b = pg.index('<div class="pbody fill"'); i = pg.index('>', b) + 1; j = end_of(pg, b)
    bar = re.search(r'<div class="bar sec-youdo">.*?</div>', x, re.S)[0]; bar = re.sub(r'<span class="hint">.*?</span>', '<span class="hint">★★★ challenge</span>', bar, flags=re.S)
    h = 470 if f == 'sheet.html' else 620
    blk = re.sub(r'^<div style="height:[\d.]+px"', f'<div style="height:{h}.000px"', blk); blk = re.sub(r'(<div style[^>]*>)', lambda m: m[1] + bar, blk, count=1)
    pg = pg[:i] + blk + '</div>' + pg[j:]; pg = re.sub(r'(class="pn[^"]*">)\d+', rf'\g<1>{n + 1}', pg)
    return x[:z] + pg + x[z:]


def place(job):
    s, f, q, mode = job; p = os.path.join(LES, s, f); x = open(p, encoding='utf-8').read()
    if mode != 'add' or 'data-new="1"' not in x: return
    R = rows(x, q); y = [r for r in R if r[2] and not r[3]]; avail = sum(r[1] for r in y)
    if y and avail / (len(y) + 1) >= ROW[x.count('<div class="page"') % 2]:
        k = len(y) / (len(y) + 1); x = heights(x, [(r[0], r[1] * k if not r[3] else avail / (len(y) + 1)) for r in R if r[2]])
    else: x = own_page(x, q, f)
    open(p, 'w', encoding='utf-8').write(x)


def squeezed(job, was):
    """a picture of another problem on the paper got much smaller than it was: the new problem needs a page of its own"""
    s, f, q, _ = job; at = q; now = open(os.path.join(LES, s, f), encoding='utf-8').read(); W = []
    for t in (was, now):
        d = {}
        for m in re.finditer(r'data-q="([\w-]+)"|<svg\b[^>]*?data-wp="\d+"[^>]*>', t):
            if m[1]: at = m[1]; d[at] = []
            elif at != q: w = re.search(r'style="[^"]*?(?<![-\w])width:([\d.]+)px', m[0]); d[at].append(float(w[1]) if w else 0)
        W.append(d)
    return any(a and b < .75 * a for k, v in W[0].items() if k != q for a, b in zip(v, W[1].get(k, [])))


def lines(jobs, *more):
    """fit_lines.js: the lines and the picture of each new problem fill its row; gives the ones that have no room"""
    args = {}; over = set()
    for s, f, q, _ in jobs: args.setdefault(os.path.join(LES, s, f), []).append(q)
    A = [f'{p}@{",".join(q)}' for p, q in args.items()]
    for r in ThreadPoolExecutor(4).map(lambda a: subprocess.run(['node', os.path.join(HERE, 'fit_lines.js'), *more, *a], capture_output=True, text=True), [A[i::4] for i in range(4) if A[i::4]]):
        if r.returncode: print(r.stderr[-600:])
        for l in r.stdout.splitlines():
            if os.environ.get('SHOW'): print(l.replace(LES + '/', ''))
            m = re.match(r'(\S+)/(\S+?)/(\w+\.html) (\S+) OVER', l)
            if m: over.add((m[2], m[3], m[4]))
    return over


def balance(jobs, *more):
    """balance_rows.js over the pages, 4 at a time; the problems that still run over their row. A problem added to a page: the
    pictures of the others there may get smaller too"""
    args = {}
    for s, f, q, mode in jobs:
        p = os.path.join(LES, s, f); a = args.setdefault(p, []); a.append(q)
        if mode == 'add':
            x = open(p, encoding='utf-8').read(); R = rows(x, q); a += [y for y in re.findall(r'data-q="(youdo-\d+)"', x[R[0][0]:R[-1][4]]) if y != q]
    A = [f'{p}@{",".join(q)}' for p, q in args.items()]; parts = [A[i::4] for i in range(4) if A[i::4]]; over = set()
    run = lambda a: subprocess.run(['node', os.path.join(B, 'balance_rows.js'), *more, *a], capture_output=True, text=True)
    for r in ThreadPoolExecutor(4).map(run, parts):
        if r.returncode: print(r.stderr[-600:])
        for l in r.stdout.splitlines():
            m = re.match(r'(\S+)/(\S+?)/(\w+\.html).*STILL OVER: (.*)', l)
            if m and m[4] != '-': over |= {(m[2], m[3], q) for q in m[4].split()}
            m = re.match(r'(\S+)/(\S+?)/(\w+\.html) two columns: (.*) smaller boxes: (.*) STILL', l)
            if m and (m[4], m[5]) != ('-', '-'): over |= {(s, f, q) for s, f, q, _ in jobs if (s, f) == (m[2], m[3])}      # the other problems had to give too much
    return over


def prints(job):
    s, f = job; import reprint_text as RT, students_say as SS, answer_boxes as AB
    from weasyprint.text.fonts import FontConfiguration
    p = os.path.join(LES, s, f)
    if f == 'extra.html':                                              # the problems are numbered 1, 2, 3 in the order on the paper
        x = open(p, encoding='utf-8').read(); n = iter(range(1, 99)); y = re.sub(r'(class="num">)\d+', lambda m: m[1] + str(next(n)), x)
        if y != x: open(p, 'w', encoding='utf-8').write(y)
    fc = FontConfiguration(); rep = RT.measure(p, fc)
    if rep['overflow']: return f'{s}/{f}: runs over on page {rep["overflow"]}'
    if f == 'sheet.html':
        ip = os.path.join(LES, s, 'index.html'); t = open(ip, encoding='utf-8').read(); a, e, old = SS.field(t, 'sheetMap')
        if old != rep['map']: open(ip, 'w', encoding='utf-8').write(t[:a] + json.dumps(rep['map'], ensure_ascii=False) + t[e:])
    try: AB.reprint(p, fc)
    except Exception as e: return f'{s}/{f}: {type(e).__name__} {e}'


def main():
    only = [a for a in sys.argv[1:] if a[0] != '-']; own = '--own' in sys.argv      # --own slug/sheet.html ...: these papers again, with the new problem on a page of its own
    jobs = [j for j in json.load(open('/tmp/lc_fit.json')) if not only or (f'{j[0]}/{j[1]}' if own else j[0]) in only]
    if '--print' not in sys.argv:
        keep = lambda j: os.path.join('/tmp/lc_was', j[0], j[1])               # the papers as run.py left them
        if own:
            for j in jobs: shutil.copy(keep(j), os.path.join(LES, j[0], j[1]))
        was = {tuple(j[:2]): open(os.path.join(LES, j[0], j[1]), encoding='utf-8').read() for j in jobs}
        for j in jobs: os.makedirs(os.path.dirname(keep(j)), exist_ok=True); open(keep(j), 'w', encoding='utf-8').write(was[tuple(j[:2])])
        for j in jobs: place(j)
        over = {tuple(j[:3]) for j in jobs} if own else lines(jobs); over |= set() if own else balance(jobs); OWN = open(os.path.join(HERE, 'own_page.txt'), encoding='utf-8').read().split('\n'); over |= {tuple(j[:3]) for j in jobs if f'{j[0]}/{j[1]}' in OWN}; over |= {tuple(j[:3]) for j in jobs if squeezed(j, was[tuple(j[:2])])}; again = [j for j in jobs if tuple(j[:3]) in over ]
        for j in again:
            p = os.path.join(LES, j[0], j[1]); x = was[tuple(j[:2])]
            open(p, 'w', encoding='utf-8').write(own_page(x, j[2], j[1]))
        left = set()
        if again: lines(again, '--force'); left = balance(again)
        left |= {o for o in over if o not in {tuple(j[:3]) for j in again}}; left &= {tuple(j[:3]) for j in jobs}
        print(len(jobs), 'problems,', len(again), 'moved to their own page,', len(left), 'still over'); [print('  OVER', *o) for o in sorted(left)]
    P = sorted({(j[0], j[1]) for j in jobs})
    with ProcessPoolExecutor(4) as ex:
        bad = [r for r in ex.map(prints, P, chunksize=4) if r]
        for room in (8, 16, 24):                                   # the PDF printer needs a little more room than the browser
            more = {tuple(r.split(':')[0].split('/')) for r in bad if 'runs over' in r}
            if not more: break
            balance([j for j in jobs if tuple(j[:2]) in more], f'--room={room}')
            bad = [r for r in bad if 'runs over' not in r] + [r for r in ex.map(prints, sorted(more)) if r]
        more = {tuple(r.split(':')[0].split('/')) for r in bad if 'runs over' in r}                     # still over: a page of its own
        if more and '--print' not in sys.argv:
            last = [j for j in jobs if tuple(j[:2]) in more]
            for j in last: open(os.path.join(LES, j[0], j[1]), 'w', encoding='utf-8').write(own_page(was[tuple(j[:2])], j[2], j[1]))
            lines(last, '--force'); balance(last); bad = [r for r in bad if 'runs over' not in r] + [r for r in ex.map(prints, sorted(more)) if r]
        if '--print' not in sys.argv and not own:                      # the printer needed more room for a neighbour than the browser: a page of its own
            from xscan import covered
            hit = {x for x, c in zip(P, ex.map(covered, *zip(*P), chunksize=4)) if c}; last = [j for j in jobs if tuple(j[:2]) in hit]
            for j in last: open(os.path.join(LES, j[0], j[1]), 'w', encoding='utf-8').write(own_page(was[tuple(j[:2])], j[2], j[1]))
            if last: lines(last, '--force'); balance(last); bad += [r for r in ex.map(prints, sorted(hit)) if r]; print(len(last), 'more moved to their own page:', *(f'{a}/{b}' for a, b in sorted(hit))); [print('  LOOK', *x) for x, c in zip(sorted(hit), ex.map(covered, *zip(*sorted(hit)))) if c]
    print(len(P) - len(bad), 'papers printed'); [print('  NOT PRINTED', r) for r in bad]


def grow_back(x, q):
    """the rows of the page of problem q fill it again"""
    a = x.rindex('<div class="pbody fill"', 0, x.index(f'data-q="{q}"')); m = re.match(r'<div class="pbody fill" style="height:([\d.]+)px', x[a:])
    R = rows(x, q); mine = [r for r in R if r[2]]; k = (float(m[1]) - sum(r[1] for r in R if not r[2])) / sum(r[1] for r in mine)
    return heights(x, [(r[0], r[1] * k) for r in mine]) if k > 1 else x


if __name__ == '__main__': main()
