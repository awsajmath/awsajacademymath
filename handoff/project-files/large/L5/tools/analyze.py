#!/usr/bin/env python3
"""L5 scope counts from the scan files. python3 analyze.py cheap.jsonl open.jsonl dataq.json"""
import json, re, sys, collections
cheap_f, open_f, dq_f = sys.argv[1:4]
DQ = json.load(open(dq_f)) if dq_f != '-' else None
G = lambda s: s.split('-')[0].upper()
GR = ['K', 'G1', 'G2', 'G3', 'G4', 'G5']

def load(f):
    return [json.loads(l) for l in open(f) if '"q"' in l]

def onslide(r):
    return DQ is None or (DQ.get(r['slug']) is not None and r['q'] in DQ[r['slug']])

# ---------- 1. cheap pass: all lessons
C = collections.defaultdict(collections.Counter)
for r in load(cheap_f):
    c = C[G(r['slug'])]
    if not onslide(r): c['guide only (not on a slide)'] += 1; continue
    c['problems on slides'] += 1
    if r['hidden'] is not None: c['hidden'] += 1
    elif not r['has']: c['no Steps'] += 1
    if r.get('words'): c['words only (card picture kept)'] += 1
    if r.get('picBad'): c['picture safety fallback'] += 1
print('== all lessons (cheap pass)')
keys = ['problems on slides', 'no Steps', 'hidden', 'words only (card picture kept)', 'picture safety fallback', 'guide only (not on a slide)']
print('grade', *keys, sep=' | ')
for g in GR: print(g, *[C[g][k] for k in keys], sep=' | ')
print('All', *[sum(C[g][k] for g in GR) for k in keys], sep=' | ')

# ---------- 2. open pass: sample
EQ = re.compile(r'(?<![+−\-×x÷=/.,\d]\s)(?<![+−\-×x÷=/.,\d])(\d[\d,]*(?:\.\d+)?)\s*([+−\-×x÷])\s*(\d[\d,]*(?:\.\d+)?)\s*=\s*(\d[\d,]*(?:\.\d+)?)(?![\d.,]*\s*r\b)(?![\d.,]*\s*[+−\-×x÷/])(?![\d.,]*\s*(?:cm|mm|m|kg|g|ml|l|min|minutes|hours|p|c)\b)')
def num(s): return float(s.replace(',', ''))
def bad_math(t):
    out = []
    for a, op, b, c in EQ.findall(t):
        try:
            A, B, Cc = num(a), num(b), num(c)
            v = {'+': A + B, '−': A - B, '-': A - B, '×': A * B, 'x': A * B, '÷': A / B if B else None}[op]
            if v is not None and abs(v - Cc) > 1e-6 and not (op == '÷' and int(A) % int(B or 1)): out.append(f'{a} {op} {b} = {c}')
        except Exception: pass
    return out
GENW = re.compile(r'the part of the picture that shows it|the step that found the answer', re.I)
O = [r for r in load(open_f) if onslide(r)]
K = collections.defaultdict(collections.Counter); EX = collections.defaultdict(list)
def hit(g, k, r, why=''):
    K[g][k] += 1
    if len(EX[k]) < 6: EX[k].append(f"{r['slug']} {r['q']}: {why}"[:220])
for r in O:
    g = G(r['slug']); K[g]['problems'] += 1
    if r.get('hidden') is not None: hit(g, 'hidden', r); continue
    if not r['has']: hit(g, 'no Steps', r); continue
    if r.get('openFail') or not r.get('steps'): hit(g, 'button but no run', r); continue
    K[g]['with Steps'] += 1
    S = r['steps']; last = S[-1]; allt = ' '.join(S); p = r.get('prompt', '')
    if r.get('src') == 'example': hit(g, 'worked example only (other numbers)', r, p[:60])
    if any(re.match(r'^\s*(box \d+|the answer)\s*[.:]?\s*$', s, re.I) for s in S): hit(g, 'answer-key steps ("Box 1.", "The answer.")', r, ' / '.join(S)[:120])
    bm = [e for e in bad_math(re.sub(r'(it is false|is not|not right|mistake)[^.]*', '', allt, flags=re.I)) if e.replace(' ', '') not in p.replace(' ', '')]
    if bm: hit(g, 'a sum on screen is wrong', r, '; '.join(bm))
    so = re.search(r'\bSo\b(.*)$', last)
    sol = so.group(1) if so else ''
    lastfail = ''
    if not so and not re.search(r'\d|\b(yes|no|true|false)\b|[<>=]', last, re.I): lastfail = 'last step words give no answer (answer chip put beside)'
    elif re.search(r'So it is true:.*=.*=', last): lastfail = 'one "So it is true" for several items'
    elif re.search(r'\br,\s*\d', last): lastfail = 'remainder broken ("r, 2")'
    elif re.search(r'So (\w+\) )?\d[\d,.]* (does|do|can|could|did|will)\b', last) or re.search(r'\b[a-d]\) \d', sol) or re.search(r'So \w*\s?___', last): lastfail = 'So line word order or choice letter'
    elif so:
        eqs = re.findall(r'\d[\d,.]*\s*[+−\-×÷]\s*\d[\d,.]*\s*=\s*\d[\d,.]*', sol)
        if len(eqs) >= 2 and len(set(eqs)) < len(eqs): lastfail = 'So line repeats one answer'
    elif re.search(r'\b(and|,)\b', p) and len(re.findall(r'=\s*($|[A-Za-z])', p)) >= 2 and len(re.findall(r'\d', last)) < 2: lastfail = 'several answers, last step gives one or none'
    if not so and not lastfail and S and re.search(r'^(circle|write|draw|match|join|sort|tick)\b', last.strip(), re.I) and not re.search(r'\d', last): lastfail = 'ends on an instruction with no answer'
    if lastfail: hit(g, 'last line the So builder cannot handle', r, lastfail + ' | ' + last[:110]); K[g]['  ' + lastfail] += 1
    if GENW.search(r.get('why') or ''): K[g]['generic Why'] += 1
    if re.match(r'We find the (answer|missing number)\.?$', r.get('goal') or ''): K[g]['generic goal'] += 1
    vis, card = r.get('vis') or '', r.get('card') or ''
    if (card == 'number line' and vis not in ('hops', 'pic', 'nl')) or (card == 'clock' and vis not in ('clock', 'pic')):
        hit(g, 'Steps draw another kind of picture than the card', r, f'card {card}, steps {vis}')
    if vis in ('words', 'chips', 'eq', 'choice'): K[g]['no model (words, chips, equation, choice)'] += 1
    # models
    pp = p.replace(',', '')
    m = re.search(r'(?<![\d.])(\d{1,2})\s*[×x]\s*(\d{1,2})\s*=\s*$', pp.strip()) or re.match(r'^\s*(\d{1,2})\s*[×x]\s*(\d{1,2})\s*=', pp)
    if m and int(m.group(1)) <= 12 and int(m.group(2)) <= 12: K[g]['MODEL times fact'] += 1; K[g][f'  times fact vis {vis}'] += 1
    m = re.search(r'(?<![\d.])(\d{1,3})\s*÷\s*(\d{1,2})(?![\d.])', pp)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if b and a <= 144 and b <= 12 and a % b == 0 and a // b <= 12: K[g]['MODEL division fact'] += 1; K[g][f'  div fact vis {vis}'] += 1
    m = re.search(r'(?<![\d.])(\d{3,5})\s*÷\s*(\d{1,2})(?![\d.])', pp)
    if m and not re.search(r'÷\s*(10|100|1000)\b', pp): K[g]['MODEL written division'] += 1; K[g][f'  written div vis {vis}'] += 1
    if re.search(r'\b(share|shared|sharing|equally|groups of)\b', p, re.I) and re.search(r'÷|share|group', p): K[g]['MODEL share or group (words)'] += 1; K[g][f'  share/group vis {vis}'] += 1
    if re.search(r'\d+\s*/\s*\d+\s+of\s+\d|\d+%\s+of\s+\d|(half|quarter|third|fourth)s? of \d', p, re.I): K[g]['MODEL fraction of an amount'] += 1; K[g][f'  frac of amount vis {vis}'] += 1
    words = re.findall(r'[A-Za-z]{3,}', p)
    if len(words) >= 12 and len(re.findall(r'\d+', p)) >= 2 and re.search(r'how many|how much|find|altogether|left|more|fewer', p, re.I) and not re.search(r'true or false|circle|match', p, re.I):
        K[g]['MODEL word problem'] += 1; K[g][f'  word problem vis {vis}'] += 1
print('\n== sample (open pass): problems on slides, opened one by one')
allk = sorted({k for g in K for k in K[g]})
for k in allk:
    row = [K[g][k] for g in GR]
    if sum(row) >= 3 or not k.startswith('  '): print(f'{k:55s}', *row, '| all', sum(row))
print('\n== examples')
for k, v in EX.items():
    print('#', k); [print('   ', x) for x in v]
