"""The 72 problems of the 9 Grade 5 mixed review days (week 32: day 1, week 33: days 2 to 5, week 34: days 6 to 9, Tim 27 Dec 2026).
Each day takes 4 lessons of the year and has 2 new problems from each; no lesson is used on 2 days. Every answer is worked out
again by handoff/team/tests/mixed_review_solve_g45.py. The functions for whole numbers and simple fractions are in _g4_mixed.py."""
from decimal import Decimal as D
from fractions import Fraction as Fr
from math import lcm
from defs._mixed_review import P, day, OWN, with_eq, bar_n, bar_p
from defs._yb18 import fr
from defs._yb34 import ffr
from defs._yb34 import share_bar as amount_bar
from defs._yb42_dec import pvrows
from defs._yb45 import ladder
from defs._yb54 import box, cuboid, solid
from defs._yb57 import towers
from defs._yb60 import lgraph
from defs._yb33 import two_bars, M
from defs._yb37_g5 import share_bar, split_bar
from defs._yb13 import grid_plus
from defs._yb51 import rect
from defs._area_div import area_div
from defs._w07_g5 import pv_calc, pv_shift
from defs._cc_b3 import bar
from defs._cc_b5 import area_rect, rect_sides, whole_bars, conv_table, pv_two
from defs._cc_b6 import L_solid, stack_solid
from defs._g5_expressions import expr
from defs._g5_w09 import hgrid as grid5, bus as dbus
from defs._g4_fractions_b import xeq, col as vcol
from defs.g4_compare_fractions_less_than_1 import pair
from defs.g5_introduction_to_long_division import ldiv
from defs.g5_round_decimals import line
from defs.g3_one_step_multiplication_division_word_problems import bar as gbar
from defs._g3gap import COL, ARR, NL, FB, DG, BAR, FL, MULT
from defs._g3_mixed import TBL, SHARE, GROUP, EQUAL, F
from defs._g4_mixed import mul2, fmul, c, AM, AMD, EQS, EQO, MX, MIXN

PLACE = {3: "Thousands", 2: "Hundreds", 1: "Tens", 0: "Ones", -1: "Tenths", -2: "Hundredths", -3: "Thousandths"}
LDIV = lambda a, b: {"k": "column", "op": "÷", "a": a, "b": b, "mode": "steps"}
VOL = lambda l, w, h, label="": {"k": "volume", "l": l, "w": w, "h": h, "unit": "cm³", **({"label": label} if label else {})}
BOX = lambda l, w, h, labs, **k: {"k": "box", "l": l, "w": w, "h": h, "labs": labs, **k}
s_ = lambda x: f"{D(str(x)).normalize():f}"                      # a decimal with no 0s at the end


# ------------------------------------------------------------ decimals
def decas(src, op, a, b, story=None, what=None, unit="", end=None, why=None):
    """a + b or a − b with decimals (strings), points lined up."""
    add = op == "+"; A, B = D(a), D(b); r = A + B if add else A - B; dp = max(len((x.split(".") + [""])[1]) for x in (a, b)); f = lambda x: f"{x:.{dp}f}"; a0, b0, r0 = f(A), f(B), f(r); u = " " + unit if unit else ""; R = s_(r)
    n = max(len(a0), len(b0), len(r0)) - 1; X = [int(x) for x in a0.replace(".", "")[::-1]] + [0] * 9; Y = [int(x) for x in b0.replace(".", "")[::-1]] + [0] * 9; k, ln, ex, ca, K = 0, [], {}, {}, []
    dig = r0.replace(".", ""); top = len(dig)
    for i in range(top):
        p = i - dp
        if add:
            s = X[i] + Y[i] + k; ln.append(f"{PLACE[p]}: {X[i]} + {Y[i]}{' + 1' if k else ''} = {s}{', exchange 10' if s > 9 and i + 1 < top else ''}."); k = s > 9
            if k and i + 1 < top: ca[str(p + 1)] = "1"
        elif X[i] < Y[i]:
            j = i + 1
            while X[j] == 0: j += 1
            while j > i: X[j] -= 1; X[j - 1] += 10; ex[str(j - dp)] = str(X[j]); ex[str(j - 1 - dp)] = str(X[j - 1]); j -= 1
            ln.append(f"{PLACE[p]}: exchange, {X[i]} − {Y[i]} = {X[i] - Y[i]}.")
        else: ln.append(f"{PLACE[p]}: {X[i]} − {Y[i]} = {X[i] - Y[i]}.")
        got = dig[top - 1 - i:]; q = "_" * (top - len(got)) + got; q = q[:top - dp] + "." + q[top - dp:]
        K.append({"k": "col", "op": "+" if add else "−", "rows": [a0, b0], "heads": True, "hi": [p], "ans": q, **({"ex": dict(ex)} if ex else {}), **({"carry": dict(ca)} if ca else {})})
    pad = a0 != a or b0 != b; m = min(dp + 0, top - 1) or 1
    first = (f"{'Put together, so add' if add else why or 'Some is taken away, so subtract'}: {a} {op} {b}. " if story else "") + ("Line up the points." if not pad else f"Line up the points. Write {a if a0 != a else b} as {a0 if a0 != a else b0}.")
    endl = end or f"The answer is {R}{u}."; S = [first, " ".join(ln[:m]), " ".join(ln[m:]) + " " + endl]
    k0 = OWN if story else {"k": "col", "op": "+" if add else "−", "rows": [a0, b0], "heads": True, "ans": "?"}
    wr = f"{D(a.replace('.', '')) + D(b.replace('.', '')) if add else abs(D(a.replace('.', '')) - D(b.replace('.', '')))}"
    return P(src, story or f"{'Add' if add else 'Subtract'}. Line up the points.", f"{R}{u}", [{"k": "column", "op": "+" if add else "-", "a": a if add else a0, "b": b if add else b0, "mode": "steps"}, BAR([float(a), float(b)] if add else [float(b), "?"], "?" if add else float(a), answer=float(r)),
             NL(0, float(max(A, r)), None, labels=[0, float(A), float(r)] if add else [0, float(B), float(A)], jumps=[[float(A), float(r), f"+{b}"]] if add else [[float(B), float(A), f"+{R}"]])], what or f"{a} {op} {b}", S,
             "Tenths go under tenths, and hundredths go under hundredths.", ["Line up the points.", "Start with the smallest place.", endl], f"Lines up the last digits, not the points: {a} and {b}." if pad else "Forgets the exchanged 1.", [f"Make {a} with place value counters.", f"{'Put in' if add else 'Take away'} {b}. Exchange when you need to."],
             ["Write the 2 numbers in a place value chart.", "Write a 0 in an empty place."], svg=(bar([(float(a), a), (float(b), b)], whole="?", w=440, h=62) if add else bar([(float(b), b), (float(r), "?")], whole=a, w=440, h=62)) if story else pv_calc(a, b, op), work=fr("{B}" + u), keep=[k0, K[m - 1], K[-1]], ask="Do we put together or take away?" if story else "What do we line up?")


def rounddec(src, n, dp, prompt=None, what=None, unit=""):
    """round n (a string) to dp decimal places."""
    N = D(n); st = D(1).scaleb(-dp); lo = N // st * st; hi = lo + st; mid = lo + st / 2; r = hi if N >= mid else lo; f = lambda x: f"{x:.{dp}f}"; name = {0: "whole number", 1: "tenth", 2: "hundredth"}[dp]; u = " " + unit if unit else ""; nx = {0: "tenths", 1: "hundredths", 2: "thousandths"}[dp]; dg = int((N * 10 ** (dp + 1)) % 10)
    KL = lambda **k: {"k": "line", "lo": float(lo), "hi": float(hi), "step": float(st / 10), "lab": "ends", "half": float(mid), "pts": [[float(N), n, "r"]], "fmt": f"d{dp}", **k}
    end = f"{n} rounds to {f(r)}{u}."
    return P(src, prompt or f"Round {n} to the nearest {name}.", f(r) + u, [NL(float(lo), float(hi), float(st / 10), decimals=dp + 1, labels=[float(lo), float(mid), float(hi)], marks=[float(N)]), {"k": "zoomline", "n": float(N), "from": float(lo), "to": float(hi), "showHalf": True, "round": float(st)},
             TBL(["Number", "Value"], [["below", f(lo)], ["halfway", str(mid)], ["number", n], ["above", f(hi)]], [1, 2], [f"{n} is between {f(lo)} and {f(hi)}. Halfway is {mid}.", f"{n} is {'more' if N > mid else 'less'} than halfway. It rounds to [{f(r)}]."], f"Look at the {nx}: {dg}.", f"The {nx} digit is {dg}.")], what or f"{n} rounded to the nearest {name}",
             [f"{n} is between {f(lo)} and {f(hi)}.", f"Halfway is {mid}. {n} is {'more' if N > mid else 'less'} than halfway.", end], "5 or more goes up. 4 or less stays down.", ["Find the 2 ends.", "Is it past halfway?", end], f"Rounds to {f(lo if r == hi else hi)}: does not check halfway.",
             [f"Make a number line on the floor from {f(lo)} to {f(hi)}.", f"Stand at {n}. Walk to the nearest end."], [f"Draw a line from {f(lo)} to {f(hi)}. Mark {mid}.", f"Put a dot at {n}."], svg=line(float(lo), float(hi), float(st / 10), float(N), w=460, fs=32), work=fr("{B}" + u), keep=[KL(), KL(), KL(ring=[float(r)])], ask=f"Which 2 {name}s is it between?")


def muldec(src, a, b, svg, story=None, what=None, unit="", big="", own=False):
    A, B = D(a), D(b); r = A * B; R = s_(r); da, db = len(a.split(".")[1]), len(b.split(".")[1]); ia, ib = int(a.replace(".", "")), int(b.replace(".", "")); u = " " + unit if unit else ""; raw = ia * ib; full = f"{r:.{da + db}f}"
    pa = [x for x in (ia // 10 * 10, ia % 10) if x]; pb = [x for x in (ib // 10 * 10, ib % 10) if x]; end = f"The {big or 'answer'} is {R}{u}."
    tail = f"{raw} hundredths is {R}. {end}" if da + db == 2 else end
    return P(src, story or f"Use the grid. Find {a} × {b}.", R + u, [DG(raw) if raw < 100 else TBL(["Part", "Product"], [[f"{a} × {ib // 10}", s_(A * (ib // 10)) + "@1"], [f"{a} × 0.{ib % 10}", s_(A * (ib % 10) / 10) + "@1"], ["add", R + "@2"]], [0, 2], [f"Break apart {b}: {a} × {ib // 10} = |{s_(A * (ib // 10))}| and {a} × 0.{ib % 10} = |{s_(A * (ib % 10) / 10)}|.", f"Add the 2 parts: [{R}]."], f"{b} is {ib // 10} and 0.{ib % 10}.", f"The 2 parts make {R}."),
             TBL(["Fraction", "Product"], [[f"{F(ia, 10)} × {F(ib, 10)}", F(raw, 100) + "@1"], ["decimal", R + "@2"]], [0, 1], [f"Write fractions: {F(ia, 10)} × {F(ib, 10)} = |{F(raw, 100)}|.", f"{raw} hundredths is [{R}]."], "Tenths times tenths is hundredths.", f"{raw} hundredths is {R}."),
             TBL(["Step", "Number"], [["whole numbers", f"{ia} × {ib} = {raw}@1"], ["2 decimal places", R + "@2"]], [0, 1], [f"Think of whole numbers: {ia} × {ib} = |{raw}|.", f"Tenths times tenths is hundredths. {raw} hundredths is [{R}]."], "1 tenth of 1 tenth is 1 hundredth.", f"{raw} hundredths is {R}.")], what or f"{a} × {b}",
             [f"Think of whole numbers: {ia} × {ib} = {raw}.", "Tenths times tenths is hundredths.", tail], "1 tenth of 1 tenth is 1 hundredth.", [f"{ia} × {ib} = {raw}.", "Tenths times tenths is hundredths.", end], f"Puts the point in the wrong place: writes {s_(r * 10)}.", ["Use a hundred square as 1 whole.", f"Shade {ib} rows of {ia} small squares." if raw < 100 else f"Build a rectangle with base 10 blocks: {ib} rows of {ia}."],
             ["Draw a rectangle. Write the 2 numbers on the sides.", "Split it into parts. Multiply and add."], svg=svg, work=fr("{B}" + u), keep=EQS(f"{ia} × {ib} = [{raw}]", "1/10 × 1/10 = 1/100", f"{a} × {b} = [{R}]"), ask="What whole numbers can we multiply first?")


def divdec(src, a, b, story=None, what=None, unit="", end=None):
    q = D(a) / b; R = s_(q); u = " " + unit if unit else ""; dp = len(R.split(".")[1]); a0 = f"{D(a):.{max(dp, len(a.split('.')[1]))}f}"; ia, iq = int(a0.replace(".", "")), int(D(a0.replace(".", "")) / b); nm = {1: "tenths", 2: "hundredths"}[len(a0.split(".")[1])]; w, rem = divmod(int(D(a)), b)
    rest = D(a) - w * b; end = end or f"The answer is {R}{u}."; ts = [x for x in (w * b, s_(rest)) if D(x)]
    S = ([f"Share equally, so divide: {a} ÷ {b}."] if story else []) + [f"Ones: {int(D(a))} ÷ {b} = {w}" + (f" r {rem}." if rem else "."), f"What is left is {s_(rest)}, that is {int(rest * 10 ** len(a0.split('.')[1]))} {nm}: {int(rest * 10 ** len(a0.split('.')[1]))} ÷ {b} = {int(rest * 10 ** len(a0.split('.')[1]) / b)}.", f"{w} {'one' if w == 1 else 'ones'} and {int(rest * 10 ** len(a0.split('.')[1]) / b)} {nm} is {R}. {end}"]
    return P(src, story or f"Find {a} ÷ {b}.", R + u, [{"k": "column", "op": "÷", "a": a0, "b": b, "layout": "short"}, {"k": "barmodel", "mode": "share", "total": float(a), "groups": b, "each": "?", "answer": float(q)},
             TBL(["Part", f"÷ {b}"], [[str(w * b), f"{w}@1"], [s_(rest), f"{s_(rest / b)}@1"], [a, R + "@2"]], [0, 2], [f"Break apart {a}: {w * b} ÷ {b} = |{w}| and {s_(rest)} ÷ {b} = |{s_(rest / b)}|.", f"Add the 2 parts: {w} + {s_(rest / b)} = [{R}]."], "Divide each part. Then add.", f"{w} and {s_(rest / b)} make {R}.")], what or f"{a} ÷ {b}", S,
             "What is left in one place is exchanged for 10 times as many in the next place.", ["Start with the ones.", "Exchange what is left.", end], f"Forgets the point: writes {R.replace('.', '')}.", [f"Make {a} with place value counters.", f"Share each place into {b} equal groups. Exchange what is left."], [f"Draw a bar with {b} equal parts. Write {a} on top.", "Divide the ones first."],
             svg=gbar(b, "?", a) if story else dbus(a0, b), work=fr("{B}" + u), keep=([OWN] if story else []) + EQO(f"{int(D(a))} ÷ {b} = [{w}{f' r {rem}' if rem else ''}]", f"{s_(rest)} ÷ {b} = [{s_(rest / b)}]", f"{a} ÷ {b} = [{R}]"), ask="Do we make more, or do we share?" if story else "Which place do we divide first?")


def cmpdec(src, a, b, why, wrong):
    A, B = D(a), D(b); s = ">" if A > B else "<"; big, small = (a, b) if A > B else (b, a); end = f"{big} is greater than {small}."; f = lambda x: f"{D(x):.3f}"; PV_ = lambda *hl: {"k": "pv", "cols": "O . t h th", "rows": [f(a), f(b)], **({"hl": list(hl)} if hl else {})}
    return P(src, "Write &lt; or &gt;.", f"{a} {s} {b}", [TBL(["Number", "Ones", "Tenths", "Hundredths", "Thousandths"], [[x] + list(f(x).replace(".", "")) for x in (a, b)], [0, 1], ["Look at each place from the left. Find the first place that is different.", f"{why} [{big}] is greater than {small}."], "Compare the biggest place first.", f"{big} is greater."), {"k": "compare", "a": float(a), "b": float(b), "towers": False},
             NL(4.3, 4.4, .01, decimals=3, labels="ends", marks=[float(a), float(b)])], "which number is greater", [f"Write {small if len(small) < len(big) else big if len(big) < len(small) else a} with 3 decimal places: {f(small if len(small) < len(big) else big)}.", why, end], "Compare from the left. The first different place tells us.", ["Compare from the left.", "Find the first different place.", end], wrong,
             [f"Make {a} and {b} with place value counters.", "Compare the biggest place first."], ["Write the 2 numbers in a place value chart.", "Write 0s in the empty places."], svg=vcol(pvrows([a, b], cols=("O", "t", "h", "th"), cw=90), xeq([a, "o", b], fs=38), gap=12), keep=[PV_(), PV_("h"), [PV_("h"), {"k": "eq", "rows": [f"{a} [{s}] {b}"]}]], ask="Which place do we compare first?")


def order3(src, v, prompt, unit, goal):
    f = lambda x: f"{D(x):.3f}"; o = sorted(v, key=D); u = " " + unit
    return P(src, prompt, ", ".join(o), [TBL(["Mass", "With 3 decimal places"], [[x, f(x) + "@1"] for x in v], [0, 1, 2], [f"Write 3 decimal places: {', '.join(f'|{f(x)}|' for x in v)}.", f"Compare. From smallest to greatest: [{', '.join(o)}]."], "Adding 0s at the end does not change a decimal.", f"{o[0]} is the smallest."), TBL(["Mass", "Thousandths"], [[x, f"{int(D(x) * 1000)}@1"] for x in v], [0, 1, 2], [f"Count in thousandths: {', '.join(f'|{int(D(x) * 1000)}|' for x in v)}.", f"Order these whole numbers. From smallest to greatest: [{', '.join(o)}]."], "1 tenth is 100 thousandths.", f"{o[0]} is the smallest."),
             TBL(["Place", "Mass"], [["smallest", o[0] + "@1"], ["next", o[1] + "@2"], ["greatest", o[2] + "@2"]], [0, 1], [f"All 3 have 8 or more tenths. Look at the hundredths and thousandths. The smallest is |{o[0]}|.", f"Next is |{o[1]}|. The greatest is |{o[2]}|. The order is [{', '.join(o)}]."], "Compare from the left.", "Start with the smallest.")], goal,
             [f"Write each number with 3 decimal places: {f(v[0])}, {f(v[1])}, {f(v[2])}.", "Compare the tenths, then the hundredths, then the thousandths.", f"The order is {o[0]}, {o[1]}, {o[2]}."], "Compare from the left, one place at a time.", ["Write 3 decimal places.", "Compare from the left.", f"The smallest is {o[0]} kg."], f"Puts {min(v, key=len)} first because it has fewer digits.",
             ["Make each number with place value counters.", "Put them in a row, smallest first."], ["Write the 3 numbers in a place value chart.", "Compare from the left."], svg=pvrows(v, cols=("O", "t", "h", "th"), cw=100), work=fr("{B} , {B} , {B}"), keep=[{"k": "pv", "cols": "O . t h th", "rows": [f(x) for x in v]}, {"k": "pv", "cols": "O . t h th", "rows": [f(x) for x in o]}, [{"k": "pv", "cols": "O . t h th", "rows": [f(x) for x in o]}, {"k": "eq", "rows": [f"[{o[0]}] < [{o[1]}] < [{o[2]}]"]}]], ask="Which place do we compare first?")


def power(src, n, e, div=False, story=None):
    N = D(n.replace(",", "")); t = 10 ** e; r = N / t if div else N * t; o = "÷" if div else "×"; ex = "¹²³"[e - 1]; R = f"{r.normalize():,f}"; way = "right" if div else "left"; end = f"{n} {o} 10{ex} is {R}."; f = lambda x: f"{D(x).normalize():,f}"; DG_ = [(g, len(s_(N).split(".")[0]) - 1 - i if i < len(s_(N).split(".")[0]) else len(s_(N).split(".")[0]) - i) for i, g in enumerate(s_(N)) if g not in "0."]; seq = [f(N / 10 ** i if div else N * 10 ** i) for i in range(e + 1)]
    return P(src, story or f"Find {n} {o} 10{ex}.", R, [TBL(["Step", "Number"], [["start", n]] + [[f"{o} 10", x + "@" + ("1" if i + 1 < e else "2")] for i, x in enumerate(seq[1:])], [0, 1, 2] if e > 1 else [1, 2], ([f"10{ex} is {' × '.join(['10'] * e)}. So we do {o} 10 {e} times: " + ", ".join(f"|{x}|" for x in seq[1:-1]) + "."] if e > 1 else []) + [f"{seq[-2]} {o} 10 = [{R}]."], f"The digits move {e} places to the {way}.", f"The answer is {R}."),
             {"k": "pvslide", "n": float(N), "op": "÷" if div else "x", "by": t}, TBL(["Digit", "Before", "After"], [[g, PLACE[p0], PLACE[p0 + (-e if div else e)] + "@1"] for g, p0 in DG_] + [["number", n, R + "@2"]], list(range(len(DG_) + 1)), [f"Every digit moves {e} places to the {way}: " + ", ".join(f"{g} goes to the |{PLACE[p0 + (-e if div else e)].lower()}|" for g, p0 in DG_) + ".", f"Write 0 in the empty places if you need to: [{R}]."], "10 times is 1 place to the left.", f"The answer is {R}.")], f"{n} {o} 10{ex}",
             [f"10{ex} is {c(t)}.", f"{'Divide' if div else 'Multiply'} by {c(t)}: every digit moves {e} places to the {way}.", end], f"The exponent {e} means {o} 10, {e} times.", [f"10{ex} is {c(t)}.", f"Move {e} places to the {way}.", f"The answer is {R}."], f"Multiplies by {e * 10}, not by {c(t)}." if not div else f"Moves the digits the wrong way: writes {f(N * t)}.",
             [f"Write the digits of {n} on cards. Put them on a place value chart.", f"Move every card {e} places to the {way}."], ["Draw a place value chart.", f"Write {n}. Draw {e} jumps to the {way}."], svg=pv_shift(s_(N), -e if div else e, op=f"{o} 10{ex}", show=False, arrows=False), work=fr("{B}"), keep=EQS(f"10{ex} = [{c(t)}]", f"{n} {o} {c(t)}", f"{n} {o} {c(t)} = [{R}]"), ask="What does the small number tell us?")


def digitval(src, a, b, cols, d, va, vb, prompt, ans):
    """the same digit d in 2 numbers: how many times as much is it worth?"""
    up = D(va.replace(",", "")) > D(vb.replace(",", "")); end = f"{va} is 10 times {vb}." if up else f"{va} is 1/10 of {vb}."; pt = "." in a + b; small, big_ = (vb, va) if up else (va, vb)
    T = TBL(["Number", f"Value of the {d}"], [[a, va + "@1"], [b, vb + "@1"], ["compare", ("10 times" if up else "1/10") + "@2"]], [0, 2], [f"The {d} in {a} is worth |{va}|. The {d} in {b} is worth |{vb}|.", f"{vb} × 10 = {va}, so it is [10] times as much." if up else f"{vb} ÷ 10 = {va}, so it is [1/10] of the value."], "Each place is 10 times the place to its right.", end)
    return P(src, prompt, ans, [T, TBL(["Value", "Next place"], [[small, "small"], ["× 10", big_ + "@1"], [f"{va} is", ("10 times" if up else "1/10") + "@2"]], [1, 2], [f"One place to the left is 10 times as much: {small} × 10 = |{big_}|.", f"So {va} is [10] times {vb}." if up else f"So {va} is [1/10] of {vb}."], "Each place is 10 times the place to its right.", end), {"k": "pvslide", "n": float(vb.replace(",", "")), "op": "x" if up else "÷", "by": 10}], f"how the 2 values of the {d} compare", [f"The {d} in {a} is worth {va}.", f"The {d} in {b} is worth {vb}.", (f"{vb} × 10 = {va}. " if up else f"{vb} ÷ 10 = {va}. ") + end], "Each place is worth 10 times the place to its right.", [f"The first {d} is worth {va}.", f"The second {d} is worth {vb}.", end],
             f"Says the 2 values are equal because both digits are {d}.", [f"Make {a} and {b} with place value counters.", f"Compare the {d} counters."], [f"Write {a} and {b} in a place value chart.", f"Ring the 2 digits {d}."], svg=pvrows([a, b], cols=cols, cw=96) if pt else pv_two(cols, list(a.replace(",", "")), list(b.replace(",", "")), labels=("A", "B")), work=fr("{B} times") if up else ffr("{F}" + f" of {vb}"),
             keep=[{"k": "tab", "head": ["Number", f"The {d}"], "rows": [[a, va], [b, ""]]}, {"k": "tab", "head": ["Number", f"The {d}"], "rows": [[a, va], [b, vb]]}, [{"k": "tab", "head": ["Number", f"The {d}"], "rows": [[a, va], [b, vb]]}, {"k": "eq", "rows": [f"{vb} {'×' if up else '÷'} 10 = {va}", f"[{'10 times' if up else '1/10'}]"]}]], ask=f"What is each {d} worth?")


# ------------------------------------------------------------ whole numbers
def longdiv(src, a, b, q=None, story=None, what=None, unit="", end=None, up=None, one="", pic=None):
    """long division by a 2-digit number. up: None (the answer is the quotient, with its remainder), True / False: a story where the rest needs 1 more group / is left out."""
    q, r = divmod(a, b); t, o = q // 10 * 10, q % 10; left = a - t * b; u = " " + unit if unit else ""; A = q + 1 if up else q; full = f"{q} r {r}" if r else str(q); key = f"{A}{u}" if up is not None or not r else full
    end = end or f"The answer is {key}."; more = f" {r} is less than {b}, so stop." if r else ""
    S = ([f"{'Make equal groups' if up is not None else 'Share equally'}, so divide: {c(a)} ÷ {b}."] if story else []) + [f"Tens: {b} × {t} = {t * b}. {c(a)} − {t * b} = {left}.", f"Ones: {b} × {o} = {o * b}. {left} − {o * b} = {r}."]
    S.append(f"{r} are left. " + (f"They need 1 more {one}: {q} + 1 = {A}. " if up else f"That is not enough for 1 more {one}. ") + end if up is not None else f"{t} + {o} = {q}" + (f", and {r} is left. " if r else ". ") + end)
    TT = TBL(["Groups", "Product"], [[f"{t} × {b}", f"{t * b}@1"], [f"{o} × {b}", f"{o * b}@2"], ["left", f"{r}@2"]], [0, 1, 2], [f"Take away {t} groups: {t} × {b} = |{t * b}|. {c(a)} − {t * b} = {left}.", f"Take away {o} more groups: {o} × {b} = |{o * b}|. {left} − {o * b} = |{r}|. That is {full}." + (f" The answer is [{A}]{u}." if up is not None else f" The answer is [{key}].")], "Take away big groups first.", f"{t} groups and {o} groups make {q} groups.")
    G = dict(GROUP(a, b), answer=full if up is None else A); T3 = AMD(a, b) if not r else TBL(["Check", "Number"], [["groups × size", f"{q * b}@1"], ["+ left", f"{c(a)}@1"], ["answer", f"{key}@2"]], [0, 2], [f"{q} × {b} = |{q * b}| and {q * b} + {r} = |{c(a)}|. So {c(a)} ÷ {b} = {full}.", (f"{r} are left, so we need 1 more: [{A}]{u}." if up else f"{r} are left. They do not fill 1 more: [{A}]{u}." if up is False else f"The answer is [{key}].")], "Multiply to check a division.", f"{q} × {b} + {r} = {c(a)}.")
    KA = lambda n: {"k": "area", "w": [t, o], "h": [b], "wl": [str(t), "?" if n < 2 else str(o)], "cells": [[c(t * b), "" if n < 2 else str(o * b)]]}
    K = ([OWN] if story else []) + [[KA(1), {"k": "eq", "rows": [f"{c(a)} − {t * b} = [{left}]"]}], [KA(2), {"k": "eq", "rows": [f"{left} − {o * b} = [{r}]"]}], [KA(2), {"k": "eq", "rows": [f"{c(a)} ÷ {b} = [{full}]"] + ([f"[{A}] {unit}"] if up is not None else [])}]]
    return P(src, story or f"Find {c(a)} ÷ {b}.", key, [TT, LDIV(a, b) if up is None else T3, T3 if up is None else TBL(["Step", "Answer"], [["divide", f"{full}@1"], [unit, f"{A}@2"]], [0, 1], [f"Divide: {c(a)} ÷ {b} = |{full}|.", f"{r} are left. " + (f"They need 1 more {one}. We need [{A}] {unit}." if up else f"That is not enough for 1 more {one}. The answer is [{A}] {unit}.")], "Think about what is left.", f"{r} are left.")],
             what or f"{c(a)} ÷ {b}", S, "We take away the tens groups first, then the ones groups.", [f"{b} × {t} = {t * b}.", f"{left} is left. Take {o} groups.", end], (f"Writes {q}: forgets the {r} that are left." if up else f"Writes {q + 1}: counts a group that is not full.") if up is not None else f"Writes {o}{q // 10}: mixes up the tens and the ones." if not r else f"Writes {q}: forgets the {r} that is left.",
             [f"Make {c(a)} with base 10 blocks.", f"Make {t} groups of {b}. Then make {o} more."], [f"Draw a rectangle. Write {b} on the side.", f"Take away {t} × {b} first. Write what is left."], svg=pic or ldiv(a, b, show="none", cell=40, fs=26), work=fr("{B} r {B}") if r and up is None else fr("{B}" + u), keep=K, ask="How many tens groups can we take away?" if not story else "What do we do with the rest?" if up is not None else "Do we share, or do we make more?")


def adjust(src, a, k, prompt, what, unit="", end=None):
    """a × (a number 1 less than k): do a × k, then take away 1 group."""
    n = k - 1; r = a * n; full = a * k; u = f"{unit} " if unit else ""; end = end or f"The answer is {c(r)}."
    return P(src, prompt, f"{u}{c(r)}", [BAR(["?", a], full, answer=r), COL("x", a, n), TBL(["Groups", "Product"], [[f"{k} groups", f"{c(full)}@1"], ["1 group", str(a)], [f"{n} groups", f"{c(r)}@2"]], [0, 2], [f"{k} groups of {a}: {a} × {k} = |{c(full)}|.", f"Take away 1 group: {c(full)} − {a} = [{c(r)}]."], f"{n} is 1 less than {k}.", f"{n} groups is 1 group less.")], what,
             [f"{n} is 1 less than {k}. Use {a} × {k} = {c(full)}.", f"That is 1 group of {a} too many.", f"{c(full)} − {a} = {c(r)}. {end}"], f"{n} groups is {k} groups minus 1 group.", [f"{a} × {k} = {c(full)}.", "Take away 1 group.", end], f"Takes away 1, not {a}: writes {c(full - 1)}.", [f"Use play money or base 10 blocks. Make {k} groups of {a} in your head: {c(full)}.", "Take away 1 group."], [f"Draw a bar for {c(full)}.", f"Cross out 1 part for {a}."],
             svg=bar([(max(full - a, 1), "?"), (max(a, full * .13), str(a))], whole=f"{a} × {k}", w=440, h=62), work=fr(u + "{B}"), keep=EQS(f"{a} × {k} = [{c(full)}]", f"{n} = {k} − 1", f"{c(full)} − {a} = [{c(r)}]"), ask=f"Which easy number is close to {n}?")


def partdiv(src, a, b, parts, story=None, what=None, unit="", end=None):
    """a ÷ b with a part-whole model."""
    q = a // b; u = " " + unit if unit else ""; end = end or f"The answer is {q}{u}."; x, y = parts; assert x + y == a and x % b == 0 == y % b
    return P(src, story or f"Find {a} ÷ {b}. Use the parts {x} and {y}.", f"{q}{u}", [TBL(["Part", f"÷ {b}"], [[str(x), f"{x // b}@1"], [str(y), f"{y // b}@1"], [str(a), f"{q}@2"]], [0, 2], [f"{x} ÷ {b} = |{x // b}| and {y} ÷ {b} = |{y // b}|.", f"Add: {x // b} + {y // b} = [{q}]."], "Divide each part. Then add.", f"{x // b} and {y // b} make {q}."), {"k": "column", "op": "÷", "a": a, "b": b, "layout": "short"}, SHARE(a, b)], what or f"{a} ÷ {b}",
             [f"{'Share equally, so divide' if story else 'Break apart'}: {a} = {x} + {y}.", f"{x} ÷ {b} = {x // b} and {y} ÷ {b} = {y // b}.", f"{x // b} + {y // b} = {q}. {end}"], f"Both parts can be divided by {b}.", [f"{a} is {x} and {y}.", "Divide each part. Then add.", end], f"Divides only 1 part: writes {x // b}.", [f"Make {a} with base 10 blocks.", f"Split it into {x} and {y}. Share each part by {b}."], [f"Draw a bar. Split it into {x} and {y}.", f"Divide each part by {b}."],
             svg=bar([(x, str(x)), (y, str(y))], whole=str(a), w=440, h=62), work=fr("{B}" + u), keep=EQS(f"{a} = {x} + {y}", f"{x} ÷ {b} = [{x // b}]", f"{x // b} + {y // b} = [{q}]"), ask=f"Which parts can we divide by {b}?")


def areadiv(src, a, b, story=None, what=None, unit="", end=None):
    q = a // b; t, o = q // 10 * 10, q % 10; left = a - t * b; u = " " + unit if unit else ""; end = end or f"The answer is {q}{u}."; assert q * b == a
    KA = lambda n: {"k": "area", "w": [t, o], "h": [b], "wl": [str(t), "?" if n < 2 else str(o)], "cells": [[c(t * b), "" if n < 2 else str(o * b)]]}
    return P(src, story or f"Find {c(a)} ÷ {b}. Use the area model.", f"{q}{u}", [AMD(a, b), LDIV(a, b), TBL(["Part", f"÷ {b}"], [[c(t * b), f"{t}@1"], [str(o * b), f"{o}@1"], [c(a), f"{q}@2"]], [0, 2], [f"{b} × |{t}| = {c(t * b)}. {c(a)} − {c(t * b)} = {left}, and {b} × |{o}| = {left}.", f"Add the 2 parts: {t} + {o} = [{q}]."], "The length of the rectangle is the answer.", f"{t} and {o} make {q}.")], what or f"{c(a)} ÷ {b}",
             [f"{'Share equally, so divide' if story else 'The area is ' + c(a) + ' and the side is ' + str(b)}{': ' + c(a) + ' ÷ ' + str(b) if story else ''}. Tens: {b} × {t} = {c(t * b)}.", f"What is left? {c(a)} − {c(t * b)} = {left}. Ones: {b} × {o} = {left}.", f"{t} + {o} = {q}. {end}"], "The missing side of the rectangle is the answer.", [f"{b} × {t} = {c(t * b)}.", f"{left} is left. Take {o} groups.", end], f"Stops too soon: writes {t}.",
             [f"Make {c(a)} with base 10 blocks.", f"Build a rectangle with {b} rows. How long is it?"], [f"Draw a rectangle. Write {b} on the side.", f"Fill in {c(t * b)} first. Write what is left."], svg=area_div(a, b, upto=0, W=440, H=130, fs=38, left=False), work=fr("{B}" + u), keep=[KA(1), KA(2), with_eq(KA(2), f"{t} + {o} = [{q}]")], ask="What times the side is close to the area?")


def order_ops(src, s, lines, S, r, wrong, tools, prompt="Find the value.", unit="", end=None, svg=None, layers=False):
    """an expression, worked out line by line."""
    end = end or f"The answer is {r}."
    return P(src, prompt, f"{unit + ' ' if unit else ''}{r}", tools, f"the value of {s}" if not unit else "how much the things cost in all", S, "Do parentheses first, then × and ÷, then + and −." if not layers else "Work from the inside out.", ["Do × and ÷ first." if not layers else "Start with the inside.", "Then + and −, left to right." if not layers else "Then the next brackets.", end], wrong,
             ["Write the expression on a strip of paper.", "Fold it at the first step. Write the new number."], ["Underline the first step.", "Write a new line after each step."], svg=svg or expr(s, fs=34), work=fr((unit + " " if unit else "") + "{B}"), keep=[with_eq(OWN, q) for q in layers] if layers else [{"k": "eq", "rows": lines[:i + 2] if i + 2 < len(lines) else lines[:-1] + [f"[{r}]"], "hi": [min(i, len(lines) - 1)]} for i in range(len(S))], ask="Which part do we do first?")


def mean(src, v, prompt, goal, end, unit="", svg=None, names=None):
    t = sum(v); n = len(v); m = t // n; assert m * n == t and m not in v; s = " + ".join(map(str, v)); u = " " + unit if unit else ""; KT = {"k": "tab", "head": names or [f"{i + 1}" for i in range(n)], "rows": [[str(x) for x in v]]}
    return P(src, prompt, f"{m}{u}", [{"k": "cubes", "towers": v} if max(v) < 11 else EQUAL(n, m), {"k": "barmodel", "mode": "share", "total": t, "groups": n, "each": "?", "answer": m},
             TBL(["Step", "Number"], [["add", f"{t}@1"], [f"÷ {n}", f"{m}@2"]], [0, 1], [f"Add all the numbers: {s} = |{t}|.", f"There are {n} numbers. {t} ÷ {n} = [{m}]."], "The mean shares the total equally.", f"{n} equal parts of {m} make {t}.")], goal, [f"Add all the numbers: {s} = {t}.", f"Count the numbers: there are {n}.", f"{t} ÷ {n} = {m}. {end}"], "The mean is the size of each part when we share equally.", [f"The total is {t}.", f"Share by {n}.", end], f"Stops at the total: writes {t}.",
             ["Make a tower of cubes for each number." if max(v) < 11 else "Use counters for each number.", "Move cubes until all towers are the same." if max(v) < 11 else f"Put them together. Share them into {n} equal groups."], ["Draw a bar for each number.", f"Draw 1 long bar for the total. Cut it into {n} equal parts."], svg=svg, work=fr("{B}" + u), keep=EQS(f"{s} = [{t}]", f"{n} numbers", f"{t} ÷ {n} = [{m}]"), ask="How many numbers are there?")


# ------------------------------------------------------------ fractions
def anyfrac(src, op, a, b, story=None, what=None, unit=""):
    """a/b + c/d or a/b − c/d with different bottom numbers."""
    add = op == "+"; L = lcm(a[1], b[1]); ka, kb = L // a[1], L // b[1]; x, y = a[0] * ka, b[0] * kb; r = x + y if add else x - y; u = " " + unit if unit else ""; A, B = F(*a), F(*b); end = f"The answer is {F(r, L)}{u}."
    return P(src, story or f"Find {A} {op} {B}.", f"{F(r, L)}{u}", [TBL(["Fraction", f"With {L} parts"], [[A, F(x, L) + "@1"], [B, F(y, L) + "@1"], ["add" if add else "subtract", F(r, L) + "@2"]], [0, 2], [f"Use {L} parts for both: {A} = |{F(x, L)}| and {B} = |{F(y, L)}|.", f"{x} {op} {y} = {r}, so the answer is [{F(r, L)}]."], "Now the parts are the same size.", f"{x} {op} {y} = {r}."), FB(L, r),
             NL(0, 1, None, den=L, marks=[round(r / L, 4)], jumps=[[0, round(x / L, 4), F(x, L)], [round(x / L, 4), round(r / L, 4), "+" + F(y, L)]] if add else [[round(x / L, 4), round(r / L, 4), "−" + F(y, L)]])], what or f"{A} {op} {B}",
             [f"The parts are not the same size. {a[1]} and {b[1]} both go into {L}.", f"{A} = {F(x, L)} and {B} = {F(y, L)}.", f"{F(x, L)} {op} {F(y, L)} = {F(r, L)}{u}."], f"We {'add' if add else 'subtract'} only when the parts are the same size.", [f"Use {L} equal parts.", f"{x} {op} {y} = {r}.", end], f"Works with tops and bottoms: writes {F(a[0] + b[0], a[1] + b[1])}." if add else f"Subtracts tops and bottoms: writes {F(abs(a[0] - b[0]), abs(a[1] - b[1]))}.",
             [f"Fold a strip into {a[1]} equal parts and a strip into {b[1]} equal parts.", f"Fold both strips again, into {L} parts."], [f"Draw 2 bars with {L} parts.", f"Shade {x} parts and {y} parts."], svg=pair(a, b), work=ffr("{F}" + u), keep=EQS(f"{a[1]} × {ka} = {L}, {b[1]} × {kb} = {L}", f"{A} = [{F(x, L)}], {B} = [{F(y, L)}]", f"{F(x, L)} {op} {F(y, L)} = [{F(r, L)}]"), ask="Are the parts the same size?")


def mixedas(src, op, a, b, story=None, what=None, unit=""):
    """mixed numbers (w, n, d): a + b or a − b."""
    add = op == "+"; L = lcm(a[2], b[2]); x, y = a[1] * L // a[2], b[1] * L // b[2]; f = lambda m: f"{m[0]} {m[1]}/{m[2]}"; u = " " + unit if unit else ""; A, B = f(a), f(b); xw = a[0]; S2 = ""; use = f"Use {L} parts: " + " and ".join(q for q in (f"{A} = {xw} {x}/{L}" if a[2] != L else "", f"{B} = {b[0]} {y}/{L}" if b[2] != L else "") if q) + "."
    if add:
        w, n = a[0] + b[0], x + y; S = [use, f"Wholes: {a[0]} + {b[0]} = {w}. Parts: {F(x, L)} + {F(y, L)} = {F(n, L)}."]
        if n > L: S2 = f"{F(n, L)} = {MX(n, L)}. "; w, n = w + n // L, n % L
    else:
        S = [use]; x0 = x
        if x < y: xw -= 1; x += L; S.append(f"{x0}/{L} is less than {y}/{L}. Break 1 whole: {a[0]} {x0}/{L} = {xw} {x}/{L}.")
        else: S.append(f"Wholes: {xw} − {b[0]} = {xw - b[0]}. Parts: {F(x, L)} − {F(y, L)} = {F(x - y, L)}.")
        w, n = xw - b[0], x - y
    ans = f"{w} {n}/{L}"; tot = w * L + n; end = f"The answer is {ans}{u}."; S.append(S2 + end); av, bv = a[0] + a[1] / a[2], b[0] + b[1] / b[2]; rv = tot / L; NM = -(-int(max(av, rv) * 1000) // 1000)
    T = TBL(["Number", f"With {L} parts"], [[A, f"{a[0]} {a[1] * L // a[2]}/{L}@1"], [B, f"{b[0]} {y}/{L}@1"], ["add" if add else "subtract", ans + "@2"]], [0, 2], [f"Use {L} parts: |{a[0]} {a[1] * L // a[2]}/{L}| and |{b[0]} {y}/{L}|.", (S2 or (f"Break 1 whole: {xw} {x}/{L}. " if not add and x > L else "")) + f"The answer is [{ans}]."], "Work with the wholes and the parts.", f"{w} wholes and {n} parts.")
    return P(src, story or f"Find {A} {op} {B}.", ans + u, [T, MIXN(tot, L), NL(0, NM, None, labels=list(range(NM + 1)), jumps=[[round(av, 4), round(rv, 4), "+" + B]] if add else [[round(av, 4), round(rv, 4), "−" + B]], den=L)], what or f"{A} {op} {B}", S, "Work with the wholes, and work with the parts.", [f"Use {L} equal parts.", f"{'Add' if add else 'Subtract'} the wholes and the parts.", end],
             f"Works with tops and bottoms: writes {a[0] + b[0]} {a[1] + b[1]}/{a[2] + b[2]}." if add else "Takes the small part from the big part, and does not break a whole." if x > L else f"Forgets the parts: writes {w}.", ["Use paper strips for the wholes and the parts.", f"{'Put them together.' if add else 'Take away the second number.'} Exchange 1 whole for {L} parts when you need to."], ["Draw bars for the 2 numbers.", f"Cut every whole into {L} parts."], svg=two_bars(M(*a), M(*b)), work=ffr("{M}" + u),
             keep=EQS(f"{A} = {a[0]} {a[1] * L // a[2]}/{L}, {B} = {b[0]} {y}/{L}" if L != a[2] or L != b[2] else f"{A}, {B}", f"{a[0]} + {b[0]} = [{a[0] + b[0]}], {F(a[1] * L // a[2], L)} + {F(y, L)} = [{F(a[1] * L // a[2] + y, L)}]" if add else f"{a[0]} {a[1] * L // a[2]}/{L} = [{xw} {x}/{L}]" if x > L else f"{xw} − {b[0]} = [{w}], {F(x, L)} − {F(y, L)} = [{F(n, L)}]", f"{A} {op} {B} = [{ans}]"), ask="Are the parts the same size?")


def fracfrac(src, a, b, prompt, what, svg, unit="", areaw=False, wrong=None):
    n, d = a[0] * b[0], a[1] * b[1]; A, B = F(*a), F(*b); u = " " + unit if unit else ""; end = f"The {'area' if areaw else 'answer'} is {F(n, d)}{u}."
    return P(src, prompt, f"{F(n, d)}{u}", [{"k": "areamodel", "mode": "fraction", "a": A, "b": B}, FB(d, n) if d in (9, 20) else TBL(["The square", "Parts"], [["columns and rows", f"{a[1]} and {b[1]}"], ["parts in all", f"{d}@1"], ["shaded", f"{a[0]} × {b[0]} = {n}@1"], ["fraction", F(n, d) + "@2"]], [1, 2, 3], [f"The square has {a[1]} × {b[1]} = |{d}| parts. The shaded part is {a[0]} × {b[0]} = |{n}| parts.", f"The fraction is [{F(n, d)}]."], "All the parts are the same size.", f"{n} of {d} parts are shaded."), TBL(["Part", "Multiply"], [["top numbers", f"{a[0]} × {b[0]} = {n}@1"], ["bottom numbers", f"{a[1]} × {b[1]} = {d}@1"], ["answer", F(n, d) + "@2"]], [0, 2], [f"Multiply the tops and the bottoms: {a[0]} × {b[0]} = |{n}| and {a[1]} × {b[1]} = |{d}|.", f"{n} parts out of {d} is [{F(n, d)}]."], "The square has rows and columns.", f"{n} of {d} equal parts.")], what,
             [f"{'Area is length times width' if areaw else 'Multiply the 2 fractions'}: {A} × {B}.", f"Top: {a[0]} × {b[0]} = {n}. Bottom: {a[1]} × {b[1]} = {d}.", f"{A} × {B} = {F(n, d)}. {end}"], f"1 whole is cut into {d} equal parts. We take {n}.", ["Multiply the top numbers.", "Multiply the bottom numbers.", end], wrong or f"Adds the 2 fractions, or adds the tops and bottoms: writes {F(a[0] + b[0], a[1] + b[1])}.",
             [f"Fold paper into {a[1]} equal parts one way. Shade {a[0]}.", f"Fold it into {b[1]} equal parts the other way. Shade {b[0]}."], [f"Draw a square. Cut it into {a[1]} columns and {b[1]} rows.", "Shade the part that both fractions cover."], svg=svg, work=ffr("{F}" + u), keep=EQS(f"{A} × {B}", f"{a[0]} × {b[0]} = [{n}], {a[1]} × {b[1]} = [{d}]", f"{A} × {B} = [{F(n, d)}]"), ask="Do we add or multiply?")


def wholeunit(src, w, d, story=None, what=None, unit=""):
    r = w * d; f = F(1, d); u = " " + unit if unit else ""; end = f"The answer is {r}{u}."
    return P(src, story or f"Find {w} ÷ {f}.", f"{r}{u}", [FB(d, d, bars=w), EQUAL(w, d), TBL(["Wholes", "Parts"], [["1", f"{d}@1"], [str(w), f"{r}@2"]], [0, 1], [f"1 whole has |{d}| parts of {f}.", f"{w} wholes have {w} × {d} = [{r}] parts."], f"How many {f}s are in {w}?", f"{w} times {d} is {r}.")], what or f"how many {f}s are in {w}",
             [f"How many {f}s are in {w}?", f"1 whole has {d} parts.", f"{w} × {d} = {r}. So {w} ÷ {f} = {r}{u}."], "The parts are smaller than 1, so there are more parts than wholes.", [f"1 whole has {d} parts.", f"{w} × {d} = {r}.", end], f"Makes the number smaller: writes {F(w, d)}.", [f"Take {w} paper strips. Cut each one into {d} equal parts.", "Count the parts."], [f"Draw {w} bars. Cut each bar into {d} parts.", "Count the parts."],
             svg=whole_bars(w, d), work=fr("{B}" + u), keep=EQS(f"1 = {F(d, d)}", f"{w} × {d}", f"{w} ÷ {f} = [{r}]"), ask="How many parts are in 1 whole?")


def fracint(src, n, d, k, prompt, what, unit=""):
    """a fraction ÷ a whole number: share the parts, or cut every part."""
    f = F(n, d); easy = n % k == 0; N, Dd = (n // k, d) if easy else (n, d * k); u = " " + unit if unit else ""; end = f"The answer is {F(N, Dd)}{u}."
    S = [f"There are {n} shaded parts to share by {k}.", f"{n} parts ÷ {k} = {N} {'part' if N == 1 else 'parts'} each.", f"{f} ÷ {k} = {F(N, Dd)}{u}."] if easy else [f"Cut every {'part' if n > 1 else 'part'} into {k} smaller parts.", f"Now the whole has {d} × {k} = {Dd} parts.", f"{f} ÷ {k} = {F(N, Dd)}{u}."]
    return P(src, prompt, f"{F(N, Dd)}{u}", [FB(Dd, N), TBL(["Step", "Parts"], [["shaded parts", str(n)], [f"÷ {k}", f"{N}@1"], ["fraction", F(N, Dd) + "@2"]] if easy else [["parts in 1 whole", str(d)], [f"cut each into {k}", f"{Dd}@1"], ["1 share", F(N, Dd) + "@2"]], [0, 1, 2], [f"Share the {n} parts: {n} ÷ {k} = |{N}|.", f"The size of the parts stays the same: [{F(N, Dd)}]."] if easy else [f"Cut each part into {k}: {d} × {k} = |{Dd}| parts in 1 whole.", f"1 share is [{F(N, Dd)}] of the whole."], "All the shares are equal.", f"1 share is {F(N, Dd)}."),
             TBL(["Shares", "Part of the whole"], [["1 share", F(N, Dd) + "@1"], [f"{k} shares", (f"{F(N * k, Dd)}" + ("" if easy else f" = {f}")) + "@1"], ["answer", F(N, Dd) + "@2"]], [0, 1, 2], [f"Check 1 share of |{F(N, Dd)}|: {k} shares are {k} × {F(N, Dd)} = |{F(N * k, Dd)}|" + ("." if easy else f", and that is {f}."), f"It is right. 1 share is [{F(N, Dd)}]."], "All the shares together make the start fraction.", f"{k} shares make {f}.")], what, S, "All the shares are equal.", [f"Share {n} parts by {k}." if easy else f"Cut each part into {k}.", f"{n} ÷ {k} = {N}." if easy else f"{d} × {k} = {Dd}.", end], f"Multiplies: writes {F(n * k, d)}.",
             [f"Fold a strip into {d} equal parts. Shade {n}.", f"Share the shaded parts by {k}." if easy else f"Fold every part into {k}."], [f"Draw a bar with {d} parts. Shade {n}.", f"Ring {k} equal groups." if easy else f"Cut each part into {k}."], svg=share_bar(d, n, k, w=440) if easy else split_bar(d, n, k, pick=1, w=440), work=ffr("{F}" + u), keep=EQS(f"{n} parts, {k} shares" if easy else f"1 part = {k} small parts", f"{n} ÷ {k} = [{N}]" if easy else f"{d} × {k} = [{Dd}]", f"{f} ÷ {k} = [{F(N, Dd)}]"), ask="Can we share the parts, or do we cut them?")


def fdiv(src, a, b, prompt, what, unit=""):
    """a ÷ b is a/b."""
    u = " " + unit if unit else ""; m = MX(a, b); ans = f"{F(a, b)}{u}" if a < b else f"{F(a, b)} = {m}{u}"; end = f"The answer is {m}{u}."
    CHK = TBL(["Shares", "In all"], [["1 share", F(a, b) + "@1"], [f"{b} shares", f"{F(a * b, b)} = {a}@1"], ["answer", m + "@2"]], [0, 1, 2], [f"Check 1 share of |{F(a, b)}|: {b} shares are {b} × {F(a, b)} = {F(a * b, b)}, and that is |{a}|.", (f"It is right. 1 share is [{F(a, b)}]." if a < b else f"It is right. {F(a, b)} = [{m}].")], "All the shares together make the start number.", f"{b} shares make {a}.")
    q, r = divmod(a, b); WF = TBL(["Give", "Each share"], [["wholes first", f"{q}@1"], [f"cut the last {r}", F(r, b) + "@1"], ["1 share", m + "@2"]], [0, 2], [f"Give {q} whole to each share: |{q}|. {r} is left. Cut it into {b}: |{F(r, b)}| each.", f"1 share is {q} and {F(r, b)}: {F(a, b)} = [{m}]."], "Share the wholes first.", f"{q} and {F(r, b)} make {m}.")
    return P(src, prompt, ans, [*([FB(b, a), CHK] if a < b else [WF, CHK]), TBL(["Share", "Size"], [["1 whole ÷ " + str(b), F(1, b) + "@1"], [f"{a} wholes ÷ {b}", F(a, b) + "@2"]], [0, 1], [f"Cut 1 whole into {b} equal parts: each part is |{F(1, b)}|.", f"There are {a} wholes, so 1 share is {a} × {F(1, b)} = [{F(a, b)}]." + (f" That is {m}." if a > b else "")], f"{a} ÷ {b} is the fraction {F(a, b)}.", f"{a} parts of {F(1, b)} is {F(a, b)}.")], what,
             [f"Share equally, so divide: {a} ÷ {b}.", f"Cut every whole into {b} parts. 1 share gets {F(1, b)} from each whole.", f"{a} × {F(1, b)} = {F(a, b)}" + (f" = {m}{u}." if a > b else f"{u}.")], "The top number is shared by the bottom number.", [f"Cut each whole into {b} parts.", f"Take 1 part from each whole.", end], f"Turns the fraction over: writes {F(b, a)}.", [f"Take {a} paper strips. Cut each one into {b} equal parts.", f"Share the parts into {b} groups."], [f"Draw {a} bars with {b} parts.", "Shade 1 part in each bar. Count the shaded parts."],
             svg=whole_bars(a, b), work=ffr("{F}" + u) if a < b else ffr("{F} = {M}" + u), keep=EQS(f"{a} ÷ {b}", f"1 ÷ {b} = [{F(1, b)}]", f"{a} ÷ {b} = [{F(a, b)}]" + (f" = [{m}]" if a > b else "")), ask="What do we share, and by how many?")


def amount(src, t, n, d, prompt, what, unit="", end=None):
    e = t // d; r = e * n; f = F(n, d); u = " " + unit if unit else ""; end = end or f"The answer is {r}{u}."; assert e * d == t
    KB = lambda v: {"k": "bar", "rows": [{"parts": [[e, v, "b" if i < n else "n"] for i in range(d)], "top": str(t)}]}
    return P(src, prompt, f"{r}{u}", [{"k": "barmodel", "mode": "equal", "groups": n, "each": e, "total": "?", "answer": r}, TBL(["Parts", "Amount"], [[F(d, d), str(t)], [F(1, d), f"{e}@1"], [f, f"{r}@2"]], [0, 1, 2], [f"1 part: {t} ÷ {d} = |{e}|.", f"{n} parts: {e} × {n} = [{r}]."], f"The whole is {d} equal parts.", f"{n} parts of {e} is {r}."), TBL(["Parts", "Count"], [[F(i + 1, d), f"{e * (i + 1)}" + ("@2" if i + 1 == n else "@1")] for i in range(n)], [0, n - 1], [f"1 part is {t} ÷ {d} = {e}. Count in {e}s: " + ", ".join(f"|{e * (i + 1)}|" for i in range(n - 1)) + ".", f"{n} parts: [{r}]."], f"Every part is {e}.", f"{n} parts of {e} is {r}.")], what,
             [f"The whole is {t}. It has {d} equal parts.", f"1 part: {t} ÷ {d} = {e}.", f"{n} parts: {e} × {n} = {r}. {end}"], "The bottom number tells us how many parts. The top number tells us how many to take.", [f"{t} ÷ {d} = {e}.", f"{e} × {n} = {r}.", end], f"Stops at 1 part: writes {e}.", [f"Take {t} counters. Share them into {d} equal groups.", f"Count {n} groups."], [f"Draw a bar with {d} equal parts. Write {t} on top.", f"Shade {n} parts."],
             svg=amount_bar(t, d, n, W=440).replace('viewBox="0 0 456 128" width="456" height="128"', 'viewBox="0 -8 456 136" width="456" height="136"'), work=fr("{B}" + u), keep=[KB("?"), KB(str(e)), with_eq(KB(str(e)), f"{e} × {n} = [{r}]")], ask="How many equal parts are there?")


# ------------------------------------------------------------ volume, measures, coordinates, graphs
def boxvol(src, l, w, h, prompt, what, end, s=30, unit="cubic cm"):
    v = l * w * h; b = l * w; K = lambda **k: BOX(l, w, h, [f"{l} cm", f"{w} cm", f"{h} cm"], **k)
    return P(src, prompt, f"{v} {unit}", [VOL(l, w, h), BAR([b] * h, "?", answer=v), TBL(["Layers", "Cubes"], [["1 layer", f"{b}@1"], [f"{h} layers", f"{v}@2"]], [0, 1], [f"1 layer: {l} × {w} = |{b}| cubes.", f"{h} layers: {b} × {h} = [{v}] cubes."], "Every layer has the same number of cubes.", f"{h} layers of {b} is {v}.")], what, [f"1 layer: {l} × {w} = {b} cubes.", f"There are {h} layers.", f"{b} × {h} = {v}. {end}"],
             "Volume is the number of 1 cm cubes inside.", [f"1 layer is {b} cubes.", f"{h} layers of {b}.", end], f"Adds the 3 numbers: {l} + {w} + {h} = {l + w + h}.", [f"Build 1 layer with cubes: {w} rows of {l}.", f"Make {h} layers. Count."], ["Draw the box. Write the 3 lengths.", "Find 1 layer. Multiply by the height."], svg=box(l, w, h, s=s), work=fr("{B} " + unit), keep=[K(cubes=True, fill=1), K(cubes=True, fill=h), with_eq(K(cubes=True, fill=h), f"{b} × {h} = [{v}]")], ask="Around, inside, or how many cubes fit?")


def compo(src, A, B, svg, prompt, end):
    va, vb = [x * y * z for x, y, z in (A, B)]; v = va + vb; m = lambda t: " × ".join(map(str, t))
    return P(src, prompt, f"{v} cubic cm", [TBL(["Part", "Volume"], [["A", f"{va}@1"], ["B", f"{vb}@1"], ["A + B", f"{v}@2"]], [0, 2], [f"A: {m(A)} = |{va}|. B: {m(B)} = |{vb}|.", f"Add the 2 parts: {va} + {vb} = [{v}]."], "Split the solid into 2 prisms.", f"{va} and {vb} make {v}."), BAR([va, vb], "?", answer=v), NL(0, v, None, labels=[0, va, v], jumps=[[0, va, f"+{va}"], [va, v, f"+{vb}"]])], "the volume of the solid", [f"The solid is 2 prisms. A: {m(A)} = {va}.", f"B: {m(B)} = {vb}.", f"{va} + {vb} = {v}. {end}"],
             "The 2 parts do not overlap, so we add them.", [f"A is {va} cubic cm.", f"B is {vb} cubic cm.", end], f"Finds only 1 part: writes {va}.", ["Build prism A and prism B with cubes.", "Put them together. Count all the cubes."], ["Draw a line between the 2 prisms.", "Find each volume. Add."], svg=svg, work=fr("{B} cubic cm"), keep=EQS(f"A: {m(A)} = [{va}]", f"B: {m(B)} = [{vb}]", f"{va} + {vb} = [{v}]"), ask="How many prisms do you see?")


def cubes(src, layers, svg, prompt="Each cube is 1 cubic cm. Find the volume.", hidden=False):
    """layers: how many cubes in each layer, from the bottom, with how it is counted: [(3 rows, 4 in a row)]"""
    n = [a * b for a, b in layers]; v = sum(n); same = len(set(n)) == 1; k = len(n); end = f"The volume is {v} cubic cm."; names = ["bottom", "middle", "top"] if k == 3 else ["bottom", "top"]
    S = [f"1 layer: {layers[0][0]} rows of {layers[0][1]} is {n[0]} cubes.", f"There are {k} layers.", f"{n[0]} × {k} = {v}. {end}"] if same else ["Count each layer. " + f"The bottom layer: {layers[0][0]} rows of {layers[0][1]} is {n[0]}.", f"The other layers have {' and '.join(map(str, n[1:]))} cubes.", f"{' + '.join(map(str, n))} = {v}. {end}"]
    return P(src, prompt, f"{v} cubic cm", [VOL(layers[0][1], layers[0][0], k) if same else NL(0, v, None, labels=[0] + [sum(n[:i + 1]) for i in range(k)], jumps=[[sum(n[:i]), sum(n[:i + 1]), f"+{n[i]}"] for i in range(k)]), BAR(n, "?", answer=v), TBL(["Layer", "Cubes"], [[names[i], f"{n[i]}@1"] for i in range(k)] + [["all", f"{v}@2"]], [0, k], ["Count the cubes in each layer: " + ", ".join(f"|{x}|" for x in n) + ".", f"Add the layers: {' + '.join(map(str, n))} = [{v}]."], "The cubes we cannot see count too.", f"{' and '.join(map(str, n))} make {v}.")], "how many cubes are in the solid", S,
             "The volume is the number of cubes, also the hidden ones.", ["Count 1 layer.", "Add all the layers.", end], "Counts only the cubes we can see.", ["Build the solid with cubes.", "Take off 1 layer at a time. Count."], ["Draw each layer from the top.", "Write the number of cubes in each layer."], svg=svg, work=fr("{B} cubic cm"), keep=EQS(f"1 layer = [{n[0]}]" if same else f"bottom layer = [{n[0]}]", f"{k} layers" if same else " and ".join(names[1:]) + f" = [{' + '.join(map(str, n[1:]))}]", (f"{n[0]} × {k}" if same else " + ".join(map(str, n))) + f" = [{v}]"), ask="Which cubes can we not see?")


def conv(src, v, a, b, k, big, prompt, what, svg, note, pairk=None):
    """v of unit a into unit b. big: a is the bigger unit, so multiply by k. note: the fact."""
    V = D(v.replace(",", "")); r = V * k if big else V / k; R = f"{r.normalize():,f}"; o = "×" if big else "÷"; end = f"{v} {a} is {R} {b}."
    r1 = r // 10 * 10 if r == int(r) else r // 1
    third = {"k": "pvslide", "n": float(V), "op": "x", "by": k} if big and V != int(V) else COL("x", int(V), k) if big else {"k": "barmodel", "mode": "group", "total": int(V), "each": k, "groups": "?", "answer": float(r)} if r == int(r) else {"k": "pvslide", "n": float(V), "op": "÷", "by": k}
    return P(src, prompt, f"{R} {b}", [TBL([a, b], ([["1", c(k)], [v, R + "@2"]] if big else [[c(k), "1"], [v, R + "@2"]]), [0, 1], [f"{note} So we {'multiply' if big else 'divide'} by {c(k)}.", f"{v} {o} {c(k)} = [{R}]."], "A small unit needs more of them.", end), third, {"k": "convert", "from": a if big else b, "to": b if big else a, "factor": k, "rows": [1, float(V if big else r)]} if big else TBL([b, a], [["1", c(k)], [s_(r1), f"{c(int(r1 * k))}@1"], [s_(r - r1), f"{s_((r - r1) * k)}@1"], [R, v + "@2"]], [1, 2, 3], [f"{s_(r1)} {b} is |{c(int(r1 * k))}| {a}. {s_(r - r1)} {b} is |{s_((r - r1) * k)}| {a}.", f"Together that is {v} {a}, so the answer is [{R}] {b}."], note, end)], what,
             [note, f"{'Big unit to small unit, so multiply' if big else 'Small unit to big unit, so divide'}: {v} {o} {c(k)}.", f"{v} {o} {c(k)} = {R}. {end}"], "The smaller the unit, the more we need.", [note, f"{'Multiply' if big else 'Divide'} by {c(k)}.", end], f"{'Divides' if big else 'Multiplies'}: writes {(V / k if big else V * k).normalize():,f}." if (V / k if big else V * k) * 1000 % 1 == 0 else "Divides, not multiplies.",
             [f"Look at 1 {a} and 1 {b} on a real {'ruler or tape' if a not in ('g', 'kg') else 'scale'}.", "Which one is bigger?"], [f"Draw a table for {a} and {b}.", f"Write {note[:-1]} first."], svg=svg, work=fr("{B} " + b), keep=EQS(note[:-1].replace(" is ", " = "), f"{v} {o} {c(k)}", f"{v} {o} {c(k)} = [{R}]"), ask="Which unit is bigger?")


GRID = lambda pts, polys=(), n=10: {"k": "grid", "x": [0, n], "y": [0, n], "pts": pts, "polys": list(polys)}


def coord(src, prompt, a, goal, S, say, wrong, pts, show, tools, work, polys=(), kpts=None, why="Go across first. Then go up.", ask="Do we go across or up first?"):
    k = lambda q: GRID(q, [{"p": [list(x) for x in polys[0][0]], "c": "b"}] if polys else [])
    return P(src, prompt, a, tools, goal, S, why, say, wrong, ["Make a grid on the floor with tape.", "Start at 0. Walk across, then up."], ["Draw the 2 axes.", "Draw the path: across, then up."], svg=grid_plus(10, 10, cell=30, pts=pts, polys=polys), work=work, keep=[k(q) for q in kpts], ask=ask)


def CG(pts): return {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [list(p) for p in pts], "plot": False}


def linegr(src, xs, ys, top, st, xl, yl, title, prompt, a, goal, S, say, wrong, read, tools, unit):
    KG = lambda r, h=(): {"k": "chart", "as": "line", "cats": xs, "vals": ys, "max": top, "step": st, "xl": xl, "yl": yl, "read": list(r), "hl": list(h)}
    return P(src, prompt, a, tools, goal, S, "Go up to the line. Then go across to the scale.", say, wrong, ["Put a ruler on the graph, from the bottom up to the line.", "Turn it flat. Read the number at the side."], ["Draw a line up from the time.", "Draw a line across to the scale."], svg=lgraph(xs, [(ys, "#d62828")], top, st, xl, yl, title=title, ph=190, fs=26, cw=76), work=fr("{B} " + unit), keep=read(KG), ask="What do the 2 axes show?")


# ------------------------------------------------------------ the 9 days
def d1():
    A, X, An, V = "Add and subtract decimals", "Multiply a 3-digit number by a 2-digit number", "Add and subtract any two fractions", "Volume of a rectangular prism"
    return [decas(A, "+", "14.6", "3.75"), mul2(X, 213, 34, n=5), anyfrac(An, "+", (1, 4), (3, 5)), boxvol(V, 6, 4, 5, "Find the volume.", "the volume of the box", "The volume is 120 cubic cm."),
            anyfrac(An, "−", (4, 5), (1, 2), "Mona has 4/5 of a liter of juice. She drinks 1/2 of a liter. How much is left?", "how much juice is left", "liter"),
            boxvol(V, 9, 4, 3, "A box is 9 cm long, 4 cm wide and 3 cm tall. How many 1 cm cubes fill it?", "how many cubes fill the box", "108 cubes fill the box.", s=26, unit="cubes"),
            decas(A, "−", "8.2", "3.45", "A rope is 8.2 m long. Ali cuts off 3.45 m. How much rope is left?", "how much rope is left", "m", "4.75 m is left."),
            mul2(X, 126, 45, "A school buys 45 boxes of pencils. Each box has 126 pencils. How many pencils is that?", "how many pencils there are", "pencils", "There are 5,670 pencils.")]


def d2():
    L, R, X, Q = "Long division with remainders", "Round decimals", "Multiply fractions by fractions", "The first quadrant"
    pA, pB = [(3, 7, "A")], [(5, 8, "A"), (8, 5, "B"), (8, 3, "C"), (5, 3, "D")]
    return [longdiv(L, 587, 23), rounddec(R, "4.736", 2), fracfrac(X, (3, 4), (3, 5), "Use the grid. Find 3/4 × 3/5.", "3/4 × 3/5", area_rect("3/4", "3/5")),
            coord(Q, "Write the coordinates of A.", "(3, 7)", "the coordinates of A", ["Start at 0. Go across to A: 3.", "Go up to A: 7.", "Write across first: (3, 7)."], ["Go across: 3.", "Go up: 7.", "A is at (3, 7)."], "Writes (7, 3): goes up first.", pA, None,
                  [CG(pA), TBL(["Axis", "Number"], [["x: across", "3@1"], ["y: up", "7@1"], ["A", "(3, 7)@2"]], [0, 2], ["Go across |3|. Go up |7|.", "Write across first, then up: [(3, 7)]."], "x comes before y.", "A is at (3, 7)."), TBL(["Step", "Where"], [["start", "(0, 0)"], ["3 across", "(3, 0)@1"], ["7 up", "(3, 7)@2"]], [0, 1, 2], ["Go 3 across: you are at |(3, 0)|.", "Go 7 up: you are at [(3, 7)]."], "Start at 0.", "A is at (3, 7).")], fr("A ( {B} , {B} )"), kpts=[[[3, 0, "3", "r"]], [[3, 7, "A"]], [[3, 7, "A (3, 7)"]]]),
            rounddec(R, "3.28", 1, "A toy car goes 3.28 m. Round to the nearest tenth of a meter.", "3.28 rounded to the nearest tenth", "m"),
            coord(Q, "Start at 0. Go 8 across and 5 up. Which letter do you find?", "B", "the letter at (8, 5)", ["Start at 0. Go 8 across.", "Go 5 up.", "The letter at (8, 5) is B."], ["Go 8 across.", "Go 5 up.", "The letter is B."], "Finds A: goes up 8 and across 5.", pB, None,
                  [TBL(["Point", "Letter"], [["(5, 8)", "A"], ["(8, 5)", "B@2"], ["(8, 3)", "C"], ["(5, 3)", "D"]], [1], ["Write the point: 8 across and 5 up is (8, 5).", "Find (8, 5) on the grid. The letter is [B]."], "Write across first, then up.", "The letter is B."), TBL(["Letter", "Across", "Up"], [["A", "5", "8"], ["B", "8", "5"], ["C", "8", "3"], ["D", "5", "3"]], [1], ["8 across: B and C.", "5 up: only [B]. The letter is [B]."], "Check both numbers.", "B is 8 across and 5 up."), TBL(["Step", "Where"], [["8 across", "B or C@1"], ["5 up", "B@2"]], [0, 1], ["Go 8 across: |B or C| is above 8.", "Go 5 up: the letter is [B]."], "Go across first.", "The letter is B.")], fr("{B}"), kpts=[[[8, 0, "8", "r"]], [[8, 0, "", "r"], [8, 5, "", "r"]], [[8, 5, "B", "r"]]]),
            longdiv(L, 450, 32, story="450 students go on a trip. 1 bus holds 32 students. How many buses are needed?", what="how many buses are needed", unit="buses", end="They need 15 buses.", up=True, one="bus"),
            fracfrac(X, (2, 5), (2, 3), "2/5 of a garden is for vegetables. 2/3 of that part is for carrots. What part of the garden is for carrots?", "the part of the garden for carrots", area_rect("2/5", "2/3"), wrong="Adds the 2 fractions. “2/3 of 2/5” means multiply.")]


def d3():
    O, X, A, C = "Order of operations", "Multiply decimals by decimals", "Add mixed numbers", "Convert metric measures"
    return [order_ops(O, "24 ÷ 4 + 2 × 5", ["24 ÷ 4 + 2 × 5", "6 + 10", "16"], ["Do × and ÷ first: 24 ÷ 4 = 6 and 2 × 5 = 10.", "Now add: 6 + 10 = 16. The answer is 16."], 16, "Works from left to right only: 6 + 2 = 8, then 8 × 5 = 40.",
                      [TBL(["Step", "Number"], [["24 ÷ 4", "6@1"], ["2 × 5", "10@1"], ["add", "16@2"]], [0, 2], ["Do × and ÷ first: 24 ÷ 4 = |6| and 2 × 5 = |10|.", "Then add: 6 + 10 = [16]."], "× and ÷ come before + and −.", "6 and 10 make 16."), BAR([6, 10], "?", answer=16), NL(0, 16, None, labels=[0, 6, 16], jumps=[[0, 6, "+6"], [6, 16, "+10"]])]),
            muldec(X, "0.6", "0.7", grid5(cols=6, rows=7, top_lab="0.6", side_lab="0.7", cell=20).replace('y="28.0"', 'y="21"')), mixedas(A, "+", (1, 1, 2), (2, 3, 8)),
            conv(C, "3.6", "km", "m", 1000, True, "Convert 3.6 kilometers to meters.", "3.6 kilometers in meters", ladder(["km", "m"], [1000]), "1 km is 1,000 m."),
            mixedas(A, "+", (2, 3, 4), (1, 1, 2), "Huda walks 2 3/4 km. Then she walks 1 1/2 km. How far does she walk in all?", "how far Huda walks in all", "km"),
            conv(C, "4,500", "g", "kg", 1000, False, "A bag of rice has a mass of 4,500 grams. How many kilograms is that?", "4,500 grams in kilograms", ladder(["kg", "g"], [1000]), "1,000 g is 1 kg."),
            order_ops(O, "25 + 3 × 12", ["25 + 3 × 12", "25 + 36", "61"], ["3 books cost 3 × 12. The bag costs 25: 25 + 3 × 12.", "Do × first: 3 × 12 = 36.", "Then add: 25 + 36 = 61. They cost QR 61."], 61, "Adds first: 25 + 3 = 28, then 28 × 12 = 336.",
                      [TBL(["Step", "Cost"], [["3 books", "36@1"], ["1 bag", "25"], ["in all", "61@2"]], [0, 2], ["3 books: 3 × 12 = |36|.", "Add the bag: 25 + 36 = [61]."], "Multiply first. Then add.", "36 and 25 make 61."), BAR([25, 12, 12, 12], "?", answer=61), NL(0, 61, None, labels=[0, 25, 61], jumps=[[0, 25, "+25"], [25, 61, "+36"]])],
                      "Omar buys 1 bag for QR 25 and 3 books for QR 12 each. How much does he pay?", "QR", "They cost QR 61.", bar([(25, "25"), (12, "12"), (12, "12"), (12, "12")], whole="?", w=440, h=62)),
            muldec(X, "2.3", "1.4", rect(23, 14, "2.3 m", "1.4 m", unit=13), "A mat is 2.3 m long and 1.4 m wide. Find the area.", "the area of the mat", "square m", "area")]


def d4():
    X, C, W, Mn = "Multiply up to a 4-digit number by a 2-digit number", "Order and compare any decimals with up to 3 decimal places", "Divide a whole number by a unit fraction", "The mean"
    return [mul2(X, 2316, 24, n=5), cmpdec(C, "4.305", "4.35", "Look at the hundredths: 0 is less than 5.", "Writes >: thinks 305 is more than 35."), wholeunit(W, 4, 5), mean(Mn, [8, 3, 10], "Find the mean of 8, 3 and 10.", "the mean of 8, 3 and 10", "The mean is 7.", svg=towers([8, 3, 10], s=22)),
            order3(C, ["0.9", "0.85", "0.805"], "3 bags have a mass of 0.9 kg, 0.85 kg and 0.805 kg. Write them in order. Start with the smallest.", "kg", "the order from smallest to greatest"),
            mean(Mn, [12, 9, 18, 17], "Ali reads 12, 9, 18 and 17 pages in 4 days. Find the mean number of pages.", "the mean number of pages", "The mean is 14 pages.", "pages", svg=conv_table(["day", "pages"], [[1, 12], [2, 9], [3, 18], [4, 17]], hw=110, cw=76, rh=54, fs=28)),
            mul2(X, 1425, 32, "A factory makes 1,425 toys each day. How many toys does it make in 32 days?", "how many toys it makes", "toys", "It makes 45,600 toys.", n=5),
            wholeunit(W, 3, 6, "A rope is 3 m long. Sara cuts it into pieces of 1/6 m. How many pieces are there?", "how many pieces there are", "pieces")]


def d5():
    L, X, V, E = "Introduction to long division", "Multiply fractions by integers", "Volume of composite solids", "Evaluate expressions with parentheses, brackets and braces"
    return [longdiv(L, 672, 21), fmul(X, 3, 5, 4), compo(V, (3, 2, 5), (4, 2, 2), L_solid((3, 2, 5), (4, 2, 2))[0], "Find the volume of the solid.", "The volume is 46 cubic cm."),
            order_ops(E, "4 × [9 − (2 + 3)]", ["4 × [9 − (2 + 3)]", "4 × [9 − 5]", "4 × 4", "16"], ["Inside first: 2 + 3 = 5.", "Then the brackets: 9 − 5 = 4.", "Then multiply: 4 × 4 = 16. The answer is 16."], 16, "Works from left to right: 4 × 9 = 36, then 36 − 2 + 3 = 37.",
                      [TBL(["Layer", "Value"], [["( )", "5@1"], ["[ ]", "4@1"], ["answer", "16@2"]], [0, 2], ["Work from the inside: 2 + 3 = |5|. Then 9 − 5 = |4|.", "Multiply: 4 × 4 = [16]."], "The inside comes first.", "4 times 4 is 16."), ARR(4, 4, showTotal=True), EQUAL(4, 4)], layers=["2 + 3 = [5]", "9 − 5 = [4]", "4 × 4 = [16]"]),
            compo(V, (6, 3, 2), (3, 3, 1), stack_solid((6, 3, 2), (3, 3, 1))[0], "Fatima makes a step from 2 blocks. Find the volume of the step.", "The volume is 45 cubic cm."),
            order_ops(E, "50 − [(7 + 5) × 3]", ["50 − [(7 + 5) × 3]", "50 − [12 × 3]", "50 − 36", "14"], ["Inside first: 7 + 5 = 12.", "Then the brackets: 12 × 3 = 36.", "Then subtract: 50 − 36 = 14. The answer is 14."], 14, "Works from left to right: 50 − 7 = 43 comes first.",
                      [TBL(["Layer", "Value"], [["( )", "12@1"], ["[ ]", "36@1"], ["answer", "14@2"]], [0, 2], ["Work from the inside: 7 + 5 = |12|. Then 12 × 3 = |36|.", "Subtract: 50 − 36 = [14]."], "The inside comes first.", "36 and 14 make 50."), BAR([36, "?"], 50, answer=14), NL(0, 50, None, labels=[0, 14, 50], jumps=[[50, 14, "−36"]])], layers=["7 + 5 = [12]", "12 × 3 = [36]", "50 − 36 = [14]"]),
            fmul(X, 7, 10, 3, "1 bottle holds 7/10 of a liter. How many liters do 3 bottles hold?", "how many liters 3 bottles hold", "liters"),
            longdiv(L, 525, 15, story="525 chairs are in 15 equal rows. How many chairs are in each row?", what="how many chairs are in each row", unit="chairs", end="There are 35 chairs in each row.")]


def d6():
    X, S, C, V = "Divide decimals by integers", "Subtract mixed numbers", "Read and plot coordinates", "Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left"
    R3, R4 = [(2, 3, "A"), (9, 3, "B"), (2, 8, "C")], [[2, 3], [9, 3], [9, 8], [2, 8]]; sc = [(2, 5, "S")]
    return [divdec(X, "8.52", 4), mixedas(S, "−", (4, 7, 8), (2, 1, 4)),
            coord(C, "A, B and C are 3 corners of a rectangle. Write the coordinates of the 4th corner, D.", "(9, 8)", "the coordinates of D", ["D is above B, so go 9 across.", "D is level with C, so go 8 up.", "Write across first: (9, 8)."], ["Go across like B: 9.", "Go up like C: 8.", "D is at (9, 8)."], "Writes (8, 9): goes up first.", R3, None,
                  [TBL(["Corner", "Across", "Up"], [["A", "2", "3"], ["B", "9", "3"], ["C", "2", "8"], ["D", "9@1", "8@1"]], [1, 2, 3], ["D is above B: across |9|. D is level with C: up |8|.", "Write across first, then up: [(9, 8)]."], "A rectangle has 2 pairs of equal sides.", "D is at (9, 8)."), TBL(["Side", "Length"], [["A to B", "7 across@1"], ["C to D", "7 across@1"], ["D", "(9, 8)@2"]], [1, 2], ["From A to B is 9 − 2 = |7| across. From C to D is |7| too.", "Start at C (2, 8). Go 7 across: 2 + 7 = 9. D is at [(9, 8)]."], "Opposite sides of a rectangle are equal.", "D is at (9, 8)."), TBL(["Step", "Where"], [["start", "(0, 0)"], ["9 across, like B", "(9, 0)@1"], ["8 up, like C", "(9, 8)@2"]], [0, 1, 2], ["Go 9 across, like B: |(9, 0)|.", "Go 8 up, like C: [(9, 8)]."], "Go across first. Then go up.", "D is at (9, 8).")],
                  fr("D ( {B} , {B} )"), kpts=[[[2, 3, "A"], [9, 3, "B"], [2, 8, "C"]], [[2, 3, "A"], [9, 3, "B"], [2, 8, "C"], [9, 8, "D"]], [[2, 3, "A"], [9, 3, "B"], [2, 8, "C"], [9, 8, "D (9, 8)"]]]),
            digitval(V, "6,283", "4,617", ["Th", "H", "T", "O"], 6, "6,000", "600", "Look at the 6 in each number. How many times as much is the 6 in A worth?", "10 times"),
            coord(C, "S is a school. A shop is 4 right and 3 up from the school. Write the coordinates of the shop.", "(6, 8)", "the coordinates of the shop", ["The school is at (2, 5).", "4 right: 2 + 4 = 6. 3 up: 5 + 3 = 8.", "The shop is at (6, 8)."], ["Start at (2, 5).", "4 right. 3 up.", "The shop is at (6, 8)."], "Starts at 0, not at the school: writes (4, 3).", sc, None,
                  [TBL(["Place", "Across", "Up"], [["school", "2", "5"], ["move", "+ 4", "+ 3"], ["shop", "6@1", "8@1"]], [0, 1, 2], ["Across: 2 + 4 = |6|. Up: 5 + 3 = |8|.", "Write across first: [(6, 8)]."], "Right changes the first number. Up changes the second.", "The shop is at (6, 8)."), TBL(["Number", "Add"], [["x: across", "2 + 4 = 6@1"], ["y: up", "5 + 3 = 8@1"], ["shop", "(6, 8)@2"]], [0, 1, 2], ["Right changes x: 2 + 4 = |6|. Up changes y: 5 + 3 = |8|.", "Write x first: [(6, 8)]."], "x is across. y is up.", "The shop is at (6, 8)."), TBL(["Step", "Where"], [["start", "(2, 5)"], ["4 right", "(6, 5)@1"], ["3 up", "(6, 8)@2"]], [0, 1, 2], ["Go 4 right from the school: |(6, 5)|.", "Go 3 up: [(6, 8)]."], "Start at the school, not at 0.", "The shop is at (6, 8).")],
                  fr("( {B} , {B} )"), kpts=[[[2, 5, "S (2, 5)"]], [[2, 5, "S"], [6, 5, "", "o"], [6, 8, "", "r"]], [[2, 5, "S"], [6, 8, "(6, 8)", "r"]]], why="Right changes the first number. Up changes the second number.", ask="Where do we start?"),
            digitval(V, "0.25", "2.5", ("O", "t", "h"), 2, "0.2", "2", "Look at the 2 in each number. The 2 in 0.25 is worth what fraction of the 2 in 2.5?", "1/10 of 2"),
            divdec(X, "9.5", 5, "A 9.5 m rope is cut into 5 equal pieces. How long is each piece?", "how long each piece is", "m", "Each piece is 1.9 m."),
            mixedas(S, "−", (3, 1, 4), (1, 1, 2), "A bag has 3 1/4 kg of rice. Noor uses 1 1/2 kg. How much rice is left?", "how much rice is left", "kg")]


def d7():
    M_, A, V, S = "Solve problems with multiplication", "Fraction of an amount", "Volume - counting cubes", "Subtract decimals with the same number of decimal places"
    return [adjust(M_, 64, 100, "Find 64 × 99. Use 64 × 100.", "64 × 99"), amount(A, 45, 3, 5, "Find 3/5 of 45.", "3/5 of 45"), cubes(V, [(3, 4)] * 3, cuboid(4, 3, 3, s=30)), decas(S, "−", "9.34", "4.58"),
            cubes(V, [(2, 5), (2, 2)], solid((0, 0, 0, 5, 2, 1), (0, 0, 1, 2, 2, 2), s=36), "Omar builds this with 1 cm cubes. Some cubes are hidden. Find the volume."),
            decas(S, "−", "12.5", "7.8", "Sara runs 12.5 km. Huda runs 7.8 km. How much farther does Sara run?", "how much farther Sara runs", "km", "Sara runs 4.7 km farther.", why="How much farther means subtract"),
            adjust(M_, 35, 30, "29 children each buy 1 ticket. A ticket costs QR 35. How much do they pay in all? Use 35 × 30.", "how much the children pay", "QR", "They pay QR 1,015."),
            amount(A, 72, 5, 8, "A school bus has 72 students. 5/8 of them are girls. How many girls are on the bus?", "how many girls are on the bus", "girls", "There are 45 girls.")]


def d8():
    X, A, C, G = "Divide by a 2-digit number with an area model", "Find the area of a rectangle with fractional side lengths", "Convert customary units of length (inches, feet, yards, miles)", "Line graphs"
    hrs = ["0", "1", "2", "3", "4", "5"]; km, wk = [0, 20, 60, 60, 80, 100], [0, 4, 12, 16, 20, 24]
    return [areadiv(X, 782, 34), fracfrac(A, (3, 4), (5, 7), "The square is 1 m by 1 m. Find the shaded area.", "the shaded area", area_rect("3/4", "5/7"), "square m", True), conv(C, "7", "feet", "inches", 12, True, "Convert 7 feet to inches.", "7 feet in inches", conv_table(["feet", "inches"], [[1, 12], [7, None]]), "1 foot is 12 inches."),
            linegr(G, hrs, km, 100, 20, "Time (hours)", "Distance (km)", "A car trip", "How far does the car go in 4 hours?", "80 km", "how far the car goes in 4 hours", ["Find 4 hours at the bottom.", "Go up to the line.", "Go across to the scale: 80. The car goes 80 km."], ["Find 4 hours.", "Go up. Then go across.", "The car goes 80 km."], "Reads the wrong hour: writes 60.", lambda K: [K([]), K([], [4]), K([4], [4])],
                   [TBL(["Hours", "km"], [["2", "60"], ["3", "60"], ["4", "80@1"], ["5", "100"]], [2], ["Go up from 4 hours to the line. Go across: [80]. The car goes 80 km."], "The point tells us 2 numbers.", "4 hours goes with 80 km."), TBL(["Step", "Read"], [["across", "4 hours"], ["up", "the point@1"], ["the scale", "80 km@2"]], [0, 1, 2], ["Find 4 hours. Go up to |the point|.", "Go across to the scale. It is 1 line above 60: [80] km."], "1 line on the scale is 20 km.", "The car goes 80 km."), NL(0, 100, 20, labels="all", marks=[80])], "km"),
            fracfrac(A, (5, 6), (1, 2), "A mat is 5/6 m long and 1/2 m wide. Find its area.", "the area of the mat", rect_sides("5/6 m", "1/2 m", W=260, H=156), "square m", True, wrong="Adds the sides: finds the way around the mat, not the area."),
            linegr(G, ["1", "2", "3", "4", "5", "6"], wk, 24, 4, "Time (weeks)", "Height (cm)", "A plant", "How much does the plant grow from week 2 to week 5?", "16 cm", "how much the plant grows from week 2 to week 5", ["Read week 2: 4 cm. Read week 5: 20 cm.", "How much it grows means subtract.", "20 − 4 = 16. The plant grows 16 cm."], ["Week 2 is 4 cm.", "Week 5 is 20 cm.", "The plant grows 16 cm."], "Reads only week 5: writes 20.", lambda K: [K([1, 4], [1, 4]), K([1, 4], [1, 4]), [K([1, 4], [1, 4]), {"k": "eq", "rows": ["20 − 4 = [16]"]}]],
                   [TBL(["Week", "Height"], [["2", "4 cm@1"], ["5", "20 cm@1"], ["it grows", "16 cm@2"]], [0, 1, 2], ["Read the graph: week 2 is |4 cm| and week 5 is |20 cm|.", "Subtract: 20 − 4 = [16]. The plant grows 16 cm."], "Subtract to find the change.", "From 4 to 20 is 16."), BAR([4, "?"], 20, answer=16), NL(0, 20, 1, labels=[0, 4, 20], jumps=[[4, 20, "+16"]])], "cm"),
            conv(C, "108", "feet", "yards", 3, False, "A hall is 108 feet long. How many yards is that?", "108 feet in yards", conv_table(["feet", "yards"], [[3, 1], [108, None]]), "3 feet is 1 yard."),
            areadiv(X, 648, 27, "A farm packs 648 eggs in 27 equal trays. How many eggs are in each tray?", "how many eggs are in each tray", "eggs", "There are 24 eggs in each tray.")]


def d9():
    X, I, W, Q = "Solve problems with division", "Divide a fraction by an integer", "Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern", "Fractions as division"
    return [partdiv(X, 864, 6, (600, 264)), fracint(I, 6, 7, 3, "Share the shaded parts into 3 equal groups. Find 6/7 ÷ 3.", "6/7 ÷ 3"), power(W, "4.7", 2), fdiv(Q, 2, 5, "2 cakes are shared equally by 5 children. What fraction of a cake does each child get?", "what 1 child gets", "cake"),
            fracint(I, 1, 3, 5, "1/3 of a pizza is shared equally by 5 children. What fraction of the pizza does each child get?", "what 1 child gets"), power(W, "3,600", 3, True),
            fdiv(Q, 3, 2, "3 m of ribbon is cut into 2 equal pieces. How long is each piece? Write a mixed number.", "how long each piece is", "m"),
            longdiv(X, 310, 12, story="A shop has 310 dates. 1 bag holds 12 dates. How many full bags can it make?", what="how many full bags the shop can make", unit="bags", end="It can make 25 full bags.", up=False, one="bag")]


# the Tier 2-3 line of each old lesson: an easier way in, for its problem in 1 to 4 and its problem in 5 to 8
TIER = {
    "Add and subtract decimals": ("Give the first step: write 3.75 under 14.60. Students add each place.", "Give the first step: write 8.2 as 8.20. Then subtract."),
    "Multiply a 3-digit number by a 2-digit number": ("Partly done: write 852 in the first row. Students do 213 × 30 and add.", "Fewer: do 126 × 5 first. Then 126 × 40. Add."),
    "Add and subtract any two fractions": ("Give the first step: 1/4 = 5/20 and 3/5 = 12/20. Students add.", "Give the first step: 4/5 = 8/10 and 1/2 = 5/10. Students subtract."),
    "Volume of a rectangular prism": ("Smaller: find 1 layer, 6 × 4. Then count 5 layers.", "Prerequisite first: build 1 layer of 9 by 4. How many cubes?"),
    "Long division with remainders": ("Partly done: 20 × 23 = 460. Students do 587 − 460 and go on.", "Give the first step: 450 ÷ 32 = 14 r 2. Ask: where do the 2 students go?"),
    "Round decimals": ("Choice of 2: 4.73 or 4.74? Point to the closer end.", "Prerequisite first: halfway is 3.25. Is 3.28 more or less?"),
    "Multiply fractions by fractions": ("Point: count the shaded parts. Then count all the parts.", "Smaller: find 1/3 of 2/5 on the grid first. Then 2/3."),
    "The first quadrant": ("Point: put a finger on 0. Go across, then up. Say each number.", "Fewer: look only at the letters above 8. Which one is 5 up?"),
    "Order of operations": ("Point: underline 24 ÷ 4 and 2 × 5. Do these 2 first.", "Smaller: find the cost of 3 books first. Then add the bag."),
    "Multiply decimals by decimals": ("Give the first step: 6 × 7 = 42 small squares. 1 square is 0.01.", "Give the first step: 23 × 14 = 322. Students put in the point."),
    "Add mixed numbers": ("Give the first step: 1 1/2 = 1 4/8. Students add wholes and parts.", "Give the first step: 1 1/2 = 1 2/4. Students add. 5/4 makes 1 whole."),
    "Convert metric measures": ("Smaller: change 3 km first. Then 0.6 km. Add.", "Choice of 2: 4.5 kg or 45 kg? 1,000 g is 1 kg."),
    "Multiply up to a 4-digit number by a 2-digit number": ("Partly done: write 9,264 in the first row. Students do 2,316 × 20 and add.", "Fewer: do 1,425 × 2 first. Then 1,425 × 30. Add."),
    "Order and compare any decimals with up to 3 decimal places": ("Give the first step: write 4.35 as 4.350. Then compare.", "Give the first step: write 0.900, 0.850 and 0.805. Then put them in order."),
    "Divide a whole number by a unit fraction": ("Point: count the fifths in 1 bar. Then count 4 bars.", "Smaller: how many pieces are in 1 m? Then 3 m."),
    "The mean": ("Act it out: build the 3 towers. Move cubes until they are equal.", "Give the first step: the total is 56. Students share it by 4."),
    "Introduction to long division": ("Partly done: 30 × 21 = 630. Students do 672 − 630 and go on.", "Partly done: 30 × 15 = 450. Students do 525 − 450 and go on."),
    "Multiply fractions by integers": ("Fewer: do 2 groups first, 3/5 + 3/5. Then 2 more groups.", "Pattern first: count in 7s: 7, 14, 21 tenths."),
    "Volume of composite solids": ("Fewer: find A first, 3 × 2 × 5. Then find B.", "Act it out: build the 2 blocks with cubes. Count each block."),
    "Evaluate expressions with parentheses, brackets and braces": ("Point: cover all but (2 + 3). Do this first.", "Partly done: write 50 − [12 × 3]. Students finish."),
    "Divide decimals by integers": ("Smaller: do 8 ÷ 4 first. Then 0.52 ÷ 4.", "Give the first step: 5 ÷ 5 = 1. Students share 4.5 by 5."),
    "Subtract mixed numbers": ("Give the first step: 2 1/4 = 2 2/8. Students subtract wholes and parts.", "Give the first step: 3 1/4 = 2 5/4. Students take away 1 2/4."),
    "Read and plot coordinates": ("Point: draw the 2 missing sides with a finger. Where do they meet?", "Act it out: put a finger on S. Move 4 right, then 3 up."),
    "Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left": ("Give the first step: the 6 in A is worth 6,000. What is the 6 in B worth?", "Choice of 2: 0.2 is 10 times 2, or 1/10 of 2?"),
    "Solve problems with multiplication": ("Give the first step: 64 × 100 = 6,400. Students take away 64.", "Smaller: find 35 × 30 first. Then take away 1 ticket."),
    "Fraction of an amount": ("Give the first step: 45 ÷ 5 = 9. Students find 3 parts.", "Give the first step: 72 ÷ 8 = 9. Students find 5 parts."),
    "Volume - counting cubes": ("Act it out: build 1 layer with 12 cubes. Then build 3 layers.", "Act it out: build it with cubes. Count the bottom layer first."),
    "Subtract decimals with the same number of decimal places": ("Give the first step: exchange 1 tenth for 10 hundredths, 14 − 8.", "Give the first step: write 7.8 under 12.5. Line up the points."),
    "Divide by a 2-digit number with an area model": ("Partly done: write 20 on the top and 680 inside. Students finish.", "Partly done: write 20 on the top and 540 inside. Students finish."),
    "Find the area of a rectangle with fractional side lengths": ("Point: count the shaded parts. Then count all the parts.", "Give the first step: 5/6 × 1/2. Students multiply tops and bottoms."),
    "Convert customary units of length (inches, feet, yards, miles)": ("Pattern first: 12, 24, 36. Go on to 7 feet.", "Choice of 2: 108 × 3 or 108 ÷ 3? A yard is longer than a foot."),
    "Line graphs": ("Point: put a finger on 4 hours. Go up, then across.", "Fewer: read week 2 first. Then read week 5. Subtract."),
    "Solve problems with division": ("Fewer: do 600 ÷ 6 first. Then 264 ÷ 6. Add.", "Partly done: 20 bags use 240 dates. Students go on with 70."),
    "Divide a fraction by an integer": ("Point: ring the 6 shaded parts in 3 equal groups.", "Point: count the small parts in 1 third. Then in the whole bar."),
    "Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern": ("Smaller: do 4.7 × 10 first. Then × 10 again.", "Smaller: do 3,600 ÷ 10 first. Then ÷ 10 two more times."),
    "Fractions as division": ("Act it out: cut 2 paper strips into 5 parts. Take 1 part of each.", "Smaller: share 2 m first, 1 m each. Then share the last 1 m."),
}
CC = {1: "5.NBT.B.7, 5.NBT.B.5, 5.NF.A.1, 5.MD.C.5", 2: "5.NBT.B.6, 5.NBT.A.4, 5.NF.B.4, 5.G.A.1", 3: "5.OA.A.1, 5.NBT.B.7, 5.NF.A.1, 5.MD.A.1", 4: "5.NBT.B.5, 5.NBT.A.3, 5.NF.B.7, 5.MD.B.2", 5: "5.NBT.B.6, 5.NF.B.4, 5.MD.C.5, 5.OA.A.1",
      6: "5.NBT.B.7, 5.NF.A.1, 5.G.A.2, 5.NBT.A.1", 7: "5.NBT.B.5, 5.NF.B.4, 5.MD.C.4, 5.NBT.B.7", 8: "5.NBT.B.6, 5.NF.B.4, 5.MD.A.1, 5.G.A.2", 9: "5.NBT.B.6, 5.NF.B.7, 5.NBT.A.2, 5.NF.B.3"}


def make(n):
    ps = globals()[f"d{n}"]()
    for i, p in enumerate(ps): p["_r"]["tier"] = TIER[p["_r"]["src"]][i // 4]
    return day(n, "Grade 5", ps, CC[n], tools=("column", "fractionbar", "numberline", "barmodel"))
