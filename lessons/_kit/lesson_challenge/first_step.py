"""The first Concrete direction of a challenge problem (Audit 3, C4): what to put out for the answer that "If stuck" gives.
It was "Use the counters to make 1 answer." on all of them. first_step("counters", "9 + 5 = 14") is "Put out 9 counters.
Put out 5 more.". Only for number sentences that read right as an action with that material; for the others: None (the old line stays).
build.py uses it. `python3 lessons/_kit/lesson_challenge/first_step.py [--write]` puts it in the lessons."""
import glob, html, os, re, sys
from fractions import Fraction as F

W = r'\d{1,3}(?:,\d{3})+|\d+'
num = lambda s: int(s.replace(',', ''))
SMALL = {'counters': ('Put out {} counters.', 20), 'linking cubes': ('Put out {} cubes.', 20), 'small toys': ('Put out {} toys.', 10)}
BIG = {'base 10 blocks': 999, 'place value counters': 9999999}
one1 = lambda t: re.sub(r'\b1 (counter|cube|toy)s\b', r'1 \1', t)


def first_step(noun, one, slug=''):
    """the answer as it is, or its first number sentence ("9 + 5 = 14, so 14 − 9 = 5")"""
    s = _step(noun, one, slug); one = html.unescape(one)
    m = None if s else re.match(rf'((?:{W})(?: [+−×÷] (?:{W}))+ = (?:{W}))(?:, so | · |; | and | \\| )(?=[\d(]|the |so )', one)
    return s or (m and _step(noun, m[1], slug)) or None


def _step(noun, one, slug=''):
    noun = re.sub(r'^the ', '', noun.strip()); one = html.unescape(one).replace('\u2212', '−').replace('\u00a0', ' ').strip().rstrip('.')
    small, big = SMALL.get(noun), BIG.get(noun)
    m = re.fullmatch(rf'({W})((?: [+] (?:{W}))+) = ({W})', one)
    if m and (small or big):
        a = [num(x) for x in re.findall(W, m[1] + m[2])]; t = num(m[3])
        if sum(a) != t or 0 in a: return None
        if small and t <= small[1] and len(a) <= 4:
            return one1(small[0].format(a[0]) + ''.join(f' Put out {x} more.' for x in a[1:]))
        if big and 10 < t <= big and len(a) <= 3:
            names = [f'{x:,}' for x in a]
            return f'Build {", ".join(names[:-1])} and {names[-1]} with the {noun}. Put them together.'
        return None
    m = re.fullmatch(rf'({W}) − ({W}) = ({W})', one)
    if m and (small or big):
        a, b, c = map(num, m.groups())
        if a - b != c or not b or (small and a > small[1]) or (big and (a > big or a <= 10)): return None
        return one1(small[0].format(a) + f' Take away {b}.') if small else f'Build {a:,} with the {noun}. Take away {b:,}.'
    one = re.sub(rf'^(?:Double|double) ({W}) is ({W})$', r'2 × \1 = \2', one)
    m = re.fullmatch(rf'({W}) (?:equal )?groups of ({W})', one)
    if m: one = f'{num(m[1])} × {num(m[2])} = {num(m[1]) * num(m[2])}'
    m = re.fullmatch(rf'({W}) = ({W}(?: [+] (?:{W}))+)', one)      # 456 = 400 + 50 + 6
    if m and big:
        v = [num(x) for x in re.findall(W, m[2])]
        if not 10 < num(m[1]) <= big or sum(v) != num(m[1]) or 0 in v: return None
        return f'Build {num(m[1]):,} with the {noun}. Split it into {", ".join(f"{x:,}" for x in v[:-1])} and {v[-1]:,}.'
    m = re.fullmatch(rf'({W}) tens? (?:and )?({W}) ones? = ({W})', one)
    if m and noun == 'base 10 blocks' and num(m[1]) * 10 + num(m[2]) == num(m[3]): return f'Put out {m[1]} {"ten" if m[1] == "1" else "tens"} and {m[2]} {"one" if m[2] == "1" else "ones"}.'
    m = re.fullmatch(rf'1/(\d) of ({W}) = ({W})', one)
    if m and noun in ('counters', 'linking cubes') and num(m[3]) * int(m[1]) == num(m[2]) <= 40: return f'Put out {num(m[2])} {"counters" if noun == "counters" else "cubes"}. Share them into {m[1]} equal groups.'
    m = re.fullmatch(rf'({W}) × ({W}) = ({W})', one)
    if m:
        a, b, c = map(num, m.groups())
        if a * b != c or min(a, b) < 1: return None
        if noun in ('counters', 'linking cubes') and c <= 40 and a <= 10 and a > 1:
            if 'array' in slug and noun == 'counters': return one1(f'Make {a} rows of {b} counters.')
            return one1(f'Make {a} equal groups of {b} {"counters" if noun == "counters" else "cubes"}.')
        if noun == 'square tiles' and c <= 40 and a > 1: return f'Make {a} rows of {b} tiles.'
        if big and 1 < a <= 6 and 10 <= b and c <= big: return f'Build {b:,} with the {noun}. Do it {a} times.'
        return None
    m = re.fullmatch(rf'({W}) ÷ ({W}) = ({W})', one)
    if m:
        a, b, c = map(num, m.groups())
        if b * c != a or b < 2: return None
        if noun in ('counters', 'linking cubes') and a <= 40 and 'grouping' in slug: return f'Put out {a} {"counters" if noun == "counters" else "cubes"}. Put them in groups of {b}.'
        if noun in ('counters', 'linking cubes') and a <= 40: return f'Put out {a} {"counters" if noun == "counters" else "cubes"}. Share them into {b} equal groups.'
        if big and b <= 9 and 10 < a <= big: return f'Build {a:,} with the {noun}. Share it into {b} equal groups.'
        return None
    m = re.fullmatch(rf'({W}) ([<>=]) ({W})(?: ([<>]) ({W}))?', one)
    if m and big:
        v = [num(x) for x in (m[1], m[3], m[5]) if x]
        if max(v) <= big and min(v) > 9: return f'Build {", ".join(f"{x:,}" for x in v[:-1])} and {v[-1]:,} with the {noun}. Compare them.'
        return None
    if re.fullmatch(W, one):
        a = num(one)
        if small and 1 <= a <= small[1]: return one1(small[0].format(a))
        if big and 10 < a <= big: return f'Build {a:,} with the {noun}.'
        return None
    q = r'(\d{1,2})/(2|3|4|5|6|8|10|12)'      # the strips there are
    m = re.fullmatch(rf'{q} ([+−]) {q} = (\S+(?: \d+/\d+)?)', one)
    if m and noun == 'fraction strips':
        a, b = F(int(m[1]), int(m[2])), F(int(m[4]), int(m[5])); r = sum(F(x) for x in m[6].split()) if re.fullmatch(r'[\d/ ]+', m[6]) else None
        if r != (a + b if m[3] == '+' else a - b) or a > 1 or b > 1: return None
        return f'Show {m[1]}/{m[2]} with the fraction strips. ' + (f'Put {m[4]}/{m[5]} next to it.' if m[3] == '+' else f'Take away {m[4]}/{m[5]}.')
    m = re.fullmatch(rf'{q}(?: ([<>=]) {q})?', one)
    if m and noun == 'fraction strips' and int(m[1]) <= int(m[2]):
        if not m[3]: return f'Show {m[1]}/{m[2]} with the fraction strips.'
        if int(m[4]) <= int(m[5]): return f'Show {m[1]}/{m[2]} and {m[4]}/{m[5]} with the fraction strips. Put one under the other.'
    return None


PAT = re.compile(r'Start with this one: ((?:(?!Ask, what could you change\?).)*?)\. Ask, what could you change\?((?:(?!Start with this one: ).)*?)<li>Use ([^<]*?) to make 1 answer\.')


def main():
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); n = f = 0; seen = {}
    for p in sorted(glob.glob(root + '/lessons/*/index.html')):
        t0 = open(p, encoding='utf-8', newline='').read()
        def go(m):
            s = first_step(m[3], re.sub(r'\\"', '"', m[1]), p.split('/')[-2]); seen[(p.split('/')[-2], m[1], m[3])] = s
            return m[0] if not s else m[0][:-len(f'<li>Use {m[3]} to make 1 answer.')] + '<li>' + html.escape(s, quote=False)
        t = PAT.sub(go, t0)
        if t != t0:
            f += 1
            if '--write' in sys.argv: open(p, 'w', encoding='utf-8', newline='').write(t)
    print(sum(1 for v in seen.values() if v), 'of', len(seen), 'problems get their own first step;', f, 'lessons', 'written' if '--write' in sys.argv else 'would change')
    return seen


if __name__ == '__main__':
    main()
