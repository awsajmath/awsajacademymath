"""G3 · Fractions on a number line.
Sources: WRM Y3 Spring Block 3 (Fractions) Step 7 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: number lines from 0 to 1 with thick end marks and exact equal
intervals, write-in boxes over the intervals, blank lines with gray guide dots to draw equal parts, a line with
unequal intervals (non-example), lettered points, an arrow and jumps. Students count the intervals (spaces), not the
marks. CCSS 3.NF.A.2: (a) 0 to 1 split into b equal intervals, each interval is 1/b; (b) a/b is a jumps of 1/b from 0
(I Do 3, We Do 4, You Do 3 and 7). 0 to 1 only.
New design (27 Nov): 4-box spaced warm-up, student intro, teacher notes with a visual / concrete support card and
pre-loaded tools on every problem. Number lines use defs/_yb20.fnl, as the G2 lesson of the same step."""
from defs._yb20 import (BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, barsm, fnl, NC, rparts, col, lab)
from defs._w07_g3 import clock
from defs._yb24 import vstack, hstack
import svg as _svg

LL = lambda t, pic: hstack(_svg._svg(40, 60, f'<text x="20" y="44" font-family="Andika, sans-serif" font-size="34" font-weight="700" text-anchor="middle">{t}</text>'), pic, gap=6)

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
NL = lambda d, w=320, **k: fnl(d, w=w, labels="ends", **k)
EACH = lambda: xeq(["Each interval is", (None, None)], fs=30, write=True)
IV = lambda: fr(f'There are {BOX} equal intervals.') + EACH()
TL = lambda d, marks=(): [{"k": "numberline", "from": 0, "to": 1, "den": d, "labels": "ends", "marks": [round(k / d, 4) for k in marks]}]
FB = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k}
W = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 10: "tenths"}


def S(concrete, visual, say, tools, ideas):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools, ideas=ideas)


HOP = lambda d: [f"Lay a paper strip folded into {d} equal parts along a 0 to 1 line.", "Jump a counter along each part from 0 to 1.", f"Count the jumps: {d}."]
SEE = lambda d: [f"Draw a 0 to 1 line. Color each interval a different color.", f"Count the colors: {d}.", f"Write 1/{d} over each interval."]

L = dict(
    id="G3_Fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "fractionbar", "fractionlines", "ruler"],
    grade="Grade 3",
    title="Fractions on a number line",
    ican="I can split a number line from 0 to 1 into equal intervals and name each interval as a fraction.",
    ccss="3.NF.A.2",
    wrm="WRM Year 3 · Spring Block 3 · Step 7",
    student_intro="In this lesson we will split a number line from 0 to 1 into equal intervals. We count the intervals, not the marks, and we jump from 0 to find a fraction.",
    warm4=[
        dict(q=big("10 × 6 ="), a="60", slide="10 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("47 + 47 ="), a="94", slide="47 + 47 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Write the time.<div class="vis">{clock(9, 20, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="9:20",
             slide="What time does the clock show?", strand="Time", when="last month"),
        dict(q=f'Circle the greater number.{choices(["389", "398"])}', a="398",
             slide="Which is greater: 389 or 398?", strand="Place value", when="last week"),
    ],
    prereq=[
        dict(q=f'Count the equal parts.<div class="vis">{NC(barsm(5, 0, n=1, w=230, h=56))}</div>{big(BOX)}', a="5", slide="How many equal parts are in the bar?"),
        dict(q=f'Write the fraction that is shaded.<div class="vis">{NC(barsm(3, 1, n=1, w=230, h=56))}</div>{FR(32)}', a="1/3", slide="Write the fraction that is shaded."),
        dict(q=f'Circle Yes or No. Are the parts equal?<div class="vis">{rparts([0.2, 0.55], w=240, h=70)}</div>{choices(["Yes", "No"])}', a="No", slide="Are the parts equal?"),
    ],
    intro=dict(
        vocab=[("interval", "the space between two marks"), ("number line", "numbers at points on a line"), ("equal intervals", "spaces that are all the same size")],
        svg=fnl(4, w=480, labels="ends", over=(1, 4), fs=30),
        rule="Count the intervals (the spaces), not the marks. 4 equal intervals from 0 to 1: each interval is 1/4. 3 jumps of 1/4 from 0 is 3/4.",
        stem="0 to 1 is split into ___ equal intervals. Each interval is 1/___.",
    ),
    ido=[
        dict(prompt="How many equal intervals from 0 to 1? What is each interval?", svg=NL(4), work=IV(), a="4 equal intervals. Each interval is 1/4."),
        dict(prompt="Count the marks between 0 and 1. Then count the intervals.", svg=NL(5),
             work=fr(f'Marks: {BOX}') + fr(f'Intervals: {BOX}'), a="4 marks. 5 intervals: each is 1/5."),
        dict(prompt="Jump 3 intervals from 0. Write the fraction at the arrow.", svg=NL(4, arrow=3, hops=[(0, 1), (1, 2), (2, 3)]), work=FR(), a="3/4"),
    ],
    wedo=[
        dict(prompt="Write the fraction over each interval.", svg=NL(3, over="box"), work="", a="1/3 over each interval"),
        dict(prompt="Draw marks to split the line into 4 equal intervals. Use the dots.", svg=NL(4, blank=True, guides=4),
             work=fr(f'I drew {BOX} marks.'), a="3 marks, one at each dot."),
        dict(prompt="Mo says each interval is 1/5. Is Mo right?", svg=NL(5, uneven=[0.12, 0.42, 0.55, 0.82]),
             work=choices(["Yes", "No"]), a="No. The intervals are not equal."),
        dict(prompt="The line is split into fifths. Which letter shows 2/5?", svg=NL(5, w=420, letters={2: "A", 3: "B", 4: "C"}),
             work=choices(["A", "B", "C"]), a="A"),
    ],
    youdo=[
        dict(stars=1, prompt="How many equal intervals from 0 to 1? What is each interval?", svg=NL(6), work=IV(), a="6 equal intervals. Each interval is 1/6."),
        dict(stars=1, prompt="Write the fraction over each interval.", svg=NL(8, w=480, over="box"), work="", a="1/8 over each interval"),
        dict(stars=1, prompt="Write the fraction at the arrow.", svg=NL(5, arrow=3), work=FR(), a="3/5"),
        dict(stars=2, prompt="Draw marks to split the line into 3 equal intervals.", svg=NL(3, blank=True, guides=3),
             work=fr(f'I drew {BOX} marks.'), a="2 marks, one at each dot. Each interval is 1/3."),
        dict(stars=2, prompt="How many marks do you draw between 0 and 1?", svg="",
             work=fr(f'8 equal intervals: {BOX} marks') + fr(f'10 equal intervals: {BOX} marks'), a="7 marks and 9 marks"),
        dict(stars=2, prompt="Eman says the dot is at 1/6 because there are 6 marks. Is Eman right?", svg=NL(5, dots=[1]),
             work=choices(["Yes", "No"]) + xeq(["The dot is at", (None, None)], fs=30, write=True), a="No. There are 5 intervals, so the dot is at 1/5."),
        dict(stars=3, prompt="1. Split the line into 6 equal intervals. 2. Mark 5/6 as point A.", svg=NL(6, blank=True, guides=6), work="",
             a="5 marks at the dots. A on the 5th mark from 0."),
        dict(stars=3, wide=True, prompt="Which line is the odd one out?",
             svg=vstack(LL("A", fnl(4, w=300, labels="ends")), LL("B", fnl(4, w=460, labels="ends")),
                        LL("C", fnl(5, w=380, labels="ends")), gap=8, write=True),
             work=choices(["A", "B", "C"]), a="C. It shows fifths (5 intervals). A and B show quarters, even though they are different lengths."),
    ],
    exit=[
        dict(prompt="A line from 0 to 1 has 7 equal intervals. What is each interval?", svg=NL(7), work=EACH(), a="1/7"),
        dict(prompt="You want 5 equal intervals from 0 to 1. How many marks do you draw between 0 and 1?", svg="", work=big(f'{BOX} marks'), a="4 marks"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 7 · Fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/17rKe6oOClBbEXJvHvwmr4wFXbo0fDbiL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line from 0 to 1 split into equal intervals shows a fraction: count the intervals, not the marks: “0 to 1 is split into ___ equal intervals. Each interval is 1/___.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator is the number of intervals (spaces). There is 1 more interval than marks between 0 and 1. Intervals must be equal. 3/4 is 3 jumps of 1/4 from 0.</div>
<h4>Key model</h4><p>A number line from 0 to 1 with 0 and 1 marked clearly. Jump a finger along each interval.</p>
<h4>Avoid</h4><p>Lines past 1 (next lesson) and comparing. Do not count the marks to find the denominator.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, add 2-digit numbers, time, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count equal parts: 5.</li><li>Name 1/3.</li><li>Equal parts: No.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count equal parts or see unequal parts, fold a paper strip into equal parts and lay it along a line before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the space between two marks</li><li><b>number line</b> = numbers at points on a line</li><li><b>equal intervals</b> = spaces that are all the same size</li></ul>
<h4>Teacher words</h4><ul><li>“Jump, do not count the marks.”</li><li>“How many jumps from 0 to 1?”</li><li>“Marks between = intervals − 1.”</li></ul>
<h4>Routine</h4><p>Check the intervals are equal, jump and count them, name each interval 1/n, jump from 0 to find a fraction.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0 to 1 in 4: each interval 1/4.</li><li>4 marks but 5 intervals: fifths.</li><li>3 jumps of 1/4 from 0: 3/4.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting marks:</b> “Jump the spaces.”</li><li><b>Counting 0 and 1 as jumps:</b> “Start at 0. Jump to the next mark: 1 interval.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A jumps and counts the intervals, partner B checks they are equal; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Drawing 4 marks for 4 intervals:</b> “Count the spaces you made.”</li><li><b>Accepting unequal intervals:</b> “Are the spaces the same size?”</li></ul>
<h4>If stuck</h4><p>Lay a folded paper strip (4 parts) along the line; mark at each fold.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers and paper strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count intervals, name 1/n, jump to a/n. Leave the ★★★ problems until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 intervals: each is 1/7. Shows: counts intervals.</li></ul>
<h4>Show call</h4><p>Khawla draws 6 marks between 0 and 1 and says the line shows sixths. “Is Khawla right?” (No. 6 marks make 7 intervals: sevenths.)</p>""",
    "Sheet": sheet_guide("“0 to 1 is split into ___ equal intervals. Each interval is 1/___.” “I drew ___ marks.” “___ jumps of 1/___ is ___.”",
                         "Paper strips to fold, rulers, a big 0 to 1 number line on the floor, counters to jump."),
}
L["warm_guide"] = warm_guide(["multiply facts", "add 2-digit numbers", "time", "place value"],
                             "Read the boxes aloud. Have counters, base 10 blocks and a real clock on the table.")
L["learn_guide"] = _gd(intro="In this lesson we will split a number line from 0 to 1 into equal intervals.",
    point="The whole from 0 to 1 is cut into equal intervals, like a bar laid on its side. 4 equal intervals make the whole, so each interval is 1/4. Jumping 3 of them from 0 lands on 3/4.",
    ell="Pre-teach “interval”: spread finger and thumb between two marks. “This space is one interval.” Choral, partner, alone.",
    student="“0 to 1 is split into ___ equal intervals. Each interval is 1/___.”",
    tier2="Walk a floor number line from 0 to 1; take one step for each interval.",
    watch="Students who count 5 marks for 4 intervals. Response: “Jump the spaces. How many jumps from 0 to 1?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count equal parts.", point="The bar has 5 equal parts: count the spaces, not the lines.", say="“Touch each part.”",
             ell="Frame: “There are ___ equal parts.”", tier2="Touch each part once.", watch="Writing 6 (counts lines). Response: “Count the spaces.”", tools=[FB(5, 0)],
             support=S(["Fold a strip into 5 equal parts.", "Touch and count each part: 5."], ["Draw the bar.", "Put a dot in each part. Count the dots."],
                       "“Count the spaces, not the lines.”", [FB(5, 0)], "Put 1 counter in each part and count the counters.")),
        dict(intro="In this problem we name a unit fraction.", point="1 of 3 equal parts is 1/3.", say="“1 out of 3 equal parts.”",
             ell="Frame: “1/___ is shaded.”", tier2="Fold a paper strip into 3.", watch="Writing 1/2 (counts the white parts). Response: “Count ALL the parts.”", tools=[FB(3, 1)],
             support=S(["Fold a strip into 3 equal parts.", "Color 1 part.", "Count all (3), then colored (1)."], ["Draw a bar in 3 parts.", "Shade 1. Write 1 over 3."],
                       "“1 of 3 equal parts is 1 third.”", [FB(3, 1)], "Use 1 third piece from a fraction set.")),
        dict(intro="In this problem we check the parts are equal.", point="Fractions need equal parts. These parts are different sizes.", say="“Same size?”",
             ell="Forced choice: “equal or not equal?”", tier2="Lay a strip of paper over one part and compare.", watch="Saying yes (3 parts). Response: “Are they the same size?”",
             stuck="Gate: if equal parts are not secure, fold paper strips before the lesson.", tools=[FB(3, 0)],
             support=S(["Cut 3 pieces of a strip in different sizes.", "Lay one on another: not the same size."], ["Draw the bar.", "Mark the big part and the small part."],
                       "“Fraction parts must be equal.”", [FB(3, 0)], "Compare with a strip folded into 3 equal parts.")),
    ],
    "ido": [
        dict(intro="In this problem we count the intervals.", point="4 equal intervals from 0 to 1, so each interval is 1/4 of the whole line.",
             steps=["Find 0 and 1.", "Jump each interval: 1, 2, 3, 4.", "Say: “0 to 1 is split into 4 equal intervals.”", "Each interval is 1/4."],
             say="“Count the jumps, not the marks.”", student="“0 to 1 is split into 4 equal intervals. Each interval is 1/4.”",
             ell="Gesture a jump with a finger on each interval.", tier2="Lay a strip folded in 4 on the line.",
             watch="Saying 3 (counts the inner marks) or 5 (all the marks). Response: “Jump the spaces. How many jumps?”", tools=TL(4),
             support=S(HOP(4), SEE(4), "“4 jumps from 0 to 1: quarters.”", TL(4), "Walk it on a floor number line: 4 steps.")),
        dict(intro="In this problem we count the marks, then the intervals.", point="4 marks between 0 and 1 make 5 intervals. There is always 1 more interval than marks in between.",
             steps=["Count the marks between 0 and 1: 4.", "Jump the intervals: 5.", "Each interval is 1/5."],
             say="“I see 4 marks. Is it quarters? Hop: 1, 2, 3, 4, 5. No: fifths.”", student="“There are 4 marks and 5 intervals.”",
             ell="Frame: “There are ___ marks. There are ___ intervals.”", tier2="Color each interval a different color.",
             watch="Writing 1/4. Response: “Count the spaces, not the marks.”", tools=TL(5),
             support=S(HOP(5), SEE(5), "“Marks between 0 and 1 are 1 fewer than intervals.”", TL(5), "Fingers: hold up 4 fingers; count the gaps around them as fences and spaces.")),
        dict(intro="In this problem we jump from 0 to find a fraction.", point="Each interval is 1/4. 3 jumps of 1/4 from 0 land on 3/4: the numerator counts the jumps.",
             steps=["Each interval is 1/4.", "Start at 0. Hop: 1 quarter, 2 quarters, 3 quarters.", "Write 3/4 at the arrow."],
             say="“How many jumps from 0? How big is each jump?”", student="“3 jumps of 1/4 is 3/4.”",
             ell="Count the jumps aloud together: “1 quarter, 2 quarters, 3 quarters.”", tier2="Jump a counter along the line.",
             watch="Writing 3/3 or 1/3. Response: “How many intervals make the whole? That is the bottom number.”", tools=TL(4, [3]),
             support=S(["Fold a strip into 4. Lay it on the line.", "Jump a counter 3 parts from 0.", "Color the 3 parts: 3 quarters."], ["Draw the line in quarters.", "Draw 3 jumps from 0.", "Write 1/4 over each jump."],
                       "“3 lots of 1 quarter is 3 quarters.”", TL(4, [3]) + [FB(4, 3)], "Put the bar under the line: 3 shaded parts end at 3/4.")),
    ],
    "wedo": [
        dict(intro="In this problem we label each interval.", point="3 equal intervals: each interval is 1/3. The fraction goes over the space, not on a mark.",
             steps=["Jump the intervals: 3.", "Each interval is 1/3.", "Write 1/3 in each box."],
             ell="Partners: A jumps, B writes.", tier2="Shade one interval first: “This is 1/3.”",
             watch="Writing 1/3, 2/3, 3/3 (counting up). Response: “Each interval is the same size: 1/3.”", tools=TL(3),
             support=S(HOP(3), SEE(3), "“Each interval is 1 third.”", TL(3), "Fold a strip into 3 and write 1/3 on each part.")),
        dict(intro="In this problem we draw marks to make 4 equal intervals.", point="4 intervals need 3 marks inside: 0 and 1 are already the ends.",
             steps=["Find the dots.", "Draw a mark at each dot.", "Count the intervals: 4.", "Count the marks you drew: 3."],
             ell="Frame: “I drew ___ marks.”", tier2="Fold a strip into 4 and copy the folds.",
             watch="Drawing 4 marks. Response: “Count the spaces you made.”", tools=TL(4),
             support=S(["Fold a strip in half, then in half again: 4 parts.", "Lay it on the line. Mark each fold: 3 marks."], ["Draw a mark at each dot.", "Number the intervals 1, 2, 3, 4."],
                       "“4 intervals need 3 marks.”", TL(4), "Use a ruler so each mark is straight.")),
        dict(intro="In this problem we check Mo's line.", point="The intervals are different sizes, so they are not fifths. Fifths need 5 EQUAL intervals.",
             steps=["Count the intervals: 5.", "Are they the same size? No.", "Circle No."],
             ell="Frame: “The intervals are not ___.”", tier2="Lay a strip of paper on one interval and slide it.",
             watch="Circling Yes (5 intervals). Response: “Are the spaces the same size?”", tools=TL(5),
             support=S(["Cut a strip the length of the first interval.", "Slide it along: it does not fit the others."], ["Shade the biggest and the smallest interval.", "Compare them."],
                       "“Fifths must be 5 equal intervals.”", TL(5), "Show a correct fifths line next to Mo's.")),
        dict(intro="In this problem we find the letter at 2/5.", point="2/5 is 2 jumps of 1/5 from 0.",
             steps=["Each interval is 1/5.", "Start at 0. Jump 2 intervals.", "Read the letter: A."],
             ell="Frame: “2/5 is 2 jumps from 0.”", tier2="Jump a counter 2 intervals from 0.",
             watch="Choosing C (counts from 1) or B. Response: “Start at 0. Jump 2.”", tools=TL(5, [2]),
             support=S(["Fold a strip into 5 and lay it on the line.", "Color 2 parts from 0.", "The end of the color is 2/5."], ["Draw 2 jumps from 0.", "Circle the letter where the jumps end."],
                       "“2 jumps of 1 fifth is 2 fifths.”", TL(5, [2]), "Ask: which letter shows 4/5? (C)")),
    ],
    "youdo": [
        dict(intro="Count the intervals and name each one.", point="6 equal intervals: each interval is 1/6.",
             steps=["1. Find 0 and 1.", "2. Jump the intervals: 6.", "3. Write 6.", "4. Write 1/6."],
             tell="“Count the spaces, not the marks.”", ell="Frame: “Each interval is 1/___.”",
             tier2="Put a counter in each interval.", watch="Writing 7 or 5. Response: “Jump the spaces.”", tools=TL(6),
             support=S(HOP(6), SEE(6), "“6 jumps from 0 to 1: sixths.”", TL(6), "Count in 2 groups of 3.")),
        dict(intro="Label each interval.", point="8 equal intervals: each is 1/8.",
             steps=["1. Count the intervals: 8.", "2. Write 1/8 in each box."],
             tell="“Each interval gets the same fraction.”", ell="Frame: “Each interval is ___.”",
             tier2="Count in 2 groups of 4.", watch="Writing 1/9 (counts marks) or counting up. Response: “Same size spaces, same fraction.”", tools=TL(8),
             support=S(["Fold a strip in half 3 times: 8 parts.", "Lay it on the line and count the parts."], SEE(8), "“8 equal intervals: eighths.”", TL(8), "Check with the fraction bar tool set to 8.")),
        dict(intro="Name the fraction at the arrow.", point="Each interval is 1/5. The arrow is 3 jumps from 0: 3/5.",
             steps=["1. Count the intervals: 5.", "2. Start at 0. Jump to the arrow: 3.", "3. Write 3/5."],
             tell="“Bottom: all the intervals. Top: the jumps from 0.”", ell="Frame: “The arrow is ___ jumps from 0.”",
             tier2="Jump a counter and count aloud.", watch="Writing 3/6 (counts marks). Response: “Count the intervals from 0 to 1.”", tools=TL(5, [3]),
             support=S(["Fold a strip into 5 and lay it on the line.", "Color 3 parts from 0."], ["Draw the jumps from 0 to the arrow.", "Write 1/5 over each jump."],
                       "“3 jumps of 1 fifth is 3 fifths.”", TL(5, [3]) + [FB(5, 3)], "Put the bar under the line to see 3/5.")),
        dict(intro="Draw marks to make 3 equal intervals.", point="3 equal intervals need 2 marks, one at each dot.",
             steps=["1. Find the dots.", "2. Draw a mark at each dot.", "3. Count the intervals: 3.", "4. Write how many marks."],
             tell="“Use a ruler. Draw at the dots.”", ell="Frame: “I drew ___ marks.”",
             tier2="Fold a strip in 3 and copy the folds.", watch="Drawing 3 marks. Response: “Count the spaces you made.”", tools=TL(3),
             support=S(["Fold a strip into 3 equal parts.", "Lay it on the line. Mark each fold: 2 marks."], ["Draw the marks.", "Number the intervals 1, 2, 3."],
                       "“3 intervals need 2 marks.”", TL(3), "Check each interval with a ruler: same length?")),
        dict(intro="Find how many marks make 8 and 10 intervals.", point="Marks between 0 and 1 = intervals − 1: 7 marks and 9 marks.",
             steps=["1. Intervals − 1 = marks.", "2. 8 − 1 = 7.", "3. 10 − 1 = 9."],
             tell="“Draw it if you are not sure.”", ell="Frame: “8 intervals need ___ marks.”",
             tier2="Draw a line and try 8 intervals.", watch="Writing 8 and 10. Response: “Draw 8 marks. Count the spaces: 9!”", tools=TL(8) + TL(10),
             support=S(["Fold a strip into 8. Count the folds: 7.", "Fold a strip into 10. Count the folds: 9."], ["Draw a line with 8 intervals.", "Count the marks inside."],
                       "“Always 1 fewer mark than intervals.”", TL(8) + TL(10), "Try a small one first: 2 intervals need 1 mark.")),
        dict(intro="Decide if Eman is right.", point="The line has 6 marks but 5 intervals, so the dot (1 jump from 0) is at 1/5.",
             steps=["1. Count the intervals: 5.", "2. The dot is 1 jump from 0.", "3. Circle No.", "4. Write 1/5."],
             tell="“Marks or intervals?”", ell="Frame: “Eman counted the ___.”",
             tier2="Jump the intervals with a counter.", watch="Agreeing with Eman. Response: “Jump the spaces. 6 or 5?”", tools=TL(5, [1]),
             support=S(HOP(5), ["Color each interval.", "Count the colors: 5.", "The dot is 1 color from 0: 1/5."], "“Count the intervals, not the marks.”", TL(5, [1]),
                       "Ask: where is 4/5? (1 jump before 1)")),
        dict(intro="Split the line and mark 5/6.", point="6 equal intervals need 5 marks. 5/6 is 5 jumps from 0, 1 jump before 1.",
             steps=["1. Draw a mark at each dot: 5 marks.", "2. Start at 0.", "3. Jump 5 intervals.", "4. Write A on that mark."],
             tell="“5/6 is 5 jumps from 0, 1 jump before 1.”", ell="Frame: “A is ___ jumps from 0.”",
             tier2="Jump a counter and count aloud.", watch="Marking A at 1 (6 jumps). Response: “6 jumps is the whole. Go back 1.”",
             reveals="Places a non-unit fraction on a line (3.NF.A.2b).", tools=TL(6, [5]),
             support=S(["Fold a strip into 6: fold in half, then in 3.", "Lay it on the line. Mark each fold.", "Color 5 parts from 0."], ["Draw 5 jumps from 0.", "Write A where the jumps end."],
                       "“5 lots of 1 sixth is 5 sixths.”", TL(6, [5]) + [FB(6, 5)], "Then find 1/6 and 3/6 on the same line.")),
        dict(intro="Find the odd one out.", point="A and B both have 4 equal intervals: quarters, even though the lines are different lengths. C has 5 intervals: fifths.",
             steps=["1. Count the intervals on A: 4.", "2. On B: 4.", "3. On C: 5.", "4. Circle C."],
             tell="“Count the intervals, not the length.”", ell="Frame: “C is the odd one out because ___.”",
             tier2="Put a counter in each interval of each line.", watch="Choosing B (longest). Response: “Count the intervals on each line.”",
             reveals="Sees that the number of equal intervals names the fraction, not the length. Skip if overloaded.", tools=TL(4) + TL(5),
             support=S(["Fold a short strip and a long strip each into 4.", "Fold another strip into 5.", "Compare: count the parts, not the length."], ["Write the number of intervals beside each line.", "Circle the one that is different."],
                       "“Same number of equal intervals, same fraction name.”", TL(4) + TL(5), "Ask: what is each interval on line A? On B? (1/4 both)")),
    ],
    "exit": [
        dict(intro="Name each interval.", point="7 equal intervals: each is 1/7.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 1/8 or 1/6. Note it for tomorrow.", reveals="Counts intervals, not marks.", tools=TL(7),
             support=S(HOP(7), SEE(7), "“7 jumps from 0 to 1: sevenths.”", TL(7), "Reteach tomorrow on a floor number line.")),
        dict(intro="Find the marks for 5 intervals.", point="5 intervals need 4 marks between 0 and 1.", ell="Read the task aloud once.", tier2="Allow a quick sketch.",
             watch="Writing 5 or 6. Note it for tomorrow.", reveals="Links intervals to marks.", tools=TL(5),
             support=S(["Fold a strip into 5. Count the folds: 4."], ["Draw a line with 5 intervals.", "Count the marks inside: 4."], "“1 fewer mark than intervals.”", TL(5),
                       "Reteach tomorrow with strips folded into 3, 4 and 5.")),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find 10 × 6.", steps=["10 groups of 6, or 6 groups of 10.", "Count in 10s six times: 60.", "Write 60."],
        point="6 tens is 60: count in 10s.", ell="Frame: “10 times 6 is ___.”", tier2="6 ten rods: count in 10s.",
        watch="Writing 16 (adds). Response: “Times means groups. 6 groups of 10.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}],
        support=dict(concrete=["Take 6 ten rods.", "Count in 10s: 10, 20, 30, 40, 50, 60."], visual=["Draw 6 sticks for 6 tens.", "Count in 10s."],
                     say="“6 tens is 60.”", ideas="Count in 10s on a hundred square.", tools=[{"k": "equalgroups", "groups": 6, "each": 10, "total": 60}])),
    _gd(intro="In this box we find 47 + 47.", steps=["Add the tens: 40 + 40 = 80.", "Add the ones: 7 + 7 = 14.", "80 + 14 = 94."],
        point="14 ones is 1 ten and 4 ones, so the tens grow to 9: 94. It is double 47.", ell="Frame: “47 + 47 = ___.”",
        tier2="Build both with base 10; swap 10 cubes for a rod.", watch="Writing 814. Response: “14 ones is 1 ten and 4 ones.”",
        tools=[{"k": "column", "op": "+", "a": 47, "b": 47}, {"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[47, 87, "+40"], [87, 94, "+7"]]}],
        support=dict(concrete=["Build 47 twice with rods and cubes.", "Swap 10 cubes for a rod.", "Count 9 rods and 4 cubes: 94."], visual=["Open number line from 47.", "Jump +40 to 87, then +7 to 94."],
                     say="“10 ones make a new ten.”", ideas="Double 50 is 100; take away 3 twice: 94.", tools=[{"k": "bundles", "tens": 9, "ones": 4}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is just past 9.", "The long hand is on 4: count in 5s to 20.", "Write 9:20."],
        point="The long hand on 4 means 4 jumps of 5 minutes: 20 minutes past 9.", ell="Frame: “It is ___ : ___.”",
        tier2="Count in 5s around the clock.", watch="Writing 4:45 (swaps the hands). Response: “The short hand tells the hour.”",
        tools=[{"k": "clock", "time": "9:20"}],
        support=dict(concrete=["Set a clock to 9:20.", "Move the long hand from 12, counting in 5s to 4: 20."], visual=["Draw a clock.", "Write 5, 10, 15, 20 up to the 4."],
                     say="“20 minutes past 9: 9:20.”", ideas="Ask: what time is it 10 minutes later? (9:30)", tools=[{"k": "clock", "time": "9:20"}])),
    _gd(intro="In this box we find the greater number.", steps=["Hundreds: 3 and 3, the same.", "Tens: 8 and 9. 9 tens is more.", "Circle 398."],
        point="Compare from the biggest place: the hundreds match, so the tens decide.", ell="Frame: “___ is greater than ___.”",
        tier2="Build both numbers with base 10 and compare the rods.", watch="Circling 389 (9 ones). Response: “Look at the tens first.”",
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 389}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 398}],
        support=dict(concrete=["Build 389 and 398 with base 10.", "Same flats. Compare the rods: 8 and 9."], visual=["Write both in a place value chart.", "Circle the first digits that are different."],
                     say="“9 tens is more than 8 tens.”", ideas="Place both on a number line from 380 to 400.", tools=[{"k": "numberline", "from": 380, "to": 400, "step": 1, "labels": "all", "marks": [389, 398]}])),
]

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)

# ---------- best tools (27 Nov, pilot; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line in this problem's own denominator first (the lesson's model), then the fraction bar (the same whole
# as a bar: the paper-strip link), then the fraction wall (planned) or a non-example tool. Called after no_slash so the
# fraction strings in the setups stay as they are.
from lessons import set_best  # noqa: E402
NLB = lambda d, **k: dict({"k": "numberline", "from": 0, "to": 1, "den": d, "labels": "ends"}, **k)
FBL = lambda d, s=0: {"k": "fractionbar", "den": d, "shaded": s, "labelParts": True}
WALL = lambda d, s=None: dict({"k": "fractionstrips", "dens": [1, d]}, **({"shade": {str(d): s}} if s else {}))
AT = lambda n, d: {"at": f"{n}/{d}", "show": "?"}
RULER = lambda n: {"k": "ruler", "unit": "cm", "length": n, "start": 0, "end": n, "object": "ribbon"}
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "multchart", "col": 6, "hit": [10, 6]}, {"k": "countingstick", "step": 10}],
        [{"k": "base10", "a": 47, "b": 47, "op": "+"}, {"k": "column", "op": "+", "a": 47, "b": 47},
         {"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[47, 87, "+40"], [87, 94, "+7"]]}],
        [{"k": "clock", "time": "9:20"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20]}],
        [{"k": "numberline", "from": 380, "to": 400, "step": 1, "labels": [380, 385, 390, 395, 400], "marks": [389, 398]},
         {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 398}, {"k": "compare", "a": 389, "b": 398}],
    ],
    "prereq": [
        [FBL(5), {"k": "partition", "shape": "rectangle", "parts": 5}, WALL(5)],
        [{"k": "fractionbar", "den": 3, "shaded": 1, "labelParts": True}, {"k": "fractioncircles", "den": 3, "shaded": 1}, WALL(3, 1)],
        [{"k": "partition", "shape": "rectangle", "parts": 3, "unequal": True}, FBL(3)],
    ],
    "ido": [
        [NLB(4), FBL(4), WALL(4)],
        [NLB(5), FBL(5), WALL(5)],
        [NLB(4, marks=[AT(3, 4)], jumps=[[0, "1/4", "1/4"], ["1/4", "1/2", "1/4"], ["1/2", "3/4", "1/4"]]), {"k": "fractionbar", "den": 4, "shaded": 3}, WALL(4, 3)],
    ],
    "wedo": [
        [NLB(3), FBL(3), WALL(3)],
        [NLB(4), FBL(4), RULER(12)],
        [NLB(5), {"k": "partition", "shape": "rectangle", "parts": 5, "unequal": True}, FBL(5)],
        [NLB(5, marks=[AT(2, 5)]), {"k": "fractionbar", "den": 5, "shaded": 2}, WALL(5, 2)],
    ],
    "youdo": [
        [NLB(6), FBL(6), WALL(6)],
        [NLB(8), FBL(8), {"k": "fractionstrips", "dens": [1, 2, 4, 8]}],
        [NLB(5, marks=[AT(3, 5)]), {"k": "fractionbar", "den": 5, "shaded": 3}, WALL(5, 3)],
        [NLB(3), FBL(3), RULER(12)],
        [NLB(8), NLB(10), FBL(8)],
        [NLB(5, marks=[AT(1, 5)]), {"k": "fractionbar", "den": 5, "shaded": 1}, WALL(5, 1)],
        [NLB(6, marks=[AT(5, 6)]), {"k": "fractionbar", "den": 6, "shaded": 5}, WALL(6, 5)],
        [{"k": "fractionlines", "dens": [4, 5]}, NLB(4), NLB(5)],
    ],
    "exit": [
        [NLB(7), FBL(7)],
        [NLB(5), FBL(5), RULER(10)],
    ],
})

# the Visual / concrete support card's own tools (Tim, 27 Nov): (concrete_tool, visual_tool) per problem. Concrete =
# the virtual twin of the hands-on way (a folded paper strip: planned paperfold; ten rods; base-ten blocks), visual =
# the picture way (the number line or bar the card asks students to draw).
from lessons import set_support_tools  # noqa: E402
PF = lambda d, s=0, **k: dict({"k": "paperfold", "shape": "strip", "parts": d, "line": True}, **({"shade": s} if s else {}), **k)
UNEQ = lambda d: {"k": "partition", "shape": "rectangle", "parts": d, "unequal": True}
set_support_tools(L, {
    "warm": [
        ({"k": "rod", "n": 6}, {"k": "bundles", "tens": 6, "ones": 0}),
        ({"k": "base10", "a": 47, "b": 47, "op": "+"}, {"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[47, 87, "+40"], [87, 94, "+7"]]}),
        ({"k": "clock", "time": "9:20"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20]}),
        ({"k": "base10", "a": 389, "b": 398, "op": "show"}, [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 389}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 398}]),
    ],
    "prereq": [(PF(5, line=False), FBL(5)), (PF(3, 1, line=False), {"k": "fractionbar", "den": 3, "shaded": 1}), (UNEQ(3), FBL(3))],
    "ido": [(PF(4), NLB(4)), (PF(5), NLB(5)), (PF(4, 3), NLB(4, marks=[AT(3, 4)], jumps=[[0, "1/4", "1/4"], ["1/4", "1/2", "1/4"], ["1/2", "3/4", "1/4"]]))],
    "wedo": [(PF(3), NLB(3)), (PF(4, folds=["half", "half"]), NLB(4)), (UNEQ(5), NLB(5)), (PF(5, 2), NLB(5, marks=[AT(2, 5)]))],
    "youdo": [(PF(6), NLB(6)), (PF(8, folds=["half", "half", "half"]), NLB(8)), (PF(5, 3), NLB(5, marks=[AT(3, 5)])), (PF(3), NLB(3)),
              ([PF(8), PF(10)], [NLB(8), NLB(10)]), (PF(5), NLB(5, marks=[AT(1, 5)])), (PF(6, 5), NLB(6, marks=[AT(5, 6)])),
              ([PF(4), PF(5)], {"k": "fractionlines", "dens": [4, 5]})],
    "exit": [(PF(7), NLB(7)), (PF(5), NLB(5))],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
