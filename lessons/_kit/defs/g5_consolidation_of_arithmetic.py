"""Grade 5 · Consolidation of arithmetic. End-of-year review (G5 W38), custom lesson (no WRM step), CCSS 5.OA.A.1.
Pulls the year's arithmetic together: the order of operations with parentheses (5.OA.A.1), column addition and
subtraction (whole numbers and decimals), long multiplication, division, adding fractions, and estimating to check.
Every bare calculation is an option A grid cell. Test formats practised: multiple choice, "circle all that apply",
True / False with "Explain", a multi-step word problem with its own working grid. Year build yb71."""
from defs._yb71 import big, N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, calc, mc, choices, cq

COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
GRID = {"k": "grid"}

WARM4 = [
    calc("6 × 8 =", "48", "Multiplication facts", "fluency"),
    calc("40 ÷ 4 =", "10", "Division facts", "last week"),
    Wm(wq("Circle the greater.") + choices(["0.45", "0.405", "equal"]), "0.45 (0.450 > 0.405)", "Which is greater: 0.45 or 0.405?", "Decimals", "last month"),
    calc("1/4 + 2/4 =", "3/4", "Add fractions", "last term"),
]

L = dict(
    id="G5_Consolidation_of_arithmetic", warm_h=30, check_h=46,
    tools=["column", "grid", "multchart", "numberline"],
    grade="Grade 5",
    title="Consolidation of arithmetic",
    ican="I can choose the right order and method to calculate.",
    ccss="5.OA.A.1",
    wrm="Custom end-of-year lesson · no WRM step",
    prereq=[
        calc("7 × 6 =", "42", "Multiplication facts", "check"),
        calc("400 − 125 =", "275", "Subtract", "check"),
        dict(q=wq("3 + 4 × 2. Circle the part we do first.") + choices(["3 + 4", "4 × 2"]), a="4 × 2", slide="3 + 4 × 2: which part first?"),
    ],
    intro=dict(
        vocab=[("parentheses", "( ): do the part inside first"), ("operation", "+, −, × or ÷"), ("estimate", "a close answer to check with")],
        rule="Parentheses first. Then × and ÷, left to right. Then + and −, left to right. Estimate first, then check.",
        stem="First I do ___ because ___. My estimate is ___.",
    ),
    ido=[
        cq("Find the value.", "(8 + 4) × 3 =", "36", notes="Parentheses first: 8 + 4 = 12. Then 12 × 3 = 36."),
        cq("Find the value.", "2,345 + 1,786 =", "4,131", notes="Line up the place values. 5 + 6 = 11: write 1, exchange 10 ones for 1 ten. Estimate: 2,300 + 1,800 = 4,100."),
        cq("Find the value.", "56 × 24 =", "1,344", notes="56 × 4 = 224. 56 × 20 = 1,120. 224 + 1,120 = 1,344. Estimate: 60 × 20 = 1,200."),
    ],
    wedo=[
        cq("Find the value.", "20 − (3 + 5) × 2 =", "4", notes="Parentheses: 8. Then × : 8 × 2 = 16. Then 20 − 16 = 4."),
        cq("Find the value.", "7.5 − 2.38 =", "5.12", notes="Write 7.5 as 7.50 so the places line up. 7.50 − 2.38 = 5.12."),
        dict(prompt="Hamad says: “6 + 4 × 5 = 50.” Circle True or False. Explain.", work=TF, a="False. Multiply first: 4 × 5 = 20, then 6 + 20 = 26."),
        dict(prompt="Circle the best estimate of 49 × 31.", work=mc(["150", "1,500", "15,000", "80"]), a="b) 1,500 (50 × 30)"),
    ],
    youdo=[
        cq("Find the value.", "3 × (5 + 2) =", "21", stars=1),
        cq("Find the value.", "4,503 − 2,178 =", "2,325", stars=1),
        cq("Find the value.", "342 × 6 =", "2,052", stars=1),
        cq("Find the value.", "864 ÷ 4 =", "216", stars=2),
        cq("Find the value.", "2/5 + 1/5 =", "3/5", stars=2),
        dict(stars=2, prompt="Circle all the expressions with a value of 24.", work=choices(["(2 + 4) × 4", "2 + 4 × 4", "48 ÷ (4 − 2)", "30 − 3 × 2"]),
             a="(2 + 4) × 4, 48 ÷ (4 − 2) and 30 − 3 × 2 (2 + 4 × 4 = 18)"),
        dict(stars=3, prompt="A school buys 28 boxes of 36 pencils. It gives out 450 pencils. How many pencils are left?", work=fr("{B} pencils"),
             a="558 (28 × 36 = 1,008; 1,008 − 450 = 558)", multistep=True),
        dict(stars=3, prompt="Write parentheses to make it true. Explain.", work=big("5 + 3 × 4 = 32"), multistep=True, a="(5 + 3) × 4 = 32. Without parentheses it is 17."),
        cq("Find the value.", "6.4 + 2.75 =", "9.15", stars=2),
        cq("Find the value.", "1,296 ÷ 6 =", "216", stars=2),
        dict(stars=3, prompt="A shop has 15 boxes of 24 cans. It sells 196 cans. How many cans are left?", work=fr("{B} cans"),
             a="164 (15 × 24 = 360; 360 − 196 = 164)", multistep=True),
    ],
    exit=[
        cq("Find the value.", "(6 + 9) ÷ 3 =", "5"),
        cq("Find the value.", "47 × 23 =", "1,081"),
    ],
)
L["student_intro"] = "In this lesson we will practice all 4 operations. We use the right order and check with an estimate."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.OA.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="We calculate in the right order and with an efficient method, then check with an estimate: “First I do ___ because ___. My estimate is ___.”",
    dnm="Parentheses first, then × and ÷, then + and −. Line up place values in columns (write 7.5 as 7.50). Estimate before and check after.",
    model="Column methods on squared paper, one digit in each square; parentheses circled in color before starting.",
    avoid="Working left to right without the order of operations. Lining up digits from the left. Skipping the estimate.",
    strands=["multiplication facts (fluency)", "division facts (last week)", "compare decimals (last month)", "add fractions (last term)"],
    checks=["7 × 6 = 42.", "400 − 125 = 275.", "In 3 + 4 × 2, multiply first."],
    gate="if students add before they multiply in 3 + 4 × 2, stop: circle the × part in color and do it first, then the rest.",
    vocab=[("parentheses", "( ): do the part inside first"), ("operation", "+, −, × or ÷"), ("estimate", "a close answer to check with")],
    words=["“What do we do first? Why?”", "“What is your estimate?”", "“Line up the ones. Where does the decimal point go?”", "“Is your answer close to the estimate?”"],
    routine="Circle the parentheses. Estimate. Choose the method. Calculate step by step. Check against the estimate.",
    route=["Order of operations with parentheses.", "Column addition with exchanging.", "Long multiplication: 2 rows, then add.",
           "Parentheses with 3 operations.", "Decimal subtraction: fill the empty place with 0.", "Estimate to choose the reasonable answer."],
    ido_watch=["<b>Does 8 + 4 × 3 = 20:</b> “The parentheses say: add first.”", "<b>Forgets the 0 in the tens row (56 × 20):</b> “We multiply by 20, not 2.”"],
    talk="Partner A says what to do first and why. Partner B estimates. Both calculate, then compare with the estimate.",
    wedo_watch=["<b>Agrees with Hamad (50):</b> “Which operation comes first?”", "<b>Writes 5.88 for 7.5 − 2.38:</b> “Write 7.50. Line up the tenths.”"],
    stuck="Give squared paper and a place value header (Th H T O . t h). Circle the first step in color.",
    indep="Check every student's first ★ problem within 2 minutes. Calculations are worked on the grid. Read word problems aloud.",
    skip="Protect: the order of operations and column + − ×. Leave the pencil problem (★★★ 7) and the parentheses puzzle (★★★ 8) until the order is secure.",
    exits=["(6 + 9) ÷ 3 = 5.", "47 × 23 = 1,081."],
    show="Show 6 + 4 × 5 with 2 answers: 50 and 26. “Which is right? How do you know?” 26: multiply first.",
    stems="“First I do ___ because ___.” “My estimate is ___.” “My answer is close to my estimate, so ___.”",
    support="Squared paper, a place value header, a multiplication chart, colored pencils for parentheses.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, 4 equal groups of counters for box 2, a place value chart for box 3 and fraction strips for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: parentheses, operation and estimate.",
                      point="The order matters: 3 + 4 × 2 is 3 + 8 = 11, but (3 + 4) × 2 is 7 × 2 = 14. Parentheses tell us what to do first. An estimate tells us if the answer makes sense.",
                      ell="Point to ( ) and say “parentheses”. Students trace them in the air. Echo: “Parentheses first.”",
                      student="“First I do ___ because ___.” Choral, partner, alone.",
                      tier2="Cover everything but the parentheses with a card. Work it out. Then uncover the next step.",
                      watch="Students who always work left to right. Response: “Look for parentheses and × or ÷ first.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "7 × 6 is 7 groups of 6: 42.", ["Count in 6s or 7s.", "42."], "Frame: “7 × 6 = 42.”", "Multiplication chart: the 6 column.",
          "Writing 36 or 48. Response: “Count on from 6 × 6 = 36.”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we subtract.", "400 − 125: exchange across the zeros, or count up from 125 to 400: 275.", ["Count up: 125 to 200 is 75.", "200 to 400 is 200.", "75 + 200 = 275."],
          "Frame: “I count up from 125.”", "Number line from 100 to 400.", "Writing 325 (5 − 0). Response: “Exchange across the zeros, or count up.”", tools=[COL("-", 400, 125)]),
        N("In this problem we choose the first step.", "Multiply before we add: 4 × 2 first.", ["Find the ×.", "Circle 4 × 2."], "Frame: “× comes before +.”",
          "Circle the × part in color.", "Circling 3 + 4. Response: “Which operation comes first?”"),
    ],
    "ido": [
        N("In this problem we use parentheses.", "Parentheses first: 8 + 4 = 12. Then 12 × 3 = 36.", ["Circle (8 + 4).", "8 + 4 = 12.", "12 × 3 = 36."],
          "Frame: “First I do 8 + 4 because it is in parentheses.”", "Cover × 3 with a card.", "Writing 20 (8 + 12). Response: “What do the parentheses say?”",
          say="“What do we do first? Why?”", tools=[GRID]),
        N("In this problem we add in columns.", "Line up the place values. Exchange 10 ones for 1 ten. Estimate 4,100: 4,131 is close.",
          ["Line up the digits.", "Add the ones: 11, exchange.", "Add each column."], "Frame: “I exchange 10 ones for 1 ten.”", "Place value header on the grid.",
          "Forgetting the exchanged 1. Response: “Where did the 1 ten go?”", tools=[COL("+", 2345, 1786)]),
        N("In this problem we use long multiplication.", "56 × 24 = 56 × 4 + 56 × 20: 224 + 1,120 = 1,344. Estimate 60 × 20 = 1,200.",
          ["56 × 4 = 224.", "56 × 20 = 1,120.", "Add: 1,344."], "Frame: “I multiply by 4, then by 20.”", "Write 0 in the ones of the 2nd row first.",
          "Writing 112 for 56 × 20. Response: “× 20, not × 2. Put the 0 in.”", tools=[COL("x", 56, 24)]),
    ],
    "wedo": [
        N("In this problem we use 3 operations.", "Parentheses: 3 + 5 = 8. Then 8 × 2 = 16. Then 20 − 16 = 4.", ["(3 + 5) = 8.", "8 × 2 = 16.", "20 − 16 = 4."],
          "Frame: “First ___, then ___, then ___.”", "Number each step 1, 2, 3 above the expression.", "Writing 24 (20 − 8 = 12, then × 2). Response: “× before −.”",
          tools=[GRID]),
        N("In this problem we subtract decimals.", "Write 7.5 as 7.50 so the places line up. 7.50 − 2.38 = 5.12.", ["Write 7.50.", "Line up the decimal points.", "Subtract, exchange."],
          "Frame: “I write 7.5 as 7.50.”", "Place value header with t and h.", "Writing 5.88 or 5.23. Response: “Write 7.50. Line up the points.”", tools=[COL("-", "7.50", "2.38")]),
        N("In this problem we check Hamad.", "Hamad added first. Multiply first: 4 × 5 = 20. 6 + 20 = 26.", ["Find the ×.", "4 × 5 = 20.", "6 + 20 = 26."],
          "Frame: “Multiply first, so it is 26.”", "Circle 4 × 5 in color.", "Circling True. Response: “Which operation comes first?”"),
        N("In this problem we estimate.", "49 is about 50 and 31 is about 30: 50 × 30 = 1,500.", ["Round: 50 and 30.", "50 × 30 = 1,500.", "Circle b)."],
          "Frame: “49 × 31 is about 50 × 30.”", "Round each number on a number line.", "Circling 150. Response: “5 × 3 = 15. How many zeros?”"),
    ],
    "youdo": [
        N("In this problem we use parentheses.", "5 + 2 = 7, then 3 × 7 = 21.", ["(5 + 2) = 7.", "3 × 7 = 21."], "Frame: “Parentheses first.”", "Cover 3 × with a card.",
          "Writing 17 (15 + 2). Response: “Do the parentheses first.”", tell="“Look for parentheses first.”", tools=[GRID]),
        N("In this problem we subtract in columns.", "Exchange where needed: 4,503 − 2,178 = 2,325. Estimate 4,500 − 2,200 = 2,300.",
          ["Line up the digits.", "Exchange: 3 − 8 needs a ten.", "Subtract each column."], "Frame: “I exchange 1 ten for 10 ones.”", "Place value header.",
          "Writing 2,435 (8 − 3). Response: “Top minus bottom. Exchange.”", tell="“Estimate first.”", tools=[COL("-", 4503, 2178)]),
        N("In this problem we multiply by 1 digit.", "342 × 6: 2 × 6 = 12, 40 × 6 = 240, 300 × 6 = 1,800. Total 2,052.",
          ["Multiply the ones.", "Then the tens, then the hundreds.", "Add the exchanged digits."], "Frame: “342 × 6 is about 300 × 6 = 1,800.”",
          "Partition 342 into 300, 40 and 2.", "Writing 1,842 (lost an exchanged 2). Response: “Add the exchanged digits.”", tell="“Write the exchanged digit small.”",
          tools=[COL("x", 342, 6)]),
        N("In this problem we divide.", "864 ÷ 4: 8 hundreds ÷ 4 = 2, 6 tens ÷ 4 = 1 r 2, 24 ones ÷ 4 = 6. 216.",
          ["8 ÷ 4 = 2.", "6 ÷ 4 = 1 r 2.", "24 ÷ 4 = 6."], "Frame: “864 ÷ 4 = 216.”", "Place value counters shared into 4 groups.",
          "Writing 211 (lost the remainder). Response: “Where did the 2 tens go?”", tell="“Check: 216 × 4 = 864.”", tools=[COL("÷", 864, 4)]),
        N("In this problem we add fractions.", "Fifths and fifths: 2 fifths + 1 fifth = 3 fifths. The denominator stays 5.",
          ["Same denominator: 5.", "Add the numerators: 2 + 1 = 3.", "3 fifths."], "Frame: “2 fifths + 1 fifth = 3 fifths.”", "Fraction strip of 5 parts.",
          "Writing 3/10. Response: “Are the parts still fifths?”", tell="“Add the top numbers. Keep the bottom.”", tools=[{"k": "fractionbar", "den": 5, "shaded": 3}]),
        N("In this problem we circle all with a value of 24.", "(2 + 4) × 4 = 24. 2 + 4 × 4 = 18. 48 ÷ (4 − 2) = 24. 30 − 3 × 2 = 24.",
          ["Work out each one in the right order.", "Which are 24?", "Circle 3."], "Frame: “___ has a value of 24.”", "Number the steps in each.",
          "Circling 2 + 4 × 4. Response: “Multiply first: 2 + 16.”", tell="“There can be more than 1 answer.”", tools=[GRID]),
        N("In this problem we solve 2 steps.", "Total pencils: 28 × 36 = 1,008. Left: 1,008 − 450 = 558.", ["28 × 36 = 1,008.", "1,008 − 450 = 558."],
          "Frame: “First I find the total. Then I subtract.”", "Bar model: 1,008 whole, 450 part, ? part.", "Writing 1,458 (added). Response: “Gives out: more or less left?”",
          tell="“Plan the 2 steps on the grid.”", reveals="Solves a 2-step problem.", tools=[COL("x", 28, 36)]),
        N("In this problem we place parentheses.", "5 + 3 × 4 = 17. To make 32, add first: (5 + 3) × 4 = 8 × 4 = 32.",
          ["Try 5 + 3 × 4 = 17.", "Try (5 + 3) × 4 = 32.", "Write the parentheses."], "Frame: “I put parentheses around 5 + 3.”",
          "Try each place with a pencil.", "Putting (3 × 4). Response: “Does that change the answer?”", tell="“Try both places. Check each.”",
          reveals="Knows how parentheses change the value."),
        N("In this problem we add decimals.", "Write 6.4 as 6.40 so the places line up. 6.40 + 2.75 = 9.15. Estimate 6 + 3 = 9.",
          ["Write 6.40.", "Line up the decimal points.", "Add each place, exchange 10 tenths for 1 one."], "Frame: “I write 6.4 as 6.40.”", "Place value header with t and h.",
          "Writing 2.79 or 8.15. Response: “Line up the points. Is 9.15 close to 9?”", tell="“Line up the decimal points first.”", tools=[COL("+", "6.40", "2.75")]),
        N("In this problem we divide a 4-digit number.", "1,296 ÷ 6: 12 hundreds ÷ 6 = 2 hundreds, 9 tens ÷ 6 = 1 ten r 3, 36 ones ÷ 6 = 6. 216.",
          ["12 hundreds ÷ 6 = 2.", "9 tens ÷ 6 = 1 r 3: exchange 3 tens.", "36 ones ÷ 6 = 6."], "Frame: “1,296 ÷ 6 = 216.”", "Place value counters shared into 6 groups.",
          "Writing 2,016 or 211. Response: “Exchange the 3 tens for 30 ones.”", tell="“Check: 216 × 6 = 1,296.”", tools=[COL("÷", 1296, 6)]),
        N("In this problem we solve 2 steps.", "Total cans: 15 × 24 = 360. Left: 360 − 196 = 164.", ["15 × 24 = 360.", "360 − 196 = 164."],
          "Frame: “First I find the total. Then I subtract.”", "Bar model: 360 whole, 196 part, ? part.", "Writing 556 (added). Response: “Sells: more or less left?”",
          tell="“Plan the 2 steps on the grid.”", reveals="Solves a 2-step problem.", tools=[COL("x", 15, 24), COL("-", 360, 196)]),
    ],
    "exit": [
        N("In this problem we use parentheses.", "15 ÷ 3 = 5.", ["(6 + 9) = 15.", "15 ÷ 3 = 5."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 9 (6 + 3). Note it.", reveals="Order of operations."),
        N("In this problem we multiply.", "47 × 3 = 141. 47 × 20 = 940. 141 + 940 = 1,081.", ["2 rows, then add."], "Read the question aloud.", "Read aloud.",
          "Writing 235 (no 0 in row 2). Note it.", reveals="Long multiplication."),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
PV = lambda d, cols: {"k": "pvchart", "digits": d, "cols": cols}
NL = lambda a, b, st, **k: dict({"k": "numberline", "from": a, "to": b, "step": st}, **k)
AR = lambda r, c, **k: dict({"k": "array", "rows": r, "cols": c}, **k)
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
def _OO(first, rest, say, tools):
    return _S([f"Cover everything but the first step with a card.", f"Do the first step with counters: {first}.", f"Uncover. Do the rest: {rest}."],
              ["Number each step 1, 2, 3 above the expression.", "Write each answer under its step."], say, tools)
_SUP = {
    "prereq": [
        _S(["Make 7 rows of 6 counters.", "Count 5 rows: 30. Then 2 more rows: 42."], ["Draw a 7 by 6 array split after 5 rows."], "“5 sixes and 2 sixes make 7 sixes.”", [AR(7, 6, split=5)]),
        _S(["Make 400 with 4 hundred counters.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 125. Count: 275."],
           ["Number line: count on from 125 to 200 (75), then to 400 (200).", "75 + 200 = 275."], "“Count on to find the difference.”",
           [NL(100, 400, 25, marks=[125, 200, 400]), PV(400, ["H", "T", "O"])]),
        _S(["Make 3 counters and 4 groups of 2 counters.", "Count the groups first: 8. Then add 3: 11."], ["Circle 4 × 2 in color.", "Write 8 under it, then 3 + 8 = 11."],
           "“× before +.”", [EG(4, 2)]),
    ],
    "ido": [
        _OO("8 + 4 = 12", "3 groups of 12 = 36", "“The parentheses go first.”", [EG(3, 12)]),
        _S(["Make 2,345 and 1,786 with place value counters.", "Put each place together. Exchange 10 ones for 1 ten, 10 tens for 1 hundred, 10 hundreds for 1 thousand.", "Count: 4,131."],
           ["Write both numbers in a place value chart.", "Ring each group of 10 and move 1 to the next place."], "“10 in one place is 1 in the next place.”",
           [PV("2,345", ["Th", "H", "T", "O"]), COL("+", 2345, 1786)]),
        _S(["Build 56 × 24 as an area model with base-10 blocks: 50 + 6 by 20 + 4.", "Count each part: 1,000, 120, 200, 24."],
           ["Draw a grid: 50 and 6 across, 20 and 4 down.", "Add: 1,000 + 200 + 120 + 24 = 1,344."], "“We multiply each part, then add.”",
           [AR(24, 56, split=50), COL("x", 56, 24)]),
    ],
    "wedo": [
        _OO("3 + 5 = 8, then 8 × 2 = 16", "20 − 16 = 4", "“Parentheses, then ×, then −.”", [EG(2, 8), NL(0, 20, 2, marks=[4, 20])]),
        _S(["Make 7.50 with place value counters: 7 ones, 5 tenths, 0 hundredths.", "Exchange 1 tenth for 10 hundredths.", "Take away 2.38. Count: 5.12."],
           ["Number line: count on from 2.38 to 2.4, to 7.5.", "0.02 + 5.1 = 5.12."], "“7.5 is the same as 7.50.”", [PV("7.50", ["O", "t", "h"]), COL("-", "7.50", "2.38")]),
        _S(["Make 4 groups of 5 counters: 20.", "Add 6 more counters: 26, not 50."], ["Circle 4 × 5. Write 20 under it.", "6 + 20 = 26."], "“Multiply first, then add.”", [EG(4, 5)]),
        _S(["Round 49 to 50 and 31 to 30 on 2 number lines.", "50 × 30 is 5 tens × 3 tens: 15 hundreds = 1,500."],
           ["Number lines: 49 is close to 50, 31 is close to 30.", "50 × 30 = 1,500."], "“Round, then multiply.”", [NL(40, 60, 1, marks=[49, 50]), NL(20, 40, 1, marks=[30, 31])]),
    ],
    "youdo": [
        _OO("5 + 2 = 7", "3 groups of 7 = 21", "“Parentheses first.”", [EG(3, 7)]),
        _S(["Make 4,503 with place value counters.", "Exchange where a place has too few.", "Take away 2,178. Count: 2,325."],
           ["Number line: count on from 2,178 to 2,200, to 4,500, to 4,503.", "22 + 2,300 + 3 = 2,325."], "“Exchange 1 of a place for 10 of the next.”",
           [PV("4,503", ["Th", "H", "T", "O"]), NL(2000, 4600, 100, marks=[2178, 2200, 4500, 4503])]),
        _S(["Make 342 with counters 6 times.", "Put the ones together: 12. Exchange 10 ones for 1 ten.", "Then the tens and hundreds: 2,052."],
           ["Area model: 300, 40, 2 across, 6 down.", "1,800 + 240 + 12 = 2,052."], "“Multiply each place, then add.”", [PV(342, ["H", "T", "O"]), COL("x", 342, 6)]),
        _S(["Make 864 with place value counters.", "Share the hundreds, tens and ones into 4 groups. Exchange the 2 tens left over.", "Each group: 216."],
           ["Draw 4 groups. Write 200, 10, 6 in each."], "“Share each place equally.”", [PV(864, ["H", "T", "O"]), {"k": "barmodel", "mode": "share", "total": 864, "groups": 4, "each": 216}]),
        _S(["Take a fraction strip of 5 parts.", "Shade 2 fifths, then 1 more fifth: 3 fifths."], ["Draw a bar of 5 parts.", "Shade 2 in one color and 1 in another."],
           "“The parts stay fifths. Count them.”", [{"k": "fractionbar", "den": 5, "shaded": 3}]),
        _S(["Work out each card with counters, in the right order.", "Put the cards with 24 on one side."], ["Number the steps in each expression.", "Write each value under it: 24, 18, 24, 24."],
           "“There can be more than 1 answer.”", [EG(6, 4), EG(4, 4)]),
        _S(["Model 28 boxes of 36 as an area: 20 + 8 by 30 + 6.", "Take away 450 from 1,008."], ["Bar model: 1,008 whole, 450 given out, ? left: 558."],
           "“First the total, then what is left.”", [COL("x", 28, 36), {"k": "barmodel", "mode": "partwhole", "whole": 1008, "parts": [450, "?"], "answer": 558}]),
        _S(["Write 5 + 3 × 4 on a strip. Lay a pair of parentheses cards in 2 places.", "Work out each with counters: 17 and 32."],
           ["Write (5 + 3) × 4 = 8 × 4 = 32.", "Write 5 + (3 × 4) = 17."], "“Parentheses change the order.”", [EG(4, 8)]),
        _S(["Make 6.40 and 2.75 with place value counters.", "Put each place together. 11 tenths: exchange 10 tenths for 1 one.", "Count: 9.15."],
           ["Line up the decimal points in a chart.", "Add each place."], "“6.4 is the same as 6.40.”", [PV("6.40", ["O", "t", "h"]), COL("+", "6.40", "2.75")]),
        _S(["Make 1,296 with place value counters.", "Exchange the thousand for 10 hundreds: 12 hundreds.", "Share into 6 groups. Exchange what is left. Each group: 216."],
           ["Draw 6 groups. Write 200, 10, 6 in each."], "“Share each place equally.”", [PV("1,296", ["Th", "H", "T", "O"]), {"k": "barmodel", "mode": "share", "total": 1296, "groups": 6, "each": 216}]),
        _S(["Model 15 boxes of 24 as an area: 10 + 5 by 20 + 4.", "Take away 196 from 360."], ["Bar model: 360 whole, 196 sold, ? left: 164."],
           "“First the total, then what is left.”", [COL("x", 15, 24), {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [196, "?"], "answer": 164}]),
    ],
    "exit": [
        _OO("6 + 9 = 15", "share 15 into 3 groups = 5", "“Parentheses first.”", [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}]),
        _S(["Build 47 × 23 as an area model: 40 + 7 by 20 + 3.", "Count each part: 800, 140, 120, 21."], ["Draw the grid.", "800 + 140 + 120 + 21 = 1,081."],
           "“Multiply each part, then add.”", [AR(23, 47, split=40), COL("x", 47, 23)]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 6 by 8.", steps=["Think 5 × 8 = 40.", "Add one more 8: 48."], point="6 eights is 5 eights and 1 more eight.",
          ell="Frame: “6 times 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 42 or 56. Response: “5 eights is 40. One more 8?”",
          tools=[AR(6, 8, split=5), {"k": "multchart", "col": 8}],
          support=_S(["Make 6 rows of 8 counters.", "Count 5 rows: 40. One more row: 48."], ["Draw a 6 by 8 array split after 5 rows."], "“5 eights and 1 more eight.”", [AR(6, 8)])),
    _gd26(intro="In this box we divide 40 by 4.", steps=["Share 40 into 4 equal groups.", "Each group: 10."], point="40 is 4 tens; 4 tens shared into 4 groups is 1 ten each.",
          ell="Frame: “40 divided by 4 is ___.”", tier2="4 ten rods shared into 4 groups.", watch="Writing 36 (subtracted). Response: “Divide means share equally.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10}],
          support=_S(["Take 4 ten rods.", "Share them into 4 groups: 1 rod each = 10."], ["Draw a bar of 40 in 4 equal parts. Write 10 in each."], "“Share equally.”",
                     [{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}])),
    _gd26(intro="In this box we compare 0.45 and 45%.", steps=["45% means 45 out of 100.", "0.45 is 45 hundredths.", "They are equal."],
          point="Per cent means out of 100, and 0.45 is 45 hundredths: the same amount.", ell="Frame: “0.45 is equal to 45%.”", tier2="Hundred grid: shade 45.",
          watch="Choosing 45% because 45 looks bigger. Response: “Shade both on a hundred grid.”", tools=[{"k": "decimalgrid", "shaded": 45}],
          support=_S(["Shade 45 squares of a hundred grid.", "Read it as 0.45 and as 45 out of 100."], ["Draw 2 hundred grids. Shade 45 on each.", "They match."],
                     "“Both are 45 hundredths.”", [{"k": "decimalgrid", "shaded": 45}])),
    _gd26(intro="In this box we add 1 quarter and 2 quarters.", steps=["Same denominator: quarters.", "1 + 2 = 3.", "3 quarters."],
          point="We add parts of the same size, so we count the quarters: the denominator stays 4.", ell="Frame: “1 quarter + 2 quarters = ___ quarters.”",
          tier2="Fraction strip of 4 parts.", watch="Writing 3 eighths. Response: “Are the parts still quarters?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
          support=_S(["Take a fraction strip of 4 parts.", "Shade 1 part, then 2 more: 3 quarters."], ["Draw a bar of 4 parts.", "Shade 1 in red, 2 in blue."],
                     "“Count the quarters.”", [{"k": "fractionbar", "den": 4, "shaded": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g
L["youdo"] = [L["youdo"][i] for i in (0, 1, 2, 3, 4, 5, 8, 9, 6, 7, 10)]   # ★★ before ★★★

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# column areamodel base10 pvchart equalgroups numberline grid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "split": 5}, {"k": "multchart", "col": 8}, {"k": "areamodel", "a": 6, "b": 8, "split": [[6], [5, 3]]}],
        [{"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10}, {"k": "equalgroups", "groups": 4, "each": 10, "total": 40}, {"k": "barbuilder", "story": "40 ÷ 4 =", "target": {"mode": "share", "total": 40, "groups": 4, "each": 10, "k": "barmodel"}}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "pvchart", "digits": "0.45", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 450}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
    ],
    "prereq": [
        [{"k": "column", "op": "x", "a": "7", "b": "6", "mode": "steps"}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}, {"k": "pvchart", "digits": "7", "cols": ["O"]}],
        [{"k": "column", "op": "-", "a": 400, "b": 125}, {"k": "base10", "a": 400, "b": 125, "op": "-"}, {"k": "pvchart", "digits": 400, "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "+", "a": "3", "b": "4", "mode": "steps"}, {"k": "base10", "a": 3, "b": 4, "op": "+"}, {"k": "pvchart", "digits": "3", "cols": ["O"]}],
    ],
    "ido": [
        [{"k": "column", "op": "+", "a": "8", "b": "4", "mode": "steps"}, {"k": "base10", "a": 8, "b": 4, "op": "+"}, {"k": "pvchart", "digits": "8", "cols": ["O"]}],
        [{"k": "column", "op": "+", "a": 2345, "b": 1786}, {"k": "base10", "a": 2345, "b": 1786, "op": "+"}, {"k": "pvchart", "digits": "2,345", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "x", "a": 56, "b": 24}, {"k": "areamodel", "a": 56, "b": 24, "split": "place"}, {"k": "pvchart", "digits": "56", "cols": ["T", "O"]}],
    ],
    "wedo": [
        [{"k": "column", "op": "+", "a": "3", "b": "5", "mode": "steps"}, {"k": "base10", "a": 3, "b": 5, "op": "+"}, {"k": "pvchart", "digits": "3", "cols": ["O"]}],
        [{"k": "column", "op": "-", "a": "7.50", "b": "2.38"}, {"k": "base10", "a": "7.50", "b": "2.38", "op": "-", "whole": "flat"}, {"k": "pvchart", "digits": "7.50", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "+", "a": "6", "b": "4", "mode": "steps"}, {"k": "base10", "a": 6, "b": 4, "op": "+"}, {"k": "pvchart", "digits": "6", "cols": ["O"]}],
        [{"k": "column", "op": "x", "a": "49", "b": "31", "mode": "steps"}, {"k": "areamodel", "a": 49, "b": 31, "split": "place"}, {"k": "pvchart", "digits": "49", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "column", "op": "+", "a": "5", "b": "2", "mode": "steps"}, {"k": "base10", "a": 5, "b": 2, "op": "+"}, {"k": "pvchart", "digits": "5", "cols": ["O"]}],
        [{"k": "column", "op": "-", "a": 4503, "b": 2178}, {"k": "base10", "a": 4503, "b": 2178, "op": "-"}, {"k": "pvchart", "digits": "4,503", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "x", "a": 342, "b": 6}, {"k": "areamodel", "a": 342, "b": 6, "split": "place"}, {"k": "base10", "a": 342, "op": "show"}],
        [{"k": "column", "op": "÷", "a": 864, "b": 4}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 4, "area": 864, "answer": 216}, {"k": "base10", "a": 864, "op": "show"}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}],
        [{"k": "column", "op": "+", "a": "2", "b": "4", "mode": "steps"}, {"k": "base10", "a": 2, "b": 4, "op": "+"}, {"k": "pvchart", "digits": "2", "cols": ["O"]}],
        [{"k": "column", "op": "+", "a": "6.40", "b": "2.75"}, {"k": "base10", "a": "6.40", "b": "2.75", "op": "+", "whole": "flat"}, {"k": "pvchart", "digits": "6.40", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "÷", "a": 1296, "b": 6}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 6, "area": 1296, "answer": 216}, {"k": "base10", "a": 1296, "op": "show"}],
        [{"k": "barbuilder", "story": "A school buys 28 boxes of 36 pencils. It gives out 450 pencils. How many pencils are left?", "target": {"mode": "partwhole", "whole": 1008, "parts": [450, "?"], "answer": 558, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 1008, "parts": [450, "?"], "answer": 558}, {"k": "column", "op": "x", "a": 28, "b": 36}],
        [{"k": "column", "op": "+", "a": "5", "b": "3", "mode": "steps"}, {"k": "base10", "a": 5, "b": 3, "op": "+"}, {"k": "pvchart", "digits": "5", "cols": ["O"]}],
        [{"k": "barbuilder", "story": "A shop has 15 boxes of 24 cans. It sells 196 cans. How many cans are left?", "target": {"mode": "partwhole", "whole": 360, "parts": [196, "?"], "answer": 164, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [196, "?"], "answer": 164}, {"k": "column", "op": "x", "a": 15, "b": 24}],
    ],
    "exit": [
        [{"k": "column", "op": "+", "a": "6", "b": "9", "mode": "steps"}, {"k": "base10", "a": 6, "b": 9, "op": "+"}, {"k": "pvchart", "digits": "6", "cols": ["O"]}],
        [{"k": "column", "op": "x", "a": 47, "b": 23}, {"k": "areamodel", "a": 47, "b": 23, "split": "place"}, {"k": "pvchart", "digits": "47", "cols": ["T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 8}, {"k": "array", "rows": 6, "cols": 8}),
        ({"k": "pvchart", "digits": "40", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10}),
        ({"k": "decimalgrid", "shaded": 45}, {"k": "pvchart", "digits": "0.45", "cols": ["O", "t", "h"]}),
        ({"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "counters", "n": 42, "rows": 6}, {"k": "array", "rows": 7, "cols": 6, "split": 5}),
        ({"k": "pvchart", "digits": 400, "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 100, "to": 400, "step": 25, "marks": [125, 200, 400]}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 36, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 12, "total": 36}),
        ({"k": "pvchart", "digits": "2,345", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "+", "a": 2345, "b": 1786}),
        ({"k": "pvchart", "digits": "56", "cols": ["T", "O"]}, {"k": "array", "rows": 24, "cols": 56, "split": 50}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "marks": [4, 20]}),
        ({"k": "pvchart", "digits": "7.50", "cols": ["O", "t", "h"]}, {"k": "numberline", "open": True, "from": 5.12, "to": 7.5, "jumps": [[7.5, 5.12, "−2.38"]]}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}),
        ({"k": "pvchart", "digits": "49", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 60, "step": 1, "marks": [49, 50]}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 21, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 7, "total": 21}),
        ({"k": "pvchart", "digits": "4,503", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 4600, "step": 100, "marks": [2178, 2200, 4500, 4503]}),
        ({"k": "pvchart", "digits": 342, "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 342, "b": 6, "split": "place"}),
        ({"k": "pvchart", "digits": 864, "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 864, "groups": 4, "each": 216}),
        ({"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3}),
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 24}, {"k": "grid"}),
        ({"k": "pvchart", "digits": "6.40", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "6.40", "b": "2.75"}),
        ({"k": "pvchart", "digits": "1,296", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 1296, "groups": 6, "each": 216}),
        ({"k": "pvchart", "digits": "28", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1008, "parts": [450, "?"], "answer": 558}),
        ({"k": "equalgroups", "groups": 4, "each": 8, "total": 32}, {"k": "column", "op": "+", "a": "5", "b": "3", "mode": "steps"}),
        ({"k": "pvchart", "digits": "15", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [196, "?"], "answer": 164}),
    ],
    "exit": [
        ({"k": "sharemat", "total": 15, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 5, "total": 15}),
        ({"k": "pvchart", "digits": "47", "cols": ["T", "O"]}, {"k": "array", "rows": 23, "cols": 47, "split": 40}),
    ],
})

# picture fixes (G5): the You Do list slide shows each expression, not just "Find the value."
from defs._g5_pics import ylist_prompts
ylist_prompts(L, "Find the value of")
