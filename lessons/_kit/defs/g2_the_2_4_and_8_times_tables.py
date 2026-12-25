"""Grade 2 · The 2, 4 and 8 times-tables (G2 W32).
Sources: WRM Year 3 Autumn Block 3 (Multiplication and division) Step 15 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). A connecting step: the 4s are double the 2s and the 8s are
double the 4s (2 × 3 = 6, 4 × 3 = 12, 8 × 3 = 24), so × 8 = × 2 × 2 × 2 and ÷ 8 = halve 3 times. Every multiple of 8
is also a multiple of 4 and of 2. Pictures: arrays that double, a × 2 / × 4 / × 8 table. Simplified for Grade 2
(SPED / ELL). Test formats practised: 4-option multiple choice, "circle all", True / False, missing numbers, a 2-step
word problem with its own working grid, "Explain". Year build yb64."""
import svg
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, table,
                        coins_svg, MC_T, ARR_T, EQG_T, BAR_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
DBL = lambda c: svg.side_by_side(arr(2, c, r=15, gap=10), arr(4, c, r=15, gap=10, col="#2f6fd1"), gap=50)
TAB = lambda n, a2, a4, a8: table([f"{n} × 2", f"{n} × 4", f"{n} × 8"], [[a2, a4, a8]], cw=[170, 170, 170])

WARM4 = [
    calc("3 × 5 =", "15", "Multiply", "fluency"),
    calc("30 ÷ 10 =", "3", "Divide by 10", "last week"),
    Wm(wq("Count the right angles in a square.", None, "{B} right angles"), "4", "A square has ___ right angles.", "Shape", "last month"),
    Wm(wq("Find the total.", coins_svg([25, 25, 10, 5], grade="Grade 2"), "{B} dh"), "65 dh", "Find the total: 25, 25, 10 and 5 dh.", "Money", "last term"),
]

L = dict(
    id="G2_The_2_4_and_8_times_tables", warm_h=30, check_h=46,
    tools=["multchart", "array", "hundred", "equalgroups"],
    grade="Grade 2",
    title="The 2, 4 and 8 times-tables",
    ican="I can use doubling to link the 2, 4 and 8 times-tables.",
    ccss="3.OA.B.5, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 15",
    prereq=[
        calc("5 × 2 =", "10", "Multiply", "check"),
        calc("6 + 6 =", "12", "Double", "check"),
        calc("3 × 4 =", "12", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("double", "2 times as many: double 6 is 12"), ("halve", "split into 2 equal parts: half of 12 is 6"),
               ("multiple", "a number in a times-table: 8, 16, 24 are multiples of 8")],
        svg=TAB(3, "6", "12", "24"),
        rule="The 4s are double the 2s. The 8s are double the 4s.",
        stem="___ × 2 = ___, so ___ × 4 = ___ and ___ × 8 = ___.",
    ),
    ido=[
        dict(prompt="2 rows of 3, then 4 rows of 3. Find the facts.", svg=DBL(3), work=fr(SP.join(["2 × 3 = {B}", "4 × 3 = {B}", "8 × 3 = {B}"])),
             a="6; 12; 24", notes="2 rows of 3 is 6. Double the rows: 4 rows of 3 is 12. Double again: 8 rows of 3 is 24."),
        dict(prompt="Use 7 × 2 = 14. Double, then double again.", work=fr(SP.join(["7 × 4 = {B}", "7 × 8 = {B}"])), a="28; 56",
             notes="7 × 2 = 14. Double 14 is 28, so 7 × 4 = 28. Double 28 is 56, so 7 × 8 = 56."),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=TAB(5, "10", "?", "?"), work=fr(SP.join(["5 × 4 = {B}", "5 × 8 = {B}"])), a="20; 40"),
        dict(prompt="Find 48 ÷ 8. Halve 3 times.", work=fr(SP.join(["48 ÷ 2 = {B}", "{B} ÷ 2 = {B}", "{B} ÷ 2 = {B}"])), a="24; 12; 6. 48 ÷ 8 = 6."),
        dict(prompt="Circle all the multiples of 8.", work=mc(["16", "20", "32", "36"]), a="a) 16 and c) 32"),
    ],
    youdo=[
        dict(stars=1, prompt="Use 4 × 2 = 8. Double.", work=fr(SP.join(["4 × 4 = {B}", "4 × 8 = {B}"])), a="16; 32"),
        dict(stars=1, prompt="Find the answers.", work=frs("6 × 4 = {B}", "9 × 8 = {B}"), a="24; 72"),
        dict(stars=1, prompt="Complete the table.", svg=TAB(10, "20", "?", "?"), work=fr(SP.join(["10 × 4 = {B}", "10 × 8 = {B}"])), a="40; 80"),
        dict(stars=2, prompt="Which fact is double 6 × 4? Circle.", work=mc(["6 × 2", "6 × 8", "12 × 8", "6 × 6"]), a="b) 6 × 8"),
        dict(stars=2, prompt="Write the missing numbers.", work=frs("{B} × 8 = 40", "8 × {B} = 64"), a="5; 8"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("3 × 8 = 24", "7 × 4 = 24", "10 × 8 = 80"), a="True, False (28), True"),
        dict(stars=3, prompt="Stickers come in packs of 8. Sara buys 6 packs. She uses 20 stickers. How many stickers are left?",
             work=frs("6 × 8 = {B}", "{B} − 20 = {B} stickers"), a="48; 48 − 20 = 28 stickers", multistep=True),
        dict(stars=3, prompt="Nasser says: “8 × 6 = 46.” Explain why Nasser is wrong. Use 4 × 6.", work=fr(SP.join(["4 × 6 = {B}", "8 × 6 = {B}"])),
             a="24; double 24 is 48, so 8 × 6 = 48, not 46.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 6 × 2 = 12.", work=fr(SP.join(["6 × 4 = {B}", "6 × 8 = {B}"])), a="24; 48"),
        dict(wide=True, prompt="Find 5 × 8. Double 3 times.", work=fr(SP.join(["5 × 2 = {B}", "5 × 4 = {B}", "5 × 8 = {B}"])), a="10; 20; 40"),
    ],
)
L["student_intro"] = "In this lesson we will link the 2, 4 and 8 times-tables. We double to find new facts."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, a paper square for box 3 and coins for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 15 · The 2, 4 and 8 times-tables"
L["guide"] = guide(
    one="The 4s are double the 2s and the 8s are double the 4s, so the 3 tables are linked by doubling: “Double ___ is ___.” “___ × 8 = ___ × 2 × 2 × 2.”",
    dnm="double the ANSWER, keep the other number: 4 × 3 is double 2 × 3 (not double 4). ÷ 8 is halve 3 times.",
    model="An array that doubles (2 rows, then 4 rows, then 8 rows of the same number) and a × 2 / × 4 / × 8 table.",
    avoid="Teaching the 8s alone (the point is the link); doubling only twice for × 8; halving only twice for ÷ 8.",
    strands=["multiply (fluency)", "divide by 10 (last week)", "right angles (last month)", "money (last term)"],
    checks=["5 × 2 = 10.", "Double 6 = 12.", "3 × 4 = 12."],
    gate="if doubling numbers to 20 is not secure, practice doubles with cubes first (instructional assistant pre-teach).",
    vocab=[("double", "2 times as many"), ("halve", "split into 2 equal parts"), ("multiple", "a number in a times-table")],
    words=["“Double ___ is ___.”", "“How many times did we double?”", "“× 8 is double, double, double.”"],
    routine="Find the × 2 fact, double for × 4, double again for × 8, check on the chart.",
    route=["2 × 3 = 6, 4 × 3 = 12, 8 × 3 = 24 with arrays.", "7 × 2 = 14, double 28, double 56.", "5 in a × 2 / × 4 / × 8 table.",
           "÷ 8: halve 3 times (48, 24, 12, 6).", "Multiples of 8 are also multiples of 4 and 2."],
    ido_watch=["<b>Doubles the 3 (6 × 3):</b> “Double the rows, keep 3 in each row.”", "<b>Doubles only twice for × 8:</b> “× 8 is double 3 times.”"],
    talk="Partner A says the × 2 fact, partner B doubles it for × 4, partner A doubles again for × 8.",
    wedo_watch=["<b>Halves only twice (12):</b> “÷ 8: halve 3 times.”", "<b>Circles 20 or 36:</b> “Count in 8s: 8, 16, 24, 32.”"],
    stuck="Build the array with cubes: copy the rows to double. Give a multiplication chart (read down the columns).",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts and cubes on the tables.",
    skip="Protect: doubling for × 4 and × 8 (★). Leave the word problem and Explain until doubling is secure.",
    exits=["24 and 48. Shows: doubles a known fact.", "10, 20, 40. Shows: × 8 is double 3 times."],
    show="Show 3 × 2 = 6. “Use doubling. What is 3 × 4? What is 3 × 8? How do you know?”",
    stems="“Double ___ is ___.” “___ × 4 is double ___ × 2.” “___ × 8 is double ___ × 4.”",
    support="Cubes, an array mat, a multiplication chart, a hundred square to shade multiples.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: double, halve, multiple.",
                      point="4 groups is 2 groups and 2 more groups, so 4 × 3 is double 2 × 3. 8 groups is double 4 groups.",
                      ell="Show 2 hands: “double”. Students echo “Double 6 is 12.”",
                      student="“2 × 3 = 6, so 4 × 3 = 12 and 8 × 3 = 24.” Rehearse: choral, partner, on your own.",
                      tier2="Build 2 rows of 3 cubes; copy them to make 4 rows; copy again to make 8 rows.",
                      watch="Students who double both numbers. Response: “Double the rows only.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "5 × 2 = 10.", ["Count in 2s: 2, 4, 6, 8, 10."], "Frame: “5 × 2 = ___.”", "Count on fingers in 2s.",
          "Writing 7. Response: “5 groups of 2.”", tools=[MC_T(2)]),
        N("In this problem we double 6.", "Double 6 is 6 + 6 = 12.", ["6 + 6.", "Write 12."], "Frame: “Double 6 is ___.”", "6 cubes and 6 more.",
          "Writing 8 (adds 2). Response: “Double means 2 times as many.”", stuck="Gate: if doubles are not secure, practice doubles with cubes first.",
          tools=[EQG_T(2, 6)]),
        N("In this problem we recall a fact.", "3 × 4 = 12.", ["Count in 4s: 4, 8, 12."], "Frame: “3 × 4 = ___.”", "Use the multiplication chart.",
          "Writing 7. Response: “3 groups of 4.”", tools=[MC_T(4)]),
    ],
    "ido": [
        N("In this problem we double an array.", "2 rows of 3 is 6. 4 rows is 2 rows and 2 more rows, so double: 12. 8 rows is double 4 rows: 24.",
          ["2 × 3 = 6.", "Double the rows: 4 × 3 = 12.", "Double again: 8 × 3 = 24."], "Point to the 2 rows, then the 4 rows.",
          "Cubes: build 2 rows, copy them.", "Writing 4 × 3 = 7. Response: “Double 6 is 12.”", say="“Double ___ is ___.”", tools=[ARR_T(4, 3)]),
        N("In this problem we use 7 × 2 = 14.", "7 × 4 is double 7 × 2: 28. 7 × 8 is double 7 × 4: 56.", ["7 × 2 = 14.", "Double 14 = 28.", "Double 28 = 56."],
          "Frame: “Double ___ is ___.”", "Break apart to double: 20 + 8, double each part.", "Doubling 7 instead of 14. Response: “Double the answer.”",
          student="“7 × 8 is double, double, double.”", tools=[MC_T(8)]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "5 × 2 = 10; double: 20; double: 40.", ["5 × 2 = 10.", "Double: 5 × 4 = 20.", "Double: 5 × 8 = 40."],
          "Partners say “Double ___ is ___.”", "Cubes in 5s.", "Writing 5 × 8 = 30. Response: “Double 20.”", tools=[MC_T(4)]),
        N("In this problem we divide by 8.", "÷ 8 is halve 3 times: 48, 24, 12, 6.", ["Halve 48: 24.", "Halve 24: 12.", "Halve 12: 6."],
          "Frame: “Half of ___ is ___.”", "48 cubes: split, split, split.", "Halving only twice (12). Response: “÷ 8: halve 3 times.”",
          tools=[BAR_T(48, 8, 6)]),
        N("In this problem we find multiples of 8.", "Count in 8s: 8, 16, 24, 32, 40. 16 and 32 are multiples of 8.", ["Count in 8s.", "Circle 16 and 32."],
          "Frame: “___ is a multiple of 8.”", "Shade 8s on a hundred square.", "Circling 20 (a multiple of 4). Response: “Is 20 in the 8s?”",
          tools=[{"k": "hundred", "multiples": 8}]),
    ],
    "youdo": [
        N("In this problem we double 4 × 2 = 8.", "Double 8 is 16; double 16 is 32.", ["Double 8.", "Double 16."], "Frame: “Double ___ is ___.”",
          "Cubes.", "Writing 4 × 8 = 24. Response: “Double 16.”", tell="“Double the answer.”", tools=[MC_T(4)]),
        N("In this problem we multiply.", "6 × 2 = 12, double: 24. 9 × 2 = 18, double 36, double 72.", ["Find × 2.", "Double.", "Double again for × 8."],
          "Frame: “___ × 4 = ___.”", "Multiplication chart.", "Writing 9 × 8 = 64. Response: “Double 36.”", tell="“Start with × 2.”", tools=[MC_T(8)]),
        N("In this problem we complete a table.", "10 × 2 = 20; 40; 80.", ["Double 20.", "Double 40."], "Frame: “Double ___ is ___.”", "Tens rods.",
          "Writing 60. Response: “Double 40.”", tell="“Double each time.”", tools=[MC_T(8)]),
        N("In this problem we choose a double.", "8 groups is double 4 groups, so 6 × 8 is double 6 × 4.", ["Keep the 6.", "Double the 4: 8.", "Circle b)."],
          "Frame: “6 × 8 is double 6 × 4.”", "Arrays: 6 rows of 4, 6 rows of 8.", "Circling 12 × 8. Response: “Double only 1 number.”", tell="“Double 1 number.”",
          tools=[ARR_T(6, 8)]),
        N("In this problem we find missing numbers.", "5 × 8 = 40; 8 × 8 = 64.", ["Count in 8s to 40.", "Count in 8s to 64."], "Frame: “___ × 8 = 40.”",
          "Multiplication chart, column 8.", "Writing 32 (40 − 8). Response: “How many 8s make 40?”", tell="“Count in 8s.”", tools=[MC_T(8)]),
        N("In this problem we check 3 facts.", "3 × 8 = 24 (True); 7 × 4 = 28 (False); 10 × 8 = 80 (True).", ["Check each fact.", "Circle."],
          "Frame: “This is false because ___.”", "Multiplication chart.", "Circling True for 7 × 4 = 24. Response: “Double 14.”", tell="“Check each line.”",
          tools=[MC_T(4)]),
        N("In this problem we use stickers.", "6 × 8 = 48 stickers; 48 − 20 = 28 left.", ["6 × 8 = 48.", "48 − 20 = 28.", "Write 28 stickers."],
          "Pre-teach “packs”, “left”. Frame: “___ stickers are left.”", "A bar model: 6 parts of 8.", "Stopping at 48. Response: “She used some.”",
          tell="“2 steps: multiply, then subtract.”", reveals="Uses × 8 in a 2-step story. Skip if overloaded.", tools=[EQG_T(6, 8)]),
        N("In this problem we explain Nasser's mistake.", "4 × 6 = 24; double 24 is 48, so 8 × 6 = 48. 46 is not double 24.",
          ["4 × 6 = 24.", "Double 24 = 48.", "Write why."], "Frame: “8 × 6 is double ___, so it is ___.”", "Arrays.",
          "Agreeing with Nasser. Response: “Is 46 double 24?”", tell="“Use doubling to check.”", reveals="Checks with doubling. Skip if overloaded.", tools=[MC_T(8)]),
    ],
    "exit": [
        N("In this problem we double 6 × 2 = 12.", "24, then 48.", ["Double, double."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 36. Note it.", reveals="Doubles a known fact."),
        N("In this problem we find 5 × 8.", "10, 20, 40.", ["Double 3 times."], "Read the question aloud.", "Read aloud.",
          "Writing 30. Note it.", reveals="× 8 is double 3 times."),
    ],
})

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _dbl(n, upto=8):
    """support card: n × 2, double for n × 4, double again for n × 8"""
    steps = [f"Build 2 rows of {n} cubes: {2 * n}.", f"Copy the 2 rows: 4 rows of {n} = {4 * n}."]
    if upto == 8: steps.append(f"Copy all 4 rows: 8 rows of {n} = {8 * n}.")
    return _S(steps, [f"Draw 2 rows of {n} dots. Draw the same again under them.", "Each copy doubles the rows: the answer doubles too."],
              f"“4 rows is 2 rows and 2 more rows, so {n} × 4 is double {n} × 2.”", ARR_T(upto, n), {"k": "multchart", "col": upto, "row": n})


def _half3(n):
    return _S([f"Count out {n} cubes. Split them into 2 equal piles: {n // 2}.", f"Split 1 pile again: {n // 4}. Split again: {n // 8}."],
              [f"Draw a bar of {n}. Split it in 2, then 4, then 8 equal parts.", f"Each part is {n // 8}."], "“÷ 8 is halve 3 times, because 8 = 2 × 2 × 2.”", BAR_T(n, 8, n // 8))


_sup(L, {
    "prereq": [_S(["Make 5 pairs of cubes.", "Count in 2s."], ["Draw 5 groups of 2 dots."], "“5 groups of 2 is 10.”", EQG_T(5, 2)),
               _S(["Make 6 cubes. Make 6 more.", "Count them all."], ["Draw 2 rows of 6 dots."], "“Double 6 is 6 and 6 more: 12.”", EQG_T(2, 6)),
               _S(["Make 3 groups of 4 cubes.", "Count in 4s."], ["Draw 3 rows of 4 dots."], "“3 groups of 4 is 12.”", ARR_T(3, 4))],
    "ido": [_dbl(3), _dbl(7)],
    "wedo": [_dbl(5), _half3(48),
             _S(["Make towers of 8 cubes. Count in 8s: 8, 16, 24, 32, 40.", "Is 16 a tower total? 20? 32? 36?"], ["Shade the 8s on a 100 square.", "Circle the shaded numbers."],
                "“A multiple of 8 is a number we say when we count in 8s.”", {"k": "hundred", "multiples": 8, "window": [1, 40]})],
    "youdo": [_dbl(4), _S(["6 × 4: build 2 rows of 6, copy: 24.", "9 × 8: build 2 rows of 9 (18), copy (36), copy again (72)."], ["Draw the arrays, doubling each time."],
                          "“Start with × 2, then double.”", ARR_T(4, 6), ARR_T(8, 9)),
              _dbl(10), _S(["Build 6 rows of 4 cubes.", "Copy every row: 6 rows of 8. That is double."], ["Draw 6 × 4 and 6 × 8 arrays side by side."], "“Double 1 number only: 4 becomes 8.”",
                           ARR_T(6, 4), ARR_T(6, 8)),
              _S(["Make towers of 8 until you have 40 cubes: count the towers.", "Make 8 towers of 8: count all the cubes."], ["Count in 8s on a number line to 40, then to 64."],
                 "“How many 8s make 40? Count the jumps.”", {"k": "numberline", "from": 0, "to": 64, "step": 8, "labels": "all"}, MC_T(8)),
              _S(["Build 3 × 8, 7 × 4 and 10 × 8 with cubes or use the arrays.", "Count each one. Does it match?"], ["Draw 7 × 4 as double 7 × 2: 14, 28."], "“Check each fact before you circle.”",
                 ARR_T(3, 8), ARR_T(7, 4), ARR_T(10, 8)),
              _S(["Make 6 packs of 8 cubes: 48.", "Take away 20 cubes (2 tens). Count what is left: 28."], ["Draw a bar of 6 parts of 8 = 48.", "Draw 20 taken away. 28 left."],
                 "“First find all the stickers. Then take away the ones she used.”", EQG_T(6, 8), {"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [20, "?"], "answer": 28}),
              _S(["Build 4 rows of 6: 24.", "Copy the 4 rows: 8 rows of 6 = 48."], ["Draw 4 × 6 and copy it.", "Double 24: 20 + 20 and 4 + 4 = 48."], "“8 × 6 is double 4 × 6. Double 24 is 48, not 46.”",
                 ARR_T(4, 6), ARR_T(8, 6))],
    "exit": [_dbl(6), _dbl(5)],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 5.", steps=["3 × 5 is 3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
       point="Multiplying counts equal groups: 3 fives make 15.", ell="Frame: “3 groups of 5 is ___.”", tier2="Count in 5s on a hand.",
       watch="Writing 8 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}],
       support=_S(["Make 3 towers of 5 cubes.", "Count in 5s."], ["Draw 3 rows of 5 dots."], "“3 groups of 5 is 15.”", EQG_T(3, 5))),
    gd(intro="We divide by 10.", steps=["30 is 3 tens.", "How many 10s in 30? 3.", "Write 3."],
       point="Dividing by 10 asks how many tens fit: 30 is 3 tens.", ell="Frame: “There are ___ tens in 30.”", tier2="Use 3 rods.",
       watch="Writing 20 (subtracted). Response: “How many groups of 10?”", tools=[{"k": "equalgroups", "groups": 3, "each": 10, "total": 30}],
       support=_S(["Count out 30 cubes. Make towers of 10.", "Count the towers: 3."], ["Draw 30 as 3 sticks of 10."], "“30 makes 3 groups of 10.”", {"k": "bundles", "tens": 3, "ones": 0})),
    gd(intro="We count right angles.", steps=["Touch each corner of the square.", "Each corner is a square corner.", "4 right angles."],
       point="A square has 4 square corners, and each square corner is a right angle.", ell="Frame: “A square has ___ right angles.”", tier2="Test the corners with a paper checker.",
       watch="Writing 2. Response: “Test every corner.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["angles"]}],
       support=_S(["Hold a square card.", "Test each corner with a folded paper checker. Count: 4."], ["Draw a square. Mark each corner with the square symbol."], "“4 square corners: 4 right angles.”",
                  {"k": "shapes2d", "shape": "square", "show": ["angles"]})),
    gd(intro="We count coins.", steps=["25, 50.", "60.", "65."],
       point="We add the value of each coin, biggest first.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin and say the total so far.",
       watch="Writing 4 (counted coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 25, 10, 5]}],
       support=_S(["Lay out the coins, biggest first.", "Count on: 25, 50, 60, 65."], ["Draw a number line. Jump +25, +25, +10, +5."], "“We count the value: 65 dh.”",
                  {"k": "numberline", "from": 0, "to": 65, "step": 5, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]})),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Times tables are Grade 3 (3.OA.B.5, 3.OA.C.7)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 10 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'total': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['angles']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['55 dh', '65 dh', '75 dh'], answer='65 dh', correct_when='Points to or taps 65 dh: 65 dh', tool={'k': 'coins', 'coins': [25, 25, 10, 5]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 × 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'multchart', 'col': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'multchart', 'col': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 3 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6; 12; 24', tool={'k': 'array', 'rows': 4, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 8 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 28; 56', tool={'k': 'multchart', 'col': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20; 40', tool={'k': 'multchart', 'col': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 ÷ 2 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24; 12; 6. 48 ÷ 8 = 6.', tool={'k': 'barmodel', 'mode': 'share', 'total': 48, 'groups': 8, 'each': 6}),
        dict(mode='point', prompt='Point to all the multiples of 8.', correct_when='Points to a) 16 and c) 32', tool={'k': 'hundred', 'multiples': 8}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 8 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 16; 32', tool={'k': 'multchart', 'col': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 4 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24; 72', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 4 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40; 80', tool={'k': 'multchart', 'col': 8}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['6 × 2', '6 × 8', '12 × 8', '6 × 6'], answer='6 × 8', correct_when='Points to or taps 6 × 8: b) 6 × 8', tool={'k': 'array', 'rows': 6, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 and ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 5; 8', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True, False (28), True', tool={'k': 'multchart', 'col': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 8 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48; 48 − 20 = 28 stickers', tool={'k': 'equalgroups', 'groups': 6, 'each': 8, 'total': 48}),
        dict(mode='build', prompt='Use the times chart to use 4 × 6.', correct_when='Builds it: 24; double 24 is 48, so 8 × 6 = 48, not 46.', tool={'k': 'multchart', 'col': 8}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 8 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 24; 48', tool={'k': 'array', 'rows': 8, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 × 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10; 20; 40', tool={'k': 'array', 'rows': 8, 'cols': 5, 'showTotal': True}),
    ],
})
