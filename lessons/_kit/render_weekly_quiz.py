"""Weekly quizzes (SPED_ELL_DECISIONS.md, "Weekly assessment quizzes"; pilot: Counting and Place Value, both pathways).

One quiz per week: grade level units in three pacings (Standard, Priority, Essential) and every Intervention rung.
6 questions (PK4) or 7 (K to G5), about 10 minutes. Most are on the lessons taught that week in that pacing; 2 or 3 are
spaced review of the same strand (lessons taught about 1, 2 and 4 weeks before).

    python3 render_weekly_quiz.py --plan                 # the week plan only (no items, fast)
    python3 render_weekly_quiz.py --check-only           # items + gate, no PDFs
    python3 render_weekly_quiz.py [--only quiz-cpv-g2-place-value ...]   # render: one JSON per quiz + items.json
    python3 render_weekly_quiz.py --page                 # lessons/tests/quiz-cpv-list/ (the quiz list + index.json)

What it writes (Tim, 4 Dec, "File limit": papers are built in the player, nothing else is committed): one small
awsaj-paper/1 JSON per quiz (<pacing>-wNN.json, handoff/assessment-player/PAPER_ITEM_FORMAT.md) and items.json for the
Google Forms. No HTML, PDF or cut-out: the paper player (lessons/paper/) makes the slides, the key and the printable
paper (Print or Save as PDF) from the JSON. Old HTML, PDF and PNG files in the folder are deleted.

Where the weeks come from
- Grade level: the pacing calendar (index.html PACING, tests/tracks.py). A lesson belongs to the Counting and Place Value
  strand when its owner unit (lessons/intervention/intervention_units.json lesson_unit, supplements -> their test_with
  unit) is a strand unit in strands/units.json. First time on the calendar = the week it is taught. One quiz per calendar
  week that teaches a new strand lesson; it goes in the folder of the unit that owns most of that week's lessons.
- Intervention rungs: there is no rung calendar. The rung's core steps (lessons/intervention/pathways.json, ladder order)
  with a published lesson, 2 new lessons a week (the rung assessment pace). Week 1 = the first 2 lessons, and so on.
- Review (Tim, 4 Dec, "Weekly quiz answers"): 2 or 3 spaced review questions. The first week of a grade's strand reviews
  last year's same strand (the end of the grade below, same pacing); a rung's first week reviews the rung below. PK4
  has no grade below, so its first week has no review.

Where the questions come from: the same item method as the unit and rung assessments (render_unit_test.py,
tests/lesson_items.py): a real lesson problem drawn by the lesson's own picture helper, with new numbers (answers
recomputed and checked). Numbers never equal those of an existing unit or rung assessment question.
Writes only lessons/tests/quiz-cpv-*/ (never an existing assessment, index.json or the Forms manifest).
"""
import os, re, sys, json, time, glob, zlib, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_unit_test as RU
import render_test as RT
import render_sheet2 as R2
import render_html as RH
from tests import tracks as T

OUT = RU.OUT
STRAND = 'counting-place-value'
SNAME = 'Counting and Place Value'
TEAL = '#0F7C7A'
TOTAL = {'PK': 6}                     # questions per quiz; 7 for K to G5
REVIEW_GAPS = (1, 2, 4)               # weeks back: last week, 2 weeks ago, about a month ago
RUNG_PACE = 2                         # new rung lessons a week
VNAME = dict(RU.VNAME, rung='Intervention rung')
LIST_DIR = os.path.join(OUT, 'quiz-cpv-list')


class Les:
    """a lesson on a quiz timeline: the T.Lesson fields plus its owner (pseudo) unit and grade."""
    def __init__(self, L, week, codes, uid, g):
        self.L, self.title, self.week, self.codes, self.uid, self.g, self.published = L, L['title'], week, codes, uid, g, True


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()


def gkey(L):
    return {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))


def strand_units():
    return [u for u in RU.units_list() if u['strand_slug'] == STRAND]


_LU = None


def owner(g, title):
    """the strand unit that owns a calendar lesson, or None (another strand)."""
    global _LU
    if _LU is None: _LU = json.load(open(os.path.join(RT.SITE, 'intervention', 'intervention_units.json'), encoding='utf-8'))['lesson_unit']
    u = (_LU.get(g) or {}).get(norm(title))
    if not u: return None
    u = (T.unit_map().get(u) or {}).get('test_with') or u
    return u if u in {x['unit'] for x in strand_units()} else None


def published(L):
    return os.path.isfile(os.path.join(RT.SITE, T.lesson_slug(L), 'index.html'))


# ------------------------------------------------------------------ week plans
def grade_timeline(g, tr):
    """[Les] of one grade and pacing, in calendar order (first time taught), strand lessons only."""
    out, seen = [], set()
    for wk, st in T._week_entries(g, tr):
        if st.get('f') in ('exam', 'map') or (st.get('g') and st.get('g') != g): continue
        uid = owner(g, st.get('n'))
        if not uid: continue
        n = T.norm(st['n'])
        if n in seen: continue
        L = T.defs().get((g, n))
        if not L or L.get('enrichment') or not published(L): continue
        seen.add(n)
        codes = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
        codes += [c for c in st.get('c') or [] if c not in codes]
        out.append(Les(L, wk, codes, uid, g))
    return out


def unit_pseudo(uid):
    """quiz folder of a grade level unit: registered as a pseudo unit (render_unit_test.EXTRA_UNITS), slug quiz-cpv-..."""
    u = RU.unit_info(uid)
    qid = f'QUIZ.{uid}'
    if qid not in RU.EXTRA_UNITS:
        RU.EXTRA_UNITS[qid] = dict(unit=qid, grade=u['grade'], strand=u['strand'], strand_slug=STRAND, kind='quiz', kind_title='Weekly quiz',
                                   name=u['name'], code=uid, slug='quiz-cpv-' + RT.slug(dict(unit=uid)), ccss=u.get('ccss') or [],
                                   weeks=u.get('weeks'), of=uid)
    return qid


def _lessons():
    import lessons as LS
    return {L['id']: L for L in LS.LESSONS}


def rung_pseudo(r):
    g = r['grade']
    qid = f'QUIZ.RUNG.{STRAND}.{g}'
    if qid not in RU.EXTRA_UNITS:
        RU.EXTRA_UNITS[qid] = dict(unit=qid, grade=g, strand=SNAME, strand_slug=STRAND, kind='quiz', kind_title='Weekly quiz',
                                   name=f'{SNAME}, {RU.GNAME[g]} rung', code=f'Intervention rung {g}', slug=f'quiz-cpv-rung-{g.lower()}',
                                   ccss=[], weeks='', of=f'RUNG.{STRAND}.{g}')
    return qid


def rung_timeline(r, LID, CM):
    """[Les] of one rung: its core steps in ladder order with a published lesson of the rung's grade, 2 a week."""
    g = r['grade']; qid = rung_pseudo(r)
    out, seen, left = [], set(), []
    for st in r['steps']:
        if st.get('kind') != 'core': continue
        for lid in st.get('lessons') or []:
            if lid in seen: continue
            L = LID.get(lid)
            why = None if L else 'no lesson def'
            if L and L.get('enrichment'): why = 'enrichment'
            elif L and gkey(L) != g: why = f'a {gkey(L)} lesson'
            elif L and not published(L): why = 'not published'
            if why: left.append((lid, why)); continue
            seen.add(lid)
            codes = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
            codes += [c for c in re.split(r'[,;]\s*', st.get('ccss') or '') if c and c not in codes]
            codes += [c for c in CM.get(lid, []) if c not in codes]           # the pacing calendar's codes for the lesson
            out.append(Les(L, len(out) // RUNG_PACE + 1, codes, qid, g))
    return out, left


def plans():
    """[quiz set]: {qid, slug, kind, grade, versions: {version: {weeks: {wk: [Les]}, timeline: [Les], prior: [Les]}}}"""
    RU.load_lessons()
    sets, CM = {}, {}
    GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
    last_year = {}                                  # pacing -> the grade below's strand timeline (first-week review)
    for g in GR:
        this_year = {}
        for tr in RU.VERSIONS:
            tl = grade_timeline(g, tr); this_year[tr] = tl
            for l in tl: CM.setdefault(l.L['id'], []).extend(c for c in l.codes if c not in CM[l.L['id']])
            weeks = {}
            for l in tl: weeks.setdefault(l.week, []).append(l)
            for wk, ls in sorted(weeks.items()):
                cnt = {}
                for l in ls: cnt[l.uid] = cnt.get(l.uid, 0) + 1
                order = [u['unit'] for u in strand_units()]
                def inrange(uid):
                    m = re.findall(r'W(\d+)', RU.unit_info(uid).get('weeks') or '')
                    return bool(m) and int(m[0]) <= wk <= int(m[-1])
                uid = max(cnt, key=lambda u: (cnt[u], inrange(u), -order.index(u)))
                qid = unit_pseudo(uid)
                S = sets.setdefault(qid, dict(qid=qid, kind='unit', grade=g, unit=uid, versions={}))
                V = S['versions'].setdefault(tr, dict(weeks={}, timeline=tl, prior=last_year.get(tr, [])[-6:]))
                V['weeks'][wk] = ls
        last_year = this_year
    P = json.load(open(os.path.join(RT.SITE, 'intervention', 'pathways.json'), encoding='utf-8'))
    s = next(x for x in P['strands'] if x['id'] == STRAND)
    LID = _lessons()
    prev = []
    for r in s['rungs']:
        tl, left = rung_timeline(r, LID, CM)
        if not tl:
            print(f'NO QUIZ  rung {r["grade"]}: no core step with a published {r["grade"]} lesson ({len(left)} left out)', flush=True)
            prev_r = []
            continue
        qid = rung_pseudo(r)
        weeks = {}
        for l in tl: weeks.setdefault(l.week, []).append(l)
        sets[qid] = dict(qid=qid, kind='rung', grade=r['grade'], unit=None, left_out=left,
                         versions={'rung': dict(weeks=weeks, timeline=tl, prior=prev[-6:])})
        prev = tl
    for S in sets.values():                         # a thin week (too few problems for most of a quiz) joins the week before
        for tr, V in S['versions'].items():
            need = 4
            ws = sorted(V['weeks'])
            V['merged'] = {}
            for i, wk in enumerate(ws):
                if wk not in V['weeks'] or len(V['weeks']) < 2: continue
                ls = [l for l in V['weeks'][wk] if usable(l)]
                if sum(len({sig(v[1]) for v in variants(l)}) for l in ls) >= need: continue
                prev = [w for w in sorted(V['weeks']) if w < wk]
                nxt = [w for w in sorted(V['weeks']) if w > wk]
                into = prev[-1] if prev else nxt[0]
                V['weeks'][into] = V['weeks'][into] + V['weeks'].pop(wk)
                V['merged'][into] = V['merged'].get(into, []) + [wk]
                print(f'MERGED  {RU.slug(S["qid"])} {tr} W{wk:02d} into W{into:02d} (too few problems for a quiz of its own)', flush=True)
    for u in strand_units():
        if f'QUIZ.{u["unit"]}' not in sets:
            print(f'NO QUIZ  {u["unit"]} {u["name"]}: no lesson of its own on any pacing calendar', flush=True)
    return list(sets.values())


# ------------------------------------------------------------------ choosing the questions
_USED = {}            # (quiz set, version, lesson id) -> how many questions this lesson already gave (the next one is new)
_EXIST = None


def existing_items():
    """the visible text of every existing assessment question of the strand (unit, rung and strand assessments)."""
    global _EXIST
    if _EXIST is None:
        _EXIST = {'sig': set(), 'src': set()}
        for p in glob.glob(os.path.join(OUT, '*', 'items.json')):
            if os.path.basename(os.path.dirname(p)).startswith('quiz-'): continue
            d = json.load(open(p, encoding='utf-8'))
            def walk(o):
                if isinstance(o, dict):
                    if 'id' in o and 'prompt' in o:
                        sl = o.get('source_lesson')
                        if isinstance(sl, dict) and sl.get('id'): _EXIST['src'].add((sl['id'], sl.get('problem')))
                        _EXIST['sig'].add(sig2(o.get('prompt'), o.get('answer_full') or o.get('answer'), o.get('answer_line')))
                    for v in o.values(): walk(v)
                elif isinstance(o, list):
                    for v in o: walk(v)
            walk(d)
    return _EXIST


def variants(l):
    """every (P, d, info) this lesson can give, the best first: each problem's A numbers, then each problem's B numbers."""
    RU.SALT = 'quiz|'
    cands = RU.lesson_candidates(l, l.uid)
    out = [(x[1], x[2][0], x[2][1]) for x in cands] + [((x[4] if len(x) > 4 else x[1]), x[3][0], x[3][1]) for x in cands]
    num = [v for v in out if v[2]['how'] == 'numbers']
    return num + [v for v in out if v[2]['how'] != 'numbers']


def usable(l):
    return bool(RU.item_codes(l, l.g, l.uid)) and bool(variants(l))


def sig2(prompt, ans, line):
    return '|'.join(re.sub(r'\s+', ' ', RU.plain(x)).strip().lower() for x in (prompt, ans, line))


def isig(d):
    """what an existing assessment question shows in its items.json: prompt, full answer, answer line."""
    return sig2(d.get('prompt'), RU.plain(d.get('a')), RU.answer_line(d.get('work')))


def sig(d):
    return re.sub(r'\s+', ' ', ' '.join(str(d.get(k) or '') for k in ('prompt', 'work', 'svg')))


def take(S, tr, l, in_quiz):
    """the next unused variant of lesson l for this quiz set and version, not already in the quiz."""
    vs = variants(l)
    if not vs: return None
    k = (S['qid'], tr, l.L['id'])
    n0 = _USED.get(k, 0)
    for allow in (False, True):                     # a question the same as an existing assessment one only when nothing else is left
        for i in range(len(vs)):
            P, d, info = vs[(n0 + i) % len(vs)]
            if sig(d) in in_quiz or (not allow and isig(d) in existing_items()['sig']): continue
            _USED[k] = n0 + i + 1
            return P, d, info
    return None


def review_lessons(V, wk, n):
    """n lessons taught before week wk (same pacing or rung, same strand), nearest to 1, 2 and 4 weeks before."""
    here = {l.L['id'] for l in V['weeks'][wk]}
    tl = [l for l in V['timeline'] if l.week < wk and usable(l) and l.L['id'] not in here]
    pool = tl or [l for l in V['prior'] if usable(l)]
    if not pool: return []
    if not tl:                                      # a first week: the end of last year's strand (grade) or the rung below
        return [(l, 'prior') for l in pool[-n:]][::-1]
    out, used = [], set()
    for gap in REVIEW_GAPS:
        if len(out) >= n: break
        target = wk - gap
        c = [l for l in tl if l.week <= target and l.L['id'] not in used] or [l for l in tl if l.L['id'] not in used]
        if not c: break
        best = max(c, key=lambda l: (l.week if l.week <= target else -l.week, -tl.index(l)))
        # rotate among a week's lessons so each one comes back
        same = [l for l in c if l.week == best.week]
        best = same[(wk + gap) % len(same)]
        out.append((best, gap)); used.add(best.L['id'])
    return out


def build_quiz(S, tr, wk):
    V = S['versions'][tr]
    g = S['grade']
    total = TOTAL.get(g, 7)
    ls = [l for l in V['weeks'][wk] if usable(l)] or V['weeks'][wk]
    nrev = 3 if total >= 7 and len(ls) < 3 else 2
    rev = review_lessons(V, wk, nrev)
    slots = total - len(rev)
    plan = []
    i = 0
    while len(plan) < slots and i < slots * 4:      # this week's lessons in turn
        plan.append(ls[i % len(ls)]); i += 1
    its, seen = [], set()
    def add(l, section, gap):
        got = take(S, tr, l, seen)
        if not got: return False
        P, d, info = got
        seen.add(sig(d))
        it = RU.make_item(l.uid, tr, 'w', len(its) + 1, l, P, d, info, l.g, wk)
        f = f'w{wk:02d}'
        it.update(id=f'{RU.slug(S["qid"])}-{tr}-{f}-{len(its) + 1}', unit=S['qid'], form=f, section=section,
                  review_of=None if section == 'week' else dict(week=l.week, gap='prior' if gap == 'prior' else wk - l.week, lesson=l.L['id']))
        if gap == 'prior': it['review_of'].update({'from': 'rung' if S['kind'] == 'rung' else 'grade', 'grade': l.g})
        ex = existing_items()
        if isig(d) in ex['sig']: it['reuse'] = 'reused: the same question as an existing assessment'; its.append(it); return True
        it['reuse'] = 'same lesson problem as an assessment question, new numbers' if (l.L['id'], P.label) in ex['src'] else 'new: a lesson problem no assessment uses'
        if info['how'] != 'numbers': it['reuse'] = it['reuse'].split(',')[0] + (', as the lesson has it' if 'same' in it['reuse'] else '')
        its.append(it)
        return True
    for l in plan: add(l, 'week', None)
    if len(its) < slots:                             # a lesson ran out of problems: more of the others
        for l in ls * 3:
            if len(its) >= slots: break
            add(l, 'week', None)
    for l, gap in rev: add(l, 'review', gap)
    if len(its) < total:                             # still short: one more review lesson (never more than 3 review)
        more = [x for x in review_lessons(V, wk, 3) if x[0].L['id'] not in {y[0].L['id'] for y in rev}]
        for l, gap in more:
            if len(its) >= total or sum(1 for x in its if x['section'] == 'review') >= 3: break
            add(l, 'review', gap)
    # this week's questions first, in lesson order, then review
    wk_its = sorted([x for x in its if x['section'] == 'week'], key=lambda x: [l.L['id'] for l in ls].index(x['lesson']))
    its = wk_its + [x for x in its if x['section'] == 'review']
    f = f'w{wk:02d}'
    for n, it in enumerate(its, 1):
        it['n'] = n; it['id'] = f'{RU.slug(S["qid"])}-{tr}-{f}-{n}'
        it['read_aloud'] = nice_read(it)
    return its


def nice_read(it):
    """the read-aloud line, as a teacher says it: the question; the child's sentence frame on its own ("Then the child
    says: ..."), never a second "Say:" inside the first; each answer line in order with a pause (…) for each box."""
    ra = str(it.get('read_aloud') or '')
    pr = RU.plain(it.get('prompt'))
    frame = None
    m = re.search(r'\s*Say:\s*[“"](.+?)[”"]\s*$', pr)
    if m: frame, pr = m.group(1), pr[:m.start()].strip()
    rest = re.sub(r'^Say:\s*".*?"(?=\s+[A-Z]|$)', '', ra.strip(), flags=re.S)
    rest = re.sub(r'\s*Read the answer line:\s*".*?"\.?', '', rest, flags=re.S).strip()
    lines = []
    for ln in re.findall(r'<p\b[^>]*class="(?:frame|big)"[^>]*>.*?</p>', str(it.get('work') or ''), flags=re.S):
        if 'class="box' not in ln: continue
        t = RU.plain(re.sub(r'<span class="box[^"]*"[^>]*></span>', ' ___ ', ln))
        t = re.sub(r'\s*_{3}\s*', ' … ', t).strip()
        t = re.sub(r'\s+([.,])', r'\1', t).replace('….', '…').strip()
        lines.append(t if re.search(r'[.?!…]$', t) else t + '.')
    pause = lambda x: re.sub(r'\s+([.,])', r'\1', re.sub(r'\s*_{2,}\s*', ' … ', x)).replace('….', '…').strip()
    out = f'Say: "{pr}"'
    if frame: out += f' Then the child says: "{pause(frame)}"'
    if lines:
        pt = 'Point to the picture.'
        if rest.startswith(pt): out += ' ' + pt; rest = rest[len(pt):].strip()
        out += ' Point to each box as you read: "' + ' '.join(lines) + '"'
    return (out + (' ' + rest if rest else '')).strip()


# ------------------------------------------------------------------ gate
def gate(S, tr, wk, its):
    from tests import lesson_items as LI
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    g = S['grade']; name = f'{RU.slug(S["qid"])} {tr} W{wk:02d}'
    V = S['versions'][tr]
    week_ids = {l.L['id'] for l in V['weeks'][wk]}
    before = ({l.L['id'] for l in V['timeline'] if l.week < wk} | {l.L['id'] for l in V['prior']}) - week_ids
    total = TOTAL.get(g, 7)
    if not 6 <= len(its) <= 8: add('FAIL', name, 'count', f'{len(its)} questions (6 to 8)')
    nw = sum(1 for it in its if it['section'] == 'week'); nr = len(its) - nw
    if nw <= nr: add('FAIL', name, 'balance', f'{nw} on this week, {nr} review: most must be on this week')
    if nr > 3: add('FAIL', name, 'review', f'{nr} review questions (2 or 3)')
    if nr < 2 and before: add('WARN', name, 'review', f'only {nr} review question(s)')
    if not before: add('WARN', name, 'review', 'nothing taught before this week in the strand: no review')
    if len({sig(it) for it in its}) != len(its): add('FAIL', name, 'repeat', 'the same question twice')
    LID = {l.L['id']: l for l in V['timeline'] + V['prior']}
    for it in its:
        w = f'{name} {it["n"]}'
        if it['section'] == 'week' and it['lesson'] not in week_ids: add('FAIL', w, 'alignment', f'{it["lesson"]} not taught this week')
        if it['section'] == 'review' and it['lesson'] not in before: add('FAIL', w, 'alignment', f'{it["lesson"]} not taught before this week')
        l = LID[it['lesson']]
        if not it['ccss']: add('FAIL', w, 'ccss', 'no CCSS code')
        for c in it['ccss']:
            if not RU.CODE_RE.match(c): add('FAIL', w, 'ccss', f'{c} is not a CCSS code')
            if RU.code_g(c) > RU.gnum(g): add('FAIL', w, 'ccss', f'{c} is above {g}')
        P = next((p for p in LI.problems(l.L) if p.label == it['source']), None)
        if P is None: add('FAIL', w, 'source', f'{it["source"]} of {l.L["id"]} not found')
        else:
            e0 = [t for _x, t in LI.equations(LI.filled_text(P.orig))]
            e1 = [t for _x, t in LI.equations(LI.filled_text(it))]
            if e0 != e1: add('FAIL', w, 'answer', f'a number sentence changed truth ({e0} -> {e1})')
        if not str(it.get('a') or '').strip() or not str(it.get('answer') or '').strip(): add('FAIL', w, 'answer', 'no answer')
        if not it.get('read_aloud'): add('FAIL', w, 'read-aloud', 'no read-aloud line')
        txt = ' '.join(RU.plain(it.get(k)) for k in ('prompt', 'work', 'a')) + ' ' + it['read_aloud']
        if '—' in txt or '–' in txt and re.search(r'[A-Za-z] – [A-Za-z]', txt): add('FAIL', w, 'language', 'dash')
        if RU.MONEY_US.search(txt): add('FAIL', w, 'language', 'US money words')
        if RU.BANNED.search(txt): add('FAIL', w, 'language', 'banned word')
        if re.search(r'\b(test|TA|intervention|reteach)\b', txt): add('FAIL', w, 'language', 'a word not for students')
        if not RU.text_ok(it, l.g): add('FAIL', w, 'language', 'text rules (render_unit_test.text_ok)')
        if it['how'].startswith('as in the lesson'): add('WARN', w, 'numbers', 'no number to change: as the lesson has it')
        if isig(it) in existing_items()['sig']: add('WARN', w, 'repeat', 'the same as an existing assessment question (the lesson has no other)')
    return F


# ------------------------------------------------------------------ the paper JSON (awsaj-paper/1), built in the player
def week_label(S, wk):
    return f'Week {wk}' if S['kind'] == 'rung' else f'W{wk:02d}'


def gap_words(it):
    r = it.get('review_of') or {}
    gp = r.get('gap')
    if gp == 'prior': return 'review from last year' if r.get('from') == 'grade' else 'review from the rung below'
    return 'last week' if gp == 1 else 'about a month ago' if gp in (4, 5) else f'{gp} weeks ago'


NUM_RE = re.compile(r'\d{1,3}(,\d{3})+|\d+')


def box_answers(it):
    """each answer box's answer, in order (the same reading as the paper's own key and the Form)."""
    w = str(it.get('work') or '')
    nbox = len(re.findall(r'<span class="box', w))
    if not nbox: return []
    ann = R2.annotate_answers({k: it.get(k) for k in ('prompt', 'work', 'a') if it.get(k) is not None})
    an = re.findall(r'data-an="([^"]*)"', str(ann.get('work') or ''))
    wtxt = RU.plain(w)
    if wtxt.count('___') == nbox:                   # read each blank off the answer text by the frame
        pat = r'\s*'.join(re.escape(x) for x in re.split(r'\s+', wtxt.strip())).replace(re.escape('___'), r'(.+?)')
        for src in (RU.plain(it.get('a')), str(it.get('answer') or '')):
            m = re.search('^' + pat + r'(?=$|[.;,·(]|\s)', src) or re.search(pat + r'(?=$|[.;,·(]|\s)', src)
            if m and all(x.strip() for x in m.groups()):
                an = [x.strip() for x in m.groups()]; break
    if len(an) != nbox and nbox == 1 and it.get('answer'): an = [str(it['answer']).strip()]
    if len(an) != nbox:
        parts = [x.strip() for x in str(it.get('form_answer') or '').split(';')]
        an = parts if len(parts) == nbox and all(parts) else [''] * nbox
    an = [H.unescape(x) for x in an]
    # a number in a box must be a whole number of the answer text (never a piece of 8,550): else the key gives the note only
    full = ' '.join([RU.plain(it.get('a')), str(it.get('answer') or ''), str(it.get('form_answer') or '')])
    toks = set(re.findall(r'(?<![\d,])\d{1,3}(?:,\d{3})+(?![\d])|(?<![\d,])\d+(?![\d,])|(?<![\d,])\d+(?=,\s)', full))
    if any(NUM_RE.fullmatch(x) and x not in toks for x in an): an = [''] * nbox
    return an


def paper_work(it):
    """the answer area as the paper prints it, for the player: answer lines (p.frame / p.big) with each box marked by its
    number of digit spaces only (data-n; 0 = a box for a word or a sign), words to circle in place (span.pick), choices
    to circle (p.choices span.ch), write lines (div.wline) and drawings (div.vis svg). No answer is in it."""
    w = str(it.get('work') or '')
    if not w.strip(): return '', []
    an = box_answers(it)
    k = iter(range(len(an)))
    def box(m):
        x = an[next(k)]
        n = len(x.replace(',', '')) if NUM_RE.fullmatch(x) and len(x.replace(',', '')) <= 9 else 0
        return f'<span class="box" data-n="{n}"></span>'
    w = re.sub(r'<span class="box[^"]*"[^>]*></span>', box, w)
    # an inline bordered word (the lessons' "900 / 1,000" to circle) is a word to circle in place, like span.pick
    w = re.sub(r'<span style="display:inline-block;border:[^"]*">', '<span class="pick">', w)
    w = re.sub(r'\s(?:style|data-aw|data-an)="[^"]*"', '', w)
    return w, an


def item_json(it, S):
    """one question in the paper player's generic shape (PAPER_ITEM_FORMAT.md); KEY fields are only shown in the key."""
    t = teacher_item(it, S)
    ch = list(it.get('choices') or [])
    work, an = paper_work(it)
    pa = str(it['answer'])
    o = dict(id=it['id'], n=it['n'], prompt=RU.plain(it['prompt']), svg=it.get('svg') or '', ccss=it['ccss'],
             kind='circle' if ch else ('number' if NUM_RE.fullmatch(pa) else 'text'), choices=ch, work=work,
             answer_line=RU.answer_line(it.get('work')) or '', read_aloud=it['read_aloud'],
             source_lesson=dict(title=it['lesson_title'], url=f'/lessons/{it["lesson_slug"]}/', problem=it['source']),
             teacher=dict(introduce=('This week: ' if it['section'] == 'week' else 'Review (' + gap_words(it) + '): ') + it['lesson_title'] + '.',
                          say=it['read_aloud'], if_stuck='Read the question again. "Show me with your finger." Then move on. '
                          + t['if_few_miss'] + ' ' + t['if_most_miss']),
             nowrite=dict(mode='point' if ch or 'class="pick"' in work else 'say'),
             # KEY (never in the student view)
             answer=pa, paper_answer=pa, answer_full=it['answer_full'] or pa, accept=it['form_accept'])
    if an: o['box_answers'] = an
    if len(an) >= 2 and all(an):                    # Show steps: one box at a time, in the paper's order (no made-up working)
        labels = []
        for line in re.findall(r'<p\b.*?</p>', str(it.get('work') or ''), flags=re.S):
            segs = RU.plain(line).split('___')
            for i in range(len(segs) - 1):
                after = re.split(r'\s+and\s+|[.;:]\s|,\s|[.;:]$', segs[i + 1])[0].strip()
                before = re.split(r'[.;:]\s|,\s|\s+and\s+', segs[i])[-1].strip().rstrip(' =')
                lab = after if re.match(r'^[A-Za-z]', after) else before
                labels.append(lab if re.search(r'[A-Za-z0-9]', lab) and not re.fullmatch(r'[\d,]+', lab) else '')
        st = [dict(do=(labels[i] if i < len(labels) and labels[i] else f'Box {i + 1}')[:40], change=a) for i, a in enumerate(an)]
        st.append(dict(do='The answer', change=pa))
        o['steps'] = st
    if 'class="pick"' in work:                      # the right word(s) to circle
        picks = [RU.plain(x) for x in re.findall(r'<span class="pick">(.*?)</span>', work)]
        low = ' ' + RU.plain(it.get('a') or pa).lower() + ' '
        right = [i for i, x in enumerate(picks) if re.search(r'(?<![a-z])' + re.escape(x.lower()) + r'(?![a-z])', low)]
        if right: o['pick_answers'] = right
    return o


def paper_json(S, tr, wk, its):
    u = RU.unit_info(S['qid']); g = u['grade']
    nw = sum(1 for it in its if it['section'] == 'week')
    young = g in RU.READ_ALOUD
    groups = {}
    for it in its: groups.setdefault((it['section'], it['lesson']), []).append(it)
    nxt = []
    for (sec, _l), grp in groups.items():
        t = teacher_item(grp[0], S)
        nxt.append(f'Questions {", ".join(str(x["n"]) for x in grp)} ({"this week" if sec == "week" else "review"}): '
                   f'a few miss it: {t["if_few_miss"]} Most miss it: {t["if_most_miss"]}')
    sec = [dict(title='This week', color=TEAL, items=[item_json(it, S) for it in its if it['section'] == 'week']),
           dict(title='Review', color='#0b5755', items=[item_json(it, S) for it in its if it['section'] == 'review'])]
    return {'format': 'awsaj-paper/1',
            'about': 'A weekly quiz. The paper player (lessons/paper/) makes the slides, the key and the printable paper from this '
                     'file. Built by lessons/_kit/render_weekly_quiz.py; blank items and keys only, no student data.',
            'paper': dict(kind='weekly-quiz', title=f'Weekly quiz: {u["name"]}', subtitle=f'{VNAME[tr]} · {week_label(S, wk)}',
                          grade=g, unit=u.get('code', ''), pacing=VNAME[tr], week=week_label(S, wk), color=TEAL,
                          minutes=round(len(its) * RU.MIN_PER_ITEM[g] * 1.4), read_aloud_all=young,
                          lessons=[l.title for l in S['versions'][tr]['weeks'][wk]],
                          teacher=dict(
                              launch=['Say: "Today is our weekly quiz. It is short. It shows me what you know."',
                                      f'Say: "Questions 1 to {nw} are about this week. The last questions are review."',
                                      'Say: "I read every question. Listen. Look at the picture."' if young
                                      else 'Say: "Put up your hand. I can read a question to you."',
                                      'Say: "You can point, say or write your answer. Do your best."'],
                              routine=[('Read every question aloud' if young else 'Read a question aloud when a student asks')
                                       + ', one at a time. Point to the picture. Do not read out numbers that are only in the picture.',
                                       'No timer, no calculator. Give it on the last day of the week.'],
                              access='Point, say or write: every answer counts. Write down what the student shows; do not help with the math.',
                              going_over='After the quiz: go over each question with Show steps, then Show answer.',
                              next=['Mark with the key: 1 point per question. Score this week out of '
                                    f'{nw} and review out of {len(its) - nw}.',
                                    'Enter the answers in the Google Form (Teacher entered paper copy), first names or class numbers only.'] + nxt)),
            'sections': [x for x in sec if x['items']]}


def build_files(S, tr, wk, its):
    """<pacing>-wNN.json in the quiz's folder (nothing else: no HTML, PDF or cut-out)."""
    d = os.path.join(OUT, RU.slug(S['qid'])); os.makedirs(d, exist_ok=True)
    f = f'{tr}-w{wk:02d}'
    json.dump(paper_json(S, tr, wk, its), open(os.path.join(d, f + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return f + '.json'


def clean_folder(sl):
    """delete the old HTML, PDF and cut-out PNG files of a quiz folder (papers are built in the player)."""
    d = os.path.join(OUT, sl); n = 0
    for p in glob.glob(os.path.join(d, '*.html')) + glob.glob(os.path.join(d, '*.pdf')) + glob.glob(os.path.join(d, 'paper', '*.png')):
        os.remove(p); n += 1
    if os.path.isdir(os.path.join(d, 'paper')) and not os.listdir(os.path.join(d, 'paper')): os.rmdir(os.path.join(d, 'paper'))
    return n


def items_json(S, built):
    u = RU.unit_info(S['qid'])
    sl = RU.slug(S['qid'])
    out = dict(about='Weekly quiz items for the Forms generator (one Google Form per quiz): blank items and keys only, no student '
                     'data. One quiz per week of the unit or rung, in each pacing. Every item has section ("week" or "review") and '
                     'review_of. The paper, its key and the slides are built by the paper player from each form\'s JSON (paper). '
                     'Built by lessons/_kit/render_weekly_quiz.py.',
               kind='quiz', quiz_of=S['kind'], unit=u.get('of'), name=u['name'], grade=u['grade'], strand=SNAME, strand_slug=STRAND, slug=sl,
               ways=['Student online', 'Teacher entered paper copy', 'Teacher read aloud'],
               normalize=['strip', 'lowercase', 'collapse_spaces', 'remove_commas_in_numbers', 'unicode_fractions',
                          'units_long_or_short', 'money_QR_either_side'], versions={})
    if S.get('left_out'): out['left_out'] = [dict(lesson=a, why=b) for a, b in S['left_out']]
    for tr, W in built.items():
        V = S['versions'][tr]
        v = dict(name=VNAME[tr], lessons_per_week=RU.VPACE[tr] if S['kind'] == 'unit' else RUNG_PACE, forms={})
        for wk, (its, js, F) in sorted(W.items()):
            fk = f'w{wk:02d}'
            # paper: the quiz's own JSON; the paper player prints the paper and the key from it (no PDF is committed)
            v['forms'][fk] = dict(name=f'Weekly quiz {week_label(S, wk)}', week=wk, paper=f'{sl}/{js}', key=f'{sl}/{js}',
                                  player=f'lessons/paper/?src=lessons/tests/{sl}/{js}', minutes=round(len(its) * RU.MIN_PER_ITEM[u['grade']] * 1.4),
                                  lessons=[dict(id=l.L['id'], title=l.title) for l in V['weeks'][wk]],
                                  gate=dict(fail=sum(f['level'] == 'FAIL' for f in F), warn=sum(f['level'] == 'WARN' for f in F), findings=F),
                                  items=[dict(id=it['id'], n=it['n'], section=it['section'], review_of=it['review_of'], ccss=it['ccss'],
                                              prompt=RU.plain(it['prompt']), form_prompt=it['form_prompt'], form=it['form_how'] or 'as on paper',
                                              kind=it['form_kind'], choices=it['choices'], answer=it['form_answer'], accept=it['form_accept'],
                                              paper_answer=it['answer'], answer_full=it['answer_full'], points=1,
                                              help=it['read_aloud'], read_aloud=it['read_aloud'], model_boxes=it['model_boxes'],
                                              answer_line=RU.answer_line(it.get('work')), scoring=it.get('scoring', 'auto'),
                                              picture=bool(RU.picture_svg(it)), image=None,   # no cut-out: the Form picture comes from the player
                                              source_lesson=dict(id=it['lesson'], title=it['lesson_title'], url=f'/lessons/{it["lesson_slug"]}/',
                                                                 problem=it['source'], helper=it['helper']),
                                              how=it['how'], reuse=it['reuse'], numbers_changed=it['mapping'])
                                         for it in its])
        out['versions'][tr] = v
    for v in out['versions'].values():             # a "choice" whose answer is several of its choices (order them, pick 2)
        for f in v['forms'].values():
            for x in f['items']:
                if x['kind'] != 'choice': continue
                n = lambda t: re.sub(r'\s+', ' ', str(t)).strip().lower()
                if any(n(a) in [n(c) for c in x['choices']] for a in x['accept']): continue
                parts = [p for p in re.split(r',\s+(?=\d)|\s+and\s+|;\s*', str(x['answer'])) if p.strip()]
                if len(parts) >= 2 and all(n(p) in [n(c) for c in x['choices']] for p in parts):
                    if ' and ' in str(x['answer']) and len(parts) < len(x['choices']):
                        x.update(multi=True, accept=parts, form_prompt=x['form_prompt'] + ' Tick every right answer.')
                    else:                          # put them in order: the student types the list
                        x.update(kind='text', choices=[], form='rephrased',
                                 form_prompt=x['prompt'] + ' ' + ', '.join(x['choices']) + '. Type them in order, with a comma between them.')
    return out


# ------------------------------------------------------------------ run
def teacher_item(it, S):
    """teacher wording for one question, for the player (the same words as the key's teacher page)."""
    t = it['lesson_title']
    if it['section'] == 'week':
        few = f'Reteach {t} in a small group next week (Group view; the instructional assistant can lead it).'
        most = f'Teach {t} again to the whole class (its I Do and We Do) before new lessons.'
    else:
        r = it.get('review_of') or {}
        pre = 'from last year' if r.get('from') == 'grade' else 'preskill from the rung below' if r.get('gap') == 'prior' else 'taught earlier'
        few = f'A short warm-up on {t} ({pre}): 1 or 2 of its You Do problems.'
        most = f'Put {t} in the warm-up every day next week.'
    return dict(say=it['read_aloud'], access='The student may point, say or write the answer.', if_few_miss=few, if_most_miss=most,
                lesson_url=f'/lessons/{it["lesson_slug"]}/', lesson_problem=it['source'])


def main(argv):
    if '--page' in argv: return write_page()
    t0 = time.time()
    S_all = plans()
    if '--plan' in argv:
        n = 0
        for S in S_all:
            for tr, V in S['versions'].items():
                print(RU.slug(S['qid']), tr, ' '.join(f'W{w:02d}:{len(ls)}' for w, ls in sorted(V['weeks'].items())))
                n += len(V['weeks'])
        print('quizzes:', n); return 0
    only = argv[argv.index('--only') + 1:] if '--only' in argv else None
    check_only = '--check-only' in argv
    existing_items()
    nfail, nq, gone = 0, 0, 0
    for S in S_all:
        sl = RU.slug(S['qid'])
        if only and sl not in only: continue
        built = {}
        for tr in [v for v in ('standard', 'priority', 'essential', 'rung') if v in S['versions']]:
            V = S['versions'][tr]
            for wk in sorted(V['weeks']):
                its = build_quiz(S, tr, wk)
                F = gate(S, tr, wk, its)
                nf = sum(f['level'] == 'FAIL' for f in F); nfail += nf; nq += 1
                nr = sum(1 for it in its if it['section'] == 'review')
                print(f"{'FAIL' if nf else 'PASS'}  {sl:<38} {tr:<9} {week_label(S, wk):<7} {len(V['weeks'][wk])} lessons, "
                      f"{len(its)} questions ({nr} review)  ({nf} FAIL, {len(F) - nf} WARN)", flush=True)
                for f in F:
                    if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<40} {f['msg']}")
                js = None
                if not check_only and not nf:
                    js = build_files(S, tr, wk, its)
                built.setdefault(tr, {})[wk] = (its, js, F)
        if not check_only:
            d = os.path.join(OUT, sl); os.makedirs(d, exist_ok=True)
            gone += clean_folder(sl)
            json.dump(items_json(S, built), open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{nq} quizzes, {nfail} FAIL, {gone} old HTML/PDF/PNG files deleted, {time.time() - t0:.0f}s')
    return 1 if nfail else 0


def write_page():
    """lessons/tests/quiz-cpv-list/index.html (review page) and index.json (the list, for the assessment strip later)."""
    os.makedirs(LIST_DIR, exist_ok=True)
    rows, idx, stats = [], [], dict(quizzes=0, questions=0, week=0, review=0, reused=0, new=0, as_is=0)
    order = {'PK': 0, 'K': 1, 'G1': 2, 'G2': 3, 'G3': 4, 'G4': 5, 'G5': 6}
    ds = [json.load(open(p, encoding='utf-8')) for p in glob.glob(os.path.join(OUT, 'quiz-cpv-*', 'items.json'))]
    ds.sort(key=lambda d: (d['quiz_of'] == 'rung', order[d['grade']], d['slug']))
    for d in ds:
        for tr, v in d['versions'].items():
            links = []
            for fk, f in v['forms'].items():
                its = f['items']
                stats['quizzes'] += 1; stats['questions'] += len(its)
                for it in its:
                    stats['week' if it['section'] == 'week' else 'review'] += 1
                    if it['reuse'].startswith('same'): stats['reused'] += 1
                    else: stats['new'] += 1
                    if it['how'].startswith('as in'): stats['as_is'] += 1
                # the paper player: Slides (student view), Key slides, and the printable paper and key (Print or Save as PDF)
                pl = f'../../paper/?src=lessons/tests/{f["paper"]}'
                links.append(f'<span class="q"><b>{H.escape(f["name"].replace("Weekly quiz ", ""))}</b> <a href="{pl}">Slides</a>'
                             f'<a href="{pl}&amp;view=key">Key slides</a><a href="{pl}&amp;print=sheet.html" target="_blank" rel="noopener">Print</a>'
                             f'<a href="{pl}&amp;view=key&amp;print=sheet.html" target="_blank" rel="noopener">Print key</a></span>')
                idx.append(dict(kind='quiz', quiz_of=d['quiz_of'], unit=d['unit'], grade=d['grade'], strand=STRAND, version=tr, week=f['week'],
                                label=f['name'], paper=f'lessons/tests/{f["paper"]}', player=f['player'],
                                items_json=f'lessons/tests/{d["slug"]}/items.json', path=f'versions.{tr}.forms.{fk}.items',
                                questions=len(its), lessons=[l['title'] for l in f['lessons']]))
            rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[d["grade"]]}">{d["grade"]}</span></td>'
                        f'<td>{H.escape(d["name"])}<br><span class="muted">{H.escape(d["unit"] or "")}</span></td><td>{H.escape(v["name"])}</td>'
                        f'<td class="files">{" ".join(links)}<br><span class="muted"><a href="../{d["slug"]}/items.json">items.json</a></span></td></tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Weekly Quizzes Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}'
            f'.files .q{{display:inline-block;margin:0 .9em .35em 0;white-space:nowrap}} .files .q a{{display:inline-block;margin-left:.35em;'
            f'padding:.35em .6em;min-height:44px;box-sizing:border-box;line-height:2;border:1px solid #0F7C7A;border-radius:6px;text-decoration:none}}</style></head><body><main>'
            f'<h1>Weekly quizzes: Counting and Place Value (pilot)</h1><p class="sub">One weekly quiz per week of each unit (in each pacing) '
            f'and each Intervention rung. 6 or 7 questions, about 10 minutes: most on that week\'s lessons, 2 or 3 spaced review. '
            f'Each quiz opens in the paper player: Slides, Key slides, and Print (the paper or the key, to print or save as a PDF). '
            f'{stats["quizzes"]} quizzes, {stats["questions"]} questions. Built {time.strftime("%Y-%m-%d")}.</p>'
            f'<div class="wrap"><table><tr><th>Grade</th><th>Unit or rung</th><th>Pacing</th><th>Weekly quizzes</th></tr>{"".join(rows)}</table></div>'
            f'</main></body></html>')
    open(os.path.join(LIST_DIR, 'index.html'), 'w', encoding='utf-8').write(page)
    json.dump(dict(about='Weekly quizzes (pilot, Counting and Place Value). Not read by assess.js yet: see handoff/WEEKLY_QUIZ_PILOT_REPORT.md.',
                   generated=time.strftime('%Y-%m-%d'), counts=stats, quizzes=idx),
              open(os.path.join(LIST_DIR, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(stats)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
