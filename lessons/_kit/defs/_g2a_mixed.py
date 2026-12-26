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
from defs._g2_w09 import bm, cmp as bcmp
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
             "Notes are riyals. Coins are dirhams.", ["Count the notes first.", "Then count on with the coins.", f"{q} riyals and {d} dirhams."], f"Adds notes and coins together: {q} + {d} = {q + d}.", ["Use play money.", "Put the notes in 1 group and the coins in 1 group."], ["Write the value under each note and coin.", "Add the riyals. Then add the dirhams."],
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
            add(W, 35, 27, "Smaller: 30 + 20 first. Then 5 + 7.", story="Omar has 35 cards. He gets 27 more. How many cards does he have now?", what="how many cards Omar has now", unit="cards", end="Omar has 62 cards."),
            digital(D, 5, 10, "Give the first step: the hour is 5. Students count the minutes."),
            more_than(W, "Noor", 73, "Ali", 48, "Noor has 73 beads. Ali has 48 beads. How many more beads does Noor have?", "beads", "Smaller: Noor has 7 beads and Ali has 4. How many more?"),
            shown(R, 503, mixed(5, 0, 3), "Say it first: 5 boxes of 100 and 3 more. No boxes of 10.", prompt="A box has 100 pencils. How many pencils are there?", unit="pencils", wrong="Writes 53: forgets the 0 tens.", what="how many pencils there are", first="Count the boxes of 100: 5."),
            add(A, 391, 254, "Fewer: add the ones and the tens first. Then stop and check.", story="A class has 391 red blocks and 254 blue blocks. How many blocks are there in all?", what="how many blocks there are in all", unit="blocks", end="There are 645 blocks.")]


CC = {1: "2.NBT.A.1, 2.NBT.B.7, 2.G.A.1, 2.MD.C.8", 2: "2.NBT.A.4, 2.NBT.B.5, 2.MD.C.7, 2.G.A.1", 3: "2.NBT.A.3, 2.OA.B.2, 2.MD.D.10, 2.MD.A.4", 4: "2.NBT.B.8, 2.NBT.B.7, 2.OA.C.4, 2.MD.C.8", 5: "2.NBT.A.1, 2.NBT.B.7, 2.MD.C.7, 2.OA.A.1"}


def make(n):
    return day(n, "Grade 2", globals()[f"d{n}"](), CC[n], tools=("base10", "numberline", "barmodel", "pvchart"))
