"""Lesson metadata and calendars for the warm-up engine. Read-only: uses prereq.json, intervention_units.json and the
site pacing (handoff/scripts/pacing.json). All three pacings, not only Standard (the bug in spaced.py)."""
import json
import os
import re
from functools import lru_cache

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
TRACKS = ['standard', 'priority', 'essential']


def norm(s):
    s = (s or '').lower().replace('recognise', 'recognize').replace('subitise', 'subitize').replace('-digit', 'digit')
    return re.sub(r'[^a-z0-9]', '', s)


@lru_cache(None)
def prereq():
    P = json.load(open(os.path.join(KIT, 'strands', 'prereq.json'), encoding='utf-8'))
    return {s['step']: s for s in P['steps']}


@lru_cache(None)
def units():
    return json.load(open(os.path.join(KIT, 'strands', 'intervention_units.json'), encoding='utf-8'))['units']


@lru_cache(None)
def pacing():
    return json.load(open(os.path.join(KIT, 'handoff', 'scripts', 'pacing.json'), encoding='utf-8'))


@lru_cache(None)
def calendars():
    """grade -> track -> list of (week, order, slug or None, title). Titles are matched to step slugs by name."""
    by_title = {}
    for slug, s in prereq().items():
        by_title.setdefault((s['grade'], norm(s['title'])), slug)
    out = {}
    for g, G in pacing()['grades'].items():
        out[g] = {}
        for tr in TRACKS:
            rows, i = [], 0
            for w in G['weeks']:
                wk = int(w['wk'][1:])
                for st in w['t'].get(tr, {}).get('st', []):
                    if not st.get('n'): continue
                    sg = st.get('g', g)          # a step borrowed from another grade carries its grade
                    slug = by_title.get((sg, norm(st['n']))) or by_title.get((g, norm(st['n'])))
                    rows.append((wk, i, slug, st['n'])); i += 1
            out[g][tr] = rows
    return out


@lru_cache(None)
def positions():
    """slug -> {track: (week, order)} at its first appearance in each pacing of its own grade."""
    pos = {}
    for g, T in calendars().items():
        for tr, rows in T.items():
            for wk, i, slug, _ in rows:
                if slug: pos.setdefault(slug, {}).setdefault(tr, (wk, i))
    return pos


def taught_before(slug, min_weeks=0):
    """Steps of the same grade taught before `slug` in EVERY pacing that has `slug` (pacings reorder steps, so
    'before on Essential' alone is not enough). min_weeks: at least this many weeks earlier in every pacing."""
    p = positions().get(slug)
    g = prereq()[slug]['grade'] if slug in prereq() else None
    if not p or not g: return []
    sets = []
    for tr, (wk, i) in p.items():
        rows = calendars()[g][tr]
        sets.append({s for w, j, s, _ in rows if s and j < i and w <= wk - min_weeks})
    out = set.intersection(*sets) if sets else set()
    out.discard(slug)
    # keep the Standard order, nearest first
    std = {s: j for w, j, s, _ in calendars()[g]['standard'] if s}
    return sorted(out, key=lambda s: -std.get(s, -1))


def week_of(slug, track='standard'):
    p = positions().get(slug, {})
    return (p.get(track) or p.get('standard') or (None,))[0]


def grade_of(slug):
    return prereq().get(slug, {}).get('grade') or slug.split('-')[0].upper().replace('PK', 'PK')


def cpv_lessons():
    """The Counting and Place Value pilot: grade-level unit steps plus every rung step, in unit order."""
    seen, out = set(), []
    for k, v in units().items():
        if v['strand_slug'] != 'counting-place-value': continue
        for s in v['steps']:
            if s not in seen: seen.add(s); out.append((s, k, 'unit'))
        for r in v['rungs']:
            for s in r['steps']:
                if s['step'] not in seen: seen.add(s['step']); out.append((s['step'], k, 'rung'))
    return out


def unit_of(slug):
    for k, v in units().items():
        if slug in v['steps']: return k, v
    return None, None


def previous_in_unit(slug):
    k, v = unit_of(slug)
    if not v: return []
    st = v['steps']; i = st.index(slug)
    return list(reversed(st[:i]))


if __name__ == '__main__':
    L = cpv_lessons()
    pos = positions()
    print('CPV lessons', len(L), 'with a pacing week', sum(1 for s, _, _ in L if s in pos))
    print([s for s, _, _ in L if s not in pos][:20])
    print('taught before g2-compare-numbers-to-1000:', taught_before('g2-compare-numbers-to-1000')[:6])
