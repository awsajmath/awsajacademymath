"""Every lesson on the site (lessons/index.json, 935 lessons, PK4 to G5, both pathways) as warm-up engine data.

  row(slug) -> dict(slug, id, grade, title, ccss, strand, bank, week, on_calendar, enrichment, checks)
    strand  the prereq.json strand (689 calendar lessons), else inferred from the title and the standards;
    bank    the item bank that owns its questions (bank/<name>.py): cpv, addsub, muldiv, fdp, measure, geometry,
            stats, algebra (algebra and ratio titles are moved out of their prereq strand);
    week    the Standard pacing week; a lesson that is not on a calendar (an enrichment lesson) gets the week of the
            calendar lessons from the same White Rose block of its grade (else its term start);
    checks  the lesson's own Check questions (L['prereq'] in its definition): they become "today's prerequisite"
            card (Tim, decision 4). Read from lessons.py once and cached in warmup/_cache/checks.json (not committed).
python3 -m warmup.catalog prints the counts per grade and bank.
"""
import json
import os
import re
import sys
from collections import Counter
from functools import lru_cache

from . import data as D

KIT = D.KIT
ROOT = os.path.dirname(os.path.dirname(KIT))
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_cache')
BANKS = ['cpv', 'addsub', 'muldiv', 'fdp', 'measure', 'geometry', 'stats', 'algebra']
STRAND_BANK = {'Counting and Place Value': 'cpv', 'Addition and Subtraction': 'addsub',
               'Multiplication, Division, Operations': 'muldiv', 'Multiplication and Division': 'muldiv',
               'Operations and Algebra': 'muldiv',      # main split the strand in two (Dec); the bank stays muldiv (algebra titles: ALGEBRA)
               'Fractions, Decimals and Percentages': 'fdp',
               'Measurement': 'measure', 'Geometry': 'geometry', 'Statistics and Data': 'stats'}
BANK_NAME = {'cpv': 'Counting and Place Value', 'addsub': 'Addition and Subtraction', 'muldiv': 'Multiplication and Division',
             'fdp': 'Fractions, Decimals and Percentages', 'measure': 'Measurement', 'geometry': 'Geometry',
             'stats': 'Statistics', 'algebra': 'Algebra and Ratio'}
ALGEBRA = re.compile(r'\bratio|express|equation|formula|order of operations|brackets|braces|given rule|growing shape|'
                     r'number pattern|two sequences|pairs of values|two unknowns|substitution|scale drawing|scale factor|proportion|recipe', re.I)
# Custom lessons that are not prereq.json steps (so no calendar match by slug): their week on the pacing page (handoff/scripts/
# pacing.json, by title), so a warm-up reviews only what was taught before. K Equal parts (enrichment, not on a pacing):
# with the K shape lessons, just before the K half lessons.
WEEK_EXTRA = {'k-equal-parts': 21, 'g3-one-step-multiplication-and-division-word-problems': 9,
              'g3-draw-scaled-picture-and-bar-graphs': 27, 'g5-convert-customary-units-of-weight-and-capacity': 17,
              # G5 key lessons (Grade 6 content): Enrichment after the last G5 domain since one block per domain (Tim 15 Dec)
              'g5-solve-ratio-problems-with-a-ratio-table': 30, 'g5-find-a-percent-of-a-number-with-a-percent-bar': 30,
              'g5-solve-one-step-equations-with-a-bar-model': 30,
              # area model division lessons (PR 73)
              'g4-divide-with-an-area-model': 7, 'g5-divide-by-a-2-digit-number-with-an-area-model': 3,
              # Intervention audit gaps (23 Dec)
              'g1-compare-lengths-with-a-string': 16, 'g4-sort-shapes-by-lines-and-angles': 23}
GMAP = {'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5', 'Kindergarten': 'K', 'PK4': 'PK'}


def _slug(l): return l['path'].strip('/').split('/')[-1]


@lru_cache(None)
def index():
    return [l for l in json.load(open(os.path.join(ROOT, 'lessons', 'index.json'), encoding='utf-8'))['lessons']]


def _infer_strand(title, ccss, grade):
    t = title.lower()
    rules = [(r'mixed number|beyond 1\b|break apart the whole|improper', 'Fractions, Decimals and Percentages'),
             (r'horizontal|vertical', 'Geometry'), (r'odd and even|related calc', 'Multiplication, Division, Operations'),
             (r'checking strateg|estimate answers', 'Addition and Subtraction'),
             (r'square number|cube number|prime|factor|multiple', 'Multiplication, Division, Operations'),
             (r'money|coin|notes|\bchange\b|pound|pence|dollar|cent', 'Measurement'),
             (r'time|clock|o\'clock|minute|hour|day|month|calendar|duration', 'Measurement'),
             (r'length|height|mass|weigh|gram|kilo|capacity|volume|litre|liter|millilit|metre|meter|perimeter|area|'
              r'temperature|measure|ruler|cm\b|longer|shorter|heavier|lighter|full|empty', 'Measurement'),
             (r'picture graph|tally|bar (chart|graph)|table|graph|chart|data|line plot|pie', 'Statistics and Data'),
             (r'fraction|half|halves|quarter|third|decimal|percent|tenths|hundredths|equivalen', 'Fractions, Decimals and Percentages'),
             (r'shape|symmetr|angle|line|turn|position|direction|coordinat|2d|3d|cube|rectangular prism|sphere|cylinder|cone|'
              r'pyramid|prism|polygon|triangle|quadrilateral|circle|square|rectangle|translation|reflect|pattern', 'Geometry'),
             (r'multipl|divi|times table|group|share|array|factor|prime|square number|cube number|groups of|double|halve', 'Multiplication, Division, Operations'),
             (r'add|subtract|plus|minus|bond|sum|difference|inverse|fact famil|more than|less than|word problem', 'Addition and Subtraction'),
             (r'count|number|place value|round|compare|order|digit|break apart|ten|hundred|thousand|million', 'Counting and Place Value')]
    for pat, s in rules:
        if re.search(pat, t): return s
    dom = re.findall(r'\b(?:K|\d)\.([A-Z]+)\.', ccss or '')
    dmap = {'MD': 'Measurement', 'G': 'Geometry', 'NF': 'Fractions, Decimals and Percentages', 'RP': 'Fractions, Decimals and Percentages',
            'OA': 'Multiplication, Division, Operations', 'NBT': 'Counting and Place Value', 'CC': 'Counting and Place Value',
            'NS': 'Multiplication, Division, Operations', 'EE': 'Multiplication, Division, Operations'}
    return dmap.get(dom[0] if dom else '', 'Counting and Place Value')


def _bank(strand, title, ccss):
    if re.search(r'times-tables?\b', title, re.I): return 'muldiv'      # filed under Measurement in prereq.json
    if re.search(r'percent', title, re.I) and not re.search(r'pie', title, re.I): return 'fdp'
    if re.search(r'pie chart|line plot', title, re.I): return 'stats'
    if ALGEBRA.search(title) or re.search(r'\b\d\.(EE|RP)\.', ccss or ''):
        if not re.search(r'shape|2d|3d|turn|time|decimal|square|cube|use scales|fractions and scales', title, re.I) and \
                not (re.search('fraction', title, re.I) and not re.search('ratio', title, re.I)): return 'algebra'
    return STRAND_BANK[strand]


def _block(wrm):
    m = re.search(r'(Autumn|Spring|Summer) Block (\d+)', wrm or '')
    return (m.group(1), int(m.group(2))) if m else None


@lru_cache(None)
def checks():
    """id -> the lesson's Check questions [{q, a, slide}] (HTML as the lesson prints it). Cached: lessons.py takes ~20 s."""
    p = os.path.join(CACHE, 'checks.json')
    defs = os.path.join(KIT, 'defs')
    stamp = max(os.path.getmtime(os.path.join(defs, f)) for f in os.listdir(defs)) if os.path.isdir(defs) else 0
    if os.path.isfile(p) and os.path.getmtime(p) >= stamp:
        return json.load(open(p, encoding='utf-8'))
    sys.path.insert(0, KIT)
    import contextlib, io
    with contextlib.redirect_stderr(io.StringIO()):
        import lessons as LL
    out = {L['id']: [dict(q=str(q.get('q', '')), a=str(q.get('a', '')), slide=str(q.get('slide', ''))) for q in (L.get('prereq') or [])]
           for L in LL.LESSONS}
    os.makedirs(CACHE, exist_ok=True)
    gi = os.path.join(CACHE, '.gitignore')
    if not os.path.isfile(gi): open(gi, 'w').write('*\n')
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False)
    return out


@lru_cache(None)
def rows():
    P = D.prereq(); pos = D.positions()
    # White Rose block -> the median Standard week of the calendar lessons from that block, per grade
    bw = {}
    for l in index():
        s = _slug(l); b = _block(l.get('wrm'))
        if b and s in pos and 'standard' in pos[s]:
            bw.setdefault((l['grade'], b), []).append(pos[s]['standard'][0])
    out = {}
    for l in index():
        s = _slug(l); g = l['grade']
        if s in P:
            strand = P[s]['strand']
        else:
            strand = _infer_strand(l['title'], l.get('ccss'), g)
        wk = D.week_of(s)
        on = wk is not None
        if wk is None:
            b = _block(l.get('wrm'))
            ws = sorted(bw.get((g, b), [])) if b else []
            if ws: wk = ws[len(ws) // 2]
            elif b: wk = {'Autumn': 1, 'Spring': 14, 'Summer': 27}[b[0]] + 2 * (b[1] - 1)
            else:
                n = re.search(r'#(\d+)', l.get('wrm') or '')
                wk = min(36, 2 + int(n.group(1))) if n else 20
        if not on and s in WEEK_EXTRA: wk = WEEK_EXTRA[s]
        out[s] = dict(slug=s, id=l['id'], grade=g, title=l['title'], ccss=l.get('ccss', ''), strand=strand,
                      bank=_bank(strand, l['title'], l.get('ccss')), week=int(wk), on_calendar=on,
                      enrichment=bool(l.get('enrichment')), wrm=l.get('wrm', ''))
    return out


def row(slug): return rows()[slug]


@lru_cache(None)
def day_of(slug):
    """The lesson's school day in its Standard week (1 to 5, by its place in the week); off the calendar: Wednesday."""
    r = rows()[slug]
    if not r['on_calendar']: return 3
    pos = D.positions().get(slug, {})
    wk, order = pos.get('standard') or next(iter(pos.values()))
    tr = 'standard' if 'standard' in pos else next(iter(pos))
    same = sorted(o for w, o, s, _ in D.calendars()[r['grade']][tr] if w == wk)
    return min(5, same.index(order) + 1) if order in same else 3


def lesson_checks(slug):
    return checks().get(row(slug)['id']) or []


def slugs(grade=None, bank=None):
    return [s for s, r in rows().items() if (not grade or r['grade'] == grade) and (not bank or r['bank'] == bank)]


@lru_cache(None)
def _week_rank():
    """grade -> [(week, slug)] sorted: the order lessons are met in the Standard year (enrichment at its block's week)."""
    g = {}
    pos = D.positions()
    for s, r in rows().items():
        order = pos.get(s, {}).get('standard', (r['week'], 10 ** 6))[1]
        g.setdefault(r['grade'], []).append((r['week'], order, s))
    return {k: sorted(v) for k, v in g.items()}


def before(slug, min_weeks=0):
    """Lessons of the same grade met before this one, nearest first. Calendar lessons use data.taught_before (every
    pacing); a lesson off the calendar uses the Standard weeks."""
    r = row(slug)
    if r['on_calendar'] and slug in D.prereq():
        tb = D.taught_before(slug, min_weeks)
        if tb or r['week'] > 2: return [s for s in tb if s in rows()]
    out = [s for w, o, s in _week_rank()[r['grade']] if w <= r['week'] - max(min_weeks, 1) and s != slug and rows()[s]['on_calendar']]
    return list(reversed(out))


if __name__ == '__main__':
    R = rows()
    print('lessons', len(R), 'on a calendar', sum(r['on_calendar'] for r in R.values()))
    c = Counter((r['grade'], r['bank']) for r in R.values())
    gs = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
    print('bank     ' + ' '.join(f'{g:>4}' for g in gs) + '  all')
    for b in BANKS:
        print(f'{b:8} ' + ' '.join(f'{c[(g, b)]:4}' for g in gs) + f' {sum(c[(g, b)] for g in gs):4}')
    ck = checks()
    print('with a Check', sum(1 for r in R.values() if ck.get(r['id'])))
