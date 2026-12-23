"""G2 · Fractions on a number line (support block lesson).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 7 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: big 0 to 1 number lines with thick end
marks, stacked fractions over each interval, stacked write-in boxes, lettered points, a line with UNEQUAL gaps, and
blank lines with guide dots to draw the marks. Route (Guide D): mark 0 and 1, count the intervals (gaps, not marks),
say "split into ___ equal parts", label each interval 1/n; n parts need n − 1 lines inside. Counting up 1/5, 2/5 ...
is the next step; the CCSS test items "Which letter shows 1/6?" and "mark 5/6 as point A" (NF test Q5, Q6) are
practised here with a short count of intervals from 0."""
from defs._yb20 import (BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, barsm, fnl, pw, NC, SFB)
from defs._w07_g3 import clock
from lessons import coins_svg

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
NL = lambda d, w=320, **k: fnl(d, w=w, labels="ends", **k)
SPLIT = lambda: fr(f'Split into {BOX} equal parts.')
EACH = lambda: FR()
TL = lambda d, marks=(): [{"k": "numberline", "from": 0, "to": 1, "den": d, "labels": "ends", "marks": [round(k / d, 4) for k in marks]}]

L = dict(
    id="G2_Fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "fractionbar", "fractionlines", "ruler"],
    grade="Grade 2",
    title="Fractions on a number line",
    ican="I can count the equal parts on a number line and name each interval.",
    ccss="3.NF.A.2",
    wrm="WRM Year 3 · Spring Block 3 · Step 7",
    student_intro="In this lesson we will split a number line from 0 to 1 into equal parts. We count the gaps, not the marks.",
    warm4=[
        dict(q=big("2 × 8 ="), a="16", slide="2 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("64 + 29 ="), a="93", slide="64 + 29 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Write the time.<div class="vis">{clock(7, 45, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="7:45",
             slide="What time does the clock show?", strand="Time", when="last month"),
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 25, 10, 5])}</div>{big(f"{BOX} dirhams")}', a="65 dirhams",
             slide="Count the money: 25 dh, 25 dh, 10 dh, 5 dh.", strand="Money", when="last month"),
    ],
    prereq=[
        dict(q=f'Count the equal parts.<div class="vis">{NC(barsm(5, 0, n=1, w=230, h=56))}</div>{big(BOX)}', a="5", slide="How many equal parts are in the bar?"),
        dict(q=big("Half of 70 ="), a="35", slide="What is half of 70?", calc=True),
        dict(q=f'Complete the part-whole model.<div class="vis">{pw("1", [(3, 8), None], r=54, fs=36)}</div>', a="5/8", slide="1 whole = 3/8 + ___"),
    ],
    intro=dict(
        vocab=[("interval", "the gap between two marks"), ("number line", "numbers at points on a line"), ("equal parts", "parts that are the same size")],
        svg=fnl(4, w=480, labels="ends", over=(1, 4), fs=30),
        rule="Count the gaps, not the marks. 4 equal gaps: each interval is 1/4.",
        stem="The number line is split into ___ equal parts. Each interval is 1/___.",
    ),
    ido=[
        dict(prompt="What is each interval?", svg=NL(4), work=EACH(), a="1/4 (4 equal parts)"),
        dict(wide=True, prompt="What is each interval?", svg=NL(5), work=EACH(), a="1/5 (5 equal parts)"),
        dict(prompt="Jaber wants 4 equal parts. How many lines go inside 0 and 1?", svg=NL(4, blank=True, guides=4),
             work=choices(["3 lines", "4 lines", "5 lines"]), a="3 lines"),
    ],
    wedo=[
        dict(prompt="Write the fraction over each interval.", svg=NL(3, over="box"), work="", a="1/3 over each interval"),
        dict(prompt="What is each interval?", svg=NL(8), work=EACH(), a="1/8 (8 equal parts)"),
        dict(prompt="The line is split into sixths. Which letter shows 1/6?", svg=NL(6, letters={1: "A", 3: "B", 5: "C"}),
             work=choices(["A", "B", "C"]), a="A"),
        dict(prompt="Is each interval 1/4?", svg=NL(4, uneven=[0.18, 0.45, 0.8]), work=choices(["Yes", "No"]), a="No. The parts are not equal."),
    ],
    youdo=[
        dict(stars=1, prompt="What is each interval?", svg=NL(6), work=EACH(), a="1/6 (6 equal parts)"),
        dict(stars=1, prompt="Write the fraction over each interval.", svg=NL(2, over="box"), work="", a="1/2 over each interval"),
        dict(wide=True, stars=1, prompt="What is each interval?", svg=NL(10, w=400), work=EACH(), a="1/10"),
        dict(stars=2, prompt="To make 6 equal parts, how many lines go inside 0 and 1?", svg="", work=choices(["5 lines", "6 lines", "7 lines"]), a="5 lines"),
        dict(stars=2, prompt="Draw lines to split the line into 4 equal parts.", svg=NL(4, blank=True, guides=4), work="", a="3 lines at the dots"),
        dict(wide=True, stars=2, prompt="The line is split into fifths. Which letter shows 1/5?", svg=NL(5, letters={3: "A", 1: "B", 4: "C"}),
             work=choices(["A", "B", "C"]), a="B"),
        dict(stars=3, prompt="1. Split the line into 6 equal parts. 2. Mark 5/6 as point A.", svg=NL(6, blank=True, guides=6), work="",
             a="5 lines at the dots. A on the 5th line from 0."),
        dict(wide=True, stars=3, prompt="Tariq says each interval is 1/6. Is Tariq right?", svg=NL(5),
             work=choices(["Yes", "No"]) + choices(["Tariq counted the marks.", "Tariq counted the gaps."]), a="No. 5 equal gaps, so 1/5. Tariq counted the 6 marks."),
    ],
    exit=[
        dict(prompt="What is each interval?", svg=NL(4), work=EACH(), a="1/4 (4 equal parts)"),
        dict(prompt="To make 5 equal parts, how many lines go inside 0 and 1?", svg="", work=big(f'{BOX} lines'), a="4 lines"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 7 · Fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/17rKe6oOClBbEXJvHvwmr4wFXbo0fDbiL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line from 0 to 1 is split into equal intervals, and each interval is a unit fraction: “The number line is split into ___ equal parts. Each interval is 1/___.”</p>
<div class="dnm"><b>Do not miss:</b> count the intervals (the gaps), not the marks. To make n equal parts you draw n − 1 lines inside 0 and 1.</div>
<h4>Key model</h4><p>A big 0 to 1 number line; jump each gap with a finger.</p>
<h4>Avoid</h4><p>Counting up 1/5, 2/5 ... (next step). Naming unequal parts as fifths.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, add 2-digit numbers, time, money in dirhams.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count equal parts: 5.</li><li>Half of 70 = 35.</li><li>1 = 3/8 + 5/8.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count equal parts or say “5 equal parts, so each is 1/5”, fold a strip into 5 first (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>number line</b> = numbers at points on a line</li><li><b>equal parts</b> = the same size</li></ul>
<h4>Teacher words</h4><ul><li>“What is an interval? Are all the intervals equal?”</li><li>“Why can we not just count the marks?”</li><li>“To make 5 parts, how many lines do we draw?”</li></ul>
<h4>Routine</h4><p>Mark 0 and 1, jump the gaps, say “___ equal parts”, write 1/n over each interval.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Quarters: 4 gaps, each 1/4.</li><li>Fifths: 5 gaps, each 1/5.</li><li>Jaber: 4 parts need 3 lines inside.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the marks:</b> “Jump each gap. Count the jumps.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A jumps the gaps with a finger, B says “Split into ___ equal parts. Each interval is 1/___.”</p>
<h4>Watch for</h4><ul><li><b>Writes the fraction on a mark:</b> “The fraction goes over the gap.”</li><li><b>Names unequal parts:</b> “Only equal parts can be quarters.”</li></ul>
<h4>If stuck</h4><p>Lay a paper strip folded into equal parts along the line.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers and paper strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count the gaps, name each interval. Leave the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 equal parts, each 1/4. Shows: counts intervals.</li><li>5 parts need 4 lines. Shows: parts vs inner lines.</li></ul>
<h4>Show call</h4><p>A line with 5 gaps. “Tariq says each gap is 1/6. Is he right?” (No: 6 marks but 5 gaps, so 1/5.)</p>""",
    "Sheet": sheet_guide("“The number line is split into ___ equal parts. Each interval is 1/___.” “To make ___ parts I draw ___ lines inside.”",
                         "A big 0 to 1 number line on the floor or board, paper strips to fold, rulers, counters to jump."),
}
L["warm_guide"] = warm_guide(["multiply facts", "add 2-digit numbers", "time", "money in dirhams"],
                             "Read the boxes aloud. Have a hundred square, a real clock and plain dirham coins.")
L["learn_guide"] = _gd(intro="In this lesson we will split a number line from 0 to 1 into equal parts. We count the gaps, not the marks.",
    point="The whole from 0 to 1 is cut into equal gaps, like a bar laid on its side. 4 equal gaps make the whole, so each gap is 1/4 of it.",
    ell="Pre-teach “interval”: trace a gap with a finger. “This gap is one interval.” Choral, partner, alone.",
    student="“The number line is split into ___ equal parts. Each interval is 1/___.”",
    tier2="Lay a strip folded in 4 along a 0 to 1 line. Jump a counter along each gap: 1, 2, 3, 4 jumps.",
    watch="Students who count 5 marks for 4 gaps. Response: “Jump the gaps. How many jumps from 0 to 1?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count equal parts.", point="The bar has 5 equal parts.",
             ell="Frame: “There are ___ equal parts.”", tier2="Touch each part once.", watch="Writing 6 (counts lines). Response: “Count the spaces.”",
             stuck="Gate: fold a strip into 5 first."),
        dict(intro="In this problem we find half of 70.", point="Half of 70 is 35: 7 tens split in 2 is 3 tens and 5.",
             ell="Frame: “Half of 70 is ___.”", tier2="7 ten rods: share into 2 groups (swap one rod for 10 ones).",
             watch="Writing 30 or 40. Response: “Double 35. Is it 70?”", calc=True),
        dict(intro="In this problem we find the missing part of 1 whole.", point="8 eighths make 1. 3 and 5 make 8, so 5/8.",
             ell="Frame: “3/8 and ___ make 1 whole.”", tier2="Draw a bar of 8, shade 3.", watch="Writing 5/5. Response: “The parts are eighths.”"),
    ],
    "ido": [
        dict(intro="In this problem we count the intervals.", point="4 equal gaps from 0 to 1, so each interval is 1/4 of the whole line.",
             steps=["Find 0 and 1.", "Jump each gap: 1, 2, 3, 4.", "Say: “Split into 4 equal parts.”", "Each interval is 1/4."],
             say="“Count the jumps, not the marks.”", student="“The number line is split into 4 equal parts. Each interval is 1/4.”",
             ell="Gesture a jump with a finger on each gap.", tier2="Lay a strip folded in 4 on the line.",
             watch="Saying 5 (counts the marks). Response: “Jump the gaps. How many jumps?”", tools=TL(4)),
        dict(intro="In this problem we count fifths.", point="5 equal gaps: each interval is 1/5. More parts means each part is smaller.",
             steps=["Find 0 and 1.", "Jump each gap: 5 jumps.", "Each interval is 1/5."],
             say="“How many equal intervals? What is each one worth?”", student="“Each interval is 1/5.”",
             ell="Frame: “Each interval is 1/___.”", tier2="Put a counter in each gap, then count the counters.",
             watch="Writing 1/6. Response: “6 marks, but how many gaps?”", tools=TL(5)),
        dict(intro="In this problem we check Jaber's plan.", point="4 equal parts need only 3 lines inside: the 0 and the 1 already make the ends.",
             steps=["Look at the dots: they show where the lines go.", "Count the dots: 3.", "3 lines make 4 parts."],
             say="“To make 4 parts, how many lines do we draw?”", student="“To make 4 parts I draw 3 lines inside.”",
             ell="Frame: “I draw ___ lines.”", tier2="Draw 3 lines on a strip; count the parts: 4.",
             watch="Circling 4 lines. Response: “Draw 4 lines inside. Count the parts: 5!”", tools=TL(4)),
    ],
    "wedo": [
        dict(intro="In this problem we label each interval.", point="3 equal gaps: each interval is 1/3. The fraction goes over the gap, not on a mark.",
             steps=["Jump the gaps: 3.", "Each gap is 1/3.", "Write 1/3 in each box."],
             ell="Partners: A jumps, B writes.", tier2="Shade one gap first: “This is 1/3.”",
             watch="Writing 1/3, 2/3, 3/3 (counting up). Response: “Each gap is the same size: 1/3.”", tools=TL(3)),
        dict(intro="In this problem we count eighths.", point="8 equal gaps: each interval is 1/8.",
             steps=["Jump each gap.", "Count 8.", "Each interval is 1/8."],
             ell="Frame: “Split into ___ equal parts.”", tier2="Count the gaps in 2 groups of 4.",
             watch="Writing 9. Response: “Count the gaps, not the marks.”", tools=TL(8)),
        dict(intro="In this problem we find the letter at 1/6.", point="1/6 is 1 interval from 0, so it is the first mark after 0.",
             steps=["Start at 0.", "Jump 1 gap.", "Read the letter: A."],
             ell="Frame: “1/6 is 1 jump from 0.”", tier2="Jump a counter 1 gap from 0.",
             watch="Choosing C (the 6th mark is 1). Response: “1/6 is 1 gap from 0.”", tools=TL(6, [1])),
        dict(intro="In this problem we check for equal parts.", point="The gaps are different sizes, so they are not quarters.",
             steps=["Look at each gap.", "Same size? No.", "Circle No."],
             ell="Forced choice: “equal or not equal?”", tier2="Lay a strip of paper on one gap and slide it.",
             watch="Circling Yes (4 gaps). Response: “Are the gaps the same size?”"),
    ],
    "youdo": [
        dict(intro="Count the intervals.", point="6 equal gaps: each interval is 1/6.",
             steps=["1. Find 0 and 1.", "2. Jump the gaps.", "3. Write the number of parts.", "4. Write 1/6."],
             tell="“Count the gaps, not the marks.”", ell="Frame: “Each interval is 1/___.”",
             tier2="Put a counter in each gap.", watch="Writing 7. Response: “Jump the gaps.”", tools=TL(6)),
        dict(intro="Label each interval.", point="2 equal gaps: each is 1/2.",
             steps=["1. Count the gaps: 2.", "2. Write 1/2 in each box."],
             tell="“Each gap gets the same fraction.”", ell="Frame: “Each interval is ___.”",
             tier2="Fold a strip in half on the line.", watch="Writing 1/2 and 2/2. Response: “Same size gaps, same fraction.”", tools=TL(2)),
        dict(intro="Name each interval.", point="10 equal gaps: each is 1/10.",
             steps=["1. Jump the gaps.", "2. Count 10.", "3. Write 1/10."],
             tell="“Count slowly. Touch each gap.”", ell="Frame: “Each interval is 1/___.”",
             tier2="Count in 2 groups of 5.", watch="Writing 1/11. Response: “11 marks, 10 gaps.”", tools=TL(10)),
        dict(intro="Find how many lines make 6 parts.", point="6 parts need 5 lines inside 0 and 1.",
             steps=["1. Think: the ends are 0 and 1.", "2. Lines inside = parts − 1.", "3. Circle 5 lines."],
             tell="“Draw it if you are not sure.”", ell="Frame: “6 parts need ___ lines.”",
             tier2="Draw a line and try.", watch="Circling 6 lines. Response: “Draw 6 lines. Count the parts.”"),
        dict(intro="Draw lines to make 4 equal parts.", point="3 lines inside, one at each dot, make 4 equal gaps.",
             steps=["1. Find the dots.", "2. Draw a line at each dot.", "3. Count the parts: 4."],
             tell="“Use a ruler. Draw at the dots.”", ell="Frame: “I drew ___ lines.”",
             tier2="Fold a strip in 4 and copy the folds.", watch="Drawing 4 lines. Response: “Count the parts you made.”", tools=TL(4)),
        dict(intro="Find the letter at 1/5.", point="1/5 is 1 interval from 0.",
             steps=["1. Start at 0.", "2. Jump 1 gap.", "3. Read the letter."],
             tell="“Start at 0, not at the letters.”", ell="Frame: “1/5 is at ___.”",
             tier2="Jump a counter.", watch="Choosing A (first letter read). Response: “Count from 0.”", tools=TL(5, [1])),
        dict(intro="Split the line and mark 5/6.", point="6 equal parts need 5 lines. 5/6 is 5 intervals from 0.",
             steps=["1. Draw a line at each dot: 5 lines.", "2. Start at 0.", "3. Jump 5 gaps.", "4. Write A on that line."],
             tell="“5/6 is 5 jumps from 0, 1 jump before 1.”", ell="Frame: “A is ___ jumps from 0.”",
             tier2="Jump a counter and count aloud.", watch="Marking A on the 6th mark (1). Response: “6 jumps is the whole. Go back 1.”",
             reveals="Places a non-unit fraction on a line.", tools=TL(6, [5])),
        dict(intro="Decide if Tariq is right.", point="The line has 6 marks but 5 equal gaps, so each interval is 1/5.",
             steps=["1. Count the gaps: 5.", "2. Each interval is 1/5.", "3. Circle No.", "4. Circle what Tariq counted."],
             tell="“Gaps or marks?”", ell="Frame: “Tariq counted the ___.”",
             tier2="Jump the gaps with a counter.", watch="Agreeing with Tariq. Response: “Jump the gaps. 6 or 5?”",
             reveals="Explains why we count intervals.", tools=TL(5)),
    ],
    "exit": [
        dict(intro="Count the intervals.", point="4 equal parts, each 1/4.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 5 and 1/5. Note it for tomorrow.", reveals="Counts intervals, not marks."),
        dict(intro="Find the lines for 5 parts.", point="5 parts need 4 lines inside.", ell="Read the task aloud once.", tier2="Allow a quick sketch.",
             watch="Writing 5. Note it for tomorrow.", reveals="Links parts to inner lines."),
    ],
})

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, NLF, FBAR, EQG, ARR, COL, BUN, CLK, PWT  # noqa: E402

STRIP = "Fold a paper strip into equal parts. Lay it on a line from 0 to 1."


def _gaps(d, say=None):
    return S([STRIP.replace("equal parts", f"{d} equal parts"), "Put a finger in each gap and count: " + ", ".join(str(i) for i in range(1, d + 1)) + "."],
             ["Draw the line. Number each gap, not each mark.", f"{d} gaps: each one is 1 of {d}."],
             say or "“Count the gaps, not the marks.”", [NLF(1, d), FBAR(d, 1)])


def _lines(d):
    return S([f"Fold a strip into {d} equal parts. Open it.", f"Count the folds inside: {d - 1}."], [f"Draw a line 0 to 1. Draw {d} gaps. Count the lines inside."],
             f"“{d} parts need {d - 1} lines inside.”", [NLF(1, d), FBAR(d, 0)])


close_gaps(L, {
    "prereq": [
        S(["Lay the bar on the table. Put a cube on each part.", "Count the cubes: 5."], ["Number each part 1 to 5."], "“Count each part once.”", [FBAR(5, 0)]),
        S(["Make 7 rods. Share them: 3 rods each, 1 rod left.", "Swap the last rod for 10 cubes: 5 each. 35."], ["Draw a bar of 70. Split it in 2."], "“Half of 60 is 30. Half of 10 is 5. 35.”", [EQG(2, 35), PWT(70, [35, 35])]),
        S(["Fold a strip into 8. Color 3 parts.", "Count the parts not colored: 5."], ["Draw a bar of 8. Shade 3. Count the rest."], "“3 eighths and 5 eighths make 1 whole.”", [FBAR(8, 3), NLF(1, 8, marks=[0.375])]),
    ],
    "ido": [_gaps(4), _gaps(5), _lines(4)],
    "wedo": [
        _gaps(3, "“Each gap is 1 third.”"), _gaps(8),
        S([STRIP.replace("equal parts", "6 equal parts"), "Count 1 gap from 0. Which letter is there?"], ["Draw the line. Number the gaps from 0."], "“1 sixth is 1 gap from 0.”", [NLF(1, 6, marks=[0.1667])]),
        S(["Fold a strip into 4 equal parts. Lay it on the line.", "The parts do not match the line's parts."], ["Look at each gap. Are they all the same size?"], "“Quarters must be equal parts.”", [NLF(1, 4), FBAR(4, 0)]),
    ],
    "youdo": [
        _gaps(6), _gaps(2, "“2 gaps: each one is 1 half.”"), _gaps(10), _lines(6), _lines(4),
        S([STRIP.replace("equal parts", "5 equal parts"), "Count 1 gap from 0. Which letter is there?"], ["Draw the line. Number the gaps from 0."], "“1 fifth is 1 gap from 0.”", [NLF(1, 5, marks=[0.2])]),
        S(["Fold a strip into 6. Lay it on the line.", "Count 5 gaps from 0: that is A."], ["Draw 5 lines inside. Count 5 gaps from 0."], "“5 sixths is 5 gaps from 0.”", [NLF(1, 6, marks=[0.8333]), FBAR(6, 5)]),
        S(["Put a finger in each gap and count: 5.", "Count the marks: 6. The gaps are the parts."], ["Number the gaps. Ring the marks."], "“Count the gaps, not the marks.”", [NLF(1, 5), FBAR(5, 1)]),
    ],
    "exit": [_gaps(4, "“4 gaps: each one is 1 quarter.”"), _lines(5)],
}, [
    dict(intro="In this box we find 2 × 8.", steps=["2 groups of 8.", "Double 8: 16."], point="2 × 8 is double 8.",
         ell="Frame: “2 groups of 8 is ___.”", tier2="Use 2 towers of 8.", watch="Writing 10 (adds). Response: “2 groups of 8.”", tools=[EQG(2, 8)],
         support=S(["Make 2 towers of 8 cubes. Count all: 16."], ["Draw 2 rows of 8 dots."], "“Double 8 is 16.”", [ARR(2, 8)])),
    dict(intro="In this box we add 64 + 29.", steps=["Ones: 4 + 9 = 13. Exchange.", "Tens: 6 + 2 + 1 = 9.", "Write 93."], point="13 ones is 1 ten and 3 ones.",
         ell="Frame: “64 + 29 = ___.”", tier2="Build with base 10.", watch="Writing 83. Response: “Add the exchanged ten.”", tools=[COL("+", 64, 29)],
         support=S(["Build 64 and 29. Swap 10 cubes for a rod: 93."], ["Draw sticks and dots. Ring 10 dots."], "“10 ones make 1 ten.”", [BUN(93), COL("+", 64, 29)])),
    dict(intro="In this box we read the time.", steps=["The short hand is between 7 and 8: 7.", "The long hand is on 9: 45 minutes.", "Write 7:45."], point="Count the minutes in 5s to the long hand.",
         ell="Frame: “It is ___.”", tier2="Count in 5s around a clock.", watch="Writing 8:45. Response: “The short hand has not reached 8.”", tools=[CLK("7:45")],
         support=S(["Set a clock to 7:00. Move the long hand to 9, counting in 5s."], ["Draw the clock. Write 5, 10, 15 ... by the numbers."], "“Long hand on 9: 45 minutes.”", [CLK("7:45")])),
    dict(intro="In this box we count the money.", steps=["25, 50.", "60.", "65."], point="Count the biggest coins first, then count on.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use play coins.", watch="Writing 4. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 25, 10, 5]}],
         support=S(["Use play coins. Count on: 25, 50, 60, 65."], ["Write the total under each coin."], "“Count the value.”", [{"k": "coins", "coins": [25, 25, 10, 5]}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fractions on a number line are Grade 3 (3.NF.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'total': 16}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 64 + 29 with your number cards.', choices=[92, 93, 94], answer=93, correct_when='Shows 93 (the number cards): 93'),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['7:40', '7:45', '7:50'], answer='7:45', correct_when='Points to or taps 7:45: 7:45', tool={'k': 'clock', 'time': '7:45'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['55 dirhams', '65 dirhams', '75 dirhams'], answer='65 dirhams', correct_when='Points to or taps 65 dirhams: 65 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10, 5]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fractionbar', 'den': 5, 'shaded': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'equalgroups', 'groups': 2, 'each': 35, 'total': 70}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 eighths', '5 eighths', '6 eighths'], answer='5 eighths', correct_when='Points to or taps 5 eighths: 5 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 3}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter (4 equal parts)', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'ends', 'marks': []}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='1 fifth', correct_when='Points to or taps 1 fifth: 1 fifth (5 equal parts)', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 5, 'labels': 'ends', 'marks': []}),
        dict(mode='hold_up', card='fingers', prompt='Show how many lines go inside 0 and 1 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 lines (fingers or the 3 card): 3 lines', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'ends', 'marks': []}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): 1 third over each interval', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 3, 'labels': 'ends', 'marks': []}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 eighth', '2 eighths', '3 eighths'], answer='1 eighth', correct_when='Points to or taps 1 eighth: 1 eighth (8 equal parts)', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 8, 'labels': 'ends', 'marks': []}),
        dict(mode='point', prompt='Point to the one: which letter shows 1 sixth?', correct_when='Points to A', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6, 'labels': 'ends', 'marks': [0.1667]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is each interval 1 quarter?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The parts are not equal.', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 sixth', '2 sixths', '3 sixths'], answer='1 sixth', correct_when='Points to or taps 1 sixth: 1 sixth (6 equal parts)', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6, 'labels': 'ends', 'marks': []}),
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): 1 half over each interval', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 2, 'labels': 'ends', 'marks': []}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 tenth', '2 tenths', '3 tenths'], answer='1 tenth', correct_when='Points to or taps 1 tenth: 1 tenth', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 10, 'labels': 'ends', 'marks': []}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 lines (fingers or the 5 card): 5 lines', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6}),
        dict(mode='build', prompt='Use the tool to make lines to split the line into 4 equal parts.', correct_when='Builds it: 3 lines at the dots', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'ends', 'marks': []}),
        dict(mode='point', prompt='Point to the one: which letter shows 1 fifth?', correct_when='Points to B', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 5, 'labels': 'ends', 'marks': [0.2]}),
        dict(mode='build', prompt='Use the number line to show 5 sixths as point A.', correct_when='Builds it: 5 lines at the dots. A on the 5th line from 0.', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6, 'labels': 'ends', 'marks': [0.8333]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 5 equal gaps, so 1 fifth. Tariq counted the 6 marks.', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 5, 'labels': 'ends', 'marks': []}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter (4 equal parts)'),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 lines (fingers or the 4 card): 4 lines'),
    ],
})
