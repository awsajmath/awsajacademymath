"""The spacing scheduler for every lesson (warmups-all; Tim's 4 Dec decisions). Replaces lessons/_kit/spaced.py.

One Warm-up and one Homework per LESSON (935 lessons, catalog.py), the same whatever the pacing. "Before this lesson" is
true in every pacing that has the lesson (catalog.before -> data.taught_before); a lesson off the calendar (enrichment)
uses its White Rose block's Standard week.

Warm-up (per level, Core and Support):
  Quick facts row: 6 (Core) or 4 (Support) from the fluency sequence for the school week (fluency.quick_facts).
  Card 1  earlier this year:  the nearest earlier lesson of the same strand (this unit), else the nearest lesson.
  Card 2  earlier this year:  a lesson at least 4 weeks earlier, ANOTHER strand when there is one; early in the year, a
                              review card on last year's content instead.
  Card 3  earlier years and other domains: a review card from another bank on an earlier grade's content (rotating).
  Card 4  today's prerequisite: the lesson's own Check (decision 4; checkcard.py), else a question on the prereq.json step.
Homework: Facts (Core 8, Support 6) + This year 3 (today, recent, the Check) + Before (Core 3, Support 2) from 3 or 2
different domains, none the warm-up's. PK4 and K (Tim, 5 Dec: one printed page): Core 5 Facts + 3 + 1 Before = 9,
Support 2 + 3 + 2 = 7 (fluency.HOME_SMALL, n_before).
Everything is seeded by the lesson slug, so the same lesson always gives the same paper.
One page: the swaps in warmup() and fit_home() (fit.py models the paper player's print layout); PK4 and K (5 Dec) also
put a quick fact with a wide picture on 2 columns of the facts grid, its box beside the picture (item pic_span).
"""
import random
import re

from . import bank as B
from . import catalog as C
from . import checkcard as K
from . import data as D
from . import fit as FIT
from . import fluency as F
from . import items as I

G = I.G_ORDER

import json as _json
import os as _os

# fitloop.py (warmups-all-2, from warmups-fitloop-2's idea): the mm the paper player's print of a paper needed beyond
# what fit.py measured, keyed "slug|warmup|Core" (or homework, Support). The swaps then keep going until the paper has
# that much more room to spare, so it prints on one page. Committed, so every build gives the same papers; with no
# entry, a paper is exactly what it was.
_OVR_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'fit_overrides.json')
_OVR = _json.load(open(_OVR_FILE)) if _os.path.isfile(_OVR_FILE) else {}


def extra_mm(slug, kind, level):
    return float(_OVR.get(f"{slug}|{'warmup' if kind == 'warm-up' else 'homework'}|{level}", 0))


def gprev(g, k=1):
    i = G.index(g) - k
    return G[i] if i >= 0 else None


def _tag(it, part, step=None, title=None, grade=None, reteach=None):
    it.update(part=part, source_step=step, source_title=title, source_grade=grade, reteach=reteach or title)
    return it


def step_item(step, level, rng, part):
    """A question on a lesson's content (its bank and skill)."""
    if step not in C.rows(): return None
    r = C.row(step)
    it = B.lesson_item(step, level, rng)
    return _tag(it, part, step, r['title'], r['grade'])


def recent_step(slug):
    bf = C.before(slug)
    if not bf: return None
    bank = C.row(slug)['bank']
    same = [s for s in bf if C.row(s)['bank'] == bank]
    # the unit's previous lesson when it is on the calendar
    prev = [s for s in D.previous_in_unit(slug) if s in bf]
    return (prev or same or bf)[0]


def prereq_step(slug):
    s = D.prereq().get(slug, {})
    req = [r for r in (s.get('requires') or []) if r in C.rows()]
    kinds = s.get('requires_kind') or {}
    cross = [r for r in req if kinds.get(r) == 'cross-grade']
    if cross or req: return (cross or req)[0]
    bf = [x for x in C.before(slug) if C.row(x)['bank'] == C.row(slug)['bank']]
    return bf[0] if bf else None


def earlier_this_year(slug, avoid):
    cands = [s for s in C.before(slug, min_weeks=4) if s not in avoid]
    bank = C.row(slug)['bank']
    other = [s for s in cands if C.row(s)['bank'] != bank]
    pool = other or cands
    if not pool: return None
    return pool[_idx(slug) % min(3, len(pool))]       # one of the 3 nearest, so neighbouring lessons differ


def _idx(slug):
    return sum(map(ord, slug))


def review_items(slug, g, level, k, rng, avoid=()):
    """k long-term review questions from DIFFERENT banks and domains, on an earlier grade's content (PK: its own)."""
    out, used = [], set(avoid)
    bank = C.row(slug)['bank']
    i0 = _idx(slug)
    for back in (1, 2, 1, 3, 0, 0):
        gg = gprev(g, back) if back else g
        if not gg: continue
        doms = [(b, d) for b, d in B.review_domains(gg, exclude_banks={bank}) if b not in used and d not in used]
        if not doms: doms = [(b, d) for b, d in B.review_domains(gg) if b not in used and d not in used]
        if not doms: continue
        b, d = doms[(i0 + 3 * len(out)) % len(doms)]
        used.update({b, d})
        it = B.review_item(b, d, gg, level, rng)
        name = B.domain_name(b, d)
        out.append(_tag(it, 'before', None, f'{name} ({gg})', gg, f'{gg} {name.lower()} lessons'))
        if len(out) == k: break
    return out


def check_card(slug, level, which, rng):
    it = K.first_usable(slug, which)
    if it:
        it['level'] = level
        g = C.row(slug)['grade']
        it = K.shared_clocks(it, key=level == 'Support' and g in ('PK', 'K', 'G1', 'G2'))
    if it and K.has_own_clock(it): it = None            # only the shared clock on the papers: use the step question instead
    if it:
        return _tag(it, 'prereq', slug, f'{C.row(slug)["title"]}: Check', C.row(slug)['grade'],
                    reteach=C.row(prereq_step(slug))['title'] if prereq_step(slug) else C.row(slug)['title'])
    ps = prereq_step(slug)
    return step_item(ps, level, rng, 'prereq') if ps else None


def warmup(slug, level, week=None, day=None, fluency_level=None):
    r = C.row(slug); g = r['grade']
    week = week or r['week'] or 1
    rng = lambda part: random.Random(f'{slug}|warm|{level}|{part}')
    sup = level == 'Support'
    facts = F.quick_facts(g, week, C.day_of(slug) if day is None else day, sup, level=fluency_level, paper='warm')
    cards = []
    rs = recent_step(slug)
    if rs: cards.append(step_item(rs, level, rng('recent'), 'recent'))
    es = earlier_this_year(slug, {rs})
    if es:
        cards.append(step_item(es, level, rng('earlier'), 'earlier'))
    used = {c['bank'] for c in cards if c}
    if not es:                                   # early in the year: last year's content
        pg = gprev(g) or g
        it = review_items(slug, pg, level, 1, rng('earlier'), avoid=used)
        for x in it: x['part'] = 'earlier'; x['source_title'] = x['source_title'].replace(')', ', end of last year)')
        cards += it
    used |= {c.get('bank') for c in cards if c} | {c.get('domain') for c in cards if c and c.get('domain')}
    cards = [c for c in cards if c]
    cards += review_items(slug, g, level, max(1, 3 - len(cards)), rng('before'), avoid=used)
    if len(cards) < 3:
        cards += review_items(slug, g, level, 3 - len(cards), rng('before2'), avoid={c.get('domain') for c in cards})
    pc = check_card(slug, level, 0, rng('prereq'))
    cards = cards[:3]
    if pc: cards.append(pc)
    W = dict(slug=slug, title=r['title'], grade=g, level=level, week=week, facts=facts, cards=cards)
    # one page (the paper player's print layout, fit.paper_fit): while the paper has under FIT.LEAN mm to spare, put the
    # quick facts in another order (they pack in number order), swap a review card for a smaller one, an earlier-lesson card for another earlier lesson, the Check for the lesson's other
    # Check, a mental fact for another of its skill; a swap is kept only when the whole paper needs less. PK4 and K: also a
    # wide-picture fact on 2 columns (_widen_facts), the first 3 cards in another order (the Check stays last), and the
    # other PK4 and K extras fit_home lists
    fr = _Fit('warm-up', W)
    snap = fr.snapshot()
    small = g in ('PK', 'K')
    cm = (lambda c, w=95: _card_mm_any(c, 'warm-up', g)) if small else (lambda c, w=95: _card_mm(c, 'warm-up', g, w))
    fx = rng('fit')

    def review():
        rv = [i for i, c in enumerate(W['cards']) if c['part'] in ('before', 'earlier') and c['source_step'] is None]
        for i in sorted(rv, key=lambda i: -cm(W['cards'][i])):
            alts = _swap_review(W['cards'][i], g, level, fx, {c.get('domain') for c in W['cards']}, 1e9 if _loose(W) else cm(W['cards'][i]) - .1, cm,
                                k=16 if _loose(W) else 8 if small else 4)
            for alt in alts:
                alt['part'] = W['cards'][i]['part']
                if fr.trial(W['cards'], i, alt): return True
        return False
    _widen_facts(W, fr)                       # the tightest facts grid, even on a paper with room to spare
    steps = [lambda: _widen_facts(W, fr), review] + ([lambda: _order_before(W, fr, 'cards', fixed=1 if W['cards'][-1]['part'] == 'prereq' else 0)] if small else []) + \
        [lambda: _swap_steps(W, 'cards', fr, cm, 95), lambda: _swap_check(W, 'cards', fr, cm, 95, (0, 3, 4, 5)), lambda: _swap_mental(W, fr)]
    _fit_loop(fr, steps)
    _loose_pass(W, lambda: _fit_loop(fr, steps))
    fr.restore_if_worse(snap)                 # G1 to G5 (5 Dec): never worse than the mix the swaps started from
    _finish(W, fr, FIT.warm_rows)
    return W


def _loose(X):
    """True in the second pass of PK4 and K papers (_loose_pass): every candidate card is tried, not only a shorter one."""
    return bool(X.get('_loose'))


def _loose_pass(X, run):
    """PK4 and K (5 Dec): a second pass of the swaps from where the first ended, now trying every candidate card (a taller
    card can pair better in its row, or end a full-width row). The first pass tries only shorter cards: starting with
    every card can end in a worse paper, as each pass keeps only a swap that helps at that moment."""
    if X['grade'] not in ('PK', 'K'): return
    X['_loose'] = True
    try: run()
    finally: X.pop('_loose', None)


def _fit_loop(fr, steps, rounds=16, lean=None):
    """Run the swaps in order, starting again from the first after each kept swap, while the paper has under
    lean (default FIT.LEAN) mm to spare."""
    lean = FIT.LEAN if lean is None else lean
    for _ in range(rounds):
        if fr.t <= -lean: return
        if not any(s() for s in steps): return


def _swap_steps(X, key, fr, cm, w):
    """A card on an earlier lesson (recent or earlier this year): another earlier lesson (the same strand first), two
    variants of each, the smallest first. Never the lesson's own question or the Check. G1 to G5: the 16 nearest
    lessons, the 8 smallest of the shorter cards. PK4 and K (5 Dec): the 32 nearest lessons, the 12 smallest of the
    shorter cards, then in the second pass (_loose_pass) every card (a taller card can pair better in its row)."""
    lst, slug = X[key], X['slug']
    small = X['grade'] in ('PK', 'K')
    np_, top = (32, 64 if _loose(X) else 12) if small else (16, 8)
    bank = C.row(slug)['bank']
    for i, c0 in enumerate(lst):
        if c0['part'] not in ('recent', 'earlier') or not c0.get('source_step'): continue
        weeks = 4 if c0['part'] == 'earlier' and key == 'cards' else 0
        pool = [s for s in C.before(slug, min_weeks=weeks) if s != c0['source_step'] and
                all(s != x.get('source_step') for x in lst)][:np_] if weeks else \
            [s for s in C.before(slug) if s != c0['source_step'] and all(s != x.get('source_step') for x in lst)][:np_]
        pool.sort(key=lambda s: C.row(s)['bank'] != bank)
        cur, alts = cm(c0, w), []
        for s_ in pool:
            for k in range(2):
                c = step_item(s_, X['level'], random.Random(f'{slug}|fit|{s_}|{k}'), c0['part'])
                if c and (_loose(X) or cm(c, w) < cur - .1): alts.append((cm(c, w), len(alts), c))
        for _, _, c in sorted(alts)[:top]:
            if fr.trial(lst, i, c): return True
    return False


def _swap_today(X, fr, cm, w):
    """Today's question drawn again (another variant of the lesson's own question). G1 to G5: 16 draws, the 5 smallest
    of the shorter ones. PK4 and K (5 Dec): 32 draws (a K lesson's shortest variant came at the 22nd), each variant once
    (the same words with another picture count as another), the 8 smallest of the shorter ones, then in the second pass
    every one, the smallest first."""
    lst, slug = X['this_year'], X['slug']
    small = X['grade'] in ('PK', 'K')
    nv, top = (32, 32 if _loose(X) else 8) if small else (16, 5)
    for i, c0 in enumerate(lst):
        if c0['part'] != 'today': continue
        cur = cm(c0, w)
        vs = [step_item(slug, X['level'], random.Random(f'{slug}|today|{X["level"]}|{k}'), 'today') for k in range(nv)]
        if small:                       # PK4 and K: every other variant once (the same words with another picture count)
            key = lambda v: (v['prompt'], str(v['answer']), str(v.get('picture')))
            seen = {key(x) for x in lst}
            vs = [v for v in vs if v and (_loose(X) or cm(v, w) < cur - .5) and key(v) not in seen and not seen.add(key(v))]
        else:
            vs = [v for v in vs if v and cm(v, w) < cur - .5 and all((v['prompt'], str(v['answer'])) != (x['prompt'], str(x['answer'])) for x in lst)]
        for c in sorted(vs, key=lambda v: cm(v, w))[:top]:
            if fr.trial(lst, i, c): return True
    return False


def _swap_check(X, key, fr, cm, w, which):
    """The lesson's other Check questions (still the Check: its prerequisite card), a shorter one; PK4 and K (5 Dec),
    in the second pass (_loose_pass), every one (a taller card can pair better in its row)."""
    lst, slug = X[key], X['slug']
    for i in [i for i, c in enumerate(lst) if c['part'] == 'prereq']:
        cur = cm(lst[i], w)
        for j in which:
            c = check_card(slug, X['level'], j, random.Random(f'{slug}|fitcheck|{j}'))
            if c and c['part'] == 'prereq' and c['prompt'] != lst[i]['prompt'] and (_loose(X) or cm(c, w) < cur - .5) and \
                    all(c['prompt'] != x['prompt'] for x in lst) and fr.trial(lst, i, c):
                return True
    return False


def _swap_mental(X, fr):
    """Another fact of the same mental skill, one that prints smaller first (the answer box at the end of the line, so
    the fact keeps one column of the facts grid; then the shortest)."""
    from . import mental as M
    from . import render as R
    g, sup, slug = X['grade'], X['level'] == 'Support', X['slug']
    # a fact the player does not take as a quick fact (a 5-digit answer box: "Round 72,322 to the nearest 1,000") turns
    # the whole Facts block into 2 cards to a row, about 40 mm taller: those first, and a fact that is quick first
    slow = lambda f, ref=None: not FIT.Card(R._fact_item(1, dict(ref or {}, **f), slug, 'fit'), g).fact
    ms = sorted([i for i, f in enumerate(X['facts']) if f.get('form') == 'mental'], key=lambda i: (not slow(X['facts'][i]), -len(str(X['facts'][i]['expr']))))
    for i in ms:
        f0 = X['facts'][i]
        alts = [M.make(f0['skill'], g, random.Random(f'{slug}|short|{k}'), sup) for k in range(24)]
        # one fact never twice on a paper: "1 + 1 = □" prints as "1 + 1 =" like the fact "1 + 1"
        same = lambda e: re.sub(r'[\s=□]', '', str(e))
        seen, uniq = {same(x['expr']) for x in X['facts']}, []
        for a_ in alts:
            if same(a_['expr']) not in seen: seen.add(same(a_['expr'])); uniq.append(a_)
        fill = lambda e: '□' in str(e) and not str(e).rstrip().endswith('□')
        for b_ in sorted(uniq, key=lambda a_: (slow(a_, f0), fill(a_['expr']), len(str(a_['expr']))))[:6]:
            if not sup: b_['pic'] = None
            for k_ in ('stage', 'stage_name', 'src', 'strand', 'role'):
                if k_ in f0: b_[k_] = f0[k_]
            b_['key'] = ('m', b_['expr'])
            if _fact_trial(X, fr, i, b_): return True
    return False


def _order_facts(X, fr):
    """The quick facts in another order (the same facts, each with its answer and steps; numbered in the new order). The
    facts grid places each card at or after the one before (paper.js .gf, from 5 Dec), so the reading order is the number
    order; the order decides how the wide Fill in the box facts pack (fit.gf_orders)."""
    from . import render as R
    f0 = list(X['facts'])
    cards = [FIT.Card(R._fact_item(k + 1, f, X['slug'], fr.kind), X['grade']) for k, f in enumerate(f0)]
    best = (fr.t - .5, None)
    for o in FIT.gf_orders(cards, X['grade'] in ('PK', 'K')):
        X['facts'][:] = [f0[i] for i in o]
        t = fr.measure()
        if t < best[0]: best = (t, o)
    if best[1] is None:
        X['facts'][:] = f0
        return False
    X['facts'][:] = [f0[i] for i in best[1]]; fr.t = best[0]
    return True


def _arrange_facts(X, fr):
    """PK4 and K (5 Dec): the facts' best arrangement, (need, facts). A quick fact whose picture is too wide to have its
    answer box beside it in one column of the facts grid (an 18 x 40 mm ten frame, a 12.6 x 51 mm dot row: the picture
    on its own line, the box under it) may take 2 columns (item pic_span 2, paper.js data-span), the box beside the
    picture: the card is about 13 to 20 mm shorter but wider. Every choice of such facts to widen (none included), each
    with the facts in their order and in every order gf_orders gives. The same pictures at the same size."""
    from . import render as R
    g, facts, young, n = X['grade'], X['facts'], True, 3
    col = (FIT.BODY_W - (n - 1) * FIT.CAL['gap']) / n
    f0 = [{k: v for k, v in f.items() if k != 'pic_span'} for f in facts]
    cand = []
    for i, f in enumerate(f0):
        it = R._fact_item(i + 1, f, X['slug'], fr.kind)
        if not it.get('pic_mm'): continue
        one = FIT.Card(it, g).height(col, gf=True, young=young)[0]
        two = FIT.Card(R._fact_item(i + 1, dict(f, pic_span=2), X['slug'], fr.kind), g).height(2 * col + FIT.CAL['gap'], gf=True, young=young)[0]
        if two < one - 1: cand.append(i)
    keep = list(facts)
    best = (fr.measure(), keep)
    for m in range(1 << len(cand)):
        on = {cand[j] for j in range(len(cand)) if m >> j & 1}
        base = [dict(f, pic_span=2) if i in on else f for i, f in enumerate(f0)]
        cards = [FIT.Card(R._fact_item(k + 1, f, X['slug'], fr.kind), g) for k, f in enumerate(base)]
        for o in [list(range(len(base)))] + FIT.gf_orders(cards, young):
            facts[:] = [base[i] for i in o]
            t = fr.measure()
            if t < best[0] - .01: best = (t, list(facts))
    facts[:] = keep
    return best


def _widen_facts(X, fr):
    """PK4 and K: the facts in their best arrangement (_arrange_facts: some wide-picture facts on 2 columns, the facts in
    another order), kept when the whole paper needs at least .5 mm less. G1 to G5: _order_facts."""
    if X['grade'] not in ('PK', 'K') or len(X['facts']) < 3: return _order_facts(X, fr)
    t, arr = _arrange_facts(X, fr)
    if t < fr.t - .5 or fr.gain(t):
        X['facts'][:] = arr; fr.t = t
        return True
    return False


def _fact_trial(X, fr, i, new):
    """fr.trial for a quick fact; PK4 and K: the facts then in their best arrangement (a fact that fits only in another
    order, or with a picture on 2 columns, is not passed over)."""
    if X['grade'] not in ('PK', 'K') or len(X['facts']) < 3: return fr.trial(X['facts'], i, new)
    old = X['facts'][i]; X['facts'][i] = new
    t, arr = _arrange_facts(X, fr)
    if t < fr.t - .5 or fr.gain(t):
        X['facts'][:] = arr; fr.t = t
        return True
    X['facts'][i] = old
    return False


def _order_before(H, fr, key='before', fixed=0):
    """The Before cards in another order (the same cards: rows of 2 pair them differently). PK4 and K (5 Dec) also the
    This year cards (key 'this_year') and the warm-up's review cards ('cards', fixed=1: the Check stays last, the
    going-over note says so): a tall card beside another tall one, not beside a short one."""
    import itertools
    lst = H[key]
    b0 = list(lst)
    m = len(b0) - fixed
    for p in itertools.permutations(range(m)):
        if list(p) == list(range(m)): continue
        lst[:] = [b0[k] for k in p] + b0[m:]
        t = fr.measure()
        if t < fr.t - .5 or fr.gain(t): fr.t = t; return True
    lst[:] = b0
    return False


def _order_cards(H, key, fr):
    """G1 to G5 (5 Dec): the cards of one section (H[key]: 'this_year' or 'before') in another order, the same cards
    (numbered in the new order): rows of 2 or 3 pair them differently, and a card that takes the full row (a wide
    drawing, a long answer box) first or last leaves the others side by side instead of each alone on its row. The order
    that needs least is kept (PK4 and K: _order_before, the first order that needs less)."""
    import itertools
    b0 = list(H[key])
    best = (fr.t - .5, None)
    for p in itertools.permutations(range(len(b0))):
        if list(p) == list(range(len(b0))): continue
        H[key][:] = [b0[k] for k in p]
        t = fr.measure()
        if t < best[0]: best = (t, p)
    if best[1] is None:
        H[key][:] = b0
        return False
    H[key][:] = [b0[k] for k in best[1]]; fr.t = best[0]
    return True


HOME_LEAN_SMALL = 15                     # PK4 and K homework: keep swapping until 15 mm to spare (G1 to G5: FIT.LEAN)


ONE_BEFORE = {('g1-make-tally-charts', 'Core'), ('g1-block-diagrams', 'Core'), ('g1-interpret-pictograms-2-5-and-10', 'Core'),
              ('g1-interpret-pictograms-1-1', 'Support')}


def n_before(g, sup):
    """Before cards on homework: Core 3, Support 2. PK4 and K (Tim, 5 Dec: one printed page, 9 questions Core and 7
    Support): Core 1, Support 2 (Facts 5 and 2, fluency.HOME_SMALL; This year 3)."""
    if g in ('PK', 'K'): return 2 if sup else 1
    return 2 if sup else 3


def homework(slug, level, week=None):
    r = C.row(slug); g = r['grade']
    week = week or r['week'] or 1
    rng = lambda part: random.Random(f'{slug}|home|{level}|{part}')
    sup = level == 'Support'
    small = g in ('PK', 'K')
    facts = F.quick_facts(g, week, C.day_of(slug), sup, paper='home')
    this_year = [step_item(slug, level, rng('today'), 'today')]
    rs = recent_step(slug)
    if rs: this_year.append(step_item(rs, level, rng('recent'), 'recent'))
    pc = check_card(slug, level, 1, rng('prereq'))
    if pc: this_year.append(pc)
    if len([x for x in this_year if x]) < 3:
        es = earlier_this_year(slug, {rs})
        if es: this_year.append(step_item(es, level, rng('earlier'), 'earlier'))
    if len([x for x in this_year if x]) < 3:                 # the first lessons of the year: another Check question
        pc2 = check_card(slug, level, 2, rng('prereq2'))
        if pc2 and (not pc or pc2['prompt'] != pc['prompt'] or pc2['answer'] != pc['answer']): this_year.append(pc2)
    for k in range(6):                                       # nothing earlier at all (a week 1 enrichment lesson):
        if len([x for x in this_year if x]) >= 3: break      # one more question on today's lesson
        t2 = step_item(slug, level, rng(f'today{k + 2}'), 'today')
        if t2 and all((t2['prompt'], str(t2['answer'])) != (x['prompt'], str(x['answer'])) for x in this_year if x): this_year.append(t2)
    this_year = [x for x in this_year if x][:3]
    warm = warmup(slug, level, week)
    avoid = {c.get('bank') for c in warm['cards'] if c['part'] == 'before'} | {c.get('domain') for c in warm['cards'] if c.get('domain')}
    nb = n_before(g, sup)
    # G1 and G2 (Tim, 5 Dec): when the lesson's question is a chart, 2 Before cards instead of 3 (one page)
    # (a data lesson, bank stats: its chart, table or line plot; or the lesson's own card drawn as a chart)
    own = [c for c in this_year if c.get('source_step') == slug]
    if g in ('G1', 'G2') and (r.get('bank') == 'stats' or any(FIT.is_chart(c.get('picture') or '', c.get('prompt') or '') for c in own)):
        nb = min(nb, 2)
    # G1 tally charts, block diagrams and picture graphs still over one page with 2 (Tim, 5 Dec night): 1 Before card
    if (slug, level) in ONE_BEFORE: nb = 1
    before = review_items(slug, g, level, nb, rng('before'), avoid=avoid)
    if len(before) < nb:
        before += review_items(slug, g, level, nb - len(before), rng('before2'), avoid={c.get('domain') for c in before})
    H = dict(slug=slug, title=r['title'], grade=g, level=level, week=week, facts=facts, this_year=this_year, before=before)
    return fit_home(H, rng("fit"))


def _swap_review(it, g, level, rng, avoid, need_below, need, k=4):
    """Other review cards (another domain, or the same domain drawn again) that need less than need_below mm (need(c):
    the card's height), the k smallest first."""
    gg = it.get('source_grade') or g
    out = []
    for b, d in B.review_domains(gg):                     # only domains that have content of grade gg
        if d in avoid: continue
        for j in range(3):
            c = B.review_item(b, d, gg, level, random.Random(f'{rng.random()}|{b}|{d}|{j}'))
            name = B.domain_name(b, d)
            c = _tag(c, 'before', None, f'{name} ({gg})', gg, f'{gg} {name.lower()} lessons')
            n = need(c)
            if n < need_below: out.append((n, len(out), c))
    return [c for _, _, c in sorted(out)[:k]]


def _pic_choice(c, kind, g):
    """True when a scheduler card is answered by circling pictures (paper.js .pcx; fit.py 'pcx', or 'cpic')."""
    from . import render as R
    if 'expr' in c: return False                          # a quick fact
    return any(a[0] in ('pcx', 'cpic') for a in FIT.Card(R._item(0, c, c.get('source_step') or 'x', kind), g).ans)


def _card_mm(c, kind, g, W=95):
    """A scheduler card's height (mm) in the paper player, W mm wide, its drawings at their minimum size."""
    from . import render as R          # render imports this module
    return FIT.card_mm(R._item(0, c, c.get('source_step') or 'x', kind), g, W)


def _card_mm_any(c, kind, g):
    """PK4 and K (5 Dec): a card's height at its shortest width, 3 or 2 to a row or the full row (a card alone, as the
    one Before card on Core homework is), so a swap that helps at another width than 95 mm is not passed over."""
    return min(_card_mm(c, kind, g, w) for w in (62.67, 95, 192))


class _Fit:
    """The whole paper's fit, kept up to date through trials: PK4 and K fit.tightness (mm over the room, negative = to
    spare, the tightest mix of columns); G1 to G5 (5 Dec) fit.score, the mix of columns the player chooses (a paper still
    on 2 pages scores above every one that fits). protect(card): a card no trial may swap out (None: any)."""

    def __init__(self, kind, X):
        self.kind, self.X = kind, X
        self.young = X['grade'] in ('PK', 'K')
        self.protect = None
        self.extra = extra_mm(X['slug'], kind, X['level'])
        self.t = self.measure()

    def snapshot(self):
        return {k: list(self.X[k]) for k in ('facts', 'cards', 'this_year', 'before') if k in self.X}, self.t

    def restore(self, snap):
        for k, v in snap[0].items(): self.X[k][:] = v
        self.t = snap[1]

    def restore_if_worse(self, snap):
        """G1 to G5: never end worse than the mix the swaps started from (the swaps look one step ahead)."""
        if self.young or self.measure() <= snap[1]: return False
        self.restore(snap)
        return True

    def gain(self, t):
        """PK4 and K: t (a trial's need less room) puts a paper that is over one page onto one, by any amount."""
        return self.X['grade'] in ('PK', 'K') and self.t > FIT.PX and t <= FIT.PX and t < self.t - .01

    def measure(self):
        from . import render as R
        P = R.paper_json(self.kind, self.X, self.X['slug'])
        return (FIT.tightness(P) if self.young else FIT.score(P)) + self.extra

    def trial(self, lst, i, new, by=.5):
        """Put new at lst[i]; keep it when the paper then needs at least `by` mm less (PK4 and K, from 5 Dec: or any less
        when that brings a paper over one page onto one), else put the old one back. Never a protected card."""
        if self.protect and self.protect(lst[i]): return False
        if self.X['grade'] in ('PK', 'K') and lst is not self.X['facts'] and self._repeat(lst, i, new): return False
        old = lst[i]; lst[i] = new
        t = self.measure()
        if t < self.t - by or self.gain(t): self.t = t; return True
        if self.X['grade'] in ('PK', 'K') and lst is not self.X['facts'] and len(lst) > 1 and self._reorder(lst, by): return True
        lst[i] = old
        return False

    def _repeat(self, lst, i, new):
        """PK4 and K (5 Dec): new would print the same words as another card on the paper ("Circle the longer pencil."
        twice): never swapped in."""
        others = [c for c in self.X.get('cards', []) + self.X.get('this_year', []) + self.X.get('before', []) if c is not lst[i]]
        return any(c.get('prompt') == new.get('prompt') for c in others)

    def _reorder(self, lst, by):
        """PK4 and K (5 Dec): the trial's card list in its best other order (a smaller card may help only beside another
        card); the warm-up's Check stays last. Kept as trial() keeps a swap."""
        import itertools
        b0 = list(lst)
        m = len(b0) - (1 if lst is self.X.get('cards') and b0[-1]['part'] == 'prereq' else 0)
        best = (self.t - by, None)
        for p in itertools.permutations(range(m)):
            if list(p) == list(range(m)): continue
            lst[:] = [b0[k] for k in p] + b0[m:]
            t = self.measure()
            if t < best[0] or (best[1] is None and self.gain(t)): best = (t, list(lst))
        if best[1] is None:
            lst[:] = b0
            return False
        lst[:] = best[1]; self.t = best[0]
        return True


def _finish(X, fr, rows):
    """over_mm from the paper player's layout; rows_mm (the pilot HTML's card rows) from the older fixed-width model."""
    from . import render as R
    X['over_mm'] = FIT.over_mm(R.paper_json(fr.kind, X, X['slug']))
    avail, need = rows(X)
    X['rows_mm'] = FIT.share(avail, need) if FIT.fits(avail, need) else need


def fit_home(H, rng):
    """One page (Tim, 4 Dec): while the paper (fit.paper_fit, the paper player's print layout) has under FIT.LEAN mm to
    spare (PK4 and K: HOME_LEAN_SMALL, as fit.py reads young papers short), swap a Before card for a smaller review
    card, the recent-lesson card for another earlier lesson, today's
    question for another variant, the Check question for another, or a mental fact for a shorter one, or put the facts
    or the Before cards in another order. A swap is kept only when the whole paper needs less. H['over_mm'] records what is still over
    (0 = fits). PK4 and K (5 Dec): the facts in their best arrangement, a wide-picture fact on 2 columns with its box
    beside it where that helps (_arrange_facts, also after a mental fact's swap); the This year cards in another order
    too, and the card list reordered after a swap that alone does not help (_Fit._reorder); more variants, earlier
    lessons and review cards tried, a card's height taken at its shortest width (_card_mm_any); a second pass that tries
    taller cards too (_loose_pass); a swap that brings the paper onto one page kept even when it saves under .5 mm
    (_Fit.gain); and never a card with the same words as another card on the paper (_Fit._repeat). G1 to G5 (5 Dec):
    the paper scored as the player lays it out (fit.score); This year's cards also in the order that packs best
    (_order_cards); Support keeps its picture-choice cards while another card can be swapped; the paper never ends worse
    than the mix it started from; a paper still short of room tries again with other review cards (the best try kept)."""
    g, level, kind = H['grade'], H['level'], 'homework'
    fr = _Fit(kind, H)
    small = g in ('PK', 'K')
    if not small: return _fit_home_g15(H, fr, rng)
    cm = lambda c, W=95: _card_mm_any(c, kind, g)

    def review():
        for i in sorted(range(len(H['before'])), key=lambda i: -cm(H['before'][i])):
            for alt in _swap_review(H['before'][i], g, level, rng, {c.get('domain') for c in H['before']}, 1e9 if _loose(H) else cm(H['before'][i]) - .5, cm,
                                    k=16 if _loose(H) else 8):
                if fr.trial(H['before'], i, alt): return True
        return False
    _widen_facts(H, fr)
    steps = [lambda: _widen_facts(H, fr), review, lambda: _order_before(H, fr), lambda: _order_before(H, fr, 'this_year'),
             lambda: _swap_steps(H, 'this_year', fr, cm, 62), lambda: _swap_today(H, fr, cm, 62), lambda: _swap_check(H, 'this_year', fr, cm, 62, (2, 3, 4, 5, 0)),
             lambda: _swap_mental(H, fr)]
    kw = dict(rounds=40, lean=HOME_LEAN_SMALL)
    _fit_loop(fr, steps, **kw)
    _loose_pass(H, lambda: _fit_loop(fr, steps, **kw))
    _finish(H, fr, FIT.home_rows)
    return H


def _fit_home_g15(H, fr, rng):
    """fit_home for G1 to G5 (5 Dec): the swaps, scored as the player lays the paper out (fit.score); never ending worse
    than the starting mix; the Before cards also swapped all at once (a Before row of quick facts packs as a facts grid
    only when every card is one); a paper still short of room tried again with other review cards, and once the way the
    swaps ran before (the tightest mix, cards sized at half the row), the best try kept."""
    from . import render as R
    g, level, kind = H['grade'], H['level'], 'homework'
    snap = fr.snapshot()
    # a card's size at a third (62 mm) and at half the row (95 mm) together, so a card that is smaller only at half the
    # row (its drawing beside its answer, paper.js .pbside) is tried too
    cm2 = lambda c, W=95: _card_mm(c, kind, g, 62) + _card_mm(c, kind, g, 95)
    cm1 = lambda c, W=95: _card_mm(c, kind, g, W)

    def run(rr, review_last=False, old=False, group_first=False):
        cm = cm1 if old else cm2

        def review():
            for i in sorted(range(len(H['before'])), key=lambda i: -cm(H['before'][i])):
                for alt in _swap_review(H['before'][i], g, level, rr, {c.get('domain') for c in H['before']}, cm(H['before'][i]) - .5, cm):
                    if fr.trial(H['before'], i, alt): return True
            return False

        def review_all():
            # every Before card at once for its smallest other review card (each in its own domain)
            b0 = list(H['before']); dom = {c.get('domain') for c in b0}; new = []
            for c0 in b0:
                alt = [] if fr.protect and fr.protect(c0) else _swap_review(c0, g, level, rr, dom, cm(c0) - .5, cm, k=1)
                new.append(alt[0] if alt else c0)
                if alt: dom.add(alt[0].get('domain'))
            if all(a is b for a, b in zip(b0, new)): return False
            H['before'][:] = new
            t = fr.measure()
            if t < fr.t - .5: fr.t = t; return True
            H['before'][:] = b0
            return False
        if old:                                            # the tightest mix of columns (fit.tightness), as before 5 Dec
            fr.measure = lambda: FIT.tightness(R.paper_json(fr.kind, fr.X, fr.X['slug'])) + fr.extra; fr.t = fr.measure()
        try:
            _order_facts(H, fr)
            if not old: _order_cards(H, 'this_year', fr)   # This year's cards in the order that packs best
            steps = [lambda: _order_facts(H, fr), review, lambda: _order_cards(H, 'before', fr)] + \
                ([] if old else [lambda: _order_cards(H, 'this_year', fr)]) + [lambda: _swap_steps(H, 'this_year', fr, cm, 62),
                 lambda: _swap_today(H, fr, cm, 62), lambda: _swap_check(H, 'this_year', fr, cm, 62, (2, 3, 4, 5, 0)), lambda: _swap_mental(H, fr)]
            if review_last: steps = [x for x in steps if x is not review] + [review]
            if group_first: steps.insert(1, review_all)
            else: steps.append(review_all)                 # last: only when no one swap helps
            if level == 'Support':
                # keep the picture-choice cards (base-ten blocks, ten frames to circle) while another card can be swapped
                # instead; only then may they be swapped too
                fr.protect = lambda c: _pic_choice(c, kind, g)
                _fit_loop(fr, steps, rounds=20)
                fr.protect = None
            _fit_loop(fr, steps, rounds=20)
        finally:
            if old: del fr.measure; fr.t = fr.measure()
        fr.restore_if_worse(snap)
    run(rng)
    if fr.t > -FIT.LEAN:
        # the swaps look one step ahead, so a paper still short of room tries again from the start with other review
        # cards drawn (once with the Before swaps last, once with every Before card swapped at once first, once the way
        # the swaps ran before); the best try is kept (the first on a tie)
        best = fr.snapshot()
        for k, last, old, gf in ((1, False, False, False), (2, True, False, False), (3, False, False, True), (0, False, True, False)):
            fr.restore(snap)
            run(random.Random(f'{H["slug"]}|home|{level}|fit|{k}') if k else random.Random(f'{H["slug"]}|home|{level}|fit'), last, old, gf)
            if fr.t < best[1] - .5: best = fr.snapshot()
            if fr.t <= -FIT.LEAN: break
        fr.restore(best)
    _finish(H, fr, FIT.home_rows)
    return H


if __name__ == '__main__':
    import sys
    s = sys.argv[1] if len(sys.argv) > 1 else 'g2-compare-numbers-to-1000'
    for lv in ('Core', 'Support'):
        w = warmup(s, lv)
        print(lv, [(f['expr'], f['answer']) for f in w['facts']])
        for c in w['cards']: print('  W', c['part'], c.get('bank'), c['source_title'], '|', c['prompt'], c['answer'].get('value', c['answer'].get('right')))
        h = homework(s, lv)
        for c in h['this_year'] + h['before']: print('  H', c['part'], c.get('bank'), c['source_title'], '|', c['prompt'], c['answer'].get('value', c['answer'].get('right')))
