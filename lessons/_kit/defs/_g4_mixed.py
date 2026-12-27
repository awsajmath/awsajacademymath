"""The 40 problems of the 5 Grade 4 mixed review days (week 38, Tim 27 Dec 2026), and the functions that _g5_mixed.py uses too.
Each day takes 4 lessons of the year and has 2 new problems from each; no lesson is used on 2 days. Every answer is worked out
again by handoff/team/tests/mixed_review_solve_g45.py."""
from fractions import Fraction as Fr
from lessons import choices
from defs._mixed_review import P, day, OWN, DONE, with_eq, bar_n, bar_p, col_pics
from defs._yb18 import fr, frs
from defs._yb34 import ffr, fnum, frac_lots
from defs._yb51 import rect
from defs._yb60 import sline
from defs._yb72 import shortmult, nline
from defs._yb50_dec import pvpair
from defs._yb39 import hgrid
from defs._w07_g4 import bus
from defs._w10_g4g5 import cmp_bars
from defs._cc_b3 import bar, cmpbars
from defs._cc_b4 import angle_split, grid100
from defs._g4_problems import groups as dots
from defs._g4_fractions import barsm
from defs._g4_fractions_b import xeq, col as vcol
from defs.g4_add_whole_numbers_more_than_four_digits import colpic
from defs.g4_equivalent_non_unit_fraction import split_bars
from defs.g4_compare_fractions_less_than_1 import pair, cmp
from defs.g4_add_subtract_fractions_same_denominator import addbar, subbar
from defs.g4_multiply_a_3digit_number_by_a_2digit_number import LM
from defs.g3_one_step_multiplication_division_word_problems import bar as gbar
from defs._g3gap import COL, ARR, EG, NL, FB, DG, BAR, FL, MULT, CMP, ANG, PV
from defs._g3_mixed import TBL, NC, SHARE, GROUP, EQUAL, F

c = lambda n: f"{n:,}"
AM = lambda a, b, **k: {"k": "areamodel", "a": a, "b": b, "answer": a * b, **k}
AMD = lambda n, d: {"k": "areamodel", "mode": "divide", "area": n, "b": d, "a": "?", "answer": n // d}
PLN = ["Ones", "Tens", "Hundreds", "Thousands", "Ten thousands", "Hundred thousands"]
PLH = ["O", "T", "H", "Th", "TTh", "HTh"]
EQS = lambda *rows, h=230: [with_eq(OWN, r, h=h) for r in rows]     # the slide's picture, with the number sentence of each step under it
EQO = lambda *rows: [{"k": "eq", "rows": [r]} for r in rows]                  # only the number sentences
MX = lambda n, d: (f"{n // d} " if n // d else "") + (f"{n % d}/{d}" if n % d else "") if n >= d else f"{n}/{d}"
MIXN = lambda n, d: {"k": "mixedfrac", "num": n, "den": d}


def parts_of(n): return [int(x) * 10 ** (len(str(n)) - 1 - i) for i, x in enumerate(str(n)) if x != "0"]


# ------------------------------------------------------------ one function for each kind of problem
def addsub(src, op, a, b, story=None, what=None, unit="", end=None, ask=None):
    """a + b or a − b with 4 to 6 digits, in columns; 2 places in each written step."""
    add = op == "+"; r = a + b if add else a - b; n = len(str(r)); pics = col_pics(op, a, b); A = [int(x) for x in str(a)[::-1]]; B = [int(x) for x in str(b)[::-1]] + [0] * 9; A0, ln, k = list(A), [], 0
    for i in range(max(n, len(A))):
        if add:
            x = (A + [0] * 9)[i]; s = x + B[i] + k; t = f"{x} + {B[i]}" + (" + 1" if k else "")
            if i < len(str(a)) or B[i]: ln.append(f"{PLN[i]}: {t} = {s}" + (f", exchange 10" if s > 9 and i + 1 < n else "") + ".")
            k = s > 9
        else:
            x = A[i] - k; k = x < B[i]
            ln.append(f"{PLN[i]}: " + (f"exchange, {x + 10} − {B[i]} = {x + 10 - B[i]}." if k else f"{x} − {B[i]} = {x - B[i]}." if B[i] or x else "")) if B[i] or x or k else None
    S, K = [], []
    if story: S.append(f"{'The 2 groups go together, so add' if add else 'Some are taken away, so subtract'}: {c(a)} {'+' if add else '−'} {c(b)}."); K.append(bar_p([(a, c(a)), (b, c(b))], "?") if add else bar_p([(b, c(b)), (r, "?")], c(a)))
    per = 2 if len(ln) < 6 or not story else 3; per = 2 if len(ln) <= 6 and not story or len(ln) <= 4 or len(ln) == 5 else 3
    for i in range(0, len(ln), per):
        j = min(i + per, len(ln)) - 1; S.append(" ".join(ln[i:j + 1])); K.append(dict(pics[min(j, len(pics) - 1)], hi=list(range(i, j + 1))))
    endl = end or f"The answer is {c(r)}{' ' + unit if unit else ''}."; S[-1] += " " + endl
    jump = NL(0, max(a, r), None, labels=[0, a, r] if add else [0, b, a], jumps=[[a, r, f"+{c(b)}"]] if add else [[b, a, f"+{c(r)}"]])
    return P(src, story or f"{'Add' if add else 'Subtract'}. Use the columns.", f"{c(r)}{' ' + unit if unit else ''}", [COL("+" if add else "-", c(a), c(b)), BAR([a, b] if add else [b, "?"], "?" if add else a, answer=r), jump],
             what or f"{c(a)} {'+' if add else '−'} {c(b)}", S, "10 in a column make 1 in the next column." if add else "When the top digit is too small, exchange 1 from the next column.",
             ["Line up the ones. Start there.", "10 in a column? Exchange." if add else "Top digit too small? Exchange.", endl], f"Forgets the exchanged 1s: writes {c(int(''.join(str((x + y) % 10) for x, y in zip((A + [0] * 9)[:n], B))[::-1]))}." if add else f"Takes the small digit from the big digit: writes {c(int(''.join(str(abs(x - y)) for x, y in zip(A0, B))[::-1]))}.",
             [f"Make {c(a)} with place value counters.", f"Put in {c(b)}. Exchange 10 for 1 in the next column." if add else f"Take away {c(b)}. Exchange 1 for 10 when you need more.", "Count each column."],
             ["Write the 2 numbers in a place value chart.", "Work from the ones to the left."], svg=colpic(a, b, op="+" if add else "−", heads=True) if not story else (bar([(a, c(a)), (b, c(b))], whole="?", w=440, h=62) if add else bar([(b, c(b)), (r, "?")], whole=c(a), w=440, h=62)),
             work=fr("{B} " + unit) if story else "", keep=K, ask=ask or ("Do we put together or take away?" if story else "Which column do we start with?"))


def mul1(src, a, b, story=None, what=None, unit="", end=None):
    """a (3 or 4 digits) × b (1 digit), short multiplication."""
    r = a * b; A = [int(x) for x in str(a)[::-1]]; k = 0; ln, K, ca = [], [], {}; R = str(r)
    for i, x in enumerate(A):
        t = f"{b} × {x}" + (f" + {k}" if k else ""); s = b * x + k; k = s // 10 if i + 1 < len(A) else 0
        if k: ca[i + 1] = str(k)
        ln.append(f"{PLN[i]}: {t} = {s}" + (f", exchange {k}" if k else "") + ".")
        got = R[len(R) - i - 1:] if i + 1 < len(A) else R
        K.append({"k": "col", "op": "×", "rows": [c(a), str(b)], "heads": True, "hi": [i], "ans": "_" * (len(R) - len(got)) + got, **({"carry": {str(q): v for q, v in ca.items()}} if ca else {})})
    endl = end or f"The answer is {c(r)}{' ' + unit if unit else ''}."
    S = ([f"There are {b} equal groups, so multiply: {c(a)} × {b}."] if story else []) + [" ".join(ln[i:i + 2]) for i in range(0, len(ln), 2)]; S[-1] += " " + endl
    K = ([OWN] if story else []) + [dict(K[min(i + 1, len(K) - 1)], hi=list(range(i, min(i + 2, len(K))))) for i in range(0, len(ln), 2)]; ps = parts_of(a)
    return P(src, story or "Multiply. Use the columns.", f"{c(r)}{' ' + unit if unit else ''}", [COL("x", a, b), AM(b, a, split=[[b], ps]), {"k": "barmodel", "mode": "equal", "groups": b, "each": a, "total": "?", "answer": r}], what or f"{c(a)} × {b}", S,
             "We multiply every place by the same number.", ["Start with the ones.", "Multiply every place.", endl], f"Forgets the exchanged numbers: writes {c(sum(b * x % 10 * 10 ** i for i, x in enumerate(A[:-1])) + b * A[-1] * 10 ** (len(A) - 1))}.",
             [f"Make {b} rows of {c(a)} with place value counters.", "Count each column. Exchange 10 for 1."], [f"Draw a rectangle. Split {c(a)} into {', '.join(c(x) for x in ps)}.", f"Multiply each part by {b}. Add."],
             svg=gbar(b, c(a), "?") if story else shortmult(a, b, ans="blank"), work=fr("{B} " + unit), keep=K, ask="Are the groups equal?" if story else "Which place do we multiply first?")


def mul2(src, a, b, story=None, what=None, unit="", end=None, n=None):
    """a × b with a 2-digit b, long multiplication: the ones row, the tens row, the total."""
    r = a * b; o, t = b % 10, b // 10 * 10; p, q = a * o, a * t; n = n or len(str(r)); C = lambda more, ans: {"k": "col", "op": "×", "rows": [c(a), str(b)], "heads": True, "more": more, "ans": ans}
    endl = end or f"The answer is {c(r)}{' ' + unit if unit else ''}."
    S = ([f"There are equal groups, so multiply: {c(a)} × {b}."] if story else []) + [f"Multiply by the ones: {c(a)} × {o} = {c(p)}.", f"Multiply by the tens: {c(a)} × {t} = {c(q)}.", f"Add the 2 rows: {c(p)} + {c(q)} = {c(r)}. {endl}"]
    pa = parts_of(a); pic = LM(a, b, "", "", "", n=n).replace(f">{a} × ", f">{c(a)} × ")
    return P(src, story or "Multiply. Use the columns.", f"{c(r)}{' ' + unit if unit else ''}", [COL("x", a, b), AM(b, a, split=[[t, o], pa]),
             TBL(["Part", "Product"], [[f"{c(a)} × {o}", c(p) + "@1"], [f"{c(a)} × {t}", c(q) + "@2"], ["add", c(r) + "@3"]], [0, 1, 2], [f"Multiply by the ones: {c(a)} × {o} = |{c(p)}|.", f"Multiply by the tens: {c(a)} × {t} = |{c(q)}|.", f"Add the 2 parts: {c(p)} + {c(q)} = [{c(r)}]."], f"{b} is {t} and {o}.", f"{c(p)} and {c(q)} make {c(r)}.")],
             what or f"{c(a)} × {b}", S, f"{b} is {t} + {o}, so we multiply 2 times and add.", ["Multiply by the ones.", "Then multiply by the tens.", endl], f"Multiplies by {b // 10}, not by {t}: {c(a)} × {b // 10} = {c(a * (b // 10))}.",
             [f"Build a rectangle with base 10 blocks: {b} rows of {c(a)}." if a < 100 else f"Make {c(a)} with place value counters. Make {b} groups in 2 parts: {t} and {o}.", "Find each part. Add."], [f"Draw a rectangle. Split {b} into {t} and {o}.", "Write each part. Add."],
             svg=pic, work=fr("{B} " + unit), keep=([OWN] if story else []) + [C([c(p)], ""), C([c(p), c(q)], ""), C([c(p), c(q)], c(r))], ask="Are the groups equal?" if story else "What 2 parts do we multiply by?")


def div1(src, a, b, story=None, what=None, unit="", end=None):
    """a ÷ b (1 digit), short division, no remainder."""
    q = a // b; assert q * b == a; D = [int(x) for x in str(a)]; ln, qs, r, rs = [], [], 0, []; H = PLH[:len(D)][::-1]
    for i, x in enumerate(D):
        v = r * 10 + x; ln.append(f"{PLN[len(D) - 1 - i]}: {v} ÷ {b} = {v // b}" + (f" r {v % b}" if v % b else "") + "."); qs.append(str(v // b)); r = v % b; rs.append(r)
    T = lambda m: {"k": "tab", "head": [""] + H, "rows": [["answer"] + [x if i < m else "" for i, x in enumerate(qs)], [f"{b} )"] + [(f"{rs[i - 1]}" if i and i < m + (m < len(D)) and rs[i - 1] else "") + str(x) for i, x in enumerate(D)]], "first": True}
    endl = end or f"The answer is {c(q)}{' ' + unit if unit else ''}."; S = ([f"Share equally, so divide: {c(a)} ÷ {b}."] if story else []) + [" ".join(ln[i:i + 2]) for i in range(0, len(ln), 2)]; S[-1] += " " + endl
    return P(src, story or f"Find {c(a)} ÷ {b}.", f"{c(q)}{' ' + unit if unit else ''}", [{"k": "column", "op": "÷", "a": c(a), "b": b, "layout": "short"}, SHARE(a, b), AMD(a, b)], what or f"{c(a)} ÷ {b}", S,
             "What is left in one place is exchanged for 10 times as many in the next place.", ["Start with the biggest place.", "Exchange what is left.", endl], f"Leaves out the 0: writes {str(q).replace('0', '')}." if "0" in str(q) else "Forgets what is left: starts each place new.",
             [f"Make {c(a)} with place value counters.", f"Share each place into {b} equal groups. Exchange what is left."], [f"Draw a bar with {b} equal parts. Write {c(a)} on top.", "Divide the biggest place first."],
             svg=gbar(b, "?", c(a)) if story else bus(str(a), b), work=fr("{B} " + unit), keep=([OWN] if story else []) + [T(min(i + 2, len(D))) for i in range(0, len(D), 2)], ask="Do we make more, or do we share?" if story else "Which place do we divide first?")


def equiv(src, n, d, k, prompt):
    N, D = n * k, d * k
    return P(src, prompt, F(N, D), [FL([d, D], marks=[F(n, d)]), FB(D, N), FB(d, n)], f"the fraction with {D} parts that is equal to {F(n, d)}", [f"{d} parts become {D} parts, so each part is cut into {k}.", f"Multiply the top number by {k} too: {n} × {k} = {N}.", f"So {F(n, d)} = {F(N, D)}."],
             "Multiply the top and the bottom by the same number. The amount stays the same.", [f"{d} × {k} = {D}.", f"{n} × {k} = {N}.", f"{F(n, d)} is equal to {F(N, D)}."], f"Keeps the same top number: writes {F(n, D)}.", [f"Fold a strip into {d} equal parts. Shade {n}.", f"Fold each part into {k}. Count the shaded parts: {N}."],
             [f"Draw a bar with {d} parts. Shade {n}.", f"Draw the same bar with {D} parts under it."], svg=split_bars(d, n, k, w=420), work=f'<p class="frame">{F(n, d)} = {fnum(D)}</p>', keep=EQS(f"{d} × {k} = [{D}]", f"{n} × {k} = [{N}]", f"{F(n, d)} = [{F(N, D)}]"), ask="Is the same amount shaded?")


def perim(src, l, w, unit, prompt, un=30):
    p = 2 * (l + w); lu = "meters" if unit == "m" else unit
    return P(src, prompt, f"{p} {unit}", [BAR([l, w, l, w], "?", answer=p), NL(0, p, None, labels=[0, l, l + w, 2 * l + w, p], jumps=[[0, l, f"+{l}"], [l, l + w, f"+{w}"], [l + w, 2 * l + w, f"+{l}"], [2 * l + w, p, f"+{w}"]]),
             TBL(["Sides", "Length"], [["1 long side + 1 short side", f"{l + w}@1"], ["all the way around", f"{p}@2"]], [0, 1], [f"Add 1 long side and 1 short side: {l} + {w} = |{l + w}|.", f"That is halfway around. Double it: 2 × {l + w} = [{p}]."], "A rectangle has 2 long sides and 2 short sides.", f"2 times {l + w} is {p}.")],
             "the perimeter", ["The perimeter is all the way around the rectangle.", f"1 long side and 1 short side: {l} + {w} = {l + w}.", f"Double it: 2 × {l + w} = {p}. The perimeter is {p} {unit}."], "A rectangle has 2 long sides and 2 short sides.", ["Go all the way around.", f"{l} + {w} = {l + w}. Double it.", f"The perimeter is {p} {unit}."], f"Finds the area: {l} × {w} = {l * w}.",
             ["Put a string around a real rectangle.", "Measure the string."], ["Draw the rectangle. Write the length on all 4 sides.", "Add each side once."], svg=rect(l, w, f"{l} {unit}", f"{w} {unit}", unit=un), work=fr("{B} " + unit),
             keep=[RECTS(l, w, unit, ()), RECTS(l, w, unit, (0, 1)), RECTS(l, w, unit, (0, 1, 2, 3), f"{p} {unit} around")], ask="Around the shape, or inside the shape?")


def RECTS(l, w, u, on=(), inside=None): return {"k": "shape", "shapes": [{"p": [[0, 0], [l, 0], [l, w], [0, w]], "sides": [f"{l} {u}", f"{w} {u}"] * 2, "trace": list(on), **({"in": inside} if inside else {})}]}


def cmpf(src, x, y, why, wrong, story=None, names=None):
    """compare 2 fractions with bars: a sign, or the name of who has more."""
    g = Fr(*x) > Fr(*y); big, small = (x, y) if g else (y, x); s = ">" if g else "<"; end = f"{F(*big)} is greater than {F(*small)}."
    if names: end = f"{names[0 if g else 1]} reads more: {F(*big)} is greater than {F(*small)}."
    return P(src, story or "Write &lt;, &gt; or =.", names[0 if g else 1] if names else f"{F(*x)} {s} {F(*y)}", [FL([x[1], y[1]], marks=[F(*x), F(*y)]), FB(big[1], big[0]), CMP(F(*x), F(*y))] if not names else [TBL(["Who", "In parts that are the same size"], [[names[0], f"{F(*x)} = {F(x[0] * y[1], x[1] * y[1])}@1"], [names[1], f"{F(*y)} = {F(y[0] * x[1], x[1] * y[1])}@1"]], [0, 1], [f"Make the parts the same size: |{F(x[0] * y[1], x[1] * y[1])}| and |{F(y[0] * x[1], x[1] * y[1])}|.", f"{max(x[0] * y[1], y[0] * x[1])} parts is more than {min(x[0] * y[1], y[0] * x[1])} parts. [{names[0 if g else 1]}] reads more."], "Now the parts are the same size.", f"{names[0 if g else 1]} has more parts."), NAMES(names, x, y, why, end),
             {"k": "sorter", "items": [names[0], names[1]], "groups": ["reads more", "reads less"], "answers": [0, 1] if g else [1, 0], "work": {"do": "boxes", "items": [[names[0], 0 if g else 1, f"{names[0]} reads {F(*x)}"], [names[1], 1 if g else 0, f"{names[1]} reads {F(*y)}"]], "boxes": ["reads more", "reads less"], "ask": "Which fraction is greater?", "fin": f"Circle [{names[0 if g else 1]}].", "why": why, "echo": f"{F(*big)} is greater.", "eq": ["Circle:", names[0 if g else 1]]}}],
             "which fraction is greater" if not names else "who reads more", [f"Look at the bars for {F(*x)} and {F(*y)}.", why, end], "The longer shaded part is the greater fraction.", ["Look at the shaded parts.", "The longer part is greater.", end.split(": ")[0] + "." if names else end], wrong,
             [f"Fold 1 strip into {x[1]} equal parts and 1 strip into {y[1]} equal parts.", "Shade the parts. Put the strips side by side."], ["Draw 2 bars of the same length.", "Shade each fraction. Compare the lengths."], svg=pair(x, y) if names else vcol(pair(x, y), cmp(x, y, fs=44), gap=12), work=choices(list(names)) if names else "",
             keep=[OWN, OWN, with_eq(OWN, f"[{F(*big)}] > {F(*small)}")] if names else [OWN, OWN, DONE], ask="Are the parts the same size?")


def NAMES(names, x, y, why, end): return TBL(["Who", "Reads"], [[names[0], F(*x)], [names[1], F(*y)], ["more", names[0 if Fr(*x) > Fr(*y) else 1] + "@2"]], [0, 2], [f"{names[0]} reads {F(*x)}. {names[1]} reads {F(*y)}.", f"{why} [{names[0 if Fr(*x) > Fr(*y) else 1]}] reads more."], "The greater fraction is more of the book.", "Compare the 2 fractions.")


def line_angle(src, known, order, labs, right=(), prompt="Find angle a."):
    """an unknown angle on a straight line. known: the angles we know (90 for a right angle)."""
    a = 180 - sum(known); s = " − ".join(f"{k}°" for k in known); two = len(known) > 1; got = sum(known)
    S = ["The angles on a straight line make 180°."] + ([f"The square corner is 90°. We know {known[0]}° and {known[1]}°: {known[0]} + {known[1]} = {got}."] if two else [f"We know 1 angle: {known[0]}°."]) + [f"180 − {got} = {a}. Angle a is {a}°."]
    ang = lambda la: {"k": "angle", "from": 0, "parts": [[d, la if l == "a" else (l or "90°"), "o" if l == "a" else "b"] for d, l in zip(order[::-1], labs[::-1])]}
    return P(src, prompt, f"{a}°", [ANG(180, split=got), BAR([*known, "?"], 180, answer=a), NL(0, 180, None, labels=[0, got, 180], jumps=[[got, 180, f"+{a}"]])], "angle a", S, "Half a full turn is 180°.", ["A straight line is 180°.", "Take away what we know.", f"Angle a is {a}°."],
             f"Forgets the square corner: 180 − {known[0]} = {180 - known[0]}." if two else f"Uses 360: 360 − {got} = {360 - got}.", ["Fold a paper circle in half. The straight edge is 180°.", "Cut the half into the angles. Put them together."], ["Draw a straight line. Draw the angles on it.", "Write 180° for the whole."], svg=sline(order, labs, right=list(right)),
             work=fr("a = {B}°"), keep=[ang("?"), ang("?"), ang(f"{a}°")], ask="How many degrees are on a straight line?")


def rnd(src, n, to, wide=640):
    lo = n // to * to; hi = lo + to; mid = lo + to // 2; r = hi if n >= mid else lo
    KL = lambda pts: {"k": "line", "lo": lo, "hi": hi, "step": to // 10, "lab": "ends", "half": mid, "pts": pts}
    return P(src, f"Round {c(n)} to the nearest {c(to)}.", c(r), [{"k": "rounding", "n": n, "to": to}, NL(lo, hi, to // 10, labels=[lo, mid, hi], marks=[n]), {"k": "zoomline", "n": n, "from": lo, "to": hi, "showHalf": True, "round": str(to)}], f"{c(n)} rounded to the nearest {c(to)}",
             [f"{c(n)} is between {c(lo)} and {c(hi)}.", f"Halfway is {c(mid)}. {c(n)} is {'more' if n > mid else 'less'} than halfway.", f"{c(n)} rounds to {c(r)}."], "5 or more goes up. 4 or less stays down.", ["Find the 2 ends.", "Is it past halfway?", f"{c(n)} rounds to {c(r)}."], f"Rounds to {c(lo if r == hi else hi)}: does not check halfway.",
             [f"Make a number line on the floor from {c(lo)} to {c(hi)}.", f"Stand at {c(n)}. Walk to the nearest end."], [f"Draw a line from {c(lo)} to {c(hi)}. Mark {c(mid)}.", f"Put a dot at {c(n)}."], svg=nline(lo, hi, to // 10, label_every=to, w=wide, fs=26, arrows=[(n, c(n))], mid=mid), work=fr(f"{c(n)} rounds to " + "{B}"),
             keep=[KL([[n, c(n), "r"]]), KL([[n, c(n), "r"]]), dict(KL([[n, c(n), "r"]]), ring=[r])], ask=f"Which 2 {'ten thousands' if to == 10000 else 'hundred thousands'} is it between?")


def fadd(src, op, a, b, d, story=None, what=None, unit=""):
    """a/d + b/d or a/d − b/d with an answer greater than 1."""
    add = op == "+"; r = a + b if add else a - b; m = MX(r, d); u = " " + unit if unit else ""
    J = [[0, round(a / d, 4), F(a, d)], [round(a / d, 4), round(r / d, 4), "+" + F(b, d)]] if add else [[round(a / d, 4), round(r / d, 4), "−" + F(b, d)]]
    return P(src, story or f"Find {F(a, d)} {op} {F(b, d)}. Write the answer as a mixed number.", f"{F(r, d)} = {m}{u}", [MIXN(r, d), FB(d, r, bars=2), NL(0, 2, None, den=d, marks=[round(r / d, 4)])], what or f"{F(a, d)} {op} {F(b, d)}",
             [f"The parts are the same size, so {'add' if add else 'subtract'} the top numbers: {a} {op} {b} = {r}.", f"The answer is {F(r, d)}. {d} parts make 1 whole.", f"{F(r, d)} is 1 whole and {r - d} more {'part' if r - d == 1 else 'parts'}: {m}{u}."], "The bottom number is the size of the parts. It does not change.", [f"{a} {op} {b} = {r}.", f"{d} parts make 1 whole.", f"The answer is {m}{u}."],
             f"Adds the bottom numbers too: {F(r, 2 * d)}." if add else f"Writes {r}: forgets the size of the parts.", [f"Fold 2 strips into {d} equal parts.", f"Shade {a} parts. {'Shade ' + str(b) + ' more' if add else 'Cross out ' + str(b)}. Count."], [f"Draw 2 bars with {d} parts each.", f"Shade {a} parts, then {'shade' if add else 'cross out'} {b}."],
             svg=addbar(d, [a, b], unit=240, h=50) if add else subbar(d, a, b, unit=240, h=50), work=ffr("{F} = {M}" + u), keep=EQS(f"{a} {op} {b} = [{r}]", f"{F(d, d)} = [1]", f"{F(r, d)} = [{m}]"), ask="Are the parts the same size?")


def area(src, l, w, u, prompt, un=30, big="square cm"):
    r = l * w
    return P(src, prompt, f"{l} × {w} = {r} {big}", [AM(w, l, split=[[w], [10, l - 10] if l > 10 else [l]]), BAR([l] * w, "?", answer=r), {"k": "areatiles", "cols": l, "rows": w} if l < 13 else TBL(["Rows", "Squares"], [["1 row", str(l)], [f"{w} rows", f"{r}@1"]], [0, 1], [f"There are {w} rows of {l} squares: {l} × {w} = [{r}]."], "Every row has the same number of squares.", f"{w} rows of {l} is {r}.")], "the area", ["The area is the space inside the rectangle.", f"Multiply the length by the width: {l} × {w}.", f"{l} × {w} = {r}. The area is {r} {big}."],
             f"There are {w} rows with {l} squares in each row.", ["Area is the space inside.", "Length times width.", f"The area is {r} {big}."], f"Finds the perimeter: {2 * (l + w)}.", [f"Make {w} rows of {l} square tiles.", "Count the squares in 1 row. Multiply."], [f"Draw the rectangle. Draw {w} rows of {l} squares.", "Multiply the rows by the squares in 1 row."],
             svg=rect(l, w, f"{l} {u}", f"{w} {u}", unit=un), work=fr("{B} × {B} = {B} " + big), keep=[RECTS(l, w, u), RECTS(l, w, u, (), "?"), RECTS(l, w, u, (), f"{r} {big}")], ask="Around the shape, or inside the shape?")


def dcmp(src, a, b, why, wrong, story=None, names=None, unit=""):
    """compare 2 decimals below 10 with the same whole number."""
    A, B = float(a), float(b); g = A > B; big, small = (a, b) if g else (b, a); lo = int(A); H = lambda v: round((float(v) - lo) * 100); end = f"{big} is greater than {small}."
    who = names and names[0 if g else 1]
    if names: end = f"{who} jumps farther: {big} m is more than {small} m."
    PVT = lambda on: {"k": "pv", "cols": "O . t h", "rows": [a, b], "hl": on}
    T = TBL(["Number", "Ones", "Tenths", "Hundredths"], [[v] + [x for x in f"{float(v):.2f}".replace(".", "")] for v in (a, b)], [0, 1], [f"Look at the ones: {lo} and {lo}. They are the same.", f"{why} [{who or big}]" + (" jumps farther." if names else f" is greater than {small}.")], "Compare the biggest place first.", f"{big} is greater.")
    return P(src, story or "Write &lt; or &gt;.", who or f"{a} {'>' if g else '<'} {b}", [T, NL(lo, lo + 1, .1, decimals=2, labels="ends", marks=[A, B]), {"k": "decimalgrid", "shaded": H(a), "shaded2": H(b)}] if not names else [T, NAMESD(names, a, b, g), SORTD(names, a, b, g, why)], "who jumps farther" if names else "which number is greater",
             [f"Look at the ones: {lo} and {lo}. They are the same.", why, end], "Compare the biggest place first. More digits does not mean a greater number.", ["Look at the ones first.", "Then look at the tenths.", end.split(":")[0] + "." if names else end], wrong, [f"Make {a} and {b} with place value counters.", "Compare the tenths counters."], ["Write the 2 numbers in a place value chart.", "Compare from the left."],
             svg=pvpair(a, b) if names else vcol(pvpair(a, b), xeq([a, "o", b], fs=40), gap=12), work=choices(list(names)) if names else "", keep=[OWN, OWN, with_eq(OWN, f"[{big}] > {small}") if names else DONE], ask="Which place do we compare first?")


def NAMESD(names, a, b, g): w = names[0 if g else 1]; return TBL(["Who", "Meters"], [[names[0], f"{float(a):.2f}"], [names[1], f"{float(b):.2f}"], ["farther", w + "@2"]], [1, 2], [f"Write both numbers with 2 decimal places: {float(a):.2f} and {float(b):.2f}.", f"{max(float(a), float(b)):.2f} is greater. [{w}] jumps farther."], "The greater number is the longer jump.", "The greater number is farther.")


def SORTD(names, a, b, g, why): w = names[0 if g else 1]; return {"k": "sorter", "items": list(names), "groups": ["farther", "less far"], "answers": [0, 1] if g else [1, 0], "work": {"do": "boxes", "items": [[names[0], 0 if g else 1, f"{names[0]} jumps {a} m"], [names[1], 1 if g else 0, f"{names[1]} jumps {b} m"]], "boxes": ["farther", "less far"], "ask": "Which number is greater?", "fin": f"Circle [{w}].", "why": why, "echo": f"{a if g else b} is greater.", "eq": ["Circle:", w]}}


def improper(src, n, d, prompt, unit=""):
    w, r = divmod(n, d); m = MX(n, d); u = " " + unit if unit else ""
    return P(src, prompt, m + u, [MIXN(n, d), NL(0, w + 1, None, den=d, marks=[round(n / d, 4)]), TBL(["Bar", "Parts"], [["1 whole", F(d, d)], [f"{w} wholes", f"{F(w * d, d)}@1"], ["left", f"{F(r, d)}@2"]], [0, 1, 2], [f"{w} wholes are {w} × {d} = {w * d} parts: |{F(w * d, d)}|.", f"{n} − {w * d} = {r}, so {F(r, d)} is left. The answer is [{m}]."], f"{d} parts make 1 whole.", f"{w} wholes and {F(r, d)} is {m}.")], f"{F(n, d)} as a mixed number", [f"{d} parts make 1 whole.", f"How many {d}s are in {n}? {n} ÷ {d} = {w} r {r}.", f"{w} wholes and {r} {'part' if r == 1 else 'parts'}: {F(n, d)} = {m}{u}."],
             "Each full bar is 1 whole.", [f"{d} parts make 1 whole.", f"{n} ÷ {d} = {w} r {r}.", f"{F(n, d)} is equal to {m}{u}."], f"Writes {r} {w}/{d}: mixes up the wholes and the parts.", [f"Take {n} paper parts. Put {d} together to make 1 whole.", "Count the wholes. Count the parts that are left."], [f"Draw bars with {d} parts. Shade {n} parts.", "Count the full bars."],
             svg=barsm(d, n, w=260, h=26, gap=8), work=ffr("{M}" + u), keep=EQS(f"{F(d, d)} = 1", f"{n} ÷ {d} = [{w} r {r}]", f"{F(n, d)} = [{m}]"), ask="How many parts make 1 whole?")


def hund(src, n):
    dec = f"{n / 100:.2f}"; t, h = divmod(n, 10)
    return P(src, "What part is shaded? Write a fraction and a decimal.", f"{F(n, 100)} = {dec}", [DG(n), TBL(["Write it", "Shaded part"], [["fraction", f"{F(n, 100)}@1"], ["decimal", f"{dec}@2"]], [0, 1], [f"Count the shaded squares: {n}. There are 100 squares in all. The fraction is |{F(n, 100)}|.", f"{n} hundredths is [{dec}]."], "1 small square is 1 hundredth.", f"{n} hundredths is {dec}."), TBL(["Place", "Digit"], [["ones", "0"], ["tenths", str(t)], ["hundredths", f"{h}@1"]], [1, 2], [f"{n} hundredths is {t} tenths and {h} hundredths.", f"Write {t} in the tenths place and {h} in the hundredths place: {F(n, 100)} = [{dec}]."], "The first place after the point is tenths.", f"{t} tenths and {h} hundredths is {dec}.")],
             "the shaded part as a fraction and as a decimal", ["There are 100 equal squares. 1 square is 1/100.", f"Count the shaded squares: {f'{t} full columns and {h} more is {n}' if t else n}. The fraction is {F(n, 100)}.", f"{n} hundredths is {dec}. So {F(n, 100)} = {dec}."], "The second place after the point is hundredths.", ["100 squares make 1 whole.", f"{n} squares are shaded.", f"{F(n, 100)} is equal to {dec}."],
             f"Writes 0.{n}: puts the {n} in the tenths place." if n < 10 else f"Writes {n / 10:g}: counts tenths, not hundredths.", [f"Use a hundred flat as 1 whole.", f"Put {n} ones cubes on it."], ["Draw a square with 100 small squares.", f"Shade {n}."], svg=NC(hgrid(n, cell=20)), work=ffr("{F} = {B}"), keep=EQS("1 square = 1/100", f"{n} squares = [{F(n, 100)}]", f"{F(n, 100)} = [{dec}]"), ask="How many small squares are there in all?")


def times_as(src, a, k, prompt, n1, n2, unit, goal, end):
    r = a * k; cb = lambda q: cmp_bars([dict(name=n1, n=1, cell=str(a), right=f"{a}", fill="#fde3c0"), dict(name=n2, n=k, cell=str(a), right=q)], unit=48, lw=90)
    KB = lambda t: {"k": "bar", "rows": [{"lab": n1, "parts": [[a, str(a), "o"]]}, {"lab": n2, "n": [k, a, str(a), "b"], "top": t}]}
    return P(src, prompt, f"{k} × {a} = {r} {unit}", [EQUAL(k, a), ARR(k, a, showTotal=True), MULT(a, k)], goal, [f"{k} times as many means {k} groups of {a}.", f"Equal groups, so multiply: {k} × {a}.", f"{k} × {a} = {r}. {end}"], f"{k} times as many is not {k} more.", [f"{k} times as many.", f"{k} groups of {a}.", end], f"Adds: {a} + {k} = {a + k}.",
             [f"Make 1 row of {a} counters for {n1}.", f"Make {k} rows of {a} counters for {n2}."], [f"Draw 1 box for {n1}. Write {a} in it.", f"Draw {k} boxes for {n2}. Write {a} in each one."], svg=cb("?"), work=fr("{B} × {B} = {B}"), keep=[KB("?"), KB("?"), KB(str(r))], ask="Is it more, or times as many?")


def remain(src, t, e, prompt, up, unit, goal, group, dotsize=7):
    """a division story with a remainder. up: we need 1 more group for the rest."""
    q, r = divmod(t, e); a = q + 1 if up else q; why = f"{r} are left. They need 1 more {group}: {q} + 1 = {a}." if up else f"{r} are left. That is not enough for 1 more {group}."
    end = f"The answer is {a} {unit}."; G = lambda **k: {"k": "grp", "n": q, "each": e, "left": r, "as": "dot", **k}
    return P(src, prompt, f"{t} ÷ {e} = {q} r {r}; {a} {unit}", [TBL(["Step", "Answer"], [["divide", f"{q} r {r}@1"], [unit, f"{a}@2"]], [0, 1], [f"Divide: {t} ÷ {e} = |{q} r {r}|.", f"{why} The answer is [{a}]."], "Think about what is left.", f"{r} are left."),
             {"k": "column", "op": "÷", "a": t, "b": e, "layout": "short"} if not up else TBL([unit[0].upper() + unit[1:], "Full"], [[f"{q} {unit}", f"{q * e}@1"], [f"{a} {unit}", f"{a * e}@2"]], [0, 1], [f"{q} {unit} hold {q} × {e} = |{q * e}|. {t} − {q * e} = {r}, so {r} are left: {t} ÷ {e} = {q} r {r}.", f"{a} {unit} hold {a} × {e} = {a * e}. That is enough. We need [{a}] {unit}."], "Everyone needs a place.", f"{q * e} is not enough for {t}."), dict(GROUP(t, e), answer=f"{q} r {r}")] , goal, [f"Make groups of {e}: {t} ÷ {e} = {q} r {r}.", why, end], "The story tells us what to do with the rest.", [f"{t} ÷ {e} = {q} r {r}.", f"{r} are left.", end], f"Writes {q}: forgets the {r} that are left." if up else f"Writes {q + 1}: counts a group that is not full.",
             [f"Take {t} counters. Make groups of {e}.", "Look at the counters that are left."], [f"Draw groups of {e} dots until you have {t}.", "Ring the dots that are left."], svg=dots(t, e, r=dotsize), work=ffr(f"{t} ÷ {e} = " + "{B} r {B}") + fr("{B} " + unit), keep=EQS(f"{t} ÷ {e} = [{q} r {r}]", f"{q} + 1 = [{a}]" if up else f"{r} left: not a full group", f"[{a}] {unit}"), ask="What do we do with the rest?")


def fmul(src, n, d, k, story=None, what=None, unit=""):
    r = n * k; m = MX(r, d); u = " " + unit if unit else ""; f0 = F(n, d)
    return P(src, story or f"Find {f0} × {k}. Write the answer as a mixed number.", f"{F(r, d)} = {m}{u}", [MIXN(r, d), FB(d, r, bars=-(-r // d)) if r < 20 else TBL(["Step", "Number"], [["top number", f"{n} × {k} = {r}@1"], ["wholes", f"{r // d}@2"], ["parts left", f"{F(r % d, d)}@2"]], [0, 1, 2], [f"Multiply the top number: {n} × {k} = |{r}|. That is {F(r, d)}.", f"{d} parts make 1 whole: {F(r, d)} = [{m}]."], "The size of the parts stays the same.", f"{r} parts is {m}."), NL(0, -(-r // d), None, den=d, jumps=[[round(i * n / d, 4), round((i + 1) * n / d, 4), "+" + f0] for i in range(k)])], what or f"{f0} × {k}",
             [f"{f0} × {k} is {k} groups of {f0}.", f"Multiply the top number: {n} × {k} = {r}. That is {F(r, d)}.", f"{r} ÷ {d} = {r // d} r {r % d}, so {F(r, d)} = {m}{u}."], "The size of the parts does not change, so the bottom number stays the same.", [f"{k} groups of {f0}.", f"{n} × {k} = {r}.", f"The answer is {m}{u}."], f"Multiplies the bottom number too: {F(r, d * k)}.",
             [f"Cut paper strips into {d} equal parts.", f"Take {k} groups of {n} parts. Put them together."], [f"Draw bars with {d} parts.", f"Shade {n} parts, {k} times. Use a new color each time."], svg=frac_lots(n, d, k, W=440, h=50), work=ffr("{F} = {M}" + u), keep=EQS(f"{k} groups of {f0}", f"{n} × {k} = [{r}]", f"{F(r, d)} = [{m}]"), ask="Are the groups equal?")


def split_angle(src, a, b, prompt, find):
    """an angle in 2 parts: find the whole, or part b."""
    t = a + b; whole = find == "whole"; r = t if whole else b
    ang = lambda x, y: {"k": "angle", "from": 0, "parts": [[a, x, "b"], [b, y, "o"]]}
    return P(src, prompt, f"{r}°", [ANG(t, split=a), BAR([a, b] if whole else [a, "?"], "?" if whole else t, answer=r), NL(0, 180, 10, labels=[0, a, t, 180], jumps=[[0, a, f"{a}"], [a, t, f"+{b}"]]) if whole else NL(0, 180, 10, labels=[0, a, t, 180], jumps=[[a, t, f"+{b}"]])], "the whole angle" if whole else "the missing angle",
             ["The 2 small angles make the whole angle.", f"Put them together, so add: {a} + {b}." if whole else f"We know the whole, {t}°, and 1 part, {a}°. Subtract: {t} − {a}.", f"{a} + {b} = {t}. The whole angle is {t}°." if whole else f"{t} − {a} = {b}. The missing angle is {b}°."], "The parts of an angle add up to the whole angle.",
             ["2 parts make the whole.", f"{a} + {b} = {t}." if whole else f"{t} − {a} = {b}.", f"The {'whole' if whole else 'missing'} angle is {r}°."], f"Subtracts: {max(a, b)} − {min(a, b)} = {abs(a - b)}." if whole else f"Adds: {t} + {a} = {t + a}.", ["Cut 2 angles from paper. Put them side by side.", "Measure the whole angle."], ["Draw the angle and the line inside it.", "Write the degrees in each part."],
             svg=angle_split([a, b], unknown="whole" if whole else 1, whole="?" if whole else f"{t}°"), work=fr("{B}°"), keep=EQS("part + part = whole", f"{a} + {b} = ?" if whole else f"{t} − {a} = ?", f"{a} + {b} = [{t}]" if whole else f"{t} − {a} = [{b}]"), ask="Do we know the whole angle?")


def tenhun(src, t, h, story=None, what=None, unit=""):
    n = 10 * t + h; u = " " + unit if unit else ""
    return P(src, story or f"Find {F(t, 10)} + {F(h, 100)}.", f"{F(n, 100)}{u}", [DG(10 * t, h), TBL(["Fraction", "In hundredths"], [[F(t, 10), f"{F(10 * t, 100)}@1"], [F(h, 100), F(h, 100)], ["add", f"{F(n, 100)}@2"]], [0, 2], [f"1 tenth is 10 hundredths, so {F(t, 10)} = |{F(10 * t, 100)}|.", f"Add the hundredths: {10 * t} + {h} = {n}. The answer is [{F(n, 100)}]."], "Now the parts are the same size.", f"{10 * t} and {h} make {n}."), FB(100, n)], what or f"{F(t, 10)} + {F(h, 100)}",
             [f"The parts are not the same size. Change tenths to hundredths.", f"{t} × 10 = {10 * t}, so {F(t, 10)} = {F(10 * t, 100)}.", f"{F(10 * t, 100)} + {F(h, 100)} = {F(n, 100)}{u}."], "We add only when the parts are the same size.", ["Change tenths to hundredths.", f"{F(t, 10)} = {F(10 * t, 100)}.", f"The answer is {F(n, 100)}{u}."], f"Adds tops and bottoms: {F(t + h, 110)}.",
             ["Use a hundred square. 1 column is 1 tenth.", f"Shade {t} columns, then {h} squares."], ["Draw a hundred square.", f"Shade {t} columns and {h} more squares."], svg=NC(grid100(t, h, cell=20)), work=ffr("{F}" + u), keep=EQS("1 column = 10/100", f"{F(t, 10)} = [{F(10 * t, 100)}]", f"{F(10 * t, 100)} + {F(h, 100)} = [{F(n, 100)}]"), ask="Are the parts the same size?")


# ------------------------------------------------------------ the 5 days
def d1():
    S, E, Pm, M = "Subtract whole numbers with more than four digits", "Find fractions equivalent to a non-unit fraction", "Perimeter of rectangles", "Multiply up to a 4-digit number by a 1-digit number"
    return [addsub(S, "−", 43256, 17839), equiv(E, 2, 3, 4, "Use the bars. Find the fraction that is equal to 2/3."), perim(Pm, 12, 5, "m", "Find the perimeter of the rectangle."), mul1(M, 2314, 3),
            perim(Pm, 14, 6, "m", "A garden is 14 m long and 6 m wide. How long is the fence all the way around it?", 26),
            mul1(M, 1238, 4, "A stadium has 4 stands. Each stand has 1,238 seats. How many seats are there?", "how many seats there are", "seats", "There are 4,952 seats."),
            addsub(S, "−", 46052, 28736, "A stadium has 46,052 seats. 28,736 seats are full. How many seats are empty?", "how many seats are empty", "seats", "17,316 seats are empty."),
            equiv(E, 3, 5, 2, "Use the bars. Find the fraction that is equal to 3/5.")]


def d2():
    M, C, A, R = "Multiply a 2-digit number by a 2-digit number", "Compare fractions less than 1", "Calculate angles on a straight line", "Round within 1,000,000"
    return [mul2(M, 43, 26), cmpf(C, (5, 12), (2, 3), "2/3 = 8/12. 8 twelfths is more than 5 twelfths.", "Picks 5/12 because 5 and 12 are bigger numbers."), line_angle(A, [65], [65, 115], ["65°", "a"]), rnd(R, 638415, 10000),
            line_angle(A, [35, 90], [35, 55, 90], ["35°", "a", ""], right=[2]), rnd(R, 452700, 100000), mul2(M, 27, 34, "A hall has 34 rows. Each row has 27 chairs. How many chairs are there?", "how many chairs there are", "chairs", "There are 918 chairs.", n=4),
            cmpf(C, (3, 5), (3, 4), "Both have 3 parts. Fourths are bigger parts than fifths.", "Picks 3/5 because 5 is more than 4.", "Ali reads 3/5 of a book. Sara reads 3/4 of the same book. Who reads more?", ("Ali", "Sara"))]


def d3():
    D, A, Ar, C = "Divide a 4-digit number by a 1-digit number", "Add and subtract fractions with the same denominator", "Area of rectangles", "Compare decimals"
    return [div1(D, 5236, 4), fadd(A, "+", 5, 6, 8), dcmp(C, "0.62", "0.7", "Look at the tenths: 6 tenths is less than 7 tenths.", "Writes >: thinks 62 is more than 7."), area(Ar, 12, 7, "cm", "Find the area of the rectangle."),
            fadd(A, "−", 11, 4, 6, "Mona has 11/6 liters of juice. She drinks 4/6 of a liter. How much juice is left?", "how much juice is left", "liters"), area(Ar, 15, 4, "m", "A wall is 15 m long and 4 m high. Huda paints all of it. How many square meters does she paint?", 26, "square m"),
            div1(D, 7476, 6, "A farm packs 7,476 dates equally into 6 boxes. How many dates are in each box?", "how many dates are in each box", "dates", "There are 1,246 dates in each box."),
            dcmp(C, "3.4", "3.28", "Look at the tenths: 4 tenths is more than 2 tenths.", "Picks Omar: thinks 28 is more than 4.", "Ali jumps 3.4 m. Omar jumps 3.28 m. Who jumps farther?", ("Ali", "Omar"))]


def d4():
    A, I, H, T = "Add whole numbers with more than four digits", "Convert improper fractions to mixed numbers", "Equivalent fractions and decimals (hundredths)", "Multiplicative comparison: times as many"
    return [addsub(A, "+", 28467, 35758), improper(I, 13, 4, "Write 13/4 as a mixed number."), hund(H, 46), times_as(T, 6, 4, "Ali has 6 stickers. Huda has 4 times as many. How many stickers does Huda have?", "Ali", "Huda", "stickers", "how many stickers Huda has", "Huda has 24 stickers."),
            hund(H, 7), times_as(T, 5, 7, "A cat is 5 kg. A dog is 7 times as heavy. How heavy is the dog?", "Cat", "Dog", "kg", "the mass of the dog", "The dog is 35 kg."),
            addsub(A, "+", 126350, 48275, "A museum has 126,350 visitors in May and 48,275 in June. How many in all?", "how many visitors there are in all", "visitors", "There are 174,625 visitors."),
            improper(I, 13, 5, "1 pie is 5 equal slices. How many pies are 13 slices? Write a mixed number.", "pies")]


def d5():
    R, M, A, T = "Multi-step word problems: divide and interpret the remainder", "Multiply a non-unit fraction by an integer", "Angles are additive: find an unknown angle in a decomposed angle", "Add tenths and hundredths (rename tenths as hundredths)"
    return [remain(R, 50, 8, "50 children go on a trip. 1 van holds 8 children. How many vans are needed?", True, "vans", "how many vans are needed", "van"), fmul(M, 2, 5, 4), split_angle(A, 48, 37, "Find the whole angle.", "whole"), tenhun(T, 3, 24),
            split_angle(A, 75, 45, "The whole angle is 120°. Find the missing angle.", "part"), tenhun(T, 6, 17, "Omar walks 6/10 km. Then he walks 17/100 km. How far is that?", "how far Omar walks in all", "km"),
            remain(R, 45, 6, "1 shirt needs 6 buttons. Noor has 45 buttons. How many shirts can she finish?", False, "shirts", "how many shirts Noor can finish", "shirt"),
            fmul(M, 3, 8, 5, "1 cake needs 3/8 of a cup of sugar. How many cups of sugar do 5 cakes need?", "how many cups of sugar 5 cakes need", "cups")]


# the Tier 2-3 line of each old lesson: an easier way in, for its problem in 1 to 4 and its problem in 5 to 8
TIER = {
    "Subtract whole numbers with more than four digits": ("Fewer: exchange together first. Students only subtract each column.", "Give the first step: write 46,052 − 28,736 in a place value chart."),
    "Find fractions equivalent to a non-unit fraction": ("Point: count the small shaded parts on the bottom bar. Then write the number.", "Choice of 2: 3/10 or 6/10? Look at the bottom bar."),
    "Perimeter of rectangles": ("Prerequisite first: point to all 4 sides. Say 12, 5, 12, 5.", "Give the first step: 14 + 6 = 20. Students double it."),
    "Multiply up to a 4-digit number by a 1-digit number": ("Fewer: do 314 × 3 first. Then add 2,000 × 3.", "Smaller: 1,200 × 4 first. Then 38 × 4. Add the 2 parts."),
    "Multiply a 2-digit number by a 2-digit number": ("Partly done: write 258 in the first row. Students do 43 × 20 and add.", "Fewer: do 27 × 4 first. Then 27 × 30. Add."),
    "Compare fractions less than 1": ("Give the first step: 2/3 = 8/12. Students compare 5/12 and 8/12.", "Smaller: compare 1/5 and 1/4 first. Which part is bigger?"),
    "Calculate angles on a straight line": ("Prerequisite first: trace the straight line. Say “180 degrees”.", "Give the first step: 180 − 90 = 90. Students take away 35."),
    "Round within 1,000,000": ("Choice of 2: 630,000 or 640,000? Point to the closer end.", "Prerequisite first: halfway is 450,000. Is 452,700 more or less?"),
    "Divide a 4-digit number by a 1-digit number": ("Fewer: do 5,200 ÷ 4 first. Then 36 ÷ 4.", "Partly done: write 1 and 2 above the 7 and the 4. Students finish."),
    "Add and subtract fractions with the same denominator": ("Point: count the shaded parts, 1 to 11. Then ring 1 full bar.", "Give the first step: 11 − 4 = 7. Students make 1 whole."),
    "Area of rectangles": ("Fewer: do 10 × 7 first. Then 2 × 7. Add.", "Choice of 2: around the wall or inside the wall?"),
    "Compare decimals": ("Give the first step: write 0.7 as 0.70. Then compare.", "Give the first step: write 3.4 as 3.40. Then compare."),
    "Add whole numbers with more than four digits": ("Fewer: add the ones and tens first, 67 + 58. Then stop and check.", "Give the first step: write 126,350 + 48,275 in a place value chart."),
    "Convert improper fractions to mixed numbers": ("Point: count the full bars. Then count the parts that are left.", "Smaller: make 1 pie from 5 slices first. Then make the next pie."),
    "Equivalent fractions and decimals (hundredths)": ("Fewer: count 4 full columns, 40. Then count 6 more.", "Choice of 2: 0.7 or 0.07? Which one is less than 1 column?"),
    "Multiplicative comparison: times as many": ("Fewer: do 2 times as many first, 6 + 6. Then 4 times.", "Pattern first: count in 5s to 35. Then count the jumps."),
    "Multi-step word problems: divide and interpret the remainder": ("Give the first step: 50 ÷ 8 = 6 r 2. Ask: where do the 2 children go?", "Act it out: make groups of 6 with 45 counters. How many full groups?"),
    "Multiply a non-unit fraction by an integer": ("Fewer: do 2 groups first, 2/5 + 2/5. Then 2 more groups.", "Pattern first: count in 3s: 3, 6, 9, 12, 15 eighths."),
    "Angles are additive: find an unknown angle in a decomposed angle": ("Smaller: 40 + 30 first. Then 8 + 7.", "Point: show the whole angle, then the part we know."),
    "Add tenths and hundredths (rename tenths as hundredths)": ("Give the first step: 3 columns is 30 squares. Then count 24 more.", "Give the first step: 6/10 = 60/100. Students add 17."),
}
CC = {1: "4.NBT.B.4, 4.NF.A.1, 4.MD.A.3, 4.NBT.B.5", 2: "4.NBT.B.5, 4.NF.A.2, 4.MD.C.7, 4.NBT.A.3", 3: "4.NBT.B.6, 4.NF.B.3, 4.NF.C.7, 4.MD.A.3", 4: "4.NBT.B.4, 4.NF.B.3, 4.NF.C.6, 4.OA.A.1", 5: "4.OA.A.3, 4.NF.B.4, 4.MD.C.7, 4.NF.C.5"}


def make(n):
    ps = [d1, d2, d3, d4, d5][n - 1]()
    for i, p in enumerate(ps): p["_r"]["tier"] = TIER[p["_r"]["src"]][i // 4]
    return day(n, "Grade 4", ps, CC[n], tools=("column", "fractionbar", "numberline", "barmodel"))
