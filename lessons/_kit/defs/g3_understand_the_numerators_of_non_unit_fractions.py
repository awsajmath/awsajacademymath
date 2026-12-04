"""G3 · Understand the numerators of non-unit fractions.
Sources: WRM Y3 Spring Block 3 (Fractions) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: circles, bars and grids cut into equal parts with some parts
shaded, blank bars to shade, and fraction cards. Route (Guide D): count ALL the equal parts (the denominator), then
the shaded parts (the numerator), say the stem, write the fraction, name it unit or non-unit, then see a non-unit
fraction as "lots of" its unit fraction (3.NF.A.1: a/b is a parts of size 1/b). No comparing, no equivalence (W09).
New design (27 Nov): 4-box spaced warm-up, student intro, teacher notes with a visual / concrete support card and
pre-loaded tools on every problem. Drawing helpers are shared with the G2 lesson of the same step."""
from defs._yb20 import (NC, BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, cards2, barsm, pies, gshape,
                        rparts, cparts, row, col, SFB)
from lessons import coins_svg

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
BAR = lambda d, k, w=260, h=112, write=False: barsm(d, k, n=1, w=w, h=h, write=write) if write else NC(barsm(d, k, n=1, w=w, h=h))
PIE = lambda d, k, r=64: pies(d, k, n=1, r=r)
GRID = lambda rows, cols, k, s=50: NC(gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k)))
# the same sentence as text, for a problem that also has a picture (the slide drops a picture-style sentence)
LOTF = lambda n, d: fr(f"<span style=\"white-space:nowrap\">{n}/{d} is {BOX} lots of 1/{d}</span>")
LOTS = lambda n, d, k=None: xeq([(n, d), "is", "box" if k is None else str(k), "lots of", (1, d)], fs=34, write=k is None)
FB = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k}
FC = lambda d, k: {"k": "fractioncircles", "den": d, "shaded": k}
W = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths"}


def S(concrete, visual, say, tools, ideas):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools, ideas=ideas)


FOLD = lambda d, k: [f"Fold a paper strip into {d} equal parts.", f"Color {k} parts.", f"Count all the parts ({d}), then the colored parts ({k})."]
DRAW = lambda d, k: [f"Draw a bar split into {d} equal parts.", f"Shade {k}. Write {d} on the bottom and {k} on top.", f"Say: “{k} {W[d]}”."]

L = dict(
    id="G3_Understand_the_numerators_of_non_unit_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractioncircles", "counters", "grid"],
    grade="Grade 3",
    title="Understand the numerators of non-unit fractions",
    ican="I can say what the numerator and the denominator of a fraction show.",
    ccss="2.G.A.3, 3.NF.A.1",
    wrm="WRM Year 3 · Spring Block 3 · Step 3",
    student_intro="In this lesson we will name fractions with more than 1 part shaded. The bottom number counts all the equal parts. The top number counts the parts we have.",
    warm4=[
        dict(q=big("5 × 7 ="), a="35", slide="5 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("73 − 28 ="), a="45", slide="73 − 28 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'What is the <b>3</b> worth in 836?{choices(["3", "30", "300"])}', a="30",
             slide="What is the 3 worth in 836? 3, 30 or 300?", strand="Place value", when="last month"),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 10, 10, 5], grade="Grade 3")}</div>{big(f"{BOX} dirhams")}', a="75 dirhams",
             slide="Count the money: 50 dh, 10 dh, 10 dh, 5 dh. ___ dirhams", strand="Money", when="last week"),
    ],
    prereq=[
        dict(q=f'Write the fraction that is shaded.<div class="vis">{PIE(4, 1, r=50)}</div>{FR(32)}', a="1/4", slide="Write the fraction that is shaded."),
        dict(q=f'Count the equal parts.<div class="vis">{BAR(6, 0, w=300, h=50)}</div>{big(BOX)}', a="6", slide="How many equal parts are in the bar?"),
        dict(q=f'Circle Yes or No. Are the parts equal?<div class="vis">{rparts([0.15, 0.5], w=240, h=70)}</div>{choices(["Yes", "No"])}', a="No", slide="Are the parts equal?"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: all the equal parts in the whole"), ("numerator", "the top number: the parts we count"),
               ("non-unit fraction", "the numerator is more than 1, like 3/5")],
        svg=col(BAR(5, 3, w=420, h=66), xeq([(3, 5)], fs=48), gap=10),
        rule="The denominator counts ALL the equal parts in the whole. The numerator counts the parts we have. 3/5 is 3 lots of 1/5.",
        stem="The whole is split into ___ equal parts. ___ parts are shaded. The fraction is ___.",
    ),
    ido=[
        dict(prompt="Write the fraction that is shaded.", svg=PIE(3, 2), work=FR(), a="3 equal parts. 2 are shaded. 2/3"),
        dict(prompt="Write the fraction that is shaded. Complete the sentence.", svg=BAR(5, 2), work=FR() + LOTF(2, 5), a="2/5. 2/5 is 2 lots of 1/5."),
        dict(prompt="Circle the non-unit fractions.", svg=cards2([(1, 6), (4, 6), (1, 3), (5, 8)], fs=44, write=False, ch=130),
             work="", a="4/6 and 5/8"),
    ],
    wedo=[
        dict(prompt="Write the fraction that is shaded.", svg=GRID(2, 2, 3, s=64), work=FR(), a="4 equal parts. 3 are shaded. 3/4"),
        dict(prompt="Shade 3/8 of the bar.", svg=BAR(8, 0, w=300, h=130, write=True), work="", a="Any 3 of the 8 parts shaded."),
        dict(prompt="Complete the sentence.", svg=BAR(4, 3), work=LOTF(3, 4), a="3"),
        dict(prompt="Circle the non-unit fraction in each pair.", svg="",
             work=choices(["1/3", "2/3"]) + choices(["5/9", "1/9"]) + choices(["1/2", "7/10"]), a="2/3, 5/9 and 7/10"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=BAR(8, 5, w=300, h=130),
             work=fr(f'{BOX} out of {BOX} equal parts are shaded.'), a="5 out of 8"),
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=PIE(5, 2), work=FR(), a="2/5"),
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=GRID(3, 3, 4, s=46), work=FR(), a="4/9"),
        dict(stars=2, prompt="Shade 2/5 of each shape.", svg=row(BAR(5, 0, w=220, h=110, write=True), cparts([0, 0.2, 0.4, 0.6, 0.8], r=58, write=True), gap=40),
             work="", a="Any 2 of the 5 parts shaded in each shape."),
        dict(stars=2, wide=True, prompt="Circle all the non-unit fractions.", svg=cards2([(1, 7), (4, 7), (1, 2), (3, 10), (1, 9), (6, 9)], fs=38, write=False, ch=116),
             work="", a="4/7, 3/10 and 6/9"),
        dict(stars=2, prompt="The denominator is 6. Write a unit fraction and a non-unit fraction.", svg="",
             work=fr(f'Unit fraction: {SFB}') + fr(f'Non-unit fraction: {SFB}'), a="Unit: 1/6. Non-unit: 2/6, 3/6, 4/6, 5/6 or 6/6."),
        dict(stars=3, prompt="Rosie says 3/5. Whitney says 3/8. Dexter says 5/8. Who is right?", svg=BAR(8, 3, w=300, h=130),
             work=choices(["Rosie", "Whitney", "Dexter"]), a="Whitney: 3/8. Rosie used the white parts as the denominator. Dexter counted the white parts."),
        dict(stars=3, prompt="Write the fraction shaded in each circle. What is the same? What is different?",
             svg=row(col(PIE(6, 3, r=56), FR(30), gap=6), col(PIE(4, 3, r=56), FR(30), gap=6), gap=50),
             work=fr(f'The same: the numerator is {BOX}.') + fr(f'Different: the denominators are {BOX} and {BOX}.'),
             a="3/6 and 3/4. Same: the numerator is 3. Different: the denominators are 6 and 4."),
    ],
    exit=[
        dict(prompt="A shape has 7 equal parts. 5 parts are shaded. Write the fraction that is shaded.", svg=BAR(7, 5, w=300, h=120), work=FR(), a="5/7"),
        dict(prompt="Complete.", svg=BAR(6, 5, w=280, h=110), work=LOTF(5, 6), a="5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 3 · Understand the numerators of non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1botxyV4G63gFWpusTvpJStqteRiBy-Ce/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The denominator is the number of equal parts in the whole; the numerator is how many of those parts we count: “The whole is split into ___ equal parts. ___ parts are shaded.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator counts ALL the equal parts, shaded and not shaded. A non-unit fraction has a numerator more than 1, and it is that many lots of the unit fraction.</div>
<h4>Key model</h4><p>Circles, bars and grids cut into equal parts, some shaded. Count all the parts, then the shaded parts.</p>
<h4>Avoid</h4><p>Comparing fractions or equivalence (later steps). Do not call the numerator “the shaded number”: it is the number of parts we count.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, subtract 2-digit numbers, place value, money in dirhams.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a unit fraction: 1/4.</li><li>Count equal parts: 6.</li><li>Equal or not equal: No.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name 1/4 or count the parts, review unit fractions with folded paper strips before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>denominator</b> = the bottom number: all the equal parts</li><li><b>numerator</b> = the top number: the parts we count</li><li><b>non-unit fraction</b> = numerator more than 1</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts in all? That is the denominator.”</li><li>“How many are shaded? That is the numerator.”</li><li>“3/5 is 3 lots of 1/5.”</li></ul>
<h4>Routine</h4><p>Count all the parts (bottom), count the shaded parts (top), say the stem, write the fraction.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A circle in 3 with 2 shaded: 2/3.</li><li>A bar in 5 with 2 shaded: 2/5 is 2 lots of 1/5.</li><li>Sort unit and non-unit fractions.</li></ol>
<h4>Watch for</h4><ul><li><b>Shaded over white (2/1):</b> “The bottom counts ALL the parts.”</li><li><b>Fraction upside down:</b> “All the parts go on the bottom.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts all the parts (denominator), partner B counts the shaded parts (numerator); both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Shading 8 parts for 3/8:</b> “The 8 is the parts in the whole. Shade 3.”</li><li><b>Choosing the larger denominator as non-unit:</b> “Look at the TOP number.”</li></ul>
<h4>If stuck</h4><p>Use a paper strip folded into 4; color one part at a time and count: 1 quarter, 2 quarters, 3 quarters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count all parts, count shaded parts, write the fraction. Leave the ★★★ problems until the routine is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 equal parts, 5 shaded: 5/7. Shows: reads both numbers.</li><li>5/6 is 5 lots of 1/6. Shows: the numerator counts unit parts.</li></ul>
<h4>Show call</h4><p>A bar of 7 equal parts with 2 shaded. Sam writes 2/5. Lina writes 2/7. “Who is right?” (Lina. Sam used only the white parts for the bottom.)</p>""",
    "Sheet": sheet_guide("“The whole is split into ___ equal parts. ___ parts are shaded. The fraction is ___.” “___/___ is ___ lots of 1/___.”",
                         "Fraction strips, paper circles, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply facts", "subtract 2-digit numbers", "place value", "money in dirhams"],
                             "Read the boxes aloud. Have counters, base 10 blocks and plain dirham coins on the table.")
L["learn_guide"] = _gd(intro="In this lesson we will name fractions with more than 1 part shaded.",
    point="A fraction counts equal parts: the denominator says how many equal parts make the whole, the numerator says how many of them we have. 3/5 is 3 lots of 1/5.",
    ell="Pre-teach 3 words with gestures: denominator (point down, sweep the whole shape), numerator (point up, tap the shaded parts), non-unit.",
    student="“The whole is split into ___ equal parts. ___ parts are shaded.” Rehearse: choral, partner, alone.",
    tier2="Fold a paper strip into 5. Shade 3. Count all 5, then the 3 shaded. Label the top and bottom numbers in two colors.",
    watch="Students who write 3/2 (shaded over white). Response: “The bottom number is ALL the parts.”")

T = lambda d, k: [FB(d, k)]
finish(L, {
    "prereq": [
        dict(intro="In this problem we name a unit fraction.", point="1 of 4 equal parts is 1/4.", say="“1 of 4 equal parts.”",
             ell="Frame: “1 of ___ parts is shaded.”", tier2="Fold a paper circle into 4.", watch="Writing 1/3 (counts the white parts). Response: “Count ALL the parts.”", tools=[FC(4, 1)],
             support=S(["Cut a paper circle into 4 equal parts.", "Color 1 part: 1 of 4 parts."], ["Draw the circle in 4 parts.", "Write 4 on the bottom, 1 on top."],
                       "“1 of 4 equal parts is 1 quarter.”", [FC(4, 1), FB(4, 1)], "Fold a paper square in 4 and color 1 part too.")),
        dict(intro="In this problem we count equal parts.", point="The bar has 6 equal parts: count the spaces, not the lines.", say="“Touch each part.”",
             ell="Frame: “There are ___ equal parts.”", tier2="Touch and count with a finger.", watch="Writing 7 (counts the lines). Response: “Count the spaces.”", tools=T(6, 0),
             support=S(["Take a strip folded into 6.", "Touch and count each part: 6."], ["Draw the bar.", "Put a dot in each part, then count the dots."],
                       "“Count the spaces, not the lines.”", T(6, 0), "Put 1 counter in each part and count the counters.")),
        dict(intro="In this problem we check the parts are equal.", point="Fractions need equal parts. These parts are not the same size.", say="“Same size?”",
             ell="Forced choice: “equal or not equal?”", tier2="Cut paper strips and compare.", watch="Saying yes (counts 3 parts). Response: “Are they the same size?”",
             stuck="Gate: if equal parts are not secure, fold paper shapes before the lesson.", tools=T(3, 0),
             support=S(["Cut 3 parts of a strip in different sizes.", "Lay one part on another: not the same size."], ["Draw the bar.", "Mark the big part and the small part."],
                       "“Fraction parts must be equal.”", T(3, 0), "Fold a strip in 3 equal parts and lay it next to the picture.")),
    ],
    "ido": [
        dict(intro="In this problem we find the fraction of a circle.", point="3 equal parts make the whole and 2 are shaded: 2/3. The numerator counts the shaded parts.",
             steps=["Count all the parts: 3. Write 3 on the bottom.", "Count the shaded parts: 2. Write 2 on top.", "Say: “two thirds”."],
             say="“How many equal parts altogether? That is the denominator.”", student="“The whole is split into 3 equal parts. 2 parts are shaded.”",
             ell="Point to each part as you count; students echo.", tier2="Color a paper circle in 3.",
             watch="Writing 2/1 (shaded over white). Response: “The bottom counts ALL the parts.”", tools=[FC(3, 2)],
             support=S(["Cut a paper circle into 3 equal parts.", "Color 2 parts.", "Count all (3), then colored (2)."], DRAW(3, 2),
                       "“3 equal parts. 2 parts are shaded: 2 thirds.”", [FC(3, 2), FB(3, 2)], "Use 3 third pieces from a fraction set: take 2.")),
        dict(intro="In this problem we find the fraction of a bar and say it as lots of 1/5.", point="All 5 equal parts go on the bottom; the 2 shaded parts go on top. 2/5 is 2 lots of 1/5.",
             steps=["Count all the parts: 5.", "Count the shaded parts: 2.", "Write 2/5.", "Each shaded part is 1/5: 2 lots of 1/5."],
             say="“First ALL the parts. Then the shaded parts.”", student="“2/5 is 2 lots of 1/5.”",
             ell="Frame: “___ out of ___ equal parts.”", tier2="Use a 5-part fraction strip.",
             watch="Writing 5/2 (upside down). Response: “All the parts go on the bottom.”", tools=T(5, 2),
             support=S(FOLD(5, 2), DRAW(5, 2), "“2 fifths is 2 lots of 1 fifth.”", T(5, 2), "Write 1 fifth in each shaded part, then count them.")),
        dict(intro="In this problem we sort unit and non-unit fractions.", point="A unit fraction has numerator 1. A non-unit fraction has a numerator more than 1: more than 1 part.",
             steps=["Look at the top number.", "Is it 1? Unit fraction.", "More than 1? Non-unit. Circle it."],
             say="“Is the numerator 1?”", student="“4/6 is a non-unit fraction because the numerator is more than 1.”",
             ell="Forced choice for each card: “unit or non-unit?”", tier2="Underline the numerator in red.",
             watch="Choosing by the denominator. Response: “Look at the TOP number.”", tools=[FB(6, 4), FB(8, 5)],
             support=S(["Make each fraction with fraction strips.", "1 piece: unit fraction. More than 1 piece: non-unit."], ["Draw a bar for each card.", "Shade the top number of parts.", "More than 1 shaded part: circle it."],
                       "“Look at the top number: is it 1?”", [FB(6, 4), FB(8, 5), FB(3, 1)], "Cover the bottom number with a finger and read only the top.")),
    ],
    "wedo": [
        dict(intro="In this problem we find the fraction of a square.", point="4 equal parts, 3 shaded: 3/4.",
             steps=["Partner A counts all the parts.", "Partner B counts the shaded parts.", "Both write 3/4."],
             ell="Partners say the stem in turn.", tier2="Cover the shaded squares with counters.", watch="Writing 3/1. Response: “How many parts in the WHOLE square?”", tools=T(4, 3),
             support=S(["Fold a square paper into 4 equal parts.", "Color 3 parts.", "Count all (4), then colored (3)."], DRAW(4, 3),
                       "“3 of 4 equal parts: 3 quarters.”", T(4, 3), "Build it with 4 square tiles; turn 3 tiles over.")),
        dict(intro="In this problem we shade a fraction.", point="The 8 says 8 equal parts (the bar has them). The 3 says shade 3.",
             steps=["Read 3/8: 3 of 8 parts.", "Shade 3 parts.", "Count to check."],
             ell="Frame: “I shaded ___ parts.”", tier2="Put 3 counters on the bar first.", watch="Shading 8 parts. Response: “The top number tells how many to shade.”", tools=T(8, 3),
             support=S(["Fold a strip into 8 equal parts.", "Color 3 parts, saying 1, 2, 3."], ["Shade 3 parts of the 8.", "Count the shaded parts to check."],
                       "“The bottom number says 8 parts. The top number says shade 3.”", T(8, 3), "Shade the parts next to each other so they are easy to count.")),
        dict(intro="In this problem we see 3/4 as 3 lots of 1/4.", point="Each shaded part is 1/4. 3 of them make 3/4.",
             steps=["Touch each shaded part: “1/4”.", "Count: 1, 2, 3 quarters.", "Write 3."],
             ell="Chorus: “3/4 is 3 lots of 1/4.”", tier2="Put one counter on each quarter as you count.", watch="Writing 4. Response: “How many SHADED quarters?”", tools=T(4, 3),
             support=S(["Take 3 quarter pieces from a fraction set.", "Put them on a whole: 3 quarters."], ["Draw the bar in 4 parts. Shade 3.", "Write 1 quarter in each shaded part."],
                       "“3 quarters is 3 lots of 1 quarter.”", [FB(4, 3), {"k": "fractionstrips", "label": "Quarters"}], "Count in quarters aloud: 1 quarter, 2 quarters, 3 quarters.")),
        dict(intro="In this problem we find the non-unit fraction in each pair.", point="Non-unit: the numerator is more than 1.",
             steps=["Look at the top numbers.", "Which is more than 1?", "Circle it."],
             ell="Point and say: “unit” or “non-unit”.", tier2="Cover the denominator with a finger.",
             watch="Picking 1/9 over 5/9. Response: “Look at the numerator.”", tools=[FB(3, 2), FB(9, 5), FB(10, 7)],
             support=S(["Make 1/3 and 2/3 with strips.", "1 piece or more than 1 piece?"], ["Draw a bar for each pair.", "Shade the top number of parts."],
                       "“More than 1 part: non-unit.”", [FB(3, 2), FB(9, 5), FB(10, 7)], "Students hold up 1 finger for unit, 2 or more for non-unit.")),
    ],
    "youdo": [
        dict(intro="Complete the sentence about the bar.", point="8 equal parts, 5 shaded: 5 out of 8.",
             steps=["1. Count all the parts: 8.", "2. Count the shaded parts: 5.", "3. Write 5 and 8."],
             tell="“All the parts go in the second box.”", ell="Frame: “___ out of ___ equal parts are shaded.”",
             tier2="Touch and count.", watch="Writing 5 out of 3. Response: “Count ALL 8 parts.”", tools=T(8, 5),
             support=S(FOLD(8, 5), DRAW(8, 5), "“5 out of 8 parts are shaded.”", T(8, 5), "Count the white parts too: 3. 5 and 3 make 8.")),
        dict(intro="Write the fraction of the circle.", point="5 equal parts, 2 shaded: 2/5.",
             steps=["1. Count all the parts.", "2. Count the shaded parts.", "3. Write the fraction."],
             tell="“Dot each part as you count.”", ell="Frame: “The fraction is ___.”",
             tier2="Put a counter in each part.", watch="Writing 2/3. Response: “Count all the parts, shaded and white.”", tools=[FC(5, 2)],
             support=S(["Cut a paper circle into 5 equal parts.", "Color 2 parts.", "Count all (5), then colored (2)."], DRAW(5, 2),
                       "“2 of 5 equal parts: 2 fifths.”", [FC(5, 2), FB(5, 2)], "Number each part 1 to 5 as you count.")),
        dict(intro="Write the fraction of the grid.", point="9 equal squares, 4 shaded: 4/9.",
             steps=["1. Count all the squares: 9.", "2. Count the shaded squares: 4.", "3. Write 4/9."],
             tell="“3 rows of 3 squares.”", ell="Frame: “4 out of ___.”",
             tier2="Count row by row.", watch="Writing 4/3 (one row). Response: “Count ALL the squares.”", tools=[FB(9, 4), {"k": "array", "rows": 3, "cols": 3}],
             support=S(["Make a 3 by 3 square with 9 tiles.", "Color 4 tiles.", "Count all (9), then colored (4)."], ["Draw the grid. Count row by row: 3, 6, 9.", "Shade 4. Write 4 over 9."],
                       "“9 equal squares. 4 are shaded: 4 ninths.”", [FB(9, 4), {"k": "array", "rows": 3, "cols": 3}], "Cross off each square as you count it.")),
        dict(intro="Shade 2/5 of each shape.", point="The shapes already have 5 equal parts. Shade 2 parts in each.",
             steps=["1. Count the parts: 5.", "2. Shade 2 parts.", "3. Do the next shape."],
             tell="“The top number tells how many to shade.”", ell="Frame: “I shaded 2 of 5 parts.”",
             tier2="Put 2 counters on first.", watch="Shading 5. Response: “The 5 is the whole. Shade 2.”", tools=[FB(5, 2), FC(5, 2)],
             support=S(["Fold a strip into 5 parts. Color 2.", "Cut a paper circle into 5 parts. Color 2."], ["Shade 2 parts in each shape.", "Count the shaded parts: 2 and 2."],
                       "“2 fifths: shade 2 of the 5 parts.”", [FB(5, 2), FC(5, 2)], "Say “1 fifth, 2 fifths” as you shade.")),
        dict(intro="Circle all the non-unit fractions.", point="Non-unit: the numerator is more than 1.",
             steps=["1. Look at each top number.", "2. More than 1? Circle it.", "3. Check all 6 cards."],
             tell="“Only look at the top.”", ell="Point and say “unit” or “non-unit”.",
             tier2="Cover the bottom numbers with a strip of paper.", watch="Circling 1/9 or missing 3/10. Response: “Is the top number 1?”", tools=[FB(7, 4), FB(10, 3), FB(9, 6)],
             support=S(["Make each fraction with fraction strips.", "1 piece: unit. More than 1 piece: non-unit."], ["Cover the bottom numbers with a strip of paper.", "Circle each top number more than 1."],
                       "“Non-unit: the top number is more than 1.”", [FB(7, 4), FB(10, 3), FB(9, 6)], "Sort the 6 cards into two piles: unit and non-unit.")),
        dict(intro="Make a unit fraction and a non-unit fraction with denominator 6.", point="The denominator 6 goes on the bottom. Unit: top is 1. Non-unit: top is more than 1.",
             steps=["1. Write 6 on the bottom of both.", "2. Unit: write 1 on top.", "3. Non-unit: write 2, 3, 4, 5 or 6 on top."],
             tell="“You choose the top number.”", ell="Frame: “Unit: 1/6. Non-unit: ___/6.”",
             tier2="Use a 6-part strip; shade 1, then more.", watch="Writing 6/1. Response: “The 6 goes on the bottom.”", tools=[FB(6, 1), FB(6, 4)],
             support=S(["Fold a strip into 6 parts.", "Color 1 part: 1 sixth (unit).", "Color more parts: a non-unit fraction."], ["Draw a bar in 6 parts. Shade 1.", "Draw another. Shade 4."],
                       "“Same bottom number, different top numbers.”", [FB(6, 1), FB(6, 4)], "Partners compare: did you choose the same non-unit fraction?")),
        dict(intro="Decide who is right.", point="8 equal parts, 3 shaded: 3/8. Rosie used the 5 white parts as the bottom. Dexter counted the white parts on top.",
             student="“Whitney is right. There are 8 equal parts and 3 are shaded.”",
             steps=["1. Count all the parts: 8.", "2. Count the shaded parts: 3.", "3. Check each child.", "4. Circle Whitney."],
             tell="“Which child counted ALL the parts?”", ell="Frame: “___ is right because ___.”",
             tier2="Label each part S (shaded) or W (white).", watch="Choosing Rosie. Response: “Is the whole 5 parts or 8 parts?”",
             reveals="Whether the student knows the denominator counts all the parts. Skip if overloaded.", tools=T(8, 3),
             support=S(FOLD(8, 3) + ["The white parts are 5: Rosie used them."], ["Draw the bar. Count all 8 parts.", "Shade 3. Write 3 over 8."],
                       "“The bottom number is all the parts: 8.”", T(8, 3), "Act it out: 8 students stand, 3 raise a hand. What fraction raised a hand?")),
        dict(intro="Name two fractions and say what is the same and what is different.", point="3/6 and 3/4: the same numerator (3 parts shaded), different denominators (6 and 4 equal parts).",
             student="“Both have 3 shaded parts. The circles have 6 and 4 equal parts.”",
             steps=["1. Write each fraction.", "2. Same top: 3.", "3. Different bottom: 6 and 4."],
             tell="“Look at the top numbers, then the bottom numbers.”", ell="Frame: “The same: ___. Different: ___.”",
             tier2="Point to the numerators, then the denominators.", watch="Saying they are equal. Response: “Same number of parts shaded. Are the parts the same size?”",
             reveals="Reads the numerator and denominator separately. No comparing today.", tools=[FC(6, 3), FC(4, 3)],
             support=S(["Cut one circle into 6 parts and one into 4 parts.", "Color 3 parts of each."], ["Draw both circles.", "Write the top numbers in red, the bottom numbers in blue."],
                       "“Same number of parts shaded. Different number of parts in the whole.”", [FC(6, 3), FC(4, 3)], "Lay the two circles side by side and talk about the part sizes.")),
    ],
    "exit": [
        dict(intro="Write the fraction.", point="7 equal parts, 5 shaded: 5/7.",
             ell="Read the task aloud once.", tier2="Picture on the sheet; no prompting.", watch="Writing 5/2 or 7/5. Note it for tomorrow.", reveals="Reads numerator and denominator.", tools=T(7, 5),
             support=S(FOLD(7, 5), DRAW(7, 5), "“7 equal parts, 5 shaded: 5 sevenths.”", T(7, 5), "Reteach tomorrow with a strip of 7 if needed.")),
        dict(intro="Write how many lots of 1/6.", point="5/6 is 5 lots of 1/6.",
             ell="Read the task aloud once.", tier2="Bar on the sheet; no prompting.", watch="Writing 6. Note it for tomorrow.", reveals="The numerator counts unit parts.", tools=T(6, 5),
             support=S(["Take 5 sixth pieces from a fraction set.", "Count them: 5 lots of 1 sixth."], ["Draw the bar in 6 parts. Shade 5.", "Write 1 sixth in each shaded part."],
                       "“5 sixths is 5 lots of 1 sixth.”", T(6, 5), "Reteach tomorrow by counting in sixths.")),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find 5 × 7.", steps=["5 groups of 7, or 7 groups of 5.", "Count in 5s: 5, 10, 15, 20, 25, 30, 35.", "Write 35."],
        point="5 × 7 is 7 fives: count in 5s seven times.", ell="Frame: “5 times 7 is ___.”",
        tier2="Count in 5s on fingers: one hand of 5 for each jump.", watch="Writing 12 (adds). Response: “Times means groups. 7 groups of 5.”",
        tools=[{"k": "array", "rows": 5, "cols": 7, "showTotal": True}],
        support=dict(concrete=["Make 7 cups of 5 counters.", "Count in 5s: 35."], visual=["Draw a 5 by 7 array.", "Count each column in 5s."],
                     say="“7 fives is 35.”", ideas="Use a number line: 7 jumps of 5.", tools=[{"k": "equalgroups", "groups": 7, "each": 5, "total": 35}])),
    _gd(intro="In this box we find 73 − 28.", steps=["Take away 20: 53.", "Take away 3: 50.", "Take away 5: 45."],
        point="Taking 28 in parts (20, 3, 5) keeps each jump easy; stopping at 50 avoids an exchange.", ell="Frame: “73 take away 28 is ___.”",
        tier2="Build 73 with base 10; exchange 1 ten for 10 ones.", watch="Writing 55 (8 − 3). Response: “3 take away 8? Exchange a ten.”",
        tools=[{"k": "numberline", "from": 40, "to": 75, "step": 1, "labels": "all", "open": True, "jumps": [[73, 53, "−20"], [53, 50, "−3"], [50, 45, "−5"]]},
               {"k": "column", "op": "−", "a": 73, "b": 28}],
        support=dict(concrete=["Make 73: 7 rods, 3 cubes.", "Swap 1 rod for 10 cubes.", "Take away 2 rods and 8 cubes: 45."], visual=["Draw a number line from 73.", "Jump back 20, 3, then 5."],
                     say="“Take 28 away in small jumps.”", ideas="Check: 45 + 28 = 73.", tools=[{"k": "bundles", "tens": 7, "ones": 3}])),
    _gd(intro="In this box we find what the 3 is worth.", steps=["Find the place of the 3: tens.", "3 tens = 30.", "Circle 30."],
        point="A digit's value depends on its place: the 3 is in the tens place, so it is 3 tens.", ell="Frame: “The 3 is in the tens. It is worth 30.”",
        tier2="Build 836 with base 10.", watch="Circling 3. Response: “Which place is it in?”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 836}],
        support=dict(concrete=["Build 836: 8 flats, 3 rods, 6 cubes.", "Point to the 3 rods: 30."], visual=["Draw a place value chart: H, T, O.", "Write 8, 3, 6.", "The 3 under T is 30."],
                     say="“3 tens is 30.”", ideas="Ask: what is the 8 worth? (800)", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 836}])),
    _gd(intro="In this box we count dirham coins.", steps=["Start with the biggest coin: 50.", "Count on 10, 10: 60, 70.", "Count on 5: 75 dirhams."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 4 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [50, 10, 10, 5], "grade": "Grade 3"}],
        support=dict(concrete=["Lay out play coins: 50, 10, 10, 5 dh.", "Count on: 50, 60, 70, 75."], visual=["Number line 0 to 80.", "Jump 50, 10, 10, 5."],
                     say="“75 dirhams.”", ideas="Ask: how many more to make 100 dirhams? (25)", tools=[{"k": "coins", "coins": [50, 10, 10, 5], "grade": "Grade 3"}])),
]

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [5]}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "numberline", "from": 40, "to": 75, "step": 1, "labels": "all", "open": True, "jumps": [[73, 53, "−20"], [53, 50, "−3"], [50, 45, "−5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 73, "parts": [28, "?"], "answer": 45}, {"k": "column", "op": "-", "a": 73, "b": 28, "mode": "steps"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 836}, {"k": "base10", "a": 836, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 836, "split": True}],
        [{"k": "coins", "coins": [50, 10, 10, 5], "grade": "Grade 3"}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 70, "+10"], [70, 75, "+5"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "partition", "shape": "circle", "parts": 4, "shade": 1}],
        [{"k": "fractionbar", "den": 6, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "partition", "shape": "rectangle", "parts": 6}],
        [{"k": "fractionbar", "den": 3, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "partition", "shape": "rectangle", "parts": 3}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}, {"k": "partition", "shape": "circle", "parts": 3, "shade": 2}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "partition", "shape": "rectangle", "parts": 5, "shade": 2}],
        [{"k": "fractionbar", "den": 6, "shaded": 4}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 4}, {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 4}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "partition", "shape": "rectangle", "parts": 8, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 2}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "partition", "shape": "rectangle", "parts": 8, "shade": 5}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "partition", "shape": "circle", "parts": 5, "shade": 2}],
        [{"k": "fractionbar", "den": 9, "shaded": 4}, {"k": "paperfold", "shape": "strip", "parts": 9, "shade": 4}, {"k": "partition", "shape": "rectangle", "parts": 9, "shade": 4}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "partition", "shape": "rectangle", "parts": 5, "shade": 2}],
        [{"k": "fractionbar", "den": 7, "shaded": 4}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 4}, {"k": "partition", "shape": "rectangle", "parts": 7, "shade": 4}],
        [{"k": "fractionbar", "den": 6, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 1}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "partition", "shape": "rectangle", "parts": 8, "shade": 3}],
        [{"k": "fractionbar", "den": 6, "shaded": 3, "labelParts": True}, {"k": "partition", "shape": "circle", "parts": 6, "shade": 3}, {"k": "fractionstrips", "dens": [1, 4, 6], "shade": {"6": 3, "4": 3}}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "partition", "shape": "rectangle", "parts": 7, "shade": 5}],
        [{"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 5}, {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 5}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 5, "total": 35}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "base10", "a": 73, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 75, "step": 1, "labels": "all", "open": True, "jumps": [[73, 53, "−20"], [53, 50, "−3"], [50, 45, "−5"]]}),
        ({"k": "base10", "a": 836, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 836}),
        ({"k": "coins", "coins": [50, 10, 10, 5], "grade": "Grade 3"}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 70, "+10"], [70, 75, "+5"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "fractionbar", "den": 6, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 0}),
    ],
    "ido": [
        ({"k": "fractioncircles", "den": 3, "shaded": 2}, {"k": "fractionbar", "den": 3, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 4}, {"k": "fractionbar", "den": 6, "shaded": 4}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}, {"k": "fractionbar", "den": 3, "shaded": 2}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "fractioncircles", "den": 5, "shaded": 2}, {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "areatiles", "cols": 3, "rows": 3}, {"k": "grid", "cols": 3, "rows": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 4}, {"k": "fractionbar", "den": 7, "shaded": 4}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "fractionbar", "den": 6, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "fractioncircles", "den": 6, "shaded": 3}, {"k": "fractionbar", "den": 6, "shaded": 3, "labelParts": True}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionbar", "den": 7, "shaded": 5}),
        ({"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "fractionbar", "den": 6, "shaded": 5}),
    ],
})
