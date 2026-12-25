"""G3 · Hundredths on a place value chart. Support block lesson (G3 W12).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 9 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb08.py): an Ones | Tenths |
Hundredths chart with the decimal point on the line between ones and tenths, decimal counters (1 red, 0.1 blue,
0.01 purple), hundred squares, part-whole models and digit cards."""
from lessons import BOX, SBOX, choices, yes_no, coins_svg, _gd
from defs._yb08 import dpv, hgrid, pw, cards, row, col, frame, big, ORANGE
from defs._w09_g3g4 import fbars, R, C1, C2
from defs._g4_fractions_b import xeq

PVC = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
DG = lambda n: {"k": "decimalgrid", "shaded": n}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
SENT = f'<p class="frame">{BOX} ones, {BOX} tenths, {BOX} hundredths</p>'

L = dict(
    id="G3_Hundredths_on_a_place_value_chart", warm_h=30, check_h=48,
    tools=["pvchart", "decimalgrid", "partwhole", "numberline"],
    grade="Grade 3",
    title="Hundredths on a place value chart",
    ican="I can read and write numbers with hundredths on a place value chart.",
    ccss="3.NF.A.1, 4.NF.C.6",
    wrm="WRM Year 4 · Spring Block 4 · Step 9",
    student_intro="In this lesson we will read and write numbers with ones, tenths and hundredths on a place value chart.",
    warm4=[
        dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the number halfway between 400 and 500.<p class="frame">{BOX}</p>', a="450",
             slide="What number is halfway between 400 and 500?", strand="Place value", when="last week"),
        dict(q=f'Circle the <b>greater</b> fraction.<div class="vis">{fbars([R(4, 3, nb=1, lab=(3, 4)), R(8, 3, nb=1, fill=C2, lab=(3, 8))], unit=200, h=40)}</div>',
             a="3/4", slide="Circle the greater fraction: 3/4 or 3/8.", strand="Fractions", when="last month"),
        dict(q=f'Find the total.<div class="vis">{coins_svg([50, 50, 25, 5], grade="Grade 3")}</div><p class="frame">QR {BOX} and {BOX} dh</p>', a="QR 1 and 30 dh",
             slide="Find the total: 50 dh, 50 dh, 25 dh and 5 dh.", strand="Money", when="last term"),
    ],
    prereq=[
        dict(q=f'How many hundredths make 1 tenth?<p class="frame">{BOX}</p>', a="10", slide="How many hundredths make 1 tenth?"),
        dict(q=f'Write 8 tenths as a decimal.<p class="frame">{BOX}</p>', a="0.8", slide="Write 8 tenths as a decimal."),
        dict(q=f'Write 7 hundredths as a decimal.<p class="frame">{BOX}</p>', a="0.07", slide="Write 7 hundredths as a decimal."),
    ],
    intro=dict(
        vocab=[("place value chart", "it shows the value of each digit"), ("hundredth", "1 of 100 equal parts: 0.01"),
               ("placeholder", "a 0 that holds an empty place: 3.03")],
        svg=row(dpv(2, 4, 2, cw=130, r=15), xeq(["2.42"], fs=48), gap=30),
        rule="Read the ones, then the decimal point, then the tenths, then the hundredths. An empty place needs a 0.",
        stem="There are ___ ones, ___ tenths and ___ hundredths. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the number shown on the place value chart.", svg=dpv(3, 2, 5, cw=150, r=17),
             work=frame(f'The number is {BOX}'), a="3 ones, 2 tenths, 5 hundredths. The number is 3.25.",
             notes="Point to each column and say its name. Count: '3 ones, 2 tenths, 5 hundredths.' Write 3, the decimal point, 2, 5. SAY: 'The decimal point separates the ones from the tenths.'"),
        dict(wide=True, prompt="The tenths are empty. Write the number.", svg=dpv(3, 0, 3, cw=150, r=17),
             work=frame(f'The number is {BOX}'), a="3.03",
             notes="ASK: 'How many tenths?' (0.) SAY: 'An empty place needs a 0. It holds the place.' Write 3.03. ASK: 'Is it 3.3?' (No: 3.3 has 3 tenths.)"),
        dict(wide=True, prompt="Dana counts 87 hundredths one by one. Exchange 10 hundredths for 1 tenth.",
             svg=row(hgrid(87, cell=18, c2=ORANGE), dpv(0, 8, 7, cw=140, r=14), gap=40),
             work=frame(f'{BOX} tenths and 7 hundredths') + frame(f'87 hundredths = {BOX}'), a="8 tenths and 7 hundredths = 0.87",
             notes="SAY: 'Stop! 10 hundredths make 1 tenth.' Each full column of the square is 1 tenth: 8 columns. 7 squares left. '87 hundredths is 8 tenths and 7 hundredths: 0.87.'"),
    ],
    wedo=[
        dict(prompt="Rashid says, “3.50 is not the same as 3.5.” Do you agree?", svg=dpv(3, 5, 0, cw=110, r=14),
             work=choices(["Agree", "Disagree"]), a="Disagree. 0 hundredths adds nothing: 3.50 = 3.5.",
             notes="ASK: 'How many hundredths?' (0.) SAY: 'The 0 at the end adds nothing. 3.50 and 3.5 are the same number.' Compare with 3.05: there the 0 holds the tenths."),
        dict(prompt="Draw counters to show 0.24.", svg=dpv(0, 0, 0, mode="blank", cw=110),
             work=frame(f'{BOX} tenths') + frame(f'{BOX} hundredths'), a="2 tenths and 4 hundredths",
             notes="Partners: A draws the tenths (2 blue 0.1 counters), B draws the hundredths (4 purple 0.01 counters). ASK: 'How many ones?' (0.)"),
        dict(prompt="Complete the part-whole model.", svg=pw("0.96", ["0.9", None], r=42), a="0.06",
             notes="ASK: '0.96 is 9 tenths and how many hundredths?' (6: 0.06.) Check: 0.9 + 0.06 = 0.96."),
        dict(prompt="Write 7 tenths as hundredths.", work=frame(f'{BOX} hundredths'), a="70",
             notes="Each tenth is 10 hundredths. Count in 10s: 10, 20 … 70. Show 7 columns of a hundred square: 70 squares."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=dpv(1, 3, 4, cw=110, r=13), work=frame(f'{BOX}'), a="1.34"),
        dict(stars=1, prompt="Write the number.", svg=dpv(0, 5, 6, cw=110, r=13), work=frame(f'{BOX}'), a="0.56"),
        dict(stars=1, prompt="Write the number. Use a 0 for the empty place.", svg=dpv(2, 0, 6, cw=110, r=13), work=frame(f'{BOX}'), a="2.06"),
        dict(stars=2, prompt="Draw counters to show 1.72.", svg=dpv(0, 0, 0, mode="blank", cw=110), a="1 one, 7 tenths, 2 hundredths"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pw("0.47", ["0.07", None], r=42), a="0.4"),
        dict(stars=2, prompt="Write 2 tenths as hundredths.", work=frame(f'{BOX} hundredths'), a="20"),
        dict(stars=3, prompt="Write 26 hundredths as tenths and hundredths.", work=frame(f'{BOX} tenths') + frame(f'{BOX} hundredths'), a="2 tenths and 6 hundredths (or 1 and 16)"),
        dict(stars=3, prompt="Use each card once. Make the greatest number.", svg=col(cards(["0", "3", "6"], w=54, h=68, fs=36), dpv(0, 0, 0, mode="blank", cw=100), gap=12),
             work=frame(f'{BOX}'), a="6.30"),
    ],
    exit=[
        dict(wide=True, prompt="Write the number.", svg=dpv(3, 0, 8, cw=120, r=14), work=frame(f'{BOX}'), a="3.08"),
        dict(wide=True, prompt="Write 7 tenths and 4 hundredths as hundredths.", work=frame(f'{BOX} hundredths'), a="74"),
    ],
)

# ---------- Guide D (Y4 Spr B4 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 9 · Hundredths on a place value chart"
L["guide_url"] = "https://drive.google.com/file/d/1DUN0fnnzzSoqJVETx9yPWVjrnrjYAzOv/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We read and write numbers with ones, tenths and hundredths on a place value chart: “There are ___ ones, ___ tenths and ___ hundredths. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> an empty place needs a 0 (3.03, not 3.3). A 0 at the end adds nothing (3.50 = 3.5). 10 hundredths = 1 tenth.</div>
<h4>Key model</h4><p>Ones | Tenths | Hundredths chart with the decimal point on the line, and decimal counters.</p>
<h4>Avoid</h4><p>“Move the decimal point”. Reading 0.35 as “35”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, place value, fractions, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 tenth = 10 hundredths.</li><li>8 tenths = 0.8.</li><li>7 hundredths = 0.07.</li></ul>
<div class="dnm"><b>Gate:</b> if tenths and hundredths as decimals are not secure, go back to the hundred square (Hundredths as decimals) before the chart.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>place value chart</b> = it shows the value of each digit</li><li><b>hundredth</b> = 1 of 100 equal parts: 0.01</li><li><b>placeholder</b> = a 0 that holds an empty place</li></ul>
<h4>Teacher words</h4><ul><li>“Which column? What is it worth?”</li><li>“There are ___ ones, ___ tenths and ___ hundredths.”</li><li>“An empty place needs a 0.”</li></ul>
<h4>Routine</h4><p>Name each column, count the counters, say the stem, write the number, check the 0s.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3.25: count each column, write it.</li><li>3.03: an empty tenths place needs a 0.</li><li>87 hundredths: exchange 10 hundredths for 1 tenth: 0.87.</li></ol>
<h4>Watch for</h4><ul><li><b>Reading 0.35 as “35”:</b> “Which column? 3 tenths and 5 hundredths.”</li><li><b>2.5 for 2.05:</b> “0 tenths: we still write the 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the column, partner B says how many; swap.</p>
<h4>Watch for</h4><ul><li><b>Rashid (3.50 ≠ 3.5):</b> “0 hundredths adds nothing.”</li><li><b>7 tenths = 7 hundredths:</b> “Each tenth is 10 hundredths.”</li></ul>
<h4>If stuck</h4><p>Ones and tenths only first, then add hundredths.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Decimal counters and a blank chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read and write numbers from the chart, the placeholder 0. Leave the ★★★ problems until reading the chart is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3.08. Shows: reads a placeholder 0.</li><li>74 hundredths. Shows: tenths and hundredths are equivalent.</li></ul>
<h4>Show call</h4><p>Show a chart with 2 ones, 0 tenths and 5 hundredths. “What number is this? Why do we need the 0?” (2.05.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ ones, ___ tenths and ___ hundredths. The number is ___.”</p><h4>Support</h4><p>Decimal counters (1, 0.1, 0.01) and a blank place value chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a multiplication chart, a number line, fraction strips and play coins.")
L["learn_guide"] = _gd(intro="In this lesson we will read and write numbers with ones, tenths and hundredths on a place value chart.",
    point="Each place is worth 10 times less than the place to its left: 1, 0.1, 0.01. The chart shows how many of each, so it shows the number.",
    ell="Pre-teach 3 words: place value chart, hundredth, placeholder. Point to each column and chorus its name.",
    student="“There are ___ ones, ___ tenths and ___ hundredths. The number is ___.” Rehearse: choral, partner, alone.",
    tier2="Put real decimal counters on a paper chart. Say the column name as each counter goes down.")
for p, gg in zip(L["prereq"], [
    _gd(intro="In this problem we write 1 tenth as hundredths.",
        steps=["1 tenth is 1 column of the hundred square.", "1 column has 10 small squares.", "Write 10."],
        tools=[DG(10)], point="1 tenth = 10 hundredths.", say="“How many hundredths make 1 tenth?”",
        ell="Chorus: “1 tenth = 10 hundredths.”", tier2="Count the squares in 1 column.",
        watch="Writing 100. Response: “Only 1 column. Count it.”"),
    _gd(intro="In this problem we write 8 tenths as a decimal.",
        steps=["Write 0 ones and the decimal point.", "Write 8 in the tenths.", "0.8."],
        tools=[PVC("0.8")], point="Tenths are the first place after the point.", say="“Where do the tenths go?”",
        ell="Frame: “8 tenths is 0.8.”", tier2="Show 8 blue 0.1 counters.",
        watch="Writing 0.08. Response: “That is hundredths. Tenths come first.”",
        stuck="Gate: if this is not secure, go back to the hundred square."),
    _gd(intro="In this problem we write 7 hundredths as a decimal.",
        steps=["Write 0 ones and the decimal point.", "0 tenths: write 0.", "Write 7 in the hundredths: 0.07."],
        tools=[PVC("0.07"), DG(7)], point="Hundredths are the second place after the point.", say="“How many tenths? How many hundredths?”",
        ell="Chorus: “7 hundredths is 0.07.”", tier2="Show 7 purple 0.01 counters.",
        watch="Writing 0.7. Response: “0.7 is 7 tenths.”"),
]): p["guide"] = gg
for p, gg in zip(L["ido"], [
    _gd(intro="In this problem we read 3 ones, 2 tenths and 5 hundredths.",
        steps=["Count the ones: 3.", "Count the tenths: 2.", "Count the hundredths: 5.", "Write 3.25."],
        tools=[PVC("3.25")],
        point="Each column tells how many of that value. The digits sit in the same order as the columns.", say="“Which column? How many?”",
        student="“There are 3 ones, 2 tenths and 5 hundredths. The number is 3.25.”",
        ell="Point and chorus each column name.", tier2="Cover all but one column at a time.",
        watch="Writing 325. Response: “Where is the decimal point? After the ones.”"),
    _gd(intro="In this problem the tenths place is empty.",
        steps=["Count the ones: 3.", "Count the tenths: 0.", "Count the hundredths: 3.", "Write 3.03: the 0 holds the tenths."],
        tools=[PVC("3.03")],
        point="A placeholder 0 keeps each digit in its place. Without it, 3 hundredths would become 3 tenths.", say="“An empty place needs a 0.”",
        student="“There are 0 tenths, so I write a 0.”",
        ell="Frame: “There are 0 ___, so I write a 0.”", tier2="Point to the empty column and say “zero tenths”.",
        watch="Writing 3.3. Response: “3.3 has 3 tenths. Count the tenths.”"),
    _gd(intro="In this problem we exchange hundredths for tenths.",
        steps=["10 hundredths make 1 tenth.", "87 hundredths: 8 full columns, 8 tenths.", "7 hundredths are left.", "Write 0.87."],
        tools=[DG(87), PVC("0.87")],
        point="Exchanging 10 hundredths for 1 tenth makes counting fast: 87 hundredths is 8 tenths and 7 hundredths.", say="“Stop! Exchange 10 hundredths for 1 tenth.”",
        student="“87 hundredths is 8 tenths and 7 hundredths.”",
        ell="Gesture: swap. Frame: “___ hundredths is ___ tenths and ___ hundredths.”", tier2="Group the hundredth counters in tens.",
        watch="Counting one by one and losing count. Response: “Count the full columns.”"),
]): p["guide"] = gg
for p, gg in zip(L["wedo"], [
    _gd(intro="In this problem we check Rashid. Rashid says 3.50 is not 3.5.",
        steps=["Count: 3 ones, 5 tenths, 0 hundredths.", "0 hundredths adds nothing.", "3.50 = 3.5.", "Circle Disagree."],
        tools=[PVC("3.50"), PVC("3.5")],
        point="A 0 at the end adds no value; a 0 between digits holds a place.", say="“What does the 0 add?”", student="“I disagree. 3.50 = 3.5.”",
        ell="Thumbs up or down first. Frame: “I disagree because ___.”", tier2="Build both with counters: same counters.",
        watch="Agreeing with Rashid. Response: “Build both. Are the counters the same?”"),
    _gd(intro="In this problem we draw counters for 0.24.",
        steps=["0 ones: leave the ones empty.", "Draw 2 tenths counters.", "Draw 4 hundredths counters.", "Write 2 and 4."],
        tools=[PVC("0.24")],
        point="Each digit tells how many counters go in its column.", say="“How many tenths? How many hundredths?”", student="“2 tenths and 4 hundredths.”",
        ell="Partners say the stem together.", tier2="Use real counters first, then draw.",
        watch="Drawing 24 hundredths. Response: “The 2 is in the tenths.”"),
    _gd(intro="In this problem we break apart 0.96.",
        steps=["0.96 is 9 tenths and 6 hundredths.", "One part is 0.9.", "The other part is 0.06."],
        tools=[PW("0.96", ["0.9", "?"]), PVC("0.96")],
        point="A decimal breaks apart into tenths and hundredths, like whole numbers into tens and ones.", say="“0.9 and what make 0.96?”", student="“0.96 = 0.9 + 0.06.”",
        ell="Frame: “0.96 is 0.9 and ___.”", tier2="Build 0.96 with counters and split the colors.",
        watch="Writing 0.6. Response: “6 hundredths is 0.06.”"),
    _gd(intro="In this problem we write 7 tenths as hundredths.",
        steps=["1 tenth = 10 hundredths.", "Count in 10s 7 times.", "7 tenths = 70 hundredths."],
        tools=[DG(70), PVC("0.70")],
        point="Each tenth is 10 hundredths, so 7 tenths is 70 hundredths.", say="“How many hundredths in 1 tenth? In 7?”", student="“7 tenths = 70 hundredths.”",
        ell="Count in 10s together with fingers.", tier2="Shade 7 columns on a hundred square.",
        watch="Writing 7. Response: “Each tenth is 10 hundredths.”"),
]): p["guide"] = gg
for p, gg in zip(L["youdo"], [
    _gd(intro="In this problem we write the number on the chart.",
        steps=["Count the ones: 1.", "Count the tenths: 3.", "Count the hundredths: 4.", "Write 1.34."],
        tools=[PVC("1.34")], point="Read each column in order.",
        tell="“Put the decimal point after the ones.”", ell="Frame: “There is 1 one, ___ tenths and ___ hundredths.”",
        tier2="Count the counters column by column.", watch="Writing 134. Response: “Where is the decimal point?”"),
    _gd(intro="In this problem we write a number with 0 ones.",
        steps=["0 ones: write 0.", "Write the decimal point.", "5 tenths, 6 hundredths: 0.56."],
        tools=[PVC("0.56")], point="0 ones still gets a 0 before the point.",
        tell="“No ones? Write 0 first.”", ell="Frame: “There are 0 ones.”",
        tier2="Point to the empty ones column.", watch="Writing 56. Response: “Which columns are they in?”"),
    _gd(intro="In this problem the tenths place is empty.",
        steps=["Count the ones: 2.", "0 tenths: write 0.", "Count the hundredths: 6.", "Write 2.06."],
        tools=[PVC("2.06")], point="The placeholder 0 holds the tenths place.",
        tell="“Look out: the tenths are empty.”", ell="Frame: “There are 0 tenths, so I write a 0.”",
        tier2="Say each column name aloud.", watch="Writing 2.6. Response: “2.6 has 6 tenths.”"),
    _gd(intro="In this problem we draw counters for 1.72.",
        steps=["Draw 1 one counter.", "Draw 7 tenths counters.", "Draw 2 hundredths counters."],
        tools=[PVC("1.72")], point="★★ Each digit tells how many counters in its column.",
        tell="“Read each digit. Which column does it go in?”", ell="Frame: “There is 1 one, 7 tenths and 2 hundredths.”",
        tier2="Use real counters first.", watch="Drawing 72 hundredths. Response: “The 7 is in the tenths.”"),
    _gd(intro="In this problem we break apart 0.47.",
        steps=["0.47 is 4 tenths and 7 hundredths.", "One part is 0.07.", "The other part is 0.4."],
        tools=[PW("0.47", ["0.07", "?"]), PVC("0.47")], point="★★ Break apart into tenths and hundredths.",
        tell="“The given part is the hundredths. Find the tenths.”", ell="Frame: “0.47 is 0.07 and ___.”",
        tier2="Build 0.47 with counters.", watch="Writing 0.04. Response: “4 tenths is 0.4.”"),
    _gd(intro="In this problem we write 2 tenths as hundredths.",
        steps=["1 tenth = 10 hundredths.", "2 tenths = 10 + 10.", "Write 20."],
        tools=[DG(20)], point="★★ Exchange tenths for hundredths.",
        tell="“Each tenth is 10 hundredths.”", ell="Frame: “2 tenths = ___ hundredths.”",
        tier2="Shade 2 columns and count the squares.", watch="Writing 2. Response: “How many hundredths in each tenth?”"),
    _gd(intro="In this problem we split 26 hundredths into tenths and hundredths.",
        steps=["10 hundredths = 1 tenth.", "26 = 20 + 6.", "20 hundredths = 2 tenths.", "2 tenths and 6 hundredths."],
        tools=[DG(26), PVC("0.26")], point="★★★ Make tenths from groups of 10 hundredths.", student="“26 hundredths is 2 tenths and 6 hundredths.”",
        tell="“Make as many tenths as you can.”", ell="Frame: “___ tenths and ___ hundredths.”",
        tier2="Shade 26 squares: count full columns.", watch="Writing 26 tenths. Response: “Tenths are groups of 10.”",
        reveals="Exchanges hundredths for tenths. 1 tenth and 16 hundredths is also correct."),
    _gd(intro="In this problem we make the greatest number with 0, 3 and 6.",
        steps=["Put the greatest digit in the ones: 6.", "Next greatest in the tenths: 3.", "0 in the hundredths.", "6.30."],
        tools=[PVC("6.30")], point="★★★ The ones place is worth the most.", student="“6 ones is the most, so 6 goes in the ones.”",
        tell="“Which place is worth the most?”", ell="Frame: “The greatest number is ___ because ___.”",
        tier2="Try two numbers and compare.", watch="Writing 0.63. Response: “Which is more: 6 ones or 6 hundredths?”",
        reveals="Uses place value to compare."),
]): p["guide"] = gg
for p, gg in zip(L["exit"], [
    _gd(intro="In this problem we write the number on the chart.",
        steps=["Count the ones: 3.", "0 tenths: write 0.", "Count the hundredths: 8.", "Write 3.08."],
        tools=[PVC("3.08")], point="Read a chart with a placeholder 0.", ell="Read the prompt aloud once.",
        tier2="Counters allowed; no adult prompting.", watch="Writing 3.8. Note who drops the 0.",
        reveals="Reads with a placeholder 0."),
    _gd(intro="In this problem we write tenths and hundredths as hundredths.",
        steps=["7 tenths = 70 hundredths.", "70 + 4 = 74.", "Write 74."],
        tools=[DG(74), PVC("0.74")], point="Tenths and hundredths are equivalent.", ell="Read the prompt aloud once.",
        tier2="Hundred square allowed; no adult prompting.", watch="Writing 11 (7 + 4). Note who.",
        reveals="Exchanges tenths for hundredths."),
]): p["guide"] = gg

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, NL, FB, MON, PVD, DG, PW  # noqa: E402


def rdpv(x, extra=None):
    """support card: read a number with ones, tenths and hundredths from a place value chart."""
    w, _, f = x.partition(".")
    f = (f + "00")[:2]
    o, t, h = int(w), int(f[0]), int(f[1])
    return S([f"Put counters in an O t h chart: {o} one{'s' if o != 1 else ''}, {t} tenth{'s' if t != 1 else ''}, {h} hundredth{'s' if h != 1 else ''}.", "Count each column. Write the count under it.", f"Write the point after the ones: {x}."],
             ["Draw the O t h chart with dots.", "An empty column gets a 0."], "“Ones, point, tenths, hundredths.”", [PVD(x)], extra)


done(L, warm=[
    wmul(7, 8),
    W("In this box we find the number halfway between 400 and 500.", ["The gap is 100.", "Half of 100 is 50.", "400 + 50 = 450."],
      "Halfway splits the gap into 2 equal parts.", "Frame: “Halfway between 400 and 500 is ___.”", "Fold a 400 to 500 paper number line in half.",
      "Writing 405 or 900. Response: “What is half of the gap?”", [NL(400, 500, 10, labels="ends", marks=[450])],
      S(["Make a paper line from 400 to 500. Fold it in half.", "The fold is at 450."], ["Draw the line in 10 jumps of 10.", "The middle mark is 450."], "“Half of 100 is 50.”", [NL(400, 500, 10, labels="ends", marks=[450])])),
    W("In this box we find the greater fraction: 3 quarters or 3 eighths.", ["Both have 3 parts.", "Quarters are bigger parts than eighths.", "3 quarters is greater."],
      "Same numerator: fewer parts in the whole means bigger parts.", "Frame: “3 quarters is greater than 3 eighths.”", "Fold 2 strips: quarters and eighths. Shade 3 of each.",
      "Circling 3 eighths because 8 is bigger. Response: “More parts means smaller parts.”", [FB(4, 3), FB(8, 3)],
      S(["Fold one strip into 4 and one into 8. Shade 3 of each.", "Lay them side by side."], ["Draw 2 bars the same length: 4 parts and 8 parts.", "Shade 3 of each. Which is longer?"], "“Quarters are bigger than eighths.”", [FB(4, 3), FB(8, 3)])),
    W("In this box we find the total of 50 dh, 50 dh, 25 dh and 5 dh.", ["50 + 50 = 100 dh: QR 1.", "Count on: 125, 130.", "QR 1 and 30 dh."],
      "100 dh make QR 1.", "Frame: “QR ___ and ___ dh.”", "Give play coins: 2 of 50 dh, 25 dh and 5 dh.",
      "Writing 130 dh only. Response: “100 dh is QR 1. What is left?”", [MON([], [50, 50, 25, 5])],
      S(["Lay the coins biggest first.", "Count on: 50, 100, 125, 130. Swap 100 dh for a QR 1 note."], ["Draw the coins. Ring the 2 coins of 50 dh: QR 1.", "30 dh are left."], "“100 dirhams make 1 riyal.”", [MON([], [50, 50, 25, 5])])),
], sup={
    "prereq": [
        S(["Shade 1 column of a hundred square.", "Count its small squares: 10."], ["Draw a tenth strip next to 10 small squares.", "Same size."], "“10 hundredths make 1 tenth.”", [DG(10)]),
        rdpv("0.8"), rdpv("0.07"),
    ],
    "ido": [
        rdpv("3.25"), rdpv("3.03", "0 tenths: write a 0 to hold the place."),
        S(["Count 87 hundredth counters.", "Exchange each 10 hundredths for 1 tenth: 8 tenths and 7 hundredths are left.", "0.87."], ["Shade 87 squares: 8 columns and 7 more.", "Write 0, 8, 7 in the chart."],
          "“10 hundredths make 1 tenth.”", [DG(87), PVD("0.87")]),
    ],
    "wedo": [
        S(["Build 3.50 and 3.5 with counters.", "Both have 3 ones and 5 tenths. 3.50 has 0 hundredths."], ["Write both in the chart.", "The 0 at the end adds nothing."], "“0 hundredths adds nothing: 3.50 = 3.5.”", [PVD("3.50"), PVD("3.5")]),
        rdpv("0.24"),
        S(["Build 0.96: 9 tenths, 6 hundredths.", "Take away the 0.9. 6 hundredths are left: 0.06."], ["Draw the part-whole model: 0.96 = 0.9 + ?.", "Cross out 9 tenths in the chart."], "“The whole is both parts.”", [PW("0.96", ["0.9", "?"]), PVD("0.96")]),
        S(["Shade 7 columns of a hundred square.", "Count the small squares: 70."], ["Each column is 10 hundredths.", "7 × 10 = 70."], "“1 tenth is 10 hundredths.”", [DG(70)]),
    ],
    "youdo": [
        rdpv("1.34"), rdpv("0.56"), rdpv("2.06", "0 tenths: write a 0 to hold the place."), rdpv("1.72"),
        S(["Build 0.47: 4 tenths, 7 hundredths.", "Take away the 0.07. 4 tenths are left: 0.4."], ["Draw the part-whole model: 0.47 = 0.07 + ?.", "Cross out the 7 hundredths."], "“The whole is both parts.”", [PW("0.47", ["0.07", "?"]), PVD("0.47")]),
        S(["Shade 2 columns of a hundred square.", "Count the small squares: 20."], ["Each column is 10 hundredths.", "2 × 10 = 20."], "“1 tenth is 10 hundredths.”", [DG(20)]),
        S(["Count 26 hundredth counters.", "Exchange 20 of them for 2 tenths: 2 tenths and 6 hundredths. Or exchange 10: 1 tenth and 16 hundredths."], ["Shade 26 squares: 2 columns and 6.", "Ring 1 column only: 1 tenth and 16 hundredths."],
          "“There is more than one way.”", [DG(26), PVD("0.26")]),
        S(["Lay the digit cards. Put the biggest digit in the ones.", "Then the next biggest in the tenths, the smallest in the hundredths."], ["Draw the O t h chart.", "Biggest place gets the biggest digit."],
          "“Biggest digit in the biggest place.”", [PVD("6.30")]),
    ],
    "exit": [
        rdpv("3.08", "0 tenths: write a 0 to hold the place."),
        S(["Shade 7 columns and 4 more squares.", "Count all the small squares: 74."], ["7 tenths is 70 hundredths. 4 more: 74.", "Write 74 hundredths."], "“1 tenth is 10 hundredths.”", [DG(74), PVD("0.74")]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "col": 8, "hit": [7, 8]}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [450]}, {"k": "zoomline", "n": 450, "from": 400, "to": 500, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 450}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"4": 3, "8": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?"}]}],
        [{"k": "coins", "bills": [], "coins": [50, 50, 25, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 130, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 125, "+25"], [125, 130, "+5"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.10"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.8"}, {"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.8, "show": "?", "answer": "0.8"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}, {"k": "decimalgrid", "shaded": 7}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.07, "show": "?", "answer": "0.07"}]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.25"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.25, "show": "?", "answer": "3.25"}]}, {"k": "zoomline", "n": 3.25, "from": 3, "to": 4, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.03"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.03, "show": "?", "answer": "3.03"}]}, {"k": "zoomline", "n": 3.03, "from": 3, "to": 4, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 87}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.87, "show": "?", "answer": "0.87"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.87"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.50"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.5, "show": "?", "answer": "3.50"}]}, {"k": "zoomline", "n": 3.5, "from": 3, "to": 4, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}, {"k": "decimalgrid", "grid": 100, "shaded": 24}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.24, "show": "?", "answer": "0.24"}]}],
        [{"k": "partwhole", "whole": "0.96", "parts": ["0.9", "?"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.96"}, {"k": "decimalgrid", "grid": 100, "shaded": 96}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.70"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.70"}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.34"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.34, "show": "?", "answer": "1.34"}]}, {"k": "zoomline", "n": 1.34, "from": 1, "to": 2, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "decimalgrid", "grid": 100, "shaded": 56}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.56, "show": "?", "answer": "0.56"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.06"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.06, "show": "?", "answer": "2.06"}]}, {"k": "zoomline", "n": 2.06, "from": 2, "to": 3, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.72"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.72, "show": "?", "answer": "1.72"}]}, {"k": "zoomline", "n": 1.72, "from": 1, "to": 2, "levels": 2}],
        [{"k": "partwhole", "whole": "0.47", "parts": ["0.07", "?"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.47"}, {"k": "decimalgrid", "grid": 100, "shaded": 47}],
        [{"k": "decimalgrid", "shaded": 20}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.2, "show": "?", "answer": "0.20"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.20"}],
        [{"k": "decimalgrid", "shaded": 26}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.26, "show": "?", "answer": "0.26"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.26"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.30"}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.3, "show": "?", "answer": "6.30"}]}, {"k": "zoomline", "n": 6.3, "from": 6, "to": 7, "levels": 2}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.08"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.08, "show": "?", "answer": "3.08"}]}, {"k": "zoomline", "n": 3.08, "from": 3, "to": 4, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 74}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.74, "show": "?", "answer": "0.74"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.74"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [450]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [450]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "coins", "bills": [], "coins": [50, 50, 25, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 130, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 125, "+25"], [125, 130, "+5"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.8"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.8"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.25"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.25"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.03"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.03"}),
        ({"k": "decimalgrid", "shaded": 87}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.87"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.50"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.50"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}),
        ({"k": "partwhole", "whole": "0.96", "parts": ["0.9", "?"]}, {"k": "partwhole", "whole": "0.96", "parts": ["0.9", "?"]}),
        ({"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.70"}]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.34"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.34"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.06"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.06"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.72"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.72"}),
        ({"k": "partwhole", "whole": "0.47", "parts": ["0.07", "?"]}, {"k": "partwhole", "whole": "0.47", "parts": ["0.07", "?"]}),
        ({"k": "decimalgrid", "shaded": 20}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.2, "show": "?", "answer": "0.20"}]}),
        ({"k": "decimalgrid", "shaded": 26}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.26, "show": "?", "answer": "0.26"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.30"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.30"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.08"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.08"}),
        ({"k": "decimalgrid", "shaded": 74}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.74, "show": "?", "answer": "0.74"}]}),
    ],
})
