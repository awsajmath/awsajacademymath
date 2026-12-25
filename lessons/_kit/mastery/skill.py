"""Mastery Practice: the skill page of each lesson (Tim, 25 Dec): just the problems, minimal help, one page for a lesson with every
type of problem in it. build.py calls pages(LESSONS): it gives each lesson
  skill=[dict(name, cols, kind, own=[problem, ...]) for each type]
How the problems are made: a family file picks its problems by the lesson's name (random.Random(slug)). Here the same file runs
again with '#skill1', '#skill2' ... after the name, so the same rules, answers, steps, tools and Show me give new numbers. A problem
that is already in the lesson's Mastery pages is never used again.
A lesson with a fixed list of problems gives its new ones itself: more=[[problems for type 1], [type 2], ...] in its dict (Pre-K),
or skill_more() at the end of its family file."""
import importlib, json, os, random, re, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
WANT = {'PK': 4, 'K': 14, '1': 14, '2': 12, '3': 16, '4': 12, '5': 12}      # problems on a page
FIT = os.path.join(HERE, 'skill_fit.json')      # {slug: mm to leave free}: pages a browser found too full (tests/skill_fit.js)
SALTS, LIMIT = 14, 1000000
_R = random.Random
_salt, _calls, _seed, _bad = '', 0, '', {}      # _bad: how often a lesson found no numbers in this pass


class TooLong(Exception):
    pass


class Salted(_R):
    """random.Random, with the salt after its seed; a search for numbers that cannot end stops after LIMIT picks"""
    def __new__(cls, x=None): return _R.__new__(cls, 0)
    def __init__(self, x=None):
        global _calls, _seed
        n = _bad.get(str(x), 0)
        if _salt: _calls, _seed = 0, str(x)
        super().__init__(x if not _salt or n > 2 else f'{x}{_salt}{"." * n}')      # 3 times no numbers: this lesson keeps its own ones

    def getrandbits(self, k):
        global _calls
        if _salt: _calls += 1
        if _calls > LIMIT: raise TooLong()
        return super().getrandbits(k)


def text(p): return re.sub(r'\s+', ' ', re.sub(r'\{\{?\w:|\}\}?|<[^>]*>', '', p['prompt'])).strip()
def same(p): return text(p) + '|' + (p.get('art') or '')
def nums(p): return tuple(sorted(re.findall(r'\d[\d,./]*', text(p))))
def shape(p): return re.sub(r'\d[\d,./]*', '#', text(p))


def family(args):
    """the new problems of one family file: {slug: [[problems of type 1], ...]}; own problems first, then the 'Finish it' ones"""
    global _salt
    name, slugs = args; t0 = time.time()
    random.Random = Salted; _salt = ''
    m = importlib.import_module(name); base = m.lessons()
    old = {s: {same(p) for t in l['types'] for p in t['finish'] + t['own']} | {same(p) for p in l['exit']} for s, l in base.items()}
    got = {s: [[] for _ in l['types']] for s, l in base.items()}; fin = {s: [[] for _ in l['types']] for s, l in base.items()}
    size = lambda: {(s, i): len(got[s][i]) for s in got for i in range(len(got[s]))}; was = []
    for k in range(1, SALTS + 1):
        _salt = f'#skill{k}'
        _bad.clear(); L = None
        for _ in range(40):
            try: L = m.lessons(); break
            except (Exception, SystemExit): _bad[_seed] = _bad.get(_seed, 0) + 1      # the lesson of the last seed: once more, with other numbers
            if _bad[_seed] > 3: break
        if L is None: continue
        for s, l in L.items():
            if len(l['types']) != len(got[s]): continue
            for i, t in enumerate(l['types']):
                for box, ps in ((got, t['own']), (fin, t['finish'])):
                    for j, p in enumerate(ps):
                        if box is fin and p['done'] and p.get('art'): continue      # its picture has step 1 done
                        if same(p) not in old[s]: old[s].add(same(p)); box[s][i].append(dict(p, at=(j, k)))
        was.append(size())      # enough, or a type whose numbers are used up (nothing new in 3 passes)
        if k >= 3 and all(n >= 10 or len(was) > 3 and was[-4][x] == n for x, n in was[-1].items()): break
    _salt = ''
    if os.environ.get('SEE'): print(f'{name}: {k} passes, {time.time() - t0:.1f} s')
    out = {s: [g + f for g, f in zip(got[s], fin[s])] for s in base}
    for s, T in own_more(m).items():
        old = {same(p) for t in base[s]['types'] for p in t['finish'] + t['own']} | {same(p) for p in base[s]['exit']}; mine = []
        for t in T:
            mine.append([])
            for p in t:
                if p.get('again') or same(p) not in old: old.add(same(p)); mine[-1].append(p)
        assert len(mine) == len(out[s]), s; out[s] = [a if len(a) >= 4 else a + [p for p in b if same(p) not in old] for a, b in zip(mine, out[s])]
    return out


def again(ps):
    """a skill with so few facts (10 − 1 to 10 − 9) that its page has to use the numbers of the lesson again"""
    return [dict(p, again=1) for p in ps]


def own_more(m):
    """the new problems a family file gives itself, for lessons with a fixed list: def skill_more(): return {slug: [[type 1], [type 2], ...]}"""
    f = getattr(m, 'skill_more', None); M = f() if f and f.__module__ == m.__name__ else {}
    for s, T in M.items():
        for t in T:
            for p in t: p.pop('w', None)      # Work here of a "Finish it" problem (qe_kit.py)
        if s[0] == 'k' and hasattr(m, 'ktalk'): m.ktalk(T)
    return M


# ------------------------------------------------------------------ the page: which problems, how many, in how many columns
PAGE = 238      # mm for the problems and their headings
SIZE = {'PK': (17, 17), 'K': (25, 18), '1': (22, 15.5)}      # pt: a sum, a sentence (mastery.css .msk)
def frac_len(s): return re.sub(r'(\d+)/(\d+)', lambda m: '0' * max(len(m[1]), len(m[2])), s)
def box(p):
    m = re.search(r'viewBox="[\d.-]+ [\d.-]+ ([\d.]+) ([\d.]+)"', p.get('art') or ''); return (float(m[1]), float(m[2])) if m else None
def is_col(p, g):
    """a sum that students write in columns"""
    m = re.fullmatch(r'([\d,.]+) ([+−×]) ([\d,.]+) =\s*', text(p)); d = lambda s: len(re.sub(r'\D', '', s))
    return bool(m) and g in '2345' and any(t.get('k') == 'column' for t in p['tools'][:1]) and max(d(m[1]), d(m[3])) >= 2


def kind(p, g): return 'art' if p.get('art') else 'col' if is_col(p, g) else 'say' if p['q'] or len(frac_len(text(p))) > 30 else 'sum'


def story(p):
    """a word problem: it needs real room to draw and work (Tim, 25 Dec)"""
    s = text(p); return bool(p['q']) and len(re.findall(r'[.?](?= |$)', s)) >= 2 and not re.search(r' says |\bRound\b|^\d[\d,]* \w+ = |^1 \w+ = ', s)


def height(p, g, k, cols):
    """mm of one problem, with its working space"""
    sm, sy = SIZE.get(g, (19, 14)); w = 188 / cols - 16.5; T = frac_len(text(p))
    pt = sy if k in ('say', 'art') else sm; parts = [x for x in re.split('<br>', frac_len(re.sub(r'<(?!br)[^>]*>', '', p['prompt']))) if x.strip()]; lines = sum(max(1, -(-len(x.strip()) * pt * (.205 if k == 'sum' or not p['q'] else .19) // w)) for x in parts); h = lines * pt * .3528 * 1.42 + ((7 if g in 'K1' else 4) if '/' in T and k != 'say' else 0)
    if re.fullmatch(r'[\d /.,%]+ ___ [\d /.,%]+', text(p)): h += 8.5      # build.py writes "Write <, > or =." over it
    if k == 'art': b = box(p) or (220, 150); return h + 4 + min(b[1] * (188 / cols - 6) / b[0], ART[cols])
    if k == 'col': return 34 if '×' not in T or len(re.sub(r'\D', '', T.split('×')[1])) < 2 else 44
    if k == 'say': return h + ((20 if g in 'K1' else 28) if story(p) else 13)
    return max(h, 9.5) + (3 if lines > 1 else 0) + (6 if g in 'K1' else 8 if len(re.sub(r'\D', '', T)) < 4 else 13)
ART = {1: 60, 2: 46, 3: 38, 4: 30}


def columns(ps, g, k):
    if g == 'PK': return 2
    n = max(len(frac_len(text(p))) for p in ps)
    if k == 'col': return 4 if n < 16 else 3
    if k == 'sum':
        sm = SIZE.get(g, (19, 14))[0]; need = (n + 5) * sm * .19 + 14.5
        return next((c for c in ((2, 1) if g in 'K' else (3, 2, 1)) if need <= 188 / c), 1)
    if k == 'say': return 1 if g in 'K1' and n < 38 and not any(p['q'] for p in ps) else 2      # a row of numbers stays on 1 line
    b = max((box(p) or (220, 150))[0] / (box(p) or (220, 150))[1] for p in ps)
    return 2 if n > (34 if g == 'K' else 62) or b > 3 else 3


def choose(ps, n):
    """n problems: other words before the same words, other numbers before the same numbers"""
    out, left = [], list(ps); S, N = {}, {}
    while left and len(out) < n:
        p = min(left, key=lambda p: (3 * S.get(shape(p), 0) if kind(p, '5') == 'say' or p.get('art') else 0) + 2 * N.get(nums(p), 0) + (len(text(p)) // 40 if p.get('art') else 0)); left.remove(p); out.append(p)
        S[shape(p)] = S.get(shape(p), 0) + 1; N[nums(p)] = N.get(nums(p), 0) + 1
    return sorted(out, key=lambda p: p.get('at', (0, 0)))


def page(slug, l, new, less=0):
    g = l['grade']; T = []
    for t, ps in zip(l['types'], new):
        assert ps, f'{slug}: no new problems for "{t["name"]}"'
        few = [p for p in ps if not p['q']]
        if g != 'PK' and len(ps) < 6 and len(few) == len(ps) and not any(p.get('art') for p in ps): ps = ps + again([p for p in t['own'] if not p['q'] and not p.get('art')])[:6 - len(ps)]      # few facts: 6 sums, some from the lesson
        ks = [kind(p, g) for p in ps[:12]]; k = 'art' if 'art' in ks else 'say' if 'say' in ks else 'sum' if 'sum' in ks else 'col'
        if k == 'art' and ks.count('art') * 2 < len(ks) and any(x != 'art' for x in ks): k = max(('say', 'sum'), key=ks.count); ps = [p for p, x in zip(ps, [kind(p, g) for p in ps]) if x != 'art'] or ps
        elif k == 'art': ps = [p for p in ps if p.get('art')] or ps
        c = columns(ps[:16], g, k); T.append(dict(name=t['name'], kind=k, cols=c, all=ps, n=min(c, len(ps)), h=max(height(p, g, k, c) for p in ps[:16])))
    rows = lambda t, n=None: -(-(n or t['n']) // t['cols']); used = lambda: sum(12 + rows(t) * t['h'] for t in T); room, want = PAGE - less, WANT[g]
    if g == 'PK':
        for t in T: t['n'] = min(2, len(t['all'])) if len(T) == 2 else 1
    else:
        while sum(t['n'] for t in T) < want:      # one more row for the type that has the fewest; sums get 2 rows for 1 of stories
            L = [t for t in T if len(t['all']) >= t['n'] + (t['cols'] if t['cols'] < 4 else 2) and used() + t['h'] <= room and sum(x['n'] for x in T) + t['cols'] <= want + 2]
            if not L: break
            t = min(L, key=lambda t: t['n'] / (2 if t['kind'] in ('sum', 'col') else 1)); t['n'] = min(len(t['all']), t['n'] + t['cols'])
        while used() > room and any(t['n'] > 1 for t in T):      # too full: narrower pictures first, then fewer problems
            t = max(T, key=lambda t: rows(t) * t['h']); 
            if t['cols'] < 3 and t['kind'] == 'art': t['cols'] += 1; t['h'] = max(height(p, g, 'art', t['cols']) for p in t['all'][:16])
            elif rows(t) > 1: t['n'] -= t['cols']
            else: break
    for t in T: t['cols'] = min(t['cols'], t['n'])      # 2 problems in a row for 3: a little wider
    return dict(skill=[dict(name=t['name'], kind=t['kind'], cols=t['cols'], h=round(t['h'], 1), own=[clean(p) for p in choose(t['all'], t['n'])]) for t in T], used=round(used()))


def plain(s):      # no colors on the words: just the problem
    while re.search(r'\{\w:', s): s = re.sub(r'\{\w:([^{}]*)\}', r'\1', s)
    return s
SLIPS = [(r'(\d)([ \xa0])ml\b', r'\1\2mL'), (r'(\d) (a|p)m\b', r'\1 \2.m.'), (r'\bfootball\b', 'soccer'), (r'QR (\d)(\d{3})\b', r'QR \1,\2'), (r'(\d \d+/\d+) hour\b', r'\1 hours'), (r'(?<![\d,./])1 (\w+) blocks\b', r'1 \1 block'), (r'\b(Draw|Cover) 1 (dot|square)s\b', r'\1 1 \2')]
def tidy(x):      # small slips in the words of a family file, put right here so that the other Mastery pages stay as they are
    if isinstance(x, str):
        if not x.startswith('<svg'):
            for a, b in SLIPS: x = re.sub(a, b, x)
        return x
    return [tidy(v) for v in x] if isinstance(x, list) else {k: v if k == 'fig' else tidy(v) for k, v in x.items()} if isinstance(x, dict) else x
NO_SHOW = [(r'^Write \d00 (cm in meters|dh in riyals)', 'column'), (r'0\.5 \+ 0\.05 = 1', 'decimalgrid'), (r'^A line from 8 to 9 has 6', 'fractionbar'), (r'541,500 to the nearest 1,000\. Reem', 'numberline'),
           (r'^All parallelograms are squares', 'shapes2d'), (r'0\.(52|43) \S+ 3/10', 'pvchart')]
def tools(p):      # a tool whose Show me cannot work this problem is left off (mastery_test.js, SKILL=1, finds them)
    t = text(p); return [x for x in p['tools'] if not any(x['k'] == k and re.search(r, t) for r, k in NO_SHOW)]
def clean(p): p = tidy(dict(p, done=0, pic=None, tools=tools(p))); p.pop('at', None); p.pop('again', None); p['prompt'] = plain(p['prompt']); return p


def add(LESSONS, names):
    """names = the family files; gives every lesson its skill page"""
    fit = json.load(open(FIT)) if os.path.isfile(FIT) else {}
    with Pool(min(4, os.cpu_count() or 1), maxtasksperchild=1) as pool: new = {s: g for d in pool.imap_unordered(family, [(n, None) for n in names], 1) for s, g in d.items()}
    miss = []
    for s, l in LESSONS.items():
        g = new.get(s) or [[] for _ in l['types']]; more = l.pop('more', None) or [[] for _ in l['types']]
        old = {same(p) for t in l['types'] for p in t['finish'] + t['own']} | {same(p) for p in l['exit']}
        g = [m + a if len(m) < 4 else m for m, a in zip(more, g)]
        for t, ps in zip(l['types'], g):
            again = [text(p) for p in ps if same(p) in old and not p.get('again')]; assert not again, f'{s}: already in the lesson: {again}'
            if not ps: miss.append((s, t['name']))
        if all(g): l.update(page(s, l, g, fit.get(s, 0)))
    return miss
