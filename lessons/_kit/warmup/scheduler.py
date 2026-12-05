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
"""
import random

from . import bank as B
from . import catalog as C
from . import checkcard as K
from . import data as D
from . import fit as FIT
from . import fluency as F
from . import items as I

G = I.G_ORDER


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
    # Check, a mental fact for another of its skill; a swap is kept only when the whole paper needs less
    fr = _Fit('warm-up', W)
    snap = fr.snapshot()
    cm = lambda c, w=95: _card_mm(c, 'warm-up', g, w)
    fx = rng('fit')

    def review():
        rv = [i for i, c in enumerate(W['cards']) if c['part'] in ('before', 'earlier') and c['source_step'] is None]
        for i in sorted(rv, key=lambda i: -cm(W['cards'][i])):
            alts = _swap_review(W['cards'][i], g, level, fx, {c.get('domain') for c in W['cards']}, cm(W['cards'][i]) - .1, cm)
            for alt in alts:
                alt['part'] = W['cards'][i]['part']
                if fr.trial(W['cards'], i, alt): return True
        return False
    _order_facts(W, fr)                       # the tightest facts grid, even on a paper with room to spare
    _fit_loop(fr, [lambda: _order_facts(W, fr), review, lambda: _swap_steps(W, 'cards', fr, cm, 95), lambda: _swap_check(W, 'cards', fr, cm, 95, (0, 3, 4, 5)),
                   lambda: _swap_mental(W, fr)])
    fr.restore_if_worse(snap)
    _finish(W, fr, FIT.warm_rows)
    return W


def _fit_loop(fr, steps, rounds=16, lean=None):
    """Run the swaps in order, starting again from the first after each kept swap, while the paper has under
    lean (default FIT.LEAN) mm to spare."""
    lean = FIT.LEAN if lean is None else lean
    for _ in range(rounds):
        if fr.t <= -lean: return
        if not any(s() for s in steps): return


def _swap_steps(X, key, fr, cm, w):
    """A card on an earlier lesson (recent or earlier this year): another earlier lesson (the same strand first), two
    variants of each, the smallest first. Never the lesson's own question or the Check."""
    lst, slug = X[key], X['slug']
    bank = C.row(slug)['bank']
    for i, c0 in enumerate(lst):
        if c0['part'] not in ('recent', 'earlier') or not c0.get('source_step'): continue
        weeks = 4 if c0['part'] == 'earlier' and key == 'cards' else 0
        pool = [s for s in C.before(slug, min_weeks=weeks) if s != c0['source_step'] and
                all(s != x.get('source_step') for x in lst)][:16] if weeks else \
            [s for s in C.before(slug) if s != c0['source_step'] and all(s != x.get('source_step') for x in lst)][:16]
        pool.sort(key=lambda s: C.row(s)['bank'] != bank)
        cur, alts = cm(c0, w), []
        for s_ in pool:
            for k in range(2):
                c = step_item(s_, X['level'], random.Random(f'{slug}|fit|{s_}|{k}'), c0['part'])
                if c and cm(c, w) < cur - .1: alts.append((cm(c, w), len(alts), c))
        for _, _, c in sorted(alts)[:8]:
            if fr.trial(lst, i, c): return True
    return False


def _swap_today(X, fr, cm, w):
    """Today's question drawn again (another variant of the lesson's own question)."""
    lst, slug = X['this_year'], X['slug']
    for i, c0 in enumerate(lst):
        if c0['part'] != 'today': continue
        cur = cm(c0, w)
        vs = [step_item(slug, X['level'], random.Random(f'{slug}|today|{X["level"]}|{k}'), 'today') for k in range(16)]
        vs = [v for v in vs if v and cm(v, w) < cur - .5 and all((v['prompt'], str(v['answer'])) != (x['prompt'], str(x['answer'])) for x in lst)]
        for c in sorted(vs, key=lambda v: cm(v, w))[:5]:
            if fr.trial(lst, i, c): return True
    return False


def _swap_check(X, key, fr, cm, w, which):
    """The lesson's other Check questions (still the Check: its prerequisite card)."""
    lst, slug = X[key], X['slug']
    for i in [i for i, c in enumerate(lst) if c['part'] == 'prereq']:
        cur = cm(lst[i], w)
        for j in which:
            c = check_card(slug, X['level'], j, random.Random(f'{slug}|fitcheck|{j}'))
            if c and c['part'] == 'prereq' and c['prompt'] != lst[i]['prompt'] and cm(c, w) < cur - .5 and \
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
        seen, uniq = {x['expr'] for x in X['facts']}, []
        for a_ in alts:
            if a_['expr'] not in seen: seen.add(a_['expr']); uniq.append(a_)
        fill = lambda e: '□' in str(e) and not str(e).rstrip().endswith('□')
        for b_ in sorted(uniq, key=lambda a_: (slow(a_, f0), fill(a_['expr']), len(str(a_['expr']))))[:6]:
            if not sup: b_['pic'] = None
            for k_ in ('stage', 'stage_name', 'src', 'strand', 'role'):
                if k_ in f0: b_[k_] = f0[k_]
            b_['key'] = ('m', b_['expr'])
            if fr.trial(X['facts'], i, b_): return True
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


def _order_cards(H, key, fr):
    """The cards of one section (H[key]: 'this_year' or 'before') in another order, the same cards (numbered in the new
    order): rows of 2 or 3 pair them differently, and a card that takes the full row (a wide drawing, a long answer box)
    first or last leaves the others side by side instead of each alone on its row. The order that needs least is kept."""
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


class _Fit:
    """The whole paper's fit, kept up to date through trials: G1 to G5 (5 Dec) fit.score, the mix of columns the player
    chooses (mm over the room, negative = to spare; a paper still on 2 pages scores above every one that fits); PK4 and K
    fit.tightness, the tightest mix, as before. protect(card): a card no trial may swap out (None: any)."""

    def __init__(self, kind, X):
        self.kind, self.X = kind, X
        self.young = X['grade'] in ('PK', 'K')
        self.protect = None
        self.t = self.measure()

    def measure(self):
        from . import render as R
        P = R.paper_json(self.kind, self.X, self.X['slug'])
        return FIT.tightness(P) if self.young else FIT.score(P)

    def snapshot(self):
        return {k: list(self.X[k]) for k in ('facts', 'cards', 'this_year', 'before') if k in self.X}, self.t

    def restore_if_worse(self, snap):
        """G1 to G5: never end worse than the mix the swaps started from (the swaps look one step ahead)."""
        lists, t0 = snap
        if self.young or self.measure() <= t0: return False
        for k, v in lists.items(): self.X[k][:] = v
        self.t = self.measure()
        return True

    def trial(self, lst, i, new, by=.5):
        """Put new at lst[i]; keep it when the paper then needs at least `by` mm less, else put the old one back."""
        if self.protect and self.protect(lst[i]): return False
        old = lst[i]; lst[i] = new
        t = self.measure()
        if t < self.t - by: self.t = t; return True
        lst[i] = old
        return False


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
    (0 = fits). G1 to G5 (5 Dec): the paper is scored as the player lays it out (fit.score), This year's cards are put in
    the order that packs best too, Support keeps its picture-choice cards while another card can be swapped, the paper
    never ends worse than the mix it started from, and a paper still short of room tries again with other review cards
    (the best try kept)."""
    g, level, kind = H['grade'], H['level'], 'homework'
    small = g in ('PK', 'K')
    fr = _Fit(kind, H)
    snap = fr.snapshot()
    cm = lambda c, W=95: _card_mm(c, kind, g, W)
    if not small:
        # G1 to G5 (5 Dec): a card's size at a third (62 mm) and at half the row (95 mm) together, so a card that is
        # smaller only at half the row (its drawing beside its answer, paper.js .pbside) is tried too
        cm = lambda c, W=95: _card_mm(c, kind, g, 62) + _card_mm(c, kind, g, 95)

    def run(rr, review_last=False):
        def review():
            for i in sorted(range(len(H['before'])), key=lambda i: -cm(H['before'][i])):
                for alt in _swap_review(H['before'][i], g, level, rr, {c.get('domain') for c in H['before']}, cm(H['before'][i]) - .5, cm):
                    if fr.trial(H['before'], i, alt): return True
            return False
        _order_facts(H, fr)
        if not small: _order_cards(H, 'this_year', fr)       # G1 to G5 (5 Dec): This year's cards in the order that packs best
        steps = [lambda: _order_facts(H, fr), review, lambda: _order_cards(H, 'before', fr)] + \
                ([lambda: _order_cards(H, 'this_year', fr)] if not small else []) + [lambda: _swap_steps(H, 'this_year', fr, cm, 62),
                 lambda: _swap_today(H, fr, cm, 62), lambda: _swap_check(H, 'this_year', fr, cm, 62, (2, 3, 4, 5, 0)),
                 lambda: _swap_mental(H, fr)]
        if review_last: steps = [x for x in steps if x is not review] + [review]
        if not small and level == 'Support':
            # G1 to G5 Support (5 Dec): keep the picture-choice cards (base-ten blocks, ten frames to circle) while another
            # card can be swapped instead; only then may they be swapped too
            fr.protect = lambda c: _pic_choice(c, kind, g)
            _fit_loop(fr, steps, rounds=20)
            fr.protect = None
        _fit_loop(fr, steps, **(dict(rounds=40, lean=HOME_LEAN_SMALL) if g in ('PK', 'K') else dict(rounds=20)))
        fr.restore_if_worse(snap)
    run(rng)
    if not small and fr.t > -FIT.LEAN:
        # G1 to G5 (5 Dec): the swaps look one step ahead, so a paper still short of room tries again from the start with
        # other review cards drawn (and once with the Before swaps last); the best of the tries is kept (the first on a tie)
        best = fr.snapshot()
        for k, last in ((1, False), (2, True), (3, False)):
            for key, v in snap[0].items(): H[key][:] = v
            fr.t = snap[1]
            run(random.Random(f'{H["slug"]}|home|{level}|fit|{k}'), last)
            if fr.t < best[1] - .5: best = fr.snapshot()
            if fr.t <= -FIT.LEAN: break
        for key, v in best[0].items(): H[key][:] = v
        fr.t = best[1]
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
