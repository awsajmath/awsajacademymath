"""G3 · Subtract two 4-digit numbers - more than one exchange.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 7 teaching slides, worksheet, TA pre-teach, TA worksheet,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a Th | H | T | O chart with labeled
place value counters, and the column method on a Th H T O grid with crossed digits and the new digit written small above
(an exchange), and empty squares to write in. Built by year batch yb28 in the new design (support block, G3 W09)."""
import svg
from lessons import BOX, choices, yes_no, _gd
from defs._yb24 import colm, pvc, side
from defs._cc_b2 import finish
from defs._yb28 import Wm, calc, fr, mc, tf_rows, learn_intro, fillpics, COLT

PV = lambda d: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": d}

L = dict(
    id="G3_Subtract_two_4_digit_numbers_more_than_one_exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv1", "pv10", "pv100"],
    grade="Grade 3",
    title="Subtract two 4-digit numbers - more than one exchange",
    ican="I can subtract two 4-digit numbers when I need to exchange more than once.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 7",
    student_intro="In this lesson we will subtract two 4-digit numbers. We exchange when a column does not have enough.",
    warm4=[
        Wm(calc("8 × 4 ="), "32", "8 × 4 = ___", "Times facts", "fluency", calc=True),
        Wm(f'How many hundreds make 1 thousand?{fr("{B}")}', "10", "1 thousand = ___ hundreds", "Place value", "last month"),
        Wm(calc("58 + 36 ="), "94", "58 + 36 = ___", "Add", "last week", calc=True),
        Wm(f'A square has sides of 5 cm. Find its perimeter.{fr("{B} cm")}', "20 cm", "A square has sides of 5 cm. Find its perimeter.",
           "Perimeter", "last term"),
    ],
    prereq=[
        dict(q=calc("402 − 181"), a="221", slide="402 − 181 = ___", calc=True),
        dict(q=f'How many tens make 1 hundred?{fr("{B}")}', a="10", slide="1 hundred = ___ tens"),
        dict(q=f'Which column do we start with?{choices(["thousands", "ones"])}', a="ones", slide="Which column do we start with: thousands or ones?"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 1 ten for 10 ones (the same value)"), ("difference", "the answer to a subtraction"),
               ("column method", "line up the digits; start with the ones")],
        svg=colm("4065", "2128", "−", ans="1937", exch={0: "3", 2: "5"}, gets=(1, 3), cw=50, rh=50, fs=32),
        rule="Start with the ones. Not enough to subtract? Exchange 1 from the next column for 10. That column now has 1 less.",
        stem="There are not enough ___, so I exchange 1 ___ for 10 ___.",
    ),
    ido=[
        dict(wide=True, prompt="Subtract 4,065 − 2,128. Use the place value chart.",
             svg=svg.stack(pvc([(4, 0, 6, 5)], cw=110, r=12), colm("4065", "2128", "−"), gap=16), a="1,937"),
        dict(prompt="Subtract 3,402 − 1,319. There are no tens.", svg=colm("3402", "1319", "−"), a="2,083"),
        dict(prompt="Subtract 5,000 − 1,745.", svg=colm("5000", "1745", "−"), a="3,255"),
    ],
    wedo=[
        dict(prompt="Subtract 4,061 − 1,528.", svg=colm("4061", "1528", "−"), a="2,533"),
        dict(prompt="Which subtraction needs 2 exchanges? Circle it.",
             work=mc(["5,435 − 2,124", "5,435 − 2,136", "5,435 − 1,416"]), a="b) 5,435 − 2,136 (ones and tens)"),
        dict(prompt="Tiny says: 6,013 − 1,834 = 5,821. Is Tiny right?", svg=colm("6013", "1834", "−", ans="5821"),
             work=yes_no() + fr("6,013 − 1,834 = {B}"), a="No. Tiny took the smaller digit from the bigger one. 6,013 − 1,834 = 4,179."),
        dict(prompt="Find the missing digit.", svg=colm("5?32", "2417", "−", ans="3415"), a="8 (5,832 − 2,417 = 3,415)"),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract 7,325 − 2,406.", svg=colm("7325", "2406", "−"), a="4,919"),
        dict(stars=1, prompt="Subtract 7,112 − 398. Line up the digits.", svg=colm("7112", " 398", "−"), a="6,714"),
        dict(stars=1, prompt="Subtract 6,254 − 3,178. Use the place value chart.", svg=pvc([(6, 2, 5, 4)], cw=120, r=12),
             work=fr("6,254 − 3,178 = {B}"), a="3,076"),
        dict(stars=2, prompt="6,502 − 3,263 =", work="", calc=True, a="3,239"),
        dict(stars=2, prompt="9,100 − 4,356 =", work="", calc=True, a="4,744"),
        dict(stars=2, prompt="Find 2,103 − 1,743. Circle the correct answer.", work=mc(["1,360", "360", "460", "1,640"]), a="b) 360"),
        dict(stars=3, prompt="A jug has 1,500 ml of juice. Mo fills 2 glasses. Each glass has 258 ml. How much juice is left in the jug?",
             work=fr("{B} ml"), a="984 ml (258 + 258 = 516; 1,500 − 516 = 984)", multistep=True),
        dict(stars=3, prompt="Circle True or False for each one.",
             work=tf_rows("8,203 − 2,456 = 5,747", "4,301 − 1,276 = 3,135", "6,000 − 2,358 = 3,642"), wide=True,
             a="True. False (3,025). True."),
    ],
    exit=[
        dict(prompt="Subtract 5,634 − 2,745.", svg=colm("5634", "2745", "−"), a="2,889"),
        dict(prompt="Subtract 1,702 − 928.", svg=colm("1702", " 928", "−"), a="774"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 7 · Subtract two 4-digit numbers - more than one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1EeFSjFi9Lf6zGVFM1ULdsVgC1Ab2oFIM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a column has too few to subtract, we exchange 1 of the next place for 10, and this can happen in more than one column, even across a 0: “There are not enough ___, so I exchange 1 ___ for 10 ___.”</p>
<div class="dnm"><b>Do not miss:</b> the column we take from now has 1 less: use the new digit. Across a 0: 1 hundred becomes 10 tens first, then 1 ten becomes 10 ones.</div>
<h4>Key model</h4><p>A Th | H | T | O chart with place value counters next to the column method. Each crossed counter matches a crossed digit.</p>
<h4>Avoid</h4><p>“Borrow” and “carry”. Taking the smaller digit from the bigger one in every column.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>One exchange: 402 − 181 = 221.</li><li>1 hundred = 10 tens.</li><li>Start with the ones.</li></ul>
<div class="dnm"><b>Gate:</b> if one exchange is not secure, stay on one exchange (the last lesson) with counters before this one.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 1 ten for 10 ones (the same value)</li><li><b>difference</b> = the answer to a subtraction</li><li><b>column method</b> = line up the digits; start with the ones</li></ul>
<h4>Teacher words</h4><ul><li>“Are there enough ones to subtract? No. What do we do?”</li><li>“Exchange 1 ten for 10 ones. Now the tens digit is 1 less.”</li><li>“There are no tens. Exchange 1 hundred for 10 tens first.”</li><li>“How many exchanges did we need?”</li></ul>
<h4>Routine</h4><p>Look at the column. Enough? Subtract. Not enough? Exchange, cross out, write the new digit, then subtract. Move one column left.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4,065 − 2,128: counters and the column side by side; exchange in the ones and in the hundreds.</li><li>3,402 − 1,319: across the 0 in the tens.</li><li>5,000 − 1,745: across three zeros.</li></ol>
<h4>Watch for</h4><ul><li><b>Smaller from bigger (2 − 8 → 6):</b> “The top number is the whole. Is there enough?”</li><li><b>Stops at a 0:</b> “No tens. Go next door: 1 hundred = 10 tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a column and asks “Enough?”. Partner B says the stem and does the exchange. Swap each column.</p>
<h4>Watch for</h4><ul><li><b>Forgets the digit is 1 less:</b> “You took one from here. Use the new number.”</li><li><b>Agrees with Tiny:</b> “Can we take 4 ones from 3 ones?”</li></ul>
<h4>If stuck</h4><p>3-digit numbers first (502 − 18), then back to 4 digits.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and a Th H T O chart on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: two exchanges with counters and the column method. Leave the jug problem and true or false until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5,634 − 2,745 = 2,889. Shows: three exchanges in a row.</li><li>1,702 − 928 = 774. Shows: exchanging across a 0.</li></ul>
<h4>Show call</h4><p>Show 3,402 − 1,319 worked out. “Where did each exchange happen? How many were there?” (2)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are not enough ___, so I exchange 1 ___ for 10 ___.” “___ subtract ___ is equal to ___.”</p><h4>Support</h4><p>Place value counters (1, 10, 100, 1,000), a Th | H | T | O chart, squared paper.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times facts (fluency), place value (last month), add (last week), perimeter (last term).</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: times facts, place value, add, perimeter.",
    ell="Point to the key word in each box: “thousand”, “perimeter”.", tier2="Multiplication chart for box 1; counters for box 2; base 10 blocks for box 3.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(point="An exchange keeps the value the same: 1 ten is 10 ones. We exchange only when a column does not have enough.",
    ell="Pre-teach exchange, difference, column method. Gesture: hand over 1, get back 10.",
    student="“There are not enough ___, so I exchange 1 ___ for 10 ___.” Choral, partner, alone.",
    tier2="Concrete first: make the top number with counters, exchange real counters, then write the crossed digit.",
    watch="Students who say “borrow”. Response: “We exchange: same value, new form.”")
learn_intro(L, L["student_intro"])

E = "1. Ones: enough? If not, exchange 1 ten. 2. Tens: enough? If not, exchange 1 hundred. 3. Hundreds, then thousands. 4. Read the answer."
finish(L, {
    "prereq": [
        dict(intro="In this problem we subtract with one exchange.", point="1 exchange: 0 tens − 8 tens needs 1 hundred: 221.",
             steps=["Ones: 2 − 1 = 1.", "Tens: 0 − 8: exchange 1 hundred for 10 tens. 10 − 8 = 2.", "Hundreds: 3 − 1 = 2. Answer 221."],
             ell="Frame: “There are not enough tens.”", tier2="Counters on a Th H T O chart.",
             watch="Writing 8 (8 − 0). Response: “The top number is the whole. Can we take 8 from 0?”",
             stuck="Gate: if one exchange is shaky, run the TA pre-teach (502 − 18) first.", tools=[COLT("402", "181")]),
        dict(intro="In this problem we say how many tens are in 1 hundred.", point="1 hundred = 10 tens: an exchange keeps the value.",
             steps=["Show 1 hundred counter.", "Swap it for 10 ten counters.", "Write 10."], ell="Frame: “1 hundred is 10 tens.”",
             tier2="Base 10: lay 10 rods on a flat.", watch="Writing 100. Response: “Count the tens: 10, 20, ... 100. How many tens?”", tools=[PV("100")]),
        dict(intro="In this problem we choose where to start.", point="We start with the ones, so we know if we need to exchange.",
             steps=["Point to the ones column.", "Circle ones."], ell="Point and name: “ones, tens, hundreds, thousands.”",
             tier2="Color the ones column.", watch="Circling thousands. Response: “Start on the right, with the ones.”", tools=[COLT("4,065", "2,128")]),
    ],
    "ido": [
        dict(intro="In this problem we subtract 4,065 − 2,128 with counters and the column method.",
             point="2 exchanges: ones (5 − 8) and hundreds (0 − 1). Each crossed counter matches a crossed digit.",
             steps=["Ones: 5 − 8. Not enough: exchange 1 ten. 15 − 8 = 7.", "Tens: 5 − 2 = 3.", "Hundreds: 0 − 1. Not enough: exchange 1 thousand. 10 − 1 = 9.", "Thousands: 3 − 2 = 1. Answer 1,937."],
             say="“Are there enough ones? No. Exchange 1 ten for 10 ones. Now the tens digit is 1 less.”", student="“There are not enough ones, so I exchange 1 ten for 10 ones.”",
             ell="Point to each column as you say its name.", tier2="Students exchange the real counters as you write.",
             watch="Writing 3 in the ones (8 − 5). Response: “5 is the whole here. Is 5 enough to take 8?”", tools=[PV("4,065"), COLT("4,065", "2,128")]),
        dict(intro="In this problem we subtract 3,402 − 1,319. There are no tens.",
             point="Across a 0: 1 hundred becomes 10 tens, then 1 ten becomes 10 ones.",
             steps=["Ones: 2 − 9. Not enough. Tens: 0, so go to the hundreds.", "Exchange 1 hundred for 10 tens: 3 hundreds, 10 tens.", "Exchange 1 ten for 10 ones: 9 tens, 12 ones. 12 − 9 = 3.", "Tens: 9 − 1 = 8. Hundreds: 3 − 3 = 0. Thousands: 3 − 1 = 2. Answer 2,083."],
             say="“No tens. Exchange 1 hundred for 10 tens first.”", student="“1 hundred for 10 tens, then 1 ten for 10 ones.”",
             ell="Frame: “There are no ___, so I go to the ___.”", tier2="Counters: do each exchange slowly, one at a time.",
             watch="Exchanging 1 hundred straight to 10 ones. Response: “1 hundred is 10 tens first. Then 1 ten is 10 ones.”", tools=[PV("3,402"), COLT("3,402", "1,319")]),
        dict(intro="In this problem we subtract 5,000 − 1,745.", point="Across 3 zeros: exchange step by step from the thousands down to the ones.",
             steps=["Ones: 0 − 5. No tens, no hundreds.", "Exchange 1 thousand: 4 thousands, 10 hundreds.", "1 hundred to 10 tens: 9 hundreds, 10 tens. 1 ten to 10 ones: 9 tens, 10 ones.", "10 − 5 = 5, 9 − 4 = 5, 9 − 7 = 2, 4 − 1 = 3. Answer 3,255."],
             say="“Nothing to take from. Go left until we find a digit.”", student="“5,000 subtract 1,745 is equal to 3,255.”",
             ell="Gesture walking left along the columns.", tier2="Make 5,000 with 5 thousand counters and exchange them.",
             watch="Writing 5,745 or 4,745 (0 − 5 = 5). Response: “Can we take 5 from 0? Exchange first.”", tools=[PV("5,000"), COLT("5,000", "1,745")]),
    ],
    "wedo": [
        dict(intro="In this problem we subtract 4,061 − 1,528.", point="2 exchanges: ones (1 − 8) and hundreds (0 − 5).",
             steps=["Ones: exchange 1 ten. 11 − 8 = 3.", "Tens: 5 − 2 = 3.", "Hundreds: exchange 1 thousand. 10 − 5 = 5.", "Thousands: 3 − 1 = 2. Answer 2,533."],
             ell="Partners: A asks “Enough?”, B says the stem.", tier2="Counters on a printed chart.",
             watch="Forgetting the tens is now 5. Response: “You took 1 ten. Use the new digit.”", tools=[PV("4,061"), COLT("4,061", "1,528")]),
        dict(intro="In this problem we find the subtraction with 2 exchanges.", point="Check each column: is the top digit smaller? Count those columns.",
             steps=["a) 5 − 4, 3 − 2, 4 − 1, 5 − 2: 0 exchanges.", "b) 5 − 6 and 3 − 3 after the exchange: 2 exchanges.", "c) only 5 − 6: 1 exchange.", "Circle b."],
             ell="Read each subtraction aloud. Frame: “This needs ___ exchanges.”", tier2="Write each one in a column grid first.",
             watch="Counting only the ones. Response: “After the exchange, the tens has 2. Is 2 enough to take 3?”", tools=[COLT("5,435", "2,136")]),
        dict(intro="In this problem we check Tiny's answer.", point="Tiny took the smaller digit from the bigger one in each column. The top number is the whole.",
             steps=["Ones: 3 − 4. Not enough: exchange.", "Do the subtraction again with exchanges: 4,179.", "Circle No."],
             say="“Can we take 4 ones from 3 ones?”", student="“Tiny is not right. Tiny did 4 − 3, not 3 − 4.”",
             ell="Frame: “Tiny is not right because ___.”", tier2="Make 6,013 with counters and try to take 4 ones.",
             watch="Agreeing because each column looks right. Response: “Check: 5,821 + 1,834. Is it 6,013?”", tools=[COLT("6,013", "1,834")],
             reveals="Whether the student reads the top number as the whole."),
        dict(intro="In this problem we find the missing digit.", point="Work column by column: ones and tens are done, so the hundreds: ? − 4 = 4.",
             steps=["Ones: 2 − 7: exchange 1 ten. 12 − 7 = 5.", "Tens: 2 − 1 = 1.", "Hundreds: ? − 4 = 4, so ? is 8.", "Check: 5,832 − 2,417 = 3,415."],
             ell="Frame: “___ subtract 4 is equal to 4.”", tier2="Use counters: how many hundreds take 4 to leave 4?",
             watch="Writing 0 (4 − 4). Response: “What do we take 4 from to leave 4?”", tools=[COLT("5,832", "2,417")]),
    ],
    "youdo": [
        dict(intro="In this problem we subtract 7,325 − 2,406.", point="★ 2 exchanges: ones (5 − 6) and hundreds (3 − 4). Answer 4,919.",
             steps=E, tell="“Ask in every column: are there enough?”", ell="Frame: “There are not enough ___.”",
             tier2="Counters on a chart for the ones and hundreds.", watch="Writing 1 in the ones (6 − 5). Response: “Top is the whole. Exchange.”",
             tools=[COLT("7,325", "2,406")]),
        dict(intro="In this problem we subtract 7,112 − 398.", point="★ 398 has no thousands: line up the 8 under the ones. 3 exchanges: 6,714.",
             steps="1. 398: 8 under the ones. 2. Ones, tens, hundreds all need an exchange. 3. Thousands: 6. 4. Answer 6,714.",
             tell="“Line up the ones first. Look out: 3 exchanges in a row.”", ell="Frame: “The 8 goes under the ___.”",
             tier2="Label the grid Th H T O.", watch="Lining up 398 on the left. Response: “Where are the ones of 398?”", tools=[COLT("7,112", "398")]),
        dict(intro="In this problem we subtract 6,254 − 3,178 with counters.", point="★ Exchange 1 ten (4 − 8), then 1 hundred (4 − 7): 3,076.",
             steps="1. Ones: exchange 1 ten. 14 − 8 = 6. 2. Tens: 4 − 7: exchange 1 hundred. 14 − 7 = 7. 3. Hundreds: 1 − 1 = 0. 4. Thousands: 6 − 3 = 3.",
             tell="“Cross out a counter when you exchange it.”", ell="Frame: “I exchange 1 ___ for 10 ___.”",
             tier2="Real counters on a chart.", watch="Writing 3,086 (forgets the tens is 4). Response: “You exchanged 1 ten. How many tens now?”",
             tools=[PV("6,254"), COLT("6,254", "3,178")]),
        dict(intro="In this problem we subtract 6,502 − 3,263 on the grid.", point="★★ Exchanges in the ones and across the 0 tens: 3,239.",
             steps="1. Write the column on the grid. 2. Ones: 2 − 3: no tens, exchange 1 hundred, then 1 ten. 3. Keep going: 3,239.",
             tell="“A 0 in the top number: go next door.”", ell="Frame: “There are no tens, so I go to the hundreds.”",
             tier2="Counters for the across-0 step.", watch="Writing 3,361 (smaller from bigger). Response: “Can we take 3 from 2?”",
             tools=[COLT("6,502", "3,263")]),
        dict(intro="In this problem we subtract 9,100 − 4,356 on the grid.", point="★★ 3 exchanges with zeros: 4,744.",
             steps="1. Write the column. 2. Ones: 0 − 6: exchange from the hundreds through the tens. 3. Then hundreds: exchange 1 thousand. 4. 4,744.",
             tell="“Two zeros: walk left until you find a digit.”", ell="Frame: “1 hundred for 10 tens, then 1 ten for 10 ones.”",
             tier2="Make 9,100 with counters.", watch="Writing 5,256 (0 − 6 = 6). Response: “Exchange first. Top is the whole.”",
             tools=[COLT("9,100", "4,356")]),
        dict(intro="In this problem we choose the correct answer.", point="★★ 2,103 − 1,743 = 360: the thousands become 0.",
             steps="1. Work out 2,103 − 1,743 in a column. 2. 3 exchanges. 3. Thousands: 1 − 1 = 0. 4. Circle b) 360.",
             tell="“Look out: 1,360 forgets the exchange in the thousands.”", ell="Read the 4 answers aloud.",
             tier2="Check each answer by adding it to 1,743.", watch="Circling 1,360. Response: “You took 1 thousand. How many are left?”",
             tools=[COLT("2,103", "1,743")]),
        dict(intro="In this problem we find the juice left in the jug.", point="★★★ 2 steps: 2 glasses = 258 + 258 = 516 ml. Then 1,500 − 516 = 984 ml.",
             steps="1. Add the 2 glasses: 516 ml. 2. Subtract from 1,500 on the grid. 3. Exchange across the zeros: 984 ml.",
             tell="“First find how much juice Mo pours. Then subtract.”", ell="Pre-teach “glass”, “jug”, “left”. Frame: “There is ___ ml left.”",
             tier2="Draw a bar: 1,500 ml, with 258 and 258 taken away.", watch="Doing only 1,500 − 258. Response: “How many glasses?”",
             tools=[{"k": "barmodel", "mode": "partwhole", "whole": 1500, "parts": [258, 258, "?"], "unit": "ml"}, COLT("1,500", "516")],
             reveals="Plans a 2-step problem. Skip if overloaded."),
        dict(intro="In this problem we check if each subtraction is true.", point="★★★ Work out each one, or check with addition: 3,135 + 1,276 = 4,411, not 4,301, so it is false (4,301 − 1,276 = 3,025).",
             steps="1. Work out each subtraction. 2. Same answer: True. 3. Different answer: False.",
             tell="“Check by adding: the answer + the number you took away = the top number.”", ell="Teach True = right, False = not right.",
             tier2="Do one line at a time on the grid.", watch="Calling 3,135 true. Response: “Add 3,135 + 1,276. Do we get 4,301?”",
             tools=[COLT("8,203", "2,456"), COLT("4,301", "1,276"), COLT("6,000", "2,358")], reveals="Checks answers. Skip if overloaded."),
    ],
    "exit": [
        dict(intro="In this problem we subtract 5,634 − 2,745.", point="3 exchanges: 2,889.", ell="Read the problem aloud once.",
             tier2="Allow counters; no adult prompting.", watch="Smaller from bigger in a column. Note who does it.",
             reveals="Exchanges in more than one column.", tools=[COLT("5,634", "2,745")]),
        dict(intro="In this problem we subtract 1,702 − 928.", point="Across the 0: 774.", ell="Point to the 0 in the tens.",
             tier2="Allow a Th H T O label.", watch="Stopping at the 0. Note it for tomorrow.", reveals="Exchanges across a 0.",
             tools=[COLT("1,702", "928")]),
    ],
})
fillpics(L, secs=("ido",))  # the counter chart over the column; column grids keep their write-in sizing


def _crop(s, dx=32):
    """pvc keeps a left margin for a sign; with one row there is no sign, so crop it (keeps the chart centered)."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="[\d.]+" height="[\d.]+"', s)
    w, h = float(m.group(1)), float(m.group(2))
    return s.replace(m.group(0), f'viewBox="{dx} 0 {w-dx:.0f} {h:.0f}" width="{w-dx:.0f}" height="{h:.0f}"', 1)


L["ido"][0]["svg"] = side(_crop(pvc([(4, 0, 6, 5)], cw=128, r=10)), colm("4065", "2128", "−"))  # 5 counters a row fit the cell
L["youdo"][2]["svg"] = _crop(pvc([(6, 2, 5, 4)], cw=96, r=10), dx=32)
for _i, _t in ((3, "6,502 − 3,263 ="), (4, "9,100 − 4,356 =")):
    L["youdo"][_i].update(prompt=f"{_t} {BOX}", work="", calc=True)
L["youdo"][3]["wide"] = True
L["youdo"][4]["wide"] = True
L["youdo"][2]["svg"] = _crop(pvc([(6, 2, 5, 4)], cw=140, r=11), dx=32)  # 5 counters a row fit the cell

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
S = lambda concrete, visual, say, ideas, tools: _gd(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
MAKE = lambda top, bot: [f"Make {top} with place value counters on a Th | H | T | O chart.", "Start with the ones. Not enough? Swap 1 counter from the next column for 10.",
                         f"Take away {bot}, one column at a time.", "Count what is left."]
VIS = ["Draw the counters in a chart.", "Cross out 1 counter and draw 10 in the next column for each exchange.", "Write the new digit small above the crossed digit."]
_SUP = {
    "prereq": [
        S(MAKE("402", "181"), VIS[:2], "“0 tens: exchange 1 hundred for 10 tens.”", "Do 40 − 18 first.", [PV("402"), COLT("402", "181")]),
        S(["Take 1 hundred flat.", "Lay 10 ten rods on it: they cover it.", "Count the rods: 10."], ["Draw 1 hundred square.", "Split it into 10 strips."], "“1 hundred is 10 tens: same value.”", "Count in 10s to 100 on fingers.", [PV("100"), {"k": "bundles", "tens": 10, "ones": 0}]),
        S(["Put a counter in each column.", "Put your finger on the right: the ones."], ["Color the ones column.", "Draw an arrow from right to left."], "“We start with the ones, so we know if we need to exchange.”", "Say the columns from the right: ones, tens, hundreds, thousands.", [COLT("4,065", "2,128")]),
    ],
    "ido": [
        S(MAKE("4,065", "2,128"), VIS, "“Each crossed counter matches a crossed digit.”", "Do the ones exchange, stop, then the hundreds.", [PV("4,065"), COLT("4,065", "2,128")]),
        S(MAKE("3,402", "1,319"), VIS, "“No tens: 1 hundred becomes 10 tens, then 1 ten becomes 10 ones.”", "Do 402 − 19 first.", [PV("3,402"), COLT("3,402", "1,319")]),
        S(MAKE("5,000", "1,745"), VIS, "“Walk left until you find a digit. Exchange step by step.”", "Do 50 − 17 first, then 500 − 174.", [PV("5,000"), COLT("5,000", "1,745")]),
    ],
    "wedo": [
        S(MAKE("4,061", "1,528"), VIS, "“You took 1 ten. Use the new tens digit.”", "Check: 2,533 + 1,528 = 4,061.", [PV("4,061"), COLT("4,061", "1,528")]),
        S(["Make 5,435 with counters.", "For each choice, look at each column: is the top digit smaller?", "Put a sticky note on each column that needs an exchange."], ["Write each subtraction in a grid.", "Circle the columns where the top digit is smaller."],
          "“Count the columns that need an exchange.”", "Check b) column by column with counters.", [COLT("5,435", "2,136"), COLT("5,435", "1,416")]),
        S(["Make 6,013 with counters.", "Try to take 4 ones from 3 ones: not enough.", "Exchange and finish: 4,179."], ["Write Tiny's answer.", "Add 5,821 + 1,834: is it 6,013?"], "“The top number is the whole. Take from the top.”", "Check by adding.", [PV("6,013"), COLT("6,013", "1,834")]),
        S(["Make the bottom number, 2,417, and the answer, 3,415, with counters.", "Put them together: 5,832.", "The hundreds: 8."], ["Write ? − 4 = 4 for the hundreds.", "Count on from 4 to find ?."], "“What do we take 4 from to leave 4?”", "Use addition: 3,415 + 2,417.", [COLT("5,832", "2,417"), {"k": "column", "op": "+", "a": 3415, "b": 2417}]),
    ],
    "youdo": [
        S(MAKE("7,325", "2,406"), VIS, "“Ask in every column: are there enough?”", "Check: 4,919 + 2,406 = 7,325.", [PV("7,325"), COLT("7,325", "2,406")]),
        S(MAKE("7,112", "398"), VIS, "“Line up the ones first. 3 exchanges in a row.”", "Label the grid Th H T O before you write.", [PV("7,112"), COLT("7,112", "398")]),
        S(MAKE("6,254", "3,178"), VIS, "“Cross out a counter when you exchange it.”", "Do the ones, stop and check, then the tens.", [PV("6,254"), COLT("6,254", "3,178")]),
        S(MAKE("6,502", "3,263"), VIS, "“A 0 in the top number: go next door.”", "Check: 3,239 + 3,263 = 6,502.", [PV("6,502"), COLT("6,502", "3,263")]),
        S(MAKE("9,100", "4,356"), VIS, "“Two zeros: walk left until you find a digit.”", "Do 100 − 56 first.", [PV("9,100"), COLT("9,100", "4,356")]),
        S(MAKE("2,103", "1,743"), VIS, "“Check the thousands: 1 − 1 = 0.”", "Add each choice to 1,743. Which makes 2,103?", [PV("2,103"), COLT("2,103", "1,743")]),
        S(["Fill a jug with 1,500 ml of water (or use 15 cubes, 1 cube = 100 ml).", "Pour 2 glasses of 258 ml: 516 ml.", "Subtract: 1,500 − 516 = 984 ml."], ["Draw a bar: 1,500 ml.", "Mark 258 and 258.", "The rest is ?"],
          "“First how much is poured. Then how much is left.”", "Do step 1, stop, check, then step 2.", [{"k": "barmodel", "mode": "partwhole", "whole": 1500, "parts": [258, 258, "?"], "unit": "ml", "answer": 984}, COLT("1,500", "516")]),
        S(["Work out each line with counters or the column method.", "Same answer: True. Different: False."], ["Check each line by adding: answer + bottom number = top number."], "“Adding checks subtracting.”", "Do 1 line at a time; cover the others.", [COLT("4,301", "1,276"), {"k": "column", "op": "+", "a": 3135, "b": 1276}]),
    ],
    "exit": [
        S(MAKE("5,634", "2,745"), VIS[:2], "“Not enough? Exchange.”", "Exit ticket: support only after the student tries alone.", [PV("5,634"), COLT("5,634", "2,745")]),
        S(MAKE("1,702", "928"), VIS[:2], "“No tens: exchange 1 hundred first.”", "Exit ticket: support only after the student tries alone.", [PV("1,702"), COLT("1,702", "928")]),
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
    _gd(intro="In this box we say how many hundreds make 1 thousand.", steps=["Show 1 thousand counter.", "Swap it for 10 hundred counters.", "Write 10."], point="1 thousand is 10 hundreds: today we exchange 1 thousand for 10 hundreds.",
        ell="Frame: “1 thousand is ___ hundreds.”", tier2="Place value counters.", watch="Writing 100 or 1,000. Response: “Count the hundreds: 100, 200 ... 1,000.”", tools=[PV("1,000")],
        support=dict(concrete=["Stack 10 hundred flats: a thousand cube.", "Count the flats: 10."], visual=["Draw 10 hundred squares.", "Count in 100s to 1,000."], say="“10 hundreds make 1 thousand.”", ideas="Count in 100s on a number line to 1,000.",
                     tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}])),
    _gd(intro="In this box we add 58 and 36.", steps=["Ones: 8 + 6 = 14. Exchange 10 ones.", "Tens: 5 + 3 + 1 = 9.", "Write 94."], point="14 ones is 1 ten and 4 ones, so the tens go up by 1.",
        ell="Frame: “58 + 36 = ___.”", tier2="Base 10 blocks.", watch="Writing 814 (no exchange). Response: “14 ones: exchange 10 ones.”", tools=[{"k": "column", "op": "+", "a": 58, "b": 36}],
        support=dict(concrete=["Make 58 and 36 with base 10 blocks.", "Exchange 10 ones for 1 ten.", "Count: 9 tens, 4 ones."], visual=["Draw a number line.", "Jump 30 from 58 to 88, then 6 to 94."], say="“10 ones make 1 ten.”",
                     ideas="Round to check: 60 + 40 = 100, close.", tools=[{"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 58, 88, 94, 100], "jumps": [[58, 88, "+30"], [88, 94, "+6"]]}])),
    _gd(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5 = 20.", "Write 20 cm."], point="Perimeter is the distance all the way round, so we add the 4 sides.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the square and label each side.", watch="Writing 25 (area). Response: “Perimeter goes round the edge.”", tools=[{"k": "grid", "cols": 7, "rows": 7}],
        support=dict(concrete=["Make a square with 4 straws of 5 cm.", "Lay them in a line: 20 cm."], visual=["Draw the square.", "Write 5 on each side.", "Count on in 5s round it."], say="“Walk round the edge: 5, 10, 15, 20.”", ideas="Use 4 × 5 = 20.", tools=[{"k": "grid", "cols": 7, "rows": 7}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Subtracting 4-digit numbers is Grade 4 (4.NBT.B.4)."
