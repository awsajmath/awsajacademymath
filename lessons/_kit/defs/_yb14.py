"""Helpers for year batch yb14 (G5 ordered pairs / two sequences, K W14, G1 W14). Not a lesson (name starts with _).

intros(L, kind, lines): put a student-facing "Introduce" line first in each problem's teacher note.
curly(L): teacher notes on I Do / We Do written with 'single quotes' get curly double quotes (bold in the player).
"""
import re

_Q = re.compile(r"(?<![A-Za-z0-9])'([^'\n]+?)'(?![A-Za-z0-9])")


def _cq(s):
    return _Q.sub(lambda m: "“" + m.group(1) + "”", s)


def intro_html(text):
    return f'<h4>Introduce</h4><p>{text}</p>'


def add_intro(g, text):
    """insert the Introduce block into a _gd() note, after its tools bar."""
    if 'Introduce' in g: return g
    m = re.match(r'(<div class="gtools"[^>]*></div>)?', g)
    k = m.end() if m else 0
    return g[:k] + intro_html(text) + g[k:]


def intros(L, kind, lines):
    for p, t in zip(L[kind], lines):
        p['guide'] = add_intro(p.get('guide', ''), t)


def curly(L):
    for k in ('ido', 'wedo', 'youdo', 'exit'):
        for p in L[k]:
            if p.get('notes'): p['notes'] = _cq(p['notes'])
