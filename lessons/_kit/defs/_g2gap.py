"""Shared helper for the 27 Nov content-gap fix of G2 lessons (player QA: per-box warm-up wording, a Visual / concrete
support card on every problem, tools on every problem). Not a lesson (the leading underscore keeps it from auto-loading).

close_gaps(L, sup, warm):
  sup  = {"prereq": [S(...), ...], "ido": [...], ...}: one support card per problem (defs._yb34s.S), added to the
         problem's teacher note. A problem (not the exit ticket) that has no Tools row yet gets its card's pre-loaded
         tools as its Tools row too.
  warm = 4 dicts (gd keywords with tools and support), one per warm-up box, or None to keep L['warm4_guides'].
"""
import re
from defs._yb34s import S, add_support, warm_guides, BUN, PV, SHAPE, TILES, MULT, HUND  # noqa: F401
from defs._yb34 import BAR_PW, BAR_CMP, COL, RULER, CONV, GRID, FBAR, NLF, CNT, NL  # noqa: F401

_SUPT = re.compile(r'<details class="gsupport"><summary>[^<]*</summary><div class="gtools" data-tools="([^"]*)"')


def close_gaps(L, sup=None, warm=None):
    if sup:
        add_support(L, sup)
        for k in ("prereq", "ido", "wedo", "youdo"):
            for p in L.get(k) or []:
                g = str(p.get("guide", ""))
                if "data-tools" not in g.split("<details")[0]:
                    m = _SUPT.search(g)
                    if m: p["guide"] = f'<div class="gtools" data-tools="{m.group(1)}"></div>' + g
    if warm:
        warm_guides(L, warm)
    elif L.get("warm4_guides"):
        for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


def NLJ(a, b, step, jumps, labels="all", open_=False, marks=None):
    """a number line with jumps [[from, to, "label"], ...]."""
    t = {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels, "jumps": [list(j) for j in jumps]}
    if open_: t["open"] = True
    if marks: t["marks"] = marks
    return t


def TRK(a, b, hide=None):
    t = {"k": "numbertrack", "from": a, "to": b}
    if hide: t["hide"] = hide
    return t


def PWT(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": parts}


def TF(count, count2=None):
    t = {"k": "tenframe", "count": count}
    if count2 is not None: t.update(count2=count2, frames=2)
    return t


def CLK(time, to=None):
    t = {"k": "clock", "time": time}
    if to: t["to"] = to
    return t


def ARR(rows, cols):
    return {"k": "array", "rows": rows, "cols": cols, "showTotal": True}


def EQG(groups, each):
    return {"k": "equalgroups", "groups": groups, "each": each, "total": groups * each}
