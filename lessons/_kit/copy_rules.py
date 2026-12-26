"""When do two copies of one problem agree? The rules of check_copies.py (26 Dec, audit #40).

A lesson problem is written in many places: its slide, the student sheet, the printed key, Steps, the Guide note with its Best
tools, and the help of the tests that use it. The slide is the one a class sees, so every other copy is held against the slide.
"""
import collections, difflib, re
import key_slides as KS

SMALL = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
SMALL.update(once=1, twice=2, first=1, second=2, third=3, fourth=4, fifth=5, sixth=6)
TENS = {w: 10 * (i + 2) for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())}
UNIT = 'one two three four five six seven eight nine'.split()
# an answer that is one of many right ones: another copy may show another right one
OPEN = re.compile(r'^\W*(?:any|many|check|example|one way|open|student|own|various|a clear|there (?:is|are) more)\b|\bany (?:one|two|\d|other|number|order|way|pair)|\bfor example\b|\be\.g\b|more than one|answers? (?:will |can |may )?var|your own|\baccept\b', re.I)
STOP = set('the and are our what that this with each how many much for all not you both any then than from its has have there here into'.split())


def numbers(s):
    """the numbers of a text as a set: 1,250 is 1250, "twenty-three" 23, ½ gives 1 and 2."""
    s = re.sub(r'\b(%s)(?:[- ](%s))?\b' % ('|'.join(TENS), '|'.join(UNIT)), lambda m: str(TENS[m[1].lower()] + (SMALL[m[2].lower()] if m[2] else 0)), s, flags=re.I)
    s = re.sub(r'\b(%s)\b' % '|'.join(SMALL), lambda m: str(SMALL[m[0].lower()]), s, flags=re.I)
    s = re.sub(r'(?<![\d.])(\d{1,3})(?:[\u2009\u202f]\d{3})+(?!\d)', lambda m: re.sub(r'\s', '', m[0]), s)
    return {x.lstrip('0') or '0' for x in KS.numbers(s)}


def stems(s):
    return {w[:4] for w in re.findall(r'[^\W\d_]{3,}', s.lower()) if w not in STOP}


def letters(s):
    return set(re.findall(r'\b[A-H]\b', re.sub(r'\bA (?!and\b|or\b|is\b|has\b)(?=[a-z])', 'a ', s))) | {x.upper() for x in re.findall(r'\b([a-h])\)', s)}


def verdict(s):
    m = re.match(r'\W*(yes|no|true|false|agree|disagree|always|sometimes|never)\b', s, re.I)
    return m and m[1].lower()


def reaches(answer, asked, copy, last):
    """"" when a copy (all its words; last: its own answer line) ends on the slide's answer, else what is missing."""
    if not answer or OPEN.search(answer): return ''
    main = re.sub(r'“[^”]*”|\([^()]*[a-z=][^()]*\)', ' ', answer)
    main = main if re.search(r'\w|[<>=]', main) else answer
    m = re.match(r'[a-h]\) (.+)', main)
    if m and KS.words(m[1]) in KS.words(copy): return ''                                             # "a) Saad": the copy says Saad
    v, w = verdict(main), verdict(last)
    if v:
        if w and v != w: return f'the slide says {v}, this copy says {w}'
        return '' if re.search(rf'\b{v}', copy, re.I) else f'never says {v}'
    n, has = numbers(main), numbers(copy)
    if n:
        miss = n - has
        if not miss: return ''
        # a key that also shows the working: enough when its first or its last sum is reached and the copy works with the slide's numbers
        bits = [b for b in re.split(r'[·;:]|(?<!\d)\. |\.(?=\s|$)|→|, (?=\d+ [×÷+−-])', main) if numbers(b)]
        own = numbers(asked)
        if bits and own and own <= has and (numbers(bits[-1]) <= has or numbers(bits[0]) <= has): return ''
        r = re.findall(r'=\s*([\d,./ ½⅓⅔¼¾]*\d[\d,./]*)', main)
        if r and own and len(own & has) >= len(own) * .5 and numbers(r[-1]) <= has: return ''
        return 'never says ' + ', '.join(sorted(miss, key=lambda x: (len(x), x))[:5])
    s = set(re.findall('[<>]', main)) or (set('=') if main.strip() == '=' else set())
    if s: return '' if s <= set(copy) else 'never says ' + ' '.join(sorted(s - set(copy)))
    L = letters(main)
    if L: return '' if L <= letters(copy) else 'never says ' + ', '.join(sorted(L - letters(copy)))
    w = stems(main)
    return '' if not w or w & stems(copy) or KS.words(main) in KS.words(copy) else 'never says ' + main.strip()[:40]


def alike(a, b):
    """0 to 1: how much two texts are the same problem (words and numbers)."""
    x, y = KS.words(a), KS.words(b)
    if x == y: return 1.0
    if numbers(a) != numbers(b): return 0.0
    k = min(len(x), len(y))
    if k >= 12 and (x in y or y in x): return .95
    return difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()


def same_problem(a, drawn_a, b, drawn_b):
    """do two cards ask one problem? A paper may put a number in the picture, or in a sentence of its own, that the slide has in words."""
    if alike(a, b) >= .8 or not KS.words(a) or not KS.words(b): return True
    x, y = numbers(a), numbers(b)
    X, Y = x | numbers(drawn_a), y | numbers(drawn_b)
    if y and len(y & X) >= len(y) * .6 or x and len(x & Y) == len(x) > 1: return True              # its numbers are in the picture
    if x and y and not x & y or x - numbers(b + ' ' + drawn_b) and y - numbers(a + ' ' + drawn_a): return False
    if x and x & y: return len(x - y) <= 1 or len(y - x) <= 1
    return bool((stems(a) - PLAIN) & (stems(b) - PLAIN)) or not (stems(a) - PLAIN and stems(b) - PLAIN) or bool(letters(a) and letters(a) == letters(b))


def about(asked, copy):
    """does a copy talk about what the slide asks: it shares a number, or a word of the question that says what it is about."""
    n = {x for x in numbers(asked) if x not in ('0', '1', '2')}
    if n & numbers(copy): return True
    return len((stems(asked) - PLAIN) & stems(copy)) >= (1 if not n else 2)


PLAIN = stems('circle find write complete answer number numbers which many one two draw say says true false correct problem work out use show make count box boxes picture color each')


def shapes(h):
    """how many circles, lines, ... a problem's pictures are drawn with."""
    return collections.Counter(re.findall(r'<(rect|circle|path|polygon|line|image|ellipse|polyline)\b', ' '.join(re.findall(r'<svg.*?</svg>', h, re.S))))


def same_picture(shapes_a, drawn_a, shapes_b, drawn_b, words_b):
    """a test's picture and the picture of its Show me: the same numbers in it, and drawn with about the same shapes."""
    if not (shapes_a or drawn_a) or not (shapes_b or drawn_b): return True                       # one of them has no picture
    if numbers(drawn_a) - numbers(drawn_b) - numbers(words_b): return False
    a, b = collections.Counter(shapes_a), collections.Counter(shapes_b)
    return not a or not b or sum((a & b).values()) >= .5 * sum((a | b).values())
