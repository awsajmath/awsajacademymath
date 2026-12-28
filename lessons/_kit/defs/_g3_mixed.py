"""The 72 problems of the 9 Grade 3 mixed review days (weeks 33 and 34, Tim 26 Dec 2026). Each day takes 4 lessons of the
year and has 2 new problems from each; no lesson is used twice in the 2 weeks. Every answer is worked out again by
handoff/team/tests/mixed_review_check.py."""
import re
from fractions import Fraction as Fr
import svg
from lessons import choices
from defs._mixed_review import P, day, OWN, DONE, with_eq, bar_n, bar_p, col_pics
from defs._yb18 import fr, frs, big, pick
from defs._yb24 import pair, ordr, bars, vstack
from defs._yb20 import fnl, barsm
from defs._yb48 import rect, square
from defs._yb46 import clock
from defs._yb49 import se_clocks
from defs._yb47 import kgdial, dial2, jug
from defs._yb55 import bar_graph, qshape, qrow
from defs._yb57 import pshape, shape_row
from defs._yb64 import arr
from defs._yb41 import area as squares, rect_cells
from defs._cc_b3 import area, bar, cmpbars
from defs._cc_b4 import lplot
from defs._g3_3dig import colm
from defs._g3_rounding import rline
from defs._g3_fractions import eqm
from defs._g4_fractions_b import fbars, R
from defs.g4_recognise_equivalent_fractions import wall
from defs._w10_g2g3 import bags
from defs.g3_perimeter_on_a_grid import pgrid
from defs.g3_one_step_multiplication_division_word_problems import bar as gbar, grouping_bar
from defs._g3gap import COL, PV, MULT, ARR, EG, NL, FB, CLK, MON, BAR, PW, SH, GRID, CMP, FL

SUB, ADD2, ADD1 = "Subtract two 3-digit numbers - more than one exchange", "Add two 3-digit numbers - more than one exchange", "Add two 3-digit numbers - one exchange"
NC = lambda s: s.replace("<rect ", '<rect data-cell="0" ')
CMPB = lambda n1, a, n2, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": n1, "value": a}, {"label": n2, "value": b}], "diff": "?", "answer": abs(a - b)}
SHARE = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": t // g}
GROUP = lambda t, e: {"k": "barmodel", "mode": "group", "groups": "?", "each": e, "total": t, "answer": t // e}
EQUAL = lambda g, e: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "answer": g * e}
CHART = lambda c, v, st, mx, ax: {"k": "barchart", "cats": c, "vals": v, "step": st, "max": mx, "axis": ax}
LPT = lambda a, b, d, data: {"k": "lineplot", "from": a, "to": b, "den": d, "data": [float(x) for x in data]}
SHP = lambda *n: SH(*n, show=("sides", "angles"))
F = lambda n, d: f"{n}/{d}"
STICK = lambda step, n: {"k": "countingstick", "step": step, "ask": [n], "answer": step * n}
RECT = lambda l, w: {"k": "geoboard", "size": max(l, w) + 1, "shapes": [[[0, 0], [l, 0], [l, w], [0, w]]], "show": ["perimeter"]}

SIDES = lambda l, w, u, on=(): {"k": "shape", "shapes": [{"p": [[0, 0], [l, 0], [l, w], [0, w]], "sides": [f"{l} {u}", f"{w} {u}"] * 2, "trace": list(on)}]}
CLOCKP = lambda h, m, lab, on=None: {"k": "clock", "times": [f"{h}:{m:02d}"], "names": [lab], **({"shade": on} if on else {})}
LINEF = lambda d, n, end=False: {"k": "line", "lo": 0, "hi": 1, "step": 1 / d, "lab": "ends", "fmt": f"f{d}", "jumps": [[i / d, (i + 1) / d, str(i + 1)] for i in range(n)], **({"pts": [[n / d, f"{n}/{d}", "b"]]} if end else {})}
PIZZA = lambda n, d: {"k": "pie", "pies": [{"parts": [[1, "", "o" if i < n else "w"] for i in range(d)]}]}


def SORT2(items, boxes, ans):
    """2 cards that go in 2 boxes, with the reason for each one."""
    return {"k": "sorter", "items": [x[0] for x in items], "groups": boxes, "answers": [x[1] for x in items],
            "work": {"do": "boxes", "items": items, "boxes": boxes, "ask": "Which number is the [minutes]? Which number is the [hour]?", "fin": f"Write [{ans}].",
                     "why": "The long hand shows minutes. The short hand shows hours.", "echo": f"{ans}.", "eq": ["Write:", ans]}}


def TBL(head, rows, hl, say, why, echo, ask="Fill in the table, 1 row at a time."):
    """a table that fills in step by step. rows: [name, value]; "@1" in a value: it comes in step 1. hl: the row in color in each step."""
    say = [ask] + say[:-1] + [f"{say[-1]} // {why} // {echo}"]; ans = re.findall(r"\[(.+?)\]", say[-1])[-1]
    return {"k": "datatable", "cols": head[1:], "rows": [r[0] for r in rows], "data": [["?" if "@" in x else x for x in r[1:]] for r in rows], "corner": head[0],
            "work": {"do": "table", "head": head, "rows": rows, "hl": [-1] + hl, "say": say, "eq": ["Answer:", ans]}}



# ------------------------------------------------------------ one function for each kind of problem
def add(src, a, b, ones, tens, hund, story=None, what=None, unit=""):
    s = a + b; w = what or f"{a} + {b}"
    end = f"The total is {s}{' ' + unit if unit else ''}."
    return P(src, story or f"Add {a} + {b}.", f"{s}{' ' + unit if unit else ''}", [COL("+", a, b), {"k": "base10", "a": a, "b": b, "op": "+"}, PV(s)], w,
             ([f"The 2 groups go together, so add: {a} + {b}."] if story else []) + [ones, tens, hund], "10 ones make 1 ten. 10 tens make 1 hundred.",
             ["Add the ones first.", "10 in a column? Exchange.", end], "Forgets to add the exchanged 1.",
             [f"Build {a} and {b} with base 10 blocks.", "Put the ones together. Exchange 10 ones for 1 ten.", f"Count the blocks: {s}."],
             ["Write the digits in the H, T, O chart.", "Add each column. Start with the ones."], svg="" if story else colm(str(a), str(b), "+", n=3),
             work=fr("{B} " + unit) if story else "", keep=[bar_p([(a, a), (b, b)], "?")] + col_pics("+", a, b) if story else None, ask="Do we put together or take away?" if story else "Which column do we add first?")


def sub(src, a, b, ones, tens, hund, story=None, what=None, unit=""):
    r = a - b
    return P(src, story or f"Subtract {a} − {b}.", f"{r}{' ' + unit if unit else ''}", [COL("-", a, b), {"k": "base10", "a": a, "b": b, "op": "−"}, NL(0, a, None, labels=[0, b, a], jumps=[[b, a, f"+{r}"]])],
             what or f"{a} − {b}", ([f"Some go away, so subtract: {a} − {b}."] if story else []) + [ones, tens, hund],
             "When the top digit is too small, exchange 1 from the next column.", ["Not enough? Exchange.", "Subtract each column.", f"The answer is {r}{' ' + unit if unit else ''}."],
             "Takes the small digit from the big digit in each column.", [f"Build {a} with base 10 blocks.", "Exchange 1 ten for 10 ones. Exchange 1 hundred for 10 tens.", f"Take away {b}. Count what is left: {r}."],
             [f"Write {a} above {b} in the H, T, O chart.", "Exchange when the top digit is too small."], svg="" if story else colm(str(a), str(b), "−", n=3),
             work=fr("{B} " + unit) if story else "", keep=[bar_p([(b, b), (r, "?")], a)] + col_pics("-", a, b) if story else None, ask="Do we put together or take away?" if story else "Are there enough ones?")


def groups(src, g, e, prompt, thing, pic, unit, wrong=None):
    t = g * e
    return P(src, prompt, f"{g} × {e} = {t} {unit}", [EG(g, e, t), EQUAL(g, e), MULT(e, g)], f"how many {unit} there are in all",
             [f"There are {g} equal groups of {e}.", f"Equal groups, so multiply: {g} × {e}.", f"{g} × {e} = {t}. There are {t} {unit}."],
             "Every group has the same number, so we can multiply.", [f"{g} groups of {e}.", "Equal groups, so multiply.", f"There are {t} {unit}."],
             wrong or f"Adds the 2 numbers: {g} + {e} = {g + e}.", [f"Make {g} groups of {e} counters.", f"Count in {e}s: {t}."],
             [f"Draw {g} circles. Put {e} dots in each one.", f"Count in {e}s."], svg=pic, work=fr("{B} × {B} = {B}"), ask="Are the groups equal?")


def share(src, t, g, prompt, unit, each):
    q = t // g
    return P(src, prompt, f"{t} ÷ {g} = {q} {unit}", [SHARE(t, g), EG(g, q, t), MULT(g, q)], f"how many {unit} {each}",
             [f"All the {unit}: {t}. Equal groups: {g}.", f"Share equally, so divide: {t} ÷ {g}.", f"{q} × {g} = {t}, so {t} ÷ {g} = {q}."],
             "To share equally is to divide.", ["Share equally, so divide.", f"{t} shared into {g} groups.", f"{q} {unit} {each}."],
             f"Multiplies or subtracts: {t} − {g} = {t - g}.", [f"Take {t} counters and {g} cups.", "Put 1 counter in each cup. Go around again.", f"Count 1 cup: {q}."],
             [f"Draw a bar with {g} equal parts.", f"Write {t} on top. Find 1 part."], svg=gbar(g, "?", str(t)), work=fr("{B} ÷ {B} = {B}"), keep=[OWN, OWN, bar_n(g, q, q, t)], ask="Do we make more, or do we share?")


def facts(src, a, b):
    t = a * b
    return P(src, f"{a} × {b} = {t}. Write the 2 division facts.", f"{t} ÷ {a} = {b}; {t} ÷ {b} = {a}", [ARR(a, b, showTotal=True), {"k": "factfamily", "whole": t, "parts": [a, b]}, MULT(b, a)],
             f"the 2 division facts for {a} × {b} = {t}", [f"The total is {t}. It goes first when we divide.", f"{t} shared into {a} equal groups: {t} ÷ {a} = {b}.", f"{t} shared into {b} equal groups: {t} ÷ {b} = {a}."],
             "Multiplication and division use the same 3 numbers.", ["The total goes first.", f"{t} ÷ {a} = {b}.", f"{t} ÷ {b} = {a}."], f"Writes {a} ÷ {t}: puts the total last.",
             [f"Make {a} rows of {b} counters.", f"Count the rows: {a}. Count 1 row: {b}."], [f"Draw {a} rows of {b} dots.", f"Ring each row: {t} ÷ {b} = {a}."],
             work=frs(f"{t} ÷ {a} = " + "{B}", f"{t} ÷ {b} = " + "{B}"), svg=arr(a, b, r=16, gap=9), ask="Which number is the total?")


def missing(src, a, t):
    q = t // a
    return P(src, "Find the missing number.", f"{q}", [MULT(a, q), ARR(a, q, showTotal=True), SHARE(t, a)], f"the number that goes with {a} to make {t}",
             [f"{a} groups of a number make {t}.", f"Think of division: {t} ÷ {a}.", f"{a} × {q} = {t}. The missing number is {q}."], "A missing number in × is a division question.",
             [f"{a} times what makes {t}?", f"{t} ÷ {a} = {q}.", f"The missing number is {q}."], f"Subtracts: {t} − {a} = {t - a}.", [f"Take {t} counters. Make {a} equal rows.", f"Count 1 row: {q}."],
             [f"Count in {a}s to {t}.", f"Count the jumps: {q}."], work=fr(f"{a} × " + "{B}" + f" = {t}"), ask="Do we know the total?")


def perim(src, l, w, prompt, pic, unit, add4=True):
    p = 2 * (l + w); sq = l == w
    return P(src, prompt, f"{p} {unit}", [RECT(l, w), BAR([l, w, l, w], "?", answer=p), NL(0, p, None, labels=[0, l, l + w, 2 * l + w, p], jumps=[[0, l, f"+{l}"], [l, l + w, f"+{w}"], [l + w, 2 * l + w, f"+{l}"], [2 * l + w, p, f"+{w}"]])],
             "the perimeter", [f"The perimeter is all the way around: {l}, {w}, {l} and {w}.", f"{l} + {w} = {l + w}. That is half the way around.", f"Double it: 2 × {l + w} = {p}. The perimeter is {p} {unit}."],
             "All 4 sides of a square are equal." if sq else "A rectangle has 2 long sides and 2 short sides.", ["Go all the way around.", "Add each side once.", f"The perimeter is {p} {unit}."],
             f"Finds the area: {l} × {w} = {l * w}." if not sq else f"Finds the area: {l} × {l} = {l * l}.", ["Put a string all the way around the shape.", "Measure the string."],
             ["Draw the shape. Write the length on all 4 sides.", "Add each side once."], svg=pic, work=fr("{B} " + unit), keep=None if add4 else [SIDES(l, w, unit), SIDES(l, w, unit, [0, 1]), SIDES(l, w, unit, [0, 1, 2, 3])], ask="Around the shape, or inside the shape?")


def areap(src, r, c, prompt, pic, unit):
    return P(src, prompt, f"{r} × {c} = {r * c} {unit}", [ARR(r, c, showTotal=True), {"k": "areatiles", "cols": c, "rows": r} if c < 9 else BAR([c] * r, "?", answer=r * c), MULT(c, r)], "the area", [f"The area is the space inside. There are {r} rows of {c} squares.", f"Rows of equal squares, so multiply: {r} × {c}.", f"{r} × {c} = {r * c}. The area is {r * c} {unit}."],
             "Area counts the squares inside. Each row has the same number.", ["Area is the space inside.", f"{r} rows of {c}.", f"The area is {r * c} {unit}."], f"Finds the perimeter: {2 * (r + c)}.",
             [f"Make {r} rows of {c} square tiles.", f"Count in {c}s."], [f"Draw {r} rows of {c} squares.", "Multiply the rows by the squares in 1 row."], svg=pic, work=fr("{B} × {B} = {B}"), ask="Around the shape, or inside the shape?")


def rnd(src, n, to):
    lo = n // to * to; hi = lo + to; mid = lo + to // 2; r = hi if n >= mid else lo
    where = "exactly halfway, so it goes up" if n == mid else f"closer to {r}"
    return P(src, f"Round {n} to the nearest {to}.", f"{r}", [{"k": "rounding", "n": n, "to": to}, NL(lo, hi, to // 10, labels=[lo, mid, hi], marks=[n]), {"k": "zoomline", "n": n, "from": lo, "to": hi, "showHalf": True, "round": str(to)}], f"{n} rounded to the nearest {to}",
             [f"{n} is between {lo} and {hi}.", f"Halfway is {mid}. {n} is {where}.", f"{n} rounds to {r}."], "5 or more goes up. 4 or less stays down." ,
             [f"{n} is between {lo} and {hi}.", f"Halfway is {mid}.", f"{n} rounds to {r}."], f"Rounds to {lo if r == hi else hi}: does not check halfway.", [f"Make a number line on the floor from {lo} to {hi}.", f"Stand at {n}. Walk to the nearest end."],
             [f"Draw a line from {lo} to {hi}. Mark {mid}.", f"Put a dot at {n}."], svg=rline(lo, hi, 10, value=n, labels=[lo, mid, hi], W=440, fs=28), work=fr(f"{n} rounds to " + "{B}"), ask=f"Which 2 {'tens' if to == 10 else 'hundreds'} is {n} between?")


def time_at(src, h, m):
    past = m <= 30; k = m if past else 60 - m; H = h if past else h % 12 + 1; w = "past" if past else "to"
    return P(src, "Write the time.", f"{k} minutes {w} {H}", [CLK(f"{h}:{m:02d}"), SORT2([[f"{k}", 0, f"The long hand shows {k} minutes {w}"], [f"{H}", 1, f"The short hand is {'just past' if past else 'nearly at'} {H}"]], [f"minutes {w}", "hour"], f"{k} minutes {w} {H}"),
              TBL(["Hand", "What it shows"], [["long hand", f"{k} minutes {w}@1"], ["short hand", (f"just past {H}" if past else f"nearly {H}") + "@2"], ["time", f"{k} minutes {w} {H}@3"]], [0, 1, 2],
                  [f"Count the minutes from the long hand to 12: |{k}|. It is on the {'right' if past else 'left'} side, so we say {w}.", f"The short hand is {'just past' if past else 'nearly at'} |{H}|.", f"The time is [{k} minutes {w} {H}]."], "The long hand shows minutes. The short hand shows hours.", f"{k} minutes {w} {H}.")], "the time on the clock",
             ([f"The short hand is just past {h}.", f"Count the minutes from 12 to the long hand: {m}.", f"The time is {k} minutes past {H}."] if past else
              [f"The long hand is on the left side, so we say “to”. The next hour is {H}.", f"Count the minutes from the long hand up to 12: {k}.", f"The time is {k} minutes to {H}."]),
             "On the right side we say past. On the left side we say to.", ["Long hand: minutes.", "Short hand: hours.", f"{k} minutes {w} {H}."], f"Writes {h} minutes: mixes up the 2 hands." if past else f"Writes {k} minutes to {h}: uses the hour before.",
             [f"Set a clock to {h} o'clock.", f"Move the long hand {m} minutes. Count in 5s, then in 1s."], ["Draw a clock.", "Write 5, 10, 15 ... outside the numbers."], svg=clock(h, m, r=120), work=fr("{B} minutes " + w + " {B}"), keep=[OWN, CLOCKP(h, m, f"{k} minutes", [0, m] if past else [m, 60]), CLOCKP(h, m, f"{k} minutes {w} {H}", [0, m] if past else [m, 60])], ask="Is the long hand on the past side or the to side?")


def lasts(src, h, a, b, prompt, pic):
    d = b - a
    return P(src, prompt, f"{d} minutes", [{"k": "timeline", "start": f"{h}:{a:02d}", "end": f"{h}:{b:02d}", "ticks": 5}, CLK(f"{h}:{a:02d}", f"{h}:{b:02d}"), NL(a, b, 5, jumps=[[a, b, f"+{d}"]])], "how many minutes it takes",
             [f"Start at {h}:{a:02d}. End at {h}:{b:02d}.", "Count on in 5s from the start to the end.", f"From {a} to {b} is {d}. It takes {d} minutes."], "Count on from the start time to the end time.",
             ["Find the start time.", "Count on to the end time.", f"It takes {d} minutes."], f"Writes {b}: reads only the end time.", [f"Set a clock to {h}:{a:02d}.", f"Move the long hand to {h}:{b:02d}. Count in 5s."],
             [f"Draw a line from {h}:{a:02d} to {h}:{b:02d}.", "Draw jumps of 5 minutes."], svg=pic, work=fr("{B} minutes"), ask="What time does it start?")


def cmpf(src, x, y, prompt, svg_, work, why, wrong):
    (a, b), (c, d) = x, y; g = Fr(a, b) > Fr(c, d); big_, small = (x, y) if g else (y, x)
    return P(src, prompt, F(*big_) if "ch" in work else f"{F(*x)} {'>' if g else '<'} {F(*y)}", ([FL([b, d])] if b != d else [FB(b, a)]) + [FB(b, a) if b != d else FB(d, c), CMP(F(*x), F(*y))], "which fraction is greater",
             [f"Look at the bars for {F(*x)} and {F(*y)}.", why, f"{F(*big_)} is greater than {F(*small)}."], "The longer shaded part is the greater fraction.",
             ["Look at the shaded parts.", "The longer part is greater.", f"{F(*big_)} is greater than {F(*small)}."], wrong, [f"Fold 1 strip into {b} equal parts" + (f" and 1 strip into {d} equal parts." if b != d else ". Do it 2 times."), "Shade the parts. Put the strips side by side."],
             ["Draw 2 bars of the same length.", "Shade each fraction. Compare the lengths."], svg=svg_, work=work, keep=[OWN, OWN, with_eq(OWN, f"[{F(*big_)}] > {F(*small)}") if "ch" in work else DONE], ask="Are the parts the same size?")


def equiv(src, n, d, k, svg_, prompt):
    N, D = n * k, d * k
    return P(src, prompt, f"{N}/{D}", [FL([d, D], marks=[F(n, d)]), FB(D, N), FB(d, n)], f"the fraction with {D} parts that is the same as {F(n, d)}",
             [f"Each part of the top bar becomes {k} parts of the bottom bar.", f"{n} shaded {'part becomes' if n == 1 else 'parts become'} {n} × {k} = {N} parts.", f"So {F(n, d)} = {F(N, D)}."], "Equivalent fractions show the same amount.",
             ["The bars have the same length.", "The same amount is shaded.", f"{F(n, d)} is the same as {F(N, D)}."], f"Shades {n} {'part' if n == 1 else 'parts'}: keeps the same top number.", [f"Fold a strip into {d} equal parts. Shade {n}.", f"Fold it again to make {D} equal parts. Count the shaded parts: {N}."],
             [f"Draw 2 bars of the same length: {d} parts and {D} parts.", "Draw a line straight down from the end of the shaded part."], svg=svg_, keep=[OWN, {"k": "frac", "items": [[n, d, F(n, d)], [N, D, "?"]]}, DONE], ask="Is the same amount shaded?")


def scale_(src, prompt, pic, a, val, unit, tool, goal, step1, step2, big_, work):
    return P(src, prompt, a, tool, goal, [step1, step2, f"The {'needle' if big_ == 'mass' else 'water'} is at {a}."], "Read the numbers on the scale. Then count the marks between them.",
             ["Look at the numbers.", "Count the marks.", f"It shows {a}."], "Counts each mark as 1.", [f"Use a real {'kitchen scale' if big_ == 'mass' else 'pitcher and water'}.", "Point to each mark and count."],
             ["Draw the scale. Write the number at each mark.", "Put an arrow at the right mark."], svg=pic, work=work, keep=None if big_ == "mass" else [OWN, OWN, with_eq(OWN, f"[{a}]", h=300)], ask="What is each mark worth?")


# ------------------------------------------------------------ the 9 days
def d1():
    E, Pm, Fc = "Multiplication - equal groups", "Perimeter of a rectangle", "Compare and order non-unit fractions"
    return [groups(E, 6, 3, "There are 6 bags. Each bag has 3 apples. How many apples are there?", "bags", bags([3] * 6, r=11), "apples"),
            perim(Pm, 7, 7, "A square has sides of 7 cm. Find the perimeter.", square(7), "cm"),
            sub(SUB, 452, 187, "2 ones is not enough to take 7. Exchange: 12 − 7 = 5.", "4 tens is not enough to take 8. Exchange: 14 − 8 = 6.", "3 hundreds − 1 hundred = 2 hundreds. The answer is 265."),
            cmpf(Fc, (3, 4), (3, 8), "Which fraction is greater? Circle it.", bars([(3, 4), (3, 8)], unit=300, h=46), choices(["3/4", "3/8"]), "Both have 3 parts. Fourths are bigger parts than eighths.", "Picks 3/8 because 8 is more than 4."),
            sub(SUB, 613, 245, "3 ones is not enough to take 5. Exchange: 13 − 5 = 8.", "0 tens is not enough to take 4. Exchange: 10 − 4 = 6.", "5 hundreds − 2 hundreds = 3 hundreds. 368 books are left.",
                story="A library has 613 books. Students take 245 books home. How many books are left?", what="how many books are left", unit="books"),
            cmpf(Fc, (5, 6), (2, 6), "Use the bars. Write &lt; or &gt;.", pair((5, 6), (2, 6)), "", "All the parts are sixths. 5 parts is more than 2 parts.", "Writes <: mixes up the 2 signs."),
            groups(E, 4, 8, "There are 4 boxes. Each box has 8 pencils. How many pencils are there?", "boxes", gbar(4, "8", "?"), "pencils"),
            perim(Pm, 9, 4, "A rug is 9 m long and 4 m wide. How far is it all the way around the rug?", rect(9, 4, unit="m"), "m", add4=False)]


def d2():
    A, Rr, T, D = "Area as multiplication", "Round to the nearest 100", "Tell the time to the minute", "Make equal groups – sharing"
    return [areap(A, 4, 6, "Each square is 1 square cm. Find the area in square cm.", area(4, 6, s=40), "square cm"), rnd(Rr, 368, 100), time_at(T, 4, 23),
            share(D, 24, 4, "4 friends share 24 dates equally. How many dates does each friend get?", "dates", "for each friend"),
            share(D, 35, 5, "Put 35 cards into 5 equal piles. How many cards are in each pile?", "cards", "in each pile"), time_at(T, 8, 47),
            areap(A, 3, 9, "A mat is 9 m long and 3 m wide. How many square meters does it cover?", area(3, 9, s=34, grid=False, top="9 m", left="3 m"), "square m"), rnd(Rr, 250, 100)]


def chart_read(src, cats, vals, step, top, ylab, i, prompt, unit, how):
    v = vals[i]
    return P(src, prompt, f"{v} {unit}", [CHART(cats, vals, step, top, ylab), {"k": "datatable", "cols": [ylab], "rows": cats, "data": [[x] for x in vals], "corner": ""}, NL(0, top, step, marks=[v])], f"the number for {cats[i]}",
             [f"The scale goes up in {step}s.", f"Find the bar for {cats[i]}. Go across from the top of the bar.", how], "The top of the bar shows the number.", [f"The scale goes up in {step}s.", "Go across from the top.", f"The bar shows {v} {unit}."],
             f"Reads {v - step // 2 if v % step else v + step}: does not look between the lines.", [f"Build the bar with cubes. 1 cube is {step}.", "Count the cubes."], ["Put a ruler on the top of the bar.", "Follow it to the scale."],
             svg=bar_graph(cats, vals, top, step=step, cw=90, gap=56, ylab=ylab, fs=28), work=fr("{B} " + unit), ask="What does the scale go up in?")


def d3():
    N, C, S6 = "Fractions on a number line", "Interpret charts", "6 times-table and division facts"
    def pt(prompt, d, n, svg_, work, a, wrong): return P(N, prompt, a, [NL(0, 1, None, den=d, labels="ends", marks=[round(n / d, 4)]), FB(d, n), FL([d], marks=[F(n, d)])], f"the place of {F(n, d)} on the line" if "letter" in prompt else "the fraction at the arrow",
        [f"From 0 to 1 there are {d} equal spaces. Each space is {F(1, d)}.", f"Count the spaces from 0: {n}.", f"{n} spaces of {F(1, d)} is {F(n, d)}."], "Count the spaces, not the marks.", [f"{d} equal spaces.", "Count the spaces from 0.", f"{a} shows {F(n, d)}." if len(a) == 1 else f"The arrow is at {F(n, d)}."], wrong,
        [f"Fold a strip into {d} equal parts.", f"Walk along {n} parts from 0."], [f"Draw a line from 0 to 1 with {d} equal spaces.", "Draw a jump for each space."], svg=svg_, work=work, keep=[OWN, LINEF(d, n), LINEF(d, n, True)], ask="How many equal spaces are there from 0 to 1?")
    return [add(ADD2, 278, 356, "8 + 6 = 14 ones. Write 4. Exchange 10 ones for 1 ten.", "7 + 5 + 1 = 13 tens. Write 3. Exchange 10 tens for 1 hundred.", "2 + 3 + 1 = 6 hundreds. The answer is 634."),
            chart_read(C, ["Football", "Tennis", "Swimming"], [14, 8, 11], 2, 16, "Children", 2, "How many children chose swimming?", "children", "It is between 10 and 12. That is 11 children."),
            pt("Which fraction is the arrow at?", 6, 5, fnl(6, w=440, labels="ends", arrow=5, fs=30), choices(["5/6", "5/7", "1/5"]), "5/6", "Picks 5/7: counts the marks, not the spaces."), facts(S6, 6, 9),
            pt("Which letter shows 3/8?", 8, 3, fnl(8, w=520, labels="ends", letters={2: "A", 3: "B", 5: "C"}, fs=30), fr(pick("A", "B", "C")), "B", "Picks A: counts the mark at 0."), missing(S6, 6, 24),
            chart_read(C, ["Ali", "Huda", "Omar"], [20, 35, 15], 10, 40, "Books", 1, "How many books did Huda read?", "books", "It is halfway between 30 and 40. That is 35 books."),
            add(ADD2, 467, 385, "7 + 5 = 12 ones. Write 2. Exchange 10 ones for 1 ten.", "6 + 8 + 1 = 15 tens. Write 5. Exchange 10 tens for 1 hundred.", "4 + 3 + 1 = 8 hundreds. There are 852 pens.",
                story="A shop has 467 red pens and 385 blue pens. How many pens does it have in all?", what="how many pens there are in all", unit="pens")]


def d4():
    Q, W2, B, G = "Quadrilaterals", "Two-step word problems with the four operations", "Equivalent fractions as bar models", "Perimeter on a grid"
    LSH = rect_cells(0, 0, 2, 3) + rect_cells(2, 2, 2, 1)
    def two(prompt, s1, s2, r1, r2, unit, tools, pic, w1, end, wrong, n1, spent, whole): return P(W2, prompt, f"{s1} = {r1}; {s2} = {r2} {unit}", tools, end, [f"First: {s1} = {r1}.", f"Next: {s2} = {r2}.", f"The answer is {r2} {unit}."], "The first answer helps us find the second answer.",
        ["There are 2 steps.", f"First, {s1} = {r1}.", f"The answer is {r2} {unit}."], wrong, ["Act out the story with counters.", "Do 1 step at a time."], ["Draw a bar for step 1.", "Draw a new bar for step 2."], svg=pic, work=w1, keep=[bar_n(*n1, n1[1], r1), bar_p([(spent, spent), (r2, "?")], whole), bar_p([(spent, spent), (r2, r2)], whole)], ask="What do we find first?")
    return [P(Q, "Circle the name of the shape.", "rhombus", [SHP("rhombus"), {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [5, 0], [8, 4], [3, 4]]], "show": ["sides", "angles"]}, TBL(["Check", "This shape"], [["sides", "4 equal sides@1"], ["corners", "no right angles@2"], ["name", "rhombus@3"]], [0, 1, 2],
                ["Look at the marks: all |4 sides| are equal.", "The corners are not square: |no right angles|.", "4 equal sides and no right angles: it is a [rhombus]."], "A rectangle has 4 right angles. This shape has none.", "4 equal sides: rhombus.")], "the name of the shape", ["Count the sides: 4 equal sides.", "Look at the corners: there are no right angles.", "4 equal sides and no right angles: it is a rhombus."],
              "The sides and the angles tell us the name.", ["It has 4 equal sides.", "It has no right angles.", "It is a rhombus."], "Says rectangle: does not check the angles.", ["Make the shape with 4 equal sticks.", "Check each corner with the corner of a paper."], ["Draw the shape.", "Mark the equal sides."],
              svg=qshape("rhombus", 130), work=fr(pick("rectangle", "rhombus", "trapezoid")), ask="Are all the sides equal?"),
            perim(G, 5, 3, "Each square is 1 cm. Find the perimeter.", pgrid(rect_cells(0, 0, 5, 3)), "cm"),
            equiv(B, 3, 4, 2, fbars([R(4, 3, lab=(3, 4)), R(8, 0, lab="box")], unit=300, h=46, gap=12, fs=32), "Shade the bottom bar to show the same amount. Write the fraction."),
            two("Omar buys 3 packs of 5 pens. He gives 4 pens to a friend. How many pens does he have now?", "3 × 5", "15 − 4", 15, 11, "pens", [EQUAL(3, 5), BAR([4, "?"], 15, answer=11), EG(3, 5, 15)], NC(gbar(3, "5", "15 pens").replace("15 pens", "?")), frs("3 × 5 = {B}", "{B} − 4 = {B}"), "how many pens Omar has now", "Stops at 15: does only the first step.", (3, 5), 4, 15),
            P(G, "Each square is 1 cm. Find the perimeter of the shape.", "14 cm", [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [2, 0], [2, 2], [4, 2], [4, 3], [0, 3]]], "show": ["perimeter"]}, NL(0, 14, None, labels=[0, 3, 7, 8, 10, 12, 14], jumps=[[0, 3, "+3"], [3, 7, "+4"], [7, 8, "+1"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"]]), BAR([3, 4, 1, 2, 2, 2], "?", unit="cm")], "the perimeter of the shape",
              ["Start at a corner. Count the edge of each side: 3, 4, 1, 2, 2 and 2.", "Add each side once: 3 + 4 + 1 + 2 + 2 + 2.", "The perimeter is 14 cm."], "Count the edges, not the squares inside.", ["Start at a corner.", "Count each edge once.", "The perimeter is 14 cm."], "Writes 8: counts the squares inside.",
              ["Put a string along the edge.", "Measure the string."], ["Mark each edge as you count it.", "Write the length on each side."], svg=pgrid(LSH, s=40), work=fr("{B} cm"), ask="Around the shape, or inside the shape?"),
            P(Q, "Circle all the quadrilaterals.", "B and D", [SHP("triangle", "square", "pentagon", "parallelogram"), TBL(["Shape", "Sides", "Quadrilateral?"], [["A", "3@1", "no@1"], ["B", "4@2", "yes@2"], ["C", "5@3", "no@3"], ["D", "4@4", "yes@4"]], [0, 1, 2, 3],
                ["Shape A has |3 sides|. It is not a quadrilateral.", "Shape B has |4 sides|. [B] is a quadrilateral.", "Shape C has |5 sides|. It is not a quadrilateral.", "Shape D has |4 sides|. Circle [B and D]."], "A quadrilateral has 4 straight sides.", "4 sides: quadrilateral."),
                {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 5], [7, 5], [9, 8], [6, 8]]], "show": ["sides", "angles"]}], "all the shapes with 4 sides", ["A quadrilateral has 4 straight sides.", "Count the sides: A has 3, B has 4, C has 5, D has 4.", "B and D have 4 sides. Circle B and D."],
              "Quad means 4. The shape can be tilted or long.", ["Quad means 4.", "Count the sides.", "B and D have 4 sides."], "Circles only the square.", ["Make each shape with sticks.", "Count the sticks."], ["Put a dot on each side as you count.", "Write the number in the shape."],
              svg=qrow(["triangle", "square", "pentagon", "parallelogram"], s=80, marks=False), work=fr(pick("A", "B", "C", "D")), ask="How many sides does a quadrilateral have?"),
            equiv(B, 1, 2, 5, fbars([R(2, 1, lab=(1, 2)), R(10, 0, lab="box")], unit=300, h=46, gap=12, fs=32), "Shade the bottom bar to show the same amount. Write the fraction."),
            two("Sara has 50 riyals. She buys 4 books. Each book costs 9 riyals. How much money does Sara have left?", "4 × 9", "50 − 36", 36, 14, "riyals", [EQUAL(4, 9), BAR([36, "?"], 50, answer=14), COL("-", 50, 36)], NC(gbar(4, "9", "?")), frs("4 × 9 = {B}", "50 − {B} = {B}"), "how much money Sara has left", "Subtracts only 1 book: 50 − 9 = 41.", (4, 9), 36, 50)]


def d5():
    R1, S7, T, DA = "Round to the nearest 10", "7 times-table and division facts", "Hours and minutes - use start and end times", "Distributive and additive area"
    def split(r, a, b, unit): return P(DA, "Find the area. Add the 2 parts.", f"{r} × {a} = {r * a}; {r} × {b} = {r * b}; {r * a} + {r * b} = {r * (a + b)} {unit}", [{"k": "areatiles", "cols": a + b, "rows": r}, TBL(["Part", "Area"], [["first part", f"{r} × {a} = {r * a}@1"], ["next part", f"{r} × {b} = {r * b}@2"], ["all", f"{r * a} + {r * b} = {r * (a + b)}@3"]], [0, 1, 2],
                       [f"First part: {r} rows of {a}. {r} × {a} = |{r * a}|.", f"Next part: {r} rows of {b}. {r} × {b} = |{r * b}|.", f"Add the 2 parts: {r * a} + {r * b} = [{r * (a + b)}]."], "The 2 parts make the whole rectangle.", f"{r * a} and {r * b} make {r * (a + b)}."),
                       BAR([r * a, r * b], "?", answer=r * (a + b))], "the area of the whole rectangle",
        [f"First part: {r} × {a} = {r * a}.", f"Next part: {r} × {b} = {r * b}.", f"Add the parts: {r * a} + {r * b} = {r * (a + b)} {unit}."], "We can cut a rectangle into 2 parts. The area stays the same.", ["Find each part.", "Add the 2 parts.", f"The area is {r * (a + b)} {unit}."], "Finds only 1 part.",
        [f"Make {r} rows of {a} blue tiles and {b} red tiles.", "Count the blue. Count the red. Add."], [f"Draw {r} rows of {a + b} squares.", f"Draw a line after {a} squares."], svg=area(r, a + b, s=38, split=a), work=frs(f"{r} × {a} = " + "{B}", f"{r} × {b} = " + "{B}", "{B} + {B} = {B}"), ask="Which 2 parts do you see?")
    return [rnd(R1, 274, 10), facts(S7, 7, 8), split(4, 5, 3, "square units"), lasts(T, 9, 10, 45, "A lesson starts at 9:10. It ends at 9:45. How many minutes long is it?", se_clocks(9, 10, 9, 45)),
            lasts(T, 1, 15, 55, "A bus leaves at 1:15. It arrives at 1:55. How many minutes does it take?", se_clocks(1, 15, 1, 55)), split(6, 5, 2, "square units"), rnd(R1, 485, 10),
            groups(S7, 4, 7, "There are 7 days in a week. How many days are in 4 weeks?", "weeks", gbar(4, "7", "?"), "days")]


def d6():
    LP, W1, S8, Nm = "Build a line plot from inch measurements", "Solve addition and subtraction word problems within 1,000 using bar models", "The 8 times-table", "Understand the numerators of non-unit fractions"
    d_a = [Fr(4)] * 2 + [Fr(9, 2)] * 3 + [Fr(5)] + [Fr(11, 2)] * 4; d_b = [Fr(2)] + [Fr(5, 2)] * 2 + [Fr(3)] * 4 + [Fr(7, 2)] * 3 + [Fr(4)] * 2
    def lp(data, lo, hi, prompt, a, unit, goal, s1, s2, wrong, cap, extra, cols, eq): return P(LP, prompt, f"{a} {unit}", [LPT(lo, hi, 2, data), *extra], goal,
        ["Each X is 1 of the " + unit + ". " + s1, s2], "Read the length under the line. Count the X marks above it.", ["Find the length on the line.", "Count the X marks.", f"There are {a} {unit}."], wrong, ["Lay out the real lengths on a floor line.", "Put 1 cube for each X."], ["Put a finger on the length.", "Go up and count the X marks."],
        svg=lplot(lo, hi, 2, data, W=520, caption=cap), work=fr("{B} " + unit), ask="What does each X show?",
        keep=[dict(OWN, marks=[["ring", x - (48 if x % 220 == 150 else 30), 184, 96 if x % 220 == 150 else 60, 72] for x, n in cols]), with_eq(dict(OWN, marks=[["ring", x - 26, 164 - 38 * n, 52, 38 * n] for x, n in cols]), eq, h=270)])
    return [lp(d_a, 4, 6, "How many crayons are 4 1/2 inches long?", 3, "crayons", "how many crayons are 4 1/2 inches long", "Find 4 1/2 on the line.", "Count the X marks above 4 1/2: 3.", "Reads the length, not the X marks.", "Crayon lengths (inches)",
               [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4, "marks": 2, "job": {"t": "plot", "data": [float(x) for x in d_a], "den": 2, "ask": "count", "who": "crayon", "at": 4.5}},
                TBL(["Length", "X marks"], [["4 in", "2"], ["4 1/2 in", "3@2"], ["5 in", "1"], ["5 1/2 in", "4"]], [1, 1], ["Find |4 1/2| on the line.", "Count the X marks above it: 1, 2, 3. There are [3 crayons]."], "1 X is 1 crayon.", "3 crayons are 4 1/2 inches.")], [(150, 3)], "[3] crayons"),
            P(W1, "Ali has 325 stickers. Huda has 180 stickers. How many more stickers does Ali have?", "145 stickers", [CMPB("Ali", 325, "Huda", 180), COL("-", 325, 180), NL(0, 325, None, labels=[0, 180, 325], jumps=[[180, 325, "+145"]])], "how many more stickers Ali has",
              ["Compare the 2 bars. Ali has the longer bar.", "Find the difference, so subtract: 325 − 180.", "325 − 180 = 145. Ali has 145 more stickers."], "How many more is the difference between the 2 bars.", ["Compare the 2 bars.", "Find the difference.", "Ali has 145 more stickers."], "Adds: 325 + 180 = 505.",
              ["Use a long strip for Ali and a short strip for Huda.", "Point to the extra part."], ["Draw 2 bars from the same start.", "Put a ? on the extra part."], svg=cmpbars(325, 180, "325", "180", "Ali", "Huda", diff="?", w=360, h=56, nw=90), work=fr("{B} stickers"), ask="Do we put together or compare?"),
            groups(S8, 6, 8, "A spider has 8 legs. How many legs do 6 spiders have?", "spiders", gbar(6, "8", "?"), "legs"),
            P(Nm, "What fraction of the bar is shaded?", "5/8", [FB(8, 5), {"k": "fractioncircles", "den": 8, "shaded": 5}, FL([8], marks=["5/8"])], "the shaded fraction", ["Count all the equal parts: 8. That is the bottom number.", "Count the shaded parts: 5. That is the top number.", "The fraction is 5/8."], "The top number counts the shaded parts.",
              ["8 equal parts in all.", "5 parts are shaded.", "The fraction is 5/8."], "Writes 5/3: compares shaded with not shaded.", ["Fold a strip into 8 equal parts.", "Shade 5 parts."], ["Draw a bar with 8 equal parts.", "Shade 5 parts."], svg=fbars([R(8, 5, lab=None)], unit=380, h=80, label=False), work=choices(["5/8", "3/8", "5/3"]),
              keep=[with_eq(OWN, "8 equal parts"), with_eq(OWN, "5 shaded parts"), with_eq(OWN, "5 parts of 8 = [5/8]")], ask="How many equal parts are there in all?"),
            missing(S8, 8, 56),
            P(Nm, "A pizza is cut into 6 equal slices. Ali eats 4 slices. What fraction of the pizza does Ali eat?", "4/6", [{"k": "fractioncircles", "den": 6, "shaded": 4}, FB(6, 4), FL([6], marks=["4/6"])], "the fraction Ali eats", ["The pizza has 6 equal slices. That is the bottom number.", "Ali eats 4 slices. That is the top number.", "Ali eats 4/6 of the pizza."], "The bottom number counts all the equal parts.",
              ["6 equal slices in all.", "Ali eats 4 slices.", "Ali eats 4/6."], "Writes 2/6: counts the slices that are left.", ["Cut a paper circle into 6 equal slices.", "Take 4 slices."], ["Draw a circle with 6 equal parts.", "Shade 4 parts."], work=choices(["4/6", "2/6", "4/10"]), keep=[PIZZA(0, 6), PIZZA(4, 6), with_eq(PIZZA(4, 6), "4 slices of 6 = [4/6]")], ask="How many equal parts are there in all?"),
            lp(d_b, 2, 4, "How many ribbons are longer than 3 inches?", 5, "ribbons", "how many ribbons are longer than 3 inches", "Longer than 3 is after 3: 3 1/2 and 4.", "Count the X marks: 3 + 2 = 5.", "Counts the X marks above 3 too.", "Ribbon lengths (inches)",
               [TBL(["Length", "X marks"], [["3 1/2 in", "3@1"], ["4 in", "2@2"], ["in all", "5@3"]], [0, 1, 2], ["Longer than 3 starts after 3. Above 3 1/2 there are |3| X marks.", "Above 4 there are |2| X marks.", "3 + 2 = 5. There are [5 ribbons]."], "1 X is 1 ribbon.", "3 and 2 make 5."), BAR([3, 2], "?", answer=5)], [(370, 3), (480, 2)], "3 + 2 = [5]"),
            P(W1, "A school has 236 boys and 258 girls. How many children are in the school?", "494 children", [BAR([236, 258], "?", answer=494), COL("+", 236, 258), {"k": "base10", "a": 236, "b": 258, "op": "+"}], "how many children there are in all",
              ["The boys and the girls are the 2 parts.", "Put the parts together, so add: 236 + 258.", "236 + 258 = 494. There are 494 children."], "When we know the 2 parts, we add to find the whole.", ["Boys and girls are 2 parts.", "Put together, so add.", "There are 494 children."], "Subtracts: 258 − 236 = 22.",
              ["Use 1 strip for the boys and 1 strip for the girls.", "Join the strips."], ["Draw 1 bar with 2 parts.", "Put a ? on the whole bar."], svg=bar([(236, "236"), (258, "258")], whole="?", w=420, h=62), work=fr("{B} children"), ask="Do we put together or compare?")]


def d7():
    M, K, S9, U = "Calculate with money (riyals and dirhams)", "Measure mass in kilograms and grams", "9 times-table and division facts", "Compare and order unit fractions"
    def money(prompt, a, b, op, r, goal, whole, parts, wrong, end): return P(M, prompt, f"{r} riyals", [BAR(parts, whole, answer=r), COL(op, a, b), MON([10] * (a // 10) + [5] * (a % 10 // 5) + [1] * (a % 5))], goal,
        [f"We know {a} riyals and {b} riyals.", ("Put the 2 prices together, so add" if op == "+" else "Some money goes away, so subtract") + f": {a} {op.replace('-', '−')} {b}.", f"{a} {op.replace('-', '−')} {b} = {r}. {end}"], "The 2 prices are parts. The total is the whole." if op == "+" else "The money at first is the whole. What she spends is a part.",
        [f"{a} riyals and {b} riyals.", "Put together, so add." if op == "+" else "Take away, so subtract.", end], wrong, ["Use play money.", "Put the money together." if op == "+" else "Take away the money she spends."], ["Draw a bar with 2 parts.", "Put a ? on the part you do not know." if op == "-" else "Put a ? on the whole bar."],
        svg=bar([(b if op == "-" else a, str(b if op == "-" else a)), (r if op == "-" else b, "?" if op == "-" else str(b))], whole=str(a) if op == "-" else "?", w=420, h=62), work=fr("{B} riyals"), ask="Do we put together or take away?")
    return [money("A toy costs 28 riyals. A book costs 15 riyals. How much do they cost together?", 28, 15, "+", 43, "the cost of the toy and the book", "?", [28, 15], "Subtracts: 28 − 15 = 13.", "They cost 43 riyals."),
            scale_(K, "What is the mass of the bag?", dial2(600, r=120), "600 g", 600, "g", [{"k": "scale", "mode": "dial", "value": 600, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, NL(0, 1000, 100, marks=[600]), STICK(100, 6)], "the mass of the bag", "The dial goes up to 1,000 g. Each long mark is 100 g.", "Count in 100s to the needle: 600.", "mass", fr("{B} g")),
            facts(S9, 9, 7), cmpf(U, (1, 4), (1, 10), "Which fraction is greater? Circle it.", bars([(1, 4), (1, 10)], unit=300, h=46), choices(["1/4", "1/10"]), "Both have 1 part. A fourth is a bigger part than a tenth.", "Picks 1/10 because 10 is more than 4."),
            P(U, "Order from smallest to greatest.", "1/12, 1/6, 1/3", [FL([3, 6, 12]), FB(12, 1), FB(3, 1)], "the order of the 3 fractions", ["Each fraction has 1 part.", "More parts make smaller parts. Twelfths are the smallest parts.", "The order is 1/12, 1/6, 1/3."], "The more equal parts, the smaller each part is.", ["1 part of each bar.", "More parts, smaller parts.", "1/12, then 1/6, then 1/3."],
              "Writes 1/3, 1/6, 1/12: orders the bottom numbers.", ["Fold 3 strips: 3, 6 and 12 equal parts.", "Shade 1 part of each. Put them in order."], ["Draw 3 bars of the same length.", "Shade 1 part of each bar."], svg=ordr([(1, 3), (1, 12), (1, 6)]), keep=[OWN, {"k": "frac", "items": [[1, 3, "1/3"], [1, 6, "1/6"], [1, 12, "1/12"]]}, DONE], ask="Which bar has the smallest parts?"),
            missing(S9, 9, 45),
            money("Noor has 50 riyals. She spends 32 riyals. How much money does Noor have left?", 50, 32, "-", 18, "how much money Noor has left", 50, [32, "?"], "Adds: 50 + 32 = 82.", "Noor has 18 riyals left."),
            scale_(K, "What is the mass of the watermelon?", kgdial(2.4), "2 kg 400 g", 2.4, "kg", [{"k": "scale", "mode": "dial", "value": 2.4, "max": 4, "step": 1, "minor": 10, "unit": "kg"}, TBL(["Read", "Mass"], [["big number", "2 kg@1"], ["1 small mark", "100 g@2"], ["4 small marks", "400 g@3"], ["in all", "2 kg 400 g@4"]], [0, 1, 2, 3],
                ["The needle is past |2 kg|.", "There are 10 spaces in 1 kg. 1,000 ÷ 10 = 100. Each small mark is |100 g|.", "Count 4 small marks: 4 × 100 = |400 g|.", "The mass is [2 kg 400 g]."], "1 kg is 1,000 g.", "2 kg and 400 g."), NL(2000, 3000, 100, jumps=[[2000, 2400, "+400"]])], "the mass of the watermelon", "The needle is past 2 kg. Each small mark is 100 g.", "Count the small marks after 2 kg: 4 marks is 400 g.", "mass", fr("{B} kg {B} g"))]


def d8():
    PG, W, CS, EF = "Polygons", "One-step multiplication and division word problems", "Count squares", "Equivalent fraction families"
    def cover(cells, cols, rows, n, corners, rowsn, how, wrong): return P(CS, "Count the squares. Find the area.", f"{n} square units", [{"k": "counters", "n": n}, {"k": "geoboard", "size": max(cols, rows) + 1, "shapes": [corners], "show": ["area"]}, BAR(rowsn, "?", answer=n)], "the area of the shape", ["The area is the number of squares inside.", how, f"There are {n} squares. The area is {n} square units."],
        "Each square is 1 square unit. Count each one 1 time.", ["Count the squares inside.", "Count each square 1 time.", f"The area is {n} square units."], wrong, ["Cover the shape with square tiles.", "Count the tiles."], ["Put a dot in each square as you count.", "Count the dots."], svg=squares(cols + 2, rows + 2, [(x + 1, y + 1) for x, y in cells], s=40), work=fr("{B} square units"), ask="Around the shape, or inside the shape?")
    A = rect_cells(0, 0, 3, 1) + rect_cells(0, 1, 5, 1) + rect_cells(1, 2, 3, 1); B = rect_cells(0, 0, 2, 4) + rect_cells(2, 2, 3, 2)
    def fam(n, d, ks, prompt): 
        ds = [d * k for k in ks]
        return P(EF, prompt, f"{n}/{d} = {n * ks[1]}/{ds[1]} = {n * ks[2]}/{ds[2]}", [FL(ds, marks=[F(n, d)]), FB(ds[2], n * ks[2]), FB(d, n)], f"2 more fractions that are the same as {F(n, d)}", [f"Read straight down the wall. The same amount is {n * ks[1]} parts of {ds[1]}: {F(n * ks[1], ds[1])}.", f"Read down again: {n * ks[2]} parts of {ds[2]} is {F(n * ks[2], ds[2])}.", f"So {F(n, d)} = {F(n * ks[1], ds[1])} = {F(n * ks[2], ds[2])}."],
            "All the fractions in a family show the same amount.", ["Read straight down.", "The same amount is shaded.", f"It is also {F(n * ks[1], ds[1])} and {F(n * ks[2], ds[2])}."], f"Writes {n} on top each time.", ["Lay fraction strips in rows.", f"Line them up with {F(n, d)}."], ["Draw bars of the same length.", "Draw a line straight down."],
            svg=vstack(NC(wall([(x, n * k) for x, k in zip(ds, ks)], w=400, h=44, whole=False)), eqm([(n, d), "=", (None, ds[1]), "=", (None, ds[2])], fs=34), gap=16, write=True), ask="Is the same amount shaded in each row?")
    return [P(PG, "Count the sides. Circle the name.", "6 sides; hexagon", [SHP("hexagon"), {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "patternblocks", "job": "count", "items": [{"n": "hexagon"}], "by": "sides"}], "the number of sides and the name", ["Count the sides one by one: 6.", "A shape with 6 sides is a hexagon.", "It has 6 sides. It is a hexagon."], "The number of sides gives a polygon its name.", ["Count the sides.", "The number gives the name.", "It is a hexagon."], "Counts 1 side twice. Put a dot on the first side.",
              ["Make the shape with 6 sticks.", "Count the sticks."], ["Put a dot on each side as you count.", "Write the number inside."], svg=pshape("hexagon", 90), work=fr("{B} sides") + fr(pick("pentagon", "hexagon", "octagon")), ask="Where do you start to count?"),
            P(W, "There are 28 chairs. Each row has 7 chairs. How many rows are there?", "28 ÷ 7 = 4 rows", [GROUP(28, 7), ARR(4, 7, showTotal=True), MULT(7, 4)], "how many rows there are", ["All the chairs: 28. In each row: 7.", "Make equal groups of 7, so divide: 28 ÷ 7.", "4 × 7 = 28, so 28 ÷ 7 = 4. There are 4 rows."], "We know the total and the size of 1 group. We divide.", ["28 chairs in all.", "7 in each row, so divide.", "There are 4 rows."],
              "Multiplies: 28 × 7.", ["Take 28 counters. Make rows of 7.", "Count the rows: 4."], ["Draw rows of 7 dots until you have 28.", "Count the rows."], svg=grouping_bar("7", "28").replace("n groups", "? rows"), work=fr("{B} ÷ {B} = {B}"), keep=[OWN, OWN, bar_n(4, 7, 7, 28)], ask="Do we know the total?"),
            cover(A, 5, 3, 11, [[0, 0], [3, 0], [3, 1], [5, 1], [5, 2], [4, 2], [4, 3], [1, 3], [1, 2], [0, 2]], [3, 5, 3], "Count row by row: 3 + 5 + 3 = 11.", "Counts the edges, not the squares."), fam(1, 3, (1, 2, 3), "Use the fraction wall. Read straight down."),
            cover(B, 5, 4, 14, [[0, 0], [2, 0], [2, 2], [5, 2], [5, 4], [0, 4]], [2, 2, 5, 5], "Count row by row: 2 + 2 + 5 + 5 = 14.", "Counts the edges, not the squares."), fam(1, 4, (1, 2, 3), "Use the fraction wall. Read straight down."),
            P(PG, "Circle all the polygons.", "A, C and D", [SHP("triangle", "circle", "hexagon", "pentagon"), TBL(["Shape", "Straight sides", "Polygon?"], [["A", "3@1", "yes@1"], ["B", "0@2", "no@2"], ["C", "6@3", "yes@3"], ["D", "5@4", "yes@4"]], [0, 1, 2, 3],
                ["Shape A has |3| straight sides. [A] is a polygon.", "Shape B is a circle. It has |0| straight sides. It is not a polygon.", "Shape C has |6| straight sides. [C] is a polygon.", "Shape D has |5| straight sides. Circle [A, C and D]."], "A polygon is closed and has only straight sides.", "Straight sides: polygon."),
                {"k": "sorter", "items": ["A", "B", "C", "D"], "groups": ["polygon", "not a polygon"], "answers": [0, 1, 0, 0], "work": {"do": "boxes", "items": [["A", 0, "A has 3 straight sides"], ["B", 1, "B is a circle, so it has a curved side"], ["C", 0, "C has 6 straight sides"], ["D", 0, "D has 5 straight sides"]],
                 "boxes": ["polygon", "not a polygon"], "ask": "Look at each side. Is it straight?", "fin": "Circle [A, C and D].", "why": "A polygon is closed and has only straight sides.", "echo": "A, C and D are polygons.", "eq": ["Circle:", "A, C and D"]}}], "all the polygons", ["A polygon has only straight sides, and it is closed.", "Look at B: it is a circle. It has no straight sides.", "A, C and D have straight sides. Circle A, C and D."], "Curved sides are not in a polygon.", ["Straight sides only.", "The shape is closed.", "A, C and D are polygons."], "Circles B: does not check for curved sides.",
              ["Run a finger along each side.", "Straight or curved?"], ["Trace each side with a ruler.", "Cross out shapes with a curve."], svg=qrow(["triangle", "circle", "hexagon", "pentagon"], s=80, marks=False), work=fr(pick("A", "B", "C", "D")), ask="Are all the sides straight?"),
            groups(W, 8, 6, "One box holds 6 eggs. How many eggs are in 8 boxes?", "boxes", gbar(8, "6", "?"), "eggs")]


def d9():
    CP, L, C = "Measure capacity and volume in liters and milliliters", "Link multiplication and division", "Comparison, sum and difference"
    JG = lambda v, m, st: {"k": "jug", "value": v, "max": m, "step": st, "minor": 1, "unit": "mL"}
    c1 = (["Red", "Blue", "Green"], [18, 10, 14], 2, 20, "Votes"); c2 = (["Sara", "Noor", "Ali"], [30, 40, 15], 10, 40, "Books")
    def ch(c, prompt, a, unit, goal, s1, s2, s3, why, tool, wrong, ask): return P(C, prompt, f"{a} {unit}", [CHART(c[0], c[1], c[2], c[3], c[4]), tool, {"k": "datatable", "cols": [c[4]], "rows": c[0], "data": [[x] for x in c[1]], "corner": ""}], goal, [s1, s2, s3], why, ["Read the 2 bars.", s2.split(":")[0] + ".", f"The answer is {a} {unit}."], wrong,
        ["Build the 2 bars with cubes.", "Put them side by side."], ["Write the number on top of each bar.", "Then find the answer."], svg=bar_graph(c[0], c[1], c[3], step=c[2], every=c[2] * (2 if c[2] == 2 else 1), cw=90, gap=56, ylab=c[4], fs=28), work=fr("{B} " + unit), ask=ask)
    return [scale_(CP, "How much water is in the pitcher?", jug(700, labels=[5, 10]), "700 mL", 700, "mL", [JG(700, 1000, 100), NL(0, 1000, 100, marks=[700]), STICK(100, 7)], "how much water there is", "The pitcher holds 1,000 mL. Each mark is 100 mL.", "Start at 500. Count 2 marks: 600, 700.", "water", fr("{B} mL")),
            add(ADD1, 347, 228, "7 + 8 = 15 ones. Write 5. Exchange 10 ones for 1 ten.", "4 + 2 + 1 = 7 tens.", "3 + 2 = 5 hundreds. The answer is 575."),
            P(L, "Use the array. Complete the 2 facts.", "4 × 6 = 24; 24 ÷ 4 = 6", [ARR(4, 6, showTotal=True), {"k": "factfamily", "whole": 24, "parts": [4, 6]}, MULT(6, 4)], "a multiplication fact and a division fact", ["There are 4 rows of 6 counters.", "4 rows of 6 make 24: 4 × 6 = 24.", "24 in 4 equal rows is 6 in each row: 24 ÷ 4 = 6."], "Division undoes multiplication.", ["4 rows of 6 make 24.", "24 in 4 rows.", "24 ÷ 4 = 6."],
              "Writes 10: adds 4 and 6.", ["Make 4 rows of 6 counters.", "Count all. Then count 1 row."], ["Draw 4 rows of 6 dots.", "Ring each row."], svg=arr(4, 6, r=20, gap=14), work=frs("4 × 6 = {B}", "24 ÷ 4 = {B}"), keep=[OWN, with_eq(OWN, "4 × 6 = [24]"), with_eq(OWN, "24 ÷ 4 = [6]")], ask="How many are in each row?"),
            ch(c1, "How many more children chose red than blue?", 8, "children", "how many more chose red than blue", "Read the bars: red is 18 and blue is 10.", "How many more, so subtract: 18 − 10.", "18 − 10 = 8. 8 more children chose red.", "How many more is the difference.", CMPB("Red", 18, "Blue", 10), "Writes 18: reads only the red bar.", "Do we put together or compare?"),
            P(L, "Complete the 2 facts.", "5 × 9 = 45; 45 ÷ 5 = 9", [ARR(5, 9, showTotal=True), MULT(5, 9), SHARE(45, 5)], "the number that makes both facts true", ["5 times a number makes 45.", "Count in 5s to 45: that is 9 jumps. 5 × 9 = 45.", "So 45 ÷ 5 = 9."], "The same number goes in both boxes.", ["5 times what makes 45?", "5 × 9 = 45.", "45 ÷ 5 = 9."], "Writes 40: subtracts 45 − 5.",
              ["Take 45 counters. Make 5 equal rows.", "Count 1 row: 9."], ["Count in 5s to 45.", "Count the jumps."], work=frs("5 × {B} = 45", "45 ÷ 5 = {B}"), ask="Do we know the total?"),
            ch(c2, "How many books did Sara and Ali read altogether?", 45, "books", "how many books Sara and Ali read", "Read the bars: Sara is 30 and Ali is 15.", "Put them together, so add: 30 + 15.", "30 + 15 = 45. There are 45 books.", "Altogether means both bars.", BAR([30, 15], "?", answer=45), "Adds all 3 bars.", "Do we put together or compare?"),
            add(ADD1, 164, 253, "4 + 3 = 7 ones.", "6 + 5 = 11 tens. Write 1. Exchange 10 tens for 1 hundred.", "1 + 2 + 1 = 4 hundreds. There are 417 children.", story="164 children come by bus. 253 children come by car. How many children come in all?", what="how many children come in all", unit="children"),
            scale_(CP, "How much water is in this pitcher?", jug(350, maxv=500, n=10, labels=[2, 4, 6, 8, 10]), "350 mL", 350, "mL", [JG(350, 500, 50), NL(0, 500, 50, marks=[350]), STICK(50, 7)], "how much water there is", "From 300 to 400 there are 2 spaces. Each mark is 50 mL.", "Start at 300. Count 1 mark: 350.", "water", fr("{B} mL"))]


# the Tier 2-3 line of each old lesson: an easier way in, for its problem in 1 to 4 and its problem in 5 to 8
TIER = {
    "Multiplication - equal groups": ("Fewer: make only 2 bags first. Then add 1 bag at a time.", "Fewer: do 2 boxes first, 8 + 8. Then double it for 4 boxes."),
    "Perimeter of a rectangle": ("Prerequisite first: point to all 4 sides. They are all 7.", "Give the first step: write 9, 4, 9 and 4 on the sides. Then add."),
    SUB: ("Fewer: exchange together. Students only subtract each column.", "Give the first step: write 613 − 245 in the H, T, O chart."),
    "Compare and order non-unit fractions": ("Smaller: compare 1/4 and 1/8 first. Which part is bigger?", "Pair it: 1 student shades 5/6, 1 student shades 2/6. Put them side by side."),
    "Area as multiplication": ("Fewer: count 1 row first, 6. Then count on in 6s.", "Partly done: draw the 3 rows. Students write 9 in each row."),
    "Round to the nearest 100": ("Choice of 2: 300 or 400? Point to the closer end.", "Prerequisite first: 250 is halfway. Halfway goes up."),
    "Tell the time to the minute": ("Fewer: count in 5s to 20 first. Then 21, 22, 23.", "Give the first step: the next hour is 9. Students count the minutes to 12."),
    "Make equal groups – sharing": ("Smaller: share 8 dates with 4 friends first.", "Pattern first: count in 5s to 35. Then count the jumps."),
    ADD2: ("Fewer: add the ones first, 8 + 6 = 14. Then stop and check.", "Give the first step: write 467 + 385 in the H, T, O chart."),
    "Interpret charts": ("Prerequisite first: read the bar for tennis, 8. It is on a line.", "Choice of 2: 30 or 35? The bar stops between 30 and 40."),
    "Fractions on a number line": ("Fewer: count the spaces only, 1 to 6. Then count to the arrow.", "Give the first step: 8 equal spaces. Students count 3 spaces from 0."),
    "6 times-table and division facts": ("Partly done: write 54 first in both facts. Students write the rest.", "Pattern first: count in 6s to 24. Then count the jumps."),
    "Quadrilaterals": ("Choice of 2: rectangle or rhombus? Look at the corners.", "Fewer: look at 1 shape at a time. Count its sides."),
    "Two-step word problems with the four operations": ("Give the first step: 3 × 5 = 15. Students do only step 2.", "Smaller: 1 book costs 9 riyals. How much are 2 books? Then 4 books."),
    "Equivalent fractions as bar models": ("Smaller: 1/4 first. How many eighths are the same?", "Give the first step: draw the line down from the end of the shaded part."),
    "Perimeter on a grid": ("Prerequisite first: put a finger on each edge and count 5, 3, 5, 3.", "Fewer: write the length on 2 sides for them. Students do the other 4."),
    "Round to the nearest 10": ("Choice of 2: 270 or 280? Point to the closer end.", "Prerequisite first: 485 is halfway. Halfway goes up."),
    "7 times-table and division facts": ("Partly done: write 56 first in both facts. Students write the rest.", "Fewer: do 2 weeks first, 7 + 7 = 14. Then double it."),
    "Distributive and additive area": ("Fewer: cover the orange part. Do 4 × 5 first.", "Fewer: cover the orange part. Do 6 × 5 first."),
    "Hours and minutes - use start and end times": ("Give the first step: point to 10 minutes. Count in 5s to 45.", "Pattern first: count in 5s from 15 to 55. Then count the jumps."),
    "Build a line plot from inch measurements": ("Point: put a finger on 4 1/2. Count only the X marks above it.", "Fewer: cover the part from 2 to 3. Count the X marks you see."),
    "Solve addition and subtraction word problems within 1,000 using bar models": ("Smaller: 5 stickers and 3 stickers first. How many more?", "Smaller: 6 boys and 8 girls first. How many children?"),
    "The 8 times-table": ("Fewer: do 2 spiders first, 8 + 8 = 16. Then 3 spiders.", "Pattern first: count in 8s to 56. Then count the jumps."),
    "Understand the numerators of non-unit fractions": ("Prerequisite first: count all the parts, 8. Then count the shaded parts.", "Point: touch each slice Ali eats. Count 4."),
    "Calculate with money (riyals and dirhams)": ("Smaller: 8 riyals + 5 riyals first. Then 20 + 10.", "Smaller: 50 − 30 first. Then take away 2 more."),
    "Measure mass in kilograms and grams": ("Prerequisite first: count in 100s from 0 to 600.", "Choice of 2: is it more than 2 kg or less than 2 kg?"),
    "9 times-table and division facts": ("Partly done: write 63 first in both facts. Students write the rest.", "Pattern first: count in 9s to 45. Then count the jumps."),
    "Compare and order unit fractions": ("Smaller: compare 1/2 and 1/4 first. Which part is bigger?", "Fewer: order 1/3 and 1/12 first. Then put in 1/6."),
    "Polygons": ("Fewer: put a dot on 1 side to start. Count around to the dot.", "Choice of 2: straight or curved? Ask for each shape."),
    "One-step multiplication and division word problems": ("Fewer: make 1 row of 7 chairs, then 1 more row. Stop at 28.", "Fewer: do 2 boxes first, 6 + 6. Then 4 boxes, then 8 boxes."),
    "Count squares": ("Fewer: count the top row first, 3. Then go on, row by row.", "Fewer: count the top 2 rows first, 4. Then go on, row by row."),
    "Equivalent fraction families": ("Fewer: do only 1/3 and sixths first. Then ninths.", "Fewer: do only 1/4 and eighths first. Then twelfths."),
    "Measure capacity and volume in liters and milliliters": ("Prerequisite first: count in 100s from 0 to 1,000 up the pitcher.", "Choice of 2: 340 or 350? The water is halfway from 300 to 400."),
    ADD1: ("Fewer: add the ones first, 7 + 8 = 15. Then stop and check.", "Give the first step: write 164 + 253 in the H, T, O chart."),
    "Link multiplication and division": ("Fewer: count 1 row first, 6. Then count on in 6s.", "Pattern first: count in 5s to 45. Then count the jumps."),
    "Comparison, sum and difference": ("Give the first step: red is 18, blue is 10. Students subtract.", "Give the first step: Sara is 30, Ali is 15. Students add."),
}
CC = {1: "3.OA.A.1, 3.MD.D.8, 3.NBT.A.2, 3.NF.A.3.D", 2: "3.MD.C.7, 3.NBT.A.1, 3.MD.A.1, 3.OA.A.2", 3: "3.NBT.A.2, 3.MD.B.3, 3.NF.A.2, 3.OA.C.7", 4: "3.G.A.1, 3.OA.D.8, 3.NF.A.3.B, 3.MD.D.8", 5: "3.NBT.A.1, 3.OA.C.7, 3.MD.C.7, 3.MD.A.1",
      6: "3.MD.B.4, 3.NBT.A.2, 3.OA.C.7, 3.NF.A.1", 7: "3.OA.D.8, 3.MD.A.2, 3.OA.C.7, 3.NF.A.3.D", 8: "3.G.A.1, 3.OA.A.3, 3.MD.C.6, 3.NF.A.3.B", 9: "3.MD.A.2, 3.NBT.A.2, 3.OA.B.6, 3.MD.B.3"}


def make(n):
    ps = [d1, d2, d3, d4, d5, d6, d7, d8, d9][n - 1]()
    for i, p in enumerate(ps): p["_r"]["tier"] = TIER[p["_r"]["src"]][i // 4]
    return day(n, "Grade 3", ps, CC[n])
