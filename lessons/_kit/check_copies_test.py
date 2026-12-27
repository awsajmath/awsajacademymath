#!/usr/bin/env python3
"""Does check_copies.py find a swap made on purpose? 400 times each way: a slide shows another problem
of its lesson and its copies stay; or two problems' copies change places and the slides stay.

  python3 lessons/_kit/check_copies_test.py      about 15 seconds; changes no file; ends with 1 when fewer than 97 of 100 are found
"""
import collections, json, os, random, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_copies as C
import copy_rules as CR
import key_slides as KS


def swap(S, slug, rnd):
    """which copies are found wrong when one slide shows another problem of the lesson; None when the two problems are the same."""
    page = C.read(slug, 'index.html')
    GP = C.lesson_data(page)['guideProblems']
    at, _ = C.slides(page, GP)
    W = json.loads(C.read('steps-write', slug + '.json'))
    keys = [k for k in at if k in S[slug] and k in W]
    if len(keys) < 2: return None
    k, o = rnd.sample(keys, 2)
    if KS.words(at[k]['w']) == KS.words(at[o]['w']) and KS.value(at[k]['a']) == KS.value(at[o]['a']): return None
    old = S[slug][k]
    v = {**at[k], **{x: at[o][x] for x in 'wadb'}, 'steps': old[C.STEPS], 'guide': old[C.GUIDE], 'tools': old[C.TOOLS], 'paper': old[C.PAPER]}
    found = {f[1] for f in C.stale(slug, {k: v}, S[slug], {k: old[C.PLAYED]})}
    if CR.reaches(v['a'], v['w'], C.said(W[k]), str(W[k].get('answer') or '')): found.add('steps')
    return found, f"{slug} {k}: {at[k]['w'][:60]} -> {v['w'][:60]}"


def swap_copies(S, slug, rnd):
    """which copies are found when two problems' copies change places and their slides stay."""
    page = C.read(slug, 'index.html')
    at, _ = C.slides(page, C.lesson_data(page)['guideProblems'])
    keys = [k for k in at if k in S[slug] and S[slug][k][C.STEPS]]
    if len(keys) < 2: return None
    k, o = rnd.sample(keys, 2)
    old = lambda q: {'w': S[slug][q][0], 'a': S[slug][q][1]}
    if not C.changed(S[slug][o], old(k)): return None
    new = S[slug][o]
    v = {**old(k), 'steps': new[C.STEPS], 'guide': new[C.GUIDE], 'paper': new[C.PAPER]}
    return {f[1] for f in C.moved({k: v}, S[slug])}, f'{slug} {k} and {o}: ' + v['w'][:60]


def main():
    return max(run(swap, 'slides'), run(swap_copies, 'copies'))


def run(swap, what):
    rnd, S = random.Random(7), C.load()['seen']
    slugs, n, found, missed = sorted(S), 0, collections.Counter(), []
    while n < 400:
        r = swap(S, rnd.choice(slugs), rnd)
        if not r: continue
        n += 1; found['any copy'] += bool(r[0]); found.update(r[0])
        if not r[0]: missed.append(r[1])
    print(f'{n} swaps of {what} made on purpose. Found: ' + ', '.join(f'{k} {c}' for k, c in found.most_common()))
    for m in missed: print('  not found:', m)
    return 0 if found['any copy'] >= .97 * n else 1


if __name__ == '__main__':
    sys.exit(main())
