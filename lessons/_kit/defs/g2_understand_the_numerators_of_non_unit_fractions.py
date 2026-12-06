"""G2 · Understand the numerators of non-unit fractions.
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 3 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: circles, bars and grids cut into equal
parts with some parts shaded, blank bars to shade, fraction cards. Route (Guide D): count ALL the equal parts (the
denominator), then the shaded parts (the numerator), say the stem, write the fraction, name it unit or non-unit,
then "groups of" a unit fraction. No comparing or ordering (later step)."""
from defs._yb20 import (NC, BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, cards2, barsm, pies, gshape,
                        rparts, cparts, row, col, lab)
from defs._w07_g3 import clock
from lessons import coins_svg

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
BAR = lambda d, k, w=260, h=112, write=False: barsm(d, k, n=1, w=w, h=h, write=write) if write else NC(barsm(d, k, n=1, w=w, h=h))
PIE = lambda d, k, r=64: pies(d, k, n=1, r=r)
GRID = lambda rows, cols, k, s=50: NC(gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k)))
SENT = lambda: fr(f'There are {BOX} equal parts.') + fr(f'{BOX} parts are shaded.')
LOTS = lambda n, d, k=None: xeq([(n, d), "is", "box" if k is None else str(k), "groups of", (1, d)], fs=34, write=k is None)
# the same sentence as text, for a problem that also has a picture (the slide drops a picture-style sentence)
LOTF = lambda n, d: fr(f"<span style=\"white-space:nowrap\">{n}/{d} is {BOX} groups of 1/{d}</span>")
FB = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k}

L = dict(
    id="G2_Understand_the_numerators_of_non_unit_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "counters", "grid", "patternblocks"],
    grade="Grade 2",
    title="Understand the numerators of non-unit fractions",
    ican="I can say what the numerator and the denominator of a fraction show.",
    ccss="2.G.A.3, 3.NF.A.1",
    wrm="WRM Year 3 · Spring Block 3 · Step 3",
    student_intro="In this lesson we will write fractions with more than 1 part shaded. The top number counts the shaded parts.",
    warm4=[
        dict(q=big("5 × 4 ="), a="20", slide="5 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("46 + 27 ="), a="73", slide="46 + 27 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 10, 5])}</div>{big(f"{BOX} dirhams")}', a="50 dirhams",
             slide="Count the money: 25 dh, 10 dh, 10 dh, 5 dh.", strand="Money", when="last month"),
        dict(q=f'Write the time.<div class="vis">{clock(3, 25, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="3:25",
             slide="What time does the clock show?", strand="Time", when="last month"),
    ],
    prereq=[
        dict(q=f'Write the fraction that is shaded.<div class="vis">{PIE(4, 1, r=50)}</div>{FR(32)}', a="1/4", slide="Write the fraction that is shaded."),
        dict(q=f'Count the equal parts.<div class="vis">{BAR(6, 0, w=300, h=50)}</div>{big(BOX)}', a="6", slide="How many equal parts are in the bar?"),
        dict(q=f'Circle Yes or No. Are the parts equal?<div class="vis">{rparts([0.15, 0.5], w=240, h=70)}</div>{choices(["Yes", "No"])}', a="No", slide="Are the parts equal?"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: all the equal parts"), ("numerator", "the top number: the parts we count"),
               ("non-unit fraction", "the numerator is more than 1, like 3/5")],
        svg=col(BAR(5, 3, w=420, h=66), xeq([(3, 5)], fs=48), gap=10),
        rule="The denominator counts ALL the equal parts. The numerator counts the shaded parts.",
        stem="There are ___ equal parts. ___ parts are shaded. The fraction is ___.",
    ),
    ido=[
        dict(prompt="Write the fraction that is shaded.", svg=PIE(3, 2), work=FR(), a="3 equal parts. 2 are shaded. 2/3"),
        dict(prompt="Write the fraction that is shaded.", svg=BAR(5, 2), work=FR(), a="5 equal parts. 2 are shaded. 2/5"),
        dict(prompt="Circle the non-unit fractions.", svg=cards2([(1, 6), (4, 6), (1, 3), (5, 8)], fs=44, write=False, ch=130),
             work="", a="4/6 and 5/8"),
    ],
    wedo=[
        dict(prompt="Write the fraction that is shaded.", svg=GRID(2, 2, 3, s=64), work=FR(), a="4 equal parts. 3 are shaded. 3/4"),
        dict(prompt="Shade 3/8 of the bar.", svg=BAR(8, 0, w=300, h=130, write=True), work="", a="Any 3 of the 8 parts shaded."),
        dict(prompt="Complete the sentence.", svg=BAR(4, 3), work=LOTF(3, 4), a="3"),
        dict(prompt="Circle True or False. A fraction can only have 1 part shaded.", svg=BAR(3, 2),
             work=choices(["True", "False"]), a="False. 2/3 has 2 parts shaded."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=BAR(8, 5, w=300, h=130),
             work=fr(f'{BOX} out of {BOX} parts are shaded.'), a="5 out of 8"),
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=PIE(5, 2), work=FR(), a="2/5"),
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=GRID(3, 3, 4, s=46), work=FR(), a="4/9"),
        dict(stars=2, prompt="Shade 2/5 of each shape.", svg=row(BAR(5, 0, w=220, h=110, write=True), cparts([0, 0.2, 0.4, 0.6, 0.8], r=58, write=True), gap=40),
             work="", a="Any 2 of the 5 parts shaded in each shape."),
        dict(stars=2, wide=True, prompt="Circle all the non-unit fractions.", svg=cards2([(1, 7), (4, 7), (1, 2), (3, 10), (1, 9), (6, 9)], fs=38, write=False, ch=116),
             work="", a="4/7, 3/10 and 6/9"),
        dict(stars=2, prompt="Complete.", svg="", work=LOTS(4, 5) + LOTS(3, 8), a="4 and 3"),
        dict(stars=3, prompt="Circle the fraction that is shaded.", svg=BAR(8, 3, w=300, h=130),
             work=choices(["3/5", "3/8", "5/8"]), a="3/8"),
        dict(stars=3, prompt="Rosie says 3/5 is shaded. Explain Rosie's mistake.", svg=BAR(8, 3, w=300, h=130),
             work=choices(["Rosie counted the parts not shaded.", "Rosie counted all the parts."]), a="Rosie counted the parts not shaded. The denominator is all 8 parts."),
    ],
    exit=[
        dict(prompt="A shape has 7 equal parts. 5 parts are shaded. Write the fraction that is shaded.", svg=BAR(7, 5, w=300, h=120), work=FR(), a="5/7"),
        dict(prompt="Complete.", svg=BAR(6, 5, w=280, h=110), work=LOTF(5, 6), a="5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 3 · Understand the numerators of non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1botxyV4G63gFWpusTvpJStqteRiBy-Ce/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The numerator counts how many equal parts are shaded, so a non-unit fraction has a numerator more than 1: “There are ___ equal parts. ___ parts are shaded.”</p>
<div class="dnm"><b>Do not miss:</b> count ALL the equal parts first (the denominator), then the shaded parts (the numerator). The denominator is never just the white parts.</div>
<h4>Key model</h4><p>A bar, circle or grid split into equal parts with several parts shaded.</p>
<h4>Avoid</h4><p>Saying a numerator can only be 1. Naming fractions of unequal parts. Comparing fractions (later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, add 2-digit numbers, money in dirhams, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a unit fraction: 1/4.</li><li>Count equal parts: 6.</li><li>Equal parts: No.</li></ul>
<div class="dnm"><b>Gate:</b> if students think a fraction can only shade 1 part, stop. Show 2 of 3 shaded and name it 2/3 first (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>denominator</b> = all the equal parts</li><li><b>numerator</b> = the parts we count</li><li><b>non-unit fraction</b> = numerator more than 1</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts altogether? That is the denominator.”</li><li>“How many parts are shaded? That is the numerator.”</li><li>“Is the numerator 1? No? Then it is a non-unit fraction.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2/3 of a circle.</li><li>2/5 of a bar.</li><li>Unit or non-unit: look at the numerator.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the white parts:</b> “Point to the shaded parts. Count only those.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts all the parts (denominator), B counts the shaded parts (numerator). Both say the fraction.</p>
<h4>Watch for</h4><ul><li><b>Denominator = white parts:</b> “The denominator is ALL the equal parts.”</li></ul>
<h4>If stuck</h4><p>Fold a paper strip, shade, then count.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count all the parts, count the shaded parts, write the fraction. Leave “groups of” and the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 of 7 shaded: 5/7. Shows: reads a non-unit fraction.</li><li>5/6 is 5 groups of 1/6. Shows: links the numerator to unit fractions.</li></ul>
<h4>Show call</h4><p>A bar with 3 of 7 shaded. “Whitney says 3/7, Rosie says 3/4. Who is right?” (Whitney: 7 equal parts in all.)</p>""",
    "Sheet": sheet_guide("“There are ___ equal parts. ___ parts are shaded. The fraction is ___.” “It is a non-unit fraction because the numerator is more than 1.”",
                         "Fraction strips, paper circles, colored pencils, pattern blocks."),
}
L["warm_guide"] = warm_guide(["multiply facts", "add 2-digit numbers", "money in dirhams", "time to 5 minutes"],
                             "Read the boxes aloud. Have counters, a hundred square, plain dirham coins and a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will write fractions with more than 1 part shaded. The top number counts the shaded parts.",
    point="A fraction counts equal parts: the denominator says how many equal parts make the whole, the numerator says how many of them we have.",
    ell="Pre-teach 3 words. Point: top number “numerator”, bottom number “denominator”. Choral, partner, alone.",
    student="“There are ___ equal parts. ___ parts are shaded. The fraction is ___.”",
    tier2="Fold a paper strip into 5. Shade 3. Count all 5, then the 3 shaded. Write 3 over 5.",
    watch="Students who write 3/2 (shaded over white). Response: “The bottom number is ALL the parts.”")

T = lambda d, k: [FB(d, k)]
finish(L, {
    "prereq": [
        dict(intro="In this problem we name a unit fraction.", point="1 of 4 equal parts is 1/4.",
             ell="Frame: “1 of ___ parts is shaded.”", tier2="Touch and count the parts.", watch="Writing 1/3 (counts white parts). Response: “Count ALL the parts.”", tools=T(4, 1)),
        dict(intro="In this problem we count equal parts.", point="The bar has 6 equal parts.",
             ell="Frame: “There are ___ equal parts.”", tier2="Touch each part once.", watch="Writing 7 (counts lines). Response: “Count the spaces, not the lines.”", tools=T(6, 0)),
        dict(intro="In this problem we check the parts are equal.", point="Fractions need equal parts. These are not the same size.",
             ell="Forced choice: “equal or not equal?”", tier2="Lay a strip of paper over one part and compare.", watch="Saying yes (3 parts). Response: “Are they the same size?”",
             stuck="Gate: if equal parts are not secure, fold paper shapes first."),
    ],
    "ido": [
        dict(intro="In this problem we find the fraction of a circle.", point="3 equal parts make the whole, 2 are shaded: 2/3. The numerator counts the shaded parts.",
             steps=["Count all the parts: 3. Write 3 on the bottom.", "Count the shaded parts: 2. Write 2 on top.", "Say: “two thirds”."],
             say="“How many equal parts altogether? That is the denominator.”", student="“There are 3 equal parts. 2 parts are shaded.”",
             ell="Point and count with students. Echo the stem.", tier2="A paper circle cut in 3. Shade 2.",
             watch="Writing 1/3 (only-1-part thinking). Response: “The top can be more than 1. Count the shaded parts.”", tools=T(3, 2)),
        dict(intro="In this problem we find the fraction of a bar.", point="All 5 equal parts go on the bottom; the 2 shaded parts go on top: 2/5 is 2 groups of 1/5.",
             steps=["Count all the parts: 5.", "Count the shaded parts: 2.", "Write 2/5."],
             say="“First ALL the parts. Then the shaded parts.”", student="“2/5 is shaded.”",
             ell="Frame: “___ parts are shaded.”", tier2="Cover the white parts, count the shaded ones.",
             watch="Writing 2/3 (2 shaded, 3 white). Response: “The bottom is ALL 5 parts.”", tools=T(5, 2)),
        dict(intro="In this problem we sort unit and non-unit fractions.", point="A unit fraction has numerator 1. A non-unit fraction has a numerator more than 1: more than 1 part.",
             steps=["Look at the top number.", "Is it 1? Unit fraction.", "More than 1? Non-unit. Circle it."],
             say="“Is the numerator 1?”", student="“4/6 is a non-unit fraction because the numerator is more than 1.”",
             ell="Forced choice for each card: “1 or more than 1?”", tier2="Cover the bottom number with a finger.",
             watch="Looking at the denominator. Response: “Look at the TOP number.”"),
    ],
    "wedo": [
        dict(intro="In this problem we find the fraction of a square.", point="4 equal parts, 3 shaded: 3/4.",
             steps=["Partner A counts all the parts.", "Partner B counts the shaded parts.", "Both write 3/4."],
             ell="Partners say the stem in turn.", tier2="Put a counter on each shaded part.", watch="Writing 3/1. Response: “How many parts ALTOGETHER?”", tools=T(4, 3)),
        dict(intro="In this problem we shade a fraction.", point="The 8 says 8 equal parts (the bar has them). The 3 says shade 3.",
             steps=["Read 3/8: 3 of 8 parts.", "Shade 3 parts.", "Count to check."],
             ell="Frame: “I shade ___ parts.”", tier2="Count the parts with a finger first.", watch="Shading 8 parts. Response: “The top number tells how many to shade.”", tools=T(8, 3)),
        dict(intro="In this problem we see 3/4 as 3 groups of 1/4.", point="Each shaded part is 1/4. 3 of them make 3/4.",
             steps=["Touch each shaded part: “1/4”.", "Count: 1, 2, 3 quarters.", "Write 3."],
             ell="Chorus: “3/4 is 3 groups of 1/4.”", tier2="3 quarter pieces from a fraction set.", watch="Writing 4. Response: “How many quarters are shaded?”", tools=T(4, 3)),
        dict(intro="In this problem we decide true or false.", point="2 of the 3 parts are shaded: 2/3. A numerator can be more than 1.",
             steps=["Look at the bar.", "Count the shaded parts: 2.", "Circle False."],
             ell="Frame: “False, because ___ parts are shaded.”", tier2="Shade 2 of 3 parts on a strip.", watch="Circling True. Response: “How many parts are shaded here?”"),
    ],
    "youdo": [
        dict(intro="Write the fraction of the bar.", point="8 equal parts, 5 shaded: 5/8.",
             steps=["1. Count all the parts: 8.", "2. Count the shaded parts: 5.", "3. Write 5/8."],
             tell="“All the parts go on the bottom.”", ell="Frame: “___ out of ___ parts are shaded.”",
             tier2="Touch and count.", watch="Writing 5/3. Response: “Count ALL 8 parts.”", tools=T(8, 5)),
        dict(intro="Write the fraction of the circle.", point="5 equal parts, 2 shaded: 2/5.",
             steps=["1. Count all the parts.", "2. Count the shaded parts.", "3. Write the fraction."],
             tell="“Dot each part as you count.”", ell="Frame: “The fraction is ___.”",
             tier2="Put a counter in each part.", watch="Writing 2/3. Response: “Count all the parts, shaded and white.”", tools=T(5, 2)),
        dict(intro="Write the fraction of the grid.", point="9 equal squares, 4 shaded: 4/9.",
             steps=["1. Count all the squares: 9.", "2. Count the shaded squares: 4.", "3. Write 4/9."],
             tell="“3 rows of 3 squares.”", ell="Frame: “4 out of ___.”",
             tier2="Count row by row.", watch="Writing 4/3 (one row). Response: “Count ALL the squares.”", tools=T(9, 4)),
        dict(intro="Shade 2/5 of each shape.", point="The shapes already have 5 equal parts. Shade 2 parts in each.",
             steps=["1. Count the parts: 5.", "2. Shade 2 parts.", "3. Do the next shape."],
             tell="“The top number tells how many to shade.”", ell="Frame: “I shade 2 parts.”",
             tier2="Shade with a different color for each part.", watch="Shading 5. Response: “Shade the numerator: 2.”", tools=T(5, 2)),
        dict(intro="Circle all the non-unit fractions.", point="Non-unit: the numerator is more than 1.",
             steps=["1. Look at each top number.", "2. More than 1? Circle it.", "3. Check all 6 cards."],
             tell="“Look at the top number only.”", ell="Forced choice: “1 or more than 1?”",
             tier2="Cover the bottom numbers with a strip of paper.", watch="Circling 1/9 (big denominator). Response: “Is the top number 1?”"),
        dict(intro="Write how many groups of the unit fraction.", point="The numerator says how many unit fractions: 4/5 is 4 groups of 1/5.",
             steps=["1. Read the numerator.", "2. That is how many lots.", "3. Write it."],
             tell="“The top number tells how many.”", ell="Frame: “4/5 is ___ groups of 1/5.”",
             tier2="Draw the bar and count the parts.", watch="Writing 5. Response: “How many fifths? Look at the top.”", tools=T(5, 4)),
        dict(intro="Choose the fraction shaded.", point="8 equal parts, 3 shaded: 3/8. 3/5 uses the white parts; 5/8 counts the white parts.",
             steps=["1. Count all the parts: 8.", "2. Count the shaded parts: 3.", "3. Circle 3/8."],
             tell="“Check the bottom number: ALL the parts.”", ell="Frame: “The fraction is ___.”",
             tier2="Forced choice between 3/8 and 3/5 only.", watch="Circling 5/8. Response: “Count the SHADED parts.”",
             reveals="Knows which number counts which parts.", tools=T(8, 3)),
        dict(intro="Explain Rosie's mistake.", point="The denominator is all 8 parts, not the 5 white parts.",
             steps=["1. Count all the parts: 8.", "2. Count the white parts: 5.", "3. Circle what Rosie counted."],
             tell="“Rosie used the white parts. Is that ALL the parts?”", ell="Frame: “Rosie counted ___.”",
             tier2="Point to the white parts, then to all the parts.", watch="Agreeing with Rosie. Response: “How many parts make the whole bar?”",
             reveals="Explains why the denominator is the whole.", tools=T(8, 3)),
    ],
    "exit": [
        dict(intro="Write the fraction.", point="7 equal parts, 5 shaded: 5/7.",
             ell="Read the task aloud once.", tier2="No prompting.", watch="Writing 5/2. Note it for tomorrow.", reveals="Reads a non-unit fraction."),
        dict(intro="Write how many groups of 1/6.", point="5/6 is 5 groups of 1/6.",
             ell="Read the task aloud once.", tier2="Bar on the sheet; no prompting.", watch="Writing 6. Note it for tomorrow.", reveals="Links the numerator to unit fractions."),
    ],
})

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)


# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
# (written after no_slash: fractions are in words here; tool fields may hold "3/8")
W = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths"}
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    g = str(p.get("guide", ""))
    if "data-tools" not in g.split("<details")[0]: g = _gd(tools=tools) + g
    p["guide"] = g + _gd(support=s)
FOLD = lambda d, k: [f"Fold a paper strip into {d} equal parts.", f"Color {k} parts.", f"Count all the parts ({d}), then the colored parts ({k})."]
DRAW = lambda d, k: [f"Draw a bar split into {d} equal parts.", f"Shade {k}. Write {d} under the line and {k} on top.", f"Say: “{k} {W[d]}”."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Cut a paper circle into 4 equal parts.", "Color 1 part: 1 of 4 parts."], ["Draw the circle in 4 parts.", "Write 4 on the bottom, 1 on top."], "“1 of 4 equal parts is 1 quarter.”", [FB(4, 1), {"k": "fractioncircles", "den": 4, "shaded": 1}]),
    (["Take a strip folded into 6.", "Touch and count each part: 6."], ["Draw the bar.", "Put a dot in each part, then count the dots."], "“Count the spaces, not the lines.”", [FB(6, 0)]),
    (["Cut 3 parts of a strip in different sizes.", "Lay one part on the other: not the same size."], ["Draw the bar.", "Mark the big part and the small part."], "“Fraction parts must be equal.”", [{"k": "partition", "label": "Equal or not equal parts"}, FB(3, 0)]),
    (["Cut a paper circle into 3 equal parts.", "Color 2 parts.", "Count all (3), then colored (2)."], DRAW(3, 2), "“3 equal parts. 2 parts are shaded: 2 thirds.”", [FB(3, 2), {"k": "fractioncircles", "den": 3, "shaded": 2}]),
    (FOLD(5, 2), DRAW(5, 2), "“2 fifths is 2 groups of 1 fifth.”", [FB(5, 2)]),
    (["Make each fraction with fraction strips.", "1 piece: unit fraction. More than 1 piece: non-unit."], ["Draw a bar for each card.", "Shade the top number of parts.", "More than 1 shaded part: circle it."], "“Look at the top number: is it 1?”", [FB(6, 4), FB(8, 5), FB(3, 1)]),
    (["Fold a square paper into 4 equal parts.", "Color 3 parts.", "Count all (4), then colored (3)."], DRAW(4, 3), "“3 of 4 equal parts: 3 quarters.”", [FB(4, 3)]),
    (["Fold a strip into 8 equal parts.", "Color 3 parts, saying 1, 2, 3."], ["Shade 3 parts of the 8.", "Count the shaded parts to check."], "“The bottom number says 8 parts. The top number says shade 3.”", [FB(8, 3)]),
    (["Take 3 quarter pieces from a fraction set.", "Put them on a whole: 3 quarters."], ["Draw the bar in 4 parts. Shade 3.", "Write 1 quarter in each shaded part."], "“3 quarters is 3 groups of 1 quarter.”", [FB(4, 3), {"k": "fractionstrips", "label": "Quarters"}]),
    (FOLD(3, 2), ["Draw the bar in 3 parts.", "Shade 2. Count the shaded parts: 2."], "“2 parts are shaded, so a fraction can have more than 1 part.”", [FB(3, 2)]),
    (FOLD(8, 5), DRAW(8, 5), "“5 out of 8 parts are shaded.”", [FB(8, 5)]),
    (["Cut a paper circle into 5 equal parts.", "Color 2 parts.", "Count all (5), then colored (2)."], DRAW(5, 2), "“2 of 5 equal parts: 2 fifths.”", [FB(5, 2), {"k": "fractioncircles", "den": 5, "shaded": 2}]),
    (["Make a 3 by 3 square with 9 tiles.", "Color 4 tiles.", "Count all (9), then colored (4)."], ["Draw the grid. Count row by row: 3, 6, 9.", "Shade 4. Write 4 over 9."], "“9 equal squares. 4 are shaded: 4 ninths.”", [FB(9, 4), {"k": "array", "rows": 3, "cols": 3}]),
    (["Fold a strip into 5 parts. Color 2.", "Cut a paper circle into 5 parts. Color 2."], ["Shade 2 parts in each shape.", "Count the shaded parts: 2 and 2."], "“2 fifths: shade 2 of the 5 parts.”", [FB(5, 2), {"k": "fractioncircles", "den": 5, "shaded": 2}]),
    (["Make each fraction with fraction strips.", "1 piece: unit. More than 1 piece: non-unit."], ["Cover the bottom numbers with a strip of paper.", "Circle each top number more than 1."], "“Non-unit: the top number is more than 1.”", [FB(7, 4), FB(10, 3), FB(9, 6)]),
    (["Take 4 fifth pieces, then 3 eighth pieces.", "Count the pieces: 4 lots, 3 lots."], ["Draw a bar in 5 parts. Shade 4.", "Draw a bar in 8 parts. Shade 3."], "“The top number tells how many lots.”", [FB(5, 4), FB(8, 3)]),
    (FOLD(8, 3), ["Draw the bar in 8 parts. Shade 3.", "Bottom: all 8. Top: shaded 3."], "“3 eighths: all 8 parts on the bottom.”", [FB(8, 3)]),
    (FOLD(8, 3) + ["The white parts are 5: Rosie used them."], ["Draw the bar. Count all 8 parts.", "Rosie wrote 5 (the white parts) on the bottom."], "“The bottom number is all the parts: 8.”", [FB(8, 3)]),
    (FOLD(7, 5), DRAW(7, 5), "“7 equal parts, 5 shaded: 5 sevenths.”", [FB(7, 5)]),
    (["Take 5 sixth pieces from a fraction set.", "Count them: 5 groups of 1 sixth."], ["Draw the bar in 6 parts. Shade 5.", "Write 1 sixth in each shaded part."], "“5 sixths is 5 groups of 1 sixth.”", [FB(6, 5)]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gd(intro="In this box we find 5 × 4.", steps=["5 groups of 4.", "Count in 4s or 5s: 20.", "Write 20."],
        point="5 × 4 is 5 groups of 4, the same as 4 groups of 5: 5, 10, 15, 20.", ell="Frame: “5 groups of 4 is ___.”",
        tier2="Use 4 hands of 5 fingers.", watch="Writing 9 (adds). Response: “5 groups of 4. Count them.”",
        tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        support=dict(concrete=["Make 5 cups of 4 counters.", "Count all: 20."], visual=["Draw a 4 by 5 array.", "Count in 5s: 20."],
                     say="“5 fours is 20.”", tools=[{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}])),
    _gd(intro="In this box we find 46 + 27.", steps=["Add the tens: 40 + 20 = 60.", "Add the ones: 6 + 7 = 13.", "60 + 13 = 73."],
        point="13 ones is 1 ten and 3 ones, so the tens grow to 7: 73.", ell="Frame: “46 + 27 = ___.”",
        tier2="Build both with base 10; swap 10 cubes for a rod.", watch="Writing 613. Response: “13 ones is 1 ten and 3 ones.”",
        tools=[{"k": "column", "op": "+", "a": 46, "b": 27}, {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[46, 66, "+20"], [66, 73, "+7"]]}],
        support=dict(concrete=["Build 46 and 27 with rods and cubes.", "Swap 10 cubes for a rod.", "Count 7 rods and 3 cubes: 73."], visual=["Open number line from 46.", "Jump +20 to 66, then +7 to 73."],
                     say="“10 ones make a new ten.”", tools=[{"k": "bundles", "tens": 7, "ones": 3}])),
    _gd(intro="In this box we count the money.", steps=["Start with the biggest coin: 25.", "Count on 10, 10: 35, 45.", "Count on 5: 50 dirhams."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 4 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [25, 10, 10, 5], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out play coins: 25, 10, 10, 5 dh.", "Count on: 25, 35, 45, 50."], visual=["Number line 0 to 50.", "Jump 25, 10, 10, 5."],
                     say="“50 dirhams.”", tools=[{"k": "coins", "coins": [25, 10, 10, 5], "grade": "Grade 2"}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is just past 3.", "The long hand is on 5: count in 5s to 25.", "Write 3:25."],
        point="The long hand on 5 means 5 jumps of 5 minutes: 25 minutes past 3.", ell="Frame: “It is ___ : ___.”",
        tier2="Count in 5s around the clock.", watch="Writing 5:03 (swaps the hands). Response: “The short hand tells the hour.”",
        tools=[{"k": "clock", "time": "3:25"}],
        support=dict(concrete=["Set a clock to 3:25.", "Move the long hand from 12, counting in 5s to 5: 25."], visual=["Draw a clock.", "Write 5, 10, 15, 20, 25 to the 5."],
                     say="“25 minutes past 3: 3:25.”", tools=[{"k": "clock", "time": "3:25"}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Non-unit fractions in fraction notation are Grade 3 (3.NF.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 + 27 with your number cards.', choices=[72, 73, 74], answer=73, correct_when='Shows 73 (the number cards): 73', tool={'k': 'numberline', 'from': 40, 'to': 80, 'step': 10, 'labels': 'all', 'open': True, 'jumps': [[46, 66, '+20'], [66, 73, '+7']]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['40 dirhams', '50 dirhams', '60 dirhams'], answer='50 dirhams', correct_when='Points to or taps 50 dirhams: 50 dirhams', tool={'k': 'coins', 'coins': [25, 10, 10, 5], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['3:20', '3:25', '3:30'], answer='3:25', correct_when='Points to or taps 3:25: 3:25', tool={'k': 'clock', 'time': '3:25'}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'fractionbar', 'den': 6, 'shaded': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No', tool={'k': 'partition', 'label': 'Equal or not equal parts'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 equal parts (fingers or the 3 card): 3 equal parts. 2 are shaded. 2 thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 equal parts (fingers or the 5 card): 5 equal parts. 2 are shaded. 2 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___.', correct_when='Says them (or points to them on the line): 4 sixths and 5 eighths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 equal parts (fingers or the 4 card): 4 equal parts. 3 are shaded. 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='build', prompt='Use the fraction bars to show 3 eighths of the bar.', correct_when='Builds it: Any 3 of the 8 parts shaded.', tool={'k': 'fractionbar', 'den': 8, 'shaded': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 2 thirds has 2 parts shaded.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me your answer.', frame='5 out of ___.', correct_when='Says it (or points while the adult says it): 5 out of 8', tool={'k': 'fractionbar', 'den': 8, 'shaded': 5}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='2 fifths', correct_when='Points to or taps 2 fifths: 2 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 ninths', '4 ninths', '5 ninths'], answer='4 ninths', correct_when='Points to or taps 4 ninths: 4 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 4}),
        dict(mode='build', prompt='Use the fraction bars to show 2 fifths of each shape.', correct_when='Builds it: Any 2 of the 5 parts shaded in each shape.', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 4 sevenths, 3 tenths and 6 ninths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 4 and 3', tool={'k': 'fractionbar', 'den': 5, 'shaded': 4}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 eighths', '3 eighths', '4 eighths'], answer='3 eighths', correct_when='Points to or taps 3 eighths: 3 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 3}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): Rosie counted the parts not shaded. The denominator is all 8 parts.', tool={'k': 'fractionbar', 'den': 8, 'shaded': 3}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 sevenths', '5 sevenths', '6 sevenths'], answer='5 sevenths', correct_when='Points to or taps 5 sevenths: 5 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fractionbar', 'den': 6, 'shaded': 5}),
    ],
})
