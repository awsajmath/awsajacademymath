"""G2 · Add up to four two-digit numbers (custom CCSS lesson, 2.NBT.B.6).
No White Rose step: written from the standard (strategies based on place value and properties of operations) and
its Essential Element EE.2.NBT.6 (compose and decompose numbers up to 10 with concrete models). One routine all
lesson: tens first, then ones, look for a 10 in the ones, then put them together. Base 10 pictures, a tens and ones
chart, Qatari dirham coins."""
import svg
from lessons import BOX, SBOX, coins_svg, lines
from defs._yb24 import nc, gd as _gd, upgrade, calc as wcalc, Wm, wq, finish, choices as mc, TF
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
        dict(q=f'Find the missing number.<p class="big">7 + {SBOX} = 10</p>', a="3", slide="7 + ___ = 10"),
        dict(q=f'Add the tens.<div class="vis">{plus(b10(40, 7), b10(30, 7), b10(20, 7), fs=24)}</div><p class="big">{SBOX}</p>', a="90", slide="40 + 30 + 20 = ___ (rods)"),
        dict(q=f'Count the tens and ones.<div class="vis">{b10(23, 10)}</div><p class="big">{SBOX} tens</p><p class="big">{SBOX} ones</p>', a="2 tens 3 ones", slide="Count the tens and ones. ___ tens ___ ones"),
    ],
    intro=dict(
        vocab=[("tens", "rods: groups of 10"), ("ones", "single cubes"), ("make 10", "two ones that add to 10")],
        svg=plus(b10(23), b10(14), b10(31)),
        rule="Add the tens. Add the ones (look for a 10). Then put them together.",
        stem="Tens: ___. Ones: ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 23 + 14 + 31.", svg=plus(b10(23), b10(14), b10(31)),
             work=TO() + TOT(),
             a="60 · 8 · 60 + 8 = 68",
             notes="DO: Point to the rods only. SAY: '2 tens, 1 ten, 3 tens: 6 tens. 60.' Then the cubes: 3 + 4 + 1 = 8. SAY: '60 and 8 make 68.' ASK: 'Did we use every number?' Touch each one."),
        dict(prompt="Find 16 + 24 + 35 + 12. Find a 10 in the ones.", svg=plus(b10(16, 9), b10(24, 9), b10(35, 9), b10(12, 9)),
             work=TO() + TOT(),
             a="70 · 17 · 70 + 17 = 87",
             notes="SAY: 'Four numbers. Tens first: 1, 2, 3, 1 tens: 7 tens, 70.' Ones: 'I look for a 10: 6 and 4 make 10.' Circle them. '10, then 5 and 2 more: 17.' '70 + 17 = 87.' ASK: 'Why does the order not matter?'"),
    ],
    wedo=[
        dict(prompt="Find 32 + 15 + 21.", svg=plus(b10(32), b10(15), b10(21)),
             work=TOT(), a="Tens 60, ones 8. 60 + 8 = 68",
             notes="Partners: A counts the rods in tens, B counts the cubes. Together: '60 and 8 make 68.'"),
        dict(prompt="Find 14 + 26 + 33. Find a 10 in the ones.", svg=plus(b10(14), b10(26), b10(33)),
             work=TOT(), a="Tens 60. Ones 4 + 6 = 10, + 3 = 13. 60 + 13 = 73",
             notes="ASK: 'Which ones make 10?' (4 and 6.) Circle them. 10 + 3 = 13 ones. 60 + 13 = 73."),
        dict(prompt="Add 25 + 13 + 32 + 18 in the chart.", svg=digit_chart([(2, 5), (1, 3), (3, 2), (1, 8), (None, None)], sign=["+", "+", "+", "="]),
             work="",
             a="Ones 18 (8 + 2 = 10, + 5 + 3). Tens 7. 70 + 18 = 88",
             notes="MODEL then share: 'Line up tens under tens, ones under ones.' Ones: 8 + 2 = 10, + 5 + 3 = 18. Write 8 ones and move 1 ten to the tens. Tens: 2 + 1 + 3 + 1 + 1 = 8 tens. Answer 88. Check with base 10."),
        dict(prompt="Count the money. Add the dirhams.", svg=coins_svg([25, 10, 25, 25], grade="Grade 2"),
             work=frame(f'{BOX} dirhams'), a="Tens 20 + 10 + 20 + 20 = 70. Ones 5 + 5 + 5 = 15. 85 dirhams",
             notes="SAY: 'Ones first this time: 5 + 5 = 10, + 5 = 15.' Tens: 70. '70 + 15 = 85 dirhams.' Show it with play dirham coins."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 12 + 23 + 31.", svg=plus(b10(12), b10(23), b10(31)),
             work=TOT(), a="Tens 60, ones 6. 66"),
        dict(wide=True, stars=1, prompt="Circle True or False. 20 + 30 + 10 + 20 = 80", svg=plus(b10(20, 9), b10(30, 9), b10(10, 9), b10(20, 9)),
             work=TF, a="True: 8 tens = 80"),
        dict(stars=1, prompt="Add in columns.", svg=nc(digit_chart([(4, 1), (1, 5), (2, 2), (None, None)], sign=["+", "+", "="])),
             work="", a="Ones 1 + 5 + 2 = 8. Tens 4 + 1 + 2 = 7. 78"),
        dict(stars=2, prompt="Find 17 + 13 + 25. Find a 10 in the ones.", svg=plus(b10(17), b10(13), b10(25)),
             work=TOT(), a="Tens 40. Ones 7 + 3 = 10, + 5 = 15. 40 + 15 = 55"),
        dict(stars=2, prompt="Circle the answer to 13 + 24 + 16 + 21.", svg=nc(digit_chart([(1, 3), (2, 4), (1, 6), (2, 1), (None, None)], sign=["+", "+", "+", "="])),
             work=mc(["64", "74", "614", "84"]), a="74 (ones 3 + 4 + 6 + 1 = 14: write 4, move 1 ten. Tens 1 + 2 + 1 + 2 + 1 = 7)"),
        dict(stars=2, prompt="Noor plants 25 roses, 32 tulips and 19 lilies. Find how many flowers Noor plants.", work=True, multistep=True,
             a="Tens 20 + 30 + 10 = 60. Ones 5 + 2 + 9 = 16. 60 + 16 = 76 flowers"),
        dict(stars=3, prompt="Circle all the sums that are equal to 60.", svg="",
             work=mc(["20 + 25 + 15", "30 + 14 + 16", "25 + 25 + 5", "11 + 19 + 30"]),
             a="20 + 25 + 15, 30 + 14 + 16 and 11 + 19 + 30 (25 + 25 + 5 = 55)"),
        dict(stars=3, prompt="Ray says 26 + 14 + 35 = 65. Is Ray right? Explain why.", svg="",
             work=eqn("26 + 14 + 35 = {B}") + frame("Ray is not right because") + lines(2), a="No. Tens 60, ones 6 + 4 + 5 = 15. 75. Ray forgot the ten made by the ones"),
    ],
    exit=[
        dict(wide=True, prompt="Find 34 + 12 + 21 + 23.",
             work=TO() + TOT(), a="Tens 30 + 10 + 20 + 20 = 80. Ones 4 + 2 + 1 + 3 = 10. 90"),
        dict(wide=True, prompt="Find 19 + 11 + 36. Circle the two ones that make 10.",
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
    _gd(point="Bond to 10.", say="“7 and how many make 10?”",
        ell="Frame: “7 and ___ make 10.”",
        tier2="Ten frame: 7 red, 3 yellow.",
        watch="Writing 10 in the box. Response: “7 and what make 10? Count the empty squares.”",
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
        steps=["Ones: 7 + 3 = 10.", "10 + 5 = 15.", "Tens: 40.", "40 + 15 = 55."],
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
        steps="1. Tens: 10 + 20 + 10 + 20 = 60. 2. Ones: 5 + 2 + 8 + 5 = 20. 3. Together: 80 riyals.",
        tell="“8 and 2 make 10. 5 and 5 make 10.”",
        ell="Teach “cost”. Frame: “Altogether it costs ___ riyals.”",
        tier2="Real notes or base 10.",
        watch="Writing 60 riyals (ones lost). Response: “The ones made 20: 2 more tens.”"),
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


# ---------- Year build yb27 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note,
# Qatari dirhams, test formats (column, true or false, 4-option choice, circle all that apply, explain why),
# a 3-number word problem with its own grid (OA test Q3), the why behind the new ten ----------
L["intro"]["vocab"] = [("tens", "rods: groups of 10"), ("ones", "single cubes"), ("make 10", "two ones that add to 10")]
BUN = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
COL3 = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b, "mode": "steps"}
HUN = lambda *ns: {"k": "hundred", "shade": list(ns)}
WARM4 = [
    wcalc("5 × 2 =", "10", "Multiply", "fluency"),
    Wm('<p class="frame">1 hour = ' + BOX + ' minutes</p>', "60", "1 hour = ___ minutes", "Time", "last month"),
    Wm(wq("A cake is cut into 3 equal parts. Circle the name of each part.", None, None) + '<p class="frame"><span class="pick">a half</span> <span class="pick">a third</span> <span class="pick">a fourth</span></p>',
       "a third", "3 equal parts: each part is a half, a third or a fourth?", "Fractions", "last week"),   # off-grade audit 27 Nov: was comparing 1/3 and 1/5 (3.NF.A.3d)
    Wm(wq("Circle the unit. A bus is 12 ___ long.", None, None) + '<p class="frame"><span class="pick">cm</span> <span class="pick">m</span></p>',
       "m", "Circle the unit. A bus is 12 ___ long. cm or m?", "Length", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find a bond to 10.", steps=["Show 7 on a ten frame.", "Count the empty squares: 3.", "Write 3."],
             tools=[{"k": "tenframe", "count": 7}], point="7 and 3 make 10 because 3 more fills the ten frame. We use bonds to 10 to find a new ten in the ones."),
        dict(intro="In this problem we add the tens.", steps=["Count the rods: 4 tens, 3 tens, 2 tens.", "4 + 3 + 2 = 9 tens.", "9 tens is 90. Write 90."],
             tools=[BUN(40), BUN(30), BUN(20)], point="We add tens like ones: 4 tens + 3 tens + 2 tens = 9 tens, and 9 tens is 90."),
        dict(intro="In this problem we find the tens and ones in 23.", steps=["Count the rods: 2 tens.", "Count the cubes: 3 ones.", "Write 2 tens 3 ones."],
             tools=[BUN(23)]),
    ],
    "ido": [
        dict(intro="In this problem we add 3 numbers: tens first, then ones.", steps=["Add the tens: 20 + 10 + 30 = 60.", "Add the ones: 3 + 4 + 1 = 8.", "Put them together: 68."],
             tools=[BUN(23), BUN(14), BUN(31)], point="We can add in any order. Tens join tens and ones join ones, so 60 and 8 make 68."),
        dict(intro="In this problem we add 4 numbers and find a 10 in the ones.", steps=["Circle 6 and 4: they make 10.", "Ones: 10 + 5 + 2 = 17.", "Tens: 70.", "70 + 17 = 87."],
             tools=[BUN(16), BUN(24), BUN(35), BUN(12)], point="17 ones is 1 ten and 7 ones, so the ones give a new ten: 70 + 17 = 87."),
    ],
    "wedo": [
        dict(intro="In this problem we add 32 + 15 + 21.", steps=["Ones: 2 + 5 + 1 = 8.", "Tens: 30 + 10 + 20 = 60.", "60 + 8 = 68."], tools=[BUN(32), BUN(15), BUN(21)]),
        dict(intro="In this problem we find a 10 in the ones.", steps=["Tens: 60.", "4 and 6 make 10.", "10 + 3 = 13 ones.", "60 + 13 = 73."], tools=[BUN(14), BUN(26), BUN(33)],
             point="13 ones is 1 ten and 3 ones. The new ten joins the 6 tens: 7 tens and 3 ones."),
        dict(intro="In this problem we add 4 numbers in columns.", steps=["Add the ones column: 18.", "Write 8. Move 1 ten to the tens.", "Tens: 2 + 1 + 3 + 1 + 1 = 8.", "Write 88."],
             tools=[dict(COL3(38, 50), label="Column: 38 + 50 (25 + 13 and 32 + 18)"), BUN(25), BUN(13), BUN(32), BUN(18)]),
        dict(intro="In this problem we count dirham coins.", steps=["Ones first: 5 + 5 + 5 = 15.", "Tens: 20 + 10 + 20 + 20 = 70.", "70 + 15 = 85 dirhams."],
             tools=[{"k": "coins", "coins": [25, 10, 25, 25], "price": "85 dh"}],
             ell="Pre-teach “dirham” and “coin”. Point to the number on each coin: “25 dh”.", tier2="Play dirham coins: swap two 25 dh coins for 50 dh.",
             watch="Counting coins (4), not dirhams. Response: “Add the numbers on the coins.”",
             point="Each coin shows its value. We add the values with tens and ones, the same way."),
    ],
    "youdo": [
        dict(intro="In this problem we add 12 + 23 + 31.", tools=[BUN(12), BUN(23), BUN(31)]),
        dict(intro="In this problem we check if a number sentence is true.", point="Only tens: 2 + 3 + 1 + 2 = 8 tens, and 8 tens is 80, so it is true.",
             steps="1. Count the rods: 8 tens. 2. 8 tens is 80. 3. Compare with 80. 4. Circle True.",
             tell="“Work it out first. Then look at the other side of =.”", ell="Pre-teach “true” (right) and “false” (wrong): thumbs up, thumbs down.",
             tier2="Count the rods in tens: 10, 20, 30 …", watch="Circling False because there are 4 numbers. Response: “Count the tens. Is it 80?”",
             tools=[BUN(80)]),
        dict(intro="In this problem we add 3 numbers in columns.", point="Ones under ones, tens under tens: ones 8, tens 7, so 78.",
             steps="1. Add the ones column: 1 + 5 + 2 = 8. 2. Add the tens column: 4 + 1 + 2 = 7. 3. Write 78.",
             tell="“Start with the ones column.”", ell="Frame: “The ones make ___. The tens make ___.”",
             tier2="Cover the tens column with a card while you add the ones.", watch="Adding across a row (4 + 1). Response: “Add down the column.”",
             tools=[dict(COL3(41, 15), label="Column: 41 + 15"), dict(COL3(56, 22), label="Column: 56 + 22"), BUN(78)]),
        dict(intro="In this problem we find a 10 in the ones.", tools=[BUN(17), BUN(13), BUN(25)]),
        dict(intro="In this problem we choose the answer to a 4-number sum.", point="Work it out first: ones 14 is 1 ten 4 ones, so the tens are 7: 74.",
             steps="1. Add the ones column: 14. 2. Write 4. Move 1 ten. 3. Add the tens: 7. 4. Circle 74.",
             tell="“Work it out first. Then find your answer.”", ell="Frame: “The answer is ___, so I circle ___.”",
             tier2="Base 10 beside the chart; swap 10 cubes for a rod.", watch="Circling 614 (writing 14 ones and 6 tens). Response: “14 ones is 1 ten and 4 ones.”",
             tools=[dict(COL3(37, 37), label="Column: 37 + 37 (13 + 24 and 16 + 21)"), BUN(13), BUN(24), BUN(16), BUN(21)]),
        dict(intro="In this problem Noor plants 3 kinds of flowers.", point="How many flowers means add all 3 numbers: tens 60, ones 16, so 76.",
             steps=["Write 25 + 32 + 19 on the grid.", "Add the ones: 5 + 2 + 9 = 16.", "Add the tens: 60.", "60 + 16 = 76 flowers."],
             tell="“Use all 3 numbers. Write each step on the grid.”", ell="Pre-teach “plants”, “roses”, “tulips”, “lilies”. Frame: “Noor plants ___ flowers.”",
             tier2="Draw a bar with 3 parts: 25, 32, 19.", watch="Writing 616 (6 tens and 16 ones side by side). Response: “16 ones is 1 ten and 6 ones.”",
             tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 32, 19], "unit": "flowers"}, BUN(76)]),
        dict(intro="In this problem we circle every sum equal to 60.", point="Find each sum. Three of them make 60; 25 + 25 + 5 is 55.",
             steps="1. Work out each sum. 2. Look for a 10 in the ones. 3. Circle every sum that is 60.",
             tell="“There can be more than 1 answer. Check them all.”", ell="Teach “all”: more than 1. Frame: “___ is equal to 60.”",
             tier2="Base 10 for each sum, one at a time.", watch="Circling only the first one. Response: “Check every sum.”",
             tools=[BUN(60)], reveals="Adds three numbers flexibly and checks each one."),
        dict(intro="In this problem we explain Ray's mistake.", tools=[BUN(26), BUN(14), BUN(35)]),
    ],
    "exit": [
        dict(intro="In this problem we add 4 numbers.", steps=["Ones: 4 + 2 + 1 + 3 = 10.", "Tens: 80.", "80 + 10 = 90."], tools=[BUN(90)]),
        dict(intro="In this problem we find a 10 in the ones.", steps=["Circle 9 and 1: they make 10.", "Ones: 10 + 6 = 16.", "Tens: 50.", "50 + 16 = 66."], tools=[BUN(19), BUN(11), BUN(36)]),
    ],
}, WARM4, "In this lesson we will add up to four 2-digit numbers. We add the tens, then the ones, and look for a 10.",
   "Read every box aloud. Have a multiplication chart, a clock, paper strips to fold and a ruler ready.",
   learn=dict(intro="In this part we learn 3 words: tens, ones, make 10.",
              point="Tens join tens and ones join ones. 10 ones make 1 new ten, so when the ones make 10 or more, the tens grow by 1."))
finish(L)

# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gdl(support=s)
NL = lambda a, b, jumps: {"k": "numberline", "from": a, "to": b, "step": 10, "labels": "all", "open": True, "jumps": jumps}
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Put 7 counters on a ten frame.", "Fill the empty squares with yellow counters.", "Count the yellow: 3."],
     ["Draw a ten frame with 7 dots.", "Count the empty squares: 3."], "“7 and 3 make 10. 3 fills the frame.”", [{"k": "tenframe", "count": 7}]),
    (["Lay out 4 rods, 3 rods and 2 rods.", "Count the rods in tens: 10, 20 ... 90."],
     ["Draw 9 sticks in a row.", "Count in tens: 90."], "“4 tens + 3 tens + 2 tens = 9 tens. 9 tens is 90.”", [BUN(40), BUN(30), BUN(20)]),
    (["Build 23 with straws: 2 bundles of 10 and 3 single straws.", "Count the bundles: 2 tens. Count the singles: 3 ones."],
     ["Draw 2 sticks and 3 dots.", "Write 2 under Tens and 3 under Ones."], "“23 is 2 tens and 3 ones.”", [BUN(23)]),
    (["Build 23, 14 and 31 with rods and cubes.", "Push all the rods together: 6 tens.", "Push all the cubes together: 8 ones. 68."],
     ["Draw sticks and dots for each number.", "Ring the sticks: 60. Ring the dots: 8."], "“Tens join tens. Ones join ones. 60 and 8 make 68.”", [BUN(23), BUN(14), BUN(31), NL(0, 70, [[0, 60, "+60"], [60, 68, "+8"]])]),
    (["Build 16, 24, 35, 12.", "Put 6 cubes and 4 cubes on a ten frame: a full ten.", "Swap it for a rod. Count: 8 tens and 7 ones: 87."],
     ["Draw sticks and dots.", "Ring 6 dots and 4 dots: 10.", "Tens 70, ones 17. 70 + 17 = 87."], "“10 ones make a new ten.”", [BUN(16), BUN(24), BUN(35), BUN(12), {"k": "tenframe", "count": 6, "count2": 4}]),
    (["Build 32, 15 and 21.", "Count the rods: 60. Count the cubes: 8.", "Put together: 68."],
     ["Open number line from 32.", "Jump +10, +5, then +20, +1.", "Land on 68."], "“Tens first, then ones.”", [BUN(32), BUN(15), BUN(21), NL(30, 70, [[32, 47, "+15"], [47, 68, "+21"]])]),
    (["Build 14, 26, 33.", "Put 4 cubes and 6 cubes together: a ten. Swap for a rod.", "7 rods and 3 cubes: 73."],
     ["Draw sticks and dots.", "Ring 4 dots and 6 dots: 10.", "Tens 60, ones 13: 73."], "“4 and 6 make 10, a new ten.”", [BUN(14), BUN(26), BUN(33), {"k": "tenframe", "count": 4, "count2": 6}]),
    (["Build each number on a tens and ones mat.", "Put all the cubes together: 18. Swap 10 cubes for a rod.", "Count the rods: 8. Write 88."],
     ["Draw the chart.", "Ones: 8 + 2 = 10, + 5 + 3 = 18. Write 8, move 1 ten.", "Tens: 2 + 1 + 3 + 1 + 1 = 8."], "“18 ones is 1 ten and 8 ones.”", [BUN(25), BUN(13), BUN(32), BUN(18), BUN(88)]),
    (["Lay out play coins: 25, 10, 25, 25 dh.", "Count on from the biggest: 25, 50, 75, 85."],
     ["Draw a number line 0 to 90.", "Jump 25, 25, 25, then 10.", "Land on 85."], "“Each coin shows its dirhams. 85 dirhams.”", [{"k": "coins", "coins": [25, 25, 25, 10]}, NL(0, 90, [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 85, "+10"]])]),
    (["Build 12, 23, 31 with rods and cubes.", "Count the rods: 60. Count the cubes: 6.", "Write 66."],
     ["Draw sticks and dots.", "Ring the sticks, then the dots. 60 + 6."], "“6 tens and 6 ones is 66.”", [BUN(12), BUN(23), BUN(31)]),
    (["Lay out 2, 3, 1 and 2 rods.", "Count in tens: 10, 20 ... 80.", "80 = 80, so it is true."],
     ["Draw a hundred square.", "Jump down 2 rows, 3 rows, 1 row, 2 rows: 80."], "“8 tens is 80. Both sides are the same.”", [BUN(80), {"k": "hundred", "shade": [20, 50, 60, 80]}]),
    (["Build 41, 15, 22 on a tens and ones mat.", "Push the cubes together: 8 ones.", "Push the rods together: 7 tens. 78."],
     ["Draw the chart.", "Add down the Ones column: 8.", "Add down the Tens column: 7."], "“Ones under ones, tens under tens.”", [BUN(41), BUN(15), BUN(22), dict(COL3(41, 15), label="Column: 41 + 15")]),
    (["Build 17, 13, 25.", "Put 7 cubes and 3 cubes on a ten frame: full. Swap for a rod.", "5 rods and 5 cubes: 55."],
     ["Draw sticks and dots.", "Ring 7 dots and 3 dots: 10.", "Tens 40, ones 15: 55."], "“7 and 3 make 10, a new ten.”", [BUN(17), BUN(13), BUN(25), {"k": "tenframe", "count": 7, "count2": 3}]),
    (["Build 13, 24, 16, 21.", "Push the cubes together: 14. Swap 10 for a rod.", "7 rods and 4 cubes: 74."],
     ["Draw the chart.", "Ones: 3 + 4 + 6 + 1 = 14. Write 4, move 1 ten.", "Tens: 7. Circle 74."], "“14 ones is 1 ten and 4 ones, not 14 in the ones.”", [BUN(13), BUN(24), BUN(16), BUN(21), BUN(74)]),
    (["Build 25, 32 and 19 with rods and cubes.", "Count the rods: 60. Cubes: 16, swap 10 for a rod.", "7 rods and 6 cubes: 76 flowers."],
     ["Draw a bar with 3 parts: 25, 32, 19.", "Tens: 60. Ones: 16.", "60 + 16 = 76."], "“How many flowers: add all 3 parts.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 32, 19], "unit": "flowers", "answer": 76}, BUN(76)]),
    (["Build each sum with rods and cubes.", "Look for a 10 in the cubes.", "Keep the sums that are 6 rods exactly."],
     ["Draw a number line 0 to 60.", "Jump each sum: 20 + 25 + 15 lands on 60.", "25 + 25 + 5 lands on 55."], "“Check every sum. More than 1 can be right.”", [BUN(60), NL(0, 60, [[0, 20, "+20"], [20, 45, "+25"], [45, 60, "+15"]])]),
    (["Build 26, 14 and 35.", "Push the cubes together: 15. Swap 10 for a rod.", "Count: 7 rods and 5 cubes: 75, not 65."],
     ["Draw sticks and dots.", "Ring 6 dots and 4 dots: a new ten.", "Tens 60 + 10 = 70, and 5: 75."], "“Ray forgot the new ten from the ones.”", [BUN(26), BUN(14), BUN(35), {"k": "tenframe", "count": 6, "count2": 4}]),
    (["Build 34, 12, 21, 23.", "The cubes make 10: swap for a rod.", "Count 9 rods: 90."],
     ["Draw sticks and dots.", "Tens 80. Ones 4 + 2 + 1 + 3 = 10.", "80 + 10 = 90."], "“10 ones is 1 ten.”", [BUN(34), BUN(12), BUN(21), BUN(23)]),
    (["Build 19, 11, 36.", "Put 9 cubes and 1 cube on a ten frame: full. Swap for a rod.", "6 rods and 6 cubes: 66."],
     ["Draw sticks and dots.", "Ring 9 dots and 1 dot: 10.", "Tens 50, ones 16: 66."], "“9 and 1 make 10.”", [BUN(19), BUN(11), BUN(36), {"k": "tenframe", "count": 9, "count2": 1}]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gdl(intro="In this box we find 5 × 2.", steps=["Count 5 groups of 2.", "Count in 2s: 2, 4, 6, 8, 10.", "Write 10."],
        point="5 × 2 means 5 groups of 2. Counting in 2s 5 times gives 10.", ell="Frame: “5 groups of 2 is ___.”",
        tier2="Use 5 pairs of cubes.", watch="Writing 7 (adds). Response: “5 groups, 2 in each. Count them.”",
        tools=[{"k": "equalgroups", "groups": 5, "each": 2, "total": 10}],
        support=dict(concrete=["Make 5 groups of 2 cubes.", "Count in 2s: 10."], visual=["Draw an array: 5 rows of 2.", "Count in 2s down the rows."],
                     say="“5 twos is 10.”", tools=[{"k": "array", "rows": 5, "cols": 2}])),
    _gdl(intro="In this box we write how many minutes are in 1 hour.", steps=["Look at the clock.", "The minute hand goes around once in 1 hour.", "Count in 5s: 60. Write 60."],
        point="The minute hand goes all the way around in 1 hour: 12 jumps of 5 minutes is 60 minutes.", ell="Frame: “1 hour is ___ minutes.”",
        tier2="Count the 5s around a clock face.", watch="Writing 100 or 12. Response: “Count the minutes in 5s around the clock.”",
        tools=[{"k": "clock", "time": "8:00", "to": "9:00"}],
        support=dict(concrete=["Turn the minute hand of a clock once around.", "Count in 5s as it passes each number: 60."], visual=["Draw a clock.", "Write 5, 10, 15 ... 60 around it."],
                     say="“1 hour is 60 minutes.”", tools=[{"k": "clock", "time": "8:00", "to": "9:00"}])),
    _gdl(intro="In this box we name the parts of a cake cut into 3 equal parts.", steps=["Count the equal parts: 3.", "3 equal parts are thirds.", "Each part is a third. Circle a third."],
        point="2 equal parts are halves, 3 equal parts are thirds, 4 equal parts are fourths (2.G.A.3).", ell="Frame: “Each part is a third.”",
        tier2="Fold a paper strip into 3 equal parts.", watch="Circling a half. Response: “How many equal parts? 3.”",
        tools=[{"k": "fractionbar", "den": 3, "shaded": 1}],
        support=dict(concrete=["Fold a paper strip into 3 equal parts.", "Point to each part: a third, a third, a third."], visual=["Draw a bar split into 3 equal parts.", "Write 'a third' in each part."],
                     say="“3 equal parts: thirds.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 1}])),
    _gdl(intro="In this box we choose cm or m for a bus.", steps=["Think: a bus is very long.", "A meter is about 1 big step.", "12 big steps fits a bus. Circle m."],
        point="We use meters for long things and centimeters for small things. 12 cm is the size of a pencil.", ell="Frame: “A bus is 12 ___ long.”",
        tier2="Show a 12 cm pencil and a meter stick.", watch="Circling cm. Response: “Is a bus as long as a pencil?”",
        tools=[{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12}],
        support=dict(concrete=["Show 12 cm on a ruler: a pencil.", "Take 12 big steps: a bus."], visual=["Draw a pencil and a bus.", "Label: 12 cm, 12 m."],
                     say="“Long things: meters.”", tools=[{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Tens bundles first (tens with tens, ones with ones), then the column method, then ten frames to make 10.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 5, "each": 2, "total": 10}, {"k": "array", "rows": 5, "cols": 2}, {"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}],
        [{"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "timeline", "start": "8:00", "end": "9:00", "ticks": 5}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "fractioncircles", "den": 3, "shaded": 1}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 cm"]]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 7}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "op": "show"}],
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show"}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "open": True, "jumps": [[0, 60, "+60"], [60, 68, "+8"]]}, {"k": "base10", "a": 23, "op": "show"}],
        [{"k": "bundles", "tens": 1, "ones": 6}, {"k": "tenframe", "count": 6, "count2": 4}, {"k": "base10", "a": 16, "op": "show"}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "numberline", "from": 30, "to": 70, "step": 10, "labels": "all", "open": True, "jumps": [[32, 47, "+15"], [47, 68, "+21"]]}, {"k": "base10", "a": 32, "op": "show"}],
        [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "tenframe", "count": 4, "count2": 6}, {"k": "base10", "a": 14, "op": "show"}],
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "column", "op": "+", "a": 38, "b": 50, "mode": "steps", "label": "Column: 38 + 50 (25 + 13 and 32 + 18)"}, {"k": "numberline", "from": 30, "to": 90, "step": 10, "labels": [30, 38, 88, 90], "jumps": [[38, 88, "+50"]]}],
        [{"k": "coins", "coins": [25, 10, 25, 25], "price": "85 dh"}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "all", "open": True, "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 85, "+10"]]}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 1, "ones": 2}, {"k": "base10", "a": 12, "op": "show"}],
        [{"k": "bundles", "tens": 8, "ones": 0}, {"k": "numberline", "from": 20, "to": 80, "step": 1, "labels": [20, 50, 60, 80], "jumps": [[20, 50, "+30"], [50, 60, "+10"], [60, 80, "+20"]]}, {"k": "base10", "a": 80, "op": "show"}],
        [{"k": "column", "op": "+", "a": 41, "b": 15, "mode": "steps", "label": "Column: 41 + 15"}, {"k": "bundles", "tens": 7, "ones": 8}, {"k": "numberline", "from": 41, "to": 56, "step": 1, "labels": [41, 51, 56], "jumps": [[41, 51, "+10"], [51, 56, "+5"]]}],
        [{"k": "bundles", "tens": 1, "ones": 7}, {"k": "tenframe", "count": 7, "count2": 3}, {"k": "base10", "a": 17, "op": "show"}],
        [{"k": "bundles", "tens": 1, "ones": 3}, {"k": "column", "op": "+", "a": 37, "b": 37, "mode": "steps", "label": "Column: 37 + 37 (13 + 24 and 16 + 21)"}, {"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": [30, 37, 67, 74, 80], "jumps": [[37, 67, "+30"], [67, 74, "+7"]]}],
        [{"k": "bundles", "tens": 7, "ones": 6}, {"k": "base10", "a": 76, "op": "show"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 32, 19], "unit": "flowers"}],
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "open": True, "jumps": [[0, 20, "+20"], [20, 45, "+25"], [45, 60, "+15"]]}, {"k": "base10", "a": 60, "op": "show"}],
        [{"k": "bundles", "tens": 2, "ones": 6}, {"k": "tenframe", "count": 6, "count2": 4}, {"k": "base10", "a": 26, "op": "show"}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 9, "ones": 0}, {"k": "base10", "a": 90, "op": "show"}],
        [{"k": "bundles", "tens": 1, "ones": 9}, {"k": "tenframe", "count": 9, "count2": 1}, {"k": "base10", "a": 19, "op": "show"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 5, "each": 2, "total": 10}, {"k": "array", "rows": 5, "cols": 2}),
        ({"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [8]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1, "line": True}, {"k": "fractioncircles", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 cm"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 7}),
        ([{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "bundles", "tens": 2, "ones": 3}, [{"k": "base10", "a": 23, "op": "show"}, {"k": "bundles", "tens": 2, "ones": 3}]),
    ],
    "ido": [
        ([{"k": "base10", "a": 23, "op": "show"}, {"k": "pvchart", "digits": 23}], {"k": "bundles", "tens": 2, "ones": 3}),
        ([{"k": "base10", "a": 16, "op": "show"}, {"k": "pvchart", "digits": 16}], {"k": "bundles", "tens": 1, "ones": 6}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 32, "op": "show"}, {"k": "bundles", "tens": 3, "ones": 2}], {"k": "numberline", "from": 30, "to": 70, "step": 10, "labels": "all", "open": True, "jumps": [[32, 47, "+15"], [47, 68, "+21"]]}),
        ([{"k": "base10", "a": 14, "op": "show"}, {"k": "pvchart", "digits": 14}], {"k": "bundles", "tens": 1, "ones": 4}),
        ([{"k": "base10", "a": 38, "b": 50, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 8}], {"k": "column", "op": "+", "a": 38, "b": 50, "mode": "steps", "label": "Column: 38 + 50 (25 + 13 and 32 + 18)"}),
        ({"k": "coins", "coins": [25, 10, 25, 25], "price": "85 dh"}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "all", "open": True, "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 85, "+10"]]}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 12, "op": "show"}, {"k": "pvchart", "digits": 12}], {"k": "bundles", "tens": 1, "ones": 2}),
        ([{"k": "base10", "a": 80, "op": "show"}, {"k": "bundles", "tens": 8, "ones": 0}], {"k": "numberline", "from": 20, "to": 80, "step": 1, "labels": [20, 50, 60, 80], "jumps": [[20, 50, "+30"], [50, 60, "+10"], [60, 80, "+20"]]}),
        ([{"k": "base10", "a": 41, "b": 15, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 1}], {"k": "column", "op": "+", "a": 41, "b": 15, "mode": "steps", "label": "Column: 41 + 15"}),
        ([{"k": "base10", "a": 17, "op": "show"}, {"k": "pvchart", "digits": 17}], {"k": "bundles", "tens": 1, "ones": 7}),
        ([{"k": "base10", "a": 37, "b": 37, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 7}], {"k": "column", "op": "+", "a": 37, "b": 37, "mode": "steps", "label": "Column: 37 + 37 (13 + 24 and 16 + 21)"}),
        ([{"k": "base10", "a": 76, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 6}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 32, 19], "unit": "flowers"}),
        ([{"k": "base10", "a": 60, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 0}], {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "open": True, "jumps": [[0, 20, "+20"], [20, 45, "+25"], [45, 60, "+15"]]}),
        ([{"k": "base10", "a": 26, "op": "show"}, {"k": "pvchart", "digits": 26}], {"k": "bundles", "tens": 2, "ones": 6}),
    ],
    "exit": [
        ([{"k": "base10", "a": 90, "op": "show"}, {"k": "pvchart", "digits": 90}], {"k": "bundles", "tens": 9, "ones": 0}),
        ([{"k": "base10", "a": 19, "op": "show"}, {"k": "pvchart", "digits": 19}], {"k": "bundles", "tens": 1, "ones": 9}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 × 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '8:00', 'to': '9:00'}),
        dict(mode='hold_up', card='word', prompt='Show the card: a half, a third or a fourth?', choices=['a half', 'a third', 'a fourth'], answer='a third', correct_when='Shows a third: a third', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show the card: cm or m?', choices=['cm', 'm'], answer='m', correct_when='Shows m: m', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 12}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 + 20 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 tens ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 2 tens 3 ones (or holds up the number cards): 2 tens 3 ones', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 23 + 14 + 31 with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 (the number cards): 60 · 8 · 60 + 8 = 68', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 16 + 24 + 35 + 12 with your number cards.', choices=[86, 87, 88], answer=87, correct_when='Shows 87 (the number cards): 70 · 17 · 70 + 17 = 87', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 32 + 15 + 21 with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 (the number cards): Tens 60, ones 8. 60 + 8 = 68', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 14 + 26 + 33 with your number cards.', choices=[72, 73, 74], answer=73, correct_when='Shows 73 (the number cards): Tens 60. Ones 4 + 6 = 10, + 3 = 13. 60 + 13 = 73', tool={'k': 'bundles', 'tens': 1, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 25 + 13 + 32 + 18 with your number cards.', choices=[87, 88, 89], answer=88, correct_when='Shows 88 (the number cards): Ones 18 (8 + 2 = 10, + 5 + 3). Tens 7. 70 + 18 = 88', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[84, 85, 86], answer=85, correct_when='Shows 85 dirhams after the steps: Tens 20 + 10 + 20 + 20 = 70. Ones 5 + 5 + 5 = 15. 85 dirhams', tool={'k': 'coins', 'coins': [25, 10, 25, 25], 'price': '85 dh'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 12 + 23 + 31 with your number cards.', choices=[65, 66, 67], answer=66, correct_when='Shows 66 (the number cards): Tens 60, ones 6. 66', tool={'k': 'bundles', 'tens': 1, 'ones': 2}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: 8 tens = 80', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[77, 78, 79], answer=78, correct_when='Shows 78 after the steps: Ones 1 + 5 + 2 = 8. Tens 4 + 1 + 2 = 7. 78', tool={'k': 'bundles', 'tens': 7, 'ones': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 17 + 13 + 25 with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): Tens 40. Ones 7 + 3 = 10, + 5 = 15. 40 + 15 = 55', tool={'k': 'bundles', 'tens': 1, 'ones': 7}),
        dict(mode='tap', card='number', prompt='Point to the answer to 13 + 24 + 16 + 21.', choices=[64, 74, 614, 84], answer=74, correct_when='Points to or taps 74: 74 (ones 3 + 4 + 6 + 1 = 14: write 4, move 1 ten. Tens 1 + 2 + 1 + 2 + 1 = 7)', tool={'k': 'bundles', 'tens': 1, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[75, 76, 77], answer=76, correct_when='Shows 76 flowers after the steps: Tens 20 + 30 + 10 = 60. Ones 5 + 2 + 9 = 16. 60 + 16 = 76 flowers', tool={'k': 'bundles', 'tens': 7, 'ones': 6}),
        dict(mode='tap', card='word', prompt='Point to all the sums that are equal to 60.', choices=['20 + 25 + 15', '30 + 14 + 16', '25 + 25 + 5', '11 + 19 + 30'], answers=['20 + 25 + 15', '30 + 14 + 16', '11 + 19 + 30'], correct_when='Points to 20 + 25 + 15, 30 + 14 + 16 and 11 + 19 + 30 (25 + 25 + 5 = 55)', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ray right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Tens 60, ones 6 + 4 + 5 = 15. 75. Ray forgot the ten made by the ones', tool={'k': 'bundles', 'tens': 2, 'ones': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 12 + 21 + 23 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): Tens 30 + 10 + 20 + 20 = 80. Ones 4 + 2 + 1 + 3 = 10. 90', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[65, 66, 67], answer=66, correct_when='Points to or taps 66: 9 + 1 = 10. Tens 50, ones 16. 66', tool={'k': 'bundles', 'tens': 1, 'ones': 9}),
    ],
})
