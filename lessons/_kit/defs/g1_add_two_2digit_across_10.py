"""G1 · Add two 2-digit numbers (across a 10).
Sources: WRM Y2 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 in a Tens / Ones chart,
with a dashed ring round the 10 ones that are exchanged for 1 ten."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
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
    warm_domains=["Number", "Bonds", "Measure", "Shapes"],
    warm=[
        dict(low=dict(q=f'Count in 10s.<p class="big">23, 33, 43, {SBOX}</p>', a="53", slide="Count in 10s: 23, 33, 43, ___"),
             high=dict(q=f'<p class="big">10 less than 71 is {SBOX}</p>', a="61", slide="10 less than 71 is ___")),
        dict(low=dict(q=f'<p class="big">7 + 3 = {SBOX}</p>', a="10", slide="7 + 3 = ___"),
             high=dict(q=f'<p class="big">8 + 7 = {SBOX}</p>', a="15", slide="8 + 7 = ___")),
        dict(low=dict(q=f'Circle the <b>shorter</b> line. <div class="vis">{svg.two_lines(True)}</div>', a="the bottom line", slide="Circle the shorter line."),
             high=dict(q=f'How many cubes long? <div class="vis">{svg.pencil_cubes(7)}</div> {SBOX} cubes', a="7 cubes", slide="How many cubes long is the pencil?")),
        dict(low=dict(q=f'Circle the <b>triangle</b>. <div class="vis">{svg.shapes_row()}</div>', a="the triangle (right)", slide="Circle the triangle."),
             high=dict(q=f'A pentagon has {SBOX} sides.', a="5", slide="A pentagon has ___ sides.")),
    ],
    prereq=[
        dict(q=f'<p class="big">5 + 6 = {SBOX}</p>', a="11", slide="5 + 6 = ___"),
        dict(q=f'What is 14? <div class="vis">{svg.dots(14, 5)}</div><p class="frame">{SBOX} ten {SBOX} ones</p>', a="1 ten 4 ones", slide="14 = ___ ten ___ ones"),
        dict(q=f'<p class="big">35 + 21 = {SBOX}</p>', a="56", slide="35 + 21 = ___"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 10 ones for 1 ten"), ("ones", "single cubes"), ("tens", "rods worth 10")],
        svg=to_chart([(3, 5), (2, 6), (5, 11)], sign=["+", "="], ring=[2]),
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
             notes="ASK: 'Kim did not work it out yet. How did she know?' (8 + 9 is more than 10). Then work it out together: 17 ones = 1 ten 7 ones, 2 + 1 + 1 = 4 tens, 47."),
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
        dict(stars=3, prompt="What could the missing digits be?", work=eq("{S}9 + {S}3 = 62") + eq("{S}9 + {S}3 = 62") + '<div class="drawbox"></div>',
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, bonds, measure, shapes.</p>""",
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
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ ones = 1 ten and ___ ones, so I exchange.” “I need an exchange because the ones make 10 or more.”</p><h4>Support</h4><p>Base 10, a Tens / Ones chart and a ten frame on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Add ones past 10.", say="“5 + 5 = 10, and 1 more is 11.”", tier2="Use a ten frame: fill it, then the extra one."),
    _gd(point="A teen number is 1 ten and some ones.", say="“14 is 1 ten and how many ones?”", tier2="Count 14 cubes, swap 10 for a rod.",
        stuck="Gate: if 10 ones = 1 ten is not secure, rehearse the swap with real cubes and rods before the lesson."),
    _gd(point="Add two 2-digit numbers with no exchange.", say="“Ones first, then tens.”", watch="Adding a ten to a one."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="When the ones make 10 or more, exchange 10 ones for 1 ten.",
                       ell="Pre-teach 3 words only: exchange, ones, tens. Act out “exchange”: give 10 cubes, get 1 rod back.",
                       student="“___ ones = 1 ten and ___ ones, so I exchange.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: physically swap 10 cubes for a rod in the chart before any writing. Keep the new ten in view.")
for p, g in zip(L["ido"], [
    _gd(point="10 ones or more can be exchanged for 1 ten.", say="“14 ones. Is that 10 or more? Then I exchange.”", student="“14 ones = 1 ten and 4 ones.”", tier2="Fill a ten frame with cubes; the full frame becomes a rod."),
    _gd(point="Add ones, exchange, add the tens with the new ten.", say="“Now add all the tens. Do not forget the new one.”", student="“12 ones = 1 ten and 2 ones. 8 tens and 2 ones is 82.”",
        watch="Forgetting the exchanged ten (answer 72)."),
    _gd(point="The ones place holds 9 or less.", say="“Can we write 13 in the ones?”", student="“Tiny is wrong. 13 ones is 1 ten and 3 ones. 63.”",
        watch="Writing 513: “13 ones is 1 ten and 3 ones. Exchange.”", reveals="Whether students see why the exchange must happen."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Decide: exchange or not?", say="“Do I need to make an exchange?”", ell="Partner A says “10 or more?”, partner B answers with the stem.", watch="Leaving 12 cubes in the ones."),
    _gd(point="Only the ones tell you if an exchange is needed.", say="“Look at the ones. Do they make 10 or more?”", student="“I need an exchange because the ones make 10 or more.”", tier2="Cover the tens digits with a finger."),
    _gd(point="Predict the exchange before you calculate.", say="“How does Kim know before she works it out?”", student="“8 + 9 is more than 10, so I exchange.”"),
    _gd(point="Ones that make exactly 10 leave 0 ones.", say="“10 ones is exactly 1 ten. How many ones are left?”", watch="Writing 710 or 70: 7 tens + 1 new ten = 8 tens."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Exchange 10 ones for 1 ten.", tier2="Ring 10 cubes on the picture first."),
    _gd(point="Full addition with one exchange.", watch="Forgetting the new ten (52)."),
    _gd(point="Add with an exchange, numbers only.", tier2="Build each one with base 10 first.", watch="Writing 411 for 22 + 19."),
    _gd(point="★★ Tiny forgot to exchange.", student="“Tiny did not exchange. 11 ones is 1 ten and 1 one. 41.”", reveals="Understands why the exchange happens."),
    _gd(point="★★ Spot the pattern.", watch="Working them out without looking at what is the same.", reveals="Ones digits swapped give the same total."),
    _gd(point="★★ Predict the exchange from the ones.", watch="Looking at the tens to decide."),
    _gd(point="★★★ The ones make 12, so 1 ten is exchanged; the tens must make 5.", reveals="Reasons with the exchange. Skip if overloaded."),
    _gd(point="★★★ An exchange makes it work.", reveals="Uses the exchange to reason: the ones digit must be 4 or more. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add ones, exchange, recombine.", reveals="11 ones = 1 ten 1 one; 35 + 26 = 61."),
    _gd(point="Predict the exchange from the ones.", reveals="No for 43 + 21, yes for 27 + 35. Students who look at the tens need the ten frame routine again."),
]): p["guide"] = g
