"""G3 · Round to the nearest 10.
Sources: WRM Y4 Autumn Block 1 Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Rounding number lines are redrawn big and full width, with the
halfway mark a tall red line labeled 'halfway' (rline, defs/_g3_rounding.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_rounding import rline
from defs._g3_place_value import write
from defs._g3_place_value import fmt


def RF(n, u=10):
    return f'<p class="frame">{fmt(n)} is between {BOX} and {BOX}. &nbsp; {fmt(n)} rounds to {BOX}</p>'


def RS(n):
    return f'<p class="frame">{fmt(n)} rounds to {BOX}</p>'


HALF = dict(W=440, fs=22)

L = dict(
    id="G3_Round_to_the_nearest_10", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "pvchart", "pv10", "pv1"],
    grade="Grade 3",
    title="Round to the nearest 10",
    ican="I can round a number to the nearest 10.",
    ccss="3.NBT.A.1",
    wrm="WRM Year 4 · Autumn Block 1 · Step 14",
    warm_domains=["Fractions", "Shapes", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'Circle the <b>bigger</b> fraction.{choices(["3/7", "6/7"])}', a="6/7", slide="Which is bigger: 3/7 or 6/7?"),
             high=dict(q=f'<p class="big">2 − 3/4 = {SBOX}</p>', a="1 1/4", slide="2 − 3/4 = ___")),
        dict(low=dict(q=f'How many sides does an octagon have?<p class="big">{SBOX}</p>', a="8", slide="How many sides does an octagon have?"),
             high=dict(q=f'How many corners in all: 2 triangles and 2 squares?<p class="big">{SBOX}</p>', a="14", slide="How many corners in all: 2 triangles and 2 squares?")),
        dict(low=dict(q=f'<p class="big">4 × 9 = {SBOX}</p>', a="36", slide="4 × 9 = ___"),
             high=dict(q=f'<p class="big">72 ÷ 8 = {SBOX}</p>', a="9", slide="72 ÷ 8 = ___")),
        dict(low=dict(q=f'<p class="big">QR 1 = {SBOX} dirhams</p>', a="100", slide="QR 1 = ___ dirhams"),
             high=dict(q=f'<p class="big">QR 1 = {SBOX} dirhams</p>', a="100", slide="QR 1 = ___ dirhams")),
    ],
    prereq=[
        dict(q=f'What is the <b>ones</b> digit in 73?<p class="big">{SBOX}</p>', a="3", slide="What is the ones digit in 73?"),
        dict(q=f'<p class="big">73 is between 70 and {SBOX}</p>', a="80", slide="73 is between 70 and ___"),
        dict(q=f'Circle the multiples of 10.{choices([35, 40, 300, 304])}', a="40 and 300", slide="Which are multiples of 10: 35, 40, 300, 304?"),
    ],
    intro=dict(
        vocab=[("multiple of 10", "ends in 0"), ("nearest", "closest"), ("round", "say which 10 it is closest to")],
        svg=rline(70, 80, 10, labels="all"),
        rule="Find the two multiples of 10. Which is closer? Ones digit 0 to 4: the ten before. 5 to 9: the next ten.",
        stem="___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 10 is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 73 to the nearest 10.", svg=rline(70, 80, 10, value=73), work=RS(73),
             a="73 is between 70 and 80. It is closer to 70. 73 rounded to the nearest 10 is 70.",
             notes="SAY: '73 is between 70 and 80.' Count the jumps back to 70 (3) and on to 80 (7). 'It is closer to 70. 73 rounded to the nearest 10 is 70.' Point to the red halfway mark: '73 is before halfway.'"),
        dict(wide=True, prompt="Round 75 to the nearest 10.", svg=rline(70, 80, 10, value=75), work=RS(75),
             a="75 is between 70 and 80. It is exactly halfway. A 5 goes to the next ten: 80.",
             notes="ASK: 'Count the jumps back. Count the jumps on.' (5 and 5). SAY: '75 is exactly halfway. When the ones digit is 5, we go to the next multiple of 10. 75 rounded to the nearest 10 is 80.'"),
        dict(wide=True, prompt="Round 144 to the nearest 10.", svg=rline(140, 150, 10, value=144, labels=[140, 145, 150]), work=RS(144),
             a="144 is between 140 and 150. It is closer to 140. 144 rounds to 140.",
             notes="SAY: 'Same method for a bigger number. Which multiples of 10 are before and after 144?' Write 140 and 150 in the boxes. 'The ones digit is 4: before halfway. 144 rounded to the nearest 10 is 140.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Round 78 to the nearest 10.", svg=rline(70, 80, 10, value=78, end_boxes=True), work=RF(78),
             a="78 is between 70 and 80. It is closer to 80. 78 rounds to 80.",
             notes="ASK: 'Which multiples of 10?' Partners write 70 and 80. 'Is 78 before or after halfway?' (after). 'Closer to…?' (80). Choral stem."),
        dict(wide=True, prompt="Round 304 to the nearest 10.", svg=rline(300, 310, 10, value=304, end_boxes=True), work=RF(304),
             a="304 is between 300 and 310. It is closer to 300. 304 rounds to 300.",
             notes="ASK: 'Is 300 a multiple of 10?' (Yes: it ends in 0.) '304 is between 300 and 310. The ones digit is 4.' Partners say the stem. Watch for 310 or 'it can't round'."),
        dict(prompt="Round 153 to the nearest 10.", svg=rline(150, 160, 10, value=153, labels=[150, 155, 160], **HALF), work=RS(153),
             a="150 (153 is closer to 150)",
             notes="Cold call: 'What are the two multiples of 10?' (150 and 160). 'Check the ones: 3. Before halfway.' Students write, then show."),
        dict(prompt="Circle the numbers that round to 240.", work=choices([234, 235, 239, 244, 245, 248]), a="235, 239, 244",
             notes="ASK: 'Which numbers are between 235 and 244?' Check each with a partner: '234 is closer to 230. 235 goes to 240.' 245 goes to 250."),
    ],
    youdo=[
        dict(stars=1, prompt="Round 27 to the nearest 10.", svg=rline(20, 30, 10, value=27, labels=[20, 25, 30], **HALF), work=RS(27), a="30"),
        dict(stars=1, prompt="Round 23 to the nearest 10.", svg=rline(20, 30, 10, value=23, labels=[20, 25, 30], **HALF), work=RS(23), a="20"),
        dict(stars=1, prompt="Round 45 to the nearest 10.", svg=rline(40, 50, 10, value=45, labels=[40, 45, 50], **HALF), work=RS(45), a="50 (a 5 goes to the next ten)"),
        dict(stars=2, prompt="Round each number to the nearest 10.", work=RS(41) + RS(79) + RS(99), a="40 · 80 · 100"),
        dict(stars=2, prompt="Round each number to the nearest 10.", work=RS(712) + RS(125) + RS(697), a="710 · 130 · 700"),
        dict(stars=2, prompt="Circle the numbers that round to 380.", work=choices([389, 379, 371, 381, 375, 385]), a="379, 381, 375"),
        dict(stars=3, prompt="Mona says 562 rounded to the nearest 10 is 570. Is Mona right?", work=yes_no() + RS(562),
             a="No. The ones digit is 2, so 562 is closer to 560."),
        dict(stars=3, prompt="49 is the greatest whole number that rounds to 50. True or false?",
             work='<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + f'<p class="frame">The greatest is {BOX}</p>',
             a="False. 54 is the greatest (55 rounds to 60)."),
    ],
    exit=[
        dict(prompt="Round each number to the nearest 10. Write it in the box.", work="".join(f'<p class="frame">{n} &rarr; {BOX}</p>' for n in (34, 145, 898)),
             a="34 → 30 · 145 → 150 · 898 → 900"),   # the arrow keeps both exits in half a page ("rounds to" wraps in a half-width cell)
        dict(prompt="Circle the numbers that round to 760.", work=choices([761, 765, 763, 767]), a="761 and 763 (765 and 767 round to 770)"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 14 · Round to the nearest 10"
L["guide_url"] = "https://drive.google.com/file/d/1dMC6LfRwvpfo60EUKj6poCgXKNNaGiQT/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Rounding to the nearest 10 finds the closer of the two multiples of 10 a number sits between: “___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 10 is ___.”</p>
<div class="dnm"><b>Do not miss:</b> find the two multiples of 10 either side and choose the closer one. A ones digit of 5 goes to the next ten.</div>
<h4>Key model</h4><p>A number line with both multiples of 10 and the halfway mark (…5) shown in red.</p>
<h4>Avoid</h4><p>Saying “round up” or “round down” (children add or subtract). Rounding to 100 or 1,000 (later steps).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, shapes, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Identify the ones digit.</li><li>Name the multiples of 10 either side: 73 is between 70 and 80.</li><li>Know a multiple of 10 ends in 0 (300 is one).</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot name the multiple of 10 before and after a number, stop and build that first: the whole method rests on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple of 10</b> = ends in 0</li><li><b>nearest</b> = closest</li><li><b>round</b> = say which ten it is closest to</li></ul>
<h4>Teacher words</h4><ul><li>“What is the multiple of 10 before? And after?”</li><li>“Which multiple of 10 is it closer to? How do you know?”</li><li>“Which column tells you? The ones.”</li><li>“When the ones digit is 5, where does it go?”</li></ul>
<h4>Routine</h4><p>Find the two tens, place it, closer to which?, check the ones, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the two multiples of 10 either side.</li><li>Place the number on the line.</li><li>Which is closer? Count the jumps.</li><li>The ones digit: 0 to 4 back, 5 to 9 forward.</li><li>A 5 goes to the next multiple of 10.</li><li>Then 3-digit numbers.</li></ol>
<h4>Watch for</h4><ul><li><b>52 → 40 (reads the tens):</b> “Check the ones: 2 is less than 5, so 50.”</li><li><b>“Rounds down” → 42:</b> never say up or down: “52 is between 50 and 60, closer to 50.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the two tens and points to the closer one; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>300 “is not a multiple of 10”:</b> it ends in 0. 304 is between 300 and 310.</li><li><b>245 circled as rounding to 240:</b> “A 5 goes to the next ten: 250.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “70 or 80?” before “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 100 line visible.</p>
<h4>Skip if overloaded</h4><p>Protect: two multiples, closer, the ones digit and the 5 rule on 2-digit numbers. Leave 3-digit numbers and the ★★★ reasoning until 2-digit rounding is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Round 34, 145, 898: 30, 150, 900. Shows: the ones digit and the 5 rule.</li><li>761 and 763 round to 760 (765 and 767 go to 770). Shows: the 5 or more rule.</li></ul>
<h4>Show call</h4><p>Show 85 on an 80 to 90 line. “It is exactly halfway: which ten do we round to, and what is the rule?” (90)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 10 is ___.”</p><h4>Support</h4><p>A 0 to 100 number line and a hundred square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have shape cards and real coins.")
for p, g in zip(L["prereq"], [
    _gd(point="Find the ones digit.", say="“Which digit is in the ones?”", ell="Point and say: “tens, ones”.", tier2="Write 73 in a tens | ones chart.",
        watch="Saying 7. Response: “The ones is the last digit.”"),
    _gd(point="The multiple of 10 after 73 is 80.", say="“Count on in 10s from 70.”", ell="Frame: “___ is between ___ and ___.”", tier2="Use the hundred square: find 73, look along the row.",
        watch="Saying 74. Response: “A multiple of 10 ends in 0.”", stuck="Gate: if this is not secure, practice the ten before and after on a 0 to 100 line first."),
    _gd(point="Multiples of 10 end in 0, including 300.", say="“Does it end in 0?”", ell="Teach “multiple of 10 = ends in 0”.", tier2="Count in 10s to check 40.",
        watch="Leaving out 300. Response: “300 ends in 0, so it is a multiple of 10.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Round to the closer multiple of 10. The halfway mark (…5) goes to the next ten.",
                       ell="Pre-teach 3 words: multiple of 10, nearest, round. Point to the two ends and the red halfway mark.",
                       student="“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 10 is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model on the number line before any rule. Keep the line visible while students round.")
for p, g in zip(L["ido"], [
    _gd(point="73 is closer to 70: 3 jumps back, 7 jumps on.", say="“73 is between 70 and 80. It is closer to 70.”", steps="1. Find the two tens. 2. Count the jumps each way. 3. Fewer jumps = closer. 4. Say the stem.",
        student="“73 rounded to the nearest 10 is 70.”", ell="Point to 70, then 80, then the arrow; choral echo.", tier2="Jump a finger along the jumps.",
        watch="Saying “round down to 60”. Response: “Never down: it is closer to 70.”"),
    _gd(point="Exactly halfway: a 5 goes to the next ten, so 75 → 80.", say="“5 jumps back, 5 jumps on. A 5 goes to the next multiple of 10.”", student="“A 5 rounds to the next multiple of 10.”",
        ell="Point to the red halfway mark and say “halfway”.", tier2="Color the halfway mark red on a personal line.", watch="Answering 70 or “both”. Response: “It is the rule: 5 goes to the next ten.”"),
    _gd(point="3-digit numbers: same method. 144 → 140.", say="“Which multiples of 10 are before and after 144?”", ell="Frame: “The multiples of 10 are ___ and ___.”",
        tier2="Cover the hundreds digit: think 44.", watch="Writing 100 or 200 (rounding to the hundred). Response: “Nearest 10: the answer ends in 0, close to 144.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="78 is after halfway: closer to 80.", say="“Before or after halfway?”", ell="Partners say the stem together, then one alone.", tier2="Forced choice: “70 or 80?”",
        watch="Writing 70 (reads the tens digit). Response: “Check the ones: 8.”"),
    _gd(point="300 is a multiple of 10: 304 → 300.", say="“Is 300 a multiple of 10?”", ell="Frame: “304 is between ___ and ___.”", tier2="Count on in ones from 300 on the line.",
        watch="Saying 304 cannot be rounded, or 310. Response: “300 ends in 0. 304 is closer to 300.”"),
    _gd(point="153: the ones digit 3 is before halfway, so 150.", say="“Two multiples of 10? Check the ones.”", ell="Cold call the stem.", tier2="Base 10: 1 flat, 5 rods, 3 cubes; are 3 cubes nearer 0 or 10?",
        watch="Writing 160. Response: “Is 3 more or less than 5?”"),
    _gd(point="All the numbers from 235 to 244 round to 240.", say="“Check each one: which ten is it closer to?”", ell="Frame: “___ rounds to ___.”", tier2="Draw a 230 to 250 line and mark 240.",
        watch="Circling 245. Response: “245 is halfway: a 5 goes to the next ten, 250.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="27 is after halfway: 30.", steps="1. The two tens: 20 and 30. 2. Is 27 before or after the red halfway mark? 3. After: 30.", tell="“Look at the red halfway mark.”",
        ell="Frame: “27 rounds to ___.”", tier2="Count the jumps each way.", watch="Writing 20. Response: “Count the jumps to 30: 3.”"),
    _gd(point="23 is before halfway: 20.", steps="1. The two tens: 20 and 30. 2. Before or after halfway? 3. Before: 20.", tell="“Fewer jumps means closer.”",
        ell="Point to 20, say “closer”.", tier2="Jump a finger back to 20.", watch="Writing 30 (always going to the next ten). Response: “Which end is closer?”"),
    _gd(point="45 is exactly halfway: 50.", steps="1. The two tens: 40 and 50. 2. 45 is on the red halfway mark. 3. A 5 goes to the next ten.", tell="“On halfway? Go to the next ten.”",
        ell="Say the rule: “A 5 rounds to the next ten.”", tier2="Point to the red mark.", watch="Writing 40. Response: “Halfway goes to the next ten.”"),
    _gd(point="★★ Use the ones digit: 0 to 4 back, 5 to 9 on.", steps="1. Find the two tens. 2. Check the ones digit. 3. Less than 5: the ten before. 5 or more: the next ten.",
        tell="“99 is between 90 and 100.”", ell="Say each number aloud before rounding.", tier2="Draw a quick line for 99.", watch="99 → 90 or 910. Response: “The next ten after 90 is 100.”"),
    _gd(point="★★ 3-digit numbers: 712, 125, 697.", steps="1. Find the two tens (710 and 720). 2. Check the ones. 3. Write the closer ten.", tell="“Only the tens and ones change.”",
        ell="Frame: “___ is between ___ and ___.”", tier2="Cover the hundreds digit.", watch="697 → 600 or 690. Response: “697 is between 690 and 700. 7 is 5 or more.”"),
    _gd(point="★★ Which numbers round to 380? 375 to 384.", steps="1. Check each number. 2. Find its two tens. 3. Circle it if it is closer to 380.", tell="“375 goes to 380. 385 goes to 390.”",
        ell="Say: “___ rounds to ___.”", tier2="Draw a 370 to 390 line.", watch="Circling 385. Response: “385 is halfway between 380 and 390: next ten.”"),
    _gd(point="★★★ Mona used the tens digit: 562 → 560.", steps="1. 562 is between 560 and 570. 2. Ones digit 2: before halfway. 3. 560.", tell="“Check the ones, not the tens.”",
        student="“Mona is wrong. The ones digit is 2, so 562 rounds to 560.”", ell="Frame: “Mona is ___ because ___.”", tier2="Draw 560 to 570 with 562 marked.",
        watch="Agreeing with Mona. Response: “Which ten is 562 closer to?”"),
    _gd(point="★★★ The greatest whole number that rounds to 50 is 54.", steps="1. List 50, 51 … 55. 2. Round each. 3. Find the last one that gives 50.", tell="“Numbers after 50 can round to 50 too.”",
        ell="Frame: “The greatest is ___ because ___.”", tier2="Use the T/F line 40 to 60.", watch="Saying true (only thinking below 50). Response: “Does 52 round to 50?”",
        reveals="Understands the range on both sides of a multiple. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="34 → 30, 145 → 150, 898 → 900.", ell="Read each number aloud. Say the arrow as “rounds to”.", tier2="Allow a number line.", watch="145 → 140. Response: “A 5 goes to the next ten.”",
        reveals="The ones digit check and the 5 rule."),
    _gd(point="761 and 763 round to 760.", ell="Frame: “___ rounds to ___.”", tier2="Allow a 750 to 770 line.", watch="Circling 765. Response: “5 or more goes to 770.”",
        reveals="Students who circle all four need the instructional assistant pre-teach tomorrow."),
]): p["guide"] = g

# ---------- Year build upgrade (yb12, 24 Nov rules): spaced 4-box warm-up, student line, Introduce / How to do it /
# Tools on every note, Qatari money. The notes above stay; upgrade() adds the new parts in the _gd format.
from lessons import coins_svg
from defs._yb12 import upgrade_all, polygon
from defs._g4_fractions_b import fbars, R as FR_


def _nl(v, lo, hi):
    return [{"k": "numberline", "from": lo, "to": hi, "step": 1 if hi - lo <= 20 else 10 if hi - lo <= 200 else 100,
             "labels": [lo, (lo + hi) // 2, hi], "marks": [v]}]


L["warm"][3] = dict(low=dict(q=f'Find the total.{coins_svg([50, 25, 10, 10], grade="Grade 2")}', a="95 dh", slide="Find the total."),
                    high=dict(q=f'Find the total.{coins_svg([50, 25, 10, 10], grade="Grade 2")}', a="95 dh", slide="Find the total."))
L["warm_domains"] = ["Multiply", "Fractions", "Shapes", "Money"]
L["warm4"] = [
    dict(q='<p class="big">7 × 4 =</p>', a="28", slide="7 × 4 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Count the sides.<div class="vis">{polygon(8, r=56)}</div><p class="frame">{BOX} sides</p>', a="8 sides (an octagon)",
         slide="Count the sides of the shape. ___ sides", strand="Geometry", when="last term", calc=False),
    dict(q=f'Circle the <b>greater</b> fraction.{fbars([FR_(7, 3, lab=(3, 7)), FR_(7, 6, lab=(6, 7))], unit=200, h=40)}', a="6/7",
         slide="Circle the greater fraction: 3/7 or 6/7.", strand="Fractions", when="last month", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 10, 10], grade="Grade 2")}</div><p class="frame">{BOX} dh</p>', a="95 dh",
         slide="Find the total: 50 dh, 25 dh, 10 dh and 10 dh. ___ dh", strand="Money", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will round a number to the nearest 10. We find the 2 tens it is between and pick the closer one."
L["guide"]["Warm-up"] = "<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, shapes, fractions, money.</p>"
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have shape cards, fraction strips and play coins (50 dh, 25 dh, 10 dh) ready.")
L["learn_guide"] = L["learn_guide"].replace("<h4>Teaching point</h4>", "<h4>Introduce</h4><p>In this part we learn to round to the nearest 10.</p><h4>Teaching point</h4>", 1)
S3 = ["Find the 2 tens: before and after.", "Is it before or after the red halfway mark?", "Pick the closer ten.", "Say: “___ rounded to the nearest 10 is ___.”"]
upgrade_all(L, "prereq", [
    ("In this problem we find the ones digit.", ["Say the number: 73.", "The last digit is the ones.", "Write 3."], [{"k": "pvchart", "cols": ["T", "O"], "digits": 73}]),
    ("In this problem we find the ten after 73.", ["Find 73 on the hundred square.", "Look along the row to the end: 80.", "Write 80."], [{"k": "hundred", "shade": [70, 73, 80]}] + _nl(73, 70, 80)),
    ("In this problem we find the multiples of 10.", ["Look at the last digit.", "Ends in 0: a multiple of 10.", "Circle 40 and 300."], [{"k": "hundred", "multiples": 10}]),
])
upgrade_all(L, "ido", [
    ("In this problem we round 73 to the nearest 10.", None, _nl(73, 70, 80)),
    ("In this problem we round 75. It is exactly halfway.", ["Find the 2 tens: 70 and 80.", "Count the jumps: 5 back, 5 on.", "Halfway goes to the next ten: 80."], _nl(75, 70, 80)),
    ("In this problem we round a 3-digit number: 144.", S3, _nl(144, 140, 150) + [{"k": "pvchart", "digits": 144}]),
])
upgrade_all(L, "wedo", [
    ("In this problem we round 78 to the nearest 10.", S3, _nl(78, 70, 80)),
    ("In this problem we round 304 to the nearest 10.", S3, _nl(304, 300, 310) + [{"k": "pvchart", "digits": 304}]),
    ("In this problem we round 153 to the nearest 10.", S3, _nl(153, 150, 160)),
    ("In this problem we find the numbers that round to 240.", ["Find the 2 tens for each number.", "Is it closer to 240?", "Circle 235, 239 and 244."], [{"k": "numberline", "from": 230, "to": 250, "step": 1, "labels": [230, 235, 240, 245, 250], "marks": [234, 235, 239, 244, 245, 248]}]),
])
upgrade_all(L, "youdo", [
    ("In this problem we round 27 to the nearest 10.", None, _nl(27, 20, 30)),
    ("In this problem we round 23 to the nearest 10.", None, _nl(23, 20, 30)),
    ("In this problem we round 45. It is on the halfway mark.", None, _nl(45, 40, 50)),
    ("In this problem we round 41, 79 and 99.", None, _nl(99, 90, 100) + [{"k": "hundred", "shade": [41, 79, 99]}]),
    ("In this problem we round 712, 125 and 697.", None, _nl(697, 690, 700) + [{"k": "pvchart", "digits": 712}]),
    ("In this problem we find the numbers that round to 380.", None, [{"k": "numberline", "from": 370, "to": 390, "step": 1, "labels": [370, 375, 380, 385, 390], "marks": [371, 375, 379, 381, 385, 389]}]),
    ("In this problem we check Mona. Mona says 562 rounds to 570.", None, _nl(562, 560, 570)),
    ("In this problem we find the greatest number that rounds to 50.", None, [{"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [40, 45, 50, 55, 60]}]),
])
upgrade_all(L, "exit", [
    ("In this problem we round 34, 145 and 898.", S3, _nl(145, 140, 150)),
    ("In this problem we find the numbers that round to 760.", ["Find the 2 tens for each number.", "Is it closer to 760?", "Circle 761 and 763."], [{"k": "numberline", "from": 750, "to": 770, "step": 1, "labels": [750, 755, 760, 765, 770], "marks": [761, 763, 765, 767]}]),
])


# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
SP = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def RN(n, ideas=None):
    lo = n // 10 * 10; hi = lo + 10; r = hi if n % 10 >= 5 else lo
    return SP([f"Make a floor line from {lo} to {hi} with tape. Mark {lo + 5} in red: halfway.", f"Stand on {n}.",
               f"Count the steps to {lo} ({n - lo}) and to {hi} ({hi - n}). {'On halfway: go to the next ten.' if n % 10 == 5 else 'Fewer steps is closer.'}"],
              [f"Draw a line from {lo} to {hi} with {lo + 5} in the middle.", f"Mark {n}.", f"Ring the closer ten: {r}."],
              f"“{n} is between {lo} and {hi}. {n} rounded to the nearest 10 is {r}.”",
              ideas or f"Use base 10: {n % 10} ones. Is it nearer 0 ones or 10 ones?", _nl(n, lo, hi))


_SUP = {
    "prereq": [
        SP(["Build 73 with 7 ten rods and 3 ones cubes.", "The loose cubes are the ones: 3."], ["Draw a T O chart.", "Write 7 and 3. Ring the O column."], "“The ones digit is the last digit.”", "Point and say: tens, ones.", [{"k": "pvchart", "cols": ["T", "O"], "digits": 73}]),
        SP(["Build 73 with rods and cubes.", "Add cubes until you can make another rod: 80."], ["Find 73 on a hundred square.", "Look along the row to the end: 80."], "“The next multiple of 10 after 73 is 80.”", "Count on in 1s from 73 to 80.", [{"k": "hundred", "shade": [70, 73, 80]}]),
        SP(["Build each number with rods and cubes.", "Only rods, no loose cubes: a multiple of 10."], ["Write each number.", "Ring the last digit. Is it 0?"], "“A multiple of 10 ends in 0.”", "300 is 30 rods: no loose cubes.", [{"k": "hundred", "multiples": 10}]),
    ],
    "ido": [RN(73), RN(75, "Ask: is 75 closer to 70 or 80? Neither: the rule takes it to 80."), RN(144, "Cover the hundreds digit: think 44.")],
    "wedo": [RN(78), RN(304, "300 ends in 0: it is a multiple of 10."), RN(153),
             SP(["Make a floor line 230 to 250.", "Stand on each number on the cards.", "Is 240 the closest ten? Keep the card."], ["Draw a line 230 to 250.", "Mark 235 and 245 in red.", "Numbers from 235 to 244 round to 240."],
                "“A number rounds to 240 if 240 is the closest ten.”", "Check the numbers next to 240 first: 239 and 244.", [{"k": "numberline", "from": 230, "to": 250, "step": 1, "labels": [230, 235, 240, 245, 250], "marks": [234, 235, 239, 244, 245, 248]}])],
    "youdo": [RN(27), RN(23), RN(45, "Point to the red halfway mark: a 5 goes to the next ten."),
              SP(["Build each number with rods and cubes.", "Look at the loose cubes: 0 to 4 stay, 5 to 9 make the next ten."], ["Draw a short line for each: 40 to 50, 70 to 80, 90 to 100.", "Mark the number. Ring the closer ten."],
                 "“99 is between 90 and 100. It is closer to 100.”", "Do 41 first, then 79, then 99.", _nl(99, 90, 100)),
              SP(["Cover the hundreds digit of each number.", "Round the last 2 digits: 12 to 10, 25 to 30, 97 to 100.", "Put the hundreds back: 710, 130, 700."], ["Draw a short line for each: 710 to 720, 120 to 130, 690 to 700.", "Mark the number. Ring the closer ten."],
                 "“Only the tens and ones change. 697 is between 690 and 700.”", "Do 712 first.", _nl(697, 690, 700)),
              SP(["Make a floor line 370 to 390.", "Stand on each number.", "Keep the cards where 380 is the closest ten."], ["Draw a line 370 to 390.", "Mark 375 and 385 in red.", "375 to 384 round to 380."],
                 "“375 goes to 380. 385 goes to 390.”", "Check 379 and 381 first.", [{"k": "numberline", "from": 370, "to": 390, "step": 1, "labels": [370, 375, 380, 385, 390], "marks": [371, 375, 379, 381, 385, 389]}]),
              RN(562, "Ask: which digit tells us? The ones, not the tens."),
              SP(["Make a floor line 40 to 60.", "Stand on 50. Walk forward: 51, 52, 53, 54 still round to 50.", "55 goes to 60."], ["Draw a line 40 to 60.", "Shade every number that rounds to 50: 45 to 54."],
                 "“Numbers after 50 can round to 50 too.”", "Round 52 first. Does it round to 50?", [{"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [40, 45, 50, 55, 60], "marks": [49, 54, 55]}])],
    "exit": [RN(145, "Exit ticket: support only after the student tries alone."),
             SP(["Make a floor line 750 to 770.", "Stand on each number.", "Keep the cards where 760 is the closest ten."], ["Draw a line 750 to 770 with 755 and 765 in red.", "Mark each number."],
                "“765 is halfway: it goes to 770.”", "Exit ticket: support only after the student tries alone.", [{"k": "numberline", "from": 750, "to": 770, "step": 1, "labels": [750, 755, 760, 765, 770], "marks": [761, 763, 765, 767]}])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _gd(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 4.", steps=["7 × 4 is 7 groups of 4.", "Double 7 = 14. Double again = 28.", "Write 28."],
        point="× 4 is double, then double again: 7, 14, 28.", ell="Frame: “7 × 4 = ___.”", tier2="Give a multiplication chart.",
        watch="Writing 11 (7 + 4). Response: “× means groups of.”", tools=[{"k": "multchart", "col": 4, "hit": [7, 4]}, {"k": "equalgroups", "groups": 7, "each": 4, "total": 28}],
        support=SP(["Make 7 groups of 4 counters.", "Count in 4s: 28."], ["Draw 7 rows of 4 dots.", "Count each row in 4s."], "“Double 7 is 14. Double 14 is 28.”", "Count in 4s on fingers.", [{"k": "equalgroups", "groups": 7, "each": 4, "total": 28}])),
    _gd(intro="In this box we count the sides of a shape.", steps=["Put a dot on one side.", "Count each side once: 8.", "Write 8 sides."],
        point="Each straight edge is a side. This shape is an octagon: 8 sides.", ell="Frame: “It has ___ sides.”", tier2="Give a shape card to touch.",
        watch="Counting a side twice. Response: “Start at the dot. Stop when you get back.”", tools=[{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}],
        support=SP(["Put a counter on each side of an octagon card.", "Count the counters: 8."], ["Draw the shape.", "Number each side 1 to 8."], "“Octagon: 8 sides.”", "Make the shape with 8 straws.", [{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}])),
    _gd(intro="In this box we compare 3 sevenths and 6 sevenths.", steps=["Both are sevenths: same-size parts.", "6 parts is more than 3 parts.", "Circle 6 sevenths."],
        point="Same denominator: same-size parts, so more parts is greater.", ell="Frame: “6 sevenths is greater than 3 sevenths.”", tier2="Give a sevenths strip.",
        watch="Circling 3 sevenths. Response: “Which has more shaded?”", tools=[{"k": "fractionbar", "den": 7, "shaded": 3}, {"k": "fractionbar", "den": 7, "shaded": 6}],
        support=SP(["Shade 3 and 6 parts on 2 sevenths strips.", "Lay them side by side."], ["Draw 2 bars in 7 parts.", "Shade 3 and 6."], "“Same-size parts: count the parts.”", "Use 7 cubes: 3 red, then 6 red.", [{"k": "fractionbar", "den": 7, "shaded": 6}])),
    _gd(intro="In this box we find the total of the coins.", steps=["50 dh + 25 dh = 75 dh.", "75 + 10 = 85. 85 + 10 = 95.", "Write 95 dh."],
        point="Start with the biggest coin, then count on.", ell="Frame: “The total is ___ dh.”", tier2="Give play coins.",
        watch="Writing 4 (counting coins). Response: “Count the value on each coin.”", tools=[{"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 2", "total": False}],
        support=SP(["Put down 50 dh, 25 dh, 10 dh, 10 dh.", "Count on: 50, 75, 85, 95."], ["Draw the coins.", "Write the running total under each coin."], "“Biggest coin first. Count on.”", "Is 95 dh more than QR 1? No: QR 1 is 100 dh.", [{"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 2", "total": False}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [7]}, {"k": "multchart", "col": 4, "hit": [7, 4]}],
        [{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides", "angles"]}],
        [{"k": "fractionbar", "den": 7, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "3/7", "show": "?"}]}],
        [{"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 2", "total": False}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 95, "+10"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 73}, {"k": "base10", "a": 73, "op": "show", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 73, "split": True}],
        [{"k": "hundred", "shade": [70, 73, 80]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [73]}, {"k": "zoomline", "n": 73, "from": 70, "to": 80, "showHalf": True, "round": "10"}],
        [{"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10}],
    ],
    "ido": [
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [73]}, {"k": "zoomline", "n": 73, "from": 70, "to": 80, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 73}],
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [75]}, {"k": "zoomline", "n": 75, "from": 70, "to": 80, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 75}],
        [{"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": [140, 145, 150], "marks": [144]}, {"k": "zoomline", "n": 144, "from": 140, "to": 150, "showHalf": True, "round": "10"}, {"k": "pvchart", "digits": 144}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [78]}, {"k": "zoomline", "n": 78, "from": 70, "to": 80, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 78}],
        [{"k": "numberline", "from": 300, "to": 310, "step": 1, "labels": [300, 305, 310], "marks": [304]}, {"k": "zoomline", "n": 304, "from": 300, "to": 310, "showHalf": True, "round": "10"}, {"k": "pvchart", "digits": 304}],
        [{"k": "numberline", "from": 150, "to": 160, "step": 1, "labels": [150, 155, 160], "marks": [153]}, {"k": "zoomline", "n": 153, "from": 150, "to": 160, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 153}],
        [{"k": "numberline", "from": 230, "to": 250, "step": 1, "labels": [230, 235, 240, 245, 250], "marks": [234, 235, 239, 244, 245, 248]}, {"k": "zoomline", "n": 234, "from": 230, "to": 250, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 234}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [27]}, {"k": "zoomline", "n": 27, "from": 20, "to": 30, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 27}],
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [23]}, {"k": "zoomline", "n": 23, "from": 20, "to": 30, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 23}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [45]}, {"k": "zoomline", "n": 45, "from": 40, "to": 50, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}],
        [{"k": "numberline", "from": 90, "to": 100, "step": 1, "labels": [90, 95, 100], "marks": [99]}, {"k": "zoomline", "n": 99, "from": 90, "to": 100, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 99}],
        [{"k": "numberline", "from": 690, "to": 700, "step": 1, "labels": [690, 695, 700], "marks": [697]}, {"k": "zoomline", "n": 697, "from": 690, "to": 700, "showHalf": True, "round": "10"}, {"k": "pvchart", "digits": 712}],
        [{"k": "numberline", "from": 370, "to": 390, "step": 1, "labels": [370, 375, 380, 385, 390], "marks": [371, 375, 379, 381, 385, 389]}, {"k": "zoomline", "n": 371, "from": 370, "to": 390, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 371}],
        [{"k": "numberline", "from": 560, "to": 570, "step": 1, "labels": [560, 565, 570], "marks": [562]}, {"k": "zoomline", "n": 562, "from": 560, "to": 570, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 562}],
        [{"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [40, 45, 50, 55, 60]}, {"k": "zoomline", "n": 49, "from": 40, "to": 60, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 49}],
    ],
    "exit": [
        [{"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": [140, 145, 150], "marks": [145]}, {"k": "zoomline", "n": 145, "from": 140, "to": 150, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 145}],
        [{"k": "numberline", "from": 750, "to": 770, "step": 1, "labels": [750, 755, 760, 765, 770], "marks": [761, 763, 765, 767]}, {"k": "zoomline", "n": 761, "from": 750, "to": 770, "showHalf": True, "round": "10"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 761}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 28}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}),
        ({"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 3}, {"k": "fractionbar", "den": 7, "shaded": 3}),
        ({"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 2", "total": False}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 95, "+10"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 73, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 73}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": 73}, {"k": "hundred", "shade": [70, 73, 80]}),
        ({"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10}),
    ],
    "ido": [
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [73]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [73]}),
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [75]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [75]}),
        ({"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": [140, 145, 150], "marks": [144]}, {"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": [140, 145, 150], "marks": [144]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [78]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": [70, 75, 80], "marks": [78]}),
        ({"k": "numberline", "from": 300, "to": 310, "step": 1, "labels": [300, 305, 310], "marks": [304]}, {"k": "numberline", "from": 300, "to": 310, "step": 1, "labels": [300, 305, 310], "marks": [304]}),
        ({"k": "numberline", "from": 150, "to": 160, "step": 1, "labels": [150, 155, 160], "marks": [153]}, {"k": "numberline", "from": 150, "to": 160, "step": 1, "labels": [150, 155, 160], "marks": [153]}),
        ({"k": "numberline", "from": 230, "to": 250, "step": 1, "labels": [230, 235, 240, 245, 250], "marks": [234, 235, 239, 244, 245, 248]}, {"k": "numberline", "from": 230, "to": 250, "step": 1, "labels": [230, 235, 240, 245, 250], "marks": [234, 235, 239, 244, 245, 248]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [27]}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [27]}),
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [23]}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [23]}),
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [45]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [45]}),
        ({"k": "base10", "a": 99, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 90, "to": 100, "step": 1, "labels": [90, 95, 100], "marks": [99]}),
        ({"k": "numberline", "from": 690, "to": 700, "step": 1, "labels": [690, 695, 700], "marks": [697]}, {"k": "numberline", "from": 690, "to": 700, "step": 1, "labels": [690, 695, 700], "marks": [697]}),
        ({"k": "numberline", "from": 370, "to": 390, "step": 1, "labels": [370, 375, 380, 385, 390], "marks": [371, 375, 379, 381, 385, 389]}, {"k": "numberline", "from": 370, "to": 390, "step": 1, "labels": [370, 375, 380, 385, 390], "marks": [371, 375, 379, 381, 385, 389]}),
        ({"k": "numberline", "from": 560, "to": 570, "step": 1, "labels": [560, 565, 570], "marks": [562]}, {"k": "numberline", "from": 560, "to": 570, "step": 1, "labels": [560, 565, 570], "marks": [562]}),
        ({"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [40, 45, 50, 55, 60]}, {"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [40, 45, 50, 55, 60]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": [140, 145, 150], "marks": [145]}, {"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": [140, 145, 150], "marks": [145]}),
        ({"k": "numberline", "from": 750, "to": 770, "step": 1, "labels": [750, 755, 760, 765, 770], "marks": [761, 763, 765, 767]}, {"k": "numberline", "from": 750, "to": 770, "step": 1, "labels": [750, 755, 760, 765, 770], "marks": [761, 763, 765, 767]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the two tens and halfway are found; students write the rounded number
add_problem(L, "wedo", dict(wide=True, prompt="Round 86 to the nearest 10.", svg=rline(80, 90, 10, value=86),
                            work=f'<p class="frame">86 is between 80 and 90. It is after halfway. 86 rounds to {BOX}</p>', a="90",
                            notes="Partly worked: the two tens and halfway are found. Students write the closer ten."),
            dict(intro="In this problem we finish the last step.", point="86 is after the red halfway mark, 85, so it is closer to 90.",
                 steps=["Read the line together: 86 is between 80 and 90.", "It is after halfway.", "Students write 90."],
                 say="“86 is between 80 and 90. It is after halfway. Which ten is closer?”", student="“86 rounded to the nearest 10 is 90.”",
                 ell="Frame: “86 rounds to ___.”", tier2="Count the jumps: 6 back to 80, 4 on to 90.",
                 watch="Writing 80 (reads the tens digit). Response: “After halfway: the next ten.”",
                 stuck="Reteach the prerequisite: the ten before and after. Find 86 on a hundred square and look along the row: 80 and 90.", tools=_nl(86, 80, 90)),
            RN(86), best=[{"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": [80, 85, 90], "marks": [86]}, {"k": "zoomline", "n": 86, "from": 80, "to": 90, "showHalf": True, "round": "10"},
                          {"k": "pvchart", "cols": ["T", "O"], "digits": 86}],
            tools=({"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": [80, 85, 90], "marks": [86]}, {"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": [80, 85, 90], "marks": [86]}), at=0)
_B = "Reteach the prerequisite: the ten before and after. Find the number on a hundred square and look along the row."
_H = "Reteach the prerequisite: halfway. On a 0 to 10 line, 5 is in the middle. A 5 goes to the next ten."
_O = "Reteach the prerequisite: the ones digit. Write the number in a T | O chart and ring the ones."
_3 = "Reteach the prerequisite: cover the hundreds digit and round the last 2 digits, then put the hundreds back."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: tens and ones. Build 73 with 7 rods and 3 cubes. The cubes are the ones."), (None, None),
               (None, "Reteach the prerequisite: count in 10s on a hundred square. Every number in the last column ends in 0.")],
    "ido": [(None, _B), (None, _H), (None, _3)],
    "wedo": [(None, None), (None, _O), (None, "Reteach the prerequisite: 300 is a multiple of 10. Count in 10s from 290: 290, 300, 310."), (None, _O), (None, _H)],
    "youdo": [(None, _B), (None, _B), (None, _H), (None, _O), (None, _3), (None, _H), (None, _O),
              (None, "Reteach the prerequisite: round each number from 45 to 55. Mark them on a 40 to 60 line.")],
    "exit": [("“Read it yourself. Check the ones digit.”", _O), ("“Read it yourself. Round each number.”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Round to the nearest 10" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
