"""G5 · Order of operations.
Sources: WRM Y6 Autumn Block 2 (Four operations) Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: WRM's priority pyramid,
counter arrays, and expressions with colour-coded brackets and numbered step badges (1 = do this first).
Powers are on the pyramid (as in WRM) but not practised: CCSS 5.OA.A.1 has no exponents. Money is in dollars."""
from lessons import BOX, SBOX, choices, _gd
from defs._g5_expressions import expr, pyramid, counters, RED_C, BLUE_C, YEL_C, tokens
from defs._g5_algebra import vstack, hstack


def ops_blank(s):
    """step badges left blank under every operation (students number the order)."""
    t = tokens(s)
    return [(i, None) for i, x in enumerate(t) if x in "+−×÷"]


def Q(s, fs=40):
    """an expression for students: blank step circles under each operation and '= [box]'."""
    return expr(s, fs=fs, step_nums=ops_blank(s), blank_answer=True)


L = dict(
    id="G5_Order_of_operations", warm_h=30, check_h=48,
    tools=["counters", "multchart", "numberline", "grid"],
    grade="Grade 5",
    title="Order of operations",
    ican="I can use the order of operations: brackets first, then × and ÷, then + and −.",
    ccss="5.OA.A.1",
    wrm="WRM Year 6 · Autumn Block 2 · Step 15",
    warm_domains=["Number", "Add", "Times", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is 10 more?<p class="big">4,995 → {BOX}</p>', a="5,005", slide="What is 10 more than 4,995?"),
             high=dict(q=f'Round to the nearest whole number.<p class="big">7.48 → {BOX}</p>', a="7", slide="Round 7.48 to the nearest whole number.")),
        dict(low=dict(q=f'<p class="big">528 + 300 = {BOX}</p>', a="828", slide="528 + 300 = ___"),
             high=dict(q=f'<p class="big">3,000 − 1,275 = {BOX}</p>', a="1,725", slide="3,000 − 1,275 = ___")),
        dict(low=dict(q=f'<p class="big">6 × 9 = {BOX}</p>', a="54", slide="6 × 9 = ___"),
             high=dict(q=f'<p class="big">84 ÷ 4 = {BOX}</p>', a="21", slide="84 ÷ 4 = ___")),
        dict(low=dict(q=f'<p class="big">⅕ of 20 = {BOX}</p>', a="4", slide="⅕ of 20 = ___"),
             high=dict(q=f'<p class="big">⅔ of 18 = {BOX}</p>', a="12", slide="⅔ of 18 = ___")),
    ],
    prereq=[
        dict(q=f'Write the multiplication.<div class="vis">{counters(2, [(4, RED_C)], r=11, gap=27)}</div><p class="big">{SBOX} × {SBOX} = {SBOX}</p>', a="2 × 4 = 8", slide="2 rows of 4 counters: ___ × ___ = ___"),
        dict(q=f'Build 5 × 4. Then add 4 more.<p class="big">{SBOX}</p>', a="24", slide="5 × 4, then add 4 more. How many?"),
        dict(q=f'<p class="big">8 − 3 + 2 = {SBOX}</p>', a="7", slide="8 − 3 + 2 = ___"),
    ],
    intro=dict(
        vocab=[("operation", "+ − × or ÷"), ("priority", "do it first"), ("brackets", "( ) do this part first")],
        svg=hstack(pyramid(), vstack(expr("6 × 5 + 1", steps=True), expr("6 × (5 + 1)", steps=True), gap=12, center=False), gap=40),
        rule="Brackets first. Then × and ÷, left to right. Then + and −, left to right. Number the steps under the signs.",
        stem="The ___ has greater priority, so I do it first.",
    ),
    ido=[
        dict(prompt="Dexter has 6 bags of 5 apples. He adds 1 more apple to each bag. How many apples?",
             svg=hstack(counters(6, [(5, RED_C), (1, BLUE_C)], r=11, gap=27), expr("6 × (5 + 1)", steps=True), gap=24),
             work=f'<p class="frame">6 × (5 + 1) = {SBOX}</p>', a="36. (Not 6 × 5 + 1 = 31: that adds only 1 apple.)",
             notes="Show the counters: 6 rows, each 5 red and 1 blue. SAY: 'Each bag gets 1 more, so each bag has 5 + 1.' Write 6 × (5 + 1). 'Brackets first: 5 + 1 = 6. Then 6 × 6 = 36.' Contrast: 6 × 5 + 1 = 31 adds only ONE apple. 'The brackets change the answer.'"),
        dict(prompt="Work it out. × is higher on the pyramid than +.",
             svg=hstack(expr("2 + 5 × 2", steps=True), counters(2, [(5, RED_C)], extra=2, r=12, gap=29), gap=30),
             work=f'<p class="frame">5 × 2 = {SBOX} &nbsp; 2 + {SBOX} = {SBOX}</p>', a="5 × 2 = 10, 2 + 10 = 12",
             notes="ASK: 'Which operation has greater priority?' Point to the pyramid: × is higher than +. Circle 5 × 2 (step 1): 10. Then 2 + 10 = 12 (step 2). Watch for 2 + 5 = 7, × 2 = 14 (left to right)."),
        dict(prompt="Same numbers, different answers. Why?",
             svg=vstack(expr("8 − 2 × 3", steps=True, blank_answer=True), expr("(8 − 2) × 3", steps=True, blank_answer=True), gap=14),
             work="", a="8 − 2 × 3 = 8 − 6 = 2 · (8 − 2) × 3 = 6 × 3 = 18",
             notes="ASK: 'What is the same? What is different?' (the brackets). Top: × first, 2 × 3 = 6, 8 − 6 = 2. Bottom: brackets first, 8 − 2 = 6, 6 × 3 = 18. SAY: 'The brackets change the order, so they change the answer.' Model with 8 counters, then 3 rows of 6 counters."),
    ],
    wedo=[
        dict(prompt="Number the steps. Then work it out.", svg=Q("3 × (2 + 1)"), work="", a="Step 1: 2 + 1 = 3. Step 2: 3 × 3 = 9.",
             notes="Partner A writes 1 and 2 in the circles (brackets first). Partner B works it out: 2 + 1 = 3, then 3 × 3 = 9. Say: 'Brackets come first, so I do 2 + 1.'"),
        dict(prompt="Number the steps. Then work it out.", svg=Q("20 − 12 ÷ 4"), work="", a="Step 1: 12 ÷ 4 = 3. Step 2: 20 − 3 = 17.",
             notes="ASK: '÷ or − first?' (÷ has greater priority). 12 ÷ 4 = 3, then 20 − 3 = 17. Watch for 20 − 12 = 8, 8 ÷ 4 = 2."),
        dict(prompt="Tiny says 10 + 6 × 2 = 32. Is Tiny correct? Add brackets to make 32.",
             svg=expr("10 + 6 × 2", steps=True),
             work=f'{choices(["Yes", "No"])}<p class="frame">10 + 6 × 2 = {SBOX}</p><p class="frame">Brackets: 10 + 6 × 2 = 32</p>',
             a="No. 10 + 6 × 2 = 22. (10 + 6) × 2 = 32.",
             notes="ASK: 'Which is higher on the pyramid, + or ×?' Do 6 × 2 first: 12, then 10 + 12 = 22. Tiny worked left to right. 'Where do brackets make 32?' (10 + 6) × 2 = 16 × 2 = 32. Students draw the blue brackets."),
        dict(prompt="+ and − are on the same level. Work left to right.", svg=Q("10 − 3 + 4"), work="", a="Step 1: 10 − 3 = 7. Step 2: 7 + 4 = 11.",
             notes="SAY: '+ and − share a level. Same level: left to right.' 10 − 3 = 7, then 7 + 4 = 11. Watch for 3 + 4 = 7 first, giving 3 (thinking + always comes before −)."),
    ],
    youdo=[
        dict(stars=1, prompt="Number the steps. Then work it out.", svg=Q("4 + 3 × 5"), work="", a="3 × 5 = 15, 4 + 15 = 19"),
        dict(stars=1, prompt="Number the steps. Then work it out.", svg=Q("(4 + 3) × 5"), work="", a="4 + 3 = 7, 7 × 5 = 35"),
        dict(stars=1, prompt="Number the steps. Then work it out.", svg=Q("18 − 2 × 6"), work="", a="2 × 6 = 12, 18 − 12 = 6"),
        dict(stars=2, prompt="Which calculation matches the counters? Work it out.",
             svg=counters(4, [(1, YEL_C), (2, BLUE_C)], r=13, gap=31),
             work=f'{choices(["A: 4 × 1 + 2", "B: 4 × (1 + 2)"])}<p class="frame">= {SBOX}</p>', a="B: 4 × (1 + 2) = 12"),
        dict(stars=2, prompt="Number the steps. Then work it out.", svg=Q("24 ÷ 4 + 2 × 3", fs=36), work="", a="24 ÷ 4 = 6, 2 × 3 = 6, 6 + 6 = 12"),
        dict(stars=2, prompt="Draw brackets to make each one correct.",
             svg=vstack(expr("100 − 100 ÷ 10 = 0", fs=36), expr("3 + 2 × 4 = 20", fs=36), gap=18),
             work="", a="(100 − 100) ÷ 10 = 0 · (3 + 2) × 4 = 20"),
        dict(stars=3, prompt="Annie has 35 stickers. She gives 3 friends 7 stickers each. Write one calculation. How many are left?",
             work=f'<p class="frame">Calculation: <span class="box" style="width:44mm"></span></p><p class="frame">Annie has {SBOX} left.</p>',
             a="35 − 3 × 7 = 35 − 21 = 14"),
        dict(stars=3, prompt="Dora has $100. She is given $25 more. She buys 7 books for $5 each. Write one calculation. How much is left?",
             work=f'<p class="frame">Calculation: <span class="box" style="width:44mm"></span></p><p class="frame">Dora has ${SBOX} left.</p>',
             a="100 + 25 − 7 × 5 = 125 − 35 = $90"),
    ],
    exit=[
        dict(wide=True, prompt="Work it out: 25 + 9 × 13", svg=Q("25 + 9 × 13"), work="", a="9 × 13 = 117, 25 + 117 = 142"),
        dict(wide=True, prompt="Draw brackets to make it correct: 5 + 5 × 5 = 50", svg=expr("5 + 5 × 5 = 50", fs=40), work="", a="(5 + 5) × 5 = 50"),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 15 · Order of operations"
L["guide_url"] = "https://drive.google.com/file/d/1JPCZL5X2LERuQyFz425wCRYlgEap33wp/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A calculation with more than one operation is not always done left to right: brackets first, then × and ÷, then + and −. “Which operation has greater priority? Do that part first.”</p>
<div class="dnm"><b>Do not miss:</b> operations have a priority order, and brackets change what you do first. × and ÷ share a level; + and − share a level: on one level, work left to right.</div>
<h4>Key model</h4><p>WRM's priority pyramid (brackets, powers, × ÷, + −) with counter arrays. Orange step badges under the signs show the order: 1 first.</p>
<h4>Avoid</h4><p>Teaching “BODMAS” as a rule; treating ÷ before × or − before +. Powers are on the pyramid but not practised (not in CCSS 5.OA.A.1).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, times, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read an array as a multiplication: 2 × 4 = 8.</li><li>Build 5 × 4, then add 4: 24.</li><li>Same level, left to right: 8 − 3 + 2 = 7.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot build an array for a multiplication, stay here. Run the TA pre-teach: build 5 × 4 and add 4; then build 6 × 3 and take 3 away.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>operation</b> = a way to work something out (+ − × ÷)</li><li><b>priority</b> = do it first</li><li><b>brackets</b> = do this part first</li></ul>
<h4>Teacher words</h4><ul><li>“Which operation has greater priority?”</li><li>“Look at the pyramid. What is highest here?”</li><li>“Number the steps under the signs.”</li><li>“Do the brackets change the answer? Prove it.”</li></ul>
<h4>Routine</h4><p>Read it, number the steps (pyramid), work out step 1, rewrite the shorter calculation, solve, say why.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Dexter's apples: 6 × 5 + 1 does not match “1 more in each bag”.</li><li>Brackets: 6 × (5 + 1) = 36 and 6 × 5 + 1 = 31.</li><li>Teach the priority pyramid as the reference.</li><li>Counters: do the highest-priority part first.</li><li>Contrast: 8 − 2 × 3 and (8 − 2) × 3.</li><li>Then insert brackets and word problems.</li></ol>
<h4>Watch for</h4><ul><li><b>Left to right every time (2 + 5 × 2 = 14):</b> “Which is higher on the pyramid?”</li><li><b>Ignoring brackets:</b> “Brackets are at the top. Do inside first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A numbers the steps, partner B works them out; swap. Stem: “The ___ has greater priority, so I do it first.”</p>
<h4>Watch for</h4><ul><li><b>10 + 6 × 2 = 32 (Tiny):</b> do 6 × 2 first: 22.</li><li><b>10 − 3 + 4 = 3:</b> “+ and − share a level. Left to right: 7, then 11.”</li></ul>
<h4>If stuck</h4><p>Forced choice with the pyramid: “× or + first?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students write 1, 2 (3) in the orange circles before calculating.</p>
<h4>Skip if overloaded</h4><p>Protect: × ÷ before + −, and brackets first, proven with counters. Reduce or skip: the ★★★ word problems until the core order is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>25 + 9 × 13 = 142 (× first). Shows: applies × before +.</li><li>(5 + 5) × 5 = 50. Shows: uses brackets to control the order.</li></ul>
<h4>Show call</h4><p>Tiny: 10 + 6 × 2 = 32. “Do you agree? How do you make it correct?” (Add brackets: (10 + 6) × 2 = 32; without them = 22.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ has greater priority, so I do it first.” · “Brackets come first, so I do ___.”</p><h4>Support</h4><p>Keep a printed priority pyramid on every table. Brackets are always blue.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a place value chart and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="An array is a multiplication: rows × columns.", say="“How many rows? How many in each row?”", tier2="Build it with counters."),
    _gd(point="Build a multiplication, then add: 5 × 4 = 20, + 4 = 24.", say="“Build 5 rows of 4. Now add 4 more.”", tier2="Use real counters.", stuck="Gate: if building arrays is not secure, run the TA pre-teach."),
    _gd(point="+ and − on the same level: left to right.", watch="3 + 2 first, giving 3.", say="“Start on the left: 8 − 3.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Operations have a priority order: brackets, then × ÷, then + −. Same level: left to right.",
                       ell="Pre-teach 3 words only: operation, priority, brackets. Point to the pyramid level, then say why.",
                       student="“The ___ has greater priority, so I do it first.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the pyramid visible beside every calculation. Contrast, don't just tell: 6 × 5 + 1 = 31 beside 6 × (5 + 1) = 36.")
for p, g in zip(L["ido"], [
    _gd(point="Brackets show what to do first: each bag gets 1 more, so 6 × (5 + 1).", say="“Does 6 × 5 + 1 match the story? How many apples did he add?”", student="“Brackets come first, so I do 5 + 1.”",
        tier2="Count the blue counters: one in every row.", reveals="Why we need brackets: 36, not 31."),
    _gd(point="× has greater priority than +.", say="“Look at the pyramid. What is higher, + or ×?”", student="“The × has greater priority, so I do it first.”",
        ell="Point to the × ÷ level, then the expression.", watch="2 + 5 = 7, then × 2 = 14 (left to right)."),
    _gd(point="Same numbers, brackets change the answer: 2 and 18.", say="“What is the same? What is different?”", student="“The order changes the answer.”",
        tier2="Cover all but the current step.", watch="Getting 18 for both (ignoring the order)."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Brackets first: 2 + 1, then × 3.", student="“Brackets come first, so I do 2 + 1.”", ell="Partner A numbers, partner B works it out.", watch="3 × 2 = 6, + 1 = 7."),
    _gd(point="÷ before −: 12 ÷ 4 = 3, then 20 − 3.", say="“÷ or − first?”", watch="20 − 12 = 8, 8 ÷ 4 = 2."),
    _gd(point="Spot the left-to-right error and fix it with brackets.", say="“Do you agree with Tiny? How can we make 32?”", student="“Tiny is wrong. 6 × 2 is first, so it is 22.”",
        reveals="Uses brackets to control the order.", tier2="Counters: 10 blue and 6 × 2 red, then (10 + 6) × 2."),
    _gd(point="+ and − share a level: left to right.", say="“Same level: left to right.”", watch="10 − 7 = 3 (doing + first, from BODMAS).", stuck="Use a number line: start at 10, back 3, on 4."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ × before +.", watch="4 + 3 = 7, × 5 = 35."),
    _gd(point="★ Brackets first.", reveals="Compare with ★1: same numbers, brackets change the answer."),
    _gd(point="★ × before −.", watch="18 − 2 = 16, × 6 = 96."),
    _gd(point="★★ Match counters to a calculation with brackets.", say="“How many in each row? How many rows?”", watch="Choosing 4 × 1 + 2 = 6."),
    _gd(point="★★ Two operations on the same level (÷ and ×), then +.", watch="Working left to right: 24 ÷ 4 = 6, 6 + 2 = 8, 8 × 3 = 24."),
    _gd(point="★★ Insert brackets to make the calculation correct.", say="“Where do brackets make it true? Work it out to check.”", watch="Putting brackets anywhere without checking."),
    _gd(point="★★★ Write one calculation for a story: 35 − 3 × 7.", student="“I do 3 × 7 first because it has greater priority.”", watch="Writing 35 − 3 × 7 but working it left to right (224).", tier2="Skip if overloaded."),
    _gd(point="★★★ Write one calculation with three operations: 100 + 25 − 7 × 5.", watch="125 − 7 = 118, × 5 (left to right).", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="× first: 9 × 13 = 117, then + 25 = 142.", reveals="Applies × before +. Students who write 442 worked left to right."),
    _gd(point="Brackets control the order: (5 + 5) × 5 = 50.", reveals="Uses brackets to control the order."),
]): p["guide"] = g
