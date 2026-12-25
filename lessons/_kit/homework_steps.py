"""Homework and Daily Warm-up papers: real steps in place of "Box 1." and "The answer." (Tim's audit, 25 Dec, fix 11).

These items are the lesson's own "Check: what do I already know?" problems (source_lesson.problem "Today's prerequisite"),
and those have steps written by hand in lessons/steps-write/<slug>.json (pre-0, pre-1, ...). Each item whose steps say only
"Box 1." / "The answer." gets the steps of its own problem; this year's fraction and decimal sums are worked out here (sums). An item is matched by its words and numbers AND its answer; an
item with no sure match is left as it is and listed.
    python3 lessons/_kit/homework_steps.py [--check] [--list]      then publish.py --write (the papers live in the bundles)
"""
import glob, html, json, os, re, sys
from decimal import Decimal
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SMALL = {'the', 'a', 'an', 'is', 'and', 'or', 'on', 'in', 'of', 'to', 'card', 'picture', 'first', 'second', 'middle', 'number'}
EMPTY = re.compile(r'^\s*(Box \d+|The answer)\.?\s*$')


def plain(s):
    """words and numbers only: tags, hidden parts and pictures out"""
    s = re.sub(r'<(svg|style|script)\b.*?</\1>', ' ', str(s or ''), flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def toks(s):
    s = re.sub(r'(?<=\d),(?=\d{3})', '', plain(s).lower().replace('−', '-'))
    return re.findall(r'\d+(?:\.\d+)?|[a-z]+|[+×÷=<>-]', s)


def norm(a):
    return ' '.join(re.findall(r'\d+(?:\.\d+)?|[a-z]+|[<>=]', re.sub(r'(?<=\d),(?=\d{3})', '', plain(a).lower())))


def checks(slug):
    """the lesson page's Check problems: {q: words}"""
    p = os.path.join(ROOT, slug, 'index.html')
    if not os.path.exists(p): return {}
    t = open(p, encoding='utf-8').read(); out = {}
    for s in re.findall(r'<section data-sec="Check">.*?</section>', t, re.S):
        if 'Check answers' in s: continue
        for c in s.split('<div class="ccell">')[1:]:
            c = re.sub(r'<b class="badge">.*?</b>', '', c); c = re.sub(r'<div class="?answer.*?</div>|<div class=aval>.*?</div>', ' ', c, flags=re.S)
            out[f'pre-{len(out)}'] = plain(c)
    return out


def score(item, words):
    say = re.sub(r'^\s*Say:\s*', '', str(item.get('read_aloud') or ''))
    A, B = set(toks(say)) | set(toks(item.get('prompt'))), set(toks(words))
    na, nb = {x for x in A if x[0].isdigit()}, {x for x in B if x[0].isdigit()}
    return len(A & B) / max(1, len(A | B)), na, nb


def frac(s):
    m = re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', s)
    return (int(m[1] or 0) + Fraction(int(m[2]), int(m[3])), int(m[3])) if m else (Fraction(int(s)), 1) if re.fullmatch(r'\d+', s) else (None, 0)


WORD = {'half': 2, 'halve': 2, 'quarter': 4, 'third': 3, 'fourth': 4, 'fifth': 5, 'sixth': 6, 'seventh': 7, 'eighth': 8, 'ninth': 9, 'tenth': 10, 'eleventh': 11, 'twelfth': 12, 'twentieth': 20, 'hundredth': 100}


def told(x):
    """"6 and 1 fifth" -> "6 1/5" """
    m = re.fullmatch(r'(?:(\d+) and )?(\d+) ([a-z]+?)s?', x.strip())
    if m and m[3] in WORD: return ((m[1] + ' ') if m[1] else '') + f'{m[2]}/{WORD[m[3]]}'
    return x.strip()


def fmt(v, d):
    """v in parts of 1/d, as the paper writes it (not simplified)"""
    n = v * d; w, r = divmod(int(n), d)
    return str(w) if r == 0 else f'{w} {r}/{d}' if w else f'{r}/{d}'


def sums(item):
    """This year's fraction and decimal sums ("2.6 plus 1.75 equals what?", "4 times 1 sixth"): worked out here, and used only
    when the result is the paper's own answer."""
    say = re.sub(r'^\s*Say:\s*"?|"?\s*$', '', str(item.get('read_aloud') or '')); ans = plain(item.get('answer'))
    m = re.match(r'([\d.,]+) (?:plus|minus|[+−]) ([\d.,]+) (?:equals|=)', say)
    if m and ('.' in m[1] + m[2]):
        a, b = m[1].replace(',', ''), m[2].replace(',', ''); add = ' plus ' in say or ' + ' in say; k = max(len(x.partition('.')[2]) for x in (a, b))
        A, B = (f'{Decimal(x):.{k}f}' for x in (a, b)); r = Decimal(a) + Decimal(b) if add else Decimal(a) - Decimal(b)
        if Decimal(ans.replace(',', '')) != r: return None
        s = [f'Line up the decimal points: {A} and {B}.' if (A, B) == (a, b) else f'Give both numbers {k} decimal place{"s" if k > 1 else ""}: {A} and {B}. Line up the decimal points.']
        return s + [('Add' if add else 'Subtract') + ' from right to left. Put the decimal point in line.', f'So {a} {"+" if add else "−"} {b} = {ans}.']
    m = re.match(r'(.+?) (plus|minus|times) (.+?)\. (?:What|Write)', say)
    if not m: return None
    x, y = told(m[1]), told(m[3]); (a, da), (b, db) = frac(x), frac(y); (v, dv) = frac(ans)
    if a is None or b is None or v is None or max(da, db) == 1: return None
    if m[2] == 'times':
        if da != 1 or a * b != v: return None
        if b >= 1:
            w, n = int(b), int((b % 1) * db); top = int(a) * n
            return [f'Multiply the whole number: {x} × {w} = {int(a) * w}.', f'Multiply the fraction: {x} × {n}/{db} = {top}/{db}.' + (f' That is {fmt(Fraction(top, db), db)}.' if top >= db else ''),
                    f'Add the 2 parts. So {x} × {y} = {ans}.'] if fmt(v, db) == ans else None
        n = b * db; top = a * n
        s = [f'{y} is {int(n)} part{"s" if n > 1 else ""}. Each part is 1/{db}.', f'{x} times {int(n)} part{"s" if n > 1 else ""} is {int(top)} parts: {int(top)}/{db}.']
        if int(top) >= db: s.append(f'{db}/{db} make 1 whole. {int(top)}/{db} is {fmt(v, db)}.')
        return s + [f'So {x} × {y} = {ans}.'] if fmt(v, db) == ans else None
    r = a + b if m[2] == 'plus' else a - b; d = max(da, db)
    if r != v or d % da or d % db or fmt(v, d) != ans: return None
    s = []
    for z, dz in ((x, da), (y, db)):
        if 1 < dz < d: s.append(f'Make the parts the same size: {z} = {(z.split(" ")[0] + " ") if " " in z else ""}{int(z.split(" ")[-1].split("/")[0]) * d // dz}/{d}.')
    if not s and min(da, db) > 1: s.append(f'The parts are the same size. Each part is 1/{d}.')
    P, Q = fmt(a, d), fmt(b, d); op = '+' if m[2] == 'plus' else '−'
    fa, fb = (a % 1) * d, (b % 1) * d
    if op == '+':
        if a >= 1 and b >= 1: s.append(f'Add the whole numbers: {int(a)} + {int(b)} = {int(a) + int(b)}.')
        elif max(a, b) >= 1: s.append(f'The whole number stays: {int(max(a, b))}.')
        if fa and fb: s.append(f'Add the parts: {int(fa)}/{d} + {int(fb)}/{d} = {int(fa + fb)}/{d}.' + (f' {d}/{d} make 1 whole.' if fa + fb >= d else ''))
        elif fa or fb: s.append(f'There is only 1 fraction, so it stays: {int(fa + fb)}/{d}.')
    elif fa >= fb:
        if fb: s.append(f'Subtract the parts: {int(fa)}/{d} − {int(fb)}/{d} = {int(fa - fb)}/{d}.')
        if b >= 1: s.append(f'Subtract the whole numbers: {int(a)} − {int(b)} = {int(a) - int(b)}.')
        elif a >= 1: s.append(f'The whole number stays: {int(a)}.')
        if fa and not fb: s.append(f'There is only 1 fraction, so it stays: {int(fa)}/{d}.')
    else:
        O = (f'{int(a) - 1} ' if a >= 2 else '') + f'{int(fa) + d}/{d}'
        s += [f'{int(fa)}/{d} is less than {int(fb)}/{d}. Open 1 whole: {P} = {O}.' if fa else f'Open 1 whole: {P} = {O}.', f'Subtract: {O} − {Q} = {ans}.']
    return s + [f'So {x} {op} {y} = {ans}.']


# written by hand: {(what the teacher says, the answer): steps}
HAND = {
    ('¼ + ¼ + ¼ = ___', '¾'): ['Each part is 1 fourth. The parts are the same size.', 'Count the fourths: 1, 2, 3.', 'So ¼ + ¼ + ¼ = ¾.'],
    ('4 hundreds = ___', '400'): ['1 hundred is 100.', 'Count in 100s, 4 times: 100, 200, 300, 400.', 'So 4 hundreds = 400.'],
    ('4 hundreds. How many? ___', '400'): ['1 hundred is 100.', 'Count in 100s, 4 times: 100, 200, 300, 400.', 'So 4 hundreds is 400.'],
    ('0.45 ___ 0.5', '<'): ['Give both numbers 2 decimal places: 0.45 and 0.50.', '45 hundredths is less than 50 hundredths.', 'So 0.45 < 0.5.'],
    ('Write < or >. 6.19 ___ 4.76', '>'): ['Look at the ones first: 6 and 4.', '6 is greater than 4.', 'The open side of the sign faces the bigger number.', 'So write >: 6.19 > 4.76.'],
    ('Which is longer: 1 meter or 1 kilometer?', '1 km'): ['1 meter is about one big step.', '1 kilometer is 1,000 meters.', 'So 1 km is longer.'],
    ('Which is greater: 46 or 64?', '64'): ['Look at the tens first: 4 tens and 6 tens.', '6 tens is more than 4 tens.', 'So 64 is greater.'],
    ('Which is greater: 2.31 or 2.38?', '2.38'): ['The ones are the same: 2. The tenths are the same: 3.', 'Look at the hundredths: 1 and 8.', '8 is more than 1. So 2.38 is greater.'],
    ('What is the 4 in 1.45 worth: 4, 0.4 or 0.04?', 'b) 0.4'): ['The 4 is the first digit after the decimal point.', 'That is the tenths place.', 'So the 4 is worth 4 tenths: 0.4.'],
    ('What comes after 0.9?', 'b) 1'): ['0.9 is 9 tenths.', '1 more tenth makes 10 tenths.', 'So 10 tenths is 1 whole. 1 comes after 0.9.'],
    ('Split the mixed number into a whole number and a fraction.', '3 and 2 fifths'): ['The big number is the whole number: 3.', 'The small part is the fraction: 2/5.', 'So it is 3 and 2 fifths.'],
    ('Give a factor pair of 12: ___ × ___ = 12', '1 × 12, 2 × 6 or 3 × 4'): ['Factors multiply to make 12.', 'Start at 1: 1 × 12 = 12. Then 2 × 6 = 12 and 3 × 4 = 12.', 'So 1 × 12, 2 × 6 or 3 × 4 is right.'],
    ('Estimate 5,993 + 4,011.', '10,000'): ['Round 5,993 to 6,000.', 'Round 4,011 to 4,000.', 'So 6,000 + 4,000 = 10,000.'],
    ('Count in tenths: 0.6, 0.7, 0.8, ___', 'a) 0.9'): ['Each number is 1 tenth more.', '8 tenths and 1 more tenth is 9 tenths.', 'So the next number is 0.9.'],
    ('86, 87, ___, ___', '88, 89'): ['Each number is 1 more.', '1 more than 87 is 88. 1 more than 88 is 89.', 'So the missing numbers are 88 and 89.'],
    ('8 + 2 + 8 + 2 = ___', '20'): ['8 + 2 = 10.', 'The next 8 + 2 is 10 too.', 'So 10 + 10 = 20.'],
    ('769: the tens digit is ___.', '6'): ['The last digit is the ones: 9.', 'The digit next to it, on the left, is the tens.', 'So the tens digit is 6.'],
    ('345: the tens digit is ___.', '4'): ['The last digit is the ones: 5.', 'The digit next to it, on the left, is the tens.', 'So the tens digit is 4.'],
    ('5, 6, ___, 8, ___, 10', '7, 9'): ['Each number is 1 more.', '1 more than 6 is 7. 1 more than 8 is 9.', 'So the missing numbers are 7 and 9.'],
    ('10, 11, ___, 13, ___', '12, 14'): ['Each number is 1 more.', '1 more than 11 is 12. 1 more than 13 is 14.', 'So the missing numbers are 12 and 14.'],
    ('5, 10, ___, ___', '15, 20'): ['Each number is 5 more.', '10 and 5 more is 15. 15 and 5 more is 20.', 'So the missing numbers are 15 and 20.'],
    ('2, 4, ___, ___', '6, 8'): ['Each number is 2 more.', '4 and 2 more is 6. 6 and 2 more is 8.', 'So the missing numbers are 6 and 8.'],
    ('10, 20, 30, ___, ___', '40, 50'): ['Each number is 10 more.', '30 and 10 more is 40. 40 and 10 more is 50.', 'So the missing numbers are 40 and 50.'],
    ('5 tens = ___', '50'): ['1 ten is 10.', 'Count in 10s, 5 times: 10, 20, 30, 40, 50.', 'So 5 tens = 50.'],
    ('5 + ___ = 9', '4'): ['The whole is 9. One part is 5.', 'Count on from 5: 6, 7, 8, 9. That is 4.', 'So 5 + 4 = 9.'],
    ('4 + 5 = ___', '9'): ['Start at the bigger number: 5.', 'Count on 4: 6, 7, 8, 9.', 'So 4 + 5 = 9.'],
    ('45 = ___ tens ___ ones', '4 tens 5 ones'): ['Look at the first digit: 4. That is the tens.', 'Look at the last digit: 5. That is the ones.', 'So 45 = 4 tens 5 ones.'],
    ('4,700 is between ___ and ___.', '4,000 and 5,000'): ['4,700 has 4 thousands.', 'The next thousand is 5,000.', 'So 4,700 is between 4,000 and 5,000.'],
    ('3.1 = ___ tenths', '31'): ['3 wholes are 30 tenths.', '0.1 is 1 more tenth.', 'So 3.1 = 31 tenths.'],
    ('0.6 = ___ hundredths', '60'): ['0.6 is 6 tenths.', '1 tenth is 10 hundredths.', 'So 6 tenths are 60 hundredths.'],
    ('0.5 = ___ tenths', '5'): ['The first digit after the decimal point is the tenths.', 'That digit is 5.', 'So 0.5 = 5 tenths.'],
    ('25/100 as a decimal: 0.25, 2.5 or 0.52?', '0.25'): ['25/100 is 25 hundredths.', 'Hundredths have 2 digits after the decimal point.', 'So 25/100 = 0.25.'],
    ('200 + 100 + 60 + 30 = ___', '390'): ['Add the hundreds: 200 + 100 = 300.', 'Add the tens: 60 + 30 = 90.', 'So 300 + 90 = 390.'],
    ('2,500 ÷ 100 = ___: 2.5, 25 or 250?', '25'): ['2,500 is 25 hundreds.', 'Each digit moves 2 places to the right.', 'So 2,500 ÷ 100 = 25.'],
    ('13 ÷ 4 = ___ r ___', '3 remainder 1'): ['Count in 4s: 4, 8, 12. That is 3 groups.', '13 − 12 = 1. 1 is left over.', 'So 13 ÷ 4 = 3 r 1.'],
    ('13 ___ 6: greater than, less than or equal to?', '> (13 is greater than 6)'): ['13 has 1 ten. 6 has no tens.', '13 is greater than 6.', 'So write >: 13 > 6.'],
    ('Subtract the money: QR 9 and 50 dh minus QR 2 and 60 dh.', 'QR 6 and 90 dh'): ['50 dh is less than 60 dh. Open QR 1: it is 100 dh.', 'Now it is QR 8 and 150 dh.', '150 − 60 = 90 dh. 8 − 2 = QR 6.', 'So the answer is QR 6 and 90 dh.'],
    ('Khalid pays QR 20 for QR 15 and 15 dh. Change?', 'QR 4 and 85 dh'): ['Count up from QR 15 and 15 dh to QR 16: 85 dh.', 'Count up from QR 16 to QR 20: QR 4.', 'So the change is QR 4 and 85 dh.'],
    ('Difference between QR 1 and 45 dh and QR 3 and 10 dh?', 'QR 1 and 65 dh'): ['Count up from QR 1 and 45 dh to QR 2: 55 dh.', 'Count up from QR 2 to QR 3 and 10 dh: QR 1 and 10 dh.', '55 + 10 = 65 dh. So the difference is QR 1 and 65 dh.'],
    ('8,881 dates go in boxes of 7. How many dates are left over?', '5'): ['Divide: 8,881 ÷ 7.', '7 × 1,268 = 8,876.', '8,881 − 8,876 = 5.', 'So 5 dates are left over.'],
    ('2,914 times 18 equals 52,452. Find 2,914 times 19.', '55,366'): ['19 groups is 1 more group than 18 groups.', 'Add 1 more group of 2,914.', 'So 52,452 + 2,914 = 55,366.'],
    ('How many quarters are shaded?', '3'): ['The whole is cut into 4 equal parts. Each part is 1 fourth.', 'Count only the shaded parts: 1, 2, 3.', 'So 3 fourths are shaded.'],
    ('The bar is 100%. It has 10 equal parts. What percent is shaded?', '70'): ['100% in 10 equal parts: each part is 10%.', 'Count the shaded parts in 10s: 10, 20, 30, 40, 50, 60, 70.', 'So 70% is shaded.'],
    ('The bar is 100%. It has 10 equal parts. What percent is shaded?', '80'): ['100% in 10 equal parts: each part is 10%.', 'Count the shaded parts in 10s: 10, 20, 30, 40, 50, 60, 70, 80.', 'So 80% is shaded.'],
    ('What fraction is shaded?', 'a) 3/4'): ['Count all the equal parts: 4. That is the denominator.', 'Count the shaded parts: 3. That is the numerator.', 'So 3/4 is shaded.'],
    ('P = (___, ___)', '(−3, 2)'): ['Start at 0. Go left to P: 3 steps. The x-coordinate is −3.', 'Go up to P: 2 steps. The y-coordinate is 2.', 'So P = (−3, 2).'],
    ('Which tower has more cubes?', 'the 2nd tower (7 cubes)'): ['Count the cubes in the 1st tower.', 'Count the cubes in the 2nd tower: 7.', '7 is more. So circle the 2nd tower.'],
    ('Which tower has more cubes?', 'the 2nd tower (8 cubes)'): ['Count the cubes in the 1st tower.', 'Count the cubes in the 2nd tower: 8.', '8 is more. So circle the 2nd tower.'],
    ('2,006 times 21 equals 42,126. Find 2,006 times 22.', '44,132'): ['22 groups is 1 more group than 21 groups.', 'Add 1 more group of 2,006.', 'So 42,126 + 2,006 = 44,132.'],
}


def key(say, ans): return ' '.join(re.findall(r'[\w¼¾.,]+', html.unescape(say).replace('Say:', ''))), plain(ans)


HAND = {key(*k): v for k, v in HAND.items()}


def said(item): return key(str(item.get('read_aloud') or ''), item.get('answer'))


def match(slug, item, C, W):
    ans, best = norm(item.get('answer')), []
    for q, words in C.items():
        w = W.get(q)
        if not w or not w.get('steps'): continue
        wa = norm(w.get('answer', '')); end = norm(w['steps'][-1])
        hit = ans and (re.search(r'(^| )' + re.escape(ans) + r'( |$)', wa) or re.search(r'(^| )' + re.escape(ans) + r'( |$)', end))
        s, na, nb = score(item, words)
        if not hit:                                  # "40, 50", "the triangle (2nd shape)", "13 ÷ 4 = 3 r 1": every number and word of the answer is there
            short = re.sub(r'\(.*?\)|^\s*[a-d]\)', ' ', plain(item.get('answer'))); T = [x for x in norm(short).split() if x not in SMALL]
            S = set((wa + ' ' + end).split()); hit = bool(T) and all(x in S for x in T) and s >= 0.45
            # the same words and numbers: the same problem, told another way ("the cow (middle)"); a number in the answer must still be there
            hit = hit or (s >= 0.8 and na == nb and all(x in S for x in T if x[0].isdigit()))
        if not hit: continue
        told = nb | {x for x in toks(' '.join(w['steps'])) if x[0].isdigit()}
        if na - told: continue                       # a number of the homework problem that the steps never name
        best.append((s, q))
    best.sort(reverse=True)
    if not best or best[0][0] < 0.25 or (len(best) > 1 and best[0][0] - best[1][0] < 0.08): return None
    return best[0][1]


def items(o):
    if isinstance(o, dict):
        d = o.get('steps_detail')
        if d and any(isinstance(s, dict) and EMPTY.match(str(s.get('text'))) for s in d): yield o
        for v in o.values(): yield from items(v)
    elif isinstance(o, list):
        for v in o: yield from items(v)


def main(check=False, show=False):
    n = left = 0
    for d in sorted(glob.glob(os.path.join(ROOT, 'papers', '*'))):
        slug = os.path.basename(d); cache = {}
        for f in sorted(glob.glob(d + '/homework-*.json') + glob.glob(d + '/warmup-*.json')):
            raw = open(f, encoding='utf-8').read(); D = json.loads(raw); hit = 0
            for it in items(D):
                src = re.sub(r'^lessons/|/$', '', (it.get('source_lesson') or {}).get('url', '')) or slug
                if src not in cache:
                    p = os.path.join(ROOT, 'steps-write', src + '.json')
                    cache[src] = (checks(src), json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {})
                q = match(src, it, *cache[src]) if (it.get('source_lesson') or {}).get('problem') == "Today's prerequisite" else None
                st = cache[src][1][q]['steps'] if q else HAND.get(said(it)) or sums(it)
                if not st:
                    left += 1
                    if show: print('left', slug, os.path.basename(f), it.get('n'), it.get('read_aloud'), '|', it.get('answer'))
                    continue
                hit += 1
                if show: print('ok', slug, it.get('n'), q, it.get('read_aloud'), '|', it.get('answer'), '=>', ' / '.join(st))
                it['steps_detail'] = [{'text': s, 'change': ''} for s in st]; it['steps'] = list(st)
            n += hit
            if hit and not check:
                ind = re.match(r'\{\n( +)', raw)
                open(f, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=len(ind[1]) if ind else None, separators=None if ind or '": ' in raw[:200] else (',', ':')) + ('\n' if raw.endswith('\n') else ''))
    print(f'homework_steps: {n} items {"to change" if check else "changed"}, {left} left as they are')
    return n


if __name__ == '__main__':
    n = main('--check' in sys.argv, '--list' in sys.argv)
    sys.exit(1 if '--check' in sys.argv and n else 0)
