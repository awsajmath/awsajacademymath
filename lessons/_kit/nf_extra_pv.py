"""Number Fluency Phase 3 wave 3: place value and counting (Tim 18 Dec: "Everything").

Six kinds, placed at the US Common Core grades:
  Odd or even            G2 (2.OA.C.3)                       answer the word "odd" or "even"
  Number words           K to G4 (K.CC.A.3, 1.NBT.A.1, 2.NBT.A.3, 4.NBT.A.2)   "forty-seven = □" -> 47
  Value of a digit       G1 (1.NBT.B.2), G2 (2.NBT.A.1), G4 (4.NBT.A.1), G5 decimals (5.NBT.A.1, 5.NBT.A.3a)
  Put in order           G1 to G5 (1.NBT.B.3, 2.NBT.A.4, 4.NBT.A.2, 5.NBT.A.3b): one answer, the smallest or the greatest
  Bonds to 100 / 1,000   G2 (2.OA.B.2 / 2.NBT.B.5), G3 and G4 (3.NBT.A.2, 4.NBT.B.4; multiples of 10, then of 5)
  Factor pairs           G4 (4.OA.B.4)
Skills are not on a ladder ('levels': []). Every answer is worked out here; lessons/_kit/check_number_fluency_extra.py
checks each one again in its own way (it reads the number words back, finds the digit's place, and so on).
US number words: hyphens (forty-seven), no "and" (one thousand two hundred five).
"""
import random
from decimal import Decimal

ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
        'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen']
TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']


def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
    if n < 1000: return ONES[n // 100] + ' hundred' + (' ' + words(n % 100) if n % 100 else '')
    if n < 1000000: return words(n // 1000) + ' thousand' + (' ' + words(n % 1000) if n % 1000 else '')
    return 'one million' if n == 1000000 else None


def c(n):   # 3,405 (no comma below 1,000, as the ladders do)
    return '{:,}'.format(n)


def dstr(d):   # a Decimal with no trailing zeros: 0.4, 0.405, 3
    s = format(d.normalize(), 'f')
    return s


def skill(sid, name, strand, facts):
    assert 30 <= len(facts) <= 60, (sid, len(facts))
    assert len(set(f['t'] for f in facts)) == len(facts), sid
    return {'id': sid, 'name': name, 'strand': strand, 'levels': [], 'facts': facts, 'x': 1}


def pick(rng, pool, n):
    pool = list(pool)
    return pool if len(pool) <= n else rng.sample(pool, n)


# ------------------------------------------------------------------ the six kinds
def odd_even(sid, nums):
    return [{'s': sid, 't': 'Is %s odd or even? □' % c(n), 'a': 'odd' if n % 2 else 'even'} for n in nums]


def word_facts(sid, nums):
    return [{'s': sid, 't': '%s = □' % words(n), 'a': c(n)} for n in nums]


def digit_facts(sid, rng, n, lo, hi, want):
    """Whole numbers lo..hi with no repeated digit; ask about one nonzero digit. want(place) says which places to use."""
    out, seen, tries = [], set(), 0
    while len(out) < n and tries < 50000:
        tries += 1
        v = rng.randint(lo, hi)
        s = str(v)
        if len(set(s)) != len(s): continue
        k = rng.randrange(len(s))
        place = len(s) - 1 - k   # 0 ones, 1 tens, ...
        if s[k] == '0' or not want(place, len(s)) or (v, k) in seen or v in [x[0] for x in seen]: continue
        seen.add((v, k))
        out.append({'s': sid, 't': 'The %s in %s is worth □' % (s[k], c(v)), 'a': c(int(s[k]) * 10 ** place)})
    return out


def decimal_digit_facts(sid, rng, n):
    """Numbers like 4.375, 52.08, 0.619: no repeated digit; ask about a nonzero digit, mostly after the point."""
    out, seen, tries = [], set(), 0
    while len(out) < n and tries < 50000:
        tries += 1
        whole = rng.choice([0, rng.randint(1, 9), rng.randint(10, 99)])
        places = rng.choice([2, 3, 3])
        frac = rng.randint(1, 10 ** places - 1)
        if frac % 10 == 0: continue   # no trailing zero
        s = '%d.%0*d' % (whole, places, frac)
        digs = s.replace('.', '').lstrip('0') or '0'
        if len(set(digs)) != len(digs): continue
        point = s.index('.')
        ks = [i for i, ch in enumerate(s) if ch not in '.0' and (i > point or rng.random() < 0.25)]
        if not ks: continue
        k = rng.choice(ks)
        if s in seen: continue
        seen.add(s)
        p = point - k - 1 if k < point else point - k   # power of ten
        out.append({'s': sid, 't': 'The %s in %s is worth □' % (s[k], s), 'a': dstr(Decimal(s[k]) * Decimal(10) ** p)})
    return out


def order_facts(sid, rng, n, make, fmt, sep=', '):
    """make() -> a list of different numbers. Half ask for the smallest, half for the greatest."""
    out, seen, tries = [], set(), 0
    while len(out) < n and tries < 50000:
        tries += 1
        v = make()
        if len(set(v)) != len(v) or tuple(sorted(v)) in seen: continue
        seen.add(tuple(sorted(v)))
        big = len(out) % 2 == 1
        ans = max(v) if big else min(v)
        out.append({'s': sid, 't': '%s: %s □' % ('Greatest' if big else 'Smallest', sep.join(fmt(x) for x in v)), 'a': fmt(ans)})
    return out


def shuffle_digits(rng, digits):
    d = list(digits)
    rng.shuffle(d)
    return d


def same_digits(rng, ndig, k):
    """k different numbers made from the same digits (no leading zero), so place value decides the order."""
    while True:
        base = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(ndig - 1)]
        got, tries = set(), 0
        while len(got) < k and tries < 200:
            tries += 1
            d = shuffle_digits(rng, base)
            if d[0] == 0: continue
            got.add(int(''.join(map(str, d))))
        if len(got) == k:
            v = list(got)
            rng.shuffle(v)
            return v


def bond_facts(sid, rng, n, total, step, lo, hi, avoid_step=None):
    out, seen, tries = [], set(), 0
    while len(out) < n and tries < 50000:
        tries += 1
        a = rng.randrange(lo, hi + 1, step)
        if avoid_step and a % avoid_step == 0 and rng.random() < 0.8: continue
        if a in seen: continue
        seen.add(a)
        t = ('%s + □ = %s' % (c(a), c(total))) if len(out) % 3 != 2 else ('□ + %s = %s' % (c(a), c(total)))
        out.append({'s': sid, 't': t, 'a': c(total - a)})
    return out


def factor_facts(sid, rng, n):
    pairs = [(a, b) for a in range(1, 51) for b in range(a, 101) if a * b <= 100]
    big = [p for p in pairs if p[1] > 10 and p[0] > 1]     # beyond the tables: 4 × 16, 3 × 17
    small = [p for p in pairs if p[1] <= 10 and p[0] > 1]
    ones = [p for p in pairs if p[0] == 1 and p[1] > 10]
    chosen = pick(rng, big, 26) + pick(rng, small, 10) + pick(rng, ones, 4)
    rng.shuffle(chosen)
    out = []
    for i, (a, b) in enumerate(chosen):
        x, y = (a, b) if i % 2 == 0 else (b, a)   # the given factor is the small one or the big one
        out.append({'s': sid, 't': '%d × □ = %d' % (x, a * b), 'a': str(y)})
    return out


# ------------------------------------------------------------------ per grade
def extra(g):
    rng = random.Random('nf-extra-pv-' + g)
    S = []
    if g == 'K':
        nums = list(range(0, 31)) + list(range(40, 101, 10))
        S.append(skill('K-x-words', 'Number words to numbers (to 30, and tens to 100)', 'count', word_facts('K-x-words', nums)))
    if g == 'G1':
        nums = pick(rng, range(1, 121), 40)
        S.append(skill('G1-x-words', 'Number words to numbers (to 120)', 'count', word_facts('G1-x-words', nums)))
        S.append(skill('G1-x-digit', 'Value of a digit (to 100)', 'pv', digit_facts('G1-x-digit', rng, 40, 10, 99, lambda p, L: True)))
        S.append(skill('G1-x-order', 'Put in order: smallest or greatest (to 100)', 'pv', order_facts('G1-x-order', rng, 40,
                       lambda: same_digits(rng, 2, 2) + [rng.randint(10, 99)], str)))
    if g == 'G2':
        nums = list(range(1, 21)) + pick(rng, range(21, 100), 20)
        rng.shuffle(nums)
        S.append(skill('G2-x-oddeven', 'Odd or even (to 100)', 'count', odd_even('G2-x-oddeven', nums)))
        nums = pick(rng, range(100, 1000), 34) + [1000] + pick(rng, [n for n in range(101, 1000) if n % 100 < 20 or n % 10 == 0], 5)
        S.append(skill('G2-x-words', 'Number words to numbers (to 1,000)', 'count', word_facts('G2-x-words', list(dict.fromkeys(nums)))))
        S.append(skill('G2-x-digit', 'Value of a digit (to 1,000)', 'pv', digit_facts('G2-x-digit', rng, 40, 100, 999, lambda p, L: True)))
        S.append(skill('G2-x-order', 'Put in order: smallest or greatest (to 1,000)', 'pv', order_facts('G2-x-order', rng, 40,
                       lambda: same_digits(rng, 3, 3), str)))
        S.append(skill('G2-x-bond100', 'Bonds to 100 (65 + □ = 100)', 'addsub', bond_facts('G2-x-bond100', rng, 40, 100, 1, 11, 89)))
    if g == 'G3':
        # three-digit numbers, with zeros and teens that trip children up (six hundred five, four hundred twelve)
        tricky = [n for n in range(101, 1000) if n % 100 < 20 or n % 10 == 0]
        nums = pick(rng, tricky, 20) + pick(rng, [n for n in range(100, 1000) if n not in tricky], 20)
        S.append(skill('G3-x-words', 'Number words to numbers (to 1,000)', 'count', word_facts('G3-x-words', nums)))
        S.append(skill('G3-x-order', 'Put in order: smallest or greatest (to 1,000)', 'pv', order_facts('G3-x-order', rng, 40,
                       lambda: same_digits(rng, 3, 4), str)))
        S.append(skill('G3-x-bond1000', 'Bonds to 1,000 (650 + □ = 1,000)', 'addsub', bond_facts('G3-x-bond1000', rng, 40, 1000, 10, 110, 890, 100)))
    if g == 'G4':
        nums = []
        for lo, hi, k in [(1001, 9999, 10), (10001, 99999, 15), (100001, 999999, 15)]:
            while sum(1 for x in nums if lo <= x <= hi) < k:
                v = rng.randint(lo, hi)
                s = str(v)
                # some with zeros in the middle (40,306), the ones children write wrongly
                if (s.count('0') >= 1) != (len(nums) % 2 == 0) or v in nums: continue
                nums.append(v)
        rng.shuffle(nums)
        S.append(skill('G4-x-words', 'Number words to numbers (to 1,000,000)', 'count', word_facts('G4-x-words', nums)))
        S.append(skill('G4-x-digit', 'Value of a digit (to 1,000,000)', 'pv', digit_facts('G4-x-digit', rng, 40, 1000, 999999, lambda p, L: p >= 2)))
        S.append(skill('G4-x-order', 'Put in order: smallest or greatest (to 1,000,000)', 'pv', order_facts('G4-x-order', rng, 40,
                       lambda: same_digits(rng, rng.choice([4, 5, 6]), 3), c, '; ')))
        S.append(skill('G4-x-bond1000', 'Bonds to 1,000 (735 + □ = 1,000)', 'addsub', bond_facts('G4-x-bond1000', rng, 40, 1000, 5, 105, 895, 10)))
        S.append(skill('G4-x-factor', 'Factor pairs to 100 (4 × □ = 64)', 'muldiv', factor_facts('G4-x-factor', rng, 40)))
    if g == 'G5':
        S.append(skill('G5-x-digit', 'Value of a digit in decimals (0.375)', 'pv', decimal_digit_facts('G5-x-digit', rng, 40)))

        def dec_set():
            # 0.4, 0.35, 0.405: the longest is not always the greatest
            w = rng.choice([0, 0, rng.randint(1, 9)])
            a = rng.randint(1, 9)
            v = {Decimal(w) + Decimal(a) / 10}
            while len(v) < rng.choice([3, 4]):
                p = rng.choice([2, 3])
                q = rng.randint(1, 10 ** p - 1)
                if q % 10 == 0: continue
                x = Decimal(w) + Decimal(q) / Decimal(10) ** p
                if abs(x - (Decimal(w) + Decimal(a) / 10)) < Decimal('0.2'): v.add(x)
            v = list(v)
            rng.shuffle(v)
            return v
        S.append(skill('G5-x-order', 'Put decimals in order: smallest or greatest (0.4, 0.35)', 'pv', order_facts('G5-x-order', rng, 40, dec_set, dstr)))
    return S
