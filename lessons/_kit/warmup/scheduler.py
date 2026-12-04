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
Homework: Facts (Core 8, Support 6; PK and K 6 and 4) + This year 3 (today, recent, the Check) + Before (Core 3, Support 2)
from 3 or 2 different domains, none the warm-up's.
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
    # one page (the paper player's print layout, fit.paper_fit): swap a review card (never the Check) while the paper
    # has under FIT.LEAN mm to spare, the neediest card first; a swap is kept only when the whole paper needs less
    fr = _Fit('warm-up', W)
    cm = lambda c: _card_mm(c, 'warm-up', g)
    for _ in range(4):
        if fr.t <= -FIT.LEAN: break
        rv = [i for i, c in enumerate(W['cards']) if c['part'] in ('before', 'earlier') and c['source_step'] is None]
        done = False
        for i in sorted(rv, key=lambda i: -cm(W['cards'][i])):
            alts = _swap_review(W['cards'][i], g, level, rng('fit'), {c.get('domain') for c in W['cards']}, cm(W['cards'][i]) - .1, cm)
            for alt in alts:
                alt['part'] = W['cards'][i]['part']
                if fr.trial(W['cards'], i, alt): done = True; break
            if done: break
        if not done: break
    _finish(W, fr, FIT.warm_rows)
    return W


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
    before = review_items(slug, g, level, 2 if sup else 3, rng('before'), avoid=avoid)
    if len(before) < (2 if sup else 3):
        before += review_items(slug, g, level, (2 if sup else 3) - len(before), rng('before2'), avoid={c.get('domain') for c in before})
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


def _card_mm(c, kind, g, W=95):
    """A scheduler card's height (mm) in the paper player, W mm wide, its drawings at their minimum size."""
    from . import render as R          # render imports this module
    return FIT.card_mm(R._item(0, c, c.get('source_step') or 'x', kind), g, W)


class _Fit:
    """The whole paper's fit (fit.tightness: mm over the room, negative = to spare), kept up to date through trials."""

    def __init__(self, kind, X):
        self.kind, self.X = kind, X
        self.t = self.measure()

    def measure(self):
        from . import render as R
        return FIT.tightness(R.paper_json(self.kind, self.X, self.X['slug']))

    def trial(self, lst, i, new, by=.5):
        """Put new at lst[i]; keep it when the paper then needs at least `by` mm less, else put the old one back."""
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
    spare, swap a Before card for a smaller review card, the recent-lesson card for another earlier lesson, today's
    question for another variant, the Check question for another, or a mental fact for a shorter one. A swap is kept
    only when the whole paper needs less. H['over_mm'] records what is still over (0 = fits)."""
    g, level, kind = H['grade'], H['level'], 'homework'
    fr = _Fit(kind, H)
    cm = lambda c, W=95: _card_mm(c, kind, g, W)
    for _ in range(14):
        if fr.t <= -FIT.LEAN: break
        done = False
        for i in sorted(range(len(H['before'])), key=lambda i: -cm(H['before'][i])):
            for alt in _swap_review(H['before'][i], g, level, rng, {c.get('domain') for c in H['before']}, cm(H['before'][i]) - .5, cm):
                if fr.trial(H['before'], i, alt): done = True; break
            if done: break
        if done: continue
        for i, c0 in enumerate(H['this_year']):                 # the recent-lesson card: another earlier lesson
            if c0['part'] not in ('recent', 'earlier'): continue
            cur = cm(c0, 62)
            for s_ in C.before(H['slug'])[:12]:
                c = step_item(s_, level, random.Random(f'{H["slug"]}|fit|{s_}'), c0['part'])
                if c and cm(c, 62) < cur - .1 and fr.trial(H['this_year'], i, c): done = True; break
            break
        if not done:                                            # today's question drawn again (another variant)
            for i, c0 in enumerate(H['this_year']):
                if c0['part'] != 'today': continue
                cur = cm(c0, 62)
                vs = [step_item(H['slug'], level, random.Random(f'{H["slug"]}|today|{level}|{k}'), 'today') for k in range(12)]
                for c in sorted([v for v in vs if cm(v, 62) < cur - .5], key=lambda v: cm(v, 62))[:4]:
                    if fr.trial(H['this_year'], i, c): done = True; break
        if not done:                                            # the lesson's other Check questions
            for i in [i for i, c in enumerate(H['this_year']) if c['part'] == 'prereq']:
                cur = cm(H['this_year'][i], 62)
                for j in range(3):
                    c = check_card(H['slug'], level, j, rng)
                    if c and c['prompt'] != H['this_year'][i]['prompt'] and cm(c, 62) < cur - .5 and \
                            all(c['prompt'] != x['prompt'] for x in H['this_year']) and fr.trial(H['this_year'], i, c):
                        done = True; break
        if not done:                                            # a shorter variant of a mental fact, the longest first
            from . import mental as M
            sup = level == 'Support'
            ms = sorted([i for i, f in enumerate(H['facts']) if f.get('form') == 'mental'], key=lambda i: -len(str(H['facts'][i]['expr'])))
            for i in ms:
                f0 = H['facts'][i]
                alts = [M.make(f0['skill'], g, random.Random(f'{H["slug"]}|short|{k}'), sup) for k in range(20)]
                alts = [a_ for a_ in alts if a_['expr'] not in [x['expr'] for x in H['facts']]]
                for b_ in sorted(alts, key=lambda a_: len(str(a_['expr'])))[:6]:
                    if not sup: b_['pic'] = None
                    for k_ in ('stage', 'stage_name', 'src', 'strand', 'role'): b_[k_] = f0[k_]
                    b_['key'] = ('m', b_['expr'])
                    if fr.trial(H['facts'], i, b_): done = True; break
                if done: break
        if not done: break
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
