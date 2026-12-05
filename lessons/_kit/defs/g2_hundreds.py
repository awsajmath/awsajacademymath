"""G2 · Hundreds (support block).
Sources: WRM Y3 Autumn Block 1 Step 4 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 hundred flats and
ten rods, labeled boxes and bags of 100, and big number tracks in 100s. Multiples of 100 only (no 253: that is Step 8)."""
import svg
from lessons import yes_no, _gd, coins_svg
from defs._cc_b2 import poly
from defs._yb03 import eq, eqs, calc, picks, W, boxes, flats, rods, ntrack, shown, _w

BAG = dict(label="100", w=78, h=60)


def bags(n, per_row=5, color="#fde2a7"):
    return boxes(n, "100", w=78, h=60, per_row=per_row, color=color)


L = dict(
    id="G2_Hundreds", warm_h=30, check_h=48,
    tools=["flat", "rod", "pvchart", "numberline", "bundles"],
    grade="Grade 2",
    title="Hundreds",
    ican="I can count in 100s and say how many tens are in a hundred.",
    ccss="2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 4",
    warm_domains=["Shapes", "Money", "Time", "Word problems"],
    prereq=[
        dict(q=f'How many? Count in 10s.<div class="vis">{rods(4, s=8)}</div>' + eq("{B}"), a="40", slide="4 tens. How many? ___"),
        dict(q="What is 10 more than 90?" + eq("{B}"), a="100", slide="What is 10 more than 90? ___"),
        dict(q=f'Count in 100s.<div class="vis">{flats(3, s=8)}</div>' + eq("{B}"), a="300", slide="Count the hundreds. ___"),
    ],
    intro=dict(
        vocab=[("hundred", "10 tens, a flat (100)"), ("ten", "10 ones, a rod (10)"), ("thousand", "10 hundreds (1,000)")],
        svg=svg.side_by_side(flats(1, s=11), rods(10, s=11, gap=4), gap=40),
        rule="10 tens = 1 hundred. Count in 100s: 100, 200, 300 … 900, 1,000.",
        stem="There are ___ tens in 100. There are ___ tens in ___.",
    ),
    ido=[
        dict(prompt="What number is shown? Count in 100s.", svg=flats(5, s=9, per_row=3),
             work=eq("{B}"), a="500 (5 hundreds)",
             notes="DO: Touch each flat: '100, 200, 300, 400, 500.' SAY: 'Each flat is one hundred. 5 hundreds is 500.' Write 500 with 2 zeros: no tens, no ones."),
        dict(wide=True, prompt="How many tens are in 200?", svg=svg.side_by_side(flats(2, s=10), gap=10),
             work=eqs("100 = {B} tens", "200 = {B} tens"), a="100 = 10 tens, 200 = 20 tens",
             notes="DO: Count the ten-columns in one flat: 10. SAY: '10 tens make 1 hundred.' Second flat: 10 more tens. SAY: '10 tens and 10 tens is 20 tens. There are 20 tens in 200.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Which shows 100? Circle A or B.",
             svg=svg.stack(svg.side_by_side(svg._svg(34, 80, '<text x="4" y="52" font-family="Andika, sans-serif" font-size="30" font-weight="700">A</text>'), rods(10, s=8, gap=4), gap=6),
                           svg.side_by_side(svg._svg(34, 80, '<text x="4" y="52" font-family="Andika, sans-serif" font-size="30" font-weight="700">B</text>'), rods(9, s=8, gap=4), gap=6), gap=14),
             work=picks("A", "B"), a="A (10 tens = 100). B is 9 tens = 90.",
             notes="ASK: 'Count the tens in A: 10, 20 … 100. In B?' (90.) SAY: '10 tens make 100. B needs 1 more ten.'"),
        dict(wide=True, prompt="Count in 100s. Complete the track.",   # picture option (decision 8): a flat for each box
             svg=svg.stack(ntrack(["100", "200", "", "400", "", "", "700"]), flats(7, s=6, per_row=7), gap=12).replace("<svg ", '<svg data-write="1" ', 1),
             work="", a="300, 500, 600",
             notes="Choral count in 100s, finger on each box. ASK: 'What comes after 400? How do you know?' (100 more.)"),
        dict(prompt="There are 100 pencils in each box. How many pencils?", svg=bags(4),
             work=eq("{B} pencils"), a="400 pencils",
             notes="Touch each box: '100, 200, 300, 400.' Partners say: 'There are 400 pencils. 4 hundreds.'"),
        dict(prompt="Aisha has 5 bags. Each bag has 100 counters. Aisha gets 2 more bags. How many counters does Aisha have now?",
             svg=svg.stack(bags(5, color="#cfe6f7"), bags(2), gap=14),
             work=eq("{B} counters"), a="700 counters (5 hundreds + 2 hundreds = 7 hundreds)",
             notes="SAY: '5 hundreds and 2 more hundreds.' ASK: 'How many hundreds now?' (7.) 'So how many counters?' (700.)"),
    ],
    youdo=[
        dict(stars=1, prompt="There are 100 balloons in each bag. How many balloons?", svg=bags(6, per_row=3),
             work=eq("{B} balloons"), a="600 balloons"),
        dict(stars=1, prompt="What number is shown?", svg=flats(3, s=9), work=eq("{B}"), a="300"),
        dict(stars=1, wide=True, prompt="Count in 100s. Complete the track.", svg=ntrack(["200", "300", "", "", "600", ""]),
             work="", a="400, 500, 700"),
        dict(stars=2, wide=True, prompt="Count back in 100s. Complete the track.", svg=ntrack(["900", "", "700", "", "500"]),
             work="", a="800, 600"),
        dict(stars=2, prompt="Count the tens. Make groups of 100. Complete.", svg=rods(15, s=8, gap=4),
             work=eqs("{B} hundred", "{B} tens left"), a="1 hundred (1 group of 100) · 5 tens left"),
        dict(stars=2, prompt="Mona counts in 100s from 0. Circle the numbers Mona says.",
             work=picks("500", "50", "900") + picks("99", "1,000", "10"), a="500, 900, 1,000"),
        dict(stars=3, prompt="Amir needs 700 counters. Amir has 400 counters. Each bag has 100 counters. How many more bags does Amir need?",
             svg=bags(4, color="#cfe6f7"), work=eq("{B} more bags"), a="3 more bags (400 + 300 = 700)"),
        dict(stars=3, wide=True, prompt="Tiny says: “I have ten hundreds.” Write the number another way.", svg=flats(10, s=6, per_row=5),
             work=eq("10 hundreds = {B}"), a="1,000"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=eqs("100 = {B} tens", "600 = {B} tens"), a="10 · 60"),
        dict(wide=True, prompt="Mo counts: 8 hundred, 9 hundred, 10 hundred. What is 10 hundred?",
             svg=svg.speech("Mo", "8 hundred, 9 hundred, 10 hundred.", 330), work=eq("10 hundred is {B}."), a="1,000"),
    ],
)

L["warm4"] = [
    W(f'Count the sides.<div class="vis">{poly(5)}</div>' + eq("{B} sides"), "5 sides", "Count the sides of the pentagon. ___ sides", "Shapes", "earlier grade"),
    W(f'Count the money.<div class="vis">{coins_svg([25, 10, 5, 1], grade="Grade 2")}</div>' + eq("{B} dirhams"), "41 dirhams",
      "Count the money: 25 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", "Money", "last term"),
    W(f'Circle the time.<div class="vis">{svg.clock(7, 30)}</div>' + picks("7 o’clock", "half past 7"), "half past 7",
      "Circle the time. 7 o’clock or half past 7?", "Time", "last month"),
    W(f'Noor has 26 stickers. Noor gives away 9. How many stickers are left?<div class="vis">{svg.bar_model([(17, "?"), 9], whole=26, unit=9)}</div>' + eq("{B} stickers"),
      "17 stickers (26 − 9 = 17)", "Noor has 26 stickers. Noor gives away 9. How many are left?", "Word problems", "last week"),
]
L["student_intro"] = "In this lesson we will count in 100s. We will find how many tens are in a hundred."

# ---------- Guide D (Y3 Aut B1 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 4 · Hundreds"
L["guide_url"] = "https://drive.google.com/file/d/1rjL2d3uQ4cQeLmg6HSlqVEzY6DWBKJmd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>10 tens make 1 hundred, so we can count hundreds as single units: “There are ___ tens in 100 and ___ hundreds in ___. So there are ___ tens in ___.”</p>
<div class="dnm"><b>Do not miss:</b> one flat is one hundred (not “1”), and 10 hundreds = 1 thousand.</div>
<h4>Key model</h4><p>Base 10 hundred flat (10 tens inside it) and boxes or bags of 100.</p>
<h4>Avoid</h4><p>Numbers with tens and ones (253): that is Step 8. Dropping zeros (6 for 600).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shapes, money, time, word problems.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Tens as a unit: 4 tens = 40.</li><li>10 more than 90.</li><li>Count flats in 100s.</li></ul>
<div class="dnm"><b>Gate:</b> students must count in 10s to 100 first. If not, run the instructional assistant pre-teach: count forward and back in 10s on a number track, then chant 100s with flats.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>hundred</b> = 10 tens, a flat (100)</li><li><b>ten</b> = 10 ones, a rod (10)</li><li><b>thousand</b> = 10 hundreds (1,000)</li></ul>
<h4>Teacher words</h4><ul><li>“This is one hundred flat. How much is it worth?”</li><li>“How many tens are in 100? In 200?”</li><li>“What comes after 500? After 900?”</li></ul>
<h4>Routine</h4><p>See it (flat), count the tens, say “10 tens = 1 hundred”, write the number. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put 10 rods beside 1 flat: same amount.</li><li>Count flats in 100s.</li><li>Count the tens in 100, then in 200.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting a flat as 1:</b> “Is this a ten or a hundred? Count the tens.”</li><li><b>Writing 5 for 500:</b> “5 hundreds, 0 tens, 0 ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A touches each flat or box, partner B counts in 100s; swap.</p>
<h4>Watch for</h4><ul><li><b>9 rods called 100:</b> count the tens.</li><li><b>Track: 400, 410:</b> “We add 100 each time.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is this one ten or one hundred?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Flats and rods on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 100s, tens in a hundred, ten hundreds is 1,000. Leave Amir's bags until counting in 100s is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>10 tens in 100, 60 tens in 600. Shows: tens in a hundred.</li><li>10 hundred is 1,000. Shows: 10 hundreds is renamed 1 thousand.</li></ul>
<h4>Show call</h4><p>Show 1 flat beside 10 rods. “Are these equal? How do you know? How many tens in the flat?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ tens in 100.” “There are ___ hundreds in ___.” “10 hundreds is equal to 1 thousand.”</p><h4>Support</h4><p>Base 10 flats and rods; a place value chart with a Hundreds column.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have shape cards, play dirham coins (1, 5, 10, 25, 50 dh), a clock and a bar model card on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: hundred, ten, thousand.",
    point="A flat is 10 rods joined, so 10 tens = 1 hundred. We count the flat as one unit: one hundred.",
    ell="Pre-teach 3 words only. Hold up a rod: “ten”. Hold up a flat: “hundred”. Students point and say.",
    student="“There are 10 tens in 100.” Rehearse: choral, partner, on your own.",
    tier2="Model first: lay 10 real rods on top of a flat so students see they match.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count 4 tens.", steps=["Touch each rod.", "Count in 10s: 10, 20, 30, 40.", "Write 40."],
        tools=[{"k": "bundles", "tens": 4, "ones": 0}],
        point="A ten is one unit worth 10.", say="“4 tens. Count in 10s.”",
        ell="Frame: “4 tens is ___.”", tier2="Count real rods in 10s.",
        watch="Writing 4. Response: “4 tens, not 4 ones. Count in 10s.”",
        stuck="Gate: if counting in 10s is not secure, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we find 10 more than 90.", steps=["Show 9 rods.", "Add 1 more rod.", "Count: 10 tens is 100."],
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 100, "+10"]]}],
        point="10 more than 90 is 100: 10 tens.", say="“After 90 comes?”",
        ell="Frame: “10 more than 90 is ___.”", tier2="Count in 10s on a number track.",
        watch="Writing 91. Response: “10 more, not 1 more.”"),
    _gd(intro="In this problem we count hundreds.", steps=["Touch each flat.", "Say 100, 200, 300.", "Write 300."],
        tools=[{"k": "pvchart", "digits": 300}],
        point="Count flats in 100s.", say="“Each flat is one hundred.”",
        ell="Frame: “There are ___ hundreds.”", tier2="Touch and count each flat.",
        watch="Writing 3. Response: “3 hundreds. What is the number?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count hundred flats.",
        steps=["Touch each flat.", "Count in 100s: 100, 200, 300, 400, 500.", "Write 500. Say “5 hundreds is 500.”"],
        tools=[{"k": "pvchart", "digits": 500}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 400, "+100"], [400, 500, "+100"]]}],
        point="Each flat is one hundred, so we count flats in 100s.", say="“This is one hundred. How much are 5 of them?”",
        student="“There are 5 hundreds. The number is 500.”",
        ell="Point to each flat: “one hundred, two hundred …” Students echo.",
        tier2="Give real flats to touch and count.",
        watch="Writing 5. Response: “5 hundreds, 0 tens, 0 ones. Write 500.”"),
    _gd(intro="In this problem we find the tens in 100 and in 200.",
        steps=["Count the tens in one flat: 10.", "Say: 10 tens = 1 hundred.", "Count the tens in 2 flats: 20.", "Write 100 = 10 tens and 200 = 20 tens."],
        tools=[{"k": "bundles", "tens": 20, "ones": 0}, {"k": "pvchart", "digits": 200}],
        point="A flat is 10 tens, so 2 flats are 20 tens.", say="“How many tens in 100? In 200?”",
        student="“There are 20 tens in 200.”",
        ell="Frame: “There are ___ tens in ___.”", tier2="Lay 10 rods on each flat. Count the rods.",
        watch="Saying 2 tens in 200. Response: “2 hundreds. Each hundred is 10 tens.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the picture that shows 100.",
        steps=["Count the rods in A in 10s.", "Count the rods in B in 10s.", "10 tens is 100. Circle A."],
        tools=[{"k": "bundles", "tens": 10, "ones": 0}],
        point="100 is exactly 10 tens.", say="“Count the tens. Is it 10 tens?”",
        student="“A shows 100. 10 tens make 100.”",
        ell="Frame: “A has ___ tens.”", tier2="Lay real rods on the picture.",
        watch="Circling B. Response: “Count B in 10s: 90. Is that 100?”"),
    _gd(intro="In this problem we count in 100s along a track.",
        steps=["Put your finger on 100.", "Add 100 for each box.", "Write 300, 500, 600."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [100, 200, 400, 700]}],
        point="Each step is 1 more hundred.", say="“What comes after 400?”",
        ell="Count aloud together, pointing to each box.", tier2="Put a flat on each box as you count.",
        watch="Writing 410 after 400. Response: “We add 100, not 10.”"),
    _gd(intro="In this problem we count boxes of 100 pencils.",
        steps=["Touch each box.", "Count in 100s: 100, 200, 300, 400.", "Write 400."],
        tools=[{"k": "pvchart", "digits": 400}],
        point="A box of 100 is one hundred, like a flat.", say="“How many hundreds?”",
        student="“There are 400 pencils.”",
        ell="Pre-teach “box” and “pencil”. Frame: “There are ___ pencils.”", tier2="Count on fingers in 100s.",
        watch="Writing 4. Response: “4 boxes of 100. How many pencils?”"),
    _gd(intro="In this problem Aisha gets 2 more bags of 100.",
        steps=["Aisha has 5 hundreds.", "2 more hundreds.", "5 hundreds + 2 hundreds = 7 hundreds.", "Write 700."],
        tools=[{"k": "pvchart", "digits": 500}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [500, 200], "answer": 700}],
        point="Add hundreds like ones: 5 + 2 = 7, so 5 hundreds + 2 hundreds = 7 hundreds.", say="“How many hundreds now?”",
        student="“Aisha has 700 counters.”",
        ell="Frame: “5 hundreds and 2 hundreds is ___ hundreds.”", tier2="Use flats for the bags.",
        watch="Writing 7. Response: “7 bags of 100. How many counters?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count bags of 100 balloons.", steps=["Touch each bag.", "Count in 100s.", "Write 600."],
        tools=[{"k": "pvchart", "digits": 600}],
        point="Count bags of 100 in 100s.", tell="“Each bag is 100, not 1.”",
        ell="Frame: “There are ___ balloons.”", tier2="Touch each bag and say the count.",
        watch="Writing 6. Response: “6 bags of 100. Count in 100s.”"),
    _gd(intro="In this problem we count hundred flats.", steps=["Touch each flat.", "Count 100, 200, 300.", "Write 300."],
        tools=[{"k": "pvchart", "digits": 300}],
        point="Each flat is 100.", tell="“Write 2 zeros: 0 tens, 0 ones.”",
        ell="Frame: “The number is ___.”", tier2="Use real flats.",
        watch="Writing 3. Response: “3 hundreds is 300.”"),
    _gd(intro="In this problem we count on in 100s.", steps=["Read 200, 300.", "Add 100: 400, 500.", "Check: 500 and 100 more is 600.", "Write 700."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [200, 300, 600]}],
        point="Count on in 100s.", tell="“Use the 600 to check.”",
        ell="Count aloud, pointing to each box.", tier2="Give a 100s number line to copy from.",
        watch="Writing 310. Response: “Add 100, not 10.”"),
    _gd(intro="In this problem we count back in 100s.", steps=["Read 900.", "Take away 100: 800.", "Check: 700.", "Take away 100: 600."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [500, 700, 900]}],
        point="★★ Count back in 100s.", tell="“The numbers get smaller. Take away 100 each time.”",
        ell="Frame: “100 less than 900 is ___.”", tier2="Take away one flat at a time.",
        watch="Writing 1,000 after 900. Response: “We count back. 100 less.”"),
    _gd(intro="In this problem we count tens and make groups of 100.", steps=["Count the tens: 15.", "Circle 10 tens: that is 1 group of 100.", "Count the tens left: 5.", "Write 1 and 5."],
        tools=[{"k": "bundles", "tens": 15, "ones": 0}],
        point="★★ 10 tens make 1 hundred, so 15 tens make 1 group of 100 with 5 tens left.", tell="“Circle 10 tens. That is 1 hundred.”",
        ell="Frame: “15 tens make ___ hundred and ___ tens left.”", tier2="Lay real rods on the picture. Move 10 rods onto a flat.",
        watch="Writing 15 groups or 2 groups. Response: “A group of 100 needs 10 tens. How many tens do you have?”"),
    _gd(intro="In this problem we circle the numbers we say when we count in 100s.",
        steps=["Count in 100s from 0: 100, 200 … 1,000.", "Circle each number you say.", "50, 99 and 10 are not in the count."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}],
        point="★★ Multiples of 100 end in 00.", tell="“Say the count. Circle only the numbers you say.”",
        ell="Pre-teach “circle”. Frame: “Mona says ___.”", tier2="Count on a 100s number line and match.",
        watch="Circling 50 or 10. Response: “Do we say 50 when we count in 100s?”"),
    _gd(intro="In this problem Amir needs 700 counters. Amir has 400.",
        steps=["Amir has 4 hundreds.", "Amir needs 7 hundreds.", "Count on: 500, 600, 700.", "That is 3 more bags."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": [400, "?"], "answer": 300}],
        point="★★★ 4 hundreds and 3 hundreds make 7 hundreds.", tell="“Count on in 100s from 400 to 700.”",
        ell="Pre-teach “need” and “more”. Frame: “Amir needs ___ more bags.”", tier2="Use flats: 4 out, add flats to 7.",
        watch="Writing 300 bags. Response: “Each bag is 100. How many bags?”",
        reveals="Uses hundreds as units. Skip if overloaded."),
    _gd(intro="In this problem we write ten hundreds another way.",
        steps=["Count the flats in 100s: 100 … 1,000.", "10 hundreds is 1 thousand.", "Write 1,000."],
        tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
        point="★★★ 10 hundreds = 1 thousand.", tell="“After 900 comes 1,000.”",
        ell="Frame: “10 hundreds is equal to 1 thousand.”", tier2="Count the flats together.",
        watch="Writing 10,000 or 100. Response: “Count in 100s: 900, then?”",
        reveals="Renames 10 hundreds. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the tens in 100 and in 600.", steps=["100 is 10 tens.", "600 is 6 hundreds: 60 tens."],
        tools=[{"k": "bundles", "tens": 60, "ones": 0}],
        point="Tens in a multiple of 100.", ell="Read both sentences aloud.", tier2="Allow flats.",
        watch="Writing 6 tens in 600. Response: “Each hundred is 10 tens.”",
        reveals="Unitizes a hundred as 10 tens."),
    _gd(intro="In this problem we fix Mo's last number.", steps=["After 900 comes 1,000.", "Write 1,000."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}],
        point="10 hundreds is 1 thousand.", ell="Frame: “10 hundred is ___.”", tier2="Count on a 100s line.",
        watch="Writing 10 hundred. Response: “10 hundreds has a new name.”",
        reveals="Renames 10 hundreds as 1 thousand."),
]): p["guide"] = g

# ---------- CCSS test gap (G2 NBT test Q3): loose tens rods, how many groups of 100? (branch tgaps) ----------
L["youdo"].insert(3, dict(stars=2, prompt="Count the tens. How many groups of 100 can you make?", svg=rods(15, s=9, gap=6),
    work=eqs("{B} tens", "{B} group of 100 and {B} tens left"), a="15 tens. 1 group of 100 and 5 tens left.",
    guide=_gd(intro="In this problem there are 15 loose ten rods. We make groups of 100.",
        point="★★ 10 tens make 1 hundred, because 10 rods of 10 is 100 cubes, the same as 1 flat. "
              "15 tens is 10 tens and 5 more tens, so we can make 1 group of 100 with 5 tens left.",
        steps=["Count the rods in 10s: 10, 20 … 150. There are 15 tens.", "Circle 10 rods. That is 1 group of 100.",
               "Count the rods not circled: 5 tens.", "Write 15, 1 and 5."],
        tools=[{"k": "bundles", "tens": 15, "ones": 0}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 150}],
        tell="“Circle 10 rods. 10 tens make 1 hundred.”",
        ell="Frame: “10 tens make 1 hundred. There are ___ tens left.”",
        tier2="Use 15 real rods. Lay 10 rods on a hundred flat to see they match. Then count what is left.",
        watch="Writing 15 groups or 2 groups. Response: “How many tens make 1 hundred? Is 15 enough for 2 hundreds?”")))


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, NLJ, SHAPE, CLK, BAR_PW, COL  # noqa: E402


def _l100(jumps=None, labels="all"):
    t = {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": labels}
    if jumps: t["jumps"] = jumps
    return t


def _up(a, n, s=100):
    return [[a + s * i, a + s * (i + 1), f"+{s}"] for i in range(n)]


FLATS = "Use base 10 flats (or bags of 100 straws)."

close_gaps(L, {
    "prereq": [
        S(["Put out 4 rods. Count in 10s: 10, 20, 30, 40."], ["Draw 4 sticks. Count in 10s."], "“4 tens is 40.”", [BUN(40)]),
        S(["Put out 9 rods. Add 1 more: 10 rods.", "10 rods is the same as 1 flat: 100."], ["Draw a line in 10s. Jump 10 from 90."], "“10 tens make 100.”", [NLJ(0, 100, 10, [[90, 100, "+10"]]), BUN(100)]),
        S([FLATS + " Count them: 100, 200, 300."], ["Draw 3 squares. Count in 100s."], "“3 hundreds is 300.”", [PV(300)]),
    ],
    "ido": [
        S([FLATS + " Touch each one: 100, 200, 300, 400, 500."], ["Draw a line in 100s. Jump 5 times."], "“5 hundreds is 500.”", [PV(500), _l100(_up(0, 5), "ends")]),
        S(["Lay 10 rods on a flat: they cover it. 100 is 10 tens.", "Do it again for a second flat: 20 tens."], ["Draw 2 flats. Split each into 10 rods."], "“1 hundred is 10 tens.”", [BUN(200), PV(200)]),
    ],
    "wedo": [
        S(["Lay 10 rods on a flat: they match. Lay 9 rods: a gap."], ["Count the tens in each picture: 10 and 9."], "“10 tens make 100.”", [BUN(100), BUN(90)]),
        S([FLATS + " Add one flat at a time. Say each number."], ["Draw the track. Write +100 between boxes."], "“Add 100 each time.”", [_l100(_up(100, 6), [100, 200, 400, 700])]),
        S([FLATS + " One flat for each box: 100, 200, 300, 400."], ["Draw 4 boxes. Write the running total."], "“4 hundreds is 400.”", [PV(400)]),
        S([FLATS + " Put out 5. Add 2 more: count 600, 700."], ["Draw a bar: 500 and 200, ? on top."], "“5 hundreds and 2 hundreds is 7 hundreds.”", [BAR_PW("?", [500, 200], "counters"), PV(700)]),
    ],
    "youdo": [
        S([FLATS + " One flat for each bag: count to 600."], ["Draw 6 bags. Write the running total."], "“6 hundreds is 600.”", [PV(600)]),
        S([FLATS + " Count them: 100, 200, 300."], ["Draw the flats. Count in 100s."], "“3 hundreds is 300.”", [PV(300)]),
        S([FLATS + " Add one flat at a time. Say each number."], ["Draw the track. Write +100 between boxes."], "“Add 100 each time.”", [_l100(_up(200, 5), [200, 300, 600])]),
        S(["Put out 15 rods. Lay 10 on a flat: 1 hundred.", "5 rods are left."], ["Draw 15 sticks. Ring 10."], "“10 tens make 1 hundred.”", [BUN(150), PV(150)]),
        S([FLATS + " Start with 9. Take one away at a time."], ["Draw the track. Write −100 between boxes."], "“Count back 100 each time.”", [_l100([[900 - 100 * i, 800 - 100 * i, "−100"] for i in range(4)], [500, 700, 900])]),
        S(["Put out 15 rods. Swap 10 rods for 1 flat.", "1 flat, 5 rods left."], ["Draw 15 sticks. Ring 10."], "“15 tens is 1 hundred and 5 tens.”", [BUN(150)]),
        S(["Say the 100s together with a flat for each: 100, 200 ...", "Stop at each card. Did we say it?"], ["100s end in 00."], "“We say 100, 200 ... 1,000.”", [_l100()]),
        S([FLATS + " Put out 4. Add flats until there are 7.", "Count what you added: 3."], ["Draw a bar of 700: 400 and ?."], "“Count on in 100s from 400.”", [BAR_PW(700, [400, "?"]), _l100(_up(400, 3))]),
        S(["Put out 10 flats. Count: 100 ... 1,000.", "10 hundreds is 1 thousand."], ["Draw 10 squares in a row. Count in 100s."], "“Ten hundreds is 1,000.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}]),
    ],
    "exit": [
        S(["Lay 10 rods on a flat: 10 tens.", "Do it for 6 flats: 60 tens."], ["Draw 1 flat split into 10 rods."], "“1 hundred is 10 tens.”", [BUN(100), BUN(600)]),
        S([FLATS + " Count to 9. Add 1 more: 10 hundreds."], ["Draw a line in 100s. Jump 100 from 900."], "“10 hundreds is 1,000.”", [_l100([[900, 1000, "+100"]])]),
    ],
}, [
    dict(intro="In this box we count the sides of a pentagon.", steps=["Put a dot on one side.", "Count each side once: 5."], point="A pentagon has 5 sides.",
         ell="Frame: “A pentagon has ___ sides.”", tier2="Make it with 5 straws.", watch="Counting a side twice. Response: “Start at the dot.”", tools=[SHAPE("pentagon")],
         support=S(["Make it with 5 straws."], ["Number each side."], "“5 sides.”", [SHAPE("pentagon")])),
    dict(intro="In this box we count the money.", steps=["25.", "35.", "40, 41."], point="Count the biggest coins first, then count on.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use play coins.", watch="Writing 4. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 10, 5, 1]}],
         support=S(["Use play coins. Count on: 25, 35, 40, 41."], ["Write the total under each coin."], "“Count the value.”", [{"k": "coins", "coins": [25, 10, 5, 1]}])),
    dict(intro="In this box we read the clock.", steps=["The long hand is on 6: half past.", "The short hand is past 7.", "Circle half past 7."], point="Long hand on 6: half past.",
         ell="Frame: “It is half past ___.”", tier2="Move the hands on a clock.", watch="Circling 7 o'clock. Response: “Where is the long hand?”", tools=[CLK("7:30")],
         support=S(["Set a clock to 7:00. Move the long hand to 6."], ["Draw the clock. Shade the half."], "“Long hand on 6: half past.”", [CLK("7:30")])),
    dict(intro="In this box we solve a story: Noor gives away stickers.", steps=["Gives away means take away.", "26 − 6 = 20. 20 − 3 = 17."], point="Fewer stickers are left, so subtract.",
         ell="Frame: “Noor has ___ stickers left.”", tier2="Act it out with cubes.", watch="Writing 35 (adds). Response: “Gives away: fewer left.”", tools=[BAR_PW(26, [9, "?"], "stickers"), NLJ(15, 30, 1, [[26, 20, "−6"], [20, 17, "−3"]])],
         support=S(["Build 26. Take away 9: take 6, swap a rod, take 3 more: 17."], ["Draw a line. Jump back 6 to 20, then 3 to 17."], "“Back to 20 first.”", [BAR_PW(26, [9, "?"], "stickers"), BUN(26)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten flats first, then bundles of 10 tens, then the place value chart or number line in 100s.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [25, 10, 5, 1]}, {"k": "numberline", "from": 25, "to": 41, "step": 1, "labels": [25, 35, 40, 41], "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 41, "+1"]]}],
        [{"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [9, "?"], "unit": "stickers"}, {"k": "numberline", "from": 15, "to": 30, "step": 1, "labels": "all", "jumps": [[26, 20, "−6"], [20, 17, "−3"]]}, {"k": "bundles", "tens": 2, "ones": 6}],
    ],
    "prereq": [
        [{"k": "base10", "a": 40, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "pvchart", "digits": 40}],
        [{"k": "base10", "a": 90, "b": 10, "op": "+"}, {"k": "bundles", "tens": 10, "ones": 0}, {"k": "pvchart", "digits": 90}],
        [{"k": "base10", "a": 300, "op": "show"}, {"k": "pvchart", "digits": 300}],
    ],
    "ido": [
        [{"k": "base10", "a": 500, "op": "show"}, {"k": "pvchart", "digits": 500}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 400, "+100"], [400, 500, "+100"]]}],
        [{"k": "base10", "a": 200, "op": "show"}, {"k": "bundles", "tens": 20, "ones": 0}, {"k": "pvchart", "digits": 200}],
    ],
    "wedo": [
        [{"k": "base10", "a": 100, "op": "show"}, {"k": "bundles", "tens": 10, "ones": 0}, {"k": "pvchart", "digits": 100}],
        [{"k": "base10", "a": 100, "b": 600, "op": "+"}, {"k": "pvchart", "digits": 100}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [100, 200, 400, 700]}],
        [{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}],
        [{"k": "pvchart", "digits": 500}, {"k": "base10", "a": 500, "op": "show"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [500, 200], "answer": 700}],
    ],
    "youdo": [
        [{"k": "base10", "a": 600, "op": "show"}, {"k": "pvchart", "digits": 600}],
        [{"k": "base10", "a": 300, "op": "show"}, {"k": "pvchart", "digits": 300}],
        [{"k": "base10", "a": 200, "b": 500, "op": "+"}, {"k": "pvchart", "digits": 200}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [200, 300, 600]}],
        [{"k": "base10", "a": 150, "op": "show"}, {"k": "bundles", "tens": 15, "ones": 0}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 150}],
        [{"k": "base10", "a": 900, "b": 400, "op": "-"}, {"k": "pvchart", "digits": 900}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [500, 700, 900]}],
        [{"k": "base10", "a": 150, "op": "show"}, {"k": "bundles", "tens": 15, "ones": 0}, {"k": "pvchart", "digits": 150}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}, {"k": "countingstick", "step": 100, "from": 0}],
        [{"k": "pvchart", "digits": 400}, {"k": "base10", "a": 400, "b": 300, "op": "+"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[400, 500, "+100"], [500, 600, "+100"], [600, 700, "+100"]]}],
        [{"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
    ],
    "exit": [
        [{"k": "base10", "a": 600, "op": "show"}, {"k": "bundles", "tens": 60, "ones": 0}, {"k": "pvchart", "digits": 600}],
        [{"k": "base10", "a": 900, "b": 100, "op": "+"}, {"k": "pvchart", "digits": 900}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "dots"}),
        ({"k": "coins", "coins": [25, 10, 5, 1]}, {"k": "numberline", "from": 25, "to": 41, "step": 1, "labels": [25, 35, 40, 41], "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 41, "+1"]]}),
        ({"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ([{"k": "base10", "a": 26, "b": 9, "op": "-"}, {"k": "bundles", "tens": 2, "ones": 6}], {"k": "numberline", "from": 15, "to": 30, "step": 1, "labels": "all", "jumps": [[26, 20, "−6"], [20, 17, "−3"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 4, "ones": 0}),
        ([{"k": "base10", "a": 90, "b": 10, "op": "+"}, {"k": "bundles", "tens": 9, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 100, "+10"]]}),
        ([{"k": "base10", "a": 300, "op": "show"}, {"k": "pvchart", "digits": 300}], {"k": "pvchart", "digits": 300}),
    ],
    "ido": [
        ([{"k": "base10", "a": 500, "op": "show"}, {"k": "pvchart", "digits": 500}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 400, "+100"], [400, 500, "+100"]]}),
        ([{"k": "base10", "a": 200, "op": "show"}, {"k": "pvchart", "digits": 200}], {"k": "bundles", "tens": 20, "ones": 0}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
        ([{"k": "base10", "a": 100, "b": 600, "op": "+"}, {"k": "pvchart", "digits": 100}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [100, 200, 400, 700]}),
        ([{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}], {"k": "pvchart", "digits": 400}),
        ([{"k": "base10", "a": 500, "op": "show"}, {"k": "pvchart", "digits": 500}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [500, 200], "answer": 700}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 600, "op": "show"}, {"k": "pvchart", "digits": 600}], {"k": "pvchart", "digits": 600}),
        ([{"k": "base10", "a": 300, "op": "show"}, {"k": "pvchart", "digits": 300}], {"k": "pvchart", "digits": 300}),
        ([{"k": "base10", "a": 200, "b": 500, "op": "+"}, {"k": "pvchart", "digits": 200}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [200, 300, 600]}),
        ([{"k": "base10", "a": 150, "op": "show"}, {"k": "pvchart", "digits": 150}], {"k": "bundles", "tens": 15, "ones": 0}),
        ([{"k": "base10", "a": 900, "b": 400, "op": "-"}, {"k": "pvchart", "digits": 900}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [500, 700, 900]}),
        ([{"k": "base10", "a": 150, "op": "show"}, {"k": "pvchart", "digits": 150}], {"k": "bundles", "tens": 15, "ones": 0}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}),
        ([{"k": "base10", "a": 400, "b": 300, "op": "+"}, {"k": "pvchart", "digits": 400}], {"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": [400, "?"], "answer": 300}),
        ([{"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "digits": 1000}], {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}),
    ],
    "exit": [
        ([{"k": "base10", "a": 600, "op": "show"}, {"k": "pvchart", "digits": 600}], {"k": "bundles", "tens": 10, "ones": 0}),
        ([{"k": "base10", "a": 900, "b": 100, "op": "+"}, {"k": "pvchart", "digits": 900}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['31 dirhams', '41 dirhams', '51 dirhams'], answer='41 dirhams', correct_when='Points to or taps 41 dirhams: 41 dirhams', tool={'k': 'coins', 'coins': [25, 10, 5, 1]}),
        dict(mode='hold_up', card='word', prompt="Show the card: 7 o'clock or half past 7?", choices=["7 o'clock", 'half past 7'], answer='half past 7', correct_when='Shows half past 7: half past 7', tool={'k': 'clock', 'time': '7:30'}),
        dict(mode='hold_up', card='number', prompt='Show how many are left with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 stickers (the number cards): 17 stickers (26 − 9 = 17)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 26, 'parts': [9, '?'], 'unit': 'stickers'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show how many How many? ___ with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'base10', 'a': 40, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'base10', 'a': 90, 'b': 10, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'base10', 'a': 300, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[400, 500, 600], answer=500, correct_when='Points to or taps 500: 500 (5 hundreds)', tool={'k': 'base10', 'a': 500, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show how many tens with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100 = 10 tens, 200 = 20 tens', tool={'k': 'base10', 'a': 200, 'op': 'show'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the card: A or B?', choices=['A', 'B'], answer='A', correct_when='Shows A: A (10 tens = 100). B is 9 tens = 90.', tool={'k': 'base10', 'a': 100, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [599, 600, 601], 'answer': 600, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 300, 500, 600', tool={'k': 'base10', 'a': 100, 'b': 600, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show how many pencils with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 pencils (number cards, arrow cards or base ten): 400 pencils', tool={'k': 'base10', 'a': 400, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show how many counters now with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 counters (number cards, arrow cards or base ten): 700 counters (5 hundreds + 2 hundreds = 7 hundreds)', tool={'k': 'pvchart', 'digits': 500}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show how many balloons with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 balloons (number cards, arrow cards or base ten): 600 balloons', tool={'k': 'base10', 'a': 600, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[200, 300, 400], answer=300, correct_when='Points to or taps 300: 300', tool={'k': 'base10', 'a': 300, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 400, 500, 700', tool={'k': 'base10', 'a': 200, 'b': 500, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show how many groups of 100 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 tens (the number cards): 15 tens. 1 group of 100 and 5 tens left.', tool={'k': 'base10', 'a': 150, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [599, 600, 601], 'answer': 600, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 800, 600', tool={'k': 'base10', 'a': 900, 'b': 400, 'op': '-'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 hundred (fingers or the 1 card): 1 hundred (1 group of 100) · 5 tens left', tool={'k': 'base10', 'a': 150, 'op': 'show'}),
        dict(mode='say', prompt='Tell me the numbers.', frame='They are ___, ___, ___.', correct_when='Says them (or points to them): 500, 900, 1,000', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 more bags (fingers or the 3 card): 3 more bags (400 + 300 = 700)', tool={'k': 'pvchart', 'digits': 400}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'base10', 'a': 1000, 'op': 'show'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 and ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 10 · 60', tool={'k': 'base10', 'a': 600, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'base10', 'a': 900, 'b': 100, 'op': '+'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _flats(n, wedo=False, at=0):
    cnt = ", ".join(str(100 * (i + 1)) for i in range(n))
    if wedo:   # partly worked: the first counts are written; students write the last one
        prob = dict(prompt="What number is shown? Count in 100s.", svg=flats(n, s=9, per_row=4),
                    work=eq(", ".join(str(100 * (i + 1)) for i in range(n - 1)) + ", {B}"), a=f"{100 * n} ({n} hundreds)",
                    notes=f"Partly worked: the first {n - 1} counts are done. Students write the last one.")
        intro, say = "In this problem we finish the count.", f"“The first {n - 1} flats are counted. Touch the last flat. 100 more is ___?”"
    else:
        prob = dict(stars=1, prompt="What number is shown?", svg=flats(n, s=9, per_row=4), work=eq("{B}"), a=f"{100 * n}")
        intro, say = f"In this problem we count {n} flats in 100s.", "“Each flat is 100. Count in 100s.”"
    note = dict(intro=intro, point=f"Each flat is 1 hundred. {n} hundreds is {100 * n}.", steps=["Touch each flat.", f"Count in 100s: {cnt}.", f"Write {100 * n}."],
                say=say, ell=f"Frame: “There are ___ hundreds. The number is ___.”", tier2="Use real flats. Touch each one as you count.",
                watch=f"Writing {n} (the number of flats). Response: “Each flat is 100. Count in 100s.”",
                stuck="Reteach the prerequisite: 10 tens make 100. Lay 10 rods on a flat, then count flats in 100s.",
                tools=[{"k": "pvchart", "digits": 100 * n}, _l100(_up(0, n), "ends")])
    sup = dict(concrete=[FLATS + f" Touch each one: {cnt}."], visual=[f"Draw a line in 100s. Jump {n} times."], say=f"“{n} hundreds is {100 * n}.”",
               tools=[PV(100 * n), _l100(_up(0, n), "ends")])
    add_problem(L, "wedo" if wedo else "youdo", prob, note, sup,
                best=[{"k": "base10", "a": 100 * n, "op": "show"}, {"k": "pvchart", "digits": 100 * n}],
                tools=([{"k": "base10", "a": 100 * n, "op": "show"}, {"k": "pvchart", "digits": 100 * n}], {"k": "pvchart", "digits": 100 * n}),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[100 * n - 100, 100 * n, 100 * n + 100], answer=100 * n,
                              correct_when=f'Shows {100 * n} (number cards, arrow cards or base ten): {100 * n}', tool={'k': 'base10', 'a': 100 * n, 'op': 'show'}),
                at=at)


_flats(4, wedo=True, at=0)     # decision 7: a partly worked We Do 1 (the I Do 1 type)
_flats(7, at=2)                # decision 7: 3 ★ problems that count hundreds in a row (bags, flats, flats)
_H = "Reteach the prerequisite: 10 tens make 100. Lay 10 rods on a flat, then count flats in 100s."
_T = "Reteach the prerequisite: count in 10s to 100 on a hundred square."
_C = "Reteach the prerequisite: count in 100s with flats: 100, 200, 300. Then say the numbers on the track."
fill_teacher(L, {
    "prereq": [(None, None), (None, _T), (None, _H)],
    "ido": [(None, _H), (None, _H)],
    "wedo": [(None, None), (None, _H), (None, _C), (None, _H), (None, "Reteach the prerequisite: count on in 100s from 500. Put 5 flats out, then add 2.")],
    "youdo": [(None, _H), (None, _H), (None, None), (None, _C), (None, _H), (None, "Reteach the prerequisite: count back in 100s with flats. Take one flat away each time."),
              (None, _H), (None, _C), (None, "Reteach the prerequisite: count on in 100s from 400 to 700. Put out flats one at a time."),
              (None, "Reteach the prerequisite: count in 100s to 1,000 with flats.")],
    "exit": [("“Read it yourself. How many tens in 100?”", _H), ("“Read it yourself. What comes after 900?”", "Reteach the prerequisite: count in 100s to 1,000 with flats.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ problems that count hundreds
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits

# g2-sheet-pictures (5 Dec): the A and B rods print large enough to count on paper (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 45, 160, which=[('wedo', 1)])
