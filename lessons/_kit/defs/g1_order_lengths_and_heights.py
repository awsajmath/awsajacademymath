"""G1 · Order lengths and heights. WRM Y2 Spring Block 3 (Length and height) Step 4. Support block lesson.
Sources: the step's teaching slides (measure 3 crayons then order, tallest and shortest trees, order on a line) and
worksheet (crayons on rulers, Tiny's "last number" error, classroom objects, buildings half and double), plus its
Guide D teaching guide. Pictures (defs/_yb32.py, defs/_yb16.py): lettered lines and bars lined up at one start line,
cube towers on one base line, objects on a cm ruler.
CCSS tests (MD Q1 to Q3, 1.MD.A.1): order 3 lines (dotted) and 3 bars by letter, shortest to longest, and longest to
shortest. Other test formats: true or false, circle all that apply, explain, a 2-step problem with a grid."""
from lessons import BOX, choices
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
        W(f'Circle the longer line.{vis(lines_abc([7, 4], letters="AB", unit=30))}{choices(["A", "B"])}', "A", "Which line is longer, A or B?",
          "Compare lengths", "last week"),
        W(f'Count the sides.{vis(poly(6, r=50))}{fr(BOX + " sides")}', "6 sides", "Count the sides of the shape.", "Shape", "last term"),
        W(big("45 + 20 ="), "65", "45 + 20 = ___", "Add 10s", "last month", calc=True),
    ],
    prereq=[
        dict(q=f'How long is the line?{vis(on_ruler(6, n=8, ppc=40))}{fr(BOX + " cm")}', a="6 cm", slide="How long is the line?"),
        dict(q=f'Circle the taller tower.{vis(towers([5, 3], letters="AB", unit=26, w=60))}{choices(["A", "B"])}', a="A", slide="Which tower is taller?"),
        dict(q=f'Circle the greatest number.{choices(["8", "5", "7"])}', a="8", slide="Circle the greatest number: 8, 5, 7"),
    ],
    intro=dict(
        vocab=[("longest", "the most length"), ("shortest", "the least length"), ("tallest", "the most height")],
        svg=lines_abc([8, 5, 7], bars=True, unit=44, lab=["8 cm", "5 cm", "7 cm"]),
        rule="Line them up at the start. Measure each one in the same unit. Then order them.",
        stem="The ___ is the longest. The ___ is the shortest.",
    ),
    ido=[
        dict(prompt="Order the crayons. Start with the shortest.", wide=True,
             svg=lines_abc([8, 5, 7], bars=True, unit=44, lab=["8 cm", "5 cm", "7 cm"]), work=LET(), a="B, C, A",
             notes="Point to the start line: all start at 0. Read each length: 8, 5, 7 cm. ASK: “Which is the shortest?” (B, 5 cm). Then C, then A."),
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
        dict(prompt="Tiny says, “My crayon is longest. It goes to 9.” Is Tiny right?", wide=True,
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
        dict(stars=3, prompt="Tiny says 9 cm is longer than 1 m because 9 is more than 1. Explain why Tiny is wrong.",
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
    dnm="measure every object first, from 0. The object that reaches the last number on the ruler is not always the longest (Tiny). Order in the same unit only.",
    model="Lettered lines and bars lined up at one start line; cube towers on one base line; objects on a cm ruler.",
    avoid="Ordering by look when the starts are not lined up. Mixing m and cm without thinking about the unit.",
    strands=["add facts", "compare lengths", "shape", "add 10s"],
    checks=["Read a line on a ruler: 6 cm.", "Compare two towers.", "Find the greatest of 3 numbers."],
    gate="if a student reads the end number instead of measuring from 0, ordering will be wrong. Secure “line up at 0, read the length” first.",
    vocab=[("longest", "the most length"), ("shortest", "the least length"), ("tallest", "the most height")],
    words=["“Line them up at the start.”", "“Which is the shortest? Which is the longest?”", "“Where does it start? Where does it end?”",
           "“Write the letters in order.”"],
    routine="Line up, find the shortest, find the longest, the one left goes in the middle, write the letters, say the stem. Choral, partner, alone.",
    route=["3 crayons: read 8, 5, 7 cm and order.", "Dotted lines A, B, C: shortest to longest.", "Towers: tallest first."],
    ido_watch=["<b>Orders by letter</b> (A, B, C): “Look at the lengths, not the letters.”", "<b>Mixes up the direction</b>: “Start with the shortest. Point to it.”"],
    talk="Partner A points to the shortest, partner B points to the longest; together they say the middle one and write the letters.",
    wedo_watch=["<b>Tiny's last number</b>: “Where does it start? Count the cm.”", "<b>Circles 12 cm as longest</b>: “Look at the unit: 2 m.”"],
    stuck="Give real strips of paper cut to the lengths. Line them up at one edge of the table.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and cubes on the tables.",
    skip="Protect: line up, find the shortest and the longest, write the letters. Leave the buildings problem and Tiny's claim for later.",
    exits=["Lines longest to shortest: B, A, C. Shows: orders in the reverse direction.", "4 cm, 6 cm, 9 cm. Shows: orders numbers with units."],
    show="Show 3 pencils, one starting at 2 on a ruler. “Which is longest?” Measure each from its start.",
    stems="“The ___ is the longest.” · “The ___ is the shortest.” · “___ is longer than ___.”",
    support="Rulers, cubes, paper strips cut to length, a start line taped on the table.")
L["warm_guide"] = warm_guide(["add facts", "compare lengths", "shape", "add 10s"],
                             "Read the boxes aloud. Have cubes, a ten frame and paper shapes on the table.")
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
        N("In this problem we order 3 crayons, shortest first.", "Each crayon is measured from 0 in cm: 8, 5, 7. The smallest number is the shortest.",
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
        N("In this problem we check Tiny: the crayon goes to 9.", "The crayon starts at 3, so it is 6 cm. The pencil is 7 cm. Tiny is wrong.",
          ["Where does the crayon start? 3.", "Count from 3 to 9: 6 cm.", "The pencil is 7 cm.", "Circle No."], "Frame: “Tiny is wrong because ___.”",
          "Slide the crayon to 0 on a real ruler.", "Agreeing with Tiny. Response: “Where does it start?”", tools=[RU(6, 3)]),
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
        N("In this problem we explain why Tiny is wrong.", "The units are not the same: 1 m is 100 cm, and 9 cm is less than 100 cm.",
          ["1. 1 m = 100 cm.", "2. 9 cm is less than 100 cm.", "3. Write: 1 m is longer."], "Frame: “Tiny is wrong because ___.”",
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
