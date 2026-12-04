"""G3 · Build a line plot from inch measurements. Custom CCSS lesson #32 (3.MD.B.4).
No White Rose step exists. Sources: the CCSS standard 3.MD.B.4 (measure lengths with rulers marked in halves and fourths
of an inch; show the data on a line plot with a scale in whole numbers, halves or quarters), its Essential Element
M.EE.3.MD.4 (measure the length of objects with standard tools such as rulers) for the Tier 2 access notes, and MW4K line
plot ideas (redrawn, own numbers). Pictures: objects over an inch ruler in halves or quarters with red dashed lines from
their ends; line plots with a fraction scale (1 1/2, not 1 2/4) and blue X marks; data lists in a yellow box."""
from fractions import Fraction as Fr
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (measure_f, measure_set_f, lplot, show, xeq, col, frame, finish, sheet_guide, warm_guide, ftxt)


def m(w, n=0, d=1):
    return Fr(w) + Fr(n, d)


NL = lambda a, b, den, marks=(): {"k": "numberline", "from": a, "to": b, "step": 1, "den": den, "labels": "all", "marks": list(marks)}
SET = lambda *ls: frame("&nbsp;&nbsp;".join(f'{l}: {SBOX} in' for l in ls))
INS = frame(f'{BOX} inches')


L = dict(
    id="G3_Build_a_line_plot_from_inch_measurements", warm_h=30, check_h=48,
    tools=["numberline", "ruler", "lineplot", "grid"],
    grade="Grade 3",
    title="Build a line plot from inch measurements",
    ican="I can measure to the nearest half or quarter inch and show the data on a line plot.",
    ccss="3.MD.B.4",
    wrm="Custom CCSS lesson · #32",
    student_intro="In this lesson we will measure lengths in inches and show the data on a line plot.",
    warm4=[
        dict(q='<p class="big">6 × 8 =</p>', a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{xeq([(3, 8), "o", (5, 8)], fs=40)}</div>',
             a="3/8 &lt; 5/8", slide="Write <, > or =: 3/8 ___ 5/8", strand="Fractions", when="last term"),
        dict(q='<p class="big">805 − 368 =</p>', a="437", slide="805 − 368 = ___", strand="Add and subtract", when="last term", calc=True),   # off-grade audit 27 Nov: was 4,205 − 1,368 (4-digit is 4.NBT.B.4)
        dict(q=f'Find how long it is from 9:15 to 9:50.<div class="vis">{svg.side_by_side(svg.clock(9, 15, label=True), svg.clock(9, 50, label=True), gap=40)}</div><p class="frame">{BOX} minutes</p>',
             a="35 minutes", slide="How long is it from 9:15 to 9:50? ___ minutes", strand="Time", when="last month"),
    ],
    prereq=[
        dict(q=f'Find the length to the nearest half inch.<div class="vis">{measure_f("crayon", 1.5, div=2, n=2, ppu=90)}</div><p class="frame">{BOX} inches</p>',
             a="1 1/2 inches", slide="Find the length of the crayon to the nearest half inch."),
        dict(q=f'Find how many X marks are above 3.<div class="vis">{lplot(1, 4, 1, [1, 2, 2, 3, 3, 3, 4], caption="", W=330, rows=3)}</div><p class="frame">{BOX}</p>',
             a="3", slide="Find how many X marks are above 3."),
        dict(q=f'Circle the longer length.<div class="vis">{col(xeq([("m", 2, 1, 4), "in"], fs=48, write=True), xeq(["or"], fs=30), xeq([("m", 2, 3, 4), "in"], fs=48, write=True), gap=4)}</div>', a="2 3/4 inches", slide="Circle the longer length."),
    ],
    intro=dict(
        vocab=[("line plot", "a number line with an X for each measurement"), ("data", "the numbers we collect"),
               ("scale", "the numbers on the line, in equal steps")],
        svg=lplot(2, 4, 2, [2, m(2, 1, 2), m(2, 1, 2), 3, 3, 3, m(3, 1, 2)], W=520, caption="Pencil lengths (inches)"),
        rule="Find the smallest and the greatest length. Mark the scale in halves or quarters. Draw one X above each length.",
        stem="___ pencils are ___ inches long.",
    ),
    ido=[
        dict(wide=True, prompt="Measure each crayon to the nearest half inch.",
             svg=measure_set_f([("A", "crayon", 2.5), ("B", "crayon", 3), ("C", "crayon", 2.5)], div=2, n=4, ppu=100),
             work=SET("A", "B", "C"), a="A: 2 1/2 in · B: 3 in · C: 2 1/2 in"),
        dict(wide=True, prompt="Show the data on the line plot.",
             svg=show([2, m(2, 1, 2), 3, m(2, 1, 2), m(3, 1, 2), m(2, 1, 2)], 2, 4, 2, "Leaf lengths (inches)", W=520),
             a="2: 1 X · 2 1/2: 3 X · 3: 1 X · 3 1/2: 1 X"),
        dict(prompt="Find how many shells are 1 3/4 inches long.",
             svg=lplot(1, 2, 4, [m(1, 1, 4), m(1, 1, 2), m(1, 3, 4), m(1, 3, 4), 2, m(1, 3, 4), m(1, 1, 4)]),
             work=frame(f'{BOX} shells'), a="3 shells"),
    ],
    wedo=[
        dict(wide=True, prompt="Measure each object to the nearest quarter inch.",
             svg=measure_set_f([("A", "pencil", 3.25), ("B", "straw", 2.75), ("C", "marker", 3.5)], div=4, n=4, ppu=100),
             work=SET("A", "B", "C"), a="A: 3 1/4 in · B: 2 3/4 in · C: 3 1/2 in"),
        dict(wide=True, prompt="Show the data on the line plot.",
             svg=show([1, m(1, 1, 2), m(1, 1, 2), 2, m(1, 1, 2), m(2, 1, 2)], 1, 3, 2, "Ribbon lengths (inches)"),
             a="1: 1 X · 1 1/2: 3 X · 2: 1 X · 2 1/2: 1 X"),
        dict(prompt="Find the most common length.",
             svg=lplot(2, 3, 4, [2, m(2, 1, 4), m(2, 1, 2), m(2, 1, 2), m(2, 1, 2), m(2, 3, 4), 3, m(2, 1, 4)]),
             work=INS, a="2 1/2 inches"),
        dict(prompt="Yusuf says 4 straws are 3 inches long. Is Yusuf right?",
             svg=lplot(2, 4, 2, [2, m(2, 1, 2), 3, 3, 3, m(3, 1, 2), 4]),
             work=choices(["Yes", "No"]), a="No. 3 straws are 3 inches long."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many crayons are 3 inches long.",
             svg=lplot(2, 4, 2, [m(2, 1, 2), 3, 3, 3, 3, m(3, 1, 2), 4, m(2, 1, 2)]),
             work=frame(f'{BOX} crayons'), a="4 crayons"),
        dict(stars=1, prompt="Measure the ribbon to the nearest half inch.", svg=measure_f("ribbon", 3.5, div=2, n=4, ppu=90),
             work=INS, a="3 1/2 inches"),
        dict(stars=1, wide=True, prompt="Show the data on the line plot.",
             svg=show([3, m(3, 1, 2), 4, m(3, 1, 2), 3], 3, 5, 2, "Stick lengths (inches)"),
             a="3: 2 X · 3 1/2: 2 X · 4: 1 X"),
        dict(stars=2, prompt="Measure the pencil to the nearest quarter inch.", svg=measure_f("pencil", 2.75, div=4, n=4, ppu=90),
             work=INS, a="2 3/4 inches"),
        dict(stars=2, wide=True, prompt="Show the data on the line plot.",
             svg=show([m(1, 1, 4), m(1, 1, 2), m(1, 1, 4), 2, m(1, 3, 4), m(1, 1, 4)], 1, 2, 4, "Key lengths (inches)"),
             a="1 1/4: 3 X · 1 1/2: 1 X · 1 3/4: 1 X · 2: 1 X"),
        dict(stars=2, wide=True, prompt="Find how many shells are longer than 2 inches.",
             svg=lplot(1, 3, 4, [m(1, 3, 4), 2, m(2, 1, 4), m(2, 1, 4), m(2, 1, 2), 2, m(2, 3, 4)], W=820),
             work=frame(f'{BOX} shells'), a="4 shells"),
        dict(stars=3, wide=True, prompt="1. Complete the scale. 2. Show the data.",
             svg=show([m(2, 1, 4), m(2, 1, 2), m(2, 1, 4), m(2, 3, 4)], 2, 3, 4, "Leaf lengths (inches)", label={Fr(2), Fr(3)}, per=2),
             a="Scale: 2 1/4, 2 1/2, 2 3/4. X: 2 1/4 (2), 2 1/2 (1), 2 3/4 (1)"),
        dict(stars=3, prompt="1. Find how many pencils in all. 2. Find the most common length.",
             svg=lplot(4, 6, 2, [4, m(4, 1, 2), m(4, 1, 2), 5, 5, 5, m(5, 1, 2), 6]),
             work=frame(f'1. {BOX} pencils') + frame(f'2. {BOX} inches'), a="1. 8 pencils 2. 5 inches", multistep=False),
    ],
    exit=[
        dict(wide=True, prompt="Show the data on the line plot.",
             svg=show([2, m(2, 1, 2), 3, m(2, 1, 2)], 2, 3, 2, "Crayon lengths (inches)"),
             a="2: 1 X · 2 1/2: 2 X · 3: 1 X"),
        dict(wide=True, prompt="Find how many sticks are 1 3/4 inches long.",
             svg=lplot(1, 2, 4, [m(1, 1, 4), m(1, 3, 4), m(1, 3, 4), 2, m(1, 1, 2)]),
             work=frame(f'{BOX} sticks'), a="2 sticks"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.MD.B.4"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Measure each object to the nearest half or quarter inch, then draw one X above its length on a line plot: “___ pencils are ___ inches long.”</p>
<div class="dnm"><b>Do not miss:</b> one X for each measurement; X marks stack up in a column; the scale goes up in equal steps (halves or quarters) and 2/4 is written 1/2.</div>
<h4>Key model</h4><p>An object over an inch ruler with red dashed lines from its ends; a line plot with a fraction scale and blue X marks.</p>
<h4>Avoid</h4><p>Adding or subtracting the lengths (Grade 4). Eighths of an inch.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, fractions, subtract, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Measure to the nearest half inch.</li><li>Read a whole-number line plot.</li><li>Compare two mixed numbers.</li></ul>
<div class="dnm"><b>Gate:</b> if the half-inch mark is not secure, practice on a real ruler first: “Find the long marks, then the middle mark.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line plot</b> = a number line with an X for each measurement</li><li><b>data</b> = the numbers we collect</li><li><b>scale</b> = the numbers on the line, in equal steps</li></ul>
<h4>Teacher words</h4><ul><li>“Find the length on the scale. Draw one X above it.”</li><li>“Cross it off the list. Next length.”</li></ul>
<h4>Routine</h4><p>Read a length, find it on the scale, draw an X, cross it off. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Measure 3 crayons to the nearest half inch.</li><li>Show 6 leaf lengths on a line plot in halves.</li><li>Read a line plot in quarters.</li></ol>
<h4>Watch for</h4><ul><li><b>X marks side by side</b> instead of stacked: “Same length, same column. Stack them up.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads a length from the list, B draws the X; then swap.</p>
<h4>Watch for</h4><ul><li><b>Skipping a length on the list</b>: “Cross it off when you draw the X. Count: 6 lengths, 6 X marks.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real inch rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one measure and one line plot. Leave the ★★★ scale problem for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Plot 4 crayon lengths. Shows: one X for each length, stacked.</li><li>Read: 2 sticks are 1 3/4 inches. Shows: reads a quarter-inch scale.</li></ul>
<h4>Show call</h4><p>Show a plot with 5 lengths and only 4 X marks. “What is missing? How do you know?”</p>""",
    "Sheet": sheet_guide("“The ___ is ___ inches long.” “___ pencils are ___ inches long.” “The most common length is ___.”", "Inch rulers in halves and quarters, real crayons and pencils, a highlighter to cross off the list."),
}
L["warm_guide"] = warm_guide(["multiply", "fractions", "subtract", "time"], "Give a times table strip for box 1, fraction strips for box 2 and a clock for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will measure lengths in inches and show the data on a line plot.",
    point="One X for each measurement, above its length on the scale.",
    ell="Pre-teach line plot, data, scale. Point to each part of the plot. Frame: “___ pencils are ___ inches long.”",
    student="“___ pencils are ___ inches long.” Choral, partner, alone.",
    tier2="EE access (M.EE.3.MD.4): measure real objects with a ruler first; place a sticky note above the length on a floor number line.",
    watch="Students who draw X marks side by side. Response: “Same length, same column. Stack them.”")

LP = {"k": "lineplot"}
finish(L, {
    "prereq": [
        dict(intro="We find the length to the nearest half inch.", point="The crayon starts at 0, so the mark at its end is its length. The end is at the middle mark between 1 and 2: 1 1/2.",
             steps=["Start at 0.", "Follow the red line at the end.", "It is at the half mark after 1."],
             ell="Point to the long marks and the middle mark. Frame: “It is ___ inches.”", tier2="Real ruler: put a finger on 1 and on 2, then on the middle.",
             watch="Writing 1 or 2. Response: “Is the end on a long mark or the middle mark?”", tools=[NL(0, 2, 2, ["3/2"])],
             stuck="Gate: practice finding the half-inch mark on a real ruler."),
        dict(intro="We count the X marks above 3.", point="Each X is one measurement, so the X marks in a column tell how many have that length.",
             steps=["Find 3 on the line.", "Count up the column.", "There are 3 X marks."],
             ell="Frame: “There are ___ X marks above 3.”", tier2="Touch each X as you count.",
             watch="Counting every X on the plot. Response: “Only the column above 3.”"),
        dict(intro="We find the longer length.", point="Same whole number: compare the fractions. 3/4 is more than 1/4.",
             steps=["Both have 2 inches.", "Compare 1/4 and 3/4.", "3/4 is greater."],
             ell="Frame: “___ is longer than ___.”", tier2="Show both on a ruler in quarters.",
             watch="Thinking 1/4 is more because 4 is a big number. Response: “Look on the ruler: which is farther from 2?”",
             tools=[NL(2, 3, 4, ["9/4", "11/4"])]),
    ],
    "ido": [
        dict(intro="We measure 3 crayons to the nearest half inch.", point="Every crayon starts at 0, so the mark under its end is its length: A 2 1/2, B 3, C 2 1/2.",
             steps=["Find crayon A.", "Follow its red line down.", "Read the mark: 2 1/2.", "Do B, then C."],
             say="“A ends at the middle mark after 2. That is 2 and one half.”", student="“A is 2 1/2 inches long.”",
             ell="Point to each letter. Frame: “___ is ___ inches long.”", tier2="Cover B and C. Do one crayon at a time.",
             watch="Reading another crayon's line. Response: “Put your finger on A. Follow that line.”", tools=[NL(0, 4, 2, ["5/2", "3"])]),
        dict(intro="We show 6 leaf lengths on the line plot.", point="One X for each leaf, so the plot keeps every measurement. Same length, same column: 2 1/2 gets 3 X marks.",
             steps=["Read the first length: 2.", "Find 2 on the scale.", "Draw an X above it.", "Cross it off. Do the next length."],
             say="“2 and one half again. Stack the X on top.”", student="“3 leaves are 2 1/2 inches long.”",
             ell="Model “cross it off” with a gesture. Frame: “___ leaves are ___ inches long.”", tier2="Give 6 sticky dots to place, then draw.",
             watch="Drawing a new column for each X. Response: “Same length, same column.”", tools=[LP, NL(2, 4, 2)]),
        dict(intro="We read a line plot in quarters.", point="Each X is one shell, so the X marks above 1 3/4 tell how many shells: 3.",
             steps=["Find 1 3/4 on the scale.", "Count the X marks above it.", "Write 3."],
             say="“The scale goes up in quarters: 1, 1 1/4, 1 1/2, 1 3/4, 2.”", student="“3 shells are 1 3/4 inches long.”",
             ell="Choral count the scale in quarters. Frame: “___ shells are ___ inches long.”", tier2="Point to each label while the class counts.",
             watch="Counting the X marks above 1 1/2. Response: “Read the label under the column first.”", tools=[NL(1, 2, 4, ["7/4"])]),
    ],
    "wedo": [
        dict(intro="We measure 3 objects to the nearest quarter inch.", point="Each inch has 4 equal parts, so each short mark is one quarter more: A 3 1/4, B 2 3/4, C 3 1/2.",
             steps=["Find the end of each object.", "Count the quarter marks after the inch.", "Write the length."],
             ell="Partners: A points to the end, B says “___ inches”.", tier2="Real ruler in quarters beside the picture.",
             watch="Writing 3 2/4 for C. Response: “2 quarters is one half. Write 3 1/2.”", tools=[NL(2, 4, 4, ["13/4", "11/4", "7/2"])]),
        dict(intro="We show 6 ribbon lengths on the line plot.", point="Each X is one ribbon, so 6 lengths make 6 X marks. 1 1/2 is on the list 3 times, so it gets 3 X marks.",
             steps=["Read a length.", "Find it on the scale.", "Draw an X.", "Cross it off."],
             ell="Partners take turns: one reads, one draws.", tier2="Give a highlighter to cross off each length.",
             watch="Missing a length. Response: “6 lengths on the list, so 6 X marks.”", tools=[LP, NL(1, 3, 2)]),
        dict(intro="We find the most common length.", point="Most common means the most objects have that length. The tallest column has the most X marks: 2 1/2 inches.",
             steps=["Look for the tallest column.", "Read the label under it.", "Write 2 1/2 inches."],
             ell="Teach “most common”: the length with the most X marks. Frame: “The most common length is ___.”", tier2="Forced choice: “2 1/4 or 2 1/2?”",
             watch="Writing 3 (the number of X marks). Response: “The question asks for a length. Read the scale.”", tools=[NL(2, 3, 4, ["5/2"])]),
        dict(intro="We check what Yusuf says.", point="Only 3 X marks are above 3, so Yusuf is not right.",
             steps=["Find 3 on the scale.", "Count the X marks: 3.", "Circle No."],
             say="“Yusuf says 4. Count with me.”", student="“No. 3 straws are 3 inches long.”",
             ell="Frame: “I agree / I do not agree because ___.”", tier2="Touch and count each X in the column.",
             watch="Counting the X above 3 1/2 too. Response: “Only the column above 3.”"),
    ],
    "youdo": [
        dict(intro="Find how many crayons are 3 inches long.", point="Each X is one crayon, so 4 X marks above 3 means 4 crayons are 3 inches long.",
             steps=["1. Find 3 on the scale.", "2. Count the X marks above it.", "3. Write the number."],
             tell="“Count only the column above 3.”", ell="Frame: “___ crayons are 3 inches long.”",
             tier2="Touch each X as you count.", watch="Writing 3 (the label). Response: “Count the X marks.”"),
        dict(intro="Measure the ribbon to the nearest half inch.", point="The ribbon starts at 0, so the mark at its end is its length: 3 1/2.",
             steps=["1. Start at 0.", "2. Follow the red line.", "3. Read the mark: 3 1/2."],
             tell="“Is the end on a long mark or a middle mark?”", ell="Frame: “It is ___ inches long.”",
             tier2="Real ruler beside the picture.", watch="Writing 4. Response: “Look: the end is at the middle mark.”", tools=[NL(0, 4, 2, ["7/2"])]),
        dict(intro="Show 5 stick lengths on the line plot.", point="One X for each stick, so 5 lengths make 5 X marks: 3: 2 X, 3 1/2: 2 X, 4: 1 X.",
             steps=["1. Read a length.", "2. Find it on the scale.", "3. Draw an X.", "4. Cross it off."],
             tell="“5 lengths, so 5 X marks.”", ell="Frame: “___ sticks are ___ inches long.”",
             tier2="Cover the list and show one length at a time.", watch="X marks side by side. Response: “Same length, same column.”", tools=[LP]),
        dict(intro="Measure the pencil to the nearest quarter inch.", point="Each inch has 4 equal parts, so 3 short marks after 2 is 2 3/4.",
             steps=["1. Start at 0.", "2. Follow the red line.", "3. Count quarters after 2: 1, 2, 3.", "4. Write 2 3/4."],
             tell="“Short marks are quarters. Count them after 2.”", ell="Frame: “It is ___ inches long.”",
             tier2="Color the quarter marks between 2 and 3.", watch="Writing 2 1/4. Response: “Count all the quarter marks to the end.”", tools=[NL(0, 4, 4, ["11/4"])]),
        dict(intro="Show 6 key lengths on the line plot.", point="The scale goes up in quarters, so each length has its own place: 1 1/4: 3 X, 1 1/2: 1 X, 1 3/4: 1 X, 2: 1 X.",
             steps=["1. Read a length.", "2. Find it on the quarter scale.", "3. Draw an X.", "4. Cross it off."],
             tell="“The scale goes up in quarters.”", ell="Frame: “___ keys are ___ inches long.”",
             tier2="Choral count the scale first: 1, 1 1/4, 1 1/2, 1 3/4, 2.", watch="Putting 1 1/2 above 1 1/4. Response: “Read the label under it.”", tools=[LP, NL(1, 2, 4)]),
        dict(intro="Find how many shells are longer than 2 inches.", point="Longer lengths are to the right on the scale, so count the X marks after 2: 4.",
             steps=["1. Find 2 on the scale.", "2. Look at the columns after 2.", "3. Count all those X marks."],
             tell="“Longer than 2 does not count 2.”", ell="Teach “longer than”: to the right on the scale. Frame: “___ shells are longer than 2 inches.”",
             tier2="Cover the part of the plot up to 2 with paper.", watch="Counting the X marks above 2 too (6). Response: “Longer than 2: start after 2.”"),
        dict(intro="Complete the scale. Then show the data.", point="A scale goes up in equal steps. 1 inch has 4 quarters, so the scale goes 2, 2 1/4, 2 1/2, 2 3/4, 3.",
             steps=["1. Count in quarters from 2.", "2. Write 2 1/4, 2 1/2, 2 3/4.", "3. Draw one X for each length."],
             tell="“Equal steps: each step is one quarter.”", ell="Frame: “After 2 1/4 comes ___.”",
             tier2="Give a quarter-inch ruler to copy the scale from.", watch="Writing 2 2/4. Response: “2 quarters is one half: 2 1/2.”",
             tools=[NL(2, 3, 4)], reveals="Builds the scale, not only the X marks."),
        dict(intro="Find how many pencils in all. Then find the most common length.", point="Each X is one pencil, so 8 X marks is 8 pencils. The tallest column has the most pencils: 5 inches.",
             steps=["1. Count every X: 8.", "2. Find the tallest column.", "3. Read its label: 5."],
             tell="“Every X is one pencil.”", ell="Frame: “There are ___ pencils. The most common length is ___.”",
             tier2="Number each X with a pencil as you count.", watch="Writing 3 for the most common length. Response: “3 is how many. The length is on the scale.”",
             reveals="Reads the whole plot."),
    ],
    "exit": [
        dict(intro="Show the data on the line plot.", point="2: 1 X, 2 1/2: 2 X, 3: 1 X.",
             ell="Read aloud. Frame: “___ crayons are ___ inches long.”", tier2="Allow sticky dots before drawing.",
             watch="3 X marks for 4 lengths. Response: “Cross off each length as you draw.”", reveals="One X for each length, stacked.", tools=[LP]),
        dict(intro="Find how many sticks are 1 3/4 inches long.", point="2 X marks above 1 3/4.",
             ell="Frame: “___ sticks are 1 3/4 inches long.”", tier2="Choral count the scale first.",
             watch="Counting above 1 1/2. Response: “Read the label under the column.”", reveals="Reads a quarter-inch scale.", tools=[NL(1, 2, 4, ["7/4"])]),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, FB, CLK  # noqa: E402


def LP(a, b, den, data, title=None):
    t = {"k": "lineplot", "from": a, "to": b, "den": den, "data": list(data)}
    if title: t["title"] = title
    return t


def RUL(end, marks, obj="crayon", length=6):
    return {"k": "ruler", "unit": "in", "length": length, "start": 0, "end": end, "marks": marks, "object": obj}


def meas(end, marks, obj, word):
    """support card: measure one object to the nearest half (marks 2) or quarter (marks 4) inch."""
    return S([f"Lay the {obj} on a ruler. Put one end on 0.", f"Find the {word}-inch mark nearest the other end.", f"Read it: {end} inches."],
             ["Draw the ruler. Draw a dashed line down from the end of the object.", f"Count the inches, then the {word}s after the last whole inch."],
             "“Start at 0. Read the mark at the end.”", [RUL(end, marks, obj)])


def plot(a, b, den, data, title):
    return S(["Make a floor number line with tape. Write the scale under it.", "Read each length. Put a cube above it.", "Count the cubes: one for each length."],
             ["Draw the line and the scale.", "Read each length in the list and draw an X above it.", "Cross the length off the list. Check: X marks = lengths."],
             "“One X for each length. Stack the X marks.”", [LP(a, b, den, data, title)])


def read(a, b, den, data, ask, ans):
    return S(["Make the line plot with cubes on a floor line.", f"Find {ask} on the scale.", f"Count the cubes above it: {ans}."],
             [f"Put a finger on {ask} on the scale.", "Count the X marks straight above it."],
             "“Read the scale. Count the X marks above it.”", [LP(a, b, den, data)])


done(L, warm=[
    wmul(6, 8),
    W("In this box we compare 3 eighths and 5 eighths.", ["Both are eighths: the same size parts.", "3 parts is less than 5 parts.", "3 eighths < 5 eighths."],
      "Same denominator: the bigger numerator is the bigger fraction.", "Frame: “3 eighths is less than 5 eighths.”", "Shade 2 strips in eighths: 3 parts and 5 parts.",
      "Writing >. Response: “Shade both. Which covers more?”", [FB(8, 3), FB(8, 5)],
      S(["Fold 2 strips into 8 parts.", "Shade 3 on one and 5 on the other. Lay them side by side."], ["Draw 2 bars in 8 parts. Shade 3 and 5.", "The longer shading is greater."],
        "“Same size parts. 3 parts is less than 5 parts.”", [FB(8, 3), FB(8, 5)])),
    wsub(805, 368),
    W("In this box we find the time from 9:15 to 9:50.", ["Start at 9:15.", "Count on in 5s to 9:50: 20, 25 … 50.", "35 minutes."],
      "Time from start to end: count on the minutes.", "Frame: “From 9:15 to 9:50 is ___ minutes.”", "Move the minute hand on a real clock from 3 to 10, counting in 5s.",
      "Writing 50 (reads the end time). Response: “Start at 15. Count on to 50.”", [CLK("9:15", "9:50")],
      S(["Set a clock to 9:15.", "Move the minute hand to 10. Count in 5s: 5, 10 … 35."], ["Draw a number line from 15 to 50.", "Jump 15 to 20, then 30 to 50: 5 + 30 = 35."],
        "“Count on from the start time.”", [CLK("9:15", "9:50")])),
], sup={
    "prereq": [
        meas("1 1/2", 2, "crayon", "half"),
        read(1, 4, 1, [1, 2, 2, 3, 3, 3, 4], "3", 3),
        S(["Make 2 3/4 and 2 1/4 with 2 whole strips and quarter strips.", "Lay them side by side. 3 quarters is more than 1 quarter."], ["Draw a number line from 2 to 3 in quarters.", "Mark both. The one further right is longer."],
          "“Same wholes. 3 quarters is more than 1 quarter.”", [{"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["2 1/4", "2 3/4"]}]),
    ],
    "ido": [
        S(["Lay each crayon on a ruler from 0.", "Find the half-inch mark nearest each end.", "A: 2 1/2, B: 3, C: 2 1/2 inches."], ["Draw dashed lines down from each end.", "Count whole inches, then 1 half more if needed."],
          "“Start at 0. Read the nearest half inch.”", [RUL("2 1/2", 2), RUL(3, 2)]),
        plot(2, 4, 2, [2, "2 1/2", 3, "2 1/2", "3 1/2", "2 1/2"], "Leaf lengths (inches)"),
        read(1, 2, 4, ["1 1/4", "1 1/2", "1 3/4", "1 3/4", 2, "1 3/4", "1 1/4"], "1 3/4", 3),
    ],
    "wedo": [
        S(["Lay each object on a ruler from 0.", "Find the quarter-inch mark nearest each end.", "A: 3 1/4, B: 2 3/4, C: 3 1/2 inches."], ["Draw dashed lines down from each end.", "Count whole inches, then the quarters."],
          "“Count the whole inches, then the quarters.”", [RUL("3 1/4", 4, "pencil"), RUL("2 3/4", 4, "straw")]),
        plot(1, 3, 2, [1, "1 1/2", "1 1/2", 2, "1 1/2", "2 1/2"], "Ribbon lengths (inches)"),
        read(2, 3, 4, [2, "2 1/4", "2 1/2", "2 1/2", "2 1/2", "2 3/4", 3, "2 1/4"], "the tallest stack", "2 1/2 inches"),
        read(2, 4, 2, [2, "2 1/2", 3, 3, 3, "3 1/2", 4], "3", 3),
    ],
    "youdo": [
        read(2, 4, 2, ["2 1/2", 3, 3, 3, 3, "3 1/2", 4, "2 1/2"], "3", 4),
        meas("3 1/2", 2, "ribbon", "half"),
        plot(3, 5, 2, [3, "3 1/2", 4, "3 1/2", 3], "Stick lengths (inches)"),
        meas("2 3/4", 4, "pencil", "quarter"),
        plot(1, 2, 4, ["1 1/4", "1 1/2", "1 1/4", 2, "1 3/4", "1 1/4"], "Key lengths (inches)"),
        S(["Make the line plot with cubes on a floor line.", "Put a ruler on 2. Count only the cubes to the right of 2: 4."], ["Draw a line up from 2 on the scale.", "Count the X marks to the right of it. Do not count 2."],
          "“Longer than 2 means to the right of 2.”", [LP(1, 3, 4, ["1 3/4", 2, "2 1/4", "2 1/4", "2 1/2", 2, "2 3/4"])]),
        S(["Make a floor line from 2 to 3. Put sticky notes at 2 and 3.", "Fold the gap into 4 equal parts. Label each mark.", "Put a cube for each leaf."],
          ["Draw the line. Split each whole into 4 equal jumps.", "Write 2 1/4, 2 1/2, 2 3/4. Draw the X marks."], "“Quarters: 4 equal jumps between whole numbers.”",
          [LP(2, 3, 4, ["2 1/4", "2 1/2", "2 1/4", "2 3/4"]), {"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all"}]),
        S(["Make the line plot with cubes.", "Count all the cubes: 8 pencils.", "Find the tallest stack: 5 inches."], ["Count every X mark once.", "Ring the tallest column. Read its label."],
          "“All the X marks for how many. The tallest column for the most common.”", [LP(4, 6, 2, [4, "4 1/2", "4 1/2", 5, 5, 5, "5 1/2", 6])]),
    ],
    "exit": [
        plot(2, 3, 2, [2, "2 1/2", 3, "2 1/2"], "Crayon lengths (inches)"),
        read(1, 2, 4, ["1 1/4", "1 3/4", "1 3/4", 2, "1 1/2"], "1 3/4", 2),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [6]}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8", "show": "?"}]}],
        [{"k": "base10", "a": 805, "b": 368, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 805, "b": 368, "mode": "steps"}, {"k": "pvchart", "digits": 805}],
        [{"k": "clock", "time": "9:15", "to": "9:50"}, {"k": "timeline", "start": "9:15", "end": "9:50", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 2, "labels": "all", "marks": ["3/2"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 1/2", "marks": 2, "object": "crayon"}, {"k": "fractionbar", "den": 2, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot", "from": 1, "to": 4, "den": 1, "data": [1, 2, 2, 3, 3, 3, 4]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 1, "marks": 1, "object": "pencil"}, {"k": "numberline", "from": 1, "to": 4, "den": 1, "labels": "ends"}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["9/4", "11/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 4, "step": 1, "den": 2, "labels": "all", "marks": ["5/2", "3"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 2, "object": "crayon"}, {"k": "fractionbar", "den": 2, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot"}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 2, "to": 4, "den": 2, "labels": "ends"}],
        [{"k": "numberline", "from": 1, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["7/4"]}, {"k": "lineplot", "from": 1, "to": 2, "den": 4, "data": ["1 1/4", "1 1/2", "1 3/4", "1 3/4", 2, "1 3/4", "1 1/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 2, "to": 4, "step": 1, "den": 4, "labels": "all", "marks": ["13/4", "11/4", "7/2"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/4", "marks": 4, "object": "pencil"}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot"}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 1, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 1, "to": 3, "den": 2, "labels": "ends"}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["5/2"]}, {"k": "lineplot", "from": 2, "to": 3, "den": 4, "data": [2, "2 1/4", "2 1/2", "2 1/2", "2 1/2", "2 3/4", 3, "2 1/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot", "from": 2, "to": 4, "den": 2, "data": [2, "2 1/2", 3, 3, 3, "3 1/2", 4]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 2, "to": 4, "den": 2, "labels": "ends"}],
    ],
    "youdo": [
        [{"k": "lineplot", "from": 2, "to": 4, "den": 2, "data": ["2 1/2", 3, 3, 3, 3, "3 1/2", 4, "2 1/2"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 2, "to": 4, "den": 2, "labels": "ends"}],
        [{"k": "numberline", "from": 0, "to": 4, "step": 1, "den": 2, "labels": "all", "marks": ["7/2"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/2", "marks": 2, "object": "ribbon"}, {"k": "fractionbar", "den": 2, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot"}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 3, "to": 5, "den": 2, "labels": "ends"}],
        [{"k": "numberline", "from": 0, "to": 4, "step": 1, "den": 4, "labels": "all", "marks": ["11/4"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 3/4", "marks": 4, "object": "pencil"}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot"}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 1/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 1, "to": 2, "den": 4, "labels": "ends"}],
        [{"k": "lineplot", "from": 1, "to": 3, "den": 4, "data": ["1 3/4", 2, "2 1/4", "2 1/4", "2 1/2", 2, "2 3/4"]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 3/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 1, "to": 3, "den": 4, "labels": "ends"}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": []}, {"k": "lineplot", "from": 2, "to": 3, "den": 4, "data": ["2 1/4", "2 1/2", "2 1/4", "2 3/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "lineplot", "from": 4, "to": 6, "den": 2, "data": [4, "4 1/2", "4 1/2", 5, 5, 5, "5 1/2", 6]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 4, "to": 6, "den": 2, "labels": "ends"}],
    ],
    "exit": [
        [{"k": "lineplot"}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 2, "to": 3, "den": 2, "labels": "ends"}],
        [{"k": "numberline", "from": 1, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["7/4"]}, {"k": "lineplot", "from": 1, "to": 2, "den": 4, "data": ["1 1/4", "1 3/4", "1 3/4", 2, "1 1/2"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "base10", "a": 805, "b": 368, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 805}),
        ({"k": "clock", "time": "9:15", "to": "9:50"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 1/2", "marks": 2, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 2, "labels": "all", "marks": ["3/2"]}),
        ({"k": "numberline", "from": 1, "to": 4, "den": 1, "labels": "ends"}, {"k": "lineplot", "from": 1, "to": 4, "den": 1, "data": [1, 2, 2, 3, 3, 3, 4]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["9/4", "11/4"]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 2, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "den": 2, "labels": "all", "marks": ["5/2", "3"]}),
        ({"k": "numberline", "from": 2, "to": 4, "step": 1, "den": 2, "labels": "all", "marks": []}, {"k": "numberline", "from": 2, "to": 4, "step": 1, "den": 2, "labels": "all", "marks": []}),
        ({"k": "numberline", "from": 1, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["7/4"]}, {"k": "lineplot", "from": 1, "to": 2, "den": 4, "data": ["1 1/4", "1 1/2", "1 3/4", "1 3/4", 2, "1 3/4", "1 1/4"]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 2, "to": 4, "step": 1, "den": 4, "labels": "all", "marks": ["13/4", "11/4", "7/2"]}),
        ({"k": "numberline", "from": 1, "to": 3, "step": 1, "den": 2, "labels": "all", "marks": []}, {"k": "numberline", "from": 1, "to": 3, "step": 1, "den": 2, "labels": "all", "marks": []}),
        ({"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["5/2"]}, {"k": "lineplot", "from": 2, "to": 3, "den": 4, "data": [2, "2 1/4", "2 1/2", "2 1/2", "2 1/2", "2 3/4", 3, "2 1/4"]}),
        ({"k": "numberline", "from": 2, "to": 4, "den": 2, "labels": "ends"}, {"k": "lineplot", "from": 2, "to": 4, "den": 2, "data": [2, "2 1/2", 3, 3, 3, "3 1/2", 4]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 2, "to": 4, "den": 2, "labels": "ends"}, {"k": "lineplot", "from": 2, "to": 4, "den": 2, "data": ["2 1/2", 3, 3, 3, 3, "3 1/2", 4, "2 1/2"]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/2", "marks": 2, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "den": 2, "labels": "all", "marks": ["7/2"]}),
        ({"k": "numberline", "from": 3, "to": 5, "den": 2, "labels": "ends"}, {"k": "numberline", "from": 3, "to": 5, "den": 2, "labels": "ends"}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 3/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "den": 4, "labels": "all", "marks": ["11/4"]}),
        ({"k": "numberline", "from": 1, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": []}, {"k": "numberline", "from": 1, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": []}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 3/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 1, "to": 3, "den": 4, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 2, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": []}),
        ({"k": "lineplot", "from": 4, "to": 6, "den": 2, "data": [4, "4 1/2", "4 1/2", 5, 5, 5, "5 1/2", 6]}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4, "marks": 2, "object": "pencil"}),
    ],
    "exit": [
        ({"k": "numberline", "from": 2, "to": 3, "den": 2, "labels": "ends"}, {"k": "numberline", "from": 2, "to": 3, "den": 2, "labels": "ends"}),
        ({"k": "numberline", "from": 1, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["7/4"]}, {"k": "lineplot", "from": 1, "to": 2, "den": 4, "data": ["1 1/4", "1 3/4", "1 3/4", 2, "1 1/2"]}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
