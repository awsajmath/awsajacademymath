"""G5 · Form ordered pairs from corresponding terms (custom CCSS lesson #57, 5.OA.B.3).
No White Rose step exists. Sources: CCSS 5.OA.B.3 (form ordered pairs of corresponding terms from two patterns and
graph them on a coordinate plane; its "Add 3" and "Add 6" example), the Essential Element M.EE.5.OA.3 (identify and
extend numerical patterns) for the SPED access notes, and the MW4K sheets the site lists (Coordinate Plane 02
Identifying Ordered Pairs, 07 Plotting Points), reworded and redrawn. Pictures: two-row tables with an x row (blue)
and a y row (red), ordered-pair boxes (x blue, y red) and big first-quadrant grids, one scaled 0 to 24 on the y-axis.
Money is in Qatari riyals (QR)."""
from lessons import BOX, SBOX, choices, _gd
from defs._g5_coordinates import seq_table, pairs_row, grid, hstack, vstack, text_lines, big, answer_line
from defs._cc_b1 import w4
from defs._yb14 import intros, curly

XY = ("x", "y")

W4, WARM = w4([
    dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Round 3,452 to the nearest 100.<p class="big">{BOX}</p>', a="3,500",
         slide="Round 3,452 to the nearest 100.", strand="Place value", when="last week"),
    dict(q='<p class="big">¾ of 24 =</p>', a="18", slide="¾ of 24 = ___", strand="Fractions", when="last month", calc=True),
    dict(q=f'<p class="big">2 L 400 mL = {SBOX} mL</p>', a="2,400", slide="2 L 400 mL = ___ mL", strand="Measurement", when="last term"),
])


def tab(rows, **k):
    return seq_table(rows, letters=XY, **k)


def TP(rows, pairs, per=3, mm=30, **k):
    """a table with the ordered pairs to write under it."""
    return big(vstack(tab(rows, **k), pairs_row(pairs, per=per, fs=26, bw=40), gap=16), mm)


def plot(pairs_txt, xmax=10, ymax=10, ystep=1, cell=30, extra=None, mm=50, label_every=1):
    """a blank grid to plot on, with the pairs listed beside it."""
    t = text_lines(pairs_txt, fs=30, gap=16)
    side = vstack(t, extra, gap=24, center=False) if extra else t
    return big(hstack(grid(xmax, ymax, ystep=ystep, cell=cell, write=True, label_every=label_every), side, gap=50), mm)


L = dict(
    id="G5_Form_ordered_pairs", warm_h=30, check_h=48,
    tools=["gridmap", "grid", "numberline", "multchart", "counters"],
    grade="Grade 5",
    title="Form ordered pairs from corresponding terms",
    ican="I can make ordered pairs from two patterns and plot them on a coordinate grid.",
    ccss="5.OA.B.3",
    wrm="Custom CCSS lesson · #57",
    warm_domains=["Number", "Add", "Fractions", "Measurement"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Write the point.<p class="big">across 2, up 6</p><p class="big">( {SBOX} , {SBOX} )</p>', a="(2, 6)", slide="Write the point: across 2, up 6."),
        dict(q=f'Add 3 from 0.<p class="big">0, 3, 6, {SBOX}</p>', a="9", slide="Add 3 from 0: 0, 3, 6, ___"),
        dict(q=f'In (4, 8), which number is y?<p class="big">{SBOX}</p>', a="8", slide="In (4, 8), which number is the y-coordinate?"),
    ],
    intro=dict(
        vocab=[("corresponding terms", "terms in the same place (the same column)"),
               ("ordered pair", "(x, y): the x term first, the y term second"),
               ("plot", "mark the point on the grid: across x, up y")],
        svg=hstack(vstack(tab([("Add 1", [0, 1, 2, 3]), ("Add 2", [0, 2, 4, 6])]), pairs_row([(0, 0), (1, 2), (2, 4), (3, 6)], per=2, fs=26, bw=40), gap=16),
                   grid(6, 8, cell=30, pts=[(0, 0, ""), (1, 2, ""), (2, 4, ""), (3, 6, "")], lines=[([(0, 0), (3, 6)], False, "#e07b00")]), gap=40),
        rule="Pattern x gives the first number. Pattern y gives the second number. Take each column: (x, y). Plot each pair: across x, up y.",
        stem="The ordered pair is (___, ___). I go across ___ and up ___.",
    ),
    ido=[
        dict(prompt="Make an ordered pair from each column.",
             svg=TP([("Add 1", [0, 1, 2, 3, 4]), ("Add 2", [0, 2, 4, 6, 8])], [(0, 0)] + [(None, None)] * 4),
             work="", a="(0, 0), (1, 2), (2, 4), (3, 6), (4, 8)",
             notes="SAY: 'The blue row is x. The red row is y. Take one column at a time.' Point to column 2: 'x is 1, y is 2: the pair is (1, 2).' Write each pair. SAY: 'The x term always goes first.'"),
        dict(wide=True, prompt="Plot (0, 0), (1, 2), (2, 4), (3, 6), (4, 8). Join them. Say what you notice.",
             svg=big(grid(cell=30, write=True), 46),
             work="", a="The points make a straight line. Each y is 2 times x.",
             notes="DO: For each pair: across x, up y, dot. Join with a ruler. ASK: 'What do you notice?' (A straight line going up.) SAY: 'Each y is 2 times x, so the line goes up 2 for every 1 across.'"),
    ],
    wedo=[
        dict(prompt="Make an ordered pair from each column.",
             svg=TP([("Add 2", [0, 2, 4, 6, 8]), ("Add 1", [0, 1, 2, 3, 4])], [(None, None)] * 5),
             work="", a="(0, 0), (2, 1), (4, 2), (6, 3), (8, 4)",
             notes="Partner A points to a column, partner B says the pair: 'x is 2, y is 1: (2, 1).' Swap. SAY: 'Now x is the bigger pattern.'"),
        dict(prompt="Tamim says the pair for term 2 is (2, 1). Circle Yes or No.",
             svg=big(tab([("Add 1", [0, 1, 2, 3]), ("Add 2", [0, 2, 4, 6])]), 30),
             work=f'{choices(["Yes", "No"])}<p class="frame">The pair is ( {SBOX} , {SBOX} )</p>', a="No. x is 1 and y is 2, so the pair is (1, 2).",
             notes="ASK: 'Which row is x?' (Add 1.) 'In the column with 1 and 2, x is 1.' So (1, 2). SAY: 'Tamim put y first. x always comes first.'"),
        dict(wide=True, prompt="Add 3 and Add 6. Write the pairs, then plot them. The y-axis counts in 2s.",
             svg=big(hstack(vstack(tab([("Add 3", [0, 3, 6, 9, 12]), ("Add 6", [0, 6, 12, 18, 24])], cw=52), pairs_row([(None, None)] * 5, per=2, fs=24, bw=36), gap=14),
                            grid(12, 24, ystep=2, cell=26, write=True, fs=16), gap=40), 60),
             work="", a="(0, 0), (3, 6), (6, 12), (9, 18), (12, 24). A straight line: each y is 2 times x.",
             notes="SAY: 'Look at the y-axis: each square is 2.' Plot (3, 6): across 3, up 6 means up 3 squares. ASK: 'Each y is how many times x?' (2.) This is the Common Core example: Add 6 terms are twice the Add 3 terms."),
    ],
    youdo=[
        dict(stars=1, prompt="Make an ordered pair from each column.",
             svg=TP([("Add 1", [0, 1, 2, 3]), ("Add 3", [0, 3, 6, 9])], [(None, None)] * 4, per=2), work="", a="(0, 0), (1, 3), (2, 6), (3, 9)"),
        dict(stars=1, prompt="Plot the pairs. Join them.",
             svg=big(hstack(grid(cell=30, write=True), text_lines(["(0, 0)", "(3, 2)", "(6, 4)", "(9, 6)"], fs=30, gap=18), gap=24), 56),
             work="", a="(0, 0), (3, 2), (6, 4), (9, 6) make a straight line."),
        dict(stars=1, prompt="Fill in the table. Then write the pairs.",
             svg=TP([("Add 1", [0, 1, None]), ("Add 4", [0, None, None])], [(None, None)] * 3), work="", a="x: 0, 1, 2; y: 0, 4, 8; (0, 0), (1, 4), (2, 8)"),
        dict(stars=2, prompt="Read the points. Write the pairs. Write the two rules.",
             svg=big(hstack(grid(cell=30, pts=[(0, 0, ""), (2, 3, ""), (4, 6, ""), (6, 9, "")]), vstack(pairs_row([(0, 0)] + [(None, None)] * 3, per=1, fs=24, bw=36), gap=8), gap=24), 56),
             work=f'<p class="frame">x: add {SBOX} &nbsp; y: add {SBOX}</p>', a="(0, 0), (2, 3), (4, 6), (6, 9). x: add 2, y: add 3."),
        dict(stars=2, prompt="Nouf says the pair from the 3rd column is (6, 3). Circle Yes or No.",
             svg=big(tab([("Add 3", [0, 3, 6]), ("Add 6", [0, 6, 12])]), 30),
             work=f'{choices(["Yes", "No"])}<p class="frame">The pair is ( {SBOX} , {SBOX} )</p>', a="No. The 3rd column is x = 6, y = 12: (6, 12). Nouf used 2 numbers from the Add 3 row."),
        dict(stars=2, prompt="Asma saves QR 5 each week. Write the pairs (week, riyals).",
             svg=TP([("Week: add 1", [0, 1, 2, 3, 4]), ("QR: add 5", [0, 5, 10, 15, 20])], [(None, None)] * 5, hw=150, head="Column"),
             work=f'<p class="frame">Each y is {SBOX} times x.</p>', a="(0, 0), (1, 5), (2, 10), (3, 15), (4, 20). Each y is 5 times x."),
        dict(stars=3, prompt="x: Add 2 from 0. y: Add 4 from 0. Plot (0, 0), (2, 4), (4, 8), (6, 12), (8, 16). Then write the next pair.",
             svg=big(vstack(grid(10, 20, ystep=2, cell=28, write=True, fs=17), hstack(text_lines(["Next pair:"], fs=26), pairs_row([(None, None)], fs=26, bw=40), gap=10), gap=8), 60),
             work="", a="A straight line. Next pair: (10, 20)."),
        dict(stars=3, prompt="x: Add 1 from 0. y: Add 3 from 0. Is (7, 21) on this graph? Circle Yes or No.",
             svg=big(tab([("Add 1", [0, 1, 2, 3, "…"]), ("Add 3", [0, 3, 6, 9, "…"])]), 30),
             work=f'{choices(["Yes", "No"])}<p class="frame">Each y is {SBOX} times x.</p><p class="frame">{SBOX} × 7 = {SBOX}</p>', a="Yes. Each y is 3 times x, and 3 × 7 = 21."),
    ],
    exit=[
        dict(wide=True, prompt="x: Add 2 from 0 gives 0, 2, 4, 6. y: Add 6 from 0 gives 0, 6, 12, 18. Write the ordered pairs.",
             svg=big(pairs_row([(None, None)] * 4, per=2, fs=28, bw=44), 26), work="", a="(0, 0), (2, 6), (4, 12), (6, 18)"),
        dict(wide=True, prompt="Look at the pairs. Complete the sentence.", svg=big(text_lines(["(1, 3)   (2, 6)   (3, 9)"], fs=30), 14),
             work=f'<p class="frame">Each y is {SBOX} times x.</p>', a="3 times"),
    ],
)

# ---------- Custom guide (Guide D format) ----------
L["guide_src"] = "Our custom guide (Guide D format) · 5.OA.B.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Corresponding terms of two patterns make ordered pairs (x, y): the x pattern gives the first number, the y pattern the second; plotted, the points make a straight line. “The ordered pair is (___, ___).”</p>
<div class="dnm"><b>Do not miss:</b> keep the order: x term first, y term second, from the SAME column. (1, 2) and (2, 1) are different points.</div>
<h4>Key model</h4><p>A two-row table: x row blue, y row red. Pair boxes in the same colors. A big grid; one grid counts in 2s on the y-axis.</p>
<h4>Avoid</h4><p>Mixing terms from different columns. Start every pattern at 0 so the × relationship shows. No negative numbers.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Spaced review: multiplication facts, place value (last week), fractions of an amount (last month), units of capacity (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Write a point from across and up: (2, 6).</li><li>Extend a pattern: add 3 from 0 gives 9 next.</li><li>Name y in (4, 8): 8.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read or plot a point across-then-up, re-teach The first quadrant routine (finger on the origin, across, up) before forming pairs.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>corresponding terms</b> = in the same column</li><li><b>ordered pair</b> = (x, y), x first</li><li><b>plot</b> = mark the point: across x, up y</li></ul>
<h4>Teacher words</h4><ul><li>“Take one column. Top number first, bottom number second.”</li><li>“Which row is x? Which row is y?”</li><li>“Across x, up y. Dot.”</li><li>“What do you notice about the points?”</li></ul>
<h4>Routine</h4><p>Fill the patterns, take a column, say the pair, write it, plot it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Two patterns from 0 (add 1 and add 2).</li><li>Each column gives one pair: (x, y).</li><li>Plot the pairs: across x, up y.</li><li>Notice: a straight line; each y is 2 times x.</li></ol>
<h4>Watch for</h4><ul><li><b>Swapping:</b> “x row first. x is across.”</li><li><b>Mixing columns:</b> “Keep a finger in one column.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a column, partner B says the pair; swap. Stem: “The ordered pair is (___, ___). I go across ___ and up ___.”</p>
<h4>Watch for</h4><ul><li><b>Tamim's (2, 1):</b> y written first.</li><li><b>The y-axis in 2s:</b> “Each square is 2. Up 6 is 3 squares.”</li></ul>
<h4>If stuck</h4><p>Cover all columns but one with two cards. Say the top number, then the bottom number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students keep a finger in one column while writing a pair.</p>
<h4>Skip if overloaded</h4><p>Protect: form pairs from columns and plot on the 0 to 10 grid. Reduce or skip the ★★★ scaled grid and the (7, 21) reasoning until pairs are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>(0, 0), (2, 6), (4, 12), (6, 18). Shows: forms pairs from corresponding terms.</li><li>Each y is 3 times x. Shows: sees the relationship in the pairs.</li></ul>
<h4>Show call</h4><p>“Are (5, 10) and (10, 5) the same point? Plot both and see.” (No: across 5, up 10 is a different place from across 10, up 5. Order matters.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ordered pair is (___, ___).” · “I go across ___ and up ___.” · “Each y is ___ times x.”</p><h4>Support</h4><p>Large grid and a ruler on every table. x is blue, y is red in the table, the pair boxes and the axes.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together: “How do you know?”"],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key word in each box: times, round, of, mL.",
    tier2="Read every box aloud. Allow the times chart; for ¾ of 24, draw 4 equal groups of 6, then take 3 of them.")
for p, g in zip(L["prereq"], [
    _gd(point="Across, then up, gives (x, y).", say="“Across 2 is x. Up 6 is y.”", ell="Gesture across, then up; students say “across 2, up 6”.",
        tier2="Trace it on a small grid with a finger.", watch="Writing (6, 2). Response: “Across comes first.”",
        stuck="Gate: if this is not secure, re-teach the first quadrant routine before forming pairs."),
    _gd(point="Extend a pattern from a rule.", say="“Add 3 to the last term.”", ell="Frame: “6 add 3 is ___.”",
        tier2="Jump in 3s on the number line tool.", watch="Writing 7 (adding 1). Response: “The rule is add 3.”"),
    _gd(point="In (x, y) the second number is y.", say="“Which number is second?”", ell="Point and say “x first, y second”; students echo.",
        tier2="Color the 4 blue and the 8 red.", watch="Saying 4. Response: “4 is first: that is x. y is second.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: corresponding terms, ordered pair and plot.", point="Corresponding terms make ordered pairs: the x term first, the y term second. Plotted, they make a line.",
                       ell="Pre-teach 3 words only: corresponding terms, ordered pair, plot. Point to a column for “corresponding”.",
                       student="“The ordered pair is (___, ___). I go across ___ and up ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access (M.EE.5.OA.3): extend one pattern first. Cover the table with two cards so only one column shows; read top then bottom.")
for p, g in zip(L["ido"], [
    _gd(point="Each column makes one pair: (x term, y term).", say="“x is 1, y is 2: the pair is (1, 2).”", student="“The ordered pair is (1, 2).”",
        ell="Point to the blue x row and the red y row; match the colors to the pair boxes.", tier2="Show one column at a time with two cards.",
        watch="Writing (2, 1). Response: “Blue x row first. Which number is in the blue row?”",
        steps="1. Finger on one column. 2. Top (x) first. 3. Bottom (y) second. 4. Write (x, y)."),
    _gd(tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 0, ""], [1, 2, ""], [2, 4, ""], [3, 6, ""], [4, 8, ""]], "char": "none"}], point="Plot each pair; the points make a straight line.", say="“Across x, up y, dot. What do you notice?”", student="“The points make a straight line.”",
        ell="Students say “across 3, up 6” before each dot.", tier2="Plot with counters first, then dots.",
        watch="Plotting (2, 4) at (4, 2). Response: “Across 2 first, then up 4.”",
        steps="1. Read the pair. 2. Across x. 3. Up y. 4. Dot. 5. Join with a ruler."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Pairs when x is the bigger pattern: (2, 1), (4, 2)…", say="“Point to a column. Top first.”", student="“The ordered pair is (4, 2).”",
        ell="Partner A points, partner B says the pair; swap.", tier2="Use the two-card cover-up.",
        watch="Writing the smaller number first out of habit. Response: “x is the top row, even if it is bigger.”"),
    _gd(point="The order matters: (1, 2) is not (2, 1).", say="“Which row is x? So which number comes first?”", student="“Tamim is wrong. The pair is (1, 2).”",
        ell="Frame: “Tamim is ___ because ___.”", tier2="Plot (1, 2) and (2, 1) with two counters to see two places.",
        watch="Agreeing because both numbers are there. Response: “Same numbers, different order, different point.”"),
    _gd(point="Scaled y-axis: each square is 2. Add 6 terms are 2 times Add 3 terms.", say="“Up 6 on this axis is 3 squares.”", student="“The pair is (3, 6). Each y is 2 times x.”",
        ell="Point to the y-axis labels and count “2, 4, 6” together.", tier2="Write the y value beside the axis mark before plotting.",
        watch="Counting squares as 1 each (plotting (3, 6) at 6 squares up). Response: “Read the axis numbers, not the squares.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Make pairs from each column.", steps="1. Finger on a column. 2. Top (x) first. 3. Bottom (y) second. 4. Write (x, y).",
        tell="“Keep your finger in one column. Blue number first.”", ell="Say each pair quietly before writing.",
        tier2="Cover the other columns with two cards.", watch="Writing (3, 1). Response: “Blue row first: (1, 3).”"),
    _gd(tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 0, ""], [3, 2, ""], [6, 4, ""], [9, 6, ""]], "char": "none"}], point="Plot the pairs and join them.", steps="1. Read the pair. 2. Across x. 3. Up y. 4. Dot. 5. Join with a ruler.",
        tell="“Across first, then up. The dots should make a straight line. If one is off the line, check it.”", ell="Say “across ___, up ___” for each pair.",
        tier2="Use a counter first.", watch="Plotting (3, 2) at (2, 3). Response: “Across 3, then up 2.”"),
    _gd(point="Fill the patterns, then make pairs.", steps="1. Fill x: add 1. 2. Fill y: add 4. 3. Make a pair from each column.",
        tell="“Use each row's rule. Then pair up the columns.”", ell="Frame: “The rule is add ___.”",
        tier2="Number line in 4s for the y row.", watch="Filling y with add 1. Response: “Read the red rule: add 4.”"),
    _gd(tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[0, 0, ""], [2, 3, ""], [4, 6, ""], [6, 9, ""]], "char": "none"}], point="Read pairs from a graph and find the rules.", steps="1. Read each point: across, up. 2. Write the pairs. 3. Look at the x numbers: the jump is the x rule. 4. Same for y.",
        tell="“Read across first. Then look at how x grows and how y grows.”", ell="Frame: “x goes up by ___. y goes up by ___.”",
        tier2="Write the x numbers in one list and the y numbers in another.", watch="Giving the rule as the pair, e.g. (2, 3). Response: “The rule is the jump: add 2, add 3.”"),
    _gd(point="Nouf used 6 and 3 from the same row. The 3rd column is (6, 12).", steps="1. Find the 3rd column. 2. Top is x, bottom is y. 3. Compare with Nouf.",
        tell="“Count the columns carefully. Is Nouf's pair in the right order? Is it the right column?”", student="“Nouf is wrong. The pair is (6, 12).”",
        ell="Frame: “Nouf is ___ because ___.”", tier2="Point and count the columns: 1st, 2nd, 3rd.",
        watch="Writing (3, 6) (the 2nd column). Response: “The 1st column starts with 0. Count again.”", reveals="Order and column matching."),
    _gd(point="A money context: (week, riyals). Each y is 5 times x, because every week adds one more QR 5 note.", steps="1. Pair each column: (week, riyals). 2. Compare: riyals ÷ week. 3. Write the times number.",
        tell="“Week is x, riyals is y. Week 0 has QR 0.”", ell="Teach “saves” and “each week”. Read QR 5 as “5 riyals”.",
        tier2="Use play QR 5 notes for weeks 1 and 2: each week adds one note, so week 2 has 2 notes, QR 10.", watch="Writing (5, 1). Response: “Week first: (1, 5).”"),
    _gd(point="Plot on a scaled y-axis and extend the line.", steps="1. Read the y-axis: each square is 2. 2. Plot each pair. 3. Join. 4. Next pair: add 2 to x and 4 to y.",
        tell="“Look at the y-axis numbers. One square is 2, not 1.”", ell="Count the y-axis aloud: “2, 4, 6…”.",
        tier2="Write each y value at the side before plotting.", watch="Plotting y as squares (8 squares up for 8). Response: “Find 8 on the axis.”",
        reveals="Reads a scaled axis and extends the pattern. Skip if overloaded."),
    _gd(point="Use the relationship: each y is 3 times x, so (7, 21) is on the graph.", steps="1. Compare columns: y is 3 times x. 2. Test 7: 3 × 7. 3. Is it 21? Decide.",
        tell="“You do not need to fill the whole table. Find the times number and test.”", ell="Frame: “Each y is ___ times x, and ___ × 7 = ___.”",
        tier2="Count on in 3s seven times on the number line.", watch="Saying no because 21 is not in the table. Response: “Keep the patterns going, or use × 3.”",
        reveals="Uses the relationship to predict. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Form pairs from corresponding terms.", ell="Point to the x list and the y list before starting.", tier2="Allow two cards to cover columns.",
        watch="Writing (6, 2). Response: “x first.”", reveals="Forms ordered pairs in the right order."),
    _gd(point="Each y is 3 times x.", ell="Frame: “Each y is ___ times x.”", tier2="Allow the times chart.",
        watch="Writing 4 (6 − 2). Response: “Check the pair (4, 12): is 12 four more than 4?”", reveals="Sees the relationship. Students who answer “4 more” need the column check again."),
]): p["guide"] = g

curly(L)
intros(L, "prereq", ["In this problem we write a point from across and up.", "In this problem we continue a pattern.",
                     "In this problem we find the y-coordinate in a pair."])
intros(L, "ido", ["In this problem we make an ordered pair from each column.", "In this problem we plot the pairs and look at the line."])
intros(L, "wedo", ["In this problem we make pairs when x is the bigger pattern.", "In this problem we check Tamim's pair.",
                   "In this problem we use a y-axis that counts in 2s."])
intros(L, "youdo", ["In this problem we make an ordered pair from each column.", "In this problem we plot 4 pairs and join them.",
                    "In this problem we fill the table, then write the pairs.", "In this problem we read points and find the rules.",
                    "In this problem we check Nouf's pair from the 3rd column.", "In this problem we write pairs for weeks and riyals.",
                    "In this problem we plot on a y-axis that counts in 2s.", "In this problem we test if (7, 21) is on the graph."])
intros(L, "exit", ["In this problem we write the ordered pairs.", "In this problem we find how y and x are linked."])
L["student_intro"] = "In this lesson we will make ordered pairs from two patterns. We will plot them on a grid."
# the first ★★ and first ★★★ stay on the sheet: put the shorter table problems first so the sheet holds 5 pages
L["youdo"] = [L["youdo"][i] for i in (0, 1, 2, 4, 3, 5, 7, 6)]


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))


CG = lambda pts, xmax=10, ymax=10, plot=True: {"k": "coordgrid", "xmax": xmax, "ymax": ymax, "points": [[x, y, ""] for x, y in pts], "plot": plot}
TT = lambda rx, ry, xs, ys: {"k": "datatable", "corner": "", "cols": [str(v) for v in xs], "rows": [f"x: {rx}", f"y: {ry}"], "data": [[str(v) for v in xs], ["?"] * len(ys)], "answers": [str(v) for v in ys]}
NLJ = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "jumps": [[i, i + step, f"+ {step}"] for i in range(0, to, step)]}
_sup(L, {
    "prereq": [
        ([CG([(2, 6)], 8, 8), {"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "start": [0, 0], "route": "2 right, 6 up", "char": "bot"}],
         ["Put a counter on the origin of a big floor grid.", "Walk it across 2.", "Walk it up 6. Say: “(2, 6).”"], ["Draw an arrow across 2, then up 6.", "Write the pair: across first."], "“Across is x, up is y. x comes first.”"),
        ([NLJ(12, 3)], ["Make towers of 3 cubes.", "Count the cubes: 0, 3, 6, 9."], ["Number line from 0: jumps of 3.", "Land on 3, 6, 9."], "“The rule is add 3, so each term is 3 more.”"),
        ([CG([(4, 8)], 10, 10, False)], ["Put a blue card on 4 and a red card on 8.", "Say: “x first, y second.”"], ["Write (4, 8). Color 4 blue, 8 red."], "“The second number tells how far up: y.”"),
    ],
    "ido": [
        ([TT("add 1", "add 2", [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]), CG([(0, 0), (1, 2), (2, 4), (3, 6), (4, 8)])],
         ["Write the table on cards: one card a column.", "Hold up one column card.", "Read top then bottom: (1, 2)."], ["Draw a ring around one column.", "Write the pair under it: x first."], "“Corresponding terms are in the same column. Each column is one point.”"),
        ([CG([(0, 0), (1, 2), (2, 4), (3, 6), (4, 8)]), TT("add 1", "add 2", [0, 1, 2, 3, 4], [0, 2, 4, 6, 8])],
         ["Put a counter on each point: across x, up y.", "Lay a ruler along the counters."], ["Plot the dots.", "Join them: a straight line."], "“y grows 2 for every 1 x, so the points climb in a straight line.”"),
    ],
    "wedo": [
        ([TT("add 2", "add 1", [0, 2, 4, 6, 8], [0, 1, 2, 3, 4]), CG([(0, 0), (2, 1), (4, 2), (6, 3), (8, 4)])],
         ["Cover all but one column with two cards.", "Read top (x) then bottom (y)."], ["Ring each column.", "Write (x, y) under it."], "“x is the top row, even when it is bigger.”"),
        ([CG([(1, 2), (2, 1)], 5, 5, False)], ["Put a counter on (1, 2) and one on (2, 1).", "They are in different places."], ["Plot both points.", "Label them: 2 places, 2 pairs."], "“Same numbers, different order, different point.”"),
        ([TT("add 3", "add 6", [0, 3, 6, 9, 12], [0, 6, 12, 18, 24]), CG([(0, 0), (3, 6), (6, 12), (9, 18), (12, 24)], 12, 24)],
         ["Count the y-axis aloud: 2, 4, 6 ...", "Put a counter: across 3, up to 6 on the axis.", "Do each pair."], ["Plot the 5 points.", "Join them: a straight line."], "“Read the numbers on the axis. Each square up is 2.”"),
    ],
    "youdo": [
        ([TT("add 1", "add 3", [0, 1, 2, 3], [0, 3, 6, 9])], ["Cover all but one column.", "Read top then bottom."], ["Ring each column.", "Write (x, y)."], "“One column, one pair.”"),
        (None, ["Put a counter on each pair: across, then up.", "Lay a ruler along them."], ["Plot the dots.", "Join them."], "“Across x first, then up y.”"),
        ([TT("add 1", "add 4", [0, 1, 2], [0, 4, 8]), NLJ(8, 4)], ["Build the y row with towers: 0, 4, 8 cubes.", "Pair each tower with its x number."], ["Number line in 4s for y.", "Then ring each column."], "“Each row has its own rule. Then we pair the columns.”"),
        ([TT("add 3", "add 6", [0, 3, 6], [0, 6, 12]), CG([(6, 12), (6, 3)], 12, 12, False)], ["Point to the 1st, 2nd, 3rd column.", "Read the 3rd: top 6, bottom 12."], ["Ring the 3rd column.", "Write (6, 12). Compare with (6, 3)."], "“6 and 3 are in the same row. The pair is (6, 12).”"),
        (None, ["Put your finger on each dot.", "Count across, then up: write the pair.", "Look at how x and y grow."], ["Write the x numbers in a list: 0, 2, 4, 6.", "Write the y numbers: 0, 3, 6, 9."], "“The jump in each list is the rule.”"),
        ([TT("add 1", "add 5", [0, 1, 2, 3, 4], [0, 5, 10, 15, 20]), {"k": "coins", "bills": [5, 5, 5, 5], "price": "QR 20", "grade": "Grade 5"}],
         ["Put a QR 5 note down for each week.", "Count the notes: week 4 has 4 notes, QR 20."], ["Table: weeks across, riyals under.", "Write (week, riyals) pairs."], "“Each week adds one QR 5 note, so y is 5 times x.”"),
        ([{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3, 7], "outputs": [3, 6, 9, "?"]}, NLJ(21, 3)], ["Make towers of 3 cubes for x = 1, 2, 3.", "Make 7 towers of 3: 21 cubes."], ["Number line: 7 jumps of 3 land on 21.", "So (7, 21) is a pair."], "“Each y is 3 times x, so x = 7 gives 21.”"),
        ([CG([(0, 0), (2, 4), (4, 8), (6, 12), (8, 16), (10, 20)], 10, 20), TT("add 2", "add 4", [0, 2, 4, 6, 8, 10], [0, 4, 8, 12, 16, 20])],
         ["Count the y-axis: 2, 4, 6 ...", "Put counters on each pair.", "Lay a ruler: the next point is (10, 20)."], ["Plot and join the points.", "Add 2 to x and 4 to y for the next pair."], "“The line keeps going: the next pair follows both rules.”"),
    ],
    "exit": [
        ([TT("add 2", "add 6", [0, 2, 4, 6], [0, 6, 12, 18])], ["Write the 2 lists on strips, one under the other.", "Read each column: top, then bottom."], ["Ring each column.", "Write (x, y)."], "“x first, y second, from the same column.”"),
        ([{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3], "outputs": [3, 6, 9], "hideRule": True}], ["Make 1, 2, 3 towers of 3 cubes.", "Count: 3, 6, 9."], ["Write x × ? = y for each pair.", "The ? is 3 each time."], "“Each y is 3 times x.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 7 × 8.", ["Think 7 × 4 = 28.", "Double it: 56.", "Write 56."],
       "7 groups of 8 is double 7 groups of 4.", "Frame: “7 times 8 is ___.”", "Multiplication chart: column 8, down to row 7.",
       "Writing 54 or 58. Response: “7 fours is 28. Double it.”", [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}],
       (["Make 7 rows of 8 counters.", "Count in 8s: 8, 16 ... 56."], ["Draw an array 7 rows of 8.", "Split it into two 7 × 4 arrays: 28 + 28."], "“7 × 8 is 7 equal groups of 8.”")),
    _W("In this box we round 3,452 to the nearest 100.", ["Find the hundreds before and after: 3,400 and 3,500.", "Look at the tens: 5.", "50 or more: round up to 3,500."],
       "3,452 is past 3,450, the middle, so it is closer to 3,500.", "Frame: “3,452 is closer to ___.”", "Number line 3,400 to 3,500.",
       "Writing 3,400 or 3,450. Response: “Hundreds only. Is it past the middle?”",
       [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3452]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}],
       (["Show 3,452 with place value counters.", "Ask: 34 hundreds or 35 hundreds? 52 is more than 50."], ["Draw a line from 3,400 to 3,500 with 3,450 in the middle.", "Mark 3,452: just past the middle."], "“Past the middle, so we round up to 3,500.”")),
    _W("In this box we find three quarters of 24.", ["Share 24 into 4 equal parts: 6.", "Take 3 parts: 3 × 6.", "Write 18."],
       "One quarter of 24 is 6, so 3 quarters is 3 lots of 6.", "Frame: “One quarter is ___. Three quarters is ___.”", "Bar model of 24 in 4 parts.",
       "Writing 6 (one quarter) or 72. Response: “How many quarters do we need?”",
       [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}, {"k": "fractionbar", "den": 4, "shaded": 3}],
       (["Take 24 counters.", "Share them into 4 equal groups: 6 each.", "Take 3 groups: 18."], ["Draw a bar of 24 in 4 equal parts.", "Shade 3 parts: 6 + 6 + 6."], "“Find one quarter first, then take 3.”")),
    _W("In this box we change 2 L 400 mL to mL.", ["2 L = 2,000 mL.", "Add 400 mL.", "Write 2,400."],
       "A liter is 1,000 mL, so 2 liters is 2,000 mL, and 400 mL more makes 2,400.", "Frame: “2 liters 400 milliliters is ___ milliliters.”", "A measuring pitcher and a conversion table.",
       "Writing 2,004 or 240. Response: “2 L is 2,000 mL. Then add 400.”",
       [{"k": "convert", "pair": "l-ml", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 400], "answer": 2400, "unit": "mL"}],
       (["Fill 2 pitchers of 1 L and one to 400 mL.", "Count: 1,000, 2,000, 2,400 mL."], ["Bar: 1,000 + 1,000 + 400.", "Total 2,400 mL."], "“Each liter is 1,000 milliliters.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# coordgrid datatable ruletable gridmap numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3452]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}, {"k": "zoomline", "n": "3,452", "round": "100"}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "barbuilder", "story": "¾ of 24 =", "target": {"mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6, "k": "barmodel"}}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 400], "answer": 2400, "unit": "mL"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "L"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "ml"}, "pairs": [[1, 1000], [2, 2000]]}],
    ],
    "prereq": [
        [{"k": "coordgrid", "xmax": 8, "ymax": 8, "points": [[2, 6, ""]], "plot": True}, {"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "start": [0, 0], "route": "2 right, 6 up", "char": "bot"}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"]]}, {"k": "hundred", "start": 0, "end": 100, "shade": [0, 3, 6], "hide": [9]}, {"k": "countingstick", "step": 3, "from": 0, "ask": 3}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[4, 8, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [4, 8], "mode": "arrows", "coords": True}],
    ],
    "ido": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [1, 2, ""], [2, 4, ""], [3, 6, ""], [4, 8, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3", "4"], "rows": ["x: add 1", "y: add 2"], "data": [["0", "1", "2", "3", "4"], ["?", "?", "?", "?", "?"]], "answers": ["0", "2", "4", "6", "8"]}, {"k": "linegraph", "xs": [0, 1, 2, 3, 4], "ys": [0, 2, 4, 6, 8]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [1, 2, ""], [2, 4, ""], [3, 6, ""], [4, 8, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3", "4"], "rows": ["x: add 1", "y: add 2"], "data": [["0", "1", "2", "3", "4"], ["?", "?", "?", "?", "?"]], "answers": ["0", "2", "4", "6", "8"]}, {"k": "linegraph", "xs": [0, 1, 2, 3, 4], "ys": [0, 2, 4, 6, 8]}],
    ],
    "wedo": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [2, 1, ""], [4, 2, ""], [6, 3, ""], [8, 4, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "2", "4", "6", "8"], "rows": ["x: add 2", "y: add 1"], "data": [["0", "2", "4", "6", "8"], ["?", "?", "?", "?", "?"]], "answers": ["0", "1", "2", "3", "4"]}, {"k": "linegraph", "xs": [0, 2, 4, 6, 8], "ys": [0, 1, 2, 3, 4]}],
        [{"k": "coordgrid", "xmax": 5, "ymax": 5, "points": [[1, 2, ""], [2, 1, ""]], "plot": False}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[1, 2], [2, 1]]}, {"k": "linegraph", "xs": [1, 2], "ys": [2, 1]}],
        [{"k": "coordgrid", "xmax": 12, "ymax": 24, "points": [[0, 0, ""], [3, 6, ""], [6, 12, ""], [9, 18, ""], [12, 24, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "3", "6", "9", "12"], "rows": ["x: add 3", "y: add 6"], "data": [["0", "3", "6", "9", "12"], ["?", "?", "?", "?", "?"]], "answers": ["0", "6", "12", "18", "24"]}, {"k": "linegraph", "xs": [0, 3, 6, 9, 12], "ys": [0, 6, 12, 18, 24]}],
    ],
    "youdo": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [1, 3, ""], [2, 6, ""], [3, 9, ""]]}, {"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3"], "rows": ["x: add 1", "y: add 3"], "data": [["0", "1", "2", "3"], ["?", "?", "?", "?"]], "answers": ["0", "3", "6", "9"]}, {"k": "ruletable", "rule": "× 3", "inputs": [0, 1, 2, 3]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [3, 2, ""], [6, 4, ""], [9, 6, ""]], "plot": True}, {"k": "datatable", "cols": ["1", "2", "3", "4"], "rows": ["x", "y"], "data": [[0, 3, 6, 9], [0, 2, 4, 6]]}, {"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 0, ""], [3, 2, ""], [6, 4, ""], [9, 6, ""]], "char": "none"}],
        [{"k": "datatable", "corner": "", "cols": ["0", "1", "2"], "rows": ["x: add 1", "y: add 4"], "data": [["0", "1", "2"], ["?", "?", "?"]], "answers": ["0", "4", "8"]}, {"k": "numberline", "from": 0, "to": 8, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"]]}],
        [{"k": "coordgrid", "xmax": 12, "ymax": 12, "points": [[6, 12, ""], [6, 3, ""]], "plot": False}, {"k": "datatable", "corner": "", "cols": ["0", "3", "6"], "rows": ["x: add 3", "y: add 6"], "data": [["0", "3", "6"], ["?", "?", "?"]], "answers": ["0", "6", "12"]}, {"k": "linegraph", "xs": [6, 6], "ys": [3, 12]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [2, 3, ""], [4, 6, ""], [6, 9, ""]]}, {"k": "datatable", "cols": ["1", "2", "3", "4"], "rows": ["x", "y"], "data": [[0, 2, 4, 6], ["?", "?", "?", "?"]], "answers": [0, 3, 6, 9]}, {"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[0, 0, ""], [2, 3, ""], [4, 6, ""], [6, 9, ""]], "char": "none"}],
        [{"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3", "4"], "rows": ["x: add 1", "y: add 5"], "data": [["0", "1", "2", "3", "4"], ["?", "?", "?", "?", "?"]], "answers": ["0", "5", "10", "15", "20"]}, {"k": "coins", "bills": [5, 5, 5, 5], "price": "QR 20", "grade": "Grade 5"}],
        [{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3, 7], "outputs": [3, 6, 9, "?"]}, {"k": "numberline", "from": 0, "to": 21, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"], [18, 21, "+ 3"]]}, {"k": "functionmachine", "input": 1, "rules": ["× 3"], "output": "?"}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 20, "points": [[0, 0, ""], [2, 4, ""], [4, 8, ""], [6, 12, ""], [8, 16, ""], [10, 20, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "2", "4", "6", "8", "10"], "rows": ["x: add 2", "y: add 4"], "data": [["0", "2", "4", "6", "8", "10"], ["?", "?", "?", "?", "?", "?"]], "answers": ["0", "4", "8", "12", "16", "20"]}, {"k": "linegraph", "xs": [0, 2, 4, 6, 8, 10], "ys": [0, 4, 8, 12, 16, 20]}],
    ],
    "exit": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 20, "points": [[0, 0, ""], [2, 6, ""], [4, 12, ""], [6, 18, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "2", "4", "6"], "rows": ["x: add 2", "y: add 6"], "data": [["0", "2", "4", "6"], ["?", "?", "?", "?"]], "answers": ["0", "6", "12", "18"]}, {"k": "ruletable", "rule": "× 3", "inputs": [0, 2, 4, 6]}],
        [{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3], "outputs": [3, 6, 9], "hideRule": True}, {"k": "functionmachine", "input": 1, "rules": ["× 3"], "output": "?"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}, {"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3452]}),
        ({"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}),
        ({"k": "convert", "pair": "l-ml", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 400], "answer": 2400, "unit": "mL"}),
    ],
    "prereq": [
        ({"k": "coordgrid", "xmax": 8, "ymax": 8, "points": [[2, 6, ""]], "plot": True}, {"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "start": [0, 0], "route": "2 right, 6 up", "char": "bot"}),
        ({"k": "numberline", "from": 0, "to": 12, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"]]}, {"k": "hundred", "start": 0, "end": 100, "shade": [0, 3, 6], "hide": [9]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[4, 8, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [4, 8], "mode": "arrows", "coords": True}),
    ],
    "ido": [
        ({"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3", "4"], "rows": ["x: add 1", "y: add 2"], "data": [["0", "1", "2", "3", "4"], ["?", "?", "?", "?", "?"]], "answers": ["0", "2", "4", "6", "8"]}, {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [1, 2, ""], [2, 4, ""], [3, 6, ""], [4, 8, ""]], "plot": True}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [1, 2, ""], [2, 4, ""], [3, 6, ""], [4, 8, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3", "4"], "rows": ["x: add 1", "y: add 2"], "data": [["0", "1", "2", "3", "4"], ["?", "?", "?", "?", "?"]], "answers": ["0", "2", "4", "6", "8"]}),
    ],
    "wedo": [
        ({"k": "datatable", "corner": "", "cols": ["0", "2", "4", "6", "8"], "rows": ["x: add 2", "y: add 1"], "data": [["0", "2", "4", "6", "8"], ["?", "?", "?", "?", "?"]], "answers": ["0", "1", "2", "3", "4"]}, {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [2, 1, ""], [4, 2, ""], [6, 3, ""], [8, 4, ""]], "plot": True}),
        ({"k": "coordgrid", "xmax": 5, "ymax": 5, "points": [[1, 2, ""], [2, 1, ""]], "plot": False}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[1, 2], [2, 1]]}),
        ({"k": "datatable", "corner": "", "cols": ["0", "3", "6", "9", "12"], "rows": ["x: add 3", "y: add 6"], "data": [["0", "3", "6", "9", "12"], ["?", "?", "?", "?", "?"]], "answers": ["0", "6", "12", "18", "24"]}, {"k": "coordgrid", "xmax": 12, "ymax": 24, "points": [[0, 0, ""], [3, 6, ""], [6, 12, ""], [9, 18, ""], [12, 24, ""]], "plot": True}),
    ],
    "youdo": [
        ({"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3"], "rows": ["x: add 1", "y: add 3"], "data": [["0", "1", "2", "3"], ["?", "?", "?", "?"]], "answers": ["0", "3", "6", "9"]}, {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [1, 3, ""], [2, 6, ""], [3, 9, ""]]}),
        ({"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 0, ""], [3, 2, ""], [6, 4, ""], [9, 6, ""]], "char": "none"}, {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [3, 2, ""], [6, 4, ""], [9, 6, ""]], "plot": True}),
        ({"k": "datatable", "corner": "", "cols": ["0", "1", "2"], "rows": ["x: add 1", "y: add 4"], "data": [["0", "1", "2"], ["?", "?", "?"]], "answers": ["0", "4", "8"]}, {"k": "numberline", "from": 0, "to": 8, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"]]}),
        ({"k": "datatable", "corner": "", "cols": ["0", "3", "6"], "rows": ["x: add 3", "y: add 6"], "data": [["0", "3", "6"], ["?", "?", "?"]], "answers": ["0", "6", "12"]}, {"k": "coordgrid", "xmax": 12, "ymax": 12, "points": [[6, 12, ""], [6, 3, ""]], "plot": False}),
        ({"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[0, 0, ""], [2, 3, ""], [4, 6, ""], [6, 9, ""]], "char": "none"}, {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 0, ""], [2, 3, ""], [4, 6, ""], [6, 9, ""]]}),
        ({"k": "coins", "bills": [5, 5, 5, 5], "price": "QR 20", "grade": "Grade 5"}, {"k": "datatable", "corner": "", "cols": ["0", "1", "2", "3", "4"], "rows": ["x: add 1", "y: add 5"], "data": [["0", "1", "2", "3", "4"], ["?", "?", "?", "?", "?"]], "answers": ["0", "5", "10", "15", "20"]}),
        ({"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3, 7], "outputs": [3, 6, 9, "?"]}, {"k": "numberline", "from": 0, "to": 21, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"], [18, 21, "+ 3"]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 20, "points": [[0, 0, ""], [2, 4, ""], [4, 8, ""], [6, 12, ""], [8, 16, ""], [10, 20, ""]], "plot": True}, {"k": "datatable", "corner": "", "cols": ["0", "2", "4", "6", "8", "10"], "rows": ["x: add 2", "y: add 4"], "data": [["0", "2", "4", "6", "8", "10"], ["?", "?", "?", "?", "?", "?"]], "answers": ["0", "4", "8", "12", "16", "20"]}),
    ],
    "exit": [
        ({"k": "datatable", "corner": "", "cols": ["0", "2", "4", "6"], "rows": ["x: add 2", "y: add 6"], "data": [["0", "2", "4", "6"], ["?", "?", "?", "?"]], "answers": ["0", "6", "12", "18"]}, {"k": "coordgrid", "xmax": 10, "ymax": 20, "points": [[0, 0, ""], [2, 6, ""], [4, 12, ""], [6, 18, ""]], "plot": True}),
        ({"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3], "outputs": [3, 6, 9], "hideRule": True}, {"k": "functionmachine", "input": 1, "rules": ["× 3"], "output": "?"}),
    ],
})
