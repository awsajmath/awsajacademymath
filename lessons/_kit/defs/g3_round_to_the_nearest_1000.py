"""G3 · Round to the nearest 1,000.
Sources: WRM Y4 Autumn Block 1 (Place value) Step 16 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_rounding.py): big rounding number lines
from one thousand to the next in steps of 100 with the halfway mark (…500) in red and an orange arrow to the number,
then the Th | H | T | O chart with counters (look at the hundreds). Number line first, the hundreds rule second
(Guide D: never the rule alone). Say "the thousand before / the next thousand", not "round up / round down"."""
from lessons import BOX, SBOX, choices, _gd
from defs._g3_rounding import rline
from defs._g3_place_value import pv4
from defs._cc_b2 import finish
from defs.g3_add_up_to_two_4_digit_numbers_no_exchange import big, fr, PV
from defs._g4_fractions_b import fbars, R
from lessons import notes_svg

NL = lambda lo, hi, at: {"k": "numberline", "from": lo, "to": hi, "step": 100, "labels": [lo, (lo + hi) // 2, hi], "marks": [at]}
RL = lambda lo, v, **k: rline(lo, lo + 1000, 10, value=v, labels=[lo, lo + 500, lo + 1000], **k)
STEM = f'<p class="frame">It is closer to {BOX}.</p>'

L = dict(
    id="G3_Round_to_the_nearest_1000", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "pv1000", "pv100"],
    grade="Grade 3",
    title="Round to the nearest 1,000",
    ican="I can round a 4-digit number to the nearest 1,000.",
    ccss="3.NBT.A.1, 4.NBT.A.3",
    wrm="WRM Year 4 · Autumn Block 1 · Step 16",
    student_intro="In this lesson we will round numbers to the nearest 1,000. We find the closer thousand.",
    warm4=[
        dict(q=big("8 × 5 ="), a="40", slide="8 × 5 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big(f"QR 2 = {BOX} dirhams"), a="200 dirhams",
             slide="QR 2 = ___ dirhams", strand="Money", when="last term"),
        dict(q=f'Write 7/4 as a mixed number.{big(f"7/4 = {BOX}")}',
             a="1 3/4", slide="Write 7/4 as a mixed number.", strand="Fractions", when="last month"),
        dict(q=big("2 × 3 × 4 ="), a="24", slide="2 × 3 × 4 = ___", strand="Multiply", when="last term", calc=True),
    ],
    prereq=[
        dict(q=big(f"3,000 + 1,000 = {BOX}"), calc=False, a="4,000", slide="Count on 1,000: 3,000 + 1,000 = ___"),
        dict(q=f'Round 583 to the nearest 100.{big(BOX)}', a="600", slide="Round 583 to the nearest 100."),
        dict(q=f'4,823 is between 4,000 and {SBOX}.', a="5,000", slide="4,823 is between 4,000 and ___."),
    ],
    intro=dict(
        vocab=[("nearest", "the closest"),
               ("halfway", "the middle: 500 more than the thousand"),
               ("multiple", "1,000, 2,000, 3,000 ... are multiples of 1,000")],
        svg=RL(2000, 2400, nearer=True),
        rule="Find the 2 thousands it is between. Look at the hundreds digit. 0 to 4: the thousand before. 5 to 9: the next thousand.",
        stem="___ is between ___ and ___. It is closer to ___. It rounds to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 2,400 to the nearest 1,000.", svg=RL(2000, 2400), work=STEM, a="2,000"),
        dict(wide=True, prompt="Round 5,750 to the nearest 1,000.", svg=RL(5000, 5750), work=STEM, a="6,000"),
        dict(prompt="This is 4,351. Look at the hundreds. Round to the nearest 1,000.", svg=pv4(4, 3, 5, 1), work=big(BOX), a="4,000 (3 hundreds: the thousand before)"),
    ],
    wedo=[
        dict(wide=True, prompt="Round 7,800 to the nearest 1,000.", svg=RL(7000, 7800), work=STEM, a="8,000 (200 to 8,000, 800 to 7,000)"),
        dict(prompt="This is 1,602. Look at the hundreds. Round to the nearest 1,000.", svg=pv4(1, 6, 0, 2), work=big(BOX), a="2,000 (6 hundreds: the next thousand)"),
        dict(prompt="Circle the numbers that round to 4,000.", work=choices(["3,300", "3,850", "4,230", "4,800"]), a="3,850 and 4,230"),
        dict(prompt="Rania says 6,432 rounds to 5,000. Is Rania correct?", work=choices(["Yes", "No"]) + big(f"6,432 rounds to {BOX}"),
             a="No. 6,432 is between 6,000 and 7,000. It rounds to 6,000."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Round 2,700 to the nearest 1,000.", svg=RL(2000, 2700), work=STEM, a="3,000"),
        dict(stars=1, wide=True, prompt="Round 9,200 to the nearest 1,000.", svg=RL(9000, 9200), work=STEM, a="9,000"),
        dict(stars=1, prompt="This is 3,260. Round to the nearest 1,000.", svg=pv4(3, 2, 6, 0), work=big(BOX), a="3,000"),
        dict(stars=2, prompt="Round each number to the nearest 1,000.", work=big(f"3,500 → {BOX}") + big(f"1,795 → {BOX}") + big(f"4,591 → {BOX}"),
             a="4,000 · 2,000 · 5,000"),
        dict(stars=2, prompt="Circle the numbers that round to 9,000.", work=choices(["8,600", "8,590", "8,340", "9,105", "938", "9,566"]),
             a="8,600, 8,590 and 9,105"),
        dict(stars=2, prompt="Round 2,463 to the nearest 10, 100 and 1,000.", work=fr(f"10: {BOX}") + fr(f"100: {BOX}") + fr(f"1,000: {BOX}"),
             a="2,460 · 2,500 · 2,000"),
        dict(stars=3, prompt="3,?48 rounds to 4,000. Circle the digits that can be ?.", work=choices([str(d) for d in range(10)]),
             a="5, 6, 7, 8 or 9"),
        dict(stars=3, prompt="Noor rounds a number to the nearest 1,000. She gets 3,000. Circle the numbers it can be.",
             work=choices(["2,400", "2,500", "2,950", "3,499", "3,500"]), a="2,500, 2,950 and 3,499"),
    ],
    exit=[
        dict(prompt="Round 5,300 to the nearest 1,000.", work=fr(f"5,000 and {BOX}") + fr(f"It rounds to {BOX}."),
             a="Between 5,000 and 6,000. It rounds to 5,000."),
        dict(prompt="Round 2,904 to the nearest 10, 100 and 1,000.", work=fr(f"10: {BOX}") + fr(f"100: {BOX}") + fr(f"1,000: {BOX}"),
             a="2,900 · 2,900 · 3,000"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 16 · Round to the nearest 1,000"
L["guide_url"] = "https://drive.google.com/file/d/12wgFieiBu6W1ag0zyx1fcJkcNsYTgrqj/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number rounds to the closer multiple of 1,000, found on a number line or by looking at the hundreds digit: “___ is between ___ and ___. It is closer to ___. It rounds to ___.”</p>
<div class="dnm"><b>Do not miss:</b> number line first, the hundreds rule second. For the nearest 1,000 look at the hundreds digit, not the thousands or the ones. The answer always ends in 000. Halfway (…500) goes to the next thousand.</div>
<h4>Key model</h4><p>A number line from one thousand to the next in steps of 100, halfway (…500) in red. Then the Th | H | T | O chart: look at the hundreds.</p>
<h4>Avoid</h4><p>“Round up / round down” (it leads to 6,432 → 5,432). Say “the thousand before / the next thousand”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: multiply, money, fractions, multiply three numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 1,000s: 3,000.</li><li>Round to the nearest 100: 583 → 600.</li><li>The two thousands a number is between: 4,823 → 4,000 and 5,000.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name the two thousands a number is between, run the instructional assistant pre-teach: a counting stick 0 to 10,000 and “before / after 4,823”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>nearest</b> = the closest</li><li><b>halfway</b> = the middle: 500 more than the thousand</li><li><b>multiple</b> = 1,000, 2,000, 3,000 ... are multiples of 1,000</li></ul>
<h4>Teacher words</h4><ul><li>“Which two thousands is it between?”</li><li>“Mark halfway: 500 along.”</li><li>“Count the jumps of 100 to each end. Which is fewer?”</li><li>“To round to the nearest 1,000, which place do we look at?” (The hundreds.)</li></ul>
<h4>Routine</h4><p>Find the two thousands, place the number, compare to halfway, say the stem, write the answer.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2,400 on the line: 4 jumps to 2,000, 6 jumps to 3,000: 2,000.</li><li>5,750 past halfway: 6,000.</li><li>4,351 on the chart: 3 hundreds, so the thousand before: 4,000.</li></ol>
<h4>Watch for</h4><ul><li><b>Looks at the thousands digit:</b> “For the nearest 1,000, look at the hundreds.”</li><li><b>Rounds to 100 by habit (5,750 → 5,800):</b> “Nearest 1,000. The answer ends in 000.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the two thousands; partner B says “It is closer to ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>7,800 → 7,000:</b> “200 to 8,000, 800 to 7,000. Which is less?”</li><li><b>Rania (6,432 → 5,000):</b> “Which two thousands is 6,432 between?”</li></ul>
<h4>If stuck</h4><p>Give a line with only the two thousands and halfway. Forced choice: “Closer to 2,000 or 3,000?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines 0 to 10,000 and place value charts on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: two thousands, the line, closer, then the hundreds rule. Leave the missing digit and Noor until nearest 1,000 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5,300 → 5,000 with the full stem. Shows: the whole method.</li><li>2,904 → 2,900, 2,900, 3,000. Shows: keeps 10, 100 and 1,000 apart.</li></ul>
<h4>Show call</h4><p>“Explain why 6,500 rounds to 7,000.” (Halfway goes to the next thousand.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is between ___ and ___.” “It is closer to ___.” “I look at the hundreds digit. It is ___, so ___.”</p><h4>Support</h4><p>Number lines in steps of 100, a counting stick, a Th | H | T | O chart and counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: multiply, money, fractions, multiply three numbers.",
    ell="Point to the key word in each box: “dirhams”, “mixed number”.",
    tier2="Read the boxes aloud. Have a multiplication chart, play QR 1 notes and fraction strips.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this lesson we will round numbers to the nearest 1,000. We find the closer thousand.",
    point="Rounding finds the closer thousand. Halfway is 500 more, so the hundreds digit tells us which side of halfway we are on.",
    ell="Pre-teach nearest, halfway, multiple. Gesture “closer” with two hands.",
    student="“___ is between ___ and ___. It is closer to ___. It rounds to ___.” Choral, partner, alone.",
    tier2="Number line first: count the jumps of 100 to each end. The hundreds rule comes after.",
    watch="Students who say “round down” and change the thousands (6,432 → 5,000). Response: “Which two thousands is it between?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count on 1,000 from 3,000.", point="3 thousands and 1 more thousand is 4 thousands.",
             steps=["Say 3 thousands.", "Count on 1 thousand.", "4 thousands: 4,000."],
             ell="Choral count with a clap.", tier2="Use a counting stick from 0 to 10,000.",
             watch="Writing 3,001 or 3,100. Response: “We add 1 thousand.”",
             tools=[{"k": "numberline", "from": 0, "to": 5000, "step": 1000, "labels": "all"}],
             stuck="Gate: run the instructional assistant pre-teach with a counting stick."),
        dict(intro="In this problem we round 583 to the nearest 100.", point="583 is between 500 and 600; 83 is past halfway (50): 600.",
             steps=["583 is between 500 and 600.", "Halfway is 550.", "583 is past halfway: 600."],
             ell="Frame: “It is closer to ___.”", tier2="Number line 500 to 600.",
             watch="Writing 500. Response: “Is 583 before or after halfway?”", tools=[NL(500, 600, 583) | {"step": 10}]),
        dict(intro="In this problem we find the next thousand after 4,823.", point="4,823 has 4 thousands, so it is between 4,000 and 5,000.",
             steps=["Read the thousands: 4.", "The thousand before is 4,000.", "The next thousand is 5,000."],
             ell="Frame: “___ is between ___ and ___.”", tier2="Arrow on a counting stick.",
             watch="Writing 4,900. Response: “The next thousand ends in 000.”", tools=[NL(4000, 5000, 4823)]),
    ],
    "ido": [
        dict(intro="In this problem we round 2,400 on the number line.", point="4 jumps of 100 to 2,000, 6 jumps to 3,000: closer to 2,000.",
             steps=["The two thousands: 2,000 and 3,000.", "Halfway: 2,500.", "2,400 is before halfway.", "It rounds to 2,000."],
             say="“Count the jumps to each end. Which is fewer?”", student="“2,400 is closer to 2,000. It rounds to 2,000.”",
             ell="Point to each end. Frame: “It is closer to ___.”", tier2="Count the jumps with a finger: 4, then 6.",
             watch="Writing 2,000 because “2 is small”. Response: “Show me on the line: how many jumps?”", tools=[NL(2000, 3000, 2400)]),
        dict(intro="In this problem we round 5,750 on the number line.", point="5,750 is past halfway (5,500): closer to 6,000.",
             steps=["The two thousands: 5,000 and 6,000.", "Halfway: 5,500.", "5,750 is after halfway.", "It rounds to 6,000."],
             say="“Is it before or after halfway?”", student="“5,750 is closer to 6,000.”",
             ell="Frame: “It is after halfway, so ___.”", tier2="Forced choice: “5,000 or 6,000?”",
             watch="Writing 5,800 (nearest 100). Response: “Nearest 1,000: the answer ends in 000.”", tools=[NL(5000, 6000, 5750)]),
        dict(intro="In this problem we round 4,351 with the chart.", point="The hundreds digit is 3 (0 to 4): the thousand before, 4,000.",
             steps=["Find the hundreds: 3.", "3 is 0 to 4.", "Keep 4 thousands: 4,000."],
             say="“Which place do we look at?”", student="“I look at the hundreds digit. It is 3, so 4,000.”",
             ell="Point to the hundreds heading.", tier2="Check on a line 4,000 to 5,000.",
             watch="Looking at the 5 tens and writing 5,000. Response: “For 1,000 look at the hundreds.”", tools=[PV(4351), NL(4000, 5000, 4351)]),
    ],
    "wedo": [
        dict(intro="In this problem we round 7,800.", point="200 to 8,000, 800 to 7,000: closer to 8,000.",
             steps=["The two thousands: 7,000 and 8,000.", "7,800 is after halfway.", "It rounds to 8,000."],
             ell="Partners: A points, B says “closer to ___”.", tier2="Count jumps: 2 to 8,000, 8 to 7,000.",
             watch="Writing 7,000 (keeps the thousands). Response: “200 or 800: which is less?”", tools=[NL(7000, 8000, 7800)]),
        dict(intro="In this problem we round 1,602 with the chart.", point="6 hundreds (5 to 9): the next thousand, 2,000.",
             steps=["Find the hundreds: 6.", "6 is 5 to 9.", "The next thousand: 2,000."],
             ell="Frame: “The hundreds digit is ___, so ___.”", tier2="Check on a line 1,000 to 2,000.",
             watch="Writing 1,600. Response: “Nearest 1,000. It ends in 000.”", tools=[PV(1602), NL(1000, 2000, 1602)]),
        dict(intro="In this problem we find the numbers that round to 4,000.", point="From 3,500 up to 4,499 rounds to 4,000: 3,850 and 4,230.",
             steps=["Round each number.", "3,300 → 3,000. 3,850 → 4,000.", "4,230 → 4,000. 4,800 → 5,000.", "Circle 3,850 and 4,230."],
             ell="Frame: “___ rounds to ___.”", tier2="Place each number on a line 3,000 to 5,000.",
             watch="Circling only 4,230 (starts with 4). Response: “3,850: is it closer to 3,000 or 4,000?”",
             tools=[{"k": "numberline", "from": 3000, "to": 5000, "step": 100, "labels": [3000, 3500, 4000, 4500, 5000], "marks": [3300, 3850, 4230, 4800]}]),
        dict(intro="In this problem we check Rania.", point="6,432 is between 6,000 and 7,000: it rounds to 6,000.",
             steps=["The two thousands: 6,000 and 7,000.", "Hundreds digit 4: the thousand before.", "6,000. Circle No."],
             say="“Is 5,000 next to 6,432?”", student="“Rania is not correct. It rounds to 6,000.”",
             ell="Frame: “Rania is not correct because ___.”", tier2="Show 6,432 on a line 6,000 to 7,000.",
             watch="Agreeing with Rania (“round down” takes 1 off). Response: “Rounding gives the closer thousand, not 1 less.”",
             tools=[NL(6000, 7000, 6432)], reveals="Whether the student uses the two thousands."),
    ],
    "youdo": [
        dict(intro="In this problem we round 2,700.", point="After halfway: 3,000.",
             steps=["1. Find the two thousands.", "2. Is it before or after halfway?", "3. Write the closer thousand."],
             tell="“Look at the red halfway mark.”", ell="Frame: “It is closer to ___.”",
             tier2="Count the jumps to each end.", watch="Writing 2,000. Response: “Is 2,700 after halfway?”", tools=[NL(2000, 3000, 2700)]),
        dict(intro="In this problem we round 9,200.", point="Before halfway: 9,000.",
             steps=["1. Find the two thousands.", "2. Is it before or after halfway?", "3. Write the closer thousand."],
             tell="“The arrow is near the start.”", ell="Frame: “It is closer to ___.”",
             tier2="Forced choice: “9,000 or 10,000?”", watch="Writing 10,000. Response: “Count the jumps: 2 or 8?”", tools=[NL(9000, 10000, 9200)]),
        dict(intro="In this problem we round 3,260 with the chart.", point="2 hundreds: the thousand before, 3,000.",
             steps=["1. Find the hundreds digit.", "2. 0 to 4: the thousand before.", "3. Write 3,000."],
             tell="“Look at the hundreds only.”", ell="Frame: “The hundreds digit is ___, so ___.”",
             tier2="Cover the tens and ones with a card.", watch="Writing 3,300. Response: “Nearest 1,000. It ends in 000.”", tools=[PV(3260)]),
        dict(intro="In this problem we round 3 numbers.", point="3,500 is halfway: the next thousand. 1,795 → 2,000. 4,591 → 5,000.",
             steps=["1. Look at the hundreds digit.", "2. 5 to 9: the next thousand.", "3. 0 to 4: the thousand before."],
             tell="“Halfway (5) goes to the next thousand.”", ell="Frame: “___ rounds to ___.”",
             tier2="Use a number line for each.", watch="Writing 3,000 for 3,500. Response: “Halfway goes to the next thousand.”",
             tools=[NL(3000, 4000, 3500), NL(1000, 2000, 1795)]),
        dict(intro="In this problem we find the numbers that round to 9,000.", point="8,500 up to 9,499: 8,600, 8,590 and 9,105.",
             steps=["1. Round each number.", "2. Is it 9,000?", "3. Circle it."],
             tell="“938 is less than 1,000. Look carefully.”", ell="Frame: “___ rounds to 9,000.”",
             tier2="Round one number at a time on a line.", watch="Circling 938 (it has a 9). Response: “938 is between 0 and 1,000.”",
             tools=[{"k": "numberline", "from": 8000, "to": 10000, "step": 100, "labels": [8000, 8500, 9000, 9500, 10000], "marks": [8600, 8590, 8340, 9105, 9566]}]),
        dict(intro="In this problem we round 2,463 three ways.", point="Nearest 10: 2,460. Nearest 100: 2,500. Nearest 1,000: 2,000.",
             steps=["1. Nearest 10: look at the ones (3).", "2. Nearest 100: look at the tens (6).", "3. Nearest 1,000: look at the hundreds (4)."],
             tell="“Each time, look at the place one to the right.”", ell="Frame: “To the nearest ___, it is ___.”",
             tier2="Write 2,463 in a chart and point to each place.", watch="Writing 2,500 for the nearest 1,000. Response: “The hundreds digit is 4.”",
             tools=[PV(2463)], reveals="Keeps 10, 100 and 1,000 apart."),
        dict(intro="In this problem we find the missing hundreds digit.", point="To round to 4,000 from 3,?48, the hundreds digit is 5 to 9.",
             steps=["1. 3,?48 is between 3,000 and 4,000.", "2. To go to 4,000 it must be halfway or more.", "3. Circle 5, 6, 7, 8, 9."],
             tell="“The ? is the hundreds digit.”", ell="Frame: “The digit can be ___.”",
             tier2="Try each digit on a line 3,000 to 4,000.", watch="Circling only 5. Response: “Try 3,948. What does it round to?”",
             tools=[NL(3000, 4000, 3548)], reveals="Reasons about the hundreds rule."),
        dict(intro="In this problem we find the numbers Noor can have.", point="2,500 up to 3,499 rounds to 3,000: 2,500, 2,950 and 3,499.",
             steps=["1. Round each number.", "2. Does it round to 3,000?", "3. Circle it."],
             tell="“Check the numbers next to 2,500 and 3,500.”", ell="Frame: “___ rounds to 3,000.”",
             tier2="Use a line 2,000 to 4,000 with 2,500 and 3,500 marked.", watch="Circling 3,500. Response: “3,500 is halfway: it goes to 4,000.”",
             tools=[{"k": "numberline", "from": 2000, "to": 4000, "step": 100, "labels": [2000, 2500, 3000, 3500, 4000], "marks": [2400, 2500, 2950, 3499, 3500]}],
             reveals="Knows the smallest and greatest numbers that round to 3,000."),
    ],
    "exit": [
        dict(intro="In this problem we round 5,300.", point="Between 5,000 and 6,000, before halfway: 5,000.",
             ell="Read the frames aloud once.", tier2="Allow a number line; no adult prompting.",
             watch="Writing 5,000 and 5,300 as the two thousands. Note it.", reveals="Uses the full method and stem.", tools=[NL(5000, 6000, 5300)]),
        dict(intro="In this problem we round 2,904 three ways.", point="2,900, 2,900, 3,000.",
             ell="Point to 10, 100 and 1,000.", tier2="Allow a place value chart.",
             watch="Writing 3,000 for every line. Note it.", reveals="Keeps the three places apart.", tools=[PV(2904)]),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, PV, NL, MON, MIX, ARR, EG, c  # noqa: E402


def NLT(n, lo):
    return NL(lo, lo + 1000, 100, labels=[lo, lo + 500, lo + 1000], marks=[n])


def r1000(n, extra=None):
    """support card: round n to the nearest 1,000."""
    lo = n // 1000 * 1000
    h = n // 100 % 10
    to = lo + 1000 if n % 1000 >= 500 else lo
    where = "exactly halfway: halfway rounds up" if n % 1000 == 500 else ("past halfway" if n % 1000 > 500 else "before halfway")
    return S([f"Make a floor line from {c(lo)} to {c(lo + 1000)}. Put a sticky note at the halfway, {c(lo + 500)}.", f"Stand on {c(n)}. It is {where}.", f"Walk to the nearer thousand: {c(to)}."],
             [f"Draw the line in hundreds. Mark {c(lo)}, {c(lo + 500)} and {c(lo + 1000)}.", f"Look at the hundreds digit: {h}. {'5 or more rounds up.' if h >= 5 else 'Less than 5 rounds down.'}"],
             "“Find the 2 thousands. Which is nearer?”", [NLT(n, lo), PV(n, ["Th", "H", "T", "O"])], extra)


def three(n):
    r10 = (n + 5) // 10 * 10; r100 = (n + 50) // 100 * 100; r1k = (n + 500) // 1000 * 1000
    return S([f"Build {c(n)} on a place value chart.", f"Nearest 10: look at the ones. Nearest 100: look at the tens. Nearest 1,000: look at the hundreds.", f"{c(r10)}, {c(r100)}, {c(r1k)}."],
             ["Draw 3 short number lines: in tens, in hundreds, in thousands.", f"Mark {c(n)} on each and find the nearer end."], "“Look at the digit to the right of the place you round to.”",
             [PV(n, ["Th", "H", "T", "O"]), NL(n // 10 * 10, n // 10 * 10 + 10, 1, labels="ends", marks=[n]), NLT(n, n // 1000 * 1000)])


done(L, warm=[
    wmul(8, 5),
    W("In this box we change QR 2 to dirhams.", ["100 dirhams make QR 1.", "QR 2 is 2 lots of 100 dirhams.", "200 dirhams."],
      "QR 1 = 100 dh, so QR 2 = 200 dh.", "Frame: “QR 2 is ___ dirhams.”", "Show 2 play QR 1 notes. Swap each for 2 coins of 50 dh.",
      "Writing 2 or 20. Response: “QR 1 is 100 dirhams. How many in QR 2?”", [MON([1, 1], [])],
      S(["Put 2 play QR 1 notes on the table.", "Swap each note for 100 dh in coins. Count: 200."], ["Draw 2 notes. Write 100 dh under each.", "100 + 100 = 200."], "“Each riyal is 100 dirhams.”", [MON([], [50, 50, 50, 50])])),
    W("In this box we write 7 quarters as a mixed number.", ["4 quarters make 1 whole.", "7 quarters is 4 quarters and 3 more.", "1 and 3 quarters."],
      "Make as many wholes as you can. The rest is the fraction.", "Frame: “7 quarters is ___ whole and ___ quarters.”", "Shade 7 quarters on 2 quarter strips.",
      "Writing 7 1/4 or 1 7/4. Response: “How many quarters fill 1 whole?”", [MIX(1, 3, 4, "mixed")],
      S(["Shade 7 quarters on 2 strips cut into quarters.", "The first strip fills: 1 whole. 3 quarters on the next."], ["Draw 2 bars in quarters. Shade 7 parts.", "1 full bar and 3 quarters."], "“4 quarters make 1 whole.”", [MIX(1, 3, 4, "mixed")])),
    W("In this box we multiply 2 × 3 × 4.", ["Multiply 2 numbers first: 2 × 3 = 6.", "Then 6 × 4.", "24."],
      "Multiply 2 numbers first, then the third.", "Frame: “2 × 3 is 6. 6 × 4 is ___.”", "Make 4 groups of a 2 by 3 array.",
      "Writing 9 (adds). Response: “Times means groups. 2 × 3 first.”", [ARR(2, 3, showTotal=True), EG(4, 6, 24)],
      S(["Make a 2 by 3 array of cubes: 6.", "Make 4 of them. Count: 24."], ["Draw the 2 by 3 array 4 times.", "6, 12, 18, 24."], "“2 × 3 is 6. 4 sixes is 24.”", [EG(4, 6, 24)])),
], sup={
    "prereq": [
        S(["Make a floor line in thousands. Stand on 3,000.", "Jump 1 thousand: 4,000."], ["Draw the line. Jump from 3,000.", "Land on 4,000."], "“1,000 more changes the thousands digit.”", [NL(0, 5000, 1000, labels="all", marks=[4000])]),
        S(["Make a floor line from 500 to 600. Stand on 583.", "It is past 550: walk to 600."], ["Draw the line. Mark the halfway 550.", "583 is past halfway: 600."], "“583 is nearer 600.”", [NL(500, 600, 10, labels=[500, 550, 600], marks=[583])]),
        S(["Make a floor line from 4,000 to 5,000. Stand on 4,823.", "It is after 4,000 and before 5,000."], ["Draw the line. Mark 4,823.", "The next thousand is 5,000."], "“4,823 is between 4,000 and 5,000.”", [NLT(4823, 4000)]),
    ],
    "ido": [r1000(2400), r1000(5750), r1000(4351)],
    "wedo": [
        r1000(7800), r1000(1602),
        S(["Make a floor line from 3,000 to 5,000. Put notes on 3,500 and 4,500.", "Stand on each number. Between the notes rounds to 4,000."], ["Draw the line. Shade from 3,500 to 4,499.", "Circle the numbers in the shading."], "“From 3,500 up to 4,499 rounds to 4,000.”",
          [NL(3000, 5000, 100, labels=[3000, 3500, 4000, 4500, 5000], marks=[3300, 3850, 4230, 4800])]),
        r1000(6432, "6,432 is between 6,000 and 7,000, not 5,000 and 6,000."),
    ],
    "youdo": [
        r1000(2700), r1000(9200), r1000(3260),
        S(["Make a floor line for each number from one thousand to the next.", "Stand on each number. Walk to the nearer thousand.", "3,500 → 4,000 (halfway rounds up). 1,795 → 2,000. 4,591 → 5,000."],
          ["For each number write the 2 thousands on each side.", "Look at the hundreds digit: 5 or more rounds up."], "“Look at the hundreds digit.”", [NLT(3500, 3000), NLT(1795, 1000), NLT(4591, 4000)]),
        S(["Make a floor line from 8,000 to 10,000. Put notes on 8,500 and 9,500.", "Stand on each number. Between the notes rounds to 9,000."], ["Draw the line. Shade from 8,500 to 9,499.", "Circle the numbers in the shading."], "“From 8,500 up to 9,499 rounds to 9,000.”",
          [NL(8000, 10000, 100, labels=[8000, 8500, 9000, 9500, 10000], marks=[8600, 8590, 8340, 9105, 9566])]),
        three(2463),
        S(["Make a floor line from 3,000 to 4,000.", "3,?48 must be 3,500 or more to round to 4,000. Try each digit card."], ["Draw the line. Shade from 3,500 to 4,000.", "The hundreds digit must be 5, 6, 7, 8 or 9."], "“5 or more in the hundreds rounds up.”", [NLT(3548, 3000)]),
        S(["Make a floor line from 2,000 to 4,000. Put notes on 2,500 and 3,500.", "Stand on each card. Between 2,500 and 3,499 rounds to 3,000."], ["Draw the line. Shade from 2,500 to 3,499.", "Circle the numbers in the shading."], "“From 2,500 up to 3,499 rounds to 3,000.”",
          [NL(2000, 4000, 100, labels=[2000, 2500, 3000, 3500, 4000], marks=[2400, 2500, 2950, 3499, 3500])]),
    ],
    "exit": [r1000(5300), three(2904)],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Rounding to the nearest 1,000 is Grade 4 (4.NBT.A.3); Grade 3 rounds to 10 or 100 (3.NBT.A.1)."
