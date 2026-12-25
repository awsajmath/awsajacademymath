"""G4 · Line plots with fractions. Custom CCSS lesson #44 (4.MD.B.4).
No White Rose step exists. Sources: the CCSS standard 4.MD.B.4 (make a line plot of measurements in fractions of a unit
(1/2, 1/4, 1/8); solve addition and subtraction problems with the data, e.g. the difference between the longest and the
shortest) and its Essential Element M.EE.4.MD.4 (represent and interpret data on a graph, given a model and a graph to
complete) for the Tier 2 notes. Pictures: line plots with a scale in halves, quarters or eighths (labels kept in the
same denominator, 2/8 not 1/4, so the fractions are easy to add and subtract), blue X marks, data lists in a yellow box,
and fraction equations with write-in boxes."""
from fractions import Fraction as Fr
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (WR, lplot, show, xeq, side, col, frame, finish, sheet_guide, warm_guide)

E = lambda n, d=8: Fr(n, d)
P = lambda lo, hi, d, data, **k: lplot(lo, hi, d, data, fixed=True, **k)
NL = lambda lo, hi, den, marks=(): {"k": "numberline", "from": lo, "to": hi, "step": 1, "den": den, "labels": "all", "marks": list(marks)}
LP = {"k": "lineplot"}
LPD = lambda lo, hi, den, data, title="": {"k": "lineplot", "from": lo, "to": hi, "den": den, "data": list(data), "title": title}
SUB = lambda d: xeq([(None, d), "−", (None, d), "=", (None, d)], fs=40)


def diff(plot, d):
    """a line plot with the subtraction to write beside it."""
    return WR(side(plot, SUB(d), gap=40))


L = dict(
    id="G4_Line_plots_with_fractions", warm_h=30, check_h=48,
    tools=["lineplot", "numberline", "fractionbar", "grid"],
    grade="Grade 4",
    title="Line plots with fractions",
    ican="I can show fraction data on a line plot and use it to add and subtract.",
    ccss="4.MD.B.4",
    wrm="Custom CCSS lesson · #44",
    student_intro="In this lesson we will show fraction data on a line plot and use it to solve problems.",
    warm4=[
        dict(q='<p class="big">72 ÷ 8 =</p>', a="9", slide="72 ÷ 8 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Write 3/10 as a decimal.<div class="vis">{xeq([(3, 10), "=", "box"], fs=44)}</div>', a="0.3", slide="Write 3/10 as a decimal.",
             strand="Decimals", when="last term"),
        dict(q='<p class="big">402 − 156 =</p>', a="246", slide="402 − 156 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Find 1/5 of 35.<div class="vis">{xeq([(1, 5), "of 35 =", "box"], fs=40)}</div>', a="7", slide="Find 1/5 of 35.",
             strand="Fractions", when="last month"),
    ],
    prereq=[
        dict(q=f'Find the sum.<div class="vis">{xeq([(3, 8), "+", (2, 8), "=", (None, 8)], fs=38)}</div>', a="5/8", slide="3/8 + 2/8 = ___"),
        dict(q=f'Find how many X marks are above 2/4.<div class="vis">{P(0, 1, 4, [E(1, 4), E(2, 4), E(2, 4), E(3, 4), E(2, 4)], caption="", W=360)}</div><p class="frame">{BOX}</p>',
             a="3", slide="How many X marks are above 2/4?"),
        dict(q=f'Find the difference.<div class="vis">{xeq([(7, 8), "−", (3, 8), "=", (None, 8)], fs=38)}</div>', a="4/8", slide="7/8 − 3/8 = ___"),
    ],
    intro=dict(
        vocab=[("line plot", "a number line with an X for each measurement"), ("data", "the numbers we collect"),
               ("difference", "how much more: subtract")],
        svg=P(0, 1, 8, [E(2), E(3), E(3), E(5), E(6), E(6), E(6)], W=600),
        rule="Draw one X above each length. To compare two lengths, subtract. To find a total, add.",
        stem="The longest is ___. The shortest is ___. The difference is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Show the data on the line plot.", svg=show([E(1), E(3), E(3), E(5), E(3), E(7)], 0, 1, 8, "Bug lengths (inches)", W=600, fixed=True),
             a="1/8: 1 X · 3/8: 3 X · 5/8: 1 X · 7/8: 1 X"),
        dict(wide=True, prompt="Find the difference between the longest and the shortest leaf.",
             svg=diff(P(0, 1, 8, [E(2), E(3), E(4), E(4), E(6), E(7)], W=560), 8), a="7/8 − 2/8 = 5/8 inch"),
        dict(wide=True, prompt="3 bugs are 3/8 inch long. Find their total length.",
             svg=WR(side(P(0, 1, 8, [E(1), E(3), E(3), E(3), E(4), E(6)], W=560), xeq([(3, 8), "+", (3, 8), "+", (3, 8), "=", (None, 8)], fs=36), gap=30)),
             a="9/8 = 1 1/8 inches"),
    ],
    wedo=[
        dict(wide=True, prompt="Show the data on the line plot.", svg=show([E(1, 4), E(2, 4), E(2, 4), E(3, 4), E(4, 4), E(5, 4)], 0, 2, 4, "Water in bottles (liters)", caption="Water (liters)", W=780, fixed=True, per=2),
             a="1/4: 1 X · 2/4: 2 X · 3/4: 1 X · 1: 1 X · 1 1/4: 1 X"),
        dict(wide=True, prompt="Find the difference between the longest and the shortest ribbon.",
             svg=WR(side(P(0, 2, 4, [E(1, 4), E(3, 4), E(3, 4), E(5, 4), E(7, 4)], W=760, fs=23), xeq([("m", None, None, 4), "−", (None, 4), "=", ("m", None, None, 4)], fs=40), gap=40)), a="1 3/4 − 1/4 = 1 2/4 inches"),
        dict(prompt="Find how many leaves are longer than 4/8 inch.", svg=P(0, 1, 8, [E(2), E(4), E(4), E(5), E(6), E(6), E(7)]),
             work=frame(f'{BOX} leaves'), a="4 leaves"),
        dict(prompt="Esraa says the difference between the longest and the shortest is 5/8. Is Esraa right?",
             svg=P(0, 1, 8, [E(3), E(4), E(4), E(5), E(7)]), work=choices(["Yes", "No"]), a="No. 7/8 − 3/8 = 4/8."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many shells are 5/8 inch long.", svg=P(0, 1, 8, [E(3), E(5), E(5), E(5), E(6), E(7)]),
             work=frame(f'{BOX} shells'), a="3 shells"),
        dict(stars=1, wide=True, prompt="Show the data on the line plot.", svg=show([E(1, 2), E(2, 2), E(2, 2), E(3, 2), E(4, 2), E(2, 2)], 0, 2, 2, "Juice in pitchers (liters)", caption="Juice (liters)", W=480, fixed=True),
             a="1/2: 1 X · 1: 3 X · 1 1/2: 1 X · 2: 1 X"),
        dict(stars=1, wide=True, prompt="Find the difference between the longest and the shortest.",
             svg=diff(P(0, 1, 8, [E(3), E(4), E(5), E(5), E(7)], W=560), 8), a="7/8 − 3/8 = 4/8 inch"),
        dict(stars=2, wide=True, prompt="Show the data on the line plot.", svg=show([E(2), E(4), E(4), E(5), E(7), E(4)], 0, 1, 8, "Seed lengths (inches)", W=600, fixed=True),
             a="2/8: 1 X · 4/8: 3 X · 5/8: 1 X · 7/8: 1 X"),
        dict(stars=2, wide=True, prompt="4 erasers are 2/8 inch thick. Find their total.",
             svg=WR(side(P(0, 1, 8, [E(1), E(2), E(2), E(2), E(2), E(5)], W=520, caption="Thickness (inches)"), xeq([(2, 8), "+", (2, 8), "+", (2, 8), "+", (2, 8), "=", (None, 8)], fs=32), gap=24)),
             a="8/8 = 1 inch"),
        dict(stars=2, wide=True, prompt="Find the difference between the longest and the shortest.",
             svg=WR(side(P(1, 3, 4, [E(5, 4), E(6, 4), E(8, 4), E(9, 4), E(11, 4)], W=760, fs=23), xeq([("m", None, None, 4), "−", ("m", None, None, 4), "=", ("m", None, None, 4)], fs=40), gap=40)), a="2 3/4 − 1 1/4 = 1 2/4 inches"),
        dict(stars=3, wide=True, prompt="Each X is the laps 1 student ran. Find the total laps of all the students.",
             svg=WR(side(P(0, 1, 8, [E(2), E(3), E(3), E(6)], W=440, caption="Distance (laps)"), xeq([(None, 8), "+", (None, 8), "+", (None, 8), "+", (None, 8), "=", (None, 8)], fs=30), gap=20)),
             a="2/8 + 3/8 + 3/8 + 6/8 = 14/8 = 1 6/8 laps"),
        dict(stars=3, prompt="1. Find the longest. 2. Find how much longer it is than 4/8 inch.",
             svg=P(0, 1, 8, [E(2), E(3), E(4), E(5), E(5), E(7)]), work=f'<div class="vis">{xeq(["1.", (None, 8), "inch", "   2.", (None, 8), "inch"], fs=34)}</div>',
             a="1. 7/8 inch 2. 7/8 − 4/8 = 3/8 inch"),
    ],
    exit=[
        dict(wide=True, prompt="Show the data on the line plot.", svg=show([E(1), E(4), E(4), E(6)], 0, 1, 8, "Pin lengths (inches)", W=560, per=2, fixed=True),
             a="1/8: 1 X · 4/8: 2 X · 6/8: 1 X"),
        dict(wide=True, prompt="Find the difference between the longest and the shortest.",
             svg=diff(P(0, 1, 8, [E(2), E(3), E(3), E(6)], W=520), 8), a="6/8 − 2/8 = 4/8 inch"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 4.MD.B.4"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Show each measurement as an X on a fraction scale, then add or subtract from the plot: “The longest is ___. The shortest is ___. The difference is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the scale keeps one denominator (2/8, not 1/4) so subtracting is easy; the difference is longest − shortest; a total adds one fraction for each X (the total of all the data adds every X on the plot).</div>
<h4>Key model</h4><p>A line plot with a scale in halves, quarters or eighths, blue X marks, then a fraction equation beside it.</p>
<h4>Avoid</h4><p>Different denominators in one problem.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: divide, decimals, subtract, unit fraction of an amount.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add eighths.</li><li>Read a line plot.</li><li>Subtract eighths.</li></ul>
<div class="dnm"><b>Gate:</b> if adding same-denominator fractions is not secure, use fraction bars before the plots.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line plot</b> = a number line with an X for each measurement</li><li><b>data</b> = the numbers we collect</li><li><b>difference</b> = how much more: subtract</li></ul>
<h4>Teacher words</h4><ul><li>“The longest is the X farthest to the right.”</li><li>“Difference: longest − shortest.”</li></ul>
<h4>Routine</h4><p>Find the X, read the label, write the equation, solve. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Plot 6 bug lengths in eighths.</li><li>Difference: longest − shortest.</li><li>Total of 3 bugs at 3/8: add 3 times.</li></ol>
<h4>Watch for</h4><ul><li><b>Using the tallest column as the longest</b>: “Longest means farthest right, not most X marks.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A finds the longest and shortest, B writes the subtraction; then swap.</p>
<h4>Watch for</h4><ul><li><b>Subtracting the denominators</b> (7/8 − 3/8 = 4/0): “Same denominator: subtract the numerators only.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips in eighths on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one plot and one difference. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Plot 4 pin lengths. Shows: one X for each length.</li><li>6/8 − 2/8 = 4/8. Shows: finds the difference from the plot.</li></ul>
<h4>Show call</h4><p>Show a plot where the tallest column is not the longest. “Which is the longest? How do you know?”</p>""",
    "Sheet": sheet_guide("“The longest is ___.” “The shortest is ___.” “The difference is ___ − ___ = ___.”", "Fraction strips in eighths and quarters, inch rulers, highlighters to cross off data."),
}
L["warm_guide"] = warm_guide(["divide", "decimals", "subtract", "unit fraction of an amount"], "Give a multiplication chart for box 1 and a place value chart for box 2.")
L["learn_guide"] = _gd(
    intro="In this lesson we will show fraction data on a line plot and use it to solve problems.",
    point="One X for each measurement; subtract to compare, add to find a total.",
    ell="Pre-teach line plot, data, difference. Point to the farthest right X: “longest”. Frame: “The difference is ___.”",
    student="“The longest is 7/8. The shortest is 2/8. The difference is 5/8.” Choral, partner, alone.",
    tier2="EE access (M.EE.4.MD.4): give a plot with some X marks already drawn; the student finishes it, then answers one question.",
    watch="Students who use the tallest column as the longest. Response: “Longest means farthest to the right.”")

finish(L, {
    "prereq": [
        dict(intro="We add eighths.", point="Same denominator: add the numerators. 5/8.", steps=["Both are eighths.", "3 + 2 = 5.", "5/8."],
             ell="Frame: “3 eighths + 2 eighths = ___ eighths.”", tier2="Fraction strip in eighths.", watch="Writing 5/16. Response: “Eighths + eighths = eighths.”", tools=[NL(0, 1, 8, ["5/8"])]),
        dict(intro="We count X marks.", point="3 X marks above 2/4.", steps=["Find 2/4.", "Count up the column.", "3."],
             ell="Frame: “There are ___ X marks above 2/4.”", tier2="Touch each X.", watch="Counting every X. Response: “Only the column above 2/4.”", tools=[LPD(0, 1, 4, ["1/4", "2/4", "2/4", "3/4", "2/4"])]),
        dict(intro="We subtract eighths.", point="7 − 3 = 4: 4/8.", steps=["Both are eighths.", "7 − 3 = 4.", "4/8."],
             ell="Frame: “7 eighths − 3 eighths = ___ eighths.”", tier2="Count back on a number line in eighths.", watch="Writing 4/0. Response: “The denominator stays.”", tools=[NL(0, 1, 8, ["7/8", "4/8"])],
             stuck="Gate: if students change the denominator, use fraction strips first."),
    ],
    "ido": [
        dict(intro="We show 6 bug lengths on the line plot.", point="One X above each length; 3/8 gets 3 X marks.",
             steps=["Read a length.", "Find it on the scale.", "Draw an X.", "Cross it off."],
             say="“3/8 again. Stack it.”", student="“3 bugs are 3/8 inch long.”",
             ell="Frame: “___ bugs are ___ inch long.”", tier2="Sticky dots first, then draw.", watch="X marks side by side. Response: “Same length, same column.”", tools=[LPD(0, 1, 8, [], "Bug lengths (inches)"), NL(0, 1, 8)]),
        dict(intro="We find the difference between the longest and the shortest leaf.", point="7/8 − 2/8 = 5/8 inch.",
             steps=["Longest: the X farthest right, 7/8.", "Shortest: farthest left, 2/8.", "Subtract: 7/8 − 2/8 = 5/8."],
             say="“Difference means subtract: longest minus shortest.”", student="“The difference is 5/8 inch.”",
             ell="Frame: “The longest is ___. The shortest is ___.”", tier2="Put a finger on each end X.",
             watch="Choosing the tallest column. Response: “Longest is farthest right.”", tools=[NL(0, 1, 8, ["2/8", "7/8"])]),
        dict(intro="We find the total length of the 3 bugs at 3/8.", point="3/8 + 3/8 + 3/8 = 9/8 = 1 1/8 inches.",
             steps=["Find 3/8: 3 X marks.", "Add 3/8 three times.", "9/8 = 1 1/8."],
             say="“Each X is one bug. Add one 3/8 for each X.”", student="“The total is 9/8, that is 1 1/8 inches.”",
             ell="Frame: “___ + ___ + ___ = ___.”", tier2="Fraction strips: lay 3 strips of 3/8.",
             watch="Writing 3/8. Response: “How many bugs? Add each one.”", tools=[NL(0, 2, 8, ["9/8"])]),
    ],
    "wedo": [
        dict(intro="We show 6 amounts of water in quarters.", point="2/4 gets 2 X marks.", steps=["Read a value.", "Find it on the scale.", "Draw an X.", "Cross it off."],
             ell="Partners: one reads, one draws.", tier2="Choral count the scale first.", watch="Putting 1 1/4 above 1. Response: “Read the label under it.”", tools=[LPD(0, 2, 4, [], "Water in bottles (liters)"), NL(0, 2, 4)]),
        dict(intro="We find the difference between the longest and the shortest ribbon.", point="1 3/4 − 1/4 = 1 2/4 inches: the difference is the distance from the shortest X to the longest X, 6 quarter jumps.",
             steps=["Longest: 1 3/4.", "Shortest: 1/4.", "Keep the 1 whole. 3/4 − 1/4 = 2/4.", "1 3/4 − 1/4 = 1 2/4."],
             ell="Frame: “The difference is ___.”", tier2="Count the quarter jumps from 1/4 to 1 3/4: 6.", watch="Writing 1 3/4. Response: “Subtract the shortest.”", tools=[NL(0, 2, 4, ["1/4", "7/4"])]),
        dict(intro="We count the leaves longer than 4/8 inch.", point="The X marks to the right of 4/8: 4.", steps=["Find 4/8.", "Look to the right.", "Count: 4."],
             ell="Frame: “___ leaves are longer than 4/8 inch.”", tier2="Cover the plot up to 4/8.", watch="Counting the 4/8 column too (6). Response: “Longer than: start after 4/8.”"),
        dict(intro="We check what Esraa says.", point="7/8 − 3/8 = 4/8, not 5/8.", steps=["Longest: 7/8.", "Shortest: 3/8.", "4/8. Circle No."],
             say="“Find the longest and shortest first.”", student="“No. The difference is 4/8.”",
             ell="Frame: “I do not agree because ___.”", tier2="Finger on each end X.", watch="Using 2/8 as the shortest. Response: “Is there an X at 2/8?”"),
    ],
    "youdo": [
        dict(intro="Find how many shells are 5/8 inch long.", point="3 X marks above 5/8.", steps=["1. Find 5/8.", "2. Count the X marks.", "3. Write 3."],
             tell="“Count one column.”", ell="Frame: “___ shells are 5/8 inch long.”", tier2="Touch each X.", watch="Writing 5. Response: “Count the X marks.”", tools=[LPD(0, 1, 8, ["3/8", "5/8", "5/8", "5/8", "6/8", "7/8"], "Shells (inches)")]),
        dict(intro="Show the juice data on the line plot.", point="1 gets 3 X marks.", steps=["1. Read a value.", "2. Find it on the scale.", "3. Draw an X.", "4. Cross it off."],
             tell="“6 values, so 6 X marks.”", ell="Frame: “___ pitchers have ___ liters.”", tier2="Cover the list; show one value at a time.", watch="Putting 1 1/2 above 1. Response: “Read the label under it.”", tools=[LPD(0, 2, 2, [], "Juice in pitchers (liters)"), NL(0, 2, 2)]),
        dict(intro="Find the difference between the longest and the shortest.", point="7/8 − 3/8 = 4/8.", steps=["1. Longest: farthest right.", "2. Shortest: farthest left.", "3. Subtract."],
             tell="“Longest minus shortest.”", ell="Frame: “___ − ___ = ___.”", tier2="Finger on each end X.", watch="Adding. Response: “Difference means subtract.”", tools=[NL(0, 1, 8, ["3/8", "7/8"])]),
        dict(intro="Show the seed data on the line plot.", point="4/8 gets 3 X marks.", steps=["1. Read a value.", "2. Find it on the eighths scale.", "3. Draw an X.", "4. Cross it off."],
             tell="“Count the eighths carefully.”", ell="Frame: “___ seeds are ___ inch long.”", tier2="Choral count the scale in eighths.", watch="X at 5/8 for 4/8. Response: “Read the label under it.”", tools=[LPD(0, 1, 8, [], "Seed lengths (inches)"), NL(0, 1, 8)]),
        dict(intro="Find the total of the 4 erasers at 2/8 inch.", point="2/8 + 2/8 + 2/8 + 2/8 = 8/8 = 1 inch.", steps=["1. Find 2/8: 4 X marks.", "2. Add 2/8 four times.", "3. 8/8 = 1."],
             tell="“One 2/8 for each X.”", ell="Frame: “The total is ___.”", tier2="Fraction strips.", watch="Writing 2/8. Response: “4 erasers: add 4 times.”", tools=[NL(0, 1, 8, ["8/8"])]),
        dict(intro="Find the difference between the longest and the shortest.", point="2 3/4 − 1 1/4 = 1 2/4.", steps=["1. Longest: 2 3/4.", "2. Shortest: 1 1/4.", "3. Subtract: 1 2/4."],
             tell="“Wholes and quarters: subtract each.”", ell="Frame: “The difference is ___.”", tier2="Count quarter jumps on the scale: 6 = 1 2/4.", watch="Writing 1 3/4. Response: “Subtract the quarters too.”", tools=[NL(1, 3, 4, ["5/4", "11/4"])]),
        dict(intro="Find the total laps of all the students.", point="2/8 + 3/8 + 3/8 + 6/8 = 14/8 = 1 6/8 laps: each X is one student, so the total adds one fraction for every X, both X marks at 3/8 too.",
             steps=["1. Read every X: 2/8, 3/8, 3/8, 6/8.", "2. Add the numerators: 2 + 3 + 3 + 6 = 14.", "3. 14/8 = 8/8 + 6/8 = 1 6/8."],
             tell="“Add one fraction for each X. Count the X marks first: 4.”", ell="Frame: “The total is ___ laps.”", tier2="Fraction strips in eighths: lay one strip for each X.",
             watch="Adding each column once (11/8). Response: “How many X marks at 3/8? Add each one.”", tools=[LPD(0, 1, 8, ["2/8", "3/8", "3/8", "6/8"], "Laps"), NL(0, 2, 8, ["14/8"])],
             reveals="Finds the total of all the data on a plot."),
        dict(intro="Find the longest. Then find how much longer it is than 4/8.", point="Longest 7/8; 7/8 − 4/8 = 3/8.", steps=["1. Find the X farthest right: 7/8.", "2. Subtract 4/8.", "3. Write 3/8."],
             tell="“Two parts. Do part 1 first.”", ell="Frame: “The longest is ___. It is ___ longer.”", tier2="Cover part 2 until part 1 is done.", watch="Using 5/8 (tallest). Response: “Farthest right.”",
             tools=[NL(0, 1, 8, ["4/8", "7/8"])], reveals="Uses the plot in two steps."),
    ],
    "exit": [
        dict(intro="Show the pin data on the line plot.", point="1/8: 1, 4/8: 2, 6/8: 1.", ell="Read aloud. Frame: “___ pins are ___ inch long.”", tier2="Allow sticky dots.",
             watch="3 X marks for 4 values. Response: “Cross off each value.”", reveals="Makes a line plot in eighths.", tools=[LPD(0, 1, 8, [], "Pin lengths (inches)")]),
        dict(intro="Find the difference between the longest and the shortest.", point="6/8 − 2/8 = 4/8.", ell="Frame: “___ − ___ = ___.”", tier2="Finger on each end X.",
             watch="Using the tallest column. Response: “Farthest right.”", reveals="Subtracts with data from a plot.", tools=[NL(0, 1, 8, ["2/8", "6/8"])]),
    ],
})

# ---------- CCSS test gap (G4 MD test Q5): the TOTAL of all the data on a line plot (branch tgaps) ----------
L["youdo"].insert(6, dict(stars=3, multistep=True, prompt="Students ran laps. The line plot shows each student's laps. Find the total laps for all the students.",
    svg=P(0, 1, 8, [E(1), E(3), E(3), E(4), E(6), E(7)], caption="Laps"), work=frame(f'{BOX} laps'),
    a="1/8 + 3/8 + 3/8 + 4/8 + 6/8 + 7/8 = 24/8 = 3 laps",
    guide=_gd(intro="In this problem each X is one student. We add the laps of ALL the students.",
        point="★★★ The total of the data means every X, not one column. All the values are eighths, so we add the numerators: "
              "24 eighths. 8 eighths make 1 whole, so 24 eighths is 3 whole laps.",
        steps=["Write the value of every X: 1/8, 3/8, 3/8, 4/8, 6/8, 7/8.", "Count the X marks: 6 students, so 6 values.",
               "Add the numerators: 1 + 3 + 3 + 4 + 6 + 7 = 24.", "24/8: 8 eighths make 1 lap, so 24/8 = 3.", "Write 3 laps."],
        tools=[NL(0, 3, 8, ["24/8"]), LPD(0, 1, 8, ["1/8", "3/8", "3/8", "4/8", "6/8", "7/8"], "Laps")],
        tell="“Every X counts. A column with 2 X marks counts 2 times.”",
        ell="Frame: “The students ran ___ eighths. That is ___ laps.”",
        tier2="Cross off each X as you write its value. Use fraction bars in eighths: count 3 full bars.",
        watch="Adding 3/8 only once (one per column). Response: “2 X marks over 3/8: 2 students ran 3/8 each.”")))


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s, "labelParts": True}


def _plot(lo, hi, den, data, title, word):
    """support card: make a line plot from a data list."""
    return _sup([f"Lay a {word} ruler (or a paper strip) marked {lo} to {hi} in {den}ths on the table." if den not in (2, 4, 8) else
                 f"Lay a paper strip marked {lo} to {hi}, folded into {dict([(2, 'halves'), (4, 'quarters'), (8, 'eighths')])[den]}.",
                 "Read one value. Put a cube above its mark. Cross the value off.", "Same value: stack the cube on top. Count: one cube for each value."],
                ["Draw the scale. Draw an X above each value, X on top of X for the same value.", f"Check: {len(data)} values, {len(data)} X marks."],
                "“One X for each measurement. The same length goes in the same column.”", [LPD(lo, hi, den, data, title), NL(lo, hi, den)])


def _diff(lo, hi, den, data, a, b, ans):
    """support card: difference between the longest (a) and the shortest (b), counted as jumps on the scale."""
    return _sup(["Put a cube on each X of the plot.", f"Put a finger on the shortest ({b}) and on the longest ({a}).",
                 f"Lay fraction strips from {b} to {a} and count the pieces: {ans}."],
                [f"Number line in {den}ths: mark {b} and {a}.", f"Count the jumps between them: {a} − {b} = {ans}."],
                "“The difference is the distance from the shortest X to the longest X.”",
                [NL(lo, hi, den, [b, a]), LPD(lo, hi, den, data)])


_add_support(L, {
    "prereq": [
        _sup(["Take 3 eighth pieces and 2 eighth pieces.", "Put them in one row: 5 eighth pieces."], ["Fraction bar in 8 parts: shade 3, then 2 more: 5/8."],
             "“Eighths + eighths = eighths. Add the numerators.”", [FB(8, 5), NL(0, 1, 8, ["3/8", "5/8"])]),
        _sup(["Put a cube on every X above 2/4.", "Count the cubes: 3."], ["Circle the column above 2/4. Count the X marks in the circle."],
             "“Count one column only.”", [LPD(0, 1, 4, ["1/4", "2/4", "2/4", "3/4", "2/4"])]),
        _sup(["Take 7 eighth pieces.", "Take 3 away: 4 eighth pieces are left."], ["Number line in eighths: start at 7/8, jump back 3: 4/8."],
             "“The denominator stays eighths. Take away the numerators.”", [FB(8, 7), NL(0, 1, 8, ["7/8", "4/8"])]),
    ],
    "ido": [
        _plot(0, 1, 8, ["1/8", "3/8", "3/8", "5/8", "3/8", "7/8"], "Bug lengths (inches)", "inch"),
        _diff(0, 1, 8, ["2/8", "3/8", "4/8", "4/8", "6/8", "7/8"], "7/8", "2/8", "5/8"),
        _sup(["Take 3 strips of 3/8 (3 eighth pieces each).", "Put them end to end: 9 eighth pieces.", "8 pieces make 1 whole; 1 piece more: 1 1/8."],
             ["Number line 0 to 2 in eighths: 3 jumps of 3/8 land on 9/8.", "9/8 is past 1 whole by 1/8."], "“One 3/8 for each bug: 3 bugs, add it 3 times.”",
             [{"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 8, "labels": "all", "jumps": [[0, "3/8", "3/8"], ["3/8", "6/8", "3/8"], ["6/8", "9/8", "3/8"]]}, FB(8, 9)]),
    ],
    "wedo": [
        _plot(0, 2, 4, ["1/4", "2/4", "2/4", "3/4", "4/4", "5/4"], "Water in bottles (liters)", "liter"),
        _diff(0, 2, 4, ["1/4", "3/4", "3/4", "5/4", "7/4"], "1 3/4", "1/4", "1 2/4"),
        _sup(["Put a cube on every X.", "Cover the plot up to 4/8 with a card.", "Count the cubes you can see: 4."],
             ["Draw a line just after 4/8. Count the X marks to the right: 5/8, 6/8, 6/8, 7/8."], "“Longer than 4/8: start after 4/8.”",
             [LPD(0, 1, 8, ["2/8", "4/8", "4/8", "5/8", "6/8", "6/8", "7/8"])]),
        _diff(0, 1, 8, ["3/8", "4/8", "4/8", "5/8", "7/8"], "7/8", "3/8", "4/8"),
    ],
    "youdo": [
        _sup(["Put a cube on every X above 5/8.", "Count the cubes: 3."], ["Circle the 5/8 column. Count the X marks."], "“Count the X marks in one column.”",
             [LPD(0, 1, 8, ["3/8", "5/8", "5/8", "5/8", "6/8", "7/8"])]),
        _plot(0, 2, 2, ["1/2", "2/2", "2/2", "3/2", "4/2", "2/2"], "Juice in pitchers (liters)", "liter"),
        _diff(0, 1, 8, ["3/8", "4/8", "5/8", "5/8", "7/8"], "7/8", "3/8", "4/8"),
        _plot(0, 1, 8, ["2/8", "4/8", "4/8", "5/8", "7/8", "4/8"], "Seed lengths (inches)", "inch"),
        _sup(["Take 4 strips of 2/8 (2 eighth pieces each), one for each eraser.", "Put them end to end: 8 eighth pieces.", "8 eighths fill 1 whole bar: 1 inch."],
             ["Number line 0 to 1 in eighths: 4 jumps of 2/8 land on 8/8 = 1."], "“One 2/8 for each X: 4 erasers, add 4 times.”",
             [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "jumps": [[0, "2/8", "2/8"], ["2/8", "4/8", "2/8"], ["4/8", "6/8", "2/8"], ["6/8", "8/8", "2/8"]]}, FB(8, 8)]),
        _diff(1, 3, 4, ["5/4", "6/4", "8/4", "9/4", "11/4"], "2 3/4", "1 1/4", "1 2/4"),
        _sup(["Write the value of every X on a sticky note: 6 notes.", "Lay that many eighth pieces for each note: 1 + 3 + 3 + 4 + 6 + 7 = 24 pieces.", "Fill whole bars of 8: 3 bars. 3 laps."],
             ["Number line 0 to 3 in eighths. Jump each value in turn: you land on 24/8 = 3."], "“Every X counts, so a column with 2 X marks counts 2 times.”",
             [LPD(0, 1, 8, ["1/8", "3/8", "3/8", "4/8", "6/8", "7/8"], "Laps"), NL(0, 3, 8, ["24/8"])]),
        _sup(["Write the value of each X: 2/8, 3/8, 3/8, 6/8.", "Lay eighth pieces for each one: 2 + 3 + 3 + 6 = 14 pieces.", "8 pieces make 1 whole; 6 more: 1 6/8."],
             ["Number line 0 to 2 in eighths: jump 2, 3, 3, 6 eighths. Land on 14/8."], "“Add one fraction for each X.”",
             [LPD(0, 1, 8, ["2/8", "3/8", "3/8", "6/8"], "Laps"), NL(0, 2, 8, ["14/8"])]),
        _sup(["Put a finger on the X farthest right: 7/8.", "Lay eighth pieces from 4/8 to 7/8: 3 pieces."], ["Number line in eighths: mark 4/8 and 7/8. Count the jumps: 3."],
             "“Longest is farthest right, not the tallest column.”", [NL(0, 1, 8, ["4/8", "7/8"]), LPD(0, 1, 8, ["2/8", "3/8", "4/8", "5/8", "5/8", "7/8"])]),
    ],
    "exit": [_plot(0, 1, 8, ["1/8", "4/8", "4/8", "6/8"], "Pin lengths (inches)", "inch"),
             _diff(0, 1, 8, ["2/8", "3/8", "3/8", "6/8"], "6/8", "2/8", "4/8")],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we divide 72 by 8.", steps=["Think: 8 × what = 72?", "8 × 9 = 72.", "Write 9."],
         point="Division is the inverse of multiplication: 8 groups of 9 make 72.", ell="Frame: “72 ÷ 8 = 9.”", tier2="Read down the 8 column of a multiplication chart to 72.",
         watch="Writing 8 or 7. Response: “Check: 8 × 9 = 72.”", tools=[{"k": "multchart", "col": 8, "hit": [9, 8]}],
         support=_sup(["Take 72 counters.", "Share them into 8 rows.", "Count one row: 9."], ["Draw an array of 8 rows. Count on in 8s to 72: 9 columns."],
                      "“72 shared into 8 equal groups is 9 in each.”", [{"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}])),
    _gd0(intro="In this box we write 3 tenths as a decimal.", steps=["3 tenths: the tenths digit is 3.", "No ones: write 0.", "Write 0.3."],
         point="The first place after the decimal point is tenths: 3 tenths is 0.3.", ell="Frame: “3 tenths is 0.3.”", tier2="Shade 3 columns on a decimal grid.",
         watch="Writing 3.10 or 0.03. Response: “Tenths are 1 place after the point.”",
         tools=[{"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}],
         support=_sup(["Fold a strip into 10 equal parts. Color 3.", "3 of 10 parts: 3 tenths."], ["Number line 0 to 1 in tenths: mark 0.3."],
                      "“3 tenths: 0 ones and 3 tenths.”", [{"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.3]}])),
    _gd0(intro="In this box we subtract 402 − 156.", steps=["Ones: 2 − 6 cannot. No tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "12 − 6 = 6. Tens: 9 − 5 = 4.", "Hundreds: 3 − 1 = 2. Write 246."],
         point="When a place has 0, we exchange from the next place first.", ell="Frame: “402 − 156 = 246.”", tier2="Base 10 on a place value chart.",
         watch="Writing 354 (bottom from top). Response: “Exchange first.”", tools=[{"k": "column", "op": "-", "a": 402, "b": 156}],
         support=_sup(["Build 402 with base 10.", "Swap 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take 156 away. Read 246."],
                      ["Number line: from 156 jump 44 to 200, then 202 to 402. 44 + 202 = 246."], "“We exchange when there are not enough.”",
                      [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "402"}, {"k": "numberline", "from": 150, "to": 410, "step": 10, "labels": "ends", "open": True, "jumps": [[156, 200, "44"], [200, 402, "202"]]}])),
    _gd0(intro="In this box we find 1/5 of 35.", steps=["Split 35 into 5 equal parts.", "35 ÷ 5 = 7.", "Write 7."],
         point="1/5 is 1 of 5 equal parts, so we divide by 5.", ell="Frame: “1/5 of 35 is 7.”", tier2="Share 35 counters into 5 groups.",
         watch="Writing 30 (35 − 5). Response: “Share into 5 equal parts.”", tools=[{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}],
         support=_sup(["Take 35 counters.", "Share them into 5 groups, one at a time.", "Count one group: 7."], ["Draw a bar of 35 in 5 equal parts. Write 7 in each."],
                      "“1 fifth is 1 of 5 equal parts.”", [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}, FB(5, 1)])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.3]}],
        [{"k": "column", "op": "-", "a": 402, "b": 156}, {"k": "base10", "a": 402, "b": 156, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "402"}],
        [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}, {"k": "barbuilder", "story": "Find 1/5 of 35.", "target": {"mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "1/5"}]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["5/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "5/8"}, {"k": "fractionbar", "den": 8, "shaded": 5, "labelParts": True}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "2/4", "2/4", "3/4", "2/4"], "title": ""}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "all"}, {"k": "tally", "cats": ["1/4", "2/4", "3/4"], "counts": [1, 3, 1]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["7/8", "4/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "7/8"}, {"k": "fractionbar", "den": 8, "shaded": 7, "labelParts": True}],
    ],
    "ido": [
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": [], "title": "Bug lengths (inches)"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": []}, {"k": "fractionstrips", "dens": [1, 8]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["2/8", "7/8"]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "3/8", "4/8", "4/8", "6/8", "7/8"], "title": ""}, {"k": "fractionstrips", "dens": [1, 8], "line": "2/8"}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 8, "labels": "all", "marks": ["9/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "9/8"}, {"k": "fractionbar", "den": 8, "shaded": 9, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": [], "title": "Water in bottles (liters)"}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": []}, {"k": "fractionstrips", "dens": [1, 4]}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["1/4", "7/4"]}, {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/4", "3/4", "3/4", "5/4", "7/4"], "title": ""}, {"k": "fractionstrips", "dens": [1, 4], "line": "1/4"}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "4/8", "4/8", "5/8", "6/8", "6/8", "7/8"], "title": ""}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "all"}, {"k": "tally", "cats": ["2/8", "4/8", "5/8", "6/8", "7/8"], "counts": [1, 2, 1, 2, 1]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["3/8", "7/8"]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["3/8", "4/8", "4/8", "5/8", "7/8"], "title": ""}, {"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}],
    ],
    "youdo": [
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["3/8", "5/8", "5/8", "5/8", "6/8", "7/8"], "title": "Shells (inches)"}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "all"}, {"k": "tally", "cats": ["3/8", "5/8", "6/8", "7/8"], "counts": [1, 3, 1, 1]}],
        [{"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": [], "title": "Juice in pitchers (liters)"}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 2, "labels": "all", "marks": []}, {"k": "fractionstrips", "dens": [1, 2]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["3/8", "7/8"]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["3/8", "4/8", "5/8", "5/8", "7/8"], "title": ""}, {"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": [], "title": "Seed lengths (inches)"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": []}, {"k": "fractionstrips", "dens": [1, 8]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["8/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "8/8"}, {"k": "fractionbar", "den": 8, "shaded": 8, "labelParts": True}],
        [{"k": "numberline", "from": 1, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["5/4", "11/4"]}, {"k": "lineplot", "from": 1, "to": 3, "den": 4, "data": ["5/4", "6/4", "8/4", "9/4", "11/4"], "title": ""}, {"k": "fractionstrips", "dens": [1, 4], "line": "5/4"}],
        [{"k": "numberline", "from": 0, "to": 3, "step": 1, "den": 8, "labels": "all", "marks": ["24/8"]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "3/8", "3/8", "4/8", "6/8", "7/8"], "title": "Laps"}, {"k": "fractionstrips", "dens": [1, 8], "line": "24/8"}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "3/8", "3/8", "6/8"], "title": "Laps"}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 8, "labels": "all", "marks": ["14/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "14/8"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["4/8", "7/8"]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "3/8", "4/8", "5/8", "5/8", "7/8"], "title": ""}, {"k": "fractionstrips", "dens": [1, 8], "line": "4/8"}],
    ],
    "exit": [
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": [], "title": "Pin lengths (inches)"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": []}, {"k": "fractionstrips", "dens": [1, 8]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["2/8", "6/8"]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "3/8", "3/8", "6/8"], "title": ""}, {"k": "fractionstrips", "dens": [1, 8], "line": "2/8"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}, {"k": "pvchart", "digits": "72"}),
        ({"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.3]}),
        ([{"k": "base10", "a": 402, "b": 156, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "402"}], {"k": "numberline", "from": 150, "to": 410, "step": 10, "labels": "ends", "open": True, "jumps": [[156, 200, "44"], [200, 402, "202"]]}),
        ([{"k": "fractionofset", "total": 35, "num": 1, "den": 5}, {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}], {"k": "fractionbar", "den": 5, "shaded": 1, "labelParts": True}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 8, "shaded": 5, "labelParts": True}, {"k": "fractionbar", "den": 8, "shaded": 5, "labelParts": True}),
        ({"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "2/4", "2/4", "3/4", "2/4"], "title": ""}, {"k": "tally", "cats": ["1/4", "2/4", "3/4"], "counts": [1, 3, 1]}),
        ({"k": "fractionbar", "den": 8, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["7/8", "4/8"]}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "3/8", "3/8", "5/8", "3/8", "7/8"], "title": "Bug lengths (inches)"}], {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "3/8", "3/8", "5/8", "3/8", "7/8"], "title": "Bug lengths (inches)"}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "2/8"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["2/8", "7/8"]}], {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["2/8", "7/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "9/8"}, {"k": "fractionbar", "den": 8, "shaded": 9, "labelParts": True}], {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 8, "labels": "all", "jumps": [[0, "3/8", "3/8"], ["3/8", "6/8", "3/8"], ["6/8", "9/8", "3/8"]]}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 4]}, {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/4", "2/4", "2/4", "3/4", "4/4", "5/4"], "title": "Water in bottles (liters)"}], {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/4", "2/4", "2/4", "3/4", "4/4", "5/4"], "title": "Water in bottles (liters)"}),
        ([{"k": "fractionstrips", "dens": [1, 4], "line": "1/4"}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["1/4", "1 3/4"]}], {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 4, "labels": "all", "marks": ["1/4", "1 3/4"]}),
        ({"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "4/8", "4/8", "5/8", "6/8", "6/8", "7/8"], "title": ""}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "all"}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["3/8", "7/8"]}], {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["3/8", "7/8"]}),
    ],
    "youdo": [
        ({"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["3/8", "5/8", "5/8", "5/8", "6/8", "7/8"], "title": ""}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["3/8", "5/8", "5/8", "5/8", "6/8", "7/8"], "title": "Shells (inches)"}),
        ([{"k": "fractionstrips", "dens": [1, 2]}, {"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": ["1/2", "2/2", "2/2", "3/2", "4/2", "2/2"], "title": "Juice in pitchers (liters)"}], {"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": ["1/2", "2/2", "2/2", "3/2", "4/2", "2/2"], "title": "Juice in pitchers (liters)"}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["3/8", "7/8"]}], {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["3/8", "7/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "4/8", "4/8", "5/8", "7/8", "4/8"], "title": "Seed lengths (inches)"}], {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "4/8", "4/8", "5/8", "7/8", "4/8"], "title": "Seed lengths (inches)"}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "8/8"}, {"k": "fractionbar", "den": 8, "shaded": 8, "labelParts": True}], {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "jumps": [[0, "2/8", "2/8"], ["2/8", "4/8", "2/8"], ["4/8", "6/8", "2/8"], ["6/8", "8/8", "2/8"]]}),
        ([{"k": "fractionstrips", "dens": [1, 4], "line": "5/4"}, {"k": "numberline", "from": 1, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["1 1/4", "2 3/4"]}], {"k": "numberline", "from": 1, "to": 3, "step": 1, "den": 4, "labels": "all", "marks": ["1 1/4", "2 3/4"]}),
        ({"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "3/8", "3/8", "4/8", "6/8", "7/8"], "title": "Laps"}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "den": 8, "labels": "all", "marks": ["24/8"]}),
        ({"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["2/8", "3/8", "3/8", "6/8"], "title": "Laps"}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 8, "labels": "all", "marks": ["14/8"]}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["4/8", "7/8"]}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["4/8", "7/8"]}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "4/8", "4/8", "6/8"], "title": "Pin lengths (inches)"}], {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "4/8", "4/8", "6/8"], "title": "Pin lengths (inches)"}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "2/8"}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["2/8", "6/8"]}], {"k": "numberline", "from": 0, "to": 1, "step": 1, "den": 8, "labels": "all", "marks": ["2/8", "6/8"]}),
    ],
})
# ---- end best tools ----
