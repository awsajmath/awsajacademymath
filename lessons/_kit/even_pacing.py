#!/usr/bin/env python3
"""Lessons per week: about 4 on Standard, 3 on Priority, 2 on Essential (Tim, 16 Dec 2026). K-5; PK untouched.

    python3 lessons/_kit/even_pacing.py          # patches index.html (PACING) and handoff/scripts/pacing.json
    python3 lessons/_kit/even_pacing.py --dry    # prints the counts before and after, writes nothing

Why: the 13 Dec pacing lock (lock_pacing.py, Q24) put key lessons on Priority and Essential inside Standard's weeks, and
Base Ten first (base_ten_first.py) kept each week's number of steps, so many weeks had as many Essential lessons as
Standard (often 5) while others had none.

How (Tim chose "spread evenly and trim to the aim"):
  - Standard does not change, so the domain blocks, the unit weeks and the exam weeks stay where they are.
  - Each teaching week belongs to the domain block that has most of its Standard lessons.
  - Per block, Priority keeps at most 3 lessons a week and Essential at most 2 (fewer in a short week: a week's days
    less its exams, MAP and support days). Lessons over that come off the pacing; they stay on Standard.
    Taken off first: review copies, then a lesson whose codes another kept lesson of that pacing still teaches, not a
    power-standard lesson (p = 0) before a power one (p = 1), later lessons before earlier ones. A lesson that is the
    only one for one of its codes is never taken off, so every standard the pacing taught is still taught.
  - Priority never drops a lesson Essential keeps (Essential stays inside Priority).
  - The kept lessons are poured back in the same order, spread evenly over the block's weeks.
Safe to run again (a second run changes nothing).
"""
import base64, gzip, json, sys
from collections import Counter

import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                   # noqa: E402
import base_ten_first as B                                # noqa: E402

AIM = {'standard': 4, 'priority': 3, 'essential': 2}
# Lessons that must stay on Priority and Essential (put back from Standard if missing, never trimmed).
# Tim 16 Dec 11:20 ("Put decimals back"): the 4.NF.C.6 decimals lessons the G4 Fractions domain exam tests.
PIN = {'G4': ['Decimals up to 2 decimal places', 'Equivalent fractions and decimals (tenths)',
              'Equivalent fractions and decimals (hundredths)', 'Equivalent fractions and decimals']}


def is_lesson(s):
    return not L.is_fixed(s) and s.get('f') is None and s.get('s') != 'SUP'


def lessons(w, tr):
    return [s for s in (L.T(w, tr) or {}).get('st', []) if is_lesson(s)]


def blocks(G):
    """[(dom, [week index, ...])]: each week with Standard lessons inside the domain block weeks goes to the block with
    most of its Standard lessons (ties: the block that starts first)."""
    U = sorted(((int(u['a'][1:]), int(u['z'][1:]), u['dom']) for u in G['units'].values()
                if u.get('kind') == 'domain' and u.get('a')), key=lambda u: u[0])
    own = {}
    for wi, w in enumerate(G['weeks']):
        n = int(w['wk'][1:]); std = lessons(w, 'standard')
        if not std: continue
        cand = [(a, d) for a, z, d in U if a <= n <= z]
        if not cand: continue
        c = Counter(B.dom(G['_g'], s) for s in std)
        own[wi] = max(cand, key=lambda ad: (c.get(ad[1], 0), -ad[0]))[1]
    return [(d, [wi for wi in sorted(own) if own[wi] == d]) for _, _, d in U]


def cap(P, w, tr):
    t = L.T(w, tr) or {}
    fixed = sum(1 for s in t.get('st', []) if not is_lesson(s))
    room = L.days(P, w['wk']) - fixed - int(t.get('sup') or 0)
    return max(0, min(AIM[tr], room))


def trim(items, n, keep_keys):
    keep = list(items)

    def sole(x):
        others = {c for y in keep if y is not x for c in (y.get('c') or [])}
        return bool(set(x.get('c') or []) - others)

    while len(keep) > n:
        free = [x for x in keep if L.key(x) not in keep_keys]
        cand = ([x for x in free if x.get('rv')] or
                [x for x in free if not sole(x) and not x.get('p')] or
                [x for x in free if not sole(x)])
        if not cand: break
        keep.remove(cand[-1])
    return keep


def put_back(G, g, tr, W, items):
    """Pinned Standard lessons of this block missing from the pacing, inserted in Standard order."""
    std = [s for w in G['weeks'] for s in lessons(w, 'standard')]
    order = {L.key(s): i for i, s in reversed(list(enumerate(std)))}
    have = {L.key(s) for w in G['weeks'] for s in lessons(w, tr)}
    block = {L.key(s) for wi in W for s in lessons(G['weeks'][wi], 'standard')}
    for name in PIN.get(g, []):
        src = next((s for s in std if s.get('n') == name and not s.get('rv')), None)
        if not src or L.key(src) in have or L.key(src) not in block: continue
        i = order[L.key(src)]
        at = sum(1 for x in items if order.get(L.key(x), -1) <= i)
        items.insert(at, json.loads(json.dumps(src)))
    return items


def even(P, g, log):
    G = P['grades'][g]; G['_g'] = g
    ess_keys = set()
    pins = {L.key(s) for w in G['weeks'] for s in lessons(w, 'standard') if s.get('n') in PIN.get(g, [])}
    for tr in ('essential', 'priority'):
        for d, W in blocks(G):
            if not W: continue
            items = put_back(G, g, tr, W, [s for wi in W for s in lessons(G['weeks'][wi], tr)])
            caps = [cap(P, G['weeks'][wi], tr) for wi in W]
            keep = trim(items, sum(caps), (ess_keys if tr == 'priority' else set()) | pins)
            gone = [s for s in items if not any(s is k for k in keep)]
            if len(keep) > sum(caps):
                log.append(f'{g} {tr} {d}: {len(keep)} lessons for {sum(caps)} places (each is the only one for a code)')
            # spread evenly: week j gets its share, never over its cap unless the block has no room left
            sizes = [0] * len(W); left = len(keep)
            while left:
                open_ = [j for j in range(len(W)) if sizes[j] < caps[j]] or list(range(len(W)))
                j = min(open_, key=lambda j: (sizes[j] / max(caps[j], 1), j)); sizes[j] += 1; left -= 1
            pos = 0
            for j, wi in enumerate(W):
                t = L.T(G['weeks'][wi], tr)
                rest = [s for s in t.get('st', []) if not is_lesson(s)]
                t['st'] = keep[pos:pos + sizes[j]] + rest; pos += sizes[j]
            for s in gone: log.append(f'{g} {tr} off: {s.get("n")}' + (' (review copy)' if s.get('rv') else ''))
        if tr == 'essential':
            ess_keys = {L.key(s) for w in G['weeks'] for s in lessons(w, 'essential')}
    del G['_g']


def counts(P, g):
    G = P['grades'][g]
    W = [w for w in G['weeks'] if lessons(w, 'standard')]
    out = {}
    for tr in L.TRACKS:
        c = [len(lessons(w, tr)) for w in W]
        out[tr] = (round(sum(c) / len(W), 1), sum(c), sum(x > AIM[tr] for x in c))
    return out


def patch(P, log):
    for g in L.GRADES: even(P, g, log)


def main():
    dry = '--dry' in sys.argv
    text = open(L.SITE, encoding='utf-8').read()
    m, D = L.load_site(text)
    before = {g: counts(D['PACING'], g) for g in L.GRADES}
    log = []; patch(D['PACING'], log)
    print('grade  pacing     per week   lessons   weeks over the aim')
    for g in L.GRADES:
        a = counts(D['PACING'], g)
        for tr in L.TRACKS:
            b = before[g][tr]; x = a[tr]
            print(f'{g:5}  {tr:9}  {b[0]} -> {x[0]}   {b[1]} -> {x[1]}   {b[2]} -> {x[2]}')
    print('\n'.join(l for l in log if 'places (each' in l))
    print(sum('off:' in l for l in log), 'lessons taken off Priority/Essential')
    Pj = json.load(open(L.PJ, encoding='utf-8')); log2 = []; patch(Pj, log2)
    if dry: print('dry run: nothing written'); return
    if log:   # each run that changes something adds its list (the first run, 16 Dec: 202 lessons)
        open(os.path.join(HERE, 'even_pacing_log.txt'), 'a', encoding='utf-8').write(
            '# run ' + ', '.join(f'{g}: {", ".join(n)}' for g, n in PIN.items()) + ' pinned\n' + '\n'.join(log) + '\n')
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)
    print('patched index.html, pacing.json; list of lessons taken off: lessons/_kit/even_pacing_log.txt')


if __name__ == '__main__':
    main()
