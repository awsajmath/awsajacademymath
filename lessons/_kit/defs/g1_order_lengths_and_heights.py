"""G1 · Order lengths and heights. WRM Y2 Spring Block 3 (Length and height) Step 4. Support block lesson.
Sources: the step's teaching slides (measure 3 crayons then order, tallest and shortest trees, order on a line) and
worksheet (crayons on rulers, Dawood's "last number" error, classroom objects, buildings half and double), plus its
Guide D teaching guide. Pictures (defs/_yb32.py, defs/_yb16.py): lettered lines and bars lined up at one start line,
cube towers on one base line, objects on a cm ruler.
CCSS tests (MD Q1 to Q3, 1.MD.A.1): order 3 lines (dotted) and 3 bars by letter, shortest to longest, and longest to
shortest. Other test formats: true or false, circle all that apply, explain, a 2-step problem with a grid."""
from lessons import BOX, choices, yes_no
from defs._yb36 import pie
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb15 import poly
from defs._yb16 import on_ruler
from defs._yb32 import lines_abc, towers, nobreak
import svg

TF = choices(["True", "False"])
RU = lambda a, s=0: {"k": "ruler", "unit": "cm", "length": 15, "start": s, "end": s + a}
LET = lambda: fr(f"{BOX}, {BOX}, {BOX}")

L = dict(
    id="G1_Order_lengths_and_heights", warm_h=30, check_h=46,
    tools=["ruler", "cube", "numberline"],
    grade="Grade 1",
    title="Order lengths and heights",
    ican="I can order lengths and heights. I find the shortest and the longest.",
    ccss="1.MD.A.1",
    wrm="WRM Year 2 · Spring Block 3 · Step 4",
    student_intro="In this lesson we will order lengths and heights. We find the shortest and the longest.",
    warm4=[
        W(big("6 + 7 ="), "13", "6 + 7 = ___", "Add facts", "fluency", calc=True),
        W(f'Count in 2s. Write the next number.{fr("2, 4, 6, 8, " + BOX)}', "10", "Count in 2s: 2, 4, 6, 8, ___", "Count in 2s", "last term"),
        W(f'Count the sides.{vis(poly(6, r=50))}{fr(BOX + " sides")}', "6 sides", "Count the sides of the shape.", "Shape", "last term"),
        W(f'Is 1 half shaded? Circle.{vis(pie(2, 1, r=52))}{yes_no()}', "yes", "Is 1 half shaded?", "Fractions", "last month"),
    ],
    prereq=[
        dict(q=f'How long is the line?{vis(on_ruler(6, n=8, ppc=40))}{fr(BOX + " cm")}', a="6 cm", slide="How long is the line?"),
        dict(q=f'Circle the taller tower.{vis(towers([5, 3], letters="AB", unit=26, w=60))}{choices(["A", "B"])}', a="A", slide="Which tower is taller?"),
        dict(q=f'Circle the greatest number.{choices(["8", "5", "7"])}', a="8", slide="Circle the greatest number: 8, 5, 7"),
    ],
    intro=dict(
        vocab=[("longest", "the most length"), ("shortest", "the least length"), ("tallest", "the most height")],
        svg=lines_abc([10, 6, 8], bars=True, unit=44, lab=["10 cm", "6 cm", "8 cm"]),
        rule="Line them up at the start. Measure each one in the same unit. Then order them.",
        stem="The ___ is the longest. The ___ is the shortest.",
    ),
    ido=[
        dict(prompt="Order the bars. Start with the shortest.", wide=True,
             svg=lines_abc([8, 5, 7], bars=True, unit=44, lab=["8 cm", "5 cm", "7 cm"]), work=LET(), a="B, C, A",
             notes="The bars are 3 crayon lengths. Point to the start line: all start at 0. Read each length: 8, 5, 7 cm. ASK: “Which is the shortest?” (B, 5 cm). Then C, then A."),
        dict(prompt="Order the lines from shortest to longest. Write the letters.", wide=True,
             svg=lines_abc([9, 4, 6], dotted=True, unit=44), work=LET(), a="B, C, A",
             notes="Run a finger along each line from the start. B ends first: shortest. A goes furthest: longest. B, C, A."),
        dict(prompt="Order the towers. Start with the tallest.", wide=True, svg=towers([6, 8, 5]), work=LET(), a="B, A, C",
             notes="Count the cubes: 6, 8, 5. SAY: “B is the tallest. C is the shortest.” B, A, C."),
    ],
    wedo=[
        dict(prompt="Order the bars from shortest to longest. Write the letters.", wide=True,
             svg=lines_abc([7, 10, 3], bars=True, unit=44), work=LET(), a="C, A, B",
             notes="Partners point to the ends. C is shortest, B is longest. C, A, B."),
        dict(prompt="Dawood says, “My crayon is longest. It goes to 9.” Is Dawood right? Circle.", wide=True,
             svg=svg.stack(on_ruler(6, n=10, start=3, ppc=58, kind="crayon"), on_ruler(7, n=10, ppc=58, kind="pencil"), gap=8),
             work=choices(["Yes", "No"]), a="No. The crayon starts at 3: 9 − 3 = 6 cm. The pencil is 7 cm.",
             notes="ASK: “Where does the crayon start?” (3). Count the cm: 6. The pencil starts at 0 and is 7 cm. SAY: “Line up at 0.”"),
        dict(prompt="Order the lengths. Start with the shortest.", wide=True, work=big("12 cm · 9 cm · 15 cm") + LET(), a="9 cm, 12 cm, 15 cm",
             notes="All in cm. Order the numbers: 9, 12, 15."),
        dict(prompt="Circle the longest.", work=choices(["9 cm", "12 cm", "2 m"]), a="2 m",
             notes="ASK: “Which unit is the long one?” (m). 2 m is longer than a ruler. SAY: “Look at the unit, not only the number.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Order the lines from shortest to longest. Write the letters.", wide=True,
             svg=lines_abc([5, 9, 7], dotted=True, unit=44), work=LET(), a="A, C, B"),
        dict(stars=1, prompt="Circle the tallest tower.", svg=towers([4, 7, 5]), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=1, prompt="Order the bars from longest to shortest. Write the letters.", wide=True,
             svg=lines_abc([6, 3, 9], bars=True, unit=44), work=LET(), a="C, A, B"),
        dict(stars=2, prompt="Order the lengths. Start with the shortest.", wide=True, work=big("25 cm · 18 cm · 31 cm") + LET(), a="18 cm, 25 cm, 31 cm"),
        dict(stars=2, prompt="True or false?", work=big("15 cm is longer than 1 m.") + TF, a="False. 1 m is 100 cm."),
        dict(stars=2, prompt="Circle all the lengths longer than 10 cm.", work=choices(["8 cm", "12 cm", "1 m", "9 cm"]), a="12 cm and 1 m"),
        dict(stars=3, work=True, multistep=True,
             prompt="Building A is 22 m tall. Building B is half as tall as A. Building C is 14 m tall. Order the buildings. Start with the tallest.",
             a="B is 11 m · A (22 m), C (14 m), B (11 m)"),
        dict(stars=3, prompt="Nouf says 9 cm is longer than 1 m because 9 is more than 1. Explain why Nouf is wrong.",
             work='<div class="wline"></div><div class="wline"></div>', a="1 m is 100 cm. 9 cm is less than 100 cm."),
    ],
    exit=[
        dict(wide=True, prompt="Order the lines from longest to shortest. Write the letters.", svg=lines_abc([6, 9, 4], dotted=True, unit=44),
             work=LET(), a="B, A, C"),
        dict(wide=True, prompt="Order the heights. Start with the shortest.", work=big("6 cm · 9 cm · 4 cm") + LET(), a="4 cm, 6 cm, 9 cm"),
    ],
)
nobreak(L)

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 3 · Step 4 · Order lengths and heights"
L["guide_url"] = "https://drive.google.com/file/d/1-jb38S7hYc78FwjOFxnMnZ-w_hbJ6BPt/view"
L["guide"] = guide(
    one="To order 3 or more lengths or heights, line them up (or measure each from 0 in the same unit), then put them shortest to longest: “The ___ is the longest. The ___ is the shortest.”",
    dnm="measure every object first, from 0. The object that reaches the last number on the ruler is not always the longest (Nouf). Order in the same unit only.",
    model="Lettered lines and bars lined up at one start line; cube towers on one base line; objects on a cm ruler.",
    avoid="Ordering by look when the starts are not lined up. Mixing m and cm without thinking about the unit.",
    strands=["add facts (fluency)", "count in 2s (last term)", "shape (last term)", "fractions (last month)"],
    checks=["Read a line on a ruler: 6 cm.", "Compare two towers.", "Find the greatest of 3 numbers."],
    gate="if a student reads the end number instead of measuring from 0, ordering will be wrong. Secure “line up at 0, read the length” first.",
    vocab=[("longest", "the most length"), ("shortest", "the least length"), ("tallest", "the most height")],
    words=["“Line them up at the start.”", "“Which is the shortest? Which is the longest?”", "“Where does it start? Where does it end?”",
           "“Write the letters in order.”"],
    routine="Line up, find the shortest, find the longest, the one left goes in the middle, write the letters, say the stem. Choral, partner, alone.",
    route=["3 crayons: read 8, 5, 7 cm and order.", "Dotted lines A, B, C: shortest to longest.", "Towers: tallest first."],
    ido_watch=["<b>Orders by letter</b> (A, B, C): “Look at the lengths, not the letters.”", "<b>Mixes up the direction</b>: “Start with the shortest. Point to it.”"],
    talk="Partner A points to the shortest, partner B points to the longest; together they say the middle one and write the letters.",
    wedo_watch=["<b>Dawood's last number</b>: “Where does it start? Count the cm.”", "<b>Circles 12 cm as longest</b>: “Look at the unit: 2 m.”"],
    stuck="Give real strips of paper cut to the lengths. Line them up at one edge of the table.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and cubes on the tables.",
    skip="Protect: line up, find the shortest and the longest, write the letters. Leave the buildings problem and Nouf's claim for later.",
    exits=["Lines longest to shortest: B, A, C. Shows: orders in the reverse direction.", "4 cm, 6 cm, 9 cm. Shows: orders numbers with units."],
    show="Show 3 pencils, one starting at 2 on a ruler. “Which is longest?” Measure each from its start.",
    stems="“The ___ is the longest.” · “The ___ is the shortest.” · “___ is longer than ___.”",
    support="Rulers, cubes, paper strips cut to length, a start line taped on the table.")
L["warm_guide"] = warm_guide(["add facts", "count in 2s", "shape", "fractions"],
                             "Read the boxes aloud. Have cubes, a ten frame, paper shapes and a paper circle to fold on the table.")
L["learn_guide"] = gd(intro="In this lesson we will order lengths and heights.",
    point="When the lengths start at the same line, the one that goes furthest is the longest. Measuring in cm tells us how much longer.",
    ell="Pre-teach longest, shortest, tallest with 3 real pencils and 3 children. Frame: “The ___ is the longest.”",
    student="“The ___ is the longest. The ___ is the shortest.” Choral, partner, alone.",
    tier2="Real objects first: 3 pencils lined up on the table edge. Then the picture.",
    watch="Students who order by the letters. Response: “Look at the ends. Which goes furthest?”")

finish(L, {
    "prereq": [
        N("In this problem we read a line on a ruler.", "The line starts at 0 and ends at 6, so it is 6 cm.", ["Find 0.", "Find the end.", "Write 6 cm."],
          "Frame: “The line is ___ cm.”", "Real ruler; finger on 0.", "Writing 7 (counts the marks). Response: “Count the spaces from 0.”", tools=[RU(6)],
          stuck="Gate: if students read the end without checking 0, stay here."),
        N("In this problem we circle the taller tower.", "Both towers stand on the same line, so the higher top is taller.", ["Look at the base line.", "Look at the tops.", "Circle A."],
          "Frame: “___ is taller.”", "Build the towers with cubes.", "Circling the wider one. Response: “Taller means up.”", tools=[{"k": "cube", "count": 5}]),
        N("In this problem we circle the greatest number.", "8 is more than 7 and 5: we need this to find the longest.", ["Read 8, 5, 7.", "8 is the most.", "Circle 8."],
          "Frame: “___ is the greatest.”", "Count cubes for each number.", "Circling 7 (last). Response: “Which is the most?”", tools=[{"k": "numberline", "from": 0, "to": 10, "step": 1}]),
    ],
    "ido": [
        N("In this problem we order 3 bars, shortest first.", "Each bar is measured from 0 in cm: 8, 5, 7. The smallest number is the shortest.",
          ["Read the lengths: 8, 5, 7.", "Shortest: B (5 cm).", "Then C (7 cm), then A (8 cm)."], "Frame: “The ___ is the shortest.”",
          "Real crayons on a ruler.", "Writing A, B, C. Response: “Look at the lengths.”", tools=[RU(5)], say="“Measure them all, then order.”", student="“B is the shortest.”"),
        N("In this problem we order 3 lines, shortest to longest.", "The lines start at the same line, so the one that ends first is the shortest.",
          ["Finger on each line from the start.", "B ends first.", "Then C, then A."], "Frame: “___ is the shortest.”",
          "Lay string on each line, then compare the strings.", "Writing A first (it is on top). Response: “Shortest, not top.”", tools=[RU(4)]),
        N("In this problem we order 3 towers, tallest first.", "Count the cubes: the most cubes is the tallest.", ["Count: 6, 8, 5.", "Tallest: B.", "Then A, then C."],
          "Frame: “___ is the tallest.”", "Build the towers.", "Starting with the shortest. Response: “Tallest first.”", tools=[{"k": "cube", "count": 8}]),
    ],
    "wedo": [
        N("In this problem we order 3 bars, shortest to longest.", "Lined up at the start: C ends first, B goes furthest.", ["Find the shortest: C.", "Find the longest: B.", "Write C, A, B."],
          "Partners say the stem.", "Paper strips.", "Writing B first. Response: “Start with the shortest.”", tools=[RU(3)]),
        N("In this problem we check Dawood: the crayon goes to 9.", "The crayon starts at 3, so it is 6 cm. The pencil is 7 cm. Dawood is wrong.",
          ["Where does the crayon start? 3.", "Count from 3 to 9: 6 cm.", "The pencil is 7 cm.", "Circle No."], "Frame: “Dawood is wrong because ___.”",
          "Slide the crayon to 0 on a real ruler.", "Agreeing with Dawood. Response: “Where does it start?”", tools=[RU(6, 3)]),
        N("In this problem we order 3 lengths in cm.", "Same unit, so order the numbers: 9, 12, 15.", ["All in cm.", "9 is the smallest.", "9, 12, 15."],
          "Frame: “___ is the shortest.”", "Number line to 20.", "Writing 12 first. Response: “Which number is the smallest?”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1}]),
        N("In this problem we circle the longest: 9 cm, 12 cm or 2 m.", "A meter is much longer than a cm: 2 m is longer than 12 cm.", ["Look at the units.", "m is long.", "Circle 2 m."],
          "Show 1 m with a meter stick.", "Meter stick beside a ruler.", "Circling 12 cm. Response: “Look at the unit.”", tools=[{"k": "ruler", "unit": "cm", "length": 30}]),
    ],
    "youdo": [
        N("In this problem we order 3 lines, shortest to longest.", "Same start line: the line that ends first is the shortest.", ["1. Find the shortest: A.", "2. Find the longest: B.", "3. Write A, C, B."],
          "Frame: “___ is the shortest.”", "String on each line.", "Writing A, B, C by habit. Response: “Look at the ends.”", tell="“Find the shortest first.”", tools=[RU(5)]),
        N("In this problem we circle the tallest tower.", "B has the most cubes: 7.", ["1. Count each tower.", "2. Find the most.", "3. Circle B."], "Frame: “___ is the tallest.”",
          "Build with cubes.", "Circling C. Response: “Count the cubes.”", tell="“Count the cubes.”", tools=[{"k": "cube", "count": 7}]),
        N("In this problem we order 3 bars, longest to shortest.", "Longest first: C, then A, then B.", ["1. Find the longest: C.", "2. Then A.", "3. Then B."],
          "Frame: “___ is the longest.”", "Paper strips.", "Starting with the shortest. Response: “Read the question: longest first.”", tell="“Look out: longest first.”", tools=[RU(9)]),
        N("In this problem we order 3 lengths, shortest first.", "Same unit: order 18, 25, 31.", ["1. All in cm.", "2. Smallest: 18.", "3. 18, 25, 31."], "Frame: “___ is the shortest.”",
          "Number line to 40.", "Writing 25 first. Response: “Compare the tens.”", tell="“Look at the tens first.”", tools=[{"k": "numberline", "from": 0, "to": 40, "step": 5}]),
        N("In this problem we decide true or false: 15 cm is longer than 1 m.", "1 m = 100 cm, so 15 cm is shorter. False.", ["1. 1 m = 100 cm.", "2. 15 is less than 100.", "3. Circle False."],
          "Frame: “It is false because ___.”", "Meter stick and ruler.", "Circling True (15 &gt; 1). Response: “Look at the units.”", tell="“Think about the units.”",
          tools=[{"k": "ruler", "unit": "cm", "length": 30}]),
        N("In this problem we circle all the lengths longer than 10 cm.", "12 cm and 1 m (100 cm) are longer than 10 cm.", ["1. Compare each to 10 cm.", "2. 12 cm: yes.", "3. 1 m: yes."],
          "Frame: “___ is longer than 10 cm.”", "Ruler: find 10 cm.", "Circling only 12 cm. Response: “Is 1 m longer than 10 cm?”", tell="“More than one is right.”",
          tools=[RU(10)], reveals="Compares lengths with a benchmark."),
        N("In this problem we order 3 buildings, tallest first.", "Half of 22 is 11, so B is 11 m. Order: A (22), C (14), B (11).",
          ["1. Half of 22 = 11.", "2. A 22 m, B 11 m, C 14 m.", "3. Write A, C, B."], "Pre-teach “half as tall”: fold a strip in half.",
          "Draw 3 bars on the grid.", "Leaving B out. Response: “Find B first: half of 22.”", tell="“2 steps: find B, then order.”",
          tools=[{"k": "numberline", "from": 0, "to": 25, "step": 1}], reveals="Uses half, then orders."),
        N("In this problem we explain why Nouf is wrong.", "The units are not the same: 1 m is 100 cm, and 9 cm is less than 100 cm.",
          ["1. 1 m = 100 cm.", "2. 9 cm is less than 100 cm.", "3. Write: 1 m is longer."], "Frame: “Nouf is wrong because ___.”",
          "Show a meter stick and 9 cm.", "Writing only “No”. Response: “Tell me why.”", tell="“Use the word cm.”", tools=[{"k": "ruler", "unit": "cm", "length": 30}],
          reveals="Explains why the unit matters."),
    ],
    "exit": [
        N("In this problem we order 3 lines, longest to shortest.", "Longest first: B, A, C.", ["Find the longest: B.", "Then A, then C."], "Read the prompt aloud once.",
          "No help: this is the check.", "Writing shortest first. Note it.", tools=[RU(9)], reveals="Orders longest to shortest."),
        N("In this problem we order 3 heights, shortest first.", "Same unit: 4, 6, 9 cm.", ["Smallest: 4 cm.", "4, 6, 9."], "Frame: “___ is the shortest.”",
          "Cubes allowed.", "Writing 9 first. Note it.", tools=[{"k": "numberline", "from": 0, "to": 10, "step": 1}], reveals="Orders heights in cm."),
    ],
})

# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
from lessons import _gd as _gd_s

_COL = ["red", "blue", "green", "orange"]


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def UM(vals, mode="length", names="ABC", unit="cubes"):
    """measure-with-units tool loaded with this problem's lengths (A, B, C)."""
    return {"k": "unitmeasure", "mode": mode, "unit": unit, "units": True,
            "items": [{"name": n, "len": v, "color": c} for n, v, c in zip(names, vals, _COL)]}


def S_order(vals, first="shortest", kind="strips", mode="length"):
    """support card: order 3 lettered lengths with strips / towers and a sketch."""
    order = sorted(zip(vals, "ABC"), reverse=(first in ("longest", "tallest")))
    letters = ", ".join(l for _, l in order)
    thing = "cube towers" if mode == "height" else "paper strips"
    return S([f"Make {thing}: " + ", ".join(f"{l} = {v} cubes" for l, v in zip("ABC", vals)) + ".",
              "Line them up on one start line." if mode == "length" else "Stand them on the table side by side.",
              f"Take out the {first} one first.", "Then the next. Write the letters: " + letters + "."],
             ["Draw a start line.", f"Draw 3 bars from it: {', '.join(str(v) for v in vals)} squares long.", f"Number them 1, 2, 3, {first} first."],
             "“Line up the starts. Then the end tells us which is longer.”", [UM(vals, mode), {"k": "numberline", "from": 0, "to": max(vals) + 1, "marks": list(vals)}])


def S_nums(vals, unit="cm"):
    """support card: order 3 lengths given as numbers in one unit."""
    srt = sorted(vals)
    hi = (max(vals) // 10 + 1) * 10
    return S([f"Cut paper strips {', '.join(str(v) for v in vals)} {unit} long with a ruler.", "Line them up at one end.", "Order them shortest to longest."],
             [f"Draw a number line 0 to {hi}.", "Mark " + ", ".join(str(v) for v in vals) + ".", f"Read the marks from 0: {', '.join(str(v) for v in srt)}."],
             "“Same unit, so the smaller number is the shorter length.”",
             [{"k": "numberline", "from": 0, "to": hi, "step": 1 if hi <= 20 else 5, "marks": list(vals)}, RU(min(srt[0], 15))])


SUPPORT = {
    "prereq": [
        S(["Lay a 6 cm paper strip on a real ruler.", "Put the end on 0.", "Count the 1 cm spaces: 6."], ["Draw a ruler 0 to 8.", "Draw jumps of 1 from 0 to 6.", "Count the jumps: 6."],
          "“We count the spaces from 0, not the marks.”", [RU(6), {"k": "numberline", "from": 0, "to": 8, "jumps": [[0, 6, "6 cm"]]}]),
        S(["Build towers of 5 and 3 cubes.", "Stand them on the table.", "Point to the higher top: 5 cubes."], ["Draw a base line.", "Draw 5 squares up and 3 squares up.", "Circle the taller one."],
          "“Both start on the table, so the higher top is taller.”", [UM([5, 3], "height", "AB")]),
        S(["Build cube towers of 8, 5 and 7.", "Stand them side by side.", "The tallest tower is the greatest number: 8."], ["Draw a number line 0 to 10.", "Mark 5, 7 and 8.", "8 is furthest along: greatest."],
          "“The greatest number is the most.”", [{"k": "numberline", "from": 0, "to": 10, "marks": [8, 5, 7]}, UM([8, 5, 7], "height")]),
    ],
    "ido": [S_order([8, 5, 7]), S_order([9, 4, 6]), S_order([6, 8, 5], "tallest", mode="height")],
    "wedo": [
        S_order([7, 10, 3]),
        S(["Lay a crayon on a ruler from 3 to 9.", "Slide it to 0.", "Read 6 cm. Lay the 7 cm pencil next to it."], ["Draw a number line 0 to 10.", "Draw a jump from 3 to 9: count 6.", "Draw a jump from 0 to 7: 7."],
          "“Where it starts matters. 3 to 9 is only 6 cm.”", [RU(6, 3), RU(7), {"k": "numberline", "from": 0, "to": 10, "jumps": [[3, 9, "6"], [0, 7, "7"]]}]),
        S_nums([12, 9, 15]),
        S(["Hold up a 12 cm strip.", "Hold up a meter stick: 1 m.", "Put 2 meter sticks end to end: 2 m is much longer."], ["Draw a short bar for 12 cm.", "Draw a very long bar for 2 m.", "Circle the long one."],
          "“1 m is 100 cm. 2 m is longer than 12 cm.”", [{"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 12}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
    ],
    "youdo": [
        S_order([5, 9, 7]), S_order([4, 7, 5], "tallest", mode="height"), S_order([6, 3, 9], "longest"), S_nums([25, 18, 31]),
        S(["Hold a 15 cm strip next to a meter stick.", "The meter stick is much longer.", "So 15 cm is not longer: False."], ["Draw a bar 15 squares long.", "Draw a bar 100 squares long (a long line).", "Compare."],
          "“1 m is 100 cm. 15 cm is less than 100 cm.”", [{"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 15}]),
        S(["Cut a 10 cm strip.", "Hold it next to 8 cm, 12 cm, 9 cm strips and a meter stick.", "Keep the ones that are longer: 12 cm and 1 m."],
          ["Draw a number line 0 to 20.", "Mark 10. Mark 8, 9, 12.", "Numbers after 10 are longer. 1 m = 100 cm is longer too."],
          "“Longer than 10 cm means past 10 on the ruler.”", [RU(10), {"k": "numberline", "from": 0, "to": 20, "marks": [8, 9, 10, 12]}]),
        S(["Build A with 22 cubes.", "Split A into 2 equal towers: 11 each. B is 11.", "Build C with 14 cubes.", "Order: A, C, B."],
          ["Draw a bar for A: 22.", "Draw B half as long: 11.", "Draw C: 14. Order the bars, tallest first."], "“Half as tall means 2 equal parts of A. B is 11 m.”",
          [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 22}, {"label": "B", "value": 11}, {"label": "C", "value": 14}]},
           {"k": "numberline", "from": 0, "to": 25, "marks": [22, 11, 14]}]),
        S(["Show 9 cm on a ruler.", "Show 1 m on a meter stick.", "Lay them side by side: 1 m is longer."], ["Draw a short bar: 9 cm.", "Draw a long bar: 1 m = 100 cm.", "Write: 9 cm is less than 100 cm."],
          "“Compare the lengths, not only the numbers. The units are different.”", [{"k": "convert", "pair": "m-cm", "rows": [1]}, RU(9)]),
    ],
    "exit": [S_order([6, 9, 4], "longest"), S_nums([6, 9, 4])],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd_s(support=_s)

L["warm4_guides"] = [
    _gd_s(intro="In this box we add 6 and 7.", steps=["Start at 7.", "Make 10: 7 and 3.", "3 more from the 6: 13.", "Write 13."],
          point="6 is 3 and 3. 7 + 3 makes 10, then 3 more is 13. Making 10 is quicker than counting all.",
          ell="Frame: “6 and 7 is ___.”", tier2="Use 2 ten frames: 7 counters, then add 6, filling the first frame.", watch="Writing 12. Response: “Count the ones on the second frame.”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}],
          support=S(["Put 7 counters on a ten frame.", "Add 6 counters: 3 fill the frame, 3 go on the next.", "Count: 10 and 3, 13."],
                    ["Draw a number line 5 to 15.", "Jump 3 from 7 to 10.", "Jump 3 from 10 to 13."], "“Make 10 first, then add the rest.”",
                    [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}])),
    _gd_s(intro="In this box we count in 2s.", steps=["Say 2, 4, 6, 8.", "2 more is 10.", "Write 10."],
          point="Counting in 2s adds 2 each time: 8 and 2 more is 10.", ell="Frame: “After 8 comes ___ when we count in 2s.”",
          tier2="Count pairs of socks or cubes in 2s.", watch="Writing 9. Response: “We jump 2 each time.”",
          tools=[{"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}],
          support=S(["Make 5 pairs of cubes.", "Count each pair: 2, 4, 6, 8, 10."], ["Draw a number line 0 to 12.", "Draw jumps of 2.", "Write where you land."],
                    "“Each jump is 2. 8 and 2 more is 10.”", [{"k": "counters", "n": 10, "rows": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[8, 10, "+2"]]}])),
    _gd_s(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on one side.", "Count each side once.", "Write 6 sides."],
          point="A side is a straight line on the shape. A hexagon has 6 sides.", ell="Frame: “It has ___ sides.”",
          tier2="Mark the first side with a dot so you know where you started.", watch="Counting a side twice. Response: “Start at the dot.”",
          tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
          support=S(["Hold a pattern block hexagon.", "Run a finger along each side.", "Count: 6."], ["Draw the hexagon.", "Number each side 1 to 6."],
                    "“Each straight line is 1 side. This shape has 6.”", [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}])),
    _gd_s(intro="In this box we check if 1 half is shaded.", steps=["Count the equal parts: 2.", "Count the shaded parts: 1.", "Circle yes."],
          point="A half is 1 of 2 equal parts. The parts are equal and 1 is shaded, so 1 half is shaded.", ell="Frame: “1 of 2 equal parts is 1 half.”",
          tier2="Fold a paper circle in half and color 1 part.", watch="Circling no. Response: “Are the 2 parts equal?”",
          tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
          support=S(["Fold a paper circle in half.", "Check the 2 parts match.", "Color 1 part: 1 half."], ["Draw a circle and a line through the middle.", "Shade 1 part."],
                    "“2 equal parts. 1 is shaded: 1 half.”", [{"k": "fractionbar", "den": 2, "shaded": 1}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        [{"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}, {"k": "counters", "n": 10, "rows": 2}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 8, "jumps": [[0, 6, "6 cm"]]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 5, "color": "red"}, {"name": "B", "len": 3, "color": "blue"}]}, {"k": "numrods", "rods": [5, 3]}, {"k": "cube", "count": 5}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 8, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}, {"name": "C", "len": 7, "color": "green"}]}, {"k": "numrods", "rods": [8, 5, 7]}, {"k": "cube", "towers": [8, 5, 7]}],
    ],
    "ido": [
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 8, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}, {"name": "C", "len": 7, "color": "green"}]}, {"k": "numrods", "rods": [8, 5, 7]}, {"k": "cube", "towers": [8, 5, 7]}],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 9, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}, {"name": "C", "len": 6, "color": "green"}]}, {"k": "numrods", "rods": [9, 4, 6]}, {"k": "cube", "towers": [9, 4, 6]}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 8, "color": "blue"}, {"name": "C", "len": 5, "color": "green"}]}, {"k": "numrods", "rods": [6, 8, 5]}, {"k": "cube", "count": 8}],
    ],
    "wedo": [
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 7, "color": "red"}, {"name": "B", "len": 10, "color": "blue"}, {"name": "C", "len": 3, "color": "green"}]}, {"k": "numrods", "rods": [7, 10, 3]}, {"k": "cube", "towers": [7, 10, 3]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 3, "end": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[3, 9, "6"], [0, 7, "7"]]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 9, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9}, {"k": "numberline", "from": 0, "to": 20, "step": 1}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 12, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
    ],
    "youdo": [
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 5, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}, {"name": "C", "len": 7, "color": "green"}]}, {"k": "numrods", "rods": [5, 9, 7]}, {"k": "cube", "towers": [5, 9, 7]}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 7, "color": "blue"}, {"name": "C", "len": 5, "color": "green"}]}, {"k": "numrods", "rods": [4, 7, 5]}, {"k": "cube", "count": 7}],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 3, "color": "blue"}, {"name": "C", "len": 9, "color": "green"}]}, {"k": "numrods", "rods": [6, 3, 9]}, {"k": "cube", "towers": [6, 3, 9]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 15, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15}, {"k": "numberline", "from": 0, "to": 40, "step": 5}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 15, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 10, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 9, 10, 12]}],
        [{"k": "numberline", "from": 0, "to": 25, "step": 1}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 22}, {"label": "B", "value": 11}, {"label": "C", "value": 14}]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 9, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
    ],
    "exit": [
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}, {"name": "C", "len": 4, "color": "green"}]}, {"k": "numrods", "rods": [6, 9, 4]}, {"k": "cube", "towers": [6, 9, 4]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 4, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}),
        ({"k": "counters", "n": 10, "rows": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[8, 10, "+2"]]}),
        ({"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "count": 5}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 5, "color": "red"}, {"name": "B", "len": 3, "color": "blue"}]}),
        ({"k": "cube", "towers": [8, 5, 7]}, {"k": "numberline", "from": 0, "to": 10, "marks": [8, 5, 7]}),
    ],
    "ido": [
        ({"k": "cube", "towers": [8, 5, 7]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5}),
        ({"k": "cube", "towers": [9, 4, 6]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4}),
        ({"k": "cube", "count": 8}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 8, "color": "blue"}, {"name": "C", "len": 5, "color": "green"}]}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [7, 10, 3]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 3}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 3, "end": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[3, 9, "6"], [0, 7, "7"]]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [12, 9, 15]}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 12}, {"k": "ruler", "unit": "cm", "length": 30}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [5, 9, 7]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5}),
        ({"k": "cube", "count": 7}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 7, "color": "blue"}, {"name": "C", "len": 5, "color": "green"}]}),
        ({"k": "cube", "towers": [6, 3, 9]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [25, 18, 31]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 15}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 9, 10, 12]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 22}, {"label": "B", "value": 11}, {"label": "C", "value": 14}]}, {"k": "numberline", "from": 0, "to": 25, "marks": [22, 11, 14]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9}, {"k": "ruler", "unit": "cm", "length": 30}),
    ],
    "exit": [
        ({"k": "cube", "towers": [6, 9, 4]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "marks": [6, 9, 4]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[8, 10, 12], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'hundred', 'multiples': 2, 'window': [1, 20]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cm', tool={'k': 'numberline', 'from': 0, 'to': 8, 'jumps': [[0, 6, '6 cm']]}),
        dict(mode='point', prompt='Point to the taller tower.', at=1, correct_when='Points to A', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 5, 'color': 'red'}, {'name': 'B', 'len': 3, 'color': 'blue'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 5, 7], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 8, 'color': 'red'}, {'name': 'B', 'len': 5, 'color': 'blue'}, {'name': 'C', 'len': 7, 'color': 'green'}]}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}], correct_when='Points to them in order: B, C, A', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 8, 'color': 'red'}, {'name': 'B', 'len': 5, 'color': 'blue'}, {'name': 'C', 'len': 7, 'color': 'green'}]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}], correct_when='Points to them in order: B, C, A', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 9, 'color': 'red'}, {'name': 'B', 'len': 4, 'color': 'blue'}, {'name': 'C', 'len': 6, 'color': 'green'}]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}], correct_when='Points to them in order: B, A, C', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 8, 'color': 'blue'}, {'name': 'C', 'len': 5, 'color': 'green'}]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Points to them in order: C, A, B', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 7, 'color': 'red'}, {'name': 'B', 'len': 10, 'color': 'blue'}, {'name': 'C', 'len': 3, 'color': 'green'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The crayon starts at 3: 9 − 3 = 6 cm. The pencil is 7 cm.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 6, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 9 cm, 12 cm, 15 cm', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 9, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='tap', card='word', prompt='Point to the longest.', choices=['9 cm', '12 cm', '2 m'], answer='2 m', correct_when='Points to or taps 2 m: 2 m', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 12, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Points to them in order: A, C, B', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 5, 'color': 'red'}, {'name': 'B', 'len': 9, 'color': 'blue'}, {'name': 'C', 'len': 7, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the tallest tower.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 4, 'color': 'red'}, {'name': 'B', 'len': 7, 'color': 'blue'}, {'name': 'C', 'len': 5, 'color': 'green'}]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Points to them in order: C, A, B', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 3, 'color': 'blue'}, {'name': 'C', 'len': 9, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 18 cm, 25 cm, 31 cm', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 15, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 m is 100 cm.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 15, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to all the lengths longer than 10 cm.', correct_when='Points to 12 cm and 1 m', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 10, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: B is 11 m · A (22 m), C (14 m), B (11 m)', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 m is 100 cm. 9 cm is less than 100 cm.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 9, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}], correct_when='Points to them in order: B, A, C', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 9, 'color': 'blue'}, {'name': 'C', 'len': 4, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 4 cm, 6 cm, 9 cm', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 4, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
})
