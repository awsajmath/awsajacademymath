"""G2 · Add up to four two-digit numbers (custom CCSS lesson, 2.NBT.B.6).
No White Rose step: written from the standard (strategies based on place value and properties of operations) and
its Essential Element EE.2.NBT.6 (compose and decompose numbers up to 10 with concrete models). One routine all
lesson: tens first, then ones, look for a 10 in the ones, then put them together. Base 10 pictures, a tens and ones
chart, Qatari dirham coins."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg
from defs._g2_w09 import plus, digit_chart, coins, frame, eqn, vis

b10 = lambda n, s=11: svg.base10(n // 10, n % 10, s=s)
TO = lambda: eqn("Tens: {B} &nbsp; Ones: {B}")
TOT = lambda: eqn("{B} + {B} = {B}")

L = dict(
    id="G2_Add_up_to_four_two_digit_numbers", warm_h=30, check_h=46,
    tools=["pv10", "pv1", "rod", "cube", "hundred"],
    grade="Grade 2",
    title="Add up to four two-digit numbers",
    ican="I can add up to four 2-digit numbers: tens, then ones.",
    ccss="2.NBT.B.6",
    wrm="Custom CCSS lesson · #9",
    warm_domains=["Time", "Fractions", "Multiply", "Length"],
    warm=[
        dict(low=dict(q=f'<p class="big">1 hour = {SBOX} minutes</p>', a="60", slide="1 hour = ___ minutes"),
             high=dict(q=f'Quarter past 8 is 8:{SBOX}', a="15", slide="Quarter past 8 is 8:___")),
        dict(low=dict(q=f'Half of 12 = {SBOX}', a="6", slide="Half of 12 = ___"),
             high=dict(q=f'A quarter of 16 = {SBOX}', a="4", slide="A quarter of 16 = ___")),
        dict(low=dict(q=f'<p class="big">2 × 8 = {SBOX}</p>', a="16", slide="2 × 8 = ___"),
             high=dict(q=f'<p class="big">{SBOX} × 2 = 18</p>', a="9", slide="___ × 2 = 18")),
        dict(low=dict(q=f'A book is 25 {SBOX} long. cm or m?', a="cm", slide="A book is 25 ___ long. cm or m?"),
             high=dict(q=f'A bus is 12 {SBOX} long. cm or m?', a="m", slide="A bus is 12 ___ long. cm or m?")),
    ],
    prereq=[
        dict(q=f'<p class="big">7 + 3 = {SBOX}</p>', a="10", slide="7 + 3 = ___"),
        dict(q=f'<p class="big">40 + 30 + 20 = {SBOX}</p>', a="90", slide="40 + 30 + 20 = ___"),
        dict(q=f'<div class="vis">{b10(23, 10)}</div><p class="big">{SBOX} tens {SBOX} ones</p>', a="2 tens 3 ones", slide="How many tens and ones in 23?"),
    ],
    intro=dict(
        vocab=[("tens", "rods: groups of 10"), ("ones", "single cubes"), ("make 10", "two ones that add to 10")],
        svg=plus(b10(23), b10(14), b10(31)),
        rule="Add the tens. Add the ones (look for a 10). Then put them together.",
        stem="Tens: ___. Ones: ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="23 + 14 + 31", svg=plus(b10(23), b10(14), b10(31)),
             work=eqn("Tens: 20 + 10 + 30 = {B}") + eqn("Ones: 3 + 4 + 1 = {B}") + eqn("{B} + {B} = {B}"),
             a="60 · 8 · 60 + 8 = 68",
             notes="DO: Point to the rods only. SAY: '2 tens, 1 ten, 3 tens: 6 tens. 60.' Then the cubes: 3 + 4 + 1 = 8. SAY: '60 and 8 make 68.' ASK: 'Did we use every number?' Touch each one."),
        dict(prompt="16 + 24 + 35 + 12. Find a 10 in the ones.", svg=plus(b10(16, 9), b10(24, 9), b10(35, 9), b10(12, 9)),
             work=eqn("Tens: 10 + 20 + 30 + 10 = {B}") + eqn("Ones: 6 + 4 = 10, 10 + 5 + 2 = {B}") + eqn("{B} + {B} = {B}"),
             a="70 · 17 · 70 + 17 = 87",
             notes="SAY: 'Four numbers. Tens first: 1, 2, 3, 1 tens: 7 tens, 70.' Ones: 'I look for a 10: 6 and 4 make 10.' Circle them. '10, then 5 and 2 more: 17.' '70 + 17 = 87.' ASK: 'Why does the order not matter?'"),
    ],
    wedo=[
        dict(prompt="32 + 15 + 21", svg=plus(b10(32), b10(15), b10(21)),
             work=TO() + TOT(), a="Tens 60, ones 8. 60 + 8 = 68",
             notes="Partners: A counts the rods in tens, B counts the cubes. Together: '60 and 8 make 68.'"),
        dict(prompt="14 + 26 + 33. Find a 10 in the ones.", svg=plus(b10(14), b10(26), b10(33)),
             work=TO() + TOT(), a="Tens 60. Ones 4 + 6 = 10, + 3 = 13. 60 + 13 = 73",
             notes="ASK: 'Which ones make 10?' (4 and 6.) Circle them. 10 + 3 = 13 ones. 60 + 13 = 73."),
        dict(prompt="25 + 13 + 32 + 18 in the chart.", svg=digit_chart([(2, 5), (1, 3), (3, 2), (1, 8), (None, None)], sign=["+", "+", "+", "="]),
             work=eqn("Ones: 5 + 3 + 2 + 8 = {B}") + eqn("Tens: 2 + 1 + 3 + 1 = {B} tens"),
             a="Ones 18 (8 + 2 = 10, + 5 + 3). Tens 7. 70 + 18 = 88",
             notes="MODEL then share: 'Line up tens under tens, ones under ones.' Ones: 8 + 2 = 10, + 5 + 3 = 18. Write 8 ones and move 1 ten to the tens. Tens: 2 + 1 + 3 + 1 + 1 = 8 tens. Answer 88. Check with base 10."),
        dict(prompt="How much money? 25 dh + 10 dh + 25 dh + 25 dh", svg=coins_svg([25, 10, 25, 25], grade="Grade 2"),
             work=TO() + TOT(), a="Tens 20 + 10 + 20 + 20 = 70. Ones 5 + 5 + 5 = 15. 85 dirhams",
             notes="SAY: 'Ones first this time: 5 + 5 = 10, + 5 = 15.' Tens: 70. '70 + 15 = 85 dirhams.' Show it with coins: 25 dh, 10 dh, 25 dh, 25 dh."),
    ],
    youdo=[
        dict(stars=1, prompt="12 + 23 + 31", svg=plus(b10(12), b10(23), b10(31)),
             work=TO() + TOT(), a="Tens 60, ones 6. 66"),
        dict(stars=1, prompt="20 + 30 + 10 + 20", svg=plus(b10(20, 9), b10(30, 9), b10(10, 9), b10(20, 9)),
             work=eqn("{B} tens = {B}"), a="8 tens = 80"),
        dict(stars=1, prompt="41 + 15 + 22", svg="",
             work=TO() + TOT(), a="Tens 70, ones 8. 78"),
        dict(stars=2, prompt="17 + 13 + 25. Find a 10 in the ones.", svg=plus(b10(17), b10(13), b10(25)),
             work=TO() + TOT(), a="Tens 40. Ones 7 + 3 = 10, + 5 = 15. 40 + 15 = 55"),
        dict(stars=2, prompt="13 + 24 + 16 + 21 in the chart.", svg=digit_chart([(1, 3), (2, 4), (1, 6), (2, 1), (None, None)], sign=["+", "+", "+", "="]),
             work="", a="Ones 3 + 4 + 6 + 1 = 14: write 4, carry 1 ten. Tens 1 + 2 + 1 + 2 + 1 = 7. 74"),
        dict(stars=2, prompt="Toys cost 15 dh, 22 dh, 18 dh and 25 dh. How much altogether?", svg="",
             work=TO() + TOT() + frame(f'{BOX} dirhams'), a="Tens 60. Ones 5 + 2 + 8 + 5 = 20. 80 dirhams"),
        dict(stars=3, prompt="28 + 19 + 12 + 31", svg="",
             work=TO() + TOT(), a="Tens 20 + 10 + 10 + 30 = 70. Ones 8 + 9 + 2 + 1 = 20. 90"),
        dict(stars=3, prompt="Ray says 26 + 14 + 35 = 65. Is Ray right? Find the mistake.", svg="",
             work=TO() + frame(f'The answer is {BOX}. Ray forgot {BOX}'), a="No. Tens 60, ones 6 + 4 + 5 = 15. 75. Ray forgot the ten made by the ones"),
    ],
    exit=[
        dict(wide=True, prompt="34 + 12 + 21 + 23",
             work=TO() + TOT(), a="Tens 30 + 10 + 20 + 20 = 80. Ones 4 + 2 + 1 + 3 = 10. 90"),
        dict(wide=True, prompt="19 + 11 + 36. Circle the two ones that make 10.",
             work=vis(plus(b10(19), b10(11), b10(36))) + TO() + TOT(), a="9 + 1 = 10. Tens 50, ones 16. 66"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.NBT.B.6"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Add up to four 2-digit numbers by adding the tens, then the ones (looking for a 10), then putting them together: “Tens: ___. Ones: ___. ___ + ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> when the ones make 10 or more, that 10 is a new ten. Add it to the tens.</div>
<h4>Key model</h4><p>Base 10 (rods and cubes), then a tens and ones chart.</p>
<h4>Avoid</h4><p>Adding digits without saying their value (2 + 1 + 3 instead of 20 + 10 + 30).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, fractions, multiply, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bonds to 10.</li><li>Add tens.</li><li>Tens and ones in a 2-digit number.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not secure, practice them first with ten frames and cubes (EE.2.NBT.6: compose and decompose numbers up to 10 with concrete models).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tens</b> = rods, groups of 10</li><li><b>ones</b> = single cubes</li><li><b>make 10</b> = two ones that add to 10</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens altogether?”</li><li>“Can you find two ones that make 10?”</li><li>“Do the ones make a new ten?”</li></ul>
<h4>Routine</h4><p>Build it, tens, ones (find a 10), put together, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Three numbers with base 10.</li><li>Four numbers: find a 10 in the ones.</li><li>We Do: the tens and ones chart.</li></ol>
<h4>Watch for</h4><ul><li><b>Forgets the new ten:</b> “The ones made 18. That is 1 ten and 8 ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A adds the tens, B adds the ones; together say the total.</p>
<h4>Watch for</h4><ul><li><b>Skips a number:</b> “Touch each number as you add it.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 out.</p>
<h4>Skip if overloaded</h4><p>Protect: three numbers with no new ten. Leave the ★★★ problems until the new ten is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>34 + 12 + 21 + 23 = 90. Shows: four numbers, ones make exactly 10.</li><li>19 + 11 + 36 = 66. Shows: finds a 10 in the ones.</li></ul>
<h4>Show call</h4><p>Show a student's 72 for 27 + 13 + 42. “What happened to the ones?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Tens: ___. Ones: ___. ___ + ___ = ___.” “___ and ___ make 10.”</p><h4>Support</h4><p>Base 10 rods and cubes, ten frames and coins.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock, 16 counters to share into equal groups and a ruler on the table.")
L["learn_guide"] = _gd(point="Tens first, then ones; look for a 10.",
                       ell="Pre-teach tens, ones, make 10. Hold up a rod (“ten”) and a cube (“one”).",
                       student="“Tens: ___. Ones: ___. ___ + ___ = ___.” Choral, partner, alone.",
                       tier2="EE.2.NBT.6 access: make 10 with real cubes (7 and 3, 6 and 4) before using numbers.")
for p, g in zip(L["prereq"], [
    _gd(point="Bond to 10.", say="“7 and 3 make?”",
        ell="Frame: “7 and 3 make ___.”",
        tier2="Ten frame: 7 red, 3 yellow.",
        watch="Counting on and getting 11. Response: “Fill the ten frame and count.”",
        stuck="Gate: if bonds to 10 are not secure, practice with cubes first (EE.2.NBT.6)."),
    _gd(point="Add tens.", say="“4 tens, 3 tens, 2 tens.”",
        ell="Frame: “___ tens is ___.”",
        tier2="Rods: 4, 3 and 2.",
        watch="Writing 9. Response: “9 tens: 90.”"),
    _gd(point="Tens and ones in 23.", say="“Count the rods, then the cubes.”",
        ell="Frame: “23 is ___ tens and ___ ones.”",
        tier2="Build 23 with rods and cubes.",
        watch="Writing 3 tens 2 ones. Response: “The rods are tens. How many rods?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Tens, then ones, then together.", say="“Rods first. 20, 30, 60.”",
        student="“Tens: 60. Ones: 8. 60 + 8 = 68.”",
        ell="Point to rods for “tens”, cubes for “ones”.",
        tier2="Build all three numbers with base 10.",
        steps="1. Add the tens. 2. Add the ones. 3. Put them together.",
        watch="Writing 6 + 8 = 14. Response: “6 tens is 60.”"),
    _gd(point="Find a 10 in the ones first.", say="“Which ones make 10?”",
        student="“6 and 4 make 10. 10 + 5 + 2 = 17.”",
        ell="Frame: “___ and ___ make 10.”",
        tier2="Move the 6 cubes and 4 cubes together into a ten.",
        steps="1. Add the tens. 2. Circle two ones that make 10. 3. Add the rest of the ones. 4. Put together.",
        watch="Forgetting a number. Response: “Touch each number. Four numbers.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Three numbers, no new ten.", say="“Rods, then cubes.”",
        ell="Partners: one says tens, one says ones.",
        tier2="Base 10.",
        watch="Adding 3 + 1 + 2 = 6 and writing 6. Response: “6 tens: 60.”"),
    _gd(point="Make 10 in the ones.", say="“Which ones make 10?”",
        ell="Frame: “4 and 6 make 10.”",
        tier2="Push 4 cubes and 6 cubes into a ten frame.",
        watch="Writing 63 (losing the new ten). Response: “13 ones is 1 ten and 3 ones.”"),
    _gd(point="The chart: a new ten from the ones.", say="“The ones made 18: 1 ten and 8 ones.”",
        student="“Write 8 ones. The ten goes to the tens.”",
        ell="Teach “carry” as “move the ten over”.",
        tier2="Swap 10 cubes for a rod as you move the ten.",
        steps="1. Add the ones. 2. Write the ones; move the ten. 3. Add the tens with the new ten.",
        watch="Writing 718. Response: “18 ones is 1 ten and 8 ones.”"),
    _gd(point="Add money: tens and ones.", say="“Ones first: 5 + 5 + 5.”",
        ell="Pre-teach the coins: 25 dh, 10 dh. Say “dirhams”. Frame: “It is ___ dirhams.”",
        tier2="Real coins.",
        watch="Counting coins (4) not dirhams. Response: “Add the dirhams on each coin.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Three numbers: tens, ones, together.",
        steps="1. Count the rods. 2. Count the cubes. 3. Add them.",
        tell="“Rods are tens. Cubes are ones.”",
        ell="Frame: “Tens: ___. Ones: ___.”",
        tier2="Build with base 10.",
        watch="Writing 6 for the tens. Response: “6 tens is 60.”"),
    _gd(point="Only tens.",
        steps="1. Count the rods. 2. Say ___ tens. 3. Write the number.",
        tell="“There are no ones: all tens.”",
        ell="Frame: “8 tens is ___.”",
        tier2="Count the rods aloud: 10, 20 …",
        watch="Writing 8. Response: “8 tens: 80.”"),
    _gd(point="Three numbers, no picture.",
        steps="1. Tens: 40 + 10 + 20. 2. Ones: 1 + 5 + 2. 3. Together.",
        tell="“Say the tens digit as a ten: 40, not 4.”",
        ell="Frame: “Tens: ___. Ones: ___.”",
        tier2="Draw sticks and dots.",
        watch="Writing 7 + 8 = 15. Response: “7 tens: 70.”"),
    _gd(point="Make 10 in the ones.",
        steps="1. Tens: 40. 2. 7 + 3 = 10. 3. 10 + 5 = 15. 4. 40 + 15.",
        tell="“7 and 3 make 10. Use it.”",
        ell="Frame: “___ and ___ make 10.”",
        tier2="Push the 7 and 3 cubes together.",
        watch="Writing 45. Response: “15 ones: 1 ten and 5 ones.”"),
    _gd(point="Four numbers in the chart.",
        steps="1. Add the ones column. 2. Write the ones; move the ten. 3. Add the tens with the new ten.",
        tell="“Ones make 14: write 4, move 1 ten.”",
        ell="Frame: “The ones make ___.”",
        tier2="Base 10 beside the chart.",
        watch="Writing 614. Response: “14 ones is 1 ten and 4 ones.”"),
    _gd(point="Add four prices.",
        steps="1. Tens: 10 + 20 + 10 + 20 = 60. 2. Ones: 5 + 2 + 8 + 5 = 20. 3. Together: 80 dirhams.",
        tell="“8 and 2 make 10. 5 and 5 make 10.”",
        ell="Teach “cost”. Frame: “Altogether it costs ___ dirhams.”",
        tier2="Real coins or base 10.",
        watch="Writing 60 dirhams (ones lost). Response: “The ones made 20: 2 more tens.”"),
    _gd(point="Ones make 20: two new tens.",
        steps="1. Tens: 70. 2. Ones: 8 + 2 = 10, 9 + 1 = 10. 3. 70 + 20.",
        tell="“Find two 10s in the ones.”",
        ell="Frame: “___ and ___ make 10.”",
        tier2="Base 10; swap ones for rods.",
        watch="Writing 720. Response: “20 ones is 2 tens.”",
        reveals="Handles a ones total of 20."),
    _gd(point="Spot the lost ten.",
        steps="1. Add the tens: 60. 2. Add the ones: 15. 3. Compare with 65.",
        tell="“Check the ones. Did they make a new ten?”",
        ell="Frame: “Ray forgot ___.”",
        tier2="Build it with base 10.",
        watch="Agreeing with Ray. Response: “6 + 4 + 5: how many ones?”",
        reveals="Understands the new ten from the ones."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Four numbers: ones make exactly 10.",
        ell="Frame: “Tens: ___. Ones: ___.”",
        tier2="Allow base 10.",
        watch="Writing 810. Response: “10 ones is 1 ten.”",
        reveals="Adds four 2-digit numbers with a new ten."),
    _gd(point="Find a 10 in the ones.",
        ell="Frame: “9 and 1 make 10.”",
        tier2="Allow cubes.",
        watch="Writing 56. Response: “16 ones: 1 ten and 6 ones.”",
        reveals="Uses make 10 to add."),
]): p["guide"] = g
