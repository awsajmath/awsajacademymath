"""Grade 5 · Square and cube numbers.
Sources: WRM Y6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 6 teaching slides,
worksheet, TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub). A square number is a number
multiplied by itself (n × n, written n², “n squared”): it builds a full square array. A cube number is a number
multiplied by itself and then by itself again (n × n × n, written n³, “n cubed”): it builds a solid cube.
3² is 9, not 6; 2³ is 8, not 6; 1 is both a square and a cube number. CCSS 6.EE.A.1 (whole-number exponents).
Test formats: circle 1 answer (a, b, c, d), circle all that apply, True / False, "Explain". Pictures are our own:
square dot arrays and cubes built from small cubes. Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, sq_array, rect_array, cube_stack, labeled, side)

ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
VOL = lambda n: {"k": "volume", "l": n, "w": n, "h": n, "unit": "cubes", "layers": True}
MC = lambda c: {"k": "multchart", "col": c}

WARM4 = [
    calc("7 × 7 =", "49", "Multiplication", "fluency"),
    Wm(big("3 × 4 × 2 = {B}"), "24", "3 × 4 × 2 = ___", "Multiplication", "last term"),
    Wm(f'Circle the prime number.{choices([9, 13, 15])}', "13", "Circle the prime number: 9, 13 or 15.", "Primes", "last month"),
    calc("1,250 × 4 =", "5,000", "Multiplication", "last week"),
]

L = dict(
    id="G5_Square_and_cube_numbers", warm_h=30, check_h=46,
    tools=["array", "volume", "multchart"],
    grade="Grade 5",
    title="Square and cube numbers",
    ican="I can find square and cube numbers and write them with ² and ³.",
    ccss="6.EE.A.1",
    wrm="WRM Year 6 · Autumn Block 2 · Step 6",
    prereq=[
        dict(q=big("4 × 4 = {B}"), a="16", slide="4 × 4 = ___"),
        dict(q=big("2 × 2 × 2 = {B}"), a="8", slide="2 × 2 × 2 = ___"),
        dict(q=wq("Count the dots.", rect_array(3, 4, gap=40), "{B} dots"), a="12", slide="How many dots? 3 rows of 4."),
    ],
    intro=dict(
        vocab=[("square number", "a number times itself, like 3 × 3 = 9"), ("cube number", "a number times itself, then times itself again, like 2 × 2 × 2 = 8"),
               ("squared", "² means times itself: 3² = 3 × 3")],
        svg=side(sq_array(3, size=170), cube_stack(2, size=170), gap=60),
        rule="To square, multiply the number by itself. To cube, multiply by itself, then by itself again.",
        stem="___ squared is ___ × ___ = ___. ___ cubed is ___ × ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 4 squared.", svg=sq_array(4, size=190), work=big("4² = 4 × 4 = {B}"), a="16",
             notes="4 rows of 4 make a full square: 16 dots. 4² means 4 × 4, not 4 × 2."),
        dict(prompt="Find 2 cubed.", svg=cube_stack(2, size=180), work=big("2³ = 2 × 2 × 2 = {B}"), a="8",
             notes="2 × 2 = 4 cubes in a layer, 2 layers: 8 cubes. 2³ is not 2 × 3."),
        dict(prompt="Find 3 cubed.", svg=cube_stack(3, size=200), work=big("3³ = 3 × 3 × 3 = {B}"), a="27",
             notes="3 × 3 = 9 in a layer. 3 layers: 9 × 3 = 27."),
    ],
    wedo=[
        dict(prompt="Is 9 a square number? Circle Yes or No.", svg=sq_array(3, size=170), work=choices(["Yes", "No"]),
             a="Yes. 3 × 3 = 9 makes a full square.", notes="9 dots make a full 3 by 3 square."),
        dict(prompt="Find 5² and 5³.", work=big("5² = {B}") + big("5³ = {B}"), a="25 and 125",
             notes="5 × 5 = 25. Then 25 × 5 = 125."),
        dict(prompt="Tiny says: “3² = 6.” Circle True or False.", work=TF, a="False. 3² = 3 × 3 = 9.",
             notes="Tiny did 3 × 2. Squared means times itself. Build a 3 by 3 square: 9."),
        dict(wide=True, prompt="Which are square numbers? Circle all that apply.", work=mc(["1", "8", "36", "50"]), a="a) 1 and c) 36",
             notes="1 × 1 = 1, 6 × 6 = 36. 8 and 50 are not a number times itself."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 6 squared.", svg=sq_array(6, size=200), work=big("6² = {B}"), a="36"),
        dict(stars=1, prompt="Complete.", work=big("7² = 7 × 7 = {B}") + big("10² = {B}"), a="49 and 100"),
        dict(stars=1, prompt="Find 4 cubed.", svg=cube_stack(4, size=200), work=big("4³ = 4 × 4 × 4 = {B}"), a="64"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=big("3² {B} 2³") + big("4² {B} 2⁴"), a="9 > 8 · 16 = 16"),
        dict(stars=2, wide=True, prompt="Which are cube numbers? Circle all that apply.", work=mc(["1", "9", "27", "100"]), a="a) 1 and c) 27"),
        dict(stars=2, prompt="What is 2³? Circle 1 answer.", work=mc(["5", "6", "8", "9"]), a="c) 8"),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="1. Find 10² and 10³. 2. Find the difference.",
             a="100 and 1,000. 1,000 − 100 = 900."),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="Find the square numbers between 100 and 200. Explain how you know.",
             a="121 (11²), 144 (12²), 169 (13²), 196 (14²)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=big("8² = {B}") + big("3³ = {B}"), a="64 and 27"),
        dict(wide=True, prompt="Circle True or False: 2³ = 6. Explain.", work=TF + fr("because {B}"), a="False. 2³ = 2 × 2 × 2 = 8."),
    ],
)
L["student_intro"] = "In this lesson we will find square numbers and cube numbers."
finish_warm(L, WARM4, "Multiplication chart for boxes 1, 2 and 4; a list of factors for box 3.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 6 · Square and cube numbers"
L["guide_url"] = "https://drive.google.com/file/d/1JKm15c5IBbq7gbojMmKTL-yfLezdi2sy/view"
L["guide"] = guide(
    one="A square number is a number times itself (n²) and a cube number is a number times itself and then times itself again (n³): “To square, multiply the number by itself. To cube, multiply by itself and then by itself again.”",
    dnm="2³ is 2 × 2 × 2 = 8, not 2 × 3. 3² is 9, not 6. 1 is both a square and a cube number.",
    model="An n by n dot array for a square; an n by n by n stack of cubes for a cube. The shape names the operation.",
    avoid="Reading 2³ as 2 × 3. The volume formula (next term).",
    strands=["multiplication (fluency)", "multiplication (last week)", "prime numbers (last month)", "multiplying 3 numbers (last term)"],
    checks=["4 × 4 = 16.", "2 × 2 × 2 = 8.", "3 rows of 4 = 12."],
    gate="if a student cannot work out 2 × 2 × 2 or 9 × 9, stop and secure the products with an array or cubes first.",
    vocab=[("square number", "a number times itself, like 3 × 3 = 9"), ("cube number", "a number times itself, then times itself again, like 2 × 2 × 2 = 8"),
           ("squared", "² means times itself: 3² = 3 × 3")],
    words=["“How do you square a number? How do you cube it?”", "“Does it build a full square? A solid cube?”",
           "“Read 2³. Is that 2 × 3? Show me why not.”", "“Which is greater, the square or the cube?”"],
    routine="Read it, build it (square or cube), say the structure, calculate, justify.",
    route=["Build a square: 3 × 3 = 9, 4 × 4 = 16.", "Say “squared”; write 3².", "Build a cube: 2 × 2 × 2 = 8.",
           "Say “cubed”; write 2³; it is not × 3.", "Compare: 10² and 10³; sort numbers."],
    ido_watch=["<b>4² = 8:</b> “Build 4 rows of 4. Count: 16.”", "<b>2³ = 6:</b> “Build the 2 by 2 by 2 cube: 8 cubes.”"],
    talk="Partner A builds the array or cube; partner B writes it with ² or ³ and reads it aloud. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Squared means times itself.”", "<b>Says 1 is not square:</b> “1 × 1 = 1.”"],
    stuck="Build 2² then 2³ side by side with cubes, then return to the problem's number.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and the multiplication chart on the tables.",
    skip="Protect: square and cube small numbers with the notation. Leave the ★★★ problems until n² and n³ are secure.",
    exits=["8² = 64 and 3³ = 27: calculates squares and cubes.", "2³ is not 6: rejects the × 3 error."],
    show="Show 3² = 6 and 2³ = 6. “What went wrong? Build them.” (9 and 8.)",
    stems="“To square a number, you multiply the number by itself.” “To cube a number, you multiply by itself and then by itself again.” “I know ___ is a square number because ___.”",
    support="Interlocking cubes, counters, squared paper, multiplication chart, array and volume tools.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: square number, cube number, squared.",
                      point="The names come from the shapes: n × n dots make a square, n × n × n cubes make a solid cube, so 3² is 9, not 6.",
                      ell="Draw a square in the air: “squared”. Shape a cube with two hands: “cubed”. Students echo “3 squared”.",
                      student="“3 squared is 3 × 3 = 9.” Choral, partner, alone.",
                      tier2="Build the array with counters and the cube with interlocking cubes before writing.",
                      watch="Students who multiply by 2 or 3. Response: “Build it. Count.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply a number by itself.", "4 rows of 4 make 16.", ["4 × 4.", "Count in 4s: 4, 8, 12, 16.", "Write 16."],
          "Frame: “4 times 4 is 16.”", "Multiplication chart.", "Writing 8. Response: “4 times 4, not 4 + 4.”", tools=[MC(4)]),
        N("In this problem we multiply 3 numbers.", "2 × 2 = 4, then 4 × 2 = 8.", ["2 × 2 = 4.", "4 × 2 = 8.", "Write 8."],
          "Frame: “2 times 2 times 2 is 8.”", "Cubes.", "Writing 6. Response: “Multiply 2 numbers first.”", tools=[VOL(2)]),
        N("In this problem we count an array.", "3 rows of 4 is 12.", ["Count the rows: 3.", "4 in each row.", "3 × 4 = 12."],
          "Frame: “3 rows of 4 is 12.”", "Counters in rows.", "Writing 7. Response: “Rows times columns.”",
          stuck="Gate: if the products are not secure, build them with cubes first.", tools=[ARR(3, 4)]),
    ],
    "ido": [
        N("In this problem we square 4.", "4 rows of 4 dots make a full square, so 4² = 16. The small 2 means times itself.",
          ["Build 4 rows of 4.", "4 × 4 = 16.", "Write 4² = 16."], "Draw a square in the air: “4 squared”.", "Counters on squared paper.",
          "Writing 8. Response: “Squared means times itself.”", say="“Does it build a full square?”", student="“4 squared is 4 × 4 = 16.”", tools=[ARR(4, 4)]),
        N("In this problem we cube 2.", "2 × 2 = 4 cubes in a layer; 2 layers: 8. The small 3 means 3 twos multiplied.",
          ["Build a layer: 2 × 2 = 4.", "Add a layer: 4 × 2 = 8.", "Write 2³ = 8."], "Shape a cube with hands: “2 cubed”.", "Interlocking cubes.",
          "Writing 6. Response: “Not 2 × 3. Build it.”", tools=[VOL(2)]),
        N("In this problem we cube 3.", "3 × 3 = 9 in a layer, 3 layers: 27.", ["Layer: 3 × 3 = 9.", "3 layers: 9 × 3 = 27.", "Write 3³ = 27."],
          "Frame: “3 cubed is 27.”", "Build one layer, then stack.", "Writing 9. Response: “How many layers?”", tools=[VOL(3)]),
    ],
    "wedo": [
        N("In this problem we test a square number.", "9 dots make a full 3 by 3 square, so 9 is square.", ["Make 3 rows of 3.", "Full square: Yes."],
          "Frame: “9 is a square number because 3 × 3 = 9.”", "Counters.", "Saying No. Response: “Can you make a full square?”", tools=[ARR(3, 3)]),
        N("In this problem we square and cube 5.", "5 × 5 = 25; 25 × 5 = 125.", ["5² = 5 × 5 = 25.", "5³ = 25 × 5 = 125."],
          "Partner A says the multiplication; B writes.", "Multiplication chart.", "Writing 10 and 15. Response: “Times itself.”", tools=[MC(5)]),
        N("In this problem we check Tiny.", "Tiny did 3 × 2. 3² = 3 × 3 = 9, so False.", ["Build 3 by 3.", "Count: 9.", "Circle False."],
          "Frame: “Tiny is wrong because 3² means 3 × 3.”", "Counters.", "Circling True. Response: “Build it.”", tools=[ARR(3, 3)]),
        N("In this problem we circle all the square numbers.", "1 = 1 × 1 and 36 = 6 × 6; 8 and 50 are not.", ["Test each: is it a number times itself?", "Circle 1 and 36."],
          "Read: “circle ALL”.", "List 1², 2², 3², ... up to 7².", "Missing 1. Response: “1 × 1 = 1.”", tools=[MC(6)]),
    ],
    "youdo": [
        N("In this problem we square 6.", "6 rows of 6: 36.", ["1. 6 × 6.", "2. Write 36."], "Frame: “6 squared is 36.”", "Count the rows.",
          "Writing 12. Response: “Times itself.”", tell="“Squared: times itself.”", tools=[ARR(6, 6)]),
        N("In this problem we square 7 and 10.", "7 × 7 = 49; 10 × 10 = 100.", ["1. 7 × 7.", "2. 10 × 10."], "Frame: “10 squared is 100.”", "Multiplication chart.",
          "Writing 14 or 20. Response: “Times itself.”", tell="“Use the chart.”", tools=[MC(7)]),
        N("In this problem we cube 4.", "4 × 4 = 16 in a layer, 4 layers: 64.", ["1. 4 × 4 = 16.", "2. 16 × 4 = 64."], "Frame: “4 cubed is 64.”", "Volume tool.",
          "Writing 12. Response: “Not × 3.”", tell="“Multiply 2 numbers, then the third.”", tools=[VOL(4)]),
        N("In this problem we compare.", "★★ 3² = 9 and 2³ = 8: 9 > 8. 4² = 16 and 2⁴ = 2 × 2 × 2 × 2 = 16: equal.", ["1. Work out each side.", "2. Compare.", "3. Write the sign."],
          "Frame: “9 is greater than 8.”", "Cubes.", "Comparing 3 × 2 with 2 × 3. Response: “Work out each power first.”", tell="“Work out both sides first.”", tools=[MC(4)]),
        N("In this problem we circle all the cube numbers.", "★★ 1 = 1 × 1 × 1 and 27 = 3 × 3 × 3.", ["1. List 1³, 2³, 3³, 4³.", "2. Circle 1 and 27."],
          "Read: “circle ALL”.", "List cubes: 1, 8, 27, 64.", "Circling 9 (a square). Response: “Is 9 a cube?”", tell="“There can be more than 1 answer.”", tools=[VOL(3)]),
        N("In this problem we circle 1 answer.", "★★ 2³ = 2 × 2 × 2 = 8.", ["1. 2 × 2 = 4.", "2. 4 × 2 = 8.", "3. Circle c)."], "Read each choice aloud.", "Cubes.",
          "Circling 6. Response: “Not 2 × 3.”", tell="“Watch for the × 3 trap.”", tools=[VOL(2)]),
        N("In this problem we compare a square and a cube.", "★★★ 10² = 100, 10³ = 1,000; difference 900.", ["1. 10 × 10 = 100.", "2. 100 × 10 = 1,000.", "3. 1,000 − 100 = 900."],
          "Frame: “The cube is 900 more than the square.”", "Place value chart.", "Writing 20 and 30. Response: “Times itself.”", tell="“Show each step on the grid.”",
          reveals="Compares square and cube. Skip if overloaded.", tools=[{"k": "pvchart", "digits": 1000}]),
        N("In this problem we find squares in a range.", "★★★ 10² = 100 and 15² = 225, so try 11, 12, 13, 14: 121, 144, 169, 196.", ["1. 10² = 100.", "2. Try 11², 12², 13², 14².", "3. Stop before 200.", "4. Explain."],
          "Frame: “___ is a square number because ___ × ___ = ___.”", "Calculator check or the column method.", "Including 100 or 225. Response: “Between 100 and 200.”",
          tell="“Start at 11 and go up.”", reveals="Reasons with squares. Skip if overloaded.", tools=[{"k": "column", "op": "x", "a": 13, "b": 13}]),
    ],
    "exit": [
        N("In this problem we square and cube.", "8 × 8 = 64; 3 × 3 × 3 = 27.", ["Square 8.", "Cube 3."], "Read the problem aloud.", "Allow the chart.",
          "Writing 16 or 9. Note it for tomorrow.", reveals="64 and 27. Calculates squares and cubes."),
        N("In this problem we explain.", "2³ = 8, not 6.", ["Decide.", "Explain."], "Read the problem aloud.", "Allow a sentence frame.",
          "Circling True. Note it for tomorrow.", reveals="False. Rejects the × 3 error."),
    ],
})
finish(L)
