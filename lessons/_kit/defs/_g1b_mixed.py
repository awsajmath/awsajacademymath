"""The 136 problems of Grade 1 mixed review days 20 to 36 (weeks 33, 34 and 36 to 38). Each day takes 4 lessons of the year
and has 2 new problems from each; no lesson is used twice. Days 1 to 19 are in _g1a_mixed.py: to keep the problems
different, the numbers here start from an even number. Every answer is worked out again by
handoff/team/tests/mixed_review_solve_g1b.py."""
import math, re
import svg
from lessons import choices
from defs._mixed_review import P, day, OWN, DONE
from defs._yb18 import fr, frs, pick, labeled, circle_parts
from defs._k_w09 import tfn, b10, trk
from defs._yb24 import hstack, vstack
from defs._yb36 import tally, dtable, blocks, array
from defs._yb52 import pictogram
from defs._yb32 import lines_abc
from defs._yb43 import clk, tpat, tiles
from defs._yb40 import loops
from defs._yb73 import straws, nlj
from defs._yb61_b import pvc
from defs._yb01 import tens_ones
from defs._g2_w09 import bm, cmp
from defs._facts20 import two_rows
from defs._cc_b2 import thing
from defs.g1_partition_numbers_to_100 import PW as pwpic
from defs._g1_shapes import pic, pics, solid, solids, TRI, SQUARE, HEX, TRAP, PENT_FAT, KITE, RECT
from defs._gapg1 import TF, NL, BUN, PV, HUND, BARPW, BARCMP, EQG, PW, FB, CMP, SH2, SH3, CNT, UM

INK, RED, BLU, YEL = "#222", "#d62828", "#2F6FD1", "#f2c300"
F = 'font-family="Arial, Helvetica, sans-serif"'


# ------------------------------------------------------------ small helpers: the Steps pictures, the tools, a few drawings
def G(*b): return {"k": "gk", "p": list(b)}
def E(*rows, pic=None, h=230):
    """number sentences under a picture ([7]: the number in a box)"""
    q = [G(*[["eq", r, 34] for r in rows])]
    return q[0] if pic is None else [dict(pic, h=h) if pic["k"] == "own" else pic] + q
def B10(n): return {"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}
def CUBE(*n): return {"k": "cube", "towers": list(n)}
def TRK(lo, hi, *hide, **k): return dict({"k": "numbertrack", "from": lo, "to": hi, "hide": list(hide)}, **k)
def PART(n, s=1): return {"k": "partition", "shape": "rectangle", "parts": n, "shade": s}
def TALLY(c, v): return {"k": "tally", "cats": c, "counts": v}
def PIC(c, v, unit="children"): return {"k": "pictogram", "mode": "picture", "cats": c, "vals": v, "key": 1, "unit": unit, "icon": "circle"}
def CHART(c, v): return {"k": "barchart", "cats": c, "vals": v, "step": 1, "max": max(10, max(v))}
def TABLE(col, c, v, corner): return {"k": "datatable", "cols": [col], "rows": c, "data": [[x] for x in v], "corner": corner}
def WALK(rows, a, ask, head=("Do", "We get")):
    """a table that fills in 1 row at a time: [what we do, what we get]"""
    say = [ask] + [f"{x} is |{y}|." for x, y in rows]; say[-1] += f" The answer{'s are' if ' and ' in a else ' is'} [{a}]. // {ask} // {rows[-1][0]} is {rows[-1][1]}."
    return TABLE(head[1], [x[0] for x in rows], [x[1] for x in rows], head[0]) | {"work": {"do": "table", "head": list(head), "rows": [[x, f"{y}@{i + 1}"] for i, (x, y) in enumerate(rows)], "hl": [-1] + list(range(len(rows))), "say": say, "eq": ["Answer:", a]}}
def CLK(t, **k): return dict({"k": "clock", "time": t}, **k)
def T(x, y, s, z=26, c=INK, w=700): return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="middle">{s}</text>'
def RC(x, y, w, h, c, sw=2.4): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width="{sw}" data-cell="0"/>'


def aline(lo, hi, step, at, labels, w=600):
    """a number line with a red arrow at one mark"""
    X = lambda v: 34 + (v - lo) / (hi - lo) * (w - 68)
    b = f'<line x1="14" y1="72" x2="{w - 14}" y2="72" stroke="{INK}" stroke-width="3.2"/>'
    for v in range(lo, hi + 1, step):
        b += f'<line x1="{X(v):.1f}" y1="60" x2="{X(v):.1f}" y2="84" stroke="{INK}" stroke-width="2.6"/>' + (T(X(v), 114, v, 28) if v in labels else "")
    x = X(at); b += f'<line x1="{x:.1f}" y1="6" x2="{x:.1f}" y2="40" stroke="{RED}" stroke-width="6"/><polygon points="{x:.1f},56 {x - 12:.1f},36 {x + 12:.1f},36" fill="{RED}"/>'
    return svg._svg(w, 122, b)


def row_of(kind, n, unit="cube", u=44, more=0, color=None):
    """a thing that lies over a row of cubes or paper clips; more: units after its end"""
    b = f'<line x1="8" y1="4" x2="8" y2="92" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/><line x1="{8 + n * u}" y1="4" x2="{8 + n * u}" y2="92" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>' + thing(kind, 8, 8 + n * u, 12, 30, color)
    for i in range(n + more):
        x = 8 + i * u
        b += RC(x, 56, u, 34, "#8FBCE6") if unit == "cube" else f'<rect class="clip" x="{x + 2}" y="58" width="{u - 4}" height="24" rx="12" fill="none" stroke="#5F6B7A" stroke-width="4"/><rect x="{x + 11}" y="64" width="{u - 19}" height="12" rx="6" fill="none" stroke="#5F6B7A" stroke-width="3"/>'
    return svg._svg(16 + (n + more) * u, 96, b)


def pad(p, l=0, t=0, r=0, b=0):
    """more room around a picture, so the ring around a letter is not cut"""
    w, h = [float(x) for x in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p).groups()]; i = p.strip()
    return svg._svg(round(w + l + r, 1), round(h + t + b, 1), f'<g transform="translate({l},{t})">{i[i.index(">") + 1:i.rindex("</svg>")]}</g>')


def cards(*v):
    b = "".join(f'<rect x="{4 + i * 130}" y="4" width="110" height="80" rx="12" fill="#FFF8E1" stroke="{INK}" stroke-width="3" data-cell="0"/>' + T(59 + i * 130, 59, n, 44) for i, n in enumerate(v))
    return svg._svg(4 + len(v) * 130 - 16, 88, b)


def sign(l, r, z=40):
    """l ( ) r: the circle is the place for <, > or ="""
    wl, wr = len(l) * z * .56 + 12, len(r) * z * .56 + 12
    return f'<svg data-write="1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wl + wr + 90:.0f} 70" width="{wl + wr + 90:.0f}" height="70">' + T(wl / 2, 49, l, z) + f'<circle data-cell="1" cx="{wl + 45:.1f}" cy="35" r="30" fill="white" stroke="{INK}" stroke-width="2.6"/>' + T(wl + 90 + wr / 2, 49, r, z) + "</svg>"


def strip(ws, on=(), w=170, h=100):
    """a rectangle cut in parts of these sizes; the parts in on are shaded"""
    t, x, b = sum(ws), 3, ""
    for i, k in enumerate(ws): b += RC(x, 3, k / t * w, h, "#F6B26B" if i in on else "white", 3); x += k / t * w
    return svg._svg(w + 6, h + 6, b)


def square4(on=(), s=130, split=False):
    """a square cut in 4 equal squares"""
    return svg._svg(s + 6, s + 6, "".join(RC(3 + i % 2 * s / 2, 3 + i // 2 * s / 2, s / 2, s / 2, "#F6B26B" if i in on else "white", 3) for i in range(4)))


def hexa(k=6, r=95):
    """a hexagon made of 6 triangles"""
    p = [(100 + r * math.cos(i * math.pi / 3), 90 + r * math.sin(i * math.pi / 3)) for i in range(7)]
    return svg._svg(200, 180, "".join(f'<polygon points="100,90 {p[i][0]:.1f},{p[i][1]:.1f} {p[i + 1][0]:.1f},{p[i + 1][1]:.1f}" fill="{["#93C47D", "#FFE08A"][i % 2]}" stroke="{INK}" stroke-width="3"/>' for i in range(k)))


def squares(cells, s=56): return svg._svg(6 + s * (1 + max(x for x, y in cells)), 6 + s * (1 + max(y for x, y in cells)), "".join(RC(3 + x * s, 3 + y * s, s, s, "#8FBCE6", 3) for x, y in cells))


def dots3(*n):
    """3 groups of counters in 3 colors, with the number under each group"""
    x, b = 4, ""
    for k, c in zip(n, (RED, BLU, YEL)):
        w = min(k, 5) * 34
        for i in range(k): b += f'<circle cx="{x + 17 + i % 5 * 34}" cy="{20 + i // 5 * 34}" r="14" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
        b += T(x + w / 2, 104, k, 30); x += w + 44
    return svg._svg(x - 40, 112, b)


def groups3(n, k):
    """n groups of k counters, each group in a ring"""
    b = ""
    for g in range(n):
        x, y = 4 + g % 4 * 126, 4 + g // 4 * 64
        b += f'<rect x="{x}" y="{y}" width="114" height="52" rx="24" fill="none" stroke="{BLU}" stroke-width="3"/>' + "".join(f'<circle cx="{x + 25 + i * 32}" cy="{y + 26}" r="13" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>' for i in range(k))
    return svg._svg(4 + min(n, 4) * 126 - 8, 60 + (n - 1) // 4 * 64, b)


def plain_bm(whole, parts): return bm(whole, parts).replace(">None<", "><")


def X(src, prompt, pic_, work, a, tools, goal, steps, keep, why, say, wrong, hands, draw, ask, tier):
    p = P(src, prompt, a, tools, goal, steps, why, say, wrong, hands, draw, svg=pic_, work=work, ask=ask, keep=keep); p["_r"]["tier"] = tier; return p


BLOCKS = lambda n: [f"Build {n} with rods and cubes.", f"Count the rods in 10s. Count on the cubes."]
STICKS = lambda n: [f"Draw {n // 10} sticks for the tens.", f"Draw {n % 10} dots for the ones."]
WORD = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(), "x x twenty thirty forty fifty sixty seventy eighty ninety".split())
def words(n): return WORD[0][n] if n < 20 else WORD[1][n // 10] + (f"-{WORD[0][n % 10]}" if n % 10 else "")
def bt(n, **o): return ["b10", 0, n // 10, n % 10, o]


# ------------------------------------------------------------ place value
def parts(n):
    t, o = n // 10, n % 10
    return X("Break apart numbers to 100", f"How many tens and ones are in {n}?", b10(n, s=17), fr(f"{n} = " + "{B} tens and {B} ones"), f"{t} tens and {o} ones", [B10(n), BUN(n), PV(n)], f"the tens and the ones in {n}",
             [f"Count the rods. There are {t} tens.", f"Count the cubes. There are {o} ones.", f"{n} is {t} tens and {o} ones."], [G(bt(t * 10)), G(bt(n)), E(f"{n} = [{t}] tens and [{o}] ones", pic=G(bt(n)))],
             "The first digit is tens. The second digit is ones.", ["Count the tens.", "Count the ones.", f"{t} tens and {o} ones."], f"Mixes up the digits: {o} tens and {t} ones.", BLOCKS(n), STICKS(n), "Which blocks are tens?", "Fewer: count only the tens first. Then count the ones.")


def part2(n):
    t, o = n // 10 * 10, n % 10
    return X("Break apart numbers to 100", "Find the missing part.", b10(n, s=17), fr(f"{n} = {t} + " + "{B}"), f"{o}", [PW(n, [t, o]), B10(n), BUN(n)], f"the other part of {n}",
             [f"The whole is {n}. One part is {t}.", f"{t} is {t // 10} tens. The ones are left.", f"{n} = {t} + {o}. The part is {o}."], [OWN, G(bt(n)), G(["pw", n, [t, o]])], "The 2 parts make the whole.",
             [f"The whole is {n}.", f"One part is {t}.", f"The other part is {o}."], f"Writes {n}: copies the whole.", BLOCKS(n), ["Draw the whole and 2 parts.", f"Write {t} in one part."], "What is the whole?", f"Smaller: break apart 12 first. 12 is 10 and 2.")


def count10(kind, n):
    t, o = divmod(n, 10); L = "Count objects to 100 by making 10s"
    return X(L, f"How many {kind}?", straws(t, o) if kind == "straws" else loops("star", t, o), fr("{B} " + kind), f"{n} {kind}", [BUN(n), B10(n), PV(n)], f"how many {kind} there are",
             [f"Count the groups of 10. There are {t} groups. That is {t * 10}.", f"There are {o} more.", f"{t * 10} + {o} = {n}. There are {n} {kind}."], [G(["grp", t, 10, {"lab": "10"}]), G(["grp", t, 10, {"lab": "10"}], ["cu", [[o, "b"]]]), E(f"{t * 10} + {o} = [{n}]", pic=G(["grp", t, 10, {"lab": "10"}], ["cu", [[o, "b"]]]))],
             "Groups of 10 are fast to count.", ["Count the tens first.", f"{t * 10} and {o} more.", f"There are {n} {kind}."], f"Writes {t + o}: counts each group as 1.", [f"Make {t} groups of 10 counters.", f"Put {o} more counters next to them."], [f"Draw {t} big circles. Write 10 in each.", f"Draw {o} dots."], "How many are in 1 group?", "Fewer: cover some groups. Count 2 groups of 10 first.")


def compare2(a, b, obj=False):
    s = ">" if a > b else "<"; w = "greater" if a > b else "less"; td = a // 10 != b // 10; hi, lo = max(a, b), min(a, b)
    if obj: src, pr, pc, wk = "Compare objects", "Count the blocks. Write &lt;, &gt; or =.", vstack(hstack(b10(a, s=14), b10(b, s=14), gap=110), sign("   ", "   "), gap=14), ""
    else: src, pr, pc, wk = "Compare numbers", "Write &lt;, &gt; or =.", vstack(hstack(b10(a, s=13), b10(b, s=13), gap=110), sign(str(a), str(b)), gap=14), ""
    return X(src, pr, pc, wk, f"{a} {s} {b}".replace("<", "&lt;").replace(">", "&gt;"), [CMP(a, b), NL(lo // 10 * 10, hi // 10 * 10 + 10, step=1 if hi // 10 == lo // 10 else None, marks=[a, b]), dict(B10(a), b=b)], f"which number is greater, {a} or {b}",
             [f"Look at the tens first: {a // 10} tens and {b // 10} tens."] + ([] if td else [f"The tens are the same. Look at the ones: {a % 10} and {b % 10}."]) + [f"{hi} has more {'tens' if td else 'ones'}. {a} {s} {b}."],
             [G(["row", bt(a, lab=str(a)), bt(b, lab=str(b)), {"gap": 80}])] * (1 if td else 2) + [E(f"{a} [{s}] {b}", pic=G(["row", bt(a, lab=str(a)), bt(b, lab=str(b)), {"gap": 80}]))], "The number with more tens is greater. If the tens are the same, look at the ones.",
             ["Look at the tens first.", f"{hi} is more than {lo}.", f"{a} is {w} than {b}."], f"Looks only at the ones, or turns the sign around.", [f"Build {a} and {b} with rods and cubes.", "Put them side by side. Compare the rods first."], ["Draw sticks and dots for the 2 numbers.", "Ring the one with more."], "Which part do we look at first?", "Choice of 2: point to the side with more. Then write the sign.")


def more_group(a, b):
    big, l = (a, "A") if a > b else (b, "B")
    return X("Compare objects", "Which group has more straws?", pad(labeled([straws(a // 10, a % 10, h=88, sw=5, gap=2, bgap=12), straws(b // 10, b % 10, h=88, sw=5, gap=2, bgap=12)], gap=70), b=8), "", l, [CMP(a, b), BARCMP("A", a, "B", b, diff="?"), WALK([["Group A", f"{a}"], ["Group B", f"{b}"]], f"Group {l}", "Count the tens. Then count the ones.", ("Group", "Straws"))], "the group with more straws",
             [f"Group A has {a // 10} tens and {a % 10} ones. That is {a}.", f"Group B has {b // 10} tens and {b % 10} ones. That is {b}.", f"{big} is more. Group {l} has more."], [G(bt(a, lab=f"A: {a}")), G(["row", bt(a, lab=f"A: {a}"), bt(b, lab=f"B: {b}"), {"gap": 80}]), DONE],
             "Count the tens first. More tens is more.", ["Count the tens in A.", "Count the tens in B.", f"Group {l} has more."], "Picks the group with more loose straws.", [f"Make {a} and {b} with bundles of straws.", "Put them side by side. Compare the bundles."], ["Draw sticks and dots for each group.", "Ring the one with more sticks."], "How many tens are in each group?", "Smaller: cover the loose straws. Compare the bundles first.")


def pvchart(n):
    t, o = divmod(n, 10)
    return X("Use a place value chart", "What number does the chart show?", pvc(t, o, body_h=112), fr("{B}"), f"{n}", [PV(n), B10(n), BUN(n)], "the number in the chart",
             [f"Count the tens: {t}. That is {t * 10}.", f"Count the ones: {o}.", f"{t} tens and {o} ones is {n}."], [G(["pvc", [10, 1], [t, 0]]), G(["pvc", [10, 1], [t, o]]), G(["pv", ["Tens", "Ones"], [[str(t), str(o)]]], ["eq", f"[{n}]", 34])],
             "Each counter in the Tens box is 10.", [f"There are {t} tens.", f"There are {o} ones.", f"The number is {n}."], f"Writes {t + o}: counts all the counters as 1.", [f"Put {t} ten counters and {o} one counters in a chart.", "Count in 10s. Then count in 1s."], ["Draw a chart with Tens and Ones.", "Draw the counters. Write the digits."], "How much is 1 counter in the Tens box?", "Fewer: cover the ones. Count the tens in 10s first.")


def tens_ones_n(n, frames=False):
    t, o = divmod(n, 10)
    return X("Recognize tens and ones", "Count the counters. What is the number?" if frames else "Count the blocks. What is the number?", tfn(n, cell=30, per=4) if frames else b10(n, s=17), frs("{B} tens and {B} ones", "The number is {B}."), f"{t} tens and {o} ones. {n}", [BUN(n), B10(n), PV(n)], "the number in the picture",
             [f"Count the {'full frames' if frames else 'rods'}. There are {t} tens.", f"Count the {'other counters' if frames else 'cubes'}. There are {o} ones.", f"{t} tens and {o} ones is {n}."], [G(["tf", t * 10, 0]) if frames else G(bt(t * 10)), G(["tf", t * 10, o]) if frames else G(bt(n)), E(f"{t * 10} + {o} = [{n}]", pic=G(["tf", t * 10, o]) if frames else G(bt(n)))],
             "10 ones make 1 ten.", [f"There are {t} tens.", f"There are {o} ones.", f"The number is {n}."], f"Writes {o}{t}: puts the ones first.", BLOCKS(n), STICKS(n), "What makes 1 ten?", "Fewer: count only the tens first. Then count on the ones.")


def arrow10(n):
    return X("10s on the number line to 100", "What number is the arrow at?", aline(0, 100, 10, n, (0, 100)), fr("{B}"), f"{n}", [NL(0, 100, step=10, labels=[0, 100], marks=[{"at": n, "show": "?"}]) | {"answer": n}, B10(n), WALK([["Start at 0", "0"], ["1 jump", "10"], [f"{n // 10} jumps", f"{n}"]], f"{n}", "How big is each jump?")], "the number at the arrow",
             ["The line starts at 0 and ends at 100. Each jump is 10.", f"Count the jumps in 10s: {', '.join(str(i) for i in range(10, n + 1, 10))}.", f"The arrow is at {n}."], [OWN, G(["nl", 0, 100, 10, {"j": [[i, i + 10, ""] for i in range(0, n, 10)], "l": [0, 100]}]), G(["nl", 0, 100, 10, {"j": [[i, i + 10, ""] for i in range(0, n, 10)], "m": {str(n): "b"}, "l": [0, 100]}])],
             "The marks go up in 10s.", ["Each jump is 10.", "Count in 10s to the arrow.", f"The arrow is at {n}."], f"Writes {n // 10}: counts each jump as 1.", ["Put 10 rods in a line.", "Count the rods in 10s to the arrow."], ["Write the number under each mark.", "Stop at the arrow."], "How big is each jump?", "Pattern first: count in 10s from 0 to 100. Then count to the arrow.")


def miss10(a):
    v = list(range(a, a + 50, 10)); x, y = v[2], v[3]
    return X("10s on the number line to 100", "Which 2 numbers are missing?", nl_miss(v, (x, y)), fr("{B} and {B}"), f"{x} and {y}", [NL(a, a + 40, step=10, labels=[a, a + 10, a + 40], marks=[{"at": x, "show": "?"}, {"at": y, "show": "?"}]), HUND([x, y], end=100), WALK([[f"{a + 10} + 10", f"{x}"], [f"{x} + 10", f"{y}"]], f"{x} and {y}", "Is it 1 more or 10 more each time?", ("Add", "We get"))], "the 2 missing numbers",
             [f"The numbers go up in 10s: {a}, {a + 10}.", f"{a + 10} and 10 more is {x}.", f"{x} and 10 more is {y}. The numbers are {x} and {y}."], [G(["nl", a, a + 40, 10, {"j": [[a, a + 10, "+10"]], "m": {str(x): "?", str(y): "?"}}]), G(["nl", a, a + 40, 10, {"j": [[a + 10, x, "+10"]], "m": {str(x): "b", str(y): "?"}}]), G(["nl", a, a + 40, 10, {"j": [[a + 10, x, "+10"], [x, y, "+10"]], "m": {str(x): "b", str(y): "b"}}])],
             "Each mark is 10 more.", ["Count in 10s.", f"After {a + 10} comes {x}.", f"The numbers are {x} and {y}."], f"Writes {a + 11} and {a + 12}: counts in 1s.", [f"Build {a + 10} with rods.", "Add 1 rod each time. Say the number."], ["Draw the line. Draw a jump of 10 each time.", "Write the numbers."], "Do the numbers go up in 1s or 10s?", "Prerequisite first: count in 10s together from 10 to 100.")


def nl_miss(v, miss, w=600):
    st = v[1] - v[0]; X_ = lambda i: 44 + i * (w - 88) / (len(v) - 1)
    return svg._svg(w, 76, f'<line x1="14" y1="20" x2="{w - 14}" y2="20" stroke="{INK}" stroke-width="3.2"/>' + "".join(f'<line x1="{X_(i):.1f}" y1="8" x2="{X_(i):.1f}" y2="32" stroke="{INK}" stroke-width="2.6"/>' + T(X_(i), 64, "?" if n in miss else n, 30, RED if n in miss else INK) for i, n in enumerate(v)))


def arrow1(n):
    lo = n // 10 * 10
    return X("10s and 1s on the number line to 100", "What number is the arrow at?", aline(lo, lo + 10, 1, n, (lo, lo + 10)), fr("{B}"), f"{n}", [NL(lo, lo + 10, step=1, labels="ends", marks=[{"at": n, "show": "?"}]) | {"answer": n}, B10(n), WALK([[f"Start at {lo}", f"{lo}"], [f"{n - lo} jumps of 1", f"{n}"]], f"{n}", "Where does the line start?")], "the number at the arrow",
             [f"The line starts at {lo}. Each jump is 1.", f"Count on from {lo}: {', '.join(str(i) for i in range(lo + 1, n + 1))}.", f"The arrow is at {n}."], [OWN, G(["nl", lo, lo + 10, 1, {"j": [[i, i + 1, ""] for i in range(lo, n)], "l": [lo, lo + 10]}]), G(["nl", lo, lo + 10, 1, {"j": [[i, i + 1, ""] for i in range(lo, n)], "l": [lo, lo + 10], "m": {str(n): "b"}}])],
             f"From {lo} to {lo + 10} there are 10 small jumps.", [f"Start at {lo}.", "Count on in 1s.", f"The arrow is at {n}."], f"Writes {n % 10}: does not start at {lo}.", [f"Build {lo} with rods.", f"Add 1 cube for each jump. Count: {n}."], [f"Write {lo + 1}, {lo + 2} under the marks.", "Stop at the arrow."], "Where does the line start?", f"Give the first step: write {lo + 1} under the first mark. Then go on.")


def order3(v, base=False):
    s = sorted(v, reverse=base); d = "greatest to smallest" if base else "smallest to greatest"
    return X("Order objects and numbers", f"Write the numbers from {d}.", hstack(*[vstack(b10(n, s=12), svg._svg(60, 40, T(30, 32, n, 32))) for n in v], gap=80) if base else cards(*v), fr("{B}, {B}, {B}"), f"{s[0]}, {s[1]}, {s[2]}", [NL(min(v) // 10 * 10, max(v) // 10 * 10 + 10, marks=v), WALK([[f"{x // 10} tens and {x % 10} ones", f"{x}"] for x in s], f"{s[0]}, {s[1]} and {s[2]}", f"Look at the tens. Go from {d}.", ("Tens and ones", "Number")), {"k": "sorter", "items": [str(x) for x in v], "groups": ["1st", "2nd", "3rd"], "answers": [s.index(x) for x in v],
                                                                                                               "work": {"do": "boxes", "items": [[str(x), s.index(x), f"{x} has {x // 10} tens and {x % 10} ones"] for x in s], "boxes": ["1st", "2nd", "3rd"], "ask": f"Put the numbers from {d}. Look at the tens first.", "fin": f"Write [{s[0]}, {s[1]}, {s[2]}].", "why": "More tens is greater. If the tens are the same, look at the ones.", "echo": f"{s[0]}, {s[1]}, {s[2]}.", "eq": ["Order:", f"{s[0]}, {s[1]}, {s[2]}"]}}], f"the order of {v[0]}, {v[1]} and {v[2]}",
             [f"Look at the tens. {s[0]} is the {'greatest' if base else 'smallest'}.", f"{s[1]} comes next. {s[2]} is the {'smallest' if base else 'greatest'}.", f"The order is {s[0]}, {s[1]}, {s[2]}."], [G(["row", *[bt(n, lab=str(n)) for n in v], {"gap": 40}]), G(["row", *[bt(n, lab=str(n)) for n in s], {"gap": 40}]), G(["trk", s])],
             "Look at the tens first, then at the ones.", ["Look at the tens.", "Then look at the ones.", f"{s[0]}, {s[1]}, {s[2]}."], f"Writes {s[2]} first: goes the wrong way.", ["Build each number with rods and cubes.", "Put them in a line. Move the smallest first." if not base else "Put them in a line. Move the greatest first."], ["Draw sticks and dots for each number.", "Write 1, 2, 3 under them."], f"Which number is the {'greatest' if base else 'smallest'}?", "Fewer: put 2 of the numbers in order first. Then add the third.")


def skip(v, st, groups=False):
    x, y = v[-1] + st, v[-1] + 2 * st; L = "Count in 3s" if st == 3 else "Count in 2s, 5s and 10s"; lo = v[0]
    return X(L, f"Count in {st}s. What 2 numbers come next?", trk(v + ["?", "?"], cell=84, h=60, fs=32), fr("{B}, {B}"), f"{x}, {y}", [NL(lo, y, *[[i, i + st, f"+{st}"] for i in range(lo, y, st)], step=st), {"k": "hundred", "multiples": st, "window": [lo // 10 * 10 - 9, (y + 9) // 10 * 10], "hide": [x, y]}, TRK(lo, y, x, y)], "the next 2 numbers",
             [f"The numbers go up in {st}s.", f"{v[-1]} + {st} = {x}.", f"{x} + {st} = {y}. The numbers are {x} and {y}."], [G(["trk", v + ["?", "?"], {"j": f"+{st}"}]), G(["trk", v + [x, "?"], {"now": 3, "j": f"+{st}"}]), G(["trk", v + [x, y], {"now": [3, 4], "j": f"+{st}"}])], f"Add {st} each time.", [f"Count in {st}s.", f"Add {st} each time.", f"Next come {x} and {y}."],
             f"Writes {v[-1] + 1} and {v[-1] + 2}: counts in 1s.", [f"Make groups of {st} counters.", f"Add 1 group each time. Say the number."], ["Draw a jump from number to number.", f"Write +{st} on each jump."], "How big is each jump?", f"Pattern first: count in {st}s together to {v[-1]}. Then go on.")


def threes(n):
    return X("Count in 3s", "Count in 3s. How many counters are there?", groups3(n, 3), fr("{B} counters"), f"{3 * n} counters", [EQG(n, 3, total=3 * n), NL(0, 3 * n, *[[i, i + 3, "+3"] for i in range(0, 3 * n, 3)]), {"k": "hundred", "window": [1, 30], "multiples": 3, "hide": []}], "how many counters there are",
             ["Each group has 3 counters.", f"Count in 3s: {', '.join(str(3 * i) for i in range(1, n + 1))}.", f"There are {3 * n} counters."], [G(["grp", n, 3, {}]), G(["grp", n, 3, {"lab": [str(3 * i) for i in range(1, n + 1)]}]), E(f"[{3 * n}] counters", pic=G(["grp", n, 3, {"lab": [str(3 * i) for i in range(1, n + 1)]}]))], "Each group is 3 more.", ["Each group has 3.", "Count in 3s.", f"There are {3 * n} counters."],
             f"Writes {n}: counts the groups.", [f"Make {n} groups of 3 counters.", "Touch each group. Count in 3s."], [f"Draw {n} rings. Put 3 dots in each ring.", "Write 3, 6, 9 under the rings."], "How many are in 1 group?", "Fewer: count 4 groups first. Then count on.")


def next2(v):
    x, y = v[-1] + 1, v[-1] + 2; w = [(v[0] - 1) // 10 * 10 + 1, (y + 9) // 10 * 10]
    return X("Count on to 120", "What 2 numbers come next?", trk(v + ["?", "?"], cell=88, h=60, fs=32), fr("{B}, {B}"), f"{x}, {y}", [HUND([v[-1]], end=120, window=w, hide=[x, y]), NL(v[0] - 1, y + 1, step=1, labels="ends", marks=[x, y]), TRK(v[0], y, x, y)], "the next 2 numbers",
             [f"Read the numbers: {', '.join(map(str, v))}.", f"1 more than {v[-1]} is {x}.", f"1 more than {x} is {y}. Next come {x} and {y}."], [G(["trk", v + ["?", "?"]]), G(["trk", v + [x, "?"], {"now": 3}]), G(["trk", v + [x, y], {"now": [3, 4]}])],
             "Count on 1 each time.", ["Count on in 1s.", f"After {v[-1]} comes {x}.", f"Next come {x} and {y}."], f"Writes {'200' if x == 100 else '1010' if x == 110 else x + 10} after {v[-1]}.", ["Use a number chart to 120.", f"Put a finger on {v[-1]}. Move 1 step each time."], ["Draw a row of boxes.", "Write 1 number in each box."], f"What is 1 more than {v[-1]}?", f"Say it first: count together from {v[0] - 6} to {v[-1]}. Then go on.")


def tenmore(n, d):
    r = n + d; w = "more" if d > 0 else "less"; t = n // 10
    return X("10 more, 10 less", f"What is 10 {w} than {n}?", b10(n, s=17), fr("{B}"), f"{r}", [HUND([n], end=100, window=[min(n, r) // 10 * 10 + 1 - 10 * (min(n, r) % 10 == 0), max(n, r) // 10 * 10 + 10], hide=[r]), B10(n), NL(min(n, r), max(n, r), [n, r, f"{'+' if d > 0 else '−'}10"])], f"10 {w} than {n}",
             [f"{n} has {t} tens and {n % 10} ones.", f"10 {w}: {'put in' if d > 0 else 'take away'} 1 ten. Now there are {r // 10} tens.", f"10 {w} than {n} is {r}."], [G(bt(n)), G(["b10", 0, t, n % 10, {"a": [0, 1, 0]} if d > 0 else {"x": [0, 1, 0]}]), E(f"{n} {'+' if d > 0 else '−'} 10 = [{r}]", pic=G(bt(r)))],
             "Only the tens change. The ones stay the same.", [f"10 {w} is 1 ten {w}.", "The ones stay the same.", f"10 {w} than {n} is {r}."], f"Writes {n + d // 10}: changes the ones.", [f"Build {n} with rods and cubes.", f"{'Put in 1 more rod' if d > 0 else 'Take away 1 rod'}. Count again."], STICKS(n)[:1] + [f"{'Draw 1 more stick' if d > 0 else 'Cross out 1 stick'}. Count again."], "Do the tens change or the ones?", f"Smaller: find 10 {w} than {'20' if d > 0 else '30'} first.")


def teen(n):
    o = n - 10
    return X("Numbers to 20", "How many counters are there?", vstack(tfn(10, cell=44), tfn(o, cell=44), gap=12).replace("<rect ", "<rect data-cell=\"0\" "), fr("{B} counters"), f"{n} counters", [TF(10, o), {"k": "rekenrek", "beads": 20, "show": n}, BUN(n)], "how many counters there are",
             ["1 frame is full. That is 10.", f"There {'is' if o == 1 else 'are'} {o} more.", f"10 + {o} = {n}. There are {n} counters."], [G(["tf", 10, 0, {"f": 2}]), G(["tf", 10, o]), E(f"10 + {o} = [{n}]", pic=G(["tf", 10, o]))], "A full ten frame is 10.", ["A full frame is 10.", f"{o} more than 10.", f"There are {n} counters."],
             f"Writes {o}: does not count the full frame.", ["Fill 1 ten frame with counters.", f"Put {o} counters in the next frame. Count on from 10."], ["Draw a ten frame. Fill it.", f"Draw {o} more dots."], "How many are in a full frame?", "Give the first step: the full frame is 10. Count on from 10.")


def between(a):
    n = a + 2
    return X("Numbers to 20", "Which number is missing?", trk([a, a + 1, "?", a + 3], cell=84, h=60, fs=32), fr("{B}"), f"{n}", [TRK(a, a + 3, n), NL(a, a + 3, step=1, labels=[a, a + 1, a + 3], marks=[{"at": n, "show": "?"}]) | {"answer": n}, TF(10, n - 10)], "the missing number",
             [f"Count: {a}, {a + 1}.", f"1 more than {a + 1} is {n}.", f"The missing number is {n}."], [G(["trk", [a, a + 1, "?", a + 3]]), G(["trk", [a, a + 1, "?", a + 3], {"j": "+1"}]), G(["trk", [a, a + 1, n, a + 3], {"now": 2}])], "Each number is 1 more.", ["Count on in 1s.", f"After {a + 1} comes {n}.", f"The number is {n}."],
             f"Writes {a}: counts back.", ["Put number cards in a line.", "Say the numbers. Find the one that is missing."], ["Draw 4 boxes. Write the numbers.", "Count on to fill the empty box."], f"What comes after {a + 1}?", f"Say it first: count together from 10 to {a + 1}. Then say the next one.")


def ways(n, t):
    o = n - t
    return X("Break apart numbers to 100 in different ways", f"Break apart {n} in a new way.", tens_ones(t // 10, o), fr(f"{n} = {t} + " + "{B}"), f"{o}", [PW(n, [t, o]), dict(BUN(t), ones=o), NL(t, n, [t, n, f"+{o}"])], f"the ones that go with {t} to make {n}",
             [f"The rods are {t // 10} tens. That is {t}.", f"Count the cubes: {o} ones.", f"{n} = {t} + {o}. The answer is {o}."], [G(bt(t)), G(["b10", 0, t // 10, o]), E(f"{n} = {t} + [{o}]", pic=G(["b10", 0, t // 10, o]))], "1 ten is the same as 10 ones.", [f"{t // 10} tens is {t}.", f"There are {o} ones.", f"{t} and {o} make {n}."],
             f"Writes {n % 10}: uses the ones digit of {n}.", [f"Build {n}. Exchange {'1 rod for 10 cubes' if o < 20 else '2 rods for 20 cubes'}.", "Count the cubes now."], [f"Draw {t // 10} sticks and {o} dots.", f"Check: {t} + {o} = {n}."], "How many ones are there now?", "Smaller: 24 is 20 and 4. It is also 10 and 14. Build both.")


def expand(n, back=False):
    t, o = n // 10 * 10, n % 10; L = "Write numbers to 100 in expanded form"
    if back: pr, wk, a = "What number is it?", fr(f"{t} + {o} = " + "{B}"), f"{n}"
    else: pr, wk, a = f"Write {n} in expanded form.", fr("{B} + {B}"), f"{t} + {o}"
    return X(L, pr, b10(n, s=17), wk, a, [{"k": "arrowcards", "n": n, "split": True}, BUN(n), B10(n)], f"the number for {t} + {o}" if back else f"the tens and ones of {n}",
             [f"The tens: {t // 10} tens is {t}.", f"The ones: {o}.", f"{t} + {o} = {n}." if back else f"{n} = {t} + {o}."], [G(bt(t)), G(bt(n)), E(f"{t} + {o} = [{n}]" if back else f"{n} = [{t}] + [{o}]", pic=G(bt(n)))], "The first digit tells how many tens.", [f"{t // 10} tens is {t}.", f"{o} ones is {o}.", f"{t} + {o} is {n}." if back else f"{n} is {t} + {o}."],
             f"Writes {t}{o}: puts the 2 parts side by side." if back else f"Writes {t // 10} + {o}: writes the digit, not the tens.", BLOCKS(n), STICKS(n), "How much are the tens?", "Partly done: write the tens part for them. Students write the ones.")


def in_words(n):
    return X("Write numbers to 100 in words", f"Write the number {words(n)}.", tens_ones(n // 10, n % 10), fr("{B}"), f"{n}", [BUN(n), {"k": "arrowcards", "n": n, "split": True}, B10(n)], f"the number {words(n)}",
             [f"{WORD[1][n // 10].capitalize()} is {n // 10} tens.", f"{WORD[0][n % 10].capitalize()} is {n % 10} ones.", f"The number is {n}."], [G(bt(n // 10 * 10, lab=WORD[1][n // 10])), G(bt(n, lab=words(n))), E(f"{words(n)} = [{n}]", pic=G(bt(n)))], "The first word is the tens. The next word is the ones.", ["The first word is tens.", "The next word is ones.", f"The number is {n}."],
             f"Writes {n // 10 * 10}{n % 10}: writes each word by itself.", BLOCKS(n), ["Write the tens digit first.", "Write the ones digit next to it."], "Which word tells the tens?", "Fewer: read and write only the tens word first.")


def which_word(n, ch):
    return X("Write numbers to 100 in words", f"Write {n} in words. Circle the word.", tens_ones(n // 10, n % 10), choices(ch), words(n), [BUN(n), {"k": "arrowcards", "n": n, "split": True}, WALK([["four", "4"], ["fourteen", "14"], ["forty", "40"]], words(n), "Say each word. What number is it?", ("Word", "Number"))], f"the word for {n}",
             [f"{n} is {n // 10} tens and {n % 10} ones.", f"Fourteen is 14. Four is 4.", f"{n} is {words(n)}."], [G(bt(n)), G(["row", bt(14, lab="fourteen"), bt(4, lab="four"), {"gap": 80}]), E(f"{n} = {words(n)}", pic=G(bt(n)))], "Words that end in -ty are tens. Words that end in -teen are 10 and more.", [f"Count the tens: {n // 10}.", "Listen to the end: -ty.", f"{words(n).capitalize()} is {n}."],
             "Picks fourteen: mixes up -teen and -ty.", BLOCKS(n), [f"Draw {n // 10} sticks. Say 10, 20, 30, 40.", "Read the 3 words. Ring the one you said."], "Are there tens or ones?", "Choice of 2: fourteen or forty? Clap the end of each word.")


# ------------------------------------------------------------ adding and subtracting
def make10(a, b, src="Add by making 10"):
    p, q = 10 - a, b - 10 + a; s = a + b
    return X(src, f"Find {a} + {b}. Make 10 first.", hstack(tfn(a, cell=40), tfn(b, cell=40, col="#f2c300"), gap=50), frs(f"{a} + " + "{B} = 10", "10 + {B} = {B}"), f"{p}; {q}; {s}", [TF(a, b), NL(0, 20, [a, 10, f"+{p}"], [10, s, f"+{q}"], step=1), WALK([[f"{a} + {p}", "10"], [f"10 + {q}", f"{s}"]], f"{p}, {q} and {s}", f"Make 10 first. Break {b} into {p} and {q}.")], f"{a} + {b}",
             [f"{a} needs {p} more to make 10: {a} + {p} = 10.", f"{b} is {p} and {q}. There are {q} left.", f"10 + {q} = {s}. So {a} + {b} = {s}."], [G(["tf", a, p, {"f": 2}]), G(["tf", a, b]), E(f"{a} + {p} = 10", f"10 + {q} = [{s}]", pic=G(["tf", a, b]))], "It is easy to add to 10.", ["Make 10 first.", f"{a} + {p} = 10.", f"10 and {q} more is {s}."],
             f"Writes 10 + {b} = {10 + b}: adds all of {b} again.", [f"Put {a} red counters in a ten frame.", f"Add {b} yellow counters. Fill the frame first."], ["Draw 2 ten frames.", f"Draw {a} dots, then {b} more dots."], f"How many more does {a} need to make 10?", f"Smaller: find 9 + 2 first. Fill the frame.")


def next10(a, b=None):
    t = a // 10 * 10 + 10; p = t - a
    if b is None: return X("Add to the next 10", f"How many more make {t}?", b10(a, s=17), fr(f"{a} + " + "{B}" + f" = {t}"), f"{p}", [NL(a // 10 * 10, t, [a, t, f"+{p}"], step=1), dict(B10(a), b=p, op="+"), PW(t, [a, p])], f"how many more make {t}",
             [f"{a} has {a % 10} ones.", f"{a % 10} and {p} make 10 ones.", f"{a} + {p} = {t}. The answer is {p}."], [G(bt(a)), G(["b10", 0, a // 10, a % 10, {"a": [0, 0, p]}]), E(f"{a} + [{p}] = {t}", pic=G(["nl", t - 10, t, 1, {"j": [[a, t, f"+{p}"]]}]))], "10 ones make the next ten.", [f"Look at the ones: {a % 10}.", f"{a % 10} and {p} make 10.", f"{p} more make {t}."],
             f"Writes {10 - p if p != 5 else 10}: copies the ones.", [f"Build {a} with rods and cubes.", "Add cubes until you have 10 ones."], [f"Draw a number line from {t - 10} to {t}.", f"Jump from {a} to {t}. Count the steps."], "How many ones are there?", f"Prerequisite first: {a % 10} + ? = 10. Use fingers.")
    q = b - p; s = a + b
    return X("Add across a 10", f"Find {a} + {b}. Jump to {t} first.", nlj(a // 10 * 10 + 4, a // 10 * 10 + 14, dot=a), frs(f"{a} + " + "{B}" + f" = {t}", f"{t} + " + "{B} = {B}"), f"{p}; {q}; {s}", [NL(t - 6, t + 4, [a, t, f"+{p}"], [t, s, f"+{q}"], step=1), WALK([[f"{a} + {p}", f"{t}"], [f"{t} + {q}", f"{s}"]], f"{p}, {q} and {s}", f"Get to {t} first. Break {b} into {p} and {q}."), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [a, p, q], "answer": s}], f"{a} + {b}",
             [f"Jump to the next 10: {a} + {p} = {t}.", f"{b} is {p} and {q}. Jump {q} more.", f"{t} + {q} = {s}. So {a} + {b} = {s}."], [G(["nl", t - 6, t + 4, 1, {"j": [[a, t, f"+{p}"]]}]), G(["nl", t - 6, t + 4, 1, {"j": [[a, t, f"+{p}"], [t, s, f"+{q}"]]}]), E(f"{a} + {b} = [{s}]", pic=G(["nl", t - 6, t + 4, 1, {"j": [[a, t, f"+{p}"], [t, s, f"+{q}"]], "m": {str(s): "b"}}]))], f"Stop at {t}. Then it is easy.", [f"Jump to {t} first.", f"Jump {q} more.", f"We land on {s}."],
             f"Writes {t + b}: adds all of {b} to {t}.", [f"Build {a} with rods and cubes.", f"Add {b} cubes. Exchange 10 cubes for 1 rod."], ["Draw a number line.", f"Draw a jump to {t}, then 1 more jump."], f"What is the next 10 after {a}?", f"Give the first step: {a} + {p} = {t}. Students do the next jump.")


def sub10(a, b):
    p = a - 10; q = b - p; r = a - b
    return X("Subtract across 10", f"Find {a} − {b}. Get to 10 first.", nlj(r - 1 if r > 1 else 0, a + 1, dot=a), frs(f"{a} − " + "{B} = 10", "10 − {B} = {B}"), f"{p}; {q}; {r}", [NL(0, 20, [a, 10, f"−{p}"], [10, r, f"−{q}"], step=1), TF(10, p), WALK([[f"{a} − {p}", "10"], [f"10 − {q}", f"{r}"]], f"{p}, {q} and {r}", f"Get to 10 first. Break {b} into {p} and {q}.")], f"{a} − {b}",
             [f"Get to 10: {a} − {p} = 10.", f"{b} is {p} and {q}. Take away {q} more.", f"10 − {q} = {r}. So {a} − {b} = {r}."], [G(["tf", 10, p, {"x": p}]), G(["tf", 10, p, {"x": b}]), E(f"{a} − {b} = [{r}]", pic=G(["tf", 10, p, {"x": b}]))], "It is easy to take away from 10.", ["Get to 10 first.", f"{b} is {p} and {q}.", f"{a} − {b} is {r}."],
             f"Writes 10 − {b} = {10 - b}: takes away all of {b} again.", [f"Put {a} counters in 2 ten frames.", f"Take away {p}, then {q} more."], [f"Draw {a} dots in 2 ten frames.", f"Cross out {b}."], "How many do we take away to get to 10?", f"Give the first step: {a} − {p} = 10. Students take away {q} more.")


def tens(op, a, b):
    r = a + b if op == "+" else a - b; x, y = a // 10, b // 10
    return X("Add and subtract 10s", f"Find {a} {op} {b}.", hstack(b10(a, s=14), b10(b, s=14), gap=70) if op == "+" else rods_x(x, y), fr(f"{a} {op} {b} = " + "{B}"), f"{r}", [NL(0, 100, [a, r, f"{op}{b}"], step=10), dict(B10(a), b=b, op=op), BUN(a)], f"{a} {op} {b}",
             [f"{a} is {x} tens. {b} is {y} tens.", f"{x} tens {op} {y} tens = {r // 10} tens.", f"{a} {op} {b} = {r}."], [G(["row", bt(a, lab=str(a)), bt(b, lab=str(b)), {"gap": 60}]) if op == "+" else G(bt(a, lab=str(a))), G(["b10", 0, x, 0, {"a": [0, y, 0]} if op == "+" else {"x": [0, y, 0]}]), E(f"{a} {op} {b} = [{r}]", pic=G(["b10", 0, x, 0, {"a": [0, y, 0]} if op == "+" else {"x": [0, y, 0]}]))],
             f"Count the tens. {x} {op} {y} = {r // 10}.", [f"{x} tens {op} {y} tens.", f"That is {r // 10} tens.", f"The answer is {r}."], f"Writes {r // 10}: forgets that they are tens.", [f"Take {x} rods.", f"{'Put in' if op == '+' else 'Take away'} {y} rods. Count in 10s."], [f"Draw {x} sticks.", f"{'Draw' if op == '+' else 'Cross out'} {y} {'more ' if op == '+' else ''}sticks."], "Do we work with tens or ones?", f"Smaller: find {x} {op} {y} first. Then say it with tens.")


def rods_x(n, k, h=130):
    b = ""
    for i in range(n):
        x = 6 + i * 26; b += f'<rect class="tenrod" x="{x}" y="6" width="14" height="{h}" fill="{YEL}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>' + "".join(f'<line x1="{x}" x2="{x + 14}" y1="{6 + h / 10 * j}" y2="{6 + h / 10 * j}" stroke="{INK}" stroke-width=".8"/>' for j in range(1, 10))
        if i >= n - k: b += f'<path class="crossed" d="M{x - 2} 40L{x + 16} 100M{x + 16} 40L{x - 2} 100" stroke="{BLU}" stroke-width="4"/>'
    return svg._svg(n * 26 + 4, h + 12, b)


def ones(op, a, b):
    r = a + b if op == "+" else a - b; t, o = divmod(a, 10)
    return X("Add and subtract 1s", f"Find {a} {op} {b}.", b10(a, s=17, **({"add": b} if op == "+" else {"take": b})), fr(f"{a} {op} {b} = " + "{B}"), f"{r}", [dict(B10(a), b=b, op=op), NL(t * 10, t * 10 + 10, [a, r, f"{op}{b}"], step=1), PW(r, [a, b]) if op == "+" else PW(a, [b, r])], f"{a} {op} {b}",
             [f"{a} has {t} tens and {o} ones.", f"Look at the ones: {o} {op} {b} = {r % 10}. The tens stay the same.", f"{a} {op} {b} = {r}."], [G(bt(a)), G(["b10", 0, t, o, {"a": [0, 0, b]} if op == "+" else {"x": [0, 0, b]}]), E(f"{a} {op} {b} = [{r}]", pic=G(bt(r)))], "Only the ones change.", ["Look at the ones.", f"{o} {op} {b} = {r % 10}.", f"The answer is {r}."],
             f"Writes {a + 10 * b if op == '+' else a - 10 * b}: changes the tens.", [f"Build {a} with rods and cubes.", f"{'Put in' if op == '+' else 'Take away'} {b} cubes. Count again."], STICKS(a)[:1] + [f"Draw {o} dots. {'Draw' if op == '+' else 'Cross out'} {b} {'more' if op == '+' else 'dots'}."], "Do the tens change or the ones?", f"Prerequisite first: find {o} {op} {b} with fingers.")


def family(a, b, svg_=True):
    w = a + b
    return X("Fact families - addition and subtraction bonds within 20", "Complete the 2 facts.", plain_bm(w, [a, b]), frs(f"{a} + {b} = " + "{B}", f"{w} − {b} = " + "{B}"), f"{w}; {a}", [PW(w, [a, b]), TF(max(a, b), min(a, b)), BARPW(w, [a, b])], "the 2 facts for these 3 numbers",
             [f"The parts are {a} and {b}. The whole is {w}.", f"Put the parts together: {a} + {b} = {w}.", f"Take away one part: {w} − {b} = {a}."], [G(["pw", w, [a, b]]), E(f"{a} + {b} = [{w}]", pic=G(["pw", w, [a, b]])), E(f"{a} + {b} = [{w}]", f"{w} − {b} = [{a}]", pic=G(["pw", w, [a, b]]))], "The 3 numbers make a family.", [f"{a} + {b} = {w}.", "Take away one part.", f"{w} − {b} is {a}."],
             f"Writes {w} − {b} = {b}: picks the wrong part.", [f"Take {a} red and {b} blue cubes. Join them.", f"Break off {b} cubes. Count what is left."], ["Draw the whole and the 2 parts.", "Point to the part we take away."], "Which number is the whole?", "Give the first step: point to the whole. It goes first when we take away.")


def related(op, a, b):
    r = a + b if op == "+" else a - b; A, B, R = a * 10, b * 10, r * 10
    return X("Related facts", f"Use {a} {op} {b} = {r} to help you.", hstack(b10(A, s=14), b10(B, s=14), gap=70) if op == "+" else rods_x(a, b), fr(f"{A} {op} {B} = " + "{B}"), f"{R}", [NL(0, 100, [A, R, f"{op}{B}"], step=10), dict(B10(A), b=B, op=op), PW(R, [A, B]) if op == "+" else PW(A, [B, "?"])], f"{A} {op} {B}",
             [f"We know {a} {op} {b} = {r}.", f"{A} is {a} tens. {B} is {b} tens.", f"{a} tens {op} {b} tens = {r} tens. {A} {op} {B} = {R}."], [G(["cu", [[a, "r"], [b, "b"]]]) if op == "+" else G(["cu", [[a, "r"]], {"x": b}]), G(["b10", 0, a, 0, {"a": [0, b, 0]} if op == "+" else {"x": [0, b, 0]}]), E(f"{a} {op} {b} = {r}", f"{A} {op} {B} = [{R}]", pic=G(["b10", 0, a, 0, {"a": [0, b, 0]} if op == "+" else {"x": [0, b, 0]}]))],
             "The ones fact helps with the tens fact.", [f"{a} {op} {b} = {r}.", f"{a} tens {op} {b} tens.", f"The answer is {R}."], f"Writes {r}: forgets that they are tens.", [f"Do {a} {op} {b} with cubes.", f"Do the same with rods. Count in 10s."], [f"Draw {a} sticks.", f"{'Draw' if op == '+' else 'Cross out'} {b} {'more ' if op == '+' else ''}sticks. Count in 10s."], "What is the same in the 2 facts?", f"Partly done: say {a} tens {op} {b} tens is {r} tens. Students write the number.")


def three(a, b, c, ten):
    s = a + b + c; o = [x for x in (a, b, c)]; [o.remove(x) for x in ten]; o = o[0]
    return X("Add three 1-digit numbers", f"Find {a} + {b} + {c}. Look for 10.", dots3(a, b, c), fr(f"{a} + {b} + {c} = " + "{B}"), f"{s}", [TF(10, o), PW(s, [10, o]), NL(0, 20, [0, 10, "+10"], [10, s, f"+{o}"], step=1)], f"{a} + {b} + {c}",
             [f"Find 2 numbers that make 10: {ten[0]} + {ten[1]} = 10.", f"Then add the other number, {o}.", f"10 + {o} = {s}. The answer is {s}."], [G(["cu", [[ten[0], "r"], [ten[1], "b"]]]), G(["cu", [[ten[0], "r"], [ten[1], "b"], [o, "y"]]]), E(f"10 + {o} = [{s}]", pic=G(["cu", [[ten[0], "r"], [ten[1], "b"], [o, "y"]]]))], "We can add in any order.", ["Make 10 first.", f"{ten[0]} + {ten[1]} = 10.", f"10 and {o} more is {s}."],
             f"Stops at 10: forgets the {o}.", ["Make 3 groups of counters.", "Put the 2 groups that make 10 together."], ["Draw the 3 groups of dots.", "Ring the 2 groups that make 10."], "Which 2 numbers make 10?", "Give the first step: ring the 2 groups that make 10.")


def bond(a, w=10):
    p = w - a; h = w == 100
    return X("Bonds to 100 (tens)" if h else "Bonds to 10", f"How many more make {w}?", grid100(a) if h else tfn(a, cell=54), fr(f"{a} + " + "{B}" + f" = {w}"), f"{p}", [NL(0, 100, [a, 100, f"+{p}"], step=10), PW(100, [a, p]), {"k": "base10", "a": a, "b": p, "op": "+", "cols": ["H", "T", "O"]}] if h else [{"k": "partwhole", "whole": 10, "parts": [a, p]}, NL(0, 10, [a, 10, f"+{p}"], step=1), {"k": "partmat", "whole": 10, "parts": [a, p], "start": "whole"}], f"how many more make {w}",
             ([f"{a // 10} rows are yellow. That is {a}.", f"{a // 10} and {p // 10} make 10. {p // 10} rows are white.", f"{a} + {p} = 100. The answer is {p}."] if h else [f"There are {a} counters.", f"Count the empty boxes: {p}.", f"{a} + {p} = 10. The answer is {p}."]),
             [OWN, G(["b10", 0, a // 10, 0, {"a": [0, p // 10, 0]}]), E(f"{a} + [{p}] = 100", pic=G(["b10", 0, a // 10, 0, {"a": [0, p // 10, 0]}]))] if h else [G(["tf", a, 0]), G(["tf", a, p]), E(f"{a} + [{p}] = 10", pic=G(["tf", a, p]))], f"The 2 parts make {w}.", ["10 tens make 100." if h else "A full frame is 10.", f"We have {a}.", f"{p} more make {w}."],
             f"Writes {w + a if h else a}: {'adds 100' if h else 'counts the counters'}.", ([f"Take {a // 10} rods.", "Put in more rods to make 10 rods."] if h else [f"Put {a} counters in a ten frame.", "Fill it with yellow counters. Count the yellow."]), ([f"Draw {a // 10} sticks.", "Draw more sticks to make 10."] if h else [f"Draw a ten frame with {a} dots.", "Count the empty boxes."]), "What is the whole?", f"Prerequisite first: {a // 10} + ? = 10. Use fingers." if h else "Act it out: show 10 fingers. Put some down. How many are up?")


def grid100(a, z=17):
    return svg._svg(10 * z + 8, 10 * z + 8, "".join(f'<rect x="{4 + i % 10 * z}" y="{4 + i // 10 * z}" width="{z}" height="{z}" fill="{YEL if i < a else "white"}" stroke="{INK}" stroke-width="1.3" data-cell="0"/>' for i in range(100)))


def on10(op, a, b):
    r = a + b if op == "+" else a - b; L = "Add by counting on within 10" if op == "+" else "Subtraction - counting back"; st = 1 if op == "+" else -1
    seq = ", ".join(str(a + st * i) for i in range(1, b + 1)); J = [[a + st * i, a + st * (i + 1), ""] for i in range(b)]
    return X(L, f"Find {a} {op} {b}. Count {'on' if op == '+' else 'back'} from {a}.", nlj(0, 10, dot=a), fr(f"{a} {op} {b} = " + "{B}"), f"{r}", [NL(0, 10, *[[x, y, "+1" if op == "+" else "−1"] for x, y, _ in J], step=1), TRK(0, 10, r, marker=a), PW(r, [a, b]) if op == "+" else PW(a, [b, r])], f"{a} {op} {b}",
             [f"Start at {a}.", f"Count {'on' if op == '+' else 'back'} {b}: {seq}.", f"{a} {op} {b} = {r}."], [G(["nl", 0, 10, 1, {"m": {str(a): "r"}}]), G(["nl", 0, 10, 1, {"j": J, "m": {str(a): "r"}}]), E(f"{a} {op} {b} = [{r}]", pic=G(["nl", 0, 10, 1, {"j": J, "m": {str(r): "b"}}]))], f"{'Adding goes up' if op == '+' else 'Taking away goes back'} the number line.", [f"Start at {a}.", f"Count {'on' if op == '+' else 'back'} {b}.", f"We land on {r}."],
             f"Writes {r - st}: counts {a} as the first jump.", [f"Stand on {a} on a floor number line.", f"Step {'on' if op == '+' else 'back'} {b} times."], ["Draw a number line to 10.", f"Draw {b} jumps from {a}."], "Where do we start?", f"Fewer: do only 1 jump first. Where are we now?")


def miss20(a, r, op="+"):
    if op == "+":
        x = r - a; bars, w, eq, wrong = plain_bm(r, [a, "?"]), r, [f"{a} + ", f" = {r}"], f"Adds: {a} + {r} = {a + r}."
        st = [f"The whole is {r}. One part is {a}.", f"Count on from {a} to {r}. That is {x}.", f"{a} + {x} = {r}. The missing number is {x}."]; kp = [OWN, G(["nl", 0, 20, 1, {"j": [[a, r, f"+{x}"]]}]), E(f"{a} + [{x}] = {r}", pic=G(["bar", [["", [[a, a, "b"], [x, x, "g"]]]], {"top": str(r)}]))]
        t = [BARPW(r, [a, "?"]), NL(0, 20, [a, r, f"+{x}"], marks=[a, r]), PW(r, [a, "?"])]; sy = [f"The whole is {r}.", f"One part is {a}.", f"The other part is {x}."]; hd = [f"Take {r} cubes. {a} are red.", "Count the other cubes."]
    else:
        x = r + a; bars, w, eq, wrong = plain_bm("?", [a, r]), x, ["", f" − {a} = {r}"], f"Subtracts: {max(a, r)} − {min(a, r)} = {abs(a - r)}."
        st = ["We do not know the whole.", f"The parts are {a} and {r}. Put them together.", f"{a} + {r} = {x}. The missing number is {x}."]; kp = [OWN, G(["nl", 0, 20, 1, {"j": [[max(a, r), x, f"+{min(a, r)}"]]}]), E(f"[{x}] − {a} = {r}", pic=G(["bar", [["", [[a, a, "b"], [r, r, "g"]]]], {"top": str(x)}]))]
        t = [BARPW("?", [a, r]), NL(0, 20, [r, x, f"+{a}"], marks=[r]), PW("?", [a, r])]; sy = ["The whole is missing.", "Put the 2 parts together.", f"The whole is {x}."]; hd = [f"Make a group of {a} and a group of {r}.", "Put them together. Count all."]
    return X("Find the missing number within 20", "Find the missing number.", bars, fr(eq[0] + "{B}" + eq[1]), f"{x}", t, "the missing number", st, kp, "Two parts make the whole.", sy, wrong, hd, ["Draw a bar with 2 parts.", "Write the numbers you know."], "Do we know the whole?", "Choice of 2: is the missing number a part or the whole? Point to the bar.")


def cmp_sums(l, r):
    v = lambda t: eval(t.replace("−", "-")); a, b = v(l), v(r); s = "=" if a == b else ">" if a > b else "<"; w = {"=": "is the same as", ">": "is greater than", "<": "is less than"}[s]; m = max(a, b)
    def bar2():
        k = 380 / m; b_ = ""
        for i, (t, n) in enumerate(((l, a), (r, b))): b_ += T(50, 38 + i * 62, t, 28) + RC(110, 6 + i * 62, n * k, 46, ["#cfe3f8", "#dff1d8"][i]) + "".join(f'<line x1="{110 + k * j:.1f}" x2="{110 + k * j:.1f}" y1="{6 + i * 62}" y2="{52 + i * 62}" stroke="{INK}" stroke-width="1.4"/>' for j in range(1, n))
        return svg._svg(500, 120, b_)
    return X("Compare number sentences", "Write &lt;, &gt; or =.", vstack(bar2(), sign(l, r), gap=16), "", f"{l} {s} {r}".replace("<", "&lt;").replace(">", "&gt;"), [CMP(a, b), {"k": "equationbalance", "left": l, "right": r, "show": "cubes"}, WALK([[l, f"{a}"], [r, f"{b}"]], f"{l} {s} {r}", "Find the answer on each side.", ("Side", "Answer"))], "which side is more",
             [f"Work out the left side: {l} = {a}.", f"Work out the right side: {r} = {b}.", f"{a} {s} {b}, so {l} {s} {r}."], [G(["bar", [[l, [[a, a, "b"]]]]]), G(["bar", [[l, [[a, a, "b"]]], [r, [[b, b, "g"]]]]]), E(f"{l} [{s}] {r}", pic=G(["bar", [[l, [[a, a, "b"]]], [r, [[b, b, "g"]]]]]))], "Find the 2 answers first. Then compare them.", [f"The left side is {a}.", f"The right side is {b}.", f"{a} {w} {b}."],
             "Looks only at the first number on each side.", ["Make each side with cubes.", "Put the 2 towers side by side."], ["Draw a bar for each side.", "Write the answer in each bar."], "What is the answer on each side?", "Give the first step: write the answer under the left side.")


def balance(a, b, c, first=False):
    x = a + b - c; s = a + b; eq = f"{a} + {b} = " + ("{B} + " + str(c) if first else f"{c} + " + "{B}")
    def two():
        k = 420 / s; q = ""
        for i, r in enumerate(([(a, a), (b, b)], [("?", x), (c, c)] if first else [(c, c), ("?", x)])):
            u = 4
            for t, n in r: q += RC(u, 4 + i * 56, n * k, 56, ["#cfe3f8", "#dff1d8"][i]) + T(u + n * k / 2, 42 + i * 56, t, 28, RED if t == "?" else INK); u += n * k
        return svg._svg(428, 120, q)
    full = f"{a} + {b} = " + (f"[{x}] + {c}" if first else f"{c} + [{x}]"); bar2 = [["", [[a, a, "b"], [b, b, "b"]]], ["", [[x, x, "g"], [c, c, "g"]] if first else [[c, c, "g"], [x, x, "g"]]]]
    return X("Missing number problems", "Find the missing number.", two(), fr(eq), f"{x}", [PW(s, [c, "?"]), {"k": "barmodel", "mode": "partwhole", "whole": s, "parts": [c, "?"]}, NL(0, 20, [c, s, f"+{x}"], marks=[c, s])], "the missing number",
             [f"Find the first side: {a} + {b} = {s}.", f"The other side must be {s} too. {c} and what make {s}?", f"{c} + {x} = {s}. The missing number is {x}."], [E(f"{a} + {b} = [{s}]"), OWN, E(full, pic=G(["bar", bar2]))], "The 2 sides have the same total.", [f"The first side is {s}.", f"The other side is {s}.", f"The number is {x}."],
             f"Writes {s}: writes the total, not the missing part.", [f"Make a tower of {s} cubes 2 times.", f"Break off {c} from one tower. Count the rest."], ["Draw 2 bars of the same length.", f"Write {c} in one part. Find the other part."], "What does = mean?", f"Give the first step: {a} + {b} = {s}. Then find the other part.")


def story(src, prompt, w, a, b, unit, kind, k1, tier, ask="Do we put together or take away?"):
    """kind +: the parts a and b are known. kind −: the whole w and the part a are known. unit: the thing we count"""
    x = w if kind == "+" else b; eq = f"{a} + {b} = {w}" if kind == "+" else f"{w} − {a} = {b}"
    A = ["", [[a, a, "b"], [b, "?" if kind == "−" else b, "g"]]]
    return X(src, prompt, bm("?", [a, b]) if kind == "+" else bm(w, [a, "?"]), fr("{B} " + unit), f"{x} {unit}", [BARPW("?" if kind == "+" else w, [a, b if kind == "+" else "?"]), NL(0, 20, [a, w, f"+{b}"], marks=[a] if kind == "+" else [a, w]), TF(max(a, b), min(a, b)) if kind == "+" else PW(w, [a, "?"])], f"how many {unit}{' there are' if kind == '+' else ' that is'}".replace(" that is", ""),
             [k1, f"{'Put the parts together' if kind == '+' else 'Take away'}: {eq}.", f"The answer is {x} {unit}."], [G(["bar", [A], {"top": "?" if kind == "+" else str(w)}]), G(["bar", [["", [[a, a, "b"], [b, b, "g"]]]], {"top": str(w)}]), E(eq.replace(f"= {x}", f"= [{x}]"), pic=G(["bar", [["", [[a, a, "b"], [b, b, "g"]]]], {"top": str(w)}]))], "The bar shows the whole and the 2 parts.",
             ["Tell the story.", f"{'Add' if kind == '+' else 'Subtract'}: {eq.split(' =')[0]}.", f"The answer is {x} {unit}."], f"{'Subtracts' if kind == '+' else 'Adds'}: {f'{max(a, b)} − {min(a, b)} = {abs(a - b)}' if kind == '+' else f'{w} + {a} = {w + a}'}.", ["Act it out with counters.", "Put in more counters." if kind == "+" else "Take some counters away."], ["Draw a bar with 2 parts.", "Write the numbers. Write ? for the number to find."], ask, tier)


def morefew(prompt, n1, a, n2, b, unit, add=False):
    """n1 has a (less), n2 has b (more); add: the difference is told, find b"""
    d = b - a; x = b if add else d; eq = f"{a} + {d} = {b}" if add else f"{b} − {a} = {d}"
    return X("Word problems: how many more, how many fewer", prompt, cmp(n1, a, n2, "?" if add else b, diff=d if add else "?", wb=None if not add else 380, wa=380 * a / b if add else None), fr("{B} " + unit), f"{x} {unit}", [BARCMP(n1, a, n2, "?" if add else b, diff=d if add else "?"), NL(0, 20, [a, b, f"+{d}"], marks=[a] if add else [a, b]), TF(a, d)], f"how many {unit} {n2} has" if add else f"how many more {unit} {n2} has",
             [f"{n1} has {a}. {n2} has {f'{d} more' if add else b}.", f"{'More, so add' if add else 'Compare, so subtract'}: {eq}.", f"{n2} has {x} {'' if add else 'more '}{unit}."], [OWN, G(["bar", [[n1, [[a, a, "b"], [d, d, "e"]]], [n2, [[b, b if not add else "?", "g"]]]]]), E(eq.replace(f"= {x}", f"= [{x}]"), pic=G(["bar", [[n1, [[a, a, "b"], [d, d, "e"]]], [n2, [[b, b, "g"]]]]]))], "The long bar is the short bar and the extra part.",
             ["Look at the 2 bars.", f"{n2} has more.", f"{n2} has {x} {'' if add else 'more '}{unit}."], f"Subtracts: {a} − {d} = {a - d}." if add else f"Adds: {a} + {b} = {a + b}.", [f"Make a tower of {a} cubes for {n1}.", f"Make a tower for {n2}. {'Put ' + str(d) + ' more cubes on it' if add else 'Compare the 2 towers'}."], ["Draw 2 bars that start at the same line.", "Find the extra part."], "Who has more?", "Smaller: use 5 and 3 first. Build 2 towers and compare.")


def double(n):
    return X("Doubling and halving", f"Double {n} is what number?", two_rows(n, n), fr(f"{n} + {n} = " + "{B}"), f"{2 * n}", [TF(n, n), PW(2 * n, [n, n]), NL(0, 20, [0, n, f"+{n}"], [n, 2 * n, f"+{n}"], step=1)], f"double {n}",
             [f"There are {n} red counters.", f"Double means the same again: {n} more.", f"{n} + {n} = {2 * n}. Double {n} is {2 * n}."], [G(["cu", [[n, "r"]], {"per": n}]), G(["cu", [[n, "r"], [n, "y"]], {"per": n}]), E(f"{n} + {n} = [{2 * n}]", pic=G(["cu", [[n, "r"], [n, "y"]], {"per": n}]))], "Double means 2 of the same number.", ["Double means the same again.", f"{n} and {n}.", f"Double {n} is {2 * n}."],
             f"Writes {n + 2}: adds 2.", [f"Make a row of {n} counters.", "Make the same row again. Count all."], [f"Draw {n} dots.", f"Draw {n} more dots under them."], "What does double mean?", "Smaller: double 2 and double 3 first, on fingers.")


def halve(n, src="Doubling and halving", prompt=None, unit=""):
    h = n // 2; q = prompt or f"What is half of {n}?"; u = f" {unit}" if unit else ""
    return X(src, q, array(2, h, r=17, split="h"), fr("{B}" + u), f"{h}{u}", [WALK([["All", f"{n}"], ["Make equal groups", "2 groups"], ["Count 1 group", f"{h}"]], f"{h}", "Half means 2 equal groups.", ("Do", "How many")), EQG(2, h, item="counters"), {"k": "barmodel", "mode": "share", "total": n, "groups": 2, "each": "?", "answer": h}], f"half of {n}",
             [f"There are {n}{u or ' counters'}.", "Half means 2 equal groups.", f"{n} is {h} and {h}. Half of {n} is {h}."], [G(["cu", [[n, "r"]]]), G(["arr", 2, h, {"s": 1}]), E(f"half of {n} = [{h}]", pic=G(["arr", 2, h, {"s": 1}]))], "The 2 groups have the same number.", ["Make 2 equal groups.", f"{h} and {h} is {n}.", f"Half of {n} is {h}."],
             f"Writes {n - 2}: takes away 2.", [f"Take {n} counters and 2 plates.", "Put 1 on each plate. Go on until all are gone."], [f"Draw {n} dots in 2 equal rows.", "Count 1 row."], "How many equal groups do we make?", "Smaller: find half of 4 and half of 6 first.")


# ------------------------------------------------------------ shapes
def scount(what, p, name, n, tshape):
    L = f"Count {what} on 2D shapes"; v = what == "vertices"; one = "vertex" if v else "side"; sv, mk = numbered(p, v)
    return X(L, f"How many {what} does this shape have?", sv, fr("{B} " + what), f"{n} {what}", [SH2(tshape, [what]), {"k": "geoboard", "size": 5, "shapes": [name], "show": [what]}, CNT(n)], f"how many {what} the shape has",
             [f"{'A vertex is a corner' if v else 'A side is a straight line'}. Put a dot on the first one.", f"Go around the shape. Count: {', '.join(str(i) for i in range(1, n + 1))}.", f"The shape has {n} {what}."], [{"k": "own", "marks": mk[:1]}, {"k": "own", "marks": mk}, E(f"[{n}] {what}", pic={"k": "own", "marks": mk})],
             f"Count each {one} once.", [f"Start at 1 {one}.", "Go around. Count each one.", f"It has {n} {what}."], f"Writes {n + 1}: counts the first one 2 times.", ["Trace the shape with a finger.", f"Put a counter on each {one}. Count the counters."], ["Draw the shape.", f"Put a dot on each {one}. Count the dots."], f"What is a {one}?", f"Point: put a finger on the first {one}. Keep it there and count around.")


def numbered(p, corners):
    """the shape on the slide, and the marks that count its corners (or its sides)"""
    k = 170 / max(max(x for x, y in p) - min(x for x, y in p), max(y for x, y in p) - min(y for x, y in p)); x0, y0 = min(x for x, y in p), min(y for x, y in p)
    Q = [(34 + (x - x0) * k, 34 + (y - y0) * k) for x, y in p]; w, h = max(x for x, y in Q) + 34, max(y for x, y in Q) + 34; mk = []; n = len(Q)
    turn = sum(Q[i][0] * Q[(i + 1) % n][1] - Q[(i + 1) % n][0] * Q[i][1] for i in range(n)) > 0; cx, cy = sum(x for x, y in Q) / n, sum(y for x, y in Q) / n
    for i in range(n):
        (a, b), (c, d) = Q[i], Q[(i + 1) % n]
        if corners: L = math.hypot(a - cx, b - cy); mk.append(["t", round(a + (a - cx) / L * 17, 1), round(b + (b - cy) / L * 17, 1), str(i + 1), "r", 30])
        else: L = math.hypot(c - a, d - b) * (1 if turn else -1); mk.append(["t", round((a + c) / 2 + (d - b) / L * 17, 1), round((b + d) / 2 - (c - a) / L * 17, 1), str(i + 1), "r", 30])
    return svg._svg(round(w), round(h), f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in Q)}" fill="#cfe3f8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'), mk


def pick_shape(L, prompt, ps, ns, want, names, goal, what="sides", tier=None):
    """which shapes have `want` sides (or vertices)? ns: how many each shape has"""
    ok = [chr(65 + i) for i, n in enumerate(ns) if n == want]; a = " and ".join(ok) if len(ok) < 3 else ", ".join(ok[:-1]) + " and " + ok[-1]; one = {"sides": "side", "vertices": "vertex"}[what]
    return X(L, prompt, pad(pics(ps, 120, write=False), t=6), "", a, [SH2(names, [what]), dict(sorted_tool(names, ns, want, what)), TABLE(what.capitalize(), list("ABCDEF"[:len(ps)]), ns, "Shape") | {"work": table_work(ns, want, what, a)}], goal,
             [f"Count the {what} of each shape.", f"{', '.join(f'{chr(65 + i)} has {n}' for i, n in enumerate(ns))}.", f"{a} {'has' if len(ok) == 1 else 'have'} {want} {what}. Circle {a}."], [OWN, G(["tbl", [["Shape", what.capitalize()]] + [[chr(65 + i), str(n)] for i, n in enumerate(ns)], {"hl": [[i + 1, 1] for i, n in enumerate(ns) if n == want]}]), DONE],
             f"The number of {what} tells us the shape.", [f"Count the {what}.", f"We want {want} {what}.", f"Circle {a}."], "Picks by the size or the color.", ["Trace each shape with a finger.", f"Put a counter on each {one}. Count."], [f"Put a dot on each {one}.", "Write the number in the shape."], f"What do we count on each shape?", tier or f"Fewer: look at 1 shape at a time. Count its {what}.")


def sorted_tool(names, ns, want, what):
    L = "ABCDEF"; nm = {"sides": "sides", "vertices": "vertices"}[what]; ok = [L[i] for i, n in enumerate(ns) if n == want]; a = " and ".join(ok) if len(ok) < 3 else ", ".join(ok[:-1]) + " and " + ok[-1]
    return {"k": "sorter", "items": list(L[:len(ns)]), "groups": [f"{want} {nm}", f"not {want}"], "answers": [0 if n == want else 1 for n in ns], "work": {"do": "boxes", "items": [[L[i], 0 if n == want else 1, f"Shape {L[i]} has {n} {nm}"] for i, n in enumerate(ns)], "boxes": [f"{want} {nm}", f"not {want}"], "ask": f"Count the {nm} of each shape.", "fin": f"Circle [{a}].", "why": f"We look for {want} {nm}.", "echo": f"Circle {a}.", "eq": ["Circle:", a]}}


def table_work(ns, want, what, a):
    L = "ABCDEF"
    return {"do": "table", "head": ["Shape", what.capitalize()], "rows": [[L[i], f"{n}@{i + 1}"] for i, n in enumerate(ns)], "hl": [-1] + list(range(len(ns))), "say": [f"Count the {what}. Do 1 shape at a time."] + [f"Shape {L[i]} has |{n} {what}|." for i, n in enumerate(ns[:-1])] + [f"Shape {L[len(ns) - 1]} has |{ns[-1]} {what}|. Circle [{a}]. // We look for {want} {what}. // Circle {a}."], "eq": ["Circle:", a]}


def solid_n(L, kind, tname, name, what, n, how, prompt=None):
    return X(L, prompt or f"How many {what} does this {name} have?", solid(kind, 170), fr("{B} " + what), f"{n} {what}", [SH3(tname, [what]), WALK([["Top and bottom", "2"], ["Around the sides", "4"], ["All", "6"]] if what == "faces" else [["Top", "4"], ["Bottom", "4"], ["All", "8"]], f"{n} {what}", f"Count the {what} in 2 parts.", ("Where", "How many")), CNT(n)], f"how many {what} the {name} has",
             [how[0], how[1], f"The {name} has {n} {what}."], [OWN, G(["row", ["sol", {"cube": "cube", "cuboid": "cuboid"}[tname]], ["eq", how[2], 34]]), E(f"[{n}] {what}", pic=OWN)], "Some are at the back. We do not see them, but we count them.", ["Count the ones we see.", "Count the ones at the back.", f"It has {n} {what}."], f"Writes {how[3]}: counts only the ones we see.",
             [f"Hold a real box.", f"Put a sticker on each {'face' if what == 'faces' else 'vertex'}. Count the stickers."], [f"Draw the {name}.", "Write a number on each one."], f"What is a {'face' if what == 'faces' else 'vertex'}?", "Act it out: hold a box. Turn it around and count together.")


def pick_solid(L, prompt, kinds, ok, facts, goal, why, wrong, ask, group, say, tl=None):
    """facts: one short true sentence for each solid; group: the 2 boxes to sort in"""
    TN = {"cube": "cube", "sphere": "sphere", "cylinder": "cylinder", "cone": "cone", "cuboid": "cuboid", "pyramid": "square pyramid", "prism": "triangular prism"}; A = "ABCDEF"; want = [A[i] for i in ok]; a = " and ".join(want)
    items = [[A[i], 0 if i in ok else 1, f"{A[i]}: {f}"] for i, f in enumerate(facts)]
    srt = {"k": "sorter", "items": list(A[:len(kinds)]), "groups": group, "answers": [x[1] for x in items], "work": {"do": "boxes", "items": items, "boxes": group, "ask": "Look at each shape.", "fin": f"Circle [{a}].", "why": why, "echo": f"Circle {a}.", "eq": ["Circle:", a]}}
    tab = TABLE("What we see", list(A[:len(kinds)]), facts, "Shape") | {"work": {"do": "table", "head": ["Shape", "What we see"], "rows": [[A[i], f"{f}@{i + 1}"] for i, f in enumerate(facts)], "hl": [-1] + list(range(len(facts))), "say": ["Look at 1 shape at a time."] + [f"Shape {A[i]}: |{f}|." for i, f in enumerate(facts[:-1])] + [f"Shape {A[len(facts) - 1]}: |{facts[-1]}|. Circle [{a}]. // {why} // Circle {a}."], "eq": ["Circle:", a]}}
    return X(L, prompt, pad(solids(kinds, 120), t=6), "", a, [srt, tab, CHART(list(A[:len(kinds)]), tl[0]) if isinstance(tl, tuple) else SH3(tl or [TN[k] for k in kinds])], goal,
             ["Look at each shape.", " ".join(f"{A[i]}: {f}." for i, f in enumerate(facts)), f"Circle {a}."], [OWN, G(["tbl", [["Shape", "What we see"]] + [[A[i], f] for i, f in enumerate(facts)], {"hl": [[i + 1, 1] for i in ok]}]), DONE], why, [*say, f"Circle {a}."], wrong,
             ["Use real things: a ball, a can, a box, a party hat.", "Touch and turn each one."], ["Look at each picture.", "Mark yes or no next to each letter."], ask, "Choice of 2: look at 2 shapes first. Ask the same question for each.")


# ------------------------------------------------------------ fractions
FR = {2: "half", 4: "fourth"}
def pick_part(L, prompt, items, ok, facts, goal, why, wrong, ask, d, s, say, tier):
    a = "ABC"[ok]
    return X(L, prompt, pad(labeled(items, gap=50), b=8), "", a, [{"k": "sorter", "items": list("ABC"), "groups": ["yes", "no"], "answers": [0 if i == ok else 1 for i in range(3)], "work": {"do": "boxes", "items": [["ABC"[i], 0 if i == ok else 1, f"{'ABC'[i]}: {f}"] for i, f in enumerate(facts)], "boxes": ["yes", "no"], "ask": "Look at the parts of each shape.", "fin": f"Circle [{a}].", "why": why, "echo": f"Circle {a}.", "eq": ["Circle:", a]}},
             TABLE("The parts", list("ABC"), facts, "Shape") | {"work": {"do": "table", "head": ["Shape", "The parts"], "rows": [["ABC"[i], f"{f}@{i + 1}"] for i, f in enumerate(facts)], "hl": [-1, 0, 1, 2], "say": ["Look at 1 shape at a time."] + [f"Shape {'ABC'[i]}: |{f}|." for i, f in enumerate(facts[:2])] + [f"Shape C: |{facts[2]}|. Circle [{a}]. // {why} // Circle {a}."], "eq": ["Circle:", a]}}, FB(d, s)], goal,
             ["Look at the parts of each shape.", " ".join(f"{'ABC'[i]}: {f}." for i, f in enumerate(facts)), f"{why} Circle {a}."], [OWN, G(["tbl", [["Shape", "The parts"]] + [["ABC"[i], f] for i, f in enumerate(facts)], {"hl": [[ok + 1, 1]]}]), DONE], why, [*say, f"Circle {a}."], wrong,
             ["Fold a paper. Open it.", "Put the parts on top of each other. Do they match?"], ["Draw the shape. Draw the lines.", "Check that the parts match."], ask, tier)


def shaded(L, prompt, svg_, n, d, goal, tier, ask="How many equal parts are there?", pt="shaded"):
    f = f"{n}/{d}"; w = f"{n} {FR[d]}{'s' if n > 1 else ''}"
    return X(L, prompt, svg_, fr("{B} of {B} equal parts"), f"{n} of {d} equal parts", [FB(d, n), PART(d, n), {"k": "fractioncircles", "den": d, "shaded": n}], goal,
             [f"Count the equal parts: {d}.", f"{n} part{' is' if n == 1 else 's are'} {pt}.", f"{n} of {d} equal parts is {f}."], [OWN, G(["fr", [[n, d, ""]]]), G(["fr", [[n, d, f]]])], "The bottom number is all the equal parts. The top number is the shaded parts." if pt == "shaded" else "The bottom number is all the equal parts.",
             [f"There are {d} equal parts.", f"{n} part{' is' if n == 1 else 's are'} {pt}.", f"It is {f}."], f"Writes {n} of {d - n}: does not count the {pt} part{'s' if n > 1 else ''}.", [f"Fold a paper into {d} equal parts.", f"Color {n} part{'' if n == 1 else 's'}."], [f"Draw a bar with {d} equal parts.", f"Shade {n}."], ask, tier)


def group_part(L, d, n, prompt, unit, tier):
    q = n // d; u = f" {unit}" if unit else ""
    return X(L, prompt, array(d, q, r=16, split="rows" if d > 2 else "h"), fr("{B}" + u), f"{q}{u}", [WALK([["All", f"{n}"], ["Make equal groups", f"{d} groups"], ["Count 1 group", f"{q}"]], f"{q}", f"{'Half' if d == 2 else 'One fourth'} means {d} equal groups.", ("Do", "How many")), EQG(d, q, item="counters"), {"k": "barmodel", "mode": "share", "total": n, "groups": d, "each": "?", "answer": q}], f"{'half' if d == 2 else 'one fourth'} of {n}",
             [f"There are {n}{u or ' counters'}.", f"{'Half' if d == 2 else 'One fourth'} means {d} equal groups.", f"{n} in {d} equal groups is {q} in each. The answer is {q}."], [G(["cu", [[n, "r"]]]), G(["grp", d, q, {}]), G(["grp", d, q, {"lab": str(q)}])], "The groups have the same number.", [f"Make {d} equal groups.", "Count 1 group.", f"There are {q} in each group."],
             f"Writes {n - d}: takes away {d}.", [f"Take {n} counters and {d} plates.", "Put 1 on each plate. Go on until all are gone."], [f"Draw {d} circles.", f"Share {n} dots. Count 1 circle."], "How many equal groups do we make?", tier)


def whole_of(d, q):
    w = d * q; f = "Half" if d == 2 else "One fourth"
    return X("Find the whole", f"{f} of a number is {q}. What is the number?", bar_eq(d, q), fr("{B}"), f"{w}", [{"k": "barmodel", "mode": "equal", "groups": d, "each": q, "total": "?", "answer": w}, EQG(d, q, total=w), NL(0, 20, *[[i * q, i * q + q, f"+{q}"] for i in range(d)], step=1)], "the whole number",
             [f"{f} is 1 of {d} equal parts. This part is {q}.", f"Each part is {q}.", f"{' + '.join([str(q)] * d)} = {w}. The whole is {w}."], [OWN, G(["bar", [["", [[q, q, "b"]] * d]], {"top": "?"}]), G(["bar", [["", [[q, q, "b"]] * d]], {"top": str(w)}])], "All the parts are equal.", [f"There are {d} equal parts.", f"Each part is {q}.", f"The whole is {w}."],
             f"Writes {q // 2 if d == 2 else q + d}: does not put {d} parts together.", [f"Put {q} counters in 1 cup.", f"Put {q} in each of the {d} cups. Count all."], [f"Draw a bar with {d} equal parts.", f"Write {q} in each part. Add."], "How many equal parts are there?", f"Fewer: write {q} in 2 parts first. Then {'add' if d == 2 else 'do the other 2 parts'}.")


def bar_eq(d, q):
    W = 400; k = W / d
    return svg._svg(W + 8, 108, f'<path d="M4 44V34H{W + 4}V44" fill="none" stroke="{INK}" stroke-width="2.4"/>' + T(W / 2 + 4, 26, "?", 30, RED) + "".join(RC(4 + i * k, 50, k, 54, "#cfe3f8" if i == 0 else "white") for i in range(d)) + T(4 + k / 2, 87, q, 30))


# ------------------------------------------------------------ length, time and data
def longer(a, b, na, nb):
    d = a - b
    return X("Compare lengths and heights", f"How many cubes taller is tower A?", tower2(a, b), fr("{B} cubes"), f"{d} cubes", [PW(a, [b, "?"]), BARCMP("B", b, "A", a, diff="?"), NL(0, 20, [b, a, f"+{d}"], marks=[b, a])], "how many cubes taller tower A is",
             [f"Tower A has {a} cubes. Tower B has {b} cubes.", f"Compare, so subtract: {a} − {b}.", f"{a} − {b} = {d}. Tower A is {d} cubes taller."], [OWN, G(["bar", [["A", [[a, a, "g"]]], ["B", [[b, b, "y"], [d, "?", "e"]]]]]), E(f"{a} − {b} = [{d}]", pic=G(["bar", [["A", [[a, a, "g"]]], ["B", [[b, b, "y"], [d, d, "e"]]]]]))], "Taller asks for the difference.", ["Count the 2 towers.", f"{a} − {b} = {d}.", f"A is {d} cubes taller."],
             f"Writes {a}: counts only tower A.", [f"Build towers of {a} and {b} cubes.", "Put them side by side. Count the extra cubes."], ["Draw the 2 towers next to each other.", "Ring the extra cubes."], "Which tower is taller?", "Fewer: put a finger at the top of tower B. Count only the cubes above it in A.")


def longpick(ls, names):
    i = ls.index(max(ls)); l = "ABC"[i]
    return X("Compare lengths and heights", "Which is the longest?", pad(rows_abc(ls, names), l=8), "", l, [UM([(x, n, c) for x, n, c in zip("ABC", ls, ("red", "blue", "green"))]), srt3(ls, l), tab3(ls, l)], "the longest thing",
             ["They all start at the same line.", f"Count the squares: A is {ls[0]}, B is {ls[1]}, C is {ls[2]}.", f"{max(ls)} is the most. {l} is the longest."], [OWN, G(["bar", [[x, [[n, n, c]]] for x, n, c in zip("ABC", ls, "rbg")]]), DONE], "Start at the same line. Then look at the ends.", ["They start at the same line.", "Look at the ends.", f"{l} is the longest."],
             "Picks the thickest one.", ["Put 3 things in a line. Start at the edge of the desk.", "See which one goes the farthest."], ["Draw a line down at the start.", "Draw a line down at each end."], "Do they start at the same line?", "Fewer: compare A and B first. Then compare the longer one with C.")


def srt3(ls, l): return {"k": "sorter", "items": list("ABC"), "groups": ["longest", "not longest"], "answers": [0 if x == l else 1 for x in "ABC"], "work": {"do": "boxes", "items": [[x, 0 if x == l else 1, f"{x} is {n} squares long"] for x, n in zip("ABC", ls)], "boxes": ["longest", "not longest"], "ask": "How long is each one?", "fin": f"Circle [{l}].", "why": f"{max(ls)} is the most.", "echo": f"{l} is the longest.", "eq": ["Longest:", l]}}
def tab3(ls, l): return TABLE("Squares", list("ABC"), ls, "Thing") | {"work": {"do": "table", "head": ["Thing", "Squares"], "rows": [[x, f"{n}@{i + 1}"] for i, (x, n) in enumerate(zip("ABC", ls))], "hl": [-1, 0, 1, 2], "say": ["Count the squares under each one.", f"A is |{ls[0]}| squares.", f"B is |{ls[1]}| squares.", f"C is |{ls[2]}| squares. The longest is [{l}]. // {max(ls)} is the most. // {l} is the longest."], "eq": ["Longest:", l]}}


def rows_abc(ls, names, u=40):
    m = max(ls) + 1; b = f'<line x1="44" y1="2" x2="44" y2="176" stroke="#888" stroke-width="2.4" stroke-dasharray="5 4"/>'
    for i, (n, k) in enumerate(zip(ls, names)):
        y = 8 + i * 58; b += "".join(f'<rect x="{44 + j * u}" y="{y - 4}" width="{u}" height="46" fill="none" stroke="#cfd6de" stroke-width="1.4" data-cell="0"/>' for j in range(m)) + T(20, y + 28, "ABC"[i], 30) + f'<g data-len="{n}">' + thing(k, 44, 44 + n * u, y + 4, 28) + "</g>"
    return svg._svg(48 + m * u, 178, b)


def tower2(a, b, s=21):
    q = f'<line x1="6" y1="{a * s + 6}" x2="190" y2="{a * s + 6}" stroke="{INK}" stroke-width="3"/>'
    for i, (n, c) in enumerate(((a, "#93C47D"), (b, YEL))): q += "".join(f'<rect class="t{"AB"[i]}" x="{40 + i * 84}" y="{4 + (a - 1 - j) * s}" width="{s + 6}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>' for j in range(n)) + T(54 + i * 84, a * s + 36, "AB"[i], 28)
    return svg._svg(196, a * s + 42, q)


def order_len(ls, down=False):
    o = sorted(range(3), key=lambda i: ls[i] * (-1 if down else 1)); L = ["ABC"[i] for i in o]; N = [ls[i] for i in o]; w = "longest to shortest" if down else "shortest to longest"; end = f"{N[0]}, {N[1]}, {N[2]}"; g, k = ("longest", "shortest") if down else ("shortest", "longest")
    return X("Order lengths and heights", f"Write the lengths from {w}.", lines_abc(ls, unit=46, lab=[str(n) for n in ls]), fr("{B}, {B}, {B}"), end, [NL(0, 10, marks=ls, step=1), {"k": "sorter", "items": list("ABC"), "groups": ["1st", "2nd", "3rd"], "answers": [L.index(x) for x in "ABC"], "work": {"do": "boxes", "items": [[x, L.index(x), f"{x} is {n} cubes long"] for x, n in zip(L, N)], "boxes": ["1st", "2nd", "3rd"], "ask": f"Put the lines from {w}.", "fin": f"Write [{end}].", "why": "Compare the numbers.", "echo": f"{end}.", "eq": ["Order:", end]}},
             tab3(ls, "ABC"[ls.index(max(ls))]) | {"work": {"do": "table", "head": ["Line", "Cubes"], "rows": [[x, f"{n}@{i + 1}"] for i, (x, n) in enumerate(zip("ABC", ls))], "hl": [-1, 0, 1, 2], "say": ["Read how long each line is.", f"A is |{ls[0]}|.", f"B is |{ls[1]}|.", f"C is |{ls[2]}|. The order is [{end}]. // We go from {w}. // {end}."], "eq": ["Order:", end]}}], f"the lengths from {w}",
             [f"Read the lengths: A is {ls[0]}, B is {ls[1]}, C is {ls[2]}.", f"The {g} is {L[0]}: {N[0]}. The {k} is {L[2]}: {N[2]}.", f"The order is {end}."], [OWN, G(["bar", [[x, [[n, n, "b"]]] for x, n in zip(L, N)]]), E(f"[{N[0]}], [{N[1]}], [{N[2]}]", pic=G(["bar", [[x, [[n, n, "b"]]] for x, n in zip(L, N)]]))], "Compare the numbers to put the lines in order.", [f"{N[0]} is the {g}.", f"{N[2]} is the {k}.", f"{end}."],
             f"Writes {N[2]}, {N[1]}, {N[0]}: goes the wrong way.", ["Make 3 towers with cubes.", "Put them in a line, in order."], ["Look at the number next to each line.", "Write 1, 2, 3 for the order."], f"Which line is the {g}?", f"Give the first step: the {g} is {N[0]}. Then compare the other 2.")


def measure(L, kind, n, unit, more=0, color=None):
    un = {"cube": "cubes", "clip": "paper clips"}[unit]; c = color or "yellow"
    return X(L, f"How many {un} long is the {kind}?", row_of(kind, n, unit, more=more, u=44 if n + more < 12 else 40), fr("{B} " + un), f"{n} {un}", [{"k": "unitmeasure", "mode": "length", "items": [{"name": kind, "len": n, "color": c}], "unit": {"cube": "cubes", "clip": "clips"}[unit], "units": True} if unit == "cube" else NL(0, 10, [0, n, f"+{n}"], step=1), CNT(n), WALK([["Start at the end", "0"], [f"Count {n // 2}", f"{n // 2}"], ["Go on to the end", f"{n}"]], f"{n} {un}", f"Count the {un} under the {kind}.", ("Do", "Number"))], f"how long the {kind} is",
             [f"The {kind} starts at the first {un[:-1]}.", f"Count the {un} under the {kind}. Stop at its end.", f"The {kind} is {n} {un} long."], [OWN, G(["cu", [[n, "b"]], {"per": 10, "lab": f"{n} {un}"}]), E(f"[{n}] {un}", pic=OWN)], f"The {un} touch. There are no gaps.", ["Start at the first one.", "Stop at the end.", f"It is {n} {un} long."],
             f"Writes {n + more}: counts all the {un}." if more else f"Writes {n - 1}: misses the first one.", [f"Put a real {kind} on the desk.", f"Put {un} under it. No gaps. Count."], [f"Put a dot on each {un[:-1]} under the {kind}.", "Count the dots."], f"Where does the {kind} end?", "Point: touch each one as you count. Stop at the dotted line.")


def string3(first, a, s, b, longer_=True):
    """A, a string and B: which is longer (shorter) than the string?"""
    l = "A" if (a > s) == longer_ else "B"; w = "longer" if longer_ else "shorter"
    def dr():
        q = f'<line x1="104" y1="2" x2="104" y2="152" stroke="#888" stroke-width="2.4" stroke-dasharray="5 4"/>'
        for i, (t, n, c) in enumerate((("A", a, "#8FBCE6"), ("string", s, None), ("B", b, "#93C47D"))):
            y = 8 + i * 50; q += T(50, y + 26, t, 30 if len(t) < 2 else 24)
            q += RC(104, y, n * 44, 34, c) if c else f'<path data-string="{n}" d="M104 {y + 17}' + "".join(f'q11 -14 22 0q11 14 22 0' for _ in range(n)) + f'" fill="none" stroke="#C2185B" stroke-width="6"/>'
        return svg._svg(114 + max(a, s, b) * 44, 156, q)
    fa = [f"{'longer' if n > s else 'shorter'} than the string" for n in (a, b)]
    srt = {"k": "sorter", "items": ["A", "B"], "groups": ["longer", "shorter"], "answers": [0 if a > s else 1, 0 if b > s else 1], "work": {"do": "boxes", "items": [["A", 0 if a > s else 1, f"A is {fa[0]}"], ["B", 0 if b > s else 1, f"B is {fa[1]}"]], "boxes": ["longer", "shorter"], "ask": "Look at the end of the string.", "fin": f"Circle [{l}].", "why": "The string helps us compare.", "echo": f"{l} is {w}.", "eq": ["Circle:", l]}}
    tab = TABLE("Next to the string", ["A", "B"], fa, "Ribbon") | {"work": {"do": "table", "head": ["Ribbon", "Next to the string"], "rows": [["A", fa[0] + "@1"], ["B", fa[1] + "@2"]], "hl": [-1, 0, 1], "say": ["Look at the end of the string.", f"A is |{fa[0]}|.", f"B is |{fa[1]}|. Circle [{l}]. // The string helps us compare. // {l} is {w}."], "eq": ["Circle:", l]}}
    return X("Compare lengths with a string", f"Which ribbon is {w} than the string?", dr(), "", l, [srt, tab, BARCMP("string", s, l, a if l == "A" else b, diff="?") if longer_ else BARCMP(l, a if l == "A" else b, "string", s, diff="?")], f"the ribbon that is {w} than the string",
             ["They all start at the same line. Look at the end of the string.", f"A is {fa[0]}. B is {fa[1]}.", f"{l} is {w} than the string."], [OWN, G(["bar", [["A", [[a, "", "b"]]], ["string", [[s, "", "r"]]], ["B", [[b, "", "g"]]]]]), DONE], "The string helps us compare.", ["Look at the string.", "Look at the ends.", f"{l} is {w}."],
             f"Picks {'B' if l == 'A' else 'A'}: mixes up longer and shorter.", ["Cut a string.", "Put it next to 2 things. Which one goes past the string?"], ["Draw a line down at the end of the string.", "See which ribbon crosses it."], "Where does the string end?", "Choice of 2: does A go past the string? Yes or no? Then look at B.")


def oclock(h, half=False):
    t = f"{h}:{'30' if half else '00'}"
    return X("O'clock and half past", "What time is it?", clk(h, 30 if half else 0, r=105), fr("half past {B}" if half else "{B} o’clock"), f"half past {h}" if half else f"{h} o’clock", [CLK(t), {"k": "sorter", "items": ["long hand", "short hand"], "groups": ["o’clock or half past", "the hour"], "answers": [0, 1], "work": {"do": "boxes", "items": [["long hand", 0, f"It points to {6 if half else 12}, so it is {'half past' if half else 'o’clock'}"], ["short hand", 1, f"It {'is just past' if half else 'points to'} {h}"]], "boxes": ["o’clock or half past", "the hour"], "ask": "Look at the 2 hands.", "fin": f"Write [{h}].", "why": "The short hand tells the hour.", "echo": f"{'Half past ' + str(h) if half else str(h) + ' o’clock'}.", "eq": ["Hour:", str(h)]}},
             TABLE("What it shows", ["long hand", "short hand"], [6 if half else 12, h], "Hand") | {"work": {"do": "table", "head": ["Hand", "What it shows"], "rows": [["long hand", f"{'half past' if half else 'o’clock'}@1"], ["short hand", f"{h}@2"]], "hl": [-1, 0, 1], "say": ["Look at the long hand first.", f"The long hand is at {6 if half else 12}: |{'half past' if half else 'o’clock'}|.", f"The short hand {'is just past' if half else 'is at'} |{h}|. It is [{'half past ' + str(h) if half else str(h) + ' o’clock'}]. // The short hand tells the hour. // {'Half past ' + str(h) if half else str(h) + ' o’clock'}."], "eq": ["Time:", f"half past {h}" if half else f"{h} o’clock"]}}], "the time on the clock",
             [f"The long hand is at {6 if half else 12}. It is {'half past' if half else 'o’clock'}.", f"The short hand is {'just past' if half else 'at'} {h}.", f"It is {'half past ' + str(h) if half else str(h) + ' o’clock'}."], [G(["clk", h, 30 if half else 0, {"a": [0, 30]} if half else {}]), G(["clk", h, 30 if half else 0, {}]), G(["clk", h, 30 if half else 0, {"lab": f"half past {h}" if half else f"{h} o’clock"}])], "The short hand tells the hour.", [f"The long hand is at {6 if half else 12}.", "The short hand tells the hour.", f"It is {'half past ' + str(h) if half else str(h) + ' o’clock'}."],
             f"Writes {'half past ' + str(h % 12 + 1) if half else '12 o’clock'}: {'reads the next hour' if half else 'reads the long hand'}.", [f"Set a clock to {h} o’clock.", "Move the long hand to 6. Look at the short hand." if half else "Point to the short hand. Read it."], ["Draw a clock with a short hand and a long hand.", "Ring the short hand."], "Which hand tells the hour?", "Point: put a finger on the short hand. Which number is it at or just past?")


def minutes(prompt, h, half):
    n = 30 if half else 60; L = "Minutes in an hour"; w = "Half an hour" if half else "1 hour"
    return X(L, prompt, hstack(clk(h, 0, r=78), svg._svg(70, 40, f'<path d="M4 20H54" stroke="{INK}" stroke-width="5"/><polygon points="66,20 48,8 48,32" fill="{INK}"/>'), clk(h if half else h + 1, 30 if half else 0, r=78), gap=14), fr("{B} minutes"), f"{n} minutes", [NL(0, 60, [0, n, f"{n} minutes"], step=5), CLK(f"{h}:{'30' if half else '00'}"), {"k": "timeline", "start": f"{h}:00", "end": f"{h}:30" if half else f"{h + 1}:00", "ticks": 5}], "how many minutes go by",
             [f"The long hand goes {'halfway' if half else 'all the way'} around the clock.", f"Count in 5s: 5, 10, 15 ... {n}.", f"{w} is {n} minutes."], [G(["clk", h, 30 if half else 0, {"a": [0, n]}]), G(["nl", 0, 60, 5, {"j": [[i, i + 5, ""] for i in range(0, n, 5)], "l": 10}]), G(["clk", h if half else h + 1, 30 if half else 0, {"a": [0, n], "lab": f"{n} minutes"}])], "1 time around the clock is 60 minutes.", [f"The long hand goes {'halfway' if half else 'all the way'}.", "Count in 5s.", f"{w} is {n} minutes."],
             "Writes 6: reads the number on the clock." if half else "Writes 1: that is hours, not minutes.", [f"Set a clock to {h} o’clock.", f"Move the long hand {'to 6' if half else 'all the way around'}. Count in 5s."], ["Draw a clock.", "Write 5, 10, 15 around it."], "How far does the long hand go?", "Pattern first: count in 5s together to 60. Then use the clock.")


def hours(kind):
    if kind == "left":
        return X("Hours in a day", "1 day is 24 hours. 12 hours are gone. How many hours are left?", bm(24, [12, "?"]), fr("{B} hours"), "12 hours", [BARPW(24, [12, "?"]), NL(0, 24, [12, 24, "+12"], step=1, labels=[0, 12, 24]), PW(24, [12, "?"])], "how many hours are left in the day",
                 ["The whole day is 24 hours. 12 are gone.", "Count on from 12 to 24. That is 12.", "24 − 12 = 12. There are 12 hours left."], [OWN, G(["nl", 0, 24, 1, {"j": [[12, 24, "+12"]], "l": [0, 12, 24]}]), E("24 − 12 = [12]", pic=G(["bar", [["", [[12, 12, "b"], [12, 12, "g"]]]], {"top": "24"}]))], "12 hours is half of a day.", ["A day is 24 hours.", "12 hours are gone.", "There are 12 hours left."],
                 "Adds: 24 + 12 = 36.", ["Take 24 cubes for 24 hours.", "Take away 12. Count what is left."], ["Draw a bar for 1 day. Write 24.", "Cut it in 2 parts. Write 12 in one part."], "How many hours are in 1 day?", "Smaller: a day is 2 parts of 12 hours. Show 1 part, then the other.")
    return X("Hours in a day", "1 day is 24 hours. How many hours are in 2 days?", bm("?", [24, 24]), fr("{B} hours"), "48 hours", [BARPW("?", [24, 24]), dict(B10(24), b=24, op="+"), {"k": "column", "op": "+", "a": 24, "b": 24}], "how many hours are in 2 days",
             ["1 day is 24 hours. 2 days are 24 and 24.", "2 tens and 2 tens is 4 tens. 4 ones and 4 ones is 8 ones.", "24 + 24 = 48. There are 48 hours."], [OWN, G(["row", bt(24, lab="24"), bt(24, lab="24"), {"gap": 60}]), E("24 + 24 = [48]", pic=G(bt(48)))], "Add the hours of the 2 days.", ["1 day is 24 hours.", "Add 24 and 24.", "2 days are 48 hours."],
             "Writes 26: adds 2 and 24.", ["Build 24 with rods and cubes 2 times.", "Put them together. Count."], ["Draw 2 sticks and 4 dots for each day.", "Count the sticks. Count the dots."], "How many hours are in 1 day?", "Give the first step: write 24 + 24. Add the ones, then the tens.")


def tal(n):
    g, r = divmod(n, 5)
    return X("Make tally charts", "How many tally marks are there?", tally(n, h=80, step=20, gx=34), fr("{B}"), f"{n}", [{"k": "tally", "n": n, "hide": True}, CNT(n), TF(10, n - 10)], "how many tally marks there are",
             ["Each full group is 5.", f"Count in 5s: {', '.join(str(5 * i) for i in range(1, g + 1))}. Then count on {r} more.", f"There are {n} tally marks."], [OWN, G(["grp", g, 5, {"lab": [str(5 * i) for i in range(1, g + 1)]}], ["cu", [[r, "b"]]]), E(f"[{n}] tally marks", pic=OWN)], "The line across is mark number 5.", ["Count in 5s.", f"Then count {r} more.", f"There are {n} marks."],
             f"Writes {g * 4 + r}: does not count the line across.", ["Make groups of 5 sticks.", "Count in 5s. Then count the other sticks."], ["Write 5, 10 under the groups.", "Count on for the other marks."], "How many are in 1 full group?", "Fewer: count 1 full group first. It is 5.")


def data(L, svg_, tools, prompt, unit, x, how, eq=None, wrong="Reads the wrong row.", ask="Which row do we need?", keep=None, short=None, tier="Point: put a finger on the word. Move across to find the number.", goal=None):
    """a question about a table or a graph. eq: the sum, when there is one"""
    return X(L, prompt, svg_, fr("{B} " + unit), f"{x} {unit}", tools, goal or f"the answer: how many {unit}", how, keep, "Find the right row first. Then find the number.", short, wrong, ["Make the graph with cubes. 1 cube is 1 thing.", "Touch and count."], ["Put a line under the words you need.", "Write the numbers. Then find the answer."], ask, tier)


def bars2(n1, a, n2, b): return G(["bar", [[n1, [[a, a, "b"]]], [n2, [[b, b, "g"], [a - b, a - b, "e"]]]]])
def BAR2(n1, a, n2, b): return BARCMP(n2, b, n1, a, diff="?")


GEO = {"L6": [[0, 0], [2, 0], [2, 2], [4, 2], [4, 4], [0, 4]], "kite": [[2, 0], [4, 2], [2, 4], [0, 2]]}
LSH = [(0, 0), (1.2, 0), (1.2, 1.4), (2.6, 1.4), (2.6, 2.6), (0, 2.6)]
SLANT = [(0, 0.5), (2.2, 0), (2.8, 1.8), (0.4, 2.2)]


def turn_next(kind, ang, opts, ok, step, name):
    """a pattern made by turning one shape; 3 cards to choose from"""
    l = "ABC"[ok]; tn = {90: "quarter", 180: "half"}[step]; nx = ang[-1] + step
    fa = ["yes" if i == ok else "no" for i in range(3)]
    dirs = {0: "up", 90: "right", 180: "down", 270: "left"}; seq = [dirs[a % 360] for a in ang]; look = [dirs[a % 360] for a in opts]
    return X("Shape patterns with turns", "What comes next?", pad(vstack(tpat(kind, ang, blanks=1, s=66), tiles(kind, opts, s=66), gap=18), b=8), "", l, [{"k": "sorter", "items": list("ABC"), "groups": ["next", "not next"], "answers": [0 if i == ok else 1 for i in range(3)], "work": {"do": "boxes", "items": [["ABC"[i], 0 if i == ok else 1, f"{'ABC'[i]} points {d}"] for i, d in enumerate(look)], "boxes": ["next", "not next"], "ask": f"The {name} makes a {tn} turn each time.", "fin": f"Circle [{l}].", "why": f"After {seq[-1]} comes {look[ok]}.", "echo": f"Circle {l}.", "eq": ["Circle:", l]}},
             TABLE("Points", ["1st", "2nd", "3rd", "4th"], seq + [look[ok]], "Picture") | {"work": {"do": "table", "head": ["Picture", "Points"], "rows": [[o, f"{d}@{i + 1}"] for i, (o, d) in enumerate(zip(["1st", "2nd", "3rd", "4th"], seq + [look[ok]]))], "hl": [-1, 0, 1, 2, 3], "say": [f"Which way does the {name} point?"] + [f"It points |{d}|." for d in seq] + [f"Next it points |{look[ok]}|. That is card [{l}]. // It makes a {tn} turn each time. // Circle {l}."], "eq": ["Circle:", l]}},
             {"k": "turns", "job": "spin", "sh": name, "start": "up", "q": step // 90, "shown": 3, "next": 1, "also": f"Circle *{l}*."}], "the next picture",
             [f"The {name} points {', '.join(seq)}.", f"Each time it makes a {tn} turn. Next it points {look[ok]}.", f"Card {l} points {look[ok]}. Circle {l}."], [OWN, G(["row", *[["turn", a, step, dirs[(a + step) % 360]] for a in ang[-2:]], {"gap": 30}]), DONE], f"It makes the same turn each time: a {tn} turn.", ["Look at each turn.", "Turn it 1 more time.", f"Circle {l}."],
             "Picks the last picture again.", [f"Cut out a paper {name}.", f"Make a {tn} turn each time."], ["Draw the next picture.", "Find the same card."], "What changes each time?", "Act it out: point up with your arm. Make each turn with the class.")


# ------------------------------------------------------------ the 17 days: problems 1 to 4, then 5 to 8 in another order
CUT = lambda **k: circle_parts([90] * 4, **k)


def d20():
    H = "Recognize a half"
    return [parts(46), make10(8, 5), scount("sides", LSH, GEO["L6"], 6, [{"name": "hexagon", "regular": False}]),
            pick_part(H, "Which shape shows one half?", [strip([1, 2], (0,)), strip([1, 1], (1,)), strip([1, 1, 1], (0,))], 1, ["2 parts, not equal", "2 equal parts", "3 equal parts"], "the shape that shows one half", "One half is 1 of 2 equal parts.", "Picks A: the 2 parts are not equal.", "Are the parts equal?", 2, 1, ["Half means 2 equal parts.", "1 part is shaded."], "Choice of 2: look at A and B. Are the 2 parts the same size?"),
            pick_shape("Count sides on 2D shapes", "Which shape has 4 sides?", [TRI, HEX, SLANT], [3, 6, 4], 4, ["triangle", "hexagon", {"name": "trapezoid"}], "the shape with 4 sides"),
            shaded(H, "How much is shaded?", circle_parts([180, 180], shaded=(1,), r=80), 1, 2, "the fraction that is shaded", "Fewer: first count the parts. Then ask: are they the same size?"),
            part2(82), make10(6, 7)]


def d21():
    J = "Word problems: join and take away"; f, v = ["apples", "dates", "mangoes"], [12, 9, 5]; c2, v2 = ["cats", "dogs", "birds"], [8, 4, 6]
    return [count10("straws", 34), story(J, "8 birds are in a tree. 4 more birds come. How many birds are there now?", 12, 8, 4, "birds", "+", "There are 8 birds. 4 more come.", "Act it out: 8 students stand up. 4 more join them. Count on from 8."), sub10(12, 5),
            data("Tables", dtable(["Fruit", "Children"], [[a, b] for a, b in zip(f, v)], widths=[170, 170]), [TABLE("Children", f, v, "Fruit"), TALLY(f, v), PIC(f, v)], "How many children like apples?", "children", 12, ["Find the row for apples.", "Move across to the number: 12.", "12 children like apples."], short=["Find the word apples.", "Move across.", "12 children like apples."], wrong="Writes 9: reads the row for dates.", keep=[OWN, G(["tbl", [["Fruit", "Children"], *[[a, str(b)] for a, b in zip(f, v)]], {"hl": [[1, 0], [1, 1]]}]), E("[12] children", pic=G(["tbl", [["Fruit", "Children"], *[[a, str(b)] for a, b in zip(f, v)]], {"hl": [[1, 1]]}]))], goal="how many children like apples"),
            sub10(14, 8),
            data("Tables", dtable(["Pet", "Children"], [[a, b] for a, b in zip(c2, v2)], widths=[170, 170]), [BAR2("cats", 8, "dogs", 4), NL(0, 10, [4, 8, "+4"], step=1, marks=[4, 8]), CUBE(8, 4)], "How many more children like cats than dogs?", "children", 4, ["Read the table: cats 8, dogs 4.", "How many more, so subtract: 8 − 4.", "8 − 4 = 4. 4 more children like cats."], short=["Read the 2 numbers.", "8 − 4 = 4.", "4 more like cats."], wrong="Adds: 8 + 4 = 12.", ask="Do we put together or compare?", keep=[G(["tbl", [["Pet", "Children"], *[[a, str(b)] for a, b in zip(c2, v2)]], {"hl": [[1, 1], [2, 1]]}]), bars2("cats", 8, "dogs", 4), E("8 − 4 = [4]", pic=bars2("cats", 8, "dogs", 4))], goal="how many more children like cats", tier="Give the first step: cats are 8, dogs are 4. Build 2 towers and compare."),
            count10("stars", 52), story(J, "There are 14 grapes. Omar eats 6 grapes. How many grapes are left?", 14, 6, 8, "grapes", "−", "There are 14 grapes. 6 go away.", "Smaller: 6 grapes, Omar eats 2. Use counters. Then do 14.")]


def d22():
    V, M = "Count vertices on 2D shapes", "Measure length using objects"
    return [compare2(64, 46), family(6, 8), scount("vertices", KITE, GEO["kite"], 4, ["kite"]), measure(M, "pencil", 6, "clip"),
            pick_shape(V, "Which shape has 6 vertices?", [SQUARE, PENT_FAT, HEX], [4, 5, 6], 6, ["square", "pentagon", "hexagon"], "the shape with 6 vertices", "vertices"), measure(M, "straw", 8, "clip"),
            compare2(56, 59), family(4, 12)]


def d23():
    U = "Unit fractions"
    return [next2([106, 107, 108]), three(8, 5, 2, (8, 2)),
            pick_part(U, "Which bar shows 1/4?", [strip([1, 1], (0,), 200, 60), strip([1] * 4, (1, 2, 3), 200, 60), strip([1] * 4, (2,), 200, 60)], 2, ["1 of 2 parts", "3 of 4 parts", "1 of 4 parts"], "the bar that shows 1/4", "1/4 is 1 of 4 equal parts.", "Picks B: it has 4 parts, but 3 are shaded.", "How many parts are shaded?", 4, 1, ["Count the equal parts.", "We want 1 of 4."], "Fewer: find the bars with 4 parts first. Then look at the shaded parts."), longer(10, 6, "A", "B"),
            three(4, 3, 6, (4, 6)), next2([96, 97, 98]), longpick([6, 8, 5], ["crayon", "pencil", "ribbon"]), shaded(U, "How much is shaded?", square4((3,), 150), 1, 4, "the fraction that is shaded", "Partly done: write 4 for all the equal parts. Students count the shaded parts.")]


def d24():
    Q = "Word problems: put together and take apart"; c, v = ["cats", "dogs", "birds"], [12, 7, 9]
    return [pvchart(42), story(Q, "There are 6 red cars and 7 blue cars. How many cars are there in all?", 13, 6, 7, "cars", "+", "The 2 parts are 6 red cars and 7 blue cars.", "Fewer: use cubes. Make 6 red and 7 blue. Push them together and count on."), next10(28, 5), tal(14),
            next10(46, 7), data("Make tally charts", dtable(["Pet", "Tally"], [[a, ("t", b)] for a, b in zip(c, v)], widths=[150, 270]), [TALLY(c, v), BAR2("cats", 12, "dogs", 7), NL(0, 20, [7, 12, "+5"], step=1, marks=[7, 12])], "How many more children like cats than dogs?", "children", 5, ["Count the tally marks: cats 12, dogs 7.", "How many more, so subtract: 12 − 7.", "12 − 7 = 5. 5 more children like cats."], short=["Count the 2 rows.", "12 − 7 = 5.", "5 more like cats."], wrong="Adds: 12 + 7 = 19.", ask="Do we put together or compare?", keep=[OWN, bars2("cats", 12, "dogs", 7), E("12 − 7 = [5]", pic=bars2("cats", 12, "dogs", 7))], goal="how many more children like cats", tier="Give the first step: write 12 and 7 next to the tally marks. Then compare."),
            story(Q, "There are 16 pets. 7 are cats. The rest are birds. How many are birds?", 16, 7, 9, "birds", "−", "The whole is 16 pets. One part is 7 cats.", "Give the first step: make a tower of 16 cubes. Break off 7 for the cats.", ask="Is 16 a part or the whole?"), pvchart(86)]


def d25():
    S = "Sort 2D shapes"
    return [tens_ones_n(54), miss20(8, 13), pick_shape(S, "Circle all the shapes with 4 sides.", [SQUARE, TRI, TRAP, PENT_FAT], [4, 3, 4, 5], 4, ["square", "triangle", "trapezoid", "pentagon"], "all the shapes with 4 sides"), oclock(4),
            oclock(8, True), pick_shape(S, "Circle all the shapes with 3 sides.", [HEX, [(0, 0), (0, 2), (2.4, 2)], [(0, 0), (2.4, 0), (1.2, 2)], KITE], [6, 3, 3, 4], 3, ["hexagon", "right triangle", "triangle", "kite"], "all the shapes with 3 sides"), tens_ones_n(36, True), miss20(4, 8, "−")]


def d26():
    U = "Equal and unequal parts"; c, v = ["tennis", "football", "running"], [6, 9, 4]; c2, v2 = ["cake", "fruit", "cookies"], [4, 8, 5]
    B = lambda c, v, p: [dict(CHART(c, v))] + p
    return [arrow10(60), next10(46), pick_part(U, "Which shape has equal parts?", [strip([1, 2, 1]), strip([1, 1, 1, 1]), strip([3, 2])], 1, ["not equal", "4 equal parts", "not equal"], "the shape with equal parts", "Equal parts are the same size.", "Picks C: 2 parts, but one is bigger.", "Are the parts the same size?", 4, 0, ["Look at the parts.", "Equal means the same size."], "Fewer: look at 1 shape. Are all the parts the same size? Say yes or no."),
            data("Block diagrams", blocks(c, v, cw=110), B(c, v, [PIC(c, v), TALLY(c, v)]), "How many children like tennis?", "children", 6, ["Find the word tennis.", "Count the blocks over it: 6.", "6 children like tennis."], short=["Find the word tennis.", "Count the blocks.", "6 children like tennis."], wrong="Writes 9: counts the blocks for football.", ask="Which blocks do we count?", keep=[OWN, G(["bar", [["tennis", [[1, "", "y"]] * 6]]]), E("[6] children", pic=G(["bar", [["tennis", [[1, "", "y"]] * 6]]]))], goal="how many children like tennis", tier="Point: put a finger on the word tennis. Move up and count each block."),
            next10(72), data("Block diagrams", blocks(c2, v2, cw=110), [BARPW("?", [4, 8]), NL(0, 20, [8, 12, "+4"], step=1, marks=[8]), TF(8, 4)], "How many children like cake or fruit?", "children", 12, ["Read the graph: cake 4, fruit 8.", "Put them together: 4 + 8.", "4 + 8 = 12. 12 children like cake or fruit."], short=["Read the 2 numbers.", "Put them together.", "4 + 8 is 12."], wrong="Writes 8: reads only fruit.", ask="Do we put together or compare?", keep=[OWN, G(["bar", [["", [[4, 4, "y"], [8, 8, "o"]]]], {"top": "?"}]), E("4 + 8 = [12]", pic=G(["bar", [["", [[4, 4, "y"], [8, 8, "o"]]]], {"top": "12"}]))], goal="how many children like cake or fruit", tier="Give the first step: cake is 4, fruit is 8. Count on from 8."),
            miss10(20), equal_n()]


def equal_n():
    return X("Equal and unequal parts", "How many equal parts are there?", circle_parts([90] * 4, r=85), fr("{B} equal parts"), "4 equal parts", [PART(4, 0), FB(4, 0), {"k": "fractioncircles", "den": 4, "shaded": 0}], "how many equal parts there are",
             ["Look: all the parts are the same size.", "Count around: 1, 2, 3, 4.", "There are 4 equal parts."], [OWN, G(["pie", [4, 4, "4 parts", "o"]]), E("[4] equal parts", pic=OWN)], "Equal parts are the same size.", ["The parts are the same size.", "Count each part once.", "There are 4 equal parts."], "Writes 2: counts the lines, not the parts.",
             ["Fold a paper circle 2 times. Open it.", "Count the parts."], ["Draw a circle. Draw 2 lines.", "Write a number in each part."], "Are the parts the same size?", "Point: put a counter on each part. Count the counters.")


def d27():
    Fc = "Count faces on 3D shapes"
    return [order3([62, 26, 60]), morefew("Sara has 8 dates. Rami has 12 dates. How many more dates does Rami have?", "Sara", 8, "Rami", 12, "dates"), tens("+", 40, 30), solid_n(Fc, "cube", "cube", "cube", "faces", 6, ["We see 3 faces: front, top and side.", "There are 3 more at the back: 3 + 3 = 6.", "3 + 3 = {r:6}", 3]),
            tens("−", 80, 50), order3([34, 28, 43], True), pick_solid(Fc, "Which shape has 0 flat faces?", ["cuboid", "sphere", "cylinder"], [1], ["6 flat faces", "no flat faces", "2 flat faces"], "the shape with no flat faces", "A ball is round all over.", "Picks C: it rolls, but it has 2 flat faces.", "Can it stand flat on the desk?", ["no flat faces", "flat faces"], ["Look for flat faces.", "A ball has no flat faces."], ([6, 0, 2],)),
            morefew("Noor has 6 pens. Ali has 5 more pens than Noor. How many pens does Ali have?", "Noor", 6, "Ali", 11, "pens", True)]


def d28():
    R = "Recognize a quarter"
    return [tenmore(26, 10), on10("+", 6, 3), shaded(R, "How much is shaded?", CUT(shaded=(2,), r=85), 1, 4, "the part that is shaded", "Partly done: write 4 for all the equal parts. Students count the shaded parts."), measure("Measure length with cubes", "crayon", 10, "cube"),
            pick_part(R, "Which shape is cut into fourths?", [strip([1, 1, 1]), square4(), strip([1, 2, 1, 2])], 1, ["3 equal parts", "4 equal parts", "4 parts, not equal"], "the shape cut into fourths", "Fourths are 4 equal parts.", "Picks C: 4 parts, but they are not equal.", "How many equal parts are fourths?", 4, 0, ["Count the parts.", "Fourths are 4 equal parts."], "Fewer: find the shapes with 4 parts first. Then check if they are equal."), tenmore(58, -10),
            measure("Measure length with cubes", "ribbon", 8, "cube", more=3, color="purple"), on10("+", 4, 3)]


def d29():
    I, c, v, c2, v2 = "Interpret picture graphs (1-1)", ["milk", "juice", "water"], [6, 3, 8], ["red", "blue", "green"], [4, 5, 7]
    S = "Sort 3D shapes"
    return [teen(12), pick_solid(S, "Circle the shapes with a curved surface.", ["cylinder", "cube", "cone"], [0, 2], ["it has a curved surface", "all flat", "it has a curved surface"], "the shapes with a curved surface", "A curved surface is round. It can roll.", "Circles only A: does not see that a cone is curved too.", "Which shapes have a round part?", ["curved", "all flat"], ["Look for a round part.", "Round parts are curved."]), cmp_sums("8 + 4", "10 + 3"),
            data(I, pictogram(c, v, head=("Drink", "Children")), [PIC(c, v), TALLY(c, v), CHART(c, v)], "How many children chose milk?", "children", 6, ["Each circle is 1 child.", "Find milk. Count the circles: 6.", "6 children chose milk."], short=["1 circle is 1 child.", "Count the circles for milk.", "6 children chose milk."], wrong="Writes 8: counts the row for water.", ask="Which row do we count?", keep=[OWN, G(["cu", [[6, "y"]], {"lab": "milk"}]), E("[6] children", pic=G(["cu", [[6, "y"]], {"lab": "milk"}]))], goal="how many children chose milk", tier="Point: put a finger on the word milk. Move across and count each circle."),
            cmp_sums("16 − 4", "10 + 2"), pick_solid(S, "Circle the shape that rolls.", ["cube", "cuboid", "sphere"], [2], ["all flat", "all flat", "round, it rolls"], "the shape that rolls", "A sphere is round.", "Circles B because it is long.", "Is it round or flat?", ["rolls", "does not roll"], ["Look at each shape.", "Flat or round?"]), between(12),
            data(I, pictogram(c2, v2, head=("Color", "Children")), [BARPW("?", [4, 5]), NL(0, 20, [5, 9, "+4"], step=1, marks=[5]), TF(5, 4)], "How many children chose red or blue?", "children", 9, ["Count the circles: red 4, blue 5.", "Put them together: 4 + 5.", "4 + 5 = 9. 9 children chose red or blue."], short=["Count red and blue.", "Put them together.", "4 + 5 is 9."], wrong="Counts all 3 rows: 16.", ask="Which 2 rows do we need?", keep=[OWN, G(["cu", [[4, "r"], [5, "b"]]]), E("4 + 5 = [9]", pic=G(["cu", [[4, "r"], [5, "b"]]]))], goal="how many children chose red or blue", tier="Fewer: cover the green row. Count the circles for red, then count on.")]


def d30():
    B, H = "Solve one-step word problems within 20 using bar models", "Find a half"
    return [ways(44, 30), story(B, "Hamad has 8 red beads and 9 blue beads. How many beads in all?", 17, 8, 9, "beads", "+", "The parts are 8 beads and 9 beads.", "Fewer: count on from 9. Put up 8 fingers, 1 at a time."), ones("+", 42, 5), halve(8, H),
            halve(18, H, "2 friends share 18 dates equally. How many dates does each friend get?", "dates"), ones("−", 68, 4), story(B, "There are 18 eggs. Mom uses 6 eggs. How many eggs are left?", 18, 6, 12, "eggs", "−", "The whole is 18 eggs. 6 are used.", "Smaller: 8 eggs, Mom uses 6. Then put in the ten."), ways(62, 40)]


def d31():
    C = "Compose and recompose shapes"
    def made(prompt, pc, n, thing_, w, wrong, own, tool, hands): return X(C, prompt, pc, fr("{B} " + thing_), f"{n} {thing_}", [WALK([["Look at the lines", f"small {thing_}"], [f"Count the {thing_}", f"{n}"]], f"{n} {thing_}", "Which small shapes do we see?"), CNT(n), NL(0, 10, [0, n, f"+{n}"], step=1)], f"how many {thing_} make the shape", ["Look at the lines inside the shape.", f"Count the {thing_}: {', '.join(str(i) for i in range(1, n + 1))}.", f"{n} {thing_} make the {w}."], [OWN, own, E(f"[{n}] {thing_}", pic=OWN)], "Small shapes can make a big shape.", ["Look at the lines inside.", f"Count the {thing_}.", f"{n} {thing_} make the {w}."], wrong, hands, ["Draw the big shape.", "Write a number in each small shape."], "Which small shapes do you see?", "Point: put a counter on each small shape. Count the counters.")
    return [arrow1(46), made("How many triangles make this hexagon?", hexa(), 6, "triangles", "hexagon", "Writes 1: counts only the big shape.", G(["cu", [[6, "g"]], {"lab": "6 triangles"}]), {"k": "patternblocks", "set": "blocks", "pieces": ["triangle"] * 6, "outline": "hexagon"}, ["Put 6 green pattern blocks together.", "Count the triangles."]), bond(6), order_len([6, 4, 9]),
            bond(2), order_len([8, 10, 5], True), made("How many squares make this shape?", squares([(0, 0), (0, 1), (0, 2), (1, 2)]), 4, "squares", "shape", "Writes 3: counts only the tall part.", G(["cu", [[4, "b"]], {"lab": "4 squares"}]), {"k": "patternblocks", "pieces": ["square"] * 4}, ["Put square tiles together to make the shape.", "Count the tiles."]), arrow1(84)]


def d32():
    return [skip([20, 25, 30], 5), related("+", 2, 6), group_part("Find a quarter", 4, 16, "What is one fourth of 16?", "", "Smaller: find one fourth of 4 first. Then use 8 counters."), minutes("How many minutes are in half an hour?", 2, True),
            related("−", 8, 2), minutes("How many minutes are in 1 hour?", 4, False), skip([12, 14, 16], 2), group_part("Find a quarter", 4, 8, "4 friends share 8 dates equally. How many dates does each friend get?", "dates", "Act it out: 4 students hold out a plate. Give 1 date to each. Go around again.")]


def d33():
    R, D = "Recognize 2D and 3D shapes", "Draw picture graphs (1-1)"
    both = lambda *q: pad(labeled(list(q), gap=50), b=8)
    def flat(prompt, items, ok, facts, goal, why, wrong, ask, group, say, tl):
        p = pick_solid(R, prompt, ["cube", "cube", "cube"], [ok], facts, goal, why, wrong, ask, group, say, tl); a = "ABC"[ok]; p["svg"] = both(*items); return p
    c, v, c2, v2 = ["red", "blue"], [4, 6], ["cats", "birds"], [10, 7]
    def draw(c, v, n, head, prompt, steps, short, a, wrong, keep, tools, tier): return data(D, pictogram(c, [v[0], n], head=head, given=v, key=f"1 {'vote' if n == 0 else 'child'}"), tools, prompt, "circles", a, steps, short=short, wrong=wrong, ask="How much is 1 circle?", keep=keep, goal="how many circles to draw", tier=tier)
    return [expand(74), flat("Circle the cone.", [solid("cylinder", 125), solid("cone", 125), pic(TRI, 115, write=False)], 1, ["2 circle faces", "1 circle face and a point", "a flat shape"], "the cone", "A cone has 1 circle face and a point.", "Picks C: a triangle is flat.", "Is it flat or solid?", ["cone", "not a cone"], ["A cone has a point.", "It has 1 circle face."], ["cylinder", "cone"]), balance(8, 6, 10),
            draw(c, v, 0, ("Color", "Votes"), "How many circles do we draw for blue?", ["1 circle is 1 vote.", "Find blue. It has 6 votes.", "Draw 6 circles for blue."], ["1 circle is 1 vote.", "Blue has 6 votes.", "Draw 6 circles."], 6, "Draws 4: copies the row for red.", [OWN, G(["tbl", [["Color", "Number"], ["red", "4"], ["blue", "6"]], {"hl": [[2, 1]]}]), G(["cu", [[6, "y"]], {"lab": "blue: 6"}])], [NL(0, 10, [0, 6, "+6"], step=1), WALK([["red", "4"], ["blue", "6"]], "6 circles", "1 circle is 1 vote.", ("Color", "Votes")), CNT(6)], "Point: put a finger on blue. Read the number. Then draw 1 circle at a time."),
            balance(12, 5, 7, True), draw(c2, v2, 4, ("Pet", "Children"), "How many more circles do we draw for birds?", ["Birds need 7 circles. There are 4 now.", "Count on from 4 to 7: 5, 6, 7.", "4 + 3 = 7. Draw 3 more circles."], ["Birds need 7.", "There are 4 now.", "Draw 3 more circles."], 3, "Draws 7 more: does not count the 4 circles.", [OWN, G(["cu", [[4, "y"], [3, "e"]]]), E("4 + [3] = 7", pic=G(["cu", [[4, "y"], [3, "b"]]]))], [PW(7, [4, "?"]), NL(0, 10, [4, 7, "+3"], step=1, marks=[4, 7]), BARPW(7, [4, "?"])], "Give the first step: count the 4 circles. Then count on to 7."),
            flat("Circle the 2D shape.", [solid("sphere", 115), solid("cube", 115), pic(TRI, 110, write=False)], 2, ["solid, like a ball", "solid, like a box", "flat"], "the flat shape", "We can draw a flat shape on paper.", "Picks A: a sphere is round, but it is solid.", "Can we pick it up like a ball or a box?", ["flat", "solid"], ["Flat or solid?", "A triangle is flat."], ["sphere", "cube"]), expand(68, True)]


def d34():
    T3 = "Recognize three quarters"
    def color3():
        return X(T3, "Color 3/4 of the square. How many parts do you color?", square4((), 150), fr("{B} parts"), "3 parts", [FB(4, 3), PART(4, 3), {"k": "fractioncircles", "den": 4, "shaded": 3}], "how many parts to color", ["The square has 4 equal parts.", "The top number of 3/4 tells how many parts to color.", "Color 3 parts."], [OWN, G(["fr", [[0, 4, ""]]]), G(["fr", [[3, 4, "3/4"]]])], "The top number is the parts we color.", ["There are 4 equal parts.", "The top number is 3.", "Color 3 parts."], "Colors 4 parts: that is the whole square.",
                 ["Fold a paper square 2 times. Open it.", "Color 3 of the 4 parts."], ["Draw a square with 4 equal parts.", "Color 1, 2, 3 parts."], "What does the top number tell us?", "Fewer: color 1 part first. That is 1/4. Then color 2 more parts.")
    return [more_group(24, 31), bond(40, 100), shaded(T3, "How much is shaded?", CUT(shaded=(0, 1, 2), r=85), 3, 4, "the fraction that is shaded", "Partly done: write 4 for all the equal parts. Students count the shaded parts."), hours("left"),
            bond(80, 100), color3(), hours("two"), compare2(32, 29, True)]


def d35():
    return [in_words(42), on10("−", 10, 3), turn_next("arrow", [0, 90, 180], [90, 270, 0], 1, 90, "arrow"), string3("A", 8, 6, 4),
            turn_next("house", [0, 180, 0], [90, 0, 180], 2, 180, "house"), string3("A", 10, 8, 6, False), which_word(40, ["four", "fourteen", "forty"]), on10("−", 8, 2)]


def d36():
    Vv = "Count vertices on 3D shapes"
    return [threes(8), double(6), whole_of(2, 6), solid_n(Vv, "cuboid", "cuboid", "box", "vertices", 8, ["Count the top: 4 vertices.", "Count the bottom: 4 more. 4 + 4 = 8.", "4 + 4 = {r:8}", 7]),
            halve(14), pick_solid(Vv, "Which shape has 0 vertices?", ["pyramid", "cube", "cylinder"], [2], ["5 vertices", "8 vertices", "no vertices"], "the shape with no vertices", "A cylinder has no corners.", "Picks A: it has only 1 point at the top, but 4 more at the bottom.", "What is a vertex?", ["no vertices", "has vertices"], ["A vertex is a corner.", "Look for corners."], ([5, 8, 0],)), skip([12, 15, 18], 3), whole_of(4, 2)]


CC = {20: "1.NBT.B.2, 1.OA.C.6, 1.G.A.1, 1.G.A.3", 21: "1.NBT.B.2, 1.OA.A.1, 1.OA.C.6, 1.MD.C.4", 22: "1.NBT.B.3, 1.OA.C.6, 1.G.A.1, 1.MD.A.2", 23: "1.NBT.A.1, 1.OA.A.2, 1.G.A.3, 1.MD.A.1", 24: "1.NBT.B.2, 1.OA.A.1, 1.NBT.C.4, 1.MD.C.4", 25: "1.NBT.B.2, 1.OA.D.8, 1.G.A.1, 1.MD.B.3",
      26: "1.NBT.A.1, 1.NBT.C.4, 1.G.A.3, 1.MD.C.4", 27: "1.NBT.B.3, 1.OA.A.1, 1.NBT.C.4, 1.G.A.1", 28: "1.NBT.C.5, 1.OA.C.5, 1.G.A.3, 1.MD.A.2", 29: "1.NBT.B.2, 1.OA.D.7, 1.MD.C.4, 1.G.A.1", 30: "1.NBT.B.2, 1.OA.A.1, 1.NBT.C.4, 1.G.A.3", 31: "1.NBT.A.1, 1.OA.C.6, 1.G.A.2, 1.MD.A.1",
      32: "1.NBT.A.1, 1.NBT.C.4, 1.G.A.3, 1.MD.B.3", 33: "1.NBT.B.2, 1.OA.D.7, 1.G.A.1, 1.MD.C.4", 34: "1.NBT.B.3, 1.NBT.C.4, 1.G.A.3, 1.MD.B.3", 35: "1.NBT.A.1, 1.OA.C.5, 1.G.A.1, 1.MD.A.1", 36: "1.NBT.A.1, 1.OA.C.6, 1.G.A.3, 1.G.A.1"}


def make(n): return day(n, "Grade 1", globals()[f"d{n}"](), CC[n], tools=("tenframe", "numberline", "bundles", "barmodel"))
