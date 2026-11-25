"""Grade 5 · Multiply up to a 4-digit number by a 2-digit number (G5 W03).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 7 teaching slides,
worksheet, answers, true or false and its Guide D teaching guide (Curriculum Hub). Long multiplication: multiply by the
ones (1,207 × 6 = 7,242), then by the tens with a 0 placeholder (1,207 × 30 = 36,210), then add (43,452). Estimate
first; 43 × 6 = 258 so 43 × 60 = 2,580. Pictures: a place value column grid (HTh TTh Th H T O) with each partial
product labeled. Simplified for Grade 5 (SPED / ELL). Test formats practised (CCSS NBT test Q6): 3-digit × 2-digit and
4-digit × 2-digit in columns (356 × 47, 4,958 × 26), 4-option multiple choice, compare with &lt; &gt; =, True / False,
2-step word problems with their own working grid (car park, tiles in QR), "Explain". Year build yb76."""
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
    Wm(wq("A rectangle is 12 cm long and 5 cm wide. Find the perimeter.", None, "{B} cm"), "34", "Perimeter of a 12 cm by 5 cm rectangle = ___ cm",
       "Perimeter", "last term"),
    calc("34,562 + 21,315 =", "55,877", "Add", "last month"),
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
        Wm(wq("Add.", None, "7,242 + 36,210 = {B}"), "43,452", "7,242 + 36,210 = ___", "Add", "check"),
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
        dict(prompt="Eva says: “3,257 × 4 = 13,024 is wrong. Look at the ones digit.” Is Eva correct? Circle.",
             work=TF + fr("7 × 4 = {B}, so the ones digit is {B}."), a="True. 7 × 4 = 28, so the ones digit is 8 (3,257 × 4 = 13,028)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 4,036 × 24. Complete the column method.", svg=G(4036, 24), work="", a="16,144; 80,720; 96,864"),
        dict(stars=1, prompt="Find 2,413 × 23. Complete the column method.", svg=G(2413, 23), work="", a="7,239; 48,260; 55,499"),
        dict(stars=1, prompt="Multiply. Use the column method.", work=big("4,958 × 26 ="), calc=True, a="128,908 (29,748 + 99,160)"),
        dict(stars=2, prompt="Which is the best estimate for 2,031 × 29? Circle.", work=mc(["600", "6,000", "60,000", "600,000"]),
             a="c) 60,000 (2,000 × 30)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=fr("1,247 × 37 {B} 2,031 × 29"), a="&lt; (46,139 &lt; 58,899)", multistep=True),
        dict(stars=2, prompt="A car park has 230 rows of 17 spaces. 1,250 cars are parked. How many spaces are empty?",
             work=frs("230 × 17 = {B}", "Empty spaces: {B}"), a="3,910; 2,660", multistep=True),
        dict(stars=3, prompt="A floor has 25 rows of 25 tiles. Each tile costs QR 18. Find the cost of all the tiles.",
             work=frs("25 × 25 = {B} tiles", "{B} × 18 = QR {B}"), a="625; QR 11,250", multistep=True),
        dict(stars=3, prompt="Dexter says: “4-digit × 2-digit always makes a 6-digit number.” Circle True or False. Explain why.",
             work=TF + fr("1,000 × 10 = {B}"), a="False; 10,000", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 312 × 23. Complete the column method.", svg=G(312, 23, n=5), work="", a="936; 6,240; 7,176"),
        dict(wide=True, prompt="43 × 6 = 258. Find 43 × 60.", work=fr("43 × 60 = {B}"), a="2,580"),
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
    gate="if 3-digit × 1-digit with exchange is not secure (147 × 6), stay there: run the TA pre-teach first.",
    vocab=[("partial product", "the answer for one row"), ("placeholder", "a 0 in the ones for the tens row"), ("estimate", "a close answer from rounded numbers")],
    words=["“Estimate first: about how big is the answer?”", "“Which digit first? The ones.”", "“Before the tens row, what do we write? A 0.”",
           "“Add the 2 partial products. Line up the columns.”"],
    routine="Estimate, ones row, 0 placeholder, tens row, add, compare with the estimate.",
    route=["1,207 × 36: 7,242, 36,210, 43,452.", "4,267 × 34: estimate 120,000; 17,068 + 128,010 = 145,078.", "356 × 47 and 1,235 × 53 together.",
           "Eva: check the ones digit before you work it out."],
    ido_watch=["<b>No placeholder (3,621 for 1,207 × 30):</b> “We multiply by 3 TENS. Ones place: 0.”",
               "<b>Times-table slip (7 × 6 = 48):</b> “Use a known fact: 7 × 3 = 21, double it: 42.”"],
    talk="Partner A does the ones row, partner B the tens row with the placeholder, both add and check the estimate.",
    wedo_watch=["<b>Misaligned rows:</b> “One digit in each box. Ones under ones.”", "<b>Says Eva is wrong:</b> “What is 7 × 4? Which digit is in the ones?”"],
    stuck="Write the 2 rows as separate calculations first (1,235 × 3 and 1,235 × 50), then put them in the grid.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and multiplication charts on the tables.",
    skip="Protect: the column grids (★). Leave the tiles problem and Dexter until the method is secure.",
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
        N("In this problem we multiply by 1 digit.", "7 × 6 = 42, 40 × 6 = 240, 100 × 6 = 600: 882.", ["Ones: 42, write 2, carry 4.", "Tens: 24 + 4 = 28.", "Hundreds: 6 + 2 = 8."],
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
        N("In this problem we check an answer with the ones digit.", "Only the ones digits make the ones: 7 × 4 = 28, so the answer ends in 8, not 4. Eva is correct.",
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
        N("In this problem we test Dexter's idea.", "The smallest 4-digit × 2-digit is 1,000 × 10 = 10,000: 5 digits. So it is not always 6 digits.",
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
