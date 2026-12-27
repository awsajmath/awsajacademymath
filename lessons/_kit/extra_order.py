#!/usr/bin/env python3
"""Extra Practice goes from ★ to ★★★, with the same numbers on the slides and on the paper (audit 2, no. 31; Tim, 27 Dec: "Print them
on the paper too"). In each lesson:

  1. every Extra Practice problem has a star (extra_stars.json gives the ones that had none: {lesson: {problem id: 1, 2 or 3}})
  2. its slides stand in the order of the stars and are numbered 1, 2, 3 ...; what belongs to a slide number moves along: Guide,
     intro, notes, guide3 (Say, Ask, Look for) and the Materials lines. Problem ids and Steps keys stay as they are
  3. extra.html has every one of these problems, in that order, with the same numbers. A problem that was only on the board is
     built from the def files. Rows get the room they need, pages are filled again, and extra.pdf is printed

  python3 extra_order.py [slug ...]          python3 extra_order.py --check      1 if a lesson is out of order or its paper is different
  --slides: only the slides. --paper: only the papers whose order or numbers are not those of the slides. --print: only the PDFs of the lessons named
Run add_keys.py after it (the answer key goes by the problem ids)."""
import collections, glob, json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

B = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(B); sys.path[:0] = [os.path.join(B, 'lesson_challenge'), B]
import extra_new as XN, fit as F, students_say as SS
STARS = json.load(open(os.path.join(B, 'extra_stars.json'), encoding='utf-8'))
read = lambda f: open(f, encoding='utf-8').read()
def write(f, t): open(f, 'w', encoding='utf-8').write(t)
XP, FULL, BAR = 'Extra Practice', 950.0, 38.0
NUM, PROMPT = re.compile(r'(badge pb">)(\d+)'), re.compile(r'(<div class="prompt">)(★* ?)')
CELL = re.compile(r'class="((?:\w+ )*?)cell\b')


def slides(slug, t):
    """the Extra Practice slides of a page, in its order: [{i: place, q: problem id, n: number, s: stars, html}]"""
    ss = [m for m in XN.SEC.finditer(t)]; gp, gs = (SS.field(t, n)[2] for n in ('guideProblems', 'guideSlides')); out = []
    for i, m in enumerate(ss):
        if XN.bar(m[0]) != XP: continue
        p = PROMPT.search(m[0]); q = [k for k, v in gp.items() if gs[i] and v['html'] == gs[i]]
        out.append({'i': i, 'q': q[0] if q else None, 'n': int(NUM.search(m[0])[2]), 's': p[2].count('★'), 'html': m[0], 'at': m.span()})
    if any(not r['q'] for r in out):                                   # its Guide has other words on the slide: the id with its number that no other slide has
        used = {r['q'] for r in out}; f = os.path.join(LES, slug, 'extra.html'); on = re.findall(r'data-q="([\w-]+)"', read(f)) if os.path.exists(f) else []
        for r in out:
            if r['q']: continue
            c = [k for k, v in gp.items() if k not in used and v.get('label', '').startswith(f'{XP} {r["n"]}') and re.fullmatch(rf'{XP} {r["n"]}(?: ★+)?', v['label'])]
            c = c or [k for k in on if k not in used]
            if c: r['q'] = c[0]; used.add(c[0])
    return out


def order(slug, t):
    L = slides(slug, t); want = STARS.get(slug, {})
    for r in L: r['s'] = r['s'] or want.get(r['q']) or want.get(f'slide-{r["i"] + 1}') or 0
    return L, sorted(L, key=lambda r: (r['s'], r['i']))


def put_slides(slug):
    """the slides in order; None when they are already"""
    f = os.path.join(LES, slug, 'index.html'); t = read(f); L, S = order(slug, t)
    if not L: return None
    if any(not r['s'] for r in L): return 'a problem without a star: ' + ', '.join(str(r['q']) for r in L if not r['s'])
    at = [r['i'] for r in L]; assert at == list(range(at[0], at[0] + len(at))), 'the slides do not follow each other'
    new = []; names = ('guideProblems', 'guideSlides', 'guideIntros', 'notes'); gp, gs, gi, notes = (SS.field(t, n)[2] for n in names); old = json.dumps([gp, gs, gi, notes])
    for k, r in enumerate(S, 1):
        h = PROMPT.sub(lambda m: m[1] + '★' * r['s'] + ' ', NUM.sub(rf'\g<1>{k}', r['html'], count=1), count=1); new.append(h)
        if r['q'] in gp: gp[r['q']] = dict(gp[r['q']], label=f'{XP} {k} ' + '★' * r['s'])
    for v in (gs, gi, notes):
        part = [v[r['i']] for r in S]; v[at[0]:at[0] + len(at)] = part
    a, z = L[0]['at'][0], L[-1]['at'][1]; seps = [t[x['at'][1]:y['at'][0]] for x, y in zip(L, L[1:])] + ['']
    u = t[:a] + ''.join(h + s for h, s in zip(new, seps)) + t[z:]
    if json.dumps([gp, gs, gi, notes]) != old:
        for n, v in zip(names, (gp, gs, gi, notes)): u = XN.put(u, n, v)
    if u == t: return None
    write(f, u); move = {r['i'] + 1: at[0] + k for k, r in enumerate(S, 1) if r['i'] + 1 != at[0] + k}       # old slide number: new one
    if move:
        def g3(d):
            for e in d['slides']: e['n'] = move.get(e['n'], e['n'])
            d['slides'].sort(key=lambda e: e['n'])
        p = os.path.join(LES, 'guide3', slug + '.json')
        if os.path.exists(p): XN.edit_json(p, g3)
    return move


def materials(moves):
    """the Materials lines go by slide number"""
    by = collections.defaultdict(dict)
    for s, m in moves.items(): by[s.split('-')[0]][s] = m
    for g, M in by.items():
        f = os.path.join(LES, 'materials', 'problems', g + '.json'); d = json.load(open(f, encoding='utf-8'))
        for s, m in M.items():
            e = d['lessons'].get(s)
            if not e: continue
            new = lambda q: re.sub(r'\(slide (\d+)\)', lambda x: f'(slide {m.get(int(x[1]), int(x[1]))})', q)
            e['problems'] = {new(q): v for q, v in e['problems'].items()}
            for k in ('none', 'guessed'):
                if k in e: e[k] = [new(q) for q in e[k]]
        write(f, json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')


# ---- the paper
full = lambda c: ' full' in re.search(r'class="([^"]*)"', c)[1]
wide = lambda c: c if full(c) else CELL.sub(r'class="\1cell full', c, count=1)
def head(c, n, s):
    c = re.sub(r'(<span class="num">)\d+', rf'\g<1>{n}', c, count=1); st = f'<span class="stars">{"★" * s}</span>'
    return re.sub(r'<span class="stars">★*</span>', st, c, count=1) if 'class="stars"' in c[:900] else re.sub(r'(<span class="num">\d+</span>)', rf'\1{st}', c, count=1)


def fresh(L, q, n, s, x):
    """the printed cell of a problem that was only on the board"""
    import exit_match as EM, render_html as R, render_sheet2 as R2, render_sheet_weasy as W
    R.GRADE = R2.GRADE = L['grade']; p = dict(L['exit'][int(q[5:])] if q.startswith('exit') else L['youdo'][int(q[6:])], stars=s)
    c = W._paint_order(W._chrome_borders(R2._cap_minh_cells(R2._paper_minh(EM.built(q, p, n, 'youdo', True, R2, L['grade'])))))
    return EM.pictures(c, x)


def rows_of(slug, L, S):
    """[[cell, ...]]: the rows of the paper in the new order (2 halves next to each other share a row), and the ids that are new"""
    f = os.path.join(LES, slug, 'extra.html'); x = read(f); C = []; new = []
    for n, r in enumerate(S, 1):
        c = r['q'] and XN.cell_at(x, r['q'])
        if c: c = x[c[0]:c[1]]
        else: c = fresh(L, r['q'], n, r['s'], x); new.append(r['q'])
        C.append(head(c, n, r['s']))
    R = []
    for c in C:
        if R and len(R[-1]) == 1 and not full(R[-1][0]) and not full(c): R[-1].append(c)
        else: R.append([c])
    return [[wide(r[0])] if len(r) == 1 else r for r in R], new


def shell(x, pages, hint=None):
    """the paper with these pages: [[(height, row)]]"""
    a = x.index('<div class="page">'); z = F.end_of(x, a); pg = x[a:z]; last = x.rindex('<div class="page">'); end = F.end_of(x, last)
    b = pg.index('<div class="pbody fill"'); i = pg.index('>', b) + 1; j = F.end_of(pg, b); bar = re.search(r'<div class="bar sec-youdo">.*?</div>', x, re.S)[0]; out = ''; k = 0
    for n, P in enumerate(pages, 1):
        body = ''
        for h, r in P:
            body += f'<div style="height:{h:.3f}px" data-bi="{k}" class="blk  grow">{bar if not k else ""}<div class="row ">{"".join(r)}</div></div>'; k += 1
        out += re.sub(r'(class="pn[^"]*">)\d+', rf'\g<1>{n}', pg[:i], count=1) + body + '</div>' + pg[j:]
    return x[:a] + out + x[end:]


def paginate(rows, need, k=(1, .9)):
    """rows on pages by the room they need (a little less when that saves a page); each page is filled, but not more than its problems can use"""
    def pack(k):
        pages, cur, used = [], [], BAR
        for r, h in zip(rows, need):
            if cur and used + h * k > FULL: pages.append(cur); cur, used = [], 0
            cur.append((min(h, FULL), r)); used += h * k
        return pages + [cur]
    pages = min((pack(x) for x in k), key=len); out = []
    for n, P in enumerate(pages):
        bar = 0 if n else BAR; tot = sum(h for h, _ in P); k = (FULL - bar) / tot; k = min(k, 1.7)
        P = [[h * k, r] for h, r in P]; P[0][0] += bar; out.append(P)
    return out


def node(name, args, *more):
    parts = [args[i::4] for i in range(4) if args[i::4]]
    for r in ThreadPoolExecutor(4).map(lambda a: subprocess.run(['node', os.path.join(B, name), *more, *a], capture_output=True, text=True), parts):
        if r.returncode: print(name, r.stderr[-800:])
        yield from r.stdout.splitlines()


def same(slug, t=None):
    """the paper has the problems of the slides, in their order, with their numbers and stars"""
    f = os.path.join(LES, slug, 'extra.html'); S = slides(slug, t or read(os.path.join(LES, slug, 'index.html')))
    if not S: return True
    if not os.path.exists(f): return False
    x = read(f); on = [(m[1], int(m[2]), len(m[3] or '')) for m in re.finditer(r'data-q="([\w-]+)"[^>]*>(?:(?!data-q=).)*?<span class="num">(\d+)</span>(?:<span class="stars">(★*)</span>)?', x, re.S)]
    return on == [(r['q'], r['n'], r['s']) for r in S]


def lay(job):
    """a paper in the new order, its rows as high as they were guessed"""
    slug, L = job; f = os.path.join(LES, slug, 'extra.html'); S = slides(slug, read(os.path.join(LES, slug, 'index.html'))); x = read(f)
    try: R, new = rows_of(slug, L, S)
    except Exception as e: return slug, f'{type(e).__name__}: {e}', None
    y = shell(x, [[(FULL, r)] for r in R]); css = re.search(r'<link rel="stylesheet" href="\.\./(styles/[\w-]+\.css)"', y)
    if 'class="lch' in y and css and '.lch' not in read(os.path.join(LES, css[1])) + y[:y.index('<body')]:      # the first problem with A, B, C on this paper
        import render_sheet2 as R2
        y = y.replace('</head>', '<style data-lch>' + ' '.join(re.findall(r'^\.lch[^{]*\{[^}]*\}', read(R2.__file__), re.M)) + '</style></head>', 1)
    write(f, y); return slug, None, new


def papers(slugs):
    import lessons as LS, build as BU
    by = BU.by_folder(LS.LESSONS, slugs); fresh_ids = {}; todo = []
    with ProcessPoolExecutor(4) as ex:
        for s, bad, new in ex.map(lay, [(s, by.get(s)) for s in slugs], chunksize=4):
            if bad: print('  NOT DONE', s, bad)
            else: todo.append(s); fresh_ids[s] = new
    if not todo: return
    path = lambda s: os.path.join(LES, s, 'extra.html'); need = {}
    for l in node('measure_rows.js', [path(s) for s in todo]):
        d = json.loads(l); need[os.path.basename(os.path.dirname(d['f']))] = d['need']
    def split(s, need, k=(1, .9)):
        x = read(path(s)); R = []
        for q in re.finditer(r'<div style="height:[\d.]+px" data-bi="\d+"[^>]*>', x):
            b = x[q.start():F.end_of(x, q.start())]; R.append([b[slice(*XN.cell_at(b, y))] for y in re.findall(r'data-q="([\w-]+)"', b)])
        write(path(s), shell(x, paginate(R, need, k)))
    for s in todo: split(s, need[s])
    ids = lambda s: ','.join(re.findall(r'data-q="([\w-]+)"', read(path(s))))
    for turn in range(3):                                              # a row that is still too low gets more room, on the next page when this one is full
        over = {}
        for l in node('balance_rows.js', [f'{path(s)}@{ids(s)}' for s in (todo if not turn else again)]):
            m = re.match(r'(\S+)/(\S+?)/extra\.html.*STILL OVER: (.*)', l)
            if m and m[3] != '-': over[m[2]] = m[3].split()
        again = list(over)
        if not over: break
        for s, qs in over.items():
            Q = [re.findall(r'data-q="([\w-]+)"', b) for b in re.split(r'(?=<div style="height:[\d.]+px" data-bi=)', read(path(s)))[1:]]
            need[s] = [min(FULL, h * 1.35) if set(q) & set(qs) else h for h, q in zip(need[s], Q)]; split(s, need[s], (1,))
    for s in again: print('  STILL OVER', s, over[s])
    list(node('balance_rows.js', [f'{path(s)}@{ids(s)}' for s in todo], '--grow'))
    prints(todo); print(len(todo), 'papers,', sum(map(len, fresh_ids.values())), 'problems that were only on the board')


def prints(slugs):
    with ProcessPoolExecutor(4) as ex: bad = [r for r in ex.map(F.prints, [(s, 'extra.html') for s in slugs], chunksize=4) if r]
    for b in bad: print('  NOT PRINTED', b)


def main():
    a = sys.argv[1:]; S = [s for s in a if s[0] != '-'] or sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(LES, '*', 'extra.html')))
    if '--print' in a: return prints(S)
    if '--check' in a:
        bad = []
        for s in S:
            L = slides(s, read(os.path.join(LES, s, 'index.html'))); why = ('no star' if any(not r['s'] for r in L) else 'order' if [r['s'] for r in L] != sorted(r['s'] for r in L)
                                                                            else 'numbers' if [r['n'] for r in L] != list(range(1, len(L) + 1)) else '' if same(s) else 'the paper')
            if why: bad.append(f'{s} ({why})')
        print(f'{len(bad)} of {len(S)} lessons: Extra Practice is not in order', *bad[:12], sep='\n  '); return bool(bad)
    if '--paper' not in a:
        moves = {}; n = 0
        for s in S:
            r = put_slides(s)
            if isinstance(r, str): print('  NOT DONE', s, r)
            elif r is not None: n += 1; moves[s] = r
        materials({s: m for s, m in moves.items() if m}); print(n, 'lessons: slides in order')
    if '--slides' not in a: papers([s for s in S if not same(s)])


if __name__ == '__main__': sys.exit(main())
