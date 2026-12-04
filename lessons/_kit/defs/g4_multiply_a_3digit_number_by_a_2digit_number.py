"""Grade 4 · Multiply a 3-digit number by a 2-digit number (G4 W32).
Sources: WRM Year 5 Spring Block 1 (Multiplication and division B) Step 4 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Long multiplication works like 2-digit × 2-digit with a longer top number:
multiply by the ones (123 × 3 = 369), then by the tens with a 0 placeholder (123 × 20 = 2,460), then add (2,829).
Estimate to check; spot the missing placeholder. Pictures: a place value column grid (TTh Th H T O) with each partial
product labeled. Simplified for Grade 4 (SPED / ELL). Test formats practised: the column method, 4-option multiple
choice (estimate), compare with &lt; &gt; =, True / False, a 2-step money word problem with its own working grid,
"Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, cg,
                        MC_T, PV_T, COL_T, GRID_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"


def LM(a, b, r1, r2, tot, n=4):
    """long multiplication grid: a × b, the ones row, the tens row, the total (strings; '?' = write-in boxes)."""
    return cg([str(a), str(b), r1, r2, tot], n=n, op={1: "×"}, lines=(1, 3), cw=54, rh=54, fs=34,
              side={2: f"{a} × {b % 10}", 3: f"{a} × {b // 10 * 10}"})


WARM4 = [
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(wq("Complete.", None, "1 foot = {B} inches"), "12", "1 foot = ___ inches", "Customary units", "last week"),
    Wm(wq("Complete.", None, "Angles on a straight line add to {B}°"), "180", "Angles on a straight line add to ___°.", "Angles", "last month"),
    Wm(wq("A square has 5 cm sides. Find the perimeter.", None, "{B} cm"), "20", "Perimeter of a square with 5 cm sides = ___ cm", "Perimeter", "last term"),
]

L = dict(
    id="G4_Multiply_a_3_digit_number_by_a_2_digit_number", warm_h=30, check_h=46,
    tools=["column", "pvchart", "multchart", "grid"],
    grade="Grade 4",
    title="Multiply a 3-digit number by a 2-digit number",
    ican="I can multiply a 3-digit number by a 2-digit number: the ones row, the tens row, then add.",
    ccss="5.NBT.B.5",
    wrm="WRM Year 5 · Spring Block 1 · Step 4",
    prereq=[
        calc("123 × 3 =", "369", "Multiply by 1 digit", "check"),
        calc("12 × 40 =", "480", "Multiply by tens", "check"),
        calc("369 + 2,460 =", "2,829", "Add", "check"),
    ],
    intro=dict(
        vocab=[("partial product", "the answer for one row: 123 × 3 = 369"), ("placeholder", "a 0 in the ones when we multiply by tens"),
               ("estimate", "a close answer from rounded numbers: 100 × 20 = 2,000")],
        svg=LM(123, 23, "369", "2460", "2829"),
        rule="Multiply by the ones. Write a 0 placeholder, then multiply by the tens. Add the 2 rows.",
        stem="___ × ___ = ___. ___ × ___ tens = ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 123 × 23. Use the column method.", svg=LM(123, 23, "???", "????", "????"), work="",
             a="369 + 2,460 = 2,829", notes="Ones row: 123 × 3 = 369. Tens row: we multiply by 20, so write 0 first; 123 × 2 = 246: 2,460. Add: 2,829."),
        dict(prompt="Find 326 × 32. Estimate first.", svg=LM(326, 32, "???", "????", "?????", n=5),
             work=fr("Estimate: 300 × 30 = {B}"), a="9,000; 652 + 9,780 = 10,432",
             notes="Estimate: 300 × 30 = 9,000. Ones row: 326 × 2 = 652. Tens row: 0, then 326 × 3 = 978: 9,780. Add: 10,432. Close to 9,000."),
    ],
    wedo=[
        dict(prompt="Find 214 × 32. Complete the column method.", svg=LM(214, 32, "???", "????", "????"), work="", a="428; 6,420; 6,848"),
        dict(prompt="Circle True or False.", work=big("516 × 42 = (516 × 2) + (516 × 40)") + TF, a="True: the ones row plus the tens row."),
        dict(prompt="Brett says: “132 × 21 = 396.” Circle True or False. Find the answer.", work=TF + fr("132 × 21 = {B}"),
             a="False. Brett forgot the 0: 132 + 2,640 = 2,772."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 112 × 23. Complete the column method.", svg=LM(112, 23, "???", "????", "????"), work="", a="336; 2,240; 2,576"),
        dict(stars=1, prompt="Find 243 × 12. Complete the column method.", svg=LM(243, 12, "???", "????", "????"), work="", a="486; 2,430; 2,916"),
        dict(stars=1, prompt="Find the answer.", work=big("321 × 13 ="), calc=True, a="4,173"),
        dict(stars=2, prompt="Circle the best estimate for 181 × 24.", work=mc(["400", "4,000", "40,000", "400,000"]), a="b) 4,000 (200 × 20)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=fr("181 × 24 {B} 112 × 63"), a="&lt; (4,344 &lt; 7,056)"),
        dict(stars=2, prompt="A field is 128 m long and 73 m wide. Find the area.", work=fr("{B} square meters"), a="9,344 square meters", multistep=True),
        dict(stars=3, prompt="A trip costs QR 125 for each student. 24 students go. The school pays QR 1,000. The parents pay the rest. Find how much the parents pay.",
             work=frs("125 × 24 = QR {B}", "QR {B} − QR 1,000 = QR {B}"), a="QR 3,000; QR 2,000", multistep=True),
        dict(stars=3, prompt="Explain why we write a 0 in the tens row of 345 × 23.", work=frs("345 × 2 = {B}", "345 × 20 = {B}"),
             a="690; 6,900. We multiply by 2 TENS, so the answer is tens: the 0 holds the ones place.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 231 × 13. Complete the column method.", svg=LM(231, 13, "???", "????", "????"), work="", a="693; 2,310; 3,003"),
        dict(wide=True, prompt="Find the answer.", work=big("214 × 21 ="), calc=True, a="4,494"),
    ],
)
L["student_intro"] = "In this lesson we will multiply a 3-digit number by a 2-digit number. We do the ones row, the tens row, then add."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion card for box 2, a protractor picture for box 3 and a ruler for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 4 · Multiply a 3-digit number by a 2-digit number"
L["guide"] = guide(
    one="3-digit × 2-digit long multiplication works like 2-digit × 2-digit with a longer top number: “First I multiply by the ones, then by the tens; the tens row needs a 0 placeholder.”",
    dnm="the tens row is × TENS: write the 0 placeholder first (123 × 20 = 2,460, not 246). Estimate to check.",
    model="A place value column grid with the 2 partial products labeled (123 × 3, 123 × 20) and an estimate beside it.",
    avoid="“Add a zero” as a trick (say “× 2 tens, so the answer is tens”); skipping the estimate; 4-digit × 2-digit (next step).",
    strands=["multiply (fluency)", "customary units (last week)", "angles (last month)", "perimeter (last term)"],
    checks=["123 × 3 = 369.", "12 × 40 = 480.", "369 + 2,460 = 2,829."],
    gate="if 3-digit × 1-digit is not secure (123 × 3), practice the short method first.",
    vocab=[("partial product", "the answer for one row"), ("placeholder", "a 0 in the ones for the tens row"), ("estimate", "a close answer from rounded numbers")],
    words=["“Multiply by the ones.”", "“Now the tens: why the 0?”", "“Add the 2 rows. Is it close to the estimate?”"],
    routine="Estimate, ones row, 0 placeholder, tens row, add, compare with the estimate.",
    route=["123 × 23: 369, 2,460, 2,829.", "326 × 32: estimate 9,000; 652 + 9,780 = 10,432.", "214 × 32 together.",
           "Ones row + tens row is the same as (516 × 2) + (516 × 40).", "Brett forgot the placeholder."],
    ido_watch=["<b>No placeholder (246 for 123 × 20):</b> “We multiply by 2 TENS. Ones place: 0.”", "<b>Forgets the carried digit:</b> “Add the small digit.”"],
    talk="Partner A does the ones row, partner B the tens row with the placeholder, both add and check the estimate.",
    wedo_watch=["<b>Agrees with Brett:</b> “Estimate: 100 × 20 = 2,000. Is 396 close?”", "<b>Says False for the parentheses:</b> “Point to each row.”"],
    stuck="Write the 2 rows as separate calculations first (214 × 2 and 214 × 30), then put them in the grid.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and multiplication charts on the tables.",
    skip="Protect: the column grids (★). Leave the money word problem and Explain until the method is secure.",
    exits=["693, 2,310, 3,003. Shows: ones row, placeholder, tens row, add.", "4,494. Shows: the method on grid paper."],
    show="True or False: “516 × 42 = (2 × 516) + (516 × 40)?” (True: those are the ones row and the tens row.)",
    stems="“___ × ___ ones = ___.” “___ × ___ tens = ___, so I write a 0 first.” “___ + ___ = ___.” “My estimate was ___.”",
    support="Grid paper (8 mm), place value headings, a multiplication chart, place value counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partial product, placeholder, estimate.",
                      point="23 is 3 ones and 2 tens, so 123 × 23 is 123 × 3 plus 123 × 20. Each row is one partial product.",
                      ell="Point to each row and say its label: “123 × 3”, “123 × 20”. Students echo.",
                      student="“123 × 3 = 369. 123 × 20 = 2,460. I add: 2,829.” Rehearse: choral, partner, on your own.",
                      tier2="Write the 2 partial products as separate sums first. Use grid paper for columns.",
                      watch="Students who forget the placeholder. Response: “We multiply by 2 tens. The answer is tens.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 1 digit.", "3 × 3 = 9, 20 × 3 = 60, 100 × 3 = 300: 369.", ["Ones, tens, hundreds."], "Frame: “123 × 3 = ___.”",
          "Place value counters.", "Writing 3,69. Response: “Line up the columns.”", stuck="Gate: if this is not secure, practice the short method first.",
          tools=[COL_T("×", "123", "3")]),
        N("In this problem we multiply by tens.", "12 × 4 = 48, so 12 × 4 tens = 48 tens = 480.", ["12 × 4 = 48.", "48 tens = 480."],
          "Frame: “12 × 4 tens = ___ tens.”", "Place value chart.", "Writing 48. Response: “48 tens.”", tools=[PV_T(480, ["H", "T", "O"])]),
        N("In this problem we add 2 rows.", "369 + 2,460 = 2,829.", ["Line up the columns.", "Add."], "Frame: “___ + ___ = ___.”",
          "Grid paper.", "Misaligned columns. Response: “Ones under ones.”", tools=[COL_T("+", "369", "2460")]),
    ],
    "ido": [
        N("In this problem we multiply 123 × 23.", "23 = 3 ones + 2 tens, so 123 × 23 = 123 × 3 + 123 × 20 = 369 + 2,460 = 2,829.",
          ["Ones row: 123 × 3 = 369.", "Write 0 in the ones.", "Tens row: 123 × 2 = 246, so 2,460.", "Add: 2,829."],
          "Point to the side labels as you say them.", "Grid paper with place value headings.", "Writing 246 in the tens row. Response: “× 2 tens. Write the 0.”",
          say="“Why the 0?”", tools=[COL_T("×", "123", "23")]),
        N("In this problem we estimate, then multiply.", "300 × 30 = 9,000 is close to 10,432, so the answer makes sense.",
          ["Estimate: 300 × 30 = 9,000.", "Ones row: 652.", "0, then tens row: 9,780.", "Add: 10,432."], "Frame: “My estimate was ___.”",
          "Write the estimate in a box first.", "Forgetting to carry (6 × 2 = 12). Response: “Write 2, carry 1.”", student="“It is close to my estimate.”",
          tools=[COL_T("×", "326", "32")]),
    ],
    "wedo": [
        N("In this problem we complete the column method.", "214 × 2 = 428; 214 × 30 = 6,420; 6,848.", ["Ones row.", "0 placeholder.", "Tens row.", "Add."],
          "Partners say the row labels.", "Grid paper.", "Writing 642. Response: “× 3 tens.”", tools=[COL_T("×", "214", "32")]),
        N("In this problem we check a statement.", "516 × 42 = 516 × 2 + 516 × 40: exactly the ones row and the tens row. True.",
          ["42 = 2 + 40.", "Ones row: 516 × 2.", "Tens row: 516 × 40.", "Circle True."], "Frame: “It is true because ___.”",
          "Point to each row of a grid.", "Circling False. Response: “What is 42 made of?”", tools=[COL_T("×", "516", "42")]),
        N("In this problem we spot Brett's mistake.", "Brett added 132 + 264: no placeholder. 132 × 20 = 2,640, so 132 + 2,640 = 2,772.",
          ["Estimate: 100 × 20 = 2,000.", "396 is too small.", "132 + 2,640 = 2,772."], "Frame: “Brett forgot ___.”", "Grid paper.",
          "Agreeing. Response: “Is 396 close to the estimate?”", tools=[COL_T("×", "132", "21")]),
    ],
    "youdo": [
        N("In this problem we complete the column method.", "336 + 2,240 = 2,576.", ["Ones row: 112 × 3.", "0, tens row: 112 × 2.", "Add."],
          "Frame: “112 × 3 = ___.”", "Grid paper.", "Writing 224 in the tens row. Response: “Write the 0.”", tell="“Ones row first.”", tools=[COL_T("×", "112", "23")]),
        N("In this problem we complete the column method.", "486 + 2,430 = 2,916.", ["Ones row: 243 × 2.", "0, tens row: 243 × 1.", "Add."],
          "Frame: “243 × 10 = ___.”", "Grid paper.", "Writing 243 in the tens row. Response: “× 1 ten = 2,430.”", tell="“The tens row needs a 0.”",
          tools=[COL_T("×", "243", "12")]),
        N("In this problem we multiply on grid paper.", "963 + 3,210 = 4,173.", ["Ones row.", "0, tens row.", "Add."], "Frame: “321 × 13 = ___.”",
          "Grid paper with headings.", "Writing 1,284. Response: “Write the 0 in the tens row.”", tell="“Estimate: 300 × 10.”", tools=[COL_T("×", "321", "13")]),
        N("In this problem we estimate.", "181 is about 200, 24 is about 20: 200 × 20 = 4,000.", ["Round each number.", "Multiply.", "Circle b)."],
          "Frame: “___ is about ___.”", "Number line for rounding.", "Circling 40,000. Response: “2 × 2 = 4; how many zeros in 200 × 20?”", tell="“Round first.”",
          tools=[MC_T(2)]),
        N("In this problem we compare 2 products.", "181 × 24 = 4,344; 112 × 63 = 7,056. 4,344 &lt; 7,056.", ["Estimate each: 4,000 and 6,000.", "Compare."],
          "Frame: “___ is less than ___.”", "Grid paper.", "Comparing only the first numbers. Response: “Estimate both.”", tell="“Estimate first.”",
          tools=[COL_T("×", "181", "24"), COL_T("×", "112", "63")]),
        N("In this problem we find an area.", "Area = length × width: 128 × 73 = 384 + 8,960 = 9,344 square meters.", ["128 × 3 = 384.", "128 × 70 = 8,960.", "Add."],
          "Pre-teach “area”, “square meters”. Frame: “The area is ___ square meters.”", "Draw the rectangle.", "Adding 128 + 73. Response: “Area: multiply.”",
          tell="“Area: length × width.”", tools=[COL_T("×", "128", "73")]),
        N("In this problem the parents pay the rest.", "125 × 24 = 3,000; 3,000 − 1,000 = 2,000. The parents pay QR 2,000.", ["125 × 24 = 3,000.", "3,000 − 1,000 = 2,000.", "Write QR 2,000."],
          "Pre-teach “the rest”. Frame: “The parents pay QR ___.”", "A bar model: 3,000 split into 1,000 and ?.", "Stopping at 3,000. Response: “The school paid some.”",
          tell="“2 steps: multiply, then subtract.”", reveals="Long multiplication in a 2-step story. Skip if overloaded.", tools=[COL_T("×", "125", "24")]),
        N("In this problem we explain the placeholder.", "20 = 2 × 10, so 345 × 20 = 345 × 2 × 10 = 6,900. × 10 makes every digit worth 10 times more, so the ones place is 0.",
          ["20 = 2 × 10.", "345 × 2 = 690.", "690 × 10 = 6,900."], "Frame: “We multiply by tens, so ___.”", "Place value chart: move 690 one place left.",
          "Saying “we just add a zero”. Response: “Why is the ones place empty?”", tell="“Think: 2 tens.”", reveals="Explains the placeholder with place value. Skip if overloaded.",
          tools=[PV_T(6900, ["Th", "H", "T", "O"])]),
    ],
    "exit": [
        N("In this problem we use the column method.", "693 + 2,310 = 3,003.", ["Ones row, 0, tens row, add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 924 (no placeholder). Note it.", reveals="Ones row, placeholder, tens row, add."),
        N("In this problem we multiply on grid paper.", "214 + 4,280 = 4,494.", ["Ones row, 0, tens row, add."], "Read the question aloud.", "Read aloud.",
          "Writing 642. Note it.", reveals="The method on grid paper."),
    ],
})


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


_C5 = ["TTh", "Th", "H", "T", "O"]


def LMS(a, b):
    """support card for long multiplication a × b (b 2-digit), with the problem's own rows."""
    t, o = b // 10, b % 10
    p1, p2 = a * o, a * t * 10
    return SUP([f"Build {a} with base 10 or place value counters.", f"Make {o} copies: the ones row, {p1:,}.",
                f"Make {t} copies, then make every piece 10 times bigger: the tens row, {p2:,}.", f"Put both rows together: {a * b:,}."],
               [f"Draw an area model: {a} on top, {t * 10} and {o} at the side.", f"{a} × {o} = {p1:,}; {a} × {t * 10} = {p2:,}.", f"Add: {p1:,} + {p2:,} = {a * b:,}."],
               f"“{b} is {t} tens and {o} ones. The tens row is worth tens, so the ones place holds a 0.”",
               [COL_T("×", str(a), str(b)), PV_T(p2, _C5)])


add_support(L, {
    "prereq": [
        SUP(["Build 123 three times with base 10.", "Count: 3 flats, 6 rods, 9 cubes: 369."], ["Area model: 100, 20 and 3 on top, 3 at the side.", "300 + 60 + 9 = 369."], "“3 groups of 123.”", [COL_T("×", "123", "3"), PV_T(369, ["H", "T", "O"])]),
        SUP(["Make 12 × 4 = 48 with cubes.", "Swap every cube for a rod (a ten): 48 tens = 480."], ["Draw 48 on a place value chart.", "Arrows: each digit moves 1 place left."], "“12 × 4 tens is 48 tens.”", [PV_T(480, ["H", "T", "O"]), MC_T(4)]),
        SUP(["Build 369 and 2,460 with place value counters.", "Join the columns; exchange 10 ones for 1 ten.", "Count: 2,829."], ["Draw a number line from 2,460.", "Jump +300, +60, +9: 2,829."], "“Ones with ones, tens with tens.”", [COL_T("+", "369", "2460"), PV_T(2829, ["Th", "H", "T", "O"])]),
    ],
    "ido": [LMS(123, 23), LMS(326, 32)],
    "wedo": [LMS(214, 32),
             SUP(["Build 516 × 42 as 2 groups of 516 and 40 groups of 516 (4 tens of groups).", "The 2 parts are the 2 rows."], ["Draw an area model: 516 on top, 40 and 2 at the side.", "Label the parts 516 × 40 and 516 × 2."],
                 "“42 is 40 and 2, so the 2 rows are × 2 and × 40.”", [COL_T("×", "516", "42")]),
             SUP(["Build 132 once: the ones row (132).", "Build 132 twice and make it 10 times bigger: 2,640.", "Together: 2,772, not 396."], ["Draw the area model: 132 by 20 and 1.", "Estimate: 100 × 20 = 2,000. 396 is far too small."],
                 "“Brett did 2 × 132, but the 2 is 2 tens.”", [COL_T("×", "132", "21"), PV_T(2640, _C5)])],
    "youdo": [LMS(112, 23), LMS(243, 12), LMS(321, 13),
              SUP(["Find 181 on a number line: near 200. 24 is near 20.", "2 × 2 = 4, so 2 hundreds × 2 tens = 4 thousands."], ["Draw a rectangle 200 by 20.", "Its area: 4,000."], "“Round each number, then multiply.”",
                  [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [181]}, MC_T(2)]),
              SUP(["Work out 181 × 24 and 112 × 63 on grid paper.", "Build both answers on place value charts.", "Compare the thousands: 4 &lt; 7."], ["Estimate: 200 × 20 = 4,000 and 100 × 60 = 6,000.", "Mark 4,344 and 7,056 on a number line."],
                  "“Find both products, then compare.”", [COL_T("×", "181", "24"), COL_T("×", "112", "63")]),
              SUP(["Draw the field on squared paper as a rectangle 128 by 73 (1 square = 1 m, or a smaller sketch).", "Split it: 128 by 70 and 128 by 3.", "8,960 + 384 = 9,344."], ["Area model: 128 on top, 70 and 3 at the side.", "Add the 2 parts."],
                  "“Area is length × width: the squares that cover the field.”", [COL_T("×", "128", "73"), GRID_T(13, 8)]),
              SUP(["Count out QR 125 for each of 24 students with play notes: QR 3,000.", "Take away the school's QR 1,000.", "QR 2,000 is left for the parents."], ["Draw a bar of 3,000.", "Split it into 1,000 (school) and ? (parents)."],
                  "“First the total cost, then the part the parents pay.”", [COL_T("×", "125", "24"), {"k": "barmodel", "mode": "partwhole", "whole": 3000, "parts": [1000, "?"], "unit": "QR"}]),
              SUP(["Build 345 twice: 690.", "Make every counter 10 times bigger: 6,900.", "The ones column is empty: we write 0."], ["Draw 690 on a place value chart.", "Arrows: each digit moves 1 place left."],
                  "“× 20 is × 2, then × 10. The digits move; the 0 holds the ones place.”", [PV_T(6900, ["Th", "H", "T", "O"])])],
    "exit": [LMS(231, 13), LMS(214, 21)],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 7.", steps=["Find the 8 column on the multiplication chart.", "Read down to 7: 56.", "Write 56."],
         point="8 × 7 is double 4 × 7: 28 and 28 make 56.", ell="Frame: “8 times 7 is ___.”", tier2="Use an array of 8 rows of 7.",
         watch="Writing 54 or 63. Response: “4 × 7 = 28. Double it.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}],
         support=SUP(["Make 8 rows of 7 counters.", "Split into 2 halves of 4 rows: 28 and 28."], ["Draw an 8 by 7 array split in half.", "28 + 28 = 56."], "“8 sevens is double 4 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}])),
    _gd0(intro="In this box we recall how many inches are in 1 foot.", steps=["Look at a 1-foot ruler.", "Count the inches: 12.", "Write 12."],
         point="A foot ruler is marked in inches; 12 inches fill 1 foot.", ell="Frame: “1 foot is ___ inches.”", tier2="Count the inch marks on a ruler.",
         watch="Writing 10 or 100. Response: “Count the inches on the ruler.”", tools=[{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "ruler", "unit": "in", "length": 12}],
         support=SUP(["Hold a 12-inch ruler.", "Count the inch marks: 12."], ["Draw a 1-foot bar split into 12 inches."], "“12 inches make 1 foot.”", [{"k": "ruler", "unit": "in", "length": 12}])),
    _gd0(intro="In this box we recall the angles on a straight line.", steps=["A straight line is a half turn.", "A half turn is 180°.", "Write 180."],
         point="A full turn is 360°; a straight line is half a turn, so its angles add to 180°.", ell="Frame: “Angles on a straight line add to ___°.”", tier2="Open a paper fan flat.",
         watch="Writing 90 or 360. Response: “Is a straight line a quarter turn or a half turn?”", tools=[{"k": "angle", "deg": 180}],
         support=SUP(["Lay 2 rulers end to end in a straight line.", "Measure the angle with a protractor: 180°."], ["Draw a straight line with a ray from the middle.", "Write 2 angles that make 180°."], "“A straight line is half a turn: 180°.”", [{"k": "protractor", "deg": 180, "split": 60, "protractor": True}])),
    _gd0(intro="In this box we find the perimeter of a square with 5 cm sides.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5 = 20.", "Write 20."],
         point="Perimeter is the distance all the way around; a square has 4 sides of 5 cm, so 4 × 5 = 20 cm.", ell="Frame: “The perimeter is ___ cm.”", tier2="Walk a finger round the square.",
         watch="Writing 25 (area) or 10. Response: “Go all the way around: 4 sides.”", tools=[GRID_T(7, 7)],
         support=SUP(["Make the square with 4 straws of 5 cm.", "Lay the straws in a line: 20 cm."], ["Draw it on 1 cm grid paper.", "Count the edge lengths round: 20."], "“All the way around.”", [GRID_T(7, 7)])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: 3-digit x 2-digit is Grade 5 (5.NBT.B.5); Grade 4 multiplies up to 4-digit x 1-digit and 2-digit x 2-digit (4.NBT.B.5)."
