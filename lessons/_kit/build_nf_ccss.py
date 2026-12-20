"""Number Fluency ladders in Common Core order (Tim 20 Dec: ladder option B "core facts first + topic of the week strip",
aligned with CCSS and with our own calendar). Grade 3 first; the other grades keep their White Rose ladders until they
get a spec.

  spec    lessons/papers/fluency/ccss/<grade>.json   (short, hand written: skills, 18 levels, topic strip by week)
  writes  lessons/papers/fluency/<grade>.json        the SAME awsaj-fluency/1 ladder file the papers already read
                                                     (paper.js Easier / Same / Harder, fluencypage.js), plus three
                                                     extra keys the on-screen tool passes on: skill_info, topic_skills, topics
  then    python3 lessons/_kit/build_number_fluency.py   turns it into lessons/player/fluency/<grade>.json as before

Run from the repo root:  python3 lessons/_kit/build_nf_ccss.py [G3 ...]   (then build_number_fluency.py, then the checks)

How to write a spec for another grade (lessons/papers/fluency/ccss/<grade>.json):
  skills        id -> {name, ccss, strand, review?, gen: {kind, ...}, lessons?: [calendar slugs that teach it]}
                Only that grade's CCSS fluency facts (plus a small share of last year's, marked review: true).
                gen kinds: addsub20, skip {steps}, mul / div / muldiv {tables, from}, onezero, missing {tables},
                and for topic skills: round, addsub1000, area, units1000 {units}. Add a kind in GEN below.
  levels        18 entries, easiest first, one per 2 school weeks: {new: [skill ids], mix: {skill id: facts}} with the
                mix adding up to per_level (40). The level name is its new skill's name, or "name" when nothing is new.
                The builder stops if a new skill's level ends before the calendar first teaches it (lessons).
  topic_skills  like skills, for the topic of the week strip (not on the ladder; Pick only)
  topics        [{weeks: [from, to], name, ccss, review?, skills: [skill ids, also existing extra skills]}] covering
                the school weeks; the builder adds each topic's calendar lessons.
Calendar: home/calendar.js (made by build_calendar.js from My Teaching's own calendar), the spec's pace (Standard).
The lessons map (slug -> level) is rebuilt for every lesson of the grade on that calendar: level = ceil(week / 2).
Lessons not on the calendar keep their level. Every fact is checked by check_number_fluency.py afterwards.
"""
import json
import math
import os
import random
import re
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
from warmup import render as R          # noqa: E402  the papers' Quick facts item shape (render._fact_item)
from warmup.steps import S              # noqa: E402

SPEC = os.path.join(ROOT, 'lessons', 'papers', 'fluency', 'ccss')
OUT = os.path.join(ROOT, 'lessons', 'papers', 'fluency')


# ------------------------------------------------------------------ the calendar
def calendar(grade, pace):
    """[(week, slug)] in teaching order, from home/calendar.js (school days -> school weeks)."""
    txt = open(os.path.join(ROOT, 'home', 'calendar.js'), encoding='utf-8').read()
    cal = json.loads(txt[txt.index('{', txt.index('window.AWSAJ_CAL')):txt.rstrip().rstrip(';').rindex('}') + 1])
    days = []
    for w in sorted(cal['weekDates']):
        days += [int(w[1:])] * cal['weekDates'][w]['days']
    out = []
    for block in cal['grades'][grade + '|' + pace]:
        for k, day, _u in block['l']:
            out.append((days[day], cal['lk'][grade][k]))
    return out


def first_weeks(cal):
    fw = {}
    for w, s in cal:
        fw.setdefault(s, w)
    return fw


# ------------------------------------------------------------------ fact makers (papers' fact dicts, see warmup/render._fact_item)
def mul(a, b):
    return {'expr': f'{a} × {b}', 'answer': str(a * b), 'form': '', 'key': ('×', a, b)}


def div(a, b):
    return {'expr': (a, b), 'answer': str(a // b), 'form': 'div-sign', 'key': ('÷', a, b)}


def g_addsub20(g):
    out = []
    for a in range(2, 10):
        for b in range(2, 10):
            if a + b >= 11:
                out.append({'expr': f'{a} + {b}', 'answer': str(a + b), 'key': ('+', a, b)})
                out.append({'expr': f'{a + b} − {b}', 'answer': str(a), 'key': ('−', a + b, b)})
    return out


def g_skip(g):
    out = []
    for st in g['steps']:
        top = 100 if st < 10 else 200
        for k in range(0, top // st - 3):
            n = [st * (k + i) for i in range(4)]
            e = ', '.join(str(x) for x in n[:3]) + ','
            out.append({'expr': e, 'answer': str(n[3]), 'form': 'seq', 'key': ('seq', e)})
    return out


def g_mul(g):
    out, seen = [], set()
    for t in g['tables']:
        for n in range(g.get('from', 1), 11):
            for a, b in ((t, n), (n, t)):
                if (a, b) not in seen:
                    seen.add((a, b)); out.append(mul(a, b))
    return out


def g_div(g):
    out, seen = [], set()
    for t in g['tables']:
        for n in range(max(1, g.get('from', 1)), 11):
            for a, b in ((t * n, t), (t * n, n)):
                if (a, b) not in seen:
                    seen.add((a, b)); out.append(div(a, b))
    return out


def g_muldiv(g):
    return g_mul(g) + g_div(g)


def g_onezero(g):
    out = []
    for n in range(1, 11):
        for f, why in ((mul(n, 1), f'{n} × 1: {n} one time is {n}.'), (mul(1, n), f'1 × {n}: one group of {n} is {n}.'),
                       (mul(n, 0), f'{n} × 0: {n} groups of nothing is 0.'), (mul(0, n), f'0 × {n}: no groups make 0.'),
                       (div(n, 1), f'{n} ÷ 1: {n} in one group is {n}.'), (div(0, n), f'0 ÷ {n}: nothing to share is 0.')):
            f['steps'] = [S(why, f'= {f["answer"]}')]
            out.append(f)
        if n > 1:
            f = div(n, n); f['steps'] = [S(f'{n} ÷ {n}: a number divided by itself is 1.', '= 1')]; out.append(f)
    return out


def g_missing(g):
    out = []
    for t in g['tables']:
        for n in range(2, 11):
            c = t * n
            for e in (f'□ × {t} = {c}', f'{t} × □ = {c}'):
                out.append({'expr': e, 'answer': str(n), 'form': 'mental', 'key': ('m', e),
                            'steps': [S(f'Think of the {t} times table.', f'{t}, {2 * t}, {3 * t} …'),
                                      S(f'Which number times {t} makes {c}?', f'{n} × {t} = {c}'),
                                      S(f'The missing number is {n}.', str(n))]})
    return out


def fmt(n):
    return f'{n:,}'


# topic skills: the on-screen tool's own fact shape {s, t, a}
def t_round(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        to = 10 if len(out) % 2 == 0 else 100
        n = rng.randint(11, 99) if to == 10 and rng.random() < 0.4 else rng.randint(101, 989)
        if n % to == 0 or (n, to) in seen: continue
        seen.add((n, to)); r = (n + to // 2) // to * to
        out.append({'t': f'Round {fmt(n)} to the nearest {to}', 'a': fmt(r)})
    return out


def t_addsub1000(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        a = rng.randint(11, 89) * 10 + (rng.randint(1, 9) if rng.random() < 0.4 else 0)
        b = rng.choice([rng.randint(1, 9) * 10, rng.randint(1, 7) * 100])
        plus = len(out) % 2 == 0
        r = a + b if plus else a - b
        if not 100 <= r < 1000 or (a, b, plus) in seen: continue
        seen.add((a, b, plus))
        out.append({'t': f'{fmt(a)} {"+" if plus else "−"} {fmt(b)}', 'a': fmt(r)})
    return out


def t_area(g, rng):
    out = [{'t': f'{r} rows of {c} squares = □ squares', 'a': str(r * c)} for r in range(2, 10) for c in range(2, 11) if r != c or r < 6]
    rng.shuffle(out)
    return out[:40]


def t_units1000(g, rng):
    out, seen = [], set()
    while len(out) < 40:
        u = g['units'][len(out) % len(g['units'])]
        a, b = rng.randint(2, 19) * 50, rng.randint(1, 18) * 10 * rng.choice([1, 5])
        plus = rng.random() < 0.5
        r = a + b if plus else a - b
        if not 0 < r < 1000 or (a, b, plus, u) in seen: continue
        seen.add((a, b, plus, u))
        out.append({'t': f'{fmt(a)} {u} {"+" if plus else "−"} {fmt(b)} {u} = □ {u}', 'a': fmt(r)})
    return out


GEN = {'addsub20': g_addsub20, 'skip': g_skip, 'mul': g_mul, 'div': g_div, 'muldiv': g_muldiv, 'onezero': g_onezero,
       'missing': g_missing, 'round': t_round, 'addsub1000': t_addsub1000, 'area': t_area, 'units1000': t_units1000}


def easy(f):
    """Support facts: smaller numbers first (a factor or an addend of 5 or less)."""
    nums = [int(x) for x in re.findall(r'\d+', str(f['expr']).replace('□', ''))]
    if f.get('form', '').startswith('div'): nums = [f['expr'][1], int(f['answer'])]
    return min(nums) <= 5 if nums else True


def spread(lists):
    """Interleave the skills' facts in proportion (a bigger share comes up more often all through the level)."""
    tagged = [((i + 0.5) / len(li), j, f) for j, li in enumerate(lists) for i, f in enumerate(li)]
    return [f for _, _, f in sorted(tagged, key=lambda x: (x[0], x[1]))]


def shares(mix, total):
    """Scale a level's mix (facts per skill, adding to per_level) to another total, every skill keeping at least 1."""
    s = sum(mix.values()); raw = {k: v * total / s for k, v in mix.items()}
    out = {k: max(1, int(v)) for k, v in raw.items()}
    for k in sorted(raw, key=lambda k: raw[k] - int(raw[k]), reverse=True):
        if sum(out.values()) >= total: break
        out[k] += 1
    while sum(out.values()) > total:
        k = max(out, key=out.get); out[k] -= 1
    return out


def build(grade):
    sp = json.load(open(os.path.join(SPEC, grade + '.json'), encoding='utf-8'))
    old = json.load(open(os.path.join(OUT, grade + '.json'), encoding='utf-8'))
    WPL, NW = sp['weeks_per_level'], sp['weeks']
    cal = calendar(grade, sp.get('pace', 'Standard')); fw = first_weeks(cal)
    pools, cursor = {}, {}
    for sid, sk in sp['skills'].items():
        p = GEN[sk['gen']['kind']](sk['gen'])
        for f in p:
            f.update(stage=sid, stage_name=sk['name'], src='Common Core ' + sk['ccss'], pic=None,
                     strand='review' if sk.get('review') else 'core')
        random.Random(f'nf-ccss-{grade}-{sid}').shuffle(p)
        pools[sid] = p; cursor[sid] = {False: 0, True: 0}
    problems, report = [], []
    levels = []
    for i, L in enumerate(sp['levels']):
        k = i + 1; weeks = list(range(WPL * i + 1, WPL * k + 1))
        new = L.get('new', [])
        name = sp['skills'][new[0]]['name'] if new else L['name']
        for sid in new:
            taught = [fw[s] for s in sp['skills'][sid].get('lessons', []) if s in fw]
            if taught:
                t = min(taught)
                if weeks[-1] < t: problems.append(f'Level {k} ({name}) ends in week {weeks[-1]}, before its lessons (week {t})')
                report.append((k, weeks, name, t))
            else:
                report.append((k, weeks, name, None))
        lv = dict(level=k, weeks=weeks, name=name, stages=list(L['mix']), new=new,
                  ccss=sorted({sp['skills'][s]['ccss'] for s in L['mix']}))
        for support, total, tag in ((False, sp['per_level'], f'l{k}'), (True, sp['per_level_support'], f'l{k}s')):
            want = L['mix'] if not support else shares(L['mix'], total)
            seen, lists = set(), []
            for sid, n in want.items():
                pool = pools[sid]
                if support:
                    pe = [f for f in pool if easy(f)]
                    pool = pe if len(pe) >= n else pool
                got, c, tries = [], cursor[sid][support], 0
                while len(got) < n and tries < len(pool):
                    f = pool[c % len(pool)]; c += 1; tries += 1
                    if f['key'] in seen: continue
                    seen.add(f['key']); got.append(dict(f, role='current step' if sid in new else 'spaced review'))
                cursor[sid][support] = c
                if len(got) < n: problems.append(f'Level {k}{" Support" if support else ""}: {sid} has only {len(got)} of {n} facts')
                lists.append(got)
            items = []
            for j, f in enumerate(spread(lists)):
                it = R._fact_item(j + 1, f, f'fluency-{grade.lower()}-{tag}', 'f')
                it['id'] = f'fluency-{grade.lower()}-{tag}-{j + 1}'
                it.pop('steps_detail', None)
                items.append(it)
            lv['items_support' if support else 'items'] = items
        levels.append(lv)
    # lessons map: the level whose weeks hold the lesson (first week on the calendar); the rest keep their level
    pre = grade.lower() + '-'
    lessons = dict(old.get('lessons', {}))
    moved = 0
    for s, w in fw.items():
        if not s.startswith(pre): continue
        lvl = max(1, min(len(levels), math.ceil(w / WPL)))
        if lessons.get(s) != lvl: moved += 1
        lessons[s] = lvl
    # topic skills (on-screen fact shape) and the strip
    tsk = []
    for sid, sk in sp.get('topic_skills', {}).items():
        facts = [dict(f, s=sid) for f in GEN[sk['gen']['kind']](sk['gen'], random.Random(f'nf-ccss-{grade}-{sid}'))]
        facts = [{'s': f['s'], 't': f['t'], 'a': f['a']} for f in facts]
        tsk.append({'id': sid, 'name': sk['name'], 'strand': sk['strand'], 'ccss': sk['ccss'], 'levels': [], 'facts': facts, 'topic': 1})
    topics, covered = [], set()
    for T in sp.get('topics', []):
        a, b = T['weeks']; covered.update(range(a, b + 1))
        ls = [s for s, w in fw.items() if a <= w <= b]   # every calendar lesson of those weeks (G3 borrows some g1-/g2- lessons)
        topics.append(dict(T, lessons=ls))
    miss = [w for w in range(1, NW + 1) if w not in covered]
    if miss: problems.append(f'topic strip has no topic for weeks {miss}')
    info = {sid: {'strand': sk['strand'], 'ccss': sk['ccss'], **({'review': 1} if sk.get('review') else {})} for sid, sk in sp['skills'].items()}
    out = {'format': 'awsaj-fluency/1', 'grade': grade, 'weeks_per_level': WPL,
           'about': 'Fluency level ladder in Common Core order (Tim 20 Dec, option B: core facts first + topic of the week '
                    'strip). Easier / Same / Harder swap the Quick facts row for facts of a lower or higher level. Built by '
                    'lessons/_kit/build_nf_ccss.py from lessons/papers/fluency/ccss/' + grade + '.json.',
           'levels': levels, 'lessons': lessons, 'skill_info': info, 'topic_skills': tsk, 'topics': topics}
    return out, problems, report, moved


def main(argv):
    grades = argv or sorted(f[:-5] for f in os.listdir(SPEC) if f.endswith('.json'))
    bad = 0
    for g in grades:
        out, problems, report, moved = build(g)
        for k, weeks, name, t in report:
            print(f'  Level {k:2} weeks {weeks[0]:2}-{weeks[-1]:2}  {name:42}  ' + (f'lessons first teach it in week {t}' if t else 'review / practice'))
        for p in problems: print('PROBLEM', g, p)
        bad += len(problems)
        path = os.path.join(OUT, g + '.json')
        json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(f'{g}: {len(out["levels"])} levels, {sum(len(L["items"]) for L in out["levels"])} Core facts, '
              f'{len(out["topics"])} topic strip entries, {len(out["lessons"])} lessons ({moved} moved to their calendar level); '
              f'{os.path.getsize(path) // 1024} KB')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
