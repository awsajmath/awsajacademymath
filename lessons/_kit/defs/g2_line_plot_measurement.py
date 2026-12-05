"""G2 · Show measurement data on a line plot. Custom CCSS lesson #18 (2.MD.D.9).
No White Rose step. Sources: the CCSS standard (show the measurements by making a line plot, where the horizontal scale
is marked off in whole-number units), its EE M.EE.2.MD.9 ("Create physical bar graphs from sorted objects (e.g., line up
different colored toy cars)."), MW4K "Data & Graphs · 19 Make a Line Plot Easy", "Data & Graphs · 06 Make a Line Plot
Moderate" and "Data & Graphs · 21 Make and Interpret Easy" (ideas only, all redrawn). Pictures: line plots with whole
number scales, X marks stacked over each length, empty line plots to fill."""
from lessons import BOX, SBOX, _gd, coins_svg
from defs._cc_b2 import (line_plot, table, nl_arrow, frame, vis, finish, sheet_guide, warm_guide)

LP = lambda a, b, xs=(): {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": list(xs)}
TW = (150, 150)

L = dict(
    id="G2_Show_measurement_data_on_a_line_plot", warm_h=30, check_h=46,
    tools=["numberline", "grid", "counters", "cube"],
    grade="Grade 2",
    title="Show measurement data on a line plot",
    ican="I can show lengths on a line plot and read the line plot.",
    ccss="2.MD.D.9",
    wrm="Custom CCSS lesson · #18",
    student_intro="In this lesson we will show lengths on a line plot. We will read the line plot.",
    warm4=[
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 5], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="40 dirhams", slide="Count the money: 25 dh, 10 dh, 5 dh. ___ dirhams", strand="Money", when="last term"),
        dict(q=f'Complete.<p class="big">10 more than 56</p><p class="frame">is {BOX}</p>', a="66", slide="10 more than 56 is ___", strand="Place value", when="last term"),
        dict(q=f'<p class="big">2 × 9 = {SBOX}</p>', a="18", slide="2 × 9 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'<p class="big">63 + 29 = {SBOX}</p>', a="92", slide="63 + 29 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'How long is the pencil?<div class="vis">{table(["Object", "Length (in)"], [["pencil", 6], ["crayon", 3]], w=(100, 140))}</div><p class="big">{SBOX} in</p>', a="6 inches", slide="Read the table. How long is the pencil?"),
        dict(q=f'Write the number at the arrow.<div class="vis">{nl_arrow(2, 7, 1, 5, unit=44)}</div><p class="big">{SBOX}</p>', a="5", slide="Which number is the arrow at?"),
        dict(q=f'Count the 4s.<p class="big">4, 6, 4, 5, 4</p><p class="big">{SBOX}</p>', a="3", slide="How many 4s? 4, 6, 4, 5, 4"),
    ],
    intro=dict(
        vocab=[("line plot", "a number line with an X for each object"), ("data", "the numbers we collect"), ("most", "the number with the most Xs")],
        svg=line_plot(3, 7, [4, 5, 5, 6]),
        rule="Find the length on the line. Draw one X above it for each object. Stack the Xs.",
        stem="___ objects are ___ inches long.",
    ),
    ido=[
        dict(wide=True, prompt="Pencil lengths. Count the pencils that are 6 inches long.", svg=line_plot(3, 8, [4, 5, 5, 6, 6, 6, 7]),
             work=frame(f'{BOX} pencils'), a="3 pencils"),
        dict(prompt="The crayons are 3, 4, 4, 5, 4 inches long. Draw an X for each crayon.",
             svg=line_plot(2, 6, blank=True), work="", a="3: 1 X · 4: 3 Xs · 5: 1 X"),
        dict(wide=True, prompt="Ribbon lengths. Find the length with the most Xs.", svg=line_plot(5, 10, [6, 7, 7, 8, 8, 8, 8, 9]),
             work=frame(f'{BOX} inches'), a="8 inches (4 ribbons)"),
    ],
    wedo=[
        dict(prompt="The straws are 5, 6, 6, 7, 6 inches long. Draw an X for each straw.",
             svg=line_plot(4, 8, blank=True), work="", a="5: 1 X · 6: 3 Xs · 7: 1 X"),
        dict(wide=True, prompt="Ribbon lengths. Count the ribbons that are 5 inches long.", svg=line_plot(2, 7, [3, 4, 4, 4, 5, 5, 6]),
             work=frame(f'{BOX} ribbons'), a="2 ribbons"),
        dict(wide=True, prompt="Leaf lengths. Count all the leaves.", svg=line_plot(1, 5, [1, 2, 2, 3, 3, 3, 4]),
             work=frame(f'{BOX} leaves'), a="7 leaves"),
        dict(prompt="Draw an X for each pencil in the table.", svg=table(["Name", "Length (in)"], [["Omar", 6], ["Sara", 8], ["Ali", 6]], w=TW),
             work=vis(line_plot(5, 9, blank=True)), a="6: 2 Xs · 8: 1 X"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Count the crayons that are 5 inches long.", svg=line_plot(3, 7, [4, 4, 5, 5, 5, 6]),
             work=frame(f'{BOX} crayons'), a="3 crayons"),
        dict(stars=1, prompt="The erasers are 2, 3, 3, 4 inches long. Draw an X for each eraser.",
             svg=line_plot(1, 5, blank=True), work="", a="2: 1 X · 3: 2 Xs · 4: 1 X"),
        dict(wide=True, stars=1, prompt="Count the sticks that are 6 inches long.", svg=line_plot(4, 8, [5, 6, 6, 7]),
             work=frame(f'{BOX} sticks'), a="2 sticks"),
        dict(stars=2, prompt="The markers are 6, 8, 7, 8, 8, 6 inches long. Draw an X for each marker.",
             svg=line_plot(5, 9, blank=True), work="", a="6: 2 Xs · 7: 1 X · 8: 3 Xs"),
        dict(wide=True, stars=2, prompt="Find the length with the most Xs.", svg=line_plot(2, 6, [3, 3, 4, 4, 4, 4, 5]),
             work=frame(f'{BOX} inches'), a="4 inches"),
        dict(stars=2, prompt="Draw an X for each pencil in the table.", svg=table(["Name", "Length (in)"], [["Noor", 5], ["Yusuf", 7], ["Fatima", 5], ["Hamad", 6]], w=TW),
             work=vis(line_plot(4, 8, blank=True)), a="5: 2 Xs · 6: 1 X · 7: 1 X"),
        dict(wide=True, stars=3, prompt="Find how many more pencils are 7 inches than 5 inches.", svg=line_plot(4, 8, [5, 6, 7, 7, 7, 8]),
             work=frame(f'{BOX} more'), a="2 more (3 − 1)"),
        dict(wide=True, stars=3, prompt="Count the objects that are longer than 5 inches.", svg=line_plot(3, 8, [4, 5, 5, 6, 7, 7, 8]),
             work=frame(f'{BOX} objects'), a="4 objects (6, 7, 7, 8)"),
    ],
    exit=[
        dict(wide=True, prompt="The brushes are 3, 5, 4, 5, 5 inches long. Draw an X for each brush.",
             work=vis(line_plot(2, 6, blank=True)), a="3: 1 X · 4: 1 X · 5: 3 Xs"),
        dict(wide=True, prompt="Count the spoons that are 7 inches long.",
             work=vis(line_plot(5, 9, [6, 7, 7, 8])) + frame(f'{BOX} spoons'), a="2 spoons"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.D.9"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A line plot shows each length as one X above its number; stack the Xs and count them: “___ objects are ___ inches long.”</p>
<div class="dnm"><b>Do not miss:</b> one X for each object, never one X for each number; Xs stack straight up; the scale is whole inches in order.</div>
<h4>Key model</h4><p>A line plot with a whole-number scale and the label Length (inches).</p>
<h4>Avoid</h4><p>Gaps in the scale. Xs of different sizes. Starting the scale at the first data value with no space.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: money, 10 more, multiply, add 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a length in a table.</li><li>Read a number line.</li><li>Count how many of one number in a list.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count the 4s in a list, practice crossing out as you count first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line plot</b> = a number line with an X for each object</li><li><b>data</b> = the numbers we collect</li><li><b>most</b> = the number with the most Xs</li></ul>
<h4>Teacher words</h4><ul><li>“One object, one X.”</li><li>“Find 6 on the line. Count the Xs above it.”</li></ul>
<h4>Routine</h4><p>Read the length, cross it out, find it on the line, draw one X, stack. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read a line plot: count the Xs above 6.</li><li>Make a line plot from a list.</li><li>Find the length with the most Xs.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes the number, not the count</b>: “How many Xs, not which number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads a length and crosses it out, B draws the X.</p>
<h4>Watch for</h4><ul><li><b>One X for each number on the line</b>: “Only the lengths in the list get an X.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters to place before drawing Xs.</p>
<h4>Skip if overloaded</h4><p>Protect: draw Xs from a list and count the Xs above one number. Leave the ★★★ compare problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3: 1 X, 4: 1 X, 5: 3 Xs. Shows: makes a line plot.</li><li>2 spoons. Shows: reads a line plot.</li></ul>
<h4>Show call</h4><p>Show a line plot with one X too many. “Check it against the list. What is wrong?”</p>""",
    "Sheet": sheet_guide("“___ objects are ___ inches long.” “The most Xs are at ___.”", "Counters, sticky notes, a floor number line, rulers."),
}
L["warm_guide"] = warm_guide(["money", "10 more", "multiply", "add 2-digit numbers"], "Give play dirham coins for box 1, a hundred square for box 2 and base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will show lengths on a line plot.",
    point="One object, one X, stacked above its length.",
    ell="Pre-teach line plot, data, most. Draw a big floor line plot. Frame: “___ objects are ___ inches long.”",
    student="“One object, one X.” Choral, partner, alone.",
    tier2="EE access (M.EE.2.MD.9): stand real pencils or sticky notes in columns above a floor number line before drawing Xs.",
    watch="Students who put Xs side by side. Response: “Stack the Xs straight up.”")

D = lambda a, b, xs: dict(LP(a, b, xs))
finish(L, {
    "prereq": [
        dict(intro="We read a length in a table.", point="Find the row, read across: each row is one object and its length.",
             steps=["Find pencil.", "Read across.", "Write 6."],
             ell="Frame: “The pencil is ___ inches.”", tier2="A paper strip under the row.",
             watch="Writing 3 (the crayon). Response: “Point to pencil first.”",
             stuck="Gate: practice reading one row with a paper strip."),
        dict(intro="We read a number line.", point="Count on from 2 to the arrow.",
             steps=["Read 2, 3, 4.", "The arrow is at the next mark.", "Write 5."],
             ell="Frame: “The arrow is at ___.”", tier2="Touch each mark and count on.",
             watch="Writing 4. Response: “Count each mark to the arrow.”", tools=[LP(2, 7, [5])]),
        dict(intro="We count the 4s in a list.", point="Cross out each 4 as you count.",
             steps=["Touch each number.", "Count only the 4s.", "Write 3."],
             ell="Frame: “There are ___ fours.”", tier2="Put a counter on each 4.",
             watch="Writing 5 (all the numbers). Response: “Count only the 4s.”"),
    ],
    "ido": [
        dict(intro="We read a line plot of pencil lengths.", point="Each X is one pencil, so the Xs above 6 tell how many pencils are 6 inches: 3.",
             steps=["Find 6 on the line.", "Count the Xs above it: 3.", "Write 3 pencils."],
             say="“Each X is one pencil.”", student="“3 pencils are 6 inches long.”",
             ell="Point to one X: “one pencil”. Frame: “___ pencils are ___ inches long.”", tier2="Cover the other columns.",
             watch="Writing 6 (the length). Response: “How many pencils? Count the Xs.”", tools=[D(3, 8, [6])]),
        dict(intro="We make a line plot from a list.", point="One X for each crayon, stacked, so the height of a stack shows how many: 4 has 3 Xs.",
             steps=["Read 3. Cross it out.", "Draw an X above 3.", "Do 4, 4, 5, 4.", "Count: 5 Xs for 5 crayons."],
             say="“Read, cross out, draw an X.”", student="“3 inches: 1 X. 4 inches: 3 Xs. 5 inches: 1 X.”",
             ell="Frame: “I draw an X above ___.”", tier2="Place counters first, then draw.",
             watch="Drawing one X above 4 for all the 4s. Response: “Each crayon gets its own X.”", tools=[D(2, 6, [3, 4, 5])]),
        dict(intro="We find the length with the most Xs.", point="Each X is one ribbon, so the tallest stack is the length most ribbons have: 8 inches.",
             steps=["Look for the tallest stack.", "Read its number: 8.", "Write 8 inches."],
             say="“Where is the tallest stack?”", student="“8 inches has the most Xs.”",
             ell="Gesture “tall”. Frame: “___ inches has the most Xs.”", tier2="Count each stack and write the count under it.",
             watch="Writing 4 (the count). Response: “Which length? Read the number under the stack.”", tools=[D(5, 10, [8])]),
    ],
    "wedo": [
        dict(intro="We make a line plot of straw lengths.", point="5 numbers, so 5 Xs: 5: 1, 6: 3, 7: 1. Three straws are 6 inches, so 3 Xs stack above 6.",
             steps=["Read a length. Cross it out.", "Draw an X above it.", "Count: 5 Xs."],
             ell="Partners: A reads, B draws.", tier2="Counters first.",
             watch="Xs side by side. Response: “Stack them straight up.”", tools=[D(4, 8, [5, 6, 7])]),
        dict(intro="We count the ribbons that are 5 inches.", point="One X is one ribbon: 2 Xs above 5 means 2 ribbons are 5 inches.",
             steps=["Find 5.", "Count the Xs: 2."],
             ell="Frame: “___ ribbons are 5 inches long.”", tier2="Cover the other stacks.",
             watch="Counting the Xs above 4. Response: “Find 5 first.”", tools=[D(2, 7, [5])]),
        dict(intro="We count all the leaves.", point="Every X is one leaf, so all the Xs together are all the leaves: 7.",
             steps=["Count each stack: 1, 2, 3, 1.", "Add: 7."],
             ell="Frame: “There are ___ leaves in all.”", tier2="Touch and count each X once.",
             watch="Writing 4 (the stacks). Response: “Each X is one leaf.”"),
        dict(intro="We draw Xs from a table.", point="One X for each child in the table: 3 rows, 3 Xs. Two pencils are 6 inches, so 2 Xs above 6.",
             steps=["Read Omar: 6. Draw an X.", "Read Sara: 8. Draw an X.", "Read Ali: 6. Draw an X."],
             ell="Frame: “___ is ___ inches. I draw an X above ___.”", tier2="Tick each row after drawing.",
             watch="Drawing an X above 7 too. Response: “Only lengths in the table.”", tools=[D(5, 9, [6, 8])]),
    ],
    "youdo": [
        dict(intro="Count the crayons that are 5 inches.", point="Each X is one crayon: 3 Xs above 5 means 3 crayons are 5 inches.",
             steps=["1. Find 5.", "2. Count the Xs.", "3. Write the number."],
             tell="“Each X is one crayon.”", ell="Frame: “___ crayons are 5 inches long.”",
             tier2="Cover the other stacks.", watch="Writing 5. Response: “How many Xs?”", tools=[D(3, 7, [5])]),
        dict(intro="Draw an X for each eraser.", point="4 erasers, 4 Xs: 2: 1, 3: 2, 4: 1. The two 3s stack.",
             steps=["1. Read a length.", "2. Cross it out.", "3. Draw an X above it."],
             tell="“4 erasers, so 4 Xs.”", ell="Frame: “I draw an X above ___.”",
             tier2="Counters first.", watch="One X for both 3s. Response: “Each eraser gets an X.”", tools=[D(1, 5, [2, 3, 4])]),
        dict(intro="Count the sticks that are 6 inches.", point="Each X is one stick: 2 Xs above 6 means 2 sticks are 6 inches.",
             steps=["1. Find 6.", "2. Count the Xs.", "3. Write the number."],
             tell="“Find the number first.”", ell="Frame: “___ sticks are 6 inches long.”",
             tier2="Cover the other stacks.", watch="Writing 6. Response: “Count the Xs.”", tools=[D(4, 8, [6])]),
        dict(intro="Draw an X for each marker.", point="6 markers, 6 Xs: 6: 2, 7: 1, 8: 3. The same length stacks up.",
             steps=["1. Read a length.", "2. Cross it out.", "3. Draw an X.", "4. Count: 6 Xs."],
             tell="“6 markers, so 6 Xs.”", ell="Frame: “I draw an X above ___.”",
             tier2="Counters first.", watch="Missing a length. Response: “Cross out each one as you draw.”", tools=[D(5, 9, [6, 7, 8])]),
        dict(intro="Find the length with the most Xs.", point="The tallest stack has the most objects: 4 inches has 4 Xs.",
             steps=["1. Find the tallest stack.", "2. Read its number."],
             tell="“Write the length, not the count.”", ell="Frame: “___ inches has the most Xs.”",
             tier2="Write the count under each stack.", watch="Writing 4 Xs as “4 objects”. Response: “Which length?”", tools=[D(2, 6, [4])]),
        dict(intro="Draw an X for each pencil in the table.", point="4 rows in the table, 4 Xs: 5: 2, 6: 1, 7: 1.",
             steps=["1. Read a row.", "2. Draw an X above that length.", "3. Tick the row."],
             tell="“4 children, so 4 Xs.”", ell="Frame: “___ is ___ inches.”",
             tier2="Tick each row.", watch="Skipping Fatima. Response: “Tick each row after the X.”", tools=[D(4, 8, [5, 6, 7])]),
        dict(intro="Compare two stacks.", point="Each X is one pencil. 7 has 3, 5 has 1. The difference is 3 − 1 = 2 more.",
             steps=["1. Count above 7: 3.", "2. Count above 5: 1.", "3. Subtract: 3 − 1."],
             tell="“How many more means the difference.”", ell="Frame: “___ more pencils are 7 inches.”",
             tier2="Line up counters for each stack.", watch="Writing 3. Response: “More than the 5s: subtract.”",
             reveals="Compares data on a line plot."),
        dict(intro="Count the objects longer than 5 inches.", point="Count the Xs above 6, 7 and 8: 4.",
             steps=["1. Find 5.", "2. Look to the right of 5.", "3. Count those Xs."],
             tell="“Longer than 5: do not count 5.”", ell="Frame: “___ objects are longer than 5 inches.”",
             tier2="Cover 3, 4 and 5 with paper.", watch="Counting the 5s too (6). Response: “Longer than 5 starts at 6.”",
             reveals="Reads a line plot with “longer than”."),
    ],
    "exit": [
        dict(intro="Draw an X for each brush.", point="5 brushes, 5 Xs: 3: 1, 4: 1, 5: 3.",
             ell="Read the list aloud.", tier2="Allow counters first.",
             watch="One X for all the 5s. Response: “Each brush gets an X.”", reveals="Makes a line plot.", tools=[D(2, 6, [3, 4, 5])]),
        dict(intro="Count the spoons that are 7 inches.", point="Each X is one spoon: 2 Xs above 7 means 2 spoons are 7 inches.",
             ell="Frame: “___ spoons are 7 inches long.”", tier2="Cover the other stacks.",
             watch="Writing 7. Response: “Count the Xs.”", reveals="Reads a line plot.", tools=[D(5, 9, [7])]),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, ARR, BUN, TABLE, LPLOT, MONEY, COL, HUND, RUL


def _count(a, b, data, v, what):
    n = data.count(v)
    return S([f"Make the line plot on the floor: a paper strip from {a} to {b}.", f"Put a cube on the strip for each X.", f"Count the cubes above {v}: {n} {what}."],
             [f"Find {v} on the line. Touch each X above it.", f"Count: {n}."], f"“Each X is one {what[:-1] if what.endswith('s') else what}.”", [LPLOT(a, b, data)])


def _draw(a, b, data, what):
    counts = ", ".join(f"{v}: {data.count(v)}" for v in sorted(set(data)))
    return S([f"Write each length on a sticky note: {', '.join(map(str, data))}.", f"Put each note above its number on a floor line from {a} to {b}.",
              f"Stack notes on the same number. {counts}."],
             [f"Cross off each length in the list as you draw its X.", "Stack the Xs, one above the other."], "“One X for each object. Cross off as you go.”",
             [LPLOT(a, b, data), NL(a, b, 1, marks=sorted(set(data)))])


def _most(a, b, data, unit="inches"):
    m = max(set(data), key=data.count)
    return S([f"Put a cube for each X on a floor line from {a} to {b}.", f"Find the tallest stack: {m}."], ["Count the Xs above each number.", f"The tallest column is {m}."],
             "“The most Xs is the tallest stack.”", [LPLOT(a, b, data)])


sup(L, {
    "prereq": [
        S(["Find the pencil row in the table.", "Read across: 6 inches."], ["Point to pencil. Slide your finger right: 6."], "“Find the row. Read across.”",
          [TABLE(["Length (in)"], ["pencil", "crayon"], [[6], [3]], corner="Object"), RUL(6, unit="in", length=8, obj="pencil")]),
        S(["Put a counter on 2. Hop along the marks: 3, 4, 5."], ["Draw 2 to 7. Write the number at each mark."], "“Count on from the first number.”", [NL(2, 7, 1, marks=[5])]),
        S(["Write the 5 numbers on cards: 4, 6, 4, 5, 4.", "Pick out the 4s: 3 cards."], ["Tick each 4 in the list. Count the ticks: 3."], "“Touch each 4 and count.”",
          [LPLOT(3, 7, [4, 6, 4, 5, 4])]),
    ],
    "ido": [_count(3, 8, [4, 5, 5, 6, 6, 6, 7], 6, "pencils"), _draw(2, 6, [3, 4, 4, 5, 4], "crayons"), _most(5, 10, [6, 7, 7, 8, 8, 8, 8, 9])],
    "wedo": [_draw(4, 8, [5, 6, 6, 7, 6], "straws"), _count(2, 7, [3, 4, 4, 4, 5, 5, 6], 5, "ribbons"),
             S(["Put a cube for each X on a floor line from 1 to 5.", "Count all the cubes: 7."], ["Touch every X once and count: 7."], "“Each X is 1 leaf. Count them all.”",
               [LPLOT(1, 5, [1, 2, 2, 3, 3, 3, 4])]),
             _draw(5, 9, [6, 8, 6], "pencils")],
    "youdo": [_count(3, 7, [4, 4, 5, 5, 5, 6], 5, "crayons"), _draw(1, 5, [2, 3, 3, 4], "erasers"), _count(4, 8, [5, 6, 6, 7], 6, "sticks"),
              _draw(5, 9, [6, 8, 7, 8, 8, 6], "markers"), _most(2, 6, [3, 3, 4, 4, 4, 4, 5]), _draw(4, 8, [5, 7, 5, 6], "pencils"),
              S(["Put a cube for each X on a floor line.", "Count the cubes on 7: 3. On 5: 1.", "Line up the 2 stacks: 2 more on 7."],
                ["Count the Xs above 7 and above 5.", "3 − 1 = 2."], "“How many more: find the difference.”", [LPLOT(4, 8, [5, 6, 7, 7, 7, 8])]),
              S(["Put a cube for each X on a floor line from 3 to 8.", "Cover 5 and the numbers before it.", "Count the cubes you can see: 4."],
                ["Draw a box round the Xs after 5. Count them: 6, 7, 7, 8."], "“Longer than 5: only the numbers after 5.”", [LPLOT(3, 8, [4, 5, 5, 6, 7, 7, 8])])],
    "exit": [_draw(2, 6, [3, 5, 4, 5, 5], "brushes"), _count(5, 9, [6, 7, 7, 8], 7, "spoons")],
})

warm(L, [
    W("In this box we count the money.", ["Start with 25.", "Count on: 35, 40.", "Write 40 dirhams."], "Count the biggest coins first, then count on.",
      "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.", "Writing 3 (coins). Response: “Read the value on each coin.”",
      [MONEY(coins=[25, 10, 5])],
      S(["Lay out 25, 10 and 5 dh.", "Count on: 25, 35, 40."], ["Draw the coins. Jump on a number line: 25, 35, 40."], "“Big coins first. Count on.”",
        [MONEY(coins=[25, 10, 5]), NL(0, 40, 5, marks=[25, 35, 40])])),
    W("In this box we find 10 more than 56.", ["56 is 5 tens and 6 ones.", "Add 1 ten: 6 tens.", "The ones stay 6: 66."], "10 more changes only the tens digit.",
      "Frame: “10 more than 56 is ___.”", "Build 56 with base 10. Add 1 rod.", "Writing 57 (1 more). Response: “10 more is 1 more ten.”", [BUN(56), HUND([56, 66])],
      S(["Build 56. Add 1 rod. Count: 66."], ["Find 56 on a 100 square. Jump down 1 row: 66."], "“1 more ten. The ones stay.”", [BUN(66), HUND([56, 66])])),
    W("In this box we find 2 × 9.", ["2 groups of 9.", "9 + 9.", "Write 18."], "2 × 9 is double 9.", "Frame: “Double 9 is ___.”", "Show 9 cubes twice.",
      "Writing 11 (2 + 9). Response: “2 groups of 9: double 9.”", [EQ(2, 9), ARR(2, 9)],
      S(["Make 2 towers of 9 cubes. Count all: 18."], ["Draw 2 rows of 9 dots."], "“9 and 9 is 18.”", [EQ(2, 9), ARR(2, 9)])),
    W("In this box we add 63 and 29.", ["Ones: 3 + 9 = 12.", "Exchange 10 ones for 1 ten. Write 2.", "Tens: 6 + 2 + 1 = 9. Write 92."],
      "12 ones is 1 ten and 2 ones, so the tens get 1 more.", "Frame: “12 ones is 1 ten and 2 ones.”", "Build both numbers with base 10.",
      "Writing 812 or 82. Response: “12 ones: exchange 10 for 1 ten.”", [COL("+", 63, 29)],
      S(["Build 63 and 29. Put the ones together: 12. Swap 10 for 1 rod.", "Count: 9 tens and 2 ones."], ["Draw sticks and dots. Circle 10 dots: 1 new ten. 92."],
        "“10 ones make 1 ten.”", [BUN(92), COL("+", 63, 29)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The line plot first, then the ruler (the measurements), then the scale as a number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "marks": [25, 35, 40]}, {"k": "pvchart", "digits": 25}],
        [{"k": "bundles", "tens": 5, "ones": 6}, {"k": "hundred", "shade": [56, 66]}, {"k": "base10", "a": 56, "op": "show"}],
        [{"k": "equalgroups", "groups": 2, "each": 9, "total": "?", "answer": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "numberline", "from": 0, "to": 18, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"]]}],
        [{"k": "column", "op": "+", "a": 63, "b": 29}, {"k": "bundles", "tens": 9, "ones": 2}, {"k": "base10", "a": 63, "b": 29, "op": "+"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "in", "length": 8, "start": 0, "end": 6, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 in"]]}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon"], "data": [[6], [3]], "corner": "Object"}],
        [{"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "marks": [5]}, {"k": "hundred", "shade": [5]}],
        [{"k": "lineplot", "from": 3, "to": 7, "den": 1, "data": [4, 6, 4, 5, 4]}, {"k": "tally", "cats": ["4", "5", "6"], "counts": [3, 1, 1]}],
    ],
    "ido": [
        [{"k": "lineplot", "from": 3, "to": 8, "den": 1, "data": [4, 5, 5, 6, 6, 6, 7]}, {"k": "numberline", "from": 3, "to": 8, "step": 1, "labels": "all", "marks": [6]}],
        [{"k": "lineplot", "from": 2, "to": 6, "den": 1, "data": [3, 4, 4, 5, 4]}, {"k": "numberline", "from": 2, "to": 6, "step": 1, "labels": "all", "marks": [3, 4, 5]}],
        [{"k": "lineplot", "from": 5, "to": 10, "den": 1, "data": [6, 7, 7, 8, 8, 8, 8, 9]}, {"k": "numberline", "from": 5, "to": 10, "step": 1, "labels": "all", "marks": [8]}],
    ],
    "wedo": [
        [{"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 6, 7, 6]}, {"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all", "marks": [5, 6, 7]}],
        [{"k": "lineplot", "from": 2, "to": 7, "den": 1, "data": [3, 4, 4, 4, 5, 5, 6]}, {"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "lineplot", "from": 1, "to": 5, "den": 1, "data": [1, 2, 2, 3, 3, 3, 4]}, {"k": "tally", "cats": ["1", "2", "3", "4"], "counts": [1, 2, 3, 1]}],
        [{"k": "lineplot", "from": 5, "to": 9, "den": 1, "data": [6, 8, 6]}, {"k": "numberline", "from": 5, "to": 9, "step": 1, "labels": "all", "marks": [6, 8]}],
    ],
    "youdo": [
        [{"k": "lineplot", "from": 3, "to": 7, "den": 1, "data": [4, 4, 5, 5, 5, 6]}, {"k": "numberline", "from": 3, "to": 7, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "lineplot", "from": 1, "to": 5, "den": 1, "data": [2, 3, 3, 4]}, {"k": "numberline", "from": 1, "to": 5, "step": 1, "labels": "all", "marks": [2, 3, 4]}],
        [{"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 6, 7]}, {"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all", "marks": [6]}],
        [{"k": "lineplot", "from": 5, "to": 9, "den": 1, "data": [6, 8, 7, 8, 8, 6]}, {"k": "numberline", "from": 5, "to": 9, "step": 1, "labels": "all", "marks": [6, 7, 8]}],
        [{"k": "lineplot", "from": 2, "to": 6, "den": 1, "data": [3, 3, 4, 4, 4, 4, 5]}, {"k": "numberline", "from": 2, "to": 6, "step": 1, "labels": "all", "marks": [4]}],
        [{"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 7, 5, 6]}, {"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all", "marks": [5, 6, 7]}],
        [{"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 7, 7, 7, 8]}, {"k": "tally", "cats": ["5", "6", "7", "8"], "counts": [1, 1, 3, 1]}],
        [{"k": "lineplot", "from": 3, "to": 8, "den": 1, "data": [4, 5, 5, 6, 7, 7, 8]}, {"k": "tally", "cats": ["4", "5", "6", "7", "8"], "counts": [1, 2, 1, 2, 1]}],
    ],
    "exit": [
        [{"k": "lineplot", "from": 2, "to": 6, "den": 1, "data": [3, 5, 4, 5, 5]}, {"k": "numberline", "from": 2, "to": 6, "step": 1, "labels": "all", "marks": [3, 4, 5]}],
        [{"k": "lineplot", "from": 5, "to": 9, "den": 1, "data": [6, 7, 7, 8]}, {"k": "numberline", "from": 5, "to": 9, "step": 1, "labels": "all", "marks": [7]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "marks": [25, 35, 40]}),
        ([{"k": "base10", "a": 56, "op": "show"}, {"k": "bundles", "tens": 5, "ones": 6}], {"k": "numberline", "from": 50, "to": 70, "step": 1, "labels": [56, 66], "jumps": [[56, 66, "+10"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": "?", "answer": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}),
        ([{"k": "base10", "a": 63, "b": 29, "op": "+"}, {"k": "pvchart", "digits": 63}], {"k": "bundles", "tens": 9, "ones": 2}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "in", "length": 8, "start": 0, "end": 6, "object": "pencil"}, {"k": "datatable", "cols": ["Length (in)"], "rows": ["pencil", "crayon"], "data": [[6], [3]], "corner": "Object"}),
        ({"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "marks": [5]}, {"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "lineplot", "from": 3, "to": 7, "den": 1, "data": [4, 6, 4, 5, 4]}, {"k": "lineplot", "from": 3, "to": 7, "den": 1, "data": [4, 6, 4, 5, 4]}),
    ],
    "ido": [
        ({"k": "lineplot", "from": 3, "to": 8, "den": 1, "data": [4, 5, 5, 6, 6, 6, 7]}, {"k": "numberline", "from": 3, "to": 8, "step": 1, "labels": "all", "marks": [6]}),
        ({"k": "numberline", "from": 2, "to": 6, "step": 1, "labels": "all", "marks": [3, 4, 5]}, {"k": "lineplot", "from": 2, "to": 6, "den": 1, "data": [3, 4, 4, 5, 4]}),
        ({"k": "numberline", "from": 5, "to": 10, "step": 1, "labels": "all", "marks": [8]}, {"k": "lineplot", "from": 5, "to": 10, "den": 1, "data": [6, 7, 7, 8, 8, 8, 8, 9]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all", "marks": [5, 6, 7]}, {"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 6, 7, 6]}),
        ({"k": "lineplot", "from": 2, "to": 7, "den": 1, "data": [3, 4, 4, 4, 5, 5, 6]}, {"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "lineplot", "from": 1, "to": 5, "den": 1, "data": [1, 2, 2, 3, 3, 3, 4]}, {"k": "lineplot", "from": 1, "to": 5, "den": 1, "data": [1, 2, 2, 3, 3, 3, 4]}),
        ({"k": "numberline", "from": 5, "to": 9, "step": 1, "labels": "all", "marks": [6, 8]}, {"k": "lineplot", "from": 5, "to": 9, "den": 1, "data": [6, 8, 6]}),
    ],
    "youdo": [
        ({"k": "lineplot", "from": 3, "to": 7, "den": 1, "data": [4, 4, 5, 5, 5, 6]}, {"k": "numberline", "from": 3, "to": 7, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "numberline", "from": 1, "to": 5, "step": 1, "labels": "all", "marks": [2, 3, 4]}, {"k": "lineplot", "from": 1, "to": 5, "den": 1, "data": [2, 3, 3, 4]}),
        ({"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 6, 7]}, {"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all", "marks": [6]}),
        ({"k": "numberline", "from": 5, "to": 9, "step": 1, "labels": "all", "marks": [6, 7, 8]}, {"k": "lineplot", "from": 5, "to": 9, "den": 1, "data": [6, 8, 7, 8, 8, 6]}),
        ({"k": "numberline", "from": 2, "to": 6, "step": 1, "labels": "all", "marks": [4]}, {"k": "lineplot", "from": 2, "to": 6, "den": 1, "data": [3, 3, 4, 4, 4, 4, 5]}),
        ({"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all", "marks": [5, 6, 7]}, {"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 7, 5, 6]}),
        ({"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 7, 7, 7, 8]}, {"k": "lineplot", "from": 4, "to": 8, "den": 1, "data": [5, 6, 7, 7, 7, 8]}),
        ({"k": "lineplot", "from": 3, "to": 8, "den": 1, "data": [4, 5, 5, 6, 7, 7, 8]}, {"k": "lineplot", "from": 3, "to": 8, "den": 1, "data": [4, 5, 5, 6, 7, 7, 8]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 2, "to": 6, "step": 1, "labels": "all", "marks": [3, 4, 5]}, {"k": "lineplot", "from": 2, "to": 6, "den": 1, "data": [3, 5, 4, 5, 5]}),
        ({"k": "lineplot", "from": 5, "to": 9, "den": 1, "data": [6, 7, 7, 8]}, {"k": "numberline", "from": 5, "to": 9, "step": 1, "labels": "all", "marks": [7]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['30 dirhams', '40 dirhams', '50 dirhams'], answer='40 dirhams', correct_when='Points to or taps 40 dirhams: 40 dirhams', tool={'k': 'coins', 'coins': [25, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[65, 66, 67], answer=66, correct_when='Shows 66 (the number cards): 66', tool={'k': 'bundles', 'tens': 5, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 9 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'equalgroups', 'groups': 2, 'each': 9, 'total': '?', 'answer': 18}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 + 29 with your number cards.', choices=[91, 92, 93], answer=92, correct_when='Shows 92 (the number cards): 92', tool={'k': 'bundles', 'tens': 9, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 inches (fingers or the 6 card): 6 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 8, 'start': 0, 'end': 6, 'object': 'pencil'}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numberline', 'from': 2, 'to': 7, 'step': 1, 'labels': 'all', 'marks': [5]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many 4s on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'lineplot', 'from': 3, 'to': 7, 'den': 1, 'data': [4, 6, 4, 5, 4]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 pencils (fingers or the 3 card): 3 pencils', tool={'k': 'lineplot', 'from': 3, 'to': 8, 'den': 1, 'data': [4, 5, 5, 6, 6, 6, 7]}),
        dict(mode='build', prompt='Use the line plot to show an X for each crayon.', correct_when='Builds it: 3: 1 X · 4: 3 Xs · 5: 1 X', tool={'k': 'lineplot', 'from': 2, 'to': 6, 'den': 1, 'data': [3, 4, 4, 5, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 inches (fingers or the 8 card): 8 inches (4 ribbons)', tool={'k': 'lineplot', 'from': 5, 'to': 10, 'den': 1, 'data': [6, 7, 7, 8, 8, 8, 8, 9]}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use the line plot to show an X for each straw.', correct_when='Builds it: 5: 1 X · 6: 3 Xs · 7: 1 X', tool={'k': 'lineplot', 'from': 4, 'to': 8, 'den': 1, 'data': [5, 6, 6, 7, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 ribbons (fingers or the 2 card): 2 ribbons', tool={'k': 'lineplot', 'from': 2, 'to': 7, 'den': 1, 'data': [3, 4, 4, 4, 5, 5, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 leaves (fingers or the 7 card): 7 leaves', tool={'k': 'lineplot', 'from': 1, 'to': 5, 'den': 1, 'data': [1, 2, 2, 3, 3, 3, 4]}),
        dict(mode='build', prompt='Use the line plot to show an X for each pencil in the table.', correct_when='Builds it: 6: 2 Xs · 8: 1 X', tool={'k': 'lineplot', 'from': 5, 'to': 9, 'den': 1, 'data': [6, 8, 6]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 crayons (fingers or the 3 card): 3 crayons', tool={'k': 'lineplot', 'from': 3, 'to': 7, 'den': 1, 'data': [4, 4, 5, 5, 5, 6]}),
        dict(mode='build', prompt='Use the line plot to show an X for each eraser.', correct_when='Builds it: 2: 1 X · 3: 2 Xs · 4: 1 X', tool={'k': 'lineplot', 'from': 1, 'to': 5, 'den': 1, 'data': [2, 3, 3, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 sticks (fingers or the 2 card): 2 sticks', tool={'k': 'lineplot', 'from': 4, 'to': 8, 'den': 1, 'data': [5, 6, 6, 7]}),
        dict(mode='build', prompt='Use the line plot to show an X for each marker.', correct_when='Builds it: 6: 2 Xs · 7: 1 X · 8: 3 Xs', tool={'k': 'lineplot', 'from': 5, 'to': 9, 'den': 1, 'data': [6, 8, 7, 8, 8, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches', tool={'k': 'lineplot', 'from': 2, 'to': 6, 'den': 1, 'data': [3, 3, 4, 4, 4, 4, 5]}),
        dict(mode='build', prompt='Use the line plot to show an X for each pencil in the table.', correct_when='Builds it: 5: 2 Xs · 6: 1 X · 7: 1 X', tool={'k': 'lineplot', 'from': 4, 'to': 8, 'den': 1, 'data': [5, 7, 5, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 more (fingers or the 2 card): 2 more (3 − 1)', tool={'k': 'lineplot', 'from': 4, 'to': 8, 'den': 1, 'data': [5, 6, 7, 7, 7, 8]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 objects (fingers or the 4 card): 4 objects (6, 7, 7, 8)', tool={'k': 'lineplot', 'from': 3, 'to': 8, 'den': 1, 'data': [4, 5, 5, 6, 7, 7, 8]}),
    ],
    "exit": [
        dict(mode='build', prompt='Use the line plot to show an X for each brush.', correct_when='Builds it: 3: 1 X · 4: 1 X · 5: 3 Xs', tool={'k': 'lineplot', 'from': 2, 'to': 6, 'den': 1, 'data': [3, 5, 4, 5, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 spoons (fingers or the 2 card): 2 spoons', tool={'k': 'lineplot', 'from': 5, 'to': 9, 'den': 1, 'data': [6, 7, 7, 8]}),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 55, 165, which=[('ido', 0)], wide=True); _focus(L, 50, 165, which=[('youdo', 2)], wide=True)
