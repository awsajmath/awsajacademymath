"""Strand ladders: ONE RUNG PER GRADE (HANDOFF_STREAMS 5.1-5.2; Tim 28 Nov). This replaces the pilot's one rung per
unit (tests/ladders.py, kept for the pilot place value diagnostic).

    rung      one grade of one strand: PK, K, G1, G2, G3, G4, G5 in that order, 3 items each (strand_items.json)
    start     PK for every student (A2); the paper and the Form show every rung
    pass      2 of 3 right (placement.PASS, the Sheet's Lists!S2)
    stop      after 2 missed grades in a row (0 or 1 right); applied by the scorer (score() here, the Router and the Sheet),
              never on the paper
Forms: A and B (alternated unit by unit; parallel: the same lesson and kind per item, new numbers).

The pilot's gate checks are kept: every rung has exactly 3 items, rungs climb the grades in order, and no rung item
uses a standard above its rung's grade (an item never assumes a later step of the progression).
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if B not in sys.path: sys.path.insert(0, B)
from tests import placement as P
from tests import normalize as N

GRADES = P.LEVELS
GNUM = {'PK': 0, 'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5}


def rungs(items, strand_slug, form):
    """the ladder for one strand and form: [dict(grade, items[3]), ...] from PK up."""
    out = []
    for g in GRADES:
        its = sorted((it for it in items if it['strand_slug'] == strand_slug and it['form'] == form and it['grade'] == g),
                     key=lambda it: it['item'])
        if its: out.append(dict(grade=g, items=its))
    return out


def check(items):
    """findings (strings) for every strand and form: 7 rungs PK..G5 in order, 3 items each, no code above the rung."""
    F = []
    for slug in sorted({it['strand_slug'] for it in items}):
        for form in 'AB':
            rs = rungs(items, slug, form)
            if [r['grade'] for r in rs] != GRADES: F.append(f'{slug} {form}: rungs {[r["grade"] for r in rs]}')
            for r in rs:
                if len(r['items']) != 3: F.append(f'{slug} {form} {r["grade"]}: {len(r["items"])} items')
                for it in r['items']:
                    for c in it['ccss']:
                        cg = 0 if c.startswith('K.') else int(c[0])
                        if cg > GNUM[r['grade']]: F.append(f'{it["id"]}: {c} is above the rung grade')
    return F


def score(ladder, answers, student_grade):
    """answers {item id: what the child wrote} -> right per grade (stop rule applied), placement."""
    raw = {}
    for r in ladder:
        got = [answers.get(it['id']) for it in r['items']]
        if all(a in (None, '') for a in got) and r['grade'] != 'PK': break     # not given (the child stopped)
        raw[r['grade']] = sum(1 for it, a in zip(r['items'], got) if a not in (None, '') and N.correct(a, it))
    kept = P.given_by_stop_rule(raw)
    return dict(scores=kept, **P.place(student_grade, kept))
