"""The problems of the Grade 2 mixed review days 1 to 18 (weeks 27, 32, 33 and 34; Tim 27 Dec 2026): 8 new problems a day from 4 old
lessons. Days 19 to 37 are in another file: there the numbers start from an even number, here from an odd one. Every answer is
worked out again by handoff/team/tests/mixed_review_solve_g2a.py. One function for each kind of problem; K(...) writes the
pictures of the steps: the slide's own picture, and at the last step the answer under it."""
import re
import svg
from lessons import choices
from defs._mixed_review import P, day, OWN, DONE, with_eq, bar_n, bar_p, col_pics
from defs._yb18 import fr, frs
from defs._g3_mixed import TBL, SORT2, CMPB, EQUAL, CHART
from defs._g3gap import COL, NL, CLK, BAR, SH
from defs._g3_3dig import colm
from defs._g2_w09 import bm, cmp as bcmp, steps2
from defs._yb03 import pv3
from defs.g2_represent_numbers_to_1000 import B10, mixed
from defs._yb57 import pshape, shape_row
from defs.g2_pounds_and_pence import M, C
from defs._yb19 import pvt2
from defs._yb46 import clock, dclock
from defs._g1_shapes import solid
from defs._yb07 import pw, hto_chart
from defs._facts20 import two_frames
from defs._yb54 import bar_chart
from defs._cc_b2 import measure_set
from defs._yb26 import arr, objarr
from defs._yb24 import hstack

NC = lambda s: s.replace("<rect ", '<rect data-cell="0" ')          # these rects are part of the picture, not boxes to write in
PV = lambda n, c=None: {"k": "pvchart", "cols": list(c or "HTO"[-len(str(n)):]), "digits": str(n)}
B1 = lambda n: {"k": "base10", "a": n}
B2 = lambda a, op, b: {"k": "base10", "a": a, "b": b, "op": op}
AC = lambda n: {"k": "arrowcards", "n": n, "split": True}
PWT = lambda w, p, q=None: {"k": "partwhole", "whole": w if q is not None else "?", "parts": [("?" if i == q else x) for i, x in enumerate(p)], "answer": w if q is None else p[q]}   # q: the part to find
TF = lambda a, b=None: {"k": "tenframe", "count": a, "frames": 2, **({"count2": b} if b is not None else {})}
CN = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": "Grade 2"}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
GEO = lambda n, *s: {"k": "geoboard", "size": n, "shapes": [list(map(list, x)) for x in s], "show": ["sides"]}
S3 = lambda n: {"k": "shapes3d", "shape": n, "show": ["faces"]}
K = lambda n, eq, h=230: [OWN] * (n - 1) + [with_eq(OWN, eq, h=h)]   # n steps: the slide's picture, then with the answer under it
nm = lambda n, w: f"{n} {w[:-1] if n == 1 else w}"                    # 1 ten, 3 tens
PL = ["ones", "tens", "hundreds"]
dg = lambda n: [int(x) for x in str(n)[::-1]]


def pwe(whole, parts, r=46, fs=30):
    """a part-whole picture; an empty circle has a box in it that we cannot see: review_marks.js writes the number there (a plain empty circle is for a sign)"""
    return re.sub(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="[\d.]+" fill="white"([^>]*)/>(?!<text)', lambda m: m[0].replace('"white"', '"#fefefe"') + f'<rect x="{float(m[1]) - r * .8}" y="{float(m[2]) - r * .5}" width="{r * 1.6}" height="{r}" rx="5" fill="white" stroke="#fefefe"/>', pw(whole, parts, r=r, fs=fs))


def low(s, k=12):
    """more room under a picture (for the ring on the lowest letters)"""
    return re.sub(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"', lambda m: f'viewBox="0 0 {m[1]} {float(m[2]) + k}" width="{m[3]}" height="{float(m[4]) + k}"', s, count=1)


def T(tier, p): p["_r"]["tier"] = tier; return p


# ------------------------------------------------------------ place value
def shown(src, n, pic, tier, prompt="What number is shown?", wrong=None, unit="", what="the number in the picture", first=None):
    o, t, h = dg(n); u = f" {unit}" if unit else ""
    return T(tier, P(src, prompt, f"{n}{u}", [PV(n), B1(n), AC(n)], what, [first or f"Count the hundreds: {h}.", f"Count the tens: {t}. Count the ones: {o}.", f"{nm(h, 'hundreds')}, {nm(t, 'tens')} and {nm(o, 'ones')} is {n}."],
             "Each digit has its own place: hundreds, tens, ones.", ["Count the hundreds first.", "Then the tens, then the ones.", f"The number is {n}."], wrong or f"Writes the digits in the wrong order: {int(str(n)[::-1])}.",
             [f"Take {nm(h, 'hundreds')}, {nm(t, 'tens')} and {nm(o, 'ones')} in base 10 blocks.", "Count each kind."], ["Draw an H, T, O chart.", "Write 1 digit in each place."], svg=pic, work=fr("{B} " + unit if unit else "{B}"), ask="What does each piece stand for?", keep=K(3, " + ".join(str(x) for x in (h * 100, t * 10, o) if x) + f" = [{n}]")))


def compare(src, a, b, tier):
    """a and b have the same hundreds"""
    s = ">" if a > b else "<"; A, B = dg(a), dg(b); hi = max(a, b); lo = min(a, b)
    return T(tier, P(src, "Write &lt;, &gt; or =.", f"{a} {s} {b}", [{"k": "compare", "a": a, "b": b, "towers": False}, NL(a // 100 * 100, a // 100 * 100 + 100, 10, labels="ends", marks=[a, b]),
             TBL(["Place", str(a), str(b)], [["hundreds", f"{A[2]}@1", f"{B[2]}@1"], ["tens", f"{A[1]}@2", f"{B[1]}@2"], ["ones", str(A[0]), str(B[0])]], [0, 1], [f"Look at the hundreds: {A[2]} and {B[2]}. They are the |same|.", f"Look at the tens: {max(A[1], B[1])} tens is more than {min(A[1], B[1])} tens. So [{a} {s} {b}]."], "Start with the greatest place.", f"{hi} is greater than {lo}.")],
             f"which sign goes between {a} and {b}", [f"Look at the hundreds: {A[2]} and {B[2]}. They are the same.", f"Look at the tens: {A[1]} and {B[1]}. {max(A[1], B[1])} tens is more.", f"{a} is {'greater' if s == '>' else 'less'} than {b}, so write {a} {s} {b}."], "Compare the hundreds first, then the tens, then the ones.",
             ["The hundreds are the same.", f"{max(A[1], B[1])} tens is more than {min(A[1], B[1])}.", f"{hi} is greater than {lo}."], f"Looks only at the ones: {max(A[0], B[0])} is more than {min(A[0], B[0])}.", [f"Build {a} and {b} with base 10 blocks.", "Compare the hundreds. Then compare the tens."], ["Write the 2 numbers in an H, T, O chart.", "Ring the first digits that are different."],
             svg=pvt2(a, b), ask="Which place do we look at first?", keep=[{"k": "pv", "cols": "H T O", "rows": [str(a), str(b)], "hl": ["H"]}, {"k": "pv", "cols": "H T O", "rows": [str(a), str(b)], "hl": ["T"]}, DONE]))


def split3(src, n, given, tier):
    """n in hundreds, tens and ones; given: the part numbers that are printed"""
    o, t, h = dg(n); parts = [h * 100, t * 10, o]; q = [p for p, g in zip(parts, given) if not g]
    whole = all(given)
    if whole: goal, a, st = "the whole", str(n), [f"The parts are {parts[0]}, {parts[1]} and {parts[2]}.", "Put the parts together, so add.", f"{parts[0]} + {parts[1]} + {parts[2]} = {n}. The whole is {n}."]
    else: goal, a, st = "the missing part", str(q[0]), [f"{n} has {h} hundreds, {t} tens and {o} ones.", f"{h} hundreds is {parts[0]}. {o} ones is {o}.", f"{t} tens is {q[0]}. The missing part is {q[0]}."]
    P3 = [str(p) if g else "?" for p, g in zip(parts, given)]
    return T(tier, P(src, "Put the parts together. Find the whole." if whole else f"Break apart {n}. Find the missing part.", a, [PWT(n, parts, None if whole else given.index(0)), PV(n), AC(n)], goal, st, "Hundreds, tens and ones are the parts of the number.",
             ["Hundreds, tens and ones are parts.", f"{h} hundreds, {t} tens, {o} ones.", f"The {'whole' if whole else 'missing part'} is {a}."], f"Adds the digits: {h} + {t} + {o} = {h + t + o}." if whole else f"Writes {t}, not {t * 10}: {t} is in the tens place.",
             [f"Build {n} with base 10 blocks.", "Put the hundreds, tens and ones in 3 groups."], ["Draw 1 big circle and 3 small circles.", "Write 1 part in each small circle."], svg=pwe(None if whole else n, [p if g else None for p, g in zip(parts, given)]), work="",
             ask="Is a part missing, or the whole?", keep=[{"k": "pv", "cols": "H T O", "rows": [str(n)]} if not whole else {"k": "bar", "rows": [{"parts": [[1, str(parts[0]), "g"], [1, str(parts[1]), "y"], [1, str(parts[2]), "r"]], "top": "?"}]}, {"k": "eq", "rows": [f"{parts[0]} + {P3[1]} + {parts[2]} = {'?' if whole else n}"]}, DONE]))


def more_less(src, n, k, more, pic, tier):
    r = n + k if more else n - k; w = "more" if more else "less"; pl = {1: "one", 10: "ten", 100: "hundred"}[k]; i = {1: 0, 10: 1, 100: 2}[k]; d, e = dg(n)[i], dg(r)[i]
    over = more and d == 9 or not more and d == 0
    st = [f"{k} {w} means {'add' if more else 'take away'} 1 {pl}.", (f"{d} tens and 1 more ten is 10 tens. That is 1 hundred and 0 tens." if over else f"{nm(d, PL[i])} becomes {nm(e, PL[i])}."), f"{k} {w} than {n} is {r}."]
    return T(tier, P(src, f"What is {k} {w} than {n}?", f"{r}", [B2(n, "+" if more else "−", k), NL(min(n, r) - k, max(n, r) + k, k, labels=[n, r], jumps=[[n, r, f"{'+' if more else '−'}{k}"]]), PV(r)], f"{k} {w} than {n}", st, "Only 1 place changes, but 10 tens make a new hundred." if over else f"Only the {PL[i]} digit changes.",
             [f"{k} {w}: {'add' if more else 'take away'} 1 {pl}.", "10 tens make 1 hundred." if over else f"The {PL[i]} digit changes.", f"{k} {w} is {r}."], f"Writes {str(n)[0]}10{n % 10}: does not make a new hundred." if over else f"Changes the wrong digit: {n - 10 if k == 100 else n - 100}.", [f"Build {n} with base 10 blocks.", f"{'Add' if more else 'Take away'} 1 {pl}."],
             ["Write the number in an H, T, O chart.", f"Point to the {PL[i]}."], svg=pic, work=fr(f"{k} {w}: " + "{B}"), ask="Which digit changes?", keep=[OWN, {"k": "pv", "cols": "H T O", "rows": [str(n)], "hl": ["OTH"[i]]}, {"k": "pv", "cols": "H T O", "rows": [["start", str(n)], [f"{k} {w}", str(r)]], "hl": ["OTH"[i]]}]))


# ------------------------------------------------------------ adding and subtracting
def col_words(op, a, b, end):
    """the written method, one step for each place"""
    A, B, r, out, c = dg(a), dg(b), a + b if op == "+" else a - b, [], 0
    for i in range(max(len(A), len(str(r)))):
        x, y = A[i] if i < len(A) else 0, B[i] if i < len(B) else None; one = lambda n: nm(n, PL[i])
        if op == "+":
            s = x + (y or 0) + c; e = f"{x}" + (f" + {y}" if y is not None else "") + (" + 1" if c else "")
            t = one(s) + " stay." if y is None and not c else f"{e} = {one(s)}."
            if s > 9 and i < 2: t += f" Write {s - 10}. Exchange 10 {PL[i]} for 1 {PL[i + 1][:-1]}."
            c = s > 9
        else:
            x -= c
            if y is None: t = f"{one(x)} {'is left' if x == 1 else 'are left'}." if c else f"{one(x)} {'stays' if x == 1 else 'stay'}."; c = 0
            elif x < y: t = f"{one(x)} {'is' if x == 1 else 'are'} not enough to take {y}. Exchange: {x + 10} − {y} = {x + 10 - y}."; c = 1
            else: t = f"{one(x)} − {one(y)} = {one(x - y)}."; c = 0
        out.append(t)
    out[-1] += f" {end}"
    return out


def add(src, a, b, tier, story=None, what=None, unit="", end=None):
    s = a + b; w = what or f"{a} + {b}"; u = f" {unit}" if unit else ""; ex = "Exchange" in " ".join(col_words("+", a, b, "")); n = len(str(s))
    st = ([f"The 2 groups go together, so add: {a} + {b}."] if story else []) + col_words("+", a, b, end or f"The answer is {s}.")
    return T(tier, P(src, story or f"Add {a} + {b}.", f"{s}{u}", [COL("+", a, b), B2(a, "+", b), BAR([a, b], "?", answer=s) if story else PV(s)], w, st, "10 in a column make 1 in the next column." if ex else "Every column makes 9 or less, so we do not exchange.",
             ["Put together, so add." if story else "Add the ones first.", "10 ones or tens? Exchange." if ex else "Then the tens and the hundreds." if n > 2 else "Then add the tens.", f"The total is {s}{u}."], "Forgets to add the exchanged 1." if ex else f"Writes {b} under the wrong places." if len(str(b)) < len(str(a)) else "Starts with the hundreds and mixes up the columns.",
             [f"Build {a} and {b} with base 10 blocks.", "Put the ones together. Exchange 10 for 1." if ex else "Put the ones together. Then the tens.", f"Count the blocks: {s}."], [f"Write the numbers in the {'H, T, O' if n > 2 else 'T, O'} chart.", "Add each column. Start with the ones."],
             svg=bm("?", [a, b], W=440, h=62) if story else colm(str(a), str(b), "+", n=n), work=fr("{B} " + unit) if story else "", keep=[bar_p([(a, a), (b, b)], "?")] + col_pics("+", a, b) if story else col_pics("+", a, b), ask="Do we put together or take away?" if story else "Which column do we add first?"))


def sub(src, a, b, tier, story=None, what=None, unit="", end=None, pic=None):
    r = a - b; u = f" {unit}" if unit else ""; ex = "Exchange" in " ".join(col_words("−", a, b, "")); n = len(str(a))
    st = ([f"Some go away, so subtract: {a} − {b}."] if story else []) + col_words("−", a, b, end or f"The answer is {r}.")
    return T(tier, P(src, story or f"Subtract {a} − {b}.", f"{r}{u}", [COL("-", a, b), B2(a, "−", b), NL(0, a, None, labels=[0, b, a], jumps=[[b, a, f"+{r}"]])], what or f"{a} − {b}", st, "When the top digit is too small, exchange 1 from the next column." if ex else "Every top digit is big enough, so we do not exchange.",
             ["Some go away, so subtract." if story else "Start with the ones.", "Not enough? Exchange." if ex else "Every top digit is enough.", f"The answer is {r}{u}."], "Takes the small digit from the big digit in each column." if ex else f"Adds: {a} + {b} = {a + b}.",
             [f"Build {a} with base 10 blocks.", "Exchange 1 ten for 10 ones, or 1 hundred for 10 tens." if ex else "Start with the ones.", f"Take away {b}. Count what is left: {r}."], [f"Write {a} above {b} in the {'H, T, O' if n > 2 else 'T, O'} chart.", "Exchange when the top digit is too small." if ex else "Subtract each column."],
             svg=bm(a, [b, "?"], W=440, h=62) if story else pic or colm(str(a), str(b), "−", n=n), work=fr("{B} " + unit) if story else "" if not pic else fr(f"{a} − {b} = " + "{B}"), keep=[bar_p([(b, b), (r, "?")], a)] + col_pics("-", a, b) if story else col_pics("-", a, b), ask="Do we put together or take away?" if story else "Are there enough ones?"))


def fast(src, a, b, way, tier):
    """a fact within 20 by a fast way: make 10, or a double and 1 more"""
    s = a + b
    if way == "ten":
        k = 10 - a; m = b - k; pr = f"{a} + {b}: make 10 first."; w = fr(f"{a} + {k} + " + "{B} = {B}"); A = f"{a} + {k} + {m} = {s}"
        st = [f"{a} needs {k} more to make 10.", f"Break apart {b}: {k} and {m}.", f"10 and {m} more is {s}. {a} + {b} = {s}."]; say = [f"{a} and {k} make 10.", f"{m} more to add."]; why = "10 is an easy number to add to."; wr = f"Adds all of {b} to 10: 10 + {b} = {10 + b}."; J = [[a, 10, f"+{k}"], [10, s, f"+{m}"]]
        kp = [with_eq(OWN, f"{a} + {k} = 10"), with_eq(OWN, f"{b} = {k} + {m}"), with_eq(OWN, f"10 + {m} = [{s}]")]
    else:
        lo = min(a, b); pr = f"{a} + {b}: use a double."; w = fr(f"{lo} + {lo} + " + "{B} = {B}"); A = f"{lo} + {lo} + 1 = {s}"
        st = [f"{a} and {b} are neighbors. Use double {lo}.", f"{lo} + {lo} = {2 * lo}.", f"1 more than {2 * lo} is {s}. {a} + {b} = {s}."]; say = [f"Double {lo} is {2 * lo}.", "Then 1 more."]; why = "A double is easy to remember. A near double is 1 more."; wr = f"Stops at the double: {lo} + {lo} = {2 * lo}."; J = [[0, lo, f"+{lo}"], [lo, 2 * lo, f"+{lo}"], [2 * lo, s, "+1"]]
        kp = [OWN, with_eq(OWN, f"{lo} + {lo} = {2 * lo}"), with_eq(OWN, f"{2 * lo} + 1 = [{s}]")]
    return T(tier, P(src, pr, A, [TF(a, b), NL(0, 20, 1, labels="all", jumps=J), PWT(s, [a, b])], f"{a} + {b}", st, why, say + [f"{a} + {b} is {s}."], wr, [f"Put {a} red counters and {b} yellow counters in 2 ten frames.", "Move 1 yellow counter at a time to make 10." if way == "ten" else "Match the counters in pairs. 1 is left."],
             ["Draw 2 ten frames.", "Fill the first frame." if way == "ten" else f"Ring the double: {min(a, b)} and {min(a, b)}."], svg=two_frames(a, b, cell=46) if way == "ten" else dbl(a, b), work=w, ask="How can we add fast?", keep=kp))


def sorted_counters(h, t, o, r=25, d=62):
    """place value counters: the hundreds in the first row, the tens and the ones in the second"""
    from defs._yb03 import counter
    b = "".join(counter(4 + r + i * d, 4 + r, r, "h") for i in range(h)) + "".join(counter(4 + r + i * d + (22 if i >= t else 0), 78 + r, r, "t" if i < t else "o") for i in range(t + o))
    return svg._svg(8 + 2 * r + (max(h, t + o) - 1) * d + 22, 86 + 2 * r, b)


def dbl(a, b):
    from defs._yb33 import nd_rows
    return nd_rows(a, b, r=20, gap=50, ring=False)


# ------------------------------------------------------------ word problems with bars
def more_than(src, n1, a, n2, b, prompt, unit, tier):
    r = a - b
    return T(tier, P(src, prompt, f"{r} {unit}", [CMPB(n1, a, n2, b), COL("-", a, b), NL(b, a, None, labels=[b, a], jumps=[[b, a, f"+{r}"]])], f"how many more {unit} {n1} has", [f"Compare the 2 bars. {n1} has more.", f"Find the difference, so subtract: {a} − {b}.", f"{a} − {b} = {r}. {n1} has {r} more {unit}."],
             "How many more is the difference between the 2 bars.", ["Compare the 2 bars.", "Find the difference, so subtract.", f"{n1} has {r} more {unit}."], f"Adds: {a} + {b} = {a + b}.", [f"Make 1 train of {a} cubes and 1 train of {b} cubes.", "Count the extra cubes."], ["Draw 2 bars from the same start.", "Put a ? on the extra part."],
             svg=bcmp(n2, b, n1, a, diff="?", W=440, h=56), work=fr("{B} " + unit), ask="Do we put together or compare?", keep=[OWN, OWN, bar_p([(b, b), (r, r)], a)]))


# ------------------------------------------------------------ equal groups
def rows_of(src, r, c, pic, thing, tier, prompt=None):
    t = r * c; add_ = " + ".join([str(c)] * r)
    return T(tier, P(src, prompt or f"How many {thing} are there?", f"{r} rows of {c}; {t} in all", [AR(r, c), EG(r, c), NL(0, t, c, labels="all", jumps=[[c * i, c * i + c, f"+{c}"] for i in range(r)])], f"how many {thing} there are in all", [f"Count the rows: {r}.", f"Count 1 row: {c}. Every row has {c}.", f"{add_} = {t}. There are {t} in all."],
             "The rows are equal, so we can add the same number.", [f"{r} rows of {c}.", f"Count in {c}s.", f"There are {t} in all."], f"Adds the 2 numbers: {r} + {c} = {r + c}.", [f"Make {r} rows of {c} counters.", f"Count in {c}s: {t}."], [f"Draw {r} rows of {c} dots.", "Ring each row."], svg=pic, work=fr("{B} rows of {B}") + fr("{B} in all"),
             ask="Are the rows equal?", keep=K(3, f"{add_} = [{t}]")))


# ------------------------------------------------------------ money
def money(src, notes, coins, tier):
    q, d = sum(notes), sum(coins); up = [sum(coins[:i + 1]) for i in range(len(coins))]
    return T(tier, P(src, "Count the money.", f"{q} riyals and {d} dirhams", [CN(notes, coins), TBL(["Money", "How much"], [["notes", f"{q} riyals@1"], ["coins", f"{d} dirhams@2"], ["total", f"{q} riyals and {d} dirhams@3"]], [0, 1, 2], [f"Add the notes: {' + '.join(map(str, notes))} = |{q}| riyals.", f"Add the coins: {' + '.join(map(str, coins))} = |{d}| dirhams.", f"The total is [{q} riyals and {d} dirhams]."], "Notes are riyals. Coins are dirhams.", f"{q} riyals and {d} dirhams."),
             SORTM(notes, coins, q, d)], "how much money there is", [f"Count the notes: {' + '.join(map(str, notes))} = {q} riyals.", f"Count the coins. Start with the greatest: {', '.join(map(str, up))}.", f"There are {q} riyals and {d} dirhams."],
             "Notes are riyals. Coins are dirhams.", ["Count the notes first.", "Then count on with the coins.", f"{q} riyals and {d} dirhams."], f"Adds notes and coins together: {q} + {d} = {q + d}.", ["Use play money.", "Put the notes in 1 group and the coins in 1 group."], ["Write the value under each note and coin.", "Add the dirhams. Then add the riyals."],
             svg=M(notes, coins), work=fr("{S} riyals and {S} dirhams"), ask="Which ones are riyals?", keep=K(3, f"[{q}] riyals and [{d}] dirhams")))


def SORTM(notes, coins, q, d):
    it = [(f"{v} {'riyal' if v == 1 else 'riyals'}", 0, "It is a note") for v in notes] + [(f"{v} dh", 1, "It is a coin") for v in coins]
    return {"k": "sorter", "items": [x[0] for x in it], "groups": ["notes: riyals", "coins: dirhams"], "answers": [x[1] for x in it], "work": {"do": "boxes", "items": [list(x) for x in it], "boxes": ["notes: riyals", "coins: dirhams"], "ask": "Is it a [note] or a [coin]?",
            "fin": f"Add each box: [{q} riyals and {d} dirhams].", "why": "Notes are riyals. Coins are dirhams.", "echo": f"{q} riyals and {d} dirhams.", "eq": ["Total:", f"{q} riyals and {d} dirhams"]}}


def dirhams(src, coins, tier):
    coins = sorted(coins, reverse=True); d = sum(coins); up = [sum(coins[:i + 1]) for i in range(len(coins))]
    return T(tier, P(src, "How much money is there?", f"{d} dirhams", [CN((), coins), NL(0, d, None, labels=[0] + up, jumps=[[u - c, u, f"+{c}"] for u, c in zip(up, coins)]), BAR(coins, "?", answer=d)], "how much money there is", [f"Start with the greatest coin: {coins[0]}.", f"Count on: {', '.join(map(str, up[1:]))}.", f"There are {d} dirhams."],
             "The number on the coin is its value.", [f"Start with {coins[0]}.", "Count on with each coin.", f"There are {d} dirhams."], f"Counts the coins: {len(coins)} dirhams.", ["Use play coins.", "Put them in order. Start with the greatest."], ["Write the value under each coin.", "Draw a jump for each coin."], svg=C(*coins), work=fr("{B} dirhams"), ask="Which coin do we count first?", keep=K(3, f"{' + '.join(map(str, coins))} = [{d}]")))


# ------------------------------------------------------------ time
def time5(src, h, m, tier):
    """the time to 5 minutes, in words"""
    past = m <= 30; k = m if past else 60 - m; H = h if past else h % 12 + 1; w = "past" if past else "to"; cl = lambda lab, on: {"k": "clock", "times": [f"{h}:{m:02d}"], "names": [lab], "shade": on}; on = [0, m] if past else [m, 60]
    return T(tier, P(src, "What time is it?", f"{k} minutes {w} {H}", [CLK(f"{h}:{m:02d}"), SORT2([[f"{k}", 0, f"The long hand shows {k} minutes {w}"], [f"{H}", 1, f"The short hand is {'just past' if past else 'nearly at'} {H}"]], [f"minutes {w}", "hour"], f"{k} minutes {w} {H}"),
             TBL(["Hand", "What it shows"], [["long hand", f"{k} minutes {w}@1"], ["short hand", (f"just past {H}" if past else f"nearly {H}") + "@2"], ["time", f"{k} minutes {w} {H}@3"]], [0, 1, 2], [f"Count in 5s {'from 12 to the long hand' if past else 'from the long hand to 12'}: |{k}|. We say {w}.", f"The short hand is {'just past' if past else 'nearly at'} |{H}|.", f"The time is [{k} minutes {w} {H}]."], "The long hand shows minutes. The short hand shows hours.", f"{k} minutes {w} {H}.")],
             "the time on the clock", [f"The short hand is {'just past' if past else 'nearly at'} {H}.", f"Count in 5s {'from 12 to the long hand' if past else 'from the long hand up to 12'}: {k}.", f"The time is {k} minutes {w} {H}."], "Each number on the clock is 5 minutes for the long hand.", ["Short hand: the hour.", "Long hand: count in 5s.", f"{k} minutes {w} {H}."], f"Writes {m // 5} minutes: reads the number, not the minutes.",
             [f"Set a clock to {h} o’clock.", f"Move the long hand. Count in 5s to {m}."], ["Draw a clock.", "Write 5, 10, 15 ... outside the numbers."], svg=clock(h, m, r=120), work=fr("{B} minutes " + w + " {B}"), ask="Is the long hand on the past side or the to side?", keep=[OWN, cl(f"{k} minutes", on), cl(f"{k} minutes {w} {H}", on)]))


def digital(src, h, m, tier):
    t = f"{h}:{m:02d}"
    return T(tier, P(src, "Write the time on the digital clock.", t, [CLK(t), TBL(["Hand", "Number"], [["short hand: hour", f"{h}@1"], ["long hand: minutes", f"{m:02d}@2"], ["digital clock", f"{t}@3"]], [0, 1, 2], [f"The short hand is just past {h}. The hour is |{h}|.", f"Count in 5s from 12 to the long hand: |{m}| minutes.", f"Hour first, then minutes: [{t}]."], "The hour comes first on a digital clock.", f"The time is {t}."), SORT2([[f"{h}", 0, f"The short hand is just past {h}"], [f"{m:02d}", 1, f"The long hand shows {m} minutes"]], ["hour", "minutes"], t)],
             "the time on the clock", [f"The short hand is just past {h}. The hour is {h}.", f"Count in 5s to the long hand: {m} minutes.", f"Write the hour first, then the minutes: {t}."], "A digital clock shows the hour, then the minutes.", ["The hour comes first.", "Then the minutes.", f"The time is {t}."], f"Writes {m // 5}:{h:02d}: mixes up the hands.", [f"Set a clock to {h} o’clock.", f"Move the long hand to {m} minutes. Count in 5s."], ["Draw a box for the hour and a box for the minutes.", "Put : between them."],
             svg=clock(h, m, r=120), work=fr("{B} : {B}"), ask="Which hand shows the hour?", keep=[OWN, {"k": "clock", "times": [t], "names": [f"{m} minutes"], "shade": [0, m]}, {"k": "clock", "times": [t], "names": [t], "shade": [0, m]}]))


# ------------------------------------------------------------ shapes
def sides(src, kind, tool, n, names, wrong_n, pts, tier):
    name = names[1]
    return T(tier, P(src, "Count the sides. Circle the name.", f"{n} sides; {name}", [SH(tool, show=("sides", "vertices")), GEO(6, pts), TBL(["Check", "This shape"], [["straight sides", f"{n}@1"], ["corners", f"{n}@2"], ["name", f"{name}@3"]], [0, 1, 2], [f"Count the sides: |{n}|.", f"Count the corners: |{n}|.", f"A shape with {n} sides is a [{name}]."], "The number of sides gives the name.", f"{n} sides: {name}.")],
             "the number of sides and the name", [f"Put a dot on 1 side. Count all the way around: {n}.", f"A shape with {n} straight sides is a {name}.", f"It has {n} sides. It is a {name}."], "The number of sides gives the name. The sides can be long or short.", ["Count the sides.", "The number gives the name.", f"{n} sides make a {name}."], f"Says {wrong_n}: does not count the sides.", [f"Make the shape with {n} sticks.", "Count the sticks."], ["Put a dot on each side as you count.", "Write the number inside."],
             svg=pshape(kind, 110), work=fr("{B} sides") + choices(sorted(names)), ask="Where do you start to count?", keep=[OWN, OWN, with_eq(OWN, f"[{n}] sides: {name}")]))


def which_sides(src, kinds, tools, ns, want, tier):
    ok = [l for l, n in zip("ABCD", ns) if n == want]; A = " and ".join(ok)
    return T(tier, P(src, f"Circle all the shapes with {want} sides.", A, [SH(*tools), TBL(["Shape", "Sides", f"{want} sides?"], [[l, f"{n}@{i}", ("yes" if n == want else "no") + f"@{i}"] for i, (l, n) in enumerate(zip("ABCD", ns), 1)], [0, 1, 2, 3], [f"Shape {l} has |{n} sides|. " + (f"Circle [{A}]." if i == 3 else "Yes." if n == want else "No.") for i, (l, n) in enumerate(zip("ABCD", ns))], "Count every side 1 time.", f"{A} have {want} sides."),
             {"k": "sorter", "items": list("ABCD"), "groups": [f"{want} sides", f"not {want} sides"], "answers": [0 if n == want else 1 for n in ns], "work": {"do": "boxes", "items": [[l, 0 if n == want else 1, f"{l} has {n} sides"] for l, n in zip("ABCD", ns)], "boxes": [f"{want} sides", f"not {want} sides"], "ask": "Count the sides of the shape.", "fin": f"Circle [{A}].", "why": "The sides can be long or short.", "echo": f"{A} have {want} sides.", "eq": ["Circle:", A]}}],
             f"all the shapes with {want} sides", ["Count the sides of each shape.", ", ".join(f"{l} has {n}" for l, n in zip("ABCD", ns)) + ".", f"{A} have {want} sides. Circle {A}."], "Shapes with the same number of sides can look different.", ["Count the sides of each shape.", "They can look different.", f"{A} have {want} sides."], f"Circles only {ok[0]}: the other one looks different.", ["Make each shape with sticks.", "Count the sticks."], ["Put a dot on each side as you count.", "Write the number in the shape."],
             svg=low(shape_row(kinds, s=82, gap=34)), work=fr(picks("A", "B", "C", "D")), ask="How many sides does each shape have?", keep=[OWN, OWN, DONE]))


picks = lambda *w: " ".join(f'<span class="pick">{x}</span>' for x in w)


# ------------------------------------------------------------ data and length
def chart_more(src, title, cats, vals, step, top, ylab, i, j, prompt, tier):
    a, b = vals[i], vals[j]; r = a - b
    return T(tier, P(src, prompt, f"{a} − {b} = {r} more", [CHART(cats, vals, step, top, ylab), CMPB(cats[i], a, cats[j], b), NL(0, top, step, labels="all", jumps=[[a, b, f"−{r}"]])], f"how many more chose {cats[i]}", [f"Read the bar for {cats[i]}: {a}.", f"Read the bar for {cats[j]}: {b}.", f"Find the difference: {a} − {b} = {r}. That is {r} more."],
             "How many more is the difference between the 2 bars.", ["Read the 2 bars.", "Find the difference.", f"That is {r} more."], f"Adds the 2 bars: {a} + {b} = {a + b}.", ["Build the 2 bars with cubes.", "Put them side by side. Count the extra cubes."], ["Write the number on top of each bar.", "Subtract."], svg=bar_chart(cats, vals, step, top, title=title, ylab=ylab, w=520, h=300, fs=24), work=fr("{B} − {B} = {B}"), ask="Do we read 1 bar or 2 bars?", keep=K(3, f"{a} − {b} = [{r}]", 270)))


def chart_read(src, title, cats, vals, step, top, ylab, i, prompt, unit, tier):
    v = vals[i]; lo, hi = v - step // 2, v + step // 2
    return T(tier, P(src, prompt, f"{v} {unit}", [CHART(cats, vals, step, top, ylab), NL(lo - step, hi + step, 1, labels=[lo - step, lo, hi, hi + step], marks=[v]), {"k": "tally", "cats": cats, "counts": vals}], f"the number for {cats[i]}", [f"The scale goes up in {step}s.", f"Find the bar for {cats[i]}. The top is halfway between {lo} and {hi}.", f"Halfway between {lo} and {hi} is {v}. That is {v} {unit}."],
             "The top of the bar shows the number.", [f"The scale goes up in {step}s.", f"It is between {lo} and {hi}.", f"The bar shows {v} {unit}."], f"Reads {hi}: does not look between the lines.", ["Put a ruler on the top of the bar.", "Follow it to the scale."], [f"Write {v} on the scale between {lo} and {hi}.", "Put a ruler on the top of the bar."], svg=bar_chart(cats, vals, step, top, title=title, ylab=ylab, w=520, h=300, fs=24), work=fr("{B} " + unit), ask="What does the scale go up in?", keep=K(3, f"[{v}] {unit}", 270)))


# ------------------------------------------------------------ the days
def d1():
    H, A, S, R = "Hundreds, tens and ones", "Add two numbers (across a 10)", "Recognize and describe 2D shapes", "Riyals and dirhams"
    return [shown(H, 351, pv3(3, 5, 1), "Fewer: cover the ones first. Read 3 hundreds and 5 tens. Then add 1 one."),
            add(A, 347, 235, "Fewer: add the ones first, 7 + 5 = 12. Stop and check the exchange."),
            sides(S, "pent_irr", "pentagon", 5, ("triangle", "pentagon", "hexagon"), "hexagon", [[1, 0], [4, 0], [5, 3], [2, 5], [0, 3]], "Point: put 1 finger on the first side. Count around to that finger."),
            money(R, [5, 1], [25, 10], "Fewer: count only the notes first. Then count only the coins."),
            which_sides(S, ["triangle", "square", "pentagon", "quad"], ["triangle", "square", "pentagon", "trapezoid"], [3, 4, 5, 4], 4, "Fewer: cover C and D. Count the sides of A and B first."),
            money(R, [1, 1, 1], [50, 5, 1], "Partly done: write 3 riyals. Students count only the coins."),
            shown(H, 517, sorted_counters(5, 1, 7), "Give the first step: the 100 counters make 500. Students count on.", prompt="What number do the counters show?", wrong="Counts all the counters: 13.", first="Find the hundreds counters. Count them: 5."),
            add(A, 159, 126, "Smaller: do 9 + 6 first. Then do 59 + 26.", story="A farm has 159 sheep and 126 goats. How many animals are there in all?", what="how many animals there are in all", unit="animals", end="There are 285 animals.")]


def d2():
    N, S2, T5, S = "Compare numbers to 1,000", "Subtract two 2-digit numbers (across a 10)", "Tell the time to 5 minutes", "Recognize and describe 3D shapes"
    def faces(kind, tool, n, name, opts, col, words, wr, tier): return T(tier, P(S, "How many flat faces? Circle the name.", f"{n} flat faces; {name}", [S3(tool), TBL(["Check", "This shape"], [["flat faces", f"{n}@1"], ["can it roll?", words[0] + "@2"], ["name", name + "@3"]], [0, 1, 2], [f"Count the flat faces: |{n}|.", words[1], f"It is a [{name}]."], "A flat face can lie on the table.", f"{n} flat faces: {name}."), {"k": "sorter", "items": opts, "groups": [f"{n} flat faces", f"not {n} flat faces"], "answers": [0 if o == name else 1 for o in opts], "work": {"do": "boxes", "items": [[o, 0 if o == name else 1, w] for o, w in zip(opts, words[2])], "boxes": [f"{n} flat faces", f"not {n} flat faces"], "ask": "Count the flat faces.", "fin": f"The shape has {n} flat faces: [{name}].", "why": "A flat face can lie on the table.", "echo": f"{n} flat faces: {name}.", "eq": ["Name:", f"{n} flat faces, {name}"]}}],
        "the number of flat faces and the name", ["A flat face can lie on the table.", f"Count the flat faces, also the ones we cannot see: {n}.", f"It has {n} flat faces. It is a {name}."], "The faces help us name a solid shape.", ["Count the flat faces.", "Some are at the back.", f"{n} flat faces: a {name}."], wr, ["Hold the solid shape.", "Put a sticker on each flat face. Count the stickers."], ["Draw each flat face.", "Count your drawings."], svg=solid(kind, 170, col), work=fr("{B} flat faces") + choices(opts), ask="Which faces can we not see?", keep=[OWN, OWN, with_eq(OWN, f"[{n}] flat faces: {name}")]))
    return [compare(N, 375, 357, "Choice of 2: 7 tens or 5 tens? Which is more?"),
            sub(S2, 53, 28, "Give the first step: exchange 1 ten. Now it is 4 tens and 13 ones."),
            time5(T5, 7, 20, "Pattern first: count in 5s with a finger on 1, 2, 3, 4."),
            faces("cuboid", "cuboid", 6, "rectangular prism", ["cone", "cylinder", "rectangular prism"], "orange", ("no", "All the faces are flat. It |cannot roll|.", ["A cone has 1 flat face", "A cylinder has 2 flat faces", "It has 6 flat faces"]), "Counts only the 3 faces it can see.", "Act it out: turn a box in your hands. Touch the top, the bottom and 4 sides."),
            time5(T5, 3, 35, "Give the first step: the next hour is 4. Students count from the long hand to 12."),
            faces("cylinder", "cylinder", 2, "cylinder", ["cone", "cylinder", "sphere"], "yellow", ("yes", "It has a curved side. It |can roll|.", ["A cone has 1 flat face", "It has 2 flat faces", "A sphere has 0 flat faces"]), "Counts only the top: 1 flat face.", "Point: touch the top of a can. Touch the bottom. Count 1, 2."),
            compare(N, 519, 591, "Pair it: 1 student builds 519, 1 student builds 591. Compare the tens."),
            sub(S2, 91, 47, "Smaller: 91 − 40 first. Then take away 7 more.", story="Sara has 91 stickers. She gives 47 to a friend. How many stickers does she have left?", what="how many stickers are left", unit="stickers", end="44 stickers are left.")]


def d3():
    B, F, I, L = "Break apart numbers to 1,000", "Add within 20: pick a fast way", "Interpret bar charts", "Compare lengths"
    def longer(items, prompt, ask, tier):
        (n1, a), (n2, b) = items; r = a - b
        return T(tier, P(L, prompt, f"{a} − {b} = {r} cm", [TBL(["Thing", "Length"], [[n1, f"{a} cm@1"], [n2, f"{b} cm@2"], ["difference", f"{r} cm@3"]], [0, 1, 2], [f"Read the ruler: the {n1} is |{a} cm|.", f"The {n2} is |{b} cm|.", f"{a} − {b} = {r}. It is [{r} cm] longer."], "Both things start at 0.", f"It is {r} cm longer."), CMPB(n1, a, n2, b), NL(0, 15, 1, labels="all", jumps=[[b, a, f"+{r}"]])], f"how much longer the {n1} is", [f"Read the ruler. The {n1} is {a} cm long.", f"The {n2} is {b} cm long.", f"Find the difference: {a} − {b} = {r}. It is {r} cm longer."],
                 "Start both things at 0. Then read where each one ends.", ["Read the 2 lengths.", "Find the difference.", f"It is {r} cm longer."], f"Writes {a}: reads only the longer one.", [f"Put a {a} cm strip and a {b} cm strip side by side.", "Count the extra cm."], ["Draw 2 lines from the same start.", "Mark the extra part."], svg=NC(measure_set([("A", n1, a), ("B", n2, b)], "cm", n=max(a, b) + 1, ppu=44)), work=fr("{B} − {B} = {B} cm"), ask=ask, keep=K(3, f"{a} − {b} = [{r}] cm")))
    return [split3(B, 573, (1, 0, 1), "Choice of 2: 7 or 70? The 7 is in the tens place."),
            fast(F, 9, 6, "ten", "Give the first step: move 1 yellow counter to the red frame."),
            chart_more(I, "Our favorite sport", ["soccer", "tennis", "running"], [9, 5, 7], 1, 10, "children", 0, 1, "How many more children chose soccer than tennis?", "Give the first step: soccer is 9, tennis is 5. Students subtract."),
            longer([("pencil", 11), ("eraser", 4)], "How much longer is the pencil than the eraser?", "Do both things start at 0?", "Point: put a finger at 4 and a finger at 11. Count the jumps."),
            fast(F, 7, 6, "dbl", "Prerequisite first: 6 + 6 = 12. Then add 1 more."),
            chart_read(I, "Books we read", ["Noor", "Ali", "Huda"], [7, 10, 4], 2, 12, "books", 0, "The scale goes up in 2s. How many books did Noor read?", "books", "Choice of 2: 7 or 8? The bar stops between 6 and 8."),
            longer([("marker", 13), ("crayon", 8)], "How much longer is the marker than the crayon?", "What do we read first?", "Partly done: write 13 − 8. Students count on from 8 to 13."),
            split3(B, 391, (1, 1, 1), "Smaller: put 90 and 1 together first. Then add 300.")]


def d4():
    F, S, A, D = "Find 1, 10 or 100 more or less", "Subtract two numbers (across a 10)", "Make arrays", "Count money - dirhams"
    return [more_less(F, 395, 10, True, hto_chart(3, 9, 5, cw=140, ch=150, r=16), "Pattern first: count in 10s: 375, 385, 395. What comes next?"),
            sub(S, 573, 247, "Give the first step: exchange 1 ten. Now it is 6 tens and 13 ones."),
            rows_of(A, 3, 5, arr(3, 5, r=20, gap=54), "counters", "Fewer: cover 2 rows. Count 1 row. Then uncover 1 row at a time."),
            dirhams(D, [25, 10, 10, 5, 1], "Fewer: start with 25 and 10 only. Then add 1 coin at a time."),
            rows_of(A, 5, 4, objarr(5, 4, "apple", s=44, gap=12), "apples", "Pattern first: count in 4s: 4, 8, 12, 16, 20."),
            dirhams(D, [50, 10, 10, 5], "Give the first step: say 50. Students count on in 10s."),
            more_less(F, 713, 100, False, B10(7, 1, 3, s=8), "Act it out: take 1 hundred block away. Count what is left."),
            sub(S, 351, 126, "Smaller: do 51 − 26 first. Then the hundreds.", story="A shop has 351 dates. It sells 126 dates. How many dates are left?", what="how many dates are left", unit="dates", end="225 dates are left.")]


def d5():
    R, A, D, W = "Represent numbers to 1,000", "Add two numbers (across a 100)", "Read time on a digital clock", "Solve one-step word problems using bar models"
    return [shown(R, 325, B10(3, 2, 5, s=11), "Fewer: count only the big squares first: 100, 200, 300."),
            add(A, 573, 264, "Give the first step: 3 + 4 = 7 ones. Students do the tens."),
            digital(D, 9, 25, "Pattern first: count in 5s with a finger on 1, 2, 3, 4, 5."),
            add(W, 35, 27, "Smaller: 5 + 7 first. Then 30 + 20.", story="Omar has 35 cards. He gets 27 more. How many cards does he have now?", what="how many cards Omar has now", unit="cards", end="Omar has 62 cards."),
            digital(D, 5, 10, "Give the first step: the hour is 5. Students count the minutes."),
            more_than(W, "Noor", 73, "Ali", 48, "Noor has 73 beads. Ali has 48 beads. How many more beads does Noor have?", "beads", "Smaller: Noor has 7 beads and Ali has 4. How many more?"),
            shown(R, 503, mixed(5, 0, 3), "Say it first: 5 boxes of 100 and 3 more. No boxes of 10.", prompt="A box has 100 pencils. How many pencils are there?", unit="pencils", wrong="Writes 53: forgets the 0 tens.", what="how many pencils there are", first="Count the boxes of 100: 5."),
            add(A, 391, 254, "Fewer: add the ones and the tens first. Then stop and check.", story="A class has 391 red blocks and 254 blue blocks. How many blocks are there in all?", what="how many blocks there are in all", unit="blocks", end="There are 645 blocks.")]

# ------------------------------------------------------------ days 6 to 9
def tb(head, rows, say, why, echo):
    """TBL with 1 new row in each step"""
    return TBL(head, rows, list(range(len(rows))), say, why, echo)


def SB(items, boxes, ask, ans, why, echo, eq="Answer:"):
    """cards that go in boxes. items: [words, number of the box, the reason]"""
    return {"k": "sorter", "items": [x[0] for x in items], "groups": boxes, "answers": [x[1] for x in items], "work": {"do": "boxes", "items": [list(x) for x in items], "boxes": boxes, "ask": ask, "fin": f"The answer is [{ans}].", "why": why, "echo": echo, "eq": [eq, ans]}}


def hto_empty(d=54):
    """an H, T, O chart with 1 empty box in each column"""
    b = ""
    for i, (t, c) in enumerate(zip("HTO", ("#d6ecd0", "#fdeebd", "#f8cfca"))):
        x = 4 + i * 100
        b += f'<rect data-cell="0" x="{x}" y="4" width="100" height="40" fill="{c}" stroke="#222" stroke-width="2"/><text x="{x + 50}" y="33" font-family="Andika, sans-serif" font-size="26" font-weight="700" text-anchor="middle">{t}</text><rect data-cell="0" x="{x}" y="44" width="100" height="90" fill="#fefefe" stroke="#222" stroke-width="2"/><rect x="{x + 18}" y="57" width="64" height="64" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
    return svg._svg(308, 138, b).replace("<svg ", '<svg data-write="1" ', 1)


def trackp(vals, w=84, h=74):
    """numbers in a row; None: an empty box"""
    b = "".join(f'<rect{"" if v is None else NCELL} x="{4 + i * (w + 8)}" y="4" width="{w}" height="{h}" rx="6" fill="{"white" if v is None else "#dcebfa"}" stroke="#222" stroke-width="2.2"/>' + ("" if v is None else f'<text x="{4 + i * (w + 8) + w / 2}" y="{4 + h / 2 + 11}" font-family="Andika, sans-serif" font-size="32" font-weight="700" text-anchor="middle">{v}</text>') for i, v in enumerate(vals))
    return svg._svg(len(vals) * (w + 8), h + 8, b).replace("<svg ", '<svg data-write="1" ', 1)


NCELL = ' data-cell="0"'
CARDS = lambda *w, now=(): {"k": "cards", "items": [str(x) for x in w], **({"now": list(now)} if now else {})}


def order(src, nums, down, s1, s2, tier, wrong):
    from defs.g2_order_numbers_to_1000 import chart
    A = sorted(nums, reverse=down); a = ", ".join(map(str, A)); w = "greatest to smallest" if down else "smallest to greatest"; lo, hi = min(nums) // 100 * 100, max(nums) // 100 * 100 + 100
    return T(tier, P(src, f"Order the numbers from {w}.", a, [NL(lo, hi, 100, labels="all", marks=A), tb(["Order", "Number"], [["first", f"{A[0]}@1"], ["next", f"{A[1]}@2"], ["last", f"{A[2]}@3"]], [f"The {w.split()[0]} number is |{A[0]}|.", f"Next is |{A[1]}|.", f"Last is {A[2]}: [{a}]."], "Compare the hundreds first. Then compare the tens.", f"{a}."),
             SB([[str(x), i, f"It has {x // 100} hundreds and {x // 10 % 10} tens"] for i, x in enumerate(A)], ["first", "next", "last"], f"Which number is the [{w.split()[0]}]?", a, "Compare the hundreds first. Then compare the tens.", f"{a}.", "Order:")],
             f"the order from {w}", [s1, s2, f"From {w}: {a}."], "Compare the hundreds first. When they are the same, compare the tens.", ["Compare the hundreds first.", "The same? Compare the tens.", f"{a}."], wrong,
             ["Build each number with place value counters.", "Compare the hundreds. Then compare the tens."], ["Write the numbers in an H, T, O chart, 1 under the other.", "Ring the digits you compare."], svg=NC(chart(*nums)), work=fr("{B}, {B}, {B}"), ask="Which place do we look at first?",
             keep=[{"k": "pv", "cols": "H T O", "rows": [str(x) for x in nums], "hl": ["H"]}, {"k": "pv", "cols": "H T O", "rows": [str(x) for x in nums], "hl": ["T"]}, CARDS(*A)]))


def think_add(src, w, p, tier, story=None, unit="", what=None):
    """w - p with the add fact p + ? = w"""
    q = w - p; u = f" {unit}" if unit else ""; k = 10 - p
    return T(tier, P(src, story or "Think of the add fact. Then subtract.", f"{q}{u}" if story else f"{p} + {q} = {w}; {w} − {p} = {q}", [PWT(w, [p, q], 1), NL(0, 20, 1, labels="all", jumps=[[p, 10, f"+{k}"], [10, w, f"+{w - 10}"]]), {"k": "factfamily", "whole": w, "parts": [p, q]}], what or f"{w} − {p}",
             [f"The whole is {w}. One part is {p}.", f"{p} plus what makes {w}? {p} + {q} = {w}.", f"So {w} − {p} = {q}." + (f" {q} {unit} are left." if story else "")], "Adding and subtracting use the same whole and the same 2 parts.", [f"{p} plus what makes {w}?", f"{p} + {q} = {w}.", f"So {w} − {p} is {q}."], f"Counts back and says {q + 1}: starts to count at {w}.",
             [f"Make a train of {w} cubes. Cover {p} of them.", "How many cubes can we still see?"], ["Draw a bar for the whole and 2 parts under it.", f"Write {w}, {p} and ?."], svg=bm(w, [p, "?"], W=440, h=62), work=fr("{B} " + unit) if story else frs(f"{p} + " + "{B}" + f" = {w}", f"{w} − {p} = " + "{B}"),
             ask="Which number is the whole?", keep=[bar_p([(p, p), (q, "?")], w), [bar_p([(p, p), (q, q)], w), {"k": "eq", "rows": [f"{p} + [{q}] = {w}"]}], [bar_p([(p, p), (q, q)], w), {"k": "eq", "rows": [f"{w} − {p} = [{q}]"]}]]))


def on_cm(src, n, thing_, unit, tier):
    from defs._yb16 import on_ruler
    return T(tier, P(src, f"How long is the {thing_}?", f"{n} cm", [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": n, "object": thing_}, NL(0, 10, 1, labels="all", jumps=[[0, n, f"{n} cm"]]), tb(["Look at", "Number"], [["start", "0@1"], ["end", f"{n}@2"], ["length", f"{n} cm@3"]], [f"The {thing_} starts at |0|.", f"It ends at |{n}|.", f"The {thing_} is [{n} cm] long."], "Start at 0. Then read where it ends.", f"It is {n} cm long.")], f"how long the {thing_} is", [f"The {thing_} starts at 0.", f"It ends at {n}.", f"The {thing_} is {n} cm long."],
             "When a thing starts at 0, the number at the end is its length.", ["It starts at 0.", "Read where it ends.", f"It is {n} cm long."], f"Counts the marks, not the spaces: {n + 1} cm.", [f"Put a {thing_} on a ruler. Start at 0.", "Read the number at the end."], ["Draw a line down from the end to the ruler.", "Ring that number."], svg=NC(on_ruler(n, n=10, kind=thing_, mm=False, ppc=52, h=30)), work=fr("{B} cm"), ask="Where does it start?", keep=K(3, f"[{n}] cm")))


def tall_m(src, cm, thing_, tier):
    from defs._yb16 import tall
    c = cm - 100
    return T(tier, P(src, f"How tall is the {thing_}?", f"1 m and {c} cm", [BAR([100, "?"], cm, answer=c), SB([["1 m", 0, "The plant is over the 1 m line"], [f"{c} cm", 1, f"The top is {c} cm over the 1 m line"]], ["meters", "centimeters"], "Is it the [big] number or the [small] number on the stick?", f"1 m and {c} cm", "1 meter is 100 centimeters.", f"1 m and {c} cm."), tb(["Part", "Height"], [["up to 1 m", "1 m@1"], ["over 1 m", f"{c} cm@2"], ["in all", f"1 m and {c} cm@3"]], [f"The {thing_} is taller than |1 m|.", f"The top is at |{c} cm| more.", f"The {thing_} is [1 m and {c} cm] tall."], "1 meter is 100 centimeters.", f"1 m and {c} cm.")], f"how tall the {thing_} is", [f"Go across from the top of the {thing_} to the meter stick.", f"It is over 1 m. The small number is {c}.", f"The {thing_} is 1 m and {c} cm tall."],
             "Read the meters first. Then read the centimeters.", ["Read the meters first.", "Then read the centimeters.", f"1 m and {c} cm."], f"Writes {c} cm: forgets the 1 m.", ["Stand 2 meter sticks one on top of the other.", "Read the meters. Then read the centimeters."], [f"Draw a line from the top of the {thing_} to the stick.", "Write 1 m. Then write the cm."], svg=NC(tall(cm, thing_)), work=fr("{S} m and {B} cm"), ask="Is it more than 1 meter?", keep=K(3, f"[1] m and [{c}] cm", 300)))


def groups_of(src, g, e, pic, box, thing_, tier):
    t = g * e; add_ = " + ".join([str(e)] * g)
    return T(tier, P(src, f"How many {thing_} are there?", f"{g} groups of {e}; {t} in all", [EG(g, e), AR(g, e), NL(0, t, e, labels="all", jumps=[[e * i, e * i + e, f"+{e}"] for i in range(g)])], f"how many {thing_} there are in all", [f"Count the {box}: {g}.", f"Count 1 of the {box}: {e} {thing_}. Every one has {e}.", (f"Count in {e}s: {', '.join(str(e * i) for i in range(1, g + 1))}." if g > 6 else f"{add_} = {t}.") + f" There are {t} {thing_}."], "Every group has the same number, so the groups are equal.", [f"{g} groups of {e}.", f"Count in {e}s.", f"There are {t} in all."],
             f"Adds the 2 numbers: {g} + {e} = {g + e}.", [f"Make {g} groups of {e} counters.", f"Count in {e}s: {t}."], [f"Draw {g} circles. Put {e} dots in each one.", f"Count in {e}s."], svg=pic, work=fr("{B} groups of {B}") + fr("{B} in all"), ask="Are the groups equal?", keep=K(3, f"{add_} = [{t}]")))


ON1 = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TN = "0 0 twenty thirty forty fifty sixty seventy eighty ninety".split()
def words(n):
    r = n % 100; return (f"{ON1[n // 100]} hundred " if n > 99 else "") + ("" if not r else ON1[r] if r < 20 else TN[r // 10] + (f"-{ON1[r % 10]}" if r % 10 else ""))


def from_words(src, n, tier):
    o, t, h = dg(n); w = words(n)
    return T(tier, P(src, f"Write the number: {w}.", str(n), [PV(n), B1(n), AC(n)], f"the number for {w}", [f"{ON1[h].capitalize()} hundred: write {h} in the hundreds place.", f"{TN[t].capitalize()} is {t} tens. Write {t}.", f"{ON1[o].capitalize()} is {o} ones. The number is {n}."], "Say the hundreds first, then the tens, then the ones.", [f"{h} hundreds.", f"{t} tens and {o} ones.", f"The number is {n}."], f"Writes {h}00{t}{o}: writes the words one after the other.",
             [f"Take the cards {h}00, {t}0 and {o}.", "Put them on top of each other."], ["Draw an H, T, O chart.", "Write 1 digit in each place."], svg=hto_empty(), work="", ask="How many hundreds do we hear?", keep=[{"k": "pv", "cols": "H T O", "rows": [f"{h}__"], "hl": ["H"]}, {"k": "pv", "cols": "H T O", "rows": [f"{h}{t}_"], "hl": ["T"]}, DONE]))


def expanded(src, n, pic, tier):
    o, t, h = dg(n)
    return T(tier, P(src, f"Write {n} in expanded form.", f"{h * 100} + {t * 10} + {o}", [PWT(n, [h * 100, t * 10, o]), AC(n), tb(["Place", "Value"], [[nm(h, "hundreds"), f"{h}00@1"], [nm(t, "tens"), f"{t}0@2"], [nm(o, "ones"), f"{o}@3"]], [f"{nm(h, 'hundreds')} is |{h}00|.", f"{nm(t, 'tens')} is |{t}0|.", f"{nm(o, 'ones')} is {o}: [{h}00 + {t}0 + {o}]."], "Expanded form shows what each digit is worth.", f"{h}00 + {t}0 + {o}.")], f"the expanded form of {n}", [f"{h} is in the hundreds place: {h}00.", f"{t} is in the tens place: {t}0. {o} is in the ones place: {o}.", f"{n} = {h}00 + {t}0 + {o}."],
             "Expanded form shows what each digit is worth.", [f"{h} hundreds is {h}00.", f"{nm(t, 'tens').capitalize()} is {t}0.", f"{h}00 + {t}0 + {o}."], f"Writes {h} + {t} + {o}: does not look at the places.", [f"Build {n} with base 10 blocks.", "Write the value of each kind of block."], ["Write the number in an H, T, O chart.", "Write the value under each digit."], svg=pic, work=fr(f"{n} = " + "{B} + {B} + {B}"), ask="What is each digit worth?", keep=K(3, f"{n} = [{h}00] + [{t}0] + [{o}]")))


PIC = lambda cats, vals, unit, icon="circle": {"k": "pictogram", "mode": "picture", "cats": cats, "vals": vals, "key": 1, "unit": unit, "icon": icon}


def pic_more(src, head, cats, vals, i, j, prompt, unit, sym, tier):
    from defs._yb52 import pictogram
    a, b = vals[i], vals[j]; r = a - b
    return T(tier, P(src, prompt, f"{a} − {b} = {r} more", [PIC(cats, vals, unit), CMPB(cats[i], a, cats[j], b), {"k": "tally", "cats": cats, "counts": vals}], f"how many more {unit} chose {cats[i]}", [f"Count the row for {cats[i]}: {a}.", f"Count the row for {cats[j]}: {b}.", f"Find the difference: {a} − {b} = {r}. That is {r} more."], "1 picture is 1 child. Match the 2 rows. The extra pictures are the difference.", ["Count the 2 rows.", "Find the difference.", f"That is {r} more."],
             f"Adds the 2 rows: {a} + {b} = {a + b}.", ["Put a counter on each picture in the 2 rows.", "Match them in pairs. Count the extra ones."], [f"Draw a line from each picture in 1 row to the other row.", "Ring the extra ones."], svg=pictogram(cats, vals, sym=sym, key="1 child", head=head), work=fr("{B} − {B} = {B}"), ask="Do we count 1 row or 2 rows?", keep=K(3, f"{a} − {b} = [{r}]", 280)))


def pic_all(src, head, cats, vals, prompt, unit, sym, key, tier):
    from defs._yb52 import pictogram
    t = sum(vals); u1 = vals[0] + vals[1]
    return T(tier, P(src, prompt, f"{t} {unit}", [PIC(cats, vals, unit), BAR(vals, "?", answer=t), NL(0, 20, 1, labels=[0, vals[0], u1, t, 20], jumps=[[0, vals[0], f"+{vals[0]}"], [vals[0], u1, f"+{vals[1]}"], [u1, t, f"+{vals[2]}"]])], f"how many {unit} there are in all", [f"Count each row: {vals[0]}, {vals[1]} and {vals[2]}.", f"Put the first 2 rows together: {vals[0]} + {vals[1]} = {u1}.", f"Add the last row: {u1} + {vals[2]} = {t}. There are {t} {unit}."], "In all means every row. Count each row 1 time.", ["Count every row.", "In all, so add.", f"There are {t} {unit}."],
             f"Adds only 2 rows: {vals[0]} + {vals[1]} = {u1}.", ["Put a counter on each picture.", "Push all the counters together. Count them."], ["Write the number at the end of each row.", "Add the 3 numbers."], svg=pictogram(cats, vals, sym=sym, key=key, head=head), work=fr("{B} " + unit), ask="Do we need 1 row, 2 rows or every row?", keep=[OWN, with_eq(OWN, f"{vals[0]} + {vals[1]} = {u1}", h=280), with_eq(OWN, f"{u1} + {vals[2]} = [{t}]", h=280)]))


def finish_shape(src, name, pts, drawn, tier):
    """a shape on dot paper with the first sides drawn; pts from the top left, going around"""
    from defs._yb47 import dotpaper
    n = len(pts); r = n - drawn; up = max(y for _, y in pts)
    fin = {"k": "shape", "shapes": [{"p": [[x, up - y] for x, y in pts], "trace": list(range(drawn, n))}]}
    return T(tier, P(src, f"Finish the {name}. How many more sides do we draw?", f"{r} sides", [BAR([drawn, "?"], n, answer=r), NL(0, n, 1, labels="all", jumps=[[drawn, n, f"+{r}"]]), tb(["Sides", "How many"], [[f"a {name} has", f"{n}@1"], ["drawn", f"{drawn}@2"], ["still to draw", f"{r}@3"]], [f"A {name} has |{n}| sides.", f"Count the sides we can see: |{drawn}|.", f"{n} − {drawn} = {r}. Draw [{r}] more sides."], f"A {name} has {n} straight sides.", f"Draw {r} more sides.")], f"how many more sides the {name} needs", [f"A {name} has {n} sides.", f"Count the sides that are drawn: {drawn}.", f"{n} − {drawn} = {r}. Draw {r} more sides and close the shape."],
             f"A {name} has {n} straight sides, and it is closed.", [f"A {name} has {n} sides.", f"{drawn} sides are drawn.", f"Draw {r} more sides."], "Draws 1 long side to close the shape: the shape then has " + f"{drawn + 1} sides.", [f"Make the shape with {n} sticks.", f"Take {r} sticks away. Put them back."], ["Put a dot on each side that is drawn.", "Use a ruler. Draw from dot to dot."], svg=dotpaper(6, 5, cell=44, segs=[(pts[i], pts[i + 1]) for i in range(drawn)]), work=fr("{B} more sides"), ask=f"How many sides does a {name} have?", keep=[OWN, OWN, [fin, {"k": "eq", "rows": [f"{n} − {drawn} = [{r}]"]}]]))


def flex(src, n, h1, o1, tier):
    q = n - h1 - o1; o, t, h = dg(n); k = q // 10
    return T(tier, P(src, f"Break apart {n} in a new way. Find the missing part.", str(q), [PWT(n, [h1, q, o1], 1), BAR([h1, "?", o1], n, answer=q), tb(["Step", "Number"], [["take away " + str(h1), f"{n - h1}@1"], ["take away " + str(o1), f"{q}@2"]], [f"{n} − {h1} = |{n - h1}|.", f"{n - h1} − {o1} = {q}. The missing part is [{q}]."], f"The 3 parts add up to {n}.", f"The missing part is {q}.")], "the missing part", [f"{n} has {h} hundreds. {h1} uses {h1 // 100} of them.", f"1 hundred and {t} tens are left. That is {k} tens.", f"{k} tens is {q}. The missing part is {q}."],
             "1 hundred is the same as 10 tens.", [f"1 hundred is 10 tens.", f"{k} tens is {q}.", f"The missing part is {q}."], f"Writes {t * 10}: forgets that 1 hundred is left.", [f"Build {n} with base 10 blocks.", "Exchange 1 hundred for 10 tens."], ["Draw 1 big circle and 3 small circles.", "Write the parts that we know."], svg=pwe(n, [h1, None, o1]), work="", ask="How many hundreds are used?", keep=[{"k": "pv", "cols": "H T O", "cnt": [{"H": h, "T": t, "O": o}]}, {"k": "pv", "cols": "H T O", "cnt": [{"H": h - 1, "T": t + 10, "O": o}]}, DONE]))


def many_tens(src, h, t, o, tier):
    n = h * 100 + t * 10 + o; k = t - 10
    return T(tier, P(src, "There are more than 9 tens. What number is it?", str(n), [PV(n), AC(n), BAR([h * 100, t * 10, o], "?", answer=n)], "the number in the picture", [f"Count the hundreds: {h}. That is {h}00.", f"Count the tens: {t}. {t} tens is {t * 10}.", f"Count the ones: {o}. {h}00 + {t * 10} + {o} = {n}."], "10 tens make 1 hundred, so 13 tens is 1 hundred and 3 tens.", [f"{t} tens is {t * 10}.", f"{h * 100} and {t * 10} is {h * 100 + t * 10}.", f"The number is {n}."],
             f"Writes {h}{t}{o}: puts 2 digits in the tens place.", [f"Take {nm(h, 'hundreds')}, {t} tens and {o} ones in base 10 blocks.", "Exchange 10 tens for 1 hundred."], ["Ring 10 of the tens.", "Write 100 next to the ring."], svg=svg.base10_hto(h, t, o, s=10), work=fr("{B}"), ask="Are there more than 9 tens?", keep=K(3, f"{h}00 + {t * 10} + {o} = [{n}]")))


def odd_even(src, n, pic, prompt, tier):
    odd = n % 2; k = n // 2; w = "odd" if odd else "even"; o2 = "1" if odd else "0"
    return T(tier, P(src, prompt, f"{k} pairs; {o2} left over; {w}" if odd else f"{n} = {k} + {k}; {w}", [{"k": "sharemat", "total": n, "groups": 2, "mode": "share", "pairs": True}, tb(["Look at", "Number"], [["pairs", f"{k}@1"], ["left over", f"{o2}@2"], [str(n), f"{w}@3"]], [f"Make pairs: |{k}| pairs.", f"|{o2}| is left over.", f"{n} is [{w}]."], "Even numbers make pairs. Odd numbers have 1 left over.", f"{n} is {w}."), SB([[f"{x} cubes", x % 2, "1 cube has no partner" if x % 2 else "Every cube has a partner"] for x in (n - 1, n, n + 1)], ["even", "odd"], "Does every cube have a [partner]?", f"{k} pairs, {o2} left over, {w}", "Even numbers make pairs. Odd numbers have 1 left over.", f"{n} is {w}.")], f"whether {n} is odd or even", ["Put them in pairs. Each one needs a partner.", f"There are {k} pairs. " + ("1 is left over." if odd else "None is left over. The 2 rows are the same."), f"{n} is {w}." + ("" if odd else f" {n} = {k} + {k}.")],
             "Even numbers make pairs. Odd numbers have 1 left over.", ["Put them in pairs.", "1 is left over." if odd else "Each one has a partner.", f"{n} is {w}."], f"Says {n} is " + ("even: does not see the 1 left over." if odd else "odd: does not make pairs."), [f"Take {n} cubes. Put them in 2 rows.", "Does each cube have a partner?"], [f"Draw {n} dots in pairs.", "Look for 1 that is alone."], svg=pic, work=(fr("{B} pairs, {B} left over") if odd else fr(f"{n} = " + "{B} + {B}")) + choices(["odd", "even"]), ask="Does each one have a partner?", keep=[OWN, OWN, with_eq(OWN, f"{n} is [{w}]")]))


def ampm(src, h, m, am, prompt, when, tier, wrong):
    from defs._yb47 import dclock
    t = f"{h}:{m:02d}"; good = f"{t} {'a.m.' if am else 'p.m.'}"; bad = f"{t} {'p.m.' if am else 'a.m.'}"; L = ["a.m.", "p.m."]; g = L[0 if am else 1]; part = "from midnight to noon" if am else "from noon to midnight"; H = h if am else h + 12
    return T(tier, P(src, prompt, good, [CLK(t), tb(["Look at", "It says"], [["part of the day", f"{when}@1"], ["a.m. or p.m.", f"{g}@2"], ["time", f"{good}@3"]], [f"The picture shows |{when}|.", f"{part.capitalize()} is |{g}|", f"The time is [{good}]"], f"{g} goes {part}.", f"The time is {good}"), SB([["morning", 0, "It is before noon"], ["afternoon", 1, "It is after noon"], ["evening", 1, "It is after noon"]], ["a.m.", "p.m."], "Is it [before] noon or [after] noon?", good, f"{g} goes {part}.", f"The time is {good}", "Time:")], "the right time", [f"Look at the picture. It is {when}.", f"The time {part} is {g}", f"The time is {good}"], "a.m. goes from midnight to noon. p.m. goes from noon to midnight.", [f"It is {when}.", f"{when.split()[-1].capitalize()} is {g}", f"The time is {good}"],
             wrong, ["Say what you do in the day, in order.", "Say noon when you eat lunch."], ["Draw a line for 1 day. Write noon in the middle.", "Write a.m. on the left and p.m. on the right."], svg=dclock(t, sky="day" if am else "night"), work=choices([f"{t} a.m.", f"{t} p.m."]), ask="Is it before noon or after noon?", keep=[OWN, OWN, with_eq(OWN, f"[{good}]")]))


def count_in(src, st, start, hide, k, tier):
    V = [start + st * i for i in range(k)]; ask_ = [V[i] for i in hide]; J = [[a, a + st, f"+{st}"] for a in V[:-1]]; a = ", ".join(map(str, ask_)); f = V[hide[0] - 1]
    return T(tier, P(src, f"Count in {st}s. Write the missing numbers.", a, [NL(start, V[-1], st, labels="all", jumps=J), {"k": "hundred", "shade": V} if V[-1] <= 100 else SB([[str(x), i, f"{x - st} and {st} more is {x}"] for i, x in enumerate(ask_)], ["first box", "next box", "last box"], f"What is [{st}] more?", a, f"Each number is {st} more than the one before.", f"{a}.", "Write:"), tb(["Count on", "Number"], [[f"{x - st} and {st} more", f"{x}@{i + 1}"] for i, x in enumerate(ask_)], [f"{x - st} + {st} = |{x}|." for x in ask_[:-1]] + [f"{ask_[-1] - st} + {st} = {ask_[-1]}. Write [{a}]."], f"Each number is {st} more than the one before.", f"{a}.")], f"the missing numbers when we count in {st}s", [f"Each number is {st} more than the one before.", f"{f} and {st} more is {ask_[0]}." + (f" {ask_[0]} and {st} more is {ask_[1]}." if ask_[1] == ask_[0] + st else f" {V[hide[1] - 1]} and {st} more is {ask_[1]}."), f"{V[hide[2] - 1]} and {st} more is {ask_[2]}. The missing numbers are {ask_[0]}, {ask_[1]} and {ask_[2]}."],
             f"Add {st} each time.", [f"Count in {st}s.", f"Add {st} each time.", f"{a}."], f"Counts in 1s: writes {f + 1} after {f}.", [f"Make {st} fingers for each count." if st == 5 else f"Add {st // 10} ten rods for each count." if st > 10 else "Add 1 ten rod for each count.", "Say each number out loud."], [f"Draw a jump of {st} between the boxes.", "Write each number after the jump."], svg=trackp([None if i in hide else v for i, v in enumerate(V)], w=78), work="", ask=f"How much more is each number?", keep=[OWN, OWN, DONE]))


def change(src, price, pay, dh, thing_, name, kind, tier):
    from defs._yb19 import shop
    r = pay - price; u = "dirhams" if dh else "riyals"; q = (lambda n: f"{n} dh") if dh else (lambda n: f"QR {n}"); up = (price + 9) // 10 * 10; J = [[price, up, f"+{up - price}"], [up, pay, f"+{pay - up}"]] if dh else [[price, pay, f"+{r}"]]
    pr = f"A {thing_} costs {q(price)}. {name} pays with " + ("QR 1. That is 100 dh." if dh else f"a QR {pay} note.") + " How much change?"
    return T(tier, P(src, pr, f"{r} {u}", [NL(0, pay, 10 if dh else 1, labels=[0, price, pay] if dh else "all", jumps=J), BAR([price, "?"], pay, answer=r), COL("-", pay, price) if dh else SB([[q(price), 0, "It is the price"], [q(r), 1, f"{q(price)} and {q(r)} make {q(pay)}"]], ["the shop keeps", "change"], f"The shop gets {q(pay)}. What does it [keep]? What goes [back]?", f"{r} {u}", "The price and the change make the money you pay.", f"The change is {r} {u}.")], "the change", [f"The price is {price} {u}. {name} pays {pay} {u}.", (f"Count up: {price} and {up - price} more is {up}. {up} and {pay - up} more is {pay}." if dh else f"Count up from {price} to {pay}: {', '.join(str(i) for i in range(price + 1, pay + 1))}."), f"{pay} − {price} = {r}. The change is {r} {u}."],
             "The change is the difference between the money you pay and the price.", ["Start at the price.", f"Count up to {pay}.", f"The change is {r} {u}."], f"Adds: {pay} + {price} = {pay + price}." if not dh else f"Writes {r + 10}: takes 5 tens from 10 tens and forgets the 5 ones.", [f"Put down play money for {q(price)}.", f"Add money until you have {q(pay)}. Count what you added."], [f"Draw a number line from {price} to {pay}.", "Draw the jumps."], svg=hstack(shop([(kind, q(price))], s=84, fs=26), M([1] if dh else [pay], []), gap=24), work=fr("{B} " + u), ask="Do we get money back or pay more?", keep=[OWN, OWN, bar_p([(price, price), (r, r)], pay)]))


def d6():
    O, S, M_, G = "Order numbers to 1,000", "Subtract within 20: think of the add fact", "Measure in meters and centimeters", "Multiplication - equal groups"
    from defs._w10_g2g3 import bags, plates
    return [order(O, [513, 351, 531], False, "Look at the hundreds: 5, 3 and 5. 3 hundreds is the least, so 351 is first.", "513 and 531 have 5 hundreds. Look at the tens: 1 ten is less than 3 tens.", "Fewer: find only the smallest number first. Then compare 513 and 531.", "Writes 351, 531, 513: does not compare the tens."),
            think_add(S, 13, 6, "Say it first: 6 plus what makes 13? Students count up from 6."),
            on_cm(M_, 7, "crayon", "cm", "Point: put 1 finger at 0 and 1 finger at the end. Read that number."),
            groups_of(G, 5, 4, bags([4] * 5), "bags", "apples", "Pattern first: count in 4s: 4, 8, 12. What comes next?"),
            tall_m(M_, 170, "plant", "Give the first step: it is over 1 m. Students read only the small number."),
            groups_of(G, 3, 6, plates([6] * 3, S=120, r=13), "plates", "berries", "Fewer: cover 1 plate. Find 6 + 6. Then uncover the last plate."),
            order(O, [709, 97, 790], True, "Look at the hundreds: 7, 0 and 7. 97 has no hundreds, so it is last.", "709 and 790 have 7 hundreds. Look at the tens: 9 tens is more than 0 tens.", "Fewer: put 97 away. It has only 2 digits. Compare 709 and 790.", "Puts 97 first: looks only at the first digit, 9."),
            think_add(S, 15, 7, "Act it out: 15 children stand. 7 sit down. How many still stand?", story="15 birds are in a tree. 7 birds fly away. How many birds are left?", unit="birds", what="how many birds are left")]


def d7():
    W, A, G, D = "Read and write numbers to 1,000 in words, numerals and expanded form", "Add two numbers (no exchange)", "Interpret picture graphs (1-1)", "Draw polygons"
    return [from_words(W, 573, "Fewer: say only “five hundred” first. Write 5. Then say “seventy-three.”"),
            add(A, 523, 164, "Give the first step: 3 + 4 = 7 ones. Students do the tens and the hundreds."),
            pic_more(G, ("Fruit", "Number of children"), ["apple", "banana", "grape"], [7, 3, 4], 0, 1, "How many more children chose apple than banana?", "children", "circle", "Act it out: 7 children stand in 1 line and 3 in the other. Who has no partner?"),
            finish_shape(D, "pentagon", [(0, 2), (2, 0), (4, 2), (3, 4), (1, 4)], 3, "Prerequisite first: a pentagon has 5 sides. Count the sides that are drawn."),
            pic_all(G, ("Pet", "Number of pets"), ["cat", "fish", "bird"], [5, 3, 7], "How many pets are there in all?", "pets", "star", "1 pet", "Partly done: write 5 + 3 = 8. Students add only the last row."),
            finish_shape(D, "hexagon", [(1, 0), (3, 0), (4, 2), (3, 4), (1, 4), (0, 2)], 3, "Act it out: make a hexagon with 6 sticks. Take 3 sticks away."),
            expanded(W, 719, B10(7, 1, 9, s=8), "Choice of 2: is the 1 worth 1 or 10? It is in the tens place."),
            add(A, 315, 243, "Smaller: do 15 + 43 first. Then do 300 + 200.", story="A truck drives 315 km. Then it drives 243 km more. How many km does it drive in all?", what="how many km the truck drives", unit="km", end="It drives 558 km.")]


def d8():
    F, S, O, A = "Break apart numbers to 1,000 in different ways", "Subtract a 2-digit number from a 3-digit number", "Odd and even numbers", "Use am and pm"
    from defs.g2_odd_and_even_numbers import pairs, tower
    return [flex(F, 375, 200, 5, "Give the first step: take 200 and 5 away. What is left of 375?"),
            sub(S, 371, 46, "Give the first step: exchange 1 ten. Now it is 6 tens and 11 ones."),
            odd_even(O, 17, NC(pairs(17, per_row=10, r=18, gap=48)), "Ring the pairs. Is 17 odd or even?", "Fewer: do 7 counters first. Is 1 left over?"),
            ampm(A, 7, 15, True, "Omar eats breakfast. Circle the time.", "in the morning", "Choice of 2: is breakfast before noon or after noon?", "Circles 7:15 p.m.: p.m. is after noon."),
            odd_even(O, 12, tower(12, s=52, label=False), "The 12 cubes stand in 2 rows. Is 12 odd or even?", "Say it first: “Each cube has a partner.” Touch the cubes in pairs."),
            ampm(A, 9, 45, False, "Noor goes to bed. Circle the time.", "at night", "Choice of 2: is bedtime before noon or after noon?", "Circles 9:45 a.m.: a.m. is before noon."),
            many_tens(F, 1, 13, 7, "Give the first step: ring 10 tens. They make 1 more hundred."),
            sub(S, 195, 68, "Smaller: do 95 − 68 first. The 1 hundred stays.", story="A baker makes 195 rolls. He sells 68 rolls. How many rolls are left?", what="how many rolls are left", unit="rolls", end="127 rolls are left.")]


def d9():
    N, S, R, C_ = "Count in 2s, 5s and 10s", "Subtract two numbers (across a 100)", "Partition a rectangle into rows and columns of squares", "Find change (riyals and dirhams)"
    from defs._cc_b2 import rect_grid
    sq = lambda r, c, tier: rows_of(R, r, c, NC(rect_grid(r, c, cell=46)), "squares", tier, prompt="How many squares are in the rectangle?")
    return [count_in(N, 5, 35, [2, 3, 5], 6, "Pattern first: count in 5s from 5 to 35 out loud. Then go on."),
            sub(S, 537, 264, "Give the first step: 7 − 4 = 3 ones. Then exchange 1 hundred for 10 tens."),
            sq(5, 3, "Fewer: cover 3 rows. Count 1 row. Then uncover 1 row at a time."),
            change(C_, 7, 10, False, "ball", "Noor", "ball", "Act it out: give 7 play riyals. Add 1 riyal at a time to 10."),
            sq(5, 5, "Pattern first: count in 5s: 5, 10, 15. Go on for 2 more rows."),
            change(C_, 55, 100, True, "pencil", "Ali", "pencil", "Give the first step: 55 and 5 more is 60. Students go on to 100."),
            count_in(N, 10, 15, [2, 4, 5], 6, "Pattern first: 5, 15, 25. The ones digit stays 5. Which digit changes?"),
            sub(S, 715, 342, "Smaller: do 15 − 2 first. Then exchange 1 hundred for 10 tens.", story="A library has 715 books. 342 books are out. How many books are left?", what="how many books are left", unit="books", end="373 books are left.")]

# ------------------------------------------------------------ days 10 to 13
def tens_ones(src, t, o, pic, prompt, tier, wrong, first):
    n = 10 * t + o
    return T(tier, P(src, prompt, f"{t} tens and {o} ones; {n}", [PV(n), {"k": "bundles", "tens": t, "ones": o}, tb(["Part", "Value"], [[f"{t} tens", f"{t * 10}@1"], [f"{o} ones", f"{o}@2"], ["number", f"{n}@3"]], [f"{t} tens is |{t * 10}|.", f"{o} ones is |{o}|.", f"{t * 10} + {o} = {n}: [{t} tens and {o} ones; {n}]."], "Tens first, then ones.", f"The number is {n}.")], "the number of tens and ones", [first, f"Count the ones: {o}.", f"{t} tens and {o} ones is {n}."], "The first digit counts the tens. The next digit counts the ones.", ["Count the tens first.", "Then count the ones.", f"The number is {n}."], wrong,
             [f"Take {t} ten rods and {o} ones cubes.", f"Count: {t * 10}, then {t * 10 + 1}, {t * 10 + 2} ... {n}."], ["Draw a line for each ten.", "Draw a dot for each one."], svg=pic, work=fr("{B} tens and {B} ones") + fr("The number is {B}."), ask="Which ones are the tens?", keep=K(3, f"{t * 10} + {o} = [{n}]")))


def on_inch(src, a, n, long, kind, tier):
    from defs._cc_b1 import ruler
    e = a + n; off = a > 0
    return T(tier, P(src, f"The {kind} does not start at 0. How long is it?" if off else f"How long is the {kind}?", f"{n} inches", [{"k": "ruler", "unit": "in", "length": long, "start": a, "end": e, "object": kind}, NL(0, long, 1, labels="all", jumps=[[i, i + 1, str(i - a + 1)] for i in range(a, e)] if off else [[0, n, f"{n} in"]]), tb(["Look at", "Number"], [["start", f"{a}@1"], ["end", f"{e}@2"], ["length", f"{n} inches@3"]], [f"The {kind} starts at |{a}|.", f"It ends at |{e}|.", (f"{e} − {a} = {n}. " if off else "") + f"It is [{n} inches] long."], "The length is the number of inches from the start to the end.", f"It is {n} inches long.")], f"how long the {kind} is", [f"The {kind} starts at {a}.", f"It ends at {e}.", (f"Count the inches from {a} to {e}: {n}. " if off else "") + f"The {kind} is {n} inches long."], "The length is the number of inches from the start to the end.", [f"It starts at {a}.", "Count the inches to the end.", f"It is {n} inches long."], f"Writes {e}: reads only the end." if off else f"Writes {n} cm: does not look at the unit.",
             [f"Put a {n}-inch strip on a ruler. Start at {a}.", "Count the inch spaces."], ["Draw a jump for each inch.", "Count the jumps."], svg=NC(ruler(long, 60, n, kind, start=a)), work=fr("{B} inches"), ask="Where does it start?", keep=K(3, f"{e} − {a} = [{n}] inches" if off else f"[{n}] inches")))


def arrow_at(src, a, b, n, v, tier, wrong, word):
    from defs._g2_numberline import nl
    st = (b - a) // n; k = (v - a) // st; f = lambda x: f"{x:,}"; way = f"Count on in {st}s" if st > 1 else "Count on in 1s"; seq = [a + st * i for i in range(1, k + 1)]; back = k > n // 2 and n - k < k; run = [b - st * i for i in range(1, n - k + 1)] if back else seq; L = {"k": "line", "lo": a, "hi": b, "step": st, "lab": "ends"}
    return T(tier, P(src, "What number is the arrow pointing to?", f(v), [NL(a, b, st, labels=[a, b, v] if st > 1 else "all", marks=[v]), tb(["Find", "Number"], [["start and end", f"{f(a)} and {f(b)}@1"], ["1 space", f"{st}@2"], ["arrow", f"{f(v)}@3"]], [f"The line goes from |{f(a)} to {f(b)}|.", f"There are {n} spaces. Each space is |{st}|.", f"{way}: the arrow is at [{f(v)}]."], "Find what 1 space is worth first.", f"The arrow is at {f(v)}."), {"k": "countingstick", "step": st, "ask": [k], "answer": v} if a == 0 and n == 10 and st <= 10 else NL(a, b, st, labels=[a, b], jumps=[[a, v, f"+{v - a}"]])], "the number at the arrow", [f"The line goes from {f(a)} to {f(b)}. It has {n} equal spaces.", f"{f(b - a)} in {n} spaces: each space is {st}.", (f"Count back from {f(b)}: {', '.join(map(f, run))}." if back else f"Count on from {f(a)}: {', '.join(map(f, run))}.") + f" The arrow is at {f(v)}."],
             "Every space on the line is worth the same.", [f"Each space is {st}.", f"Count {'back' if back else 'on'} in {st}s.", f"The arrow is at {f(v)}."], wrong, ["Put a finger on the first mark.", f"Jump to each mark. Count in {st}s."], ["Draw the line. Write the start and the end.", "Write the number under each mark."], svg=nl(a, b, n, labels="ends", arrows=[(v, None)], W=760, fs=24), work="", ask="What is 1 space worth?",
             keep=[L, dict(L, jumps=[[a, a + st, f"+{st}"]]), dict(L, pts=[[v, f(v), "b"]])]))


def split_money(q, d):
    out = [[], []]
    for x, vs, o in ((q, (5, 1), out[0]), (d, (50, 25, 10, 5, 1), out[1])):
        for v in vs:
            while x >= v: o.append(v); x -= v
    return out


def add_money(src, r1, d1, r2, d2, prompt, pic, tier):
    q, d = r1 + r2, d1 + d2; (n1, c1), (n2, c2) = split_money(r1, d1), split_money(r2, d2); A = f"{q} riyals and {d} dirhams"
    return T(tier, P(src, prompt, A, [CN(n1 + n2, c1 + c2), tb(["Money", "Total"], [["riyals", f"{q}@1"], ["dirhams", f"{d}@2"], ["in all", f"{A}@3"]], [f"Add the riyals: {r1} + {r2} = |{q}|.", f"Add the dirhams: {d1} + {d2} = |{d}|.", f"The total is [{A}]."], "Add riyals to riyals. Add dirhams to dirhams.", f"{A}."), SB([[f"QR {r1}", 0, "It is riyals"], [f"{d1} dh", 1, "It is dirhams"], [f"QR {r2}", 0, "It is riyals"], [f"{d2} dh", 1, "It is dirhams"]], ["riyals", "dirhams"], "Is it [riyals] or [dirhams]?", A, "Add riyals to riyals. Add dirhams to dirhams.", f"{A}.", "Total:")], "how much money there is in all",
             [f"Add the riyals: {r1} + {r2} = {q}.", f"Add the dirhams: {d1} + {d2} = {d}.", f"The total is {q} riyals and {d} dirhams."], "Riyals go with riyals. Dirhams go with dirhams.", ["Add the dirhams first.", "Then add the riyals.", f"{A}."], f"Adds riyals and dirhams together: {r1} + {d1} = {r1 + d1}.", ["Make each price with play money.", "Put the dirhams together. Put the riyals together."], ["Write R and D at the top of 2 columns.", "Add each column."], svg=pic, work=fr("{S} riyals and {S} dirhams"), ask="Which numbers go together?", keep=K(3, f"[{q}] riyals and [{d}] dirhams", 260)))


def xplot(src, thing_, lo, hi, data, ask_, tier):
    from defs._cc_b2 import line_plot
    C_ = {v: data.count(v) for v in range(lo, hi + 1)}; have = [v for v in C_ if C_[v]]; t = C_[ask_] if ask_ else len(data); s_ = " + ".join(str(C_[v]) for v in have); un = f"{thing_}"
    st = [f"Each X is 1 {thing_[:-1]}.", f"Find {ask_} inches on the line. Look up.", f"Count the Xs over {ask_}: {t}. {t} {thing_} are {ask_} inches long."] if ask_ else [f"Each X is 1 {thing_[:-1]}.", f"Count the Xs over each number: {', '.join(str(C_[v]) for v in have)}.", f"{s_} = {t}. There are {t} {thing_}."]
    return T(tier, P(src, f"How many {thing_} are {ask_} inches long?" if ask_ else f"Each X is 1 {thing_[:-1]}. How many {thing_} are there in all?", f"{t} {thing_}", [LPT1(lo, hi, data), ({"k": "tally", "cats": [f"{v} in" for v in have], "counts": [C_[v] for v in have]} if not ask_ else SB([[f"{v} inches ({i + 1})", 0 if v == ask_ else 1, f"The X is over {v}"] for v in have for i in range(C_[v])], [f"{ask_} inches", f"not {ask_} inches"], "Is the X over the [right] number?", f"{t} {thing_}", "Each X is 1 thing. Look at the number under it.", f"{t} {thing_}.")), tb(["Length", "How many"], [[f"{v} inches", (f"{C_[v]}@1" if not ask_ or v == ask_ else str(C_[v]))] for v in have] + ([] if ask_ else [["in all", f"{t}@2"]]), [f"Count the Xs over {ask_}: [{t} {thing_}]."] if ask_ else [f"Count the Xs over |each number|.", f"{s_} = [{t}]. There are {t} {thing_}."], f"Each X is 1 {thing_[:-1]}.", f"{t} {thing_}.")], f"how many {thing_} " + (f"are {ask_} inches long" if ask_ else "there are in all"), st, "Each X shows 1 thing. The number under it is its length.", [f"Each X is 1 {thing_[:-1]}.", f"Count the Xs over {ask_}." if ask_ else "Count every X.", f"There are {t} {thing_}."],
             f"Writes {ask_}: reads the length, not how many." if ask_ else f"Counts the numbers on the line: {hi - lo + 1}.", ["Put 1 counter on each X.", "Count the counters."], ["Write how many Xs over each number.", "Ring the number that you need." if ask_ else "Add the numbers."], svg=line_plot(lo, hi, data, ppu=74, rows=max(C_.values()) + .4), work=fr("{B} " + thing_), ask="What does 1 X show?", keep=[OWN, OWN, with_eq(OWN, f"[{t}] {thing_}" if ask_ else f"{s_} = [{t}]", h=260)]))


LPT1 = lambda a, b, data: {"k": "lineplot", "from": a, "to": b, "den": 1, "data": list(data)}


def hundreds(src, n, tier):
    from defs._yb03 import flats
    seq = ", ".join(str(100 * i) for i in range(1, n + 1))
    return T(tier, P(src, "Each big square is 100. How many small squares are there in all?", str(100 * n), [NL(0, 1000, 100, labels="all", jumps=[[100 * i, 100 * i + 100, "+100"] for i in range(n)]), PV(100 * n), B1(100 * n)], "how many small squares there are in all", [f"Count the big squares: {n}.", f"Count in 100s: {seq}.", f"{n} hundreds is {100 * n}."], "10 rows of 10 make 100.", [f"There are {n} hundreds.", "Count in 100s.", f"{n} hundreds is {100 * n}."], f"Writes {n}: counts the big squares only.", [f"Take {n} hundred flats.", "Count in 100s. Touch each flat."], [f"Draw {n} big squares.", "Write 100 in each one."], svg=flats(n, s=9, per_row=5), work=fr("{B}"), ask="What is 1 big square worth?", keep=K(3, f"{n} hundreds = [{100 * n}]")))


def ten_tens(src, t, tier):
    from defs._yb03 import rods
    r = t - 10
    return T(tier, P(src, f"Ring 10 tens to make 1 hundred. How many tens are left?", f"1 hundred and {r} tens", [SB([["the first 10 tens", 0, "10 tens make 1 hundred"], ["the other tens", 1, f"There are only {r} of them"]], ["1 hundred", "tens left"], "Are there [10] tens?", f"1 hundred and {r} tens", "10 tens make 1 hundred.", f"1 hundred and {r} tens."), tb(["Tens", "Number"], [["all the tens", f"{t}@1"], ["in 1 hundred", "10@2"], ["left", f"{r}@3"]], [f"Count the tens: |{t}|.", "|10| tens make 1 hundred.", f"{t} − 10 = {r}: [1 hundred and {r} tens]."], "10 tens make 1 hundred.", f"1 hundred and {r} tens."), BAR([10, "?"], t, answer=r)], "how many hundreds and tens there are", [f"Count the tens: {t}.", "Ring 10 tens. They make 1 hundred.", f"{t} − 10 = {r}. There is 1 hundred and {r} tens."], "10 tens make 1 hundred.", ["10 tens make 1 hundred.", f"{r} tens are left.", f"1 hundred and {r} tens."], f"Writes {t} hundreds: does not make a group of 10.",
             [f"Take {t} ten rods.", "Put 10 rods on 1 hundred flat."], ["Draw a line for each ten.", "Ring 10 lines."], svg=rods(t, s=13, gap=14), work=fr("{S} hundred and {S} tens"), ask="How many tens make 1 hundred?", keep=K(3, f"[1] hundred and [{r}] tens")))


def two_step(src, story, a1, op1, b1, op2, b2, pic, what, unit, end, tier, s1, s2, wrong):
    f = lambda x, o, y: x + y if o == "+" else x - y
    m = f(a1, op1, b1); swap = op2 == "+*"; o2 = op2[0]; x, y = (b2, m) if swap else (m, b2); r = f(x, o2, y); e1, e2 = f"{a1} {op1} {b1} = {m}", f"{x} {o2} {y} = {r}"
    return T(tier, P(src, story, f"{e1}; {e2}", [tb(["Step", "Answer"], [["step 1", f"{e1}@1"], ["step 2", f"{e2}@2"]], [f"{s1} |{e1}|.", f"{s2} [{e2}]."], "Do 1 step at a time.", end), NL(0, 50, 5, labels=sorted({0, a1 if not swap else 0, m, r, 50}), jumps=[[a1, m, f"{op1}{b1}"], [m, r, f"{o2}{b2}"]]), BAR([x, y], "?", answer=r) if o2 == "+" else BAR([y, "?"], x, answer=r)], what, [f"Step 1: {s1} {e1}.", f"Step 2: {s2} {e2}.", end], "Do 1 step at a time. Use the answer of step 1 in step 2.", ["Do step 1 first.", "Use the answer in step 2.", end], wrong,
             ["Act out the story with cubes.", "Stop after step 1. Say the number."], ["Draw a bar for step 1.", "Draw a new bar for step 2."], svg=pic, work=frs("{B} " + op1 + " {B} = {B}", "{B} " + o2 + " {B} = {B}"), ask="What happens first?", keep=[bar_p([(a1, a1), (b1, b1)], m) if op1 == "+" and not swap else {"k": "bar", "rows": [{"lab": "Sara", "parts": [[a1, str(a1), "o"]]}, {"lab": "Ali", "parts": [[a1, str(a1), "b"], [b1, f"+{b1}", "g"]], "under": [[0, 1, str(m)]]}]}, bar_p([(x, x), (y, y)], r) if o2 == "+" else bar_p([(y, y), (r, r)], x), {"k": "eq", "rows": [e1, f"{x} {o2} {y} = [{r}]"]}]))


def right_abcd(src, specs, tier):
    from defs.g2_right_angles import angles
    d = [x[0] for x in specs]; ok = [l for l, x in zip("ABCD", d) if x == 90]; A = " and ".join(ok); w = lambda x: "right" if x == 90 else "smaller" if x < 90 else "bigger"
    return T(tier, P(src, "Circle all the right angles.", A, [tb(["Angle", "The corner of a book"], [[l, ("fits" if x == 90 else w(x)) + f"@{i}"] for i, (l, x) in enumerate(zip("ABCD", d), 1)], [f"{l}: the corner of a book |{'fits' if x == 90 else 'does not fit'}|." + (f" Circle [{A}]." if i == 3 else "") for i, (l, x) in enumerate(zip("ABCD", d))], "A right angle can be turned.", f"{A} are right angles."), {"k": "angle", "deg": 90}, SB([[l, 0 if x == 90 else 1, f"{l} is " + ("a square corner" if x == 90 else f"{w(x)} than a square corner")] for l, x in zip("ABCD", d)], ["right angle", "not a right angle"], "Does the [corner of a book] fit?", A, "A right angle is a square corner. It can be turned.", f"{A} are right angles.", "Circle:")], "all the right angles", ["A right angle is a square corner, like the corner of a book.", ", ".join(f"{l} is {w(x) if x != 90 else 'right'}" for l, x in zip("ABCD", d)) + ".", f"{A} are right angles. Circle {A}."],
             "A right angle can be turned. It is still a square corner.", ["Use the corner of a book.", "Does it fit?", f"{A} are right angles."], f"Circles only {[l for l, x in zip('ABCD', specs) if x[0] == 90 and not x[1]][0]}: does not see that {[l for l, x in zip('ABCD', specs) if x[0] == 90 and x[1]][0]} is turned.", ["Fold a piece of paper 2 times to make a square corner.", "Put it on each angle."], ["Draw a small square in each corner that fits.", "Cross out the corners that do not fit."], svg=low(angles(*specs)), work=fr(picks("A", "B", "C", "D")), ask="What does a right angle look like?", keep=[OWN, OWN, DONE]))


def right_shape(src, pts, right, n, tier, name, wrong):
    from defs._yb54 import nc as _nc
    pg = " ".join(f"{20 + 190 * x:.0f},{16 + 190 * y:.0f}" for x, y in pts); W_ = 40 + 190 * max(x for x, _ in pts); H_ = 32 + 190 * max(y for _, y in pts); r = len(right)
    fin = {"k": "shape", "shapes": [{"p": [[x, -y] for x, y in pts], "right": list(right)}]}
    return T(tier, P(src, "How many right angles does the shape have?", str(r), [tb(["Corner", "Right angle?"], [[f"corner {i + 1}", ("yes" if i in right else "no") + f"@{i + 1}"] for i in range(n)] + [["right angles", f"{r}@{n + 1}"]], [f"Corner {i + 1}: the corner of a book |{'fits' if i in right else 'does not fit'}|." for i in range(n)] + [f"Count the yes corners: [{r}]."], "A right angle is a square corner.", f"It has {r} right angles."), dict(GEO(6, [[1, 1], [5, 1], [3, 4], [1, 4]]), show=["sides", "angles"]), SB([[f"corner {i + 1}", 0 if i in right else 1, "The corner of a book fits" if i in right else "It is not a square corner"] for i in range(n)], ["right angle", "not a right angle"], "Does the [corner of a book] fit?", str(r), "A right angle is a square corner.", f"It has {r} right angles.")], "how many right angles the shape has", [f"The shape has {n} corners.", "Put the corner of a book in each corner.", f"It fits in {r} corners. The shape has {r} right angles."], "A right angle is a square corner.", [f"Check all {n} corners.", "Use the corner of a book.", f"It has {r} right angles."], wrong, ["Fold a piece of paper 2 times to make a square corner.", "Try it in each corner."], ["Draw a small square in each corner that fits.", "Count the small squares."],
             svg=svg._svg(W_, H_, f'<polygon points="{pg}" fill="#e6d6f2" stroke="#222" stroke-width="4" stroke-linejoin="round"/>'), work=fr("{B} right angles"), ask="How can we check a corner?", keep=[OWN, OWN, [fin, {"k": "eq", "rows": [f"[{r}] right angles"]}]]))


def add_many(src, ns, tier, story=None, unit="", what=None, pic=None):
    s = sum(ns); tn = [n // 10 * 10 for n in ns]; on = [n % 10 for n in ns]; T_, O_ = sum(tn), sum(on); e = " + ".join(map(str, ns)); u = f" {unit}" if unit else ""; up = [sum(ns[:i + 1]) for i in range(len(ns))]; pl = lambda L: " + ".join(map(str, L))
    return T(tier, P(src, story or f"Add {e}.", f"{s}{u}", [tb(["Part", "Total"], [["tens", f"{T_}@1"], ["ones", f"{O_}@2"], ["in all", f"{s}@3"]], [f"Tens: {pl(tn)} = |{T_}|.", f"Ones: {pl(on)} = |{O_}|.", f"{T_} + {O_} = [{s}]."], "Add the ones. Add the tens. Put them together.", f"The total is {s}{u}."), BAR(ns, "?", answer=s), NL(0, s, None, labels=[0] + up, jumps=[[a - n, a, f"+{n}"] for a, n in zip(up, ns)])], what or e, [f"Add the tens: {pl(tn)} = {T_}.", f"Add the ones: {pl(on)} = {O_}.", f"{T_} + {O_} = {s}. The total is {s}{u}."], "We can add numbers in any order. Tens go with tens. Ones go with ones.", ["Add all the ones.", "Add all the tens.", f"The total is {s}{u}."], f"Leaves out the last number: {s - ns[-1]}.",
             ["Build each number with base 10 blocks.", "Put the ones together. Put the tens together."], ["Write the numbers in a T, O chart.", "Look for 2 ones digits that make 10."], svg=pic or bm("?", ns, W=560, h=62), work=fr("{B} " + unit) if unit else fr("{B}"), ask="How many numbers do we add?", keep=[OWN, with_eq(OWN, f"{T_} + {O_} = ?"), with_eq(OWN, f"{T_} + {O_} = [{s}]")]))


def make_whole(src, d, k, pic, tier):
    w = {3: "thirds", 4: "fourths"}[d]; r = d - k; g = lambda n: w[:-1] if n == 1 else w
    return T(tier, P(src, f"How many more {w} make 1 whole?", f"{r} {g(r)}", [SB([[f"part {i + 1}", 0 if i < k else 1, "It has color" if i < k else "It is white"] for i in range(d)], ["shaded", "not shaded"], "Is the part [shaded]?", f"{r} {g(r)}", f"{d} {w} make 1 whole.", f"{r} more {g(r)}.", "We need:"), BAR([k, "?"], d, answer=r), tb(["Parts", "How many"], [["in 1 whole", f"{d}@1"], ["shaded", f"{k}@2"], ["not shaded", f"{r}@3"]], [f"1 whole is |{d}| {w}.", f"|{k}| {'is' if k == 1 else 'are'} shaded.", f"{d} − {k} = {r}. We need [{r} {g(r)}] more."], f"{d} {w} make 1 whole.", f"{r} more {g(r)}.")], f"how many more {w} make 1 whole", [f"The whole is cut into {d} equal parts: {w}.", f"Count the shaded parts: {k} {g(k)}.", f"{k} and {r} make {d}. We need {r} more {g(r)}."], f"{d} {w} make 1 whole.", [f"{d} {w} make 1 whole.", f"{k} {'is' if k == 1 else 'are'} shaded.", f"{r} more {g(r)}."], f"Counts the shaded {'part' if k == 1 else 'parts'}: {k}.",
             [f"Take {d} fraction pieces: {w}.", "Fill the whole. Count the pieces you add."], ["Shade the parts that are white in a new color.", "Count them."], svg=pic, work=fr("{B} more"), ask="How many parts make the whole?", keep=[OWN, OWN, [{"k": "bar", "rows": [{"lab": "1 whole", "parts": [[1, "", "o" if i < k else "g"] for i in range(d)]}]} if "<rect" in pic else {"k": "pie", "pies": [{"parts": [[1, "", "o" if i < k else "g"] for i in range(d)]}]}, {"k": "eq", "rows": [f"{k} + [{r}] = {d}"]}]]))


def d10():
    R, A, I, E = "Represent numbers to 100", "Add 2-digit and 3-digit numbers", "Measure and estimate in inches and feet", "Add equal groups"
    from defs._yb77 import tens_rods, ld
    from defs.g1_add_equal_groups import towers
    return [tens_ones(R, 7, 3, tens_rods(7, 3, s=17), "How many tens and ones are there?", "Fewer: cover the ones. Count the tens: 10, 20, 30 ...", "Writes 37: mixes up the tens and the ones.", "Count the tens: 7."),
            add(A, 357, 38, "Give the first step: 7 + 8 = 15. Write 5. Exchange 10 ones for 1 ten."),
            on_inch(I, 0, 5, 7, "pencil", "Point: put a finger at 0 and a finger at the end. Read that number."),
            groups_of(E, 5, 3, towers(5, 3, s=44, gap=46), "towers", "cubes", "Pattern first: count in 3s: 3, 6, 9. What comes next?"),
            on_inch(I, 3, 4, 8, "crayon", "Act it out: put 1 finger at 3. Jump 1 inch at a time. Count the jumps."),
            groups_of(E, 7, 5, C(*[5] * 7), "coins", "dirhams", "Fewer: count 3 coins first: 5, 10, 15. Then go on."),
            tens_ones(R, 5, 9, ld(5, 9, h=120, gap=42, r=11), "A line is 1 ten. A dot is 1 one. How many tens and ones are there?", "Say it first: 5 lines is 50. Count on with the dots.", "Counts lines and dots together: 14.", "Count the lines. Each line is 1 ten: 5 tens."),
            add(A, 475, 53, "Smaller: do 75 + 53 first. Then add 400.", story="A shop has 475 pens. It gets 53 more. How many pens does it have now?", what="how many pens the shop has now", unit="pens", end="The shop has 528 pens.")]


def d11():
    N, D, M_, L = "Number line to 100", "Near doubles", "Add money (riyals and dirhams)", "Show measurement data on a line plot"
    from defs._yb19 import shop
    from defs._yb24 import vstack
    return [arrow_at(N, 30, 40, 10, 37, "Point: touch each mark. Say 31, 32, 33 ... Stop at the arrow.", "Writes 7: counts the spaces but does not start at 30.", "1"),
            fast(D, 9, 10, "dbl", "Prerequisite first: 9 + 9 = 18. Then add 1 more."),
            add_money(M_, 3, 35, 5, 40, "Add the money. The top row is QR 3 and 35 dh. The next row is QR 5 and 40 dh.", vstack(M([1, 1, 1], [25, 10]), M([5], [25, 10, 5]), gap=14), "Fewer: add only the dirhams first: 35 + 40. Then add only the riyals."),
            xplot(L, "pencils", 5, 8, [5, 6, 6, 7, 7, 7, 7, 8], 7, "Point: put a finger on 7. Move it up. Count each X."),
            fast(D, 7, 8, "dbl", "Prerequisite first: 7 + 7 = 14. Then add 1 more."),
            add_money(M_, 5, 15, 1, 50, "Dana buys the toy car and the ball. How much money does Dana pay?", shop([("car", "QR 5 and 15 dh"), ("ball", "QR 1 and 50 dh")], s=96, gap=60, fs=26), "Give the first step: 5 riyals and 1 riyal is 6 riyals."),
            xplot(L, "ribbons", 3, 7, [3, 3, 4, 5, 5, 5, 6, 7, 7], None, "Fewer: count the Xs over 3 and 4 first. Then go on."),
            arrow_at(N, 0, 50, 10, 45, "Give the first step: 1 space is 5. Students count back from 50.", "Writes 9: counts in 1s, not in 5s.", "5")]


def d12():
    H, S, W, R = "Hundreds", "Subtract two numbers (no exchange)", "Solve two-step word problems identifying both operations", "Right angles"
    return [hundreds(H, 5, "Pattern first: 100, 200, 300. What comes next?"),
            sub(S, 759, 325, "Give the first step: 9 − 5 = 4 ones. Students do the tens and the hundreds."),
            two_step(W, "A bus has 25 people. 13 people get on. Then 10 people get off. How many people are on the bus now?", 25, "+", 13, "−", 10, steps2(bm("?", [25, 13], W=330, h=50), bm("on the bus", [10, "?"], widths=[10, 28], W=330, h=50)), "how many people are on the bus now", "people", "28 people are on the bus.", "Act it out: use 5 children on a bus. 3 get on. 2 get off.", "People get on, so add.", "People get off, so subtract.", "Stops after step 1: 38."),
            right_abcd(R, [(50, 0), (90, 25), (130, 0), (90, 0)], "Fewer: cover C and D. Check A and B with the corner of a book."),
            two_step(W, "Sara has 17 cards. Ali has 5 more than Sara. How many cards do they have in all?", 17, "+", 5, "+*", 17, bcmp("Sara", 17, "Ali", "?", diff=5, W=360, h=56, wa=17, wb=22), "how many cards they have in all", "cards", "They have 39 cards in all.", "Give the first step: Ali has 17 + 5 = 22. Students add Sara’s cards.", "Ali has 5 more, so add.", "Put them together, so add.", "Adds 17 + 5 = 22 and stops: that is only Ali’s cards."),
            right_shape(R, [(0, 0), (1, 0), (1.55, .9), (0, .9)], [0, 3], 4, "Fewer: check only the 2 corners on the left first.", "", "Says 4: it has 4 corners, but 2 are not square corners."),
            ten_tens(H, 13, "Act it out: put 10 ten rods on a hundred flat. How many are left?"),
            sub(S, 587, 253, "Smaller: do 87 − 53 first. Then 500 − 200.", story="A farm has 587 dates. It sells 253 dates. How many dates are left?", what="how many dates are left", unit="dates", end="334 dates are left.")]


def d13():
    N, A, W, L = "Number line to 1,000", "Add up to four two-digit numbers", "Understand the whole", "Add lengths"
    from defs.g2_understand_the_whole import BAR as FBAR, PIE
    from defs.g2_add_up_to_four_two_digit_numbers import b10
    from defs._g2_w09 import plus
    return [arrow_at(N, 0, 1000, 10, 900, "Point: start at 1,000. Go back 1 space of 100.", "Writes 9: counts the spaces in 1s.", "100"),
            add_many(A, [31, 14, 22], "Fewer: add 31 + 14 first. Then add 22.", pic=plus(b10(31), b10(14), b10(22))),
            make_whole(W, 3, 2, FBAR(3, 2, w=360, h=100), "Point: touch each part. Say shaded or not shaded."),
            add(L, 57, 34, "Give the first step: 7 + 4 = 11 ones. Exchange 10 ones for 1 ten.", story="A red ribbon is 57 cm. A blue ribbon is 34 cm. How long are they in all?", what="how long the 2 ribbons are in all", unit="cm", end="They are 91 cm in all."),
            make_whole(W, 4, 1, PIE(4, 1, r=100), "Act it out: use 4 fraction pieces. Put 1 down. How many more fill the circle?"),
            add(L, 35, 19, "Smaller: 35 + 10 first. Then add 9.", story="A plant is 35 cm tall. It grows 19 cm more. How tall is it now?", what="how tall the plant is now", unit="cm", end="It is 54 cm tall."),
            arrow_at(N, 750, 760, 10, 753, "Point: touch each mark. Say 751, 752, 753. Stop at the arrow.", "Writes 780: counts in 10s, not in 1s.", "1"),
            add_many(A, [15, 25, 13, 21], "Pair it: 1 student adds 15 + 25. 1 student adds 13 + 21. Put them together.", story="4 bags have 15, 25, 13 and 21 dates. How many dates are there in all?", unit="dates", what="how many dates there are in all")]

# ------------------------------------------------------------ days 14 to 18
def packs50(src, n, tier):
    from defs.g2_count_in_50s import packs
    t = 50 * n; seq = ", ".join(str(50 * i) for i in range(1, n + 1))
    return T(tier, P(src, "Each pack has 50 cards. How many cards are there?", f"{t} cards", [NL(0, t + 50, 50, labels="all", jumps=[[50 * i, 50 * i + 50, "+50"] for i in range(n)]), PV(t), BAR([50] * n, "?", answer=t)], "how many cards there are", [f"Count the packs: {n}. Each pack has 50 cards.", f"Count in 50s: {seq}.", f"There are {t} cards."], "2 packs of 50 make 100.", ["Each pack is 50.", f"Count in 50s: {n} packs.", f"There are {t} cards."], f"Writes {n}: counts the packs, not the cards.", [f"Use {n} coins of 50 dirhams for the packs.", "Touch each coin. Count in 50s."], ["Ring 2 packs. Write 100.", "Count the rings and the pack that is left."], svg=packs(n), work=fr("{B} cards"), ask="How many cards are in 1 pack?", keep=[OWN, OWN, with_eq(OWN, f"[{t}] cards", h=240)]))


def one_place(src, a, op, b, pic, tier):
    """add or subtract tens or hundreds: only 1 digit changes"""
    f = (lambda x, y: x + y) if op == "+" else (lambda x, y: x - y); r = f(a, b); p = 2 if b >= 100 else 1; U = 10 ** p; w = PL[p]; A, k = dg(a), b // U; q = f(A[p], k); same = "The tens and the ones" if p == 2 else "The hundreds and the ones"
    st = 1 if op == "+" else -1; J = [[a + st * U * i, a + st * U * (i + 1), f"{op}{U}"] for i in range(k)]; lo, hi = min(a, r) // U * U, -(-max(a, r) // U) * U
    return T(tier, P(src, f"{'Add' if op == '+' else 'Subtract'} {a} {op} {b}.", str(r), [B2(a, op, b), NL(lo, hi, U, labels="ends" if False else sorted({lo, hi, a, r}), jumps=J), tb(["Place", "Digit"], [[PL[i], f"{(q if i == p else A[i])}@{n + 1}"] for n, i in enumerate([p] + [i for i in (2, 1, 0) if i != p])], [f"{A[p]} {w} {op} {k} {w} = |{q}| {w}."] + [f"The {PL[i]} stay the same: |{A[i]}|." for i in (2, 1, 0) if i != p][:1] + [f"The {PL[[i for i in (2, 1, 0) if i != p][1]]} stay the same. The number is [{r}]."], f"{b} is {k} {w}. Only the {w} change.", f"{a} {op} {b} = {r}.")], f"{a} {op} {b}", [f"{b} is {k} {w}. Only the {w} change.", f"{A[p]} {w} {op} {k} {w} = {q} {w}.", f"{same} stay the same. {a} {op} {b} = {r}."], f"{b} has only {w}, so the other digits stay the same.", [f"{b} is {k} {w}.", f"Only the {w} change.", f"The answer is {r}."], f"{'Adds to' if op == '+' else 'Takes from'} the ones: writes {f(a, k)}.",
             [f"Build {a} with base 10 blocks.", f"{'Put in' if op == '+' else 'Take away'} {k} {w}. Count again."], [f"Ring the {w} digit.", f"Change only that digit: {A[p]} {op} {k}."], svg=pic, work=fr("{B}"), ask="Which digit changes?", keep=K(3, f"{a} {op} {b} = [{r}]")))


def count_days(src, name, start, nd, col, tier):
    from defs._yb47 import calendar
    dn = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split()[col]; d1 = (col - start) % 7 + 1; D = list(range(d1, nd + 1, 7)); n = len(D); s_ = ", ".join(map(str, D[:-1])) + f" and {D[-1]}"
    return T(tier, P(src, f"How many {dn}s are in {name}?", f"{n} {dn}s", [{"k": "tenframe", "count": n, "frames": 1}, BAR([1] * n, "?", answer=n), tb([dn, "Date"], [[["first", "second", "third", "fourth", "fifth"][i], f"{name} {d}@{i + 1}"] for i, d in enumerate(D)], [f"{name} |{d}| is a {dn}." for d in D[:-1]] + [f"{name} {D[-1]} is the last one: [{n} {dn}s]."], f"From one {dn} to the next is 7 days.", f"{n} {dn}s.")], f"how many {dn}s are in {name}", [f"Find {dn} at the top.", f"Go down the column: {s_}.", f"Count the dates: {n}. There are {n} {dn}s."], f"From one {dn} to the next is 1 week. That is 7 days.", [f"Find the {dn} column.", "Count the dates in it.", f"There are {n} {dn}s."], "Counts the 7 days at the top: 7.", ["Put a counter on each date in the column.", "Count the counters."], ["Color the column.", "Write 1, 2, 3 ... next to the dates."], svg=calendar(name, start, nd), work=fr("{B} " + dn + "s"), ask=f"Where is {dn}?", keep=K(3, f"[{n}] {dn}s", 300)))


def next_week(src, name, start, nd, d, tier):
    from defs._yb47 import calendar
    e = d + 7
    return T(tier, P(src, f"Today is {name} {d}. What is the date in 1 week?", f"{name} {e}", [NL(0, nd, 1, labels=[0, d, e, nd], jumps=[[d, e, "+7"]]), BAR([d, 7], "?", answer=e), tb(["Find", "Number"], [["today", f"{name} {d}@1"], ["1 week", "7 days@2"], ["in 1 week", f"{name} {e}@3"]], [f"Today is {name} |{d}|.", "1 week is |7| days.", f"{d} + 7 = {e}. The date is [{name} {e}]."], "1 week is 7 days.", f"The date is {name} {e}.")], "the date in 1 week", [f"Find {name} {d} on the calendar.", "1 week is 7 days. Go down 1 row.", f"{d} + 7 = {e}. The date is {name} {e}."], "1 week later is the same day of the week, 1 row down.", ["1 week is 7 days.", f"{d} + 7 = {e}.", f"The date is {name} {e}."], f"Writes {name} {d + 1}: goes on 1 day, not 1 week.", ["Put a finger on the ring.", "Jump 7 days. Say each date."], ["Draw an arrow down from the ring.", f"Write {d} + 7."], svg=calendar(name, start, nd, ring=(d,)), work=fr(name + " {B}"), ask="How many days are in 1 week?", keep=K(3, f"{d} + 7 = [{e}]", 300)))


def equal_g(src, g, e, pic, box, tier):
    return T(tier, P(src, f"What equal groups do the {box} show?", f"{g} equal groups of {e}", [EG(g, e), AR(g, e), tb(["Look at", "How many"], [["groups", f"{g}@1"], ["in each group", f"{e}@2"]], [f"Count the {box}: |{g}| groups.", f"Each one has {e}: [{g} equal groups of {e}]."], "Equal groups have the same number in each group.", f"{g} equal groups of {e}.")], "the number of equal groups", [f"Count the {box}: {g}.", f"Count the dots on each one: {e}. They are the same, so the groups are equal.", f"There are {g} equal groups of {e}."], "Equal groups have the same number in each group.", [f"There are {g} {box}.", f"Each one shows {e}.", f"{g} equal groups of {e}."], f"Writes {e} equal groups of {g}: mixes up the 2 numbers.", [f"Make each group with counters. Put {e} in each one.", "Count the groups."], [f"Draw {g} circles.", f"Put {e} dots in each one."], svg=pic, work=fr("{B} equal groups of {B}"), ask="Is each group the same?", keep=K(3, f"[{g}] equal groups of [{e}]")))


def ring_g(src, t, e, tier):
    g = t // e; r = 17; X = lambda i: 24 + i * 44
    pic = svg._svg(48 + 44 * (t - 1), 50, "".join(f'<circle cx="{X(i)}" cy="25" r="{r}" fill="#2f86d6" stroke="#222" stroke-width="2.2"/>' for i in range(t))); f = " + ".join([str(e)] * g)
    return T(tier, P(src, f"There are {t} counters. Ring groups of {e}. How many groups are there?", f"{g} groups", [EG(g, e), AR(g, e), NL(0, t, e, labels="all", jumps=[[e * i, e * i + e, f"+{e}"] for i in range(g)])], f"how many groups of {e} there are", [f"Ring {e} counters. That is 1 group.", f"Go on: {', '.join(str(e * i) for i in range(1, g + 1))}. All {t} counters are in a ring.", f"Count the rings: {g}. There are {g} groups of {e}."], "Equal groups have the same number in each group.", [f"Put {e} in each group.", f"Use all {t} counters.", f"There are {g} groups."], f"Writes {e}: that is how many are in each group.", [f"Take {t} counters.", f"Make groups of {e}. Count the groups."], [f"Draw a ring around each {e} counters.", "Write a number under each ring."], svg=pic, work=fr("{B} groups of " + str(e)), ask="How many go in each group?", keep=[OWN, {"k": "grp", "n": g, "each": e}, [{"k": "grp", "n": g, "each": e, "ring": 1} if False else {"k": "grp", "n": g, "each": e}, {"k": "eq", "rows": [f"[{g}] groups of {e}"]}]]))


def d14():
    F, A, Y, E = "Count in 50s", "Add and subtract 10s", "Years, months and days", "Make equal groups"
    from defs._yb15 import plus_rods, pvs
    from defs._yb18 import dice
    row3 = svg.side_by_side(*[dice(5, s=92)] * 3, gap=46)
    return [packs50(F, 7, "Fewer: count 2 packs first. 50 and 50 is 100."),
            one_place(A, 135, "+", 40, NC(plus_rods(1, 3, 5, 4, s=9)), "Give the first step: 40 is 4 tens. 3 tens + 4 tens = 7 tens."),
            count_days(Y, "July", 4, 31, 4, "Point: put a finger on Thursday. Move it down. Count each date."),
            equal_g(E, 3, 5, NC(row3), "dice", "Say it first: 3 dice. Each one shows 5."),
            one_place(A, 379, "−", 50, svg.base10_hto(3, 7, 9, s=10), "Act it out: build 379. Take away 5 ten rods. Count the rods that are left."),
            next_week(Y, "May", 6, 31, 5, "Point: put a finger on the ring. Go down 1 row."),
            ring_g(E, 15, 3, "Partly done: ring the first 2 groups. Students ring the others."),
            count_in(F, 50, 550, [2, 3, 5], 6, "Pattern first: 550, 600. How much more is 600 than 550?")]


def parts_of(src, n, a, given, tier):
    """a 2-digit number and 2 parts; given: the first part is printed"""
    b = n - a; t, o = n // 10, n % 10; k = a // 10; s_ = b == o
    return T(tier, P(src, f"Break apart {n} into tens and ones." if s_ else f"Break apart {n}. One part is {a}. Find the other part.", f"{a} and {b}" if not given else str(b), [PWT(n, [a, b], 1), BAR([a, "?"], n, answer=b), NL(0, 10 * t + 10, 10, labels=sorted({0, a, n, 10 * t + 10}), jumps=[[a, n, f"+{b}"]]) if not s_ else AC(n)], f"the {'parts' if not given else 'other part'} of {n}", [f"{n} has {t} tens and {o} ones."] + ([f"{t} tens is {a}. {o} ones is {b}.", f"{n} = {a} + {b}. The parts are {a} and {b}."] if s_ else [f"{a} is {k} tens. Take {k} tens away: {t - k} tens and {o} ones are left.", f"{t - k} tens and {o} ones is {b}. The other part is {b}."]), f"The parts add up to {n}.", [f"{n} is {t} tens and {o} ones."] + ([f"{t} tens is {a}.", f"The parts are {a} and {b}."] if s_ else [f"Take {k} tens away.", f"The other part is {b}."]), f"Writes {t} and {o}: {t} tens is {a}, not {t}." if s_ else f"Writes {o}: forgets the {t - k} tens that are left.", [f"Build {n} with ten rods and ones cubes.", "Put it in 2 groups."], ["Draw a line for each ten and a dot for each one.", "Ring the first part."], svg=hstack(svg.base10(t, o, s=13), pwe(n, [a if given else None, None]), gap=40), work="", ask="How many tens are there?", keep=K(3, f"{n} = {a} + [{b}]" if given else f"{n} = [{a}] + [{b}]")))


def jump_line(src, a, op, b, lo, hi, tier):
    from defs._g2_numberline import ones_line
    s = 1 if op == "+" else -1; r = a + s * b; t, o = b // 10, b % 10; pts = [a + s * 10 * i for i in range(t + 1)]; m = pts[-1]
    J = [[x, x + s * 10, f"{op}10"] for x in pts[:-1]]; L = {"k": "line", "lo": lo, "hi": hi, "step": 5, "lab": 10}; w = "forward" if s > 0 else "back"; jt = f"{op}{o}"
    return T(tier, P(src, f"Find {a} {op} {b}. Draw jumps of 10 and 1.", str(r), [NL(lo, hi, 5, labels=sorted({lo, a, m, r, hi}), jumps=J + [[m, r, jt]]), COL("+" if s > 0 else "-", a, b), tb(["Jump", "Land on"], [[f"{op}10", f"{x}@{i + 1}"] for i, x in enumerate(pts[1:])] + [[jt, f"{r}@{t + 1}"]], [f"Jump {w} 10: |{x}|." for x in pts[1:]] + [f"Jump {w} {o}: [{r}]."], "Jump the tens first. Then jump the ones.", f"{a} {op} {b} = {r}.")], f"{a} {op} {b}", [f"{b} is {t} tens and {o} ones. Start at {a}.", f"Jump {w} {t} tens: {', '.join(map(str, pts[1:]))}.", f"Jump {w} {o} ones: {', '.join(str(m + s * i) for i in range(1, o + 1))}. {a} {op} {b} = {r}."], "The tens and the ones can be separate jumps.", ["Jump the tens first.", "Then jump the ones.", f"We land on {r}."], f"Jumps only the tens and stops at {m}.", [f"Put a finger on {a}.", f"Jump {t} tens. Then jump {o} ones."], ["Draw a big jump for each ten.", "Draw a small jump for each one."], svg=ones_line(lo, hi, dots=[a]), work=fr(f"{a} {op} {b} = " + "{B}"), ask="Do we jump forward or back?",
             keep=[dict(L, pts=[[a, str(a), "b"]]), dict(L, jumps=J), [dict(L, jumps=J + [[m, r, jt]]), {"k": "eq", "rows": [f"{a} {op} {b} = [{r}]"]}]]))


def bar_missing(src, heads, cats, vals, i, step, top, unit, tier):
    from defs._yb55 import bar_graph, ttable
    v = vals[i]; half = v % step; near_ = f"halfway between {v - 1} and {v + 1}" if half else ""
    pic = svg.side_by_side(ttable(list(heads), [[c, x] for c, x in zip(cats, vals)], w0=130, w=130, rh=50, fs=26), bar_graph(cats, [None if k == i else x for k, x in enumerate(vals)], top, step, H=240, cw=80, gap=26), gap=30)
    return T(tier, P(src, f"Draw the bar for {cats[i]}. What number does it go up to?", str(v), [NL(0, top, 1, labels="all", jumps=[[0, v, f"{v}"]]), tb([heads[0], heads[1]], [[c, f"{x}@1" if k == i else str(x)] for k, (c, x) in enumerate(zip(cats, vals))], [f"Find {cats[i]} in the table. The bar goes up to [{v}]."], "The table gives the number for each bar.", f"The bar goes up to {v}."), SB([[f"{c}: {x}", 0 if k == i else 1, f"The {c} bar is not on the graph" if k == i else f"The {c} bar is on the graph"] for k, (c, x) in enumerate(zip(cats, vals))], ["draw this bar", "on the graph"], "Is the [bar] on the graph?", str(v), "The table gives the number for each bar.", f"The bar goes up to {v}.", "Bar:")], f"the bar for {cats[i]}", [f"Find {cats[i]} in the table: {v}.", f"The scale goes up in {step}s. " + (f"{v} is {near_}." if half else f"Find {v} on the scale."), f"Draw the bar for {cats[i]} up to {v}. Make it as wide as the others."], "The top of the bar shows the number in the table.", [f"The table says {v}.", f"The scale goes up in {step}s.", f"The bar goes up to {v}."], (f"Draws the bar up to {v + 1}: does not stop between the lines." if half else f"Reads the wrong row: draws the bar up to {vals[i - 1]}."), ["Build the bar with cubes. 1 cube is " + ("1 child." if unit == "children" else "1."), "Put it next to the other bars."], [f"Put a small line at {v} on the scale.", "Use a ruler to draw the top of the bar."], svg=pic, work=fr("up to {B}"), ask="Where do we find the number?", keep=[OWN, OWN, [{"k": "chart", "cats": cats, "vals": vals, "max": top, "step": step}, {"k": "eq", "rows": [f"{cats[i]}: [{v}]"]}]]))


def sub_money(src, r1, d1, r2, d2, prompt, pic, tier):
    q, d = r1 - r2, d1 - d2; A = f"{q} riyals and {d} dirhams"
    return T(tier, P(src, prompt, A, [tb(["Money", "Left"], [["riyals", f"{q}@1"], ["dirhams", f"{d}@2"], ["in all", f"{A}@3"]], [f"Take away the riyals: {r1} − {r2} = |{q}|.", f"Take away the dirhams: {d1} − {d2} = |{d}|.", f"[{A}] are left."], "Riyals from riyals. Dirhams from dirhams.", f"{A} are left."), CN(*split_money(q, d)), SB([[f"QR {r1}", 0, "It is riyals"], [f"{d1} dh", 1, "It is dirhams"], [f"QR {r2}", 0, "It is riyals"], [f"{d2} dh", 1, "It is dirhams"]], ["riyals", "dirhams"], "Is it [riyals] or [dirhams]?", A, "Riyals from riyals. Dirhams from dirhams.", f"{A} are left.", "Left:")], "how much money is left", [f"Take away the riyals: {r1} − {r2} = {q}.", f"Take away the dirhams: {d1} − {d2} = {d}.", f"There are {q} riyals and {d} dirhams left."], "Take riyals from riyals. Take dirhams from dirhams.", ["Take away the dirhams first.", "Then take away the riyals.", f"{A} are left."], f"Adds: {r1} + {r2} = {r1 + r2} riyals.", [f"Make QR {r1} and {d1} dh with play money.", "Take away the money that is paid."], ["Write R and D at the top of 2 columns.", "Subtract in each column."], svg=pic, work=fr("{S} riyals and {S} dirhams"), ask="Does money go away or come?", keep=K(3, f"[{q}] riyals and [{d}] dirhams", 260)))


def d15():
    B, L, C_, M_ = "Break apart numbers to 100", "Add and subtract within 100 on a number line (jumps of tens and ones)", "Draw bar charts", "Subtract money (riyals and dirhams)"
    from defs._yb19 import shop
    return [parts_of(B, 75, 70, False, "Point: touch the ten rods. Count 10, 20, 30 ... Then touch the ones."),
            jump_line(L, 35, "+", 24, 30, 70, "Partly done: draw the 2 jumps of 10. Students draw the 4 jumps of 1."),
            bar_missing(C_, ("Pet", "Children"), ["Cat", "Bird", "Fish"], [3, 7, 5], 2, 1, 8, "children", "Point: put a finger on Fish in the table. Then find that number on the scale."),
            sub_money(M_, 6, 75, 2, 30, "Noor has QR 6 and 75 dh. She pays QR 2 and 30 dh. How much money is left?", M([5, 1], [50, 25]), "Give the first step: 6 riyals − 2 riyals = 4 riyals."),
            jump_line(L, 87, "−", 32, 50, 90, "Give the first step: start at 87. Jump back 10 to 77."),
            sub_money(M_, 7, 80, 3, 45, "Ali has QR 7 and 80 dh. He buys the ball. How much money is left?", shop([("ball", "QR 3 and 45 dh")], s=110, fs=28), "Fewer: do only the dirhams first: 80 − 45. Then do the riyals."),
            parts_of(B, 53, 30, True, "Act it out: build 53. Move 3 ten rods away. What is left?"),
            bar_missing(C_, ("Way", "Children"), ["Bus", "Car", "Walk"], [4, 9, 7], 2, 2, 10, "children", "Say it first: the scale goes 2, 4, 6, 8, 10. Where is 7?")]


def closer(src, a, b, v, tier):
    from defs._g2_numberline import nl
    m = (a + b) // 2; A = a if v < m else b; O = b if v < m else a; p, q = abs(v - A), abs(v - O)
    return T(tier, P(src, f"Is {v} closer to {a} or {b}?", str(A), [NL(a, b, 10, labels=[a, m, b], marks=[v]), tb(["From", "How far"], [[f"{v} to {A}", f"{p}@1"], [f"{v} to {O}", f"{q}@2"], ["closer to", f"{A}@3"]], [f"From {v} to {A} is |{p}|.", f"From {v} to {O} is |{q}|.", f"{p} is less than {q}, so {v} is closer to [{A}]."], f"Halfway is {m}. Look at each side of it.", f"{v} is closer to {A}."), CMPB(str(O), q, str(A), p) if False else NL(a, b, 10, labels=[a, v, b], jumps=[[v, A, str(p)], [v, O, str(q)]])], f"the hundred that is closer to {v}", [f"Halfway between {a} and {b} is {m}.", f"{v} is {'before' if v < m else 'after'} halfway.", f"{v} is {p} from {A} and {q} from {O}. It is closer to {A}."], f"Numbers {'before' if v < m else 'after'} halfway are closer to {A}.", [f"Halfway is {m}.", f"{v} is {'before' if v < m else 'after'} halfway.", f"It is closer to {A}."], f"Circles {O}: does not look at halfway.", [f"Stand at {v} on a floor number line.", f"Count the steps to {a} and to {b}."], [f"Mark halfway: {m}.", f"Draw a jump from {v} to {a} and from {v} to {b}."], svg=nl(a, b, 10, labels="ends", arrows=[(v, str(v))], W=760, fs=24), work=choices([str(a), str(b)]), ask="What number is halfway?", keep=[{"k": "line", "lo": a, "hi": b, "step": 10, "lab": "ends", "half": m}, {"k": "line", "lo": a, "hi": b, "step": 10, "lab": "ends", "half": m, "pts": [[v, str(v), "b"]]}, OWN]))


def halfway(src, a, b, tier):
    from defs._g2_numberline import nl
    m = (a + b) // 2; h = m - a
    return T(tier, P(src, f"What number is halfway between {a} and {b}?", str(m), [NL(a, b, 50, labels=[a, m, b], jumps=[[a, m, f"+{h}"], [b, m, f"−{h}"]]), BAR([h, h], b - a) if False else tb(["Step", "Number"], [[f"{a} to {b}", f"{b - a}@1"], ["half of it", f"{h}@2"], ["halfway", f"{m}@3"]], [f"From {a} to {b} is |{b - a}|.", f"Half of {b - a} is |{h}|.", f"{a} + {h} = {m}. Halfway is [{m}]."], "Halfway is the same far from the 2 ends.", f"Halfway is {m}."), PV(m)], f"the number halfway between {a} and {b}", [f"From {a} to {b} is {b - a}.", f"Half of {b - a} is {h}.", f"{a} + {h} = {m}. Halfway is {m}."], "Halfway is the same far from the 2 ends.", [f"From {a} to {b} is {b - a}.", f"Half of it is {h}.", f"Halfway is {m}."], f"Writes {b - a}: that is how far it is from {a} to {b}.", ["Fold a strip of paper in half.", f"Write {a} and {b} at the ends. Write the middle number."], [f"Jump 100 from {a}. Jump back 100 from {b}.", "Look where the jumps meet."], svg=nl(a, b, 2, labels="ends", arrows=[(m, None)], W=760, fs=24), work="", ask="Is it the same far from each end?", keep=[OWN, OWN, DONE]))


def off_cm(src, a, n, long, thing_, tier):
    from defs._yb16 import on_ruler
    e = a + n
    return T(tier, P(src, f"The {thing_} does not start at 0. How long is it?", f"{n} cm", [{"k": "ruler", "unit": "cm", "length": long, "start": a, "end": e, "object": thing_}, BAR([a, "?"], e, answer=n), tb(["Look at", "Number"], [["start", f"{a}@1"], ["end", f"{e}@2"], ["length", f"{n} cm@3"]], [f"The {thing_} starts at |{a}|.", f"It ends at |{e}|.", f"{e} − {a} = {n}. It is [{n} cm] long."], "The length is the end number take away the start number.", f"It is {n} cm long.")], f"how long the {thing_} is", [f"The {thing_} starts at {a}.", f"It ends at {e}.", f"{e} − {a} = {n}. The {thing_} is {n} cm long."], "The length is from the start to the end.", [f"It starts at {a}.", f"Subtract: {e} − {a}.", f"It is {n} cm long."], f"Writes {e}: reads only the end.", [f"Put a strip on a ruler. Start at {a}. End at {e}.", "Move it to 0. Read the end again."], ["Draw a jump for each centimeter.", "Count the jumps."], svg=NC(on_ruler(n, n=long, kind=thing_, mm=False, ppc=48, h=30, start=a)), work=fr("{B} cm"), ask="Where does it start?", keep=K(3, f"{e} − {a} = [{n}] cm")))


def hours(src, h, back, prompt, what, end, tier, wrong):
    """1 day is 24 hours: add h more hours, or take h hours away"""
    r = 24 - h if back else 24 + h; o = "−" if back else "+"
    return T(tier, P(src, prompt, f"{r} hours", [BAR([h, "?"], 24, answer=r) if back else BAR([24, h], "?", answer=r), NL(0, 30, 1, labels=[0, 24, r, 30] if not back else [0, r, 24, 30], jumps=[[24, r, f"{o}{h}"]]), tb(["Part", "Hours"], [["1 day", "24@1"], ["take away" if back else "more", f"{h}@2"], ["answer", f"{r}@3"]], ["1 day is |24| hours.", f"{'Take away' if back else 'Add'} |{h}| hours.", f"24 {o} {h} = [{r}] hours."], "1 day is 24 hours.", end)], what, ["1 day is 24 hours.", f"{'Take away' if back else 'Add'} {h} hours: 24 {o} {h}.", f"24 {o} {h} = {r}. {end}"], "1 day is 24 hours.", ["1 day is 24 hours.", f"24 {o} {h} = {r}.", f"It is {r} hours."], wrong, ["Use 24 cubes for 1 day.", f"{'Take away' if back else 'Put'} {h} cubes{'' if back else ' next to them'}. Count."], ["Draw a long bar for 1 day. Write 24.", f"{'Cut off' if back else 'Add'} a small part for {h} hours."], svg=bm("1 day", [h, "?"], widths=[h, r], W=560, h=62) if back else bm("?", ["1 day", h], widths=[24, 5], W=560, h=62), work=fr("{B} hours"), ask="How many hours are in 1 day?", keep=[OWN, OWN, with_eq(OWN, f"24 {o} {h} = [{r}]", h=250)]))


def d16():
    E, A, S, D = "Estimate on a number line to 1,000", "Add and subtract 100s", "Subtract lengths", "Days and hours"
    return [closer(E, 700, 800, 730, "Give the first step: halfway between 700 and 800 is 750."),
            one_place(A, 357, "+", 400, hstack(svg.base10_hto(3, 5, 7, s=6), plus_sign(), svg.base10_hto(4, 0, 0, s=6), gap=14), "Say it first: 3 hundreds and 4 hundreds is 7 hundreds."),
            sub(S, 75, 48, "Give the first step: exchange 1 ten. 15 − 8 = 7 ones.", story="A green ribbon is 75 cm. Dana cuts off 48 cm. How much ribbon is left?", what="how much ribbon is left", unit="cm", end="27 cm of ribbon is left."),
            hours(D, 3, False, "A trip is 1 day and 3 hours. How many hours is the trip?", "how many hours the trip is", "The trip is 27 hours.", "Prerequisite first: 1 day is 24 hours. Then count on 3 more.", "Adds 1 + 3 = 4: does not change 1 day to 24 hours."),
            one_place(A, 935, "−", 600, svg.base10_hto(9, 3, 5, s=5), "Act it out: build 935. Take away 6 hundred flats."),
            hours(D, 9, True, "Noor sleeps 9 hours each day. How many hours of the day is Noor awake?", "how many hours Noor is awake", "Noor is awake for 15 hours.", "Give the first step: 1 day is 24 hours. Take away 9.", "Uses 12 hours for 1 day: 12 − 9 = 3."),
            halfway(E, 500, 700, "Smaller: what is halfway between 5 and 7? Then use hundreds."),
            off_cm(S, 3, 7, 12, "marker", "Act it out: put 1 finger at 3. Jump 1 cm at a time to 10. Count the jumps.")]


def plus_sign():
    return svg._svg(40, 60, '<text x="20" y="44" font-family="Andika, sans-serif" font-size="44" font-weight="700" text-anchor="middle">+</text>')


def bond20(src, a, pic, prompt, tier):
    b = 20 - a; f = a + 10 if a < 10 else a - 10; g = 10 - a % 10
    return T(tier, P(src, prompt, str(b), [TF(a, b), PWT(20, [a, b], 1), NL(0, 20, 1, labels="all", jumps=[[a, 20, f"+{b}"]] if a > 10 else [[a, 10, f"+{10 - a}"], [10, 20, "+10"]])], f"the number that makes 20 with {a}", [f"The whole is 20. One part is {a}.", f"{a % 10} and {g} make 10, so {a} and {b} make 20.", f"{a} + {b} = 20. The missing part is {b}."], "The number bonds to 10 help with the number bonds to 20.", [f"{a % 10} and {g} make 10.", f"So {a} and {b} make 20.", f"The missing part is {b}."], f"Writes {b + 10}: {a} + {b + 10} is {a + b + 10}, not 20." if a > 10 else f"Writes {g}: {a} + {g} is only {a + g}.", [f"Put {a} counters on 2 ten frames.", "Fill the empty places. Count the new counters."], ["Draw 2 ten frames.", f"Draw {a} red dots. Draw blue dots to fill the frames."], svg=pic, work=fr(f"{a} + " + "{B} = 20"), ask="How many make a full 20?", keep=K(3, f"{a} + [{b}] = 20")))


def across(src, a, op, b, via, tier, wrong):
    """add or subtract tens across a hundred, with 2 jumps on a line"""
    from defs._w07_g2 import enl
    s = 1 if op == "+" else -1; r = a + s * b; j1 = abs(via - a); j2 = b - j1; w = "forward" if s > 0 else "back"; J = [(a, via, f"{op}{j1}"), (via, r, f"{op}{j2}")]
    A, D_ = a // 10, b // 10; sp = [[a, via, f"{op}{j1}"], [via, r, f"{op}{j2}"]]; lo, hi = min(a, r), max(a, r); L = {"k": "line", "lo": lo, "hi": hi, "step": 10, "lab": [a, via, r]}
    return T(tier, P(src, f"Use the jumps to {'add' if s > 0 else 'subtract'}: {a} {op} {b}.", str(r), [NL(lo, hi, 10, labels=sorted({a, via, r}), jumps=sp), COL("+" if s > 0 else "-", a, b), tb(["Jump", "Land on"], [[f"{op}{j1}", f"{via}@1"], [f"{op}{j2}", f"{r}@2"]], [f"{a} {op} {j1} = |{via}|.", f"{via} {op} {j2} = [{r}]."], "Jump to the hundred first. Then jump the other tens.", f"{a} {op} {b} = {r}.")], f"{a} {op} {b}", [f"Start at {a}. Break {b} into {j1} and {j2}.", f"Jump {w} {j1}: {a} {op} {j1} = {via}.", f"Jump {w} {j2} more: {via} {op} {j2} = {r}. The answer is {r}."], f"{b} is the same as {j1} and {j2}.", [f"First jump {j1}, to {via}.", f"Then jump {j2} more.", f"The answer is {r}."], wrong, [f"Build {a} with base 10 blocks.", f"{'Put in' if s > 0 else 'Take away'} {D_} ten rods. Exchange when you need to."], ["Draw the line and the 2 jumps.", "Write each number that you land on."], svg=enl([a, via, r], jumps=J, boxes=[r], Wd=620), work="", ask="Which hundred do we cross?", keep=[OWN, OWN, [dict(L, jumps=sp, ring=[r]), {"k": "eq", "rows": [f"{a} {op} {b} = [{r}]"]}]]))


def pic_draw(src, head, cats, vals, i, tl, tier):
    from defs._yb52 import pictogram
    v = vals[i]; g = dict(cats=cats, vals=[None if k == i else x for k, x in enumerate(vals)], key="1 child", head=head, slots=max(vals), given=[("t", x) if tl else x for x in vals], ghead="Tally" if tl else "Number")
    how = f"1 group of 5 and {v - 5} more is {v}" if tl and v > 5 else f"The number is {v}"
    return T(tier, P(src, f"Draw the circles for {cats[i]}. How many circles do we draw?", f"{v} circles", [NL(0, 10, 1, labels="all", jumps=[[0, 5, "+5"], [5, v, f"+{v - 5}"]]), tb([head[0], "Circles"], [[c, f"{x}@1" if k == i else str(x)] for k, (c, x) in enumerate(zip(cats, vals))], [f"{cats[i]} has {v} children: draw [{v} circles]."], "1 circle is 1 child.", f"Draw {v} circles."), SB([[f"{c}: {x}", 0 if k == i else 1, f"The {c} row has no circles" if k == i else f"The {c} row has {x} circles"] for k, (c, x) in enumerate(zip(cats, vals))], ["draw circles", "done"], "Is the row [empty]?", f"{v} circles", "1 circle is 1 child.", f"Draw {v} circles.", "Draw:")], f"how many circles we draw for {cats[i]}", [f"Look at the key: 1 circle is 1 child.", f"Read the {'tally marks' if tl else 'number'} for {cats[i]}. {how}.", f"1 circle for each child: draw {v} circles."], "1 circle is 1 child, so the number of circles is the number of children.", ["1 circle is 1 child.", f"{cats[i]} has {v} children.", f"Draw {v} circles."], (f"Counts the group of 5 as 4: draws {v - 1} circles." if tl else f"Looks at the wrong row: draws {vals[i - 1]} circles."), [f"Put {v} counters in the row.", "Put them in a straight line. Count them."], ["Write the number next to the row.", "Draw 1 circle at a time. Count as you draw."], svg=NC(pictogram(**g)).replace(' data-write="1"', ""), work=fr("{B} circles"), ask="What does 1 circle show?", keep=[OWN, OWN, [{"k": "tab", "head": [head[0], "\u00a0" * 14 + head[1] + "\u00a0" * 14], "rows": [[c, "⬤ " * x] for c, x in zip(cats, vals)], "first": 1}, {"k": "eq", "rows": [f"[{v}] circles"]}]]))


def longer(src, n1, a, n2, b, unit, tier, more=None):
    """how much longer (b known), or the longer one when it is `more` longer"""
    if more is None:
        d = b - a; pr = f"The {n1} is {a} {unit}. The {n2} is {b} {unit}. How much longer is the {n2}?"; r = d; pic = bcmp(n1, a, n2, b, diff="?", W=420, h=56)
        wd = col_words("−", b, a, f"The {n2} is {d} {unit} longer."); st = [f"Find the difference between the 2 bars: {b} − {a}."] + wd
        tl = [COL("-", b, a), CMPB(n2, b, n1, a), BAR([a, "?"], b, answer=d)]; e = f"{b} − {a} = [{d}] {unit}"; w = f"Adds: {b} + {a} = {b + a} {unit}."; say = ["Longer by means the difference.", f"Subtract: {b} − {a}.", f"It is {d} {unit} longer."]
    else:
        r = a + more; pr = f"The {n1} is {a} {unit}. The {n2} is {more} {unit} longer. How long is the {n2}?"; pic = bcmp(n1, a, n2, "?", diff=more, W=420, h=56, wa=a, wb=r)
        st = [f"The {n2} is longer, so add: {a} + {more}."] + col_words("+", a, more, f"The {n2} is {r} {unit}."); tl = [COL("+", a, more), B2(a, "+", more), BAR([a, more], "?", answer=r)]; e = f"{a} + {more} = [{r}] {unit}"; w = f"Subtracts: {a} − {more} = {a - more} {unit}."; say = [f"The {n2} is longer, so add.", f"{a} + {more} = {r}.", f"It is {r} {unit} long."]
    return T(tier, P(src, pr, f"{r} {unit}", tl, f"how {'much longer' if more is None else 'long'} the {n2} is", st, "The 2 bars start at the same place. The extra part is the difference.", say, w, ["Make the 2 lengths with cubes or strips.", "Put them side by side. Look at the extra part."], ["Draw 2 bars that start at the same place.", "Write the numbers. Put ? where we do not know."], svg=pic, work=fr("{B} " + unit), ask="Which one is longer?", keep=K(len(st), e, 250)))


def d17():
    B, A, G, L = "Find and make number bonds to 20", "Add 10s across a 100", "Draw picture graphs (1-1)", "Solve 'longer by' problems using bar models"
    from defs.k_find_and_make_number_bonds_to_20 import TF20
    return [bond20(B, 13, TF20(13), "How many more make 20?", "Prerequisite first: 3 and 7 make 10. Then look at 13."),
            across(A, 370, "+", 60, 400, "Point: put a finger on 370. Follow the jump to 400. Then jump 30 more.", "Writes 3130: puts 13 tens in the tens place."),
            pic_draw(G, ("Way", "Number of children"), ["Bus", "Car", "Walk"], [5, 9, 3], 1, True, "Fewer: draw 5 circles for the group of 5 first. Then draw 4 more."),
            longer(L, "string", 35, "ribbon", 53, "cm", "Give the first step: 3 ones are not enough to take 5. Exchange 1 ten."),
            across(A, 593, "+", 40, 603, "Give the first step: 593 + 10 = 603. Then add 30 more.", "Writes 533: forgets that 13 tens is 1 hundred and 3 tens."),
            pic_draw(G, ("Drink", "Number of children"), ["Milk", "Water", "Juice"], [3, 5, 7], 2, False, "Point: find Juice. Read the number. Draw 1 circle for each child."),
            longer(L, "chair", 45, "table", 0, "cm", "Say it first: the table is longer, so its number is greater.", more=19),
            bond20(B, 9, bm(20, [9, "?"], W=520, h=66), "The whole is 20. Find the missing part.", "Smaller: 9 and 1 make 10. Then 10 more make 20.")]


def rd(q, d): return f"{q} {'riyal' if q == 1 else 'riyals'} and {d} dirhams"


def to_rd(src, coins, tier):
    n = sum(coins); q, d = divmod(n, 100); up = [sum(coins[:i + 1]) for i in range(len(coins))]
    return T(tier, P(src, "How much money is there? Write it in riyals and dirhams.", rd(q, d), [CN([], coins), BAR([100, "?"], n, answer=d), tb(["Money", "Number"], [["all the coins", f"{n} dirhams@1"], [f"{q} riyal", "100 dirhams@2"], ["left", f"{d} dirhams@3"]], [f"Count the coins: |{n}| dirhams.", "|100| dirhams make 1 riyal.", f"{n} − 100 = {d}: [{rd(q, d)}]."], "100 dirhams make 1 riyal.", f"{rd(q, d)}.")], "the money in riyals and dirhams", [f"Count the coins: {', '.join(map(str, up))}. That is {n} dirhams.", "100 dirhams make 1 riyal.", f"{n} is 100 and {d}. That is {rd(q, d)}."], "100 dirhams make 1 riyal.", [f"There are {n} dirhams.", "100 dirhams make 1 riyal.", f"{rd(q, d)}."], f"Writes {n} riyals: the coins are dirhams.", ["Use play coins. Make a group of 100 dirhams.", "Exchange the group for 1 riyal."], ["Ring the coins that make 100.", "Write 1 riyal next to the ring."], svg=C(*coins), work=fr("{S} riyal and {S} dirhams"), ask="How many dirhams make 1 riyal?", keep=K(3, f"[{q}] riyal and [{d}] dirhams", 240)))


def to_dh(src, q, d, notes, coins, tier):
    n = 100 * q + d
    return T(tier, P(src, "How much money is there in dirhams?", f"{n} dirhams", [CN(notes, coins), BAR([100 * q, d], "?", answer=n), tb(["Money", "Dirhams"], [[f"{q} riyals", f"{100 * q}@1"], [f"{d} dirhams", f"{d}@2"], ["in all", f"{n}@3"]], [f"{q} riyals is |{100 * q}| dirhams.", f"The coin is |{d}| dirhams.", f"{100 * q} + {d} = [{n}] dirhams."], "1 riyal is 100 dirhams.", f"{n} dirhams.")], "the money in dirhams", ["1 riyal is 100 dirhams.", f"{q} riyals is {100 * q} dirhams.", f"{100 * q} + {d} = {n}. There are {n} dirhams."], "1 riyal is 100 dirhams.", ["1 riyal is 100 dirhams.", f"{q} riyals is {100 * q} dirhams.", f"There are {n} dirhams."], f"Writes {q}{d}: 1 riyal is 100 dirhams, not 10.", ["Exchange each riyal note for 100 dirhams.", "Count the hundreds. Then add the coin."], ["Write 100 under each riyal note.", "Add the numbers."], svg=M(notes, coins), work=fr("{B} dirhams"), ask="How many dirhams is 1 riyal?", keep=K(3, f"{100 * q} + {d} = [{n}]", 240)))


def tally_read(src, cats, vals, i, tier):
    """i: the row to read, or None for all the children"""
    from defs.g2_collect_and_represent_data import tchart
    a = i is None; v = sum(vals) if a else vals[i]; s_ = " + ".join(map(str, vals)); u1 = vals[0] + vals[1]
    st = [f"Count each row: {vals[0]}, {vals[1]} and {vals[2]}.", f"Add the first 2 rows: {vals[0]} + {vals[1]} = {u1}.", f"{u1} + {vals[2]} = {v}. There are {v} children in all."] if a else [f"Find the row for {cats[i]}.", f"1 group of 5 and {v - 5} more: 5 + {v - 5} = {v}.", f"{v} children chose {cats[i].lower()}."]
    return T(tier, P(src, "How many children are there in all?" if a else f"How many children chose {cats[i].lower()}?", f"{v} children", [{"k": "tally", "cats": cats, "counts": vals}, BAR(vals, "?", answer=v) if a else NL(0, 10, 1, labels="all", jumps=[[0, 5, "+5"], [5, v, f"+{v - 5}"]]), tb(["Choice", "Children"], [[c, f"{x}@1" if a or k == i else str(x)] for k, (c, x) in enumerate(zip(cats, vals))] + ([["in all", f"{v}@2"]] if a else []), ["Count |each row|.", f"{s_} = [{v}]. There are {v} children."] if a else [f"The {cats[i]} row: 5 + {v - 5} = [{v}] children."], "A group of tally marks is 5.", f"{v} children.")], "how many children there are in all" if a else f"how many children chose {cats[i].lower()}", st, "The mark that goes across makes a group of 5.", ["Count every row.", "In all, so add.", f"There are {v} children."] if a else ["1 group is 5.", f"Count on {v - 5} more.", f"{v} children chose {cats[i].lower()}."], f"Adds only 2 rows: {u1}." if a else f"Counts the group of 5 as 4: writes {v - 1}.", ["Make each tally mark with a stick.", "Put 5 sticks in a group. Count."], ["Write 5 under each group.", "Write the total next to each row."], svg=tchart([(c, x, None) for c, x in zip(cats, vals)], total=False), work=fr("{B} children"), ask="How many marks are in 1 group?", keep=K(3, f"{s_} = [{v}]" if a else f"5 + {v - 5} = [{v}]", 260)))


def cube_wall(src, w, h, tier):
    from defs._cc_b6 import cubes
    n = w * h; f = " + ".join([str(w)] * h)
    return T(tier, P(src, "How many cubes make this shape?", f"{n} cubes", [AR(h, w), BAR([w] * h, "?", answer=n), NL(0, n, w, labels="all", jumps=[[w * i, w * i + w, f"+{w}"] for i in range(h)])], "how many cubes make the shape", [f"Count the rows of cubes: {h}.", f"Count the cubes in 1 row: {w}.", f"{f} = {n}. The shape has {n} cubes."], "Every row has the same number of cubes. No cube is hidden.", [f"There are {h} rows.", f"Each row has {w} cubes.", f"There are {n} cubes."], "Counts the squares on the top and the side too. Count each cube 1 time.", [f"Build the shape with cubes. Make {h} rows of {w}.", "Take it apart. Count the cubes."], ["Put a dot on the front of each cube.", "Write the number of cubes next to each row."], svg=cubes([(0, 0, 0, w, 1, h, "A")], s=50), work=fr("{B} cubes"), ask="How many cubes are in 1 row?", keep=K(3, f"{f} = [{n}]")))


def cube_steps(src, rs, tier):
    """rows of cubes that are not the same; rs: from the bottom"""
    from defs._cc_b6 import cubes
    n = sum(rs); f = " + ".join(map(str, rs)); names = ["bottom", "top"]
    return T(tier, P(src, "How many cubes make this shape?", f"{n} cubes", [BAR(rs, "?", answer=n), NL(0, 10, 1, labels="all", jumps=[[0, rs[0], f"+{rs[0]}"], [rs[0], n, f"+{rs[1]}"]]), tb(["Row", "Cubes"], [["bottom", f"{rs[0]}@1"], ["top", f"{rs[1]}@2"], ["in all", f"{n}@3"]], [f"The bottom row has |{rs[0]}| cubes.", f"The top row has |{rs[1]}| cubes.", f"{f} = [{n}]. The shape has {n} cubes."], "Count each cube 1 time.", f"There are {n} cubes.")], "how many cubes make the shape", [f"Count the bottom row: {rs[0]}.", f"Count the top row: {rs[1]}.", f"{f} = {n}. The shape has {n} cubes."], "Count 1 row at a time. Count each cube 1 time.", [f"The bottom row has {rs[0]} cubes.", f"The top row has {rs[1]} cubes.", f"There are {n} cubes."], "Counts the squares on the top and the side too. Count each cube 1 time.", [f"Build the shape with cubes. Put {rs[0]} in a row. Put {rs[1]} on top.", "Take it apart. Count the cubes."], ["Put a dot on the front of each cube.", "Write the number of cubes next to each row."],
             svg=cubes([(0, 0, i, w, 1, i + 1, "A") for i, w in enumerate(rs)], s=50), work=fr("{B} cubes"), ask="How many cubes are in each row?", keep=K(3, f"{f} = [{n}]")))


def d18():
    S, R, D, B = "Subtract 10s across a 100", "Convert riyals and dirhams", "Collect and represent data", "Make 3D shapes"
    return [across(S, 330, "−", 50, 300, "Point: put a finger on 330. Follow the jump back to 300. Then jump back 20 more.", "Writes 380: adds 5 tens."),
            to_rd(R, [50, 50, 50, 25], "Give the first step: 2 coins of 50 make 100. That is 1 riyal."),
            tally_read(D, ["Cat", "Dog", "Fish"], [5, 9, 7], 1, "Prerequisite first: 1 group of tally marks is 5. Count on from 5."),
            cube_wall(B, 3, 3, "Act it out: build 1 row of 3 cubes. Then make 2 more rows."),
            to_dh(R, 3, 5, [1, 1, 1], [5], "Give the first step: 1 riyal is 100 dirhams. Count 100, 200, 300."),
            tally_read(D, ["Bus", "Car", "Walk"], [5, 7, 3], None, "Fewer: add Bus and Walk first. Then add Car."),
            cube_steps(B, [5, 2], "Fewer: cover the top row. Count the bottom row first."),
            across(S, 515, "−", 40, 505, "Give the first step: 515 − 10 = 505. Then take away 30 more.", "Writes 511: takes 4 from the ones.")]


CC = {1: "2.NBT.A.1, 2.NBT.B.7, 2.G.A.1, 2.MD.C.8", 2: "2.NBT.A.4, 2.NBT.B.5, 2.MD.C.7, 2.G.A.1", 3: "2.NBT.A.3, 2.OA.B.2, 2.MD.D.10, 2.MD.A.4", 4: "2.NBT.B.8, 2.NBT.B.7, 2.OA.C.4, 2.MD.C.8", 5: "2.NBT.A.1, 2.NBT.B.7, 2.MD.C.7, 2.OA.A.1",
      6: "2.NBT.A.4, 2.OA.B.2, 2.MD.A.1, 2.OA.C.4", 7: "2.NBT.A.3, 2.NBT.B.7, 2.MD.D.10, 2.G.A.1", 8: "2.NBT.A.1, 2.NBT.B.7, 2.OA.C.3, 2.MD.C.7", 9: "2.NBT.A.2, 2.NBT.B.7, 2.G.A.2, 2.MD.C.8",
      10: "2.NBT.A.1, 2.NBT.B.7, 2.MD.A.1, 2.OA.C.4", 11: "2.MD.B.6, 2.OA.B.2, 2.MD.C.8, 2.MD.D.9", 12: "2.NBT.A.1, 2.NBT.B.7, 2.OA.A.1, 2.G.A.1", 13: "2.NBT.A.2, 2.NBT.B.6, 2.G.A.3, 2.MD.B.5",
      14: "2.NBT.A.2, 2.NBT.B.8, 2.MD.C.7, 2.OA.C.4", 15: "2.NBT.A.1, 2.MD.B.6, 2.MD.D.10, 2.MD.C.8", 16: "2.MD.B.6, 2.NBT.B.8, 2.MD.B.5, 2.MD.C.7", 17: "2.OA.B.2, 2.NBT.B.7, 2.MD.D.10, 2.MD.B.5", 18: "2.NBT.B.7, 2.MD.C.8, 2.MD.D.10, 2.G.A.1"}


def make(n):
    return day(n, "Grade 2", globals()[f"d{n}"](), CC[n], tools=("base10", "numberline", "barmodel", "pvchart"))
