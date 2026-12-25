"""G4 · Solve problems with multiplication and division.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 11 teaching slides, worksheet, TA pre-teach,
answers, and its Guide D teaching guide (Curriculum Hub). Word problems are shortened for SPED/ELL and every one
has a bar model (or equal groups) drawn as svg, with the calculation and answer boxes under it."""
import svg
from lessons import SBOX, lines, choices, _gd
from defs._g4_fractions import eqm, says, col, row
from defs._g4_problems import S, DEC, bar_model, groups, steps, BLUE, LORANGE

ANS = lambda unit: f'<p class="frame" style="line-height:10mm">Answer: {SBOX} {unit}</p>'



OP = choices(["×", "÷"])


L = dict(
    id="G4_Solve_problems_mult_and_div", warm_h=30, check_h=50,
    tools=["grid", "multchart", "counters", "pvchart"],
    grade="Grade 4",
    title="Solve problems with multiplication and division",
    ican="I can choose × or ÷ to solve a word problem and explain my answer.",
    ccss="4.OA.A.2, 4.OA.A.3",
    wrm="WRM Year 5 · Spring Block 1 · Step 11",
    warm_domains=["Fractions", "Time", "Shapes", "Subtract"],
    warm=[
        dict(low=dict(q=f'5 equal parts. 3 are shaded. What fraction is not shaded?<p class="big">{SBOX}</p>', a="2/5", slide="5 equal parts. 3 are shaded. What fraction is not shaded? ___"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">3/3 ◯ 6/6</p>', a="3/3 = 6/6 (both are 1 whole)", slide="Write <, > or =: 3/3 ○ 6/6")),
        dict(low=dict(q=f'It is 11:50. Prayer is at 12:05. How many minutes to wait?<p class="big">{SBOX} minutes</p>', a="15", slide="It is 11:50. Prayer is at 12:05. How many minutes to wait? ___ minutes"),
             high=dict(q=f'It is 11:38. Prayer is at 12:05. How many minutes to wait?<p class="big">{SBOX} minutes</p>', a="27", slide="It is 11:38. Prayer is at 12:05. How many minutes to wait? ___ minutes")),
        dict(low=dict(q=f'Is a triangle a quadrilateral?{choices(["Yes", "No"])}', a="No: a triangle has 3 sides", slide="Is a triangle a quadrilateral?"),
             high=dict(q=f'A shape has 4 sides. Is it always a rectangle?{choices(["Yes", "No"])}', a="No: for example a rhombus or a trapezoid", slide="A shape has 4 sides. Is it always a rectangle?")),
        dict(low=dict(q=f'<p class="big">913 − 467 = {SBOX}</p>', a="446", slide="913 − 467 = ___"),
             high=dict(q=f'<p class="big">7,005 − 2,368 = {SBOX}</p>', a="4,637", slide="7,005 − 2,368 = ___")),
    ],
    prereq=[
        dict(q=f'4 bags. 6 candies in each bag. How many candies? Circle × or ÷.{OP}', a="× (4 × 6 = 24 candies)",
             slide="4 bags, 6 candies in each bag. How many candies? × or ÷?"),
        dict(q=f'<p class="big">84 ÷ 4 = {SBOX}</p>', a="21", slide="84 ÷ 4 = ___"),
        dict(q=f'<p class="frame">26 ÷ 4 = {SBOX}</p>', a="6 r 2", slide="26 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("operation", "the sign you choose: ×, ÷, + or −"), ("remainder", "the amount left over"),
               ("altogether", "the total, all together")],
        svg=col(row(bar_model(["6", "6", "6", "6"], "?", "4 groups", w=420), eqm(["×  find the total"], fs=30), gap=20),
                row(bar_model(["?", "?", "?", "?"], "24", "share into 4", w=420), eqm(["÷  share or group"], fs=30), gap=20), gap=20),
        rule="Equal groups, find the total: multiply. Share or group a total: divide. Then answer the question in a sentence.",
        stem="I know ___ and ___, so I will ___ (× or ÷).",
    ),
    ido=[
        dict(wide=True, prompt="A sports team has 15 players. There are 32 teams. How many players are there altogether?",
             svg=bar_model(["15", "15", "15", "…", "15"], "?", "32 teams"),
             work=S("15 × 32 = □") + ANS("players"), a="15 × 32 = 480 players",
             notes="READ it twice. SAY: 'What do I know? 15 players in each team, 32 teams. Equal groups, find the total: multiply.' Draw the bar: one box per team. Work it out: 15 × 30 = 450, 15 × 2 = 30, 450 + 30 = 480. Say the stem: 'I know 15 and 32, so I will multiply.'"),
        dict(wide=True, prompt="480 players. 378 players scored a point. How many players scored 0 points?",
             svg=bar_model(["378", "?"], "480", fills=[BLUE, LORANGE], sizes=[378, 102]),
             work=S("480 − 378 = □") + ANS("players"), a="480 − 378 = 102 players",
             notes="SAY: 'This is step 2. First I found 480. Now the bar has two parts: 378 scored, the rest did not.' Point to the ?: 'Part unknown, so subtract.' 480 − 378 = 102. 'First I multiplied, then I subtracted.'"),
        dict(prompt="Rashid puts 4 candies in each party bag. Rashid has 615 candies. How many bags can Rashid fill?",
             svg=bar_model(["4", "4", "4", "…", "4", "3"], "615", None, fills=[BLUE] * 5 + [LORANGE]),
             work=S("615 ÷ 4 = □") + ANS("bags"), a="615 ÷ 4 = 153 r 3, so 153 bags (3 candies left over)",
             notes="SAY: 'A total, put into groups of 4: divide.' Short division: 615 ÷ 4 = 153 r 3. THINK ALOUD: 'What does the 3 mean? 3 candies left over. A bag needs 4, so they cannot fill another bag.' Answer: 153 bags."),
    ],
    wedo=[
        dict(prompt="Pencils are packed in boxes of 6. There are 735 pencils. How many full boxes? How many pencils are left over?",
             svg=bar_model(["6", "6", "6", "…", "6", "?"], "735", None, fills=[BLUE] * 5 + [LORANGE]),
             work=S("735 ÷ 6 = □", "Full boxes: □", "Left over: □"),
             a="735 ÷ 6 = 122 r 3: 122 full boxes, 3 pencils left over",
             notes="ASK: 'Total or groups? We know the total and the group size, so divide.' Partners do the short division. 'Which number is the full boxes? Which is left over?'"),
        dict(prompt="150 people come to a party. Each table seats 8 people. How many tables are needed?",
             svg=bar_model(["8", "8", "8", "…", "8", "?"], "150", None, fills=[BLUE] * 5 + [LORANGE]),
             work=S("150 ÷ 8 = □", "□ tables"),
             a="150 ÷ 8 = 18 r 6, so 19 tables",
             notes="ASK: 'Where do the last 6 people sit?' They need another table. 'Needed means everyone has a seat, so round up.' 19 tables."),
        dict(prompt="A pack has 6 bottles. A box holds 3 packs. A shop orders 24 boxes. How many bottles?",
             svg=bar_model(["6", "6", "6"], "1 box = ?", None),
             work=S("6 × 3 = n,  n = □", "n × 24 = □"),
             a="6 × 3 = 18, 18 × 24 = 432 bottles",
             notes="ASK: 'What must we find first?' The bottles in one box: 6 × 3 = 18. 'Then?' 18 × 24 = 432. Partners say: 'First I ___, then I ___.'"),
        dict(prompt="Mrs Rose buys 13 packs of 5 crayons. Mrs Rose puts 8 crayons in each pot. How many pots does Mrs Rose need?",
             svg=bar_model(["5", "5", "5", "…", "5"], "?", "13 packs"),
             work=S("13 × 5 = n,  n = □", "n ÷ 8 = □", "□ pots"),
             a="13 × 5 = 65, 65 ÷ 8 = 8 r 1, so 9 pots",
             notes="Cold call: 'Step 1?' 13 × 5 = 65 crayons. 'Step 2?' 65 ÷ 8 = 8 r 1. 'Does the last crayon need a pot?' Yes: 9 pots."),
    ],
    youdo=[
        dict(stars=1, prompt="7 boxes of 24 eggs. How many eggs?",
             svg=bar_model(["24"] * 7, "?", "7 boxes"),
             work=S("24 × 7 = □") + ANS("eggs"), a="24 × 7 = 168 eggs"),
        dict(stars=1, prompt="4 children share 96 stickers. How many each?",
             svg=bar_model(["?", "?", "?", "?"], "96", "4 children"),
             work=S("96 ÷ 4 = □") + ANS("stickers"), a="96 ÷ 4 = 24 stickers"),
        dict(stars=1, prompt="47 apples. A bag holds 5. How many full bags?",
             work=S("47 ÷ 5 = □") + ANS("full bags"), a="47 ÷ 5 = 9 r 2, so 9 full bags"),
        dict(stars=2, prompt="30 children. A car takes 4. How many cars are needed?",
             work=S("30 ÷ 4 = □") + ANS("cars"), a="30 ÷ 4 = 7 r 2, so 8 cars"),
        dict(stars=2, prompt="8 boxes of 25 pens. 64 are sold. How many are left?",
             work=S("8 × 25 = n,  n = □", "n − 64 = □") + ANS("pens"), a="8 × 25 = 200, 200 − 64 = 136 pens"),
        dict(stars=2, prompt="The school needs 243 notebooks. A pack has 5 notebooks. How many packs are needed?",
             work=S("243 ÷ 5 = □") + ANS("packs"), a="243 ÷ 5 = 48 r 3, so 49 packs"),
        dict(stars=3, prompt="Amir and 3 friends share 60 cards. Amir is wrong. Why?",
             svg=says("Amir", ["60 ÷ 3 = 20 each"], w=300, fs=26),
             work=lines(2), a="4 people share (Amir and 3 friends), so 60 ÷ 4 = 15 cards each, not 20."),
        dict(stars=3, prompt="A box of 6 cakes costs QR 4. Sara needs 40 cakes. How much does Sara pay?",
             work=S("40 ÷ 6 = □", "Boxes: □", "Cost: QR □"),
             a="40 ÷ 6 = 6 r 4, so 7 boxes. 7 × QR 4 = QR 28"),
    ],
    exit=[
        dict(wide=True, prompt="259 people. Each table seats 8 people. How many tables are needed? How many empty seats are on the last table?",
             work=S("259 ÷ 8 = □", "Tables: □    Empty seats: □") + "", a="259 ÷ 8 = 32 r 3, so 33 tables. 8 − 3 = 5 empty seats."),
        dict(wide=True, prompt="6 packs of 24 stickers are shared between 3 people. How many stickers does each person get?",
             work=S("6 × 24 = n,  n = □", "n ÷ 3 = □ stickers"), a="6 × 24 = 144, 144 ÷ 3 = 48 stickers each"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 11 · Solve problems with multiplication and division"
L["guide_url"] = "https://drive.google.com/file/d/1UzbTDgQ5nGo5ztHNhUBoG8M2qyihDcQc/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A word problem tells us which operation to use: multiply to find a total from equal groups, divide to share or group. Then read the story to explain the answer: “I know ___ and ___, so I need to ___ (× or ÷). The remainder means ___.”</p>
<div class="dnm"><b>Do not miss:</b> choose × or ÷ from the structure, then answer the real question. 153 r 3 is not an answer: say what it means (153 bags, 3 candies left).</div>
<h4>Key model</h4><p>The bar model: whole known and parts unknown, divide; one part repeated, multiply. A Know → Operation → Answer plan for 2-step problems.</p>
<h4>Avoid</h4><p>Do not re-teach column × or short ÷ from scratch. Teach the choice.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, shapes, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Choose × from a story (4 bags of 6).</li><li>Short division: 84 ÷ 4 = 21.</li><li>Division with a remainder: 26 ÷ 4 = 6 r 2.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot yet choose × or ÷ from a story, run the instructional assistant pre-teach first: “What do you know? What operation is needed?” before any calculating. Use small numbers (60 ÷ 4) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>operation</b> = the sign you choose: ×, ÷, + or −</li><li><b>remainder</b> = the amount left over</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“What do you know? What must you find?”</li><li>“Which operation is needed, multiply or divide? Why?”</li><li>“In a two-step problem, what must you find first?”</li><li>“There is a remainder. What does it mean here?”</li></ul>
<h4>Routine</h4><p>Read it, draw the bar, say the structure, solve it, answer in a sentence. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Underline the numbers and the question.</li><li>“What do I know? What must I find?”</li><li>Draw the bar. Choose × for a total, ÷ to share or group.</li><li>Two steps: what comes first?</li><li>Calculate, then say what the answer (and remainder) means.</li></ol>
<h4>Watch for</h4><ul><li><b>Chooses the wrong operation:</b> “Are we finding a total, or sharing / grouping?” Draw the bar first.</li><li><b>Stops at 153 r 3:</b> “153 what? What is the 3?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says what we know, partner B chooses the operation and says why. Swap for step 2.</p>
<h4>Watch for</h4><ul><li><b>Drops the remainder when everyone must be seated (150 ÷ 8 → 18 tables):</b> “Where do the last 6 people sit?” Round up.</li><li><b>Wrong order in a 2-step problem:</b> “What must you find first?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is this multiply or divide?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: choose the operation, calculate, answer the question. Leave the ★★★ problems (Amir, cake prices) until single-step choosing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>259 people, 8 per table: 33 tables, 5 empty seats. Shows: chooses ÷, rounds up, interprets the remainder.</li><li>6 packs of 24 shared by 3: 144 ÷ 3 = 48. Shows: plans a 2-step problem (× then ÷) in order.</li></ul>
<h4>Show call</h4><p>Show a sample answer: “Huda and 2 friends share 45 dates. 45 ÷ 2 = 22 r 1.” Ask: “How many people share? What is wrong?” (3 people: 45 ÷ 3 = 15 each.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I know ___ and ___, so I will ___ (× or ÷).”</p><h4>Support</h4><p>Times table square, place value counters, × and ÷ operation cards.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a clock ready for the time row.")
for p, g in zip(L["prereq"], [
    _gd(point="Equal groups, find the total: multiply.", say="“Are we finding a total or sharing?”",
        ell="Point to the × card or the ÷ card before speaking. Frame: “I will multiply because there are 4 equal bags.”",
        tier2="4 cups with 6 counters each; count the total.",
        watch="Circling ÷ because there are bags. “Do we know the total, or must we find it?”",
        stuck="Gate: if students cannot choose, run the instructional assistant pre-teach before the main lesson."),
    _gd(point="Short division is secure.", say="“How many 4s in 8 tens? In 4 ones?”",
        ell="Read it aloud: “84 divided by 4”. Frame: “84 ÷ 4 = 21.”",
        tier2="Place value counters in a chart: share 84 into 4 rows.",
        watch="Writing 12 (digits reversed) or 20. “Share the tens first, then the ones.”"),
    _gd(point="Division with a remainder.", say="“How many 4s in 26? How many are left?”",
        ell="Point to “r” = remainder, left over. Frame: “26 ÷ 4 = 6 remainder 2.”",
        tier2="Draw 26 dots and ring groups of 4.", watch="Writing 6 r 3 or 7 r 2. “Count in 4s: 24. How many more to 26?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Read the structure: equal groups and a total unknown means ×; a total shared or grouped means ÷. Then answer the question in words.",
                       ell="Pre-teach 3 words only: operation, remainder, altogether. Say each word, students repeat, point to the bar.",
                       student="“I know ___ and ___, so I will ___ (× or ÷).” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: draw the bar and show where the ? is before any calculation. Keep it visible.")
for p, g in zip(L["ido"], [
    _gd(point="Equal groups, total unknown: multiply. 15 × 32 = 480.", say="“What do you know? What must you find?”", student="“I know 15 and 32, so I will multiply.”",
        ell="Underline the numbers and the question; point to each part of the bar. Teach “altogether” = the total.",
        tier2="Split 32 into 30 and 2 and write each part on its own line.",
        watch="Adding 15 + 32. “32 teams of 15. Is that + or ×?”"),
    _gd(point="Step 2: a part is unknown, so subtract. 480 − 378 = 102.", say="“In a two-step problem, what must you find first?”", student="“First I multiplied, then I subtracted.”",
        ell="Point to “scored 0 points” = did not score. Gesture the two parts of the bar.",
        tier2="Keep step 1 on the board beside step 2.",
        watch="Adding 480 + 378. “The ? is a part of the bar. Part unknown: subtract.”"),
    _gd(point="Group a total: divide, then interpret the remainder. 615 ÷ 4 = 153 r 3, so 153 bags.", say="“There is a remainder. What does it mean here?”",
        student="“There are 3 left over, so Rashid can fill 153 bags.”",
        ell="Underline “fill” = make full. Point to the orange 3 on the bar.",
        tier2="Place value counters for 615 shared into 4 rows.",
        watch="Writing 153 r 3 as the answer, or 154 bags. “Can 3 candies fill a bag of 4?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Full boxes and left over: 122 full boxes, 3 left.", say="“Which number is the full boxes? Which is left over?”",
        ell="Partners point to each box in the answer and read it aloud: “122 full boxes, 3 left over.”",
        tier2="Short division frame with the place value chart beside it.",
        watch="Swapping the numbers (3 full boxes, 122 left). “The answer is the boxes. The remainder is left over.”"),
    _gd(point="Needed means round up: 19 tables.", say="“Where do the last 6 people sit?”",
        ell="Underline “needed”. Frame: “The remainder is 6, so we need 19 tables.”",
        watch="Answering 18 tables (drops the remainder). “Where do the last 6 people sit?”", tier2="Draw the last table with 6 people and 2 empty seats."),
    _gd(point="Two steps: × then ×. 6 × 3 = 18, 18 × 24 = 432.", say="“What must we find first?”", student="“First I found one box, then I multiplied by 24.”",
        ell="Point to “pack” and “box” with a picture: a pack goes inside a box.",
        tier2="Cover step 2 until 18 bottles in 1 box is written.",
        watch="Multiplying 6 × 24 and stopping. “How many bottles in one box first?”"),
    _gd(point="Two steps: × then ÷, then round up: 9 pots.", say="“Does the last crayon need a pot?”",
        ell="Teach “pot” with a real pot of crayons. Frame: “First I ___, then I ___.”",
        tier2="Count in 8s on the times table square to 64, then 1 more.",
        watch="Answering 8 pots or 8 r 1 pots. “Where does the last crayon go?”",
        stuck="Forced choice: “8 pots or 9 pots?” then explain."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Equal groups, total unknown: 24 × 7 = 168.",
        steps="1. Read: 7 boxes, 24 in each. 2. Equal groups, find the total: ×. 3. 20 × 7 = 140, 4 × 7 = 28. 4. 140 + 28 = 168 eggs.",
        tell="“Look at the bar: 7 equal boxes. The total is the ?.”",
        ell="Frame: “I know 7 and 24, so I will multiply.”",
        tier2="Times table square; break apart 20 × 7 and 4 × 7.", watch="Adding 24 + 7. “7 boxes of 24: + or ×?”"),
    _gd(point="Share equally: 96 ÷ 4 = 24.",
        steps="1. Read: 96 shared by 4. 2. The total is known, so ÷. 3. 96 ÷ 4 = 24. 4. Answer: 24 stickers each.",
        tell="“Share means divide. The total is 96.”",
        ell="Teach “share” = give the same to each. Frame: “I know 96 and 4, so I will divide.”",
        tier2="Place value counters: share 9 tens and 6 ones into 4 rows.",
        watch="Multiplying 96 × 4. “Is 96 the total? Then share it.”"),
    _gd(point="Full bags: 47 ÷ 5 = 9 r 2, answer 9.",
        steps="1. 47 ÷ 5 = 9 r 2. 2. Read again: “full bags”. 3. 2 apples do not fill a bag: drop them. 4. Answer: 9 full bags.",
        tell="“Look for the word full. Do the 2 left over fill a bag?”",
        ell="Underline “full”. Frame: “The remainder is 2, so the answer is 9.”",
        tier2="Draw 47 dots in rows of 5 and ring each full row.", watch="Answering 10 bags. “Is the 10th bag full?”"),
    _gd(point="★★ Needed: round up, 8 cars.",
        steps="1. 30 ÷ 4 = 7 r 2. 2. Read again: “needed”. 3. 2 children still need a car: round up. 4. Answer: 8 cars.",
        tell="“Needed means everyone must go. Look out for children left behind.”",
        ell="Underline “needed”. Frame: “The remainder is 2, so we need 8 cars.”",
        tier2="Draw 30 dots, ring groups of 4, then point to the 2 left.",
        watch="Answering 7 cars (2 children left behind). “Can 2 children stay at home?”"),
    _gd(point="★★ Two steps: × then −. 200 − 64 = 136.", student="“First I multiplied, then I subtracted.”",
        steps="1. All the pens: 8 × 25 = 200. 2. Some are sold: subtract. 3. 200 − 64 = 136 pens.",
        tell="“Two steps. Find all the pens first, then take away the sold ones.”",
        ell="Teach “sold” = people bought them, they are gone. Frame: “First I multiplied, then I subtracted.”",
        tier2="Cover step 2 until 200 is written. 8 × 25 as 4 lots of 50.",
        watch="Stopping at 200. “Did you answer the question: how many are left?”"),
    _gd(point="★★ The school needs every notebook: round up, 49 packs.",
        steps="1. 243 ÷ 5 = 48 r 3. 2. Read again: “needed”. 3. The 3 notebooks need a pack too: round up. 4. Answer: 49 packs.",
        tell="“Every notebook needs a pack. Look at the remainder.”",
        ell="Underline “needed”. Frame: “The remainder is 3, so we need 49 packs.”",
        tier2="Short division frame; count in 5s on the times table square.",
        watch="Answering 48 packs. “Where do the 3 notebooks go?”"),
    _gd(point="★★★ Amir divided by 3, but 4 people share.", student="“Amir is wrong. Amir and 3 friends is 4 people, so 60 ÷ 4 = 15.”",
        steps="1. Count the people: Amir and 3 friends is 4. 2. Divide: 60 ÷ 4 = 15. 3. Write: “4 people share, not 3.”",
        tell="“Count the people carefully. Is Amir one of them?”",
        ell="Frame: “Amir is wrong because ___.” Act it out with 4 students.",
        tier2="Draw 4 stick people and share 60 as 6 tens.",
        watch="Agreeing with Amir because 60 ÷ 3 = 20 is correct. “How many people share?”",
        reveals="Reads who is sharing. Skip if overloaded."),
    _gd(point="★★★ Three steps: ÷, round up, then × the price: QR 28.",
        steps="1. Boxes: 40 ÷ 6 = 6 r 4. 2. Sara needs 4 more cakes: round up to 7 boxes. 3. Cost: 7 × QR 4 = QR 28.",
        tell="“Find the boxes first. Then find the cost. Look out: Sara needs every cake.”",
        ell="Teach “cost” = how much money. Frame: “Sara needs ___ boxes, so it costs ___.”",
        tier2="Do the boxes question only; draw 7 boxes of 6 cakes.",
        watch="Using 6 boxes (QR 24) or 40 × QR 4. “Does 6 boxes give 40 cakes?”",
        stuck="Draw 7 boxes of 6 cakes.", reveals="Multi-step planning. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="259 ÷ 8 = 32 r 3: 33 tables, 5 empty seats.", reveals="Chooses ÷, rounds up, interprets the remainder.",
        ell="Read both questions aloud. Point to “needed” and “empty seats”.",
        tier2="Times table square allowed. No other help: this is the check.",
        watch="Answering 32 tables, or 3 empty seats (the remainder). Note it for tomorrow; no help during the exit."),
    _gd(point="6 × 24 = 144, 144 ÷ 3 = 48.", reveals="Plans a 2-step problem (× then ÷) in order. Students who stop at 144 need the planner tomorrow.",
        ell="Read aloud. Point to “shared between” = divide.",
        tier2="Read aloud. Allow the times table square and place value counters.",
        watch="Stopping at 144 or doing 24 ÷ 3. Note it: re-teach with the planner."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q='<p class="big">47 + 38 = 50 + □</p>', a="35", slide="47 + 38 = 50 + ___", strand="Missing numbers", when="last week", calc=True),
    dict(q=f'Round 3,482 to the nearest 100.<p class="frame">{BOX}</p>', a="3,500", slide="Round 3,482 to the nearest 100.",
         strand="Rounding", when="last term", calc=False),
    dict(q='<p class="big">46 × 3 =</p>', a="138", slide="46 × 3 = ___", strand="Multiply", when="last month", calc=True),
]
L["student_intro"] = "In this lesson we will solve word problems. We will choose × or ÷ and answer in a sentence."
warm_guide(L, ["multiply", "missing numbers", "rounding", "2-digit by 1-digit multiplication"])
intros(L,
    learn="In this part we learn 3 words: operation, remainder and altogether.",
    prereq=["In this problem we choose × or ÷.", "In this problem we divide 84 by 4.", "In this problem we divide with a remainder."],
    ido=["In this problem we find how many players altogether.", "In this problem we find how many players scored 0 points.",
         "In this problem we find how many bags Rashid can fill."],
    wedo=["In this problem we find full boxes and pencils left over.", "In this problem we find how many tables are needed.",
          "In this problem we find how many bottles in 2 steps.", "In this problem we find how many pots are needed."],
    youdo=["In this problem we find how many eggs.", "In this problem we share stickers equally.", "In this problem we find how many full bags.",
           "In this problem we find how many cars are needed.", "In this problem we find how many pens are left.",
           "In this problem we find how many packs are needed.", "In this problem we explain why Amir is wrong.",
           "In this problem we find how much Sara pays."],
    exit=["In this problem we find tables and empty seats.", "In this problem we share stickers in 2 steps."])
fit_boxes(L)


# ---- 27 Nov (QA qw7): tools pre-loaded on every problem, Visual / concrete support card, warm-up wording and tools
def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


COLT = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
EQ = lambda g, e, r=0, item=None: dict({"k": "equalgroups", "groups": g, "each": e, "total": g * e + r}, **({"remainder": r} if r else {}), **({"item": item} if item else {}))
BAR_EQ = lambda g, e, unit: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "unit": unit, "answer": g * e}
BAR_GR = lambda t, e, unit, ans: {"k": "barmodel", "mode": "group", "total": t, "each": e, "groups": "?", "unit": unit, "answer": ans}
BAR_SH = lambda t, g, unit, ans: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "unit": unit, "answer": ans}
BAR_PW = lambda w, parts, unit, ans: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": parts, "unit": unit, "answer": ans}
MCH = lambda c, r=None: dict({"k": "multchart", "col": c}, **({"hit": [r, c]} if r else {}))


def _add(L, sec, items):
    assert len(items) == len(L[sec]), (sec, len(items), len(L[sec]))
    for p, (tools, sup) in zip(L[sec], items):
        p["guide"] = _gd(tools=tools) + p.get("guide", "") + _gd(support=sup)


_add(L, "prereq", [
    ([BAR_EQ(4, 6, "sweets"), EQ(4, 6, item="sweets")],
     _sup(["Put 6 counters in each of 4 cups.", "Count them all: 6, 12, 18, 24.", "We found a total: that is ×."],
          ["Draw 4 bags with 6 dots in each.", "Draw a bar of 4 equal parts of 6 and a ? for the total."],
          "“Equal groups and we find the total, so we multiply.”", [EQ(4, 6, item="sweets")])),
    ([COLT("÷", 84, 4), {"k": "pvchart", "cols": ["T", "O"], "digits": 84}],
     _sup(["Build 84 with 8 tens and 4 ones.", "Share the tens into 4 rows: 2 each.", "Share the ones: 1 each. Each row is 21."],
          ["Draw 4 circles. Share 8 tens, then 4 ones.", "Each circle has 2 tens and 1 one: 21."],
          "“Share the tens first, then the ones.”", [{"k": "pvchart", "cols": ["T", "O"], "digits": 84}, BAR_SH(84, 4, "", 21)])),
    ([COLT("÷", 26, 4), EQ(6, 4, 2)],
     _sup(["Take 26 counters.", "Make groups of 4: 6 groups.", "2 counters are left: the remainder."],
          ["Draw 26 dots. Ring groups of 4.", "Count the rings: 6. Count the dots left: 2."],
          "“6 groups of 4 is 24. 2 are left over.”", [EQ(6, 4, 2), MCH(4, 6)])),
])
_add(L, "ido", [
    ([BAR_EQ(32, 15, "players"), COLT("x", 15, 32)],
     _sup(["Show 1 team as 1 ten rod and 5 cubes: 15.", "32 teams is too many to build. Build 3 teams, then think of 30 and 2.", "30 teams: 450. 2 teams: 30. Total 480."],
          ["Draw an area model: 15 by 30 and 15 by 2.", "450 + 30 = 480."],
          "“32 equal teams of 15. Equal groups, find the total: multiply.”", [{"k": "array", "rows": 15, "cols": 32, "split": 30, "showTotal": True}])),
    ([BAR_PW(480, [378, "?"], "players", 102), COLT("-", 480, 378)],
     _sup(["Build 480 with base 10.", "Take away 378: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "102 are left."],
          ["Draw a bar of 480 with 2 parts: 378 and ?.", "Count up on a number line: 378 to 380 to 480. 2 + 100 = 102."],
          "“The ? is a part. Part unknown: subtract.”", [BAR_PW(480, [378, "?"], "players", 102), {"k": "numberline", "from": 370, "to": 490, "step": 10, "open": True, "jumps": [[378, 380, "+2"], [380, 480, "+100"]]}])),
    ([BAR_GR(615, 4, "sweets", "153 r 3"), COLT("÷", 615, 4)],
     _sup(["Build 615 with place value counters: 6 hundreds, 1 ten, 5 ones.", "Share into 4 rows; exchange what is left.", "Each row has 153. 3 ones are left."],
          ["Short division on grid paper: 615 ÷ 4.", "Draw the last bag with 3 candies: it is not full."],
          "“3 candies cannot fill a bag of 4. So 153 bags.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 615}, COLT("÷", 615, 4)])),
])
_add(L, "wedo", [
    ([BAR_GR(735, 6, "pencils", "122 r 3"), COLT("÷", 735, 6)],
     _sup(["Build 735 with place value counters.", "Share into 6 rows, exchanging when you cannot share.", "122 in each row. 3 left over."],
          ["Short division on grid paper: 735 ÷ 6.", "Draw the last box with 3 pencils: not full."],
          "“122 is the full boxes. The 3 is left over.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 735}, COLT("÷", 735, 6)])),
    ([BAR_GR(150, 8, "people", 19), COLT("÷", 150, 8)],
     _sup(["Count out 150 in 8s on the multiplication chart: 18 groups is 144.", "6 people are left. Give them one more table."],
          ["Draw 18 tables of 8 as a bar. Draw the last table with 6 people and 2 empty seats."],
          "“Everyone needs a seat, so we need 19 tables.”", [MCH(8, 18), COLT("÷", 150, 8)])),
    ([{"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": "?", "unit": "bottles", "answer": 18}, COLT("x", 18, 24)],
     _sup(["Make 1 box: 3 cups of 6 counters: 18.", "Now think: 24 boxes of 18.", "18 × 20 = 360, 18 × 4 = 72: 432."],
          ["Draw 1 box as a bar of 3 parts of 6.", "Area model: 18 by 20 and 18 by 4."],
          "“First find 1 box. Then 24 boxes.”", [EQ(3, 6, item="bottles"), {"k": "array", "rows": 18, "cols": 24, "split": 20, "showTotal": True}])),
    ([BAR_EQ(13, 5, "crayons"), COLT("÷", 65, 8)],
     _sup(["Make 13 packs of 5 counters: 65.", "Put them into pots of 8: 8 pots.", "1 crayon is left: it needs a pot too."],
          ["Draw 13 × 5 = 65 as a bar.", "Draw 8 pots of 8 and 1 more pot with 1 crayon."],
          "“First the total, then the pots. The last crayon needs a pot.”", [EQ(13, 5, item="crayons"), EQ(8, 8, 1, item="crayons")])),
])
_add(L, "youdo", [
    ([BAR_EQ(7, 24, "eggs"), COLT("x", 24, 7)],
     _sup(["Build 24 with 2 ten rods and 4 cubes. Make 7 of them.", "Count the tens: 14 tens = 140. The ones: 28. Total 168."],
          ["Area model: 7 by 20 and 7 by 4.", "140 + 28 = 168."],
          "“7 equal boxes. Find the total: multiply.”", [{"k": "array", "rows": 7, "cols": 24, "split": 20, "showTotal": True}])),
    ([BAR_SH(96, 4, "stickers", 24), COLT("÷", 96, 4)],
     _sup(["Build 96: 9 tens, 6 ones.", "Share the tens into 4 rows: 2 each, 1 ten left. Exchange it for 10 ones.", "Share 16 ones: 4 each. Each row: 24."],
          ["Draw a bar of 96 split into 4 equal parts.", "Write 24 in each part."],
          "“Share means give the same to each.”", [{"k": "pvchart", "cols": ["T", "O"], "digits": 96}, BAR_SH(96, 4, "stickers", 24)])),
    ([BAR_GR(47, 5, "apples", "9 r 2"), EQ(9, 5, 2, item="apples")],
     _sup(["Take 47 counters. Make bags of 5.", "Count the full bags: 9. 2 apples are left."],
          ["Draw 47 dots in rows of 5.", "Ring the full rows: 9."],
          "“Full bags only. The 2 do not fill a bag.”", [EQ(9, 5, 2, item="apples")])),
    ([BAR_GR(30, 4, "children", 8), EQ(7, 4, 2, item="children")],
     _sup(["Take 30 counters. Make cars of 4.", "7 cars are full. 2 children are left: they need 1 more car."],
          ["Draw 8 cars. Put 4 dots in 7 cars and 2 dots in the last car."],
          "“Needed: every child must go. So 8 cars.”", [EQ(7, 4, 2, item="children")])),
    ([BAR_EQ(8, 25, "pens"), COLT("-", 200, 64)],
     _sup(["Make 8 groups of 25 with base 10 (2 rods, 5 cubes). 4 groups make 100.", "8 boxes: 200. Take away 64 with base 10: 136."],
          ["Bar of 8 parts of 25: 200.", "Bar of 200 with parts 64 and ?."],
          "“Find all the pens first. Then take away the sold ones.”", [BAR_EQ(8, 25, "pens"), BAR_PW(200, [64, "?"], "pens", 136)])),
    ([BAR_GR(243, 5, "notebooks", 49), COLT("÷", 243, 5)],
     _sup(["Build 243 with place value counters.", "Share into groups of 5 using exchange: 48 groups, 3 left.", "3 notebooks still need a pack: 49."],
          ["Short division on grid paper: 243 ÷ 5 = 48 r 3.", "Draw the last pack with 3 notebooks."],
          "“Every notebook needs a pack. So 49 packs.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 243}, COLT("÷", 243, 5)])),
    ([BAR_SH(60, 4, "cards", 15), COLT("÷", 60, 4)],
     _sup(["Act it out: Amir and 3 friends stand up. Count: 4 people.", "Share 6 ten rods: exchange to share fairly. Each gets 15."],
          ["Draw 4 stick people.", "Bar of 60 in 4 equal parts: 15 each."],
          "“Count the people. Amir is one of them.”", [BAR_SH(60, 4, "cards", 15)])),
    ([BAR_GR(40, 6, "cakes", 7), {"k": "coins", "bills": [1, 1, 1, 1], "price": "QR 4"}],
     _sup(["Make boxes of 6 counters until you have 40: 6 boxes give 36, 7 boxes give 42.", "Pay QR 4 for each of the 7 boxes with play notes: QR 28."],
          ["Draw 7 boxes of 6 cakes.", "Write QR 4 under each box. Count in 4s: 28."],
          "“Find the boxes first. Then find the cost.”", [EQ(6, 6, 4, item="cakes"), {"k": "coins", "bills": [5, 5, 5, 5, 5, 1, 1, 1], "price": "QR 28"}])),
])
_add(L, "exit", [
    ([BAR_GR(259, 8, "people", 33), COLT("÷", 259, 8)],
     _sup(["Count in 8s on the multiplication chart: 32 tables seat 256.", "3 people are left: 1 more table. 8 − 3 = 5 seats are empty."],
          ["Short division: 259 ÷ 8 = 32 r 3.", "Draw the last table: 3 people, 5 empty seats."],
          "“Everyone needs a seat. The last table has 3 people.”", [MCH(8), COLT("÷", 259, 8)])),
    ([BAR_EQ(6, 24, "stickers"), COLT("÷", 144, 3)],
     _sup(["Make 6 packs of 24 with rods and cubes: 144.", "Share 144 into 3 rows: 48 each."],
          ["Bar of 6 parts of 24: 144.", "Bar of 144 in 3 equal parts: 48."],
          "“First the total, then share it.”", [BAR_EQ(6, 24, "stickers"), BAR_SH(144, 3, "stickers", 48)])),
])

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 9.", steps=["Think 6 groups of 9.", "5 nines are 45.", "1 more nine: 54."],
        point="6 × 9 is 6 groups of 9. 5 groups are 45, and 1 more group of 9 makes 54.", ell="Frame: “6 groups of 9 is 54.”",
        tier2="Use 6 × 10 = 60, then take away 6.", watch="Writing 56 or 45. Response: “Count 6 groups of 9.”",
        tools=[MCH(9, 6), {"k": "array", "rows": 6, "cols": 9, "showTotal": True}],
        support=_sup(["Make 6 rows of 9 counters.", "Count 5 rows: 45. Add the last row: 54."], ["Draw a 6 by 9 array. Split it after 5 rows: 45 + 9."],
                     "“6 nines. 5 nines and 1 more nine.”", [{"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find the missing number.", steps=["Work out 47 + 38 = 85.", "50 + ? = 85.", "Write 35."],
        point="The equals sign means both sides are the same amount. 47 + 38 = 85, so 50 + 35 = 85.", ell="Frame: “Both sides make 85.”",
        tier2="Move 3 from 38 to 47: 50 + 35.", watch="Writing 85. Response: “50 + 85 is not 85. Both sides must match.”",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}],
        support=_sup(["Build 47 and 38 with base 10.", "Move 3 ones from 38 to 47: 50 and 35.", "The total did not change."],
                     ["Draw 2 bars of 85: one with 47 and 38, one with 50 and ?."],
                     "“Both sides are the same amount.”", [{"k": "numberline", "from": 0, "to": 90, "step": 10, "open": True, "jumps": [[0, 47, "47"], [47, 85, "38"]]}])),
    _gd(intro="In this box we round 3,482 to the nearest 100.", steps=["Name the hundreds: 3,400 and 3,500.", "Halfway: 3,450.", "3,482 is after halfway: 3,500."],
        point="3,482 is between 3,400 and 3,500. It is past halfway, so it is closer to 3,500.", ell="Frame: “3,482 is closer to 3,500.”",
        tier2="Look at the tens digit: 8, 5 or more.", watch="Writing 3,400 or 3,480. Response: “Which hundred is closer?”",
        tools=[{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "marks": [3450, 3482]}],
        support=_sup(["Tape floor line 3,400 to 3,500. Stand on 3,482.", "Step to the closer end: 3,500."], ["Number line 3,400 to 3,500. Mark halfway, 3,450."],
                     "“After halfway, it rounds to the next hundred.”", [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "marks": [3450, 3482]}])),
    _gd(intro="In this box we multiply 46 × 3.", steps=["Tens: 40 × 3 = 120.", "Ones: 6 × 3 = 18.", "120 + 18 = 138."],
        point="46 is 4 tens and 6 ones. 3 groups of 4 tens is 12 tens, and 3 groups of 6 ones is 18 ones: 138.", ell="Frame: “3 groups of 46 is 138.”",
        tier2="Base 10: make 46 three times.", watch="Writing 128 (no regrouping). Response: “18 ones: regroup 10 ones as 1 ten.”",
        tools=[COLT("x", 46, 3), {"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}],
        support=_sup(["Build 46 three times with base 10.", "Count the tens: 12 tens = 120. The ones: 18.", "120 + 18 = 138."],
                     ["Area model: 3 by 40 and 3 by 6.", "120 + 18 = 138."],
                     "“Multiply the tens, then the ones, then add.”", [{"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}, {"k": "barbuilder", "story": "47 + 38 = 50 + □", "target": {"mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}}, {"k": "column", "op": "+", "a": "47", "b": "38"}],
        [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "marks": [3450, 3482]}, {"k": "pvchart", "digits": 3450}],
        [{"k": "column", "op": "x", "a": 46, "b": 3}, {"k": "areamodel", "a": 46, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "candies", "answer": 24}, {"k": "barbuilder", "story": "4 bags. 6 candies in each bag. How many candies? Circle × or ÷. × ÷", "target": {"mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "candies", "answer": 24}}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 24, "item": "sweets"}],
        [{"k": "column", "op": "÷", "a": 84, "b": 4}, {"k": "barbuilder", "story": "84 ÷ 4 =", "target": {"mode": "share", "total": 84, "groups": 4, "each": "?", "unit": "", "answer": 21}}, {"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": "ends", "marks": [84]}],
        [{"k": "column", "op": "÷", "a": 26, "b": 4}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 26, "remainder": 2}, {"k": "areamodel", "mode": "divide", "area": 26, "b": 4, "a": "?", "answer": 6}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 32, "each": 15, "total": "?", "unit": "players", "answer": 480}, {"k": "barbuilder", "story": "A sports team has 15 players. There are 32 teams. How many players are there altogether?", "target": {"mode": "equal", "groups": 32, "each": 15, "total": "?", "unit": "players", "answer": 480}}, {"k": "column", "op": "x", "a": 15, "b": 32}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 480, "parts": [378, "?"], "unit": "players", "answer": 102}, {"k": "barbuilder", "story": "480 players. 378 players scored a point. How many players scored 0 points?", "target": {"mode": "partwhole", "whole": 480, "parts": [378, "?"], "unit": "players", "answer": 102}}, {"k": "column", "op": "-", "a": 480, "b": 378}],
        [{"k": "barmodel", "mode": "group", "total": 615, "each": 4, "groups": "?", "unit": "candies", "answer": "153 r 3"}, {"k": "barbuilder", "story": "Rashid puts 4 candies in each party bag. Rashid has 615 candies. How many bags can Rashid fill?", "target": {"mode": "group", "total": 615, "each": 4, "groups": "?", "unit": "candies", "answer": "153 r 3"}}, {"k": "column", "op": "÷", "a": 615, "b": 4}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "group", "total": 735, "each": 6, "groups": "?", "unit": "pencils", "answer": "122 r 3"}, {"k": "barbuilder", "story": "Pencils are packed in boxes of 6. There are 735 pencils. How many full boxes? How many pencils are left over?", "target": {"mode": "group", "total": 735, "each": 6, "groups": "?", "unit": "pencils", "answer": "122 r 3"}}, {"k": "column", "op": "÷", "a": 735, "b": 6}],
        [{"k": "barmodel", "mode": "group", "total": 150, "each": 8, "groups": "?", "unit": "people", "answer": 19}, {"k": "barbuilder", "story": "150 people come to a party. Each table seats 8 people. How many tables are needed?", "target": {"mode": "group", "total": 150, "each": 8, "groups": "?", "unit": "people", "answer": 19}}, {"k": "column", "op": "÷", "a": 150, "b": 8}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": "?", "unit": "bottles", "answer": 18}, {"k": "barbuilder", "story": "A pack has 6 bottles. A box holds 3 packs. A shop orders 24 boxes. How many bottles?", "target": {"mode": "equal", "groups": 3, "each": 6, "total": "?", "unit": "bottles", "answer": 18}}, {"k": "column", "op": "x", "a": 18, "b": 24}],
        [{"k": "barmodel", "mode": "equal", "groups": 13, "each": 5, "total": "?", "unit": "crayons", "answer": 65}, {"k": "barbuilder", "story": "Mrs Rose buys 13 packs of 5 crayons. Mrs Rose puts 8 crayons in each pot. How many pots does Mrs Rose need?", "target": {"mode": "equal", "groups": 13, "each": 5, "total": "?", "unit": "crayons", "answer": 65}}, {"k": "column", "op": "÷", "a": 65, "b": 8}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 24, "total": "?", "unit": "eggs", "answer": 168}, {"k": "barbuilder", "story": "7 boxes of 24 eggs. How many eggs?", "target": {"mode": "equal", "groups": 7, "each": 24, "total": "?", "unit": "eggs", "answer": 168}}, {"k": "column", "op": "x", "a": 24, "b": 7}],
        [{"k": "barmodel", "mode": "share", "total": 96, "groups": 4, "each": "?", "unit": "stickers", "answer": 24}, {"k": "barbuilder", "story": "4 children share 96 stickers. How many each?", "target": {"mode": "share", "total": 96, "groups": 4, "each": "?", "unit": "stickers", "answer": 24}}, {"k": "column", "op": "÷", "a": 96, "b": 4}],
        [{"k": "barmodel", "mode": "group", "total": 47, "each": 5, "groups": "?", "unit": "apples", "answer": "9 r 2"}, {"k": "barbuilder", "story": "47 apples. A bag holds 5. How many full bags?", "target": {"mode": "group", "total": 47, "each": 5, "groups": "?", "unit": "apples", "answer": "9 r 2"}}, {"k": "equalgroups", "groups": 9, "each": 5, "total": 47, "remainder": 2, "item": "apples"}],
        [{"k": "barmodel", "mode": "group", "total": 30, "each": 4, "groups": "?", "unit": "children", "answer": 8}, {"k": "barbuilder", "story": "30 children. A car takes 4. How many cars are needed?", "target": {"mode": "group", "total": 30, "each": 4, "groups": "?", "unit": "children", "answer": 8}}, {"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2, "item": "children"}],
        [{"k": "barmodel", "mode": "equal", "groups": 8, "each": 25, "total": "?", "unit": "pens", "answer": 200}, {"k": "barbuilder", "story": "8 boxes of 25 pens. 64 are sold. How many are left?", "target": {"mode": "equal", "groups": 8, "each": 25, "total": "?", "unit": "pens", "answer": 200}}, {"k": "column", "op": "-", "a": 200, "b": 64}],
        [{"k": "barmodel", "mode": "group", "total": 243, "each": 5, "groups": "?", "unit": "notebooks", "answer": 49}, {"k": "barbuilder", "story": "The school needs 243 notebooks. A pack has 5 notebooks. How many packs are needed?", "target": {"mode": "group", "total": 243, "each": 5, "groups": "?", "unit": "notebooks", "answer": 49}}, {"k": "column", "op": "÷", "a": 243, "b": 5}],
        [{"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?", "unit": "cards", "answer": 15}, {"k": "barbuilder", "story": "Amir and 3 friends share 60 cards. Amir is wrong. Why?", "target": {"mode": "share", "total": 60, "groups": 4, "each": "?", "unit": "cards", "answer": 15}}, {"k": "column", "op": "÷", "a": 60, "b": 4}],
        [{"k": "barmodel", "mode": "group", "total": 40, "each": 6, "groups": "?", "unit": "cakes", "answer": 7}, {"k": "barbuilder", "story": "A box of 6 cakes costs QR 4. Sara needs 40 cakes. How much does Sara pay?", "target": {"mode": "group", "total": 40, "each": 6, "groups": "?", "unit": "cakes", "answer": 7}}, {"k": "equalgroups", "groups": 6, "each": 6, "total": 40, "remainder": 4, "item": "cakes"}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "group", "total": 259, "each": 8, "groups": "?", "unit": "people", "answer": 33}, {"k": "barbuilder", "story": "259 people. Each table seats 8 people. How many tables are needed? How many empty seats are on the last table?", "target": {"mode": "group", "total": 259, "each": 8, "groups": "?", "unit": "people", "answer": 33}}, {"k": "column", "op": "÷", "a": 259, "b": 8}],
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 24, "total": "?", "unit": "stickers", "answer": 144}, {"k": "barbuilder", "story": "6 packs of 24 stickers are shared between 3 people. How many stickers does each person get?", "target": {"mode": "equal", "groups": 6, "each": 24, "total": "?", "unit": "stickers", "answer": 144}}, {"k": "column", "op": "÷", "a": 144, "b": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}),
        ([{"k": "base10", "a": 47, "b": 38, "op": "+"}, {"k": "pvchart", "digits": "47"}], {"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}),
        ({"k": "numberline", "from": 3400, "to": 3500, "step": 10, "marks": [3450, 3482]}, {"k": "numberline", "from": 3400, "to": 3500, "step": 10, "marks": [3450, 3482]}),
        ({"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}, [{"k": "areamodel", "a": 46, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}]),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": 24, "item": "sweets"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "candies", "answer": 24}),
        ({"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "unit": "", "answer": 21}, {"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "unit": "", "answer": 21}),
        ([{"k": "sharemat", "total": 26, "groups": 4, "mode": "share", "answer": 6}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 26, "remainder": 2}], {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 15, "cols": 32, "split": 30, "showTotal": True}, [{"k": "areamodel", "a": 15, "b": 32, "split": "place"}, {"k": "array", "rows": 15, "cols": 32, "split": 30, "showTotal": True}]),
        ([{"k": "base10", "a": 480, "b": 378, "op": "-"}, {"k": "pvchart", "digits": "480"}], {"k": "numberline", "from": 370, "to": 490, "step": 10, "open": True, "jumps": [[378, 380, "+2"], [380, 480, "+100"]]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 615}, {"k": "column", "op": "÷", "a": 615, "b": 4}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 735}, {"k": "column", "op": "÷", "a": 735, "b": 6}),
        ({"k": "multchart", "col": 8, "hit": [18, 8]}, {"k": "barmodel", "mode": "group", "total": 150, "each": 8, "groups": "?", "unit": "people", "answer": 19}),
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": 18, "item": "bottles"}, [{"k": "areamodel", "a": 18, "b": 24, "split": "place"}, {"k": "array", "rows": 18, "cols": 24, "split": 20, "showTotal": True}]),
        ({"k": "pvchart", "digits": "65"}, {"k": "barmodel", "mode": "equal", "groups": 13, "each": 5, "total": "?", "unit": "crayons", "answer": 65}),
    ],
    "youdo": [
        ({"k": "array", "rows": 7, "cols": 24, "split": 20, "showTotal": True}, [{"k": "areamodel", "a": 24, "b": 7, "split": "place"}, {"k": "array", "rows": 7, "cols": 24, "split": 20, "showTotal": True}]),
        ({"k": "barmodel", "mode": "share", "total": 96, "groups": 4, "each": "?", "unit": "stickers", "answer": 24}, {"k": "barmodel", "mode": "share", "total": 96, "groups": 4, "each": "?", "unit": "stickers", "answer": 24}),
        ({"k": "equalgroups", "groups": 9, "each": 5, "total": 47, "remainder": 2, "item": "apples"}, {"k": "barmodel", "mode": "group", "total": 47, "each": 5, "groups": "?", "unit": "apples", "answer": "9 r 2"}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2, "item": "children"}, {"k": "barmodel", "mode": "group", "total": 30, "each": 4, "groups": "?", "unit": "children", "answer": 8}),
        ([{"k": "base10", "a": 200, "b": 64, "op": "-"}, {"k": "pvchart", "digits": "200"}], {"k": "barmodel", "mode": "equal", "groups": 8, "each": 25, "total": "?", "unit": "pens", "answer": 200}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 243}, {"k": "column", "op": "÷", "a": 243, "b": 5}),
        ({"k": "pvchart", "digits": "60"}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?", "unit": "cards", "answer": 15}),
        ({"k": "coins", "bills": [5, 5, 5, 5, 5, 1, 1, 1], "price": "QR 28"}, {"k": "equalgroups", "groups": 6, "each": 6, "total": 40, "remainder": 4, "item": "cakes"}),
    ],
    "exit": [
        ({"k": "multchart", "col": 8}, {"k": "column", "op": "÷", "a": 259, "b": 8}),
        ({"k": "pvchart", "digits": "144"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 24, "total": "?", "unit": "stickers", "answer": 144}),
    ],
})
# ---- end best tools ----
