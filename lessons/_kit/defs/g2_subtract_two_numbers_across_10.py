"""G2 · Subtract two numbers (across a 10).
Sources: WRM Y3 Autumn Block 2 Step 15 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: only the first number is made with place value counters; the
ten that is exchanged stays as a dashed, crossed-out counter and its 10 ones sit in a dashed ring. The column method
shows the crossed-out tens digit, the new digit above it and the small 1 by the ones. Comparison bars for "more than"
and "difference". Plain calculations are option A grid cells. Helpers: defs/g2_add_two_numbers_no_exchange.py."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g2_mult import cards
from defs._w07_g2 import frame, eqn, eq, vis, pick, side, cmp, frac_pic
from defs.g2_add_two_numbers_no_exchange import model, cm, cv, col_tool, GR, slide_pics

M = "−"


def sub_tool(a, b):
    return col_tool(a, b, "-")


L = dict(
    id="G2_Subtract_two_numbers_across_a_10", warm_h=30, check_h=48,
    tools=["pvchart", "column", "pv100", "pv10", "pv1"],
    grade=GR,
    title="Subtract two numbers (across a 10)",
    ican="I can subtract in columns. I exchange 1 ten for 10 ones.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 15",
    warm_domains=["Subtract", "Fractions", "Count in 50s", "Add"],
    warm=[
        dict(low=dict(q='<p class="big">13 − 6 =</p>', a="7", slide="13 − 6 = ___"),
             high=dict(q='<p class="big">36 + 48 =</p>', a="84", slide="36 + 48 = ___")),
        dict(low=dict(q=f'What fraction is shaded?<div class="vis">{frac_pic("rect", 2, 1, s=60)}</div>{choices(["1/2", "1/4"])}', a="one half", slide="What fraction is shaded: one half or one quarter?"),
             high=dict(q=f'Count in 50s.<p class="frame">50, 100, {BOX}</p>', a="150", slide="Count in 50s: 50, 100, ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">11 ones − 5 ones = {SBOX} ones</p>', a="6 ones", slide="11 ones − 5 ones = ___ ones"),
        dict(q=f'Complete.<div class="vis">{svg.part_whole(562, [500, 50, None], r=28)}</div>', a="12", slide="562 = 500 + 50 + ___"),
        dict(q='<p class="big">234 − 123 =</p>', a="111", slide="234 − 123 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("exchange", "swap 1 ten for 10 ones"), ("not enough", "too few ones to take away"), ("column method", "line up ones under ones, then subtract")],
        svg=model([(4, 4, 11)], "451", "325", M, ghost={0: (0, 1, 0)}, ring=[(0, 2)], exch={1: "4"}, gets={2}, ans="126"),
        rule="Start with the ones. Not enough ones? Exchange 1 ten for 10 ones. Then subtract the ones, the tens, the hundreds.",
        stem="I can’t take ___ ones from ___ ones, so I exchange 1 ten for 10 ones.",
    ),
    ido=[
        dict(prompt="Use counters. Make only 451. Work out 451 − 325.", wide=True,
             svg=model([(4, 4, 11)], "451", "325", M, ghost={0: (0, 1, 0)}, ring=[(0, 2)], exch={1: "4"}, gets={2}), work=eq("451 − 325 = {B}"),
             a="Exchange: 4 tens 11 ones · 11 − 5 = 6 · 4 − 2 = 2 · 4 − 3 = 1 · 451 − 325 = 126",
             notes="SAY: 'Ones first. Can I take 5 ones from 1 one? No. Not enough.' DO: swap 1 ten counter for 10 ones. 'Now 4 tens and 11 ones. It is still 451.' Cross out 5, write 4 above, a small 1 by the ones. 11 − 5 = 6. 4 − 2 = 2. 4 − 3 = 1. 126. ASK: 'Why did I not do 5 − 1?'"),
        dict(prompt="Which one needs an exchange? Look at the ones.", wide=True,
             svg=side(cm("234", "123", M), cm("234", "125", M), gap=90), work=frame('Needs an exchange: <span class="pick">234 − 123</span> <span class="pick">234 − 125</span>') + eq("234 − 125 = {B}"),
             a="234 − 125 (4 ones, take 5: not enough) · 14 − 5 = 9 · 2 − 2 = 0 · 2 − 1 = 1 · 109 (234 − 123 = 111, no exchange)",
             notes="SAY: '4 − 3: enough ones. No exchange.' '4 − 5: not enough. Exchange 1 ten for 10 ones.' 14 − 5 = 9. 'Tens: 2 − 2 = 0. Write the 0.' 1 hundred. 109. ASK: 'What changed?' (only the ones digit)."),
    ],
    wedo=[
        dict(prompt="Work out 362 − 147.", svg=cm("362", "147", M), work="",
             a="Exchange: 5 tens 12 ones · 12 − 7 = 5 · 5 − 4 = 1 · 3 − 1 = 2 · 215",
             notes="ASK: 'Can I take 7 ones from 2 ones?' (no). Partner A crosses out the 6 and writes 5; partner B writes the small 1 by the 2. 12 − 7 = 5, 5 − 4 = 1, 3 − 1 = 2: 215."),
        dict(prompt="Work out 380 − 164. There are 0 ones.", svg=cm("380", "164", M), work="",
             a="Exchange: 7 tens 10 ones · 10 − 4 = 6 · 7 − 6 = 1 · 3 − 1 = 2 · 216",
             notes="SAY: '0 ones. Not enough to take 4. Exchange 1 ten: 7 tens and 10 ones.' 10 − 4 = 6. 7 − 6 = 1. 3 − 1 = 2. 216."),
        dict(prompt="Find the missing digits.", svg=cm("54?", "2?5", M, ans="317"), work="",
             a="12 ones − 5 = 7, so the ones digit is 2 · 3 tens − 2 = 1, so 2 · 542 − 225 = 317",
             notes="ASK: 'What take away 5 gives 7?' (12). SAY: '12 ones means we exchanged. The top ones digit is 2.' 'After the exchange there are 3 tens. 3 − what = 1?' (2)."),
        dict(prompt="Ahmed has 243 marbles. Ahmed has 135 more than Khalid. How many marbles does Khalid have?", wide=True,
             svg=cmp("Khalid", "?", "Ahmed", 243, diff=135, wa=108, wb=243, W=420, lw=96), work=eq("243 − 135 = {B}"),
             a="Khalid has 108 marbles (13 − 5 = 8, 3 − 3 = 0, 2 − 1 = 1)",
             notes="Point to the bars. ASK: 'Who has more?' (Ahmed). SAY: 'Khalid has 135 fewer, so we subtract.' 3 − 5: exchange. 13 − 5 = 8. 3 − 3 = 0. 1. 108."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out. Ones first.", work=eqn("254 − 125 = {B}") + eqn("735 − 218 = {B}"), a="129 · 517"),
        dict(stars=1, prompt="Complete the column subtraction.", svg=cm("482", "136", M), work="", a="7 tens 12 ones · 346"),
        dict(stars=1, prompt="Complete the column subtraction.", svg=cm("415", "109", M), work="", a="306"),
        dict(stars=2, prompt="Look at the ones. Circle the subtractions that need an exchange.",
             svg=cards(["658 − 144", "323 − 117", "447 − 129", "963 − 531"], w=200, h=60, gap=16, per_row=1), work="",
             a="323 − 117 (3 − 7) and 447 − 129 (7 − 9). Not 658 − 144 or 963 − 531"),
        dict(stars=2, prompt="Yousef says 453 − 218 = 245. Is Yousef correct?", svg=cm("453", "218", M, ans="245"), work=yes_no(),
             a="No. Yousef did 8 − 3, not an exchange. 13 − 8 = 5, 4 − 1 = 3, 4 − 2 = 2. 453 − 218 = 235"),
        dict(stars=2, prompt="Ribbon A is 262 cm. Ribbon B is 129 cm. Find the difference.",
             svg=cmp("B", 129, "A", 262, diff="?", W=330, lw=34), work=frame(f"Difference: {BOX} cm"), a="133 cm (262 − 129)"),
        dict(stars=3, prompt="Find the missing digits.", svg=cm("6?2", "147", M, ans="?45"), work="", a="9 · 5 · 692 − 147 = 545"),
        dict(stars=3, prompt="Class 3A collects 426 riyals. Class 3B collects 118 riyals less. Find the total for both classes.", wide=True,
             work=eq("3B: 426 − 118 = {B}") + eq("Both: 426 + {B} = {B}"), a="3B collects 308 riyals · 426 + 308 = 734 riyals"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 62 − 18. Show the exchange.", work=eqn("62 − 18 = {B}"), a="5 tens 12 ones · 12 − 8 = 4 · 5 − 1 = 4 · 44"),
        dict(wide=True, prompt="Does 325 − 119 need an exchange? Work it out.",
             work=frame("Exchange? " + pick("Yes", "No")) + eqn("325 − 119 = {B}"), a="Yes (5 − 9: not enough) · 206"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 15 · Subtract two numbers (across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/1ZVivtmnAI2fJn8Bkzju4ybUyQV7-rAai/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the top ones digit is too small, exchange 1 ten for 10 ones before you subtract: “I can’t take ___ ones from ___ ones, so I exchange 1 ten for 10 ones.”</p>
<div class="dnm"><b>Do not miss:</b> always take the bottom digit from the top digit. Not enough? Exchange. The number keeps its value: 451 is still 451 as 4 hundreds, 4 tens and 11 ones.</div>
<h4>Key model</h4><p>Place value counters beside the column method. Make only the top number.</p>
<h4>Avoid</h4><p>Exchanging across a 100 (a later step). “Borrow”: say “exchange”. Making both numbers with counters. Taking the smaller digit from the bigger one (1 − 5 done as 5 − 1).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Fluency (subtract within 20), fractions, count in 50s, add across a 10.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>11 ones − 5 ones = 6 ones.</li><li>Regroup: 562 = 500 + 50 + 12.</li><li>Column subtraction with no exchange: 234 − 123 = 111.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot see 562 as 500 + 50 + 12, rebuild it on part-whole models first. Until 1 ten can be read as 10 ones, “exchange” has nothing to mean. instructional assistant pre-teach: 62 − 18 with base 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 1 ten for 10 ones</li><li><b>not enough</b> = too few ones to take away</li><li><b>column method</b> = line up ones under ones, then subtract</li></ul>
<h4>Teacher words</h4><ul><li>“Can you take ___ ones from ___ ones?”</li><li>“Do you need to make an exchange? How do you know?”</li><li>“Show the exchange with counters and in the column.”</li></ul>
<h4>Routine</h4><p>Read it, make the top number, check the ones, exchange, subtract ones then tens then hundreds, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make only 451 with counters.</li><li>Ones: 1 − 5? Not enough.</li><li>Exchange 1 ten for 10 ones (counters and column together): 4 tens, 11 ones.</li><li>Subtract ones, then tens, then hundreds.</li><li>Then the twins: 234 − 123 (no exchange) beside 234 − 125 (exchange).</li></ol>
<h4>Watch for</h4><ul><li><b>1 − 5 done as 5 − 1:</b> “Take the bottom from the top. Not enough? Exchange.”</li><li><b>Blank in the tens when they are used up:</b> “No tens left is 0 tens. Write 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the ones and says “enough” or “not enough”, B makes the exchange and writes it; swap.</p>
<h4>Watch for</h4><ul><li><b>Skips the exchange (362 − 147 → 225):</b> “Can you take 7 from 2? Exchange first.”</li><li><b>“More than” means add:</b> “Who has fewer? Find Khalid's bar.”</li></ul>
<h4>If stuck</h4><p>Cover all but the ones column. Start with a 2-digit example (62 − 18), then go back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a chart on the tables. Plain subtractions are on grid paper: use the row above for the exchange.</p>
<h4>Skip if overloaded</h4><p>Protect: decide if an exchange is needed, exchange 1 ten, subtract in order. Leave the ★★★ missing digits and the two-step problem until one clean exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>62 − 18 = 44. Shows: one exchange, subtract in order.</li><li>325 − 119: yes, 206. Shows: decides the exchange and writes the 0 tens.</li></ul>
<h4>Show call</h4><p>Show 573 − 248 and 573 − 241. “Which one needs an exchange? How do you know?” (Only the first: 3 − 8.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I can’t take ___ ones from ___ ones, so I exchange 1 ten for 10 ones.” “Now I have ___ hundreds, ___ tens and ___ ones.”</p><h4>Support</h4><p>Place value counters, base 10 and a place value chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a ten frame, fraction strips and base 10 on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: exchange, not enough, column method.",
    point="1 ten is the same as 10 ones, so an exchange gives us more ones and the number keeps its value.",
    ell="Pre-teach 3 words only: exchange, not enough, column method. Act out “exchange”: give 1 ten counter, get 10 ones back.",
    student="“I can’t take ___ ones from ___ ones, so I exchange 1 ten for 10 ones.” Choral, partner, on your own.",
    tier2="Model before procedure: make only the top number with counters and do the exchange before writing.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we take 5 ones from 11 ones.",
        steps=["Make 11 ones.", "Take 5 away.", "Count what is left: 6."],
        tools=[{"k": "tenframe", "count": 10, "count2": 1}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[11, 6, "−5"]], "answer": 6}],
        point="After an exchange we have more than 9 ones; we must subtract from them.", say="“11 ones. Take away 5 ones.”",
        ell="Frame: “11 ones minus 5 ones is ___ ones.”",
        tier2="11 cubes; take 5 away and count.",
        watch="Writing 16 (adding). Response: “Minus means take away. Start at 11.”"),
    _gd(intro="In this problem we split 562 in a new way: 500, 50 and what?",
        steps=["500 + 50 = 550.", "562 − 550 = 12.", "Write 12."],
        tools=[cv(562), {"k": "partwhole", "whole": 562, "parts": [500, 50, "?"]}],
        point="1 ten can be 10 ones: 562 is also 500 + 50 + 12. This is the exchange.", say="“500 and 50. What is left of 562?”",
        ell="Frame: “562 is 500, 50 and ___.”",
        tier2="Make 562 with counters; swap 1 ten for 10 ones.",
        watch="Writing 2. Response: “500 + 50 is 550. How many more to 562?”",
        stuck="Gate: if regrouping is not secure, rebuild it with counters before the lesson."),
    _gd(intro="In this problem we subtract 123 from 234 with no exchange.",
        steps=["Ones: 4 − 3 = 1.", "Tens: 3 − 2 = 1.", "Hundreds: 2 − 1 = 1."],
        tools=[sub_tool(234, 123), cv(234)],
        point="Column subtraction with no exchange: today we add one step.", say="“Ones first. 4 − 3. Then tens, then hundreds.”",
        ell="Frame: “4 ones minus 3 ones is ___ ones.”",
        tier2="Make 234 with counters; take 123 away.",
        watch="Starting with the hundreds. Response: “Ones first, always.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we work out 451 − 325. We make only 451.",
        steps=["Ones: 1 − 5? Not enough.", "Exchange 1 ten for 10 ones: 4 tens, 11 ones.", "11 − 5 = 6. Tens: 4 − 2 = 2.", "Hundreds: 4 − 3 = 1. Read 126."],
        tools=[cv(451), sub_tool(451, 325)],
        point="1 − 5: not enough ones. 1 ten becomes 10 ones, so 451 is still 451 but now we can subtract.", say="“Can I take 5 ones from 1 one? No. I exchange.”",
        student="“I can’t take 5 ones from 1 one, so I exchange 1 ten for 10 ones.”",
        ell="Act out the swap with real counters. Students echo “exchange”.",
        tier2="Students make 451 with counters and do the swap with you.",
        watch="Doing 5 − 1 = 4 (answer 134). Response: “Take the bottom from the top. Not enough? Exchange.”"),
    _gd(intro="In this problem we look at two subtractions. Which one needs an exchange?",
        steps=["234 − 123: 4 − 3. Enough ones. No exchange.", "234 − 125: 4 − 5. Not enough. Exchange.", "14 − 5 = 9. Tens: 2 − 2 = 0. Write 0.", "Hundreds: 1. Read 109."],
        tools=[sub_tool(234, 125), sub_tool(234, 123)],
        point="Only the ones decide: the top ones digit must be big enough to take the bottom one away.", say="“4 − 3: enough. 4 − 5: not enough.”",
        student="“There are not enough ones, so I need an exchange.”",
        ell="Point to the ones digits first. Frame: “There are enough / not enough ones.”",
        tier2="Cover the tens and hundreds with a card.",
        watch="A blank in the tens of 109. Response: “2 − 2 is 0 tens. Write 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we work out 362 − 147 with a partner.",
        steps=["Ones: 2 − 7? Not enough. Exchange.", "Cross out 6. Write 5. Write a small 1 by the 2.", "12 − 7 = 5. Tens: 5 − 4 = 1.", "Hundreds: 3 − 1 = 2. Read 215."],
        tools=[sub_tool(362, 147), cv(362)],
        point="Record the exchange in the column: one fewer ten, 10 more ones.", say="“Not enough ones. Swap 1 ten for 10 ones.”",
        student="“Now I have 3 hundreds, 5 tens and 12 ones.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A moves the counters while partner B writes.",
        watch="Crossing out but not writing the new tens digit. Response: “How many tens now? Write 5.”"),
    _gd(intro="In this problem we work out 380 − 164. There are 0 ones.",
        steps=["Ones: 0 − 4? Not enough. Exchange.", "7 tens and 10 ones.", "10 − 4 = 6. Tens: 7 − 6 = 1.", "Hundreds: 3 − 1 = 2. Read 216."],
        tools=[sub_tool(380, 164), cv(380)],
        point="0 ones is not enough: the exchange gives exactly 10 ones.", say="“0 ones. Not enough. Exchange 1 ten.”",
        student="“I exchange 1 ten, so I have 10 ones.”",
        ell="Frame: “0 ones is not enough, so I ___.”",
        tier2="Make 380 with counters: there are no ones to start.",
        watch="Writing 4 (doing 4 − 0). Response: “Take 4 from 0? Exchange first.”"),
    _gd(intro="In this problem we find the missing digits.",
        steps=["Ones: ? − 5 = 7. 12 − 5 = 7, so the digit is 2.", "12 ones means there was an exchange: 3 tens left.", "Tens: 3 − ? = 1, so 2.", "Hundreds: 5 − 2 = 3."],
        tools=[sub_tool(542, 225)],
        point="An answer bigger than the top ones digit means there was an exchange.", say="“What take away 5 gives 7?”",
        student="“12 − 5 = 7, so there was an exchange.”",
        ell="Frame: “___ − 5 = 7.”",
        tier2="A number line from 0 to 15 to count back.",
        watch="Writing 12 in one box. Response: “The box holds one digit. The ones digit is 2.”",
        stuck="Do the hundreds first: 5 − 2 = 3."),
    _gd(intro="In this problem we find how many marbles Khalid has.",
        steps=["Ahmed has more: his bar is longer.", "Khalid has 135 fewer: subtract.", "243 − 135: 3 − 5? Exchange. 13 − 5 = 8.", "3 − 3 = 0. 2 − 1 = 1. Khalid has 108."],
        tools=[sub_tool(243, 135), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ahmed", "value": 243}], "diff": 135, "answer": 108}],
        point="The bars show “135 more than Khalid” means Khalid's bar is 135 shorter, so we subtract.", say="“Who has more? Who has fewer?”",
        student="“243 − 135 = 108. Khalid has 108 marbles.”",
        ell="Pre-teach “more than” and “fewer” with two towers of cubes.",
        tier2="Point to the gap between the bars: that is 135.",
        watch="Adding 243 + 135. Response: “Who has fewer? Find Khalid's bar.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we work out 254 − 125 and 735 − 218 on grid paper.",
        steps=["Write the numbers in columns, ones under ones.", "Ones: not enough? Exchange 1 ten for 10 ones.", "Subtract the ones, then the tens, then the hundreds."],
        tools=[sub_tool(254, 125), sub_tool(735, 218)],
        point="★ Each has one exchange: 4 − 5 and 5 − 8 need more ones.",
        tell="“Use the row above for the exchange. Cross out, write the new tens digit.”",
        ell="Say the stem before writing: “I can’t take 5 ones from 4 ones.”",
        tier2="Counters beside the grid.",
        watch="254 − 125 = 131 (5 − 4). Response: “Take the bottom from the top. Not enough? Exchange.”"),
    _gd(intro="In this problem we work out 482 − 136 in columns.",
        steps=["Ones: 2 − 6? Not enough. Exchange.", "Cross out 8. Write 7. Write a small 1 by the 2.", "12 − 6 = 6. Tens: 7 − 3 = 4.", "Hundreds: 4 − 1 = 3. Read 346."],
        tools=[cv(482), sub_tool(482, 136)],
        point="★ The exchange shows in the column: 1 ten fewer, 10 more ones.",
        tell="“Cross out the tens digit. Write the new digit above. Put a small 1 by the ones.”",
        ell="Frame: “I can’t take 6 ones from 2 ones, so I exchange.”",
        tier2="Real counters on a chart.",
        watch="356 (tens not reduced). Response: “You used a ten. How many tens now?”"),
    _gd(intro="In this problem we work out 415 − 109.",
        steps=["Ones: 5 − 9? Not enough. Exchange.", "0 tens left. 15 ones.", "15 − 9 = 6. Tens: 0 − 0 = 0.", "Hundreds: 4 − 1 = 3. Read 306."],
        tools=[sub_tool(415, 109), cv(415)],
        point="★ After the exchange the tens are 0: we still write the 0.",
        tell="“Cross out the 1. Write 0 above it. Write 0 in the tens of the answer.”",
        ell="Frame: “15 ones minus 9 ones is ___ ones.”",
        tier2="Make 415 with counters; swap the 1 ten.",
        watch="Writing 36 (no 0 tens). Response: “0 tens is still a place. Write 0.”"),
    _gd(intro="In this problem we find which subtractions need an exchange.",
        steps=["Look at the top ones digit.", "Look at the bottom ones digit.", "Top smaller? It needs an exchange. Circle it."],
        tools=[sub_tool(323, 117), sub_tool(447, 129)],
        point="★★ Only the ones decide: is the top ones digit big enough?",
        tell="“Do not work it out. Look at the ones only.”",
        ell="Frame: “3 is less than 7, so I exchange.”",
        tier2="Cover all but the ones.",
        watch="Circling 658 − 144. Response: “8 − 4: enough ones.”"),
    _gd(intro="In this problem we check Yousef's work: 453 − 218.",
        steps=["Ones: 3 − 8? Not enough. Exchange.", "4 tens, 13 ones. 13 − 8 = 5.", "Tens: 4 − 1 = 3. Hundreds: 4 − 2 = 2.", "The answer is 235, not 245."],
        tools=[sub_tool(453, 218), cv(453)],
        point="★★ Yousef did 8 − 3: the column order matters, so we exchange instead.",
        tell="“Which digit is on top in the ones? Can you take 8 from 3?”",
        ell="Frame: “Yousef is not correct because ___.”",
        tier2="Counters for 453.",
        watch="Circling Yes. Response: “Which digit is on top in the ones?”",
        reveals="Whether the student knows the column order matters."),
    _gd(intro="In this problem we find the difference between 2 ribbons.",
        steps=["Difference: subtract. 262 − 129.", "Ones: 2 − 9? Exchange. 12 − 9 = 3.", "Tens: 5 − 2 = 3. Hundreds: 2 − 1 = 1.", "Write 133 cm."],
        tools=[sub_tool(262, 129), {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 262}, {"label": "B", "value": 129}], "diff": "?", "answer": 133}],
        point="★★ The difference is the gap between the bars, so we subtract.",
        tell="“Difference means how much longer. Subtract. Write cm.”",
        ell="Pre-teach “difference” with two strips of paper.",
        tier2="Point to the dashed gap on the bars.",
        watch="Adding the lengths (391). Response: “Difference: how much longer is A?”"),
    _gd(intro="In this problem we find the missing digits.",
        steps=["Ones: 2 − 7? Exchange. 12 − 7 = 5.", "Tens: ? − 1 − 4 = 4, so 9.", "Hundreds: 6 − 1 = 5.", "Check: 692 − 147 = 545."],
        tools=[sub_tool(692, 147)],
        point="★★★ The ones digit 2 is smaller than 7, so a ten was exchanged and the tens are 1 fewer.",
        tell="“Look at the ones first. Was there an exchange?”",
        ell="Frame: “The missing digit is ___ because ___.”",
        tier2="Try each digit with counters.",
        watch="Writing 8 in the tens (forgets the exchange). Response: “1 ten went to the ones.”",
        reveals="Reasons about the exchange. Skip if overloaded."),
    _gd(intro="In this problem we find what Class 3B collects. Then the total for both classes.",
        steps=["3B: Compare, find the smaller. 426 − 118 = 308.", "Both: Put together, add.", "426 + 308 = 734 riyals."],
        tools=[sub_tool(426, 118), col_tool(426, 308), {"k": "coins", "price": "426 riyals"}],
        point="★★★ Two steps: “less” gives 3B, then “both” adds the two classes.",
        tell="“Step 1: Compare bar. Step 2: Put together bar.”",
        ell="Pre-teach “less” and “both”. Frame: “3B collects ___ riyals.”",
        tier2="Draw two bars: 3A, and a shorter bar for 3B.",
        watch="Stopping at 308. Response: “That is 3B. How much for both?”",
        reveals="Plans two steps. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we work out 62 − 18 on our own.",
        steps=["Ones: 2 − 8? Exchange.", "12 − 8 = 4.", "Tens: 5 − 1 = 4."],
        tools=[sub_tool(62, 18)],
        point="One exchange in a 2-digit subtraction.",
        ell="Read the task aloud once.",
        tier2="Place value chart on the desk; no adult prompting.",
        watch="Writing 56 (8 − 2). Note it for tomorrow.",
        reveals="Exchanges 1 ten and subtracts in order."),
    _gd(intro="In this problem we decide if 325 − 119 needs an exchange. Then we work it out.",
        steps=["Ones: 5 − 9? Not enough: Yes.", "15 − 9 = 6. Tens: 1 − 1 = 0.", "Hundreds: 3 − 1 = 2. Read 206."],
        tools=[sub_tool(325, 119)],
        point="Decide, then subtract.",
        ell="Read the question aloud once.",
        tier2="No adult prompting.",
        watch="A blank tens digit (26). Note who does not write the 0.",
        reveals="Decides the exchange and writes 0 tens."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">13 − 6 =</p>', a="7", slide="13 − 6 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'How much is shaded?<div class="vis">{frac_pic("rect", 2, 1, s=60)}</div>{choices(["one half", "one quarter"])}', a="one half",   # off-grade audit 27 Nov: words, not 1/2 (3.NF.A.1)
         slide="What fraction is shaded: one half or one quarter?", strand="Fractions", when="last term", calc=False),
    dict(q=f'Count in 50s.<p class="frame">50, 100, {BOX}</p>', a="150",
         slide="Count in 50s: 50, 100, ___", strand="Count in 50s", when="last month", calc=False),
    dict(q='<p class="big">36 + 48 =</p>', a="84", slide="36 + 48 = ___", strand="Add", when="last week", calc=True),
]
L["student_intro"] = "In this lesson we will subtract in columns. When there are not enough ones, we exchange 1 ten for 10 ones."
# sheet order: the "more than" bar model (WRM slides 9 to 11) before the missing digits (the ★★★ You Do has missing digits too)
L["wedo"] = [L["wedo"][i] for i in (0, 1, 3, 2)]
slide_pics(L)


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, BUN, PV, COL, CMP, FB, TF, PWM


def _cs(a, b, extra=None):
    r = a - b
    ao, bo = a % 10, b % 10
    ex = ao < bo
    st = ([f"Build {a} on a place value chart.", f"Ones: {ao} take {bo}? Not enough. Exchange 1 ten for 10 ones: {ao + 10} ones.",
           f"Take away {b}: ones, then tens, then hundreds. {r} is left."] if ex else
          [f"Build {a} on a place value chart.", f"Ones: {ao} take {bo} is {ao - bo}. No exchange.", f"Take away the tens and hundreds. {r} is left."])
    return S(extra or st, [f"Draw {a} as squares, sticks and dots.", "Cross out 1 stick and draw 10 dots when the ones are not enough." if ex else "Cross out the parts of " + str(b) + ".",
                           f"Count what is left: {r}."],
             "“Not enough ones? Exchange 1 ten for 10 ones.”" if ex else "“Enough ones: no exchange.”", [PV(a), COL("-", a, b)])


sup(L, {
    "prereq": [
        S(["Fill a ten frame and put 1 more: 11.", "Take away 5. Count: 6."], ["Jump back 5 from 11 on a number line: 6."], "“11 take away 5 is 6.”",
          [TF(10, 1), NL(0, 12, jumps=[[11, 6, "−5"]])]),
        S(["Build 562 with base 10. Take away the 500 and the 50.", "12 is left: 1 ten and 2 ones."], ["Draw the part-whole: 562 is 500, 50 and 12."],
          "“The parts add up to the whole.”", [PWM(562, [500, 50, "?"], answer=12), PV(562)]),
        _cs(234, 123),
    ],
    "ido": [_cs(451, 325),
            S(["Build 234 twice.", "234 − 123: 4 ones take 3, enough. 234 − 125: 4 ones take 5, not enough: exchange.", "234 − 125 = 109."],
              ["Draw both columns. Circle the ones that need an exchange: 4 − 5."], "“Look at the ones first.”", [PV(234), COL("-", 234, 125)])],
    "wedo": [_cs(362, 147), _cs(380, 164),
             S(["Build 243 for Ahmed.", "Khalid has 135 fewer: take away 135. Exchange a ten for 10 ones.", "108 is left: Khalid’s marbles."],
               ["Draw 2 bars: Ahmed 243, Khalid shorter by 135.", "243 − 135 = 108."], "“135 more than Khalid: so Khalid has 135 less.”",
               [CMP("Khalid", "?", "Ahmed", 243, answer=108), COL("-", 243, 135)]),
             _cs(542, 225, ["Build 542 on a place value chart.", "Exchange 1 ten for 10 ones: 12 ones. 12 − 5 = 7.", "3 tens − 2 tens = 1 ten. 5 − 2 = 3. 317."])],
    "youdo": [S(["Build 254. Exchange a ten: 14 − 5 = 9. 4 − 2 = 2. 2 − 1 = 1: 129.", "Build 735. Exchange a ten: 15 − 8 = 7. 2 − 1 = 1. 7 − 2 = 5: 517."],
                ["Draw each number as squares, sticks and dots.", "Cross out 1 stick, draw 10 dots, then take away."], "“Ones first. Exchange when the ones are not enough.”",
                [COL("-", 254, 125), COL("-", 735, 218)]),
              _cs(482, 136), _cs(415, 109),
              S(["Build each top number. Look only at the ones.", "3 take 7, 7 take 9: not enough. 8 take 4, 3 take 1: enough."], ["Circle the ones digits. Is the top one smaller?"],
                "“Top ones smaller than bottom ones: exchange.”", [COL("-", 323, 117), COL("-", 447, 129)]),
              _cs(453, 218, ["Build 453. Ones: 3 take 8? Not enough.", "Exchange 1 ten: 13 − 8 = 5. Tens: 4 − 1 = 3. Hundreds: 4 − 2 = 2.", "235, not 245. Yousef did 8 − 3."]),
              S(["Cut strips of 262 cm and 129 cm (or bars). Line them up.", "Find the gap: 262 − 129. Exchange a ten: 133."], ["Draw 2 bars. The gap is 262 − 129 = 133."],
                "“Compare: take the shorter from the longer.”", [CMP("B", 129, "A", 262, "cm", answer=133), COL("-", 262, 129)]),
              _cs(692, 147, ["Build 692. 12 − 7 = 5: exchange a ten.", "8 tens − 4 tens = 4 tens. 6 − 1 = 5.", "692 − 147 = 545. The missing digits are 9 and 5."]),
              S(["Build 426 for 3A. Take away 118 for 3B: 308.", "Put 426 and 308 together: 734."], ["Draw 2 bars: 3A 426, 3B 118 shorter.", "Add both bars: 734."],
                "“First find 3B. Then add both classes.”", [COL("-", 426, 118), COL("+", 426, 308)])],
    "exit": [_cs(62, 18), _cs(325, 119)],
})

warm(L, [
    W("In this box we subtract 6 from 13.", ["Start at 13.", "Take 3 to get to 10.", "Take 3 more: 7."], "Take away to 10 first, then the rest.", "Frame: “13 take away 6 is ___.”",
      "Use 2 ten frames with 13 counters.", "Writing 19 (added). Response: “The sign is minus. Take away.”", [TF(10, 3)],
      S(["Fill a ten frame and 3 more: 13.", "Take away 3, then 3 more. Count: 7."], ["Jump back 3 to 10, then 3 to 7 on a number line."], "“Back to 10 first.”",
        [TF(10, 3), NL(0, 15, jumps=[[13, 10, "−3"], [10, 7, "−3"]])])),
    W("In this box we name the fraction shaded.", ["Count the equal parts: 2.", "Count the shaded parts: 1.", "1 out of 2 equal parts: one half."],
      "One half is 1 of 2 equal parts.", "Frame: “1 of 2 equal parts is shaded. It is one half.”", "Fold a paper rectangle in half. Shade 1 part.",
      "Choosing one quarter. Response: “How many equal parts? 2, not 4.”", [FB(2, 1)],
      S(["Fold a paper strip in half. Color 1 part.", "2 equal parts, 1 shaded: one half."], ["Draw a bar in 2 equal parts. Shade 1."], "“2 equal parts: halves.”",
        [FB(2, 1), FB(4, 1)])),
    W("In this box we count in 50s.", ["50, 100.", "Add 50 more.", "150."], "Each jump is 50: 2 jumps make 100.", "Frame: “After 100 comes ___.”",
      "Use 50 dh coins.", "Writing 101 or 110. Response: “We count in 50s.”", [NL(0, 200, 50, marks=[150])],
      S(["Lay out 50 dh coins: 50, 100, 150."], ["Draw jumps of 50 on a number line."], "“Each jump is 50.”", [NL(0, 200, 50, marks=[50, 100, 150])])),
    W("In this box we add 36 and 48.", ["Ones: 6 + 8 = 14.", "Exchange 10 ones for 1 ten. Write 4.", "Tens: 3 + 4 + 1 = 8. Write 84."],
      "14 ones is 1 ten and 4 ones, so the tens get 1 more.", "Frame: “14 ones is 1 ten and 4 ones.”", "Build both numbers with base 10.",
      "Writing 714 or 74. Response: “14 ones: exchange 10 for 1 ten.”", [COL("+", 36, 48)],
      S(["Build 36 and 48. Put the ones together: 14. Swap 10 for 1 rod.", "Count: 8 tens and 4 ones."], ["Draw sticks and dots. Circle 10 dots: 1 new ten. 84."],
        "“10 ones make 1 ten.”", [BUN(84), COL("+", 36, 48)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks exchange (break a ten) first, then the column method, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 3, "frames": 2}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[13, 10, "−3"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 13, "parts": [6, "?"], "answer": 7}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "numberline", "from": 0, "to": 200, "step": 50, "labels": "all", "marks": [150]}, {"k": "pvchart", "digits": 150}],
        [{"k": "column", "op": "+", "a": 36, "b": 48}, {"k": "bundles", "tens": 8, "ones": 4}, {"k": "base10", "a": 36, "b": 48, "op": "+"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 11, "b": 5, "op": "-"}, {"k": "pvchart", "digits": 11}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[11, 6, "−5"]], "answer": 6}],
        [{"k": "base10", "a": 500, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 562}, {"k": "numberline", "from": 500, "to": 550, "step": 10, "labels": [500, 550], "jumps": [[500, 550, "+50"]]}],
        [{"k": "base10", "a": 234, "b": 123, "op": "-"}, {"k": "column", "op": "-", "a": 234, "b": 123}, {"k": "pvchart", "digits": 234}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 451}, {"k": "base10", "a": 451, "b": 325, "op": "-"}, {"k": "column", "op": "-", "a": 451, "b": 325}],
        [{"k": "base10", "a": 234, "b": 125, "op": "-"}, {"k": "column", "op": "-", "a": 234, "b": 125}, {"k": "pvchart", "digits": 234}],
    ],
    "wedo": [
        [{"k": "base10", "a": 362, "b": 147, "op": "-"}, {"k": "column", "op": "-", "a": 362, "b": 147}, {"k": "pvchart", "digits": 362}],
        [{"k": "base10", "a": 380, "b": 164, "op": "-"}, {"k": "column", "op": "-", "a": 380, "b": 164}, {"k": "pvchart", "digits": 380}],
        [{"k": "base10", "a": 243, "b": 135, "op": "-"}, {"k": "column", "op": "-", "a": 243, "b": 135}, {"k": "pvchart", "digits": 243}],
        [{"k": "base10", "a": 542, "b": 225, "op": "-"}, {"k": "column", "op": "-", "a": 542, "b": 225}, {"k": "pvchart", "digits": 542}],
    ],
    "youdo": [
        [{"k": "base10", "a": 254, "b": 125, "op": "-"}, {"k": "column", "op": "-", "a": 254, "b": 125}, {"k": "pvchart", "digits": 254}],
        [{"k": "column", "op": "-", "a": 482, "b": 136}, {"k": "base10", "a": 482, "b": 136, "op": "-"}, {"k": "pvchart", "digits": 482}],
        [{"k": "column", "op": "-", "a": 415, "b": 109}, {"k": "base10", "a": 415, "b": 109, "op": "-"}, {"k": "pvchart", "digits": 415}],
        [{"k": "base10", "a": 323, "b": 117, "op": "-"}, {"k": "column", "op": "-", "a": 323, "b": 117}, {"k": "pvchart", "digits": 323}],
        [{"k": "base10", "a": 453, "b": 218, "op": "-"}, {"k": "column", "op": "-", "a": 453, "b": 218}, {"k": "pvchart", "digits": 453}],
        [{"k": "base10", "a": 262, "b": 129, "op": "-"}, {"k": "column", "op": "-", "a": 262, "b": 129}, {"k": "pvchart", "digits": 262}],
        [{"k": "base10", "a": 692, "b": 147, "op": "-"}, {"k": "column", "op": "-", "a": 692, "b": 147}, {"k": "pvchart", "digits": 692}],
        [{"k": "base10", "a": 426, "b": 118, "op": "-"}, {"k": "column", "op": "-", "a": 426, "b": 118}, {"k": "pvchart", "digits": 426}],
    ],
    "exit": [
        [{"k": "base10", "a": 62, "b": 18, "op": "-"}, {"k": "column", "op": "-", "a": 62, "b": 18}, {"k": "pvchart", "digits": 62}],
        [{"k": "base10", "a": 325, "b": 119, "op": "-"}, {"k": "column", "op": "-", "a": 325, "b": 119}, {"k": "pvchart", "digits": 325}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 3, "frames": 2}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[13, 10, "−3"], [10, 7, "−3"]]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "numberline", "from": 0, "to": 200, "step": 50, "labels": "all", "marks": [50, 100, 150]}, {"k": "pvchart", "digits": 150}),
        ([{"k": "base10", "a": 36, "b": 48, "op": "+"}, {"k": "pvchart", "digits": 36}], {"k": "bundles", "tens": 8, "ones": 4}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 10, "count2": 1}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[11, 6, "−5"]], "answer": 6}),
        ([{"k": "base10", "a": 500, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 500}], {"k": "partwhole", "whole": 562, "parts": [500, 50, "?"]}),
        ([{"k": "base10", "a": 234, "b": 123, "op": "-"}, {"k": "pvchart", "digits": 234}], {"k": "pvchart", "digits": 234}),
    ],
    "ido": [
        ([{"k": "base10", "a": 451, "b": 325, "op": "-"}, {"k": "pvchart", "digits": 451}], {"k": "pvchart", "digits": 451}),
        ([{"k": "base10", "a": 234, "b": 125, "op": "-"}, {"k": "pvchart", "digits": 234}], {"k": "pvchart", "digits": 234}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 362, "b": 147, "op": "-"}, {"k": "pvchart", "digits": 362}], {"k": "pvchart", "digits": 362}),
        ([{"k": "base10", "a": 380, "b": 164, "op": "-"}, {"k": "pvchart", "digits": 380}], {"k": "pvchart", "digits": 380}),
        ([{"k": "base10", "a": 243, "b": 135, "op": "-"}, {"k": "pvchart", "digits": 243}], {"k": "barmodel", "mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ahmed", "value": 243}], "diff": 135, "answer": 108}),
        ([{"k": "base10", "a": 542, "b": 225, "op": "-"}, {"k": "pvchart", "digits": 542}], {"k": "pvchart", "digits": 542}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 254, "b": 125, "op": "-"}, {"k": "pvchart", "digits": 254}], {"k": "column", "op": "-", "a": 254, "b": 125}),
        ([{"k": "base10", "a": 482, "b": 136, "op": "-"}, {"k": "pvchart", "digits": 482}], {"k": "pvchart", "digits": 482}),
        ([{"k": "base10", "a": 415, "b": 109, "op": "-"}, {"k": "pvchart", "digits": 415}], {"k": "pvchart", "digits": 415}),
        ([{"k": "base10", "a": 323, "b": 117, "op": "-"}, {"k": "pvchart", "digits": 323}], {"k": "column", "op": "-", "a": 323, "b": 117}),
        ([{"k": "base10", "a": 453, "b": 218, "op": "-"}, {"k": "pvchart", "digits": 453}], {"k": "pvchart", "digits": 453}),
        ([{"k": "base10", "a": 262, "b": 129, "op": "-"}, {"k": "pvchart", "digits": 262}], {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 262}, {"label": "B", "value": 129}], "diff": "?", "answer": 133}),
        ([{"k": "base10", "a": 692, "b": 147, "op": "-"}, {"k": "pvchart", "digits": 692}], {"k": "pvchart", "digits": 692}),
        ([{"k": "base10", "a": 426, "b": 118, "op": "-"}, {"k": "pvchart", "digits": 426}], {"k": "barmodel", "mode": "partwhole", "whole": 426, "parts": [118, "?"], "answer": 308}),
    ],
    "exit": [
        ([{"k": "base10", "a": 62, "b": 18, "op": "-"}, {"k": "bundles", "tens": 6, "ones": 2}], {"k": "pvchart", "digits": 62}),
        ([{"k": "base10", "a": 325, "b": 119, "op": "-"}, {"k": "pvchart", "digits": 325}], {"k": "pvchart", "digits": 325}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 13 − 6 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show the card: one half or one quarter?', choices=['one half', 'one quarter'], answer='one half', correct_when='Shows one half: one half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[140, 150, 160], answer=150, correct_when='Shows 150 (number cards, arrow cards or base ten): 150', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 50, 'labels': 'all', 'marks': [150]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 48 with your number cards.', choices=[83, 84, 85], answer=84, correct_when='Shows 84 (the number cards): 84', tool={'k': 'bundles', 'tens': 8, 'ones': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 ones (fingers or the 6 card): 6 ones', tool={'k': 'base10', 'a': 11, 'b': 5, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'base10', 'a': 500, 'b': 50, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 234 − 123 with your number cards.', choices=[110, 111, 112], answer=111, correct_when='Shows 111 (number cards, arrow cards or base ten): 111', tool={'k': 'base10', 'a': 234, 'b': 123, 'op': '-'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 451 − 325 with your number cards.', choices=[125, 126, 127], answer=126, correct_when='Shows 126 (number cards, arrow cards or base ten): Exchange: 4 tens 11 ones · 11 − 5 = 6 · 4 − 2 = 2 · 4 − 3 = 1 · 451 − 325 = 126', tool={'k': 'pvchart', 'digits': 451}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 234 − 125 with your number cards.', choices=[108, 109, 110], answer=109, correct_when='Shows 109 (number cards, arrow cards or base ten): 234 − 125 (4 ones, take 5: not enough) · 14 − 5 = 9 · 2 − 2 = 0 · 2 − 1 = 1 · 109 (234 − ...', tool={'k': 'base10', 'a': 234, 'b': 125, 'op': '-'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 362 − 147 with your number cards.', choices=[214, 215, 216], answer=215, correct_when='Shows 215 (number cards, arrow cards or base ten): Exchange: 5 tens 12 ones · 12 − 7 = 5 · 5 − 4 = 1 · 3 − 1 = 2 · 215', tool={'k': 'base10', 'a': 362, 'b': 147, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 380 − 164 with your number cards.', choices=[215, 216, 217], answer=216, correct_when='Shows 216 (number cards, arrow cards or base ten): Exchange: 7 tens 10 ones · 10 − 4 = 6 · 7 − 6 = 1 · 3 − 1 = 2 · 216', tool={'k': 'base10', 'a': 380, 'b': 164, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 243 − 135 with your number cards.', choices=[107, 108, 109], answer=108, correct_when='Shows 108 (number cards, arrow cards or base ten): Khalid has 108 marbles (13 − 5 = 8, 3 − 3 = 0, 2 − 1 = 1)', tool={'k': 'base10', 'a': 243, 'b': 135, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digit.', frame='The missing digit is ___.', correct_when='Says them (or holds up the digit cards): 12 ones − 5 = 7, so the ones digit is 2 · 3 tens − 2 = 1, so 2 · 542 − 225 = 317', tool={'k': 'base10', 'a': 542, 'b': 225, 'op': '-'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 254 − 125 with your number cards.', choices=[128, 129, 130], answer=129, correct_when='Shows 129 (number cards, arrow cards or base ten): 129 · 517', tool={'k': 'base10', 'a': 254, 'b': 125, 'op': '-'}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ tens ___ ones.', correct_when='Says 7 tens 12 ones (or holds up the number cards): 7 tens 12 ones · 346', tool={'k': 'base10', 'a': 482, 'b': 136, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[305, 306, 307], answer=306, correct_when='Shows 306 (number cards, arrow cards or base ten): 306', tool={'k': 'base10', 'a': 415, 'b': 109, 'op': '-'}),
        dict(mode='point', prompt='Point to the subtractions that need an exchange.', correct_when='Points to 323 − 117 (3 − 7) and 447 − 129 (7 − 9). Not 658 − 144 or 963 − 531', tool={'k': 'base10', 'a': 323, 'b': 117, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Yousef correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Yousef did 8 − 3, not an exchange. 13 − 8 = 5, 4 − 1 = 3, 4 − 2 = 2. 453 − 218 = 235', tool={'k': 'base10', 'a': 453, 'b': 218, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[132, 133, 134], answer=133, correct_when='Shows 133 cm (number cards, arrow cards or base ten): 133 cm (262 − 129)', tool={'k': 'base10', 'a': 262, 'b': 129, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): 9 · 5 · 692 − 147 = 545', tool={'k': 'base10', 'a': 692, 'b': 147, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 426 − 118 with your number cards.', choices=[307, 308, 309], answer=308, correct_when='Shows 308 (number cards, arrow cards or base ten): 3B collects 308 riyals · 426 + 308 = 734 riyals', tool={'k': 'base10', 'a': 426, 'b': 118, 'op': '-'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 62 − 18 with your number cards.', choices=[43, 44, 45], answer=44, correct_when='Shows 44 (the number cards): 5 tens 12 ones · 12 − 8 = 4 · 5 − 1 = 4 · 44', tool={'k': 'base10', 'a': 62, 'b': 18, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does 325 − 119 need an exchange?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (5 − 9: not enough) · 206', tool={'k': 'base10', 'a': 325, 'b': 119, 'op': '-'}),
    ],
})
