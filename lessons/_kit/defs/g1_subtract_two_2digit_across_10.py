"""G1 · Subtract two 2-digit numbers (across a 10).
Sources: WRM Y2 Autumn Block 2 Step 18 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 in a Tens / Ones chart;
after an exchange the ten that was swapped shows as a dashed, crossed-out rod and its 10 ones join the ones."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, draw_box, place, ns, eq, fit, yn_line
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
        dict(low=dict(q=f'Which coin is worth more?{choices(["a nickel", "a penny"])}', a="a nickel", slide="Which coin is worth more: a nickel or a penny?"),
             high=dict(q=f'1 dime and 1 nickel =<p class="big">{SBOX} cents</p>', a="15", slide="1 dime and 1 nickel = ___ cents")),
        dict(low=dict(q=f'Which is <b>shorter</b>?{choices(["a spoon", "a broom"])}', a="a spoon", slide="Which is shorter: a spoon or a broom?"),
             high=dict(q=f'Order the lengths, shortest first: 9 cubes, 4 cubes, 7 cubes<p class="big">{SBOX}, {SBOX}, {SBOX}</p>', a="4, 7, 9 cubes", slide="Order the lengths, shortest first: 9 cubes, 4 cubes, 7 cubes")),
        dict(low=dict(q=f'Which has more corners?{choices(["a triangle", "a hexagon"])}', a="a hexagon", slide="Which has more corners: a triangle or a hexagon?"),
             high=dict(q=f'A square and a triangle have {SBOX} corners altogether.', a="7", slide="A square and a triangle have ___ corners altogether.")),
    ],
    prereq=[
        dict(q=f'<p class="big">13 − 3 = {SBOX}</p>', a="10", slide="13 − 3 = ___"),
        dict(q=f'<div class="vis">{svg.rod(10, 12)}</div><p class="frame">1 ten = {SBOX} ones</p>', a="10", slide="1 ten = ___ ones"),
        dict(q=f'<p class="big">15 − 6 = {SBOX}</p>', a="9", slide="15 − 6 = ___"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 1 ten for 10 ones"), ("not enough", "too few to take away"), ("ones, tens", "the 2 columns")],
        svg=to_chart([(2, 14)], cross=[(0, 5)], ghost={0: 1}, s=13, cs=21),
        rule="Look at the ones. Not enough ones? Exchange 1 ten for 10 ones. Then take away.",
        stem="There are not enough ones, so I exchange 1 ten for 10 ones.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 34 − 5. There are only 4 ones.", svg=svg.side_by_side(to_chart([(3, 4)], s=12, cs=19), to_chart([(2, 14)], cross=[(0, 5)], ghost={0: 1}, s=12, cs=19), gap=30),
             work=eq("34 = 2 tens and {S} ones") + ns("−", 34, 5), a="34 = 2 tens and 14 ones · 34 − 5 = 29",
             notes="SAY: 'Ron wants to take away 5 ones. There are only 4 ones. Not enough!' DO: Take 1 rod, swap it for 10 cubes. 'Now there are 2 tens and 14 ones. It is still 34.' Cross out 5 ones: '14 − 5 = 9 ones. 2 tens and 9 ones is 29.'"),
        dict(prompt="Use base 10. Work out 43 − 16.", svg=fit(to_chart([(3, 13)], cross=[(1, 6)], ghost={0: 1}, s=13, cs=21), 300),
             work=place("−", "ones") + place("−", "tens") + ns("−", 43, 16), a="13 − 6 = 7 ones · 3 − 1 = 2 tens · 43 − 16 = 27",
             notes="THINK ALOUD: 'Can I take 6 ones from 3 ones? No. Exchange 1 ten for 10 ones: 3 tens and 13 ones.' Cross out 6 ones: 7 left. 'Now 3 tens − 1 ten = 2 tens. 27.' ASK: 'How many tens did we start with? Why are there only 3 now?'"),
        dict(prompt="Tiny says 73 − 25 = 52. Is Tiny correct?", svg=fit(to_chart([(7, 3)], s=13, cs=21), 380), work=yes_no() + ns("−", 73, 25),
             a="No. Tiny did 5 − 3, not 3 − 5. Exchange: 13 − 5 = 8, 6 − 2 = 4 tens. 73 − 25 = 48",
             notes="SAY: 'Tiny wrote 5 − 3 = 2. But the ones are 3 − 5.' ASK: 'Can we do 3 ones − 5 ones?' (no, exchange first). Exchange: 6 tens and 13 ones. 13 − 5 = 8. 6 − 2 = 4 tens. 48."),
    ],
    wedo=[
        dict(prompt="Will it need an exchange? Look at the ones.", work=yn_line("56 − 32") + yn_line("56 − 38") + yn_line("56 − 21") + yn_line("56 − 29"),
             a="No · Yes (6 − 8) · No · Yes (6 − 9)",
             notes="SAY: 'Look at the ones. Is the top ones digit big enough to take away?' 6 − 2: yes, no exchange. 6 − 8: not enough, exchange. Thumbs up or down, then 'How do you know?'"),
        dict(prompt="Use base 10. Work out 62 − 37.", svg=fit(to_chart([(6, 2)], s=13, cs=21, write=True), 300),
             work=eq("Exchange: {S} tens {S} ones") + place("−", "ones") + ns("−", 62, 37), a="5 tens 12 ones · 12 − 7 = 5 ones · 62 − 37 = 25",
             notes="ASK: 'Are there enough ones to take away 7?' (no). Partners: one exchanges a rod for 10 ones on the picture, one says the stem. Then 12 − 7 = 5, 5 − 3 = 2 tens: 25."),
        dict(prompt="Work out 80 − 46. There are no ones!", svg=fit(to_chart([(8, 0)], s=13, cs=21, write=True), 300), work=ns("−", 80, 46),
             a="Exchange: 7 tens 10 ones · 10 − 6 = 4 · 7 − 4 = 3 tens · 34",
             notes="SAY: '0 ones. Not enough to take away 6. Exchange 1 ten: 7 tens and 10 ones.' 10 − 6 = 4 ones, 7 − 4 = 3 tens: 34. ASK: 'Could you count back on a number line instead?' (80, 40, 34)."),
        dict(prompt="Tommy has 56 counters. 29 are blue. The rest are orange. How many are orange?", svg=bar(56, [29, None], [29, 27]), work=ns("−", 56, 29),
             a="56 − 29 = 27 orange",
             notes="ASK: 'Is the whole missing or a part?' (a part, so subtract). 'Do we need an exchange?' (6 − 9: yes). 16 − 9 = 7, 4 − 2 = 2 tens: 27."),
    ],
    youdo=[
        dict(stars=1, prompt="What numbers are shown? What do you notice?", svg=svg.stack(to_chart([(3, 1)], s=12, cs=19), to_chart([(2, 11)], ghost={0: 1}, s=12, cs=19), gap=14),
             work=eq("{B} and {B}"), a="31 and 31: the same number. 1 ten was exchanged for 10 ones."),
        dict(stars=1, prompt="Exchange 1 ten for 10 ones. Draw it. Work out 52 − 27.", svg=svg.stack(to_chart([(5, 2)], s=12, cs=19), draw_box(254, 120), gap=12).replace("<svg ", '<svg data-write="1" ', 1),
             work=eq("52 = 4 tens and {S} ones") + ns("−", 52, 27), a="12 ones · 52 − 27 = 25"),
        dict(stars=1, prompt="Use base 10.", work=eq("23 − 6 = {B}") + eq("33 − 7 = {B}") + eq("33 − 17 = {B}") + eq("45 − 26 = {B}"), a="17 · 26 · 16 · 19"),
        dict(stars=2, prompt="Work out the missing part.", svg=bar(64, [18, None], [18, 46]), work=ns("−", 64, 18), a="64 − 18 = 46"),
        dict(stars=2, prompt="Work out the missing part.", svg=svg.part_whole(53, [46, None]), work=ns("−", 53, 46), a="53 − 46 = 7"),
        dict(stars=2, prompt="Mo has 33 bricks. Kim has 19. How many altogether? How many more does Mo have?",
             work=eq("Altogether: 33 + 19 = {B}") + eq("More: 33 − 19 = {B}"), a="52 altogether · Mo has 14 more"),
        dict(stars=3, prompt="Find the difference between 94 and 37.", svg=bar(94, [37, None], [37, 57]), work=ns("−", 94, 37), a="94 − 37 = 57"),
        dict(stars=3, prompt="74 − 28 = 46. Write 3 more facts. Do not work them out!", work=eq("{B} + {B} = {B}") + eq("{B} + {B} = {B}") + eq("{B} − {B} = {B}"),
             a="28 + 46 = 74 · 46 + 28 = 74 · 74 − 46 = 28"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Work out 43 − 25. Do you need to exchange?", svg=fit(to_chart([(4, 3)], s=13, cs=21, write=True), 300),
             work=yes_no() + ns("−", 43, 25), a="Yes (3 − 5) · 43 − 25 = 18"),
        dict(wide=True, prompt="Tiny says: 9 ones − 5 ones = 4 ones, 6 tens − 2 tens = 4 tens, so 65 − 29 = 44. What mistake has Tiny made?",
             work=lines(2) + ns("−", 65, 29), a="Tiny did 9 − 5, not 5 − 9. Exchange: 15 − 9 = 6, 5 − 2 = 3 tens. 65 − 29 = 36"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, money, length, shapes.</p>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>43 − 25: yes, exchange; 18. Shows: recognises and does the exchange.</li><li>Tiny's 65 − 29 = 44: did 9 − 5, not 5 − 9; the answer is 36. Shows: spots the flipped-ones error.</li></ul>
<h4>Show call</h4><p>Show 41 − 6 in base 10: “Are there enough ones? What do we do? One ten becomes…?” (10 ones: 3 tens and 11 ones, 35)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are not enough ones, so I exchange 1 ten for 10 ones.”</p><h4>Support</h4><p>Base 10 and a Tens / Ones chart on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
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
L["learn_guide"] = _gd(point="When there are not enough ones, exchange 1 ten for 10 ones.",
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
    _gd(point="Take the second ones digit from the first, even when it is smaller.", say="“The ones are 3 − 5. Can we do that?”", student="“Tiny did 5 − 3. We need to exchange.”",
        ell="Pre-teach “correct”. Frame: “Tiny is not correct because ___.”",
        tier2="Build 73 and try to take 5 cubes from 3: they cannot, so exchange.",
        watch="Agreeing with Tiny (52). Response: “Which number is on top? 3 ones. Can we take 5?”",
        reveals="Whether students avoid the exchange by flipping the digits."),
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
    _gd(point="Subtract with an exchange, numbers only.",
        steps="1. Look at the ones: enough? 2. Not enough: exchange 1 ten for 10 ones. 3. Take away the ones, then the tens.",
        tell="“Check the ones every time. All four need an exchange.”",
        ell="Partners say the stem before each one: “There are not enough ones, so I exchange.”",
        tier2="Build each one with base 10; do one at a time and cover the rest.",
        watch="23 − 6 = 23 or 27 (flipping 6 − 3). Response: “3 ones on top. Not enough. Exchange.”"),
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
    _gd(point="Recognise and do the exchange.",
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
