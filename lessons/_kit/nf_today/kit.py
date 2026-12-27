"""Shared parts of the "today's skill first" builder: number helpers for the grade files, and the engine that makes 12 sets.
A grade file (G1.py ...) has SPEC = {lesson: (name, card, make, exits)} and SKIP = {lesson: why it has no quick problems}.
  make() -> 4 problems in teaching order, each [text, answer] or [text, answer, {extra}]   (extra: 'g' a picture, see README.md)
"""
import html
import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
N_SETS = 12
R = random.Random()


def add(a, b): return [f'{a} + {b}', str(a + b)]
def sub(a, b): return [f'{a} − {b}', str(a - b)]
def one(*L): return R.choice(L)
def rng(a, b): return R.randint(a, b)


def bond(a, w, side=0):
    return [[f'{a} + □ = {w}', f'□ + {a} = {w}', f'{w} = {a} + □'][side], str(w - a)]


def exit_facts(slug):
    """the sums an exit ticket shows ("1 3" is 13 in boxes): {'13 − 5'}"""
    t = open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<section data-sec="Exit.*?</section>', t, re.S)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', '', m[0], flags=re.S))).split('Answer:')[0]
    b = re.sub(r'(?<=\d)\s+(?=\d)', '', re.sub(r'\s+', ' ', b))
    return set(re.findall(r'\d+ [+−] \d+(?: [+−] \d+)*', b))


def turn(t):
    m = re.fullmatch(r'(\d+) \+ (\d+)', t)
    return f'{m[2]} + {m[1]}' if m else t


def filled(f):
    return f[0].replace('□', f[1]) if '□' in f[0] else f[0]


def build(spec):
    out = {}
    for slug, (name, card, make, exits) in spec.items():
        R.seed(slug)
        no = set(exits) | {turn(x) for x in exits}
        shown = exit_facts(slug)
        sets, seen = [], set()
        for _ in range(5000):
            s = make()
            k = tuple(f[0] + (json.dumps(f[2], sort_keys=True) if len(f) > 2 else '') for f in s)
            eqs = {e for f in s for e in re.findall(r'\d+ [+−] \d+(?: [+−] \d+)*', filled(f))}
            if k in seen or len(set(k)) < 4 or no & {f[0] for f in s if len(f) < 3} or (eqs | {turn(e) for e in eqs}) & shown:
                continue
            seen.add(k)
            sets.append(s)
            if len(sets) == N_SETS:
                break
        assert len(sets) == N_SETS, (slug, len(sets))
        out[slug] = {'name': name, 'card': card, 'sets': sets}
    return out
