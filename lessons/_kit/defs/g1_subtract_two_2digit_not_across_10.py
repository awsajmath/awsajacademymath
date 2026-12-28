"""G1 · Subtract two 2-digit numbers (not across a 10).
Sources: WRM Y2 Autumn Block 2 Step 17 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: only the whole is built in a
Tens / Ones chart, and the part taken away is crossed out (ones first, then tens)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._g1_add_sub import to_chart, place, ns, eq, fit
from defs._yb02 import calc
from defs.g1_mixed_addition_and_subtraction import bar

L = dict(
    id="G1_Subtract_two_2digit_not_across_10", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "numberline", "hundred"],
    grade="Grade 1",
    title="Subtract two 2-digit numbers (not across a 10)",
    ican="I can subtract a 2-digit number: ones from ones, tens from tens.",
    ccss="1.NBT.C.6, 2.NBT.B.5",
    wrm="WRM Year 2 · Autumn Block 2 · Step 17",
    warm_domains=["Data", "Money", "Time", "Shapes"],
    warm=[
        dict(low=dict(q=f'Class vote. How many ✗? {SBOX}<p class="big">✗ ✗ ✓ ✗ ✓ ✗ ✗ ✓</p>', a="5", slide="Class vote. How many ✗? ✗ ✗ ✓ ✗ ✓ ✗ ✗ ✓"),
             high=dict(q=f'Which has fewer votes, ✓ or ✗? {SBOX}<p class="big">✓ ✗ ✓ ✓ ✗ ✓ ✓ ✗</p>', a="✗ (3 ✗, 5 ✓)", slide="Which has fewer votes, ✓ or ✗? ✓ ✗ ✓ ✓ ✗ ✓ ✓ ✗")),
        dict(low=dict(q=f'Circle the 1 dh coin.{coins_svg([[5], [1], [10]], sep=50, grade="Grade 1")}', a="the 1 dh coin", slide="Circle the 1 dh coin."),
             high=dict(q=f'Which is more money?{choices(["10 dh", "12 dh"])}', a="12 dh", slide="Which is more money: 10 dh or 12 dh?")),
        dict(low=dict(q=f'Half past 2 comes between 2 o’clock and<p class="big">{SBOX} o’clock</p>', a="3 o’clock", slide="Half past 2 comes between 2 o’clock and ___ o’clock"),
             high=dict(q=f'Lunch is at half past 11. Play is 1 hour later. When is play?{choices(["half past 12", "12 o’clock"])}', a="half past 12", slide="Lunch is at half past 11. Play is 1 hour later. When is play? half past 12 or 12 o’clock?")),
        dict(low=dict(q=f'Circle the shape with <b>3</b> corners. <div class="vis">{svg.shapes_row()}</div>', a="the triangle (right)", slide="Circle the shape with 3 corners."),
             high=dict(q=f'An octagon has {SBOX} sides.', a="8", slide="An octagon has ___ sides.")),
    ],
    prereq=[
        dict(q='<p class="big">8 − 7 =</p>', calc=True, a="1", slide="8 − 7 = ___"),
        dict(q='<p class="big">48 − 7 =</p>', calc=True, a="41", slide="48 − 7 = ___"),
        dict(q='<p class="big">58 − 20 =</p>', calc=True, a="38", slide="58 − 20 = ___"),
    ],
    intro=dict(
        vocab=[("subtract", "take away"), ("tens", "rods worth 10"), ("ones", "single cubes")],
        svg=to_chart([(4, 5)], cross=[(1, 3)], s=14, cs=22),
        rule="Make only the first number. Take away the ones. Then take away the tens.",
        stem="___ ones − ___ ones = ___ ones. ___ tens − ___ tens = ___ tens.",
    ),
    ido=[
        dict(prompt="Use base 10. Work out 57 − 25.", svg=fit(to_chart([(5, 7)], cross=[(2, 5)], s=14, cs=22), 300),
             work=eq("7 − 5 = {B} ones") + eq("57 − 25 = {B}"), a="7 − 5 = 2 ones · 5 − 2 = 3 tens · 57 − 25 = 32",
             notes="DO: Build ONLY 57. SAY: 'Ones first. Take away 5 ones.' Cross out 5 cubes. '7 ones − 5 ones = 2 ones. The number is now 52.' 'Now take away 2 tens.' Cross out 2 rods. '5 tens − 2 tens = 3 tens. 32.' ASK: 'How much did we take away altogether?' (25)."),
        dict(prompt="Bilal made 45 and 13. What mistake has Bilal made?", svg=fit(to_chart([(4, 5), (1, 3)], sign="−"), 330),
             work=eq("Make only {S}.") + eq("45 − 13 = {B}"), a="Bilal made both numbers. Make only 45, then take away 13: 32",
             notes="SAY: 'Bilal made both numbers. For subtraction we make only the whole, 45. Then we take 13 away from it.' Rebuild 45, cross out 3 ones then 1 ten: 32."),
    ],
    wedo=[
        dict(prompt="Make 76. Cross out 43. What is left?", svg=fit(to_chart([(7, 6)], s=14, cs=22, write=True), 300),
             work=eq("76 − 43 = {B}"), a="3 ones · 3 tens · 76 − 43 = 33",
             notes="ASK: 'Which do we take away first?' (the ones). Partners: one crosses out, one says the stem. 'How many ones are left? How many tens?'"),
        dict(prompt="Work out the missing part.", svg=svg.part_whole(68, [47, None]), work=eq("68 − 47 = {B}"), a="68 − 47 = 21",
             notes="SAY: 'The whole is 68. One part is 47. To find the other part, subtract.' ASK: 'What number sentences could you write?' (47 + 21 = 68, 68 − 21 = 47)."),
        dict(prompt="Work out the missing part.", svg=bar(97, [None, 62], [35, 62]), work=eq("97 − 62 = {B}"), a="97 − 62 = 35",
             notes="ASK: 'Is the whole missing or a part?' (a part). 'So add or subtract?' Ones first: 7 − 2 = 5. Tens: 9 − 6 = 3. 35."),
        dict(prompt="Tamim has 47 stickers. Tamim gives Eman 16 stickers. How many does Tamim have now?", svg=fit(to_chart([(4, 7)], s=14, cs=22, write=True), 300),
             work=eq("47 − 16 = {B}"), a="47 − 16 = 31 stickers",
             notes="ASK: 'Does Tamim get more or fewer?' (fewer, Tamim gives some away). Make 47, cross out 6 ones then 1 ten: 31."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the subtraction shown.", svg=to_chart([(3, 8)], cross=[(1, 5)], s=14, cs=22), work=eq("{B} − {B} = {B}"), a="38 − 15 = 23"),
        dict(stars=1, prompt="Here is 45. Cross out 4 ones. Then 3 tens.", svg=to_chart([(4, 5)], s=14, cs=22, write=True), work=eq("45 − {B} = {B}"), a="45 − 34 = 11"),
        dict(stars=1, prompt="Subtract.", work=calc("48 − 11"), calc=True, a="37"),
        dict(stars=2, prompt="Find the whole.", svg=svg.part_whole(None, [43, 25], r=34, gap=36),
             work=eq("43 + 25 = {B}"), a="68"),
        dict(stars=2, prompt="Work out the missing part.", svg=bar(87, [53, None], [53, 34]), work=eq("87 − 53 = {B}"), a="87 − 53 = 34"),
        dict(stars=2, work_grid=True, prompt="Joud has 25 balloons. Tariq has 11 fewer than Joud. 1. Find how many Tariq has. 2. Find how many altogether.",
             work=eq("25 − 11 = {B}") + eq("25 + {B} = {B}"), a="Tariq has 14 · altogether 39"),
        dict(stars=3, wide=True, work_grid=True, prompt="What could the missing digits be?", work=eq("4{S} − 2{S} = 23"),
             a="Ones 3 apart: 43 − 20, 44 − 21, 45 − 22 … 49 − 26"),
        dict(stars=3, prompt="Find the difference between 59 and 33.", svg=bar(59, [33, None], [33, 26]), work=eq("59 − 33 = {B}"), a="59 − 33 = 26"),
    ],
    exit=[
        dict(prompt="Use base 10. Work out 47 − 12.", svg=to_chart([(4, 7)], s=14, cs=22, write=True),
             work=eq("47 − 12 = {B}"), a="5 ones · 3 tens · 47 − 12 = 35"),
        dict(wide=True, prompt="Find the missing part. Check by adding.", svg=svg.part_whole(54, [24, None]),
             work=eq("54 − 24 = {B}") + eq("24 + {B} = 54"), a="54 − 24 = 30 · 24 + 30 = 54"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 17), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 17 · Subtract two 2-digit numbers (not across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/11p1RVmjeMInhSar0Fw1XMh0fUwoercCl/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To subtract, build only the whole, take away the ones from the ones, then the tens from the tens: “___ ones − ___ ones = ___ ones; ___ tens − ___ tens = ___ tens.”</p>
<div class="dnm"><b>Do not miss:</b> make only the first number (the whole). Ones first. Say the value: 3 tens is 30.</div>
<h4>Key model</h4><p>Base 10 in a Tens / Ones chart; cross out what is taken away.</p>
<h4>Avoid</h4><p>Any example where the ones cannot be taken away. That needs an exchange (the next step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, money, subtract 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Subtract ones: 8 − 7 = 1.</li><li>Subtract ones from a 2-digit number: 48 − 7 = 41.</li><li>Subtract a multiple of 10: 58 − 20 = 38.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot subtract a multiple of 10 (58 − 20), stay here. Run the instructional assistant pre-teach first: build 58, remove 2 tens, say “5 tens − 2 tens = 3 tens.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>subtract</b> = take away</li><li><b>tens</b> = groups of ten</li><li><b>ones</b> = single cubes</li></ul>
<h4>Teacher words</h4><ul><li>“Subtract the ones first. How many ones?”</li><li>“Now subtract the tens. How many tens?”</li><li>“3 tens: what is that worth?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build only the whole in the chart.</li><li>Take away the ones: “___ ones − ___ ones = ___ ones.”</li><li>Take away the tens: “___ tens − ___ tens = ___ tens.”</li><li>Read what is left and write the number sentence.</li><li>Then missing parts, bar models and word problems.</li></ol>
<h4>Watch for</h4><ul><li><b>Builds both numbers (Bilal):</b> “Build only your whole, 45. Now take 13 away.”</li><li><b>Says 3, not 30:</b> “3 tens: how much is that worth?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A crosses out, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Starts with the tens:</b> “Ones first. How many ones are left?”</li><li><b>Adds instead of subtracts in a missing part:</b> “Is the whole missing or a part?”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers (25 − 12), then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a Tens / Ones chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build the whole, take away ones, take away tens. Leave the ★★★ missing digits until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>47 − 12: 5 ones, 3 tens, 35. Shows: subtracts ones then tens, no exchange.</li><li>Whole 54, part 24: 30, check 24 + 30 = 54. Shows: missing part by subtracting, checks by adding.</li></ul>
<h4>Show call</h4><p>Show 86 − 46 in base 10: “Which do we take away first? What are 4 tens worth?” (40: no ones left)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ ones − ___ ones = ___ ones. ___ tens − ___ tens = ___ tens.” “I start with the whole and take a part away.”</p><h4>Support</h4><p>Base 10 and a Tens / Ones chart on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Subtract ones.", say="“8 take away 7?”",
        ell="Frame: “8 take away 7 is ___.” Choral, then partners.",
        tier2="Use 8 cubes.",
        watch="Answering 15 (added). Response: “Point to the sign. Take away means fewer.”"),
    _gd(point="Subtract ones from a 2-digit number: only the ones change.", say="“48 − 7. Which column changes?”",
        ell="Point to the ones digit and say “ones”. Frame: “8 ones take away 7 ones is ___ one.”",
        tier2="Build 48 with base 10 and take away 7 cubes.",
        watch="Taking 7 from the tens (answer 8). Response: “7 is ones. Take 7 cubes, not rods.”"),
    _gd(point="Subtract a multiple of 10: only the tens change.", say="“58 − 20 is 58 take away 2 tens.”",
        ell="Frame: “To subtract 20, I take away ___ tens.”",
        tier2="Build 58 and remove 2 rods.",
        watch="Writing 56 (took 2 ones). Response: “20 is 2 tens. Take rods.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (build 58, remove 2 tens) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: subtract, tens, ones.", point="Build only the whole. Take away the ones, then the tens.",
                       ell="Pre-teach 3 words only: subtract, tens, ones. Act out “take away”: cross out cubes.",
                       student="“___ ones − ___ ones = ___ ones. ___ tens − ___ tens = ___ tens.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the whole in a Tens / Ones chart, then remove cubes and rods. Keep the chart visible.")
for p, g in zip(L["ido"], [
    _gd(point="Ones first, then tens, from one whole.", say="“Take away 5 ones. What number is it now? Now take away 2 tens.”", student="“7 ones − 5 ones = 2 ones. 5 tens − 2 tens = 3 tens. 32.”",
        ell="Act out “take away” by crossing out cubes; students say “take away” as you cross.",
        tier2="Remove real cubes and rods as you say each step.",
        watch="Starting with the tens. Response: “Ones first. It builds the habit for tomorrow.”"),
    _gd(point="Subtraction starts from the whole only.", say="“Do we need to make both numbers?”", student="“I start with the whole and take a part away.”",
        ell="Pre-teach “mistake” and “whole”. Frame: “Bilal's mistake is ___.”",
        tier2="Forced choice: “Build 45 only, or 45 and 13?” Then rebuild 45 and take 13 away.",
        watch="Building both numbers and counting everything (58).", reveals="Sees subtraction as taking a part from the whole."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Cross out the ones, then the tens.", say="“Which do we take away first?”",
        ell="Partner A crosses out, partner B says the stem.",
        tier2="Put real base 10 on the picture and remove 3 cubes, then 4 rods.",
        watch="Crossing out 4 ones and 3 tens (digits swapped). Response: “43 is 4 tens and 3 ones. Which is the ones digit?”"),
    _gd(point="Missing part: subtract the known part from the whole.", say="“The whole is 68. One part is 47. What is the other part?”",
        ell="Point and say “whole” and “part”. Frame: “The other part is ___.”",
        tier2="Build 68, take away 47.",
        watch="Adding 68 + 47. Response: “68 is the whole. A part is missing, so subtract.”"),
    _gd(point="Bar model: the whole on top, the parts below.", say="“Is the whole missing or a part?”",
        ell="Point and say: “whole”, “part”.",
        tier2="Cover the missing box with a sticky note; build 97 and take 62 away.",
        watch="Adding 97 + 62. Response: “97 is the whole. What is missing?”"),
    _gd(point="Giving away means subtract.", say="“Does Tamim have more or fewer now?”", student="“47 − 16 = 31. Tamim has 31 stickers.”",
        ell="Act out “gives” by handing stickers to a partner. Frame: “Tamim has ___ stickers now.”",
        tier2="Make 47 and cross out 6 ones, then 1 ten.",
        watch="Adding because two numbers are given (63). Response: “Tamim gives some away. More or fewer?”",
        stuck="Act it out with real objects."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the subtraction from the crossed-out base 10.",
        steps="1. Count all the base 10: the whole, 38. 2. Count what is crossed out: 15. 3. Count what is left: 23.",
        tell="“The whole includes the crossed-out ones too.”",
        ell="Frame: “___ take away ___ equals ___.”",
        tier2="Build 38 with real base 10 and remove the crossed-out pieces.",
        watch="Writing the crossed-out part as the answer. Response: “What is left after we take them away?”"),
    _gd(point="Cross out ones then tens; find what was taken away (34).",
        steps="1. Cross out 4 ones. 2. Cross out 3 tens. 3. 3 tens 4 ones is 34 taken away. Count what is left: 11.",
        tell="“Look out: you write what you took away, then what is left.”",
        ell="Frame: “I took away ___. There are ___ left.”",
        tier2="Use real base 10 on the picture.",
        watch="Writing 45 − 43 (digits swapped). Response: “3 tens and 4 ones is 34.”"),
    _gd(point="Subtract with numbers only: 8 ones take away 1 one, then 4 tens take away 1 ten.",
        steps="1. Ones: 8 − 1 = 7. 2. Tens: 4 − 1 = 3. 3. Write 37.",
        tell="“Write the ones under the ones on the grid.”",
        ell="Frame: “8 ones − 1 one = 7 ones.”",
        tier2="Build 48 with base 10 and take away 11.",
        watch="Writing 59 (adding). Response: “Read the sign: take away.”"),
    _gd(point="★★ The whole is missing, so we add the parts.",
        steps="1. The whole is missing. 2. Add the parts: 43 + 25. 3. Ones first, then tens: 68.",
        tell="“Is the whole missing or a part?”",
        ell="Forced choice: “whole or part missing?” Frame: “The ___ is missing, so I ___.”",
        tier2="Build 43 and 25 with base 10 and push them together.",
        watch="Subtracting to find the whole. Response: “Is the whole missing? Then add the parts.”",
        reveals="Knows when to add and when to subtract."),
    _gd(point="★★ Bar model missing part.",
        steps="1. 87 is the whole, 53 is a part. 2. A part is missing, so subtract. 3. 7 − 3 = 4 ones, 8 − 5 = 3 tens: 34.",
        tell="“The top bar is the whole. Find the missing part.”",
        ell="Point and say “whole” and “part”. Frame: “The missing part is ___.”",
        tier2="Build only 87 and take 53 away.",
        watch="Adding 87 + 53. Response: “87 is the whole. A part is missing, so subtract.”"),
    _gd(point="★★ “Fewer than” means subtract, then add for altogether.",
        steps="1. Tariq has 11 fewer than Joud: 25 − 11 = 14. 2. Altogether is Joud and Tariq: 25 + 14 = 39.",
        tell="“Two questions. Find Tariq first, then altogether.”",
        ell="Pre-teach “fewer” (hand moves down) and “altogether” (push together).",
        tier2="Cover the altogether line until Tariq is done; use base 10 for each step.",
        watch="Answering 14 for altogether. Response: “14 is Tariq. Now add Joud too.”"),
    _gd(point="★★★ The ones must be 3 apart; the tens 4 − 2 = 2.",
        steps="1. Tens: 4 − 2 = 2. Done. 2. Ones must make 3. 3. Pick a top ones digit 3 more than the bottom one.",
        tell="“The tens are done for you. Think about the ones only.”",
        ell="Frame: “The ones could be ___ and ___ because ___ − ___ = 3.”",
        tier2="Give cubes: make a ones digit, take some away to leave 3.",
        watch="Choosing ones that add to 3. Response: “It is a subtraction. Take away to leave 3.”",
        reveals="Reasons about each place. Skip if overloaded."),
    _gd(point="★★★ Difference: subtract.", say="“How much more is 59 than 33?”",
        steps="1. Difference: subtract 59 − 33. 2. 9 − 3 = 6 ones. 3. 5 − 3 = 2 tens: 26.",
        tell="“Find the difference: take the smaller from the bigger.”",
        ell="Pre-teach “difference” as “how far apart”. Frame: “The difference is ___.”",
        tier2="Count on from 33 to 59 in ones, then tens.",
        watch="Adding 59 + 33. Response: “Difference means how far apart. Subtract.”",
        reveals="Links difference to subtraction. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Subtract ones then tens, no exchange.",
        ell="Frame: “7 ones − 2 ones = ___ ones. 4 tens − 1 ten = ___ tens.”",
        tier2="Base 10 on the table; build only 47.",
        watch="Building both numbers, or writing 53. Response: “Build only 47. Take 12 away.”",
        reveals="7 − 2 = 5 ones, 4 − 1 = 3 tens, 35."),
    _gd(point="Missing part = subtract; check by adding.",
        ell="Pre-teach “check”. Frame: “24 + ___ = 54, so I am right.”",
        tier2="Build 54 and take 24 away; then put 24 back to check.",
        watch="Writing 3 for 30. Response: “3 tens and 0 ones. Write the 0.”",
        reveals="54 − 24 = 30 and 24 + 30 = 54. Students who add 54 + 24 need the part-whole routine again."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb02): spaced warm-up, student lines, tools, the WHY in the notes ----------
from defs._yb02 import upall, W, picks as _picks
L["student_intro"] = "In this lesson we will subtract two 2-digit numbers. We take away the ones, then the tens."
L["warm4"] = [
    W(calc("9 + 6"), "15", "9 + 6 = ___", "Add", "fluency", calc=True),
    W(f'Circle the number <b>after</b> 69.{_picks(68, 70, 79)}', "70", "Circle the number after 69: 68, 70, 79.", "Place value", "last month"),
    W(f'How much money?{coins_svg([10, 10, 5], grade="Grade 1")}<p class="frame">{BOX} dirhams</p>', "25 dirhams", "10 dh + 10 dh + 5 dh = ___ dirhams", "Money", "last term"),
    W(calc("60 − 20"), "40", "60 − 20 = ___", "Subtract", "last week", calc=True),
]
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
BAR = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [p, "?"]}
upall(L, {
    "prereq": [
        dict(intro="In this problem we take 7 from 8.", tools=[{"k": "counters", "n": 8}], steps=["Start at 8.", "Take away 7.", "1 is left."]),
        dict(intro="In this problem we take 7 ones from 48.", tools=[PV(48)], steps=["Only the ones change.", "8 − 7 = 1.", "Write 41."]),
        dict(intro="In this problem we take 2 tens from 58.", tools=[PV(58)], steps=["Only the tens change.", "5 tens − 2 tens = 3 tens.", "Write 38."]),
    ],
    "ido": [
        dict(intro="In this problem we work out 57 − 25.", tools=[PV(57), {"k": "bundles", "tens": 5, "ones": 7}],
             steps=["Build 57 only.", "Cross out 5 ones: 2 ones left.", "Cross out 2 tens: 3 tens left.", "Write 32."],
             say="“We build only 57, because 25 is the part we take away from it.”"),
        dict(intro="In this problem we find Bilal's mistake.", tools=[PV(45)],
             steps=["Bilal built 45 and 13.", "We build only 45.", "Take away 13 from it.", "Write 32."]),
    ],
    "wedo": [
        dict(intro="In this problem we take 43 from 76.", tools=[PV(76)], steps=["Make 76.", "Cross out 3 ones.", "Cross out 4 tens.", "Write 33."]),
        dict(intro="In this problem we find a missing part.", tools=[{"k": "partwhole", "whole": 68, "parts": [47, "?"]}], steps=["68 is the whole.", "47 is a part.", "68 − 47 = 21."]),
        dict(intro="In this problem we find a missing part in a bar.", tools=[BAR(97, 62)], steps=["97 is the whole.", "62 is a part.", "97 − 62 = 35."]),
        dict(intro="In this problem Tamim gives away stickers.", tools=[PV(47)], steps=["Tamim has 47.", "Gives away 16: subtract.", "47 − 16 = 31."]),
    ],
    "youdo": [
        dict(intro="In this problem we read a subtraction from a picture.", tools=[PV(38)]),
        dict(intro="In this problem we cross out ones, then tens.", tools=[PV(45)]),
        dict(intro="In this problem we work out 48 − 11.", tools=[PV(48)]),
        dict(intro="In this problem we find a whole.", tools=[{"k": "partwhole", "whole": "?", "parts": [43, 25]}]),
        dict(intro="In this problem we find a missing part.", tools=[BAR(87, 53)]),
        dict(intro="In this problem we subtract, then add.", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Joud", "value": 25}, {"label": "Tariq", "value": 14}], "diff": 11}]),
        dict(intro="In this problem we find missing digits.", tools=[PV(23)]),
        dict(intro="In this problem we find a difference.", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "59", "value": 59}, {"label": "33", "value": 33}], "diff": "?"}]),
    ],
    "exit": [
        dict(intro="In this problem we work out 47 − 12.", steps=["7 − 2 = 5 ones.", "4 − 1 = 3 tens.", "Write 35."]),
        dict(intro="In this problem we find a missing part and check.", steps=["54 − 24 = 30.", "Check: 24 + 30 = 54."]),
    ],
})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def _sub(a, b, extra=None, say=None):
    """support for a - b with no exchange: base 10 (build only a), then a tens-and-ones sketch."""
    t, o, bt, bo = a // 10, a % 10, b // 10, b % 10
    return _s([f"Build only {a}: {t} rods and {o} cubes.", f"Take away {bo} cubes: {o - bo} ones left.", f"Take away {bt} rods: {t - bt} tens left.", f"Read what is left: {a - b}."],
              [f"Sketch {a}: {t} sticks and {o} dots.", f"Cross out {bo} dots, then {bt} sticks.", f"Count what is not crossed out: {a - b}."],
              say or f"“{o} ones − {bo} ones = {o - bo} ones. {t} tens − {bt} tens = {t - bt} tens. We only take away from the whole.”",
              [{"k": "bundles", "tens": t, "ones": o}, PV(a), {"k": "column", "op": "-", "a": a, "b": b}] + (extra or []), )


_add("prereq", [
    _s(["Put out 8 cubes.", "Take away 7.", "Count what is left: 1."], ["Draw 8 dots.", "Cross out 7.", "1 dot is left."], "“8 take away 7 is 1. Take away makes fewer.”", [{"k": "counters", "n": 8}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 1, "−7"]]}]),
    _s(["Build 48: 4 rods, 8 cubes.", "Take away 7 cubes.", "4 rods and 1 cube: 41."], ["Sketch 4 sticks and 8 dots.", "Cross out 7 dots."], "“7 is ones, so only the ones change. The 4 tens stay.”", [{"k": "bundles", "tens": 4, "ones": 8}, PV(48)]),
    _s(["Build 58: 5 rods, 8 cubes.", "Take away 2 rods.", "3 rods and 8 cubes: 38."], ["Draw a number line 30 to 60.", "Jump back 10, then 10 again."], "“20 is 2 tens, so only the tens change.”", [{"k": "bundles", "tens": 5, "ones": 8}, {"k": "numberline", "from": 30, "to": 60, "step": 10, "jumps": [[58, 48, "−10"], [48, 38, "−10"]]}]),
])
_add("ido", [_sub(57, 25), _sub(45, 13, say="“Build only 45, the whole. 13 is the part we take away from it, so we do not build it.”")])
_add("wedo", [_sub(76, 43), _sub(68, 47, [{"k": "partwhole", "whole": 68, "parts": [47, "?"]}], "“The whole is 68. Take away the part 47. What is left is the other part.”"),
              _sub(97, 62, [BAR(97, 62)], "“97 is the whole bar. Take 62 away: the rest of the bar is the missing part.”"),
              _sub(47, 16, None, "“Tamim gives 16 away, so Tamim has fewer. Take 16 from 47.”")])
_add("youdo", [
    _sub(38, 15, None, "“All the base 10 is the whole: 38. The crossed out part is 15. What is left is 23.”"),
    _sub(45, 34, None, "“We took away 3 tens and 4 ones: that is 34. 11 is left.”"),
    _sub(48, 11),
    _s(["Build 43: 4 rods, 3 cubes.", "Build 25: 2 rods, 5 cubes.", "Push them together: 6 rods, 8 cubes.", "Read the whole: 68."], ["Draw a part-whole model.", "Sketch 43 and 25 as sticks and dots.", "Count the sticks, then the dots: 68."],
       "“The whole is missing, so we put the parts together.”", [{"k": "partwhole", "whole": "?", "parts": [43, 25]}, {"k": "bundles", "tens": 6, "ones": 8}, {"k": "column", "op": "+", "a": 43, "b": 25}]),
    _sub(87, 53, [BAR(87, 53)], "“87 is the whole. 53 is a part. Take 53 away to find the other part.”"),
    _s(["Build Joud's 25 with base 10.", "Take away 11: Tariq has 14.", "Build Tariq's 14 next to Joud's 25.", "Push them together: 39."], ["Draw 2 bars: Joud 25, Tariq shorter by 11.", "Write 14 on Tariq's bar.", "Add the 2 bars: 25 + 14 = 39."],
       "“Fewer than: Tariq's bar is shorter. Altogether: we put both bars together.”", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Joud", "value": 25}, {"label": "Tariq", "value": 14}], "diff": 11}, {"k": "bundles", "tens": 2, "ones": 5}]),
    _s(["Build 4 tens and some cubes, for example 45.", "Take away 2 tens and 2 cubes: 23 is left.", "Try other ones: 46 − 23 = 23."], ["Draw the ones as dots: top ones and bottom ones.", "The top ones are always 3 more."],
       "“The tens are done: 4 − 2 = 2. The ones must leave 3.”", [PV(45), {"k": "bundles", "tens": 4, "ones": 5}, {"k": "column", "op": "-", "a": 45, "b": 22}]),
    _sub(59, 33, [{"k": "barmodel", "mode": "compare", "bars": [{"label": "59", "value": 59}, {"label": "33", "value": 33}], "diff": "?"}], "“The difference is how far apart. Take 33 from 59: 26 is the gap.”"),
])
_add("exit", [_sub(47, 12), _sub(54, 24, [{"k": "partwhole", "whole": 54, "parts": [24, "?"]}], "“4 ones − 4 ones = 0 ones. 5 tens − 2 tens = 3 tens. 30. Then 24 + 30 = 54 checks it.”")])

# exits had no tools
for p, t in zip(L["exit"], [[PV(47), {"k": "bundles", "tens": 4, "ones": 7}], [{"k": "partwhole", "whole": 54, "parts": [24, "?"]}, PV(54)]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we add 9 and 6.", steps=["9 needs 1 to make 10.", "6 is 1 and 5.", "10 + 5 = 15."], point="Make 10 first: 9 + 1 = 10, then 5 more is 15.",
          ell="Frame: “9 and 6 make ___.”", tier2="2 ten frames with counters.", watch="Writing 14. Response: “Fill the ten first. How many are left?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}],
          support=_s(["Put 9 counters on a ten frame.", "Add 6: 1 fills the frame, 5 go on the next.", "10 and 5: 15."], ["Draw a number line 8 to 16.", "Jump +1 to 10, then +5."], "“9 and 1 make 10. 10 and 5 make 15.”",
                     [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 8, "to": 16, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd26(intro="In this box we find the number after 69.", steps=["Find 69 on the 100 square.", "Move 1 on.", "Circle 70."], point="1 more than 69: 9 ones and 1 more make a new ten, so 70.",
          ell="Frame: “After 69 comes ___.”", tier2="Count aloud from 66.", watch="Circling 68 (before). Response: “After means 1 more.”",
          tools=[{"k": "hundred", "shade": [69], "window": [61, 80]}],
          support=_s(["Build 69: 6 rods, 9 cubes.", "Add 1 cube: 10 cubes.", "Swap the 10 cubes for a rod: 7 rods, 70."], ["Draw a number track 67 to 71.", "Point to 69, step 1 on."], "“9 ones and 1 more make a ten. So after 69 is 70.”",
                     [{"k": "bundles", "tens": 6, "ones": 9}, {"k": "numbertrack", "from": 66, "to": 72, "marker": 69}])),
    _gd26(intro="In this box we count money.", steps=["Count the 10 dh coins: 10, 20.", "Add the 5 dh coin: 25.", "Write 25."], point="Count the biggest coins first, then count on.",
          ell="Frame: “There are ___ dirhams.”", tier2="Real or play coins to touch.", watch="Writing 3 (counted coins). Response: “Count the value on each coin.”",
          tools=[{"k": "coins", "coins": [10, 10, 5], "price": "25 dh"}],
          support=_s(["Put out 10 dh, 10 dh and 5 dh coins.", "Touch each coin and count on: 10, 20, 25."], ["Draw a number line 0 to 25.", "Jump 10, 10, then 5."], "“We count what each coin is worth, not how many coins.”",
                     [{"k": "coins", "coins": [10, 10, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"]]}])),
    _gd26(intro="In this box we take 20 from 60.", steps=["60 is 6 tens. 20 is 2 tens.", "6 tens − 2 tens = 4 tens.", "Write 40."], point="We take away tens like ones: 6 tens − 2 tens = 4 tens, and 4 tens is 40.",
          ell="Frame: “6 tens − 2 tens = ___ tens.”", tier2="Base 10: take 2 rods.", watch="Writing 4. Response: “4 tens. What is that worth?”",
          tools=[PV(60), {"k": "bundles", "tens": 6, "ones": 0}],
          support=_s(["Build 60: 6 rods.", "Take away 2 rods.", "4 rods: 40."], ["Draw a number line 0 to 60 in tens.", "Jump back 10, then 10 again."], "“6 tens take away 2 tens is 4 tens: 40.”",
                     [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[60, 50, "−10"], [50, 40, "−10"]]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Subtracting two 2-digit numbers is Grade 2 (2.NBT.B.5); Grade 1 subtracts multiples of 10 only (1.NBT.C.6)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[68, 70, 79], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'hundred', 'shade': [69], 'window': [61, 80]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5], 'price': '25 dh'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 20 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 60}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 − 7 on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'counters', 'n': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 − 7 with your number cards.', choices=[40, 41, 42], answer=41, correct_when='Shows 41 (the number cards): 41', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 48}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 58 − 20 with your number cards.', choices=[37, 38, 39], answer=38, correct_when='Shows 38 (the number cards): 38', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 58}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='7 − 5 = ___ ones, 57 − 25 = ___', correct_when='Says 7 − 5 = 2 ones · 5 − 2 = 3 tens · 57 − 25 = 32 (or holds up the cards): 7 − 5 = 2 ones · 5 − 2 = 3 tens ...', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 57}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Make only ___., 45 − 13 = ___', correct_when='Says 45, 13 and 32 (or holds up the cards): Bilal made both numbers. Make only 45, then take away 13: 32', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 45}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='76 − 43 = ___', correct_when='Says 3, 3, 76, 43 and 33 (or holds up the cards): 3 ones · 3 tens · 76 − 43 = 33', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 76}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 68 − 47 with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 after the steps: 68 − 47 = 21', tool={'k': 'partwhole', 'whole': 68, 'parts': [47, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 97 − 62 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 after the steps: 97 − 62 = 35', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 97, 'parts': [62, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 47 − 16 with your number cards.', choices=[30, 31, 32], answer=31, correct_when='Shows 31 after the steps: 47 − 16 = 31 stickers', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 47}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [37, 38, 39], 'answer': 38, 'card': 'number'}, {'prompt': '38 − ___ = ...', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '38 − 15 = ___.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}], correct_when='Says 38, 15 and 23 (or holds up the cards): 38 − 15 = 23', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 38}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '45 − ___ = ...', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}, {'prompt': '45 − 34 = ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 45, 34 and 11 (or holds up the cards): 45 − 34 = 11', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 45}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 37', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 48}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 + 25 with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 (the number cards): 68', tool={'k': 'partwhole', 'whole': '?', 'parts': [43, 25]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 87 − 53 with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 after the steps: 87 − 53 = 34', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 87, 'parts': [53, '?']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='25 − 11 = ___, 25 + ___ = ___', correct_when='Says 14 and 39 (or holds up the cards): Tariq has 14 · altogether 39', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Joud', 'value': 25}, {'label': 'Tariq', 'value': 14}], 'diff': 11}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='4 ___ − 2 ___ = 23', correct_when='Says Ones 3 apart: 43 − 20, 44 − 21, 45 − 22 … 49 − 26 (or holds up the cards): Ones 3 apart: 43 − 20, 44 − ...', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 23}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 59 − 33 with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 after the steps: 59 − 33 = 26', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '59', 'value': 59}, {'label': '33', 'value': 33}], 'diff': '?'}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='47 − 12 = ___', correct_when='Says 5, 3, 47, 12 and 35 (or holds up the cards): 5 ones · 3 tens · 47 − 12 = 35', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 47}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '54 − 24 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '24 + ___ = 54.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 54 − 24 = 30 · 24 + 30 = 54 (or holds up the cards): 54 − 24 = 30 · 24 + 30 = 54', tool={'k': 'partwhole', 'whole': 54, 'parts': [24, '?']}),
    ],
})
