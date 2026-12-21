"""G2 · Represent numbers to 1,000 (support block).
Sources: WRM Y3 Autumn Block 1 Step 5 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 in order (hundreds,
tens, ones), base 10 mixed up, labeled boxes of 100 and 10, part-whole models and an empty place value chart to draw in."""
import svg
from lessons import yes_no, _gd, coins_svg
from defs._g3_place_value import base10_jumble
from defs._yb03 import eq, eqs, calc, picks, W, boxes, flats, rods, pv3, _w

B10 = lambda h, t, o, s=9: svg.base10_hto(h, t, o, s=s)


def mixed(h, t, o):
    """labeled boxes of 100 (orange), boxes of 10 (blue) and single 1s (red), one kind per row."""
    rows = []
    if h: rows.append(boxes(h, "100", w=74, h=54, per_row=6, color="#fde2a7"))
    if t: rows.append(boxes(t, "10", w=50, h=54, per_row=9, color="#cfe6f7"))
    if o: rows.append(boxes(o, "1", w=34, h=34, per_row=9, color="#f8cfca"))
    return svg.stack(*rows, gap=12)


def labelled(letter, pic):
    t = svg._svg(86, 60, f'<text x="4" y="42" font-family="Andika, sans-serif" font-size="30" font-weight="700">{letter}</text>')
    return svg.side_by_side(t, pic, gap=8)


L = dict(
    id="G2_Represent_numbers_to_1000", warm_h=30, check_h=48,
    tools=["pvchart", "flat", "rod", "cube", "partwhole"],
    grade="Grade 2",
    title="Represent numbers to 1,000",
    ican="I can show a 3-digit number with base 10 and say how many hundreds, tens and ones.",
    ccss="2.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 3 · Autumn Block 1 · Step 5",
    warm_domains=["Add", "Shapes", "Money", "Length"],
    prereq=[
        dict(q=f'How many? Count in 10s.<div class="vis">{boxes(6, "10", w=50, h=54, per_row=6, color="#cfe6f7")}</div>' + eq("{B}"), a="60", slide="6 boxes of 10. How many? ___"),
        dict(q=f'How many? Count in 100s.<div class="vis">{flats(4, s=7)}</div>' + eq("{B}"), a="400", slide="4 hundreds. How many? ___"),
        dict(q=eq("10 tens = {B}"), a="100", slide="10 tens = ___"),
    ],
    intro=dict(
        vocab=[("hundreds", "flats, each worth 100"), ("tens", "rods, each worth 10"), ("ones", "cubes, each worth 1")],
        svg=B10(2, 4, 7, s=10),
        rule="Count the hundreds, then the tens, then the ones. 2 hundreds, 4 tens and 7 ones make 247.",
        stem="There are ___ hundreds, ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="What number is shown?", svg=B10(5, 4, 8, s=10),
             work=eqs("{B} hundreds {B} tens {B} ones", "The number is {B}."), a="5 hundreds 4 tens 8 ones. The number is 548",
             notes="DO: Touch each flat: '100, 200, 300, 400, 500.' Then each rod: '510, 520, 530, 540.' Then each cube: '541 … 548.' SAY: '5 hundreds, 4 tens and 8 ones make 548.'"),
        dict(wide=True, prompt="The pieces are mixed up. What number is shown?", svg=base10_jumble(3, 1, 6, s=9, maxw=520),
             work=eqs("{B} hundreds {B} tens {B} ones", "The number is {B}."), a="3 hundreds 1 ten 6 ones. The number is 316",
             notes="THINK ALOUD: 'The pieces are mixed up. I sort them first: hundreds, then tens, then ones.' Circle each kind in a different color. SAY: 'The order of the pieces does not change the number: 316.'"),
    ],
    wedo=[
        dict(prompt="Count the dates. A box has 100.", svg=mixed(6, 0, 5),
             work=eq("{B} dates"), a="605 dates (6 hundreds, 0 tens, 5 ones)",
             notes="Count the boxes in 100s, then the ones. ASK: 'How many tens?' (none.) SAY: 'We write 0 in the tens place: 605.'"),
        dict(prompt="Circle 342 crayons.", svg=_w(mixed(5, 6, 5)), work="",
             a="Circle 3 boxes of 100, 4 boxes of 10 and 2 single crayons",
             notes="ASK: 'How many hundreds in 342?' (3.) Circle 3 boxes of 100 together. Then 4 tens, then 2 ones. ASK: 'Is there another way?'"),
        dict(prompt="The number is 327. Some pieces are hidden. Find the hidden pieces.", svg=B10(2, 1, 4),
             work=eqs("{B} hundred", "{B} ten", "{B} ones"), a="1 hundred, 1 ten, 3 ones are hidden",
             notes="SAY: '327 is 3 hundreds, 2 tens, 7 ones. I can see 2 hundreds. How many are hidden?' (1.) Then tens, then ones."),
        dict(prompt="Complete the part-whole model.", svg=svg.part_whole(None, [200, 70, 5]),
             work="", a="275",
             notes="ASK: 'What are the parts?' (200, 70 and 5.) SAY: '2 hundreds, 7 tens, 5 ones make 275.' Write 275 in the whole."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=B10(4, 3, 1), work=eq("{B}"), a="431"),
        dict(stars=1, prompt="The pieces are mixed up. What number is shown?", svg=base10_jumble(5, 2, 9, s=7, maxw=380), work=eq("{B}"), a="529"),
        dict(stars=1, prompt="Count the dates. A box has 100. A bag has 10.", svg=mixed(2, 7, 0),
             work=eq("{B} dates"), a="270 dates"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=svg.part_whole(None, [500, 20, 7]), work="", a="527"),
        dict(stars=2, wide=True, prompt="Draw base 10 to show 540.", svg=pv3(0, 0, 0, blank=True, cw=190), work="",
             a="5 hundreds, 4 tens, 0 ones"),
        dict(stars=2, prompt="The number is 573. Some pieces are hidden. Find the hidden pieces.", svg=B10(3, 5, 1, s=8),
             work=eqs("{B} hundreds", "{B} tens", "{B} ones"), a="2 hundreds, 2 tens, 2 ones are hidden"),
        dict(stars=3, wide=True, prompt="Tamim says: “Dana and Aisha make the same number.” Is Tamim right? Circle Yes or No.",
             svg=svg.stack(labelled("Dana", B10(2, 2, 2, s=8)), labelled("Aisha", B10(1, 12, 2, s=8)), gap=14),
             work=yes_no() + eq("The number is {B}."), a="Yes. Aisha uses 10 tens for 1 hundred. Both make 222"),
        dict(stars=3, prompt="Complete the part-whole model.", svg=svg.part_whole(540, [500, None]), work="", a="40"),
    ],
    exit=[
        dict(prompt="What number is shown?", svg=B10(2, 5, 8),
             work=eqs("{B} hundreds {B} tens {B} ones", "The number is {B}."), a="2 hundreds 5 tens 8 ones. The number is 258"),
        dict(prompt="Draw base 10 to show 307.", svg=pv3(0, 0, 0, blank=True, cw=190), work=eq("{B} tens"),
             a="3 hundreds, 0 tens, 7 ones (0 tens)"),
    ],
)

L["warm4"] = [
    W(calc("40 + 30"), "70", "40 + 30 = ___", "Add", "fluency", calc=True),
    W(f'Circle the triangle.<div class="vis">{svg.shapes_row()}</div>', "the triangle", "Circle the triangle.", "Shapes", "last term"),
    W(f'Count the money.<div class="vis">{coins_svg([50, 10, 10, 5], grade="Grade 2")}</div>' + eq("{B} dirhams"), "75 dirhams",
      "Count the money: 50 dh, 10 dh, 10 dh, 5 dh. ___ dirhams", "Money", "last month"),
    W(f'The pencil is 14 cm. The crayon is 9 cm. How much longer is the pencil?<div class="vis">{svg.bar_model([9, (5, "?")], whole=14, unit=18)}</div>' + eq("{B} cm"),
      "5 cm (14 − 9 = 5)", "The pencil is 14 cm. The crayon is 9 cm. How much longer is the pencil?", "Length", "last week"),
]
L["student_intro"] = "In this lesson we will show 3-digit numbers with base 10. We will count the hundreds, tens and ones."

# ---------- Guide D (Y3 Aut B1 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 5 · Represent numbers to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1YebvEvWAusRellVHywa01aLuICS68woM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 3-digit number is made of hundreds, tens and ones; count each kind of piece by its value: “There are ___ hundreds, ___ tens and ___ ones. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> a flat is worth 100, a rod 10, a cube 1. Mixed-up pieces make the same number. An empty place is a 0 (605).</div>
<h4>Key model</h4><p>Base 10 (flats, rods, cubes), then boxes of 100 and 10, then the part-whole model.</p>
<h4>Avoid</h4><p>Counting every piece as 1. Mixing up 240 and 204.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, shapes, money, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count boxes of 10.</li><li>Count flats in 100s.</li><li>10 tens = 100.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count in 10s and 100s, run the instructional assistant pre-teach first: count pencils in 1s, then boxes of 10, then boxes of 100.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>hundreds</b> = flats, each worth 100</li><li><b>tens</b> = rods, each worth 10</li><li><b>ones</b> = cubes, each worth 1</li></ul>
<h4>Teacher words</h4><ul><li>“Is this piece worth 100, 10 or 1?”</li><li>“Sort the pieces first. Then count.”</li><li>“Are there any tens? What do we write?”</li></ul>
<h4>Routine</h4><p>Sort, count hundreds, then tens, then ones, say the stem, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count base 10 in order: 100s, then 10s, then 1s.</li><li>Sort mixed-up pieces, then count.</li><li>Say the stem; write the number.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting every piece as 1:</b> “Is this worth 100, 10 or 1?”</li><li><b>A flat read as a ten:</b> line up 10 rods on it.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A sorts the pieces, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>605 written as 65:</b> “How many tens? Write 0 to hold the place.”</li><li><b>Hidden pieces:</b> compare each place, one at a time.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is this one ten or one hundred?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Base 10 on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read base 10 in order, mixed-up pieces, one number with a 0. Leave Dana and Aisha until reading base 10 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 hundreds, 5 tens, 8 ones = 258. Shows: reads base 10 in order.</li><li>307: 3 flats, 7 cubes, 0 tens. Shows: draws a number with an empty place.</li></ul>
<h4>Show call</h4><p>Show 4 flats and 6 cubes. “What number is this? Why is there a 0?” (406.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ hundreds, ___ tens and ___ ones. The number is ___.” “There are no ___, so I write 0.”</p><h4>Support</h4><p>Base 10 and a Hundreds, Tens, Ones chart on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have shape cards, play dirham coins (1, 5, 10, 25, 50 dh) and a bar model card on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: hundreds, tens, ones.",
    point="Each piece has a value: a flat is 100 because it is 10 tens; a rod is 10 because it is 10 ones.",
    ell="Pre-teach 3 words only. Hold up each piece and say its value. Students point and repeat.",
    student="“There are ___ hundreds, ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
    tier2="Model first: build 247 with real base 10 and count it in 100s, 10s, then 1s.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count boxes of 10.", steps=["Touch each box.", "Count in 10s: 10, 20 … 60.", "Write 60."],
        tools=[{"k": "bundles", "tens": 6, "ones": 0}], point="Each box is 10, so count the boxes in 10s: 6 tens is 60.", say="“Each box is 10.”",
        ell="Frame: “There are ___.”", tier2="Count in 10s on fingers.", watch="Writing 6. Response: “6 boxes of 10. Count in 10s.”",
        stuck="Gate: if counting in 10s is not secure, run the instructional assistant pre-teach."),
    _gd(intro="In this problem we count hundred flats.", steps=["Touch each flat.", "Count 100, 200, 300, 400.", "Write 400."],
        tools=[{"k": "pvchart", "digits": 400}], point="Each flat is 100 (10 tens), so count the flats in 100s: 4 hundreds is 400.", say="“Each flat is 100.”",
        ell="Frame: “There are ___.”", tier2="Touch real flats.", watch="Writing 4. Response: “4 hundreds is 400.”"),
    _gd(intro="In this problem we find 10 tens.", steps=["Count in 10s 10 times.", "10, 20 … 100.", "Write 100."],
        tools=[{"k": "bundles", "tens": 10, "ones": 0}], point="A flat is 10 rods joined, so 10 tens make 1 hundred.", say="“How many tens fill a flat?”",
        ell="Frame: “10 tens is ___.”", tier2="Lay 10 rods on a flat.", watch="Writing 10. Response: “10 tens, not 10 ones.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count base 10 to find the number.",
        steps=["Count the flats: 100, 200 … 500.", "Count on the rods: 510 … 540.", "Count on the cubes: 541 … 548.", "Write 5, 4, 8 and 548."],
        tools=[{"k": "pvchart", "digits": 548}],
        point="Count by value: hundreds first, then tens, then ones. Each digit tells how many of one kind.", say="“Is this piece worth 100, 10 or 1?”",
        student="“There are 5 hundreds, 4 tens and 8 ones. The number is 548.”",
        ell="Point to each kind of piece and say its name. Students echo the stem.",
        tier2="Students build 548 with real base 10, then count.",
        watch="Writing 17 (counting every piece as 1). Response: “Is a flat worth 1? Count the flats in 100s.”"),
    _gd(intro="In this problem the pieces are mixed up.",
        steps=["Sort the pieces: flats, rods, cubes.", "Count the flats: 300.", "Count on the rod: 310.", "Count on the cubes: 316."],
        tools=[{"k": "pvchart", "digits": 316}],
        point="The order of the pieces does not change the number; sorting by value makes it easy to count.", say="“Sort them first. Then count.”",
        student="“There are 3 hundreds, 1 ten and 6 ones. The number is 316.”",
        ell="Frame: “I see ___ hundreds.”", tier2="Circle each kind in a different color first.",
        watch="Writing the digits in picture order (613). Response: “Hundreds first. How many hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count boxes of 100 and single dates.",
        steps=["Count the boxes: 100 … 600.", "Count on the ones: 601 … 605.", "There are no tens: write 0 tens.", "Write 605."],
        tools=[{"k": "pvchart", "digits": 605}],
        point="No tens means a 0 in the tens place, so 605 is not 65.", say="“How many tens? What do we write?”",
        student="“There are 6 hundreds, 0 tens and 5 ones. The number is 605.”",
        ell="Frame: “There are no tens, so I write 0.”", tier2="Put the boxes on a place value chart; the tens column is empty.",
        watch="Writing 65. Response: “6 hundreds. Is 65 more than 600?”"),
    _gd(intro="In this problem we circle 342 crayons.",
        steps=["342 is 3 hundreds, 4 tens, 2 ones.", "Circle 3 boxes of 100.", "Circle 4 boxes of 10.", "Circle 2 single crayons."],
        tools=[{"k": "pvchart", "digits": 342}],
        point="Each digit tells how many boxes of that value to take.", say="“How many hundreds in 342?”",
        student="“I circled 3 hundreds, 4 tens and 2 ones.”",
        ell="Pre-teach “circle”. Frame: “I circle ___ boxes of 100.”", tier2="Say the number in parts first: 300, 40, 2.",
        watch="Circling 3 tens and 4 hundreds. Response: “The first digit tells the hundreds.”"),
    _gd(intro="In this problem we find the hidden pieces. The number is 327.",
        steps=["327 is 3 hundreds, 2 tens, 7 ones.", "I see 2 hundreds: 1 is hidden.", "I see 1 ten: 1 is hidden.", "I see 4 ones: 3 are hidden."],
        tools=[{"k": "pvchart", "digits": 214}, {"k": "pvchart", "digits": 327}],
        point="Compare place by place: what we need minus what we see.", say="“How many hundreds do we need? How many can we see?”",
        student="“1 hundred, 1 ten and 3 ones are hidden.”",
        ell="Pre-teach “hidden”. Frame: “___ are hidden.”", tier2="Build 327, then cover some pieces with a hand.",
        watch="Writing 2 hundreds hidden. Response: “We need 3. We see 2. How many more?”"),
    _gd(intro="In this problem we find the whole from the parts.",
        steps=["Read the parts: 200, 70, 5.", "2 hundreds, 7 tens, 5 ones.", "Write 275 in the whole."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [200, 70, 5], "answer": 275}, {"k": "pvchart", "digits": 275}],
        point="The parts are the values of the digits; together they make the whole.", say="“What number do the parts make?”",
        student="“200, 70 and 5 make 275.”",
        ell="Point to “part” and “whole”. Frame: “The whole is ___.”", tier2="Build each part with base 10.",
        watch="Writing 2075. Response: “200 is 2 hundreds. How many digits in 275?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count base 10.", steps=["Count the flats.", "Count on the rods.", "Count on the cubes.", "Write 431."],
        tools=[{"k": "pvchart", "digits": 431}],
        point="Each flat is 100, each rod 10, each cube 1: 4 hundreds, 3 tens, 1 one is 431.", tell="“Each flat is 100. Each rod is 10.”",
        ell="Frame: “The number is ___.”", tier2="Build it with base 10 first.",
        watch="Writing 8. Response: “Count by value, not by pieces.”"),
    _gd(intro="In this problem the pieces are mixed up.", steps=["Sort: flats, rods, cubes.", "5 hundreds, 2 tens, 9 ones.", "Write 529."],
        tools=[{"k": "pvchart", "digits": 529}],
        point="Mixed-up pieces make the same number, because each piece keeps its value: sort, then count 529.", tell="“Sort first. Count the hundreds first.”",
        ell="Frame: “I see ___ hundreds.”", tier2="Color each kind of piece before counting.",
        watch="Writing 925. Response: “Which pieces are hundreds?”"),
    _gd(intro="In this problem we count boxes of 100 and bags of 10.", steps=["Count the boxes: 100, 200.", "Count on the bags: 210 … 270.", "No ones: write 0.", "Write 270."],
        tools=[{"k": "pvchart", "digits": 270}],
        point="No single dates means no ones, so a 0 holds the ones place: 270.", tell="“Are there any ones? Write 0 if not.”",
        ell="Frame: “There are ___ dates.”", tier2="Use flats and rods for the boxes and bags.",
        watch="Writing 27. Response: “2 hundreds. Is 27 more than 200?”"),
    _gd(intro="In this problem we find the whole from 3 parts.", steps=["Read 500, 20, 7.", "5 hundreds, 2 tens, 7 ones.", "Write 527."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [500, 20, 7], "answer": 527}],
        point="★★ The parts are the values of the digits: 500 + 20 + 7 = 527.", tell="“Write one digit for each part.”",
        ell="Frame: “The whole is ___.”", tier2="Build each part with base 10.",
        watch="Writing 50027. Response: “Say it: 5 hundreds, 2 tens, 7 ones.”"),
    _gd(intro="In this problem we draw 540.", steps=["540 is 5 hundreds, 4 tens, 0 ones.", "Draw 5 squares for hundreds.", "Draw 4 lines for tens.", "Draw no ones."],
        tools=[{"k": "pvchart", "digits": 540}],
        point="★★ Draw each place: a square for 100, a line for 10, a dot for 1.", tell="“Draw a square for 100, a line for 10, a dot for 1.”",
        ell="Frame: “I drew ___ hundreds and ___ tens.”", tier2="Build it with base 10, then draw.",
        watch="Drawing 4 ones. Response: “What digit is in the ones place?”"),
    _gd(intro="In this problem we find the hidden pieces. The number is 573.",
        steps=["573 is 5 hundreds, 7 tens, 3 ones.", "I see 3 hundreds: 2 are hidden.", "I see 5 tens: 2 are hidden.", "I see 1 one: 2 are hidden."],
        tools=[{"k": "pvchart", "digits": 573}],
        point="★★ 573 needs 5 hundreds, 7 tens, 3 ones; we see 3, 5, 1, so 2 of each are hidden (need minus see).", tell="“Check one place at a time.”",
        ell="Frame: “___ hundreds are hidden.”", tier2="Build 573, then match the picture.",
        watch="Writing 0 tens hidden. Response: “We need 7 tens. We see 5.”"),
    _gd(intro="In this problem we check if Dana and Aisha make the same number.",
        steps=["Dana: 2 hundreds, 2 tens, 2 ones = 222.", "Aisha: 1 hundred, 12 tens, 2 ones.", "12 tens = 1 hundred and 2 tens.", "Aisha also has 222. Circle Yes."],
        tools=[{"k": "pvchart", "digits": 222}],
        point="★★★ 10 tens can stand for 1 hundred, so a number can be made in different ways.", tell="“Count Aisha's tens. 10 tens is 1 hundred.”",
        ell="Frame: “They make the same number because ___.”", tier2="Swap 10 rods for 1 flat with real base 10.",
        watch="Saying no because the pieces look different. Response: “Count the value, not the pieces.”",
        reveals="Exchange: 10 tens = 1 hundred. Skip if overloaded."),
    _gd(intro="In this problem we find the missing part. The whole is 540.",
        steps=["540 is 500 and 40.", "The part we know is 500.", "Write 40."],
        tools=[{"k": "partwhole", "whole": 540, "parts": [500, "?"], "answer": 40}],
        point="★★★ The whole is the parts together: 540 is 500 and 40.", tell="“What do you add to 500 to make 540?”",
        ell="Frame: “500 and ___ make 540.”", tier2="Build 540 and take away the 5 flats.",
        watch="Writing 4. Response: “4 tens. What is that worth?”", reveals="Partitions into hundreds and tens."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read base 10.", steps=["Count the flats, rods, cubes.", "Write 2, 5, 8.", "Write 258."],
        tools=[{"k": "pvchart", "digits": 258}], point="Each piece has a value: 2 flats, 5 rods, 8 cubes are 200 + 50 + 8 = 258.", ell="Read the prompt aloud.", tier2="Allow base 10.",
        watch="Writing 15. Response: “Count by value.”", reveals="Reads hundreds, tens, ones in order."),
    _gd(intro="In this problem we draw 307.", steps=["3 hundreds: 3 squares.", "0 tens: no lines.", "7 ones: 7 dots.", "Write 0 tens."],
        tools=[{"k": "pvchart", "digits": 307}], point="307 has no tens, so the tens column stays empty and a 0 holds that place.", ell="Frame: “There are ___ tens.”", tier2="Allow base 10 first.",
        watch="Drawing 7 tens. Response: “Which digit is in the tens place?”", reveals="Shows a number with an empty place."),
]): p["guide"] = g


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, BUN, PV, PWM, MONEY, CMP, SH2, HUND


def _made(n, mixed=False):
    h, t, o = n // 100, n // 10 % 10, n % 10
    first = "Sort the mixed-up pieces into flats, rods and cubes." if mixed else f"Build {n} with base 10: {h} flats, {t} rods, {o} cubes."
    return S([first, f"Count the flats in 100s, the rods in 10s, the cubes in 1s.", f"{h} hundreds, {t} tens, {o} ones: {n}."],
             ["Draw a place value chart. Draw squares, sticks and dots in the columns.", f"Write the digits: {n}."],
             "“Count the hundreds, then the tens, then the ones.”", [PV(n), PWM(n, [x for x in (h * 100, t * 10, o) if x])])


def _hidden(n, shown, hid):
    return S([f"Build {n} with base 10. Cover some pieces with a cloth.", f"The pieces you see make {shown}.", f"The hidden pieces make {n} − {shown} = {hid}."],
             [f"Draw a part-whole model: whole {n}, parts {shown} and ?."], "“The whole is the seen part and the hidden part.”",
             [PWM(n, [shown, "?"], answer=hid), PV(hid)])


sup(L, {
    "prereq": [
        S(["Count the rods in 10s: 10, 20 ... 60."], ["Draw 6 sticks. Write 10, 20 ... 60."], "“6 tens is 60.”", [BUN(60), NL(0, 100, 10, marks=[60])]),
        S(["Count the flats in 100s: 100, 200, 300, 400."], ["Draw 4 big squares. Write 100, 200, 300, 400."], "“4 hundreds is 400.”", [PV(400), NL(0, 1000, 100, marks=[400])]),
        S(["Lay 10 rods on a hundred flat. They cover it exactly."], ["Draw 10 sticks side by side: a big square of 100."], "“10 tens make 100.”", [BUN(100), HUND(multiples=10)]),
    ],
    "ido": [_made(548), _made(316, True)],
    "wedo": [
        S(["Count the boxes of 100: 600. No bags of 10. Count the single dates: 605."], ["Draw H T O. Write 6, 0, 5."], "“6 hundreds, 0 tens, 5 ones is 605.”",
          [PV(605), PWM(605, [600, 5])]),
        S(["Count out 3 boxes of 100, 4 boxes of 10, 2 singles.", "Circle them: 300, 340, 342."], ["Draw a place value chart: 3 squares, 4 sticks, 2 dots."],
          "“342 is 3 hundreds, 4 tens and 2 ones.”", [PV(342)]),
        _hidden(327, 214, 113),
        S(["Build 200, 70 and 5 with base 10.", "Push them together: 275."], ["Draw the part-whole: parts 200, 70, 5. Whole 275."], "“The parts make the whole.”",
          [PWM("?", [200, 70, 5], answer=275), PV(275)]),
    ],
    "youdo": [
        _made(431), _made(529, True),
        S(["Count the boxes of 100: 200. Count the bags of 10: 70.", "No single dates: 270."], ["Draw H T O. Write 2, 7, 0."], "“2 hundreds and 7 tens is 270.”",
          [PV(270), PWM(270, [200, 70])]),
        S(["Build 500, 20 and 7 with base 10.", "Push them together: 527."], ["Draw the part-whole: parts 500, 20, 7. Whole 527."], "“The parts make the whole.”",
          [PWM("?", [500, 20, 7], answer=527), PV(527)]),
        S(["Build 540: 5 flats and 4 rods. No cubes."], ["Draw 5 squares and 4 sticks. Write 0 ones."], "“540 is 5 hundreds, 4 tens, 0 ones.”", [PV(540)]),
        _hidden(573, 351, 222),
        S(["Build Dana’s number: 2 flats, 2 rods, 2 cubes.", "Build Aisha’s: 1 flat, 12 rods, 2 cubes. Swap 10 rods for 1 flat: the same."],
          ["Draw both in a place value chart. 10 tens = 1 hundred."], "“10 tens is the same as 1 hundred. Both are 222.”", [PV(222)]),
        S(["Build 540 with base 10.", "Take away the 5 flats: 4 rods are left, 40."], ["Draw the part-whole: whole 540, parts 500 and ?."], "“540 is 500 and 40.”",
          [PWM(540, [500, "?"], answer=40), PV(540)]),
    ],
    "exit": [
        _made(258),
        S(["Build 307: 3 flats, no rods, 7 cubes.", "The tens column is empty: 0 tens."], ["Draw 3 squares and 7 dots. Write 0 in tens."], "“307 has 0 tens.”",
          [PV(307), PWM(307, [300, 7])]),
    ],
})

warm(L, [
    W("In this box we add 40 and 30.", ["40 is 4 tens. 30 is 3 tens.", "4 tens and 3 tens is 7 tens.", "Write 70."],
      "4 + 3 = 7, so 4 tens + 3 tens = 7 tens.", "Frame: “4 tens and 3 tens is ___ tens.”", "Give rods of 10.",
      "Writing 7. Response: “7 tens is 70.”", [BUN(70), NL(0, 100, 10, jumps=[[40, 70, "+30"]])],
      S(["Lay 4 rods and 3 rods. Count in 10s: 70."], ["Jump 3 tens from 40 on a number line: 50, 60, 70."], "“4 + 3 = 7, so 40 + 30 = 70.”",
        [BUN(70), NL(0, 100, 10, jumps=[[40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]])])),
    W("In this box we find the triangle.", ["Count the sides of each shape.", "A triangle has 3 sides.", "Circle it."],
      "A triangle has 3 straight sides and 3 corners.", "Frame: “This is a triangle. It has 3 sides.”", "Give shape cards to hold.",
      "Circling a shape with 4 sides. Response: “Count the sides. A triangle has 3.”", [SH2(["triangle", "square", "pentagon"])],
      S(["Make a triangle with 3 straws."], ["Draw a triangle. Tick its 3 sides."], "“3 sides: a triangle.”", [SH2(["triangle"])])),
    W("In this box we count the money.", ["Start with 50.", "Count on: 60, 70, 75.", "Write 75 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 4 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[50, 10, 10, 5])],
      S(["Lay out 50, 10, 10 and 5 dh.", "Count on: 50, 60, 70, 75."], ["Draw the coins. Jump on a number line: 50, 60, 70, 75."],
        "“Big coins first. Count on.”", [MONEY(coins=[50, 10, 10, 5]), NL(0, 80, 5, labels=[0, 50, 60, 70, 75], marks=[50, 60, 70, 75])])),
    W("In this box we find how much longer.", ["The pencil is 14 cm. The crayon is 9 cm.", "Find the gap: 14 − 9.", "5 cm."],
      "How much longer is the difference: the bigger take away the smaller.", "Frame: “The pencil is ___ cm longer.”", "Lay a 14 cm strip and a 9 cm strip side by side.",
      "Writing 23 (added). Response: “Longer by: find the gap.”", [CMP("crayon", 9, "pencil", 14, "cm", answer=5)],
      S(["Line up a 14 cm and a 9 cm strip.", "Measure the part that sticks out: 5 cm."], ["Draw 2 bars. The gap is 14 − 9 = 5."], "“The gap is the difference.”",
        [CMP("crayon", 9, "pencil", 14, "cm", answer=5), NL(0, 15, jumps=[[9, 14, "+5"]])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first, then the place value chart, then the part-whole model.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[40, 70, "+30"]]}, {"k": "base10", "a": 40, "b": 30, "op": "+"}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [50, 10, 10, 5]}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 60, 70, 75], "marks": [50, 60, 70, 75]}, {"k": "pvchart", "digits": 50}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 9}, {"label": "pencil", "value": 14}], "diff": "?", "unit": "cm", "answer": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[9, 14, "+5"]]}, {"k": "hundred", "shade": [9, 14], "window": [1, 20]}],
    ],
    "prereq": [
        [{"k": "base10", "a": 60, "op": "show"}, {"k": "pvchart", "digits": 60}, {"k": "arrowcards", "n": 60, "split": True}],
        [{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}, {"k": "arrowcards", "n": 400, "split": True}],
        [{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
    ],
    "ido": [
        [{"k": "base10", "a": 548, "op": "show"}, {"k": "pvchart", "digits": 548}, {"k": "partwhole", "whole": 548, "parts": [500, 40, 8]}],
        [{"k": "base10", "a": 316, "op": "show"}, {"k": "pvchart", "digits": 316}, {"k": "partwhole", "whole": 316, "parts": [300, 10, 6]}],
    ],
    "wedo": [
        [{"k": "base10", "a": 605, "op": "show"}, {"k": "pvchart", "digits": 605}, {"k": "partwhole", "whole": 605, "parts": [600, 5]}],
        [{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342}, {"k": "arrowcards", "n": 342, "split": True}],
        [{"k": "base10", "a": 214, "op": "show"}, {"k": "pvchart", "digits": 214}, {"k": "partwhole", "whole": 327, "parts": [214, "?"], "answer": 113}],
        [{"k": "partwhole", "whole": "?", "parts": [200, 70, 5], "answer": 275}, {"k": "base10", "a": 275, "op": "show"}, {"k": "pvchart", "digits": 275}],
    ],
    "youdo": [
        [{"k": "base10", "a": 431, "op": "show"}, {"k": "pvchart", "digits": 431}, {"k": "partwhole", "whole": 431, "parts": [400, 30, 1]}],
        [{"k": "base10", "a": 529, "op": "show"}, {"k": "pvchart", "digits": 529}, {"k": "partwhole", "whole": 529, "parts": [500, 20, 9]}],
        [{"k": "base10", "a": 270, "op": "show"}, {"k": "pvchart", "digits": 270}, {"k": "partwhole", "whole": 270, "parts": [200, 70]}],
        [{"k": "partwhole", "whole": "?", "parts": [500, 20, 7], "answer": 527}, {"k": "base10", "a": 527, "op": "show"}, {"k": "pvchart", "digits": 527}],
        [{"k": "base10", "a": 540, "op": "show"}, {"k": "pvchart", "digits": 540}, {"k": "arrowcards", "n": 540, "split": True}],
        [{"k": "base10", "a": 573, "op": "show"}, {"k": "pvchart", "digits": 573}, {"k": "partwhole", "whole": 573, "parts": [351, "?"], "answer": 222}],
        [{"k": "base10", "a": 222, "op": "show"}, {"k": "pvchart", "digits": 222}, {"k": "arrowcards", "n": 222, "split": True}],
        [{"k": "partwhole", "whole": 540, "parts": [500, "?"], "answer": 40}, {"k": "base10", "a": 540, "op": "show"}, {"k": "pvchart", "digits": 540}],
    ],
    "exit": [
        [{"k": "base10", "a": 258, "op": "show"}, {"k": "pvchart", "digits": 258}, {"k": "partwhole", "whole": 258, "parts": [200, 50, 8]}],
        [{"k": "base10", "a": 307, "op": "show"}, {"k": "pvchart", "digits": 307}, {"k": "partwhole", "whole": 307, "parts": [300, 7]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 40, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[40, 70, "+30"]]}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]}]),
        ({"k": "coins", "coins": [50, 10, 10, 5]}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 60, 70, 75], "marks": [50, 60, 70, 75]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 9}, {"label": "pencil", "value": 14}], "diff": "?", "unit": "cm", "answer": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[9, 14, "+5"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 60, "op": "show"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 6, "ones": 0}),
        ([{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}], {"k": "pvchart", "digits": 400}),
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
    ],
    "ido": [
        ([{"k": "base10", "a": 548, "op": "show"}, {"k": "pvchart", "digits": 548}], {"k": "pvchart", "digits": 548}),
        ([{"k": "base10", "a": 316, "op": "show"}, {"k": "pvchart", "digits": 316}], {"k": "pvchart", "digits": 316}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 605}, {"k": "partwhole", "whole": 605, "parts": [600, 5]}),
        ({"k": "pvchart", "digits": 342}, [{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342}]),
        ([{"k": "base10", "a": 214, "op": "show"}, {"k": "pvchart", "digits": 214}], {"k": "partwhole", "whole": 327, "parts": [214, "?"], "answer": 113}),
        ([{"k": "base10", "a": 275, "op": "show"}, {"k": "pvchart", "digits": 275}], {"k": "partwhole", "whole": "?", "parts": [200, 70, 5], "answer": 275}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 431, "op": "show"}, {"k": "pvchart", "digits": 431}], {"k": "pvchart", "digits": 431}),
        ([{"k": "base10", "a": 529, "op": "show"}, {"k": "pvchart", "digits": 529}], {"k": "pvchart", "digits": 529}),
        ({"k": "pvchart", "digits": 270}, {"k": "partwhole", "whole": 270, "parts": [200, 70]}),
        ([{"k": "base10", "a": 527, "op": "show"}, {"k": "pvchart", "digits": 527}], {"k": "partwhole", "whole": "?", "parts": [500, 20, 7], "answer": 527}),
        ([{"k": "base10", "a": 540, "op": "show"}, {"k": "pvchart", "digits": 540}], {"k": "pvchart", "digits": 540}),
        ([{"k": "base10", "a": 573, "op": "show"}, {"k": "pvchart", "digits": 573}], {"k": "partwhole", "whole": 573, "parts": [351, "?"], "answer": 222}),
        ([{"k": "base10", "a": 222, "op": "show"}, {"k": "pvchart", "digits": 222}], {"k": "pvchart", "digits": 222}),
        ([{"k": "base10", "a": 540, "op": "show"}, {"k": "pvchart", "digits": 540}], {"k": "partwhole", "whole": 540, "parts": [500, "?"], "answer": 40}),
    ],
    "exit": [
        ([{"k": "base10", "a": 258, "op": "show"}, {"k": "pvchart", "digits": 258}], {"k": "pvchart", "digits": 258}),
        ([{"k": "base10", "a": 307, "op": "show"}, {"k": "pvchart", "digits": 307}], {"k": "pvchart", "digits": 307}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='point', prompt='Point to the triangle.', correct_when='Points to the triangle', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'pentagon'], 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['65 dirhams', '75 dirhams', '85 dirhams'], answer='75 dirhams', correct_when='Points to or taps 75 dirhams: 75 dirhams', tool={'k': 'coins', 'coins': [50, 10, 10, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 cm (fingers or the 5 card): 5 cm (14 − 9 = 5)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 9}, {'label': 'pencil', 'value': 14}], 'diff': '?', 'unit': 'cm', 'answer': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'base10', 'a': 60, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 (number cards, arrow cards or base ten): 400', tool={'k': 'base10', 'a': 400, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'base10', 'a': 100, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ hundreds ___ tens ___ ones.', correct_when='Says 5 hundreds 4 tens 8 ones (or holds up the number cards): 5 hundreds 4 tens 8 ones. The number is 548', tool={'k': 'base10', 'a': 548, 'op': 'show'}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ hundreds ___ ten ___ ones.', correct_when='Says 3 hundreds 1 ten 6 ones (or holds up the number cards): 3 hundreds 1 ten 6 ones. The number is 316', tool={'k': 'base10', 'a': 316, 'op': 'show'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[604, 605, 606], answer=605, correct_when='Shows 605 dates (number cards, arrow cards or base ten): 605 dates (6 hundreds, 0 tens, 5 ones)', tool={'k': 'base10', 'a': 605, 'op': 'show'}),
        dict(mode='point', prompt='Point to 342 crayons.', correct_when='Points to Circle 3 boxes of 100, 4 boxes of 10 and 2 single crayons', tool={'k': 'base10', 'a': 342, 'op': 'show'}),
        dict(mode='point', prompt='Point to the hidden pieces.', correct_when='Points to 1 hundred, 1 ten, 3 ones are hidden', tool={'k': 'base10', 'a': 214, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[274, 275, 276], answer=275, correct_when='Shows 275 (number cards, arrow cards or base ten): 275', tool={'k': 'partwhole', 'whole': '?', 'parts': [200, 70, 5], 'answer': 275}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[430, 431, 432], answer=431, correct_when='Points to or taps 431: 431', tool={'k': 'base10', 'a': 431, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[528, 529, 530], answer=529, correct_when='Points to or taps 529: 529', tool={'k': 'base10', 'a': 529, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[260, 270, 280], answer=270, correct_when='Shows 270 dates (number cards, arrow cards or base ten): 270 dates', tool={'k': 'base10', 'a': 270, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[526, 527, 528], answer=527, correct_when='Shows 527 (number cards, arrow cards or base ten): 527', tool={'k': 'partwhole', 'whole': '?', 'parts': [500, 20, 7], 'answer': 527}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hundreds.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ tens.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ ones.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}], correct_when='Says 5 hundreds, 4 tens, 0 ones (or holds up the number cards): 5 hundreds, 4 tens, 0 ones', tool={'k': 'base10', 'a': 540, 'op': 'show'}),
        dict(mode='point', prompt='Point to the hidden pieces.', correct_when='Points to 2 hundreds, 2 tens, 2 ones are hidden', tool={'k': 'base10', 'a': 573, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tamim right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Aisha uses 10 tens for 1 hundred. Both make 222', tool={'k': 'base10', 'a': 222, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'partwhole', 'whole': 540, 'parts': [500, '?'], 'answer': 40}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ hundreds ___ tens ___ ones.', correct_when='Says 2 hundreds 5 tens 8 ones (or holds up the number cards): 2 hundreds 5 tens 8 ones. The number is 258', tool={'k': 'base10', 'a': 258, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hundreds.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ tens.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': '___ ones.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 3 hundreds, 0 tens, 7 ones (or holds up the number cards): 3 hundreds, 0 tens, 7 ones (0 tens)', tool={'k': 'base10', 'a': 307, 'op': 'show'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the hundreds, tens and ones line is done; students write the number
add_problem(L, "wedo", dict(wide=True, prompt="What number is shown?", svg=B10(3, 6, 2, s=10),
                            work=eqs("3 hundreds 6 tens 2 ones", "The number is {B}."), a="362",
                            notes="Partly worked: the first line is done. Students write the number."),
            dict(intro="In this problem we finish the last step.", point="The first line is done: 3 hundreds, 6 tens, 2 ones. Students write the number: 362.",
                 steps=["Read the first line together: 3 hundreds, 6 tens, 2 ones.", "Touch the flats, rods and cubes: 300, 360, 362.", "Students write 362."],
                 say="“The first line is done. 3 hundreds, 6 tens and 2 ones. What is the number?”",
                 student="“3 hundreds, 6 tens and 2 ones make 362.”", ell="Frame: “The number is ___.”", tier2="Build 362 with real base 10 first.",
                 watch="Writing 11 (counting pieces). Response: “What is a flat worth? A rod?”",
                 stuck="Reteach the prerequisite: count in 100s, then 10s, then 1s. Touch each piece and say its value.",
                 tools=[{"k": "base10", "a": 362, "op": "show"}, {"k": "pvchart", "digits": 362}]),
            dict(concrete=["Build 362 with base 10: 3 flats, 6 rods, 2 cubes.", "Count the flats in 100s, the rods in 10s, the cubes in 1s."],
                 visual=["Draw a place value chart. Write 3, 6, 2."], say="“Count the hundreds, then the tens, then the ones.”",
                 tools=[PV(362)]),
            best=[{"k": "base10", "a": 362, "op": "show"}, {"k": "pvchart", "digits": 362}, {"k": "arrowcards", "n": 362, "split": True}],
            tools=([{"k": "base10", "a": 362, "op": "show"}, {"k": "pvchart", "digits": 362}], {"k": "pvchart", "digits": 362}),
            nopencil=dict(mode='tap', card='number', prompt='Point to the right number.', choices=[263, 326, 362], answer=362, correct_when='Points to or taps 362: 362', tool={'k': 'base10', 'a': 362, 'op': 'show'}),
            at=0)
_V = "Reteach the prerequisite: count in 100s, then 10s, then 1s. Touch each piece and say its value."
_P = "Reteach the prerequisite: add the parts. Build each part with base 10 and put them together."
_HID = "Reteach the prerequisite: whole take away a part. Build the whole, cover the pieces you see, count what is left."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count in 100s with flats."), (None, "Reteach the prerequisite: 10 tens make 100. Lay 10 rods on a flat.")],
    "ido": [(None, _V), (None, "Reteach the prerequisite: sort pieces into flats, rods and cubes before counting.")],
    "wedo": [(None, None), (None, "Reteach the prerequisite: 0 holds a place. Build 605: no rods, so write 0 tens."),
             (None, "Reteach the prerequisite: the first digit is the hundreds. Build 342 before circling."), (None, _HID), (None, _P)],
    "youdo": [(None, _V), (None, "Reteach the prerequisite: sort pieces into flats, rods and cubes before counting."),
              (None, "Reteach the prerequisite: 0 holds a place. No single dates: write 0 ones."), (None, _P),
              (None, "Reteach the prerequisite: draw a flat as a square, a rod as a stick, a cube as a dot."), (None, _HID),
              (None, "Reteach the prerequisite: 10 tens make 100. Swap 10 rods for 1 flat."), (None, _HID)],
    "exit": [("“Read it yourself. Count the hundreds, tens and ones.”", _V), ("“Read it yourself. How many tens in 307?”", "Reteach the prerequisite: 0 holds a place. Build 307: no rods.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "What number is shown?" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
