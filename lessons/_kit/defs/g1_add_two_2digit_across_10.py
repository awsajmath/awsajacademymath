"""G1 · Add two 2-digit numbers (across a 10).
Sources: WRM Y2 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 in a Tens / Ones chart,
with a dashed ring around the 10 ones that are exchanged for 1 ten."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._g1_add_sub import to_chart, place, ns, eq, fit, yn_line
from defs._yb02 import calc, pad_right
from defs._yb20 import vcol  # noqa: E402
TC = lambda rows, **k: pad_right(to_chart(rows, **k), 30)

EXCH = eq("{S} ones = 1 ten {S} ones")

L = dict(
    id="G1_Add_two_2digit_across_10", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "tenframe", "numberline"],
    grade="Grade 1",
    title="Add two 2-digit numbers (across a 10)",
    ican="I can add two 2-digit numbers and exchange 10 ones for 1 ten.",
    ccss="1.NBT.C.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 16",
    warm_domains=["Place value", "Time", "Length", "Shapes"],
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
        dict(q=f'Write 14 as tens and ones. <div class="vis">{svg.dots(14, 5)}</div><p class="frame">{SBOX} ten</p><p class="frame">{SBOX} ones</p>', a="1 ten 4 ones", slide="14 = ___ ten ___ ones"),
        dict(q='<p class="big">35 + 21 =</p>', calc=True, a="56", slide="35 + 21 = ___"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 10 ones for 1 ten"), ("ones", "single cubes"), ("tens", "rods worth 10")],
        svg=to_chart([(5, 11)], ring=[0], s=16, cs=26),
        rule="36 + 25: 5 tens and 11 ones. Add the ones. 10 ones or more? Exchange 10 ones for 1 ten. Then add the tens: 61.",
        stem="___ ones = 1 ten and ___ ones, so I exchange.",
    ),
    ido=[
        dict(prompt="14 ones. Make an exchange.", svg=to_chart([(0, 14)], ring=[0], s=16, cs=26),
             work=eq("{B} ten {B} ones"), a="1 ten and 4 ones",
             notes="DO: Put 5 cubes and 9 cubes together. SAY: '14 ones. That is 10 or more, so I can exchange.' Ring 10 cubes, swap them for 1 rod. '14 ones = 1 ten and 4 ones.' ASK: 'How do you know when to exchange?' (10 ones or more)."),
        dict(prompt="Use base 10. Find 45 + 37.", svg=TC([(4, 5), (3, 7)], s=16, cs=24),
             work=eq("5 + 7 = {B} ones") + eq("45 + 37 = {B}"), a="12 ones = 1 ten 2 ones · 82",
             notes="THINK ALOUD: 'Ones first. 5 ones + 7 ones = 12 ones. 12 is more than 10, so I exchange: 1 ten and 2 ones.' Move the new rod to the tens. 'Now the tens: 4 tens + 3 tens + 1 ten = 8 tens. 8 tens and 2 ones is 82.'"),
    ],
    wedo=[
        dict(prompt="Use base 10. Find 38 + 24.", svg=TC([(3, 8), (2, 4)], s=16, cs=24), work=eq("38 + 24 = {B}"),
             a="12 ones = 1 ten 2 ones · 62",
             notes="ASK: 'Do I need to make an exchange?' Partners: one moves the cubes, one says the stem. Then add the tens, with the new ten."),
        dict(prompt="Look at the ones. Circle Yes or No for an exchange.", work=yn_line("52 + 34") + yn_line("27 + 46"),
             a="No (6 ones) · Yes (13 ones)",
             notes="SAY: 'Only look at the ones. Do they make 10 or more?' Thumbs up for yes, down for no. Cold call: 'How do you know?'"),
        dict(prompt="Khadija says: “I need an exchange.” Explain how Khadija knows. Find 28 + 19.", svg=TC([(2, 8), (1, 9)], s=16, cs=24),
             work=eq("8 + 9 = {B}") + eq("28 + 19 = {B}"), a="8 + 9 = 17, more than 10 · 47",
             notes="ASK: 'Khadija did not work it out yet. How did Khadija know?' (8 + 9 is more than 10.) Then work it out: 17 ones = 1 ten 7 ones, 2 + 1 + 1 = 4 tens, 47."),
        dict(prompt="Add. Write the answer under the line.", svg=vcol("36", "27", "+", heads="TO").replace("<svg ", '<svg data-write="1" ', 1), work="",
             a="63. 6 + 7 = 13 ones: 1 ten and 3 ones. 3 + 2 + 1 = 6 tens.",
             notes="SAY: 'Tens under tens, ones under ones. Ones first: 6 + 7 = 13. That is 1 ten and 3 ones: write 3 ones, the new ten joins the tens. Tens: 3 + 2 + 1 = 6.' Tests write sums this way."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the ones. Exchange 10 ones.", svg=to_chart([(0, 12)], s=16, cs=26), work=eq("{B} ten") + eq("{B} ones"), a="1 ten and 2 ones"),
        dict(stars=1, prompt="Use base 10. Find 47 + 15.", svg=TC([(4, 7), (1, 5)], s=16, cs=24), work=eq("47 + 15 = {B}"),
             a="12 ones = 1 ten 2 ones · 62"),
        dict(stars=1, prompt="", work=calc("18 + 64"), calc=True, a="82"),
        dict(stars=2, prompt="Tamim says 26 + 15 = 311. Find the mistake.", svg=TC([(2, 6), (1, 5)], s=16, cs=24), work=eq("26 + 15 = {B}"),
             a="Tamim did not exchange: 3 tens 11 ones = 4 tens 1 one. 26 + 15 = 41"),
        dict(stars=2, prompt="Find both answers. Explain what you notice.", work=eq("16 + 47 = {B}") + eq("46 + 17 = {B}"),
             a="63 · 63. Swapping the ones digits gives the same total."),
        dict(stars=2, prompt="Add. Write the answer under the line.", svg=svg.side_by_side(vcol("28", "6", "+", heads="TO"), vcol("34", "50", "+", heads="TO"), gap=50).replace("<svg ", '<svg data-write="1" ', 1), work="",
             a="34 · 84"),
        dict(stars=3, wide=True, work_grid=True, prompt="Find the missing digits.", work=eq("{S}9 + {S}3 = 62"),
             a="19 + 43, 29 + 33, 39 + 23 or 49 + 13 (the tens make 5, plus the exchanged ten)"),
        dict(stars=3, prompt="Reem says 46 + 2_ = 7_ will not work. Circle Yes if you agree, No if not.", work=yes_no() + eq("46 + 2{S} = 7{S}"),
             a="No. Use an exchange: e.g. 46 + 27 = 73 (any ones digit 4 to 9)"),
    ],
    exit=[
        dict(prompt="Use base 10. Find 35 + 26.", svg=TC([(3, 5), (2, 6)], s=14, cs=22),
             work=eq("35 + 26 = {B}"), a="11 ones = 1 ten 1 one · 61"),
        dict(wide=True, prompt="Look at the ones. Circle Yes or No for an exchange.", work=yn_line("43 + 21") + yn_line("27 + 35"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), place value, shapes, add within 20.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add ones across 10: 5 + 6 = 11.</li><li>14 = 1 ten and 4 ones.</li><li>Add without an exchange: 35 + 21 = 56.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 ones = 1 ten is not secure, stop and rehearse the exchange physically (count 10 cubes, swap for a rod) before any addition. The whole step depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 10 ones for 1 ten</li><li><b>ones</b> = single cubes</li><li><b>tens</b> = rods worth 10</li></ul>
<h4>Teacher words</h4><ul><li>“Do we need to make an exchange? How do you know?”</li><li>“Swap ten ones for one ten. Move it to the tens.”</li><li>“Now add all the tens. Do not forget the new one.”</li></ul>
<h4>Routine</h4><p>Add the ones, check for 10 or more, exchange, add the tens, say it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count ones past 10 and exchange (14 ones = 1 ten 4 ones).</li><li>Build both numbers in the chart.</li><li>Add the ones; 10 or more? Exchange.</li><li>Add the tens, including the new ten.</li><li>Write the number sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>“5 tens 13 ones = 513” (Reem):</b> “13 ones is 1 ten and 3 ones. Exchange.”</li><li><b>Forgets the new ten:</b> “You made a new ten. Count it with the tens.”</li></ul>""",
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
    _gd(point="Predict the exchange before you calculate.", say="“How does Khadija know before working it out?”", student="“8 + 9 is more than 10, so I exchange.”",
        ell="Pre-teach “How does Khadija know?”. Frame: “Khadija knows because ___ + ___ is more than 10.”",
        tier2="Give a ten frame: put 8, then add 9 to see it overflow.",
        watch="Answering 317 (no exchange). Response: “17 ones is 1 ten and 7 ones. Exchange.”"),
    _gd(point="Ones that make exactly 10 leave 0 ones.", say="“10 ones is exactly 1 ten. How many ones are left?”",
        ell="Frame: “7 + 3 = 10 ones. That is 1 ten.”",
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
    _gd(point="Add with an exchange, numbers only: the ones make 12, so 1 new ten joins the tens.",
        steps="1. Add the ones: 8 + 4 = 12. 2. Exchange: 1 ten and 2 ones. 3. Add the tens with the new ten: 1 + 6 + 1 = 8. 4. Write 82.",
        tell="“Write the ones under the ones on the grid. Check: did the ones make 10 or more?”",
        ell="Say the stem before writing: “12 ones = 1 ten and 2 ones.”",
        tier2="Build 18 and 64 with base 10 first.",
        watch="Writing 712. Response: “12 ones is 1 ten and 2 ones. Exchange.”"),
    _gd(point="★★ Tamim forgot to exchange.", student="“Tamim did not exchange. 11 ones is 1 ten and 1 one. 41.”",
        steps="1. Add the ones: 6 + 5 = 11. 2. Exchange: 1 ten and 1 one. 3. Add the tens: 2 + 1 + 1 = 4. 4. Say what Tamim did wrong.",
        tell="“Look at Tamim's answer: can the ones be 11?”",
        ell="Pre-teach “mistake”. Frame: “Tamim's mistake is ___.”",
        tier2="Build 26 + 15 and count 11 cubes; forced choice “311 or 41?”",
        watch="Agreeing with Tamim. Response: “Can we have 11 in the ones place? What do we do?”",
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
    W(_calc("7 + 6"), "13", "7 + 6 = ___", "Add", "last week", calc=True),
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
    ],
    "wedo": [
        dict(intro="In this problem we add 38 and 24.", tools=[PV(62)], steps=["Ones: 8 + 4 = 12.", "Exchange: 1 ten and 2 ones.", "Tens: 3 + 2 + 1 = 6.", "Write 62."]),
        dict(intro="In this problem we decide: exchange or not?", tools=[TF(10, 3)], steps=["Cover the tens.", "Add the ones.", "10 or more? Yes. Less? No."],
             point="Only the ones can make a new ten, so only the ones decide."),
        dict(intro="In this problem we see how Khadija knows.", tools=[TF(10, 7), PV(47)], steps=["Ones: 8 + 9 = 17.", "17 is more than 10: exchange.", "Tens: 2 + 1 + 1 = 4.", "Write 47."]),
        dict(intro="In this problem the ones make exactly 10.", tools=[{"k": "partwhole", "whole": "?", "parts": [37, 43]}, PV(80)],
             steps=["Ones: 7 + 3 = 10.", "Exchange: 1 ten.", "Tens: 3 + 4 + 1 = 8.", "Write 80."]),
    ],
    "youdo": [
        dict(intro="In this problem we exchange 12 ones.", tools=[TF(10, 2)]),
        dict(intro="In this problem we add 47 and 15.", tools=[PV(62)]),
        dict(intro="In this problem we add 18 and 64.", tools=[PV(82)]),
        dict(intro="In this problem we find Tamim's mistake.", tools=[PV(41)]),
        dict(intro="In this problem we look for a pattern.", tools=[PV(63)]),
        dict(intro="In this problem we decide: exchange or not?", tools=[TF(10, 4)]),
        dict(intro="In this problem we find missing digits.", tools=[PV(62)]),
        dict(intro="In this problem we check what Reem says.", tools=[PV(73)]),
    ],
    "exit": [
        dict(intro="In this problem we add 35 and 26.", steps=["Ones: 5 + 6 = 11.", "Exchange: 1 ten and 1 one.", "Tens: 3 + 2 + 1 = 6.", "Write 61."]),
        dict(intro="In this problem we decide: exchange or not?", steps=["Add the ones.", "10 or more: yes.", "Less than 10: no."]),
    ],
})

# CCSS NBT Q7 (column format): the two new column problems get their own notes
L["wedo"][3]["guide"] = _gd(intro="In this problem we add 36 + 27 in columns. Tests write sums this way.",
    steps=["Tens under tens, ones under ones.", "Ones: 6 + 7 = 13: 1 ten and 3 ones. Write 3.", "Tens: 3 + 2 + 1 new ten = 6. Write 6.", "36 + 27 = 63."],
    tools=[{"k": "column", "op": "+", "a": 36, "b": 27}, {"k": "bundles", "tens": 3, "ones": 6}],
    point="The column is the same exchange: 13 ones is 1 ten and 3 ones, and the new ten is added with the tens.",
    say="“Ones first. 13 ones: 1 ten and 3 ones.”", student="“6 + 7 = 13. I write 3 ones and exchange 1 ten.”",
    ell="Point to the T and O heads: “tens”, “ones”. Partners say the frame.", tier2="Build 36 and 27 with base 10 on a T | O mat, exchange, then write.",
    watch="Writing 513 (no exchange). Response: “13 ones is 1 ten and 3 ones. Where does the ten go?”")
L["youdo"][5]["guide"] = _gd(intro="In this problem we add in columns: 28 + 6 and 34 + 50.",
    steps=["1. Ones first: 8 + 6 = 14. Exchange: write 4, 1 new ten.", "2. Tens: 2 + 1 = 3. 28 + 6 = 34.", "3. 34 + 50: ones 4 + 0 = 4. Tens 3 + 5 = 8. 84."],
    tools=[{"k": "column", "op": "+", "a": 28, "b": 6}, {"k": "column", "op": "+", "a": 34, "b": 50}],
    point="★★ Assessment format: column addition. Only the ones can make a new ten; 50 adds 5 tens and no ones.",
    tell="“Ones first. Exchange only if the ones make 10 or more.”", ell="Frame: “___ ones = 1 ten and ___ ones.”",
    tier2="Build each with base 10 before writing.", watch="34 + 50 = 39 (put the 5 in the ones). Response: “50 is 5 tens. Which column?”")


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): tools with the problem's own numbers, support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


B = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
COLT = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b}


def _add(a, b):
    o = a % 10 + b % 10; t = a // 10 + b // 10
    ex = o >= 10
    return dict(concrete=[f"Build {a} and {b} with rods and cubes on a tens and ones mat.", f"Push the ones together: {o} ones." + (" Swap 10 cubes for 1 rod." if ex else ""),
                          f"Count the rods in 10s, then the cubes: {a + b}."],
                visual=[f"Sketch {a} and {b} as sticks and dots.", ("Ring 10 dots and draw them as 1 new stick." if ex else "No 10 ones to ring."), f"Count: {t + (1 if ex else 0)} tens and {o % 10} ones."],
                say=(f"“{o} ones is 1 ten and {o - 10} ones. The new ten joins the tens.”" if ex else f"“{o} ones is less than 10, so no exchange.”"),
                tools=[B(a), B(b), COLT(a, b)])


_settools(L["prereq"][0], [TF(5, 6), {"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 10, "+5"], [10, 11, "+1"]]}])
_sup(L["prereq"][0], concrete=["Put 5 and 6 counters on two ten frames.", "Move 5 to fill the first frame.", "10 and 1 is 11."], visual=["Draw a number line 0 to 12.", "Jump 5 to 10, then 1 more."],
     say="“Make 10 first: 5 + 5 = 10, then 1 more.”", tools=[TF(5, 6), {"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 10, "+5"], [10, 11, "+1"]]}])
_sup(L["prereq"][1], concrete=["Count 14 cubes.", "Snap 10 into a tower: 1 ten.", "4 cubes are left: 4 ones."], visual=["Draw 14 dots in rows of 5.", "Ring 10 dots: 1 ten. 4 dots left."],
     say="“14 is 1 ten and 4 ones.”", tools=[TF(10, 4), B(14)])
_settools(L["prereq"][2], [B(35), B(21), COLT(35, 21)])
_sup(L["prereq"][2], **_add(35, 21))
_settools(L["ido"][0], [{"k": "bundles", "tens": 0, "ones": 14}, TF(10, 4)])
_sup(L["ido"][0], concrete=["Count 14 cubes onto two ten frames.", "The full frame is 10: swap it for a rod.", "1 ten and 4 ones."], visual=["Draw 14 cubes.", "Ring exactly 10. Draw a rod for them."],
     say="“10 ones are the same as 1 ten.”", tools=[{"k": "bundles", "tens": 0, "ones": 14}, TF(10, 4)])
_settools(L["ido"][1], [B(45), B(37), COLT(45, 37)])
_sup(L["ido"][1], **_add(45, 37))
_settools(L["wedo"][0], [B(38), B(24), COLT(38, 24)])
_sup(L["wedo"][0], **_add(38, 24))
_settools(L["wedo"][1], [TF(2, 4), TF(7, 6)])
_sup(L["wedo"][1], concrete=["Put the ones on a ten frame: 2 and 4 is 6. Not full: no exchange.", "7 and 6 is 13: the frame overflows. Exchange."],
     visual=["Cover the tens with a finger.", "Add the ones digits. 10 or more: yes."], say="“Only the ones can make a new ten.”", tools=[TF(2, 4), TF(7, 6)])
_settools(L["wedo"][2], [B(28), B(19), TF(8, 9), COLT(28, 19)])
_sup(L["wedo"][2], **_add(28, 19))
_sup(L["wedo"][3], **_add(36, 27))
_settools(L["youdo"][0], [{"k": "bundles", "tens": 0, "ones": 12}, TF(10, 2)])
_sup(L["youdo"][0], concrete=["Count 12 cubes onto ten frames.", "Swap the full frame for a rod.", "1 ten and 2 ones."], visual=["Ring 10 of the cubes.", "Write 1 ten, then count the rest: 2 ones."],
     say="“10 ones make 1 ten.”", tools=[{"k": "bundles", "tens": 0, "ones": 12}, TF(10, 2)])
_settools(L["youdo"][1], [B(47), B(15), COLT(47, 15)])
_sup(L["youdo"][1], **_add(47, 15))
_settools(L["youdo"][2], [B(18), B(64), COLT(18, 64)])
_sup(L["youdo"][2], **_add(18, 64))
_settools(L["youdo"][3], [B(26), B(15), COLT(26, 15)])
_sup(L["youdo"][3], **_add(26, 15))
_settools(L["youdo"][4], [COLT(16, 47), COLT(46, 17)])
_sup(L["youdo"][4], concrete=["Build 16 + 47 and 46 + 17 with base 10.", "Count each: 6 rods and 3 cubes both times."], visual=["Write both as tens and ones.", "1 + 4 tens and 6 + 7 ones; 4 + 1 tens and 6 + 7 ones."],
     say="“Same tens, same ones, so the same total: 63.”", tools=[COLT(16, 47), COLT(46, 17), B(63)])
_sup(L["youdo"][5], **_add(28, 6))
_settools(L["youdo"][6], [{"k": "column", "op": "+", "a": "?9", "b": "?3"}, B(62)])
_sup(L["youdo"][6], concrete=["Build 62 with 6 rods and 2 cubes.", "Put out 9 cubes and 3 cubes: 12 ones, 1 new ten.", "The other 5 rods split into two numbers: 1 and 4, 2 and 3 ..."],
     visual=["Draw the column. Ones: 9 + 3 = 12.", "Write 1 small ten. The tens must make 5 more."], say="“The ones give 1 ten, so the tens make 5.”",
     tools=[B(62), TF(9, 3), COLT(19, 43)])
_settools(L["youdo"][7], [B(46), COLT(46, 27)])
_sup(L["youdo"][7], concrete=["Build 46 and 2 rods.", "Add cubes to the 6 until you make a new ten (4 or more).", "Now there are 7 tens."], visual=["Draw the column 46 + 2?.", "Try 7 in the ones: 6 + 7 = 13, 1 new ten: 73."],
     say="“An exchange gives the extra ten, so it works.”", tools=[B(46), COLT(46, 27)])
_settools(L["exit"][0], [B(35), B(26), COLT(35, 26)])
_sup(L["exit"][0], **_add(35, 26))
_settools(L["exit"][1], [TF(3, 1), TF(7, 5)])
_sup(L["exit"][1], concrete=["Put the ones on a ten frame: 3 and 1 is 4. No exchange.", "7 and 5 is 12: exchange."], visual=["Cover the tens.", "Add the ones digits. 10 or more: yes."],
     say="“Only the ones decide.”", tools=[TF(3, 1), TF(7, 5)])

L["warm4_guides"] = [
    _gd(intro="In this box we take 4 from 12.", steps=["Show 12: a full ten frame and 2.", "Take away 2, then 2 more.", "Write 8."], point="12 − 4: take 2 to get to 10, then 2 more.",
        ell="Frame: “12 − 4 = ___.”", tier2="Use two ten frames.", watch="Writing 16 (added). Response: “Take away means fewer.”",
        tools=[TF(10, 2), {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}],
        support=dict(concrete=["Put 12 counters on two ten frames.", "Take 2 off the small frame, then 2 off the full one.", "Count: 8."], visual=["Draw a number line 0 to 12.", "Jump back 2 to 10, then 2 to 8."],
                     say="“4 is 2 and 2. Back to 10, then 2 more.”", tools=[TF(10, 2), {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}])),
    _gd(intro="In this box we find 6 tens and 3 ones.", steps=["6 tens is 60.", "3 ones is 3.", "Circle 63."], point="Tens digit first, then the ones digit.",
        ell="Frame: “6 tens and 3 ones is ___.”", tier2="Build it with rods and cubes.", watch="Circling 36. Response: “Which digit tells the tens?”",
        tools=[B(63), PV(63)],
        support=dict(concrete=["Build 6 rods and 3 cubes.", "Count in 10s, then on: 63."], visual=["Write 6 under T and 3 under O.", "Read it: 63."],
                     say="“6 tens and 3 ones is 63.”", tools=[B(63), PV(63)])),
    _gd(intro="In this box we find the shape with 4 corners.", steps=["Count the corners of each shape.", "The square has 4.", "Circle it."], point="A square has 4 corners and 4 sides.",
        ell="Frame: “It has ___ corners.”", tier2="Touch each corner.", watch="Circling the triangle. Response: “Count the corners: 1, 2, 3.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}],
        support=dict(concrete=["Give card shapes.", "Put a counter on each corner.", "Find the one with 4 counters."], visual=["Dot each corner on the picture.", "Count the dots."],
                     say="“4 corners: the square.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we add 7 and 6.", steps=["Show 7 on a ten frame.", "Move 3 from the 6 to make 10.", "10 and 3 is 13."], point="Make 10 first: 6 is 3 and 3.",
        ell="Frame: “7 + 6 = ___.”", tier2="Use two ten frames.", watch="Writing 12 or 14. Response: “Fill the frame first. How many are left?”",
        tools=[TF(7, 6)],
        support=dict(concrete=["Put 7 and 6 counters on two ten frames.", "Move 3 to fill the first frame.", "10 and 3 is 13."], visual=["Draw a number line 0 to 20.", "Jump 3 to 10, then 3 more."],
                     say="“Make 10. 10 and 3 is 13.”", tools=[TF(7, 6), {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 12, "parts": [4, "?"], "answer": 8}],
        [{"k": "bundles", "tens": 6, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 63}, {"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 6], "answer": 13}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 10, "+5"], [10, 11, "+1"]]}, {"k": "tenframe", "count": 5, "count2": 6}, {"k": "partwhole", "whole": "?", "parts": [5, 6], "answer": 11}],
        [{"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 14}],
        [{"k": "base10", "a": 35, "b": 21, "op": "+", "cols": ["T", "O"], "answer": 56}, {"k": "bundles", "tens": 3, "ones": 5}, {"k": "column", "op": "+", "a": 35, "b": 21}],
    ],
    "ido": [
        [{"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 0, "ones": 14}, {"k": "pvchart", "cols": ["T", "O"], "digits": 14}],
        [{"k": "base10", "a": 45, "b": 37, "op": "+", "cols": ["T", "O"], "answer": 82}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "column", "op": "+", "a": 45, "b": 37}],
    ],
    "wedo": [
        [{"k": "base10", "a": 38, "b": 24, "op": "+", "cols": ["T", "O"], "answer": 62}, {"k": "bundles", "tens": 3, "ones": 8}, {"k": "column", "op": "+", "a": 38, "b": 24}],
        [{"k": "tenframe", "count": 2, "count2": 4}, {"k": "partwhole", "whole": 6, "parts": [2, 4]}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "base10", "a": 28, "b": 19, "op": "+", "cols": ["T", "O"], "answer": 47}, {"k": "bundles", "tens": 2, "ones": 8}, {"k": "column", "op": "+", "a": 28, "b": 19}],
        [{"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 6}, {"k": "column", "op": "+", "a": 36, "b": 27}],
    ],
    "youdo": [
        [{"k": "base10", "a": 12, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 0, "ones": 12}, {"k": "pvchart", "cols": ["T", "O"], "digits": 12}],
        [{"k": "base10", "a": 47, "b": 15, "op": "+", "cols": ["T", "O"], "answer": 62}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "column", "op": "+", "a": 47, "b": 15}],
        [{"k": "base10", "a": 18, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 8}, {"k": "column", "op": "+", "a": 18, "b": 64}],
        [{"k": "base10", "a": 26, "b": 15, "op": "+", "cols": ["T", "O"], "answer": 41}, {"k": "bundles", "tens": 2, "ones": 6}, {"k": "column", "op": "+", "a": 26, "b": 15}],
        [{"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}, {"k": "column", "op": "+", "a": 16, "b": 47}],
        [{"k": "base10", "a": 28, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 8}, {"k": "column", "op": "+", "a": 28, "b": 6}],
        [{"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 2}, {"k": "column", "op": "+", "a": "?9", "b": "?3"}],
        [{"k": "base10", "a": 46, "b": 2, "op": "+", "cols": ["T", "O"], "answer": 48}, {"k": "bundles", "tens": 4, "ones": 6}, {"k": "column", "op": "+", "a": 46, "b": 27}],
    ],
    "exit": [
        [{"k": "base10", "a": 35, "b": 26, "op": "+", "cols": ["T", "O"], "answer": 61}, {"k": "bundles", "tens": 3, "ones": 5}, {"k": "column", "op": "+", "a": 35, "b": 26}],
        [{"k": "tenframe", "count": 3, "count2": 1}, {"k": "partwhole", "whole": 4, "parts": [3, 1]}, {"k": "rekenrek", "beads": 20, "show": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}),
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}),
        ({"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 5, "count2": 6}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 10, "+5"], [10, 11, "+1"]]}),
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "bundles", "tens": 1, "ones": 4}),
        ({"k": "base10", "a": 35, "b": 21, "op": "+", "cols": ["T", "O"], "answer": 56}, {"k": "bundles", "tens": 3, "ones": 5}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "bundles", "tens": 0, "ones": 14}),
        ({"k": "base10", "a": 45, "b": 37, "op": "+", "cols": ["T", "O"], "answer": 82}, {"k": "bundles", "tens": 4, "ones": 5}),
    ],
    "wedo": [
        ({"k": "base10", "a": 38, "b": 24, "op": "+", "cols": ["T", "O"], "answer": 62}, {"k": "bundles", "tens": 3, "ones": 8}),
        ({"k": "tenframe", "count": 2, "count2": 4}, {"k": "tenframe", "count": 7, "count2": 6}),
        ({"k": "base10", "a": 28, "b": 19, "op": "+", "cols": ["T", "O"], "answer": 47}, {"k": "bundles", "tens": 2, "ones": 8}),
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 6}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "bundles", "tens": 0, "ones": 12}),
        ({"k": "base10", "a": 47, "b": 15, "op": "+", "cols": ["T", "O"], "answer": 62}, {"k": "bundles", "tens": 4, "ones": 7}),
        ({"k": "base10", "a": 18, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 8}),
        ({"k": "base10", "a": 26, "b": 15, "op": "+", "cols": ["T", "O"], "answer": 41}, {"k": "bundles", "tens": 2, "ones": 6}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 16, "b": 47}),
        ({"k": "base10", "a": 28, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 8}),
        ({"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 2}),
        ({"k": "base10", "a": 46, "b": 2, "op": "+", "cols": ["T", "O"], "answer": 48}, {"k": "bundles", "tens": 4, "ones": 6}),
    ],
    "exit": [
        ({"k": "base10", "a": 35, "b": 26, "op": "+", "cols": ["T", "O"], "answer": 61}, {"k": "bundles", "tens": 3, "ones": 5}),
        ({"k": "tenframe", "count": 3, "count2": 1}, {"k": "tenframe", "count": 7, "count2": 5}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[36, 63, 603], answer=63, correct_when='Points to or taps 63: 63', tool={'k': 'bundles', 'tens': 6, 'ones': 3}),
        dict(mode='point', prompt='Point to the shape with 4 corners.', correct_when='Points to the square', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 6 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 7, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 + 6 with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'numberline', 'from': 0, 'to': 12, 'jumps': [[5, 10, '+5'], [10, 11, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ ten ... ones.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 ten ___ ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 1 and 4 (or holds up the cards): 1 ten 4 ones', tool={'k': 'base10', 'a': 14, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 35 + 21 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'base10', 'a': 35, 'b': 21, 'op': '+', 'cols': ['T', 'O'], 'answer': 56}),
    ],
    "ido": [
        dict(mode='build', prompt='Make an exchange, using base ten blocks.', correct_when='Builds it: 1 ten and 4 ones', tool={'k': 'base10', 'a': 14, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='5 + 7 = ___ ones, 45 + 37 = ___', correct_when='Says 12, 1, 2 and 82 (or holds up the cards): 12 ones = 1 ten 2 ones · 82', tool={'k': 'base10', 'a': 45, 'b': 37, 'op': '+', 'cols': ['T', 'O'], 'answer': 82}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='38 + 24 = ___', correct_when='Says 12, 1, 2 and 62 (or holds up the cards): 12 ones = 1 ten 2 ones · 62', tool={'k': 'base10', 'a': 38, 'b': 24, 'op': '+', 'cols': ['T', 'O'], 'answer': 62}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no.', choices=['yes', 'no'], answer='no', correct_when='Shows no: No (6 ones) · Yes (13 ones)', tool={'k': 'tenframe', 'count': 2, 'count2': 4}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='8 + 9 = ___, 28 + 19 = ___', correct_when='Says 8, 9, 17, 10 and 47 (or holds up the cards): 8 + 9 = 17, more than 10 · 47', tool={'k': 'base10', 'a': 28, 'b': 19, 'op': '+', 'cols': ['T', 'O'], 'answer': 47}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 after the steps: 63. 6 + 7 = 13 ones: 1 ten and 3 ones. 3 + 2 + 1 = 6 tens.', tool={'k': 'base10', 'a': 36, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ ten.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '___ ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 1 and 2 (or holds up the cards): 1 ten and 2 ones', tool={'k': 'base10', 'a': 12, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='47 + 15 = ___', correct_when='Says 12, 1, 2 and 62 (or holds up the cards): 12 ones = 1 ten 2 ones · 62', tool={'k': 'base10', 'a': 47, 'b': 15, 'op': '+', 'cols': ['T', 'O'], 'answer': 62}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[81, 82, 83], answer=82, correct_when='Shows 82 (the number cards): 82', tool={'k': 'base10', 'a': 18, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 41, 42], answer=41, correct_when='Shows 41 after the steps: Tamim did not exchange: 3 tens 11 ones = 4 tens 1 one. 26 + 15 = 41', tool={'k': 'base10', 'a': 26, 'b': 15, 'op': '+', 'cols': ['T', 'O'], 'answer': 41}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '16 + 47 = ___.', 'choices': [62, 63, 64], 'answer': 63, 'card': 'number'}, {'prompt': '46 + 17 = ___.', 'choices': [62, 63, 64], 'answer': 63, 'card': 'number'}], correct_when='Says 63 and 63 (or holds up the cards): 63 · 63. Swapping the ones digits gives the same total.', tool={'k': 'base10', 'a': 63, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [83, 84, 85], 'answer': 84, 'card': 'number'}], correct_when='Says 34 and 84 (or holds up the cards): 34 · 84', tool={'k': 'base10', 'a': 28, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ 9 + ___ 3 = 62', correct_when='Says 19 + 43, 29 + 33, 39 + 23 or 49 + 13 (the tens make 5, plus the exchanged ten) (or holds up the cards) ...', tool={'k': 'base10', 'a': 62, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Reem right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Use an exchange: e.g. 46 + 27 = 73 (any ones digit 4 to 9)', tool={'k': 'base10', 'a': 46, 'b': 2, 'op': '+', 'cols': ['T', 'O'], 'answer': 48}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='35 + 26 = ___', correct_when='Says 11, 1, 1 and 61 (or holds up the cards): 11 ones = 1 ten 1 one · 61', tool={'k': 'base10', 'a': 35, 'b': 26, 'op': '+', 'cols': ['T', 'O'], 'answer': 61}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no.', choices=['yes', 'no'], answer='no', correct_when='Shows no: No (3 + 1 = 4 ones) · Yes (7 + 5 = 12 ones)', tool={'k': 'tenframe', 'count': 3, 'count2': 1}),
    ],
})
