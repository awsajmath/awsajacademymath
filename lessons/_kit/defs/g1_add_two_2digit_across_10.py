"""G1 · Add two 2-digit numbers (across a 10).
Sources: WRM Y2 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 in a Tens / Ones chart,
with a dashed ring round the 10 ones that are exchanged for 1 ten."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._g1_add_sub import to_chart, place, ns, eq, fit, yn_line

EXCH = eq("{S} ones = 1 ten {S} ones")

L = dict(
    id="G1_Add_two_2digit_across_10", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "tenframe", "numberline"],
    grade="Grade 1",
    title="Add two 2-digit numbers (across a 10)",
    ican="I can add two 2-digit numbers and exchange 10 ones for 1 ten.",
    ccss="1.NBT.C.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 16",
    warm_domains=["Money", "Time", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'Circle the coin worth 10 dh.{coins_svg([[1], [10]], sep=60, grade="Grade 1")}', a="the 10 dh coin", slide="Circle the coin worth 10 dh."),
             high=dict(q=f'How much money?{coins_svg([5, 5, 5], grade="Grade 1")}<p class="big">{SBOX} dirhams</p>', a="15", slide="5 dh + 5 dh + 5 dh = ___ dirhams")),
        dict(low=dict(q=f'What month comes after <b>March</b>?{choices(["April", "February"])}', a="April", slide="What month comes after March? April or February?"),
             high=dict(q=f'Today is <b>Wednesday</b>. What day was yesterday?{choices(["Tuesday", "Thursday"])}', a="Tuesday", slide="Today is Wednesday. What day was yesterday? Tuesday or Thursday?")),
        dict(low=dict(q=f'Which is <b>taller</b>?{choices(["a flower", "a palm tree"])}', a="a palm tree", slide="Which is taller: a flower or a palm tree?"),
             high=dict(q=f'Put a giraffe, a cat and a horse in order, tallest first. Which is in the <b>middle</b>?{choices(["a giraffe", "a cat", "a horse"])}', a="a horse (giraffe, horse, cat)", slide="Put a giraffe, a cat and a horse in order, tallest first. Which is in the middle?")),
        dict(low=dict(q=f'Circle the shape with <b>4</b> sides. <div class="vis">{svg.shapes_row()}</div>', a="the square (middle)", slide="Circle the shape with 4 sides."),
             high=dict(q=f'A pentagon and a triangle have {SBOX} sides altogether.', a="8", slide="A pentagon and a triangle have ___ sides altogether.")),
    ],
    prereq=[
        dict(q='<p class="big">5 + 6 =</p>', calc=True, a="11", slide="5 + 6 = ___"),
        dict(q=f'What is 14? <div class="vis">{svg.dots(14, 5)}</div><p class="frame">{SBOX} ten {SBOX} ones</p>', a="1 ten 4 ones", slide="14 = ___ ten ___ ones"),
        dict(q='<p class="big">35 + 21 =</p>', calc=True, a="56", slide="35 + 21 = ___"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 10 ones for 1 ten"), ("ones", "single cubes"), ("tens", "rods worth 10")],
        svg=to_chart([(3, 6), (2, 5), (5, 11)], sign=["+", "="], ring=[2]),
        rule="Add the ones. 10 ones or more? Exchange 10 ones for 1 ten. Then add the tens.",
        stem="___ ones = 1 ten and ___ ones, so I exchange.",
    ),
    ido=[
        dict(prompt="Count the ones. Make an exchange.", svg=to_chart([(0, 14)], ring=[0]),
             work=eq("5 ones + 9 ones = {B} ones") + eq("14 ones = {S} ten {S} ones"), a="14 ones · 1 ten and 4 ones",
             notes="DO: Put 5 cubes and 9 cubes together. SAY: '14 ones. That is 10 or more, so I can exchange.' Ring 10 cubes, swap them for 1 rod. '14 ones = 1 ten and 4 ones.' ASK: 'How do you know when to exchange?' (10 ones or more)."),
        dict(prompt="Use base 10. Work out 45 + 37.", svg=fit(to_chart([(4, 5), (3, 7)]), 300),
             work=place("+", "ones") + EXCH + ns("+", 45, 37), a="12 ones = 1 ten and 2 ones · 4 + 3 + 1 = 8 tens · 82",
             notes="THINK ALOUD: 'Ones first. 5 ones + 7 ones = 12 ones. 12 is more than 10, so I exchange: 1 ten and 2 ones.' Move the new rod to the tens. 'Now the tens: 4 tens + 3 tens + 1 ten = 8 tens. 8 tens and 2 ones is 82.' Stress: do not forget the new ten."),
        dict(prompt="Tiny says 27 + 36 = 513. Is Tiny correct?", svg=fit(to_chart([(2, 7), (3, 6)]), 380), work=yes_no() + ns("+", 27, 36),
             a="No. 13 ones = 1 ten and 3 ones. 27 + 36 = 63",
             notes="SAY: 'Tiny has 5 tens and 13 ones and wrote 513.' ASK: 'Can we have 13 in the ones?' (no, the ones must be 9 or less). Exchange 10 ones for 1 ten: 6 tens and 3 ones = 63."),
    ],
    wedo=[
        dict(prompt="Use base 10. Work out 38 + 24.", svg=fit(to_chart([(3, 8), (2, 4)]), 300), work=place("+", "ones") + EXCH + ns("+", 38, 24),
             a="12 ones = 1 ten and 2 ones · 6 tens · 62",
             notes="ASK: 'Do I need to make an exchange?' Partners: one moves the cubes, one says the stem. Then add the tens, with the new ten."),
        dict(prompt="Will it need an exchange? Look at the ones.", work=yn_line("52 + 34") + yn_line("27 + 46") + yn_line("63 + 18") + yn_line("44 + 35"),
             a="No (6 ones) · Yes (13 ones) · Yes (11 ones) · No (9 ones)",
             notes="SAY: 'Only look at the ones. Do they make 10 or more?' Point to the ones digits. Thumbs up for yes, down for no. Cold call: 'How do you know?'"),
        dict(prompt="Kim says: I need to make an exchange. How does Kim know? Work out 28 + 19.", svg=fit(to_chart([(2, 8), (1, 9)]), 300),
             work=eq("8 + 9 = {B}") + ns("+", 28, 19), a="8 + 9 = 17, more than 10 · 28 + 19 = 47",
             notes="ASK: 'Kim did not work it out yet. How did Kim know?' (8 + 9 is more than 10). Then work it out together: 17 ones = 1 ten 7 ones, 2 + 1 + 1 = 4 tens, 47."),
        dict(prompt="Work out the whole. What do you notice?", svg=svg.part_whole(None, [37, 43]), work=ns("+", 37, 43), a="80. 7 + 3 = 10 ones: exchange, 0 ones left. 8 tens.",
             notes="ASK: 'How many ones?' (10). '10 ones is exactly 1 ten. There are no ones left: 8 tens and 0 ones, 80.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the ones. Complete.", svg=to_chart([(0, 12)]), work=eq("{S} ones = {S} ten {S} ones"), a="12 ones = 1 ten and 2 ones"),
        dict(stars=1, prompt="Use base 10. Work out 47 + 15.", svg=to_chart([(4, 7), (1, 5)]), work=EXCH + ns("+", 47, 15),
             a="12 ones = 1 ten and 2 ones · 62"),
        dict(stars=1, prompt="Use base 10.", work=eq("17 + 34 = {B}") + eq("22 + 19 = {B}") + eq("18 + 64 = {B}"), a="51 · 41 · 82"),
        dict(stars=2, prompt="Tiny says 26 + 15 = 311. What mistake has Tiny made?", svg=to_chart([(2, 6), (1, 5)]), work=ns("+", 26, 15),
             a="Tiny did not exchange: 3 tens 11 ones = 4 tens 1 one. 26 + 15 = 41"),
        dict(stars=2, prompt="Work them out. What do you notice?", work=eq("16 + 47 = {B}") + eq("46 + 17 = {B}") + eq("36 + 57 = {B}") + eq("56 + 37 = {B}"),
             a="63 · 63 · 93 · 93. Swapping the ones digits gives the same total."),
        dict(stars=2, prompt="Which need an exchange? Circle yes or no.", work=yn_line("52 + 36") + yn_line("38 + 25") + yn_line("64 + 17") + yn_line("71 + 22"),
             a="No · Yes · Yes · No"),
        dict(stars=3, work_grid=True, prompt="What could the missing digits be?", work=eq("{S}9 + {S}3 = 62") + eq("{S}9 + {S}3 = 62") + '<div class="drawbox"></div>',
             a="19 + 43, 29 + 33, 39 + 23 or 49 + 13 (the tens make 5, plus the exchanged ten)"),
        dict(stars=3, prompt="Tiny says 46 + 2_ = 7_ will not work. Do you agree?", work=yes_no() + eq("46 + 2{S} = 7{S}") + '<div class="drawbox"></div>',
             a="No. Use an exchange: e.g. 46 + 27 = 73 (any ones digit 4 to 9)"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Work out 35 + 26.", svg=fit(to_chart([(3, 5), (2, 6)]), 300),
             work=EXCH + ns("+", 35, 26), a="11 ones = 1 ten and 1 one · 35 + 26 = 61"),
        dict(wide=True, prompt="Will it need an exchange? How do you know?", work=yn_line("43 + 21") + yn_line("27 + 35") + eq("I know because") + lines(1),
             a="No (3 + 1 = 4 ones) · Yes (7 + 5 = 12 ones)"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 16), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 16 · Add two 2-digit numbers (across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/18CIL_q0ykuia39xlY2VXmW2KxwN9tOLr/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Add the ones first. When they make 10 or more, exchange 10 ones for 1 ten, then add the tens with the new ten: “___ ones = 1 ten and ___ ones, so I exchange.”</p>
<div class="dnm"><b>Do not miss:</b> the exchange is a real swap: 10 cubes for 1 rod. Then count the new ten with the tens.</div>
<h4>Key model</h4><p>Base 10 in a Tens / Ones chart; ring 10 ones and swap them for a rod.</p>
<h4>Avoid</h4><p>Saying “carry the 1”. Keep it as a swap of objects, not a written trick.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), place value, shapes, add 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add ones across 10: 5 + 6 = 11.</li><li>14 = 1 ten and 4 ones.</li><li>Add without an exchange: 35 + 21 = 56.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 ones = 1 ten is not secure, stop and rehearse the exchange physically (count 10 cubes, swap for a rod) before any addition. The whole step depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 10 ones for 1 ten</li><li><b>ones</b> = single cubes</li><li><b>tens</b> = rods worth 10</li></ul>
<h4>Teacher words</h4><ul><li>“Do we need to make an exchange? How do you know?”</li><li>“Swap ten ones for one ten. Move it to the tens.”</li><li>“Now add all the tens. Do not forget the new one.”</li></ul>
<h4>Routine</h4><p>Add the ones, check for 10 or more, exchange, add the tens, say it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count ones past 10 and exchange (14 ones = 1 ten 4 ones).</li><li>Build both numbers in the chart.</li><li>Add the ones; 10 or more? Exchange.</li><li>Add the tens, including the new ten.</li><li>Recombine and write the number sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>“5 tens 13 ones = 513” (Tiny):</b> “13 ones is 1 ten and 3 ones. Exchange.”</li><li><b>Forgets the new ten:</b> “You made a new ten. Count it with the tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A moves the cubes and says “10 or more?”, partner B makes the exchange; swap.</p>
<h4>Watch for</h4><ul><li><b>Never exchanges:</b> “Ten or more ones? Then swap for a ten.”</li><li><b>Predicting from the tens:</b> only the ones decide.</li></ul>
<h4>If stuck</h4><p>Use a ten frame for the ones: when it is full, swap it for a rod.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a Tens / Ones chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add ones, exchange, add tens, recombine. Leave the ★★★ missing digits until the exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>35 + 26: 11 ones = 1 ten 1 one, 61. Shows: adds ones, exchanges, recombines.</li><li>43 + 21 no, 27 + 35 yes. Shows: predicts the exchange from the ones.</li></ul>
<h4>Show call</h4><p>True or false: “37 + 25 = 62.” Show the exchange. (True: 7 + 5 = 12 ones, exchange, 6 tens 2 ones.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ ones = 1 ten and ___ ones, so I exchange.” “I need an exchange because the ones make 10 or more.”</p><h4>Support</h4><p>Base 10, a Tens / Ones chart and a ten frame on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Add ones past 10.", say="“5 + 5 = 10, and 1 more is 11.”",
        ell="Frame: “5 and 6 make ___.” Choral, then partners.",
        tier2="Use a ten frame: fill it, then the extra one.",
        watch="Answering 10 or 12 by miscounting. Response: “Make 10 first: 5 + 5, then 1 more.”"),
    _gd(point="A teen number is 1 ten and some ones.", say="“14 is 1 ten and how many ones?”",
        ell="Point to the full row of 10 and say “one ten”. Frame: “14 is ___ ten and ___ ones.”",
        tier2="Count 14 cubes, swap 10 for a rod.",
        watch="Writing 14 ones and 0 tens, or 4 tens. Response: “Find the 10. That is 1 ten. What is left?”",
        stuck="Gate: if 10 ones = 1 ten is not secure, rehearse the swap with real cubes and rods before the lesson."),
    _gd(point="Add two 2-digit numbers with no exchange.", say="“Ones first, then tens.”",
        ell="Point to the ones digits, then the tens digits. Frame: “5 ones + 1 one = ___ ones.”",
        tier2="Build 35 and 21 with base 10 and push them together.",
        watch="Adding a ten to a one (35 + 21 = 47). Response: “Ones with ones, tens with tens.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: exchange, ones, tens.", point="When the ones make 10 or more, exchange 10 ones for 1 ten.",
                       ell="Pre-teach 3 words only: exchange, ones, tens. Act out “exchange”: give 10 cubes, get 1 rod back.",
                       student="“___ ones = 1 ten and ___ ones, so I exchange.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: physically swap 10 cubes for a rod in the chart before any writing. Keep the new ten in view.")
for p, g in zip(L["ido"], [
    _gd(point="10 ones or more can be exchanged for 1 ten.", say="“14 ones. Is that 10 or more? Then I exchange.”", student="“14 ones = 1 ten and 4 ones.”",
        ell="Act out “exchange”: hand over 10 cubes, take back 1 rod. Students echo “exchange”.",
        tier2="Fill a ten frame with cubes; the full frame becomes a rod.",
        watch="Ringing the wrong number of cubes. Response: “Count to 10 as you ring. Exactly 10.”"),
    _gd(point="Add ones, exchange, add the tens with the new ten.", say="“Now add all the tens. Do not forget the new one.”", student="“12 ones = 1 ten and 2 ones. 8 tens and 2 ones is 82.”",
        ell="Point to “ones” then “tens” on the chart as you think aloud; students say the stem with you.",
        tier2="Move the new rod physically into the tens column before counting the tens.",
        watch="Forgetting the exchanged ten (answer 72). Response: “You made a new ten. Count it with the tens.”"),
    _gd(point="The ones place holds 9 or less.", say="“Can we write 13 in the ones?”", student="“Tiny is wrong. 13 ones is 1 ten and 3 ones. 63.”",
        ell="Pre-teach “correct” and “wrong” with thumbs up and down. Frame: “Tiny is ___ because…”",
        tier2="Forced choice: “Is it 513 or 63?” Then build it to check.",
        watch="Writing 513: “13 ones is 1 ten and 3 ones. Exchange.”", reveals="Whether students see why the exchange must happen."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Decide: exchange or not?", say="“Do I need to make an exchange?”",
        ell="Partner A says “10 or more?”, partner B answers with the stem.",
        tier2="Put the ones on a ten frame first; when it is full, swap it for a rod.",
        watch="Leaving 12 cubes in the ones. Response: “12 is more than 10. Swap 10 cubes for a rod.”"),
    _gd(point="Only the ones tell you if an exchange is needed.", say="“Look at the ones. Do they make 10 or more?”", student="“I need an exchange because the ones make 10 or more.”",
        ell="Thumbs up for yes, down for no, then say the stem with a partner.",
        tier2="Cover the tens digits with a finger.",
        watch="Looking at the tens to decide. Response: “Cover the tens. Only the ones decide.”"),
    _gd(point="Predict the exchange before you calculate.", say="“How does Kim know before working it out?”", student="“8 + 9 is more than 10, so I exchange.”",
        ell="Pre-teach “How does Kim know?”. Frame: “Kim knows because ___ + ___ is more than 10.”",
        tier2="Give a ten frame: put 8, then add 9 to see it overflow.",
        watch="Answering 317 (no exchange). Response: “17 ones is 1 ten and 7 ones. Exchange.”"),
    _gd(point="Ones that make exactly 10 leave 0 ones.", say="“10 ones is exactly 1 ten. How many ones are left?”",
        ell="Frame: “7 + 3 = 10 ones. That is 1 ten and 0 ones.”",
        tier2="Build both parts, push the 10 ones onto a ten frame and swap for a rod.",
        watch="Writing 710 or 70: “7 tens + 1 new ten = 8 tens.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Exchange 10 ones for 1 ten.",
        steps="1. Count the ones: 12. 2. Ring 10 ones: that is 1 ten. 3. Count the ones left: 2.",
        tell="“Look for 10 ones. Ring them and they become 1 ten.”",
        ell="Frame: “12 ones = ___ ten and ___ ones.” Say it to a partner.",
        tier2="Ring 10 cubes on the picture first.",
        watch="Writing 12 tens. Response: “Ring 10. Only one ten. How many cubes are not ringed?”"),
    _gd(point="Full addition with one exchange.",
        steps="1. Add the ones: 7 + 5 = 12. 2. Exchange: 1 ten and 2 ones. 3. Add the tens with the new ten: 4 + 1 + 1 = 6. 4. Write 62.",
        tell="“Ones first. If you exchange, do not forget the new ten.”",
        ell="Frame: “12 ones = 1 ten and 2 ones, so I exchange.”",
        tier2="Build 47 and 15 with rods and cubes; physically swap 10 cubes for a rod.",
        watch="Forgetting the new ten (52). Response: “Did you count the ten you made?”"),
    _gd(point="Add with an exchange, numbers only.",
        steps="1. Add the ones. 2. 10 or more? Exchange 10 ones for 1 ten. 3. Add the tens with the new ten. 4. Write the total.",
        tell="“All three need an exchange. Check the ones each time.”",
        ell="Partners say the stem for each one before writing: “___ ones = 1 ten and ___ ones.”",
        tier2="Build each one with base 10 first. Do one at a time; cover the others.",
        watch="Writing 411 for 22 + 19. Response: “11 ones is 1 ten and 1 one. 4 tens and 1 one.”"),
    _gd(point="★★ Tiny forgot to exchange.", student="“Tiny did not exchange. 11 ones is 1 ten and 1 one. 41.”",
        steps="1. Add the ones: 6 + 5 = 11. 2. Exchange: 1 ten and 1 one. 3. Add the tens: 2 + 1 + 1 = 4. 4. Say what Tiny did wrong.",
        tell="“Look at Tiny's answer: can the ones be 11?”",
        ell="Pre-teach “mistake”. Frame: “Tiny's mistake is ___.”",
        tier2="Build 26 + 15 and count 11 cubes; forced choice “311 or 41?”",
        watch="Agreeing with Tiny. Response: “Can we have 11 in the ones place? What do we do?”",
        reveals="Understands why the exchange happens."),
    _gd(point="★★ Spot the pattern.",
        steps="1. Work out each addition with an exchange. 2. Compare the answers in pairs. 3. Say what is the same.",
        tell="“Look at the ones digits in each pair. What is swapped?”",
        ell="Pre-teach “notice”. Frame: “I notice ___ and ___ have the same total.”",
        tier2="Do the first pair only with base 10; then compare.",
        watch="Working them out without looking at what is the same. Response: “Look at 16 + 47 and 46 + 17. What swapped?”",
        reveals="Ones digits swapped give the same total."),
    _gd(point="★★ Predict the exchange from the ones.",
        steps="1. Cover the tens. 2. Add the ones digits. 3. 10 or more? Circle yes. Less than 10? Circle no.",
        tell="“Only look at the ones. You do not need the answer.”",
        ell="Frame: “Yes, because ___ + ___ is 10 or more.” or “No, because…”",
        tier2="Give a ten frame and counters to add the ones digits.",
        watch="Looking at the tens to decide. Response: “Cover the tens with your finger. Add the ones.”"),
    _gd(point="★★★ The ones make 12, so 1 ten is exchanged; the tens must make 5.",
        steps="1. Add the ones: 9 + 3 = 12, so exchange 1 ten. 2. 62 has 6 tens, so the other tens make 5. 3. Find two digits that make 5.",
        tell="“Look out: the exchange gives 1 extra ten.”",
        ell="Pre-teach “missing digit”. Frame: “The tens could be ___ and ___.”",
        tier2="Give base 10: build 62, then try 1 rod and 4 rods with 9 and 3 cubes.",
        watch="Choosing tens that make 6 (69 + 3 style). Response: “Do not forget the ten from the exchange.”",
        reveals="Reasons with the exchange. Skip if overloaded."),
    _gd(point="★★★ An exchange makes it work.",
        steps="1. 4 tens + 2 tens = 6 tens. 2. The answer has 7 tens, so we need an exchange. 3. Pick a ones digit that makes 10 or more with 6.",
        tell="“Think: where can the extra ten come from?”",
        ell="Pre-teach “agree”. Frame: “I do not agree because 46 + 2___ = 7___.”",
        tier2="Build 46 + 27 with base 10 and count the tens after exchanging.",
        watch="Agreeing because 4 + 2 = 6, not 7. Response: “Can the ones make an extra ten?”",
        reveals="Uses the exchange to reason: the ones digit must be 4 or more. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add ones, exchange, recombine.",
        ell="Frame: “11 ones = 1 ten and 1 one, so I exchange.”",
        tier2="Base 10 and a Tens / Ones chart on the table.",
        watch="Writing 511 or 51. Response: “Did you exchange? Did you count the new ten?”",
        reveals="11 ones = 1 ten 1 one; 35 + 26 = 61."),
    _gd(point="Predict the exchange from the ones.",
        ell="Give the frame: “I know because the ones make ___.”",
        tier2="Allow a ten frame to add the ones digits; they may say the reason to an adult.",
        watch="Using the tens to decide. Response: “Which digits decide? Only the ones.”",
        reveals="No for 43 + 21, yes for 27 + 35. Students who look at the tens need the ten frame routine again."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb02): spaced warm-up, student lines, tools, the WHY in the notes ----------
from defs._yb02 import upall, W, calc as _calc, picks as _picks
L["student_intro"] = "In this lesson we will add two 2-digit numbers. When the ones make 10 or more, we exchange 10 ones for 1 ten."
L["warm4"] = [
    W(_calc("12 − 4"), "8", "12 − 4 = ___", "Subtract", "fluency", calc=True),
    W(f'Circle the number with 6 tens and 3 ones.{_picks(36, 63, 603)}', "63", "Circle 6 tens and 3 ones: 36, 63, 603.", "Place value", "last month"),
    W(f'Circle the shape with 4 corners.<div class="vis">{svg.shapes_row()}</div>', "the square", "Circle the shape with 4 corners.", "Shapes", "last term"),
    W(_calc("57 + 30"), "87", "57 + 30 = ___", "Add", "last week", calc=True),
]
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
TF = lambda a, b: {"k": "tenframe", "count": a, "count2": b}
upall(L, {
    "prereq": [
        dict(intro="In this problem we add 5 and 6.", tools=[TF(10, 1)], steps=["5 + 5 = 10.", "1 more is 11."]),
        dict(intro="In this problem we find the ten in 14.", tools=[{"k": "bundles", "tens": 1, "ones": 4}], steps=["Find the full row of 10.", "That is 1 ten.", "4 ones are left."]),
        dict(intro="In this problem we add 35 and 21.", tools=[PV(56)], steps=["Ones: 5 + 1 = 6.", "Tens: 3 + 2 = 5.", "Write 56."]),
    ],
    "ido": [
        dict(intro="In this problem we exchange 10 ones for 1 ten.", tools=[PV(14), TF(10, 4)],
             steps=["Count the ones: 14.", "Ring 10 ones.", "Swap them for 1 ten.", "Say: “14 ones = 1 ten and 4 ones.”"],
             say="“10 ones are the same amount as 1 ten, so we can swap them. The number does not change.”"),
        dict(intro="In this problem we add 45 and 37.", tools=[PV(82), {"k": "bundles", "tens": 7, "ones": 12}],
             steps=["Ones: 5 + 7 = 12.", "12 is 10 or more: exchange.", "Tens: 4 + 3 + 1 = 8.", "Write 82."],
             point="Add the ones first: they can make a new ten. The new ten joins the tens."),
        dict(intro="In this problem we check Tiny's answer, 513.", tools=[PV(63)],
             steps=["Ones: 7 + 6 = 13.", "13 ones = 1 ten and 3 ones.", "Tens: 2 + 3 + 1 = 6.", "27 + 36 = 63, not 513."]),
    ],
    "wedo": [
        dict(intro="In this problem we add 38 and 24.", tools=[PV(62)], steps=["Ones: 8 + 4 = 12.", "Exchange: 1 ten and 2 ones.", "Tens: 3 + 2 + 1 = 6.", "Write 62."]),
        dict(intro="In this problem we decide: exchange or not?", tools=[TF(10, 3)], steps=["Cover the tens.", "Add the ones.", "10 or more? Yes. Less? No."],
             point="Only the ones can make a new ten, so only the ones decide."),
        dict(intro="In this problem we see how Kim knows.", tools=[TF(10, 7), PV(47)], steps=["Ones: 8 + 9 = 17.", "17 is more than 10: exchange.", "Tens: 2 + 1 + 1 = 4.", "Write 47."]),
        dict(intro="In this problem the ones make exactly 10.", tools=[{"k": "partwhole", "whole": "?", "parts": [37, 43]}, PV(80)],
             steps=["Ones: 7 + 3 = 10.", "Exchange: 1 ten and 0 ones.", "Tens: 3 + 4 + 1 = 8.", "Write 80."]),
    ],
    "youdo": [
        dict(intro="In this problem we exchange 12 ones.", tools=[TF(10, 2)]),
        dict(intro="In this problem we add 47 and 15.", tools=[PV(62)]),
        dict(intro="In this problem we add three times, with an exchange each time.", tools=[PV(51)]),
        dict(intro="In this problem we find Tiny's mistake.", tools=[PV(41)]),
        dict(intro="In this problem we look for a pattern.", tools=[PV(63)]),
        dict(intro="In this problem we decide: exchange or not?", tools=[TF(10, 4)]),
        dict(intro="In this problem we find missing digits.", tools=[PV(62)]),
        dict(intro="In this problem we check what Tiny says.", tools=[PV(73)]),
    ],
    "exit": [
        dict(intro="In this problem we add 35 and 26.", steps=["Ones: 5 + 6 = 11.", "Exchange: 1 ten and 1 one.", "Tens: 3 + 2 + 1 = 6.", "Write 61."]),
        dict(intro="In this problem we decide: exchange or not?", steps=["Add the ones.", "10 or more: yes.", "Say why."]),
    ],
})
