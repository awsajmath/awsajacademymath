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
from defs._w07_g3 import rparts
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


# ------------------------------------------------------------ days 15 to 19
def BOX(items, boxes, ask, why, ans):
    """cards that go in boxes, with the reason for each one: items [text, box, reason]"""
    return {"k": "sorter", "items": [x[0] for x in items], "groups": boxes, "answers": [x[1] for x in items], "work": {"do": "boxes", "items": items, "boxes": boxes, "ask": ask, "fin": f"Write [{ans}].", "why": why, "echo": f"{ans}.", "eq": ["Write:", ans]}}


def money_round(src, r, dh):
    """round an amount of riyals and dirhams to the nearest riyal"""
    up = dh >= 50; q = r + up; amt = f"QR {r} and {dh} dh"; n, lo, hi = r * 100 + dh, r * 100, r * 100 + 100
    return P(src, f"Round {amt} to the nearest riyal.", f"QR {q}", [{"k": "rounding", "n": n, "to": 100}, TAB1(["Look at", "Amount"], [["dirhams", f"{dh} dh"], ["halfway", "50 dh"], ["about", f"QR {q}"]], [f"Look at the dirhams: |{dh} dh|.", "Halfway to the next riyal is |50 dh|.", f"{dh} is {'more' if up else 'less'} than 50, so it is about [QR {q}]."], "1 riyal is 100 dirhams.", f"{amt} is about QR {q}."),
              BOX([[f"{r} and 20 dh", 0, "20 dh is less than 50 dh"], [f"{r} and {dh} dh", int(up), f"{dh} dh is {'more' if up else 'less'} than 50 dh"]], [f"about QR {r}", f"about QR {r + 1}"], "Is it more than [50 dh] or less than [50 dh]?", "Halfway to the next riyal is 50 dh.", f"QR {q}")], f"{amt} rounded to the nearest riyal",
             [f"{amt} is between QR {r} and QR {r + 1}.", f"Halfway is 50 dh. {dh} dh is {'after' if up else 'before'} halfway.", f"{amt} rounds to QR {q}."], "1 riyal is 100 dirhams, so halfway is 50 dirhams.", [f"Between QR {r} and QR {r + 1}.", "Halfway is 50 dirhams.", f"It is about QR {q}."],
             f"Writes QR {r if up else r + 1}: does not look at the dirhams.", [f"Put out {r} riyals and {dh} dirhams.", "Is it closer to the next riyal? Check with 50 dirhams."], [f"Draw a line from QR {r} to QR {r + 1}. Mark halfway.", f"Put a dot at {dh} dh."], svg=mline_(f"QR {r}", f"QR {r + 1}", dh / 100, amt, w=520, fs=30), work=fr("about QR {B}"),
             keep=[OWN, LN(lo, hi, 10, lab=[lo, lo + 50, hi], u="dh", pts=[[n, f"{n}", "o"]]), with_eq(OWN, f"{amt} → [QR {q}]")], ask="Which 2 riyals is it between?")


def money_sum(src, a, b):
    """estimate a total: round 2 prices, then add"""
    (r1, d1), (r2, d2) = a, b; q1, q2 = r1 + (d1 >= 50), r2 + (d2 >= 50); t = q1 + q2; A, B_ = f"QR {r1} and {d1} dh", f"QR {r2} and {d2} dh"
    return P(src, f"A juice costs {A}. A sandwich costs {B_}. Round to the nearest riyal. About how much do they cost together?", f"QR {t}", [BAR([q1, q2], "?", answer=t), JMP(0, t, [[0, q1, f"+{q1}"], [q1, t, f"+{q2}"]]), TAB1(["Price", "About"], [["juice", f"QR {q1}"], ["sandwich", f"QR {q2}"], ["both", f"QR {t}"]], [f"{A} is about |QR {q1}|.", f"{B_} is about |QR {q2}|.", f"Add: {q1} + {q2}. They cost about [QR {t}]."], "Round first. Then add.", f"About QR {t}.")], "about how much the 2 things cost",
             [f"Round the juice: {A} is about QR {q1}.", f"Round the sandwich: {B_} is about QR {q2}.", f"Add: {q1} + {q2} = {t}. They cost about QR {t}."], "Round first. Then the numbers are easy to add.", ["Round each price.", "Then add.", f"They cost about QR {t}."], f"Adds only the riyals: {r1} + {r2} = {r1 + r2}.",
             ["Put out play money for each price.", "Change each price to the nearest riyal. Then add."], ["Write the nearest riyal next to each price.", "Draw a bar with 2 parts."], work=fr("about QR {B}"), keep=[E1(f"{A} → QR {q1}"), E1(f"{A} → QR {q1}", f"{B_} → QR {q2}"), with_eq(bar_p([(q1, q1), (q2, q2)], t), f"{q1} + {q2} = [{t}]")], ask="Do we need the exact price?")


def rule_table(src, ins, op, k, say_first):
    """an In / Out table: find the rule, then the last output"""
    f = lambda x: x * k if op == "×" else x - k if op == "−" else x + k; outs = [f(x) for x in ins]; w = {"×": "multiply by", "−": "subtract", "+": "add"}[op]; L = ins[-1]; a = outs[-1]; tb = lambda last: TB(["In", *map(str, ins)], [["Out", *map(str, outs[:-1]), last]], first=True)
    return P(src, "Find the rule. Write the missing output.", f"{w} {k}; {a}", [{"k": "ruletable", "rule": f"{op} {k}", "inputs": ins, "outputs": outs[:-1] + ["?"], "hideRule": True}, {"k": "functionmachine", "input": L, "rules": [f"{op} {k}"], "output": "?"}, MULT(k, L) if op == "×" else JMP(0, L, [[L, a, f"{op}{k}"]])], "the rule and the missing output",
             [say_first, f"Check: {ins[1]} {op} {k} = {outs[1]}. The rule is {w} {k}.", f"Use the rule: {L} {op} {k} = {a}. The missing output is {a}."], "One rule must work for every pair of numbers.", ["Look from In to Out.", "The rule works every time.", f"The missing output is {a}."], f"Looks along the row, not from In to Out." if op == "×" else f"Adds {k}: {L} + {k} = {L + k}.",
             ["Make In with cubes. Change it to make Out.", "Try the same rule on the next pair."], ["Draw an arrow from each In to its Out.", "Write the rule on the arrow."], svg=iotable(ins, outs[:-1] + [None], write=False), work=fr(pick(*(["add 10", "multiply by 6"] if op == "×" else [f"divide by 2", f"subtract {k}"]))) + frs("Missing output: {B}"), keep=[tb("?"), with_eq(tb("?"), f"{op} {k}"), with_eq(tb(str(a)), f"{L} {op} {k} = [{a}]")], ask="How does In change to Out?")


def cmp_area(src, prompt, maps, sizes, ask_, ans, work, tools, last, wrong):
    L_ = "ABC"[:len(sizes)]; three = len(sizes) == 3
    return P(src, prompt, ans, tools, "which shape has the greater area" if not three else "the order of the 3 areas", ["The area is the number of squares inside.", "Count the squares: " + ", ".join(f"{l} has {s}" for l, s in zip(L_, sizes)) + ".", last], "Count the squares. A long shape is not always bigger.", ["Area is the space inside.", "Count the squares.", ask_],
             wrong, ["Cover each shape with square tiles.", "Count the tiles. Compare the 2 numbers." if not three else "Count the tiles. Put the numbers in order."], ["Put a dot in each square as you count.", "Write the number under each shape."], svg=shapes(*maps, labels=list(L_), cell=36, gap=44), work=work,
             keep=[OWN, TB(["Shape", "Squares"], [[l, str(s)] for l, s in zip(L_, sizes)]), TB(["Shape", "Squares"], [[l, str(s)] for s, l in sorted(zip(sizes, L_), reverse=not three)])], ask="Around the shape, or inside the shape?")


def halve2(src, t):
    a, b = t // 2, t // 4
    return P(src, f"Halve {t}. Then halve again. Find {t} ÷ 4.", f"{t} ÷ 2 = {a}; {a} ÷ 2 = {b}; {t} ÷ 4 = {b}", [SHARE(t, 4), EG(4, b, t), ARR(4, b, showTotal=True)], f"{t} ÷ 4", [f"Halve {t}: {t} ÷ 2 = {a}.", f"Halve again: {a} ÷ 2 = {b}.", f"Halving 2 times makes 4 equal parts, so {t} ÷ 4 = {b}."], "To divide by 4, halve and then halve again.", [f"Half of {t} is {a}.", f"Half of {a} is {b}.", f"{t} ÷ 4 = {b}."],
             f"Halves only 1 time: {a}.", [f"Share {t} cubes into 2 groups.", "Share each group into 2 groups again."], ["Draw a bar with 2 equal parts.", "Cut each part into 2 equal parts."], work=frs(f"{t} ÷ 2 = " + "{B}", "{B} ÷ 2 = {B}", f"{t} ÷ 4 = " + "{B}"), keep=[bar_n(2, a, a, t), bar_n(4, b, b, t), with_eq(bar_n(4, b, b, t), f"{t} ÷ 4 = [{b}]")], ask="How many equal groups do we need?")


def some_parts(src, d, n, prompt, pic, ch, goal, what, end, s2, wrong, own):
    return P(src, prompt, F(n, d), [FC(d, n), FB(d, n), FL([d], marks=[F(n, d)])], goal, [f"Count all the equal {what}: {d}. That is the bottom number.", s2, end], "The bottom number counts all the equal parts. The top number counts the parts we want.",
             [f"{d} equal {what} in all.", f"We want {n} {what}.", end if len(end.split()) < 8 else f"It is {F(n, d)}."], wrong, [f"Fold paper into {d} equal parts.", f"Shade {n} parts."], [f"Draw a bar with {d} equal parts.", f"Shade {n} parts."], svg=pic, work=choices(ch), keep=own, ask="How many equal parts are there in all?")


def hours(src, h, m, prompt):
    t = h * 60 + m; hop = [[60 * i, 60 * i + 60, "+60"] for i in range(h)] + ([[60 * h, t, f"+{m}"]] if m else [])
    ste = [f"1 hour is 60 minutes. There are {h} hours, so multiply: {h} × 60.", f"{h} × 6 = {h * 6}, so {h} × 60 = {h * 60}.", f"{h} hours = {t} minutes."] if not m else ["1 hour is 60 minutes.", f"{h} hours: {h} × 60 = {h * 60} minutes.", f"Add the {m} minutes: {h * 60} + {m} = {t}. The movie is {t} minutes long."]
    P_ = [(60, 60)] * h + ([(m, m)] if m else [])
    return P(src, prompt, f"{t} minutes", [EQUAL(h, 60), {"k": "convert", "pair": "h-min", "rows": list(range(1, h + 1))}, STICK(60, h)] if not m else [BAR([60] * h + [m], "?", answer=t), JMP(0, t, hop), TAB1(["Part", "Minutes"], [[f"{h} hours", f"{h} × 60 = {h * 60}"], [f"{m} minutes", f"{m}"], ["in all", f"{h * 60} + {m} = {t}"]], [f"{h} hours is {h} × 60 = |{h * 60} minutes|.", f"There are |{m} more minutes|.", f"Add: {h * 60} + {m} = [{t}] minutes."], "1 hour is 60 minutes.", f"{t} minutes in all.")],
             "how many minutes there are", ste, "60 minutes make 1 hour.", ["1 hour is 60 minutes.", f"{h} hours is {h * 60} minutes.", f"There are {t} minutes in all."], f"Uses 100 minutes for 1 hour: {h * 100 + m}.", [f"Turn the long hand all the way around {h} times.", "Count 60 for each turn."], [f"Draw {h} circles. Write 60 in each one." , "Count in 60s."],
             work=fr("{B} minutes"), keep=[bar_p(P_, "?"), bar_p(P_, "?"), bar_p(P_, t)], ask="How many minutes are in 1 hour?")


def by10(src, t, prompt, unit=""):
    q = t // 10; u = f" {unit}" if unit else ""; pv = {"k": "pv", "cols": "H T O", "rows": [f"{t}", f"{q}"], "move": [0, 1]}
    return P(src, prompt, f"{t} ÷ 10 = {q}{u}" if unit else f"{q}", [{"k": "pvslide", "n": t, "op": "÷", "by": 10}, PV(t), TAB1(["Part", "Tens"], [[f"{t // 100 * 100}", f"{t // 10 // 10 * 10} tens"], [f"{t % 100}", f"{q % 10} tens"], [f"{t}", f"{q} tens"]], [f"{t // 100 * 100} is |{t // 100 * 10} tens|.", f"{t % 100} is |{q % 10} tens|.", f"{t // 100 * 10} + {q % 10} = {q}. There are [{q}] tens."], f"To divide by 10 is to count the tens.", f"{t} ÷ 10 = {q}.")], f"how many {unit} there are" if unit else f"{t} ÷ 10",
             [f"There are {t} in all. Make groups of 10, so divide: {t} ÷ 10." if unit else f"{t} is {t // 100} hundreds and {t % 100 // 10} tens. That is {q} tens.", "Each digit moves 1 place to the right.", f"{t} ÷ 10 = {q}." + (f" There are {q} {unit}." if unit else "")], "Dividing by 10 makes each digit 10 times smaller.",
             [f"{t} is {q} tens.", "Each digit moves 1 place right.", f"There are {q} {unit}." if unit else f"{t} ÷ 10 = {q}."], f"Moves only 1 digit: {t // 100}0{t % 100 // 10}.", [f"Make {t} with tens rods.", f"Count the rods: {q}."], ["Write the number in the H, T, O chart.", "Move each digit 1 place to the right."],
             work=fr("{B} ÷ {B} = {B}") if unit else fr(f"{t} ÷ 10 = " + "{B}"), keep=[E1(f"{t} ÷ 10 = ?")] + [pv, with_eq(pv, f"{t} ÷ 10 = [{q}]")], ask="Do we make more, or do we make groups?")


def arrow_at(src, hi, n, v):
    st = hi // n; k = v // st
    return P(src, "Write the number the arrow points to.", C(v), [JMP(0, hi, [[i * st, i * st + st, f"+{st}"] for i in range(k)]), STICK(st, k), MRK(0, hi, st, v)], "the number at the arrow",
             [f"There are {n} equal spaces from 0 to {C(hi)}.", f"Each space is {C(hi)} ÷ {n} = {st}.", f"Count {k} spaces in {st}s. The arrow points to {C(v)}."], "Find what 1 space is worth first. Then count.", [f"{n} equal spaces.", f"Each space is {st}.", f"The arrow is at {C(v)}."], f"Writes {k}: counts the marks in ones." if k * 10 != v else f"Writes {k * 10 + 10}: counts each space as 10.",
             [f"Fold a strip into {n} equal parts.", f"Write the numbers: count in {st}s."], ["Count the spaces. Write how much each one is worth.", "Write the number at each mark."], svg=nline(0, hi, n, arrows=[k], w=460, fs=28), work=fr("{B}"),
             keep=[LN(0, hi, st, lab="ends"), LN(0, hi, st, lab="ends", jumps=[[i * st, i * st + st, f"+{st}"] for i in range(k)]), LN(0, hi, st, lab="ends", jumps=[[i * st, i * st + st, f"+{st}"] for i in range(k)], pts=[[v, C(v), "b"]])], ask="How many equal spaces are there?")


def circles_for(src, cats, vals, i, key, what, prompt):
    """a picture graph with 1 empty row: how many dots go in it"""
    v = vals[i]; q = v // key; sh = list(vals); sh[i] = None; tb = lambda x: TB(["", "Dots"], [[c, "●" * (w // key) if j != i else x] for j, (c, w) in enumerate(zip(cats, vals))], first=True); w_ = what if what == "children" else what + "s"
    return P(src, prompt, f"{q} dots", [GROUP(v, key), JMP(0, v, [[key * j, key * j + key, f"+{key}"] for j in range(q)]), TAB1(["Look at", "Number"], [["1 dot", f"{key}"], ["all", f"{v}"], ["dots", f"{v} ÷ {key} = {q}"]], [f"Read the key: 1 dot is |{key}|.", f"We need to show |{v}|.", f"Make groups of {key}: {v} ÷ {key} = [{q}]."], f"Each dot is {key}, not 1.", f"Draw {q} dots.")], "how many dots we draw", [f"Read the key: 1 dot is {key} {w_}.", f"Make groups of {key}, so divide: {v} ÷ {key}.", f"{v} ÷ {key} = {q}. Draw {q} dots."], f"Each dot is {key} {w_}, not 1.",
             [f"1 dot is {key}.", f"Count in {key}s to {v}.", f"We draw {q} dots."], f"Draws {v} dots: does not read the key.", [f"Use 1 counter for each {key}.", f"Count in {key}s to {v}. Count the counters."], ["Draw the dots in the empty row.", f"Count in {key}s as you draw."], svg=picgraph(cats, sh, key=key, what="child" if what == "children" else what, per=max(vals) // key + 1, r=19, fs=24, lab_w=110, gap=9), work=fr("{B} dots"),
             keep=[OWN, tb("?"), with_eq(tb("●" * q), f"{v} ÷ {key} = [{q}]")], ask="What is 1 dot worth?")


def sides(src, pts, S, unit, prompt, pic, wrong=None, miss=None, ask="How many sides does the shape have?", why="The perimeter is all the way around the shape."):
    """a polygon with a number on each side: the perimeter, or (miss = the index of the side) 1 missing side"""
    p = sum(S); how = " + ".join(map(str, S)); top = max(y for x, y in pts); lab = lambda q: [f"{v} {unit}" if i != miss or q else "?" for i, v in enumerate(S)]; sh = lambda on, q=False: {"k": "shape", "shapes": [{"p": [[x, top - y] for x, y in pts], "sides": lab(q), "trace": on}]}; al = list(range(len(S)))
    if miss is None:
        return P(src, prompt, f"{p} {unit}", [{"k": "perimeter", "sides": S, "show": "perimeter", "units": unit}, BAR(S, "?", unit=unit, answer=p), around(S)], "the perimeter of the shape", [f"There are {len(S)} sides: {', '.join(map(str, S[:-1]))} and {S[-1]}.", f"Add each side once: {how}.", f"The perimeter is {p} {unit}."], why,
                 ["Go all the way around.", "Add each side once.", f"The perimeter is {p} {unit}."], wrong or f"Forgets 1 side: {p - S[-1]}.", ["Put a string all the way around the shape.", "Measure the string."], ["Put a dot at the corner where you start.", "Check off each side as you add it."], svg=pic, work=fr("{B} " + unit), keep=[sh([0]), sh(al), with_eq(sh(al), f"[{p}] {unit}")], ask=ask)
    K = [v for i, v in enumerate(S) if i != miss]; k = sum(K); m = S[miss]
    return P(src, prompt, f"{m} {unit}", [BAR(K + ["?"], p, unit=unit, answer=m), JMP(0, p, [[k, p, f"+{m}"]]), TAB1(["Sides", "Length"], [["the sides we know", f"{k} {unit}"], ["all the way around", f"{p} {unit}"], ["missing side", f"{p} − {k} = {m}"]], [f"Add the sides we know: {' + '.join(map(str, K))} = |{k}|.", f"The perimeter is |{p}|.", f"Subtract: {p} − {k} = [{m}] {unit}."], "All the sides together make the perimeter.", f"The missing side is {m} {unit}.")], "the length of the missing side", [f"Add the sides we know: {' + '.join(map(str, K))} = {k}.", f"The perimeter is {p}. Subtract: {p} − {k} = {m}.", f"The missing side is {m} {unit}."], "All the sides together make the perimeter.",
             ["Add the sides we know.", "Subtract from the perimeter.", f"The missing side is {m} {unit}."], f"Writes {k}: adds the sides and stops.", [f"Cut a string of {p} {unit}.", "Fold off each side we know. Measure what is left."], [f"Draw a bar. Write {p} on top.", "Write the sides in the bar. Put a ? on the last part."], svg=pic, work=fr("{B} " + unit), keep=[sh([i for i in al if i != miss]), bar_p([(v, v) for v in K] + [(m, "?")], p), with_eq(sh(al, True), f"[{m}] {unit}")], ask="Do we know the perimeter, or do we find it?")


def bars_show(src, n, d):
    w = -(-n // d); it = [[d, d, None]] * (n // d) + ([[n % d, d, None]] if n % d else [])
    return P(src, "Each bar is 1 whole. What fraction is shaded?", F(n, d), [{"k": "mixedfrac", "num": n, "den": d}, {"k": "fractionbar", "den": d, "shaded": n, "bars": w, "label": F(n, d)}, {"k": "numberline", "from": 0, "to": w, "den": d, "labels": "ends", "marks": [{"at": F(n, d), "show": "?"}]}], "the fraction that is shaded",
             [f"1 whole bar has {d} equal parts. That is the bottom number.", f"Count all the shaded parts: {n}. That is the top number.", f"The fraction is {F(n, d)}. It is more than 1 whole."], "The bottom number counts the parts in 1 whole, not in all the bars.", [f"{d} parts in 1 whole.", f"{n} parts are shaded.", f"The fraction is {F(n, d)}."],
             f"Writes {F(n, d * w)}: counts the parts in all the bars.", [f"Fold {w} strips into {d} equal parts each.", f"Shade {n} parts."], [f"Draw {w} bars with {d} equal parts each.", f"Shade {n} parts."], svg=NC(fbars([R(d, min(d, n - i * d), lab=None) for i in range(w)], unit=300, h=56, gap=16, label=False)), work=choices([F(n, d), F(n, d * w), F(d, n)]),
             keep=[with_eq(OWN, f"{d} parts in 1 whole"), with_eq(OWN, f"{n} shaded parts"), with_eq(OWN, f"[{F(n, d)}]")], ask="How many parts make 1 whole?")


def halves_in(src, w, d, word, prompt, unit):
    n = w * d; pic = {"k": "pie", "pies": [{"parts": [[1, "", "o"] for _ in range(d)]} for _ in range(w)]}
    return P(src, prompt, f"{n} {word}, {F(n, d)}", [TAB1(["Look at", "Number"], [[f"1 {unit}", f"{d} {word}"], [f"{w} {unit}s", f"{w} × {d} = {n} {word}"], ["fraction", F(n, d)]], [f"1 {unit} is |{d} {word}|.", f"{w} {unit}s are {w} × {d} = |{n} {word}|.", f"{n} parts, and each part is 1 of {d}: [{F(n, d)}]."], f"The bottom number stays {d}.", f"{n} {word} is {F(n, d)}."), JMP(0, n, [[i * d, i * d + d, f"+{d}"] for i in range(w)]), EQUAL(w, d)], f"how many {word} there are and the fraction", [f"1 {unit} is {d} {word}.", f"There are {w} {unit}s, so multiply: {w} × {d} = {n}.", f"There are {n} {word}. The fraction is {F(n, d)}."], f"The bottom number stays {d}: each part is still 1 of {d}.",
             [f"1 whole is {d} {word}.", f"{w} groups of {d}.", f"There are {n} {word}: {F(n, d)}."], f"Adds: {w} + {d} = {w + d}.", [f"Cut {w} paper circles into {d} equal parts.", "Count all the parts."], [f"Draw {w} circles. Cut each one into {d} equal parts.", "Count the parts."], work=fr("{B} " + word) + choices([F(n, d), F(d, n), F(w, d)]),
             keep=[pic, with_eq(pic, f"{w} × {d} = {n}"), with_eq(pic, f"{n} {word} = [{F(n, d)}]")], ask=f"How many {word} are in 1 {unit}?")


def doubles(src, a):
    x = [a * 2, a * 4, a * 8]
    return P(src, "Use doubles to find the answers.", f"{a} × 2 = {x[0]}; {a} × 4 = {x[1]}; {a} × 8 = {x[2]}", [TAB1(["Fact", "Answer"], [[f"{a} × 2", str(x[0])], [f"{a} × 4", str(x[1])], [f"{a} × 8", str(x[2])]], [f"{a} × 2 = |{x[0]}|.", f"Double {x[0]}: {a} × 4 = |{x[1]}|.", f"Double {x[1]}: {a} × 8 = [{x[2]}]."], "4 is double 2. 8 is double 4.", f"{a} × 8 = {x[2]}."), ARR(a, 8, showTotal=True), JMP(0, x[2], [[0, x[0], f"+{x[0]}"], [x[0], x[1], f"+{x[0]}"], [x[1], x[2], f"+{x[1]}"]])], "the 3 answers",
             [f"{a} × 2 = {x[0]}.", f"4 is double 2, so double {x[0]}: {a} × 4 = {x[1]}.", f"8 is double 4, so double {x[1]}: {a} × 8 = {x[2]}."], "When one number is 2 times as big, the answer is 2 times as big.", ["Start with the 2s fact.", "Double it. Double it again.", f"{a} × 8 = {x[2]}."], f"Adds 4 each time, not double.", [f"Make {a} rows of 2 cubes.", "Double each row. Then double again."], [f"Draw {a} rows of 2 dots.", "Double the rows. Count again."],
             svg=arr(a, 2, r=12, gap=8), work=frs(f"{a} × 2 = " + "{B}", f"{a} × 4 = " + "{B}", f"{a} × 8 = " + "{B}"), keep=[with_eq(AR(a, 2), f"{a} × 2 = {x[0]}"), with_eq(AR(a, 4, cuts=[2]), f"{a} × 4 = {x[1]}"), with_eq(AR(a, 8, cuts=[4]), f"{a} × 8 = [{x[2]}]")], ask="Which answer do you know first?")


def double_fact(src, a, b):
    """a × b is known: find (2a) × b"""
    s, A = a * b, 2 * a; t = 2 * s
    return P(src, f"There are {s} dots in {a} rows of {b}. How many dots are in {A} rows of {b}?", f"{t} dots", [BAR([s, s], "?", answer=t), ARR(A, b, showTotal=True), MULT(b, A)], f"{A} × {b}", [f"{A} is double {a}.", f"So {A} × {b} is double {s}: {s} + {s}.", f"{s} + {s} = {t}. There are {t} dots."], "2 times as many groups makes 2 times the answer.",
             [f"{A} is double {a}.", f"So double {s}.", f"There are {t} dots."], f"Adds {a}: {s} + {a} = {s + a}.", [f"Make {a} rows of {b} counters.", f"Make {a} more rows. Count all the rows: {A}."], [f"Draw 2 bars. Write {s} in each one.", "Add the 2 bars."], svg=arr(a, b, r=13, gap=8), work=fr("{B} dots"), keep=[AR(a, b, side=f"{a}", top=f"{b}"), AR(A, b, rcuts=[a]), with_eq(bar_n(2, s, s, t), f"{A} × {b} = [{t}]")], ask=f"How does {a} change to {A}?")


def split_squares(src, r, c, g, prompt):
    t = r * c; q = t // g; p = share(src, t, g, prompt, "squares", "in each part"); p["svg"] = NC(area(r, c, s=42))
    p["_r"]["steps"]["keep"] = [OWN, bar_n(g, q, "?", t), with_eq(GP(r, c, cuts=[c // g * i for i in range(1, g)]), f"{t} ÷ {g} = [{q}]")]; return p


def together(src, prompt, a, b, unit, goal, end, names):
    t = a + b
    return P(src, prompt, f"{t} {unit}", [BAR([a, b], "?", answer=t), COL("+", a, b), JMP(0, t, [[0, a, f"+{a}"], [a, t, f"+{b}"]])], goal, [f"The 2 parts are {a} {unit} and {b} {unit}.", f"Put them together, so add: {a} + {b}.", f"{a} + {b} = {t}. {end}"], "When we know the 2 parts, we add to find the whole.", ["We know the 2 parts.", "Put together, so add.", f"The total is {t} {unit}."], f"Subtracts: {max(a, b)} − {min(a, b)} = {abs(a - b)}.",
             [f"Use 1 strip for the {names[0]} and 1 strip for the {names[1]}.", "Join the strips."], ["Draw 1 bar with 2 parts.", "Put a ? on the whole bar."], svg=bar([(a, str(a)), (b, str(b))], whole="?", w=420, h=62), work=fr("{B} " + unit), ask="Do we put together or take away?")


def kg_more(src, n1, a, n2, b, prompt):
    (k1, g1), (k2, g2) = a, b; k, g = k1 - k2, g1 - g2; A, B_ = f"{k1} kg {g1} g", f"{k2} kg {g2} g"; bar2 = lambda q: {"k": "bar", "rows": [{"lab": n1, "parts": [[k1 * 1000 + g1, A, "b"]]}, {"lab": n2, "parts": [[k2 * 1000 + g2, B_, "o"], [k * 1000 + g, q, "w", "d"]]}]}
    return P(src, prompt, f"{k} kg {g} g", [TAB1(["Part", "Answer"], [["kg", f"{k1} − {k2} = {k}"], ["g", f"{g1} − {g2} = {g}"], ["in all", f"{k} kg {g} g"]], [f"Subtract the kilograms: {k1} − {k2} = |{k}|.", f"Subtract the grams: {g1} − {g2} = |{g}|.", f"Write both: [{k} kg {g} g]."], "Kilograms with kilograms. Grams with grams.", f"{k} kg {g} g."), {"k": "barmodel", "mode": "partwhole", "whole": A, "parts": [B_, "?"], "unit": "kg"}, BOX([[f"{k1} − {k2} = {k}", 0, f"The kilograms are {k1} and {k2}"], [f"{g1} − {g2} = {g}", 1, f"The grams are {g1} and {g2}"]], ["kg", "g"], "Is it [kilograms] or [grams]?", "Kilograms with kilograms. Grams with grams.", f"{k} kg {g} g")], f"how much heavier the {n1.lower()} is",
             ["Find the difference, so subtract.", f"Kilograms: {k1} − {k2} = {k}. Grams: {g1} − {g2} = {g}.", f"The {n1.lower()} is {k} kg {g} g heavier."], "Subtract kilograms from kilograms and grams from grams.", ["How much heavier? Subtract.", "Grams first. Then kilograms.", f"It is {k} kg {g} g heavier."], f"Adds: {k1 + k2} kg {g1 + g2} g.", [f"Use a long strip for the {n1.lower()} and a short strip for the {n2.lower()}.", "Point to the extra part."], ["Draw 2 bars from the same start.", "Put a ? on the extra part."],
             svg=cmpbars(k1 * 1000 + g1, k2 * 1000 + g2, A, B_, n1, n2, diff="?", w=360, h=56, nw=100), work=fr("{B} kg {B} g"), keep=[bar2("?"), bar2("?"), bar2(f"{k} kg {g} g")], ask="Do we put together or compare?")


# ------------------------------------------------------------ days 20 to 24
WR = lambda s: s.replace("<svg ", '<svg data-write="1" ', 1)


def pick_multiples(src, nums, k):
    ok = [n for n in nums if n % k == 0]; no = [n for n in nums if n % k]; a = ", ".join(map(str, ok[:-1])) + f" and {ok[-1]}"
    return P(src, f"Circle all the multiples of {k}.", a, [JMP(0, ok[-1], [[x, y, f"{(y - x) // k} groups of {k}"] for x, y in zip([0] + ok, ok)]), {"k": "hundred", "multiples": k, "window": [1, 30]}, TAB1(["Number", f"In the {k}s?"], [[f"{n}", f"{n // k} × {k}, yes" if n % k == 0 else "no"] for n in nums], [f"{n} = {n // k} × {k}. |Yes|." if n % k == 0 else f"{n} is between {n // k * k} and {n // k * k + k}. |No|." for n in nums[:-1]] + [f"{nums[-1]} = {nums[-1] // k} × {k}. |Yes|. Circle [{a}]."], f"A multiple of {k} is {k} times a whole number.", f"{a}.")], f"all the multiples of {k}",
             [f"Count in {k}s: {', '.join(str(k * i) for i in range(nums[0] // k, nums[-1] // k + 1))}.", "Circle the numbers that we say.", f"The multiples of {k} are {a}."], f"A multiple of {k} makes equal groups of {k} with 0 left over.", [f"Count in {k}s.", "Circle the numbers we say.", f"{a}."], f"Circles {no[0]}: does not count in {k}s." if len(no) else "",
             [f"Take counters for each number.", f"Make groups of {k}. Are there any left over?"], [f"Write the {k}s in a row.", "Check off each number you find."], work=fr(pick(*map(str, nums))), keep=[LN(k * (nums[0] // k), nums[-1], k), LN(k * (nums[0] // k), nums[-1], k, pts=[[n, f"{n}", "b"] for n in ok]), with_eq(LN(k * (nums[0] // k), nums[-1], k, pts=[[n, f"{n}", "b"] for n in ok]), "circle " + " ".join(f"[{n}]" for n in ok))], ask=f"What numbers do we say when we count in {k}s?")


def boxes_row(vals, w=84, h=70, fs=34):
    """a row of numbers in boxes; None = an empty box to write in"""
    from defs._cc_b3 import T as TX
    b = "".join(f'<rect x="{6 + i * (w + 12)}" y="6" width="{w}" height="{h}" rx="{5 if v is None else 10}" fill="{"white" if v is None else "#fde3c6"}" stroke="#222" stroke-width="2.5"/>' + ("" if v is None else TX(6 + i * (w + 12) + w / 2, 6 + h * .67, v, fs)) for i, v in enumerate(vals))
    return WR(svg._svg(len(vals) * (w + 12), h + 12, b))


def count_on(src, k, start, n, blank):
    V = [start + k * i for i in range(n)]; B = [V[i] for i in blank]; a = f"{B[0]} and {B[1]}"; jm = lambda m: [[V[i], V[i + 1], f"+{k}"] for i in range(m)]
    return P(src, f"Count in {k}s. Write the missing numbers.", a, [JMP(V[0], V[-1], jm(n - 1), V), BOX([[f"{B[0]}", 0, f"{V[blank[0] - 1]} + {k} = {B[0]}"], [f"{B[1]}", 1, f"{V[blank[1] - 1]} + {k} = {B[1]}"]], ["first box", "last box"], f"What is {k} more than [the number before]?", f"Each number is {k} more.", a), TAB1(["Before", "Add", ][:1] + ["Next"], [[f"{V[i - 1]}", f"{V[i - 1]} + {k} = {V[i]}"] for i in blank], [f"{V[blank[0] - 1]} comes before. {V[blank[0] - 1]} + {k} = |{B[0]}|.", f"{V[blank[1] - 1]} comes before. {V[blank[1] - 1]} + {k} = |{B[1]}|. Write [{a}]."], f"Each number is {k} more.", f"{a}.")], "the 2 missing numbers",
             [f"Each number is {k} more than the one before.", f"{V[blank[0] - 1]} + {k} = {B[0]}.", f"{V[blank[1] - 1]} + {k} = {B[1]}. The missing numbers are {a}."], f"When we count in {k}s, we add {k} each time.", [f"Add {k} each time.", "Look at the number before.", f"The numbers are {a}."], f"Adds 1: writes {V[blank[0] - 1] + 1}.",
             [f"Put {k} more counters in the pile each time.", "Say the new number."], ["Draw a jump from each number to the next.", f"Write +{k} on each jump."], svg=boxes_row([None if i in blank else v for i, v in enumerate(V)]), keep=[LN(V[0], V[-1], k, jumps=jm(1)), LN(V[0], V[-1], k, jumps=jm(blank[0])), with_eq(LN(V[0], V[-1], k, jumps=jm(n - 1)), f"[{B[0]}] and [{B[1]}]")], ask="How much bigger is the next number?")


def column_blanks(src, c, rows, blanks):
    """the missing numbers in 1 column of the multiplication chart"""
    A = [r * c for r in blanks]; a = f"{A[0]} and {A[1]}"; tb = lambda full: TB(["×", f"{c}"], [[f"{r}", f"{r * c}" if full or r not in blanks else "?"] for r in range(1, rows + 1)], first=True)
    return P(src, f"Write the missing numbers in the {c} column.", a, [MULT(c, blanks[1]), JMP(0, rows * c, [[c * i, c * i + c, f"+{c}"] for i in range(rows)]), TAB1(["Row", f"The {c} column"], [[f"{r}", f"{r} × {c} = {r * c}"] for r in blanks], [f"Row {blanks[0]}: {blanks[0]} × {c} = |{A[0]}|.", f"Row {blanks[1]}: {blanks[1]} × {c} = |{A[1]}|. Write [{a}]."], f"The {c} column goes up by {c} each time.", f"{a}.")], f"the 2 missing numbers in the {c} column",
             [f"The {c} column goes up by {c} each time.", f"Row {blanks[0]}: {blanks[0]} × {c} = {A[0]}.", f"Row {blanks[1]}: {blanks[1]} × {c} = {A[1]}. The missing numbers are {a}."], "Each number in the chart is its row times its column.", [f"The numbers go up by {c}.", "Row times column.", f"The numbers are {a}."], f"Adds 1 to the number above: {A[0] - c + 1}.", [f"Make rows of {c} counters.", "Count all the counters after each row."], [f"Point down the {c} column.", f"Say the numbers: count in {c}s."],
             svg=mchart(rows=range(1, rows + 1), cols=range(1, 7), cell=38, blanks={(r, c) for r in blanks}, hl_col=c), work=fr("Row " + f"{blanks[0]}: " + "{B}") + fr(f"Row {blanks[1]}: " + "{B}"), keep=[tb(False), with_eq(tb(False), f"{blanks[0]} × {c} = {A[0]}"), tb(True)], ask="What changes when we go down the column?")


def odd_even(src, a, b):
    t = a * b; w = "odd" if t % 2 else "even"; z = lambda n: "odd" if n % 2 else "even"
    return P(src, f"Is the answer to {a} × {b} odd or even? Circle it.", w, [TAB1(["Number", "Odd or even"], [[f"{a}", z(a)], [f"{b}", z(b)], [f"{a} × {b} = {t}", w]], [f"{a} is |{z(a)}|.", f"{b} is |{z(b)}|.", f"{a} × {b} = {t}. {t} is [{w}]."], "Odd times odd is odd.", f"{t} is {w}."), BOX([[f"{a}", int(a % 2 == 0), f"{a} does not make pairs"], [f"{b}", int(b % 2 == 0), f"{b} does not make pairs"], [f"{t}", int(t % 2 == 0), f"{a} × {b} = {t}, and 1 of {t} has no partner"]], ["odd", "even"], "Can we make [pairs] with 0 left over?", "Odd times odd is odd.", w), TAB1(["Look at", "Number"], [["all", f"{a} × {b} = {t}"], ["pairs", f"{t // 2}"], ["left over", f"{t % 2}"], ["so it is", w]], [f"{a} × {b} = |{t}|.", f"{t // 2} pairs make {t // 2 * 2}: |{t // 2} pairs|.", f"There is |{t % 2}| left over.", f"1 left over, so {t} is [{w}]."], "An odd number has 1 left over when we make pairs.", f"{t} is {w}.")], f"if {a} × {b} is odd or even",
             [f"{a} is {z(a)}. {b} is {z(b)}.", f"{a} × {b} = {t}.", f"{t} does not make pairs, so the answer is {w}."], "Odd times odd is always odd.", [f"{a} and {b} are both odd.", "Odd times odd is odd.", f"{t} is odd."], "Circles even: does not check the 2 numbers.", [f"Make {a} rows of {b} counters.", "Make pairs. Is 1 counter left over?"], [f"Draw {a} rows of {b} dots.", "Circle the dots in pairs."], svg=arr(a, b, r=14, gap=8), work=fr(pick("odd", "even")), keep=[OWN, with_eq(OWN, f"{a} × {b} = {t}"), with_eq(OWN, f"{t} is [{w}]")], ask="What is an odd number?")


def clock24(src, h, m, prompt):
    H = h + 12; t, z = f"{h}:{m:02d} p.m.", f"{H}:{m:02d}"
    return P(src, prompt, z, [CLK(f"{h}:{m:02d} p.m."), TAB1(["Part", "Time"], [["hour", f"{h} + 12 = {H}"], ["minutes", f"{m:02d}"], ["24-hour time", z]], [f"It is p.m., so add 12 to the hour: {h} + 12 = |{H}|.", f"The minutes stay the same: |{m:02d}|.", f"Write the time: [{z}]."], "After noon we add 12 to the hour.", f"{t} is {z}."), JMP(0, 24, [[h, H, "+12"]], [0, h, 12, H, 24])], f"{t} on the 24-hour clock", ["It is p.m., so the time is after noon.", f"Add 12 to the hour: {h} + 12 = {H}.", f"The minutes stay the same. {t} is {z}."], "The 24-hour clock does not start again at noon. It goes on: 13, 14, 15 ...",
             ["p.m. is after noon.", "Add 12 to the hour.", f"The time is {z}."], f"Writes {h:02d}:{m:02d}: forgets to add 12.", [f"Set a clock to {h}:{m:02d}.", "Go on from 12: 13, 14, 15 ... Stop at the hour."], ["Draw a clock. Write 13 to 24 outside the numbers.", "Read the outside number for the hour."], svg=clock(h, m, r=112), work=fr("{B} : {B}"), keep=[CLOCKP(h, m, t), LN(0, 24, 1, lab=[0, h, 12, H, 24], jumps=[[h, H, "+12"]]), CLOCKP(h, m, f"{t} = {z}")], ask="Is it a.m. or p.m.?")


def three(src, prompt, a, b, c, unit, s1, story=True):
    """a × b first, then × c"""
    x = a * b; t = x * c; u = f" {unit}" if unit else ""
    return P(src, prompt, f"{a} × {b} = {x}; {x} × {c} = {t}{u}", [ARR(a, b, showTotal=True), EQUAL(c, x), TAB1(["Step", "Answer"], [["first", f"{a} × {b} = {x}"], ["next", f"{x} × {c} = {t}"]], [f"{s1} {a} × {b} = |{x}|.", f"Multiply by the last number: {x} × {c} = [{t}]."], "We can multiply 3 numbers in any order.", f"{t}{u} in all.")], f"how many {unit} there are in all" if unit else prompt.split(".")[0].replace("Multiply ", ""), [f"{s1} {a} × {b} = {x}.", f"Then multiply by {c}: {x} × {c}.", f"{x} × {c} = {t}. " + (f"There are {t} {unit}." if unit else f"The answer is {t}.")], "We can multiply 3 numbers in any order. Pick an easy pair first.",
             ["Pick 2 numbers first.", "Then use the last number.", f"There are {t} {unit}." if unit else f"The answer is {t}."], f"Stops at {x}: uses only 2 of the numbers.", [f"Make {a} rows of {b} counters.", f"Make it {c} times. Count all the counters."], [f"Draw 1 array with {a} rows of {b}.", f"Draw it {c} times."], svg=trow([arr(a, b, r=9, gap=5)] * c, gap=40, letters=False) if story else "", work=frs(f"{a} × {b} = " + "{B}", "{B} × " + f"{c} = " + "{B}"), keep=[with_eq(AR(a, b), f"{a} × {b} = {x}"), bar_n(c, x, x, "?"), with_eq(bar_n(c, x, x, t), f"{x} × {c} = [{t}]")], ask="Which 2 numbers are easy to multiply first?")


def tens_fact(src, a, b):
    t = a * b; B0, T0 = b * 10, t * 10
    return P(src, f"{a} × {b} = {t}. Use this fact to find the answers.", f"{a} × {B0} = {T0}; {T0} ÷ {a} = {B0}", [EQUAL(a, B0), TAB1(["Fact", "Answer"], [[f"{a} × {b}", f"{t}"], [f"{a} × {B0}", f"{T0}"], [f"{T0} ÷ {a}", f"{B0}"]], [f"We know {a} × {b} = |{t}|.", f"{b} tens is {B0}. {a} × {B0} = |{T0}|.", f"Divide to go back: {T0} ÷ {a} = [{B0}]."], "10 times as big makes the answer 10 times as big.", f"{T0} ÷ {a} = {B0}."), SHARE(T0, a)], f"{a} × {B0} and {T0} ÷ {a}", [f"{B0} is {b} tens, so {a} × {B0} is {t} tens.", f"{t} tens is {T0}, so {a} × {B0} = {T0}.", f"Division goes back: {T0} ÷ {a} = {B0}."], "Multiplication and division use the same 3 numbers.",
             [f"{B0} is {b} tens.", f"{t} tens is {T0}.", f"{T0} ÷ {a} = {B0}."], f"Writes {t}: forgets the tens.", [f"Make {a} groups of {b} tens rods.", "Count in tens."], [f"Draw a bar with {a} equal parts.", f"Write {B0} in each part."], svg=NC(gbar(a, f"{B0}", "?")), work=frs(f"{a} × {B0} = " + "{B}", f"{T0} ÷ {a} = " + "{B}"), keep=[bar_n(a, B0, B0, "?"), bar_n(a, B0, B0, T0), with_eq(bar_n(a, B0, B0, T0), f"{T0} ÷ {a} = [{B0}]")], ask="What is the same in the 2 facts?")


def more_squares(src, rows, have, want):
    d = want - have; grid = [r.ljust(6, ".") for r in rows] + ["......"] * (3 - len(rows)); full = []; left = d
    return P(src, f"How many more squares make an area of {want} square units?", f"{d} squares", [BAR([have, "?"], want, answer=d), JMP(0, want, [[have, want, f"+{d}"]]), TAB1(["Squares", "Number"], [["now", f"{have}"], ["we need", f"{want}"], ["more", f"{want} − {have} = {d}"]], [f"Count the blue squares: |{have}|.", f"We need |{want}| squares.", f"Subtract: {want} − {have} = [{d}]."], "Each square is 1 square unit.", f"{d} more squares.")], f"how many more squares make an area of {want}", [f"Count the blue squares: {have}.", f"We need {want} squares in all, so subtract: {want} − {have}.", f"{want} − {have} = {d}. Shade {d} more squares."], "Each square is 1 square unit.",
             [f"There are {have} squares now.", f"We need {want} squares.", f"We need {d} more squares."], f"Writes {want}: does not count the squares we have.", [f"Put {have} tiles on the table.", f"Add tiles. Count on from {have} to {want}."], [f"Shade squares and count on from {have}.", f"Stop at {want}."], svg=gmap(grid, cell=38), work=fr("{B} more squares"), keep=[OWN, bar_p([(have, have), (d, "?")], want), with_eq(bar_p([(have, have), (d, d)], want), f"{have} + [{d}] = {want}")], ask="How many squares do we have now?")


def rows_of(src, t, r):
    q = t // r; p = share(src, t, r, f"A rectangle has an area of {t} square units. It has {r} equal rows. How many squares are in each row?", "squares", "in each row")
    p["_r"]["steps"]["keep"] = [OWN, OWN, with_eq(GP(r, q), f"{t} ÷ {r} = [{q}]")]; return p


def turn(src, a, b):
    t = a * b
    return P(src, f"{a} × {b} = {t}. Turn the array. What is {b} × {a}?", f"{t}", [ARR(b, a, showTotal=True), MULT(a, b), EG(b, a, t)], f"{b} × {a}", [f"{a} rows of {b} is {t}.", f"Turn the array: now there are {b} rows of {a}.", f"The dots are the same, so {b} × {a} = {t}."], "We can change the order of the numbers. The answer stays the same.", [f"{a} rows of {b} is {t}.", "Turn it. The dots stay.", f"{b} × {a} = {t}."], f"Adds: {b} + {a} = {a + b}.", [f"Make {a} rows of {b} counters on a tray.", "Turn the tray. Count again."], [f"Draw {a} rows of {b} dots.", "Turn the paper. Read the rows again."], svg=arr(a, b, r=14, gap=8), work=fr(f"{b} × {a} = " + "{B}"), keep=[OWN, AR(b, a), with_eq(AR(b, a), f"{b} × {a} = [{t}]")], ask="Does the number of dots change?")


def split_rows(src, a, b, r1):
    r2 = a - r1; x, y, t = r1 * b, r2 * b, a * b
    return P(src, f"Break {a} rows of {b} into {r1} rows and {r2} rows. Find {a} × {b}.", f"{r1} × {b} = {x}; {r2} × {b} = {y}; {x} + {y} = {t}", [BAR([x, y], "?", answer=t), TAB1(["Part", "Answer"], [[f"{r1} rows", f"{r1} × {b} = {x}"], [f"{r2} rows", f"{r2} × {b} = {y}"], ["all", f"{x} + {y} = {t}"]], [f"First part: {r1} × {b} = |{x}|.", f"Next part: {r2} × {b} = |{y}|.", f"Add the 2 parts: {x} + {y} = [{t}]."], "The 2 parts make the whole array.", f"{a} × {b} = {t}."), ARR(a, b, showTotal=True)], f"{a} × {b}", [f"First part: {r1} × {b} = {x}.", f"Next part: {r2} × {b} = {y}.", f"Add the parts: {x} + {y} = {t}. So {a} × {b} = {t}."], "We can break an array into 2 easy parts.", ["Find each part.", "Add the 2 parts.", f"{a} × {b} = {t}."], f"Finds only 1 part: {x}.", [f"Make {a} rows of {b} counters.", f"Put a string under row {r1}. Count each part."], [f"Draw {a} rows of {b} dots.", f"Draw a line under row {r1}."], svg=arr(a, b, r=13, gap=8), work=frs(f"{r1} × {b} = " + "{B}", f"{r2} × {b} = " + "{B}", "{B} + {B} = {B}"),
             keep=[with_eq(AR(a, b, rcuts=[r1], hr=list(range(r1))), f"{r1} × {b} = {x}"), with_eq(AR(a, b, rcuts=[r1], hr=list(range(r1, a))), f"{r2} × {b} = {y}"), with_eq(AR(a, b, rcuts=[r1]), f"{x} + {y} = [{t}]")], ask="Which 2 parts are easy to multiply?")


def order_units(src, ds):
    s = sorted(ds, reverse=True); a = ", ".join(F(1, d) for d in s); w = {2: "Halves", 5: "Fifths", 10: "Tenths"}
    return P(src, "Order from smallest to greatest.", a, [FL(sorted(ds)), FB(s[0], 1), FB(s[-1], 1)], "the order of the 3 fractions", ["Each fraction has 1 part.", f"More parts make smaller parts. {w[s[0]]} are the smallest parts.", f"The order is {a}."], "The more equal parts, the smaller each part is.", ["1 part of each bar.", "More parts, smaller parts.", ", then ".join(F(1, d) for d in s) + "."], f"Writes {', '.join(F(1, d) for d in sorted(ds))}: orders the bottom numbers.", [f"Fold 3 strips: {', '.join(map(str, sorted(ds)[:2]))} and {s[0]} equal parts.", "Shade 1 part of each. Put them in order."], ["Draw 3 bars of the same length.", "Shade 1 part of each bar."],
             svg=ordr([(1, d) for d in ds]), keep=[OWN, PF([[1, d, F(1, d)] for d in sorted(ds)]), DONE], ask="Which bar has the smallest parts?")


def pic_read(src, cats, vals, i, key, what, prompt):
    v = vals[i]; n = v // key; h = v % key; w = what + "s"; row_ = lambda j: "●" * (vals[j] // key) + ("◐" if vals[j] % key else ""); tb = lambda q: TB(["", "Circles", w], [[c, row_(j), q if j == i else ""] for j, c in enumerate(cats)], first=True)
    return P(src, prompt, f"{v} {w}", [BAR([key] * n + [h], "?", answer=v), JMP(0, v, [[key * j, key * j + key, f"+{key}"] for j in range(n)] + [[n * key, v, f"+{h}"]]), TAB1(["Circles", w], [[f"{n} whole circles", f"{n} × {key} = {n * key}"], ["half a circle", f"{h}"], ["in all", f"{n * key} + {h} = {v}"]], [f"{n} whole circles: {n} × {key} = |{n * key}|.", f"Half a circle is half of {key}: |{h}|.", f"{n * key} + {h} = [{v}] {w}."], f"1 circle is {key} {w}.", f"{v} {w}.")], f"the number for {cats[i]}", [f"Read the key: 1 circle is {key} {w}.", f"{n} whole circles: {n} × {key} = {n * key}. Half a circle is {h}.", f"{n * key} + {h} = {v}. There are {v} {w}."], f"Each circle is {key}. Half a circle is {h}.",
             [f"1 circle is {key}.", f"Half a circle is {h}.", f"There are {v} {w}."], f"Counts the circles as 1 each: {n + 1}.", [f"Put {key} cubes for each whole circle.", f"Put {h} cubes for the half circle. Count."], [f"Write {key} under each whole circle.", f"Write {h} under the half circle. Add."], svg=picgraph(cats, vals, key=key, what=what, per=max(vals) // key + 1, r=19, fs=22, lab_w=120, gap=9), work=fr("{B} " + w), keep=[OWN, OWN, with_eq(OWN, f"{n * key} + {h} = [{v}]")], ask="What is 1 circle worth?")


def pic_more(src, cats, vals, i, j, key, what, prompt):
    a, b = vals[i], vals[j]; d = a - b; w = what + "s"
    return P(src, prompt, f"{d} {w}", [CMPB(cats[i], a, cats[j], b), TAB1(["Row", w], [[cats[i], f"{a // key} × {key} = {a}"], [cats[j], f"{b // key} × {key} = {b}"], ["more", f"{a} − {b} = {d}"]], [f"Read {cats[i]}: {a // key} × {key} = |{a}|.", f"Read {cats[j]}: {b // key} × {key} = |{b}|.", f"Subtract: {a} − {b} = [{d}]."], f"1 circle is {key} {w}.", f"{d} more {w}."), JMP(0, a, [[b, a, f"+{d}"]])], f"how many more {w} {cats[i]} has", [f"Read {cats[i]}: {a // key} circles of {key} is {a}.", f"Read {cats[j]}: {b // key} circles of {key} is {b}.", f"Find the difference: {a} − {b} = {d}. There are {d} more {w}."], "How many more is the difference between the 2 rows.", ["Read the 2 rows.", "Find the difference.", f"There are {d} more {w}."], f"Counts circles: {a // key} − {b // key} = {d // key}.", [f"Put {key} cubes for each circle.", "Put the 2 rows side by side. Count the extra."], ["Write the number at the end of each row.", "Subtract the 2 numbers."],
             svg=picgraph(cats, vals, key=key, what=what, per=max(vals) // key + 1, r=19, fs=24, lab_w=110, gap=9), work=fr("{B} more " + w), keep=[OWN, OWN, {"k": "bar", "rows": [{"lab": cats[i], "parts": [[a, f"{a}", "b"]]}, {"lab": cats[j], "parts": [[b, f"{b}", "o"], [d, f"{d}", "w", "d"]]}]}], ask="What is 1 circle worth?")


def threes(src, a):
    x, y, z = a * 3, a * 6, a * 9
    return P(src, f"{a} × 3 = {x}. Use this fact to find the answers.", f"{a} × 6 = {y}; {a} × 9 = {z}", [JMP(0, z, [[0, x, f"+{x}"], [x, y, f"+{x}"], [y, z, f"+{x}"]]), BAR([x, x, x], "?", answer=z), TAB1(["Fact", "Answer"], [[f"{a} × 3", f"{x}"], [f"{a} × 6", f"{x} + {x} = {y}"], [f"{a} × 9", f"{y} + {x} = {z}"]], [f"We know {a} × 3 = |{x}|.", f"6 is 2 threes: {x} + {x} = |{y}|.", f"9 is 3 threes: {y} + {x} = [{z}]."], "Each time we add 3 more in each row.", f"{a} × 9 = {z}.")], f"{a} × 6 and {a} × 9", [f"6 is 2 threes, so {a} × 6 = {x} + {x} = {y}.", f"9 is 3 threes, so {a} × 9 = {y} + {x}.", f"{y} + {x} = {z}, so {a} × 9 = {z}."], "6 is 3 + 3. 9 is 3 + 3 + 3.", ["6 is 2 threes.", "9 is 3 threes.", f"{a} × 9 = {z}."], f"Adds 3 each time: {x + 3} and {x + 6}.", [f"Make {a} rows of 3 cubes.", "Put 3 more in each row. Do it again."], [f"Draw {a} rows of 3 dots.", "Draw 3 more dots in each row. Do it again."], svg=arr(a, 3, r=14, gap=8), work=frs(f"{a} × 6 = " + "{B}", f"{a} × 9 = " + "{B}"),
             keep=[with_eq(AR(a, 6, cuts=[3]), f"{a} × 6 = {y}"), AR(a, 9, cuts=[3, 6]), with_eq(AR(a, 9, cuts=[3, 6]), f"{a} × 9 = [{z}]")], ask="How many threes make 6?")


def part_divide(src, t, g, big, prompt="", unit=""):
    """a 2-digit number ÷ a 1-digit number: break it into 2 parts"""
    s = t - big; x, y, q = big // g, s // g, t // g; u = f" {unit}" if unit else ""
    return P(src, prompt or f"Break {t} into {big} and {s}. Find {t} ÷ {g}.", f"{big} ÷ {g} = {x}; {s} ÷ {g} = {y}; {x} + {y} = {q}{u}", [SHARE(t, g), TAB1(["Part", "Answer"], [[f"{big}", f"{big} ÷ {g} = {x}"], [f"{s}", f"{s} ÷ {g} = {y}"], [f"{t}", f"{x} + {y} = {q}"]], [f"First part: {big} ÷ {g} = |{x}|.", f"Next part: {s} ÷ {g} = |{y}|.", f"Add: {x} + {y} = [{q}]."], "Divide each part. Then add.", f"{t} ÷ {g} = {q}."), JMP(0, t, [[0, big, f"{x} groups of {g}"], [big, t, f"{y} groups of {g}"]])], f"{t} ÷ {g}" if not unit else f"how many {unit} there are for each one", [f"Break {t} into {big} and {s}.", f"Divide each part: {big} ÷ {g} = {x} and {s} ÷ {g} = {y}.", f"Add: {x} + {y} = {q}. So {t} ÷ {g} = {q}."], "Break the number into 2 parts that are easy to divide.", ["Break it into 2 parts.", "Divide each part.", f"{t} ÷ {g} = {q}."], f"Divides only 1 part: {x}.", [f"Make {t} with tens rods and ones cubes.", f"Share {big} into {g} groups. Then share {s}."],
             [f"Draw a bar with 2 parts: {big} and {s}.", f"Divide each part by {g}."], work=frs(f"{big} ÷ {g} = " + "{B}", f"{s} ÷ {g} = " + "{B}", "{B} + {B} = {B}"), svg=bar([(big, str(big)), (s, str(s))], whole=str(t), w=420, h=62), keep=[OWN, E1(f"{big} ÷ {g} = {x}", f"{s} ÷ {g} = {y}"), with_eq(bar_n(g, q, q, t), f"{x} + {y} = [{q}]")], ask="Which 2 parts are easy to divide?")


def miss_side(src, W, H, a, c, unit, i):
    """1 missing side of an L shape: i = 2 (the step), 3 (the right side) or 4 (the bottom)"""
    S = [a, c, W - a, H - c, W, H]; m = S[i]; add_ = i == 4; x, y = (S[0], S[2]) if add_ else (W, a) if i == 2 else (H, c); op = "+" if add_ else "−"; pts = [[p, H - q] for p, q in lpts(W, H, a, c)]
    sh = lambda on, q="?": {"k": "shape", "shapes": [{"p": pts, "sides": [f"{v} {unit}" if j != i else q for j, v in enumerate(S)], "trace": on}]}; use = {2: [4, 0], 3: [5, 1], 4: [0, 2]}[i]
    return P(src, "Find the missing side.", f"{m} {unit}", [BAR([x, y], "?", answer=m, unit=unit) if add_ else BAR([y, "?"], x, answer=m, unit=unit), JMP(0, max(x, m), [[x, m, f"+{y}"]] if add_ else [[y, x, f"+{m}"]]), COL("+", x, y) if add_ else COL("-", x, y)], "the length of the missing side", [f"The bottom side is as long as the 2 short sides across from it: {x} {unit} and {y} {unit}." if add_ else f"The long side is {x} {unit}. The 2 short sides across from it make {x} {unit} too.", f"One part is {y} {unit}, so subtract: {x} − {y}." if not add_ else f"Put the 2 parts together, so add: {x} + {y}.", f"{x} {op} {y} = {m}. The missing side is {m} {unit}."], "The 2 short sides together are as long as the side across from them.",
             ["Look across the shape.", "We know the 2 parts: add." if add_ else "We know the whole: subtract.", f"The missing side is {m} {unit}."], f"Subtracts: {max(x, y)} − {min(x, y)} = {abs(x - y)}." if add_ else f"Adds: {x} + {y} = {x + y}.", ["Make the shape with sticks.", "Lay the short sides next to the long side."], ["Trace the sides that go the same way in one color.", "Draw a bar for the long side."], svg=lsh(W, H, a, c, unit=unit, hide=(i,)), work=fr("{B} " + unit), keep=[sh(use), sh(use), with_eq(sh([i], f"{m} {unit}"), f"{x} {op} {y} = [{m}]")], ask="Which sides go the same way?")


def tri_pts(a, b, c):
    """the corners of a triangle with the bottom a, the left side b and the right side c (true to scale)"""
    x = (a * a + b * b - c * c) / (2 * a); y = (b * b - x * x) ** .5
    return [(0, y), (x, 0), (a, y)]


def isosceles(src, L):
    """L: the sides of 3 triangles [bottom, left, right]"""
    N_ = "ABC"; k = next(i for i, s in enumerate(L) if len(set(s)) == 2); eq_ = [v for v in L[k] if L[k].count(v) == 2][0]; pics = [tri(tri_pts(*s), s=26, labels=[f"{s[1]} cm", f"{s[2]} cm", f"{s[0]} cm"], fs=20) for s in L]
    return P(src, "Circle the isosceles triangle.", N_[k], [TAB1(["Triangle", "Equal sides"], [[n, f"{3 - len(set(s)) + 1 if len(set(s)) < 3 else 0} equal"] for n, s in zip(N_, L)], [f"Triangle {n} has sides of {s[1]}, {s[2]} and {s[0]} cm: |{'2 equal sides' if len(set(s)) == 2 else 'no equal sides'}|." + ("" if i < 2 else f" Circle [{N_[k]}].") for i, (n, s) in enumerate(zip(N_, L))], "An isosceles triangle has 2 equal sides.", f"{N_[k]} has 2 equal sides."),
             BOX([[n, int(len(set(s)) == 3), f"{n} has sides of {s[1]}, {s[2]} and {s[0]} cm"] for n, s in zip(N_, L)], ["2 equal sides", "no equal sides"], "Are 2 sides [the same]?", "An isosceles triangle has 2 equal sides.", N_[k]), TAB1(["Side", f"Triangle {N_[k]}"], [["left", f"{L[k][1]} cm"], ["right", f"{L[k][2]} cm"], ["bottom", f"{L[k][0]} cm"], ["name", "isosceles"]], [f"The left side of {N_[k]} is |{L[k][1]} cm|.", f"The right side is |{L[k][2]} cm|. It is the same.", f"The bottom side is |{L[k][0]} cm|.", f"2 sides are equal, so circle [{N_[k]}]."], "An isosceles triangle has 2 equal sides.", f"{N_[k]} is isosceles.")], "the triangle with 2 equal sides", ["An isosceles triangle has 2 equal sides.", "Read the 3 sides of each triangle.", f"Triangle {N_[k]} has 2 sides of {eq_} cm. Circle {N_[k]}."], "The lengths of the sides tell us the name.", ["2 equal sides.", "Read each side.", f"Triangle {N_[k]} is isosceles."], "Picks the biggest triangle: does not read the sides.", ["Make each triangle with sticks.", "Find 2 sticks of the same length."], ["Circle the equal sides in each triangle.", "Look for a triangle with 2 circles."],
             svg=trow(pics, gap=34, fs=28), work=fr(pick(*N_)), keep=[OWN, TB(["Triangle", "Sides"], [[n, f"{s[1]}, {s[2]}, {s[0]} cm"] for n, s in zip(N_, L)]), with_eq(OWN, f"[{N_[k]}] has 2 equal sides")], ask="What is special about an isosceles triangle?")


def right_tri(src, T_, prompt="Circle all the right triangles."):
    """T_: [corner points, the right corner or None] for 4 triangles"""
    N_ = "ABCD"; ok = [n for n, (p, r) in zip(N_, T_) if r is not None]; no = [n for n in N_ if n not in ok]; a = f"{ok[0]} and {ok[1]}"
    return P(src, prompt, a, [TAB1(["Triangle", "Square corner?"], [[n, "yes" if n in ok else "no"] for n in N_], [f"Triangle {n}: |{'1 square corner' if n in ok else 'no square corner'}|." + ("" if n != "D" else f" Circle [{a}].") for n in N_], "A right triangle has 1 square corner.", f"{a} have a square corner."), BOX([[n, int(n not in ok), f"{n} has {'1 square corner' if n in ok else 'no square corner'}"] for n in N_], ["right triangle", "not a right triangle"], "Is there a [square corner]?", "A right triangle has 1 square corner.", a), {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [3, 0], [0, 3]], [[4, 4], [7, 4], [4, 7]]], "show": ["angles"]}], "all the right triangles", ["A right triangle has 1 square corner (a right angle).", "Check each corner with the corner of a paper.", f"{a} have a square corner. Circle {a}."], "A right angle can point in any direction.", ["Look for a square corner.", "Turn the paper to check.", f"{a} are right triangles."], f"Circles only {ok[0]}: the other one is turned.", ["Use the corner of a paper.", "Put it in each corner of each triangle."], ["Draw a small square in each square corner.", "Circle the triangles with a small square."],
             svg=trow([tri(p, s=30) for p, _ in T_], gap=30, fs=28), work=fr(pick(*N_)), keep=[OWN, TB(["Triangle", "Square corner?"], [[n, "yes" if n in ok else "no"] for n in N_]), with_eq(OWN, f"[{ok[0]}] and [{ok[1]}]")], ask="What is a right angle?")


# ------------------------------------------------------------ days 25 to 29
PL = '<ellipse cx="38" cy="30" rx="35" ry="24" fill="#f4f6f8" stroke="#222" stroke-width="2.6"/><ellipse cx="38" cy="30" rx="22" ry="14" fill="none" stroke="#9aa3ad" stroke-width="2"/>'


def plates_(n, per=4):
    rows = -(-n // per)
    return svg._svg(88 * per - 12, 72 * rows - 12, "".join(f'<g transform="translate({88 * (i % per)} {72 * (i // per)})">{PL}</g>' for i in range(n)))


def loose_(n, per=10, r=11, gap=8):
    """n dots in rows of per, the last row shorter"""
    d = 2 * r + gap; rows = -(-n // per)
    return svg._svg(per * d, rows * d, "".join(f'<circle cx="{d / 2 + d * (i % per):g}" cy="{d / 2 + d * (i // per):g}" r="{r}" fill="#e02424" stroke="#222" stroke-width="1.6"/>' for i in range(n)))


def zero_groups(src, g, prompt, unit):
    return P(src, prompt, f"{g} × 0 = 0 {unit}", [TAB1(["Plates", f"{unit}"], [["1 plate", "0"], [f"{g} plates", f"{g} × 0 = 0"]], ["1 plate has |0|.", f"{g} plates have {g} × 0 = [0]."], "Groups of 0 make 0.", f"{g} × 0 = 0."), BOX([[f"{g} × 1", 1, f"{g} groups of 1 is {g}"], [f"{g} × 0", 0, f"{g} groups of 0 is 0"]], ["makes 0", f"makes {g}"], "How many are in [each group]?", "Groups of 0 make 0.", "0"), BOX([[f"{g} plates", 0, f"There are {g} groups"], [f"0 {unit}", 1, "Each group has 0"]], ["how many groups", "in each group"], "Which number is the [groups]?", "Groups of 0 make 0.", f"{g} × 0 = 0")], f"how many {unit} there are in all",
             [f"There are {g} groups. Each group has 0.", f"Multiply: {g} × 0.", f"{g} × 0 = 0. There are 0 {unit}."], "Any number of empty groups makes 0.", [f"{g} groups of 0.", "Empty groups make 0.", f"There are 0 {unit}."], f"Writes {g}: counts the plates.", [f"Put out {g} empty plates.", f"Count the {unit}: 0."], [f"Draw {g} empty circles.", "Count the dots in all the circles: 0."], svg=plates_(g), work=fr("{B} × {B} = {B}"),
             keep=[OWN, with_eq(OWN, f"{g} × 0 = ?"), with_eq(OWN, f"{g} × 0 = [0]")], ask="How many are in each group?")


def one_zero(src, n):
    return P(src, "Find the 2 answers.", f"{n} × 1 = {n}; {n} × 0 = 0", [TAB1(["Fact", "Answer"], [[f"{n} × 1", f"{n}"], [f"{n} × 0", "0"]], [f"{n} groups of 1 is |{n}|.", f"{n} groups of 0 is [0]."], "Times 1: the number stays. Times 0: the answer is 0.", f"{n} × 0 = 0."), BOX([[f"{n} × 1", 0, f"{n} groups of 1 is {n}"], [f"{n} × 0", 1, f"{n} groups of 0 is 0"]], [f"{n}", "0"], "Is it times [1] or times [0]?", "Times 1: the number stays. Times 0: the answer is 0.", f"{n} and 0"), JMP(0, n, [[0, n, f"{n} groups of 1"]])], f"{n} × 1 and {n} × 0", [f"{n} groups of 1 is {n}: {n} × 1 = {n}.", f"{n} groups of 0 is 0: {n} × 0 = 0.", f"The answers are {n} and 0."], "Times 1: the number stays the same. Times 0: the answer is 0.",
             ["Times 1: the number stays.", "Times 0: the answer is 0.", f"The answers are {n} and 0."], f"Writes {n} × 0 = {n}.", [f"Put out {n} cups with 1 cube in each. Count the cubes.", "Take the cubes out. Count again: 0."], ["Draw 5 circles with 1 dot in each. Count the dots.", "Draw 5 empty circles. Count the dots."], svg=loose_(n), work=frs(f"{n} × 1 = " + "{B}", f"{n} × 0 = " + "{B}"), keep=[E1(f"{n} × 1 = [{n}]"), E1(f"{n} × 1 = {n}", f"{n} × 0 = [0]"), E1(f"{n} × 1 = [{n}]", f"{n} × 0 = [0]")], ask="How many are in each group?")


def two_steps(src, prompt, g, e, op, k, unit, end, wrong):
    """g × e first, then + k or − k"""
    r1 = g * e; r2 = r1 + k if op == "+" else r1 - k; o = "+" if op == "+" else "−"; pic = (lambda q, z: bar_p([(r1, r1), (k, k)], z)) if op == "+" else (lambda q, z: bar_p([(k, k), (r2, q)], r1))
    return P(src, prompt, f"{g} × {e} = {r1}; {r1} {o} {k} = {r2} {unit}", [EQUAL(g, e), BAR([r1, k], "?", answer=r2) if op == "+" else BAR([k, "?"], r1, answer=r2), TAB1(["Step", "Answer"], [["first", f"{g} × {e} = {r1}"], ["next", f"{r1} {o} {k} = {r2}"]], [f"First, find the equal groups: {g} × {e} = |{r1}|.", f"Next, {'add' if op == '+' else 'subtract'} {k}: {r1} {o} {k} = [{r2}]."], "The first answer helps us find the second answer.", f"{r2} {unit}.")], end, [f"First: {g} × {e} = {r1}.", f"Next: {r1} {o} {k} = {r2}.", f"The answer is {r2} {unit}."], "The first answer helps us find the second answer.",
             ["There are 2 steps.", f"First, {g} × {e} = {r1}.", f"The answer is {r2} {unit}."], wrong, ["Act out the story with counters.", "Do 1 step at a time."], ["Draw a bar for step 1.", "Draw a new bar for step 2."], svg=NC(gbar(g, str(e), "?")), work=frs(f"{g} × {e} = " + "{B}", "{B} " + f"{o} {k} = " + "{B}"), keep=[bar_n(g, e, e, r1), pic("?", "?"), pic(r2, r2)], ask="What do we find first?")


def family(src, n, d, ks):
    ds = [d * k for k in ks]; N1, N2 = n * ks[1], n * ks[2]
    return P(src, "Use the fraction wall. Read straight down.", f"{n}/{d} = {N1}/{ds[1]} = {N2}/{ds[2]}", [FL(ds, marks=[F(n, d)]), FB(ds[2], N2), FB(ds[1], N1)], f"2 more fractions that are the same as {F(n, d)}", [f"Read straight down the wall. The same amount is {N1} parts of {ds[1]}: {F(N1, ds[1])}.", f"Read down again: {N2} parts of {ds[2]} is {F(N2, ds[2])}.", f"So {F(n, d)} = {F(N1, ds[1])} = {F(N2, ds[2])}."],
             "All the fractions in a family show the same amount.", ["Read straight down.", "The same amount is shaded.", f"It is also {F(N1, ds[1])} and {F(N2, ds[2])}."], f"Writes {n} on top each time.", ["Lay fraction strips in rows.", f"Line them up with {F(n, d)}."], ["Draw bars of the same length.", "Draw a line straight down."], svg=vstack(NC(wall([(x, n * k) for x, k in zip(ds, ks)], w=400, h=44, whole=False)), eqm([(n, d), "=", (None, ds[1]), "=", (None, ds[2])], fs=34), gap=16, write=True), keep=[OWN, OWN, DONE], ask="Is the same amount shaded in each row?")


def ends_at(src, h, m, d, prompt):
    e = m + d
    return P(src, prompt, f"{h}:{e:02d} p.m.", [CLK(f"{h}:{m:02d}", f"{h}:{e:02d}"), {"k": "timeline", "start": f"{h}:{m:02d}", "end": f"{h}:{e:02d}", "ticks": 5}, TAB1(["Look at", "Time"], [["start", f"{h}:{m:02d}"], ["minutes", f"{m} + {d} = {e}"], ["end", f"{h}:{e:02d} p.m."]], [f"It starts at |{h}:{m:02d}|.", f"Add the minutes: {m} + {d} = |{e}|.", f"The hour is still {h}. It ends at [{h}:{e:02d} p.m.]"], "Count on from the start time.", f"It ends at {h}:{e:02d} p.m.")], "the time when it ends", [f"Start at {h}:{m:02d}.", f"Count on {d} minutes: {m} + {d} = {e}.", f"It ends at {h}:{e:02d} p.m."], "Count on from the start time to find the end time.", ["Find the start time.", f"Count on {d} minutes.", f"It ends at {h}:{e:02d} p.m."], f"Writes {h}:{d:02d}: does not add to the start time.",
             [f"Set a clock to {h}:{m:02d}.", f"Move the long hand {d} minutes. Count in 5s."], [f"Draw a line. Start at {h}:{m:02d}.", "Draw jumps of 5 minutes."], svg=clock(h, m, r=112), work=fr("{B} : {B} p.m."), keep=[OWN, CLOCKP(h, e, f"+{d} minutes", [m, e]), CLOCKP(h, e, f"{h}:{e:02d} p.m.", [m, e])], ask="Do we find the end time or how long it lasts?")


def past_hour(src, h, a, b, prompt):
    """from h:a to the next hour:b"""
    x = 60 - a; t = x + b; H = h + 1; A, B_ = f"{h}:{a:02d}", f"{H}:{b:02d}"
    return P(src, prompt, f"{t} minutes", [JMP(a, 60 + b, [[a, 60, f"+{x}"], [60, 60 + b, f"+{b}"]]), BAR([x, b], "?", answer=t), TAB1(["Part", "Minutes"], [[f"{A} to {H}:00", f"{x}"], [f"{H}:00 to {B_}", f"{b}"], ["in all", f"{x} + {b} = {t}"]], [f"From {A} to {H}:00 is |{x} minutes|.", f"From {H}:00 to {B_} is |{b} minutes|.", f"Add: {x} + {b} = [{t}] minutes."], "Stop at the new hour. Then go on.", f"It takes {t} minutes.")], "how many minutes it takes", [f"Count from {A} to {H}:00: {x} minutes.", f"Count from {H}:00 to {B_}: {b} minutes.", f"{x} + {b} = {t}. It takes {t} minutes."], "Stop at the new hour. Then go on.", [f"First go to {H}:00.", f"Then go on to {B_}.", f"It takes {t} minutes."], f"Subtracts {a} − {b} = {a - b}.",
             [f"Set a clock to {A}.", f"Move the long hand to 12. Then go on to {B_}."], [f"Draw a line from {A} to {B_}. Mark {H}:00.", "Write the minutes on the 2 jumps."], svg=se_clocks(h, a, H, b), work=fr("{B} minutes"), keep=[CLOCKP(h, a, f"{x} minutes to {H}:00", [a, 60]), CLOCKP(H, b, f"{b} minutes after {H}:00", [0, b]), LN(0, t, 5, lab=[0, x, t], u=" min", jumps=[[0, x, f"+{x}"], [x, t, f"+{b}"]])], ask="Does it go past a new hour?")


def factor_pairs(src, n):
    p = [(a, n // a) for a in range(1, n) if n % a == 0 and a <= n // a]; a = "; ".join(f"{x} × {y} = {n}" for x, y in p); al = sorted({v for q in p for v in q})
    return P(src, f"Complete the factor pairs of {n}.", a, [TAB1(["Pair", "Answer"], [[f"{x} and ?", f"{x} × {y} = {n}"] for x, y in p], [f"{x} times what makes {n}? {x} × |{y}| = {n}." if i < len(p) - 1 else f"{x} times what makes {n}? {x} × [{y}] = {n}." for i, (x, y) in enumerate(p)], "2 factors that make the number are a pair.", f"{n} has {len(p)} factor pairs."), ARR(*p[-1], showTotal=True), MULT(p[-1][1], p[-1][0])], f"the factor pairs of {n}", [f"{x} times what makes {n}? {x} × {y} = {n}." for x, y in p] , f"A factor pair is 2 numbers that we multiply to make {n}.", ["Start with 1.", "Try 2. Then try 3.", f"{p[-1][0]} × {p[-1][1]} = {n}."], f"Adds: {p[-1][0]} + {n - p[-1][0]} = {n}.",
             [f"Take {n} counters. Make equal rows.", "Write the rows and how many are in each row."], [f"Draw arrays of {n} dots.", "Write 1 fact for each array."], work=frs(*[f"{x} × " + "{B}" + f" = {n}" for x, y in p]), keep=[with_eq(AR(x, y), f"{n} = {x} × [{y}]") for x, y in p], ask="What is a factor?")


def pick_factors(src, n, nums):
    ok = [v for v in nums if n % v == 0]; a = ", ".join(map(str, ok[:-1])) + f" and {ok[-1]}"; ln = lambda v: f"{v} × {n // v} = {n}" if n % v == 0 else f"{v} × {n // v} = {v * (n // v)}, and {n - v * (n // v)} {'is' if n - v * (n // v) == 1 else 'are'} left over"
    return P(src, f"Circle all the factors of {n}.", a, [TAB1(["Number", "Factor?"], [[f"{v}", f"{v} × {n // v} = {n}, yes" if n % v == 0 else "no"] for v in nums], [ln(v) + (". |Yes|." if n % v == 0 else ". |No|.") + (f" Circle [{a}]." if v == nums[-1] else "") for v in nums], f"A factor of {n} makes {n} with 0 left over.", f"{a}."), BOX([[f"{v}", int(n % v > 0), ln(v)] for v in nums[:4]], ["factor", "not a factor"], f"Does [this number] make {n} with 0 left over?", f"A factor of {n} makes {n} with 0 left over.", a),
             TAB1(["Pair", "Answer"], [[f"{v} rows", f"{v} × {n // v} = {n}"] for v in ok], [f"{v} rows of {n // v} make {n}. |{v}| is a factor." + (f" Circle [{a}]." if v == ok[-1] else "") for v in ok], f"A factor makes equal rows.", f"{a}.")], f"all the factors of {n}", [f"A factor of {n} makes {n} with 0 left over.", "Check each number: " + ", ".join(f"{v} × {n // v} = {n}" for v in ok) + ".", f"The factors are {a}."], f"If we can make equal rows, the number is a factor.",
             ["Make equal rows.", "0 left over? It is a factor.", f"{a} are factors."], f"Circles {[v for v in nums if n % v][0]}: does not check what is left over.", [f"Take {n} counters. Try to make equal rows.", "Are there counters left over?"], [f"Count in each number to {n}.", f"Do you land on {n}?"], work=fr(pick(*map(str, nums))), keep=[with_eq(AR(ok[-1], n // ok[-1]), f"{ok[-1]} × {n // ok[-1]} = {n}"), E1(*[f"{v} × {n // v} = {n}" for v in ok]), E1(*[f"{v} × {n // v} = {n}" for v in ok], "circle " + " ".join(f"[{v}]" for v in ok))], ask="What is a factor?")


def inches(src, w, q, kind, prompt, ch):
    """an object w and q/4 inches long on a ruler"""
    f = {1: "1/4", 2: "1/2", 3: "3/4"}[q]; L_ = w + q / 4; a = f"{w} {f}"; rl = lambda t: {"k": "rule", "hi": 6, "unit": "in", "obj": [0, L_, t]}; nm = "half inch" if q == 2 else "quarter inch"; st = "half way" if q == 2 else f"{q} small spaces of 1/4"
    return P(src, prompt, f"{a} inches", [TAB1(["Read", "Length"], [["whole inches", f"{w}"], ["after that", f], ["in all", f"{a} inches"]], [f"The {kind} goes past |{w} inches|.", f"It ends {st} after {w}: |{f} inch|.", f"The length is [{a} inches]."], "Read the whole inches first. Then read the small marks.", f"{a} inches."), JMP(0, 6, [[0, w, f"{w} inches"], [w, L_, f"{f} inch"]], [0, w, 6]), BOX([[f"{w} inches", 0, f"The {kind} goes past {w}"], [f"{f} inch", 1, f"It ends {st} after {w}"]], ["whole inches", "part of an inch"], "Is it a [whole] or a [part]?", "Whole inches first. Then the part.", f"{a} inches")], f"the length of the {kind}", [f"The {kind} starts at 0 and goes past {w} inches.", f"It ends {st} after {w}. That is {f} inch.", f"The {kind} is {a} inches long."], f"Start at 0. Read the mark at the end to the nearest {nm}.",
             ["Start at 0.", f"Go past {w}. Read the end.", f"It is {a} inches long."], f"Writes {w} inches: does not read the small marks.", [f"Put a real {kind} on a ruler.", "Start at 0. Read the mark at the end."], ["Draw a line down from the end.", "Count the small marks after the whole number."], svg=ruler_in(6, L_, u=78, quarter=q != 2, kind="bar" if kind == "ribbon" else kind, fill="#8fc3ea" if kind == "ribbon" else "#fbe17a"), work=choices(ch), keep=[OWN, OWN, with_eq(OWN, f"[{a}] inches")], ask="Where does it start on the ruler?")


def one_each(src, n, prompt, unit):
    return P(src, prompt, f"{n} ÷ 1 = {n} {unit}", [TAB1(["Look at", "Number"], [["all", f"{n}"], ["for each one", "1"], [unit, f"{n} ÷ 1 = {n}"]], [f"There are |{n}| in all.", "Each group has |1|.", f"{n} ÷ 1 = [{n}]."], "Groups of 1: the number stays the same.", f"{n} {unit}."), ARR(n // 5, 5, showTotal=True), BOX([[f"{n} ÷ 1", 0, f"{n} groups of 1 is {n} groups"], [f"{n} ÷ {n}", 1, f"1 group of {n} is 1 group"]], [f"{n}", "1"], "How many [groups] can we make?", "Groups of 1: the number stays the same.", f"{n}")], f"how many {unit} there are", [f"There are {n} in all. Each group has 1.", f"Make groups of 1, so divide: {n} ÷ 1.", f"{n} ÷ 1 = {n}. There are {n} {unit}."], "When we divide by 1, the number stays the same.",
             [f"{n} in all.", "Groups of 1.", f"There are {n} {unit}."], "Writes 1: the size of a group, not how many groups.", [f"Take {n} counters.", "Give 1 counter to each student. Count the students."], [f"Draw {n} dots. Circle groups of 1.", "Count the circles."], work=fr("{B} ÷ {B} = {B}"), keep=[AR(n // 5, 5), with_eq(AR(n // 5, 5), f"{n} ÷ 1 = ?"), with_eq(AR(n // 5, 5), f"{n} ÷ 1 = [{n}]")], ask="Do we know how many are in each group?")


def self_one(src, n):
    return P(src, "Find the 2 answers.", f"{n} ÷ {n} = 1; {n} ÷ 1 = {n}", [TAB1(["Fact", "Answer"], [[f"{n} ÷ {n}", "1"], [f"{n} ÷ 1", f"{n}"]], [f"1 group of {n} makes {n}: {n} ÷ {n} = |1|.", f"{n} groups of 1 make {n}: {n} ÷ 1 = [{n}]."], "Divide by itself: 1. Divide by 1: the number stays.", f"{n} ÷ 1 = {n}."), BOX([[f"{n} ÷ {n}", 0, f"1 group of {n} makes {n}"], [f"{n} ÷ 1", 1, f"{n} groups of 1 make {n}"]], ["1", f"{n}"], "How many [groups] are there?", "Divide by itself: 1. Divide by 1: the number stays.", f"1 and {n}"), JMP(0, n, [[0, n, f"1 group of {n}"]])], f"{n} ÷ {n} and {n} ÷ 1", [f"1 group of {n} makes {n}, so {n} ÷ {n} = 1.", f"{n} groups of 1 make {n}, so {n} ÷ 1 = {n}.", f"The answers are 1 and {n}."], "A number divided by itself is 1. A number divided by 1 stays the same.", ["Divide by itself: 1.", "Divide by 1: it stays.", f"The answers are 1 and {n}."], f"Writes {n} ÷ {n} = 0: subtracts.",
             [f"Take {n} counters. Make 1 group of {n}.", "Now make groups of 1. Count the groups."], [f"Draw 1 circle with {n} dots.", "Circle each dot. Count the circles."], svg=loose_(n), work=frs(f"{n} ÷ {n} = " + "{B}", f"{n} ÷ 1 = " + "{B}"), keep=[E1(f"{n} ÷ {n} = [1]"), E1(f"{n} ÷ {n} = 1", f"{n} ÷ 1 = [{n}]"), E1(f"{n} ÷ {n} = [1]", f"{n} ÷ 1 = [{n}]")], ask="How many groups can we make?")


def split_area(src, r, a, b, unit):
    x, y, t = r * a, r * b, r * (a + b)
    return P(src, "Find the area. Add the 2 parts.", f"{r} × {a} = {x}; {r} × {b} = {y}; {x} + {y} = {t} {unit}", [BOX([[f"{r} rows of {a}", 0, f"{r} × {a} = {x}"], [f"{r} rows of {b}", 1, f"{r} × {b} = {y}"]], [f"{x}", f"{y}"], "What is the area of [this part]?", "The 2 parts make the whole rectangle.", f"{x} + {y} = {t}"), TAB1(["Part", "Area"], [["first part", f"{r} × {a} = {x}"], ["next part", f"{r} × {b} = {y}"], ["all", f"{x} + {y} = {t}"]], [f"First part: {r} rows of {a}. {r} × {a} = |{x}|.", f"Next part: {r} rows of {b}. {r} × {b} = |{y}|.", f"Add the 2 parts: {x} + {y} = [{t}]."], "The 2 parts make the whole rectangle.", f"{x} and {y} make {t}."), BAR([x, y], "?", answer=t)], "the area of the whole rectangle", [f"First part: {r} × {a} = {x}.", f"Next part: {r} × {b} = {y}.", f"Add the parts: {x} + {y} = {t} {unit}."], "We can cut a rectangle into 2 parts. The area stays the same.", ["Find each part.", "Add the 2 parts.", f"The area is {t} {unit}."], f"Finds only 1 part: {x}.",
             [f"Make {r} rows of {a} blue tiles and {b} red tiles.", "Count the blue. Count the red. Add."], [f"Draw {r} rows of {a + b} squares.", f"Draw a line after {a} squares."], svg=area(r, a + b, s=30 if r > 5 else 38, split=a), work=frs(f"{r} × {a} = " + "{B}", f"{r} × {b} = " + "{B}", "{B} + {B} = {B}"), keep=[with_eq(OWN, f"{r} × {a} = {x}"), with_eq(OWN, f"{r} × {b} = {y}"), with_eq(OWN, f"{x} + {y} = [{t}]")], ask="Which 2 parts do you see?")


def screen(t):
    """a digital clock"""
    from defs._cc_b3 import T as TX
    return svg._svg(230, 104, '<rect x="5" y="5" width="220" height="94" rx="16" fill="#22303c" stroke="#222" stroke-width="3"/><rect x="18" y="18" width="194" height="68" rx="8" fill="#e6f3ea" stroke="none" data-cell="0"/>' + TX(115, 70, t, 52))


def clock12(src, H, m, prompt):
    h = H - 12; z, t = f"{H}:{m:02d}", f"{h}:{m:02d} p.m."
    return P(src, prompt, t, [CLK(t), TAB1(["Part", "Time"], [["hour", f"{H} − 12 = {h}"], ["minutes", f"{m:02d}"], ["12-hour time", t]], [f"{H} is more than 12, so subtract 12: {H} − 12 = |{h}|.", f"The minutes stay the same: |{m:02d}|.", f"It is after noon: [{t}]"], "More than 12 is p.m.", f"{z} is {t}"), BOX([[f"{H}:{m:02d}", 1, "24-hour time"], [f"{h}:{m:02d} a.m.", 0, "before noon"], [t, 1, f"{H} − 12 = {h}"]], ["before noon", "after noon"], "Is it before noon or [after noon]?", "On the 24-hour clock, hours after 12 are after noon.", t)], f"{z} on the 12-hour clock", [f"{H} is more than 12, so the time is p.m.", f"Subtract 12 from the hour: {H} − 12 = {h}.", f"The minutes stay the same. {z} is {t}"], "On the 24-hour clock, hours after 12 are after noon.", ["More than 12 is p.m.", "Subtract 12 from the hour.", f"The time is {t}"], f"Writes {H - 10}:{m:02d} p.m.: subtracts 10, not 12.",
             [f"Set a clock to 12:00. Say 12.", f"Turn the short hand and count on to {H}. Read the clock."], ["Draw a clock. Write 13 to 24 outside the numbers.", f"Find {H}. Read the inside number."], svg=screen(z), work=fr("{B} : {B} p.m."), keep=[OWN, LN(0, 24, 1, lab=[0, h, 12, H, 24], jumps=[[H, h, "−12"]]), CLOCKP(h, m, f"{z} = {t}")], ask="Is the hour more than 12?")


def missing_dots(src, a, t):
    """missing() with the rows of dots at every step"""
    p = missing(src, a, t); d = AR(a, t // a); p["_r"]["steps"]["keep"] = [with_eq(d, f"{a} × ? = {t}"), with_eq(d, f"{t} ÷ {a} = ?"), with_eq(d, f"{t} ÷ {a} = [{t // a}]")]
    return p


def with_factors(src, a, b, p, q):
    """a × b = a × p × q"""
    x = a * p; t = x * q
    return P(src, f"Find {a} × {b}. Use {b} = {p} × {q}.", f"{a} × {p} = {x}; {x} × {q} = {t}", [EQUAL(q, x), TAB1(["Step", "Answer"], [["first", f"{a} × {p} = {x}"], ["next", f"{x} × {q} = {t}"]], [f"{b} is {p} × {q}. First: {a} × {p} = |{x}|.", f"Next: {x} × {q} = [{t}]."], "A factor pair makes 2 easy steps.", f"{a} × {b} = {t}."), JMP(0, t, [[i * x, i * x + x, f"+{x}"] for i in range(q)])], f"{a} × {b}", [f"{b} is {p} × {q}, so multiply by {p} first.", f"{a} × {p} = {x}.", f"Then multiply by {q}: {x} × {q} = {t}. So {a} × {b} = {t}."], "We can use a factor pair to make 2 easy steps.", [f"{b} is {p} × {q}.", f"{a} × {p} = {x}.", f"{a} × {b} = {t}."], f"Stops at {x}: multiplies only by {p}.", [f"Make {p} groups of {a} with base 10 blocks.", f"Make the same {q} times. Count all."], [f"Draw a bar for {a} × {p}.", f"Draw {q} of these bars."],
             work=frs(f"{a} × {p} = " + "{B}", "{B} × " + f"{q} = " + "{B}"), keep=[E1(f"{a} × {b}", f"{a} × {p} × {q}"), with_eq(bar_n(p, a, a, x), f"{a} × {p} = {x}"), with_eq(bar_n(q, x, x, t), f"{x} × {q} = [{t}]")], ask="Which factor is easy to use first?")


def on_line(src, prompt, d, n, svg_, work, a, wrong):
    if len(a) == 1:   # the answer is a letter: tools that end on the letter
        at = {"A": 1, "B": 2, "C": 4}; tl = [TAB1(["Letter", "Spaces from 0"], [[k, f"{v}"] for k, v in at.items()], [f"There are {d} equal spaces from 0 to 1. Each space is {F(1, d)}.", f"{F(n, d)} is |{n}| spaces from 0.", f"The letter at {n} spaces is [{a}]."], "Count the spaces, not the marks.", f"Letter {a} shows {F(n, d)}."),
            BOX([[f"letter {k}", int(v == n), f"{v} space{'s' if v > 1 else ''} from 0 is {F(v, d)}"] for k, v in at.items()], [f"not {F(n, d)}", F(n, d)], "Is this letter at [the fraction]?", "Count the spaces, not the marks.", a),
            TAB1(["Jumps", "Where"], [[f"{i}", F(i, d) + (f", letter {k}" if (k := {v: k for k, v in at.items()}.get(i)) else "")] for i in range(1, n + 1)], [f"Start at 0. Each jump is {F(1, d)}.", f"Stop after {n} jumps: letter [{a}]."], "Each jump is the same size.", f"Letter {a} shows {F(n, d)}.")]
    else: tl = [NL(0, 1, None, den=d, labels="ends", marks=[round(n / d, 4)]), FB(d, n), FL([d], marks=[F(n, d)])]
    return P(src, prompt, a, tl, f"the place of {F(n, d)} on the line" if "letter" in prompt else "the fraction at the arrow", [f"From 0 to 1 there are {d} equal spaces. Each space is {F(1, d)}.", f"Count the spaces from 0: {n}.", f"{n} spaces of {F(1, d)} is {F(n, d)}." + (f" It is letter {a}." if len(a) == 1 else "")], "Count the spaces, not the marks.", [f"{d} equal spaces.", "Count the spaces from 0.", f"{a} shows {F(n, d)}." if len(a) == 1 else f"The arrow is at {F(n, d)}."], wrong,
             [f"Fold a strip into {d} equal parts.", f"Walk along {n} parts from 0."], [f"Draw a line from 0 to 1 with {d} equal spaces.", "Draw a jump for each space."], svg=svg_, work=work, keep=[OWN, LINEF(d, n), LINEF(d, n, True) if len(a) > 1 else with_eq(LINEF(d, n, True), f"letter [{a}]")], ask="How many equal spaces are there from 0 to 1?")


def units(src, n, each, big, small, prompt, extra=0):
    t = n * each + extra; hop = [[i * each, i * each + each, f"+{each}"] for i in range(n)] + ([[n * each, t, f"+{extra}"]] if extra else []); P_ = [(each, each)] * n + ([(extra, extra)] if extra else [])
    st = [f"1 {big} is {each} {small}.", f"{n} {big}s: {n} × {each} = {n * each} {small}.", f"Add the {extra} {small}: {n * each} + {extra} = {t}. That is {t} {small}." if extra else f"There are {t} {small} in {n} {big}s."]
    return P(src, prompt, f"{t} {small}", [JMP(0, t, hop), BAR([p for p, _ in P_], "?", answer=t), TAB1(["Look at", small], [[f"1 {big}", f"{each}"], [f"{n} {big}s", f"{n} × {each} = {n * each}"]] + ([["in all", f"{n * each} + {extra} = {t}"]] if extra else []), [f"1 {big} is |{each} {small}|.", f"{n} {big}s is {n} × {each} = " + (f"|{n * each}|." if extra else f"[{t}].")] + ([f"Add {extra}: {n * each} + {extra} = [{t}]."] if extra else []), f"1 {big} is {each} {small}.", f"{t} {small}.")], f"how many {small} there are", st, f"Every {big} has {each} {small}.", [f"1 {big} is {each} {small}.", f"{n} {big}s: count in {each}s.", f"There are {t} {small}."], f"Adds {n} + {extra} = {n + extra}." if extra else f"Adds: {n} + {each} = {n + each}.",
             [f"Use a real calendar. Point to {n} {big}s.", f"Count the {small}."], [f"Draw {n} boxes. Write {each} in each one.", f"Count in {each}s."], work=fr("{B} " + small), keep=[bar_p(P_, "?"), bar_p(P_, "?"), bar_p(P_, t)], ask=f"How many {small} are in 1 {big}?")


def tens_ones(src, a, b):
    """a × (10 + o)"""
    o = b - 10; x, y, t = a * 10, a * o, a * b
    return P(src, f"Break {b} into 10 and {o}. Find {a} × {b}.", f"{a} × 10 = {x}; {a} × {o} = {y}; {x} + {y} = {t}", [{"k": "areamodel", "a": b, "b": a, "split": "place"}, BAR([x, y], "?", answer=t), TAB1(["Part", "Answer"], [[f"{a} × 10", f"{x}"], [f"{a} × {o}", f"{y}"], [f"{a} × {b}", f"{x} + {y} = {t}"]], [f"First part: {a} × 10 = |{x}|.", f"Next part: {a} × {o} = |{y}|.", f"Add: {x} + {y} = [{t}]."], "Break the big number into 10 and some ones.", f"{a} × {b} = {t}.")], f"{a} × {b}", [f"First part: {a} × 10 = {x}.", f"Next part: {a} × {o} = {y}.", f"Add the parts: {x} + {y} = {t}. So {a} × {b} = {t}."], "Multiplying by 10 is easy, so we break off a 10.", [f"{b} is 10 and {o}.", "Find each part. Add.", f"{a} × {b} = {t}."], f"Finds only 1 part: {x}.", [f"Make {a} groups with 1 tens rod and {o} cubes.", "Count the tens. Count the ones. Add."], [f"Draw {a} rows with 10 and {o} squares.", "Find each part. Add."],
             svg=area(a, b, s=26, split=10), work=frs(f"{a} × 10 = " + "{B}", f"{a} × {o} = " + "{B}", "{B} + {B} = {B}"), keep=[with_eq(OWN, f"{a} × 10 = {x}"), with_eq(OWN, f"{a} × {o} = {y}"), with_eq(OWN, f"{x} + {y} = [{t}]")], ask="Which part is easy to multiply?")


def near_ten(src, a, b):
    """a × b with b 1 less than a ten"""
    B0 = b + 1; x = a * B0; t = x - a
    return P(src, f"Use {a} × {B0} to find {a} × {b}.", f"{a} × {B0} = {x}; {x} − {a} = {t}", [BAR([a, "?"], x, answer=t), JMP(0, x, [[0, x, f"{B0} groups of {a}"], [x, t, f"−{a}"]]), TAB1(["Step", "Answer"], [[f"{a} × {B0}", f"{x}"], [f"{a} × {b}", f"{x} − {a} = {t}"]], [f"First: {a} × {B0} = |{x}|.", f"{b} is 1 less than {B0}, so subtract 1 group of {a}: {x} − {a} = [{t}]."], f"{b} groups is 1 group less than {B0} groups.", f"{a} × {b} = {t}.")], f"{a} × {b}", [f"{a} × {B0} = {x}. This one is easy.", f"{b} is 1 less than {B0}, so subtract 1 group of {a}.", f"{x} − {a} = {t}, so {a} × {b} = {t}."], f"{b} groups of {a} is 1 group less than {B0} groups of {a}.", [f"{a} × {B0} = {x}.", f"1 group of {a} less.", f"{a} × {b} = {t}."], f"Subtracts 1: {x} − 1 = {x - 1}.", [f"Make {a} rows of {B0} with tens rods.", "Cover 1 cube in each row. Count what is left."], [f"Draw a bar for {x}.", f"Cross out a part of {a}."],
             work=frs(f"{a} × {B0} = " + "{B}", "{B} " + f"− {a} = " + "{B}"), keep=[E1(f"{a} × {B0} = {x}"), bar_p([(t, "?"), (a, a)], x), with_eq(bar_p([(t, t), (a, a)], x), f"{x} − {a} = [{t}]")], ask=f"How close is {b} to {B0}?")


REG = {3: "triangle", 5: "pentagon", 6: "hexagon", 8: "octagon"}


def regular(src, n, s, unit, back=False):
    p = n * s; w = REG[n]; sh = lambda on, lab: {"k": "shape", "shapes": [{"reg": n, "sides": lab, "trace": on}]}
    if back:
        return P(src, f"A regular {w} has a perimeter of {p} {unit}. How long is 1 side?", f"{p} ÷ {n} = {s} {unit}", [SHARE(p, n), EG(n, s, p), MULT(n, s)], "the length of 1 side", [f"A regular {w} has {n} equal sides.", f"Share the perimeter equally, so divide: {p} ÷ {n}.", f"{s} × {n} = {p}, so {p} ÷ {n} = {s}. 1 side is {s} {unit}."], "All the sides of a regular polygon are equal.", [f"{n} equal sides.", "Share the perimeter equally.", f"1 side is {s} {unit}."], f"Multiplies: {p} × {n}.", [f"Cut a string of {p} {unit}.", f"Fold it into {n} equal parts. Measure 1 part."], [f"Draw a bar with {n} equal parts.", f"Write {p} on top. Find 1 part."], svg=NC(regpoly(n, "?", R=88, fs=32)), work=fr("{B} ÷ {B} = {B}"), keep=[OWN, bar_n(n, s, "?", p), with_eq(bar_n(n, s, s, p), f"{p} ÷ {n} = [{s}]")], ask="Do we know the perimeter, or do we find it?")
    return P(src, f"Find the perimeter of the regular {w}.", f"{n} × {s} = {p} {unit}", [EQUAL(n, s), {"k": "perimeter", "sides": [s] * n, "show": "perimeter", "units": unit}, MULT(s, n)], f"the perimeter of the {w}", [f"A regular {w} has {n} equal sides.", f"Each side is {s} {unit}, so multiply: {n} × {s}.", f"{n} × {s} = {p}. The perimeter is {p} {unit}."], "All the sides of a regular polygon are equal.", [f"{n} equal sides.", "Equal sides, so multiply.", f"The perimeter is {p} {unit}."], f"Adds: {n} + {s} = {n + s}.", [f"Make the shape with {n} sticks of the same length.", f"Count in {s}s."], [f"Write {s} {unit} on each side.", f"Count in {s}s."], svg=NC(regpoly(n, s, unit, R=88, fs=30)), work=fr("{B} × {B} = {B}"), keep=[OWN, bar_n(n, s, s, "?"), with_eq(bar_n(n, s, s, p), f"{n} × {s} = [{p}]")], ask="Are all the sides equal?")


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


def d15():
    EM, M6, IO, CA = "Estimate with money (riyals and dirhams)", "Multiply and divide by 6", "Find the rule in an input-output table", "Compare areas"
    A2, B2 = ["#######", "####   "], ["###", "###", "###"]
    A3, B3, C3 = ["####", "####"], ["## ", "###", "## "], ["#####", "#### "]
    return [T(money_round(EM, 6, 85), "Choice of 2: QR 6 or QR 7? Point to the closer end."),
            T(missing(M6, 6, 42), "Pattern first: count in 6s to 42. Then count the jumps."),
            T(rule_table(IO, [2, 3, 5, 7], "×", 6, "Look at the first pair: 2 goes in and 12 comes out. 2 × 6 = 12."), "Fewer: look at 2 and 12 first. Try “add 10” on 3. Does it work?"),
            T(cmp_area(CA, "Find each area. Circle the shape with the greater area.", [A2, B2], [11, 9], "Shape A has 11 squares.", "A = 11; B = 9; A", frs("A = {B}   B = {B}") + fr(pick("A", "B")),
                       [CMPB("A", 11, "B", 9), TAB1(["Shape", "Squares"], [["A", "7 + 4 = 11"], ["B", "3 × 3 = 9"]], ["Count shape A: 7 + 4 = |11 squares|.", "Count shape B: 3 × 3 = |9 squares|. 11 is more, so circle [A]."], "Area is how many squares cover the shape.", "A has more squares."), {"k": "areatiles", "cols": 3, "rows": 3}], "11 is more than 9. Shape A has the greater area.", "Picks B because it is taller."), "Fewer: count shape B first, 9. Then count shape A."),
            T(share(M6, 48, 6, "Amna puts 48 beads on 6 strings equally. How many beads are on each string?", "beads", "on each string"), "Pattern first: count in 6s to 48. Then count the jumps."),
            T(rule_table(IO, [15, 20, 22, 30], "−", 7, "Look at the first pair: 15 goes in and 8 comes out. 15 − 7 = 8."), "Fewer: is Out bigger or smaller than In? Then find how much."),
            T(cmp_area(CA, "Order the shapes by area. Start with the smallest.", [A3, B3, C3], [8, 7, 9], "The order is B, A, C.", "B, A, C", fr("{B} , {B} , {B}"),
                       [TAB1(["Shape", "Squares"], [["A", "8"], ["B", "7"], ["C", "9"]], ["Shape A has |8 squares|.", "Shape B has |7 squares|.", "Shape C has |9 squares|. Write [B, A, C]."], "7 is less than 8. 8 is less than 9.", "B, then A, then C."), BOX([["B", 0, "B has 7 squares"], ["A", 1, "A has 8 squares"], ["C", 2, "C has 9 squares"]], ["smallest", "middle", "greatest"], "How many squares does [each shape] have?", "7 is less than 8. 8 is less than 9.", "B, A, C"), {"k": "areatiles", "cols": 4, "rows": 2}], "7, 8, 9: the order is B, A, C.", "Writes C, A, B: starts with the greatest."), "Fewer: compare only A and B first. Which one is smaller?"),
            T(money_sum(EM, (3, 90), (5, 10)), "Give the first step: QR 3 and 90 dh is about QR 4.")]


def d16():
    D4, NU, HM = "Divide by 4", "Understand the numerators of non-unit fractions", "Hours, minutes and seconds"
    CB = PF([[3, 10, None]])
    return [T(hours(HM, 5, 0, "How many minutes are in 5 hours?"), "Pattern first: count in 60s. 60, 120, 180 ..."),
            T(some_parts(NU, 6, 5, "What fraction of the circle is shaded?", CIRC(5, 6), ["5/6", "1/6", "5/1"], "the shaded fraction", "parts", "The shaded part is 5/6.", "Count the shaded parts: 5. That is the top number.", "Writes 5/1: compares shaded with not shaded.", [with_eq(OWN, "6 equal parts"), with_eq(OWN, "5 shaded parts"), with_eq(OWN, "5 parts of 6 = [5/6]")]), "Prerequisite first: count all the parts, 1 to 6. Then count the shaded parts."),
            T(add(ADD1, 456, 318, "6 + 8 = 14 ones. Write 4. Exchange 10 ones for 1 ten.", "5 + 1 + 1 = 7 tens.", "4 + 3 = 7 hundreds. The answer is 774."), "Fewer: add the ones first, 6 + 8 = 14. Then stop and check."),
            T(share(D4, 36, 4, "36 oranges go into 4 baskets equally. How many oranges are in each basket?", "oranges", "in each basket"), "Act it out: share 36 counters into 4 cups, 1 at a time."),
            T(add(ADD1, 282, 354, "2 + 4 = 6 ones.", "8 + 5 = 13 tens. Write 3. Exchange 10 tens for 1 hundred.", "2 + 3 + 1 = 6 hundreds. There are 636 people.",
                  story="282 people come to a show on Monday. 354 people come on Tuesday. How many people come in all?", what="how many people come in all", unit="people"), "Give the first step: write 282 + 354 in the H, T, O chart."),
            T(hours(HM, 2, 15, "A movie is 2 hours and 15 minutes long. How many minutes is that?"), "Give the first step: 2 hours is 120 minutes. Students add 15."),
            T(halve2(D4, 32), "Smaller: halve 8 two times first. Then try 32."),
            T(some_parts(NU, 10, 3, "A chocolate bar has 10 equal pieces. Maryam eats 3 pieces. What fraction of the bar does she eat?", BARF(0, 10), ["3/7", "10/3", "3/10"], "the fraction Maryam eats", "pieces", "Maryam eats 3/10 of the bar.", "Maryam eats 3 pieces. That is the top number.", "Writes 3/7: compares with the pieces that are left.", [with_eq(OWN, "10 equal pieces"), with_eq(CB, "3 pieces"), with_eq(CB, "3 pieces of 10 = [3/10]")]), "Point: touch each piece and count 1 to 10. Then point to 3 pieces.")]


def d17():
    T8, DT, US, PG = "The 8 times-table", "Divide by 10", "Use scales", "Draw picture graphs"
    return [T(facts(T8, 8, 3), "Partly done: write 24 first in both facts. Students write the rest."),
            T(circles_for(PG, ["Bus", "Car", "Walk"], [20, 30, 15], 1, 5, "children", "30 children come by car. How many dots do we draw for Car?"), "Fewer: read the key together. Draw 1 dot and say “5”."),
            T(arrow_at(US, 100, 5, 60), "Give the first step: each space is 20. Students count to the arrow."),
            T(by10(DT, 370, "Divide 370 by 10."), "Smaller: do 70 ÷ 10 first. Then 370 ÷ 10."),
            T(circles_for(PG, ["Apple", "Mango", "Date"], [40, 60, 70], 2, 10, "vote", "70 students vote for dates. How many dots do we draw for Date?"), "Pattern first: count in 10s to 70. Draw 1 dot for each 10."),
            T(by10(DT, 160, "There are 160 dates. One bag holds 10 dates. How many bags are there?", "bags"), "Smaller: do 60 dates first. Then 160 dates."),
            T(groups(T8, 5, 8, "An octopus has 8 arms. How many arms do 5 octopuses have?", "octopuses", gbar(5, "8", "?"), "arms"), "Pattern first: count in 8s. Stop after 5 jumps."),
            T(arrow_at(US, 1000, 5, 800), "Give the first step: each space is 200. Students count to the arrow.")]


def d18():
    TT, OS, IM, WP = "The 5 and 10 times-tables", "One-step multiplication and division word problems", "Understand improper fractions", "What is perimeter?"
    TR = [(0, 4.199), (2.714, 0), (7, 4.199)]
    return [T(bars_show(IM, 7, 4), "Prerequisite first: count the parts in 1 bar, 4. Then count the shaded parts."),
            T(sides(WP, TR, [5, 6, 7], "cm", "Find the perimeter of the triangle.", tri(TR, s=36, labels=["5 cm", "6 cm", "7 cm"], fs=24)), "Fewer: add 5 and 6 first. Then add 7."),
            T(groups(TT, 7, 5, "7 children each hold up 5 fingers. How many fingers are there?", "children", gbar(7, "5", "?"), "fingers"), "Act it out: 7 students hold up 5 fingers. Count in 5s."),
            T(group(OS, 32, 4, "There are 32 wheels. One car has 4 wheels. How many cars are there?", "cars", "wheels on each car"), "Pattern first: count in 4s to 32. Then count the jumps."),
            T(perim(WP, 7, 3, "Each square is 1 cm. Find the perimeter of the rectangle.", pgrid(rect_cells(0, 0, 7, 3), s=36), "cm"), "Fewer: count the top edge first, 7. Then go around, side by side."),
            T(groups(OS, 7, 9, "Reem buys 7 tickets. Each ticket costs 9 riyals. How much does she pay?", "tickets", gbar(7, "9", "?"), "riyals"), "Smaller: find the cost of 2 tickets first. Then 7 tickets."),
            T(halves_in(IM, 5, 2, "halves", "There are 5 oranges. Each orange is cut into 2 equal halves. How many halves are there? Circle the fraction.", "orange"), "Act it out: cut 5 paper circles in half. Count the halves."),
            T(groups(TT, 9, 10, "One box holds 10 crayons. How many crayons are in 9 boxes?", "boxes", gbar(9, "10", "?"), "crayons"), "Pattern first: count in 10s. Stop after 9 jumps.")]


def d19():
    T2, SG, PA, MA = "The 2, 4 and 8 times-tables", "Sharing and grouping", "Partition shapes into equal areas", "Add and subtract mass"
    return [T(share(SG, 18, 6, "6 friends share 18 stickers equally. How many stickers does each friend get?", "stickers", "for each friend"), "Act it out: share 18 counters into 6 cups, 1 at a time."),
            T(one_part(PA, 4, "The rectangle has equal parts. What fraction of the area is shaded?", rparts([.25, .5, .75], shade=(0,)), ["1/3", "4/1", "1/4"], "the fraction of the area that is shaded", "The shaded part is 1/4 of the area.", "parts", "Writes 1/3: counts only the white parts.", [with_eq(OWN, "4 equal parts"), with_eq(OWN, "1 shaded part"), with_eq(OWN, "1 part of 4 = [1/4]")]), "Point: touch each part and count 1 to 4. Then point to the shaded part."),
            T(doubles(T2, 7), "Fewer: do 7 × 2 and 7 × 4 first. Then double again."),
            T(together(MA, "A box of rice is 350 g. A box of dates is 270 g. What is the total mass?", 350, 270, "g", "the total mass", "The total mass is 620 g.", ("rice", "dates")), "Smaller: add 300 and 200 first. Then add 50 and 70."),
            T(split_squares(PA, 3, 5, 5, "The rectangle has 15 squares. We cut it into 5 equal parts. How many squares are in each part?"), "Point: draw a line after the first column. How many squares are in it?"),
            T(kg_more(MA, "Cat", (4, 300), "Rabbit", (2, 100), "A cat is 4 kg 300 g. A rabbit is 2 kg 100 g. How much heavier is the cat?"), "Fewer: subtract only the grams first, 300 − 100."),
            T(group(SG, 24, 8, "There are 24 books. One shelf holds 8 books. How many shelves do we need?", "shelves", "on each shelf"), "Pattern first: count in 8s to 24. Then count the jumps."),
            T(double_fact(T2, 4, 9), "Give the first step: 8 is double 4. Students double 36.")]


def d20():
    M3, D8, CF, PP = "Multiples of 3", "Divide by 8", "Compare and order non-unit fractions", "Perimeter of polygons"
    HS = [(0, 3), (4, 0), (8, 3), (8, 7), (0, 7)]
    # a shape with 4 sides of 9 (bottom), 7 (right), 8 (top) and 6 (left), true to scale
    import math; D_ = (.6, -(36 - .36) ** .5); dx, dy = D_[0] - 9, D_[1]; dd = math.hypot(dx, dy); u = (49 - 64 + dd * dd) / (2 * dd); v_ = (49 - u * u) ** .5; C_ = (9 + u * dx / dd - v_ * dy / dd, u * dy / dd + v_ * dx / dd)
    if C_[1] > -1: C_ = (9 + u * dx / dd + v_ * dy / dd, u * dy / dd - v_ * dx / dd)
    Q = [D_, C_, (9, 0), (0, 0)]; ty = min(y for _, y in Q); Q = [(x, y - ty) for x, y in Q]
    return [T(sides(PP, HS, [5, 5, 4, 8, 4], "cm", "Find the perimeter of the pentagon.", tri(HS, s=26, labels=["5 cm", "5 cm", "4 cm", "8 cm", "4 cm"], fs=22)), "Fewer: write the 5 numbers in a list first. Then add 2 at a time."),
            T(pick_multiples(M3, [12, 17, 21, 25, 30], 3), "Pattern first: count in 3s together. Say yes or no for each number."),
            T(cmpf(CF, (2, 3), (2, 8), "Which fraction is greater? Circle it.", bars([(2, 3), (2, 8)], unit=300, h=46), choices(["2/3", "2/8"]), "Both have 2 parts. Thirds are bigger parts than eighths.", "Picks 2/8 because 8 is more than 3."), "Point: put a finger at the end of each shaded part. Which one goes farther?"),
            T(group(D8, 48, 8, "48 students sit at tables. 8 students sit at each table. How many tables are there?", "tables", "at each table"), "Pattern first: count in 8s to 48. Then count the jumps."),
            T(cmpf(CF, (3, 8), (7, 8), "Use the bars. Write &lt; or &gt;.", pair((3, 8), (7, 8)), "", "All the parts are eighths. 7 parts is more than 3 parts.", "Writes >: mixes up the 2 signs."), "Say it first: “3 eighths is less than 7 eighths.” Then write the sign."),
            T(sides(PP, Q, [8, 7, 9, 6], "m", "The perimeter is 30 m. Find the missing side.", tri(Q, s=24, labels=["8 m", "?", "9 m", "6 m"], fs=22), miss=1), "Give the first step: 8 + 9 + 6 = 23. Students go on to 30."),
            T(share(D8, 64, 8, "8 children share 64 beads equally. How many beads does each child get?", "beads", "for each child"), "Pattern first: count in 8s to 64. Then count the jumps."),
            T(count_on(M3, 3, 33, 5, (2, 4)), "Fewer: say 33, 36 together. Students add 3 to find the next number.")]


def d21():
    S7, PT, EB, H24 = "7 times-table and division facts", "Patterns on the multiplication table", "Equivalent fractions as bar models", "Convert to the 24 hour clock"
    return [T(missing(S7, 7, 49), "Pattern first: count in 7s to 49. Then count the jumps."),
            T(clock24(H24, 5, 20, "It is 5:20 p.m. Write the time on the 24-hour clock."), "Give the first step: 5 + 12 = 17. Students write the minutes."),
            T(equiv(EB, 2, 3, 3, fbars([R(3, 2, lab=(2, 3)), R(9, 0, lab="box")], unit=300, h=46, gap=12, fs=32), "Shade the bottom bar to show the same amount. Write the fraction."), "Point: put a finger at the end of the blue part. Go straight down."),
            T(column_blanks(PT, 4, 6, (3, 5)), "Pattern first: count in 4s down the column together."),
            T(equiv(EB, 1, 4, 3, fbars([R(4, 1, lab=(1, 4)), R(12, 0, lab="box")], unit=300, h=46, gap=12, fs=32), "Shade the bottom bar to show the same amount. Write the fraction."), "Point: put a finger at the end of the blue part. Go straight down."),
            T(groups(S7, 9, 7, "One box holds 7 markers. How many markers are in 9 boxes?", "boxes", gbar(9, "7", "?"), "markers"), "Pattern first: count in 7s. Stop after 9 jumps."),
            T(odd_even(PT, 5, 7), "Smaller: try 3 × 3 first. Is 9 odd or even?"),
            T(clock24(H24, 8, 50, "A movie starts at 8:50 p.m. Write the time on the 24-hour clock."), "Give the first step: 8 + 12 = 20. Students write the minutes.")]


def d22():
    M3N, RF, MS, VC = "Multiply three numbers", "Related facts - multiplication and division", "Make shapes", "Four operations with volume and capacity"
    return [T(more_squares(MS, ["###", "####"], 7, 12), "Act it out: put 7 tiles down. Add tiles and count on to 12."),
            T(tens_fact(RF, 3, 8), "Partly done: say “3 times 8 tens is 24 tens”. Students write 240."),
            T(groups(VC, 6, 5, "A big bottle holds 5 liters of water. How many liters do 6 bottles hold?", "bottles", gbar(6, "5", "?"), "liters"), "Pattern first: count in 5s. Stop after 6 jumps."),
            T(three(M3N, "There are 3 boxes. Each box has 2 rows of 5 muffins. How many muffins are there?", 2, 5, 3, "muffins", "Find 1 box first:"), "Fewer: find only 1 box first. 2 rows of 5 is 10."),
            T(part_of(VC, 85, 37, "A tank has 85 liters of water. We use 37 liters. How many liters are left?", "liters", "liters that we use", "water that is left"), "Smaller: 10 liters, use 4 liters first. How many are left?"),
            T(three(M3N, "Multiply 5 × 8 × 2. Start with an easy pair.", 5, 2, 8, "", "Start with the easy pair:", story=False), "Give the first step: 5 × 2 = 10. Students multiply 10 by 8."),
            T(rows_of(MS, 18, 3), "Act it out: put 18 tiles in 3 equal rows. Count 1 row."),
            T(tens(RF, "There are 4 boxes. Each box has 70 paper cups. How many paper cups are there?", 4, 70, "cups", [EQUAL(4, 70), COL("x", 70, 4), {"k": "areamodel", "a": 70, "b": 4, "split": "place"}], "4 × 7 = 28, so 4 × 70 = 280.", "Forgets the ten: 4 × 7 = 28."), "Smaller: do 4 × 7 first. Then 4 × 7 tens.")]


def d23():
    M9, PM, UF, IP = "Multiply and divide by 9", "Properties of multiplication: commutative, identity and distributive", "Compare and order unit fractions", "Interpret picture graphs"
    return [T(pic_read(IP, ["Sunday", "Monday", "Tuesday"], [8, 14, 12], 1, 4, "book", "How many books do the students read on Monday?"), "Fewer: read the key together. Count only the whole circles first."),
            T(facts(M9, 9, 4), "Partly done: write 36 first in both facts. Students write the rest."),
            T(split_rows(PM, 7, 6, 5), "Give the first step: 5 × 6 = 30. Students find 2 × 6."),
            T(cmpf(UF, (1, 3), (1, 8), "Which fraction is greater? Circle it.", bars([(1, 3), (1, 8)], unit=300, h=46), choices(["1/3", "1/8"]), "Both have 1 part. A third is a bigger part than an eighth.", "Picks 1/8 because 8 is more than 3."), "Act it out: share 1 paper strip with 3 friends, then with 8 friends."),
            T(group(M9, 72, 9, "There are 72 tiles. We put 9 tiles in each row. How many rows are there?", "rows", "in each row"), "Pattern first: count in 9s to 72. Then count the jumps."),
            T(order_units(UF, [5, 2, 10]), "Fewer: order only 1/2 and 1/10 first. Then put in 1/5."),
            T(pic_more(IP, ["Red", "Blue", "Green"], [50, 20, 40], 0, 1, 10, "vote", "How many more votes does Red have than Blue?"), "Fewer: read only the row for Red first. Then read Blue."),
            T(turn(PM, 4, 6), "Act it out: turn the paper. Count the rows again.")]


def d24():
    T9, DD, ML, TG = "The 3, 6 and 9 times-tables", "Divide a 2-digit number by a 1-digit number (1)", "Find missing lengths in rectilinear shapes", "Triangles"
    return [T(threes(T9, 4), "Partly done: say “6 is 2 threes”. Students add 12 and 12."),
            T(isosceles(TG, [[6, 4, 5], [4, 6, 6], [7, 3, 5]]), "Fewer: look at triangle A only. Are 2 sides the same?"),
            T(part_divide(DD, 78, 3, 60), "Give the first step: 60 ÷ 3 = 20. Students find 18 ÷ 3."),
            T(miss_side(ML, 9, 7, 4, 3, "cm", 2), "Point: trace the top sides with a finger. Together they are 9 cm."),
            T(right_tri(TG, [([(0, 3), (0, 0), (3.6, 3)], 0), ([(0, 3.1), (1.8, 0), (3.6, 3.1)], None), ([(0, 1.8), (2.4, 0), (3.75, 1.8)], 1), ([(0, 1.7), (2, 0), (5, 1.7)], None)]), "Fewer: check only triangle A and triangle B first."),
            T(miss_side(ML, 13, 8, 7, 4, "m", 4), "Point: trace the 2 short sides that go across, 7 m and 6 m."),
            T(groups(T9, 10, 6, "There are 10 rows of chairs. Each row has 6 chairs. How many chairs are there?", "rows", gbar(10, "6", "?"), "chairs"), "Smaller: find 5 rows first. Then double."),
            T(part_divide(DD, 56, 4, 40, "56 pancakes go on 4 plates equally. How many pancakes are on each plate?", "pancakes"), "Give the first step: 40 ÷ 4 = 10. Students find 16 ÷ 4.")]


def d25():
    MZ, TW, FA, ST = "Multiply by 1 and 0", "Two-step word problems with the four operations", "Equivalent fraction families", "Solve problems with time"
    return [T(two_steps(TW, "Huda buys 5 packs of 6 stickers. She gives 9 stickers to a friend. How many stickers does she have now?", 5, 6, "−", 9, "stickers", "how many stickers Huda has now", "Stops at 30: does only the first step."), "Give the first step: 5 × 6 = 30. Students subtract 9."),
            T(family(FA, 2, 3, (1, 2, 4)), "Point: put a finger at the end of 2/3. Go straight down."),
            T(zero_groups(MZ, 7, "There are 7 plates. Each plate has 0 dates. How many dates are there?", "dates"), "Act it out: put out 7 empty plates. Count the dates."),
            T(ends_at(ST, 3, 20, 35, "An art class starts at 3:20 p.m. It lasts 35 minutes. What time does it end?"), "Fewer: count on 30 minutes first. Then count on 5 more."),
            T(family(FA, 1, 2, (1, 2, 4)), "Point: put a finger at the end of 1/2. Go straight down."),
            T(two_steps(TW, "There are 3 tables with 8 students each. 7 more students stand. How many students are there?", 3, 8, "+", 7, "students", "how many students there are", "Adds all the numbers: 3 + 8 + 7 = 18."), "Give the first step: 3 × 8 = 24. Students add 7."),
            T(past_hour(ST, 4, 50, 15, "Omar walks home from 4:50 to 5:15. How many minutes does he walk?"), "Give the first step: 4:50 to 5:00 is 10 minutes. Students go on to 5:15."),
            T(one_zero(MZ, 23), "Smaller: try 3 × 1 and 3 × 0 with cups and cubes first.")]


def d26():
    M7, FP, CP, IN = "Multiply and divide by 7", "Factor pairs", "Calculate the perimeter of rectilinear shapes", "Measure to the half and quarter inch"
    return [T(inches(IN, 3, 2, "pencil", "How long is the pencil?", ["3 inches", "3 1/2 inches", "4 1/2 inches"]), "Choice of 2: is it 3 inches or 3 1/2 inches? Look at the end."),
            T(share(M7, 28, 7, "7 players share 28 cards equally. How many cards does each player get?", "cards", "for each player"), "Act it out: give 28 cards to 7 students, 1 at a time."),
            T(lperim(CP, 12, 7, 7, 3, "cm", "Find the perimeter of the shape.", hide=(2, 3)), "Give the first step: find the 2 missing sides together, 5 and 4."),
            T(factor_pairs(FP, 18), "Act it out: make 18 counters into 1 row, 2 rows and 3 rows."),
            T(missing(M7, 7, 35), "Pattern first: count in 7s to 35. Then count the jumps."),
            T(pick_factors(FP, 12, [2, 3, 5, 6, 8]), "Act it out: try to make equal rows with 12 counters."),
            T(inches(IN, 4, 3, "ribbon", "How long is the ribbon?", ["4 1/4 inches", "4 3/4 inches", "5 3/4 inches"]), "Fewer: find the 4 first. Then count the small spaces after it."),
            T(lperim(CP, 9, 8, 3, 5, "m", "A playground has this shape. Find the perimeter of the playground.", hide=(2, 3)), "Give the first step: find the 2 missing sides together, 6 and 3.")]


def d27():
    S6, D1, DA, H12 = "6 times-table and division facts", "Divide a number by 1 and itself", "Distributive and additive area", "Convert from the 24 hour clock"
    return [T(facts(S6, 6, 8), "Partly done: write 48 first in both facts. Students write the rest."),
            T(split_area(DA, 5, 4, 3, "square units"), "Give the first step: 5 × 4 = 20. Students find 5 × 3."),
            T(clock12(H12, 16, 10, "Write this time on the 12-hour clock."), "Give the first step: 16 − 12 = 4. Students write the minutes."),
            T(one_each(D1, 20, "There are 20 chairs. One student sits on each chair. How many students are there?", "students"), "Act it out: give 1 counter to each student. Count the students."),
            T(self_one(D1, 17), "Smaller: try 3 ÷ 3 and 3 ÷ 1 with counters first."),
            T(groups(S6, 7, 6, "An ant has 6 legs. How many legs do 7 ants have?", "ants", gbar(7, "6", "?"), "legs"), "Pattern first: count in 6s. Stop after 7 jumps."),
            T(split_area(DA, 7, 5, 4, "square units"), "Give the first step: 7 × 5 = 35. Students find 7 × 4."),
            T(clock12(H12, 22, 35, "A plane leaves at 22:35. Write this time on the 12-hour clock."), "Give the first step: 22 − 12 = 10. Students write the minutes.")]


def d28():
    S9, UF, NF, YM = "9 times-table and division facts", "Use factor pairs", "Fractions on a number line", "Years, months, weeks and days"
    return [T(on_line(NF, "Which fraction is the arrow at?", 4, 3, fnl(4, w=440, labels="ends", arrow=3, fs=30), choices(["3/5", "3/4", "1/4"]), "3/4", "Picks 3/5: counts the marks, not the spaces."), "Point: touch each space from 0 and count 1, 2, 3."),
            T(missing_dots(S9, 9, 81), "Pattern first: count in 9s to 81. Then count the jumps."),
            T(units(YM, 3, 7, "week", "days", "Sara stays with her grandmother for 3 weeks and 2 days. How many days is that?", 2), "Fewer: find the days in 3 weeks first. Then add 2."),
            T(with_factors(UF, 15, 6, 2, 3), "Give the first step: 15 × 2 = 30. Students multiply 30 by 3."),
            T(groups(S9, 8, 9, "There are 8 teams. Each team has 9 players. How many players are there?", "teams", gbar(8, "9", "?"), "players"), "Pattern first: count in 9s. Stop after 8 jumps."),
            T(on_line(NF, "Which letter shows 2/6?", 6, 2, fnl(6, w=500, labels="ends", letters={1: "A", 2: "B", 4: "C"}, fs=30), fr(pick("A", "B", "C")), "B", "Picks A: counts the mark at 0."), "Point: touch each space from 0 and count 1, 2."),
            T(with_factors(UF, 14, 4, 2, 2), "Give the first step: 14 × 2 = 28. Students double 28."),
            T(units(YM, 3, 12, "year", "months", "Ali is 3 years old today. How many months is that?"), "Pattern first: count in 12s. 12, 24 ...")]


def d29():
    EF, PR, ML, SG = "Efficient multiplication", "Perimeter of regular polygons", "Measure and estimate mass and liquid volume (g, kg, ml, l)", "Draw scaled picture and bar graphs"
    return [T(circles_for(SG, ["Cats", "Birds", "Fish"], [12, 28, 20], 1, 4, "pet", "Students have 28 birds. How many dots do we draw for Birds?"), "Fewer: read the key together. Draw 1 dot and say “4”."),
            T(tens_ones(EF, 6, 14), "Give the first step: 6 × 10 = 60. Students find 6 × 4."),
            T(regular(PR, 5, 6, "cm"), "Pattern first: point to each side and count in 6s."),
            T(scale_(ML, "What is the mass of the rice?", dial2(400, r=120), "400 g", 400, "g", [{"k": "scale", "mode": "dial", "value": 400, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, NL(0, 1000, 100, marks=[400]), STICK(100, 4)], "the mass of the rice", "The dial goes up to 1,000 g. Each long mark is 100 g.", "Count in 100s to the needle: 400.", "mass", fr("{B} g")), "Pattern first: count in 100s around the dial. Stop at the needle."),
            T(near_ten(EF, 5, 19), "Give the first step: 5 × 20 = 100. Students subtract 5."),
            T(part_of(ML, 650, 400, "A pitcher has 650 mL of juice. We pour out 400 mL. How many mL are left?", "mL", "mL that we pour out", "juice that is left"), "Smaller: 6 cups, pour out 4 cups first. How many are left?"),
            T(bar_stop(SG, ["Dates", "Nuts", "Figs"], [30, 45, 50], 1, 0, 15, 10, 60, "Bags", "The shop sells 15 more bags of Nuts than Dates. Where does the bar for Nuts stop?", "15 more"), "Give the first step: Dates is 30. Students add 15."),
            T(regular(PR, 6, 7, "cm", back=True), "Act it out: share 42 counters into 6 cups. Count 1 cup.")]


CCB = {10: "3.NBT.A.2, 3.OA.C.7, 3.NF.A.1, 3.MD.C.5", 11: "3.MD.A.1, 3.NBT.A.2, 3.OA.C.7, 3.MD.B.3", 12: "3.NBT.A.3, 3.OA.A.2, 3.MD.D.8, 3.NBT.A.1", 13: "3.NBT.A.2, 3.OA.A.1, 3.OA.C.7, 3.NF.A.3.A", 14: "3.NF.A.1, 3.NBT.A.2, 3.OA.A.3, 3.OA.C.7",
       15: "3.OA.C.7, 3.OA.D.9, 3.MD.C.6, 2.MD.B.6", 16: "3.NBT.A.2, 3.OA.C.7, 3.NF.A.1, 3.MD.A.1", 17: "3.OA.C.7, 4.NBT.A.1, 3.NBT.A.1, 3.MD.B.3", 18: "3.OA.C.7, 3.OA.A.3, 3.NF.A.1, 3.MD.D.8", 19: "3.OA.C.7, 3.OA.A.2, 3.G.A.2, 3.MD.A.2",
       20: "3.OA.C.7, 3.MD.D.8", 21: "3.OA.C.7, 3.OA.D.9, 3.NF.A.3.B, 3.MD.A.1", 22: "3.OA.B.5, 3.OA.B.6, 3.MD.B.3, 3.MD.A.2", 23: "3.OA.C.7, 3.OA.B.5, 3.NF.A.3.D, 3.MD.C.6", 24: "3.OA.C.7, 3.OA.B.5, 3.NF.A.3.D, 3.G.A.1",
       25: "3.OA.B.5, 3.OA.D.8, 3.NF.A.3.B, 3.MD.A.1", 26: "3.OA.C.7, 3.OA.A.4, 3.MD.D.8, 3.MD.B.4", 27: "3.OA.C.7, 3.OA.B.6, 3.MD.C.7.C, 3.MD.A.1", 28: "3.OA.C.7, 3.NF.A.2, 3.MD.A.1, 3.MD.B.3", 29: "3.OA.B.5, 3.MD.D.8, 3.MD.A.2"}


# Priority has 6 of these days, and it does not teach every lesson of Standard: these pairs changed places inside their week,
# so that a day Priority has holds only lessons it was taught (review_days.py --check). (day, its lesson, other day, its lesson)
SWAP = [(13, "Draw bar charts", 11, "Equivalent fractions on a number line"), (15, "Estimate with money (riyals and dirhams)", 17, "Use scales"),
        (16, "Divide by 4", 19, "The 2, 4 and 8 times-tables"), (23, "Interpret picture graphs", 22, "Make shapes"),
        (24, "Find missing lengths in rectilinear shapes", 20, "Compare and order non-unit fractions"),
        (28, "Use factor pairs", 29, "Draw scaled picture and bar graphs")]


def problems(n):
    ps = globals()[f"d{n}"]()
    for a, x, b, y in SWAP:
        if n not in (a, b): continue
        if n == b: x, b, y = y, a, x
        new = iter([p for p in globals()[f"d{b}"]() if p["_r"]["src"] == y])
        ps = [next(new) if p["_r"]["src"] == x else p for p in ps]
        assert next(new, None) is None, (n, x, y)
    return ps


def make(n): return day(n, "Grade 3", problems(n), CCB[n])
