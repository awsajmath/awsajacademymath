"""Shared helpers for the 27 Nov upgrade of the yb34 G2 and G3 lessons (add, subtract lengths, perimeter, make
connections, estimate answers) to the new design: a Visual / concrete support card on every problem and teacher
wording (with pre-loaded tools) for each of the 4 warm-up boxes. Not a lesson (the leading underscore keeps it from
auto-loading)."""
from lessons import _gd
from defs._yb18 import gd
from defs._yb24 import fwords


def S(concrete, visual, say, tools, ideas=None):
    """one support card: a hands-on way, a picture way, teacher words, pre-loaded tools."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sup):
    """sup = {"prereq": [S(...), ...], ...}: one card per problem, added to the problem's teacher note."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + fwords(_gd(support=s))


def warm_guides(L, notes):
    """notes: 4 dicts (gd keywords, with tools and support), one per warm-up box, in the order of L['warm4']."""
    assert len(notes) == len(L["warm4"]) == 4, L["id"]
    L["warm4_guides"] = [fwords(gd(**n)) for n in notes]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---------------------------------------------------------------- pre-loaded tools
def BUN(n):
    return {"k": "bundles", "tens": n // 10, "ones": n % 10}


def PV(n):
    return {"k": "pvchart", "digits": n}


def SHAPE(name, show=("sides",)):
    return {"k": "shapes2d", "shape": name, "show": list(show)}


def TILES(cols, rows):
    return {"k": "areatiles", "cols": cols, "rows": rows}


def MULT(col, row=None):
    t = {"k": "multchart", "col": col}
    if row: t["hit"] = [row, col]
    return t


def HUND(shade=None):
    t = {"k": "hundred"}
    if shade: t["shade"] = shade
    return t
