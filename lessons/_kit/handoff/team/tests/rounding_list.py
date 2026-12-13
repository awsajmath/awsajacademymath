#!/usr/bin/env python3
"""M14: counts and checks of every rounding problem with Steps, from rounding_scan.js output (before and after).
   python3 lessons/_kit/handoff/team/tests/rounding_list.py before.jsonl after.jsonl > handoff/rounding-steps/LIST.md
   A rounding problem: its words round a number ("Round 73 to the nearest 10", "to the nearest tenth", "to 1 decimal place",
   "Round each number ...", one number to several places). Measuring to the nearest unit and "round" as a shape word are not."""
import json, re, sys, collections

def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]

GR = re.compile(r'(?:^|[-/])(pk|k|g[1-5])(?:-|/|$)')
def grade(page):
    m = re.search(r'lessons/(?:papers/|tests/)?([^/?]+)', page.replace('lessons/paper/?src=', '').replace('lessons/paper/?pdf=', ''))
    slug = m.group(1) if m else page
    g = GR.search(slug)
    return (g.group(1).upper() if g else ('Strand' if slug.startswith('strand') else 'Other')), slug

def form(page, q):
    if '?pdf=' in page: return 'assessment (key)'
    if '?src=' in page:
        b = page.rsplit('/', 1)[-1]
        return 'paper: ' + ('warm-up' if b.startswith('warmup') else 'homework' if b.startswith('homework') else 'exit' if b.startswith('exit') else b.split('.')[0])
    p = q.split('-')[0]
    return {'warm': 'slides: warm-up', 'pre': 'slides: Check', 'exit': 'slides: Exit'}.get(p, 'slides: I Do / We Do / You Do')

NUMRE = re.compile(r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?')
def nums(s): return [float(x.replace(',', '')) for x in NUMRE.findall(str(s or ''))]
def near(a, b): return abs(a - b) < 1e-6

MEASURE = re.compile(r'nearest\s+(half|quarter|inch|centimet|cm\b|mm\b|met|m\b|kg\b|g\b|gram|kilo|minute|hour|second|unit|mark|whole unit|degree|liter|litre|ml\b|l\b|cup|pound|ounce|oz\b|foot|feet|yard)', re.I)
def kind_of(t):
    """None when the words do not round a number; else a type"""
    if not re.search(r'\bround(s|ed|ing)?\b|\bnearest\b|decimal place', t, re.I): return None
    if MEASURE.search(t) and not re.search(r'nearest\s+(10|100|1,000|ten|hundred|thousand|whole number|tenth|hundredth)\b', t, re.I): return None
    if not re.search(r'\bround|nearest\s+(10|100|1,?000|10,?000|100,?000|ten|hundred|thousand|whole|one|tenth|hundredth|riyal|dollar)|decimal place', t, re.I): return None
    if re.search(r'nearest', t, re.I) is None and not re.search(r'\bround(s|ed|ing)?\s+(\d|QR|\$|it|each|the|to|these|your|this|both|all)', t, re.I): return None
    if re.search(r'estimat|\bfirst\b|then add|by rounding|\d\s*[+\-−×÷x*]\s*\d', t, re.I): return 'estimate or a calculation first'
    if re.search(r'true or false|\bright\?|\bsays?\b|\bgets\b|explain', t, re.I): return 'true / false or explain'
    if re.search(r'rounds? to \d|that rounds?\b|which numbers?.*round|could .* be|smallest|greatest|largest', t, re.I): return 'which numbers round to a number'
    if re.search(r'nearest\s*:|nearest\s+\S+?\s*(,|\band\b|\bor\b)\s+(the\s+)?(nearest\s+)?\d', t, re.I) or len(re.findall(r'nearest\s', t, re.I)) > 1: return 'several places'
    if re.search(r'\beach\b|these', t, re.I): return 'each number'
    return 'one number'

def place_words(t):
    return re.compile(r'(?<![\d,.])%s(?![\d,.]|\s+(ones?|tens?|hundreds?|thousands?|tenths?|hundredths?|ten thousands?))')

def check(r):
    """[] when the rounding Steps pass; else the problems"""
    bad = []
    st = r.get('steps') or []
    if r.get('err'): return ['error: ' + r['err']]
    if r.get('kind') != 'round': return ['not the rounding model (%s)' % r.get('kind')]
    items, M = r.get('items') or 1, r.get('M')
    finals = [4] + [4 + 3 * j for j in range(1, items)]
    if M != finals[-1] + 1: bad.append('steps %s, want %s' % (M, finals[-1] + 1))
    model = [nums(a)[-1] if nums(a) else None for a in (r.get('modelAns') or [])]
    keys = [k for k in (r.get('keys') or []) if k] if '□' in (r.get('prompt') or '') else []
    # a worked example (the page gives no answer: a paper's student view) is checked against its own answer
    want = [nums(k)[0] for k in keys if nums(k)] if keys and r.get('from') != 'example' else nums(r.get('answer') if r.get('from') == 'example' or 'pageAns' not in r else r.get('pageAns'))
    if items > 1 and keys:
        if len(want) != items or not all(near(a, b) for a, b in zip(want, model)): bad.append('answers %s, the problem says %s' % (r.get('modelAns'), keys))
    elif want and not all(any(near(m, w) for w in want) for m in model if m is not None): bad.append('answer %s, the problem says %s' % (r.get('modelAns'), keys or r.get('answer')))
    if st:
        fb = st[-1]['boxes']
        if fb and keys and [nums(x)[0] if nums(x) else None for x in fb] != [nums(k)[0] for k in keys][:len(fb)]: bad.append('last step boxes %s, keys %s' % (fb, keys))
        for s in st:
            k = s['k']; done = len([f for f in finals if f <= k])
            if k != M - 1 and len([b for b in s['boxes'] if b]) > done: bad.append('step %d: a box filled early' % (k + 1))
            if k not in finals and (s.get('resMarks') or s.get('zeros') or s.get('why')): bad.append('step %d: the answer shown early (line %s, zeros %s, why %s)' % (k + 1, s.get('resMarks'), s.get('zeros'), s.get('why')))
            j = len([f for f in finals if f < k])
            if j < len(r.get('modelAns') or []) and k not in finals:
                a = (r['modelAns'][j] or '').replace('QR ', '')
                if len(re.sub(r'\D', '', a)) >= 2 and re.search(r'(?<![\d,.])(?<!nearest )%s(?![\d,.]|\s+(ones?|tens?|hundreds?|thousands?|tenths?|hundredths?))' % re.escape(a), s.get('now', '')): bad.append('step %d: the note says the answer %s' % (k + 1, a))
            if s.get('over'): bad.append('step %d: %s' % (k + 1, ', '.join(s['over'])))
            if k == 2 and s.get('decide') != 2: bad.append('step 3: no Rest / Up buttons')
    return sorted(set(bad))

def rows(recs):
    out = []
    for p in recs:
        g, slug = grade(p['page'])
        for r in p.get('res') or []:
            t = r.get('prompt') or r.get('text') or ''
            k = kind_of(t)
            if not k: continue
            out.append(dict(r, page=p['page'], grade=g, slug=slug, form=form(p['page'], r['q']), type=k))
        for n in p.get('none') or []:
            k = kind_of(n['text'])
            if k: out.append(dict(q=n['q'], text=n['text'], page=p['page'], grade=g, slug=slug, form=form(p['page'], n['q']), type=k, nosteps=True))
    return out

def main():
    before, after = load(sys.argv[1]), load(sys.argv[2])
    B, A = rows(before), rows(after)
    bkey = {(r['page'], r['q']): r for r in B}
    pagefail = [p for p in after if p.get('err')]
    print('# Rounding problems in Steps (M14)\n')
    print('Made by `lessons/_kit/handoff/team/tests/rounding_scan.js` (opens every page with a rounding problem in Chromium at 1366 x 768,')
    print('opens each rounding problem\'s Steps, steps through to the end) and `rounding_list.py` (this list). BEFORE is origin/main, AFTER is branch m14-build.')
    print('Pages opened: %d lessons, %d papers, %d assessment keys (%d could not be read).\n' % (
        sum(1 for p in after if '?' not in p['page']), sum(1 for p in after if '?src=' in p['page']), sum(1 for p in after if '?pdf=' in p['page']), len(pagefail)))
    print('A rounding problem rounds a number (to 10, 100, 1,000, 10,000 and more, a whole number, a tenth, a hundredth, a riyal).')
    print('Measuring to the nearest unit is not counted. "Routed" = its Steps use the new rounding model (mockup D). "Pass" = the')
    print('script stepped through it: the answer is the problem\'s own, nothing shows the answer before its step, nothing overflows.\n')
    # by grade and form
    tab = collections.OrderedDict()
    for r in A:
        key = (r['grade'], r['form'])
        d = tab.setdefault(key, collections.Counter())
        d['found'] += 1
        if r.get('nosteps'): d['no Steps'] += 1; continue
        if r.get('kind') == 'round':
            d['routed'] += 1
            if not check(r): d['pass'] += 1
        else: d['not routed'] += 1
        b = bkey.get((r['page'], r['q']))
        if b and b.get('kind') == 'round': d['old model before'] += 1
    order = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5', 'Strand', 'Other']
    print('## Counts by grade and form\n')
    print('| Grade | Form | Found | Routed to the new model | Pass | Not routed (other kind of rounding task) | No Steps at all | Before: old number-line model |')
    print('|---|---|---:|---:|---:|---:|---:|---:|')
    tot = collections.Counter()
    for key in sorted(tab, key=lambda k: (order.index(k[0]) if k[0] in order else 99, k[1])):
        d = tab[key]; tot.update(d)
        print('| %s | %s | %d | %d | %d | %d | %d | %d |' % (key[0], key[1], d['found'], d['routed'], d['pass'], d['not routed'], d['no Steps'], d['old model before']))
    print('| **All** | | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |\n' % (tot['found'], tot['routed'], tot['pass'], tot['not routed'], tot['no Steps'], tot['old model before']))
    # by grade only
    g = collections.OrderedDict()
    for r in A:
        d = g.setdefault(r['grade'], collections.Counter()); d['found'] += 1; d['routed'] += r.get('kind') == 'round'
    print('By grade: ' + ', '.join('%s %d found / %d routed' % (k, v['found'], v['routed']) for k, v in sorted(g.items(), key=lambda kv: order.index(kv[0]) if kv[0] in order else 99)) + '.\n')
    # sources
    src = collections.Counter((r.get('from') or '-') for r in A if r.get('kind') == 'round')
    print('Where the routed problems\' Steps came from before (their words are replaced by the rounding steps): ' + ', '.join('%s %d' % kv for kv in src.most_common()) + '.\n')
    # not routed, by type
    nr = [r for r in A if r.get('kind') != 'round']
    print('## Not routed, by kind of task (%d)\n' % len(nr))
    print('These are rounding tasks of another shape. They keep the Steps they have; see STATUS.md, questions for Tim.\n')
    for t, n in collections.Counter(r['type'] for r in nr).most_common():
        print('- %s: %d' % (t, n))
    print()
    seen = set()
    for r in sorted(nr, key=lambda r: (r['type'], r['grade'], r['page'], r['q'])):
        k = (r['type'], re.sub(r'\d', '#', (r.get('prompt') or r.get('text') or '')[:60]))
        if k in seen: continue
        seen.add(k)
        print('  - [%s] %s %s %s: %s%s' % (r['type'], r['grade'], r['page'].replace('lessons/', ''), r['q'], (r.get('prompt') or r.get('text') or '')[:110].replace('|', '/'), ' (no Steps)' if r.get('nosteps') else ' (Steps: %s)' % r.get('kind')))
    print('\n(one line per shape of problem; repeats left out)\n')
    # failures
    fl = [(r, check(r)) for r in A if r.get('kind') == 'round']
    fl = [(r, c) for r, c in fl if c]
    print('## Routed problems that fail a check (%d)\n' % len(fl))
    for r, c in fl[:200]:
        print('- %s %s %s: %s' % (r['grade'], r['page'].replace('lessons/', ''), r['q'], '; '.join(c)))
    if pagefail:
        print('\n## Pages that could not be read (%d)\n' % len(pagefail))
        for p in pagefail: print('- %s: %s' % (p['page'], p['err'][:120]))
    # every routed problem
    print('\n## Every routed problem (%d)\n' % (len(A) - len(nr)))
    print('| Grade | Form | Page | Problem | Words | Answer | Steps | Check |')
    print('|---|---|---|---|---|---|---:|---|')
    for r in sorted([r for r in A if r.get('kind') == 'round'], key=lambda r: (order.index(r['grade']) if r['grade'] in order else 99, r['form'], r['page'], r['q'])):
        print('| %s | %s | %s | %s | %s | %s | %s | %s |' % (r['grade'], r['form'], r['slug'], r['q'], (r.get('prompt') or '')[:70].replace('|', '/'), ' · '.join(r.get('modelAns') or []), r.get('M'), 'pass' if not check(r) else 'FAIL'))

if __name__ == '__main__':
    main()
