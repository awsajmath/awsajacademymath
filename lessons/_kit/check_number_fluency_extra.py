#!/usr/bin/env python3
"""Math check for the Phase 3 extra Number Fluency skills (time, money, measures): every answer recomputed."""
import json, re, sys
from decimal import Decimal as D
HERE = __file__.rsplit('/', 3)[0]
U = {'km': 100000, 'm': 100, 'cm': 1, 'mm': D('0.1'), 'kg': 1000, 'g': 1, 'L': 1000, 'mL': 1, 'l': 1000, 'ml': 1}
TW = {'1 hour': 60, 'Half an hour': 30, 'A quarter of an hour': 15, '1 minute': 60, '1 day': 24, '1 week': 7, '1 year': 12,
      '2 hours': 120, '3 hours': 180, '1 year (months)': 12}
n = bad = unk = 0
num = lambda s: D(s.replace(',', ''))
def check(t, a):
    m = re.fullmatch(r'QR ([\d.]+) \+ QR ([\d.]+) = QR □', t)
    if m: return num(m[1]) + num(m[2]) == num(a)
    m = re.fullmatch(r'Pay QR ([\d.]+) for QR ([\d.]+)\. Change: QR □', t)
    if m: return num(m[1]) - num(m[2]) == num(a)
    m = re.fullmatch(r'([\d.,]+) (\w+) = □ (\w+)', t)
    if m and m[2] in U and m[3] in U: return num(m[1]) * D(U[m[2]]) / D(U[m[3]]) == num(a)
    m = re.fullmatch(r'From (\d+):(\d\d) to (\d+):(\d\d) is □ minutes', t)
    if m: return (int(m[3]) * 60 + int(m[4])) - (int(m[1]) * 60 + int(m[2])) == int(a)
    m = re.fullmatch(r'(.+) = □ (\w+)', t)
    if m:   # time units, worked in seconds
        TU = {'second': 1, 'minute': 60, 'hour': 3600, 'day': 86400, 'week': 604800}
        tu = lambda w: TU.get(w.rstrip('s'))
        lhs, AMT = m[1], {'Half a': D('0.5'), 'Half an': D('0.5'), 'A quarter of an': D('0.25')}
        if lhs == '1 year' and m[2] == 'months': return int(a) == 12
        secs = D(0)
        for part in lhs.split(' and '):
            q = re.fullmatch(r'(\d+|Half an?|A quarter of an) (\w+)', part)
            if not q or not tu(q[2]): return None
            secs += (AMT[q[1]] if q[1] in AMT else D(q[1])) * tu(q[2])
        if not tu(m[2]): return None
        return secs / tu(m[2]) == num(a)
    return None
for g in ['G1', 'G2', 'G3', 'G4', 'G5']:
    d = json.load(open(f'{HERE}/lessons/player/fluency/{g}.json'))
    for s in d['skills']:
        if not s.get('x'): continue
        for f in s['facts']:
            n += 1; t, a, G = f['t'], f['a'], f.get('g')
            if G and G['k'] == 'clock': ok = a == '%d:%02d' % (G['h'], G['m'])
            elif G and G['k'] == 'money': ok = int(a) == sum(G['v'])
            else: ok = check(t, a)
            if ok is None: unk += 1; print('NOT CHECKED', s['id'], t, a)
            elif not ok: bad += 1; print('WRONG', s['id'], t, a)
print(f'{n} extra facts checked; {bad} wrong; {unk} not checked')
sys.exit(1 if bad or unk else 0)
