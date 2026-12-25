"""G3 · Subtract two 3-digit numbers - more than one exchange.
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step subtracts 4-digit
numbers (Grade 4, 4.NBT.B.4); every problem now subtracts 3-digit numbers within one thousand (3.NBT.A.2), exchanges in the
ones and the tens and across a 0, an H T O chart and column method (defs/_g3_3dig.py). Title "4-digit" -> "3-digit"
(slug kept).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 7 teaching slides, worksheet, TA pre-teach, TA worksheet,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: an H | T | O chart with labeled
place value counters, and the column method on an H T O grid with crossed digits and the new digit written small above
(an exchange), and empty squares to write in. Built by year batch yb28 in the new design (support block, G3 W09)."""
import svg
from lessons import BOX, choices, yes_no, _gd
from defs._yb24 import colm, pvc, side
from defs._g3_3dig import colm, pvc, hto  # noqa: F811 (3-digit: H T O)
from defs._cc_b2 import finish
from defs._yb28 import Wm, calc, fr, mc, tf_rows, learn_intro, fillpics, COLT

PV = lambda d: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": d}

L = dict(
    id="G3_Subtract_two_4_digit_numbers_more_than_one_exchange", slug="g3-subtract-two-4-digit-numbers-more-than-one-exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv1", "pv10", "pv100"],
    grade="Grade 3",
    title="Subtract two 3-digit numbers - more than one exchange",
    ican="I can subtract two 3-digit numbers when I need to exchange more than once.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 7",
    student_intro="In this lesson we will subtract two 3-digit numbers. We exchange when a column does not have enough.",
    warm4=[
        Wm(calc("8 × 4 ="), "32", "8 × 4 = ___", "Times facts", "fluency", calc=True),
        Wm(f'What is the value of the 4 in 347?{fr("{B}")}', "40", "What is the value of the 4 in 347?", "Place value", "last month"),
        Wm(calc("58 + 36 ="), "94", "58 + 36 = ___", "Add", "last week", calc=True),
        Wm(f'A square has sides of 5 cm. Find its perimeter.{fr("{B} cm")}', "20 cm", "A square has sides of 5 cm. Find its perimeter.",
           "Perimeter", "last term"),
    ],
    prereq=[
        dict(q=calc("42 − 18"), a="24", slide="42 − 18 = ___", calc=True),
        dict(q=f'How many tens make 1 hundred?{fr("{B}")}', a="10", slide="1 hundred = ___ tens"),
        dict(q=f'Which column do we start with?{choices(["hundreds", "ones"])}', a="ones", slide="Which column do we start with: hundreds or ones?"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 1 ten for 10 ones (the same value)"), ("difference", "the answer to a subtraction"),
               ("column method", "line up the digits; start with the ones")],
        svg=colm("435", "268", "−", ans="167", exch={1: "3", 2: "2"}, gets=(2, 3), cw=50, rh=50, fs=32),
        rule="Start with the ones. Not enough to subtract? Exchange 1 from the next column for 10. That column now has 1 less.",
        stem="There are not enough ___, so I exchange 1 ___ for 10 ___.",
    ),
    ido=[
        dict(wide=True, prompt="Subtract 435 − 268. Use the place value chart.",
             svg=svg.stack(pvc([(4, 3, 5)], cw=110, r=12), colm("435", "268", "−"), gap=16), a="167"),
        dict(prompt="Subtract 402 − 119. There are no tens.", svg=colm("402", "119", "−"), a="283"),
        dict(prompt="Subtract 500 − 174.", svg=colm("500", "174", "−"), a="326"),
    ],
    wedo=[
        dict(prompt="Subtract 461 − 278.", svg=colm("461", "278", "−"), a="183"),
        dict(prompt="Which subtraction needs 2 exchanges? Circle it.",
             work=mc(["435 − 124", "435 − 136", "435 − 416"]), a="b) 435 − 136 (ones and tens)"),
        dict(prompt="Tamim says: 413 − 234 = 221. Is Tamim right?", svg=colm("413", "234", "−", ans="221"),
             work=yes_no() + fr("413 − 234 = {B}"), a="No. Tamim took the smaller digit from the bigger one. 413 − 234 = 179."),
        dict(prompt="Find the missing digit.", svg=colm("?32", "417", "−", ans="415"), a="8 (832 − 417 = 415)"),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract 725 − 436.", svg=colm("725", "436", "−"), a="289"),
        dict(stars=1, prompt="Subtract 712 − 398. Line up the digits.", svg=colm("712", " 398", "−"), a="314"),
        dict(stars=1, prompt="Subtract 654 − 178. Use the place value chart.", svg=pvc([(6, 5, 4)], cw=120, r=12),
             work=fr("654 − 178 = {B}"), a="476"),
        dict(stars=2, prompt="502 − 263 =", work="", calc=True, a="239"),
        dict(stars=2, prompt="910 − 456 =", work="", calc=True, a="454"),
        dict(stars=2, prompt="Find 803 − 447. Circle the correct answer.", work=mc(["444", "356", "366", "250"]), a="b) 356"),
        dict(stars=3, prompt="A pitcher has 900 ml of juice. Mo fills 2 glasses. Each glass has 258 ml. How much juice is left in the pitcher?",
             work=fr("{B} ml"), a="384 ml (258 + 258 = 516; 900 − 516 = 384)", multistep=True),
        dict(stars=3, prompt="Circle True or False for each one.",
             work=tf_rows("803 − 456 = 347", "401 − 276 = 135", "600 − 358 = 242"), wide=True,
             a="True. False (125). True."),
    ],
    exit=[
        dict(prompt="Subtract 634 − 275.", svg=colm("634", "275", "−"), a="359"),
        dict(prompt="Subtract 702 − 128.", svg=colm("702", " 128", "−"), a="574"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 7 · Subtract two 4-digit numbers - more than one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1EeFSjFi9Lf6zGVFM1ULdsVgC1Ab2oFIM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a column has too few to subtract, we exchange 1 of the next place for 10, and this can happen in more than one column, even across a 0: “There are not enough ___, so I exchange 1 ___ for 10 ___.”</p>
<div class="dnm"><b>Do not miss:</b> the column we take from now has 1 less: use the new digit. Across a 0: 1 hundred becomes 10 tens first, then 1 ten becomes 10 ones.</div>
<h4>Key model</h4><p>A Th | H | T | O chart with place value counters next to the column method. Each crossed counter matches a crossed digit.</p>
<h4>Avoid</h4><p>“Borrow” and “carry”. Taking the smaller digit from the bigger one in every column.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>One exchange: 42 − 18 = 24.</li><li>1 hundred = 10 tens.</li><li>Start with the ones.</li></ul>
<div class="dnm"><b>Gate:</b> if one exchange is not secure, stay on one exchange (the last lesson) with counters before this one.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 1 ten for 10 ones (the same value)</li><li><b>difference</b> = the answer to a subtraction</li><li><b>column method</b> = line up the digits; start with the ones</li></ul>
<h4>Teacher words</h4><ul><li>“Are there enough ones to subtract? No. What do we do?”</li><li>“Exchange 1 ten for 10 ones. Now the tens digit is 1 less.”</li><li>“There are no tens. Exchange 1 hundred for 10 tens first.”</li><li>“How many exchanges did we need?”</li></ul>
<h4>Routine</h4><p>Look at the column. Enough? Subtract. Not enough? Exchange, cross out, write the new digit, then subtract. Move one column left.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>435 − 268: counters and the column side by side; exchange in the ones and in the tens.</li><li>402 − 119: across the 0 in the tens.</li><li>500 − 174: across two zeros.</li></ol>
<h4>Watch for</h4><ul><li><b>Smaller from bigger (2 − 8 → 6):</b> “The top number is the whole. Is there enough?”</li><li><b>Stops at a 0:</b> “No tens. Go next door: 1 hundred = 10 tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a column and asks “Enough?”. Partner B says the stem and does the exchange. Swap each column.</p>
<h4>Watch for</h4><ul><li><b>Forgets the digit is 1 less:</b> “You took one from here. Use the new number.”</li><li><b>Agrees with Tamim:</b> “Can we take 4 ones from 3 ones?”</li></ul>
<h4>If stuck</h4><p>2-digit numbers first (52 − 18), then back to 3 digits.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and a Th H T O chart on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: two exchanges with counters and the column method. Leave the pitcher problem and true or false until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>634 − 275 = 359. Shows: two exchanges in a row.</li><li>702 − 128 = 574. Shows: exchanging across a 0.</li></ul>
<h4>Show call</h4><p>Show 402 − 119 worked out. “Where did each exchange happen? How many were there?” (2)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are not enough ___, so I exchange 1 ___ for 10 ___.” “___ subtract ___ is equal to ___.”</p><h4>Support</h4><p>Place value counters (1, 10, 100), an H | T | O chart, squared paper.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times facts (fluency), place value (last month), add (last week), perimeter (last term).</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: times facts, place value, add, perimeter.",
    ell="Point to the key word in each box: “value”, “perimeter”.", tier2="Multiplication chart for box 1; counters for box 2; base 10 blocks for box 3.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(point="An exchange keeps the value the same: 1 ten is 10 ones. We exchange only when a column does not have enough.",
    ell="Pre-teach exchange, difference, column method. Gesture: hand over 1, get back 10.",
    student="“There are not enough ___, so I exchange 1 ___ for 10 ___.” Choral, partner, alone.",
    tier2="Concrete first: make the top number with counters, exchange real counters, then write the crossed digit.",
    watch="Students who say “borrow”. Response: “We exchange: same value, new form.”")
learn_intro(L, L["student_intro"])

E = "1. Ones: enough? If not, exchange 1 ten. 2. Tens: enough? If not, exchange 1 hundred. 3. Then the hundreds. 4. Read the answer."
finish(L, {
    "prereq": [
        dict(intro="In this problem we subtract with one exchange.", point="1 exchange: 2 ones − 8 ones needs 1 ten: 24.",
             steps=["Ones: 2 − 8: exchange 1 ten for 10 ones. 12 − 8 = 4.", "Tens: 3 − 1 = 2.", "Answer 24."],
             ell="Frame: “There are not enough ones.”", tier2="Counters on a T O chart.",
             watch="Writing 36 (8 − 2). Response: “The top number is the whole. Can we take 8 from 2?”",
             stuck="Gate: if one exchange is shaky, run the instructional assistant pre-teach (52 − 18) first.", tools=[COLT("42", "18")]),
        dict(intro="In this problem we say how many tens are in 1 hundred.", point="1 hundred = 10 tens: an exchange keeps the value.",
             steps=["Show 1 hundred counter.", "Swap it for 10 ten counters.", "Write 10."], ell="Frame: “1 hundred is 10 tens.”",
             tier2="Base 10: lay 10 rods on a flat.", watch="Writing 100. Response: “Count the tens: 10, 20, ... 100. How many tens?”", tools=[PV("100")]),
        dict(intro="In this problem we choose where to start.", point="We start with the ones, so we know if we need to exchange.",
             steps=["Point to the ones column.", "Circle ones."], ell="Point and name: “ones, tens, hundreds.”",
             tier2="Color the ones column.", watch="Circling hundreds. Response: “Start on the right, with the ones.”", tools=[COLT("435", "268")]),
    ],
    "ido": [
        dict(intro="In this problem we subtract 435 − 268 with counters and the column method.",
             point="2 exchanges: ones (5 − 8) and tens (2 − 6). Each crossed counter matches a crossed digit.",
             steps=["Ones: 5 − 8. Not enough: exchange 1 ten. 15 − 8 = 7.", "Tens: 2 − 6. Not enough: exchange 1 hundred. 12 − 6 = 6.", "Hundreds: 3 − 2 = 1.", "Answer 167."],
             say="“Are there enough ones? No. Exchange 1 ten for 10 ones. Now the tens digit is 1 less.”", student="“There are not enough ones, so I exchange 1 ten for 10 ones.”",
             ell="Point to each column as you say its name.", tier2="Students exchange the real counters as you write.",
             watch="Writing 3 in the ones (8 − 5). Response: “5 is the whole here. Is 5 enough to take 8?”", tools=[PV("435"), COLT("435", "268")]),
        dict(intro="In this problem we subtract 402 − 119. There are no tens.",
             point="Across a 0: 1 hundred becomes 10 tens, then 1 ten becomes 10 ones.",
             steps=["Ones: 2 − 9. Not enough. Tens: 0, so go to the hundreds.", "Exchange 1 hundred for 10 tens: 3 hundreds, 10 tens.", "Exchange 1 ten for 10 ones: 9 tens, 12 ones. 12 − 9 = 3.", "Tens: 9 − 1 = 8. Hundreds: 3 − 1 = 2. Answer 283."],
             say="“No tens. Exchange 1 hundred for 10 tens first.”", student="“1 hundred for 10 tens, then 1 ten for 10 ones.”",
             ell="Frame: “There are no ___, so I go to the ___.”", tier2="Counters: do each exchange slowly, one at a time.",
             watch="Exchanging 1 hundred straight to 10 ones. Response: “1 hundred is 10 tens first. Then 1 ten is 10 ones.”", tools=[PV("402"), COLT("402", "119")]),
        dict(intro="In this problem we subtract 500 − 174.", point="Across 2 zeros: exchange step by step from the hundreds down to the ones.",
             steps=["Ones: 0 − 4. No ones, no tens.", "Exchange 1 hundred: 4 hundreds, 10 tens.", "1 ten to 10 ones: 9 tens, 10 ones.", "10 − 4 = 6, 9 − 7 = 2, 4 − 1 = 3. Answer 326."],
             say="“Nothing to take from. Go left until we find a digit.”", student="“500 subtract 174 is equal to 326.”",
             ell="Gesture walking left along the columns.", tier2="Make 500 with 5 hundred counters and exchange them.",
             watch="Writing 474 (0 − 4 = 4). Response: “Can we take 5 from 0? Exchange first.”", tools=[PV("500"), COLT("500", "174")]),
    ],
    "wedo": [
        dict(intro="In this problem we subtract 461 − 278.", point="2 exchanges: ones (1 − 8) and tens (5 − 7).",
             steps=["Ones: exchange 1 ten. 11 − 8 = 3.", "Tens: 5 − 7: exchange 1 hundred. 15 − 7 = 8.", "Hundreds: 3 − 2 = 1.", "Answer 183."],
             ell="Partners: A asks “Enough?”, B says the stem.", tier2="Counters on a printed chart.",
             watch="Forgetting the tens is now 5. Response: “You took 1 ten. Use the new digit.”", tools=[PV("461"), COLT("461", "278")]),
        dict(intro="In this problem we find the subtraction with 2 exchanges.", point="Check each column: is the top digit smaller? Count those columns.",
             steps=["a) 5 − 4, 3 − 2, 4 − 1: 0 exchanges.", "b) 5 − 6, then 2 − 3 after the exchange: 2 exchanges.", "c) only 5 − 6: 1 exchange.", "Circle b."],
             ell="Read each subtraction aloud. Frame: “This needs ___ exchanges.”", tier2="Write each one in a column grid first.",
             watch="Counting only the ones. Response: “After the exchange, the tens has 2. Is 2 enough to take 3?”", tools=[COLT("435", "136")]),
        dict(intro="In this problem we check Tamim's answer.", point="Tamim took the smaller digit from the bigger one in each column. The top number is the whole.",
             steps=["Ones: 3 − 4. Not enough: exchange.", "Do the subtraction again with exchanges: 179.", "Circle No."],
             say="“Can we take 4 ones from 3 ones?”", student="“Tamim is not right. Tamim did 4 − 3, not 3 − 4.”",
             ell="Frame: “Tamim is not right because ___.”", tier2="Make 413 with counters and try to take 4 ones.",
             watch="Agreeing because each column looks right. Response: “Check: 221 + 234. Is it 413?”", tools=[COLT("413", "234")],
             reveals="Whether the student reads the top number as the whole."),
        dict(intro="In this problem we find the missing digit.", point="Work column by column: ones and tens are done, so the hundreds: ? − 4 = 4.",
             steps=["Ones: 2 − 7: exchange 1 ten. 12 − 7 = 5.", "Tens: 2 − 1 = 1.", "Hundreds: ? − 4 = 4, so ? is 8.", "Check: 832 − 417 = 415."],
             ell="Frame: “___ subtract 4 is equal to 4.”", tier2="Use counters: how many hundreds take 4 to leave 4?",
             watch="Writing 0 (4 − 4). Response: “What do we take 4 from to leave 4?”", tools=[COLT("832", "417")]),
    ],
    "youdo": [
        dict(intro="In this problem we subtract 725 − 436.", point="★ 2 exchanges: ones (5 − 6) and tens (1 − 3). Answer 289.",
             steps=E, tell="“Ask in every column: are there enough?”", ell="Frame: “There are not enough ___.”",
             tier2="Counters on a chart for the ones and tens.", watch="Writing 1 in the ones (6 − 5). Response: “Top is the whole. Exchange.”",
             tools=[COLT("725", "436")]),
        dict(intro="In this problem we subtract 712 − 398.", point="★ Line up the 8 under the ones. 2 exchanges in a row: 314.",
             steps="1. 398: 8 under the ones. 2. Ones and tens both need an exchange. 3. Hundreds: 6 − 3 = 3. 4. Answer 314.",
             tell="“Line up the ones first. Look out: 2 exchanges in a row.”", ell="Frame: “The 8 goes under the ___.”",
             tier2="Label the grid Th H T O.", watch="Lining up 398 on the left. Response: “Where are the ones of 398?”", tools=[COLT("712", "398")]),
        dict(intro="In this problem we subtract 654 − 178 with counters.", point="★ Exchange 1 ten (4 − 8), then 1 hundred (4 − 7): 476.",
             steps="1. Ones: exchange 1 ten. 14 − 8 = 6. 2. Tens: 4 − 7: exchange 1 hundred. 14 − 7 = 7. 3. Hundreds: 5 − 1 = 4.",
             tell="“Cross out a counter when you exchange it.”", ell="Frame: “I exchange 1 ___ for 10 ___.”",
             tier2="Real counters on a chart.", watch="Writing 486 (forgets the tens is 4). Response: “You exchanged 1 ten. How many tens now?”",
             tools=[PV("654"), COLT("654", "178")]),
        dict(intro="In this problem we subtract 502 − 263 on the grid.", point="★★ Exchanges in the ones and across the 0 tens: 239.",
             steps="1. Write the column on the grid. 2. Ones: 2 − 3: no tens, exchange 1 hundred, then 1 ten. 3. Keep going: 239.",
             tell="“A 0 in the top number: go next door.”", ell="Frame: “There are no tens, so I go to the hundreds.”",
             tier2="Counters for the across-0 step.", watch="Writing 361 (smaller from bigger). Response: “Can we take 3 from 2?”",
             tools=[COLT("502", "263")]),
        dict(intro="In this problem we subtract 910 − 456 on the grid.", point="★★ 2 exchanges with a 0: 454.",
             steps="1. Write the column. 2. Ones: 0 − 6: exchange 1 ten. 3. Tens: 0 − 5: exchange 1 hundred. 4. 454.",
             tell="“A 0 in the top number: exchange from the next column.”", ell="Frame: “1 hundred for 10 tens, then 1 ten for 10 ones.”",
             tier2="Make 910 with counters.", watch="Writing 546 (0 − 6 = 6). Response: “Exchange first. Top is the whole.”",
             tools=[COLT("910", "456")]),
        dict(intro="In this problem we choose the correct answer.", point="★★ 803 − 447 = 356: exchange across the 0.",
             steps="1. Work out 803 − 447 in a column. 2. 2 exchanges, across the 0. 3. Hundreds: 7 − 4 = 3. 4. Circle b) 356.",
             tell="“Look out: 444 takes the smaller digit from the bigger one.”", ell="Read the 4 answers aloud.",
             tier2="Check each answer by adding it to 447.", watch="Circling 444. Response: “Can we take 7 from 3?”",
             tools=[COLT("803", "447")]),
        dict(intro="In this problem we find the juice left in the pitcher.", point="★★★ 2 steps: 2 glasses = 258 + 258 = 516 ml. Then 900 − 516 = 384 ml.",
             steps="1. Add the 2 glasses: 516 ml. 2. Subtract from 900 on the grid. 3. Exchange across the zeros: 384 ml.",
             tell="“First find how much juice Mo pours. Then subtract.”", ell="Pre-teach “glass”, “pitcher”, “left”. Frame: “There is ___ ml left.”",
             tier2="Draw a bar: 900 ml, with 258 and 258 taken away.", watch="Doing only 900 − 258. Response: “How many glasses?”",
             tools=[{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [258, 258, "?"], "unit": "ml"}, COLT("900", "516")],
             reveals="Plans a 2-step problem. Skip if overloaded."),
        dict(intro="In this problem we check if each subtraction is true.", point="★★★ Work out each one, or check with addition: 135 + 276 = 411, not 401, so it is false (401 − 276 = 125).",
             steps="1. Work out each subtraction. 2. Same answer: True. 3. Different answer: False.",
             tell="“Check by adding: the answer + the number you took away = the top number.”", ell="Teach True = right, False = not right.",
             tier2="Do one line at a time on the grid.", watch="Calling 135 true. Response: “Add 135 + 276. Do we get 401?”",
             tools=[COLT("803", "456"), COLT("401", "276"), COLT("600", "358")], reveals="Checks answers. Skip if overloaded."),
    ],
    "exit": [
        dict(intro="In this problem we subtract 634 − 275.", point="2 exchanges: 359.", ell="Read the problem aloud once.",
             tier2="Allow counters; no adult prompting.", watch="Smaller from bigger in a column. Note who does it.",
             reveals="Exchanges in more than one column.", tools=[COLT("634", "275")]),
        dict(intro="In this problem we subtract 702 − 128.", point="Across the 0: 574.", ell="Point to the 0 in the tens.",
             tier2="Allow a Th H T O label.", watch="Stopping at the 0. Note it for tomorrow.", reveals="Exchanges across a 0.",
             tools=[COLT("702", "128")]),
    ],
})
fillpics(L, secs=("ido",))  # the counter chart over the column; column grids keep their write-in sizing


def _crop(s, dx=32):
    """pvc keeps a left margin for a sign; with one row there is no sign, so crop it (keeps the chart centered)."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="[\d.]+" height="[\d.]+"', s)
    w, h = float(m.group(1)), float(m.group(2))
    return s.replace(m.group(0), f'viewBox="{dx} 0 {w-dx:.0f} {h:.0f}" width="{w-dx:.0f}" height="{h:.0f}"', 1)


L["ido"][0]["svg"] = side(_crop(pvc([(4, 3, 5)], cw=128, r=10)), colm("435", "268", "−"))  # 5 counters a row fit the cell
L["youdo"][2]["svg"] = _crop(pvc([(6, 5, 4)], cw=96, r=10), dx=32)
for _i, _t in ((3, "502 − 263 ="), (4, "910 − 456 =")):
    L["youdo"][_i].update(prompt=f"{_t} {BOX}", work="", calc=True)
L["youdo"][3]["wide"] = True
L["youdo"][4]["wide"] = True
L["youdo"][2]["svg"] = _crop(pvc([(6, 5, 4)], cw=140, r=11), dx=32)  # 5 counters a row fit the cell

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
S = lambda concrete, visual, say, ideas, tools: _gd(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
MAKE = lambda top, bot: [f"Make {top} with place value counters on a Th | H | T | O chart.", "Start with the ones. Not enough? Swap 1 counter from the next column for 10.",
                         f"Take away {bot}, one column at a time.", "Count what is left."]
VIS = ["Draw the counters in a chart.", "Cross out 1 counter and draw 10 in the next column for each exchange.", "Write the new digit small above the crossed digit."]
_SUP = {
    "prereq": [
        S(MAKE("42", "18"), VIS[:2], "“2 ones: not enough. Exchange 1 ten for 10 ones.”", "Use 4 ten rods and 2 cubes.", [PV("42"), COLT("42", "18")]),
        S(["Take 1 hundred flat.", "Lay 10 ten rods on it: they cover it.", "Count the rods: 10."], ["Draw 1 hundred square.", "Split it into 10 strips."], "“1 hundred is 10 tens: same value.”", "Count in 10s to 100 on fingers.", [PV("100"), {"k": "bundles", "tens": 10, "ones": 0}]),
        S(["Put a counter in each column.", "Put your finger on the right: the ones."], ["Color the ones column.", "Draw an arrow from right to left."], "“We start with the ones, so we know if we need to exchange.”", "Say the columns from the right: ones, tens, hundreds.", [COLT("435", "268")]),
    ],
    "ido": [
        S(MAKE("435", "268"), VIS, "“Each crossed counter matches a crossed digit.”", "Do the ones exchange, stop, then the hundreds.", [PV("435"), COLT("435", "268")]),
        S(MAKE("402", "119"), VIS, "“No tens: 1 hundred becomes 10 tens, then 1 ten becomes 10 ones.”", "Do 42 − 19 first.", [PV("402"), COLT("402", "119")]),
        S(MAKE("500", "174"), VIS, "“Walk left until you find a digit. Exchange step by step.”", "Do 50 − 17 first.", [PV("500"), COLT("500", "174")]),
    ],
    "wedo": [
        S(MAKE("461", "278"), VIS, "“You took 1 ten. Use the new tens digit.”", "Check: 183 + 278 = 461.", [PV("461"), COLT("461", "278")]),
        S(["Make 435 with counters.", "For each choice, look at each column: is the top digit smaller?", "Put a sticky note on each column that needs an exchange."], ["Write each subtraction in a grid.", "Circle the columns where the top digit is smaller."],
          "“Count the columns that need an exchange.”", "Check b) column by column with counters.", [COLT("435", "136"), COLT("435", "416")]),
        S(["Make 413 with counters.", "Try to take 4 ones from 3 ones: not enough.", "Exchange and finish: 179."], ["Write Tamim's answer.", "Add 221 + 234: is it 413?"], "“The top number is the whole. Take from the top.”", "Check by adding.", [PV("413"), COLT("413", "234")]),
        S(["Make the bottom number, 417, and the answer, 415, with counters.", "Put them together: 832.", "The hundreds: 8."], ["Write ? − 4 = 4 for the hundreds.", "Count on from 4 to find ?."], "“What do we take 4 from to leave 4?”", "Use addition: 415 + 417.", [COLT("832", "417"), {"k": "column", "op": "+", "a": 415, "b": 417}]),
    ],
    "youdo": [
        S(MAKE("725", "436"), VIS, "“Ask in every column: are there enough?”", "Check: 289 + 436 = 725.", [PV("725"), COLT("725", "436")]),
        S(MAKE("712", "398"), VIS, "“Line up the ones first. 2 exchanges in a row.”", "Label the grid H T O before you write.", [PV("712"), COLT("712", "398")]),
        S(MAKE("654", "178"), VIS, "“Cross out a counter when you exchange it.”", "Do the ones, stop and check, then the tens.", [PV("654"), COLT("654", "178")]),
        S(MAKE("502", "263"), VIS, "“A 0 in the top number: go next door.”", "Check: 239 + 263 = 502.", [PV("502"), COLT("502", "263")]),
        S(MAKE("910", "456"), VIS, "“Two zeros: walk left until you find a digit.”", "Do 90 − 45 first.", [PV("910"), COLT("910", "456")]),
        S(MAKE("803", "447"), VIS, "“Not enough? Exchange. A 0? Go next door.”", "Add each choice to 447. Which makes 803?", [PV("803"), COLT("803", "447")]),
        S(["Fill a pitcher with 900 ml of water (or use 9 cubes, 1 cube = 100 ml).", "Pour 2 glasses of 258 ml: 516 ml.", "Subtract: 900 − 516 = 384 ml."], ["Draw a bar: 900 ml.", "Mark 258 and 258.", "The rest is ?"],
          "“First how much is poured. Then how much is left.”", "Do step 1, stop, check, then step 2.", [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [258, 258, "?"], "unit": "ml", "answer": 384}, COLT("900", "516")]),
        S(["Work out each line with counters or the column method.", "Same answer: True. Different: False."], ["Check each line by adding: answer + bottom number = top number."], "“Adding checks subtracting.”", "Do 1 line at a time; cover the others.", [COLT("401", "276"), {"k": "column", "op": "+", "a": 135, "b": 276}]),
    ],
    "exit": [
        S(MAKE("634", "275"), VIS[:2], "“Not enough? Exchange.”", "Exit ticket: support only after the student tries alone.", [PV("634"), COLT("634", "275")]),
        S(MAKE("702", "128"), VIS[:2], "“No tens: exchange 1 hundred first.”", "Exit ticket: support only after the student tries alone.", [PV("702"), COLT("702", "128")]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 by 4.", steps=["Read 8 × 4.", "Double 8: 16. Double again: 32.", "Write 32."], point="× 4 is double, then double again.",
        ell="Frame: “8 × 4 = ___.”", tier2="Multiplication chart.", watch="Writing 12 (adds). Response: “8 groups of 4.”", tools=[{"k": "multchart", "hit": [8, 4]}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}],
        support=dict(concrete=["Make 8 rows of 4 counters.", "Count in 4s: 4, 8 ... 32."], visual=["Draw 8 rows of 4 dots.", "Count in 4s."], say="“Double 8 is 16. Double 16 is 32.”", ideas="Use 4 × 8: the same answer.", tools=[{"k": "array", "rows": 8, "cols": 4, "showTotal": True}])),
    _gd(intro="In this box we find the value of the 4 in 347.", steps=["Say the columns: hundreds, tens, ones.", "The 4 is in the tens.", "It is worth 40."], point="A digit's value depends on its column: 4 tens is 40.",
        ell="Frame: “The 4 is in the ___ column. It is worth ___.”", tier2="Place value counters.", watch="Writing 4. Response: “4 what? Which column is it in?”", tools=[PV("347")],
        support=dict(concrete=["Build 347 with place value counters.", "Point to the 4 ten counters: 40."], visual=["Write 347 in an H T O chart.", "Circle the 4. Read the column name."], say="“4 in the tens is 40.”", ideas="Count the tens in 10s: 10, 20, 30, 40.",
                     tools=[PV("347")])),
    _gd(intro="In this box we add 58 and 36.", steps=["Ones: 8 + 6 = 14. Exchange 10 ones.", "Tens: 5 + 3 + 1 = 9.", "Write 94."], point="14 ones is 1 ten and 4 ones, so the tens go up by 1.",
        ell="Frame: “58 + 36 = ___.”", tier2="Base 10 blocks.", watch="Writing 814 (no exchange). Response: “14 ones: exchange 10 ones.”", tools=[{"k": "column", "op": "+", "a": 58, "b": 36}],
        support=dict(concrete=["Make 58 and 36 with base 10 blocks.", "Exchange 10 ones for 1 ten.", "Count: 9 tens, 4 ones."], visual=["Draw a number line.", "Jump 30 from 58 to 88, then 6 to 94."], say="“10 ones make 1 ten.”",
                     ideas="Round to check: 60 + 40 = 100, close.", tools=[{"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 58, 88, 94, 100], "jumps": [[58, 88, "+30"], [88, 94, "+6"]]}])),
    _gd(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5 = 20.", "Write 20 cm."], point="Perimeter is the distance all the way around, so we add the 4 sides.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the square and label each side.", watch="Writing 25 (area). Response: “Perimeter goes around the edge.”", tools=[{"k": "grid", "cols": 7, "rows": 7}],
        support=dict(concrete=["Make a square with 4 straws of 5 cm.", "Lay them in a line: 20 cm."], visual=["Draw the square.", "Write 5 on each side.", "Count on in 5s around it."], say="“Walk around the edge: 5, 10, 15, 20.”", ideas="Use 4 × 5 = 20.", tools=[{"k": "grid", "cols": 7, "rows": 7}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (27 Nov): restored and adapted (Tim: "as long as it does not add to our CCSS gaps"): 3-digit numbers within
# one thousand (3.NBT.A.2), back on the Grade 3 calendar (qa/OFFGRADE_27nov.md, "Restored and adapted").
hto(L)

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [8]}, {"k": "multchart", "hit": [8, 4]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "347"}, {"k": "base10", "a": 347, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 347, "split": True}],
        [{"k": "base10", "a": 58, "b": 36, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 58, "b": 36}, {"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 58, 88, 94, 100], "jumps": [[58, 88, "+30"], [88, 94, "+6"]]}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "areatiles", "cols": 7, "rows": 7}, {"k": "geoboard", "size": 6}],
    ],
    "prereq": [
        [{"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": "42", "b": "18", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "42"}],
        [{"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "100"}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "column", "op": "-", "a": "435", "b": "268", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 167}],
    ],
    "ido": [
        [{"k": "base10", "a": 435, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "435", "b": "268", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "435"}],
        [{"k": "base10", "a": 402, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "402", "b": "119", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "402"}],
        [{"k": "base10", "a": 500, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "500", "b": "174", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "500"}],
    ],
    "wedo": [
        [{"k": "base10", "a": 461, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "461", "b": "278", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "461"}],
        [{"k": "column", "op": "-", "a": "435", "b": "136", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 299}],
        [{"k": "base10", "a": 413, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "413", "b": "234", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "413"}],
        [{"k": "base10", "a": 415, "b": 417, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "832", "b": "417", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 415}],
    ],
    "youdo": [
        [{"k": "base10", "a": 725, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "725", "b": "436", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "725"}],
        [{"k": "base10", "a": 712, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "712", "b": "398", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "712"}],
        [{"k": "base10", "a": 654, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "654", "b": "178", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "654"}],
        [{"k": "base10", "a": 502, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "502", "b": "263", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}],
        [{"k": "base10", "a": 910, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "910", "b": "456", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "910"}],
        [{"k": "base10", "a": 803, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "803", "b": "447", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "803"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [258, 258, "?"], "unit": "ml"}, {"k": "barbuilder", "story": "A pitcher has 900 ml of juice. Mo fills 2 glasses. Each glass has 258 ml. How much juice is left in the pitcher?", "target": {"mode": "partwhole", "whole": 900, "parts": [258, 258, "?"], "unit": "ml"}}, {"k": "column", "op": "-", "a": "900", "b": "516", "mode": "steps"}],
        [{"k": "base10", "a": 135, "b": 276, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "803", "b": "456", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 135}],
    ],
    "exit": [
        [{"k": "base10", "a": 634, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "634", "b": "275", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "634"}],
        [{"k": "base10", "a": 702, "op": "show", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": "702", "b": "128", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "702"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "347"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "347"}),
        ({"k": "base10", "a": 58, "b": 36, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 58, 88, 94, 100], "jumps": [[58, 88, "+30"], [88, 94, "+6"]]}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 7, "rows": 7}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "42"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "42"}),
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "100"}),
        ({"k": "column", "op": "-", "a": "435", "b": "268", "mode": "steps"}, {"k": "column", "op": "-", "a": "435", "b": "268", "mode": "steps"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "435"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "435"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "402"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "402"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "500"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "500"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "461"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "461"}),
        ({"k": "column", "op": "-", "a": "435", "b": "136", "mode": "steps"}, {"k": "column", "op": "-", "a": "435", "b": "136", "mode": "steps"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "413"}, {"k": "base10", "a": 413, "op": "show", "cols": ["H", "T", "O"]}),
        ({"k": "column", "op": "-", "a": "832", "b": "417", "mode": "steps"}, {"k": "base10", "a": 415, "b": 417, "op": "+", "cols": ["H", "T", "O"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "725"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "725"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "712"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "712"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "654"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "654"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "910"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "910"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "803"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "803"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [258, 258, "?"], "unit": "ml", "answer": 384}, {"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [258, 258, "?"], "unit": "ml"}),
        ({"k": "column", "op": "-", "a": "401", "b": "276", "mode": "steps"}, {"k": "base10", "a": 135, "b": 276, "op": "+", "cols": ["H", "T", "O"]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "634"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "634"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "702"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "702"}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('ido', 0)], 46, 170)
