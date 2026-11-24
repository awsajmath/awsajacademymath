"""G4 · Multiples of 10, 100 and 1,000.
Sources: WRM Y5 Autumn Block 3 (Multiplication and division A) Step 10 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two-step arrow chains
(× 2 then × 10; ÷ 10 then ÷ 7) with write-in boxes, two workings side by side and a matching activity."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import chain, caption, row, col
from defs._w10_g2g3 import match

C = lambda *a, **k: chain(*a, **k)
T = lambda t: caption(t, fs=26, color="#222")

L = dict(
    id="G4_Multiples_of_10_100_and_1000", warm_h=30, check_h=46,
    tools=["pvchart", "multchart", "numberline", "grid"],
    grade="Grade 4",
    title="Multiples of 10, 100 and 1,000",
    ican="I can multiply and divide by multiples of 10, 100 and 1,000 in two steps.",
    ccss="4.OA.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 10",
    warm_domains=["Fractions", "Time", "Shapes", "Money"],
    warm=[
        dict(low=dict(q=f'How many fifths make 1 whole?<p class="big">{SBOX}</p>', a="5", slide="How many fifths make 1 whole? ___"),
             high=dict(q=f'How many thirds make 2 wholes?<p class="big">{SBOX}</p>', a="6", slide="How many thirds make 2 wholes? ___")),
        dict(low=dict(q=f'The bus leaves at 7:25. The trip is 30 minutes. It arrives at<p class="big">{SBOX}</p>', a="7:55", slide="The bus leaves at 7:25. The trip is 30 minutes. It arrives at ___"),
             high=dict(q=f'The bus leaves at 2:45 p.m. The trip is 40 minutes. It arrives at<p class="big">{SBOX}</p>', a="3:25 p.m.", slide="The bus leaves at 2:45 p.m. The trip is 40 minutes. It arrives at ___")),
        dict(low=dict(q=f'Which shape has 6 sides?{lines(1)}', a="hexagon", slide="Which shape has 6 sides?"),
             high=dict(q=f'Is every square a rectangle?{yes_no()}', a="Yes: a square has 4 square corners", slide="Is every square a rectangle?")),
        dict(low=dict(q=f'3 quarters + 3 pennies =<p class="big">{SBOX}¢</p>', a="78¢", slide="3 quarters + 3 pennies = ___¢"),
             high=dict(q=f'Make 60¢ with exactly 3 coins. Which coins?{lines(1)}', a="2 quarters and 1 dime", slide="Make 60¢ with exactly 3 coins. Which coins?")),
    ],
    prereq=[
        dict(q=f'<p class="big">24 × 10 = {SBOX}</p>', a="240", slide="24 × 10 = ___"),
        dict(q=f'<p class="big">3,600 ÷ 10 = {SBOX}</p>', a="360", slide="3,600 ÷ 10 = ___"),
        dict(q=f'<p class="big">6 × 4 = {SBOX}</p>', a="24", slide="6 × 4 = ___"),
    ],
    intro=dict(
        vocab=[("multiple of 10", "a number ending in 0, like 20 or 300"), ("split", "break 20 into 2 × 10"),
               ("two steps", "one fact, then × or ÷ 10, 100 or 1,000")],
        svg=col(T("342 × 20"), C(["342", "684", "6,840"], ["× 2", "× 10"]), gap=4),
        rule="To multiply by 20, multiply by 2, then by 10. To divide by 70, divide by 10, then by 7.",
        stem="To multiply by ___, I multiply by ___ and then by ___.",
    ),
    ido=[
        dict(prompt="342 × 20", svg=C(["342", None, None], ["× 2", "× 10"]), a="342 × 2 = 684, 684 × 10 = 6,840",
             notes="SAY: '20 is 2 × 10. So I multiply by 2, then by 10.' Write 342 × 2 = 684. Then × 10: the digits move one place left, 6,840. SAY: 'To multiply by 20, I multiply by 2 and then by 10.'"),
        dict(prompt="14 × 300", svg=C(["14", None, None], ["× 100", "× 3"]), a="14 × 100 = 1,400, 1,400 × 3 = 4,200",
             notes="THINK ALOUD: '300 is 3 × 100. Multiply by 100 first: 1,400. Then × 3: 4,200.' ASK: 'Would × 3 first, then × 100 work too?' (Yes: 42 × 100.)"),
        dict(prompt="5,600 ÷ 80", svg=C(["5,600", None, None], ["÷ 10", "÷ 8"]), a="5,600 ÷ 10 = 560, 560 ÷ 8 = 70",
             notes="SAY: '80 is 10 × 8. To divide by 80, divide by 10, then by 8.' 560 ÷ 8 = 70. CHECK: 70 × 80 = 5,600. 'Divide both times: do not switch to ×.'"),
    ],
    wedo=[
        dict(prompt="12 × 20", svg=C(["12", None, None], ["× 2", "× 10"]), a="24, then 240",
             notes="Partner A says the first step (× 2: 24); partner B says the second (× 10: 240). Both say the stem."),
        dict(prompt="12 × 600", svg=C(["12", None, None], ["× 100", "× 6"]), a="1,200, then 7,200",
             notes="ASK: 'What is 600 split into?' (6 × 100.) × 100 first: 1,200. × 6: 7,200."),
        dict(prompt="6,400 ÷ 200", svg=C(["6,400", None, None], ["÷ 100", "÷ 2"]), a="64, then 32",
             notes="ASK: '200 = 2 × 100. Which step first?' ÷ 100 = 64. ÷ 2 = 32. CHECK: 32 × 200 = 6,400."),
        dict(prompt="Jack and Brett work out 3,500 ÷ 70. Who is right?",
             svg=col(row(T("Jack:"), C(["3,500", "350", "2,450"], ["÷ 10", "× 7"], minw=80, gap=80), gap=10),
                     row(T("Brett:"), C(["3,500", "350", "50"], ["÷ 10", "÷ 7"], minw=80, gap=80), gap=10), gap=12),
             work=choices(["Jack", "Brett"]) + f'<p class="frame">The mistake is {BOX}</p>', a="Brett: 50. Jack multiplied by 7 instead of dividing.",
             notes="ASK: 'What did Jack do in step 2?' (× 7.) SAY: 'Dividing by 70 means ÷ 10 AND ÷ 7. Both steps divide.'"),
    ],
    youdo=[
        dict(stars=1, prompt="7 × 20", svg=C(["7", None, None], ["× 2", "× 10"]), a="14, then 140"),
        dict(stars=1, prompt="Complete the sentences.",
             work=f'<p class="frame">To multiply by 50, multiply by 5, then by {BOX}.</p><p class="frame">To multiply by 200, multiply by {BOX}, then by {BOX}.</p><p class="frame">To multiply by 7,000, multiply by 7, then by {BOX}.</p>', a="10 · 2 and 100 · 1,000"),
        dict(stars=1, prompt="7 × 500", svg=C(["7", None, None], ["× 5", "× 100"]), a="35, then 3,500"),
        dict(stars=2, prompt="Show the steps.", svg=col(T("6,000 × 8"), C(["6,000", None], ["× 8"]), T("300 × 90"), C(["300", None, None], ["× 9", "× 10"]), gap=8), a="6,000 × 8 = 48,000 · 300 × 90: 2,700, then 27,000"),
        dict(stars=2, prompt="42 × 3 = 126. Use it.", work=S("42 × 30 = □", "42 × 300 = □", "420 × 3 = □"), a="1,260 · 12,600 · 1,260"),
        dict(stars=2, prompt="4,200 ÷ 200", svg=C(["4,200", None, None], ["÷ 100", "÷ 2"]), a="42, then 21"),
        dict(stars=3, prompt="Find the missing numbers.", work=S("300 × □ = 9,000", "□ × 90 = 27,000"), a="30 · 300"),
        dict(stars=3, prompt="Match each calculation to its answer.", svg=match(["8 × 40", "3,200 ÷ 80", "4 × 800", "32,000 ÷ 40"], [T("3,200"), T("320"), T("40"), T("800")], lw=170, gap=60, fs=24),
             a="8 × 40 = 320 · 3,200 ÷ 80 = 40 · 4 × 800 = 3,200 · 32,000 ÷ 40 = 800"),
    ],
    exit=[
        dict(wide=True, work="", prompt="13 × 300. Show the two steps.", svg=C(["13", None, None], ["× 100", "× 3"]), a="1,300, then 3,900"),
        dict(wide=True, work="", prompt="4,200 ÷ 70. Show the two steps.", svg=C(["4,200", None, None], ["÷ 10", "÷ 7"]), a="420, then 60"),
    ],
)

# ---------- Guide D (Y5 Aut B3 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 10 · Multiples of 10, 100 and 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1rJS-SfP0FBzk1HV7wZd_SUeqcvUIrYwy/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To multiply or divide by a multiple of 10, 100 or 1,000, split it into a times-table fact and × or ÷ 10, 100 or 1,000, and do it in two steps: “To multiply by 20, I multiply by 2 and then by 10.”</p>
<div class="dnm"><b>Do not miss:</b> dividing by 70 means ÷ 10 AND ÷ 7: both steps divide.</div>
<h4>Key model</h4><p>A two-step arrow chain with the split written on the arrows.</p>
<h4>Avoid</h4><p>Long multiplication or long division (later). “Add a zero” as a rule.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, shapes, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× 10: 24 × 10 = 240.</li><li>÷ 10: 3,600 ÷ 10 = 360.</li><li>Times-table fact: 6 × 4.</li></ul>
<div class="dnm"><b>Gate:</b> if × and ÷ 10 are not secure, stay here. Use a place value chart: digits move one place.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple of 10</b> = ends in 0, like 20 or 300</li><li><b>split</b> = 20 is 2 × 10</li><li><b>two steps</b> = a fact, then × or ÷ 10, 100, 1,000</li></ul>
<h4>Teacher words</h4><ul><li>“What can I split 300 into?”</li><li>“Which step first? Does the order matter?”</li><li>“Dividing: both steps divide.”</li></ul>
<h4>Routine</h4><p>Split the multiple, write the arrows, do step 1, do step 2, check with the inverse.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>342 × 20: × 2 then × 10.</li><li>14 × 300: × 100 then × 3.</li><li>5,600 ÷ 80: ÷ 10 then ÷ 8.</li></ol>
<h4>Watch for</h4><ul><li><b>“Add a zero”:</b> “The digits move one place left.”</li><li><b>Multiplies in a division:</b> “÷ 70 means ÷ 10 and ÷ 7.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A does step 1, partner B step 2; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Jack (÷ 10 then × 7):</b> “Both steps divide.”</li><li><b>Wrong split (600 = 60 × 100):</b> “6 × 100 = 600.”</li></ul>
<h4>If stuck</h4><p>A place value chart for the × 10 / × 100 step.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: two-step × and ÷ with arrows. Leave the ★★★ missing numbers and matching until two steps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>13 × 300 = 3,900. Shows: splits and multiplies in two steps.</li><li>4,200 ÷ 70 = 60. Shows: divides in two steps, not ×.</li></ul>
<h4>Show call</h4><p>Jack and Brett: “Whose working is correct? What mistake was made?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“To multiply by ___, I multiply by ___ and then by ___.” “To divide by ___, I divide by ___ and then by ___.”</p><h4>Support</h4><p>Place value chart and multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins and a clock ready.")
L["learn_guide"] = _gd(point="Split the multiple of 10: a fact and × or ÷ 10, 100, 1,000.",
                       ell="Pre-teach 3 words: multiple of 10, split, two steps. Gesture split with two hands apart.",
                       student="“To multiply by ___, I multiply by ___ and then by ___.” Rehearse: choral, partner, alone.",
                       tier2="Write the split on the arrows before calculating. Place value chart for × 10.")
for p, g in zip(L["prereq"], [
    _gd(point="× 10 moves digits one place left.", say="“Each digit is 10 times bigger.”",
        ell="Frame: “24 times 10 is ___.”", tier2="Use a place value chart.",
        watch="Writing 2,400. Response: “× 10 is one place, not two.”",
        stuck="Gate: if × and ÷ 10 are not secure, practice on a place value chart first."),
    _gd(point="÷ 10 moves digits one place right.", say="“Each digit is 10 times smaller.”",
        ell="Frame: “3,600 divided by 10 is ___.”", tier2="Use a place value chart.",
        watch="Writing 36. Response: “÷ 10 is one place.”"),
    _gd(point="Recall a times-table fact.", say="“6 fours.”",
        ell="Choral count in 4s.", tier2="Multiplication chart.",
        watch="Writing 10 (adding). Response: “Times means groups of.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="× 20 is × 2 then × 10.", say="“What can I split 20 into?”",
        student="“To multiply by 20, I multiply by 2 and then by 10.”",
        ell="Point to each arrow while saying the stem.", tier2="Write 20 = 2 × 10 above the chain.",
        steps="1. Split 20 = 2 × 10. 2. 342 × 2 = 684. 3. 684 × 10 = 6,840.",
        watch="Writing 6,84 or 68,400. Response: “× 10 moves one place.”"),
    _gd(point="× 300 is × 100 then × 3.", say="“Which step first? Does it matter?”",
        student="“To multiply by 300, I multiply by 100 and then by 3.”",
        ell="Frame: “300 is 3 times 100.”", tier2="Place value chart for × 100.",
        steps="1. Split 300 = 3 × 100. 2. 14 × 100 = 1,400. 3. 1,400 × 3 = 4,200.",
        watch="Multiplying by 30 by mistake. Response: “300 is 3 hundreds: × 100, then × 3.”"),
    _gd(point="÷ 80 is ÷ 10 then ÷ 8.", say="“Dividing: both steps divide.”",
        student="“To divide by 80, I divide by 10 and then by 8.”",
        ell="Frame: “80 is 8 times 10.”", tier2="Multiplication chart for 560 ÷ 8.",
        steps="1. Split 80 = 8 × 10. 2. 5,600 ÷ 10 = 560. 3. 560 ÷ 8 = 70. 4. Check: 70 × 80.",
        watch="Multiplying in step 2. Response: “÷ 80 means ÷ 10 AND ÷ 8.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Two steps for × 20.", say="“Step 1 × 2. Step 2 × 10.”", student="“12 times 20 is 240.”",
        ell="Partner A says step 1, partner B says step 2.", tier2="Place value chart for × 10.",
        watch="Writing 2,400. Response: “Only one place for × 10.”"),
    _gd(point="Two steps for × 600.", say="“600 is 6 × 100.”", student="“12 times 600 is 7,200.”",
        ell="Frame: “600 is ___ times ___.”", tier2="Multiplication chart for 12 × 6.",
        watch="Splitting 600 as 60 × 100. Response: “60 × 100 is 6,000.”"),
    _gd(point="Two steps for ÷ 200.", say="“200 is 2 × 100.”", student="“6,400 divided by 200 is 32.”",
        ell="Frame: “To divide by 200, I divide by ___ and then by ___.”", tier2="Halve 64 with counters.",
        watch="Writing 64 and stopping. Response: “Is there a second step?”"),
    _gd(point="Both division steps divide (Jack).", say="“What did Jack do in step 2?”", student="“Brett is right. Jack multiplied instead of dividing.”",
        ell="Frame: “The mistake is ___.”", tier2="Check each: 2,450 × 70 is far too big.",
        watch="Choosing Jack. Response: “Is 2,450 × 70 = 3,500?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="× 20 in two steps.",
        steps="1. × 2: write it. 2. × 10: write it.",
        tell="“Read the arrows. Do one at a time.”", ell="Frame: “7 times 2 is ___.”",
        tier2="Multiplication chart.", watch="Writing 1,400. Response: “× 10 moves one place.”"),
    _gd(point="Name the split.",
        steps="1. 50 = 5 × 10. 2. 200 = 2 × 100. 3. 7,000 = 7 × 1,000. 4. Write the numbers.",
        tell="“What times what makes 50? Make 200? Make 7,000?”", ell="Frame: “50 is 5 times ___.”",
        tier2="Give 10, 100 as forced choices.", watch="Writing 50 = 5 × 100. Response: “5 × 100 is 500.”"),
    _gd(point="× 500 in two steps.",
        steps="1. 7 × 5 = 35. 2. 35 × 100 = 3,500.",
        tell="“× 100 moves two places.”", ell="Frame: “To multiply by 500, I multiply by 5 and then by 100.”",
        tier2="Place value chart for × 100.", watch="Writing 350. Response: “× 100 is two places.”"),
    _gd(point="★★ Bigger multiples.",
        steps="1. 6 × 8 = 48, so 6,000 × 8 = 48,000. 2. 300 × 9 = 2,700, then × 10.",
        tell="“Use the fact, then × 10, 100 or 1,000.”", ell="Frame: “6 times 8 is 48, so ___.”",
        tier2="Cover the zeros, then uncover.", watch="Writing 4,800. Response: “6,000 is 6 thousands: 6 × 8 thousands.”"),
    _gd(point="★★ Use a known fact.",
        steps="1. 42 × 3 = 126. 2. × 30 is × 3 × 10. 3. × 300 is × 3 × 100.",
        tell="“Start from 126 each time.”", ell="Frame: “42 times 30 is 126 times ___.”",
        tier2="Write 126 on each line first.", watch="Writing 12,600 for 42 × 30. Response: “30 is only × 10.”"),
    _gd(point="★★ ÷ 200 in two steps.",
        steps="1. 4,200 ÷ 100 = 42. 2. 42 ÷ 2 = 21.",
        tell="“Both arrows divide.”", ell="Frame: “To divide by 200, I divide by 100 and then by 2.”",
        tier2="Halve with counters.", watch="Writing 84. Response: “÷ 2, not × 2.”"),
    _gd(point="★★★ Missing factors.", student="“300 × 30 = 9,000 because 3 × 3 = 9.”",
        steps="1. Find the fact: 3 × 3 = 9. 2. Use place value: 300 × 30 is 3 × 3 × 1,000. 3. Write the missing number.",
        tell="“Use the times table, then place value.”", ell="Frame: “300 times ___ is 9,000.”",
        tier2="Multiplication chart.", watch="Writing 3. Response: “300 × 3 = 900.”",
        reveals="Works backwards from place value."),
    _gd(point="★★★ Match calculations.", student="“8 × 40 = 320.”",
        steps="1. Work out each in two steps. 2. Draw a line to the answer. 3. Check with the inverse.",
        tell="“Do the ÷ ones in two division steps.”", ell="Frame: “___ matches ___.”",
        tier2="Do one at a time and cross it off.", watch="Matching 3,200 ÷ 80 to 400. Response: “÷ 10 is 320, then ÷ 8.”",
        reveals="Applies both methods flexibly."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Split and multiply in two steps.", ell="Read the prompt aloud. Frame: “300 is 3 times 100.”",
        tier2="Allow a place value chart.", watch="Writing 390. Response: “× 100 then × 3.”",
        reveals="Two-step multiply: 3,900."),
    _gd(point="Divide in two steps, not ×.", ell="Frame: “To divide by 70, I divide by 10 and then by 7.”",
        tier2="Allow a multiplication chart.", watch="Multiplying by 7. Response: “Both steps divide.”",
        reveals="Two-step divide: 60."),
]): p["guide"] = g
