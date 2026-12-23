"""G5 · Solve multi-step problems.
Sources: WRM Y6 Autumn Block 2 (Four operations) Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a numbered step planner
(one box per step, then the answer), a tile picture and a bar model. Money is Qatari: riyals (QR), written "QR 20" (Tim, 24 Nov)."""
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


def vplanner(steps, unit="", fs=24, bw=230):
    """The step planner drawn tall and narrow, for a tall multi-step cell (grid paper on the right): one numbered
    box per step, arrows down from each step to the next, then a red Answer box under the last step with the unit
    beside it. steps: None (blank box) or text."""
    rh, bh = fs * 2.9, fs * 2.3
    r = fs * 0.62
    x0 = 4 + 2 * r + 10
    body, y = "", 4
    for k, st in enumerate(steps):
        cy = y + bh / 2
        body += (f'<circle cx="{4 + r}" cy="{cy}" r="{r}" fill="#e07b00"/>'
                 f'<text x="{4 + r}" y="{cy + r*0.42}" {_F} font-size="{r*1.2:.0f}" font-weight="700" fill="#fff" text-anchor="middle">{k+1}</text>'
                 f'<rect x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="#fff" stroke="#222" stroke-width="2"/>')
        if st is not None:
            body += f'<text x="{x0 + 14}" y="{cy + fs*0.36}" {_F} font-size="{fs}" fill="#222">{st}</text>'
        if k < len(steps) - 1:
            ax = x0 + bw / 2
            body += (f'<line x1="{ax}" y1="{y+bh+2}" x2="{ax}" y2="{y+rh-6}" stroke="#e07b00" stroke-width="2.4"/>'
                     f'<polygon points="{ax-6},{y+rh-10} {ax},{y+rh-2} {ax+6},{y+rh-10}" fill="#e07b00"/>')
            y += rh
    gap = fs * 1.5                         # red arrow down to the Answer box
    ax = x0 + bw / 2
    y2 = y + bh + gap
    body += (f'<line x1="{ax}" y1="{y+bh+2}" x2="{ax}" y2="{y2-6}" stroke="#d62828" stroke-width="3"/>'
             f'<polygon points="{ax-7},{y2-12} {ax},{y2-2} {ax+7},{y2-12}" fill="#d62828"/>'
             f'<text x="{ax + 14}" y="{y + bh + gap*0.72}" {_F} font-size="{fs*0.8:.0f}" font-weight="700" fill="#d62828">Answer</text>')
    aw = bw * 0.6
    body += f'<rect x="{x0}" y="{y2}" width="{aw}" height="{bh}" rx="6" fill="#fff" stroke="#d62828" stroke-width="2.6"/>'
    if unit:
        body += f'<text x="{x0 + aw + 10}" y="{y2 + bh/2 + fs*0.36}" {_F} font-size="{fs*0.85:.0f}" fill="#222">{unit}</text>'
    svg_ = _svg(round(x0 + bw + 4), round(y2 + bh + 4), body)
    return svg_.replace('<svg ', '<svg data-write="1" ', 1)


def gplanner(steps, unit="", fs=24, bw=150):
    """The step planner as a 2-column grid, so it stays big in the left part of a multi-step cell (grid paper on
    the right): numbered step boxes in reading order (1 2 / 3 4), then the red Answer box (with the unit under it)
    in the next free place. steps: None (blank box to write in) or text."""
    bh, r = fs * 2.3, fs * 0.62
    cw = 2 * r + 8 + bw                    # one column: badge + box
    gx, gy = fs * 1.2, fs * 1.6            # gaps between columns / rows (room for the Answer label)
    body, blank = "", False
    def pos(k):
        return 4 + (k % 2) * (cw + gx), 4 + fs * 0.9 + (k // 2) * (bh + gy)
    for k, st in enumerate(steps):
        x, y = pos(k)
        cy = y + bh / 2
        body += (f'<circle cx="{x + r}" cy="{cy}" r="{r}" fill="#e07b00"/>'
                 f'<text x="{x + r}" y="{cy + r*0.42}" {_F} font-size="{r*1.2:.0f}" font-weight="700" fill="#fff" text-anchor="middle">{k+1}</text>'
                 f'<rect x="{x + 2*r + 8}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="#fff" stroke="#222" stroke-width="2"/>')
        if st is None:
            blank = True
        else:
            body += f'<text x="{x + 2*r + 18}" y="{cy + fs*0.36}" {_F} font-size="{fs}" fill="#222">{st}</text>'
    x, y = pos(len(steps))
    ax = x + 2 * r + 8
    body += (f'<text x="{ax}" y="{y - fs*0.3}" {_F} font-size="{fs*0.8:.0f}" font-weight="700" fill="#d62828">Answer</text>'
             f'<rect x="{ax}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="#fff" stroke="#d62828" stroke-width="2.6"/>')
    H = y + bh + 4
    if unit:
        body += f'<text x="{ax + bw/2}" y="{y + bh + fs*0.95}" {_F} font-size="{fs*0.85:.0f}" fill="#222" text-anchor="middle">{unit}</text>'
        H = y + bh + fs * 1.2
    svg_ = _svg(round(4 + 2 * cw + gx + 4), round(H), body)
    return svg_.replace('<svg ', '<svg data-write="1" ', 1)


def P(n, unit="", first=None, grid=False):
    """step planner with n blank steps (first = text for step 1). grid=True: the 2-column planner, for the short
    I Do and We Do cells; otherwise the tall one."""
    st = [None] * n
    if first:
        st[0] = first
    return (gplanner if grid else vplanner)(st, unit=unit)


import svg


def ANS(unit="", money=False):
    """the answer line under a word problem: the working goes on the grid paper beside it (multistep=True)."""
    return f'<p class="frame">QR {BOX}</p>' if money else f'<p class="frame">{BOX} {unit}</p>'


def STEPS(*lines_):
    """one frame per step for the ★ problems (SPED scaffold: one step on each line)."""
    return "".join(f'<p class="frame">{t}</p>' for t in lines_)


L = dict(
    id="G5_Solve_multi_step_problems", warm_h=30, check_h=48,
    tools=["multchart", "numberline", "grid", "counters"],
    grade="Grade 5",
    title="Solve multi-step problems",
    ican="I can plan the steps to solve a word problem, and check that I answered the question.",
    ccss="4.OA.A.3",
    wrm="WRM Year 6 · Autumn Block 2 · Step 14",
    warm_domains=["Number", "Add", "Geometry", "Fractions"],
    warm=[
        dict(low=dict(q=f'Round to the nearest 100.<p class="big">3,482 → {BOX}</p>', a="3,500", slide="Round 3,482 to the nearest 100."),
             high=dict(q=f'Round to the nearest 10,000.<p class="big">248,615 → {BOX}</p>', a="250,000", slide="Round 248,615 to the nearest 10,000.")),
        dict(low=dict(q=f'<p class="big">4,356 + 2,245 = {BOX}</p>', a="6,601", slide="4,356 + 2,245 = ___"),
             high=dict(q=f'<p class="big">7,003 − 2,648 = {BOX}</p>', a="4,355", slide="7,003 − 2,648 = ___")),
        dict(low=dict(q=f'Is an 89° angle acute, right or obtuse?{choices(["acute", "right", "obtuse"])}', a="acute (less than 90°)", slide="Is an 89° angle acute, right or obtuse?"),
             high=dict(q=f'Two angles make a right angle.<p class="big">34° + {BOX}° = 90°</p>', a="56°", slide="Two angles make a right angle. 34° + ___° = 90°")),
        dict(low=dict(q=f'<p class="big">⅕ of 45 = {BOX}</p>', a="9", slide="⅕ of 45 = ___"),
             high=dict(q=f'<p class="big">¾ of 40 = {BOX}</p>', a="30", slide="¾ of 40 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">55 × 6 = {SBOX}</p>', a="330", slide="55 × 6 = ___"),
        dict(q=f'Each box holds 6 eggs. How many eggs in 4 boxes? Which operation?{choices(["+", "−", "×", "÷"])}', a="× (4 × 6 = 24)",
             slide="Each box holds 6 eggs. How many eggs in 4 boxes? + − × or ÷?"),
        dict(q=f'<p class="big">4 m = {SBOX} cm</p>', a="400", slide="4 m = ___ cm"),
    ],
    intro=dict(
        vocab=[("step", "one part of the working"), ("altogether", "the total: add"), ("left / spare", "what is still there: subtract")],
        svg=planner(["6 × 15 = 90", "90 − 24 = 66"], answer="66", unit="cups"),
        rule="Read it twice. Ask: what can I work out first? Do one step at a time, and use each answer in the next step. Then check: did I answer the question?",
        stem="First I can work out ___. Then I can use that to find ___.",
    ),
    ido=[
        dict(prompt="A box of apples is 25 kg. A box of oranges is 24 kg. A shop orders 300 kg of apples and 600 kg of oranges. How many boxes altogether?",
             svg=P(3, "boxes", grid=True), work="", a="300 ÷ 25 = 12; 600 ÷ 24 = 25; 12 + 25 = 37 boxes",
             notes="Read it twice. Underline: 25 kg, 24 kg, 300 kg, 600 kg, 'how many boxes altogether'. ASK: 'What can we work out first?' (boxes of apples). Step 1: 300 ÷ 25 = 12 (25 × 4 = 100, so 25 × 12 = 300). Step 2: 600 ÷ 24 = 25. Step 3: altogether = add: 12 + 25 = 37 boxes."),
        dict(prompt="A coach has 55 seats. A minibus has 17 seats. A school books 6 coaches and 8 minibuses. 431 people go. How many spare seats?",
             svg=P(4, "seats", grid=True), work="", a="55 × 6 = 330; 17 × 8 = 136; 330 + 136 = 466; 466 − 431 = 35 spare seats",
             notes="SAY: 'What can we work out first?' Coach seats: 55 × 6 = 330. Minibus seats: 17 × 8 = 136. All seats: 330 + 136 = 466. ASK: 'Is 466 the answer?' (No: the question asks for SPARE seats.) 466 − 431 = 35. SAY: 'Have we answered the question that was asked?'"),
    ],
    wedo=[
        dict(prompt="A tile is 40 cm². It is 5 cm wide. How many tiles make a strip 4 m long?",
             svg=vstack(tiles(), P(3, "tiles", grid=True), gap=14), work="", a="40 ÷ 5 = 8 cm long; 4 m = 400 cm; 400 ÷ 8 = 50 tiles",
             notes="ASK: 'What do we need to know first?' (the length of one tile). Area = length × width, so 40 ÷ 5 = 8 cm. ASK: 'The strip is in m. The tile is in cm. What must we do?' (Convert so the units match: 4 m = 400 cm.) 400 ÷ 8 = 50 tiles. Partners: 'First I can work out the length of one tile. Then I can use that to find the number of tiles.'"),
        dict(prompt="There are 12 candies in a bag. Friends have 16 bags. They eat 9 bags. How many candies are left?",
             work=ANS("candies"), multistep=True, a="16 − 9 = 7 bags; 7 × 12 = 84 candies",
             notes="Watch the word: 9 BAGS, not 9 candies. ASK: 'How many bags are left?' (7). Then 7 × 12 = 84. Or 16 × 12 = 192, 9 × 12 = 108, 192 − 108 = 84."),
    ],
    youdo=[
        dict(stars=1, prompt="There are 8 pencils in a pack. Mr. Laith buys 5 packs. Mr. Laith gives out 26 pencils. How many are left?",
             work=STEPS(f"5 × 8 = {BOX}", f"{BOX} − 26 =") + ANS("pencils"), multistep=True, a="5 × 8 = 40; 40 − 26 = 14 pencils"),
        dict(stars=1, prompt="A cinema has 9 rows of 12 seats. 85 people come. How many seats are empty?",
             work=STEPS(f"9 × 12 = {BOX}", f"{BOX} − 85 =") + ANS("seats"), multistep=True, a="9 × 12 = 108; 108 − 85 = 23 seats"),
        dict(stars=1, prompt="Apples cost QR 2 each. Bananas cost QR 1 each. Saad buys 6 apples and 5 bananas. How much does Saad pay?",
             work=ANS(money=True), multistep=True, a="6 × 2 = 12; 5 × 1 = 5; 12 + 5 = QR 17"),
        dict(stars=2, prompt="Noor plays marbles with 8 friends. They have 3 bags of 123 marbles. They share them equally. How many does each person get?",
             work=ANS("marbles"), multistep=True, a="3 × 123 = 369; 1 + 8 = 9 people; 369 ÷ 9 = 41 marbles"),
        dict(stars=2, prompt="A car travels 13 miles in 15 minutes. How far does it go in 3 hours at the same speed?",
             svg=P(2, "miles"), work="", a="13 × 4 = 52 miles in 1 hour; 52 × 3 = 156 miles"),
        dict(stars=2, prompt="Pens cost QR 3. Pencils cost QR 1. Jassim buys 7 pens and 6 pencils. Jassim has QR 20. Is that enough money?",
             svg=P(3), work=choices(["Yes", "No"]), a="7 × 3 = 21; 6 × 1 = 6; 21 + 6 = QR 27. No, QR 27 is more than QR 20.",
             notes="ASK: 'What can we work out first?' The pens: 7 × 3 = 21. The pencils: 6. Total: 27. Compare with 20. SAY: 'Price each item first, then add, then compare.'"),
        dict(stars=2, prompt="Rashid saves QR 3 every week. Mo saves QR 4 every week. How much do they save altogether in 13 weeks?",
             svg=P(2, "riyals"), work="", a="3 + 4 = QR 7 a week; 7 × 13 = QR 91",
             notes="Partner A finds what they save together each week (3 + 4 = 7). Partner B uses it: 7 × 13 = 91. Another way: 3 × 13 + 4 × 13 = 39 + 52 = 91. Same answer."),
        dict(stars=2, prompt="Rashid saves QR 3 a week and Mo saves QR 4 a week. A games console costs QR 343. How many weeks until they have enough?",
             svg=P(2, "weeks"), work="", a="3 + 4 = QR 7 a week; 343 ÷ 7 = 49 weeks"),
        dict(stars=3, prompt="Sticker book A: 6 pages of 5 columns and 12 rows. Book B: 8 pages of 9 columns and 16 rows. How many more stickers does B hold?",
             work=ANS("stickers"), multistep=True, a="5 × 12 × 6 = 360; 9 × 16 × 8 = 1,152; 1,152 − 360 = 792 more"),
        dict(stars=3, prompt="268 children need 1 bottle of water each. A pack of 6 costs QR 4. A pack of 9 costs QR 5. 1. Circle the cheaper packs. 2. Find how much cheaper.",
             work=choices(["packs of 6", "packs of 9"]) + ANS(money=True), multistep=True,
             a="Packs of 6: 268 ÷ 6 = 44 r 4, so 45 packs × QR 4 = QR 180. Packs of 9: 268 ÷ 9 = 29 r 7, so 30 packs × QR 5 = QR 150. Packs of 9 are QR 30 cheaper."),
    ],
    exit=[
        dict(wide=True, prompt="There are 12 candies in a bag. There are 16 bags. They eat 9 candies. How many candies are left?",
             work=ANS("candies"), multistep=True, a="12 × 16 = 192; 192 − 9 = 183 candies"),
        dict(wide=True, prompt="A school has 561 textbooks. 45 are given out. The rest go in boxes of 24. How many FULL boxes?",
             work=ANS("full boxes"), multistep=True, a="561 − 45 = 516; 516 ÷ 24 = 21 r 12, so 21 full boxes"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, prime numbers, decimals, angles.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× and ÷ methods: 55 × 6 = 330.</li><li>Choose the operation: “each box holds 6”, 4 boxes, so ×.</li><li>Convert units: 4 m = 400 cm.</li></ul>
<div class="dnm"><b>Gate:</b> if × and ÷ methods are not secure, the calculating will swamp the planning. Run the instructional assistant pre-teach (846 ÷ 2 with place value counters), or allow a calculator so the focus stays on choosing the operation.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>step</b> = one part of the working</li><li><b>altogether</b> = the total: add</li><li><b>left / spare</b> = what is still there: subtract</li></ul>
<h4>Teacher words</h4><ul><li>“What can you work out first?”</li><li>“What calculation is needed for this step?”</li><li>“Now use that answer. What is the next step?”</li><li>“Have we answered the question that was asked?”</li></ul>
<h4>Routine</h4><p>Read it twice, underline the facts and the question, plan the steps, solve each step, check the answer fits the question.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read twice; underline what is known and the final question.</li><li>Ask “What can I work out first?” and plan the steps.</li><li>Choose the operation for step 1 and calculate it.</li><li>Use that answer in step 2 (and 3).</li><li>Convert units if they differ before combining.</li><li>Combine, then check the answer matches the question.</li></ol>
<h4>Watch for</h4><ul><li><b>Stopping at 466:</b> “Re-read: what does the question ask for?”</li><li><b>Working is one jumble:</b> one box per step on the planner; on the sheet, one step on each line of the grid.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A plans step 1, partner B does it; swap for step 2. Stem: “First I can work out ___. Then I can use that to find ___.”</p>
<h4>Watch for</h4><ul><li><b>Wrong operation from the words:</b> “each”, “every” → ×; “shared”, “how many groups” → ÷.</li><li><b>“Eat 9 bags” read as “eat 9”:</b> the unit changes the calculation.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is the first step × or ÷?” Then ask why. Or give step 1 so the student only continues.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. A line for each step is given on the first two ★ problems. A calculator may be used for the ★★★ problems: the planning is the learning.</p>
<h4>Skip if overloaded</h4><p>Protect: the “What first?” plan, one step at a time, and check the question. Reduce or skip: the sticker books and water packs until two-step problems are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>12 × 16 = 192, 192 − 9 = 183 candies. Shows: plans × then − in order.</li><li>561 − 45 = 516, 516 ÷ 24 = 21 r 12, so 21 full boxes. Shows: multi-step with a remainder rounded down.</li></ul>
<h4>Show call</h4><p>“A shop has 4 crates of 36 water bottles. It sells 85 bottles. How many bottles are left?” “What did you work out first? Then?” (4 × 36 = 144, then 144 − 85 = 59 bottles.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I can work out ___. Then I can use that to find ___.” · “My answer is ___, which answers ‘how many ___?’”</p><h4>Support</h4><p>I Do shows the step planner: one box per step, then the answer with its unit. Every problem has grid paper beside it: write one step on each line. The first two ★ problems have a line for each step.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Allow a times table square and a place value chart.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we multiply 55 by 6.",
        steps=["Partition 55 into 50 and 5.", "Work out 50 × 6 = 300 and 5 × 6 = 30.", "Add the parts: 300 + 30 = 330."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 6, "each": 55, "total": "?", "answer": 330}, {"k": "grid", "cols": 6, "rows": 5}],
        point="Multiply a 2-digit number by a 1-digit number.", say="“55 × 6: 50 × 6 and 5 × 6.”",
        ell="Frame: “50 times 6 is ___. 5 times 6 is ___.” Choral, then partners.",
        tier2="Partition: 300 + 30.",
        watch="Writing 300 + 3 = 303 or forgetting to add the parts. Say: “Two parts. Add them both.”",
        stuck="If slow, give a calculator today so the focus is on planning."),
    _gd(intro="In this problem we choose the operation for boxes of eggs.",
        steps=["Read it: 4 boxes, 6 eggs in each.", "4 groups of 6: choose ×.", "Work out 4 × 6 = 24."],
        tools=[{"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24, "item": "eggs"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "eggs", "answer": 24}],
        point="Match the words to the operation: “each box holds” → ×.", say="“4 boxes, 6 in each. Add, subtract, multiply or divide?”", ell="Act it out with 4 cups and counters.",
        tier2="Forced choice: “+ or ×?” Then build 4 cups of 6.",
        watch="Choosing + (6 + 4). Say: “Is it 6 and 4 more, or 4 groups of 6?”"),
    _gd(intro="In this problem we convert meters to centimeters.",
        steps=["Say: 1 m = 100 cm.", "4 m is 4 × 100 cm.", "Write 400 cm."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 100, "total": "?", "unit": "cm", "answer": 400}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": [0, 100]}],
        point="Convert units before combining: 1 m = 100 cm.", say="“4 m is how many cm?”",
        ell="Pre-teach “m” = meter and “cm” = centimeter. Frame: “1 meter is 100 centimeters.”",
        tier2="Count in 100s on fingers: 100, 200, 300, 400.",
        watch="Writing 40. Say: “How many cm in 1 meter? So in 4?”", stuck="Show a meter stick: 100 cm. 4 of them."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: step, altogether, left or spare.", point="Solve a multi-step problem one step at a time, using each answer in the next step.",
                       ell="Pre-teach 3 words only: step, altogether, left / spare. Underline the facts and the question before explaining.",
                       student="“First I can work out ___. Then I can use that to find ___.” Rehearse the plan (not the answer): choral, partner, on your own.",
                       tier2="Model before procedure: the step planner, one numbered box per step. Do not solve the whole problem in one go.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find how many boxes altogether.",
        steps=["Read it twice. Underline the facts and the question.", "Step 1: boxes of apples: 300 ÷ 25 = 12.", "Step 2: boxes of oranges: 600 ÷ 24 = 25.", "Step 3: altogether: 12 + 25 = 37 boxes."],
        tools=[{"k": "barmodel", "mode": "group", "total": 300, "each": 25, "groups": "?", "unit": "kg", "answer": 12, "label": "Step 1: apples"}, {"k": "barmodel", "mode": "group", "total": 600, "each": 24, "groups": "?", "unit": "kg", "answer": 25, "label": "Step 2: oranges"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 25], "unit": "boxes", "answer": 37, "label": "Step 3: altogether"}],
        point="Two ÷ steps, then +: boxes of apples, boxes of oranges, then altogether.", say="“What can we work out first?”", student="“First I can work out the boxes of apples: 300 ÷ 25 = 12.”",
        ell="Underline each fact in a different color: apples, oranges, the question.", tier2="Use 25 × 4 = 100 to get 300 ÷ 25 = 12.", watch="Adding 300 + 600 first and dividing by 49. Say: “Apple boxes and orange boxes are different sizes. Work them out one at a time.”"),
    _gd(intro="In this problem we find how many seats are spare.",
        steps=["Step 1: coach seats: 55 × 6 = 330.", "Step 2: minibus seats: 17 × 8 = 136.", "Step 3: all seats: 330 + 136 = 466.", "Step 4: spare seats: 466 − 431 = 35.", "Check the question: spare seats. 35."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 6, "each": 55, "total": "?", "unit": "seats", "answer": 330, "label": "Step 1: coach seats"}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 17, "total": "?", "unit": "seats", "answer": 136, "label": "Step 2: minibus seats"}, {"k": "barmodel", "mode": "partwhole", "whole": 466, "parts": [431, "?"], "unit": "seats", "answer": 35, "label": "Step 4: spare seats"}],
        point="× × + − in order, then check the question.", say="“Is 466 the answer? What does the question ask?”", student="“My answer is 35, which answers ‘how many spare seats?’”",
        ell="Pre-teach “spare” = not used, empty. Point to an empty chair.",
        tier2="Use the step planner: one box per step, 4 boxes. Cover the boxes you have not reached. Students copy one step on each line of the grid.",
        watch="Stopping at 466 (all seats).", reveals="Keeps track of the final question across 4 steps."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find how many tiles make a strip 4 m long.",
        steps=["Step 1: length of 1 tile: 40 ÷ 5 = 8 cm.", "Step 2: convert so the units match: 4 m = 400 cm.", "Step 3: tiles: 400 ÷ 8 = 50.", "Check the question: how many tiles? 50."],
        tools=[{"k": "grid", "cols": 8, "rows": 5, "label": "1 tile: 5 cm wide, 40 cm²"}, {"k": "barmodel", "mode": "group", "total": 400, "each": 8, "groups": "?", "unit": "cm", "answer": 50, "label": "Step 3: tiles in 400 cm"}],
        point="Find a hidden fact first (one tile is 40 ÷ 5 = 8 cm long), and make the units match (4 m = 400 cm).", say="“What do we need to know first?”", student="“First I can work out the length of one tile. Then I can find the number of tiles.”",
        ell="Pre-teach “wide”, “long” and “strip” with gestures: hands show width, then length.",
        tier2="Point to the ? cm on the tile picture. Meter stick: 4 m = 400 cm.", watch="4 ÷ 8 or 400 ÷ 40. Say: “Convert so the units match: 4 m = 400 cm. Is 40 a length or an area?”"),
    _gd(intro="In this problem we find how many candies are left.",
        steps=["Circle the unit: 9 bags, not 9 candies.", "Step 1: bags left: 16 − 9 = 7.", "Step 2: candies left: 7 × 12 = 84.", "Check the question: how many candies? 84."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [9, "?"], "unit": "bags", "answer": 7, "label": "Step 1: bags left"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 12, "total": "?", "unit": "candies", "answer": 84, "label": "Step 2: candies left"}],
        point="Read the unit: 9 BAGS are eaten, not 9 candies.", say="“9 candies or 9 bags?”",
        ell="Point to the word “bags” in the problem and circle it. Frame: “They eat 9 bags.”",
        tier2="Draw 16 bags as boxes and cross out 9.",
        watch="192 − 9 = 183 (that is a different question).", stuck="Bags left first: 16 − 9 = 7."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find how many pencils are left.",
        steps=["Read it twice.", "Step 1: pencils in 5 packs: 5 × 8 = 40.", "Step 2: pencils left: 40 − 26 = 14.", "Check the question: how many left? 14 pencils."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 5, "each": 8, "total": "?", "unit": "pencils", "answer": 40, "label": "Step 1: 5 packs"}, {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [26, "?"], "unit": "pencils", "answer": 14, "label": "Step 2: left"}],
        point="★ × then −. Step 1 is started.",
        tell="“Step 1 is started for you. Look out for “left”: that means subtract.”",
        ell="Pre-teach “pack” and “gives out”. Frame: “First I can work out the pencils. Then I subtract 26.”",
        tier2="Draw 5 packs of 8 if needed.", watch="40 + 26. Say: “Mr. Laith gives them out. More or fewer now?”"),
    _gd(intro="In this problem we find how many seats are empty.",
        steps=["Step 1: all seats: 9 × 12 = 108.", "Step 2: empty seats: 108 − 85 = 23.", "Check the question: empty seats. 23."],
        tools=[{"k": "array", "rows": 9, "cols": 12, "showTotal": True}, {"k": "barmodel", "mode": "partwhole", "whole": 108, "parts": [85, "?"], "unit": "seats", "answer": 23, "label": "Step 2: empty seats"}],
        point="★ × then −: all seats, then empty seats.",
        tell="“Find all the seats first. The question asks for empty seats, so keep going.”",
        ell="Pre-teach “rows” and “empty”. Point to an empty chair: “empty”.",
        tier2="9 × 12 as 9 × 10 + 9 × 2. The 2 step lines show the plan.",
        watch="Stopping at 108 (all seats). Say: “Read the question again. All seats or empty seats?”"),
    _gd(intro="In this problem we find how much Saad pays.",
        steps=["Step 1: apples: 6 × 2 = QR 12.", "Step 2: bananas: 5 × 1 = QR 5.", "Step 3: altogether: 12 + 5 = QR 17."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 6, "each": 2, "total": "?", "unit": "QR", "answer": 12, "label": "Step 1: apples"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 5], "unit": "QR", "answer": 17, "label": "Step 3: altogether"}],
        point="★ × × then +: price each fruit, then the total.",
        tell="“Find the cost of each fruit first. Then add them. Look out: the prices are different.”",
        ell="Pre-teach “cost” and “each”. Frame: “The apples cost ___. The bananas cost ___.”",
        tier2="Play money: 6 groups of QR 2, then 5 groups of QR 1.",
        watch="6 + 5 = 11 (adding the items, not the prices)."),
    _gd(intro="In this problem we share marbles equally. We find how many each.",
        steps=["Step 1: all marbles: 3 × 123 = 369.", "Step 2: count the people: Noor + 8 = 9.", "Step 3: share: 369 ÷ 9 = 41 each."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 123, "total": "?", "unit": "marbles", "answer": 369, "label": "Step 1: 3 bags"}, {"k": "barmodel", "mode": "share", "total": 369, "groups": 9, "each": "?", "unit": "marbles", "answer": 41, "label": "Step 3: share by 9"}],
        point="★★ × then ÷, and count the people: Noor + 8 friends = 9.",
        tell="“Count everyone who shares. Look out: Noor plays too.”",
        ell="Pre-teach “share equally” with a gesture: dealing out cards. Frame: “There are 9 people, so I ÷ 9.”",
        tier2="Count the people with drawings: 1 Noor and 8 friends. Multiplication chart for ÷ 9.",
        watch="369 ÷ 8 (forgetting Noor).", reveals="Reads the words carefully, not only the numbers."),
    _gd(intro="In this problem we find how far the car goes in 3 hours.",
        steps=["Step 1: 4 × 15 minutes = 1 hour.", "Step 2: miles in 1 hour: 13 × 4 = 52.", "Step 3: miles in 3 hours: 52 × 3 = 156."],
        tools=[{"k": "clock", "time": "12:00", "to": "12:15", "label": "15 minutes"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 13, "total": "?", "unit": "miles", "answer": 52, "label": "Step 2: 1 hour"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 52, "total": "?", "unit": "miles", "answer": 156, "label": "Step 3: 3 hours"}],
        point="★★ Convert time: 15 minutes × 4 = 1 hour.",
        tell="“Look out: the time is in minutes and hours. Convert to 1 hour first.”",
        ell="Draw a clock: shade 15 minutes, four times. Frame: “4 groups of 15 minutes is 1 hour.”",
        tier2="Table: 15 min 13 miles, 30 min 26, 45 min 39, 60 min 52.",
        say="“How many 15 minutes in 1 hour?”", watch="13 × 3 = 39 (using 3 as minutes).", stuck="Step 1: miles in 1 hour. Step 2: × 3."),
    _gd(intro="In this problem we check if QR 20 is enough.",
        steps=["Step 1: pens: 7 × 3 = QR 21.", "Step 2: pencils: 6 × 1 = QR 6.", "Step 3: altogether: 21 + 6 = QR 27.", "Step 4: compare: QR 27 is more than QR 20. Circle No."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "unit": "QR", "answer": 21, "label": "Step 1: pens"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [21, 6], "unit": "QR", "answer": 27, "label": "Step 3: altogether"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Cost", "value": 27}, {"label": "Jassim has", "value": 20}], "diff": "?", "unit": "QR", "answer": 7, "label": "Step 4: compare"}],
        point="★★ Price each item, total, then compare.", tell="“Find the cost of the pens. Then the pencils. Then add and compare with QR 20.”", say="“How much are the pens? The pencils? Together?”", student="“Jassim does not have enough because QR 27 is more than QR 20.”",
        ell="Pre-teach “enough” and “more than”. Frame: “QR 27 is more than QR 20, so Jassim does not have enough.”",
        tier2="Play money or counters: 7 groups of 3 and 6 ones.",
        watch="Adding 3 + 1 and multiplying by 13."),
    _gd(intro="In this problem we find how much Rashid and Mo save in 13 weeks.",
        steps=["Step 1: altogether each week: 3 + 4 = QR 7.", "Step 2: 13 weeks: 7 × 13 = QR 91.", "Check the question: how much altogether? QR 91."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": "QR", "answer": 7, "label": "Step 1: each week"}, {"k": "barmodel", "mode": "equal", "groups": 13, "each": 7, "total": "?", "unit": "QR", "answer": 91, "label": "Step 2: 13 weeks"}],
        point="★★ Combine the weekly savings, then multiply.", tell="“Who is saving? Find what they save together in 1 week first.”", student="“Together they save QR 7 a week. 7 × 13 = 91.”", ell="“altogether” = add.",
        tier2="Partition 7 × 13 as 7 × 10 + 7 × 3.",
        watch="Doing 3 × 13 only and forgetting Mo. Say: “Who is saving? Both of them.”",
        reveals="Either order works: (3 + 4) × 13 or 3 × 13 + 4 × 13."),
    _gd(intro="In this problem we find how many weeks Rashid and Mo save.",
        steps=["Step 1: altogether each week: 3 + 4 = QR 7.", "Step 2: weeks: 343 ÷ 7 = 49.", "Check the question: how many weeks? 49."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": "QR", "answer": 7, "label": "Step 1: each week"}, {"k": "barmodel", "mode": "group", "total": 343, "each": 7, "groups": "?", "unit": "QR", "answer": 49, "label": "Step 2: weeks"}, {"k": "multchart", "col": 7}],
        point="★★ + then ÷: savings per week, then weeks.",
        tell="“They save together, so add their savings first. Then find how many weeks.”",
        ell="Frame: “Together they save QR 7 a week, so I ÷ 7.”",
        tier2="Use 7 × 50 = 350, then subtract one 7: 49.",
        watch="343 ÷ 3 or 343 ÷ 4. Say: “Is one person saving, or two?”"),
    _gd(intro="In this problem we find how many more stickers Book B holds.",
        steps=["Step 1: Book A, 1 page: 5 × 12 = 60.", "Step 2: Book A, 6 pages: 60 × 6 = 360.", "Step 3: Book B, 1 page: 9 × 16 = 144.", "Step 4: Book B, 8 pages: 144 × 8 = 1,152.", "Step 5: how many more: 1,152 − 360 = 792."],
        tools=[{"k": "array", "rows": 12, "cols": 5, "showTotal": True, "label": "Book A: 12 × 5"}, {"k": "array", "rows": 16, "cols": 9, "showTotal": True, "label": "Book B: 16 × 9"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Book B", "value": 1152}, {"label": "Book A", "value": 360}], "diff": "?", "unit": "stickers", "answer": 792}],
        point="★★★ Stickers per book (× ×) for both, then compare (−).",
        tell="“Find one page first, then the whole book. “How many more” means subtract.”",
        ell="Pre-teach “columns”, “rows”, “pages”. Draw a small grid to show rows and columns.",
        watch="Comparing pages only.", tier2="Calculator allowed. Skip if overloaded."),
    _gd(intro="In this problem we find which packs of water are cheaper.",
        steps=["Step 1: packs of 6: 268 ÷ 6 = 44 r 4, so 45 packs.", "Step 2: cost: 45 × QR 4 = QR 180.", "Step 3: packs of 9: 268 ÷ 9 = 29 r 7, so 30 packs.", "Step 4: cost: 30 × QR 5 = QR 150.", "Step 5: compare: QR 180 − QR 150 = QR 30. Packs of 9 are cheaper."],
        tools=[{"k": "barmodel", "mode": "group", "total": 268, "each": 6, "groups": "?", "unit": "bottles", "answer": "44 r 4", "label": "Step 1: packs of 6"}, {"k": "barmodel", "mode": "group", "total": 268, "each": 9, "groups": "?", "unit": "bottles", "answer": "29 r 7", "label": "Step 3: packs of 9"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Packs of 6", "value": 180}, {"label": "Packs of 9", "value": 150}], "diff": "?", "unit": "QR", "answer": 30, "label": "Step 5: compare"}],
        point="★★★ Interpret remainders: 44 r 4 means 45 packs (every child needs a bottle).",
        tell="“Every child needs a bottle. Look out: a remainder means you need one more pack.”",
        ell="Pre-teach “cheaper” = costs less. Frame: “Packs of ___ are cheaper by QR ___.”",
        watch="Using 44 packs (4 children with no water).", reveals="Multi-step with rounding up, then comparing costs.", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find how many candies are left.",
        steps=["Circle the unit: 9 candies.", "Step 1: all candies: 12 × 16 = 192.", "Step 2: candies left: 192 − 9 = 183."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 16, "each": 12, "total": "?", "unit": "candies", "answer": 192, "label": "Step 1: 16 bags"}, {"k": "barmodel", "mode": "partwhole", "whole": 192, "parts": [9, "?"], "unit": "candies", "answer": 183, "label": "Step 2: left"}],
        point="× then −: 192 − 9 = 183.",
        ell="Remind once: circle the unit word (“candies”).",
        tier2="Write “Step 1” and “Step 2” on the grid. Allow 12 × 16 as 12 × 10 + 12 × 6.",
        watch="84 (taking 9 bags as in We Do). Note who does not reread the unit.",
        reveals="Plans × then − in order. Students who write 84 have read “9 bags”: check the unit."),
    _gd(intro="In this problem we find how many full boxes.",
        steps=["Step 1: books left: 561 − 45 = 516.", "Step 2: boxes: 516 ÷ 24 = 21 r 12.", "Check the question: full boxes. 21."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 561, "parts": [45, "?"], "unit": "books", "answer": 516, "label": "Step 1: books left"}, {"k": "barmodel", "mode": "group", "total": 516, "each": 24, "groups": "?", "unit": "books", "answer": "21 r 12", "label": "Step 2: boxes of 24"}],
        point="− then ÷, round the remainder down: 21 full boxes.",
        ell="Point to “FULL” and say it once: “all the way full”.",
        tier2="Allow a list of 24s: 24, 48, … or 24 × 20 = 480.",
        watch="22 boxes (rounding up), or 561 ÷ 24 without taking 45 off first.",
        reveals="Multi-step with a remainder. Students who write 22 rounded up: “Is the 22nd box full?”"),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Circle the prime number.{choices([21, 23, 27])}', a="23", slide="Circle the prime number: 21, 23, 27.", strand="Prime numbers", when="last week", calc=False),
    dict(q=f'<p class="big">0.3 = {BOX} hundredths</p>', a="30", slide="0.3 = ___ hundredths", strand="Decimals", when="last month", calc=False),
    dict(q=f'Find the missing angle.<div class="vis">{svg.right_angle_split(34)}</div><p class="frame">{BOX}°</p>', a="56° (90° − 34°)",
         slide="Find the missing angle. The right angle is 90°. One part is 34°.", strand="Angles", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will solve word problems in steps. We will check that we answer the question."


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None, pt=None):
    """pt: the problem's own tools (pre-loaded), added in front of the note when the note has none."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if pt: d["_pt"] = pt
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            pt = s.pop("_pt", None)
            top = _gd_s(tools=pt) if pt and "gtools" not in str(g) else ""
            ng = type(g)(top + g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


EQ_ = lambda g, e, ans, unit="": {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "answer": ans, **({"unit": unit} if unit else {})}
GR_ = lambda total, e, ans, unit="": {"k": "barmodel", "mode": "group", "total": total, "each": e, "groups": "?", "answer": ans, **({"unit": unit} if unit else {})}
PW_ = lambda whole, parts, ans, unit="": {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "answer": ans, **({"unit": unit} if unit else {})}
_add_support(L, {
    "prereq": [
        _S(["Make 55 with 5 ten rods and 5 cubes, 6 times.", "Tens: 30 rods = 300. Ones: 30 cubes = 30.", "300 + 30 = 330."], ["Area model: 50 + 5 by 6.", "300 + 30 = 330."],
           "“6 groups of 55: 6 groups of 50 and 6 groups of 5.”", [EQ_(6, 55, 330), {"k": "column", "op": "×", "a": 55, "b": 6}]),
        _S(["Put 6 cubes in each of 4 egg boxes.", "Count all the cubes: 24.", "Equal groups: ×."], ["Draw 4 boxes of 6 dots.", "4 × 6 = 24."],
           "“Equal groups put together: we multiply.”", [{"k": "equalgroups", "groups": 4, "each": 6, "total": 24, "item": "eggs"}]),
        _S(["Lay a meter stick 4 times.", "Each meter is 100 cm: 100, 200, 300, 400."], ["Draw 4 bars of 100 cm.", "4 × 100 = 400."], "“1 m is 100 cm.”",
           [EQ_(4, 100, 400, "cm"), {"k": "convert", "pair": "m-cm", "rows": [1, 4]}]),
    ],
    "ido": [
        _S(["Step 1: count out 300 kg in 25 kg blocks: 12 boxes.", "Step 2: count out 600 kg in 24 kg blocks: 25 boxes.", "Step 3: put all the boxes together: 37."],
           ["Two bar models: 300 in groups of 25; 600 in groups of 24.", "Then add: 12 + 25 = 37."], "“First the apples, then the oranges, then add.”",
           [GR_(300, 25, 12, "kg"), GR_(600, 24, 25, "kg"), PW_("?", [12, 25], 37, "boxes")]),
        _S(["Step 1: 6 coaches of 55 seats: 330.", "Step 2: 8 minibuses of 17 seats: 136.", "Step 3: all seats 466. Take away 431 people: 35."],
           ["Bar model: 330 + 136 = 466 seats.", "Bar model: whole 466, parts 431 and ?: 35."], "“Find all the seats, then take away the people.”",
           [EQ_(6, 55, 330, "seats"), EQ_(8, 17, 136, "seats"), PW_(466, [431, "?"], 35, "seats")]),
    ],
    "wedo": [
        _S(["Draw one tile on grid paper: 5 squares wide, 40 squares in all: 8 long.", "4 m is 400 cm.", "How many 8 cm tiles make 400 cm? 50."],
           ["Rectangle 5 by 8 = 40.", "Bar of 400 in groups of 8: 50."], "“First the tile length, then change meters to cm, then divide.”",
           [{"k": "grid", "cols": 8, "rows": 5}, {"k": "convert", "pair": "m-cm", "rows": [4]}, GR_(400, 8, 50, "cm")]),
        _S(["Put out 16 bags (cups).", "Take away 9 bags: 7 left.", "7 bags of 12 candies: 84."], ["Bar model: 16 − 9 = 7 bags.", "7 × 12 = 84 candies."],
           "“They eat bags, not candies. Find the bags left first.”", [PW_(16, [9, "?"], 7, "bags"), EQ_(7, 12, 84, "candies")]),
    ],
    "youdo": [
        _S(["Make 5 packs of 8 pencils: 40.", "Give out 26: 14 left."], ["Bar: 5 × 8 = 40.", "Bar: whole 40, parts 26 and ?: 14."], "“First all the pencils, then take some away.”",
           [EQ_(5, 8, 40, "pencils"), PW_(40, [26, "?"], 14, "pencils")]),
        _S(["Make 9 rows of 12 counters: 108 seats.", "Cover 85 counters: 23 are empty."], ["Array 9 by 12 = 108.", "Bar: whole 108, parts 85 and ?: 23."], "“All the seats, then take away the people.”",
           [{"k": "array", "rows": 9, "cols": 12, "showTotal": True}, PW_(108, [85, "?"], 23, "seats")]),
        _S(["Put QR 2 notes for each apple: 6 × 2 = 12.", "QR 1 notes for each banana: 5.", "Count it all: QR 17."], ["Bar: 12 + 5 = 17.", "Total cost QR 17."], "“Find each cost, then add.”",
           [{"k": "coins", "bills": [10, 5, 1, 1], "price": "QR 17", "total": True}, PW_("?", [12, 5], 17, "QR")]),
        _S(["3 bags of 123 counters (use place value counters): 369.", "People: Noor and 8 friends = 9.", "Share 369 into 9 groups: 41."], ["Bar: 3 × 123 = 369.", "Bar of 369 in 9 parts: 41."],
           "“Look out: Noor is a person too, so 9 people.”", [EQ_(3, 123, 369, "marbles"), {"k": "barmodel", "mode": "share", "total": 369, "groups": 9, "each": "?", "answer": 41}]),
        _S(["A clock: 15 minutes is 1 quarter of an hour.", "4 quarters make 1 hour: 4 × 13 = 52 miles.", "3 hours: 3 × 52 = 156."], ["Table: 15 min 13, 1 hour 52, 3 hours 156.", "Bar: 3 × 52 = 156."],
           "“First find 1 hour. Then 3 hours.”", [{"k": "clock", "time": "12:00", "to": "1:00"}, {"k": "ruletable", "rule": "× 13", "inputs": [1, 4, 12], "outputs": [13, "?", "?"]}]),
        _S(["Pens: 7 × QR 3 = 21. Pencils: 6 × QR 1 = 6.", "Total QR 27.", "Put out QR 20: it is not enough."], ["Bar model compare: 27 and 20.", "27 is more than 20."],
           "“Find the cost. Then compare with QR 20.”", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "cost", "value": 27}, {"label": "Jassim has", "value": 20}], "diff": "?", "unit": "QR"}]),
        _S(["Each week: QR 3 + QR 4 = QR 7.", "13 weeks: 13 groups of QR 7.", "7 × 13 = 91."], ["Bar: 3 + 4 = 7.", "Bar: 13 parts of 7 = 91."], "“First the total for 1 week. Then 13 weeks.”",
           [PW_("?", [3, 4], 7, "QR"), EQ_(13, 7, 91, "QR")]),
        _S(["Each week together: QR 7.", "Count up in 7s to 343, or share 343 into groups of 7.", "49 weeks."], ["Bar of 343 in groups of 7.", "7 × 50 = 350, so 49 weeks."],
           "“Together they save 7 a week. How many 7s make 343?”", [PW_("?", [3, 4], 7, "QR"), GR_(343, 7, 49, "QR")]),
        _S(["Book A page: 5 columns, 12 rows: 60. 6 pages: 360.", "Book B page: 9 columns, 16 rows: 144. 8 pages: 1,152.", "Compare: 1,152 − 360 = 792."],
           ["Arrays 12 by 5 and 16 by 9.", "Bar compare: 1,152 and 360."], "“One page first, then the book, then how many more.”",
           [{"k": "array", "rows": 12, "cols": 5, "showTotal": True}, {"k": "array", "rows": 16, "cols": 9, "showTotal": True},
            {"k": "barmodel", "mode": "compare", "bars": [{"label": "Book B", "value": 1152}, {"label": "Book A", "value": 360}], "diff": "?", "answer": 792}]),
        _S(["268 children: packs of 6 make 44 packs and 4 children left: 45 packs.", "45 × QR 4 = QR 180.", "Packs of 9: 29 packs and 7 left: 30 packs. 30 × QR 5 = QR 150."],
           ["Two bars: 268 in groups of 6 and of 9.", "Compare QR 180 and QR 150: QR 30."], "“Every child needs water, so a remainder needs 1 more pack.”",
           [GR_(268, 6, "44 r 4", "bottles"), GR_(268, 9, "29 r 7", "bottles"), {"k": "barmodel", "mode": "compare", "bars": [{"label": "packs of 6", "value": 180}, {"label": "packs of 9", "value": 150}], "diff": "?", "unit": "QR"}]),
    ],
    "exit": [
        _S(["16 bags of 12: 192 candies.", "They eat 9 candies (not bags): 183."], ["Bar: 16 × 12 = 192.", "Bar: 192 − 9 = 183."], "“Read the unit: 9 candies.”",
           [EQ_(16, 12, 192, "candies"), PW_(192, [9, "?"], 183, "candies")]),
        _S(["561 books, take away 45: 516.", "Fill boxes of 24: 21 full boxes, 12 books left."], ["Bar: 561 − 45 = 516.", "Bar of 516 in groups of 24: 21 r 12."], "“Only full boxes count: 21.”",
           [PW_(561, [45, "?"], 516, "books"), GR_(516, 24, "21 r 12", "books")]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 8 × 7.", steps=["Think 8 × 5 = 40.", "Add 2 more 8s: 16.", "40 + 16 = 56."],
          point="7 groups of 8 is 5 groups of 8 and 2 more groups.", ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart: column 7, row 8.",
          watch="Writing 54 or 63. Response: “5 eights is 40. Add 2 eights.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7}],
          support=_S(["Make 8 rows of 7 counters.", "Count 5 rows (35) and 3 rows (21): 56."], ["Draw an array 8 by 7."], "“8 × 7 is 8 equal rows of 7.”", [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}])),
    _gd_s(intro="In this box we find the prime number.", steps=["Find factors of each number.", "21 = 3 × 7, 27 = 3 × 9.", "23 has only 1 and 23: circle 23."],
          point="A prime number has exactly 2 factors: 1 and itself.", ell="Frame: “___ is prime. Its factors are 1 and ___.”", tier2="Multiplication chart to find factors.",
          watch="Circling 21 or 27 because they are odd. Response: “Is it in the 3 times table?”", tools=[{"k": "array", "rows": 3, "cols": 7}, {"k": "array", "rows": 1, "cols": 23}],
          support=_S(["Take 23 counters. Try rows of 2, 3, 4 ... None work.", "21 counters make 3 rows of 7: not prime."], ["Draw the arrays for 21, 23 and 27.", "Only 1 row for 23."],
                     "“Prime: only one rectangle, 1 row.”", [{"k": "array", "rows": 1, "cols": 23}, {"k": "array", "rows": 3, "cols": 9}])),
    _gd_s(intro="In this box we write 0.3 as hundredths.", steps=["0.3 is 3 tenths.", "1 tenth is 10 hundredths.", "3 tenths = 30 hundredths."],
          point="Each tenth splits into 10 hundredths, so 3 tenths is 30 hundredths.", ell="Frame: “0.3 is ___ hundredths.”", tier2="Decimal grid: shade 3 columns, count the squares.",
          watch="Writing 3. Response: “Count the small squares in 3 columns.”", tools=[{"k": "decimalgrid", "shaded": 30}],
          support=_S(["Shade 3 columns of a hundred grid.", "Count the small squares: 30."], ["Draw 3 columns of 10 squares.", "3 × 10 = 30."], "“3 tenths cover 30 hundredths.”",
                     [{"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}])),
    _gd_s(intro="In this box we find the missing angle in a right angle.", steps=["A right angle is 90°.", "90 − 34 = 56.", "Write 56°."],
          point="The two parts make the whole right angle: 90°.", ell="Frame: “34° and ___° make 90°.”", tier2="Bar model: 90 split into 34 and ?.",
          watch="Writing 146 (180 − 34). Response: “It is a right angle: 90°.”", tools=[{"k": "angle", "deg": 90, "split": 34}, PW_(90, [34, "?"], 56)],
          support=_S(["Use the corner of a paper: 90°.", "Fold a 34° part: measure the rest, 56°."], ["Bar: whole 90, parts 34 and ?.", "90 − 34 = 56."], "“A right angle is 90°.”",
                     [{"k": "protractor", "deg": 90, "split": 34, "protractor": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
L["guide"]["Warm-up"] = L["guide"]["Warm-up"].replace("Rotate: multiply, prime numbers, decimals, angles.", "Rotate: multiply, prime numbers, decimals (tenths and hundredths), angles.")

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel array grid equalgroups (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "array", "rows": 3, "cols": 7}, {"k": "multchart", "col": 7, "hit": [3, 7]}, {"k": "areamodel", "a": 3, "b": 7, "split": [[3], [5, 2]]}],
        [{"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}, {"k": "thousandgrid", "shaded": 300}],
        [{"k": "angle", "deg": 90, "split": 34}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [34, "?"], "answer": 56}, {"k": "protractor", "deg": 90, "split": 34, "protractor": True}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 55, "total": "?", "answer": 330}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 5}],
        [{"k": "barbuilder", "story": "Each box holds 6 eggs. How many eggs in 4 boxes? Which operation? + − × ÷", "target": {"mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "eggs", "answer": 24, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "eggs", "answer": 24}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 100, "total": "?", "unit": "cm", "answer": 400}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": [0, 100]}, {"k": "barbuilder", "story": "4 m = cm", "target": {"mode": "equal", "groups": 4, "each": 100, "total": "?", "unit": "cm", "answer": 400, "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "barbuilder", "story": "A box of apples is 25 kg. A box of oranges is 24 kg. A shop orders 300 kg of apples and 600 kg of oranges. How many boxes altogether?", "target": {"mode": "group", "total": 300, "each": 25, "groups": "?", "unit": "kg", "answer": 12, "label": "Step 1: apples", "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 300, "each": 25, "groups": "?", "unit": "kg", "answer": 12, "label": "Step 1: apples"}],
        [{"k": "barbuilder", "story": "A coach has 55 seats. A minibus has 17 seats. A school books 6 coaches and 8 minibuses. 431 people go. How many spare seats?", "target": {"mode": "equal", "groups": 6, "each": 55, "total": "?", "unit": "seats", "answer": 330, "label": "Step 1: coach seats", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 55, "total": "?", "unit": "seats", "answer": 330, "label": "Step 1: coach seats"}],
    ],
    "wedo": [
        [{"k": "barbuilder", "story": "A tile is 40 cm². It is 5 cm wide. How many tiles make a strip 4 m long?", "target": {"mode": "group", "total": 400, "each": 8, "groups": "?", "unit": "cm", "answer": 50, "label": "Step 3: tiles in 400 cm", "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 400, "each": 8, "groups": "?", "unit": "cm", "answer": 50, "label": "Step 3: tiles in 400 cm"}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}],
        [{"k": "barbuilder", "story": "There are 12 candies in a bag. Friends have 16 bags. They eat 9 bags. How many candies are left?", "target": {"mode": "partwhole", "whole": 16, "parts": [9, "?"], "unit": "bags", "answer": 7, "label": "Step 1: bags left", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [9, "?"], "unit": "bags", "answer": 7, "label": "Step 1: bags left"}],
    ],
    "youdo": [
        [{"k": "barbuilder", "story": "There are 8 pencils in a pack. Mr. Laith buys 5 packs. Mr. Laith gives out 26 pencils. How many are left?", "target": {"mode": "equal", "groups": 5, "each": 8, "total": "?", "unit": "pencils", "answer": 40, "label": "Step 1: 5 packs", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 8, "total": "?", "unit": "pencils", "answer": 40, "label": "Step 1: 5 packs"}, {"k": "equalgroups", "groups": 5, "each": 8, "total": "?"}],
        [{"k": "barbuilder", "story": "A cinema has 9 rows of 12 seats. 85 people come. How many seats are empty?", "target": {"mode": "partwhole", "whole": 108, "parts": [85, "?"], "unit": "seats", "answer": 23, "label": "Step 2: empty seats", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 108, "parts": [85, "?"], "unit": "seats", "answer": 23, "label": "Step 2: empty seats"}, {"k": "array", "rows": 9, "cols": 12, "showTotal": True}],
        [{"k": "barbuilder", "story": "Apples cost QR 2 each. Bananas cost QR 1 each. Saad buys 6 apples and 5 bananas. How much does Saad pay?", "target": {"mode": "equal", "groups": 6, "each": 2, "total": "?", "unit": "QR", "answer": 12, "label": "Step 1: apples", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 2, "total": "?", "unit": "QR", "answer": 12, "label": "Step 1: apples"}, {"k": "equalgroups", "groups": 6, "each": 2, "total": "?"}],
        [{"k": "barbuilder", "story": "Noor plays marbles with 8 friends. They have 3 bags of 123 marbles. They share them equally. How many does each person get?", "target": {"mode": "equal", "groups": 3, "each": 123, "total": "?", "unit": "marbles", "answer": 369, "label": "Step 1: 3 bags", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 123, "total": "?", "unit": "marbles", "answer": 369, "label": "Step 1: 3 bags"}],
        [{"k": "barbuilder", "story": "A car travels 13 miles in 15 minutes. How far does it go in 3 hours at the same speed?", "target": {"mode": "equal", "groups": 4, "each": 13, "total": "?", "unit": "miles", "answer": 52, "label": "Step 2: 1 hour", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 13, "total": "?", "unit": "miles", "answer": 52, "label": "Step 2: 1 hour"}, {"k": "equalgroups", "groups": 4, "each": 13, "total": "?"}],
        [{"k": "barbuilder", "story": "Pens cost QR 3. Pencils cost QR 1. Jassim buys 7 pens and 6 pencils. Jassim has QR 20. Is that enough money?", "target": {"mode": "equal", "groups": 7, "each": 3, "total": "?", "unit": "QR", "answer": 21, "label": "Step 1: pens", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "unit": "QR", "answer": 21, "label": "Step 1: pens"}, {"k": "equalgroups", "groups": 7, "each": 3, "total": "?"}],
        [{"k": "barbuilder", "story": "Rashid saves QR 3 every week. Mo saves QR 4 every week. How much do they save altogether in 13 weeks?", "target": {"mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": "QR", "answer": 7, "label": "Step 1: each week", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": "QR", "answer": 7, "label": "Step 1: each week"}],
        [{"k": "barbuilder", "story": "Rashid saves QR 3 a week and Mo saves QR 4 a week. A games console costs QR 343. How many weeks until they have enough?", "target": {"mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": "QR", "answer": 7, "label": "Step 1: each week", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": "QR", "answer": 7, "label": "Step 1: each week"}],
        [{"k": "barbuilder", "story": "Sticker book A: 6 pages of 5 columns and 12 rows. Book B: 8 pages of 9 columns and 16 rows. How many more stickers does B hold?", "target": {"mode": "compare", "bars": [{"label": "Book B", "value": 1152}, {"label": "Book A", "value": 360}], "diff": "?", "unit": "stickers", "answer": 792, "k": "barmodel"}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Book B", "value": 1152}, {"label": "Book A", "value": 360}], "diff": "?", "unit": "stickers", "answer": 792}, {"k": "array", "rows": 12, "cols": 5, "showTotal": True, "label": "Book A: 12 × 5"}],
        [{"k": "barbuilder", "story": "268 children need 1 bottle of water each. A pack of 6 costs QR 4. A pack of 9 costs QR 5. 1. Circle the cheaper packs. 2. Find how much cheaper.", "target": {"mode": "group", "total": 268, "each": 6, "groups": "?", "unit": "bottles", "answer": "44 r 4", "label": "Step 1: packs of 6", "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 268, "each": 6, "groups": "?", "unit": "bottles", "answer": "44 r 4", "label": "Step 1: packs of 6"}],
    ],
    "exit": [
        [{"k": "barbuilder", "story": "There are 12 candies in a bag. There are 16 bags. They eat 9 candies. How many candies are left?", "target": {"mode": "equal", "groups": 16, "each": 12, "total": "?", "unit": "candies", "answer": 192, "label": "Step 1: 16 bags", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 16, "each": 12, "total": "?", "unit": "candies", "answer": 192, "label": "Step 1: 16 bags"}],
        [{"k": "barbuilder", "story": "A school has 561 textbooks. 45 are given out. The rest go in boxes of 24. How many FULL boxes?", "target": {"mode": "partwhole", "whole": 561, "parts": [45, "?"], "unit": "books", "answer": 516, "label": "Step 1: books left", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 561, "parts": [45, "?"], "unit": "books", "answer": 516, "label": "Step 1: books left"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 7}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 23, "rows": 23}, {"k": "array", "rows": 1, "cols": 23}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}),
        ({"k": "protractor", "deg": 90, "split": 34, "protractor": True}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [34, "?"], "answer": 56}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "55", "cols": ["T", "O"]}, {"k": "areamodel", "a": 55, "b": 6, "split": "place"}),
        ({"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 4]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 100, "total": "?", "answer": 400, "unit": "cm"}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "group", "total": 300, "each": 25, "groups": "?", "answer": 12, "unit": "kg"}, {"k": "barmodel", "mode": "group", "total": 600, "each": 24, "groups": "?", "answer": 25, "unit": "kg"}),
        ({"k": "barmodel", "mode": "equal", "groups": 6, "each": 55, "total": "?", "answer": 330, "unit": "seats"}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 17, "total": "?", "answer": 136, "unit": "seats"}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 8, "rows": 5}, {"k": "barmodel", "mode": "group", "total": 400, "each": 8, "groups": "?", "answer": 50, "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [9, "?"], "answer": 7, "unit": "bags"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 12, "total": "?", "answer": 84, "unit": "candies"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 8, "total": "?", "answer": 40, "unit": "pencils"}),
        ({"k": "array", "rows": 9, "cols": 12, "showTotal": True}, {"k": "barmodel", "mode": "partwhole", "whole": 108, "parts": [85, "?"], "answer": 23, "unit": "seats"}),
        ({"k": "coins", "bills": [10, 5, 1, 1], "price": "QR 17", "total": True}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 5], "answer": 17, "unit": "QR"}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 123, "total": "?", "answer": 369, "unit": "marbles"}, {"k": "barmodel", "mode": "share", "total": 369, "groups": 9, "each": "?", "answer": 41}),
        ({"k": "equalgroups", "groups": 4, "each": 13, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 13, "total": "?", "unit": "miles", "answer": 52, "label": "Step 2: 1 hour"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "cost", "value": 27}, {"label": "Jassim has", "value": 20}], "diff": "?", "unit": "QR"}, {"k": "equalgroups", "groups": 7, "each": 3, "total": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7, "unit": "QR"}, {"k": "barmodel", "mode": "equal", "groups": 13, "each": 7, "total": "?", "answer": 91, "unit": "QR"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7, "unit": "QR"}, {"k": "multchart", "col": 7}),
        ({"k": "counters", "n": 60, "rows": 5}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Book B", "value": 1152}, {"label": "Book A", "value": 360}], "diff": "?", "answer": 792}),
        ({"k": "barmodel", "mode": "group", "total": 268, "each": 6, "groups": "?", "answer": "44 r 4", "unit": "bottles"}, {"k": "barmodel", "mode": "group", "total": 268, "each": 9, "groups": "?", "answer": "29 r 7", "unit": "bottles"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "equal", "groups": 16, "each": 12, "total": "?", "answer": 192, "unit": "candies"}, {"k": "barmodel", "mode": "partwhole", "whole": 192, "parts": [9, "?"], "answer": 183, "unit": "candies"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 561, "parts": [45, "?"], "answer": 516, "unit": "books"}, {"k": "barmodel", "mode": "group", "total": 516, "each": 24, "groups": "?", "answer": "21 r 12", "unit": "books"}),
    ],
})
