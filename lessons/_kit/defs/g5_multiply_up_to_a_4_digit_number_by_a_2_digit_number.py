"""Grade 5 · Multiply up to a 4-digit number by a 2-digit number (G5 W03).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 7 teaching slides,
worksheet, answers, true or false and its Guide D teaching guide (Curriculum Hub). Long multiplication: multiply by the
ones (1,207 × 6 = 7,242), then by the tens with a 0 placeholder (1,207 × 30 = 36,210), then add (43,452). Estimate
first; 43 × 6 = 258 so 43 × 60 = 2,580. Pictures: a place value column grid (HTh TTh Th H T O) with each partial
product labeled. Simplified for Grade 5 (SPED / ELL). Test formats practised (CCSS NBT test Q6): 3-digit × 2-digit and
4-digit × 2-digit in columns (356 × 47, 4,958 × 26), 4-option multiple choice, compare with &lt; &gt; =, True / False,
2-step word problems with their own working grid (parking lot, tiles in QR), "Explain". Year build yb76."""
from defs._yb76 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, LM, q, digit_cards,
                        MC_T, PV_T, COL_T, GRID_T)


def G(a, b, show=False, **k):
    """a long multiplication grid for a × b with write-in boxes (show=True prints the rows: a worked example)."""
    r1, r2 = a * (b % 10), a * (b // 10 * 10)
    if show:
        return LM(a, b, str(r1), str(r2), str(r1 + r2), **k)
    return LM(a, b, q(r1), q(r2), q(r1 + r2), **k)


WARM4 = [
    calc("9 × 7 =", "63", "Multiply", "fluency"),
    Wm(wq("Write the value of the 6 in 365,021.", None, "{B}"), "60,000", "Write the value of the 6 in 365,021.", "Place value", "last week"),
    Wm(wq("A rectangle is 12 cm long and 5 cm wide. Find the perimeter.", None, "{B} cm"), "34", "Find the perimeter of a 12 cm by 5 cm rectangle.",
       "Perimeter", "last term"),
    calc("4,562 + 3,819 =", "8,381", "Add", "last month"),
]

L = dict(
    id="G5_Multiply_up_to_a_4_digit_number_by_a_2_digit_number", warm_h=30, check_h=46,
    tools=["column", "pvchart", "multchart", "grid"],
    grade="Grade 5",
    title="Multiply up to a 4-digit number by a 2-digit number",
    ican="I can multiply up to a 4-digit number by a 2-digit number: the ones row, the tens row, then add.",
    ccss="5.NBT.B.5",
    wrm="WRM Year 6 · Autumn Block 2 · Step 7",
    prereq=[
        calc("147 × 6 =", "882", "Multiply by 1 digit", "check"),
        Wm(wq("12 × 6 = 72. Find 12 × 60.", None, "12 × 60 = {B}"), "720", "12 × 6 = 72, so 12 × 60 = ___", "Multiply by tens", "check"),
        calc("7,242 + 36,210 =", "43,452", "Add", "check"),
    ],
    intro=dict(
        vocab=[("partial product", "the answer for one row: 1,207 × 6 = 7,242"), ("placeholder", "a 0 in the ones when we multiply by tens"),
               ("estimate", "a close answer from rounded numbers: 1,000 × 40 = 40,000")],
        svg=G(1207, 36, show=True),
        rule="Multiply by the ones. Write a 0 placeholder, then multiply by the tens. Add the 2 rows.",
        stem="___ × ___ ones = ___. ___ × ___ tens = ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 1,207 × 36. Use the column method.", svg=G(1207, 36), work="",
             a="7,242 + 36,210 = 43,452",
             notes="Ones row: 1,207 × 6 = 7,242. Tens row: we multiply by 30, so write 0 first; 1,207 × 3 = 3,621: 36,210. Add: 43,452."),
        dict(prompt="Find 4,267 × 34. Estimate first.", svg=G(4267, 34), work=fr("Estimate: 4,000 × 30 = {B}"),
             a="120,000; 17,068 + 128,010 = 145,078",
             notes="Estimate: 4,000 × 30 = 120,000. Ones row: 4,267 × 4 = 17,068. Tens row: 0, then 4,267 × 3 = 12,801: 128,010. Add: 145,078. Close to 120,000."),
    ],
    wedo=[
        dict(prompt="Find 356 × 47. Complete the column method.", svg=G(356, 47, n=5), work="", a="2,492; 14,240; 16,732"),
        dict(prompt="Find 1,235 × 53. Complete the column method.", svg=G(1235, 53), work="", a="3,705; 61,750; 65,455"),
        dict(prompt="Eman says: “3,257 × 4 = 13,024 is wrong. Look at the ones digit.” Is Eman correct? Circle.",
             work=TF + fr("7 × 4 = {B}, so the ones digit is {B}."), a="True. 7 × 4 = 28, so the ones digit is 8 (3,257 × 4 = 13,028)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 4,036 × 24. Complete the column method.", svg=G(4036, 24), work="", a="16,144; 80,720; 96,864"),
        dict(stars=1, prompt="Find 2,413 × 23. Complete the column method.", svg=G(2413, 23), work="", a="7,239; 48,260; 55,499"),
        dict(stars=1, prompt="Multiply. Use the column method.", work=big("4,958 × 26 ="), calc=True, a="128,908 (29,748 + 99,160)"),
        dict(stars=2, prompt="Which is the best estimate for 2,031 × 29? Circle.", work=mc(["600", "6,000", "60,000", "600,000"]),
             a="c) 60,000 (2,000 × 30)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=fr("1,247 × 37 {B} 2,031 × 29"), a="&lt;", multistep=True),
        dict(stars=2, prompt="A parking lot has 230 rows of 17 spaces. 1,250 cars are parked. Find the number of empty spaces.",
             work=frs("230 × 17 = {B}", "Empty spaces: {B}"), a="3,910; 2,660", multistep=True),
        dict(stars=3, prompt="A floor has 25 rows of 25 tiles. Each tile costs QR 18. Find the cost of all the tiles.",
             work=frs("25 × 25 = {B} tiles", "{B} × 18 = QR {B}"), a="625; QR 11,250", multistep=True),
        dict(stars=3, prompt="Dhiyab says: “4-digit × 2-digit always makes a 6-digit number.” Circle True or False. Explain why.",
             work=TF + fr("1,000 × 10 = {B}"), a="False; 10,000", multistep=True),
    ],
    exit=[
        dict(prompt="Find 312 × 23. Complete the column method.", svg=G(312, 23, n=5), work="", a="936; 6,240; 7,176"),
        dict(prompt="43 × 6 = 258. Find 43 × 60.", work=fr("43 × 60 = {B}"), a="2,580"),
    ],
)
L["student_intro"] = "In this lesson we will multiply up to a 4-digit number by a 2-digit number. We do the ones row, the tens row, then add."
L["guide_url"] = "https://drive.google.com/file/d/1Uo0WCJVMkso_8PJl9QoyiRHxogzZsyXS/view"
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, a ruler picture for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 7 · Multiply up to a 4-digit number by a 2-digit number"
L["guide"] = guide(
    one="Long multiplication multiplies by the ones and by the tens separately, then adds the 2 partial products: “First I multiply by the ones, then by the tens, then I add.”",
    dnm="the tens row is × TENS: write the 0 placeholder first (1,207 × 30 = 36,210, not 3,621). Estimate first to check the size.",
    model="A place value column grid (one digit per box) with the 2 partial products labeled (1,207 × 6, 1,207 × 30) and an estimate beside it.",
    avoid="“Add a zero” as a trick (say “× 3 tens, so the answer is tens”); skipping the estimate; the × 9 and × 99 shortcuts (next step).",
    strands=["multiply (fluency)", "place value (last week)", "perimeter (last term)", "add (last month)"],
    checks=["147 × 6 = 882.", "12 × 6 = 72, so 12 × 60 = 720.", "7,242 + 36,210 = 43,452."],
    gate="if 3-digit × 1-digit with exchange is not secure (147 × 6), stay there: run the instructional assistant pre-teach first.",
    vocab=[("partial product", "the answer for one row"), ("placeholder", "a 0 in the ones for the tens row"), ("estimate", "a close answer from rounded numbers")],
    words=["“Estimate first: about how big is the answer?”", "“Which digit first? The ones.”", "“Before the tens row, what do we write? A 0.”",
           "“Add the 2 partial products. Line up the columns.”"],
    routine="Estimate, ones row, 0 placeholder, tens row, add, compare with the estimate.",
    route=["1,207 × 36: 7,242, 36,210, 43,452.", "4,267 × 34: estimate 120,000; 17,068 + 128,010 = 145,078.", "356 × 47 and 1,235 × 53 together.",
           "Eman: check the ones digit before you work it out."],
    ido_watch=["<b>No placeholder (3,621 for 1,207 × 30):</b> “We multiply by 3 TENS. Ones place: 0.”",
               "<b>Times-table slip (7 × 6 = 48):</b> “Use a known fact: 7 × 3 = 21, double it: 42.”"],
    talk="Partner A does the ones row, partner B the tens row with the placeholder, both add and check the estimate.",
    wedo_watch=["<b>Misaligned rows:</b> “One digit in each box. Ones under ones.”", "<b>Says Eman is wrong:</b> “What is 7 × 4? Which digit is in the ones?”"],
    stuck="Write the 2 rows as separate calculations first (1,235 × 3 and 1,235 × 50), then put them in the grid.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and multiplication charts on the tables.",
    skip="Protect: the column grids (★). Leave the tiles problem and Dhiyab until the method is secure.",
    exits=["936, 6,240, 7,176. Shows: ones row, placeholder, tens row, add.", "2,580. Shows: × 60 is × 6 then × 10 (scaling)."],
    show="Show 1,207 × 36 with the 0 missing in the tens row: “What is wrong? How do you know before you finish?” (The tens row is 10 times too small.)",
    stems="“___ × ___ ones = ___.” “___ × ___ tens = ___, so I write a 0 first.” “___ + ___ = ___.” “My estimate was ___.”",
    support="Grid paper (8 mm), place value headings, a multiplication chart, place value counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partial product, placeholder, estimate.",
                      point="36 is 6 ones and 3 tens, so 1,207 × 36 is 1,207 × 6 plus 1,207 × 30. Each row is one partial product.",
                      ell="Point to each row and say its label: “1,207 × 6”, “1,207 × 30”. Students echo.",
                      student="“1,207 × 6 = 7,242. 1,207 × 30 = 36,210. I add: 43,452.” Rehearse: choral, partner, on your own.",
                      tier2="Write the 2 partial products as separate calculations first. Use grid paper for columns.",
                      watch="Students who forget the placeholder. Response: “We multiply by 3 tens. The answer is tens.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 1 digit.", "7 × 6 = 42, 40 × 6 = 240, 100 × 6 = 600: 882.", ["Ones: 42, write 2, exchange 40 ones for 4 tens.", "Tens: 24 + 4 = 28.", "Hundreds: 6 + 2 = 8."],
          "Frame: “147 × 6 = ___.”", "Place value counters.", "Forgetting the carried 4. Response: “Add the small digit.”",
          stuck="Gate: if this is not secure, practice the short method first.", tools=[COL_T("×", "147", "6")]),
        N("In this problem we multiply by tens.", "12 × 6 = 72, so 12 × 6 tens = 72 tens = 720.", ["12 × 6 = 72.", "72 tens = 720."],
          "Frame: “12 × 6 tens = ___ tens.”", "Place value chart: move 72 one place left.", "Writing 72. Response: “72 tens.”",
          tools=[PV_T(720, ["H", "T", "O"])]),
        N("In this problem we add 2 rows.", "7,242 + 36,210 = 43,452.", ["Line up the columns.", "Add from the ones."], "Frame: “___ + ___ = ___.”",
          "Grid paper.", "Misaligned columns. Response: “Ones under ones.”", tools=[COL_T("+", "7242", "36210")]),
    ],
    "ido": [
        N("In this problem we multiply 1,207 × 36.", "36 = 6 ones + 3 tens, so 1,207 × 36 = 1,207 × 6 + 1,207 × 30 = 7,242 + 36,210 = 43,452.",
          ["Ones row: 1,207 × 6 = 7,242.", "Write 0 in the ones.", "Tens row: 1,207 × 3 = 3,621, so 36,210.", "Add: 43,452."],
          "Point to the side labels as you say them.", "Grid paper with place value headings.", "Writing 3,621 in the tens row. Response: “× 3 tens. Write the 0.”",
          say="“Why the 0?”", tools=[COL_T("×", "1207", "36")]),
        N("In this problem we estimate, then multiply.", "4,000 × 30 = 120,000 is close to 145,078, so the answer makes sense.",
          ["Estimate: 4,000 × 30 = 120,000.", "Ones row: 17,068.", "0, then tens row: 128,010.", "Add: 145,078."], "Frame: “My estimate was ___.”",
          "Write the estimate in a box first.", "Forgetting to carry (7 × 4 = 28). Response: “Write 8, carry 2.”", student="“It is close to my estimate.”",
          tools=[COL_T("×", "4267", "34")]),
    ],
    "wedo": [
        N("In this problem we multiply a 3-digit number by a 2-digit number.", "356 × 7 = 2,492; 356 × 40 = 14,240; 16,732. Same method, shorter top number.",
          ["Ones row: 356 × 7.", "0 placeholder.", "Tens row: 356 × 4.", "Add."], "Partners say the row labels.", "Grid paper.",
          "Writing 1,424 in the tens row. Response: “× 4 tens.”", tools=[COL_T("×", "356", "47")]),
        N("In this problem we complete the column method.", "1,235 × 3 = 3,705; 1,235 × 50 = 61,750; 65,455.", ["Ones row.", "0 placeholder.", "Tens row.", "Add."],
          "Frame: “1,235 × 5 tens = ___.”", "Cover all rows but the one you are on.", "Carry slips (5 × 5 = 25). Response: “Write 5, carry 2.”",
          tools=[COL_T("×", "1235", "53")]),
        N("In this problem we check an answer with the ones digit.", "Only the ones digits make the ones: 7 × 4 = 28, so the answer ends in 8, not 4. Eman is correct.",
          ["Multiply the ones digits: 7 × 4 = 28.", "The ones digit is 8.", "13,024 ends in 4: wrong.", "Circle True."], "Frame: “The ones digit must be ___.”",
          "Point to the ones column only.", "Working out the whole product first. Response: “Look at the ones digits only.”", tools=[MC_T(4)]),
    ],
    "youdo": [
        N("In this problem we complete the column method.", "16,144 + 80,720 = 96,864.", ["Ones row: 4,036 × 4.", "0, tens row: 4,036 × 2.", "Add."],
          "Frame: “4,036 × 4 = ___.”", "Grid paper.", "Skipping the 0 in 4,036 (writing 1,644). Response: “0 tens × 4 = 0 tens: write 0.”",
          tell="“Ones row first. Watch the 0 in 4,036.”", tools=[COL_T("×", "4036", "24")]),
        N("In this problem we complete the column method.", "7,239 + 48,260 = 55,499.", ["Ones row: 2,413 × 3.", "0, tens row: 2,413 × 2.", "Add."],
          "Frame: “2,413 × 2 tens = ___.”", "Grid paper.", "Writing 4,826 in the tens row. Response: “Write the 0.”", tell="“The tens row needs a 0.”",
          tools=[COL_T("×", "2413", "23")]),
        N("In this problem we multiply on grid paper.", "4,958 × 6 = 29,748; 4,958 × 20 = 99,160; 128,908. Estimate: 5,000 × 30 = 150,000.",
          ["Write it in columns.", "Ones row.", "0, tens row.", "Add."], "Frame: “4,958 × 26 = ___.”", "Grid paper with headings.",
          "Lost carries (8 × 6 = 48). Response: “Write 8, carry 4.”", tell="“Estimate first: 5,000 × 30.”", tools=[COL_T("×", "4958", "26")]),
        N("In this problem we estimate.", "2,031 is about 2,000, 29 is about 30: 2,000 × 30 = 60,000.", ["Round each number.", "2 × 3 = 6.", "Count the zeros: 60,000.", "Circle c)."],
          "Frame: “___ is about ___.”", "Number line for rounding.", "Circling 6,000. Response: “2,000 × 30: 2 × 3 = 6 and 4 zeros.”", tell="“Round first.”",
          tools=[MC_T(3)]),
        N("In this problem we compare 2 products.", "1,247 × 37 = 46,139; 2,031 × 29 = 58,899. 46,139 &lt; 58,899.", ["Estimate: 40,000 and 60,000.", "Work out both.", "Compare."],
          "Frame: “___ is less than ___.”", "Grid paper.", "Comparing 37 and 29 only. Response: “Estimate both products.”", tell="“Estimate both first.”",
          tools=[COL_T("×", "1247", "37"), COL_T("×", "2031", "29")]),
        N("In this problem we find the empty spaces.", "230 × 17 = 3,910 spaces in all; 3,910 − 1,250 = 2,660 are empty.", ["230 × 17 = 3,910.", "3,910 − 1,250 = 2,660."],
          "Pre-teach “rows”, “empty”. Frame: “___ spaces are empty.”", "A bar model: 3,910 split into 1,250 and ?.", "Stopping at 3,910. Response: “Some cars are parked.”",
          tell="“2 steps: multiply, then subtract.”", tools=[COL_T("×", "230", "17")]),
        N("In this problem we find the cost of the tiles.", "25 × 25 = 625 tiles; 625 × 18 = 5,000 + 6,250 = QR 11,250.", ["25 × 25 = 625.", "625 × 18 = 11,250.", "Write QR 11,250."],
          "Pre-teach “tile”, “cost”. Frame: “The tiles cost QR ___.”", "Draw a small grid: rows × tiles in a row.", "Stopping at 625. Response: “Each tile costs QR 18.”",
          tell="“2 steps: how many tiles, then the cost.”", reveals="Long multiplication in a 2-step story. Skip if overloaded.", tools=[COL_T("×", "625", "18")]),
        N("In this problem we test Dhiyab's idea.", "The smallest 4-digit × 2-digit is 1,000 × 10 = 10,000: 5 digits. So it is not always 6 digits.",
          ["Try the smallest numbers: 1,000 × 10.", "Count the digits: 5.", "Circle False."], "Frame: “It is false because ___.”",
          "Give the smallest 4-digit number (1,000) and 2-digit number (10).", "Saying True after 1 example. Response: “Try small numbers.”",
          tell="“Test the smallest numbers.”", reveals="Reasons about the size of a product. Skip if overloaded.", tools=[PV_T(10000)]),
    ],
    "exit": [
        N("In this problem we use the column method.", "936 + 6,240 = 7,176.", ["Ones row, 0, tens row, add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 1,560 (no placeholder). Note it.", reveals="Ones row, placeholder, tens row, add."),
        N("In this problem we multiply by tens.", "43 × 60 = 43 × 6 × 10 = 258 tens = 2,580.", ["43 × 6 = 258.", "× 10: 2,580."], "Read the question aloud.", "Read aloud.",
          "Writing 258. Note it.", reveals="× 60 is × 6 then × 10."),
    ],
})

# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _lm(a, b):
    o, t = b % 10, b // 10
    r1, r2 = a * o, a * t * 10
    return _S([f"Split {b} into {t} tens and {o} ones (place value counters: {t} tens, {o} ones).", f"Ones part: {o} groups of {a:,} = {r1:,}.",
               f"Tens part: {t} tens groups of {a:,} = {a * t:,} tens = {r2:,}.", f"Put the 2 parts together: {r1 + r2:,}."],
              [f"Draw an area model: {a:,} along the top, {t * 10} and {o} down the side.", f"Write {r1:,} and {r2:,} in the 2 parts. Add them."],
              f"“{b} is {t * 10} and {o}, so we multiply by each part, then add.”",
              [COL_T("×", str(a), str(b)), COL_T("×", str(a), str(o)), COL_T("×", str(a), str(t * 10))])


SUP = {
    "prereq": [
        _S(["Build 147 with place value counters, 6 times.", "Join the ones: 42 = 4 tens 2 ones. Join the tens: 24 + 4 = 28 tens. Hundreds: 6 + 2 = 8."],
           ["Draw an area model: 100, 40, 7 by 6: 600 + 240 + 42 = 882."], "“Multiply each part, then exchange.”",
           [COL_T("×", "147", "6"), {"k": "barmodel", "mode": "equal", "groups": 6, "each": 147, "total": "?", "answer": 882}]),
        _S(["Make 12 × 6 = 72 with counters.", "Now each counter is a ten: 72 tens = 720."], ["Place value chart: 72 moves 1 column to the left."], "“6 tens is 10 times 6, so the answer is 10 times bigger.”",
           [PV_T(720, ["H", "T", "O"]), {"k": "array", "rows": 6, "cols": 12, "showTotal": True}]),
        _S(["Build 7,242 and 36,210 on a place value chart.", "Join each column from the ones."], ["Write ones under ones. Add each column."], "“Same column, same value.”",
           [COL_T("+", "7242", "36210")]),
    ],
    "ido": [_lm(1207, 36),
            _S(["Round: 4,267 is about 4,000; 34 is about 30. 4 × 3 = 12, so 120,000.", "Then split 34 into 30 and 4: 17,068 + 128,010 = 145,078."],
               ["Draw an area model 4,267 by 30 and 4.", "Check: 145,078 is close to 120,000."], "“Estimate first: is the answer sensible?”",
               [COL_T("×", "4267", "34"), COL_T("×", "4267", "4"), COL_T("×", "4267", "30")])],
    "wedo": [_lm(356, 47), _lm(1235, 53),
             _S(["Make 4 groups of 7 ones counters: 28. The ones digit is 8.", "The other digits only make tens, hundreds and thousands."], ["Ring only the ones column: 7 × 4."],
                "“Only the ones digits make the ones.”", [MC_T(4), COL_T("×", "3257", "4")])],
    "youdo": [_lm(4036, 24), _lm(2413, 23), _lm(4958, 26),
              _S(["Round 2,031 to 2,000 and 29 to 30.", "2 thousands × 3 tens = 6 ten thousands = 60,000."], ["Mark 2,031 near 2,000 and 29 near 30 on number lines."],
                 "“Round, then multiply the round numbers.”", [{"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [60000, 58899]}]),
              _S(["Estimate both: 1,000 × 40 = 40,000 and 2,000 × 30 = 60,000.", "Work out both: 46,139 and 58,899."], ["Mark both on a number line 0 to 100,000."],
                 "“Estimate both first.”", [COL_T("×", "1247", "37"), COL_T("×", "2031", "29")]),
              _S(["Find all the spaces: 230 × 17 = 3,910.", "Take away 1,250 parked cars: 2,660."], ["Draw a bar: 3,910 = 1,250 + ?."], "“All spaces, then take away the full ones.”",
                 [COL_T("×", "230", "17"), {"k": "barmodel", "mode": "partwhole", "whole": 3910, "parts": [1250, "?"], "answer": 2660}]),
              _S(["Build a small 25 by 25 grid (or count rows of 25): 625 tiles.", "625 × 18: 625 × 10 = 6,250 and 625 × 8 = 5,000. Total QR 11,250."],
                 ["Draw an area model 625 by 10 and 8."], "“How many tiles, then the cost of all.”",
                 [COL_T("×", "625", "18"), COL_T("×", "625", "8"), COL_T("×", "625", "10")]),
              _S(["Try the smallest numbers: 1,000 × 10.", "Put 1,000 on a place value chart; × 10 moves it 1 column: 10,000 (5 digits)."], ["Write the digits in boxes: 1 0 0 0 0."],
                 "“One example that does not work makes it false.”", [PV_T(10000)])],
    "exit": [_lm(312, 23),
             _S(["Make 43 × 6 = 258 with counters.", "Each counter is now a ten: 258 tens = 2,580."], ["Place value chart: 258 moves 1 column left."], "“60 is 6 tens.”",
                 [PV_T(2580, ["Th", "H", "T", "O"])])],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[COL_T("×", "312", "23")]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[PV_T(2580, ["Th", "H", "T", "O"])]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 9 by 7.", steps=["10 × 7 = 70.", "Take 1 seven: 63."], point="9 sevens is 1 seven less than 10 sevens.", ell="Frame: “9 times 7 is ___.”",
        tier2="Read down the 7 column of the chart.", watch="Writing 72. Response: “70 take away 7.”", tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}],
        support=_S(["Build 10 rows of 7 cubes: 70. Take away 1 row: 63."], ["Draw a 9 by 7 array."], "“10 sevens take away 1 seven.”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd(intro="We find the value of a digit.", steps=["Find the 6.", "Its column: ten thousands.", "Write 60,000."], point="A digit's value is the digit times its column.",
        ell="Frame: “The 6 is worth ___.”", tier2="Use a place value chart.", watch="Writing 6,000. Response: “Count the columns from the ones.”", tools=[PV_T(365021)],
        support=_S(["Put 365,021 on a place value chart.", "Keep only the 6 counters in TTh: 60,000."], ["Write the column names over the digits."], "“The column tells the value.”", [PV_T(365021), PV_T(60000)])),
    _gd(intro="We find the perimeter.", steps=["12 + 5 + 12 + 5.", "34 cm."], point="Perimeter is the distance all the way around: add every side.", ell="Frame: “The perimeter is ___ cm.”",
        tier2="Trace the 4 sides.", watch="Writing 17 or 60. Response: “All the way around.”", tools=[{"k": "grid", "cols": 14, "rows": 7}],
        support=_S(["Make the rectangle with straws: 2 of 12 cm, 2 of 5 cm.", "Lay them end to end: 34 cm."], ["Draw it on squared paper. Write each side."], "“All 4 sides.”",
                   [{"k": "grid", "cols": 14, "rows": 7}])),
    _gd(intro="We add 4-digit numbers.", steps=["Ones 2 + 9 = 11: exchange.", "Tens 6 + 1 + 1 = 8. Hundreds 5 + 8 = 13: exchange.", "Thousands 4 + 3 + 1 = 8: 8,381."],
        point="10 in a column makes 1 in the next column.", ell="Frame: “4,562 add 3,819 is ___.”", tier2="Use the column method.", watch="Writing 7,381. Response: “Where did the exchanged thousand go?”",
        tools=[COL_T("+", "4562", "3819")],
        support=_S(["Build both numbers with base-10. Join each column; swap 10 for 1."], ["Write ones under ones; write each exchange small."], "“10 ones make 1 ten.”",
                   [COL_T("+", "4562", "3819"), PV_T(4562, ["Th", "H", "T", "O"])])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# areamodel column pvchart multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "pvchart", "digits": 365021}, {"k": "arrowcards", "n": "365021"}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [365021]}],
        [{"k": "grid", "cols": 14, "rows": 7}, {"k": "array", "rows": 7, "cols": 14, "showTotal": True}, {"k": "perimeter", "sides": [14, 7, 14, 7], "show": "both", "units": True}],
        [{"k": "column", "op": "+", "a": "4562", "b": "3819", "mode": "steps"}, {"k": "pvchart", "digits": 4562, "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 4562, "b": 3819, "op": "+"}],
    ],
    "prereq": [
        [{"k": "areamodel", "a": 147, "b": 6, "split": "place"}, {"k": "column", "op": "×", "a": "147", "b": "6", "mode": "steps"}, {"k": "pvchart", "digits": "147", "cols": ["H", "T", "O"]}],
        [{"k": "areamodel", "a": 12, "b": 6, "split": "place"}, {"k": "column", "op": "x", "a": "12", "b": "6", "mode": "steps"}, {"k": "pvchart", "digits": 720, "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "+", "a": "7242", "b": "36210", "mode": "steps"}, {"k": "pvchart", "digits": "7242", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 7242, "to": 43452, "jumps": [[7242, 43452, "+36210"]]}],
    ],
    "ido": [
        [{"k": "areamodel", "a": 1207, "b": 36, "split": "place"}, {"k": "column", "op": "×", "a": "1207", "b": "36", "mode": "steps"}, {"k": "pvchart", "digits": "1207", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "areamodel", "a": 4267, "b": 34, "split": "place"}, {"k": "column", "op": "×", "a": "4267", "b": "34", "mode": "steps"}, {"k": "pvchart", "digits": "4267", "cols": ["Th", "H", "T", "O"]}],
    ],
    "wedo": [
        [{"k": "areamodel", "a": 356, "b": 47, "split": "place"}, {"k": "column", "op": "×", "a": "356", "b": "47", "mode": "steps"}, {"k": "pvchart", "digits": "356", "cols": ["H", "T", "O"]}],
        [{"k": "areamodel", "a": 1235, "b": 53, "split": "place"}, {"k": "column", "op": "×", "a": "1235", "b": "53", "mode": "steps"}, {"k": "pvchart", "digits": "1235", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "areamodel", "a": 3257, "b": 4, "split": "place"}, {"k": "column", "op": "×", "a": "3257", "b": "4", "mode": "steps"}, {"k": "pvchart", "digits": "3257", "cols": ["Th", "H", "T", "O"]}],
    ],
    "youdo": [
        [{"k": "areamodel", "a": 4036, "b": 24, "split": "place"}, {"k": "column", "op": "×", "a": "4036", "b": "24", "mode": "steps"}, {"k": "pvchart", "digits": "4036", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "areamodel", "a": 2413, "b": 23, "split": "place"}, {"k": "column", "op": "×", "a": "2413", "b": "23", "mode": "steps"}, {"k": "pvchart", "digits": "2413", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "areamodel", "a": 4958, "b": 26, "split": "place"}, {"k": "column", "op": "×", "a": "4958", "b": "26", "mode": "steps"}, {"k": "pvchart", "digits": "4958", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "areamodel", "a": 2031, "b": 29, "split": "place"}, {"k": "column", "op": "x", "a": "2,031", "b": "29", "mode": "steps"}, {"k": "pvchart", "digits": "2,031", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "areamodel", "a": 1247, "b": 37, "split": "place"}, {"k": "column", "op": "×", "a": "1247", "b": "37", "mode": "steps"}, {"k": "pvchart", "digits": "1247", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "barbuilder", "story": "A parking lot has 230 rows of 17 spaces. 1,250 cars are parked. Find the number of empty spaces.", "target": {"mode": "partwhole", "whole": 3910, "parts": [1250, "?"], "answer": 2660, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 3910, "parts": [1250, "?"], "answer": 2660}, {"k": "areamodel", "a": 230, "b": 17, "split": "place"}],
        [{"k": "areamodel", "a": 625, "b": 18, "split": "place"}, {"k": "column", "op": "×", "a": "625", "b": "18", "mode": "steps"}, {"k": "pvchart", "digits": "625", "cols": ["H", "T", "O"]}],
        [{"k": "areamodel", "a": 1000, "b": 10, "split": "place"}, {"k": "column", "op": "x", "a": "1,000", "b": "10", "mode": "steps"}, {"k": "pvchart", "digits": 10000}],
    ],
    "exit": [
        [{"k": "areamodel", "a": 312, "b": 23, "split": "place"}, {"k": "column", "op": "×", "a": "312", "b": "23", "mode": "steps"}, {"k": "pvchart", "digits": "312", "cols": ["H", "T", "O"]}],
        [{"k": "areamodel", "a": 43, "b": 6, "split": "place"}, {"k": "column", "op": "x", "a": "43", "b": "6", "mode": "steps"}, {"k": "pvchart", "digits": 2580, "cols": ["Th", "H", "T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "digits": 365021}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [365021]}),
        ({"k": "array", "rows": 7, "cols": 14, "showTotal": True}, {"k": "grid", "cols": 14, "rows": 7}),
        ({"k": "base10", "a": 4562, "b": 3819, "op": "+"}, {"k": "column", "op": "+", "a": "4562", "b": "3819", "mode": "steps"}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "147", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 147, "b": 6, "split": "place"}),
        ({"k": "counters", "n": 72, "rows": 12}, {"k": "pvchart", "digits": 720, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": "7242", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "column", "op": "+", "a": "7242", "b": "36210", "mode": "steps"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "1207", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 1207, "b": 36, "split": "place"}),
        ({"k": "pvchart", "digits": "4267", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 4267, "b": 34, "split": "place"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "356", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 356, "b": 47, "split": "place"}),
        ({"k": "pvchart", "digits": "1235", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 1235, "b": 53, "split": "place"}),
        ({"k": "pvchart", "digits": "3257", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "×", "a": "3257", "b": "4", "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "4036", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 4036, "b": 24, "split": "place"}),
        ({"k": "pvchart", "digits": "2413", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 2413, "b": 23, "split": "place"}),
        ({"k": "pvchart", "digits": "4958", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 4958, "b": 26, "split": "place"}),
        ({"k": "pvchart", "digits": "2,031", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [60000, 58899]}),
        ({"k": "pvchart", "digits": "1247", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "×", "a": "1247", "b": "37", "mode": "steps"}),
        ({"k": "pvchart", "digits": "230", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 3910, "parts": [1250, "?"], "answer": 2660}),
        ({"k": "pvchart", "digits": "625", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 625, "b": 18, "split": "place"}),
        ({"k": "pvchart", "digits": 10000}, {"k": "column", "op": "x", "a": "1,000", "b": "10", "mode": "steps"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "312", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 312, "b": 23, "split": "place"}),
        ({"k": "pvchart", "digits": 2580, "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "x", "a": "43", "b": "6", "mode": "steps"}),
    ],
})
