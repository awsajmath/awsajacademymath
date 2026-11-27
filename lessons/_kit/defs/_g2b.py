"""Shared helpers for the 27 Nov G2 content-gap wave (half B, qa/gaps_G2_01): a Visual / concrete support card on
every problem, tools on problems that had none, and teacher wording (with pre-loaded tools) for each of the 4 warm-up
boxes. Builds on defs/_yb34s.py. Not a lesson (the leading underscore keeps it from auto-loading)."""
import html as _h
import json as _j
from lessons import _gd
from defs._yb18 import gd
from defs._yb24 import fwords


def S(concrete, visual, say, tools, ideas=None):
    """one support card: a hands-on way, a picture way, teacher words, pre-loaded tools."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _top_tools(g):
    return 'class="gtools"' in str(g).split('gsupport')[0]


def sup(L, cards):
    """cards = {"prereq": [S(...), ...], ...}: one card per problem, added to the problem's teacher note. A problem
    whose note has no tools row gets the card's tools (the problem's own values) as its tools row too."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            if "gsupport" in g:
                continue
            top = ""
            if not _top_tools(g) and s.get("tools"):
                top = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(s["tools"]))}"></div>'
            p["guide"] = top + g + fwords(_gd(support=s))


def W(intro, steps, point, ell, tier2, watch, tools, card):
    return dict(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=card)


def warm(L, notes):
    """notes: 4 W(...) dicts, one per warm-up box, in the order of L['warm4']."""
    assert len(notes) == len(L["warm4"]) == 4, L["id"]
    L["warm4_guides"] = [fwords(gd(**n)) for n in notes]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---------------------------------------------------------------- pre-loaded tools (TOOLS_SPEC.md)
def RUL(end, start=0, unit="cm", length=15, obj="ribbon", mm=False):
    t = {"k": "ruler", "unit": unit, "length": length, "start": start, "end": end, "object": obj}
    if mm: t["mm"] = True
    return t


def NL(a, b, step=1, marks=None, labels="all", jumps=None):
    t = {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels}
    if marks: t["marks"] = marks
    if jumps: t["jumps"] = jumps
    return t


def CV(pair, rows):
    return {"k": "convert", "pair": pair, "rows": rows}


def PW(whole, parts, unit=None, answer=None):
    t = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
    if unit: t["unit"] = unit
    if answer is not None: t["answer"] = answer
    return t


def CMP(a, av, b, bv, unit=None, answer=None, diff="?"):
    t = {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": av}, {"label": b, "value": bv}], "diff": diff}
    if unit: t["unit"] = unit
    if answer is not None: t["answer"] = answer
    return t


def SHARE(total, groups, each, unit=None):
    t = {"k": "barmodel", "mode": "share", "total": total, "groups": groups, "each": each}
    if unit: t["unit"] = unit
    return t


def EQB(groups, each, total="?", unit=None):
    t = {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total}
    if unit: t["unit"] = unit
    if total == "?": t["answer"] = groups * each
    return t


def EQ(groups, each, total="?", item=None):
    t = {"k": "equalgroups", "groups": groups, "each": each, "total": total}
    if total == "?": t["answer"] = groups * each
    if item: t["item"] = item
    return t


def COL(op, a, b):
    return {"k": "column", "op": op, "a": a, "b": b}


def PV(n, show=None, cols=None):
    t = {"k": "pvchart", "digits": n}
    if show: t["show"] = show
    if cols: t["cols"] = cols
    return t


def BUN(n):
    return {"k": "bundles", "tens": n // 10, "ones": n % 10}


def HUND(shade=None, **kw):
    t = {"k": "hundred"}
    if shade: t["shade"] = shade
    t.update(kw)
    return t


def TF(count, count2=None):
    t = {"k": "tenframe", "count": count}
    if count2 is not None: t.update(count2=count2, frames=2)
    return t


def CNT(n, rows=None, color=None):
    t = {"k": "counters", "n": n}
    if rows: t["rows"] = rows
    if color: t["color"] = color
    return t


def ARR(rows, cols, split=None):
    t = {"k": "array", "rows": rows, "cols": cols, "showTotal": True}
    if split: t["split"] = split
    return t


def FB(den, shaded, bars=None):
    t = {"k": "fractionbar", "den": den, "shaded": shaded}
    if bars: t["bars"] = bars
    return t


def CLK(time, to=None, digital=None, hands=None):
    t = {"k": "clock", "time": time}
    if to: t["to"] = to
    if digital is not None: t["digital"] = digital
    if hands is not None: t["hands"] = hands
    return t


def DIAL(value, mx=1000, step=100, minor=2, unit="g"):
    return {"k": "scale", "mode": "dial", "value": value, "max": mx, "step": step, "minor": minor, "unit": unit}


def JUG(value, mx=1000, step=100, minor=2, unit="ml"):
    return {"k": "jug", "value": value, "max": mx, "step": step, "minor": minor, "unit": unit}


def MONEY(coins=None, bills=None, total=None):
    t = {"k": "coins"}
    if coins is not None: t["coins"] = coins
    if bills is not None: t["bills"] = bills
    if total: t["total"] = True
    return t


def MCH(col, row=None):
    t = {"k": "multchart", "col": col}
    if row: t["hit"] = [row, col]
    return t


def TRACK(a, b, hide=None):
    t = {"k": "numbertrack", "from": a, "to": b}
    if hide: t["hide"] = hide
    return t


def SH2(shapes, show=("sides",)):
    return {"k": "shapes2d", "shapes": list(shapes), "show": list(show)}


def ANG(deg):
    return {"k": "angle", "deg": deg}


def GRID(cols, rows):
    return {"k": "grid", "cols": cols, "rows": rows}


def PWM(whole, parts, answer=None):
    t = {"k": "partwhole", "whole": whole, "parts": parts}
    if answer is not None: t["answer"] = answer
    return t


def LPLOT(a, b, data, title=None):
    t = {"k": "lineplot", "from": a, "to": b, "den": 1, "data": data}
    if title: t["title"] = title
    return t


def TABLE(cols, rows, data, corner=None, **kw):
    t = {"k": "datatable", "cols": cols, "rows": rows, "data": data}
    if corner: t["corner"] = corner
    t.update(kw)
    return t


def TALLY(cats, counts):
    return {"k": "tally", "cats": cats, "counts": counts}


def CUBES(towers):
    return {"k": "cubes", "towers": towers}


def UNITM(items, unit="cubes", mode="length"):
    return {"k": "unitmeasure", "mode": mode, "items": items, "unit": unit, "units": True}


def BAL(left, right):
    return {"k": "scale", "mode": "balance", "left": left, "right": right}
