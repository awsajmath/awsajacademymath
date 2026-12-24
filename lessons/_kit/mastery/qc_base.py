"""Mastery Practice, small shared parts of the qc_ generators (no lessons here): a problem with its picture, a lesson of 3 types,
and Best tools that work a problem row by row (datatable), on a line (scale) or by sorting (sorter)."""
import random
from draw import *
from content import P
from column import WHO, index
from pics import art

def tb(head, rows, say, eq, hl=None, ring=None):
    """a table that fills in, one line of `say` for each step; "24@1" = this cell comes at step 1"""
    cl = lambda t: str(t).split('@')[0]; w = dict(do='table', head=head, rows=[[str(c) for c in r] for r in rows], hl=hl or [min(i, len(rows) - 1) for i in range(len(say))], say=say, eq=eq)
    if ring: w['ring'] = ring
    return dict(k='datatable', cols=head[1:], rows=[cl(r[0]) for r in rows], data=[[cl(c) for c in r[1:]] for r in rows], corner=head[0], work=w)
def sc(a, b, step, minor, marks, say, eq, **o):
    """a number line that works itself out; marks = [number, label, step it comes at, y | o | a, 1 = the answer]"""
    return dict(k='datatable', cols=[str(a), str(b)], rows=['line'], data=[[str(a), str(b)]], work=dict(do='scale', **{'from': a}, to=b, step=step, minor=minor, marks=marks, say=say, eq=eq, **o))
def so(items, boxes, ask, fin, why, echo, eq, names=None):
    """sort the things into boxes: items = [thing, box, 'why it goes there']"""
    w = dict(do='boxes', items=items, boxes=boxes, ask=ask, fin=fin, why=why, echo=echo, eq=eq)
    if names: w['names'] = names
    return dict(k='sorter', items=[i[0].replace('word ', '') for i in items], groups=boxes, answers=[i[1] for i in items], work=w)

class Base:
    def __init__(s, slug): s.r = random.Random(slug); s.who = WHO[1:]; s.r.shuffle(s.who); s.bag = {}; s.slug = slug
    def w(s): s.who = s.who or s.r.sample(WHO[1:], len(WHO) - 1); return s.who.pop()
    def nx(s, tag, items, ok=lambda x: True):
        """the next item of this kind: each comes once before one comes again"""
        b = s.bag.setdefault(tag, [])
        if not any(ok(x) for x in b): b += s.r.sample(list(items), len(items))
        x = next(x for x in b if ok(x)); b.remove(x); return x
    def pr(s, q, how, ans, a, key, short, tools, say, cv, done=0, big=True, before=None, st=''):          # st = the question's picture with step 1 done on it
        p = P(q, how, ans, tools, say, cv, q=True, done=done); p['fig'] = [before or a or key, key]; p['st'] = st; return art(p, a, key, short, big)

def lesson(slug, s, T, info, x=(1, 2)):
    """T = [(name, chart, f)]: f(i, done, draw) makes problem i; 0 and 1 to finish, 2 and 3 plain, 4 and 5 to draw. x = the 2 types of the exit ticket"""
    seen, B = set(), []
    def new(f, *a):
        for _ in range(80):          # no problem comes 2 times in a lesson
            p = f(*a); q = p['prompt'], p.get('art')
            if q not in seen: seen.add(q); return p
        raise SystemExit(slug + ': the same problem again: ' + p['prompt'])
    for name, ch, f in T: B.append(dict(name=name, chart=ch, finish=[new(f, 0, 1, False), new(f, 1, 0, False)], own=[new(f, 2, 0, False), new(f, 3, 0, False), new(f, 4, 0, True), new(f, 5, 0, True)]))
    for t in B:          # step 1 is ticked in the first problem: its picture has that step done
        for p in t['finish']:
            if p['done'] and p.get('st'): p['art'] = p['st']
    ex = [new(T[x[0]][2], 6, 0, False), new(T[x[1]][2], 7, 0, True)]; g = slug[1] if slug[0] == 'g' else 'K'
    return dict(grade=g, cls='g' + g.lower(), std=info['ccss'].replace(', ', ' · '), title=info['title'], types=B, exit=ex)
def lessons(): return {}          # parts only
