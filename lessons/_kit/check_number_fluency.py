"""Math check for Number Fluency (lessons/player/fluency/<grade>.json): every fact's answer is worked out again here.
Run from the repo root: python3 lessons/_kit/check_number_fluency.py   (exit 1 if a fact is wrong)"""
import json, os, re, sys
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def num(x):
    x = x.replace(',', '').strip()
    if re.fullmatch(r'-?\d+/\d+', x): return F(x)
    if re.fullmatch(r'-?\d+ \d+/\d+', x): w, fr = x.split(' '); return int(w) + F(fr)
    return F(x)


SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')


def ev(e):
    e = re.sub(r'(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: str(int(m.group(1)) ** int(m.group(2).translate(SUP))), e)   # 10³ (5.NBT.A.2)
    e = re.sub(r'(\d+) (\d+)/(\d+)', r'(\1+\2/\3)', e)         # a mixed number: 2 1/3
    e = re.sub(r'(\d+)/(\d+)', r'(\1/\2)', e)                    # a fraction is one number: 3 ÷ 1/4 = 3 ÷ (1/4)
    e = e.replace('×', '*').replace('÷', '/').replace('−', '-').replace(',', '')
    if not re.fullmatch(r'[\d\s+\-*/().]+', e): raise ValueError(e)
    toks = re.findall(r'\d+\.\d+|\d+|[-+*/()]', e)
    return eval(''.join('F("%s")' % t if t[0].isdigit() else t for t in toks), {'F': F})


SHAPE = {k: dict(zip(('sides', 'corners'), v)) for k, v in {'triangle': (3, 3), 'square': (4, 4), 'rectangle': (4, 4), 'circle': (0, 0),
         'pentagon': (5, 5), 'hexagon': (6, 6)}.items()}
SHAPE.update({k: dict(zip(('faces', 'vertices'), v)) for k, v in {'cube': (6, 8), 'cuboid': (6, 8), 'square-based pyramid': (5, 5),
              'triangular prism': (5, 6)}.items()})
HALVES = {'□ halves make 1 whole': '2', '□ quarters make 1 whole': '4', '1 whole = □ halves': '2', '1 whole = □ quarters': '4',
          'A shape cut in halves has □ equal parts': '2', 'A shape cut in quarters has □ equal parts': '4', '2 quarters make □ half': '1',
          '□ quarters make 1 half': '2'}
# Common Core ladders, PK to Grade 1: no × or ÷ (times tables from Grade 3) and numbers no bigger than the grade counts to
TOP = {'PK': 20, 'K': 100, 'G1': 120}


def check(f):
    t, a = f['t'], f['a']
    if f.get('x'): return num(f['x'][0]) / num(f['x'][1]) == num(a)
    if 'd' in f: return int(a) == f['d']
    if f.get('p'): return f['p'].count('<circle') == int(a)
    m = re.fullmatch(r'(\d+) rows of (\d+) squares = □ squares', t)      # area facts (topic strip, 3.MD.C.7)
    if m: return int(m.group(1)) * int(m.group(2)) == num(a)
    m = re.fullmatch(r'Which is (more|greater): (\d+) or (\d+)\?', t)        # PK and K compare (K.CC.C.6-7)
    if m: return int(a) == max(int(m.group(2)), int(m.group(3))) and m.group(2) != m.group(3)
    m = re.fullmatch(r'A ([a-z -]+) has □ (sides|corners|faces|vertices)', t)    # shapes (K.G.B.4, 1.G.A.1)
    if m: return SHAPE[m.group(1)][m.group(2)] == int(a)
    m = re.fullmatch(r'Decimal: (\d+/10|\d+/100)', t)                          # 4.NF.C.6: the form of the answer is asked
    if m: return '/' not in a and num(m.group(1)) == num(a)
    m = re.fullmatch(r'Mixed number: (\d+)/(\d+) = □', t)                     # 4.NF.B.3
    if m: w, fr = a.split(' '); return num(m.group(1) + '/' + m.group(2)) == num(a) and int(fr.split('/')[0]) < int(fr.split('/')[1])
    if t in HALVES: return HALVES[t] == a                                       # halves and quarters (1.G.A.3)
    m = re.fullmatch(r'Share (\d+) between (\d+)\. Each gets □', t)           # PK sharing
    if m: return int(m.group(1)) == int(m.group(2)) * int(a)
    m = re.fullmatch(r'Rectangle (\d+) (cm|m) by (\d+) \2: (area|perimeter) = □ \2²?', t)   # 4.MD.A.3
    if m: x, y = int(m.group(1)), int(m.group(3)); return (x * y if m.group(4) == 'area' else 2 * (x + y)) == num(a)
    m = re.fullmatch(r'Box (\d+) cm by (\d+) cm by (\d+) cm: volume = □ cm³', t)                # 5.MD.C.5
    if m: return int(m.group(1)) * int(m.group(2)) * int(m.group(3)) == num(a)
    t = re.sub(r' (g|kg|mL|L|cm|m)\b', '', t).replace('°', '')            # one unit all through: grams, mL (3.MD.A.2), cm, m (2.MD.B.5), degrees (4.MD.C.7)
    s = t.replace('□', a)
    m = re.fullmatch(r'Double ([\d,.]+)', t)
    if m: return 2 * num(m.group(1)) == num(a)
    m = re.fullmatch(r'([½⅓¼⅕⅛]) of ([\d,.]+)', t)
    if m: return num(m.group(2)) * {'½': F(1, 2), '⅓': F(1, 3), '¼': F(1, 4), '⅕': F(1, 5), '⅛': F(1, 8)}[m.group(1)] == num(a)
    m = re.fullmatch(r'Half of ([\d,.]+)', t)
    if m: return num(m.group(1)) / 2 == num(a)
    m = re.fullmatch(r'([\d,]+) (more|less) than ([\d,]+)', t)
    if m: return num(m.group(3)) + (1 if m.group(2) == 'more' else -1) * num(m.group(1)) == num(a)
    m = re.fullmatch(r'Round ([\d,.]+) to the nearest ([\d,]+|whole number|tenth|hundredth|ten|hundred|thousand)', t)
    if m:
        n = num(m.group(1)); u = {'whole number': 1, 'ten': 10, 'hundred': 100, 'thousand': 1000, 'tenth': F(1, 10), 'hundredth': F(1, 100)}.get(m.group(2)) or num(m.group(2))
        q = n / u; r = int(q) + (1 if q - int(q) >= F(1, 2) else 0)
        return r * u == num(a)
    if re.fullmatch(r'[\d,.]+(, [\d,.]+){2,}', s):          # a counting sequence: same step all the way
        v = [num(x) for x in s.split(', ')]; d = v[1] - v[0]
        return all(v[i + 1] - v[i] == d for i in range(len(v) - 1))
    m = re.fullmatch(r'(.+?) ([<>=]) (.+)', s)
    if m and a in '<>=' and '□' in t:
        l, r = ev(m.group(1)), ev(m.group(3)); return {'<': l < r, '>': l > r, '=': l == r}[a]
    if '=' in s:
        parts = s.split('=')
        vals = [ev(p) for p in parts]; return all(v == vals[0] for v in vals)
    return ev(t) == num(a)


def open_form(f):
    """A question with a fraction, no box and no form asked, that has two right answers a student can write
    (1/10: 1/10 or 0.1; 1/4 + 1/4: 2/4 or 1/2; 14/6: 14/6 or 2 1/3). It must ask for one: "Decimal: 1/10", "1/4 + 1/4 = □/4"."""
    t, a = f['t'], f['a']
    if '□' in t or not re.search(r'\d/\d', t) or f.get('x') or ':' in t: return False
    if re.fullmatch(r'\d+/\d+', t): return True
    ds = [int(x) for x in re.findall(r'/(\d+)', t)]; v = num(a)
    if v.denominator == 1: return False                                        # a whole number
    d = max(ds) if re.search(r'[+−]', t) else 1
    if '×' in t:
        d = 1
        for x in ds: d *= x
    return d % v.denominator == 0 and d != v.denominator


bad, unk, n, opn = [], [], 0, []
for g in ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']:   # one picture, one fact: a bank never holds the same fact twice
    for s in json.load(open(os.path.join(ROOT, 'lessons', 'player', 'fluency', g + '.json')))['skills']:
        ks = [json.dumps({k: v for k, v in f.items() if k != 's'}, sort_keys=True) for f in s['facts']]
        if len(ks) != len(set(ks)): bad.append((g, s['id'], 'the same fact twice', len(ks) - len(set(ks))))
ccss_bad = []
for g in ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']:
    D = json.load(open(os.path.join(ROOT, 'lessons', 'player', 'fluency', g + '.json')))
    seen = set()
    # the ladder's facts, and the topic of the week skills (CCSS ladders; the Pick-only extras have their own check)
    facts = [f for L in D['levels'] for f in L['facts']] + [f for s in D['skills'] if s.get('topic') for f in s['facts']]
    ccss = os.path.exists(os.path.join(ROOT, 'lessons', 'papers', 'fluency', 'ccss', g + '.json'))
    for f in facts:
        k = (f['t'], f['a'], str(f.get('x')), f.get('d'), f.get('p') or '')   # the whole picture: two pictures can start the same
        if k in seen: continue
        seen.add(k); n += 1
        try:
            if not check(f): bad.append((g, f['s'], f['t'], f['a']))
            if open_form(f): opn.append((g, f['s'], f['t'], f['a']))
        except Exception as e:
            unk.append((g, f['s'], f['t'], f['a']))
        # Common Core ladders (Grade 3, 3.OA.C.7): x and / facts stay within 10 x 10 (no 11s or 12s, no dividend over 100)
        if ccss and g == 'G3' and re.search(r'[×÷]', f['t']):
            v = [int(x) for x in re.findall(r'\d+', f['t'].replace(',', ''))] + ([int(f['a'])] if f['a'].isdigit() else [])
            mt = re.fullmatch(r'(\d+|□) ([×÷]) (\d+|□)( = (\d+))?', f['t'])
            fs = [x for x in v if x <= 100]
            if not mt or max(v) > 100 or (mt.group(2) == '×' and any(int(x) > 10 for x in (mt.group(1), mt.group(3)) if x != '□')) \
                    or (mt.group(2) == '÷' and (int(f['a']) > 10 or (mt.group(3) != '□' and int(mt.group(3)) > 10))):
                ccss_bad.append((g, f['s'], f['t'], f['a']))
        if ccss and g in TOP and not f['s'].startswith(g + '-x-'):
            v = [int(x) for x in re.findall(r'\d+', f['t'])] + ([int(f['a'])] if f['a'].isdigit() else [])
            if re.search(r'[×÷]', f['t']) or (v and max(v) > TOP[g] and not (g == 'PK' and f['s'] == 'PK-w-cnt30')):
                ccss_bad.append((g, f['s'], f['t'], f['a']))
        # Common Core ladders, other grades: no times tables before Grade 3 (G2: no x or / at all); no 11s or 12s tables (G4, G5)
        if ccss and g in ('PK', 'K', 'G1', 'G2') and re.search(r'[×÷]', f['t']):
            ccss_bad.append((g, f['s'], f['t'], f['a']))
        if ccss and g in ('G4', 'G5'):
            mt = re.fullmatch(r'([\d,]+|□) ([×÷]) ([\d,]+|□)( = [\d,]+)?', f['t'])
            if mt and f['a'].replace(',', '').isdigit():
                x, y = [int(f['a'].replace(',', '')) if v == '□' else int(v.replace(',', '')) for v in (mt.group(1), mt.group(3))]
                tb = (11, 12)
                if mt.group(2) == '×' and ((x in tb and y <= 12) or (y in tb and x <= 12)): ccss_bad.append((g, f['s'], f['t'], f['a']))
                if mt.group(2) == '÷' and y <= 12 and (y in tb or (x % y == 0 and x // y in tb)): ccss_bad.append((g, f['s'], f['t'], f['a']))
print(n, 'facts checked;', len(bad), 'wrong;', len(unk), 'not checked;', len(ccss_bad), 'outside Common Core (G3 within 10 x 10; PK, K, G1, G2 no x or /; PK, K, G1 within 20, 100, 120; G4, G5 no 11s or 12s)')
for x in bad: print('WRONG', x)
for x in unk[:40]: print('NOT CHECKED', x)
for x in opn[:40]: print('TWO RIGHT ANSWERS (ask for one form)', x)
for x in ccss_bad[:40]: print('NOT CCSS', x)
sys.exit(1 if bad or ccss_bad or opn or unk else 0)
