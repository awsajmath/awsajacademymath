"""Top up every problem's ★ Best tools row to 3 (Tim, 18 Dec: "Rules first, helpers for the rest").

RULES step: a problem's own set-ups already carry its numbers (column 58 + 37, pvchart 2365, equalgroups 3 x 5 ...).
facts() reads ONE clear fact from them (add/subtract, multiply/divide, a whole number, a fraction, a small count); gens()
turns that fact into set-ups of other tools that show the same numbers. Only tools not in the row are added, ranked by
how they teach that kind of problem (and the lesson's own ★ choices first), until the row has 3. A problem with no clear
fact, or whose numbers are not in its own note, is left for the helpers (best_topup_helpers.json, same format).

Data: best_topup.json = {slug: [{"q": problem label, "src": "best" | "tools", "old": [setups], "new": [setups],
"why": [...]}]}. "best": the ★ row (<div class="gbest" data-best=...>) whose list equals old becomes new. "tools": the
problem has no ★ row; a new row is put right after its leading <div class="gtools" data-tools=old> (not the Support
card's). Applied AFTER best_fixes.json, so it never undoes those swaps; anything that does not match is left alone.

    python3 best_topup.py --build          # write best_topup.json from the lessons (rules step) + a report
    python3 best_topup.py --check          # count what would change in the built lessons
    python3 best_topup.py                  # patch the built lessons/<slug>/index.html in place
render_site.render(L) calls apply_lesson(L, slug) so a re-render keeps the top-up."""
import os, re, sys, json, html as H, collections
KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
FILES = ('best_topup.json', 'best_topup_helpers.json')
STAGE2 = ('best_wrongfix.json',)        # fixes to wrong set-ups, matched on the topped-up row (Tim 18 Dec)
# the 13 Dec tools and modes: the "Design missing tools" thread is fixing their set-ups, so their rows wait
WAIT = {'sequencecards', 'ordercards', 'placescene', 'numeralwrite', 'expression', 'roman', 'actionpattern',
        'equationbalance', 'linegraph', 'pour', 'pourfill', 'pvslide', 'shapehunt', 'shapepicture', 'topview'}
MINUS = '\u2212'


# ---------------------------------------------------------------- facts
def _int(v):
    if isinstance(v, bool): return None
    if isinstance(v, int): return v
    if isinstance(v, float) and v.is_integer(): return int(v)
    if isinstance(v, str) and re.fullmatch(r'\d{1,3}(,\d{3})*|\d+', v.strip()): return int(v.replace(',', ''))
    return None


def _fact(c):
    k = c.get('k'); I = _int
    if k == 'column' and c.get('op') in ('\u00d7', 'x', '*') and I(c.get('a')) and I(c.get('b')): return ('md', I(c['b']), I(c['a']), 'x')
    if k in ('column', 'base10') and c.get('op') in ('\u2212', '\u2013'): c = dict(c, op='-')
    if k == 'barmodel' and c.get('mode') == 'compare' and len(c.get('bars') or []) == 2 and c.get('diff') == '?':
        v = [I(b.get('value')) for b in c['bars'] if isinstance(b, dict)]
        if len(v) == 2 and None not in v and v[0] != v[1]: return ('cmp', max(v), min(v))
    if k in ('column', 'base10') and c.get('op') in ('+', '-'):
        a, b = I(c.get('a')), I(c.get('b'))
        if a is not None and b is not None and (c['op'] == '+' or a >= b): return ('as', a, b, c['op'])
    if k == 'base10' and c.get('op') == 'show' and c.get('b') is None and I(c.get('a')) is not None: return ('n', I(c['a']))
    if k == 'numberline' and c.get('jumps') and not c.get('den') and not isinstance(c.get('step'), str):
        J = c['jumps']
        try: pts = [(I(j[0]), I(j[1])) for j in J]
        except (TypeError, IndexError): return None
        if any(p is None or q is None for p, q in pts): return None
        if any(pts[i][1] != pts[i + 1][0] for i in range(len(pts) - 1)): return None
        d = [q - p for p, q in pts]
        if not d or any(x == 0 for x in d) or len({x > 0 for x in d}) > 1: return None
        if pts[0][0] == 0 and len(d) > 1 and len(set(d)) == 1 and d[0] > 0: return ('md', len(d), d[0], 'x')
        a, e = pts[0][0], pts[-1][1]
        return ('as', a, abs(e - a), '+' if e > a else '-')
    if k == 'tenframe':
        a, b = I(c.get('count', c.get('n'))), I(c.get('count2'))
        if a is not None and b: return ('as', a, b, '+')
        if a is not None and not c.get('count2'): return ('c', a)
    if k in ('partwhole',) or (k == 'barmodel' and c.get('mode') == 'partwhole'):
        P, w = c.get('parts') or [], c.get('whole')
        if len(P) == 2:
            if w == '?' and all(I(p) is not None for p in P): return ('as', I(P[0]), I(P[1]), '+')
            if I(w) is not None and P.count('?') == 1:
                p = I(P[0] if P[1] == '?' else P[1])
                if p is not None and I(w) >= p: return ('as', I(w), p, '-')
    if k in ('equalgroups', 'barmodel') and (k == 'equalgroups' or c.get('mode') in ('equal', 'share', 'group')):
        g, e, t = I(c.get('groups')), I(c.get('each')), I(c.get('total'))
        if g and e and (t is None or t == g * e): return ('md', g, e, 'x')
        if g and t and c.get('each') == '?' and t % g == 0: return ('md', g, t // g, '/')
    if k == 'array':
        r, cc = I(c.get('rows')), I(c.get('cols'))
        if r and cc and not c.get('split'): return ('md', r, cc, 'x')
    if k == 'areamodel':
        a, b = I(c.get('a')), I(c.get('b'))
        if a and b: return ('md', a, b, 'x')
    if k == 'pvchart':
        n = I(c.get('digits', c.get('n', c.get('value'))))
        if n is not None and c.get('show') != 'hidden': return ('n', n)
    if k == 'bundles':
        t, o = I(c.get('tens', 0)), I(c.get('ones', 0))
        if t is not None and o is not None and o < 10: return ('n', 10 * t + o)
    if k == 'arrowcards' and I(c.get('n')) is not None and not c.get('ask') and not c.get('target'): return ('n', I(c['n']))
    if k in ('fractionbar', 'fractioncircles'):
        d, s = I(c.get('den')), I(c.get('shaded'))
        if d and s is not None and 0 < s <= d and (c.get('bars') in (None, 1)): return ('f', d, s)
    if k == 'counters' and I(c.get('n')): return ('c', I(c['n']))
    if k == 'rekenrek' and I(c.get('show')): return ('c', I(c['show']))
    if k == 'cube':
        T = c.get('towers')
        if isinstance(T, list) and len(T) == 1 and I(T[0]): return ('c', I(T[0]))
    return None


def _norm(f):
    if f and f[0] == 'n' and 0 < f[1] <= 20: return ('c', f[1])
    if f and f[0] == 'c' and f[1] > 20: return ('n', f[1])
    if f and f[0] == 'md' and f[3] == 'x' and f[1] > f[2]: return f     # keep order: groups x each
    return f


def facts(lst):
    """The one clear fact of a row (None when the set-ups disagree or say nothing)."""
    fs = {_norm(_fact(c)) for c in lst if isinstance(c, dict)} - {None}
    if len(fs) == 1: return fs.pop()
    # multiply: 3 x 5 and 5 x 3 (array rows/cols) are one fact
    md = {('md',) + tuple(sorted(f[1:3])) + (f[3],) for f in fs if f[0] == 'md'}
    if len(md) == 1 and len(fs) == len([f for f in fs if f[0] == 'md']):
        return sorted(fs)[0]
    return None


# ---------------------------------------------------------------- generators
def _line(lo, hi):
    lo = (lo // 10) * 10 if hi - lo > 20 or lo >= 10 else 0
    span = max(hi - lo, 1)
    step = 1 if span <= 20 else 10 if span <= 200 else 100 if span <= 2000 else 1000
    hi2 = -(-hi // step) * step if step > 1 else max(hi, lo + 10 if hi <= 10 else hi)
    if step == 1 and hi2 - lo < 10: hi2 = lo + 10
    if step == 1 and hi2 <= 20 and lo == 0: hi2 = 20 if hi2 > 10 else 10
    lab = 'all' if (hi2 - lo) / step <= 20 else 'ends'
    return {'from': lo, 'to': hi2, 'step': step, 'labels': lab}


def _cols(n):
    return ['Th', 'H', 'T', 'O'][-max(2, len(str(n))):] if n < 10000 else None


def gens(f):
    """[(key, setup, why)] in teaching order for that fact."""
    out = []
    if f[0] == 'as':
        _, a, b, op = f; r = a + b if op == '+' else a - b; sign = '+' if op == '+' else MINUS
        big = max(a, b, r)
        nl = dict(k='numberline', **_line(min(a, r), max(a, r)), jumps=[[a, r, f'{sign}{b}']])
        tf = None
        if op == '+' and a <= 10 and b <= 10: tf = dict(k='tenframe', count=a, count2=b, **({'frames': 2} if r > 10 else {}))
        if op == '-' and a <= 20: tf = dict(k='tenframe', count=a, **({'frames': 2} if a > 10 else {}))
        pw_whole = ('?', [a, b]) if op == '+' else (a, [b, '?'])
        pw = dict(k='partwhole', whole=pw_whole[0], parts=pw_whole[1], answer=r)
        bm = dict(k='barmodel', mode='partwhole', whole=pw_whole[0], parts=pw_whole[1], answer=r)
        b10 = dict(k='base10', a=a, b=b, op=op) if big <= 9999 else None
        col = dict(k='column', op=op, a=a, b=b) if max(a, b) >= 10 else None
        cube = dict(k='cube', towers=[a, b]) if op == '+' and a <= 10 and b <= 10 else None
        w = {'numberline': f'jump from {a} by {b} on the line', 'tenframe': 'fill the frames with the counters',
             'partwhole': 'parts and whole', 'barmodel': 'parts and whole as bars',
             'base10': f'build {a} with blocks', 'column': 'line up the places', 'cube': 'two cube towers'}
        if big <= 20: order = [tf, nl, pw, cube, bm]
        elif big <= 100: order = [nl, b10, bm, col]
        else: order = [b10, col, nl, bm]
        out = [(c['k'], c, w[c['k']]) for c in order if c]
    elif f[0] == 'cmp':
        _, a, b = f; d = a - b
        nl = dict(k='numberline', **_line(b, a), jumps=[[b, a, f'+{d}']])
        cu = dict(k='cube', towers=[a, b]) if a <= 20 else None
        b10 = dict(k='base10', a=a, b=b, op='show') if 20 < a <= 9999 else None
        col = dict(k='column', op='-', a=a, b=b) if a >= 10 and b >= 10 and a > 20 else None
        w = {'numberline': f'count on from {b} to {a}', 'cube': 'two towers side by side', 'base10': 'build both numbers to compare', 'column': f'{a} - {b}'}
        out = [(c['k'], c, w[c['k']]) for c in ([cu, nl] if a <= 20 else [b10, nl, col]) if c]
    elif f[0] == 'md':
        _, g, e, op = f; t = g * e
        q = op == '/'
        eg = dict(k='equalgroups', groups=g, each='?' if q else e, total=t if q else '?', answer=e if q else t) if t <= 60 else None
        ar = dict(k='array', rows=g, cols=e, **({'showTotal': True} if q else {})) if g <= 12 and e <= 12 else None
        bm = (dict(k='barmodel', mode='share', total=t, groups=g, each='?', answer=e) if q
              else dict(k='barmodel', mode='equal', groups=g, each=e, total='?', answer=t))
        nl = (dict(k='numberline', **_line(0, t), jumps=[[i * e, (i + 1) * e, f'+{e}'] for i in range(g)])
              if t <= 100 and g <= 12 else None)
        if nl and nl['step'] != 1 and e % nl['step']: nl = None
        am = dict(k='areamodel', a=g, b=e, split='place') if (g >= 10 or e >= 10) and g <= 99 and e <= 99 and not q else None
        w = {'equalgroups': f'{g} equal groups', 'array': f'{g} rows of {e}', 'barmodel': 'equal parts of a bar',
             'numberline': f'skip count by {e}', 'areamodel': 'split by place value'}
        order = [eg, ar, bm, nl] if t <= 100 else [am, ar, bm]
        out = [(c['k'], c, w[c['k']]) for c in order if c]
    elif f[0] == 'n':
        n = f[1]
        if n >= 10000000: return []
        pv = dict(k='pvchart', digits=n, cols=_cols(n)) if _cols(n) else dict(k='pvchart', digits=n)
        b10 = dict(k='base10', a=n, op='show', cols=_cols(n)) if n <= 9999 else None
        ac = dict(k='arrowcards', n=n, split=True) if n >= 10 else None
        bu = dict(k='bundles', tens=n // 10, ones=n % 10) if n < 100 else None
        w = {'pvchart': 'digits in their places', 'base10': f'build {n} with blocks', 'arrowcards': 'pull the number apart', 'bundles': 'bundles of ten'}
        order = [bu, b10, pv, ac] if n < 100 else [pv, b10, ac]
        out = [(c['k'], c, w[c['k']]) for c in order if c]
    elif f[0] == 'f':
        _, d, s = f
        if d > 12: return []
        order = [dict(k='fractionbar', den=d, shaded=s), dict(k='fractioncircles', den=d, shaded=s),
                 dict(k='fractionstrips', dens=[1, d], shade={str(d): s})]
        out = [(c['k'], c, f'{s}/{d} as {c["k"].replace("fraction", "")}') for c in order]
    elif f[0] == 'c':
        n = f[1]
        order = [dict(k='tenframe', count=n, **({'frames': 2} if n > 10 else {})), dict(k='counters', n=n, rows=5),
                 dict(k='rekenrek', beads=20, show=n), dict(k='cube', towers=[n])]
        out = [(c['k'], c, f'show {n}') for c in order]
    return out


# ---------------------------------------------------------------- rules step
def _text(g):
    t = H.unescape(re.sub(r'<[^>]+>', ' ', g or ''))
    return re.sub(r'\s+', ' ', t)


def _nums_in(f, text):
    T = text.replace('\u2212', '-')
    have = {int(x.replace(',', '')) for x in re.findall(r'(?<![\d/.])\d{1,3}(?:,\d{3})+(?![\d.])|(?<![\d/.,])\d+(?![\d.,]\d)', T)}
    if f[0] in ('as', 'cmp'): need = {f[1], f[2]}
    elif f[0] == 'md': need = {f[1], f[2]} if f[3] == 'x' else {f[1] * f[2], f[1]}
    elif f[0] == 'f': return f'{f[2]}/{f[1]}' in T.replace(' ', '') or (str(f[1]) in T)
    else: need = {f[1]}
    return need <= have


def build():
    sys.path.insert(0, KIT)
    import tools_catalog as TC, lessons
    out = collections.defaultdict(list); rep = collections.Counter(); left = []
    for L in lessons.LESSONS:
        slug = L.get('slug') or _slug(L)
        import best_fixes; best_fixes.apply_lesson(L, slug)          # top up the rows as they stand after best_fixes
        prob = list(TC.problems(L))
        kinds = collections.Counter(c['k'] for _, g in prob for c in (TC.best_in(g)[1] if TC.best_in(g)[0] == 'best' else []))
        seen = set()
        for lab, g in prob:
            src, lst = TC.best_in(g)
            if src == 'best' and len(lst) >= 3: continue
            if src is None: rep['no tools'] += 1; left.append((slug, lab, 'no tools')); continue
            f = facts(lst)
            if f and any(c.get('k') == 'barbuilder' for c in lst): rep['two-step story'] += 1; left.append((slug, lab, 'story')); continue
            if not f: rep['no clear fact'] += 1; left.append((slug, lab, 'no clear fact')); continue
            if not _nums_in(f, _text(g)): rep['numbers not in note'] += 1; left.append((slug, lab, 'numbers not in note')); continue
            have = {c['k'] for c in lst}
            cand = [(i - 3 * (k in kinds), k, c, w) for i, (k, c, w) in enumerate(gens(f)) if k not in have]
            cand.sort(key=lambda x: x[0])
            new = list(lst); why = []
            for _, k, c, w in cand:
                if len(new) >= 3: break
                if k in {x['k'] for x in new}: continue
                try: TC.validate_best([c])
                except Exception: continue
                new.append(c); why.append(f'add {k}: {w}')
            if len(new) < 3: rep['rules found too few'] += 1; left.append((slug, lab, 'too few'));
            if len(new) == len(lst): continue
            key = (src, json.dumps(lst, sort_keys=True))
            if key in seen: continue                 # same row on several problems: one entry patches all of them
            seen.add(key)
            out[slug].append({'q': lab, 'src': src, 'old': lst, 'new': new, 'why': why, 'fact': list(f)})
            rep['topped up' if len(new) >= 3 else 'topped up (still < 3)'] += 1
    with open(os.path.join(KIT, 'best_topup.json'), 'w', encoding='utf-8') as fh:
        json.dump(dict(sorted(out.items())), fh, ensure_ascii=False, indent=1)
    with open('/tmp/topup_left.json', 'w') as fh: json.dump(left, fh)
    print(dict(rep)); print('entries', sum(len(v) for v in out.values()), 'lessons', len(out))


def _slug(L):
    sys.path.insert(0, KIT)
    import render_site
    return render_site.slug(L)


# ---------------------------------------------------------------- apply
_FIX = {}


def fixes(files=FILES):
    if files not in _FIX:
        D = _FIX[files] = collections.defaultdict(list)
        for fn in files:
            p = os.path.join(KIT, fn)
            if os.path.isfile(p):
                for s, F in json.load(open(p, encoding='utf-8')).items(): D[s] += F
    return _FIX[files]


def _div(new):
    sys.path.insert(0, KIT)
    from lessons import _gd
    return _gd(best=new)


GB_RAW = re.compile(r'<div class="gbest"[^>]*data-best="([^"]*)"[^>]*></div>')
GB_ESC = re.compile(r'<div class=\\"gbest\\"(?:(?!></div>).)*?data-best=\\"((?:[^"\\]|\\[^"])*)\\"(?:(?!></div>).)*?></div>')
GT_RAW = re.compile(r'<div class="gtools" data-tools="([^"]*)"></div>')
GT_ESC = re.compile(r'<div class=\\"gtools\\" data-tools=\\"((?:[^"\\]|\\[^"])*)\\"></div>')
GQ = ('<div class="gq">', '<div class=\\"gq\\">')


SAFE = re.compile(r"[A-Za-z0-9 ,.?!-]+")


def ctx_of(text):
    """Plain words that pick out one problem's note (helpers: rows copied onto several problems): its Introduce line
    and the start of its Teaching point, cut at the first character that the built page might escape."""
    m = re.search(r'Introduce (.*?)(?: Teaching point (.*?))?(?: How to do it| Teacher words| ELL access|$)', text or '')
    if not m: return []
    out = []
    for part, n in ((m.group(1), 60), (m.group(2), 40)):
        if part:
            c = SAFE.match(part.strip())
            if c and len(c.group(0).strip()) >= 8: out.append(c.group(0).strip()[:n].strip())
    return out


def _plain(win):
    return H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', ' ', win.replace('\\"', '"')))).replace(' ,', ',').replace(' .', '.')


def _pick(cands, win):
    """The entry for this row: one whose ctx words are all in its note, else one with no ctx."""
    if cands and any(f.get('ctx') for f in cands): win = win + ' ' + _plain(win)
    for f in cands:
        if f.get('ctx') and all(c in win for c in f['ctx']): return f
    for f in cands:
        if not f.get('ctx'): return f
    return None


def _note_start(s, i):
    return max(s.rfind(GQ[0], 0, i), s.rfind(GQ[1], 0, i), 0)


def _unit(s, i, esc):
    """The one problem a row at i belongs to: its own guide string (escaped page) cut to its gq block if it is in one.
    A row can sit at the start of its problem (after the tools) or at its end (warm-up blocks), so use the whole unit."""
    lo, hi = 0, len(s)
    if esc:
        j = s.rfind('"', 0, i)
        while j > 0 and s[j - 1] == '\\': j = s.rfind('"', 0, j)
        k = s.find('"', i)
        while k > 0 and s[k - 1] == '\\': k = s.find('"', k + 1)
        lo, hi = max(j, 0), (k if k >= 0 else len(s))
    g = max(s.rfind(GQ[0], lo, i), s.rfind(GQ[1], lo, i))
    if g >= 0: lo = g
    n = [x for x in (s.find(GQ[0], i, hi), s.find(GQ[1], i, hi)) if x >= 0]
    if n: hi = min(n)
    return lo, hi


def _note_end(s, i):
    return min([j for j in (s.find(GQ[0], i), s.find(GQ[1], i)) if j >= 0] or [len(s)])


def _sub(text, slug, esc, files=FILES):
    F = fixes(files).get(slug) or []
    if not F: return text, 0
    if esc:
        dec = lambda s: json.loads('"' + s + '"'); enc = lambda d: json.dumps(d, ensure_ascii=False)[1:-1]; GB, GT = GB_ESC, GT_ESC
    else:
        dec = lambda s: s; enc = lambda d: d; GB, GT = GB_RAW, GT_RAW
    by = collections.defaultdict(list)
    for f in F: by[(f['src'], json.dumps(f['old'], sort_keys=True))].insert(0, f)   # later files (helpers) first
    n = [0]

    def rb(m):
        try: cur = json.loads(H.unescape(dec(m.group(1))))
        except ValueError: return m.group(0)
        s = m.string; lo, hi = _unit(s, m.start(), esc)
        f = _pick(by.get(('best', json.dumps(cur, sort_keys=True)), []), s[lo:m.start()] + ' ' + s[m.end():hi])
        if not f: return m.group(0)
        n[0] += 1; return enc(_div(f['new']))
    text = GB.sub(rb, text)

    import tools_catalog as TC
    def rt(m):
        s = m.string
        if s[max(0, m.start() - 40):m.start()].endswith('</summary>'): return m.group(0)   # the Support card's tools
        try: cur = json.loads(H.unescape(dec(m.group(1))))
        except ValueError: return m.group(0)
        key = json.dumps([c for c in cur if isinstance(c, dict) and c.get('k') in TC.CATALOG][:3], sort_keys=True)
        lo, hi = _unit(s, m.start(), esc)
        if 'gbest' in s[lo:hi]: return m.group(0)                          # this problem already has a row
        f = _pick(by.get(('tools', key), []), s[m.end():hi])
        if not f: return m.group(0)
        n[0] += 1; return m.group(0) + enc(_div(f['new']))
    if any(k[0] == 'tools' for k in by): text = GT.sub(rt, text)

    # no tools at all: the new row goes in front of the note's Introduce heading
    for f in [f for f in F if f['src'] == 'none' and f.get('ctx')]:
        h = '<h4>Introduce</h4><p>'
        i = text.find(h + f['ctx'][0])
        while i >= 0:
            st, en = _note_start(text, i), _note_end(text, i)
            if 'gbest' not in text[st:en] and 'gtools' not in text[st:i] and all(c in text[i:en] for c in f['ctx']):
                div = enc(_div(f['new'])); text = text[:i] + div + text[i:]; n[0] += 1; i += len(div)
            i = text.find(h + f['ctx'][0], i + 1)
    return text, n[0]


def apply_text(text, slug):
    n = 0
    for files in (FILES, STAGE2):
        for esc in (True, False):
            text, k = _sub(text, slug, esc, files); n += k
    return text, n


def apply_lesson(L, slug):
    return _apply_lesson(L, slug, FILES) + _apply_lesson(L, slug, STAGE2)


def _apply_lesson(L, slug, files):
    if slug not in fixes(files): return 0
    n = [0]
    def walk(o):
        if isinstance(o, str):
            if 'gbest' not in o and 'gtools' not in o: return o
            t, k = _sub(o, slug, False, files); n[0] += k
            return t
        if isinstance(o, list):
            for i, v in enumerate(o): o[i] = walk(v)
        elif isinstance(o, dict):
            for k2, v in o.items(): o[k2] = walk(v)
        return o
    walk(L)
    return n[0]


if __name__ == '__main__':
    if '--build' in sys.argv: build(); sys.exit()
    check = '--check' in sys.argv
    tot = 0
    for slug in sorted(set(fixes()) | set(fixes(STAGE2))):
        p = os.path.join(SITE, slug, 'index.html')
        if not os.path.isfile(p): print('missing', slug); continue
        t = open(p, encoding='utf-8').read()
        t2, k = apply_text(t, slug); tot += k
        if k and not check: open(p, 'w', encoding='utf-8').write(t2)
    print(('would change' if check else 'changed'), tot, 'rows')
