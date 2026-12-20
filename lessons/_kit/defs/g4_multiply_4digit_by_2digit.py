"""Grade 4 · Multiply a 4-digit number by a 2-digit number.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 5 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Long multiplication in place value columns: the
number × the ones (first partial product), a 0 placeholder, the number × the tens (second partial product), then
add. Estimate first to check. Pictures are our own: long multiplication laid out in columns with the placeholder 0 in
red. CCSS test item (5.NBT.B.5): 4,958 × 26 with the standard algorithm. Test formats: multiple choice, "circle all
that apply", True / False with "Explain", multi-step word problems with a working grid, QR money. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, longmult)

COL = lambda a, b: {"k": "column", "op": "×", "a": a, "b": b, "mode": "steps"}
PVC = lambda d: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": d}
BLANK = dict(show=("a", "b"), blanks=("p1", "p2", "t"))

WARM4 = [
    calc("9 × 7 =", "63", "Multiplication facts", "fluency"),
    calc("37 × 4 =", "148", "Multiply 2-digit by 1-digit", "last week"),
    Wm(wq("Round 47,382 to the nearest 1,000.") + big("{B}"), "47,000", "Round 47,382 to the nearest 1,000.", "Rounding", "last month"),
    Wm(wq("Add.") + big("3/8 + 2/8 = {B}"), "5/8", "3/8 + 2/8 = ___", "Add fractions", "last term"),
]

L = dict(
    id="G4_Multiply_4digit_by_2digit", warm_h=30, check_h=46,
    tools=["column", "pvchart", "multchart", "grid"],
    grade="Grade 4",
    title="Multiply a 4-digit number by a 2-digit number",
    ican="I can multiply a 4-digit number by a 2-digit number.",
    ccss="5.NBT.B.5",
    wrm="WRM Year 5 · Spring Block 1 · Step 5",
    prereq=[
        calc("2,313 × 2 =", "4,626", "Multiply by the ones", "check"),
        calc("2,313 × 30 =", "69,390", "Multiply by the tens", "check"),
        dict(q=wq("Estimate 2,313 × 32.") + big("2,000 × 30 = {B}"), a="60,000", slide="Estimate 2,313 × 32: 2,000 × 30 = ___"),
    ],
    intro=dict(
        vocab=[("partial product", "the answer to 1 part: × the ones, or × the tens"), ("placeholder", "a 0 that holds the ones place"),
               ("exchange", "swap 10 ones for 1 ten (or 10 tens for 1 hundred)")],
        svg=longmult(2313, 32, cw=54, rh=60, fs=40),
        rule="Multiply by the ones. Write a 0 placeholder. Multiply by the tens. Add the 2 partial products.",
        stem="First I multiply by ___ ones. Then I multiply by ___ tens. Then I add.",
    ),
    ido=[
        dict(prompt="Watch: 2,342 × 21. Multiply by 1, then by 20. Then add.", svg=longmult(2342, 21, cw=58, rh=62, fs=42), a="2,342 + 46,840 = 49,182",
             notes="2,342 × 1 = 2,342. Write 0, then 2,342 × 2 tens = 46,840. Add: 49,182."),
        cq("", "2,313 × 32 =", "4,626 + 69,390 = 74,016",
             notes="Estimate: 2,000 × 30 = 60,000. 2,313 × 2 = 4,626. 0, then 2,313 × 3 tens = 69,390. Add: 74,016. Close to 60,000? Yes."),
        cq("Estimate first: 6,000 × 30 = 180,000.", "6,324 × 33 =", "18,972 + 189,720 = 208,692",
             notes="6,324 × 3 = 18,972 (exchange the 12 ones). 0, then 6,324 × 3 tens = 189,720. Add: 208,692."),
    ],
    wedo=[
        cq("", "3,142 × 21 =", "3,142 + 62,840 = 65,982"),
        dict(prompt="Jaber works out 2,541 × 42. Jaber's tens line is 2,541 × 4 = 10,164. Circle True or False. Explain.",
             work=TF + fr("2,541 × 40 = {B}"), a="False. The 4 is 4 tens: 2,541 × 40 = 101,640 (0 placeholder)."),
        dict(prompt="Estimate 4,958 × 26. Which is the closest? Circle it.", work=mc(["10,000", "150,000", "1,000,000"]),
             a="b) 150,000 (5,000 × 30)"),
        cq("", "4,958 × 26 =", "128,908 (29,748 + 99,160)"),
    ],
    youdo=[
        cq("", "2,132 × 13 =", "6,396 + 21,320 = 27,716", stars=1),
        cq("", "3,204 × 12 =", "6,408 + 32,040 = 38,448", stars=1),
        dict(stars=1, prompt="Complete. Remember the 0 placeholder.", work=big("1,423 × 20 = {B}"), a="28,460"),
        cq("", "3,516 × 24 =", "84,384 (14,064 + 70,320)", stars=2),
        dict(stars=2, prompt="Circle all the products that are greater than 100,000.", work=mc(["4,000 × 30", "2,500 × 20", "5,100 × 21", "3,000 × 25"]),
             a="a) 120,000 and c) 107,100"),
        dict(stars=2, prompt="A school buys 24 boxes of paper. 1 box costs QR 1,250. Find how much the school pays.",
             work=fr("QR {B}"), a="QR 30,000 (1,250 × 24)", multistep=True),
        dict(stars=3, prompt="Plane A flies 2,345 km a day for 14 days. Plane B flies 1,860 km a day for 16 days. Find which plane flies farther, and how much farther.",
             work=frs("Plane {B}", "{B} km farther"), a="Plane A: 32,830 km; B: 29,760 km; 3,070 km farther", multistep=True),
        dict(stars=3, prompt="Khadija works out 5,402 × 24. Khadija's tens line is 10,804. Circle True or False. Explain.",
             work=TF + fr("5,402 × 20 = {B}"), a="False. Khadija forgot the 0 placeholder: 5,402 × 20 = 108,040."),
    ],
    exit=[
        cq("", "1,234 × 21 =", "25,914 (1,234 + 24,680)", wide=True),
        dict(wide=True, prompt="Dana's tens line for 3,152 × 34 is 3,152 × 3. Circle the mistake.",
             work=mc(["The 0 placeholder is missing: it is × 30.", "Dana added.", "There is no mistake."]), a="a) it should be × 30"),
    ],
)
L["student_intro"] = "In this lesson we will multiply a 4-digit number by a 2-digit number. We multiply by the ones, then the tens."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 for box 2, a number line in 1,000s for box 3 and a fraction bar for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 5 · Multiply a 4-digit number by a 2-digit number"
L["guide_url"] = "https://drive.google.com/file/d/1ZAjZacMlHq-LpYMUO8Xu49UHiHLzAVCp/view"
L["guide"] = guide(
    one="We multiply a 4-digit number by a 2-digit number with long multiplication: multiply by the ones, then by the tens with a 0 placeholder, then add.",
    dnm="the second line is × the TENS (× 30, not × 3): write the 0 placeholder first. Estimate before, check after.",
    model="Place value columns (headed) with the 2 partial products named “× 2” and “× 30”; the area model beside it for students who need it.",
    avoid="Multiplying by the tens digit as if it were ones; misaligned columns; dropping the exchanges.",
    strands=["multiplication facts (fluency)", "multiply 2-digit by 1-digit (last week)", "rounding (last month)", "add fractions (last term)"],
    checks=["2,313 × 2 = 4,626.", "2,313 × 30 = 69,390.", "2,000 × 30 = 60,000."],
    gate="if × 30 is not secure (× 3, then × 10), stop. Practice 2,313 × 30 on the place value chart: the digits move 1 place left.",
    vocab=[("partial product", "the answer to 1 part: × the ones, or × the tens"), ("placeholder", "a 0 that holds the ones place"),
           ("exchange", "swap 10 ones for 1 ten (or 10 tens for 1 hundred)")],
    words=["“First we multiply by the ones, then by the tens.”", "“Why do we write a 0 here before the tens line?”",
           "“Where does the exchanged digit go? Did you add it in?”", "“Estimate first. Is your answer close to that?”"],
    routine="Estimate, × ones (line 1), 0 placeholder, × tens (line 2), add, check with the estimate.",
    route=["Estimate: 2,313 × 32 ≈ 2,000 × 30 = 60,000.", "× the ones: 2,313 × 2 = 4,626.", "Write the 0 placeholder in the ones.",
           "× the tens: 2,313 × 3 tens = 69,390.", "Add the 2 lines with columns lined up: 74,016.", "Check against the estimate."],
    ido_watch=["<b>No 0 placeholder:</b> “You are multiplying by 30, not 3. Write the 0 first.”", "<b>Exchange not added:</b> “You exchanged 1. Add it in.”"],
    talk="Partner A says each step (“× ones”, “0”, “× tens”, “add”). Partner B writes it and checks with the estimate.",
    wedo_watch=["<b>Agrees with Jaber:</b> “The 4 in 42 is 4 tens. What is 2,541 × 40?”", "<b>Picks 1,000,000:</b> “Round each number: 5,000 × 30.”"],
    stuck="Cover all but the line you are on. Use a place value chart to show × 10.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: the 2 partial products, the 0 placeholder, add and check. Leave the planes problem (★★★) until the method is secure.",
    exits=["1,234 × 21 = 25,914.", "3,152 × 34: the 0 placeholder is missing: × 30."],
    show="Show a worked 4-digit × 2-digit with the tens line shifted. “Is this correct? Where is the placeholder? Estimate to check.”",
    stems="“First I multiply by ___ ones.” “Then I multiply by ___ tens.” “The 0 is a placeholder.” “I add the 2 partial products.”",
    support="Place value chart, grid paper, the column method tool, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partial product, placeholder and exchange.",
                      point="2,313 × 32 is 2,313 × 2 plus 2,313 × 30. The 0 holds the ones place, so the second line is worth 30 times, not 3 times.",
                      ell="Point to line 1: “× 2 ones”. Point to the red 0: “placeholder”. Students echo.",
                      student="“First I multiply by 2 ones. Then I multiply by 3 tens. Then I add.” Choral, partner, alone.",
                      tier2="Place value chart: show 2,313 × 3, then move every digit 1 place left for × 30.",
                      watch="Students who leave out the 0. Response: “Is this line × 3 or × 30?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by the ones.", "2,313 × 2: double each digit. 4,626.", ["3 × 2 = 6.", "1 × 2 = 2.", "3 × 2 = 6.", "2 × 2 = 4."],
          "Frame: “2,313 × 2 = 4,626.”", "Column method with headings.", "Writing 4,616. Response: “Check each column.”", tools=[COL(2313, 2)]),
        N("In this problem we multiply by tens.", "× 30 is × 3, then × 10. 2,313 × 3 = 6,939, × 10 = 69,390.", ["× 3: 6,939.", "× 10: 69,390."],
          "Frame: “2,313 × 30 = 69,390.”", "Place value chart: digits move 1 place left.", "Writing 6,939. Response: “That is × 3. Now × 10.”",
          tools=[PVC(69390)]),
        N("In this problem we estimate.", "2,313 is about 2,000. 32 is about 30. 2,000 × 30 = 60,000.", ["2 × 3 = 6.", "2 thousands × 3 tens = 6 ten thousands: 60,000."],
          "Frame: “2,313 × 32 is about ___.”", "Place value chart: 6,000, then × 10.", "Writing 6,000. Response: “2,000 × 30: 4 zeros.”"),
    ],
    "ido": [
        N("In this problem we multiply 2,342 by 21.", "21 is 1 and 20. 2,342 × 1 = 2,342. 2,342 × 20 = 46,840. Add: 49,182.",
          ["Line 1: × 1 = 2,342.", "Write the 0.", "Line 2: × 2 tens = 46,840.", "Add: 49,182."], "Frame: “First I multiply by 1 one. Then by 2 tens.”",
          "Cover the tens digit while you do line 1.", "Line 2 written as 4,684. Response: “Is this line × 2 or × 20?”",
          say="“Name each line: × 1, then × 20.”", tools=[COL(2342, 21)]),
        N("In this problem we multiply 2,313 by 32.", "Estimate 60,000. Line 1: × 2 = 4,626. 0, line 2: × 3 tens = 69,390. 74,016 is close to 60,000.",
          ["Estimate.", "× 2: 4,626.", "0, then × 3 tens: 69,390.", "Add: 74,016."], "Frame: “The partial products are ___ and ___.”",
          "Grid paper: 1 digit per square.", "Misaligned add. Response: “Line up ones under ones.”", tools=[COL(2313, 32)]),
        N("In this problem we multiply with exchanges.", "6,324 × 3: 4 × 3 = 12, write 2, exchange 1 ten. 18,972. Then × 30: 189,720. Add: 208,692.",
          ["× 3 with exchanges: 18,972.", "0, then × 3 tens: 189,720.", "Add: 208,692.", "Check: about 180,000."], "Frame: “I exchanged, so I add ___.”",
          "Write each exchange small under the line.", "Forgetting the exchanged 1. Response: “Where did the 1 go? Add it.”", tools=[COL(6324, 33)]),
    ],
    "wedo": [
        N("In this problem we multiply 3,142 by 21.", "× 1 = 3,142. 0, × 2 tens = 62,840. Add: 65,982.", ["Line 1: 3,142.", "Line 2: 62,840.", "Add: 65,982."],
          "Frame: “The partial products are ___ and ___.”", "Column method tool, steps.", "Line 2 as 6,284. Response: “Write the 0 first.”", tools=[COL(3142, 21)]),
        N("In this problem we test Jaber's tens line.", "The 4 in 42 is 4 tens, so the line is 2,541 × 40 = 101,640. Jaber multiplied by 4.",
          ["The 4 is worth 40.", "2,541 × 4 = 10,164, × 10 = 101,640.", "Circle False."], "Frame: “Jaber is wrong because the 4 is ___.”",
          "Place value chart for × 10.", "Circling True. Response: “What is the 4 in 42 worth?”", tools=[COL(2541, 42)]),
        N("In this problem we estimate.", "4,958 is about 5,000. 26 is about 30. 5,000 × 30 = 150,000.", ["Round each number.", "5 × 3 = 15.", "150,000."],
          "Frame: “___ is about ___.”", "Place value chart: 5,000 × 3 = 15,000, then × 10.", "Picking 10,000. Response: “Is 5,000 × 30 that small?”"),
        N("In this problem we multiply 4,958 by 26.", "× 6 = 29,748. 0, × 2 tens = 99,160. Add: 128,908. Estimate 150,000: close.",
          ["× 6: 29,748.", "0, then × 2 tens: 99,160.", "Add: 128,908."], "Frame: “4,958 × 26 = ___.”", "Grid paper with headings.",
          "Exchanges dropped in × 6. Response: “Say each exchange aloud.”", tools=[COL(4958, 26)]),
    ],
    "youdo": [
        N("In this problem we multiply 2,132 by 13.", "Line 1: × 3 = 6,396. 0, then × 1 ten = 21,320. Add: 27,716.", ["× 3: 6,396.", "Write the 0. × 1 ten: 21,320.", "Add: 27,716."],
          "Frame: “The second partial product is ___.”", "Cover line 1 while you do line 2.", "Line 2 as 2,132. Response: “× 1 ten. Write the 0 first.”",
          tell="“Write the 0 first.”", tools=[COL(2132, 13)]),
        N("In this problem we multiply 3,204 by 12.", "× 2 = 6,408. 0, × 1 ten = 32,040. Add: 38,448.", ["× 2.", "0, × 1 ten.", "Add."],
          "Frame: “3,204 × 12 = ___.”", "Column method tool.", "Line 2 as 3,204. Response: “× 10 needs the 0.”", tell="“2 lines, then add.”",
          tools=[COL(3204, 12)]),
        N("In this problem we multiply by 2 tens.", "1,423 × 20 = 1,423 × 2 × 10 = 2,846 × 10 = 28,460.", ["1,423 × 2 = 2,846.", "× 10: 28,460."],
          "Frame: “1,423 × 20 = ___.”", "Place value chart.", "Writing 2,846. Response: “That is × 2. Now × 10.”", tell="“× 20 is × 2, then × 10.”"),
        N("In this problem we multiply on the grid.", "× 4 = 14,064. 0, × 2 tens = 70,320. Add: 84,384. Estimate: 4,000 × 20 = 80,000.",
          ["Estimate.", "× 4.", "0, × 2 tens.", "Add."], "Frame: “3,516 × 24 = ___.”", "Grid paper: 1 digit per square.",
          "Misaligned columns. Response: “Ones under ones.”", tell="“Estimate first.”", tools=[COL(3516, 24)]),
        N("In this problem we circle all products over 100,000.", "4,000 × 30 = 120,000 and 5,100 × 21 = 107,100 are over. 50,000 and 75,000 are not.",
          ["Work out or estimate each.", "Compare with 100,000.", "Circle all that are greater."], "Frame: “___ is greater than 100,000.”",
          "Place value chart for 100,000.", "Circling only 1. Response: “Check every one.”", tell="“Check every product.”"),
        N("In this problem we find a cost.", "24 boxes at QR 1,250 each: 1,250 × 24 = 5,000 + 25,000 = QR 30,000.", ["1,250 × 4 = 5,000.", "1,250 × 20 = 25,000.", "QR 30,000."],
          "Point to “each”. Frame: “The school pays QR ___.”", "Column method on the grid.", "Adding 1,250 + 24. Response: “24 boxes, each QR 1,250: multiply.”",
          tell="“Each box costs the same: multiply.”", tools=[COL(1250, 24)]),
        N("In this problem we compare 2 distances.", "A: 2,345 × 14 = 32,830 km. B: 1,860 × 16 = 29,760 km. A flies 32,830 − 29,760 = 3,070 km farther.",
          ["2,345 × 14 = 32,830.", "1,860 × 16 = 29,760.", "Subtract: 3,070."], "Frame: “Plane ___ flies ___ km farther.”",
          "Grid: 1 multiplication on each side.", "Stopping after 1 step. Response: “How much farther means subtract.”", tell="“3 steps: ×, ×, then −.”",
          tools=[COL(2345, 14)], reveals="Plans a multi-step problem."),
        N("In this problem we check Khadija's tens line.", "The 2 in 24 is 2 tens: 5,402 × 20 = 108,040. Khadija wrote 5,402 × 2 = 10,804.",
          ["The 2 is 2 tens.", "5,402 × 20 = 108,040.", "Circle False."], "Frame: “Khadija forgot the ___.”", "Place value chart.",
          "Circling True. Response: “Is that line × 2 or × 20?”", tell="“What is the tens digit worth?”", reveals="Spots a missing placeholder."),
    ],
    "exit": [
        N("In this problem we multiply 1,234 by 21.", "× 1 = 1,234. 0, × 2 tens = 24,680. Add: 25,914.", ["Line 1.", "0, line 2.", "Add."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3,702 (added 2,468). Note it.", reveals="Both partial products and the placeholder."),
        N("In this problem we find the mistake.", "The 3 in 34 is worth 30, so the line needs the 0 placeholder: 3,152 × 30 = 94,560.", ["Circle a)."], "Read the choices aloud.",
          "Read aloud.", "Circling c). Note it.", reveals="Spots a missing placeholder."),
    ],
})


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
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


def LM(a, b):
    """support card for long multiplication a × b (b 2-digit)."""
    t, o = b // 10, b % 10
    p1, p2 = a * o, a * t * 10
    return SP([f"Build {a:,} with place value counters.", f"Make {o} copies of it: that is line 1, {p1:,}.",
               f"Make {t} copies, then make every counter 10 times bigger: line 2, {p2:,}.", f"Put both together: {a * b:,}."],
              [f"Draw an area model: {a:,} on top, {t * 10} and {o} at the side.", f"{a:,} × {o} = {p1:,}; {a:,} × {t * 10} = {p2:,}.",
               f"Add: {p1:,} + {p2:,} = {a * b:,}."],
              f"“{b} is {t * 10} and {o}. The second line is times {t * 10}, so it holds a 0 in the ones.”",
              [COL(a, b), PVC(p2)])


add_support(L, {
    "prereq": [
        SP(["Build 2,313 with place value counters.", "Make a second copy.", "Count each column: 4,626."], ["Draw 2 bars of 2,313.", "Add them: 4,626."], "“× 2 is 2 groups of 2,313.”", [COL(2313, 2), PVC(4626)]),
        SP(["Build 2,313 three times: 6,939.", "Make every counter 10 times bigger: 69,390."], ["Draw 6,939 on a place value chart.", "Draw arrows: each digit moves 1 place left."], "“× 30 is × 3, then × 10.”", [PVC(6939), PVC(69390)]),
        SP(["Round on number lines: 2,313 is near 2,000; 32 is near 30.", "2 × 3 = 6, so 2 thousands × 3 tens = 6 ten thousands."], ["Draw a rectangle 2,000 by 30.", "Its area: 60,000."], "“Round, multiply, then think of the place value.”",
           [{"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2313]}, PVC(60000)]),
    ],
    "ido": [LM(2342, 21), LM(2313, 32), LM(6324, 33)],
    "wedo": [LM(3142, 21),
             SP(["Build 2,541 four times: 10,164.", "The 4 in 42 is 4 tens, so make every counter 10 times bigger: 101,640."], ["Draw the area model: 2,541 by 40 and 2.", "The 40 part is 101,640, not 10,164."],
                "“The 4 is in the tens place. It is worth 40.”", [COL(2541, 42), PVC(101640)]),
             SP(["Find 4,958 and 26 on number lines.", "4,958 is near 5,000; 26 is near 30.", "5 × 3 = 15: 15 ten thousands = 150,000."], ["Draw a rectangle 5,000 by 30.", "Compare 150,000 with the 3 choices."], "“Round first. Then the answer is easy to find.”",
                [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4958]}, PVC(150000)]),
             LM(4958, 26)],
    "youdo": [LM(2132, 13), LM(3204, 12),
              SP(["Build 1,423 twice: 2,846.", "Make every counter 10 times bigger: 28,460."], ["Draw 2,846 on a chart.", "Arrows: each digit 1 place left."], "“× 20 is × 2, then × 10.”", [PVC(2846), PVC(28460)]),
              LM(3516, 24),
              SP(["Use a place value chart to show 100,000.", "Work out each product: 4,000 × 30 is 12 ten thousands.", "Put the ones above 100,000 on one side."], ["Draw a number line 0 to 150,000.", "Mark 120,000, 50,000, 107,100, 75,000.", "Circle the marks after 100,000."],
                 "“Greater than 100,000 means to the right of it.”", [{"k": "numberline", "from": 0, "to": 150000, "step": 10000, "labels": [0, 50000, 100000, 150000], "marks": [120000, 50000, 107100, 75000]}]),
              SP(["Use play notes: QR 1,250 a box.", "4 boxes: QR 5,000. 20 boxes: QR 25,000.", "Add: QR 30,000."], ["Draw an area model: 1,250 by 20 and 4.", "25,000 + 5,000 = 30,000."], "“Each box costs the same, so we multiply.”", [COL(1250, 24)]),
              SP(["Work out A: 2,345 × 14 on a grid.", "Work out B: 1,860 × 16.", "Lay the 2 answers side by side and subtract: 3,070."], ["Draw 2 bars: A 32,830 and B 29,760.", "Shade the gap: 3,070."], "“First both distances, then the gap.”",
                 [COL(2345, 14), COL(1860, 16), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Plane A", "value": 32830}, {"label": "Plane B", "value": 29760}], "diff": "?"}]),
              SP(["Build 5,402 twice: 10,804.", "The 2 in 24 is 2 tens: make every counter 10 times bigger: 108,040."], ["Draw the area model: 5,402 by 20 and 4.", "The 20 part is 108,040."], "“The tens line needs the 0 in the ones.”", [COL(5402, 24), PVC(108040)])],
    "exit": [LM(1234, 21),
             SP(["Build 3,152 three times: 9,456.", "The 3 in 34 is 3 tens: make every counter 10 times bigger: 94,560."], ["Area model: 3,152 by 30 and 4.", "The 30 part is 94,560."], "“The 3 is worth 30.”", [COL(3152, 34), PVC(94560)])],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 7.", steps=["Find the 9 column on the multiplication chart.", "Read down to 7: 63.", "Write 63."],
         point="9 × 7 is 1 group of 7 less than 10 × 7 = 70: 63.", ell="Frame: “9 times 7 is ___.”", tier2="Use an array of 9 rows of 7.",
         watch="Writing 56 or 72. Response: “10 × 7 = 70. Take away 7.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}],
         support=SP(["Make 10 rows of 7 counters (70).", "Take 1 row away: 63."], ["Draw a 10 by 7 array, cross out 1 row."], "“9 sevens is 1 seven less than 70.”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd0(intro="In this box we multiply 37 × 4.", steps=["Split 37 into 30 and 7.", "30 × 4 = 120 and 7 × 4 = 28.", "120 + 28 = 148."],
         point="4 groups of 37 are 4 groups of 30 and 4 groups of 7.", ell="Frame: “37 times 4 is ___.”", tier2="Build 4 groups of 37 with base 10.",
         watch="Writing 1,228 (12 and 28 side by side). Response: “Add the 2 parts: 120 + 28.”", tools=[{"k": "column", "op": "x", "a": 37, "b": 4}],
         support=SP(["Build 37 four times with rods and cubes.", "Rods: 12 tens = 120. Cubes: 28.", "120 + 28 = 148."], ["Area model: 30 and 7 on top, 4 at the side.", "120 + 28 = 148."], "“4 groups of 30 and 4 groups of 7.”",
                    [{"k": "array", "rows": 4, "cols": 37, "split": 30, "showTotal": True}])),
    _gd0(intro="In this box we round 47,382 to the nearest 1,000.", steps=["The thousands either side: 47,000 and 48,000.", "Halfway is 47,500; 47,382 is before it.", "Write 47,000."],
         point="47,382 is 382 from 47,000 and 618 from 48,000, so 47,000 is the nearest thousand.", ell="Frame: “47,382 is nearer to ___.”", tier2="Mark it on a 47,000 to 48,000 number line.",
         watch="Writing 48,000. Response: “Is 382 past halfway (500)?”", tools=[{"k": "numberline", "from": 47000, "to": 48000, "step": 100, "labels": [47000, 47500, 48000], "marks": [47382]}],
         support=SP(["Lay a 47,000 to 48,000 number line on the floor.", "Stand on 47,382. Which end is nearer?"], ["Draw the line with halfway 47,500.", "Mark 47,382 before halfway."], "“Nearer to 47,000.”",
                    [{"k": "numberline", "from": 47000, "to": 48000, "step": 100, "labels": [47000, 47500, 48000], "marks": [47382]}])),
    _gd0(intro="In this box we add 3/8 + 2/8.", steps=["Both are eighths.", "3 eighths + 2 eighths = 5 eighths.", "Write 5/8."],
         point="The parts are the same size (eighths), so we count the parts: the denominator stays 8.", ell="Frame: “3 eighths and 2 eighths make ___ eighths.”", tier2="Shade a fraction bar in 8 parts.",
         watch="Writing 5/16. Response: “Are the parts still eighths?”", tools=[{"k": "fractionbar", "den": 8, "shaded": 5}],
         support=SP(["Take a fraction strip cut into 8.", "Shade 3 parts, then 2 more.", "Count: 5 eighths."], ["Draw a bar in 8 parts.", "Color 3 red and 2 blue: 5 parts."], "“Eighths plus eighths are still eighths.”", [{"k": "fractionbar", "den": 8, "shaded": 5}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: 4-digit x 2-digit is Grade 5 (5.NBT.B.5)."
