"""Strand-test placement (HANDOFF_STREAMS 5.1 and 6.2; Tim 28 Nov, A2: every strand test starts at PK).

The same results as the record Sheet's Strand Tests formulas (S Secure at, T Start at, U Grades below) and the grade
tab's Recommended (6.2). Pure functions, no data. Fixtures: tests/test_placement.py (handoff 6.3 SAMPLE A, B, C).

    scores   {grade: right out of 3} for the grades given, e.g. {'PK': 3, 'K': 3, 'G1': 2, 'G2': 1}
    Start at     Tim, 25 Dec 2026: the first of the first 2 missed grades in a row (missed = fewer than PASS right). One
                 missed grade with a pass after it does not count. If the last grade given is the only one missed
                 (Grade 5, or the student stopped there), start at that grade. None of these: the level after the highest
                 grade given (G5 -> "Beyond G5").
    Secure at    the level before Start at ("None yet" when Start at is PK)
    Grades below student grade minus Start at, with PK -1, K 0, G1..G5 1..5, Beyond G5 6
"""
LEVELS = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']           # Lists!A2:A8 (A9 = Beyond G5)
NUM = {'PK': -1, 'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5, 'Beyond G5': 6}
PASS = 2              # Lists!S2: a grade is passed with 2 of 3
BEHIND = 3            # Lists!S3: grades behind to recommend the Intervention stream


def _norm_grade(g):
    g = str(g).strip().upper()
    return {'KG': 'K', 'KINDERGARTEN': 'K', 'PK4': 'PK'}.get(g, g)


def secure_at(scores, pass_mark=PASS):
    """'None yet', a level, or '' when nothing was given (the Sheet's S column)."""
    given = {_norm_grade(g): s for g, s in scores.items() if s is not None and s != ''}
    if not given: return ''
    idx = [i for i, g in enumerate(LEVELS) if g in given]
    miss = [float(given[LEVELS[i]]) < pass_mark for i in idx]
    first = next((i for k, i in enumerate(idx) if miss[k] and (k + 1 == len(idx) or miss[k + 1])), max(idx) + 1)
    return 'None yet' if first == 0 else LEVELS[first - 1]


def start_at(scores, pass_mark=PASS):
    s = secure_at(scores, pass_mark)
    if s == '': return ''
    if s == 'None yet': return 'PK'
    i = LEVELS.index(s)
    return LEVELS[i + 1] if i + 1 < len(LEVELS) else 'Beyond G5'


def grades_below(student_grade, start):
    if start == '': return ''
    return NUM[_norm_grade(student_grade)] - NUM[start]


def given_by_stop_rule(scores, pass_mark=PASS):
    """the grades the scorer keeps: from PK upward, stopping after 2 missed grades in a row (0 or 1 right; the Form shows
    every section; the stop rule is applied here and in the Sheet, never on the paper or the Form)."""
    out, missed = {}, 0
    for g in LEVELS:
        if g not in scores or scores[g] in (None, ''): break
        out[g] = scores[g]
        missed = missed + 1 if float(scores[g]) < pass_mark else 0
        if missed == 2: break
    return out


def place(student_grade, scores, pass_mark=PASS):
    st = start_at(scores, pass_mark)
    return dict(secure_at=secure_at(scores, pass_mark), start_at=st, grades_below=grades_below(student_grade, st))


def recommended(student_grade, scores, pass_mark=PASS, behind=BEHIND):
    """the grade tab's Recommended (6.2), in this order."""
    if not scores: return 'Give strand pre-test'
    p = place(student_grade, scores, pass_mark)
    st, gb = p['start_at'], p['grades_below']
    g = _norm_grade(student_grade)
    if gb >= behind or (st == 'PK' and NUM[g] >= 0): return f'Intervention, start at {st}'
    if g in ('G1', 'G2') and st == 'K': return 'Teacher check'
    if gb in (1, 2): return f'Grade level, support from {st}'
    return 'Grade level'


def grades_gained(pre_start, post_start):
    """Unit Results H: post Start at minus pre Start at (levels)."""
    if not pre_start or not post_start: return ''
    return NUM[post_start] - NUM[pre_start]
