"""G2 · Record the measurement data in a table. Custom CCSS lesson #17 (2.MD.D.9).
No White Rose step. Sources: the CCSS standard (generate measurement data by measuring several objects to the nearest
whole unit, or by repeated measurements of the same object), its EE M.EE.2.MD.9 ("Create physical bar graphs from
sorted objects (e.g., line up different colored toy cars)."), MW4K "Length · 02 Measuring Objects with a Ruler Customary
Units", "Length · 01 Measuring Objects with a Ruler Metric Units" and "Data & Graphs · 18 Drawing Tally and Word
Problems" (ideas only, all redrawn). Pictures: sets of objects over one ruler and data tables to fill in or read."""
from lessons import BOX, SBOX, choices, _gd, coins_svg
from defs._cc_b2 import (measure, measure_set, table, nl_arrow, frame, vis, finish, sheet_guide, warm_guide)

NL = lambda a, b, marks=(): {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": list(marks)}
LEN_IN, LEN_CM = "Length (in)", "Length (cm)"
TW = (150, 150)

L = dict(
    id="G2_Record_measurement_data_in_a_table", warm_h=30, check_h=46,
    tools=["datatable", "numberline", "cube", "counters"],
    grade="Grade 2",
    title="Record the measurement data in a table",
    ican="I can measure objects and write the lengths in a table.",
    ccss="2.MD.D.9",
    wrm="Custom CCSS lesson · #17",
    student_intro="In this lesson we will measure objects and write the lengths in a table.",
    warm4=[
        dict(q=f'<p>Count the money.</p><div class="vis">{coins_svg([25, 5, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="31 dirhams", slide="Count the money: 25 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term"),
        dict(q=f'<p>Count in 5s. Write the next number.</p><p class="big">25, 30, 35</p><p class="frame">{BOX}</p>', a="40", slide="Count in 5s: 25, 30, 35, ___", strand="Counting", when="last term"),
        dict(q=f'<p class="big">5 × 7 = {SBOX}</p>', a="35", slide="5 × 7 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'<p class="big">65 − 40 = {SBOX}</p>', a="25", slide="65 − 40 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'How many toys does Noor have?<div class="vis">{table(["Name", "Toys"], [["Ali", 4], ["Noor", 6]], w=(110, 90), tall=False)}</div><p class="big">{SBOX}</p>', a="6", slide="Read the table. How many toys does Noor have?"),
        dict(q=f'Find the length.<div class="vis">{measure("crayon", 3, "in", n=4)}</div><p class="big">{SBOX} in</p>', a="3 inches", slide="How long is the crayon? ___ inches"),
        dict(q=f'Find the length to the nearest inch.<div class="vis">{measure("marker", 3.8, "in", n=4)}</div><p class="big">{SBOX} in</p>', a="about 4 inches", slide="How long is the marker, to the nearest inch?"),
    ],
    intro=dict(
        vocab=[("data", "the numbers we collect"), ("table", "rows and columns that show data"), ("column", "a line of boxes going down")],
        svg=table(["Object", LEN_IN], [["pencil", 6], ["crayon", 3], ["eraser", 2]], w=TW),
        rule="Measure each object. Find its row. Write the length in the table.",
        stem="The ___ is about ___ inches. I write ___ in the table.",
    ),
    ido=[
        dict(multistep=False, prompt="1. Find the length of each object. 2. Write the lengths in the table.", wide=True,
             svg=measure_set([("A", "pencil", 6.1), ("B", "crayon", 2.9), ("C", "eraser", 2.2)], "in", n=7),
             work=vis(table(["Object", LEN_IN], [["A pencil", None], ["B crayon", None], ["C eraser", None]], w=TW)), a="A pencil 6 · B crayon 3 · C eraser 2"),
        dict(prompt="Circle the longest object in the table.", svg=table(["Object", LEN_IN], [["pencil", 6], ["crayon", 3], ["eraser", 2]], w=TW),
             work="", a="pencil (6 inches)"),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[9], [9], [10], [9]], "corner": "Name"}], prompt="4 children measure the same book. Count the children who write 9 inches.",
             svg=table(["Name", LEN_IN], [["Omar", 9], ["Sara", 9], ["Ali", 10], ["Noor", 9]], w=TW),
             work=frame(f'{BOX} children'), a="3 children"),
    ],
    wedo=[
        dict(multistep=False, prompt="1. Find the length of each object. 2. Write the lengths in the table.",
             svg=measure_set([("A", "ribbon", 8.1), ("B", "stick", 4.9), ("C", "glue", 7.2)], "cm", n=10),
             work=vis(table(["Object", LEN_CM], [["A ribbon", None], ["B stick", None], ["C glue", None]], w=TW)), a="A ribbon 8 · B stick 5 · C glue 7"),
        dict(prompt="Circle the name with the shortest pencil.", svg=table(["Name", LEN_IN], [["Omar", 5], ["Sara", 7], ["Ali", 4], ["Noor", 7]], w=TW),
             work="", a="Ali (4 inches)"),
        dict(prompt="Count the pencils that are 7 inches long.", svg=table(["Name", LEN_IN], [["Omar", 5], ["Sara", 7], ["Ali", 4], ["Noor", 7]], w=TW),
             work=frame(f'{BOX} pencils'), a="2 pencils"),
        dict(prompt="The lengths are 6, 4, 6, 5, 6 inches. Complete the table.",
             svg=table([LEN_IN, "How many"], [[4, None], [5, None], [6, None]], w=(150, 130)), work="", a="4: 1 · 5: 1 · 6: 3"),
    ],
    youdo=[
        dict(stars=1, multistep=False, prompt="1. Find the length of each object. 2. Write the lengths in the table.",
             svg=measure_set([("A", "straw", 4.1), ("B", "crayon", 2.9)], "in", n=5),
             work=vis(table(["Object", LEN_IN], [["A straw", None], ["B crayon", None]], w=TW)), a="A straw 4 · B crayon 3"),
        dict(stars=1, prompt="Circle the longest object in the table.", svg=table(["Object", LEN_CM], [["eraser", 4], ["glue", 8], ["ribbon", 10]], w=TW),
             work="", a="ribbon (10 cm)"),
        dict(stars=1, prompt="Find the length of the marker.", svg=table(["Object", LEN_IN], [["brush", 7], ["marker", 5], ["straw", 6]], w=TW),
             work=frame(f'{BOX} inches'), a="5 inches"),
        dict(stars=2, multistep=False, prompt="1. Find the length of each object. 2. Write the lengths in the table.",
             svg=measure_set([("A", "eraser", 3.8), ("B", "crayon", 7.1), ("C", "stick", 9.2)], "cm", n=10),
             work=vis(table(["Object", LEN_CM], [["A eraser", None], ["B crayon", None], ["C stick", None]], w=TW)), a="A 4 · B 7 · C 9"),
        dict(stars=2, prompt="The lengths are 3, 5, 3, 4, 3 inches. Complete the table.",
             svg=table([LEN_IN, "How many"], [[3, None], [4, None], [5, None]], w=(150, 130)), work="", a="3: 3 · 4: 1 · 5: 1"),
        dict(stars=2, prompt="Find how much longer Mariam's ribbon is than Hamad's ribbon.", svg=table(["Name", LEN_IN], [["Mariam", 8], ["Hamad", 6]], w=TW),
             work=frame(f'{BOX} inches'), a="2 inches (8 − 6)"),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["Yusuf", "Fatima", "Hamad", "Sara", "Ali"], "data": [[24], [25], [24], [24], [23]], "corner": "Name"}], stars=3, prompt="5 children measure the same desk. Find the length that most children write.",
             svg=table(["Name", LEN_IN], [["Yusuf", 24], ["Fatima", 25], ["Hamad", 24], ["Sara", 24], ["Ali", 23]], w=TW, rh=40),
             work=frame(f'{BOX} inches'), a="24 inches (3 children)"),
        dict(stars=3, prompt="Find how much shorter the crayon is than the pencil.", svg=table(["Object", LEN_IN], [["pencil", 7], ["crayon", 4]], w=TW),
             work=frame(f'{BOX} inches'), a="3 inches (7 − 4)"),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="1. Find the length of each object. 2. Write the lengths in the table.",
             svg=measure_set([("A", "pencil", 5.1), ("B", "crayon", 3.8)], "in", n=6), work=vis(table(["Object", LEN_IN], [["A pencil", None], ["B crayon", None]], w=TW)),
             a="A pencil 5 · B crayon 4"),
        dict(wide=True, prompt="Circle the shortest object in the table.",
             work=vis(table(["Object", LEN_IN], [["key", 3], ["spoon", 6], ["brush", 7]], w=TW)), a="key (3 inches)"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.D.9"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Measure each object to the nearest unit and write each length in its row of a table: “The ___ is about ___ inches. I write ___ in the table.”</p>
<div class="dnm"><b>Do not miss:</b> the table header names the unit; each object has its own row; read across the row to find a length.</div>
<h4>Key model</h4><p>A 2-column table: Object | Length (inches). A set of objects A, B, C over one ruler.</p>
<h4>Avoid</h4><p>Writing the unit in every cell (it is in the header). Tables with more than 5 rows.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: money, count in 5s, multiply, subtract tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a ruler from 0.</li><li>Read a simple table.</li><li>Measure to the nearest inch.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot read across a row, use a strip of paper under the row.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>data</b> = the numbers we collect</li><li><b>table</b> = rows and columns that show data</li><li><b>column</b> = a line of boxes going down</li></ul>
<h4>Teacher words</h4><ul><li>“Find the row. Read across.”</li><li>“The header tells the unit.”</li></ul>
<h4>Routine</h4><p>Measure, say the length, find the row, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Measure a set and fill the table.</li><li>Read the table to find the longest.</li><li>Repeated measurements of one book.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes in the wrong row</b>: “Point to the name. Slide your finger across.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A measures and says the length, B finds the row and writes it.</p>
<h4>Watch for</h4><ul><li><b>Counts rows, not values</b> (“How many are 7?” answered 4): “Find each 7 and touch it.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper strips for reading rows.</p>
<h4>Skip if overloaded</h4><p>Protect: measure a set and fill the table, read one length. Leave the ★★★ repeated measurement for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A pencil 5, B crayon 4. Shows: measures and records data.</li><li>Key is the shortest. Shows: reads a table.</li></ul>
<h4>Show call</h4><p>Show a table with one length in the wrong row. “What is wrong? How do you know?”</p>""",
    "Sheet": sheet_guide("“The ___ is about ___ inches.” “I write ___ in the table.” “The longest is ___.”", "Rulers, real objects, paper strips to read rows."),
}
L["warm_guide"] = warm_guide(["money", "count in 5s", "multiply", "subtract tens"], "Give play coins for box 1, a 5s track for box 2 and base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will measure objects and write the lengths in a table.",
    point="A table keeps our data: one row for each object, the unit in the header.",
    ell="Pre-teach data, table, column with the class table on the board. Frame: “The ___ is about ___ inches.”",
    student="“I write ___ in the table.” Choral, partner, alone.",
    tier2="EE access (M.EE.2.MD.9): put real objects in a row on a big table mat, one object in each row, before writing numbers.",
    watch="Students who write the number in the wrong row. Response: “Point to the name. Read across.”")

finish(L, {
    "prereq": [
        dict(tools=[{"k": "datatable", "cols": ["Toys"], "rows": ["Ali", "Noor"], "data": [[4], [6]], "corner": "Name"}], intro="We read a table.", point="Each row is one child: find the name, then read across to the number in the same row.",
             steps=["Find Noor.", "Slide across.", "Read 6."],
             ell="Frame: “Noor has ___ toys.”", tier2="A paper strip under the row.",
             watch="Writing 4 (Ali's row). Response: “Point to Noor first.”"),
        dict(intro="We find the length of the crayon.", point="Start at 0: the end number counts the inch spaces: 3.",
             steps=["Find 0.", "Follow the red line.", "Read 3."],
             ell="Frame: “It is ___ inches.”", tier2="Count the inch spaces with a finger.",
             watch="Reading 4 (the last number). Response: “Read at the red line.”", tools=[NL(0, 4, [3])],
             stuck="Gate: practice “start at 0” with a real ruler."),
        dict(intro="We measure to the nearest inch.", point="The end is between 3 and 4, past the middle, so it is closer to 4: about 4 inches.",
             steps=["Start at 0.", "Follow the red line.", "Pick the closer mark: 4."],
             ell="Frame: “It is about ___ inches.”", tier2="Forced choice: “3 or 4?”",
             watch="Writing 3 (the mark before). Response: “Closer, not before.”", tools=[NL(0, 4, [4])]),
    ],
    "ido": [
        dict(intro="We measure 3 objects and write the lengths in the table.", point="One row for each object, so each length goes next to its own name: the table keeps the data in order.",
             steps=["Measure A: about 6.", "Find the row “A pencil”.", "Write 6.", "Do B and C."],
             say="“A ends near 6. Where do I write 6?”", student="“The pencil is about 6 inches. I write 6.”",
             ell="Point to the header words. Frame: “The ___ is about ___ inches.”", tier2="Cover the rows not in use.",
             watch="Writing the length in the Object column. Response: “Numbers go in the Length column.”", tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["A pencil", "B crayon", "C eraser"], "data": [[""], [""], [""]], "corner": "Object"}, NL(0, 7, [6, 3, 2])]),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon", "eraser"], "data": [[6], [3], [2]], "corner": "Object"}], intro="We read the table to find the longest object.", point="All lengths are in the same unit, so the biggest number is the longest object.",
             steps=["Read each length: 6, 3, 2.", "6 is the biggest.", "Circle pencil."],
             say="“Which number is biggest?”", student="“The pencil is the longest. It is 6 inches.”",
             ell="Frame: “The ___ is the longest.”", tier2="Put 6, 3 and 2 cubes in towers to compare.",
             watch="Circling the first row. Response: “Look at the numbers, not the order.”"),
        dict(intro="4 children measure the same book.", point="Each row is one child, so count the rows that show 9: 3 children.",
             steps=["Read the Length column.", "Touch each 9.", "Count: 3."],
             say="“Same book. Why is Ali's number different?”", student="“3 children write 9 inches.”",
             ell="Frame: “___ children write 9 inches.”", tier2="Put a counter on each 9.",
             watch="Writing 4 (all the children). Response: “Count only the 9s.”"),
    ],
    "wedo": [
        dict(intro="We measure 3 objects in centimeters and fill the table.", point="Each object has its own row; round each end to the closer cm mark and write it next to the name.",
             steps=["A: about 8.", "B: about 5.", "C: about 7.", "Write each in its row."],
             ell="Partners: A says the length, B writes it.", tier2="Cover two rows of the picture.",
             watch="Writing 4 for B (the mark before). Response: “Closer, not before.”", tools=[{"k": "datatable", "cols": ["Length (cm)"], "rows": ["A ribbon", "B stick", "C glue"], "data": [[""], [""], [""]], "corner": "Object"}, NL(0, 10, [8, 5, 7])]),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[5], [7], [4], [7]], "corner": "Name"}], intro="We find the shortest pencil.", point="Same unit, so the smallest number is the shortest pencil: Ali, 4.",
             steps=["Read 5, 7, 4, 7.", "4 is the smallest.", "Circle Ali."],
             ell="Frame: “___'s pencil is the shortest.”", tier2="Cube towers of 5, 7, 4, 7.",
             watch="Circling Sara (the biggest). Response: “Shortest means the smallest number.”"),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[5], [7], [4], [7]], "corner": "Name"}], intro="We count the pencils that are 7 inches.", point="Each row is one pencil, so count the rows with 7: 2 pencils.",
             steps=["Read the Length column.", "Touch each 7.", "Count: 2."],
             ell="Frame: “___ pencils are 7 inches.”", tier2="Put a counter on each 7.",
             watch="Writing 7 (the length). Response: “How many pencils, not how long.”"),
        dict(tools=[{"k": "datatable", "cols": ["How many"], "rows": ["4", "5", "6"], "data": [[""], [""], [""]], "corner": "Length (in)"}], intro="We sort a list of lengths into a table.", point="Count how many of each length; the How many numbers add up to 5 because there are 5 lengths.",
             steps=["Cross out each number as you count it.", "4: 1. 5: 1. 6: 3.", "Write the counts."],
             ell="Frame: “___ objects are ___ inches.”", tier2="Write each number on a sticky note and sort the notes.",
             watch="Missing a 6. Response: “Cross out each number when you count it.”"),
    ],
    "youdo": [
        dict(intro="Measure 2 objects and fill the table.", point="Round each end to the closer inch, then write it in the object's own row: straw 4, crayon 3.",
             steps=["1. Measure A.", "2. Write it in row A.", "3. Measure B.", "4. Write it in row B."],
             tell="“Follow each red line down.”", ell="Frame: “The ___ is about ___ inches.”",
             tier2="Cover row B while you do A.", watch="Writing 2 for B. Response: “B is almost 3. Which is closer?”", tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["A straw", "B crayon"], "data": [[""], [""]], "corner": "Object"}, NL(0, 5, [4, 3])]),
        dict(tools=[{"k": "datatable", "cols": ["Length (cm)"], "rows": ["eraser", "glue", "ribbon"], "data": [[4], [8], [10]], "corner": "Object"}], intro="Find the longest object in the table.", point="All lengths are in cm, so the biggest number, 10, is the longest object.",
             steps=["1. Read each length.", "2. Find the biggest number.", "3. Circle that object."],
             tell="“Look at the numbers.”", ell="Frame: “The ___ is the longest.”",
             tier2="Cube towers for 4, 8, 10.", watch="Circling glue. Response: “Which number is the biggest?”"),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["brush", "marker", "straw"], "data": [[7], [5], [6]], "corner": "Object"}], intro="Read the length of the marker.", point="Find the marker row, then read across: the length in that row is 5 inches.",
             steps=["1. Find marker.", "2. Read across.", "3. Write 5."],
             tell="“Find the name first.”", ell="Frame: “The marker is ___ inches.”",
             tier2="A paper strip under the row.", watch="Writing 7 (the first row). Response: “Point to marker first.”"),
        dict(intro="Measure 3 objects in centimeters and fill the table.", point="Round each end to the closer cm mark, then write it in the object's own row: 4, 7, 9.",
             steps=["1. Measure A.", "2. Write it in row A.", "3. Do B and C."],
             tell="“Closer, not before.”", ell="Frame: “The ___ is about ___ centimeters.”",
             tier2="Cover two rows of the picture.", watch="Writing 3 for A. Response: “A is almost 4. Which is closer?”", tools=[{"k": "datatable", "cols": ["Length (cm)"], "rows": ["A eraser", "B crayon", "C stick"], "data": [[""], [""], [""]], "corner": "Object"}, NL(0, 10, [4, 7, 9])]),
        dict(tools=[{"k": "datatable", "cols": ["How many"], "rows": ["3", "4", "5"], "data": [[""], [""], [""]], "corner": "Length (in)"}], intro="Sort the lengths into the table.", point="Count each length in the list: 3 appears 3 times, 4 once, 5 once. 3 + 1 + 1 = 5 lengths.",
             steps=["1. Count the 3s.", "2. Count the 4s.", "3. Count the 5s."],
             tell="“Cross out each number when you count it.”", ell="Frame: “___ objects are ___ inches.”",
             tier2="Number cards to sort into piles.", watch="Writing 2 for the 3s. Response: “Cross out and count again.”"),
        dict(intro="Compare two lengths in the table.", point="Same unit, so subtract to compare: 8 − 6 = 2 inches longer.",
             steps=["1. Read Mariam: 8.", "2. Read Hamad: 6.", "3. Subtract: 8 − 6."],
             tell="“How much longer means the difference.”", ell="Frame: “Mariam's ribbon is ___ inches longer.”",
             tier2="Count on from 6 to 8 on a ruler.", watch="Writing 14 (adding). Response: “Longer by: find the difference.”",
             tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["Mariam", "Hamad"], "data": [[8], [6]], "corner": "Name"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": 6}, {"label": "Mariam", "value": 8}], "diff": "?", "unit": "inches", "answer": 2}]),
        dict(intro="5 children measure the same desk.", point="Each row is one child; 24 appears 3 times, more than any other length.",
             steps=["1. Read each length.", "2. Count each number.", "3. Write the one with the most."],
             tell="“Most means the number that comes up the most times.”", ell="Frame: “Most children write ___ inches.”",
             tier2="Counter on each 24.", watch="Writing 25 (the biggest). Response: “Most children, not the longest.”",
             reveals="Reads repeated measurements in a table."),
        dict(intro="Compare two lengths in the table.", point="Same unit, so subtract to compare: 7 − 4 = 3 inches shorter.",
             steps=["1. Read pencil: 7.", "2. Read crayon: 4.", "3. Subtract: 7 − 4."],
             tell="“How much shorter means the difference.”", ell="Frame: “The crayon is ___ inches shorter.”",
             tier2="Count on from 4 to 7 on a ruler.", watch="Writing 11 (adding). Response: “Shorter by: find the difference.”",
             tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon"], "data": [[7], [4]], "corner": "Object"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 4}, {"label": "pencil", "value": 7}], "diff": "?", "unit": "inches", "answer": 3}],
             reveals="Uses table data to compare lengths."),
    ],
    "exit": [
        dict(intro="Measure 2 objects and fill the table.", point="Round each end to the closer inch, then write it in the object's own row: pencil 5, crayon 4.",
             ell="Read aloud. Frame: “The ___ is about ___ inches.”", tier2="Allow a real ruler.",
             watch="Writing 3 for B. Response: “Closer, not before.”", reveals="Measures and records data.", tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["A pencil", "B crayon"], "data": [[""], [""]], "corner": "Object"}, NL(0, 6, [5, 4])]),
        dict(tools=[{"k": "datatable", "cols": ["Length (in)"], "rows": ["key", "spoon", "brush"], "data": [[3], [6], [7]], "corner": "Object"}], intro="Find the shortest object in the table.", point="All lengths are in inches, so the smallest number, 3, is the shortest object.",
             ell="Frame: “The ___ is the shortest.”", tier2="Cube towers for 3, 6, 7.",
             watch="Circling brush. Response: “Shortest means the smallest number.”", reveals="Reads a table."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, ARR, BUN, CMP, TABLE, RUL, MONEY, COL, TALLY

_IN, _CM = "Length (in)", "Length (cm)"


def _meas(items, u):
    col = _IN if u == "in" else _CM
    names = [n for n, _ in items]
    vals = [v for _, v in items]
    return S(["Measure each object on a ruler, one at a time. One end on 0.", "Read the closest mark. Say it: “The ___ is ___ long.”",
              "Write each length in its row of the table."],
             ["Draw the table: object, then length.", "Fill one row for each object you measure."], "“One object, one row.”",
             [TABLE([col], names, [["?"] for _ in names], corner="Object", answers=vals), RUL(vals[0], unit=u, length=12 if u == "in" else 15)])


def _read(names, vals, u, q, ans, corner="Object"):
    col = _IN if u == "in" else _CM
    return S(["Cut a paper strip for each length in the table.", q], ["Draw a bar for each row, from the same start.", f"Compare the bars: {ans}."],
             "“Read across: name, then length.”", [TABLE([col], names, [[v] for v in vals], corner=corner), NL(0, max(vals) + 1, 1, marks=vals)])


sup(L, {
    "prereq": [
        S(["Read the table: find Noor’s row.", "Read across to the number: 6."], ["Point to Noor, slide your finger right: 6."], "“Find the row. Read across.”",
          [TABLE(["Toys"], ["Ali", "Noor"], [[4], [6]], corner="Name")]),
        S(["Lay the crayon on a ruler. One end on 0.", "Count the inch spaces: 3."], ["Draw a ruler line. Shade 3 spaces."], "“Start at 0. Count the spaces.”",
          [RUL(3, unit="in", length=6, obj="crayon"), NL(0, 4, marks=[3])]),
        S(["Lay the marker on a ruler. The end is between 3 and 4.", "It is closer to 4: about 4 inches."], ["Draw 3 and 4 with a half way mark. The end is past half way."],
          "“Which mark is closer?”", [RUL(3.75, unit="in", length=6, obj="stick"), NL(3, 4, 1, marks=[4])]),
    ],
    "ido": [_meas([("A pencil", 6), ("B crayon", 3), ("C eraser", 2)], "in"),
            _read(["pencil", "crayon", "eraser"], [6, 3, 2], "in", "Line up the strips: the pencil strip is longest.", "the pencil (6) is longest"),
            S(["Give 4 children a card each: 9, 9, 10, 9.", "Stand up if your card says 9: 3 children."], ["Tick each 9 in the table. Count the ticks: 3."],
              "“Touch each 9 and count.”", [TABLE([_IN], ["Omar", "Sara", "Ali", "Noor"], [[9], [9], [10], [9]], corner="Name"), TALLY(["9 inches", "10 inches"], [3, 1])])],
    "wedo": [_meas([("A ribbon", 8), ("B stick", 5), ("C glue", 7)], "cm"),
             _read(["Omar", "Sara", "Ali", "Noor"], [5, 7, 4, 7], "in", "Line up the strips: Ali’s strip is shortest.", "Ali (4) is shortest", "Name"),
             S(["Give 4 children a card each: 5, 7, 4, 7.", "Stand up if your card says 7: 2 children."], ["Tick each 7 in the table. Count: 2."], "“Touch each 7 and count.”",
               [TABLE([_IN], ["Omar", "Sara", "Ali", "Noor"], [[5], [7], [4], [7]], corner="Name")]),
             S(["Write each length on a sticky note: 6, 4, 6, 5, 6.", "Sort the notes into piles: 4, 5 and 6.", "Count each pile: 1, 1, 3."],
               ["Make a tally for 4, 5 and 6. Then write the totals."], "“Sort, then count each pile.”",
               [TALLY(["4 in", "5 in", "6 in"], [1, 1, 3]), TABLE(["How many"], ["4", "5", "6"], [["?"], ["?"], ["?"]], corner=_IN, answers=[1, 1, 3])])],
    "youdo": [_meas([("A straw", 4), ("B crayon", 3)], "in"),
              _read(["eraser", "glue", "ribbon"], [4, 8, 10], "cm", "Line up the strips: the ribbon strip is longest.", "the ribbon (10) is longest"),
              S(["Find the marker row in the table.", "Read across: 5 inches."], ["Point to marker, slide your finger right: 5."], "“Find the row. Read across.”",
                [TABLE([_IN], ["brush", "marker", "straw"], [[7], [5], [6]], corner="Object")]),
              _meas([("A eraser", 4), ("B crayon", 7), ("C stick", 9)], "cm"),
              S(["Write each length on a sticky note: 3, 5, 3, 4, 3.", "Sort into piles: 3, 4 and 5. Count each pile: 3, 1, 1."],
                ["Make a tally for 3, 4 and 5. Then write the totals."], "“Sort, then count each pile.”",
                [TALLY(["3 in", "4 in", "5 in"], [3, 1, 1]), TABLE(["How many"], ["3", "4", "5"], [["?"], ["?"], ["?"]], corner=_IN, answers=[3, 1, 1])]),
              S(["Cut strips of 8 and 6 inches. Line up the ends.", "Measure the part that sticks out: 2 inches."], ["Draw 2 bars from the same start. The gap is 8 − 6 = 2."],
                "“How much longer: find the gap.”", [CMP("Hamad", 6, "Mariam", 8, "inches", answer=2), TABLE([_IN], ["Mariam", "Hamad"], [[8], [6]], corner="Name")]),
              S(["Sort the 5 lengths: 24, 25, 24, 24, 23.", "The biggest pile is 24: 3 children."], ["Tally each length. The longest tally is 24."], "“Most children: the biggest pile.”",
                [TABLE([_IN], ["Yusuf", "Fatima", "Hamad", "Sara", "Ali"], [[24], [25], [24], [24], [23]], corner="Name"), TALLY(["23", "24", "25"], [1, 3, 1])]),
              S(["Cut strips of 7 and 4 inches. Line up the ends.", "Measure the gap: 3 inches."], ["Draw 2 bars from the same start. The gap is 7 − 4 = 3."],
                "“How much shorter: find the gap.”", [CMP("crayon", 4, "pencil", 7, "inches", answer=3), TABLE([_IN], ["pencil", "crayon"], [[7], [4]], corner="Object")])],
    "exit": [_meas([("A pencil", 5), ("B crayon", 4)], "in"),
             _read(["key", "spoon", "brush"], [3, 6, 7], "in", "Line up the strips: the key strip is shortest.", "the key (3) is shortest")],
})

warm(L, [
    W("In this box we count the money.", ["Start with 25.", "Count on: 30, 31.", "Write 31 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 3 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[25, 5, 1])],
      S(["Lay out 25, 5 and 1 dh.", "Count on: 25, 30, 31."], ["Draw the coins. Jump on a number line: 25, 30, 31."], "“Big coins first. Count on.”",
        [MONEY(coins=[25, 5, 1]), NL(20, 35, 1, labels=[20, 25, 30, 35], marks=[25, 30, 31])])),
    W("In this box we count in 5s.", ["Say 25, 30, 35.", "Each time add 5.", "Next is 40."], "Counting in 5s: each number is 5 more.",
      "Frame: “After 35 comes ___.”", "Hop on a number line in 5s.", "Writing 36. Response: “We count in 5s. 35 and 5 more.”", [NL(20, 45, 5, marks=[40])],
      S(["Hold up hands: 5 fingers each. Count: 25, 30, 35, 40."], ["Draw a number line in 5s. Jump from 35 to 40."], "“5 more each time.”",
        [NL(20, 45, 5, marks=[25, 30, 35, 40])])),
    W("In this box we find 5 × 7.", ["7 groups of 5.", "Count in 5s: 5, 10 ... 35.", "Write 35."],
      "5 × 7 is 7 equal groups of 5.", "Frame: “7 groups of 5 is ___.”", "Count in 5s on fingers.",
      "Writing 12 (5 + 7). Response: “× means groups. Count in 5s.”", [EQ(7, 5), ARR(7, 5)],
      S(["Make 7 groups of 5 counters.", "Count in 5s: 5, 10 ... 35."], ["Draw 7 rows of 5 dots."], "“7 fives is 35.”", [ARR(7, 5)])),
    W("In this box we take 4 tens from 65.", ["65 is 6 tens and 5 ones.", "Take away 4 tens: 2 tens.", "The ones stay 5: 25."],
      "Taking away tens changes only the tens digit.", "Frame: “6 tens take away 4 tens is 2 tens.”", "Build 65 with base 10. Take away 4 rods.",
      "Writing 61 (took 4 ones). Response: “40 is 4 tens. Take 4 rods.”", [BUN(65), COL("-", 65, 40)],
      S(["Build 65. Take away 4 rods.", "Count: 2 rods and 5 cubes, 25."], ["Draw 6 sticks and 5 dots. Cross out 4 sticks."], "“Only the tens change.”",
        [BUN(65), COL("-", 65, 40)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The table first, then the tally, then the ruler or number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "coins", "coins": [25, 5, 1]}, {"k": "numberline", "from": 20, "to": 35, "step": 1, "labels": [20, 25, 30, 35], "marks": [25, 30, 31]}, {"k": "pvchart", "digits": 25}],
        [{"k": "numberline", "from": 20, "to": 45, "step": 5, "labels": "all", "marks": [40]}, {"k": "pvchart", "digits": 40}, {"k": "hundred", "shade": [40]}],
        [{"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}],
        [{"k": "bundles", "tens": 6, "ones": 5}, {"k": "column", "op": "-", "a": 65, "b": 40}, {"k": "base10", "a": 65, "b": 40, "op": "-"}],
    ],
    "prereq": [
        [{"k": "datatable", "cols": ["Toys"], "rows": ["Ali", "Noor"], "data": [[4], [6]], "corner": "Name"}, {"k": "tally", "cats": ["Ali", "Noor"], "counts": [4, 6]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "marks": [3]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3.75, "object": "stick"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "marks": [4]}],
    ],
    "ido": [
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["A pencil", "B crayon", "C eraser"], "data": [[""], [""], [""]], "corner": "Object"}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 6, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [6, 3, 2]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon", "eraser"], "data": [[6], [3], [2]], "corner": "Object"}, {"k": "tally", "cats": ["pencil", "crayon", "eraser"], "counts": [6, 3, 2]}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [6, 3, 2]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[9], [9], [10], [9]], "corner": "Name"}, {"k": "tally", "cats": ["9 inches", "10 inches"], "counts": [3, 1]}],
    ],
    "wedo": [
        [{"k": "datatable", "cols": ["Length (cm)"], "rows": ["A ribbon", "B stick", "C glue"], "data": [[""], [""], [""]], "corner": "Object"}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8, 5, 7]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[5], [7], [4], [7]], "corner": "Name"}, {"k": "tally", "cats": ["Omar", "Sara", "Ali", "Noor"], "counts": [5, 7, 4, 7]}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [5, 7, 4, 7]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[5], [7], [4], [7]], "corner": "Name"}, {"k": "tally", "cats": ["Omar", "Sara", "Ali", "Noor"], "counts": [5, 7, 4, 7]}],
        [{"k": "datatable", "cols": ["How many"], "rows": ["4", "5", "6"], "data": [[""], [""], [""]], "corner": "Length (in)"}, {"k": "tally", "cats": ["4 in", "5 in", "6 in"], "counts": [1, 1, 3]}],
    ],
    "youdo": [
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["A straw", "B crayon"], "data": [[""], [""]], "corner": "Object"}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 4, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4, 3]}],
        [{"k": "datatable", "cols": ["Length (cm)"], "rows": ["eraser", "glue", "ribbon"], "data": [[4], [8], [10]], "corner": "Object"}, {"k": "tally", "cats": ["eraser", "glue", "ribbon"], "counts": [4, 8, 10]}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [4, 8, 10]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["brush", "marker", "straw"], "data": [[7], [5], [6]], "corner": "Object"}, {"k": "tally", "cats": ["brush", "marker", "straw"], "counts": [7, 5, 6]}],
        [{"k": "datatable", "cols": ["Length (cm)"], "rows": ["A eraser", "B crayon", "C stick"], "data": [[""], [""], [""]], "corner": "Object"}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4, 7, 9]}],
        [{"k": "datatable", "cols": ["How many"], "rows": ["3", "4", "5"], "data": [[""], [""], [""]], "corner": "Length (in)"}, {"k": "tally", "cats": ["3 in", "4 in", "5 in"], "counts": [3, 1, 1]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["Mariam", "Hamad"], "data": [[8], [6]], "corner": "Name"}, {"k": "tally", "cats": ["Mariam", "Hamad"], "counts": [8, 6]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": 6}, {"label": "Mariam", "value": 8}], "diff": "?", "unit": "inches", "answer": 2}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["Yusuf", "Fatima", "Hamad", "Sara", "Ali"], "data": [[24], [25], [24], [24], [23]], "corner": "Name"}, {"k": "tally", "cats": ["23", "24", "25"], "counts": [1, 3, 1]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon"], "data": [[7], [4]], "corner": "Object"}, {"k": "tally", "cats": ["pencil", "crayon"], "counts": [7, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 4}, {"label": "pencil", "value": 7}], "diff": "?", "unit": "inches", "answer": 3}],
    ],
    "exit": [
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["A pencil", "B crayon"], "data": [[""], [""]], "corner": "Object"}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 5, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5, 4]}],
        [{"k": "datatable", "cols": ["Length (in)"], "rows": ["key", "spoon", "brush"], "data": [[3], [6], [7]], "corner": "Object"}, {"k": "tally", "cats": ["key", "spoon", "brush"], "counts": [3, 6, 7]}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [3, 6, 7]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "coins", "coins": [25, 5, 1]}, {"k": "numberline", "from": 20, "to": 35, "step": 1, "labels": [20, 25, 30, 35], "marks": [25, 30, 31]}),
        ({"k": "numberline", "from": 20, "to": 45, "step": 5, "labels": "all", "marks": [25, 30, 35, 40]}, {"k": "pvchart", "digits": 40}),
        ({"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}),
        ([{"k": "base10", "a": 65, "b": 40, "op": "-"}, {"k": "pvchart", "digits": 65}], {"k": "bundles", "tens": 6, "ones": 5}),
    ],
    "prereq": [
        ({"k": "datatable", "cols": ["Toys"], "rows": ["Ali", "Noor"], "data": [[4], [6]], "corner": "Name"}, {"k": "tally", "cats": ["Ali", "Noor"], "counts": [4, 6]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "marks": [3]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3.75, "object": "stick"}, {"k": "numberline", "from": 3, "to": 4, "step": 1, "labels": "all", "marks": [4]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 6, "object": "ribbon"}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["A pencil", "B crayon", "C eraser"], "data": [[""], [""], [""]], "corner": "Object"}),
        ({"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon", "eraser"], "data": [[6], [3], [2]], "corner": "Object"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [6, 3, 2]}),
        ({"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[9], [9], [10], [9]], "corner": "Name"}, {"k": "tally", "cats": ["9 inches", "10 inches"], "counts": [3, 1]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "ribbon"}, {"k": "datatable", "cols": ["Length (cm)"], "rows": ["A ribbon", "B stick", "C glue"], "data": [[""], [""], [""]], "corner": "Object"}),
        ({"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[5], [7], [4], [7]], "corner": "Name"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [5, 7, 4, 7]}),
        ({"k": "datatable", "cols": ["Length (in)"], "rows": ["Omar", "Sara", "Ali", "Noor"], "data": [[5], [7], [4], [7]], "corner": "Name"}, {"k": "tally", "cats": ["Omar", "Sara", "Ali", "Noor"], "counts": [5, 7, 4, 7]}),
        ({"k": "tally", "cats": ["4 in", "5 in", "6 in"], "counts": [1, 1, 3]}, {"k": "datatable", "cols": ["How many"], "rows": ["4", "5", "6"], "data": [["?"], ["?"], ["?"]], "corner": "Length (in)", "answers": [1, 1, 3]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 4, "object": "ribbon"}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["A straw", "B crayon"], "data": [[""], [""]], "corner": "Object"}),
        ({"k": "datatable", "cols": ["Length (cm)"], "rows": ["eraser", "glue", "ribbon"], "data": [[4], [8], [10]], "corner": "Object"}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [4, 8, 10]}),
        ({"k": "datatable", "cols": ["Length (in)"], "rows": ["brush", "marker", "straw"], "data": [[7], [5], [6]], "corner": "Object"}, {"k": "tally", "cats": ["brush", "marker", "straw"], "counts": [7, 5, 6]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4, "object": "ribbon"}, {"k": "datatable", "cols": ["Length (cm)"], "rows": ["A eraser", "B crayon", "C stick"], "data": [[""], [""], [""]], "corner": "Object"}),
        ({"k": "tally", "cats": ["3 in", "4 in", "5 in"], "counts": [3, 1, 1]}, {"k": "datatable", "cols": ["How many"], "rows": ["3", "4", "5"], "data": [["?"], ["?"], ["?"]], "corner": "Length (in)", "answers": [3, 1, 1]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": 6}, {"label": "Mariam", "value": 8}], "diff": "?", "unit": "inches", "answer": 2}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["Mariam", "Hamad"], "data": [[8], [6]], "corner": "Name"}),
        ({"k": "tally", "cats": ["23", "24", "25"], "counts": [1, 3, 1]}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["Yusuf", "Fatima", "Hamad", "Sara", "Ali"], "data": [[24], [25], [24], [24], [23]], "corner": "Name"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 4}, {"label": "pencil", "value": 7}], "diff": "?", "unit": "inches", "answer": 3}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon"], "data": [[7], [4]], "corner": "Object"}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 5, "object": "ribbon"}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["A pencil", "B crayon"], "data": [[""], [""]], "corner": "Object"}),
        ({"k": "datatable", "cols": ["Length (in)"], "rows": ["key", "spoon", "brush"], "data": [[3], [6], [7]], "corner": "Object"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [3, 6, 7]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['21 dirhams', '31 dirhams', '41 dirhams'], answer='31 dirhams', correct_when='Points to or taps 31 dirhams: 31 dirhams', tool={'k': 'coins', 'coins': [25, 5, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 20, 'to': 45, 'step': 5, 'labels': 'all', 'marks': [40]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 7 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'equalgroups', 'groups': 7, 'each': 5, 'total': '?', 'answer': 35}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 − 40 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'bundles', 'tens': 6, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many toys on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'datatable', 'cols': ['Toys'], 'rows': ['Ali', 'Noor'], 'data': [[4], [6]], 'corner': 'Name'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 inches (fingers or the 3 card): 3 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 3, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 3.75, 'object': 'stick'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='The pencil is about 6 inches. I write ___.', correct_when='Says it (or points while the adult says it): A pencil 6 · B crayon 3 · C eraser 2', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['A pencil', 'B crayon', 'C eraser'], 'data': [[''], [''], ['']], 'corner': 'Object'}),
        dict(mode='point', prompt='Point to the longest object in the table.', correct_when='Points to pencil (6 inches)', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['pencil', 'crayon', 'eraser'], 'data': [[6], [3], [2]], 'corner': 'Object'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 children (fingers or the 3 card): 3 children', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['Omar', 'Sara', 'Ali', 'Noor'], 'data': [[9], [9], [10], [9]], 'corner': 'Name'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me your answer.', frame='A ribbon ___.', correct_when='Says it (or points while the adult says it): A ribbon 8 · B stick 5 · C glue 7', tool={'k': 'datatable', 'cols': ['Length (cm)'], 'rows': ['A ribbon', 'B stick', 'C glue'], 'data': [[''], [''], ['']], 'corner': 'Object'}),
        dict(mode='point', prompt='Point to the name with the shortest pencil.', correct_when='Points to Ali (4 inches)', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['Omar', 'Sara', 'Ali', 'Noor'], 'data': [[5], [7], [4], [7]], 'corner': 'Name'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 pencils (fingers or the 2 card): 2 pencils', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['Omar', 'Sara', 'Ali', 'Noor'], 'data': [[5], [7], [4], [7]], 'corner': 'Name'}),
        dict(mode='say', prompt='Tell me your answer.', frame='4: ___.', correct_when='Says it (or points while the adult says it): 4: 1 · 5: 1 · 6: 3', tool={'k': 'datatable', 'cols': ['How many'], 'rows': ['4', '5', '6'], 'data': [[''], [''], ['']], 'corner': 'Length (in)'}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me your answer.', frame='A straw ___.', correct_when='Says it (or points while the adult says it): A straw 4 · B crayon 3', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['A straw', 'B crayon'], 'data': [[''], ['']], 'corner': 'Object'}),
        dict(mode='point', prompt='Point to the longest object in the table.', correct_when='Points to ribbon (10 cm)', tool={'k': 'datatable', 'cols': ['Length (cm)'], 'rows': ['eraser', 'glue', 'ribbon'], 'data': [[4], [8], [10]], 'corner': 'Object'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['brush', 'marker', 'straw'], 'data': [[7], [5], [6]], 'corner': 'Object'}),
        dict(mode='say', prompt='Tell me your answer.', frame='A ___.', correct_when='Says it (or points while the adult says it): A 4 · B 7 · C 9', tool={'k': 'datatable', 'cols': ['Length (cm)'], 'rows': ['A eraser', 'B crayon', 'C stick'], 'data': [[''], [''], ['']], 'corner': 'Object'}),
        dict(mode='say', prompt='Tell me your answer.', frame='3: ___.', correct_when='Says it (or points while the adult says it): 3: 3 · 4: 1 · 5: 1', tool={'k': 'datatable', 'cols': ['How many'], 'rows': ['3', '4', '5'], 'data': [[''], [''], ['']], 'corner': 'Length (in)'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 inches (fingers or the 2 card): 2 inches (8 − 6)', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['Mariam', 'Hamad'], 'data': [[8], [6]], 'corner': 'Name'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 inches (the number cards): 24 inches (3 children)', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['Yusuf', 'Fatima', 'Hamad', 'Sara', 'Ali'], 'data': [[24], [25], [24], [24], [23]], 'corner': 'Name'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 inches (fingers or the 3 card): 3 inches (7 − 4)', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['pencil', 'crayon'], 'data': [[7], [4]], 'corner': 'Object'}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer.', frame='A pencil ___.', correct_when='Says it (or points while the adult says it): A pencil 5 · B crayon 4', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['A pencil', 'B crayon'], 'data': [[''], ['']], 'corner': 'Object'}),
        dict(mode='point', prompt='Point to the shortest object in the table.', correct_when='Points to key (3 inches)', tool={'k': 'datatable', 'cols': ['Length (in)'], 'rows': ['key', 'spoon', 'brush'], 'data': [[3], [6], [7]], 'corner': 'Object'}),
    ],
})
