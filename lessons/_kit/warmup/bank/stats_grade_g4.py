"""Statistics bank, Grade 4 lessons (warmups-all, Phase 2). The per-grade module for stats at G4 (bank/__init__.py,
PER-GRADE MODULES): skill_of, make and solve for all 6 G4 stats lessons.

  drawline   Draw line graphs (stats_grade_g3.py at G4 numbers: scales in 5s to 500s): the missing scale number, the
             best scale for the data, circle the right point
  readline   Read and interpret line graphs (stats_grade_g3.py at G4 numbers, points halfway between 2 lines on Core):
             a value, when, how much more or warmer, the most
  fracplot   Line plots with fractions (4.MD.B.4, stats_grade_g3.py): eighths of an inch (Support quarters), labels kept
             in eighths as the lesson writes them: how many, how many longer than, longest minus shortest, the most,
             the total of one column
  twoway     Read and interpret tables, Two-way tables: bank/stats.py's two-way table (a cell, a row or column total,
             a missing number), which is what both lessons ask
  timetable  Read and interpret timetables (4.MD.A.2): a bus timetable in 24-hour times: when a bus gets to a stop, how
             long a trip takes, the latest bus that gets there in time. Support: 2 buses, times in 5s, when it arrives.
solve() reads the drawing back (stats_grade_g3.solve for the shared skills; the printed timetable cells here).
"""
import re

from .. import items as I
from . import stats as base
from . import stats_grade_g3 as G3

S, mk, dg, mis = base.S, G3.mk, G3.dg, G3.mis

SKILLS = {
    'timetable': 'read a bus timetable (24-hour times): when it arrives, how long the trip takes, the latest bus',
}
TITLES = {'draw line graphs': 'drawline', 'read and interpret line graphs': 'readline', 'line plots with fractions': 'fracplot',
          'read and interpret tables': 'twoway', 'two-way tables': 'twoway', 'read and interpret timetables': 'timetable'}


def skill_of(title, grade):
    t = title.lower().strip()
    if t in TITLES: return TITLES[t]
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill == 'timetable': return timetable(grade, level, rng)
    if skill in G3.GEN: return G3.GEN[skill](grade, level, rng)
    return base.make(skill, grade, level, rng, title)


# ---------------------------------------------------------------- timetable
STOPS = ['Market', 'Library', 'School', 'Park', 'Museum', 'Pool', 'Mall', 'Beach', 'Souq', 'Clinic']
NAMES = ['Sara', 'Omar', 'Huda', 'Ali', 'Mariam', 'Yousef']
INK = '#222'
F = 'font-family="Andika, sans-serif"'


def hm(t): return f'{t // 60:02d}:{t % 60:02d}'


def tm(s):
    h, m = s.split(':'); return int(h) * 60 + int(m)


def tt_svg(stops, times):
    """times[bus][stop] in minutes. A table: stops down the left, one column for each bus."""
    rh, fs, w0, w = 50, 24, 116, 92
    nb = len(times)
    b = ''
    head = ['Stop'] + [f'Bus {i + 1}' for i in range(nb)]
    xs = [2] + [2 + w0 + i * w for i in range(nb)]
    ws = [w0] + [w] * nb
    for x, cw, t in zip(xs, ws, head):
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.2"/>'
              f'<text x="{x + cw / 2:.1f}" y="{2 + rh / 2 + 8:.1f}" {F} font-size="{fs - 2}" font-weight="700" text-anchor="middle">{t}</text>')
    for r, st in enumerate(stops, 1):
        y = 2 + r * rh
        b += (f'<rect x="2" y="{y}" width="{w0}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.2"/>'
              f'<text class="stop" data-r="{r}" x="{2 + w0 / 2:.1f}" y="{y + rh / 2 + 8:.1f}" {F} font-size="{fs - 2}" font-weight="700" text-anchor="middle">{st}</text>')
        for c in range(nb):
            x = xs[c + 1]
            b += (f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
                  f'<text class="cell" data-rc="{r},{c + 1}" x="{x + w / 2:.1f}" y="{y + rh / 2 + 8:.1f}" {F} font-size="{fs}" text-anchor="middle">{hm(times[c][r - 1])}</text>')
    W, H = w0 + nb * w + 4, (len(stops) + 1) * rh + 4
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>'


def timetable(grade, level, rng):
    sup = level == 'Support'
    nb = 2 if sup else 3
    stops = rng.sample(STOPS, 3)
    unit = 5 if sup else 1
    t0 = rng.randrange(6 * 60 + 30, 15 * 60, 5 if sup else 1)
    d1, d2 = rng.randrange(10, 30, unit), rng.randrange(5, 25, unit)
    if d1 == d2: d2 += unit
    starts = [t0]
    for _ in range(nb - 1): starts.append(starts[-1] + rng.choice([20, 30, 40, 45, 60] if sup else range(15, 61)))
    legs = [[d1, d2] for _ in range(nb)]
    if not sup and rng.random() < .5:                   # one bus is faster on a leg
        k = rng.randrange(nb); legs[k][rng.randrange(2)] -= rng.randint(2, 4)
    times = [[s, s + l[0], s + l[0] + l[1]] for s, l in zip(starts, legs)]
    q = 'arrive' if sup else rng.choice(['arrive', 'long', 'long', 'latest'])
    pic = tt_svg(stops, times)
    common = dict(say='Find the bus in its column. Read down the column to the stop. Each column is one bus.',
                  stuck='If stuck, say or show: put a finger on the time the bus leaves and slide down its column (reading a timetable).',
                  ell='Point along the row: "stop". Point down the column: "one bus". Students repeat.',
                  tier2='Cover the other columns with a card. Read one bus from top to bottom.', min_h=28)
    if q == 'arrive':
        c = rng.randrange(nb)
        r = 2 if sup and rng.random() < .5 else 3
        a = times[c][r - 1]
        p = f'The {hm(times[c][0])} bus leaves {stops[0]}. When does it get to {stops[r - 1]}?'
        return mk('timetable', grade, level, p, dg_t(a), pic, calc=dict(q='arrive', c=c + 1, r=r),
                  steps=[S(f'Find {hm(times[c][0])} in the {stops[0]} row.', f'Bus {c + 1}'), S(f'Go down that column to {stops[r - 1]}.', hm(a)),
                         S(f'It gets to {stops[r - 1]} at {hm(a)}.', hm(a))],
                  mistakes=mis(hm(a), [(hm(times[(c + 1) % nb][r - 1]), 'read another bus (the next column)'),
                                       (hm(times[c][r - 2]) if r == 3 else None, 'read the wrong stop')]), **common)
    if q == 'long':
        c = rng.randrange(nb)
        ra, rb = rng.choice([(1, 2), (1, 3), (2, 3)])
        a = times[c][rb - 1] - times[c][ra - 1]
        p = f'How long does the {hm(times[c][ra - 1])} bus take from {stops[ra - 1]} to {stops[rb - 1]}?'
        x, y = times[c][ra - 1], times[c][rb - 1]
        return mk('timetable', grade, level, p, dg(a, 'min'), pic, calc=dict(q='long', c=c + 1, ra=ra, rb=rb),
                  steps=[S(f'It leaves {stops[ra - 1]} at {hm(x)}.', hm(x)), S(f'It gets to {stops[rb - 1]} at {hm(y)}.', hm(y)),
                         S('Count on from the first time to the second.', f'{hm(x)} → {hm(y)}'), S(f'The trip takes {a} minutes.', f'{a} min')],
                  mistakes=mis(a, [((y // 60 * 100 + y % 60) - (x // 60 * 100 + x % 60), 'subtracted the times like whole numbers'),
                                   (a + 1, 'counted on one minute too many')]), **common)
    # the latest bus that gets to the last stop in time
    k = rng.randrange(nb - 1)
    by = rng.randrange(times[k][2] + 1, times[k + 1][2])
    name = rng.choice(NAMES)
    opts = [hm(times[c][0]) for c in range(nb)]
    p = f'{name} must be at {stops[2]} by {hm(by)}. Which is the latest bus {name} can take from {stops[0]}?'
    return mk('timetable', grade, level, p, {'type': 'choice', 'options': opts, 'right': k}, pic, calc=dict(q='latest', by=hm(by)),
              steps=[S(f'Read the {stops[2]} row.', ', '.join(hm(times[c][2]) for c in range(nb))),
                     S(f'Find the last time that is not after {hm(by)}.', hm(times[k][2])), S('Go up that column to the time it leaves.', opts[k]),
                     S(f'The {opts[k]} bus.', opts[k])],
              mistakes=f'{opts[k + 1]}: that bus gets there after {hm(by)}. ' + (f'{opts[0]}: it gets there in time, but it is not the latest. ' if k else '')
              + 'Read the leaving time, not the arriving time.', **common)


def dg_t(t): return {'type': 'digits', 'value': hm(t)}


GEN = {'timetable': timetable}


# ---------------------------------------------------------------- solve
def _cells(pic):
    cells = {tuple(map(int, rc.split(','))): tm(v) for rc, v in re.findall(r'<text class="cell" data-rc="([0-9,]+)"[^>]*>(\d\d:\d\d)</text>', pic)}
    nb = max(c for _, c in cells)
    return [[cells[(r, c)] for r in (1, 2, 3)] for c in range(1, nb + 1)]


def solve(it):
    sk, c = it['skill'], it['calc']
    if sk != 'timetable': return G3.solve(it)
    times = _cells(it['picture'])
    for col in times:
        if not col[0] < col[1] < col[2]: raise ValueError('a bus goes back in time')
    q = c['q']
    if q == 'arrive': return hm(times[c['c'] - 1][c['r'] - 1])
    if q == 'long': return str(times[c['c'] - 1][c['rb'] - 1] - times[c['c'] - 1][c['ra'] - 1])
    by = tm(c['by'])
    ok = [i for i, col in enumerate(times) if col[2] <= by]
    best = max(ok, key=lambda i: times[i][0])
    return it['answer']['options'].index(hm(times[best][0]))
