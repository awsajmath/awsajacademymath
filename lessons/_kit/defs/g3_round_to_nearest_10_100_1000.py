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
    return f'<p class="frame">nearest 10: {BOX} &nbsp; nearest 100: {BOX} &nbsp; nearest 1,000: {BOX}</p>'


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
        dict(prompt="Round 9,515 to the nearest 1,000.", svg=half(9000, 10000, 9515), work=RS(9515), a="10,000",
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
        dict(stars=3, prompt="Eva rounds 4,549 to 4,550, then to 4,600. Is 4,549 to the nearest 100 really 4,600?",
             work=yes_no() + RS(4549, 100), a="No. Always start from the number: 4,549 is closer to 4,500."),
        dict(stars=3, prompt="A number rounds to 2,600 (nearest 100) and to 3,000 (nearest 1,000). What could it be?",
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
<div class="dnm"><b>Gate:</b> if a student cannot find the two multiples a number lies between, stay here. Run the WR TA Pre-teach: 18 on a 10 to 20 line, then 230 on a 200 to 300 line.</div>""",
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
        stuck="Gate: run the TA pre-teach (18 on 10 to 20, 230 on 200 to 300)."),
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
    _gd(point="★★★ Always start from the original number.", steps="1. Ignore Eva's 4,550. 2. 4,549 is between 4,500 and 4,600. 3. Before 4,550: 4,500.", tell="“Round the number you were given, once.”",
        student="“No. 4,549 is closer to 4,500.”", ell="Frame: “Eva is wrong because ___.”", tier2="Show 4,549 on the 4,500 to 4,600 line.",
        watch="Agreeing with Eva. Response: “Is 4,549 before or after 4,550?”", reveals="Avoids double rounding."),
    _gd(point="★★★ Two conditions: 2,550 to 2,649 also round to 3,000.", steps="1. Rounds to 2,600: 2,550 to 2,649. 2. Check each rounds to 3,000. 3. Pick one.", tell="“Test your number both ways.”",
        ell="Frame: “It could be ___ because ___.”", tier2="Give a 2,500 to 2,700 line.", watch="Choosing 2,600 only, or 3,000. Response: “Many numbers work. Test yours.”",
        reveals="Reasons about ranges. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="7,126 to the nearest 10 is 7,130.", ell="Read the question aloud.", tier2="Allow a number line.", watch="7,100. Response: “Nearest 10: check the ones.”",
        reveals="Checks the ones column."),
    _gd(point="4,996 → 5,000; 2,006 → 2,000.", ell="Frame: “I look at the ___ column.”", tier2="Allow a place value chart.", watch="4,996 → 4,900. Response: “The tens digit is 9.”",
        reveals="Picks the right column. Students who miss it need the TA pre-teach."),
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
         slide="Write the time. (The clock shows quarter past 7.)", strand="Time", when="last term", calc=False),
    dict(q=f'Count the sides in all.<div class="vis">{polygon(5, r=44)}{polygon(8, r=44)}</div><p class="frame">{BOX} sides</p>', a="13 sides (5 + 8)",
         slide="A pentagon and an octagon. How many sides in all? ___ sides", strand="Geometry", when="last month", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([100, 50, 25, 5], grade="Grade 3")}</div><p class="frame">QR {BOX}</p>', a="QR 1.80",
         slide="Find the total: QR 1, 0.50, 0.25 and 0.05. QR ___", strand="Money", when="last week", calc=False),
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
    ("In this problem we round 2,004 three ways.", None, [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2004}]),
    ("In this problem we round 3 numbers.", None, _nl(8962, 8900, 9000) + _nl(7511, 7000, 8000)),
    ("In this problem we find the numbers that round to 5,000.", None, [{"k": "numberline", "from": 4000, "to": 6000, "step": 500, "labels": "all", "marks": [4499, 4500, 4950, 5050, 5499, 5500]}]),
    ("In this problem we check Eva. Eva rounds twice.", None, _nl(4549, 4500, 4600)),
    ("In this problem we find a number that rounds to 2,600 and to 3,000.", None, [{"k": "numberline", "from": 2500, "to": 2700, "step": 50, "labels": "all"}]),
])
upgrade_all(L, "exit", [
    ("In this problem we round 7,126 to the nearest 10.", S10, _nl(7126, 7120, 7130)),
    ("In this problem we round 4,996 and 2,006.", ["4,996 to the nearest 100: check the tens: 9.", "It rounds to 5,000.", "2,006 to the nearest 1,000: check the hundreds: 0.", "It rounds to 2,000."], _nl(4996, 4900, 5000)),
])
