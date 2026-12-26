#!/usr/bin/env python3
"""Every Extra Practice problem has its own number, the same on its slide, in the Guide and on the printed page.

Steps, the tools, Same/Easier/Harder and the help on the assessments find an Extra Practice slide by the number in the
problem's label ("Extra Practice 5"). The challenge problems of 25 December took the number of the lesson's last problem
(an old exit problem, exit-1), so in 102 lessons the ★★★ slide played the steps of that older problem.

  python3 lessons/_kit/extra_numbers.py            give the second of two equal numbers the next one, in the order of the printed page
  python3 lessons/_kit/extra_numbers.py --check    every lesson: fail when a number is used twice, is missing, or is on another
                                                   problem's slide (the slide's words are compared with the printed page)
Safe to run again. After it: publish.py --write.
"""
import difflib, glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import exit_match as EM, extra_new as XN, students_say as SS

LES = os.path.dirname(HERE)
NUM = re.compile(r'^(Extra Practice )(\d+)')
BADGE = re.compile(r'(<b class="badge pb">)(\d+)(</b>)')


def plain(x):
    x = re.sub(r'<(svg|style)\b.*?</\1>', '', x, flags=re.S)
    return re.sub(r'[\W_]+', '', html.unescape(re.sub(r'<[^>]+>', '', x))).lower()


def read(slug):
    t = open(os.path.join(LES, slug, 'index.html'), encoding='utf-8').read()
    f = SS.field(t, 'guideProblems')
    if not f: return t, {}, []
    xs = [(i, m.group(0)) for i, m in enumerate(XN.SEC.finditer(t)) if XN.bar(m.group(0)) == 'Extra Practice']
    return t, {q: int(NUM.match(v['label'])[2]) for q, v in f[2].items() if NUM.match(v.get('label', ''))}, xs


def on_paper(slug):
    """{problem: (its number, its words)} on the printed page"""
    f = os.path.join(LES, slug, 'extra.html')
    if not os.path.exists(f): return {}
    p = re.split(r'data-q="([a-z]+-\d+)"', open(f, encoding='utf-8').read()); out = {}
    for q, x in zip(p[1::2], p[2::2]):
        n = re.search(r'class="num[^"]*"[^>]*>(\d+)', x)
        if n: out.setdefault(q, (int(n[1]), plain(x)))
    return out


def words(slide):
    m = re.search(r'<div class="prompt">(.*?)</div>', slide, re.S)
    return plain(m[1]) if m else ''


def problems(slug):
    t, n, xs = read(slug); bad = []
    if not n and not xs: return bad
    if len(n) != len(xs): bad.append(f'{len(xs)} slides, {len(n)} problems')
    twice = sorted({v for v in n.values() if list(n.values()).count(v) > 1})
    if twice: bad.append(f'two problems have number {twice[0]}')
    b = [BADGE.search(s) for _, s in xs]
    if [int(m[2]) if m else 0 for m in b] != list(range(1, len(xs) + 1)): bad.append('the slides are not numbered 1, 2, 3')
    if not bad:
        for q, (_, w) in on_paper(slug).items():
            if q not in n or words(xs[n[q] - 1][1])[:25] in w: continue
            like = [difflib.SequenceMatcher(None, words(s), w[:len(words(s)) + 30], False).ratio() for _, s in xs]      # some words differ on paper ("1 quarter")
            if like[n[q] - 1] < max(like): bad.append(f'{q}: number {n[q]} is another problem\'s slide')
    return bad



def turn(path, i, j):
    """two slides of a guide3 file change places; the other slides stay as they are, letter for letter"""
    t = open(path, encoding='utf-8').read(); at = t.index('[', t.index('"slides"')) + 1; sp = {}
    while True:
        at = re.compile(r'[\s,]*').match(t, at).end()
        if t[at] == ']': break
        e, z = json.JSONDecoder().raw_decode(t, at); sp[e['n']] = (at, z); at = z
    n = lambda s, k: re.sub(r'("n":\s*)\d+', rf'\g<1>{k}', s, count=1)
    (a, b), (c, d) = sp[i], sp[j]
    open(path, 'w', encoding='utf-8').write(t[:a] + n(t[c:d], i) + t[b:c] + n(t[a:b], j) + t[d:])


def fix(slug):
    """the older problem and the challenge have one number: the printed page says which of them is first"""
    t, n, xs = read(slug)
    twice = {v for v in n.values() if list(n.values()).count(v) > 1}
    if not twice: return ''
    if len(twice) > 1 or len(n) != len(xs): raise ValueError(f'{slug}: {problems(slug)}')
    k = twice.pop(); a, b = [(i, s) for i, s in xs if int(BADGE.search(s)[2]) == k]; paper = on_paper(slug); two = [q for q in n if n[q] == k]
    # which problem each of the two slides shows
    own = {i: [q for q in two if q in paper and words(s)[:25] in paper[q][1]] for i, s in (a, b)}
    if any(len(v) != 1 for v in own.values()) or own[a[0]] == own[b[0]] or b[0] != a[0] + 1 or k != len(xs) - 1: raise ValueError(f'{slug}: the two slides are not told apart {own}')
    qa, qb = own[a[0]][0], own[b[0]][0]; swap = paper[qa][0] > paper[qb][0]
    names = ('guideProblems', 'guideSlides', 'guideIntros', 'notes'); gp, gs, gi, notes = (SS.field(t, x)[2] for x in names)
    first, last = (qb, qa) if swap else (qa, qb); one, two = (b[1], a[1]) if swap else (a[1], b[1])
    two = BADGE.sub(rf'\g<1>{k + 1}\g<3>', two, count=1)
    sp = [m.span() for m in XN.SEC.finditer(t)]; (s0, e0), (s1, e1) = sp[a[0]], sp[b[0]]
    t = t[:s0] + one + t[e0:s1] + two + t[e1:]
    gp[last]['label'] = NUM.sub(rf'\g<1>{k + 1}', gp[last]['label'])
    if swap:
        i, j = a[0], b[0]
        for v in (gs, gi, notes): v[i], v[j] = v[j], v[i]
        f = os.path.join(LES, 'guide3', slug + '.json')
        if os.path.exists(f): turn(f, i + 1, j + 1)
        EM.swap_materials(slug, [(i + 1, j + 1)])
    for x, v in zip(names, (gp, gs, gi, notes)): t = XN.put(t, x, v)
    open(os.path.join(LES, slug, 'index.html'), 'w', encoding='utf-8').write(t)
    return f'{first} {k}, {last} {k + 1}' + (' (slides turned round)' if swap else '')


def main():
    slugs = sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(LES, '*', 'index.html')))
    slugs = [s for s in slugs if re.match(r'(pk|k|g\d)-', s)]
    if '--check' not in sys.argv:
        n = 0
        for s in slugs:
            r = fix(s)
            if r: n += 1; print(s, r)
        print(n, 'lessons written')
    bad = [(s, p) for s in slugs for p in problems(s)]
    for s, p in bad: print('  ', s, p)
    print(f'{len(slugs)} lessons, {len({s for s, _ in bad})} with a wrong Extra Practice number')
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
