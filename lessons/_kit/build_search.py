#!/usr/bin/env python3
"""home/search_index.json: what the search box in the top bar looks through (home/search.js; Tim, 25 Dec: "Yes, on every page").

  python3 lessons/_kit/build_search.py           writes home/search_index.json (only when it changed)
  python3 lessons/_kit/build_search.py --check   exit 1 while it is out of date

lessons/_kit/publish.py --write runs it and publish.py --check fails while it is stale. Made from: the lesson pages (title,
CCSS, key words with Arabic, tools), home/sequence.json (the grade and week a lesson is taught), home/sequence-intervention.json
(strands), home/std_index.json (standards), lessons/player/fluency/index.json (fluency skills), wordbank.py (Arabic, other
words), search_words.json (everyday words, by hand) and lessons/player/player.js + tk (tool names).

Shape: L lessons [folder, title, grade of the folder, [[grade, week] ...], standard ids, unit id, strand id, key word ids];
C standards [code, text, grade]; K key words [word, meaning, Arabic, Arabic in English letters]; U units; S strands;
T tools [key, name, other names, {grade: [lesson id, slide]}]; F fluency skills [id, name, grade]; W {typed words: [our words]}."""
import collections, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
OUT = 'home/search_index.json'
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
# tools shown under one name only (as the player's All tools list, aplus.js NOT_ALL), and second keys of one tool
TOOL_SKIP = {'bar', 'money', 'bargraph', 'pictogram', 'pv1', 'pv10', 'pv100', 'dots', 'rod', 'flat', 'cube', 'sequencecards', 'seqcards', 'sequence'}
TOOL_AS = {'cube': 'cubes', 'bar': 'barmodel', 'money': 'coins', 'bargraph': 'barchart', 'pictogram': 'picturegraph', 'sequencecards': 'ordercards', 'seqcards': 'ordercards', 'sequence': 'ordercards'}


def jload(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return json.load(f)


def lesson_pages():
    dec = json.JSONDecoder()
    for slug in sorted(os.listdir(os.path.join(ROOT, 'lessons'))):
        f = os.path.join(ROOT, 'lessons', slug, 'index.html')
        if not os.path.isfile(f):
            continue
        s = open(f, encoding='utf-8').read()
        i = s.find('window.LESSON = {')
        if i >= 0:
            yield slug, dec.raw_decode(s, i + 16)[0]


def tool_names():
    """{key: name} from the player's own registry: TOOLS = {key: ['icon name', ...]} and TOOLS.key = ['icon name', ...]"""
    names = jload('lessons/_kit/search_tools.json')['tools']
    return {k: v for k, v in names.items() if k not in TOOL_SKIP}


def slide_tools(L):
    """[(tool key, slide number, problems on the slide, 0 for a problem's Best tools row, else 1)]"""
    out = []
    for i, h in enumerate(L.get('guideSlides') or []):
        for role, m in re.findall(r'class="(gbest|gstool|gtools)"[^>]*? data-(?:best|tools)="([^"]*)"', h or ''):
            try:
                row = json.loads(m.replace('&quot;', '"').replace('&#39;', "'").replace('&amp;', '&'))
                out += [(t['k'], i + 1, len(re.findall('class="gqh"', h)), 0 if role == 'gbest' else 1) for t in row if isinstance(t, dict) and t.get('k')]
            except ValueError:
                pass
    return out


def data():
    import wordbank
    words = jload('lessons/_kit/search_words.json')
    std, seq, siv, flu = jload('home/std_index.json'), jload('home/sequence.json'), jload('home/sequence-intervention.json'), jload('lessons/player/fluency/index.json')
    slug_of = lambda p: p.strip('/').split('/')[-1]
    # where a lesson is taught: its first new (not review) day in each grade, Standard pacing first
    taught, unit = {}, {}
    for pace in ('Standard', 'Priority', 'Essential'):
        got = {}
        for new_only in (True, False):
            for it in seq['paces'][pace]['items']:
                if it['k'] != 'l' or (new_only and it.get('o')):
                    continue
                s = slug_of(seq['L'][it['l']][0])
                got.setdefault(s, {}).setdefault(it['g'], int(it['w'][1:]))
                if it.get('u'):
                    unit.setdefault(s, it['u'])
            if new_only:
                first = {s: dict(v) for s, v in got.items()}
        for s, v in got.items():
            taught.setdefault(s, first.get(s) or v)
    strand = {}
    def walk(x, sid):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == 'l' and isinstance(v, int):
                    strand.setdefault(slug_of(siv['L'][v][0]), sid)
                else:
                    walk(v, sid)
        elif isinstance(x, list):
            for v in x:
                walk(v, sid)
    snames = {'counting-place-value': 'Counting and Place Value', 'addition-subtraction': 'Addition and Subtraction', 'multiplication-division-operations': 'Multiplication and Division',
              'fractions-decimals-percentages': 'Fractions, Decimals and Percentages', 'measurement': 'Measurement', 'geometry': 'Geometry', 'statistics-data': 'Statistics and Data', 'operations-algebra': 'Operations and Algebra'}
    sids = list(siv['strands'])
    for i, k in enumerate(sids):
        walk(siv['strands'][k], i)
    units = sorted(set(unit.values()))
    clean = lambda t: re.sub(r'\s+', ' ', re.sub(r'\*\*[^*]*\*\*|\*', '', t)).strip()
    codes = sorted(set(std['cc']) | set(std['ee']) | {c for v in std['t'].values() for c in v[0] + v[1] + v[2]})
    def grade_of(c):
        m = re.match(r'(?:M\.EE\.)?(PK|K|\d)', c)
        g = m.group(1) if m else ''
        return g if g in ('PK', 'K') else 'G' + g if g in '12345' and g else ''
    C = [[c, clean(std['cc'].get(c) or std['ee'].get(c) or ''), grade_of(c)] for c in codes]
    cid = {c: i for i, c in enumerate(codes)}
    # key words
    bank = {}
    for e in wordbank.BANK:
        bank.setdefault(re.sub(r'\s*\(.*\)$', '', e['term']).lower(), e)
    K, kid, tools, L, names = [], {}, {}, [], tool_names()
    def word(w, m, ar, tr):
        # "subtract −", "times-table" and "3-D shape" are the words "subtract", "times table" and "3D shape"
        k = re.sub(r'\s*\(.*\)$', '', w)
        shown = re.sub(r'\b([23])-D\b', r'\1D', re.sub(r'(?<=[a-z]) [−+×÷=<>]+$', '', k)).strip()
        k = shown.lower().replace('-', ' ')
        if k not in kid:
            kid[k] = len(K)
            e = bank.get(shown.lower())
            K.append([shown, (e and e['kid']) or m or '', ar or (e and e['ar']) or '', tr or (e and e['tr']) or ''])
        return kid[k]
    for slug, x in lesson_pages():
        t = std['t'].get(slug) or [[], [], []]
        t = [t[0], t[1], t[2]] if len(t) > 2 else [t[0], [], []]
        g0 = x['grade']
        where = sorted(([g, w] for g, w in (taught.get(slug) or {}).items()), key=lambda p: GRADES.index(p[0]))
        i = len(L)
        L.append([slug, x['title'], g0, where, [cid[c] for c in t[0] + t[1] + t[2]], units.index(unit[slug]) if slug in unit else -1, strand.get(slug, -1),
                  sorted({word(k['w'], k.get('m'), k.get('ar'), k.get('tr')) for k in x.get('keyWords') or []})])
        g = where[0][0] if where else g0
        # best example of a tool: the lesson that has it in the most Best tools rows after the warm-up, on its first such slide
        # with one problem
        used = {}
        for k, slide, boxes, other_row in slide_tools(x):
            k = TOOL_AS.get(k, k)
            if k in names and slide >= 6:
                u = used.setdefault(k, [0, (9,)])
                u[0] += other_row == 0
                u[1] = min(u[1], (other_row, boxes > 1, slide))
        for k, (n, at) in used.items():
            rank = (-n, not where, g != g0, i)
            b = tools.setdefault(k, {})
            if g not in b or rank < b[g][0]:
                b[g] = (rank, [i, at[2]])
    for k, slugs in words['toolLessons'].items():
        for i, x in enumerate(L):
            if x[0] in slugs:
                tools.setdefault(k, {}).setdefault(x[3][0][0] if x[3] else x[2], ((-9,), [i, 8]))
    # one stray use in a grade is not an example of the tool: keep the grades with 2 or more, or the best one there is
    for k, b in tools.items():
        most = min(r[0] for r, _ in b.values())
        tools[k] = {g: v for g, v in b.items() if v[0][0] <= max(most, -2)}
    other = {}
    import tools_catalog
    for k in names:
        c = tools_catalog.EXISTING.get(k) or tools_catalog.PLANNED.get(k) or {}
        n = ' '.join(re.sub(r'[^A-Za-z0-9 -]', ' ', c.get('name', '')).split())
        other[k] = n if n.lower() != names[k].lower() else ''
    T = [[k, names[k], other[k], {g: tools[k][g][1] for g in GRADES if g in tools.get(k, {})}] for k in sorted(names, key=lambda k: names[k].lower()) if tools.get(k)]
    F = [[s[0], s[1], g] for g in GRADES for s in flu['grades'][g]['skills']]
    W = collections.OrderedDict()
    drop = set(words['drop'])
    for e in wordbank.BANK:
        if e['alias_of']:
            continue
        term = re.sub(r'\s*\(.*\)$', '', e['term']).lower()
        for o in e['syn'] + e['keep'] + e['avoid']:
            o = re.sub(r'\s*\(.*\)$', '', o).lower().strip()
            if o and o not in drop and o != term and re.search(r'[a-z0-9]{2}', o):
                W.setdefault(o, [])
                if term not in W[o]:
                    W[o].append(term)
    for o, to in words['words'].items():
        W[o] = list(dict.fromkeys(to + W.get(o, [])))
    return {'about': 'The search box list (home/search.js). Made by lessons/_kit/build_search.py (publish.py --write runs it): do not edit by hand.',
            'L': L, 'C': C, 'K': K, 'U': [seq['units'].get(u, '') for u in units], 'S': [snames[k] for k in sids], 'T': T, 'F': F, 'W': W}


def text():
    return json.dumps(data(), ensure_ascii=False, separators=(',', ':')) + '\n'


def current():
    try:
        return open(os.path.join(ROOT, OUT), encoding='utf-8').read()
    except OSError:
        return ''


def fresh():
    return current() == text()


def write():
    t = text()
    if current() == t:
        return False
    open(os.path.join(ROOT, OUT), 'w', encoding='utf-8').write(t)
    return True


if __name__ == '__main__':
    if '--check' in sys.argv[1:]:
        ok = fresh()
        print(f"{OUT}: {'up to date' if ok else 'OUT OF DATE: run python3 lessons/_kit/build_search.py (or publish.py --write) and commit'}")
        sys.exit(0 if ok else 1)
    print(f'wrote {OUT}' if write() else f'{OUT} already up to date')
