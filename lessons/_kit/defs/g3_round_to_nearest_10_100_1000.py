"""G3 · Round to the nearest 10, 100 or 1,000.
Sources: WRM Y4 Autumn Block 1 Step 17 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Rounding number lines are redrawn big and full width, with the
halfway mark a tall red line labeled 'halfway' (rline, defs/_g3_rounding.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_rounding import rline
from defs._g3_place_value import write, fmt


def RF(n):
    return f'<p class="frame">{fmt(n)} is between {BOX} and {BOX}. &nbsp; {fmt(n)} rounds to {BOX}</p>'


def RS(n, u=None):
    return f'<p class="frame">{fmt(n)}{f" to the nearest {fmt(u)}" if u else ""} → {BOX}</p>'


def R3(n):
    return f'<p class="frame">nearest&nbsp;10: {BOX} &nbsp; nearest&nbsp;100: {BOX} &nbsp; nearest&nbsp;1,000: {BOX}</p>'


def half(lo, hi, v, **k):
    return rline(lo, hi, 10, value=v, labels=[lo, (lo + hi) // 2, hi], W=440, fs=22, **k)


L = dict(
    id="G3_Round_to_nearest_10_100_or_1000", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "pv100", "pv10", "pv1"],
    grade="Grade 3",
    title="Round to the nearest 10, 100 or 1,000",
    ican="I can round a 4-digit number to the nearest 10, 100 or 1,000.",
    ccss="3.NBT.A.1, 4.NBT.A.3",
    wrm="WRM Year 4 · Autumn Block 1 · Step 17",
    warm_domains=["Fractions", "Time", "Times", "Shapes"],
    warm=[
        dict(low=dict(q=f'Circle the <b>bigger</b> fraction.{choices(["4/9", "7/9"])}', a="7/9", slide="Which is bigger: 4/9 or 7/9?"),
             high=dict(q=f'Circle the <b>bigger</b> fraction.{choices(["5/6", "5/8"])}', a="5/6", slide="Which is bigger: 5/6 or 5/8?")),
        dict(low=dict(q=f'Quarter past 7.<p class="big">7:{SBOX}</p>', a="15", slide="Quarter past 7 = 7:___"),
             high=dict(q=f'The minute hand points to 5. It is<p class="big">3:{SBOX}</p>', a="25", slide="The minute hand points to 5. It is 3:___")),
        dict(low=dict(q=f'<p class="big">3 × 8 = {SBOX}</p>', a="24", slide="3 × 8 = ___"),
             high=dict(q=f'<p class="big">8 × 9 = {SBOX}</p>', a="72", slide="8 × 9 = ___")),
        dict(low=dict(q=f'How many faces does a cube have?<p class="big">{SBOX}</p>', a="6", slide="How many faces does a cube have?"),
             high=dict(q=f'How many sides in all: 2 pentagons and 1 octagon?<p class="big">{SBOX}</p>', a="18", slide="How many sides in all: 2 pentagons and 1 octagon?")),
    ],
    prereq=[
        dict(q=f'<p class="big">2,478 is between 2,000 and {SBOX}</p>', a="3,000", slide="2,478 is between 2,000 and ___"),
        dict(q=f'Round 628 to the nearest 10.<p class="big">{SBOX}</p>', a="630", slide="Round 628 to the nearest 10."),
        dict(q=f'What is the <b>hundreds</b> digit in 3,851?<p class="big">{SBOX}</p>', a="8", slide="What is the hundreds digit in 3,851?"),
    ],
    intro=dict(
        vocab=[("multiple", "10, 20 … or 100, 200 … or 1,000, 2,000 …"), ("nearest", "closest"), ("round", "swap for the nearest multiple")],
        svg=rline(2000, 3000, 10, labels="all", value=2478, arrow=""),
        rule="Find the two multiples. Mark halfway. Which is closer? Nearest 10: check the ones. Nearest 100: the tens. Nearest 1,000: the hundreds.",
        stem="___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 2,478 to the nearest 10.", svg=rline(2470, 2480, 10, value=2478, labels=[2470, 2475, 2480]), work=RS(2478),
             a="2,478 is between 2,470 and 2,480. It is closer to 2,480.",
             notes="SAY: 'Nearest 10: the multiples of 10 either side are 2,470 and 2,480.' Point to the red halfway mark, 2,475. '2,478 is after halfway, so it is closer to 2,480. I check the ones digit: 8.'"),
        dict(wide=True, prompt="Round 2,478 to the nearest 100.", svg=rline(2400, 2500, 10, value=2478, labels=[2400, 2450, 2500]), work=RS(2478),
             a="2,478 is between 2,400 and 2,500. It is closer to 2,500.",
             notes="SAY: 'Same number. Now nearest 100: 2,400 and 2,500.' Halfway is 2,450. '2,478 is after halfway: 2,500. I check the tens digit: 7.'"),
        dict(wide=True, prompt="Round 2,478 to the nearest 1,000.", svg=rline(2000, 3000, 10, value=2478, labels=[2000, 2500, 3000]), work=RS(2478),
             a="2,478 is between 2,000 and 3,000. It is closer to 2,000.",
             notes="SAY: 'Nearest 1,000: 2,000 and 3,000. Halfway is 2,500. 2,478 is just before halfway: 2,000. I check the hundreds digit: 4.' ASK: 'What changed each time?' (the line and the column we check)."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 9,515 to the nearest 100.", svg=rline(9500, 9600, 10, value=9515, end_boxes=True, labels=[9550]), work=RF(9515),
             a="9,515 is between 9,500 and 9,600. It is closer to 9,500.",
             notes="ASK: 'Which two hundreds?' Partners write 9,500 and 9,600. 'Before or after 9,550?' (before). Watch for 9,600 (looking at the ones digit 5). 'Nearest 100: check the tens: 1.'"),
        dict(prompt="Round 9,515 to the nearest 10.", svg=half(9510, 9520, 9515), work=RS(9515), a="9,520 (exactly halfway goes to the next 10)",
             notes="ASK: 'Where is 9,515?' (on halfway). 'Halfway goes to the next multiple: 9,520.'"),
        dict(prompt="Round 9,515 to the nearest 1,000.", svg=svg.stack(half(9000, 10000, 9515), rline(9500, 9600, 10, value=9515, labels=[9500, 9600], half=False, W=440, fs=22), gap=14), work=RS(9515), a="10,000",
             notes="ASK: 'Which thousands?' (9,000 and 10,000). 'Before or after 9,500?' (after). '9,515 rounded to the nearest 1,000 is 10,000.'"),
        dict(wide=True, prompt="Round 3,851 to the nearest 10, 100 and 1,000.", work=R3(3851), a="3,850 · 3,900 · 4,000",
             notes="ASK each time: 'Which column do we check?' (ones, tens, hundreds). Partners say: 'I look at the tens column because I am rounding to the nearest 100.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 3,452 to the nearest 10.", svg=half(3450, 3460, 3452), work=RS(3452), a="3,450"),
        dict(stars=1, prompt="Round 7,329 to the nearest 100.", svg=half(7300, 7400, 7329), work=RS(7329), a="7,300"),
        dict(stars=1, prompt="Round 6,700 to the nearest 1,000.", svg=half(6000, 7000, 6700), work=RS(6700), a="7,000"),
        dict(stars=2, wide=True, prompt="Round 2,004 to the nearest 10, 100 and 1,000.", work=R3(2004), a="2,000 · 2,000 · 2,000"),
        dict(stars=2, wide=True, prompt="Round 8,962 to the nearest 100. Round 1,705 and 7,511 to the nearest 1,000.", work=f'<p class="frame">8,962 → {BOX} &nbsp; 1,705 → {BOX} &nbsp; 7,511 → {BOX}</p>', a="9,000 · 2,000 · 8,000"),
        dict(stars=2, prompt="Circle the numbers that round to 5,000 to the nearest 1,000.", work=choices(["4,499", "4,500", "4,950", "5,050", "5,499", "5,500"]),
             a="4,500 · 4,950 · 5,050 · 5,499"),
        dict(stars=3, prompt="Fatima rounds 4,549 to 4,550. Then she rounds 4,550 to 4,600. Does 4,549 round to 4,600 to the nearest 100?",
             work=yes_no() + RS(4549, 100), a="No. Always start from the number: 4,549 is closer to 4,500."),
        dict(stars=3, prompt="A number rounds to 2,600 to the nearest 100. It rounds to 3,000 to the nearest 1,000. What could the number be?",
             work=f'<p class="frame">It could be {BOX}</p>', a="Any number from 2,550 to 2,649, e.g. 2,600"),
    ],
    exit=[
        dict(wide=True, prompt="Round 7,126 to the nearest 10.", work=RS(7126), a="7,130"),
        dict(wide=True, prompt="Round 4,996 to the nearest 100 and 2,006 to the nearest 1,000.", work=f'<p class="frame">4,996 → {BOX} &nbsp;&nbsp; 2,006 → {BOX}</p>', a="5,000 · 2,000"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 17), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 17 · Round to the nearest 10, 100 or 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1JwvR-ZwZ8NXm21JoP2KgfB6h0QzJjQGM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Rounding replaces a number with the nearest multiple of 10, 100 or 1,000, deciding on a number line which multiple it is closer to: “___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the same number rounds differently to the nearest 10, 100 and 1,000. Check the column below the one you round to.</div>
<h4>Key model</h4><p>A number line with the halfway mark, then the place value column rule.</p>
<h4>Avoid</h4><p>“Round up / round down”. A digit trick with no number line. Rounding an already rounded number.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, times, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The two thousands either side: 2,478 is between 2,000 and 3,000.</li><li>Round to the nearest 10: 628 → 630.</li><li>Name the columns: the hundreds digit of 3,851 is 8.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot find the two multiples a number lies between, stay here. Run the instructional assistant pre-teach: 18 on a 10 to 20 line, then 230 on a 200 to 300 line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = a number in the count (10, 20 … or 1,000, 2,000 …)</li><li><b>nearest</b> = closest</li><li><b>round</b> = swap for the nearest multiple</li></ul>
<h4>Teacher words</h4><ul><li>“Which two multiples does it lie between?”</li><li>“Where does it sit on the line? Nearer which end?”</li><li>“For the nearest 100, which column do we check?”</li><li>“Is it 5 or more? Then the next multiple.”</li></ul>
<h4>Routine</h4><p>Read it, place it on the line, say which is closer, write it, justify it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Say the place you round to.</li><li>Find the two multiples either side.</li><li>Mark halfway.</li><li>Which is closer? Count each side.</li><li>Column rule: nearest 10 → ones; 100 → tens; 1,000 → hundreds.</li></ol>
<h4>Watch for</h4><ul><li><b>9,515 → 9,600 to the nearest 100:</b> “For the nearest 100 look at the tens: 1.”</li><li><b>Changing the wrong digits:</b> digits below the place become 0.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says which column to check; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>“The same answer must be wrong”:</b> 2,004 → 2,000 to the nearest 10, 100 and 1,000 is correct.</li><li><b>Rounding the rounded number:</b> “Always start from the original number.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “9,500 or 9,600?” before “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the line model visible.</p>
<h4>Skip if overloaded</h4><p>Protect: round to the nearest 10, 100 and 1,000 with the line and the stem. Leave the ★★★ “what could it be?” problem until rounding is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7,126 to the nearest 10 is 7,130. Shows: checks the ones.</li><li>4,996 to the nearest 100 is 5,000; 2,006 to the nearest 1,000 is 2,000. Shows: picks the right column.</li></ul>
<h4>Show call</h4><p>Show 8,615 on the 8,600 to 8,700 line. “Nearest 100: closer to 8,600 or 8,700? How do you know?” (8,600: the tens digit is 1)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest ___ is ___.”</p><h4>Support</h4><p>A place value chart to underline the column to check.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock face and shape cards.")
for p, g in zip(L["prereq"], [
    _gd(point="The two thousands either side of 2,478.", say="“Count in 1,000s: which thousand comes after 2,478?”", ell="Frame: “___ is between ___ and ___.”",
        tier2="Use thousand cubes: 2 cubes, then 3 cubes.", watch="Saying 2,500. Response: “A thousand ends in 000.”",
        stuck="Gate: run the instructional assistant pre-teach (18 on 10 to 20, 230 on 200 to 300)."),
    _gd(point="Round to the nearest 10: 628 → 630.", say="“628 is between 620 and 630.”", ell="Frame: “___ rounds to ___.”", tier2="Draw a 620 to 630 line.",
        watch="Answering 600. Response: “Nearest 10: the tens either side.”"),
    _gd(point="Name the columns: the hundreds digit is 8.", say="“Thousands, hundreds, tens, ones.”", ell="Point and say each column name.", tier2="Write 3,851 in a place value chart.",
        watch="Saying 3. Response: “3 is the thousands. Next column.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Rounding swaps a number for the nearest multiple. Which multiple depends on the place: 10, 100 or 1,000.",
                       ell="Pre-teach 3 words: multiple, nearest, round. Point to the two ends and the red halfway mark.",
                       student="“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model with the number line before any digit rule. Keep the line visible while students write.")
for p, g in zip(L["ido"], [
    _gd(point="Nearest 10: 2,478 → 2,480 (ones digit 8).", say="“The multiples of 10 either side are 2,470 and 2,480.”", steps="1. Say the place: 10. 2. Find the two multiples. 3. Mark halfway. 4. Choose the closer one.",
        student="“2,478 rounded to the nearest 10 is 2,480.”", ell="Point to each end and say it; choral echo.", tier2="Underline the ones digit in a place value chart.",
        watch="Answering 2,500 (wrong place). Response: “Nearest 10: which tens?”"),
    _gd(point="Nearest 100: 2,478 → 2,500 (tens digit 7).", say="“Same number, new line: 2,400 and 2,500.”", ell="Frame: “I look at the ___ column because I am rounding to the nearest ___.”",
        tier2="Underline the tens digit.", watch="Answering 2,480 (rounding to 10 again). Response: “Does it end in 00?”"),
    _gd(point="Nearest 1,000: 2,478 → 2,000 (hundreds digit 4).", say="“2,000 and 3,000. Halfway is 2,500.”", ell="Gesture: point to 2,000, then 2,500, then the arrow.",
        tier2="Underline the hundreds digit.", watch="Answering 3,000 (from the 2,500 answer). Response: “Start from 2,478, not your last answer.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="9,515 to the nearest 100 is 9,500: check the tens (1).", say="“Before or after 9,550?”", ell="Partners say the stem together, then one alone.",
        tier2="Write 9,500 and 9,600 in the boxes first.", watch="Answering 9,600 (looked at the 5 ones). Response: “Nearest 100: check the tens.”"),
    _gd(point="9,515 to the nearest 10: exactly halfway, so 9,520.", say="“Where is 9,515 on the line?”", ell="Choral: “Halfway goes to the next multiple.”", tier2="Point to the red mark.",
        watch="Answering 9,510. Response: “Halfway goes to the next 10.”"),
    _gd(point="9,515 to the nearest 1,000 is 10,000.", say="“9,000 or 10,000? Halfway is 9,500.”", ell="Frame: “9,515 is closer to ___.”", tier2="Forced choice: 9,000 or 10,000.",
        watch="Writing 9,1000 or 1,000. Response: “The next thousand after 9,000 is 10,000.”"),
    _gd(point="Which column? 10 → ones, 100 → tens, 1,000 → hundreds.", say="“Which column do we check for the nearest 100?”",
        student="“I look at the tens column because I am rounding to the nearest 100.”", ell="Partner A says the column, partner B rounds.", tier2="Give a place value chart to underline.",
        watch="Checking the same column each time. Response: “Check the column after the one you round to.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="3,452 to the nearest 10 is 3,450.", steps="1. The two tens: 3,450 and 3,460. 2. Before or after the red halfway? 3. Before: 3,450.", tell="“Only the tens and ones change.”",
        ell="Frame: “3,452 rounds to ___.”", tier2="Count the jumps each way.", watch="Writing 3,500. Response: “Nearest 10, not 100.”"),
    _gd(point="7,329 to the nearest 100 is 7,300.", steps="1. The two hundreds: 7,300 and 7,400. 2. Halfway is 7,350. 3. 7,329 is before halfway: 7,300.", tell="“Check the tens digit: 2.”",
        ell="Point to the closer end and say it.", tier2="Underline the tens digit.", watch="Writing 7,330 (nearest 10). Response: “Nearest 100: does your answer end in 00?”"),
    _gd(point="6,700 to the nearest 1,000 is 7,000.", steps="1. The two thousands: 6,000 and 7,000. 2. Halfway is 6,500. 3. After: 7,000.", tell="“Check the hundreds digit: 7.”",
        ell="Frame: “6,700 is closer to ___.”", tier2="Forced choice: 6,000 or 7,000.", watch="Writing 6,000. Response: “6,700 is past 6,500.”"),
    _gd(point="★★ The same answer at every place is fine: 2,004 → 2,000.", steps="1. Nearest 10: check the ones (4). 2. Nearest 100: the tens (0). 3. Nearest 1,000: the hundreds (0).",
        tell="“The answers can all be the same.”", ell="Frame: “I look at the ___ column.”", tier2="Draw the three lines.", watch="Changing an answer because it looks the same. Response: “Check each line.”"),
    _gd(point="★★ Pick the right column each time.", steps="1. Read the place. 2. Underline the column after it. 3. Less than 5: back. 5 or more: on.", tell="“8,962 to the nearest 100: look at the 6.”",
        ell="Say the place aloud before each one.", tier2="Give a place value chart.", watch="8,962 → 8,900. Response: “The tens digit is 6: the next hundred.”"),
    _gd(point="★★ The range that rounds to 5,000: 4,500 to 5,499.", steps="1. Halfway below 5,000 is 4,500. 2. Halfway above is 5,500 (goes to 6,000). 3. Circle numbers from 4,500 to 5,499.",
        tell="“Numbers below and above 5,000 can round to it.”", ell="Say: “___ rounds to ___.”", tier2="Draw 4,000 to 6,000 with both halfway marks.",
        watch="Circling 5,500. Response: “5,500 is halfway: it goes to 6,000.”"),
    _gd(point="★★★ Always start from the original number.", steps="1. Ignore Fatima's 4,550. 2. 4,549 is between 4,500 and 4,600. 3. Before 4,550: 4,500.", tell="“Round the number you were given, once.”",
        student="“No. 4,549 is closer to 4,500.”", ell="Frame: “Fatima is wrong because ___.”", tier2="Show 4,549 on the 4,500 to 4,600 line.",
        watch="Agreeing with Fatima. Response: “Is 4,549 before or after 4,550?”", reveals="Avoids double rounding."),
    _gd(point="★★★ Two conditions: 2,550 to 2,649 also round to 3,000.", steps="1. Rounds to 2,600: 2,550 to 2,649. 2. Check each rounds to 3,000. 3. Pick one.", tell="“Check your number both ways.”",
        ell="Frame: “It could be ___ because ___.”", tier2="Give a 2,500 to 2,700 line.", watch="Choosing 2,600 only, or 3,000. Response: “Many numbers work. Check yours.”",
        reveals="Reasons about ranges. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="7,126 to the nearest 10 is 7,130.", ell="Read the question aloud.", tier2="Allow a number line.", watch="7,100. Response: “Nearest 10: check the ones.”",
        reveals="Checks the ones column."),
    _gd(point="4,996 → 5,000; 2,006 → 2,000.", ell="Frame: “I look at the ___ column.”", tier2="Allow a place value chart.", watch="4,996 → 4,900. Response: “The tens digit is 9.”",
        reveals="Picks the right column. Students who miss it need the instructional assistant pre-teach."),
]): p["guide"] = g

# ---------- Year build upgrade (yb12, 24 Nov rules): spaced 4-box warm-up, student line, Introduce / How to do it /
# Tools on every note. The notes above stay; upgrade() adds the new parts in the _gd format.
from lessons import coins_svg
from defs._yb12 import upgrade_all, polygon


def _nl(v, lo, hi):
    return [{"k": "numberline", "from": lo, "to": hi, "step": (hi - lo) // 10, "labels": [lo, (lo + hi) // 2, hi], "marks": [v]}]


L["warm_domains"] = ["Multiply", "Time", "Shapes", "Money"]
L["warm4"] = [
    dict(q='<p class="big">8 × 6 =</p>', a="48", slide="8 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Write the time.<div class="vis">{svg.clock(7, 15, r=70)}</div><p class="frame">{BOX} : {BOX}</p>', a="7:15 (quarter past 7)",
         slide="Write the time.", strand="Time", when="last term", calc=False),
    dict(q=f'Count the sides in all.<div class="vis">{polygon(5, r=44)}{polygon(8, r=44)}</div><p class="frame">{BOX} sides</p>', a="13 sides (5 + 8)",
         slide="A pentagon and an octagon. How many sides in all? ___ sides", strand="Geometry", when="last month", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([100, 50, 25, 5], grade="Grade 3")}</div><p class="frame">QR {BOX} and {BOX} dh</p>', a="QR 1 and 80 dh",
         slide="Find the total: QR 1, 50 dh, 25 dh and 5 dh. QR ___ and ___ dh", strand="Money", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will round 4-digit numbers to the nearest 10, 100 or 1,000. We check a different digit each time."
L["guide"]["Warm-up"] = "<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, time, shapes, money.</p>"
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a clock, shape cards and play money (QR 1 note, coins) ready.")
L["learn_guide"] = L["learn_guide"].replace("<h4>Teaching point</h4>", "<h4>Introduce</h4><p>In this part we learn which digit to check for each kind of rounding.</p><h4>Teaching point</h4>", 1)
S10 = ["Find the 2 multiples of 10.", "Check the ones digit: 0 to 4 back, 5 to 9 on.", "Write the closer multiple."]
S100 = ["Find the 2 multiples of 100.", "Check the tens digit: 0 to 4 back, 5 to 9 on.", "Write the closer multiple."]
S1000 = ["Find the 2 multiples of 1,000.", "Check the hundreds digit: 0 to 4 back, 5 to 9 on.", "Write the closer multiple."]
SALL = ["Nearest 10: check the ones.", "Nearest 100: check the tens.", "Nearest 1,000: check the hundreds.", "Write each answer."]
upgrade_all(L, "prereq", [
    ("In this problem we find the thousand after 2,478.", ["2,478 has 2 thousands.", "The next thousand is 3,000.", "Write 3,000."], _nl(2478, 2000, 3000)),
    ("In this problem we round 628 to the nearest 10.", S10, _nl(628, 620, 630)),
    ("In this problem we find the hundreds digit.", ["Say the number: 3,851.", "Thousands, hundreds, tens, ones.", "The hundreds digit is 8."], [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3851}]),
])
upgrade_all(L, "ido", [
    ("In this problem we round 2,478 to the nearest 10.", S10, _nl(2478, 2470, 2480) + [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2478}]),
    ("In this problem we round the same number to the nearest 100.", S100, _nl(2478, 2400, 2500)),
    ("In this problem we round the same number to the nearest 1,000.", S1000, _nl(2478, 2000, 3000)),
])
upgrade_all(L, "wedo", [
    ("In this problem we round 9,515 to the nearest 100.", S100, _nl(9515, 9500, 9600)),
    ("In this problem we round 9,515 to the nearest 10.", S10, _nl(9515, 9510, 9520)),
    ("In this problem we round 9,515 to the nearest 1,000.", S1000, _nl(9515, 9000, 10000)),
    ("In this problem we round 3,851 three ways.", SALL, [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3851}] + _nl(3851, 3000, 4000)),
])
upgrade_all(L, "youdo", [
    ("In this problem we round 3,452 to the nearest 10.", None, _nl(3452, 3450, 3460)),
    ("In this problem we round 7,329 to the nearest 100.", None, _nl(7329, 7300, 7400)),
    ("In this problem we round 6,700 to the nearest 1,000.", None, _nl(6700, 6000, 7000)),
    ("In this problem we round 2,004 three ways.", None, [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2004}] + _nl(2004, 2000, 2010)),
    ("In this problem we round 3 numbers.", None, _nl(8962, 8900, 9000) + _nl(1705, 1000, 2000) + _nl(7511, 7000, 8000)),
    ("In this problem we find the numbers that round to 5,000.", None, [{"k": "numberline", "from": 4000, "to": 6000, "step": 500, "labels": "all", "marks": [4499, 4500, 4950, 5050, 5499, 5500]}]),
    ("In this problem we check Fatima. Fatima rounds twice.", None, _nl(4549, 4500, 4600)),
    ("In this problem we find a number that rounds to 2,600 and to 3,000.", None, [{"k": "numberline", "from": 2500, "to": 2700, "step": 50, "labels": "all"}]),
])
upgrade_all(L, "exit", [
    ("In this problem we round 7,126 to the nearest 10.", S10, _nl(7126, 7120, 7130)),
    ("In this problem we round 4,996 and 2,006.", ["4,996 to the nearest 100: check the tens: 9.", "It rounds to 5,000.", "2,006 to the nearest 1,000: check the hundreds: 0.", "It rounds to 2,000."], _nl(4996, 4900, 5000) + _nl(2006, 2000, 3000)),
])


# ---------- Visual / concrete support card for every problem (26 Nov); _gd(support=...) returns only the card ----------
NL = lambda v, lo, hi: _nl(v, lo, hi)[0]
PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_SUP = {
    "prereq": [
        S(["Build 2,478 with place value counters: 2 thousands, 4 hundreds, 7 tens, 8 ones.", "Count the thousands: 2. One more thousand is 3,000."],
          ["Draw a line from 2,000 to 3,000.", "Mark 2,478 on it. Read the two ends."],
          "“2,478 has 2 thousands. It is more than 2,000 and less than 3,000.”", "Try 478: between 400 and 500.",
          [NL(2478, 2000, 3000), PV(2478)]),
        S(["Build 628 with base 10 blocks.", "Is it nearer 62 tens or 63 tens? Add 2 ones: 63 tens = 630."],
          ["Draw a line from 620 to 630 with halfway 625.", "Mark 628. It is after halfway: 630."],
          "“628 is between 620 and 630. It is closer to 630.”", "Try 23 to the nearest 10 first.",
          [NL(628, 620, 630)]),
        S(["Write 3,851 on cards in a place value chart.", "Point to each place: thousands, hundreds, tens, ones."],
          ["Draw Th | H | T | O. Write one digit in each column.", "Read the H column: 8."],
          "“The place tells the value. The 8 is in the hundreds place: 800.”", "Find the tens digit too: 5.",
          [PV(3851)]),
    ],
    "ido": [
        S(["Build 2,478 with counters.", "Make 2,470 and 2,480. Which needs fewer counters moved? 2,480."],
          ["Draw 2,470 to 2,480 with halfway 2,475.", "Mark 2,478: after halfway."],
          "“Nearest 10: the multiples of 10 either side. 2,478 is 2 away from 2,480 and 8 away from 2,470.”", "Count the jumps each way on the line.",
          [NL(2478, 2470, 2480), PV(2478)]),
        S(["Show 2,478 on a 2,400 to 2,500 line made of 10 sticky notes (each 10).", "Count the notes to each end: 2 and 8."],
          ["Draw 2,400 to 2,500 with halfway 2,450.", "Mark 2,478: after halfway."],
          "“Nearest 100: 2,400 or 2,500. The tens digit 7 is after halfway.”", "Round 478 to the nearest 100 first.",
          [NL(2478, 2400, 2500), PV(2478)]),
        S(["Walk a floor line from 2,000 to 3,000, one step per 100.", "Stop at 2,478 (just before the 5th step). Which end is closer?"],
          ["Draw 2,000 to 3,000 with halfway 2,500.", "Mark 2,478: before halfway."],
          "“Nearest 1,000: 2,000 or 3,000. 2,478 is before 2,500, so 2,000.”", "Ask: “What changed from the last problem?”",
          [NL(2478, 2000, 3000), PV(2478)]),
    ],
    "wedo": [
        S(["Build 9,515 with counters.", "Cover the tens and ones: 9,500. The next hundred: 9,600.", "Look at the tens: 1 ten. Back to 9,500."],
          ["Draw 9,500 to 9,600 with halfway 9,550.", "Mark 9,515: before halfway."],
          "“Nearest 100: check the tens. 1 ten is less than 5 tens.”", "Forced choice: 9,500 or 9,600?",
          [NL(9515, 9500, 9600), PV(9515)]),
        S(["Use 10 counters in a row from 9,510 to 9,520.", "9,515 is the 5th: exactly in the middle."],
          ["Draw 9,510 to 9,520. Mark 9,515 on the red halfway line.", "Halfway goes to the next 10: 9,520."],
          "“5 ones is halfway. Halfway rounds to the next multiple.”", "Try 45 to the nearest 10 first.",
          [NL(9515, 9510, 9520)]),
        S(["Show 9,515 with counters: 9 thousands and 5 hundreds.", "The next thousand after 9,000 is 10,000."],
          ["Draw 9,000 to 10,000 with halfway 9,500.", "Mark 9,515: just after halfway."],
          "“5 hundreds is halfway or more, so the next thousand: 10,000.”", "Count in thousands: 8,000, 9,000, 10,000.",
          [NL(9515, 9000, 10000), PV(9515)]),
        S(["Write 3,851 in a place value chart.", "Put a finger on the column after the place you round to.", "Round 3 times."],
          ["Draw 3 lines: 3,850 to 3,860, 3,800 to 3,900, 3,000 to 4,000.", "Mark 3,851 on each."],
          "“Each place has its own line. Check the column after the one you round to.”", "Partner A says the column, partner B rounds.",
          [PV(3851), NL(3851, 3800, 3900)]),
    ],
    "youdo": [
        S(["Build 3,452 with counters.", "Look at the ones: 2. Less than 5: stay at 3,450."],
          ["Mark 3,452 on the 3,450 to 3,460 line.", "It is before halfway: 3,450."],
          "“2 ones is less than halfway. 3,452 is closer to 3,450.”", "Count the jumps to each end: 2 and 8.",
          [NL(3452, 3450, 3460)]),
        S(["Build 7,329 with counters.", "Look at the tens: 2. Less than 5: 7,300."],
          ["Mark 7,329 on the 7,300 to 7,400 line.", "It is before 7,350: 7,300."],
          "“Nearest 100: check the tens. 2 tens is less than 5 tens.”", "Round 329 to the nearest 100 first.",
          [NL(7329, 7300, 7400), PV(7329)]),
        S(["Build 6,700 with counters.", "Look at the hundreds: 7. 5 or more: 7,000."],
          ["Mark 6,700 on the 6,000 to 7,000 line.", "It is after 6,500: 7,000."],
          "“Nearest 1,000: check the hundreds. 7 hundreds is past halfway.”", "Round 700 to the nearest 1,000 first.",
          [NL(6700, 6000, 7000), PV(6700)]),
        S(["Write 2,004 in a place value chart.", "Check the ones (4), the tens (0), the hundreds (0).", "Each time it stays at 2,000."],
          ["Draw 2,000 to 2,010, 2,000 to 2,100, 2,000 to 3,000.", "2,004 is before halfway on each line."],
          "“2,004 is very close to 2,000, so every answer is 2,000.”", "Ask: “Can the answers be the same?”",
          [PV(2004), NL(2004, 2000, 2010)]),
        S(["Write each number in a place value chart.", "Underline the column after the place: tens for 8,962, hundreds for 1,705 and 7,511."],
          ["Mark each number on its own line.", "Choose the closer end each time."],
          "“First say the place. Then check the column after it.”", "Do 8,962 alone first.",
          [NL(8962, 8900, 9000), NL(1705, 1000, 2000), NL(7511, 7000, 8000)]),
        S(["Write the 6 numbers on cards.", "Put each card on a floor line from 4,000 to 6,000.", "Keep the cards between 4,500 and 5,499."],
          ["Draw 4,000 to 6,000 with halfway marks 4,500 and 5,500.", "Shade from 4,500 up to just before 5,500."],
          "“Numbers on both sides of 5,000 round to 5,000. 4,500 is halfway, so it goes on to 5,000; 5,500 goes on to 6,000.”", "Check 4,499 and 4,500 first.",
          [{"k": "numberline", "from": 4000, "to": 6000, "step": 500, "labels": "all", "marks": [4499, 4500, 4950, 5050, 5499, 5500]}]),
        S(["Show 4,549 with counters.", "Look at the tens: 4. Less than 5: 4,500.", "Do not round 4,550 again."],
          ["Mark 4,549 on the 4,500 to 4,600 line.", "It is just before 4,550: 4,500."],
          "“We round the number we are given, one time.”", "Compare: 4,549 and 4,550. Which is before halfway?",
          [NL(4549, 4500, 4600), PV(4549)]),
        S(["Write number cards 2,500 to 2,700 in 50s.", "Check a card: does it round to 2,600? To 3,000?"],
          ["Draw 2,500 to 2,700. Shade 2,550 to 2,649.", "Pick any number in the shaded part."],
          "“Many numbers work. Check your number both ways.”", "Start with 2,600: check it.",
          [{"k": "numberline", "from": 2500, "to": 2700, "step": 50, "labels": "all", "marks": [2550, 2600]}]),
    ],
    "exit": [
        S(["Build 7,126 with counters.", "Look at the ones: 6. 5 or more: 7,130."],
          ["Mark 7,126 on the 7,120 to 7,130 line.", "It is after 7,125: 7,130."],
          "“Nearest 10: check the ones. 6 ones is past halfway.”", "Count the jumps to each end: 6 and 4.",
          [NL(7126, 7120, 7130)]),
        S(["Write 4,996 and 2,006 in place value charts.", "4,996: check the tens (9): 5,000. 2,006: check the hundreds (0): 2,000."],
          ["Mark 4,996 on 4,900 to 5,000.", "Mark 2,006 on 2,000 to 3,000."],
          "“Say the place, then check the column after it.”", "Do each number alone.",
          [NL(4996, 4900, 5000), NL(2006, 2000, 3000)]),
    ],
}
for _k, _sl in _SUP.items():
    assert len(_sl) == len(L[_k]), _k
    for _p, _s in zip(L[_k], _sl): _p["guide"] += _gd(support=_s)

# ---------- Warm-up teacher wording and tools, one per warm4 box (26 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we multiply: 8 × 6.",
        steps=["8 × 6 is 8 groups of 6, or 6 groups of 8.", "Count in 8s: 8, 16, 24, 32, 40, 48.", "Write 48."],
        tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        point="We know the 8 times table: 6 × 8 = 48, so 8 × 6 = 48.",
        ell="Frame: “8 × 6 = ___.”", tier2="Count in 8s on the fingers.",
        watch="Writing 14 (adding). Response: “Multiply: equal groups, not 8 + 6.”",
        support=dict(concrete=["Make 6 groups of 8 counters.", "Count in 8s: 8, 16, 24, 32, 40, 48."],
                     visual=["Draw an array: 6 rows of 8 dots.", "Count each row in 8s."],
                     say="“8 × 6 and 6 × 8 are the same array turned. Both are 48.”", ideas="Start from 5 × 8 = 40, add one more 8.",
                     tools=[{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}])),
    _gd(intro="In this box we write the time on the clock.",
        steps=["The short hand is just past 7: the hour is 7.", "The long hand is on the 3: 15 minutes.", "Write 7:15."],
        tools=[{"k": "clock", "time": "7:15"}],
        point="The long hand counts minutes in 5s: on the 3 it is 15 minutes past, a quarter past 7.",
        ell="Frame: “It is ___ : ___.” Say: “quarter past 7.”", tier2="Count in 5s from 12 to the long hand.",
        watch="Writing 3:07. Response: “The short hand is the hour. The long hand is the minutes.”",
        support=dict(concrete=["Use a clock with hands. Set 7:00.", "Move the long hand to the 3, counting 5, 10, 15."],
                     visual=["Write 5, 10, 15 by the 1, 2, 3 on the clock.", "Stop at the long hand: 15."],
                     say="“The long hand on the 3 is a quarter of the way around: 15 minutes.”", ideas="Read 7:30 and 7:45 on the same clock.",
                     tools=[{"k": "clock", "time": "7:15"}])),
    _gd(intro="In this box we count the sides of 2 shapes.",
        steps=["Count the sides of the pentagon: 5.", "Count the sides of the octagon: 8.", "Add: 5 + 8 = 13."],
        tools=[{"k": "shapes2d", "shapes": ["pentagon", "octagon"], "show": ["sides"]}],
        point="A pentagon has 5 sides and an octagon has 8. The total is 13.",
        ell="Frame: “The pentagon has ___ sides. The octagon has ___ sides.”", tier2="Dot each side as you count it.",
        watch="Writing 12 or 14 (counting a side twice or missing one). Response: “Mark the first side. Stop when you are back.”",
        support=dict(concrete=["Build each shape with straws.", "Count the straws: 5 and 8. Put them together: 13."],
                     visual=["Number the sides of each shape.", "Add the two last numbers: 5 + 8."],
                     say="“Each straight edge is one side. Count each shape, then add.”", ideas="Count the sides of one shape at a time.",
                     tools=[{"k": "shapes2d", "shapes": ["pentagon", "octagon"], "show": ["sides"]}])),
    _gd(intro="In this box we find the total: QR 1, 0.50, 0.25 and 0.05.",
        steps=["Start with QR 1.", "Count on 0.50: QR 1.50.", "Count on 0.25: QR 1.75.", "Count on 0.05: QR 1.80."],
        tools=[{"k": "coins", "coins": [100, 50, 25, 5], "price": "QR 1.80"}],
        point="Start with the biggest value and count on. 100 dirhams make QR 1.",
        ell="Frame: “The total is QR ___.”", tier2="Touch each coin as you count on.",
        watch="Writing QR 4 (counting the coins). Response: “Read the value on each coin.”",
        support=dict(concrete=["Lay out play money: QR 1, 0.50, 0.25, 0.05.", "Count on from the biggest: 1, 1.50, 1.75, 1.80."],
                     visual=["Draw the coins in a row, biggest first.", "Write the running total under each one."],
                     say="“Count the value of each coin, not how many coins.”", ideas="First add only QR 1 and 0.50.",
                     tools=[{"k": "coins", "coins": [100, 50, 25, 5], "price": "QR 1.80"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [6]}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "clock", "time": "7:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "shapes2d", "shapes": ["pentagon", "octagon"], "show": ["sides"]}, {"k": "geoboard", "size": 10, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]], [[6, 0], [8, 0], [9, 1], [9, 3], [8, 4], [6, 4], [5, 3], [5, 1]]], "show": ["sides", "angles"]}],
        [{"k": "coins", "coins": [100, 50, 25, 5], "price": "QR 1 and 80 dh"}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"], [175, 180, "+5"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": [2000, 2500, 3000], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2000, "to": 3000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2478}],
        [{"k": "numberline", "from": 620, "to": 630, "step": 1, "labels": [620, 625, 630], "marks": [628]}, {"k": "zoomline", "n": 628, "from": 620, "to": 630, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 628}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3851}, {"k": "base10", "a": 3851, "op": "show", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 3851, "split": True}],
    ],
    "ido": [
        [{"k": "numberline", "from": 2470, "to": 2480, "step": 1, "labels": [2470, 2475, 2480], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2470, "to": 2480, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2478}],
        [{"k": "numberline", "from": 2400, "to": 2500, "step": 10, "labels": [2400, 2450, 2500], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2400, "to": 2500, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2478}],
        [{"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": [2000, 2500, 3000], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2000, "to": 3000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2478}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 9500, "to": 9600, "step": 10, "labels": [9500, 9550, 9600], "marks": [9515]}, {"k": "zoomline", "n": 9515, "from": 9500, "to": 9600, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 9515}],
        [{"k": "numberline", "from": 9510, "to": 9520, "step": 1, "labels": [9510, 9515, 9520], "marks": [9515]}, {"k": "zoomline", "n": 9515, "from": 9510, "to": 9520, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 9515}],
        [{"k": "numberline", "from": 9000, "to": 10000, "step": 100, "labels": [9000, 9500, 10000], "marks": [9515]}, {"k": "zoomline", "n": 9515, "from": 9000, "to": 10000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 9515}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3851}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": [3000, 3500, 4000], "marks": [3851]}, {"k": "zoomline", "n": 3851, "from": 3000, "to": 4000, "showHalf": True}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 3450, "to": 3460, "step": 1, "labels": [3450, 3455, 3460], "marks": [3452]}, {"k": "zoomline", "n": 3452, "from": 3450, "to": 3460, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}],
        [{"k": "numberline", "from": 7300, "to": 7400, "step": 10, "labels": [7300, 7350, 7400], "marks": [7329]}, {"k": "zoomline", "n": 7329, "from": 7300, "to": 7400, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7329}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6700]}, {"k": "zoomline", "n": 6700, "from": 6000, "to": 7000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6700}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2004}, {"k": "numberline", "from": 2000, "to": 2010, "step": 1, "labels": [2000, 2005, 2010], "marks": [2004]}, {"k": "zoomline", "n": 2004, "from": 2000, "to": 2010, "showHalf": True}],
        [{"k": "numberline", "from": 8900, "to": 9000, "step": 10, "labels": [8900, 8950, 9000], "marks": [8962]}, {"k": "zoomline", "n": 8962, "from": 8900, "to": 9000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 8962}],
        [{"k": "numberline", "from": 4000, "to": 6000, "step": 500, "labels": "all", "marks": [4499, 4500, 4950, 5050, 5499, 5500]}, {"k": "zoomline", "n": 4499, "from": 4000, "to": 6000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4499}],
        [{"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": [4500, 4550, 4600], "marks": [4549]}, {"k": "zoomline", "n": 4549, "from": 4500, "to": 4600, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4549}],
        [{"k": "numberline", "from": 2500, "to": 2700, "step": 50, "labels": "all"}, {"k": "zoomline", "n": 2550, "from": 2500, "to": 2700, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2550}],
    ],
    "exit": [
        [{"k": "numberline", "from": 7120, "to": 7130, "step": 1, "labels": [7120, 7125, 7130], "marks": [7126]}, {"k": "zoomline", "n": 7126, "from": 7120, "to": 7130, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7126}],
        [{"k": "numberline", "from": 4900, "to": 5000, "step": 10, "labels": [4900, 4950, 5000], "marks": [4996]}, {"k": "zoomline", "n": 4996, "from": 4900, "to": 5000, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4996}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 8, "total": 48}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "clock", "time": "7:15"}, {"k": "clock", "time": "7:15"}),
        ({"k": "geoboard", "size": 10, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]], [[6, 0], [8, 0], [9, 1], [9, 3], [8, 4], [6, 4], [5, 3], [5, 1]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["pentagon", "octagon"], "show": ["sides"]}),
        ({"k": "coins", "coins": [100, 50, 25, 5], "price": "QR 1 and 80 dh"}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"], [175, 180, "+5"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2478}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": [2000, 2500, 3000], "marks": [2478]}),
        ({"k": "base10", "a": 628, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 620, "to": 630, "step": 1, "labels": [620, 625, 630], "marks": [628]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3851}, {"k": "base10", "a": 3851, "op": "show", "cols": ["Th", "H", "T", "O"]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 2470, "to": 2480, "step": 1, "labels": [2470, 2475, 2480], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2470, "to": 2480, "showHalf": True}),
        ({"k": "numberline", "from": 2400, "to": 2500, "step": 10, "labels": [2400, 2450, 2500], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2400, "to": 2500, "showHalf": True}),
        ({"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": [2000, 2500, 3000], "marks": [2478]}, {"k": "zoomline", "n": 2478, "from": 2000, "to": 3000, "showHalf": True}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 9500, "to": 9600, "step": 10, "labels": [9500, 9550, 9600], "marks": [9515]}, {"k": "zoomline", "n": 9515, "from": 9500, "to": 9600, "showHalf": True}),
        ({"k": "numberline", "from": 9510, "to": 9520, "step": 1, "labels": [9510, 9515, 9520], "marks": [9515]}, {"k": "numberline", "from": 9510, "to": 9520, "step": 1, "labels": [9510, 9515, 9520], "marks": [9515]}),
        ({"k": "numberline", "from": 9000, "to": 10000, "step": 100, "labels": [9000, 9500, 10000], "marks": [9515]}, {"k": "zoomline", "n": 9515, "from": 9000, "to": 10000, "showHalf": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3851}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": [3000, 3500, 4000], "marks": [3851]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 3450, "to": 3460, "step": 1, "labels": [3450, 3455, 3460], "marks": [3452]}, {"k": "numberline", "from": 3450, "to": 3460, "step": 1, "labels": [3450, 3455, 3460], "marks": [3452]}),
        ({"k": "numberline", "from": 7300, "to": 7400, "step": 10, "labels": [7300, 7350, 7400], "marks": [7329]}, {"k": "numberline", "from": 7300, "to": 7400, "step": 10, "labels": [7300, 7350, 7400], "marks": [7329]}),
        ({"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6700]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6700]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2004}, {"k": "numberline", "from": 2000, "to": 2010, "step": 1, "labels": [2000, 2005, 2010], "marks": [2004]}),
        ({"k": "numberline", "from": 8900, "to": 9000, "step": 10, "labels": [8900, 8950, 9000], "marks": [8962]}, {"k": "numberline", "from": 8900, "to": 9000, "step": 10, "labels": [8900, 8950, 9000], "marks": [8962]}),
        ({"k": "numberline", "from": 4000, "to": 6000, "step": 500, "labels": "all", "marks": [4499, 4500, 4950, 5050, 5499, 5500]}, {"k": "zoomline", "n": 4499, "from": 4000, "to": 6000, "showHalf": True}),
        ({"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": [4500, 4550, 4600], "marks": [4549]}, {"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": [4500, 4550, 4600], "marks": [4549]}),
        ({"k": "numberline", "from": 2500, "to": 2700, "step": 50, "labels": "all", "marks": [2550, 2600]}, {"k": "zoomline", "n": 2550, "from": 2500, "to": 2700, "showHalf": True}),
    ],
    "exit": [
        ({"k": "numberline", "from": 7120, "to": 7130, "step": 1, "labels": [7120, 7125, 7130], "marks": [7126]}, {"k": "numberline", "from": 7120, "to": 7130, "step": 1, "labels": [7120, 7125, 7130], "marks": [7126]}),
        ({"k": "numberline", "from": 4900, "to": 5000, "step": 10, "labels": [4900, 4950, 5000], "marks": [4996]}, {"k": "zoomline", "n": 4996, "from": 4900, "to": 5000, "showHalf": True}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the two multiples of 10 and halfway are found; students write the rounded number
add_problem(L, "wedo", dict(wide=True, prompt="Round 5,836 to the nearest 10.", svg=rline(5830, 5840, 10, value=5836, labels=[5830, 5835, 5840]),
                            work=f'<p class="frame">5,836 is between 5,830 and 5,840. It is after halfway. 5,836 rounds to {BOX}</p>', a="5,840",
                            notes="Partly worked: the two multiples of 10 and halfway are found. Students write the closer multiple."),
            dict(intro="In this problem we finish the last step.", point="Nearest 10: check the ones. 5,836 is after the red halfway mark, 5,835, so it is closer to 5,840.",
                 steps=["Read the line together: 5,836 is between 5,830 and 5,840.", "It is after halfway.", "Students write 5,840."],
                 say="“5,836 is between 5,830 and 5,840. It is after halfway. Which multiple of 10 is closer?”", student="“5,836 rounded to the nearest 10 is 5,840.”",
                 ell="Frame: “5,836 rounds to ___.”", tier2="Underline the ones digit, 6, in a place value chart.",
                 watch="Writing 5,800 or 6,000 (wrong place). Response: “Nearest 10: which tens is it between?”",
                 stuck="Reteach the prerequisite: round a 2-digit number to the nearest 10. Round 36 on a 30 to 40 line, then put 5,8 back in front.",
                 tools=_nl(5836, 5830, 5840) + [PV(5836)]),
            S(["Build 5,836 with place value counters.", "Look at the ones: 6. 5 or more: 5,840."], ["Mark 5,836 on the 5,830 to 5,840 line.", "It is after 5,835: 5,840."],
              "“Nearest 10: check the ones. 6 ones is past halfway.”", "Count the jumps to each end: 6 and 4.", [NL(5836, 5830, 5840), PV(5836)]),
            best=[{"k": "numberline", "from": 5830, "to": 5840, "step": 1, "labels": [5830, 5835, 5840], "marks": [5836]}, {"k": "zoomline", "n": 5836, "from": 5830, "to": 5840, "showHalf": True, "round": "10"},
                  {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5836}],
            tools=({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5836}, {"k": "numberline", "from": 5830, "to": 5840, "step": 1, "labels": [5830, 5835, 5840], "marks": [5836]}), at=0)
_B = "Reteach the prerequisite: the two multiples either side. Count on a line in 10s, 100s or 1,000s and stop before and after the number."
_C = "Reteach the prerequisite: the column to check. Write the number in a Th | H | T | O chart and put a finger on the column after the place you round to."
_H = "Reteach the prerequisite: halfway. On a 0 to 10 line, 5 is in the middle. Halfway goes to the next multiple."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: round a 2-digit number to the nearest 10. Round 28 on a 20 to 30 line."),
               (None, "Reteach the prerequisite: the places. Write 3,851 in a Th | H | T | O chart and read each column name.")],
    "ido": [(None, _B), (None, _C), (None, _C)],
    "wedo": [(None, None), (None, _C), (None, _H), (None, _B), (None, _C)],
    "youdo": [(None, _B), (None, _C), (None, _C), (None, _C), (None, _C), (None, _H),
              (None, "Reteach the prerequisite: round once, from the number you are given. Mark 4,549 and 4,550 on a 4,500 to 4,600 line."), (None, _H)],
    "exit": [("“Read it yourself. Nearest 10: check the ones.”", _C), ("“Read it yourself. Say the place, then check the column after it.”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Round on a number line" problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits (the wide 9,515 line takes half a page)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
