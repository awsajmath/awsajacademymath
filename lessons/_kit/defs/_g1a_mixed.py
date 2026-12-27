"""The 152 problems of Grade 1 mixed review days 1 to 19 (weeks 26 to 31; Tim, 27 Dec 2026). Each day takes 4 lessons taught
before week 26 and has 2 new problems from each. One function for each old lesson gives its 2 problems: the first is done
together, the second alone. Five must-know lessons come 2 times with other numbers (k = 1). Every problem starts from at least one
odd number when the kind of problem allows it (days 20 to 36 are made by another file). Every answer is worked out again by
handoff/team/tests/mixed_review_solve_g1a.py."""
import re

import svg
from lessons import choices
from defs._mixed_review import P, day, OWN, DONE, with_eq
from defs._yb18 import fr, frs as _frs, pick, nc, rect_parts, circle_parts, square_grid, poly_parts, labeled
from defs._yb01 import obj, tens_ones, pencil_packs, group
from defs._k_w09 import tfn, bundles
from defs._yb61_b import pvc
from defs.g1_partition_numbers_to_100 import PW
from defs._yb36 import tally, dtable, blocks, plates, numbar, objs
from defs._yb52 import pictogram
from defs._yb43 import clk, clocks, tpat, tiles as turn_tiles
from defs._g1_shapes import (solid, solids, pic, pics, paper, SQUARE, TRI, PENT, HEX, OCT, RECT, TRI_R, SCALENE, HOUSE, ISO, KITE, TRAP,
                             PARA, L_SHAPE, SLIM_TRI, PENT_FAT, PENT_IRR, SAM4)
from defs._g2_numberline import nl
from defs.g1_measure_in_centimetres import hm, hset, vm
from defs.g1_compare_lengths_with_a_string import cmp as scmp
from defs._yb73 import cube_rows
from defs._cc_b1 import tiles as shape_tiles
from defs.g1_compose_and_recompose_shapes import HEX6, H as HXO
from defs.g1_compare_number_sentences import two_bars
from defs._facts20 import two_frames


# ------------------------------------------------------------ the tools, set up with the numbers of the problem
BU = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
B10 = lambda n: {"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
ARC = lambda n: {"k": "arrowcards", "n": n, "split": True}
PWT = lambda w, *p, **k: {"k": "partwhole", "whole": w, "parts": list(p), **k}
MAT = lambda w, *p: {"k": "partmat", "whole": w, "parts": list(p), "start": "parts"}
TF = lambda a, b=0: {"k": "tenframe", "count": a, "count2": b, "frames": 2} if b else {"k": "tenframe", "count": a, "frames": 1 if a <= 10 else (a + 9) // 10}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
CUBE = lambda *t: {"k": "cube", "towers": list(t)}
BAR = lambda w, p, ans: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": list(p), "answer": ans}
BARC = lambda a, x, b, y, ans, d="?": {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": x}, {"label": b, "value": y}], "diff": d, "answer": ans}
BARE = lambda g, e: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "answer": g * e}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
SHARE = lambda t, g: {"k": "sharemat", "total": t, "groups": g, "mode": "share"}
CNT = lambda n, r=5: {"k": "counters", "n": n, "rows": r}
STICK = lambda s: {"k": "countingstick", "step": s, "from": 0}
FB = lambda d, n=1: {"k": "fractionbar", "den": d, "shaded": n}
PART = lambda sh, d, n=1: {"k": "partition", "shape": sh, "parts": d, "shade": n}
FOLD = lambda d, n=1: {"k": "paperfold", "shape": "strip", "parts": d, "shade": n}
CLOCK = lambda t, **k: {"k": "clock", "time": t, **k}
SH2 = lambda show, *s: {"k": "shapes2d", "shapes": list(s), "show": [show]}
SH3 = lambda show, *s: {"k": "shapes3d", "shapes": list(s), "show": [show]}
GEO = lambda show, *s, size=5: {"k": "geoboard", "size": size, "shapes": [[list(p) for p in q] for q in s], "show": [show]}
SORTR = lambda items, groups, ans: {"k": "sorter", "items": items, "groups": groups, "answers": ans}
UM = lambda *it, mode="length", unit="cubes", **k: {"k": "unitmeasure", "mode": mode, "unit": unit, "units": True, "items": [{"name": n, "len": l, "color": c} for (n, l), c in zip(it, ("red", "blue", "green"))], **k}
TAL = lambda cats, v: {"k": "tally", "cats": cats, "counts": v}
TAB = lambda cor, col, cats, v: {"k": "datatable", "cols": [col], "rows": cats, "data": [[x] for x in v], "corner": cor}
PIC = lambda cats, v, unit="children": {"k": "pictogram", "mode": "picture", "cats": cats, "vals": v, "key": 1, "unit": unit, "icon": "circle"}
CHART = lambda cats, v, mx=10: {"k": "barchart", "cats": cats, "vals": v, "step": 1, "max": mx}


def TB(head, rows, last, why, echo, say=None):
    """a table that fills in 1 row at a time. last: the sentence with the [answer]."""
    ans = re.findall(r"\[(.+?)\]", last)[-1]; lines = (say or [f"{r[0]}: |{r[1]}|." for r in rows])[:len(rows) - 1]
    return {"k": "datatable", "cols": head[1:], "rows": [r[0] for r in rows], "data": [["?"] * (len(r) - 1) for r in rows], "corner": head[0],
            "work": {"do": "table", "head": head, "rows": [[r[0]] + [f"{x}@{i + 1}" for x in r[1:]] for i, r in enumerate(rows)], "hl": list(range(-1, len(rows))),
                     "say": ["Fill in the table, 1 row at a time."] + lines + [f"{last} // {why} // {echo}"], "eq": ["Answer:", ans]}}


def BOX(ask, items, boxes, ans, why, echo):
    """cards that go in boxes, with the reason for each one: items = (card, number of the box, reason)."""
    return {"k": "sorter", "items": [x[0] for x in items], "groups": boxes, "answers": [x[1] for x in items],
            "work": {"do": "boxes", "items": [list(x) for x in items], "boxes": boxes, "ask": ask, "fin": f"The answer is [{ans}].", "why": why, "echo": echo, "eq": ["Answer:", ans]}}


def BARS(bars, last, why, echo, mx=10, step=1):
    """a bar graph that is drawn 1 bar at a time: bars = [(name, number)]. last: the sentence with the [answer]."""
    ans = re.findall(r"\[(.+?)\]", last)[-1]
    return {"k": "barchart", "cats": [n for n, _ in bars], "vals": [v for _, v in bars], "step": step, "max": mx,
            "work": {"do": "bars", "bars": [[n, [[v, "bgo"[i % 3], i + 1, str(v)]]] for i, (n, v) in enumerate(bars)], "max": mx, "step": step,
                     "say": ["Draw 1 bar for each one."] + [f"{n}: |{v}|." for n, v in bars[:-1]] + [f"{last} // {why} // {echo}"], "eq": ["Answer:", ans]}}


def ncards(v):
    """2-digit numbers on cards."""
    return svg._svg(len(v) * 150 + 6, 112, "".join(f'<rect x="{6 + i * 150}" y="6" width="130" height="100" rx="14" fill="#fff8dc" stroke="#222" stroke-width="3" data-cell="0"/><text x="{71 + i * 150}" y="76" font-family="Andika, sans-serif" font-size="58" font-weight="700" text-anchor="middle">{n}</text>' for i, n in enumerate(v)))


def lpics(*pq, size=100):
    """shapes side by side, a letter under each."""
    return labeled([nc(pic(x, size=size, write=False)) for x in pq], gap=44)


def track(vals):
    """number boxes in a row; None = a box to write in."""
    return svg._svg(len(vals) * 108 + 6, 88, "".join(f'<rect x="{6 + i * 108}" y="6" width="96" height="76" rx="6" fill="{"white" if v is None else "#eaf3fb"}" stroke="#222" stroke-width="3"' + ("/>" if v is None else ' data-cell="0"/>' + f'<text x="{54 + i * 108}" y="59" font-family="Andika, sans-serif" font-size="42" font-weight="700" text-anchor="middle">{v}</text>') for i, v in enumerate(vals)))


def NL(lo, hi, *jumps, marks=None, step=1, labels="all"):
    t = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": labels}
    if marks: t["marks"] = list(marks)
    if jumps: t["jumps"] = [[a, b, (f"+{b - a}" if b > a else f"−{a - b}") if s is None else s] for a, b, s in ((*j, None)[:3] for j in jumps)]
    return t


ones = lambda a, b: [(i, i + 1, "") for i in range(a, b)] if b > a else [(i, i - 1, "") for i in range(a, b, -1)]

# ------------------------------------------------------------ the pictures of the written Steps
GK = lambda *b: {"k": "gk", "p": [list(x) for x in b]}
KE = lambda *rows, h=230: [with_eq(OWN, *([r] if isinstance(r, str) else r), h=h) if r else OWN for r in rows]    # the slide's picture with a number sentence under it
frs = _frs
LETTERS = lambda s="ABC": fr(pick(*s))


def Q(src, q, a, pic, work, tools, goal, steps, why, say, wrong, hands, draw, tier, ask, keep=None):
    p = P(src, q, a, tools, goal, steps, why, say, wrong, hands, draw, svg=pic, work=work, ask=ask, keep=keep)
    p["_r"]["tier"] = tier
    return p



# ------------------------------------------------------------ numbers to 120
def tens(k=0):
    src = "Recognize tens and ones"
    def one(q, n, pic, thing, tool, tier):
        t, o = divmod(n, 10)
        return Q(src, q, f"{t} tens {o} ones; {n}", pic, frs("{B} tens {B} ones", "Number: {B}"), tool, f"how many {thing}", [f"Count the tens: {t}. {t} tens are {10 * t}.", f"Count the ones: {o}.", f"{10 * t} and {o} make {n}. There are {n} {thing}."],
                 "10 ones make 1 ten.", [f"{t} tens are {10 * t}.", f"{o} more ones.", f"There are {n} {thing}."], f"Mixes up the tens and the ones: {o}{t}." if t != o else f"Counts each ten as 1: {t + o}.",
                 [f"Make {t} bundles of 10 sticks. Put {o} more sticks.", f"Count in tens, then count on: {n}."], [f"Draw {t} long lines for the tens.", f"Draw {o} dots for the ones."], tier, "Is each long one worth 1 or 10?",
                 KE(f"{t} tens = {10 * t}", [f"{t} tens = {10 * t}", f"{o} ones = {o}"], f"{10 * t} + {o} = [{n}]"))
    if k: return (one("How many counters are there?", 39, nc(tfn(39, cell=34, per=2)), "counters", [TF(39), BU(39), PV(39)], "Fewer: cover the last frame. Count the full frames first: 10, 20, 30."),
                  one("How many cubes are there?", 97, nc(tens_ones(9, 7, s=26)), "cubes", [BU(97), B10(97), PV(97)], "Pattern first: count in tens to 90. Then count on 7 ones."))
    return (one("How many cubes are there?", 53, nc(tens_ones(5, 3, s=22)), "cubes", [BU(53), B10(53), PV(53)], "Fewer: do 2 tens and 3 ones first. Then 5 tens and 3 ones."),
            one("Ali has 7 bundles of 10 straws. He has 5 more straws. How many straws?", 75, nc(bundles(7, 5, s=1.5)), "straws", [BU(75), ARC(75), PV(75)], "Pattern first: count in tens to 70. Then count on 5 ones."))


def pvchart():
    src = "Use a place value chart"
    def one(q, n, pic, first, tier):
        t, o = divmod(n, 10)
        return Q(src, q, f"{n}", pic, fr("The number is {B}."), [PV(n), B10(n), BU(n)], "the number", [first, f"{t} tens are {10 * t}. {o} ones are {o}.", f"The number is {n}."], "The tens go first. The ones go last.",
                 [f"{t} tens are {10 * t}.", f"{o} ones are {o}.", f"The number is {n}."], f"Writes the ones first: {o}{t}.", [f"Put {t} rods under Tens. Put {o} cubes under Ones.", f"Put number cards under them: {t} and {o}."],
                 ["Draw a Tens and Ones chart.", f"Write {t} under Tens and {o} under Ones."], tier, "Which side is the tens?",
                 KE([f"{t} tens", f"{o} ones"], f"{10 * t} + {o}", f"{10 * t} + {o} = [{n}]"))
    cards = lambda a, b: svg._svg(420, 96, "".join(f'<rect x="{x}" y="6" width="190" height="84" rx="14" fill="{c}" stroke="#222" stroke-width="3" data-cell="0"/><text x="{x + 95}" y="61" font-family="Andika, sans-serif" font-size="38" font-weight="700" text-anchor="middle">{s}</text>' for x, s, c in ((6, a, "#f8cfca"), (224, b, "#fdeebd"))))
    return (one("What number is in the chart?", 49, nc(pvc(4, 9, kind="base10")), "Tens: 4. Ones: 9.", "Fewer: do the tens only first. 4 tens are 10, 20, 30, 40."),
            one("A number has 3 ones and 8 tens. Write the number.", 83, cards("3 ones", "8 tens"), "The tens go first: 8 tens. Then 3 ones.", "Give the first step: write 8 under Tens. Students write the ones."))


def compare(k=0):
    src = "Compare numbers"
    def one(a, b, say1, pic=None, q="Write &lt;, &gt; or =.", left=None, tier=""):
        s = ">" if a > b else "<" if a < b else "="; w = {">": "greater than", "<": "less than", "=": "equal to"}[s]
        pic = pic or nc(svg.side_by_side(tens_ones(*divmod(a, 10), s=15), tens_ones(*divmod(b, 10), s=15), gap=90))
        return Q(src, q, f"{left or a} {s} {b}", pic, fr(f"{left or a} " + "{S}" + f" {b}"), [CMP(a, b), {"k": "base10", "a": a, "b": b, "op": "show", "cols": ["T", "O"]}, NL(min(a, b) // 10 * 10, max(a, b) // 10 * 10 + 10, marks=[a, b], labels="ends") if a != b else PWT(a, a // 10 * 10, a % 10)],
                 "the sign", say1, "The open side of the sign looks at the greater number." if s != "=" else "= means the same number.", ["Look at the tens first.", "Same tens? Look at the ones." if a // 10 == b // 10 else "More tens is a greater number.", f"{a} is {w} {b}."],
                 {">": f"Writes <: the small side must look at {b}.", "<": f"Writes >: the small side must look at {a}.", "=": "Looks only at 30 and 35: says <."}[s], [f"Build {a} and {b} with rods and cubes.", "Look at the rods first. Then look at the cubes."],
                 [f"Draw the tens and ones of {a} and {b}.", "Put a ring around the greater one." if s != "=" else "Match them: they are the same."], tier, "Which has more tens?",
                 KE("", f"{a // 10} tens and {b // 10} tens" if a // 10 != b // 10 else f"{a % 10} ones and {b % 10} ones", f"{left or a} [{s}] {b}"))
    if k: return (one(85, 58, ["85 has 8 tens. 58 has 5 tens.", "8 tens is more than 5 tens.", "So 85 > 58."], tier="Smaller: compare 8 tens and 5 tens first: 80 and 50."),
                  one(35, 35, ["3 tens are 30. 30 and 5 ones make 35.", "Both sides have 3 tens and 5 ones.", "So 30 + 5 = 35."], left="30 + 5", tier="Prerequisite first: build 30 and 5 more. What number is it?"))
    return (one(57, 53, ["Both numbers have 5 tens.", "Look at the ones: 7 is more than 3.", "So 57 > 53."], tier="Smaller: compare 7 and 3 first. Then 57 and 53."),
            one(29, 41, ["29 has 2 tens. 41 has 4 tens.", "2 tens is less than 4 tens.", "So 29 < 41."], tier="Smaller: compare 2 tens and 4 tens first: 20 and 40."))


def count2510():
    src = "Count in 2s, 5s and 10s"
    return (Q(src, "Each hand has 5 fingers. How many fingers are on 7 hands?", "35", hand_row(7), fr("{B} fingers"), [EG(7, 5), NL(0, 35, *[(i, i + 5) for i in range(0, 35, 5)], step=5), BARE(7, 5)], "how many fingers", ["Each hand is 5. Count in 5s.", "5, 10, 15, 20, 25, 30, 35.", "7 hands have 35 fingers."],
              "Every hand has the same number, so we can count in 5s.", ["Count in 5s.", "Say 1 number for each hand.", "There are 35 fingers."], "Counts the hands: 7.", ["7 students hold up 1 hand.", "Count the hands in 5s."], ["Draw 7 hands.", "Write 5, 10, 15 under them."],
              "Fewer: do 3 hands first: 5, 10, 15. Then go on to 7 hands.", "How many fingers are on 1 hand?", KE("5, 10, 15 ...", "5, 10, 15, 20, 25, 30, 35", "7 hands: [35] fingers")),
            Q(src, "Count in 10s. Write the missing numbers.", "47 and 67", track([27, 37, None, 57, None]), "", [NL(27, 67, *[(i, i + 10) for i in range(27, 67, 10)], step=10), {"k": "hundred", "shade": [27, 37, 57], "hide": [47, 67]}, TB(["Number", "10 more"], [["37", "37 + 10 = 47"], ["57", "57 + 10 = 67"]], "57 + 10 = 67. The numbers are [47 and 67].", "10 more: only the tens change.", "The numbers are <b>47 and 67</b>.")], "the 2 missing numbers", ["Count in 10s: each number is 10 more.", "10 more than 37 is 47.", "10 more than 57 is 67."],
              "When we add 10, only the tens digit changes.", ["Add 10 each time.", "The ones stay the same: 7.", "The numbers are 47 and 67."], "Counts in 1s: 27, 37, 38.", ["Build 27 with 2 rods and 7 cubes.", "Add 1 rod each time. Say the number."], ["Draw 2 lines and 7 dots.", "Add 1 line each time."],
              "Pattern first: say 7, 17, 27, 37. What comes next?", "How much more is 37 than 27?", [OWN, GK(["trk", [27, 37, 47, 57, "?"], {"now": 2}]), DONE]))


def hand_row(n):
    """n open hands in a row, 5 fingers on each."""
    def hand(x):
        f = "".join(f'<rect x="{x + 13 + i * 15}" y="{y}" width="12" height="{66 - y}" rx="6" fill="#f2c9a1" stroke="#222" stroke-width="2.2" data-cell="0"/>' for i, y in enumerate((18, 8, 6, 14)))
        return f'<g transform="rotate(-38 {x + 14} 74)"><rect x="{x - 8}" y="66" width="34" height="13" rx="6" fill="#f2c9a1" stroke="#222" stroke-width="2.2" data-cell="0"/></g>' + f + f'<rect x="{x + 11}" y="52" width="61" height="50" rx="14" fill="#f2c9a1" stroke="#222" stroke-width="2.2" data-cell="0"/>'
    return svg._svg(n * 88 + 8, 110, "".join(hand(12 + i * 88) for i in range(n)))


def expanded():
    src = "Write numbers to 100 in expanded form"
    def one(q, n, work, a, st1, last, tier):
        t, o = divmod(n, 10)
        return Q(src, q, a, nc(tens_ones(t, o, s=20)), fr(work), [ARC(n), BAR(n, [10 * t, "?"], o) if "+" in a else PWT(n, 10 * t, o), BU(n)], f"the tens part and the ones part of {n}" if "+" in a else "the number", [st1, f"{t} tens are {10 * t}. {o} ones are {o}.", last],
                 "A number has a tens part and a ones part.", [f"{t} tens are {10 * t}.", f"{o} ones are {o}.", f"{n} is {10 * t} and {o}."], f"Writes {t} + {o}: {t} tens are {10 * t}, not {t}.", [f"Build {n} with {t} rods and {o} cubes.", "Move the rods to one side. Move the cubes to the other side."],
                 [f"Draw {t} lines and {o} dots.", f"Write {10 * t} under the lines and {o} under the dots."], tier, "How many tens are there?", KE("", [f"{t} tens = {10 * t}", f"{o} ones = {o}"], f"{n} = {10 * t} + {o}"))
    return (one("57 = ? + ?. Write the tens and the ones.", 57, "{B} + {B}", "50 + 7", "57 has 5 tens and 7 ones.", "So 57 = 50 + 7.", "Partly done: write 50 first. Students write the ones part."),
            one("Write the number.", 79, "9 + 70 = {B}", "79", "There are 7 tens and 9 ones.", "So 9 + 70 = 79.", "Give the first step: put the 7 tens first. Then count on 9."))


# ------------------------------------------------------------ adding and subtracting
def story_pic(a, b, ka, kb=None, per=5, s=46):
    return nc(svg.side_by_side(group(ka, a, s=s, per=per), group(kb or ka, b, s=s, per=per), gap=60))


def ten_keep(a, b, last):
    n = 10 - a
    return [GK(["tf", a, n, {"f": 1}], ["eq", f"{a} + {n} = 10"]), GK(["tf", a, n, {"f": 1}], ["eq", f"{b} = {n} + {b - n}"]), GK(["tf", a, b], ["eq", last])]


def make10(k=0):
    src = "Add by making 10"
    def one(q, a, b, pic, work, unit, tier):
        x, y = max(a, b), min(a, b); n = 10 - x; s = a + b
        return Q(src, q, f"{s}" + (f" {unit}" if unit else ""), pic, work, [TF(x, y), NL(0, 20, (x, 10), (10, s)), BAR("?", [a, b], s) if unit else PWT(y, n, y - n)], f"how many {unit} there are" if unit else f"{a} + {b}", [f"{x} needs {n} more to make 10.", f"Break apart {y}: {n} and {y - n}.", f"10 + {y - n} = {s}. So {a} + {b} = {s}."],
                 "It is easy to add to 10.", ["Make 10 first.", f"{x} and {n} make 10.", f"{a} and {b} make {s}."], f"Stops at 10: forgets the {y - n} that are left.", [f"Put {x} red counters in a ten frame. Take {y} yellow counters.", "Fill the ten frame first. Count the rest."], [f"Draw a ten frame with {x} dots.", f"Draw {y} more. Fill the frame first."],
                 tier, f"What does {x} need to make 10?", ten_keep(x, y, f"{a} + {b} = [{s}]"))
    if k: return (one("Add. Make 10 first.", 7, 4, nc(two_frames(7, 4, cell=44)), fr("7 + 4 = {B}"), "", "Partly done: put 3 yellow counters in the first frame. How many are left?"),
                  one("3 birds sit in a tree. 9 more birds come. How many birds are there now?", 3, 9, story_pic(3, 9, "bird"), fr("{B} birds"), "birds", "Point to the greater number: 9. Start with 9 and make 10."))
    return (one("Add. Make 10 first.", 9, 7, nc(two_frames(9, 7, cell=44)), fr("9 + 7 = {B}"), "", "Partly done: put 1 yellow counter in the first frame. How many are left?"),
            one("Sara has 5 red balls and 8 blue balls. How many balls does Sara have?", 5, 8, nc(svg.side_by_side(group("ball", 5, s=46, col="#d62828"), group("ball", 8, s=46, col="#2f6fd1"), gap=60)), fr("{B} balls"), "balls", "Point to the greater number: 8. Start with 8 and make 10."))


def sub10(k=0):
    src = "Subtract across 10"
    def one(q, w, p, pic, work, unit, left, tier):
        o = w - 10; r = w - p
        return Q(src, q, f"{r}" + (f" {unit}" if unit else ""), pic, work, [{"k": "tenframe", "count": 10, "frames": 2, "count2": o}, NL(0, 20, (w, 10), (10, r)), BAR(w, [p, "?"], r) if unit else PWT(p, o, p - o)], left or f"{w} − {p}", [f"Take away {o} to get to 10.", f"Break apart {p}: {o} and {p - o}. Take away {p - o} more.", f"10 − {p - o} = {r}. So {w} − {p} = {r}."],
                 "It is easy to subtract from 10.", ["Get to 10 first.", f"Then take away {p - o} more.", f"{w} − {p} = {r}."], f"Stops at 10: takes away only {o}.", [f"Put {w} counters in 2 ten frames.", f"Take away {o} first. Then take away {p - o} more. Count what is left."], [f"Draw 2 ten frames with {w} dots.", f"Cross out {p} dots. Start with the second frame."],
                 tier, "How many do we take away to get to 10?", [GK(["tf", w, 0, {"x": o}], ["eq", f"{w} − {o} = 10"]), GK(["tf", w, 0, {"x": o}], ["eq", f"{p} = {o} + {p - o}"]), GK(["tf", w, 0, {"x": p}], ["eq", f"{w} − {p} = [{r}]"])])
    if k: return (one("Subtract. Get to 10 first.", 13, 8, nc(tfn(13, cell=44, per=2)), fr("13 − 8 = {B}"), "", "", "Give the first step: cross out 3. Now there are 10."),
                  one("Noor has 11 pears. Noor gives away 5 pears. How many pears are left?", 11, 5, nc(group("pear", 11, s=50, per=6)), fr("{B} pears"), "pears", "how many pears are left", "Smaller: 6 pears take away 5 first. Then 11 pears take away 5."))
    return (one("Subtract. Get to 10 first.", 13, 5, nc(tfn(13, cell=44, per=2)), fr("13 − 5 = {B}"), "", "", "Give the first step: cross out 3. Now there are 10."),
            one("15 frogs sit on a rock. 9 frogs hop away. How many frogs are left?", 15, 9, nc(group("frog", 15, s=48, per=5)), fr("{B} frogs"), "frogs", "how many frogs are left", "Give the first step: take away 5. Now there are 10 frogs."))


def join():
    src = "Word problems: join and take away"
    return (Q(src, "7 children play. 9 more children come. How many children are there now?", "16 children", story_pic(7, 9, "child"), fr("{B} children"), [BAR("?", [7, 9], 16), NL(0, 20, (7, 16), marks=[7]), TF(9, 7)], "how many children there are now", ["More children come, so we add.", "Write 7 + 9.", "7 + 9 = 16. There are 16 children now."],
              "More come, so the number gets bigger.", ["More come. We add.", "7 + 9 = 16.", "There are 16 children now."], "Subtracts: 9 − 7 = 2.", ["7 students stand up. 9 more students come.", "Count all of them."], ["Draw 7 dots. Draw 9 more dots.", "Count on from 9."], "Smaller: 2 children play. 3 more come. Then 7 and 9.", "Do more come, or do some go away?",
              KE("", "7 + 9 = ?", "7 + 9 = [16]")),
            Q(src, "17 birds are in a tree. 8 birds fly away. How many birds are left?", "9 birds", nc(group("bird", 17, s=48, per=6)), fr("{B} birds"), [BAR(17, [8, "?"], 9), NL(0, 20, (17, 9), marks=[17]), {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}], "how many birds are left", ["Birds fly away, so we subtract.", "Write 17 − 8.", "17 − 8 = 9. 9 birds are left."],
              "Some go away, so the number gets smaller.", ["Birds fly away. We subtract.", "17 − 8 = 9.", "9 birds are left."], "Adds: 17 + 8 = 25.", ["Put out 17 counters.", "Take away 8. Count what is left."], ["Draw 17 dots.", "Cross out 8. Count the rest."], "Smaller: 7 birds, 3 fly away. Then 17 birds, 8 fly away.", "Do more come, or do some go away?",
              [OWN, with_eq(OWN, "17 − 8 = ?"), GK(["tf", 17, 0, {"x": 8}], ["eq", "17 − 8 = [9]"])]))


def factfam():
    src = "Fact families - addition and subtraction bonds within 20"
    return (Q(src, "8 + 9 = 17. Write the 2 subtraction facts.", "17 − 8 = 9; 17 − 9 = 8", PW(17, [8, 9], r=50), frs("17 − 8 = {B}", "17 − 9 = {B}"), [PWT(17, 8, 9), TF(8, 9), {"k": "factfamily", "whole": 17, "parts": [8, 9]}], "the 2 subtraction facts", ["17 is the whole. 8 and 9 are the parts.", "Take away 8. The other part is left: 17 − 8 = 9.", "Take away 9. The other part is left: 17 − 9 = 8."],
              "Whole take away 1 part leaves the other part.", ["17 is the whole.", "17 − 8 = 9.", "17 − 9 is 8."], "Writes 8 − 17: puts a part first.", ["Make a tower of 8 red cubes and 9 blue cubes: 17.", "Take off the red cubes. Then take off the blue cubes."], ["Draw the whole on top: 17.", "Draw the 2 parts under it: 8 and 9."], "Partly done: write 17 − 8 = 9. Students do only 17 − 9.", "Which number is the whole?",
              KE("8 + 9 = 17", "17 − 8 = [9]", ["17 − 8 = 9", "17 − 9 = [8]"])),
            Q(src, "Find the 2 missing numbers.", "9; 9", svg.bar_model([5, 9], whole=14, unit=26, h=54, fs=32), frs("5 + {B} = 14", "14 − 5 = {B}"), [PWT(14, 5, 9), TF(9, 5), {"k": "factfamily", "whole": 14, "parts": [5, 9]}], "the missing numbers", ["14 is the whole. 5 and 9 are the parts.", "5 and 9 make 14, so 5 + 9 = 14.", "Take away 5 from 14. 9 is left: 14 − 5 = 9."],
              "The same 3 numbers make adding and subtracting facts.", ["14 is the whole.", "5 + 9 = 14.", "14 − 5 is 9."], "Adds 14 + 5 = 19: the whole is 14.", ["Make a tower of 5 red cubes and 9 blue cubes: 14.", "Take off the 5 red cubes. Count the blue cubes."], ["Draw the whole on top: 14.", "Draw the 2 parts under it: 5 and 9."], "Smaller: use 3, 4 and 7 first. Then 5, 9 and 14.", "Which number is the whole?",
              KE("", "5 + [9] = 14", ["5 + 9 = 14", "14 − 5 = [9]"])))


def put():
    src = "Word problems: put together and take apart"
    return (Q(src, "There are 7 cats and 8 dogs. How many animals are there in all?", "15 animals", story_pic(7, 8, "cat", "dog"), fr("{B} animals"), [BAR("?", [7, 8], 15), NL(0, 20, (7, 15), marks=[7]), TF(8, 7)], "how many animals there are in all", ["We put the 2 groups together, so we add.", "Write 7 + 8.", "7 + 8 = 15. There are 15 animals in all."],
              "In all means both groups together.", ["Put the 2 groups together.", "7 + 8 = 15.", "There are 15 animals in all."], "Counts only the dogs: 8.", ["Put 7 red counters and 8 blue counters on the desk.", "Push them together. Count all."], ["Draw 7 dots and 8 dots.", "Draw a ring around all of them."], "Smaller: 2 cats and 3 dogs first. Then 7 cats and 8 dogs.", "Do we put together or take apart?",
              KE("", "7 + 8 = ?", "7 + 8 = [15]")),
            Q(src, "There are 13 cars. 4 cars are red. The rest are blue. How many cars are blue?", "9 cars", svg.bar_model([(4, "4 red"), (9, "? blue")], whole="13 cars", unit=36, h=60, fs=30), fr("{B} blue cars"), [BAR(13, [4, "?"], 9), NL(0, 20, (4, 13), marks=[4, 13]), PWT(13, 4, "?")], "how many cars are blue", ["13 is the whole. 4 is 1 part.", "Find the other part: 13 − 4.", "13 − 4 = 9. 9 cars are blue."],
              "Whole take away 1 part leaves the other part.", ["13 is the whole.", "Take away the 4 red cars.", "9 cars are blue."], "Adds: 13 + 4 = 17.", ["Put out 13 cubes. Move 4 cubes to one side.", "Count the rest."], ["Draw a bar. Write 13 on top.", "Write 4 in 1 part. Find the other part."], "Give the first step: count on from 4 to 13. Count the jumps.", "Do we know the whole?",
              KE("4 + ? = 13", "13 − 4 = ?", "13 − 4 = [9]", h=170)))


# ------------------------------------------------------------ shapes and parts
G_TRI, G_SQ, G_PENT, G_HEX, G_KITE, G_RECT = [[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [3, 1], [2, 4], [1, 1]], [[0, 0], [4, 0], [4, 2], [0, 2]]


def sides():
    src = "Count sides on 2D shapes"
    return (Q(src, "How many sides does this shape have?", "5 sides", pic((HOUSE, "blue"), size=170, write=False), fr("{B} sides"), [SH2("sides", {"name": "pentagon", "regular": False}), GEO("sides", G_PENT), CNT(5)], "how many sides the shape has", ["Start at 1 side. Make a mark on it.", "Go around the shape: 1, 2, 3, 4, 5.", "The shape has 5 sides."],
              "A side is a straight line. Count each side 1 time.", ["Mark the first side.", "Go all the way around.", "The shape has 5 sides."], "Counts the first side 2 times: 6.", ["Make the shape with sticks.", "Count the sticks."], ["Draw the shape.", "Write 1, 2, 3 ... on the sides."], "Fewer: count the sides of a triangle first: 3.", "Where do we start to count?",
              [GK(["sh", [[0, 45], [50, 0], [100, 45], [100, 100], [0, 100]], {"c": "b", "z": 190}]), GK(["sh", [[0, 45], [50, 0], [100, 45], [100, 100], [0, 100]], {"c": "b", "z": 190, "n": 1}]), GK(["sh", [[0, 45], [50, 0], [100, 45], [100, 100], [0, 100]], {"c": "b", "z": 170, "n": 1}], ["eq", "[5] sides"])]),
            Q(src, "Which shape has 3 sides?", "C", lpics((KITE, "pink"), (HEX, "green"), (SLIM_TRI, "yellow")), LETTERS(), [TB(["Shape", "Sides"], [["A", "4 sides"], ["B", "6 sides"], ["C", "3 sides"]], "C has 3 sides. The answer is [C].", "A triangle has 3 sides.", "<b>C</b> has 3 sides."), BOX("Which shape has [3 sides]?", [("A", 1, "A has 4 sides"), ("B", 1, "B has 6 sides"), ("C", 0, "C has 3 sides")], ["3 sides", "not 3 sides"], "C", "Count each side 1 time.", "<b>C</b> has 3 sides."), GEO("sides", G_KITE, G_HEX, G_TRI)], "the shape with 3 sides", ["Count the sides of each shape.", "A has 4 sides. B has 6 sides.", "C has 3 sides. The answer is C."],
              "A shape with 3 straight sides is a triangle.", ["Count the sides.", "3 sides: a triangle.", "The answer is shape C."], "Picks B: does not count the sides.", ["Make each shape with sticks.", "Find the shape with 3 sticks."], ["Mark each side.", "Write the number of sides under the shape."], "Choice of 2: look at only A and C. Count the sides.", "How many sides do we look for?",
              [OWN, OWN, DONE]))


def faces():
    src = "Count faces on 3D shapes"
    return (Q(src, "How many faces does this box have?", "6 faces", nc(solid("cuboid", size=170, color="green")), fr("{B} faces"), [SH3("faces", "cuboid"), {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides"], "task": {"t": "faces", "solid": "rectangular prism green"}}, CNT(6, 3)], "how many faces the box has", ["Count the top and the bottom: 2 faces.", "Count the 4 faces around the box.", "2 + 4 = 6. The box has 6 faces."],
              "A face is a flat part. Some faces are at the back.", ["Top and bottom: 2 faces.", "4 faces go around.", "The box has 6 faces."], "Counts only the faces we can see: 3.", ["Take a real box. Put a sticker on each face.", "Count the stickers."], ["Draw the 6 faces of an open box.", "Write 1 to 6 on them."], "Give the first step: the top and the bottom are 2 faces.", "Can we see all the faces?",
              KE("2 faces", "2 + 4", "2 + 4 = [6]")),
            Q(src, "Huda puts 1 sticker on each face. How many stickers are there?", "5 stickers", nc(solid("prism", size=120, color="orange")), fr("{B} stickers"), [TB(["Face", "How many"], [["triangle", "2"], ["rectangle", "3"], ["all", "5"]], "2 + 3 = [5]. There are 5 stickers.", "Count the flat faces.", "There are <b>5</b> faces."), CNT(5), PWT("?", 2, 3, answer=5)], "how many faces the block has", ["Count the triangles: 2 faces.", "Count the rectangles: 3 faces.", "2 + 3 = 5. There are 5 stickers."],
              "Count the front, the back and all the sides.", ["2 triangle faces.", "3 rectangle faces.", "There are 5 stickers."], "Counts only the faces we can see.", ["Take a real block like this. Put a sticker on each face.", "Count the stickers."], ["Draw 2 triangles and 3 rectangles.", "Count the shapes."], "Give the first step: the front and the back are 2 triangles.", "What shapes are the faces?",
              KE("2 triangles", "2 + 3", "2 + 3 = [5]")))


def equalparts():
    src = "Equal and unequal parts"
    return (Q(src, "Which shape has equal parts?", "B", labeled([rect_parts([1, 3], w=150, h=110), rect_parts([1, 1, 1], w=150, h=110), circle_parts([120, 60, 180], r=60)], gap=60), LETTERS(), [TB(["Shape", "The parts"], [["A", "not the same size"], ["B", "the same size"], ["C", "not the same size"]], "Only B has equal parts. The answer is [B].", "Equal means the same size.", "<b>B</b> has equal parts."), BOX("Are the parts [the same size]?", [("A", 1, "A has a small part and a big part"), ("B", 0, "B has 3 parts of the same size"), ("C", 1, "C has small parts and a big part")], ["equal parts", "not equal"], "B", "Equal means the same size.", "<b>B</b> has equal parts."), PART("rectangle", 3, 0)], "the shape with equal parts", ["Equal parts are all the same size.", "A and C have small parts and big parts.", "B has 3 equal parts. The answer is B."],
              "Equal means the same size.", ["Equal parts: the same size.", "Look at every part.", "The answer is shape B."], "Picks A: it has 2 parts, but 1 part is bigger.", ["Cut out the parts.", "Put 1 part on top of the other. Do they match?"], ["Draw a rectangle.", "Draw lines to make 3 parts of the same size."], "Choice of 2: look at only A and B. Which parts match?", "Are all the parts the same size?",
              [OWN, OWN, DONE]),
            Q(src, "A pizza is cut into equal parts. How many equal parts are there?", "6 parts", circle_parts([60] * 6, r=100), fr("{B} equal parts"), [PART("circle", 6, 0), {"k": "fractioncircles", "den": 6, "shaded": 0}, CNT(6, 3)], "how many equal parts there are", ["All the parts are the same size.", "Make a mark on each part: 1, 2, 3, 4, 5, 6.", "There are 6 equal parts."],
              "Count each part 1 time.", ["The parts are the same size.", "Count each part.", "There are 6 equal parts."], "Counts the lines: 3.", ["Put 1 counter on each part.", "Count the counters."], ["Draw the circle and the lines.", "Write 1 to 6 in the parts."], "Fewer: count half of the pizza first: 3 parts. Then go on.", "Are the parts the same size?",
              [OWN, GK(["pie", [[0, 6, "1, 2, 3, 4, 5, 6"]]]), with_eq(OWN, "[6] equal parts")]))


def partswhole():
    src = "Introduction to parts and whole"
    return (Q(src, "Which number is the whole?", "15", svg.bar_model([6, 9], whole=15, unit=29, h=62, fs=34), choices(["6", "9", "15"]), [PWT(15, 6, 9), {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [6, 9]}, {"k": "partmat", "whole": 15, "parts": [6, 9], "start": "whole"}], "the whole", ["The long bar is all of it. That is the whole.", "The short bars are the parts: 6 and 9.", "6 and 9 make 15. The whole is 15."],
              "The whole is all the parts together.", ["The whole is all of it.", "The parts are 6 and 9.", "The whole is 15."], "Picks 9: it is a part.", ["Make a tower of 6 red cubes and 9 blue cubes.", "The tower is the whole. Each color is a part."], ["Draw 1 long bar.", "Draw the 2 parts under it."], "Choice of 2: is the whole 15 or 9? Point to the long bar.", "Which bar is all of it?",
              KE("", "6 + 9", "6 + 9 = [15]", h=190)),
            Q(src, "Write the 2 parts.", "4 and 7", PW(11, [4, 7], r=54), fr("{B} and {B}"), [TB(["Name", "Number"], [["whole", "11"], ["part", "4"], ["part", "7"]], "The parts are [4 and 7].", "The parts make the whole.", "The parts are <b>4 and 7</b>."), {"k": "partmat", "whole": 11, "parts": [4, 7], "start": "whole"}, {"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [4, 7]}], "the 2 parts", ["The top circle is the whole: 11.", "The 2 circles under it are the parts.", "The parts are 4 and 7."],
              "The parts together make the whole.", ["11 is the whole.", "The parts make the whole.", "The parts are 4 and 7."], "Writes 11: it is the whole.", ["Put 11 counters in the top circle.", "Move them to the 2 parts: 4 and 7."], ["Draw 1 circle on top. Draw 2 circles under it.", "Write the numbers."], "Give the first step: cover the whole, 11. What numbers do you see?", "Which number is the whole?",
              KE("", "11 = 4 + 7", "[4] and [7]")))


def sort2():
    src = "Sort 2D shapes"
    return (Q(src, "Which shape is not a triangle?", "C", lpics((SCALENE, "green"), (TRI_R, "yellow"), (SAM4, "pink")), LETTERS(), [TB(["Shape", "Sides"], [["A", "3 sides"], ["B", "3 sides"], ["C", "4 sides"]], "C has 4 sides. The answer is [C].", "A triangle has 3 sides.", "<b>C</b> is not a triangle."), BOX("Is it a [triangle]?", [("A", 0, "A has 3 sides"), ("B", 0, "B has 3 sides"), ("C", 1, "C has 4 sides")], ["triangle", "not a triangle"], "C", "A triangle has 3 sides.", "<b>C</b> is not a triangle."), BARS([("A", 3), ("B", 3), ("C", 4)], "C has 4 sides. The answer is [C].", "A triangle has 3 sides.", "<b>C</b> is not a triangle.", 5)], "the shape that is not a triangle", ["Count the sides of each shape.", "A and B have 3 sides. They are triangles.", "C has 4 sides. The answer is C."],
              "A triangle has 3 straight sides.", ["Count the sides.", "A triangle has 3 sides.", "The answer is shape C."], "Picks A: it is thin, but it has 3 sides.", ["Make the shapes with sticks.", "Put the shapes with 3 sticks together."], ["Mark each side.", "Write the number of sides under each shape."], "Fewer: count the sides of A and C only. Which has 3 sides?", "How many sides does a triangle have?",
              [OWN, OWN, DONE]),
            Q(src, "How many shapes have 4 sides?", "3 shapes", nc(pics([(RECT, "yellow"), (PENT, "blue"), (PARA, "green"), (TRI, "pink"), (SQUARE, "orange")], size=100, per=5, letters=False, write=False)), fr("{B} shapes"), [TB(["Color", "Sides"], [["yellow", "4"], ["blue", "5"], ["green", "4"], ["pink", "3"], ["orange", "4"]], "Count the 4s. [3] shapes have 4 sides.", "Count the shapes with 4 sides.", "<b>3</b> shapes have 4 sides."), SORTR(["rectangle", "pentagon", "parallelogram", "triangle", "square"], ["4 sides", "not 4 sides"], [0, 1, 0, 1, 0]), CNT(3)], "how many shapes have 4 sides", ["Count the sides of each shape: 4, 5, 4, 3, 4.", "Put a ring around each shape with 4 sides.", "3 shapes have 4 sides."],
              "Look at the sides. Do not look at the color or the size.", ["Count the sides.", "Ring the shapes with 4.", "3 shapes have 4 sides."], "Counts only the square and the rectangle: 2.", ["Make each shape with sticks.", "Make a group for 4 sticks."], ["Write the number of sides under each shape.", "Count the 4s."], "Fewer: look at the first 3 shapes. Which have 4 sides?", "What do we count: sides or shapes?",
              KE("4, 5, 4, 3, 4", "[4], 5, [4], 3, [4]", "[3] shapes")))


# ------------------------------------------------------------ measuring, time and data
def oclock():
    src = "O'clock and half past"
    return (Q(src, "What time is it?", "9 o’clock", nc(clk(9, 0, r=130)), fr("{B} o’clock"), [CLOCK("9:00", digital=True), {"k": "clock", "time": "9:00", "digital": False, "hands": True}, TB(["Hand", "It is on"], [["long hand", "12"], ["short hand", "9"], ["time", "9 o’clock"]], "It is [9 o’clock].", "The long hand on 12 means o’clock.", "It is <b>9 o’clock</b>.")], "the time on the clock", ["The long hand is on 12. So it is o’clock.", "The short hand is on 9.", "It is 9 o’clock."],
              "The long hand on 12 means o’clock.", ["Long hand on 12: o’clock.", "The short hand shows the hour.", "It is 9 o’clock."], "Says 12 o’clock: reads the long hand.", ["Take a clock with hands. Put the long hand on 12.", "Put the short hand on 9."], ["Draw a clock.", "Draw the long hand to 12 and the short hand to 9."], "Give the first step: the long hand is on 12, so we say o’clock.", "Where is the long hand?",
              KE("long hand: 12", "short hand: 9", "[9] o’clock")),
            Q(src, "What time is it?", "half past 3", nc(clk(3, 30, r=130)), fr("half past {B}"), [CLOCK("3:30", digital=True), {"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "timeline", "start": "3:00", "end": "3:30", "ticks": 5, "clock": True}], "the time on the clock", ["The long hand is on 6. So it is half past.", "The short hand is past 3. It is not at 4 yet.", "It is half past 3."],
              "The long hand on 6 means half past.", ["Long hand on 6: half past.", "The short hand is past 3.", "It is half past 3."], "Says half past 4: the short hand is not at 4 yet.", ["Set a clock to 3 o’clock.", "Move the long hand half way around, to 6."], ["Draw a clock.", "Draw the long hand to 6. Draw the short hand between 3 and 4."], "Choice of 2: half past 3 or half past 4? Which number did it pass?", "Where is the long hand?",
              KE("long hand: 6", "short hand: past 3", "half past [3]")))


def tallies():
    src = "Make tally charts"
    c, v = ["red", "blue", "green"], [7, 13, 4]
    return (Q(src, "How many tally marks are there?", "19", tally(19, h=80, step=20, gx=34), fr("{B}"), [{"k": "tally", "n": 19, "hide": True}, CNT(19), NL(0, 20, (0, 5), (5, 10), (10, 15), (15, 19))], "how many tally marks there are", ["Each group with a line across is 5.", "Count the groups in 5s: 5, 10, 15.", "Count on 4 more: 16, 17, 18, 19. There are 19."],
              "Groups of 5 are fast to count.", ["Count in 5s: 5, 10, 15.", "Count on 4 more.", "There are 19 marks."], "Counts each group as 4: misses the line across.", ["Make groups of 5 sticks. 1 stick goes across.", "Count in 5s, then in 1s."], ["Draw 1 mark for each thing.", "Draw mark 5 across the group."], "Fewer: count 1 group and 4 marks first: 5, 6, 7, 8, 9.", "How many marks are in 1 full group?",
              KE("1 group = 5", "5, 10, 15", "15 + 4 = [19]")),
            Q(src, "The chart shows shirts. How many more shirts are blue than red?", "6 more", dtable(["Color", "Tally"], [[a, ("t", b)] for a, b in zip(c, v)], widths=[150, 270], rh=66), fr("{B} more"), [TAL(c, v), CUBE(13, 7), BARC("blue", 13, "red", 7, 6)], "how many more shirts are blue", ["Count the marks. Blue has 13. Red has 7.", "How many more? Find 13 − 7.", "13 − 7 = 6. There are 6 more blue shirts."],
              "How many more means find the difference.", ["Blue has 13. Red has 7.", "Find the difference.", "There are 6 more blue shirts."], "Adds: 13 + 7 = 20.", ["Make a tower of 13 cubes and a tower of 7 cubes.", "Put them side by side. Count the extra cubes."], ["Draw 13 dots in a row. Draw 7 dots under them.", "Count the dots with no partner."], "Give the first step: write 13 for blue and 7 for red.", "Which 2 rows do we need?",
              [with_eq(OWN, "13 and 7"), with_eq(OWN, "13 − 7 = ?"), with_eq(OWN, "13 − 7 = [6]")]))


def tables():
    src = "Tables"
    c, v = ["milk", "juice", "water"], [11, 5, 9]
    t = lambda h, c, v: dtable([h, "Children"], [list(x) for x in zip(c, v)], widths=[190, 170], rh=54)
    c2, v2 = ["bus", "car", "walk"], [3, 9, 5]
    return (Q(src, "How many more children like milk than juice?", "6 more", t("Drink", c, v), fr("{B} more"), [TAB("Drink", "Children", c, v), BARC("milk", 11, "juice", 5, 6), CUBE(11, 5)], "how many more children like milk", ["Find the rows. Milk is 11. Juice is 5.", "How many more? Find 11 − 5.", "11 − 5 = 6. 6 more children like milk."],
              "How many more means find the difference.", ["Milk is 11. Juice is 5.", "Find the difference.", "6 more children like milk."], "Adds: 11 + 5 = 16.", ["Make a tower of 11 cubes and a tower of 5 cubes.", "Count the extra cubes."], ["Put a finger on milk. Slide across to 11.", "Do the same for juice."], "Fewer: read only the milk row first. How many children?", "Which 2 rows do we need?",
              [with_eq(OWN, "11 and 5"), with_eq(OWN, "11 − 5 = ?"), with_eq(OWN, "11 − 5 = [6]")]),
            Q(src, "How many children are there in all?", "17 children", t("How", c2, v2), fr("{B} in all"), [TAB("How", "Children", c2, v2), BAR("?", [3, 9, 5], 17), NL(0, 20, (0, 9), (9, 12), (12, 17))], "how many children there are in all", ["Read the 3 numbers: 3, 9 and 5.", "In all means add: 9 + 3 = 12.", "12 + 5 = 17. There are 17 children in all."],
              "In all means we add every row.", ["Add all 3 rows.", "9 + 3 = 12.", "There are 17 children in all."], "Reads only 1 row: 9.", ["Take 3 red, 9 blue and 5 yellow counters.", "Count all of them."], ["Draw dots for each row.", "Count all the dots."], "Partly done: give 9 + 3 = 12. Students add 5 more.", "Do we need 1 row or all the rows?",
              [with_eq(OWN, "3, 9, 5"), with_eq(OWN, "9 + 3 = 12"), with_eq(OWN, "12 + 5 = [17]")]))


def objects_long():
    src = "Measure length using objects"
    return (Q(src, "How many cubes long is the ribbon?", "9 cubes", nc(hm("ribbon", 9, color="#e78ac3")), fr("{B} cubes"), [UM(("ribbon", 9)), {"k": "cube", "n": 9}, NL(0, 10, *ones(0, 9))], "how long the ribbon is", ["The cubes start and stop with the ribbon.", "Count the cubes: 1, 2, 3, 4, 5, 6, 7, 8, 9.", "The ribbon is 9 cubes long."],
              "The cubes touch. There are no gaps.", ["Start at the end.", "Count each cube.", "It is 9 cubes long."], "Counts the first cube 2 times: 10.", ["Put real cubes under a ribbon. No gaps.", "Count the cubes."], ["Draw a line for the ribbon.", "Draw boxes under it. Count the boxes."], "Fewer: count a ribbon of 4 cubes first. Then 9 cubes.", "Where do we start to count?",
              KE("", "1, 2, 3, 4, 5, 6, 7, 8, 9", "[9] cubes long")),
            Q(src, "The brush is as long as these paper clips. How many paper clips long is it?", "5 paper clips", clip_row(5), fr("{B} paper clips"), [TF(5), NL(0, 10, *ones(0, 5)), CNT(5)], "how long the brush is", ["The clips start and stop with the brush.", "Count the clips: 1, 2, 3, 4, 5.", "The brush is 5 paper clips long."],
              "All the clips are the same size.", ["The clips touch.", "Count each clip.", "It is 5 paper clips long."], "Starts to count at 0: 4.", ["Put real paper clips under a brush.", "Count the paper clips."], ["Draw a line for the brush.", "Draw 5 clips under it."], "Fewer: count 2 clips first. Then go on to the end.", "Do the clips have gaps?",
              KE("", "1, 2, 3, 4, 5", "[5] paper clips long")))


def clip_row(n, L=96):
    """a brush with n paper clips under it, end to end."""
    x0 = 16; W = n * L
    b = (f'<rect x="{x0}" y="26" width="{W * .62:.0f}" height="20" rx="9" fill="#d9a066" stroke="#222" stroke-width="2.6" data-cell="0"/><rect x="{x0 + W * .62:.0f}" y="20" width="{W * .1:.0f}" height="32" fill="#c0c7ce" stroke="#222" stroke-width="2.6" data-cell="0"/>'
         f'<path d="M{x0 + W * .72:.0f} 20H{x0 + W * .86:.0f}Q{x0 + W} 26 {x0 + W} 36Q{x0 + W} 48 {x0 + W * .86:.0f} 52H{x0 + W * .72:.0f}Z" fill="#7c4dbc" stroke="#222" stroke-width="2.6"/>'
         + "".join(f'<line x1="{x}" y1="54" x2="{x}" y2="74" stroke="#d62828" stroke-width="2.4" stroke-dasharray="5 4"/>' for x in (x0, x0 + W)))
    for i in range(n):
        x = x0 + i * L + 2; e = x + L - 4
        b += f'<path data-clip="1" d="M{x + 24} 88H{e - 13}A11 11 0 0 1 {e - 13} 110H{x + 15}A15 15 0 0 1 {x + 15} 80H{e - 18}" transform="translate(0 0)" fill="none" stroke="#1f5fbf" stroke-width="5" stroke-linecap="round"/>'
    return svg._svg(W + 32, 122, b)


def blockgraph():
    src = "Block diagrams"
    c, v = ["cat", "dog", "bird"], [5, 9, 3]; c2, v2 = ["apple", "banana", "grape"], [4, 7, 5]
    b = lambda c, v: nc(blocks(c, v, top=10, cw=110, bh=27, fs=26))
    return (Q(src, "How many children like dogs?", "9 children", b(c, v), fr("{B} children"), [CHART(c, v), TAL(c, v), TB(["Pet", "Children"], [["cat", "5"], ["bird", "3"], ["dog", "9"]], "[9] children like dogs.", "Read the row for dog.", "<b>9</b> children like dogs.")], "how many children like dogs", ["Find the word dog.", "Go up to the top of the blocks.", "Look across to the number: 9. 9 children like dogs."],
              "1 block is 1 child.", ["Find the word dog.", "Go up to the top.", "9 children like dogs."], "Reads 10: looks at the top of the graph.", ["Make a tower of cubes for each animal.", "Count the cubes for dog."], ["Put a finger on dog. Go up.", "Look across to the number."], "Point to 1 block at a time for dog. Count them.", "What does 1 block show?",
              [with_eq(OWN, "dog", h=300), with_eq(OWN, "count up", h=300), with_eq(OWN, "[9] children", h=300)]),
            Q(src, "How many children chose banana or grape?", "12 children", b(c2, v2), fr("{B} children"), [CHART(c2, v2), BAR("?", [7, 5], 12), NL(0, 20, (0, 7), (7, 12))], "how many children chose banana or grape", ["Read banana: 7. Read grape: 5.", "Put the 2 groups together: 7 + 5.", "7 + 5 = 12. 12 children chose them."],
              "Put the 2 groups together to find how many.", ["Banana is 7. Grape is 5.", "Add the 2 numbers.", "12 children chose them."], "Finds the difference: 7 − 5 = 2.", ["Make a tower of 7 cubes and a tower of 5 cubes.", "Put them together. Count all."], ["Draw 7 dots and 5 dots.", "Count all the dots."], "Partly done: write 7 for banana. Students read grape and add.", "Which 2 fruits do we need?",
              [with_eq(OWN, "7 and 5", h=300), with_eq(OWN, "7 + 5 = ?", h=300), with_eq(OWN, "7 + 5 = [12]", h=300)]))


# ------------------------------------------------------------ days 6 to 10
YN = lambda ask, good, items, ans, why, echo: BOX(ask, [(l, 0 if ok else 1, w) for l, ok, w in items], [good, "not " + good], ans, why, echo)


def count120():
    src = "Count on to 120"
    def one(vals, steps, say, a, miss, tier, wrong):
        lo, hi = vals[0], vals[-1]; full = list(range(lo, hi + 1))
        return Q(src, "Count on. Write the missing numbers.", a, track([None if v in miss else v for v in vals]), "", [NL(lo, hi, *ones(lo, hi)), {"k": "numbertrack", "from": lo, "to": hi, "hide": miss}, TB(["Number", "Next number"], [[f"{m - 1}", f"{m}"] for m in miss], f"The numbers are [{miss[0]} and {miss[1]}].", "Count on: 1 more each time.", f"The numbers are <b>{miss[0]} and {miss[1]}</b>.")],
                 "the 2 missing numbers", steps, "Each number is 1 more.", say, wrong, [f"Build {lo} with rods and cubes.", "Add 1 cube each time. Say the number."], ["Draw 5 boxes.", "Write 1 number in each box. Say them."], tier, f"What number comes after {miss[0] - 1}?",
                 [OWN, GK(["trk", full[:full.index(miss[0]) + 1] + ["?"] * (len(full) - full.index(miss[0]) - 1), {"now": full.index(miss[0])}]), DONE])
    return (one([97, 98, 99, 100, 101], ["Start at 97. Count on in 1s.", "After 98 comes 99.", "After 99 comes 100. The numbers are 99 and 100."], ["Count on in 1s.", "After 99 comes 100.", "The numbers are 99 and 100."], "99 and 100", [99, 100], "Pattern first: say 7, 8, 9, 10. Then 97, 98, 99, 100.", "Writes 99 and 910: after 99 comes 100."),
            one([113, 114, 115, 116, 117], ["Start at 113. Count on in 1s.", "After 113 comes 114.", "After 115 comes 116. The numbers are 114 and 116."], ["Count on in 1s.", "Say 113, 114, 115.", "The numbers are 114 and 116."], "114 and 116", [114, 116], "Pattern first: say 13, 14, 15. Then 113, 114, 115.", "Writes 1014: one hundred fourteen is 114."))


def parking(n, k):
    b = "".join(f'<rect x="{6 + i % 5 * 92}" y="{6 + i // 5 * 92}" width="92" height="92" fill="#eef1f4" stroke="#222" stroke-width="3" data-cell="0"/>' + (obj("car", 52 + i % 5 * 92, 52 + i // 5 * 92, 62) if i < k else "") for i in range(n))
    return svg._svg(472, 196, b)


def bonds10():
    src = "Bonds to 10"
    def one(q, k, pic, work, a, unit, last, ask, wrong, tier):
        n = 10 - k
        return Q(src, q, a, pic, work, [TF(k) if "= 10" in work else PWT(10, k, "?", answer=n), NL(0, 10, (k, 10), marks=[k]), BAR(10, [k, "?"], n)], unit, [f"We have {k}. We need 10.", f"Count on from {k} to 10: " + ", ".join(map(str, range(k + 1, 11))) + ".", f"{k} + {n} = 10. {last}"],
                 "A full ten frame is 10.", [f"Start at {k}.", "Count on to 10.", last], wrong, [f"Put {k} counters in a ten frame.", "Count the empty boxes."], ["Draw a ten frame.", f"Draw {k} dots. Count the empty boxes."], tier, ask,
                 [OWN, GK(["tf", k, n, {"f": 1}], ["eq", f"{k} + ? = 10"]), GK(["tf", k, n, {"f": 1}], ["eq", f"{k} + [{n}] = 10"])])
    return (one("How many more make 10?", 7, nc(tfn(7, cell=56)), fr("7 + {B} = 10"), "3", "how many more make 10", "We need 3 more.", "How many boxes are empty?", "Says 7: counts the full boxes.", "Point to the empty boxes. Count them."),
            one("5 cars are in 10 spaces. How many more cars can park?", 5, parking(10, 5), fr("{B} cars"), "5 cars", "how many more cars can park", "5 more can park.", "How many spaces are empty?", "Says 10: counts all the spaces.", "Point to the empty spaces. Count them."))


def share_letters(src, good, den, q, pics, rows, ans, why, wrong, ask, tier, n=1, frac=None):
    """which picture shows the fraction? rows: (letter, ok, what we see)."""
    frac = frac or f"{n}/{den}"
    return Q(src, q, ans, labeled(pics, gap=60), LETTERS(), [YN(f"Does it show [{good}]?", good, rows, ans, why, f"<b>{ans}</b> shows {good}."), TB(["Shape", "What we see"], [[l, w[2:].strip().replace("has ", "", 1)] for l, ok, w in rows], f"{ans} shows {good}. The answer is [{ans}].", why, f"<b>{ans}</b> shows {good}."), FB(den, n)],
             f"the shape that shows {good}", [why, " ".join(f"{w}." for l, ok, w in rows if not ok), f"{ans} shows {good}. The answer is {ans}."], why, [f"We need {den} equal parts.", f"{n} part{'s are' if n > 1 else ' is'} colored.", f"The answer is shape {ans}."], wrong,
             [f"Fold paper into {den} equal parts.", f"Color {n} part{'s' if n > 1 else ''}."], ["Draw a rectangle.", f"Make {den} equal parts. Color {n}."], tier, ask, [OWN, OWN, DONE])


def frac_choice(src, q, pic, opts, ans, d, n, steps, why, say, wrong, tier, ask, draw):
    return Q(src, q, ans, pic, choices(opts), [FB(d, n), {"k": "fractioncircles", "den": d, "shaded": n}, PART("rectangle" if d == 2 else "square", d, n)], "the fraction", steps, why, say, wrong, [f"Fold paper into {d} equal parts.", f"Color {n} part{'s' if n > 1 else ''}."], draw, tier, ask,
             [OWN, with_eq(OWN, f"{d} equal parts"), with_eq(OWN, f"[{ans}]")])


def half():
    src = "Recognize a half"
    return (share_letters(src, "one half", 2, "Which shape shows one half?", [rect_parts([1, 3], (0,), w=150, h=110), circle_parts([180, 180], (0,), r=60), square_grid(1, 3, (0,), s=116)], [("A", 0, "A has parts that are not equal"), ("B", 1, "B has 2 equal parts, 1 colored"), ("C", 0, "C has 3 equal parts")], "B", "One half is 1 of 2 equal parts.",
                          "Picks A: it has 2 parts, but they are not equal.", "Are the 2 parts the same size?", "Choice of 2: look at only A and B. Which parts are equal?"),
            frac_choice(src, "What fraction is colored?", rect_parts([1, 1], (1,), w=260, h=120), ["1/2", "1/3", "1/4"], "1/2", 2, 1, ["The rectangle has 2 equal parts.", "1 part is colored.", "1 of 2 equal parts is one half: 1/2."], "One half is 1 of 2 equal parts.", ["2 equal parts.", "1 part is colored.", "The fraction is 1/2."], "Says 1/3: does not count all the parts.",
                        "Give the first step: there are 2 equal parts.", "How many equal parts are there?", ["Draw a rectangle.", "Draw 1 line in the middle. Color 1 part."]))


def lengths():
    src = "Compare lengths and heights"
    return (Q(src, "Which is longer, A or B?", "B", hset([("A", "crayon", 7), ("B", "pencil", 9)], 10), LETTERS("AB"), [UM(("A", 7), ("B", 9)), CUBE(7, 9), TB(["Thing", "Cubes"], [["A", "7"], ["B", "9"]], "9 is more than 7. The answer is [B].", "More cubes is longer.", "<b>B</b> is longer.")], "the longer one", ["Both start at the same line.", "A is 7 cubes long. B is 9 cubes long.", "9 is more than 7. The answer is B."],
              "Start at the same line. The one that goes on more is longer.", ["Start at the same line.", "A is 7. B is 9.", "The answer is B."], "Picks A: it is on top, but it is shorter.", ["Put 2 things side by side. Make the ends match.", "Which one goes on more?"], ["Draw 2 lines from the same start.", "Put a ring around the longer line."], "Fewer: look only at the ends. Which one goes on more?", "Do they start at the same line?",
              [OWN, with_eq(OWN, "A: 7   B: 9"), DONE]),
            Q(src, "How many cubes taller is the red tower than the blue tower?", "5 cubes", towers(11, 6), fr("{B} cubes"), [TB(["Tower", "Cubes"], [["red", "11"], ["blue", "6"], ["how many more", "5"]], "11 − 6 = [5]. Red is 5 cubes taller.", "Find the difference.", "Red is <b>5 cubes</b> taller."), BARC("red", 11, "blue", 6, 5), NL(0, 20, (6, 11), marks=[6, 11])], "how many cubes taller the red tower is", ["Count the cubes. Red is 11. Blue is 6.", "How many more? Find 11 − 6.", "11 − 6 = 5. The red tower is 5 cubes taller."],
              "The cubes with no partner show how many more.", ["Red is 11. Blue is 6.", "Find the difference.", "Red is 5 cubes taller."], "Says 11: tells how tall the red tower is.", ["Build a tower of 11 cubes and a tower of 6 cubes.", "Put them side by side. Count the extra cubes."], ["Draw 11 boxes and 6 boxes side by side.", "Count the extra boxes."], "Give the first step: write 11 for red and 6 for blue.", "Which cubes have no partner?",
              KE("11 and 6", "11 − 6 = ?", "11 − 6 = [5]")))


def towers(a, b, u=17, names=("red", "blue")):
    H = max(a, b) * u
    box = lambda x, n, c: "".join(f'<rect x="{x}" y="{8 + H - (i + 1) * u}" width="{u * 1.6}" height="{u}" fill="{c}" stroke="#222" stroke-width="2" data-cell="0"/>' for i in range(n))
    t = lambda x, s: f'<text x="{x}" y="{H + 38}" font-family="Andika, sans-serif" font-size="24" text-anchor="middle">{s}</text>'
    return svg._svg(190, H + 48, box(38, a, "#e5484d") + box(122, b, "#3b7dd8") + f'<line x1="8" y1="{8 + H}" x2="182" y2="{8 + H}" stroke="#222" stroke-width="3"/>' + t(52, names[0]) + t(136, names[1]))


def apart():
    src = "Break apart numbers to 100"
    def one(w, p1, blank, q, work, tier, wrong, ask):
        t, o = w // 10 * 10, w % 10; vals = [p1, "?"] if blank == 1 else ["?", p1]; ans = w - p1
        return Q(src, q, f"{ans}", nc(PW(w, vals, r=50)), fr(work), [BAR(w, [t, "?"], o) if blank else BAR(w, ["?", o], t), ARC(w), BU(w)], "the missing part", [f"{w} is the whole.", f"{w} has {t // 10} tens and {o} ones: {t} and {o}.", f"{w} = {t} + {o}. The missing part is {ans}."], "The tens and the ones make the whole.", [f"{w} is {t // 10} tens and {o} ones.", f"{t // 10} tens are {t}." if ans == t else f"We have {t}.", f"The missing part is {ans}."], wrong,
                 [f"Build {w} with rods and cubes.", "Put the rods in 1 part. Put the cubes in the other part."], [f"Draw {t // 10} lines and {o} dots.", f"Write {t} and {o} under them."], tier, ask, [with_eq(OWN, f"{w} is the whole"), with_eq(OWN, f"{w} = {t} + {o}"), with_eq(OWN, f"{w} = {t} + [{o}]" if ans == o else f"{w} = [{t}] + {o}")])
    return (one(67, 60, 1, "Find the missing part.", "Part: {B}", "Give the first step: 67 has 6 tens. 6 tens are 60.", "Says 67: it is the whole.", "How many ones are in 67?"), one(95, 5, 0, "Find the missing part.", "Part: {B}", "Give the first step: 95 has 5 ones. How many tens?", "Says 9: 9 tens are 90.", "How many tens are in 95?"))


def dots3(*n):
    return nc(svg.side_by_side(*[group("counter", k, s=40, per=3, col=c) for k, c in zip(n, ("#d62828", "#f5c518", "#2f6fd1"))], gap=46))


def add3():
    src = "Add three 1-digit numbers"
    return (Q(src, "Add. Make 10 first.", "14", dots3(9, 4, 1), fr("9 + 4 + 1 = {B}"), [NL(0, 20, (0, 9), (9, 10), (10, 14)), BAR("?", [9, 1, 4], 14), TF(10, 4)], "9 + 4 + 1", ["Look for 2 numbers that make 10: 9 and 1.", "9 + 1 = 10.", "10 + 4 = 14. So 9 + 4 + 1 = 14."], "We can add in any order. Make 10 first.", ["9 and 1 make 10.", "Then add 4.", "The sum is 14."], "Adds only 2 numbers: 9 + 4 = 13.", ["Take 9 red, 4 yellow and 1 blue counter.", "Fill a ten frame first."], ["Draw 9, 4 and 1 dots.", "Put a ring around the 10."], "Point to 9 and 1. Ask: do they make 10?", "Which 2 numbers make 10?",
              [with_eq(OWN, "9 and 1"), with_eq(OWN, "9 + 1 = 10"), with_eq(OWN, "10 + 4 = [14]")]),
            Q(src, "Omar has 5 red, 7 yellow and 5 blue counters. How many counters are there in all?", "17 counters", dots3(5, 7, 5), fr("{B} counters"), [NL(0, 20, (0, 5), (5, 10), (10, 17)), BAR("?", [5, 5, 7], 17), TF(10, 7)], "how many counters there are in all", ["Look for 2 numbers that make 10: 5 and 5.", "5 + 5 = 10.", "10 + 7 = 17. There are 17 counters."], "We can add in any order. Make 10 first.", ["5 and 5 make 10.", "Then add 7.", "There are 17 counters."], "Adds only 2 numbers: 5 + 7 = 12.", ["Take 5 red, 7 yellow and 5 blue counters.", "Fill a ten frame with red and blue."], ["Draw 5, 7 and 5 dots.", "Put a ring around the 10."], "Point to the red and the blue counters. Ask: do they make 10?", "Which 2 numbers make 10?",
              [with_eq(OWN, "5 and 5"), with_eq(OWN, "5 + 5 = 10"), with_eq(OWN, "10 + 7 = [17]")]))


def flatsolid():
    src = "Recognize 2D and 3D shapes"
    p3 = labeled([nc(solid(k, 120, c)) for k, c in (("cone", "orange"), ("cylinder", "blue"), ("cube", "green"))], gap=50)
    row = nc(svg.side_by_side(pic((HEX, "yellow"), size=88, write=False), solid("cube", 88, "blue"), pic((TRI, "pink"), size=88, write=False), solid("cone", 88, "green"), solid("sphere", 88, "orange"), gap=26))
    return (Q(src, "Which shape is a cylinder?", "B", p3, LETTERS(), [YN("Is it a [cylinder]?", "a cylinder", [("A", 0, "A has a point"), ("B", 1, "B has 2 circle faces"), ("C", 0, "C has 6 square faces")], "B", "A cylinder has 2 circle faces.", "<b>B</b> is a cylinder."), TB(["Shape", "Name"], [["A", "cone"], ["B", "cylinder"], ["C", "cube"]], "B is the cylinder. The answer is [B].", "A cylinder looks like a can.", "<b>B</b> is a cylinder."), BARS([("A", 1), ("C", 0), ("B", 2)], "B has 2 circle faces. The answer is [B].", "Count the circle faces. A cylinder has 2.", "<b>B</b> is a cylinder.", 3)],
              "the cylinder", ["A cylinder looks like a can.", "It has 2 circle faces. It can roll.", "B has 2 circle faces. The answer is B."], "A cylinder has 2 flat circles, on the top and on the bottom.", ["It looks like a can.", "It has 2 circle faces.", "The answer is shape B."], "Picks A: a cone has only 1 circle face.", ["Take a can, a cone and a box.", "Find the one with 2 circles."], ["Draw 2 circles, 1 above the other.", "Draw 2 lines to join them."], "Choice of 2: look at only A and B. Which has 2 circles?", "How many circle faces does it have?", [OWN, OWN, DONE]),
            Q(src, "How many of these shapes are 3D?", "3 shapes", row, fr("{B} shapes"), [BOX("Is it [flat] or [solid]?", [("hexagon", 0, "A hexagon is flat"), ("triangle", 0, "A triangle is flat"), ("cube", 1, "A cube is solid"), ("cone", 1, "A cone is solid"), ("sphere", 1, "A sphere is solid")], ["2D", "3D"], "3", "3D shapes are solid. We can hold them.", "<b>3</b> shapes are 3D."), TB(["Shape", "2D or 3D"], [["yellow", "2D"], ["blue", "3D"], ["pink", "2D"], ["green", "3D"], ["orange", "3D"]], "Count the 3D shapes. There are [3].", "3D shapes are solid.", "<b>3</b> shapes are 3D."), CNT(3)],
              "how many shapes are 3D", ["2D shapes are flat. 3D shapes are solid.", "The cube, the cone and the sphere are 3D.", "Count them: 1, 2, 3. 3 shapes are 3D."], "We can pick up a 3D shape and hold it.", ["3D shapes are solid.", "Count the solid shapes.", "There are 3 shapes."], "Counts all 5 shapes.", ["Put real solids on the desk. Put paper shapes next to them.", "Make 2 groups: flat and solid."], ["Draw 2 boxes: flat and solid.", "Put each shape in a box."], "Point to 1 shape at a time. Is it flat or solid?", "Is it flat, or can we hold it?", KE("", "cube, cone, sphere", "[3] shapes")))


def picread():
    src = "Interpret picture graphs (1-1)"
    c, v = ["red", "blue", "green"], [7, 3, 5]; c2, v2 = ["cat", "bird", "dog"], [4, 9, 6]
    g = lambda c, v, h: nc(pictogram(c, v, sym="circle", head=(h, "Children"), s=34, slot=False))
    return (Q(src, "How many children like blue or green?", "8 children", g(c, v, "Color"), fr("{B} children"), [PIC(c, v), TB(["Color", "Children"], [["blue", "3"], ["green", "5"], ["both", "8"]], "3 + 5 = [8].", "Put the 2 groups together.", "<b>8</b> children like blue or green."), BAR("?", [3, 5], 8)], "how many children like blue or green", ["1 circle is 1 child. Blue has 3. Green has 5.", "Put the 2 groups together: 3 + 5.", "3 + 5 = 8. 8 children like blue or green."], "Each circle stands for 1 child.", ["Blue is 3. Green is 5.", "Add the 2 numbers.", "The answer is 8 children."], "Reads only 1 row: 5.", ["Put 3 blue and 5 green counters on the desk.", "Count all of them."], ["Draw 3 circles and 5 circles.", "Count them all."], "Partly done: write 3 for blue. Students count green and add.", "Which 2 rows do we need?",
              [with_eq(OWN, "3 and 5", h=270), with_eq(OWN, "3 + 5 = ?", h=270), with_eq(OWN, "3 + 5 = [8]", h=270)]),
            Q(src, "How many more children like birds than cats?", "5 more", g(c2, v2, "Pet"), fr("{B} more"), [PIC(c2, v2), BARC("bird", 9, "cat", 4, 5), CUBE(9, 4)], "how many more children like birds", ["1 circle is 1 child. Bird has 9. Cat has 4.", "How many more? Find 9 − 4.", "9 − 4 = 5. 5 more children like birds."], "How many more means find the difference.", ["Bird is 9. Cat is 4.", "Find the difference.", "5 more children like birds."], "Adds: 9 + 4 = 13.", ["Put 9 counters in a row. Put 4 counters under them.", "Count the ones with no partner."], ["Draw 9 circles. Draw 4 circles under them.", "Count the extra circles."], "Give the first step: write 9 for bird and 4 for cat.", "Which 2 rows do we need?",
              [with_eq(OWN, "9 and 4", h=270), with_eq(OWN, "9 − 4 = ?", h=270), with_eq(OWN, "9 − 4 = [5]", h=270)]))


def ordernums():
    src = "Order objects and numbers"
    def one(q, v, a, st, say, tier, wrong, down):
        o = sorted(v, reverse=down); w = "greatest" if down else "smallest"
        return Q(src, q, a, ncards(v), fr("{B} {B} {B}"), [NL(min(v) // 10 * 10, max(v) // 10 * 10 + 10, marks=sorted(v), labels="ends"), BARS([(f"{n}", n) for n in o], f"In order: [{o[0]}, {o[1]}, {o[2]}].", "A greater number has a taller bar.", f"In order: <b>{o[0]}, {o[1]}, {o[2]}</b>.", 80, 10), TB(["Number", "Tens and ones"], [[f"{n}", f"{n // 10} tens {n % 10} ones"] for n in o], f"In order: [{o[0]}, {o[1]}, {o[2]}].", "Look at the tens first. Then look at the ones.", f"In order: <b>{o[0]}, {o[1]}, {o[2]}</b>.")],
                 f"the numbers in order, {w} first", st, "Look at the tens first. Same tens? Look at the ones.", say, wrong, ["Build the 3 numbers with rods and cubes.", f"Put the {w} one first."], ["Draw the tens and ones of each number.", "Write 1, 2 and 3 under them."], tier, "Which number has the most tens?" if down else "Which number has the fewest tens?",
                 KE([f"{n}: {n // 10} tens" for n in v][:2], f"first: {o[0]}", f"[{o[0]}], [{o[1]}], [{o[2]}]"))
    return (one("Write the numbers in order. Start with the smallest.", [45, 54, 39], "39, 45, 54", ["Look at the tens: 4 tens, 5 tens and 3 tens.", "3 tens is the fewest. 39 is first.", "4 tens is next, then 5 tens: 39, 45, 54."], ["Look at the tens.", "39 has the fewest tens.", "The order is 39, 45, 54."], "Fewer: put only 39 and 54 in order. Then add 45.", "Looks at the ones first: 54, 45, 39.", False),
            one("Write the numbers in order. Start with the greatest.", [17, 71, 77], "77, 71, 17", ["Look at the tens: 1 ten, 7 tens and 7 tens.", "71 and 77 have 7 tens. 7 ones is more than 1 one.", "77 is first, then 71, then 17: 77, 71, 17."], ["Look at the tens.", "Same tens? Look at the ones.", "The order is 77, 71, 17."], "Fewer: put only 17 and 71 in order. Then add 77.", "Starts with the smallest: 17, 71, 77.", True))


def addacross():
    src = "Add across a 10"
    def one(q, a, b, pic, work, unit, tier):
        n = 10 - a % 10; t = a + n; s2 = a + b
        return Q(src, q, f"{s2}" + (f" {unit}" if unit else ""), pic, work, [NL(a // 10 * 10, s2 // 10 * 10 + 10, (a, t), (t, s2)), {"k": "base10", "a": a, "b": b, "op": "+", "cols": ["T", "O"]}, BAR("?", [a, b], s2)], f"how many {unit} there are" if unit else f"{a} + {b}", [f"{a} needs {n} more to make {t}.", f"Break apart {b}: {n} and {b - n}." if b > n else f"{b} is {n}.", f"{t} + {b - n} = {s2}. So {a} + {b} = {s2}."],
                 "It is easy to add to a ten.", [f"Go to {t} first.", f"Then add {b - n} more.", f"{a} and {b} make {s2}."], f"Stops at {t}: forgets the {b - n} that are left.", [f"Build {a} with rods and cubes. Add {b} cubes.", "Trade 10 cubes for 1 rod."], [f"Draw a number line from {a}.", f"Jump to {t}. Then jump {b - n} more."], tier, f"What does {a} need to make {t}?",
                 [GK(["nl", a - 2, s2 + 2, 1, {"j": [[a, t, f"+{n}"]], "l": [a, t]}], ["eq", f"{a} + {n} = {t}"]), GK(["nl", a - 2, s2 + 2, 1, {"j": [[a, t, f"+{n}"]], "l": [a, t]}], ["eq", f"{b} = {n} + {b - n}"]),
                  GK(["nl", a - 2, s2 + 2, 1, {"j": [[a, t, f"+{n}"], [t, s2, f"+{b - n}"]], "l": [a, t, s2]}], ["eq", f"{a} + {b} = [{s2}]"])])
    return (one("Add. Go to 30 first.", 29, 5, nc(svg.side_by_side(tens_ones(2, 9, s=20), group("counter", 5, s=34, per=3, col="#f5c518"), gap=60)), fr("29 + 5 = {B}"), "", "Smaller: do 9 + 5 first. Then 29 + 5."),
            one("Dana has 35 stamps. Dana gets 8 more stamps. How many stamps are there now?", 35, 8, svg.bar_model([(18, "35"), (8, "8")], whole="?", unit=16, h=60, fs=30), fr("{B} stamps"), "stamps", "Give the first step: 35 + 5 = 40. How many more?"))


def shares(src, w, d, q, unit, tier, pic, word):
    e = w // d
    return Q(src, q, f"{e} {unit}", pic, fr("{B} " + unit), [TB(["Group", "How many"], [[f"{i + 1}", f"{e}"] for i in range(d)], f"The {d} groups are equal. 1 group is [{e}].", f"{d} groups of {e} make {w}.", f"1 group is <b>{e}</b>."), EG(d, e) if d == 2 or w == 20 else BARS([(f"group {i + 1}", e) for i in range(d)], f"The {d} groups are equal. 1 group is [{e}].", f"{d} groups of {e} make {w}.", f"1 group is <b>{e}</b>.", 6), {"k": "barmodel", "mode": "share", "total": w, "groups": d, "each": "?", "answer": e}], f"{word} of {w}", [f"{word[0].upper() + word[1:]} means {d} equal groups. Take 1 group.", f"Share {w} into {d} equal groups.", f"There are {e} in each group. {word[0].upper() + word[1:]} of {w} is {e}."], f"{d} groups of {e} make {w}.",
             [f"Make {d} equal groups.", "Take 1 group.", f"{word[0].upper() + word[1:]} of {w} is {e}."], f"Takes {d} away: {w} − {d} = {w - d}.", [f"Take {w} counters and {d} plates.", "Put 1 counter on each plate again and again."], [f"Draw {d} circles.", f"Share {w} dots. Count 1 circle."], tier, "Are the groups equal?",
             [with_eq(OWN, f"{d} equal groups"), with_eq(OWN, f"{d} groups of ?"), GK(["grp", d, e, {}], ["eq", f"{word} of {w} = [{e}]"])])


def findhalf():
    src = "Find a half"
    return (shares(src, 14, 2, "Find one half of 14.", "counters", "Smaller: find one half of 4 first. Then 14.", nc(group("counter", 14, s=52, per=7, col="#d62828")), "one half"),
            shares(src, 18, 2, "There are 18 pears. One half of the pears are for Noor. How many pears is that?", "pears", "Give the first step: draw 2 plates. Share the pears.", nc(group("pear", 18, s=48, per=6)), "one half"))


def dayhours():
    src = "Hours in a day"
    return (Q(src, "It is 9 o’clock in the morning. How many hours is it to 12 noon?", "3 hours", svg.side_by_side(nc(clk(9, 0, r=95)), nc(clk(12, 0, r=95)), gap=60), fr("{B} hours"), [NL(0, 12, *ones(9, 12), marks=[9, 12]), TB(["From", "To"], [["9 o’clock", "10 o’clock"], ["10 o’clock", "11 o’clock"], ["11 o’clock", "12 noon"]], "Count the rows: 1, 2, 3. It is [3] hours.", "From 1 o’clock to the next is 1 hour.", "It is <b>3 hours</b>."), {"k": "timeline", "start": "9:00", "end": "12:00", "ticks": 60}], "how many hours it is to 12 noon", ["Start at 9 o’clock.", "Count the hours: 10, 11, 12.", "That is 3 hours."], "From 9 o’clock to 10 o’clock is 1 hour.", ["Start at 9 o’clock.", "Count on to 12.", "It is 3 hours."], "Counts 9 too: 9, 10, 11, 12 is 4.", ["Set a clock to 9 o’clock.", "Move it to 12. Count each hour."], ["Draw a line from 9 to 12.", "Draw 1 jump for each hour."], "Fewer: count from 11 to 12 first. That is 1 hour.", "Do we count the 9?",
              [GK(["nl", 7, 13, 1, {"m": {"9": "b"}}]), GK(["nl", 7, 13, 1, {"j": [[9, 10, "1"], [10, 11, "2"]]}]), GK(["nl", 7, 13, 1, {"j": [[9, 10, "1"], [10, 11, "2"], [11, 12, "3"]]}], ["eq", "[3] hours"])]),
            Q(src, "The class is at the museum from 12 noon to 5 o’clock. How many hours is that?", "5 hours", svg.side_by_side(nc(clk(12, 0, r=95)), nc(clk(5, 0, r=95)), gap=60), fr("{B} hours"), [TB(["Time", "Hours after noon"], [["1 o’clock", "1"], ["3 o’clock", "3"], ["5 o’clock", "5"]], "5 o’clock is [5] hours after 12 noon.", "After 12 noon we start again at 1.", "It is <b>5 hours</b>."), NL(0, 10, *ones(0, 5)), {"k": "timeline", "start": "12:00", "end": "5:00", "ticks": 60}], "how many hours it is", ["Start at 12 noon.", "Count the hours: 1, 2, 3, 4, 5.", "That is 5 hours."], "After 12 noon the clock starts again at 1.", ["Start at 12 noon.", "After 12 comes 1.", "It is 5 hours."], "Subtracts: 12 − 5 = 7.", ["Set a clock to 12.", "Move it to 5. Count each hour."], ["Draw a line from 12 to 5.", "Draw 1 jump for each hour."], "Fewer: count from 12 noon to 2 o’clock first. That is 2 hours.", "What hour comes after 12 noon?",
              KE("12 noon", "1, 2, 3, 4, 5", "[5] hours", h=200)))


def onesline():
    src = "10s and 1s on the number line to 100"
    def one(q, n, tier, wrong):
        t, o = n // 10 * 10, n % 10
        L = lambda x: GK(["nl", t, t + 10, 1, {"l": [t, t + 5, t + 10], **x}])
        return Q(src, q, f"{n}", nl(t, t + 10, 10, labels=[t, t + 10], arrows=[(n, "")], W=640, fs=32), fr("{B}"), [NL(t, t + 10, *ones(t, n), marks=[{"at": n, "show": "?", "answer": n}], labels="ends"), {"k": "zoomline", "n": n, "from": 0, "to": 100, "levels": 2, "answer": n}, {"k": "arrowcards", "n": n, "split": True}], "the number at the arrow", [f"The line starts at {t}. Each mark is 1.", f"Count on from {t}: {o} marks." if o != 7 else f"Count on from {t}: {t + 1}, {t + 2}, {t + 3}, {t + 4}, {t + 5}, {t + 6}, {t + 7}.", f"{t} + {o} = {n}. The number is {n}."],
                 "Start with the tens. Then count the ones.", [f"Start at {t}.", "Count each mark. It is 1.", f"The number is {n}."], wrong, [f"Build {t} with rods.", f"Add 1 cube for each mark: {o} cubes."], [f"Draw a line from {t} to {t + 10}.", "Draw 1 jump for each mark."], tier, "How much is 1 mark?",
                 [OWN, GK(["nl", t, t + 10, 1, {"j": [[i, i + 1, ""] for i in range(t, n)], "l": [t, t + 5, t + 10]}]), GK(["nl", t, t + 10, 1, {"m": {str(n): "g"}, "l": [t, n, t + 10]}], ["eq", f"{t} + {o} = [{n}]"])])
    return (one("What number is at the arrow?", 47, "Fewer: point to 40, 41, 42. Then go on to the arrow.", "Says 7: forgets the 4 tens."), one("What number is at the arrow?", 93, "Fewer: point to 90 and 91. Then go on to the arrow.", "Counts 90 as 1: says 92."))


def morefewer():
    src = "Word problems: how many more, how many fewer"
    return (Q(src, "There are 17 bees and 9 ants. How many more bees than ants are there?", "8 more", svg.bar_model([(9, "9 ants"), (8, "?")], whole="17 bees", unit=28, h=58, fs=30), fr("{B} more"), [BARC("bees", 17, "ants", 9, 8), CUBE(17, 9), NL(0, 20, (9, 17), marks=[9, 17])], "how many more bees there are", ["There are more bees: 17. There are 9 ants.", "Find the difference: 17 − 9.", "17 − 9 = 8. There are 8 more bees."], "Match them. The bees with no partner are more.", ["17 bees and 9 ants.", "Find the difference.", "There are 8 more bees."], "Adds: 17 + 9 = 26.", ["Put 17 yellow cubes in a row. Put 9 black cubes under them.", "Count the cubes with no partner."], ["Draw a bar for 17. Draw a bar for 9 under it.", "Find the part that is extra."], "Smaller: 7 bees and 4 ants first. Then 17 and 9.", "Which group has more?", KE("17 and 9", "17 − 9 = ?", "17 − 9 = [8]", h=190)),
            Q(src, "Omar has 7 toy cars. Sara has 6 more cars than Omar. How many cars does Sara have?", "13 cars", two_bars([7], [7, 6], "Omar", "Sara"), fr("{B} cars"), [BARC("Omar", 7, "Sara", "?", 13, 6), NL(0, 20, (7, 13), marks=[7]), TB(["Child", "Cars"], [["Omar", "7"], ["6 more", "7 + 6"], ["Sara", "13"]], "7 + 6 = [13]. Sara has 13 cars.", "6 more means add 6.", "Sara has <b>13 cars</b>.")], "how many cars Sara has", ["Omar has 7. Sara has 7 and 6 more.", "Add: 7 + 6.", "7 + 6 = 13. Sara has 13 cars."], "6 more means the same as Omar and 6 more.", ["Sara has 6 more than Omar.", "Add 7 and 6.", "Sara has 13 cars."], "Says 6: 6 is only how many more.", ["Make a tower of 7 cubes for Omar.", "Make the same for Sara. Put 6 more on it."], ["Draw a bar for Omar: 7.", "Draw the same bar for Sara. Add 6 more."], "Give the first step: Sara has 7 cars, the same as Omar. Then 6 more.", "Who has more cars?", KE("", "7 + 6 = ?", "7 + 6 = [13]", h=200)))


def vertices():
    src = "Count vertices on 2D shapes"
    return (Q(src, "How many vertices does this shape have?", "6 vertices", pic((L_SHAPE, "green"), size=170, write=False), fr("{B} vertices"), [GEO("vertices", [[0, 0], [2, 0], [2, 2], [4, 2], [4, 4], [0, 4]]), CNT(6, 3), SH2("vertices", "hexagon")], "how many vertices the shape has", ["A vertex is a corner. Put a dot on 1 corner.", "Go around the shape: 1, 2, 3, 4, 5, 6.", "The shape has 6 vertices."], "2 sides meet at a vertex.", ["A vertex is a corner.", "Go all the way around.", "It has 6 vertices."], "Misses the corner that goes in: 5.", ["Make the shape with sticks and clay balls.", "Count the clay balls."], ["Draw the shape. Put a dot on each corner.", "Count the dots."], "Point to 1 corner at a time. Put a dot on it.", "Where do 2 sides meet?",
              [GK(["sh", [[0, 0], [50, 0], [50, 50], [100, 50], [100, 100], [0, 100]], {"c": "g", "z": 190}]), GK(["sh", [[0, 0], [50, 0], [50, 50], [100, 50], [100, 100], [0, 100]], {"c": "g", "z": 190, "v": 1}]), GK(["sh", [[0, 0], [50, 0], [50, 50], [100, 50], [100, 100], [0, 100]], {"c": "g", "z": 170, "v": 1}], ["eq", "[6] vertices"])]),
            Q(src, "Which shape has 5 vertices?", "A", lpics((PENT_IRR, "orange"), (KITE, "blue"), (HEX, "pink")), LETTERS(), [YN("Does it have [5 vertices]?", "5 vertices", [("A", 1, "A has 5 vertices"), ("B", 0, "B has 4 vertices"), ("C", 0, "C has 6 vertices")], "A", "A vertex is a corner.", "<b>A</b> has 5 vertices."), TB(["Shape", "Vertices"], [["C", "6"], ["B", "4"], ["A", "5"]], "A has 5 vertices. The answer is [A].", "Count each corner 1 time.", "<b>A</b> has 5 vertices."), GEO("vertices", G_PENT, G_KITE, G_HEX)], "the shape with 5 vertices", ["Count the corners of each shape.", "B has 4 vertices. C has 6 vertices.", "A has 5 vertices. The answer is A."], "A vertex is a corner.", ["Count the corners.", "We need 5 corners.", "The answer is shape A."], "Picks C: counts the first corner 2 times.", ["Make each shape with sticks and clay balls.", "Count the clay balls."], ["Put a dot on each corner.", "Write the number under the shape."], "Choice of 2: look at only A and B. Count the corners.", "How many corners do we look for?", [OWN, OWN, DONE]))


def cubesmeasure():
    src = "Measure length with cubes"
    return (Q(src, "How many cubes long is the worm?", "13 cubes", nc(hm("worm", 13)), fr("{B} cubes"), [UM(("worm", 13)), NL(0, 20, (0, 10), (10, 13)), TF(10, 3)], "how long the worm is", ["The cubes start and stop with the worm.", "Count the cubes: 1 to 13.", "The worm is 13 cubes long."], "The cubes touch. There are no gaps.", ["Start at the end.", "Count each cube.", "It is 13 cubes long."], "Counts the first cube 2 times: 14.", ["Put real cubes under a string. No gaps.", "Count the cubes."], ["Draw a line for the worm.", "Draw boxes under it. Count the boxes."], "Fewer: count to 10 first. Then count 3 more.", "Do the cubes have gaps?", KE("", "1, 2, 3 ... 13", "[13] cubes long")),
            Q(src, "How many cubes tall is the plant?", "7 cubes", nc(vm("plant", 7, n=8, ppu=24)), fr("{B} cubes"), [UM(("plant", 7), mode="height"), {"k": "cube", "n": 7}, TF(7)], "how tall the plant is", ["The tower starts at the table.", "Count the cubes up to the top of the plant: 7.", "The plant is 7 cubes tall."], "The plant and the tower end at the same place.", ["Start at the table.", "Count up to the top.", "It is 7 cubes tall."], "Counts 1 too many: 8.", ["Put a tower of cubes next to a plant.", "Stop at the top. Count the cubes."], ["Draw the plant.", "Draw boxes next to it. Count the boxes."], "Point to 1 cube at a time. Start at the table.", "Where do we stop to count?", KE("", "1, 2, 3, 4, 5, 6, 7", "[7] cubes tall", h=270)))


def to20():
    src = "Numbers to 20"
    return (Q(src, "What number is it?", "11", nc(tfn(11, cell=46, per=2)), fr("{B}"), [TF(11), {"k": "rekenrek", "beads": 20, "show": 11}, BU(11)], "the number", ["The first ten frame is full: 10.", "There is 1 more.", "10 + 1 = 11. The number is 11."], "The numbers 11 to 19 are 1 ten and some ones.", ["1 full frame is 10.", "1 more.", "The number is 11."], "Writes 101: 10 and 1 is 11.", ["Fill a ten frame. Put 1 more counter.", "Say: ten and one, eleven."], ["Draw a full ten frame.", "Draw 1 more dot."], "Fewer: do 10 first. Then 1 more.", "Is the first frame full?", KE("10", "10 and 1", "10 + 1 = [11]")),
            Q(src, "There is 1 pack of 10 pencils and 9 more pencils. How many pencils are there?", "19 pencils", nc(pencil_packs(1, 9)), fr("{B} pencils"), [BU(19), ARC(19), PWT(19, 10, 9)], "how many pencils there are", ["1 pack is 10 pencils.", "There are 9 more.", "10 + 9 = 19. There are 19 pencils."], "The numbers 11 to 19 are 1 ten and some ones.", ["1 pack is 10.", "9 more.", "There are 19 pencils."], "Counts the pack as 1: 1 + 9 = 10.", ["Make 1 bundle of 10 pencils. Put 9 more.", "Count on from 10."], ["Draw 1 line for the ten.", "Draw 9 dots."], "Give the first step: the pack is 10. Count on: 11, 12, 13.", "How many pencils are in the pack?", KE("1 pack = 10", "10 and 9", "10 + 9 = [19]")))


def tens2():
    src = "Add and subtract 10s"
    def one(q, a, b, sg, work, unit, tier, first):
        r = a + b if sg == "+" else a - b; k = b // 10
        return Q(src, q, f"{r}" + (f" {unit}" if unit else ""), nc(svg.side_by_side(tens_ones(*divmod(a, 10), s=20), tens_ones(k, 0, s=20), gap=60)) if sg == "+" else nc(tens_ones(*divmod(a, 10), s=20)), work, [{"k": "base10", "a": a, "b": b, "op": "+" if sg == "+" else "-", "cols": ["T", "O"]}, NL(min(a, r) // 10 * 10, max(a, r) // 10 * 10 + 10, *[(a + (10 if sg == "+" else -10) * i, a + (10 if sg == "+" else -10) * (i + 1)) for i in range(k)], labels="ends"), PV(r)],
                 f"{a} {sg} {b}" if not unit else f"how many {unit} are left", [first, f"{a // 10} tens {'and' if sg == '+' else 'take away'} {k} tens {'are' if sg == '+' else 'leaves'} {r // 10} tens.", f"The ones stay the same: {a % 10}. {a} {sg} {b} = {r}."], "Only the tens change. The ones stay the same.", [f"{b} is {k} tens.", "The ones stay the same.", f"The answer is {r}{' ' + unit if unit else ''}."], f"{'Adds' if sg == '+' else 'Takes away'} {k} ones: {a + k if sg == '+' else a - k}.",
                 [f"Build {a} with rods and cubes.", f"{'Add' if sg == '+' else 'Take away'} {k} rods. Count again."], [f"Draw {a // 10} lines and {a % 10} dots.", f"{'Draw' if sg == '+' else 'Cross out'} {k} lines{' more' if sg == '+' else ''}."], tier, "Do the ones change?", KE("", f"{a // 10} tens {sg if sg == '+' else '−'} {k} tens = {r // 10} tens", f"{a} {sg} {b} = [{r}]") if sg == "+" else [OWN, with_eq(OWN, f"{a // 10} tens − {k} tens = {r // 10} tens"), with_eq(OWN, f"{a} − {b} = [{r}]")])
    return (one("Add.", 35, 40, "+", fr("35 + 40 = {B}"), "", "Prerequisite first: 3 tens and 4 tens are 7 tens. Then 35 + 40.", "40 is 4 tens. Add 4 tens."), one("There are 87 books. 40 books are taken. How many books are left?", 87, 40, "−", fr("{B} books"), "books", "Smaller: do 80 − 40 first. Then 87 − 40.", "40 is 4 tens. Take away 4 tens."))


def quarter():
    src = "Recognize a quarter"
    return (share_letters(src, "1 fourth", 4, "Which shape shows 1 fourth?", [square_grid(1, 3, (0,), s=116), rect_parts([1, 1, 2, 1], (0,), w=160, h=110), circle_parts([90] * 4, (0,), r=60)], [("A", 0, "A has 3 equal parts"), ("B", 0, "B has parts that are not equal"), ("C", 1, "C has 4 equal parts, 1 colored")], "C", "1 fourth is 1 of 4 equal parts.", "Picks B: it has 4 parts, but they are not equal.", "Are the 4 parts the same size?", "Choice of 2: look at only A and C. Count the parts."),
            frac_choice(src, "Yousef colors 1 part of the square. What fraction is colored?", square_grid(2, 2, (3,), s=170), ["1/2", "1/3", "1/4"], "1/4", 4, 1, ["The square has 4 equal parts.", "1 part is colored.", "1 of 4 equal parts is 1 fourth: 1/4."], "1 fourth is 1 of 4 equal parts.", ["4 equal parts.", "1 part is colored.", "The fraction is 1/4."], "Says 1/3: counts only the white parts.", "Give the first step: there are 4 equal parts.", "How many equal parts are there?", ["Draw a square.", "Draw 2 lines to make 4 parts. Color 1 part."]))


def orderlong():
    src = "Order lengths and heights"
    return (Q(src, "Which is the longest?", "B", hset([("A", "crayon", 5), ("B", "worm", 11), ("C", "pencil", 7)], 11), LETTERS(), [UM(("A", 5), ("B", 11), ("C", 7)), TB(["Thing", "Cubes"], [["A", "5"], ["C", "7"], ["B", "11"]], "11 is the most. The answer is [B].", "Most cubes is the longest.", "<b>B</b> is the longest."), CUBE(5, 11, 7)], "the longest one", ["All start at the same line.", "A is 5 cubes. B is 11 cubes. C is 7 cubes.", "11 is the most. The answer is B."], "Longest means longer than all the others.", ["Start at the same line.", "Count the cubes.", "The answer is B."], "Picks A: it is on top.", ["Put 3 things side by side. Make the ends match.", "Which one goes on the most?"], ["Draw 3 lines from the same start.", "Put a ring around the longest line."], "Fewer: look only at A and C first. Which is longer? Then look at B.", "Which one goes on the most?", [OWN, with_eq(OWN, "5, 11, 7", h=270), DONE]),
            Q(src, "Order the ribbons. Start with the shortest.", "3, 5, 9", hset([("A", "ribbon", 9), ("B", "ribbon", 3), ("C", "ribbon", 5)], 9), fr("{B} {B} {B} cubes"), [UM(("A", 9), ("B", 3), ("C", 5)), CUBE(9, 3, 5), TB(["Order", "Cubes"], [["shortest", "3"], ["next", "5"], ["longest", "9"]], "In order: [3, 5, 9].", "Fewest cubes is the shortest.", "In order: <b>3, 5, 9</b>.")], "the ribbons in order", ["Count the cubes: A is 9, B is 3, C is 5.", "3 is the fewest. B is the shortest.", "5 is next, then 9. In order: 3, 5, 9."], "The shortest has the fewest cubes.", ["Count the cubes.", "Start with the fewest.", "The order is 3, 5, 9."], "Starts with the longest: 9, 5, 3.", ["Cut 3 ribbons. Put them side by side.", "Move the shortest to the top."], ["Draw 3 lines from the same start.", "Write 1, 2 and 3 on them."], "Fewer: find only the shortest first.", "Which one has the fewest cubes?", [with_eq(OWN, "9, 3, 5", h=270), with_eq(OWN, "first: 3", h=270), with_eq(OWN, "[3], [5], [9]", h=270)]))


# ------------------------------------------------------------ days 11 to 15
def wcard(t):
    return svg._svg(500, 104, f'<rect x="6" y="6" width="488" height="92" rx="14" fill="#fff8dc" stroke="#222" stroke-width="3" data-cell="0"/><text x="250" y="68" font-family="Andika, sans-serif" font-size="50" font-weight="700" text-anchor="middle">{t}</text>')


def words():
    src = "Write numbers to 100 in words"
    def one(q, w, n, work, wrong, tier):
        t, o = n // 10 * 10, n % 10; a, b = w.split("-")
        return Q(src, q, f"{n}", wcard(w), work, [ARC(n), PV(n), B10(n)], "the number", [f"Look at the first word: {a} is {t}.", f"Look at the last word: {b} is {o}.", f"{t} + {o} = {n}. The number is {n}."], "The first word is the tens. The last word is the ones.", [f"{a.capitalize()} is {t}.", f"{b.capitalize()} is {o}.", f"The number is {n}."], wrong,
                 [f"Build {t} with rods. Add {o} cubes.", "Say the number."], ["Draw a Tens and Ones chart.", f"Write {n // 10} under Tens and {o} under Ones."], tier, f"What number is {a}?", KE(f"{a} = {t}", f"{b} = {o}", f"{t} + {o} = [{n}]"))
    return (one("Write the number.", "seventy-three", 73, fr("{B}"), "Writes 703: writes 70 and then 3.", "Give the first step: seventy is 7 tens. Students write the ones."), one("Noor reads this number. Write it with digits.", "ninety-five", 95, fr("{B}"), "Writes 59: mixes up the tens and the ones.", "Choice of 2: 59 or 95? Which one has 9 tens?"))


def missing(k=0):
    src = "Find the missing number within 20"
    def add_(a, w, tier):
        n = w - a
        return Q(src, f"{a} + ? = {w}. Find the missing number.", f"{n}", svg.bar_model([(a, str(a)), (n, "?")], whole=w, unit=26, h=60, fs=32), fr("{B}"), [NL(0, 20, (a, 10), (10, w)), BAR(w, [a, "?"], n), TF(a, n)], "the missing number", [f"{w} is the whole. {a} is 1 part.", f"Count on from {a} to 10: {10 - a}. Then from 10 to {w}: {w - 10}.", f"{10 - a} + {w - 10} = {n}. So {a} + {n} = {w}."], f"Count on from {a} to {w} to find the other part.", [f"Start at {a}.", f"Count on to {w}.", f"The missing number is {n}."], f"Adds: {a} + {w} = {a + w}.",
                 [f"Put out {a} red cubes.", f"Add blue cubes until you have {w}. Count the blue cubes."], [f"Draw a bar. Write {w} on top.", f"Write {a} in 1 part. Find the other part."], tier, "Do we know the whole?", KE(f"{a} + ? = {w}", f"{10 - a} + {w - 10} = {n}", f"{a} + [{n}] = {w}", h=190))
    if k: return (add_(5, 11, "Partly done: count on from 5 to 10. That is 5. How many more to 11?"),
                  Q(src, "? − 4 = 9. Find the missing number.", "13", svg.bar_model([(4, "4"), (9, "9")], whole="?", unit=30, h=60, fs=32), fr("{B}"), [BAR("?", [4, 9], 13), NL(0, 20, (9, 13)), TF(9, 4)], "the missing number", ["The whole is missing. 4 and 9 are the parts.", "Put the parts together: 9 + 4.", "9 + 4 = 13. So 13 − 4 = 9."], "The parts together make the whole.", ["The whole is missing.", "Add the 2 parts.", "The missing number is 13."], "Subtracts: 9 − 4 = 5.", ["Put out 9 cubes. That is what is left.", "Put back 4 cubes. Count all."], ["Draw a bar with 2 parts: 4 and 9.", "Find the whole."], "Smaller: ? − 1 = 2 first. Then ? − 4 = 9.", "Which number is missing: the whole or a part?", KE("? − 4 = 9", "9 + 4 = 13", "[13] − 4 = 9", h=190)))
    return (add_(7, 16, "Partly done: count on from 7 to 10. That is 3. How many more to 16?"),
            Q(src, "13 − ? = 9. Find the missing number.", "4", svg.bar_model([(4, "?"), (9, "9")], whole=13, unit=30, h=60, fs=32), fr("{B}"), [BAR(13, [9, "?"], 4), NL(0, 20, (13, 10), (10, 9)), TF(9, 4)], "the missing number", ["13 is the whole. 9 is 1 part.", "Count back from 13 to 9: 12, 11, 10, 9. That is 4.", "So 13 − 4 = 9."], "Whole take away 1 part leaves the other part.", ["13 is the whole.", "Count back to 9.", "The missing number is 4."], "Adds: 13 + 9 = 22.", ["Put out 13 cubes.", "Take cubes away until 9 are left. Count what you took."], ["Draw 13 dots.", "Cross out dots until 9 are left."], "Give the first step: 13 − 3 = 10. How many more to 9?", "Which number is the whole?", KE("13 − ? = 9", "12, 11, 10, 9", "13 − [4] = 9", h=190)))


def solidsort():
    src = "Sort 3D shapes"
    p = labeled([nc(solid(k, 120, c)) for k, c in (("cube", "green"), ("cylinder", "blue"), ("pyramid", "orange"))], gap=50)
    row = nc(svg.side_by_side(*[solid(k, 92, c) for k, c in (("cone", "green"), ("cuboid", "blue"), ("sphere", "orange"), ("pyramid", "purple"), ("prism", "yellow"))], gap=30))
    return (Q(src, "Which shape can roll?", "B", p, LETTERS(), [YN("Can it [roll]?", "can roll", [("A", 0, "A has only flat faces"), ("B", 1, "B has a curved side"), ("C", 0, "C has only flat faces")], "B", "A shape with a curved side can roll.", "<b>B</b> can roll."), TB(["Shape", "Its sides"], [["A", "flat"], ["C", "flat"], ["B", "curved"]], "B is curved. The answer is [B].", "A shape with a curved side can roll.", "<b>B</b> can roll."), BARS([("A", 0), ("C", 0), ("B", 1)], "B has 1 curved side. The answer is [B].", "Count the curved sides.", "<b>B</b> can roll.", 3)],
              "the shape that can roll", ["Look for a curved side.", "A and C have only flat faces. They do not roll.", "B has a curved side. The answer is B."], "A shape with a curved side can roll.", ["Flat faces do not roll.", "Look for a curved side.", "The answer is shape B."], "Picks A: a cube slides, but it does not roll.", ["Take real solids. Push each one on the desk.", "Which one rolls?"], ["Draw 2 boxes: rolls and does not roll.", "Put each shape in a box."], "Choice of 2: look at only A and B. Which one is curved?", "Is there a curved side?", [OWN, OWN, DONE]),
            Q(src, "How many shapes have only flat faces?", "3 shapes", row, fr("{B} shapes"), [BOX("Are [all the faces flat]?", [("cone", 1, "A cone has a curved side"), ("sphere", 1, "A sphere is curved"), ("green box", 0, "A box has 6 flat faces"), ("pyramid", 0, "A pyramid has flat faces"), ("prism", 0, "A prism has flat faces")], ["only flat", "curved"], "3", "Shapes with only flat faces do not roll.", "<b>3</b> shapes have only flat faces."), TB(["Color", "Faces"], [["green", "curved"], ["blue", "flat"], ["orange", "curved"], ["purple", "flat"], ["yellow", "flat"]], "Count the flat ones. There are [3].", "Look for a curved side.", "<b>3</b> shapes have only flat faces."), CNT(3)], "how many shapes have only flat faces", ["Look for the curved shapes: the cone and the sphere.", "The box, the pyramid and the prism are flat.", "Count them: 1, 2, 3. 3 shapes have only flat faces."],
              "A shape with only flat faces does not roll.", ["Find the curved shapes.", "Count the other shapes.", "There are 3 shapes."], "Counts the cone too: 4. A cone has a curved side.", ["Take real solids. Feel the faces.", "Make 2 groups: flat and curved."], ["Draw 2 boxes: flat and curved.", "Put each shape in a box."], "Point to 1 shape at a time. Is it curved?", "Can it roll?", KE("", "box, pyramid, prism", "[3] shapes")))


def picdraw():
    src = "Draw picture graphs (1-1)"
    g = lambda c, v, giv, h: nc(pictogram(c, v, sym="circle", head=(h, "Circles"), s=30, slot=False, given=giv, slots=9))
    return (Q(src, "How many circles do we draw for red?", "7 circles", g(["blue", "red", "green"], [5, None, 3], [5, 7, 3], "Color"), fr("{B} circles"), [CNT(7), TB(["Color", "Circles"], [["blue", "5"], ["green", "3"], ["red", "7"]], "Red is 7. Draw [7] circles.", "1 circle is 1 child.", "Draw <b>7</b> circles."), BARS([("blue", 5), ("green", 3), ("red", 7)], "Red is 7. Draw [7] circles.", "1 circle is 1 child.", "Draw <b>7</b> circles.")], "how many circles to draw", ["The key says 1 circle is 1 child.", "Find red. The number is 7.", "Draw 7 circles for red."], "1 circle is 1 child, so 7 children are 7 circles.", ["1 circle is 1 child.", "The number for red is 7.", "Draw 7 circles."], "Says 5: reads the blue row.", ["Put 1 counter for each child.", "Count to 7."], ["Draw 1 circle for each child.", "Count as you draw: 1 to 7."], "Point to the word red. Slide across to its number.", "What does 1 circle show?", [OWN, with_eq(OWN, "red: 7", h=270), with_eq(OWN, "[7] circles", h=270)]),
            Q(src, "The row for juice is not finished. How many more circles do we draw?", "4 circles", g(["milk", "juice", "water"], [6, 5, 3], [6, 9, 3], "Drink"), fr("{B} circles"), [TB(["Juice", "Number"], [["children", "9"], ["circles now", "5"], ["more", "4"]], "9 − 5 = 4. Draw [4] more circles.", "The circles must match the number.", "Draw <b>4</b> more circles."), BAR(9, [5, "?"], 4), NL(0, 10, (5, 9), marks=[5, 9])], "how many more circles to draw", ["Juice is 9. There are only 5 circles.", "Count on from 5 to 9: 6, 7, 8, 9.", "That is 4 more circles."], "The circles must be the same as the number.", ["We need 9 circles.", "We have 5. Count on.", "Draw 4 more circles."], "Says 9: draws all of them again.", ["Put 5 counters in a row.", "Add counters until you have 9. Count the new ones."], ["Draw 5 circles.", "Draw more circles in blue until there are 9."], "Give the first step: count the circles for juice: 5. We need 9.", "How many circles are there now?", [with_eq(OWN, "5 now", h=270), with_eq(OWN, "5 + ? = 9", h=270), with_eq(OWN, "5 + [4] = 9", h=270)]))


def bags10(n, o, kind="apple"):
    b = "".join(f'<path d="M{10 + i % 5 * 96} {28 + i // 5 * 92}H{88 + i % 5 * 96}L{94 + i % 5 * 96} {92 + i // 5 * 92}H{4 + i % 5 * 96}Z" fill="#fde2a7" stroke="#222" stroke-width="3" stroke-linejoin="round"/><path d="M{34 + i % 5 * 96} {28 + i // 5 * 92}Q{49 + i % 5 * 96} {2 + i // 5 * 92} {64 + i % 5 * 96} {28 + i // 5 * 92}" fill="none" stroke="#222" stroke-width="3"/><text x="{49 + i % 5 * 96}" y="{71 + i // 5 * 92}" font-family="Andika, sans-serif" font-size="32" font-weight="700" text-anchor="middle">10</text>' for i in range(n))
    return svg.side_by_side(svg._svg(484, 100 + (n - 1) // 5 * 92, b), group(kind, o, s=44, per=3), gap=30)


def by10():
    src = "Count objects to 100 by making 10s"
    def one(q, n, pic, unit, st1, tool, tier, wrong, ask):
        t, o = divmod(n, 10)
        return Q(src, q, f"{n} {unit}", nc(pic), fr("{B} " + unit), tool, f"how many {unit} there are", [st1, f"Count in 10s: {t} tens are {10 * t}.", f"{10 * t} and {o} more make {n}. There are {n} {unit}."], "It is faster to count in 10s.", ["Make groups of 10.", f"{t} tens are {10 * t}. Add {o}.", f"There are {n} {unit}."], wrong, [f"Put out {n} sticks. Make bundles of 10.", "Count the bundles in 10s. Then count the ones."], [f"Draw {t} lines for the tens.", f"Draw {o} dots."], tier, ask, KE("1 group = 10", f"{t} tens = {10 * t}", f"{10 * t} + {o} = [{n}]"))
    return (one("Each full row has 10 cubes. How many cubes are there?", 63, cube_rows(63, s=24), "cubes", "Each full row is 10. There are 6 full rows.", [B10(63), BU(63), PV(63)], "Fewer: count 2 rows and 3 cubes first: 23. Then all the rows.", "Counts each row as 1: 6 + 3 = 9.", "How many cubes are in 1 full row?"),
            one("Each bag has 10 apples. There are 5 more apples. How many apples are there?", 95, bags10(9, 5), "apples", "Each bag is 10. There are 9 bags.", [BU(95), ARC(95), PV(95)], "Pattern first: count in 10s to 90. Then count on 5.", "Counts each bag as 1: 9 + 5 = 14.", "How many apples are in 1 bag?"))


def nextten():
    src = "Add to the next 10"
    def one(q, a, unit, tier, pic):
        n = 10 - a % 10; t = a + n
        return Q(src, q, f"{n}" + (f" {unit}" if unit else ""), pic, fr("{B} " + unit) if unit else fr(f"{a} + " + "{B}" + f" = {t}"), [NL(t - 10, t, (a, t)), BAR(t, [a, "?"], n), TF(a % 10, n)], f"how many more make {t}", [f"{a} has {a % 10} ones.", f"{a % 10} needs {n} more to make 10.", f"{a} + {n} = {t}. The missing number is {n}."], "10 ones make the next ten.", [f"Look at the ones: {a % 10}.", f"{a % 10} and {n} make 10.", f"We need {n} more."], f"Says {n + 10}: counts a ten that is not there.",
                 [f"Build {a} with rods and cubes.", "Add cubes until you can make a new rod."], [f"Draw a ten frame with {a % 10} dots.", "Count the empty boxes."], tier, f"What does {a % 10} need to make 10?", [with_eq(OWN, f"{a % 10} ones"), GK(["tf", a % 10, n, {"f": 1}], ["eq", f"{a % 10} + {n} = 10"]), with_eq(OWN, f"{a} + [{n}] = {t}")])
    return (one("How many more make 50?", 43, "", "Smaller: do 3 + ? = 10 first. Then 43 + ? = 50.", nc(tens_ones(4, 3, s=20))), one("Hamad has 65 stickers. He wants 70 stickers. How many more does he need?", 65, "stickers", "Smaller: do 5 + ? = 10 first. Then 65 + ? = 70.", nc(tens_ones(6, 5, s=20))))


def compose():
    src = "Compose and recompose shapes"
    six = shape_tiles(HEX6, cell=78, mode="dash", out=HXO); five = shape_tiles([([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], "blue") for x, y in ((0, 0), (1, 0), (2, 0), (1, 1), (1, 2))], cell=62, mode="fill")
    def one(q, n, pic, th, big, hands, tool, tier):
        return Q(src, q, f"{n} {th}", nc(pic), fr("{B} " + th), tool, f"how many {th} make the {big}", ["Put a mark on 1 small shape.", "Count each small shape: " + ", ".join(str(i) for i in range(1, n + 1)) + ".", f"{n} {th} make the {big}."], "Small shapes can make a big shape.", ["Mark the first small shape.", "Count each one 1 time.", f"There are {n} {th}."], f"Counts the first one 2 times: {n + 1}.", hands, ["Draw the big shape.", f"Draw lines to show {n} {th}."], tier, "Where do we start to count?", KE("", ", ".join(str(i) for i in range(1, n + 1)), f"[{n}] {th}"))
    return (one("How many triangles make the hexagon?", 6, six, "triangles", "hexagon", ["Take a hexagon block. Cover it with green triangles.", "Count the triangles."], [TB(["Part", "Triangles"], [["top half", "3"], ["bottom half", "3"], ["all", "6"]], "3 + 3 = [6] triangles.", "Put the 2 halves together.", "<b>6</b> triangles make a hexagon."), CNT(6, 3), TF(6)], "Fewer: count the triangles in the top half first: 3."),
            one("How many squares make this shape?", 5, five, "squares", "shape", ["Take square tiles. Make the same shape.", "Count the tiles."], [TB(["Row", "Squares"], [["top", "3"], ["middle", "1"], ["bottom", "1"], ["all", "5"]], "3 + 1 + 1 = [5] squares.", "Count row by row.", "<b>5</b> squares make the shape."), CNT(5), TF(5)], "Fewer: count the top row first: 3. Then go down."))


def hourmin():
    src = "Minutes in an hour"
    return (Q(src, "A movie is 1 hour and 5 minutes. How many minutes is that?", "65 minutes", svg.bar_model([(20, "1 hour"), (8, "5 min")], whole="?", unit=16, h=60, fs=30), fr("{B} minutes"), [TB(["Time", "Minutes"], [["1 hour", "60"], ["5 minutes", "5"], ["all", "65"]], "60 + 5 = [65] minutes.", "1 hour is 60 minutes.", "It is <b>65 minutes</b>."), BAR("?", [60, 5], 65), NL(50, 70, (60, 65), marks=[60], labels="ends")], "how many minutes the movie is", ["1 hour is 60 minutes.", "Add 5 more minutes: 60 + 5.", "60 + 5 = 65. It is 65 minutes."], "1 hour is 60 minutes.", ["1 hour is 60 minutes.", "Add 5 more.", "It is 65 minutes."], "Adds 1 + 5 = 6: 1 hour is 60 minutes.", ["Move the long hand all the way around: 60 minutes.", "Move it 5 more minutes."], ["Draw a bar for 60.", "Draw 5 more next to it."], "Give the first step: 1 hour is 60 minutes. Count on 5.", "How many minutes are in 1 hour?", KE("1 hour = 60 minutes", "60 + 5 = ?", "60 + 5 = [65]", h=190)),
            Q(src, "The game is 1 hour. 55 minutes are over. How many minutes are left?", "5 minutes", svg.bar_model([(20, "55 min"), (8, "?")], whole="1 hour", unit=16, h=60, fs=30), fr("{B} minutes"), [TB(["Time", "Minutes"], [["1 hour", "60"], ["over", "55"], ["left", "5"]], "60 − 55 = [5] minutes.", "1 hour is 60 minutes.", "<b>5 minutes</b> are left."), BAR(60, [55, "?"], 5), NL(50, 60, (55, 60), marks=[55, 60])], "how many minutes are left", ["1 hour is 60 minutes.", "Count on from 55: 56, 57, 58, 59, 60.", "55 + 5 = 60. 5 minutes are left."], "1 hour is 60 minutes.", ["1 hour is 60 minutes.", "Count on from 55 to 60.", "5 minutes are left."], "Uses 100: says 45. 1 hour is 60 minutes.", ["Put the long hand on 11: 55 minutes.", "Move it to 12. That is 5 more."], ["Draw a number line from 50 to 60.", "Jump from 55 to 60."], "Give the first step: 1 hour is 60 minutes. Count on from 55.", "How many minutes are in 1 hour?", KE("1 hour = 60 minutes", "55 + ? = 60", "55 + [5] = 60", h=190)))


def twosets(a, b, s=17):
    return labeled([nc(cube_rows(n, s=s, gap=3, col=c)) for n, c in ((a, "#2f6fd1"), (b, "#f28c28"))], gap=90)


def cmpobj():
    src = "Compare objects"
    def one(q, a, b, ans, w, tier):
        ta, tb = a // 10, b // 10
        return Q(src, q, ans, twosets(a, b), LETTERS("AB"), [TB(["Group", "Cubes"], [["A", f"{ta} tens {a % 10} ones"], ["B", f"{tb} tens {b % 10} ones"], [w, f"{(max if w == 'more' else min)(a, b)}"]], f"{ans} has {w}. The answer is [{ans}].", "Look at the tens first.", f"<b>{ans}</b> has {w} cubes."), BARS([("A", a), ("B", b)], f"{ans} has {w} cubes. The answer is [{ans}].", "Look at the tops of the bars.", f"<b>{ans}</b> has {w} cubes.", 60, 10), CMP(a, b)], f"the group with {w} cubes", [f"Count A: {ta} rows of 10 and {a % 10} more. That is {a}.", f"Count B: {tb} rows of 10 and {b % 10} more. That is {b}.", f"{ta} tens is more than {tb} tens. The answer is {ans}."], "Each full row is 10. Look at the tens first.", ["Count the full rows of 10.", "Look at the tens first.", f"The answer is {ans}."], f"Picks {'AB'['BA'.index(ans)]}: mixes up more and fewer.",
                 ["Build both groups with rods and cubes.", "Look at the rods first."], ["Draw the tens and ones of each group.", f"Put a ring around the group with {w}."], tier, "Which group has more full rows?", [with_eq(OWN, f"A: {a}"), with_eq(OWN, f"B: {b}"), DONE])
    return (one("Which group has more cubes?", 35, 27, "A", "more", "Fewer: count only the full rows of 10 in A and B."), one("Which group has fewer cubes?", 51, 49, "B", "fewer", "Fewer: count only the full rows of 10 in A and B."))


def barstory():
    src = "Solve one-step word problems within 20 using bar models"
    return (Q(src, "Maryam has 11 balloons. 4 balloons pop. How many balloons are left?", "7 balloons", svg.bar_model([(4, "4 pop"), (7, "?")], whole="11 balloons", unit=38, h=60, fs=30), fr("{B} balloons"), [BAR(11, [4, "?"], 7), NL(0, 20, (11, 7), marks=[11]), TF(7, 4)], "how many balloons are left", ["11 is the whole. 4 is the part that pops.", "Find the other part: 11 − 4.", "11 − 4 = 7. 7 balloons are left."], "Whole take away 1 part leaves the other part.", ["11 is the whole.", "Take away 4.", "7 balloons are left."], "Adds: 11 + 4 = 15.", ["Put out 11 cubes. Take away 4.", "Count what is left."], ["Draw a bar. Write 11 on top.", "Write 4 in 1 part. Find the other part."], "Smaller: 5 balloons, 2 pop. Then 11 balloons, 4 pop.", "Do we know the whole?", KE("4 + ? = 11", "11 − 4 = ?", "11 − 4 = [7]", h=190)),
            Q(src, "Khalid has 5 books. Khalid gets some more. Now there are 13 books. How many more did Khalid get?", "8 books", svg.bar_model([(5, "5"), (8, "?")], whole="13 books", unit=34, h=60, fs=30), fr("{B} books"), [BAR(13, [5, "?"], 8), NL(0, 20, (5, 13), marks=[5, 13]), TF(5, 8)], "how many more books Khalid got", ["13 is the whole. 5 is 1 part.", "Find the other part: 5 + ? = 13.", "5 + 8 = 13. Khalid got 8 more books."], "Count on from 5 to 13 to find the other part.", ["13 is the whole.", "Count on from 5 to 13.", "Khalid got 8 books."], "Adds: 5 + 13 = 18.", ["Put out 5 red cubes. Add blue cubes until there are 13.", "Count the blue cubes."], ["Draw a bar. Write 13 on top.", "Write 5 in 1 part. Find the other part."], "Give the first step: count on from 5 to 13. Count the jumps.", "Do we know the whole?", KE("5 + ? = 13", "13 − 5 = ?", "5 + [8] = 13", h=190)))


def findfourth():
    src = "Find a quarter"
    return (shares(src, 20, 4, "Find 1 fourth of 20.", "counters", "Smaller: find 1 fourth of 4 first. Then 20.", nc(group("counter", 20, s=48, per=10, col="#d62828")), "1 fourth"),
            shares(src, 12, 4, "There are 12 cars. 1 fourth of the cars are Ali’s. How many cars is that?", "cars", "Give the first step: draw 4 plates. Share the cars.", nc(group("car", 12, s=56, per=6)), "1 fourth"))


def string():
    src = "Compare lengths with a string"
    def one(q, rows, ans, w, tier):
        o = {r[0]: r[1] for r in rows}; L = [r[0] for r in rows]; k = L.index("string"); st = o["string"]
        other = [i for i in range(3) if i != k and "ABC"[i] != ans][0]
        return Q(src, q, ans, scmp(rows, letters=True, u=44, h=40, gap=22), LETTERS(), [TB(["Thing", "Next to the string"], [["ABC"[other], "longer" if o[L[other]] > st else "shorter"], [ans, w]], f"The answer is [{ans}].", "The string shows us which one is longer.", f"<b>{ans}</b> is {w} than the string."), YN(f"Is it [{w} than the string]?", w, [("ABC"[other], 0, f"{'ABC'[other]} is {'longer' if o[L[other]] > st else 'shorter'}"), (ans, 1, f"{ans} is {w}")], ans, "Look at the end of the string.", f"<b>{ans}</b> is {w} than the string."), BARS([("ABC"[i], r[1]) for i, r in enumerate(rows)], f"The string is {'ABC'[k]}. The answer is [{ans}].", f"Look for a bar that is {w} than the string.", f"<b>{ans}</b> is {w} than the string.", 10)],
                 f"the thing that is {w} than the string", ["All start at the same line. Find the end of the string.", f"The {L[other]} is {'longer' if o[L[other]] > st else 'shorter'} than the string.", f"The {L['ABC'.index(ans)]} is {w} than the string. The answer is {ans}."], "We can use a string to compare 2 things.", ["Find the end of the string.", f"Look for {'more' if w == 'longer' else 'less'} than the string.", f"The answer is {ans}."], f"Picks {'ABC'[other]}: mixes up longer and shorter.",
                 ["Cut a string. Hold it next to 2 things.", f"Which thing is {w}?"], ["Draw 3 lines from the same start.", "Draw a line down from the end of the string."], tier, "Where does the string end?", [OWN, OWN, with_eq(OWN, f"[{ans}]", h=230)])
    return (one("Which is longer than the string?", [("scarf", 9), ("string", 7), ("belt", 5)], "A", "longer", "Choice of 2: A or C? Which one goes past the string?"), one("Which is shorter than the string?", [("rope", 9), ("string", 5), ("pen", 3)], "C", "shorter", "Choice of 2: A or C? Which one stops before the string?"))


def threes():
    src = "Count in 3s"
    return (Q(src, "There are 3 pears on each plate. How many pears are on 7 plates?", "21 pears", nc(plates([3] * 7, kind="pear", r=13, s=30)), fr("{B} pears"), [EG(7, 3), NL(0, 21, *[(i, i + 3) for i in range(0, 21, 3)], step=3), BARE(7, 3)], "how many pears there are", ["Each plate has 3. Count in 3s.", "3, 6, 9, 12, 15, 18, 21.", "7 plates have 21 pears."], "Every plate has the same number, so we can count in 3s.", ["Count in 3s.", "Say 1 number for each plate.", "There are 21 pears."], "Adds: 7 + 3 = 10.", ["Put 3 counters on each of 7 plates.", "Count in 3s."], ["Draw 7 circles with 3 dots.", "Write 3, 6, 9 under them."], "Fewer: do 3 plates first: 3, 6, 9. Then go on to 7 plates.", "How many pears are on 1 plate?", KE("3, 6, 9 ...", "3, 6, 9, 12, 15, 18, 21", "7 plates: [21] pears")),
            Q(src, "Count in 3s. Write the missing numbers.", "51 and 57", track([45, 48, None, 54, None]), "", [NL(45, 57, *[(i, i + 3) for i in range(45, 57, 3)], step=3), {"k": "hundred", "shade": [45, 48, 54], "hide": [51, 57]}, TB(["Number", "3 more"], [["48", "48 + 3 = 51"], ["54", "54 + 3 = 57"]], "54 + 3 = 57. The numbers are [51 and 57].", "Count in 3s: 3 more each time.", "The numbers are <b>51 and 57</b>.")], "the 2 missing numbers", ["Count in 3s: each number is 3 more.", "3 more than 48 is 51.", "3 more than 54 is 57."], "We add 3 each time.", ["Add 3 each time.", "48 and 3 more is 51.", "The numbers are 51 and 57."], "Counts in 1s: 45, 48, 49.", ["Build 45 with rods and cubes.", "Add 3 cubes each time. Say the number."], ["Draw a number line.", "Draw jumps of 3."], "Pattern first: say 5, 8, 11, 14. What do we add each time?", "How much more is 48 than 45?", [OWN, GK(["trk", [45, 48, 51, 54, "?"], {"now": 2}]), DONE]))


def tenmore():
    src = "10 more, 10 less"
    def one(q, n, d, tier, wrong):
        r = n + d; w = "more" if d > 0 else "less"
        return Q(src, q, f"{r}", nc(tens_ones(*divmod(n, 10), s=21)), fr("{B}"), [{"k": "base10", "a": n, "b": 10, "op": "+" if d > 0 else "-", "cols": ["T", "O"]}, NL(min(n, r) // 10 * 10, max(n, r) // 10 * 10 + 10, (n, r), labels="ends"), {"k": "hundred", "shade": [n], "hide": [r]}], f"10 {w} than {n}", [f"{n} has {n // 10} tens and {n % 10} one{'s' if n % 10 > 1 else ''}.", f"10 {w} is 1 ten {w}: {r // 10} tens.", f"The ones stay the same. 10 {w} than {n} is {r}."], "Only the tens change. The ones stay the same.", [f"10 {w} is 1 ten {w}.", "The ones stay the same.", f"The answer is {r}."], wrong, [f"Build {n} with rods and cubes.", f"{'Add' if d > 0 else 'Take away'} 1 rod. Say the number."], [f"Draw {n // 10} lines and {n % 10} dot{'s' if n % 10 > 1 else ''}.", f"{'Draw 1 more line' if d > 0 else 'Cross out 1 line'}."], tier, "Do the ones change?", KE(f"{n // 10} tens", f"{r // 10} tens", f"{n} {'+' if d > 0 else '−'} 10 = [{r}]"))
    return (one("What is 10 more than 57?", 57, 10, "Prerequisite first: 5 tens and 1 more ten are 6 tens.", "Adds 1: 58."), one("What is 10 less than 91?", 91, -10, "Prerequisite first: 9 tens take away 1 ten is 8 tens.", "Takes away 1: 90."))


def unitfr():
    src = "Unit fractions"
    f = lambda d, pic, opts, tier, wrong: frac_choice(src, "What fraction is colored?", pic, opts, f"1/{d}", d, 1, [f"Count all the equal parts: {d}.", "1 part is colored.", f"1 of {d} equal parts is 1/{d}."], "The bottom number tells how many equal parts there are.", [f"There are {d} equal parts.", "1 part is colored.", f"The fraction is 1/{d}."], wrong, tier, "How many equal parts are there?", ["Draw a rectangle.", f"Make {d} equal parts. Color 1."])
    return (f(6, circle_parts([60] * 6, (1,), r=92), ["1/5", "1/6", "1/8"], "Point to 1 part at a time. Count to 6.", "Picks 1/5: does not count the colored part."), f(8, square_grid(2, 4, (5,), s=170), ["1/4", "1/7", "1/8"], "Point to 1 part at a time. Count to 8.", "Picks 1/7: does not count the colored part."))


def addon():
    src = "Add by counting on within 10"
    def one(q, a, b, pic, work, unit, tier):
        x, y = max(a, b), min(a, b); r = a + b
        return Q(src, q, f"{r}" + (f" {unit}" if unit else ""), pic, work, [NL(0, 10, *ones(x, r), marks=[x]), TF(x, y), BAR("?", [a, b], r)], f"how many {unit} there are" if unit else f"{a} + {b}", [f"Start with the greater number: {x}.", f"Count on {y}: " + ", ".join(str(i) for i in range(x + 1, r + 1)) + ".", f"{a} + {b} = {r}." + (f" There are {r} {unit}." if unit else "")], "Start with the greater number. It is faster.", [f"Start at {x}.", f"Count on {y} more.", f"The sum is {r}."], f"Counts {x} again and stops at {r - 1}.", [f"Put {x} cubes in a cup. Say {x}.", f"Put in {y} more. Count on."], [f"Write {x}. Draw {y} dots.", "Count on 1 for each dot."], tier, "Which number is greater?",
                 [OWN, GK(["nl", 0, 10, 1, {"j": [[i, i + 1, ""] for i in range(x, r)]}]), GK(["nl", 0, 10, 1, {"j": [[i, i + 1, ""] for i in range(x, r)]}], ["eq", f"{a} + {b} = [{r}]"])])
    return (one("Add. Count on.", 7, 3, nc(svg.side_by_side(group("counter", 7, s=48, per=4, col="#d62828"), group("counter", 3, s=48, per=3, col="#f5c518"), gap=60)), fr("7 + 3 = {B}"), "", "Fewer: do 7 + 1 first. Then 7 + 3."), one("There are 3 dogs and 5 cats. How many animals are there?", 3, 5, story_pic(3, 5, "dog", "cat", s=54), fr("{B} animals"), "animals", "Fewer: do 5 + 1 first. Then 5 + 3."))


def apart2():
    src = "Break apart numbers to 100 in different ways"
    def one(w, p1, tier):
        r = w - p1; t = w // 10 * 10; o = w % 10; e = t - p1
        return Q(src, "Find the missing part.", f"{r}", nc(PW(w, [p1, "?"], r=50)), fr("Part: {B}"), [BAR(w, [p1, "?"], r), {"k": "base10", "a": w, "b": p1, "op": "-", "cols": ["T", "O"]}, NL(p1, w // 10 * 10 + 10, (p1, t), (t, w), labels="ends")], "the missing part", [f"{w} has {w // 10} tens and {o} one{'s' if o > 1 else ''}. {p1} is {p1 // 10} tens.", f"{w // 10} tens take away {p1 // 10} tens leaves {e // 10} ten{'s' if e > 10 else ''}.", f"{e} and {o} make {r}. So {w} = {p1} + {r}."], "We can break apart a number in many ways.", [f"{p1} is {p1 // 10} tens.", f"{e // 10} ten{'s' if e > 10 else ''} and {o} one{'s are' if o > 1 else ' is'} left.", f"The missing part is {r}."], f"Says {o}: forgets the {e // 10} ten{'s' if e > 10 else ''}.",
                 [f"Build {w} with rods and cubes.", f"Take away {p1 // 10} rods. What is left?"], [f"Draw {w // 10} lines and {o} dot{'s' if o > 1 else ''}.", f"Put a ring around {p1 // 10} lines. Count the rest."], tier, f"How many tens are in {p1}?", [with_eq(OWN, f"{w} is the whole"), with_eq(OWN, f"{e} + {o}"), with_eq(OWN, f"{w} = {p1} + [{r}]")])
    return (one(53, 40, "Give the first step: 53 = 40 + 10 + 3."), one(71, 50, "Give the first step: 71 = 50 + 20 + 1."))


def back():
    src = "Subtraction - counting back"
    def one(q, a, b, pic, work, unit, tier):
        r = a - b
        return Q(src, q, f"{r}" + (f" {unit}" if unit else ""), pic, work, [NL(0, 10, *ones(a, r), marks=[a]), BAR(a, [b, "?"], r), TF(r, b)], f"how many {unit} are left" if unit else f"{a} − {b}", [f"Start at {a}.", f"Count back {b}: " + ", ".join(str(i) for i in range(a - 1, r - 1, -1)) + ".", f"{a} − {b} = {r}." + (f" {r} {unit} are left." if unit else "")], "When we subtract, we go back.", [f"Start at {a}.", f"Count back {b}.", f"{a} − {b} is {r}." if not unit else f"{r} {unit} are left."], f"Counts {a} as the first jump: {r + 1}.", [f"Put out {a} cubes.", f"Take away {b}, 1 at a time. Count back."], [f"Draw a number line from 0 to 10.", f"Start at {a}. Draw {b} jumps back."], tier, "Which way do we go on the line?",
                 [GK(["nl", 0, 10, 1, {"m": {str(a): "b"}}]), GK(["nl", 0, 10, 1, {"j": [[i, i - 1, ""] for i in range(a, r, -1)]}]), GK(["nl", 0, 10, 1, {"j": [[i, i - 1, ""] for i in range(a, r, -1)]}], ["eq", f"{a} − {b} = [{r}]"])])
    return (one("Subtract. Count back.", 9, 4, nl(0, 10, 10, labels="all", dots=[9], W=640, fs=28), fr("9 − 4 = {B}"), "", "Fewer: do 9 − 1 first. Then 9 − 4."), one("7 frogs sit on a log. 3 frogs jump off. How many frogs are left?", 7, 3, nc(group("frog", 7, s=62, per=7)), fr("{B} frogs"), "frogs", "Fewer: do 7 − 1 first. Then 7 − 3."))


def solidcount(src, what, items):
    def one(kind, name, col, n, rows, st, tier, wrong, tool3):
        return Q(src, f"How many {what} does this shape have?", f"{n} {what}", nc(solid(kind, size=160, color=col)), fr("{B} " + what), [SH3(what, name), TB(["Where", what.capitalize()], [[a, str(b)] for a, b in rows] + [["all", str(n)]], f"{' + '.join(str(b) for _, b in rows)} = [{n}] {what}.", {"edges": "An edge is where 2 faces meet.", "vertices": "A vertex is a corner."}[what], f"It has <b>{n} {what}</b>."), tool3], f"how many {what} the shape has", st + [f"{' + '.join(str(b) for _, b in rows)} = {n}. The shape has {n} {what}."],
                 {"edges": "An edge is a line where 2 faces meet.", "vertices": "A vertex is a corner. Edges meet there."}[what], [f"Count the {what} at the front." if kind == "prism" else f"Count the {what} at the bottom.", "Then count the others.", f"It has {n} {what}."], wrong, [f"Make the shape with sticks and clay balls.", f"Count the {'sticks' if what == 'edges' else 'clay balls'}."], ["Draw the shape.", f"Put a mark on each {'edge' if what == 'edges' else 'corner'}. Count."], tier, f"Can we see all the {what}?", KE(f"{rows[0][1]} {what}", " + ".join(str(b) for _, b in rows), " + ".join(str(b) for _, b in rows) + f" = [{n}]"))
    return tuple(one(*i) for i in items)


def edges3():
    return solidcount("Count edges on 3D shapes", "edges", (("prism", "triangular prism", "green", 9, [("front", 3), ("back", 3), ("long edges", 3)], ["Count the front triangle: 3. Count the back triangle: 3.", "Count the long edges between them: 3."], "Give the first step: the front triangle has 3 edges.", "Counts only the edges at the front: 3.", TF(9)),
                                                            ("pyramid", "square pyramid", "purple", 8, [("bottom", 4), ("going up", 4)], ["Count the edges at the bottom: 4.", "Count the edges that go up to the point: 4."], "Give the first step: the bottom is a square. It has 4 edges.", "Misses the edges at the back: 5.", BAR("?", [4, 4], 8))))


def verts3():
    return solidcount("Count vertices on 3D shapes", "vertices", (("pyramid", "square pyramid", "yellow", 5, [("bottom", 4), ("top", 1)], ["Count the corners at the bottom: 4.", "Count the point at the top: 1."], "Give the first step: the bottom is a square. It has 4 corners.", "Misses the corner at the back: 4.", TF(4, 1)),
                                                                 ("cuboid", "cuboid", "blue", 8, [("bottom", 4), ("top", 4)], ["Count the corners at the bottom: 4.", "Count the corners at the top: 4."], "Give the first step: the bottom has 4 corners.", "Misses the corner at the back: 7.", BAR("?", [4, 4], 8))))


def bonds100():
    src = "Bonds to 100 (tens)"
    def one(q, a, unit, work, tier):
        n = 100 - a
        return Q(src, q, f"{n}" + (f" {unit}" if unit else ""), svg.bar_model([(max(a, 25), str(a)), (max(n, 25), "?")], whole=100 if not unit else f"100 {unit}", unit=4.6, h=60, fs=32), work, [BAR(100, [a, "?"], n), NL(0, 100, (a, 100), marks=[a], step=10), PWT(100, a, "?", answer=n)], f"how many more make 100", [f"{a} is {a // 10} ten{'s' if a > 10 else ''}. 100 is 10 tens.", f"{a // 10} ten{'s' if a > 10 else ''} and {n // 10} tens make 10 tens.", f"{a} + {n} = 100. The missing number is {n}."], "10 tens make 100.", ["100 is 10 tens.", f"{a // 10} and {n // 10} make 10.", f"The missing number is {n}."], f"Says {n // 10}: that is how many tens. {n // 10} tens are {n}.",
                 ["Put out 10 rods. That is 100.", f"Move {a // 10} rod{'s' if a > 10 else ''} to one side. Count the rest."], [f"Draw 10 lines for 100.", f"Put a ring around {a // 10}. Count the rest."], tier, "How many tens make 100?", KE(f"{a} + ? = 100", f"{a // 10} ten{'s' if a > 10 else ''} + {n // 10} tens = 10 tens", f"{a} + [{n}] = 100", h=190))
    return (one("Find the missing number.", 70, "", fr("70 + {B} = 100"), "Smaller: do 7 + ? = 10 first. Then 70 + ? = 100."), one("A bike is 100 riyals. Dana has 10 riyals. How many more riyals does Dana need?", 10, "riyals", fr("{B} riyals"), "Smaller: do 1 + ? = 10 first. Then 10 + ? = 100."))


# ------------------------------------------------------------ days 16 to 19
def tensline():
    src = "10s on the number line to 100"
    def one(q, lo, n, tier, wrong):
        k = (n - lo) // 10; seq = ", ".join(str(i) for i in range(lo + 10, n + 1, 10)); step = [[i, i + 10, ""] for i in range(lo, n, 10)]
        return Q(src, q, f"{n}", nl(lo, 100, (100 - lo) // 10, labels=[lo, 100], arrows=[(n, "")], W=640, fs=32), fr("{B}"), [NL(lo, 100, *[(i, i + 10) for i in range(lo, n, 10)], step=10, labels="ends"), STICK(10) if not lo else B10(n), TB(["Mark", "Number"], [["start", f"{lo}"], ["1 mark", f"{lo + 10}"], [f"{k} marks", f"{n}"]], f"The arrow is at [{n}].", "Each mark is 10 more.", f"The number is <b>{n}</b>.")], "the number at the arrow", [f"The line goes from {lo} to 100. Each mark is 10.", f"Count in 10s: {seq}.", f"The arrow is at {n}."], "The spaces are equal. Each space is 10.", [f"Start at {lo}.", "Count in 10s.", f"The number is {n}."], wrong, ["Put 1 rod for each mark.", "Count in 10s."], [f"Draw a line from {lo} to 100.", "Draw 1 jump of 10 for each mark."], tier, "How much is 1 mark?",
                 [OWN, GK(["nl", lo, 100, 10, {"j": step, "l": [lo, 100]}]), GK(["nl", lo, 100, 10, {"j": step, "l": [lo, n, 100]}], ["eq", f"[{n}]"])])
    return (one("What number is at the arrow?", 0, 70, "Fewer: point to 10, 20, 30. Then go on to the arrow.", "Says 7: counts the marks in 1s."), one("What number is at the arrow?", 50, 90, "Fewer: point to 50, 60, 70. Then go on to the arrow.", "Says 40: starts to count at 0."))


def cmpsums():
    src = "Compare number sentences"
    def one(a, b, tier, wrong):
        x, y = sum(a), sum(b); s = ">" if x > y else "<" if x < y else "="; L, M = f"{a[0]} + {a[1]}", f"{b[0]} + {b[1]}"
        return Q(src, "Write &lt;, &gt; or =.", f"{L} {s} {M}", two_bars(a, b, L, M), fr(f"{L} " + "{S}" + f" {M}"), [BARS([(L, x), (M, y)], f"So {L} [{s}] {M}.", "The bars show both totals.", f"{x} and {y}.", 12, 2) if s != "=" else {"k": "equationbalance", "left": L, "right": M, "show": "cubes"}, TB(["Side", "Total"], [[L, f"{x}"], [M, f"{y}"]], f"So {L} [{s}] {M}.", "Find both totals first.", f"{x} <b>{s}</b> {y}.".replace("<b><", "<b>&lt;")), CMP(x, y)], "the sign", [f"Find the left side: {L} = {x}.", f"Find the right side: {M} = {y}.", f"{x} {s} {y}. So {L} {s} {M}."], "Find both totals. Then compare them." if s != "=" else "= means both sides are the same.", [f"{L} is {x}.", f"{M} is {y}.", f"{x} is {'less than' if s == '<' else 'greater than' if s == '>' else 'equal to'} {y}."], wrong,
                 [f"Make {L} with cubes. Make {M} with cubes.", "Put the towers side by side."], [f"Draw {x} dots and {y} dots in 2 rows.", "Match them."], tier, "What is the total of each side?", KE(f"{L} = {x}", f"{M} = {y}", f"{x} [{s}] {y}"))
    return (one((7, 2), (5, 6), "Partly done: write 9 under the left side. Students find the right side.", "Looks only at 7 and 5: says >."), one((3, 8), (9, 2), "Partly done: write 11 under the left side. Students find the right side.", "Looks only at 3 and 9: says <."))


def findwhole():
    src = "Find the whole"
    def one(q, e, d, word, unit, pic, tier):
        w = e * d
        return Q(src, q, f"{w}" + (f" {unit}" if unit else ""), pic, fr("{B} " + unit) if unit else fr("{B}"), [EG(d, e) if unit else BAR("?", [e] * d, w), BARE(d, e), NL(0, 20, *[(i * e, i * e + e) for i in range(d)])], "the whole", [f"The whole has {d} equal parts.", f"Each part is {e}: " + " + ".join([str(e)] * d) + ".", " + ".join([str(e)] * d) + f" = {w}. The whole is {w}."], "All the equal parts together make the whole.", [f"There are {d} equal parts.", f"Each part is {e}.", f"The whole is {w}."], f"Says {e}: that is only 1 part.", [f"Put {e} counters on each of {d} plates.", "Put them together. Count all."], [f"Draw a bar with {d} equal parts.", f"Write {e} in each part. Add."], tier, "Is it a part or the whole?", KE(f"{d} equal parts", " + ".join([str(e)] * d), " + ".join([str(e)] * d) + f" = [{w}]", h=190))
    return (one("One half is 7. What is the whole?", 7, 2, "one half", "", nc(numbar(2, vals=["7", ""], whole="?", w=440, h=70, fs=34)), "Smaller: one half is 2. What is the whole? Then 7."), one("1 fourth of the eggs is 5 eggs. How many eggs are there in all?", 5, 4, "1 fourth", "eggs", nc(numbar(4, vals=["5", "", "", ""], whole="?", w=440, h=70, fs=34)), "Smaller: 1 fourth is 2. What is the whole? Then 5."))


def estimate():
    src = "Estimate numbers on a number line"
    def one(n, opts, st, say, wrong, tier, ask):
        side = "less" if n < 50 else "more"; assert sum((o < 50) == (n < 50) for o in opts) == 1
        return Q(src, "Which number is at the arrow?", f"{n}", nl(0, 100, 2, labels=[0, 50, 100], arrows=[(n, "")], W=640, fs=32), choices([str(o) for o in opts]), [NL(0, 100, marks=[n], step=10), {"k": "zoomline", "n": n, "from": 0, "to": 100, "levels": 2, "answer": n}, TB(["Number", "Less or more than 50?"], [(str(o), "less than 50" if o < 50 else "more than 50") for o in opts], f"The arrow shows {side} than 50. The answer is [{n}].", f"Only {n} is {side} than 50.", f"Only {n} / is {side} than 50.")], "the number at the arrow", st, "50 is in the middle. It helps us to find the number.", say, wrong, ["Hold a string from 0 to 100. Fold it in half: 50.", "Put a clip at the arrow."], ["Draw a line from 0 to 100.", "Put 50 in the middle."], tier, ask, [OWN, with_eq(OWN, "less than 50" if n < 50 else "more than 50"), with_eq(OWN, f"[{n}]")])
    return (one(25, [25, 55, 95], ["50 is in the middle of the line.", "The arrow is before 50. So it is less than 50.", "55 and 95 are more than 50. The number is 25."], ["50 is in the middle.", "The arrow is before 50.", "The number is 25."], "Picks 55: it is after the middle.", "Choice of 2: is the number less than 50 or more than 50?", "Is the arrow before or after 50?"),
            one(71, [11, 45, 71], ["50 is in the middle of the line.", "The arrow is after 50. So it is more than 50.", "11 and 45 are less than 50. The number is 71."], ["50 is in the middle.", "The arrow is after 50.", "The number is 71."], "Picks 45: it is before the middle.", "Choice of 2: is the number less than 50 or more than 50?", "Is the arrow before or after 50?"))


def related():
    src = "Related facts"
    def one(a, b, sg, tier):
        r = a + b if sg == "+" else a - b
        pic = nc(svg.side_by_side(tens_ones(a, 0, s=19), tens_ones(b, 0, s=19), gap=60)) if sg == "+" else nc(tens_ones(a, 0, s=19))
        return Q(src, f"{a} {sg} {b} = {r}. Use it to {'add' if sg == '+' else 'subtract'}.", f"{10 * r}", pic, fr(f"{10 * a} {sg} {10 * b} = " + "{B}"), [{"k": "base10", "a": 10 * a, "b": 10 * b, "op": "+" if sg == "+" else "-", "cols": ["T", "O"]}, NL(0, 100, (10 * a, 10 * r), marks=[10 * a], step=10), TB(["Ones", "Tens"], [[f"{a}", f"{10 * a}"], [f"{b}", f"{10 * b}"], [f"{r}", f"{10 * r}"]], f"{10 * a} {sg} {10 * b} = [{10 * r}].", f"{r} ones and {r} tens go together.", f"{10 * a} {sg} {10 * b} is <b>{10 * r}</b>.")], f"{10 * a} {sg} {10 * b}", [f"{10 * a} is {a} tens. {10 * b} is {b} tens.", f"{a} tens {'and' if sg == '+' else 'take away'} {b} tens {'are' if sg == '+' else 'leaves'} {r} tens.", f"{r} tens are {10 * r}. So {10 * a} {sg} {10 * b} = {10 * r}."], "Tens work like ones.", [f"{a} {'and' if sg == '+' else 'take away'} {b} is {r}.", "Now they are tens.", f"The answer is {10 * r}."], f"Says {r}: forgets that they are tens.",
                 [f"Put out {a} rods." + (f" Put out {b} more." if sg == "+" else f" Take away {b}."), "Count in 10s."], [f"Draw {a} lines." + (f" Draw {b} more." if sg == "+" else f" Cross out {b}."), "Count in 10s."], tier, "How many tens are there?", KE(f"{a} {sg} {b} = {r}", f"{a} tens {sg} {b} tens = {r} tens", f"{10 * a} {sg} {10 * b} = [{10 * r}]"))
    return (one(5, 3, "+", "Pattern first: 5 + 3 apples, 5 + 3 tens. Then 50 + 30."), one(9, 5, "−", "Pattern first: 9 − 5 apples, 9 − 5 tens. Then 90 − 50."))


def threefourths():
    src = "Recognize three quarters"
    return (share_letters(src, "3 fourths", 4, "Which shape shows 3 fourths?", [rect_parts([1] * 4, (0,), w=160, h=110), circle_parts([90] * 4, (0, 1, 2), r=60), rect_parts([1] * 4, (0, 1), w=160, h=110)], [("A", 0, "A has 1 of 4 parts colored"), ("B", 1, "B has 3 of 4 parts colored"), ("C", 0, "C has 2 of 4 parts colored")], "B", "3 fourths is 3 of 4 equal parts.", "Picks A: 3 parts are white, not colored.", "How many parts are colored?", "Fewer: count only the colored parts in A and B.", n=3),
            frac_choice(src, "What fraction is colored?", square_grid(2, 2, (0, 1, 2), s=170), ["1/4", "2/4", "3/4"], "3/4", 4, 3, ["The square has 4 equal parts.", "3 parts are colored.", "3 of 4 equal parts is 3 fourths: 3/4."], "3 fourths is 3 of 4 equal parts.", ["4 equal parts.", "3 parts are colored.", "The fraction is 3/4."], "Picks 1/4: that is the white part.", "Give the first step: there are 4 equal parts. How many are colored?", "How many parts are colored?", ["Draw a square with 4 equal parts.", "Color 3 parts."]))


def ones1():
    src = "Add and subtract 1s"
    def one(q, a, b, sg, unit, work, tier):
        r = a + b if sg == "+" else a - b; o = a % 10; t = a // 10 * 10
        pic = nc(svg.side_by_side(tens_ones(a // 10, o, s=20), group("counter", b, s=34, per=3, col="#f5c518"), gap=50)) if sg == "+" else nc(tens_ones(a // 10, o, s=20))
        return Q(src, q, f"{r}" + (f" {unit}" if unit else ""), pic, work, [{"k": "base10", "a": a, "b": b, "op": "+" if sg == "+" else "-", "cols": ["T", "O"]}, NL(t, t + 10, (a, r), marks=[a]), PV(r)], f"how many {unit} are left" if unit else f"{a} {sg} {b}", [f"{a} has {a // 10} tens and {o} one{'s' if o > 1 else ''}.", f"{'Add' if sg == '+' else 'Take away'} the ones: {o} {sg} {b} = {r % 10}.", f"The tens stay the same. {a} {sg} {b} = {r}."], "Only the ones change. The tens stay the same.", [f"Look at the ones.", f"{o} {'and' if sg == '+' else 'take away'} {b} is {r % 10}.", f"The answer is {r}."], f"{'Adds' if sg == '+' else 'Takes away'} {b} tens.", [f"Build {a} with rods and cubes.", f"{'Add' if sg == '+' else 'Take away'} {b} cubes."], [f"Draw {a // 10} lines and {o} dot{'s' if o > 1 else ''}.", f"{'Draw' if sg == '+' else 'Cross out'} {b}{' more' if sg == '+' else ''} dots."], tier, "Do the tens change?", KE("", f"{o} {sg} {b} = {r % 10}", f"{a} {sg} {b} = [{r}]"))
    return (one("Add.", 71, 6, "+", "", fr("71 + 6 = {B}"), "Smaller: do 1 + 6 first. Then 71 + 6."), one("There are 59 pens. 7 pens are lost. How many pens are left?", 59, 7, "−", "pens", fr("{B} pens"), "Smaller: do 9 − 7 first. Then 59 − 7."))


def balance():
    src = "Missing number problems"
    def one(a, b, c, tier):
        t = a + b; n = t - c; d = c - a
        return Q(src, f"{a} + {b} = {c} + ?. Find the missing number.", f"{n}", bars2([a, b], [c, "?"], t), fr("{B}"), [{"k": "equationbalance", "left": f"{a} + {b}", "right": f"{c} + ?", "answer": n, "show": "cubes"}, BAR(t, [c, "?"], n), TB(["Side", "Total"], [[f"{a} + {b}", f"{t}"], [f"{c} + {n}", f"{t}"]], f"{c} and [{n}] make {t}.", "Both sides must be the same.", f"{a} + {b} = {c} + <b>{n}</b>.")], "the missing number", [f"Find the left side: {a} + {b} = {t}.", f"The right side must be {t} too: {c} + ? = {t}.", f"{c} + {n} = {t}. The missing number is {n}."], "= means both sides are the same.", [f"{a} and {b} make {t}.", f"The other side is {t} too.", f"The missing number is {n}."], f"Writes {t}: that is the total of the left side.", [f"Make a tower of {a} red cubes and {b} blue cubes.", f"Make a tower of {c} cubes next to it. Add cubes until they match."], [f"Draw 2 bars of the same length.", f"Write {a} and {b} in one. Write {c} in the other."], tier, "What does = mean?", KE(f"{a} + {b} = {t}", f"{c} + ? = {t}", f"{c} + [{n}] = {t}"))
    return (one(9, 5, 10, "Partly done: 9 + 5 = 14. What does 10 need to make 14?"), one(7, 6, 8, "Partly done: 7 + 6 = 13. What does 8 need to make 13?"))


def bars2(p, q, t, w=476, h=62):
    """2 bars of the same length, one under the other; "?" is the part to find."""
    b = ""
    for r, L in enumerate((p, q)):
        x = 6
        for i, v in enumerate(L):
            k = v if v != "?" else t - L[1 - i]; ww = k / t * w
            b += f'<rect x="{x:.1f}" y="{6 + r * (h + 12)}" width="{ww:.1f}" height="{h}" fill="{("#d6ecd0", "#fde2a7")[i]}" stroke="#222" stroke-width="3" data-cell="0"/><text x="{x + ww / 2:.1f}" y="{6 + r * (h + 12) + h / 2 + 12}" font-family="Andika, sans-serif" font-size="34" font-weight="700" text-anchor="middle">{v}</text>'; x += ww
    return svg._svg(w + 12, 2 * h + 24, b)


def turns():
    src = "Shape patterns with turns"
    DIR = {0: "up", 90: "right", 180: "down", 270: "left"}
    def one(ang, opts, ans, steps, say, why, wrong, tier):
        n = DIR[opts["ABC".index(ans)]]
        return Q(src, "Which arrow comes next?", ans, svg.stack(nc(tpat("arrow", ang, blanks=0, s=62, gap=14)), nc(turn_tiles("arrow", opts, s=62, gap=46)), gap=26), LETTERS(), [TB(["Arrow", "It points"], [[f"{i + 1}", DIR[a]] for i, a in enumerate(ang) if i >= len(ang) - 3] + [["next", n]], f"Next it points {n}. The answer is [{ans}].", why, f"<b>{ans}</b> comes next."), YN(f"Does it point [{n}]?", n, [(l, l == ans, f"{l} points {DIR[o]}") for l, o in zip("ABC", opts)], ans, why, f"<b>{ans}</b> comes next."), {"k": "turns", "job": "spin", "sh": "arrow", "start": DIR[ang[0]], "q": (ang[1] - ang[0]) // 90, "shown": len(ang), "next": 1, "also": f"Circle *{ans}*."}], "the arrow that comes next", steps, why, say, wrong, ["Hold a paper arrow. Turn it like the pattern.", "Say where it points each time."], ["Draw the arrows in a row.", "Write up, right, down or left under them."], tier, "Where does the last arrow point?", [OWN, OWN, DONE])
    return (one([0, 90, 180], [270, 0, 90], "A", ["The arrows point up, right, down.", "Each arrow makes a quarter turn.", "Next it points left. The answer is A."], ["Up, right, down.", "Turn 1 more time: left.", "The answer is arrow A."], "Each arrow turns the same way.", "Picks B: starts the pattern again too soon.", "Act it out: point up, right, down with your arm. What is next?"),
            one([90, 270, 90, 270, 90], [0, 90, 270], "C", ["The arrows point right, left, right, left, right.", "Right and left come again and again.", "After right comes left. The answer is C."], ["Right, left, right, left, right.", "After right comes left.", "The answer is arrow C."], "The same 2 arrows come again and again.", "Picks B: does the last arrow again.", "Say it first: right, left, right, left, right ... What is next?"))


def draw2():
    src = "Draw 2D shapes"
    A, B, C, D, E_ = (100, 8), (190, 74), (156, 180), (44, 180), (10, 74)
    dot = lambda p: f'<circle cx="{p[0] + 6}" cy="{p[1] + 6}" r="7" fill="#222"/>'
    ln = lambda p, q: f'<line x1="{p[0] + 6}" y1="{p[1] + 6}" x2="{q[0] + 6}" y2="{q[1] + 6}" stroke="#1857b8" stroke-width="6" stroke-linecap="round"/>'
    un = svg._svg(212, 200, ln(E_, A) + ln(A, B) + "".join(map(dot, (A, B, C, D, E_))))
    tri = lambda pts, closed=1: svg._svg(136, 120, f'<path d="M' + "L".join(f"{x} {y}" for x, y in pts) + ("Z" if closed else "") + '" fill="none" stroke="#1857b8" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    return (Q(src, "We draw a pentagon. How many more sides do we need?", "3 sides", un, fr("{B} sides"), [TB(["Sides", "How many"], [["pentagon", "5"], ["now", "2"], ["more", "3"]], "5 − 2 = [3] more sides.", "A pentagon has 5 sides.", "We need <b>3</b> more sides."), BAR(5, [2, "?"], 3), NL(0, 10, *ones(2, 5), marks=[2])], "how many more sides we need", ["A pentagon has 5 sides.", "We have 2 sides now.", "5 − 2 = 3. We need 3 more sides."], "A pentagon has 5 straight sides.", ["A pentagon has 5 sides.", "We have 2 sides.", "We need 3 more sides."], "Says 5: counts all the sides.", ["Make a pentagon with 5 sticks.", "Take 2 sticks away. How many are gone?"], ["Copy the 5 dots.", "Draw the sides that are missing."], "Give the first step: a pentagon has 5 sides. Count the sides now.", "How many sides does a pentagon have?", KE("5 sides", "5 − 2 = ?", "5 − 2 = [3]")),
            Q(src, "Which drawing is a triangle?", "C", labeled([tri([(16, 16), (120, 30), (100, 104), (24, 96)]), tri([(20, 104), (66, 14), (118, 104), (56, 104)], 0), tri([(14, 104), (44, 12), (122, 88)])], gap=54), LETTERS(), [YN("Is it a [triangle]?", "a triangle", [("A", 0, "A has 4 sides"), ("B", 0, "B is open"), ("C", 1, "C has 3 sides and is closed")], "C", "A triangle has 3 sides. It is closed.", "<b>C</b> is a triangle."), TB(["Drawing", "What we see"], [["A", "4 sides"], ["B", "open"], ["C", "3 sides, closed"]], "C is a triangle. The answer is [C].", "A triangle has 3 sides. It is closed.", "<b>C</b> is a triangle."), BARS([("A", 4), ("B", 3), ("C", 3)], "B is open, so it is not a triangle. The answer is [C].", "A triangle has 3 sides. It is closed.", "<b>C</b> is a triangle.", 5)], "the drawing of a triangle", ["A triangle has 3 straight sides. It is closed.", "A has 4 sides. B is open: the sides do not meet.", "C has 3 sides and is closed. The answer is C."], "All 3 sides of a triangle must meet.", ["3 straight sides.", "The sides must meet.", "The answer is drawing C."], "Picks B: there is a gap, so it is open.", ["Make a triangle with 3 sticks.", "Make sure the ends touch."], ["Draw 3 dots.", "Join them with 3 straight lines."], "Choice of 2: look at only B and C. Which one has a gap?", "Do all the sides meet?", [OWN, OWN, DONE]))


# ------------------------------------------------------------ the 19 days: 4 lessons each, a problem of each done together, then alone in another order
DAYS = {1: (tens, make10, sides, oclock), 2: (pvchart, join, partswhole, tallies), 3: (compare, factfam, faces, tables), 4: (count2510, sub10, equalparts, objects_long),
        5: (expanded, put, sort2, blockgraph), 6: (count120, bonds10, half, lengths), 7: (apart, add3, flatsolid, picread), 8: (ordernums, addacross, findhalf, dayhours),
        9: (onesline, morefewer, vertices, cubesmeasure), 10: (to20, tens2, quarter, orderlong), 11: (words, missing, solidsort, picdraw), 12: (by10, nextten, compose, hourmin), 13: (cmpobj, barstory, findfourth, string),
        14: (threes, tenmore, unitfr, addon), 15: (apart2, back, edges3, bonds100), 16: (tensline, cmpsums, findwhole, verts3), 17: (estimate, related, threefourths, ones1),
        18: ((compare,), balance, turns, (sub10,)), 19: ((tens,), (make10,), draw2, (missing,))}
ORDER = [(2, 3, 0, 1), (1, 0, 3, 2), (3, 2, 1, 0), (2, 0, 3, 1), (1, 3, 0, 2)]
CC = {1: "1.NBT.B.2, 1.OA.C.6, 1.G.A.1, 1.MD.B.3", 2: "1.NBT.B.2, 1.OA.A.1, 1.G.A.3, 1.MD.C.4", 3: "1.NBT.B.3, 1.OA.B.4, 1.G.A.1, 1.MD.C.4", 4: "1.NBT.A.1, 1.OA.C.6, 1.G.A.3, 1.MD.A.2", 5: "1.NBT.B.2, 1.OA.A.1, 1.G.A.1, 1.MD.C.4", 6: "1.NBT.A.1, 1.OA.C.6, 1.G.A.3, 1.MD.A.1", 7: "1.NBT.B.2, 1.OA.A.2, 1.G.A.1, 1.MD.C.4",
      8: "1.NBT.B.3, 1.NBT.C.4, 1.G.A.3, 1.MD.B.3", 9: "1.NBT.B.2, 1.OA.A.1, 1.G.A.1, 1.MD.A.2", 10: "1.NBT.B.2, 1.NBT.C.4, 1.G.A.3, 1.MD.A.1", 11: "1.NBT.A.1, 1.OA.D.8, 1.G.A.1, 1.MD.C.4", 12: "1.NBT.B.2, 1.NBT.C.4, 1.G.A.2, 1.MD.B.3", 13: "1.NBT.B.3, 1.OA.A.1, 1.G.A.3, 1.MD.A.1",
      14: "1.NBT.A.1, 1.NBT.C.5, 1.G.A.3, 1.OA.C.5", 15: "1.NBT.B.2, 1.OA.C.5, 1.G.A.1, 1.NBT.C.4", 16: "1.NBT.B.2, 1.OA.D.7, 1.G.A.3, 1.G.A.1", 17: "1.NBT.B.2, 1.NBT.C.4, 1.G.A.3, 1.NBT.C.6",
      18: "1.NBT.B.3, 1.OA.D.8, 1.G.A.1, 1.OA.C.6", 19: "1.NBT.B.2, 1.OA.C.6, 1.G.A.1, 1.OA.D.8"}


def make(n):
    pairs = [f() if callable(f) else f[0](1) for f in DAYS[n]]
    pairs = [tuple(p) for p in pairs]
    return day(n, "Grade 1", [p[0] for p in pairs] + [pairs[i][1] for i in ORDER[n % 5]], CC[n], tools=("bundles", "tenframe", "numberline", "barmodel"))
