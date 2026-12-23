"""G3 · Understand the whole.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 1 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: bars, circles, grids and hexagons cut into equal and unequal parts, bars to
shade up to the whole, part-whole models with stacked fractions, a bar under a paint spill. Grade 3 focus: the
number of equal parts in 1 whole, the unit fraction, and the parts that make 1 whole (3/7 and 4/7 make 1). No
improper fractions beyond n/n = 1, no comparing (W09). Upgraded 24 Nov: warm4, student intro, full notes."""
from defs._yb20 import (BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, cards2, barsm, gshape, rparts,
                        cparts, hexparts, triparts, row, lab, paint_bar, pw, NC, SFB)
from defs._w07_g3 import clock
from lessons import money_svg

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
BAR = lambda d, k, w=260, h=110, write=False: barsm(d, k, n=1, w=w, h=h, write=write) if write else NC(barsm(d, k, n=1, w=w, h=h))
GRID = lambda rows, cols, k=0, s=50: NC(gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k)))
ONE = lambda: big(f'{SFB} = 1 whole')
MAKE1 = lambda n, d: big(f'{n}/{d} + {SFB} = 1')
FB = lambda d, k: [{"k": "fractionbar", "den": d, "shaded": k}]
PW = lambda parts: [{"k": "partwhole", "whole": "1", "parts": parts}]

L = dict(
    id="G3_Understand_the_whole", warm_h=30, check_h=48,
    tools=["fractionbar", "partwhole", "grid", "counters"],
    grade="Grade 3",
    title="Understand the whole",
    ican="I can say how many equal parts make 1 whole and find the parts needed to make 1 whole.",
    ccss="3.NF.A.1",
    wrm="WRM Year 4 · Spring Block 3 · Step 1",
    student_intro="In this lesson we will count the equal parts in 1 whole. We find the parts that make 1 whole.",
    warm4=[
        dict(q=big("8 × 4 ="), a="32", slide="8 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("415 + 286 ="), a="701", slide="415 + 286 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Count the money.<div class="vis">{money_svg([1], [25, 10], grade="Grade 3")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 1 and 35 dh",
             slide="Count the money: QR 1, 25 dh and 10 dh. QR ___ and ___ dh", strand="Money", when="last term"),
        dict(q=f'Write the time.<div class="vis">{clock(8, 55, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="8:55",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'What fraction is shaded?<div class="vis">{BAR(5, 2, w=230, h=60)}</div>{FR(32)}', a="2/5", slide="What fraction is shaded?"),
        dict(q=f'Circle the unit fraction.{choices(["1/6", "4/6"])}', a="1/6", slide="Which is a unit fraction: 1/6 or 4/6?"),
        dict(q=f'Are the parts equal?<div class="vis">{cparts([0, 0.3, 0.55], r=48)}</div>{choices(["Yes", "No"])}', a="No", slide="Are the parts of the circle equal?"),
    ],
    intro=dict(
        vocab=[("whole", "all the parts together"), ("equal parts", "parts that are the same size"),
               ("unit fraction", "1 equal part of the whole, like 1/6")],
        svg=BAR(6, 6, w=420, h=70),
        rule="The denominator tells how many equal parts make 1 whole. All the parts make 1 whole: 6/6 = 1.",
        stem="There are ___ equal parts in 1 whole. Each part is 1/___.",
    ),
    ido=[
        dict(prompt="How many equal parts make 1 whole? Write each part.", svg=BAR(4, 0), work=big(f'{BOX} parts') + FR(), a="4 equal parts. Each part is 1/4."),
        dict(prompt="All the parts are shaded. Write the fraction.", svg=NC(cparts([k / 8 for k in range(8)], r=74, shade=range(8))), work=ONE(), a="8/8 = 1 whole"),
        dict(prompt="Shade more parts to make 1 whole.", svg=BAR(5, 3, write=True), work=MAKE1(3, 5), a="Shade 2 more. 3/5 + 2/5 = 1"),
    ],
    wedo=[
        dict(prompt="Circle all the shapes with equal parts.",
             svg=row(lab(GRID(2, 3, s=40), "A"), lab(cparts([0, 0.4, 0.7], r=50), "B"), lab(hexparts(r=56, n=3), "C"), lab(rparts([0.15, 0.5, 0.7], w=130, h=80), "D"), gap=22),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(prompt="Shade more parts to make 1 whole.", svg=BAR(7, 3, write=True), work=MAKE1(3, 7), a="Shade 4 more. 3/7 + 4/7 = 1"),
        dict(prompt="Complete the part-whole model.", svg=pw("1", [(5, 9), None]), work="", a="4/9"),
        dict(prompt="Wafa says, “This shape shows quarters because it has 4 parts.” Is Wafa right?", svg=rparts([0.1, 0.4, 0.6], w=260, h=110),
             work=choices(["Yes", "No"]), a="No. The parts are not equal, so they are not quarters."),
    ],
    youdo=[
        dict(stars=1, prompt="How many equal parts make 1 whole? Write each part.", svg=BAR(6, 0), work=big(f'{BOX} parts') + FR(), a="6 equal parts. Each part is 1/6."),
        dict(stars=1, prompt="All the parts are shaded. Write the fraction.", svg=GRID(3, 3, 9, s=46), work=ONE(), a="9/9 = 1 whole"),
        dict(stars=1, prompt="Circle all the shapes with equal parts.",
             svg=row(lab(NC(cparts([0, 1 / 3, 2 / 3], r=50)), "A"), lab(rparts([0.18, 0.4], w=130, h=80), "B"), lab(GRID(2, 2, s=46), "C"), lab(triparts(0.35, w=110, h=96), "D"), gap=22),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=2, prompt="Shade more parts to make 1 whole.", svg=BAR(8, 5, write=True), work=MAKE1(5, 8), a="Shade 3 more. 5/8 + 3/8 = 1"),
        dict(stars=2, prompt="Complete to make 1 whole.", svg="", work=MAKE1(2, 7) + big(f'1 = 7/12 + {SFB}'), a="5/7 and 5/12"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pw("1", [(3, 10), None, (2, 10)]), work="", a="5/10"),
        dict(stars=3, prompt="The bar has 6 equal parts. Paint covers 3 parts. What fractions could be shaded? Circle all.", svg=paint_bar(6, {0}, {1, 2, 3}, w=360),
             work=choices(["1/6", "2/6", "3/6", "4/6", "5/6"]), a="1/6, 2/6, 3/6 or 4/6"),
        dict(stars=3, prompt="Eman says, “4/4 is less than 1 whole.” Explain why Eman is wrong.", svg=BAR(4, 4),
             work=choices(["4/4 is all 4 parts.", "4/4 has 4 on top."]), a="4/4 is all 4 parts: 1 whole."),
    ],
    exit=[
        dict(prompt="A whole is split into 5 equal parts. What fraction is each part?", svg="", work=FR(), a="1/5"),
        dict(prompt="6/10 is shaded. What fraction makes 1 whole?", svg=BAR(10, 6, w=300, h=100), work=MAKE1(6, 10), a="4/10"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 1 · Understand the whole"
L["guide_url"] = "https://drive.google.com/file/d/12ToGfo08ejzv2lbjKWFd4OOZUpoDqepn/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The denominator tells how many equal parts make 1 whole, and the parts of a whole add up to 1: “There are ___ equal parts in 1 whole. Each part is 1/___.”</p>
<div class="dnm"><b>Do not miss:</b> parts must be equal to name a fraction. When all the parts are there, it is 1 whole: 6/6 = 1. The shaded and unshaded parts together make the whole.</div>
<h4>Key model</h4><p>Bars, circles and grids cut into equal parts. Count the parts in the whole, then the shaded parts.</p>
<h4>Avoid</h4><p>Improper fractions greater than 1 and comparing fractions (W09). “4 parts, so quarters” without checking the parts are equal.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, add 3-digit numbers, money in QR, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a fraction: 2/5.</li><li>Unit fraction: 1/6.</li><li>Equal parts: No.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read 2/5, review numerator and denominator with a fraction strip before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all the parts together</li><li><b>equal parts</b> = the same size</li><li><b>unit fraction</b> = 1 equal part, like 1/6</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts make 1 whole?”</li><li>“All the parts: that is 1 whole.”</li><li>“How many more parts make the whole?”</li></ul>
<h4>Routine</h4><p>Check the parts are equal, count the parts in the whole, name each part, then find what makes 1 whole.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A bar in 4: each part 1/4.</li><li>A circle in 8, all shaded: 8/8 = 1.</li><li>3/5 shaded: 2/5 more makes 1 whole.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting lines, not parts:</b> “Count the spaces.”</li><li><b>Growing the denominator:</b> “The bar still has 5 parts.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the parts in the whole, partner B counts the shaded parts; both say how many more make 1 whole.</p>
<h4>Watch for</h4><ul><li><b>Shading 7 more for 3/7:</b> “The whole is 7 parts. 3 are done. How many more?”</li><li><b>Calling unequal parts quarters:</b> “Quarters are 4 EQUAL parts.”</li></ul>
<h4>If stuck</h4><p>Use a paper strip folded into equal parts. Color, then count the white parts left.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count the parts in 1 whole, name the unit fraction, find what makes 1. Leave the ★★★ problems until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 equal parts: each is 1/5. Shows: the unit fraction of a whole.</li><li>6/10 + 4/10 = 1. Shows: parts that make the whole.</li></ul>
<h4>Show call</h4><p>Khadija shades 11 parts of a bar of 12 equal parts. Bilal says, “Khadija needs 1/11 more to make 1 whole.” “Is Bilal right?” (No. 1/12 more: 11/12 and 1/12 make 1.)</p>""",
    "Sheet": sheet_guide("“There are ___ equal parts in 1 whole. Each part is 1/___.” “___ and ___ make 1 whole.”",
                         "Fraction strips, paper circles, part-whole mats, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply facts", "add 3-digit numbers", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have a multiplication chart, base ten blocks, plain QR notes and coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will count the equal parts in 1 whole. We find the parts that make 1 whole.",
    point="The denominator is the number of equal parts in 1 whole. All the parts together are the whole, so 6/6 = 1.",
    ell="Pre-teach 3 words with gestures: whole (circle both arms), equal parts (two hands the same height), unit fraction (hold up 1 finger).",
    student="“There are ___ equal parts in 1 whole. Each part is 1/___.” Choral, partner, alone.",
    tier2="Fold a paper strip into 6; label each part 1/6, then count 1/6, 2/6 ... 6/6 = 1 whole.",
    watch="Students who write 5/6 for a whole bar of 6. Response: “Are any parts white? All parts: 1 whole.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we name a fraction.", point="5 equal parts, 2 shaded: 2/5.", ell="Frame: “___ is shaded.”",
             tier2="Touch and count the parts.", watch="Writing 2/3. Response: “Count ALL the parts.”", tools=FB(5, 2)),
        dict(intro="In this problem we find a unit fraction.", point="A unit fraction has numerator 1: 1 part.", ell="Forced choice: “1/6 or 4/6?”",
             tier2="Cover the bottom number.", watch="Choosing 4/6. Response: “A unit fraction is 1 part.”"),
        dict(intro="In this problem we check the parts are equal.", point="Fractions need equal parts.", ell="Forced choice: “equal or not equal?”",
             tier2="Trace a part and lay it on another.", watch="Saying yes (3 parts). Response: “Are they the same size?”",
             stuck="Gate: if equal parts are not secure, fold paper shapes first."),
    ],
    "ido": [
        dict(intro="In this problem we count the parts in 1 whole.", point="4 equal parts make the whole bar, so each part is 1/4 of it.",
             steps=["Run a finger along the whole bar.", "Count the parts: 4.", "Each part is 1/4."],
             say="“This is 1 whole. Count the parts.”", student="“There are 4 equal parts in 1 whole. Each part is 1/4.”",
             ell="Point to each part; students echo.", tier2="Fold a paper strip into 4.",
             watch="Saying 5 (counts the lines). Response: “Count the spaces.”", tools=FB(4, 0)),
        dict(intro="In this problem we see 1 whole.", point="8 equal parts, all 8 shaded: 8/8 is all of the circle, so 8/8 = 1.",
             steps=["Count the parts: 8.", "Count the shaded parts: 8.", "Same numbers: 1 whole."],
             say="“Is any part white?”", student="“8/8 is 1 whole.”",
             ell="Chorus: “All the parts: 1 whole.”", tier2="Put a counter in each part.",
             watch="Writing 8 wholes. Response: “One circle: 1 whole.”", tools=FB(8, 8)),
        dict(intro="In this problem we shade to make 1 whole.", point="5 parts in the whole, 3 shaded. The 2 white parts are 2/5, so 3/5 + 2/5 = 1.",
             steps=["Count the parts: 5.", "Count the shaded parts: 3.", "Shade the 2 white parts.", "Write 2/5."],
             say="“How many more parts make the whole?”", student="“3/5 and 2/5 make 1 whole.”",
             ell="Frame: “___ and ___ make 1 whole.”", tier2="Count on from 3 to 5.",
             watch="Writing 2/8 (adds the denominators). Response: “The bar still has 5 parts.”", tools=FB(5, 3)),
    ],
    "wedo": [
        dict(intro="In this problem we find shapes with equal parts.", point="Only equal parts can name fractions. A: 6 equal squares. C: 3 equal rhombuses.",
             steps=["Look at one shape at a time.", "Are the parts the same size?", "Circle A and C."],
             ell="Forced choice for each: “equal or not equal?”", tier2="Use pattern blocks for C: 3 rhombuses cover a hexagon.",
             watch="Choosing D (4 parts look tidy). Response: “Are the parts the same size?”", tools=[{"k": "patternblocks", "set": "blocks"}]),
        dict(intro="In this problem we shade to make 1 whole.", point="7 parts in the whole, 3 shaded, so 4 more: 3/7 + 4/7 = 1.",
             steps=["Count the white parts: 4.", "Shade them.", "Write 4/7."],
             ell="Partners: A shades, B writes.", tier2="Count on from 3 to 7 on fingers.",
             watch="Shading 7 more. Response: “How many are left white?”", tools=FB(7, 3)),
        dict(intro="In this problem we use a part-whole model.", point="The whole is 1 = 9/9. One part is 5/9, so the other is 4/9.",
             steps=["The whole is 9 ninths.", "One part is 5 ninths.", "5 and 4 make 9: write 4/9."],
             ell="Frame: “5/9 and ___ make 1 whole.”", tier2="Draw a bar of 9. Shade 5.",
             watch="Writing 4/4. Response: “The parts are ninths.”", tools=PW(["5/9", "?"])),
        dict(intro="In this problem we check Wafa's idea.", point="Quarters are 4 EQUAL parts. These 4 parts are not equal.",
             steps=["Count the parts: 4.", "Are they equal? No.", "Circle No."],
             say="“4 parts. Same size?”", student="“No. The parts are not equal.”",
             ell="Thumbs up or down, then the stem.", tier2="Trace one part and compare.",
             watch="Agreeing with Wafa. Response: “Quarters are 4 EQUAL parts.”"),
    ],
    "youdo": [
        dict(intro="Count the parts in 1 whole.", point="6 equal parts in 1 whole: each is 1/6.",
             steps=["1. Count the parts: 6.", "2. Write 6.", "3. Each part is 1/6."],
             tell="“Count the spaces, not the lines.”", ell="Frame: “There are ___ equal parts.”",
             tier2="Touch and count.", watch="Writing 7 (lines). Response: “Count the spaces.”", tools=FB(6, 0)),
        dict(intro="Write the fraction of the grid.", point="9 equal squares, all shaded: 9/9 = 1 whole.",
             steps=["1. Count all the squares: 9.", "2. Count the shaded: 9.", "3. Write 9/9 = 1 whole."],
             tell="“3 rows of 3.”", ell="Frame: “9/9 is ___ whole.”",
             tier2="Put a counter on each square.", watch="Writing 3/3 (one row). Response: “Count ALL the squares.”", tools=FB(9, 9)),
        dict(intro="Find shapes with equal parts.", point="Only equal parts name a fraction: A and C.",
             steps=["1. One shape at a time.", "2. Same size parts?", "3. Circle the letter if yes."],
             tell="“There is more than one answer.”", ell="Forced choice: “equal or not equal?”",
             tier2="Trace a part and lay it on another.", watch="Choosing D. Response: “Is the line in the middle?”"),
        dict(intro="Shade to make 1 whole.", point="8 parts in the whole, 5 shaded: 3 more. 5/8 + 3/8 = 1.",
             steps=["1. Count the white parts: 3.", "2. Shade them.", "3. Write 3/8."],
             tell="“How many parts are still white?”", ell="Frame: “I shade ___ more parts.”",
             tier2="Count on from 5 to 8.", watch="Writing 3/5. Response: “The parts are eighths.”", tools=FB(8, 5)),
        dict(intro="Complete to make 1 whole.", point="The denominator stays the same. Find the parts that make the denominator.",
             steps=["1. Keep the denominator.", "2. 2 and what make 7? 5.", "3. 7 and what make 12? 5."],
             tell="“Same bottom number on both sides.”", ell="Frame: “___ and ___ make 1 whole.”",
             tier2="Draw a bar for each one.", watch="Writing 5/5. Response: “Sevenths plus sevenths: keep the 7.”", tools=FB(7, 2)),
        dict(intro="Complete the part-whole model.", point="The 3 parts make 1 = 10/10. 3 + 2 = 5 tenths, so 5 tenths more.",
             steps=["1. The whole is 10 tenths.", "2. Add the parts you know: 5 tenths.", "3. 5 and 5 make 10: write 5/10."],
             tell="“All the parts add up to 1 whole.”", ell="Frame: “3/10 and 2/10 and ___ make 1.”",
             tier2="10 counters; take away 3 and 2.", watch="Writing 5/5. Response: “The parts are tenths.”", tools=PW(["3/10", "?", "2/10"])),
        dict(intro="Find all the fractions that could be shaded.", point="1 part shows shaded; 3 parts are hidden. 0 to 3 of them could be shaded, so 1/6, 2/6, 3/6 or 4/6.",
             steps=["1. Count what you see shaded: 1.", "2. Count the hidden parts: 3.", "3. Add 0, 1, 2 or 3 more.", "4. Circle all that work."],
             tell="“What if none are shaded? What if all of them are?”", ell="Frame: “It could be ___.”",
             tier2="Cover a 6-part strip with paper and lift it to try each case.",
             watch="Circling one answer. Response: “Could it be another fraction?”", reveals="Reasons about all the parts of the whole.", tools=FB(6, 1)),
        dict(intro="Explain why Eman is wrong.", point="4/4 is all 4 parts: 1 whole, not less.",
             steps=["1. Count the parts: 4.", "2. Count the shaded: 4.", "3. All the parts: 1 whole.", "4. Circle the reason."],
             tell="“Are any parts missing?”", ell="Frame: “Eman is wrong because ___.”",
             tier2="Color all 4 parts of a strip.", watch="Agreeing (4/4 is a fraction, so less than 1). Response: “Is any of the bar white?”",
             reveals="Knows that all the equal parts make 1 whole.", tools=FB(4, 4)),
    ],
    "exit": [
        dict(intro="Name each part.", point="5 equal parts: each is 1/5.", ell="Read the task aloud once.", tier2="No adult prompting.",
             watch="Writing 5 or 5/1. Note it for tomorrow.", reveals="Knows the denominator is the parts in 1 whole."),
        dict(intro="Find the parts that make 1 whole.", point="6/10 + 4/10 = 1.", ell="Read the task aloud once.", tier2="Bar on the sheet; no prompting.",
             watch="Writing 4/6 or 4. Note it for tomorrow.", reveals="Finds the missing part of 1 whole."),
    ],
})

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, FB, PW, MON, CLK, NL  # noqa: E402

PLU = {4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths", 12: "twelfths"}


def parts(d):
    return S([f"Fold a paper strip into {d} equal parts.", f"Count the parts: {d}. Each part is 1/{d}."], [f"Draw the bar in {d} equal parts.", f"Write 1/{d} in each part."],
             f"“{d} equal parts make 1 whole. Each part is 1/{d}.”", [FB(d, 0)])


def allp(d):
    return S([f"Fold a strip into {d} equal parts. Shade every part.", f"{d} out of {d} parts: {d}/{d} = 1 whole."], [f"Draw the bar. Shade all {d} parts.", f"Write {d}/{d} = 1."],
             f"“All the parts make 1 whole.”", [FB(d, d)])


def more(d, k):
    return S([f"Fold a strip into {d} equal parts. Shade {k}.", f"Shade more parts, one at a time, until the strip is full: {d - k} more."], [f"Draw the bar. Shade {k}.", f"Count the white parts: {d - k}. {k}/{d} + {d - k}/{d} = 1."],
             "“How many more parts fill the whole?”", [FB(d, k), PW(1, [f"{k}/{d}", "?"])])


EQ = S(["Cut out each shape. Fold it to lay the parts on top of each other.", "Equal parts match exactly."], ["Trace each shape.", "Circle the shapes where every part is the same size."], "“Equal parts are the same size.”", [{"k": "patternblocks", "set": "blocks"}, FB(4, 0)])

done(L, warm=[
    wmul(8, 4),
    wadd(415, 286),
    W("In this box we count a QR 1 note, 25 dh and 10 dh.", ["The note is QR 1.", "Coins: 25, 35 dh.", "QR 1 and 35 dh."],
      "Count the note, then the coins.", "Frame: “QR ___ and ___ dh.”", "Give play money: a QR 1 note, 25 dh and 10 dh.",
      "Writing 36. Response: “Read the number on each coin.”", [MON([1], [25, 10])],
      S(["Lay the note, then the coins.", "Count on: 25, 35 dh."], ["Draw the note and 2 circles: 25 and 10.", "Write QR 1 and 35 dh."], "“Note first, then coins.”", [MON([1], [25, 10])])),
    W("In this box we read the time 8:55.", ["The hour hand is nearly at 9: it is still 8.", "The minute hand is on 11: count in 5s to 55.", "8:55."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 8:55.",
      "Writing 9:55. Response: “Has the hour hand reached 9 yet?”", [CLK("8:55")],
      S(["Set a real clock to 8:55.", "Count the minute hand in 5s: 55. The hour hand has not reached 9."], ["Draw a clock. Write 5, 10 … 55 to the 11.", "Write 8:55."], "“Hour first. Then the minutes past.”", [CLK("8:55")])),
], sup={
    "prereq": [
        S(["Fold a strip into 5 equal parts. Shade 2.", "2 out of 5 parts: 2/5."], ["Draw the bar. Shade 2.", "Write 2 on top, 5 under."], "“2 out of 5 equal parts.”", [FB(5, 2)]),
        S(["Fold a strip into 6 parts. Shade 1, then shade 4 on another.", "A unit fraction is just 1 part: 1/6."], ["Draw 2 bars in sixths. Shade 1 and 4.", "The one with 1 part is the unit fraction."], "“A unit fraction has 1 on top.”", [FB(6, 1), FB(6, 4)]),
        S(["Cut out the circle. Fold the parts on top of each other.", "They do not match: not equal."], ["Trace the circle and its parts.", "Compare the sizes of the parts."], "“Equal parts are the same size.”", [{"k": "fractioncircles", "den": 4, "shaded": 0}]),
    ],
    "ido": [parts(4), allp(8), more(5, 3)],
    "wedo": [
        EQ, more(7, 3),
        S(["Fold a strip into 9 parts. Shade 5.", "Count the white parts: 4. 5/9 + 4/9 = 9/9 = 1."], ["Draw the part-whole model with 1 at the top.", "Draw the bar under it."], "“The 2 parts make 1 whole.”", [PW(1, ["5/9", "?"]), FB(9, 5)]),
        S(["Cut out Wafa's shape. Fold the 4 parts on top of each other.", "They do not match: they are not quarters."], ["Trace the shape. Compare the 4 parts.", "Quarters must be 4 EQUAL parts."], "“4 parts are not quarters unless they are equal.”", [FB(4, 0)]),
    ],
    "youdo": [
        parts(6), allp(9), EQ, more(8, 5),
        S(["Fold a strip into 7 parts. Shade 2: 5 more fill it. Fold a strip into 12 parts. Shade 7: 5 more fill it."], ["Draw both bars.", "Count the white parts in each."], "“How many more fill the whole?”", [FB(7, 2), FB(12, 7)]),
        S(["Fold a strip into 10 parts. Shade 3, then 2 in another color.", "Count the white parts: 5."], ["Draw the part-whole model with 1 at the top.", "3/10 + 5/10 + 2/10 = 10/10."], "“The parts make 1 whole.”", [PW(1, ["3/10", "?", "2/10"]), FB(10, 5)]),
        S(["Fold a strip into 6 parts. Cover 3 parts with a sticky note (the paint).", "The shading could be 1, 2, 3 or 4 sixths: try each under the note."], ["Draw the bar. Shade 1 part, then cover 3 parts.", "The shaded part can be up to 4 sixths."], "“What could be under the paint?”", [FB(6, 1)]),
        S(["Fold a strip into 4 parts. Shade all 4.", "4/4 fills the whole strip: it is 1 whole."], ["Draw the bar. Shade 4 of 4.", "Write 4/4 = 1."], "“All the parts make 1 whole.”", [FB(4, 4)]),
    ],
    "exit": [
        parts(5),
        S(["Fold a strip into 10 parts. Shade 6.", "Count the white parts: 4 tenths."], ["Draw the bar. Shade 6.", "6/10 + 4/10 = 1."], "“How many more fill the whole?”", [FB(10, 6), PW(1, ["6/10", "?"])]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [8]}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "base10", "a": 415, "b": 286, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 415, "b": 286, "mode": "steps"}, {"k": "pvchart", "digits": 701}],
        [{"k": "coins", "bills": [1], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 35 dh", "?"]], "answers": [135]}],
        [{"k": "clock", "time": "8:55"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 55, "show": "?", "answer": 55}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "partition", "shape": "rectangle", "parts": 5, "shade": 2}],
        [{"k": "fractionbar", "den": 6, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}, {"k": "partition", "shape": "circle", "parts": 4}, {"k": "fractionstrips", "dens": [1, 4]}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "partition", "shape": "rectangle", "parts": 4}],
        [{"k": "fractionbar", "den": 8, "shaded": 8}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 8}, {"k": "partition", "shape": "rectangle", "parts": 8, "shade": 8}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "partition", "shape": "rectangle", "parts": 5, "shade": 3}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "partition", "shape": "rectangle", "parts": 4}],
        [{"k": "fractionbar", "den": 7, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 3}, {"k": "partition", "shape": "rectangle", "parts": 7, "shade": 3}],
        [{"k": "partwhole", "whole": "1", "parts": ["5/9", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "1", "parts": ["5/9", "?"]}, {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 5}}],
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "partition", "shape": "rectangle", "parts": 4}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 6, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "partition", "shape": "rectangle", "parts": 6}],
        [{"k": "fractionbar", "den": 9, "shaded": 9}, {"k": "paperfold", "shape": "strip", "parts": 9, "shade": 9}, {"k": "partition", "shape": "rectangle", "parts": 9, "shade": 9}],
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "partition", "shape": "rectangle", "parts": 4}],
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "partition", "shape": "rectangle", "parts": 8, "shade": 5}],
        [{"k": "fractionbar", "den": 7, "shaded": 2}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 2}, {"k": "partition", "shape": "rectangle", "parts": 7, "shade": 2}],
        [{"k": "partwhole", "whole": "1", "parts": ["3/10", "?", "2/10"]}, {"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 5}}],
        [{"k": "fractionbar", "den": 6, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 4}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 5, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "partition", "shape": "rectangle", "parts": 5}],
        [{"k": "fractionbar", "den": 10, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "6/10", "show": "?"}]}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 6}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 415, "b": 286, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 701}),
        ({"k": "coins", "bills": [1], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}),
        ({"k": "clock", "time": "8:55"}, {"k": "clock", "time": "8:55"}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "fractionbar", "den": 6, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 8}, {"k": "fractionbar", "den": 8, "shaded": 8}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 3}, {"k": "fractionbar", "den": 7, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 5}, {"k": "partwhole", "whole": "1", "parts": ["5/9", "?"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "fractionbar", "den": 6, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 9}, {"k": "fractionbar", "den": 9, "shaded": 9}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 2}, {"k": "fractionbar", "den": 7, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 5}, {"k": "partwhole", "whole": "1", "parts": ["3/10", "?", "2/10"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "fractionbar", "den": 6, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "fractionbar", "den": 4, "shaded": 4}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "fractionbar", "den": 5, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 6}, {"k": "fractionbar", "den": 10, "shaded": 6}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
