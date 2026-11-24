"""G4 · Add tenths and hundredths (rename tenths as hundredths). Custom CCSS lesson #28 (4.NF.C.5).
No White Rose step exists. Sources: the CCSS standard 4.NF.C.5 (express a fraction with denominator 10 as an equivalent
fraction with denominator 100, and use this to add two fractions with denominators 10 and 100: 3/10 + 4/100 = 34/100).
The standard has no Essential Element of its own (the site points to a Grade 7 one), so the Tier 2 notes use hundred
grids and fraction strips. Pictures: 10 by 10 grids (1 whole) with tenths as blue columns and hundredths as orange
squares, and the 3-line working: rename, add, answer."""
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (grid100, xeq, col, side, frame, finish, sheet_guide, warm_guide, counters, chain)

FB = lambda den, k: {"k": "fractionbar", "den": den, "shaded": k}
DG = {"k": "decimalgrid"}


def work3(t, h, order="th", fs=32):
    """the working: t/10 + h/100 = __/100 + h/100 = __/100 (order 'ht' writes the hundredths first)."""
    a, b = ((t, 10), (h, 100)) if order == "th" else ((h, 100), (t, 10))
    a2, b2 = ((None, 100), (h, 100)) if order == "th" else ((h, 100), (None, 100))
    return xeq([a, "+", b, "=", a2, "+", b2, "=", (None, 100)], fs=fs)


def pic(t, h, order="th", fs=32):
    a, b = ((t, 10), (h, 100)) if order == "th" else ((h, 100), (t, 10))
    a2, b2 = ((None, 100), (h, 100)) if order == "th" else ((h, 100), (None, 100))
    eq = col(xeq([a, "+", b], fs=fs), xeq(["=", a2, "+", b2, "=", (None, 100)], fs=fs), gap=0)
    return side(grid100(t, h, cell=24), eq, gap=26)


L = dict(
    id="G4_Add_tenths_and_hundredths", warm_h=30, check_h=48,
    tools=["decimalgrid", "fractionbar", "numberline", "grid"],
    grade="Grade 4",
    title="Add tenths and hundredths (rename tenths as hundredths)",
    ican="I can rename tenths as hundredths and add them.",
    ccss="4.NF.C.5",
    wrm="Custom CCSS lesson · #28",
    student_intro="In this lesson we will rename tenths as hundredths and add.",
    warm4=[
        dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete the chain.<div class="vis">{chain([6, None, None], ["× 10", "× 10"], fs=30, gap=96)}</div>', a="60, 600",
             slide="Complete: 6 × 10 = ___, then × 10 = ___", strand="Place value", when="last term"),
        dict(q='<p class="big">1,236 × 4 =</p>', a="4,944", slide="1,236 × 4 = ___", strand="Multiply", when="last term", calc=True),
        dict(q=f'Find 2/5 of 30.<div class="vis">{counters(5, 6, 1, r=16, cols=2, ggap=16)}</div><p class="frame">{BOX}</p>',
             a="12", slide="Find 2/5 of 30.", strand="Fractions", when="last month"),
    ],
    prereq=[
        dict(q=f'Write as a fraction.<div class="vis">{xeq(["23 hundredths =", (None, 100)], fs=34)}</div>', a="23/100", slide="Write 23 hundredths as a fraction."),
        dict(q=f'Complete.<div class="vis">{xeq([(1, 10), "=", (None, 100)], fs=40)}</div>', a="10/100", slide="1/10 = ___/100"),
        dict(q=f'Find the sum.<div class="vis">{xeq([(3, 10), "+", (4, 10), "=", (None, 10)], fs=40)}</div>', a="7/10", slide="3/10 + 4/10 = ___/10"),
    ],
    intro=dict(
        vocab=[("tenth", "1 of 10 equal parts of 1 whole"), ("hundredth", "1 of 100 equal parts of 1 whole"),
               ("equivalent fractions", "fractions with the same value: 3/10 = 30/100")],
        svg=side(grid100(3, 4, cell=24), col(xeq([(3, 10), "+", (4, 100)], fs=32), xeq(["=", (30, 100), "+", (4, 100), "=", (34, 100)], fs=32), gap=0), gap=26),
        rule="Rename the tenths as hundredths: 1 tenth = 10 hundredths. Then add the hundredths.",
        stem="___ tenths = ___ hundredths. ___ hundredths + ___ hundredths = ___ hundredths.",
    ),
    ido=[
        dict(prompt="Find 3/10 + 4/100.", svg=pic(3, 4), a="30/100 + 4/100 = 34/100"),
        dict(prompt="Find 6/10 + 25/100.", svg=work3(6, 25, fs=36), a="60/100 + 25/100 = 85/100"),
        dict(prompt="Find 4/100 + 7/10.", svg=work3(7, 4, "ht", fs=36), a="4/100 + 70/100 = 74/100"),
    ],
    wedo=[
        dict(prompt="Find 2/10 + 5/100.", svg=pic(2, 5), a="20/100 + 5/100 = 25/100"),
        dict(prompt="Find 5/10 + 32/100.", svg=work3(5, 32, fs=36), a="50/100 + 32/100 = 82/100"),
        dict(prompt="Find 9/100 + 1/10.", svg=work3(1, 9, "ht", fs=36), a="9/100 + 10/100 = 19/100"),
        dict(prompt="Tiny says 3/10 + 4/100 = 7/110. Is Tiny right?", svg=grid100(3, 4, cell=20),
             work=choices(["Yes", "No"]) + f'<div class="vis">{xeq([(3, 10), "+", (4, 100), "=", (None, 100)], fs=30)}</div>',
             a="No. 3/10 + 4/100 = 34/100."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/10 + 6/100.", svg=pic(1, 6), a="10/100 + 6/100 = 16/100"),
        dict(stars=1, prompt="Find 4/10 + 3/100.", svg=work3(4, 3, fs=36), a="40/100 + 3/100 = 43/100"),
        dict(stars=1, prompt="Complete.", svg=side(grid100(7, 0, cell=22), xeq([(7, 10), "=", (None, 100)], fs=40), gap=26), a="70/100"),
        dict(stars=2, prompt="Find 8/10 + 11/100.", svg=work3(8, 11, fs=36), a="80/100 + 11/100 = 91/100"),
        dict(stars=2, prompt="Find 15/100 + 6/10.", svg=work3(6, 15, "ht", fs=36), a="15/100 + 60/100 = 75/100"),
        dict(stars=2, prompt="Find the missing number.", svg=xeq([(3, 10), "+", (None, 100), "=", (52, 100)], fs=40), a="22/100 (30/100 + 22/100 = 52/100)"),
        dict(stars=3, prompt="Find 3/10 + 2/10 + 7/100.", svg=col(xeq([(3, 10), "+", (2, 10), "+", (7, 100), "=", (None, 10), "+", (7, 100)], fs=32),
                                                                   xeq(["=", (None, 100), "+", (7, 100), "=", (None, 100)], fs=32), gap=0),
             a="5/10 + 7/100 = 50/100 + 7/100 = 57/100"),
        dict(stars=3, prompt="Mona reads 4/10 of a book on Monday. Mona reads 35/100 on Tuesday. Find how much Mona reads in all.",
             svg=work3(4, 35, fs=34), a="40/100 + 35/100 = 75/100 of the book"),
    ],
    exit=[
        dict(wide=True, prompt="Find 5/10 + 7/100.", svg=xeq([(5, 10), "+", (7, 100), "=", (None, 100), "+", (7, 100), "=", (None, 100)], fs=40), a="50/100 + 7/100 = 57/100"),
        dict(wide=True, prompt="Find 2/100 + 6/10.", svg=xeq([(2, 100), "+", (6, 10), "=", (2, 100), "+", (None, 100), "=", (None, 100)], fs=40), a="2/100 + 60/100 = 62/100"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.NF.C.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Rename the tenths as hundredths, then add the hundredths: “3 tenths = 30 hundredths. 30 hundredths + 4 hundredths = 34 hundredths.”</p>
<div class="dnm"><b>Do not miss:</b> we only add fractions with the same denominator; never add the denominators (7/110 is wrong). 1 tenth is a whole column of 10 squares.</div>
<h4>Key model</h4><p>A 10 by 10 grid: tenths are blue columns, hundredths are orange squares; then 3 lines: rename, add, answer.</p>
<h4>Avoid</h4><p>Decimal notation and totals over 1 (later lessons).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, place value, multiply, fraction of an amount.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read hundredths on a grid.</li><li>1/10 = 10/100.</li><li>Add tenths: 3/10 + 4/10.</li></ul>
<div class="dnm"><b>Gate:</b> if 1/10 = 10/100 is not secure, shade one column of a hundred grid and count the squares.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 1 of 10 equal parts of 1 whole</li><li><b>hundredth</b> = 1 of 100 equal parts of 1 whole</li><li><b>equivalent fractions</b> = same value: 3/10 = 30/100</li></ul>
<h4>Teacher words</h4><ul><li>“Same denominator first. Rename the tenths.”</li><li>“1 column is 1 tenth. It is 10 hundredths.”</li></ul>
<h4>Routine</h4><p>Line 1: the problem. Line 2: rename the tenths. Line 3: add the hundredths. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3/10 + 4/100 on a grid.</li><li>6/10 + 25/100.</li><li>Hundredths first: 4/100 + 7/10.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding tops and bottoms</b> (7/110): “Same denominator first. Rename 3/10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A renames the tenths, B adds; then swap.</p>
<h4>Watch for</h4><ul><li><b>Renaming the hundredths too</b>: “Only the tenths change. The hundredths stay.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred grids and colored pencils on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: two ★ grid problems and one ★★. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/10 + 7/100 = 57/100. Shows: renames tenths.</li><li>2/100 + 6/10 = 62/100. Shows: renames when the tenths come second.</li></ul>
<h4>Show call</h4><p>Show 4/10 + 5/100 = 9/100. “What went wrong?”</p>""",
    "Sheet": sheet_guide("“___ tenths = ___ hundredths.” “___ hundredths + ___ hundredths = ___ hundredths.”", "Hundred grids, colored pencils (blue for tenths, orange for hundredths), fraction strips."),
}
L["warm_guide"] = warm_guide(["multiply facts", "place value", "multiply", "fraction of an amount"], "Give a multiplication chart for box 1 and grid paper for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will rename tenths as hundredths and add.",
    point="Rename the tenths as hundredths, then add the hundredths: 3/10 + 4/100 = 30/100 + 4/100 = 34/100.",
    ell="Pre-teach tenth, hundredth, equivalent fractions. Point to a column (tenth) and a square (hundredth). Frame: “___ tenths = ___ hundredths.”",
    student="“3 tenths = 30 hundredths. 30 hundredths + 4 hundredths = 34 hundredths.” Choral, partner, alone.",
    tier2="Shade the tenths blue and the hundredths orange on a real hundred grid, then count all the shaded squares.",
    watch="Students who add the denominators (7/110). Response: “Same denominator first. Rename the tenths.”")

finish(L, {
    "prereq": [
        dict(intro="We write the fraction shaded.", point="23 of 100 squares: 23/100.", steps=["Count the shaded squares: 23.", "The whole has 100 squares.", "Write 23/100."],
             ell="Frame: “___ out of 100 squares: ___ hundredths.”", tier2="Count the full column first: 10, then 11 ... 23.",
             watch="Writing 23/10. Response: “How many squares in the whole grid?”", tools=[DG]),
        dict(intro="We rename 1 tenth.", point="1 column = 10 squares: 1/10 = 10/100.", steps=["1 tenth is 1 column.", "Count the squares: 10.", "Write 10/100."],
             ell="Frame: “1 tenth = ___ hundredths.”", tier2="Shade 1 column on a hundred grid.",
             watch="Writing 1/100. Response: “Count the squares in the column.”", tools=[DG, FB(10, 1)]),
        dict(intro="We add tenths.", point="Same denominator: add the numerators. 7/10.", steps=["Both are tenths.", "3 + 4 = 7.", "Write 7/10."],
             ell="Frame: “3 tenths + 4 tenths = ___ tenths.”", tier2="Fraction bar in tenths: shade 3, then 4.",
             watch="Writing 7/20. Response: “Tenths + tenths = tenths.”", tools=[FB(10, 7)],
             stuck="Gate: if students add denominators here, practice with fraction bars first."),
    ],
    "ido": [
        dict(intro="We find 3/10 + 4/100.", point="3/10 = 30/100; 30/100 + 4/100 = 34/100.",
             steps=["3 tenths: 3 blue columns.", "Rename: 30 hundredths.", "Add 4 hundredths: 34/100."],
             say="“Each column is 10 hundredths. 3 columns are 30 hundredths.”", student="“3 tenths = 30 hundredths. 30 + 4 = 34 hundredths.”",
             ell="Point to columns and squares. Frame: “___ tenths = ___ hundredths.”", tier2="Count the squares: 10, 20, 30, 31 ... 34.",
             watch="Writing 7/110. Response: “Same denominator first.”", tools=[DG]),
        dict(intro="We find 6/10 + 25/100.", point="60/100 + 25/100 = 85/100.",
             steps=["Rename 6/10 = 60/100.", "Add 25 hundredths.", "85/100."],
             say="“6 columns are 60 hundredths.”", student="“60 hundredths + 25 hundredths = 85 hundredths.”",
             ell="Frame: “___ hundredths + ___ hundredths = ___ hundredths.”", tier2="Count on in tens: 60, 70, 80, then 85.",
             watch="Writing 31/100. Response: “Rename the 6 tenths first.”", tools=[DG]),
        dict(intro="We find 4/100 + 7/10.", point="The tenths come second. Rename them: 4/100 + 70/100 = 74/100.",
             steps=["Find the tenths: 7/10.", "Rename: 70/100.", "Add: 74/100."],
             say="“Which one is tenths? Rename that one.”", student="“7 tenths = 70 hundredths. 4 + 70 = 74 hundredths.”",
             ell="Point to the denominator. Frame: “The tenths are ___.”", tier2="Circle the denominator 10 in red.",
             watch="Renaming 4/100 as 40/100. Response: “Only tenths change.”", tools=[DG]),
    ],
    "wedo": [
        dict(intro="We find 2/10 + 5/100.", point="20/100 + 5/100 = 25/100.", steps=["Rename 2/10 = 20/100.", "Add 5.", "25/100."],
             ell="Partners: A renames, B adds.", tier2="Shade on a real hundred grid.",
             watch="Writing 7/100. Response: “2 columns are how many squares?”", tools=[DG]),
        dict(intro="We find 5/10 + 32/100.", point="50/100 + 32/100 = 82/100.", steps=["Rename 5/10 = 50/100.", "Add 32.", "82/100."],
             ell="Frame: “___ tenths = ___ hundredths.”", tier2="Forced choice: “5/10 is 5/100 or 50/100?”",
             watch="Writing 37/100. Response: “Rename the tenths first.”", tools=[DG]),
        dict(intro="We find 9/100 + 1/10.", point="9/100 + 10/100 = 19/100.", steps=["Find the tenths: 1/10.", "Rename: 10/100.", "Add: 19/100."],
             ell="Frame: “1 tenth = ___ hundredths.”", tier2="Circle the tenths.",
             watch="Writing 10/100. Response: “Add the 9 hundredths too.”", tools=[DG]),
        dict(intro="We check what Tiny says.", point="We do not add denominators. 3/10 + 4/100 = 34/100.",
             steps=["Look at the grid: 34 squares are shaded.", "34/100, not 7/110.", "Circle No."],
             say="“Count the shaded squares. Is it 7?”", student="“No. It is 34/100.”",
             ell="Frame: “I do not agree because ___.”", tier2="Count the shaded squares on the grid.",
             watch="Agreeing because 3 + 4 = 7. Response: “3 tenths is 30 hundredths.”", tools=[DG]),
    ],
    "youdo": [
        dict(intro="Find 1/10 + 6/100.", point="10/100 + 6/100 = 16/100.", steps=["1. Rename 1/10 = 10/100.", "2. Add the hundredths.", "3. Write 16/100."],
             tell="“1 column is 10 squares.”", ell="Frame: “1 tenth = ___ hundredths.”", tier2="Count the shaded squares.",
             watch="Writing 7/100. Response: “Rename the tenth first.”", tools=[DG]),
        dict(intro="Find 4/10 + 3/100.", point="40/100 + 3/100 = 43/100.", steps=["1. Rename 4/10 = 40/100.", "2. Add 3.", "3. Write 43/100."],
             tell="“Count the columns in tens.”", ell="Frame: “___ hundredths + ___ hundredths = ___ hundredths.”", tier2="Count on: 40, 41, 42, 43.",
             watch="Writing 7/110. Response: “Same denominator first.”", tools=[DG]),
        dict(intro="Complete: 7/10 = ___/100.", point="7 columns = 70 squares.", steps=["1. Count the columns: 7.", "2. Each is 10 hundredths.", "3. Write 70."],
             tell="“Count the squares in tens.”", ell="Frame: “7 tenths = ___ hundredths.”", tier2="Count in tens with a finger.",
             watch="Writing 7. Response: “How many squares?”", tools=[DG]),
        dict(intro="Find 8/10 + 11/100.", point="80/100 + 11/100 = 91/100.", steps=["1. Rename 8/10.", "2. Add 11 hundredths.", "3. Write 91/100."],
             tell="“Rename, then add.”", ell="Frame: “8 tenths = ___ hundredths.”", tier2="Hundred grid to shade.",
             watch="Writing 19/100. Response: “Rename the tenths first.”", tools=[DG]),
        dict(intro="Find 15/100 + 6/10.", point="15/100 + 60/100 = 75/100.", steps=["1. Find the tenths: 6/10.", "2. Rename: 60/100.", "3. Add: 75/100."],
             tell="“The tenths are second. Rename only them.”", ell="Frame: “The tenths are ___.”", tier2="Circle the 10 in red.",
             watch="Renaming 15/100. Response: “Only tenths change.”", tools=[DG]),
        dict(intro="Find the missing number: 3/10 + ___/100 = 52/100.", point="30/100 + 22/100 = 52/100.", steps=["1. Rename 3/10 = 30/100.", "2. 30 + ___ = 52.", "3. Write 22."],
             tell="“Rename first. Then find the part.”", ell="Frame: “30 + ___ = 52.”", tier2="Count on from 30 to 52.",
             watch="Writing 49. Response: “3 tenths is 30 hundredths.”", tools=[DG], reveals="Uses renaming to find a missing part."),
        dict(intro="Find 3/10 + 2/10 + 7/100.", point="5/10 + 7/100 = 50/100 + 7/100 = 57/100.", steps=["1. Add the tenths: 5/10.", "2. Rename: 50/100.", "3. Add: 57/100."],
             tell="“Add the tenths first.”", ell="Frame: “___ tenths + ___ tenths = ___ tenths.”", tier2="Shade on a grid.",
             watch="Writing 12/100. Response: “Rename the tenths.”", tools=[DG], reveals="Works with three fractions."),
        dict(intro="Find how much Mona reads in all.", point="40/100 + 35/100 = 75/100 of the book.", steps=["1. Add: 4/10 + 35/100.", "2. Rename 4/10 = 40/100.", "3. Write 75/100."],
             tell="“In all means add.”", ell="Frame: “Mona reads ___ of the book.”", tier2="Draw the grid: shade 4 columns and 35 squares.",
             watch="Writing 39/100. Response: “Rename 4 tenths.”", tools=[DG], reveals="Uses the method in a word problem."),
    ],
    "exit": [
        dict(intro="Find 5/10 + 7/100.", point="57/100.", ell="Read aloud. Frame: “___ tenths = ___ hundredths.”", tier2="Allow a hundred grid.",
             watch="Writing 12/110. Response: “Rename first.”", reveals="Renames tenths and adds.", tools=[DG]),
        dict(intro="Find 2/100 + 6/10.", point="62/100.", ell="Frame: “The tenths are ___.”", tier2="Allow a hundred grid.",
             watch="Writing 8/100. Response: “6 tenths is 60 hundredths.”", reveals="Renames when the tenths are second.", tools=[DG]),
    ],
})
