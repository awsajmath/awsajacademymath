"""G2 · Partition a rectangle into rows and columns of squares. Custom CCSS lesson #21 (2.G.A.2).
No White Rose step. Sources: the CCSS standard (partition a rectangle into rows and columns of same-size squares and
count to find the total number of them). The site data has no Essential Element for 2.G.A.2, so the SPED access notes
use the site's approaching-level band for 2.G.A.2 (rows and columns of squares that are not yet the same size, counting
in rows) and concrete square tiles. No MW4K sheet is listed for this lesson. Pictures: rectangles in rows and columns,
rectangles with tick marks (students draw the lines), rectangles with only the rows or only the columns drawn, and a
rectangle in parts that are not the same size (a non-example)."""
import svg
from lessons import BOX, SBOX, yes_no, coins_svg, choices, _gd
from defs._cc_b2 import (rect_grid, tally, frame, vis, finish, sheet_guide, warm_guide)

ROWS = frame(f'{SBOX} rows') + frame(f'{SBOX} in each row') + frame(f'{BOX} squares')
GR = lambda r, c: [{"k": "grid", "rows": r, "cols": c}, {"k": "array", "rows": r, "cols": c, "showTotal": True}]

L = dict(
    id="G2_Partition_rectangle_rows_columns_squares", warm_h=30, check_h=46,
    tools=["grid", "counters", "dots", "numberline"],
    grade="Grade 2",
    title="Partition a rectangle into rows and columns of squares",
    ican="I can split a rectangle into rows and columns of same-size squares and count them.",
    ccss="2.G.A.2",
    wrm="Custom CCSS lesson · #21",
    student_intro="In this lesson we will split a rectangle into rows and columns of squares. We will count the squares.",
    warm4=[
        dict(q=f'Circle the time.<div class="vis">{svg.clock(4, 0)}</div>{choices(["4 o’clock", "half past 4"])}', a="4 o’clock", slide="Circle the time: 4 o’clock or half past 4?", strand="Time", when="last term"),
        dict(q=f'Count the tally marks.<div class="vis">{tally(7)}</div><p class="big">{SBOX}</p>', a="7", slide="How many tally marks?", strand="Data", when="last week"),
        dict(q=f'How much money?<div class="vis">{coins_svg([10, 10, 5, 1])}</div><p class="big">{SBOX} dirhams</p>', a="26 dirhams", slide="10 dh + 10 dh + 5 dh + 1 dh = ___ dirhams", strand="Money", when="last month"),
        dict(q=f'<p class="big">45 + 30 = {SBOX}</p>', a="75", slide="45 + 30 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Count the squares.<div class="vis">{rect_grid(2, 3, cell=36)}</div><p class="big">{SBOX}</p>', a="6", slide="How many squares?"),
        dict(q=f'<p class="big">4 + 4 + 4 = {SBOX}</p>', a="12", slide="4 + 4 + 4 = ___", calc=True),
        dict(q=f'Are the parts the same size?<div class="vis">{rect_grid(1, 3, cell=44, unequal=[0.2, 0.7])}</div>{yes_no()}', a="No", slide="Are the parts the same size?"),
    ],
    intro=dict(
        vocab=[("row", "squares going across"), ("column", "squares going down"), ("square", "4 sides the same length")],
        svg=rect_grid(2, 3, cell=56),
        rule="Draw lines across to make rows. Draw lines down to make columns. All the squares are the same size. Count: add the rows.",
        stem="There are ___ rows of ___. That is ___ squares.",
    ),
    ido=[
        dict(prompt="Count the rows. Count the squares in one row. Count all the squares.", svg=rect_grid(2, 4), work=ROWS, a="2 rows of 4 · 8 squares (4 + 4)"),
        dict(prompt="1. Draw lines to make 3 rows and 3 columns. 2. Count the squares.", svg=rect_grid(3, 3, cell=56, mode="ticks"),
             work=frame(f'{BOX} squares'), a="9 squares (3 + 3 + 3)"),
    ],
    wedo=[
        dict(prompt="Count the rows. Count the squares in one row. Count all the squares.", svg=rect_grid(3, 5, cell=40), work=ROWS, a="3 rows of 5 · 15 squares"),
        dict(prompt="1. Draw lines to make 2 rows and 3 columns. 2. Count the squares.", svg=rect_grid(2, 3, cell=56, mode="ticks"),
             work=frame(f'{BOX} squares'), a="6 squares"),
        dict(prompt="Are these same-size squares? Circle.", svg=rect_grid(2, 4, cell=48, unequal=[0.15, 0.45, 0.8]), work=yes_no(),
             a="No: the parts are not the same size"),
        dict(prompt="1. Draw the lines across to make 4 rows. 2. Count the squares.", svg=rect_grid(4, 2, cell=48, mode="cols"),
             work=frame(f'{BOX} squares'), a="8 squares (4 rows of 2)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the rows. Count the squares in one row. Count all the squares.", svg=rect_grid(2, 5, cell=44), work=ROWS, a="2 rows of 5 · 10 squares"),
        dict(stars=1, prompt="1. Draw lines to make 2 rows and 2 columns. 2. Count the squares.", svg=rect_grid(2, 2, cell=64, mode="ticks"),
             work=frame(f'{BOX} squares'), a="4 squares"),
        dict(stars=1, prompt="Count the rows. Count the squares in one row. Count all the squares.", svg=rect_grid(3, 2, cell=48), work=ROWS, a="3 rows of 2 · 6 squares"),
        dict(stars=2, prompt="1. Draw lines to make 3 rows and 4 columns. 2. Count the squares.", svg=rect_grid(3, 4, cell=50, mode="ticks"),
             work=frame(f'{BOX} squares'), a="12 squares (4 + 4 + 4)"),
        dict(stars=2, prompt="Are these same-size squares? Circle.", svg=rect_grid(3, 3, cell=44), work=yes_no(), a="Yes"),
        dict(stars=2, prompt="1. Draw the lines down to make 3 columns. 2. Count the squares.", svg=rect_grid(4, 3, cell=46, mode="rows"),
             work=frame(f'{BOX} squares'), a="12 squares (4 rows of 3)"),
        dict(stars=3, prompt="Mariam puts square tiles on a tray: 3 rows of 5. 1. Draw the tiles. 2. Count them.", svg=rect_grid(3, 5, cell=44, mode="ticks"),
             work=frame(f'{BOX} tiles'), a="15 tiles (5 + 5 + 5)"),
        dict(stars=3, prompt="This rectangle has 4 rows of 4 squares. Hamad says there are 8 squares. Is Hamad right? Circle.", svg=rect_grid(4, 4, cell=40),
             work=yes_no(), a="No: 4 + 4 + 4 + 4 = 16 squares"),
    ],
    exit=[
        dict(prompt="1. Draw lines to make 2 rows and 4 columns. 2. Count the squares.",
             work=vis(rect_grid(2, 4, cell=50, mode="ticks")) + frame(f'{BOX} squares'), a="8 squares"),
        dict(prompt="Count the rows. Count the squares in one row. Count all the squares.",
             work=vis(rect_grid(4, 3, cell=40)) + ROWS, a="4 rows of 3 · 12 squares"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 2.G.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Split a rectangle with lines across (rows) and lines down (columns) into same-size squares, then count by adding the rows: “There are ___ rows of ___. That is ___ squares.”</p>
<div class="dnm"><b>Do not miss:</b> the squares must be the same size; lines go from side to side; count row by row (repeated addition).</div>
<h4>Key model</h4><p>A rectangle with tick marks on its sides; join the tick marks with a ruler to make rows and columns.</p>
<h4>Avoid</h4><p>Counting squares one by one with no rows. Freehand lines that make different sizes.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: time, tally marks, money, add tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count squares in a rectangle.</li><li>Repeated addition: 4 + 4 + 4.</li><li>Same size or not.</li></ul>
<div class="dnm"><b>Gate:</b> if 4 + 4 + 4 is not secure, count each row with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>row</b> = squares going across</li><li><b>column</b> = squares going down</li><li><b>square</b> = 4 sides the same length</li></ul>
<h4>Teacher words</h4><ul><li>“Rows go across. Columns go down.”</li><li>“Same size? Check each square.”</li></ul>
<h4>Routine</h4><p>Join the tick marks across, then down, count one row, add the rows. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count a finished rectangle: 2 rows of 4 = 8.</li><li>Draw the lines from the tick marks, then count: 3 rows of 3 = 9.</li></ol>
<h4>Watch for</h4><ul><li><b>Lines that miss the tick marks</b>: “Use a ruler. Tick mark to tick mark.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A draws the lines, B checks “same size?” and says “___ rows of ___”.</p>
<h4>Watch for</h4><ul><li><b>Counts the lines, not the squares</b>: “Count the spaces between the lines.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers and square tiles on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: draw rows and columns from check marks and count. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 rows and 4 columns: 8 squares. Shows: breaks apart and counts.</li><li>4 rows of 3 = 12. Shows: counts by rows.</li></ul>
<h4>Show call</h4><p>Show a rectangle with uneven columns. “Are these same-size squares? How do you know?”</p>""",
    "Sheet": sheet_guide("“There are ___ rows of ___.” “___ + ___ + ___ = ___ squares.”", "Rulers, square tiles, grid paper."),
}
L["warm_guide"] = warm_guide(["time", "tally marks", "money", "add tens"], "Give a clock for box 1, play coins (dh) for box 3 and base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will split a rectangle into rows and columns of squares.",
    point="Rows go across, columns go down; all the squares are the same size.",
    ell="Pre-teach row, column, square: sweep a hand across for row, down for column. Frame: “There are ___ rows of ___.”",
    student="“___ rows of ___ is ___ squares.” Choral, partner, alone.",
    tier2="No EE for 2.G.A.2 in the site data. Access: cover the rectangle with real square tiles, one row at a time, then count each row.",
    watch="Students who draw parts that are not the same size. Response: “Use the tick marks and a ruler.”")

finish(L, {
    "prereq": [
        dict(intro="We count the squares.", point="Each row has the same number of squares, so add the rows: 3 + 3 = 6.",
             steps=["Count the top row: 3.", "Count the bottom row: 3.", "3 + 3 = 6."],
             ell="Frame: “There are ___ squares.”", tier2="Put a counter on each square.",
             watch="Writing 5 (missing one). Response: “Touch each square once.”", tools=GR(2, 3),
             stuck="Gate: if counting is not secure, use tiles."),
        dict(intro="We add the same number 3 times.", point="Equal groups: 3 groups of 4 is 4 + 4 + 4 = 12. This is how we add the rows.",
             steps=["4 + 4 = 8.", "8 + 4 = 12."],
             ell="Frame: “4 + 4 + 4 = ___.”", tier2="Count on in 4s with counters.",
             watch="Writing 8 (only two 4s). Response: “How many 4s? Point to each one.”", tools=[{"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}]),
        dict(intro="We check if the parts are the same size.", point="Squares in a partition must be the same size; these parts are not, so No.",
             steps=["Look at each part.", "One is thin, one is wide.", "Circle No."],
             ell="Frame: “The parts are / are not the same size.”", tier2="Cut out the parts and lay them on top of each other.",
             watch="Circling Yes because there are 3 parts. Response: “Same number is not same size.”"),
    ],
    "ido": [
        dict(intro="We count the rows and the squares.", point="Every row has 4 same-size squares, so add the rows: 2 rows of 4 is 4 + 4 = 8.",
             steps=["Sweep across: 2 rows.", "Count one row: 4.", "Add the rows: 4 + 4 = 8."],
             say="“Rows go across. How many in each row?”", student="“There are 2 rows of 4. That is 8 squares.”",
             ell="Sweep a hand across for “row”. Frame: “There are ___ rows of ___.”", tier2="Cover all but one row with paper.",
             watch="Writing 4 rows of 2 (columns). Response: “Rows go across. Sweep your hand across.”", tools=GR(2, 4)),
        dict(intro="We draw the lines, then count.", point="Join the tick marks across and down: each row then has 3 same-size squares, so 3 + 3 + 3 = 9.",
             steps=["Join the tick marks across with a ruler.", "Join the tick marks down.", "Check: same size.", "Count: 3 + 3 + 3 = 9."],
             say="“Tick mark to tick mark, side to side.”", student="“3 rows of 3 is 9 squares.”",
             ell="Gesture across, then down. Frame: “I draw a line from ___ to ___.”", tier2="Lay 9 square tiles on the rectangle first.",
             watch="Freehand lines that make different sizes. Response: “Use the ruler and the tick marks.”", tools=GR(3, 3)),
    ],
    "wedo": [
        dict(intro="We count the rows and the squares.", point="Every row has 5 squares, so add the rows: 5 + 5 + 5 = 15.",
             steps=["Count the rows: 3.", "Count one row: 5.", "5 + 5 + 5 = 15."],
             ell="Partners: A says the rows, B says the total.", tier2="Count on in 5s on fingers.",
             watch="Writing 5 rows of 3. Response: “Rows go across.”", tools=GR(3, 5)),
        dict(intro="We draw 2 rows and 3 columns.", point="Lines across make 2 rows, lines down make 3 columns: each row has 3 squares, so 3 + 3 = 6.",
             steps=["One line across.", "Two lines down.", "Count: 3 + 3 = 6."],
             ell="Frame: “There are ___ squares.”", tier2="Tiles first, then lines.",
             watch="Drawing 3 lines across. Response: “2 rows needs 1 line across.”", tools=GR(2, 3)),
        dict(intro="We check: same-size squares?", point="Squares must be the same size; these parts are different sizes, so No.",
             steps=["Look at each part in the top row.", "Are they the same width?", "Circle No."],
             ell="Frame: “The parts are not the same size.”", tier2="Measure two parts with a strip of paper.",
             watch="Circling Yes. Response: “Is the first part as wide as the last part?”"),
        dict(intro="We draw the rows, then count.", point="Lines across make 4 rows; each row has 2 squares, so 2 + 2 + 2 + 2 = 8.",
             steps=["Join the tick marks across: 3 lines.", "Count one row: 2.", "2 + 2 + 2 + 2 = 8."],
             ell="Frame: “There are 4 rows of ___.”", tier2="Count on in 2s.",
             watch="Drawing lines down. Response: “Across makes rows.”", tools=GR(4, 2)),
    ],
    "youdo": [
        dict(intro="Count the rows and the squares.", point="Every row has 5 squares, so add the rows: 5 + 5 = 10.",
             steps=["1. Count the rows.", "2. Count one row.", "3. Add the rows."],
             tell="“Rows go across.”", ell="Frame: “There are ___ rows of ___.”",
             tier2="Cover one row.", watch="Writing 5 rows of 2. Response: “Sweep across: how many rows?”", tools=GR(2, 5)),
        dict(intro="Draw 2 rows and 2 columns.", point="2 rows, each with 2 same-size squares: 2 + 2 = 4.",
             steps=["1. One line across.", "2. One line down.", "3. Count."],
             tell="“Tick mark to tick mark with a ruler.”", ell="Frame: “There are ___ squares.”",
             tier2="Tiles first.", watch="Writing 2. Response: “Count the squares, not the lines.”", tools=GR(2, 2)),
        dict(intro="Count the rows and the squares.", point="Every row has 2 squares, so add the rows: 2 + 2 + 2 = 6.",
             steps=["1. Count the rows.", "2. Count one row.", "3. Add the rows."],
             tell="“Each row has the same number.”", ell="Frame: “There are ___ rows of ___.”",
             tier2="Count on in 2s.", watch="Writing 2 rows of 3. Response: “Rows go across.”", tools=GR(3, 2)),
        dict(intro="Draw 3 rows and 4 columns.", point="3 rows, each with 4 same-size squares: 4 + 4 + 4 = 12.",
             steps=["1. Two lines across.", "2. Three lines down.", "3. 4 + 4 + 4 = 12."],
             tell="“Use every tick mark.”", ell="Frame: “3 rows of 4 is ___.”",
             tier2="Tiles first.", watch="Missing a line. Response: “Each tick mark needs a line.”", tools=GR(3, 4)),
        dict(intro="Check: same-size squares?", point="All the parts have the same size and 4 equal sides, so Yes.",
             steps=["1. Look at each square.", "2. Same size?", "3. Circle."],
             tell="“Check the rows and the columns.”", ell="Frame: “The squares are the same size.”",
             tier2="Lay a tile on two squares.", watch="Circling No because there are many squares. Response: “Same size, not same number.”"),
        dict(intro="Draw the columns, then count.", point="Lines down make 3 columns, so each of the 4 rows has 3 squares: 3 + 3 + 3 + 3 = 12.",
             steps=["1. Join the tick marks down: 2 lines.", "2. Count one row: 3.", "3. 3 + 3 + 3 + 3 = 12."],
             tell="“Down makes columns.”", ell="Frame: “There are 4 rows of ___.”",
             tier2="Count on in 3s.", watch="Drawing lines across. Response: “The rows are there. Draw down.”", tools=GR(4, 3)),
        dict(intro="Draw the tiles on the tray.", point="Each row has 5 tiles, so add the 3 rows: 5 + 5 + 5 = 15 tiles.",
             steps=["1. Draw the lines across and down.", "2. Count one row: 5.", "3. 5 + 5 + 5 = 15."],
             tell="“Each tile is one square.”", ell="Frame: “There are ___ tiles.”",
             tier2="Tiles first.", watch="Writing 8 (3 + 5). Response: “3 rows of 5: add 5 three times.”",
             tools=GR(3, 5), reveals="Uses rows to count a real-life array."),
        dict(intro="Check Hamad's count.", point="Each of the 4 rows has 4 squares: 4 + 4 + 4 + 4 = 16, not 8. Hamad counted only 2 rows.",
             steps=["1. Count the rows: 4.", "2. Count one row: 4.", "3. 4 + 4 + 4 + 4 = 16."],
             tell="“Count every row.”", ell="Frame: “Hamad is not right. There are ___ squares.”",
             tier2="Count on in 4s with fingers.", watch="Agreeing with 8. Response: “Count all 4 rows.”",
             tools=GR(4, 4), reveals="Checks a count with rows."),
    ],
    "exit": [
        dict(intro="Draw 2 rows and 4 columns.", point="2 rows, each with 4 same-size squares: 4 + 4 = 8.",
             ell="Read aloud. Gesture across and down.", tier2="Allow tiles.",
             watch="Uneven squares. Response: “Use the tick marks.”", reveals="Breaks apart and counts.", tools=GR(2, 4)),
        dict(intro="Count the rows and the squares.", point="Every row has 3 squares, so add the 4 rows: 3 + 3 + 3 + 3 = 12.",
             ell="Frame: “There are ___ rows of ___.”", tier2="Cover all but one row.",
             watch="Writing 3 rows of 4. Response: “Rows go across.”", reveals="Counts by rows.", tools=GR(4, 3)),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, ARR, BUN, GRID, MONEY, CLK, TALLY, HUND


def _rc(r, c, draw=False, what="squares"):
    adds = " + ".join([str(c)] * r)
    first = (f"Fold a paper rectangle {r - 1} time{'s' if r > 2 else ''} across and {c - 1} time{'s' if c > 2 else ''} down." if draw
             else f"Cover the rectangle with {r * c} square tiles: {r} rows of {c}.")
    return S([first, f"Count the {what} in one row: {c}.", f"Add the rows: {adds} = {r * c}."],
             [f"Draw {r} rows of {c} squares on squared paper.", f"Write {c} at the end of each row. Add: {r * c}."],
             f"“There are {r} rows of {c}. That is {r * c} {what}.”", [GRID(c, r), ARR(r, c)])


def _same(ok):
    return S(["Cut out one part. Lay it on top of the other parts.", "They match: same size." if ok else "Some parts are bigger: not the same size."],
             ["Measure each part with a ruler or count grid squares.", "All sides the same: squares." if ok else "Different widths: not same-size squares."],
             "“Same-size squares match exactly.”", [GRID(3, 3) if ok else GRID(4, 2)])


sup(L, {
    "prereq": [
        _rc(2, 3),
        S(["Make 3 towers of 4 cubes.", "Count on: 4, 8, 12."], ["Jump 4, 4, 4 on a number line."], "“4 + 4 + 4 is 12.”",
          [NL(0, 12, jumps=[[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]), ARR(3, 4)]),
        _same(False),
    ],
    "ido": [_rc(2, 4), _rc(3, 3, True)],
    "wedo": [_rc(3, 5), _rc(2, 3, True), _same(False), _rc(4, 2, True)],
    "youdo": [_rc(2, 5), _rc(2, 2, True), _rc(3, 2), _rc(3, 4, True), _same(True), _rc(4, 3, True), _rc(3, 5, what="tiles"),
              S(["Cover the rectangle with 4 rows of 4 tiles.", "Count: 4 + 4 + 4 + 4 = 16, not 8.", "Hamad counted only 2 rows."],
                ["Draw 4 rows of 4 squares. Write 4 at the end of each row."], "“Add every row: 16.”", [GRID(4, 4), ARR(4, 4)])],
    "exit": [_rc(2, 4, True), _rc(4, 3)],
})

warm(L, [
    W("In this box we read the time.", ["The long hand points to 12: o’clock.", "The short hand points to 4.", "4 o’clock."],
      "When the long hand points to 12, it is o’clock.", "Frame: “It is ___ o’clock.”", "Use a real clock.",
      "Saying half past 4. Response: “The long hand is on 12, not 6.”", [CLK("4:00", digital=False, hands=True)],
      S(["Set a toy clock: long hand on 12, short hand on 4."], ["Draw a clock with the long hand on 12."], "“Long hand on 12: o’clock.”",
        [CLK("4:00", digital=False, hands=True)])),
    W("In this box we count tally marks.", ["A gate is 5.", "Count on the single marks: 6, 7.", "Write 7."],
      "A tally gate of 5 lets us count in 5s, then on.", "Frame: “5 and 2 more is ___.”", "Make tally marks with lolly sticks.",
      "Counting the gate as 4. Response: “The line across is the 5th mark.”", [TALLY(["Marks"], [7])],
      S(["Lay 4 sticks and 1 across: 5. Add 2 more: 7."], ["Draw a gate of 5 and 2 marks. Count: 5, 6, 7."], "“Count the gate as 5.”",
        [TALLY(["Marks"], [7])])),
    W("In this box we count dirham coins.", ["Start with the 10s: 10, 20.", "Count on: 25, 26.", "Write 26 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 4 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[10, 10, 5, 1])],
      S(["Lay out 10, 10, 5 and 1 dh.", "Count on: 10, 20, 25, 26."], ["Draw the coins. Jump on a number line: 10, 20, 25, 26."],
        "“Big coins first. Count on.”", [MONEY(coins=[10, 10, 5, 1]), NL(0, 30, 5, marks=[10, 20, 25, 26])])),
    W("In this box we add 3 tens to 45.", ["45 is 4 tens and 5 ones.", "Add 3 tens: 7 tens.", "The ones stay 5: 75."],
      "Adding tens changes only the tens digit.", "Frame: “4 tens and 3 tens is 7 tens.”", "Build 45 with base 10. Add 3 rods.",
      "Writing 48 (added 3 ones). Response: “30 is 3 tens. Add 3 rods.”", [BUN(45), HUND([45, 55, 65, 75])],
      S(["Build 45. Add 3 rods. Count in 10s: 55, 65, 75."], ["Find 45 on a 100 square. Jump down 3 rows: 75."], "“Only the tens change.”",
        [BUN(75), HUND([45, 55, 65, 75])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The grid of squares first, then the array of rows and columns, then equal groups.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "clock", "time": "4:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [4]}],
        [{"k": "tally", "cats": ["Marks"], "counts": [7]}, {"k": "barchart", "cats": ["Marks"], "vals": [7], "step": 1}, {"k": "pictogram", "cats": ["Marks"], "vals": [7], "key": 1}],
        [{"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25, 26]}, {"k": "pvchart", "digits": 10}],
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "hundred", "shade": [45, 55, 65, 75]}, {"k": "base10", "a": 45, "b": 30, "op": "+"}],
    ],
    "prereq": [
        [{"k": "grid", "rows": 2, "cols": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "areatiles", "cols": 3, "rows": 2}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}],
        [{"k": "grid", "cols": 4, "rows": 2}, {"k": "array", "rows": 2, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 2}],
    ],
    "ido": [
        [{"k": "grid", "rows": 2, "cols": 4}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 4, "rows": 2}],
        [{"k": "grid", "rows": 3, "cols": 3}, {"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "areatiles", "cols": 3, "rows": 3}],
    ],
    "wedo": [
        [{"k": "grid", "rows": 3, "cols": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 3}],
        [{"k": "grid", "rows": 2, "cols": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "areatiles", "cols": 3, "rows": 2}],
        [{"k": "grid", "cols": 4, "rows": 2}, {"k": "array", "rows": 2, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 2}],
        [{"k": "grid", "rows": 4, "cols": 2}, {"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "areatiles", "cols": 2, "rows": 4}],
    ],
    "youdo": [
        [{"k": "grid", "rows": 2, "cols": 5}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 2}],
        [{"k": "grid", "rows": 2, "cols": 2}, {"k": "array", "rows": 2, "cols": 2, "showTotal": True}, {"k": "areatiles", "cols": 2, "rows": 2}],
        [{"k": "grid", "rows": 3, "cols": 2}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "areatiles", "cols": 2, "rows": 3}],
        [{"k": "grid", "rows": 3, "cols": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 4, "rows": 3}],
        [{"k": "grid", "cols": 3, "rows": 3}, {"k": "array", "rows": 3, "cols": 3}, {"k": "areatiles", "cols": 3, "rows": 3}],
        [{"k": "grid", "rows": 4, "cols": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "areatiles", "cols": 3, "rows": 4}],
        [{"k": "grid", "rows": 3, "cols": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 3}],
        [{"k": "grid", "rows": 4, "cols": 4}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 4, "rows": 4}],
    ],
    "exit": [
        [{"k": "grid", "rows": 2, "cols": 4}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 4, "rows": 2}],
        [{"k": "grid", "rows": 4, "cols": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "areatiles", "cols": 3, "rows": 4}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "clock", "time": "4:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [4]}),
        ({"k": "tally", "cats": ["Marks"], "counts": [7]}, {"k": "barchart", "cats": ["Marks"], "vals": [7], "step": 1}),
        ({"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25, 26]}),
        ([{"k": "base10", "a": 45, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 80, "step": 1, "labels": [45, 55, 65, 75], "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}),
    ],
    "prereq": [
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}),
        ({"k": "grid", "cols": 4, "rows": 2}, {"k": "areatiles", "cols": 4, "rows": 2}),
    ],
    "ido": [
        ({"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}),
        ([{"k": "partition", "shape": "rectangle", "parts": 9}, {"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}], {"k": "array", "rows": 3, "cols": 3, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ([{"k": "partition", "shape": "rectangle", "parts": 6}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}], {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "grid", "cols": 4, "rows": 2}, {"k": "areatiles", "cols": 4, "rows": 2}),
        ([{"k": "partition", "shape": "rectangle", "parts": 8}, {"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}], {"k": "array", "rows": 4, "cols": 2, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}),
        ([{"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "equalgroups", "groups": 2, "each": 2, "total": "?", "answer": 4}], {"k": "array", "rows": 2, "cols": 2, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}),
        ([{"k": "partition", "shape": "rectangle", "parts": 12}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}], {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "grid", "cols": 3, "rows": 3}, {"k": "areatiles", "cols": 3, "rows": 3}),
        ([{"k": "partition", "shape": "rectangle", "parts": 12}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}], {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ({"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}),
    ],
    "exit": [
        ([{"k": "partition", "shape": "rectangle", "parts": 8}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}], {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='word', prompt="Show the card: 4 o'clock or half past 4?", choices=["4 o'clock", 'half past 4'], answer="4 o'clock", correct_when="Shows 4 o'clock: 4 o'clock", tool={'k': 'clock', 'time': '4:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tally marks on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tally', 'cats': ['Marks'], 'counts': [7]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many squares on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'grid', 'rows': 2, 'cols': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 + 4 + 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'grid', 'cols': 4, 'rows': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts the same size?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No', tool={'k': 'grid', 'cols': 4, 'rows': 2}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='There are 2 rows of 4. That is ___ squares.', correct_when='Says it (or points while the adult says it): 2 rows of 4 · 8 squares (4 + 4)', tool={'k': 'grid', 'rows': 2, 'cols': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to part 1 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 squares (fingers or the 9 card): 9 squares (3 + 3 + 3)', tool={'k': 'grid', 'rows': 3, 'cols': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 squares after the steps: 3 rows of 5 · 15 squares', tool={'k': 'grid', 'rows': 3, 'cols': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to part 1 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 squares (fingers or the 6 card): 6 squares', tool={'k': 'grid', 'rows': 2, 'cols': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these same-size squares?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: the parts are not the same size', tool={'k': 'grid', 'cols': 4, 'rows': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to part 1 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 squares (fingers or the 8 card): 8 squares (4 rows of 2)', tool={'k': 'grid', 'rows': 4, 'cols': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 squares after the steps: 2 rows of 5 · 10 squares', tool={'k': 'grid', 'rows': 2, 'cols': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to part 1 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 squares (fingers or the 4 card): 4 squares', tool={'k': 'grid', 'rows': 2, 'cols': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 squares after the steps: 3 rows of 2 · 6 squares', tool={'k': 'grid', 'rows': 3, 'cols': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 squares (the number cards): 12 squares (4 + 4 + 4)', tool={'k': 'grid', 'rows': 3, 'cols': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these same-size squares?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'grid', 'cols': 3, 'rows': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 squares (the number cards): 12 squares (4 rows of 3)', tool={'k': 'grid', 'rows': 4, 'cols': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 tiles (the number cards): 15 tiles (5 + 5 + 5)', tool={'k': 'grid', 'rows': 3, 'cols': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Hamad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: 4 + 4 + 4 + 4 = 16 squares', tool={'k': 'grid', 'rows': 4, 'cols': 4}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to part 1 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 squares (fingers or the 8 card): 8 squares', tool={'k': 'grid', 'rows': 2, 'cols': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 squares after the steps: 4 rows of 3 · 12 squares', tool={'k': 'grid', 'rows': 4, 'cols': 3}),
    ],
})
