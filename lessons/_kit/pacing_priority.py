#!/usr/bin/env python3
"""Essential always fits inside Priority, and Priority inside Standard (Tim, 27 Dec 2026, second audit #12 and #25).

    python3 lessons/_kit/pacing_priority.py            # patches index.html, pacing.json and schedule.json
    python3 lessons/_kit/pacing_priority.py --dry      # prints the change list, writes nothing
    python3 lessons/_kit/pacing_priority.py --check    # exit 1 if a pacing misses a lesson that a smaller pacing teaches
    then: the steps after a pacing change (build_calendar.js, build_sequence.js, assess/sequence.py, the quizzes ...)

The Essential must-teach lists (pacing_25dec.py) gave Essential 18 lessons that Priority did not have. They go in here,
each before the lessons that need it. PLAN holds every week that changes, in full. Nothing is dropped but the review
copies in OUT. Grade 1 Essential gets "Add three 1-digit numbers" (1.OA.A.2), the one standard it did not have.

ADDED is the first school day after the change. A lesson added with an earlier day than that shows as "Catch-up" on the
grade page and in My Teaching (step key "ad"). With next year's dates every one of them is a normal lesson again.
Safe to run again. Run it after pacing_25dec.py.
"""
import copy, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                                    # noqa: E402
from pacing_25dec import tag, save, STRAND, PRE, POST, EXAM                # noqa: E402

ADDED = '2027-01-03'
PLAN = {
    ('K', 'priority'): {
        'W16': ['Full and empty', 'Measure capacity', 'Compare capacity', EXAM],
        'W29': ['Subtraction - counting back', 'Subtraction - finding the difference', 'Missing number problems', (POST, 'K.OA.2')],
    },
    ('G1', 'essential'): {
        'W20': [(STRAND, 'G1.OA.1'), '(R) Bonds to 10', 'Add three 1-digit numbers'],
    },
    # the domain assessment goes to W10, the week Standard has it, and the first Measurement lesson to W11, so nothing is dropped
    ('G2', 'priority'): {
        'W08': ['Subtract two numbers (no exchange)', 'Add two numbers (across a 10)', 'Subtract two 2-digit numbers (across a 10)',
                'Subtract two numbers (across a 10)', 'Add two numbers (across a 100)'],
        'W09': ['Subtract two numbers (across a 100)', 'Add 2-digit and 3-digit numbers', 'Subtract a 2-digit number from a 3-digit number',
                'Estimate answers', 'Add up to four two-digit numbers'],
        'W10': ['Inverse operations', (POST, 'G2.NBT.2'), EXAM, (STRAND, 'G2.MD.1'), (PRE, 'G2.MD.1')],
        'W11': ['Add and subtract within 100 on a number line (jumps of tens and ones)', 'Measure in meters and centimeters', 'Measure in millimeters',
                'Measure in centimeters and millimeters'],
    },
    # the strand test before the strand is first taught (Tim's rule, 20 Dec): it was after the first two lessons
    ('G3', 'standard'): {
        'W05': [(STRAND, 'G3.OA.1'), (PRE, 'G3.OA.1'), 'Multiplication - equal groups', 'Introduce the multiplication symbol'],
    },
    # weeks 1 and 2 become the same as Standard's; the unit now has 5 lessons, so it gets its assessments
    ('G3', 'priority'): {
        'W01': [(STRAND, 'G3.NBT.1'), (PRE, 'G3.NBT.1'), 'Round to the nearest 10', 'Round to the nearest 100', 'Round to the nearest 10, 100 or 1,000'],
        'W02': [(POST, 'G3.NBT.1'), (STRAND, 'G3.NBT.2'), (PRE, 'G3.NBT.2'), 'Add two 3-digit numbers - one exchange',
                'Add two 3-digit numbers - more than one exchange'],
        'W03': ['Subtract two 3-digit numbers - one exchange', 'Subtract two 3-digit numbers - more than one exchange',
                'Solve addition and subtraction word problems within 1,000 using bar models', (POST, 'G3.NBT.2')],
        # the strand test goes in front of the strand's first lesson, once, as in Essential (it was in W03 and again in W05)
        'W04': [(STRAND, 'G3.OA.1'), (PRE, 'G3.OA.1'), 'Multiplication - equal groups', 'Introduce the multiplication symbol'],
        'W05': ['Make equal groups – grouping', 'Make equal groups – sharing', 'Link multiplication and division'],
        'W16': [(STRAND, 'G3.NF.1'), (PRE, 'G3.NF.1'), EXAM, 'Understand the denominators of unit fractions'],
        'W17': ['Understand the numerators of non-unit fractions', 'Understand the whole', 'Compare and order unit fractions',
                'Compare and order non-unit fractions'],
        'W18': ['Understand improper fractions', 'Equivalent fractions as bar models', 'Equivalent fractions on a number line', 'Equivalent fraction families'],
    },
    ('G4', 'priority'): {
        'W05': ['Multiply by 10, 100 and 1,000', 'Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30)',
                (POST, 'G4.NBT.1'), (STRAND, 'G4.NBT.2')],
        'W08': [(STRAND, 'G4.NBT.3'), (PRE, 'G4.NBT.3'), 'Multiply a 2-digit number by a 1-digit number', 'Multiply a 3-digit number by a 1-digit number',
                'Multiply a 2-digit number by a 2-digit number (area model)'],
        'W09': ['Divide a 2-digit number by a 1-digit number - with remainders', 'Divide with an area model',
                'Divide a 3-digit number by a 1-digit number', (POST, 'G4.NBT.3'), (STRAND, 'G4.NF.1')],
        'W17': ['Multiply a unit fraction by an integer', 'Multiply a non-unit fraction by an integer',
                'Add tenths and hundredths (rename tenths as hundredths)', (POST, 'G4.NF.1')],
    },
    ('G5', 'priority'): {
        'W09': ['Multiply decimals by integers', 'Multiply decimals by decimals', 'Add and subtract decimals', 'Divide decimals by integers',
                '(R) Solve problems with multiplication'],
        'W11': ['Add and subtract simple fractions', 'Add and subtract any two fractions', 'Add mixed numbers', 'Subtract mixed numbers', 'Multi-step problems'],
    },
}
# review copies that make room: {(grade, track): {week: [steps]}}
OUT = {('G3', 'priority'): [(STRAND, 'G3.OA.1')],   # the second copy of the strand test
       ('G4', 'priority'): ['(R) Numbers to 1,000,000'], ('G5', 'priority'): ['(R) Numbers to 1,000,000']}


def steps(w, tr):
    return (L.T(w, tr) or {}).get('st', [])


def lessons(P, g, tr):
    """The lessons a pacing teaches: no assessments, no MAP week, no review copies."""
    return {s['n'] for w in P['grades'][g]['weeks'] for s in steps(w, tr) if s.get('n') and not s.get('rv') and not L.is_fixed(s)}


def apply(P, log):
    for (g, tr), plan in PLAN.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        if all([tag(s) for s in steps(W[wk], tr)] == v for wk, v in plan.items()): continue
        pool, std = {}, {}
        for wk in plan:
            for s in steps(W[wk], tr): pool.setdefault(tag(s), []).append(s)
        for w in P['grades'][g]['weeks']:
            for s in steps(w, 'standard'): std.setdefault(tag(s), s)
        for wk, v in plan.items():
            st = []
            for x in v:
                if pool.get(x): st.append(pool[x].pop(0)); continue
                new = copy.deepcopy(std[x])
                if isinstance(x, str): new['ad'] = ADDED
                st.append(new); log.append(f'{g} {tr} {wk}: + "{new["n"]}"')
            for s in st:   # a test belongs to its unit's domain, also in the last week of the domain before
                if s.get('f') == 'test' and s.get('u'): s['d'] = s['u'].split('.')[1]
            n = L.days(P, wk) - len(st); assert n >= 0, (g, wk, 'too many days')
            t = L.T(W[wk], tr); t['st'] = st; t['sup'] = n
            log.append(f'{g} {tr} {wk}: ' + ' | '.join(s['n'] for s in st) + f' (+{n} support)')
        for x, left in pool.items():
            for s in left:
                assert x in OUT.get((g, tr), []), ('a step would be dropped', g, tr, x)
                log.append(f'{g} {tr}: - {x}')


def check(P):
    bad = []
    for g in P['grades']:
        S, R, E = (lessons(P, g, tr) for tr in ('standard', 'priority', 'essential'))
        bad += [f'{g}: Priority does not teach "{n}", but Essential does' for n in sorted(E - R)]
        bad += [f'{g}: Standard does not teach "{n}", but Priority does' for n in sorted(R - S)]
    return bad


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text); P = D['PACING']
    if '--check' not in sys.argv:
        log = []; apply(P, log)
        print(len(log), 'changes'); print('\n'.join('  ' + x for x in log))
        if log and '--dry' not in sys.argv: save(text, m, D)
    bad = check(P)
    print('\n'.join(bad) if bad else 'Essential fits inside Priority, and Priority inside Standard, in every grade')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
