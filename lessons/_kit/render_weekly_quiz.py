"""Weekly quizzes (SPED_ELL_DECISIONS.md, "Weekly assessment quizzes"; pilot: Counting and Place Value, both pathways).

One quiz per week: grade level units in three pacings (Standard, Priority, Essential) and every Intervention rung.
6 questions (PK4) or 7 (K to G5), about 10 minutes. Most are on the lessons taught that week in that pacing; 2 or 3 are
spaced review of the same strand (lessons taught about 1, 2 and 4 weeks before).

    python3 render_weekly_quiz.py --plan                 # the week plan only (no items, fast)
    python3 render_weekly_quiz.py --check-only           # items + gate, no PDFs
    python3 render_weekly_quiz.py [--only quiz-cpv-g2-place-value ...]   # render (one process, one folder at a time)
    python3 render_weekly_quiz.py --page                 # lessons/tests/quiz-cpv-list/ (review page + index.json)
Then the cut-outs:  python3 paper_cutouts.py 8983 quiz-cpv-...   (always name the folders)

Where the weeks come from
- Grade level: the pacing calendar (index.html PACING, tests/tracks.py). A lesson belongs to the Counting and Place Value
  strand when its owner unit (lessons/intervention/intervention_units.json lesson_unit, supplements -> their test_with
  unit) is a strand unit in strands/units.json. First time on the calendar = the week it is taught. One quiz per calendar
  week that teaches a new strand lesson; it goes in the folder of the unit that owns most of that week's lessons.
- Intervention rungs: there is no rung calendar. The rung's core steps (lessons/intervention/pathways.json, ladder order)
  with a published lesson, 2 new lessons a week (the rung assessment pace). Week 1 = the first 2 lessons, and so on.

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
    for g in GR:
        for tr in RU.VERSIONS:
            tl = grade_timeline(g, tr)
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
                V = S['versions'].setdefault(tr, dict(weeks={}, timeline=tl, prior=[]))
                V['weeks'][wk] = ls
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
    if not tl:                                      # a rung's first week: the end of the rung below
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
    return its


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


# ------------------------------------------------------------------ HTML (student paper and key)
CSS_Q = """
.bar.sec-rev { background: #eef6f6; color: #0b5755; border-color: #0F7C7A; }
.title .wk { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #fff; background: #0F7C7A; border-radius: 3mm; padding: 0.3mm 2.5mm; margin-left: 2mm; vertical-align: middle; }
"""


DIGIT_MM = {'PK': 20, 'K': 20, 'G1': 15, 'G2': 15, 'G3': 12, 'G4': 12, 'G5': 12}     # DESIGN_RULES 1: digit space per grade
BOX_RE = re.compile(r'<span class="box(?P<cls>[^"]*)" data-an="(?P<an>[^"]*)" style="(?P<st>[^"]*)"></span>')


def joined_boxes(html, g, key):
    """DESIGN_RULES.md 1 (Option 2): every number answer box becomes one joined box, one digit space per digit
    (grade size, shrinking only to stay on one line), light gray dashed dividers, commas on the dividers; keys show
    the digits in red. A box whose answer is not a whole number (a sign, a word) stays as it is."""
    def rep(m):
        an = H.unescape(m.group('an')).strip()
        if not re.fullmatch(r'\d{1,3}(,\d{3})+|\d+', an): return m.group(0)
        hm = re.search(r'height:(.*)$', m.group('st'))
        h = hm.group(1) if hm else '17mm'
        ds = an.replace(',', '')
        commas = {len(an[:i].replace(',', '')) - 1 for i, c in enumerate(an) if c == ','}
        cells = None
        # the page plan sized this line for the old box: shrink the digit spaces only as needed to stay on that line
        wm = re.search(r'width:max\(([\d.]+)mm', m.group('st'))
        dw = min(DIGIT_MM[g], float(wm.group(1)) / len(ds)) if wm else DIGIT_MM[g]
        dw = max(dw, 0.7 * DIGIT_MM[g])
        cells = ''.join(f'<span class="jd{" cm" if i in commas else ""}" style="width:{100 / len(ds):.3f}%;line-height:{h}">{d if key else ""}</span>'
                        for i, d in enumerate(ds))
        return (f'<span class="box jbox{m.group("cls")}" data-an="{H.escape(an)}" style="height:{h};width:{len(ds) * dw:.1f}mm">{cells}</span>')
    return BOX_RE.sub(rep, html)


JBOX_CSS = """
.box.jbox { display: inline-block; white-space: nowrap; vertical-align: middle; border: 2.5px solid #111; border-radius: 1.6mm; background: #fff;
  box-sizing: border-box; margin: 0 1mm; padding: 0; font-size: 0; }
.jbox .jd { display: inline-block; box-sizing: border-box; height: 100%; border-left: 2px dashed #888; position: relative; vertical-align: top;
  font: 700 22pt Andika, sans-serif; color: #c62828; text-align: center; }
.jbox .jd:first-child { border-left: none; }
.jbox .jd.cm::after { content: ","; position: absolute; right: -0.16em; bottom: -0.15em; font: 700 20pt Andika, sans-serif; color: #111; }
.choices .ch { border: none !important; font-size: calc(26pt * var(--fs, 1) * var(--k, 1)) !important; margin: 0 6mm !important; padding: 0.5mm 3mm !important; }
.choices .ch.kc { border: 3px solid #c62828 !important; border-radius: 50%; }
"""


def week_label(S, wk):
    return f'Week {wk}' if S['kind'] == 'rung' else f'W{wk:02d}'


def build_html(S, tr, wk, its, key=False):
    u = RU.unit_info(S['qid']); g = u['grade']; G_ = RU.GNAME[g]
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{G_}</span>'
    trk = f'<span class="trk" style="background:{RU.VCOLOR[tr]}">{VNAME[tr]}</span><span class="wk">{week_label(S, wk)}</span>'
    title = f'Weekly quiz: {H.escape(u["name"])}'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{TEAL}">{chip}{title}{" · ANSWER KEY" if key else ""}{trk}'
            f'<small>{G_} · {H.escape(u.get("code", ""))} · Awsaj Academy</small></div>')
    foot = f'<span>{G_} · {H.escape(u["name"])} · Weekly quiz · {VNAME[tr]} · {week_label(S, wk)} · Awsaj Academy</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    ra = ('<span class="ra">The teacher reads every question aloud.</span>' if g in RU.READ_ALOUD
          else '<span class="ra">You may ask for any question to be read aloud.</span>')
    blk(f'<div class="scorestrip"><span class="sc"><b>Score</b> <span class="sbox"></span>/ {len(its)}</span>{ra}</div>')
    for sec, label, hint, cls in (('week', 'This week', 'Show what you learned.', 'sec-new'), ('review', 'Review', 'Do you remember?', 'sec-new sec-rev')):
        idx = [i for i, it in enumerate(its) if it['section'] == sec]
        if not idx: continue
        cells = [RU.cell(its[i], i + 1, i, key) for i in idx]
        rs = RT.rows_of(cells, G_)
        bar = f'<div class="bar {cls}">{label}<span class="hint">{hint}</span></div>'
        blk(bar + rs[0], grow=True)
        for r in rs[1:]: blk(r, grow=True)
    pk = g == 'PK'
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + (R2.PK_CSS if pk else '') + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + RU.CSS3 + CSS_Q + JBOX_CSS
    body = f'pk fillg {R2.GRADE_SCALE["PK4"]}' if pk else RT._grade_body(g)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{body}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{joined_boxes("".join(blocks), g, key)}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def gap_words(it):
    r = it.get('review_of') or {}
    gp = r.get('gap')
    if gp == 'prior': return 'review from the rung below'
    return 'last week' if gp == 1 else 'about a month ago' if gp in (4, 5) else f'{gp} weeks ago'


def notes_html(S, tr, wk, its):
    u = RU.unit_info(S['qid']); g = u['grade']
    V = S['versions'][tr]
    rows = []
    for it in its:
        acc = ' · '.join(H.escape(a) for a in it['accept'])
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["lesson_title"])}</a>'
        when = ('This week' if it['section'] == 'week' else 'Review from the rung below' if it['review_of']['gap'] == 'prior' else
                f'Review ({gap_words(it)}): taught {"week " + str(it["review_of"]["week"]) if S["kind"] == "rung" else "W%02d" % it["review_of"]["week"]}')
        rows.append(f'<tr><td class="n">{it["n"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                    f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td>'
                    f'<td>{link}<br><span style="color:#555">{when} · {H.escape(it["source"])}</span></td>'
                    f'<td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:30mm">Answer</th><th style="width:36mm">Counts as right</th>'
            '<th style="width:20mm">CCSS</th><th style="width:62mm">Lesson (when it was taught)</th><th>Read-aloud script</th></tr>')
    ls = V['weeks'][wk]
    nw = sum(1 for it in its if it['section'] == 'week')
    pace = (f'{VNAME[tr]} ({RU.VPACE[tr]} new lessons a week)' if S['kind'] == 'unit'
            else f'Intervention rung ({RUNG_PACE} new lessons a week)')
    lead = (f'<p class="lead"><b>Weekly quiz</b>, {pace}, {week_label(S, wk)}. Questions 1 to {nw} check this week\'s lessons: '
            f'{H.escape("; ".join(l.title for l in ls))}. The other {len(its) - nw} are spaced review of earlier lessons in the '
            f'{SNAME} strand. About {round(len(its) * RU.MIN_PER_ITEM[g] * 1.4)} minutes. Give it on the last day of the week. '
            f'No timer, no calculator.</p>'
            f'<ul class="rules"><li><b>Three ways to take it</b> (one Google Form): <b>Student online</b>; <b>Teacher entered paper copy</b> '
            f'(you type the student\'s answers from this paper); <b>Teacher read aloud</b> (read each question from the script below and '
            f'enter the student\'s answer). The instructional assistant can give it to a small group the same way.</li>'
            f'<li>{"Read every question aloud. " if g in RU.READ_ALOUD else "Read any question aloud when a student asks. "}Point to the pictures; '
            f'do not read out numbers that are only in a picture. The student may point, say or write the answer.</li>'
            f'<li><b>Score:</b> 1 point per question. Look at this week and review apart: a missed question on this week means '
            f'reteach that lesson\'s idea next week; a missed review question means a short warm-up on that lesson.</li></ul>')
    title = f'Weekly quiz: {H.escape(u["name"])} · {VNAME[tr]} · {week_label(S, wk)} · Key'
    cols = ''.join(f'<th>{n}</th>' for n in range(1, len(its) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + 1)}</tr>' for _ in range(18))
    rec = (f'<div class="pg"><h1>{title}: class record<small>1 point per question. First names or class numbers only.</small></h1>'
           f'<table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}<th>Score<br>/ {len(its)}</th></tr>{body}</table></div>')
    return (f'<h1>{title}<small>{RU.GNAME[g]} · answers, every accepted form, CCSS, lessons and the read-aloud script</small></h1>'
            f'{lead}<table class="kt">{head}{"".join(rows)}</table>{teacher_page(S, tr, wk, its)}{rec}')


TP_CSS = ('<style>.tp h4 { font: 700 10pt Lexend, sans-serif; color: #0F7C7A; margin: 2.5mm 0 0.8mm; } .tp p, .tp li { font-size: 9.5pt; margin: 0.4mm 0; } '
          '.tp ul, .tp ol { margin: 0 0 0 5mm; padding: 0; } .tp .cols { display: flex; gap: 8mm; } .tp .cols > div { flex: 1; } '
          'table.nx { width: 100%; border-collapse: collapse; font-size: 9pt; margin-top: 1mm; } table.nx th { background: #0F7C7A; color: #fff; '
          'font: 700 8.5pt Lexend, sans-serif; text-align: left; padding: 1mm 1.5mm; } table.nx td { border-bottom: 0.8px solid #c9d3de; padding: 1mm 1.5mm; vertical-align: top; } '
          'table.nx tr { break-inside: avoid; }</style>')


def teacher_page(S, tr, wk, its):
    """the teacher wording page (the lessons' guide format: short headed sections, lines to say in quotes)."""
    g = S['grade']
    nw = sum(1 for it in its if it['section'] == 'week')
    young = g in RU.READ_ALOUD
    launch = ['“Today is our weekly quiz.”', '“It is short. It is not for a grade. It shows me what you know.”',
              f'“Questions 1 to {nw} are about this week. The last questions are review.”',
              ('“I read every question. Listen. Look at the picture.”' if young else '“Put up your hand. I can read a question to you.”'),
              '“You can point, say or write your answer.”', '“Do your best. Ready? Question 1.”']
    rows, groups = [], {}
    for it in its: groups.setdefault((it['section'], it['lesson']), []).append(it)
    for (sec, _lid), grp in groups.items():
        it = grp[0]
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["lesson_title"])}</a>'
        if sec == 'week':
            one = f'Reteach {link} in a small group next week (Group view; the instructional assistant can lead it).'
            most = f'Teach {link} again to the whole class (its I Do and We Do) before new lessons.'
        else:
            pre = it['review_of'].get('gap') == 'prior'
            one = f'A short warm-up on {link} ({"preskill from the rung below" if pre else "taught earlier"}): 1 or 2 of its You Do problems.'
            most = f'Put {link} in the warm-up every day next week.'
        qs = ', '.join(str(x['n']) for x in grp)
        rows.append(f'<tr><td><b>{qs}</b></td><td>{"This week" if sec == "week" else "Review"}</td><td>{one}</td><td>{most}</td></tr>')
    return (f'<div class="pg tp">{TP_CSS}<h1>Teacher page: how to give this weekly quiz</h1><div class="cols"><div>'
            f'<h4>Before</h4><ul><li>One paper copy per student, or the Google Form.</li><li>Pencils. No calculator. No timer.</li>'
            f'<li>Students who use No-writing access get their cards.</li></ul>'
            f'<h4>Teacher words (launch, 1 minute)</h4><ul>{"".join(f"<li>{x}</li>" for x in launch)}</ul>'
            f'<h4>Reading aloud</h4><p>{"Read every question aloud" if young else "Read a question aloud when a student asks"}, '
            f'one at a time, with the script in the key table (the read-aloud column). Point to the picture. '
            f'Do not read out numbers that are only in the picture. Wait. Then go on.</p>'
            f'</div><div>'
            f'<h4>Point, say or write</h4><p>Every answer counts: the student may point to it, say it or write it. '
            f'Write down what they show. Do not help with the math.</p>'
            f'<h4>Record scores</h4><ol><li>Mark with the key: 1 point per question.</li><li>Write the score: this week out of {nw}, '
            f'review out of {len(its) - nw}.</li><li>Enter the answers in the Google Form (Teacher entered paper copy), so the record keeps '
            f'every week for the graph.</li><li>On paper, use first names or class numbers only.</li></ol>'
            f'<h4>If stuck during the quiz</h4><p>Read the question again. “Show me with your finger.” Then move on.</p>'
            f'</div></div><h4>What to do next</h4><table class="nx"><tr><th style="width:14mm">Questions</th><th style="width:18mm"></th>'
            f'<th>A few students miss it</th><th>Most of the class misses it</th></tr>{"".join(rows)}</table></div>')


def build_files(S, tr, wk, its, fc, report):
    g = S['grade']
    d = os.path.join(OUT, RU.slug(S['qid'])); os.makedirs(d, exist_ok=True)
    f = f'{tr}-w{wk:02d}'
    sh = build_html(S, tr, wk, its); kh = build_html(S, tr, wk, its, key=True)
    pdf = os.path.join(d, f'{f}.pdf'); kpdf = os.path.join(d, f'{f}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, RU.PAGE_CAP[g], pdf, kpdf, fc, 2)
    npdf = os.path.join(d, f'{f}-key-notes.pdf')
    ndoc = RT.render_notes(notes_html(S, tr, wk, its), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{f}-key.pdf'))
    os.replace(os.path.join(d, f'{f}-key-answers.html'), os.path.join(d, f'{f}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{f}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    import check_test_layout as CL
    r = CL.check_one(dict(unit=S['qid'], test=f, pdf=pdf, html=sh, pages=rep['pages'], cap=RU.PAGE_CAP[g], design=2, rep=rep,
                          doc=doc, kdoc=kdoc, items=len(its), grade=RU.GNAME[g], its=its))
    for x in r['findings']:
        if x['rule'] == 'calc' and x['level'] == 'FAIL': x['level'] = 'WARN'; x['msg'] += ' (quiz: WARN)'
    report.append(r)
    del doc, kdoc
    import gc; gc.collect()
    return rep['pages']


def items_json(S, built):
    u = RU.unit_info(S['qid'])
    sl = RU.slug(S['qid'])
    out = dict(about='Weekly quiz items for the Forms generator: blank items and keys only, no student data. One quiz per week of '
                     'the unit or rung, in each pacing. Every item has section ("week" or "review") and review_of. '
                     'Built by lessons/_kit/render_weekly_quiz.py.',
               kind='quiz', quiz_of=S['kind'], unit=u.get('of'), name=u['name'], grade=u['grade'], strand=SNAME, strand_slug=STRAND, slug=sl,
               ways=['Student online', 'Teacher entered paper copy', 'Teacher read aloud'],
               normalize=['strip', 'lowercase', 'collapse_spaces', 'remove_commas_in_numbers', 'unicode_fractions',
                          'units_long_or_short', 'money_QR_either_side'], versions={})
    if S.get('left_out'): out['left_out'] = [dict(lesson=a, why=b) for a, b in S['left_out']]
    for tr, W in built.items():
        V = S['versions'][tr]
        v = dict(name=VNAME[tr], lessons_per_week=RU.VPACE[tr] if S['kind'] == 'unit' else RUNG_PACE, forms={})
        for wk, (its, pages, F) in sorted(W.items()):
            fk = f'w{wk:02d}'
            v['forms'][fk] = dict(name=f'Weekly quiz {week_label(S, wk)}', week=wk, paper=f'{sl}/{tr}-{fk}.pdf', key=f'{sl}/{tr}-{fk}-key.pdf',
                                  pages=pages, minutes=round(len(its) * RU.MIN_PER_ITEM[u['grade']] * 1.4),
                                  lessons=[dict(id=l.L['id'], title=l.title) for l in V['weeks'][wk]],
                                  gate=dict(fail=sum(f['level'] == 'FAIL' for f in F), warn=sum(f['level'] == 'WARN' for f in F), findings=F),
                                  items=[dict(id=it['id'], n=it['n'], section=it['section'], review_of=it['review_of'], ccss=it['ccss'],
                                              prompt=RU.plain(it['prompt']), form_prompt=it['form_prompt'], form=it['form_how'] or 'as on paper',
                                              kind=it['form_kind'], choices=it['choices'], answer=it['form_answer'], accept=it['form_accept'],
                                              paper_answer=it['answer'], answer_full=it['answer_full'], points=1,
                                              help=it['read_aloud'], read_aloud=it['read_aloud'], model_boxes=it['model_boxes'],
                                              answer_line=RU.answer_line(it.get('work')), scoring=it.get('scoring', 'auto'),
                                              picture=bool(RU.picture_svg(it)), image=None,
                                              source_lesson=dict(id=it['lesson'], title=it['lesson_title'], url=f'/lessons/{it["lesson_slug"]}/',
                                                                 problem=it['source'], helper=it['helper']),
                                              how=it['how'], reuse=it['reuse'], numbers_changed=it['mapping'])
                                         for it in its])
        out['versions'][tr] = v
    return out


# ------------------------------------------------------------------ run
def teacher_item(it, S):
    """teacher wording for one question, for the player (the same words as the key's teacher page)."""
    t = it['lesson_title']
    if it['section'] == 'week':
        few = f'Reteach {t} in a small group next week (Group view; the instructional assistant can lead it).'
        most = f'Teach {t} again to the whole class (its I Do and We Do) before new lessons.'
    else:
        pre = (it.get('review_of') or {}).get('gap') == 'prior'
        few = f'A short warm-up on {t} ({"preskill from the rung below" if pre else "taught earlier"}): 1 or 2 of its You Do problems.'
        most = f'Put {t} in the warm-up every day next week.'
    return dict(say=it['read_aloud'], access='The student may point, say or write the answer.', if_few_miss=few, if_most_miss=most,
                lesson_url=f'/lessons/{it["lesson_slug"]}/', lesson_problem=it['source'])


def add_structured(S_all):
    """put each question's paper parts (HTML) and teacher wording into the built items.json, matched by id (answers checked)."""
    bad = n = 0
    for S in S_all:
        p = os.path.join(OUT, RU.slug(S['qid']), 'items.json')
        if not os.path.isfile(p): continue
        d = json.load(open(p, encoding='utf-8'))
        for tr, V in S['versions'].items():
            for wk in sorted(V['weeks']):
                its = {it['id']: it for it in build_quiz(S, tr, wk)}
                f = d['versions'][tr]['forms'].get(f'w{wk:02d}')
                if not f: continue
                for x in f['items']:
                    it = its.get(x['id'])
                    if not it or it['answer'] != x['paper_answer']: bad += 1; continue
                    x['paper'] = dict(prompt_html=it['prompt'], picture_svg=it.get('svg'), work_html=it.get('work'), answer_html=it.get('a'),
                                      wide=it.get('wide'), calc=it.get('calc'))
                    x['teacher'] = teacher_item(it, S); n += 1
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'structured parts on {n} items, {bad} mismatches')
    return 1 if bad else 0


def main(argv):
    if '--page' in argv: return write_page()
    if '--structured' in argv:
        S_all = plans(); existing_items(); return add_structured(S_all)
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
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    existing_items()
    report, nfail, nq = [], 0, 0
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
                pages = None
                if not check_only and not nf:
                    pages = build_files(S, tr, wk, its, fc, report)
                built.setdefault(tr, {})[wk] = (its, pages, F)
        if not check_only:
            d = os.path.join(OUT, sl); os.makedirs(d, exist_ok=True)
            json.dump(items_json(S, built), open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if not check_only:
        import check_test_layout as CL
        print(CL.report_text(report))
        nfail += CL.n_fail(report)
    print(f'{nq} quizzes, {nfail} FAIL, {time.time() - t0:.0f}s')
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
                links.append(f'<a href="../{f["paper"]}">{H.escape(f["name"].replace("Weekly quiz ", ""))}</a><a class="k" href="../{f["key"]}">key</a>')
                idx.append(dict(kind='quiz', quiz_of=d['quiz_of'], unit=d['unit'], grade=d['grade'], strand=STRAND, version=tr, week=f['week'],
                                label=f['name'], paper=f'lessons/tests/{f["paper"]}', key=f'lessons/tests/{f["key"]}',
                                items_json=f'lessons/tests/{d["slug"]}/items.json', path=f'versions.{tr}.forms.{fk}.items',
                                questions=len(its), lessons=[l['title'] for l in f['lessons']]))
            rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[d["grade"]]}">{d["grade"]}</span></td>'
                        f'<td>{H.escape(d["name"])}<br><span class="muted">{H.escape(d["unit"] or "")}</span></td><td>{H.escape(v["name"])}</td>'
                        f'<td class="files">{" ".join(links)}<br><span class="muted"><a href="../{d["slug"]}/items.json">items.json</a></span></td></tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Weekly Quizzes Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}'
            f'a.k{{font-size:.85em;margin-right:.6em}} .files a{{margin-right:.25em}}</style></head><body><main>'
            f'<h1>Weekly quizzes: Counting and Place Value (pilot)</h1><p class="sub">One weekly quiz per week of each unit (in each pacing) '
            f'and each Intervention rung. 6 or 7 questions, about 10 minutes: most on that week\'s lessons, 2 or 3 spaced review. '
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
