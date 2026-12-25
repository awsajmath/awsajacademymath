"""G2 · Break apart numbers to 1,000.
Sources: WRM Y3 Autumn Block 1 Step 6 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base-10 blocks in hundreds,
tens and ones order, a big place value chart with counters, and part-whole models with the whole on top."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg
from defs._yb07 import (w4, fr, big, choices, vis, ns, PV, warm_guide, guide_url, hto_chart, pw, b10, TF)

HTO = fr(f'{SBOX} hundreds, {SBOX} tens and {SBOX} ones')

W4, WARM = w4([
    dict(q=big("7 + 6 = {B}"), a="13", slide="7 + 6 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Circle the time.{vis(svg.clock(3, 30, r=58))}{choices(["3 o’clock", "half past 3"])}', a="half past 3",
         slide="Circle the time: 3 o’clock or half past 3?", strand="Time", when="last term"),
    dict(q=f'Count the money.{vis(coins_svg([25, 10, 5], grade="Grade 2"))}<p class="big">{SBOX} dirhams</p>', a="40 dirhams",
         slide="25 dh, 10 dh and 5 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=big("46 − 20 = {B}"), a="26", slide="46 − 20 = ___", strand="Subtract tens", when="last term", calc=True),
])

L = dict(
    id="G2_Partition_numbers_to_1000", warm_h=30, check_h=46,
    tools=["pvchart", "flat", "rod", "cube", "partwhole"],
    grade="Grade 2",
    title="Break apart numbers to 1,000",
    ican="I can break apart a 3-digit number into hundreds, tens and ones.",
    ccss="2.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 3 · Autumn Block 1 · Step 6",
    warm_domains=["Add facts", "Time", "Money", "Subtract tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("24 = 20 + {B}"), a="4", slide="24 = 20 + ___"),
        dict(q=f'What is the <b>3</b> worth in 38?{choices([3, 30])}', a="30", slide="What is the 3 worth in 38? 3 or 30?"),
        dict(q=f'Circle the number.<p class="big">1 hundred, 2 tens, 5 ones</p>{choices([125, 152, 521])}', a="125", slide="1 hundred, 2 tens, 5 ones. Circle: 125, 152 or 521?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("part", "a piece of the whole"), ("whole", "all of it, the number")],
        svg=svg.side_by_side(svg.base10_hto(3, 4, 3, s=8), pw(343, [300, 40, 3], r=30), gap=36),
        rule="Find the value of each digit. Write the parts with +. 343 = 300 + 40 + 3.",
        stem="___ is a part, ___ is a part and ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Break apart 343. Write the parts.", svg=svg.base10_hto(3, 4, 3, s=8), work=ns(343),
             a="3 hundreds, 4 tens and 3 ones · 343 = 300 + 40 + 3",
             notes="DO: Point to the flats: “100, 200, 300.” The rods: “10, 20, 30, 40.” The cubes: “1, 2, 3.” SAY: “300 is a part, 40 is a part and 3 is a part. The whole is 343.” Write 343 = 300 + 40 + 3."),
        dict(prompt="Complete the part-whole model.", svg=pw(257, [None, None, None]), work="",
             a="200, 50, 7 · 257 = 200 + 50 + 7",
             notes="THINK ALOUD: “257 is the whole. It goes on top. The 2 is in the hundreds place: it is worth 200. The 5 is worth 50. The 7 is worth 7.” Write the parts, then the number sentence."),
        dict(wide=True, prompt="Break apart 406.", svg=hto_chart(4, 0, 6), work=ns(406, 2),
             a="406 = 400 + 6",
             notes="ASK: “How many tens?” (0.) SAY: “There are no tens. The 0 keeps the tens place. The parts are 400 and 6.” Write 406 = 400 + 6."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=pw(425, [400, 20, None]), work="",   # partly worked (decision 7): students finish the last part
             a="5 · 425 = 400 + 20 + 5",
             notes="Partly worked: 400 and 20 are done. ASK: “What is the 5 worth?” Students write the last part. Partners say the stem together."),
        dict(prompt="What is the number? Complete the part-whole model.", svg=hto_chart(2, 6, 1), work=vis(pw(None, [None, None, None], r=28)),
             a="261 · 261 = 200 + 60 + 1",
             notes="Count each column. SAY: “2 hundreds, 6 tens and 1 one. The number is 261.” Then write the values."),
        dict(prompt="Circle the value of the 6 in 462.", work=big("462") + choices([6, 60, 600]),
             a="60", notes="ASK: “Which place is the 6 in?” (tens.) “What is it worth?” (60.) Then the 6 in 621: worth 600."),
        dict(wide=True, prompt="Complete.", work=fr(f'738 = 700 + {BOX} + 8'),
             a="30", notes="Cold call: “What is the 3 in 738 worth?” (30.) “Check: 700 + 30 + 8 = 738.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=pw(157, [100, None, None]), work="", a="50 and 7"),
        dict(stars=1, prompt="What is the number? Complete the part-whole model.", svg=hto_chart(3, 1, 5), work=vis(pw(None, [None, None, None], r=28)),
             a="315 · 300, 10 and 5"),
        dict(stars=1, prompt="Break apart 234. Complete the part-whole model.", svg=svg.base10_hto(2, 3, 4, s=8), work=vis(pw(234, [None, None, None], r=28)),
             a="200, 30 and 4"),
        dict(stars=2, wide=True, prompt="Complete.", work=fr(f'673 = 600 + {BOX} + 3'), a="70"),
        dict(stars=2, prompt="Break apart 206.", svg=pw(206, [None, None]), work="", a="200 and 6"),
        dict(stars=2, prompt="Write the value of the 3.", work=fr(f'137: {BOX}') + fr(f'390: {BOX}'), a="30 · 300"),
        dict(stars=3, wide=True, prompt="Circle True or False. 538 = 500 + 3 + 8", work=TF + ns(538), a="False · 538 = 500 + 30 + 8"),
        dict(stars=3, wide=True, prompt="Find the whole.", work=fr(f'{BOX} = 700 + 5') + fr(f'{BOX} = 60 + 2 + 400'), a="705 · 462"),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 518.", svg=svg.base10_hto(5, 1, 8, s=7), work=ns(518), a="518 = 500 + 10 + 8"),
        dict(wide=True, prompt="Circle the value of the 3 in 390.", work=choices([3, 30, 300]), a="300"),
    ],
)
L["student_intro"] = "In this lesson we will break apart a 3-digit number into hundreds, tens and ones."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 6 · Break apart numbers to 1,000"
L["guide_url"] = guide_url("G2", 1, 6)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number is broken apart into the value of its hundreds, tens and ones and written as an addition: “___ is a part, ___ is a part and ___ is a part. The whole is ___.”</p>
<div class="dnm"><b>Do not miss:</b> break apart into the value, not the digit: 343 = 300 + 40 + 3. A 0 keeps its place (406 = 400 + 6).</div>
<h4>Key model</h4><p>Base-10 blocks, a hundreds / tens / ones chart and a part-whole model (whole on top, parts below).</p>
<h4>Avoid</h4><p>538 = 500 + 3 + 8 (the tens digit, not its value). Other ways to break apart come next lesson.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, time, money, subtract tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Break apart a 2-digit number: 24 = 20 + 4.</li><li>Part-whole model to 100.</li><li>Count hundreds, tens and ones.</li></ul>
<div class="dnm"><b>Gate:</b> if a student writes 24 = 2 + 4, stop. Build 24 with rods and cubes and break it apart in a part-whole model (instructional assistant pre-teach) before 3-digit numbers.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split a number into parts</li><li><b>part</b> = a piece of the whole</li><li><b>whole</b> = all of it, the number</li></ul>
<h4>Teacher words</h4><ul><li>“What is the value of this digit? Where is it?”</li><li>“What is the whole? What are the parts?”</li><li>“Write it as an addition: ___ + ___ + ___.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it: place, value, part, addition. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Base-10: name each place, say each value, write the addition.</li><li>Part-whole model: the whole on top, three parts.</li><li>A 0 in the tens: two parts.</li></ol>
<h4>Watch for</h4><ul><li><b>343 = 3 + 4 + 3:</b> “The 4 is in the tens place. What is it worth?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to a digit. B says “The ___ is worth ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>The whole and a part swapped:</b> “The whole goes on top. The parts add up to the whole.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base-10 blocks and a part-whole mat on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: standard way to break apart, part-whole model, addition. Leave the ★★★ problems until standard breaking apart is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>518 = 500 + 10 + 8. Shows: breaks apart into values and writes the addition.</li></ul>
<h4>Show call</h4><p>Show 538 = 500 + 3 + 8 in a part-whole model. “Is this correct? How do you know?” (False: the 3 is worth 30.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ hundreds, ___ tens and ___ ones.” “The ___ is worth ___.” “___ = ___ + ___ + ___.”</p><h4>Support</h4><p>Base-10 blocks, place value counters and a part-whole mat.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: make 10 (7 + 3 + 3); the minute hand on 6 is half past; count the coins from the biggest; take away tens: 46, 36, 26.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we break apart 24.", steps=["24 is 2 tens and 4 ones.", "2 tens is 20.", "Write 4."], tools=[PV(24)],
        point="Break apart a 2-digit number by value.", say="“What is the 2 worth?”", ell="Frame: “24 is 20 and ___.”", tier2="Build 24 with 2 rods and 4 cubes.",
        watch="Writing 2 + 4. Response: “The 2 is in the tens place. It is worth 20.”", stuck="Gate: break apart 2-digit numbers with rods and cubes first."),
    _gd(intro="In this problem we find what the 3 in 38 is worth.", steps=["The 3 is in the tens place.", "3 tens is 30.", "Circle 30."], tools=[PV(38)],
        point="Value of a tens digit.", say="“Which place is the 3 in?”", ell="Frame: “The 3 is worth ___.”",
        tier2="Build 38 with 3 rods and 8 cubes. Count the rods: 10, 20, 30.", watch="Circling 3. Response: “Count the rods in 10s.”"),
    _gd(intro="In this problem we find the number with 1 hundred, 2 tens and 5 ones.", steps=["Hundreds: 1.", "Tens: 2. Ones: 5.", "Circle 125."], tools=[PV(125)],
        point="Hundreds, tens and ones make a 3-digit number.", say="“Start with the hundreds.”", ell="Frame: “1 hundred, 2 tens and 5 ones is 125.”", tier2="Build it: 1 flat, 2 rods, 5 cubes.",
        watch="Circling 521. Response: “Hundreds first, then tens, then ones.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: break apart, part and whole.",
                       point="We split a number into the value of each digit. The parts add up to the whole, because 300 and 40 and 3 more make 343.",
                       ell="Pre-teach 3 words with a gesture: hands together for “whole”, hands apart for “break apart”. Point to each part.",
                       student="“___ is a part, ___ is a part and ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Build the number with blocks, then move each group into a circle of the part-whole mat before writing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we break apart 343 from blocks.", steps=["Count the flats: 300.", "Count the rods: 40.", "Count the cubes: 3.", "Write 343 = 300 + 40 + 3."], tools=[PV(343)],
        point="Each part is the value of a digit.", say="“The 4 is worth 40 because it is in the tens place.”", student="“300 is a part, 40 is a part and 3 is a part. The whole is 343.”",
        ell="Point to each block group as you say its value.", tier2="Build 343 with real blocks. Cover two groups, say one value at a time.",
        watch="Writing 3 + 4 + 3. Response: “Count the rods: 10, 20, 30, 40. The 4 is worth 40.”"),
    _gd(intro="In this problem we fill the part-whole model for 257.", steps=["Write 257 on top: the whole.", "The 2 is worth 200.", "The 5 is worth 50. The 7 is worth 7.", "Write 257 = 200 + 50 + 7."], tools=[{"k": "partwhole", "whole": 257, "parts": [200, 50, 7]}],
        point="The whole on top, the parts below.", say="“The parts add up to the whole.”", student="“257 = 200 + 50 + 7.”", ell="Gesture: whole on top, parts below.",
        tier2="Build 257 with blocks, then move each group onto a part circle.", watch="Writing 257 in a part circle. Response: “257 is all of it. It goes on top.”"),
    _gd(intro="In this problem there are no tens.", steps=["4 hundreds: 400.", "0 tens: no tens part.", "6 ones: 6.", "Write 406 = 400 + 6."], tools=[PV(406)],
        point="A 0 keeps the place. There is no tens part.", say="“How many tens? 0.”", student="“406 = 400 + 6.”", ell="Frame: “There are 0 tens.”",
        tier2="Build it: 4 flats, no rods, 6 cubes.", watch="Reading 406 as 46. Response: “Read the chart: 4 hundreds. It is 406.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we finish the last step.", steps=["Read the parts that are done: 400 and 20.", "The 5 is in the ones: 5.", "Write 5. Say: 425 = 400 + 20 + 5."], tools=[{"k": "partwhole", "whole": 425, "parts": [400, 20, "?"]}],
        point="2 parts are done. Find the last part by value.", say="“400 and 20 are done. What is the 5 worth?”", student="“20 is a part and 5 is a part.”", ell="Partners say the stem together.", tier2="Build 425 with blocks.",
        watch="Writing 2 and 5. Response: “The 2 is in the tens place. Count the rods.”"),
    _gd(intro="In this problem we read the chart and break apart the number.", steps=["Count the 100s: 2.", "Count the 10s: 6. Count the 1s: 1.", "Write 261 on top.", "Write 200, 60 and 1 below."], tools=[PV(261)],
        point="Chart to number to parts.", say="“How many hundreds? Tens? Ones?”", student="“2 hundreds, 6 tens and 1 one. The number is 261.”", ell="Point to each column heading.",
        tier2="Put real counters on a chart.", watch="Writing 216. Response: “Hundreds first, then tens, then ones.”"),
    _gd(intro="In this problem we find what the 6 is worth.", steps=["Find the 6 in 462.", "It is in the tens place.", "Circle 60."], tools=[PV(462)],
        point="Same digit, different place, different value.", say="“The 6 in 621 is worth 600. The 6 in 462?”", student="“The 6 is worth 60 because it is in the tens place.”",
        ell="Forced choice first: “6 or 60?”", tier2="Put 462 in a place value chart. Point to the 6.", watch="Circling 6. Response: “Which place? Tens. 6 tens is 60.”"),
    _gd(intro="In this problem we find a missing part.", steps=["738: the 3 is in the tens.", "Write 30.", "Check: 700 + 30 + 8 = 738."], tools=[PV(738)],
        point="Missing part by value.", say="“What is the 3 worth?”", student="“The 3 is worth 30.”", ell="Read each sentence aloud.", tier2="Use place value arrow cards: 700, 30, 8.",
        watch="Writing 3. Response: “Check: does 700 + 3 + 8 make 738?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we fill the part-whole model for 157.", steps=["The 5 is worth 50.", "The 7 is worth 7.", "Write 50 and 7."], tools=[{"k": "partwhole", "whole": 157, "parts": [100, "?", "?"]}],
        point="★ Part-whole model.", tell="“Each part is a value: hundreds, tens, ones.”", ell="Point: whole on top, parts below.", tier2="Build 157 with blocks.",
        watch="Writing 5 and 7. Response: “The 5 is in the tens place.”"),
    _gd(intro="In this problem we read the chart.", steps=["Count each column.", "Write 315 on top.", "Write 300, 10 and 5 below."], tools=[PV(315)],
        point="★ Chart to number to parts.", tell="“1 ten is worth 10.”", ell="Frame: “3 hundreds, 1 ten and 5 ones.”", tier2="Put counters on a chart.",
        watch="Writing 300 + 1 + 5. Response: “1 ten is 10.”"),
    _gd(intro="In this problem we break apart 234 from blocks.", steps=["Count the flats: 200.", "Count the rods: 30.", "Count the cubes: 4.", "Write 200, 30 and 4."], tools=[PV(234)],
        point="★ Blocks to parts.", tell="“Count each kind of block. Write its value.”", ell="Frame: “30 is a part.”", tier2="Build it with real blocks.",
        watch="Writing 3 + 4. Response: “Count the rods in 10s.”"),
    _gd(intro="In this problem we find a missing part.", steps=["673: the 7 is in the tens.", "The 7 is worth 70.", "Write 70."], tools=[PV(673)],
        point="★★ Missing part by value.", tell="“Check: do the parts make the whole?”", ell="Read each sentence aloud.", tier2="Use arrow cards.",
        watch="Writing 7. Response: “Which place is it in?”"),
    _gd(intro="In this problem 206 has no tens.", steps=["The 2 is worth 200.", "0 tens: no part.", "The 6 is worth 6.", "Write 206 = 200 + 6."], tools=[PV(206)],
        point="★★ A 0 keeps the place.", tell="“There are 0 tens. Only 2 parts.”", ell="Frame: “There are 0 tens.”", tier2="Build it: 2 flats, 6 cubes.",
        watch="Writing 20 + 6. Response: “The 2 is in the hundreds place.”"),
    _gd(intro="In this problem we find what the 3 is worth.", steps=["137: the 3 is in the tens. 30.", "390: the 3 is in the hundreds. 300."], tools=[PV(390)],
        point="★★ Value of a digit.", tell="“Find the place first. Then the value.”", ell="Frame: “The 3 is worth ___.”", tier2="Put each number in a place value chart.",
        watch="Writing 3 for both. Response: “Which place is the 3 in?”"),
    _gd(intro="In this problem we check a way to break apart.", steps=["538: the 3 is in the tens.", "The 3 is worth 30, not 3.", "Circle False.", "Write 538 = 500 + 30 + 8."], tools=[PV(538)],
        point="★★★ Spot the mistake: digit, not value.", tell="“Check the tens. Is it 3 or 30?”", ell="Frame: “It is false. The 3 is worth 30.”", tier2="Build 538 with blocks.",
        watch="Circling True. Response: “Add 500 + 3 + 8. Is it 538?” (No, 511.)", reveals="Breaks apart by value. Skip if overloaded."),
    _gd(intro="In this problem we find the whole from the parts.", steps=["700 + 5: 7 hundreds, 0 tens, 5 ones.", "Write 705.", "60 + 2 + 400: find the hundreds first.", "Write 462."], tools=[PV(462)],
        point="★★★ Parts to whole, with 0 and in a new order.", tell="“Find the hundreds part first.”", ell="Read each sentence aloud.", tier2="Put arrow cards on top of each other.",
        watch="Writing 75 or 624. Response: “Which part is hundreds? Put it first.”", reveals="Builds the whole from any order. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we break apart 518.", steps=["500, 10 and 8.", "Write 518 = 500 + 10 + 8."], tools=[PV(518)],
        point="Breaks apart into values.", reveals="518 = 500 + 10 + 8.", ell="Read the prompt aloud.", tier2="Allow blocks.", watch="500 + 1 + 8. Note it for tomorrow."),
    _gd(intro="In this problem we find what the 3 in 390 is worth.", steps=["The 3 is in the hundreds place.", "Circle 300."], tools=[PV(390)],
        point="Reads value from the place.", reveals="300.", ell="Read the prompt aloud.", tier2="Allow a place value chart.", watch="Circling 3 or 30. Note it for tomorrow."),
]): p["guide"] = g

# ---------------------------------------------------------------- qw3 (27 Nov): why on every teaching point
from defs._yb03 import add_note as _why
for sec, ws in {
    "prereq": ["The 2 is in the tens place, so it is worth 2 tens, 20; the rest is 4 ones.",
               "Its place gives a digit its value: 3 in the tens place is 3 tens, 30.",
               "We write the hundreds digit first, then tens, then ones, so the digits are in the right places: 125."],
    "youdo": ["The 5 is in the tens place, so it is worth 50, and the 7 is 7 ones; 100 + 50 + 7 = 157.",
              "Each column tells the value of its counters: 3 hundreds is 300, 1 ten is 10, 5 ones is 5.",
              "Each kind of block has its own value: 2 flats are 200, 3 rods are 30, 4 cubes are 4.",
              "The 7 is in the tens place, so the missing part is 7 tens, 70.",
              "There are 0 tens, so there is no tens part: 206 is only 200 and 6.",
              "The same digit is worth more in a place further left: 3 tens is 30, 3 hundreds is 300.",
              "The 3 is in the tens place, so it is worth 30; 500 + 3 + 8 is only 511.",
              "Each part tells its own place, so we put the hundreds part first, whatever order the parts are in."],
    "exit": ["Each digit's place gives its value: 5 hundreds, 1 ten, 8 ones is 500 + 10 + 8.",
             "The 3 is in the hundreds place, so it is worth 3 hundreds, 300."],
}.items():
    for p, w in zip(L[sec], ws):
        p["guide"] = _why(p["guide"], None, w)

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


def _part(n):
    h, t, o = n // 100, n // 10 % 10, n % 10
    parts = [x for x in (h * 100, t * 10, o) if x]
    blocks = ", ".join(x for x in (f"{h} flats" if h else "", f"{t} rods" if t else "", f"{o} cubes" if o else "") if x)
    return _S([f"Build {n} with base 10: {blocks}.", "Move each kind of block into its own circle of a part-whole mat.", "Count each circle: " + ", ".join(str(x) for x in parts) + "."],
              [f"Draw a part-whole model: {n} on top.", "Write " + ", ".join(str(x) for x in parts) + " in the parts.", f"Check: {' + '.join(str(x) for x in parts)} = {n}."],
              f"“{' is a part, '.join(str(x) for x in parts)} is a part. The whole is {n}.”",
              [PV(n), {"k": "partwhole", "whole": n, "parts": parts}])


def _val(n, d):
    return _S([f"Build {n} on a place value chart with counters.", f"Find the column with the {d}.", "Say the column name: that is what it is worth."],
              [f"Write {n} in a chart with H, T, O.", f"Circle the {d}. Read its column."], f"“Which place is the {d} in? So it is worth ___.”", [PV(n)])


_add_support(L, {
    "prereq": [_part(24), _val(38, 3),
               _S(["Put 1 flat, 2 rods and 5 cubes in a row.", "Count: 100, 110, 120, 121 ... 125."], ["Write 1, 2, 5 in H, T, O."], "“Hundreds first, then tens, then ones.”", [PV(125)])],
    "ido": [_part(343), _part(257), _part(406)],
    "wedo": [_part(425),
             _S(["Put counters on a chart: 2 hundreds, 6 tens, 1 one.", "Read the number: 261.", "Move the counters into the part circles: 200, 60, 1."], ["Write 261 on top, 200, 60 and 1 below."],
                "“Count each column. Then write its value.”", [PV(261), {"k": "partwhole", "whole": 261, "parts": [200, 60, 1]}]),
             _val(462, 6), _part(738)],
    "youdo": [_part(157),
              _S(["Put counters on a chart: 3 hundreds, 1 ten, 5 ones.", "Read: 315. Move them into parts: 300, 10, 5."], ["Write 315 on top; 300, 10, 5 below."], "“1 ten is worth 10.”",
                 [PV(315), {"k": "partwhole", "whole": 315, "parts": [300, 10, 5]}]),
              _part(234), _part(673), _part(206),
              _S(["Build 137 and 390 on 2 place value charts.", "Find the 3 in each.", "137: tens, 30. 390: hundreds, 300."], ["Write both numbers in H, T, O.", "Circle each 3 and read its column."],
                 "“Same digit, different place, different value.”", [PV(137), PV(390)]),
              _S(["Build 538: 5 flats, 3 rods, 8 cubes.", "The 3 rods are 30, not 3.", "So 500 + 3 + 8 is wrong: false."], ["Part-whole model: 538 on top, 500, 30, 8 below."],
                 "“Count the rods in 10s.”", [PV(538), {"k": "partwhole", "whole": 538, "parts": [500, 30, 8]}]),
              _S(["Build 700 + 5: 7 flats, no rods, 5 cubes: 705.", "Build 60 + 2 + 400: 4 flats, 6 rods, 2 cubes: 462."], ["Write each part in its column of an H, T, O chart.", "Read the number."],
                 "“Put the hundreds first.”", [PV(705), PV(462)])],
    "exit": [_part(518), _val(390, 3)],
})

L["warm4_guides"] = [
    _gd(intro="Box 1: we add 7 and 6.", steps=["7 and 3 make 10.", "3 more: 13."], point="Making 10 first is easier: 7 + 3 = 10, and 6 is 3 and 3.", ell="Frame: “7 + 6 = ___.”",
        tier2="Use a double ten frame.", watch="Writing 12. Response: “Count on 6 from 7.”", tools=[{"k": "tenframe", "count": 7, "count2": 6, "frames": 2}],
        support=_S(["Put 7 counters in a ten frame and 6 in another.", "Move 3 to fill the first frame: 10 and 3. 13."], ["Number line 0 to 20: jump 7 to 10, then 10 to 13."], "“Make 10 first.”",
                   [{"k": "tenframe", "count": 7, "count2": 6, "frames": 2}])),
    _gd(intro="Box 2: we read the clock.", steps=["The minute hand is on 6.", "That is half way around: half past.", "The hour hand is past 3: half past 3."], point="When the minute hand is on 6 it has gone half way around, so it is half past the hour.",
        ell="Frame: “It is half past ___.”", tier2="Use a geared clock.", watch="Choosing 3 o’clock. Response: “Where is the long hand?”", tools=[{"k": "clock", "time": "3:30"}],
        support=_S(["Set a clock to 3:00.", "Turn the minute hand half way around to 6: half past 3."], ["Draw a clock. Shade half of it from 12 to 6."], "“Half way around is half past.”", [{"k": "clock", "time": "3:30"}])),
    _gd(intro="Box 3: we count dirhams.", steps=["25.", "35.", "40."], point="Start with the coin worth the most, then count on.", ell="Frame: “There are ___ dirhams.”",
        tier2="Use play coins.", watch="Writing 3. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 10, 5]}],
        support=_S(["Lay out play coins 25, 10, 5.", "Count on: 25, 35, 40."], ["Write the count under each coin."], "“Start with the biggest coin.”", [{"k": "coins", "coins": [25, 10, 5]}])),
    _gd(intro="Box 4: we take away tens.", steps=["46 take away 2 tens.", "46, 36, 26."], point="20 is 2 tens, so only the tens change: 4 tens − 2 tens = 2 tens.", ell="Frame: “46 − 20 = ___.”",
        tier2="Use rods and cubes.", watch="Writing 44. Response: “20 is 2 tens.”", tools=[{"k": "numberline", "from": 20, "to": 50, "step": 2, "labels": [20, 26, 36, 46, 50], "jumps": [[46, 36, "−10"], [36, 26, "−10"]]}],
        support=_S(["Make 46 with 4 rods and 6 cubes.", "Take away 2 rods: 26."], ["Hundred square: start at 46, go up 2 rows: 26."], "“Take away the tens.”", [{"k": "hundred", "shade": [26, 36, 46]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The part-whole model first, then the place value chart, then arrow cards.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 6], "answer": 13}, {"k": "rekenrek", "beads": 20, "show": 13}],
        [{"k": "clock", "time": "3:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "labels": [25, 35, 40], "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}],
        [{"k": "numberline", "from": 20, "to": 50, "step": 2, "labels": [20, 26, 36, 46, 50], "jumps": [[46, 36, "−10"], [36, 26, "−10"]]}, {"k": "hundred", "shade": [26, 36, 46]}, {"k": "base10", "a": 46, "b": 20, "op": "-"}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 24, "parts": [20, 4]}, {"k": "pvchart", "digits": 24, "show": "hidden"}, {"k": "arrowcards", "n": 24, "split": True}],
        [{"k": "pvchart", "digits": 38, "show": "hidden"}, {"k": "arrowcards", "n": 38, "split": True}, {"k": "base10", "a": 38, "op": "show"}],
        [{"k": "pvchart", "digits": 125, "show": "hidden"}, {"k": "arrowcards", "n": 125, "split": True}, {"k": "base10", "a": 125, "op": "show"}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 343, "parts": [300, 40, 3]}, {"k": "pvchart", "digits": 343, "show": "hidden"}, {"k": "arrowcards", "n": 343, "split": True}],
        [{"k": "partwhole", "whole": 257, "parts": [200, 50, 7]}, {"k": "pvchart", "digits": 257, "show": "hidden"}, {"k": "arrowcards", "n": 257, "split": True}],
        [{"k": "partwhole", "whole": 406, "parts": [400, 6]}, {"k": "pvchart", "digits": 406, "show": "hidden"}, {"k": "arrowcards", "n": 406, "split": True}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 425, "parts": [400, 20, "?"]}, {"k": "pvchart", "digits": 425, "show": "hidden"}, {"k": "arrowcards", "n": 425, "split": True}],
        [{"k": "partwhole", "whole": 261, "parts": [200, 60, 1]}, {"k": "pvchart", "digits": 261, "show": "hidden"}, {"k": "arrowcards", "n": 261, "split": True}],
        [{"k": "pvchart", "digits": 462, "show": "hidden"}, {"k": "arrowcards", "n": 462, "split": True}, {"k": "base10", "a": 462, "op": "show"}],
        [{"k": "partwhole", "whole": 738, "parts": [700, 30, 8]}, {"k": "pvchart", "digits": 738, "show": "hidden"}, {"k": "arrowcards", "n": 738, "split": True}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 157, "parts": [100, "?", "?"]}, {"k": "pvchart", "digits": 157, "show": "hidden"}, {"k": "arrowcards", "n": 157, "split": True}],
        [{"k": "partwhole", "whole": 315, "parts": [300, 10, 5]}, {"k": "pvchart", "digits": 315, "show": "hidden"}, {"k": "arrowcards", "n": 315, "split": True}],
        [{"k": "partwhole", "whole": 234, "parts": [200, 30, 4]}, {"k": "pvchart", "digits": 234, "show": "hidden"}, {"k": "arrowcards", "n": 234, "split": True}],
        [{"k": "partwhole", "whole": 673, "parts": [600, 70, 3]}, {"k": "pvchart", "digits": 673, "show": "hidden"}, {"k": "arrowcards", "n": 673, "split": True}],
        [{"k": "partwhole", "whole": 206, "parts": [200, 6]}, {"k": "pvchart", "digits": 206, "show": "hidden"}, {"k": "arrowcards", "n": 206, "split": True}],
        [{"k": "pvchart", "digits": 390, "show": "hidden"}, {"k": "arrowcards", "n": 390, "split": True}, {"k": "base10", "a": 390, "op": "show"}],
        [{"k": "partwhole", "whole": 538, "parts": [500, 30, 8]}, {"k": "pvchart", "digits": 538, "show": "hidden"}, {"k": "arrowcards", "n": 538, "split": True}],
        [{"k": "pvchart", "digits": 462, "show": "hidden"}, {"k": "arrowcards", "n": 462, "split": True}, {"k": "base10", "a": 462, "op": "show"}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 518, "parts": [500, 10, 8]}, {"k": "pvchart", "digits": 518, "show": "hidden"}, {"k": "arrowcards", "n": 518, "split": True}],
        [{"k": "pvchart", "digits": 390, "show": "hidden"}, {"k": "arrowcards", "n": 390, "split": True}, {"k": "base10", "a": 390, "op": "show"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 6], "answer": 13}),
        ({"k": "clock", "time": "3:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "labels": [25, 35, 40], "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}),
        ([{"k": "base10", "a": 46, "b": 20, "op": "-"}, {"k": "bundles", "tens": 4, "ones": 6}], {"k": "hundred", "shade": [26, 36, 46]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 24, "op": "show"}, {"k": "bundles", "tens": 2, "ones": 4}], {"k": "partwhole", "whole": 24, "parts": [20, 4]}),
        ([{"k": "base10", "a": 38, "op": "show"}, {"k": "bundles", "tens": 3, "ones": 8}], {"k": "pvchart", "digits": 38, "show": "hidden"}),
        ([{"k": "base10", "a": 125, "op": "show"}, {"k": "pvchart", "digits": 125}], {"k": "pvchart", "digits": 125, "show": "hidden"}),
    ],
    "ido": [
        ([{"k": "base10", "a": 343, "op": "show"}, {"k": "pvchart", "digits": 343}], {"k": "partwhole", "whole": 343, "parts": [300, 40, 3]}),
        ([{"k": "base10", "a": 257, "op": "show"}, {"k": "pvchart", "digits": 257}], {"k": "partwhole", "whole": 257, "parts": [200, 50, 7]}),
        ([{"k": "base10", "a": 406, "op": "show"}, {"k": "pvchart", "digits": 406}], {"k": "partwhole", "whole": 406, "parts": [400, 6]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 425, "op": "show"}, {"k": "pvchart", "digits": 425}], {"k": "partwhole", "whole": 425, "parts": [400, 20, "?"]}),
        ({"k": "pvchart", "digits": 261, "show": "hidden"}, {"k": "partwhole", "whole": 261, "parts": [200, 60, 1]}),
        ([{"k": "base10", "a": 462, "op": "show"}, {"k": "pvchart", "digits": 462}], {"k": "pvchart", "digits": 462, "show": "hidden"}),
        ([{"k": "base10", "a": 738, "op": "show"}, {"k": "pvchart", "digits": 738}], {"k": "partwhole", "whole": 738, "parts": [700, 30, 8]}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 157, "op": "show"}, {"k": "pvchart", "digits": 157}], {"k": "partwhole", "whole": 157, "parts": [100, "?", "?"]}),
        ({"k": "pvchart", "digits": 315, "show": "hidden"}, {"k": "partwhole", "whole": 315, "parts": [300, 10, 5]}),
        ([{"k": "base10", "a": 234, "op": "show"}, {"k": "pvchart", "digits": 234}], {"k": "partwhole", "whole": 234, "parts": [200, 30, 4]}),
        ([{"k": "base10", "a": 673, "op": "show"}, {"k": "pvchart", "digits": 673}], {"k": "partwhole", "whole": 673, "parts": [600, 70, 3]}),
        ([{"k": "base10", "a": 206, "op": "show"}, {"k": "pvchart", "digits": 206}], {"k": "partwhole", "whole": 206, "parts": [200, 6]}),
        ([{"k": "base10", "a": 390, "op": "show"}, {"k": "pvchart", "digits": 390}], {"k": "pvchart", "digits": 390, "show": "hidden"}),
        ([{"k": "base10", "a": 538, "op": "show"}, {"k": "pvchart", "digits": 538}], {"k": "partwhole", "whole": 538, "parts": [500, 30, 8]}),
        ([{"k": "base10", "a": 462, "op": "show"}, {"k": "pvchart", "digits": 462}], {"k": "pvchart", "digits": 462, "show": "hidden"}),
    ],
    "exit": [
        ([{"k": "base10", "a": 518, "op": "show"}, {"k": "pvchart", "digits": 518}], {"k": "partwhole", "whole": 518, "parts": [500, 10, 8]}),
        ([{"k": "base10", "a": 390, "op": "show"}, {"k": "pvchart", "digits": 390}], {"k": "pvchart", "digits": 390, "show": "hidden"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 6 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 7, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt="Show the card: 3 o'clock or half past 3?", choices=["3 o'clock", 'half past 3'], answer='half past 3', correct_when='Shows half past 3: half past 3', tool={'k': 'clock', 'time': '3:30'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['30 dirhams', '40 dirhams', '50 dirhams'], answer='40 dirhams', correct_when='Points to or taps 40 dirhams: 40 dirhams', tool={'k': 'coins', 'coins': [25, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 − 20 with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'numberline', 'from': 20, 'to': 50, 'step': 2, 'labels': [20, 26, 36, 46, 50], 'jumps': [[46, 36, '−10'], [36, 26, '−10']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 24, 'parts': [20, 4]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 30], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'pvchart', 'digits': 38, 'show': 'hidden'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[125, 152, 521], answer=125, correct_when='Points to or taps 125: 125', tool={'k': 'pvchart', 'digits': 125, 'show': 'hidden'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ hundreds, ___ tens and ___ ones.', correct_when='Says 3 hundreds, 4 tens and 3 ones (or holds up the number cards): 3 hundreds, 4 tens and 3 ones · 343 = 300 + 40 + 3', tool={'k': 'partwhole', 'whole': 343, 'parts': [300, 40, 3]}),
        dict(mode='say', prompt='Tell me your answer.', frame='257 = 200 + 50 + ___.', correct_when='Says it (or points while the adult says it): 200, 50, 7 · 257 = 200 + 50 + 7', tool={'k': 'partwhole', 'whole': 257, 'parts': [200, 50, 7]}),
        dict(mode='build', prompt='Use the part-whole model to break apart 406.', correct_when='Builds it: 406 = 400 + 6', tool={'k': 'partwhole', 'whole': 406, 'parts': [400, 6]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me your answer.', frame='20 is a part and ___ is a part.', correct_when='Says it (or points while the adult says it): 5 · 425 = 400 + 20 + 5', tool={'k': 'partwhole', 'whole': 425, 'parts': [400, 20, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[260, 261, 262], answer=261, correct_when='Shows 261 (number cards, arrow cards or base ten): 261 · 261 = 200 + 60 + 1', tool={'k': 'partwhole', 'whole': 261, 'parts': [200, 60, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'pvchart', 'digits': 462, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'partwhole', 'whole': 738, 'parts': [700, 30, 8]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 50 and 7', tool={'k': 'partwhole', 'whole': 157, 'parts': [100, '?', '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[314, 315, 316], answer=315, correct_when='Shows 315 (number cards, arrow cards or base ten): 315 · 300, 10 and 5', tool={'k': 'partwhole', 'whole': 315, 'parts': [300, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 200, 30 and 4', tool={'k': 'partwhole', 'whole': 234, 'parts': [200, 30, 4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'partwhole', 'whole': 673, 'parts': [600, 70, 3]}),
        dict(mode='build', prompt='Use the part-whole model to break apart 206.', correct_when='Builds it: 200 and 6', tool={'k': 'partwhole', 'whole': 206, 'parts': [200, 6]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '30 and ___.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 30 · 300', tool={'k': 'pvchart', 'digits': 390, 'show': 'hidden'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False · 538 = 500 + 30 + 8', tool={'k': 'partwhole', 'whole': 538, 'parts': [500, 30, 8]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 2 + 400 with your number cards.', choices=[461, 462, 463], answer=462, correct_when='Shows 462 (number cards, arrow cards or base ten): 705 · 462', tool={'k': 'pvchart', 'digits': 462, 'show': 'hidden'}),
    ],
    "exit": [
        dict(mode='build', prompt='Use the part-whole model to break apart 518.', correct_when='Builds it: 518 = 500 + 10 + 8', tool={'k': 'partwhole', 'whole': 518, 'parts': [500, 10, 8]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'pvchart', 'digits': 390, 'show': 'hidden'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import fill_teacher  # noqa: E402
_V = "Reteach the prerequisite: the value of each digit. Build the number with base 10 and say each part: hundreds, tens, ones."
_Z = "Reteach the prerequisite: 0 holds a place. Build the number: no rods means no tens part."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count in 100s with flats."), (None, "Reteach the prerequisite: the order of the places. Put digit cards on an H T O chart.")],
    "ido": [(None, _V), (None, _V), (None, _Z)],
    "wedo": [(None, _V), (None, "Reteach the prerequisite: read a place value chart. Count each column, then write each value."), (None, _V), (None, _V)],
    "youdo": [(None, _V), (None, "Reteach the prerequisite: read a place value chart. Count each column, then write each value."), (None, _V), (None, _V), (None, _Z), (None, _V),
              (None, "Reteach the prerequisite: the tens digit is worth tens. Build 538 and count the rods: 30."), (None, "Reteach the prerequisite: put parts back together. Build each part with base 10.")],
    "exit": [("“Read it yourself. Hundreds, tens, ones.”", _V), ("“Read it yourself. Which place is the 3 in?”", _V)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ part-whole problems
