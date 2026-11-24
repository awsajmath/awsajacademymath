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
UP = lambda r0, r1, c0, c1: (r0, r1, c0, c1, "× 10")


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
        dict(q='<p class="big">35,406 + 12,385 =</p>', a="47,791", slide="35,406 + 12,385 = ___", strand="Add and subtract", when="last week", calc=True),
        dict(q=f'Find the perimeter.<div class="vis">{rect_lab("9 cm", "4 cm")}</div><p class="frame">{BOX} cm</p>',
             a="26 cm", slide="Find the perimeter.", strand="Measurement", when="last term"),
    ],
    prereq=[
        dict(q=f'Write the value of the 4.<div class="vis">{pvchart([3482], hot={(0, 1)}, cw=70, rh=60, fs=34)}</div><p class="frame">{BOX}</p>',
             a="400", slide="Write the value of the 4 in 3,482."),
        dict(q=f'Find how many tens make 1 hundred.<div class="vis">{counters(1, 10, 10, r=22)}</div><p class="frame">{BOX} tens</p>',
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
        dict(prompt="Compare the 5 in 500 and the 5 in 50.", svg=pvchart([500, 50], hot={(0, 1), (1, 2)}, arrows=[UP(1, 0, 2, 1)]),
             work=frame(f'500 is {BOX} times 50.'), a="10 (500 = 10 × 50)"),
        dict(prompt="Find one tenth of 7,000.", svg=pvchart([7000, "?"], hot={(0, 0)}, arrows=[DN(0, 1, 0, 1)]),
             work=frame(f'7,000 ÷ 10 = {BOX}'), a="700"),
        dict(prompt="Find 700 ÷ 70.", svg=pvchart([700, 70], hot={(0, 1), (1, 2)}, arrows=[UP(1, 0, 2, 1)]),
             work=frame(f'700 ÷ 70 = {BOX}'), a="10 (700 is 10 times 70)"),
    ],
    wedo=[
        dict(prompt="Compare the two 4s in 44.", svg=pvchart([44], hot={(0, 1), (0, 2)}, heads=("H", "T", "O")),
             work=frame(f'4 tens = {BOX}') + frame(f'40 is {BOX} times 4.'), a="40; 10 times"),
        dict(prompt="Find 10 times 600.", svg=pvchart([600, "?"], hot={(0, 1)}, arrows=[UP(0, 1, 1, 0)]),
             work=frame(f'10 × 600 = {BOX}'), a="6,000"),
        dict(prompt="Find one tenth of 2,000.", svg=pvchart([2000, "?"], hot={(0, 0)}, arrows=[DN(0, 1, 0, 1)]),
             work=frame(f'2,000 ÷ 10 = {BOX}'), a="200"),
        dict(prompt="Tiny says the 3 in 3,000 is 100 times the 3 in 300. Is Tiny right?",
             svg=pvchart([3000, 300], hot={(0, 0), (1, 1)}), work=choices(["Yes", "No"]) + frame(f'3,000 is {BOX} times 300.'),
             a="No. 3,000 is 10 times 300."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 10 times 80.", svg=pvchart([80, "?"], hot={(0, 2)}, arrows=[UP(0, 1, 2, 1)]),
             work=frame(f'10 × 80 = {BOX}'), a="800"),
        dict(stars=1, prompt="Find one tenth of 900.", svg=pvchart([900, "?"], hot={(0, 1)}, arrows=[DN(0, 1, 1, 2)]),
             work=frame(f'900 ÷ 10 = {BOX}'), a="90"),
        dict(stars=1, prompt="Write the value of each 6 in 6,600.", svg=pvchart([6600], hot={(0, 0), (0, 1)}),
             work=frame(f'{BOX} and {BOX}'), a="6,000 and 600"),
        dict(stars=2, prompt="Find the number with a 4 worth 10 times the 4 in 8,240. Circle it.", svg=pvchart([8240], hot={(0, 2)}),
             work=choices(["6,412", "4,179", "1,354"]), a="6,412 (its 4 is 400, 10 times 40)", multistep=False),
        dict(stars=2, prompt="Find 4,000 ÷ 400.", svg=pvchart([4000, 400], hot={(0, 0), (1, 1)}),
             work=frame(f'4,000 ÷ 400 = {BOX}'), a="10"),
        dict(stars=2, prompt="Complete the chain.", svg=chain([30, None, None], ["× 10", "× 10"]), a="300, 3,000"),
        dict(stars=3, prompt="Compare the 7 in the thousands place and the 7 in the hundreds place.",
             svg=pvchart([77777], heads=("TTh", "Th", "H", "T", "O"), hot={(0, 1), (0, 2)}, cw=82),
             work=frame(f'7,000 is {BOX} times 700.'), a="10"),
        dict(stars=3, prompt="Yusuf says 800 ÷ 80 = 8. Is Yusuf right?", svg=pvchart([800, 80], hot={(0, 1), (1, 2)}),
             work=choices(["Yes", "No"]) + frame(f'800 ÷ 80 = {BOX}'), a="No. 800 ÷ 80 = 10."),
    ],
    exit=[
        dict(wide=True, prompt="Find the number with a 5 worth one tenth of the 5 in 5,280. Circle it.", svg=pvchart([5280], hot={(0, 0)}, cw=70, rh=56, fs=34),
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
<h4>Skip if overloaded</h4><p>Protect: one × 10 and one ÷ 10 problem, and the ★★ circle-the-number problem (test format). Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The 2 in 200 is 10 times the 2 in 20. Shows: one place left = × 10.</li><li>3,507: its 5 is 500, one tenth of the 5 in 5,280. Shows: one place right = ÷ 10, in the test's multiple choice format.</li></ul>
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

finish(L, {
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
        dict(intro="We check what Tiny says.", point="One place to the left is 10 times, so Tiny is not right.",
             steps=["Find the 3 in 300: hundreds.", "Find the 3 in 3,000: thousands.", "One place: 10 times.", "Circle No."],
             say="“Count the places it moved.”", student="“No. 3,000 is 10 times 300.”",
             ell="Frame: “I agree / I do not agree because ___.”", tier2="Point and count the place moved: one.",
             watch="Agreeing because 3,000 is big. Response: “How many places did the 3 move?”"),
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
        dict(intro="Check what Yusuf says: 800 ÷ 80 = 8.", point="800 is 10 times 80, so 800 ÷ 80 = 10, not 8.",
             steps=["1. Compare the 8s.", "2. 800 is 10 times 80.", "3. Circle No. Write 10."],
             tell="“How many 80s make 800?”", ell="Frame: “I do not agree because ___.”",
             tier2="Count in 80s on a number line.", watch="Agreeing because of the digit 8. Response: “Look at the values, not the digits.”",
             tools=[{"k": "numberline", "from": 0, "to": 800, "step": 80, "labels": "all"}], reveals="Explains with place value."),
    ],
    "exit": [
        dict(intro="Find the number with a 5 worth one tenth of the 5 in 5,280.", point="The 5 in 5,280 is 5,000. One tenth is one place to the right: 500. 3,507 has a 5 in the hundreds.",
             ell="Frame: “The 5 in ___ is worth ___.”", tier2="Write each choice in a place value chart. Color the 5 red.",
             watch="Circling 1,452 (50 is one hundredth). Response: “One place right, not two.”", reveals="Picks the digit worth one tenth (test format, multiple choice).", tools=[PV(5280), PV(3507)]),
        dict(intro="Compare the 2 in 200 and the 2 in 20.", point="The 2 moved one place to the left, from tens to hundreds, so it is worth 10 times as much.",
             ell="Read aloud. Frame: “___ is 10 times ___.”", tier2="Allow counters.",
             watch="Writing 100. Response: “Count the places.”", reveals="One place left = × 10.", tools=[PV(200)]),
    ],
})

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
        watch="Circling b) 6,203 (the biggest number). Response: “We compare the 6s, not the numbers. What is the 6 in 6,203 worth?”")))
exit_swap(L, dict(wide=True, prompt="Which number has a 4 worth 1/10 of the 4 in 32,427? Circle it.",
    work=choices(["a) 43,803", "b) 19,542", "c) 24,170", "d) 51,409"]), a="b) 19,542 (40 is 1/10 of 400)",
    guide=_gd(intro="In this problem we find a 4 worth one tenth of the 4 in 32,427.",
        steps=["The 4 in 32,427 is in the hundreds: 400.", "1/10 of 400 is 40: the tens place.", "Find a 4 in the tens: 19,542. Circle b)."],
        tools=[PV(32427, ("TTh", "Th", "H", "T", "O")), PV(19542, ("TTh", "Th", "H", "T", "O"))],
        point="One tenth of a place is the place to its right.",
        reveals="b). Students who circle d) found the same place, not one tenth.",
        ell="Read “one tenth of” aloud.", tier2="Read aloud; give a place value chart.",
        watch="Circling d) 51,409. Note it for tomorrow.")), steps=["Put 5,000 in the place value chart.", "One tenth: move each digit 1 place to the right.", "5 thousands becomes 5 hundreds: 500."])
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]
