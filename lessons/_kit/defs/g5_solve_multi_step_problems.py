"""G5 · Solve multi-step problems.
Sources: WRM Y6 Autumn Block 2 (Four operations) Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a numbered step planner
(one box per step, then the answer), a tile picture and a bar model. Money is in dollars (the school uses $)."""
from svg import _svg
from lessons import BOX, SBOX, choices, _gd
from defs._g5_expressions import planner
from defs._g5_algebra import vstack

_F = 'font-family="Andika, sans-serif"'


def tiles(n=3, w=96, h=48, label=True):
    """a strip of rectangular tiles laid end to end, 5 cm wide."""
    body = ""
    x0, y0 = 46, 8
    for i in range(n):
        body += f'<rect x="{x0 + i*w}" y="{y0}" width="{w}" height="{h}" fill="#f6b98a" stroke="#8a4b1c" stroke-width="2"/>'
    body += f'<text x="{x0 + w/2}" y="{y0 + h/2 + 7}" {_F} font-size="17" text-anchor="middle">40 cm²</text>'
    body += f'<text x="{x0 - 8}" y="{y0 + h/2 + 7}" {_F} font-size="17" text-anchor="end">5 cm</text>'
    if label:
        body += (f'<path d="M{x0} {y0+h+8} L{x0} {y0+h+14} L{x0+w} {y0+h+14} L{x0+w} {y0+h+8}" fill="none" stroke="#1f4e8c" stroke-width="2"/>'
                 f'<text x="{x0 + w/2}" y="{y0+h+36}" {_F} font-size="18" fill="#1f4e8c" text-anchor="middle">? cm</text>')
    return _svg(x0 + n * w + 6, y0 + h + 42, body)


def P(n, unit="", first=None):
    """step planner with n blank steps (first = text for step 1)."""
    st = [None] * n
    if first:
        st[0] = first
    return planner(st, unit=unit)


L = dict(
    id="G5_Solve_multi_step_problems", warm_h=30, check_h=48,
    tools=["multchart", "numberline", "grid", "counters"],
    grade="Grade 5",
    title="Solve multi-step problems",
    ican="I can plan the steps to solve a word problem, and check that I answered the question.",
    ccss="4.OA.A.3",
    wrm="WRM Year 6 · Autumn Block 2 · Step 14",
    warm_domains=["Number", "Add", "Times", "Fractions"],
    warm=[
        dict(low=dict(q=f'Round to the nearest 100.<p class="big">3,482 → {BOX}</p>', a="3,500", slide="Round 3,482 to the nearest 100."),
             high=dict(q=f'Round to the nearest 10,000.<p class="big">248,615 → {BOX}</p>', a="250,000", slide="Round 248,615 to the nearest 10,000.")),
        dict(low=dict(q=f'<p class="big">356 + 245 = {BOX}</p>', a="601", slide="356 + 245 = ___"),
             high=dict(q=f'<p class="big">7,003 − 2,648 = {BOX}</p>', a="4,355", slide="7,003 − 2,648 = ___")),
        dict(low=dict(q=f'<p class="big">7 × 8 = {BOX}</p>', a="56", slide="7 × 8 = ___"),
             high=dict(q=f'<p class="big">36 × 4 = {BOX}</p>', a="144", slide="36 × 4 = ___")),
        dict(low=dict(q=f'<p class="big">½ of 30 = {BOX}</p>', a="15", slide="½ of 30 = ___"),
             high=dict(q=f'<p class="big">¾ of 40 = {BOX}</p>', a="30", slide="¾ of 40 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">55 × 6 = {SBOX}</p>', a="330", slide="55 × 6 = ___"),
        dict(q=f'Each box holds 6 eggs. How many eggs in 4 boxes? Which operation?{choices(["+", "−", "×", "÷"])}', a="× (4 × 6 = 24)",
             slide="Each box holds 6 eggs. How many eggs in 4 boxes? + − × or ÷?"),
        dict(q=f'<p class="big">4 m = {SBOX} cm</p>', a="400", slide="4 m = ___ cm"),
    ],
    intro=dict(
        vocab=[("step", "one part of the working"), ("altogether", "add, the total"), ("left / spare", "take away what is used")],
        svg=planner(["12 × 16 = 192", "192 − 9 = 183"], answer="183", unit="sweets"),
        rule="Read it twice. Ask: what can I work out first? Do one step at a time, and use each answer in the next step. Then check: did I answer the question?",
        stem="First I can work out ___. Then I can use that to find ___.",
    ),
    ido=[
        dict(prompt="A box of apples is 25 kg. A box of oranges is 24 kg. A shop orders 300 kg of apples and 600 kg of oranges. How many boxes altogether?",
             svg=P(3, "boxes"), work="", a="300 ÷ 25 = 12 · 600 ÷ 24 = 25 · 12 + 25 = 37 boxes",
             notes="Read it twice. Underline: 25 kg, 24 kg, 300 kg, 600 kg, 'how many boxes altogether'. ASK: 'What can we work out first?' (boxes of apples). Step 1: 300 ÷ 25 = 12 (25 × 4 = 100, so 25 × 12 = 300). Step 2: 600 ÷ 24 = 25. Step 3: altogether = add: 12 + 25 = 37 boxes."),
        dict(prompt="A coach has 55 seats. A minibus has 17 seats. A school books 6 coaches and 8 minibuses. 431 people go. How many spare seats?",
             svg=P(4, "seats"), work="", a="55 × 6 = 330 · 17 × 8 = 136 · 330 + 136 = 466 · 466 − 431 = 35 spare seats",
             notes="SAY: 'What can we work out first?' Coach seats: 55 × 6 = 330. Minibus seats: 17 × 8 = 136. All seats: 330 + 136 = 466. ASK: 'Is 466 the answer?' (No: the question asks for SPARE seats.) 466 − 431 = 35. SAY: 'Have we answered the question that was asked?'"),
    ],
    wedo=[
        dict(prompt="A tile is 40 cm². It is 5 cm wide. How long is a strip of 15 tiles?",
             svg=vstack(tiles(), P(2, "cm"), gap=14), work="", a="40 ÷ 5 = 8 cm long · 8 × 15 = 120 cm",
             notes="ASK: 'What do we need to know first?' (the length of one tile). Area = length × width, so 40 ÷ 5 = 8 cm. Partners: 'First I can work out the length of one tile. Then I can use that to find the strip.' 8 × 15 = 120 cm."),
        dict(prompt="Ron saves $3 every week. Mo saves $4 every week. How much do they save altogether in 13 weeks?",
             svg=P(2, "dollars"), work="", a="3 + 4 = $7 a week · 7 × 13 = $91",
             notes="Partner A finds what they save together each week (3 + 4 = 7). Partner B uses it: 7 × 13 = 91. Another way: 3 × 13 + 4 × 13 = 39 + 52 = 91. Same answer."),
        dict(prompt="There are 12 sweets in a bag. Friends have 16 bags. They eat 9 bags. How many sweets are left?",
             svg=P(2, "sweets"), work="", a="16 − 9 = 7 bags · 7 × 12 = 84 sweets",
             notes="Watch the word: 9 BAGS, not 9 sweets. ASK: 'How many bags are left?' (7). Then 7 × 12 = 84. Or 16 × 12 = 192, 9 × 12 = 108, 192 − 108 = 84."),
        dict(prompt="Pens cost $3. Pencils cost $1. Jack buys 7 pens and 6 pencils. He has $20. Does he have enough money?",
             svg=P(3), work=choices(["Yes", "No"]), a="7 × 3 = 21 · 6 × 1 = 6 · 21 + 6 = $27. No, $27 is more than $20.",
             notes="ASK: 'What can we work out first?' The pens: 7 × 3 = 21. The pencils: 6. Total: 27. Compare with 20. SAY: 'Price each item first, then add, then compare.'"),
    ],
    youdo=[
        dict(stars=1, prompt="There are 8 pencils in a pack. Ms Lee buys 5 packs. She gives out 26 pencils. How many are left?",
             svg=P(2, "pencils", "5 × 8 ="), work="", a="5 × 8 = 40 · 40 − 26 = 14 pencils"),
        dict(stars=1, prompt="A cinema has 9 rows of 12 seats. 85 people come. How many seats are empty?",
             svg=P(2, "seats"), work="", a="9 × 12 = 108 · 108 − 85 = 23 seats"),
        dict(stars=1, prompt="Apples cost $2 each. Bananas cost $1 each. Sam buys 6 apples and 5 bananas. How much does he pay?",
             svg=P(3, "dollars"), work="", a="6 × 2 = 12 · 5 × 1 = 5 · 12 + 5 = $17"),
        dict(stars=2, prompt="Nijah plays marbles with 8 friends. They have 3 bags of 123 marbles. They share them equally. How many each?",
             svg=P(3, "marbles"), work="", a="3 × 123 = 369 · 1 + 8 = 9 people · 369 ÷ 9 = 41 marbles"),
        dict(stars=2, prompt="A car travels 13 miles in 15 minutes. How far does it go in 3 hours at the same speed?",
             svg=P(2, "miles"), work="", a="13 × 4 = 52 miles in 1 hour · 52 × 3 = 156 miles"),
        dict(stars=2, prompt="Ron saves $3 a week and Mo saves $4 a week. A games console costs $343. How many weeks until they have enough?",
             svg=P(2, "weeks"), work="", a="3 + 4 = $7 a week · 343 ÷ 7 = 49 weeks"),
        dict(stars=3, prompt="Sticker book A: 6 pages of 5 columns and 12 rows. Book B: 8 pages of 9 columns and 16 rows. How many more stickers does B hold?",
             svg=P(3, "stickers"), work="", a="5 × 12 × 6 = 360 · 9 × 16 × 8 = 1,152 · 1,152 − 360 = 792 more"),
        dict(stars=3, prompt="268 children need a bottle of water each. A pack of 6 costs $4. A pack of 9 costs $5. Which packs are cheaper? By how much?",
             svg=P(3, "dollars"), work="",
             a="Packs of 6: 268 ÷ 6 = 44 r 4, so 45 packs × $4 = $180. Packs of 9: 268 ÷ 9 = 29 r 7, so 30 packs × $5 = $150. Packs of 9 are $30 cheaper."),
    ],
    exit=[
        dict(wide=True, prompt="There are 12 sweets in a bag. There are 16 bags. They eat 9 sweets. How many sweets are left?",
             svg=P(2, "sweets"), work="", a="12 × 16 = 192 · 192 − 9 = 183 sweets"),
        dict(wide=True, prompt="A school has 561 textbooks. 45 are given out. The rest go in boxes of 24. How many FULL boxes?",
             svg=P(2, "boxes"), work="", a="561 − 45 = 516 · 516 ÷ 24 = 21 r 12, so 21 full boxes"),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 14 · Solve multi-step problems"
L["guide_url"] = "https://drive.google.com/file/d/1ngXnA9bn5mgAcijghQoZQXh3PC3BvsFD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multi-step problem is solved one step at a time: ask “What can I work out first?”, do that calculation, use the answer in the next step, then check it answers the question.</p>
<div class="dnm"><b>Do not miss:</b> break the problem into ordered steps; each step's answer feeds the next. Stop only when you have answered the question that was asked.</div>
<h4>Key model</h4><p>The step planner: a numbered box for each step, arrows to the next step, then a red Answer box with the unit.</p>
<h4>Avoid</h4><p>Rushing to one calculation; stopping at a middle step (466 seats, not 35 spare); mixing units (m and cm).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, times, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× and ÷ methods: 55 × 6 = 330.</li><li>Choose the operation: “each box holds 6”, 4 boxes, so ×.</li><li>Convert units: 4 m = 400 cm.</li></ul>
<div class="dnm"><b>Gate:</b> if × and ÷ methods are not secure, the calculating will swamp the planning. Run the TA pre-teach (846 ÷ 2 with place value counters), or allow a calculator so the focus stays on choosing the operation.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>step</b> = one part of the working</li><li><b>altogether</b> = add, the total</li><li><b>left / spare</b> = take away what is used</li></ul>
<h4>Teacher words</h4><ul><li>“What can you work out first?”</li><li>“What calculation is needed for this step?”</li><li>“Now use that answer. What is the next step?”</li><li>“Have we answered the question that was asked?”</li></ul>
<h4>Routine</h4><p>Read it twice, underline the facts and the question, plan the steps, solve each step, check the answer fits the question.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read twice; underline what is known and the final question.</li><li>Ask “What can I work out first?” and plan the steps.</li><li>Choose the operation for step 1 and calculate it.</li><li>Use that answer in step 2 (and 3).</li><li>Convert units if they differ before combining.</li><li>Combine, then check the answer matches the question.</li></ol>
<h4>Watch for</h4><ul><li><b>Stopping at 466:</b> “Re-read: what does the question ask for?”</li><li><b>Working is one jumble:</b> one box per step on the planner.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A plans step 1, partner B does it; swap for step 2. Stem: “First I can work out ___. Then I can use that to find ___.”</p>
<h4>Watch for</h4><ul><li><b>Wrong operation from the words:</b> “each”, “every” → ×; “shared”, “how many groups” → ÷.</li><li><b>“Eat 9 bags” read as “eat 9”:</b> the unit changes the calculation.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is the first step × or ÷?” Then ask why. Or give step 1 so the student only continues.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Step 1 is started for them on ★1. A calculator may be used for the ★★★ problems: the planning is the learning.</p>
<h4>Skip if overloaded</h4><p>Protect: the “What first?” plan, one step at a time, and check the question. Reduce or skip: the sticker books and water packs until two-step problems are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>12 × 16 = 192, 192 − 9 = 183 sweets. Shows: plans × then − in order.</li><li>561 − 45 = 516, 516 ÷ 24 = 21 r 12, so 21 full boxes. Shows: multi-step with a remainder rounded down.</li></ul>
<h4>Show call</h4><p>The coach and minibus problem: “What did you work out first, second, last?” (55 × 6 and 17 × 8, add to 466, then − 431 = 35 spare.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I can work out ___. Then I can use that to find ___.” · “My answer is ___, which answers ‘how many ___?’”</p><h4>Support</h4><p>Every problem has a step planner: one box per step, then the answer with its unit.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a number line for rounding and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="Multiply a 2-digit number by a 1-digit number.", say="“55 × 6: 50 × 6 and 5 × 6.”", tier2="Partition: 300 + 30.", stuck="If slow, give a calculator today so the focus is on planning."),
    _gd(point="Match the words to the operation: “each box holds” → ×.", say="“4 boxes, 6 in each. Add, take away, times or share?”", ell="Act it out with 4 cups and counters.", watch="Choosing + (6 + 4)."),
    _gd(point="Convert units before combining: 1 m = 100 cm.", say="“4 m is how many cm?”", watch="Writing 40.", stuck="Show a metre stick: 100 cm. 4 of them."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Solve a multi-step problem one step at a time, using each answer in the next step.",
                       ell="Pre-teach 3 words only: step, altogether, left / spare. Underline the facts and the question before explaining.",
                       student="“First I can work out ___. Then I can use that to find ___.” Rehearse the plan (not the answer): choral, partner, on your own.",
                       tier2="Model before procedure: the step planner, one numbered box per step. Do not solve the whole problem in one go.")
for p, g in zip(L["ido"], [
    _gd(point="Two ÷ steps, then +: boxes of apples, boxes of oranges, then altogether.", say="“What can we work out first?”", student="“First I can work out the boxes of apples: 300 ÷ 25 = 12.”",
        ell="Underline each fact in a different colour: apples, oranges, the question.", tier2="Use 25 × 4 = 100 to get 300 ÷ 25 = 12.", watch="Adding 300 + 600 first and dividing by 49."),
    _gd(point="× × + − in order, then check the question.", say="“Is 466 the answer? What does the question ask?”", student="“My answer is 35, which answers ‘how many spare seats?’”",
        watch="Stopping at 466 (all seats).", reveals="Keeps track of the final question across 4 steps."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Find a hidden fact first: the length of one tile (40 ÷ 5 = 8).", say="“What do we need to know first?”", student="“First I can work out the length of one tile. Then I can find the strip.”",
        tier2="Point to the ? cm on the tile picture.", watch="15 × 40 (multiplying the area)."),
    _gd(point="Combine the weekly savings, then multiply.", student="“Together they save $7 a week. 7 × 13 = 91.”", ell="“altogether” = add.", reveals="Either order works: (3 + 4) × 13 or 3 × 13 + 4 × 13."),
    _gd(point="Read the unit: 9 BAGS are eaten, not 9 sweets.", say="“9 sweets or 9 bags?”", watch="192 − 9 = 183 (that is a different question).", stuck="Bags left first: 16 − 9 = 7."),
    _gd(point="Price each item, total, then compare.", say="“How much are the pens? The pencils? Together?”", student="“Jack does not have enough because $27 is more than $20.”", watch="Adding 3 + 1 and multiplying by 13."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ × then −. Step 1 is started.", tier2="Draw 5 packs of 8 if needed.", watch="40 + 26."),
    _gd(point="★ × then −: all seats, then empty seats.", watch="Stopping at 108 (all seats)."),
    _gd(point="★ × × then +: price each fruit, then the total.", watch="6 + 5 = 11 (adding the items, not the prices)."),
    _gd(point="★★ × then ÷, and count the people: Nijah + 8 friends = 9.", watch="369 ÷ 8 (forgetting Nijah).", reveals="Reads the words carefully, not only the numbers."),
    _gd(point="★★ Convert time: 15 minutes × 4 = 1 hour.", say="“How many 15 minutes in 1 hour?”", watch="13 × 3 = 39 (using 3 as minutes).", stuck="Step 1: miles in 1 hour. Step 2: × 3."),
    _gd(point="★★ + then ÷: savings per week, then weeks.", watch="343 ÷ 3 or 343 ÷ 4."),
    _gd(point="★★★ Stickers per book (× ×) for both, then compare (−).", watch="Comparing pages only.", tier2="Calculator allowed. Skip if overloaded."),
    _gd(point="★★★ Interpret remainders: 44 r 4 means 45 packs (every child needs a bottle).", watch="Using 44 packs (4 children with no water).", reveals="Multi-step with rounding up, then comparing costs.", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="× then −: 192 − 9 = 183.", reveals="Plans × then − in order. Students who write 84 have read “9 bags”: check the unit."),
    _gd(point="− then ÷, round the remainder down: 21 full boxes.", reveals="Multi-step with a remainder. Students who write 22 rounded up: “Is the 22nd box full?”"),
]): p["guide"] = g
