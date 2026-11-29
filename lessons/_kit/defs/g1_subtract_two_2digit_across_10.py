"""G1 · Subtract two 2-digit numbers (across a 10).
Sources: WRM Y2 Autumn Block 2 Step 18 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 in a Tens / Ones chart;
after an exchange the ten that was swapped shows as a dashed, crossed-out rod and its 10 ones join the ones."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._g1_add_sub import to_chart, draw_box, place, ns, eq, fit, yn_line
from defs._yb02 import calc
from defs.g1_mixed_addition_and_subtraction import bar

L = dict(
    id="G1_Subtract_two_2digit_across_10", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "numberline", "tenframe"],
    grade="Grade 1",
    title="Subtract two 2-digit numbers (across a 10)",
    ican="I can subtract a 2-digit number and exchange 1 ten for 10 ones.",
    ccss="1.NBT.C.6, 2.NBT.B.5",
    wrm="WRM Year 2 · Autumn Block 2 · Step 18",
    warm_domains=["Time", "Money", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'1 hour after 2 o’clock is<p class="big">{SBOX} o’clock</p>', a="3 o’clock", slide="1 hour after 2 o’clock is ___ o’clock"),
             high=dict(q=f'Tomorrow is <b>Sunday</b>. What day was yesterday?{choices(["Friday", "Monday"])}', a="Friday", slide="Tomorrow is Sunday. What day was yesterday? Friday or Monday?")),
        dict(low=dict(q=f'Circle the coin worth more.{coins_svg([[5], [1]], sep=60, grade="Grade 1")}', a="the 5 dh coin", slide="Circle the coin worth more: 5 dh or 1 dh."),
             high=dict(q=f'How much money?{coins_svg([10, 5], grade="Grade 1")}<p class="big">{SBOX} dirhams</p>', a="15", slide="10 dh + 5 dh = ___ dirhams")),
        dict(low=dict(q=f'Which is <b>shorter</b>?{choices(["a spoon", "a broom"])}', a="a spoon", slide="Which is shorter: a spoon or a broom?"),
             high=dict(q=f'Order the lengths, shortest first: 9 cubes, 4 cubes, 7 cubes<p class="big">{SBOX}, {SBOX}, {SBOX}</p>', a="4, 7, 9 cubes", slide="Order the lengths, shortest first: 9 cubes, 4 cubes, 7 cubes")),
        dict(low=dict(q=f'Which has more corners?{choices(["a triangle", "a hexagon"])}', a="a hexagon", slide="Which has more corners: a triangle or a hexagon?"),
             high=dict(q=f'A square and a triangle have {SBOX} corners altogether.', a="7", slide="A square and a triangle have ___ corners altogether.")),
    ],
    prereq=[
        dict(q=f'Circle the answer.<p class="big">13 − 3</p>{choices([10, 13, 16])}', a="10", slide="13 − 3: circle 10, 13 or 16."),
        dict(q=f'<div class="vis">{svg.rod(10, 12)}</div><p class="frame">1 ten = {SBOX} ones</p>', a="10", slide="1 ten = ___ ones"),
        dict(q=f'Circle the answer.<p class="big">15 − 6</p>{choices([9, 11, 21])}', a="9", slide="15 − 6: circle 9, 11 or 21."),
    ],
    intro=dict(
        vocab=[("exchange", "swap 1 ten for 10 ones"), ("not enough", "too few to take away"), ("ones", "single cubes")],
        svg=to_chart([(2, 14)], cross=[(0, 5)], ghost={0: 1}, s=13, cs=21),
        rule="Look at the ones. Not enough ones? Exchange 1 ten for 10 ones. Then take away.",
        stem="There are not enough ones, so I exchange 1 ten for 10 ones.",
    ),
    ido=[
        dict(prompt="Work out 34 − 5. There are only 4 ones.", svg=svg.stack(to_chart([(3, 4)], s=14, cs=22), to_chart([(2, 14)], cross=[(0, 5)], ghost={0: 1}, s=14, cs=22), gap=16),
             work=eq("34 = 2 tens and {S} ones") + eq("34 − 5 = {B}"), a="34 = 2 tens and 14 ones · 34 − 5 = 29",
             notes="SAY: 'Ron wants to take away 5 ones. There are only 4 ones. Not enough!' DO: Take 1 rod, swap it for 10 cubes. 'Now there are 2 tens and 14 ones. It is still 34.' Cross out 5 ones: '14 − 5 = 9 ones. 2 tens and 9 ones is 29.'"),
        dict(prompt="Use base 10. Work out 43 − 16.", svg=to_chart([(3, 13)], cross=[(1, 6)], ghost={0: 1}, s=14, cs=22),
             work=eq("13 − 6 = {B} ones") + eq("43 − 16 = {B}"), a="7 ones · 43 − 16 = 27",
             notes="THINK ALOUD: 'Can I take 6 ones from 3 ones? No. Exchange 1 ten for 10 ones: 3 tens and 13 ones.' Cross out 6 ones: 7 left. 'Now 3 tens − 1 ten = 2 tens. 27.' ASK: 'How many tens did we start with? Why are there only 3 now?'"),
    ],
    wedo=[
        dict(prompt="Will it need an exchange? Look at the ones.", work=yn_line("56 − 32") + yn_line("56 − 38"),
             a="No · Yes (6 − 8)",
             notes="SAY: 'Look at the ones. Is the top ones digit big enough to take away?' 6 − 2: yes, no exchange. 6 − 8: not enough, exchange. Thumbs up or down, then 'How do you know?'"),
        dict(prompt="Use base 10. Work out 62 − 37.", svg=to_chart([(6, 2)], s=14, cs=22, write=True),
             work=eq("62 = 5 tens {S} ones") + eq("62 − 37 = {B}"), a="5 tens 12 ones · 25",
             notes="ASK: 'Are there enough ones to take away 7?' (no). Partners: one exchanges a rod for 10 ones on the picture, one says the stem. Then 12 − 7 = 5, 5 − 3 = 2 tens: 25."),
        dict(prompt="Work out 80 − 46. There are no ones!", svg=to_chart([(8, 0)], s=14, cs=22, write=True), work=eq("80 − 46 = {B}"),
             a="Exchange: 7 tens 10 ones · 10 − 6 = 4 · 7 − 4 = 3 tens · 34",
             notes="SAY: '0 ones. Not enough to take away 6. Exchange 1 ten: 7 tens and 10 ones.' 10 − 6 = 4 ones, 7 − 4 = 3 tens: 34. ASK: 'Could you count back on a number line instead?' (80, 40, 34)."),
        dict(prompt="Tommy has 56 counters. 29 are blue. The rest are orange. How many are orange?", svg=bar(56, [29, None], [29, 27]), work=eq("56 − 29 = {B}"),
             a="56 − 29 = 27 orange",
             notes="ASK: 'Is the whole missing or a part?' (a part, so subtract). 'Do we need an exchange?' (6 − 9: yes). 16 − 9 = 7, 4 − 2 = 2 tens: 27."),
    ],
    youdo=[
        dict(stars=1, prompt="What numbers are shown? What do you notice?", svg=svg.stack(to_chart([(3, 1)], s=13, cs=20), to_chart([(2, 11)], ghost={0: 1}, s=13, cs=20), gap=14),
             work=eq("{B} and {B}"), a="31 and 31: the same number. 1 ten was exchanged for 10 ones."),
        dict(stars=1, prompt="Exchange 1 ten for 10 ones. Draw it. Work out 52 − 27.", svg=svg.stack(to_chart([(5, 2)], s=13, cs=20), draw_box(254, 120), gap=12).replace("<svg ", '<svg data-write="1" ', 1),
             work=eq("52 − 27 = {B}"), a="25 (4 tens and 12 ones, take away 2 tens 7 ones)"),
        dict(stars=1, prompt="", work=calc("33 − 17"), calc=True, a="16"),
        dict(stars=2, prompt="Work out the missing part.", svg=bar(64, [18, None], [18, 46]), work=eq("64 − 18 = {B}"), a="46"),
        dict(stars=2, prompt="Work out the missing part.", svg=svg.part_whole(53, [46, None], r=38, gap=40), work=eq("53 − 46 = {B}"), a="7"),
        dict(stars=2, work_grid=True, prompt="Mo has 33 bricks. Kim has 19 bricks. 1. Find how many altogether. 2. Find how many more Mo has.",
             work=eq("33 + 19 = {B}") + eq("33 − 19 = {B}"), a="52 altogether · Mo has 14 more"),
        dict(stars=3, prompt="Find the difference between 94 and 37.", svg=bar(94, [37, None], [37, 57]), work=eq("94 − 37 = {B}"), a="57"),
        dict(stars=3, prompt="74 − 28 = 46. Write 3 more facts. Do not work them out!", work=eq("{B} + {B} = {B}") + eq("{B} + {B} = {B}") + eq("{B} − {B} = {B}"),
             a="28 + 46 = 74 · 46 + 28 = 74 · 74 − 46 = 28"),
    ],
    exit=[
        dict(prompt="Use base 10. Work out 43 − 25. Do you need to exchange?", svg=to_chart([(4, 3)], s=14, cs=22, write=True),
             work=yes_no() + eq("43 − 25 = {B}"), a="Yes (3 − 5) · 43 − 25 = 18"),
        dict(wide=True, prompt="Tiny says 65 − 29 = 44. Tiny did 9 − 5 in the ones. What mistake has Tiny made?",
             work=eq("65 − 29 = {B}"), a="Tiny did 9 − 5, not 5 − 9. Exchange: 15 − 9 = 6, 5 − 2 = 3 tens. 65 − 29 = 36"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 18), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 18 · Subtract two 2-digit numbers (across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/1H-WcvR9OwWaIiv4FQMwozYR4_HU_NkxD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When there are not enough ones to take away, exchange 1 ten for 10 ones, then subtract the ones and the tens: “There are not enough ones, so I exchange 1 ten for 10 ones.”</p>
<div class="dnm"><b>Do not miss:</b> the exchange is the whole lesson. After it, there is one ten fewer. Always take the second ones digit from the first (3 − 5, not 5 − 3).</div>
<h4>Key model</h4><p>Base 10 in a Tens / Ones chart: swap a rod for 10 cubes, then cross out.</p>
<h4>Avoid</h4><p>Subtracting the smaller ones digit from the larger to avoid the exchange.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), place value, money, 10 less.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>13 − 3 = 10.</li><li>1 ten = 10 ones.</li><li>15 − 6 = 9 (subtract across 10).</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say 1 ten = 10 ones, stay here. Physically swap one rod for ten cubes and count. The exchange is the whole lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap a ten for ten ones</li><li><b>not enough</b> = too few</li><li><b>ones, tens</b> = the columns</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the ones. Are there enough to take away?”</li><li>“Not enough: exchange 1 ten for 10 ones.”</li><li>“How many tens are left now?”</li></ul>
<h4>Routine</h4><p>Check the ones, exchange, take away the ones, take away the tens, say it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build the whole.</li><li>Look at the ones: enough or not?</li><li>Not enough: swap 1 rod for 10 cubes.</li><li>Take away the ones, then the tens.</li><li>Read the answer and write the number sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>5 − 3 instead of 3 − 5 (Tiny):</b> “Can we do 3 ones − 5 ones? No. Exchange first.”</li><li><b>Keeps 4 tens after the exchange:</b> “Now there is one ten fewer.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A decides “enough or not?”, partner B makes the exchange; swap.</p>
<h4>Watch for</h4><ul><li><b>Forgets to exchange:</b> “Check the ones first.”</li><li><b>Miscounts the new ones:</b> count all the ones on the chart before taking away.</li></ul>
<h4>If stuck</h4><p>Go back to taking ones only (34 − 5), then a 2-digit number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a Tens / Ones chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: spot the exchange, exchange, take away. Leave the ★★★ difference and fact family problems until the exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>43 − 25: yes, exchange; 18. Shows: recognizes and does the exchange.</li><li>Tiny's 65 − 29 = 44: did 9 − 5, not 5 − 9; the answer is 36. Shows: spots the flipped-ones error.</li></ul>
<h4>Show call</h4><p>Show 41 − 6 in base 10: “Are there enough ones? What do we do? One ten becomes…?” (10 ones: 3 tens and 11 ones, 35)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are not enough ones, so I exchange 1 ten for 10 ones.”</p><h4>Support</h4><p>Base 10 and a Tens / Ones chart on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Subtract the ones of a teen number.", say="“13 take away 3?”",
        ell="Frame: “13 take away 3 is ___.” Choral, then partners.",
        tier2="Use 13 cubes: a ten frame and 3.",
        watch="Answering 16 (added). Response: “Take away means fewer. Point to the sign.”"),
    _gd(point="1 ten is 10 ones.", say="“How many cubes make one rod?”",
        ell="Hold up a rod: “one ten”, then 10 cubes: “ten ones”. Frame: “1 ten = ___ ones.”",
        tier2="Lay 10 cubes next to a rod.",
        watch="Saying 1. Response: “Count the cubes that make the rod.”",
        stuck="Gate: if 1 ten = 10 ones is not secure, swap a rod for ten cubes and count them before the lesson."),
    _gd(point="Subtract across 10.", say="“15 − 5 = 10, then 1 more: 9.”",
        ell="Frame: “15 take away 5 is 10. 10 take away 1 is ___.”",
        tier2="Use a ten frame and 5 extra counters.",
        watch="Answering 11 (counting on). Response: “Take away 6. Should the answer be more or less than 15?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: exchange, not enough, ones.", point="When there are not enough ones, exchange 1 ten for 10 ones.",
                       ell="Pre-teach 3 words only: exchange, not enough, ones / tens. Act out “not enough”: try to take 5 cubes from 4.",
                       student="“There are not enough ones, so I exchange 1 ten for 10 ones.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: physically unbundle one rod into ten cubes in the chart, then subtract.")
for p, g in zip(L["ido"], [
    _gd(point="Not enough ones: exchange 1 ten for 10 ones. The number stays the same.", say="“Can Ron take 5 ones from 4 ones?”", student="“34 is 2 tens and 14 ones. 14 − 5 = 9. 29.”",
        ell="Act out “not enough”: try to take 5 cubes from 4. Students say “not enough” together.",
        tier2="Swap a real rod for 10 cubes.",
        watch="Thinking the number changed after the exchange. Response: “Count it: 2 tens and 14 ones. Still 34.”"),
    _gd(point="Exchange, then ones, then tens.", say="“Can I take 6 ones from 3 ones? No. Exchange.”", student="“13 ones − 6 ones = 7 ones. 3 tens − 1 ten = 2 tens. 27.”",
        ell="Point to the Ones column, then the Tens column, as you think aloud; students echo the stem.",
        tier2="Cover the tens with a card while you take away the ones.",
        watch="Keeping 4 tens after the exchange (answer 37). Response: “You gave away 1 ten. How many tens now?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Predict the exchange from the ones.", say="“Is the top ones digit big enough?”", student="“6 − 8: not enough ones, so I exchange.”",
        ell="Thumbs up for “enough”, down for “not enough”, then the stem with a partner.",
        tier2="Cover the tens with a finger.",
        watch="Saying no for 6 − 8 because 8 − 6 works. Response: “Start with 6. Can 6 take away 8?”"),
    _gd(point="Exchange, take away the ones, then the tens.", say="“Are there enough ones to take away 7?”",
        ell="Partner A says “enough or not?”, partner B exchanges.",
        tier2="Build 62 with real base 10 on top of the picture, then exchange.",
        watch="Doing 7 − 2. Response: “2 ones on top. Not enough. Exchange first.”"),
    _gd(point="0 ones: exchange a ten to get 10 ones.", say="“0 ones. Can we take away 6?”",
        ell="Frame: “There are 0 ones, so I exchange 1 ten for 10 ones.”",
        tier2="Build 80 with 8 rods; break one into 10 cubes.",
        watch="Writing 46 or 40 − 6 = 46. Response: “0 ones cannot take away 6. Exchange.”",
        stuck="Count back on a number line: 80 − 40 = 40, 40 − 6 = 34."),
    _gd(point="“The rest” means subtract the part.", say="“Is the whole missing or a part?”",
        ell="Pre-teach “the rest” as “the others”. Frame: “___ are orange.”",
        tier2="Point to the bar: 56 is the whole, 29 is blue, the other part is orange.",
        watch="Adding 56 + 29. Response: “56 is all the counters. Can orange be more?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="An exchange does not change the number.",
        steps="1. Count the tens and ones in the top chart: 31. 2. Count the bottom chart: 2 tens and 11 ones is 31. 3. Say what you notice.",
        tell="“Look at both charts. Count tens, then ones.”",
        ell="Pre-teach “notice”. Frame: “I notice both are ___.”",
        tier2="Build 31 with base 10, then swap a rod for 10 cubes and count again.",
        watch="Saying the bottom is 211. Response: “2 tens is 20. 20 and 11 is 31.”",
        reveals="Understands 3 tens 1 one = 2 tens 11 ones."),
    _gd(point="Draw the exchange, then subtract.",
        steps="1. Ones: can 2 take away 7? No. 2. Draw 4 tens and 12 ones. 3. 12 − 7 = 5 ones, 4 − 2 = 2 tens: 25.",
        tell="“Look out: when you exchange, cross off a ten.”",
        ell="Frame: “52 = 4 tens and ___ ones.”",
        tier2="Swap a real rod first, then draw.",
        watch="Drawing 5 tens and 12 ones (forgot to remove the ten). Response: “You swapped one ten. How many tens are left?”"),
    _gd(point="Subtract with an exchange, numbers only: 3 ones is not enough to take 7, so 1 ten becomes 10 ones.",
        steps="1. Look at the ones: 3 − 7? Not enough. 2. Exchange 1 ten for 10 ones: 2 tens 13 ones. 3. 13 − 7 = 6 ones, 2 − 1 = 1 ten. 4. Write 16.",
        tell="“Write the ones under the ones on the grid. Check the ones first.”",
        ell="Say the stem before writing: “There are not enough ones, so I exchange.”",
        tier2="Build 33 with base 10 first.",
        watch="Writing 24 (7 − 3 in the ones). Response: “3 ones on top. Not enough. Exchange.”"),
    _gd(point="★★ Bar model missing part with an exchange.",
        steps="1. 64 is the whole, 18 is a part. 2. A part is missing, so subtract. 3. 4 − 8: exchange, then 14 − 8 and 5 − 1.",
        tell="“A part is missing, so subtract. Watch the ones.”",
        ell="Point and say “whole” and “part”. Frame: “The missing part is ___.”",
        tier2="Build only 64 and take 18 away.",
        watch="Adding 64 + 18. Response: “64 is the whole. What is missing?”"),
    _gd(point="★★ Part-whole with a small answer: 53 − 46 = 7.",
        steps="1. 53 is the whole. 2. Subtract 46. 3. 3 − 6: exchange, 13 − 6 = 7, 4 − 4 = 0 tens. Answer 7.",
        tell="“Look out: the tens cancel out. The answer is small.”",
        ell="Frame: “53 − 46 = ___.” Partners check by counting on from 46.",
        tier2="Count on from 46 to 53 on a number line.",
        watch="Writing 13 (did 6 − 3 and 5 − 4). Response: “3 ones on top. Exchange first.”"),
    _gd(point="★★ Altogether (add) and how many more (subtract).",
        steps="1. Altogether: add 33 + 19. 2. How many more: subtract 33 − 19. 3. Exchange in both.",
        tell="“Two questions. Altogether means add. How many more means subtract.”",
        ell="Pre-teach “altogether” and “how many more” with gestures (push together, compare two hands).",
        tier2="Two towers of cubes: put them together, then line them up to compare.",
        watch="Using the same operation for both. Response: “Read each question. Add or subtract?”"),
    _gd(point="★★★ Difference means subtract.",
        steps="1. Difference means subtract: 94 − 37. 2. 4 − 7: exchange. 3. 14 − 7 = 7, 8 − 3 = 5 tens: 57.",
        tell="“Find the difference: take the smaller from the bigger.”",
        ell="Pre-teach “difference” as “how far apart”. Frame: “The difference is ___.”",
        tier2="Count on from 37 to 94 on a number line in tens and ones.",
        watch="Writing 63 (did 7 − 4). Response: “4 ones on top. Exchange first.”",
        reveals="Subtracts with an exchange in a bar model. Skip if overloaded."),
    _gd(point="★★★ Fact family: no calculating needed.", student="“They are part of the same fact family.”",
        steps="1. Find the 3 numbers: 74, 28, 46. 2. The biggest is the whole. 3. Write 2 additions and 1 more subtraction.",
        tell="“Use the same 3 numbers. Do not work anything out.”",
        ell="Pre-teach “fact family”. Frame: “___ + ___ = 74.”",
        tier2="Give a part-whole model with 74, 28 and 46 written in.",
        watch="Writing 28 − 74. Response: “Start a subtraction with the whole.”",
        reveals="Sees addition and subtraction as inverses. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Recognize and do the exchange.",
        ell="Frame: “Yes, there are not enough ones, so I exchange.”",
        tier2="Base 10 on the table.",
        watch="Writing 22 (did 5 − 3). Response: “3 ones on top. Can 3 take away 5?”",
        reveals="Yes; 43 − 25 = 18."),
    _gd(point="Spot the flipped-ones error.",
        ell="Read Tiny's words aloud. Frame: “Tiny's mistake is ___.”",
        tier2="Allow base 10 to build 65; students may say the mistake to an adult.",
        watch="Agreeing with Tiny. Response: “The ones are 5 − 9. Can we do that?”",
        reveals="9 − 5 instead of 5 − 9; 65 − 29 = 36. Students who agree with Tiny need the exchange routine again."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb02): spaced warm-up, student lines, tools, the WHY in the notes ----------
from defs._yb02 import upall, W, picks as _picks
L["student_intro"] = "In this lesson we will subtract two 2-digit numbers. When there are not enough ones, we exchange 1 ten for 10 ones."
L["warm4"] = [
    W(calc("11 − 5"), "6", "11 − 5 = ___", "Subtract", "fluency", calc=True),
    W(f'Circle the <b>greatest</b> number.{_picks(58, 85, 80)}', "85", "Circle the greatest number: 58, 85, 80.", "Place value", "last month"),
    W(f'How much money?{coins_svg([25, 10], grade="Grade 1")}<p class="frame">{BOX} dirhams</p>', "35 dirhams", "25 dh + 10 dh = ___ dirhams", "Money", "last term"),
    W(calc("74 − 10"), "64", "74 − 10 = ___", "Subtract", "last week", calc=True),
]
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
BAR = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [p, "?"]}
upall(L, {
    "prereq": [
        dict(intro="In this problem we take 3 from 13.", tools=[{"k": "tenframe", "count": 10, "count2": 3}], steps=["13 is 10 and 3.", "Take away the 3.", "10 is left."]),
        dict(intro="In this problem we count the ones in 1 ten.", tools=[{"k": "bundles", "tens": 1, "ones": 0}], steps=["Count the cubes in the rod.", "1 ten = 10 ones."]),
        dict(intro="In this problem we take 6 from 15.", tools=[{"k": "tenframe", "count": 10, "count2": 5}], steps=["Take 5 to make 10.", "Take 1 more: 9."]),
    ],
    "ido": [
        dict(intro="In this problem we take 5 from 34.", tools=[PV(34), {"k": "bundles", "tens": 3, "ones": 4}],
             steps=["4 ones: not enough to take 5.", "Exchange 1 ten: 2 tens and 14 ones.", "14 − 5 = 9 ones.", "Write 29."],
             say="“34 is still 34 after the swap: 2 tens and 14 ones. Now there are enough ones.”"),
        dict(intro="In this problem we work out 43 − 16.", tools=[PV(43)],
             steps=["3 − 6? Not enough: exchange.", "3 tens and 13 ones.", "13 − 6 = 7 ones.", "3 − 1 = 2 tens: 27."],
             point="Exchange first, then take away the ones, then the tens."),
    ],
    "wedo": [
        dict(intro="In this problem we decide: exchange or not?", tools=[PV(56)], steps=["Look at the ones on top: 6.", "6 − 2: enough. No.", "6 − 8: not enough. Yes."],
             point="Only the ones decide: if the top ones are fewer, we must exchange."),
        dict(intro="In this problem we work out 62 − 37.", tools=[PV(62)], steps=["2 − 7? Exchange.", "5 tens and 12 ones.", "12 − 7 = 5. 5 − 3 = 2 tens.", "Write 25."]),
        dict(intro="In this problem there are no ones.", tools=[PV(80)], steps=["0 − 6? Exchange.", "7 tens and 10 ones.", "10 − 6 = 4. 7 − 4 = 3 tens.", "Write 34."]),
        dict(intro="In this problem we find the orange counters.", tools=[BAR(56, 29)], steps=["56 is the whole.", "29 is a part.", "56 − 29 = 27."]),
    ],
    "youdo": [
        dict(intro="In this problem we see an exchange.", tools=[PV(31)]),
        dict(intro="In this problem we draw an exchange.", tools=[PV(52)]),
        dict(intro="In this problem we work out 33 − 17.", tools=[PV(33)]),
        dict(intro="In this problem we find a missing part.", tools=[BAR(64, 18)]),
        dict(intro="In this problem we find a missing part.", tools=[{"k": "partwhole", "whole": 53, "parts": [46, "?"]}]),
        dict(intro="In this problem we add, then subtract.", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 33}, {"label": "Kim", "value": 19}], "diff": "?"}]),
        dict(intro="In this problem we find a difference.", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "94", "value": 94}, {"label": "37", "value": 37}], "diff": "?"}]),
        dict(intro="In this problem we write a fact family.", tools=[{"k": "factfamily"}]),
    ],
    "exit": [
        dict(intro="In this problem we work out 43 − 25.", steps=["3 − 5? Exchange: yes.", "13 − 5 = 8. 3 − 2 = 1 ten.", "Write 18."]),
        dict(intro="In this problem we find Tiny's mistake.", steps=["5 − 9? Not enough.", "Exchange: 15 − 9 = 6.", "5 − 2 = 3 tens: 36."]),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, COL, SUB2, BARPW, BARCMP, CMP, COINS  # noqa: E402

add_support(L, {
    "prereq": [
        S(["Put 13 counters: a full ten frame and 3.", "Take away the 3. 10 are left."], ["Draw 13 dots. Cross out the 3 ones."], "“13 − 3 = 10.”", [TF(10, 3), NL(0, 15, [13, 10, "−3"])]),
        S(["Count 10 cubes.", "Snap them into 1 rod: 1 ten."], ["Draw 1 rod. Draw 10 dots next to it."], "“1 ten is 10 ones.”", [BUN(10), TF(10)]),
        S(["Put 15 counters: a full ten frame and 5.", "Take 5, then 1 more from the full frame.", "9 are left."], ["Draw a number line.", "Jump back 5 to 10, then 1 to 9."], "“6 is 5 and 1. Back to 10, then 1.”",
          [TF(10, 5), NL(0, 15, [15, 10, "−5"], [10, 9, "−1"])]),
    ],
    "ido": [
        SUB2(34, 5, say="“Only 4 ones. Exchange 1 ten: 2 tens and 14 ones. 14 − 5 = 9.”"),
        SUB2(43, 16, say="“3 − 6? Not enough. Exchange: 13 − 6 = 7. 3 − 1 = 2 tens.”"),
    ],
    "wedo": [
        S(["Build 56 with rods and cubes.", "Take 2 cubes: easy, 6 is enough.", "Take 8 cubes: only 6. Exchange 1 rod."], ["Write the ones digits: 6 − 2 and 6 − 8.", "Top digit smaller? Exchange."],
          "“Look at the ones. Not enough? Exchange.”", [BUN(56), COL("-", 56, 32), COL("-", 56, 38)]),
        SUB2(62, 37, say="“62 is 5 tens and 12 ones. 12 − 7 = 5. 5 − 3 = 2 tens.”"),
        SUB2(80, 46, say="“No ones. Exchange 1 ten: 7 tens and 10 ones. 10 − 6 = 4. 7 − 4 = 3.”"),
        SUB2(56, 29, say="“All 56. Take away the 29 blue. The rest are orange.”", extra=[BARPW(56, [29, "?"])]),
    ],
    "youdo": [
        S(["Build 31 as 3 rods and 1 cube.", "Swap 1 rod for 10 cubes: 2 rods and 11 cubes.", "Count both: 31 and 31."], ["Draw both pictures.", "Count each: 31."],
          "“Exchange 1 ten for 10 ones. The number stays the same.”", [BUN(31), {"k": "bundles", "tens": 2, "ones": 11}, PV(31)]),
        SUB2(52, 27),
        SUB2(33, 17),
        SUB2(64, 18, say="“The whole is 64. Take the part 18: 46.”", extra=[BARPW(64, [18, "?"])]),
        S(["Build 53.", "Count on from 46 to 50: 4. Then 50 to 53: 3.", "4 + 3 = 7."], ["Draw a number line from 46 to 53.", "Jump 4 to 50, then 3 to 53."],
          "“The parts are close: count on from 46.”", [NL(45, 55, [46, 50, "+4"], [50, 53, "+3"], labels="all"), {"k": "partwhole", "whole": 53, "parts": [46, "?"]}]),
        S(["Build Mo's 33 and Kim's 19 with rods and cubes.", "Push them together: 52.", "Line them up: Mo has 14 more."], ["Draw 2 bars: 33 and 19.", "Whole: 52. Gap: 14."],
          "“Altogether: add. How many more: subtract.”", [BARCMP("Mo", 33, "Kim", 19), COL("+", 33, 19), COL("-", 33, 19)]),
        SUB2(94, 37, say="“Difference: take 37 from 94. Exchange 1 ten: 14 − 7 = 7.”", extra=[BARCMP("94", 94, "37", 37)]),
        S(["Use 3 number cards: 74, 28, 46.", "Put 28 and 46 together: 74.", "Swap them round. Take away each part."], ["Draw a bar of 74: 28 and 46.", "Read it 4 ways."],
          "“3 numbers, 4 facts.”", [BARPW(74, [28, 46]), {"k": "factfamily", "whole": 74, "parts": [28, 46]}]),
    ],
    "exit": [
        SUB2(43, 25, say="“3 − 5? Not enough: exchange. 13 − 5 = 8. 3 − 2 = 1 ten. 18.”"),
        SUB2(65, 29, say="“Always top take bottom. 5 − 9? Exchange: 15 − 9 = 6. 36.”"),
    ],
})

warm_guides(L, [
    W("In this box we take 5 from 11.", ["Show 11: a full ten frame and 1.", "Take away 1 to get to 10.", "Take away 4 more: 6."], "11 − 5: take 1 to get to 10, then 4 more.",
      "Frame: “11 − 5 = ___.”", "Use two ten frames.", "Writing 16 (added). Response: “Take away means fewer.”", [TF(10, 1), NL(0, 12, [11, 10, "−1"], [10, 6, "−4"])],
      S(["Put 11 counters on two ten frames.", "Take 1 off the small frame, then 4 off the full one.", "Count: 6."], ["Draw a number line 0 to 12.", "Jump back 1 to 10, then 4 to 6."],
        "“5 is 1 and 4. Back to 10, then 4 more.”", [TF(10, 1), NL(0, 12, [11, 10, "−1"], [10, 6, "−4"])])),
    W("In this box we find the greatest number.", ["Look at the tens: 5, 8, 8.", "85 and 80 have 8 tens. Compare the ones: 5 and 0.", "Circle 85."], "Tens first, then ones.",
      "Frame: “85 is the greatest.”", "Build all 3 with rods and cubes.", "Circling 58 (it starts with 5). Response: “Which has the most tens?”", [HUND([58, 80, 85]), CMP(85, 80)],
      S(["Build 58, 85 and 80 with rods and cubes.", "85 and 80 have 8 rods. 85 has more cubes."], ["Find all 3 on a hundred square.", "85 comes last: greatest."], "“Most tens, then most ones.”",
        [HUND([58, 80, 85]), BUN(85)])),
    W("In this box we add money.", ["Start with 25.", "Count on 10: 35.", "Write 35 dirhams."], "Start with the bigger amount. Count on.",
      "Frame: “25 and 10 is ___ dirhams.”", "Use play coins.", "Writing 2 (counting coins). Response: “Count the value on each coin.”", [COINS([25, 10]), NL(20, 40, [25, 35, "+10"], labels="all")],
      S(["Put out a 25 dh coin and a 10 dh coin.", "Count on from 25: 35."], ["Draw the coins with their values.", "Count on 10 from 25."], "“25 and 10 more is 35.”", [COINS([25, 10])])),
    W("In this box we take 10 from 74.", ["74 is 7 tens and 4 ones.", "Take 1 ten: 6 tens.", "Write 64."], "Take 10: the tens digit goes down 1.",
      "Frame: “10 less than 74 is ___.”", "Build 74 and take 1 rod.", "Writing 73 (took 1). Response: “10 is 1 ten.”", [BUN(74), HUND([74, 64])],
      S(["Build 74 with rods and cubes.", "Take away 1 rod. Count: 64."], ["Find 74 on a hundred square.", "Go up 1 row: 64."], "“Only the tens change.”", [BUN(64), HUND([74, 64])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Subtracting two 2-digit numbers is Grade 2 (2.NBT.B.5); Grade 1 subtracts multiples of 10 only (1.NBT.C.6)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 11 − 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[58, 85, 80], answer=85, correct_when='Points to or taps 85: 85', tool={'k': 'hundred', 'shade': [58, 80, 85]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['34 dh', '35 dh', '36 dh'], answer='35 dh', correct_when='Points to or taps 35 dh: 35 dirhams', tool={'k': 'coins', 'coins': [25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 74 − 10 with your number cards.', choices=[63, 64, 65], answer=64, correct_when='Shows 64 (the number cards): 64', tool={'k': 'bundles', 'tens': 7, 'ones': 4}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '34 = 2 tens and ___ ones.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': '34 − 5 = ___.', 'choices': [28, 29, 30], 'answer': 29, 'card': 'number'}], correct_when='Says 34 = 2 tens and 14 ones · 34 − 5 = 29 (or holds up the cards): 34 = 2 tens and 14 ones · 34 − 5 = 29', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 34}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '13 − 6 = ___ ones.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '43 − 16 = ___.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}], correct_when='Says 7, 43, 16 and 27 (or holds up the cards): 7 ones · 43 − 16 = 27', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 43}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no.', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · Yes (6 − 8)', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 56}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '62 = 5 tens ___ ones.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '62 − 37 = ___.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 5, 12 and 25 (or holds up the cards): 5 tens 12 ones · 25', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 62}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='80 − 46 = ___', correct_when='Says Exchange: 7 tens 10 ones · 10 − 6 = 4 · 7 − 4 = 3 tens · 34 (or holds up the cards): Exchange: 7 tens 10 ...', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 80}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 − 29 with your number cards.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 after the steps: 56 − 29 = 27 orange', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 56, 'parts': [29, '?']}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ and ___', correct_when='Says 31, 31, 1 and 10 (or holds up the cards): 31 and 31: the same number. 1 ten was exchanged for 10 ones.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 31}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 − 27 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25 (4 tens and 12 ones, take away 2 tens 7 ones)', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 52}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 33}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 64 − 18 with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 64, 'parts': [18, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 53 − 46 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'partwhole', 'whole': 53, 'parts': [46, '?']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '33 + 19 = ___.', 'choices': [51, 52, 53], 'answer': 52, 'card': 'number'}, {'prompt': '33 − 19 = ___.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 52 and 14 (or holds up the cards): 52 altogether · Mo has 14 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Mo', 'value': 33}, {'label': 'Kim', 'value': 19}], 'diff': '?'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 94 − 37 with your number cards.', choices=[56, 57, 58], answer=57, correct_when='Shows 57 (the number cards): 57', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '94', 'value': 94}, {'label': '37', 'value': 37}], 'diff': '?'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ + ___ = ___, ___ + ___ = ___, ___ − ___ = ___', correct_when='Says 28 + 46 = 74 · 46 + 28 = 74 · 74 − 46 = 28 (or holds up the cards): 28 + 46 = 74 · 46 + 28 = 74 · 74 − ...', tool={'k': 'factfamily'}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you need to exchange?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (3 − 5) · 43 − 25 = 18', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 − 29 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 after the steps: Tiny did 9 − 5, not 5 − 9. Exchange: 15 − 9 = 6, 5 − 2 = 3 tens. 65 − 29 = 36', tool={'k': 'bundles', 'tens': 6, 'ones': 5}),
    ],
})
