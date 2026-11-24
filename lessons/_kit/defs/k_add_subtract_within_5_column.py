"""Kindergarten · Add and subtract within 5 written vertically (column form).
Custom CCSS lesson #1 (K.OA.A.5: fluently add and subtract within 5). No White Rose step exists.
Sources: the CCSS standard; the site lists no EE for K.OA.A.5 and refers to M.EE.1.NBT.4 and M.EE.1.NBT.6
(compose / decompose quantities to 5 in more than one way), used for the Tier 2 access notes. Pictures are our own:
objects beside each column sum, crossed out for take away."""
import svg
from lessons import _gd
from defs._k_w09 import trk
from defs._cc_b1 import w4, col, row, fr, frs, choices, vis, big, MINUS, YEL, RED, GRN, BLU

M = MINUS
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def same_two(a, op, b, c):
    """the horizontal sum and the column sum side by side (Learn picture)."""
    h = svg._svg(300, 90, f'<text x="150" y="62" font-family="Andika, sans-serif" font-size="56" font-weight="700" text-anchor="middle">{a} {op} {b} = {c}</text>')
    arrow = svg._svg(70, 90, '<path d="M8,45 H52 M40,30 L56,45 L40,60" fill="none" stroke="#1f5fbf" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg.side_by_side(h, arrow, col(a, op, b, c, fs=50), gap=10)


W4, WARM = w4([
    dict(q=f'Circle the <b>triangle</b>.{vis(svg.shapes_row())}', a="the triangle (3rd shape)", slide="Circle the triangle.",
         strand="Shape", when="last term"),
    dict(q=f'Circle the <b>bigger</b> number.{choices([4, 7])}', a="7", slide="Circle the bigger number: 4 or 7.",
         strand="Compare", when="last term"),
    dict(q=f'Count the dots.{vis(svg.dots(8, per_row=4, r=10, gap=28))}{big("{B}")}', a="8", slide="Count the dots. How many?",
         strand="Counting", when="fluency"),
    dict(q=f'Count forwards.{vis(trk([47, 48, 49, None], cell=56, h=56, fs=30))}', a="50", slide="Count forwards: 47, 48, 49, ___",
         strand="Number order", when="last month"),
])

L = dict(
    id="K_Add_subtract_within_5_column", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "numberline", "cube"],
    grade="Kindergarten",
    title="Add and subtract within 5 written vertically (column form)",
    ican="I can add and take away within 5 when the numbers go down.",
    ccss="K.OA.A.5",
    wrm="Custom CCSS lesson · #1",
    warm_domains=["Shape", "Compare", "Counting", "Number order"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count. Write the answer.{vis(row("apple", 2, s=32, add=1))}{big("2 + 1 = {B}")}', a="3", slide="2 apples and 1 more apple. 2 + 1 = ___"),
        dict(q=f'Count. Write the answer.{vis(row("ball", 4, take=1, s=32, col=YEL))}{big(f"4 {M} 1 = " + "{B}")}', a="3", slide=f"4 balls. Take away 1. 4 {M} 1 = ___"),
        dict(q=f'Circle the <b>take away</b> sign.{choices(["+", M, "="])}', a=M, slide=f"Circle the take away sign: +, {M} or =."),
    ],
    intro=dict(
        vocab=[("add +", "put together"), (f"take away {M}", "take some off"), ("column", "the numbers go down, one under the other")],
        svg=same_two(3, "+", 2, 5),
        rule="The numbers can go across or down. The answer goes under the line.",
        stem="___ add ___ is ___. ___ take away ___ is ___.",
    ),
    ido=[
        dict(prompt="Count. Write the answer.", svg=col(2, "+", 1, pic=row("apple", 2, s=60, add=1)), a="3",
             notes="DO: Point to the 2 apples, then the 1 more. SAY: “2 add 1 is 3.” Point down the column: 2, add 1, the line, 3."),
        dict(prompt="Count. Write the answer.", svg=col(4, M, 1, pic=row("ball", 4, take=1, s=60, col=YEL)), a="3",
             notes="DO: Count 4 balls. Cross 1 out. Count the balls left: 3. SAY: “4 take away 1 is 3.” Write 3 under the line."),
        dict(prompt="1 + 3 goes down in a column. Write the answer.", svg=svg.side_by_side(
            svg._svg(220, 80, '<text x="110" y="58" font-family="Andika, sans-serif" font-size="50" font-weight="700" text-anchor="middle">1 + 3 =</text>'),
            col(1, "+", 3, blank=None), gap=30), a="1 + 3 = 4 · column: 1, + 3, line, 4",
             notes="THINK ALOUD: “Same sum, but down. 1 on top. + 3 under it. Draw the line. 1 add 3 is 4.” Count on fingers: 1, then 2, 3, 4."),
    ],
    wedo=[
        dict(prompt="Count. Write the answer.", svg=col(3, "+", 2, pic=row("car", 3, s=60, col=BLU, add=2, col2=RED)), a="5",
             notes="Partners: A counts the blue cars, B counts the red cars. Together: “3 add 2 is 5.”"),
        dict(prompt="Count. Write the answer.", svg=col(5, M, 2, pic=row("star", 5, take=2, s=60)), a="3",
             notes="ASK: “How many stars at the start? How many crossed out? How many left?” Say: “5 take away 2 is 3.”"),
        dict(prompt="Count on your fingers. Write the answer.", svg=col(2, "+", 2), a="4",
             notes="Show 2 fingers on one hand, 2 on the other. Count all: 1, 2, 3, 4. ASK: “Is it add or take away? Look at the sign.”"),
        dict(prompt=f"Circle the column that shows 4 {M} 3.", svg=svg.side_by_side(col(4, "+", 3, 7, fs=60), col(4, M, 3, 1, fs=60), gap=70), a=f"the 2nd one (4 {M} 3 = 1)",
             notes="ASK: “Which sign do we need? Take away.” Point to the sign in each column first."),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Write the answer.", svg=col(1, "+", 1, pic=row("apple", 1, s=60, add=1, col2=GRN)), a="2"),
        dict(stars=1, prompt="Count. Write the answer.", svg=col(3, "+", 1, pic=row("bear", 3, s=60, add=1)), a="4"),
        dict(stars=1, prompt="Count. Write the answer.", svg=col(4, M, 2, pic=row("balloon", 4, take=2, s=60)), a="2"),
        dict(stars=2, prompt="Write the answer.", svg=col(2, "+", 3), a="5"),
        dict(stars=2, prompt="Write the answer.", svg=col(5, M, 1), a="4"),
        dict(stars=2, prompt="Write the answer.", svg=col(0, "+", 4), a="4"),
        dict(stars=3, prompt="Write the missing number.", svg=col(2, "+", None, 5, blank="b"), a="3 (2 + 3 = 5)"),
        dict(stars=3, prompt=f"Circle True or False. Tiny writes 4 {M} 1 = 5.", svg=col(4, M, 1, 5), work=TF + big("4 take away 1 is {B}").replace('class="big"', 'class="big" style="font-size:40pt"'),
             a="False. 4 take away 1 is 3."),
    ],
    exit=[
        dict(wide=True, prompt="Count. Write the answer.", svg=col(3, "+", 1, pic=row("cookie", 3, s=60, add=1)), a="4"),
        dict(wide=True, prompt="Count. Write the answer.", svg=col(5, M, 3, pic=row("marble", 5, take=3, s=60)), a="2"),
    ],
)
L["student_intro"] = "In this lesson we will add and take away when the numbers go down, one under the other."

# ---------- Custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · K.OA.A.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A sum can go across or down: we read the column from the top, look at the sign, and write the answer under the line: “___ add ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> look at the sign first (+ or −). The line means “is”: the answer goes under it, under the ones.</div>
<h4>Key model</h4><p>Objects beside the column, crossed out for take away; fingers; 5 counters on a ten frame.</p>
<h4>Avoid</h4><p>Numbers over 5. Exchange or tens: there is only one digit in each row.</p>
<h4>Standard</h4><p>K.OA.A.5 Fluently add and subtract within 5. The site lists no EE for this standard; it refers to EE.1.NBT.4 and EE.1.NBT.6 (compose and decompose quantities up to 5 in more than one way).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shape, compare, counting, number order.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add 1 with a picture: 2 + 1.</li><li>Take away 1 with a picture: 4 − 1.</li><li>Know the take away sign.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count a set of 5 one by one, practice counting objects to 5 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>add +</b> = put together</li><li><b>take away −</b> = take some off</li><li><b>column</b> = the numbers go down, one under the other</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the sign. Add or take away?”</li><li>“Read it from the top.”</li><li>“The answer goes under the line.”</li></ul>
<h4>Routine</h4><p>See it (objects), say it (stem), write it (column). Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add with objects; say the sum; point down the column.</li><li>Take away: cross out, count what is left.</li><li>Rewrite a sum from across to down.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds when the sign is −:</b> “Touch the sign first. Take away.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says a sum to 5 (“3 add 2”). B shows it with fingers and writes it down. Swap.</p>
<h4>Watch for</h4><ul><li><b>Writes the answer beside the line:</b> “The answer goes under the line.”</li><li><b>Counts the crossed-out objects:</b> “Count only the ones left.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep 5 counters and a ten frame on each table. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: the three picture sums. Leave the missing number and Tiny until the column is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes)</h4><ul><li>3 + 1 = 4 with cookies. Shows: adds in a column.</li><li>5 − 3 = 2 with marbles. Shows: takes away in a column.</li></ul>
<h4>Show call</h4><p>Show 2 on top, + 2 under it, and 4 under the line. “Is it right? How do you know?” (2 add 2 is 4: count 2 fingers and 2 fingers.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ add ___ is ___.” “___ take away ___ is ___.”</p><h4>Support</h4><p>5 counters, a ten frame, fingers. EE access: make 5 in two parts in more than one way (2 and 3, 4 and 1) with cubes.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: trace the shapes; find 4 and 7 on a number track; touch each counter; count forwards on a track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 1 more apple.",
        steps=["Count the 2 apples.", "Count on 1 more: 3.", "Write 3."],
        tools=[{"k": "counters", "n": 3}, {"k": "tenframe", "count": 3}],
        point="Add 1 with a picture.", say="“2 apples. 1 more. How many now?”", ell="Frame: “2 add 1 is 3.”", tier2="Give 3 real cubes to count.",
        watch="Writing 2. Response: “Count all the apples: 1, 2, 3.”"),
    _gd(intro="In this problem we take away 1 ball.",
        steps=["Count the 4 balls.", "1 is crossed out.", "Count the balls left: 3."],
        tools=[{"k": "counters", "n": 4}, {"k": "tenframe", "count": 4}],
        point="Take away 1 with a picture.", say="“How many are left?”", ell="Gesture: sweep 1 away with your hand for “take away”.", tier2="Use 4 cubes; take 1 off the table.",
        watch="Writing 4 (counts all). Response: “Do not count the crossed-out ball.”", stuck="Gate: if counting to 5 is not secure, practice counting objects first."),
    _gd(intro="In this problem we find the take away sign.",
        steps=["Point to each sign.", "Say: plus, take away, equals.", "Circle the take away sign."],
        point="Know + and −.", say="“Which sign means take away?”", ell="Teach the gesture: hands together for +, one hand pulls away for −.", tier2="Forced choice: + or − only.",
        watch="Circling =. Response: “= means is. Take away is a short line.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: add, take away and column.", point="The same sum can go across or down. The answer goes under the line.",
                       ell="Pre-teach 3 words: add, take away, column. Point down the column as you read it.",
                       student="“___ add ___ is ___. ___ take away ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: make 5 with cubes in two parts in more than one way (3 and 2, 4 and 1).")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 2 apples and 1 apple.",
        steps=["Count 2 apples.", "Count 1 more.", "Say: “2 add 1 is 3.”", "Write 3 under the line."],
        tools=[{"k": "counters", "n": 3}, {"k": "column", "op": "+", "a": 2, "b": 1}],
        point="Add in a column with a picture: the column is the same 2 apples and 1 more, written down, so the answer is the total of all the apples.", say="“Read it from the top: 2, add 1.”", student="“2 add 1 is 3.”", ell="Point to each number as the class says it.",
        tier2="Move real apples or cubes together.", watch="Writing 21 (copies the digits). Response: “The line means is. 2 add 1 is 3.”"),
    _gd(intro="In this problem we take away 1 ball from 4 balls.",
        steps=["Count 4 balls.", "Cross out 1.", "Count the balls left: 3.", "Write 3 under the line."],
        tools=[{"k": "counters", "n": 4}, {"k": "column", "op": "-", "a": 4, "b": 1}],
        point="Take away in a column with a picture: the crossed-out ball is the 1 we take away, so the answer is the balls still there.", say="“Look at the sign: take away.”", student="“4 take away 1 is 3.”", ell="Gesture: pull 1 away.",
        tier2="Take 1 cube off a tower of 4.", watch="Adding (writes 5). Response: “Touch the sign. It is take away.”"),
    _gd(intro="In this problem we write 1 + 3 down, in a column.",
        steps=["Write 1 on top.", "Write + 3 under it.", "Draw the line.", "Count on: 1, then 2, 3, 4. Write 4."],
        tools=[{"k": "column", "op": "+", "a": 1, "b": 3}, {"k": "numberline", "from": 0, "to": 5, "jumps": [[1, 2, ""], [2, 3, ""], [3, 4, ""]]}],
        point="Same sum, across or down: the numbers and the sign do not change, so the answer does not change.", say="“Same sum. Now it goes down.”", student="“1 add 3 is 4.”", ell="Gesture: hand across, then hand down.",
        tier2="Give number cards 1, +, 3 to lay down in a column.", watch="Writing the + on the top row. Response: “The sign goes next to the second number.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we add 3 cars and 2 cars.",
        steps=["Count the blue cars: 3.", "Count the red cars: 2.", "Count all: 5.", "Write 5 under the line."],
        tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        point="Add in a column: 3 blue cars and 2 red cars are the 2 parts; the answer is all the cars.", say="“How many cars in all?”", student="“3 add 2 is 5.”", ell="Partners say the stem together.",
        tier2="Count with a finger on each car.", watch="Writing 32. Response: “Count all the cars. 3 add 2 is 5.”"),
    _gd(intro="In this problem we take away 2 stars from 5 stars.",
        steps=["Count 5 stars.", "2 are crossed out.", "Count the stars left: 3.", "Write 3."],
        tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        point="Take away in a column: 2 stars are taken away, so fewer are left than at the start.", say="“How many are left?”", student="“5 take away 2 is 3.”", ell="Gesture: pull 2 away.",
        tier2="Use 5 cubes and take 2 away.", watch="Counting the crossed-out stars. Response: “Count only the stars left.”"),
    _gd(intro="In this problem we add 2 and 2 with our fingers.",
        steps=["Look at the sign: add.", "Show 2 fingers, then 2 fingers.", "Count all: 4.", "Write 4."],
        tools=[{"k": "counters", "n": 4}, {"k": "tenframe", "count": 4}],
        point="Add in a column with no picture: fingers stand for the objects, so we can still count all.", say="“Show it on your fingers.”", student="“2 add 2 is 4.”", ell="Choral: “2 add 2 is 4.”",
        tier2="Give 4 cubes in two colors.", watch="Writing 2. Response: “Count both hands.”"),
    _gd(intro=f"In this problem we find the column that shows 4 {M} 3.",
        steps=["Look at each sign.", "We need take away.", "Circle the 2nd column."],
        point="Read the sign in a column: the same 2 numbers give a different answer with + or −, so the sign tells us what to do.", say="“Which column has take away?”", student="“This one. 4 take away 3 is 1.”", ell="Point to each sign and name it.",
        tier2="Cover one column; check one at a time.", watch="Circling the + column. Response: “Look at the sign first.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 1 apple and 1 apple.",
        steps=["Count 1 apple.", "Count 1 more.", "Write 2 under the line."], tools=[{"k": "counters", "n": 2}],
        point="★ Add with a picture.", tell="“Count all the apples.”", ell="Frame: “1 add 1 is 2.”", tier2="Use 2 real cubes.", watch="Writing 11. Response: “1 add 1 is 2.”"),
    _gd(intro="In this problem we add 3 bears and 1 bear.",
        steps=["Count 3 bears.", "Count on 1 more: 4.", "Write 4 under the line."], tools=[{"k": "counters", "n": 4}],
        point="★ Add with a picture.", tell="“Start at 3. Count on 1.”", ell="Frame: “3 add 1 is 4.”", tier2="Count each bear with a finger.", watch="Writing 3. Response: “1 more. Count on.”"),
    _gd(intro="In this problem we take away 2 balloons from 4 balloons.",
        steps=["Count 4 balloons.", "2 are crossed out.", "Count the balloons left: 2.", "Write 2."], tools=[{"k": "counters", "n": 4}],
        point="★ Take away with a picture.", tell="“Count only the balloons left.”", ell="Gesture: pull 2 away.", tier2="Take 2 cubes off a tower of 4.", watch="Writing 6 (adds). Response: “Look at the sign: take away.”"),
    _gd(intro="In this problem we add 2 and 3 with no picture.",
        steps=["Look at the sign: add.", "Show 2 fingers, then 3 fingers.", "Count all: 5. Write 5."], tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        point="★★ Add in a column.", tell="“Use your fingers.”", ell="Frame: “2 add 3 is 5.”", tier2="Give 5 cubes in two colors.", watch="Writing 23. Response: “The line means is. 2 add 3 is 5.”"),
    _gd(intro="In this problem we take away 1 from 5.",
        steps=["Look at the sign: take away.", "Show 5 fingers. Put 1 down.", "Count the fingers up: 4. Write 4."], tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        point="★★ Take away in a column.", tell="“Check the sign first.”", ell="Frame: “5 take away 1 is 4.”", tier2="Use 5 cubes.", watch="Writing 6. Response: “Take away makes it fewer.”"),
    _gd(intro="In this problem we add 0 and 4.",
        steps=["0 means none.", "Show 0 fingers, then 4 fingers.", "Count all: 4. Write 4."], tools=[{"k": "counters", "n": 4}],
        point="★★ Add 0.", tell="“0 is none. Adding none: the number stays the same.”", ell="Frame: “0 add 4 is 4.”", tier2="Show an empty plate and a plate of 4.", watch="Writing 0 or 5. Response: “0 is none. 4 stays 4.”"),
    _gd(intro="In this problem we find the missing number: 2 add what is 5?",
        steps=["Show 2 fingers.", "Count on to 5: 3, 4, 5.", "Count the new fingers: 3.", "Write 3 in the box."], tools=[{"k": "tenframe", "count": 2}, {"k": "counters", "n": 5}],
        point="★★★ Missing number in a column.", tell="“Start at 2. Count on to 5.”", ell="Frame: “2 add 3 is 5.”", tier2="EE access: make 5 with cubes: 2 red, then add blue to make 5.",
        watch="Writing 7 (adds 2 and 5). Response: “The answer is 5. What do we add to 2?”", reveals="Knows the parts of 5. Skip if overloaded."),
    _gd(intro=f"In this problem Tiny writes 4 {M} 1 = 5. Is Tiny right?",
        steps=["Look at the sign: take away.", "Show 4 fingers. Put 1 down.", "Count the fingers up: 3.", "Circle False. Write 3."], tools=[{"k": "counters", "n": 4}],
        point="★★★ Spot Tiny's mistake.", tell="“Take away makes it fewer. Is 5 fewer than 4?”", ell="Frame: “Tiny is wrong. 4 take away 1 is 3.”", tier2="Use 4 cubes.",
        watch="Circling True. Response: “Look at the sign. Tiny added.”", reveals="Reads the sign. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add 3 cookies and 1 cookie.", steps=["Count 3 cookies.", "Count on 1.", "Write 4."], tools=[{"k": "counters", "n": 4}],
        point="Add in a column.", reveals="4. Adds in a column with a picture.", ell="Read the prompt aloud.", tier2="Allow fingers.", watch="Writing 31. Note it for tomorrow."),
    _gd(intro="In this problem we take away 3 marbles from 5 marbles.", steps=["Count 5 marbles.", "3 are crossed out.", "Count the marbles left: 2. Write 2."], tools=[{"k": "counters", "n": 5}],
        point="Take away in a column.", reveals="2. Takes away in a column.", ell="Read the prompt aloud.", tier2="Allow fingers.", watch="Writing 8 (adds). Note it for tomorrow."),
]): p["guide"] = g
