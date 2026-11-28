"""G4 · Add tenths and hundredths (rename tenths as hundredths). Custom CCSS lesson #42 (4.NF.C.5).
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
    wrm="Custom CCSS lesson · #42",
    student_intro="In this lesson we will rename tenths as hundredths and add.",
    warm4=[
        dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete the chain.<div class="vis">{chain([6, None, None], ["× 10", "× 10"], fs=30, gap=96)}</div>', a="60, 600",
             slide="Complete: 6 × 10 = ___, then × 10 = ___", strand="Place value", when="last term"),
        dict(q='<p class="big">476 + 358 =</p>', a="834", slide="476 + 358 = ___", strand="Addition", when="last term", calc=True),
        dict(q=f'Find 1/5 of 30.<div class="vis">{counters(1, 30, 1, r=14, cols=10)}</div><p class="frame">{BOX}</p>',
             a="6", slide="Find 1/5 of 30.", strand="Fractions", when="earlier grade"),
    ],
    prereq=[
        dict(q=f'Write 23 hundredths as a fraction.<div class="vis">{xeq([(None, 100)], fs=44)}</div>', a="23/100", slide="Write 23 hundredths as a fraction."),
        dict(q=f'Complete.<div class="vis">{xeq([(1, 10), "=", (None, 100)], fs=40)}</div>', a="10/100", slide="Complete."),
        dict(q=f'Find the sum.<div class="vis">{xeq([(3, 10), "+", (4, 10), "=", (None, 10)], fs=40)}</div>', a="7/10", slide="Find the sum."),
    ],
    intro=dict(
        vocab=[("tenth", "1 of 10 equal parts of 1 whole"), ("hundredth", "1 of 100 equal parts of 1 whole"),
               ("equivalent fractions", "fractions with the same value")],
        svg=side(grid100(3, 4, cell=24), col(xeq([(3, 10), "+", (4, 100)], fs=32), xeq(["=", (30, 100), "+", (4, 100), "=", (34, 100)], fs=32), gap=0), gap=26),
        rule="Rename the tenths: 1 tenth = 10 hundredths. Then add.",
        stem="___ tenths = ___ hundredths.",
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
        dict(prompt="Tiny says 3/10 + 4/100 = 7/110. Is Tiny right?", svg=grid100(3, 4, cell=26),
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
        dict(wide=True, prompt="Find 5/10 + 9/100.", svg=xeq([(5, 10), "+", (9, 100), "=", (None, 100), "+", (9, 100), "=", (None, 100)], fs=40), a="50/100 + 9/100 = 59/100"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, place value, addition, unit fraction of an amount.</p>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/10 + 9/100 = 59/100. Shows: renames tenths.</li><li>2/100 + 6/10 = 62/100. Shows: renames when the tenths come second.</li></ul>
<h4>Show call</h4><p>Show 4/10 + 5/100 = 9/100. “What went wrong?”</p>""",
    "Sheet": sheet_guide("“___ tenths = ___ hundredths.” “___ hundredths + ___ hundredths = ___ hundredths.”", "Hundred grids, colored pencils (blue for tenths, orange for hundredths), fraction strips."),
}
L["warm_guide"] = warm_guide(["multiply facts", "place value", "addition", "unit fraction of an amount"], "Give a multiplication chart for box 1 and grid paper for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will rename tenths as hundredths and add.",
    point="Rename the tenths as hundredths, then add the hundredths: 3/10 + 4/100 = 30/100 + 4/100 = 34/100.",
    ell="Pre-teach tenth, hundredth, equivalent fractions. Point to a column (tenth) and a square (hundredth). Frame: “___ tenths = ___ hundredths.”",
    student="“3 tenths = 30 hundredths. 30 hundredths + 4 hundredths = 34 hundredths.” Choral, partner, alone.",
    tier2="Shade the tenths blue and the hundredths orange on a real hundred grid, then count all the shaded squares.",
    watch="Students who add the denominators (7/110). Response: “Same denominator first. Rename the tenths.”")

_NOTES = {
    "prereq": [
        dict(intro="We write 23 hundredths as a fraction.", point="Hundredths means 100 equal parts in 1 whole, so the denominator is 100. 23 parts: 23/100.", steps=["Hundredths: the denominator is 100.", "23 parts: the numerator is 23.", "Write 23/100."],
             ell="Frame: “___ hundredths is ___ out of 100.”", tier2="Shade 23 squares on a hundred grid: 2 columns, then 3 squares.",
             watch="Writing 23/10. Response: “How many squares in the whole grid?”", tools=[DG]),
        dict(intro="We rename 1 tenth.", point="1 tenth is 1 column of the grid. The column has 10 small squares, so 1/10 = 10/100.", steps=["1 tenth is 1 column.", "Count the squares: 10.", "Write 10/100."],
             ell="Frame: “1 tenth = ___ hundredths.”", tier2="Shade 1 column on a hundred grid.",
             watch="Writing 1/100. Response: “Count the squares in the column.”", tools=[DG, FB(10, 1)]),
        dict(intro="We add tenths.", point="Tenths + tenths: the parts are the same size, so we add the numerators. 3 + 4 = 7 tenths.", steps=["Both are tenths.", "3 + 4 = 7.", "Write 7/10."],
             ell="Frame: “3 tenths + 4 tenths = ___ tenths.”", tier2="Fraction bar in tenths: shade 3, then 4.",
             watch="Writing 7/20. Response: “Tenths + tenths = tenths.”", tools=[FB(10, 7)],
             stuck="Gate: if students add denominators here, practice with fraction bars first."),
    ],
    "ido": [
        dict(intro="We find 3/10 + 4/100.", point="We can only add parts of the same size. Each tenth column is 10 hundredths, so 3/10 = 30/100, and 30/100 + 4/100 = 34/100.",
             steps=["3 tenths: 3 blue columns.", "Rename: 30 hundredths.", "Add 4 hundredths: 34/100."],
             say="“Each column is 10 hundredths. 3 columns are 30 hundredths.”", student="“3 tenths = 30 hundredths. 30 + 4 = 34 hundredths.”",
             ell="Point to columns and squares. Frame: “___ tenths = ___ hundredths.”", tier2="Count the squares: 10, 20, 30, 31 ... 34.",
             watch="Writing 7/110. Response: “Same denominator first.”", tools=[DG]),
        dict(intro="We find 6/10 + 25/100.", point="Rename so both parts are hundredths: 6 columns are 60 squares. 60/100 + 25/100 = 85/100.",
             steps=["Rename 6/10 = 60/100.", "Add 25 hundredths.", "85/100."],
             say="“6 columns are 60 hundredths.”", student="“60 hundredths + 25 hundredths = 85 hundredths.”",
             ell="Frame: “___ hundredths + ___ hundredths = ___ hundredths.”", tier2="Count on in tens: 60, 70, 80, then 85.",
             watch="Writing 31/100. Response: “Rename the 6 tenths first.”", tools=[DG]),
        dict(intro="We find 4/100 + 7/10.", point="The order does not matter. Rename the tenths, wherever they are: 4/100 + 70/100 = 74/100.",
             steps=["Find the tenths: 7/10.", "Rename: 70/100.", "Add: 74/100."],
             say="“Which one is tenths? Rename that one.”", student="“7 tenths = 70 hundredths. 4 + 70 = 74 hundredths.”",
             ell="Point to the denominator. Frame: “The tenths are ___.”", tier2="Circle the denominator 10 in red.",
             watch="Renaming 4/100 as 40/100. Response: “Only tenths change.”", tools=[DG]),
    ],
    "wedo": [
        dict(intro="We find 2/10 + 5/100.", point="2 tenth columns are 20 squares, so 2/10 = 20/100. Same size parts: 20/100 + 5/100 = 25/100.", steps=["Rename 2/10 = 20/100.", "Add 5.", "25/100."],
             ell="Partners: A renames, B adds.", tier2="Shade on a real hundred grid.",
             watch="Writing 7/100. Response: “2 columns are how many squares?”", tools=[DG]),
        dict(intro="We find 5/10 + 32/100.", point="5 tenths are 50 hundredths. Then both parts are hundredths: 50/100 + 32/100 = 82/100.", steps=["Rename 5/10 = 50/100.", "Add 32.", "82/100."],
             ell="Frame: “___ tenths = ___ hundredths.”", tier2="Forced choice: “5/10 is 5/100 or 50/100?”",
             watch="Writing 37/100. Response: “Rename the tenths first.”", tools=[DG]),
        dict(intro="We find 9/100 + 1/10.", point="1 tenth is 10 hundredths, so 9/100 + 10/100 = 19/100.", steps=["Find the tenths: 1/10.", "Rename: 10/100.", "Add: 19/100."],
             ell="Frame: “1 tenth = ___ hundredths.”", tier2="Circle the tenths.",
             watch="Writing 10/100. Response: “Add the 9 hundredths too.”", tools=[DG]),
        dict(intro="We check what Tiny says.", point="The denominator names the size of the parts. Adding denominators makes a new part size that is not in the picture. The grid shows 34 of 100 squares: 34/100.",
             steps=["Look at the grid: 34 squares are shaded.", "34/100, not 7/110.", "Circle No."],
             say="“Count the shaded squares. Is it 7?”", student="“No. It is 34/100.”",
             ell="Frame: “I do not agree because ___.”", tier2="Count the shaded squares on the grid.",
             watch="Agreeing because 3 + 4 = 7. Response: “3 tenths is 30 hundredths.”", tools=[DG]),
    ],
    "youdo": [
        dict(intro="Find 1/10 + 6/100.", point="1 tenth column is 10 squares, so 1/10 = 10/100. 10/100 + 6/100 = 16/100.", steps=["1. Rename 1/10 = 10/100.", "2. Add the hundredths.", "3. Write 16/100."],
             tell="“1 column is 10 squares.”", ell="Frame: “1 tenth = ___ hundredths.”", tier2="Count the shaded squares.",
             watch="Writing 7/100. Response: “Rename the tenth first.”", tools=[DG]),
        dict(intro="Find 4/10 + 3/100.", point="4 tenths are 40 hundredths, so both parts are hundredths: 40/100 + 3/100 = 43/100.", steps=["1. Rename 4/10 = 40/100.", "2. Add 3.", "3. Write 43/100."],
             tell="“Count the columns in tens.”", ell="Frame: “___ hundredths + ___ hundredths = ___ hundredths.”", tier2="Count on: 40, 41, 42, 43.",
             watch="Writing 7/110. Response: “Same denominator first.”", tools=[DG]),
        dict(intro="Complete: 7 tenths = ___ hundredths.", point="Each tenth is a column of 10 squares, so 7 columns are 70 squares: 7/10 = 70/100.", steps=["1. Count the columns: 7.", "2. Each is 10 hundredths.", "3. Write 70."],
             tell="“Count the squares in tens.”", ell="Frame: “7 tenths = ___ hundredths.”", tier2="Count in tens with a finger.",
             watch="Writing 7. Response: “How many squares?”", tools=[DG]),
        dict(intro="Find 8/10 + 11/100.", point="8 tenths are 80 hundredths, so 80/100 + 11/100 = 91/100.", steps=["1. Rename 8/10.", "2. Add 11 hundredths.", "3. Write 91/100."],
             tell="“Rename, then add.”", ell="Frame: “8 tenths = ___ hundredths.”", tier2="Hundred grid to shade.",
             watch="Writing 19/100. Response: “Rename the tenths first.”", tools=[DG]),
        dict(intro="Find 15/100 + 6/10.", point="Rename the tenths, even when they come second: 15/100 + 60/100 = 75/100.", steps=["1. Find the tenths: 6/10.", "2. Rename: 60/100.", "3. Add: 75/100."],
             tell="“The tenths are second. Rename only them.”", ell="Frame: “The tenths are ___.”", tier2="Circle the 10 in red.",
             watch="Renaming 15/100. Response: “Only tenths change.”", tools=[DG]),
        dict(intro="Find the missing number of hundredths.", point="3 tenths are 30 hundredths. 30 + 22 = 52, so the missing part is 22/100.", steps=["1. Rename 3/10 = 30/100.", "2. 30 + ___ = 52.", "3. Write 22."],
             tell="“Rename first. Then find the part.”", ell="Frame: “30 + ___ = 52.”", tier2="Count on from 30 to 52.",
             watch="Writing 49. Response: “3 tenths is 30 hundredths.”", tools=[DG], reveals="Uses renaming to find a missing part."),
        dict(intro="Find 3/10 + 2/10 + 7/100.", point="Tenths + tenths first: same size parts, 5/10. Then rename: 50/100 + 7/100 = 57/100.", steps=["1. Add the tenths: 5/10.", "2. Rename: 50/100.", "3. Add: 57/100."],
             tell="“Add the tenths first.”", ell="Frame: “___ tenths + ___ tenths = ___ tenths.”", tier2="Shade on a grid.",
             watch="Writing 12/100. Response: “Rename the tenths.”", tools=[DG], reveals="Works with three fractions."),
        dict(intro="Find how much Mona reads in all.", point="In all means add. 4 tenths are 40 hundredths, so 40/100 + 35/100 = 75/100 of the book.", steps=["1. Add: 4/10 + 35/100.", "2. Rename 4/10 = 40/100.", "3. Write 75/100."],
             tell="“In all means add.”", ell="Frame: “Mona reads ___ of the book.”", tier2="Draw the grid: shade 4 columns and 35 squares.",
             watch="Writing 39/100. Response: “Rename 4 tenths.”", tools=[DG], reveals="Uses the method in a word problem."),
    ],
    "exit": [
        dict(intro="Find 5/10 + 9/100.", point="We add only parts of the same size. 5 tenths = 50 hundredths, so 50/100 + 9/100 = 59/100.", ell="Read aloud. Frame: “___ tenths = ___ hundredths.”", tier2="Allow a hundred grid.",
             watch="Writing 14/110. Response: “Rename first.”", reveals="Renames tenths and adds.", tools=[DG]),
        dict(intro="Find 2/100 + 6/10.", point="6 tenths = 60 hundredths, so 2/100 + 60/100 = 62/100.", ell="Frame: “The tenths are ___.”", tier2="Allow a hundred grid.",
             watch="Writing 8/100. Response: “6 tenths is 60 hundredths.”", reveals="Renames when the tenths are second.", tools=[DG]),
    ],
}


# ---- 27 Nov (QA qw7): every tool pre-loaded with the problem's numbers; Visual / concrete support card on every problem
def DGv(t, h, hidden=True):
    d = {"k": "decimalgrid", "shaded": 10 * t}
    if h: d["shaded2"] = h
    if hidden: d["show"] = "hidden"
    return d


def _sup(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def _sa(t, h, say=None):
    """support for t/10 + h/100 (own numbers): base 10 pieces on a hundred flat, and a hundred grid."""
    return _sup([f"A hundred flat is 1 whole. A ten rod is 1 tenth. A small cube is 1 hundredth.",
                 f"Lay {t} rods on the flat: {t} tenths. Count the cubes in them: {10 * t}.",
                 f"Add {h} small cubes. Count all the cubes: {10 * t + h} hundredths."],
                [f"Hundred grid: shade {t} columns blue: {10 * t} squares.", f"Shade {h} more squares orange.",
                 f"Count all the shaded squares: {10 * t + h}/100."],
                say or f"“1 tenth is 10 hundredths, so {t} tenths are {10 * t} hundredths. Now the parts are the same size.”",
                [DGv(t, h), FB(100, 10 * t + h)])


VALS = {"ido": [(3, 4), (6, 25), (7, 4)], "wedo": [(2, 5), (5, 32), (1, 9), (3, 4)],
        "youdo": [(1, 6), (4, 3), (7, 0), (8, 11), (6, 15), (3, 22), (5, 7), (4, 35)], "exit": [(5, 9), (6, 2)]}
for sec, vals in VALS.items():
    for n, (t, h) in zip(_NOTES[sec], vals):
        n["tools"] = [DGv(t, h)] + [x for x in n.get("tools", []) if x is not DG]
        n["support"] = _sa(t, h)
_NOTES["prereq"][0]["tools"] = [DGv(0, 23)]
_NOTES["prereq"][1]["tools"] = [DGv(1, 0, False), FB(10, 1)]
_NOTES["prereq"][2]["tools"] = [FB(10, 7), DGv(3, 0, False) | {"shaded2": 40}]
_NOTES["prereq"][0]["support"] = _sup(["A hundred flat is 1 whole. Put 23 small cubes on it.", "Swap 20 cubes for 2 ten rods: 2 rods and 3 cubes.", "23 of 100 parts: 23/100."],
                                      ["Hundred grid: shade 2 columns and 3 squares.", "Count: 23 of 100 squares."],
                                      "“Hundredths: 100 equal parts. 23 of them: 23/100.”", [DGv(0, 23)])
_NOTES["prereq"][1]["support"] = _sup(["Lay 1 ten rod on a hundred flat.", "Line up 10 small cubes next to it: the same length.", "1 tenth = 10 hundredths."],
                                      ["Hundred grid: shade 1 column.", "Count the squares in it: 10."],
                                      "“1 column is 1 tenth. It has 10 squares: 10 hundredths.”", [DGv(1, 0, False), FB(10, 1)])
_NOTES["prereq"][2]["support"] = _sup(["Take 3 tenth strips and 4 tenth strips.", "Lay them end to end: 7 tenths."],
                                      ["Draw a bar in 10 parts. Shade 3, then 4 more.", "Count: 7/10."],
                                      "“Tenths + tenths = tenths. The parts are the same size.”", [FB(10, 7)])
_NOTES["wedo"][3]["support"] = _sa(3, 4, "“Count the shaded squares: 34, not 7. Adding the denominators makes no sense: the grid still has 100 squares.”")
_NOTES["youdo"][5]["support"] = _sup(["A hundred flat is 1 whole. Lay 3 ten rods: 30 cubes.", "Add small cubes, counting on from 30 to 52.", "You added 22 cubes: 22/100."],
                                     ["Hundred grid: shade 3 columns (30).", "Shade on to 52. Count the new squares: 22."],
                                     "“3 tenths is 30 hundredths. 30 + 22 = 52.”", [DGv(3, 22), {"k": "numberline", "from": 30, "to": 52, "step": 2, "labels": [30, 40, 50, 52], "jumps": [[30, 52, "?"]]}])
_NOTES["youdo"][6]["support"] = _sup(["Lay 3 ten rods, then 2 more: 5 rods = 5 tenths.", "Count the cubes in them: 50.", "Add 7 small cubes: 57 hundredths."],
                                     ["Hundred grid: shade 3 columns, then 2 columns, then 7 squares.", "Count: 57/100."],
                                     "“Add the tenths first: 5 tenths. Then rename: 50 hundredths.”", [DGv(5, 7), FB(10, 5)])
finish(L, _NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 × 7.", steps=["Find 5 × 7 = 35.", "Add 3 more sevens: 21.", "35 + 21 = 56."],
        point="8 × 7 is 8 groups of 7: 5 sevens (35) and 3 sevens (21) make 56.", ell="Frame: “8 groups of 7 is 56.”",
        tier2="Read the chart down the 7 column to row 8.", watch="Writing 54 or 63. Response: “Count 8 groups of 7.”",
        tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
        support=_sup(["Make 8 rows of 7 counters.", "Count 5 rows: 35. Add 3 rows: 56."], ["Draw an 8 by 7 array split after 5 rows: 35 + 21."],
                     "“5 sevens and 3 sevens make 8 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we multiply 6 by 10, then by 10 again.", steps=["6 × 10 = 60: 6 ones become 6 tens.", "60 × 10 = 600: 6 tens become 6 hundreds.", "Write 60 and 600."],
        point="× 10 makes each digit 10 times bigger, so it moves 1 place to the left. The 0 holds the ones place.", ell="Frame: “6 × 10 = 60. 60 × 10 = 600.”",
        tier2="Place value chart: move the 6 one column left each time.", watch="Writing 610. Response: “10 times as many, not 10 more.”",
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 6}],
        support=_sup(["Put 6 cubes. Make 10 groups of them: 60 = 6 ten rods.", "Make 10 groups of 6 rods: 6 hundred flats = 600."],
                     ["Place value chart: write 6 in the ones, then the tens, then the hundreds."],
                     "“10 times bigger: the digit moves 1 place left.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 600}])),
    _gd(intro="In this box we add 476 + 358.", steps=["Ones: 6 + 8 = 14. Write 4, exchange 1 ten.", "Tens: 7 + 5 + 1 = 13. Write 3, exchange 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Write 834."],
        point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange when a place has 10 or more.", ell="Frame: “476 + 358 = 834.”",
        tier2="Base 10 on a place value chart.", watch="Writing 7,134. Response: “Only 1 digit in each place. Exchange.”",
        tools=[{"k": "column", "op": "+", "a": 476, "b": 358}],
        support=_sup(["Build 476 and 358 with base 10.", "14 ones: swap 10 for 1 ten.", "13 tens: swap 10 for 1 hundred. Count: 834."],
                     ["Number line: 476, jump 300 to 776, jump 50 to 826, jump 8 to 834."],
                     "“10 ones make 1 ten. 10 tens make 1 hundred.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 476},
                                                                    {"k": "numberline", "from": 450, "to": 850, "step": 50, "open": True, "jumps": [[476, 776, "+300"], [776, 826, "+50"], [826, 834, "+8"]]}])),
    _gd(intro="In this box we find 1/5 of 30.", steps=["Share 30 into 5 equal groups.", "Count 1 group: 6.", "Write 6."],
        point="1/5 means 1 of 5 equal parts. 30 shared into 5 equal groups is 6 in each, so 1/5 of 30 = 6.", ell="Frame: “1/5 of 30 is 6.”",
        tier2="Share 30 counters onto 5 plates.", watch="Writing 25 or 150. Response: “Share into 5 equal groups.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}],
        support=_sup(["Take 30 counters and 5 plates.", "Deal them out 1 at a time.", "Count 1 plate: 6."],
                     ["Bar model: a bar of 30 split into 5 equal parts.", "Write 6 in each part."],
                     "“1 fifth is 1 of 5 equal parts.”", [{"k": "equalgroups", "groups": 5, "each": 6, "total": 30, "item": "counters"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 6}, {"k": "arrowcards", "n": 600, "split": True}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [600]}],
        [{"k": "column", "op": "+", "a": 476, "b": 358}, {"k": "base10", "a": 476, "b": 358, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 476}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}, {"k": "barbuilder", "story": "Find 1/5 of 30.", "target": {"mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30, "item": "counters"}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 0, "shaded2": 23, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}, {"k": "fractionbar", "den": 100, "shaded": 23}],
        [{"k": "decimalgrid", "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}, {"k": "decimalgrid", "shaded": 30, "shaded2": 40}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 4, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.3", "+0.3"], ["0.3", "0.34", "+0.04"]]}],
        [{"k": "decimalgrid", "shaded": 60, "shaded2": 25, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.6", "+0.6"], ["0.6", "0.85", "+0.25"]]}],
        [{"k": "decimalgrid", "shaded": 70, "shaded2": 4, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.74"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.7", "+0.7"], ["0.7", "0.74", "+0.04"]]}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 20, "shaded2": 5, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.2", "+0.2"], ["0.2", "0.25", "+0.05"]]}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 32, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.82"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.5", "+0.5"], ["0.5", "0.82", "+0.32"]]}],
        [{"k": "decimalgrid", "shaded": 10, "shaded2": 9, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.19"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.1", "+0.1"], ["0.1", "0.19", "+0.09"]]}],
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 4, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.3", "+0.3"], ["0.3", "0.34", "+0.04"]]}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 10, "shaded2": 6, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.16"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.1", "+0.1"], ["0.1", "0.16", "+0.06"]]}],
        [{"k": "decimalgrid", "shaded": 40, "shaded2": 3, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.43"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.4", "+0.4"], ["0.4", "0.43", "+0.03"]]}],
        [{"k": "decimalgrid", "shaded": 70, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.7"]}],
        [{"k": "decimalgrid", "shaded": 80, "shaded2": 11, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.91"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.8", "+0.8"], ["0.8", "0.91", "+0.11"]]}],
        [{"k": "decimalgrid", "shaded": 60, "shaded2": 15, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.6", "+0.6"], ["0.6", "0.75", "+0.15"]]}],
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 22, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.52"}, {"k": "numberline", "from": 30, "to": 52, "step": 2, "labels": [30, 40, 50, 52], "jumps": [[30, 52, "?"]]}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 7, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.57"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.5", "+0.5"], ["0.5", "0.57", "+0.07"]]}],
        [{"k": "decimalgrid", "shaded": 40, "shaded2": 35, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.4", "+0.4"], ["0.4", "0.75", "+0.35"]]}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 9, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.59"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.5", "+0.5"], ["0.5", "0.59", "+0.09"]]}],
        [{"k": "decimalgrid", "shaded": 60, "shaded2": 2, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.62"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.6", "+0.6"], ["0.6", "0.62", "+0.02"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 600}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 600}),
        ([{"k": "base10", "a": 476, "b": 358, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 476}], {"k": "numberline", "from": 450, "to": 850, "step": 50, "open": True, "jumps": [[476, 776, "+300"], [776, 826, "+50"], [826, 834, "+8"]]}),
        ([{"k": "sharemat", "total": 30, "groups": 5, "mode": "share", "answer": 6}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30, "item": "counters"}], {"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}, {"k": "decimalgrid", "shaded": 0, "shaded2": 23, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "shaded": 10}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}, {"k": "fractionbar", "den": 10, "shaded": 7}], {"k": "fractionbar", "den": 10, "shaded": 7}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}, {"k": "decimalgrid", "shaded": 30, "shaded2": 4, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 25, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.74"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 4, "show": "hidden"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "decimalgrid", "shaded": 20, "shaded2": 5, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.82"}, {"k": "decimalgrid", "shaded": 50, "shaded2": 32, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.19"}, {"k": "decimalgrid", "shaded": 10, "shaded2": 9, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}, {"k": "decimalgrid", "shaded": 30, "shaded2": 4, "show": "hidden"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.16"}, {"k": "decimalgrid", "shaded": 10, "shaded2": 6, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.43"}, {"k": "decimalgrid", "shaded": 40, "shaded2": 3, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}, {"k": "decimalgrid", "shaded": 70, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.91"}, {"k": "decimalgrid", "shaded": 80, "shaded2": 11, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 15, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.52"}, {"k": "decimalgrid", "shaded": 30, "shaded2": 22, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.57"}, {"k": "decimalgrid", "shaded": 50, "shaded2": 7, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}, {"k": "decimalgrid", "shaded": 40, "shaded2": 35, "show": "hidden"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.59"}, {"k": "decimalgrid", "shaded": 50, "shaded2": 9, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.62"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 2, "show": "hidden"}),
    ],
})
# ---- end best tools ----
