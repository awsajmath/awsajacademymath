"""G2 · Understand the whole (support block lesson).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 4 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: circles, bars and grids cut into equal
parts, bars to shade up to the whole, and two same-size squares for the CCSS test item "Are the shaded parts the same
amount?" (Geometry test Q7, 2.G.A.3).
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step uses fraction
notation and any denominator (4/9 + 5/9 = 1: Grade 3-4). Every problem now uses halves, thirds and quarters of shapes
in words, no fraction notation (2.G.A.3: "describe the whole as two halves, three thirds, four fourths"). Same problem
types: all parts shaded, shade more to make the whole, which are 1 whole, the parts left, same amount true or false.
Core idea: when all the equal parts are shaded, it is the whole: 2 halves, 3 thirds, 4 quarters. No counting past 1."""
from defs._yb20 import (NC, BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, barsm, pies, gshape,
                        cparts, row, sq_split, poly)
from lessons import coins_svg

BAR = lambda d, k, w=260, h=112, write=False: barsm(d, k, n=1, w=w, h=h, write=write) if write else NC(barsm(d, k, n=1, w=w, h=h))
PIE = lambda d, k, r=64: pies(d, k, n=1, r=r)
GRID = lambda rows, cols, k, s=50: NC(gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k)))
NM = {2: "halves", 3: "thirds", 4: "quarters"}
ONE = lambda d: big(f'{BOX} {NM[d]} = 1 whole')
FB = lambda d, k: [{"k": "fractionbar", "den": d, "shaded": k}]

L = dict(
    id="G2_Understand_the_whole", warm_h=30, check_h=48,
    tools=["fractionbar", "shapes2d", "grid"],
    grade="Grade 2",
    title="Understand the whole",
    ican="I can say when all the equal parts make 1 whole: 2 halves, 3 thirds, 4 quarters.",
    ccss="2.G.A.3",
    wrm="WRM Year 3 · Spring Block 3 · Step 4",
    student_intro="In this lesson we will find 1 whole. When all the equal parts are shaded, we have 1 whole.",
    warm4=[
        dict(q=big("7 tens ="), a="70", slide="7 tens = ___", strand="Place value", when="fluency"),
        dict(q=big("83 − 35 ="), a="48", slide="83 − 35 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 25, 10])}</div>{big(f"{BOX} dirhams")}', a="85 dirhams",
             slide="Count the money: 50 dh, 25 dh, 10 dh.", strand="Money", when="last month"),
        dict(q=f'Count the sides.<div class="vis">{poly(5, r=54)}</div>{big(f"{BOX} sides")}', a="5 sides",
             slide="How many sides does a pentagon have?", strand="Shapes", when="last week"),
    ],
    prereq=[
        dict(q=f'Are the parts equal?<div class="vis">{cparts([0, 0.25, 0.6], r=48)}</div>{choices(["Yes", "No"])}', a="No", slide="Are the parts of the circle equal?"),
        dict(q=f'How many equal parts?<div class="vis">{BAR(4, 1, w=230, h=60)}</div>{big(f"{BOX} equal parts")}', a="4", slide="How many equal parts does the bar have?"),
        dict(q=f'1 of 2 equal parts is shaded. Circle the word.<div class="vis">{BAR(2, 1, w=230, h=60)}</div>{choices(["a half", "a third"])}', a="a half",
             slide="1 of 2 equal parts is shaded. Is it a half or a third?"),
    ],
    intro=dict(
        vocab=[("whole", "all the parts together"), ("equal parts", "parts that are the same size"),
               ("halves, thirds, quarters", "2, 3 or 4 equal parts")],
        svg=BAR(4, 4, w=360, h=70),
        rule="When all the equal parts are shaded, we have 1 whole: 2 halves, 3 thirds, 4 quarters.",
        stem="There are ___ equal parts. All ___ are shaded. ___ is 1 whole.",
    ),
    ido=[
        dict(prompt="All the parts are shaded. Complete.", svg=PIE(3, 3), work=ONE(3), a="3 thirds = 1 whole"),
        dict(prompt="1 quarter is shaded. Shade more parts to make 1 whole.", svg=GRID(2, 2, 1, s=70), work=fr(f"I shade {BOX} more quarters."),
             a="Shade 3 more. 1 quarter and 3 quarters make 1 whole."),
        dict(prompt="Circle all the ones that are 1 whole.", svg="", work=choices(["2 halves", "1 third", "4 quarters", "3 thirds", "2 quarters"]),
             a="2 halves, 4 quarters and 3 thirds"),
    ],
    wedo=[
        dict(prompt="Shade more parts to make 1 whole.", svg=BAR(4, 2, write=True), work=fr(f"{BOX} quarters and {BOX} quarters make 1 whole."),
             a="Shade 2 more. 2 quarters and 2 quarters make 1 whole."),
        dict(prompt="The circle is cut into thirds. 1 third is shaded. How many thirds are not shaded?", svg=PIE(3, 1), work=fr(f"{BOX} thirds"), a="2 thirds"),
        dict(prompt="A sandwich is cut into halves. Ali eats 1 half. How much is left?", svg=BAR(2, 1), work=choices(["1 half", "1 third", "1 whole"]), a="1 half"),
        dict(prompt="True or false? The shaded parts are the same amount.", svg=row(sq_split("quarters", 1, s=130), sq_split("strips", 1, s=130), gap=40),
             work=choices(["True", "False"]), a="True. Both squares are the same size. Each shows 1 quarter."),
    ],
    youdo=[
        dict(stars=1, prompt="All the parts are shaded. Complete.", svg=PIE(2, 2), work=ONE(2), a="2 halves = 1 whole"),
        dict(stars=1, prompt="Shade more parts to make 1 whole.", svg=BAR(3, 1, write=True), work=fr(f"I shade {BOX} more thirds."), a="Shade 2 more. 1 third and 2 thirds make 1 whole."),
        dict(stars=1, prompt="Circle all the ones that are 1 whole.", svg="", work=choices(["3 thirds", "1 half", "2 halves", "3 quarters", "4 quarters"]),
             a="3 thirds, 2 halves and 4 quarters"),
        dict(stars=2, prompt="Complete to make 1 whole.", svg="",
             work=fr(f"3 quarters and {BOX} quarter make 1 whole.") + fr(f"1 half and {BOX} half make 1 whole."), a="1 and 1 (1 quarter; 1 half)"),
        dict(stars=2, prompt="How many equal parts make 1 whole?", svg="", work=fr(f"{BOX} quarters = 1 whole") + fr(f"{BOX} thirds = 1 whole"), a="4 quarters; 3 thirds"),
        dict(stars=2, prompt="True or false? The shaded parts are the same amount.", svg=row(sq_split("quarters", 1, s=130), sq_split("thirds", 1, s=130), gap=40),
             work=choices(["True", "False"]), a="False. One is 1 quarter. One is 1 third."),
        dict(stars=3, prompt="A pizza is cut into thirds. 1 third has olives. How many thirds have no olives?", svg="", work=fr(f"{BOX} thirds"), a="2 thirds"),
        dict(stars=3, prompt="Faisal says, “4 quarters is less than 1 whole.” Is he right?", svg=BAR(4, 4),
             work=choices(["Yes", "No"]) + fr(f'4 quarters = {BOX} whole'), a="No. 4 quarters = 1 whole."),
    ],
    exit=[
        dict(prompt="All 3 parts are shaded. Complete.", svg=BAR(3, 3), work=ONE(3), a="3 thirds = 1 whole"),
        dict(prompt="1 half is shaded. How much more makes 1 whole?", svg=BAR(2, 1), work=choices(["1 half", "1 third", "2 halves"]), a="1 half"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 4 · Understand the whole (adapted: halves, thirds, quarters in words)"
L["guide_url"] = "https://drive.google.com/file/d/1ID7G249c8GiFSfo8gDQeG26YmXYbpAti/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When all the equal parts of a shape are shaded, it is 1 whole: 2 halves, 3 thirds, 4 quarters: “There are ___ equal parts. All ___ are shaded, so it is 1 whole.”</p>
<div class="dnm"><b>Do not miss:</b> when we shade more parts, the shape still has the same number of equal parts. Only the shaded parts grow, up to 1 whole.</div>
<h4>Key model</h4><p>One bar, circle or square split into 2, 3 or 4 equal parts; shade up to full.</p>
<h4>Avoid</h4><p>Fraction notation (1/4) and numerator / denominator: Grade 3 (3.NF.A.1). Parts other than halves, thirds and quarters. Counting past 1 whole.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: tens, subtract 2-digit numbers, money in dirhams, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equal parts: No.</li><li>Count the equal parts: 4.</li><li>1 of 2 equal parts is a half.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count the equal parts of a bar, run the instructional assistant pre-teach (shade 1 quarter at a time up to 4 quarters).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all the parts together</li><li><b>equal parts</b> = the same size</li><li><b>halves, thirds, quarters</b> = 2, 3 or 4 equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts? Are they all shaded?”</li><li>“How many more parts make the whole?”</li><li>“How many quarters make 1 whole?”</li></ul>
<h4>Routine</h4><p>Check equal parts, count all the parts, count the shaded parts, decide: 1 whole or not yet?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 thirds of a circle = 1 whole.</li><li>1 quarter shaded: shade 3 more.</li><li>Sort: 1 whole or not?</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the shaded parts only:</b> “How many parts does the whole have? Same number shaded?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the empty parts, B says the missing part. Both say “___ and ___ make 1 whole.”</p>
<h4>Watch for</h4><ul><li><b>Guesses the missing part:</b> “Count the empty parts.”</li><li><b>Thinks different shapes mean different amounts:</b> “Same square, 4 equal parts, 1 shaded: both are 1 quarter.”</li></ul>
<h4>If stuck</h4><p>Fold a paper strip; color, then count the white parts.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper strips, paper circles and squares to fold on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: all parts shaded = 1 whole; shade more to make 1. Leave the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 thirds = 1 whole. Shows: all equal parts make the whole.</li><li>1 half more makes 1 whole. Shows: finds the missing part of a whole.</li></ul>
<h4>Show call</h4><p>Show a bar in thirds, all shaded, and a bar in quarters, 3 shaded. “Which is 1 whole? How do you know?”</p>""",
    "Sheet": sheet_guide("“There are ___ equal parts. All ___ are shaded, so it is 1 whole.” “I need ___ more parts to make 1 whole.”",
                         "Paper strips, circles and squares to fold, colored pencils."),
}
L["warm_guide"] = warm_guide(["tens", "subtract 2-digit numbers", "money in dirhams", "shapes"],
                             "Read the boxes aloud. Have ten rods, plain dirham coins and a pentagon shape.")
L["learn_guide"] = _gd(intro="In this lesson we will find 1 whole. When all the equal parts are shaded, we have 1 whole.",
    point="A shape cut into 4 equal parts has 4 quarters. When all 4 are shaded, we have the whole shape: 4 quarters is 1 whole.",
    ell="Pre-teach 3 words. Gesture “whole”: arms in a big circle. Chorus: “4 quarters make 1 whole.”",
    student="“There are ___ equal parts. All ___ are shaded. ___ is 1 whole.”",
    tier2="Shade a 4-part strip one part at a time: 1 quarter, 2 quarters, 3 quarters, 4 quarters. Stop: “All parts shaded: 1 whole.”",
    watch="Students who say 1 whole after shading 3 of 4. Response: “Is any part still white? Count again.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we check the parts are equal.", point="Halves, thirds and quarters need equal parts. These parts are different sizes.",
             ell="Forced choice: “equal or not equal?”", tier2="Lay one part over another.", watch="Circling Yes (3 parts). Response: “Same size?”",
             stuck="Gate: fold paper circles into equal parts first."),
        dict(intro="In this problem we count the equal parts.", point="The bar has 4 equal parts: they are quarters.",
             ell="Frame: “There are ___ equal parts.”", tier2="Touch and count.", watch="Writing 1 (the shaded part). Response: “Count ALL the parts.”", tools=FB(4, 1)),
        dict(intro="In this problem we name a half.", point="1 of 2 equal parts is a half.",
             ell="Point: 2 equal parts, 1 shaded: a half.", tier2="Fold a paper strip in 2.", watch="Circling a third. Response: “How many equal parts? 2 parts: halves.”", tools=FB(2, 1)),
    ],
    "ido": [
        dict(intro="In this problem we see a whole circle shaded.", point="3 equal parts, all 3 shaded: 3 thirds is all of the circle, so 3 thirds is 1 whole.",
             steps=["Count all the parts: 3.", "Count the shaded parts: 3.", "All shaded: 3 thirds is 1 whole."],
             say="“Are all the parts shaded?”", student="“3 thirds is 1 whole.”",
             ell="Chorus: “All parts shaded: 1 whole.”", tier2="3 third pieces fill a paper circle.",
             watch="Saying 3 wholes. Response: “Is it 1 circle or 3 circles?”", tools=FB(3, 3)),
        dict(intro="In this problem we shade to make 1 whole.", point="4 equal parts in the whole. 1 is shaded. 3 more make all 4: 1 quarter and 3 quarters make 1 whole.",
             steps=["Count all the parts: 4.", "Count the shaded parts: 1.", "Count the white parts: 3. Shade them.", "Write 3."],
             say="“How many more parts to complete the whole?”", student="“I need 3 more quarters to make 1 whole.”",
             ell="Frame: “I need ___ more parts.”", tier2="Count on from 1 to 4 on fingers.",
             watch="Writing 4 (all the parts). Response: “1 is already shaded. How many are white?”", tools=FB(4, 1)),
        dict(intro="In this problem we find the ones that are 1 whole.", point="It is 1 whole when all the parts are there: 2 halves, 3 thirds, 4 quarters.",
             steps=["Read each card.", "All the parts? Circle it.", "Check every card."],
             say="“How many halves make a whole? How many thirds? How many quarters?”", student="“4 quarters is 1 whole because there are 4 quarters in a whole.”",
             ell="Forced choice per card: “whole or not whole?”", tier2="Build each one with folded paper strips.",
             watch="Circling 2 quarters. Response: “How many quarters make a whole? 2 or 4?”"),
    ],
    "wedo": [
        dict(intro="In this problem we shade to make 1 whole.", point="4 parts in the whole. 2 shaded, 2 white: 2 quarters and 2 quarters make 1 whole.",
             steps=["Count the white parts: 2.", "Shade them.", "Write 2 and 2."],
             ell="Partners: A shades, B writes. Frame: “___ and ___ make 1 whole.”", tier2="Count the white parts with a finger.",
             watch="Writing 4. Response: “How many are white?”", tools=FB(4, 2)),
        dict(intro="In this problem we find the thirds that are not shaded.", point="The whole is 3 thirds. 1 third is shaded, so 2 thirds are not.",
             steps=["The whole is 3 thirds.", "1 third is shaded.", "Count the white parts: 2 thirds."],
             ell="Frame: “1 third and ___ thirds make 1 whole.”", tier2="Fold a paper circle in 3. Color 1.",
             watch="Writing 3. Response: “Is the shaded third left?”", tools=FB(3, 1)),
        dict(intro="In this problem Ali eats half a sandwich.", point="The whole sandwich is 2 halves. Ali eats 1 half, so 1 half is left.",
             steps=["The whole is 2 halves.", "Ali eats 1 half.", "1 half is left."],
             ell="Pre-teach “left”: what is still there.", tier2="Fold a paper sandwich in 2; take 1 half away.",
             watch="Circling 1 whole. Response: “Ali ate part of it. Is all of it left?”", tools=FB(2, 1)),
        dict(intro="In this problem we compare two shaded parts.", point="Both squares are the same size and cut into 4 equal parts. 1 part is shaded in each, so each is 1 quarter: the same amount.",
             steps=["Are the squares the same size?", "Count the equal parts in each: 4.", "1 shaded in each: 1 quarter and 1 quarter.", "Circle True."],
             say="“Different shape, same amount?”", student="“True. Both are 1 quarter of the same square.”",
             ell="Frame: “Both are ___.”", tier2="Cut two paper squares. Fold one in 4 strips, one in 4 small squares. Lay the parts on top.",
             watch="Circling False because the parts look different. Response: “Same whole, 4 equal parts each. Is 1 part the same amount?”"),
    ],
    "youdo": [
        dict(intro="Complete for the circle.", point="2 parts, both shaded: 2 halves is 1 whole.",
             steps=["1. Count all the parts.", "2. Count the shaded parts.", "3. All shaded? It is 1 whole."],
             tell="“All parts shaded is 1 whole.”", ell="Frame: “2 halves is ___ whole.”",
             tier2="2 half pieces cover a paper circle.", watch="Writing 2 wholes. Response: “One circle: 1 whole.”", tools=FB(2, 2)),
        dict(intro="Shade to make 1 whole.", point="3 parts in the whole. 1 shaded, so 2 more: 1 third and 2 thirds make 1 whole.",
             steps=["1. Count the white parts.", "2. Shade them.", "3. Write how many you shaded."],
             tell="“The bar still has 3 parts.”", ell="Frame: “I shade ___ more thirds.”",
             tier2="Count on from 1 to 3.", watch="Writing 3. Response: “1 is already shaded.”", tools=FB(3, 1)),
        dict(intro="Circle all the ones that are 1 whole.", point="All the parts: 2 halves, 3 thirds, 4 quarters.",
             steps=["1. Read each card.", "2. All the parts? Circle it.", "3. Check all 5 cards."],
             tell="“There is more than one answer.”", ell="Forced choice: “whole or not whole?”",
             tier2="Fold a strip for each card.", watch="Circling 3 quarters. Response: “How many quarters make a whole?”"),
        dict(intro="Complete to make 1 whole.", point="Count how many more parts make the whole.",
             steps=["1. 3 quarters and what make 4 quarters? Write 1.", "2. 1 half and what make 2 halves? Write 1."],
             tell="“How many parts make the whole?”", ell="Frame: “___ and ___ make 1 whole.”",
             tier2="Draw a bar for each.", watch="Writing 4. Response: “3 are there already. How many more?”", tools=FB(4, 3)),
        dict(intro="How many parts make 1 whole?", point="4 quarters make 1 whole. 3 thirds make 1 whole.",
             steps=["1. Quarters: 4 equal parts. Write 4.", "2. Thirds: 3 equal parts. Write 3."],
             tell="“Quarters: 4 parts. Thirds: 3 parts.”", ell="Frame: “___ quarters make 1 whole.”",
             tier2="Fold one strip in 4 and one in 3.", watch="Writing 1. Response: “How many parts does the whole have?”", tools=FB(4, 4)),
        dict(intro="True or false: are the shaded parts the same amount?", point="Same square, but one is cut into 4 parts and one into 3: 1 quarter and 1 third are not the same amount.",
             steps=["1. Count the parts in each square.", "2. Name each shaded part.", "3. Same? Circle."],
             tell="“Count the equal parts first.”", ell="Frame: “One is ___. One is ___.”",
             tier2="Lay the shaded parts on top of each other.", watch="Circling True (1 part each). Response: “Is 1 of 3 the same as 1 of 4?”",
             reveals="Judges equal shares of the same whole."),
        dict(intro="Find the thirds with no olives.", point="The whole pizza is 3 thirds. 1 third has olives, so 2 thirds have none.",
             steps=["1. The whole is 3 thirds.", "2. 1 third has olives.", "3. 1 and 2 make 3: write 2."],
             tell="“Draw a circle in 3 parts if it helps.”", ell="Pre-teach “no olives”.",
             tier2="Fold a paper circle in 3.", watch="Writing 3. Response: “Does the olive third count?”", reveals="Finds the missing part of a whole in a story.", tools=FB(3, 1)),
        dict(intro="Decide if Faisal is right.", point="4 quarters is all 4 parts: 1 whole, not less.",
             steps=["1. Count the parts: 4.", "2. Count the shaded: 4.", "3. All shaded: 1 whole. Circle No."],
             tell="“Is any of the bar white?”", ell="Frame: “No. 4 quarters is ___ whole.”",
             tier2="Color all 4 parts of a strip.", watch="Saying Yes (4 is small). Response: “Is any part missing?”", reveals="Knows 4 quarters is 1 whole.", tools=FB(4, 4)),
    ],
    "exit": [
        dict(intro="Complete.", point="3 thirds = 1 whole.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 1 or 4. Note it for tomorrow.", reveals="All the equal parts are 1 whole."),
        dict(intro="Find how much more makes 1 whole.", point="1 half and 1 half make 1 whole.", ell="Read the task aloud once.", tier2="Bar on the sheet; no prompting.",
             watch="Circling 2 halves. Note it for tomorrow.", reveals="Finds the missing part to 1 whole."),
    ],
})
# the CCSS test item (true or false: same amount?) stays on the main sheet; the sandwich story goes last (Extra Practice)
L["wedo"][2], L["wedo"][3] = L["wedo"][3], L["wedo"][2]

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, BUN, FB, PWM, MONEY, COL, SH2  # noqa: E402


def _all(d):
    return S([f"Fold a paper strip into {d} equal parts.", f"Color every part: {d} out of {d}.", "The whole strip is colored: 1 whole."],
             [f"Draw a bar in {d} equal parts. Shade them all."], f"“{d} {NM[d]} is 1 whole.”", [FB(d, d)])


def _more(n, d):
    m = d - n
    return S([f"Fold a strip into {d} equal parts. Color {n}.", f"Count the parts still white: {m}.", f"{n} and {m} {NM[d]} make 1 whole."],
             [f"Draw a bar in {d} parts. Shade {n}. Shade the rest in another color: {m}."], f"“{n} and {m} make {d}: the whole.”", [FB(d, n), PWM(d, [n, "?"], answer=m)])


sup(L, {
    "prereq": [
        S(["Cut out the parts. Lay one on top of another.", "They do not match: not equal."], ["Draw the shape. Measure each part with a ruler."], "“Equal parts match exactly.”",
          [FB(3, 0)]),
        S(["Fold a strip into 4 equal parts.", "Count the parts: 4."], ["Draw a bar in 4 parts. Number them 1 to 4."], "“4 equal parts: quarters.”", [FB(4, 1)]),
        S(["Fold a strip in 2. Color 1 part.", "1 of 2 equal parts: a half."], ["Draw a bar in 2 parts. Shade 1."], "“2 equal parts are halves. 1 of them is a half.”", [FB(2, 1)]),
    ],
    "ido": [_all(3), _more(1, 4),
            S(["Fold strips into 2, 3 and 4 equal parts. Shade every part of each.", "2 halves, 3 thirds, 4 quarters: every part shaded."],
              ["Draw a bar for each card. Circle the bars that are full."], "“All the parts: 1 whole.”", [FB(2, 2), FB(4, 4), FB(3, 3)])],
    "wedo": [_more(2, 4),
             S(["Fold a paper circle into 3 parts. Color 1.", "The rest is 2 parts: 2 thirds."], ["Draw a circle in 3 parts. Shade 1. Count the white parts."], "“1 third and 2 thirds make 1 whole.”",
               [FB(3, 1), PWM(3, [1, "?"], answer=2)]),
             S(["Cut 2 same-size paper squares. Fold each into 4 equal parts a different way.", "Cut out 1 part of each. Lay them on top: the same amount."],
               ["Draw both squares. Shade 1 quarter of each."], "“Same-size wholes, 1 quarter each: the same amount.”", [FB(4, 1, bars=2), SH2(["square"])]),
             S(["Fold a paper sandwich in 2.", "Take 1 half away: 1 half is left."], ["Draw a bar in 2 parts. Cross out 1."], "“2 halves make the whole. 1 half is eaten, 1 half is left.”",
               [FB(2, 1)])],
    "youdo": [_all(2), _more(1, 3),
              S(["Fold strips into 2, 3 and 4 equal parts. Shade the parts on each card.", "3 thirds, 2 halves, 4 quarters: every part shaded."],
                ["Draw a bar for each card. Circle the bars that are full."], "“All the parts: 1 whole.”", [FB(3, 3), FB(2, 2), FB(4, 4)]),
              S(["Fold a strip in 4. Color 3. 1 part is white: 1 quarter.", "Fold a strip in 2. Color 1. 1 part is white: 1 half."],
                ["Draw both bars. Shade the given parts. Count the white parts."], "“Count the parts left to make 1 whole.”", [FB(4, 3), FB(2, 1)]),
              S(["Fold one strip in 4 and one in 3.", "Count the parts: 4 quarters, 3 thirds."], ["Draw both bars. Number the parts."], "“4 quarters is 1 whole. 3 thirds is 1 whole.”",
                [FB(4, 4), FB(3, 3)]),
              S(["Fold one square in 4 and one in 3. Cut out 1 part of each.", "Lay them on top: the third is bigger."], ["Draw both. Shade 1 part of each. Compare."],
                "“1 quarter and 1 third are not the same amount.”", [FB(4, 1), FB(3, 1)]),
              S(["Fold a paper pizza in 3. Put olives on 1 part.", "Count the parts with no olives: 2."], ["Draw a circle in 3 parts. Shade 1. Count the white parts."],
                "“The whole is 3 thirds. 2 thirds have no olives.”", [FB(3, 1)]),
              S(["Fold a strip into 4 parts. Color all 4.", "The whole strip is colored: 1 whole, not less."], ["Draw a bar in 4 parts. Shade all 4."], "“4 quarters is 1 whole.”",
                [FB(4, 4)])],
    "exit": [_all(3), _more(1, 2)],
})

warm(L, [
    W("In this box we find 7 tens.", ["7 rods of 10.", "Count in 10s: 10, 20 ... 70.", "Write 70."], "7 tens is 70.", "Frame: “7 tens is ___.”",
      "Give 7 rods of 10.", "Writing 7 or 17. Response: “7 rods of 10. Count in 10s.”", [BUN(70)],
      S(["Lay out 7 rods. Count in 10s: 70."], ["Draw 7 sticks. Write 10, 20 ... 70."], "“7 tens is 70.”", [BUN(70)])),
    W("In this box we subtract 35 from 83.", ["Ones: 3 take 5? Not enough.", "Exchange 1 ten: 13 − 5 = 8.", "Tens: 7 − 3 = 4. Write 48."],
      "When there are not enough ones, exchange 1 ten for 10 ones.", "Frame: “I exchange 1 ten for 10 ones.”", "Build 83 with base 10.",
      "Writing 52 (5 − 3). Response: “We take 5 from 3: not enough. Exchange.”", [COL("-", 83, 35)],
      S(["Build 83. Swap 1 rod for 10 cubes.", "Take away 3 rods and 5 cubes. 48 is left."], ["Draw 8 sticks and 3 dots. Cross out 1 stick, draw 10 dots."],
        "“Not enough ones: exchange a ten.”", [BUN(83), COL("-", 83, 35)])),
    W("In this box we count the money.", ["Start with 50.", "Count on: 75, 85.", "Write 85 dirhams."], "Count the biggest coins first, then count on.",
      "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.", "Writing 3 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[50, 25, 10])],
      S(["Lay out 50, 25 and 10 dh.", "Count on: 50, 75, 85."], ["Draw the coins. Jump on a number line: 50, 75, 85."], "“Big coins first. Count on.”",
        [MONEY(coins=[50, 25, 10]), NL(0, 90, 5, labels=[0, 50, 75, 85], marks=[50, 75, 85])])),
    W("In this box we count the sides of a pentagon.", ["Put a dot on one side.", "Count each side once.", "Stop at the dot: 5."], "A pentagon has 5 straight sides.",
      "Frame: “A pentagon has ___ sides.”", "Trace each side of a pentagon card with a finger.", "Counting a side twice. Response: “Mark where you start.”",
      [SH2(["pentagon"])],
      S(["Make a pentagon with 5 straws. Count the straws."], ["Draw a pentagon. Check off each side."], "“5 sides: a pentagon.”", [SH2(["pentagon"])])),
])

# Off-grade audit (27 Nov): restored and adapted (Tim: "as long as it does not add to our CCSS gaps"): halves, thirds and
# quarters in words (2.G.A.3), back on the Grade 2 calendar (qa/OFFGRADE_27nov.md, "Restored and adapted").

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The fraction bar first, then partition (equal parts make the whole), then paper folding.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "digits": 70}],
        [{"k": "column", "op": "-", "a": 83, "b": 35}, {"k": "bundles", "tens": 8, "ones": 3}, {"k": "base10", "a": 83, "b": 35, "op": "-"}],
        [{"k": "coins", "coins": [50, 25, 10]}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 50, 75, 85], "marks": [50, 75, 85]}, {"k": "pvchart", "digits": 50}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 3, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 0}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 0, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 3, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 2, "line": True}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2, "line": True}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 1, "bars": 2}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 2, "line": True}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 3, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 4}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 4}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4, "line": True}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 3, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3, "line": True}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "digits": 70}], {"k": "bundles", "tens": 7, "ones": 0}),
        ([{"k": "base10", "a": 83, "b": 35, "op": "-"}, {"k": "pvchart", "digits": 83}], {"k": "bundles", "tens": 8, "ones": 3}),
        ({"k": "coins", "coins": [50, 25, 10]}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 50, 75, 85], "marks": [50, 75, 85]}),
        ({"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "dots"}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 3, "shaded": 0}, [{"k": "partition", "shape": "rectangle", "parts": 3, "shade": 0}, {"k": "fractionbar", "den": 3, "shaded": 0}]),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "fractionbar", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "ido": [
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3, "line": True}, {"k": "fractionbar", "den": 3, "shaded": 3}], {"k": "fractionbar", "den": 3, "shaded": 3}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}, {"k": "cube", "towers": [4, 1]}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 2, "line": True}, {"k": "fractionbar", "den": 2, "shaded": 2}], {"k": "fractionbar", "den": 2, "shaded": 2}),
    ],
    "wedo": [
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2, "line": True}, {"k": "cube", "towers": [4, 2]}], {"k": "fractionbar", "den": 4, "shaded": 2}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "partwhole", "whole": 3, "parts": [1, "?"], "answer": 2}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}], {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 2}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "fractionbar", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "youdo": [
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 2, "line": True}, {"k": "fractionbar", "den": 2, "shaded": 2}], {"k": "fractionbar", "den": 2, "shaded": 2}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}, {"k": "cube", "towers": [3, 1]}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3, "line": True}, {"k": "fractionbar", "den": 3, "shaded": 3}], {"k": "fractionbar", "den": 3, "shaded": 3}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3, "line": True}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4, "line": True}, {"k": "fractionbar", "den": 4, "shaded": 4}], {"k": "fractionbar", "den": 4, "shaded": 4}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4, "line": True}, {"k": "fractionbar", "den": 4, "shaded": 4}], {"k": "fractionbar", "den": 4, "shaded": 4}),
    ],
    "exit": [
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3, "line": True}, {"k": "fractionbar", "den": 3, "shaded": 3}], {"k": "fractionbar", "den": 3, "shaded": 3}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "cube", "towers": [2, 1]}], {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 83 − 35 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'bundles', 'tens': 8, 'ones': 3}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dirhams', '85 dirhams', '95 dirhams'], answer='85 dirhams', correct_when='Points to or taps 85 dirhams: 85 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts of the circle equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='1 of 2 equal parts is shaded: show the card, a half or a third?', choices=['a half', 'a third'], answer='a half', correct_when='Shows a half: a half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='3 thirds', correct_when='Points to or taps 3 thirds: 3 thirds = 1 whole', tool={'k': 'fractionbar', 'den': 3, 'shaded': 3}),
        dict(mode='build', prompt='Use the fraction bars to show more parts to make 1 whole.', correct_when='Builds it: Shade 3 more. 1 quarter and 3 quarters make 1 whole.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='point', prompt='Point to all the ones that are 1 whole.', correct_when='Points to 2 halves, 4 quarters and 3 thirds', tool={'k': 'fractionbar', 'den': 2, 'shaded': 2}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use the fraction bars to show more parts to make 1 whole.', correct_when='Builds it: Shade 2 more. 2 quarters and 2 quarters make 1 whole.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Both squares are the same size. Each shows 1 quarter.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1, 'bars': 2}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 half', '2 halves'], answer='1 half', correct_when='Points to or taps 1 half: 1 half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 half', '2 halves'], answer='2 halves', correct_when='Points to or taps 2 halves: 2 halves = 1 whole', tool={'k': 'fractionbar', 'den': 2, 'shaded': 2}),
        dict(mode='build', prompt='Use the fraction bars to show more parts to make 1 whole.', correct_when='Builds it: Shade 2 more. 1 third and 2 thirds make 1 whole.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='point', prompt='Point to all the ones that are 1 whole.', correct_when='Points to 3 thirds, 2 halves and 4 quarters', tool={'k': 'fractionbar', 'den': 3, 'shaded': 3}),
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): 1 and 1 (1 quarter; 1 half)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 and ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 4 quarters; 3 thirds', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. One is 1 quarter. One is 1 third.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 4 quarters = 1 whole.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='3 thirds', correct_when='Points to or taps 3 thirds: 3 thirds = 1 whole', tool={'k': 'fractionbar', 'den': 3, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 half', '2 halves'], answer='1 half', correct_when='Points to or taps 1 half: 1 half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
})
