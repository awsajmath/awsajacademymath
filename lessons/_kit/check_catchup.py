#!/usr/bin/env python3
"""Check lessons/intervention/catchup.json, the Catch-up path (Tim, 25 Dec 2026: "Yes, all strands").

python3 lessons/_kit/check_catchup.py              prints what is wrong; exit code 1 when something is
python3 lessons/_kit/check_catchup.py --write      first finds each problem's slide again by its key (after slides were
                                                   added or put in another order), then checks

Every lesson: on its strand's Short path in the same grade, in the path's order; the title is the one in lessons/index.json;
1 example with 4 different problems, or 2 examples (the check asks 2 skills) with 3, then a 2 question check (or one exit
slide that asks 2 questions); every slide and key exists in the lesson; the slide and the printed problem are the same one;
no open or challenge problem (3 stars). A problem that is on no page is a We Do: the paper says "together on the board".
"""
import json, re, sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
LES = ROOT / 'lessons'
SECT = re.compile(r'<section data-sec="([^"]*)"')


def slides(html):
    """How many I Do, We Do, You Do, Extra Practice and Exit slides: the same rule as lessons/player/catchup.js slides()."""
    n = dict(I=0, W=0, Y=0, X=0, E=0)
    marks = list(SECT.finditer(html))
    for i, m in enumerate(marks):
        body = html[m.start():marks[i + 1].start() if i + 1 < len(marks) else m.start() + 200000]
        b = re.search(r'class="bar"[^>]*>\s*<span[^>]*>(.*?)</span>', body, re.S)
        bar = re.sub(r'<[^>]+>', '', b.group(1)).strip() if b else ''
        sec = m.group(1)
        if re.match('Extra Practice', bar, re.I):
            n['X'] += 1
        elif sec in ('I Do', 'We Do', 'Exit'):
            n[{'I Do': 'I', 'We Do': 'W', 'Exit': 'E'}[sec]] += 1
        elif sec == 'You Do' and not re.search('answers', bar, re.I) and 'class="ylist' not in body:
            n['Y'] += 1
    return n


def tokens(x):
    x = BeautifulSoup(str(x), 'lxml')
    for y in x.select('.bar,script,style,template,.notes,aside,.badge,.ccss,.num,.stars,.aw,.ans,.answer'):
        y.extract()
    return Counter(re.findall(r'[a-z]+|\d+(?:,\d{3})*|[+−×÷<>=]', x.get_text(' ', strip=True).lower().split('answer:')[0]))


@lru_cache(None)
def twins(s):
    """{slide code: the key of the same problem on the page}, by the words and numbers. A slide has its answers filled in."""
    by = dict(W=[], Y=[], X=[])
    for x in BeautifulSoup((LES / s / 'index.html').read_text(), 'lxml').select('section[data-sec]'):
        b, sec = x.select_one('.bar span'), x['data-sec']
        bar = b.get_text(' ', strip=True) if b else ''
        if x.get('data-ms'):
            continue
        if re.match('Extra Practice', bar, re.I):
            by['X'].append(tokens(x))
        elif sec == 'We Do':
            by['W'].append(tokens(x))
        elif sec == 'You Do' and not re.search('answers', bar, re.I) and not x.select_one('.ylist'):
            by['Y'].append(tokens(x))
    out = {}
    for f, kinds in (('sheet', 'WY'), ('extra', 'X')):
        p = LES / s / f'{f}.html'
        items = [(e['data-q'], tokens(e)) for e in BeautifulSoup(p.read_text(), 'lxml').select('[data-q]')] if p.exists() else []
        for k in kinds:
            its = [(q, a) for q, a in items if k == 'X' or q.startswith('wedo' if k == 'W' else 'youdo')]
            # with how often each number is there, and without: a clock's numbers are drawn twice on the page
            fit = lambda u, v: sum((u & v).values()) * (1 / (sum(u.values()) + sum(v.values()) or 1) + .5 / (sum(v.values()) or 1))
            pairs = [((fit(x, y) + fit(Counter(set(x)), Counter(set(y)))) / 2, -abs(i - n), i, q)
                     for i, x in enumerate(by[k]) for n, (q, y) in enumerate(its)]
            seen = set()
            for score, _, i, q in sorted(pairs, reverse=True):
                if score >= .5 and i not in seen and (k, q) not in seen:
                    seen |= {i, (k, q)}
                    out[f'{k}{i + 1}'] = q
    return out


def stars(s, code):
    """The stars on a slide's title bar or problem: 3 = a challenge."""
    html = (LES / s / 'index.html').read_text()
    n = 0
    for x in BeautifulSoup(html, 'lxml').select('section[data-sec]'):
        b, sec = x.select_one('.bar span'), x['data-sec']
        bar = b.get_text(' ', strip=True) if b else ''
        extra = bool(re.match('Extra Practice', bar, re.I))
        if x.get('data-ms') or (code[0] == 'X') != extra or (code[0] != 'X' and (sec != 'You Do' or re.search('answers', bar, re.I) or x.select_one('.ylist'))):
            continue
        n += 1
        if n == int(code[1:]):
            return max((len(m) for m in re.findall('★+', x.get_text())), default=0)
    return 0


# a 3 star problem with one right answer that every student can try
FINE3 = {('pk-explore-capacity', 'X2')}


def rewrite(D):
    """Each problem's slide code again, from its key. The file keeps its one line for each lesson."""
    path = LES / 'intervention/catchup.json'
    text, n = path.read_text(), 0
    for s, l in D['lessons'].items():
        at = {(c[0], q): c for c, q in twins(s).items()}
        new = {k: [[at.get((c[0], q), c), q] for c, q in l[k]] for k in ('p', 'c')}
        for k in ('p', 'c'):
            if new[k] != l[k]:
                j = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
                a = text.index(f'"{s}": {{"t"')
                b = text.index('\n', a)
                text = text[:a] + text[a:b].replace(f'"{k}":' + j(l[k]), f'"{k}":' + j(new[k])) + text[b:]
                l[k] = new[k]
                n += 1
                print(f'  {s}: {new[k]}')
    path.write_text(text)
    print(f'{n} lists of slides changed')


def answers(html):
    m = re.search(r'<script[^>]*id="aw-key"[^>]*>(.*?)</script>', html, re.S)
    return json.loads(m.group(1)).get('q', {}) if m else {}


def main():
    D = json.loads((LES / 'intervention/catchup.json').read_text())
    PW = {s['id']: s for s in json.loads((LES / 'intervention/pathways.json').read_text())['strands']}
    IX = {l['path'].split('/')[1]: l for l in json.loads((LES / 'index.json').read_text())['lessons']}
    BY = {l['id']: k for k, l in IX.items()}
    if '--write' in sys.argv:
        rewrite(D)
    bad, used, board = [], set(), []
    if list(D['strands']) != list(PW):
        bad.append('the strands are not the 8 strands of pathways.json, in order')
    for sid, grades in D['strands'].items():
        rungs = {r['grade']: r for r in PW.get(sid, {}).get('rungs', [])}
        for g, slugs in grades.items():
            path = [BY.get(x) for st in rungs.get(g, {}).get('steps', []) if st.get('short') for x in st['lessons']]
            at = -1
            for s in slugs:
                used.add(s)
                if s not in D['lessons']:
                    bad.append(f'{sid} {g} {s}: no problems listed')
                if s not in path:
                    bad.append(f'{sid} {g} {s}: not on the Short path of this grade')
                elif path.index(s) <= at:
                    bad.append(f'{sid} {g} {s}: out of the Short path order')
                else:
                    at = path.index(s)
    for s, l in D['lessons'].items():
        if s not in used:
            bad.append(f'{s}: in no strand')
        if IX.get(s, {}).get('title') != l['t']:
            bad.append(f'{s}: the title is not the one in lessons/index.json')
        P, C = l['p'], l['c']
        S = l.get('s', [['I1', 'ido-0']])
        if len(S) not in (1, 2) or len({c for c, _ in S}) != len(S) or any(c != f'I{int(k[4:]) + 1}' for c, k in S):
            bad.append(f'{s}: the examples {S} are not 1 or 2 different I Do slides')
        if len(P) != 5 - len(S) or len(C) != (1 if l.get('two') else 2) or len({c for c, _ in P + C}) != len(P + C):
            bad.append(f'{s}: not {5 - len(S)} problems and a 2 question check')
        if not C or C[0][0] != 'E1':
            bad.append(f'{s}: the check does not start with the exit ticket')
        n = slides((LES / s / 'index.html').read_text())
        html = {f: (LES / s / f'{f}.html').read_text() if (LES / s / f'{f}.html').exists() else '' for f in ('sheet', 'extra')}
        for code, _ in S:
            if int(code[1:]) > n['I']:
                bad.append(f'{s}: no slide {code} for Make it and See it')
        same = twins(s)
        for code, key in P + C + ([['E1', 'exit-1']] if l.get('two') else []):
            if int(code[1:]) > n[code[0]]:
                bad.append(f'{s}: no slide {code}')
            page = html['extra' if code[0] == 'X' else 'sheet']
            if f'data-q="{key}"' not in page:
                if code[0] == 'W' and key == f'wedo-{int(code[1:]) - 1}':
                    board.append(f'{s} {code}')
                else:
                    bad.append(f'{s}: {code} ({key}) is not on its page')
            elif not answers(page).get(key):
                bad.append(f'{s}: {code} ({key}) has no answer in the key')
            elif code[0] != 'E' and same.get(code) != key:
                bad.append(f'{s}: slide {code} is not the printed problem {key} (it is {same.get(code)}): run with --write')
            if code[0] in 'YX' and (s, code) not in FINE3 and stars(s, code) > 2:
                bad.append(f'{s}: {code} is a 3 star challenge')
    for x in bad:
        print('  ' + x)
    two = sum(len(l.get('s', [0])) == 2 for l in D['lessons'].values())
    print(f"2 examples and 3 problems: {two} lessons; done together on the board: {len(board)} problems")
    print(f"catch-up path: {sum(len(v) for g in D['strands'].values() for v in g.values())} places, {len(D['lessons'])} lessons, {len(bad)} wrong")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
