"""Strand-test placement (HANDOFF_STREAMS 5.1 and 6.2; Tim 28 Nov, A2: every strand test starts at PK).

The same results as the record Sheet's Strand Tests formulas (S Secure at, T Start at, U Grades below) and the grade
tab's Recommended (6.2). Pure functions, no data. Fixtures: tests/test_placement.py (handoff 6.3 SAMPLE A, B, C).

    scores   {grade: right out of 3} for the grades given, e.g. {'PK': 3, 'K': 3, 'G1': 2, 'G2': 1}
    Secure at    the highest grade passed in an unbroken run from the lowest grade given; grades below the lowest
                 given count as passed (A2: the lowest given is PK for every new test; older rows may start higher);
                 lowest given not passed and it is PK: "None yet". Like the Sheet, the run stops at the first grade
                 given with fewer than PASS right; if none fails, it is the highest grade given.
    Start at     the next level after Secure at ("None yet" -> PK, G5 -> "Beyond G5")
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
    idx = [i for i, g in enumerate(LEVELS, 1) if g in given]
    fails = [i for i in idx if float(given[LEVELS[i - 1]]) < pass_mark]
    h = (min(fails) - 1) if fails else max(idx)
    return 'None yet' if h == 0 else LEVELS[h - 1]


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
    """the grades the scorer keeps: from PK upward, stopping after the first grade with 0 or 1 right (the Form shows
    every section; the stop rule is applied here and in the Sheet, never on the paper or the Form)."""
    out = {}
    for g in LEVELS:
        if g not in scores or scores[g] in (None, ''): break
        out[g] = scores[g]
        if float(scores[g]) < pass_mark: break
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


# ------------------------------------------------------------------ the climb (Tim, 13 Dec: strand assessment at the start of
# each strand). Start 3 grades below the student's grade (PK4 at the lowest); a missed first grade: go down one grade at a
# time until one is passed (or PK4); then climb, and stop after 2 grades missed in a row (a grade is passed with 2 of 3).
# Working level = the lowest grade not passed above the grades passed; 3 or more grades below the student's grade:
# generally the pathway (the teacher decides).
START_BELOW = 3
STOP_MISSED = 2


def start_grade(student_grade):
    n = max(-1, NUM[_norm_grade(student_grade)] - START_BELOW)
    return next(g for g in LEVELS if NUM[g] == n)


def climb(student_grade, scores, pass_mark=PASS):
    """scores {grade: right out of 3} as given -> dict(start, given (the grades the stop rule keeps), working_level
    (a level or 'Beyond G5'), grades_below, pathway (True: 3 or more grades below, a teacher decision))."""
    sc = {_norm_grade(g): float(v) for g, v in scores.items() if v not in (None, '')}
    st = start_grade(student_grade)
    i = LEVELS.index(st)
    while i > 0 and LEVELS[i] in sc and sc[LEVELS[i]] < pass_mark and LEVELS[i - 1] in sc: i -= 1   # went down
    given, missed, work = {}, 0, None
    for g in LEVELS[i:]:
        if g not in sc: break
        given[g] = sc[g]
        if sc[g] >= pass_mark: missed = 0; continue
        missed += 1
        work = work or g
        if missed >= STOP_MISSED: break
    if work is None:                    # every grade given was passed: the next grade up
        top = max(given, key=LEVELS.index) if given else None
        work = st if top is None else ('Beyond G5' if top == 'G5' else LEVELS[LEVELS.index(top) + 1])
    gb = NUM[_norm_grade(student_grade)] - NUM[work]
    return dict(start=st, given=given, working_level=work, grades_below=gb, pathway=gb >= BEHIND)


def grades_gained(pre_start, post_start):
    """Unit Results H: post Start at minus pre Start at (levels)."""
    if not pre_start or not post_start: return ''
    return NUM[post_start] - NUM[pre_start]
