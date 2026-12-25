"""G3 · Hundredths as decimals. Support block lesson (G3 W12).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 8 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb08.py): hundred squares (1 whole,
filled down full columns so the tenths show) and loose decimal counters (0.1 blue, 0.01 purple). No place value
chart headings yet (Guide D: that is the next step)."""
import svg
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._yb08 import hgrid, dcounters, row, col, frame, big, ORANGE, BLUE
from defs._g4_fractions_b import xeq

DG = lambda n: {"k": "decimalgrid", "shaded": n}
PVC = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
FB = lambda n: {"k": "fractionbar", "den": 100, "shaded": n}


def g(n, two=True, cell=20):
    """hundred square: full columns blue, the extra hundredths orange."""
    return hgrid(n, cell=cell, c2=ORANGE if two else None)


L = dict(
    id="G3_Hundredths_as_decimals", warm_h=30, check_h=48,
    tools=["decimalgrid", "pvchart", "fractionbar", "numberline"],
    grade="Grade 3",
    title="Hundredths as decimals",
    ican="I can write hundredths as decimals: 3 hundredths is 0.03.",
    ccss="3.NF.A.1, 4.NF.C.6",
    wrm="WRM Year 4 · Spring Block 4 · Step 8",
    student_intro="In this lesson we will write hundredths as decimals.",
    warm4=[
        dict(q='<p class="big">9 × 7 =</p>', a="63", slide="9 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the value of the 7 in 572.<p class="frame">{BOX}</p>', a="70", slide="Write the value of the 7 in 572.", strand="Place value", when="last week"),
        dict(q='<p class="big">5/8 − 2/8 =</p>', a="3/8", slide="5/8 − 2/8 = ___", strand="Fractions", when="last month", calc=True),
        dict(q=f'Write the time.<div class="vis">{svg.clock(9, 15, r=60)}</div><p class="frame">{BOX} : {BOX}</p>', a="9:15",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'How many hundredths in 1 tenth?<div class="vis">{hgrid(10, cell=12)}</div><p class="frame">{BOX} hundredths</p>', a="10",
             slide="How many hundredths in 1 tenth?"),
        dict(q=f'Write 3 tenths as a decimal.<p class="frame">{BOX}</p>', a="0.3", slide="Write 3 tenths as a decimal."),
        dict(q=f'How many tenths make 1 whole?<p class="frame">{BOX} tenths</p>', a="10",
             slide="How many tenths make 1 whole?"),
    ],
    intro=dict(
        vocab=[("hundredth", "1 of 100 equal parts: 1/100 = 0.01"), ("tenth", "1 of 10 equal parts: 0.1 = 10 hundredths"),
               ("decimal point", "it separates the ones from the tenths")],
        svg=row(g(13, cell=18), col(xeq([(13, 100), "=", "0.13"], fs=40), dcounters(0, 1, 3, r=20), gap=14), gap=40),
        rule="1 hundredth = 1/100 = 0.01. 10 hundredths = 1 tenth = 0.1.",
        stem="___ hundredths = ___/100 = 0.___",
    ),
    ido=[
        dict(wide=True, prompt="Write each number as a decimal.",
             svg=row(col(g(3, False, cell=22), dcounters(0, 0, 3, r=22), gap=10), col(g(30, False, cell=22), dcounters(0, 3, 0, r=22), gap=10), gap=80),
             work=frame(f'3 hundredths = {BOX}') + frame(f'3 tenths = {BOX}'),
             a="3/100 = 0.03 and 3/10 = 0.3",
             notes="SAY: '3 small squares. Each is 1 hundredth. 3 hundredths is 0.03.' Then: '3 columns. Each column is 1 tenth. 3 tenths is 0.3.' ASK: 'Which is greater?' (0.3: it fills 30 squares.)"),
        dict(wide=True, prompt="10 hundredths make 1 tenth. Write the decimal.",
             svg=row(g(10, False), dcounters(0, 0, 10, r=19), gap=50),
             work=frame(f'10 hundredths = 1 tenth = {BOX}'), a="0.1",
             notes="Count the 0.01 counters: 1 hundredth, 2 hundredths … 10 hundredths. SAY: '10 hundredths fill 1 column: 1 tenth.' Swap the ten 0.01 counters for one 0.1 counter. 'We exchange 10 hundredths for 1 tenth: 0.1.'"),
        dict(wide=True, prompt="13 hundredths is 1 tenth and 3 hundredths. Write the decimal.",
             svg=row(g(13), dcounters(0, 1, 3, r=19), gap=50),
             work=frame(f'1 tenth and 3 hundredths = {BOX}'), a="0.13",
             notes="SAY: '1 full column is 1 tenth: 0.1. 3 more squares are 3 hundredths: 0.03.' Point to the tenths digit, then the hundredths digit. '1 tenth and 3 hundredths is 0.13. Thirteen hundredths.'"),
    ],
    wedo=[
        dict(prompt="Saad says, “I can see 6 hundreds.” Is Saad correct?", svg=dcounters(0, 0, 6, r=24),
             work=yes_no() + frame(f'It is {BOX}'), a="No. There are 6 hundredths: 0.06.",
             notes="ASK: 'What is on each counter?' (0.01.) SAY: 'Hundred-THS. Say the ths.' Choral: '6 hundredths is 0.06.'"),
        dict(prompt="Write the fraction and the decimal.", svg=g(36),
             work=frame(f'{BOX}/100 = {BOX}'), a="36/100 = 0.36",
             notes="Partners count the full columns (3 tenths) then the extra squares (6 hundredths). 36 hundredths: 36/100 = 0.36."),
        dict(prompt="Circle the decimal the counters show.", svg=dcounters(0, 1, 4, r=24),
             work=choices(["0.41", "0.14", "0.5"]), a="0.14",
             notes="ASK: 'How many tenths?' (1.) 'How many hundredths?' (4.) '1 tenth and 4 hundredths: 0.14.' Why not 0.41? 0.41 is 4 tenths and 1 hundredth."),
        dict(prompt="Break apart 0.48 into tenths and hundredths.", svg=g(48),
             work=frame(f'0.4 and {BOX} hundredths'), a="8 hundredths (0.48 is 4 tenths and 8 hundredths)",
             notes="ASK: 'How many full columns?' (4 tenths: 0.4.) 'How many more squares?' (8 hundredths: 0.08.) Stem: '48 hundredths is 4 tenths and 8 hundredths.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the decimal.", svg=g(24), work=frame(f'{BOX}'), a="0.24"),
        dict(stars=1, prompt="Write 9 hundredths as a decimal.", svg=dcounters(0, 0, 9, r=22), work=frame(f'{BOX}'), a="0.09"),
        dict(stars=1, prompt="Write the decimal the counters show.", svg=dcounters(0, 2, 5, r=22), work=frame(f'{BOX}'), a="0.25"),
        dict(stars=2, prompt="Shade the hundred square to show 0.35.", svg=hgrid(0, cell=20, write=True), a="3 full columns and 5 more squares (35 squares)"),
        dict(stars=2, prompt="Reem says, “3 hundreds is the same as 0.03.” Is Reem correct?", work=yes_no() + frame(f'3 hundreds = {BOX}'),
             a="No. 3 hundreds = 300. 3 hundredths is 0.03."),
        dict(stars=2, prompt="Complete.", svg=g(40, False), work=frame(f'0.4 = {BOX} hundredths'), a="40", notes="0.4 = 4 tenths = 40 hundredths (0.40)"),
        dict(stars=3, prompt="Dana says 0.6 is shaded. Jassim says 60 hundredths. Who is correct?", svg=g(60, False),
             work=choices(["Dana", "Jassim", "Both"]), a="Both. 6 tenths = 60 hundredths = 0.6."),
        dict(stars=3, prompt="Shade 0.12 in two different ways.", svg=row(hgrid(0, cell=18, write=True), hgrid(0, cell=18, write=True), gap=30),
             a="For example: 1 column and 2 squares; or 12 squares in other places"),
    ],
    exit=[
        dict(wide=True, prompt="Write 82 hundredths as a decimal.", work=frame(f'82 hundredths = {BOX}'), a="0.82"),
        dict(wide=True, prompt="Break apart 0.36 into tenths and hundredths.", work=frame(f'0.36 = {BOX} + 0.06'), a="0.3"),
    ],
)

# ---------- Guide D (Y4 Spr B4 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 8 · Hundredths as decimals"
L["guide_url"] = "https://drive.google.com/file/d/18I0I6nTRCuBjj49wUNNTyJKrVnG0BcGZ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A hundredth written as a decimal is 0.01, so a number of hundredths has a matching decimal: “___ hundredths as a decimal is 0.___. 1 tenth = 0.1 = 10 hundredths.”</p>
<div class="dnm"><b>Do not miss:</b> say hundred-THS. 3 hundredths is 0.03, not 0.3. 10 hundredths exchange for 1 tenth.</div>
<h4>Key model</h4><p>The hundred square (1 whole: a column is a tenth, a small square is a hundredth) beside 0.1 and 0.01 counters.</p>
<h4>Avoid</h4><p>Place value chart headings (next step). Never “move the decimal point”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, place value, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 hundredths in 1 tenth.</li><li>3 tenths = 0.3.</li><li>7 squares of 100 = 7/100.</li></ul>
<div class="dnm"><b>Gate:</b> if tenths as decimals (0.3) are not secure, stay with tenths. Run the instructional assistant pre-teach: show 4/10 and 4/100 with counters and a hundred square.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>hundredth</b> = 1 of 100 equal parts: 0.01</li><li><b>tenth</b> = 1 of 10 equal parts: 0.1</li><li><b>decimal point</b> = it separates the ones from the tenths</li></ul>
<h4>Teacher words</h4><ul><li>“One hundredth is 0.01.”</li><li>“How many tenths? How many hundredths?”</li><li>“Say the ths: hundred-THS.”</li></ul>
<h4>Routine</h4><p>Read it, model it (counters or squares), say it, write the decimal, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3/100 = 0.03 and 3/10 = 0.3: compare on two squares.</li><li>10 hundredths = 1 tenth = 0.1 (exchange counters).</li><li>13 hundredths = 1 tenth and 3 hundredths = 0.13.</li></ol>
<h4>Watch for</h4><ul><li><b>3/100 written 0.3:</b> “3 tenths is 0.3. 3 hundredths is smaller: 0.03.”</li><li><b>“6 hundreds”:</b> “Hundred-THS. These are 0.01 counters.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the tenths, partner B says the hundredths; together they say the decimal.</p>
<h4>Watch for</h4><ul><li><b>Saad (6 hundreds):</b> “Read the counter: 0.01. 6 hundredths.”</li><li><b>0.41 for 1 tenth and 4 hundredths:</b> “Tenths first, then hundredths.”</li></ul>
<h4>If stuck</h4><p>Single amounts first (0.03, 0.3), then the exchange, then two-digit hundredths.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred squares and 0.1 / 0.01 counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 1 hundredth = 0.01, ___ hundredths = 0.___. Leave the ★★★ problems until single hundredths are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>82/100 = 0.82. Shows: writes hundredths as decimals.</li><li>0.36 = 0.3 + 0.06. Shows: breaks apart a decimal.</li></ul>
<h4>Show call</h4><p>Show 2 tenths counters and 7 hundredths counters. “What number is this? Break it apart two ways.” (0.27 = 0.2 + 0.07 = 0.1 + 0.17.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ hundredths = ___/100 = 0.___” “___ tenths and ___ hundredths is 0.___”</p><h4>Support</h4><p>Hundred squares and 0.1 / 0.01 counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a multiplication chart, base 10 blocks, fraction strips and a clock.")
L["learn_guide"] = _gd(intro="In this lesson we will write hundredths as decimals.",
    point="The hundred square is 1 whole. A column is 1 tenth (0.1). A small square is 1 hundredth (0.01), so 10 small squares fill a column.",
    ell="Pre-teach 3 words: hundredth, tenth, decimal point. Stress the ending: hundred-THS. Point to the square, then the column.",
    student="“___ hundredths = ___/100 = 0.___” Rehearse: choral, partner, alone.",
    tier2="Lay ten 0.01 counters on one column of the square, then swap them for one 0.1 counter.")
for p, gg in zip(L["prereq"], [
    _gd(intro="In this problem we count the hundredths in 1 tenth.",
        steps=["Look at the shaded column.", "Count the small squares in it.", "Write 10."],
        tools=[DG(10)], point="1 column of the hundred square is 1 tenth. It has 10 hundredths.", say="“How many small squares in 1 column?”",
        ell="Frame: “There are 10 hundredths in 1 tenth.”", tier2="Count the squares with a finger.",
        watch="Writing 100. Response: “Only 1 column. Count it.”"),
    _gd(intro="In this problem we write 3 tenths as a decimal.",
        steps=["Write 0 ones.", "Write the decimal point.", "Write 3 in the tenths: 0.3."],
        tools=[PVC("0.3"), {"k": "fractionbar", "den": 10, "shaded": 3}], point="Tenths go just after the decimal point.", say="“3 tenths. Where does the 3 go?”",
        ell="Chorus: “3 tenths is 0.3.”", tier2="Show 3 tenths on a strip of 10.",
        watch="Writing 3.0 or 0.03. Response: “Tenths is the first place after the point.”",
        stuck="Gate: if tenths are not secure, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count the tenths in 1 whole.",
        steps=["Look at a whole split into 10 equal parts.", "Each part is 1 tenth.", "Count them: 10 tenths."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 10}, DG(100)], point="10 tenths make 1 whole, just as 10 hundredths make 1 tenth.", say="“How many tenths fill the whole?”",
        ell="Frame: “10 tenths make 1 whole.”", tier2="Count the columns of a hundred square.",
        watch="Writing 100. Response: “Tenths are the columns. Count the columns.”"),
]): p["guide"] = gg
for p, gg in zip(L["ido"], [
    _gd(intro="In this problem we write 3 hundredths and 3 tenths as decimals.",
        steps=["3 small squares: 3 hundredths.", "Write 0.03: the 3 is in the hundredths.", "3 columns: 3 tenths.", "Write 0.3."],
        tools=[DG(3), DG(30), PVC("0.03")],
        point="Same digit, different place: 3 hundredths is 10 times smaller than 3 tenths. The picture shows it.", say="“3 hundredths is 0.03. 3 tenths is 0.3.”",
        student="“3 hundredths as a decimal is 0.03.”",
        ell="Point to the small squares, then the columns, as you say each word.", tier2="Hold a 0.01 counter and a 0.1 counter side by side.",
        watch="Writing 0.3 for 3/100. Response: “Is it 3 columns or 3 squares?”"),
    _gd(intro="In this problem we exchange 10 hundredths for 1 tenth.",
        steps=["Count 10 hundredths: 0.01, 0.02 … 0.10.", "10 hundredths fill 1 column.", "Exchange them for 1 tenth.", "Write 0.1."],
        tools=[DG(10), PVC("0.10")],
        point="10 hundredths = 1 tenth, because 10 small squares fill 1 column.", say="“We exchange 10 hundredths for 1 tenth.”",
        student="“10 hundredths = 1 tenth = 0.1.”",
        ell="Gesture: swap. Frame: “10 hundredths make 1 tenth.”", tier2="Physically swap ten 0.01 counters for one 0.1 counter.",
        watch="Writing 0.010. Response: “1 tenth: the 1 goes in the tenths.”"),
    _gd(intro="In this problem we write 13 hundredths as a decimal.",
        steps=["1 full column: 1 tenth, 0.1.", "3 more squares: 3 hundredths, 0.03.", "1 tenth and 3 hundredths: 0.13."],
        tools=[DG(13), PVC("0.13")],
        point="13 hundredths is 1 tenth and 3 hundredths. Each digit shows one part.", say="“How many tenths? How many hundredths?”",
        student="“1 tenth and 3 hundredths is 0.13.”",
        ell="Frame: “___ tenth and ___ hundredths is 0.___”", tier2="Build it with 1 blue and 3 purple counters.",
        watch="Writing 0.103. Response: “1 tenth, then 3 hundredths: 2 digits after the point.”"),
]): p["guide"] = gg
for p, gg in zip(L["wedo"], [
    _gd(intro="In this problem we check Saad. Saad says 6 hundreds.",
        steps=["Read a counter: 0.01.", "There are 6 of them.", "6 hundredths, not hundreds.", "Write 0.06. Circle No."],
        tools=[PVC("0.06"), DG(6)],
        point="Hundred-THS are tiny parts; hundreds are big numbers.", say="“Say the ths.”", student="“There are 6 hundredths. It is 0.06.”",
        ell="Chorus: “hundreds, hundred-THS.” Stress the end.", tier2="Show a hundred flat next to one small square.",
        watch="Writing 600 or 0.6. Response: “Each counter is 0.01.”"),
    _gd(intro="In this problem we write a fraction and a decimal for the square.",
        steps=["Count the full columns: 3 tenths.", "Count the extra squares: 6 hundredths.", "36 hundredths: 36/100.", "Write 0.36."],
        tools=[DG(36), PVC("0.36")],
        point="Fraction and decimal name the same amount.", say="“How many hundredths in all?”", student="“36 hundredths = 36/100 = 0.36.”",
        ell="Partners say the stem together.", tier2="Count columns in 10s: 10, 20, 30, then 31 … 36.",
        watch="Writing 3.6. Response: “Is the square more than 1 whole?”"),
    _gd(intro="In this problem we find the decimal for the counters.",
        steps=["Count the tenths: 1.", "Count the hundredths: 4.", "Write tenths first: 0.14.", "Circle 0.14."],
        tools=[PVC("0.14"), DG(14)],
        point="The tenths digit comes first after the point.", say="“How many tenths? How many hundredths?”", student="“1 tenth and 4 hundredths is 0.14.”",
        ell="Forced choice: “0.41 or 0.14?”", tier2="Sort the counters into tenths and hundredths first.",
        watch="Circling 0.41. Response: “0.41 is 4 tenths. Count the blue counters.”"),
    _gd(intro="In this problem we break apart 0.48.",
        steps=["Count full columns: 4 tenths, 0.4.", "Count the extra squares: 8 hundredths.", "Write 8 in the box."],
        tools=[DG(48), PVC("0.48")],
        point="A decimal is its tenths plus its hundredths.", say="“48 hundredths is 4 tenths and…?”", student="“0.48 is 4 tenths and 8 hundredths.”",
        ell="Frame: “48 hundredths is ___ tenths and ___ hundredths.”", tier2="Cover the extra squares, then the columns.",
        watch="Writing 8 tenths. Response: “8 squares: 8 hundredths, 0.08.”"),
]): p["guide"] = gg
for p, gg in zip(L["youdo"], [
    _gd(intro="In this problem we write the decimal for the square.",
        steps=["Count full columns: 2 tenths.", "Count extra squares: 4 hundredths.", "Write 0.24."],
        tools=[DG(24), PVC("0.24")], point="Columns are tenths, squares are hundredths.",
        tell="“Count the columns first.”", ell="Frame: “___ tenths and ___ hundredths.”",
        tier2="Count all squares: 24 hundredths.", watch="Writing 2.4. Response: “Less than 1 whole square.”"),
    _gd(intro="In this problem we write 9 hundredths as a decimal.",
        steps=["9 hundredths: no tenths.", "Write 0, then the decimal point, then 0 tenths.", "Write 9 in the hundredths: 0.09."],
        tools=[PVC("0.09"), DG(9)], point="No tenths: a 0 holds the tenths place.",
        tell="“No tenths? Write a 0 in the tenths.”", ell="Chorus: “9 hundredths is 0.09.”",
        tier2="Count the 0.01 counters.", watch="Writing 0.9. Response: “0.9 is 9 tenths.”"),
    _gd(intro="In this problem we read the counters.",
        steps=["Count the 0.1 counters: 2 tenths.", "Count the 0.01 counters: 5 hundredths.", "Write 0.25."],
        tools=[PVC("0.25"), DG(25)], point="Tenths, then hundredths.",
        tell="“Read the number on each counter.”", ell="Frame: “2 tenths and 5 hundredths is ___.”",
        tier2="Sort counters by color.", watch="Writing 0.7 (2 + 5). Response: “The counters are worth different amounts.”"),
    _gd(intro="In this problem we shade 0.35 of the hundred square.",
        steps=["0.35 is 3 tenths and 5 hundredths.", "Shade 3 full columns.", "Shade 5 more squares.", "Check: 35 squares."],
        tools=[DG(35), PVC("0.35")], point="★★ Build the decimal: tenths as columns, hundredths as squares.",
        tell="“Shade the columns first.”", ell="Frame: “I shaded ___ columns and ___ squares.”",
        tier2="Count aloud while shading.", watch="Shading 35 columns or 3 squares. Response: “Tenths are columns.”"),
    _gd(intro="In this problem we check Reem. Reem says 3 hundreds is 0.03.",
        steps=["Read 0.03: 3 hundredths.", "3 hundreds is 300.", "Circle No.", "Write 300."],
        tools=[PVC("0.03"), {"k": "pvchart", "digits": 300}], point="★★ Hundreds and hundredths are different.",
        tell="“Listen for the ths.”", ell="Frame: “Reem is not correct because ___.”",
        tier2="Show 3 hundred flats and 3 small squares.", watch="Saying yes. Response: “Is 0.03 bigger or smaller than 1?”"),
    _gd(intro="In this problem we write 0.4 as hundredths.",
        steps=["0.4 is 4 tenths.", "Each tenth is 10 hundredths.", "4 tenths = 40 hundredths."],
        tools=[DG(40), PVC("0.40")], point="★★ 0.4 = 0.40: the same amount, named two ways.",
        tell="“Count the squares in the columns.”", ell="Frame: “4 tenths = ___ hundredths.”",
        tier2="Count columns in 10s: 10, 20, 30, 40.", watch="Writing 4. Response: “4 tenths. How many hundredths?”"),
    _gd(intro="In this problem we check Dana and Jassim.",
        steps=["Count the columns: 6 tenths, 0.6.", "Count the squares: 60 hundredths.", "Both name the same amount.", "Circle Both."],
        tools=[DG(60), PVC("0.60")], point="★★★ 0.6 = 60 hundredths = 0.60.", student="“Both. 6 tenths is 60 hundredths.”",
        tell="“Can one amount have two names?”", ell="Frame: “They are both correct because ___.”",
        tier2="Count it both ways on the square.", watch="Choosing only one. Response: “Count columns, then squares.”",
        reveals="Equivalence of tenths and hundredths."),
    _gd(intro="In this problem we shade 0.12 in two ways.",
        steps=["0.12 is 12 hundredths.", "Way 1: 1 column and 2 squares.", "Way 2: 12 squares anywhere.", "Count: 12 each time."],
        tools=[DG(12)], point="★★★ The amount stays 12 hundredths, the shape can change.", student="“Both show 12 hundredths.”",
        tell="“Count to 12 every time.”", ell="Frame: “I shaded 12 hundredths.”",
        tier2="Do one way only.", watch="Shading 12 columns. Response: “12 hundredths: small squares.”",
        reveals="Understands a hundredth as a unit."),
]): p["guide"] = gg
for p, gg in zip(L["exit"], [
    _gd(intro="In this problem we write 82 hundredths as a decimal.",
        steps=["82 hundredths: 8 tenths and 2 hundredths.", "Write 0.82."],
        tools=[PVC("0.82"), DG(82)], point="Write hundredths as a decimal.", ell="Read the prompt aloud once.",
        tier2="Hundred square allowed; no adult prompting.", watch="Writing 8.2 or 0.082. Note who.",
        reveals="Writes hundredths as decimals."),
    _gd(intro="In this problem we break apart 0.36.",
        steps=["3 tenths: 0.3.", "6 hundredths: 0.06.", "Write 0.3 in the box."],
        tools=[PVC("0.36"), DG(36)], point="Break apart into tenths and hundredths.", ell="Read the prompt aloud once.",
        tier2="Hundred square allowed; no adult prompting.", watch="Writing 3 or 0.03. Note who.",
        reveals="Breaks apart a decimal."),
]): p["guide"] = gg

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, PV, PVD, DG, FB, CLK  # noqa: E402


def hd(n, extra=None):
    """support card: n hundredths as a decimal."""
    t, h = divmod(n, 10)
    q = f"0.{t}{h}"
    return S([f"Shade {n} small square{'s' if n > 1 else ''} on a hundred square" + (f": {t} full column{'s' if t > 1 else ''} and {h} more." if t else "."),
              f"Each column is 1 tenth. Each small square is 1 hundredth.", f"{t} tenth{'s' if t != 1 else ''} and {h} hundredth{'s' if h != 1 else ''} is {q}."],
             [f"Draw an O t h chart. Write 0 ones, {t} tenths, {h} hundredths.", f"Read: {q}."],
             "“The second place after the point is hundredths.”", [DG(n), PVD(q)], extra)


done(L, warm=[
    wmul(9, 7),
    W("In this box we find the value of the 7 in 572.", ["Say the columns: hundreds, tens, ones.", "The 7 is in the tens.", "It is worth 70."],
      "A digit's value depends on its column.", "Frame: “The 7 is in the ___ column. It is worth ___.”", "Build 572 with base 10 blocks.",
      "Writing 7. Response: “7 what? Which column is it in?”", [PV(572, ["H", "T", "O"])],
      S(["Build 572: 5 flats, 7 rods, 2 cubes.", "The 7 rods are 7 tens: 70."], ["Write 572 in an H T O chart.", "Circle the 7. Read the column: tens."], "“7 tens is 70.”", [PV(572, ["H", "T", "O"])])),
    W("In this box we subtract 5 eighths − 2 eighths.", ["Both are eighths.", "5 − 2 = 3.", "3 eighths."],
      "Same denominator: subtract the numerators. The parts stay eighths.", "Frame: “5 eighths take away 2 eighths is ___ eighths.”", "Shade 5 eighths on a strip. Cross out 2.",
      "Writing 3/0 or 3/16. Response: “The parts are still eighths.”", [FB(8, 5)],
      S(["Fold a strip into 8 parts. Shade 5.", "Cover 2 shaded parts. Count what is left: 3."], ["Draw a bar in 8 parts. Shade 5. Cross out 2.", "3 eighths are left."], "“Take away parts. The part size stays.”", [FB(8, 5), FB(8, 3)])),
    W("In this box we read the time 9:15.", ["The hour hand is just past 9.", "The minute hand is on 3: 15 minutes.", "9:15, quarter past 9."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 9:15.",
      "Writing 3:09 (reads the hands the wrong way). Response: “Short hand is the hour.”", [CLK("9:15")],
      S(["Set a real clock to 9:15.", "Count the minute hand in 5s: 15."], ["Draw a clock. Shade 1 quarter after 12.", "Write 9:15."], "“Quarter past is 15 minutes.”", [CLK("9:15")])),
], sup={
    "prereq": [
        S(["Shade 1 column of a hundred square: 1 tenth.", "Count the small squares in it: 10."], ["Draw a tenth strip next to 10 hundredth squares.", "Same size."], "“1 tenth is 10 hundredths.”", [DG(10)]),
        S(["Fold a strip into 10 parts. Shade 3.", "3 tenths: 0.3."], ["Draw an O t chart: 0, 3.", "Read: 0.3."], "“3 tenths is 0.3.”", [FB(10, 3), PVD("0.3")]),
        S(["Fold a strip into 10 parts.", "All 10 parts fill the strip: 1 whole."], ["Draw the bar. Shade all 10.", "10 tenths = 1."], "“10 tenths make 1 whole.”", [FB(10, 10)]),
    ],
    "ido": [
        S(["Shade 3 small squares on one hundred square and 3 columns on another.", "3 hundredths = 0.03. 3 tenths = 0.3."], ["Write both in an O t h chart.", "The 3 is in a different place."], "“3 hundredths is smaller than 3 tenths.”", [DG(3), DG(30)]),
        hd(10, "10 hundredths is 1 tenth: 0.1."),
        hd(13),
    ],
    "wedo": [
        S(["Shade 6 small squares: 6 hundredths.", "6 hundreds would be 600: far bigger."], ["Write 0.06 in the O t h chart.", "The 6 is after the point: hundredths."], "“Hundredths, not hundreds.”", [DG(6), PVD("0.06")]),
        hd(36), hd(14), hd(48, "0.48 is 4 tenths and 8 hundredths."),
    ],
    "youdo": [
        hd(24), hd(9), hd(25), hd(35),
        S(["Build 300 with 3 hundred flats. Shade 3 small squares on a hundred square.", "300 is big. 0.03 is tiny."], ["Write 300 and 0.03 in one chart.", "Hundreds are left of the ones. Hundredths are right of the point."],
          "“Hundreds and hundredths are different.”", [PV(300, ["H", "T", "O"]), PVD("0.03")]),
        hd(40, "4 tenths is 40 hundredths: 0.40 = 0.4."),
        S(["Shade 6 columns of a hundred square.", "6 columns = 6 tenths = 0.6. Count the squares: 60 hundredths."], ["Write 0.6 and 0.60 in a chart.", "Both cover the same."], "“6 tenths is 60 hundredths. Both are right.”", [DG(60), PVD("0.60")]),
        S(["Shade 12 squares: 1 column and 2 more.", "Shade 12 squares a different way: 12 squares anywhere."], ["Draw 2 hundred squares. Shade 12 in each, 2 ways.", "Both are 0.12."], "“Any 12 small squares is 0.12.”", [DG(12)]),
    ],
    "exit": [hd(82), hd(36, "0.36 is 3 tenths and 6 hundredths.")],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [9]}, {"k": "multchart", "col": 7, "hit": [9, 7]}],
        [{"k": "pvchart", "digits": 572, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 572, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 572, "split": True}],
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "5/8", "show": "?"}]}],
        [{"k": "clock", "time": "9:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.10"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}, {"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.3"}]}],
        [{"k": "fractionbar", "den": 10, "shaded": 10}, {"k": "decimalgrid", "shaded": 100}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 1.0, "show": "?", "answer": "1"}]}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 3}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.03, "show": "?", "answer": "0.03"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}],
        [{"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.10"}],
        [{"k": "decimalgrid", "shaded": 13}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.13, "show": "?", "answer": "0.13"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.13"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.06"}, {"k": "decimalgrid", "shaded": 6}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.06, "show": "?", "answer": "0.06"}]}],
        [{"k": "decimalgrid", "shaded": 36}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.36, "show": "?", "answer": "0.36"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.14"}, {"k": "decimalgrid", "shaded": 14}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.14, "show": "?", "answer": "0.14"}]}],
        [{"k": "decimalgrid", "shaded": 48}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.48, "show": "?", "answer": "0.48"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.48"}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 24}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.24, "show": "?", "answer": "0.24"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.09"}, {"k": "decimalgrid", "shaded": 9}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.09, "show": "?", "answer": "0.09"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}],
        [{"k": "decimalgrid", "shaded": 35}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.35, "show": "?", "answer": "0.35"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}, {"k": "decimalgrid", "grid": 100, "shaded": 3}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.03, "show": "?", "answer": "0.03"}]}],
        [{"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.40"}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.60"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.60"}],
        [{"k": "decimalgrid", "shaded": 12}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.12, "show": "?", "answer": "0.12"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.12"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.82"}, {"k": "decimalgrid", "shaded": 82}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.82, "show": "?", "answer": "0.82"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "decimalgrid", "shaded": 36}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.36, "show": "?", "answer": "0.36"}]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "base10", "a": 572, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 572, "cols": ["H", "T", "O"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "clock", "time": "9:15"}, {"k": "clock", "time": "9:15"}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 10}, {"k": "fractionbar", "den": 10, "shaded": 10}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 3}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}),
        ({"k": "decimalgrid", "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.10"}),
        ({"k": "decimalgrid", "shaded": 13}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.13"}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 6}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.06"}),
        ({"k": "decimalgrid", "shaded": 36}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}),
        ({"k": "decimalgrid", "shaded": 14}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.14"}),
        ({"k": "decimalgrid", "shaded": 48}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.48"}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 24}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}),
        ({"k": "decimalgrid", "shaded": 9}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.09"}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}),
        ({"k": "decimalgrid", "shaded": 35}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}),
        ({"k": "base10", "a": 300, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}),
        ({"k": "decimalgrid", "shaded": 40}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.40"}),
        ({"k": "decimalgrid", "shaded": 60}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.60"}),
        ({"k": "decimalgrid", "shaded": 12}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.12, "show": "?", "answer": "0.12"}]}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 82}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.82"}),
        ({"k": "decimalgrid", "shaded": 36}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
