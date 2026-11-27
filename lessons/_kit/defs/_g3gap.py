"""Shared helpers for the 27 Nov G3 content-gap fix (lessons in handoff/team/qa/gaps_G3.txt): teacher wording with
pre-loaded tools for each of the 4 warm-up boxes (L['warm4_guides']), a Visual / concrete support card on every
problem, and tools on every problem that had none. Not a lesson (the leading underscore keeps it from auto-loading).

    done(L, warm=[W(...), W(...), W(...), W(...)], sup={"prereq": [S(...), ...], "ido": [...], ...}, tools={...})

- W(): one warm-up box note (intro, steps, point, ELL, Tier 2, watch for, tools, support card).
- S(): one support card (concrete, visual, say, tools, ideas).
- A problem with no tools gets tools[sec][i] if given, else its support card's tools.
- Teacher wording goes through fwords(): never a slash fraction on screen.
Generators below (wmul, wadd, wsub, wdiv, addcol, subcol, ...) build notes and cards from a problem's own numbers."""
from lessons import _gd
from defs._yb18 import gd
from defs._yb24 import fwords


# ---------------------------------------------------------------- notes
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def W(intro, steps, point, ell, tier2, watch, tools, support):
    return dict(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def done(L, warm=None, sup=None, tools=None):
    SECS = ("prereq", "ido", "wedo", "youdo", "exit")
    if warm is not None:
        assert len(warm) == len(L["warm4"]) == 4, L["id"]
        L["warm4_guides"] = [fwords(gd(**n)) for n in warm]
        for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g
    tools = tools or {}
    for sec, lst in (sup or {}).items():
        assert sec in SECS, sec
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for i, (p, s) in enumerate(zip(L[sec], lst)):
            g = str(p.get("guide", ""))
            if not g.startswith('<div class="gtools"'):          # no tools on this problem yet
                t = (tools.get(sec) or [None] * len(lst))[i] or s.get("tools")
                if t: g = _gd(tools=t) + g
            if "gsupport" not in g:
                g = g + fwords(_gd(support=s))
            p["guide"] = g
    from defs._yb20 import no_slash
    no_slash(L)                                                  # slides: no slash fraction in any note or warm-up string
    for sec in SECS:                                             # gate: every problem has a card and tools
        for p in L[sec]:
            g = str(p.get("guide", ""))
            assert "gsupport" in g and g.startswith('<div class="gtools"'), (L["id"], sec, g[:80])


# ---------------------------------------------------------------- tools
def COL(op, a, b, steps=True):
    t = {"k": "column", "op": {"-": "−", "x": "×", "/": "÷"}.get(op, op), "a": a, "b": b}
    if steps: t["mode"] = "steps"
    return t


def PV(n, cols=None):
    t = {"k": "pvchart", "digits": n}
    if cols: t["cols"] = cols
    return t


def PVD(n):
    return {"k": "pvchart", "cols": ["O", "t", "h"], "digits": str(n)}


def MULT(col, row=None):
    t = {"k": "multchart", "col": col}
    if row: t["hit"] = [row, col]
    return t


def ARR(rows, cols, **k):
    t = {"k": "array", "rows": rows, "cols": cols}
    t.update(k)
    return t


def EG(groups, each, total=None, remainder=None):
    t = {"k": "equalgroups", "groups": groups, "each": each}
    if total is not None: t["total"] = total
    if remainder: t["remainder"] = remainder
    return t


def NL(a, b, step=None, **k):
    t = {"k": "numberline", "from": a, "to": b}
    if step is not None: t["step"] = step
    t.update(k)
    return t


def FB(den, shaded, **k):
    t = {"k": "fractionbar", "den": den, "shaded": shaded}
    t.update(k)
    return t


def DG(shaded, shaded2=None, grid=None):
    t = {"k": "decimalgrid", "shaded": shaded}
    if shaded2 is not None: t["shaded2"] = shaded2
    if grid: t["grid"] = grid
    return t


def CLK(time, to=None):
    t = {"k": "clock", "time": time}
    if to: t["to"] = to
    return t


def MON(bills=(), coins=()):
    return {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3}


def BAR(parts, whole=None, **k):
    t = {"k": "barmodel", "mode": "partwhole", "parts": list(parts), "whole": whole if whole is not None else "?"}
    t.update(k)
    return t


def PW(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": list(parts)}


def SH(*names, show=("sides",)):
    return {"k": "shapes2d", "shapes": list(names), "show": list(show)}


def ANG(deg, **k):
    t = {"k": "angle", "deg": deg}
    t.update(k)
    return t


def GRID(cols, rows, **k):
    t = {"k": "grid", "cols": cols, "rows": rows}
    t.update(k)
    return t


def CMP(a, b):
    return {"k": "compare", "a": a, "b": b, "towers": False}


def MIX(whole, num, den, show="mixed"):
    return {"k": "mixedfrac", "whole": whole, "num": num, "den": den, "show": show}


def FL(dens, to=1, marks=()):
    return {"k": "fractionlines", "dens": list(dens), "to": to, "marks": list(marks)}


# ---------------------------------------------------------------- number words
def c(n):
    """1234 -> 1,234 (no comma below 10,000 is not used: the lessons write 4-digit numbers with a comma)."""
    return f"{n:,}"


PLACES = ["ones", "tens", "hundreds", "thousands", "ten thousands"]
ONE = ["one", "ten", "hundred", "thousand", "ten thousand"]


def pl(n, i):
    return ONE[i] if n == 1 else PLACES[i]


def digits(n, k):
    s = str(n)[::-1]
    return [int(s[i]) if i < len(s) else 0 for i in range(k)]


# ---------------------------------------------------------------- warm-up generators (one grade lower)
def wmul(a, b):
    p = a * b
    return W(f"In this box we multiply {a} × {b}.", [f"{a} × {b} is {a} groups of {b}.", f"Count in {b}s {a} times, or use a fact you know.", f"{a} × {b} = {p}."],
             f"{a} × {b} means {a} equal groups of {b}.", f"Frame: “{a} groups of {b} is {p}.”", f"Read the multiplication chart down the {b} column to row {a}.",
             f"Adding instead ({a} + {b} = {a + b}). Response: “Times means groups. Count the groups of {b}.”", [MULT(b, a)],
             S([f"Make {a} rows of {b} counters.", f"Count in {b}s: {', '.join(str(b * i) for i in range(1, a + 1))}."],
               [f"Draw a {a} by {b} array of dots.", "Count row by row."], f"“{a} rows of {b} is {p}.”", [ARR(a, b, showTotal=True)]))


def wdiv(t, d):
    q = t // d
    return W(f"In this box we divide {t} by {d}.", [f"How many groups of {d} make {t}?", f"Count in {d}s to {t}.", f"{t} ÷ {d} = {q}."],
             f"Division and multiplication go together: {q} × {d} = {t}.", f"Frame: “{t} shared into {d} equal groups is {q} each.”",
             f"Find {t} in the {d} column of the multiplication chart. Read the row.", f"Writing a number far off. Response: “Check: {q} × {d}. Is it {t}?”",
             [MULT(d, q)], S([f"Share {t} counters into {d} cups, one at a time.", f"Count one cup: {q}."], [f"Draw {d} circles.", f"Put dots in turn until {t} are used.", f"Each circle has {q}."],
                             f"“{t} shared by {d} is {q}.”", [EG(d, q, t)]))


def _cols(a, b, op):
    k = max(len(str(a)), len(str(b)))
    return k, digits(a, k), digits(b, k)


def wadd(a, b, unit=""):
    s = a + b; u = f" {unit}" if unit else ""
    k, da, db = _cols(a, b, "+")
    ex = [PLACES[i] for i in range(k) if da[i] + db[i] + (1 if i and (da[i - 1] + db[i - 1]) >= 10 else 0) >= 10]
    exs = f"Exchange in the {' and '.join(ex)}." if ex else "No exchange."
    return W(f"In this box we add {c(a)}{u} + {c(b)}{u}.", ["Line up the digits: ones under ones.", "Add the ones first, then the tens, then the hundreds.", exs, f"{c(a)} + {c(b)} = {c(s)}."],
             "10 ones make 1 ten. 10 tens make 1 hundred.", "Frame: “___ ones plus ___ ones is ___ ones.”", f"Build {c(a)} and {c(b)} with base 10 blocks.",
             "Writing a 2-digit number in one column. Response: “10 or more? Exchange 10 for 1 in the next column.”",
             [COL("+", a, b)], S([f"Build {c(a)} and {c(b)} with base 10 blocks.", "Push the ones together. 10 ones? Swap for 1 ten.", f"Count: {c(s)}."],
                                 ["Draw a place value chart. Draw dots for both numbers.", "Ring 10 dots in a column. Move 1 dot to the next column.", f"Read: {c(s)}."],
                                 "“10 ones make 1 ten.”", [COL("+", a, b), PV(s)]))


def wsub(a, b, unit=""):
    r = a - b; u = f" {unit}" if unit else ""
    return W(f"In this box we subtract {c(a)}{u} − {c(b)}{u}.", ["Line up the digits: ones under ones.", "Start with the ones. Top take away bottom.",
                                                                   "Not enough? Exchange 1 from the next column.", f"{c(a)} − {c(b)} = {c(r)}."],
             "Exchange 1 ten for 10 ones (or 1 hundred for 10 tens) when the top digit is too small.", "Frame: “Not enough ones. Exchange 1 ten.”",
             f"Build {c(a)} with base 10 blocks and take away {c(b)}.", f"Taking the small digit from the big one in a column. Response: “Top take away bottom. Not enough? Exchange.”",
             [COL("-", a, b)], S([f"Build {c(a)} with base 10 blocks.", "Break 1 ten (or 1 hundred) into 10 when you need more.", f"Take away {c(b)}. Count what is left: {c(r)}."],
                                 [f"Draw {c(a)} on a place value chart.", f"Cross out {c(b)}. Exchange where needed.", f"Read what is left: {c(r)}."],
                                 "“Not enough? Exchange 1 from the next column.”", [COL("-", a, b), PV(a)],
                                 f"Check: {c(r)} + {c(b)} = {c(a)}."))


# ---------------------------------------------------------------- problem generators
def addcol(a, b, unit=""):
    """support card for a column addition a + b."""
    s = a + b
    k, da, db = _cols(a, b, "+")
    carry, ex = 0, []
    for i in range(k):
        t = da[i] + db[i] + carry
        if t >= 10: ex.append(f"{t} {PLACES[i]}: exchange 10 {PLACES[i]} for 1 {ONE[i + 1]}")
        carry = 1 if t >= 10 else 0
    exl = ex or ["No column makes 10 or more: no exchange."]
    return S([f"Build {c(a)} and {c(b)} with place value counters.", "Push the ones together and count."] + [e[0].upper() + e[1:] + "." for e in exl][:3] + [f"Read the total: {c(s)}{' ' + unit if unit else ''}."],
             ["Draw a Th H T O chart. Draw dots for each number.", "Ring 10 dots in a column and move 1 dot to the next column left.", f"Count each column: {c(s)}."],
             "“10 in a column? Exchange it for 1 in the next column.”", [COL("+", a, b), PV(s)])


def subcol(a, b, unit=""):
    """support card for a column subtraction a - b (exchanges worked out on the digits)."""
    r = a - b
    k, da, db = _cols(a, b, "-")
    d = list(da) + [0]
    ex = []
    for i in range(k):
        if d[i] < db[i]:
            j = i + 1
            while d[j] == 0: j += 1
            if j == i + 1:
                ex.append(f"{d[i]} {pl(d[i], i)} take away {db[i]}? Not enough. Exchange 1 {ONE[i + 1]} for 10 {PLACES[i]}")
            else:
                ex.append(f"{d[i]} {pl(d[i], i)} take away {db[i]}? Not enough. The {PLACES[i + 1]} are 0: exchange 1 {ONE[j]} for 10 {PLACES[j - 1]} first, then 1 {ONE[i + 1]} for 10 {PLACES[i]}")
            d[j] -= 1
            for m in range(i + 1, j): d[m] += 9
            d[i] += 10
        d[i] -= db[i]
    exl = ex or ["Every top digit is big enough: no exchange."]
    return S([f"Build {c(a)} with place value counters.", f"Take away {c(b)}, ones first."] + [e[0].upper() + e[1:] + "." for e in exl][:3] + [f"Count what is left: {c(r)}{' ' + unit if unit else ''}."],
             [f"Draw {c(a)} as dots on a Th H T O chart.", "Cross out the dots you take away. Need more? Cross out 1 dot and draw 10 in the next column right.", f"Read what is left: {c(r)}."],
             "“Not enough? Exchange 1 from the next column.”", [COL("-", a, b), PV(a)], f"Check with addition: {c(r)} + {c(b)} = {c(a)}.")
