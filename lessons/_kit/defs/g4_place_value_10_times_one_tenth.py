"""G4 · Place value: 10 times and one tenth of a digit's value. Custom CCSS lesson #33 (4.NBT.A.1, 5.NBT.A.1).
No White Rose step exists. Sources: the CCSS standards 4.NBT.A.1 (a digit in one place represents ten times what it
represents in the place to its right, e.g. 700 ÷ 70 = 10) and 5.NBT.A.1 (and 1/10 of what it represents in the place to
its left, whole numbers only here), and the Essential Element M.EE.5.NBT.1 (compare numbers using place value models) for
the Tier 2 access notes. Pictures: place value charts (Th H T O) with the compared digit in red and a blue curved arrow
labeled × 10 or ÷ 10; place value counters; chains of × 10 boxes. All numbers our own."""
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (pvchart, chain, counters, rect_lab, frame, finish, sheet_guide, warm_guide, side)

PV = lambda d, cols=("Th", "H", "T", "O"): {"k": "pvchart", "cols": list(cols), "digits": d}
UP = lambda r0, r1, c0, c1, t="× 10": (r0, r1, c0, c1, t)      # t="× ?" when the problem asks how many times


def pad_svg(s, px=44):
    """widen an svg's viewBox on both sides so end labels (46,000) are not cut off at the edge."""
    import re
    m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)" width="([\d.]+)"', s)
    x, y, w, h, W = (float(v) for v in m.groups())
    return s.replace(m.group(0), f'viewBox="{x - px} {y} {w + 2 * px} {h}" width="{W + 2 * px}"', 1)
DN = lambda r0, r1, c0, c1: (r0, r1, c0, c1, "÷ 10")

L = dict(
    id="G4_Place_value_10_times_and_one_tenth", warm_h=30, check_h=48,
    tools=["pvchart", "multchart", "numberline", "grid"],
    grade="Grade 4",
    title="Place value: 10 times and one tenth of a digit's value",
    ican="I can explain that a digit is worth 10 times as much one place to the left.",
    ccss="4.NBT.A.1, 5.NBT.A.1",
    wrm="Custom CCSS lesson · #33",
    student_intro="In this lesson we will compare the value of a digit in two places.",
    warm4=[
        dict(q='<p class="big">7 × 9 =</p>', a="63", slide="7 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Round 46,382 to the nearest 1,000.<div class="vis">{pad_svg(svg.round_line(46000, 47000, 46382))}</div><p class="frame">{BOX}</p>',
             a="46,000", slide="Round 46,382 to the nearest 1,000.", strand="Rounding", when="last month"),
        dict(q='<p class="big">456 + 378 =</p>', a="834", slide="456 + 378 = ___", strand="Add and subtract", when="earlier grade", calc=True),
        dict(q=f'Find the perimeter.<div class="vis">{rect_lab("9 cm", "4 cm")}</div><p class="frame">{BOX} cm</p>',
             a="26 cm", slide="Find the perimeter.", strand="Measurement", when="last term"),
    ],
    prereq=[
        dict(q=f'Write the value of the 4.<div class="vis">{pvchart([3482], hot={(0, 1)}, cw=70, rh=60, fs=34)}</div><p class="frame">{BOX}</p>',
             a="400", slide="Write the value of the 4 in 3,482."),
        dict(q=f'How many tens make 1 hundred?<div class="vis">{counters(1, 10, 10, r=22)}</div><p class="frame">{BOX} tens</p>',
             a="10 tens", slide="How many tens make 1 hundred?"),
        dict(q=f'<p class="big">7 × 10 = {SBOX}</p>', a="70", slide="7 × 10 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("value", "what a digit is worth"), ("10 times", "× 10: one place to the left"),
               ("one tenth", "÷ 10: one place to the right")],
        svg=pvchart([300, 30], hot={(0, 1), (1, 2)}, arrows=[UP(1, 0, 2, 1), ], side=["300", "30"]),
        rule="One place to the left, the value is 10 times as much. One place to the right, the value is one tenth (÷ 10).",
        stem="The ___ in ___ is 10 times the ___ in ___.",
    ),
    ido=[
        dict(prompt="Compare the 5 in 500 and the 5 in 50.", svg=pvchart([500, 50], hot={(0, 1), (1, 2)}, arrows=[UP(1, 0, 2, 1, "× ?")]),
             work=frame(f'500 is {BOX} times 50.'), a="10 (500 = 10 × 50)"),
        dict(prompt="What is one tenth of 7,000?", svg=pvchart([7000, "?"], hot={(0, 0)}, arrows=[DN(0, 1, 0, 1)]),
             work=frame(f'7,000 ÷ 10 = {BOX}'), a="700"),
        dict(prompt="What is 700 ÷ 70?", svg=pvchart([700, 70], hot={(0, 1), (1, 2)}, arrows=[UP(1, 0, 2, 1, "× ?")]),
             work=frame(f'700 ÷ 70 = {BOX}'), a="10 (700 is 10 times 70)"),
    ],
    wedo=[
        dict(prompt="Compare the two 4s in 44.", svg=pvchart([44], hot={(0, 1), (0, 2)}, heads=("H", "T", "O")),
             work=frame(f'4 tens = {BOX}') + frame(f'40 is {BOX} times 4.'), a="40; 10 times"),
        dict(prompt="What is 10 times 600?", svg=pvchart([600, "?"], hot={(0, 1)}, arrows=[UP(0, 1, 1, 0)]),
             work=frame(f'10 × 600 = {BOX}'), a="6,000"),
        dict(prompt="What is one tenth of 2,000?", svg=pvchart([2000, "?"], hot={(0, 0)}, arrows=[DN(0, 1, 0, 1)]),
             work=frame(f'2,000 ÷ 10 = {BOX}'), a="200"),
        dict(prompt="Rania says the 3 in 3,000 is 100 times the 3 in 300. Circle Yes or No.",
             svg=pvchart([3000, 300], hot={(0, 0), (1, 1)}), work=choices(["Yes", "No"]) + frame(f'3,000 is {BOX} times 300.'),
             a="No. 3,000 is 10 times 300."),
    ],
    youdo=[
        dict(stars=1, prompt="What is 10 times 80?", svg=pvchart([80, "?"], hot={(0, 2)}, arrows=[UP(0, 1, 2, 1)]),
             work=frame(f'10 × 80 = {BOX}'), a="800"),
        dict(stars=1, prompt="What is one tenth of 900?", svg=pvchart([900, "?"], hot={(0, 1)}, arrows=[DN(0, 1, 1, 2)]),
             work=frame(f'900 ÷ 10 = {BOX}'), a="90"),
        dict(stars=1, prompt="Write the value of each 6 in 6,600.", svg=pvchart([6600], hot={(0, 0), (0, 1)}),
             work=frame(f'{BOX} and {BOX}'), a="6,000 and 600"),
        dict(stars=2, prompt="Which number has a 4 worth 10 times the 4 in 8,240? Circle it.", svg=pvchart([8240], hot={(0, 2)}),
             work=choices(["6,412", "4,179", "1,354"]), a="6,412 (its 4 is 400, 10 times 40)", multistep=False),
        dict(stars=2, prompt="What is 4,000 ÷ 400?", svg=pvchart([4000, 400], hot={(0, 0), (1, 1)}),
             work=frame(f'4,000 ÷ 400 = {BOX}'), a="10"),
        dict(stars=2, prompt="Complete the chain.", svg=chain([30, None, None], ["× 10", "× 10"]), a="300, 3,000"),
        dict(stars=3, prompt="Compare the 7 in the thousands place and the 7 in the hundreds place.",
             svg=pvchart([77777], heads=("TTh", "Th", "H", "T", "O"), hot={(0, 1), (0, 2)}, cw=82),
             work=frame(f'7,000 is {BOX} times 700.'), a="10"),
        dict(stars=3, prompt="Yousef says 800 ÷ 80 = 8. Circle Yes or No.", svg=pvchart([800, 80], hot={(0, 1), (1, 2)}),
             work=choices(["Yes", "No"]) + frame(f'800 ÷ 80 = {BOX}'), a="No. 800 ÷ 80 = 10."),
    ],
    exit=[
        dict(wide=True, prompt="Which number has a 5 worth one tenth of the 5 in 5,280? Circle it.", svg=pvchart([5280], hot={(0, 0)}, cw=70, rh=56, fs=34),
             work=choices(["3,507", "1,452", "5,013"]), a="3,507 (its 5 is 500, one tenth of 5,000)", multistep=False),
        dict(wide=True, prompt="Compare the 2 in 200 and the 2 in 20.", svg=pvchart([200, 20], hot={(0, 1), (1, 2)}, cw=70, rh=56, fs=34),
             work=frame(f'200 is {BOX} times 20.'), a="10"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.NBT.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A digit is worth 10 times as much one place to the left and one tenth as much one place to the right: “The 3 in 300 is 10 times the 3 in 30.”</p>
<div class="dnm"><b>Do not miss:</b> one place = 10 times, not 100 times; the digit moves, the 0 fills the empty place. Never say “add a zero”.</div>
<h4>Key model</h4><p>A place value chart with the same digit in two rows, a blue arrow × 10 (up and left) or ÷ 10 (down and right).</p>
<h4>Avoid</h4><p>Decimals (Grade 5). Moving two places (100 times) until 10 times is secure.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, rounding, add, perimeter.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The value of a digit.</li><li>10 tens make 1 hundred.</li><li>Multiply by 10.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 tens = 1 hundred is not secure, exchange real counters on a place value chart first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>value</b> = what a digit is worth</li><li><b>10 times</b> = × 10, one place to the left</li><li><b>one tenth</b> = ÷ 10, one place to the right</li></ul>
<h4>Teacher words</h4><ul><li>“The digit moves one place to the left. Its value is 10 times as much.”</li><li>“One place to the right: ÷ 10.”</li></ul>
<h4>Routine</h4><p>Find the digit, name its place, say its value, move one place, say the new value. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>500 and 50: 10 times.</li><li>One tenth of 7,000 is 700.</li><li>700 ÷ 70 = 10.</li></ol>
<h4>Watch for</h4><ul><li><b>“100 times” for one place</b>: “Count the places it moved: one. One place is 10 times.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the digit and names the place, B says the value; then swap.</p>
<h4>Watch for</h4><ul><li><b>Reading the digit, not the value</b> (says 4 for the 4 tens): “What is it worth? 4 tens is 40.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one × 10 and one ÷ 10 problem, and the ★★ circle-the-number problem (assessment format). Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The 2 in 200 is 10 times the 2 in 20. Shows: one place left = × 10.</li><li>3,507: its 5 is 500, one tenth of the 5 in 5,280. Shows: one place right = ÷ 10, in the assessment's multiple choice format.</li></ul>
<h4>Show call</h4><p>Show 9,000 and 900. “How many times? How do you know?”</p>""",
    "Sheet": sheet_guide("“The ___ is in the ___ place. Its value is ___.” “___ is 10 times ___.” “One tenth of ___ is ___.”", "Place value charts (Th H T O), place value counters 1, 10, 100, 1,000."),
}
L["warm_guide"] = warm_guide(["multiply", "rounding", "add", "perimeter"], "Give a multiplication chart for box 1 and grid paper for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will compare the value of a digit in two places.",
    point="One place to the left is 10 times the value; one place to the right is one tenth (÷ 10).",
    ell="Pre-teach value, 10 times, one tenth. Gesture: hand moves left for × 10, right for ÷ 10. Frame: “___ is 10 times ___.”",
    student="“The 3 in 300 is 10 times the 3 in 30.” Choral, partner, alone.",
    tier2="EE access (M.EE.5.NBT.1): build 30 and 300 with place value counters and compare the two piles.",
    watch="Students who say “100 times” for one place. Response: “Count the places: one place is 10 times.”")

NOTES = {
    "prereq": [
        dict(intro="We find the value of the 4.", point="The place tells the value: the 4 is in the hundreds place, so it is 4 hundreds, 400.",
             steps=["Find the 4.", "Read the column: H.", "Say the value: 400."],
             ell="Frame: “The 4 is in the hundreds place. Its value is ___.”", tier2="Point to the column head with a finger.",
             watch="Writing 4. Response: “What is it worth? 4 hundreds.”", tools=[PV(3482)]),
        dict(intro="We count tens to make 1 hundred.", point="10 tens = 1 hundred. This is why one place to the left is 10 times as much.",
             steps=["Count the 10 counters in tens.", "10, 20, ... 100.", "10 tens."],
             ell="Choral count in tens. Frame: “___ tens make 1 hundred.”", tier2="Exchange 10 real ten counters for 1 hundred counter.",
             watch="Writing 100. Response: “How many tens? Count the counters.”", tools=[PV(100, ("H", "T", "O"))]),
        dict(intro="We multiply 7 by 10.", point="× 10 makes each digit worth 10 times as much: 7 ones become 7 tens, 70.",
             steps=["7 ones.", "× 10: 7 tens.", "Write 70."],
             ell="Frame: “7 × 10 = ___.”", tier2="Use a multiplication chart: column 10, down to row 7.",
             watch="Writing 17. Response: “× 10 is 7 groups of 10.”", tools=[{"k": "multchart", "col": 10, "row": 7}]),
    ],
    "ido": [
        dict(intro="We compare the 5 in 500 and the 5 in 50.", point="The 5 moved one place to the left, so 500 is 10 times 50.",
             steps=["Find the 5 in 50: tens.", "Find the 5 in 500: hundreds.", "One place to the left.", "10 times."],
             say="“5 tens. 5 hundreds. One place to the left is 10 times as much.”", student="“The 5 in 500 is 10 times the 5 in 50.”",
             ell="Gesture left for × 10. Frame: “___ is 10 times ___.”", tier2="Build 50 and 500 with counters.",
             watch="Saying 100 times. Response: “How many places did it move? One.”", tools=[PV(500)]),
        dict(intro="We find one tenth of 7,000.", point="One place to the right: 7 thousands become 7 hundreds, 700.",
             steps=["The 7 is in the thousands.", "Move it one place right: hundreds.", "Write 700."],
             say="“One tenth is ÷ 10. The digit moves one place to the right.”", student="“One tenth of 7,000 is 700.”",
             ell="Gesture right for ÷ 10. Frame: “One tenth of ___ is ___.”", tier2="Exchange 1 thousand counter for 10 hundreds, share into 10 groups.",
             watch="Writing 70. Response: “One place, not two.”", tools=[PV(7000)]),
        dict(intro="We find 700 ÷ 70.", point="700 is 10 times 70, so 700 ÷ 70 = 10.",
             steps=["Compare the 7s.", "700 is one place to the left.", "So 700 is 10 times 70.", "700 ÷ 70 = 10."],
             say="“How many 70s make 700? 10.”", student="“700 ÷ 70 = 10 because 700 is 10 times 70.”",
             ell="Frame: “___ ÷ ___ = 10 because ___ is 10 times ___.”", tier2="Count in 70s on a number line: 10 jumps.",
             watch="Writing 1 or 7. Response: “How many 70s make 700?”", tools=[{"k": "numberline", "from": 0, "to": 700, "step": 70, "labels": "all"}]),
    ],
    "wedo": [
        dict(intro="We compare the two 4s in 44.", point="Same digit, different place: the 4 in the tens is 40, the 4 in the ones is 4. 10 ones make 1 ten, so 40 is 10 times 4.",
             steps=["The left 4 is in the tens: 40.", "The right 4 is in the ones: 4.", "40 is 10 times 4."],
             ell="Partners: A points, B says the value.", tier2="Build 44 with 4 tens and 4 ones.",
             watch="Saying both 4s are the same. Response: “Same digit, different place, different value.”", tools=[PV(44, ("H", "T", "O"))]),
        dict(intro="We find 10 times 600.", point="10 hundreds make 1 thousand, so 10 times 6 hundreds is 6 thousands: the 6 moves to the thousands, 6,000.",
             steps=["The 6 is in the hundreds.", "Move one place left.", "Write 6,000."],
             ell="Frame: “10 times 600 is ___.”", tier2="Exchange 10 hundred counters for 1 thousand.",
             watch="Writing 60,000. Response: “One place left, not two.”", tools=[PV(600)]),
        dict(intro="We find one tenth of 2,000.", point="1 thousand is 10 hundreds, so one tenth of 2 thousands is 2 hundreds: the 2 moves to the hundreds, 200.",
             steps=["The 2 is in the thousands.", "Move one place right.", "Write 200."],
             ell="Frame: “One tenth of 2,000 is ___.”", tier2="Forced choice: “2,000, 200 or 20?”",
             watch="Writing 20. Response: “One place right is one tenth.”", tools=[PV(2000)]),
        dict(intro="We check what Rania says.", point="One place to the left is 10 times, so Rania is not right.",
             steps=["Find the 3 in 300: hundreds.", "Find the 3 in 3,000: thousands.", "One place: 10 times.", "Circle No."],
             say="“Count the places it moved.”", student="“No. 3,000 is 10 times 300.”",
             ell="Frame: “I agree / I do not agree because ___.”", tier2="Point and count the place moved: one.",
             watch="Agreeing because 3,000 is big. Response: “How many places did the 3 move?”", tools=[PV(3000), PV(300)]),
    ],
    "youdo": [
        dict(intro="Find 10 times 80.", point="10 tens make 1 hundred, so 10 times 8 tens is 8 hundreds: 800.",
             steps=["1. Find the 8: tens.", "2. Move it one place left.", "3. Write 800."],
             tell="“10 times: one place to the left.”", ell="Frame: “10 times 80 is ___.”",
             tier2="Use counters: 10 groups of 8 tens.", watch="Writing 8,000. Response: “One place, not two.”", tools=[PV(80)]),
        dict(intro="Find one tenth of 900.", point="1 hundred is 10 tens, so one tenth of 9 hundreds is 9 tens: 90.",
             steps=["1. Find the 9: hundreds.", "2. Move it one place right.", "3. Write 90."],
             tell="“One tenth: one place to the right.”", ell="Frame: “One tenth of 900 is ___.”",
             tier2="Forced choice: “90 or 9?”", watch="Writing 9. Response: “One place right, not two.”", tools=[PV(900)]),
        dict(intro="Write the value of each 6 in 6,600.", point="Same digit, different place, different value: the 6 in the thousands is 6,000; the 6 in the hundreds is 600.",
             steps=["1. Find the first 6: thousands.", "2. Find the second 6: hundreds.", "3. Write each value."],
             tell="“Same digit, different place.”", ell="Frame: “The 6 in the ___ place is worth ___.”",
             tier2="Cover one 6 at a time.", watch="Writing 6 and 6. Response: “What is each one worth?”", tools=[PV(6600)]),
        dict(intro="Find the number with a 4 worth 10 times the 4 in 8,240.", point="The 4 in 8,240 is in the tens: 40. 10 times 40 is 400, one place to the left, so we need a 4 in the hundreds: 6,412.",
             steps=["1. Find the 4 in 8,240: tens, 40.", "2. 10 times: one place left, hundreds: 400.", "3. Find a 4 in the hundreds place.", "4. Circle 6,412."],
             tell="“10 times: one place to the left. Which number has the 4 there?”", ell="Frame: “The 4 in ___ is worth ___.”",
             tier2="Write each choice in a place value chart. Color the 4 red.", watch="Circling 4,179 (the 4 in the thousands is 100 times). Response: “Count the places: two places is 100 times, not 10.”",
             tools=[PV(8240), PV(6412)]),
        dict(intro="Find 4,000 ÷ 400.", point="4,000 is 10 times 400, so the answer is 10.",
             steps=["1. Compare the 4s.", "2. One place to the left: 10 times.", "3. 4,000 ÷ 400 = 10."],
             tell="“How many 400s make 4,000?”", ell="Frame: “4,000 ÷ 400 = 10 because ___.”",
             tier2="Count in 400s: 400, 800 ... 4,000.", watch="Writing 4 or 100. Response: “4,000 is how many times 400?”", tools=[PV(4000)]),
        dict(intro="Complete the chain: × 10, then × 10 again.", point="Each × 10 moves the 3 one place to the left, so 30, 300, 3,000.",
             steps=["1. 30 × 10 = 300.", "2. 300 × 10 = 3,000.", "3. Write each number."],
             tell="“Each arrow moves the 3 one place to the left.”", ell="Frame: “10 times ___ is ___.”",
             tier2="Show each step on a place value chart.", watch="Writing 3,000 in the first box. Response: “One arrow, one place.”", tools=[PV(30)]),
        dict(intro="Compare the 7 in the thousands and the 7 in the hundreds.", point="7,000 is 10 times 700.",
             steps=["1. The 7 in the thousands is 7,000.", "2. The 7 in the hundreds is 700.", "3. One place: 10 times."],
             tell="“Look only at the two red 7s.”", ell="Frame: “7,000 is ___ times 700.”",
             tier2="Cover the other digits.", watch="Mixing up the places. Response: “Read the column head.”",
             tools=[PV(77777, ("TTh", "Th", "H", "T", "O"))], reveals="Uses place value in a big number."),
        dict(intro="Check what Yousef says: 800 ÷ 80 = 8.", point="800 is 10 times 80, so 800 ÷ 80 = 10, not 8.",
             steps=["1. Compare the 8s.", "2. 800 is 10 times 80.", "3. Circle No. Write 10."],
             tell="“How many 80s make 800?”", ell="Frame: “I do not agree because ___.”",
             tier2="Count in 80s on a number line.", watch="Agreeing because of the digit 8. Response: “Look at the values, not the digits.”",
             tools=[{"k": "numberline", "from": 0, "to": 800, "step": 80, "labels": "all"}], reveals="Explains with place value."),
    ],
    "exit": [
        dict(intro="Find the number with a 5 worth one tenth of the 5 in 5,280.", point="The 5 in 5,280 is 5,000. One tenth is one place to the right: 500. 3,507 has a 5 in the hundreds.",
             ell="Frame: “The 5 in ___ is worth ___.”", tier2="Write each choice in a place value chart. Color the 5 red.",
             watch="Circling 1,452 (50 is one hundredth). Response: “One place right, not two.”", reveals="Picks the digit worth one tenth (assessment format, multiple choice).", tools=[PV(5280), PV(3507)]),
        dict(intro="Compare the 2 in 200 and the 2 in 20.", point="The 2 moved one place to the left, from tens to hundreds, so it is worth 10 times as much.",
             ell="Read aloud. Frame: “___ is 10 times ___.”", tier2="Allow counters.",
             watch="Writing 100. Response: “Count the places.”", reveals="One place left = × 10.", tools=[PV(200)]),
    ],
}

# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


C5 = ("TTh", "Th", "H", "T", "O")
NLS = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}
SUP = {
    "prereq": [
        S(["Build 3,482 with place value counters.", "Point to the H column: 4 hundreds counters.", "4 hundreds = 400."], ["Chart: shade the H column. Write 400 under it."],
          "“The place tells the value. The 4 is in the hundreds.”", [PV(3482)]),
        S(["Make 10 ten counters (or 10 rods).", "Count in tens: 10, 20 ... 100.", "Exchange them for 1 hundred counter (or a flat)."],
          ["Draw 10 rods next to 1 flat. Same amount."], "“10 tens make 1 hundred.”", [PV(100, ("H", "T", "O")), {"k": "bundles", "tens": 10, "ones": 0}]),
        S(["Make 7 groups of 10 cubes (7 rods).", "Count in tens: 70."], ["Chart: 7 in the ones. Arrow 1 place left: 7 tens, 70."],
          "“× 10: 7 ones become 7 tens.”", [{"k": "multchart", "col": 10, "row": 7}, PV(70, ("H", "T", "O"))]),
    ],
    "ido": [
        S(["Build 50 with 5 ten counters.", "Make it 10 times: each ten counter becomes a hundred counter.", "5 hundreds = 500."],
          ["Chart: 50 on one row, 500 below.", "Draw an arrow: the 5 moves 1 place left."], "“One place left: 10 times as much.”", [PV(50), PV(500)]),
        S(["Build 7,000 with 7 thousand counters.", "Exchange each thousand for 10 hundreds: 70 hundreds.", "Share into 10 equal groups: 7 hundreds each."],
          ["Chart: 7,000. Arrow 1 place right: 700."], "“One tenth: ÷ 10, one place to the right.”", [PV(7000), PV(700)]),
        S(["Count out groups of 70 (7 ten counters each) until you reach 700.", "Count the groups: 10."], ["Number line 0 to 700 in jumps of 70.", "Count the jumps: 10."],
          "“How many 70s make 700? 10.”", [NLS(700, 70), {"k": "equalgroups", "groups": 10, "each": 70, "total": 700}]),
    ],
    "wedo": [
        S(["Build 44: 4 ten counters, 4 one counters.", "Make 10 groups of the 4 ones: 40. That matches the 4 tens."], ["Chart: circle each 4. Write 40 and 4 under them."],
          "“Same digit, different place: 40 is 10 times 4.”", [PV(44, ("H", "T", "O")), {"k": "bundles", "tens": 4, "ones": 4}]),
        S(["Build 600: 6 hundred counters.", "Make 10 of them: 60 hundreds. Exchange 10 hundreds for 1 thousand, 6 times: 6,000."],
          ["Chart: 600, then an arrow 1 place left: 6,000."], "“10 hundreds make 1 thousand.”", [PV(600), PV(6000)]),
        S(["Build 2,000: 2 thousand counters.", "Exchange each for 10 hundreds: 20 hundreds.", "Share into 10 groups: 2 hundreds each, 200."],
          ["Chart: 2,000. Arrow 1 place right: 200."], "“One tenth: one place to the right.”", [PV(2000), PV(200)]),
        S(["Build 300 and 3,000 with counters.", "Exchange: 3,000 is 30 hundreds. 30 hundreds is 10 groups of 3 hundreds."],
          ["Chart: 300 under 3,000. The 3 moved 1 place, not 2."], "“One place is 10 times. 100 times is 2 places.”", [PV(3000), PV(300)]),
    ],
    "youdo": [
        S(["Build 80: 8 ten counters.", "10 groups of 8 tens: 80 tens. Exchange 10 tens for 1 hundred: 8 hundreds."], ["Chart: 80, arrow 1 place left: 800."],
          "“10 times: one place left.”", [PV(80), PV(800)]),
        S(["Build 900: 9 hundred counters.", "Exchange each for 10 tens: 90 tens.", "Share into 10 groups: 9 tens each, 90."], ["Chart: 900, arrow 1 place right: 90."],
          "“One tenth: one place right.”", [PV(900), PV(90)]),
        S(["Build 6,600: 6 thousand counters, 6 hundred counters.", "Count each column's value: 6,000 and 600."], ["Chart: circle each 6. Write its value under it."],
          "“Same digit, different place, different value.”", [PV(6600)]),
        S(["Build 8,240. The 4 tens are worth 40.", "10 times 40 is 400: 4 hundreds.", "Build each choice. Which has 4 hundreds? 6,412."],
          ["Write the numbers in a chart, one under another.", "Arrow from the 4 in 8,240, 1 place left: the hundreds."], "“10 times: the 4 must be one place to the left.”",
          [PV(8240), PV(6412)]),
        S(["Count out groups of 400 (4 hundred counters) until you reach 4,000.", "Count the groups: 10."], ["Number line 0 to 4,000 in jumps of 400: 10 jumps."],
          "“4,000 is 10 times 400.”", [NLS(4000, 400), PV(4000)]),
        S(["Build 30 with 3 ten counters.", "× 10: swap for 3 hundred counters: 300.", "× 10 again: 3 thousand counters: 3,000."],
          ["Chart: 30, 300, 3,000 in 3 rows. The 3 moves 1 place each time."], "“Each × 10 moves the digit one place left.”", [PV(30), PV(3000)]),
        S(["Build 7,000 and 700 with counters.", "7,000 is 70 hundreds: 10 groups of 7 hundreds."], ["Chart: circle the 2 red 7s. Arrow 1 place left from H to Th."],
          "“One place left: 10 times.”", [PV(77777, C5)]),
        S(["Count out groups of 80 (8 ten counters) until you reach 800.", "Count the groups: 10, not 8."], ["Number line 0 to 800 in jumps of 80: 10 jumps."],
          "“Look at the values, not the digits.”", [NLS(800, 80)]),
    ],
    "exit": [
        S(["Build 5,280. The 5 thousands are worth 5,000.", "One tenth of 5,000 is 500: 5 hundreds.", "Build each choice. Which has 5 hundreds? 3,507."],
          ["Write the numbers in a chart.", "Arrow from the 5 in 5,280, 1 place right: the hundreds."], "“One tenth: the 5 must be one place to the right.”", [PV(5280), PV(3507)]),
        S(["Build 20: 2 ten counters.", "Make 10 groups of them: 20 tens. Exchange for 2 hundreds: 200."], ["Chart: 20 under 200. Arrow 1 place left."],
          "“The 2 moved one place left: 10 times.”", [PV(200), PV(20)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
finish(L, NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 9.", steps=["Find column 7 on the chart.", "Go down to row 9.", "Write 63."],
        point="7 × 9 is 7 groups of 9. 7 tens are 70; take away 7: 63.", ell="Frame: “7 times 9 is 63.”",
        tier2="Use 7 × 10 = 70, then take away 7.", watch="Writing 56 or 72. Response: “Count 7 groups of 9.”",
        tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}],
        support=S(["Make 7 rows of 10 counters: 70.", "Take 1 counter off each row: 70 − 7 = 63."], ["Draw a 7 by 9 array. Split it after 5 rows: 45 + 18."],
                  "“7 nines is 7 tens take away 7.”", [{"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we round 46,382 to the nearest 1,000.", steps=["Find the thousands before and after: 46,000 and 47,000.", "The middle is 46,500. 46,382 is below it.", "Write 46,000."],
        point="46,382 is between 46,000 and 47,000. It is closer to 46,000, so it rounds down.", ell="Frame: “46,382 is closer to 46,000.”",
        tier2="Look at the hundreds digit: 3. Less than 5: round down.", watch="Writing 47,000 or 46,400. Response: “Nearest 1,000: which thousand is closer?”",
        tools=[{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}],
        support=S(["Build 46,382 with counters.", "Look at the hundreds: 3 hundreds. Less than 5 hundreds, so closer to 46,000."],
                  ["Number line 46,000 to 47,000. Mark the middle, 46,500.", "Mark 46,382: it is on the 46,000 side."], "“Closer to 46,000.”",
                  [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}, PV(46382, C5)])),
    _gd(intro="In this box we add 456 + 378.", steps=["Ones: 6 + 8 = 14. Exchange 10 ones for 1 ten.", "Tens: 5 + 7 + 1 = 13. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Write 834."],
        point="When a place has 10 or more, we exchange 10 of them for 1 in the next place.", ell="Frame: “456 + 378 = 834.”",
        tier2="Build both numbers with base 10 and exchange.", watch="Writing 7,214 (no exchange). Response: “Only one digit in each place.”",
        tools=[{"k": "column", "op": "+", "a": 456, "b": 378}],
        support=S(["Build 456 and 378 with base 10.", "Put the ones together: 14. Exchange 10 ones for 1 ten.", "Put the tens together: 13. Exchange 10 tens for 1 hundred. Count: 834."],
                  ["Column method: line up ones under ones.", "Write the exchanged 1s small under the line."], "“10 in a place: exchange for 1 in the next place.”",
                  [{"k": "column", "op": "+", "a": 456, "b": 378}, PV(456, ("H", "T", "O"))])),
    _gd(intro="In this box we find the perimeter of a rectangle 9 cm by 4 cm.", steps=["Write the 4 sides: 9, 4, 9, 4.", "Add: 9 + 4 + 9 + 4 = 26.", "Write 26 cm."],
        point="Perimeter is the distance all the way around. Opposite sides of a rectangle are equal.", ell="Frame: “The perimeter is 26 cm.”",
        tier2="Trace the sides with a finger and say each length.", watch="Writing 13 (2 sides) or 36 (area). Response: “Go all the way around.”",
        tools=[{"k": "grid", "cols": 10, "rows": 5}],
        support=S(["Draw a 9 by 4 rectangle on cm grid paper.", "Count the cm along each side as you go around: 26."], ["Sketch the rectangle. Label every side: 9, 4, 9, 4."],
                  "“Perimeter: all the way around.”", [{"k": "grid", "cols": 10, "rows": 5}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- CCSS test gap (G4 NBT test Q2): choose WHICH number has a digit worth 10 times / 1/10 of a digit (branch tgaps) ----------
from defs._tgaps import exit_swap
L["youdo"].insert(3, dict(stars=2, prompt="Which number has a 6 worth 10 times the 6 in 4,365? Circle it.",
    work=choices(["a) 2,618", "b) 6,203", "c) 1,960", "d) 7,036"]), a="a) 2,618 (600 is 10 times 60)",
    guide=_gd(intro="In this problem we find the value of the 6 in 4,365. Then we find a number where the 6 is worth 10 times as much.",
        point="★★ Each place is 10 times the place to its right. The 6 in 4,365 is in the tens: 60. 10 times 60 is 600, "
              "so we need a 6 one place to the LEFT, in the hundreds.",
        steps=["Find the 6 in 4,365. It is in the tens place: 60.", "10 times 60 = 600. 600 is in the hundreds place.",
               "Check each choice: where is its 6?", "2,618: the 6 is in the hundreds. Circle a)."],
        tools=[PV(4365), PV(2618)],
        tell="“Find the place first. 10 times moves one place to the left.”",
        ell="Frame: “The 6 in 4,365 is worth ___. The 6 in ___ is worth ___.”",
        tier2="Write each choice in a place value chart. Color the 6. Compare the columns.",
        watch="Circling b) 6,203 (the biggest number). Response: “We compare the 6s, not the numbers. What is the 6 in 6,203 worth?”",
        support=S(["Build 4,365 with place value counters. The 6 tens are worth 60.", "Make 10 groups of 6 tens: 60 tens. Exchange for 6 hundreds.",
                   "Build each choice. Which has 6 counters in the hundreds? 2,618."],
                  ["Write all 5 numbers in a Th H T O chart, one under another.", "Color each 6. Draw an arrow 1 place left from the 6 in 4,365.", "The arrow lands on the hundreds: 2,618."],
                  "“10 times is one place to the left. Find the 6 in the hundreds.”", [PV(4365), PV(2618)]))))
exit_swap(L, dict(wide=True, prompt="Which number has a 4 worth 1/10 of the 4 in 32,427? Circle it.",
    work=choices(["a) 43,803", "b) 19,542", "c) 24,170", "d) 51,409"]), a="b) 19,542 (40 is 1/10 of 400)",
    guide=_gd(intro="In this problem we find a 4 worth one tenth of the 4 in 32,427.",
        steps=["The 4 in 32,427 is in the hundreds: 400.", "1/10 of 400 is 40: the tens place.", "Find a 4 in the tens: 19,542. Circle b)."],
        tools=[PV(32427, ("TTh", "Th", "H", "T", "O")), PV(19542, ("TTh", "Th", "H", "T", "O"))],
        point="One tenth of a place is the place to its right.",
        reveals="b). Students who circle d) found the same place, not one tenth.",
        ell="Read “one tenth of” aloud.", tier2="Read aloud; give a place value chart.",
        watch="Circling d) 51,409. Note it for tomorrow.",
        support=S(["Build 32,427 with counters. The 4 hundreds are worth 400.", "Exchange 1 hundred for 10 tens: 400 is 40 tens; one tenth is 4 tens: 40.",
                   "Build each choice. Which has 4 counters in the tens? 19,542."],
                  ["Write all 5 numbers in a TTh Th H T O chart.", "Color each 4. Draw an arrow 1 place right from the 4 in 32,427.", "The arrow lands on the tens: 19,542."],
                  "“One tenth is one place to the right.”", [PV(32427, ("TTh", "Th", "H", "T", "O")), PV(19542, ("TTh", "Th", "H", "T", "O"))]))), steps=["Put 5,000 in the place value chart.", "One tenth: move each digit 1 place to the right.", "5 thousands becomes 5 hundreds: 500."])
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 46382}],
        [{"k": "column", "op": "+", "a": 456, "b": 378}, {"k": "base10", "a": 456, "b": 378, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456}],
        [{"k": "grid", "cols": 10, "rows": 5}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}, {"k": "areatiles", "cols": 10, "rows": 5}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3482}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3482]}, {"k": "arrowcards", "n": 3482, "split": True}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [100]}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "pvslide", "n": 7, "op": "×", "by": 10}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": "ends", "marks": [70]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 500}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [500]}, {"k": "arrowcards", "n": 500, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7000}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7000]}, {"k": "arrowcards", "n": 7000, "split": True}],
        [{"k": "numberline", "from": 0, "to": 700, "step": 70, "labels": "all"}, {"k": "pvchart", "digits": "700"}, {"k": "barmodel", "mode": "share", "total": 700, "groups": 70, "each": "?", "answer": 10}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 44}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [44]}, {"k": "arrowcards", "n": 44, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 600}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [600]}, {"k": "arrowcards", "n": 600, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2000}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2000]}, {"k": "arrowcards", "n": 2000, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3000}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3000]}, {"k": "arrowcards", "n": 3000, "split": True}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 80}, {"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": "ends", "marks": [80]}, {"k": "arrowcards", "n": 80, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 900}, {"k": "numberline", "from": 900, "to": 1000, "step": 10, "labels": "ends", "marks": [900]}, {"k": "arrowcards", "n": 900, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6600}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6600]}, {"k": "arrowcards", "n": 6600, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4365}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4365]}, {"k": "arrowcards", "n": 4365, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 8240}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "labels": "ends", "marks": [8240]}, {"k": "arrowcards", "n": 8240, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4000}, {"k": "numberline", "from": 0, "to": 4000, "step": 400, "labels": "all"}, {"k": "arrowcards", "n": 4000, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 30}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [30]}, {"k": "arrowcards", "n": 30, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 200}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [200]}, {"k": "arrowcards", "n": 200, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 77777}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "ends", "marks": [77777]}, {"k": "arrowcards", "n": 77777, "split": True}],
        [{"k": "numberline", "from": 0, "to": 800, "step": 80, "labels": "all"}, {"k": "pvchart", "digits": "800"}, {"k": "barmodel", "mode": "share", "total": 800, "groups": 80, "each": "?", "answer": 10}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 32427}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "ends", "marks": [32427]}, {"k": "arrowcards", "n": 32427, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5280}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5280]}, {"k": "arrowcards", "n": 5280, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 46382}, {"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}),
        ([{"k": "base10", "a": 456, "b": 378, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456}], {"k": "numberline", "from": 456, "to": 834, "open": True, "jumps": [[456, 834, "+378"]]}),
        ({"k": "grid", "cols": 10, "rows": 5}, {"k": "areatiles", "cols": 10, "rows": 5}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3482}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3482}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}, {"k": "bundles", "tens": 10, "ones": 0}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 50}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 50}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7000}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7000}),
        ({"k": "equalgroups", "groups": 10, "each": 70, "total": 700}, {"k": "numberline", "from": 0, "to": 700, "step": 70, "labels": "all"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 44}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 44}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 600}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 600}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2000}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2000}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3000}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3000}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 80}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 80}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 900}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 900}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6600}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6600}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4365}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4365}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 8240}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 8240}),
        ({"k": "barmodel", "mode": "share", "total": 4000, "groups": 400, "each": "?", "answer": 10}, {"k": "numberline", "from": 0, "to": 4000, "step": 400, "labels": "all"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 30}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 30}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 200}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 200}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 77777}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 77777}),
        ({"k": "barmodel", "mode": "share", "total": 800, "groups": 80, "each": "?", "answer": 10}, {"k": "numberline", "from": 0, "to": 800, "step": 80, "labels": "all"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 32427}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 32427}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5280}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5280}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401
_PVB = lambda d: [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": d}, {"k": "numberline", "from": 0, "to": d, "step": d // 10, "labels": "all"},
                  {"k": "arrowcards", "n": d, "split": True}]
# decision 7: a partly worked We Do 1 (the I Do 1 type): the value of each 4 is written; students write how many times
add_problem(L, "wedo", dict(prompt="Compare the 4 in 400 and the 4 in 40.", svg=pvchart([400, 40], hot={(0, 1), (1, 2)}, arrows=[UP(1, 0, 2, 1, "× ?")]),
                            work=frame(f'4 tens = 40. 4 hundreds = 400. 400 is {BOX} times 40.'), a="10 (400 = 10 × 40)",
                            notes="Partly worked: the value of each 4 is written. Students write how many times."),
            dict(intro="In this problem we finish the last step.", point="The 4 in 40 is 4 tens. The 4 in 400 is 4 hundreds. One place to the left, so 400 is 10 times 40.",
                 steps=["Read the first part: 4 tens = 40.", "Read the next part: 4 hundreds = 400.", "The 4 moved one place to the left.", "Students write 10."],
                 say="“4 tens. 4 hundreds. One place to the left. How many times as much?”", student="“The 4 in 400 is 10 times the 4 in 40.”",
                 ell="Gesture left for × 10. Frame: “___ is 10 times ___.”", tier2="Build 40 and 400 with place value counters.",
                 watch="Writing 100. Response: “How many places did the 4 move? One place is 10 times.”",
                 stuck="Reteach the prerequisite: 10 tens make 1 hundred. Count 10 ten counters in tens and exchange them for 1 hundred counter.", tools=[PV(400)]),
            S(["Build 40 with 4 ten counters.", "Make it 10 times: each ten counter becomes a hundred counter.", "4 hundreds = 400."],
              ["Chart: 40 on one row, 400 above.", "The arrow: the 4 moves 1 place left."], "“One place left: 10 times as much.”", [PV(40), PV(400)]),
            best=_PVB(400), tools=(PV(40), PV(400)), at=0)
# decision 7: 3 ★ problems of one type in a row (compare the same digit in two places, the I Do 1 type); the old ★ problems follow
for _i, (_a, _b, _d, _r0, _c0) in enumerate([(600, 60, 6, 2, 1), (8000, 800, 8, 1, 0), (70, 7, 7, 3, 2)]):
    _ta, _tb = f"{_a:,}", f"{_b:,}"
    add_problem(L, "youdo", dict(stars=1, prompt=f"Compare the {_d} in {_ta} and the {_d} in {_tb}.",
                                 svg=pvchart([_a, _b], hot={(0, _c0), (1, _r0)}, arrows=[UP(1, 0, _r0, _c0, "× ?")]), work=frame(f'{_ta} is {BOX} times {_tb}.'), a=f"10 ({_ta} = 10 × {_tb})"),
                dict(intro=f"In this problem we compare the {_d} in {_ta} and the {_d} in {_tb}.", point=f"★ The {_d} moved one place to the left, so {_ta} is 10 times {_tb}.",
                     steps=[f"1. Find the {_d} in {_tb}.", f"2. Find the {_d} in {_ta}: one place to the left.", "3. Write 10."],
                     tell="“How many places did the digit move? One place is 10 times.”", ell="Frame: “___ is 10 times ___.”",
                     tier2=f"Build {_tb} and {_ta} with place value counters.", watch="Writing 100. Response: “Count the places: one.”",
                     stuck="Reteach the prerequisite: 10 tens make 1 hundred. Exchange 10 ten counters for 1 hundred counter.", tools=[PV(_a), PV(_b)]),
                S([f"Build {_tb} with counters.", f"Make it 10 times: each counter becomes the next place: {_ta}."], [f"Chart: {_tb} under {_ta}. Arrow 1 place left."],
                  "“One place left: 10 times.”", [PV(_b), PV(_a)]),
                best=_PVB(_a), tools=(PV(_b), PV(_a)), at=_i)
_T = "Reteach the prerequisite: 10 tens make 1 hundred. Count 10 ten counters in tens and exchange them for 1 hundred counter."
_V = "Reteach the prerequisite: a digit's value. Put the number in a place value chart and say what the digit is worth."
_D = "Reteach the prerequisite: one tenth is ÷ 10. Exchange 1 hundred counter for 10 tens and share them into 10 groups."
fill_teacher(L, {
    "prereq": [("“Which column is the 4 in? What is it worth?”", "Reteach the prerequisite: the place names. Point to each column head and say it: thousands, hundreds, tens, ones."),
               ("“Count the tens: 10, 20, 30 ... 100.”", "Reteach the prerequisite: count in 10s to 100 on a number line."),
               ("“7 groups of 10. Count in 10s.”", "Reteach the prerequisite: count in 10s. Show 7 rods and count 10, 20 ... 70.")],
    "ido": [(None, _T), (None, _D), (None, _T)],
    "wedo": [(None, None), ("“Same digit, different place. What is each 4 worth?”", _V), ("“10 times: one place to the left.”", _T),
             ("“One tenth: one place to the right.”", _D), (None, _T)],
    "youdo": [(None, None)] * 3 + [(None, _T), (None, _D), (None, _V), (None, _V), (None, _V), (None, _T), (None, _T), (None, _T), (None, _V), (None, _T)],
    "exit": [("“Read it yourself. Find the 4 in 32,427 first.”", _D), ("“Read it yourself. One place to the right.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Compare the digit" problems

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][0] = dict(wide=True, prompt="Compare the 9 in 900 and the 9 in 90. Then find one tenth of 500.", work='<p class="frame">900 is <span class="box"></span> times 90.</p><p class="frame">500 ÷ 10 = <span class="box"></span></p>',
                    a="10 · 50", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 900}, {&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 500}]"></div><h4>Introduce</h4><p>In this problem we compare 900 and 90, then find one tenth of 500.</p><h4>Teaching point</h4><p>One place to the left is 10 times. One place to the right is one tenth, ÷ 10.</p><h4>How to do it</h4><ol><li>900 and 90: the 9 is one place to the left in 900. 900 is 10 times 90.</li><li>One tenth of 500: move the 5 one place to the right.</li><li>5 hundreds become 5 tens: 50.</li></ol><h4>Teacher words</h4><p>“Read it yourself. Which way does the digit move?”</p><h4>ELL access</h4><p>Read “one tenth of” aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud; give a place value chart.</p><h4>Watch for</h4><p>Writing 100 times, or 5 for one tenth of 500. Note it for tomorrow.</p><h4>If stuck</h4><p>Reteach the prerequisite: one tenth is ÷ 10. Exchange 1 hundred counter for 10 tens and share them into 10 groups.</p><h4>This shows</h4><p>10 and 50. Students who write 5 moved the digit 2 places.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 900}, {&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 500}]"></div><h5>Concrete (hands-on)</h5><ol><li>Build 90 with 9 ten counters. Make it 10 times: each ten becomes a hundred, 900.</li><li>Build 500 with 5 hundred counters. Exchange each hundred for 10 tens: 50 tens.</li><li>Share 50 tens into 10 equal groups: 5 tens each, 50.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 500}]"></div><h5>Visual</h5><ol><li>Write 900 and 90 in a Th H T O chart. Draw an arrow 1 place left from 90 to 900.</li><li>Write 500. Draw an arrow 1 place right.</li><li>The arrow lands on the tens: 50.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 900}]"></div><h5>Teacher words</h5><p>“10 times is one place to the left. One tenth is one place to the right.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;Th&quot;, &quot;H&quot;, &quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 900}, {&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 900, &quot;step&quot;: 90, &quot;labels&quot;: &quot;all&quot;, &quot;jumps&quot;: [[0, 90, &quot;90&quot;], [90, 180, &quot;90&quot;], [180, 270, &quot;90&quot;], [270, 360, &quot;90&quot;], [360, 450, &quot;90&quot;], [450, 540, &quot;90&quot;], [540, 630, &quot;90&quot;], [630, 720, &quot;90&quot;], [720, 810, &quot;90&quot;], [810, 900, &quot;90&quot;]]}, {&quot;k&quot;: &quot;barmodel&quot;, &quot;mode&quot;: &quot;share&quot;, &quot;total&quot;: 500, &quot;groups&quot;: 10, &quot;each&quot;: &quot;?&quot;, &quot;answer&quot;: 50}]"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("The 2 in 200 is 10 times the 2 in 20. Shows: one place left = × 10.", "900 is 10 times 90. Shows: one place left = × 10.</li><li>One tenth of 500 is 50. Shows: one place right = ÷ 10.")
