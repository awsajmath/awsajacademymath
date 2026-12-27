"""The 152 problems of the Grade 2 mixed review days 19 to 37 (weeks 35 to 38, Tim 27 Dec 2026). One function for each old lesson
(LESSON), with 2 new problems: the first is done together, the second alone. DAYS says which 4 lessons are on which day.
Every problem with numbers starts from an even number: days 1 to 18 (another file) keep the odd ones.
Every answer is worked out again by handoff/team/tests/mixed_review_solve_g2b.py."""
import itertools, re
from fractions import Fraction as Fr
import svg
from lessons import choices, money_svg, coins_svg
from defs._mixed_review import P, day, OWN, DONE, with_eq, bar_p, col_pics
from defs._yb18 import fr, frs, pick
from defs._yb07 import hto_chart, nl
from defs._yb15 import pvs, enl, track
from defs._yb44 import clk
from defs._yb47 import shape
from defs._yb46 import dclock
from defs._yb16 import on_ruler, tall
from defs._cc_b1 import ruler
from defs._yb55 import tally, dtable, ttable
from defs._yb54 import bar_chart, angle, lettered, shape_angles
from defs._yb52 import pictogram
from defs._yb33 import nd_rows
from defs._yb73 import nlj
from defs._yb20 import barsm, pies
from defs._w10_g2g3 import plates, bags, arr
from defs._g2_w09 import bm
from defs._g3_3dig import colm
from defs._facts20 import two_frames
from defs._cc_b3 import cmpbars, bar, area
from defs._cc_b4 import lplot
from defs.g2_count_in_50s import packs, t50
from defs.g2_odd_and_even_numbers import pairs
from defs._g2b import (RUL, NL, CV, PW, CMP, SHARE, EQB, EQ, COL, PV, BUN, HUND, TF, CNT, ARR, FB, CLK, MONEY, TRACK, SH2, ANG, GRID, PWM, LPLOT,
                       TABLE, TALLY, CUBES)

LESSON, CC = {}, {}
TO = ["T", "O"]
B10 = lambda n: {"k": "base10", "a": n, "op": "show"}
BADD = lambda a, b, op="+": {"k": "base10", "a": a, "b": b, "op": op}
E = lambda *rows, h=230: with_eq(OWN, *rows, h=h)                        # the slide's own picture with number sentences under it
LINE = lambda lo, hi, step, lab, jumps, pts=(): {"k": "line", "lo": lo, "hi": hi, "step": step, "lab": lab, "jumps": jumps, **({"pts": pts} if pts else {})}
CLOCK = lambda h, m, lab, on=None: {"k": "clock", "times": [f"{h}:{m:02d}"], "names": [lab], **({"shade": on} if on else {})}
ROUND = lambda n: (n + 5) // 10 * 10
hto = lambda n: (n // 100, n // 10 % 10, n % 10)
pl = lambda n, w: f"{n} {w}" if n != 1 else f"{n} {w[:-1]}"


def TBL(head, rows, hl, say, why, echo, ask="Fill in the table, 1 row at a time."):
    """a table that fills in step by step (the same as in _g3_mixed.py). "@1" in a cell: it comes in step 1. hl: the row in color in each step."""
    say = [ask] + say[:-1] + [f"{say[-1]} // {why} // {echo}"]; ans = ", ".join(re.findall(r"\[(.+?)\]", say[-1]))
    return {"k": "datatable", "cols": head[1:], "rows": [r[0] for r in rows], "data": [["?" if "@" in x else x for x in r[1:]] for r in rows], "corner": head[0],
            "work": {"do": "table", "head": head, "rows": rows, "hl": [-1] + hl, "say": say, "eq": ["Answer:", ans]}}


def ADDUP(V):
    """one jump on the number line for each number"""
    r = [0, *itertools.accumulate(V)]; return NL(0, r[-1], 1, labels=r, jumps=[[a, b, f"+{b - a}"] for a, b in zip(r, r[1:])])


def lesson(title, ccss):
    def put(f): LESSON[title] = lambda: f(title); CC[title] = ccss; return f
    return put


def fit(s, H=130):
    """a tall picture gets a smaller size of its own, so that 8 problems fit on 2 sheet pages (it still fills the slide)"""
    m = re.match(r'<svg[^>]*?width="([\d.]+)"[^>]*?height="([\d.]+)"', s)
    if not m or float(m[2]) <= H: return s
    k = H / float(m[2]); return re.sub(r'(?<= )(width|height)="([\d.]+)"', lambda x: f'{x[1]}="{float(x[2]) * k:.1f}"', s[:m.end()]) + s[m.end():]


def Q(tier, *a, **k):
    if k.get("svg"): k["svg"] = fit(k["svg"])
    p = P(*a, **k); p["_r"]["tier"] = tier; return p


# ------------------------------------------------------------------------------ numbers to 1,000
def shown(src, n, pic, prompt="What number is shown?", unit=""):
    h, t, o = hto(n); big = n > 99; parts = ([f"{h} hundreds"] if big else []) + [pl(t, "tens"), pl(o, "ones")]; vals = ([h * 100] if big else []) + [t * 10, o]
    return Q(f"Fewer: build only the {'hundreds' if big else 'tens'} first and count them. Then put in the rest.", src, prompt, f"{', '.join(parts)} = {n}" if not big else f"{n}{unit}",
             [PV(n) if big else PV(n, cols=TO), B10(n), PWM(n, vals) if big and o and t else PWM(n, [v for v in vals if v]) if big else BUN(n)], "the number in the picture",
             ([f"Count the hundreds: {h} hundreds is {h * 100}."] if big else []) + [f"Count the tens: {pl(t, 'tens')} is {t * 10}.", f"Count the ones: {o}.", f"{' + '.join(map(str, vals))} = {n}. The number is {n}."],
             "Count the big pieces first. Then count the small pieces.", ["Count the hundreds first." if big else "Count the tens first.", "Then count the tens and ones." if big else "Then count the ones.", f"The number is {n}."],
             (f"Writes {h * 100 + o * 10 + t}: mixes up the tens and the ones." if big and t != o else f"Writes {o * 10 + t}: mixes up the tens and the ones."), [f"Build {n} with base 10 blocks.", "Touch each block and count."],
             ["Draw a square for 100, a line for 10 and a dot for 1." if big else "Draw a line for each ten and a dot for each one.", "Count them. Write the number."], svg=pic,
             work=fr("The number is {B}") if big else fr("{B} tens and {B} ones = {B}"),
             keep=([E(f"{h} hundreds = [{h * 100}]")] if big else []) + [E(f"{pl(t, 'tens')} = [{t * 10}]"), E(f"{pl(o, 'ones')} = [{o}]"), E(f"{' + '.join(map(str, vals))} = [{n}]")], ask="Which pieces do we count first?")


@lesson("Represent numbers to 100", "2.NBT.A.1")
def _(s): return [shown(s, n, svg.base10(n // 10, n % 10, s=12)) for n in (48, 74)]


@lesson("Represent numbers to 1,000", "2.NBT.A.1")
def _(s): return [shown(s, n, svg.base10_hto(*hto(n), s=8)) for n in (246, 408)]


@lesson("Hundreds, tens and ones", "2.NBT.A.1")
def _(s): return [shown(s, n, hto_chart(*hto(n))) for n in (624, 850)]


@lesson("Break apart numbers to 100", "2.NBT.A.1")
def _(s):
    def one(n, a, pic, prompt, work, st, wrong, tier): return Q(tier, s, prompt, f"{n} = {a} + {n - a}", [PWM(n, [a, "?"], n - a), BUN(n), PW(n, [a, "?"], answer=n - a)], f"the 2 parts of {n}", st + [f"{n} = {a} + {n - a}."],
        "The 2 parts together make the whole number.", [f"The whole is {n}.", f"One part is {a}.", f"{n} is {a} and {n - a}."], wrong, [f"Build {n} with base 10 blocks.", f"Move {a} to one side. Count the rest: {n - a}."],
        ["Draw a big circle for the whole and 2 circles for the parts.", f"Write {a} in one part. Find the other part."], svg=pic, work=work, keep=[OWN, E(f"{a // 10} tens = [{a}]"), E(f"{n} = {a} + [{n - a}]")], ask="What is the whole?")
    return [one(68, 60, svg.base10(6, 8, s=17), "Break apart 68 into tens and ones.", fr("68 = {B} + {B}"), ["Look at the tens and the ones.", "6 tens is 60. The ones are 8."], "Writes 6 + 8: 6 tens is 60, not 6.", "Fewer: count only the tens first, 10, 20, 30, 40, 50, 60."),
            one(42, 30, svg.base10(3, 12, s=17), "Break apart 42 in a different way. Use the picture.", fr("42 = 30 + {B}"), ["Look at the picture. 1 ten is now 10 ones.", "3 tens is 30. Count the ones: 12."], "Writes 2: 1 ten is still 10 ones, so there are 12 ones.", "Give the first step: 42 is 4 tens and 2 ones. Break 1 ten into 10 ones.")]


@lesson("Break apart numbers to 1,000", "2.NBT.A.1, 2.NBT.A.3")
def _(s):
    def value(n, i, opts):
        d = int(str(n)[i]); v = d * 10 ** (2 - i); nm = ["hundreds", "tens", "ones"][i]
        return Q(f"Point to the {d} in the chart. Which column is it in?", s, f"What is the value of the {d} in {n}? Circle it.", f"{v}", [PV(n), PWM(n, [x if k != i else "?" for k, x in enumerate((n // 100 * 100, n // 10 % 10 * 10, n % 10))], v), B10(n)], f"the value of the {d} in {n}",
                 [f"Find the {d} in {n}. It is in the {nm} column.", f"{d} {nm} is {v}. The value of the {d} is {v}."], "The column tells how much a digit is worth.", [f"The {d} is in the {nm}.", f"{d} {nm} is {v}.", f"The {d} is worth {v}."],
                 f"Picks {d}: does not look at the column.", [f"Build {n} with base 10 blocks.", f"Point to the {nm}. Count them."], [f"Draw an H, T, O chart. Write {n} in it.", f"Ring the {d}. Read the column name."], svg=hto_chart(*hto(n)), work=choices(opts),
                 keep=[{"k": "pv", "cols": "H T O", "rows": [str(n)], "ring": [[0, "HTO"[i]]], "hl": ["HTO"[i]]}, E(f"{d} {nm} = [{v}]")], ask=f"Which column is the {d} in?")
    n, h, t, o = 648, 6, 4, 8
    return [Q("Fewer: write the hundreds first, 600. Then find the tens.", s, "Find the missing part.", "40", [PWM(n, [600, "?", 8], 40), PV(n), B10(n)], "the missing part of 648",
              ["648 has 6 hundreds, 4 tens and 8 ones.", "The tens are missing. 4 tens is 40.", "648 = 600 + 40 + 8. The missing part is 40."], "Each digit has its own value: hundreds, tens and ones.", ["6 hundreds, 4 tens, 8 ones.", "4 tens is 40.", "The missing part is 40."], "Writes 4: 4 tens is 40, not 4.",
              ["Build 648 with base 10 blocks.", "Hide the tens. Count what is hidden."], ["Draw an H, T, O chart.", "Write the value under each digit: 600, 40, 8."], svg=hto_chart(6, 4, 8), work=fr("648 = 600 + {B} + 8"), keep=[E("6 hundreds, 4 tens, 8 ones"), E("4 tens = [40]"), E("648 = 600 + [40] + 8")], ask="Which part is missing: hundreds, tens or ones?"),
            value(274, 1, ["7", "70", "700"])]


@lesson("Break apart numbers to 1,000 in different ways", "2.NBT.A.3")
def _(s):
    def one(n, a):
        h, t, o = hto(n); m = n - a - o; k = m // 100
        return Q(f"Give the first step: {n} is {h * 100} + {t * 10} + {o}. Then move {k} hundred to the tens.", s, "Find the missing part. Use the picture.", f"{m}", [PWM(n, [a, "?", o], m), PV(n), PW(n, [a, "?", o], answer=m)], f"the missing part of {n}",
                 [f"The first part is {a}. The last part is {o}.", f"The middle part is {k} hundred and {t} tens. That is {m}.", f"{n} = {a} + {m} + {o}. The missing part is {m}."], "We can break a number apart in many ways. The whole stays the same.", ["Look at the middle part.", f"{k} hundred and {t} tens is {m}.", f"The missing part is {m}."],
                 f"Writes {t * 10}: forgets the {k} hundred in the middle part.", [f"Build {n} with base 10 blocks.", f"Take away {a} and {o}. Count what is left: {m}."], [f"Draw {n} with squares, lines and dots.", f"Ring {a}. Ring {o}. Count the rest."],
                 svg=svg.side_by_side(svg.base10_hto(a // 100, 0, 0, s=7), svg.base10_hto(k, t, 0, s=7), svg.base10_hto(0, 0, o, s=7), gap=46), work=fr(f"{n} = {a} + " + "{B}" + f" + {o}"), keep=[OWN, E(f"100 + {t * 10} = [{m}]"), E(f"{n} = {a} + [{m}] + {o}")], ask="What do we have in the middle part?")
    return [one(364, 200), one(436, 300)]


def wcards(*ws):
    """the 3 parts of a number in words, on cards in the colors of the hundreds, tens and ones"""
    x, b = 2, ""
    for w, c in zip(ws, ("#d5ecd0", "#fdeebb", "#f8cfcb")):
        wd = len(w) * 16 + 40; b += f'<rect x="{x}" y="2" width="{wd}" height="66" fill="{c}" stroke="#222" stroke-width="2.5"/><text x="{x + wd / 2}" y="45" font-size="30" font-weight="700" text-anchor="middle" font-family="Arial">{w}</text>'; x += wd + 12
    return svg._svg(x, 70, b)


@lesson("Read and write numbers to 1,000 in words, numerals and expanded form", "2.NBT.A.3")
def _(s): return [
    Q("Fewer: write only the hundreds first: 200. Then the tens. Then the ones.", s, "Write 278 in expanded form.", "278 = 200 + 70 + 8", [PV(278), PWM(278, [200, 70, 8]), B10(278)], "the value of each digit in 278", ["2 hundreds is 200.", "7 tens is 70. 8 ones is 8.", "278 = 200 + 70 + 8."],
      "Expanded form shows the value of each digit.", ["2 hundreds is 200.", "7 tens is 70.", "278 is 200 + 70 + 8."], "Writes 2 + 7 + 8: writes the digits, not the values.", ["Build 278 with base 10 blocks.", "Say the value of each part: 200, 70, 8."], ["Draw an H, T, O chart. Write 278.", "Write the value under each digit."],
      svg=svg.base10_hto(2, 7, 8, s=8), work=fr("278 = {B} + {B} + {B}"), keep=[E("2 hundreds = [200]"), E("7 tens = [70]", "8 ones = [8]", h=200), E("278 = [200] + [70] + [8]")], ask="How much is each digit worth?"),
    Q("Fewer: do 1 card at a time. Write 400 first. Then write 60.", s, "Read the words. Write the number.", "462", [PV(462), PWM(462, [400, 60, 2]), B10(462)], "the number for the words", ["Four hundred is 400.", "Sixty is 60. Two is 2.", "400 + 60 + 2 = 462. The number is 462."],
      "The first word tells the hundreds. Then come the tens and the ones.", ["Four hundred is 400.", "Sixty is 60. Two is 2.", "The number is 462."], "Writes 400602: writes each part next to the other.", ["Build each part with base 10 blocks.", "Put the parts together. Count them."], ["Write 400, 60 and 2 one under the other.", "Add them."],
      svg=wcards("four hundred", "sixty", "two"), work=fr("The number is {B}"), keep=[E("four hundred = [400]"), E("sixty = [60]", "two = [2]", h=120), E("400 + 60 + 2 = [462]")], ask="How many hundreds do you hear?")]


@lesson("Find 1, 10 or 100 more or less", "2.NBT.B.8")
def _(s):
    def one(n, d, up):
        r = n + d if up else n - d; i = {1: 2, 10: 1, 100: 0}[d]; nm = ["hundred", "ten", "one"][i]; w = "more" if up else "less"; dg = int(str(n)[i]); rd = int(str(r)[i]); ns = {"hundred": "hundreds", "ten": "tens", "one": "ones"}[nm]
        return Q(f"Choice of 2: does the {'hundreds' if d == 100 else 'tens'} digit change, or the ones digit? Point to it.", s, f"What is {d} {w} than {n}?", f"{r}", [PV(n), B10(n), NL(n - d if not up else n, n if not up else r, d, jumps=[[n, r, f"{'+' if up else '−'}{d}"]])], f"the number that is {d} {w} than {n}",
                 [f"{d} is 1 {nm}. Look at the {ns}: {dg}.", f"{'Add' if up else 'Take away'} 1 {nm}: {dg} {ns} {'become' if dg > 1 else 'becomes'} {rd} {ns}.", f"The other digits stay the same. {d} {w} than {n} is {r}."], f"{d} {w} changes only the {ns} digit here.", [f"{d} is 1 {nm}.", f"Only the {ns} change.", f"{d} {w} is {r}."],
                 f"Writes {n + 1 if up else n - 1}: changes the ones." if d != 1 else f"Writes {n + 10}: changes the tens.", [f"Build {n} with base 10 blocks.", f"{'Put in' if up else 'Take away'} 1 {nm}. Count again."], ["Draw an H, T, O chart with counters.", f"{'Draw 1 more' if up else 'Cross out 1'} {nm}."], svg=pvs(*hto(n)), work=fr(f"{d} {w}: " + "{B}"),
                 keep=[{"k": "pv", "cols": "H T O", "rows": [str(n)], "hl": ["HTO"[i]]}, {"k": "pv", "cols": "H T O", "rows": [str(n), str(r)], "hl": ["HTO"[i]]}, {"k": "eq", "rows": [f"{n} {'+' if up else '−'} {d} = [{r}]"]}], ask="Which digit changes?")
    return [one(284, 10, True), one(642, 100, False)]


def sign(a, b, W=688):
    """2 numbers with an empty circle for the sign"""
    m = W / 2; T = lambda x, t: f'<text x="{x}" y="42" text-anchor="middle" font-family="Andika, sans-serif" font-size="38" font-weight="700" fill="#1a1a1a">{t}</text>'
    return svg._svg(W, 60, T(157, a) + f'<circle cx="{m}" cy="30" r="26" fill="#fff" stroke="#1a1a1a" stroke-width="3"/>' + T(531, b))


@lesson("Compare numbers to 1,000", "2.NBT.A.4")
def _(s):
    def one(a, b, why):
        sg = ">" if a > b else "<"; hi, lo = max(a, b), min(a, b); i = next(i for i in range(3) if str(a)[i] != str(b)[i]); nm = ["hundreds", "tens", "ones"][i]; A, B = int(str(a)[i]), int(str(b)[i])
        return Q(f"Fewer: look at only 1 column. Compare the {nm}: {A} and {B}.", s, "Write &lt; or &gt;.", f"{a} {sg.replace('<', '&lt;').replace('>', '&gt;')} {b}", [PV(hi), NL(min(a, b) // 100 * 100, (max(a, b) + 99) // 100 * 100, 10 if hi // 100 == lo // 100 else 20, marks=[a, b], labels="ends"), B10(hi)], "which number is greater",
                 [why, f"Compare the {nm}: {pl(A, nm)} is {'more' if A > B else 'less'} than {pl(B, nm)}.", f"The open side of the sign goes next to {hi}. {a} is {'greater' if a > b else 'less'} than {b}."], "Compare the hundreds first. If they are the same, compare the tens.", ["Start with the hundreds.", f"Compare the {nm}.", f"{a} is {'greater' if a > b else 'less'} than {b}."],
                 "Writes the sign the wrong way. The open side is next to the greater number.", ["Build the 2 numbers with base 10 blocks.", "Put them side by side. Compare the big blocks first."], ["Write the 2 numbers in an H, T, O chart.", "Ring the first digits that are different."], svg=svg.stack(svg.side_by_side(pvs(*hto(a)), pvs(*hto(b)), gap=56), sign(a, b), gap=14),
                 keep=[OWN, {"k": "pv", "cols": "H T O", "rows": [str(a), str(b)], "hl": ["HTO"[i]]}, {"k": "eq", "rows": [f"{a} [{sg}] {b}"], "size": 48}], ask="Which column do we compare first?")
    return [one(436, 463, "The hundreds are the same: 4 and 4."), one(528, 519, "The hundreds are the same: 5 and 5.")]


@lesson("Order numbers to 1,000", "2.NBT.A.4")
def _(s):
    def one(ns, say1, wrong, up=True):
        o = sorted(ns, reverse=not up); w = "smallest to greatest" if up else "greatest to smallest"; lo, hi = min(ns) // 100 * 100, max(ns) // 100 * 100 + 100
        return Q(f"Fewer: compare only {ns[0]} and {ns[1]} first. Then put in {ns[2]}.", s, f"Order the numbers from {w}.", ", ".join(map(str, o)), [NL(lo, hi, 10 if hi - lo < 300 else 100, marks=ns, labels="ends" if hi - lo < 300 else "all"), PV(o[0]), PV(o[2])], f"the order of the 3 numbers",
                 [say1, f"So the {'smallest' if up else 'greatest'} number is {o[0]}. The next number is {o[1]}.", f"The order is {o[0]}, {o[1]}, {o[2]}."], "Compare the hundreds first, then the tens, then the ones.", ["Compare the hundreds first.", "Then compare the tens.", f"{o[0]}, {o[1]}, {o[2]}."], wrong,
                 ["Write each number on a card.", "Put the cards in order. Check with a partner."], [f"Draw a number line from {lo} to {hi}.", "Mark the 3 numbers."], svg=dtable(["H", "T", "O"], [list(str(n)) for n in ns], widths=[100, 100, 100], rh=54, fs=30), work=fr("{B}, {B}, {B}"),
                 keep=[{"k": "pv", "cols": "H T O", "rows": [str(n) for n in ns], "hl": ["T" if len({n // 100 for n in ns}) == 1 else "H"]}, {"k": "cards", "items": [str(n) for n in ns], "now": [ns.index(o[0])]}, {"k": "cards", "items": [str(n) for n in o]}], ask="Which column do we compare first?")
    return [one([246, 264, 204], "The hundreds are the same. Compare the tens: 4, 6 and 0.", "Writes 264 first: starts with the greatest number."), one([380, 830, 308], "Compare the hundreds: 3, 8 and 3. 830 has the most hundreds.", "Writes 308 first: starts with the smallest number.", up=False)]


def write_in(s):
    """the empty boxes of a number track get round corners, so that Show answer writes in them"""
    X = [float(x) for x in re.findall(r'<text x="([\d.]+)"', s)]
    def one(m): x, w = float(m[1]), float(m[2]); return m[0] if any(x < t < x + w for t in X) else m[0].replace("<rect", '<rect rx="2"')
    return re.sub(r'<rect x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', one, s)


@lesson("Count in 2s, 5s and 10s", "2.NBT.A.2")
def _(s):
    def one(d, seq, at):
        miss = [seq[i] for i in at]; L = lambda q: [x for x in q]
        return Q(f"Fewer: count in {d}s together from {seq[0]}. Stop at the first empty box.", s, f"Count in {d}s. Write the missing numbers.", " and ".join(map(str, miss)), [NL(seq[0], seq[-1], d, jumps=[[a, b, f"+{d}"] for a, b in zip(seq, seq[1:])]), HUND(shade=seq), {"k": "countingstick", "step": d, "from": seq[0]}], "the missing numbers",
                 [f"The numbers go up by {d} each time.", f"{seq[at[0] - 1]} and {d} more is {miss[0]}.", f"{seq[at[1] - 1]} and {d} more is {miss[1]}. The missing numbers are {miss[0]} and {miss[1]}."], f"Each number is {d} more than the number before.", [f"Count in {d}s.", f"{seq[at[0] - 1]}, then {miss[0]}.", f"The numbers are {miss[0]} and {miss[1]}."],
                 f"Writes {seq[at[0] - 1] + 1}: counts in 1s.", [f"Put counters in groups of {d}.", f"Count the groups in {d}s."], ["Draw a number line.", f"Draw a jump of {d} each time."], svg=write_in(track([("" if i in at else str(x)) for i, x in enumerate(seq)], w=86, h=62, fs=30)),
                 keep=[OWN, LINE(seq[0], seq[-1], d, d, [[seq[at[0] - 1], miss[0], f"+{d}"]]), DONE], ask="How much do the numbers go up each time?")
    return [one(5, [20, 25, 30, 35, 40, 45, 50], [3, 5]), one(2, [26, 28, 30, 32, 34, 36, 38], [2, 5])]


@lesson("Count in 50s", "2.NBT.A.2")
def _(s):
    return [Q("Fewer: count only the first 2 packs: 50, 100. Then go on, 1 pack at a time.", s, "Each pack has 50 cards. How many cards are in 8 packs?", "400 cards", [NL(0, 400, 50, jumps=[[i * 50, i * 50 + 50, "+50"] for i in range(8)]), MONEY([50] * 8), PV(400)], "how many cards there are", ["Each pack is 50. Count in 50s, 1 for each pack.", "50, 100, 150, 200, 250, 300, 350, 400.", "8 packs is 400 cards."],
              "2 packs of 50 make 100.", ["Each pack is 50.", "Count in 50s, 8 times.", "There are 400 cards."], "Counts the packs in 10s and writes 80.", ["Put out 8 cards with 50 on each.", "Touch 1 card for each count."], ["Draw 8 boxes. Write 50 in each.", "Ring 2 boxes to make 100."], svg=packs(8), work=fr("{B} cards"), keep=[OWN, LINE(0, 400, 50, 50, [[i * 50, i * 50 + 50, ""] for i in range(8)]), E("8 packs = [400] cards")], ask="How many cards are in 1 pack?"),
            Q("Pattern first: say 50, 100, 150, 200. Then start at 450.", s, "Count in 50s. Write the missing numbers.", "550 and 700", [NL(450, 700, 50, jumps=[[x, x + 50, "+50"] for x in range(450, 700, 50)]), TBL(["Add 50", "Number"], [["500 + 50", "550@1"], ["650 + 50", "700@2"]], [0, 1], ["Go up by 50 each time: {500} + {50} = |550|.", "{650} + {50} = |700|. The missing numbers are [550] and [700]."], "Each number is 50 more.", "The numbers are 550 and 700."), {"k": "countingstick", "step": 50, "from": 450}], "the missing numbers", ["The numbers go up by 50 each time.", "500 and 50 more is 550.", "650 and 50 more is 700. The missing numbers are 550 and 700."],
              "Each number is 50 more than the number before.", ["Count in 50s.", "500, then 550.", "The numbers are 550 and 700."], "Writes 600 after 500: counts in 100s.", ["Use 50 dh coins.", "Put down 1 more coin for each count."], ["Draw a number line from 450 to 700.", "Draw a jump of 50 each time."], svg=write_in(t50([450, 500, None, 600, 650, None], cell=92, h=64, fs=30)),
              keep=[OWN, LINE(450, 700, 50, 50, [[500, 550, "+50"]]), DONE], ask="How much do the numbers go up each time?")]


def nline(src, lo, hi, n, v, lab):
    st = (hi - lo) // n; k = (v - lo) // st
    return Q(f"Prerequisite first: count the {n} spaces. Say {lo}, {lo + st}, {lo + 2 * st} and point.", src, "What number is the arrow at?", f"{v}", [NL(lo, hi, st, marks=[v], labels="ends"), NL(lo, v, st, jumps=[[x, x + st, f"+{st}"] for x in range(lo, v, st)]), {"k": "countingstick", "step": st, "from": lo} if hi <= 100 else PV(v)], "the number at the arrow",
             [f"The line goes from {lo} to {hi}. It has {n} equal spaces.", f"Each space is {st}.", f"Start at {lo}. Count {k} spaces in {st}s. The arrow is at {v}."], "Find how much 1 space is. Then count the spaces.", [f"Each space is {st}.", f"Count in {st}s from {lo}.", f"The arrow is at {v}."], f"Writes {lo + k}: counts each space as 1.",
             [f"Make a line on the floor from {lo} to {hi}.", f"Walk {k} spaces. Count in {st}s."], [f"Write the number under each mark: {lo}, {lo + st}, {lo + 2 * st} ...", "Read the number at the arrow."], svg=nl(lo, hi, n, labels=lab, arrows=[(v, None)], W=640, fs=28), keep=[OWN, LINE(lo, hi, st, "ends", [[lo, lo + st, f"+{st}"]]), DONE], ask="How much is 1 space?")


@lesson("Number line to 100", "2.MD.B.6")
def _(s): return [nline(s, 0, 100, 10, 70, "ends"), nline(s, 40, 60, 10, 54, [40, 60])]


@lesson("Number line to 1,000", "2.MD.B.6")
def _(s): return [nline(s, 200, 300, 10, 260, "ends"), nline(s, 600, 800, 10, 740, "ends")]


@lesson("Estimate on a number line to 1,000", "2.MD.B.6")
def _(s):
    def one(lo, v):
        hi, m = lo + 100, lo + 50; r = hi if v > m else lo
        return Q(f"Give the first step: put a finger on the middle, {m}. Is the arrow before or after it?", s, f"Is the arrow closer to {lo} or {hi}?", f"{r}", [NL(lo, hi, 10, labels=[lo, m, v, hi], jumps=[[v, r, f"{chr(43) if r > v else chr(8722)}{abs(r - v)}"]]), TBL(["To this number", "Steps of 10"], [[f"{lo}", f"{(v - lo) // 10}@1"], [f"{hi}", f"{(hi - v) // 10}@2"]], [0, 1, 0 if r == lo else 1], [f"Count back from the arrow to {{{lo}}}: |{(v - lo) // 10}| steps.", f"Count on from the arrow to {{{hi}}}: |{(hi - v) // 10}| steps.", f"The arrow is closer to [{r}]."], "Fewer steps means closer.", f"It is closer to {r}."), {"k": "rounding", "n": v, "to": 100}], "the closer hundred",
                 [f"Halfway between {lo} and {hi} is {m}.", f"The arrow is {'after' if v > m else 'before'} the middle, near {v}.", f"So the arrow is closer to {r}."], f"{'After' if v > m else 'Before'} the middle, the closer number is {r}.", [f"Halfway is {m}.", f"The arrow is {'after' if v > m else 'before'} {m}.", f"It is closer to {r}."], f"Picks {lo if r == hi else hi}: does not look at the middle.",
                 [f"Make a line on the floor from {lo} to {hi}.", "Stand at the arrow. Which end is fewer steps away?"], [f"Mark the middle: {m}.", "Draw a jump from the arrow to each end."], svg=nl(lo, hi, 10, labels=[lo, m, hi], arrows=[(v, "?")], W=640, fs=28), work=fr("It is closer to {B}"),
                 keep=[{"k": "line", "lo": lo, "hi": hi, "step": 10, "lab": [lo, m, hi], "half": m}, {"k": "line", "lo": lo, "hi": hi, "step": 10, "lab": [lo, m, hi], "half": m, "pts": [[v, "", "r"]]}, {"k": "line", "lo": lo, "hi": hi, "step": 10, "lab": [lo, m, hi], "ring": [r], "jumps": [[v, r, "closer"]], "pts": [[v, "", "r"]]}], ask="What number is halfway?")
    return [one(400, 480), one(600, 630)]


@lesson("Odd and even numbers", "2.OA.C.3")
def _(s):
    def one(n, per):
        k, odd = n // 2, n % 2; w = "odd" if odd else "even"
        return Q("Fewer: ring 1 pair at a time. Say “pair” each time. Is 1 left over?", s, f"{n} dots. Make pairs. Is {n} odd or even?" if not odd else f"Make pairs with the dots. Is {n} odd or even?", f"{k} pairs; {w}", [dict(TALLY(["dots"], [n]), work={"do": "twos", "rows": [["dots", n]], "by": 2, "unit": "none", "say": [f"Here are {{{n}}}. Put them in 2s.", f"Ring each pair. There are |{k}| pairs. {'1 is' if odd else '0 are'} left over.", f"{n} makes [{k}] pairs, so it is [{w}]. // {'Odd numbers have 1 left over.' if odd else 'Even numbers make pairs.'} // {n} is {w}."], "eq": [f"{k} pairs:", w]}), CUBES([k + odd, k]), PW(n, [k + odd, k])], f"if {n} is odd or even",
                 [f"Ring the dots in 2s. There are {k} pairs.", f"{'1 dot is left over' if odd else 'No dot is left over'}, so {n} is {w}."], "Even numbers make pairs. Odd numbers have 1 left over.", ["Put the dots in pairs.", "1 is left over." if odd else "Nothing is left over.", f"{n} is {w}. It has {k} pairs."], f"Says {'even' if odd else 'odd'}: does not check for 1 left over.",
                 [f"Take {n} counters.", "Put them in 2s. Look for 1 left over."], [f"Draw {n} dots in 2 rows.", "Draw a ring around each pair."], svg=pairs(n, per_row=per, r=19), work=fr("{B} pairs") + fr(pick("odd", "even")),
                 keep=[{"k": "arr", "r": 2, "c": k, "hc": list(range(k))} if not odd else {"k": "own"}, {"k": "eq", "rows": [f"{n} = {k} + {k}", f"[{w}]"]} if not odd else {"k": "eq", "rows": [f"{n} = {k} + {k} + 1", f"[{w}]"]}], ask="Does every dot have a partner?")
    return [one(18, 6), one(17, 6)]


@lesson("Estimate answers", "2.NBT.B.7")
def _(s):
    def one(a, b, op):
        A, B = ROUND(a), ROUND(b); r = A + B if op == "+" else A - B; o = op.replace("-", "−"); lo = lambda n: n // 10 * 10
        near = lambda n: f"{n} is between {lo(n)} and {lo(n) + 10}. It is closer to {ROUND(n)}."
        ln = lambda n: {"k": "line", "lo": lo(n), "hi": lo(n) + 10, "step": 1, "lab": "ends", "pts": [[n, str(n), "r"]], "ring": [ROUND(n)]}
        return Q(f"Give the first step: {a} is close to {A}. Students find the ten for {b}.", s, f"Estimate {a} {o} {b}. Use the nearest 10s.", f"{A} {o} {B} = {r}", [NL(lo(a), lo(a) + 10, 1, marks=[a]), NL(lo(b), lo(b) + 10, 1, marks=[b]), COL(o, A, B)], f"about how much {a} {o} {b} is",
                 [near(a), near(b), f"{A} {o} {B} = {r}. The answer is about {r}."], "Numbers that end in 0 are easy to add and subtract.", [f"{a} is close to {A}.", f"{b} is close to {B}.", f"It is about {r}."], f"Works out the exact answer: {a} {o} {b} = {a + b if op == '+' else a - b}.",
                 [f"Find {a} and {b} on a 100 chart.", "Walk to the closest ten."], ["Draw a number line for each number.", "Ring the closer ten."], svg=svg.stack(*[nl(lo(n), lo(n) + 10, 10, labels="ends", dots=[n], W=520, fs=28) for n in (a, b)], gap=22), work=fr("{B} " + o + " {B} = {B}"), keep=[ln(a), ln(b), {"k": "eq", "rows": [f"{a} {o} {b}", f"{A} {o} {B} = [{r}]"]}], ask="Do we need the exact answer?")
    return [one(62, 29, "+"), one(78, 41, "-")]


@lesson("Complements to 100", "2.NBT.B.5")
def _(s):
    def one(a, story=None, unit=""):
        t = (a + 9) // 10 * 10; r = 100 - a
        return Q(f"Fewer: go to the next ten first. {a} + {t - a} = {t}. Then go to 100.", s, story or f"What number makes 100 with {a}?", f"{r}{unit}", [PW(100, [a, "?"], answer=r), NL(a, 100, 1, labels=[a, t, 100], jumps=[[a, t, f"+{t - a}"], [t, 100, f"+{100 - t}"]]), PWM(100, [a, "?"], r)], f"the number that goes with {a} to make 100",
                 [f"The whole is 100. One part is {a}.", f"Jump to the next ten: {a} + {t - a} = {t}. Then {t} + {100 - t} = 100.", f"{t - a} + {100 - t} = {r}. So {a} + {r} = 100."], "Go to the next ten first. Then go to 100.", [f"{a} and {t - a} is {t}.", f"{t} and {100 - t} is 100.", f"{a} and {r} make 100."], f"Writes {r + 10}: makes 10 tens and also adds the ones.",
                 [f"Build {a} with base 10 blocks.", f"Put in ones to make {t}. Put in tens to make 100."], ["Draw a number line that ends at 100.", f"Jump from {a} to {t}, then to 100."], svg=bm(100, [a, "?"], W=460, h=58), work=fr(f"{a} + " + "{B} = 100"), keep=[OWN, LINE(a // 10 * 10, 100, 1 if a > 60 else 2, [a, t, 100], [[a, t, f"+{t - a}"], [t, 100, f"+{100 - t}"]]), {"k": "eq", "rows": [f"{a} + [{r}] = 100"]}], ask="What is the whole?")
    return [one(36), one(82)]


@lesson("Add and subtract 100s", "2.NBT.B.8")
def _(s): return [plus10s(s, 426, 300, "+"), plus10s(s, 850, 400, "-")]


def plus10s(src, a, b, op):
    r = a + b if op == "+" else a - b; o = op.replace("-", "−"); i = 0 if b > 99 else 1; u = [100, 10][i]; ns, c = [("hundreds", "H"), ("tens", "T")][i]; d, e, f = int(str(a)[i]), b // u, int(str(r)[i])
    return Q(f"Fewer: {'add' if op == '+' else 'take away'} only 1 {ns[:-1]} at a time. Count {'on' if op == '+' else 'back'} in {u}s, {e} times.", src, f"Find {a} {o} {b}.", f"{r}", [PV(a), COL(o, a, b), NL(min(a, r), max(a, r), u, jumps=[[x, x + (u if op == "+" else -u), f"{'+' if op == '+' else '−'}{u}"] for x in range(a, r, u if op == "+" else -u)])], f"{a} {o} {b}",
             [f"{b} is {e} {ns}. Look at the {ns} in {a}: {d}.", f"{d} {ns} {o} {e} {ns} = {f} {ns}.", f"The other digits stay the same. {a} {o} {b} = {r}."], f"We {'add' if op == '+' else 'subtract'} {ns}, so only the {ns} digit changes.", [f"{b} is {e} {ns}.", f"{'Add' if op == '+' else 'Subtract'} the {ns}: {f} {ns}.", f"{a} {o} {b} = {r}."],
             f"Changes the wrong digit: {a + e if op == '+' else a - e}.", [f"Build {a} with base 10 blocks.", f"{'Put in' if op == '+' else 'Take away'} {e} {ns}. Count again."], ["Draw an H, T, O chart with counters.", f"{'Draw' if op == '+' else 'Cross out'} {e} {ns}."], svg=pvs(*hto(a)), work=fr(f"{a} {o} {b} = " + "{B}"),
             keep=[{"k": "pv", "cols": "H T O", "rows": [str(a)], "hl": [c]}, {"k": "pv", "cols": "H T O", "rows": [str(a), str(r)], "hl": [c]}, {"k": "eq", "rows": [f"{a} {o} {b} = [{r}]"]}], ask="Which digit changes?")


# ------------------------------------------------------------------------------ add and subtract
@lesson("Add and subtract 10s", "2.NBT.B.8")
def _(s): return [plus10s(s, 246, 30, "+"), plus10s(s, 468, 40, "-")]


@lesson("Near doubles", "2.OA.B.2")
def _(s):
    def one(a, b):
        t = min(a, b)
        return Q(f"Fewer: count only the double first, {t} + {t}. Then count on 1.", s, f"Find {a} + {b}. Use a double.", f"{t} + {t} + 1 = {a + b}", [TF(a, b), NL(0, 20, 1, marks=[2 * t], jumps=[[2 * t, 2 * t + 1, "+1"]]), PWM("?", [a, b], a + b)], f"{a} + {b}", [f"{a} and {b} are neighbors. Use the double {t} + {t} = {2 * t}.", f"{max(a, b)} is 1 more than {t}, so add 1: {2 * t} + 1 = {a + b}."],
                 "A near double is a double and 1 more.", [f"Double: {t} + {t} = {2 * t}.", "Add 1 more.", f"{a} + {b} = {a + b}."], f"Writes {2 * t}: forgets the 1 more.", [f"Make a row of {a} cubes and a row of {b} cubes.", "Find the 1 cube with no partner."], [f"Draw {a} dots. Draw {b} dots under them.", "Ring the 1 more."], svg=nd_rows(a, b, ring=False), work=fr(f"{t} + {t} + " + "{B} = {B}"),
                 keep=[E(f"{t} + {t} = [{2 * t}]"), E(f"{2 * t} + 1 = [{a + b}]")], ask="Which double is close?")
    return [one(6, 7), one(8, 9)]


@lesson("Add within 20: pick a fast way", "2.OA.B.2")
def _(s):
    def one(a, b):
        hi, lo = max(a, b), min(a, b); g = 10 - hi
        return Q(f"Fewer: fill the ten frame first. {hi} needs {g} more to make 10.", s, f"Find {a} + {b}. Make 10 first.", f"{hi} + {g} + {lo - g} = {a + b}", [TF(hi, lo), NL(0, 20, 1, jumps=[[hi, 10, f"+{g}"], [10, a + b, f"+{lo - g}"]]), PWM(lo, [g, lo - g])], f"{a} + {b}", [f"Start with the greater number, {hi}. It needs {g} to make 10.", f"Break apart {lo}: {g} and {lo - g}.", f"{hi} + {g} = 10. 10 + {lo - g} = {a + b}. So {a} + {b} = {a + b}."],
                 "It is easy to add to 10.", [f"{hi} and {g} make 10.", f"{lo - g} more are left.", f"{a} + {b} = {a + b}."], f"Adds all of {lo} after 10: 10 + {lo} = {10 + lo}.", [f"Put {hi} counters in 1 ten frame and {lo} in the other.", f"Move {g} to fill the first frame."], ["Draw 2 ten frames.", "Fill the first one. Then count the rest."], svg=two_frames(hi, lo, cell=40), work=fr(f"{hi} + " + "{B} + {B} = {B}"),
                 keep=[OWN, {"k": "eq", "rows": [f"{lo} = {g} + {lo - g}"]}, {"k": "gk", "p": [["tf", hi, lo, {}], ["eq", f"10 + {lo - g} = [{a + b}]", 38]]}], ask="Which number is closer to 10?")
    return [one(4, 7), one(6, 8)]


@lesson("Subtract within 20: think of the add fact", "2.OA.B.2")
def _(s):
    def one(w, a):
        r = w - a
        return Q(f"Fewer: count on from {a} to {w} on your fingers. How many fingers?", s, f"Find {w} − {a}. Think: {a} + ? = {w}.", f"{r}", [PW(w, [a, "?"], answer=r), NL(0, 20, 1, marks=[a, w], jumps=[[a, w, f"+{r}"]]), PWM(w, [a, "?"], r)], f"{w} − {a}", [f"The whole is {w}. One part is {a}.", f"Think: {a} + what = {w}? {a} + {r} = {w}.", f"So {w} − {a} = {r}."], "Adding and subtracting use the same 3 numbers.",
                 [f"{a} and what makes {w}?", f"{a} + {r} = {w}.", f"{w} − {a} = {r}."], f"Writes {r + 1}: counts {a} too when counting on.", [f"Take {w} counters. Cover {a}.", "How many can you see?"], [f"Draw a bar for {w}. Mark a part for {a}.", "Find the other part."], svg=bm(w, [a, "?"], W=460, h=58), work=fr(f"{w} − {a} = " + "{B}"), keep=[OWN, E(f"{a} + [{r}] = {w}"), {"k": "eq", "rows": [f"{a} + {r} = {w}", f"{w} − {a} = [{r}]"]}], ask="What is the whole?")
    return [one(16, 9), one(14, 5)]


@lesson("Apply number bonds within 10", "2.NBT.B.5")
def _(s):
    def one(a, b, op):
        r = a + b if op == "+" else a - b; o = op.replace("-", "−")
        return Q(f"Fewer: do only the tens first. {a} tens {o} {b} tens.", s, f"Use {a} {o} {b} = {r} to help.", f"{r * 10}; {r * 100}", [PV(r * 10), COL(o, a * 100, b * 100), PW("?", [a * 10, b * 10], answer=r * 10) if op == "+" else PW(a * 10, [b * 10, "?"], answer=r * 10)], f"{a * 10} {o} {b * 10} and {a * 100} {o} {b * 100}",
                 [f"{a} tens {o} {b} tens = {r} tens. {a * 10} {o} {b * 10} = {r * 10}.", f"{a} hundreds {o} {b} hundreds = {r} hundreds. {a * 100} {o} {b * 100} = {r * 100}."], "Tens and hundreds work like ones.", [f"{a} tens {o} {b} tens: {r} tens.", f"{a * 10} {o} {b * 10} = {r * 10}.", f"{a * 100} {o} {b * 100} = {r * 100}."],
                 f"Writes {r} each time: forgets the tens and the hundreds.", [f"Use {a} rods" + (f" and {b} rods." if op == "+" else f". Take away {b} rods."), "Do it again with hundreds."], ["Draw lines for tens.", "Draw squares for hundreds."],
                 svg=svg.side_by_side(svg.base10(a, 0, s=9), svg.base10(b, 0, s=9), gap=50) if op == "+" else svg.base10(a, 0, s=9), work=frs(f"{a * 10} {o} {b * 10} = " + "{B}", f"{a * 100} {o} {b * 100} = " + "{B}"),
                 keep=[E(f"{a} tens {o} {b} tens = [{r}] tens", f"{a * 10} {o} {b * 10} = [{r * 10}]", h=190), {"k": "eq", "rows": [f"{a * 10} {o} {b * 10} = [{r * 10}]", f"{a * 100} {o} {b * 100} = [{r * 100}]"]}], ask="Are these ones, tens or hundreds?")
    return [one(4, 2, "+"), one(8, 6, "-")]


def pad(s, d=12):
    """room at the left and right, so that the box at the end of the line is not cut"""
    w, h = (float(re.search(k + r'="([\d.]+)"', s).group(1)) for k in ("width", "height"))
    return svg._svg(w + 2 * d, h, f'<g transform="translate({d},0)">' + re.sub(r"^<svg[^>]*>|</svg>$", "", s).replace(' data-cell="1"', '') + "</g>")


def jump10(src, a, b, op):
    """1s across a ten or 10s across a hundred, on a number line with 2 jumps"""
    u = 100 if b > 9 else 10; up = op == "+"; m = (a // u + 1) * u if up else a // u * u; x = abs(m - a); y = b - x; r = a + b if up else a - b; o = "+" if up else "−"; w = "hundred" if u == 100 else "ten"; st = u // 10; pts = sorted([a, m, r]); lo, hi = pts[0], pts[2]
    pic = enl(pts, jumps=[(a, m, f"{o}{x}"), (m, r, f"{o}{y}")], boxes=[r]) if u == 100 else pad(nlj(lo, hi, jumps=[(a, m, f"{o}{x}"), (m, r, f"{o}{y}")], show=[a, m, r], boxes=(r,)))
    return Q(f"Fewer: do only the first jump. {a} {o} {x} = {m}. Then do the second jump.", src, f"Find {a} {o} {b}. Use the jumps.", f"{r}", [NL(lo, hi, st, labels=pts, jumps=[[a, m, f"{o}{x}"], [m, r, f"{o}{y}"]]), COL(o, a, b), PV(a) if a > 99 else PV(a, cols=TO)], f"{a} {o} {b}",
             [f"Start at {a}. Jump {x} {'to' if up else 'back to'} the {'next ' if up else ''}{w}: {m}.", f"{b} is {x} and {y}. Jump {y} more: {m} {o} {y} = {r}.", f"So {a} {o} {b} = {r}."], f"Stop at the {w} first. Then do the rest.", [f"{a} {o} {x} = {m}.", f"{m} {o} {y} = {r}.", f"{a} {o} {b} = {r}."],
             f"Stops at {m}: forgets to jump {y} more.", [f"Build {a} with base 10 blocks.", f"{'Put in' if up else 'Take away'} {x} first. Then {'put in' if up else 'take away'} {y}."], ["Draw an empty number line.", f"Draw a jump of {x} and a jump of {y}."], svg=pic,
             keep=[LINE(lo, hi, st, [a, m], [[a, m, f"{o}{x}"]]), LINE(lo, hi, st, pts, [[a, m, f"{o}{x}"], [m, r, f"{o}{y}"]]), DONE], ask=f"How far is the {'next ' if up else ''}{w}?")


@lesson("Add 1s across a 10", "2.NBT.B.5")
def _(s): return [jump10(s, 28, 6, "+"), jump10(s, 346, 8, "+")]


@lesson("Subtract 1s across a 10", "2.NBT.B.5")
def _(s): return [jump10(s, 42, 6, "-"), jump10(s, 264, 8, "-")]


@lesson("Add 10s across a 100", "2.NBT.B.7")
def _(s): return [jump10(s, 280, 50, "+"), jump10(s, 460, 70, "+")]


@lesson("Subtract 10s across a 100", "2.NBT.B.7")
def _(s): return [jump10(s, 320, 50, "-"), jump10(s, 640, 80, "-")]


def col_steps(op, a, b):
    """the written step of each column, ones first"""
    A, B, out, c = [int(x) for x in str(a)[::-1]], [int(x) for x in str(b)[::-1]] + [0] * 9, [], 0
    for i, n in enumerate(["ones", "tens", "hundreds"][:len(A)]):
        x, y = A[i], B[i]; more = i < len(A) - 1; up = ["ten", "hundred", ""][i]
        if op == "+":
            t = x + y + c; ex = t > 9 and more
            out.append((f"{x} + {y} + 1 = {t} {n}." if c else f"{x} + {y} = {t} {n}." if y or i < len(str(b)) else f"{pl(x, n)} stay{'s' if x == 1 else ''}.") + (f" Write {t - 10}. Exchange 10 {n} for 1 {up}." if ex else "")); c = int(ex)
        else:
            x -= c; c = 0
            if x < y: out.append(f"{x} {n} is not enough to take {y}. Exchange: {x + 10} − {y} = {x + 10 - y}."); c = 1
            else: out.append(f"{x} − {y} = {pl(x - y, n)}." if i < len(str(b)) else f"{pl(x, n)} stay{'s' if x == 1 else ''}.")
    return out


def cols(src, a, b, op, story=None, what=None, unit=""):
    r = a + b if op == "+" else a - b; o = op.replace("-", "−"); u = f" {unit}" if unit else ""; st = col_steps(op, a, b); n = len(str(a)); st[-1] += f" The answer is {r}{u}."; ex = "Exchange" in " ".join(st); add = op == "+"
    return Q((f"Fewer: do only the ones first. Then stop and check." if not story else f"Give the first step: write {a} {o} {b} in the {'H, T, O' if n == 3 else 'T, O'} chart."), src, story or f"Work out {a} {o} {b}.", f"{r}{u}",
             [COL(o, a, b), BADD(a, b, o), PW("?", [a, b], answer=r) if add else PW(a, [b, "?"], answer=r)], what or f"{a} {o} {b}", ([f"{'Put the 2 groups together' if add else 'Some go away'}, so {'add' if add else 'subtract'}: {a} {o} {b}."] if story else []) + st,
             ("10 ones make 1 ten. 10 tens make 1 hundred." if add else "When there are not enough, exchange 1 from the next column.") if ex else "Ones go under ones. Tens go under tens.", ["Start with the ones.", ("10 in a column? Exchange." if add else "Not enough? Exchange.") if ex else "Then do the tens.", f"The answer is {r}{u}."],
             (f"Forgets the exchanged 1: {r - (10 if a % 10 + b % 10 > 9 else 100)}." if add else "Takes the small digit from the big digit.") if ex else ("Writes the digits in the wrong columns." if add else f"Adds: {a} + {b} = {a + b}."),
             [f"Build {a} with base 10 blocks." if not add else f"Build {a} and {b} with base 10 blocks.", ("Put them together. Exchange 10 for 1 when you can." if ex else "Put them together. Count.") if add else f"Take away {b}. Count what is left: {r}."], ["Write the digits in columns.", "Start with the ones."],
             svg=bm("?" if add else a, [a, b] if add else [b, "?"], W=460, h=58) if story else colm(str(a), str(b).ljust(1), o, n=n), work=fr("{B} " + unit) if story else "", keep=([bar_p([(a, a), (b, b)], "?") if add else bar_p([(b, b), (r, "?")], a)] if story else []) + col_pics(op, a, b), ask="Do we put together or take away?" if story else "Which column is first?")


@lesson("Add two numbers (no exchange)", "2.NBT.B.7")
def _(s): return [cols(s, 324, 253, "+"), cols(s, 240, 138, "+", "A shop has 240 red hats and 138 blue hats. How many hats are there?", "how many hats there are", "hats")]


@lesson("Subtract two numbers (no exchange)", "2.NBT.B.7")
def _(s): return [cols(s, 486, 253, "-"), cols(s, 768, 245, "-", "A school has 768 pencils. Students take 245. How many are left?", "how many pencils are left", "pencils")]


@lesson("Add two numbers (across a 10)", "2.NBT.B.7")
def _(s): return [cols(s, 348, 226, "+"), cols(s, 264, 118, "+", "There are 264 boys and 118 girls. How many children are there?", "how many children there are", "children")]


@lesson("Add two numbers (across a 100)", "2.NBT.B.7")
def _(s): return [cols(s, 274, 163, "+"), cols(s, 382, 245, "+", "Sara has 382 beads. Noor has 245 beads. How many beads do they have together?", "how many beads there are", "beads")]


@lesson("Subtract two 2-digit numbers (across a 10)", "2.NBT.B.5")
def _(s): return [cols(s, 64, 28, "-"), cols(s, 82, 47, "-", "A box has 82 dates. We eat 47 dates. How many dates are left?", "how many dates are left", "dates")]


@lesson("Subtract two numbers (across a 10)", "2.NBT.B.7")
def _(s): return [cols(s, 472, 238, "-"), cols(s, 860, 325, "-", "A shop has 860 eggs. It sells 325 eggs. How many eggs are left?", "how many eggs are left", "eggs")]


@lesson("Subtract two numbers (across a 100)", "2.NBT.B.7")
def _(s): return [cols(s, 638, 275, "-"), cols(s, 426, 181, "-", "A farm has 426 sheep. It sells 181 sheep. How many sheep are left?", "how many sheep are left", "sheep")]


@lesson("Add 2-digit and 3-digit numbers", "2.NBT.B.7")
def _(s): return [cols(s, 246, 38, "+"), cols(s, 362, 54, "+", "Ali has 362 stamps. He gets 54 more. How many stamps does he have now?", "how many stamps Ali has now", "stamps")]


@lesson("Subtract a 2-digit number from a 3-digit number", "2.NBT.B.7")
def _(s): return [cols(s, 284, 57, "-"), cols(s, 436, 72, "-", "A rope is 436 cm long. We cut off 72 cm. How long is it now?", "how long the rope is now", "cm")]


@lesson("Add up to four two-digit numbers", "2.NBT.B.6")
def _(s):
    def one(ns, pair):
        T, O = sum(n // 10 * 10 for n in ns), sum(n % 10 for n in ns); sm = " + ".join(map(str, ns)); od = " + ".join(str(n % 10) for n in ns)
        return Q(f"Fewer: add only {ns[0]} + {ns[1]} first. Then add the next number.", s, f"Find {sm}.", f"{T} + {O} = {T + O}", [COL("+", ns[0], ns[1]), PW("?", ns, answer=T + O), PWM("?", [T, O], T + O)], sm, [f"Add the tens: {' + '.join(str(n // 10 * 10) for n in ns)} = {T}.", f"Add the ones: {od} = {O}. {pair[0]} and {pair[1]} make 10.", f"{T} + {O} = {T + O}."],
                 "Look for ones that make 10. It is a fast way.", [f"The tens make {T}.", f"The ones make {O}.", f"{T} + {O} = {T + O}."], f"Adds only 2 numbers: {ns[0]} + {ns[1]} = {ns[0] + ns[1]}.", ["Build each number with base 10 blocks.", "Put all the tens together. Put all the ones together."], ["Write the numbers in a T, O chart.", "Ring 2 ones that make 10."],
                 svg=svg.side_by_side(*[svg.base10(n // 10, n % 10, s=11) for n in ns], gap=40), work=fr("{B} + {B} = {B}"), keep=[E(f"tens: [{T}]"), E(f"ones: [{O}]"), E(f"{T} + {O} = [{T + O}]")], ask="Which ones make 10?")
    return [one([24, 36, 15], (4, 6)), one([12, 28, 31, 14], (2, 8))]


# ------------------------------------------------------------------------------ length, money and time
@lesson("Measure in meters and centimeters", "2.MD.A.1")
def _(s): return [
    Q("Prerequisite first: point to 0 on the ruler. Then find the end of the brush.", s, "How long is the paintbrush?", "14 cm", [RUL(14, obj="stick"), NL(0, 15, 1, marks=[14]), CNT(14)], "the length of the brush", ["The brush starts at 0 on the ruler.", "The end of the brush is at 14.", "The brush is 14 cm long."], "Start at 0. Read the number at the end.", ["It starts at 0.", "It ends at 14.", "It is 14 cm long."],
      "Writes 15: reads the end of the ruler.", ["Put a real brush on a ruler. Start at 0.", "Read the number at the end."], ["Draw a line from each end to the ruler.", "Write the 2 numbers."], svg=on_ruler(14, kind="brush", n=15), work=fr("{B} cm"), keep=[OWN, {"k": "rule", "hi": 15, "unit": "cm", "obj": [0, 14, "?"]}, {"k": "rule", "hi": 15, "unit": "cm", "obj": [0, 14, "14 cm"]}], ask="Where does the brush start on the ruler?"),
    Q("Give the first step: the plant is taller than 1 m. How many cm more?", s, "How tall is the plant?", "1 m and 40 cm", [TBL(["Part of the plant", "Length"], [["to the 1 m mark", "1 m@1"], ["above the mark", "40 cm@2"]], [0, 1], ["The plant goes past the {1 m} mark. That is |1 m|.", "Count up in 10s: 10, 20, 30, |40|. The plant is [1 m and 40 cm] tall."], "1 m is 100 cm. Each mark is 10 cm more.", "It is 1 m and 40 cm."), dict({"k": "barchart", "cats": ["plant"], "vals": [140], "step": 20, "max": 200, "axis": "cm"}, work={"do": "bars", "bars": [["plant", [[100, "o", 1, "1 m"], [40, "y", 2, "40 cm"]]]], "max": 200, "step": 20, "say": ["Put the plant next to the scale. 1 m is {100 cm}.", "Go up to |1 m|. The plant is taller.", "Go up {40 cm} more. The plant is [1 m and 40 cm]. // 1 m is 100 cm, so count on from 100. // It is 1 m and 40 cm."], "eq": ["The plant is", "1 m and 40 cm"]}), PW("?", [100, 40], unit="cm", answer=140)], "the height of the plant", ["The top of the plant is past the 1 m mark.", "Count up in 10s from 1 m: 10, 20, 30, 40.", "The plant is 1 m and 40 cm tall."], "1 m is 100 cm. Each mark after 1 m is 10 cm more.",
      ["The plant is taller than 1 m.", "It is 40 cm more.", "It is 1 m and 40 cm."], "Writes 40 cm: forgets the 1 m.", ["Put a tape measure on the wall.", "Find 1 m. Then find 40 cm more."], ["Draw a line for the meter stick.", "Mark 1 m. Mark 40 cm more."], svg=tall(140, "plant"), work=fr("{B} m and {B} cm"), keep=[OWN, LINE(0, 200, 10, 50, [[100, 140, "+40 cm"]]), E("[1] m and [40] cm", h=300)], ask="Is the plant taller than 1 meter?")]


def two_rulers(k1, a, k2, b, n): return svg.stack(on_ruler(a, kind=k1, n=n), on_ruler(b, kind=k2, n=n), gap=12)


@lesson("Compare lengths", "2.MD.A.4")
def _(s):
    def one(k1, w1, a, k2, w2, b, n): return Q(f"Fewer: read only the {w1} first. Then read the {w2}.", s, f"How much longer is the {w1} than the {w2}?", f"{a - b} cm", [CMP(w1, a, w2, b, unit="cm", answer=a - b), NL(0, n, 1, jumps=[[b, a, f"+{a - b}"]]), TBL(["Object", "Length"], [[w1, f"{a} cm"], [w2, f"{b} cm"], ["longer by", f"{a - b} cm@2"]], [[0, 1], 2], [f"Read the 2 lengths: {{{a} cm}} and {{{b} cm}}.", f"Find the difference: {{{a}}} − {{{b}}} = {a - b}. The {w1} is [{a - b} cm] longer."], "How much longer is the difference.", f"It is {a - b} cm longer.", ask="Put the 2 lengths in a table.")], f"how much longer the {w1} is", [f"The {w1} is {a} cm. The {w2} is {b} cm.", f"Find the difference, so subtract: {a} − {b}.", f"{a} − {b} = {a - b}. The {w1} is {a - b} cm longer."],
        "How much longer is the difference between the 2 lengths.", ["Read the 2 lengths.", "Find the difference.", f"It is {a - b} cm longer."], f"Writes {a}: reads only the {w1}.", ["Make 2 cube towers. 1 cube is 1 cm.", "Count the extra cubes."], ["Draw 2 bars from the same start.", "Mark the extra part."], svg=two_rulers(k1, a, k2, b, n), work=fr("{B} cm longer"),
        keep=[OWN, {"k": "bar", "rows": [{"lab": w1, "parts": [[a, f"{a} cm", "b"]]}, {"lab": w2, "parts": [[b, f"{b} cm", "o"], [a - b, "?", "w", "d"]]}]}, {"k": "bar", "rows": [{"lab": w1, "parts": [[a, f"{a} cm", "b"]]}, {"lab": w2, "parts": [[b, f"{b} cm", "o"], [a - b, f"{a - b} cm", "w", "d"]]}]}], ask="Do we put together or compare?")
    return [one("pencil", "pencil", 12, "crayon", "crayon", 8, 14), one("straw", "straw", 14, "brush", "paintbrush", 11, 15)]


def two(src, a, b, op, prompt, unit, goal, tier, wrong, first=None, cc=None, u2=None, lab=None):
    """2-digit story with a part-whole bar"""
    r = a + b if op == "+" else a - b; o = op.replace("-", "−"); add = op == "+"; A, B = (f"{a}", f"{b}")
    return Q(tier, src, prompt, f"{r} {unit}", [PW("?", [a, b], unit=unit, answer=r) if add else PW(a, [b, "?"], unit=unit, answer=r), COL(o, a, b), BADD(a, b, o)], goal, [first or (f"Put the 2 parts together, so add: {a} + {b}." if add else f"Take away a part, so subtract: {a} − {b}."), " ".join(col_steps(op, a, b)), f"{a} {o} {b} = {r}. The answer is {r} {unit}."],
             "When we know the 2 parts, we add." if add else "When we know the whole and 1 part, we subtract.", ["Add the 2 parts." if add else "The whole take away a part.", "Start with the ones.", f"The answer is {r} {unit}."], wrong, [f"Build {a} with base 10 blocks." if not add else f"Build {a} and {b} with base 10 blocks.", "Put them together and count." if add else f"Take away {b}. Count what is left."], ["Draw a bar with 2 parts.", "Put a ? on the part we do not know." if not add else "Put a ? on the whole bar."],
             svg=bm("?", [a, b], W=460, h=58) if add else bm(a, [b, "?"], W=460, h=58), work=fr("{B} " + unit), keep=[OWN, col_pics(op, a, b)[-1], bar_p([(a, a), (b, b)], r) if add else bar_p([(b, b), (r, r)], a)], ask="Do we put together or take away?")


@lesson("Add lengths", "2.MD.B.5")
def _(s): return [two(s, 46, 28, "+", "A red ribbon is 46 cm. A blue ribbon is 28 cm. How long are they together?", "cm", "how long the 2 ribbons are together", "Fewer: add the tens first, 40 + 20 = 60. Then add the ones.", "Writes 64: forgets the exchanged 1."),
                  two(s, 54, 37, "+", "Ali walks 54 m. Then he walks 37 m more. How far does he walk?", "m", "how far Ali walks", "Give the first step: write 54 + 37 in columns.", "Subtracts: 54 − 37 = 17.")]


@lesson("Subtract lengths", "2.MD.B.5")
def _(s): return [two(s, 90, 34, "-", "A string is 90 cm. We cut off 34 cm. How long is it now?", "cm", "how long the string is now", "Give the first step: there are 0 ones. Exchange 1 ten for 10 ones.", "Writes 64: takes 0 from 4."),
                  two(s, 72, 26, "-", "A path is 72 m. Noor walks 26 m. How much is left?", "m", "how far Noor has left to walk", "Fewer: take away the tens first, 72 − 20 = 52. Then take away 6.", "Adds: 72 + 26 = 98.")]


@lesson("Measure and estimate in inches and feet", "2.MD.A.1")
def _(s):
    def one(a, b, n, kind, w):
        L = b - a
        return Q(f"Fewer: put a finger on {a}. Hop 1 inch at a time to {b}. Count the hops.", s, f"How long is the {w}?" if not a else f"The {w} does not start at 0. How long is it?", f"{L} inches", [RUL(b, a, unit="in", length=n, obj=kind if kind in ("pencil", "ribbon") else "stick"), NL(0, n, 1, jumps=[[a, b, f"{L} in"]]), CNT(L)], f"the length of the {w}", [f"The {w} starts at {a}. It ends at {b}.", f"Count the inches from {a} to {b}: {L}." if a else f"It starts at 0, so read the end: {b}.", f"The {w} is {L} inches long."],
                 "Count the spaces, not the marks.", [f"It starts at {a}.", f"It ends at {b}.", f"It is {L} inches long."], f"Writes {b}: reads only the end." if a else f"Writes {b + 1}: counts the marks, not the spaces.", [f"Put 1-inch tiles under the {w}.", "Count the tiles."], ["Mark the start and the end.", "Draw a hop for each inch."], svg=ruler(n, 60 if n < 8 else 52, L, kind, start=a), work=fr("{B} inches"),
                 keep=[OWN, {"k": "rule", "hi": n, "unit": "in", "obj": [a, b, "?"]}, {"k": "rule", "hi": n, "unit": "in", "obj": [a, b, f"{L} inches"]}], ask="Where does it start on the ruler?")
    return [one(0, 8, 9, "pencil", "pencil"), one(2, 7, 8, "ribbon", "ribbon")]


def parts_bar(n, each, lab): return bar([(each, lab)] * n, whole="?", w=430, h=62)


@lesson("Compare units: inches, feet, yards and centimeters", "2.MD.A.3")
def _(s):
    def one(n, big, bigs, k, small, tool):
        t = n * k; seq = " + ".join([str(k)] * n)
        return Q(f"Fewer: do 1 {big} first. 1 {big} is {k} {small}.", s, f"1 {big} is {k} {small}. How many {small} are in {n} {bigs}?", f"{t} {small}", [tool, PW("?", [k] * n, unit=small, answer=t), NL(0, t, k if k < 5 else 6, jumps=[[i * k, i * k + k, f"+{k}"] for i in range(n)])], f"how many {small} are in {n} {bigs}", [f"1 {big} is {k} {small}.", f"{n} {bigs} is {seq}.", f"{seq} = {t}. There are {t} {small}."],
                 f"A {big} is longer than {'an inch' if small == 'inches' else 'a foot'}, so there are more {small}.", [f"1 {big} is {k} {small}.", f"Add {k}, {n} times.", f"{n} {bigs} is {t} {small}."], f"Writes {n + k}: adds {n} + {k}.", [f"Lay out {n} real {big} strips.", f"Put {k} {small} on each one. Count."], [f"Draw {n} equal bars.", f"Write {k} in each bar. Add."], svg=parts_bar(n, k, f"{k} {small}"), work=fr("{B} " + small),
                 keep=[OWN, {"k": "bar", "rows": [{"n": [n, k, str(k)], "top": "?"}]}, {"k": "bar", "rows": [{"n": [n, k, str(k)], "top": f"{t} {small}"}]}], ask="Which unit is longer?")
    return [one(2, "foot", "feet", 12, "inches", CV("ft-in", [1, 2])), one(4, "yard", "yards", 3, "feet", CV("yd-ft", [1, 2, 3, 4]))]


def longer(src, n1, a, n2, b, prompt, goal, end, word):
    """compare 2 lengths: a is the longer one; find the difference"""
    d = a - b
    return Q(f"Smaller: compare {a // 10} cubes and {b // 10} cubes first. Which row is longer?", src, prompt, f"{d} cm", [CMP(n1, a, n2, b, unit="cm", answer=d), COL("−", a, b), NL(b // 10 * 10, (a + 9) // 10 * 10, 1, labels="ends", jumps=[[b, a, f"+{d}"]])], goal, [f"Look at the 2 bars: {a} and {b}. The ? is the difference.", f"Find the difference, so subtract: {a} − {b}.", f"{a} − {b} = {d}. {end}"],
             f"How much {word} is the difference between the 2 bars.", ["Compare the 2 bars.", "Find the difference, so subtract.", f"The difference is {d} cm."], f"Adds: {a} + {b} = {a + b}.", ["Cut 2 paper strips, a long one and a short one.", "Put them side by side. Point to the extra part."], ["Draw 2 bars from the same start.", "Put a ? on the extra part."], svg=cmpbars(a, b, str(a), str(b), n1, n2, diff="?", w=360, h=54, nw=100), work=fr("{B} cm"),
             keep=[OWN, col_pics("-", a, b)[-1], {"k": "bar", "rows": [{"lab": n1, "parts": [[a, str(a), "b"]]}, {"lab": n2, "parts": [[b, str(b), "o"], [d, str(d), "w", "d"]]}]}], ask="Which one is longer?")


def by_more(src, n1, a, n2, d, up, prompt, goal):
    r = a + d if up else a - d; o = "+" if up else "−"; hi, lo = max(a, r), min(a, r); nh, nl_ = (n2, n1) if up else (n1, n2)
    rows = lambda x: [{"lab": nh, "parts": [[hi, x if up else str(a), "b"]]}, {"lab": nl_, "parts": [[lo, str(a) if up else x, "o"], [d, str(d), "w", "d"]]}]
    return Q(f"Choice of 2: is the {n2} ribbon longer or shorter? Then add or subtract.", src, prompt, f"{r} cm", [CMP(nh, "?" if up else a, nl_, a if up else "?", unit="cm", answer=r, diff=d), COL(o, a, d), BADD(a, d, o)], goal, [f"The {n2} ribbon is {'longer' if up else 'shorter'}, so {'add' if up else 'subtract'}: {a} {o} {d}.", " ".join(col_steps("+" if up else "-", a, d)), f"{a} {o} {d} = {r}. The {n2} ribbon is {r} cm."],
             f"{'Longer means more, so we add.' if up else 'Shorter means less, so we subtract.'}", [f"It is {'longer' if up else 'shorter'}, so {'add' if up else 'subtract'}.", "Start with the ones.", f"The {n2} ribbon is {r} cm."], f"{'Subtracts' if up else 'Adds'}: {a} {'−' if up else '+'} {d} = {a - d if up else a + d}.", [f"Cut a strip for the {n1} ribbon.", f"{'Add' if up else 'Fold back'} {d} cm for the {n2} one."], ["Draw 2 bars from the same start.", f"Make the {n2} bar {'longer' if up else 'shorter'}."],
             svg=cmpbars(hi, lo, "?" if up else str(a), str(a) if up else "?", nh, nl_, diff=str(d), w=360, h=54, nw=100), work=fr("{B} cm"), keep=[OWN, col_pics("+" if up else "-", a, d)[-1], {"k": "bar", "rows": rows(str(r))}], ask=f"Is the {n2} ribbon longer or shorter?")


@lesson("Solve 'longer by' problems using bar models", "2.MD.B.5")
def _(s): return [longer(s, "Omar", 64, "Sara", 38, "Omar's rope is 64 cm. Sara's rope is 38 cm. How much longer is Omar's rope?", "how much longer Omar's rope is", "Omar's rope is 26 cm longer.", "longer"),
                  by_more(s, "green", 42, "white", 19, True, "The green ribbon is 42 cm. The white ribbon is 19 cm longer. How long is the white ribbon?", "how long the white ribbon is")]


@lesson("Solve 'shorter by' problems using bar models", "2.MD.B.5")
def _(s): return [longer(s, "Desk", 92, "Shelf", 55, "A desk is 92 cm. A shelf is 55 cm. How much shorter is the shelf?", "how much shorter the shelf is", "The shelf is 37 cm shorter.", "shorter"),
                  by_more(s, "pink", 86, "black", 24, False, "The pink ribbon is 86 cm. The black ribbon is 24 cm shorter. How long is the black ribbon?", "how long the black ribbon is")]


def runs(vals):
    out, t = [], 0
    for v in vals: t += v; out.append(t)
    return out


@lesson("Count money - dirhams", "2.MD.C.8")
def _(s):
    def one(c):
        t = sum(c); r = runs(c); nm = " dh, ".join(map(str, c)) + " dh"
        return Q(f"Fewer: count only the first 2 coins, {c[0]} + {c[1]} = {r[1]}. Then count on.", s, "How much money is there?", f"{t} dh", [MONEY(c), NL(0, (t + 9) // 10 * 10, 5 if t % 5 == 0 else 1, labels=[0, *r], jumps=[[a, b, f"+{b - a}"] for a, b in zip([0] + r, r)]), PW("?", c, answer=t)], "how much money there is", [f"Start with the greatest coin: {c[0]} dh.", f"Count on: {', '.join(map(str, r))}.", f"There are {t} dh."],
                 "Count the greatest coins first. Then count on.", ["Start with the greatest coin.", "Count on, coin by coin.", f"There are {t} dh."], f"Writes {len(c)}: counts the coins, not their value.", ["Put out play coins.", "Touch each coin. Say the total so far."], ["Write the total so far under each coin.", "The last number is the answer."], svg=coins_svg(c, grade="Grade 2"), work=fr("{B} dh"),
                 keep=[{"k": "money", "items": [f"{x} dh" for x in c]}, E(" → ".join(map(str, r))), E(f"[{t}] dh")], ask="Which coin do we count first?")
    return [one([50, 10, 10, 5, 1]), one([25, 25, 25, 10, 5])]


@lesson("Riyals and dirhams", "2.MD.C.8")
def _(s):
    def one(q, c):
        t, d = sum(q), sum(c)
        return Q("Fewer: count only the notes first. Then count the coins.", s, "How much money is there?", f"{t} riyals and {d} dirhams", [MONEY(c, q), TBL(["Money", "Add", "Total"], [["notes", " + ".join(map(str, q)), f"{t} riyals@1"], ["coins", " + ".join(map(str, c)), f"{d} dirhams@2"]], [0, 1], [f"Count the notes: {{{' + '.join(map(str, q))}}} = |{t}| riyals.", f"Count the coins: {{{' + '.join(map(str, c))}}} = |{d}|. There are [{t} riyals and {d} dirhams]."], "Notes are riyals. Coins are dirhams.", f"{t} riyals and {d} dirhams."), {"k": "sorter", "items": [pl(x, "riyals") for x in q] + [f"{x} dh" for x in c], "groups": ["riyals", "dirhams"], "answers": [0] * len(q) + [1] * len(c),
                 "work": {"do": "boxes", "items": [[pl(x, "riyals"), 0, "It is a note"] for x in q] + [[f"{x} dh", 1, "It is a coin"] for x in c], "boxes": ["riyals", "dirhams"], "ask": "Is it a note or a coin?", "fin": f"There are [{t} riyals and {d} dirhams].", "why": "Count each box by itself.", "echo": f"{t} riyals and {d} dirhams.", "eq": ["In all:", f"{t} riyals and {d} dirhams"]}}], "how much money there is",
                 [f"Count the notes: {' + '.join(map(str, q))} = {t} riyals.", f"Count the coins: {' + '.join(map(str, c))} = {d} dirhams.", f"There are {t} riyals and {d} dirhams."], "Notes are riyals. Coins are dirhams.", [f"The notes make {t} riyals.", f"The coins make {d} dirhams.", f"{t} riyals and {d} dirhams."], f"Writes {t + d}: adds riyals and dirhams together.", ["Use play money. Put notes and coins in 2 groups.", "Count each group."],
                 ["Draw a box for riyals and a box for dirhams.", "Write the total in each box."], svg=money_svg(q, c, grade="Grade 2"), work=fr("{B} riyals and {B} dirhams"), keep=[{"k": "money", "items": [f"QR {x}" for x in q]}, {"k": "money", "items": [f"{x} dh" for x in c]}, E(f"[{t}] riyals and [{d}] dirhams")], ask="Which ones are riyals?")
    return [one([5, 1, 1, 1], [25, 10, 5]), one([10, 1, 1], [50, 25, 5])]


@lesson("Convert riyals and dirhams", "2.MD.C.8")
def _(s): return [
    Q("Fewer: change 1 riyal first: 100 dh. Then count in 100s for 4 riyals.", s, "QR 4 and 26 dh. How many dirhams is that?", "426 dh", [PV(426), MONEY([25, 1], [1, 1, 1, 1]), PWM("?", [400, 26], 426)], "how many dirhams QR 4 and 26 dh is", ["1 riyal is 100 dirhams.", "4 riyals is 400 dirhams.", "400 + 26 = 426. That is 426 dh."], "Each riyal is 1 hundred dirhams.", ["1 riyal is 100 dirhams.", "4 riyals is 400 dirhams.", "It is 426 dh."], "Writes 30: adds 4 + 26.",
      ["Put out 4 play riyals.", "Exchange each riyal for 100 dirhams."], ["Draw 4 notes. Write 100 dh in each.", "Add 26 dh."], svg=money_svg([1, 1, 1, 1], [25, 1], grade="Grade 2"), work=fr("{B} dh"), keep=[E("QR 1 = 100 dh"), E("QR 4 = [400] dh"), E("400 + 26 = [426] dh")], ask="How many dirhams are in 1 riyal?"),
    Q("Prerequisite first: 100 dh is 1 riyal. How many hundreds are in 638?", s, "638 dh. How many riyals and dirhams is that?", "6 riyals and 38 dirhams", [TBL(["Dirhams", "Is the same as"], [["600 dh", "6 riyals@1"], ["38 dh", "38 dirhams@2"]], [0, 1], ["Each {100 dh} is 1 riyal, so {600 dh} is |6| riyals.", "{38 dh} are left. It is [6 riyals and 38 dirhams]."], "Every 1 hundred dirhams makes 1 riyal.", "6 riyals and 38 dirhams."), MONEY([25, 10, 1, 1, 1], [5, 1]), PW(638, [600, "?"], answer=38)], "how many riyals and dirhams 638 dh is", ["100 dirhams is 1 riyal.", "638 has 6 hundreds. That is 6 riyals.", "38 dirhams are left. It is 6 riyals and 38 dirhams."], "Every 1 hundred dirhams makes 1 riyal.", ["100 dirhams is 1 riyal.", "6 hundreds is 6 riyals.", "6 riyals and 38 dirhams."],
      "Writes 63 riyals and 8 dirhams: does not look at the hundreds.", ["Put out 638 with place value counters.", "Exchange each 100 for 1 riyal."], ["Write 638 in an H, T, O chart.", "Ring the hundreds. They are riyals."], svg=hto_chart(6, 3, 8), work=fr("{B} riyals and {B} dirhams"), keep=[E("100 dh = QR 1"), E("600 dh = [6] riyals"), E("[6] riyals and [38] dirhams")], ask="How many hundreds do you see?")]


def money2(src, a, b, op, story):
    (q, d), (k, e) = a, b; add = op == "+"; Q_, D = (q + k, d + e) if add else (q - k, d - e); o = "+" if add else "−"; f = lambda x, y: f"QR {x} and {y} dh"; pic = bm("?", [f(q, d), f(k, e)], widths=[1, 1], W=520, h=58) if add else bm(f(q, d), [f(k, e), "?"], widths=[1, 1], W=520, h=58)
    cs = lambda v: [x for x in (50, 25, 10, 5, 1) for _ in range(0)] or _coins(v)
    return Q(f"Fewer: do only the riyals first, {q} {o} {k}. Then do the dirhams.", src, story, f(Q_, D), [{"k": "barmodel", "mode": "partwhole", "whole": "?" if add else f(q, d), "parts": [f(q, d), f(k, e)] if add else [f(k, e), "?"], "unit": "QR"}, MONEY((_coins(d) + _coins(e)) if add else _coins(d), (_notes(q) + _notes(k)) if add else _notes(q)), TBL(["", "Riyals", "Dirhams"], [["has" if not add else "first", str(q), str(d)], ["spends" if not add else "second", str(k), str(e)], ["left" if not add else "in all", f"{Q_}@1", f"{D}@2"]], [2, 2], [f"Riyals: {{{q}}} {o} {{{k}}} = |{Q_}|.", f"Dirhams: {{{d}}} {o} {{{e}}} = |{D}|. The answer is [{f(Q_, D)}]."], f"Riyals go with riyals. Dirhams go with dirhams.", f"The answer is {f(Q_, D)}.", ask="Put riyals under riyals and dirhams under dirhams.")], "how much money there is" if add else "how much money is left",
             [f"{'Put the money together, so add.' if add else 'Some money goes away, so subtract.'}", f"Riyals: {q} {o} {k} = {Q_}. Dirhams: {d} {o} {e} = {D}.", f"The answer is {f(Q_, D)}."], f"{'Add' if add else 'Subtract'} riyals and riyals. {'Add' if add else 'Subtract'} dirhams and dirhams.", [f"Riyals: {q} {o} {k} = {Q_}.", f"Dirhams: {d} {o} {e} = {D}.", f"QR {Q_} and {D} dh."],
             f"{'Adds' if add else 'Subtracts'} only the riyals: QR {Q_}.", ["Use play money. Put notes and coins in 2 groups.", "Put the groups together." if add else "Take away the money she spends."], ["Write 2 columns: riyals and dirhams.", "Work out 1 column at a time."], svg=pic, work=fr("QR {B} and {B} dh"), keep=[OWN, {"k": "tab", "head": ["riyals", "dirhams"], "rows": [[str(q), str(d)], [f"{o} {k}", f"{o} {e}"], [str(Q_), str(D)]], "hr": [2]}, E(f"QR [{Q_}] and [{D}] dh")], ask="Do we put together or take away?")


def _pay(v, kinds):
    out = []
    for c in kinds:
        while v >= c: out.append(c); v -= c
    return out
_coins = lambda v: _pay(v, (50, 25, 10, 5, 1))
_notes = lambda v: _pay(v, (10, 5, 1))


@lesson("Add money (riyals and dirhams)", "2.MD.C.8")
def _(s): return [money2(s, (4, 30), (2, 45), "+", "Sara has QR 4 and 30 dh. She gets QR 2 and 45 dh. How much does she have now?"), money2(s, (8, 25), (6, 50), "+", "A ball is QR 8 and 25 dh. A bat is QR 6 and 50 dh. How much are they together?")]


@lesson("Subtract money (riyals and dirhams)", "2.MD.C.8")
def _(s): return [money2(s, (8, 60), (3, 25), "-", "Huda has QR 8 and 60 dh. She spends QR 3 and 25 dh. How much is left?"), money2(s, (6, 75), (4, 50), "-", "Mona has QR 6 and 75 dh. She spends QR 4 and 50 dh. How much is left?")]


@lesson("Find change (riyals and dirhams)", "2.MD.C.8")
def _(s):
    def one(cost, pay, prompt, unit, coins):
        r = pay - cost; t = (cost + 9) // 10 * 10
        return Q(f"Fewer: count up to the next ten first. {cost} and {t - cost} more is {t}.", s, prompt, f"{r} {unit}", [NL(cost // 10 * 10, pay, 1 if pay < 60 else 2, labels=[cost, t, pay], jumps=[[cost, t, f"+{t - cost}"], [t, pay, f"+{pay - t}"]]), COL("−", pay, cost), PW(pay, [cost, "?"], answer=r)], "how much change you get", [f"You pay {pay}. The cost is {cost}. Change is the money you get back.", f"Count up: {cost} + {t - cost} = {t}. {t} + {pay - t} = {pay}.", f"{t - cost} + {pay - t} = {r}. The change is {r} {unit}."],
                 "Count up from the cost to the money you pay.", ["Start at the cost.", "Count up to what you pay.", f"The change is {r} {unit}."], f"Adds: {pay} + {cost} = {pay + cost}.", ["Play shop with play money.", "Count up from the cost. Give the change."], [f"Draw a number line from {cost} to {pay}.", "Draw 2 jumps. Add the jumps."], svg=bm(pay, [cost, "?"], W=460, h=58), work=fr("{B} " + unit), keep=[OWN, LINE(cost // 10 * 10, pay, 1 if pay < 60 else 2, [cost, t, pay], [[cost, t, f"+{t - cost}"], [t, pay, f"+{pay - t}"]]), bar_p([(cost, cost), (r, r)], pay)], ask="How much do you pay?")
    return [one(36, 50, "A game costs 36 riyals. You pay 50 riyals. How much change do you get?", "riyals", 0), one(64, 100, "A pen costs 64 dh. You pay 100 dh. How much change do you get?", "dh", 0)]


@lesson("Tell the time to 5 minutes", "2.MD.C.7")
def _(s):
    def one(h, m):
        past = m <= 30; k = m if past else 60 - m; H = h if past else h % 12 + 1; w = "past" if past else "to"
        return Q("Fewer: read only the long hand. Count in 5s from 12.", s, "What time is it?", f"{k} minutes {w} {H}", [CLK(f"{h}:{m:02d}", hands=True), TBL(["Hand", "What it shows"], [["long hand", f"{k} minutes {w}@1"], ["short hand", (f"just past {H}" if past else f"nearly {H}") + "@2"]], [0, 1], [f"The long hand is on {{{m // 5}}}. Count in 5s: |{k}| minutes {w}.", f"The short hand is {'just past' if past else 'nearly at'} {{{H}}}. It is [{k} minutes {w} {H}]."], "On the right side we say past. On the left side we say to.", f"{k} minutes {w} {H}."), {"k": "countingstick", "step": 5, "from": 0}], "the time on the clock", [f"The long hand is on {m // 5}. It is on the {'right' if past else 'left'} side, so we say “{w}”.", f"Count in 5s {'from 12 to the long hand' if past else 'from the long hand up to 12'}: {k}.", f"The short hand is {'just past' if past else 'nearly at'} {H}. It is {k} minutes {w} {H}."],
                 "On the right side we say past. On the left side we say to.", ["Long hand: count in 5s.", "Short hand: the hour.", f"{k} minutes {w} {H}."], f"Writes {m // 5} minutes: reads the big number, not the minutes." if past else f"Writes {k} minutes to {h}: uses the hour before.", [f"Set a clock to {h} o'clock.", f"Move the long hand to {m // 5}. Count in 5s."], ["Draw a clock.", "Write 5, 10, 15 ... outside the numbers."], svg=clk(h, m, r=115), work=fr("{B} minutes " + w + " {B}"),
                 keep=[OWN, CLOCK(h, m, f"{k} minutes", [0, m] if past else [m, 60]), CLOCK(h, m, f"{k} minutes {w} {H}", [0, m] if past else [m, 60])], ask="Is the long hand on the past side or the to side?")
    return [one(4, 10), one(6, 40)]


@lesson("Read time on a digital clock", "2.MD.C.7")
def _(s):
    def one(h, m): return Q("Fewer: write only the hour first. Then count in 5s for the minutes.", s, "Write the time as on a digital clock.", f"{h}:{m:02d}", [CLK(f"{h}:{m:02d}", digital=True, hands=True), TBL(["Hand", "It is on", "It tells"], [["short hand", f"past {h}", f"{h}@1"], ["long hand", f"{m // 5}", f"{m} minutes@2"]], [0, 1], [f"The short hand is past {{{h}}}. The hour is |{h}|.", f"The long hand is on {{{m // 5}}}. Count in 5s: |{m}|. The time is [{h}:{m:02d}]."], "The hour comes first. Then come the minutes.", f"The time is {h}:{m:02d}."), {"k": "countingstick", "step": 5, "from": 0}], "the time in numbers", [f"The short hand is past {h}. The hour is {h}.", f"The long hand is on {m // 5}. Count in 5s: {m} minutes.", f"The hour comes first. The time is {h}:{m:02d}."],
        "A digital clock shows the hour first, then the minutes.", [f"The hour is {h}.", f"The minutes are {m}.", f"The time is {h}:{m:02d}."], f"Writes {h}:{m // 5:02d}: reads the big number, not the minutes.", ["Set a clock with hands to this time.", "Say the hour. Count the minutes in 5s."], ["Draw a digital clock with 2 boxes.", "Write the hour, then the minutes."], svg=clk(h, m, r=115), work=fr("{B} : {B}"), keep=[CLOCK(h, m, f"hour: {h}"), CLOCK(h, m, f"minutes: {m}", [0, m]), CLOCK(h, m, f"{h}:{m:02d}")], ask="Which hand shows the hour?")
    return [one(2, 35), one(10, 25)]


@lesson("Years, months and days", "2.MD.C.7")
def _(s): return [
    Q("Fewer: count 1 week first: 7 days. Then count on 7 more.", s, "How many days are in 2 weeks?", "14 days", [EQB(2, 7), PW("?", [7, 7], unit="days", answer=14), NL(0, 14, 1, jumps=[[0, 7, "+7"], [7, 14, "+7"]])], "how many days are in 2 weeks", ["1 week is 7 days.", "2 weeks is 7 + 7.", "7 + 7 = 14. There are 14 days."], "Every week has 7 days.", ["1 week is 7 days.", "2 weeks is 7 + 7.", "There are 14 days."], "Writes 9: adds 2 + 7.", ["Look at a real calendar.", "Count the days in 2 rows."], ["Draw 2 rows of 7 boxes.", "Count the boxes."],
      svg=bar([(7, "1 week")] * 2, whole="? days", w=430, h=62), work=fr("{B} days"), keep=[E("1 week = 7 days"), E("7 + 7 = ?") if False else {"k": "bar", "rows": [{"n": [2, 7, "7"], "top": "?"}]}, E("2 weeks = [14] days")], ask="How many days are in 1 week?"),
    Q("Give the first step: 1 year is 12 months. Write 12 in the first part.", s, "A baby is 1 year and 4 months old. How many months is that?", "16 months", [PW("?", [12, 4], unit="months", answer=16), NL(0, 16, 1, jumps=[[0, 12, "+12"], [12, 16, "+4"]]), PWM("?", [12, 4], 16)], "how many months old the baby is", ["1 year is 12 months.", "Put the 4 months with it: 12 + 4.", "12 + 4 = 16. The baby is 16 months old."], "Every year has 12 months.", ["1 year is 12 months.", "4 more months: 12 + 4.", "It is 16 months."],
      "Writes 5: adds 1 + 4.", ["Put out 12 cubes for the year.", "Put in 4 more. Count."], ["Draw a bar with 2 parts: 1 year and 4 months.", "Write 12 in the first part."], svg=bar([(12, "1 year"), (4, "4 months")], whole="? months", w=660, h=66), work=fr("{B} months"), keep=[OWN, bar_p([(12, 12), (4, 4)], "?"), bar_p([(12, 12), (4, 4)], 16)], ask="How many months are in 1 year?")]


def mix_time(src, n, big, bigs, k, small, e, prompt, tier, wrong):
    t = n * k + e; seq = " + ".join([str(k)] * n + [str(e)]); nb = f"{n} {bigs if n > 1 else big}"
    return Q(tier, src, prompt, f"{t} {small}", [PW("?", [k] * n + [e], unit=small, answer=t), TBL(["Time", small[0].upper() + small[1:]], [[nb, f"{n * k}@1"], [f"{e} {small}", f"{e}@2"], ["in all", f"{t}@2"]], [0, 2], [f"1 {big} is {{{k}}} {small}, so {nb} is |{n * k}| {small}.", f"Add the {e} {small}: {{{n * k}}} + {{{e}}} = [{t} {small}]."], f"Change to {small} first. Then add.", f"There are {t} {small}."), PWM("?", [k * n, e], t)], f"how many {small} there are", [f"1 {big} is {k} {small}." + (f" {nb} is {' + '.join([str(k)] * n)} = {n * k}." if n > 1 else ""), f"Add the {e} {small}: {n * k} + {e}.", f"{n * k} + {e} = {t}. There are {t} {small}."], f"Change the {bigs} to {small} first. Then add.", [f"{nb} is {n * k} {small}.", f"Add {e} more.", f"There are {t} {small}."], wrong,
             [f"Write {k} on {'a card' if n == 1 else f'{n} cards'}, 1 for each {big}.", f"Put in a card for {e}. Add the cards."], [f"Draw a bar. Make {'1 part' if n == 1 else f'{n} parts'} of {k}.", f"Add a part for {e}."], svg=bar([(k, f"1 {big}")] * n + [(max(e, k * .3), f"{e} {small[:3]}." if False else f"{e} {small if small != 'seconds' else 'sec'}")], whole=f"? {small}", w=760 if small == "hours" and n > 1 else 660, h=66), work=fr("{B} " + small),
             keep=[OWN, bar_p([(k, k)] * n + [(max(e, k * .2), e)], "?"), bar_p([(k, k)] * n + [(max(e, k * .2), e)], t)], ask=f"How many {small} are in 1 {big}?")


@lesson("Days and hours", "2.MD.C.7")
def _(s): return [mix_time(s, 2, "day", "days", 24, "hours", 10, "A trip takes 2 days and 10 hours. How many hours is that?", "Fewer: do 1 day first, 24 hours. Then add 24 more. Then add 10.", "Writes 12: adds 2 + 10."),
                  mix_time(s, 1, "day", "days", 24, "hours", 8, "A ship sails for 1 day and 8 hours. How many hours is that?", "Give the first step: 1 day is 24 hours. Write 24 + 8.", "Writes 9: adds 1 + 8.")]


@lesson("Minutes and seconds", "2.MD.C.7")
def _(s): return [mix_time(s, 2, "minute", "minutes", 60, "seconds", 20, "A song is 2 minutes and 20 seconds. How many seconds is that?", "Fewer: do 1 minute first, 60 seconds. Then add 60 more. Then add 20.", "Writes 22: adds 2 + 20."),
                  mix_time(s, 1, "minute", "minutes", 60, "seconds", 36, "Omar runs for 1 minute and 36 seconds. How many seconds is that?", "Give the first step: 1 minute is 60 seconds. Write 60 + 36.", "Writes 37: adds 1 + 36.")]


# ------------------------------------------------------------------------------ groups, stories, graphs and shapes
def groups(src, g, e, prompt, unit, pic, item=None, write=None):
    t = g * e; seq = " + ".join([str(e)] * g)
    return Q(f"Fewer: count only the first 2 groups, {e} + {e} = {2 * e}. Then go on.", src, prompt, f"{g} groups of {e} = {t}" if not write else f"{seq} = {t}", [EQ(g, e, t), EQB(g, e), ARR(g, e)], f"how many {unit} there are", [f"There are {g} equal groups of {e}.", f"Add the groups: {seq}.", f"{seq} = {t}. There are {t} {unit}."], "Every group has the same number, so we add the same number again.", [f"{g} groups of {e}.", f"Count in {e}s.", f"There are {t} {unit}."], f"Writes {g + e}: adds {g} + {e}.",
             [f"Put out {g} plates. Put {e} counters on each one.", "Count all the counters."], [f"Draw {g} circles. Draw {e} dots in each one.", f"Count in {e}s."], svg=pic, work=fr("{B} groups of {B} = {B}") if not write else fr(f"{seq} = " + "{B}"), keep=[OWN, E(seq), E(f"{seq} = [{t}]")], ask="Are the groups equal?")


@lesson("Multiplication - equal groups", "2.OA.C.4")
def _(s): return [groups(s, 4, 4, "Each bag has the same number of apples. How many apples are there?", "apples", bags([4] * 4, r=11)), groups(s, 2, 5, "Each plate has the same number of dates. How many dates are there?", "dates", plates([5] * 2, r=15, colors=["#8a5a2b"]))]


@lesson("Add equal groups", "2.OA.C.4")
def _(s): return [groups(s, 4, 3, "There are 4 boxes. Each box has 3 toy cars. How many toy cars are there?", "toy cars", plates([3] * 4, r=13, shape="box"), write=1), groups(s, 6, 2, "There are 6 nests. Each nest has 2 eggs. How many eggs are there?", "eggs", plates([2] * 6, r=13, colors=["#c98b4a"]), write=1)]


@lesson("Make equal groups", "2.OA.C.4")
def _(s):
    def one(t, g, prompt, unit, each, svg_):
        q = t // g
        return Q(f"Fewer: put 1 in each group first. Then go around again.", s, prompt, f"{q} {unit}", [SHARE(t, g, "?"), EQ(g, q, t), CNT(t, rows=g)], f"how many {unit} are {each}", [f"There are {t} {unit}. Make {g} equal groups.", f"Put 1 in each group. Go around until all {t} are gone.", f"There are {q} {unit} {each}."], "Equal groups have the same number.", [f"Make {g} equal groups.", "Put 1 in each group each time.", f"There are {q} {unit} {each}."], f"Subtracts: {t} − {g} = {t - g}.",
                 [f"Take {t} counters and {g} plates.", "Share them 1 by 1."], [f"Draw {g} circles.", f"Draw 1 dot in each circle, to {t}."], svg=svg_, work=fr("{B} " + f"{unit} {each}"), keep=[OWN, {"k": "grp", "n": g, "each": 1}, {"k": "grp", "n": g, "each": q}], ask="How many groups do we make?")
    return [one(20, 5, "Put 20 stars in 5 equal groups. How many are in each group?", "stars", "in each group", arr(2, 10, r=15, gap=38, color="#f2b705")), one(16, 2, "Put 16 counters in 2 equal groups. How many are in each group?", "counters", "in each group", arr(2, 8, r=15, gap=38, color="#2f86d6"))]


@lesson("Make arrays", "2.OA.C.4")
def _(s):
    def one(r, c):
        seq = " + ".join([str(c)] * r)
        return Q(f"Fewer: count only the top row first: {c}. Then count on, row by row.", s, "How many counters are in the array?", f"{r} rows of {c} = {r * c}", [ARR(r, c), EQB(r, c), NL(0, r * c, 1, labels=[i * c for i in range(r + 1)], jumps=[[i * c, i * c + c, f"+{c}"] for i in range(r)])], "how many counters there are", [f"There are {r} rows. Each row has {c}.", f"Add the rows: {seq}.", f"{seq} = {r * c}. There are {r * c} counters."], "Every row in an array has the same number.", [f"{r} rows of {c}.", f"Count in {c}s.", f"There are {r * c} counters."], f"Writes {r + c}: adds the rows and the columns.",
                 [f"Put {c} counters in a row. Make {r} rows.", "Count row by row."], ["Draw a ring around each row.", "Write the total so far next to each row."], svg=arr(r, c, r=18, gap=48, color="#e04a3a"), work=fr("{B} rows of {B} = {B}"), keep=[{"k": "arr", "r": r, "c": c, "hr": list(range(r))}, E(seq), E(f"{seq} = [{r * c}]")], ask="How many are in each row?")
    return [one(4, 5), one(2, 3)]


@lesson("Partition a rectangle into rows and columns of squares", "2.G.A.2")
def _(s):
    def one(r, c):
        seq = " + ".join([str(c)] * r)
        return Q(f"Fewer: count the squares in the top row first: {c}. Then count on.", s, "Count the rows. Count the squares in 1 row. Count all the squares.", f"{r} rows; {c} in each row; {r * c} squares", [GRID(c, r), ARR(r, c), EQB(r, c)], "how many squares there are", [f"There are {r} rows.", f"Each row has {c} squares: {seq}.", f"{seq} = {r * c}. There are {r * c} squares."], "All the squares are the same size. Each row has the same number.", [f"{r} rows of {c}.", f"Count in {c}s.", f"There are {r * c} squares."], f"Writes {r + c}: adds {r} + {c}.",
                 [f"Make {r} rows of {c} square tiles.", "Count the tiles."], ["Put a dot in each square as you count.", "Write the total next to each row."], svg=area(r, c, s=46), work=fr("{B} rows, {B} in each row, {B} squares"), keep=[{"k": "arr", "r": r, "c": c, "as": "sq", "hr": list(range(r))}, E(seq), E(f"{seq} = [{r * c}]")], ask="Which way do the rows go?")
    return [one(4, 3), one(2, 4)]


@lesson("Solve one-step word problems using bar models", "2.OA.A.1")
def _(s): return [two(s, 46, 28, "-", "46 children are in a park. 28 go home. How many children are left?", "children", "how many children are left", "Give the first step: 46 is the whole. 28 is a part.", "Adds: 46 + 28 = 74."),
                  two(s, 60, 34, "-", "Sara has 34 stickers. She gets some more. Now she has 60. How many did she get?", "stickers", "how many stickers Sara got", "Fewer: count up from 34 to 40 first. Then go to 60.", "Adds: 34 + 60 = 94.", first="The whole is 60. One part is 34. Find the other part: 60 − 34.")]


@lesson("Solve two-step word problems identifying both operations", "2.OA.A.1")
def _(s):
    def one(prompt, a, b, c, o1, o2, unit, wrong):
        f = lambda x, o, y: x + y if o == "+" else x - y; r = f(a, o1, b); q = f(r, o2, c); O1, O2 = o1.replace("-", "−"), o2.replace("-", "−")
        b1 = bar_p([(a, a), (b, b)], r) if o1 == "+" else bar_p([(b, b), (r, r)], a); b2 = bar_p([(r, r), (c, c)], q) if o2 == "+" else bar_p([(c, c), (q, q)], r)
        return Q(f"Fewer: do only step 1 first: {a} {O1} {b}. Then read the last part again.", s, prompt, f"{a} {O1} {b} = {r}; {r} {O2} {c} = {q}", [PW("?", [a, b], answer=r) if o1 == "+" else PW(a, [b, "?"], answer=r), COL(O1, a, b), COL(O2, r, c)], f"how many {unit} there are at the end", [f"Step 1: {'put together, so add' if o1 == '+' else 'some go away, so subtract'}. {a} {O1} {b} = {r}.", f"Step 2: {'more come, so add' if o2 == '+' else 'some go away, so subtract'}. {r} {O2} {c} = {q}.", f"There are {q} {unit}."],
                 "The first answer helps us find the second answer.", [f"First, {a} {O1} {b} = {r}.", f"Next, {r} {O2} {c} = {q}.", f"There are {q} {unit}."], wrong, ["Act out the story with counters.", "Do 1 step at a time."], ["Draw a bar for step 1.", "Draw a new bar for step 2."], svg=bm("?" if o1 == "+" else a, [a, b] if o1 == "+" else [b, "?"], W=460, h=58), work=frs(f"{a} {O1} {b} = " + "{B}", "{B} " + f"{O2} {c} = " + "{B}"), keep=[b1, b2, {"k": "eq", "rows": [f"{a} {O1} {b} = {r}", f"{r} {O2} {c} = [{q}]"]}], ask="What happens first?")
    return [one("A shop has 52 pens. It sells 24 pens. Then it gets 30 more. How many pens does it have now?", 52, 24, 30, "-", "+", "pens", "Stops at 28: does only step 1."), one("There are 26 red cups and 34 blue cups. 15 cups break. How many cups are left?", 26, 34, 15, "+", "-", "cups", "Stops at 60: does only step 1.")]


@lesson("Show measurement data on a line plot", "2.MD.D.9")
def _(s):
    A = [4, 4, 5, 6, 6, 6, 6, 8]; B = [2, 3, 3, 3, 5, 5]
    X = lambda d, v, lo: d.count(v)
    lp = lambda d, lo, hi, cap: lplot(lo, hi, 1, [Fr(x) for x in d], W=520, caption=cap); tab = lambda d: TABLE(["How many"], [f"{k} in" for k in sorted(set(d))], [[d.count(k)] for k in sorted(set(d))], corner="Length")
    return [Q("Fewer: put a finger on 6. Go up and count the X marks.", s, "How many crayons are 6 inches long?", "4 crayons", [LPLOT(4, 8, A), TBL(["Length", "Crayons"], [[f"{k} in", f"tally {A.count(k)}"] for k in sorted(set(A))], [sorted(set(A)).index(6)], ["Look at the row for {6 in}. Count the marks: there are [4 crayons]."], "Each mark is 1 crayon.", "There are 4 crayons.", ask="Each mark shows 1 crayon."), CNT(4)], "how many crayons are 6 inches long", ["Each X is 1 crayon. Find 6 on the line.", "Count the X marks above 6: 1, 2, 3, 4.", "There are 4 crayons."], "The number line shows the length. The X marks show how many.", ["Find 6 on the line.", "Count the X marks above it.", "There are 4 crayons."], "Writes 6: reads the length, not the X marks.",
              ["Lay out crayons on a floor line.", "Put 1 cube for each X."], ["Put a finger on 6.", "Go up. Count each X."], svg=lp(A, 4, 8, "Crayon lengths (inches)"), work=fr("{B} crayons"), keep=[OWN, E("4 X marks above 6"), E("[4] crayons")], ask="What does each X show?"),
            Q("Fewer: count only the X marks above 2 and 3 first. Then count on.", s, "How many ribbons are there in all?", "6 ribbons", [LPLOT(2, 5, B), tab(B), PW("?", [1, 3, 2], answer=6)], "how many ribbons there are in all", ["Each X is 1 ribbon.", "Count all the X marks: 1 + 3 + 2 = 6.", "There are 6 ribbons in all."], "In all means every X on the line plot.", ["Each X is 1 ribbon.", "Count every X.", "There are 6 ribbons."], "Writes 13: adds the lengths on the line.", ["Put 1 cube on each X.", "Count the cubes."], ["Cross out each X as you count.", "Write the number above each length."],
              svg=lp(B, 2, 5, "Ribbon lengths (inches)"), work=fr("{B} ribbons"), keep=[OWN, E("1 + 3 + 2 = [6]"), E("[6] ribbons in all")], ask="What does each X show?")]


@lesson("Record the measurement data in a table", "2.MD.D.9")
def _(s):
    N, L = ["pen", "brush", "stick", "straw"], [14, 18, 12, 18]; T = lambda n, l, h, u: dtable([h, f"Length ({u})"], [[a, b] for a, b in zip(n, l)], widths=[170, 240], rh=48, fs=26)
    N2, L2 = ["Ali", "Mona", "Omar", "Huda"], [8, 6, 8, 5]
    return [Q("Fewer: cover the other rows. Read only the brush and the pen.", s, "How much longer is the brush than the pen?", "4 cm", [TABLE(["Length (cm)"], N, [[x] for x in L], corner="Object"), CMP("brush", 18, "pen", 14, unit="cm", answer=4), NL(10, 20, 1, jumps=[[14, 18, "+4"]])], "how much longer the brush is", ["Find the 2 rows: the brush is 18 cm and the pen is 14 cm.", "Find the difference, so subtract: 18 − 14.", "18 − 14 = 4. The brush is 4 cm longer."], "Read across the row to find the length.", ["Read the 2 rows.", "Find the difference.", "It is 4 cm longer."], "Writes 18: reads only the brush.",
              ["Make a tower of 18 cubes and a tower of 14.", "Count the extra cubes."], ["Ring the 2 rows.", "Write 18 − 14."], svg=T(N, L, "Object", "cm"), work=fr("{B} cm"), keep=[{"k": "tab", "head": ["Object", "Length (cm)"], "rows": [[a, str(b)] for a, b in zip(N, L)], "hr": [0, 1]}, {"k": "bar", "rows": [{"lab": "brush", "parts": [[18, "18", "b"]]}, {"lab": "pen", "parts": [[14, "14", "o"], [4, "?", "w", "d"]]}]}, {"k": "eq", "rows": ["18 − 14 = [4]", "[4] cm longer"]}], ask="Which 2 rows do we need?"),
            Q("Fewer: read 1 row at a time. Say “yes” when you see 8.", s, "How many pencils are 8 inches long?", "2 pencils", [TBL(["Name", "Length (in)", "Is it 8?"], [[a, str(x), ("yes" if x == 8 else "no") + "@1"] for a, x in zip(N2, L2)], [-1, [i for i, x in enumerate(L2) if x == 8]], ["Look at each length. Is it {8} inches?", "Count the rows with yes. There are [2 pencils]."], "Each row is 1 pencil.", "2 pencils are 8 inches long.", ask="Each row shows 1 pencil."), LPLOT(5, 8, L2), TALLY(["5", "6", "8"], [1, 1, 2])], "how many pencils are 8 inches long", ["Look down the length column for 8.", "Ali has 8. Omar has 8. That is 2 rows.", "2 pencils are 8 inches long."], "Each row is 1 pencil.", ["Look for 8 in the table.", "Count the rows with 8.", "There are 2 pencils."], "Writes 8: reads the length, not how many.",
              ["Write each length on a card.", "Pick up the cards with 8."], ["Ring each 8 in the table.", "Count the rings."], svg=T(N2, L2, "Name", "in"), work=fr("{B} pencils"), keep=[{"k": "tab", "head": ["Name", "Length (in)"], "rows": [[a, str(b)] for a, b in zip(N2, L2)], "hc": [1]}, {"k": "tab", "head": ["Name", "Length (in)"], "rows": [[a, str(b)] for a, b in zip(N2, L2)], "ring": [[0, 1], [2, 1]]}, {"k": "eq", "rows": ["[2] pencils"]}], ask="What does each row show?")]


@lesson("Measure lengths of a set of objects to the nearest whole unit", "2.MD.D.9")
def _(s):
    def one(L, n, kind, w, unit, u1, pic, obj):
        lo = int(L); r = round(L); up = r > lo
        return Q(f"Choice of 2: is the end closer to {lo} or {lo + 1}? Point to it.", s, f"How long is the {w}? Use the nearest {u1}.", f"{r} {unit}", [RUL(L, unit="in" if u1 == "inch" else "cm", length=n, obj=obj), NL(0, n, 1, marks=[r]), TBL(["Number", "Is the end close?"], [[f"{lo}", ("farther" if up else "closer") + "@1"], [f"{lo + 1}", ("closer" if up else "farther") + "@1"]], [[0, 1], 1 if up else 0], [f"The end is between {{{lo}}} and {{{lo + 1}}}. Which is closer?", f"The end is closer to {r}. The {w} is about [{r} {unit}] long."], "Pick the closer number.", f"It is about {r} {unit}.", ask="Look at the end on the ruler.")], f"the length to the nearest {u1}", [f"The {w} starts at 0. It ends between {lo} and {lo + 1}.", f"The end is closer to {r}.", f"The {w} is about {r} {unit} long."], "Find the 2 closest numbers. Pick the closer one.",
                 [f"The end is between {lo} and {lo + 1}.", f"It is closer to {r}.", f"It is about {r} {unit}."], f"Writes {lo if up else lo + 1}: does not look for the closer number.", ["Put a real object on a ruler.", "Look at the end. Point to the closest number."], ["Draw a line down from the end to the ruler.", f"Ring the closer number, {lo} or {lo + 1}."], svg=pic, work=fr("about {B} " + unit),
                 keep=[OWN, {"k": "rule", "hi": n, "unit": "in" if u1 == "inch" else "cm", "obj": [0, L, "?"], "mm": unit == "cm"}, {"k": "rule", "hi": n, "unit": "in" if u1 == "inch" else "cm", "obj": [0, L, f"about {r} {unit}"], "mm": unit == "cm"}], ask="Which 2 numbers is the end between?")
    return [one(5.75, 7, "pencil", "pencil", "inches", "inch", ruler(7, 60, 5.75, "pencil"), "pencil"), one(10.2, 13, "straw", "straw", "cm", "centimeter", on_ruler(10.2, kind="straw", n=13), "stick")]


PG = lambda cats, vals, key="1 child", head=("Pet", "Number of children"), slots=9, **k: pictogram(cats, vals, key=key, head=head, slots=slots, **k)
PGT = lambda cats, vals, unit="child": {"k": "pictogram", "mode": "picture", "cats": cats, "vals": vals, "key": 1, "unit": unit, "icon": "circle"}


def more_than(src, cats, vals, i, j, prompt, unit, pic, tools, thing="row", one_each="Each circle is 1 child."):
    a, b = vals[i], vals[j]; d = a - b; A, B = cats[i], cats[j]
    return Q(f"Fewer: read only {A} and {B}. Cover the other {thing}s.", src, prompt, f"{d} {unit}", tools + [CMP(A, a, B, b, answer=d)], f"how many more for {A} than for {B}", [f"{one_each} {A} has {a}. {B} has {b}.", f"How many more, so subtract: {a} − {b}.", f"{a} − {b} = {d}. The answer is {d} more."], "How many more is the difference.", [f"{A} has {a}. {B} has {b}.", "Find the difference.", f"There are {d} more."], f"Adds: {a} + {b} = {a + b}.", [f"Make a tower of {a} cubes and a tower of {b} cubes.", "Count the extra cubes."],
             [f"Match 1 {A} with 1 {B}.", "Count what is left."], svg=pic, work=fr("{B} more " + unit), keep=[OWN, {"k": "bar", "rows": [{"lab": A, "parts": [[a, str(a), "b"]]}, {"lab": B, "parts": [[b, str(b), "o"], [d, "?", "w", "d"]]}]}, {"k": "bar", "rows": [{"lab": A, "parts": [[a, str(a), "b"]]}, {"lab": B, "parts": [[b, str(b), "o"], [d, str(d), "w", "d"]]}]}], ask="Do we put together or compare?")


def together(src, cats, vals, idx, prompt, unit, pic, tools, thing="row", wrong=None, first="Each circle is 1 child."):
    V = [vals[i] for i in idx]; t = sum(V); seq = " + ".join(map(str, V)); say = ". ".join(f"{cats[i]} has {vals[i]}" for i in idx)
    return Q(f"Fewer: add only the first 2 numbers. Then go on." if len(V) > 2 else f"Give the first step: {cats[idx[0]]} is {V[0]}. Students find {cats[idx[1]]}.", src, prompt, f"{t} {unit}", tools + [PW("?", V, answer=t)], f"how many {unit} there are", [f"{first} {say}.", f"Put them together, so add: {seq}.", f"{seq} = {t}. There are {t} {unit}."], "In all and together mean add.", [f"Read each {thing}.", "Put them together, so add.", f"There are {t} {unit}."], wrong or f"Writes {V[0]}: reads only 1 {thing}.",
             ["Make a cube tower for each number.", "Put the towers together. Count."], [f"Write the number next to each {thing}.", "Add the numbers."], svg=pic, work=fr("{B} " + unit), keep=[OWN, bar_p([(v, v) for v in V], "?"), bar_p([(v, v) for v in V], t)], ask="Do we put together or compare?")


@lesson("Interpret picture graphs (1-1)", "2.MD.D.10")
def _(s):
    c1, v1 = ["Cat", "Dog", "Fish"], [4, 8, 3]; c2, v2 = ["Apple", "Banana", "Pear"], [6, 4, 7]
    return [more_than(s, c1, v1, 1, 2, "How many more children have a dog than a fish?", "children", PG(c1, v1), [PGT(c1, v1), NL(0, 8, 1, jumps=[[3, 8, "+5"]])]), together(s, c2, v2, [0, 2], "How many children chose apple or pear?", "children", PG(c2, v2, head=("Fruit", "Number of children")), [PGT(c2, v2), CNT(13)])]


@lesson("Draw picture graphs (1-1)", "2.MD.D.10")
def _(s):
    def one(cats, vals, i, head, tal):
        n = vals[i]; w = cats[i]; shown_ = [None if k == i else v for k, v in enumerate(vals)]
        pic = PG(cats, shown_, head=head, given=vals) if not tal else svg.stack(dtable([head[0], "Tally"], [[w, ("t", n)]], widths=[150, 260], rh=56, fs=26), PG(cats, shown_, head=head), gap=16)
        fin = [OWN, {"k": "tab", "head": [head[0], "Counters"], "rows": [[c, "● " * v] for c, v in zip(cats, vals)], "hr": [i], "first": True}]
        return Q(f"Fewer: draw 1 counter and say “1 child.” Go on to {n}.", s, f"1 counter is 1 child. How many counters do we draw for {w}?", f"{n} counters", [TBL([head[0], "Number", "Counters"], [[c, f"tally {v}" if tal else str(v), f"circles {v}" + ("@1" if j == i else "")] for j, (c, v) in enumerate(zip(cats, vals))], [i], [f"{{{w}}} has {n} children. 1 counter is 1 child, so draw [{n} counters]."], "Each counter stands for 1 child.", f"Draw {n} counters.", ask="Read the table. Which row has no counters?"), CNT(n, rows=2) if n % 2 == 0 else CNT(n), ADDUP([5, n - 5])], f"how many counters go in the {w} row", [f"{'Count the tally marks' if tal else 'Read the number'} for {w}: {n} children.", f"1 counter is 1 child, so draw {n} counters for {w}."], "Each counter stands for 1 child.", [f"{w} has {n} children.", "1 counter for each child.", f"Draw {n} counters."],
                 f"Draws {n - 1} counters: does not count again to check.", ["Put 1 counter for each child.", "Move the counters into the row."], [f"Draw {n} counters in the {w} row.", "Count them again to check."], svg=pic, work=fr("{B} counters"), keep=fin, ask="What does 1 counter show?")
    return [one(["Bus", "Car", "Walk"], [6, 8, 4], 1, ("Travel", "Number of children"), False), one(["Red", "Blue"], [4, 7], 1, ("Color", "Number of children"), True)]


BC = lambda cats, vals, st, top, ax="Children": {"k": "barchart", "cats": cats, "vals": vals, "step": st, "max": top, "axis": ax}
GC = lambda cats, vals, st, top, **k: {"k": "chart", "as": "bar", "cats": cats, "vals": vals, "max": top, "step": st, **k}


@lesson("Interpret bar charts", "2.MD.D.10")
def _(s):
    c1, v1 = ["Swim", "Run", "Jump"], [12, 8, 6]; c2, v2 = ["Ali", "Mona", "Omar"], [10, 4, 7]
    return [more_than(s, c1, v1, 0, 2, "How many more children chose swim than jump?", "children", bar_chart(c1, v1, 2, 14, ylab="Children"), [BC(c1, v1, 2, 14), NL(0, 14, 2, jumps=[[6, 12, "+6"]])], thing="bar", one_each="The scale goes up in 2s."), together(s, c2, v2, [0, 1, 2], "How many books did they read in all?", "books", bar_chart(c2, v2, 1, 10, ylab="Books"), [BC(c2, v2, 1, 10, "Books"), ADDUP(v2)], thing="bar", first="The scale goes up in 1s.")]


@lesson("Draw bar charts", "2.MD.D.10")
def _(s):
    def one(cats, vals, i, st, top, head, ax, wrong):
        n = vals[i]; w = cats[i]; blank = [None if k == i else v for k, v in enumerate(vals)]; k = n // st
        return Q(f"Prerequisite first: count up the scale in {st}s and point: {', '.join(str(x) for x in range(0, 4 * st, st))}.", s, f"Use the table. Where does the bar for {w} stop?", f"{n}", [dict(BC(cats, vals, st, top, ax), work={"do": "bars", "bars": [[c, [[v, "y" if j == i else "o", 2 if j == i else 0]]] for j, (c, v) in enumerate(zip(cats, vals))], "max": top, "step": st, "lines": [[n, str(n), 1]], "say": ["Look at the scale. It goes up in " + str(st) + "s.", f"The table says {{{w}}} is |{n}|. Find {n} on the scale.", f"Draw the bar up to the line. The bar for {w} stops at [{n}]. // The top of the bar shows the number. // The bar stops at {n}."], "eq": ["The bar stops at", str(n)]}),
                 TBL([head, ax, "Bar stops at"], [[c, str(v), str(v) + ("@1" if j == i else "")] for j, (c, v) in enumerate(zip(cats, vals))], [i], [f"{{{w}}} is {n} in the table, so the bar for {w} stops at [{n}]."], "The bar and the table show the same number.", f"The bar stops at {n}.", ask="Read the table. Which bar do we draw?"), NL(0, top, st, marks=[n])], f"the top of the {w} bar", [f"Find {w} in the table: {n}.", f"The scale goes up in {st}s. Count up to {n}.", f"The bar for {w} stops at {n}."], "The top of the bar shows the number.", [f"{w} has {n}.", f"The scale goes up in {st}s.", f"The bar stops at {n}."], wrong,
                 ["Make a cube tower for each number.", "Stand the towers side by side."], [f"Put a ruler across at {n}.", "Draw the bar up to the ruler."], svg=svg.side_by_side(dtable([head, ax], [[a, b] for a, b in zip(cats, vals)], widths=[110, 130], rh=48, fs=24), bar_chart(cats, blank, st, top, w=380, h=250, ylab=ax), gap=36), work=fr("The bar stops at {B}"), keep=[{"k": "tab", "head": [head, ax], "rows": [[a, str(b)] for a, b in zip(cats, vals)], "hr": [i]}, GC(cats, blank, st, top, yl=ax), GC(cats, vals, st, top, yl=ax, read=[i])], ask="What does the scale go up in?")
    return [one(["Sun", "Rain", "Wind"], [10, 4, 6], 2, 2, 12, "Weather", "Days", "Stops at 3: counts each line as 1."), one(["Cake", "Dates", "Nuts"], [4, 7, 5], 1, 1, 8, "Food", "Children", "Stops at 8: does not read the scale.")]


@lesson("Collect and represent data", "2.MD.D.10")
def _(s):
    TT = lambda h, c, v: dtable([h, "Tally"], [[a, ("t", b)] for a, b in zip(c, v)], widths=[150, 300], rh=60, fs=28)
    c1, v1 = ["Red", "Blue", "Green"], [6, 12, 9]; c2, v2 = ["Tea", "Milk", "Juice"], [8, 5, 11]
    A = Q("Fewer: count only the groups of 5 first: 5, 10. Then count on.", s, "How many children chose blue?", "12 children", [TALLY(c1, v1), NL(0, 12, 1, jumps=[[0, 5, "+5"], [5, 10, "+5"], [10, 12, "+2"]]), CNT(12, rows=5)], "how many children chose blue", ["Find the tally marks for blue.", "Count the groups of 5: 5, 10. Then count on: 11, 12.", "12 children chose blue."], "Each group with a line across is 5.", ["Count the groups of 5.", "Then count on in 1s.", "12 children chose blue."], "Writes 10: forgets the 2 marks at the end.", ["Make the tally with sticks.", "Put 5 sticks in each group."], ["Ring each group of 5.", "Write 5, 10 under the groups."],
          svg=TT("Color", c1, v1), work=fr("{B} children"), keep=[OWN, E("5 + 5 + 2 = [12]"), {"k": "tab", "head": ["Color", "Total"], "rows": [[a, str(b) if a == "Blue" else ""] for a, b in zip(c1, v1)], "hr": [1]}], ask="How much is 1 group of tally marks?")
    return [A, together(s, c2, v2, [0, 1, 2], "How many children are there in all?", "children", TT("Drink", c2, v2), [TALLY(c2, v2), ADDUP(v2)], first="Count the tally marks.")]


@lesson("Two-way tables", "2.MD.D.10")
def _(s):
    def one(cols_, rows, D, prompt, idx, unit, wrong, hl):
        V = [D[i][j] for i, j in idx]; t = sum(V); row = idx[0][0] == idx[1][0]; nm = rows[idx[0][0]] if row else cols_[idx[0][1]]; k = idx[0][0] if row else idx[0][1] + 1; R = [[a, *map(str, d)] for a, d in zip(rows, D)]
        return Q(f"Fewer: cover the other {'row' if row else 'column'}. Look only at {nm}.", s, prompt, f"{V[0]} + {V[1]} = {t}", [TABLE(cols_, rows, D), PW("?", V, answer=t), NL(0, 20, 1, labels="ends", jumps=[[0, V[0], f"+{V[0]}"], [V[0], t, f"+{V[1]}"]])], f"how many {unit} there are", [f"Find the {'row' if row else 'column'} for {nm}: {V[0]} and {V[1]}.", f"Put them together, so add: {V[0]} + {V[1]} = {t}.", f"There are {t} {unit}."], f"Read {'across the row' if row else 'down the column'}. Then add the 2 numbers.", [f"Find {nm} in the table.", f"{V[0]} + {V[1]} = {t}.", f"There are {t} {unit}."], wrong,
                 ["Put 1 counter for each child in the table.", f"Count the counters for {nm}."], [f"Ring the {nm} {'row' if row else 'column'}.", "Add the 2 numbers."], svg=ttable(["", *cols_], [[a, *d] for a, d in zip(rows, D)], w0=150, w=120), work=fr("{B} + {B} = {B}"), keep=[{"k": "tab", "head": ["", *cols_], "rows": R, "first": True, **({"hr": [k]} if row else {"hc": [k]})}, bar_p([(v, v) for v in V], "?"), bar_p([(v, v) for v in V], t)], ask="Do we need a row or a column?")
    return [one(["Boys", "Girls"], ["Swim", "Run"], [[8, 6], [5, 9]], "How many children swim?", [(0, 0), (0, 1)], "children who swim", "Writes 8: reads only the boys.", 0), one(["Class A", "Class B"], ["Bus", "Car"], [[4, 7], [9, 3]], "How many children are in Class B?", [(0, 1), (1, 1)], "children in Class B", "Writes 11: adds the row, not the column.", 0)]


@lesson("Understand the whole", "2.G.A.3")
def _(s): return [
    Q("Fewer: count all the parts first: 4. Then count the shaded part: 1.", s, "How many more fourths make 1 whole?", "3 fourths", [FB(4, 1), {"k": "fractioncircles", "den": 4, "shaded": 1}, PWM(4, [1, "?"], 3)], "how many more fourths make 1 whole", ["The bar has 4 equal parts. Each part is 1 fourth.", "1 fourth is shaded. 3 parts are not shaded.", "3 more fourths make 1 whole."], "4 fourths make 1 whole.", ["4 fourths make 1 whole.", "1 fourth is shaded.", "3 more fourths make 1 whole."], "Writes 4: counts the shaded part too.", ["Fold a paper strip into 4 equal parts.", "Shade 1 part. Count the other parts."], ["Draw a bar with 4 equal parts.", "Shade 1. Count the white parts."],
      svg=barsm(4, 1, n=1, w=440, h=84), work=fr("{B} fourths"), keep=[E("4 fourths = 1 whole"), E("[3] parts are not shaded"), {"k": "pie", "pies": [{"parts": [[1, "", "o"], [1, "", "g"], [1, "", "g"], [1, "", "g"]]}]}], ask="How many equal parts make the whole?"),
    Q("Prerequisite first: count the equal parts of the circle: 1, 2, 3.", s, "How many thirds are shaded?", "2 thirds", [{"k": "fractioncircles", "den": 3, "shaded": 2}, TBL(["Part", "Is it shaded?"], [["part 1", "yes@1"], ["part 2", "yes@1"], ["part 3", "no@1"]], [-1, [0, 1]], ["The circle has {3} equal parts. Look at each part.", "Count the parts with yes. [2 thirds] are shaded."], "3 thirds make 1 whole.", "2 thirds are shaded.", ask="Each part is 1 third."), PWM(3, ["?", 1], 2)], "how many thirds are shaded", ["The circle has 3 equal parts. Each part is 1 third.", "Count the shaded parts: 1, 2.", "2 thirds are shaded."], "3 thirds make 1 whole.", ["3 equal parts are thirds.", "Count the shaded parts.", "2 thirds are shaded."], "Writes 1: counts the white part.", ["Cut a paper circle into 3 equal parts.", "Pick up 2 parts."], ["Draw a circle with 3 equal parts.", "Shade 2 parts."],
      svg=pies(3, 2, n=1, r=96), work=fr("{B} thirds"), keep=[E("3 thirds = 1 whole"), E("2 parts are shaded"), E("[2] thirds")], ask="How many equal parts are there?")]


@lesson("Right angles", "2.G.A.1")
def _(s):
    A = lambda d, rot=0: angle(d, rot=rot, L=120, arc=False, right_mark=False, thick=6)
    GP = {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3], [0, 3]]], "show": ["angles"]}
    return [Q("Point to 1 angle at a time. Does the corner of a paper fit?", s, "Circle all the right angles.", "B and D", [ANG(90), {"k": "sorter", "items": ["A", "B", "C", "D"], "groups": ["right angle", "not a right angle"], "answers": [1, 0, 1, 0], "work": {"do": "boxes", "items": [["A", 1, "A is smaller than a square corner"], ["B", 0, "B is a square corner"], ["C", 1, "C is bigger than a square corner"], ["D", 0, "D is a square corner that is turned"]], "boxes": ["right angle", "not a right angle"], "ask": "Put a square corner on each angle. Does it fit?", "fin": "Circle [B and D].", "why": "A right angle is a square corner. It can be turned.", "echo": "B and D are right angles.", "eq": ["Circle:", "B and D"]}},
              TBL(["Angle", "Its size", "Right angle?"], [["A", "too small@1", "no@1"], ["B", "square corner@2", "yes@2"], ["C", "too big@1", "no@1"], ["D", "square corner@2", "yes@2"]], [[0, 2], [1, 3]], ["{A} is too small. {C} is too big. They are |not| right angles.", "{B} and {D} are square corners. Circle [B and D]."], "A right angle is a square corner.", "B and D are right angles.", ask="Put a square corner on each angle.")], "all the right angles", ["A right angle is a square corner, as on a sheet of paper.", "A is too small. C is too big. B and D fit.", "Circle B and D."], "A right angle is still a right angle when we turn it.", ["A right angle is a square corner.", "Check each angle.", "B and D are right angles."], "Misses D: thinks a turned angle is not a right angle.", ["Put the corner of a paper on each angle.", "Does it fit?"], ["Draw a small square in each corner that fits.", "Cross out the others."],
              svg=lettered([A(50, 0), A(90, 0), A(130, 0), A(90, 45)], gap=40), work=fr(pick("A", "B", "C", "D")), keep=[{"k": "angle", "angles": [{"parts": [[90, "right"]]}]} if False else OWN, OWN, {"k": "eq", "rows": ["[B] and [D] are right angles"]}], ask="What does a right angle look like?"),
            Q("Fewer: check only the 2 corners on the left first.", s, "How many right angles does the shape have?", "2 right angles", [{"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [3, 3], [0, 3]]], "show": ["angles"]}, TBL(["Corner", "Right angle?"], [["top left", "yes@1"], ["bottom left", "yes@1"], ["top right", "no@2"], ["bottom right", "no@2"]], [[0, 1], [2, 3], [0, 1]], ["The {2} corners on the left are square corners.", "The {2} corners on the right are |not| square corners.", "The shape has [2 right angles]."], "A square corner is a right angle.", "It has 2 right angles.", ask="Put a square corner in each corner."), CNT(2)], "how many right angles the shape has", ["The shape has 4 corners. Check each corner.", "The 2 corners on the left are square corners. The other 2 are not.", "The shape has 2 right angles."], "A square corner is a right angle.", ["Check each corner.", "Is it a square corner?", "It has 2 right angles."], "Writes 4: counts all the corners.", ["Put the corner of a paper in each corner.", "Count the corners that fit."], ["Draw a small square in each right angle.", "Count the squares."],
              svg=rtrap(), work=fr("{B} right angles"), keep=[OWN, {"k": "shape", "shapes": [{"p": [[0, 0], [5, 0], [3, 3], [0, 3]], "right": [0, 3]}]}, {"k": "shape", "shapes": [{"p": [[0, 0], [5, 0], [3, 3], [0, 3]], "right": [0, 3], "t": "2 right angles"}]}], ask="Which corners are square corners?")]


def rtrap(u=54):
    """a shape with 2 right angles on the left side"""
    p = [(0, 0), (3, 0), (5, 3), (0, 3)]; return svg._svg(5 * u + 24, 3 * u + 24, '<polygon points="' + " ".join(f"{12 + x * u},{12 + y * u}" for x, y in p) + '" fill="#e6f1fb" stroke="#1f4e8c" stroke-width="4" stroke-linejoin="round"/>')


@lesson("Draw polygons", "2.G.A.1")
def _(s):
    def one(kind, n, opts, wrong, gp):
        return Q("Fewer: put a dot on 1 side to start. Count around to the dot.", s, "Count the sides. Circle the name.", f"{n} sides; {kind}", [SH2([kind], ("sides", "vertices")), {"k": "geoboard", "size": 6, "shapes": [gp], "show": ["sides"]}, TBL(["Shape", "Sides"], [[o, str({"triangle": 3, "square": 4, "pentagon": 5, "hexagon": 6}[o])] for o in opts], [-1, opts.index(kind)], [f"Count the sides of the shape: |{n}| sides.", f"Find {{{n}}} in the table. [{n} sides] is a [{kind}]."], "The number of sides gives a shape its name.", f"{n} sides make a {kind}.", ask="How many sides does each shape have?")], "the number of sides and the name", [f"Put a dot on 1 side. Count around: {n} sides.", f"A shape with {n} sides is a {kind}."], "The number of sides gives a shape its name.", ["Count the sides.", "The number gives the name.", f"{n} sides make a {kind}."], wrong,
                 [f"Make the shape with {n} sticks.", "Count the sticks."], ["Put a dot on each side as you count.", "Write the number inside."], svg=shape(kind, 170), work=fr("{B} sides") + fr(pick(*opts)), keep=[{"k": "shape", "shapes": [{"reg": n, "sides": [str(i + 1) for i in range(n)]}]}, E(f"[{n}] sides: [{kind}]", h=260)], ask="Where do you start to count?")
    return [one("hexagon", 6, ["triangle", "pentagon", "hexagon"], "Writes 7: counts 1 side twice.", [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]), one("pentagon", 5, ["square", "pentagon", "hexagon"], "Writes 4: misses 1 side.", [[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]])]


# ------------------------------------------------------------------------------ the days: 4 lessons from 4 topics, and the order of problems 5 to 8
A = ["Represent numbers to 1,000", "Compare numbers to 1,000", "Read and write numbers to 1,000 in words, numerals and expanded form", "Find 1, 10 or 100 more or less", "Break apart numbers to 1,000", "Order numbers to 1,000", "Count in 2s, 5s and 10s", "Break apart numbers to 100", "Complements to 100", "Number line to 100",
     "Hundreds, tens and ones", "Add and subtract 100s", "Odd and even numbers", "Break apart numbers to 1,000 in different ways", "Number line to 1,000", "Estimate answers", "Represent numbers to 100", "Count in 50s", "Estimate on a number line to 1,000"]
B = ["Add two numbers (across a 10)", "Subtract two 2-digit numbers (across a 10)", "Add within 20: pick a fast way", "Subtract two numbers (across a 10)", "Add 2-digit and 3-digit numbers", "Subtract within 20: think of the add fact", "Add two numbers (across a 100)", "Subtract two numbers (no exchange)", "Add up to four two-digit numbers", "Subtract two numbers (across a 100)",
     "Near doubles", "Add 1s across a 10", "Subtract a 2-digit number from a 3-digit number", "Add two numbers (no exchange)", "Subtract 1s across a 10", "Add 10s across a 100", "Subtract 10s across a 100", "Add and subtract 10s", "Apply number bonds within 10"]
C = ["Tell the time to 5 minutes", "Find change (riyals and dirhams)", "Compare lengths", "Count money - dirhams", "Measure and estimate in inches and feet", "Add money (riyals and dirhams)", "Read time on a digital clock", "Add lengths", "Measure in meters and centimeters", "Riyals and dirhams",
     "Subtract money (riyals and dirhams)", "Solve 'longer by' problems using bar models", "Convert riyals and dirhams", "Days and hours", "Subtract lengths", "Minutes and seconds", "Compare units: inches, feet, yards and centimeters", "Solve 'shorter by' problems using bar models", "Years, months and days"]
D = ["Solve one-step word problems using bar models", "Make arrays", "Interpret bar charts", "Solve two-step word problems identifying both operations", "Multiplication - equal groups", "Show measurement data on a line plot", "Partition a rectangle into rows and columns of squares", "Interpret picture graphs (1-1)", "Draw polygons", "Add equal groups",
     "Two-way tables", "Understand the whole", "Record the measurement data in a table", "Right angles", "Draw bar charts", "Make equal groups", "Draw picture graphs (1-1)", "Collect and represent data", "Measure lengths of a set of objects to the nearest whole unit"]
FIRST = 19
# the problems (together, alone) that need the whole width of the sheet; the others stand 2 side by side
WIDE = {"Break apart numbers to 100": (1, 1),
        "Break apart numbers to 1,000": (1, 0),
        "Break apart numbers to 1,000 in different ways": (1, 1),
        "Read and write numbers to 1,000 in words, numerals and expanded form": (1, 0),
        "Compare numbers to 1,000": (1, 1),
        "Order numbers to 1,000": (1, 1),
        "Count in 2s, 5s and 10s": (1, 1),
        "Count in 50s": (1, 1),
        "Number line to 100": (1, 1),
        "Number line to 1,000": (1, 1),
        "Estimate on a number line to 1,000": (1, 1),
        "Estimate answers": (1, 1),
        "Complements to 100": (1, 1),
        "Near doubles": (1, 1),
        "Add within 20: pick a fast way": (1, 1),
        "Subtract within 20: think of the add fact": (0, 0),
        "Add 1s across a 10": (1, 1),
        "Subtract 1s across a 10": (1, 1),
        "Add 10s across a 100": (1, 1),
        "Subtract 10s across a 100": (1, 1),
        "Add up to four two-digit numbers": (1, 1),
        "Riyals and dirhams": (1, 1),
        "Convert riyals and dirhams": (1, 0),
        
        "Multiplication - equal groups": (1, 1),
        "Add equal groups": (0, 1),
        "Make arrays": (1, 0),
        "Solve two-step word problems identifying both operations": (1, 1),
        "Interpret picture graphs (1-1)": (1, 1),
        "Draw picture graphs (1-1)": (1, 1),
        "Draw bar charts": (1, 1)}
assert all(len(set(x)) == 19 for x in (A, B, C, D)) and len(set(A + B + C + D)) == 76


def rows(w):
    """how many rows 4 problems take on the sheet; 3 fit on a page"""
    n = pend = 0
    for x in w: n, pend = (n + 1, 0) if x else (n, 0) if pend else (n + 1, 1)
    return n


def order(w, i, first=()):
    """an order of the 4 topics, another one each day, in as few rows of the sheet as it can"""
    P = list(itertools.permutations(range(4))); P = P[i * 7 % 24:] + P[:i * 7 % 24]
    return min(P, key=lambda p: (max(rows([w[x] for x in p]), 3), sum(a == b for a, b in zip(p, first))))


def make(n):
    i = n - FIRST; T = [x[i] for x in (A, B, C, D)]; W = [WIDE.get(t, (0, 0)) for t in T]; pairs_ = [LESSON[t]() for t in T]
    one = order([w[0] for w in W], i); two = order([w[1] for w in W], i + 2, one) if n != 37 else (2, 3, 0, 1)      # the tall problem of day 37 stands alone
    ps = [pairs_[x][0] for x in one] + [pairs_[x][1] for x in two]
    return day(n, "Grade 2", ps, ", ".join(dict.fromkeys(c for x in one for c in CC[T[x]].split(", "))), tools=("base10", "pvchart", "numberline", "barmodel"))
