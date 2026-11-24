"""G1 · Add two 2-digit numbers (not across a 10).
Sources: WRM Y2 Autumn Block 2 Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 set out in a Tens / Ones
chart (rods in the tens, cubes in rows of 5 in the ones), packs of 10 for the word problems."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, digit_chart, draw_box, place, ns, eq, named, pick_pair, fit

L = dict(
    id="G1_Add_two_2digit_not_across_10", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "numberline", "hundred"],
    grade="Grade 1",
    title="Add two 2-digit numbers (not across a 10)",
    ican="I can add two 2-digit numbers: ones with ones, tens with tens.",
    ccss="1.NBT.C.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 15",
    warm_domains=["Number", "Bonds", "Measure", "Shapes"],
    warm=[
        dict(low=dict(q=f'What number? <div class="vis">{svg.base10(3, 4)}</div> {SBOX}', a="34", slide="What number is shown?"),
             high=dict(q=f'<p class="big">10 more than 46 is {SBOX}</p>', a="56", slide="10 more than 46 is ___")),
        dict(low=dict(q=f'<p class="big">6 + {SBOX} = 10</p>', a="4", slide="6 + ___ = 10"),
             high=dict(q=f'<p class="big">30 + {SBOX} = 100</p>', a="70", slide="30 + ___ = 100")),
        dict(low=dict(q=f'Circle the <b>longer</b> line. <div class="vis">{svg.two_lines(False)}</div>', a="the bottom line", slide="Circle the longer line."),
             high=dict(q=f'How many cubes long? <div class="vis">{svg.pencil_cubes(6)}</div> {SBOX} cubes', a="6 cubes", slide="How many cubes long is the pencil?")),
        dict(low=dict(q=f'<div class="vis">{svg.triangle()}</div> A triangle has {SBOX} sides.', a="3", slide="A triangle has ___ sides."),
             high=dict(q=f'A hexagon has {SBOX} sides.', a="6", slide="A hexagon has ___ sides.")),
    ],
    prereq=[
        dict(q=f'What is 42? <div class="vis">{svg.base10(4, 2)}</div><p class="frame">{SBOX} tens {SBOX} ones</p>', a="4 tens 2 ones", slide="42 = ___ tens ___ ones"),
        dict(q=f'<p class="big">3 tens + 4 tens = {SBOX} tens</p>', a="7 tens", slide="3 tens + 4 tens = ___ tens"),
        dict(q=f'<p class="big">42 + 30 = {SBOX}</p>', a="72", slide="42 + 30 = ___"),
    ],
    intro=dict(
        vocab=[("tens", "a rod is worth 10"), ("ones", "single cubes"), ("altogether", "the total when we add")],
        svg=to_chart([(3, 4), (2, 5)]),
        rule="Add the ones to the ones. Add the tens to the tens. Then put them together.",
        stem="___ ones + ___ ones = ___ ones. ___ tens + ___ tens = ___ tens. So ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Use base 10. Work out 34 + 25.", svg=fit(to_chart([(3, 4), (2, 5)]), 300),
             work=place("+", "ones") + place("+", "tens") + ns("+", 34, 25), a="4 + 5 = 9 ones · 3 + 2 = 5 tens · 34 + 25 = 59",
             notes="DO: Build 34 and 25 in the Tens / Ones chart. SAY: 'Ones first. 4 ones + 5 ones = 9 ones.' Point to the cubes. 'Now the tens. 3 tens + 2 tens = 5 tens.' Point to the rods. '5 tens and 9 ones is 59. So 34 + 25 = 59.'"),
        dict(prompt="Tiny says 21 + 46 = 58. Is Tiny correct?", svg=fit(to_chart([(2, 1), (4, 6)]), 380), work=yes_no() + ns("+", 21, 46), a="No. 21 + 46 = 67",
             notes="SAY: 'Tiny's base 10 was in a muddle, so Tiny counted wrong.' Set it out in the chart: '1 one + 6 ones = 7 ones. 2 tens + 4 tens = 6 tens. 67.' ASK: 'Why does setting out the base 10 help?'"),
    ],
    wedo=[
        dict(prompt="Use base 10. Work out 41 + 35.", svg=fit(to_chart([(4, 1), (3, 5)]), 300), work=place("+", "ones") + place("+", "tens") + ns("+", 41, 35),
             a="6 ones · 7 tens · 41 + 35 = 76",
             notes="ASK: 'Which do we add first?' (the ones). Partners say the ones sentence, then the tens sentence, then the whole number sentence."),
        dict(prompt="Sam has 46 pencils. Jack has 23. How many pencils altogether?", svg=named([("Sam", svg.packs(4, 6)), ("Jack", svg.packs(2, 3))]),
             work=ns("+", 46, 23), a="46 + 23 = 69 pencils",
             notes="ASK: 'How many packs of 10 altogether? How many single pencils?' (6 tens, 9 ones). SAY: '6 tens and 9 ones is 69.'"),
        dict(prompt="Work out the whole. Does the order matter?", svg=svg.part_whole(None, [11, 36]),
             work=ns("+", 11, 36) + ns("+", 36, 11), a="47 · 47. The order does not matter.",
             notes="SAY: 'Tommy started with 11 and added 36. Annie started with 36 and added 11.' Work out both. ASK: 'Which way do you prefer? Why?' (start with the larger number)."),
        dict(prompt="Rosie has 12 marbles. Mo has 13 more than Rosie. How many does Mo have? How many altogether?",
             svg=fit(named([("Rosie", svg.packs(1, 2, "ball")), ("Mo", svg.packs(2, 5, "ball"))]), 260),
             work=eq("Mo: 12 + 13 = {B}") + eq("Altogether: 12 + {B} = {B}"), a="Mo has 25 · altogether 12 + 25 = 37",
             notes="ASK: 'Does Mo have 13?' (no, 13 MORE than Rosie). Work out Mo first: 12 + 13 = 25. Then altogether: 12 + 25 = 37. Tiny said 25 altogether: that is only Mo."),
    ],
    youdo=[
        dict(stars=1, prompt="Use base 10. Work out 32 + 15.", svg=to_chart([(3, 2), (1, 5)]), work=ns("+", 32, 15), a="32 + 15 = 47"),
        dict(stars=1, prompt="Use base 10. Work out 53 + 24.", svg=to_chart([(5, 3), (2, 4)]), work=ns("+", 53, 24), a="53 + 24 = 77"),
        dict(stars=1, prompt="Add.", svg=digit_chart([(2, 1), (1, 3), (None, None)], sign=["+", "="]), work=eq("21 + 13 = {B}") + eq("17 + 32 = {B}"), a="34 · 49"),
        dict(stars=2, prompt="Ben has 11 sweets. Ann has 14 more than Ben. How many does Ann have? How many altogether?",
             work=eq("Ann: 11 + 14 = {B}") + eq("Altogether: 11 + {B} = {B}"), a="Ann has 25 · altogether 36"),
        dict(stars=2, prompt="Draw the missing base 10. Complete.", svg=svg.side_by_side(to_chart([(3, 4)], s=11), draw_box(230, 150)),
             work=eq("34 + {B} = 76"), a="42 (4 tens and 2 ones)"),
        dict(stars=2, prompt="Tiny says 31 + 14 = 54. Is Tiny correct?", svg=to_chart([(3, 1), (1, 4)]), work=yes_no() + ns("+", 31, 14), a="No. 31 + 14 = 45"),
        dict(stars=3, prompt="What could the missing digits be?", work=eq("{S}2 + {S}3 = 65") + eq("{S}2 + {S}3 = 65"),
             a="Any tens that make 6: 12 + 53, 22 + 43, 32 + 33, 42 + 23, 52 + 13"),
        dict(stars=3, prompt="Circle the addition with the greater answer.", work=pick_pair("17 + 51", "15 + 54") + pick_pair("31 + 14", "42 + 14") + pick_pair("23 + 45", "13 + 45"),
             a="15 + 54 (69) · 42 + 14 (56) · 23 + 45 (68)"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Work out 43 + 25.", svg=fit(to_chart([(4, 3), (2, 5)]), 300),
             work=place("+", "ones") + place("+", "tens") + ns("+", 43, 25), a="8 ones · 6 tens · 43 + 25 = 68"),
        dict(wide=True, prompt="Ron has 42 marbles. Jo has 23 marbles. How many marbles altogether?",
             svg=named([("Ron", svg.packs(4, 2, "ball")), ("Jo", svg.packs(2, 3, "ball"))]), work=ns("+"), a="42 + 23 = 65 marbles"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 15 · Add two 2-digit numbers (not across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/1BDZQHsdJnxRFijZHjfyvy0qjKBZlDxT7/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add two 2-digit numbers, add the ones to the ones and the tens to the tens, then put them together: “___ ones + ___ ones = ___ ones; ___ tens + ___ tens = ___ tens; so ___ + ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> like with like. Ones with ones, tens with tens, then recombine. In this step the ones stay under 10, so there is no exchange.</div>
<h4>Key model</h4><p>Base 10 set out in a Tens / Ones chart.</p>
<h4>Avoid</h4><p>The column method with carrying, and any example where the ones make 10 or more. That is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, bonds, measure, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Partition: 42 is 4 tens and 2 ones.</li><li>Add tens: 3 tens + 4 tens = 7 tens.</li><li>Add a multiple of 10: 42 + 30 = 72.</li></ul>
<div class="dnm"><b>Gate:</b> if adding tens to tens (3 tens + 4 tens, 30 + 40) is shaky, stop and run the TA pre-teach first: make 42, then add 3 tens to get 72.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tens</b> = a rod worth ten</li><li><b>ones</b> = single cubes</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“Add the ones to the ones. How many ones altogether?”</li><li>“Now add the tens to the tens. How many tens?”</li><li>“So how many tens and how many ones? What is the whole?”</li><li>“Does the order matter? Which number will you start with?”</li></ul>
<h4>Routine</h4><p>Build it, combine the ones, combine the tens, say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make both numbers in base 10 in a Tens / Ones chart.</li><li>Combine the ones: “___ ones altogether.”</li><li>Combine the tens: “___ tens altogether.”</li><li>Recombine: “___ tens and ___ ones is ___.”</li><li>Write the number sentence.</li><li>Only then: word problems, order, missing numbers.</li></ol>
<h4>Watch for</h4><ul><li><b>Base 10 not organised (Tiny):</b> “Line them up under Tens and Ones, then count.”</li><li><b>Adds a ten to a one:</b> “Ones live with ones, tens with tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the ones sentence, partner B the tens sentence; swap.</p>
<h4>Watch for</h4><ul><li><b>“13 more than” read as the total:</b> “13 more than Rosie: Mo has 12 + 13.”</li><li><b>Counts every cube one by one:</b> “Count the tens in tens: 10, 20, 30.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers first (13 + 24), then return. Cover the tens column while combining the ones.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a Tens / Ones chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build, combine ones, combine tens, recombine, number sentence. Leave the ★★★ missing digits and compare problems until the base 10 method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>43 + 25: 8 ones, 6 tens, 68. Shows: combines each place and recombines.</li><li>Ron 42, Jo 23: 65 altogether. Shows: applies it to a context with no exchange.</li></ul>
<h4>Show call</h4><p>True or false: “25 + 43 = 68.” Prove it with tens and ones. (True: 5 + 3 = 8 ones, 2 + 4 = 6 tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ ones + ___ ones = ___ ones. ___ tens + ___ tens = ___ tens. So ___ + ___ = ___.”</p><h4>Support</h4><p>Base 10 and a Tens / Ones chart on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Partition a 2-digit number into tens and ones.", say="“42 is how many tens and ones?”", tier2="Make 42 with 4 rods and 2 cubes.", watch="Writing 2 tens 4 ones."),
    _gd(point="Add tens to tens.", say="“3 tens + 4 tens. Count the rods: 1, 2… 7 tens.”", tier2="Count in tens on the rods.",
        stuck="Gate: if adding tens is shaky, run the TA pre-teach (make 42, add 3 tens) before the main lesson."),
    _gd(point="Add a multiple of 10: only the tens change.", say="“30 more than 42?”", ell="“Add 30 means add 3 tens.”", watch="42 + 30 = 45 (added 3 ones)."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Add like with like: ones with ones, tens with tens, then put them together.",
                       ell="Pre-teach 3 words only: tens, ones, altogether. Hold up a rod (“ten”) and a cube (“one”); students repeat.",
                       student="“___ ones + ___ ones = ___ ones. ___ tens + ___ tens = ___ tens. So ___ + ___ = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: lay base 10 in a labelled Tens / Ones chart before any writing. Keep it visible.")
for p, g in zip(L["ido"], [
    _gd(point="Ones first, then tens, then recombine.", say="“Add the ones to the ones. How many ones altogether?”", student="“4 ones + 5 ones = 9 ones. 3 tens + 2 tens = 5 tens. 34 + 25 = 59.”",
        tier2="Cover the tens column while combining the ones, then reveal it.", watch="Adding the tens first: fine today, but start with the ones to build the habit for exchanging."),
    _gd(point="Organise the base 10 to count it correctly.", say="“Is Tiny correct? How do you know?”", student="“Tiny is wrong. 21 + 46 = 67.”",
        watch="Agreeing with Tiny: rebuild it in the chart and count again.", reveals="Whether students check by setting out the base 10."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Say the two place sentences, then the number sentence.", say="“Which do we add first?”", ell="Partner A says the ones sentence, partner B the tens sentence.", watch="Adding a ten to a one: “Ones live with ones.”"),
    _gd(point="Packs of 10 are tens; single pencils are ones.", say="“How many packs of 10 altogether? How many single pencils?”", student="“6 tens and 9 ones is 69.”", watch="Counting each pack as 1."),
    _gd(point="Addition can be done in any order.", say="“Does the order matter? Which number will you start with?”", student="“I can start with either number. The total is the same.”", tier2="Build both orders with base 10 and compare."),
    _gd(point="“13 more than” is not the total.", say="“Does Mo have 13? 13 more than Rosie.”", watch="Stopping at 25 for altogether: “25 is Mo's amount. Now add Rosie's 12.”", stuck="Draw two bars: Rosie 12, Mo 12 and 13 more."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Base 10 to the place sentences.", tier2="Build it with real base 10 first."),
    _gd(point="Base 10 to the number sentence.", watch="Writing 7 tens 7 ones as 14."),
    _gd(point="Add with the digits only.", tier2="Use the Tens / Ones chart or base 10.", watch="Adding a tens digit to a ones digit."),
    _gd(point="★★ “14 more than” then altogether.", watch="Answering 25 for altogether.", stuck="Draw it: Ben 11, Ann 11 and 14 more."),
    _gd(point="★★ Find the missing part: what do you add to 34 to make 76?", tier2="Build 76 next to 34 and see what is missing: 4 tens and 2 ones.", reveals="Thinks about tens and ones separately."),
    _gd(point="★★ Tiny swaps the tens and ones.", student="“Tiny is wrong. 1 one + 4 ones = 5 ones, 3 tens + 1 ten = 4 tens. 45.”", reveals="Place value in the answer."),
    _gd(point="★★★ The tens must add to 6; the ones already make 5.", reveals="Can reason about each place. Skip if overloaded."),
    _gd(point="★★★ Compare without always working out both.", watch="Working out every answer: “What is the same? What is different?”", reveals="Reasons with tens and ones. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Combine each place and recombine.", reveals="8 ones, 6 tens, 68."),
    _gd(point="Add in a context, no exchange.", reveals="42 + 23 = 65. Students who add 4 + 2 + 2 + 3 need the Tens / Ones chart again."),
]): p["guide"] = g
