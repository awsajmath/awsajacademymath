#!/usr/bin/env python3
"""Check lessons/intervention/catchup.json, the Catch-up path (Tim, 25 Dec 2026: "Yes, all strands").

python3 lessons/_kit/check_catchup.py      prints what is wrong; exit code 1 when something is

Every lesson: on its strand's Short path in the same grade, in the path's order; the title is the one in lessons/index.json;
4 different problems, then a 2 question check (or one exit slide that asks 2 questions); every slide and key exists in the
lesson, and every problem but a PK4 We Do is on the lesson's sheet or Extra Practice page, with an answer in its key.
"""
import json, re, sys
from pathlib import Path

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


def answers(html):
    m = re.search(r'<script[^>]*id="aw-key"[^>]*>(.*?)</script>', html, re.S)
    return json.loads(m.group(1)).get('q', {}) if m else {}


def main():
    D = json.loads((LES / 'intervention/catchup.json').read_text())
    PW = {s['id']: s for s in json.loads((LES / 'intervention/pathways.json').read_text())['strands']}
    IX = {l['path'].split('/')[1]: l for l in json.loads((LES / 'index.json').read_text())['lessons']}
    BY = {l['id']: k for k, l in IX.items()}
    bad, used = [], set()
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
        if len(P) != 4 or len(C) != (1 if l.get('two') else 2) or len({c for c, _ in P + C}) != len(P + C):
            bad.append(f'{s}: not 4 problems and a 2 question check')
        if not C or C[0][0] != 'E1':
            bad.append(f'{s}: the check does not start with the exit ticket')
        n = slides((LES / s / 'index.html').read_text())
        html = {f: (LES / s / f'{f}.html').read_text() if (LES / s / f'{f}.html').exists() else '' for f in ('sheet', 'extra')}
        if not n['I']:
            bad.append(f'{s}: no I Do slide for Make it and See it')
        for code, key in P + C + ([['E1', 'exit-1']] if l.get('two') else []):
            if int(code[1:]) > n[code[0]]:
                bad.append(f'{s}: no slide {code}')
            page = html['extra' if code[0] == 'X' else 'sheet']
            if f'data-q="{key}"' not in page:
                if not (s.startswith('pk-') and code[0] == 'W'):
                    bad.append(f'{s}: {code} ({key}) is not on its page')
            elif not answers(page).get(key):
                bad.append(f'{s}: {code} ({key}) has no answer in the key')
    for x in bad:
        print('  ' + x)
    print(f"catch-up path: {sum(len(v) for g in D['strands'].values() for v in g.values())} places, {len(D['lessons'])} lessons, {len(bad)} wrong")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
