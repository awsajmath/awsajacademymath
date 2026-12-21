"""Number Fluency Phase 3 skills (Tim 18 Dec: "Everything"): new skills that sit beside the grade ladders.

They join Pick skills (By strand, By grade) and the practice sheets; the ladders and lesson levels do not change.
Each skill: {'id', 'name', 'strand', 'levels': [] (not on a ladder), 'facts', 'x': 1}.
A fact may carry a picture as data, drawn in the browser by lessons/player/nfpics.js (no new files, no SVG in the JSON):
  'g': {'k': 'clock', 'h': 3, 'm': 30}     the house clock (lessons/paper/clock.js: blue hour hand, red minute hand)
  'g': {'k': 'money', 'v': [10, 5, 1]}     riyal notes, the lessons' plain gray style
Every answer is worked out here from the numbers, and lessons/_kit/check_number_fluency_extra.py checks them again.
Money: "QR" beside amounts, "riyals" in words (Tim 11 Dec). Metric units (the school's). CCSS grade placement.
"""
import random

STRAND = ['meas', 'Time, money and measures', '#3F6212']


def two(n):
    return '%02d' % n


def clock_facts(sid, times):
    return [{'s': sid, 't': 'What time is it? □', 'a': '%d:%s' % (h, two(m)), 'g': {'k': 'clock', 'h': h, 'm': m}} for h, m in times]


def money_facts(sid, rng, n, notes, lo, hi, most):
    out, seen, tries = [], set(), 0
    while len(out) < n and tries < 20000:
        tries += 1
        k = rng.randint(2, most)
        v = sorted((rng.choice(notes) for _ in range(k)), reverse=True)
        tot = sum(v)
        if not lo <= tot <= hi or tuple(v) in seen:
            continue
        seen.add(tuple(v))
        out.append({'s': sid, 't': 'How much money? QR □', 'a': '%d' % tot, 'g': {'k': 'money', 'v': v}})
    return out


def qr(c):   # c in dirhams (100 dh = QR 1): "4.75", "12", "3.50"
    return '%d' % (c // 100) if c % 100 == 0 else '%d.%s' % (c // 100, two(c % 100))


def skill(sid, name, facts):
    return {'id': sid, 'name': name, 'strand': STRAND[0], 'levels': [], 'facts': facts, 'x': 1}


def extra(g):
    rng = random.Random('nf-extra-' + g)
    S = []
    if g == 'G1':
        S.append(skill('G1-x-clock', "Tell the time: o'clock and half past", clock_facts('G1-x-clock', [(h, m) for h in range(1, 13) for m in (0, 30)])))
        S.append(skill('G1-x-money', 'Count the riyals (to 20)', money_facts('G1-x-money', rng, 24, [1, 5, 10], 3, 20, 5)))
    if g == 'G2':
        S.append(skill('G2-x-clock', 'Tell the time to 5 minutes', clock_facts('G2-x-clock', [(h, m) for h in range(1, 13) for m in range(0, 60, 5)])))
        S.append(skill('G2-x-money', 'Count the riyals (to 100)', money_facts('G2-x-money', rng, 40, [1, 5, 10, 50], 8, 100, 6)))
        f, seen = [], set()
        while len(f) < 40:
            if len(f) % 2 == 0:
                a, b = rng.randint(1, 9) * 5, rng.randint(1, 9) * 5 + rng.choice([0, 0, 1, 2, 3])
                if a + b > 100 or (a, b) in seen: continue
                seen.add((a, b)); f.append({'s': 'G2-x-change', 't': 'QR %d + QR %d = QR □' % (a, b), 'a': str(a + b)})
            else:
                pay = rng.choice([10, 20, 50, 100]); cost = rng.randint(pay // 4 + 1, pay - 1)
                if ('c', pay, cost) in seen: continue
                seen.add(('c', pay, cost)); f.append({'s': 'G2-x-change', 't': 'Pay QR %d for QR %d. Change: QR □' % (pay, cost), 'a': str(pay - cost)})
        S.append(skill('G2-x-change', 'Money totals and change (to QR 100)', f))
    if g == 'G3':
        times = sorted(set((rng.randint(1, 12), rng.randint(0, 59)) for _ in range(80)))[:60]
        S.append(skill('G3-x-clock', 'Tell the time to the minute', clock_facts('G3-x-clock', times)))
        f = [{'s': 'G3-x-time', 't': t, 'a': a} for t, a in [
            ('1 hour = □ minutes', '60'), ('Half an hour = □ minutes', '30'), ('A quarter of an hour = □ minutes', '15'),
            ('1 minute = □ seconds', '60'), ('1 day = □ hours', '24'), ('1 week = □ days', '7'), ('1 year = □ months', '12'),
            ('2 hours = □ minutes', '120'), ('3 hours = □ minutes', '180'), ('Half a day = □ hours', '12')]]
        seen = set()
        while len(f) < 40:
            h, m1 = rng.randint(1, 11), rng.randrange(0, 50, 5); m2 = rng.randrange(m1 + 5, 60, 5)
            if (h, m1, m2) in seen: continue
            seen.add((h, m1, m2)); f.append({'s': 'G3-x-time', 't': 'From %d:%s to %d:%s is □ minutes' % (h, two(m1), h, two(m2)), 'a': str(m2 - m1)})
        S.append(skill('G3-x-time', 'Time facts and minutes between times', f))
    if g == 'G4':
        f, seen = [], set()
        for big, small, k, top in [('m', 'cm', 100, 10), ('km', 'm', 1000, 10), ('kg', 'g', 1000, 10), ('L', 'mL', 1000, 10), ('cm', 'mm', 10, 20), ('hours', 'minutes', 60, 8), ('minutes', 'seconds', 60, 8)]:
            for n in rng.sample(range(2, top + 1), min(6, top - 1)):
                f.append({'s': 'G4-x-units', 't': '%d %s = □ %s' % (n, big, small), 'a': '{:,}'.format(n * k)})
        S.append(skill('G4-x-units', 'Convert units: big to small', f))
        f = []
        while len(f) < 40:
            a, b = rng.randrange(100, 1000, 25), rng.randrange(25, 1000, 25)
            if len(f) % 2 == 0:
                if ('+', a, b) in seen: continue
                seen.add(('+', a, b)); f.append({'s': 'G4-x-money', 't': 'QR %s + QR %s = QR □' % (qr(a), qr(b)), 'a': qr(a + b)})
            else:
                pay = rng.choice([1000, 2000, 5000]); cost = rng.randrange(125, pay, 25)
                if ('-', pay, cost) in seen: continue
                seen.add(('-', pay, cost)); f.append({'s': 'G4-x-money', 't': 'Pay QR %s for QR %s. Change: QR □' % (qr(pay), qr(cost)), 'a': qr(pay - cost)})
        S.append(skill('G4-x-money', 'Money with riyals and dirhams (QR 3.25)', f))
    if g == 'G5':
        f = []
        for big, small, k in [('m', 'cm', 100), ('km', 'm', 1000), ('kg', 'g', 1000), ('L', 'mL', 1000), ('cm', 'mm', 10)]:
            for _ in range(4):
                n = rng.choice([1.5, 2.5, 0.5, 3.5, 4.5, 1.2, 2.4, 0.8]) if k >= 100 else rng.choice([1.5, 2.5, 3.5, 4.5, 6.5])
                small_n = round(n * k)
                txt = ('%g' % n)
                if len([x for x in f if x['t'].startswith(txt + ' ' + big + ' ')]): continue
                f.append({'s': 'G5-x-units', 't': '%s %s = □ %s' % (txt, big, small), 'a': '{:,}'.format(small_n)})
                f.append({'s': 'G5-x-units', 't': '{:,} {} = □ {}'.format(small_n, small, big), 'a': txt})
        S.append(skill('G5-x-units', 'Convert units both ways (2.5 m = 250 cm)', f))
    # wave 2 (fractions, decimals, percents) and wave 3 (place value and counting) live in their own files
    for mod in ('nf_extra_fdp', 'nf_extra_pv'):
        try:
            m = __import__(mod)
        except ImportError:
            continue
        S.extend(m.extra(g))
    S.extend(coins(g))   # 19 Dec: always last, so the sheet codes of the skills above keep their numbers
    return S


def coins(g):
    """Dirham coins (Tim 19 Dec): Qatar's coins are 1, 5, 10, 25 and 50 dirhams; 100 dh = QR 1.
    The money picture sits on the left and the answer box on the right."""
    rng = random.Random('nf-coins-' + g)
    out, seen = [], set()
    if g == 'G2':   # CCSS 2.MD.C.8: coins, the cents of Qatar
        while len(out) < 40:
            c = sorted((rng.choice([50, 25, 10, 10, 5, 5, 1]) for _ in range(rng.randint(2, 6))), reverse=True)
            t = sum(c)
            if t > 99 or tuple(c) in seen: continue
            seen.add(tuple(c)); out.append({'s': 'G2-x-coins', 't': 'How much money? □ dh', 'a': str(t), 'g': {'k': 'money', 'v': [], 'c': c}})
        return [skill('G2-x-coins', 'Count the dirhams (coins to 100 dh)', out)]
    if g == 'G4':   # CCSS 4.MD.A.2: money in decimals
        while len(out) < 40:
            v = sorted((rng.choice([10, 5, 1, 1]) for _ in range(rng.randint(1, 3))), reverse=True)
            c = sorted((rng.choice([50, 25, 25, 10, 5]) for _ in range(rng.randint(1, 3))), reverse=True)
            if len(v) + len(c) > 6 or (tuple(v), tuple(c)) in seen: continue
            cents = sum(v) * 100 + sum(c)
            if cents % 100 == 0: continue
            seen.add((tuple(v), tuple(c))); out.append({'s': 'G4-x-coins', 't': 'How much money? QR □', 'a': qr(cents), 'g': {'k': 'money', 'v': v, 'c': c}})
        return [skill('G4-x-coins', 'Count notes and coins (QR 12.75)', out)]
    return []
