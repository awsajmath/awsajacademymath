"""G5 · Fraction line plots. Custom CCSS lesson (Awsaj supplement, W25): 5.MD.B.2.
No White Rose step. Sources: the CCSS standard 5.MD.B.2 ("Make a line plot to display a data set of measurements in
fractions of a unit (1/2, 1/4, 1/8). Use operations on fractions for this grade to solve problems involving information
presented in line plots", e.g. find the amount each beaker holds if the total is shared equally) and the EE
M.EE.5.MD.2 ("Represent and interpret data on a picture graph, line plot, or bar graph") for the Tier 2 access.
Every picture is our own: line plots on fraction number lines (one blue X per piece of data) and data cards."""
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._cc_b6 import Fr, eq_row, hstack, fplot, data_list, vstack, cubes, parallelogram_bh, frame, finish, sheet_guide, warm_guide


def make(vals, lo, hi, den, what, unit, fixed=False, side=False):
    """data cards over (or beside, side=True) an empty line plot to fill."""
    if side:
        return hstack(data_list(vals, per_row=4, fs=26, den=den if fixed else None),
                      fplot(lo, hi, den, rows=4, blank=True, what=what, unit=unit, fixed=fixed), gap=30)
    return vstack(data_list(vals, per_row=4, fs=26, den=den if fixed else None),
                  fplot(lo, hi, den, blank=True, what=what, unit=unit, fixed=fixed), gap=16)


def ans(pic, word):
    """the line plot with its answer box drawn under it: [ ] word."""
    return vstack(pic, eq_row([None, word], bw=80, bh=54, fs=28), gap=8)


def ans_side(pic, word):
    """the line plot with its answer box beside it (full-width problems)."""
    return hstack(pic, eq_row([None, word], bw=80, bh=54, fs=28), gap=30)


def NL(lo, hi, den, marks=()):
    return {"k": "numberline", "from": lo, "to": hi, "den": den, "labels": "all", "marks": sorted({float(Fr(m)) for m in marks})}


def FB(den, shaded, label=None):
    d = {"k": "fractionbar", "den": den, "shaded": shaded}
    if label: d["label"] = label
    return d


Q, H, TQ = "1/4", "1/2", "3/4"

# data sets (each plot is used once)
D_i1 = ["1 1/2", "1 3/4", 2, 2, 2, "2 1/4", "2 1/2", "2 1/2", "2 3/4"]          # crayons, 1 to 3 in quarters
D_i2 = [Q, H, H, TQ, TQ, TQ, 1]                                                  # leaves, make
D_i3 = [Q, Q, H, H, H, TQ, 1]                                                    # water in cups
D_w1 = ["1/8", "3/8", "3/8", "4/8", "4/8", "5/8", "5/8", "5/8", "7/8"]          # ribbons, eighths
D_w2 = [H, 1, 1, "1 1/2", "1 1/2", "1 1/2", 2]                                   # bean plants, make
D_w3 = [H, TQ, TQ, 1, "1 1/4", "1 1/4", "1 1/2"]                                 # sand in bags
D_w4 = [Q, Q, Q, Q, H, H, TQ]                                                    # juice bottles
D_y1 = [H, H, 1, 1, 1, "1 1/2", 2]                                               # paper strips
D_y2 = [Q, Q, H, H, H, TQ, TQ]                                                   # water for a plant
D_y3 = [H, H, 1, "1 1/2", "1 1/2", "1 1/2"]                                      # pencils, make
D_y4 = [TQ, 1, 1, "1 1/4", "1 1/2", "1 3/4"]                                     # shells
D_y5 = [Q, H, H, H, H, TQ, 1]                                                    # flour bags
D_y6 = ["1/8", "1/8", "3/8", "3/8", "3/8", "3/8", "5/8", "7/8"]                  # ribbons, eighths
D_y7 = [Q, Q, H, H, H, 1]                                                        # 6 cups
D_y8 = [Q, Q, H, H, H, H, TQ, TQ]                                                # 8 beakers
D_e1 = [H, TQ, TQ, TQ, 1, "1 1/4", "1 1/2"]                                      # bead strings
D_e2 = [Q, H, H, 1, "1 1/4", "1 3/4"]                                            # shoe laces

L = dict(
    id="G5_Fraction_line_plots", warm_h=30, check_h=48,
    tools=["numberline", "fractionbar", "multchart", "grid"],
    grade="Grade 5",
    title="Fraction line plots",
    ican="I can make a line plot with fractions and use it to solve problems.",
    ccss="5.MD.B.2",
    wrm="Custom CCSS lesson · #63",
    student_intro="In this lesson we will make line plots with fractions. We will use them to answer questions.",
    warm4=[
        dict(q=f'<p class="big">7 × 8 = {SBOX}</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Count the cubes.<div class="vis">{cubes([(0, 0, 0, 4, 2, 2, "A")], s=30)}</div><p class="frame">{BOX} cubes</p>',
             a="16 cubes", slide="Count the cubes.", strand="Volume", when="last week", calc=False),
        dict(q=f'<p class="big">3 ÷ 1/4 = {SBOX}</p>', a="12", slide="3 ÷ 1/4 = ___", strand="Fractions", when="last month", calc=True),
        dict(q=f'<p class="big">1,248 ÷ 4 = {SBOX}</p>', a="312", slide="1,248 ÷ 4 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Write the fraction at the X.<div class="vis">{fplot(0, 1, 4, [TQ], rows=1, label_all=False, what="Length", unit="inches")}</div>'
               f'<p class="frame">{BOX} inch</p>', a="¾ inch", slide="Write the fraction at the X. The line goes from 0 to 1 in quarters."),
        dict(q=f'Add.<div class="vis">{vstack(eq_row(["¼ + ¼ + ¼"], fs=34), eq_row(["=", None], bw=86, bh=56, fs=34), gap=6)}</div>', a="¾", slide="¼ + ¼ + ¼ = ___"),
        dict(q=f'Complete.<div class="vis">{vstack(eq_row(["½ ="], fs=34), eq_row([None, "eighths"], bw=86, bh=56, fs=30), gap=6)}</div>', a="4 (4/8)", slide="½ = ___ eighths"),
    ],
    intro=dict(
        vocab=[("line plot", "a number line with an X for each piece of data"), ("data", "the numbers we collect"),
               ("total", "all the amounts added together")],
        svg=fplot(0, 1, 4, D_i3, what="Water in cups", unit="liters"),
        rule="Each X is one piece of data. Count the X's above a fraction to find how many.",
        stem="There are ___ X's above ___. So ___ cups hold ___ liter.",
    ),
    ido=[
        dict(wide=True, prompt="Count the crayons that are 2 inches long.", svg=ans_side(fplot(1, 3, 4, D_i1, what="Crayon length", unit="inches"), "crayons"),
             work="", a="3 crayons"),
        dict(wide=True, prompt="Draw an X for each leaf length.", svg=make(D_i2, 0, 1, 4, "Leaf length", "inches", side=True), work="",
             a="¼: 1 X · ½: 2 X · ¾: 3 X · 1: 1 X"),
        dict(wide=True, prompt="Find the total water in the ½-liter cups.", svg=ans_side(fplot(0, 1, 4, D_i3, ring=H, what="Water in cups", unit="liters"), "liters"),
             work="", a="3 × ½ = 1½ liters"),
    ],
    wedo=[
        dict(wide=True, prompt="Count the ribbons that are ⅝ inch long.", svg=ans_side(fplot(0, 1, 8, D_w1, what="Ribbon length", unit="inches", fixed=True), "ribbons"),
             work="", a="3 ribbons"),
        dict(wide=True, prompt="Draw an X for each bean plant height.", svg=make(D_w2, 0, 2, 2, "Bean plant height", "inches", side=True), work="",
             a="½: 1 X · 1: 2 X · 1½: 3 X · 2: 1 X"),
        dict(wide=True, prompt="Find the difference between the heaviest bag and the lightest bag.",
             svg=ans_side(fplot(0, 2, 4, D_w3, what="Sand in bags", unit="kg"), "kg"), work="", a="1½ − ½ = 1 kg"),
        dict(wide=True, prompt="Find the total juice in the ¼-liter bottles.", svg=ans_side(fplot(0, 1, 4, D_w4, ring=Q, what="Juice in bottles", unit="liters"), "liter"),
             work="", a="4 × ¼ = 1 liter"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the paper strips that are 1 inch long.", svg=fplot(0, 2, 2, D_y1, what="Paper strip length", unit="inches"),
             work=frame(f'{BOX} strips'), a="3 strips"),
        dict(stars=1, prompt="Count all the X's. Write the number of days.", svg=fplot(0, 1, 4, D_y2, what="Water for a plant each day", unit="liters"),
             work=frame(f'{BOX} days'), a="7 days"),
        dict(stars=1, prompt="Draw an X for each pencil length.", svg=make(D_y3, 0, 2, 2, "Pencil length", "inches"), work="",
             a="½: 2 X · 1: 1 X · 1½: 3 X"),
        dict(stars=2, prompt="Find the difference between the longest shell and the shortest shell.",
             svg=fplot(0, 2, 4, D_y4, what="Shell length", unit="inches"), work=frame(f'{BOX} inch'), a="1¾ − ¾ = 1 inch"),
        dict(stars=2, prompt="Find the total flour in the ½-kg bags.", svg=fplot(0, 1, 4, D_y5, what="Flour in bags", unit="kg"),
             work=frame(f'{BOX} kg'), a="4 × ½ = 2 kg"),
        dict(stars=2, prompt="Find how many more ribbons are ⅜ inch than ⅛ inch.",
             svg=fplot(0, 1, 8, D_y6, what="Ribbon length", unit="inches", fixed=True), work=frame(f'{BOX} more'), a="4 − 2 = 2 more"),
        dict(stars=3, multistep=True, prompt="Find the total water in all 6 cups.", svg=fplot(0, 1, 4, D_y7, ppu=56, rows=6, what="Water in cups", unit="liters"),
             work=frame(f'{BOX} liters'), a="¼ + ¼ + ½ + ½ + ½ + 1 = 3 liters"),
        dict(stars=3, multistep=True, prompt="1. Find the total water in the 8 beakers. 2. Share it equally. Find the water in each beaker.",
             svg=fplot(0, 1, 4, D_y8, ppu=56, rows=6, what="Water in beakers", unit="liters"), work=frame(f'{BOX} liter'),
             a="Total: ½ + 2 + 1½ = 4 liters. 4 ÷ 8 = ½ liter in each beaker."),
    ],
    exit=[
        dict(wide=True, prompt="Count the bead strings that are ¾ inch long.", svg=fplot(0, 2, 4, D_e1, what="Bead string length", unit="inches"),
             work=frame(f'{BOX} strings'), a="3 strings"),
        dict(wide=True, prompt="Find the difference between the longest lace and the shortest lace.",
             svg=fplot(0, 2, 4, D_e2, what="Shoe lace length", unit="feet"), work=frame(f'{BOX} feet'), a="1¾ − ¼ = 1½ feet"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.MD.B.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A line plot shows data on a fraction number line: “Each X is one piece of data.” We count X's and add or subtract the fractions to answer questions.</p>
<div class="dnm"><b>Do not miss:</b> an X means one thing (one crayon, one cup), not one inch. The fraction under the X is its measure. To find a total, multiply: 3 X's at ½ is 3 × ½.</div>
<h4>Key model</h4><p>A number line split in halves, quarters or eighths, the label under it with the unit, and one blue X for each piece of data. A red ring marks the column to count.</p>
<h4>Avoid</h4><p>Reading the number of X's as the measure. Putting X's between the ticks.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, volume, fractions, divide.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find ¾ on a number line in quarters.</li><li>Add unit fractions: ¼ + ¼ + ¼ = ¾.</li><li>Equivalent fractions: ½ = 4/8.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot place fractions on a number line, count the quarters on a fraction bar first: “1 quarter, 2 quarters, 3 quarters”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line plot</b> = a number line with an X for each piece of data</li><li><b>data</b> = the numbers we collect</li><li><b>total</b> = all the amounts added together</li></ul>
<h4>Teacher words</h4><ul><li>“What does one X show?”</li><li>“How many X's are above ½?”</li><li>“What is the total of those cups?”</li></ul>
<h4>Routine</h4><p>Read the label and the unit, count the X's, then add, subtract or multiply the fractions. Say the stem: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read a line plot: count the X's above 2 inches.</li><li>Make a line plot: one card, one X, cross the card off.</li><li>Total of one column: 3 X's at ½ is 3 × ½ = 1½.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting X's as inches:</b> “One X is one crayon. The number under it is the length.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a column, partner B counts and says the stem. Stem: “There are ___ X's above ___.”</p>
<h4>Watch for</h4><ul><li><b>Eighths:</b> ⅝ is 5 small steps from 0, not 5 X's.</li><li><b>Difference:</b> find the X furthest right and furthest left first.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction bars on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a column, make a line plot, find a total. Leave the ★★★ total of all cups and sharing equally for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 strings. Shows: reads one column.</li><li>1¾ − ¼ = 1½ feet. Shows: finds the longest and shortest and subtracts.</li></ul>
<h4>Show call</h4><p>Show a line plot of 5 cups: ¼, ½, ½, ½, ¾ liter. “How much water is in the ½-liter cups?” (3 × ½ = 1½ liters.)</p>""",
    "Sheet": sheet_guide("“There are ___ X's above ___.” “The total is ___ × ___ = ___.” “The difference is ___ − ___ = ___.”",
                         "Fraction bars (halves, quarters, eighths), a sticky note to cover the other columns, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply", "volume", "fractions", "divide"],
                             "Allow a times table square for boxes 1 and 4. Box 2: “1 layer, then the layers”. Box 3: “How many quarters in 3? 4 in each whole.”")
L["learn_guide"] = _gd(
    intro="In this lesson we will make line plots with fractions and use them to answer questions.",
    point="Each X is one piece of data; the fraction under it is its measure.",
    ell="Pre-teach line plot, data, total. Point to one X and say: “one cup”. Frame: “There are ___ X's above ___.”",
    student="“Each X is one piece of data.” Choral, partner, alone.",
    tier2="EE access (M.EE.5.MD.2, represent data on a line plot): give real cups or strips with fraction labels; students put a sticky note X above each one on a floor number line.",
    watch="Students who read the number of X's as the length. Response: “Point to the number under the X. That is the length.”")

finish(L, {
    "prereq": [
        dict(intro="We find a fraction on a number line.", point="The line from 0 to 1 is in quarters: the X is at ¾.",
             steps=["Count the spaces from 0 to 1: 4.", "Count to the X: 3 spaces.", "Write ¾."],
             ell="Frame: “The X is at ___ inch.”", tier2="Lay a quarters fraction bar under the line.",
             watch="Writing 3 (the number of spaces). Response: “3 spaces of 4: three quarters.”", tools=[NL(0, 1, 4, [TQ])],
             stuck="Gate: if students cannot place quarters, practice with a fraction bar first."),
        dict(intro="We add 3 quarters.", point="3 quarters is 3 parts of size ¼; the size of the parts does not change.",
             steps=["Count the quarters: 1, 2, 3.", "Write ¾."], ell="Frame: “1 quarter, 2 quarters, 3 quarters.”",
             tier2="Shade 3 parts of a quarters fraction bar.", watch="Writing 3/12 (adding the denominators). Response: “The parts stay quarters.”",
             tools=[FB(4, 3)]),
        dict(intro="We find ½ in eighths.", point="Cut each half into 4 equal parts: 1 half is 4 eighths.", steps=["Show a bar in 8 equal parts.", "Shade half of it: 4 parts.", "Write 4."],
             ell="Frame: “½ is ___ eighths.”", tier2="Put a halves bar on an eighths bar.",
             watch="Writing 2. Response: “How many eighths fit in one half?”", tools=[FB(8, 4)]),
    ],
    "ido": [
        dict(intro="We read a line plot of crayon lengths.", point="Each X is one crayon, so the X's above 2 are the crayons 2 inches long.",
             steps=["Read the label: crayon length in inches.", "Find 2 on the line.", "Count the X's above 2: 3."],
             say="“One X is one crayon.”", student="“There are 3 X's above 2. So 3 crayons are 2 inches long.”",
             ell="Point to one X: “one crayon”. Frame: “There are ___ X's above ___.”",
             tier2="Cover the other columns with a sticky note.", watch="Writing 2 (the length). Response: “How many X's? That is how many crayons.”",
             tools=[NL(1, 3, 4, [2])]),
        dict(intro="We make a line plot of leaf lengths.", point="One card, one X, above its fraction.",
             steps=["Read a card: ¼.", "Find ¼ on the line.", "Draw an X above it. Cross off the card.", "Do the next card."],
             say="“One leaf, one X.”", student="“I draw an X above ¾.”",
             ell="Point and say each card. Frame: “I draw an X above ___.”", tier2="Give X stickers. Students cross off each card.",
             watch="Drawing X's between ticks. Response: “Put the X right above its tick.”", tools=[NL(0, 1, 4, D_i2)]),
        dict(intro="We find the total water in the ½-liter cups.", point="3 cups of ½ liter: 3 × ½ = 1½.",
             steps=["Count the X's above ½: 3.", "Each one is ½ liter.", "3 × ½ = 3/2 = 1½ liters."],
             say="“3 cups. Each has ½ liter.”", student="“The total is 3 × ½ = 1½ liters.”",
             ell="Gesture pouring 3 cups into one jug. Frame: “The total is ___ × ___ = ___.”",
             tier2="Shade 3 halves on fraction bars: 1 whole and ½.", watch="Writing 3 liters. Response: “Is each cup 1 liter? No, ½ liter.”",
             tools=[FB(2, 3, "3 halves"), NL(0, 2, 2, [H, 1, "1 1/2"])]),
    ],
    "wedo": [
        dict(intro="We read a line plot in eighths.", point="Find ⅝: 5 small steps from 0.",
             steps=["Count 5 eighths from 0.", "Count the X's above ⅝: 3."],
             ell="Partners: A points to ⅝, B says “There are ___ X's above ⅝.”", tier2="Count the eighths aloud with a finger.",
             watch="Counting the X's above 4/8. Response: “Count the steps again: 1, 2, 3, 4, 5 eighths.”", tools=[NL(0, 1, 8, ["5/8"])]),
        dict(intro="We make a line plot of bean plant heights.", point="The data are halves and wholes, so each step on the line is ½.",
             steps=["Read a card.", "Find it on the line.", "Draw an X. Cross off the card.", "Check: 7 cards, 7 X's."],
             ell="Frame: “I draw an X above ___.”", tier2="X stickers and a ruler to slide along the line.",
             watch="7 cards but 6 X's. Response: “Count the cards. Count the X's. Are they the same?”", tools=[NL(0, 2, 2, D_w2)]),
        dict(intro="We find the difference between the heaviest and lightest bags.", point="Difference means how much more: the right-most X minus the left-most X.",
             steps=["Find the X furthest right: 1½ kg.", "Find the X furthest left: ½ kg.", "Subtract: 1½ − ½ = 1 kg."],
             ell="Pre-teach heaviest and lightest with 2 real bags. Frame: “The difference is ___ − ___ = ___.”",
             tier2="Count the quarter steps between the 2 X's on the line.", watch="Subtracting the number of X's. Response: “Use the numbers under the X's.”",
             tools=[NL(0, 2, 4, [H, "1 1/2"])]),
        dict(intro="We find the total juice in the ¼-liter bottles.", point="4 bottles of ¼ liter: 4 × ¼ = 1.",
             steps=["Count the X's above ¼: 4.", "4 × ¼ = 4/4.", "4/4 = 1 liter."],
             ell="Frame: “The total is 4 × ¼ = ___ liter.”", tier2="Shade 4 quarters on a bar: 1 whole.",
             watch="Writing 4 liters. Response: “Each bottle is ¼ liter.”", tools=[FB(4, 4, "4 quarters")]),
    ],
    "youdo": [
        dict(intro="Count the paper strips that are 1 inch long.", point="★ Each X is one strip, so count the X's above 1.",
             steps=["1. Find 1 on the line.", "2. Count the X's above 1."],
             tell="“One X is one strip. Count the X's above 1.”", ell="Frame: “There are ___ X's above 1.”",
             tier2="Cover the other columns.", watch="Writing 1. Response: “That is the length. How many X's?”", tools=[NL(0, 2, 2, [1])]),
        dict(intro="Count all the X's.", point="★ Each X is one day of data, so the number of X's is the number of days: 7.",
             steps=["1. Touch each X once.", "2. Count all the X's."],
             tell="“Count every X on the plot. Touch each one once.”", ell="Frame: “There are ___ X's, so ___ days.”",
             tier2="Cross off each X as you count it.", watch="Counting the ticks (5). Response: “Count the X's, not the marks on the line.”",
             tools=[NL(0, 1, 4, D_y2)]),
        dict(intro="Draw an X for each pencil length.", point="★ One card, one X, above its number.",
             steps=["1. Read a card.", "2. Find it on the line.", "3. Draw an X. Cross off the card.", "4. Check: 6 cards, 6 X's."],
             tell="“Stack the X's in a column. Do not put them between the marks.”", ell="Frame: “I draw an X above ___.”",
             tier2="X stickers.", watch="Putting 1½ at 1. Response: “Find 1, then half a step more.”", tools=[NL(0, 2, 2, D_y3)]),
        dict(intro="Find the difference between the longest and shortest shells.", point="★★ The longest shell is the X furthest right (1¾), the shortest is furthest left (¾); the difference is 1¾ − ¾ = 1 inch.",
             steps=["1. Longest: the X furthest right.", "2. Shortest: the X furthest left.", "3. Subtract."],
             tell="“Look at the ends of the data. Subtract the fractions.”", ell="Frame: “The difference is ___ − ___ = ___.”",
             tier2="Count quarter steps from ¾ to 1¾: 4 quarters.", watch="Writing 2½ (adding 1¾ + ¾). Response: “Difference means subtract. Count the quarter steps from ¾ to 1¾.”",
             tools=[NL(0, 2, 4, [TQ, "1 3/4"])]),
        dict(intro="Find the total flour in the ½-kg bags.", point="★★ Each X is one bag of ½ kg, so 4 bags are 4 × ½ = 4 halves = 2 kg.",
             steps=["1. Count the X's above ½: 4.", "2. Multiply: 4 × ½.", "3. 4/2 = 2 kg."],
             tell="“Each X is one bag of ½ kg.”", ell="Frame: “The total is ___ × ½ = ___ kg.”",
             tier2="Shade 4 halves on fraction bars.", watch="Writing 4 kg. Response: “Each bag is ½ kg, not 1 kg.”", tools=[FB(2, 4, "4 halves")]),
        dict(intro="Find how many more ribbons are ⅜ inch than ⅛ inch.", point="★★ How many more means compare: 4 X's above ⅜, 2 X's above ⅛.",
             steps=["1. Count the X's above ⅜: 4.", "2. Count the X's above ⅛: 2.", "3. Subtract: 4 − 2."],
             tell="“How many more means subtract the counts.”", ell="Frame: “___ ribbons is ___ more than ___.”",
             tier2="Count the eighths with a finger first.", watch="Subtracting the fractions (⅜ − ⅛). Response: “Count the X's in each column.”",
             tools=[NL(0, 1, 8, ["1/8", "3/8"])]),
        dict(intro="Find the total water in all 6 cups.", point="★★★ Each X is one cup of that amount, so add the value of every X.",
             steps=["1. Quarters: 2 × ¼ = ½.", "2. Halves: 3 × ½ = 1½.", "3. Ones: 1.", "4. Add: ½ + 1½ + 1 = 3."],
             tell="“Find the total of each column first. Then add the columns.”", ell="Frame: “The total of the ___ cups is ___.”",
             tier2="Fraction bars for each cup. Join them into wholes.", watch="Writing 6 (the number of cups). Response: “Add the amounts, not the cups.”",
             tools=[FB(4, 12, "6 cups in quarters"), NL(0, 3, 4)]),
        dict(intro="Share the water equally in 8 beakers.", point="★★★ Sharing equally: the total (4 liters) split into 8 equal parts.",
             steps=["1. Total: ¼ + ¼ = ½; 4 × ½ = 2; 2 × ¾ = 1½.", "2. Add: ½ + 2 + 1½ = 4 liters.", "3. Share: 4 ÷ 8 = ½ liter."],
             tell="“First find the total. Then share it equally.”", ell="Pre-teach “pour” and “share equally”. Frame: “Each beaker gets ___ liter.”",
             tier2="Give the total (4 liters); students only share it.", watch="Answering 4 liters. Response: “4 liters is all the water. Share it in 8.”",
             tools=[FB(2, 8, "4 liters in halves"), {"k": "equalgroups", "groups": 8, "each": "?", "total": 4, "answer": "1/2"}],
             reveals="Uses the total from a line plot to share equally (the CCSS beaker problem)."),
    ],
    "exit": [
        dict(intro="Count the bead strings that are ¾ inch long.", point="Each X is one string, so count the X's above ¾.",
             ell="Read aloud. Frame: “There are ___ X's above ¾.”", tier2="Allow a sticky note to cover the other columns.",
             watch="Writing ¾. Response: “That is the length. How many X's?”", reveals="Reads one column of a line plot.", tools=[NL(0, 2, 4, [TQ])]),
        dict(intro="Find the difference between the longest and shortest laces.", point="Difference: the right-most X (longest) minus the left-most X (shortest).",
             ell="Point to longest and shortest.", tier2="Allow a quarters fraction bar.",
             watch="Writing 6 (the number of X's). Response: “Use the numbers under the X's.”", reveals="Subtracts fractions from a line plot.",
             tools=[NL(0, 2, 4, [Q, "1 3/4"])]),
    ],
})
