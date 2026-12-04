"""The spacing scheduler (replaces the switched-off, broken lessons/_kit/spaced.py; Tim's 4 Dec decisions).

One Warm-up and one Homework per LESSON, the same whatever the pacing. To keep "recent" and "earlier this year" true
for every pacing, only steps taught before this lesson in ALL pacings that have it are used (data.taught_before).

Warm-up (per level, Core and Support):
  Quick facts row: 6 (Core) or 4 (Support) facts from the fluency sequence for the school week (fluency.quick_facts).
  Card 1  recent:            the nearest earlier step of this unit (taught in every pacing).
  Card 2  earlier this year:  a step at least 4 weeks earlier in every pacing, another strand if there is one;
                              early in the year, the previous grade instead.
  Card 3  earlier years:     another domain, from an earlier grade; domains rotate along the unit.
  Card 4  today's prerequisite (the old Check, decision 4): prereq.json `requires`, cross-grade first; its
                              decision point names the reteach lesson.
Homework: Facts (Core 8, Support 6) + This year (today, recent, prerequisite) + Before (Core 3, Support 2 domains).
Everything is seeded by the lesson slug, so the same lesson always gives the same paper.
"""
import random

from . import data as D
from . import fluency as F
from . import items as I

G = I.G_ORDER


def gprev(g, k=1):
    i = G.index(g) - k
    return G[i] if i >= 0 else None


def step_item(step, level, rng, part):
    """A question for a step: its CPV skill if it is a CPV step, else the generator of its strand's domain."""
    P = D.prereq()
    s = P.get(step)
    if not s: return None
    g, t = s['grade'], s['title']
    if s['strand'] == 'Counting and Place Value':
        it = I.cpv(I.skill_of(t), g, level, I.bound_of(t, g), rng, t)
    else:
        dom = I.STRAND_DOMAIN.get(s['strand']) or 'addsub'
        if dom not in I.domains_for(g): dom = I.domains_for(g)[0]
        it = I.other(dom, g, level, rng)
    it.update(part=part, source_step=step, source_title=t, source_grade=g, reteach=t)
    return it


def recent_step(slug):
    before = D.taught_before(slug)
    prev = [s for s in D.previous_in_unit(slug) if s in before]
    if prev: return prev[0]
    if before: return before[0]
    ch = D.prereq().get(slug, {}).get('chain') or []
    return ch[0]['step'] if ch else None


def prereq_step(slug):
    s = D.prereq().get(slug, {})
    req = s.get('requires') or []
    kinds = s.get('requires_kind') or {}
    cross = [r for r in req if kinds.get(r) == 'cross-grade']
    return (cross or req or [None])[0]


def earlier_this_year(slug, avoid):
    cands = [s for s in D.taught_before(slug, min_weeks=4) if s not in avoid]
    P = D.prereq()
    other = [s for s in cands if P.get(s, {}).get('strand') != 'Counting and Place Value']
    return (other or cands or [None])[0]


def lesson_index(slug):
    for i, (s, _, _) in enumerate(D.cpv_lessons()):
        if s == slug: return i
    return 0


def before_items(slug, g, level, k, rng, avoid_domains=()):
    """k long-term questions from DIFFERENT domains, from earlier grades (or earlier this year for PK)."""
    idx = lesson_index(slug)
    out, used = [], set(avoid_domains)
    for back in (1, 2, 1, 2, 0):
        gg = gprev(g, back) if back else g
        if not gg: continue
        doms = [d for d in I.domains_for(gg) if d not in used]
        if not doms: continue
        d = doms[(idx + len(out)) % len(doms)]
        used.add(d)
        it = I.other(d, gg, level, rng)
        it.update(part='before', source_step=None, source_title=f'{I.DOMAIN_NAME[d]} ({gg})', source_grade=gg,
                  reteach=f'{gg} {I.DOMAIN_NAME[d].lower()} lessons')
        out.append(it)
        if len(out) == k: break
    return out


def warmup(slug, level, week=None, day=2, fluency_level=None):
    P = D.prereq(); s = P[slug]; g = s['grade']
    week = week or D.week_of(slug) or 1
    rng = lambda part: random.Random(f'{slug}|warm|{level}|{part}')
    sup = level == 'Support'
    facts = F.quick_facts(g, week, day, sup, level=fluency_level, seed=slug)
    cards = []
    rs = recent_step(slug)
    if rs:
        cards.append(step_item(rs, level, rng('recent'), 'recent'))
    es = earlier_this_year(slug, {rs})
    if es:
        it = step_item(es, level, rng('earlier'), 'earlier')
        cards.append(it)
    else:                                   # early in the year: the end of last year
        pg = gprev(g) or g
        d = [x for x in I.domains_for(pg)]
        dd = d[lesson_index(slug) % len(d)]
        it = I.other(dd, pg, level, rng('earlier'))
        it.update(part='earlier', source_step=None, source_title=f'{I.DOMAIN_NAME[dd]} ({pg}, end of last year)', source_grade=pg,
                  reteach=f'{pg} {I.DOMAIN_NAME[dd].lower()} lessons')
        cards.append(it)
    used = {c['skill'] for c in cards}
    cards += before_items(slug, g, level, 1, rng('before'), avoid_domains=used)
    ps = prereq_step(slug)
    if ps:
        it = step_item(ps, level, rng('prereq'), 'prereq')
        cards.append(it)
    cards = [c for c in cards if c][:4]
    return dict(slug=slug, title=s['title'], grade=g, level=level, week=week, facts=facts, cards=cards)


def homework(slug, level, week=None):
    P = D.prereq(); s = P[slug]; g = s['grade']
    week = week or D.week_of(slug) or 1
    rng = lambda part: random.Random(f'{slug}|home|{level}|{part}')
    sup = level == 'Support'
    # PK and K: 2 cm boxes and pictures do not fit 8 + 3 + 3 on one page, so 6 (Core) or 4 (Support) facts in one row.
    small = g in ('PK', 'K')
    facts = F.quick_facts(g, week, 4, sup, n=(4 if sup else 6) if small else (6 if sup else 8), seed=slug + 'hw')
    today = step_item(slug, level, rng('today'), 'today')
    rs = recent_step(slug)
    this_year = [today]
    if rs: this_year.append(step_item(rs, level, rng('recent'), 'recent'))
    ps = prereq_step(slug)
    if ps: this_year.append(step_item(ps, level, rng('prereq'), 'prereq'))
    this_year = [x for x in this_year if x][:3]
    warm = warmup(slug, level, week)
    avoid = {c['skill'] for c in warm['cards'] if c['part'] == 'before'}
    before = before_items(slug, g, level, 2 if sup else 3, rng('before'), avoid_domains=avoid)
    return dict(slug=slug, title=s['title'], grade=g, level=level, week=week, facts=facts, this_year=this_year, before=before)


if __name__ == '__main__':
    import json
    w = warmup('g2-compare-numbers-to-1000', 'Core')
    print([(f['expr'], f['answer']) for f in w['facts']])
    for c in w['cards']: print(c['part'], c['source_title'], c['prompt'], c['answer'])
    h = homework('g2-compare-numbers-to-1000', 'Support')
    for c in h['this_year'] + h['before']: print('HW', c['part'], c['source_title'], c['prompt'], c['answer'].get('value', c['answer'].get('right')))
