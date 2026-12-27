#!/usr/bin/env python3
"""Extra Practice goes from ★ to ★★★, with the same numbers on the slides and on the paper (audit 2, no. 31; Tim, 27 Dec: "Print them
on the paper too"). In each lesson:

  1. every Extra Practice problem has a star (extra_stars.json gives the ones that had none: {lesson: {problem id: 1, 2 or 3}})
  2. its slides stand in the order of the stars and are numbered 1, 2, 3 ...; what belongs to a slide number moves along: Guide,
     intro, notes, guide3 (Say, Ask, Look for) and the Materials lines. Problem ids and Steps keys stay as they are
  3. extra.html has every one of these problems, in that order, with the same numbers. A problem that was only on the board is
     built from the def files. Rows get the room they need, pages are filled again, and extra.pdf is printed

  python3 extra_order.py [slug ...]          python3 extra_order.py --check      1 if a lesson is out of order, its paper is different or its Guide words are on another slide
  --slides: only the slides. --paper: only the papers whose order or numbers are not those of the slides. --print: only the PDFs of the lessons named.
  --fit: the lessons named: pictures fill their room, problems that run over as the printer lays them out get more, then the PDFs
Run add_keys.py after it (the answer key goes by the problem ids)."""
import collections, difflib, glob, html, json, os, re, subprocess, sys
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


def guide_off(slug, t):
    """the slides whose guide3 words belong to another Extra Practice slide: "right" is the answer of that slide and not at all their own
    (27 Dec: a merge had left 63 lessons with the words in the old order). One alone can be chance (two problems with nearly the same answer)"""
    p = os.path.join(LES, 'guide3', slug + '.json')
    if not os.path.exists(p): return []
    word = lambda x: re.sub(r'\W+', '', html.unescape(re.sub(r'<[^>]+>', '', x or ''))).lower(); like = lambda a, b: difflib.SequenceMatcher(None, a, b).ratio()
    E = {e['n']: word(e.get('look_for', {}).get('right')) for e in json.loads(read(p))['slides']}
    A = {r['i'] + 1: word(a[1]).removeprefix('answer') for r in slides(slug, t) for a in [re.search(r'class="answer"[^>]*>(.*?)</div>', r['html'], re.S)] if a}
    off = [n for n, a in A.items() if E.get(n) and like(a, E[n]) < .6 and any(o != n and b == E[n] for o, b in A.items())]
    return off if len(off) > 1 else []


def no_line(slug, L, M={}):
    """the Extra Practice slides without a Materials line (or a "none")"""
    g = slug.split('-')[0]; f = os.path.join(LES, 'materials', 'problems', g + '.json')
    if g not in M: M[g] = json.loads(read(f))['lessons'] if os.path.exists(f) else {}
    e = M[g].get(slug); have = ' '.join([*e['problems'], *e.get('none', [])]) if e else ''
    return [r['i'] + 1 for r in L if e and f"(slide {r['i'] + 1})" not in have]


# ---- the paper
full = lambda c: ' full' in re.search(r'class="([^"]*)"', c)[1]
wide = lambda c: c if full(c) else CELL.sub(r'class="\1cell full', c, count=1)
def head(c, n, s):
    c = re.sub(r'(<span class="num">)\d+', rf'\g<1>{n}', c, count=1); st = f'<span class="stars">{"★" * s}</span>'
    if 'class="cband chead"' in c[:400]:                               # squared paper under the question: the stars stand in its line; 4 columns are as wide as the page
        if 'class="stars"' not in c[:900]: c = c.replace('<div class="cpr">', f'<div class="cpr">{st} ', 1)
        if full(c) and 'flex:none' not in c[:300]: c = re.sub(r'^(<div [^>]*?style=")', r'\1flex:none;width:709px;', c, count=1).replace('<div class="csub">', f'<div class="csub" style="flex:none;width:{709 // max(1, c.count(chr(34) + "csub" + chr(34)))}px">')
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


def room(x): return min([FULL] + [float(h) for h in re.findall(r'class="pbody fill" style="height:([\d.]+)px', x)])      # a title of 2 lines leaves less


def paginate(rows, need, k=(1, .9), full=FULL):
    """rows on pages by the room they need (a little less when that saves a page); each page is filled, but not more than its problems can use"""
    def pack(k):
        pages, cur, used = [], [], BAR
        for r, h in zip(rows, need):
            if cur and used + h * k > full: pages.append(cur); cur, used = [], 0
            cur.append((min(h, full), r)); used += h * k
        return pages + [cur]
    pages = min((pack(x) for x in k), key=len); out = []
    for n, P in enumerate(pages):
        bar = 0 if n else BAR; tot = sum(h for h, _ in P); k = (full - bar) / tot; k = min(k, 1.7)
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
    x = read(f); on = [(m[1], int(m[2]), len(m[3] or '')) for m in re.finditer(r'data-q="([\w-]+)"[^>]*>(?:(?!data-q=).)*?<span class="num">(\d+)</span>(?:<div class="cpr">)?(?:<span class="stars">(★*)</span>)?', x, re.S)]
    return on == [(r['q'], r['n'], r['s']) for r in S]


BY = {}                                                                # {slug: lesson of the def files}; the helpers below share it
def lay(slug):
    """a paper in the new order, its rows as high as they were guessed"""
    L = BY.get(slug); f = os.path.join(LES, slug, 'extra.html'); S = slides(slug, read(os.path.join(LES, slug, 'index.html'))); x = read(f)
    try: R, new = rows_of(slug, L, S)
    except Exception as e: return slug, f'{type(e).__name__}: {e}', None
    y = shell(x, [[(FULL, r)] for r in R]); css = re.search(r'<link rel="stylesheet" href="\.\./(styles/[\w-]+\.css)"', y)
    if 'class="lch' in y and css and '.lch' not in read(os.path.join(LES, css[1])) + y[:y.index('<body')]:      # the first problem with A, B, C on this paper
        import render_sheet2 as R2
        y = y.replace('</head>', '<style data-lch>' + ' '.join(re.findall(r'^\.lch[^{]*\{[^}]*\}', read(R2.__file__), re.M)) + '</style></head>', 1)
    write(f, y); return slug, None, new


path = lambda s: os.path.join(LES, s, 'extra.html')
ids = lambda s: ','.join(re.findall(r'data-q="([\w-]+)"', read(path(s))))
def split(s, need, k=(1, .9)):
    x = read(path(s)); R = []
    for q in re.finditer(r'<div style="height:[\d.]+px" data-bi="\d+"[^>]*>', x):
        b = x[q.start():F.end_of(x, q.start())]; R.append([b[slice(*XN.cell_at(b, y))] for y in re.findall(r'data-q="([\w-]+)"', b)])
    write(path(s), shell(x, paginate(R, need, k, room(x))))


def norm(x):
    """every picture of the paper has its own number (data-wp, for balance_rows.js and printed_over) and a size with its own shape"""
    d = 0; top = []
    for m in re.finditer(r'<svg\b[^>]*>|</svg>', x):
        if m[0] == '</svg>': d -= 1; continue
        if not d: top.append(m)
        d += not m[0].endswith('/>')
    n = max([int(v) for v in re.findall(r'data-wp="(\d+)"', x)] or [0]); out = []; at = 0; had = set()
    for m in top:
        s = m[0]; vb = re.search(r'viewBox="([-\d. ]+)"', s)
        wp = re.search(r' data-wp="(\d+)"', s)
        if not wp or wp[1] in had: n += 1; s = f'<svg data-wp="{n}"' + (s.replace(wp[0], '', 1) if wp else s)[4:]
        had.add(wp[1] if wp else str(n))
        w, h = (re.search(rf'[;" ]{k}:([\d.]+)px', s) for k in ('width', 'height'))
        if vb and w and h:
            _, _, a, b = map(float, vb[1].split()); W, H = float(w[1]), float(h[1])
            if abs(W / H / (a / b) - 1) > .06:                         # a size left from another picture
                cls = re.findall(r'<div\b[^>]*data-q="[^>]*class="([^"]*)"', x[:m.start()]); cap = 600 if cls and 'full' in cls[-1] else 310
                W2 = min(max(W, H * a / b), cap); H2 = W2 * b / a
                if H2 > max(H, 200): H2 = max(H, 200); W2 = H2 * a / b
                s = re.sub(r'([;" ]width:)[\d.]+px', rf'\g<1>{W2:.1f}px', s, count=1); s = re.sub(r'([;" ]height:)[\d.]+px', rf'\g<1>{H2:.1f}px', s, count=1)
        out += [x[at:m.start()], s]; at = m.end()
    return whole(''.join(out) + x[at:])


def whole(x):
    """a number at the top of a picture is drawn whole (the printer cuts it at the edge of the picture)"""
    def one(m):
        s = m[0]; vb = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', s); w, h = (re.search(rf'([;" ]{k}:)([\d.]+)px', s[:s.index('>')]) for k in ('width', 'height'))
        if 'transform' in s or s.count('<svg') > 1 or not (vb and w and h): return s
        tops = [float(y[1]) - .8 * float(z[1]) for a in re.findall(r'<text\b([^>]*)>', s) if 'baseline' not in a for y, z in [(re.search(r' y="([-\d.]+)"', a), re.search(r'font-size="([\d.]+)', a))] if y and z]
        up = float(vb[2]) - min(tops, default=1e9)
        if up < 1.5: return s
        up += 2; H = float(vb[4])
        s = s.replace(vb[0], f'viewBox="{vb[1]} {float(vb[2]) - up:g} {vb[3]} {H + up:g}"', 1); return s.replace(h[0], f'{h[1]}{float(h[2]) * (H + up) / H:.1f}px', 1)
    return re.sub(r'<svg\b[^>]*>.*?</svg>', one, x, flags=re.S)


WHY = '<div class="why" style="margin:1.5mm 1.5mm .5mm;text-align:left;font:400 13pt/1.3 Andika,sans-serif">{}<p style="margin:.5mm 0 0;border:.5mm solid #111;border-radius:2mm;height:12mm;background:#fff"></p><!--/why--></div>'


def reasons(x):
    """a reason gets a box to write in, not a blank of three letters; the stars stand beside the number; True and False stay together"""
    x = re.sub(r'(<span class="num">\d+</span>)(<span class="stars">★+</span>)<div class="cpr">', r'\1<div class="cpr">\2 ', x)
    x = re.sub(r'(<p class="frame"[^>]*>(?!<span class="pick")(?:(?!</p>|class="pick"|class="nw">\s*$).)*?[^<>\s](?:(?!</p>|class="pick").)*?)(<span class="pick"[^>]*>(?:True|Yes)</span>) (<span class="pick"[^>]*>(?:False|No)</span>)(?=</p>)',
               r'\1<span style="white-space:nowrap">\2 \3</span>', x)                # both choices stay side by side
    x = re.sub(r'<p class="frame"[^>]*>([^<>]*because) ___\.</p>(?:<div class="wline"></div>)*', lambda m: WHY.format(m[1]), x)
    return re.sub(r'because (<span class="box"[^>]*></span>)((?:</span>)*)\.?</p>', lambda m: m[2] + '</p>' + WHY.format('because'), x)


def long(x):
    """a page whose rows are higher than the page: its last problem would not be printed"""
    return any(sum(map(float, re.findall(r'<div style="height:([\d.]+)px" data-bi=', p))) > room(x) + 3 for p in x.split('<div class="page">')[1:])


def settle(todo, need):
    """prints the papers; the printer can need more room than the browser: those problems get it, then again"""
    for s in todo: write(path(s), reasons(norm(read(path(s)))))
    late = todo
    for s in todo:
        if long(read(path(s))): split(s, need[s], (1,))
    for turn in range(5):
        with ProcessPoolExecutor(4) as ex: seen = dict(zip(late, ex.map(printed_over, late, chunksize=4)))
        prints([s for s in late if seen[s] is None]); late = [s for s in late if seen[s] is not None]
        if not late: break
        print(f'  turn {turn + 1}:', {s: ({q: round(o) for q, o in seen[s][0].items()}, *seen[s][1:]) for s in late}, flush=True)
        for s in late:
            o, small, broad = seen[s]; x = read(path(s))
            for wp, k in small.items():
                x = re.sub(rf'(<svg\b[^>]*data-wp="{wp}"[^>]*?[; "]width:)([\d.]+)(px[^>]*?;height:)([\d.]+)', lambda m: f'{m[1]}{float(m[2]) * k:.1f}{m[3]}{float(m[4]) * k:.1f}', x, count=1)
            write(path(s), x); Q = [re.findall(r'data-q="([\w-]+)"', b) for b in re.split(r'(?=<div style="height:[\d.]+px" data-bi=)', read(path(s)))[1:]]
            need[s] = [h + max([o[q] * 1.25 + 4 for q in row if q in o] + [0]) for h, row in zip(need[s], Q)]
            if turn > 1:                                               # more room did not help: the picture gets smaller
                x = read(path(s))
                for q in o: a, b = XN.cell_at(x, q); x = x[:a] + re.sub(r'(<svg\b[^>]*data-wp="[^>]*?[; "]width:)([\d.]+)(px[^>]*?;height:)([\d.]+)', lambda m: f'{m[1]}{float(m[2]) * .9:.1f}{m[3]}{float(m[4]) * .9:.1f}', x[a:b]) + x[b:]
                write(path(s), x)
            for i in reversed([i for i, row in enumerate(Q) if len(row) == 2 and set(row) & broad and not small]):      # words or boxes that do not fit in half a row: each problem gets a row
                x = read(path(s)); a, b = (XN.cell_at(x, q) for q in Q[i]); x = x[:a[0]] + wide(x[slice(*a)]) + '</div></div><div style="height:9px" data-bi="99" class="blk  grow"><div class="row ">' + wide(x[slice(*b)]) + x[b[1]:]
                write(path(s), x); need[s][i:i + 1] = [need[s][i]] * 2
            split(s, need[s], (1,))
        list(node('balance_rows.js', [f'{path(s)}@{ids(s)}' for s in late], *(['--grow'] if turn < 2 else [])))
    for s in late: print('  NOT PRINTED', s, seen[s])


def fit(slugs):
    """the papers are put right as the printer lays them out, every picture fills its room, and they are printed"""
    for i in range(0, len(slugs), 80):
        S = slugs[i:i + 80]; print(f'{i} of {len(slugs)}', flush=True)
        for s in S: write(path(s), reasons(norm(read(path(s)))))
        list(node('balance_rows.js', [f'{path(s)}@{ids(s)}' for s in S], '--grow'))
        settle(S, {os.path.basename(os.path.dirname(d['f'])): d['need'] for d in map(json.loads, node('measure_rows.js', [path(s) for s in S]))})


def papers(slugs):
    import lessons as LS, build as BU
    BY.update(BU.by_folder(LS.LESSONS, slugs)); fresh_ids = {}; todo = []
    with ProcessPoolExecutor(4) as ex:
        for s, bad, new in ex.map(lay, slugs, chunksize=4):
            if bad: print('  NOT DONE', s, bad)
            else: todo.append(s); fresh_ids[s] = new
    if not todo: return
    need = {}
    for l in node('measure_rows.js', [path(s) for s in todo]):
        d = json.loads(l); need[os.path.basename(os.path.dirname(d['f']))] = d['need']
    for s in todo: split(s, need[s])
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
    settle(todo, need)
    print(len(todo), 'papers,', sum(map(len, fresh_ids.values())), 'problems that were only on the board')


def printed_over(slug):
    """how the printer lays the paper out: None when it fits, else ({problem id: how much its row must grow}, {picture: times its size}, {problems too wide for half a row})"""
    import render_sheet_weasy as RW, answer_boxes as AB
    from weasyprint import HTML
    from weasyprint.text.fonts import FontConfiguration
    f = os.path.join(LES, slug, 'extra.html'); h = read(f); out, small, broad, bad = {}, {}, set(), False
    if AB.NOTES_AT in h: h = h[:h.index(AB.NOTES_AT)] + h[h.rindex('</body>'):]
    with RW._patched(): doc = HTML(string=h, base_url=os.path.dirname(f) + '/').render(font_config=FontConfiguration())
    def pics(b):
        for c in getattr(b, 'children', None) or []:
            e = getattr(c, 'element', None)
            if e is not None and e.get('data-wp') and isinstance(c.width, (int, float)): yield e.get('data-wp'), c
            else: yield from pics(c)
    def texts(b):                                                          # words and answer boxes, not the ones inside a picture
        for c in getattr(b, 'children', None) or []:
            e = getattr(c, 'element', None)
            if e is not None and e.get('data-wp'): continue
            if hasattr(c, 'text') or (e is not None and 'box' in RW._classes(e)): yield c.border_box_x() if hasattr(c, 'border_box_x') else c.position_x, c.position_y, c.width, c.height
            yield from texts(c)
    for pg in doc.pages:
        B = list(RW._first_boxes(pg._page_box))
        for b, el, _ in B:
            if 'pbody' in RW._classes(el): body = b; high = RW._bottom(b) - b.content_box_y() - b.height > 2; bad |= high
            q = el.get('data-q')
            if q is None: continue
            L, R, top, end = b.border_box_x(), b.border_box_x() + b.border_width(), b.border_box_y(), b.border_box_y() + b.border_height()
            o = RW._bottom(b) - end
            for c, e, _ in B:                                          # its box runs over the problem below it
                if e.get('data-q') and top + 3 < c.border_box_y() < end - 3 and c.border_box_x() < R - 3 and c.border_box_x() + c.border_width() > L + 3: o = max(o, end - c.border_box_y())
            row = [c for c, e, _ in B if e.get('data-q') is not None and abs(c.border_box_y() - top) < 3]; room_ = body.width / max(1, len(row)) - (6 if len(row) > 1 else 0)
            if R > body.position_x + body.width + 8 or b.border_width() > room_ + 20: broad.add(q)
            words = [c.position_y + c.height for c, e, _ in B if 'qh' in RW._classes(e) and top - 1 < c.position_y < end and L - 1 < c.position_x < R]
            paper = min([c.border_box_x() for c, e, _ in B if 'mgrid' in RW._classes(e) and top - 1 < c.border_box_y() < end], default=1e9)      # squared paper beside the words
            T = [t for t in texts(b) if all(isinstance(v, (int, float)) for v in t)]
            for wp, p in pics(b):
                x = p.content_box_x(); y = p.content_box_y()
                if x < paper - 20 and x + p.width > paper + 2: small[wp] = max(.3, min(.95, (paper - L - 14) / p.width)); continue
                if p.width > room_ - 10: small[wp] = min(.95, (room_ - 24) / p.width); broad.discard(q); continue
                if p.width > b.border_width() - 6 or x < L + 2 or x + p.width > R - 2: small[wp] = min(.95, (b.border_width() - 20) / p.width) if p.width > b.border_width() - 6 else .8
                side = [t for t in T if t[0] > x + p.width / 2 and t[0] < x + p.width - 3 and y + 6 < t[1] + t[3] / 2 < y + p.height - 6]      # words beside it: the picture runs into them
                if side and p.width > 60: small[wp] = max(.6, min(small.get(wp, 1), .95, (min(t[0] for t in side) - x - 8) / p.width)); continue
                if words and p.position_y < max(words) - 3 and p.width > 60: o = max(o, 1.5 * (max(words) - p.position_y))
            if high: o = max(o, b.border_height() - min(c.border_height() for c in row))                     # a problem that made its own box higher than the row
            if o > 2: out[q] = o
    return (out, small, broad) if bad or out or small or broad else None


def prints(slugs):
    with ProcessPoolExecutor(4) as ex: bad = [r for r in ex.map(F.prints, [(s, 'extra.html') for s in slugs], chunksize=4) if r]
    for b in bad: print('  NOT PRINTED', b)


def main():
    a = sys.argv[1:]; S = [s for s in a if s[0] != '-'] or sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(LES, '*', 'extra.html')))
    if '--print' in a: return prints(S)
    if '--fit' in a: return fit(S) if any(s[0] != '-' for s in a) else print('--fit needs the lessons')
    if '--check' in a:
        bad = []
        for s in S:
            t = read(os.path.join(LES, s, 'index.html')); L = slides(s, t); why = ('no star' if any(not r['s'] for r in L) else 'order' if [r['s'] for r in L] != sorted(r['s'] for r in L)
                                                                            else 'numbers' if [r['n'] for r in L] != list(range(1, len(L) + 1)) else 'the paper' if not same(s) else 'a page is too long' if long(read(path(s))) else 'the Guide words are on another slide' if guide_off(s, t) else 'no Materials line' if no_line(s, L) else '')
            if why: bad.append(f'{s} ({why})')
        print(f'{len(bad)} of {len(S)} lessons: Extra Practice is not in order', *bad[:12], sep='\n  '); return bool(bad)
    if '--paper' not in a:
        moves = {}; n = 0
        for s in S:
            r = put_slides(s)
            if isinstance(r, str): print('  NOT DONE', s, r)
            elif r is not None: n += 1; moves[s] = r
        materials({s: m for s, m in moves.items() if m}); print(n, 'lessons: slides in order')
    if '--slides' not in a:
        T = [s for s in S if not same(s)]
        for i in range(0, len(T), 80): print(f'{i} of {len(T)}', flush=True); papers(T[i:i + 80])


if __name__ == '__main__': sys.exit(main())
