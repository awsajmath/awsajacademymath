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

_LEAN_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'fit_overrides.json')
_LEAN = _json.load(open(_LEAN_FILE)) if _os.path.isfile(_LEAN_FILE) else {}


def lean_of(slug, kind, level):
    """How hard this paper prefers compact cards (0 none .. 3), from fitloop.py: set where the paper player's print
    of the paper needed more than one page (fit_overrides.json, committed so every build is the same)."""
    return _LEAN.get(f'{slug}|{kind}|{level}', 0)


def cost(it, g, home=True):
    """How much page a card takes in the paper player's print: its height, plus a full row for 3 or more picture
    choices (each at least 2.5 cm) or a wide drawing."""
    n = FIT.card_need(it, 58 if home else 88, g, home)
    a = it['answer']
    if a['type'] == 'circle' and sum(1 for o in a['options'] if str(o).lstrip().startswith('<svg')) >= 3: n += 40
    if it.get('picture'):
        m = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', it['picture'])
        if m and float(m.group(1)) / float(m.group(2)) > 2.6: n += 25
    if a['type'] == 'choice' and len(a['options']) > 3: n += 20
    return n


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


def review_items(slug, g, level, k, rng, avoid=(), lean=0):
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
        if lean:                                          # the most compact of several domains and draws
            st = (i0 + 3 * len(out)) % len(doms)
            cands = []
            for j in range(min(len(doms), 3 + 2 * lean)):
                bb, dd = doms[(st + j) % len(doms)]
                for t in range(1 + lean):
                    c = B.review_item(bb, dd, gg, level, random.Random(f'{slug}|lean|{len(out)}|{bb}|{dd}|{t}'))
                    cands.append((cost(c, g), j, t, bb, dd, c))
            _, _, _, b, d, it = min(cands, key=lambda x: x[:3])
            used.update({b, d})
        else:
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
        return _tag(it, 'prereq', slug, f'{C.row(slug)["title"]}: Check', C.row(slug)['grade'],
                    reteach=C.row(prereq_step(slug))['title'] if prereq_step(slug) else C.row(slug)['title'])
    ps = prereq_step(slug)
    return step_item(ps, level, rng, 'prereq') if ps else None


def _step(step, level, rng, part, slug, lean, home):
    """step_item, or (lean 2+) the most compact of several draws of it."""
    if lean < 2: return step_item(step, level, rng, part)
    cs = [step_item(step, level, random.Random(f'{slug}|lean|{part}|{k}'), part) for k in range(1 + 3 * lean)]
    cs = [c for c in cs if c]
    return min(cs, key=lambda c: cost(c, c['grade'], home)) if cs else None


def _check(slug, level, which, rng, lean, home, avoid=()):
    if lean < 2: return check_card(slug, level, which, rng)
    cs = [c for c in (check_card(slug, level, j, rng) for j in range(3)) if c and c['prompt'] not in avoid]
    return min(cs, key=lambda c: cost(c, C.row(slug)['grade'], home)) if cs else check_card(slug, level, which, rng)


def _lean_facts(facts, g, level, slug, lean):
    """lean 3: every mental fact as its most compact variant (one line)."""
    if lean < 3: return facts
    from . import mental as M
    sup = level == 'Support'
    for i, f0 in enumerate(facts):
        if f0.get('form') != 'mental': continue
        alts = [M.make(f0['skill'], g, random.Random(f'{slug}|lf|{i}|{k}'), sup) for k in range(12)]
        alts = [a_ for a_ in alts if a_['expr'] not in [x['expr'] for x in facts]]
        if not alts: continue
        b_ = min(alts, key=lambda a_: len(a_['expr']))
        if len(b_['expr']) < len(f0['expr']):
            if not sup: b_['pic'] = None
            for k_ in ('stage', 'stage_name', 'src', 'strand', 'role'): b_[k_] = f0[k_]
            b_['key'] = ('m', b_['expr']); facts[i] = b_
    return facts


def warmup(slug, level, week=None, day=None, fluency_level=None):
    r = C.row(slug); g = r['grade']
    week = week or r['week'] or 1
    rng = lambda part: random.Random(f'{slug}|warm|{level}|{part}')
    sup = level == 'Support'
    lean = lean_of(slug, 'warmup', level)
    facts = _lean_facts(F.quick_facts(g, week, C.day_of(slug) if day is None else day, sup, level=fluency_level, paper='warm'), g, level, slug, lean)
    cards = []
    rs = recent_step(slug)
    if rs: cards.append(_step(rs, level, rng('recent'), 'recent', slug, lean, False))
    es = earlier_this_year(slug, {rs})
    if es:
        cards.append(_step(es, level, rng('earlier'), 'earlier', slug, lean, False))
    used = {c['bank'] for c in cards if c}
    if not es:                                   # early in the year: last year's content
        pg = gprev(g) or g
        it = review_items(slug, pg, level, 1, rng('earlier'), avoid=used, lean=lean)
        for x in it: x['part'] = 'earlier'; x['source_title'] = x['source_title'].replace(')', ', end of last year)')
        cards += it
    used |= {c.get('bank') for c in cards if c} | {c.get('domain') for c in cards if c and c.get('domain')}
    cards = [c for c in cards if c]
    cards += review_items(slug, g, level, max(1, 3 - len(cards)), rng('before'), avoid=used, lean=lean)
    if len(cards) < 3:
        cards += review_items(slug, g, level, 3 - len(cards), rng('before2'), avoid={c.get('domain') for c in cards}, lean=lean)
    pc = _check(slug, level, 0, rng('prereq'), lean, False)
    cards = cards[:3]
    if pc: cards.append(pc)
    W = dict(slug=slug, title=r['title'], grade=g, level=level, week=week, facts=facts, cards=cards)
    for _ in range(4):                       # one page: swap the neediest review card (never the Check) if needed
        avail, need = FIT.warm_rows(W)
        if FIT.fits(avail, need): break
        rv = [i for i, c in enumerate(W['cards']) if c['part'] in ('before', 'earlier') and c['source_step'] is None]
        if not rv: break
        i = max(rv, key=lambda i: FIT.card_need(W['cards'][i], 88, g))
        alt = _swap_review(W['cards'][i], g, level, rng('fit'), {c.get('domain') for c in W['cards']}, 88, FIT.card_need(W['cards'][i], 88, g) - .1, False)
        if not alt: break
        alt['part'] = W['cards'][i]['part']; W['cards'][i] = alt
    avail, need = FIT.warm_rows(W)
    W['over_mm'] = round(max(0, sum(need) - avail), 1)
    W['rows_mm'] = FIT.share(avail, need) if FIT.fits(avail, need) else need
    return W


def homework(slug, level, week=None):
    r = C.row(slug); g = r['grade']
    week = week or r['week'] or 1
    rng = lambda part: random.Random(f'{slug}|home|{level}|{part}')
    sup = level == 'Support'
    small = g in ('PK', 'K')
    lean = lean_of(slug, 'homework', level)
    facts = _lean_facts(F.quick_facts(g, week, C.day_of(slug), sup, paper='home'), g, level, slug, lean)
    this_year = [_step(slug, level, rng('today'), 'today', slug, lean, True)]
    rs = recent_step(slug)
    if rs: this_year.append(_step(rs, level, rng('recent'), 'recent', slug, lean, True))
    pc = _check(slug, level, 1, rng('prereq'), lean, True)
    if pc: this_year.append(pc)
    if len([x for x in this_year if x]) < 3:
        es = earlier_this_year(slug, {rs})
        if es: this_year.append(step_item(es, level, rng('earlier'), 'earlier'))
    if len([x for x in this_year if x]) < 3:                 # the first lessons of the year: another Check question
        pc2 = check_card(slug, level, 2, rng('prereq2'))
        if pc2 and (not pc or pc2['prompt'] != pc['prompt'] or pc2['answer'] != pc['answer']): this_year.append(pc2)
    this_year = [x for x in this_year if x][:3]
    warm = warmup(slug, level, week)
    avoid = {c.get('bank') for c in warm['cards'] if c['part'] == 'before'} | {c.get('domain') for c in warm['cards'] if c.get('domain')}
    before = review_items(slug, g, level, 2 if sup else 3, rng('before'), avoid=avoid, lean=lean)
    if len(before) < (2 if sup else 3):
        before += review_items(slug, g, level, (2 if sup else 3) - len(before), rng('before2'), avoid={c.get('domain') for c in before}, lean=lean)
    H = dict(slug=slug, title=r['title'], grade=g, level=level, week=week, facts=facts, this_year=this_year, before=before)
    return fit_home(H, rng("fit"))


def _swap_review(it, g, level, rng, avoid, card_mm, need_below, home=True):
    """Another review card (another domain, or the same domain drawn again) that needs less than need_below mm."""
    gg = it.get('source_grade') or g
    best = None
    for b, d in B.review_domains(gg) + B.review_domains(g):
        if d in avoid: continue
        for k in range(3):
            c = B.review_item(b, d, gg, level, random.Random(f'{rng.random()}|{b}|{d}|{k}'))
            n = FIT.card_need(c, card_mm, g, home)
            if n < need_below and (not best or n < best[0]):
                name = B.domain_name(b, d)
                best = (n, _tag(c, 'before', None, f'{name} ({gg})', gg, f'{gg} {name.lower()} lessons'))
        if best and best[0] < need_below - 8: break
    return best[1] if best else None


def fit_home(H, rng):
    """One page (Tim, 4 Dec): while the cards' needs do not fit, swap the neediest Before card for a smaller review
    card, then the recent-lesson card for another earlier lesson. H['over_mm'] records what is still over (0 = fits)."""
    g, level = H['grade'], H['level']
    bf_w = 58 if len(H['before']) == 3 else 88
    for _ in range(14):
        avail, need = FIT.home_rows(H)
        if FIT.fits(avail, need): break
        over = sum(need) - avail
        cands = sorted(range(len(H['before'])), key=lambda i: -FIT.card_need(H['before'][i], bf_w, g, True))
        done = False
        for i in cands[:1]:
            cur = FIT.card_need(H['before'][i], bf_w, g, True)
            alt = _swap_review(H['before'][i], g, level, rng, {c.get('domain') for c in H['before']}, bf_w, cur - .5)
            if alt: H['before'][i] = alt; done = True
        if done: continue
        rec = [i for i, c in enumerate(H['this_year']) if c['part'] in ('recent', 'earlier')]
        if rec:
            i = rec[0]; cur = FIT.card_need(H['this_year'][i], 58, g, True)
            for s_ in C.before(H['slug'])[:12]:
                c = step_item(s_, level, random.Random(f'{H["slug"]}|fit|{s_}'), H['this_year'][i]['part'])
                if c and FIT.card_need(c, 58, g, True) < cur - .1: H['this_year'][i] = c; done = True; break
        if not done:                                            # today's question drawn again (another variant)
            for i, c0 in enumerate(H['this_year']):
                if c0['part'] != 'today': continue
                cur = FIT.card_need(c0, 58, g, True)
                best = min((step_item(H['slug'], level, random.Random(f'{H["slug"]}|today|{level}|{k}'), 'today') for k in range(12)),
                           key=lambda c: FIT.card_need(c, 58, g, True))
                if FIT.card_need(best, 58, g, True) < cur - .5: H['this_year'][i] = best; done = True
        if not done:                                            # the lesson's other Check questions
            pc = [i for i, c in enumerate(H['this_year']) if c['part'] == 'prereq']
            for i in pc:
                cur = FIT.card_need(H['this_year'][i], 58, g, True)
                for j in range(3):
                    c = check_card(H['slug'], level, j, rng)
                    if c and c['prompt'] != H['this_year'][i]['prompt'] and FIT.card_need(c, 58, g, True) < cur - .5 and \
                            all(c['prompt'] != x['prompt'] for x in H['this_year']):
                        H['this_year'][i] = c; done = True; break
        if not done:                                            # a shorter variant of the tallest mental fact
            from . import mental as M
            sup = level == 'Support'; cols = FIT.home_cols(g, len(H['facts'])); cm = (188 - (cols - 1) * 2.5) / cols
            fn = lambda f: FIT.fact_need(f, cm, g, sup, FIT.home_box(g))
            ms = sorted([i for i, f in enumerate(H['facts']) if f.get('form') == 'mental'], key=lambda i: -fn(H['facts'][i]))
            for i in ms[:1]:
                f0 = H['facts'][i]
                alts = [M.make(f0['skill'], g, random.Random(f'{H["slug"]}|short|{k}'), sup) for k in range(20)]
                alts = [a_ for a_ in alts if a_['expr'] not in [x['expr'] for x in H['facts']]]
                if alts:
                    b_ = min(alts, key=fn)
                    if fn(b_) < fn(f0) - .5:
                        if not sup: b_['pic'] = None
                        for k_ in ('stage', 'stage_name', 'src', 'strand', 'role'): b_[k_] = f0[k_]
                        b_['key'] = ('m', b_['expr']); H['facts'][i] = b_; done = True
        if not done: break
    avail, need = FIT.home_rows(H)
    H['over_mm'] = round(max(0, sum(need) - avail), 1)
    H['rows_mm'] = FIT.share(avail, need) if FIT.fits(avail, need) else need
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
