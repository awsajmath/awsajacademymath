#!/usr/bin/env python3
"""Math check for the Phase 3 extra Number Fluency skills (time, money, measures, fractions, decimals, percents): every answer recomputed."""
import json, re, sys
from decimal import Decimal as D
HERE = __file__.rsplit('/', 3)[0]
U = {'km': 100000, 'm': 100, 'cm': 1, 'mm': D('0.1'), 'kg': 1000, 'g': 1, 'L': 1000, 'mL': 1, 'l': 1000, 'ml': 1}
TW = {'1 hour': 60, 'Half an hour': 30, 'A quarter of an hour': 15, '1 minute': 60, '1 day': 24, '1 week': 7, '1 year': 12,
      '2 hours': 120, '3 hours': 180, '1 year (months)': 12}
n = bad = unk = 0
num = lambda s: D(s.replace(',', ''))
from fractions import Fraction as F
FR = r'(\d+)/(\d+)'
def qv(x):   # a number, a decimal or "n/d" as an exact Fraction
    m = re.fullmatch(FR, x)
    return F(int(m[1]), int(m[2])) if m else F(num(x))
def check_fdp(t, a):
    """Fractions, decimals and percents (nf_extra_fdp.py), recomputed with exact fractions."""
    Q = r'(\d+/\d+|\d+(?:\.\d+)?)'
    m = re.fullmatch(Q + r' □ ' + Q, t)
    if m: x, y = qv(m[1]), qv(m[2]); return a == ('<' if x < y else '>' if x > y else '=')
    m = re.fullmatch(FR + r' ([+−]) ' + FR + r' = □', t)
    if m:   # same denominator: the answer keeps it
        if m[2] != m[5]: return False
        want = int(m[1]) + int(m[4]) if m[3] == '+' else int(m[1]) - int(m[4])
        return a == '%d/%s' % (want, m[2])
    m = re.fullmatch(Q + r' = □/(\d+)', t)
    if m: return qv(m[1]) == F(int(a), int(m[2]))
    m = re.fullmatch(Q + r' = (\d+)/□', t)
    if m: return int(a) > 0 and qv(m[1]) == F(int(m[2]), int(a))
    m = re.fullmatch(r'□/(\d+) = ' + Q, t)
    if m: return F(int(a), int(m[1])) == qv(m[2])
    m = re.fullmatch(Q + r' = □%', t)
    if m: return qv(m[1]) * 100 == qv(a)
    m = re.fullmatch(r'(\d+)% = □/100', t)
    if m: return int(m[1]) == int(a)
    m = re.fullmatch(r'(\d+)% of (\d+) = □', t)
    if m: return F(int(m[1]) * int(m[2]), 100) == qv(a)
    m = re.fullmatch(r'([\d.]+) \+ □ = (\d+)', t) or re.fullmatch(r'□ \+ ([\d.]+) = (\d+)', t)
    if m: return num(m[1]) + num(a) == num(m[2])
    m = re.fullmatch(Q + r' = □', t)
    if m:   # a fraction worth a whole number, or tenths and hundredths as a decimal
        if '/' in a: return None
        return qv(m[1]) == qv(a)
    m = re.fullmatch(r'(\d+) = □/1', t)
    if m: return a == m[1]
    return None
def check(t, a):
    if re.search(r'\d/\d|%|/□|□/|\d\.\d+ \+ □|□ \+ \d\.', t):
        return check_fdp(t, a)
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
            elif G and G['k'] == 'frac':   # n of d equal parts shaded, answer n/d; the shape must have d parts
                ok = a == '%d/%d' % (G['n'], G['d']) and 0 < G['n'] <= G['d'] and G['sh'] in ('bar', 'circle', 'rect') and (G['sh'] != 'rect' or G['d'] in (4, 6, 8, 9, 10, 12))
            else: ok = check(t, a)
            if ok is None: unk += 1; print('NOT CHECKED', s['id'], t, a)
            elif not ok: bad += 1; print('WRONG', s['id'], t, a)
print(f'{n} extra facts checked; {bad} wrong; {unk} not checked')
sys.exit(1 if bad or unk else 0)
