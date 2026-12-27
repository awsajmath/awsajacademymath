"""The 176 problems of the 22 Kindergarten mixed review days (weeks 31 to 36, Tim 27 Dec 2026). Each day takes 4 lessons of
the year and has 2 new problems from each. LESSONS: the title of an old lesson -> its 2 problems (or 4, when it comes 2 times).
DAYS puts them in days. This file has the problems with adding and taking away; the others are in _k_mixed_count.py and
_k_mixed_shape.py, the pictures and tools in _k_mixed_pics.py. Every answer is worked out again by
handoff/team/tests/mixed_review_solve_k.py."""
from defs._k_mixed_count import *  # noqa: F401,F403
from defs._k_mixed_count import P
from defs._k_mixed_shape import *  # noqa: F401,F403
from defs._mixed_review import day, OWN, DONE
from defs._k_w09 import fr, frs


# ============================================================ adding
def addp(src, a, b, prompt, p, unit, ask="Do we put together or take away?"):
    """a + b = c with a picture; p knows the places of all the things"""
    c = a + b
    return P(src, prompt, f"{a} + {b} = {c}", [DOT(a, b), WHOLE(a, b), NLK(0, 10, [a], HOP(a, c))], f"how many {unit} in all", [f"There are {a} and {b}. Put them together: add.", f"{a} + {b} = {c}. There are {c} {unit} in all."],
             "When we put groups together, we add.", [f"{a} and {b} are the parts.", "Put them together: add.", f"{a} plus {b} is {c}."], f"Counts 1 group only: {max(a, b)}.", [f"Take {a} cubes. Take {b} more cubes.", "Put them together. Count."], [f"Draw {a} dots and {b} dots.", "Count all the dots."], f"Act it out: use {a} and {b} counters. Push them together.", svg=p, work=fr("{B} + {B} = {B}"),
             keep=[mk(ring_on(p.at[:a], pad=3), ring_on(p.at[a:], "b", pad=3)), EQ(num_on(p.at, size=26), f"{a} + {b} = [{c}]")], ask=ask)


def whole_(src, a, b):
    w = a + b; p = pwm(None, a, b)
    return P(src, "Find the whole.", f"{w}", [WHOLE(a, b), DOT(a, b), BARW(a, b)], "the whole", [f"The parts are {a} and {b}.", f"{a} and {b} make {w}. The whole is {w}."], "The 2 parts make the whole.", [f"{a} is a part.", f"{b} is a part.", f"The whole is {w}."], f"Takes away: writes {abs(a - b)}.", [f"Put {a} counters in 1 part and {b} in the other.", "Push them to the whole. Count."], [f"Draw {a} dots and {b} dots. Count them all."], "Give the first step: put counters on the 2 parts.", svg=p, keep=[mk(ring_on(p.at[1:2], pad=3), ring_on(p.at[2:], pad=3)), DONE], ask="Do we need a part or the whole?")


def part_(src, w, a, prompt="Find the missing part.", first=True):
    """a part-whole model with 1 empty part"""
    b = w - a; p = pwm(w, a, None) if first else pwm(w, None, a)
    return P(src, prompt, f"{b}", [PART(w, a), BARP(w, a), NLK(0, 10, [a], HOP(a, w))], "the missing part", [f"The whole is {w}. 1 part is {a}.", f"{a} and {b} make {w}. The missing part is {b}."], "The 2 parts make the whole.", [f"The whole is {w}.", f"1 part is {a}.", f"The missing part is {b}."], f"Adds {w} and {a}. A part is smaller than the whole.", [f"Take {w} counters.", f"Move {a} to 1 part. Count the rest."], [f"Draw {w} dots. Ring {a} dots.", "Count the others."], f"Give the first step: say {a}. Count on to {w}.", svg=p, keep=[mk(ring_on(p.at[:1], pad=3)), DONE], ask="Do we need a part or the whole?")


def turnfact(src, a, b, k1, k2):
    c = a + b; p = two((k1, a, None), (k2, b, None), sign="+", per=3)
    return P(src, f"{a} + {b} = {c}. Turn the parts around.", f"{b} + {a} = {c}", [WHOLE(b, a), DOT(b, a), BARW(b, a)], "the other addition fact", [f"The parts are {a} and {b}. The whole is {c}.", f"Turn the parts around: {b} + {a} = {c}."], "The whole stays the same when we turn the parts around.", [f"{a} and {b} are the parts.", "Turn them around.", f"{b} plus {a} is {c}."], f"Changes the whole: writes {c + 1}.", [f"Make a train: {a} red cubes and {b} blue cubes.", "Turn the train around."], [f"Draw {a} dots and {b} dots.", "Start from the other side."], "Say it first: read the first fact aloud.", svg=p, work=fr("{B} + {B} = {B}"),
             keep=[OWN, eq(f"{a} + {b} = {c}", f"[{b}] + [{a}] = [{c}]", h=190)], ask="What are the 2 parts?")


def bonds_list(src, n, start, miss):
    """a list of bonds to n: red counters, yellow counters and the sum; 1 bond is missing"""
    L = [(n - i, i) for i in range(start, start + 4)]; g = ""; x = 20 + n * 30 + 26; a, b = miss
    for j, (r, y_) in enumerate(L):
        y = 38 + j * 72; h = (r, y_) == miss; lab = lambda v, X: boxr(X - 32, y - 32, 64, 64) if h else T(X, y + 14, v, 40)
        g += f'<g data-row="{j}">' + "".join(art("counter", 20 + i * 30, y, 32, "red" if i < r else "yellow") for i in range(n)) + "</g>" + lab(r, x) + T(x + 50, y + 14, "+", 40) + lab(y_, x + 100) + T(x + 178, y + 14, f"= {n}", 40)
    p = pic(x + 226, 38 + 3 * 72 + 38, g)
    return P(src, f"Look at the bonds to {n}. Write the missing numbers.", f"{a} and {b}", [PART(n, a), DOT(a, b), KT(["Red", "Yellow"], [[str(x), f"{y}@{j + 1}"] for j, (x, y) in enumerate(L)], [f"{x} red and |{y}| yellow." + (f" We need [{a} + {b}]." if j == 3 else "") for j, (x, y) in enumerate(L)], "Red goes down 1. Yellow goes up 1.", f"{a} and {b} make {n}.", f"{a} + {b}")], f"the missing bond to {n}", ["In each row, red goes down 1 and yellow goes up 1.", f"This row has {a} red and {b} yellow. {a} + {b} = {n}. Write {a} and {b}."], f"All the rows make {n}.", ["Red goes down 1.", "Yellow goes up 1.", f"The missing numbers are {a} and {b}."], "Does not look at the row above.", [f"Take {n} counters. Turn over 1 at a time.", "Say each bond."], ["Color the counters: red, then yellow."], "Point to the row with the empty boxes. Count the red.", svg=p, keep=[OWN, DONE], ask="What changes in each row?")


def to10(src, n, prompt):
    r = 10 - n; c = 60; p = tf(n, c=c); rest = [(5 + (i % 5 + .5) * c, 5 + (i // 5 + .5) * c, 40) for i in range(n, 10)]
    return P(src, prompt, f"{n} + {r} = 10", [PART(10, n), TF(n), NLK(0, 10, [n], HOP(n, 10))], f"what goes with {n} for 10", [f"There are {n} counters. {r} boxes are empty.", f"{n} + {r} = 10."], "A full ten frame is 10.", [f"{n} is a part.", "Count the empty boxes.", f"{n} plus {r} is 10."], f"Misses 1 empty box: writes {r - 1}.", [f"Put {n} red counters on a ten frame.", "Fill it with yellow. Count the yellow."], ["Draw a ten frame.", "Draw yellow dots in the empty boxes."], "Point to each empty box and count.", svg=p, work=fr(f"{n} + " + "{B} = 10"), keep=[OWN, EQ(num_on(rest, size=34), f"{n} + [{r}] = 10")], ask="Is the ten frame full?")


def dbl(src, n, dom=False):
    c = 2 * n
    if dom: p = domino(n, n)
    else: g, at, w, h = rows([("cube", "red")] * n, n, 56, 0); g2, at2, _, _ = rows([("cube", "blue")] * n, n, 56, 0, y0=78); p = pic(w + 16, 142, g + g2, at + at2)
    return P(src, f"Double {n}. How many?", f"{n} + {n} = {c}", [DOT(n, n, "domino"), WHOLE(n, n), TOW(n, n)], f"double {n}", [f"Double {n} means {n} and {n}.", f"{n} + {n} = {c}. Double {n} is {c}."], "A double has 2 parts that are the same.", ["Double means 2 the same.", f"{n} and {n} more.", f"Double {n} is {c}."], f"Adds 2: writes {n + 2}.", [f"Make 2 towers of {n} cubes.", "Count all the cubes."], [f"Draw {n} dots. Draw {n} more dots.", "Count all."], f"Act it out: 2 students hold up {n} fingers.", svg=p, work=fr("{B} + {B} = {B}"), keep=[mk(ring_on(p.at[:n], pad=8), ring_on(p.at[n:], "b", pad=8)), EQ(num_on(p.at, size=26), f"{n} + {n} = [{c}]")], ask="Are the 2 parts the same?")


def makedbl(src, n, kind):
    """1 group is shown; make the same again"""
    c = 2 * n; g, at, w, h = rows([(kind, None)] * n, n, 66, 12, 20, 16); p = pic(w + 40, 2 * h + 84, card(4, 4, w + 32, h + 24) + g + card(4, h + 46, w + 32, h + 24, True), at); D = [["dot", x, y + h + 42, "b"] for x, y, s in at]
    return P(src, f"Draw the same number again. What is double {n}?", f"{n} + {n} = {c}", [DOT(n, n, "domino"), WHOLE(n, n), NLK(0, 10, [n], HOP(n, c))], f"double {n}", [f"Draw {n} more in the empty box.", f"{n} + {n} = {c}. Double {n} is {c}."], "A double is the same number 2 times.", [f"There are {n}.", "Make the same again.", f"Double {n} is {c}."], f"Draws only 1 more: {n + 1}.", [f"Take {n} counters. Take {n} more.", "Count all."], [f"Draw {n} dots in the empty box.", "Count all."], "Give the first step: draw 1 dot under each picture.", svg=p, work=fr(f"{n} + {n} = " + "{B}"), keep=[mk(D), EQ(D, f"{n} + {n} = [{c}]")], ask="How many go in the empty box?")


def hoop(src, a, b, kind):
    c = a + b; w_ = many(kind); g = f'<ellipse cx="150" cy="122" rx="142" ry="114" fill="#fbfdff" stroke="{GRN}" stroke-width="7"/>'; at = []
    for j, (n, per, cx) in enumerate(((a, 3 if a > 4 else 2, 150), (b, 2, 384))): q, t, w, h = rows([(kind, None)] * n, per, 54, 12, 0, 0); ox, oy = cx - w / 2, 122 - h / 2; g += f'<g data-side="{"out" if j else "in"}" transform="translate({ox:.1f} {oy:.1f})">{q}</g>'; at += [(x + ox, y + oy, s) for x, y, s in t]
    p = pic(460, 244, g, at); I, O = at[:a], at[a:]
    return P(src, f"Count the {w_} in the hoop and out of the hoop. How many in all?", f"in {a}; out {b}; in all {c}", [WHOLE(a, b), BARW(a, b), DOT(a, b)], "the 2 parts and the whole", [f"{a} {w_} are in the hoop. {b} are out.", f"{a} and {b} make {c}. There are {c} in all."], "The 2 parts make the whole.", [f"{a} are in.", f"{b} are out.", f"In all: {a} and {b} make {c}."], f"Counts 1 part only: {a}.", ["Throw counters at a hoop.", "Count in, out and all."], [f"Draw {a} dots in a circle and {b} dots outside."], "Fewer: count only the ones in the hoop first.", svg=p, work=frs("in {B}", "out {B}", "in all {B}"), keep=[EQ(num_on(I, size=26) + num_on(O, size=26), f"in [{a}]", f"out [{b}]", h=200), EQ(num_on(at, size=26), f"{a} + {b} = [{c}]")], ask="What are the 2 parts?")


# ============================================================ taking away
def takep(src, w, g, prompt, p, unit, sent=True, crossed=True):
    """w take away g; p shows w things. crossed: the slide shows them crossed out"""
    r = w - g; at = p.at; X = [] if crossed else x_on(at[r:]); ar = "is" if r == 1 else "are"
    return P(src, prompt, f"{w} {M} {g} = {r}" if sent else f"{r} {unit}", [TF(w), PART(w, g), NLK(0, 10, [w], HOP(w, r))], f"how many {unit} are left", [f"First there are {w}. Take away {g}.", f"{w} {M} {g} = {r}. {r} {unit} {ar} left."], "When some go away, we subtract.", [f"Start with {w}.", f"Take away {g}.", f"{w} take away {g} is {r}." if sent else f"{r} {unit} {ar} left."], f"Counts all: writes {w}.", [f"Take {w} cubes. Take away {g}.", "Count the cubes that are left."], [f"Draw {w} dots. Cross out {g}.", "Count the others."], f"Act it out: {w} students stand. {num(g, 'student')} sit{'s' if g == 1 else ''} down.", word=str(r) if r == g else None, svg=p, work=fr("{B} " + M + " {B} = {B}") if sent else fr("{B} " + unit),
             keep=[mk(X) if X else OWN, EQ(X + num_on(at[:r], size=28), f"{w} {M} {g} = [{r}]")], ask="Do we put together or take away?")


def jumps(src, a, b, up, jump=False):
    """add or subtract on a number line; the student draws the jumps"""
    r = a + b if up else a - b; op = "+" if up else M; p = line(0, 10, room=36); d = 1 if up else -1; X = lambda v: p.at[v][0]; w = "on" if up else "back"; S = ring_on([p.at[a]], pad=2)
    arcs = [["path", f"M{X(v):.1f} 42Q{(X(v) + X(v + d)) / 2:.1f} -10 {X(v + d):.1f} 42", "r"] for v in range(a, r, d)]
    return P(src, f"Start at {a}. Jump {w} {b}. Where do you land?" if jump else f"Count {w} on the line. What is {a} {op} {b}?", f"{a} {op} {b} = {r}", [NLK(0, 10, [a], HOP(a, r)), TRK(0, 10, m=a), TF2(a, b) if up else PART(a, b)], f"{a} {op} {b}", [f"Start at {a}. Make {b} jumps {w}.", f"You land on {r}. {a} {op} {b} = {r}."], f"{'Adding goes on' if up else 'Taking away goes back'} on the line.", [f"Start at {a}.", f"Jump {w} {b}.", f"{a} {'plus' if up else 'take away'} {b} is {r}."], f"Counts the start as jump 1: {r - d}.", [f"Make a floor line. Stand at {a}.", f"Make {b} jumps {w}."], ["Draw the line.", f"Draw {b} jumps from {a}."], f"Give the first step: put a finger on {a}.", word=str(r) if r == b else None, svg=p, work=fr(f"{a} {op} {b} = " + "{B}"),
             keep=[mk(S), EQ(S + arcs + ring_on([p.at[r]], "b", pad=2), f"{a} {op} {b} = [{r}]")], ask="Do we go on or back?")


def column(src, a, b, up):
    r = a + b if up else a - b; op = "+" if up else M; g = T(150, 60, a, 58) + T(84, 128, op, 52) + T(150, 128, b, 58) + f'<line x1="56" y1="146" x2="196" y2="146" stroke="{INK}" stroke-width="5"/>' + boxr(120, 158, 60, 60)
    q, at, w, h = rows([("counter", "red")] * a + ([("counter", "yellow")] * b if up else []), 3, 60, 8, 270, 46); g += q + ("" if up else "".join(cross(X, Y, 22) for X, Y, s in at[r:])); p = pic(480, 228, g, at); w1 = "add" if up else "take away"
    return P(src, f"{cap(w1)}. Write the answer under the line.", f"{r}", [DOT(a, b) if up else TF(a), WHOLE(a, b) if up else PART(a, b), NLK(0, 5, [a], HOP(a, r))], f"{a} {op} {b}", [f"The sign is {op}. We {w1}.", f"{a} {op} {b} = {r}. Write {r} under the line."], "We can write a number sentence from top to bottom.", [f"Look at the sign: {w1}.", f"{a} {'and' if up else 'take away'} {b}.", f"The answer is {r}."], f"Does not look at the sign: writes {a - b if up else a + b}.", [f"Take {a} counters. {'Take ' + str(b) + ' more' if up else 'Take away ' + str(b)}.", "Count."], [f"Draw {a} dots. {'Draw ' + str(b) + ' more' if up else 'Cross out ' + str(b)}."], "Point to the sign first. Say it aloud.", svg=p, keep=[mk([["ring", 58, 84, 52, 56, "y"]]), DONE], ask="What does the sign tell us?")


def hidden(src, w, a, kind):
    b = w - a; U = many(kind); q, at, w1, h1 = rows([(kind, None)] * a, 3, 58, 12, 200, 20 if a > 3 else 80); p = pic(210 + 3 * 70, 210, f'<path d="M20 60L38 190H142L160 60Z" fill="#ffe9a8" stroke="{INK}" stroke-width="4"/><ellipse cx="90" cy="60" rx="70" ry="16" fill="#c9a227" stroke="{INK}" stroke-width="4"/>' + T(90, 146, "?", 64) + q, at)
    return P(src, f"There are {w} {U}. Some are in the cup. How many are in the cup?", f"{b} {U}", [PART(w, a), NLK(0, 10, [a], HOP(a, w)), BARP(w, a)], f"how many {U} we cannot see", [f"The whole is {w}. We see {a}.", f"{a} and {b} make {w}. {b} {U} are in the cup."], "The part we see and the hidden part make the whole.", [f"The whole is {w}.", f"I see {a}.", f"There are {b} in the cup."], f"Gives the whole: writes {w}.", [f"Take {w} counters. Hide some in a cup.", f"Leave {a} out. Find the hidden part."], [f"Draw {w} dots. Ring {a}. Count the others."], f"Give the first step: say {a}. Count on to {w}.", svg=p, work=fr("{B} " + U),
             keep=[mk(num_on(at, size=26)), EQ(num_on(at, size=26), f"{a} + [{b}] = {w}")], ask="Do we know the whole?")


def notcol(src, kind, w, a, c1, c2):
    """w things, a of them are c1; how many are not?"""
    b = w - a; p = mixed([(kind, c1)] * a + [(kind, c2)] * b); U = many(kind)
    return P(src, f"{w} {U}. {a} are {c1}. How many are <b>not</b> {c1}?", f"{w} {M} {a} = {b}", [PART(w, a), DOT(a, b), BARP(w, a)], f"how many {U} are not {c1}", [f"The whole is {w}. The {c1} part is {a}.", f"{w} {M} {a} = {b}. {b} are not {c1}."], "Whole take away part is the other part.", [f"The whole is {w}.", f"The {c1} part is {a}.", f"{w} take away {a} is {b}."], f"Counts the {c1} ones: writes {a}.", [f"Take {a} {c1} cubes and {b} others.", f"Take the {c1} cubes away. Count."], [f"Draw {w} dots. Cross out {a}."], f"Give the first step: cover the {c1} ones.", svg=p, work=fr(f"{w} {M} {a} = " + "{B}"),
             keep=[mk(*[ring_on([q], pad=1) for q in p.at[:a]]), EQ(num_on(p.at[a:], size=28), f"{w} {M} {a} = [{b}]")], ask="What part do we know?")


def facts8(src, a, b, c1, c2):
    w = a + b; p = two_c(a, b, c1, c2)
    return P(src, "Finish the 2 facts for the cubes.", f"{a} + {b} = {w}; {w} {M} {a} = {b}", [{"k": "factfamily", "whole": w, "parts": [a, b]}, DOT(a, b), KT(["Fact", "Answer"], [[f"{a} + {b}", f"{w}@1"], [f"{w} {M} {a}", f"{b}@2"]], [f"Put the parts together: {a} + {b} = [{w}].", f"Take away {a}: {w} {M} {a} = [{b}]."], "Adding and taking away use the same 3 numbers.", f"{a}, {b} and {w}.", f"{w}; {b}")], "the 2 facts for the cubes", [f"The parts are {a} and {b}. {a} + {b} = {w}.", f"Take away {a} from {w}: {w} {M} {a} = {b}."], "The same 3 numbers make adding and take away facts.", [f"{a} and {b} make {w}.", f"Take {a} away from {w}.", f"{w} take away {a} is {b}."], f"Writes {a} {M} {w}: the whole goes first.", [f"Make a train: {a} cubes and {b} cubes.", f"Break off {a}. Count the rest."], ["Draw a part-whole model.", f"Write {w} on top."], "Fewer: do the add fact only. Then the other one.", svg=p, work=frs(f"{a} + {b} = " + "{B}", f"{w} {M} {a} = " + "{B}"),
             keep=[EQ(num_on(p.at, size=24), f"{a} + {b} = [{w}]"), EQ(x_on(p.at[:a]) + num_on(p.at[a:], size=24), f"{w} {M} {a} = [{b}]")], ask="What are the parts and the whole?")


def diff(src, A, a, B, b, kind):
    """how many more does A have than B?"""
    d = a - b; p = named([(A, kind, a, None), (B, kind, b, None)]); at = p.at; L = [["line", at[i][0], at[i][1] + 24, at[a + i][0], at[a + i][1] - 24, "g"] for i in range(b)]
    return P(src, f"How many more {many(kind)} does {A} have than {B}?", f"{d} more", [{"k": "barmodel", "mode": "compare", "bars": [{"label": A, "value": a}, {"label": B, "value": b}], "diff": "?", "answer": d}, KT(["Who", "How many?"], [[A, f"{a}@1"], [B, f"{b}@2"], ["more", f"{d}@3"]], [f"{A} has |{a}|.", f"{B} has |{b}|.", f"Count on from {b} to {a}: [{d}] more."], "Match 1 to 1. Count the extra ones.", f"{A} has {d} more.", f"{d} more"), NLK(0, 10, [b, a], HOP(b, a))], f"how many more {many(kind)} {A} has", [f"Match 1 to 1. {b} have a match.", f"{d} are left over. {A} has {d} more."], "How many more is the difference.", ["Match 1 to 1.", "Count the extra ones.", f"{A} has {d} more."], f"Counts all of {A}'s {many(kind)}: {a}.", [f"Make 2 towers: {a} and {b} cubes.", "Count the extra cubes."], ["Draw lines to match.", "Ring the extra ones."], "Point to the ones with no match.", svg=p, work=fr("{B} more"),
             keep=[mk(L), EQ(L + num_on(at[b:a], size=28) + ring_on(at[b:a], pad=1), f"[{d}] more")], ask="Who has extra?")


def missnum(src, a, c, kind):
    """a + ? = c story, with a picture of the first group"""
    b = c - a; U = many(kind); p = lot(kind, a)
    return P(src, f"There are {a} {U}. More come. Now there are {c}. How many more came?", f"{a} + {b} = {c}", [PART(c, a), NLK(0, 10, [a], HOP(a, c)), BARP(c, a)], f"how many more {U} came", [f"Start at {a}. Now there are {c}.", f"Count on from {a} to {c}: {b} more. {a} + {b} = {c}."], "Count on from the part to the whole.", [f"Start with {a}.", f"Count on to {c}.", f"{a} plus {b} is {c}."], f"Adds {a} and {c}. {c} is the whole.", [f"Take {a} counters.", f"Add more until you have {c}. Count the new ones."], [f"Draw {a} dots. Draw more until you have {c}."], f"Say it first: count on from {a} to {c}.", svg=p, work=fr(f"{a} + " + "{B}" + f" = {c}"),
             keep=[mk(num_on(p.at, size=26)), gk(["nl", 0, 10, 1, {"j": [[v, v + 1, "", 1] for v in range(a, c)]}], ["eq", f"{a} + [{b}] = {c}"])], ask="Do we know the whole?")


G = lambda k, n, c=None: (k, n, c)
TRI_, SQR_ = ("triangle", "green"), ("square", "blue")
LESSONS = {
    "Addition - add together": lambda s: [addp(s, 5, 3, "5 apples and 3 pears. How many in all?", two(G("apple", 5), G("pear", 3), "", 3), "fruits"), addp(s, 2, 7, "2 cats and 7 dogs. How many animals in all?", two(G("cat", 2), G("dog", 7), "", 4), "animals")],
    "Count objects": lambda s: [count(s, "bird", 9), count(s, "camel", 6)],
    "Fewer, more, same": lambda s: [fewer(s, "Noor", 7, "Ali", 5, "marble"), fewer(s, "Omar", 4, "Sara", 6, "coin")],
    "Recognize and name 2D shapes": lambda s: [find_shape(s, [("square", "red"), ("triangle", "green"), ("circle", "yellow")], "triangle", False), name_shape(s, "tall rectangle", ["circle", "rectangle", "triangle"], False, "purple")],
    "Subtraction - take away cross out (How many left)": lambda s: [takep(s, 8, 2, "8 balloons. 2 pop. How many are left?", crossed_lot("balloon", 8, 2), "balloons", False), takep(s, 9, 5, "9 bananas. Ali eats 5. How many are left?", crossed_lot("banana", 9, 5), "bananas", False)],
    "Count on from any number": lambda s: [fill_track(s, [5, 6, 7, 8, 9, 10], [7, 8, 9]), fill_track(s, [2, 3, 4, 5, 6, 7], [4, 5, 7])],
    "Understand 11, 12 and 13": lambda s: [teen(s, 13), teen(s, 12, "number")],
    "Compare lengths and heights": lambda s: [cubelen(s, 5, 8), cubelen(s, 6, 3, tall=True)],
    "Number bonds to 10": lambda s: [to10(s, 6, "6 and how many more make 10?"), to10(s, 3, "10 seats on a bus. 3 are full. How many are empty?")],
    "Count within 20": lambda s: [teen20(s, 14), fill_track(s, [12, 13, 14, 15, 16, 17], [14, 15, 17])],
    "Compare numbers": lambda s: [sign(s, 4, 7), sign(s, 9, 6, "star", None, None)],
    "Recognize and name 3D shapes": lambda s: [find_shape(s, [("cylinder", None), ("sphere", None), ("cone", None)], "cone", True), name_shape(s, "cylinder", ["cylinder", "sphere", "cube"], True)],
    "Addition - add more": lambda s: [addp(s, 6, 3, "6 birds. 3 more come. How many now?", two(G("bird", 6), G("bird", 3), per=3), "birds"), addp(s, 4, 4, "4 cars. 4 more cars come. How many now?", two(G("car", 4), G("car", 4), per=2), "cars")],
    "1 more": lambda s: [more1(s, "sheep", 4, "4 sheep. 1 more comes. How many now?"), more1(s, "star", 8, "8 stars. Draw 1 more. How many now?")],
    "Understand 14, 15 and 16": lambda s: [teen(s, 16), teen(s, 15, "number")],
    "Sort objects": lambda s: [sorted_by(s, [("ball", "red", 84), ("car", "red", 92), ("balloon", "red", 88)], [("ball", "blue", 84), ("car", "blue", 92), ("balloon", "blue", 88)], "color", {"color": "red here, blue there", "size": "the sizes are the same", "shape": "the shapes are the same"}, "all red", "all blue"),
                               sorted_by(s, [("bear", None, 112), ("bear", None, 112)], [("bear", None, 48), ("bear", None, 48), ("bear", None, 48)], "size", {"size": "big here, small there", "color": "the colors are the same", "shape": "they are all bears"}, "big bears", "small bears")],
    "Subtraction - take away (How many left)": lambda s: [takep(s, 7, 3, "7 frogs. 3 jump away. How many are left?", crossed_lot("frog", 7, 3), "frogs"), takep(s, 10, 5, "10 pears. We eat 5. How many are left?", crossed_lot("pear", 10, 5), "pears"),
                                                         takep(s, 8, 6, "8 oranges. We eat 6. How many are left?", crossed_lot("orange", 8, 6), "oranges"), takep(s, 9, 6, "9 birds. 6 fly away. How many are left?", crossed_lot("bird", 9, 6), "birds")],
    "Count backward within 10": lambda s: [fill_track(s, [9, 8, 7, 6, 5, 4], [7, 6, 5]), fill_track(s, [7, 6, 5, 4, 3, 2], [5, 4, 2])],
    "Less than, greater than, equal to": lambda s: [sign(s, 5, 5, "cube", "yellow", "green"), sign(s, 8, 4, "apple", None, None)],
    "Describe position - left and right": lambda s: [lr(s, 6, 1, "star", 4, "ball"), lr(s, 6, 5, "cat", 2, "dog")],
    "Part-whole model": lambda s: [whole_(s, 6, 3), part_(s, 10, 8)],
    "Count objects from a larger group": lambda s: [count_only(s, "frog", "bird", "1121121211"), count_only(s, "car", "car", "12112121", "red", "blue")],
    "Understand 17, 18 and 19": lambda s: [teen(s, 18), teen(s, 17, "number")],
    "Heavier and lighter": lambda s: [heavy(s, "melon", "apple", "left", "heavier"), heavy(s, "pencil", "book", "right", "lighter")],
    "Addition problems": lambda s: [addp(s, 4, 2, "Huda has 4 pens. She gets 2 more. How many pens now?", two(G("pen", 4), G("pen", 2), per=4), "pens"), addp(s, 8, 2, "Omar has 8 dates. Reem has 2 dates. How many dates in all?", two(G("date", 8), G("date", 2), "", 4), "dates"),
                                    addp(s, 2, 5, "Dana has 2 red balls and 5 blue balls. How many balls in all?", two(G("ball", 2, "red"), G("ball", 5, "blue"), "", 3), "balls"), addp(s, 3, 3, "3 children play. 3 more come. How many children now?", two(G("child", 3), G("child", 3), per=3), "children")],
    "1 less": lambda s: [more1(s, "car", 7, "7 cars. 1 car goes away. How many now?", True), more1(s, "balloon", 10, "10 balloons. 1 balloon pops. How many now?", True)],
    "Compare numbers to 20": lambda s: [who_more(s, "Ali", 13, "Sara", 16), sign(s, 19, 14, frames=True)],
    "Sort 2D shapes": lambda s: [odd(s, [("triangle", "red"), ("right triangle", "blue"), ("square", "red"), ("long triangle", "yellow")]), odd(s, [("rectangle", "green"), ("tall rectangle", "orange"), ("rectangle", "blue"), ("circle", "green")])],
    "Subtraction - find a part": lambda s: [notcol(s, "balloon", 8, 5, "red", "yellow"), notcol(s, "shirt", 10, 7, "blue", "green")],
    "The number line to 20": lambda s: [fill_line(s, 10, 20, [12, 15, 19]), fill_line(s, 8, 18, [11, 14, 16])],
    "Count by making groups of tens": lambda s: [packs(s, 2, 4), packs(s, 3, 2)],
    "Full and empty": lambda s: [level(s, 0.85, ["empty", "nearly full", "nearly empty"]), level(s, 0, ["full", "empty", "nearly full"])],
    "Number bonds within 10": lambda s: [addp(s, 3, 5, "How many dots in all? Write the number sentence.", domino(3, 5), "dots", "What are the 2 parts?"), addp(s, 6, 2, "How many cubes in all? Write the number sentence.", two_c(6, 2, "green", "orange"), "cubes", "What are the 2 parts?")],
    "Represent objects": lambda s: [which_frame(s, 7, [5, 9, 7]), which_frame(s, 9, [9, 8, 10])],
    "Order objects and numbers": lambda s: [most(s, [("star", 5), ("ball", 8), ("apple", 6)]), order3(s, [8, 2, 5], True)],
    "Describe position - above and below": lambda s: [ab(s, "cup", "book", True), ab(s, "bear", "ball", False)],
    "Subtraction on a number line": lambda s: [jumps(s, 8, 4, False, True), jumps(s, 10, 7, False, True)],
    "Count from 20 to 50": lambda s: [fill_track(s, [27, 28, 29, 30, 31, 32], [29, 30, 32]), fill_track(s, [43, 44, 45, 46, 47, 48], [45, 47, 48])],
    "Understand 10": lambda s: [to_ten(s, 8), hands(s, 5, 5)],
    "Sort into categories, count each group and find the total": lambda s: [sort_total(s, "cat", "dog", "1212121"), sort_total(s, "banana", "apple", "22122122")],
    "Add by counting on within 10": lambda s: [jumps(s, 5, 4, True), jumps(s, 7, 2, True)],
    "Recognize numbers as words": lambda s: [word_for(s, 5, ["three", "five", "six"]), which_frame(s, 8, [6, 8, 7], True)],
    "Order numbers to 20": lambda s: [order3(s, [14, 9, 18]), order3(s, [17, 20, 11])],
    "Count sides on 2D shapes": lambda s: [sides(s, "square", "yellow"), sides(s, "hexagon", "green")],
    "Find a part": lambda s: [hidden(s, 9, 4, "marble"), hidden(s, 6, 3, "ball")],
    "1 more and 1 less": lambda s: [moreless(s, 14), moreless(s, 18, True)],
    "Understand 20": lambda s: [twenty_tens(s), twenty_more(s, 18)],
    "Measure mass": lambda s: [mass_cubes(s, "apple", 5), mass_cubes(s, "ball", 7)],
    "Doubles": lambda s: [dbl(s, 3, True), dbl(s, 5)],
    "Count in 10s": lambda s: [trays(s, 4, "date", 2, "Each box has 10 dates. How many dates in all?"), fill_track(s, [10, 20, 30, 40, 50], [20, 40], True, [NLK(0, 50, ASKAT(20, 40), step=10), HUN(1, 50, (20, 40)), KT(["After", "Next"], [["10", "20@1"], ["30", "40@2"]], ["After 10 comes [20].", "After 30 comes [40]."], "Each number is 10 more.", "20 and 40.", "20, 40")])],
    "Compare groups by matching": lambda s: [match(s, "child", 5, "apple", 4), match(s, "dog", 4, "bone", 6)],
    "Describe position - forward and backward": lambda s: [fb(s, 6, 1, "right", 4), fb(s, 6, 2, "left", 5)],
    "Add or subtract 1 or 2": lambda s: [addp(s, 5, 2, "5 apples and 2 more. How many now?", two(G("apple", 5), G("apple", 2), per=3), "apples"), takep(s, 8, 1, "8 stars. Take away 1. How many are left?", lot("star", 8), "stars", crossed=False)],
    "Count from 50 to 100": lambda s: [fill_track(s, [66, 67, 68, 69, 70, 71], [68, 70, 71]), fill_track(s, [87, 88, 89, 90, 91, 92], [89, 90, 92])],
    "Groups of tens and ones": lambda s: [packs(s, 4, 3, True), packs(s, 2, 9, True)],
    "Sort 3D shapes": lambda s: [roll(s, [("cube", None), ("sphere", None), ("cuboid", None)]), odd(s, [("cone", None), ("cube", None), ("cone", None), ("cone", None)], True)],
    "Write number sentences": lambda s: [addp(s, 1, 7, "How many cubes in all? Write the number sentence.", two_c(1, 7, "blue", "yellow"), "cubes", "What are the 2 parts?"), addp(s, 4, 5, "How many bears in all? Write the number sentence.", two(G("bear", 4), G("bear", 5), per=3), "bears", "What are the 2 parts?")],
    "The number line": lambda s: [at_arrow(s, 0, 10, 7), fill_line(s, 0, 10, [2, 5, 8])],
    "Break apart into tens and ones": lambda s: [breakup(s, 27), breakup(s, 34)],
    "Compare mass": lambda s: [mass2(s, "book", 6, "ball", 3, "heavier"), mass2(s, "apple", 4, "melon", 9, "lighter")],
    "Subtraction - counting back": lambda s: [jumps(s, 6, 3, False), jumps(s, 9, 2, False)],
    "20, 30, 40 and 50": lambda s: [tens_of(s, 3), tens_of(s, 5)],
    "Introduce parts and wholes": lambda s: [hoop(s, 5, 4, "ball"), hoop(s, 2, 5, "bear")],
    "Patterns with 2D and 3D shapes": lambda s: [pattern(s, [("circle", "red"), SQR_], 6, ["circle", "square", "triangle"]), pattern(s, [TRI_, TRI_, ("circle", "yellow")], 7, ["circle", "triangle", "square"])],
    "Fact families - addition facts": lambda s: [turnfact(s, 6, 3, "cat", "dog"), turnfact(s, 1, 6, "apple", "banana")],
    "1 more, 1 less": lambda s: [moreless(s, 34), moreless(s, 41, True)],
    "Subtraction - finding the difference": lambda s: [diff(s, "Sara", 8, "Omar", 5, "star"), diff(s, "Hamad", 7, "Noor", 2, "apple")],
    "Measure capacity": lambda s: [capacity(s, "jug", 6), capacity(s, "bucket", 9)],
    "Missing number problems": lambda s: [missnum(s, 2, 7, "camel"), part_(s, 9, 6, "What number and 6 make 9?", False)],
    "Use a number line to 20": lambda s: [at_arrow(s, 10, 20, 16), at_arrow(s, 10, 20, 13)],
    "Compose shapes from smaller shapes": lambda s: [compose(s, "triangle", "tri4", "triangle"), compose(s, "rectangle", "sq6", "square")],
    "Compare volume": lambda s: [water(s, [.4, .75, .2], "most"), water(s, [.6, .9, .3], "least")],
    "Systematic number bonds within 10": lambda s: [bonds_list(s, 6, 0, (4, 2)), bonds_list(s, 9, 3, (5, 4))],
    "Tens to 100": lambda s: [tens_of(s, 7, "sticks"), tens_of(s, 9, "sticks")],
    "Estimate on a number line to 50": lambda s: [closer(s, 30, 40, 38), closer(s, 40, 50, 42)],
    "Describe turns": lambda s: [turns(s, "up", 2), turns(s, "left", 1)],
    "Add and subtract within 5 written vertically (column form)": lambda s: [column(s, 3, 1, True), column(s, 5, 3, False)],
    "Estimate on a number line to 20": lambda s: [closer(s, 10, 20, 13), which_arrow(s, 10, 20, 18, {"A": 12, "B": 18})],
    "Ordinal numbers": lambda s: [who_is(s, ["cat", "frog", "dog", "sheep", "bird"], 4, ["dog", "sheep", "frog"]), place_of(s, ["car", "ball", "star", "apple"], "star")],
    "Compare capacity": lambda s: [capacity2(s, 3, 5, "more"), capacity2(s, 7, 4, "less")],
    "Fact families - the eight facts": lambda s: [facts8(s, 3, 4, "red", "green"), facts8(s, 6, 4, "blue", "yellow")],
    "The number line to 50": lambda s: [fill_line(s, 30, 40, [33, 36, 39]), fill_line(s, 40, 50, [42, 45, 49])],
    "Count vertices on 2D shapes": lambda s: [sides(s, "pentagon", "orange", True), sides(s, "right triangle", "blue", True)],
    "Make doubles": lambda s: [makedbl(s, 4, "orange"), makedbl(s, 2, "sheep")],
    "The number line to 100": lambda s: [fill_line(s, 80, 90, [82, 85, 88]), fill_line(s, 0, 100, [30, 60, 90], 10)],
    "Build and draw shapes": lambda s: [build(s, "triangle", ["square", "triangle", "circle"]), build(s, "hexagon", ["square", "triangle", "hexagon"])],
}

ADDT, TAKE, COLT = "Addition problems", "Subtraction - take away (How many left)", "Add and subtract within 5 written vertically (column form)"
SORTC, CROSS = "Sort into categories, count each group and find the total", "Subtraction - take away cross out (How many left)"
DAYS = [["Addition - add together", "Count objects", "Fewer, more, same", "Recognize and name 2D shapes"],
        [CROSS, "Count on from any number", "Understand 11, 12 and 13", "Compare lengths and heights"],
        ["Number bonds to 10", "Count within 20", "Compare numbers", "Recognize and name 3D shapes"],
        ["Addition - add more", "1 more", "Understand 14, 15 and 16", "Sort objects"],
        [TAKE, "Count backward within 10", "Less than, greater than, equal to", "Describe position - left and right"],
        ["Part-whole model", "Count objects from a larger group", "Understand 17, 18 and 19", "Heavier and lighter"],
        [ADDT, "1 less", "Compare numbers to 20", "Sort 2D shapes"],
        ["Subtraction - find a part", "The number line to 20", "Count by making groups of tens", "Full and empty"],
        ["Number bonds within 10", "Represent objects", "Order objects and numbers", "Describe position - above and below"],
        ["Subtraction on a number line", "Count from 20 to 50", "Understand 10", SORTC],
        ["Add by counting on within 10", "Recognize numbers as words", "Order numbers to 20", "Count sides on 2D shapes"],
        ["Find a part", "1 more and 1 less", "Understand 20", "Measure mass"],
        ["Doubles", "Count in 10s", "Compare groups by matching", "Describe position - forward and backward"],
        ["Add or subtract 1 or 2", "Count from 50 to 100", "Groups of tens and ones", "Sort 3D shapes"],
        ["Write number sentences", "The number line", "Break apart into tens and ones", "Compare mass"],
        ["Subtraction - counting back", "20, 30, 40 and 50", "Introduce parts and wholes", "Patterns with 2D and 3D shapes"],
        ["Fact families - addition facts", "1 more, 1 less", "Subtraction - finding the difference", "Measure capacity"],
        ["Missing number problems", "Use a number line to 20", "Compose shapes from smaller shapes", "Compare volume"],
        ["Systematic number bonds within 10", "Tens to 100", "Estimate on a number line to 50", "Describe turns"],
        [COLT, "Estimate on a number line to 20", "Ordinal numbers", "Compare capacity"],
        ["Fact families - the eight facts", "The number line to 50", ADDT, "Count vertices on 2D shapes"],
        ["Make doubles", "The number line to 100", TAKE, "Build and draw shapes"]]
CC = ["K.OA.A.1, K.CC.B.5, K.CC.C.6, K.G.A.2", "K.OA.A.1, K.CC.A.2, K.NBT.A.1, K.MD.A.2", "K.OA.A.4, K.CC.B.5, K.CC.C.7, K.G.A.2", "K.OA.A.2, K.CC.B.4, K.NBT.A.1, K.MD.B.3", "K.OA.A.2, K.CC.A.2, K.CC.C.7, K.G.A.1", "K.OA.A.3, K.CC.B.5, K.NBT.A.1, K.MD.A.2", "K.OA.A.2, K.CC.B.4, K.CC.C.7, K.G.B.4",
      "K.OA.A.1, K.CC.A.2, K.NBT.A.1, K.MD.A.1", "K.OA.A.3, K.CC.B.4, K.CC.C.6, K.G.A.1", "K.OA.A.1, K.CC.A.1, K.OA.A.4, K.MD.B.3", "K.OA.A.2, K.CC.A.3, K.CC.C.7, K.G.B.4", "K.OA.A.3, K.CC.B.4, K.NBT.A.1, K.MD.A.1", "K.OA.A.1, K.CC.A.1, K.CC.C.6, K.G.A.1", "K.OA.A.5, K.CC.A.1, K.NBT.A.1, K.G.B.4", "K.OA.A.1, K.CC.A.2, K.NBT.A.1, K.MD.A.2",
      "K.OA.A.2, K.CC.A.1, K.OA.A.1, K.G.A.2", "K.OA.A.1, K.CC.B.4, K.OA.A.2, K.MD.A.1", "K.OA.A.1, K.CC.A.2, K.G.B.6, K.MD.A.2", "K.OA.A.3, K.CC.A.1, K.CC.C.7, K.G.A.1", "K.OA.A.5, K.CC.C.7, K.CC.B.4, K.MD.A.2", "K.OA.A.3, K.CC.A.2, K.OA.A.2, K.G.B.4", "K.OA.A.1, K.CC.A.1, K.OA.A.2, K.G.B.5"]
ORDER = [(2, 0, 3, 1), (1, 3, 0, 2), (3, 2, 1, 0)]           # problems 5 to 8: another order each day


def make(n):
    T4, before = DAYS[n - 1], sum(DAYS[:n - 1], [])
    two_ = [LESSONS[t](t)[2 if t in before else 0:][:2] for t in T4]
    return day(n, "Kindergarten", [q[0] for q in two_] + [two_[i][1] for i in ORDER[n % 3]], CC[n - 1], tools=("tenframe", "counters", "numberline", "partwhole"))
