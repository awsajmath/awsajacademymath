"""L8 pacing lock, second pass (Tim, 13 Dec: OPEN_CHOICES 1 = A, which includes 2 = B). Run after lock_pacing.py. K-5, all
three pacings; PK is not touched. Safe to run again (a second run changes nothing).

    python3 lessons/_kit/lock_pacing_tidy.py            # patches index.html, handoff/scripts/pacing.json (+ schedule.json),
                                                        # intervention_units.json (both copies), handoff/team/tests/unit_map.json
    python3 lessons/_kit/lock_pacing_tidy.py --units    # only step 3 (use this one after 13 Dec; add --dry to look first)
    python3 lessons/_kit/lock_pacing_tidy.py --dry      # prints what it would do, writes nothing
    python3 lessons/_kit/lock_pacing_tidy.py --dry --json out.json --base REV [--mid REV]
                                                        # the report data: before = REV's pacing, after = now; --mid = the
                                                        # state after lock_pacing.py only (so a tidy move is told from a lock move)
    then:  node home/build_sequence.js                  # rebuilds home/sequence.json

1. D1   The Operations & Algebraic Thinking domain exam of Grades 3, 4 and 5 moves to the end of the late OA block (the
        "part 2" block, about W30): the last OA lessons are taught there. The first OA block ends on a week boundary
        (D1 table) and the next block starts the week after; its lessons that sat earlier move to its new first week.
2. TIDY Inside each domain block, on each pacing: no week holds more than its school days, and no week before the
        block's last lesson is left with no lesson. Lessons keep their order, their block and their grade; the exam keeps
        its week. A lesson moves as few weeks as it can; where a week must give one up, a later lesson comes forward
        before an earlier one goes back. A review copy keeps its day if the week still has one, else it goes to the
        nearest week of its block with a free day, else it is dropped. Days left over are support blocks, so they
        collect at the block's end. A day = 1 lesson, 1 review copy, 1 exam or the MAP window (the calendar's own count).
3. UNITS Every lesson on the K-5 calendar belongs to a unit (UNIT table: the lessons the lock added and the lessons from
        another grade's folder, which the unit map never listed). FOLD: the units the lock left under 3 lessons. RETIRE:
        units with no lesson left on the calendar. Written to the three copies of the unit map: the Units tab
        (CURRICULUM in index.html), handoff/team/tests/unit_map.json (step_titles: the unit tests read it) and
        intervention_units.json (lesson_unit: the site's Lessons, home/build_sequence.js and the weekly quizzes read it).
        strands/build_intervention_units.py applies the same table when it rebuilds that file.
"""
import base64, copy, gzip, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                   # noqa: E402
from us_titles import cl_norm                             # noqa: E402

ROOT, SITE, PJ = L.ROOT, L.SITE, L.PJ
TRACKS, GRADES, GNAME = L.TRACKS, L.GRADES, L.GNAME
IU_FILES = [os.path.join(HERE, 'strands', 'intervention_units.json'), os.path.join(ROOT, 'lessons', 'intervention', 'intervention_units.json')]
UMAP = os.path.join(HERE, 'handoff', 'team', 'tests', 'unit_map.json')
MARK = 'L8 unit map'

# ---------------------------------------------------------------------------------------------------------- the plan
# D1: grade -> (first OA block, its last week, the block after it, that block's first week, the late OA block: the exam
# goes at the end of its last week)
D1 = {
    'G3': ('1', 'W07', '2', 'W08', '6'),
    'G4': ('2', 'W10', '3', 'W11', '6'),
    'G5': ('2', 'W11', '3', 'W12', '6'),
}
D1_DOM = 'OA'

# UNIT: grade -> unit -> lesson titles as on the calendar. A lesson the Units tab already lists keeps that unit.
UNIT = {
    'K': {
        'K.CC.1': ['Verbal counting patterns'],
        'K.NBT.1': ['Break apart into tens and ones'],   # these titles were "Partition ..." before the US words (25 Dec)
        'K.G.1': ['Count sides on 2D shapes', 'Count vertices on 2D shapes'],
    },
    'G1': {
        'G1.NBT.1': ['Break apart numbers to 100'],
        'G1.OA.1': ['Add by counting on within 10', 'Subtraction - counting back', 'Find the missing number within 20',
                    'Word problems: join and take away', 'Word problems: put together and take apart',
                    'Word problems: how many more, how many fewer'],
        'G1.MD.2': ['Measure length using objects'],
    },
    'G2': {
        'G2.NBT.1': ['Count in 2s, 5s and 10s', 'Break apart numbers to 100', 'Break apart numbers to 1,000'],
        'G2.NBT.2': ['Subtract two 2-digit numbers (across a 10)', 'Find and make number bonds to 20', 'Near doubles',
                     'Add within 20: pick a fast way', 'Subtract within 20: think of the add fact'],
        'G2.OA.1': ['Make equal groups', 'Add equal groups', 'Make arrays'],
        'G2.MD.3': ['Count money - dirhams'],
        'G2.MD.5': ['Interpret picture graphs (1-1)', 'Draw picture graphs (1-1)'],
    },
    'G3': {
        'G3.OA.1': ['Multiplication - equal groups', 'Introduce the multiplication symbol', 'Make equal groups – grouping',
                    'Make equal groups – sharing', 'Sharing and grouping', 'Link multiplication and division',
                    'The 5 and 10 times-tables', 'Divide by 5', 'Divide by 10', 'The 8 times-table',
                    'The 2, 4 and 8 times-tables', 'Divide by 4', 'Divide by 8', 'Divide by 3',
                    'The 4 times-table', 'The 3 times table', 'The 3 times-table'],
        'G3.OA.2': ['One-step multiplication and division word problems'],
        'G3.NF.1': ['Understand the denominators of unit fractions', 'Compare and order unit fractions',
                    'Equivalent fractions as bar models'],
        'G3.MD.2': ['What is perimeter?', 'Use scales', 'Measure mass in kilograms and grams',
                    'Measure capacity and volume in liters and milliliters', 'Add and subtract mass',
                    'Four operations with volume and capacity'],
        'G3.MD.3': ['Estimate with money (riyals and dirhams)', 'Calculate with money (riyals and dirhams)'],
        'G3.MD.4': ['Tell the time to the minute', 'Hours and minutes - use start and end times', 'Solve problems with time'],
        'G3.MD.5': ['Draw bar charts', 'Draw picture graphs', 'Interpret picture graphs', 'Draw scaled picture and bar graphs'],
    },
    'G4': {
        'G4.NBT.1': ['Thousands'],
        'G4.NBT.3': ['Multiply a 2-digit number by a 1-digit number', 'Multiply a 3-digit number by a 1-digit number',
                     'Divide a 3-digit number by a 1-digit number', 'Divide with an area model',
                     'Divide a 2-digit number by a 1-digit number - with remainders'],
        'G4.NF.1': ['Add two or more fractions', 'Subtract two fractions'],
        'G4.NF.3': ['Tenths as fractions', 'Tenths as decimals', 'Tenths on a place value chart', 'Tenths on a number line',
                    'Hundredths as fractions', 'Hundredths as decimals', 'Hundredths on a place value chart',
                    'Halves and quarters as decimals', 'Compare decimals', 'Order decimals', 'Write money using decimals'],
        'G4.G.1': ['Understand angles as turns', 'Identify angles', 'Parallel and perpendicular'],
        'G4.MD.3': ['Metric measures'],
    },
    'G5': {
        'G5.NBT.2': ['Multiply up to a 4-digit number by a 1-digit number', 'Multiply a 3-digit number by a 2-digit number',
                     'Divide by a 2-digit number with an area model'],
        'G5.NBT.3': ['Order and compare any decimals with up to 3 decimal places',
                     'Add decimals with the same number of decimal places',
                     'Subtract decimals with the same number of decimal places'],
        'G5.G.2': ['Read and plot coordinates', 'Problem solving with coordinates'],
        'G5.MD.2': ['Convert customary units of weight and capacity', 'Cubic centimeters'],
        'G5.G.1': ['Draw line graphs'],
    },
}

# FOLD: a unit the lock left with under 3 lessons gives its lessons to the unit next to them in the same domain block:
# (grade, lesson title, unit it leaves, unit it joins)
FOLD = [
    ('G1', 'Compose and recompose shapes', 'G1.G.3', 'G1.G.1'),
    ('G1', 'Shape patterns with turns', 'G1.G.3', 'G1.G.1'),
    ('G3', 'Multiply by 10', 'G3.OA.2', 'G3.OA.1'),                                    # taught with the tables (Tim, 25 Dec)
    ('G3', 'Related facts - multiplication and division', 'G3.OA.2', 'G3.OA.1'),
    ('G5', 'The mean', 'G5.MD.3', 'G5.MD.2'),
    ('G5', 'Line graphs', 'G5.MD.3', 'G5.G.1'),
]

# RETIRE: no lesson of the unit is left on the calendar. The unit keeps its lessons (pathway, support) and its files;
# it is no unit of the grade's calendar any more.
RETIRE = {
    'G1.G.3': 'All Kindergarten content (K.G.A.1); its 2 Grade 1 lessons joined Shape (G1.G.1).',
    'G5.MD.3': 'Folded: The mean joined Area, Perimeter and Volume (G5.MD.2); the line graph lessons joined Shape (G5.G.1).',
}


# ---------------------------------------------------------------------------------------------------------- helpers
T, days, is_fixed = L.T, L.days, L.is_fixed
wn = lambda wk: int(str(wk)[1:])


def norm(t):   # strandlib.norm = the site's maNorm: the key of lesson_unit
    t = re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
    t = re.sub(r'([a-z])i[sz](e|es|ed|ing|ation)\b', r'\1is\2', t)
    t = re.sub(r'\b(centi|milli|kilo|)met(er|re)(s?)\b', r'\1metre\3', t)
    return t.replace('colour', 'color')


def is_exam(st):
    return st.get('f') == 'exam' or re.match(r'domain exam', st.get('n') or '', re.I) is not None


def domain_blocks(G):
    """The grade's domain blocks in teaching order, as the site's maBlocks: [(key, block)]."""
    ks = sorted(G.get('units') or {}, key=lambda k: (0, int(k)) if re.fullmatch(r'\d+', k) else (1, 0))   # JS key order
    ks.sort(key=lambda k: (wn(G['units'][k]['a']), G['units'][k].get('kind') == 'enrich'))
    return [(k, G['units'][k]) for k in ks if G['units'][k].get('kind') == 'domain']


def block_slots(G, tr):
    """As the site's maBlockSteps: for each domain block, the weeks it may hold lessons in and, per week, the places
    (indexes in the week's list) of its lessons and review copies. [(key, block, {week index: [place]})]. A week two
    blocks share is split at the domain exam; a shared week with no exam belongs to the earlier block."""
    dl = domain_blocks(G); out = []
    for k, (b, u) in enumerate(dl):
        prev = dl[k - 1][1] if k > 0 else None
        nxt = dl[k + 1][1] if k < len(dl) - 1 else None
        slots = {}
        for wi, w in enumerate(G['weeks']):
            if not (wn(u['a']) <= wn(w['wk']) <= wn(u['z'])): continue
            st = (T(w, tr) or {}).get('st') or []
            idx = [i for i, x in enumerate(st) if x.get('e') is None]

            def ex_at(d):
                i = next((j for j in idx if is_exam(st[j]) and st[j].get('d') == d), None)
                return i if i is not None else next((j for j in idx if is_exam(st[j])), None)
            if prev and prev['z'] == w['wk']:
                i = ex_at(prev.get('dom'))
                if i is None: continue                   # no exam to split the week: it is the earlier block's
                idx = [j for j in idx if j > i]
            if nxt and nxt['a'] == w['wk']:
                i = ex_at(u.get('dom'))
                if i is not None: idx = [j for j in idx if j < i]
            slots[wi] = [j for j in idx if not is_fixed(st[j])]
        out.append((b, u, slots))
    return out


# ---------------------------------------------------------------------------------------------------------- 1. D1
def apply_d1(P, DT, log):
    for g, (b1, z1, b2, a2, late) in D1.items():
        G = P['grades'][g]; U = G['units']; W = G['weeks']
        tw = next(i for i, w in enumerate(W) if w['wk'] == U[late]['z'])
        ai = next(i for i, w in enumerate(W) if w['wk'] == a2)
        for tr in TRACKS:
            at = next(((wi, i) for wi, w in enumerate(W) for i, st in enumerate((T(w, tr) or {}).get('st') or [])
                       if is_exam(st) and st.get('d') == D1_DOM), None)
            if at is None or at[0] == tw: continue
            wi, i = at
            # the next block's lessons that sit before its new first week (as the site splits the blocks now)
            sl = next(s for b, u, s in block_slots(G, tr) if b == b2)
            moved = []
            for wj in sorted(sl):
                if wj >= ai: continue
                st = T(W[wj], tr)['st']
                for j in sl[wj]:
                    if not st[j].get('rv'): moved.append((wj, st[j]))
            for wj in sorted({m[0] for m in moved}):
                st = T(W[wj], tr)['st']; out = {id(m[1]) for m in moved if m[0] == wj}
                st[:] = [x for x in st if id(x) not in out]
            T(W[ai], tr).setdefault('st', [])[0:0] = [m[1] for m in moved]
            st = T(W[wi], tr)['st']; exam = next(x for x in st if is_exam(x) and x.get('d') == D1_DOM)
            st.remove(exam)
            tst = T(W[tw], tr).setdefault('st', [])
            tst.insert(next((j for j, x in enumerate(tst) if x.get('f') == 'map'), len(tst)), exam)
            log.append(f'D1 {g} {tr}: {D1_DOM} exam {W[wi]["wk"]} -> {W[tw]["wk"]}' +
                       (f'; {len(moved)} lessons of block {b2} start in {a2}' if moved else ''))
        src = next((w for w in W if (w.get('exam') or {}).get('dom') == D1_DOM and w['wk'] != W[tw]['wk']), None)
        if src is not None:
            if W[tw].get('exam'): log.append(f'D1 {g}: {W[tw]["wk"]} already has an exam ({W[tw]["exam"].get("dom")}); week tag not moved')
            else:
                W[tw]['exam'] = dict(src.pop('exam'), sem='S2'); log.append(f'D1 {g}: week tag {src["wk"]} -> {W[tw]["wk"]}')
        if U[b1]['z'] != z1 or U[b2]['a'] != a2:
            log.append(f'D1 {g}: block {b1} {U[b1]["a"]}-{U[b1]["z"]} -> {U[b1]["a"]}-{z1}; block {b2} {U[b2]["a"]}-{U[b2]["z"]} -> {a2}-{U[b2]["z"]}')
            U[b1]['z'] = z1; U[b2]['a'] = a2
        if DT is not None:
            for e in DT.get(g) or []:
                if e.get('dom') == D1_DOM and (e.get('wk') != W[tw]['wk'] or e.get('sem') != 'S2'):
                    log.append(f'D1 {g}: DOMAIN_TESTS {D1_DOM} {e.get("wk")} -> {W[tw]["wk"]}')
                    e['wk'] = W[tw]['wk']; e['sem'] = 'S2'


# ---------------------------------------------------------------------------------------------------------- 2. tidy
EARLIER, LATER, EMPTY = 2, 3, 10000                      # cost of a week moved forward / back; of a week left empty


def reflow(old, cap):
    """old: each lesson's week (index in the block's week list, in teaching order); cap: free days per week. The new
    week of each lesson: same order, no week over its days, as few empty weeks before the last lesson as can be, then
    the least moving (a lesson comes forward before another goes back). None when the block has more lessons than days."""
    n, m = len(old), len(cap)
    if n == 0: return []
    if sum(cap) < n: return None
    INF = float('inf')
    gap = [0] * (m + 1)                                   # gap[j] = weeks with a free day before week j
    for j in range(m): gap[j + 1] = gap[j] + (1 if cap[j] > 0 else 0)
    move = lambda i, j: (EARLIER * (old[i] - j) if j <= old[i] else LATER * (j - old[i])) + j * 1e-6
    dp = [dict() for _ in range(n)]                       # dp[i][(week, lessons in it so far)] = (cost, previous state)
    for j in range(m):
        if cap[j] > 0: dp[0][(j, 1)] = (EMPTY * gap[j] + move(0, j), None)
    for i in range(1, n):
        for (j, k), (c, _) in dp[i - 1].items():
            if k < cap[j]:
                v = c + move(i, j)
                if v < dp[i].get((j, k + 1), (INF,))[0]: dp[i][(j, k + 1)] = (v, (j, k))
            for j2 in range(j + 1, m):
                if cap[j2] <= 0: continue
                v = c + EMPTY * (gap[j2] - gap[j + 1]) + move(i, j2)
                if v < dp[i].get((j2, 1), (INF,))[0]: dp[i][(j2, 1)] = (v, (j, k))
    if not dp[n - 1]: return None
    s = min(dp[n - 1], key=lambda x: (dp[n - 1][x][0], x)); out = []
    for i in range(n - 1, -1, -1):
        out.append(s[0]); s = dp[i][s][1]
    return out[::-1]


def tidy(P, log, notes):
    for g in GRADES:
        G = P['grades'][g]; W = G['weeks']
        inblock = {wi for wi, w in enumerate(W) for _, u in domain_blocks(G) if wn(u['a']) <= wn(w['wk']) <= wn(u['z'])}
        for tr in TRACKS:
            BS = block_slots(G, tr)
            sts = [list((T(w, tr) or {}).get('st') or []) for w in W]
            owned = {(wi, j): bi for bi, (_, _, sl) in enumerate(BS) for wi, js in sl.items() for j in js}
            D = [days(P, w['wk']) for w in W]
            fixed = [sum(1 for j in range(len(sts[wi])) if (wi, j) not in owned) for wi in range(len(W))]
            used = [0] * len(W)
            new = {}                                      # (block, week) -> [step] after the tidy
            stay = {}                                     # id(step) -> its week now (lessons and review copies)
            for bi, (b, u, sl) in enumerate(BS):
                wks = sorted(sl)
                les = [(wi, sts[wi][j]) for wi in wks for j in sl[wi] if not sts[wi][j].get('rv')]
                cap = [max(0, D[wi] - fixed[wi] - used[wi]) for wi in wks]
                to = reflow([wks.index(wi) for wi, _ in les], cap)
                if to is None:
                    notes.append(f'{g} {tr} block {b} ({u.get("dom")} {u["a"]}-{u["z"]}): OVER, {len(les)} lessons in {sum(cap)} days; left as it is')
                    to = [wks.index(wi) for wi, _ in les]
                for (wi, st), j in zip(les, to):
                    stay[id(st)] = wks[j]; used[wks[j]] += 1
                    if wks[j] != wi: log.append([g, tr, W[wks[j]]['wk'], st, 'move', W[wi]['wk']])
            for bi, (b, u, sl) in enumerate(BS):          # review copies: after every lesson has its day
                wks = sorted(sl)
                for wi in wks:
                    for j in sl[wi]:
                        st = sts[wi][j]
                        if not st.get('rv'): continue
                        free = lambda x: D[x] - fixed[x] - used[x] > 0
                        k = wks.index(wi)
                        to = wi if free(wi) else next((x for x in wks[k + 1:] if free(x)), None)
                        if to is None: to = next((x for x in reversed(wks[:k]) if free(x)), None)
                        if to is None: log.append([g, tr, W[wi]['wk'], st, 'drop', '']); continue
                        stay[id(st)] = to; used[to] += 1
                        if to != wi: log.append([g, tr, W[to]['wk'], st, 'move', W[wi]['wk']])
            # the weeks' lists: a block's steps in teaching order, review copies that came in after them
            order = {}
            for bi, (b, u, sl) in enumerate(BS):
                seq = [sts[wi][j] for wi in sorted(sl) for j in sl[wi]]
                for wi in range(len(W)):
                    here = [st for st in seq if stay.get(id(st)) == wi]
                    if not here: continue
                    home = [st for st in here if any(st is sts[wi][j] for j in sl.get(wi, []))]
                    first = [st for st in here if st not in home and not st.get('rv') and seq.index(st) < min([seq.index(x) for x in home] or [1e9])]
                    last = [st for st in here if not any(st is x for x in home) and not any(st is x for x in first)]
                    order[(bi, wi)] = first + home + [st for st in last if not st.get('rv')] + [st for st in last if st.get('rv')]
            for wi, w in enumerate(W):
                t = T(w, tr)
                if t is None: continue
                parts = {bi: order[(bi, wi)] for bi in range(len(BS)) if (bi, wi) in order}
                res, done = [], set()

                def exam_block(st):                       # the block a domain exam in this week closes
                    c = [bi for bi, (b, u, sl) in enumerate(BS) if u.get('dom') == st.get('d') and wn(u['a']) <= wn(w['wk']) <= wn(u['z'])]
                    return next((bi for bi in c if BS[bi][1]['z'] == w['wk']), c[0] if c else None)
                for j, st in enumerate(sts[wi]):
                    bi = owned.get((wi, j))
                    if bi is not None:
                        if bi not in done and bi in parts: res += parts[bi]
                        done.add(bi); continue
                    if is_exam(st):
                        eb = exam_block(st)
                        if eb is not None and eb in parts and eb not in done: res += parts[eb]; done.add(eb)
                    res.append(st)
                for bi in sorted(parts):                  # a block with no step in this week before: after the last exam
                    if bi in done: continue
                    at = max([k for k, x in enumerate(res) if is_exam(x)] or [-1]) + 1
                    while at < len(res) and any(res[at] is x for b2 in done for x in parts.get(b2, [])): at += 1
                    res[at:at] = parts[bi]; done.add(bi)
                if [id(x) for x in res] != [id(x) for x in (t.get('st') or [])]: t['st'] = res
                if wi in inblock and D[wi] > 0:
                    sup = max(0, D[wi] - len(t.get('st') or []))
                    if int(t.get('sup') or 0) != sup: t['sup'] = sup


def tidy_checks(P):
    """After the tidy: weeks of a domain block over their days, and weeks with no lesson before the block's last lesson."""
    out = []
    for g in GRADES:
        G = P['grades'][g]; W = G['weeks']
        for tr in TRACKS:
            over = [f'{w["wk"]} ({L.load(T(w, tr))}/{days(P, w["wk"])})' for w in W
                    if T(w, tr) and any(wn(u['a']) <= wn(w['wk']) <= wn(u['z']) for _, u in domain_blocks(G)) and L.load(T(w, tr)) > days(P, w['wk'])]
            if over: out.append(f'{g} {tr}: over their days: ' + ' '.join(over))
            for b, u, sl in block_slots(G, tr):
                has = [wi for wi in sorted(sl) if any(not T(W[wi], tr)['st'][j].get('rv') for j in sl[wi])]
                if not has: continue
                empty = [W[wi]['wk'] for wi in sorted(sl) if wi < has[-1] and wi not in has and days(P, W[wi]['wk']) > 0
                         and not (wi == min(sl) and L.load(T(W[wi], tr)) >= days(P, W[wi]['wk']))]
                if empty: out.append(f'{g} {tr} block {b} ({u.get("dom")}): no lesson in ' + ' '.join(empty))
    return out


# ---------------------------------------------------------------------------------------------------------- 3. units
def unit_rows():
    """[(grade, title, unit it joins, unit it leaves or None)]"""
    return [(g, t, u, None) for g, U in UNIT.items() for u, ts in U.items() for t in ts] + [(g, t, to, fr) for g, t, fr, to in FOLD]


def standard_steps(P, g):
    """The grade's taught lessons on Standard in the domain blocks, in order: [step]."""
    G = P['grades'][g]; out = []
    for b, u, sl in block_slots(G, 'standard'):
        for wi in sorted(sl):
            st = T(G['weeks'][wi], 'standard')['st']
            out += [st[j] for j in sl[wi] if not st[j].get('rv')]
    return out


def patch_iu(doc, P, C, log):
    """intervention_units.json: lesson_unit (grade -> normalized title -> unit), the units' step lists and days."""
    LU = doc['lesson_unit']; UN = doc['units']
    for g, t, to, fr in unit_rows():
        if to not in UN: log.append(f'unit map: {to} is not a unit; {t} left alone'); continue
        k = norm(t)
        if LU.setdefault(g, {}).get(k) != to:
            log.append(f'unit map {g}: {t} -> {to} {UN[to]["name"]}' + (f' (was {LU[g][k]})' if LU[g].get(k) else '')); LU[g][k] = to
        st = next((s for s in standard_steps(P, g) if norm(s.get('n')) == k), None)
        for sl in sorted(C.slugs(g, st)) if st else []:
            if fr and fr in UN and sl in UN[fr].get('steps', []): UN[fr]['steps'].remove(sl)
            if sl not in UN[to].setdefault('steps', []): UN[to]['steps'].append(sl)
    for uid, why in RETIRE.items():
        if uid not in UN: continue
        g = UN[uid]['grade']
        gone = [k for k, v in LU.get(g, {}).items() if v == uid]
        for k in gone: del LU[g][k]
        if UN[uid].get('retired') != why:
            UN[uid]['retired'] = why; log.append(f'unit map: {uid} {UN[uid]["name"]} retired ({len(gone)} lesson keys dropped)')
        for b, ids in (doc.get('site_units') or {}).get(g, {}).items():
            if uid in ids: ids.remove(uid)
    # days = the unit's lessons on Standard (at least 2), as build_intervention_units.py counts them; refreshed for every
    # K-5 unit on the calendar, because the lock took lessons off (a unit with no lesson there keeps its number)
    for uid in sorted(UN):
        g = UN[uid]['grade']
        if g not in GRADES or UN[uid].get('retired'): continue
        n = len({norm(s.get('n')) for s in standard_steps(P, g) if LU.get(g, {}).get(norm(s.get('n'))) == uid})
        if n and UN[uid].get('days') != max(doc.get('days_per_step', 2), n):
            log.append(f'unit map: {uid} days {UN[uid].get("days")} -> {max(doc.get("days_per_step", 2), n)}'); UN[uid]['days'] = max(doc.get('days_per_step', 2), n)


def cu_unit(Cu, uid):
    g, code, num = uid.split('.')
    for dm in Cu['grades'][g]['domains']:
        if dm['code'] != code: continue
        for u in dm['coreUnits']:
            if str(u['num']) == num: return u
    return None


def patch_units_tab(Cu, P, log):
    """The Units tab: each UNIT / FOLD lesson is a step of its unit (moved there from another unit of the grade, or
    added in teaching order)."""
    touched = set()
    for g, t, to, fr in unit_rows():
        tgt = cu_unit(Cu, to)
        if tgt is None: log.append(f'Units tab: no unit {to}; {t} not listed'); continue
        touched.add(to)
        if any(cl_norm(s['title']) == cl_norm(t) for s in tgt['steps']): continue
        S = standard_steps(P, g); pos = {cl_norm(s.get('n')): i for i, s in reversed(list(enumerate(S)))}
        src = next(((u, s) for dm in Cu['grades'][g]['domains'] for u in dm['coreUnits'] for s in u['steps']
                    if u is not tgt and cl_norm(s['title']) == cl_norm(t)), None)
        if src:
            src[0]['steps'].remove(src[1]); step = src[1]; step['num'] = max([int(x['num']) for x in tgt['steps']] or [0]) + 1
            touched.add(next(f'{g}.{dm["code"]}.{u["num"]}' for dm in Cu['grades'][g]['domains'] for u in dm['coreUnits'] if u is src[0]))
            log.append(f'Units tab {g}: {t} moves from {src[0]["name"]} to {tgt["name"]}')
        else:
            st = next((s for s in S if cl_norm(s.get('n')) == cl_norm(t)), None)
            if st is None: log.append(f'Units tab {g}: {t} is not on Standard; not listed'); continue
            pre = 'K.' if g == 'K' else g[1] + '.'
            step = {'num': max([int(x['num']) for x in tgt['steps']] or [0]) + 1, 'title': st['n'], 'ccss': list(st.get('c') or []),
                    'note': (f'{GNAME.get(st["g"], st["g"])} lesson folder, taught in {GNAME[g]} ({MARK}).' if st.get('g') and st['g'] != g else f'Joined this unit ({MARK}).'),
                    'flag': 'native' if any(c.startswith(pre) for c in st.get('c') or []) else 'above'}
            log.append(f'Units tab {g}: {t} joins {tgt["name"]}')
        me = pos.get(cl_norm(t), 1e9)
        at = next((i for i, s in enumerate(tgt['steps']) if pos.get(cl_norm(s['title']), -1) > me), len(tgt['steps']))
        tgt['steps'].insert(at, step)
    for uid, why in RETIRE.items():
        u = cu_unit(Cu, uid)
        if u is not None and u.get('retired') != why: u['retired'] = why; log.append(f'Units tab: {uid} {u["name"]} marked retired')
        touched.add(uid)
    return touched


def patch_unit_map(M, Cu, touched, log):
    """handoff/team/tests/unit_map.json: the touched units' step lists follow the Units tab."""
    by = {x['id']: x for x in M['units']}
    for uid in sorted(touched):
        u, m = cu_unit(Cu, uid), by.get(uid)
        if u is None or m is None: continue
        titles = [s['title'] for s in u['steps']]
        if m.get('step_titles') != titles:
            g = m['grade']; pre = 'K.' if g in ('PK', 'K') else g[1] + '.'
            codes = sorted({c for s in u['steps'] for c in s.get('ccss') or []})
            m['built'] = max(0, int(m.get('built') or 0) + len(titles) - int(m.get('steps') or 0))
            m['steps'] = len(titles); m['step_titles'] = titles
            m['ccss_grade'] = [c for c in codes if c.startswith(pre)]; m['ccss_other'] = [c for c in codes if not c.startswith(pre)]
            log.append(f'unit_map.json: {uid} step list updated ({len(titles)} steps)')
        if uid in RETIRE and m.get('retired') != RETIRE[uid]: m['retired'] = RETIRE[uid]; log.append(f'unit_map.json: {uid} marked retired')


def patch_built_doc(doc):
    """For strands/build_intervention_units.py: the same unit table on a freshly built intervention_units.json."""
    text = open(SITE, encoding='utf-8').read(); D = L.load_site(text)[1]
    patch_iu(doc, D['PACING'], L.Ctx(text, D), [])


# ---------------------------------------------------------------------------------------------------------- run
def exam_weeks(P):
    """{grade: {pacing: [[domain, week]]}} from the calendar's exam steps."""
    return {g: {tr: [[st.get('d'), w['wk']] for w in P['grades'][g]['weeks'] for st in (T(w, tr) or {}).get('st') or [] if is_exam(st)]
                for tr in TRACKS} for g in GRADES}


def site_at(rev):
    return L.load_site(subprocess.run(['git', '-C', ROOT, 'show', rev + ':index.html'], capture_output=True, check=True).stdout.decode('utf-8'))[1]


def main():
    dry = '--dry' in sys.argv
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    text = open(SITE, encoding='utf-8').read()
    m, D = L.load_site(text); C = L.Ctx(text, D)
    snap = json.dumps(D, sort_keys=True); log, moves, notes = [], [], []
    units = '--units' in sys.argv                         # only step 3: the calendar has changed since 13 Dec, so 1 and 2 no longer fit
    if not units: apply_d1(D['PACING'], D.get('DOMAIN_TESTS'), log); tidy(D['PACING'], moves, notes)
    touched = patch_units_tab(D['CURRICULUM'], D['PACING'], log)
    ch = json.dumps(D, sort_keys=True) != snap

    Pj = json.load(open(PJ, encoding='utf-8')); snap2 = json.dumps(Pj, sort_keys=True)
    if not units: apply_d1(Pj, None, []); tidy(Pj, [], [])
    pj = json.dumps(Pj, sort_keys=True) != snap2

    ius = []
    for f in IU_FILES:
        doc = json.load(open(f, encoding='utf-8')); s0 = json.dumps(doc, sort_keys=True); l2 = []
        patch_iu(doc, D['PACING'], C, l2)
        if f == IU_FILES[-1]: log += l2
        ius.append((f, doc, json.dumps(doc, sort_keys=True) != s0))
    M = json.load(open(UMAP, encoding='utf-8')); s0 = json.dumps(M, sort_keys=True)
    patch_unit_map(M, D['CURRICULUM'], touched, log)
    um = json.dumps(M, sort_keys=True) != s0

    for x in log: print(x)
    for g in GRADES:
        for tr in TRACKS:
            R = [r for r in moves if r[0] == g and r[1] == tr]
            if R: print(f'== {GNAME[g]} {tr}: {sum(1 for r in R if r[4] == "move")} moved, {sum(1 for r in R if r[4] == "drop")} review copies dropped')
            for r in R:
                nm = (r[3].get('n') or '') + (' (review copy)' if r[3].get('rv') else '')
                print(f'   {r[2]} {"~ from " + r[5] if r[4] == "move" else "- dropped"}: {nm}')
    for x in notes: print('NOTE', x)
    for x in tidy_checks(D['PACING']): print('CHECK', x)
    if arg('--json'):
        base = site_at(arg('--base')) if arg('--base') else json.loads(snap)
        mid = site_at(arg('--mid')) if arg('--mid') else None
        why = L.patch_pacing(copy.deepcopy(D['PACING']), C, [])
        before, after = L.grid(base['PACING']), L.grid(D['PACING'])
        rows = L.changes(before, after, why)
        lockmv = {(r[0], r[1], r[2], r[3], r[7]) for r in L.changes(before, L.grid(mid['PACING']), why) if r[4] == 'move'} if mid else set()
        lockrm = {(r[0], r[1], r[2], r[3]) for r in L.changes(before, L.grid(mid['PACING']), why) if r[4] == 'remove'} if mid else set()
        for r in rows:
            if r[4] == 'move' and (r[0], r[1], r[2], r[3], r[7]) not in lockmv: r[5] = 'tidy'; r[6] = f'moved from {r[7]} (tidy-up: no week over its days, no empty week in a block)'
            if r[4] == 'remove' and r[5] == 'room' and mid and (r[0], r[1], r[2], r[3]) not in lockrm: r[5] = 'tidy'; r[6] = 'review copy: its week has no free day after the tidy-up'
        xb, xa = exam_weeks(base['PACING']), exam_weeks(D['PACING'])
        for g in GRADES:
            for tr in TRACKS:
                for (d, a), (d2, b) in zip(sorted(xb[g][tr]), sorted(xa[g][tr])):
                    if d == d2 and a != b:
                        nm = next(st['n'] for w in D['PACING']['grades'][g]['weeks'] for st in T(w, tr)['st'] if is_exam(st) and st.get('d') == d)
                        rows.append([g, tr, b, nm, 'move', 'D1', f'the {d} exam moves from {a} to the end of the late {d} block', a])
        rows.sort(key=lambda r: (GRADES.index(r[0]), TRACKS.index(r[1]), r[2], {'remove': 0, 'add': 1, 'move': 2}[r[4]], r[3]))
        json.dump({'before': before, 'after': after, 'rows': rows, 'notes': notes, 'log': log, 'checks': L.checks(D['PACING'], C),
                   'tidy_checks': tidy_checks(D['PACING']), 'exams': {'before': xb, 'after': xa},
                   'units_before': {g: base['PACING']['grades'][g]['units'] for g in GRADES},
                   'units': {g: D['PACING']['grades'][g]['units'] for g in GRADES}}, open(arg('--json'), 'w', encoding='utf-8'), ensure_ascii=False)
    state = lambda b: 'would change' if b and dry else 'patched' if b else 'no change'
    print(f'site: {state(ch)}; pacing.json: {state(pj)}; intervention_units.json: {state(any(x[2] for x in ius))}; unit_map.json: {state(um)}')
    if dry: return
    if ch:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        open(SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    if pj:
        json.dump(Pj, open(PJ, 'w', encoding='utf-8'), ensure_ascii=False)
        import spaced
        json.dump(spaced.build_schedule(PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    for f, doc, c in ius:
        if c:
            with open(f, 'w', encoding='utf-8') as fh:
                json.dump(doc, fh, ensure_ascii=False, separators=(',', ':')); fh.write('\n')
    if um: json.dump(M, open(UMAP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
