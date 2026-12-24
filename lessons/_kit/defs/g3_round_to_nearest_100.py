"""G3 · Round to the nearest 100.
Sources: WRM Y4 Autumn Block 1 Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Rounding number lines are redrawn big and full width, with the
halfway mark (…50) a tall red line labeled 'halfway' (rline, defs/_g3_rounding.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_rounding import rline
from defs._g3_place_value import write, fmt


def RF(n):
    return f'<p class="frame">{fmt(n)} is between {BOX} and {BOX}. &nbsp; {fmt(n)} rounds to {BOX}</p>'


def RS(n):
    return f'<p class="frame">{fmt(n)} rounds to {BOX}</p>'


def half(lo, hi, v):
    return rline(lo, hi, 10, value=v, labels=[lo, (lo + hi) // 2, hi], W=440, fs=22)


L = dict(
    id="G3_Round_to_the_nearest_100", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "pv100", "pv10", "flat"],
    grade="Grade 3",
    title="Round to the nearest 100",
    ican="I can round a number to the nearest 100.",
    ccss="3.NBT.A.1",
    wrm="WRM Year 4 · Autumn Block 1 · Step 15",
    warm_domains=["Fractions", "Data", "Times", "Length"],
    warm=[
        dict(low=dict(q=f'<p class="big">3/9 + 4/9 = {SBOX}</p>', a="7/9", slide="3/9 + 4/9 = ___"),
             high=dict(q=f'<p class="big">1 − 7/10 = {SBOX}</p>', a="3/10", slide="1 − 7/10 = ___")),
        dict(low=dict(q=f'Chart: juice 14, water 9. How many more chose juice?<p class="big">{SBOX}</p>', a="5", slide="Chart: juice 14, water 9. How many more chose juice?"),
             high=dict(q=f'Chart: juice 14, water 9, milk 12. How many in all?<p class="big">{SBOX}</p>', a="35", slide="Chart: juice 14, water 9, milk 12. How many in all?")),
        dict(low=dict(q=f'<p class="big">5 × 7 = {SBOX}</p>', a="35", slide="5 × 7 = ___"),
             high=dict(q=f'<p class="big">49 ÷ 7 = {SBOX}</p>', a="7", slide="49 ÷ 7 = ___")),
        dict(low=dict(q=f'A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil?<p class="big">{SBOX} cm</p>', a="8 cm", slide="A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil? ___ cm"),
             high=dict(q=f'A desk is 76 cm. A mat is 48 cm. How much longer is the desk?<p class="big">{SBOX} cm</p>', a="28 cm", slide="A desk is 76 cm. A mat is 48 cm. How much longer is the desk? ___ cm")),
    ],
    prereq=[
        dict(q=f'<p class="big">270 is between 200 and {SBOX}</p>', a="300", slide="270 is between 200 and ___"),
        dict(q=f'What is the <b>tens</b> digit in 384?<p class="big">{SBOX}</p>', a="8", slide="What is the tens digit in 384?"),
        dict(q=f'A multiple of 100 ends in…{choices(["50", "00"])}', a="00", slide="A multiple of 100 ends in 50 or 00?"),
    ],
    intro=dict(
        vocab=[("multiple of 100", "ends in 00"), ("between", "the two either side"), ("closer", "fewer jumps away")],
        svg=rline(300, 400, 10, labels="all"),
        rule="Find the two hundreds. Halfway is …50. Tens digit 0 to 4: the hundred before. 5 to 9: the next hundred.",
        stem="___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 100 is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 130 to the nearest 100.", svg=rline(100, 200, 10, value=130), work=RS(130),
             a="130 is between 100 and 200. It is closer to 100. 130 rounds to 100.",
             notes="SAY: '130 is between 100 and 200.' Count the jumps of 10 back to 100 (3) and on to 200 (7). 'It is closer to 100. 130 rounded to the nearest 100 is 100.' Point: '130 is before the red halfway mark, 150.'"),
        dict(wide=True, prompt="Round 270 to the nearest 100.", svg=rline(200, 300, 10, value=270), work=RS(270),
             a="270 is between 200 and 300. It is closer to 300. 270 rounds to 300.",
             notes="ASK: 'Which two hundreds?' (200 and 300). 'Before or after halfway, 250?' (after). SAY: '270 is closer to 300. The tens digit is 7.'"),
        dict(wide=True, prompt="Round 138 to the nearest 100.", svg=rline(100, 200, 10, value=138, labels=[100, 150, 200]), work=RS(138),
             a="138 is between 100 and 200. It is closer to 100. 138 rounds to 100.",
             notes="THINK ALOUD: '138 is between 100 and 200. Halfway is 150. 138 is before 150, so it is closer to 100.' SAY: 'Check the tens digit: 3. Not the ones.' Watch for 140 (rounding to the nearest 10)."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 384 to the nearest 100.", svg=rline(300, 400, 10, value=384, end_boxes=True), work=RF(384),
             a="384 is between 300 and 400. It is closer to 400. 384 rounds to 400.",
             notes="ASK: 'Which two hundreds?' Partners write 300 and 400. 'Is 384 before or after 350?' (after). Choral stem: '384 rounded to the nearest 100 is 400.'"),
        dict(wide=True, prompt="Round 650 to the nearest 100.", svg=rline(600, 700, 10, value=650, end_boxes=True), work=RF(650),
             a="650 is exactly halfway. It goes to the next hundred: 700.",
             notes="ASK: 'Where is 650?' (on the red halfway mark). SAY: 'Halfway goes to the next hundred, like 75 went to 80.' Students say: '650 rounded to the nearest 100 is 700.'"),
        dict(prompt="Round 31 to the nearest 100.", svg=half(0, 100, 31), work=RS(31), a="0 (31 is closer to 0 than 100)",
             notes="ASK: 'Which two hundreds is 31 between?' (0 and 100). 'Is 0 a multiple of 100?' (yes). '31 is before 50, so it rounds to 0.'"),
        dict(prompt="Dhiyab says 523 rounded to the nearest 100 is 520. Is Dhiyab correct?", work=yes_no() + RS(523),
             a="No. 520 is the nearest 10. To the nearest 100 it is 500.",
             notes="ASK: 'Does 520 end in 00?' (no). 'So it is not a multiple of 100.' 523 is between 500 and 600, before 550: 500. Partners say: 'Dhiyab rounded to the nearest 10.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 230 to the nearest 100.", svg=half(200, 300, 230), work=RS(230), a="200"),
        dict(stars=1, prompt="Round 580 to the nearest 100.", svg=half(500, 600, 580), work=RS(580), a="600"),
        dict(stars=1, prompt="Round 750 to the nearest 100.", svg=half(700, 800, 750), work=RS(750), a="800 (halfway goes to the next hundred)"),
        dict(stars=2, wide=True, prompt="Round each number to the nearest 100.", work=f'<p class="frame">432 → {BOX} &nbsp; 167 → {BOX} &nbsp; 819 → {BOX}</p>', a="400 · 200 · 800"),
        dict(stars=2, wide=True, prompt="Round each number to the nearest 100.", work=f'<p class="frame">95 → {BOX} &nbsp; 450 → {BOX} &nbsp; 909 → {BOX}</p>', a="100 · 500 · 900"),
        dict(stars=2, prompt="A number has 6 tens and 3 ones. Write it. Round it to the nearest 100.", work=f'<p class="frame">The number is {BOX}</p>' + f'<p class="frame">It rounds to {BOX}</p>',
             a="63. 63 rounds to 100."),   # off-grade audit 27 Nov: was a Roman numeral (not in the CCSS)
        dict(stars=3, prompt="What is the smallest and the greatest whole number that rounds to 400?",
             work=f'<p class="frame">smallest {BOX} &nbsp; greatest {BOX}</p>', a="350 and 449"),
        dict(stars=3, prompt="Omar says 40 cannot be rounded to the nearest 100. Is Omar right?", work=yes_no() + RS(40),
             a="No. 40 is between 0 and 100. It is closer to 0, so it rounds to 0."),
    ],
    exit=[
        dict(wide=True, prompt="Round 713 to the nearest 100.", work=f'<p class="frame">713 is between {BOX} and {BOX}.</p>' + RS(713), a="713 is between 700 and 800. It rounds to 700."),
        dict(wide=True, prompt="Round 44 and 250 to the nearest 100.", work=RS(44) + RS(250), a="0 · 300"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 15 · Round to the nearest 100"
L["guide_url"] = "https://drive.google.com/file/d/1VKxj0CuwXE6l2HLfFfs5ARCecAQWbSbC/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number rounds to the nearer multiple of 100, found on a number line between the two hundreds: “___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 100 is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the answer always ends in 00 (including 0). Mark halfway (…50) and round to the nearer hundred.</div>
<h4>Key model</h4><p>A number line with the two hundreds and the halfway mark (…50) in red.</p>
<h4>Avoid</h4><p>Rounding to the nearest 10 by mistake (Dhiyab: 341 → 340); looking at the ones digit; “round up / round down”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, data, times, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The two hundreds either side: 270 is between 200 and 300.</li><li>Find the tens digit.</li><li>A multiple of 100 ends in 00.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name the two hundreds a number lies between, stay here. Run the instructional assistant pre-teach (counting stick, before and after 125) before the main task.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple of 100</b> = ends in 00</li><li><b>between</b> = the two either side</li><li><b>closer</b> = fewer jumps away</li></ul>
<h4>Teacher words</h4><ul><li>“Which two hundreds does it lie between?”</li><li>“Mark the halfway point: 50 along.”</li><li>“Count the jumps. Which end is closer?”</li><li>“Did you round to the nearest 100 or the nearest 10?”</li></ul>
<h4>Routine</h4><p>Read it, place it on the line, say the stem, decide, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the two hundreds the number lies between.</li><li>Mark the halfway point (…50).</li><li>Count the jumps of 10 each way: fewer jumps is closer.</li><li>Confirm with the tens digit (0 to 4 back, 5 to 9 on).</li><li>Numbers under 50 round to 0.</li></ol>
<h4>Watch for</h4><ul><li><b>Rounds to the nearest 10:</b> “Nearest 100: which hundreds?”</li><li><b>432 → 402 or 332:</b> “The answer must end in 00. 432 is between 400 and 500.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the two hundreds and points to the closer one; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>40 cannot round to 0:</b> “40 is between 0 and 100, closer to 0.”</li><li><b>Dhiyab's 520:</b> “Does it end in 00?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “300 or 400?” before “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Insist every answer ends in 00.</p>
<h4>Skip if overloaded</h4><p>Protect: find two hundreds, place on the line, round to the nearer one. Leave the ★★★ limits (350 to 449) until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>713 is between 700 and 800: 700. Shows: the full method and stem.</li><li>44 → 0, 250 → 300. Shows: rounding to 0 and the halfway rule.</li></ul>
<h4>Show call</h4><p>Show Dhiyab: “341 rounds to 340.” “Do you agree? Round to the nearest 100: prove it on a line.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 100 is ___.”</p><h4>Support</h4><p>A 0 to 1,000 counting stick or number line marked in 100s.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have fraction strips and a ruler.")
for p, g in zip(L["prereq"], [
    _gd(point="The two hundreds either side: 200 and 300.", say="“Count in 100s. Which hundred comes after 270?”", ell="Frame: “___ is between ___ and ___.”",
        tier2="Count along a counting stick in 100s.", watch="Saying 280. Response: “A hundred ends in 00.”",
        stuck="Gate: run the instructional assistant pre-teach before the lesson if this is not secure."),
    _gd(point="Find the tens digit: it decides the rounding.", say="“Which digit is in the tens?”", ell="Point and say: “hundreds, tens, ones”.", tier2="Write 384 in a place value chart.",
        watch="Saying 4 (the ones). Response: “Tens is the middle digit.”"),
    _gd(point="A multiple of 100 ends in 00.", say="“100, 200, 300: what do they end in?”", ell="Teach “multiple of 100 = ends in 00”.", tier2="Show 3 hundred flats: 300.",
        watch="Choosing 0. Response: “340 ends in 0, but is it a hundred?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Round to the nearer multiple of 100. Halfway (…50) goes to the next hundred. The answer ends in 00.",
                       ell="Pre-teach 3 words: multiple of 100, between, closer. Point to the ends and the red halfway mark.",
                       student="“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 100 is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model on the line first, not a rule. Keep the line visible while students say the stem.")
for p, g in zip(L["ido"], [
    _gd(point="130 is closer to 100: 3 jumps back, 7 jumps on.", say="“130 is between 100 and 200. It is closer to 100.”", steps="1. Find the two hundreds. 2. Find halfway (150). 3. Before or after halfway? 4. Say the stem.",
        student="“130 rounded to the nearest 100 is 100.”", ell="Point to 100, 200, then the arrow; choral echo.", tier2="Jump a finger along the jumps of 10.",
        watch="Answering 130 or 140. Response: “Nearest 100: the answer ends in 00.”"),
    _gd(point="270 is after halfway: 300.", say="“Before or after 250?”", ell="Gesture: point to the closer end.", tier2="Forced choice: “200 or 300?”",
        watch="Answering 200 (reads the hundreds digit). Response: “270 is past halfway.”"),
    _gd(point="The tens digit decides, not the ones: 138 → 100.", say="“Check the tens digit: 3.”", ell="Frame: “The tens digit is ___, so it rounds to ___.”",
        tier2="Cover the ones digit with a finger.", watch="Answering 140 (nearest 10). Response: “Did you round to the nearest 100 or the nearest 10?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="384 is after 350: 400.", say="“Which two hundreds? Before or after 350?”", ell="Partners say the stem together, then one alone.", tier2="Write 300 and 400 in the boxes first.",
        watch="Answering 380. Response: “That is the nearest 10. Which hundred?”"),
    _gd(point="Halfway (650) goes to the next hundred: 700.", say="“It is on the red mark. Halfway goes to the next hundred.”", ell="Choral: “Halfway goes to the next hundred.”",
        tier2="Link to 75 → 80 from yesterday.", watch="Answering 600 or “both”. Response: “The rule: halfway goes to the next one.”"),
    _gd(point="Numbers under 50 round to 0.", say="“Is 0 a multiple of 100?”", ell="Frame: “31 is between 0 and 100.”", tier2="Point to 0 on the line.",
        watch="Saying it cannot be rounded, or 100. Response: “31 is before halfway, so 0.”"),
    _gd(point="Dhiyab rounded to the nearest 10, not 100.", say="“Does 520 end in 00?”", student="“Dhiyab is wrong. 523 rounded to the nearest 100 is 500.”",
        ell="Frame: “Dhiyab is wrong because ___.”", tier2="Draw a 500 to 600 line and mark 523.", watch="Agreeing with Dhiyab. Response: “Which hundreds is it between?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="230 is before halfway: 200.", steps="1. The two hundreds: 200 and 300. 2. Before or after the red 250? 3. Before: 200.", tell="“Your answer must end in 00.”",
        ell="Frame: “230 rounds to ___.”", tier2="Count the jumps each way.", watch="Writing 230 or 300. Response: “Which end is closer?”"),
    _gd(point="580 is after halfway: 600.", steps="1. The two hundreds: 500 and 600. 2. Before or after 550? 3. After: 600.", tell="“Look at the red halfway mark.”",
        ell="Point to the closer end and say it.", tier2="Jump back and on with a finger.", watch="Writing 500. Response: “580 is past 550.”"),
    _gd(point="750 is exactly halfway: 800.", steps="1. The two hundreds: 700 and 800. 2. 750 is on halfway. 3. Halfway goes to the next hundred.", tell="“On halfway? Go to the next hundred.”",
        ell="Say the rule aloud.", tier2="Point to the red mark.", watch="Writing 700. Response: “Halfway goes to the next one.”"),
    _gd(point="★★ The tens digit: 0 to 4 back, 5 to 9 on.", steps="1. Find the two hundreds. 2. Check the tens digit. 3. Write the closer hundred.", tell="“Look at the tens, not the ones.”",
        ell="Say each number aloud first.", tier2="Underline the tens digit.", watch="432 → 430 or 402. Response: “The answer ends in 00.”"),
    _gd(point="★★ Edge cases: 95 → 100, 450 → 500, 909 → 900.", steps="1. Two hundreds (95 is between 0 and 100). 2. Halfway? 3. Write the closer hundred.", tell="“909 has 0 tens.”",
        ell="Frame: “___ is between ___ and ___.”", tier2="Sketch a quick line for each.", watch="909 → 1,000 (reads the 9 ones). Response: “Tens digit is 0: before halfway.”"),
    _gd(point="★★ Write the number first: 6 tens and 3 ones = 63, which rounds to 100.", steps="1. Write it: 63. 2. 63 is between 0 and 100. 3. After 50: 100.", tell="“Write the number first.”",
        ell="Frame: “6 tens and 3 ones is ___.”", tier2="Give a place value chart.", watch="Writing 0 (63 has no hundreds). Response: “Is 63 nearer 0 or 100?”"),
    _gd(point="★★★ The range that rounds to 400: 350 to 449.", steps="1. Halfway below 400 is 350. 2. Halfway above is 450 (goes to 500). 3. Smallest 350, greatest 449.",
        tell="“Numbers below and above 400 can round to it.”", ell="Frame: “The smallest is ___ and the greatest is ___.”", tier2="Draw 300 to 500 with both halfway marks.",
        watch="Saying 399 and 401. Response: “Is 420 closer to 400? Then it counts.”", reveals="Understands the range. Skip if overloaded."),
    _gd(point="★★★ 0 is a multiple of 100: 40 → 0.", steps="1. 40 is between 0 and 100. 2. Before halfway. 3. It rounds to 0.", tell="“0 counts as a hundred too.”",
        student="“Omar is wrong. 40 rounds to 0.”", ell="Frame: “Omar is ___ because ___.”", tier2="Point to 0 on a 0 to 100 line.", watch="Agreeing with Omar. Response: “Which hundred is it closer to?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="713 is between 700 and 800: 700.", ell="Read the stem aloud.", tier2="Allow a number line.", watch="710. Response: “Nearest 100.”", reveals="The full method and stem."),
    _gd(point="44 → 0, 250 → 300.", ell="Frame: “___ rounds to ___.”", tier2="Allow a 0 to 1,000 line.", watch="44 → 100 or 250 → 200. Response: “Before halfway, back; on halfway, next.”",
        reveals="Rounding to 0 and the halfway rule. Students who miss these need the instructional assistant pre-teach."),
]): p["guide"] = g

# ---------- Year build upgrade (yb12, 24 Nov rules): spaced 4-box warm-up, student line, Introduce / How to do it /
# Tools on every note. The notes above stay; upgrade() adds the new parts in the _gd format.
from lessons import coins_svg, notes_svg
from defs._yb12 import upgrade_all, polygon, bar10


def _nl(v, lo, hi):
    return [{"k": "numberline", "from": lo, "to": hi, "step": 10 if hi - lo <= 200 else 100, "labels": [lo, (lo + hi) // 2, hi], "marks": [v]}]


L["warm_domains"] = ["Divide", "Data", "Fractions", "Length"]
L["warm4"] = [
    dict(q='<p class="big">36 ÷ 4 =</p>', a="9", slide="36 ÷ 4 = ___", strand="Divide", when="fluency", calc=True),
    dict(q=f'Picture graph: juice 14, water 9. Find how many more chose juice.<p class="frame">{BOX} more</p>', a="5 more",
         slide="Juice 14, water 9. How many more chose juice?", strand="Data", when="last term", calc=False),
    dict(q=f'Write the fraction that is shaded.<div class="vis">{bar10(7, w=260, h=50)}</div><p class="frame">{BOX}</p>', a="7/10",
         slide="Write the fraction that is shaded. (7 of 10 equal parts)", strand="Fractions", when="last month", calc=False),
    dict(q=f'A desk is 76 cm long. A mat is 48 cm long. Find how much longer the desk is.<p class="frame">{BOX} cm</p>', a="28 cm",
         slide="A desk is 76 cm. A mat is 48 cm. How much longer is the desk? ___ cm", strand="Length", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will round a number to the nearest 100. We find the 2 hundreds it is between and pick the closer one."
L["guide"]["Warm-up"] = "<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: divide, data, fractions, length.</p>"
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have counters, fraction strips and a ruler ready.")
L["learn_guide"] = L["learn_guide"].replace("<h4>Teaching point</h4>", "<h4>Introduce</h4><p>In this part we learn to round to the nearest 100.</p><h4>Teaching point</h4>", 1)
S3 = ["Find the 2 hundreds: before and after.", "Is it before or after the red halfway mark (…50)?", "Pick the closer hundred.", "Say: “___ rounded to the nearest 100 is ___.”"]
upgrade_all(L, "prereq", [
    ("In this problem we find the hundred after 270.", ["270 has 2 hundreds.", "The next hundred is 300.", "Write 300."], _nl(270, 200, 300)),
    ("In this problem we find the tens digit.", ["Say the number: 384.", "Hundreds, tens, ones: the middle digit is the tens.", "Write 8."], [{"k": "pvchart", "digits": 384}]),
    ("In this problem we find how a multiple of 100 ends.", ["Say some multiples of 100: 100, 200, 300.", "Look at the last 2 digits.", "Circle 00."], [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}]),
])
upgrade_all(L, "ido", [
    ("In this problem we round 130 to the nearest 100.", S3, _nl(130, 100, 200)),
    ("In this problem we round 270 to the nearest 100.", S3, _nl(270, 200, 300)),
    ("In this problem we round 138. We look at the tens digit.", S3, _nl(138, 100, 200) + [{"k": "pvchart", "digits": 138}]),
])
upgrade_all(L, "wedo", [
    ("In this problem we round 384 to the nearest 100.", S3, _nl(384, 300, 400)),
    ("In this problem we round 650. It is exactly halfway.", ["Find the 2 hundreds: 600 and 700.", "650 is on the halfway mark.", "Halfway goes to the next hundred: 700."], _nl(650, 600, 700)),
    ("In this problem we round 31 to the nearest 100.", ["Find the 2 hundreds: 0 and 100.", "31 is before 50.", "It rounds to 0."], _nl(31, 0, 100)),
    ("In this problem we check Dhiyab. Dhiyab says 523 rounds to 520.", ["Does 520 end in 00? No.", "523 is between 500 and 600.", "Before 550: it rounds to 500."], _nl(523, 500, 600)),
])
upgrade_all(L, "youdo", [
    ("In this problem we round 230 to the nearest 100.", None, _nl(230, 200, 300)),
    ("In this problem we round 580 to the nearest 100.", None, _nl(580, 500, 600)),
    ("In this problem we round 750. It is on the halfway mark.", None, _nl(750, 700, 800)),
    ("In this problem we round 432, 167 and 819.", None, _nl(167, 100, 200) + [{"k": "pvchart", "digits": 432}]),
    ("In this problem we round 95, 450 and 909.", None, _nl(95, 0, 100) + [{"k": "pvchart", "digits": 909}]),
    ("In this problem we write a number from tens and ones, then round it.", None, _nl(63, 0, 100)),
    ("In this problem we find the smallest and greatest numbers that round to 400.", None, [{"k": "numberline", "from": 300, "to": 500, "step": 50, "labels": "all", "marks": [350, 449]}]),
    ("In this problem we check Omar. Omar says 40 cannot be rounded.", None, _nl(40, 0, 100)),
])
upgrade_all(L, "exit", [
    ("In this problem we round 713 to the nearest 100.", S3, _nl(713, 700, 800)),
    ("In this problem we round 44 and 250.", S3, _nl(250, 200, 300)),
])

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wdiv, PV, NL, FB, BAR, c  # noqa: E402


def NLH(n, lo):
    return NL(lo, lo + 100, 10, labels=[lo, lo + 50, lo + 100], marks=[n])


def r100(n, extra=None):
    """support card: round n to the nearest 100."""
    lo = n // 100 * 100
    to = lo + 100 if n % 100 >= 50 else lo
    where = "exactly halfway: halfway rounds up" if n % 100 == 50 else ("past halfway" if n % 100 > 50 else "before halfway")
    return S([f"Make a floor line from {c(lo)} to {c(lo + 100)}. Put a sticky note at the halfway, {c(lo + 50)}.", f"Stand on {c(n)}. It is {where}.", f"Walk to the nearer hundred: {c(to)}."],
             [f"Draw the line. Mark {c(lo)}, {c(lo + 50)} and {c(lo + 100)}.", f"Mark {c(n)}. Look at the tens digit: {n // 10 % 10}."],
             "“Find the 2 hundreds. Which is nearer?”", [NLH(n, lo), PV(n, ["H", "T", "O"])], extra)


def many(nums):
    rs = [(n, (n // 100 + (1 if n % 100 >= 50 else 0)) * 100) for n in nums]
    return S(["Make a floor line for each number, from one hundred to the next.", "Stand on each number. Walk to the nearer hundred.", ", ".join(f"{c(n)} → {c(r)}" for n, r in rs) + "."],
             ["For each number, write the 2 hundreds on each side.", "Look at the tens digit: 5 or more rounds up."], "“Look at the tens digit.”", [NLH(n, n // 100 * 100) for n in nums])


done(L, warm=[
    wdiv(36, 4),
    W("In this box we find how many more chose juice.", ["Juice is 14. Water is 9.", "Count on from 9 to 14: 5.", "5 more chose juice."],
      "How many more: find the difference.", "Frame: “___ more chose juice.”", "Make towers of 14 and 9 cubes. Compare.",
      "Writing 23 (adds). Response: “How many MORE? Compare the 2 towers.”", [{"k": "barmodel", "mode": "compare", "a": 14, "b": 9, "diff": "?"}],
      S(["Make a tower of 14 cubes and a tower of 9.", "Stand them side by side. Count the extra cubes: 5."], ["Draw 2 bars: 14 and 9.", "The gap is 14 − 9 = 5."], "“The difference is the extra part.”",
        [{"k": "barmodel", "mode": "compare", "a": 14, "b": 9, "diff": "?"}])),
    W("In this box we name the fraction: 7 of 10 equal parts.", ["Count all the parts: 10.", "Count the shaded parts: 7.", "7/10."],
      "The denominator is the parts in the whole.", "Frame: “7 out of 10 parts is ___.”", "Fold a strip into 10. Shade 7.",
      "Writing 7/3 (shaded over white). Response: “Count ALL the parts for the bottom.”", [FB(10, 7)],
      S(["Fold a strip into 10 parts. Shade 7.", "7 out of 10 parts."], ["Draw the bar. Write 1 to 10 in the parts.", "Circle the shaded ones: 7."], "“7 out of 10 equal parts is 7 tenths.”", [FB(10, 7)])),
    W("In this box we find how much longer the desk is: 76 cm and 48 cm.", ["Longer means the difference.", "Count on from 48 to 50: 2. From 50 to 76: 26.", "2 + 26 = 28 cm."],
      "Compare: find the gap, subtract or count on.", "Frame: “The desk is ___ cm longer.”", "Use a number line from 48 to 76.",
      "Writing 124 (adds). Response: “How much LONGER? Find the difference.”", [NL(40, 80, 2, labels=[40, 48, 50, 60, 70, 76, 80], jumps=[[48, 50, "+2"], [50, 76, "+26"]])],
      S(["Lay a 76 cm strip next to a 48 cm strip.", "Measure the extra part: 28 cm."], ["Draw a number line from 48 to 76.", "Jump +2 to 50, then +26 to 76: 28."], "“The difference is the extra part.”",
        [{"k": "barmodel", "mode": "compare", "a": 76, "b": 48, "diff": "?", "unit": "cm"}])),
], sup={
    "prereq": [
        S(["Make a floor line from 200 to 300. Stand on 270.", "270 is after 200 and before 300."], ["Draw the line. Mark 270.", "The next hundred is 300."], "“270 is between 200 and 300.”", [NLH(270, 200)]),
        S(["Build 384 with base 10 blocks.", "The 8 is 8 ten rods."], ["Write 384 in an H T O chart.", "The tens digit is 8."], "“The tens digit is the middle digit.”", [PV(384, ["H", "T", "O"])]),
        S(["Count in hundreds on a number line: 100, 200, 300 …", "Each one ends in 00."], ["Draw the line. Write the hundreds.", "Circle the 00 at the end of each."], "“Multiples of 100 end in 00.”", [NL(0, 1000, 100, labels="all")]),
    ],
    "ido": [r100(130), r100(270), r100(138)],
    "wedo": [r100(384), r100(650), r100(31, "31 is between 0 and 100."), r100(523, "520 is the nearest 10, not the nearest 100.")],
    "youdo": [
        r100(230), r100(580), r100(750),
        many([432, 167, 819]), many([95, 450, 909]),
        S(["Build 63 with 6 ten rods and 3 cubes.", "Make a floor line from 0 to 100. Stand on 63. Walk to 100."], ["Draw the line. Mark 50 and 63.", "63 is past halfway: 100."], "“Write the number. Then round.”", [NLH(63, 0)]),
        S(["Make a floor line from 300 to 500. Put notes on 350 and 450.", "Every number from 350 up to 449 is nearer 400."], ["Draw the line. Shade from 350 to 449.", "350 is the smallest. 449 is the greatest."], "“Halfway rounds up. 450 rounds to 500.”", [NL(300, 500, 50, labels="all", marks=[350, 449])]),
        r100(40, "40 rounds to 0. Any number can be rounded."),
    ],
    "exit": [r100(713), many([44, 250])],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "barmodel", "mode": "group", "total": 36, "groups": 4, "each": 9}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [9, 4]}],
        [{"k": "barmodel", "mode": "compare", "diff": "?", "bars": [{"label": "A", "value": 14}, {"label": "B", "value": 9}]}, {"k": "column", "op": "-", "a": 14, "b": 9, "mode": "steps"}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "7/10", "show": "?"}]}],
        [{"k": "numberline", "from": 40, "to": 80, "step": 2, "labels": [40, 48, 50, 60, 70, 76, 80], "jumps": [[48, 50, "+2"], [50, 76, "+26"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 76, "parts": [48, "?"], "answer": 28}, {"k": "column", "op": "-", "a": 76, "b": 48, "mode": "steps"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [270]}, {"k": "zoomline", "n": 270, "from": 200, "to": 300, "showHalf": True, "round": "100"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 270}],
        [{"k": "pvchart", "digits": 384}, {"k": "base10", "a": 384, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 384, "split": True}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 1000, "half": True, "ticks": "none"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [130]}, {"k": "zoomline", "n": 130, "from": 100, "to": 200, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 130, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [270]}, {"k": "zoomline", "n": 270, "from": 200, "to": 300, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 270, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [138]}, {"k": "zoomline", "n": 138, "from": 100, "to": 200, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 138}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [384]}, {"k": "zoomline", "n": 384, "from": 300, "to": 400, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 384, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [650]}, {"k": "zoomline", "n": 650, "from": 600, "to": 700, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 650, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [31]}, {"k": "zoomline", "n": 31, "from": 0, "to": 100, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 31, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [523]}, {"k": "zoomline", "n": 523, "from": 500, "to": 600, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 523, "cols": ["H", "T", "O"]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [230]}, {"k": "zoomline", "n": 230, "from": 200, "to": 300, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 230, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [580]}, {"k": "zoomline", "n": 580, "from": 500, "to": 600, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 580, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [750]}, {"k": "zoomline", "n": 750, "from": 700, "to": 800, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 750, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [167]}, {"k": "zoomline", "n": 167, "from": 100, "to": 200, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 432}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [95]}, {"k": "zoomline", "n": 95, "from": 0, "to": 100, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 909}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [63]}, {"k": "zoomline", "n": 63, "from": 0, "to": 100, "showHalf": True, "round": "100"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 63}],
        [{"k": "numberline", "from": 300, "to": 500, "step": 50, "labels": "all", "marks": [350, 449]}, {"k": "zoomline", "n": 350, "from": 300, "to": 500, "showHalf": True, "round": "100"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 350}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [40]}, {"k": "zoomline", "n": 40, "from": 0, "to": 100, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 40, "cols": ["H", "T", "O"]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [713]}, {"k": "zoomline", "n": 713, "from": 700, "to": 800, "showHalf": True, "round": "100"}, {"k": "pvchart", "digits": 713, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [250]}, {"k": "zoomline", "n": 250, "from": 200, "to": 300, "showHalf": True, "round": "100"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 250}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}),
        ({"k": "barmodel", "mode": "compare", "diff": "?", "bars": [{"label": "A", "value": 14}, {"label": "B", "value": 9}]}, {"k": "barmodel", "mode": "compare", "diff": "?", "bars": [{"label": "A", "value": 14}, {"label": "B", "value": 9}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "fractionbar", "den": 10, "shaded": 7}),
        ({"k": "barmodel", "mode": "compare", "diff": "?", "unit": "cm", "bars": [{"label": "A", "value": 76}, {"label": "B", "value": 48}]}, {"k": "numberline", "from": 40, "to": 80, "step": 2, "labels": [40, 48, 50, 60, 70, 76, 80], "jumps": [[48, 50, "+2"], [50, 76, "+26"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [270]}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [270]}),
        ({"k": "base10", "a": 384, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 384}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}),
    ],
    "ido": [
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [130]}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [130]}),
        ({"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [270]}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [270]}),
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [138]}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [138]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [384]}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [384]}),
        ({"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [650]}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [650]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [31]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [31]}),
        ({"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [523]}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [523]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [230]}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [230]}),
        ({"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [580]}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [580]}),
        ({"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [750]}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [750]}),
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [167]}, {"k": "zoomline", "n": 167, "from": 100, "to": 200, "showHalf": True, "round": "100"}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [95]}, {"k": "zoomline", "n": 95, "from": 0, "to": 100, "showHalf": True, "round": "100"}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [63]}),
        ({"k": "numberline", "from": 300, "to": 500, "step": 50, "labels": "all", "marks": [350, 449]}, {"k": "numberline", "from": 300, "to": 500, "step": 50, "labels": "all", "marks": [350, 449]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [40]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [40]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [713]}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [713]}),
        ({"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [250]}, {"k": "zoomline", "n": 250, "from": 200, "to": 300, "showHalf": True, "round": "100"}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the two hundreds and halfway are found; students write the rounded number
add_problem(L, "wedo", dict(wide=True, prompt="Round 460 to the nearest 100.", svg=rline(400, 500, 10, value=460),
                            work=f'<p class="frame">460 is between 400 and 500. It is after halfway. 460 rounds to {BOX}</p>', a="500",
                            notes="Partly worked: the two hundreds and halfway are found. Students write the closer hundred."),
            dict(intro="In this problem we finish the last step.", point="460 is after the red halfway mark, 450, so it is closer to 500.",
                 steps=["Read the line together: 460 is between 400 and 500.", "It is after halfway.", "Students write 500."],
                 say="“460 is between 400 and 500. It is after halfway. Which hundred is closer?”", student="“460 rounded to the nearest 100 is 500.”",
                 ell="Frame: “460 rounds to ___.”", tier2="Count the jumps of 10: 6 back to 400, 4 on to 500.",
                 watch="Writing 400 (reads the hundreds digit) or 460. Response: “After halfway: the next hundred. The answer ends in 00.”",
                 stuck="Reteach the prerequisite: the hundred before and after. Count in 100s on a 0 to 1,000 line: 460 is between 400 and 500.", tools=_nl(460, 400, 500)),
            r100(460), best=[{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [460]}, {"k": "zoomline", "n": 460, "from": 400, "to": 500, "showHalf": True, "round": "100"},
                             {"k": "pvchart", "digits": 460, "cols": ["H", "T", "O"]}],
            tools=({"k": "base10", "a": 460, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [460]}), at=0)
_B = "Reteach the prerequisite: the hundred before and after. Count in 100s on a 0 to 1,000 line and find the number between two hundreds."
_H = "Reteach the prerequisite: halfway. On a 0 to 100 line, 50 is in the middle. Halfway goes to the next hundred."
_T = "Reteach the prerequisite: the tens digit. Write the number in an H | T | O chart and ring the tens."
_Z = "Reteach the prerequisite: 0 is a multiple of 100. Count back in 100s on a line: 300, 200, 100, 0."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: the places. Build 384 with base 10: 3 flats, 8 rods, 4 cubes. The rods are the tens."),
               (None, "Reteach the prerequisite: count in 100s: 100, 200, 300. Each one ends in 00.")],
    "ido": [(None, _B), (None, _B), (None, _T)],
    "wedo": [(None, None), (None, _B), (None, _H), (None, _Z), (None, "Reteach the prerequisite: a multiple of 100 ends in 00. Count in 100s and look at the last 2 digits.")],
    "youdo": [(None, _B), (None, _B), (None, _H), (None, _T), (None, _Z), (None, "Reteach the prerequisite: tens and ones. Build 63 with 6 rods and 3 cubes."), (None, _H), (None, _Z)],
    "exit": [("“Read it yourself. Find the 2 hundreds first.”", _B), ("“Read it yourself. Check the tens digit.”", _Z)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Round to the nearest 100" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
