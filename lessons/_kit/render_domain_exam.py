"""CCSS domain exams, K to G5 (Tim, 13 Dec; L8 DOMAIN_TESTS_REVIEW.md section 5; QUESTIONS.md D1-D6).

One exam per grade-level domain block, built from the one locked sequence (assess/sequence.json): a pre form (day 1 of
the block, before the unit pre-assessment on day 2) and a post form (end of the block), parallel (same lessons, same
pictures, new numbers). A domain taught in two blocks (G2-G5 OA) is ONE exam: pre on day 1 of the first block, post at
the end of the last. PK (White Rose block assessments) and the Enrichment block are skipped. Re-run after a pacing change.

    python3 lessons/_kit/assess/sequence.py              # the sequence from the site (first, after a pacing change)
    python3 lessons/_kit/render_domain_exam.py           # every exam, then the review page, json and report
    python3 lessons/_kit/render_domain_exam.py G3.OA     # some exams;  --check-only: the gate only (no PDFs)
    python3 lessons/_kit/render_domain_exam.py --page    # the review page, domain-exams.json and the report only

Items: render_unit_test.py and tests/lesson_items.py (EXTRA_UNITS, as render_rung_test.py): real You Do / exit ticket
problems of the block's lessons, drawn by each lesson's own picture helper, numbers changed for pre and post (own SALT,
so never the unit assessment's numbers). Rules: on-grade lessons only (a lesson with no code of the exam's grade is
never used; codes printed are on-grade, D3); a standard is tested in the block where it is taught with its true code
(D2); one exam for all pacings, every item flagged S/P/E for the pacings that taught its lesson, Essential lessons
preferred (D4); 2 items per standard where possible, 8 to 20 items (K 10 ... G5 20).
Gate: render_unit_test.gate (answers recomputed, true sentences stay true, pre != post, language, coverage) plus
on-grade codes, wording (groups of, jumps, no "test" on the page) and check_test_layout.py. A lesson whose item fails
is dropped and the exam chosen again. Output: lessons/tests/domain-<grade>-<domain>/, domain-exams.html/.json,
DOMAIN_EXAMS_REPORT.md.
"""
import os, re, sys, json, time, math, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_unit_test as RU
# Tim 17 Dec: the domain test comes at the END of the domain in two versions: Version A for everyone, Version B to retake
# (only students who missed Version A, after reteaching). The files keep their names (pre = Version A, post = Version B).
RU.FORMS = (('pre', 'Version A', 'End of the domain'), ('post', 'Version B', 'Retake after reteaching'))
import render_test as RT
from tests import tracks as T

OUT = RU.OUT
SEQ = os.path.join(B, 'assess', 'sequence.json')
GRADES = ['K', 'G1', 'G2', 'G3', 'G4', 'G5']
TRS = ('standard', 'priority', 'essential')
FLAG = {'standard': 'S', 'priority': 'P', 'essential': 'E'}
DNAME = {'CC': 'Counting and Cardinality', 'OA': 'Operations and Algebraic Thinking', 'NBT': 'Number and Operations in Base Ten',
         'NF': 'Number and Operations: Fractions', 'MD': 'Measurement and Data', 'G': 'Geometry'}
CAP = {'K': 10, 'G1': 12, 'G2': 14, 'G3': 16, 'G4': 18, 'G5': 20}       # DOMAIN_TESTS_REVIEW 5.2
MIN_ITEMS = 8
MIN_PER = {'K': 1.5, 'G1': 1.7, 'G2': 1.8, 'G3': 1.9, 'G4': 2.0, 'G5': 2.0}
TR = 'domain'
RU.VNAME[TR] = 'All pacings'; RU.VSHORT[TR] = 'Domain'; RU.VPACE[TR] = None; RU.VCOLOR[TR] = '#1f4e8c'
WORD_FIX = [(r'\blots of\b', 'groups of'), (r'\bLots of\b', 'Groups of'), (r'\bhopped\b', 'jumped'), (r'\bhopping\b', 'jumping'),
            (r'\bhops\b', 'jumps'), (r'\bhop\b', 'jump'), (r'\bHops\b', 'Jumps'), (r'\bHop\b', 'Jump')]
# ELL/SPED: blue circled question numbers, 7 mm on every assessment (Tim picked the middle size, 13 Dec; lesson sheets stay 6 mm)
NUM_CSS = ('.qh > .num, .cband > .num { width: 7mm; height: 7mm; line-height: 7mm; font-size: 12pt; background: #1565c0; flex: none; '
           'margin-right: 1.8mm; } .qh > .prompt { padding-top: 0.6mm; } .cell.calcA .cband.chead { padding-left: 11mm; }')
# one exam form, one picture: with 7 mm numbers G1.NBT post packs into 4 pages and the tens cards in Q11 had a box
# too short for them (layout FAIL: 48% of the free height); a taller box lets them grow to fill the cell
EXAM_CSS = {('DOMAIN.G1.NBT', 'post'): '.cell[data-q="youdo-10"] > .vis { min-height: 25mm !important; }'}
# a lesson title as a key prints it: the US money lessons keep their names on the site, but no key says dollars (Tim: riyals only)
def show_title(t): return re.sub(r'\s*\(US: dollars (?:&|and) cents\)', ' (riyals and dirhams)', t)


DOM_EXTRA = re.compile(r'\b(test|tests|intervention|reteach)\b|\blots of\b|\bhops?\b|—', re.I)


def wk(w): return int(str(w)[1:])


# ------------------------------------------------------------------ exams from the sequence
def exams(seq=None):
    """[exam dict] for K-G5: domain, blocks, pre/post week, lessons {slug: info} taught in the exam's blocks."""
    seq = seq or json.load(open(SEQ, encoding='utf-8'))
    out = []
    for g in GRADES:
        G = seq['grades'][g]
        bl = {b['id']: b for b in G['blocks']}
        order = [b['id'] for b in G['blocks']]
        where = {}                     # (tr, week index, item index) -> block id (items after a domain exam event: next block)
        for tr in TRS:
            for wi, w in enumerate(G['weeks']):
                cur = w['block']
                for ii, it in enumerate(w[tr]):
                    if 'event' in it and it['event'].startswith('Domain exam'):
                        nxt = next((b for b in order if bl[b]['from'] == w['wk'] and b != cur), None)
                        if nxt is None and wi + 1 < len(G['weeks']): nxt = G['weeks'][wi + 1]['block']
                        cur = nxt or cur
                        continue
                    where[(tr, wi, ii)] = cur
        doms = []
        for b in G['blocks']:
            if b['domain'] in ('E', '') or b['domain'] in doms: continue
            doms.append(b['domain'])
        for dom in doms:
            ids = [b['id'] for b in G['blocks'] if b['domain'] == dom]
            last = bl[ids[-1]]
            post = wk(last['to'])
            for w in G['weeks']:          # the domain exam event of the last block, when it has one
                if wk(last['from']) <= wk(w['wk']) <= wk(last['to']) and any(
                        'event' in it and it['event'].startswith('Domain exam') and it.get('event') for it in w['standard']) and w['block'] == last['id']:
                    post = wk(w['wk'])
            ls = {}
            for tr in TRS:
                for wi, w in enumerate(G['weeks']):
                    for ii, it in enumerate(w[tr]):
                        if where.get((tr, wi, ii)) not in ids or not it.get('slug') or it.get('review'): continue
                        x = ls.setdefault(it['slug'], dict(slug=it['slug'], name=it['name'], ccss=[], week=99, pos=(99, 99), pacings=set()))
                        x['week'] = min(x['week'], wk(w['wk'])); x['pos'] = min(x['pos'], (wi, ii))
                        x['ccss'] += [c for c in it['ccss'] if c not in x['ccss']]
            # Tim 13 Dec: a domain exam covers ALL the domain's standards. A standard of this domain taught in another block
            # (3.G.A.2 in NF, 4.MD.C.5 in G, 5.G.A.1 in OA) joins from the lessons that teach it there, if taught by the post week.
            base = lambda c: re.match(r'^[^.]+\.[A-Z]+\.[A-D]\.\d+', c).group(0) if re.match(r'^[^.]+\.[A-Z]+\.[A-D]\.\d+', c) else c
            mine = lambda c: c.split('.')[1:2] == [dom] and RU.on_grade(c, g)
            have = {base(c) for x in ls.values() for c in x['ccss'] if mine(c)}
            for tr in TRS:
                for wi, w in enumerate(G['weeks']):
                    if wk(w['wk']) > post: continue
                    for ii, it in enumerate(w[tr]):
                        if not it.get('slug') or it.get('review') or it['slug'] in ls: continue
                        new = [c for c in it['ccss'] if mine(c) and base(c) not in have]
                        if not new: continue
                        ls[it['slug']] = dict(slug=it['slug'], name=it['name'], ccss=[c for c in it['ccss'] if mine(c)], week=wk(w['wk']),
                                              pos=(wi, ii), pacings=set(), other_block=where.get((tr, wi, ii)))
                        have |= {base(c) for c in new}
            for x in ls.values():         # S/P/E: the pacings that taught the lesson (not a review) by the post week
                for tr in TRS:
                    if any(it.get('slug') == x['slug'] and not it.get('review') and wk(w['wk']) <= post for w in G['weeks'] for it in w[tr]):
                        x['pacings'].add(FLAG[tr])
            out.append(dict(grade=g, domain=dom, uid=f'DOMAIN.{g}.{dom}', slug=f'domain-{g.lower()}-{dom.lower()}',
                            blocks=[dict(id=i, frm=bl[i]['from'], to=bl[i]['to']) for i in ids],
                            pre_week=wk(bl[ids[0]]['from']), post_week=post,
                            lessons=sorted(ls.values(), key=lambda x: x['pos'])))
    return out


_DEFS = None


def defs_by_slug():
    global _DEFS
    if _DEFS is None:
        RU.load_lessons()
        import lessons as LS
        _DEFS = {}
        for L in LS.LESSONS: _DEFS.setdefault(T.lesson_slug(L), L)
    return _DEFS


def register(E):
    """the exam as a pseudo unit; returns (Lesson list usable, {slug: why left out}, taught standards {base: [slugs]})."""
    g = E['grade']; gn = RU.gnum(g)
    RU.EXTRA_UNITS[E['uid']] = dict(unit=E['uid'], grade=g, strand=DNAME[E['domain']], kind='domain', kind_title='Domain assessment',
                                    name=DNAME[E['domain']], code=f'{"K" if g == "K" else gn}.{E["domain"]}', slug=E['slug'], ccss=[],
                                    weeks=' + '.join(f'{b["frm"]}-{b["to"]}' for b in E['blocks']))
    ls, left, taught = [], {}, {}
    for x in E['lessons']:
        codes = [c for c in x['ccss'] if RU.CODE_RE.match(c)]
        og = [c for c in codes if RU.on_grade(c, g)]
        for c in og:
            if in_dom(c, E['domain']): taught.setdefault(RT.base_code(c), []).append(x['slug'])
        L = defs_by_slug().get(x['slug'])
        if not og: left[x['slug']] = 'no code of this grade (off-grade lesson, D3)' if codes else 'no CCSS code'; continue
        if not L: left[x['slug']] = 'no lesson def'; continue
        if L.get('enrichment'):           # enrichment in its home grade (above that grade), on grade here (locked pacing, P1)
            L = {k: v for k, v in L.items() if k != 'enrichment'}
        if not os.path.isfile(os.path.join(RT.SITE, x['slug'], 'index.html')): left[x['slug']] = 'not published'; continue
        l = T.Lesson(L['title'], x['week'], L, True, codes)
        ls.append(l)
    return ls, left, taught


# ------------------------------------------------------------------ choosing items
def chooser(E, info):
    """a render_unit_test.choose replacement: one item per standard, then a second (another lesson first), Essential
    lessons first, later lessons first (the finished skill); filled to 8 items; never past the grade's cap unless a
    standard would go untested."""
    g = E['grade']
    def choose(uid, tr, ls, g_):
        usable = [l for l in ls if RU.lesson_candidates(l, uid) and RU.item_codes(l, g, uid)]
        bases = lambda l: [RT.base_code(c) for c in RU.top_codes(l, g, uid) if RU.on_grade(c, g) and in_dom(c, E['domain'])]
        need = []
        for l in usable:
            for c in bases(l):
                if c not in need: need.append(c)
        k = {l.L['id']: 0 for l in usable}
        cnt = {c: 0 for c in need}
        def score(l):
            cands = RU.lesson_candidates(l, uid)
            num = cands[0][2][1]['how'] == 'numbers'
            return ('E' in info[l.L['id']], k[l.L['id']] == 0, num, usable.index(l))
        total = lambda: sum(k.values())
        for r in (1, 2):
            for c in need:
                if cnt[c] >= r: continue
                if r == 2 and total() >= CAP[g]: break
                opts = [l for l in usable if c in bases(l) and k[l.L['id']] < min(2, len(RU.lesson_candidates(l, uid)))]
                if not opts: continue
                l = max(opts, key=score)
                k[l.L['id']] += 1
                for cc in bases(l): cnt[cc] += 1
        target = max(total(), min(CAP[g], max(MIN_ITEMS, 2 * len(need))))
        rest = [l for l in usable if k[l.L['id']] == 0]
        while total() < target and rest:
            l = rest.pop(len(rest) // 2); k[l.L['id']] += 1
        for most in (2, 3):              # then second problems; a third only for a small block (under 8 items)
            if most == 3 and total() >= MIN_ITEMS: break
            for l in usable:
                if total() >= target: break
                if k[l.L['id']] == most - 1 and len(RU.lesson_candidates(l, uid)) >= most: k[l.L['id']] = most
        pick = [(l, k[l.L['id']]) for l in usable if k[l.L['id']]]
        return pick, [l for l in ls if not k.get(l.L['id'])]
    return choose


def in_dom(c, dom): return c.split('.')[1:2] == [dom]


def dom_filter(E, orig=None):
    """Tim 16 Dec: a domain exam asks only questions of its own domain. A lesson in the block can be another domain's lesson
    (taught early), or one of its problems was re-chipped to another domain by the item check (item_standards.json): such a
    problem is never a question on this exam. Returns a lesson_candidates replacement that keeps only on-domain problems."""
    g, dom, orig = E['grade'], E['domain'], orig or RU.lesson_candidates
    joined = {x['slug'] for x in E.get('joined') or []}
    def ok(l, uid, P):
        if T.lesson_slug(l.L) in joined:        # a lesson joined for one standard: only its problems the item check chipped so
            e = RU.item_std(l, P.label)
            return bool(e and e['verdict'] == 'rechip' and any(RU.on_grade(c, g) and in_dom(c, dom) for c in e.get('ccss') or []))
        return any(RU.on_grade(c, g) and in_dom(c, dom) for c in RU.problem_codes(l, P.label, g, uid))
    def cands(l, uid, wide=False):
        return [x for x in orig(l, uid, wide) if ok(l, uid, x[1]) and (len(x) < 5 or ok(l, uid, x[4]))]
    cands.orig = orig
    return cands


def fix_words(it):
    for key in ('prompt', 'work', 'a', 'svg', 'answer', 'answer_full', 'form_prompt', 'form_answer', 'read_aloud'):
        v = it.get(key)
        if isinstance(v, str):
            for a, b in WORD_FIX: v = re.sub(a, b, v)
            it[key] = v
    it['accept'] = [re.sub(r'\bhops?\b', 'jumps', a) for a in it.get('accept') or []]
    return it


def _variant_wrap(orig):
    """tests/lesson_items.variant for the exams: new numbers that avoid the unit assessment's numbers first; when no such
    numbers exist (a small number space), new numbers from another seed that may match a unit assessment item, rather
    than the lesson's problem as it is (which the class did in the lesson). Every relation is checked again by variant."""
    def variant(P, grade, strand, title, form_seed, avoid=()):
        d, i = orig(P, grade, strand, title, form_seed, avoid=avoid)
        if avoid and (d is None or i.get('how') != 'numbers'):
            for av in (list(avoid)[-1:], []):
                d2, i2 = orig(P, grade, strand, title, form_seed ^ 0x9E3779B9, avoid=av)
                if d2 is not None and i2.get('how') == 'numbers': return d2, i2
        return d, i
    variant.wrapped = True
    return variant


def plan(E, drop=()):
    """drop: (lesson id, problem label) pairs whose items failed the gate: those problems are never used again."""
    from tests import lesson_items as LI
    if not getattr(LI.variant, 'wrapped', False): LI.variant = _variant_wrap(LI.variant)
    ls, left, taught = register(E)
    RU.SALT = f'domain|{E["uid"]}|'
    for l in ls:
        labels = {b for a, b in drop if a == l.L['id']}
        if labels:
            c = RU.lesson_candidates(l, E['uid'])
            RU._CAND[(E['uid'], l.L['id'], False)] = [x for x in c if x[1].label not in labels and (len(x) < 5 or x[4].label not in labels)]
    info = {}
    for l in ls:
        x = next(x for x in E['lessons'] if x['slug'] == T.lesson_slug(l.L))
        info[l.L['id']] = x['pacings']
    by, tw = {TR: ls}, {TR: E['post_week']}
    RU.SALT = f'domain|{E["uid"]}|'
    orig = RU.choose
    RU.choose = chooser(E, info)
    try:
        forms, untested = RU.build_items(E['uid'], TR, by, tw)
    finally:
        RU.choose = orig
    import render_rung_test as RR   # here, not at the top: render_rung_test imports this module
    for f in forms.values():
        for it in f:
            fix_words(it)
            it['pacings'] = [p for p in 'SPE' if p in info[it['lesson']]]
            # 13 Dec, known gaps: a one-fraction answer not in simplest form gets its simplest form on the key (as step checks)
            ka = None if it.get('key_answer') else RR.simplest(it.get('answer_full') or it.get('answer'))
            if ka and not re.search(r'equivalent|same as|=\s*$', RU.plain(it.get('prompt')), re.I):
                it['key_answer'] = ka
                if isinstance(it.get('accept'), list): it['accept'] = it['accept'] + [ka.split(' = ')[-1]]
    return dict(by=by, tw=E['post_week'], twall=tw, lessons=ls, forms=forms, untested=untested, left=left, taught=taught, info=info)


def gate(E, P):
    g = E['grade']
    F = RU.gate(E['uid'], TR, P['forms'], P['by'], P['twall'], P['untested'])
    for f in F:
        if f['rule'] == 'alignment' and re.search(r'is a (K|G\d) lesson, not', f['msg']):
            f['level'] = 'WARN'; f['msg'] += ' (placed in this grade by the locked pacing, with an on-grade code)'
        if f['rule'] == 'time': f['level'] = 'DROP'
        if f['rule'] == 'sampled': f['msg'] = f['msg'].replace('the 8-minute test samples the lessons', 'the exam samples the lessons')
    F = [f for f in F if f['level'] != 'DROP']
    for form in ('pre', 'post'):
        for it in P['forms'][form]:
            w = f'{E["uid"]} {form} {it["n"]}'
            for c in it['ccss']:
                if not RU.on_grade(c, g): F.append(dict(level='FAIL', where=w, rule='ccss', msg=f'{c} is not a {g} code (D3)'))
            if not any(in_dom(c, E['domain']) for c in it['ccss']):
                F.append(dict(level='FAIL', where=w, rule='domain', msg=f'{", ".join(it["ccss"])} is not a {E["domain"]} standard (Tim 16 Dec)'))
            if not it['pacings']: F.append(dict(level='FAIL', where=w, rule='pacing', msg='no pacing taught this lesson by the post week'))
            txt = ' '.join(RU.plain(it.get(k)) for k in ('prompt', 'work', 'a'))
            m = DOM_EXTRA.search(txt)
            if m: F.append(dict(level='FAIL', where=w, rule='language', msg=f'"{m.group(0)}" on the page'))
    return F


def bad_lessons(F, P):
    import collections
    cp, cq = (collections.Counter(it['lesson'] for it in P['forms'][f]) for f in ('pre', 'post'))
    out = {(it['lesson'], it['source']) for f in ('pre', 'post') for it in P['forms'][f]     # split into parts on one form only
           if cp[it['lesson']] != cq[it['lesson']] and it.get('split')}
    for f in F:
        if f['level'] != 'FAIL': continue
        m = re.match(r'\S+ (pre|post) (\d+)$', f['where'])
        if m:
            its = P['forms'][m.group(1)]
            k = int(m.group(2)) - 1
            if 0 <= k < len(its): out.add((its[k]['lesson'], its[k]['source']))
    return out


# ------------------------------------------------------------------ key notes
def notes_html(E, form, its, P):
    g = E['grade']; uid = E['uid']
    fname = dict((f, n) for f, n, _ in RU.FORMS)[form]
    rows = []
    for it in its:
        acc = ' · '.join(H.escape(a) for a in RU.key_accept(it))
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(show_title(it["lesson_title"]))}</a>'
        rows.append(f'<tr><td class="n">{it["n"]}</td><td class="ans">{RT.RH.stack_fracs(H.escape(it["answer_full"] or it["answer"]))}</td>'
                    f'<td>{RT.RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td><td><b>{" ".join(it["pacings"])}</b></td>'
                    f'<td>{link}<br><span style="color:#555">W{it["week"]:02d} · {H.escape(it["source"])}, {H.escape(it["how"])}</span></td>'
                    f'<td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:30mm">Answer</th><th style="width:34mm">Counts as right</th>'
            '<th style="width:20mm">CCSS</th><th style="width:13mm">Paced</th><th style="width:52mm">Source lesson (problem)</th><th>Read-aloud line</th></tr>')
    st = standards(E, P)
    weeks = ' and '.join(f'{b["frm"]} to {b["to"]}' for b in E['blocks'])
    # Grade 3 Base Ten: some of its lessons come back in January, so its day is not the end of its first weeks (AF-04)
    day = ('My Teaching shows the day', 'see My Teaching for the day') if (g, E['domain']) == ('G3', 'NBT') else (f'W{E["post_week"]:02d}', f'W{E["post_week"]:02d} or soon after')
    when = (f'Give Version A to everyone at the end of the domain ({day[0]}), after the last lesson' +
            (' of the last ' + E['domain'] + ' block.' if len(E['blocks']) > 1 else '.') if form == 'pre'
            else f'Version B is the retake: give it only to students who missed Version A, after reteaching ({day[1]}).')
    ra = 'Read every question aloud. ' if g in RU.READ_ALOUD else 'Read any question aloud when a student asks. '
    miss = ''.join(f'<li><b>{c}</b>: {H.escape(why)}</li>' for c, why in st['uncovered'].items())
    lead = (f'<p class="lead"><b>One assessment for all pacings.</b> {H.escape(DNAME[E["domain"]])}, {RU.GNAME[g]}, block weeks {weeks}. '
            f'Every question is a problem from a lesson taught in the block, drawn the same way, with new numbers where it has numbers to change. The <b>Paced</b> column '
            f'shows which pacings taught that lesson (S Standard, P Priority, E Essential): score a class on the questions its pacing taught. '
            f'About {round(len(its) * MIN_PER[g])} minutes. {when} No timer, no calculator.</p>'
            f'<ul class="rules"><li>{ra}Point to the pictures; do not read out numbers that are only in a picture.</li>'
            f'<li><b>Score:</b> 1 point per question; a question with 2 or more boxes scores 1 only when every box is right. '
            f'<b>Per standard:</b> At Target 80% or more, Approaching 60 to 79%, Emerging 59% or less.</li>'
            f'<li><b>Standards on this assessment:</b> {", ".join(st["covered"])}.</li>'
            + (f'<li><b>Taught in the block but not on this assessment:</b><ul>{miss}</ul></li>' if miss else '') + '</ul>')
    title = f'Domain assessment: {H.escape(DNAME[E["domain"]])} · {fname} · Key'
    cols = ''.join(f'<th>{n}</th>' for n in range(1, len(its) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + 2)}</tr>' for _ in range(18))
    rec = (f'<div class="pg"><h1>{title}: class record<small>1 point per question. First names or class numbers only.</small></h1>'
           f'<table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}<th>Score<br>/ {len(its)}</th><th>Level</th></tr>{body}</table></div>')
    return (f'<h1>{title}<small>{RU.GNAME[g]} · {E["slug"]} · answers, accepted forms, CCSS, pacings, source lessons, read-aloud</small></h1>'
            f'{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}')


def standards(E, P):
    covered = sorted({RT.base_code(c) for it in P['forms']['pre'] for c in it['ccss'] if in_dom(c, E['domain'])}, key=code_key)
    unc = {}
    for c, slugs in sorted(P['taught'].items(), key=lambda kv: code_key(kv[0])):
        if c in covered: continue
        why = []
        for s in dict.fromkeys(slugs):
            if s in P['left']: why.append(f'{s}: {P["left"][s]}')
            elif any(k.startswith(s + ' ') for k in P.get('dropped', {})) and not any(T.lesson_slug(l.L) == s and RU.lesson_candidates(l, E['uid']) for l in P['lessons']):
                why.append(f'{s}: its problems were dropped by the gate')
            else: why.append(f'{s}: {why_no_item(next((l for l in P["lessons"] if T.lesson_slug(l.L) == s), None))}')
        unc[c] = '; '.join(why)
    return dict(covered=covered, taught=sorted(P['taught'], key=code_key), uncovered=unc)


def why_no_item(l):
    from tests import lesson_items as LI
    if l is None: return 'not usable'
    probs = LI.problems(l.L)
    if not probs: return 'the item builder reads no You Do or exit ticket problem from its def file'
    txt = ' '.join(RU.plain((P.orig or {}).get(k)) for P in probs for k in ('prompt', 'work', 'a'))
    if RU.MONEY_US.search(txt): return 'its problems use dollars and cents; exams print riyals only (D6)'
    return 'no problem makes a parallel pre/post item (no number to change and no sibling, or a draw/explain task)'


def code_key(c):
    p = c.split('.')
    return (p[0], p[1], p[2] if len(p) > 2 else '', int(re.sub(r'\D', '', p[3]) or 0) if len(p) > 3 else 0, c)


# ------------------------------------------------------------------ printing
def build_form(E, form, its, P, fc, report):
    g = E['grade']; uid = E['uid']
    d = os.path.join(OUT, E['slug']); os.makedirs(d, exist_ok=True)
    cap = max(3, math.ceil(len(its) / (2 if g in ('K', 'G1', 'G2') else 2.5))); design = max(2, math.ceil(len(its) / 4))   # big K-G2 type
    sh, kh = (RU.build_html(uid, TR, form, its, key=k).replace('</style>', NUM_CSS + ('' if k else EXAM_CSS.get((uid, form), '')) + '</style>', 1) for k in (False, True))
    pdf = os.path.join(d, f'{form}.pdf'); kpdf = os.path.join(d, f'{form}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, cap, pdf, kpdf, fc, design)
    npdf = os.path.join(d, f'{form}-key-notes.pdf')
    import key_actions as KA                       # the "Recommended action" table (Tim, 25 Dec)
    ndoc = RT.render_notes(KA.add(notes_html(E, form, its, P), 'domain-' + form, E['slug']), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{form}-key.pdf'))
    os.replace(os.path.join(d, f'{form}-key-answers.html'), os.path.join(d, f'{form}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{form}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    import assessment_space as AS
    for x in (f'{form}.html', f'{form}-key.html'): AS.one(os.path.join(d, x), fc, pdf=True)
    import check_test_layout as CL
    r = CL.check_one(dict(unit=uid, test=form, pdf=pdf, html=sh, pages=rep['pages'], cap=cap, design=design, rep=rep,
                          doc=doc, kdoc=kdoc, items=len(its), grade=RU.GNAME[g], its=its))
    for x in r['findings']:
        if x['rule'] == 'calc' and x['level'] == 'FAIL': x['level'] = 'WARN'; x['msg'] += ' (exam: WARN)'
    report.append(r)
    return rep['pages'], r


def write_items(E, P):
    data = RU.forms_json(E['uid'], {TR: P})
    v = data['versions'][TR]
    v.pop('test_week', None); v['name'] = 'Domain assessment (all pacings)'
    for l in v['lessons']: l['pacings'] = sorted(P['info'][l['id']], key='SPE'.index)
    blocks = [dict(id=b['id'], weeks=f'{b["frm"]}-{b["to"]}') for b in E['blocks']]
    for form, x in v['forms'].items():
        x['week'] = f'W{E["post_week"]:02d}'                       # Tim 17 Dec: both versions at the end of the domain
        x['minutes'] = round(len(x['items']) * MIN_PER[E['grade']])
        for it, src in zip(x['items'], P['forms'][form]):
            it['pacings'] = src['pacings']; it['blocks'] = blocks
            it['source_lesson']['slug'] = src['lesson_slug']
    st = standards(E, P)
    data.update(kind='domain', domain=E['domain'], domain_name=DNAME[E['domain']], blocks=blocks,
                pre_week=f'W{E["pre_week"]:02d}', post_week=f'W{E["post_week"]:02d}',
                standards_taught=st['taught'], standards_covered=st['covered'], standards_uncovered=st['uncovered'],
                left_out=P['left'], dropped=P.get('dropped', {}),
                about='CCSS domain exam items for the Forms generator: blank items and keys only, no student data. One exam for all '
                      'pacings; every item is a lesson problem of the block, flagged with the pacings (S/P/E) that taught its lesson. '
                      'Built by lessons/_kit/render_domain_exam.py from lessons/_kit/assess/sequence.json.')
    json.dump(data, open(os.path.join(OUT, E['slug'], 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def run(E, check_only, fc, report, images=True):
    orig = RU.lesson_candidates
    RU.lesson_candidates = dom_filter(E)       # on-domain problems only, for choosing, the gate and the key
    try: return _run(E, check_only, fc, report, images)
    finally: RU.lesson_candidates = orig


def item_joins(E, want):
    """lessons taught by the post week (any block) with a problem the item check re-chipped to a wanted standard of this
    domain (Tim 16 Dec: every standard of the domain on its exam). [lesson dict] as exams() makes them."""
    RU.item_std(type('L', (), {'L': {}})(), '')          # loads RU._ISTD
    g = E['grade']; G = json.load(open(SEQ, encoding='utf-8'))['grades'][g]
    have = {x['slug'] for x in E['lessons']}
    key = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    codes = {}
    for k, e in (RU._ISTD or {}).items():
        if e.get('verdict') != 'rechip': continue
        for c in e.get('ccss') or []:
            if RU.on_grade(c, g) and in_dom(c, E['domain']) and RT.base_code(c) in want: codes.setdefault(k.split('|')[0], set()).add(c)
    out = []
    for wi, w in enumerate(G['weeks']):
        if wk(w['wk']) > E['post_week']: continue
        for tr in TRS:
            for ii, it in enumerate(w[tr]):
                sl = it.get('slug')
                if not sl or it.get('review') or sl in have or key(sl) not in codes: continue
                have.add(sl)
                out.append(dict(slug=sl, name=it['name'], ccss=sorted(codes[key(sl)]), week=wk(w['wk']), pos=(wi, ii),
                                pacings={FLAG[t] for t in TRS if any(x.get('slug') == sl and not x.get('review') and wk(v['wk']) <= E['post_week']
                                                                     for v in G['weeks'] for x in v[t])}, item_join=True))
    return out


def _run(E, check_only, fc, report, images=True):
    drop, dropped = set(), {}
    for _try in range(7):
        P = plan(E, drop)
        F = gate(E, P)
        bad = bad_lessons(F, P)
        unc = set(standards(E, P)['uncovered'])
        if unc and not E.get('joined'):        # a standard no block lesson truly tests: a lesson elsewhere whose problem does
            E['joined'] = item_joins(E, unc)
            if E['joined']:
                E['lessons'] = sorted(E['lessons'] + E['joined'], key=lambda x: x['pos'])
                RU.lesson_candidates = dom_filter(E, RU.lesson_candidates.orig); continue
        if not bad or not P['forms']['pre']: break
        for lid, lab in bad:
            dropped[f"{T.lesson_slug(next(l.L for l in P['lessons'] if l.L['id'] == lid))} {lab}"] = '; '.join(
                sorted({f['rule'] for f in F if f['level'] == 'FAIL'})) or 'split into parts on one form only (pre and post not parallel)'
        drop |= bad
    P['dropped'] = dropped
    nf = sum(f['level'] == 'FAIL' for f in F)
    P['gate'] = dict(fail=nf, warn=len(F) - nf, findings=F)
    st = standards(E, P)
    n = len(P['forms']['pre'])
    print(f"{'FAIL' if nf else 'PASS'}  {E['uid']:<16} {len(P['lessons']):2d} lessons, {n:2d} items, standards {len(st['covered'])}/{len(st['taught'])}, "
          f"pre W{E['pre_week']:02d} post W{E['post_week']:02d}  ({nf} FAIL, {len(F) - nf} WARN, {len(dropped)} problems dropped)", flush=True)
    for f in F:
        if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<26} {f['msg']}")
    if check_only or nf or not n: return dict(E=E, P=P, fail=nf, layout_fail=0)
    P['pages'] = {}; lf = 0
    for form, _n, _x in RU.FORMS:
        P['pages'][form], r = build_form(E, form, P['forms'][form], P, fc, report)
        lf += sum(1 for x in r['findings'] if x['level'] == 'FAIL')
    if images: RU.add_images(E['uid'], {TR: P}, fc)
    write_items(E, P)
    import fix_test_keys as TK; TK.fix_built(os.path.join(OUT, E['slug']))     # corrections found when every question was solved fresh (22 Dec)
    return dict(E=E, P=P, fail=nf, layout_fail=lf)


# ------------------------------------------------------------------ review page, json, report
def built():
    out = []
    for E in exams():
        p = os.path.join(OUT, E['slug'], 'items.json')
        if os.path.isfile(p): out.append(json.load(open(p, encoding='utf-8')))
    return out


def write_page(gate_rows=None):
    D = built()
    rows, js = [], []
    for d in D:
        v = d['versions'][TR]; fp, fq = v['forms']['pre'], v['forms']['post']
        files = dict(pre=f'{d["slug"]}/pre.pdf', post=f'{d["slug"]}/post.pdf', pre_key=f'{d["slug"]}/pre-key.pdf',
                     post_key=f'{d["slug"]}/post-key.pdf', pre_html=f'{d["slug"]}/pre.html', post_html=f'{d["slug"]}/post.html',
                     items=f'{d["slug"]}/items.json')
        js.append(dict(grade=d['grade'], domain=d['domain'], name=d['domain_name'], slug=d['slug'], blocks=d['blocks'],
                       pre_week=d['pre_week'], post_week=d['post_week'], files=files, items=len(fp['items']), minutes=fp['minutes'],
                       pages=dict(pre=fp.get('pages'), post=fq.get('pages')),
                       standards_taught=d['standards_taught'], standards_covered=d['standards_covered'],
                       standards_uncovered=sorted(d['standards_uncovered']), lessons=len(v['lessons']),
                       gate=dict(fail=v['gate']['fail'], warn=v['gate']['warn'])))
        unc = ', '.join(sorted(d['standards_uncovered'])) or 'none'
        rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[d["grade"]]}">{d["grade"]}</span></td>'
                    f'<td><b>{d["domain"]}</b> {H.escape(d["domain_name"])}<br><span class="muted">blocks {", ".join(b["weeks"] for b in d["blocks"])}</span></td>'
                    f'<td>{d["pre_week"]}</td><td>{d["post_week"]}</td>'
                    f'<td class="files"><a href="{files["pre"]}">Pre</a><a href="{files["pre_key"]}">key</a> <a href="{files["post"]}">Post</a>'
                    f'<a href="{files["post_key"]}">key</a> <a href="{files["items"]}">items.json</a><br><span class="muted">{len(fp["items"])} questions, '
                    f'about {fp["minutes"]} min, {fp.get("pages")} / {fq.get("pages")} pages, {len(v["lessons"])} lessons</span></td>'
                    f'<td>{len(d["standards_covered"])} of {len(d["standards_taught"])}<br><span class="muted">not on it: {H.escape(unc)}</span></td></tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Domain Exams Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}</style></head><body><main>'
            f'<h1>CCSS domain exams, K to Grade 5</h1><p class="sub">One exam per grade-level domain block, for all pacings: a pre form on day 1 '
            f'of the block (the unit pre-assessment is on day 2) and a parallel post form at the end of the block (OA taught in two blocks: '
            f'after the last one). Every question is a problem from a lesson taught in the block, on grade, with its CCSS code and the pacings '
            f'(S/P/E) that taught it in the key. {len(D)} exams. Built {time.strftime("%Y-%m-%d")} from lessons/_kit/assess/sequence.json.</p>'
            f'<div class="wrap"><table><tr><th>Grade</th><th>Domain</th><th>Pre</th><th>Post</th><th>Files</th><th>Standards on the exam</th></tr>'
            f'{"".join(rows)}</table></div><p>Standards taught but not tested, and why: <a href="DOMAIN_EXAMS_REPORT.md">DOMAIN_EXAMS_REPORT.md</a>.</p>'
            f'</main></body></html>')
    open(os.path.join(OUT, 'domain-exams.html'), 'w', encoding='utf-8').write(page)
    import add_sitefb; add_sitefb.add(os.path.join(OUT, 'domain-exams.html'))     # Help and Feedback buttons: a rebuilt page keeps them
    json.dump(dict(about='CCSS domain exams (pre + post), one per grade-level domain block K-G5, all pacings. Built by '
                         'lessons/_kit/render_domain_exam.py.', generated=time.strftime('%Y-%m-%d'), exams=js),
              open(os.path.join(OUT, 'domain-exams.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    rep = ['# Domain exams: standards taught but not tested', '',
           'Built by `lessons/_kit/render_domain_exam.py` from `lessons/_kit/assess/sequence.json`. For each exam: the on-grade standards its '
           'block lessons teach, those with no question, and why. Lessons left out of an exam are listed too (off-grade, unpublished, no code).', '']
    tot_t = tot_c = tot_i = 0
    for d in D:
        v = d['versions'][TR]
        tot_t += len(d['standards_taught']); tot_c += len(d['standards_covered']); tot_i += len(v['forms']['pre']['items'])
        rep.append(f'## {d["grade"]} {d["domain"]} ({d["domain_name"]}): {len(v["forms"]["pre"]["items"])} questions, '
                   f'{len(d["standards_covered"])} of {len(d["standards_taught"])} standards')
        rep.append('')
        rep.append(f'Pre {d["pre_week"]}, post {d["post_week"]}; blocks {", ".join(b["weeks"] for b in d["blocks"])}.')
        rep.append('')
        for c, why in sorted(d['standards_uncovered'].items()): rep.append(f'- **{c}** not tested: {why}')
        if not d['standards_uncovered']: rep.append('- Every standard taught in the block has a question.')
        for s, why in sorted(d['left_out'].items()): rep.append(f'- Lesson `{s}` left out: {why}')
        for s, why in sorted(d.get('dropped', {}).items()): rep.append(f'- Problem `{s}` not used: {why}')
        rep.append('')
    rep[4:4] = [f'Totals: {len(D)} exams, {tot_i} questions per form, {tot_c} of {tot_t} taught standards tested.', '']
    open(os.path.join(OUT, 'DOMAIN_EXAMS_REPORT.md'), 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    return len(D), tot_i, tot_c, tot_t


def main(argv):
    if '--page' in argv: print(write_page()); return 0
    check_only = '--check-only' in argv
    want = [a for a in argv if not a.startswith('--')]
    RU.load_lessons()
    RU.STRICT_GRADE = True
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    report, res = [], []
    t0 = time.time()
    for E in exams():
        if want and f'{E["grade"]}.{E["domain"]}' not in want and E['grade'] not in want: continue
        res.append(run(E, check_only, fc, report, images='--no-images' not in argv))
    nf = sum(r['fail'] for r in res)
    print(f'Gate: {len(res)} exams, {nf} FAIL findings')
    if not check_only:
        import check_test_layout as CL
        print(CL.report_text(report))
        nf += CL.n_fail(report)
        print(write_page())
    print(f'done in {time.time() - t0:.0f}s')
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
