"""Pathway step checks (rung tests) for the 8 strands of lessons/intervention/pathways.json (Tim, 13 Dec).

One "Grade N step" of a strand pathway (a rung) gets three parallel forms built from its KEY SKILLS:
    pre      optional baseline, before the first lesson of the step
    post     Form A, after the last lesson of the step
    postb    Form B, for a student who missed the exit bar, after the missed key skills are taught again
Only the rung's Short path steps (short=true) are checked. Key skills = the critical ones (critical=true) that make an
item; too few (under 3): the steps a critical step requires, then the other Short path steps; too many: at most
MAX_SKILLS, every standard first. Each key skill gets exactly 2 items, grouped, on every form.
Exit bar (QUESTIONS 11): 80% overall AND every key skill passed (at least 1 of its 2 right).
Fractions, Decimals and Percentages: G4 and G5 are split (QUESTIONS 22) into Fractions and Decimals and Percents
(a step with a decimal / percent title or an NF.C, NBT or RP code is Decimals and Percents).

    python3 render_rung_test.py --strand multiplication-division-operations [--grade G3] [--check-only]
    python3 render_rung_test.py                  # every rung, then rung-tests.html, index.json rung_tests
    python3 render_rung_test.py --page

Items: real lesson problems (tests/lesson_items.py via render_unit_test.lesson_candidates: the lesson's own picture
helper, new numbers), the domain exams' wording fixes (groups of, jumps). Student page: "Step check" (never
"test", "intervention" or "reteach"), big blue circled numbers, CCSS on every problem (the unit test convention).
Key: answers in red on the same pages, then the exit bar with a tally box per key skill, the items with CCSS, source
lesson and the read-aloud line, and a class record. Gate: render_unit_test.gate on pre/post A and on post A/post B
(answers recomputed, true sentences stay true, forms differ, language), the student page words, check_test_layout.py.
Output: lessons/tests/rung-<strand>-<grade>/ (Decimals and Percents: rung-decimals-percents-<grade>/).
"""
import collections
import os, re, sys, json, time, glob, math, zlib, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_unit_test as RU
import render_test as RT
import render_sheet2 as R2
import render_html as RH
import render_domain_exam as RDE
from tests import tracks as T
from tests import choice_fixes as CF
from tests import lesson_items as LI

if not getattr(LI.variant, 'wrapped', False): LI.variant = RDE._variant_wrap(LI.variant)   # new numbers even when the unit test's are taken

PATHWAYS = os.path.join(RT.SITE, 'intervention', 'pathways.json')
OUT = RU.OUT
TR = 'rung'
GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
FRAC, DP = 'fractions-decimals-percentages', 'decimals-percents'
DP_RE = re.compile(r'decimal|percent|tenths|hundredths|thousandths', re.I)
DP_CODE = re.compile(r'\.NF\.C\.|\.NBT\.|\.RP\.')
FORMS = (('pre', 'Before', 'optional, before the first lesson of the step'),
         ('post', 'After · Form A', 'after the last lesson of the step'),
         ('postb', 'After · Form B', 'after the missed key skills are taught again'))
MAX_SKILLS = {'PK': 4, 'K': 5, 'G1': 6, 'G2': 6, 'G3': 7, 'G4': 7, 'G5': 7}
MIN_SKILLS = 3
EXIT = 0.8
RU.VNAME[TR] = 'Pathway'; RU.VSHORT[TR] = 'Step'           # the student page chip: never "intervention"
STUDENT_BAN = re.compile(r'\b(tests?|intervention|reteach\w*)\b|\blots of\b|\bhops?\b|—', re.I)
SEC_CSS = """
.bar.sec-grade { color: #111; border-width: 0; } .bar.sec-skill { background: #e3ecf7; color: #1f4e8c; border-width: 0; }
.scorestrip .sc { margin-right: 2.2mm; } .scorestrip .sbox { width: 8mm; }
.bar .tally { display: inline-block; margin-left: 3mm; font: 700 9pt Lexend, sans-serif; color: #c62828; }
"""


# ------------------------------------------------------------------ the pathway
KEPT_SHORT = {('Fractions, Decimals and Percentages', 'K'), ('Operations and Algebra', 'PK')}   # short step checks kept as they are (Tim, 13 Dec)

def pathways():
    return json.load(open(PATHWAYS, encoding='utf-8'))


def dp_part(st):
    if st.get('part'): return DP if st['part'] == 'decimals' else 'fractions'
    return DP if (DP_RE.search(st.get('title') or '') or DP_CODE.search(st.get('ccss') or '')) else 'fractions'


def rungs(want=None, grade=None):
    """every rung test: dict(sid, strand, name, grade, steps, slug, uid); G4 and G5 fractions split in two."""
    out = []
    for s in pathways()['strands']:
        for r in s['rungs']:
            g = r['grade']
            parts = [(s['id'], s['name'], r['steps'])]
            if s['id'] == FRAC and g in ('G4', 'G5'):
                parts = [(FRAC, 'Fractions', [x for x in r['steps'] if dp_part(x) != DP]),
                         (DP, 'Decimals and Percents', [x for x in r['steps'] if dp_part(x) == DP])]
            for sid, name, steps in parts:
                R = dict(sid=sid, strand=s['name'], name=name, grade=g, steps=steps, slug=f'rung-{sid}-{g.lower()}',
                         uid=f'RUNG.{sid}.{g}')
                if (not want or want in (sid, s['id'])) and (not grade or grade == g): out.append(R)
    return out


_LIDS = None


def lesson_by_id(i):
    global _LIDS
    if _LIDS is None:
        RU.load_lessons()
        import lessons as LS
        _LIDS = {L['id']: L for L in LS.LESSONS}
    return _LIDS.get(i)


def codes_of(s):
    return [c for c in re.split(r'[,;]\s*', s or '') if RU.CODE_RE.match(c)]


# Lessons the pathway places on a rung below their own CCSS codes (or with no code), by problem: the code printed when the
# lesson has no code at or below the rung's grade (13 Dec, step 3 known gaps: Multiplication and Division G1 and Operations
# and Algebra PK had no section). Only the problems listed make items there; the others (halving at G1: 3.OA.A.2) stay out.
PROB_CODES = {
    'G1_Doubling_and_halving': {'You Do 1': '1.OA.C.6', 'You Do 2': '1.OA.C.6', 'You Do 6': '1.OA.C.6, 1.NBT.C.4', 'Exit ticket 1': '1.OA.C.6'},
    'PK_Deepen_understanding': {'You Do 1': 'K.CC.B.5', 'You Do 2': 'K.CC.C.6', 'You Do 3': 'K.CC.B.5', 'You Do 4': 'K.CC.B.5',
                                'Exit ticket 1': 'K.CC.B.5'},
    'PK_Patterns_and_relationships': {'You Do 1': 'K.CC.B.5', 'You Do 2': 'K.MD.A.2', 'You Do 3': 'K.MD.A.2', 'You Do 4': 'K.MD.A.2',
                                      'Exit ticket 1': 'K.MD.A.2'},
}


def prob_codes(lid, g):
    """{problem label: [codes]} for a PROB_CODES lesson whose own codes do not fit grade g, else None."""
    m = PROB_CODES.get(lid)
    L = lesson_by_id(lid)
    if not m or not L: return None
    own = [c.strip() for c in (L.get('ccss') or '').split(',') if RU.CODE_RE.match(c.strip())]
    if any(RU.code_g(c) <= RU.gnum(g) for c in own): return None
    return {k: [c for c in codes_of(v) if RU.code_g(c) <= RU.gnum(g)] for k, v in m.items()}


def norm_code(c):
    """4.NF.B.3.b -> 4.NF.B.3.B: one way of writing a sub-standard on every page (the school list writes the capital)."""
    return re.sub(r'(\.\d+\.)([a-d])$', lambda m: m.group(1) + m.group(2).upper(), c)


def register(uid, R, kind, title, slug):
    RU.EXTRA_UNITS[uid] = dict(unit=uid, grade=R['grade'], strand=R['strand'], strand_slug=R['sid'], kind=kind, kind_title=title,
                               name=R['name'], code=f'{R["name"]} · {RU.GNAME[R["grade"]]} step', slug=slug,
                               ccss=sorted({c for st in R['steps'] for c in codes_of(st.get('ccss'))}), weeks='')


def step_lessons(uid, st, g, drop=()):
    """[(Lesson, candidates)] of a step whose problems make items; [(lesson id, why)] left out."""
    good, left = [], []
    for lid in st.get('lessons') or []:
        L = lesson_by_id(lid)
        if not L: left.append((lid, 'no lesson def')); continue
        if L.get('enrichment'): L = {k: v for k, v in L.items() if k != 'enrichment'}   # placed on this rung by the pathway
        if not os.path.isfile(os.path.join(RT.SITE, T.lesson_slug(L), 'index.html')): left.append((lid, 'not published')); continue
        lc = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
        lc += [c for c in codes_of(st.get('ccss')) if c not in lc]
        pc = prob_codes(lid, g)
        if pc:                    # the lesson's code: the one most of its problems test (each item prints its own)
            import collections
            lc = [collections.Counter(c for v in pc.values() for c in v[:1]).most_common(1)[0][0]]
        l = T.Lesson(L['title'], 0, L, True, lc)
        if not RU.item_codes(l, g, uid): left.append((lid, f'no CCSS code at or below {g}')); continue
        cands = [x for x in RU.lesson_candidates(l, uid) if (lid, x[1].label) not in drop and
                 len(CF.split(lid, x[1].label, x[2][0], x[1].mod)) == 1 and (not pc or pc.get(x[1].label))]
        if cands:
            good.append((l, cands)); mine = {x[1].label for x in cands}
            WIDE[(uid, lid)] = [x for x in RU.lesson_candidates(l, uid, wide=True) if x[1].label not in mine and (lid, x[1].label) not in drop and
                                len(CF.split(lid, x[1].label, x[2][0], x[1].mod)) == 1 and (not pc or pc.get(x[1].label))]
        else: left.append((lid, 'no problem makes a parallel item'))
    return good, left


# ------------------------------------------------------------------ parallel versions of one problem
def versions(uid, l, x, nf, rep=0, avoid=()):
    """nf versions [(d, info, P)] of a numbered problem, new numbers on each (rep > 0: another copy, new numbers again)."""
    u = RU.unit_info(uid); g = u['grade']
    sc, P, (dA, iA), (dB, iB) = x[:4]
    seen = [(LI.visible_numbers(d), LI.svg_numbers(d)) for d in avoid]
    vs = [(dA, iA, P), (dB, iB, P)] if rep == 0 else []
    maps = [iA['mapping'], iB['mapping']]
    seen += [(LI.visible_numbers(d), LI.svg_numbers(d)) for d, _, _ in vs]
    for k in range(12):
        if len(vs) >= nf: break
        d, i = LI.variant(P, g, u['strand'], l.L['title'], zlib.crc32(f'{RU.SALT}{l.L["id"]}|{P.label}|{rep}|{k}'.encode()), avoid=maps)
        if d is None or i.get('how') != 'numbers' or not RU.text_ok(d, g): continue
        if any(not isinstance(d.get(f) or '', str) for f in ('prompt', 'work', 'svg', 'a')): continue
        key = (LI.visible_numbers(d), LI.svg_numbers(d))
        maps.append(i['mapping'])
        if key in seen: continue
        seen.append(key); vs.append((d, i, P))
    return vs[:nf] if len(vs) >= nf else None


def as_lesson(uid, l, x, seed):
    """a problem with no number to change: as the lesson has it (choices in a new order for seed > 0)."""
    u = RU.unit_info(uid)
    if not seed: return x[2][0], x[2][1], x[1]
    d, i = LI.variant(x[1], u['grade'], u['strand'], l.L['title'], zlib.crc32(f'{RU.SALT}{l.L["id"]}|{x[1].label}|{seed}'.encode()))
    return (d, i, x[1]) if d is not None else (x[2][0], x[2][1], x[1])


WIDE = {}         # (uid, lesson id) -> its star 3 and multi-step problems, for a step that runs out of questions
AGAIN = set()     # (uid, lesson id, problem) a question a step had to ask again


def sig(d):
    """a question's words and picture: the same on two forms = the same question"""
    return tuple(re.sub(r'\s+', ' ', re.sub(r'id="[^"]*"|url\(#[^)]*\)', '', str(d.get(k) or ''))) for k in ('prompt', 'work', 'svg'))


def repeats(sl):
    """After A and After B of a skill ask the same question"""
    a, b = ({sig(vs[i][0]) for _l, vs in sl} for i in (1, 2))
    return bool(a & b)


def slots(uid, good, k, nf):
    """k items for one skill: [(lesson, [(d, info, P)] one per form)]. Numbered problems first (new numbers on every
    form); then problems with no number to change, a different problem on each form where the lesson has enough."""
    out, used = [], []
    num = [(l, x) for l, cands in good for x in cands if x[2][1]['how'] == 'numbers']
    for rep in range(k):
        for l, x in num:
            if len(out) >= k: break
            if rep and x not in used: continue
            v = versions(uid, l, x, nf, rep, [d for (ll, vv), xx in zip(out, used) if xx is x for d, _, _ in vv])
            if v: out.append((l, v)); used.append(x)
        if len(out) >= k: break
    need = k - len(out)
    if need:
        # 22 Dec: no question twice in Before, After A and After B while the step has another one: first the problems with no
        # number to change, then its numbered problems (new numbers each time), then its star 3 ones; only then one again
        seen = {sig(v[0]) for _l, vs in out for v in vs}
        good = sorted(good, key=lambda c: -(len(c[1]) + len(WIDE.get((uid, c[0].L['id']), []))))[:1]       # one lesson for the skill: the one with most problems
        plain_ = [(l, x) for l, cands in good for x in cands if x[2][1]['how'] != 'numbers']
        nums = [(l, x) for l, cands in good for x in cands if x[2][1]['how'] == 'numbers']
        nums.sort(key=lambda t_: any(t_[1] is y for y in used))
        wide = [(l, x) for l, _c in good for x in WIDE.get((uid, l.L['id']), [])]
        pool, turn = plain_ + nums + wide, {}
        if len(pool) < need: return out
        def one(l, x):                             # this problem as a question not asked yet, or None
            isn = x[2][1]['how'] == 'numbers'
            for t_ in range(24 if isn else 1):
                k_ = turn.get(id(x), 0); turn[id(x)] = k_ + 1
                v = as_lesson(uid, l, x, k_ * (1000 if isn and k_ else 1))
                if sig(v[0]) not in seen: return v
            return None
        def codes(l, v): return itemize(uid, 'post', 1, l, *v)['ccss'][:1]
        grid = [[None] * nf for _ in range(need)]
        order = ([1, 2, 0] if nf == 3 else list(range(nf)))      # After A and After B get their own questions first
        q = list(pool); again = 0
        for i in order:
            for j in range(need):
                v = None; lx = None
                want = grid[j][order[0]] and codes(*grid[j][order[0]])       # the same standard as this question on the other forms, when there is one
                if want: q.sort(key=lambda t_: codes(t_[0], (t_[1][2][0], t_[1][2][1], t_[1][1])) != want)
                for a_ in range(len(q)):
                    lx = q.pop(0); v = one(*lx)
                    if v and lx[1][2][1]['how'] == 'numbers': q.append(lx)       # it can come again, with new numbers
                    if v: break
                if not v:                          # nothing new left: a problem again, not one already on this form
                    here = {sig(g_[i][1][0]) for g_ in grid if g_[i]} | {sig(vs[i][0]) for _l, vs in out if len(vs) > i}
                    for a_ in range(len(pool)):
                        lx = pool[(again + a_) % len(pool)]; v = as_lesson(uid, lx[0], lx[1], turn.get(id(lx[1]), 0))
                        if sig(v[0]) not in here: break
                    again += a_ + 1; turn[id(lx[1])] = turn.get(id(lx[1]), 0) + 1
                    AGAIN.add((uid, lx[0].L['id'], lx[1][1].label))
                seen.add(sig(v[0])); grid[j][i] = (lx[0], v)
        for row in grid: out.append((row[0][0], [v for _l, v in row]))
    return out


FRAC1 = re.compile(r'^\s*(?:(\d+)\s+)?(\d+)/(\d+)(\s*[a-zA-Z]+(?:\s+[a-zA-Z]+)?)?\s*$')   # unit: km, square units


def simplest(a):
    """a key answer that is one fraction or mixed number not in simplest form: the answer with its simplest form
    (13 Dec, known gaps: "some fraction answers are not simplified"), e.g. 4/30 -> "4/30 = 2/15", 6/4 km -> "6/4 km = 1 1/2 km".
    Anything else: None."""
    m = FRAC1.match(str(a or ''))
    if not m: return None
    w, n, d, unit = int(m.group(1) or 0), int(m.group(2)), int(m.group(3)), (m.group(4) or '')
    if not d or math.gcd(n, d) == 1 or d in (10, 100, 1000): return None   # tenths and hundredths stay as written
    q, r = divmod(n, d); w += q
    if r == 0: s_ = f'{w}'
    else:
        k = math.gcd(r, d); s_ = (f'{w} ' if w else '') + f'{r // k}/{d // k}'
    s_ += unit
    return None if s_.replace(' ', '') == str(a).replace(' ', '') else f'{str(a).strip()} = {s_}'


def itemize(uid, form, n, l, d, info, P):
    g = RU.unit_info(uid)['grade']
    d = CF.prepare(l.L['id'], P.label, d)
    it = RU.make_item(uid, TR, form, n, l, P, d, info, g, 99)
    pc = prob_codes(l.L['id'], g)
    if pc and pc.get(P.label): it['ccss'] = pc[P.label][:2]
    it['ccss'] = [norm_code(c) for c in it['ccss']]
    ka = simplest(it.get('answer_full') or it.get('answer'))
    if ka and not re.search(r'equivalent|same as|=\s*$', RU.plain(it.get('prompt')), re.I):
        it['key_answer'] = ka
        if isinstance(it.get('accept'), list): it['accept'] = it['accept'] + [ka.split(' = ')[-1]]
    return RDE.fix_words(CF.apply(l.L['id'], P.label, it))


# ------------------------------------------------------------------ choosing the key skills
_STEPS = None


def earlier_steps(R):
    """the steps a thin rung builds on, from earlier rungs (requires, then the chain), nearest grade first, oldest first
    within a grade: they fill a rung that has too few steps of its own to make 3 key skills."""
    global _STEPS
    if _STEPS is None:
        _STEPS = {}
        for s in pathways()['strands']:
            for r in s['rungs']:
                for st in r['steps']: _STEPS.setdefault(st['step'], (r['grade'], st))
    here = {st['step'] for st in R['steps']}
    gi = GR.index(R['grade'])
    want = []
    for st in R['steps']:
        for q in (st.get('requires') or []) + [c['step'] for c in st.get('chain') or []]:
            if q not in here and q not in want and q in _STEPS and _STEPS[q][1].get('short') and GR.index(_STEPS[q][0]) < gi: want.append(q)
    want.sort(key=lambda q: -GR.index(_STEPS[q][0]))
    return [_STEPS[q][1] for q in want]


def spread(xs, n, code):
    """n of xs: one per standard first (pathway order), then evenly over the rung; kept in pathway order."""
    if len(xs) <= n: return list(xs)
    firsts = {}
    for x in xs: firsts.setdefault(code(x), x)
    if len(firsts) > n:          # QC 15 Dec: more standards than places: spread them over the whole rung, not the first n
        fs = list(firsts.values()); step = len(fs) / n
        pick = [fs[min(len(fs) - 1, int(i * step + step / 2))] for i in range(n)]
        return [x for x in xs if x in pick]
    pick, seen = [], set()
    for x in xs:
        c = code(x)
        if c not in seen and len(pick) < n: pick.append(x); seen.add(c)
    rest = [x for x in xs if x not in pick]
    step = len(rest) / max(1, n - len(pick))
    for i in range(n - len(pick)): pick.append(rest[min(len(rest) - 1, int(i * step + step / 2))])
    return [x for x in xs if x in pick]


def base_code(st, g):
    cs = codes_of(st.get('ccss'))
    og = [c for c in cs if RU.on_grade(c, g)]
    return RT.base_code((og or cs or [st['step']])[0])


def plan(R, drop=()):
    g, uid = R['grade'], R['uid']
    register(uid, R, 'rung', 'Step check', R['slug'])
    RU.SALT = f'rung|{uid}|'
    steps = [st for st in R['steps'] if st.get('short')]        # only what the Short path teaches (Tim, 22 Dec)
    crit = [st for st in steps if st.get('critical')]
    req = {q for st in crit for q in st.get('requires') or []}
    pre_ = [st for st in steps if not st.get('critical') and st['step'] in req]
    core = [st for st in steps if not st.get('critical') and st not in pre_]
    skills, notes = [], []
    def take(group, role, limit):
        ok = []
        for st in group:
            good, left = step_lessons(uid, st, g, drop)
            sl = slots(uid, good, 2, 3) if good else []
            if len(sl) == 2: ok.append(dict(step=st, role=role, slots=sl, thin=repeats(sl)))
            else: notes.append(dict(step=st['step'], role=role, why='; '.join(f'{a}: {b}' for a, b in left) or 'only one problem makes an item'))
        for x in [x for x in ok if x['thin']]:        # its After A and After B would ask the same question: another step of the same standard instead
            if len(ok) > min(limit, 3) and any(not y['thin'] and base_code(y['step'], g) == base_code(x['step'], g) for y in ok):
                ok.remove(x); notes.append(dict(step=x['step']['step'], role=role, why='too few questions for three different forms'))
        return spread(ok, limit, lambda s: base_code(s['step'], g))
    skills = take(crit, 'key skill', MAX_SKILLS[g])
    n_crit = len(skills)
    if len(skills) < MIN_SKILLS: skills += take(pre_, 'prerequisite', MIN_SKILLS - len(skills))
    if len(skills) < MIN_SKILLS: skills += take(core, 'core step', MIN_SKILLS - len(skills))
    if len(skills) < MIN_SKILLS:                      # 13 Dec: the rung's optional steps, then the steps it builds on
        opt = [st for st in steps if st not in crit and st not in pre_ and st not in core]
        skills += take(opt, 'step on this rung', MIN_SKILLS - len(skills))
    if len(skills) < MIN_SKILLS:
        skills += take(earlier_steps(R), 'earlier step', MIN_SKILLS - len(skills))
    order = {st['step']: i for i, st in enumerate(steps)}
    early = {st['step']: i for i, st in enumerate(earlier_steps(R))}
    skills.sort(key=lambda s: (s['step']['step'] in order, order.get(s['step']['step'], early.get(s['step']['step'], 0))))
    forms = {f: [] for f, _, _ in FORMS}
    for k, s in enumerate(skills, 1):
        for l, vs in s['slots']:
            for (f, _, _), (d, info, P) in zip(FORMS, vs):
                it = itemize(uid, f, len(forms[f]) + 1, l, d, info, P)
                it.update(skill=k, step=s['step']['step'], step_title=s['step']['title'], role=s['role'])
                forms[f].append(it)
    ls = list({l.L['id']: l for s in skills for l, _ in s['slots']}.values())
    return dict(R=R, uid=uid, skills=skills, n_crit=n_crit, n_crit_all=len(crit), notes=notes, forms=forms, lessons=ls,
                by={TR: ls}, tw=99, twall={TR: 99}, untested=[])


# ------------------------------------------------------------------ gate
def gate_forms(uid, forms, by, pairs, label=None):
    """render_unit_test.gate on each pair of parallel forms (the second form of a pair checked in full)."""
    F = []
    for a, b in pairs:
        G = RU.gate(uid, TR, {'pre': forms[a], 'post': forms[b]}, by, {TR: 99}, [])
        for f in G:
            if f['rule'] == 'time': continue
            if f['rule'] == 'alignment' and re.search(r'is a (PK|K|G\d) lesson, not', f['msg']):
                f['level'] = 'WARN'; f['msg'] += ' (placed on this rung by the pathway)'
            w = f['where']
            if re.search(r' pre( \d+)?$', w):
                if a != FORMS[0][0] and a != pairs[0][0]: continue        # checked in the first pair
                w = re.sub(r' pre( \d+)?$', lambda m: f' {(label or {}).get(a, a)}{m.group(1) or ""}', w)
            elif re.search(r' post( \d+)?$', w): w = re.sub(r' post( \d+)?$', lambda m: f' {(label or {}).get(b, b)}{m.group(1) or ""}', w)
            elif f['rule'] == 'parallel':
                f['msg'] = f'{a} and {b}: ' + f['msg']
                w = re.sub(r' (\d+)$', lambda m: f' {(label or {}).get(b, b)} {m.group(1)}', w)
            f['where'] = w
            F.append(f)
    for f_, its in forms.items():
        for it in its:
            txt = ' '.join(RU.plain(it.get(k)) for k in ('prompt', 'work', 'a'))
            for a in (it['answer'], it['form_answer']):          # a key cut short at a bracket: "3 × (7 + 5)" -> "3 ×"
                if re.search(r'\S\s*[×÷+−=-]\s*$|^\s*$', str(a)): F.append(dict(level='FAIL', where=f'{uid} {(label or {}).get(f_, f_)} {it["n"]}',
                                                                           rule='answer', msg=f'answer cut short: "{a}"'))
            m = STUDENT_BAN.search(txt)
            if m: F.append(dict(level='FAIL', where=f'{uid} {(label or {}).get(f_, f_)} {it["n"]}', rule='language', msg=f'"{m.group(0)}" on the page'))
    seen, out = set(), []
    for f in F:
        k = (f['level'], f['where'], f['rule'], f['msg'])
        if k not in seen: seen.add(k); out.append(f)
    return out


def bad_items(F, forms, label=None):
    inv = {v: k for k, v in (label or {}).items()}
    out = set()
    for f in F:
        if f['level'] != 'FAIL': continue
        m = re.match(r'.* (\S+) (\d+)$', f['where'])
        if not m: continue
        its = forms.get(inv.get(m.group(1), m.group(1))) or []
        k = int(m.group(2)) - 1
        if 0 <= k < len(its): out.add((its[k]['lesson'], its[k]['source']))
    return out


def student_words(html):
    txt = re.sub(r'<(style|script|template)\b.*?</\1>', ' ', html, flags=re.S)
    heads = ' '.join(re.findall(r'<template id="(?:headTpl|footTpl)">(.*?)</template>', html, flags=re.S))
    txt = H.unescape(re.sub(r'<[^>]+>', ' ', txt + ' ' + heads))
    txt = re.sub(r'\bStrand placement test\b', ' ', txt)     # Tim 16 Dec: the name he chose for the strand tests
    return sorted({m.group(0).lower() for m in STUDENT_BAN.finditer(txt)})


# ------------------------------------------------------------------ the printed page (shared with render_strand_test.py)
def page_html(uid, g_scale, title, sub, foot, sections, key, ccss_on_paper=True, score='', chip=None, keep=False):
    """sections: [(bar class, bar label html, hint, colour or None, items)]; the lesson-sheet look, big blue numbers."""
    G_ = RU.GNAME[g_scale]
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{RT.GRADE_COLOR.get(chip, "#1f4e8c")}">'
            + (f'<span class="gchip" style="background:{RT.GRADE_COLOR[chip]}">{RU.GNAME[chip]}</span>' if chip else '')
            + f'{title}{" · ANSWER KEY" if key else ""}<small>{sub}</small></div>')
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{R2._cap_minh(inner)}</div>')
    blk(f'<div class="scorestrip">{score}</div>')
    n = 0
    for cls, label, hint, col, its in sections:
        cells = []
        for it in its:
            c = RU.cell(it, n + 1, n, key)
            if not ccss_on_paper and not key:
                c = re.sub(r'<span class="ccss qc">.*?</span>', '', c, count=1)
                c = re.sub(r'<div class="ccssl"><span class="ccss"[^>]*>.*?</span></div>', '', c, count=1)
                c = re.sub(r'<span class="ccss" style="float:right[^"]*">.*?</span>', '', c, count=1)
            cells.append(c); n += 1
        rs = RT.rows_of(cells, G_)
        sty = f' style="background:{col}"' if col else ''
        bar = f'<div class="bar {cls}"{sty}>{label}<span class="hint">{hint}</span></div>'
        if keep: blk(bar + ''.join(rs), grow=True)          # a key skill's 2 questions stay on one page
        else:
            blk(bar + rs[0], grow=True)
            for x in rs[1:]: blk(x, grow=True)
    pool = ''.join(blocks)
    if key: pool = RU.fill_keys(pool, [it for _c, _l, _h, _col, its in sections for it in its])   # QC 15 Dec: answers in their boxes
    pk = g_scale == 'PK'
    style = (css + R2.LAYOUT_CSS + R2.GRADE_CSS + (R2.PK_CSS if pk else '') + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + RU.CSS3
             + (RU.KEY_DGT_CSS if key else '') + RDE.NUM_CSS + SEC_CSS)
    body = f'pk fillg {R2.GRADE_SCALE["PK4"]}' if pk else RT._grade_body(g_scale)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{body}">'
            f'<template id="headTpl">{head}</template><template id="footTpl"><span>{foot}</span></template>'
            f'<div id="pages"></div><div id="pool">{pool}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def clear(d):
    """a folder rebuilt: its old files, pictures and paper cut-outs (paper_cutouts.py makes them again) go."""
    import shutil
    for f in glob.glob(os.path.join(d, '*')):
        if os.path.isfile(f): os.remove(f)
    for sub in ('img', 'paper'):
        if os.path.isdir(os.path.join(d, sub)): shutil.rmtree(os.path.join(d, sub))


def print_form(d, base, sh, kh, notes, cap, design, uid, g_name, its, fc, report):
    """student PDF + key PDF (answers, then the teacher pages), HTML copies, the layout check. Returns pages."""
    os.makedirs(d, exist_ok=True)
    pdf = os.path.join(d, f'{base}.pdf'); kpdf = os.path.join(d, f'{base}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, cap, pdf, kpdf, fc, design)
    npdf = os.path.join(d, f'{base}-key-notes.pdf')
    ndoc = RT.render_notes(notes, npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{base}-key.pdf'))
    os.replace(os.path.join(d, f'{base}-key-answers.html'), os.path.join(d, f'{base}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{base}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    import assessment_space as AS
    for x in (f'{base}.html', f'{base}-key.html'): AS.one(os.path.join(d, x), fc, pdf=True)
    import check_test_layout as CL
    r = CL.check_one(dict(unit=uid, test=base, pdf=pdf, html=sh, pages=rep['pages'], cap=cap, design=design, rep=rep,
                          doc=doc, kdoc=kdoc, items=len(its), grade=g_name, its=its))
    for x in r['findings']:
        if x['rule'] == 'calc' and x['level'] == 'FAIL': x['level'] = 'WARN'; x['msg'] += ' (assessment: WARN)'
    words = student_words(open(os.path.join(d, f'{base}.html'), encoding='utf-8').read())
    if words: r['findings'].append(dict(level='FAIL', page=0, label='', rule='words', msg=f'student page says {", ".join(words)}'))
    report.append(r)
    return rep['pages']


# ------------------------------------------------------------------ the rung's pages
def skill_label(s):
    st = s['step']
    return f'{H.escape(st["title"])} <span style="color:#555">({H.escape(", ".join(codes_of(st.get("ccss"))) or "no code")})</span>'


def rung_html(P, form, key, keep=True):
    R = P['R']; g = R['grade']
    its = P['forms'][form]
    secs = []
    for k, s in enumerate(P['skills'], 1):
        si = [it for it in its if it['skill'] == k]
        lab = f'Skill {k}' + (f': {H.escape(s["step"]["title"])}<span class="tally">___ of 2 (1 of 2 passes)</span>' if key else '')
        secs.append(('sec-skill', lab, '' if key else '2 questions.', None, si))
    fname = dict((f, n) for f, n, _ in FORMS)[form]
    title = f'Step check: {H.escape(R["name"])}'
    sub = f'<span class="frm">{fname}</span>{RU.GNAME[g]} step'
    foot = f'{RU.GNAME[g]} step · {H.escape(R["name"])} · Step check · {fname}'
    ra = 'The teacher reads every question aloud.' if g in RU.READ_ALOUD else 'You may ask for any question to be read aloud.'
    score = f'<span class="sc"><b>Score</b> <span class="sbox"></span>/ {len(its)}</span><span class="ra">{ra}</span>'
    return page_html(P['uid'], g, title, sub, foot, secs, key, True, score, chip=g, keep=keep)


def rung_notes(P, form):
    R = P['R']; g = R['grade']; its = P['forms'][form]; n = len(its)
    fname = dict((f, x) for f, x, _ in FORMS)[form]
    bar = math.ceil(EXIT * n - 1e-9)
    when = {'pre': 'Optional baseline: give it on the first day of the step, before the first lesson. It does not decide anything; '
                   'it shows which key skills a student already has.',
            'post': 'Give it after the last lesson of the step.',
            'postb': 'Give it to a student who missed the exit bar on Form A, after you teach again the key skills they missed.'}[form]
    ra = 'Read every question aloud. ' if g in RU.READ_ALOUD else 'Read any question aloud when a student asks. '
    roles = sorted({s['role'] for s in P['skills']})
    src = ('the critical steps of the rung' if roles == ['key skill'] else
           'the critical steps of the rung, with ' + ' and '.join(r + 's' for r in roles if r != 'key skill') +
           ' because the rung has too few critical steps that make a question')
    tally = ''.join(f'<tr><td class="n">{k}</td><td>{skill_label(s)}<br><span style="color:#555">{s["role"]}</span></td>'
                    f'<td>{", ".join(str(it["n"]) for it in its if it["skill"] == k)}</td>'
                    f'<td style="font-size:12pt">&#9633; 0 &nbsp; &#9633; 1 &nbsp; &#9633; 2</td><td style="font-size:12pt">&#9633; passed</td></tr>'
                    for k, s in enumerate(P['skills'], 1))
    exitbox = (f'<div style="border:2px solid #c62828;border-radius:3mm;padding:2mm 3mm;margin:2mm 0"><b style="font-size:11pt">Exit bar: move up a step when BOTH are true</b>'
               f'<ol style="margin:1mm 0 0 5mm;padding:0"><li><b>80% overall:</b> at least <b>{bar} of {n}</b> right.</li>'
               f'<li><b>Every key skill passed:</b> at least <b>1 of its 2</b> questions right (the tally below).</li></ol>'
               f'Not met: teach again the key skills not passed, then give <b>Form B</b> (the same key skills again). '
               f'Total right <span style="display:inline-block;width:14mm;border-bottom:1px solid #111">&nbsp;</span> / {n}'
               f' &nbsp; &#9633; 80% met &nbsp; &#9633; every key skill passed &nbsp; &#9633; move up</div>'
               f'<table class="kt"><tr><th style="width:9mm">Skill</th><th>Key skill (pathway step, CCSS)</th><th style="width:26mm">Questions</th>'
               f'<th style="width:50mm">Right (check one)</th><th style="width:28mm">1 of 2 or more</th></tr>{tally}</table>')
    rows = []
    for it in its:
        acc = ' · '.join(H.escape(a) for a in RU.key_accept(it))
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(RDE.show_title(it["lesson_title"]))}</a>'
        rows.append(f'<tr><td class="n">{it["n"]}</td><td>{it["skill"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                    f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td>'
                    f'<td>{link}<br><span style="color:#555">{H.escape(it["source"])}, {H.escape(it["how"])}</span></td><td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:9mm">Skill</th><th style="width:28mm">Answer</th><th style="width:34mm">Counts as right</th>'
            '<th style="width:20mm">CCSS</th><th style="width:52mm">Source lesson (problem)</th><th>Read-aloud line</th></tr>')
    lead = (f'<p class="lead"><b>{RU.GNAME[g]} step of the {H.escape(R["strand"])} pathway'
            f'{": " + H.escape(R["name"]) if R["name"] != R["strand"] else ""}.</b> {len(P["skills"])} key skills from {src}; '
            f'2 questions per key skill, grouped; Before, Form A and Form B test the same skills with the same lessons (new numbers, or '
            f'another problem of the same lesson when it has no number to change). {when} '
            f'About {round(n * RU.MIN_PER_ITEM[g])} minutes, no timer, no calculator.</p>'
            f'<ul class="rules"><li>{ra}Point to the pictures; do not read out numbers that are only in a picture.</li>'
            f'<li><b>Score:</b> 1 point per question; a question with 2 or more boxes scores 1 only when every box is right. <b>Levels:</b> <b>At Target</b> 80% or more, <b>Approaching</b> 60 to 79%, <b>Emerging</b> 59% or less.</li></ul>')
    title = f'Step check: {H.escape(R["name"])} · {RU.GNAME[g]} step · {fname} · Key'
    scols = ''.join(f'<th>S{k}<br>/ 2</th>' for k in range(1, len(P['skills']) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(P["skills"]) + 2)}</tr>' for _ in range(16))
    rec = (f'<div class="pg"><h1>{title}: class record<small>Right out of 2 per key skill. Exit bar: {bar} of {n} and every key skill 1 or more. '
           f'First names or class numbers only.</small></h1><table class="rec"><tr><th class="nm">Student (first name or number)</th>{scols}'
           f'<th>Total<br>/ {n}</th><th>Exit bar met</th></tr>{body}</table></div>')
    return (f'<h1>{title}<small>{R["slug"]} · exit bar, key skill tally, answers, CCSS, source lessons, read-aloud</small></h1>{lead}{exitbox}'
            f'<div class="pg"><h2>Answers</h2><table class="kt">{head}{"".join(rows)}</table></div>{rec}')


# ------------------------------------------------------------------ one rung
def run(R, check_only, fc, report):
    label = {f: f for f, _, _ in FORMS}
    drop, dropped = set(), {}
    for _try in range(5):
        P = plan(R, drop)
        if not P['skills']: break
        F = gate_forms(P['uid'], P['forms'], P['by'], [('pre', 'post'), ('post', 'postb')], label)
        bad = bad_items(F, P['forms'], label) - drop
        if not bad: break
        for b in bad: dropped[f'{b[0]} {b[1]}'] = '; '.join(sorted({f['rule'] for f in F if f['level'] == 'FAIL'}))
        drop |= bad
    name = f'{R["sid"]} {R["grade"]}'
    if not P['skills']:
        print(f'NO TEST  {name}: no step makes 2 parallel items ({len(R["steps"])} steps)', flush=True)
        return dict(R=R, P=P, test=False, fail=0, why='no step of the rung makes 2 parallel items')
    nf = sum(f['level'] == 'FAIL' for f in F)
    P.update(gate=dict(fail=nf, warn=len(F) - nf, findings=F), dropped=dropped)
    n = len(P['forms']['post'])
    nn = sum(it['how'] == 'numbers changed' for it in P['forms']['post'])
    print(f"{'FAIL' if nf else 'PASS'}  {name:<40} {len(P['skills'])} skills ({P['n_crit']} critical of {P['n_crit_all']}), {n} items "
          f"({nn} new numbers)  ({nf} FAIL, {len(F) - nf} WARN, {len(dropped)} dropped)", flush=True)
    for f in F:
        if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<30} {f['msg']}")
    if check_only or nf: return dict(R=R, P=P, test=not nf, fail=nf)
    d = os.path.join(OUT, R['slug'])
    clear(d)
    g = R['grade']
    cap = max(2, math.ceil(n / (2 if g in ('PK', 'K', 'G1', 'G2') else 2.5))); design = max(2, math.ceil(n / 4))
    for keep in (True, False):           # a key skill's 2 questions on one page; when that overflows a page, they may split
        P['pages'] = {}; lf = 0; n0 = len(report)
        for form, _, _ in FORMS:
            P['pages'][form] = print_form(d, f'{TR}-{form}', rung_html(P, form, False, keep), rung_html(P, form, True, keep), rung_notes(P, form),
                                          cap, design, P['uid'], RU.GNAME[g], P['forms'][form], fc, report)
            lf += sum(1 for x in report[-1]['findings'] if x['level'] == 'FAIL')
        if not lf or not keep: break
        print(f'    layout FAIL with each key skill kept on one page: printed again without', flush=True)
        del report[n0:]
    RU.FORMS = FORMS
    try:
        for f in glob.glob(os.path.join(d, 'img', '*.png')): os.remove(f)
        byid = {it['id']: it for f, _, _ in FORMS for it in P['forms'][f]}
        imgs = RU.export_images(P['uid'], byid, fc)
        for i, it in byid.items(): it['image'] = imgs.get(i)
        data = RU.forms_json(P['uid'], {TR: P})
    finally:
        RU.FORMS = (('pre', 'Pre-assessment', 'Before the unit'), ('post', 'Post-assessment', 'After the unit'))
    v = data['versions'][TR]; v.pop('test_week', None); v['name'] = 'Pathway step check'
    for f, _, _ in FORMS:
        for x, it in zip(v['forms'][f]['items'], P['forms'][f]): x.update(skill=it['skill'], step=it['step'])
    data.update(kind='rung', unit=P['uid'], strand=R['strand'], strand_slug=R['sid'], rung=g, part=R['name'],
                exit_bar=dict(overall=EXIT, per_skill='at least 1 of 2 right'),
                about='Pathway step check (rung) items for the Forms generator: blank items and keys only, no student data. Three '
                      'parallel forms (pre optional, post Form A, post Form B); 2 items per key skill. Built by lessons/_kit/render_rung_test.py.',
                key_skills=[dict(skill=k, step=s['step']['step'], title=s['step']['title'], ccss=s['step'].get('ccss'), role=s['role'],
                                 lessons=s['step'].get('lessons') or []) for k, s in enumerate(P['skills'], 1)],
                not_used=P['notes'], dropped=P['dropped'])
    json.dump(data, open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import fix_test_keys as TK; TK.fix_built(d)     # corrections found when every question was solved fresh (22 Dec)
    return dict(R=R, P=P, test=True, fail=nf, layout_fail=lf)


# ------------------------------------------------------------------ review page, index.json, report
def built():
    out = []
    for R in rungs():
        p = os.path.join(OUT, R['slug'], 'items.json')
        if os.path.isfile(p):
            d = json.load(open(p, encoding='utf-8'))
            if d.get('kind') == 'rung' and 'key_skills' in d: out.append(d)
    return out


def write_page():
    D = built()
    have = {d['slug'] for d in D}
    missing = [f'{R["name"]} {R["grade"]}' for R in rungs() if R['slug'] not in have]
    rows, ent = [], []
    for d in D:
        v = d['versions'][TR]; fx = v['forms']
        files = {'pre': dict(paper=fx['pre']['paper'], key=fx['pre']['key']),
                 'post_B': dict(paper=fx['postb']['paper'], key=fx['postb']['key']),      # before post: the site's pick() keeps post = Form A
                 'post': dict(paper=fx['post']['paper'], key=fx['post']['key'])}
        ent.append(dict(kind='rung', strand=d['strand_slug'], strand_slug=d['strand_slug'], strand_name=d['strand'], part=d['part'],
                        grade=d['rung'], items=f'{d["slug"]}/items.json', key_skills=[k['step'] for k in d['key_skills']],
                        questions=len(fx['post']['items']), files=files, pages={f: x.get('pages') for f, x in fx.items()}))
        rows.append(f'<tr><td>{H.escape(d["part"])}</td><td><span class="g" style="background:{RT.GRADE_COLOR[d["rung"]]}">{d["rung"]}</span></td>'
                    f'<td class="files"><a href="{fx["pre"]["paper"]}">Before</a><a href="{fx["pre"]["key"]}">key</a> '
                    f'<a href="{fx["post"]["paper"]}">Form A</a><a href="{fx["post"]["key"]}">key</a> <a href="{fx["postb"]["paper"]}">Form B</a>'
                    f'<a href="{fx["postb"]["key"]}">key</a><br><span class="muted">{len(d["key_skills"])} key skills · {len(fx["post"]["items"])} questions · '
                    f'<a href="{d["slug"]}/items.json">items.json</a></span></td></tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Pathway Step Checks Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}</style></head><body><main>'
            f'<h1>Pathway step checks (rung assessments)</h1><p class="sub">Per strand and grade step: Before (optional), After Form A and After '
            f'Form B, 2 questions per key skill (critical step). Exit bar: 80% and every key skill 1 of 2. {len(D)} steps. '
            f'Built {time.strftime("%Y-%m-%d")}.</p><div class="wrap"><table><tr><th>Strand</th><th>Step</th><th>Files</th></tr>{"".join(rows)}</table></div>'
            f'<h2>Steps with no check</h2><p>{H.escape(", ".join(missing)) or "None."}</p></main></body></html>')
    open(os.path.join(OUT, 'rung-tests.html'), 'w', encoding='utf-8').write(page)
    import add_sitefb; add_sitefb.add(os.path.join(OUT, 'rung-tests.html'))     # Help and Feedback buttons: a rebuilt page keeps them
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    data['rung_tests'] = dict(about='Pathway step checks (rung assessments): per strand and grade step, pre (optional), post Form A, post Form B '
                                    '(files post_B), 2 items per key skill; exit bar 80% and every key skill 1 of 2. Built by '
                                    'lessons/_kit/render_rung_test.py.', generated=time.strftime('%Y-%m-%d'), rungs=ent, no_test=missing)
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return len(D), missing


# ------------------------------------------------------------------ lessons/tests/STRAND_RUNG_REPORT.md
def write_report(deleted=()):
    """counts, rungs with too few critical lessons, gate and layout results, from the built items.json and the
    layout-rung-*.json / layout-strand-all.json summaries of the last runs."""
    import collections
    lay, gate = {}, {}
    for p in sorted(glob.glob(os.path.join(OUT, 'layout-rung-*.json')), key=os.path.getmtime):      # the latest run last
        x = json.load(open(p))
        if isinstance(x, dict) and 'gate' in x:
            lay.update(x.get('layout', {}))
            for g in x['gate']: gate[g['rung']] = g
    S = json.load(open(os.path.join(OUT, 'layout-strand-all.json'))) if os.path.isfile(os.path.join(OUT, 'layout-strand-all.json')) else {}
    L = ['# Placement checks (strand) and step checks (rung): build report', '',
         f'Built {time.strftime("%Y-%m-%d")} by `lessons/_kit/render_strand_test.py` and `lessons/_kit/render_rung_test.py` from '
         '`lessons/intervention/pathways.json` (8 strands; Fractions, Decimals and Percentages split at G4 and G5 into Fractions and '
         'Decimals and Percents for the step checks). Student pages say "Placement check" and "Step check" (never test, intervention '
         'or reteach); the teacher keys keep the words strand assessment and rung.', '']
    # strands
    st_rows, n_si = [], 0
    for s in pathways()['strands']:
        p = os.path.join(OUT, f'strand-{s["id"]}', 'items.json')
        if not os.path.isfile(p): st_rows.append(f'| {s["name"]} | not built | | | | |'); continue
        d = json.load(open(p, encoding='utf-8'))
        secs = d['forms']['A']['sections']
        n = sum(len(x['items']) for x in secs); n_si += n
        nn = sum(1 for x in secs for it in x['items'] if it['how'] == 'numbers changed')
        miss = S.get(s['id'], {}).get('missing', [])
        lw = [v for k, v in S.get('layout', {}).items() if k.startswith(f'strand-{s["id"]} ')]
        st_rows.append(f'| {s["name"]} | {" ".join(f"{x["grade"]}:{len(x["items"])}" for x in secs)} | {n} | {nn} | '
                       f'{d["gate"]["fail"]} / {d["gate"]["warn"]} | {" / ".join(str(v["pages"]) for v in lw)} | '
                       f'{", ".join(miss) or "none"} |')
    L += ['## Placement checks (strand assessments)', '',
          f'{len(st_rows)} strands, Forms A and B ({2 * len(st_rows)} forms), {n_si} questions per form in all. 3 questions per grade from '
          'the critical steps of each grade rung (prerequisites, then core steps, when a rung has fewer than 3 that make a question).', '',
          '| Strand | Questions per grade | Per form | New numbers | Gate FAIL / WARN | Pages A / B | Rungs with no section |',
          '|---|---|---|---|---|---|---|'] + st_rows + ['']
    # rungs
    rows, few, cap, nq, nforms, nn_all = [], [], [], 0, 0, 0
    for R in rungs():
        g = gate.get(R['uid'], {})
        p = os.path.join(OUT, R['slug'], 'items.json')
        d = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else None
        if not d or 'key_skills' not in d:
            rows.append(f'| {R["name"]} | {R["grade"]} | no check | | | | | {g.get("n_crit_all", "")} critical steps |')
            few.append(f'- **{R["name"]} {R["grade"]}**: no check ({len(R["steps"])} steps; '
                       + ('; '.join(f'{x["step"]}: {x["why"]}' for x in g.get('not_used', [])) or 'no step makes 2 parallel questions') + ')')
            continue
        fx = d['versions'][TR]['forms']
        n = len(fx['post']['items']); nq += 3 * n; nforms += 3
        nn = sum(1 for it in fx['post']['items'] if it['how'] == 'numbers changed'); nn_all += nn
        ks = d['key_skills']; nc = sum(1 for k in ks if k['role'] == 'key skill')
        pages = ' / '.join(str(lay.get(f'{R["uid"]} rung-{f}', {}).get('pages', '?')) for f in ('pre', 'post', 'postb'))
        lf = sum(len(lay.get(f'{R["uid"]} rung-{f}', {}).get('fail', [])) for f in ('pre', 'post', 'postb'))
        gt = d['versions'][TR]['gate']
        rows.append(f'| {R["name"]} | {R["grade"]} | {len(ks)} | {nc} of {g.get("n_crit_all", "?")} | {n} | {nn} | {pages} | '
                    f'gate {gt["fail"]} FAIL {gt["warn"]} WARN; layout {lf} FAIL |')
        if nc < MIN_SKILLS:
            filled = [f'{k["step"]} ({k["role"]})' for k in ks if k['role'] != 'key skill']
            few.append(f'- **{R["name"]} {R["grade"]}**: {nc} critical step(s) make questions'
                       + (f'; filled with {", ".join(filled)}' if filled else '; nothing else on the rung makes questions') + '.'
                       + (' Kept as it is (Tim, 13 Dec): it only checks what the step teaches.' if (R['name'], R['grade']) in KEPT_SHORT else ''))
        if g.get('n_crit_all', 0) > nc and nc >= MIN_SKILLS:
            cap.append(f'- {R["name"]} {R["grade"]}: {nc} of {g["n_crit_all"]} critical steps (cap {MAX_SKILLS[R["grade"]]}, one per standard first)')
    L += ['## Step checks (rung assessments)', '',
          f'{len(rows)} rungs (8 strands, G4 and G5 Fractions split in two), {sum(1 for r in rows if "no check" not in r)} with a check; '
          f'3 forms each (Before, After Form A, After Form B): {nforms} forms, {nq} questions in all ({nn_all} of the Form A questions with new '
          f'numbers; the rest are lesson problems with no number to change, a different problem of the same lesson on each form where the '
          f'lesson has enough). 2 questions per key skill. Exit bar: 80% and every key skill 1 of 2.', '',
          '| Strand | Grade | Key skills | Critical used | Questions per form | New numbers | Pages pre / A / B | Gate |',
          '|---|---|---|---|---|---|---|---|'] + rows + ['',
          '## Rungs with too few critical Short path lessons', '',
          f'A rung needs {MIN_SKILLS} key skills. Under that, the steps a critical step requires '
          'and then the other Short path steps of the rung fill in; a rung where nothing makes 2 parallel questions has no check.', ''] + few + ['',
          '## Rungs with more critical steps than fit', '',
          f'At most {", ".join(f"{k} {v}" for k, v in MAX_SKILLS.items())} key skills (2 questions each), every standard of the rung first, then '
          'spread over the rung. The other critical steps are taught but not on the check.', ''] + cap + ['']
    # gate details
    rule = collections.Counter(); drops = []; same = collections.Counter()
    for R in rungs():
        p = os.path.join(OUT, R['slug'], 'items.json')
        if not os.path.isfile(p): continue
        d = json.load(open(p, encoding='utf-8'))
        for f in d['versions'][TR]['gate']['findings']: rule[(f['level'], f['rule'])] += 1
        for k, v in (d.get('dropped') or {}).items(): drops.append(f'- {R["name"]} {R["grade"]}: `{k}` ({v})')
        fx = d['versions'][TR]['forms']
        for a, b in (('pre', 'post'), ('post', 'postb')):
            same[a + '/' + b] += sum(1 for x, y in zip(fx[a]['items'], fx[b]['items']) if (x['prompt'], x['paper_answer']) == (y['prompt'], y['paper_answer']))
    lay_fail = sorted(f'- {k}: {"; ".join(v["fail"])}' for k, v in lay.items() if v.get('fail'))
    L += ['## Gate results', '',
          'Gates: `render_unit_test.gate` (every item from a lesson of the step, CCSS at or below the grade and in the school list, answers '
          'recomputed: every number sentence true in the lesson problem stays true, Form A and Form B / Before differ, language), the extra '
          'wording rules (groups of, jumps, no em dash, no test / intervention / reteach on the student page, checked on the printed HTML too), '
          'and `check_test_layout.py` (overflow, box sizes, one cell per question, pages).', '',
          'Rung findings by rule: ' + ', '.join(f'{lv} {r} {n}' for (lv, r), n in sorted(rule.items())) + '.', '',
          'Questions with the same prompt and answer on two forms (a lesson problem with no number to change and too few other problems '
          f'in its lesson; choices in a new order where it has choices): Before / Form A {same["pre/post"]}, Form A / Form B {same["post/postb"]}.', '',
          'Problems dropped by the gate and replaced:', ''] + (drops or ['- none']) + ['', 'Layout FAIL findings:', ''] + (lay_fail or ['- none']) + ['']
    if deleted: L += ['## Deleted output folders (strands / rungs that no longer exist or have no check)', ''] + [f'- `lessons/tests/{x}/`' for x in deleted] + ['']
    open(os.path.join(OUT, 'STRAND_RUNG_REPORT.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def same_questions(r, R):
    """--changed: the step check on disk already asks what the builder would ask now (words, answer and picture)"""
    try: v = list(json.load(open(os.path.join(OUT, R['slug'], 'items.json'), encoding='utf-8'))['versions'].values())[0]['forms']
    except Exception: return False
    for f, _, _ in FORMS:
        a = [(it['prompt'], str(it['source']), str(it['svg'] or '')) for it in r['P']['forms'][f]]
        h = open(os.path.join(OUT, R['slug'], f'rung-{f}.html'), encoding='utf-8').read()
        b = [(x['prompt'], str(x['source_lesson']['problem'])) for x in v[f]['items']]
        if len(a) != len(b) or any(x[1] != y[1] or RU.plain(x[0]) != RU.plain(y[0]) for x, y in zip(a, b)): return False
        words = lambda s: collections.Counter(re.findall(r'<text [^>]*>([^<]*)</text>', s))
        if words(''.join(x[2] for x in a)) - words(h): return False
    return True


def main(argv):
    if '--page' in argv: print(write_page()); return 0
    if '--report' in argv: write_report(argv[argv.index('--report') + 1:]); return 0
    arg = lambda k: argv[argv.index(k) + 1] if k in argv else None
    check_only = '--check-only' in argv
    RU.load_lessons()
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    report, res = [], []
    t0 = time.time()
    for R in rungs(arg('--strand'), arg('--grade')):
        if '--changed' in argv and same_questions(run(R, True, fc, []), R): print('same questions', R['slug'], flush=True); continue
        res.append(run(R, check_only, fc, report))
    nf = sum(r['fail'] for r in res)
    if AGAIN: print('asked again (the lesson has no other question):', sorted(AGAIN))
    print(f'Gate: {sum(1 for r in res if r["test"])} steps with a check, {sum(1 for r in res if not r["test"])} without; {nf} FAIL findings')
    summary = dict(gate=[dict(rung=r['R']['uid'], test=r['test'], fail=r['fail'], skills=len(r['P']['skills']), n_crit=r['P']['n_crit'],
                              n_crit_all=r['P']['n_crit_all'], roles=sorted({s['role'] for s in r['P']['skills']}),
                              items=len(r['P']['forms']['post']), warn=(r['P'].get('gate') or {}).get('warn', 0),
                              dropped=r['P'].get('dropped', {}), not_used=r['P']['notes']) for r in res])
    if not check_only:
        import check_test_layout as CL
        print(CL.report_text(report))
        nf += CL.n_fail(report)
        summary['layout'] = {r['name']: dict(pages=r['pages'], fail=[f['msg'] for f in r['findings'] if f['level'] == 'FAIL'],
                                             warn=sum(f['level'] == 'WARN' for f in r['findings'])) for r in report}
        print(write_page())
    tag = '-'.join(x for x in (arg('--strand'), arg('--grade')) if x) or 'all'
    json.dump(summary, open(os.path.join(OUT, f'layout-rung-{tag}.json'), 'w'), indent=1)
    print(f'done in {time.time() - t0:.0f}s')
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
