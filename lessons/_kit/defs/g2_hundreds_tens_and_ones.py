"""G2 · Hundreds, tens and ones (support block).
Sources: WRM Y3 Autumn Block 1 Step 8 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: place value counters
(100 green, 10 yellow, 1 red, each labeled with its value) in a Hundreds, Tens, Ones chart or loose, base 10, an empty
chart to draw in, and speech bubbles."""
import svg
from lessons import yes_no, _gd, coins_svg
from defs._cc_b2 import measure
from defs._yb03 import eq, eqs, calc, picks, W, pv3 as _pv3, counters_loose, _w, shown


def pv3(*a, **k):
    s = _pv3(*a, **k)
    return s if k.get('blank') else shown(s)



def poly(n, r=46):
    """a regular polygon with n sides (plain outline)."""
    import math
    pts = " ".join(f"{60 + r * math.sin(2 * math.pi * k / n):.1f},{58 - r * math.cos(2 * math.pi * k / n):.1f}" for k in range(n))
    return svg._svg(120, 112, f'<polygon points="{pts}" fill="#eaf3fb" stroke="#222" stroke-width="4"/>')


L = dict(
    id="G2_Hundreds_tens_and_ones", warm_h=30, check_h=48,
    tools=["pvchart", "flat", "rod", "cube", "partwhole"],
    grade="Grade 2",
    title="Hundreds, tens and ones",
    ican="I can read and make a 3-digit number in a place value chart.",
    ccss="2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 8",
    warm_domains=["Length", "Shapes", "Money", "Word problems"],
    prereq=[
        dict(q=calc("200 + 50"), a="250", slide="200 + 50 = ___", calc=True),
        dict(q="What is the value of the 8 in 384?" + eq("{B}"), a="80", slide="What is the 8 in 384 worth? ___"),
        dict(q="How many hundreds are in 500?" + eq("{B}"), a="5", slide="How many hundreds are in 500? ___"),
    ],
    intro=dict(
        vocab=[("place value chart", "Hundreds, Tens, Ones columns"), ("digit", "one symbol: 0 to 9"), ("value", "what a digit is worth")],
        svg=pv3(2, 4, 7),
        rule="The column tells the value. 2 hundreds, 4 tens and 7 ones: 200 + 40 + 7 = 247.",
        stem="___ is made of ___ hundreds, ___ tens and ___ ones.",
    ),
    ido=[
        dict(wide=True, prompt="What number is shown?", svg=pv3(3, 5, 8),
             work=eqs("{B} hundreds {B} tens {B} ones", "{B} + {B} + {B} = {B}"), a="3 hundreds 5 tens 8 ones. 300 + 50 + 8 = 358",
             notes="DO: Point to each column. SAY: 'Hundreds column: 3 hundreds, 300. Tens column: 5 tens, 50. Ones: 8.' Write 300 + 50 + 8 = 358. SAY: '358 is made of 3 hundreds, 5 tens and 8 ones.'"),
        dict(wide=True, prompt="The counters are not in a chart. What number is shown?", svg=counters_loose("hhtttooo", r=24, cols=8, seed=3),
             work=eq("{B} + {B} + {B} = {B}"), a="200 + 30 + 3 = 233",
             notes="THINK ALOUD: 'There is no chart. The number on each counter tells me its value.' Sort: 2 hundreds, 3 tens, 3 ones. Write 200 + 30 + 3 = 233."),
    ],
    wedo=[
        dict(wide=True, prompt="Draw counters to show 423.", svg=pv3(0, 0, 0, blank=True, cw=190), work="",
             a="4 hundreds, 2 tens, 3 ones",
             notes="ASK: 'How many hundreds in 423?' (4.) Draw 4 circles marked 100 in the Hundreds column. Then 2 tens, then 3 ones. Partners check: 'Does it show 423?'"),
        dict(prompt="What number is shown?", svg=pv3(3, 0, 5), work=eq("{B}"), a="305",
             notes="ASK: 'How many tens?' (none.) SAY: 'The tens column is empty, so we write 0 tens: 305.'"),
        dict(multistep=False, prompt="Sara has 7 place value counters. 4 counters are hundreds. The other counters are tens or ones. Write a number Sara can make.",
             svg=counters_loose("hhhh", r=22, cols=4), work=eq("{B}"), a="430, 421, 412 or 403",
             notes="SAY: '4 hundreds is 400. There are 3 more counters.' Try 3 tens: 430. Try 2 tens and 1 one: 421. ASK: 'Is there another way?'"),
        dict(prompt="Huda has 3 tens, 8 ones and 4 hundreds. What is Huda’s number?",
             svg=svg.speech("Huda", "3 tens, 8 ones, 4 hundreds", 300), work=eq("{B}"), a="438",
             notes="SAY: 'The parts are in a different order. Put them in a chart: hundreds first.' 4 hundreds, 3 tens, 8 ones: 438."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pv3(2, 6, 8), work=eq("{B}"), a="268"),
        dict(stars=1, prompt="What number is shown?", svg=counters_loose("hhhtttttttoooo", r=20, cols=7, seed=5), work=eq("{B}"), a="374"),
        dict(stars=1, wide=True, prompt="Draw counters to show 476.", svg=pv3(0, 0, 0, blank=True, cw=190), work="", a="4 hundreds, 7 tens, 6 ones"),
        dict(stars=2, prompt="Complete.", work=eqs("832 has {B} tens.", "457 has {B} hundreds."), a="3 · 4"),
        dict(stars=2, prompt="Complete.", work=eqs("209 has {B} tens.", "73 has {B} hundreds."), a="0 · 0"),
        dict(stars=2, wide=True, prompt="Hamad says: “My number is 51.” Is Hamad right? Circle Yes or No.",
             svg=svg.side_by_side(pv3(0, 5, 1, kinds=("h", "h", "o")), svg.speech("Hamad", "My number is 51.", 200), gap=20),
             work=yes_no() + eq("The number is {B}."), a="No. The 100 counters are in the tens column. The number is 501"),
        dict(stars=3, multistep=True, prompt="Omar has 4 hundreds, 21 tens and 14 ones. What is Omar’s number?",
             work="", a="624 (400 + 210 + 14)"),
        dict(stars=3, multistep=False, prompt="Mo has 6 place value counters. 3 counters are hundreds. The other counters are tens or ones. Write 2 numbers Mo can make.",
             svg=counters_loose("hhh", r=22, cols=3), work=eqs("{B}", "{B}"), a="Any 2 of 330, 321, 312, 303"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=pv3(5, 2, 8),
             work=eqs("{B} hundreds {B} tens {B} ones", "The number is {B}."), a="5 hundreds 2 tens 8 ones. The number is 528"),
        dict(wide=True, prompt="Nouf says: “2 tens, 6 ones and 3 hundreds is 263.” Is Nouf right? Circle Yes or No.",
             svg=svg.speech("Nouf", "2 tens, 6 ones and 3 hundreds is 263.", 380), work=yes_no() + eq("The number is {B}."), a="No. The number is 326"),
    ],
)

L["warm4"] = [
    W(f'How long is the crayon?<div class="vis">{measure("crayon", 6, "cm", n=8, word=False)}</div>' + eq("{B} cm"), "6 cm", "How long is the crayon? ___ cm", "Length", "earlier grade"),
    W(f'Count the sides.<div class="vis">{poly(5)}</div>' + eq("{B} sides"), "5 sides", "Count the sides of the shape. ___ sides", "Shapes", "last term"),
    W(f'Count the money.<div class="vis">{coins_svg([25, 10, 10, 1, 1], grade="Grade 2")}</div>' + eq("{B} dirhams"), "47 dirhams",
      "Count the money: 25 dh, 10 dh, 10 dh, 1 dh, 1 dh. ___ dirhams", "Money", "last month"),
    W(f'Ali has 38 cards. Ali gets 24 more cards. How many cards does Ali have now?<div class="vis">{svg.bar_model([38, 24], whole="?", unit=5)}</div>' + eq("{B} cards"),
      "62 cards (38 + 24 = 62)", "Ali has 38 cards. Ali gets 24 more. How many cards now?", "Word problems", "last week"),
]
L["student_intro"] = "In this lesson we will read and make 3-digit numbers in a place value chart."

# ---------- Guide D (Y3 Aut B1 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 8 · Hundreds, tens and ones"
L["guide_url"] = "https://drive.google.com/file/d/1fzz0WO-ZdHz3WZ54autDR7EkD7KGv-fg/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The column (or the label on a counter) tells the value of each part: “___ is made of ___ hundreds, ___ tens and ___ ones.”</p>
<div class="dnm"><b>Do not miss:</b> place value counters are all the same size; the value is on the counter or in the column. The order we say the parts does not change the number.</div>
<h4>Key model</h4><p>Place value counters in a Hundreds, Tens, Ones chart, linked to base 10.</p>
<h4>Avoid</h4><p>“A bigger counter is worth more.” Writing the parts in the order they are said (263 for 2 tens, 6 ones, 3 hundreds).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: length, shapes, money, word problems.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>200 + 50 = 250.</li><li>The 8 in 384 is worth 80.</li><li>500 is 5 hundreds.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot partition a 3-digit number into hundreds, tens and ones with base 10, run the instructional assistant pre-teach first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>place value chart</b> = Hundreds, Tens, Ones columns</li><li><b>digit</b> = one symbol: 0 to 9</li><li><b>value</b> = what a digit is worth</li></ul>
<h4>Teacher words</h4><ul><li>“Which column shows hundreds?”</li><li>“What is this counter worth? How do you know?”</li><li>“What is the same about base 10 and the counters? What is different?”</li></ul>
<h4>Routine</h4><p>Point to the column, say the parts, write the number. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read counters in a chart column by column.</li><li>Write the parts as an addition.</li><li>Read loose counters by their labels.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger counter = more:</b> “All counters are the same size. Read the label.”</li><li><b>Counting counters (8):</b> “What is each counter worth?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws counters, partner B reads the number; swap.</p>
<h4>Watch for</h4><ul><li><b>35 for 305:</b> “Is the tens column empty? Write 0.”</li><li><b>Huda’s parts in order said (384):</b> “Hundreds first.”</li></ul>
<h4>If stuck</h4><p>Build it with base 10 beside the counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read the chart, read loose counters, draw a number, Hamad's chart. Leave Omar’s number and Mo's counters until the chart is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>528 is 5 hundreds, 2 tens, 8 ones. Shows: reads each column.</li><li>Nouf: No, 326. Shows: the order of the parts does not change the value.</li></ul>
<h4>Show call</h4><p>Show 2 hundreds and 6 ones, no tens. “What number is it? Why is there a 0?” (206.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is made of ___ hundreds, ___ tens and ___ ones.” “This counter is worth ___.”</p><h4>Support</h4><p>Place value counters, a chart and base 10 on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a ruler, shape cards, play dirham coins (1, 5, 10, 25, 50 dh) and a bar model card on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: place value chart, digit, value.",
    point="A counter's value comes from its label or its column, not its size: a 100 counter stands for a flat of 10 tens.",
    ell="Pre-teach 3 words only. Point to each column and say its name. Students repeat.",
    student="“___ is made of ___ hundreds, ___ tens and ___ ones.” Rehearse: choral, partner, on your own.",
    tier2="Model first: put a flat beside a 100 counter, a rod beside a 10 counter. Same value, different look.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 200 and 50.", steps=["200 is 2 hundreds.", "50 is 5 tens.", "Write 250."],
        tools=[{"k": "pvchart", "digits": 250}], point="Hundreds and tens join to make one number.",
        say="“2 hundreds and 5 tens. What number?”", ell="Frame: “200 and 50 make ___.”", tier2="Build it with base 10.",
        watch="Writing 2050. Response: “Say it: 2 hundreds, 5 tens. How many digits?”", stuck="Gate: if partitioning is not secure, run the instructional assistant pre-teach."),
    _gd(intro="In this problem we find the value of the 8 in 384.", steps=["384: the 8 is in the tens place.", "8 tens is 80.", "Write 80."],
        tools=[{"k": "pvchart", "digits": 384}], point="The tens digit 8 is worth 80.", say="“What is the 8 worth?”",
        ell="Frame: “The 8 is worth ___.”", tier2="Use a place value chart.", watch="Writing 8. Response: “8 tens. What is that worth?”"),
    _gd(intro="In this problem we find the hundreds in 500.", steps=["500 is 5 flats.", "Write 5."],
        tools=[{"k": "pvchart", "digits": 500}], point="500 is 5 hundreds.", say="“How many hundreds?”",
        ell="Frame: “500 is ___ hundreds.”", tier2="Count flats.", watch="Writing 500. Response: “How many hundreds, not how much?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read counters in a place value chart.",
        steps=["Hundreds column: 3 hundreds, 300.", "Tens column: 5 tens, 50.", "Ones column: 8 ones, 8.", "Write 300 + 50 + 8 = 358."],
        tools=[{"k": "pvchart", "digits": 358}],
        point="The column gives each counter its value; the digits say how many in each column.", say="“Which column shows hundreds? How many?”",
        student="“358 is made of 3 hundreds, 5 tens and 8 ones.”",
        ell="Point to each column heading and read it. Students echo.", tier2="Build 358 with base 10 beside the chart.",
        watch="Writing 16 (counting counters). Response: “What is each counter worth?”"),
    _gd(intro="In this problem the counters are not in a chart.",
        steps=["Read each label: 100, 10 or 1.", "Sort: 2 hundreds, 3 tens, 3 ones.", "Write 200 + 30 + 3 = 233."],
        tools=[{"k": "pvchart", "digits": 233}],
        point="The label on a counter tells its value, so we can read it anywhere.", say="“What is this counter worth? How do you know?”",
        student="“There are 2 hundreds, 3 tens and 3 ones. The number is 233.”",
        ell="Frame: “This counter is worth ___.”", tier2="Move each counter into a chart first.",
        watch="Writing 8. Response: “Read the labels. A 100 counter is worth 100.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we draw counters to show 423.",
        steps=["423 is 4 hundreds, 2 tens, 3 ones.", "Draw 4 hundred counters.", "Draw 2 ten counters.", "Draw 3 one counters."],
        tools=[{"k": "pvchart", "digits": 423}],
        point="Each digit tells how many counters go in its column.", say="“How many hundreds in 423?”",
        student="“I drew 4 hundreds, 2 tens and 3 ones.”",
        ell="Frame: “I drew ___ hundreds.”", tier2="Place real counters first, then draw.",
        watch="Drawing 3 hundreds and 4 ones. Response: “The first digit is the hundreds.”"),
    _gd(intro="In this problem the tens column is empty.",
        steps=["3 hundreds: 300.", "0 tens.", "5 ones.", "Write 305."],
        tools=[{"k": "pvchart", "digits": 305}],
        point="An empty column is a 0 digit; it keeps the 3 in the hundreds place.", say="“How many tens? What do we write?”",
        student="“305 is made of 3 hundreds, 0 tens and 5 ones.”",
        ell="Frame: “There are no tens, so I write 0.”", tier2="Point to each column and say the digit.",
        watch="Writing 35. Response: “Is 35 the same as 3 hundreds?”"),
    _gd(intro="In this problem Sara uses 7 counters. 4 are hundreds.",
        steps=["4 hundreds is 400.", "There are 3 more counters.", "Try 3 tens: 430.", "Try 2 tens, 1 one: 421."],
        tools=[{"k": "pvchart", "digits": 430}],
        point="The same number of counters can make different numbers, because each column has its own value.", say="“Is there another way?”",
        student="“Sara can make 430.”",
        ell="Frame: “Sara can make ___.”", tier2="Give 7 real counters to place in a chart.",
        watch="Writing 47. Response: “4 hundreds. What is that worth?”"),
    _gd(intro="In this problem Huda says the parts in a different order.",
        steps=["Find the hundreds: 4.", "Find the tens: 3.", "Find the ones: 8.", "Write 438."],
        tools=[{"k": "pvchart", "digits": 438}],
        point="The order we say the parts does not change the number; the chart puts them in order.", say="“Hundreds first. How many hundreds?”",
        student="“Huda’s number is 438.”",
        ell="Frame: “Huda’s number is ___.”", tier2="Write each part in a chart.",
        watch="Writing 384. Response: “Which part is the hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we read a place value chart.", steps=["Count the hundreds.", "Count the tens.", "Count the ones.", "Write 268."],
        tools=[{"k": "pvchart", "digits": 268}], point="Read each column.", tell="“Read the columns from left to right.”",
        ell="Frame: “The number is ___.”", tier2="Build it with base 10.", watch="Writing 16. Response: “What is each column worth?”"),
    _gd(intro="In this problem the counters are loose.", steps=["Read each label.", "Count: 3 hundreds, 7 tens, 4 ones.", "Write 374."],
        tools=[{"k": "pvchart", "digits": 374}], point="Read the labels.", tell="“Sort the counters first.”",
        ell="Frame: “There are ___ hundreds.”", tier2="Color each kind first.", watch="Writing 14. Response: “Read the labels.”"),
    _gd(intro="In this problem we draw 476.", steps=["4 hundreds.", "7 tens.", "6 ones.", "Draw each in its column."],
        tools=[{"k": "pvchart", "digits": 476}], point="Each digit tells how many counters.", tell="“Write the value on each counter you draw.”",
        ell="Frame: “I drew ___ tens.”", tier2="Place real counters first.", watch="Drawing 6 tens. Response: “Which digit is in the tens place?”"),
    _gd(intro="In this problem we find one digit in each number.", steps=["832: the tens digit is 3.", "457: the hundreds digit is 4."],
        tools=[{"k": "pvchart", "digits": 832}, {"k": "pvchart", "digits": 457}], point="★★ Find a place in a number.",
        tell="“Put the number in a chart in your head: hundreds, tens, ones.”",
        ell="Frame: “832 has ___ tens.”", tier2="Write the number in a chart first.",
        watch="Writing 8 for the tens. Response: “Which is the tens column?”"),
    _gd(intro="In this problem some places have no digit or a 0.", steps=["209: the tens digit is 0.", "73 has no hundreds: 0."],
        tools=[{"k": "pvchart", "digits": 209}, {"k": "pvchart", "digits": 73}], point="★★ A 0 or a missing place means none.",
        tell="“73 has only 2 digits. Are there any hundreds?”",
        ell="Frame: “73 has ___ hundreds.”", tier2="Put 73 in a chart: the hundreds column is empty.",
        watch="Writing 7 hundreds for 73. Response: “Is 73 more than 100?”"),
    _gd(intro="In this problem Hamad put counters in the wrong column.",
        steps=["The counters say 100.", "They are in the tens column.", "Move them: 5 hundreds.", "The number is 501."],
        tools=[{"k": "pvchart", "digits": 501}], point="★★ Counters go in the column that matches their value.",
        tell="“Look at the label on each counter.”",
        ell="Frame: “Hamad is not right. The number is ___.”", tier2="Move real counters to the right column.",
        watch="Agreeing 51. Response: “What do the counters say? Which column are they in?”"),
    _gd(intro="In this problem Omar has more than 9 tens and 9 ones.",
        steps=["4 hundreds = 400.", "21 tens = 210.", "14 ones = 14.", "400 + 210 + 14 = 624."],
        tools=[{"k": "pvchart", "digits": 624}], point="★★★ 10 tens make 1 hundred; 10 ones make 1 ten.",
        tell="“21 tens is more than 9 tens. Exchange 10 tens for 1 hundred.”",
        ell="Pre-teach “exchange”. Frame: “21 tens is 2 hundreds and 1 ten.”", tier2="Use base 10 and swap 10 rods for a flat.",
        watch="Writing 42114. Response: “21 tens is 210. Add the parts.”", reveals="Exchange in place value. Skip if overloaded."),
    _gd(intro="In this problem Mo uses 6 counters. 3 are hundreds.",
        steps=["3 hundreds is 300.", "3 more counters.", "Try 3 tens: 330.", "Try 2 tens, 1 one: 321."],
        tools=[{"k": "pvchart", "digits": 330}], point="★★★ The same counters can make different numbers.",
        tell="“Use all 6 counters.”",
        ell="Frame: “Mo can make ___.”", tier2="Use 6 real counters in a chart.",
        watch="Using 7 counters. Response: “Count your counters: 6.”", reveals="Works in a system. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read the chart.", steps=["5 hundreds.", "2 tens.", "8 ones.", "Write 528."],
        tools=[{"k": "pvchart", "digits": 528}], point="Read each column.", ell="Read the prompt aloud.", tier2="Allow base 10.",
        watch="Writing 15. Response: “What is each column worth?”", reveals="Reads each column and uses the stem."),
    _gd(intro="In this problem we check Nouf's number.", steps=["3 hundreds.", "2 tens.", "6 ones.", "Write 326."],
        tools=[{"k": "pvchart", "digits": 326}], point="Order of the parts does not change the value.", ell="Frame: “The number is ___.”", tier2="Allow a chart.",
        watch="Agreeing 263. Response: “Which part is the hundreds?”", reveals="Knows the order of the parts does not change the number."),
]): p["guide"] = g


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, COL, SHAPE, BAR_PW  # noqa: E402

PVC = "Use place value counters (or base 10) on a place value chart."


def _read(n, say="“Count each column. Hundreds, tens, ones.”"):
    h, t, o = n // 100, n // 10 % 10, n % 10
    return S([PVC, f"Count the hundreds: {h}. The tens: {t}. The ones: {o}."], ["Write the count under each column.", f"{h * 100} + {t * 10} + {o} = {n}."], say, [PV(n)])


def _make(n):
    h, t, o = n // 100, n // 10 % 10, n % 10
    return S([PVC, f"Put {h} hundreds, {t} tens and {o} ones in their columns."], ["Draw the chart. Draw circles: 100 in H, 10 in T, 1 in O."], "“Each digit tells how many counters.”", [PV(n)])


def _seven(total, h):
    return S([f"Take {total} counters. Put {h} in the hundreds.", f"Put the other {total - h} in tens or ones. Read the number."], ["Draw the chart. Draw the counters. Try another way."], f"“{h} hundreds first. The rest can move.”", [PV(h * 100 + (total - h) * 10), PV(h * 100 + total - h)])


close_gaps(L, {
    "prereq": [
        S(["Put 2 flats and 5 rods on a chart.", "Read it: 250."], ["Write 2 in H, 5 in T, 0 in O."], "“2 hundreds and 5 tens is 250.”", [PV(250)]),
        S(["Build 384. Point to the rods: 8 tens."], ["Draw the chart. Ring the tens column."], "“8 tens is worth 80.”", [PV(384)]),
        S(["Build 500. Count the flats: 5."], ["Draw 5 squares of 100."], "“500 is 5 hundreds.”", [PV(500)]),
    ],
    "ido": [_read(358), _read(233, "“Sort them first: 100s, 10s, 1s.”")],
    "wedo": [
        _make(423), _read(305, "“No tens: write a 0.”"), _seven(7, 4),
        S(["Put the counters in the chart: hundreds first, then tens, then ones.", "Read it: 438."], ["Write the parts in order: H, T, O."], "“The order we say them does not matter. The place does.”", [PV(438)]),
    ],
    "youdo": [
        _read(268), _read(374), _make(476),
        S(["Build 832. Count the rods: 3.", "Build 457. Count the flats: 4."], ["Draw both. Ring the column asked for."], "“Look in the right column.”", [PV(832), PV(457)]),
        S(["Build 209: no rods. 0 tens.", "Build 73: no flats. 0 hundreds."], ["Draw both. An empty column is 0."], "“An empty column is 0.”", [PV(209), PV(73)]),
        S(["Put the counters in the chart: 5 hundreds, 0 tens, 1 one.", "Read it: 501."], ["Write a digit in every column, 0 too."], "“5 hundreds is 500, not 50.”", [PV(501)]),
        S(["Put 4 flats, 21 rods, 14 cubes.", "Swap 20 rods for 2 flats. Swap 10 cubes for 1 rod.", "6 flats, 2 rods, 4 cubes: 624."], ["Write 400 + 210 + 14. Add."], "“10 of a kind swap for 1 of the next.”", [PV(624), BUN(224)]),
        _seven(6, 3),
    ],
    "exit": [
        _read(528),
        S(["Put the counters in the chart: 3 hundreds, 2 tens, 6 ones.", "Read it: 326."], ["Write the parts in the H T O chart."], "“Hundreds go first in the number.”", [PV(326)]),
    ],
}, [
    dict(intro="In this box we measure a crayon.", steps=["The crayon starts at 0.", "It ends at 6.", "Write 6 cm."], point="Start at 0. The end mark is the length.",
         ell="Frame: “The crayon is ___ cm long.”", tier2="Count the spaces from 0.", watch="Writing 7 (counts marks). Response: “Count the spaces.”",
         tools=[{"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 10, "object": "crayon"}],
         support=S(["Lay a crayon on a ruler at 0. Read the end."], ["Draw the crayon from 0. Count the spaces."], "“Start at 0.”", [{"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 10, "object": "crayon"}])),
    dict(intro="In this box we count the sides.", steps=["Put a dot on one side.", "Count each side once: 5."], point="Count each straight side once.",
         ell="Frame: “It has ___ sides.”", tier2="Touch each side.", watch="Counting a side twice. Response: “Start at the dot.”", tools=[SHAPE("pentagon")],
         support=S(["Make it with 5 straws."], ["Number each side."], "“5 sides.”", [SHAPE("pentagon")])),
    dict(intro="In this box we count the money.", steps=["25.", "35, 45.", "46, 47."], point="Count the biggest coins first, then count on.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use play coins.", watch="Writing 5. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 10, 10, 1, 1]}],
         support=S(["Use play coins. Count on: 25, 35, 45, 46, 47."], ["Write the total under each coin."], "“Count the value.”", [{"k": "coins", "coins": [25, 10, 10, 1, 1]}])),
    dict(intro="In this box we solve a story: Ali gets more cards.", steps=["Put together: add.", "38 + 24: ones 8 + 4 = 12, exchange.", "Tens: 3 + 2 + 1 = 6. 62."], point="More cards: the total gets bigger, so add.",
         ell="Frame: “Ali has ___ cards now.”", tier2="Act it out with cubes.", watch="Writing 14 (subtracts) or 52. Response: “Put together: add. Add the exchanged ten.”", tools=[BAR_PW("?", [38, 24], "cards"), COL("+", 38, 24)],
         support=S(["Build 38 and 24 with base 10. Swap 10 cubes for a rod: 62."], ["Draw a bar: 38 and 24, ? on top."], "“The parts make the whole.”", [BAR_PW("?", [38, 24], "cards"), BUN(62)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first, then the place value chart, then arrow cards.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 10, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 cm"]]}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [25, 10, 10, 1, 1]}, {"k": "numberline", "from": 25, "to": 47, "step": 1, "labels": [25, 35, 45, 46, 47], "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 46, "+1"], [46, 47, "+1"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [38, 24], "unit": "cards"}, {"k": "column", "op": "+", "a": 38, "b": 24, "mode": "steps"}, {"k": "bundles", "tens": 6, "ones": 2}],
    ],
    "prereq": [
        [{"k": "base10", "a": 200, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 250}, {"k": "arrowcards", "n": 250, "split": True}],
        [{"k": "base10", "a": 384, "op": "show"}, {"k": "pvchart", "digits": 384}, {"k": "arrowcards", "n": 384, "split": True}],
        [{"k": "base10", "a": 500, "op": "show"}, {"k": "pvchart", "digits": 500}, {"k": "arrowcards", "n": 500, "split": True}],
    ],
    "ido": [
        [{"k": "base10", "a": 358, "op": "show"}, {"k": "pvchart", "digits": 358}, {"k": "arrowcards", "n": 358, "split": True}],
        [{"k": "pvchart", "digits": 233}, {"k": "base10", "a": 233, "op": "show"}, {"k": "arrowcards", "n": 233, "split": True}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 423}, {"k": "base10", "a": 423, "op": "show"}, {"k": "arrowcards", "n": 423, "split": True}],
        [{"k": "base10", "a": 305, "op": "show"}, {"k": "pvchart", "digits": 305}, {"k": "arrowcards", "n": 305, "split": True}],
        [{"k": "pvchart", "digits": 430}, {"k": "base10", "a": 430, "op": "show"}, {"k": "arrowcards", "n": 430, "split": True}],
        [{"k": "base10", "a": 438, "op": "show"}, {"k": "pvchart", "digits": 438}, {"k": "arrowcards", "n": 438, "split": True}],
    ],
    "youdo": [
        [{"k": "base10", "a": 268, "op": "show"}, {"k": "pvchart", "digits": 268}, {"k": "arrowcards", "n": 268, "split": True}],
        [{"k": "base10", "a": 374, "op": "show"}, {"k": "pvchart", "digits": 374}, {"k": "arrowcards", "n": 374, "split": True}],
        [{"k": "pvchart", "digits": 476}, {"k": "base10", "a": 476, "op": "show"}, {"k": "arrowcards", "n": 476, "split": True}],
        [{"k": "base10", "a": 832, "op": "show"}, {"k": "pvchart", "digits": 832}, {"k": "arrowcards", "n": 832, "split": True}],
        [{"k": "base10", "a": 209, "op": "show"}, {"k": "pvchart", "digits": 209}, {"k": "arrowcards", "n": 209, "split": True}],
        [{"k": "base10", "a": 501, "op": "show"}, {"k": "pvchart", "digits": 501}, {"k": "arrowcards", "n": 501, "split": True}],
        [{"k": "base10", "a": 624, "op": "show"}, {"k": "pvchart", "digits": 624}, {"k": "arrowcards", "n": 624, "split": True}],
        [{"k": "pvchart", "digits": 330}, {"k": "base10", "a": 330, "op": "show"}, {"k": "arrowcards", "n": 330, "split": True}],
    ],
    "exit": [
        [{"k": "base10", "a": 528, "op": "show"}, {"k": "pvchart", "digits": 528}, {"k": "arrowcards", "n": 528, "split": True}],
        [{"k": "base10", "a": 326, "op": "show"}, {"k": "pvchart", "digits": 326}, {"k": "arrowcards", "n": 326, "split": True}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 10, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 cm"]]}),
        ({"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "dots"}),
        ({"k": "coins", "coins": [25, 10, 10, 1, 1]}, {"k": "numberline", "from": 25, "to": 47, "step": 1, "labels": [25, 35, 45, 46, 47], "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 46, "+1"], [46, 47, "+1"]]}),
        ([{"k": "base10", "a": 38, "b": 24, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 8}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [38, 24], "unit": "cards"}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 200, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 200}], {"k": "pvchart", "digits": 250}),
        ([{"k": "base10", "a": 384, "op": "show"}, {"k": "pvchart", "digits": 384}], {"k": "pvchart", "digits": 384}),
        ([{"k": "base10", "a": 500, "op": "show"}, {"k": "pvchart", "digits": 500}], {"k": "pvchart", "digits": 500}),
    ],
    "ido": [
        ([{"k": "base10", "a": 358, "op": "show"}, {"k": "pvchart", "digits": 358}], {"k": "pvchart", "digits": 358}),
        ([{"k": "base10", "a": 233, "op": "show"}, {"k": "pvchart", "digits": 233}], {"k": "pvchart", "digits": 233}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 423, "op": "show"}, {"k": "pvchart", "digits": 423}], {"k": "pvchart", "digits": 423}),
        ([{"k": "base10", "a": 305, "op": "show"}, {"k": "pvchart", "digits": 305}], {"k": "pvchart", "digits": 305}),
        ({"k": "pvchart", "digits": 430}, [{"k": "base10", "a": 430, "op": "show"}, {"k": "pvchart", "digits": 430}]),
        ({"k": "pvchart", "digits": 438}, [{"k": "base10", "a": 438, "op": "show"}, {"k": "pvchart", "digits": 438}]),
    ],
    "youdo": [
        ([{"k": "base10", "a": 268, "op": "show"}, {"k": "pvchart", "digits": 268}], {"k": "pvchart", "digits": 268}),
        ([{"k": "base10", "a": 374, "op": "show"}, {"k": "pvchart", "digits": 374}], {"k": "pvchart", "digits": 374}),
        ([{"k": "base10", "a": 476, "op": "show"}, {"k": "pvchart", "digits": 476}], {"k": "pvchart", "digits": 476}),
        ([{"k": "base10", "a": 832, "op": "show"}, {"k": "pvchart", "digits": 832}], {"k": "pvchart", "digits": 832}),
        ([{"k": "base10", "a": 209, "op": "show"}, {"k": "pvchart", "digits": 209}], {"k": "pvchart", "digits": 209}),
        ({"k": "pvchart", "digits": 501}, [{"k": "base10", "a": 501, "op": "show"}, {"k": "pvchart", "digits": 501}]),
        ([{"k": "base10", "a": 624, "op": "show"}, {"k": "pvchart", "digits": 624}], {"k": "pvchart", "digits": 624}),
        ({"k": "pvchart", "digits": 330}, [{"k": "base10", "a": 330, "op": "show"}, {"k": "pvchart", "digits": 330}]),
    ],
    "exit": [
        ([{"k": "base10", "a": 528, "op": "show"}, {"k": "pvchart", "digits": 528}], {"k": "pvchart", "digits": 528}),
        ({"k": "pvchart", "digits": 326}, [{"k": "base10", "a": 326, "op": "show"}, {"k": "pvchart", "digits": 326}]),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 cm (fingers or the 6 card): 6 cm', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 6, 'length': 10, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['37 dirhams', '47 dirhams', '57 dirhams'], answer='47 dirhams', correct_when='Points to or taps 47 dirhams: 47 dirhams', tool={'k': 'coins', 'coins': [25, 10, 10, 1, 1]}),
        dict(mode='hold_up', card='number', prompt='Show how many cards now with your number cards.', choices=[61, 62, 63], answer=62, correct_when='Shows 62 cards (the number cards): 62 cards (38 + 24 = 62)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [38, 24], 'unit': 'cards'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 200 + 50 with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 (number cards, arrow cards or base ten): 250', tool={'k': 'base10', 'a': 200, 'b': 50, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[70, 80, 90], answer=80, correct_when='Shows 80 (the number cards): 80', tool={'k': 'base10', 'a': 384, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many hundreds on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'base10', 'a': 500, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ hundreds ___ tens ___ ones.', correct_when='Says 3 hundreds 5 tens 8 ones (or holds up the number cards): 3 hundreds 5 tens 8 ones. 300 + 50 + 8 = 358', tool={'k': 'base10', 'a': 358, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[232, 233, 234], answer=233, correct_when='Points to or taps 233: 200 + 30 + 3 = 233', tool={'k': 'pvchart', 'digits': 233}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hundreds.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ tens.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4 hundreds, 2 tens, 3 ones (or holds up the number cards): 4 hundreds, 2 tens, 3 ones', tool={'k': 'pvchart', 'digits': 423}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[304, 305, 306], answer=305, correct_when='Points to or taps 305: 305', tool={'k': 'base10', 'a': 305, 'op': 'show'}),
        dict(mode='point', prompt='Point to a number Sara can make.', correct_when='Points to 430, 421, 412 or 403', tool={'k': 'pvchart', 'digits': 430}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[437, 438, 439], answer=438, correct_when='Shows 438 (number cards, arrow cards or base ten): 438', tool={'k': 'base10', 'a': 438, 'op': 'show'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[267, 268, 269], answer=268, correct_when='Points to or taps 268: 268', tool={'k': 'base10', 'a': 268, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[373, 374, 375], answer=374, correct_when='Points to or taps 374: 374', tool={'k': 'base10', 'a': 374, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hundreds.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ tens.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '___ ones.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 4 hundreds, 7 tens, 6 ones (or holds up the number cards): 4 hundreds, 7 tens, 6 ones', tool={'k': 'pvchart', 'digits': 476}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 and ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 3 · 4', tool={'k': 'base10', 'a': 832, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': '0 and ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 0 · 0', tool={'k': 'base10', 'a': 209, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Hamad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The 100 counters are in the tens column. The number is 501', tool={'k': 'base10', 'a': 501, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[623, 624, 625], answer=624, correct_when='Shows 624 (number cards, arrow cards or base ten): 624 (400 + 210 + 14)', tool={'k': 'base10', 'a': 624, 'op': 'show'}),
        dict(mode='point', prompt='Point to 2 numbers Mo can make.', correct_when='Points to Any 2 of 330, 321, 312, 303', tool={'k': 'pvchart', 'digits': 330}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ hundreds ___ tens ___ ones.', correct_when='Says 5 hundreds 2 tens 8 ones (or holds up the number cards): 5 hundreds 2 tens 8 ones. The number is 528', tool={'k': 'base10', 'a': 528, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nouf right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The number is 326', tool={'k': 'base10', 'a': 326, 'op': 'show'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type; the hundreds, tens and ones line is done, students finish the sum)
add_problem(L, "wedo", dict(wide=True, prompt="What number is shown?", svg=pv3(2, 4, 9),
                            work=eqs("2 hundreds 4 tens 9 ones", "200 + 40 + 9 = {B}"), a="249",
                            notes="Partly worked: the first line is done. Students finish the last step."),
            dict(intro="In this problem we finish the last step.", point="The first line is done: 2 hundreds, 4 tens, 9 ones. Students add the values: 200 + 40 + 9 = 249.",
                 steps=["Read the first line together: 2 hundreds, 4 tens, 9 ones.", "Say each value: 200, 40, 9.", "Students write 249."],
                 say="“The first line is done. 2 hundreds is 200. 4 tens is 40. 9 ones is 9. What is the number?”",
                 student="“249 is made of 2 hundreds, 4 tens and 9 ones.”", ell="Frame: “The number is ___.”", tier2="Build 249 with base 10 beside the chart.",
                 watch="Writing 2409 or 15. Response: “Say the values: 200, 40, 9. Put them together.”",
                 stuck="Reteach the prerequisite: the value of each column (ones, tens, hundreds). Build 200, 40 and 9 with base 10 and say each value.",
                 tools=[{"k": "pvchart", "digits": 249}]),
            _read(249, "“The first line is done. Say the values: 200, 40, 9.”"),
            best=[{"k": "base10", "a": 249, "op": "show"}, {"k": "pvchart", "digits": 249}, {"k": "arrowcards", "n": 249, "split": True}],
            tools=([{"k": "base10", "a": 249, "op": "show"}, {"k": "pvchart", "digits": 249}], {"k": "pvchart", "digits": 249}),
            nopencil=dict(mode='tap', card='number', prompt='Point to the right number.', choices=[248, 249, 294], answer=249, correct_when='Points to or taps 249: 200 + 40 + 9 = 249', tool={'k': 'pvchart', 'digits': 249}),
            at=0)
# decision 7: 3 ★ problems of one type (What number is shown?) before switching: a third one, before the drawing problem
add_problem(L, "youdo", dict(stars=1, prompt="What number is shown?", svg=pv3(1, 3, 5), work=eq("{B}"), a="135"),
            dict(intro="In this problem we read a place value chart.", steps=["Count the hundreds: 1.", "Count the tens: 3.", "Count the ones: 5.", "Write 135."],
                 point="Read each column.", say="“Read the columns from left to right: hundreds, tens, ones.”", ell="Frame: “The number is ___.”",
                 tier2="Build it with base 10.", watch="Writing 9 (counting counters). Response: “What is each counter worth?”",
                 stuck="Reteach the prerequisite: the value of each column. Put 1 flat, 3 rods and 5 cubes on a chart and read it.",
                 tools=[{"k": "pvchart", "digits": 135}]),
            _read(135),
            best=[{"k": "base10", "a": 135, "op": "show"}, {"k": "pvchart", "digits": 135}, {"k": "arrowcards", "n": 135, "split": True}],
            tools=([{"k": "base10", "a": 135, "op": "show"}, {"k": "pvchart", "digits": 135}], {"k": "pvchart", "digits": 135}),
            nopencil=dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[134, 135, 153], answer=135, correct_when='Points to or taps 135: 135', tool={'k': 'base10', 'a': 135, 'op': 'show'}),
            at=2)
# teacher wording: an "If stuck" line naming the prerequisite on every problem (final order)
fill_teacher(L, {
    "prereq": [(None, None),
               (None, "Reteach the prerequisite: the tens column. Build 384 with base 10 and count the rods: 8 tens is 80."),
               (None, "Reteach the prerequisite: 1 flat is 100. Count 5 flats in 100s: 100, 200, 300, 400, 500.")],
    "ido": [(None, "Reteach the prerequisite: the value of each column. Build 358 with base 10 next to the chart."),
            (None, "Reteach the prerequisite: read the label on a counter. Sort real counters into 100s, 10s and 1s.")],
    "wedo": [(None, None),
             (None, "Reteach the prerequisite: the first digit is the hundreds. Place real counters for 423, then draw them."),
             (None, "Reteach the prerequisite: 0 means none. Build 305: no rods, so write 0 tens."),
             (None, "Reteach the prerequisite: 1 hundred counter is 100. Put 4 hundreds in a chart, then add the other 3 counters."),
             (None, "Reteach the prerequisite: hundreds go first. Write each part in an H T O chart.")],
    "youdo": [(None, "Reteach the prerequisite: the value of each column. Build 268 with base 10."),
              (None, "Reteach the prerequisite: read the label on a counter. Sort the counters first."),
              (None, None),
              (None, "Reteach the prerequisite: the first digit is the hundreds. Place real counters for 476, then draw."),
              (None, "Reteach the prerequisite: the names of the columns. Write the number in an H T O chart."),
              (None, "Reteach the prerequisite: 0 means none. Put 209 and 73 in a chart."),
              (None, "Reteach the prerequisite: counters go in the column of their value. Move real counters to the right column."),
              (None, "Reteach the prerequisite: 10 tens make 1 hundred. Swap 10 rods for a flat."),
              (None, "Reteach the prerequisite: 1 hundred counter is 100. Put 3 hundreds in a chart, then the other 3 counters.")],
    "exit": [("“Read it yourself. Read each column.”", "Reteach the prerequisite: the value of each column. Build 528 with base 10."),
             ("“Read it yourself. Is Nouf right?”", "Reteach the prerequisite: hundreds go first. Write each part in an H T O chart.")],
})
# the main sheet's You Do: the 3 ★ reading problems; the others are on the Extra Practice sheet
for _p in L["youdo"][3:]: _p["extra"] = True
for _p in L["wedo"][3:]: _p["extra"] = True          # Sara's and Huda's problems: taught on the slides, on the Extra Practice sheet
