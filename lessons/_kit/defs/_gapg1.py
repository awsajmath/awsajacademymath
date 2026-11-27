"""Shared helpers for the 27 Nov content-gap pass (gaps_G1.txt: 36 G1 lessons and 5 G4 lessons): a Visual / concrete
support card on every problem, tools on every problem (pre-loaded with the problem's own numbers) and teacher wording
with tools for each of the 4 warm-up boxes (L['warm4_guides']). Not a lesson (the leading underscore keeps it from
auto-loading)."""
import re
import json
import html
from lessons import _gd
from defs._yb24 import fwords

SECS = ("prereq", "ido", "wedo", "youdo", "exit")


def S(concrete, visual, say, tools, ideas=None):
    """one support card: a hands-on way, a picture way, short teacher words, tools pre-loaded with the problem's values."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _top_tools(g):
    top = re.sub(r'<details class="gsupport">.*?</details>', '', str(g or ''), flags=re.S)
    return 'class="gtools"' in top


def add_support(L, sup, tools=None):
    """sup = {"prereq": [S(...), ...], ...}: one card per problem, added to the problem's teacher note. A problem with no
    tools row gets one: tools[sec][i] if given, else the card's own (pre-loaded) tools."""
    tools = tools or {}
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for i, (p, s) in enumerate(zip(L[sec], lst)):
            if s is None: continue
            g = str(p.get("guide", ""))
            if not _top_tools(g):
                t = (tools.get(sec) or {}).get(i) or s.get("tools")
                if t: g = _gd(tools=t) + g
            if "gsupport" not in g: g = g + fwords(_gd(support=s))
            p["guide"] = g


def set_tools(L, sec, i, tools):
    """give one problem a tools row (only when it has none)."""
    p = L[sec][i]; g = str(p.get("guide", ""))
    if not _top_tools(g): p["guide"] = _gd(tools=tools) + g


def W(intro, steps, point, ell, tier2, watch, tools, support):
    return dict(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def warm_guides(L, notes):
    """notes: 4 W(...) dicts, one per warm-up box, in the order of L['warm4']."""
    assert len(notes) == len(L["warm4"]) == 4, L["id"]
    L["warm4_guides"] = [fwords(_gd(**n)) for n in notes]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---------------------------------------------------------------- pre-loaded tools
def TF(a, b=None):
    t = {"k": "tenframe", "count": a, "frames": 2}
    if b is not None: t["count2"] = b
    return t


def NL(lo, hi, *jumps, step=None, marks=None, labels=None):
    t = {"k": "numberline", "from": lo, "to": hi}
    if step: t["step"] = step
    if labels: t["labels"] = labels
    if marks: t["marks"] = list(marks)
    if jumps: t["jumps"] = [list(j) for j in jumps]
    return t


def BUN(n):
    return {"k": "bundles", "tens": n // 10, "ones": n % 10}


def PV(n):
    return {"k": "pvchart", "digits": n, "cols": ["T", "O"] if n < 100 else ["H", "T", "O"]}


def CNT(n, rows=None):
    t = {"k": "counters", "n": n}
    if rows: t["rows"] = rows
    return t


def HUND(shade=None, **k):
    t = {"k": "hundred"}
    if shade: t["shade"] = list(shade)
    t.update(k)
    return t


def COL(op, a, b):
    return {"k": "column", "op": op, "a": a, "b": b}


def BARPW(whole, parts, unit=None):
    t = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": list(parts)}
    if unit: t["unit"] = unit
    return t


def BARCMP(a, av, b, bv, unit=None, diff="?"):
    t = {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": av}, {"label": b, "value": bv}], "diff": diff}
    if unit: t["unit"] = unit
    return t


def EQG(groups, each, item=None, total=None):
    t = {"k": "equalgroups", "groups": groups, "each": each}
    if item: t["item"] = item
    if total is not None: t["total"] = total
    return t


def ARR(rows, cols, total=True):
    return {"k": "array", "rows": rows, "cols": cols, "showTotal": total}


def PW(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": list(parts)}


def FB(den, shaded, bars=None):
    t = {"k": "fractionbar", "den": den, "shaded": shaded}
    if bars: t["bars"] = bars
    return t


def CMP(a, b):
    return {"k": "compare", "a": a, "b": b}


def CLOCK(time, **k):
    t = {"k": "clock", "time": time}
    t.update(k)
    return t


def COINS(coins=None, bills=None, **k):
    t = {"k": "coins"}
    if coins: t["coins"] = list(coins)
    if bills: t["bills"] = list(bills)
    t.update(k)
    return t


def SH3(shapes, show=()):
    t = {"k": "shapes3d", "shapes": list(shapes) if isinstance(shapes, (list, tuple)) else [shapes]}
    if show: t["show"] = list(show)
    return t


def SH2(shapes, show=()):
    t = {"k": "shapes2d", "shapes": list(shapes) if isinstance(shapes, (list, tuple)) else [shapes]}
    if show: t["show"] = list(show)
    return t


def MULT(col, row=None):
    t = {"k": "multchart", "col": col}
    if row: t["hit"] = [row, col]
    return t


def OBJ(*items):
    """items: (kind, n, color) tuples."""
    return {"k": "objects", "items": [dict(kind=k, n=n, color=c) for k, n, c in items]}


def RULER(start, end, length=None, unit="cm", obj=None):
    t = {"k": "ruler", "unit": unit, "start": start, "end": end}
    if length: t["length"] = length
    if obj: t["object"] = obj
    return t


def SCALE(value, mx=10, unit="kg", step=1, minor=2):
    return {"k": "scale", "mode": "dial", "value": value, "max": mx, "step": step, "minor": minor, "unit": unit}


def BAL(left, right):
    return {"k": "scale", "mode": "balance", "left": list(left), "right": list(right)}


def UM(items, mode="length", unit="cubes"):
    """items: (name, len, color) tuples."""
    return {"k": "unitmeasure", "mode": mode, "unit": unit, "items": [dict(name=n, len=l, color=c) for n, l, c in items]}


def CONV(pair, rows):
    return {"k": "convert", "pair": pair, "rows": list(rows)}


# ---------------------------------------------------------------- ready-made cards for common problem types
def ADD2(a, b, say=None, extra=None):
    """add two 2-digit numbers with base 10 (with or without an exchange)."""
    o = a % 10 + b % 10; t = a // 10 + b // 10; ex = o >= 10
    c = [f"Build {a} and {b} with rods and cubes.", f"Push the ones together: {o} ones." + (" Swap 10 cubes for 1 rod." if ex else ""),
         f"Push the tens together and count: {a + b}."]
    v = [f"Draw {a} and {b} as sticks and dots.", ("Ring 10 dots: 1 new stick." if ex else f"Count the sticks: {t} tens. Count the dots: {o} ones."),
         f"Write {a + b}."]
    s = say or (f"“{o} ones is 1 ten and {o - 10} ones.”" if ex else "“Ones with ones. Tens with tens.”")
    return S(c, v, s, [BUN(a), BUN(b), COL("+", a, b)] + (extra or []))


def SUB2(a, b, say=None, extra=None):
    """subtract a 2-digit number with base 10 (with or without an exchange)."""
    ex = a % 10 < b % 10; o, t = b % 10, b // 10
    rods = f"{t} rod{'s' if t != 1 else ''}"; sticks = f"{t} stick{'s' if t != 1 else ''}"
    if ex:
        c = [f"Build {a} with rods and cubes.", "Not enough ones: swap 1 rod for 10 cubes.",
             f"Take away {o} cubes" + (f" and {rods}." if t else "."), f"Count what is left: {a - b}."]
        v = [f"Draw {a} as sticks and dots.", "Break 1 stick into 10 dots.", f"Cross out {o} dots" + (f" and {sticks}." if t else "."), f"Count what is left: {a - b}."]
    else:
        c = [f"Build {a} with rods and cubes.", f"Take away {o} cubes" + (f", then {rods}." if t else "."), f"Count what is left: {a - b}."]
        v = [f"Draw {a} as sticks and dots.", f"Cross out {o} dots" + (f" and {sticks}." if t else "."), f"Count what is left: {a - b}."]
    s = say or ("“Not enough ones. Exchange 1 ten for 10 ones.”" if ex else "“Ones first, then tens.”")
    return S(c, v, s, [BUN(a), COL("-", a, b)] + (extra or []))
