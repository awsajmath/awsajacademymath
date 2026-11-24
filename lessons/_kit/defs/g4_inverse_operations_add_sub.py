"""G4 · Inverse operations (addition and subtraction). Support block lesson (G4 W12).
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 5 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb08.py): bar models
(whole on top, parts below) and part-whole models. Numbers kept to 4 digits for SPED/ELL; the method is the same."""
from lessons import BOX, SBOX, choices, yes_no, _gd
from defs._yb08 import bar, pw, row, col, frame, big
from defs._w09_g3g4 import fbars, R, C1, C2

BM = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
FF = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}

L = dict(
    id="G4_Inverse_operations_add_sub", warm_h=30, check_h=48,
    tools=["barmodel", "column", "partwhole", "factfamily"],
    grade="Grade 4",
    title="Inverse operations (addition and subtraction)",
    ican="I can use the inverse to find a missing number and to check my answer.",
    ccss="4.NBT.B.4",
    wrm="WRM Year 5 · Autumn Block 2 · Step 5",
    student_intro="In this lesson we will use the inverse. Subtraction undoes addition, and addition undoes subtraction.",
    warm4=[
        dict(q='<p class="big">12 × 6 =</p>', a="72", slide="12 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete the equivalent fraction.<p class="frame">1/3 = {BOX}/12</p>', a="4", slide="1/3 = ___/12", strand="Fractions", when="last week"),
        dict(q=f'Round 58,617 to the nearest 1,000.<p class="frame">{BOX}</p>', a="59,000", slide="Round 58,617 to the nearest 1,000.",
             strand="Place value", when="last term"),
        dict(q=f'Circle the factors of 18.{choices(["4", "6", "9", "5"])}', a="6 and 9",
             slide="Circle the factors of 18: 4, 6, 9, 5.", strand="Factors and multiples", when="last month"),
    ],
    prereq=[
        dict(q=f'Round 6,212 to the nearest 100.<p class="frame">{BOX}</p>', a="6,200", slide="Round 6,212 to the nearest 100."),
        dict(q=f'Estimate 5,993 + 4,011. Round to the nearest 1,000.<p class="frame">{BOX}</p>', a="6,000 + 4,000 = 10,000", slide="Estimate 5,993 + 4,011."),
        dict(q=f'Complete the part-whole model.<div class="vis">{pw("800", ["500", None], r=40)}</div>', a="300", slide="800 = 500 + ___"),
    ],
    intro=dict(
        vocab=[("inverse", "the operation that undoes it: add and subtract"), ("fact family", "3 numbers, 2 add facts, 2 subtract facts"),
               ("check", "use the inverse to see if an answer is right")],
        svg=row(pw("9,251", ["6,834", "2,417"], r=48, fs=24), bar([2417, 6834], 9251, w=420), gap=40),
        rule="Addition is the inverse of subtraction. Subtraction is the inverse of addition. Whole − part = the other part.",
        stem="___ + ___ = ___, so ___ − ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="2,417 + 6,834 = 9,251. Write the other facts in the fact family.", svg=bar([2417, 6834], 9251, w=480),
             work=frame(f'6,834 + 2,417 = {BOX}') + frame(f'9,251 − 6,834 = {BOX}') + frame(f'9,251 − 2,417 = {BOX}'),
             a="9,251 · 2,417 · 6,834",
             notes="SAY: 'The whole is 9,251. The parts are 2,417 and 6,834.' Add the parts in either order: the whole. Take one part from the whole: the other part. 'Addition is the inverse of subtraction.'"),
        dict(wide=True, prompt="7,125 − 1,641 = 5,484. Circle the addition that is the inverse.",
             svg=pw("7,125", ["1,641", "5,484"], r=48, fs=24), work=choices(["7,125 + 1,641", "5,484 + 7,125", "1,641 + 5,484"]),
             a="1,641 + 5,484 (= 7,125)",
             notes="ASK: 'Which number is the whole?' (7,125: we started with it.) SAY: 'To undo the subtraction, add the two parts: 1,641 + 5,484 = 7,125.' Adding the whole to a part gives more than the whole."),
        dict(wide=True, prompt="Find the missing part.", svg=bar([2777, 3188, None], 8050, w=560),
             work=frame(f'8,050 − 2,777 = {BOX}') + frame(f'{BOX} − 3,188 = {BOX}'), a="5,273 · 5,273 − 3,188 = 2,085",
             notes="SAY: 'Whole − part = the other parts.' 8,050 − 2,777 = 5,273. Then 5,273 − 3,188 = 2,085. Check: 2,777 + 3,188 + 2,085 = 8,050. ASK: 'Could we add the two parts first?' (Yes: 8,050 − 5,965.)"),
    ],
    wedo=[
        dict(prompt="Check 5,485 + 4,410 = 9,895. Subtract.", work='<p class="big">9,895 − 4,410 =</p>', calc=True, a="5,485 (so the addition is correct)",
             notes="Partners: A does the subtraction in columns, B checks. ASK: 'Did we get back to 5,485?' (Yes, so the addition is correct.)"),
        dict(prompt="Ron works out 320 + 719 = 1,039. Circle 2 subtractions that check it.", work=choices(["1,039 − 719", "320 − 1,039", "719 − 320", "1,039 − 320"]),
             a="1,039 − 719 and 1,039 − 320",
             notes="ASK: 'What is the whole?' (1,039.) 'A check starts with the whole and takes away a part.' 320 − 1,039 starts with a part; 719 − 320 has no whole."),
        dict(prompt="Tommy works out 2,350 + 1,903 = 3,253. Show Tommy is wrong.", svg=bar([2350, 1903], 3253, w=400),
             work=frame(f'3,253 − 1,903 = {BOX}') + frame(f'The correct total is {BOX}'), a="1,350, not 2,350. Correct total: 4,253.",
             notes="SAY: 'If 3,253 is right, 3,253 − 1,903 gives back 2,350.' It gives 1,350: wrong. Tommy forgot the exchange: 2,350 + 1,903 = 4,253."),
        dict(prompt="Dora says, “I subtract 1,210 from my number. I get 1,210.” What is Dora's number?", svg=pw(None, ["1,210", "1,210"], r=46, fs=24),
             work=frame(f'{BOX}'), a="2,420",
             notes="ASK: 'What is the whole?' (Dora's number: unknown.) The parts are 1,210 and 1,210. 'To undo subtract 1,210, add 1,210.' 1,210 + 1,210 = 2,420."),
    ],
    youdo=[
        dict(stars=1, prompt="4,096 − 2,356 = 1,740. Circle the addition that checks it.", work=choices(["4,096 + 2,356", "1,740 + 2,356", "4,096 + 1,740"]),
             a="1,740 + 2,356"),
        dict(stars=1, prompt="Complete the fact family.", svg=bar([1200, 1800], 3000, w=380),
             work=frame(f'1,800 + 1,200 = {BOX}') + frame(f'3,000 − 1,200 = {BOX}'), a="3,000 · 1,800"),
        dict(stars=1, prompt="Find the missing part.", svg=bar([2500, None], 6000, w=400), a="3,500"),
        dict(stars=2, prompt="Work out.", work='<p class="big">763 + 4,072 =</p>', calc=True, a="4,835 (check: 4,835 − 763 = 4,072)"),
        dict(stars=2, prompt="8,711 − 1,053 = 7,658. Write the addition that checks it.", work=frame(f'{BOX} + 1,053 = {BOX}'), a="7,658 + 1,053 = 8,711"),
        dict(stars=2, prompt="Find the missing number.", work=frame(f'{BOX} − 2,450 = 3,600'), a="6,050"),
        dict(stars=3, prompt="Alex says, “I add 4,550 to my number. I get 7,460.” What is Alex's number?", svg=bar([None, 4550], 7460, w=400), a="2,910"),
        dict(stars=3, prompt="Find the missing part.", svg=bar([1250, None, 4600], 9000, lens=[2, 2.4, 3.4], w=480), a="3,150"),
    ],
    exit=[
        dict(wide=True, prompt="1,346 + 2,518 = 3,864. Write a subtraction that checks it.", work=frame(f'3,864 − {BOX} = {BOX}'), a="3,864 − 2,518 = 1,346 (or 3,864 − 1,346 = 2,518)"),
        dict(wide=True, prompt="Find the missing part.", svg=bar([4265, None], 15000, w=480), a="10,735"),
    ],
)

# ---------- Guide D (Y5 Aut B2 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 5 · Inverse operations (addition and subtraction)"
L["guide_url"] = "https://drive.google.com/file/d/1ArvcJPbIUcboBg0IYTOL1XUFTsswoDUt/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Addition and subtraction undo each other, so we use the inverse to find a missing number and to check an answer: “___ + ___ = ___, so ___ − ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> find the whole first. A subtraction check starts with the whole. Whole − part = the other part.</div>
<h4>Key model</h4><p>The bar model (whole on top, parts below) and the part-whole model, beside the 4 facts of the fact family.</p>
<h4>Avoid</h4><p>“Opposite” for inverse. Adding the whole and a part to “check”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, fractions, place value, factors.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Round 6,212 to the nearest 100: 6,200.</li><li>Estimate 5,993 + 4,011: about 10,000.</li><li>800 = 500 + 300.</li></ul>
<div class="dnm"><b>Gate:</b> if column addition with exchange is not secure, a check will not catch errors. Run the TA pre-teach: part-whole facts with 3-digit numbers.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inverse</b> = the operation that undoes it</li><li><b>fact family</b> = 3 numbers, 2 add facts, 2 subtract facts</li><li><b>check</b> = use the inverse to see if an answer is right</li></ul>
<h4>Teacher words</h4><ul><li>“Which number is the whole?”</li><li>“Whole − part = the other part.”</li><li>“Use the inverse to check.”</li></ul>
<h4>Routine</h4><p>Find the whole, draw the bar, write the fact, use the inverse, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One bar, 4 facts: the fact family of 2,417 + 6,834 = 9,251.</li><li>Choose the inverse addition for a subtraction: add the two parts.</li><li>Missing part from a whole with 3 parts.</li></ol>
<h4>Watch for</h4><ul><li><b>Whole + part as the inverse:</b> “Is the answer bigger than the whole?”</li><li><b>Part − whole:</b> “Start with the whole.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the whole and the parts, partner B writes the inverse fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Tommy (no exchange):</b> “Check it: did we get back to the part?”</li><li><b>Dora (subtracts again):</b> “To undo subtract, add.”</li></ul>
<h4>If stuck</h4><p>Use 3-digit numbers on the same bar, then put the 4-digit numbers back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Bar model strips and column grid paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: name the whole, write the inverse fact, find a missing part. Leave the ★★★ problems until the bar model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3,864 − 2,518 = 1,346. Shows: chooses the inverse check.</li><li>15,000 − 4,265 = 10,735. Shows: finds a missing part by subtraction.</li></ul>
<h4>Show call</h4><p>“Sam says 4,150 + 2,980 = 6,130.” “Use the inverse to prove it is wrong, then correct it.” (6,130 − 2,980 = 3,150, not 4,150; correct: 7,130.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ + ___ = ___, so ___ − ___ = ___.” “The whole is ___.”</p><h4>Support</h4><p>Bar model strips, a column method grid and place value counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a multiplication chart, fraction strips and a number line.")
L["learn_guide"] = _gd(intro="In this lesson we will use the inverse. Subtraction undoes addition, and addition undoes subtraction.",
    point="One bar shows 4 facts: the parts add to the whole, and the whole minus a part leaves the other part. That is why the inverse can check an answer.",
    ell="Pre-teach 3 words: inverse, fact family, check. Gesture: step forward (add), step back (subtract) to show undo.",
    student="“___ + ___ = ___, so ___ − ___ = ___.” Rehearse: choral, partner, alone.",
    tier2="Use a paper strip: cut it into 2 parts, then put them back together.")
for p, gg in zip(L["prereq"], [
    _gd(intro="In this problem we round 6,212 to the nearest 100.",
        steps=["6,212 is between 6,200 and 6,300.", "Look at the tens: 1.", "1 is less than 5: round down to 6,200."],
        tools=[{"k": "numberline", "from": 6200, "to": 6300, "step": 10, "marks": [6212]}], point="Rounding helps us estimate an answer before checking.",
        say="“Which hundreds is it between?”", ell="Frame: “6,212 is closer to ___.”", tier2="Mark 6,212 on a 6,200 to 6,300 line.",
        watch="Writing 6,300. Response: “Is 6,212 past halfway (6,250)?”"),
    _gd(intro="In this problem we estimate 5,993 + 4,011.",
        steps=["Round 5,993 to 6,000.", "Round 4,011 to 4,000.", "6,000 + 4,000 = 10,000."],
        tools=[COL("+", "5,993", "4,011"), {"k": "numberline", "from": 5000, "to": 7000, "step": 100, "marks": [5993]}],
        point="An estimate tells us if an answer is about right, before the exact check.", say="“What is 5,993 close to?”",
        ell="Frame: “5,993 is close to ___.”", tier2="Mark both numbers on number lines in 1,000s.",
        watch="Writing 9,000. Response: “5,993 rounds up to 6,000.”",
        stuck="Gate: if column addition is not secure, run the TA pre-teach."),
    _gd(intro="In this problem we find a missing part.",
        steps=["The whole is 800.", "One part is 500.", "800 − 500 = 300."],
        tools=[FF(800, [500, "?"]), BM(800, [500, "?"])], point="Whole − part = the other part.", say="“What is the whole? What is the part?”",
        ell="Frame: “800 is 500 and ___.”", tier2="Count on from 500 to 800 in hundreds.",
        watch="Writing 1,300 (adding). Response: “Is the part bigger than the whole?”"),
]): p["guide"] = gg
for p, gg in zip(L["ido"], [
    _gd(intro="In this problem we write the fact family for one bar.",
        steps=["The whole is 9,251.", "Add the parts in the other order: 9,251.", "Whole − 6,834 = 2,417.", "Whole − 2,417 = 6,834."],
        tools=[BM(9251, [2417, 6834]), FF(9251, [2417, 6834])],
        point="One bar shows 4 facts. The parts add to the whole; the whole minus one part is the other.", say="“Which number is the whole?”",
        student="“2,417 + 6,834 = 9,251, so 9,251 − 6,834 = 2,417.”",
        ell="Point to the whole bar, then each part, as you read.", tier2="Cover one part of the bar and ask “What is under here?”",
        watch="Writing 6,834 − 9,251. Response: “Start with the whole.”"),
    _gd(intro="In this problem we choose the inverse of a subtraction.",
        steps=["Find the whole: 7,125.", "The parts are 1,641 and 5,484.", "Add the parts: 1,641 + 5,484 = 7,125.", "Circle 1,641 + 5,484."],
        tools=[FF(7125, [1641, 5484]), BM(7125, [1641, 5484])],
        point="The inverse of a subtraction adds the two parts to get back the whole.", say="“Which addition gives back the whole?”",
        student="“1,641 + 5,484 = 7,125, so it checks the subtraction.”",
        ell="Forced choice per card: “Does it give 7,125?”", tier2="Estimate each card: 7,000 + 2,000 is too big.",
        watch="Circling 7,125 + 1,641. Response: “That is more than the whole.”"),
    _gd(intro="In this problem we find a missing part. The bar has 3 parts.",
        steps=["8,050 − 2,777 = 5,273.", "5,273 − 3,188 = 2,085.", "Check: add all 3 parts: 8,050."],
        tools=[BM(8050, [2777, 3188, "?"]), COL("-", "8,050", "2,777")],
        point="Take each known part from the whole. Adding the 3 parts checks it.", say="“Whole − part = the other parts.”",
        student="“The missing part is 2,085.”",
        ell="Frame: “___ − ___ = ___.”", tier2="Do one subtraction at a time; cover the rest.",
        watch="Adding all the numbers. Response: “Is the missing part bigger than the whole?”"),
]): p["guide"] = gg
for p, gg in zip(L["wedo"], [
    _gd(intro="In this problem we check an addition with subtraction.",
        steps=["Start with the whole: 9,895.", "Subtract a part: 4,410.", "Get 5,485.", "It matches: the addition is correct."],
        tools=[COL("-", "9,895", "4,410"), BM(9895, [5485, 4410])],
        point="If the inverse gives back the other part, the answer is right.", say="“Did we get back to 5,485?”", student="“9,895 − 4,410 = 5,485, so it is correct.”",
        ell="Frame: “It is correct because ___.”", tier2="Column grid with place headings.",
        watch="Subtracting 5,485 − 4,410. Response: “Start with the whole.”"),
    _gd(intro="In this problem we find 2 subtractions that check Ron's addition.",
        steps=["The whole is 1,039.", "Whole − 719 = 320.", "Whole − 320 = 719.", "Circle 1,039 − 719 and 1,039 − 320."],
        tools=[FF(1039, [320, 719]), BM(1039, [320, 719])],
        point="A subtraction check starts with the whole.", say="“Which cards start with the whole?”", student="“1,039 − 719 checks it.”",
        ell="Forced choice per card: “Does it start with 1,039?”", tier2="Draw the bar first.",
        watch="Circling 320 − 1,039. Response: “Can we take a bigger number from a smaller one here?”"),
    _gd(intro="In this problem we show Tommy is wrong.",
        steps=["3,253 − 1,903 = 1,350.", "1,350 is not 2,350: wrong.", "Add again: 2,350 + 1,903 = 4,253."],
        tools=[COL("+", "2,350", "1,903"), COL("-", "3,253", "1,903")],
        point="The inverse catches a mistake: it does not give back the part.", say="“Did the check give back 2,350?”", student="“1,350 is not 2,350, so Tommy is wrong.”",
        ell="Frame: “Tommy is wrong because ___.”", tier2="Estimate first: 2,000 + 2,000 = 4,000.",
        watch="Agreeing with Tommy. Response: “Estimate: is 3,253 close to 4,000?”"),
    _gd(intro="In this problem we find Dora's number.",
        steps=["Dora's number is the whole.", "The parts are 1,210 and 1,210.", "Add the parts: 2,420."],
        tools=[FF("?", [1210, 1210]), BM("?", [1210, 1210])],
        point="To undo subtract, add.", say="“What is the whole?”", student="“Dora's number is 2,420.”",
        ell="Frame: “To undo subtract, I add.”", tier2="Draw a bar with 2 equal parts.",
        watch="Writing 0 (1,210 − 1,210). Response: “Dora's number is the whole. Add the parts.”"),
]): p["guide"] = gg
for p, gg in zip(L["youdo"], [
    _gd(intro="In this problem we choose the addition that checks a subtraction.",
        steps=["The whole is 4,096.", "The parts are 2,356 and 1,740.", "Add the parts: 1,740 + 2,356."],
        tools=[FF(4096, [2356, 1740]), BM(4096, [2356, 1740])], point="Add the two parts to check.",
        tell="“The check adds the two parts.”", ell="Frame: “___ + ___ = 4,096.”",
        tier2="Draw the bar first.", watch="Circling 4,096 + 2,356. Response: “That is more than the whole.”"),
    _gd(intro="In this problem we complete a fact family.",
        steps=["The whole is 3,000.", "1,800 + 1,200 = 3,000.", "3,000 − 1,200 = 1,800."],
        tools=[BM(3000, [1200, 1800]), FF(3000, [1200, 1800])], point="Same 3 numbers, 4 facts.",
        tell="“Look at the bar: the whole is on top.”", ell="Frame: “___ + ___ = ___, so ___ − ___ = ___.”",
        tier2="Cover one part with a finger.", watch="Writing 4,200. Response: “Whole − part.”"),
    _gd(intro="In this problem we find the missing part.",
        steps=["The whole is 6,000.", "One part is 2,500.", "6,000 − 2,500 = 3,500."],
        tools=[BM(6000, [2500, "?"]), COL("-", "6,000", "2,500")], point="Whole − part = the other part.",
        tell="“Subtract the part from the whole.”", ell="Frame: “6,000 − 2,500 = ___.”",
        tier2="Count on from 2,500 to 6,000.", watch="Writing 8,500. Response: “Is the part bigger than the whole?”"),
    _gd(intro="In this problem we add, then check with the inverse.",
        steps=["Line up the ones.", "Add: 763 + 4,072 = 4,835.", "Check: 4,835 − 763 = 4,072."],
        tools=[COL("+", "763", "4,072"), COL("-", "4,835", "763")], point="★★ Work it out, then check it with the inverse: 4,835 − 763 = 4,072.",
        tell="“Line up the ones. 763 has no thousands.”", ell="Frame: “4,835 − 763 = ___, so it is correct.”",
        tier2="Grid paper with place headings.", watch="Lining up 763 under 4,07. Response: “Ones under ones.”"),
    _gd(intro="In this problem we write the addition that checks a subtraction.",
        steps=["The whole is 8,711.", "The parts are 7,658 and 1,053.", "Write 7,658 + 1,053 = 8,711."],
        tools=[FF(8711, [7658, 1053]), COL("+", "7,658", "1,053")], point="★★ The answer plus the part gives the whole.",
        tell="“The answer goes first. The whole goes last.”", ell="Frame: “___ + 1,053 = 8,711.”",
        tier2="Draw the bar first.", watch="Writing 8,711 + 1,053. Response: “Is that more than the whole?”"),
    _gd(intro="In this problem we find a missing start number.",
        steps=["The missing number is the whole.", "The parts are 2,450 and 3,600.", "Add: 2,450 + 3,600 = 6,050."],
        tools=[BM("?", [2450, 3600]), COL("+", "3,600", "2,450")], point="★★ The start of a subtraction is the whole.",
        tell="“The first number in a subtraction is the whole.”", ell="Frame: “___ − 2,450 = 3,600, so ___ + ___ = ___.”",
        tier2="Draw the bar with the whole blank.", watch="Writing 1,150 (subtracting). Response: “Is the whole the biggest number?”"),
    _gd(intro="In this problem we find Alex's number.",
        steps=["The whole is 7,460.", "One part is 4,550.", "7,460 − 4,550 = 2,910."],
        tools=[BM(7460, ["?", 4550]), COL("-", "7,460", "4,550")], point="★★★ To undo add, subtract.", student="“Alex's number is 2,910.”",
        tell="“Alex added. To undo it, subtract.”", ell="Frame: “To undo add, I ___.”",
        tier2="Use the bar: the whole is on top.", watch="Writing 12,010 (adding). Response: “Is 7,460 the whole?”",
        reveals="Uses the inverse to find a start number."),
    _gd(intro="In this problem we find a missing part. The bar has 3 parts.",
        steps=["Add the known parts: 1,250 + 4,600 = 5,850.", "9,000 − 5,850 = 3,150.", "Check: 1,250 + 3,150 + 4,600 = 9,000."],
        tools=[BM(9000, [1250, "?", 4600]), COL("-", "9,000", "5,850")], point="★★★ Two ways: add the parts first, or subtract one at a time.",
        student="“The missing part is 3,150.”",
        tell="“Find the whole. Take away the parts.”", ell="Frame: “9,000 − ___ = ___.”",
        tier2="Subtract one part at a time.", watch="Writing 14,850 (adding all). Response: “The whole is 9,000.”",
        reveals="Chooses an efficient way."),
]): p["guide"] = gg
for p, gg in zip(L["exit"], [
    _gd(intro="In this problem we write a subtraction that checks an addition.",
        steps=["The whole is 3,864.", "Subtract a part: 2,518.", "Get the other part: 1,346."],
        tools=[FF(3864, [1346, 2518]), COL("-", "3,864", "2,518")], point="Choose the inverse check.", ell="Read the prompt aloud once.",
        tier2="Bar strip allowed; no adult prompting.", watch="Writing 2,518 − 3,864. Note who starts with a part.",
        reveals="Chooses the inverse check."),
    _gd(intro="In this problem we find the missing part.",
        steps=["The whole is 15,000.", "15,000 − 4,265 = 10,735."],
        tools=[BM(15000, [4265, "?"]), COL("-", "15,000", "4,265")], point="Find a missing part by subtraction.", ell="Read the prompt aloud once.",
        tier2="Grid paper allowed; no adult prompting.", watch="Writing 19,265 (adding). Note who.",
        reveals="Finds a missing part using subtraction."),
]): p["guide"] = gg
