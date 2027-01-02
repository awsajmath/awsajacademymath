#!/usr/bin/env python3
"""Is the number in each box of a paper key right? (30 Dec 2026: 200 boxes on the first filled keys held a wrong number that no check saw.)

    python3 lessons/_kit/key_boxes.py             all lesson, Extra Practice and assessment keys; exit 1 when a box is wrong
    python3 lessons/_kit/key_boxes.py --json      the same as a list, for before_publish.py

It reads the page with the numbers written in the boxes, and stops at
  answer    a number in a box that is not in the red answer line, for example (3, 2) where the answer says (-3, 2)
  false     a sum with the boxes filled in that is not true, for example 7 + 5 = [13]
  repeat    a box that only says again the number printed before it, for example "36 is [36]" where the letter C belongs
  missing   a "Find all" question with one box, and one number in it where the answer line has a list
  words     a box that holds a piece of the answer line, for example "small · False" or "36/100 ="
  sign      a number in a box that stands where a sign belongs, for example 23 [14] 14 = 37
  digit     a whole number in a box for 1 or 2 of its digits, for example 3,[3,525]25 or 46 + 2[27]
  letter    A = [0] where the answer line says A = 2,800,000
  place     tens and ones that do not make the number after them, for example 1 ten and [6] ones make 26
  factor    a pair that does not make the number, for example 4 × [12] for the factors of 24
Looked at by eye and right: OK in this file."""
import html as H, json, os, re, sys
from fractions import Fraction

B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
ROOT = os.path.dirname(os.path.dirname(B))
import fix_test_keys as FT

OK = {      # 'page#question': why the box is right all the same
    'g3-round-to-the-nearest-100/extra#youdo-8': '850 is between 800 and 900',
    'g5-form-expressions/sheet#youdo-1': '1 cube and 3 ones: x + 3',
    'g5-introduction-to-the-ratio-symbol/sheet#warm-1': 'the answer is one sign, 4/5',
    'g5-primes-to-100/sheet#exit-0': '31 has 2 factors: 1 and 31',
    'g2-tell-the-time-to-the-minute/sheet#youdo-9': 'any two that add to 60: 59 and 1 too',
    'g3-divide-a-1-digit-number-by-10/sheet#ido-2': 'the 0 of 0.3 in the chart, the answer line says 3 tenths',
    'g3-represent-numbers-to-1000/sheet#youdo-10': 'one more of the 10 numbers: 103',
    'g4-common-multiples/extra#youdo-1': 'the answer line says "3 to 30", the boxes hold each number',
    'g5-primes-to-100/sheet#ido-2': '53 has 2 factors: the answer line names them',
    'k-subtraction-finding-the-difference/extra#youdo-2': 'the difference between 6 and 3 is 3',
    'k-understand-20/sheet#ido-1': '20 is 20 ones', 'k-understand-20/sheet#wedo-0': '20 is 20 ones',
    **{f'tests/g3-addition-and-subtraction/{k}-pre-key#youdo-3': 'both pictures show 31, the answer line tells what to notice' for k in ('essential', 'priority', 'standard')},
    **{f'tests/{k}-key#{q}': 'l = 3 × 7 = 21, the answer line tells what to shade' for k, q in (('quiz-g4-essential/w34', 'youdo-1'), ('quiz-g4-priority/w34', 'youdo-2'), ('quiz-g4-standard/w34', 'youdo-1'), ('quiz-path-multiplication-division-operations-g4/w04', 'youdo-2'))},
    'tests/quiz-path-counting-place-value-g2/w02-key#youdo-3': '300 + 50 + 9, the answer line has it in words',
}
NUM = r'[−-]?\d[\d,]*(?:\.\d+)?|[−-]?\.\d+'
WORDS = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}
WORDS.update({w + e: i for i, w in ((2, 'half'), (2, 'halve'), (3, 'third'), (4, 'quarter'), (4, 'fourth'), (5, 'fifth'), (6, 'sixth'), (7, 'seventh'), (8, 'eighth'), (9, 'ninth'), (10, 'tenth'), (12, 'twelfth'), (100, 'hundredth')) for e in ('', 's')})


def val(t): return Fraction(t.replace(',', '').replace('−', '-'))


def nums(t):
    t = re.sub(r'(?<=\d)[ \u00a0](?=\d{3}\b(?!\s*/))', ' ', t)
    out = {val(x) for x in re.findall(NUM, t)} | {abs(val(x)) for x in re.findall(NUM, t) if re.search(r'\d\s*' + re.escape(x), t)}
    return out | {Fraction(WORDS[w]) for w in re.findall(r'[a-z]+', t.lower()) if w in WORDS}


def text(c):
    """the words of one question, with each box as [what stands in it]"""
    c = FT.SVG.sub(' ', re.sub(r'<style.*?</style>', ' ', c, flags=re.S))
    c = re.sub(r'<span class="sfrac[^"]*"[^>]*><span class="fn"[^>]*>(.*?)</span>\s*<span class="fd"[^>]*>(.*?)</span></span>', r' \1/\2 ', c)
    c = re.sub(r'<span class="u\b[^>]*>', '\n', c)
    c = re.sub(r'<(?:p|div|li|td|th|tr|h\d|br)\b[^>]*>', '\n', c)
    return H.unescape(re.sub(r'<[^>]+>', '', c)).replace('\u00a0', ' ')


def filled(c, b):
    """[(value or None)] for each box, and the question with the values written in"""
    bs = FT.boxes(c); vs = []
    for i, (a, z) in enumerate(bs):
        s = c[a:z]; v = b.get(i)
        if v is None:
            m = re.search(r'<span class="kan"[^>]*>(.*?)</span>', s); d = re.findall(r'class="kd"[^>]*>([^<]*)<', s); a1 = re.match(r'<span [^>]*?data-an="([^"]*)"', s)
            v = m[1] if m else a1[1] if a1 and a1[1] else ''.join(d) or None
        vs.append(H.unescape(str(v)) if v is not None else None)
    for (a, z), v in reversed(list(zip(bs, vs))): c = c[:a] + '⟦' + (v or '') + '⟧' + c[z:]
    return vs, c


def true(line):
    """sums in one line that hold a box: [(text, right?)]"""
    out = []; N = r'(?:⟦\s*[\d,.]+\s*⟧|[\d,]+(?:\.\d+)?)'
    for m in re.finditer(rf'(?<![\d/.,⟧=+×÷−-])(?<![=+×÷−-] )({N}(?:\s*[+×÷−]\s*{N})+)\s*=\s*({N}(?:\s*[+×÷−]\s*{N})*)(?![\d,]*\d|\s*[/%°+×÷−^²³]|\s*(?:r|R|remainder|tens?|ones?|hundreds?|tenths?|hundredths?|h|t|cm|m|mm|kg|g|mL|L|km|fifths|⟦|\d)\b|\s*⟦|\s*:|\d)', line):
        if '⟦' not in m[0]: continue
        e = [re.sub(r'[⟦⟧,\s]', '', x).replace('×', '*').replace('÷', '/').replace('−', '-') for x in m.groups()]
        try: v = [eval(re.sub(r'\d+(?:\.\d+)?', lambda n: f'Fraction("{n[0]}")', x), {'Fraction': Fraction}) for x in e]
        except (SyntaxError, ZeroDivisionError): continue
        out.append((m[0], v[0] == v[1]))
    return out


UNIT = {w: Fraction(10) ** e for e, w in ((0, 'one'), (1, 'ten'), (2, 'hundred'), (3, 'thousand'), (-1, 'tenth'), (-2, 'hundredth'), (-3, 'thousandth'))}
PV = r'(?:' + '|'.join(sorted(UNIT, key=len, reverse=True)) + r')s?\b'


def places(c2, ans):
    """boxes whose number stands in the answer line, but not in this place (small check, 30 Dec 2026)"""
    t = re.sub(r'\s+', ' ', text(c2)); out = []; show = lambda m: m[0].strip().replace('⟦', '[').replace('⟧', ']')
    for m in re.finditer(r'(?<![\d/.,] )(?<![\d/.,])\d[\d,.]* ⟦\s*\d[\d,]*\s*⟧ \d[\d,.]* ?=', t): out.append(('sign', show(m)))
    A = {re.sub(r'\D', '', x) for x in re.findall(NUM, ans)}
    for m in re.finditer(r'(\d[\d,]*)?⟦(\d[\d,]*)⟧(\d[\d,]*)?(?![\d/])', t):
        if (m[1] or m[3]) and len(re.sub(r'\D', '', m[2])) > 1 and re.sub(r'\D', '', m[2]) in A and re.sub(r'\D', '', ''.join(x or '' for x in m.groups())) not in A: out.append(('digit', show(m)))
    for m in re.finditer(r'\b([A-Z]) = ⟦\s*(\d[\d,.]*)\s*⟧(?! ?[/\d⟦])', t):
        k = re.findall(rf'\b{m[1]} = (\d[\d,]*(?:\.\d+)?)(?! ?/)', ans)
        if k and val(m[2]) not in [val(x) for x in k]: out.append(('letter', show(m)))
    for m in re.finditer(rf'((?:⟦?\s*\d+\s*⟧? ?{PV}[ ,+]*(?:and )?){{1,4}})(?:=|is|make|makes) ⟦?\s*(\d[\d,]*(?:\.\d+)?)(?![\d,.]*\d)', t):
        if '⟦' not in m[0] or re.search(rf'(?:[\d/+×−÷⟦]|\d[.,]|{PV}|\band)[ ,]*$', t[:m.start()]) or re.match(rf'\s*⟧? ?(?:{PV}|/|%|[+×−÷]|groups|⟦|\d)', t[m.end():]): continue
        if sum(int(n) * UNIT[re.sub('s$', '', u)] for n, u in re.findall(rf'(\d+)\s*⟧? ?({PV})', m[1])) != val(m[2]): out.append(('place', show(m)))
    return out


def look(c, ans, b, drawn):
    vs, c2 = filled(c, b); t = text(c2); bad = []; full = nums(ans); all_ = [v for v in vs if v] + drawn
    if not all_: return bad
    for v in all_:
        if not ans or not re.fullmatch(NUM, v.strip()) or val(v) in full or val(v) in derived(ans, t, v): continue
        if re.fullmatch(r'\d', v) and v in ''.join(x for x in re.findall(NUM, ans) if len(re.sub(r'\D', '', x)) > 1): continue      # one digit of a longer number, in a column
        bad.append(('answer', v))
    bad += [('words', v) for v in all_ if ' · ' in v or re.search(r'^\s*%|.=\s*$', v)]
    bad += places(c2, ans)
    m = re.search(r'\bfactors of (\d+)\b', t)
    if m: bad += [('factor', f'{x} × {y}') for x, y in re.findall(r'(?<![\d×] )(?<!\d)(\d+) × ⟦\s*(\d+)\s*⟧(?!\s*[=×⟦\d])', t) if int(x) * int(y) != int(m[1])]
    for line in t.split('\n'):
        for s, ok in true(line):
            if not ok: bad.append(('false', re.sub(r'[⟦⟧]', '', s)))
        for m in re.finditer(r'(?<![\d.,/+×÷−=] )(?<![\d.,/:])(?<!Double )(\d[\d,.]*) is ⟦\s*(\d[\d,.]*)\s*⟧(?!\s*(?:/|⟦|[+×÷−]))', line):
            if m[1] == m[2]: bad.append(('repeat', m[0].replace('⟦', '[').replace('⟧', ']')))
    if len(all_) == 1 and re.search(r'\bfind all\b|\blist all\b', t, re.I) and re.fullmatch(NUM, all_[0].strip()):
        m = re.match(rf'(?:{NUM})(?:(?:, (?:and )?| and | or | · )(?:{NUM}))+', ans)
        if m: bad.append(('missing', f'{all_[0]} of {m[0]}'))
    return bad


def derived(ans, t, v):
    """numbers that are right without standing in the answer line: in a true sum on the page"""
    return {val(v)} if any(ok and v in re.findall(r'⟦\s*([^⟧]*?)\s*⟧', s) for line in t.split('\n') for s, ok in true(line)) else set()


def cells(h):
    for a, z in FT.cells(h):
        m = re.match(r'<div data-q="([^"]*)"', h[a:])
        if m: yield m[1], h[a:z]


def main():
    out = []; F = json.load(open(os.path.join(B, 'key_fills.json'), encoding='utf-8')); n = 0
    for d in sorted(os.listdir(os.path.join(ROOT, 'lessons'))):
        for x in ('sheet', 'extra'):
            p = os.path.join(ROOT, 'lessons', d, x + '.html')
            if not os.path.exists(p): continue
            h = open(p, encoding='utf-8').read(); k = re.search(r'<script type="application/json" id="aw-key">(.*?)</script>', h, re.S); page = d + '/' + x
            if not k: continue
            A = json.loads(k[1])['q']; P = F.get(page, {})
            for q, c in cells(h):
                f = P.get(q, {}); ans = f.get('a') or (A.get(q) if isinstance(A.get(q), str) else '') or ''; n += 1
                out += [(page, q, k2, v, ans) for k2, v in look(c, ans, {x[0]: x[1] for x in f.get('b', [])}, [str(x[1]) for x in f.get('c', [])])]
    T = os.path.join(ROOT, 'lessons', 'tests')
    for d, _, L in sorted(os.walk(T)):
        for x in sorted(L):
            if not x.endswith('-key.html'): continue
            p = os.path.join(d, x); page = os.path.relpath(p, os.path.join(ROOT, 'lessons'))[:-5]
            for q, c in cells(open(p, encoding='utf-8').read()):
                k = re.search(r'<div class="knote[^"]*">(.*?)</div>', c, re.S); ans = re.sub(r'^\s*Answer:\s*', '', text(k[1])) if k else ''
                c = c.replace(k[0], '') if k else c; n += 1
                out += [(page, q, a, v, ans) for a, v in look(c, ans, {}, [H.unescape(v) for v in re.findall(r'<text[^>]*data-kf="1"[^>]*>([^<]*)</text>', c)])]
    out = [x for x in out if f'{x[0]}#{x[1]}' not in OK]
    return n, out


if __name__ == '__main__':
    n, out = main()
    if '--json' in sys.argv: print(json.dumps(out, ensure_ascii=False))
    else:
        for x in out: print('  '.join(map(str, x))[:260])
        print(f'key boxes: {n} questions, {len(out)} to look at')
    sys.exit(bool(out))
