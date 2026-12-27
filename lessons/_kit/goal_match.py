"""The Exit ticket asks the whole goal of the lesson, and an I Do shows every kind of question the Exit asks (Tim, 26 Dec, second audit).
A problem is changed or changes places; no slide is added. It is the second pass after exit_match.py and ido_exit.py and uses their code.

Data: _kit/goal_match/<slug>.json
  {"id": the lesson's id, "module": its def file, "gap": what was missing,
   "swap": [["ido-1", "wedo-2"], ["youdo-1", "youdo-6"]],     an I Do with a We Do or Extra Practice problem; a You Do with an Extra Practice problem
   "new": {"ido-1" | "wedo-2" | "youdo-1" | "exit-0": {as in ido_exit.py / exit_match.py: "like", "item" (OLD = the problem it is like),
           "g" (the Guide from its words), or "num"/"text"/"fix"; "g3", "steps", "keep", "best", "materials", "line", "show"}}}
Never wedo-0 (its Talk first question) and never a challenge problem.

    change(LESSONS)                    lessons.py calls it (after ido_exit, before talk_first)
    python3 goal_match.py [slug ...]   writes them into the built pages in place (all that ido_exit.py and exit_match.py write)
Safe to run again: a page keeps the mark <!--goal-match ...--> and is left as it is. Afterwards: ido_exit_show.js goal (Show answer), then as after ido_exit.py;
the wrong answers of a new exit are in exit_corrections/words/.
"""
import contextlib, glob, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
LES = os.path.dirname(B)
DATA = os.path.join(B, 'goal_match')
sys.path.insert(0, B)
import exit_match as EM, ido_exit as IE

FIRST = ('ido', 'wedo')                                            # ido_exit.py writes these; exit_match.py the You Do and the Exit
MARKS = re.compile(r'<!--(?:ido-exit \{|exit-match \{|exit-match-rows|goal-match ).*?-->\n?')


def data():
    return {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(DATA, '*.json')))}


def halves(d):
    """the part for ido_exit.py and the part for exit_match.py"""
    out = []
    for n in (0, 1):
        mine = lambda q: (IE.kind(q) in FIRST) == (n == 0)
        new = {q: dict(it) for q, it in d.get('new', {}).items() if mine(q)}
        if n:
            for it in new.values():
                if it.get('g'):
                    it['guide'] = it['page_guide'] = IE.guide_html(it['g']); it.setdefault('best', it['g']['best'])
        out.append({**{k: v for k, v in d.items() if k not in ('swap', 'new')}, 'swap': [p for p in d.get('swap', []) if mine(p[0])], 'new': new})
    return out


@contextlib.contextmanager
def lent(m, D):
    """module m works with the data D"""
    was, m.data = m.data, lambda: D
    try: yield
    finally: m.data = was


def change(lessons, main=None, only=None):
    by = {L.get('id'): L for L in lessons}
    for slug, d in data().items():
        L = by.get(d['id'])
        if L is None or L.get('_goal_match') or only and slug not in only: continue
        L['_goal_match'] = True; was = {k: list(L[k]) for k in ('ido', 'wedo', 'youdo', 'exit')}
        try:
            for m, flag, p in zip((IE, EM), ('_ido_exit', '_exit_match'), halves(d)):
                if not p['swap'] and not p['new']: continue
                f = L.pop(flag, None)
                with lent(m, {slug: p}): m.change(lessons, main)
                L[flag] = f or L.get(flag, False)
        except Exception as e:                                      # one bad file never stops a build: the lesson keeps its old problems
            L.update(was); print(f'goal_match/{slug}.json NOT USED: {type(e).__name__}: {e}', file=sys.stderr)


# the rules of lettered choices; a sheet that had no choices before has none of them in its shared style
CHOICES = """<style data-choices>
.cell.chbot { display: flex !important; flex-direction: column; }
.cell.chbot > .gapfill { flex: 1 1 auto; min-height: 8mm; }
.lch { font-size: calc(20pt * var(--fs) * var(--k)); line-height: 1.1; flex: none; }
.lch.bot { margin-top: auto; display: grid; grid-auto-flow: column; justify-content: start; column-gap: 7mm; row-gap: 2.2mm; padding: 1mm 0 1.5mm 1mm; }
.lch.mid { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; column-gap: 7mm; row-gap: 2mm; margin: 2mm 0; }
.lch.inplace { column-gap: 14mm; }
.lch .lc { display: inline-flex; align-items: center; gap: 0.55em; white-space: nowrap; }
.lch .L { flex: none; font: 700 0.575em/1 Lexend, sans-serif; width: 2.1em; height: 2.1em; border-radius: 50%; border: 1px solid #1f4e8c; color: #1f4e8c; display: inline-flex; align-items: center; justify-content: center; box-sizing: border-box; }
.lch .v { line-height: 1.1; }
.lch.pic { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; column-gap: 6mm; row-gap: 2mm; }
.lch.pic .L { border: 2px solid #333; color: #8a94a0; width: 2.4em; height: 2.4em; }
.lch.pic .v { display: inline-flex; align-items: center; justify-content: center; border: 2px solid #777; border-radius: 3mm; padding: 1.5mm; }
.lch.pic .v svg, .lch.pic .v img { max-height: calc(var(--wpic) * 1.2 * var(--k)); width: auto; max-width: 100%; }
</style>"""


def choice_rules(path):
    """a sheet that now has lettered choices gets their rules (without them the letters and words run together)"""
    h = open(path, encoding='utf-8').read()
    if 'class="lch' not in h or '<style data-choices>' in h: return
    css = [os.path.join(os.path.dirname(path), m) for m in re.findall(r'<link[^>]*href="([^"?]+\.css)', h)]
    if any('.lch' in open(c, encoding='utf-8').read() for c in css if os.path.exists(c)) or re.search(r'<style[^>]*>[^<]*\.lch', h): return
    open(path, 'w', encoding='utf-8').write(h.replace('</head>', CHOICES + '</head>', 1))


def apply(slug, d, L):
    """[the changed printed pages, "file@ids"], or None (nothing to do)"""
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read()
    mark = '<!--goal-match ' + json.dumps({'swap': d.get('swap', []), 'new': sorted(d.get('new', {}))}) + '-->'
    if mark in t: return None
    if '<!--goal-match' in t: raise ValueError('the page has other changes of goal_match already')
    if any('wedo-0' in p for p in d.get('swap', [])) or 'wedo-0' in d.get('new', {}): raise ValueError('We Do 1 has its Talk first question')
    if any(L[IE.kind(q)][IE.idx(q)].get('lc') for q in [*d.get('new', {}), *(x for p in d.get('swap', []) for x in p)]): raise ValueError('a challenge problem stays')
    kept = [m[0].strip() for m in MARKS.finditer(t)]; open(page, 'w', encoding='utf-8').write(MARKS.sub('', t)); pages = {}
    ids = lambda p: {q for s in p['swap'] for q in s} | set(p['new'])
    for m, p in zip((IE, EM), halves(d)):
        if not ids(p): continue
        for f in m.apply(slug, p, L) or []: pages.setdefault(f.split('@')[0], set()).update(ids(p))
    t = MARKS.sub('', open(page, encoding='utf-8').read()).rstrip('\n')
    open(page, 'w', encoding='utf-8').write(t + '\n' + '\n'.join(kept + [mark]) + '\n')
    IE.third(slug, d) if any(q.startswith('ido') for q in ids(halves(d)[0])) else None
    for f in pages: choice_rules(os.path.join(LES, f) if not os.path.isabs(f) else f)
    return [f + '@' + ','.join(sorted(q)) for f, q in pages.items()]


if __name__ == '__main__':
    from lessons import LESSONS
    byid = {L['id']: L for L in LESSONS}; only = [a for a in sys.argv[1:] if not a.startswith('-')]; pages, done, bad = [], 0, 0; D = data()
    for slug, d in D.items():
        if only and slug not in only: continue
        page = os.path.join(LES, slug, 'index.html'); was = open(page, encoding='utf-8').read()
        try: r = apply(slug, d, byid[d['id']])
        except Exception as e: open(page, 'w', encoding='utf-8').write(was); bad += 1; print('NOT DONE', slug, type(e).__name__, e, flush=True); continue
        if r is not None: done += 1; pages += r
    for m in EM.MISS: print('NOT FOUND', *m)
    with lent(EM, {s: halves(d)[1] for s, d in D.items() if not only or s in only}): print(EM.exit_materials(), 'Materials lines changed')
    print(done, 'lessons written,', bad, 'not done,', len(pages), 'sheets changed')
    if pages: open('/tmp/goal_match_pages.txt', 'a').write('\n'.join(pages) + '\n')
