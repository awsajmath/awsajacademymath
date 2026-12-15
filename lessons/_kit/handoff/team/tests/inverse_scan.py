#!/usr/bin/env python3
"""M12 inverse operations scan (Tim, 8 Dec; handoff/inverse-ops).

Two modes:
  python3 lessons/_kit/handoff/team/tests/inverse_scan.py pages
      Finds every page (slides, papers, assessment keys) with a missing addend or missing subtrahend
      (a + ? = c, ? + b = c, c = a + ?, c = ? + b, a - ? = c, c = a - ?) or a "find the difference" word problem,
      and writes handoff/inverse-ops/pages.json (the pages inverse_steps_test.js opens). K and G1 are counted but
      not listed (they keep count on and make 10).
  python3 lessons/_kit/handoff/team/tests/inverse_scan.py list
      Reads handoff/inverse-ops/routed*.json (written by inverse_steps_test.js PORT --record) and writes
      handoff/inverse-ops/LIST.md: every problem the Steps now route to the inverse (columns) or to count on (jumps of 1),
      by grade and source, with the problems the router left alone and why.
"""
import collections, glob, json, os, re, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..'))
OUT = os.path.join(R, 'handoff', 'inverse-ops')
JB = re.compile(r'<span class="jbox".*?</span></span></span>', re.S)
U = r'(?:\?|□|_{2,}|\[\s*\])'
N = r'(\d+)'
PATS = [re.compile(N + r'\s*[+−-]\s*' + U + r'\s*=\s*' + N), re.compile(U + r'\s*\+\s*' + N + r'\s*=\s*' + N),
        re.compile(N + r'\s*=\s*' + N + r'\s*[+−-]\s*' + U), re.compile(N + r'\s*=\s*' + U + r'\s*\+\s*' + N)]
DIFF = re.compile(r'\bdifference\b|\bhow (?:many|much) (?:more|fewer|less|longer|shorter|taller|heavier|lighter)\b', re.I)


def txt(h):
    h = JB.sub(' □ ', h)
    h = re.sub(r'</(div|p|li|section|h\d|td|tr)>', ' | ', h)
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h).replace('&nbsp;', ' ').replace('&amp;', '&').replace('\\u2212', '−').replace('\\u25a1', '□')
    return re.sub(r'(\d),(?=\d{3}\b)', r'\1', re.sub(r'\s+', ' ', h))


def kept(op, W, K, x):
    """a bond or a tens-and-ones split: the router leaves it (same rules as invParse in probsteps.js)"""
    if x <= 0 or K <= 0 or W in (10, 20, 100, 1000):
        return True
    tp = lambda n: 10 ** len(str(n))
    return K % tp(x) == 0 or x % tp(K) == 0


def hits(t):
    n = 0
    for i, p in enumerate(PATS):
        for m in p.finditer(t):
            s = m.group(0); a, b = int(m.group(1)), int(m.group(2))
            if i == 0:
                op = '+' if '+' in s else '-'; W, K = (b, a) if op == '+' else (a, b)
            elif i == 1:
                op, K, W = '+', a, b
            elif i == 2:
                op = '+' if '+' in s.split('=')[1] else '-'; W, K = (a, b) if op == '+' else (b, a)
            else:
                op, W, K = '+', a, b
            if not kept(op, W, K, W - K):
                n += 1
    d = 0
    for seg in t.split(' | '):
        if DIFF.search(seg) and '=' not in seg and not re.search(r'\d[.,/⁄]\d|\d\s*%', seg) and len(re.findall(r'\d+', re.sub(r'^\s*\d{1,2}[.)]?\s+(?=[A-Z])', '', seg))) == 2:
            d += 1
    return n, d


def grade(s):
    m = re.search(r'(?:^|/)(pk|k|g\d)-', s)
    return m.group(1).upper() if m else '?'


def pages():
    out, kept = [], collections.Counter()
    def add(url, g, src, t):
        n, d = hits(t)
        if not n and not d:
            return
        if g in ('PK', 'K', 'G1'):
            kept[(g, src)] += n
            return
        out.append({'url': url, 'grade': g, 'source': src, 'eq': n, 'diff': d})
    for f in sorted(glob.glob(R + '/lessons/*/index.html')):
        slug = f.split('/')[-2]
        if not re.match(r'(pk|k|g\d)-', slug):
            continue
        add(f'lessons/{slug}/index.html', grade(slug), 'slides', txt(open(f, encoding='utf-8').read()))
    for jf in sorted(glob.glob(R + '/lessons/papers/*/*.json')):
        slug = jf.split('/')[-2]
        if not re.match(r'(pk|k|g\d)-', slug):
            continue
        try:
            d = json.load(open(jf, encoding='utf-8'))
        except Exception:
            continue
        if not isinstance(d, dict) or 'sections' not in d:
            continue
        t = ' | '.join(str(it.get('prompt', '')) + ' ' + str(it.get('answer_line') or '') for s in d['sections'] for it in s.get('items', []))
        add('lessons/paper/?src=' + jf[len(R) + 1:], grade(slug), 'papers', txt(t))
    for jf in sorted(glob.glob(R + '/lessons/tests/**/items.json', recursive=True)):
        try:
            d = json.load(open(jf, encoding='utf-8'))
        except Exception:
            continue
        g = str(d.get('grade', '?')).upper().replace('GRADE ', 'G') if isinstance(d, dict) else '?'
        if not re.match(r'^(PK|K|G\d)$', g):
            g = grade(jf.split('/')[-2])
        for ver in (d.get('versions') or {}).values():
            for form in (ver.get('forms') or {}).values():
                if not form.get('key'):
                    continue
                t = ' | '.join(str(it.get('prompt', '')) + ' ' + str(it.get('answer_line') or '') for it in form.get('items', []))
                add('lessons/paper/?pdf=lessons/tests/' + form['key'], g, 'assessments', txt(t))
    os.makedirs(OUT, exist_ok=True)
    json.dump({'pages': out, 'kept_k_g1': {f'{g} {s}': n for (g, s), n in sorted(kept.items())}}, open(os.path.join(OUT, 'pages.json'), 'w'), indent=0)
    c = collections.Counter((p['grade'], p['source']) for p in out)
    print(f'{len(out)} pages to open (G2 to G5):', dict(sorted(c.items())))
    print('K and G1 (kept as they are):', dict(sorted(kept.items())))


def listing():
    rows, skips = [], collections.Counter()
    for f in sorted(glob.glob(os.path.join(OUT, 'routed*.json'))):
        d = json.load(open(f))
        rows += d.get('routed', [])
        for k, v in d.get('skipped', {}).items():
            skips[k] += v
    seen, uniq = set(), []
    for r in rows:
        k = (r['url'], r['q'])
        if k not in seen:
            seen.add(k)
            uniq.append(r)
    G = ['G2', 'G3', 'G4', 'G5']
    S = ['slides', 'papers', 'assessments']
    FORMS = ['a + ? = c', '? + b = c', 'c = a + ?', 'c = ? + b', 'a − ? = c', 'c = a − ?', 'word problem']
    cnt = collections.Counter()
    for r in uniq:
        cnt[(r['grade'], r['source'], r['route'])] += 1
        cnt[(r['grade'], r['source'], r['form'])] += 1
    L = ['# M12 inverse operations: every routed problem', '',
         'Written by `lessons/_kit/handoff/team/tests/inverse_scan.py list` from what the Steps actually do in the browser',
         '(`inverse_steps_test.js PORT --record` opens every page in `pages.json`, resolves every problem and steps through each routed one).',
         '', 'Routes: **columns** = (1) the inverse with the part-whole bar, (2) column subtraction, one column a step, the exchange shown,',
         '(3) the check by adding back. **count on** = a gap of 8 or less: jumps of 1 on a number line that shows both numbers.',
         'K and G1 keep their own steps (count on, make 10); bonds to 10/20/100/1,000 and tens-and-ones splits are left as they are.',
         '', f'**{len(uniq)} problems routed.**', '',
         '| Grade | Source | All | columns | count on | ' + ' | '.join(FORMS) + ' |', '|' + '---|' * (5 + len(FORMS))]
    tot = collections.Counter()
    for g in G:
        for s in S:
            a = cnt[(g, s, 'columns')] + cnt[(g, s, 'count on')]
            if not a:
                continue
            vals = [cnt[(g, s, f)] for f in FORMS]
            L.append(f'| {g} | {s} | {a} | {cnt[(g, s, "columns")]} | {cnt[(g, s, "count on")]} | ' + ' | '.join(map(str, vals)) + ' |')
            tot['all'] += a; tot['columns'] += cnt[(g, s, 'columns')]; tot['count on'] += cnt[(g, s, 'count on')]
            for f, v in zip(FORMS, vals):
                tot[f] += v
    L.append(f'| **All** | | **{tot["all"]}** | {tot["columns"]} | {tot["count on"]} | ' + ' | '.join(str(tot[f]) for f in FORMS) + ' |')
    if skips:
        L += ['', '## Left as they are (the router saw a missing number but kept the lesson\'s steps)', '', '| Why | Problems |', '|---|---|']
        L += [f'| {k} | {v} |' for k, v in skips.most_common()]
    L += ['', '## Every routed problem', '']
    for g in G:
        for s in S:
            rs = [r for r in uniq if r['grade'] == g and r['source'] == s]
            if not rs:
                continue
            L += [f'### {g} {s} ({len(rs)})', '', '| Page | Problem | Form | Route | Answer | Steps |', '|---|---|---|---|---|---|']
            for r in rs:
                L.append(f"| {r['url'].replace('lessons/paper/?src=', '').replace('lessons/paper/?pdf=', '')} | {r['q']}: {r['text'][:70].replace('|', '/')} | {r['form']} | {r['route']} | {r['ans']} | {r['steps']} |")
            L.append('')
    open(os.path.join(OUT, 'LIST.md'), 'w').write('\n'.join(L) + '\n')
    print(f'LIST.md: {len(uniq)} routed', dict(tot))


if __name__ == '__main__':
    {'pages': pages, 'list': listing}[(sys.argv[1:] or ['pages'])[0]]()
