"""G2 · Understand the whole (support block lesson).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 4 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: circles, bars, grids and hexagons cut
into equal parts, bars to shade up to the whole, part-whole models with stacked fractions, and two same-size squares
for the CCSS test item "Are the shaded parts the same amount?" (Geometry test Q7, 2.G.A.3).
Core idea (Guide D): when the numerator equals the denominator, the fraction is 1 whole; the parts that make the
whole add up to 1. Never grow the denominator when a part is added. No counting past 1 whole."""
from defs._yb20 import (NC, BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, cards2, barsm, pies, gshape,
                        cparts, hexparts, row, col, lab, pw, sq_split, poly, SFB)
from lessons import coins_svg

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
BAR = lambda d, k, w=260, h=112, write=False: barsm(d, k, n=1, w=w, h=h, write=write) if write else NC(barsm(d, k, n=1, w=w, h=h))
PIE = lambda d, k, r=64: pies(d, k, n=1, r=r)
GRID = lambda rows, cols, k, s=50: NC(gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k)))
ONE = lambda: big(f'{SFB} = 1 whole')
MAKE1 = lambda n, d: big(f'{n}/{d} + {SFB} = 1')
FB = lambda d, k: [{"k": "fractionbar", "den": d, "shaded": k}]
PW = lambda parts: [{"k": "partwhole", "whole": "1", "parts": parts}]

L = dict(
    id="G2_Understand_the_whole", warm_h=30, check_h=48,
    tools=["fractionbar", "partwhole", "counters", "grid"],
    grade="Grade 2",
    title="Understand the whole",
    ican="I can say when a fraction is 1 whole and find the parts that make 1 whole.",
    ccss="2.G.A.3, 3.NF.A.1",
    wrm="WRM Year 3 · Spring Block 3 · Step 4",
    student_intro="In this lesson we will find 1 whole. When all the equal parts are shaded, we have 1 whole.",
    warm4=[
        dict(q=big("10 × 7 ="), a="70", slide="10 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("83 − 35 ="), a="48", slide="83 − 35 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 25, 10])}</div>{big(f"{BOX} dirhams")}', a="85 dirhams",
             slide="Count the money: 50 dh, 25 dh, 10 dh.", strand="Money", when="last month"),
        dict(q=f'Count the sides.<div class="vis">{poly(5, r=54)}</div>{big(f"{BOX} sides")}', a="5 sides",
             slide="How many sides does a pentagon have?", strand="Shapes", when="last week"),
    ],
    prereq=[
        dict(q=f'Are the parts equal?<div class="vis">{cparts([0, 0.25, 0.6], r=48)}</div>{choices(["Yes", "No"])}', a="No", slide="Are the parts of the circle equal?"),
        dict(q=f'What fraction is shaded?<div class="vis">{BAR(5, 3, w=230, h=60)}</div>{FR(32)}', a="3/5", slide="What fraction is shaded?"),
        dict(q=f'Circle the numerator.<div class="vis">{xeq([(2, 7)], fs=44)}</div>{choices(["2", "7"])}', a="2", slide="2/7: which number is the numerator?"),
    ],
    intro=dict(
        vocab=[("whole", "all the parts together"), ("equal parts", "parts that are the same size"),
               ("denominator", "the bottom number: all the equal parts")],
        svg=col(BAR(4, 4, w=360, h=70), xeq([(4, 4), "=", "1 whole"], fs=46), gap=10),
        rule="When the numerator and the denominator are the same, the fraction is 1 whole.",
        stem="There are ___ equal parts. ___ parts are shaded. The fraction is ___.",
    ),
    ido=[
        dict(prompt="All the parts are shaded. Write the fraction.", svg=PIE(3, 3), work=ONE(), a="3/3 = 1 whole"),
        dict(prompt="Shade more parts to make 1 whole.", svg=GRID(3, 3, 4, s=56), work=MAKE1(4, 9), a="Shade 5 more. 4/9 + 5/9 = 1"),
        dict(prompt="Circle all the fractions that are 1 whole.", svg=cards2([(3, 3), (7, 9), (4, 4), (8, 8), (1, 6)], fs=40, write=False, ch=124),
             work="", a="3/3, 4/4 and 8/8"),
    ],
    wedo=[
        dict(prompt="Shade more parts to make 1 whole.", svg=BAR(6, 2, write=True), work=MAKE1(2, 6), a="Shade 4 more. 2/6 + 4/6 = 1"),
        dict(prompt="Complete the part-whole model.", svg=pw("1", [(2, 5), None]), work="", a="3/5"),
        dict(prompt="A box has 7 crayons. 3/7 are blue. The rest are red. What fraction are red?", svg=BAR(7, 3), work=FR(), a="4/7"),
        dict(prompt="True or false? The shaded parts are the same amount.", svg=row(sq_split("quarters", 1, s=130), sq_split("strips", 1, s=130), gap=40),
             work=choices(["True", "False"]), a="True. Both squares are the same size. Each shows 1/4."),
    ],
    youdo=[
        dict(stars=1, prompt="All the parts are shaded. Write the fraction.", svg=hexparts(r=74, shade=range(6), n=6), work=ONE(), a="6/6 = 1 whole"),
        dict(stars=1, prompt="Shade more parts to make 1 whole.", svg=BAR(5, 2, write=True), work=MAKE1(2, 5), a="Shade 3 more. 2/5 + 3/5 = 1"),
        dict(stars=1, prompt="Circle all the fractions that are 1 whole.", svg=cards2([(2, 2), (5, 6), (9, 9), (10, 10), (1, 3)], fs=38, write=False, ch=116),
             work="", a="2/2, 9/9 and 10/10"),
        dict(stars=2, prompt="Complete to make 1 whole.", svg="",
             work=MAKE1(3, 4) + big(f'1 = 7/9 + {SFB}'), a="1/4 and 2/9"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pw("1", [(2, 10), None, (1, 10)]), work="", a="7/10"),
        dict(stars=2, prompt="True or false? The shaded parts are the same amount.", svg=row(sq_split("quarters", 1, s=130), sq_split("thirds", 1, s=130), gap=40),
             work=choices(["True", "False"]), a="False. One is 1/4. One is 1/3."),
        dict(stars=3, prompt="A box has 9 pencils. 4/9 are red. The rest are green. What fraction are green?", svg="", work=FR(), a="5/9"),
        dict(stars=3, prompt="Tiny says, “4/4 is less than 1 whole.” Is Tiny right?", svg=BAR(4, 4),
             work=choices(["Yes", "No"]) + fr(f'4/4 = {BOX} whole'), a="No. 4/4 = 1 whole."),
    ],
    exit=[
        dict(prompt="All 5 parts are shaded. Write the fraction.", svg=BAR(5, 5), work=ONE(), a="5/5 = 1 whole"),
        dict(prompt="2/5 is shaded. How much more makes 1 whole?", svg=BAR(5, 2), work=FR(), a="3/5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 4 · Understand the whole"
L["guide_url"] = "https://drive.google.com/file/d/1ID7G249c8GiFSfo8gDQeG26YmXYbpAti/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the numerator equals the denominator, the fraction is 1 whole, and the parts of a whole add up to 1: “The numerator is the same as the denominator, so it is 1 whole.”</p>
<div class="dnm"><b>Do not miss:</b> when we shade more parts, the denominator stays the same. Only the numerator grows, up to 1 whole.</div>
<h4>Key model</h4><p>One bar or shape split into equal parts; shade up to full. Part-whole model with the whole = 1.</p>
<h4>Avoid</h4><p>Counting past 1 whole. Shapes with unequal parts. Growing the denominator.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, subtract 2-digit numbers, money in dirhams, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equal parts: No.</li><li>Name a fraction: 3/5.</li><li>The numerator is the top number: 2.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name 3/5 from a bar, run the TA pre-teach (shade 1 quarter at a time up to 4/4).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all the parts together</li><li><b>equal parts</b> = the same size</li><li><b>denominator</b> = all the equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“Is the numerator the same as the denominator?”</li><li>“How many more parts make the whole?”</li><li>“The whole is 1. What must the parts add up to?”</li></ul>
<h4>Routine</h4><p>Check equal parts, count all the parts, count the shaded parts, decide: 1 whole or not yet?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3/3 of a circle = 1 whole.</li><li>4/9 shaded: shade 5 more.</li><li>Sort: 1 whole or not?</li></ol>
<h4>Watch for</h4><ul><li><b>Grows the denominator:</b> “Same parts. Only the shaded number changes.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the empty parts, B writes the missing fraction. Both say “___ and ___ make 1 whole.”</p>
<h4>Watch for</h4><ul><li><b>Guesses the missing part:</b> “Count the empty parts.”</li><li><b>Thinks different shapes mean different amounts:</b> “Same square, 4 equal parts, 1 shaded: both are 1/4.”</li></ul>
<h4>If stuck</h4><p>Fold a paper strip; color, then count the white parts.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and part-whole mats on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: all parts shaded = 1 whole; shade more to make 1. Leave the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/5 = 1 whole. Shows: numerator = denominator is 1 whole.</li><li>3/5 more makes 1. Shows: finds the missing part of a whole.</li></ul>
<h4>Show call</h4><p>Show 3/3 and 3/7 as bars. “Which is 1 whole? How do you know?”</p>""",
    "Sheet": sheet_guide("“The numerator is the same as the denominator, so it is 1 whole.” “I need ___ more parts to make 1 whole.”",
                         "Fraction strips, paper squares to fold, part-whole mats, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply facts", "subtract 2-digit numbers", "money in dirhams", "shapes"],
                             "Read the boxes aloud. Have a hundred square, plain dirham coins and a pentagon shape.")
L["learn_guide"] = _gd(intro="In this lesson we will find 1 whole. When all the equal parts are shaded, we have 1 whole.",
    point="The denominator says how many equal parts make the whole. When we have all of them, the numerator is the same: 4/4 is the whole bar, 1 whole.",
    ell="Pre-teach 3 words. Gesture “whole”: arms in a big circle. Chorus: “4 quarters make 1 whole.”",
    student="“There are ___ equal parts. ___ parts are shaded. The fraction is ___.”",
    tier2="Shade a 4-part strip one part at a time: 1/4, 2/4, 3/4, 4/4. Stop: “All parts shaded: 1 whole.”",
    watch="Students who write 4/5 after shading 4 of 4. Response: “How many parts are in the bar? Count again.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we check the parts are equal.", point="Fractions need equal parts. These parts are different sizes.",
             ell="Forced choice: “equal or not equal?”", tier2="Lay one part over another.", watch="Circling Yes (3 parts). Response: “Same size?”",
             stuck="Gate: fold paper circles into equal parts first."),
        dict(intro="In this problem we name a fraction.", point="5 equal parts, 3 shaded: 3/5.",
             ell="Frame: “___ parts are shaded.”", tier2="Touch and count.", watch="Writing 3/2. Response: “The bottom is ALL the parts.”", tools=FB(5, 3)),
        dict(intro="In this problem we find the numerator.", point="The numerator is the top number: the parts we count.",
             ell="Point: top = numerator.", tier2="Cover the bottom number.", watch="Circling 7. Response: “The numerator is on top.”"),
    ],
    "ido": [
        dict(intro="In this problem we see a whole circle shaded.", point="3 equal parts, all 3 shaded: 3/3 is all of the circle, so 3/3 = 1 whole.",
             steps=["Count all the parts: 3.", "Count the shaded parts: 3.", "Same numbers: 1 whole."],
             say="“Is the numerator the same as the denominator?”", student="“3/3 is 1 whole.”",
             ell="Chorus: “All parts shaded: 1 whole.”", tier2="3 third pieces fill a paper circle.",
             watch="Writing 3 wholes. Response: “Is it 1 circle or 3 circles?”", tools=FB(3, 3)),
        dict(intro="In this problem we shade to make 1 whole.", point="9 equal parts in the whole. 4 are shaded. 5 more make all 9: 4/9 + 5/9 = 1.",
             steps=["Count all the parts: 9.", "Count the shaded parts: 4.", "Count the white parts: 5. Shade them.", "Write 5/9."],
             say="“How many more parts to complete the whole?”", student="“I need 5 more parts to make 1 whole.”",
             ell="Frame: “I need ___ more parts.”", tier2="Count on from 4 to 9 on fingers.",
             watch="Writing 5/14 (grows the denominator). Response: “The square still has 9 parts.”", tools=FB(9, 4)),
        dict(intro="In this problem we find fractions that are 1 whole.", point="A fraction is 1 whole when the numerator and the denominator are the same.",
             steps=["Look at each card.", "Top and bottom the same? Circle it.", "Check every card."],
             say="“Same top and bottom?”", student="“3/3 is 1 whole because the numbers are the same.”",
             ell="Forced choice per card: “same or not the same?”", tier2="Build 3/3 and 7/9 with fraction strips.",
             watch="Circling 7/9 (close to 1). Response: “Are all the parts shaded? 7 of 9.”"),
    ],
    "wedo": [
        dict(intro="In this problem we shade to make 1 whole.", point="6 parts in the whole. 2 shaded, 4 white: 2/6 + 4/6 = 1.",
             steps=["Count the white parts: 4.", "Shade them.", "Write 4/6."],
             ell="Partners: A shades, B writes. Frame: “___ and ___ make 1 whole.”", tier2="Count the white parts with a finger.",
             watch="Writing 4/4. Response: “The parts are sixths.”", tools=FB(6, 2)),
        dict(intro="In this problem we use a part-whole model.", point="The whole is 1 = 5/5. One part is 2/5, so the other part is 3/5.",
             steps=["The whole is 1: 5 fifths.", "One part is 2 fifths.", "2 and 3 make 5: write 3/5."],
             ell="Frame: “2/5 and ___ make 1 whole.”", tier2="Draw a bar of 5. Shade 2.",
             watch="Writing 3/3. Response: “The parts are fifths. Keep the 5.”", tools=PW(["2/5", "?"])),
        dict(intro="In this problem we find the red crayons.", point="All 7 crayons are the whole. 3 are blue, so 4 are red: 4/7.",
             steps=["The whole is 7 crayons.", "3 are blue.", "Count the red parts: 4. Write 4/7."],
             ell="Pre-teach “the rest”: all the others.", tier2="7 counters: 3 blue, 4 red.",
             watch="Writing 4/3. Response: “The denominator is ALL 7 crayons.”", tools=FB(7, 3)),
        dict(intro="In this problem we compare two shaded parts.", point="Both squares are the same size and cut into 4 equal parts. 1 part is shaded in each, so each is 1/4: the same amount.",
             steps=["Are the squares the same size?", "Count the equal parts in each: 4.", "1 shaded in each: 1/4 and 1/4.", "Circle True."],
             say="“Different shape, same amount?”", student="“True. Both are 1/4 of the same square.”",
             ell="Frame: “Both are ___.”", tier2="Cut two paper squares. Fold one in 4 strips, one in 4 small squares. Lay the parts on top.",
             watch="Circling False because the parts look different. Response: “Same whole, 4 equal parts each. Is 1 part the same amount?”"),
    ],
    "youdo": [
        dict(intro="Write the fraction of the hexagon.", point="6 parts, all shaded: 6/6 = 1 whole.",
             steps=["1. Count all the parts.", "2. Count the shaded parts.", "3. Same? Write 1 whole."],
             tell="“All parts shaded is 1 whole.”", ell="Frame: “6/6 is ___ whole.”",
             tier2="6 triangle pattern blocks cover a hexagon.", watch="Writing 6 wholes. Response: “One hexagon: 1 whole.”", tools=FB(6, 6)),
        dict(intro="Shade to make 1 whole.", point="5 parts in the whole. 2 shaded, so 3 more: 2/5 + 3/5 = 1.",
             steps=["1. Count the white parts.", "2. Shade them.", "3. Write the fraction you shaded."],
             tell="“The bottom number stays 5.”", ell="Frame: “I shade ___ more parts.”",
             tier2="Count on from 2 to 5.", watch="Writing 3/3. Response: “The parts are fifths.”", tools=FB(5, 2)),
        dict(intro="Circle all the fractions that are 1 whole.", point="Numerator = denominator: 1 whole.",
             steps=["1. Look at each card.", "2. Top and bottom the same? Circle it.", "3. Check all 5 cards."],
             tell="“There is more than one answer.”", ell="Forced choice: “same or not the same?”",
             tier2="Cover each card's bottom, then top.", watch="Circling 5/6 only. Response: “Circle ALL that are 1 whole.”"),
        dict(intro="Complete to make 1 whole.", point="The denominator stays the same. Find how many more parts make it.",
             steps=["1. Keep the denominator.", "2. 3 and what make 4? Write 1/4.", "3. 7 and what make 9? Write 2/9."],
             tell="“Same bottom number on both sides.”", ell="Frame: “___ and ___ make 1 whole.”",
             tier2="Draw a bar for each.", watch="Writing 1/1. Response: “Quarters plus quarters: keep the 4.”", tools=FB(4, 3)),
        dict(intro="Complete the part-whole model.", point="The 3 parts make 1 = 10/10. 2 + 1 = 3 tenths, so 7 tenths more.",
             steps=["1. The whole is 10 tenths.", "2. Add the parts you know: 3 tenths.", "3. 3 and 7 make 10: write 7/10."],
             tell="“All the parts add up to 1 whole.”", ell="Frame: “2/10 and 1/10 and ___ make 1.”",
             tier2="10 counters; take away 2 and 1.", watch="Writing 3/10. Response: “Is 3/10 the missing part or the parts you have?”", tools=PW(["2/10", "?", "1/10"])),
        dict(intro="True or false: are the shaded parts the same amount?", point="Same square, but one is cut into 4 parts and one into 3: 1/4 and 1/3 are not the same amount.",
             steps=["1. Count the parts in each square.", "2. Name each shaded part.", "3. Same fraction? Circle."],
             tell="“Count the equal parts first.”", ell="Frame: “One is ___. One is ___.”",
             tier2="Lay the shaded parts on top of each other.", watch="Circling True (1 part each). Response: “Is 1 of 3 the same as 1 of 4?”",
             reveals="Judges equal shares of the same whole."),
        dict(intro="Find the fraction of green pencils.", point="All 9 pencils are the whole. 4 red, so 5 green: 5/9.",
             steps=["1. The whole is 9 pencils.", "2. 4 are red.", "3. 4 and 5 make 9: write 5/9."],
             tell="“Draw a bar with 9 parts if it helps.”", ell="Pre-teach “the rest”.",
             tier2="9 counters, 4 red.", watch="Writing 5/4. Response: “The denominator is ALL 9 pencils.”", reveals="Finds the missing part of a whole in a story.", tools=FB(9, 4)),
        dict(intro="Decide if Tiny is right.", point="4/4 is all 4 parts: 1 whole, not less.",
             steps=["1. Count the parts: 4.", "2. Count the shaded: 4.", "3. All shaded: 1 whole. Circle No."],
             tell="“Is any of the bar white?”", ell="Frame: “No. 4/4 is ___ whole.”",
             tier2="Color all 4 parts of a strip.", watch="Saying Yes (4 is small). Response: “Is any part missing?”", reveals="Knows n/n is 1 whole.", tools=FB(4, 4)),
    ],
    "exit": [
        dict(intro="Write the fraction.", point="5/5 = 1 whole.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 5/6 or 1/5. Note it for tomorrow.", reveals="Numerator = denominator is 1 whole."),
        dict(intro="Find how much more makes 1 whole.", point="2/5 + 3/5 = 1.", ell="Read the task aloud once.", tier2="Bar on the sheet; no prompting.",
             watch="Writing 3/3 or 3/7. Note it for tomorrow.", reveals="Finds the missing part to 1 whole."),
    ],
})
# the CCSS test item (true or false: same amount?) stays on the main sheet; the crayon story goes last (Extra Practice)
L["wedo"][2], L["wedo"][3] = L["wedo"][3], L["wedo"][2]

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, BUN, FB, PWM, CNT, MONEY, COL, SH2

_NM = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths"}


def _all(d):
    return S([f"Fold a paper strip into {d} equal parts.", f"Colour every part: {d} out of {d}.", "The whole strip is coloured: 1 whole."],
             [f"Draw a bar in {d} equal parts. Shade them all."], f"“{d} {_NM[d]} is 1 whole.”", [FB(d, d)])


def _more(n, d):
    m = d - n
    return S([f"Fold a strip into {d} equal parts. Colour {n}.", f"Count the parts still white: {m}.", f"{n} {_NM[d]} and {m} {_NM[d]} make 1 whole."],
             [f"Draw a bar in {d} parts. Shade {n}. Shade the rest in another colour: {m}."], f"“{n} and {m} make {d}: the whole.”", [FB(d, n), PWM(d, [n, "?"], answer=m)])


def _rest(n, d, what, c1, c2):
    m = d - n
    return S([f"Count out {d} {what}: {n} {c1}, {m} {c2}.", f"{m} out of {d} are {c2}."], [f"Draw {d} circles. Colour {n} {c1}. The rest are {c2}: {m}."],
             f"“The whole is all {d}. {m} {_NM[d]} are {c2}.”", [FB(d, n), CNT(d)])


sup(L, {
    "prereq": [
        S(["Cut out the parts. Lay one on top of another.", "They do not match: not equal."], ["Draw the shape. Measure each part with a ruler."], "“Equal parts match exactly.”",
          [FB(3, 0)]),
        S(["Fold a strip into 5 equal parts. Colour 3.", "3 out of 5 parts: 3 fifths."], ["Draw a bar in 5 parts. Shade 3."], "“3 of 5 equal parts is 3 fifths.”", [FB(5, 3)]),
        S(["Fold a strip into 7 parts. Colour 2.", "The top number counts the shaded parts: 2."], ["Draw the fraction. Label the top: parts we have. The bottom: parts in the whole."],
          "“The numerator is the top number.”", [FB(7, 2)]),
    ],
    "ido": [_all(3), _more(4, 9),
            S(["Fold strips for each fraction. Shade the top number of parts.", "3 thirds, 4 quarters, 8 eighths: every part shaded."],
              ["Draw a bar for each one. Circle the bars that are full."], "“Top and bottom the same: 1 whole.”", [FB(3, 3), FB(4, 4), FB(8, 8)])],
    "wedo": [_more(2, 6),
             S(["Fold a strip into 5 parts. Colour 2.", "The rest is 3 parts: 3 fifths."], ["Draw the part-whole: whole 1, parts 2 fifths and ?."], "“2 fifths and 3 fifths make 1 whole.”",
               [FB(5, 2), PWM(5, [2, "?"], answer=3)]),
             S(["Cut 2 same-size paper squares. Fold each into 4 equal parts a different way.", "Cut out 1 part of each. Lay them on top: the same amount."],
               ["Draw both squares. Shade 1 quarter of each."], "“Same-size wholes, same fraction: the same amount.”", [FB(4, 1, bars=2), SH2(["square"])]),
             _rest(3, 7, "crayons", "blue", "red")],
    "youdo": [_all(6), _more(2, 5),
              S(["Fold strips for each fraction. Shade the top number of parts.", "2 halves, 9 ninths, 10 tenths: every part shaded."],
                ["Draw a bar for each one. Circle the bars that are full."], "“Top and bottom the same: 1 whole.”", [FB(2, 2), FB(9, 9), FB(10, 10)]),
              S(["Fold a strip in 4. Colour 3. 1 part is white: 1 quarter.", "Fold a strip in 9. Colour 7. 2 parts are white: 2 ninths."],
                ["Draw both bars. Shade the given parts. Count the white parts."], "“Count the parts left to make 1 whole.”", [FB(4, 3), FB(9, 7)]),
              S(["Fold a strip into 10 parts. Colour 2, then 1 more.", "7 parts are white: 7 tenths."], ["Draw the part-whole: 2 tenths, ?, 1 tenth make 1 whole. 10 − 2 − 1 = 7."],
                "“All the parts make 10 tenths.”", [FB(10, 3), PWM(10, [2, "?", 1], answer=7)]),
              S(["Fold one square in 4 and one in 3. Cut out 1 part of each.", "Lay them on top: the third is bigger."], ["Draw both. Shade 1 part of each. Compare."],
                "“1 quarter and 1 third are not the same amount.”", [FB(4, 1), FB(3, 1)]),
              _rest(4, 9, "pencils", "red", "green"),
              S(["Fold a strip into 4 parts. Colour all 4.", "The whole strip is coloured: 1 whole, not less."], ["Draw a bar in 4 parts. Shade all 4."], "“4 quarters is 1 whole.”",
                [FB(4, 4)])],
    "exit": [_all(5), _more(2, 5)],
})

warm(L, [
    W("In this box we find 10 × 7.", ["7 groups of 10.", "Count in 10s: 10, 20 ... 70.", "Write 70."], "10 × 7 is 7 tens: 70.", "Frame: “7 tens is ___.”",
      "Give 7 rods of 10.", "Writing 17 (10 + 7). Response: “7 groups of 10. Count in 10s.”", [BUN(70), EQ(7, 10)],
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
      S(["Make a pentagon with 5 straws. Count the straws."], ["Draw a pentagon. Tick each side."], "“5 sides: a pentagon.”", [SH2(["pentagon"])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fractions that make 1 whole (4/9 + 5/9 = 1) are Grade 3 (3.NF.A.1, 3.NF.A.3c) and Grade 4 (4.NF.B.3)."
