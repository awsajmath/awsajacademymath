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
        dict(q=f'<p class="big">4 × 7 = {SBOX}</p>', a="28", slide="4 × 7 = ___", strand="Multiply", when="last month", calc=True),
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
