"""★ rows that a lesson rebuild would lose (22 Dec). The guide text of some built pages was edited after their render, so
the lists best_fixes*.json, best_topup*.json and best_back_smd.json do not find those rows in the lesson source.
Data: best_rows_drift.json = {slug: [{"from": the row the source gives, "to": the row of the built page, "pre", "post": the
source text just before and after the row}]}; "from": null is a note that has no row in the source: "to" goes to its start
(or its end), and "note" is the note as the source has it (its first 300 characters after the tool lists). A row is changed only while it is still exactly "from", so a later change to
any list wins over this one. render_site.render(L) calls apply_lesson(L, slug) last.

    python3 best_rows_drift.py --build     # write the list again from the built pages (after the pages are right)
    python3 best_rows_drift.py --check     # rows of the built pages that a rebuild would still lose"""
import os, re, sys, json, html as H, difflib
KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
from best_topup import _div
FILE = os.path.join(KIT, 'best_rows_drift.json')
ROW = re.compile(r'<div class="gbest"[^>]*data-best="([^"]*)"[^>]*></div>')
_D = None


def drift():
    global _D
    if _D is None: _D = json.load(open(FILE, encoding='utf-8')) if os.path.isfile(FILE) else {}
    return _D


def _row(m):
    try: return json.loads(H.unescape(m.group(1)))
    except ValueError: return None


def _strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, (list, tuple)):
        for v in o: yield from _strings(v)
    elif isinstance(o, dict):
        for v in o.values(): yield from _strings(v)


def _bare(t): return re.sub(r'<div class="g(?:best|tools)"[^>]*></div>', '', t)


def apply_lesson(L, slug):
    F = drift().get(slug)
    if not F: return 0
    n = [0]; N = [f for f in F if f['from'] is None]; F = [f for f in F if f['from'] is not None]
    def rep(m):
        cur = _row(m)
        for f in F:
            if cur == f['from'] and m.string.endswith(f['pre'], 0, m.start()) and m.string.startswith(f['post'], m.end()):
                n[0] += 1; return _div(f['to'])
        return m.group(0)
    def walk(o):
        if isinstance(o, str):
            if 'gbest' in o: t = ROW.sub(rep, o)
            elif N and '<h4>' in o:
                b = _bare(o); f = next((f for f in N if b[:300] == f['note']), None)
                if not f: return o
                n[0] += 1; t = o + _div(f['to']) if f.get('end') else _div(f['to']) + o
            else: return o
            return type(o)(t) if type(o) is not str else t
        if isinstance(o, list):
            for i, v in enumerate(o): o[i] = walk(v)
        elif isinstance(o, dict):
            for k, v in o.items(): o[k] = walk(v)
        return o
    walk(L)
    return n[0]


def _words(s): return ' '.join(H.unescape(re.sub(r'<[^>]*>', ' ', s)).split())


def _scan(own):
    """[(slug, page row, page text, source rows)] of the page rows that the source does not give; own: apply this list too."""
    import render_site as R, students_say as SS, best_fixes, best_topup, best_fixes_smd, best_fixes_bar
    out = []
    for L in R.LESSONS:
        s = R.slug(L)
        if not os.path.isfile(os.path.join(R.SITE, s, 'index.html')): continue
        for m in (best_fixes, best_topup, best_fixes_smd, best_fixes_bar, best_fixes_smd): m.apply_lesson(L, s)
        if own: apply_lesson(L, s)
        try: page = SS.field(SS.load(s)[1], 'guideProblems')[2]
        except Exception: continue
        src = [(_row(m), t, m.start(), m.end()) for t in _strings(L) for m in ROW.finditer(t)]
        have = [x[0] for x in src]
        src += [(None, t, 0, 0) for t in _strings(L) if '<h4>' in t and 'class="gbest"' not in t]
        for q, v in page.items():
            h = v.get('html', '')
            for m in ROW.finditer(h):
                r = _row(m)
                if r not in have: out.append((s, q, r, h, m.start(), m.end(), src))
    return out


def build():
    global _D
    _D = {}; D = {}; left = []
    for s, q, r, h, a, z, src in _scan(False):
        start = '<h4>Introduce' in h[z:]                                  # the row stands before its note, or after it
        def head(t, a, z):                                               # the note's Introduce and Teaching point words
            t = t[z:] if start else t[max(0, t[:a].rfind('<h4>Introduce')):a]
            return _words(t).split(' How to do it')[0][:300]
        mine = head(h, a, z)
        def like(x):
            o = head(x[1], x[2], x[3]) if x[0] is not None else head(x[1], len(x[1]), max(0, x[1].find('<h4>Introduce')))
            return difflib.SequenceMatcher(None, mine, o, autojunk=False).ratio() if o else 0
        # the closest note; of notes with the same words, the one whose row shares most set-ups with the page row
        c = max(((round(like(x), 2), sum(t in r for t in x[0] or []), -i) for i, x in enumerate(src)), default=(0, 0, 0))
        if c[0] < .8:                                                    # a note reworded a lot: the only row with two of the same set-ups
            two = [i for i, x in enumerate(src) if sum(t in r for t in x[0] or []) > 1]
            if len({(json.dumps(src[i][0]), _words(src[i][1])) for i in two}) == 1: c = (1, 2, -two[0])
        if c[0] < .8 or not mine: left.append(f'{s} {q} {c[0]:.2f}'); continue
        x = src[-c[2]]
        if x[0] is None: e = {'from': None, 'to': r, 'note': _bare(x[1])[:300]}; e.update({} if start else {'end': 1})
        else: e = {'from': x[0], 'to': r, 'pre': x[1][max(0, x[2] - 80):x[2]], 'post': x[1][x[3]:x[3] + 160]}
        same = [f for f in D.get(s, []) if {k: v for k, v in f.items() if k != 'to'} == {k: v for k, v in e.items() if k != 'to'}]
        if same: left += [f'{s} {q} two rows for one note'] if same[0]['to'] != r else []; continue
        D.setdefault(s, []).append(e)
    json.dump(dict(sorted(D.items())), open(FILE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(sum(map(len, D.values())), 'rows in', len(D), 'lessons;', len(left), 'without a source row:', *left, sep='\n')


if __name__ == '__main__':
    if '--build' in sys.argv: build()
    else:
        o = _scan(True); print(len(o), 'rows would be lost:'); print('\n'.join(f'{x[0]} {x[1]}' for x in o))
