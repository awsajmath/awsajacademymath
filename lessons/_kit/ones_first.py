#!/usr/bin/env python3
"""Adding and subtracting start with the smallest place (Ana, 28 Dec 2026): the ones, then the tens; the dirhams, then the riyals.
This check reads every worked explanation (Steps, students say, Guides, homework and warm-up steps, test help, exit corrections, and
the hand-written steps of the lesson tools, the Rule and Say it lines) and stops when one adds or takes away a bigger place before a smaller one.

  python3 lessons/_kit/ones_first.py              what is the wrong way round (exit code 1 when there is something)
  python3 lessons/_kit/ones_first.py <file> ...   those files only

OTHER_WAY: lessons that teach a different way on purpose. OK: single lines that are right as they are, with the reason."""
import glob, html, itertools, json, os, re, sys

L = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WHERE = ['steps-write/*.json', '_kit/students_say/*.json', 'guide3/*.json', 'papers/*/*.json', 'tests/help/*.json', '_kit/assess_help/*.json', 'exit-corrections/*.json']
OTHER_WAY = re.compile(r'g2-add-and-subtract-within-100-on-a-number-line|g[45]-(?:add|subtract)-(?:two-)?mixed-numbers')      # their goal or rule teaches the bigger part first (Ana, 28 Dec: keep these, change every other lesson)
OK = re.compile(r'''g1-partition-numbers-to-100\.json[ ]/youdo-3/pic/make       # builds one number, no sum
|own-g4\.json[ ]/(?:912aa8573d8c|c2b78bd0466b)/|g4-place-value\.json[ ]/G4_NBT_1-   # 2 sums, + 1,000 and + 10, in the problem's order
|students_say/(?:g3-multiply-by-10|g3-number-lines-with-mixed-numbers)\.json  # counts money, the notes first
|g2-mixed-review-1/index\.html|g3-subtract-two-4-digit-numbers-no-exchange/index\.html|gaps/g1\.js.*notes[ ]together     # counts a pile of money, the notes first
|exit-corrections/g2\.json[ ]/g2-subtract-money-us-dollars-cents/0/wrong/2/means    # says what the wrong answer did''', re.X)

PLACE = {'thousandths': -3, 'hundredths': -2, 'tenths': -1, 'ones': 0, 'tens': 1, 'hundreds': 2, 'thousands': 3, 'ten thousands': 4, 'hundred thousands': 5, 'millions': 6}
UNITS = [('dirhams', 'riyals'), ('dh', 'riyals'), ('grams', 'kilograms'), ('g', 'kg'), ('milliliters', 'liters'), ('mL', 'L'), ('centimeters', 'meters'), ('cm', 'm'), ('meters', 'kilometers'), ('m', 'km')]
P = '|'.join(sorted(PLACE, key=len, reverse=True))
U = '|'.join(sorted({u for x in UNITS for u in x}, key=len, reverse=True))
DOES = re.compile(r'\b(add|subtract|take away|jump(?: on| back)?)\s+(?:on\s+)?the\s+(' + P + '|' + U + r')\b', re.I)
LABEL = re.compile(r'(?<!\d )\b(Ones|Tens|Hundreds|Thousands|Tenths|Hundredths|Dirhams|Riyals|Grams|Kilograms|Milliliters|Liters|Centimeters|Meters|Kilometers): (?:add )?\d[\d,.]* ([+−]) \d', re.I)
PUSH = re.compile(r'\b(Push|Put|Take) (?:all )?the (notes|coins|rods|cubes|hundreds|tens|ones) (together|away)', re.I)
THINGS = {'notes': 'riyals', 'coins': 'dirhams', 'rods': 'tens', 'cubes': 'ones'}
QR_SUMS = re.compile(r'\b\d [+−] \d = \d and \d{2,3} [+−] \d\d = \d+[. ]*“?QR')      # 5 − 3 = 2 and 100 − 45 = 55. QR 2 and 55 dh
WHOLE = re.compile(r'\b(jump back|jump|subtract|add) (?:the whole number )?([1-9]\d*)\b(?!\.\d)[^/.]{0,25}[/., ]+(?:then |and then )(?:\1 )?(0\.\d+)', re.I)      # Jump 3, then jump 0.5
SUM = re.compile(r'(\d[\d,.]*) ([+−]) (\d[\d,.]*) = \[?(\d[\d,.]*)\]? (' + U + r')\b')


def bigger(a, b):
    """a is a bigger place (or unit) than b."""
    if a in PLACE and b in PLACE: return PLACE[a] > PLACE[b]
    return (b, a) in UNITS


def wrong(lines):
    """The first two parts of one explanation that go the wrong way round, or None. lines: its steps, in order."""
    t = re.sub(r'<[^>]*>|[*]', '', ' / '.join(lines)).replace('\u00a0', ' ')
    if 'Count the notes' in t: return None      # counting money goes from the biggest: the notes, then the coins
    m = QR_SUMS.search(t)
    if m: return m[0]
    m = WHOLE.search(t)
    if m: return m[0]
    for R, op, what in ((DOES, 1, 2), (SUM, 2, 5), (LABEL, 2, 1), (PUSH, 3, 2)):
        M = list(R.finditer(t))
        if R is LABEL and '÷' in t or R is PUSH and 'groups of' in t: continue      # sharing goes from the biggest; so do the parts of a multiplication
        for i, (a, b) in enumerate(zip(M, M[1:])):
            if any(m[what].lower() == b[what].lower() for m in M[:i]): continue      # ones, tens, then the ones of the next sum
            x, y = (v if v in ('L', 'mL') else THINGS.get(v.lower(), v.lower()) for v in (a[what], b[what]))
            if (a[op] or '').lower() == (b[op] or '').lower() and bigger(x, y): return f'{a[0]} … {b[0]}'
    return None


def lists(v, at=''):
    """Every explanation in a file: a list of step texts, or one text."""
    if isinstance(v, str): yield at, [v]
    elif isinstance(v, dict):
        for k, x in v.items(): yield from lists(x, f'{at}/{k}')
    elif isinstance(v, list):
        S = [x if isinstance(x, str) else x.get('text') if isinstance(x, dict) and isinstance(x.get('text'), str) else x[0] if isinstance(x, list) and x and isinstance(x[0], str) else None for x in v]
        if v and all(s is not None for s in S): yield at, S
        for i, x in enumerate(v):
            if not isinstance(x, str): yield from lists(x, f'{at}/{i}')


def tools():
    """The steps written by hand for the tools: in each lesson's page (its table tools) and in player/tk/gaps."""
    for f in sorted(glob.glob(os.path.join(L, '*', 'index.html'))):
        for m in re.finditer(r'&quot;say&quot;: \[(.*?)&quot;\]', open(f, encoding='utf8').read()):
            yield f, 'tools', re.sub(r'\\+u2212', '−', m[1].replace('&quot;', '')).replace('|', '').split('., ')
    for f in sorted(glob.glob(os.path.join(L, 'player', 'tk', 'gaps', '*.js'))):
        for p in open(f, encoding='utf8').read().split('"eq":')[1:]:
            yield f, p[:60], [re.sub(r'[~{}]', '', s) for s in re.findall(r'\["((?:[^"\\]|\\.)*)",\{', p)]


def boxes():
    """The Rule and Say it lines of the key word box, on the slide and on the printed sheet. A blank reads as a number, QR 2 as 2 riyals."""
    for f in sorted(glob.glob(os.path.join(L, '*', 'index.html')) + glob.glob(os.path.join(L, '*', 'sheet.html'))):
        for m in re.finditer(r'<div class="(rule|say|stem)"[^>]*>(.*?)</div>', open(f, encoding='utf8').read(), re.S):
            s = re.sub(r'_+', '1', html.unescape(re.sub(r'<[^>]*>', '', re.sub(r'<span class="(?:sbox|jbox|gapbox|blank)[^>]*></span>', '1', m[2])))).replace('\u00a0', ' ')
            s = re.sub(r'(\d[\d,.]*) (' + U + r')(?= [+−=])', r'\1', re.sub(r'QR (\d+)', r'\1 riyals', s))
            yield f, m[1], [s]


def faults(files=None):
    out, n = [], 0
    if not files:
        for f, at, S in itertools.chain(tools(), boxes()):
            name = os.path.relpath(f, L); n += 1; w = None if OTHER_WAY.search(name) else wrong(S)
            if w and not OK.search(f'{name} {at}'): out.append({'file': name, 'at': at, 'says': w})
    for f in files or sorted(x for w in WHERE for x in glob.glob(os.path.join(L, w))):
        name = os.path.relpath(f, L)
        if OTHER_WAY.search(name): continue
        for at, S in lists(json.load(open(f, encoding='utf8'))):
            if OTHER_WAY.search(at): continue
            n += 1; w = wrong(S)
            if w and not OK.search(f'{name} {at}'): out.append({'file': name, 'at': at, 'says': w})
    return out, n


if __name__ == '__main__':
    F, n = faults([os.path.abspath(x) for x in sys.argv[1:]])
    for x in F: print(f'{x["file"]} {x["at"]}: {x["says"]}')
    print(f'ones first: {n} explanations read, {len(F)} the wrong way round')
    sys.exit(1 if F else 0)
