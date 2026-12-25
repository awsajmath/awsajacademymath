"""G5 · Fraction line plots. Custom CCSS lesson (Our supplement, W25): 5.MD.B.2.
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
        dict(q=f'<p class="big">⅔ of 12 = {SBOX}</p>', a="8", slide="⅔ of 12 = ___", strand="Fractions", when="last month", calc=True),
        dict(q=f'Round 6,750 to the nearest thousand.<p class="big">{BOX}</p>', a="7,000", slide="Round 6,750 to the nearest thousand.", strand="Place value", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Write the fraction at the X.<div class="vis">{fplot(0, 1, 4, [TQ], rows=1, label_all=False, what="Length", unit="inches")}</div>'
               f'<p class="frame">{BOX} inch</p>', a="¾ inch", slide="Write the fraction at the X. The line goes from 0 to 1 in quarters."),
        dict(q=f'Add.<div class="vis">{vstack(eq_row(["¼ + ¼ + ¼"], fs=34), eq_row(["=", None], bw=86, bh=56, fs=34), gap=6)}</div>', a="¾", slide="¼ + ¼ + ¼ = ___"),
        dict(q=f'Complete.<div class="vis">{vstack(eq_row(["½ ="], fs=34), eq_row([None, "eighths"], bw=86, bh=56, fs=30), gap=6)}</div>', a="4 (4 eighths)", slide="½ = ___ eighths"),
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
             a="¼: 1 X; ½: 2 X; ¾: 3 X; 1: 1 X"),
        dict(wide=True, prompt="Find the total water in the ½-liter cups.", svg=ans_side(fplot(0, 1, 4, D_i3, ring=H, what="Water in cups", unit="liters"), "liters"),
             work="", a="3 × ½ = 1½ liters"),
    ],
    wedo=[
        dict(wide=True, prompt="Count the ribbons that are ⅝ inch long.", svg=ans_side(fplot(0, 1, 8, D_w1, what="Ribbon length", unit="inches", fixed=True), "ribbons"),
             work="", a="3 ribbons"),
        dict(wide=True, prompt="Draw an X for each bean plant height.", svg=make(D_w2, 0, 2, 2, "Bean plant height", "inches", side=True), work="",
             a="½: 1 X; 1: 2 X; 1½: 3 X; 2: 1 X"),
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
             a="½: 2 X; 1: 1 X; 1½: 3 X"),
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

L["guide_src"] = "Our custom guide (Guide D format) · 5.MD.B.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A line plot shows data on a fraction number line: “Each X is one piece of data.” We count X's and add or subtract the fractions to answer questions.</p>
<div class="dnm"><b>Do not miss:</b> an X means one thing (one crayon, one cup), not one inch. The fraction under the X is its measure. To find a total, multiply: 3 X's at ½ is 3 × ½.</div>
<h4>Key model</h4><p>A number line split in halves, quarters or eighths, the label under it with the unit, and one blue X for each piece of data. A red ring marks the column to count.</p>
<h4>Avoid</h4><p>Reading the number of X's as the measure. Putting X's between the tick marks.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, volume, fractions, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find ¾ on a number line in quarters.</li><li>Add unit fractions: ¼ + ¼ + ¼ = ¾.</li><li>Equivalent fractions: ½ = 4 eighths.</li></ul>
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
L["warm_guide"] = warm_guide(["multiply", "volume", "fractions", "place value"],
                             "Allow a multiplication chart for box 1. Box 2: “1 layer, then the layers”. Box 3: “Find one third, then take 2.” Box 4: a number line 6,000 to 7,000.")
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
             tier2="Shade 3 parts of a quarters fraction bar.", watch="Writing 3 twelfths (adding the denominators). Response: “The parts stay quarters.”",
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
             watch="Drawing X's between tick marks. Response: “Put the X right above its tick mark.”", tools=[NL(0, 1, 4, D_i2)]),
        dict(intro="We find the total water in the ½-liter cups.", point="3 cups of ½ liter: 3 × ½ = 1½.",
             steps=["Count the X's above ½: 3.", "Each one is ½ liter.", "3 × ½ = 3 halves = 1½ liters."],
             say="“3 cups. Each has ½ liter.”", student="“The total is 3 × ½ = 1½ liters.”",
             ell="Gesture pouring 3 cups into one pitcher. Frame: “The total is ___ × ___ = ___.”",
             tier2="Shade 3 halves on fraction bars: 1 whole and ½.", watch="Writing 3 liters. Response: “Is each cup 1 liter? No, ½ liter.”",
             tools=[FB(2, 3, "3 halves"), NL(0, 2, 2, [H, 1, "1 1/2"])]),
    ],
    "wedo": [
        dict(intro="We read a line plot in eighths.", point="Find ⅝: 5 small steps from 0.",
             steps=["Count 5 eighths from 0.", "Count the X's above ⅝: 3."],
             ell="Partners: A points to ⅝, B says “There are ___ X's above ⅝.”", tier2="Count the eighths aloud with a finger.",
             watch="Counting the X's above 4 eighths. Response: “Count the steps again: 1, 2, 3, 4, 5 eighths.”", tools=[NL(0, 1, 8, ["5/8"])]),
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
             steps=["Count the X's above ¼: 4.", "4 × ¼ = 4 quarters.", "4 quarters = 1 liter."],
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
             tier2="Cross off each X as you count it.", watch="Counting the tick marks (5). Response: “Count the X's, not the marks on the line.”",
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
             steps=["1. Count the X's above ½: 4.", "2. Multiply: 4 × ½.", "3. 4 halves = 2 kg."],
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


def EX(sec, i):
    """the problem's own pre-loaded tools (already in its note)."""
    m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(L[sec][i].get("guide", "")))
    return _json.loads(_html.unescape(m.group(1))) if m else []


LP = lambda lo, hi, den, data, title: {"k": "lineplot", "from": lo, "to": hi, "den": den, "data": list(data), "title": title}
_sup(L, {
    "prereq": [
        (EX("prereq", 0), ["Fold a paper strip into 4 equal parts. Lay it under the line.", "Count the parts from 0 to the X: 3.", "3 of 4 parts: three quarters."], ["Draw the line 0 to 1 with 4 equal jumps.", "Count the jumps to the X: 3."], "“The line is cut into quarters. The X is 3 quarters from 0.”"),
        (EX("prereq", 1), ["Take 3 quarter pieces of a fraction circle.", "Put them together: 3 quarters."], ["Shade 3 parts of a bar in 4 parts."], "“We count the quarters. The size stays a quarter.”"),
        (EX("prereq", 2), ["Lay a ½ strip on an eighths strip.", "Count the eighths under it: 4."], ["Draw a bar in 8 parts. Shade half: 4 parts."], "“Each half is cut into 4 eighths.”"),
    ],
    "ido": [
        ([LP(1, 3, 4, D_i1, "Crayon length (inches)")] + EX("ido", 0), ["Line up 9 paper crayons by length on a floor number line.", "Point to 2 inches.", "Count the crayons there: 3."], ["Ring the column above 2.", "Count the X's: 3."], "“One X is one crayon. The number under it is its length.”"),
        ([LP(0, 1, 4, [], "Leaf length (inches)")] + EX("ido", 1), ["Give each leaf card to a student.", "Each student puts a sticky note X above the card's fraction.", "Cross off each card."], ["Draw one X for each card.", "Stack the X's in a column."], "“One leaf, one X, above its length.”"),
        ([LP(0, 1, 4, D_i3, "Water in cups (liters)")] + EX("ido", 2), ["Pour ½ liter into 3 cups.", "Pour them into 1 pitcher: 1½ liters."], ["Draw 3 half bars.", "2 halves make 1 whole, plus ½: 1½."], "“3 cups of ½ liter is 3 halves: 1 and a half liters.”"),
    ],
    "wedo": [
        ([LP(0, 1, 8, D_w1, "Ribbon length (inches)")] + EX("wedo", 0), ["Lay an eighths strip under the line.", "Count 5 eighths from 0.", "Count the X's above it: 3."], ["Mark 0, 1 eighth ... 5 eighths.", "Ring the column at 5 eighths."], "“5 eighths is 5 small steps from 0.”"),
        ([LP(0, 2, 2, [], "Bean plant height (inches)")] + EX("wedo", 1), ["Hand out the 7 cards.", "Each student puts a sticky note X above the card's height."], ["Draw an X for each card.", "Check: 7 cards, 7 X's."], "“Count the cards and the X's: they must match.”"),
        ([LP(0, 2, 4, D_w3, "Sand in bags (kg)")] + EX("wedo", 2), ["Put a finger on the X furthest left (½) and furthest right (1½).", "Count the quarter steps between: 4 quarters = 1."], ["Draw a jump from ½ to 1½ on the line.", "Label it 1 kg."], "“The difference is the jump from the lightest to the heaviest.”"),
        ([LP(0, 1, 4, D_w4, "Juice in bottles (liters)")] + EX("wedo", 3), ["Fill 4 bottles with ¼ liter each.", "Pour them into a 1 liter pitcher: full."], ["Shade 4 quarters of a bar: 1 whole."], "“4 quarters make 1 whole liter.”"),
    ],
    "youdo": [
        ([LP(0, 2, 2, D_y1, "Paper strip length (inches)")] + EX("youdo", 0), ["Cover the other columns with a sticky note.", "Count the X's above 1: 3."], ["Ring the column above 1.", "Count the X's."], "“Each X is one strip.”"),
        ([LP(0, 1, 4, D_y2, "Water for a plant (liters)")] + EX("youdo", 1), ["Put a counter on each X.", "Count the counters: 7."], ["Cross off each X as you count it."], "“One X for each day: count all the X's.”"),
        ([LP(0, 2, 2, [], "Pencil length (inches)")] + EX("youdo", 2), ["Lay 6 paper pencils on a floor number line by length.", "Put an X above each one."], ["Draw an X for each card.", "Check: 6 cards, 6 X's."], "“One pencil, one X.”"),
        ([LP(0, 2, 4, D_y4, "Shell length (inches)")] + EX("youdo", 3), ["Put the shortest shell card (¾) and the longest (1¾) on a ruler.", "Count the quarter steps between: 4 = 1 inch."], ["Draw a jump from ¾ to 1¾.", "Label it 1 inch."], "“Longest minus shortest is the jump between them.”"),
        ([LP(0, 1, 4, D_y5, "Flour in bags (kg)")] + EX("youdo", 4), ["Put 4 half-kg bags together.", "2 halves make 1 kg: 2 kg in all."], ["Shade 4 halves: 2 wholes."], "“4 bags of ½ kg is 4 halves: 2 kg.”"),
        ([LP(0, 1, 8, D_y6, "Ribbon length (inches)")] + EX("youdo", 5), ["Make a tower of cubes for the X's above ⅜ (4) and above ⅛ (2).", "Compare the towers: 2 more."], ["Draw the 2 columns side by side.", "Ring the extra X's: 2."], "“How many more compares the number of X's.”"),
        ([LP(0, 1, 4, D_y7, "Water in cups (liters)")] + EX("youdo", 6), ["Give each cup its fraction strip: ¼, ¼, ½, ½, ½, 1.", "Join the strips into wholes.", "Count the wholes: 3."], ["Total each column: ½, 1½, 1.", "Add the columns: 3."], "“Add the amount of every X, column by column.”"),
        ([LP(0, 1, 4, D_y8, "Water in beakers (liters)")] + EX("youdo", 7), ["Pour all 8 beakers into one pitcher: 4 liters.", "Pour it back equally into 8 beakers.", "Each beaker gets ½ liter."], ["Total each column: ½, 2, 1½ = 4.", "Bar of 4 cut into 8 equal parts: ½ each."], "“First find the total, then share it equally.”"),
    ],
    "exit": [
        ([LP(0, 2, 4, D_e1, "Bead string length (inches)")] + EX("exit", 0), ["Cover the other columns.", "Count the X's above ¾."], ["Ring the column above ¾."], "“Each X is one bead string.”"),
        ([LP(0, 2, 4, D_e2, "Shoe lace length (feet)")] + EX("exit", 1), ["Put a finger on the left-most X (¼) and the right-most X (1¾).", "Count the quarter steps between: 6 quarters = 1½."], ["Draw a jump from ¼ to 1¾.", "Label it 1½ feet."], "“Longest minus shortest.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 7 × 8.", ["Think 7 × 4 = 28.", "Double it: 56.", "Write 56."],
       "7 groups of 8 is double 7 groups of 4.", "Frame: “7 times 8 is ___.”", "Multiplication chart: column 8, down to row 7.",
       "Writing 54 or 58. Response: “7 fours is 28. Double it.”", [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}],
       (["Make 7 rows of 8 counters.", "Count in 8s: 8, 16 ... 56."], ["Draw an array 7 rows of 8.", "Split it into two 7 × 4 arrays: 28 + 28."], "“7 × 8 is 7 equal groups of 8.”")),
    _W("In this box we count the cubes.", ["Count the cubes in 1 layer: 4 × 2 = 8.", "Count the layers: 2.", "8 + 8 = 16 cubes."],
       "Counting one layer and then the layers counts every cube once, even the hidden ones.", "Frame: “1 layer has ___ cubes. ___ layers: ___ cubes.”", "Build it with real cubes.",
       "Counting only the faces you see (fewer than 16). Response: “Some cubes are hidden. Count 1 layer, then the layers.”",
       [{"k": "volume", "l": 4, "w": 2, "h": 2, "layers": True, "unit": "cubes"}],
       (["Build a layer of 4 by 2 cubes: 8.", "Put a second layer on top: 16."], ["Draw the top layer as a 4 by 2 grid: 8.", "2 layers: 8 + 8."], "“Count 1 layer, then add the layers.”")),
    _W("In this box we find two thirds of 12.", ["Share 12 into 3 equal parts: 4.", "Take 2 parts: 2 × 4.", "Write 8."],
       "One third of 12 is 4, so two thirds is 2 lots of 4.", "Frame: “One third is ___. Two thirds is ___.”", "Bar model of 12 in 3 parts.",
       "Writing 4 (one third) or 24. Response: “How many thirds do we need?”",
       [{"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}, {"k": "fractionbar", "den": 3, "shaded": 2}],
       (["Take 12 counters.", "Share them into 3 equal groups: 4 each.", "Take 2 groups: 8."], ["Draw a bar of 12 in 3 equal parts.", "Shade 2 parts: 4 + 4."], "“Find one third first, then take 2.”")),
    _W("In this box we round 6,750 to the nearest thousand.", ["Find the thousands before and after: 6,000 and 7,000.", "Look at the hundreds: 7.", "Closer to 7,000."],
       "6,750 is past 6,500, the middle, so it is closer to 7,000.", "Frame: “6,750 is closer to ___.”", "Number line 6,000 to 7,000.",
       "Writing 6,000 or 6,800. Response: “Thousands only. Is it past 6,500?”",
       [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6750}],
       (["Show 6,750 with place value counters.", "Ask: 6 thousands or 7 thousands? 7 hundreds is more than 5."], ["Draw a line from 6,000 to 7,000 with 6,500 in the middle.", "Mark 6,750: past the middle."], "“Past the middle, so we round up to 7,000.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# lineplot numberline fractionbar datatable (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "volume", "l": 4, "w": 2, "h": 2, "layers": True, "unit": "cubes"}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [2, 4]}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}, {"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "barbuilder", "story": "⅔ of 12 =", "target": {"mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4, "k": "barmodel"}}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6750}, {"k": "zoomline", "n": "6750", "round": "1000"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "all", "marks": [0.75]}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}, {"k": "zoomline", "n": "0.75"}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "4/8", "show": "?", "answer": "4/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 4}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 4}],
    ],
    "ido": [
        [{"k": "lineplot", "from": 1, "to": 3, "den": 4, "data": ["1 1/2", "1 3/4", 2, 2, 2, "2 1/4", "2 1/2", "2 1/2", "2 3/4"], "title": "Crayon length (inches)"}, {"k": "numberline", "from": 1, "to": 3, "den": 4, "labels": "all", "marks": [2.0]}, {"k": "zoomline", "n": "2.0"}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": [], "title": "Leaf length (inches)"}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "all", "marks": [0.25, 0.5, 0.75, 1.0]}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", "3/4", 1], "title": "Water in cups (liters)"}, {"k": "numberline", "from": 0, "to": 2, "den": 2, "labels": "all", "marks": [0.5, 1.0, 1.5]}, {"k": "fractionbar", "den": 2, "shaded": 3, "label": "3 halves"}],
    ],
    "wedo": [
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "3/8", "3/8", "4/8", "4/8", "5/8", "5/8", "5/8", "7/8"], "title": "Ribbon length (inches)"}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "all", "marks": [0.625]}, {"k": "fractionbar", "den": 8, "shaded": 8, "bars": 1}],
        [{"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": [], "title": "Bean plant height (inches)"}, {"k": "numberline", "from": 0, "to": 2, "den": 2, "labels": "all", "marks": [0.5, 1.0, 1.5, 2.0]}, {"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}],
        [{"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/2", "3/4", "3/4", 1, "1 1/4", "1 1/4", "1 1/2"], "title": "Sand in bags (kg)"}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "all", "marks": [0.5, 1.5]}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/4", "1/4", "1/2", "1/2", "3/4"], "title": "Juice in bottles (liters)"}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4", "show": "?", "answer": "4/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 4, "label": "4 quarters"}],
    ],
    "youdo": [
        [{"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": ["1/2", "1/2", 1, 1, 1, "1 1/2", 2], "title": "Paper strip length (inches)"}, {"k": "numberline", "from": 0, "to": 2, "den": 2, "labels": "all", "marks": [1.0]}, {"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", "3/4", "3/4"], "title": "Water for a plant (liters)"}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "all", "marks": [0.25, 0.5, 0.75]}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}],
        [{"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": [], "title": "Pencil length (inches)"}, {"k": "numberline", "from": 0, "to": 2, "den": 2, "labels": "all", "marks": [0.5, 1.0, 1.5]}, {"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}],
        [{"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["3/4", 1, 1, "1 1/4", "1 1/2", "1 3/4"], "title": "Shell length (inches)"}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "all", "marks": [0.75, 1.75]}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/2", "1/2", "1/2", "1/2", "3/4", 1], "title": "Flour in bags (kg)"}, {"k": "numberline", "from": 0, "to": 2, "den": 2, "labels": "ends", "marks": [{"at": "4/2", "show": "?", "answer": "4/2"}]}, {"k": "fractionbar", "den": 2, "shaded": 4, "label": "4 halves"}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "1/8", "3/8", "3/8", "3/8", "3/8", "5/8", "7/8"], "title": "Ribbon length (inches)"}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "all", "marks": [0.125, 0.375]}, {"k": "fractionbar", "den": 8, "shaded": 8, "bars": 1}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", 1], "title": "Water in cups (liters)"}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "all", "marks": []}, {"k": "fractionbar", "den": 4, "shaded": 12, "label": "6 cups in quarters"}],
        [{"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", "1/2", "3/4", "3/4"], "title": "Water in beakers (liters)"}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "labels": "ends", "marks": [{"at": "8/2", "show": "?", "answer": "8/2"}]}, {"k": "fractionbar", "den": 2, "shaded": 8, "label": "4 liters in halves"}],
    ],
    "exit": [
        [{"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/2", "3/4", "3/4", "3/4", 1, "1 1/4", "1 1/2"], "title": "Bead string length (inches)"}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "all", "marks": [0.75]}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}],
        [{"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/4", "1/2", "1/2", 1, "1 1/4", "1 3/4"], "title": "Shoe lace length (feet)"}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "all", "marks": [0.25, 1.75]}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8}),
        ({"k": "volume", "l": 4, "w": 2, "h": 2, "layers": True, "unit": "cubes"}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "sharemat", "total": 12, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6750}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6750]}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "all", "marks": [0.75]}),
        ({"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}),
        ({"k": "fractionbar", "den": 8, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "4/8", "show": "?", "answer": "4/8"}]}),
    ],
    "ido": [
        ({"k": "lineplot", "from": 1, "to": 3, "den": 4, "data": ["1 1/2", "1 3/4", 2, 2, 2, "2 1/4", "2 1/2", "2 1/2", "2 3/4"], "title": "Crayon length (inches)"}, {"k": "numberline", "from": 1, "to": 3, "den": 4, "labels": "all", "marks": [2.0]}),
        ({"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": [], "title": "Leaf length (inches)"}),
        ({"k": "fractionbar", "den": 2, "shaded": 3, "label": "3 halves"}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", "3/4", 1], "title": "Water in cups (liters)"}),
    ],
    "wedo": [
        ({"k": "fractionbar", "den": 8, "shaded": 8, "bars": 1}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "3/8", "3/8", "4/8", "4/8", "5/8", "5/8", "5/8", "7/8"], "title": "Ribbon length (inches)"}),
        ({"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": [], "title": "Bean plant height (inches)"}),
        ({"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/2", "3/4", "3/4", 1, "1 1/4", "1 1/4", "1 1/2"], "title": "Sand in bags (kg)"}),
        ({"k": "fractionbar", "den": 4, "shaded": 4, "label": "4 quarters"}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/4", "1/4", "1/2", "1/2", "3/4"], "title": "Juice in bottles (liters)"}),
    ],
    "youdo": [
        ({"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": ["1/2", "1/2", 1, 1, 1, "1 1/2", 2], "title": "Paper strip length (inches)"}),
        ({"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", "3/4", "3/4"], "title": "Water for a plant (liters)"}),
        ({"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 2, "data": [], "title": "Pencil length (inches)"}),
        ({"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["3/4", 1, 1, "1 1/4", "1 1/2", "1 3/4"], "title": "Shell length (inches)"}),
        ({"k": "fractionbar", "den": 2, "shaded": 4, "label": "4 halves"}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/2", "1/2", "1/2", "1/2", "3/4", 1], "title": "Flour in bags (kg)"}),
        ({"k": "fractionbar", "den": 8, "shaded": 8, "bars": 1}, {"k": "lineplot", "from": 0, "to": 1, "den": 8, "data": ["1/8", "1/8", "3/8", "3/8", "3/8", "3/8", "5/8", "7/8"], "title": "Ribbon length (inches)"}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": ["1/4", "1/4", "1/2", "1/2", "1/2", 1], "title": "Water in cups (liters)"}),
        ({"k": "equalgroups", "groups": 8, "each": "?", "total": 4, "answer": "1/2"}, {"k": "fractionbar", "den": 2, "shaded": 8, "label": "4 liters in halves"}),
    ],
    "exit": [
        ({"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/2", "3/4", "3/4", "3/4", 1, "1 1/4", "1 1/2"], "title": "Bead string length (inches)"}),
        ({"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/4", "1/2", "1/2", 1, "1 1/4", "1 3/4"], "title": "Shoe lace length (feet)"}),
    ],
})
