"""The 160 problems of the Grade 3 mixed review days 10 to 29 (weeks 35 to 38, Tim 27 Dec 2026). Days 1 to 9 are in
_g3_mixed.py: its functions are used again here with new numbers and new stories. Each day takes 4 lessons of the year
and has 2 new problems from each; no lesson is used twice in the 4 weeks. Every answer is worked out again by
handoff/team/tests/mixed_review_solve_g3b.py."""
from defs._g3_mixed import *   # noqa: F401,F403  (the functions and tool set-ups of days 1 to 9)
from defs._g3_mixed import P, day, OWN, DONE, with_eq, bar_n, bar_p, svg, F, facts as facts0
from defs._w07_g3 import cparts, arr as arr7
from defs._w09_g3g4 import dnl
from defs._yb02 import plates
from defs._yb43 import loose
from defs._yb42_area import shapes, gmap
from defs._yb47 import lsh, lpts, nline
from defs._yb07 import sets, combo_table, RED, BLUE, GRN, YEL, ORG
from defs._yb53 import rline as mline_, tri, row as trow
from defs._yb48 import regpoly, poly, gridshape
from defs._yb57 import picgraph
from defs._cc_b3 import ruler_in, mchart, iotable

E1 = lambda *r, **k: {"k": "eq", "rows": list(r), **k}
GRP = lambda n, e, **k: {"k": "grp", "n": n, "each": e, **k}
AR = lambda r, c, **k: {"k": "arr", "r": r, "c": c, **k}
GP = lambda r, c, on=None, **k: {"k": "arr", "r": r, "c": c, "as": "sq", **({} if on is None else {"on": on}), **k}
LN = lambda lo, hi, st, **k: {"k": "line", "lo": lo, "hi": hi, "step": st, **k}
TB = lambda head, rows, **k: {"k": "tab", "head": head, "rows": rows, **k}
CHP = lambda cats, vals, mx, st, **k: {"k": "chart", "cats": cats, "vals": vals, "max": mx, "step": st, **k}
PF = lambda items: {"k": "frac", "items": items}
MRK = lambda lo, hi, st, v, unit=None: {"k": "numberline", "from": lo, "to": hi, "step": st, "labels": "all", "marks": [{"at": v, "show": "?", "answer": v}], **({"label": unit} if unit else {})}
JMP = lambda lo, hi, js, labels=None: {"k": "numberline", "from": lo, "to": hi, "labels": labels or sorted({lo, hi, *[x for j in js for x in j[:2]]}), "jumps": js}
FC = lambda d, n: {"k": "fractioncircles", "den": d, "shaded": n}
C = lambda n: f"{n:,}"


def T(p, tier):
    """the Tier 2-3 line of a problem: an easier way in"""
    p["_r"]["tier"] = tier; return p


def TAB1(head, rows, says, why, echo):
    """a table tool with one new row in each step: rows [name, value]"""
    return TBL(head, [[a, f"{b}@{i + 1}"] for i, (a, b) in enumerate(rows)], list(range(len(rows))), says, why, echo)


# ------------------------------------------------------------ adding, subtracting, rounding
def group(src, t, e, prompt, unit, inn, verb=None):
    q = t // e
    return P(src, prompt, f"{t} ÷ {e} = {q} {unit}", [GROUP(t, e), ARR(q, e, showTotal=True), MULT(e, q)], f"how many {unit} there are",
             [f"There are {t} in all. There are {e} {inn}.", f"Make equal groups of {e}, so divide: {t} ÷ {e}.", f"{q} × {e} = {t}, so {t} ÷ {e} = {q}. There are {q} {unit}."],
             "We know the total and the size of 1 group. We divide.", [f"{t} in all.", f"Groups of {e}, so divide.", f"There are {q} {unit}."],
             f"Subtracts: {t} − {e} = {t - e}.", [f"Take {t} counters. Make groups of {e}.", f"Count the groups: {q}."], [f"Count in {e}s to {t}.", f"Count the jumps: {q}."],
             svg=grouping_bar(str(e), str(t)).replace("n groups", f"? {unit}"), work=fr("{B} ÷ {B} = {B}"), keep=[OWN, OWN, bar_n(q, e, e, t)], ask="Do we know the total?")


def more_than(src, n1, a, n2, b, thing):
    d = a - b
    return P(src, f"{n1} has {a} {thing}. {n2} has {b} {thing}. How many more {thing} does {n1} have?", f"{d} {thing}", [CMPB(n1, a, n2, b), COL("-", a, b), JMP(0, a, [[b, a, f"+{d}"]])], f"how many more {thing} {n1} has",
             [f"Compare the 2 bars. {n1} has the longer bar.", f"Find the difference, so subtract: {a} − {b}.", f"{a} − {b} = {d}. {n1} has {d} more {thing}."], "How many more is the difference between the 2 bars.",
             ["Compare the 2 bars.", "Find the difference.", f"{n1} has {d} more {thing}."], f"Adds: {a} + {b} = {a + b}.", [f"Use a long strip for {n1} and a short strip for {n2}.", "Point to the extra part."],
             ["Draw 2 bars from the same start.", "Put a ? on the extra part."], svg=cmpbars(a, b, str(a), str(b), n1, n2, diff="?", w=360, h=56, nw=100), work=fr("{B} " + thing), ask="Do we put together or compare?")


def part_of(src, whole, part, prompt, unit, w1, w2):
    d = whole - part
    return P(src, prompt, f"{d} {unit}", [BAR([part, "?"], whole, answer=d), COL("-", whole, part), JMP(0, whole, [[part, whole, f"+{d}"]])], f"how many are {unit}",
             [f"The whole is {whole}. One part is {part} {w1}.", f"Find the other part, so subtract: {whole} − {part}.", f"{whole} − {part} = {d}. There are {d} {unit}."], "When we know the whole and 1 part, we subtract.",
             [f"The whole is {whole}.", "Find the other part, so subtract.", f"There are {d} {unit}."], f"Adds: {whole} + {part} = {whole + part}.", ["Use 1 long strip for the whole.", f"Cover the part for the {w1}. Look at what is left."],
             ["Draw 1 bar with 2 parts.", f"Put a ? on the part for the {w2}."], svg=bar([(part, str(part)), (d, "?")], whole=str(whole), w=420, h=62), work=fr("{B} " + unit), keep=[OWN, OWN, bar_p([(part, part), (d, d)], whole)], ask="Do we know the whole or the 2 parts?")


def rnd4(src, n, to):
    lo = n // to * to; hi = lo + to; mid = lo + to // 2; r = hi if n >= mid else lo
    return P(src, f"Round {C(n)} to the nearest {C(to)}.", C(r), [{"k": "zoomline", "n": n, "from": lo, "to": hi, "showHalf": True, "round": str(to)}, NL(lo, hi, to // 10, labels=[lo, mid, hi], marks=[n]), {"k": "rounding", "n": n, "to": to}], f"{C(n)} rounded to the nearest {C(to)}",
             [f"{C(n)} is between {C(lo)} and {C(hi)}.", f"Halfway is {C(mid)}. {C(n)} is {'after' if r == hi else 'before'} halfway.", f"{C(n)} rounds to {C(r)}."], "5 or more goes up. 4 or less stays down.",
             [f"Between {C(lo)} and {C(hi)}.", f"Halfway is {C(mid)}.", f"{C(n)} rounds to {C(r)}."], f"Rounds to {C(lo if r == hi else hi)}: does not check halfway.", [f"Make a number line on the floor from {C(lo)} to {C(hi)}.", "Stand at the number. Walk to the nearest end."],
             [f"Draw a line from {C(lo)} to {C(hi)}. Mark {C(mid)}.", f"Put a dot at {C(n)}."], svg=rline(lo, hi, 10, value=n, labels=[lo, mid, hi], W=480, fs=28), work=fr(f"{C(n)} rounds to " + "{B}"), ask=f"Which 2 {'thousands' if to == 1000 else 'hundreds'} is {C(n)} between?")


# ------------------------------------------------------------ times and division
def tens(src, prompt, a, b, unit, tools, how, wrong):
    t = a * b
    return P(src, prompt, f"{a} × {b} = {t} {unit}", tools, f"how many {unit} there are in all", [f"There are {a} equal groups of {b}, so multiply: {a} × {b}.", how, f"{a} × {b} = {t}. There are {t} {unit}."], "10 times as many: each digit moves 1 place to the left.",
             ["Equal groups, so multiply.", f"{a} × {b}.", f"There are {t} {unit}."], wrong, ["Make the number with tens rods.", "Count in tens."], ["Write the number in the H, T, O chart.", "Move each digit 1 place to the left."],
             svg=NC(gbar(a, str(b), "?")) if a < 11 else "", work=fr("{B} × {B} = {B}"), keep=[bar_n(a, b, b, "?"), bar_n(a, b, b, "?"), bar_n(a, b, b, t)] if a < 11 else [E1(f"{a} groups of {b}", f"{a} × {b} = ?")] + [{"k": "pv", "cols": "H T O", "rows": [f"{a}", f"{t}"], "move": [0, 1]}] * 2, ask="Are the groups equal?")


def circle_groups(src, t, e, per):
    q = t // e
    return P(src, f"There are {t} counters. How many equal groups of {e} can you make?", f"{t} ÷ {e} = {q} groups", [EG(q, e, t), GROUP(t, e), ARR(q, e, showTotal=True)], f"how many groups of {e} there are",
             [f"There are {t} counters. Each group has {e}.", f"Circle groups of {e} until there are no counters left: {q} groups.", f"{t} ÷ {e} = {q}. There are {q} groups."], "We know the size of 1 group. We find how many groups.",
             [f"Circle groups of {e}.", "Count the groups.", f"There are {q} groups of {e}."], f"Writes {e}: the size of a group, not how many groups.", [f"Take {t} counters.", f"Put {e} counters in each group. Count the groups."], [f"Draw {t} dots. Circle groups of {e}.", "Count the circles."],
             svg=loose(t, per=per, r=15), work=fr("{B} ÷ {B} = {B}"), keep=[OWN, GRP(q, e), with_eq(GRP(q, e), f"{t} ÷ {e} = [{q}]")], ask="Do we know the total?")


def sym_groups(src, g, e, thing):
    t = g * e
    return P(src, "Complete the sentences for the picture.", f"{g} equal groups of {e}; {g} × {e} = {t}", [EG(g, e, t), EQUAL(g, e), ARR(g, e, showTotal=True)], "the multiplication for the picture",
             [f"Count the groups: {g}. Count 1 group: {e}.", f"{g} equal groups of {e} is {g} × {e}.", f"{g} × {e} = {t}."], "The sign × means equal groups of.", [f"{g} equal groups of {e}.", "Groups of means times.", f"{g} × {e} = {t}."],
             f"Writes {g} + {e} = {g + e}.", [f"Make {g} groups of {e} counters.", f"Count in {e}s: {t}."], [f"Draw {g} circles. Put {e} dots in each one.", f"Write {g} × {e}."], svg=plates(g, e, r=14), work=frs("There are {B} equal groups of {B}.", "{B} × {B} = {B}"),
             keep=[OWN, with_eq(OWN, f"{g} groups of {e} = {g} × {e}"), with_eq(OWN, f"{g} × {e} = [{t}]")], ask="Are the groups equal?")


def sym_add(src, g, e):
    t = g * e; s = " + ".join([str(e)] * g)
    return P(src, f"{s} = ? Write the multiplication.", f"{g} × {e} = {t}", [EG(g, e, t), EQUAL(g, e), MULT(e, g)], "the multiplication for the addition", [f"Count the {e}s in the addition: there are {g}.", f"{g} groups of {e} is {g} × {e}.", f"{g} × {e} = {t}."],
             "Adding the same number again and again is multiplying.", [f"{g} groups of {e}.", "The same number again: multiply.", f"{g} × {e} = {t}."], f"Writes {e} × {e}: does not count how many {e}s.", [f"Make {g} groups of {e} cubes.", f"Count in {e}s: {t}."],
             [f"Draw a bar with {g} equal parts.", f"Write {e} in each part."], work=fr("{B} × {B} = {B}"), keep=[bar_n(g, e, e, "?"), E1(s, f"{g} groups of {e} = {g} × {e}"), with_eq(bar_n(g, e, e, t), f"{g} × {e} = [{t}]")], ask="Are all the numbers the same?")


def combos(src, a, b, prompt, pic, w1, w2, unit, table):
    t = a * b
    return P(src, prompt, f"{a} × {b} = {t} {unit}", [ARR(a, b, showTotal=True), EG(a, b, t), MULT(b, a)], f"how many different {unit} there are", [f"There are {a} {w1} and {b} {w2}.", f"Each of the {a} {w1} goes with {b} {w2}, so multiply: {a} × {b}.", f"{a} × {b} = {t}. There are {t} {unit}."],
             "Each thing in set 1 goes with each thing in set 2.", [f"1 of the {w1}, {b} ways.", f"{a} groups of {b}.", f"There are {t} {unit}."], f"Adds: {a} + {b} = {a + b}.", [f"Put {a} red cubes and {b} blue cubes on the table.", "Join each red cube with each blue cube. Count the pairs."],
             [f"Draw a table with {a} rows and {b} columns.", "Each box is 1 way. Count the boxes."], svg=pic, work=fr("{B} × {B} = {B}"), keep=[OWN, table, with_eq(AR(a, b), f"{a} × {b} = [{t}]")], ask="What can we put together?")


def facts(src, a, b):
    """as in days 1 to 9, with the 2 ways to split the array in the Steps"""
    t = a * b; p = facts0(src, a, b)
    p["_r"]["steps"]["keep"] = [OWN, with_eq(AR(a, b, rcuts=list(range(1, a))), f"{t} ÷ {a} = [{b}]"), with_eq(AR(a, b, cuts=list(range(1, b))), f"{t} ÷ {b} = [{a}]")]; return p


# ------------------------------------------------------------ fractions
CIRC = lambda n, d, r=92: NC(cparts([i / d for i in range(d)], r=r, shade=set(range(n))))
BARF = lambda n, d, u=380, h=76: fbars([R(d, n, lab=None)], unit=u, h=h, label=False)


def one_part(src, d, prompt, pic, ch, goal, end, what, wrong, own):
    return P(src, prompt, F(1, d), [FC(d, 1), FB(d, 1), FL([d], marks=[F(1, d)])], goal, [f"Count the equal {what}: {d}. That is the bottom number.", "Count 1 part. That is the top number.", end], "The bottom number counts all the equal parts.",
             [f"{d} equal {what} in all.", "1 part.", end if len(end.split()) < 8 else f"It is {F(1, d)}."], wrong, [f"Fold paper into {d} equal parts.", "Point to 1 part."], [f"Draw a bar with {d} equal parts.", "Shade 1 part."], svg=pic, work=choices(ch), keep=own, ask="How many equal parts are there in all?")


def eqnl(src, n, d, k):
    N, D = n * k, d * k
    return P(src, "Use the number lines. Write the equivalent fraction.", f"{F(n, d)} = {F(N, D)}", [FL([d, D], marks=[F(n, d)]), FB(D, N), {"k": "fractionstrips", "dens": [1, d, D], "line": F(n, d)}], f"the fraction with {D} on the bottom that is the same as {F(n, d)}",
             [f"Find {F(n, d)} on the top line.", f"Go straight down. It lines up with {F(N, D)}.", f"So {F(n, d)} = {F(N, D)}."], "The same place on the line is the same amount.", ["The lines have the same length.", "Go straight down.", f"{F(n, d)} is the same as {F(N, D)}."],
             f"Writes {F(n, D)}: keeps the same top number.", [f"Fold 1 strip into {d} parts and 1 strip into {D} parts.", "Put them one under the other. Look straight down."], [f"Draw 2 lines of the same length: {d} spaces and {D} spaces.", f"Draw a line straight down from {F(n, d)}."],
             svg=vstack(NC(dnl(d, D, 0, 1, top="improper", bot="improper", w=480, fs=26)), eqm([(n, d), "=", (None, D)], fs=34), gap=12, write=True), keep=[OWN, PF([[n, d, F(n, d)], [N, D, F(N, D)]]), DONE], ask="Do the 2 lines have the same length?")


def make_whole(src, n, d):
    r = d - n
    return P(src, "What fraction do we add to make 1 whole?", F(r, d), [FB(d, n), {"k": "barmodel", "mode": "partwhole", "whole": "1", "parts": [F(n, d), "?"]}, FL([d], marks=[F(r, d)])], "the fraction that makes 1 whole",
             [f"The whole has {d} equal parts. {n} parts are shaded.", f"Count the parts that are not shaded: {r}.", f"{F(n, d)} + {F(r, d)} = 1 whole."], f"1 whole is all {d} parts: {F(d, d)}.", [f"1 whole is {F(d, d)}.", f"{r} parts are not shaded.", f"We add {F(r, d)}."],
             f"Writes {F(n, d)}: counts the shaded parts.", [f"Fold a strip into {d} equal parts. Color {n}.", "Count the parts with no color."], [f"Draw a bar with {d} equal parts. Shade {n}.", "Count the white parts."],
             svg=vstack(NC(BARF(n, d)), eqm([(n, d), "+", (None, d), "=", "1"], fs=36), gap=18, write=True), keep=[OWN, OWN, DONE], ask="How many equal parts make 1 whole?")


def left_over(src, d, n, prompt, unit, ch):
    r = d - n
    return P(src, prompt, F(r, d), [{"k": "partwhole", "whole": F(d, d), "parts": [F(n, d), "?"], "answer": F(r, d)}, TAB1(["Part", "Slices"], [["all", f"{d}"], ["gone", f"{n}"], ["left", f"{d} − {n} = {r}"], ["fraction left", F(r, d)]], [f"The whole pizza has |{d}| equal {unit}.", f"The children eat |{n}|.", f"{d} − {n} = |{r}| {unit} are left.", f"{r} of the {d} {unit} are left: [{F(r, d)}]."], "The bottom number counts all the equal parts.", f"{F(r, d)} is left."), {"k": "barmodel", "mode": "partwhole", "whole": "1", "parts": [F(n, d), "?"]}], "the fraction that is left", [f"The whole pizza is {d} equal {unit}: {F(d, d)}.", f"{n} {unit} are gone. {d} − {n} = {r} {unit} are left.", f"The fraction that is left is {F(r, d)}."],
             "The parts we eat and the parts that are left make 1 whole.", [f"1 whole is {F(d, d)}.", f"{d} − {n} = {r}.", f"{F(r, d)} of the pizza is left."], f"Writes {F(n, d)}: the part they ate.", [f"Cut a paper circle into {d} equal parts.", f"Take away {n} parts. Count what is left."],
             [f"Draw a circle with {d} equal parts.", f"Cross out {n} parts."], svg=CIRC(0, d), work=choices(ch), keep=[PIZZA(d, d), PIZZA(r, d), with_eq(PIZZA(r, d), f"{r} {unit} of {d} = [{F(r, d)}]")], ask="What is 1 whole here?")


# ------------------------------------------------------------ area and perimeter
def which_area(src, prompt, maps, target, sizes):
    L_ = "ABC"; ans = L_[sizes.index(target)]; rows_t = [len(x.replace(" ", "")) for x in maps[sizes.index(target)]]
    return P(src, prompt, ans, [TAB1(["Shape", "Squares"], list(zip(L_, sizes)), [f"Shape A has |{sizes[0]} squares|.", f"Shape B has |{sizes[1]} squares|.", f"Shape C has |{sizes[2]} squares|. The shape with {target} squares is [{ans}]."], "Area is how many squares cover the shape.", f"{ans} has {target} squares."),
             {"k": "areatiles", "cols": max(rows_t), "rows": len(rows_t)}, {"k": "sorter", "items": list(L_), "groups": [f"{target} squares", "not " + str(target)], "answers": [0 if s == target else 1 for s in sizes], "work": {"do": "boxes", "items": [[l, 0 if s == target else 1, f"{l} has {s} squares"] for l, s in zip(L_, sizes)],
              "boxes": [f"{target} squares", f"not {target}"], "ask": "Count the squares in [each shape].", "fin": f"Circle [{ans}].", "why": "Area is how many squares cover the shape.", "echo": f"{ans} has {target} squares.", "eq": ["Circle:", ans]}}], f"the shape with an area of {target} square units",
             ["The area is the number of squares inside.", f"Count the squares: A has {sizes[0]}, B has {sizes[1]}, C has {sizes[2]}.", f"Shape {ans} has an area of {target} square units."], "Count the squares. A long shape is not always bigger.", ["Area is the space inside.", "Count the squares.", f"Shape {ans} has {target} squares."],
             f"Picks {L_[sizes.index(max(sizes))]} because it looks big.", ["Build each shape with square tiles.", "Count the tiles."], ["Put a dot in each square as you count.", "Write the number under each shape."], svg=shapes(*maps, labels=list(L_), cell=38, gap=44), work=fr(pick(*L_)), keep=[OWN, TB(["Shape", "Squares"], [[l, str(s)] for l, s in zip(L_, sizes)]), DONE], ask="Around the shape, or inside the shape?")


def cover_area(src, prompt, cells, cols, rows, corners, rs):
    n = sum(rs); how = " + ".join(map(str, rs))
    return P(src, prompt, f"{n} square units", [BAR(rs, "?", answer=n), {"k": "geoboard", "size": max(cols, rows) + 1, "shapes": [corners], "show": ["area"]}, TAB1(["Row", "Squares"], [[f"row {i + 1}", str(x)] for i, x in enumerate(rs)] + [["in all", f"{how} = {n}"]], [f"Row {i + 1} has |{x} squares|." for i, x in enumerate(rs)] + [f"Add the rows: {how} = [{n}]."], "Each square is 1 square unit.", f"{how} = {n}.")], "the area of the shape", ["The area is the number of squares inside.", f"Count row by row: {how} = {n}.", f"There are {n} squares. The area is {n} square units."],
             "Each square is 1 square unit. Count each one 1 time.", ["Area is the space inside.", "Count row by row.", f"The area is {n} square units."], "Counts the edges, not the squares.", ["Cover the shape with square tiles.", "Count the tiles."], ["Put a dot in each square as you count.", "Count the dots."],
             svg=squares(cols + 2, rows + 2, [(x + 1, y + 1) for x, y in cells], s=40), work=fr("{B} square units"), keep=[OWN, with_eq(OWN, f"{how} = {n}"), with_eq(OWN, f"[{n}] square units")], ask="Around the shape, or inside the shape?")


def around(S):
    """a number line with a jump for each side"""
    at = [sum(S[:i]) for i in range(len(S) + 1)]
    return {"k": "numberline", "from": 0, "to": at[-1], "labels": at, "jumps": [[at[i], at[i + 1], f"+{v}"] for i, v in enumerate(S)]}


def lperim(src, W, H, a, c, unit, prompt, hide=()):
    S = [a, c, W - a, H - c, W, H]; p = sum(S); how = " + ".join(map(str, S)); pts = [[x, H - y] for x, y in lpts(W, H, a, c)]; sh = lambda on: {"k": "shape", "shapes": [{"p": pts, "sides": [f"{v} {unit}" for v in S], "trace": on}]}
    first = [f"There are 6 sides: {', '.join(map(str, S[:5]))} and {S[5]}."]; mids = [i for i in range(6) if i not in hide]
    if hide: first = [f"Find the 2 missing sides: {W} − {a} = {S[2]} and {H} − {c} = {S[3]}."]
    return P(src, prompt, f"{p} {unit}", [{"k": "perimeter", "sides": S, "show": "perimeter", "units": unit}, BAR(S, "?", unit=unit, answer=p), around(S)], "the perimeter of the shape",
             first + [f"Add each side once: {how}.", f"The perimeter is {p} {unit}."], "The perimeter is all the way around the shape." if not hide else "2 short sides together are as long as the side across from them.", ["Go all the way around.", "Add each side once.", f"The perimeter is {p} {unit}."],
             f"Adds only the sides with a number: {sum(S[i] for i in mids)}." if hide else f"Forgets 1 side: {p - S[2]}.", ["Put a string all the way around the shape.", "Measure the string."], ["Put a dot at the corner where you start.", "Check off each side as you add it."], svg=lsh(W, H, a, c, unit=unit, **({"show": mids} if hide else {})), work=fr("{B} " + unit),
             keep=[sh([2, 3] if hide else [0]), sh([0, 1, 2, 3, 4, 5]), with_eq(sh([0, 1, 2, 3, 4, 5]), f"[{p}] {unit}")], ask="How many sides does the shape have?")


# ------------------------------------------------------------ time and data
def digital(src, h, m, part, prompt, how):
    z = "a.m." if part == "a" else "p.m."; t = f"{h}:{m:02d}"; near = "just past" if m < 30 else "nearly at"; H = h if m < 30 else h % 12 + 1
    return P(src, prompt, f"{t} {z}", [CLK(t), TAB1(["Hand", "What it shows"], [["short hand", f"{near} {H}"], ["long hand", f"{m} minutes"], ["time", f"{t} {z}"]], [f"The short hand is |{near} {H}|. The hour is {h}.", f"Count in 5s from 12 to the long hand: |{m} minutes|.", f"Write the hour first: [{t} {z}]."], "The hour comes first. Then the minutes.", f"{t} {z}"),
              SORT2([[f"{m}", 0, f"The long hand shows {m} minutes"], [f"{h}", 1, f"The short hand is {near} {H}, so the hour is {h}"]], ["minutes", "hour"], f"{t} {z}")], "the digital time", [f"The short hand is {near} {H}. The hour is {h}.", how, f"The digital time is {t} {z}"], "The hour comes first. Then the minutes.", ["Short hand: the hour.", "Long hand: the minutes.", f"The time is {t} {z}"],
             f"Writes {h}:{m // 5:02d}: reads the big number, not the minutes.", [f"Set a clock to {h} o'clock.", f"Move the long hand to {m} minutes. Count in 5s."], ["Draw a clock.", "Write 5, 10, 15 ... outside the numbers."], svg=clock(h, m, r=120), work=fr("{B} : {B} " + z), keep=[OWN, CLOCKP(h, m, f"{m} minutes", [0, m]), CLOCKP(h, m, f"{t} {z}", [0, m])], ask="Which hand shows the hour?")


def bar_stop(src, cats, vals, i, j, k, step, top, ylab, prompt, words):
    """the bar of cats[i] is not drawn; it is k more (or less) than cats[j]"""
    v = vals[j] + k; V = list(vals); V[i] = None; full = list(vals); full[i] = v; op = "+" if k > 0 else "−"; q = abs(k); n = "between" if v % step else "on the line"
    return P(src, prompt, f"{v}", [BAR([vals[j], q], "?", answer=v) if k > 0 else BAR([q, "?"], vals[j], answer=v), JMP(0, top, [[vals[j], v, f"{op}{q}"]]),
              TAB1(["Bar", ylab], [[cats[j], f"{vals[j]}"], [cats[i], f"{vals[j]} {op} {q} = {v}"]], [f"Read the bar for {cats[j]}: |{vals[j]}|.", f"{words}: {vals[j]} {op} {q} = [{v}]."], "The top of a bar shows the number.", f"The bar for {cats[i]} stops at {v}.")], f"where the bar for {cats[i]} stops",
             [f"Read the bar for {cats[j]}: {vals[j]}.", f"{words}, so {'add' if k > 0 else 'subtract'}: {vals[j]} {op} {q} = {v}.", f"The bar for {cats[i]} stops at {v}."], "The top of a bar shows the number.", [f"{cats[j]} is {vals[j]}.", f"{vals[j]} {op} {q} = {v}.", f"The bar stops at {v}."],
             f"Stops at {q}: does not look at the bar for {cats[j]}.", [f"Build a tower for {cats[j]}: {vals[j]} cubes.", f"{'Add' if k > 0 else 'Take away'} {q} cubes."], ["Put a ruler on the scale.", "Draw the top of the bar first."], svg=bar_graph(cats, V, top, step=step, cw=90, gap=56, ylab=ylab, fs=28), work=fr("The bar stops at {B}."),
             keep=[CHP(cats, V, top, step, read=[j]), CHP(cats, V, top, step, read=[j]), CHP(cats, full, top, step, read=[i])], ask="Which bar do we read first?")


# ------------------------------------------------------------ the days
def d10():
    T4, D_, A = "The 4 times-table", "Understand the denominators of unit fractions", "What is area?"
    return [T(add(ADD2, 386, 247, "6 + 7 = 13 ones. Write 3. Exchange 10 ones for 1 ten.", "8 + 4 + 1 = 13 tens. Write 3. Exchange 10 tens for 1 hundred.", "3 + 2 + 1 = 6 hundreds. The answer is 633."), "Fewer: add the ones first, 6 + 7 = 13. Then stop and check."),
            T(facts(T4, 4, 8), "Partly done: write 32 first in both facts. Students write the rest."),
            T(one_part(D_, 8, "What fraction of the circle is shaded?", CIRC(1, 8), ["1/8", "1/7", "8/1"], "the shaded fraction", "The shaded part is 1/8.", "parts", "Writes 1/7: counts only the white parts.", [with_eq(OWN, "8 equal parts"), with_eq(OWN, "1 shaded part"), with_eq(OWN, "1 part of 8 = [1/8]")]), "Prerequisite first: count all the parts, 1 to 8. Then find the shaded part."),
            T(which_area(A, "Which shape has an area of 7 square units?", [["###", "###"], ["####", "####"], ["####", "### "]], 7, [6, 8, 7]), "Fewer: count shape A first. Is it 7? Then try the next shape."),
            T(groups(T4, 9, 4, "A car has 4 wheels. How many wheels do 9 cars have?", "cars", gbar(9, "4", "?"), "wheels"), "Pattern first: count in 4s. Stop after 9 jumps."),
            T(cover_area(A, "Each square is 1 square unit. What is the area of the shape?", rect_cells(0, 0, 5, 2) + rect_cells(0, 2, 3, 1), 5, 3, [[0, 0], [5, 0], [5, 2], [3, 2], [3, 3], [0, 3]], [5, 5, 3]), "Fewer: count the top row first, 5. Then go on, row by row."),
            T(add(ADD2, 459, 273, "9 + 3 = 12 ones. Write 2. Exchange 10 ones for 1 ten.", "5 + 7 + 1 = 13 tens. Write 3. Exchange 10 tens for 1 hundred.", "4 + 2 + 1 = 7 hundreds. There are 732 trees.",
                  story="A farm has 459 date palms and 273 lemon trees. How many trees does it have in all?", what="how many trees there are in all", unit="trees"), "Give the first step: write 459 + 273 in the H, T, O chart."),
            T(one_part(D_, 5, "A ribbon is cut into 5 equal pieces. Sara takes 1 piece. What fraction of the ribbon does she take?", BARF(0, 5), ["1/4", "1/5", "5/1"], "the fraction Sara takes", "Sara takes 1/5 of the ribbon.", "pieces", "Writes 1/4: counts the pieces that are left.", [with_eq(OWN, "5 equal pieces"), with_eq(BAR5, "1 piece"), with_eq(BAR5, "1 piece of 5 = [1/5]")]), "Point: touch each piece and count 1 to 5. Then point to 1 piece.")]


BAR5 = PF([[1, 5, None]])


def d11():
    S1, D3, E, AD = "Subtract two 3-digit numbers - one exchange", "Divide by 3", "Equivalent fractions on a number line", "Convert between analogue and digital times"
    return [T(digital(AD, 7, 25, "a", "It is morning. Write the digital time.", "Count in 5s from 12 to the long hand: 25 minutes."), "Fewer: read only the hour first. The short hand is past 7."),
            T(sub(S1, 572, 236, "2 ones is not enough to take 6. Exchange: 12 − 6 = 6.", "6 tens − 3 tens = 3 tens.", "5 hundreds − 2 hundreds = 3 hundreds. The answer is 336."), "Fewer: exchange together. Students only subtract each column."),
            T(group(D3, 21, 3, "There are 21 tennis balls. One can holds 3 balls. How many cans are there?", "cans", "balls in each can"), "Pattern first: count in 3s to 21. Then count the jumps."),
            T(eqnl(E, 1, 2, 4), "Point: put a finger on 1/2. Go straight down to the other line."),
            T(eqnl(E, 2, 3, 3), "Point: put a finger on 2/3. Go straight down to the other line."),
            T(share(D3, 36, 3, "3 friends share 36 cards equally. How many cards does each friend get?", "cards", "for each friend"), "Smaller: share 30 cards first, 10 each. Then share the 6 cards."),
            T(digital(AD, 4, 45, "p", "It is afternoon. Write the digital time.", "Count in 5s from 12 to the long hand: 45 minutes."), "Choice of 2: is the hour 4 or 5? The short hand is not at 5 yet."),
            T(sub(S1, 438, 163, "8 ones − 3 ones = 5 ones.", "3 tens is not enough to take 6. Exchange: 13 − 6 = 7.", "3 hundreds − 1 hundred = 2 hundreds. 275 bottles are left.",
                  story="A shop has 438 water bottles. It sells 163 bottles. How many bottles are left?", what="how many bottles are left", unit="bottles"), "Give the first step: write 438 − 163 in the H, T, O chart.")]


def d12():
    RR, M, G, PR = "Round to the nearest 10, 100 or 1,000", "Multiply by 10", "Make equal groups – grouping", "Perimeter of rectilinear shapes"
    return [T(tens(M, "There are 26 boxes. Each box has 10 pens. How many pens are there?", 26, 10, "pens", [{"k": "pvslide", "n": 26, "op": "×", "by": 10}, PV(260), {"k": "areamodel", "a": 26, "b": 10, "split": "place"}], "26 × 10 is 26 tens. 26 tens = 260.", "Adds: 26 + 10 = 36."), "Smaller: do 2 boxes first, 2 × 10 = 20. Then 26 boxes."),
            T(circle_groups(G, 21, 3, 7), "Partly done: circle the first 2 groups for them. Students circle the rest."),
            T(lperim(PR, 9, 7, 5, 3, "cm", "Find the perimeter of the shape."), "Fewer: write the 6 numbers in a list first. Then add 2 at a time."),
            T(rnd4(RR, 3472, 1000), "Choice of 2: 3,000 or 4,000? Point to the closer end."),
            T(rnd4(RR, 6238, 100), "Prerequisite first: find halfway, 6,250. Is 6,238 before it or after it?"),
            T(tens(M, "A book has 30 pages. Reem reads 6 of these books. How many pages does she read?", 6, 30, "pages", [EQUAL(6, 30), COL("x", 30, 6), {"k": "areamodel", "a": 30, "b": 6, "split": "place"}], "6 × 3 = 18, so 6 × 30 = 180.", "Forgets the ten: 6 × 3 = 18."), "Smaller: do 6 × 3 first. Then 6 × 3 tens."),
            T(lperim(PR, 10, 5, 4, 2, "m", "A garden has this shape. Find the perimeter of the garden."), "Fewer: write the 6 numbers in a list first. Then add 2 at a time."),
            T(group(G, 45, 5, "There are 45 cupcakes. One box holds 5 cupcakes. How many boxes are there?", "boxes", "in each box"), "Pattern first: count in 5s to 45. Then count the jumps.")]


def d13():
    W1, Y, D5, B = "Solve addition and subtraction word problems within 1,000 using bar models", "Introduce the multiplication symbol", "Divide by 5", "Draw bar charts"
    return [T(more_than(W1, "Hamad", 460, "Noor", 275, "coins"), "Smaller: 6 coins and 4 coins first. How many more?"),
            T(sym_groups(Y, 7, 2, "counters"), "Partly done: say “There are 7 groups”. Students count 1 group."),
            T(share(D5, 45, 5, "5 children share 45 stamps equally. How many stamps does each child get?", "stamps", "for each child"), "Pattern first: count in 5s to 45. Then count the jumps."),
            T(bar_stop(B, ["Football", "Tennis", "Running"], [12, 9, 6], 1, 2, 3, 2, 14, "Votes", "Tennis gets 3 more votes than Running. Where does the bar for Tennis stop?", "3 more"), "Give the first step: Running is 6. Students add 3."),
            T(group(D5, 40, 5, "Yousef has 40 riyals in 5-riyal notes. How many notes does he have?", "notes", "riyals for each note"), "Act it out: count 5-riyal notes in 5s to 40."),
            T(part_of(W1, 540, 265, "A school has 540 students. 265 students are girls. How many students are boys?", "boys", "girls", "boys"), "Smaller: 10 students and 6 girls first. How many boys?"),
            T(bar_stop(B, ["Red", "Blue", "Green"], [35, 25, 20], 1, 0, -10, 5, 40, "Votes", "Blue gets 10 fewer votes than Red. Where does the bar for Blue stop?", "10 fewer"), "Give the first step: Red is 35. Students count back 10."),
            T(sym_add(Y, 5, 6), "Fewer: point to each 6 and count: 1, 2, 3, 4, 5.")]


def d14():
    T3, CO, W = "The 3 times table", "Correspondence problems", "Understand the whole"
    return [T(make_whole(W, 4, 7), "Point: touch each white part and count."),
            T(sub(SUB, 524, 258, "4 ones is not enough to take 8. Exchange: 14 − 8 = 6.", "1 ten is not enough to take 5. Exchange: 11 − 5 = 6.", "4 hundreds − 2 hundreds = 2 hundreds. The answer is 266."), "Fewer: exchange together. Students only subtract each column."),
            T(combos(CO, 3, 4, "Ali has 3 shirts and 4 caps. How many different outfits can he make?", sets([("Shirts", [("shirt", RED, ""), ("shirt", BLUE, ""), ("shirt", GRN, "")]), ("Caps", [("cap", YEL, ""), ("cap", ORG, ""), ("cap", RED, ""), ("cap", BLUE, "")])], s=50), "shirts", "caps", "outfits",
                     TB(["", "cap 1", "cap 2", "cap 3", "cap 4"], [[f"shirt {i + 1}"] + [str(4 * i + j + 1) for j in range(4)] for i in range(3)], first=True)), "Fewer: use only the red shirt first. How many caps can go with it?"),
            T(facts(T3, 3, 9), "Partly done: write 27 first in both facts. Students write the rest."),
            T(combos(CO, 4, 5, "A shop has 4 ice cream flavors and 5 toppings. How many different ways can you choose 1 flavor and 1 topping?", combo_table(["mango", "date", "lemon", "vanilla"], ["honey", "nuts", "berry", "mint", "jam"], cw=80, rh=32, lw=90, fs=17), "flavors", "toppings", "ways",
                     TB(["", "honey", "nuts", "berry", "mint", "jam"], [[f] + [str(5 * i + j + 1) for j in range(5)] for i, f in enumerate(["mango", "date", "lemon", "vanilla"])], first=True)), "Fewer: do only mango first. How many toppings can go with it?"),
            T(groups(T3, 8, 3, "A tricycle has 3 wheels. How many wheels do 8 tricycles have?", "tricycles", gbar(8, "3", "?"), "wheels"), "Pattern first: count in 3s. Stop after 8 jumps."),
            T(sub(SUB, 731, 365, "1 one is not enough to take 5. Exchange: 11 − 5 = 6.", "2 tens is not enough to take 6. Exchange: 12 − 6 = 6.", "6 hundreds − 3 hundreds = 3 hundreds. 366 pages are left.",
                  story="A book has 731 pages. Hamad reads 365 pages. How many pages are left?", what="how many pages are left", unit="pages"), "Give the first step: write 731 − 365 in the H, T, O chart."),
            T(left_over(W, 8, 5, "A pizza has 8 equal slices. The children eat 5 slices. What fraction of the pizza is left?", "slices", ["5/8", "3/8", "3/5"]), "Act it out: take 8 paper slices. Give away 5. Count what is left.")]


CCB = {10: "3.NBT.A.2, 3.OA.C.7, 3.NF.A.1, 3.MD.C.5", 11: "3.MD.A.1, 3.NBT.A.2, 3.OA.C.7, 3.NF.A.3.A", 12: "3.NBT.A.3, 3.OA.A.2, 3.MD.D.8, 3.NBT.A.1", 13: "3.NBT.A.2, 3.OA.A.1, 3.OA.C.7, 3.MD.B.3", 14: "3.NF.A.1, 3.NBT.A.2, 3.OA.A.3, 3.OA.C.7"}


def make(n): return day(n, "Grade 3", globals()[f"d{n}"](), CCB[n])
