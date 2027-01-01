#!/usr/bin/env python3
"""Weekly quizzes from the locked pacing and the new pathway (Tim, 13 Dec; approved look: L8 assess-rebuild mockups 1 and 2).

Two kinds, both built from the one sequence (assess/sequence.json, made by assess/sequence.py from index.html PACING and
lessons/intervention/pathways.json):

1. Grade level, PK to G5, each pacing on its own (Standard, Priority, Essential): one quiz per calendar week that teaches
   at least one new lesson in that pacing (Enrichment block weeks too). "This week": 1 question per new lesson (decision
   3). "Review": 2 questions from lessons the same pacing taught about 1, 2 and 4 weeks before (any domain). Never more
   than 8 questions (a week with more new lessons is spread out). A week whose new lessons give no usable problem joins
   the week before (reported).
2. Pathway review-day quiz: per strand and grade rung, the rung's Short path steps in order (Full path steps only when the
   rung has too few), 3 new lessons a week (pathway pace: 3 new lessons + 1 review day; the quiz is given on review day),
   2 questions per lesson = 6, no review section.

Questions: real lesson You Do / exit ticket problems via render_unit_test.py and tests/lesson_items.py, drawn by the
lesson's own picture helper, new numbers where the problem has numbers to change (own SALT, so not the unit assessment's
numbers), problems already used by unit / domain / rung assessment items avoided where the lesson has others.

    python3 lessons/_kit/assess/sequence.py               # the sequence (first, after a pacing change)
    python3 lessons/_kit/render_weekly_quiz.py --plan     # the week plan only (fast)
    python3 lessons/_kit/render_weekly_quiz.py --check-only            # items + gate, no PDFs
    python3 lessons/_kit/render_weekly_quiz.py quiz-g3-standard:3      # one quiz (folder:week)  or a folder, or nothing = all
    python3 lessons/_kit/render_weekly_quiz.py --from 15 quiz-g1-standard   # the calendar changed from week 15 on (the weeks before stay)
    python3 lessons/_kit/render_weekly_quiz.py --jobs 4                # every folder, 4 processes
    python3 lessons/_kit/render_weekly_quiz.py --check-pdfs            # the 2 PDFs per week the site serves: open, pages, size, gate
    python3 lessons/_kit/render_weekly_quiz.py --page                  # weekly-quizzes.html / .json and WEEKLY_QUIZ_REPORT.md

Output per folder (lessons/tests/quiz-<grade>-<pacing>/ and lessons/tests/quiz-path-<strand>-<grade>/): wNN.html/.pdf
(student), wNN-key.html/.pdf (answers in red on the same pages, then the teacher table), items.json (unit-test Forms
format; the picture is referenced in the wNN.html cell, no PNG cut-outs), gate.json (gate and layout findings).
"""
import os, re, sys, json, time, math, glob, collections, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_unit_test as RU
import render_test as RT
from tests import tracks as T

OUT = RU.OUT
SEQ = os.path.join(B, 'assess', 'sequence.json')
GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
TRS = ('standard', 'priority', 'essential')
PNAME = {'standard': 'Standard', 'priority': 'Priority', 'essential': 'Essential', 'pathway': 'Pathway'}
PCOLOR = {'standard': '#1f5fa8', 'priority': '#a86a00', 'essential': '#2e7d4f', 'pathway': '#7b3fa0'}
STEP_COLOR = '#e0a100'
BLUE = '#1f5fa8'; GRAY = '#5b6b7b'; PURPLE = '#7b3fa0'
TARGET = {'PK': 6}                 # questions per grade-level quiz (K-G5: 7)
CAP_Q = 8
REVIEW_N = 2
REVIEW_GAPS = (1, 2, 4)
PATH_PACE = 3                      # new pathway lessons a week (+ 1 review day: the quiz)
PATH_PER = 2                       # questions per pathway lesson
DNAME = {'CC': 'Counting and cardinality', 'OA': 'Operations and algebraic thinking', 'NBT': 'Number and operations in base ten',
         'NF': 'Fractions', 'MD': 'Measurement and data', 'G': 'Geometry', 'E': 'Enrichment'}
WORD_FIX = [(r'\blots of\b', 'groups of'), (r'\bLots of\b', 'Groups of'), (r'\bhopped\b', 'jumped'), (r'\bhopping\b', 'jumping'),
            (r'\bhops\b', 'jumps'), (r'\bhop\b', 'jump'), (r'\bHops\b', 'Jumps'), (r'\bHop\b', 'Jump'),
            (r'\bpictogram(s?)\b', r'picture graph\1'), (r'\bPictogram(s?)\b', r'Picture graph\1'),
            (r'\bcuboid(s?)\b', r'rectangular prism\1'), (r'\bCuboid(s?)\b', r'Rectangular prism\1')]
NOT_STUDENT = re.compile(r'\b(test|tests|intervention|reteach|TA)\b|\blots of\b|\bhops?\b|—', re.I)
SALT = 'weekly|'

_DEFS = _STRAND = None


def wk(w): return int(str(w)[1:])


def seq():
    return json.load(open(SEQ, encoding='utf-8'))


def defs_by_slug():
    global _DEFS
    if _DEFS is None:
        RU.load_lessons()
        import lessons as LS
        _DEFS = {}
        for L in LS.LESSONS: _DEFS.setdefault(T.lesson_slug(L), L)
    return _DEFS


def strand_of():
    """lesson slug -> pathway strand id (the first strand that lists it as a step)."""
    global _STRAND
    if _STRAND is None:
        _STRAND = {}
        for s in seq()['pathway']:
            for r in s['rungs']:
                for x in r['steps']:
                    _STRAND.setdefault(x['slug'], s['id'])
    return _STRAND


def strand_names():
    return {s['id']: s['name'] for s in seq()['pathway']}


def strand_label(sid, g):
    n = strand_names().get(sid, '')
    if sid == 'fractions-decimals-percentages': return 'Fractions' if g in ('K', 'G1', 'G2', 'G3') else 'Fractions and decimals'
    return n[:1] + n[1:].lower()


def published(slug):
    return os.path.isfile(os.path.join(RT.SITE, slug, 'index.html'))


def make_lesson(slug, week, codes):
    L = defs_by_slug().get(slug)
    if not L or not published(slug): return None
    if L.get('enrichment'): L = {k: v for k, v in L.items() if k != 'enrichment'}
    cs = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
    cs += [c for c in codes if c and c not in cs]
    return T.Lesson(L['title'], week, L, True, cs)


def pseudo(folder, g, sid):
    """one pseudo unit per folder and strand (render_unit_test.EXTRA_UNITS): its grade sets the numbers and codes."""
    uid = f'QUIZ.{folder}.{sid or "x"}'
    if uid not in RU.EXTRA_UNITS:
        RU.EXTRA_UNITS[uid] = dict(unit=uid, grade=g, strand=strand_names().get(sid, ''), kind='quiz', kind_title='Weekly quiz',
                                   name=folder, code=folder, slug=folder, ccss=[], weeks='')
    return uid


class Les:
    """a lesson on a quiz timeline."""
    def __init__(self, l, week, uid, g, slug, extra=None):
        self.l, self.week, self.uid, self.g, self.slug = l, week, uid, g, slug
        self.extra = extra or {}

    @property
    def id(self): return self.l.L['id']


# ------------------------------------------------------------------ plans
def grade_plans(S=None):
    """[folder plan] for the grade level quizzes: {folder, kind, grade, tr, timeline [Les], weeks {wk: [Les]}, block {wk: name}}"""
    S = S or seq()
    out = []
    for g in GR:
        G = S['grades'][g]
        bname = {b['id']: b for b in G['blocks']}
        for tr in TRS:
            folder = f'quiz-{g.lower()}-{tr}'
            seen, tl, weeks, blk, left = set(), [], {}, {}, []
            for w in G['weeks']:
                n = wk(w['wk'])
                for it in w[tr]:
                    s = it.get('slug')
                    if not s or it.get('review') or s in seen: continue
                    seen.add(s)
                    l = make_lesson(s, n, it.get('ccss') or [])
                    if l is None: left.append((s, n, 'no lesson def or not published')); continue
                    sid = strand_of().get(s, '')
                    x = Les(l, n, pseudo(folder, g, sid), g, s, dict(strand=sid, name=it.get('name')))
                    tl.append(x); weeks.setdefault(n, []).append(x)
                b = bname.get(w['block']) or {}
                blk[n] = b
            out.append(dict(folder=folder, kind='grade', grade=g, tr=tr, timeline=tl, weeks=weeks, block=blk, left=left, merged={}, sampled={}))
    return out


def path_plans(S=None):
    """[folder stub] per strand and grade rung; prepare() fills it (the steps' problems are read then)."""
    S = S or seq()
    out = []
    for s in S['pathway']:
        for r in s['rungs']:
            g = r['grade']
            out.append(dict(folder=f'quiz-path-{s["id"]}-{g.lower()}', kind='path', grade=g, tr='pathway', strand=s['id'],
                            strand_name=s['name'], rung=r, timeline=[], weeks={}, left=[], skipped_optional=[], merged={}, sampled={},
                            ready=False))
    return out


def prepare_path(Q):
    g, r, sid, folder = Q['grade'], Q['rung'], Q['strand'], Q['folder']
    core = [x for x in r['steps'] if x.get('short')]           # the Short path, in its order (Tim, 22 Dec)
    opt = [x for x in r['steps'] if not x.get('short')]
    tl, left, seen = [], [], set()
    pos = [0]                                     # place in the taught order: unusable lessons are still taught that week (QC 15 Dec: weeks drifted)
    def add(x):
        if x['slug'] in seen: return
        seen.add(x['slug'])
        codes = [c.strip() for c in re.split(r'[,;]', x.get('ccss') or '') if c.strip()]
        l = make_lesson(x['slug'], 0, codes)
        if l is None: left.append((x['slug'], 'no lesson def or not published')); return
        le = Les(l, 0, pseudo(folder, g, sid), g, x['slug'], dict(strand=sid, critical=x.get('critical'), kind=x['kind']))
        le.pos = pos[0]; pos[0] += 1
        if not usable(le): left.append((x['slug'], 'no problem that makes a quiz item')); return
        tl.append(le)
    for x in core: add(x)
    if len(tl) < PATH_PACE:                       # optional steps only when the rung needs them
        for x in opt:
            if len(tl) >= PATH_PACE: break
            add(x)
    Q['skipped_optional'] = [x['slug'] for x in opt if x['slug'] not in seen]
    Q['left'] = left; Q['timeline'] = tl
    weeks = {}
    for le in tl:
        le.week = le.pos // PATH_PACE + 1
        weeks.setdefault(le.week, []).append(le)
    if weeks:
        last = max(weeks)
        if last - 1 in weeks and len(weeks[last]) == 1:         # a lone last lesson joins the week before
            for le in weeks[last]: le.week = last - 1
            weeks[last - 1] += weeks.pop(last)
            Q['merged'][last - 1] = [last]
    Q['weeks'] = weeks
    return Q


def prepare(Q):
    if Q.get('ready', True) is True and Q.get('_done'): return Q
    if Q['kind'] == 'path': prepare_path(Q)
    else: merge_thin(Q)
    Q['_done'] = True
    return Q


def merge_thin(Q):
    """a grade-level week whose new lessons give no usable problem joins the week before (the first week: the next)."""
    for n in sorted(list(Q['weeks'])):
        if n not in Q['weeks']: continue
        if any(usable(x) for x in Q['weeks'][n]): continue
        ws = sorted(Q['weeks'])
        prev = [w for w in ws if w < n]; nxt = [w for w in ws if w > n]
        if not prev and not nxt: continue
        into = prev[-1] if prev else nxt[0]
        Q['weeks'][into] = sorted(Q['weeks'][into] + Q['weeks'].pop(n), key=lambda x: x.week)
        Q['merged'].setdefault(into, []).append(n)
    return Q


def plans():
    """every folder (not prepared: call prepare(Q) before its weeks are used)."""
    S = seq()
    return grade_plans(S) + path_plans(S)


# ------------------------------------------------------------------ items
_USED = {}
_EXIST = None


def existing():
    """the problems and visible questions of every other assessment (unit, domain, rung, strand, placement)."""
    global _EXIST
    if _EXIST is None:
        _EXIST = {'sig': set(), 'src': set()}
        for p in glob.glob(os.path.join(OUT, '*', 'items.json')):
            if os.path.basename(os.path.dirname(p)).startswith('quiz-'): continue
            try: d = json.load(open(p, encoding='utf-8'))
            except Exception: continue
            stack = [d]
            while stack:
                o = stack.pop()
                if isinstance(o, dict):
                    if 'prompt' in o and 'id' in o:
                        sl = o.get('source_lesson')
                        if isinstance(sl, dict) and sl.get('id'): _EXIST['src'].add((sl['id'], sl.get('problem')))
                        _EXIST['sig'].add(sig2(o.get('prompt'), o.get('answer_full') or o.get('answer'), o.get('answer_line')))
                    stack.extend(o.values())
                elif isinstance(o, list): stack.extend(o)
    return _EXIST


def sig2(prompt, ans, line):
    return '|'.join(re.sub(r'\s+', ' ', RU.plain(x)).strip().lower() for x in (prompt, ans, line))


def isig(d):
    return sig2(d.get('prompt'), RU.plain(d.get('a')), RU.answer_line(d.get('work')))


def sig(d):
    return re.sub(r'\s+', ' ', ' '.join(str(d.get(k) or '') for k in ('prompt', 'work', 'svg')))


def _variant_wrap(orig):
    """lesson_items.variant: when the numbers that avoid the unit assessment's cannot be found, new numbers from another seed."""
    def variant(P, grade, strand, title, form_seed, avoid=()):
        d, i = orig(P, grade, strand, title, form_seed, avoid=avoid)
        if avoid and (d is None or i.get('how') != 'numbers'):
            for av in (list(avoid)[-1:], []):
                d2, i2 = orig(P, grade, strand, title, form_seed ^ 0x5BD1E995, avoid=av)
                if d2 is not None and i2.get('how') == 'numbers': return d2, i2
        return d, i
    variant.wrapped = True
    return variant


def variants(le):
    """every (P, d, info) the lesson gives, best first: numbers changed first, problems no assessment uses first."""
    from tests import lesson_items as LI
    if not getattr(LI.variant, 'wrapped', False): LI.variant = _variant_wrap(LI.variant)
    RU.SALT = SALT
    try: cands = RU.lesson_candidates(le.l, le.uid)
    except Exception as e:
        print(f'    lesson_candidates failed for {le.slug}: {type(e).__name__}: {e}', flush=True); cands = []
    if not RU.item_codes(le.l, le.g, le.uid): return []
    out = [(x[1], x[2][0], x[2][1]) for x in cands] + [((x[4] if len(x) > 4 else x[1]), x[3][0], x[3][1]) for x in cands]
    ex = existing()['src']
    key = lambda v: (v[2]['how'] != 'numbers', (le.id, v[0].label) in ex)
    return sorted(out, key=key)


def usable(le):
    return bool(variants(le))


def take(Q, le, in_quiz):
    vs = variants(le)
    if not vs: return None
    k = (Q['folder'], le.id)
    n0 = _USED.get(k, 0)
    ex = existing()
    for allow in (0, 1, 2):
        for i in range(len(vs)):
            P, d, info = vs[(n0 + i) % len(vs)]
            if sig(d) in in_quiz or isig(d) in in_quiz: continue   # never the same question twice in a quiz (audit 2)
            if allow == 0 and ((le.id, P.label) in ex['src'] or isig(d) in ex['sig']): continue
            if allow == 1 and isig(d) in ex['sig']: continue
            _USED[k] = n0 + i + 1
            return P, d, info
    return None


def us(v):
    for a, b in WORD_FIX: v = re.sub(a, b, v)
    return v


def fix_words(it):
    for key in ('prompt', 'work', 'a', 'svg', 'answer', 'answer_full', 'form_prompt', 'form_answer', 'read_aloud', 'lesson_title'):
        if isinstance(it.get(key), str): it[key] = us(it[key])
    it['accept'] = [re.sub(r'\bhops?\b', 'jumps', a) for a in it.get('accept') or []]
    it['form_accept'] = [re.sub(r'\bhops?\b', 'jumps', a) for a in it.get('form_accept') or []]
    return it


def review_pick(Q, n, k, exclude):
    """k lessons taught before week n in this pacing, nearest 1, 2 and 4 weeks before (rotating)."""
    tl = [x for x in Q['timeline'] if x.week < n and x.id not in exclude and usable(x)]
    if not tl: return []
    gaps = list(REVIEW_GAPS)
    # 2 questions from 3 gaps: always about a month ago, and last week or 2 weeks ago in turn
    order = ([1, 4, 2] if n % 2 else [2, 4, 1])
    out, used = [], set()
    for gap in order + gaps:
        if len(out) >= k: break
        target = n - gap
        c = [x for x in tl if x.id not in used]
        if not c: break
        exact = [x for x in c if x.week == target]
        if exact: pool = exact
        else:
            before = [x for x in c if x.week <= target]
            best = max(before, key=lambda x: x.week).week if before else min(c, key=lambda x: abs(x.week - target)).week
            pool = [x for x in c if x.week == best]
        x = pool[(n + gap) % len(pool)]
        out.append((x, n - x.week)); used.add(x.id)
    return out


def form_answer_ok(it):
    """an online answer cut short or with an empty slot ("(2, 4)," or "8; ; 5") falls back to the full answer (13 Dec)."""
    def broken(x):
        return isinstance(x, str) and (re.search(r'[,;·]\s*$', x.strip()) or any(not y.strip(' ,·') for y in x.split(';')))
    if broken(it.get('form_answer')):
        full = it.get('answer_full') or it.get('answer')
        it['form_answer'] = full
        it['form_accept'] = [full] + [a for a in it.get('form_accept') or [] if not broken(a) and a != full]


def bare_prompt(it):
    """a problem that is only a number sentence ("9 + 2 + 1 =") gets a short prompt on the student page (audit 2)."""
    if RU.plain(it.get('prompt') or '').strip(): return
    w = RU.plain(it.get('work') or '').strip()
    if w and re.fullmatch(r'[\d,./\s+−×÷=<>()_-]+', w) and re.search(r'[+−×÷]', w):
        ops = set(re.findall(r'[+−×÷]', w))
        it['prompt'] = {frozenset('+'): 'Add.', frozenset('−'): 'Subtract.', frozenset('×'): 'Multiply.', frozenset('÷'): 'Divide.'}.get(frozenset(ops), 'Work it out.')


def why_out(le):
    """why a lesson of the week has no question on its quiz, in words for the teacher key."""
    codes = [c for c in le.l.codes if RU.CODE_RE.match(c)]
    if not RU.item_codes(le.l, le.g, le.uid):
        if codes: return f'Its CCSS code ({", ".join(codes[:2])}) is above {gname(le.g)}, so a quiz question would be off grade.'
        return 'It has no CCSS code (CCSS has no standard for it at this grade), so it has no quiz question.'
    return 'None of its lesson problems works as a written quiz question.'


def printed(folder):
    """{week: [(section, lesson id, words and answer, problem label)]} of the quizzes on disk (--keep)."""
    p = os.path.join(OUT, folder, 'items.json')
    if not os.path.isfile(p): return {}
    out = {}
    for v in json.load(open(p, encoding='utf-8'))['versions'].values():
        for f in v['forms'].values():
            out[f['week']] = [(it['section'], it['source_lesson']['id'],
                               sig2(it.get('prompt'), it.get('answer_full') or it.get('answer'), it.get('answer_line')),
                               it['source_lesson'].get('problem')) for it in f['items']]
    return out


def known():
    """(lesson id, words and answer) of every weekly quiz question in the last commit (--from): each was read by a person and has its
    Steps, tools and Show me (_kit/assess_help), so a quiz that moves to another week asks these first."""
    import subprocess
    if not hasattr(known, 'k'):
        known.k = set()
        git = lambda *a: subprocess.run(['git', *a], cwd=OUT, capture_output=True, text=True, check=True).stdout
        for f in git('ls-files', 'quiz-*/items.json').split():
            for v in json.loads(git('show', 'HEAD:./' + f))['versions'].values():
                known.k |= {(it['source_lesson']['id'], sig2(it.get('prompt'), it.get('answer_full') or it.get('answer'), it.get('answer_line')))
                            for F in v['forms'].values() for it in F['items']}
    return known.k


def too_hard(Q, n, it):
    """a question test_swaps.json takes off a paper (above the grade, or not taught yet): never picked as a new review question."""
    import swap_questions as S, fix_test_keys as TK
    if not hasattr(too_hard, 'was'): too_hard.was = {w for (d, _), ps in S.load().items() if not d.startswith('domain-') for w in ps}
    h = build_html(Q, n, [dict(it, n=1, id='x')])
    return any(TK.sig(h[a:z]) in too_hard.was for a, z in TK.cells(h))


def build_quiz(Q, n):
    """the items of one quiz (week n)."""
    g = Q['grade']
    ls = [x for x in Q['weeks'][n] if usable(x)]
    miss = [(x, why_out(x)) for x in Q['weeks'][n] if not usable(x)]
    its, seen = [], set()
    kept = Q['printed'].get(n) if Q.get('printed') else None

    def same(le, section):
        """--keep: the question this quiz already prints for the lesson."""
        i = len(its)                                      # its own place on the page first
        for sec, lid, k, lab in sorted(kept, key=lambda q: kept.index(q) != i):
            if (sec, lid) != (section, le.id) or k in {shown(x)[1] for x in its}: continue
            near = []
            for P, d, info in variants(le):
                it = finish(RU.make_item(le.uid, Q['tr'], f'w{n:02d}', 1, le.l, P, d, info, g, n), le, P, d, info, section, None)
                if shown(it)[1] == k: return P, d, info
                if P.label == lab and re.findall(r'\d+', shown(it)[1]) == re.findall(r'\d+', k): near.append((P, d, info))
            if len(near) == 1: return near[0]             # the same problem with a word corrected after it was printed

    def ready(le):
        """--from: a question of this lesson that a quiz has now, not asked yet on this pacing."""
        keys = Q.setdefault('vk', {})
        if le.id not in keys:
            keys[le.id] = [(shown(finish(RU.make_item(le.uid, Q['tr'], f'w{n:02d}', 1, le.l, P, d, info, g, n), le, P, d, info, 'week', None)), P, d, info)
                           for P, d, info in variants(le)]
        for k, P, d, info in keys[le.id]:
            if k in known() and k not in Q.get('shown', ()) and sig(d) not in seen and isig(d) not in seen and 'V|' + k[1] not in seen: return P, d, info

    def add(le, section, gap=None):
        for _try in range(12):
            got = take(Q, le, seen)
            if not got: return False
            if kept is not None and not _try: got = same(le, section) or got
            if kept is None and Q.get('from') and not _try: got = ready(le) or got
            P, d, info = got
            seen.add(sig(d)); seen.add(isig(d))
            it = RU.make_item(le.uid, Q['tr'], f'w{n:02d}', len(its) + 1, le.l, P, d, info, g, n)
            v = 'V|' + sig2(it.get('prompt'), it.get('answer_full') or it.get('answer'), it.get('answer_line'))
            if v not in seen: seen.add(v); break             # the same words and answer as a question already on this quiz: try another
        else: return False
        its.append(finish(it, le, P, d, info, section, gap))
        return True

    def finish(it, le, P, d, info, section, gap):
        fix_words(it)
        form_answer_ok(it)
        bare_prompt(it)
        it['read_aloud'] = say_line(it)
        ex = existing()
        reuse = ('same question as another assessment' if isig(d) in ex['sig'] else
                 'same lesson problem as another assessment, ' + ('new numbers' if info['how'] == 'numbers' else 'as the lesson has it')
                 if (le.id, P.label) in ex['src'] else 'a lesson problem no other assessment uses')
        it.update(section=section, slug=le.slug, taught_week=le.week, reuse=reuse,
                  review_of=None if section == 'week' else dict(week=le.week, gap=gap, lesson=le.id))
        return it

    def fresh(old):
        """another review question in the place of one an earlier quiz of this pacing already asked: the nearest lesson
        (taught within 4 weeks of the old one's) that still has a question no earlier quiz asked."""
        x0 = next(x for x in Q['timeline'] if x.id == old['lesson'])
        here = {it['lesson'] for it in its}
        used = {shown(it)[1] for it in its}
        best = []
        # a question corrected by hand after it was printed has other words in its answer: compare its numbers too
        near = {loose(k) for k in Q['shown'] | Q['later']}
        for le in Q['timeline']:
            off = abs(le.week - x0.week)
            if le.week >= n or off > 4 or (le.id in here and le.id != x0.id): continue
            for j, (P, d, info) in enumerate(variants(le)):
                if isig(d) in existing()['sig']: continue
                it = RU.make_item(le.uid, Q['tr'], f'w{n:02d}', 1, le.l, P, d, info, g, n)
                it = finish(it, le, P, d, info, 'review', n - le.week)
                k = shown(it)
                if k in Q['shown'] or k in Q['later'] or k[1] in used: continue
                c = (loose(k) in near, bool(Q.get('from')) and k not in known(), off > 1, (le.id, P.label) in Q['shown_from'], off, (le.id, P.label) in existing()['src'], j)
                best.append((c, len(best), it))
        return next((it for *_, it in sorted(best, key=lambda x: x[:2]) if not too_hard(Q, n, it)), None)

    def loose(k):
        p, a, line = (k[1].split('|') + ['', ''])[:3]
        a = re.sub(r'\([^)]*\)', '', a)
        a = re.sub(r'\S+(?: [+−×÷] \S+)+ = ', '', a)       # "31 + 20 = 51" is 51
        return k[0], re.sub(r'\W', '', p), re.findall(r'\d+', a) and tuple(re.findall(r'\d+', a)) or re.sub(r'\W', '', a), tuple(re.findall(r'\d+', line))

    def shown(it):
        return it['lesson'], sig2(it.get('prompt'), it.get('answer_full') or it.get('answer'),
                                  it.get('answer_line') or RU.answer_line(it.get('work')))

    if Q['kind'] == 'path':
        per = PATH_PER if len(ls) >= 3 else 3
        for r in range(per):
            for le in ls: add(le, 'week')
        its.sort(key=lambda it: [x.id for x in ls].index(it['lesson']))
    else:
        # decision 3 (Tim): 1 question per new lesson this week, then a 2-question Review from lessons this pacing taught
        # 1, 2 and 4 weeks before. Never more than CAP_Q in all: a week with more new lessons than room is spread out.
        rev = review_pick(Q, n, REVIEW_N, {x.id for x in ls})
        if kept is not None:                              # --keep: the review lessons this quiz already has
            by = {x.id: x for x in Q['timeline'] if x.week < n}
            old = [by[lid] for sec, lid, _, _ in kept if sec == 'review' and lid in by]
            if len(old) == sum(k[0] == 'review' for k in kept): rev = [(x, n - x.week) for x in old]
        room = CAP_Q - len(rev)
        wl = ls
        if len(ls) > room:                                # more new lessons than room: spread over the week
            step = len(ls) / room
            wl = [ls[int(i * step)] for i in range(room)]
            Q['sampled'][n] = [x.slug for x in ls if x not in wl]
        per = 2 if os.environ.get('WQ_THIN_DOUBLE') and len(wl) <= 2 else 1   # (mockup of the other choice for thin weeks only)
        for r in range(per):
            for le in wl: add(le, 'week')
        its.sort(key=lambda it: [x.id for x in wl].index(it['lesson']))
        for le, gap in rev: add(le, 'review', gap)
        if len(rev) < REVIEW_N:                           # a lesson had no problem left: the next nearest lesson instead
            more = [x for x in review_pick(Q, n, REVIEW_N + 2, {x.id for x in ls}) if x[0].id not in {y[0].id for y in rev}]
            for le, gap in more:
                if sum(1 for it in its if it['section'] == 'review') >= REVIEW_N: break
                add(le, 'review', gap)
    if Q['kind'] == 'grade':
        # a review question an earlier quiz already asked is swapped for a new one (25 Dec)
        Q.setdefault('shown', set()); Q.setdefault('shown_from', set())
        Q.setdefault('new', []); Q.setdefault('later', set())
        if kept is not None: Q['later'] = {(k[1], k[2]) for w, ks in Q['printed'].items() if w > n for k in ks}
        for i, it in enumerate(its):
            on_paper = kept is not None and len(kept) == len(its) and kept[i][0] == 'review' and kept[i][1:3] in Q['shown']
            if it['section'] == 'review' and (shown(it) in Q['shown'] or on_paper):
                its[i] = fresh(it) or it
                if its[i] is not it: Q['new'].append((n, i))
        for sec, lid, k, _ in kept or []:                 # a question put in by test_swaps.json is on paper too
            if not any(w == n for w, _ in Q['new']): Q['shown'].add((lid, k))
        for it in its: Q['shown'].add(shown(it)); Q['shown_from'].add((it['lesson'], it['source']))
    got = {it['slug'] for it in its if it['section'] == 'week'}
    for x in ls:
        if x.slug in got: continue
        if x.slug in (Q['sampled'].get(n) or []): miss.append((x, 'This week has more new lessons than fit on one quiz.'))
        else: miss.append((x, 'Its lesson problems are already on this quiz, so it has no question of its own.'))
    if Q['kind'] == 'grade':
        mw = set([n] + (Q['merged'].get(n) or []))
        miss += [(None, s, why) for s, w, why in Q['left'] if w in mw]
    Q.setdefault('missing', {})[n] = [dict(slug=m[1], title=m[1], why='The lesson is not on the site yet.') if m[0] is None else
                                      dict(slug=m[0].slug, title=us(m[0].l.title), why=m[1]) for m in miss]
    for i, it in enumerate(its, 1):
        it['n'] = i
        it['id'] = f'{Q["folder"]}-w{n:02d}-{i}'
    return its


# ------------------------------------------------------------------ read-aloud line (short, natural)
OPW = {'+': 'plus', '−': 'minus', '-': 'minus', '×': 'times', '÷': 'divided by', '=': 'equals', '<': 'is less than', '>': 'is greater than'}


def _eq_words(s):
    s = re.sub(r'\s*([+−×÷=<>])\s*', lambda m: f' {OPW.get(m.group(1), m.group(1))} ', s)
    return re.sub(r'\s+', ' ', s).strip()


def _blank_q(line):
    """a sentence with blanks (___) as a short question, or None."""
    l = line.strip().rstrip('.').strip()
    nb = l.count('___')
    if not nb: return None
    if re.fullmatch(r'[\d,./\s+−×÷=<>()_-]+', l):                 # a number sentence
        if nb == 1 and re.search(r'=\s*___$', l): return f'What is {_eq_words(l[:l.rindex("=")])}?'
        if nb == 1 and re.match(r'^___\s*=', l): return f'What is {_eq_words(l[l.index("=") + 1:])}?'
        if nb == 1 and re.fullmatch(r'[\d,./\s]+___[\d,./\s]+', l):     # QC 15 Dec: "56 ___ 65" asks for a sign, not a number
            a, b = [x.strip() for x in l.split('___')]
            return f'Which sign goes between {a} and {b}: greater than, less than or equal to?'
        if nb == 1: return f'What number is missing in {_eq_words(l.replace("___", "box"))}?'
        return 'What numbers are missing in the number sentence?'
    m = re.fullmatch(r'(.+?)\s+(is|are)\s+___', l)
    if m and nb == 1:
        sub = m.group(1)
        sub = sub[0].lower() + sub[1:] if sub[:2] not in ('I ',) and not re.match(r'[A-Z]{2}', sub) else sub
        return f'What {m.group(2)} {sub}?'
    m = re.fullmatch(r'There (are|is) ___ (.+)', l)
    if m and nb == 1: return f'How many {m.group(2)}?' if not m.group(2).startswith(('altogether', 'in ', 'left', 'more')) else f'How many are there {m.group(2)}?'
    parts = re.findall(r'___\s+([A-Za-z][A-Za-z ]*?)(?=\s+and\s+___|\s*$|\s*,)', l)
    if parts and len(parts) == nb and re.fullmatch(r'(___\s+[A-Za-z ]+?)(\s*(,|and)\s*___\s+[A-Za-z ]+?)*', l):
        return 'How many ' + ' and how many '.join(p.strip() for p in parts) + '?'
    if nb == 1 and re.fullmatch(r'___\s+[A-Za-z ]+', l): return f'How many {l.replace("___", "").strip()}?'
    return None


def say_line(it):
    """what the teacher reads: the prompt, then the answer line as a short question (never "blank")."""
    pr = RU.plain(it.get('prompt')).strip()
    out = [pr] if pr else []
    wh = str(it.get('work') or '')
    lines = [RU.plain(x) for x in re.split(r'<br\s*/?>|</p>|</div>|<p\b[^>]*>|<div\b[^>]*>', wh)]
    w = RU.plain(wh)
    ch = it.get('choices') or []
    if ch and len(ch) <= 4 and all(len(c) <= 16 for c in ch):
        out.append(('Is it ' + ', '.join(ch[:-1]) + ' or ' + ch[-1] + '?') if len(ch) > 1 else '')
    elif w and '___' in w:
        qs = []
        for s in [y for x in lines for y in re.split(r'(?<=[.?])\s+(?=[A-Z0-9])', x)]:
            if '___' not in s: continue
            q = _blank_q(s)
            if q and q.lower().rstrip('?') not in pr.lower(): qs.append(q)
        out += qs[:2]
    if not any(out) and w:                              # no prompt and no blank: a bare number sentence ("9 + 2 + 1 =")
        l = w.strip().rstrip('.').strip()
        if re.fullmatch(r'[\d,./\s+−×÷=<>()-]+', l) and re.search(r'[+−×÷]', l):
            out.append(f'What is {_eq_words(l.rstrip("=").strip())}?' if l.endswith('=') else f'Solve {_eq_words(l)}.')
    s = ' '.join(x for x in out if x).replace('___', '').strip()
    s = re.sub(r'\s+', ' ', s).replace(' ?', '?').replace(' .', '.')
    if s and s[-1] not in '.?!': s += '.'
    return s


# ------------------------------------------------------------------ gate
def gate(Q, n, its):
    from tests import lesson_items as LI
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    g = Q['grade']; name = f'{Q["folder"]} W{n:02d}'
    week_ids = {x.id for x in Q['weeks'][n]}
    before = {x.id for x in Q['timeline'] if x.week < n} - week_ids
    nw = sum(1 for it in its if it['section'] == 'week'); nr = len(its) - nw
    lo = 4
    if not its: add('FAIL', name, 'count', 'no question')
    elif len(its) > CAP_Q: add('FAIL', name, 'count', f'{len(its)} questions (at most {CAP_Q})')
    elif len(its) < lo: add('WARN', name, 'count', f'only {len(its)} questions')
    if Q['kind'] == 'path':
        if nr: add('FAIL', name, 'review', 'a pathway quiz has no review section')
        if len(its) != PATH_PACE * PATH_PER: add('WARN', name, 'count', f'{len(its)} questions (pathway: {PATH_PACE * PATH_PER})')
    else:
        if nw <= nr: add('WARN', name, 'balance', f'{nw} on this week, {nr} review (decision 3: 1 per new lesson + 2 review)')
        if nr > 3: add('FAIL', name, 'review', f'{nr} review questions (2, at most 3)')
        if nr < 2 and before: add('WARN', name, 'review', f'only {nr} review question(s)')
        if not before: add('WARN', name, 'review', 'nothing taught before this week in this pacing: no review')
        if len(its) < TARGET.get(g, 7) - 1: add('WARN', name, 'count', f'{len(its)} questions (aim {TARGET.get(g, 7)})')
    if len({sig(it) for it in its}) != len(its): add('FAIL', name, 'repeat', 'the same question twice')
    vis = [sig2(it.get('prompt'), it.get('answer_full') or it.get('answer'), it.get('answer_line')) for it in its]
    if len(set(vis)) != len(vis): add('FAIL', name, 'repeat', 'the same question twice (same words and answer, choices in another order)')
    LID = {x.id: x for x in Q['timeline']}
    for it in its:
        w = f'{name} {it["n"]}'
        if it['section'] == 'week' and it['lesson'] not in week_ids: add('FAIL', w, 'alignment', f'{it["lesson"]} not taught this week')
        if it['section'] == 'review' and it['lesson'] not in before: add('FAIL', w, 'alignment', f'{it["lesson"]} not taught before this week')
        le = LID.get(it['lesson'])
        if not it['ccss']: add('FAIL', w, 'ccss', 'no CCSS code')
        for c in it['ccss']:
            if not RU.CODE_RE.match(c): add('FAIL', w, 'ccss', f'{c} is not a CCSS code')
            if RU.code_g(c) > RU.gnum(g): add('FAIL', w, 'ccss', f'{c} is above {g}')
        P = next((p for p in LI.problems(le.l.L) if p.label == it['source']), None) if le else None
        # a written parallel problem (render_unit_test.PARALLEL_POST) is not in the lesson file: its source is right
        par = P is None and bool(le) and any(k[0] == le.id and v['sibling'] == it['source'] for k, v in RU.PARALLEL_POST.items())
        if P is None and not par: add('FAIL', w, 'source', f'{it["source"]} of {it["lesson"]} not found')
        elif P is not None:
            e0 = [t for _x, t in LI.equations(LI.filled_text(P.orig))]
            e1 = [t for _x, t in LI.equations(LI.filled_text(it))]
            if it.get('split') and all(e1): e1 = e0
            if e0 != e1: add('FAIL', w, 'answer', f'a number sentence changed truth ({e0} -> {e1})')
        if not str(it.get('a') or '').strip() or not str(it.get('answer') or '').strip(): add('FAIL', w, 'answer', 'no answer')
        ra = it.get('read_aloud') or ''
        if not ra: add('FAIL', w, 'read-aloud', 'no read-aloud line')
        if re.search(r'(?<!each )\bblank\b|___', ra): add('FAIL', w, 'read-aloud', f'"blank" in the read-aloud line: {ra}')
        txt = ' '.join(RU.plain(it.get(k)) for k in ('prompt', 'work', 'a')) + ' ' + ra
        if '—' in txt: add('FAIL', w, 'language', 'em dash')
        if RU.MONEY_US.search(txt): add('FAIL', w, 'language', 'US money words')
        if RU.BANNED.search(txt): add('FAIL', w, 'language', 'banned word')
        m = NOT_STUDENT.search(txt + ' ' + re.sub(r'<[^>]+>', ' ', str(it.get('svg') or '')))
        if m: add('FAIL', w, 'language', f'"{m.group(0)}" on the page')
        if not RU.text_ok(it, g): add('FAIL', w, 'language', 'text rules (render_unit_test.text_ok)')
        if it['how'].startswith('as in the lesson'): add('WARN', w, 'numbers', 'no number to change: as the lesson has it')
        if it['reuse'].startswith('same question'): add('WARN', w, 'repeat', 'the same as another assessment question (the lesson has no other)')
    return F


# ------------------------------------------------------------------ page
QCSS = """
.phead .hdr > .pn { visibility: hidden; } .phead .hdr > .hdate { margin-right: 0; } .pfoot .pnslot { visibility: visible; }
.qtitle { display: flex; align-items: center; justify-content: center; gap: 2.6mm; margin-top: 2.6mm; }
.qtitle h1 { font: 700 21pt Lexend, sans-serif; margin: 0 0 0 1mm; color: #111; line-height: 1.1; }
.qchip { display: inline-block; font: 700 9.5pt Lexend, sans-serif; color: #fff; border-radius: 4mm; padding: 0.7mm 3mm; white-space: nowrap; }
.qchip.key { background: #c62828; }
.qsub { text-align: center; font: 12.5pt Andika, sans-serif; color: #333; margin: 1mm 0 2.6mm; padding-bottom: 2.4mm; border-bottom: 3px solid #1f5fa8; }
.scorestrip { border: 1.5px solid #b9c0c8 !important; border-radius: 2.2mm !important; padding: 1.6mm 3.5mm !important; }
.scorestrip .sbox { width: 12mm !important; height: 8mm !important; border: 2px solid #333 !important; border-radius: 1.3mm; }
.scorestrip .ra { font-size: 10.5pt !important; color: #333 !important; }
.bar.sec-new, .bar.sec-rev, .bar.sec-path { color: #fff; border-radius: 1.6mm; font-size: 13pt; }
.bar.sec-new { background: #1f5fa8; border-color: #1f5fa8; } .bar.sec-rev { background: #5b6b7b; border-color: #5b6b7b; }
.bar.sec-path { background: #7b3fa0; border-color: #7b3fa0; }
.bar .hint { color: #fff !important; opacity: 1 !important; font-weight: 400; }
.row > .cell, .cell.full { border: 2px solid #1f5fa8 !important; border-radius: 3mm !important; }
.row > .cell.rvc { border-color: #5b6b7b !important; }
/* 7 mm blue circled numbers on every assessment (Tim, 13 Dec) */
.qh > .num, .cband > .num { width: 7mm; height: 7mm; line-height: 7mm; font-size: 12.5pt; background: #1f5fa8; flex: none; margin-right: 2.2mm; }
.qh > .prompt { padding-top: 0.5mm; font-weight: 700; }
/* a narrow cell (2 a row): the prompt keeps its own column beside the number, never wrapping under it */
.row > .cell:not(:only-child) > .qh > .num { float: left; }
.row > .cell:not(:only-child) > .qh > .prompt { display: block; margin-left: 9.2mm; }
.cell.calcA .cband { padding-left: 11mm !important; padding-right: 5mm !important; padding-top: 2mm !important; }
.cell.calcA .cband > .ccss { float: none !important; display: table; margin: 0 0 1mm auto !important; }
.cell.calcA .csub > .cband { padding-left: 1.5mm !important; padding-right: 1.5mm !important; }
.cell.calcA .cband > .cpr { font-weight: 700; text-align: left; }
.pick.kc { outline: 0.9mm solid #c62828; outline-offset: 0.6mm; border-radius: 2mm; color: #c62828; }
"""


def gname(g): return RU.GNAME[g]


_PKU = None


def pk_unit_of():
    """PK lesson title (lower case) -> its site unit name (unit_map.json step_titles)."""
    global _PKU
    if _PKU is None:
        _PKU = {}
        try:
            um = json.load(open(os.path.join(B, 'handoff', 'team', 'tests', 'unit_map.json'), encoding='utf-8'))
            for u in um['units']:
                if u.get('grade') != 'PK': continue
                for t in u.get('step_titles') or []: _PKU.setdefault(t.strip().lower(), u['name'].replace(' & ', ' and '))
        except Exception: pass
    return _PKU


def dark(hx, f=0.72):
    h = hx.lstrip('#'); r, gg, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % (int(r * f), int(gg * f), int(b * f))


def unit_week(Q, n):
    """Tim 15 Dec: a grade-level quiz belongs to its domain block and is numbered by the block's own weeks (unit week 1,
    unit week 2 ...), so it moves with its unit when the pacing changes. Pathway quizzes: their own week n."""
    if Q['kind'] == 'path': return n
    b = (Q['block'].get(n) or {}).get('id')
    ws = sorted(m for m in Q['weeks'] if (Q['block'].get(m) or {}).get('id') == b)
    return ws.index(n) + 1 if n in ws else n


def qname(Q, n):
    return f'Week {unit_week(Q, n)} quiz'


def subtitle(Q, n, its=None):
    g = Q['grade']
    if Q['kind'] == 'path': return f'{strand_label(Q["strand"], g)} pathway · review day'
    ls = Q['weeks'][n]
    if g == 'PK':                                   # the site unit most of this week's lessons belong to (a week on a block
        c = collections.Counter(pk_unit_of().get(x.l.title.strip().lower()) for x in ls)   # boundary can teach the next block)
        c.pop(None, None)
        if c: return c.most_common(1)[0][0]
        return (Q['block'].get(n) or {}).get('name', '')
    c = collections.Counter(x.extra.get('strand') for x in ls if x.extra.get('strand'))
    if c:
        top = c.most_common()
        names = [strand_label(s, g) for s, k in top if k == top[0][1]][:2]
        return ' · '.join(names)
    b = Q['block'].get(n) or {}
    return DNAME.get(b.get('domain'), b.get('name', ''))


def chips(Q):
    g = Q['grade']
    if Q['kind'] == 'path':
        return [(f'{gname(g)} step', STEP_COLOR), ('Pathway', PURPLE)]
    return [(gname(g), dark(RT.GRADE_COLOR[g])), (PNAME[Q['tr']], PCOLOR[Q['tr']])]


def foot_text(Q, n, sub):
    g = Q['grade']
    if Q['kind'] == 'path': return f'{strand_label(Q["strand"], g)} pathway · {gname(g)} step · Week {n} quiz'
    return f'{gname(g)} · {sub} · {qname(Q, n)} (calendar week {n}) · {PNAME[Q["tr"]]}'


def qrange(a, b):
    return f'Question {a}' if a == b else f'Questions {a} and {b}' if b == a + 1 else f'Questions {a} to {b}'


def build_html(Q, n, its, key=False):
    import render_sheet2 as R2, render_html as RH
    g = Q['grade']; G_ = gname(g)
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    sub = subtitle(Q, n)
    ch = ''.join(f'<span class="qchip" style="background:{c}">{H.escape(t)}</span>' for t, c in chips(Q))
    if key: ch += '<span class="qchip key">Answer key</span>'
    head = (f'<div class="hdr"><div>Name: <span style="width:96mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:44mm">&nbsp;</span></div></div>'
            f'<div class="qtitle">{ch}<h1>{qname(Q, n)}</h1></div><div class="qsub">{H.escape(sub)}{"" if Q["kind"] == "path" else f" · calendar week {n}"}</div>')
    foot = f'<span>{H.escape(foot_text(Q, n, sub))}</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    blk(f'<div class="scorestrip"><span class="sc"><b>Score</b> <span class="sbox"></span>/ {len(its)}</span>'
        f'<span class="ra">Your teacher reads every question.</span></div>')
    secs = (('week', 'This week', 'sec-path' if Q['kind'] == 'path' else 'sec-new'), ('review', 'Review', 'sec-rev'))
    for sec, label, cls in secs:
        idx = [i for i, it in enumerate(its) if it['section'] == sec]
        if not idx: continue
        cells = []
        for i in idx:
            c = RU.cell(its[i], i + 1, i, key)
            if sec == 'review': c = re.sub(r'class="((?:hasgrid )?)cell\b', r'class="\1cell rvc', c, count=1)
            cells.append(c)
        rs = RT.rows_of(cells, G_)
        if Q['kind'] == 'path':
            nl = len({its[i]['lesson'] for i in idx}); per = round(len(idx) / max(1, nl))
            hint = f'{nl} lesson{"s" if nl != 1 else ""} · {per} questions each'
        else:
            hint = qrange(idx[0] + 1, idx[-1] + 1)
        bar = f'<div class="bar {cls}">{label}<span class="hint">{hint}</span></div>'
        blk(bar + rs[0], grow=True)
        for r in rs[1:]: blk(r, grow=True)
    pool = ''.join(blocks)
    if key: pool = fill_keys(pool, its)
    pk = g == 'PK'
    style = (css + R2.LAYOUT_CSS + R2.GRADE_CSS + (R2.PK_CSS if pk else '') + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + RU.CSS3
             + (RU.KEY_DGT_CSS if key else '') + QCSS)
    body = f'pk fillg {R2.GRADE_SCALE["PK4"]}' if pk else RT._grade_body(g)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{qname(Q, n)} · {H.escape(G_)}</title><style>{style}</style></head>'
            f'<body class="{body}"><template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{pool}</div><script>{R2.PAGINATE_JS}</script></body></html>')


BOX_OPEN = RU.BOX_OPEN


def _span_end(h, start):
    """index just after the </span> that closes the <span ...> opened at start."""
    return RU._span_end(h, start)


def _box_answers(it, k):
    """the item's answer split into k box answers, or None (render_unit_test.box_answers)."""
    return RU.box_answers(it, k)


def fill_keys(pool, its):
    """the key: each item's answers in red in its own boxes, picks and picture cells (render_unit_test.fill_keys,
    shared by every assessment since QC 15 Dec); the red note stays only when something could not be filled, on its
    own row at the bottom of the card."""
    return RU.fill_keys(pool, its)


# ------------------------------------------------------------------ key notes
NX_CSS = ('table.nx { width: 100%; border-collapse: collapse; table-layout: fixed; margin-top: 2mm; } '
          'table.nx th { background: #2e7d4f; color: #fff; font: 700 8.5pt Lexend, sans-serif; text-align: left; padding: 1.2mm 1.5mm; } '
          'table.nx td { border-bottom: 0.8px solid #c9d3de; padding: 1.2mm 1.5mm; vertical-align: top; } table.nx tr { break-inside: avoid; } '
          'h2.nx { font: 700 11pt Lexend, sans-serif; color: #2e7d4f; margin: 4mm 0 0; } .sec { font: 700 7.5pt Lexend, sans-serif; color: #fff; '
          'border-radius: 1.5mm; padding: 0.2mm 1.4mm; } h2.nx { break-after: avoid; } ')


def when_text(Q, it):
    if Q['kind'] == 'path': return f'Week {it["taught_week"]} of the pathway'
    if it['section'] == 'week': return f'This week (W{it["taught_week"]:02d})'
    gp = (it.get('review_of') or {}).get('gap')
    ago = 'last week' if gp == 1 else f'{gp} weeks ago'
    return f'Review: taught W{it["taught_week"]:02d} ({ago})'


def notes_html(Q, n, its):
    import render_html as RH
    g = Q['grade']
    rows = []
    for it in its:
        acc = ' · '.join(H.escape(a) for a in RU.key_accept(it))
        link = f'<a href="../../{it["slug"]}/">{H.escape(it["lesson_title"])}</a>'
        sc = BLUE if it['section'] == 'week' else GRAY
        rows.append(f'<tr><td class="n">{it["n"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                    f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td>'
                    f'<td>{link}<br><span style="color:#555">{when_text(Q, it)} · {H.escape(it["source"])}</span></td>'
                    f'<td>{PNAME[Q["tr"]]}</td><td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:30mm">Answer</th><th style="width:34mm">Accepted forms</th>'
            '<th style="width:20mm">CCSS</th><th style="width:62mm">Source lesson</th><th style="width:17mm">Pacing</th><th>Read aloud</th></tr>')
    nx, groups = [], {}
    for it in its: groups.setdefault(it['lesson'], []).append(it)
    for lid, grp in groups.items():
        it = grp[0]
        link = f'<a href="../../{it["slug"]}/">{H.escape(it["lesson_title"])}</a>'
        qs = ', '.join(str(x['n']) for x in grp)
        few = f'Review {link} in the Short lesson Review part, or use its support pills with those students.'
        most = f'Teach {link} again to the whole class before going on.'
        nx.append(f'<tr><td><b>{qs}</b></td><td>{link}<br><span style="color:#555">{when_text(Q, it)}</span></td><td>{few}</td><td>{most}</td></tr>')
    nw = sum(1 for it in its if it['section'] == 'week')
    sub = subtitle(Q, n)
    if Q['kind'] == 'path':
        lead = (f'<p class="lead"><b>Pathway review-day quiz</b>, {H.escape(strand_label(Q["strand"], g))} pathway, {gname(g)} step, week {n}. '
                f'The pathway teaches 3 new lessons a week and then a review day: give this quiz on the review day. '
                f'{len(its)} questions, 2 on each lesson of the week. About {round(len(its) * 1.5)} minutes. No timer, no calculator.</p>')
    else:
        lead = (f'<p class="lead"><b>Weekly quiz</b>, {gname(g)}, {PNAME[Q["tr"]]} pacing, W{n:02d} ({H.escape(sub)}). '
                f'Questions 1 to {nw} check the new lessons this pacing taught this week'
                + (f'; questions {nw + 1} to {len(its)} review lessons taught about 1, 2 and 4 weeks ago' if nw < len(its) else '')
                + f'. Give it on the last day of the week. About {round(len(its) * 1.5)} minutes. No timer, no calculator.</p>')
    lead += ('<ul class="rules"><li>Read every question aloud (the read-aloud line below). Point to the picture; do not read out numbers '
             'that are only in the picture. The student may point, say or write the answer.</li>'
             '<li><b>Score:</b> 1 point per question; a question with 2 or more boxes scores 1 only when every box is right. <b>Levels:</b> <b>At Target</b> 80% or more, <b>Approaching</b> 60 to 79%, <b>Emerging</b> 59% or less.</li></ul>')
    title = (f'Week {n} quiz · {H.escape(strand_label(Q["strand"], g))} pathway · {gname(g)} step · Key' if Q['kind'] == 'path'
             else f'{qname(Q, n)} · {gname(g)} · {PNAME[Q["tr"]]} · Key')
    return (f'<style>{NX_CSS}</style><h1>{title}<small>answers, accepted forms, CCSS, source lessons, read-aloud</small></h1>'
            f'{lead}<table class="kt">{head}{"".join(rows)}</table>'
            f'<h2 class="nx">What to do next</h2><table class="nx"><tr><th style="width:16mm">Questions</th><th style="width:62mm">Lesson</th>'
            f'<th>A few students miss it</th><th style="width:70mm">Most of the class misses it</th></tr>{"".join(nx)}</table>'
            + missing_html(Q, n))


def missing_html(Q, n):
    """the week's lessons that have no question on this quiz, and why (teacher key only; audit 2)."""
    ms = (Q.get('missing') or {}).get(n) or []
    if not ms: return ''
    rows = ''.join(f'<tr><td><a href="../../{H.escape(m["slug"])}/">{H.escape(m["title"])}</a></td><td>{H.escape(m["why"])}</td>'
                   f'<td>Check it in class with the lesson\'s own exit ticket.</td></tr>' for m in ms)
    return (f'<h2 class="nx">Lessons this week with no quiz question</h2><table class="nx"><tr><th style="width:62mm">Lesson</th>'
            f'<th>Why</th><th style="width:62mm">What to do</th></tr>{rows}</table>')


# ------------------------------------------------------------------ files
def build_files(Q, n, its, fc, report):
    g = Q['grade']
    d = os.path.join(OUT, Q['folder']); os.makedirs(d, exist_ok=True)
    f = f'w{n:02d}'
    design = max(1, math.ceil(len(its) / 4)); cap = design + 1
    sh, kh = build_html(Q, n, its), build_html(Q, n, its, key=True)
    pdf = os.path.join(d, f'{f}.pdf'); kpdf = os.path.join(d, f'{f}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, cap, pdf, kpdf, fc, design)
    npdf = os.path.join(d, f'{f}-key-notes.pdf')
    ndoc = RT.render_notes(notes_html(Q, n, its), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{f}-key.pdf'))
    os.replace(os.path.join(d, f'{f}-key-answers.html'), os.path.join(d, f'{f}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{f}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    import assessment_space as AS
    for x in (f'{f}.html', f'{f}-key.html'):
        try: AS.one(os.path.join(d, x), fc, pdf=True)
        except Exception as e: print(f'    assessment_space {x}: {type(e).__name__}: {e}', flush=True)
    import check_test_layout as CL
    r = CL.check_one(dict(unit=Q['folder'], test=f, pdf=pdf, html=sh, pages=rep['pages'], cap=cap, design=design, rep=rep,
                          doc=doc, kdoc=kdoc, items=len(its), grade=gname(g), its=its))
    for x in r['findings']:
        if x['rule'] == 'calc' and x['level'] == 'FAIL': x['level'] = 'WARN'; x['msg'] += ' (quiz: WARN)'
    report.append(r)
    del doc, kdoc
    import gc; gc.collect()
    return rep['pages'], r


def item_json(Q, n, it):
    f = f'w{n:02d}'
    return dict(id=it['id'], n=it['n'], section=it['section'], review_of=it['review_of'], ccss=it['ccss'],
                prompt=RU.plain(it['prompt']), form_prompt=it['form_prompt'], form=it['form_how'] or 'as on paper', kind=it['form_kind'],
                choices=it['choices'], answer=it['form_answer'], accept=it['form_accept'], paper_answer=it['answer'],
                answer_full=it['answer_full'], points=1, help=it['read_aloud'], read_aloud=it['read_aloud'], model_boxes=it['model_boxes'],
                answer_line=RU.answer_line(it.get('work')), scoring=it.get('scoring', 'auto'),
                picture=bool(RU.picture_svg(it)), image=None,
                picture_ref=(dict(html=f'{Q["folder"]}/{f}.html', cell=f'youdo-{it["n"] - 1}') if RU.picture_svg(it) else None),
                source_lesson=dict(id=it['lesson'], title=it['lesson_title'], url=f'/lessons/{it["slug"]}/', slug=it['slug'],
                                   week=(f'W{it["taught_week"]:02d}' if Q['kind'] == 'grade' else f'Week {it["taught_week"]}'),
                                   problem=it['source'], helper=it['helper']),
                how=it['how'], reuse=it['reuse'], numbers_changed=it['mapping'],
                next=dict(few_miss='Review it in the Short lesson Review part or with its support pills.',
                          most_miss='Teach the lesson again to the whole class.'))


def write_items(Q, built):
    sl = Q['folder']
    g = Q['grade']
    out = dict(about='Weekly quiz items for the Forms generator: blank items and keys only, no student data. One quiz per week; every '
                     'item has section ("week" or "review"), review_of and the source lesson. Built by lessons/_kit/render_weekly_quiz.py '
                     'from lessons/_kit/assess/sequence.json. Pictures: the drawn SVG in the quiz HTML (picture_ref), no PNG cut-outs.',
               kind='quiz', quiz_of='pathway' if Q['kind'] == 'path' else 'grade', grade=g, slug=sl,
               ways=['Student online', 'Teacher entered paper copy', 'Teacher read aloud'],
               normalize=['strip', 'lowercase', 'collapse_spaces', 'remove_commas_in_numbers', 'unicode_fractions',
                          'units_long_or_short', 'money_QR_either_side'], versions={})
    if Q['kind'] == 'path':
        out.update(strand=Q['strand'], strand_name=Q['strand_name'], lessons_per_week=PATH_PACE,
                   skipped_optional=Q.get('skipped_optional', []), left_out=[dict(lesson=a, why=b) for a, b in Q['left']])
    else:
        out.update(pacing=Q['tr'], left_out=[dict(lesson=a, week=w, why=b) for a, w, b in Q['left']])
    v = dict(name=PNAME[Q['tr']] + ('' if Q['kind'] == 'path' else ' pacing'), forms={})
    for n, (its, pages, F, L) in sorted(built.items()):
        fk = f'w{n:02d}'
        v['forms'][fk] = dict(name=qname(Q, n), week=n, unit_week=unit_week(Q, n), block=(Q.get('block', {}).get(n) or {}).get('name'), subtitle=subtitle(Q, n), paper=f'{sl}/{fk}.pdf', key=f'{sl}/{fk}-key.pdf',
                              html=f'{sl}/{fk}.html', key_html=f'{sl}/{fk}-key.html', pages=pages, minutes=round(len(its) * 1.5),
                              merged_weeks=Q['merged'].get(n, []), sampled_out=Q['sampled'].get(n, []), left_out=(Q.get('missing') or {}).get(n, []),
                              lessons=[dict(slug=x.slug, id=x.id, title=us(x.l.title)) for x in Q['weeks'][n]],
                              gate=dict(fail=sum(f['level'] == 'FAIL' for f in F), warn=sum(f['level'] == 'WARN' for f in F), findings=F,
                                        layout_fail=sum(f['level'] == 'FAIL' for f in L), layout_warn=sum(f['level'] == 'WARN' for f in L)),
                              items=[item_json(Q, n, it) for it in its])
    out['versions'][Q['tr']] = v
    json.dump(out, open(os.path.join(OUT, sl, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ run
def run_folder(Q, weeks, check_only, fc, report):
    res = []
    built = {}
    p = os.path.join(OUT, Q['folder'], 'items.json')
    old = {}
    if weeks and os.path.isfile(p):                      # one week rebuilt: keep the others in items.json
        try: old = json.load(open(p, encoding='utf-8'))['versions'][Q['tr']]['forms']
        except Exception: old = {}
    for n in sorted(Q['weeks']):
        its = build_quiz(Q, n)                            # every week in order (the problem rotation depends on the weeks before)
        if weeks and n not in weeks: continue
        F = gate(Q, n, its)
        nf = sum(f['level'] == 'FAIL' for f in F)
        nr = sum(1 for it in its if it['section'] == 'review')
        print(f"{'FAIL' if nf else 'PASS'}  {Q['folder']:<44} W{n:02d}  {len(Q['weeks'][n])} lessons, {len(its)} questions ({nr} review)  "
              f"({nf} FAIL, {len(F) - nf} WARN)", flush=True)
        for f in F:
            if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<40} {f['msg']}", flush=True)
        pages, L = None, []
        if not check_only and its and not nf:
            pages, r = build_files(Q, n, its, fc, report)
            L = r['findings']
            while any(f['level'] == 'FAIL' and f['rule'] == 'pages' for f in L) and len(its) > 3:
                # over the page cap: one question fewer (a second review question first, then a lesson's extra question,
                # never a lesson's only question) and print it again
                cnt = collections.Counter(it['lesson'] for it in its if it['section'] == 'week')
                drop = next((i for i in range(len(its) - 1, -1, -1) if its[i]['section'] == 'review'), None) if nr >= 2 else None
                if drop is None:
                    drop = next((i for i in range(len(its) - 1, -1, -1) if its[i]['section'] == 'week' and cnt[its[i]['lesson']] > 1), None)
                if drop is None: break
                print(f"    over the page cap: dropped Q{its[drop]['n']} ({its[drop]['section']}) and printed again", flush=True)
                its.pop(drop)
                for i, it in enumerate(its, 1): it['n'] = i; it['id'] = f'{Q["folder"]}-w{n:02d}-{i}'
                F = gate(Q, n, its); nf = sum(f['level'] == 'FAIL' for f in F)
                nr = sum(1 for it in its if it['section'] == 'review')
                report.pop()
                if nf: break
                pages, r = build_files(Q, n, its, fc, report)
                L = r['findings']
        built[n] = (its, pages, F, L)
        res.append(dict(folder=Q['folder'], week=n, items=len(its), review=nr, fail=nf, warn=len(F) - nf,
                        layout_fail=sum(f['level'] == 'FAIL' for f in L), layout_warn=sum(f['level'] == 'WARN' for f in L)))
    if not check_only and built:
        write_items(Q, built)
        if old:
            d = json.load(open(p, encoding='utf-8'))
            forms = d['versions'][Q['tr']]['forms']
            for k, x in old.items():
                if int(k[1:]) in Q['weeks']: forms.setdefault(k, x)        # a week with no quiz any more goes
            d['versions'][Q['tr']]['forms'] = dict(sorted(forms.items()))
            json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        import fix_test_keys as TK; TK.fix_built(os.path.join(OUT, Q['folder']))     # corrections found when every question was solved fresh (22 Dec)
        import quiz_names as QN; print(*QN.main([Q['folder']], pool=False)[0], sep='\n')     # what the quiz tests, under its title (25 Dec)
    return res


def plan_print(all_q):
    n = 0
    for Q in all_q:
        ws = ' '.join(f'W{w:02d}:{len(ls)}' + (f'+{Q["merged"][w]}' if w in Q['merged'] else '') for w, ls in sorted(Q['weeks'].items()))
        print(f'{Q["folder"]:<44} {len(Q["weeks"]):2d} quizzes  {ws}')
        n += len(Q['weeks'])
    print('quizzes:', n)


def check_pdfs():
    """The site serves wNN.pdf and wNN-key.pdf for every quiz week (Tim, 13 Dec: one PDF per week, student and key).
    FAIL: a week in items.json without both PDFs, a PDF that does not open, a page count that is not the built one
    (student) or is fewer (key), a file over the host's 25 MiB, a gate or layout FAIL, or a PDF with no week in items.json."""
    import pypdf
    fails, n, size = [], 0, 0
    for p in sorted(glob.glob(os.path.join(OUT, 'quiz-*', 'items.json'))):
        d = json.load(open(p, encoding='utf-8'))
        want = set()
        for tr, v in d['versions'].items():
            for fk, f in v['forms'].items():
                g = f['gate']
                if g['fail'] or g.get('layout_fail'): fails.append(f'{d["slug"]}/{fk}: gate {g["fail"]} FAIL, layout {g.get("layout_fail", 0)} FAIL')
                pg = {}
                for kind in ('paper', 'key'):
                    rel = f[kind]; want.add(os.path.basename(rel)); fp = os.path.join(OUT, rel)
                    if not os.path.isfile(fp): fails.append(f'{rel}: missing'); continue
                    n += 1; sz = os.path.getsize(fp); size += sz
                    if sz > 25 * 1024 * 1024: fails.append(f'{rel}: {sz / 1e6:.1f} MB, over 25 MiB')
                    try:
                        r = pypdf.PdfReader(fp); pg[kind] = len(r.pages)
                        if not r.pages[0].extract_text().strip(): fails.append(f'{rel}: first page has no text')
                    except Exception as e: fails.append(f'{rel}: does not open ({e.__class__.__name__})')
                if 'paper' in pg and f.get('pages') and pg['paper'] != f['pages']: fails.append(f'{f["paper"]}: {pg["paper"]} pages, built {f["pages"]}')
                if 'paper' in pg and 'key' in pg and pg['key'] < pg['paper']: fails.append(f'{f["key"]}: {pg["key"]} pages, fewer than the student {pg["paper"]}')
        for fp in glob.glob(os.path.join(os.path.dirname(p), '*.pdf')):
            if os.path.basename(fp) not in want: fails.append(f'{d["slug"]}/{os.path.basename(fp)}: no week in items.json')
    for x in fails: print('FAIL', x)
    print(f'quiz PDFs: {n} files, {size / 1e6:.1f} MB, {len(fails)} FAIL')
    return 1 if fails else 0


def main(argv):
    if '--page' in argv: return write_page()
    if '--check-pdfs' in argv: return check_pdfs()
    if '--jobs' in argv: return run_jobs(int(argv[argv.index('--jobs') + 1]), [a for a in argv if a in ('--check-only',)])
    t0 = time.time()
    RU.load_lessons()
    all_q = plans()
    if '--plan' in argv:
        for Q in all_q: prepare(Q)
        plan_print(all_q); return 0
    want = {}
    for a in argv:
        if a.startswith('--') or a.isdigit(): continue
        f, _, w = a.partition(':')
        want.setdefault(f, set())
        if w: want[f].add(int(w))
    check_only = '--check-only' in argv
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    existing()
    report, res = [], []
    for Q in all_q:
        if want and Q['folder'] not in want: continue
        prepare(Q)
        if '--keep' in argv: Q['printed'] = printed(Q['folder'])     # print a week again without changing the questions it has, but for a repeated review question
        w0 = int(argv[argv.index('--from') + 1]) if '--from' in argv else 0
        if w0:                                                       # the calendar changed from week w0 on: the weeks before it keep their quiz
            Q['from'] = w0; Q['printed'] = {w: k for w, k in printed(Q['folder']).items() if w < w0}
            for x in [] if check_only else glob.glob(os.path.join(OUT, Q['folder'], 'w[0-9][0-9]*')):
                if int(os.path.basename(x)[1:3]) >= w0 and int(os.path.basename(x)[1:3]) not in Q['weeks']: os.remove(x)      # a week with no quiz any more
            want[Q['folder']] = {w for w in Q['weeks'] if w >= w0}
        if not Q['weeks']: print(f'NO QUIZ  {Q["folder"]}: no usable lesson ({len(Q["left"])} left out)', flush=True); continue
        res += run_folder(Q, want.get(Q['folder']) if want else None, check_only, fc, report)
    nf = sum(r['fail'] for r in res); lf = sum(r['layout_fail'] for r in res)
    if not check_only:
        import check_test_layout as CL
        txt = CL.report_text(report)
        print('\n'.join(l for l in txt.split('\n') if not l.startswith('PASS')))
    print(f'{len(res)} quizzes, {sum(r["items"] for r in res)} questions, gate {nf} FAIL, layout {lf} FAIL, {time.time() - t0:.0f}s', flush=True)
    return 1 if nf or lf else 0


def run_jobs(k, extra):
    """every folder in k processes (a folder is never split: its weeks share the problem rotation)."""
    import subprocess
    RU.load_lessons()
    all_q = plans()
    size = lambda Q: len({x.week for x in Q['timeline']}) if Q['kind'] == 'grade' else len(Q['rung']['steps']) / 3
    all_q.sort(key=lambda Q: -size(Q))
    buckets = [[] for _ in range(k)]; load = [0] * k
    for Q in all_q:
        i = load.index(min(load)); buckets[i].append(Q['folder']); load[i] += size(Q)
    logs = []
    procs = []
    for i, b in enumerate(buckets):
        lg = open(f'/tmp/weekly-quiz-job{i}.log', 'w'); logs.append(lg)
        procs.append(subprocess.Popen([sys.executable, os.path.abspath(__file__)] + b + extra, stdout=lg, stderr=subprocess.STDOUT))
    rc = [p.wait() for p in procs]
    for lg in logs: lg.close()
    print('job exit codes', rc, 'logs /tmp/weekly-quiz-job*.log')
    return max(rc)


# ------------------------------------------------------------------ review page, index json, report
def write_page():
    S = seq()
    ds = []
    for p in sorted(glob.glob(os.path.join(OUT, 'quiz-*', 'items.json'))):
        try: ds.append(json.load(open(p, encoding='utf-8')))
        except Exception: pass
    order = {g: i for i, g in enumerate(GR)}
    sname = strand_names()
    sorder = {s['id']: i for i, s in enumerate(S['pathway'])}
    ds.sort(key=lambda d: (d['quiz_of'] == 'pathway', sorder.get(d.get('strand'), 0), order[d['grade']], TRS.index(d['pacing']) if d.get('pacing') in TRS else 0))
    idx, rows = [], []
    st = collections.Counter()
    per = collections.defaultdict(lambda: collections.Counter())
    thin, sampled = [], []
    for d in ds:
        for tr, v in d['versions'].items():
            links = []
            for fk, f in v['forms'].items():
                its = f['items']
                st['quizzes'] += 1; st['questions'] += len(its)
                key = (d['grade'], tr) if d['quiz_of'] == 'grade' else ('path', d['strand'])
                per[key]['quizzes'] += 1; per[key]['questions'] += len(its)
                for it in its:
                    st['week' if it['section'] == 'week' else 'review'] += 1
                    st['numbers' if it['how'] == 'numbers changed' else 'as_is'] += 1
                    st['new_problem' if it['reuse'].startswith('a lesson problem') else 'same_problem' if it['reuse'].startswith('same lesson') else 'same_question'] += 1
                g = f['gate']
                st['gate_fail'] += g['fail']; st['gate_warn'] += g['warn']; st['layout_fail'] += g.get('layout_fail', 0); st['layout_warn'] += g.get('layout_warn', 0)
                if f.get('merged_weeks'): thin.append((d['slug'], fk, f['merged_weeks']))
                if f.get('sampled_out'): sampled.append((d['slug'], fk, f['sampled_out']))
                links.append(f'<a href="{f["paper"]}">{f["week"]}</a><a class="k" href="{f["key"]}">key</a>')
                idx.append(dict(kind=d['quiz_of'], grade=d['grade'], pacing=tr if d['quiz_of'] == 'grade' else 'pathway',
                                strand=d.get('strand'), week=f['week'], title=f['name'], subtitle=f.get('subtitle'), **({'topic': f['topic']} if f.get('topic') else {}),
                                files=dict(paper=f'lessons/tests/{f["paper"]}', key=f'lessons/tests/{f["key"]}'),
                                # on GitHub only (the site serves the two PDFs per week: Tim, 13 Dec)
                                git_only=dict(html=f'lessons/tests/{f["html"]}', key_html=f'lessons/tests/{f["key_html"]}',
                                              items=f'lessons/tests/{d["slug"]}/items.json'),
                                path=f'versions.{tr}.forms.{fk}.items', questions=len(its),
                                review=sum(1 for it in its if it['section'] == 'review'),
                                lessons=[x['slug'] for x in f['lessons']],
                                ccss=sorted({c for it in its for c in it['ccss']}), merged_weeks=f.get('merged_weeks', []),
                                gate=dict(fail=g['fail'], warn=g['warn'], layout_fail=g.get('layout_fail', 0))))
            label = (f'{d["grade"]} · {PNAME[tr]}' if d['quiz_of'] == 'grade' else f'{sname.get(d["strand"], d["strand"])} · {gname(d["grade"])} step')
            rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[d["grade"]]}">{d["grade"]}</span></td>'
                        f'<td>{H.escape(label)}<br><span class="muted">{d["slug"]}</span></td><td>{len(v["forms"])}</td>'
                        f'<td class="files">{" ".join(links)}</td></tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Weekly Quizzes Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}'
            f'a.k{{font-size:.85em;margin-right:.7em;margin-left:.15em}} .files a{{white-space:nowrap}}</style></head><body><main>'
            f'<h1>Weekly quizzes</h1><p class="sub">Grade level (PK to Grade 5, one quiz per week in each pacing: this week\'s new lessons, '
            f'then 2 review questions from about 1, 2 and 4 weeks before) and pathway review-day quizzes (3 lessons a week, 2 questions '
            f'each). {st["quizzes"]} quizzes, {st["questions"]} questions. Built {time.strftime("%Y-%m-%d")} from lessons/_kit/assess/sequence.json. '
            f'Report: <a href="WEEKLY_QUIZ_REPORT.md">WEEKLY_QUIZ_REPORT.md</a>.</p>'
            f'<div class="wrap"><table><tr><th>Grade</th><th>Pacing or pathway</th><th>Quizzes</th><th>Week (paper, key)</th></tr>{"".join(rows)}</table></div>'
            f'</main></body></html>')
    open(os.path.join(OUT, 'weekly-quizzes.html'), 'w', encoding='utf-8').write(page)
    import add_sitefb; add_sitefb.add(os.path.join(OUT, 'weekly-quizzes.html'))     # Help and Feedback buttons: a rebuilt page keeps them
    json.dump(dict(about='Weekly quizzes: grade level (per grade, pacing and week) and pathway review-day quizzes (per strand, grade step '
                         'and week). Built by lessons/_kit/render_weekly_quiz.py. Not read by assess.js yet. The site serves one student PDF and one key PDF per '
                         'week (files); the HTML sources and items.json stay on GitHub (git_only).',
                   generated=time.strftime('%Y-%m-%d'), counts=dict(st), quizzes=idx),
              open(os.path.join(OUT, 'weekly-quizzes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    write_report(ds, st, per, thin, sampled, S)
    print(dict(st))
    return 0


def write_report(ds, st, per, thin, sampled, S):
    sname = strand_names()
    L = ['# Weekly quizzes: report', '',
         f'Built by `lessons/_kit/render_weekly_quiz.py` from `lessons/_kit/assess/sequence.json` ({time.strftime("%Y-%m-%d")}). '
         'Review page: `lessons/tests/weekly-quizzes.html`; index: `lessons/tests/weekly-quizzes.json`.', '',
         '## Totals', '',
         f'- **{st["quizzes"]} quizzes, {st["questions"]} questions** ({st["week"]} on the week\'s lessons, {st["review"]} review).',
         f'- Numbers changed: {st["numbers"]}; the lesson problem as printed (no number to change): {st["as_is"]}.',
         f'- Problem source: {st["new_problem"]} use a lesson problem no other assessment uses; {st["same_problem"]} the same lesson problem '
         f'as a unit/domain/rung item (mostly with new numbers); {st["same_question"]} the same question as another assessment (the lesson had nothing else).',
         f'- Gate: {st["gate_fail"]} FAIL, {st["gate_warn"]} WARN. Layout (check_test_layout.py): {st["layout_fail"]} FAIL, {st["layout_warn"]} WARN.', '',
         '## Grade level (one folder per grade and pacing)', '', '| Grade | Standard | Priority | Essential |', '|---|---|---|---|']
    for g in GR:
        cells = []
        for tr in TRS:
            c = per.get((g, tr)) or {}
            cells.append(f'{c.get("quizzes", 0)} quizzes, {c.get("questions", 0)} q' if c else 'none')
        L.append(f'| {g} | ' + ' | '.join(cells) + ' |')
    L += ['', '## Pathway review-day quizzes (one folder per strand and grade step)', '', '| Strand | Quizzes | Questions | Folders (weeks) |', '|---|---|---|---|']
    for s in S['pathway']:
        c = per.get(('path', s['id'])) or {}
        fl = [f'{d["grade"]} ({len(d["versions"]["pathway"]["forms"])})' for d in ds if d.get('strand') == s['id'] and d['quiz_of'] == 'pathway']
        L.append(f'| {s["name"]} | {c.get("quizzes", 0)} | {c.get("questions", 0)} | {", ".join(fl) or "none"} |')
    L += ['', '## Thin weeks (joined the week before)', '']
    L += [f'- `{a}` {b}: took in week(s) {", ".join(str(x) for x in c)}' for a, b, c in thin] or ['- none']
    L += ['', '## Weeks with more new lessons than room (sampled)', '']
    L += [f'- `{a}` {b}: no question on {", ".join(c)}' for a, b, c in sampled] or ['- none']
    L += ['', '## Lessons and steps left out', '']
    for d in ds:
        lo = d.get('left_out') or []
        so = d.get('skipped_optional') or []
        if lo: L.append(f'- `{d["slug"]}`: ' + '; '.join(f'{x["lesson"]} ({x["why"]})' for x in lo))
        if so: L.append(f'- `{d["slug"]}`: optional steps not used: {len(so)}')
    L.append('')
    p = os.path.join(OUT, 'WEEKLY_QUIZ_REPORT.md')
    extra = ''
    if os.path.isfile(p):
        old = open(p, encoding='utf-8').read()
        if '<!-- manual -->' in old: extra = old[old.index('<!-- manual -->'):]
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n' + extra)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
