"""G5 · Order of operations.
Sources: WRM Y6 Autumn Block 2 (Four operations) Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: WRM's priority pyramid,
counter arrays, and expressions with color-coded parentheses and numbered step badges (1 = do this first).
Powers are on the pyramid (as in WRM) but not practiced: CCSS 5.OA.A.1 has no exponents. Money is Qatari riyals (QR)."""
from lessons import BOX, SBOX, choices
from defs._yb18 import gd as _gd
from defs._g5_expressions import expr, pyramid, counters, RED_C, BLUE_C, YEL_C, tokens
from defs._g5_algebra import vstack, hstack


def ops_blank(s):
    """step badges left blank under every operation (students number the order)."""
    t = tokens(s)
    return [(i, None) for i, x in enumerate(t) if x in "+−×÷"]


def _w(sv):
    """mark a picture as write-in (students draw parentheses or number steps on it)."""
    return sv if "data-write" in sv[:80] else sv.replace("<svg ", '<svg data-write="1" ', 1)


def Q(s, fs=40):
    """an expression for students: blank step circles under each operation and '= [box]'."""
    return expr(s, fs=fs, step_nums=ops_blank(s), blank_answer=True)


L = dict(
    id="G5_Order_of_operations", warm_h=30, check_h=48,
    tools=["counters", "multchart", "numberline", "grid"],
    grade="Grade 5",
    title="Order of operations",
    ican="I can use the order of operations: parentheses first, then × and ÷, then + and −.",
    ccss="5.OA.A.1",
    wrm="WRM Year 6 · Autumn Block 2 · Step 15",
    warm_domains=["Number", "Add", "Measurement", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is 10 more?<p class="big">4,995 → {BOX}</p>', a="5,005", slide="What is 10 more than 4,995?"),
             high=dict(q=f'Round to the nearest whole number.<p class="big">7.48 → {BOX}</p>', a="7", slide="Round 7.48 to the nearest whole number.")),
        dict(low=dict(q=f'<p class="big">5,280 + 1,340 = {BOX}</p>', a="6,620", slide="5,280 + 1,340 = ___"),
             high=dict(q=f'<p class="big">3,000 − 1,275 = {BOX}</p>', a="1,725", slide="3,000 − 1,275 = ___")),
        dict(low=dict(q=f'<p class="big">6 m = {BOX} cm</p>', a="600", slide="6 m = ___ cm"),
             high=dict(q=f'<p class="big">2 km 80 m = {BOX} m</p>', a="2,080", slide="2 km 80 m = ___ m")),
        dict(low=dict(q=f'<p class="big">⅕ of 20 = {BOX}</p>', a="4", slide="⅕ of 20 = ___"),
             high=dict(q=f'<p class="big">⅔ of 18 = {BOX}</p>', a="12", slide="⅔ of 18 = ___")),
    ],
    prereq=[
        dict(q=f'Write the multiplication.<div class="vis">{counters(2, [(4, RED_C)], r=11, gap=27)}</div><p class="big">{SBOX} × {SBOX} = {SBOX}</p>', a="2 × 4 = 8", slide="2 rows of 4 counters: ___ × ___ = ___"),
        dict(q=f'Build 5 × 4. Then add 4 more.<p class="big">{SBOX}</p>', a="24", slide="5 × 4, then add 4 more. How many?"),
        dict(q=f'<p class="big">8 − 3 + 2 = {SBOX}</p>', a="7", slide="8 − 3 + 2 = ___"),
    ],
    intro=dict(
        vocab=[("operation", "+ − × or ÷"), ("priority", "do it first"), ("parentheses", "( ) do this part first")],
        svg=hstack(pyramid(), vstack(expr("6 × 5 + 1", steps=True), expr("6 × (5 + 1)", steps=True), gap=12, center=False), gap=40),
        rule="Parentheses first. Then × and ÷, left to right. Then + and −, left to right. Number the steps under the signs.",
        stem="The ___ has greater priority, so I do it first.",
    ),
    ido=[
        dict(prompt="Dexter has 6 bags of 5 apples. Dexter adds 1 more apple to each bag. How many apples?",
             svg=hstack(counters(6, [(5, RED_C), (1, BLUE_C)], r=11, gap=27), expr("6 × (5 + 1)", steps=True), gap=24),
             work=f'<p class="frame">6 × (5 + 1) = {SBOX}</p>', a="36. (Not 6 × 5 + 1 = 31: that adds only 1 apple.)",
             notes="Show the counters: 6 rows, each 5 red and 1 blue. SAY: 'Each bag gets 1 more, so each bag has 5 + 1.' Write 6 × (5 + 1). 'Parentheses first: 5 + 1 = 6. Then 6 × 6 = 36.' Contrast: 6 × 5 + 1 = 31 adds only ONE apple. 'The parentheses change the answer.'"),
        dict(prompt="Work it out. × is higher on the pyramid than +.",
             svg=hstack(expr("2 + 5 × 2", steps=True), counters(2, [(5, RED_C)], extra=2, r=12, gap=29), gap=30),
             work=f'<p class="frame">5 × 2 = {SBOX} &nbsp; 2 + {SBOX} = {SBOX}</p>', a="5 × 2 = 10, 2 + 10 = 12",
             notes="ASK: 'Which operation has greater priority?' Point to the pyramid: × is higher than +. Circle 5 × 2 (step 1): 10. Then 2 + 10 = 12 (step 2). Watch for 2 + 5 = 7, × 2 = 14 (left to right)."),
        dict(prompt="Same numbers, different answers. Why?",
             svg=vstack(expr("8 − 2 × 3", steps=True, blank_answer=True), expr("(8 − 2) × 3", steps=True, blank_answer=True), gap=14),
             work="", a="8 − 2 × 3 = 8 − 6 = 2 · (8 − 2) × 3 = 6 × 3 = 18",
             notes="ASK: 'What is the same? What is different?' (the parentheses). Top: × first, 2 × 3 = 6, 8 − 6 = 2. Bottom: parentheses first, 8 − 2 = 6, 6 × 3 = 18. SAY: 'The parentheses change the order, so they change the answer.' Model with 8 counters, then 3 rows of 6 counters."),
    ],
    wedo=[
        dict(prompt="Number the steps. Then work it out.", svg=Q("3 × (2 + 1)"), work="", a="Step 1: 2 + 1 = 3. Step 2: 3 × 3 = 9.",
             notes="Partner A writes 1 and 2 in the circles (parentheses first). Partner B works it out: 2 + 1 = 3, then 3 × 3 = 9. Say: 'Parentheses come first, so I do 2 + 1.'"),
        dict(prompt="Number the steps. Then work it out.", svg=Q("20 − 12 ÷ 4"), work="", a="Step 1: 12 ÷ 4 = 3. Step 2: 20 − 3 = 17.",
             notes="ASK: '÷ or − first?' (÷ has greater priority). 12 ÷ 4 = 3, then 20 − 3 = 17. Watch for 20 − 12 = 8, 8 ÷ 4 = 2."),
        dict(prompt="Tiny says 10 + 6 × 2 = 32. Is Tiny correct? Add parentheses to make 32.",
             svg=_w(expr("10 + 6 × 2", step_nums=ops_blank("10 + 6 × 2"))),
             work=f'{choices(["Yes", "No"])}<p class="frame">10 + 6 × 2 = {SBOX}</p><p class="frame">Parentheses: 10 + 6 × 2 = 32</p>',
             a="No. 10 + 6 × 2 = 22. (10 + 6) × 2 = 32.",
             notes="ASK: 'Which is higher on the pyramid, + or ×?' Do 6 × 2 first: 12, then 10 + 12 = 22. Tiny worked left to right. 'Where do parentheses make 32?' (10 + 6) × 2 = 16 × 2 = 32. Students draw the blue parentheses."),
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
        dict(stars=2, prompt="Draw parentheses to make each one correct.",
             svg=_w(vstack(expr("100 − 100 ÷ 10 = 0", fs=36), expr("3 + 2 × 4 = 20", fs=36), gap=18)),
             work="", a="(100 − 100) ÷ 10 = 0 · (3 + 2) × 4 = 20"),
        dict(stars=3, prompt="Annie has 35 stickers. Annie gives 3 friends 7 stickers each. Write one calculation. How many are left?",
             work=f'<p class="frame">Calculation: <span class="box" style="width:44mm"></span></p><p class="frame">Annie has {SBOX} left.</p>',
             a="35 − 3 × 7 = 35 − 21 = 14"),
        dict(stars=3, prompt="Dora has QR 100. Dora is given QR 25 more. Then Dora buys 7 books for QR 5 each. Write one calculation. How much is left?",
             work=f'<p class="frame">Calculation: <span class="box" style="width:44mm"></span></p><p class="frame">Dora has ${SBOX} left.</p>',
             a="100 + 25 − 7 × 5 = 125 − 35 = QR 90"),
    ],
    exit=[
        dict(wide=True, prompt="Work it out: 25 + 9 × 13", svg=Q("25 + 9 × 13"), work="", a="9 × 13 = 117, 25 + 117 = 142"),
        dict(wide=True, prompt="Draw parentheses to make it correct: 5 + 5 × 5 = 50", svg=_w(expr("5 + 5 × 5 = 50", fs=40)), work="", a="(5 + 5) × 5 = 50"),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 15 · Order of operations"
L["guide_url"] = "https://drive.google.com/file/d/1JPCZL5X2LERuQyFz425wCRYlgEap33wp/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A calculation with more than one operation is not always done left to right: parentheses first, then × and ÷, then + and −. “Which operation has greater priority? Do that part first.”</p>
<div class="dnm"><b>Do not miss:</b> operations have a priority order, and parentheses change what you do first. × and ÷ share a level; + and − share a level: on one level, work left to right.</div>
<h4>Key model</h4><p>WRM's priority pyramid (parentheses, powers, × ÷, + −) with counter arrays. Orange step badges under the signs show the order: 1 first.</p>
<h4>Avoid</h4><p>Teaching “BODMAS” as a rule; treating ÷ before × or − before +. Powers are on the pyramid but not practiced (not in CCSS 5.OA.A.1).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, measurement, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read an array as a multiplication: 2 × 4 = 8.</li><li>Build 5 × 4, then add 4: 24.</li><li>Same level, left to right: 8 − 3 + 2 = 7.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot build an array for a multiplication, stay here. Run the instructional assistant pre-teach: build 5 × 4 and add 4; then build 6 × 3 and take 3 away.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>operation</b> = a way to work something out (+ − × ÷)</li><li><b>priority</b> = do it first</li><li><b>parentheses</b> = do this part first</li></ul>
<h4>Teacher words</h4><ul><li>“Which operation has greater priority?”</li><li>“Look at the pyramid. What is highest here?”</li><li>“Number the steps under the signs.”</li><li>“Do the parentheses change the answer? Prove it.”</li></ul>
<h4>Routine</h4><p>Read it, number the steps (pyramid), work out step 1, rewrite the shorter calculation, solve, say why.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Dexter's apples: 6 × 5 + 1 does not match “1 more in each bag”.</li><li>Parentheses: 6 × (5 + 1) = 36 and 6 × 5 + 1 = 31.</li><li>Teach the priority pyramid as the reference.</li><li>Counters: do the highest-priority part first.</li><li>Contrast: 8 − 2 × 3 and (8 − 2) × 3.</li><li>Then insert parentheses and word problems.</li></ol>
<h4>Watch for</h4><ul><li><b>Left to right every time (2 + 5 × 2 = 14):</b> “Which is higher on the pyramid?”</li><li><b>Ignoring parentheses:</b> “Parentheses are at the top. Do inside first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A numbers the steps, partner B works them out; swap. Stem: “The ___ has greater priority, so I do it first.”</p>
<h4>Watch for</h4><ul><li><b>10 + 6 × 2 = 32 (Tiny):</b> do 6 × 2 first: 22.</li><li><b>10 − 3 + 4 = 3:</b> “+ and − share a level. Left to right: 7, then 11.”</li></ul>
<h4>If stuck</h4><p>Forced choice with the pyramid: “× or + first?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students write 1, 2 (3) in the orange circles before calculating.</p>
<h4>Skip if overloaded</h4><p>Protect: × ÷ before + −, and parentheses first, proven with counters. Reduce or skip: the ★★★ word problems until the core order is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>25 + 9 × 13 = 142 (× first). Shows: applies × before +.</li><li>(5 + 5) × 5 = 50. Shows: uses parentheses to control the order.</li></ul>
<h4>Show call</h4><p>Tiny: 4 + 6 × 3 = 30. “Do you agree? How do you make it correct?” (Add parentheses: (4 + 6) × 3 = 30; without them = 22.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ has greater priority, so I do it first.” · “Parentheses come first, so I do ___.”</p><h4>Support</h4><p>Keep a printed priority pyramid on every table. Parentheses are always blue.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a place value chart and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="An array is a multiplication: rows × columns.", say="“How many rows? How many in each row?”",
        ell="Pre-teach “row” with a gesture: hand sweeps left to right. Frame: “2 rows of 4 is 2 × 4.”",
        tier2="Build it with counters.",
        watch="Writing 2 + 4 = 6. Say: “Rows of the same amount. That is ×.”"),
    _gd(point="Build a multiplication, then add: 5 × 4 = 20, + 4 = 24.", say="“Build 5 rows of 4. Now add 4 more.”",
        ell="Pre-teach “build” and “more”. Frame: “5 × 4 is 20, and 4 more is 24.”",
        tier2="Use real counters.",
        watch="Writing 5 × 8 = 40 (adding the 4 to the 4 first). Say: “Build first. Then add.”",
        stuck="Gate: if building arrays is not secure, run the instructional assistant pre-teach."),
    _gd(point="+ and − on the same level: left to right.", say="“Start on the left: 8 − 3.”",
        ell="Gesture: finger moves left to right along the line. Choral: “Same level, left to right.”",
        tier2="Number line: start at 8, back 3, on 2.",
        watch="3 + 2 first, giving 3. Say: “Same level. Start on the left.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Operations have a priority order: parentheses, then × ÷, then + −. Same level: left to right.",
                       ell="Pre-teach 3 words only: operation, priority, parentheses. Point to the pyramid level, then say why.",
                       student="“The ___ has greater priority, so I do it first.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the pyramid visible beside every calculation. Contrast, don't just tell: 6 × 5 + 1 = 31 beside 6 × (5 + 1) = 36.")
for p, g in zip(L["ido"], [
    _gd(point="Parentheses show what to do first: each bag gets 1 more, so 6 × (5 + 1).", say="“Does 6 × 5 + 1 match the story? How many apples did Dexter add?”", student="“Parentheses come first, so I do 5 + 1.”",
        ell="Pre-teach “each bag”. Point to every row as you say “each”.",
        tier2="Count the blue counters: one in every row.",
        watch="Writing 6 × 5 + 1 = 31. Say: “That adds 1 apple. How many blue counters are there?”",
        reveals="Why we need parentheses: 36, not 31."),
    _gd(point="× has greater priority than +.", say="“Look at the pyramid. What is higher, + or ×?”", student="“The × has greater priority, so I do it first.”",
        ell="Point to the × ÷ level, then the expression.",
        tier2="Counters: 2 rows of 5, then 2 extra. Count the total.",
        watch="2 + 5 = 7, then × 2 = 14 (left to right)."),
    _gd(point="Same numbers, parentheses change the answer: 2 and 18.", say="“What is the same? What is different?”", student="“The order changes the answer.”",
        ell="Frame: “The same is ___. The different thing is ___.” Point to the parentheses.",
        tier2="Cover all but the current step.", watch="Getting 18 for both (ignoring the order). Say: “No parentheses on top. What goes first?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Parentheses first: 2 + 1, then × 3.", student="“Parentheses come first, so I do 2 + 1.”", ell="Partner A numbers, partner B works it out.",
        tier2="Counters: 3 rows of (2 + 1).",
        watch="3 × 2 = 6, + 1 = 7. Say: “Parentheses are at the top of the pyramid.”"),
    _gd(point="÷ before −: 12 ÷ 4 = 3, then 20 − 3.", say="“÷ or − first?”",
        ell="Point to ÷ on the pyramid and say “divide is higher”. Frame: “The ÷ has greater priority.”",
        tier2="Ring 12 ÷ 4 and write 3 under it before the next step.",
        watch="20 − 12 = 8, 8 ÷ 4 = 2."),
    _gd(point="Spot the left-to-right error and fix it with parentheses.", say="“Do you agree with Tiny? How can we make 32?”", student="“Tiny is wrong. 6 × 2 is first, so it is 22.”",
        ell="Frame: “Tiny is wrong because ___ is first.” Partners rehearse.",
        watch="Agreeing with Tiny (working left to right too). Say: “Check the pyramid. + or × first?”",
        reveals="Uses parentheses to control the order.", tier2="Counters: 10 blue and 6 × 2 red, then (10 + 6) × 2."),
    _gd(point="+ and − share a level: left to right.", say="“Same level: left to right.”",
        ell="Gesture: finger sweeps left to right. Frame: “+ and − are on the same level, so I go left to right.”",
        tier2="Point to the + − level on the pyramid: both signs are on one step.",
        watch="10 − 7 = 3 (doing + first, from BODMAS).", stuck="Use a number line: start at 10, back 3, on 4."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ × before +.",
        steps="1. Find the highest operation on the pyramid: ×. 2. Write 1 under ×, 2 under +. 3. Step 1: 3 × 5 = 15. 4. Step 2: 4 + 15 = 19.",
        tell="“Number the steps before you work it out. Look out: × goes first, not left to right.”",
        ell="Frame: “The × has greater priority, so I do it first.”",
        tier2="Pyramid beside the question. Ring 3 × 5 first.",
        watch="4 + 3 = 7, × 5 = 35. Say: “Which is higher on the pyramid?”"),
    _gd(point="★ Parentheses first.",
        steps="1. Parentheses first: write 1 under the +. 2. Step 1: 4 + 3 = 7. 3. Step 2: 7 × 5 = 35.",
        tell="“Look for parentheses first. They are the top of the pyramid.”",
        ell="Frame: “Parentheses come first, so I do 4 + 3.”",
        tier2="Counters: 5 rows of 7.",
        watch="Doing 3 × 5 first (19, the ★1 answer). Say: “What is new here? The parentheses.”",
        reveals="Compare with ★1: same numbers, parentheses change the answer."),
    _gd(point="★ × before −.",
        steps="1. Number the steps: × is 1, − is 2. 2. Step 1: 2 × 6 = 12. 3. Step 2: 18 − 12 = 6.",
        tell="“Find the × first. The − waits.”",
        ell="Point to “−” and say “wait”, point to “×” and say “first”.",
        tier2="Cover 18 − with a card until 2 × 6 is done.",
        watch="18 − 2 = 16, × 6 = 96. Say: “Which is higher, − or ×?”"),
    _gd(point="★★ Match counters to a calculation with parentheses.",
        steps="1. Count the rows: 4. 2. Count each row: 1 yellow + 2 blue = 3. 3. So 4 × (1 + 2). 4. Work it out: 4 × 3 = 12.",
        tell="“Look at one row first. What is in each row?”",
        ell="Pre-teach “matches”. Frame: “Each row has 1 + 2, so it is 4 × (1 + 2).”",
        tier2="Count all the counters: 12. Then test A (6) and B (12).",
        say="“How many in each row? How many rows?”", watch="Choosing 4 × 1 + 2 = 6. Say: “Count the counters. Are there 6?”"),
    _gd(point="★★ Two operations on the same level (÷ and ×), then +.",
        steps="1. Number ÷ and × first (same level, left to right): 24 ÷ 4 = 6, then 2 × 3 = 6. 2. Then + last: 6 + 6 = 12.",
        tell="“There are two top-level operations. Do both before the +.”",
        ell="Frame: “The ÷ and × have greater priority, so I do them first.”",
        tier2="Ring 24 ÷ 4 and 2 × 3 in two colors. Write each answer under it.",
        watch="Working left to right: 24 ÷ 4 = 6, 6 + 2 = 8, 8 × 3 = 24."),
    _gd(point="★★ Insert parentheses to make the calculation correct.",
        steps="1. Work it out with no parentheses. 2. Try parentheses around two numbers. 3. Work it out again. 4. Keep the parentheses that make it true.",
        tell="“Try, then check. Look out: parentheses go round the part you want first.”",
        ell="Frame: “I put parentheses around ___ so it is ___.”",
        tier2="Forced choice: “Parentheses around 3 + 2, or round 2 × 4?” Then check.",
        say="“Where do parentheses make it true? Work it out to check.”", watch="Putting parentheses anywhere without checking."),
    _gd(point="★★★ Write one calculation for a story: 35 − 3 × 7.",
        steps="1. Start with 35 stickers. 2. 3 friends get 7 each: 3 × 7. 3. Take it away: 35 − 3 × 7. 4. × first: 21. Then 35 − 21 = 14.",
        tell="“Find the start number and the groups. Look out: “each” means ×.”",
        ell="Pre-teach “stickers”, “gives”, “each”. Act it out: hand 7 to each of 3 students.",
        student="“I do 3 × 7 first because it has greater priority.”", watch="Writing 35 − 3 × 7 but working it left to right (224).", tier2="Skip if overloaded."),
    _gd(point="★★★ Write one calculation with three operations: 100 + 25 − 7 × 5.",
        steps="1. Start: 100. 2. Given more: + 25. 3. Books: 7 × 5. 4. One calculation: 100 + 25 − 7 × 5. 5. × first: 35. Then 125 − 35 = 90.",
        tell="“Write the story in order, then use the pyramid. Look out: the books cost 7 × 5.”",
        ell="Pre-teach “given” (+) and “buys” (−). Underline each in the story.",
        watch="125 − 7 = 118, × 5 (left to right).", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="× first: 9 × 13 = 117, then + 25 = 142.",
        ell="Point to the pyramid once: “Which is higher?”",
        tier2="Allow a times table square, or 9 × 13 as 9 × 10 + 9 × 3.",
        watch="25 + 9 = 34 first. Note who works left to right.",
        reveals="Applies × before +. Students who write 442 worked left to right."),
    _gd(point="Parentheses control the order: (5 + 5) × 5 = 50.",
        ell="Read “make it correct” aloud once.",
        tier2="Remind: “Try parentheses, then check.”",
        watch="Parentheses around 5 × 5 (gives 30). Note who does not check.",
        reveals="Uses parentheses to control the order."),
]): p["guide"] = g


# ---------- Year build yb31 (24 Nov): 4-box spaced warm-up, student line, intro / steps / tools on every note,
# Qatari money, multi-step problems with grid paper (work=True), CCSS test formats (true / false, a) b) c) d),
# 45 ÷ (17 − 8), insert parentheses in 35 − 27 ÷ 2 = 4) ----------
from defs._yb31 import upgrade, finish, done, calc, Wm, wq, vis, big, mc, tf_line, ARR, MC, NL, CNT

L["prereq"][0].update(q=f'Circle the calculation for the counters.<div class="vis">{counters(2, [(4, RED_C)], r=13, gap=31)}</div>{choices(["2 + 4", "2 × 4", "4 − 2"])}',
                      a="2 × 4 (2 rows of 4 = 8)", slide="2 rows of 4 counters. Which calculation: 2 + 4, 2 × 4 or 4 − 2?")
L["prereq"][2].update(q=f'<p class="big">8 − 3 + 2 =</p>', calc=True)
# ★ 18 − 2 × 6 becomes a true / false equation (test format); ★★ 24 ÷ 4 + 2 × 3 becomes 45 ÷ (17 − 8) (CCSS test item)
L["youdo"][2] = dict(stars=1, prompt="Is it true or false? Circle.", work=tf_line("18 − 2 × 6 = 96"),
                     a="False. × first: 2 × 6 = 12, 18 − 12 = 6.")
L["youdo"][3]["work"] = mc(["4 × 1 + 2", "4 × (1 + 2)", "4 + 1 + 2"]) + f'<p class="frame">= {SBOX}</p>'
L["youdo"][3]["a"] = "b) 4 × (1 + 2) = 12"
L["youdo"][4] = dict(stars=2, prompt="Number the steps. Then work it out.", svg=Q("45 ÷ (17 − 8)"), work="",
                     a="17 − 8 = 9, 45 ÷ 9 = 5")
L["youdo"][5] = dict(stars=2, prompt="Draw parentheses to make each one correct.",
                     svg=_w(vstack(expr("35 − 27 ÷ 2 = 4", fs=36), expr("3 + 2 × 4 = 20", fs=36), gap=18)),
                     work="", a="(35 − 27) ÷ 2 = 4 · (3 + 2) × 4 = 20")
L["youdo"][6].update(prompt="Annie has 35 stickers. Annie gives 3 friends 7 stickers each. "
                     "Write one calculation. How many stickers are left?", work=True)
L["youdo"][7].update(prompt="Dora has QR 100. Dora gets QR 25 more. Dora buys 7 books. Each book costs QR 5. "
                     "Write one calculation. How much money is left?", work=True, a="100 + 25 − 7 × 5 = 125 − 35 = QR 90")

WARM4 = [
    Wm(big("9 × 7 ="), "63", "9 × 7 = ___", "Multiply", "fluency", calc=True),
    Wm(f'Circle all the factors of 12.{mc(["3", "5", "6", "8"], letters=False)}', "3 and 6", "Circle all the factors of 12: 3, 5, 6, 8.", "Factors", "last week"),
    Wm(big("3,000 − 1,275 ="), "1,725", "3,000 − 1,275 = ___", "Subtract", "last month", calc=True),
    Wm(big("2 km 80 m = {B} m"), "2,080", "2 km 80 m = ___ m", "Measurement", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we match counters to a calculation.", steps=["Count the rows: 2.", "Count in each row: 4.", "2 rows of 4 is 2 × 4.", "Circle 2 × 4."],
             tools=[ARR(2, 4)]),
        dict(intro="In this problem we build 5 × 4, then add 4 more.", steps=["Build 5 rows of 4: 20.", "Add 4 more counters.", "Count: 24."],
             tools=[ARR(5, 4), CNT(24)]),
        dict(intro="In this problem + and − are on the same level.", steps=["Start on the left: 8 − 3 = 5.", "Then 5 + 2 = 7."],
             tools=[NL(0, 10)]),
    ],
    "ido": [
        dict(intro="In this problem Dexter adds 1 apple to each bag.", steps=["Each bag has 5 + 1.", "Parentheses first: 5 + 1 = 6.", "Then 6 × 6 = 36."],
             tools=[ARR(6, 6)]),
        dict(intro="In this problem × and + are in one calculation.", steps=["× is higher on the pyramid.", "Step 1: 5 × 2 = 10.", "Step 2: 2 + 10 = 12."],
             tools=[ARR(2, 5), CNT(12)]),
        dict(intro="In this problem the same numbers give different answers.", steps=["Top: × first. 2 × 3 = 6. 8 − 6 = 2.", "Bottom: parentheses first. 8 − 2 = 6. 6 × 3 = 18."],
             tools=[ARR(3, 6)]),
    ],
    "wedo": [
        dict(intro="In this problem we number the steps with parentheses.", steps=["Parentheses first: write 1 under +.", "2 + 1 = 3.", "Then 3 × 3 = 9."], tools=[ARR(3, 3)]),
        dict(intro="In this problem ÷ and − are in one calculation.", steps=["÷ is higher: write 1 under ÷.", "12 ÷ 4 = 3.", "Then 20 − 3 = 17."], tools=[NL(0, 20)]),
        dict(intro="In this problem we check Tiny's answer.", steps=["× first: 6 × 2 = 12.", "10 + 12 = 22, not 32.", "Parentheses: (10 + 6) × 2 = 32."], tools=[ARR(2, 16)]),
        dict(intro="In this problem + and − are on one level.", steps=["Same level: left to right.", "10 − 3 = 7.", "7 + 4 = 11."], tools=[NL(0, 12)]),
    ],
    "youdo": [
        dict(intro="In this problem we do × before +.", tools=[ARR(3, 5)]),
        dict(intro="In this problem the parentheses come first.", tools=[ARR(5, 7)]),
        dict(intro="In this problem we check if the equation is true.", point="★ True or false: × before −, so 18 − 2 × 6 = 6, not 96.",
             steps="1. Number the steps: × is 1, − is 2. 2. 2 × 6 = 12. 3. 18 − 12 = 6. 4. 6 is not 96: circle False.",
             tell="“Work it out first. Then compare with the answer given.”", ell="Frame: “It is false because ___ comes first.”",
             tier2="Cover 18 − with a card until 2 × 6 is done.",
             watch="Circling True (18 − 2 = 16, 16 × 6 = 96, left to right). Response: “Which is higher on the pyramid, − or ×?”",
             tools=[ARR(2, 6)]),
        dict(intro="In this problem we match counters to a calculation.", tools=[ARR(4, 3)]),
        dict(intro="In this problem the parentheses hold a subtraction.", point="★★ Parentheses first: 17 − 8 = 9, then 45 ÷ 9 = 5.",
             steps="1. Write 1 under −, 2 under ÷. 2. Step 1: 17 − 8 = 9. 3. Step 2: 45 ÷ 9 = 5.",
             tell="“Look for parentheses first. The ÷ waits.”", ell="Frame: “Parentheses come first, so I do 17 − 8.”",
             tier2="Multiplication chart: find 45 in the 9 column.",
             watch="45 ÷ 17 first, or ignoring parentheses: 45 ÷ 17 does not work. Response: “Parentheses are at the top of the pyramid.”",
             tools=[MC(9)]),
        dict(intro="In this problem we draw parentheses to make it true.", point="★★ Parentheses change the order: (35 − 27) ÷ 2 = 8 ÷ 2 = 4; (3 + 2) × 4 = 20.",
             steps="1. Work it out with no parentheses. 2. Try parentheses around two numbers. 3. Work it out again. 4. Keep the parentheses that make it true.",
             tell="“Try, then check. Parentheses go round the part you want first.”", ell="Frame: “I put parentheses around ___ so it is ___.”",
             tier2="Forced choice: “Parentheses around 35 − 27, or round 27 ÷ 2?” Then check.",
             watch="Parentheses around 27 ÷ 2 (not a whole number). Response: “Work it out. Is it 4?”"),
        dict(intro="In this problem Annie gives stickers to friends.", tools=[ARR(3, 7)]),
        dict(intro="In this problem Dora spends riyals on books.",
             steps="1. Start: QR 100. 2. Gets more: + 25. 3. Books: 7 × 5. 4. One calculation: 100 + 25 − 7 × 5. 5. × first: 35. 6. 125 − 35 = QR 90.",
             tell="“Write the story in order. Then use the pyramid. The books cost 7 × 5.”",
             ell="Pre-teach “gets” (+) and “buys” (−). Underline each in the story.",
             watch="125 − 7 = 118, then × 5 (left to right). Response: “Which is higher on the pyramid?”",
             tier2="Riyal notes: QR 100 and QR 25, then take away 7 notes of QR 5.", tools=[ARR(7, 5)]),
    ],
    "exit": [
        dict(intro="In this problem we work out 25 + 9 × 13.", steps=["× first: 9 × 13 = 117.", "Then 25 + 117 = 142."]),
        dict(intro="In this problem we draw parentheses to make 50.", steps=["Try (5 + 5) × 5.", "10 × 5 = 50. True."]),
    ],
}, WARM4, "In this lesson we will use the order of operations. Parentheses first, then × and ÷, then + and −.",
   "Multiplication chart for box 1; factor pairs with counters for box 2; grid paper for box 3; 1 km = 1,000 m card for box 4.",
   learn=dict(intro="In this part we learn 3 words: operation, priority, parentheses.",
              point="Operations have a priority order: parentheses, then × and ÷, then + and −. The order changes the answer, so we agree on one order."))
L["youdo"][7]["guide"] = L["youdo"][7]["guide"].replace("$", "QR ")
done(L)
# keep the CCSS test items on the main sheet: the first ★ / ★★ stay, the rest move from the end
_y = L["youdo"]
_y[4]["stars"], _y[2]["stars"] = 1, 2
L["youdo"] = [_y[0], _y[4], _y[1], _y[5], _y[2], _y[3], _y[6], _y[7]]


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


A_ = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
NLJ = lambda f, t, jumps: {"k": "numberline", "from": f, "to": t, "step": 1, "labels": "all" if t - f <= 25 else [f, t], "jumps": jumps}
_add_support(L, {
    "prereq": [
        _S(["Put out 2 rows of 4 counters.", "Count the rows, then the counters in a row.", "2 rows of 4: 2 × 4 = 8."], ["Draw the 2 rows.", "Ring each row of 4."],
           "“Equal rows are ×. 2 rows of 4 is 2 × 4.”", [A_(2, 4)]),
        _S(["Build 5 rows of 4 counters: 20.", "Put 4 more counters beside them.", "Count: 24."], ["Draw the 5 by 4 array.", "Draw 4 more dots: 20 + 4 = 24."],
           "“Build the × first. Then add.”", [A_(5, 4), {"k": "counters", "n": 24, "rows": 4}]),
        _S(["Put 8 counters in a line.", "Take 3 away: 5.", "Add 2: 7."], ["Number line 0 to 10.", "Start at 8, jump back 3, then on 2."],
           "“+ and − are on one level: left to right.”", [NLJ(0, 10, [[8, 5, "− 3"], [5, 7, "+ 2"]])]),
    ],
    "ido": [
        _S(["Make 6 bags: 5 red counters in each.", "Put 1 blue counter in each bag.", "Each bag has 5 + 1 = 6. 6 bags of 6: 36."], ["Draw 6 rows of 5 red dots and 1 blue dot.", "6 × 6 = 36, not 31."],
           "“Each bag gets 1 more, so the parentheses hold 5 + 1.”", [A_(6, 6), A_(6, 5)]),
        _S(["Make 2 rows of 5 counters: 10.", "Put 2 more counters next to them.", "Count: 12."], ["Draw 2 rows of 5 dots and 2 dots.", "2 + 10 = 12."],
           "“The × part is the rows. We build it first.”", [A_(2, 5), {"k": "counters", "n": 12, "rows": 6}]),
        _S(["Top: 8 counters. Take away 2 rows of 3: 2 left.", "Bottom: 8 counters, take 2 away: 6. Make 3 groups of 6: 18."], ["Draw both: 8 − 6 = 2 and 6 × 3 = 18.", "Circle the first step in each."],
           "“Parentheses change what we do first, so the answer changes.”", [A_(2, 3), A_(3, 6)]),
    ],
    "wedo": [
        _S(["Make 3 rows. Put 2 red and 1 blue counter in each.", "Each row is 2 + 1 = 3.", "3 rows of 3: 9."], ["Draw 3 rows of 2 + 1.", "3 × 3 = 9."],
           "“Parentheses first: each row has 2 + 1.”", [A_(3, 3)]),
        _S(["Take 12 counters. Share them into 4 groups: 3 each.", "Start with 20 counters. Take away 3: 17."], ["Bar of 12 in 4 parts: 3.", "Number line: 20 back 3 to 17."],
           "“÷ is higher than −. Do 12 ÷ 4 first.”", [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, NLJ(10, 20, [[20, 17, "− 3"]])]),
        _S(["Make 2 rows of 6 counters: 12. Add 10: 22.", "Now make 2 rows of (10 + 6): 32.", "Only the parentheses make 32."], ["Draw 10 + 2 × 6 and 2 × 16 side by side.", "22 and 32."],
           "“× first gives 22. Parentheses around 10 + 6 give 32.”", [A_(2, 6), A_(2, 16)]),
        _S(["Put 10 counters in a line.", "Take 3 away: 7.", "Add 4: 11."], ["Number line 0 to 12.", "Start at 10, back 3, on 4."],
           "“Same level: left to right.”", [NLJ(0, 12, [[10, 7, "− 3"], [7, 11, "+ 4"]])]),
    ],
    "youdo": [
        _S(["Make 3 rows of 5 counters: 15.", "Put 4 more counters beside them: 19."], ["Draw the 3 by 5 array and 4 dots.", "15 + 4 = 19."],
           "“Build the × part first.”", [A_(3, 5)]),
        _S(["Take 17 counters. Take 8 away: 9.", "Now share 45 counters into groups of 9: 5 groups."], ["Number line: 17 back 8 to 9.", "Bar of 45 in groups of 9: 5."],
           "“Parentheses first: 17 − 8. Then 45 ÷ 9.”", [NLJ(0, 17, [[17, 9, "− 8"]]), {"k": "barmodel", "mode": "group", "total": 45, "each": 9, "groups": "?", "answer": 5}]),
        _S(["Make 5 rows. Put 4 red and 3 blue counters in each.", "Each row is 7.", "5 rows of 7: 35."], ["Draw 5 rows of 4 + 3.", "5 × 7 = 35."],
           "“Parentheses first: 4 + 3 = 7. Then 5 rows of 7.”", [A_(5, 7)]),
        _S(["Take 35 counters. Take 27 away: 8.", "Share 8 into 2 groups: 4.", "Make 5 rows of 4 for (3 + 2) × 4: 20."], ["Write each with parentheses in blue.", "Check: 8 ÷ 2 = 4; 5 × 4 = 20."],
           "“Parentheses go round the part we do first.”", [{"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [27, "?"], "answer": 8}, A_(4, 5)],
           pt=[{"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [27, "?"], "answer": 8}, A_(4, 5)]),
        _S(["Make 2 rows of 6 counters: 12.", "Take 12 from 18 counters: 6 left.", "6 is not 96: False."], ["Draw 18 dots. Cross out 2 rows of 6.", "6 dots are left."],
           "“× first: 2 × 6 = 12. 18 − 12 = 6.”", [A_(2, 6), NLJ(0, 18, [[18, 6, "− 12"]])]),
        _S(["Copy the picture: 4 rows of 1 yellow and 2 blue counters.", "Each row has 1 + 2 = 3.", "4 rows of 3: 12."], ["Ring each row: 1 + 2.", "4 × (1 + 2) = 12."],
           "“Each row has 1 + 2, so the parentheses hold 1 + 2.”", [A_(4, 3)]),
        _S(["Take 35 stickers (counters).", "Give 3 friends 7 each: 3 rows of 7 = 21.", "Count what is left: 14."], ["Bar model: whole 35, part 3 × 7 = 21, part ?", "35 − 21 = 14."],
           "“The friends get 3 × 7. That is the × part, done first.”", [A_(3, 7), {"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [21, "?"], "answer": 14}]),
        _S(["Put out a QR 100 note and QR 25 in notes: QR 125.", "Pay 7 notes of QR 5: QR 35.", "Count what is left: QR 90."], ["Bar model: whole 125, part 7 × 5 = 35, part ?", "125 − 35 = 90."],
           "“Books cost 7 × 5. That part goes first.”", [{"k": "coins", "bills": [100, 10, 10, 5], "price": "QR 125", "total": True}, {"k": "barmodel", "mode": "partwhole", "whole": 125, "parts": [35, "?"], "unit": "QR", "answer": 90}]),
    ],
    "exit": [
        _S(["Make 9 rows of 13 with base 10: 9 tens and 27 ones = 117.", "Add 25: 142."], ["Area model: 9 by 10 + 3 = 90 + 27.", "117 + 25 = 142."],
           "“× first: 9 × 13. Then add 25.”", [A_(9, 13), {"k": "column", "op": "+", "a": 117, "b": 25}], pt=[{"k": "column", "op": "×", "a": 13, "b": 9}, {"k": "column", "op": "+", "a": 117, "b": 25}]),
        _S(["Make 5 rows of (5 + 5) counters: 50.", "Check: 5 + 5 × 5 is 5 + 25 = 30."], ["Draw 5 rows of 10.", "(5 + 5) × 5 = 50."],
           "“Parentheses go round 5 + 5.”", [A_(5, 10), A_(5, 5)], pt=[A_(5, 10)]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 9 × 7.", steps=["Think 10 × 7 = 70.", "Take away one 7: 63.", "Write 63."],
          point="9 groups of 7 is one group less than 10 groups of 7.", ell="Frame: “9 times 7 is ___.”", tier2="Multiplication chart: column 7, row 9.",
          watch="Writing 56 or 72. Response: “10 sevens is 70. Take one 7 away.”", tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}, A_(9, 7)],
          support=_S(["Make 9 rows of 7 counters.", "Count 10 rows of 7, take 1 row away."], ["Draw an array 9 by 7.", "10 by 7 minus 1 row."], "“9 × 7 is 9 equal rows of 7.”", [A_(9, 7)])),
    _gd_s(intro="In this box we find the factors of 12.", steps=["Try each number: does it divide 12 with no remainder?", "3 × 4 = 12, 6 × 2 = 12.", "Circle 3 and 6."],
          point="A factor of 12 makes equal rows of 12 with none left over.", ell="Frame: “___ is a factor of 12 because ___ × ___ = 12.”", tier2="12 counters in rows.",
          watch="Circling 8 (8 is in the 4 times table). Response: “Can you make rows of 8 with 12 counters?”", tools=[A_(3, 4), A_(2, 6)],
          support=_S(["Take 12 counters.", "Make rows of 3, 5, 6, 8.", "Rows of 3 and 6 work with none left over."], ["Draw the arrays 3 × 4 and 6 × 2.", "Try 5: 2 left over."],
                     "“A factor makes equal rows with none left.”", [A_(3, 4), A_(6, 2)])),
    _gd_s(intro="In this box we subtract 1,275 from 3,000.", steps=["Exchange: 3 thousands = 2 thousands, 9 hundreds, 9 tens, 10 ones.", "10 − 5 = 5, 9 − 7 = 2, 9 − 2 = 7, 2 − 1 = 1.", "Write 1,725."],
          point="We exchange across the zeros so each column has enough; the value stays 3,000.", ell="Frame: “3,000 take away 1,275 is ___.”", tier2="Count up on a number line.",
          watch="Writing 2,275 or 1,835. Response: “Exchange across the zeros first.”", tools=[{"k": "column", "op": "-", "a": "3,000", "b": "1,275"}],
          support=_S(["Show 3,000 with place value counters.", "Exchange 1 thousand into hundreds, tens and ones.", "Take away 1,275."], ["Number line: 1,275 to 2,000 is 725; to 3,000 is 1,000 more.", "725 + 1,000 = 1,725."],
                     "“Counting up from 1,275 to 3,000 finds the difference.”", [{"k": "numberline", "from": 1000, "to": 3000, "step": 250, "labels": [1000, 2000, 3000], "jumps": [[1275, 2000, "+ 725"], [2000, 3000, "+ 1,000"]]}])),
    _gd_s(intro="In this box we change 2 km 80 m to meters.", steps=["1 km = 1,000 m, so 2 km = 2,000 m.", "Add 80 m.", "Write 2,080."],
          point="Each km is 1,000 m; then we add the extra meters.", ell="Frame: “2 km 80 m is ___ m.”", tier2="A 1 km = 1,000 m card.",
          watch="Writing 280 or 2,800. Response: “80 m is 0 hundreds, 8 tens.”", tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2080}],
          support=_S(["2 km is 2 groups of 1,000 m.", "Add 80 m: 2,000 + 80."], ["Bar model: 1,000 + 1,000 + 80.", "Place value chart: 2 thousands, 0 hundreds, 8 tens."],
                     "“2 km is 2,000 m, then 80 more.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 80], "unit": "m", "answer": 2080}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# expression array numberline barmodel counters column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "counters", "n": 12, "rows": 4}],
        [{"k": "column", "op": "-", "a": "3,000", "b": "1,275"}, {"k": "numberline", "from": 1000, "to": 3000, "step": 250, "labels": [1000, 2000, 3000], "jumps": [[1275, 2000, "+ 725"], [2000, 3000, "+ 1,000"]]}, {"k": "pvchart", "digits": "3,000", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2080}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000]]}],
    ],
    "prereq": [
        [{"k": "expression", "expr": "2 + 4 2 × 4 4 − 2", "steps": True, "model": True}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "numberline", "open": True, "from": 2, "to": 6, "jumps": [[2, 6, "+4"]]}],
        [{"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "counters", "n": 24}, {"k": "column", "op": "x", "a": "5", "b": "4", "mode": "steps"}],
        [{"k": "expression", "expr": "8 − 3 + 2", "steps": True, "model": True}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 10]}, {"k": "column", "op": "-", "a": "8", "b": "3", "mode": "steps"}],
    ],
    "ido": [
        [{"k": "expression", "expr": "6 × (5 + 1)", "steps": True, "model": True}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "numberline", "open": True, "from": 5, "to": 6, "jumps": [[5, 6, "+1"]]}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "counters", "n": 12}, {"k": "column", "op": "x", "a": "5", "b": "2", "mode": "steps"}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "counters", "n": 18, "rows": 6}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "counters", "n": 9, "rows": 3}, {"k": "multchart", "col": 3, "hit": [3, 3]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 20]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "expression", "expr": "10 + 6 × 2", "steps": True, "model": True}, {"k": "array", "rows": 2, "cols": 16, "showTotal": True}, {"k": "numberline", "open": True, "from": 10, "to": 16, "jumps": [[10, 16, "+6"]]}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 12]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[10, 7, "− 3"], [7, 11, "+ 4"]]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "counters", "n": 15, "rows": 5}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "numberline", "from": 0, "to": 17, "step": 1, "labels": "all", "jumps": [[17, 9, "− 8"]]}, {"k": "barmodel", "mode": "group", "total": 45, "each": 9, "groups": "?", "answer": 5}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "counters", "n": 35, "rows": 7}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [27, "?"], "answer": 8}, {"k": "counters", "n": 20, "rows": 5}],
        [{"k": "expression", "expr": "18 − 2 × 6", "steps": True, "model": True}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "numberline", "from": 0, "to": 18, "step": 1, "labels": "all", "jumps": [[18, 6, "− 12"]]}],
        [{"k": "expression", "expr": "4 × 1 + 2", "steps": True, "model": True}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "counters", "n": 12, "rows": 3}],
        [{"k": "barbuilder", "story": "Annie has 35 stickers. Annie gives 3 friends 7 stickers each. Write one calculation. How many stickers are left?", "target": {"mode": "partwhole", "whole": 35, "parts": [21, "?"], "answer": 14, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [21, "?"], "answer": 14}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}],
        [{"k": "barbuilder", "story": "Dora has QR 100. Dora gets QR 25 more. Dora buys 7 books. Each book costs QR 5. Write one calculation. How much money is left?", "target": {"mode": "partwhole", "whole": 125, "parts": [35, "?"], "unit": "QR", "answer": 90, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 125, "parts": [35, "?"], "unit": "QR", "answer": 90}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}],
    ],
    "exit": [
        [{"k": "expression", "expr": "25 + 9 × 13", "steps": True, "model": True}, {"k": "array", "rows": 9, "cols": 13, "showTotal": True}, {"k": "numberline", "open": True, "from": 25, "to": 34, "jumps": [[25, 34, "+9"]]}],
        [{"k": "expression", "expr": "5 + 5 × 5", "steps": True, "model": True}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}, {"k": "numberline", "open": True, "from": 5, "to": 10, "jumps": [[5, 10, "+5"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "digits": "3,000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 3000, "step": 250, "labels": [1000, 2000, 3000], "jumps": [[1275, 2000, "+ 725"], [2000, 3000, "+ 1,000"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 80], "unit": "m", "answer": 2080}, {"k": "convert", "pair": "km-m", "rows": [1, 2]}),
    ],
    "prereq": [
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 24, "rows": 4}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "digits": "8", "cols": ["O"]}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 5, "− 3"], [5, 7, "+ 2"]]}),
    ],
    "ido": [
        ({"k": "counters", "n": 36, "rows": 6}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
        ({"k": "counters", "n": 6, "rows": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "counters", "n": 9, "rows": 3}, {"k": "array", "rows": 3, "cols": 3, "showTotal": True}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "jumps": [[20, 17, "− 3"]]}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[10, 7, "− 3"], [7, 11, "+ 4"]]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 12]}),
    ],
    "youdo": [
        ({"k": "counters", "n": 15, "rows": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "barmodel", "mode": "group", "total": 45, "each": 9, "groups": "?", "answer": 5}, {"k": "numberline", "from": 0, "to": 17, "step": 1, "labels": "all", "jumps": [[17, 9, "− 8"]]}),
        ({"k": "counters", "n": 35, "rows": 7}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [27, "?"], "answer": 8}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "counters", "n": 21, "rows": 7}, {"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [21, "?"], "answer": 14}),
        ({"k": "coins", "bills": [100, 10, 10, 5], "price": "QR 125", "total": True}, {"k": "barmodel", "mode": "partwhole", "whole": 125, "parts": [35, "?"], "unit": "QR", "answer": 90}),
    ],
    "exit": [
        ({"k": "base10", "a": 117, "b": 25, "op": "+"}, {"k": "areamodel", "a": 9, "b": 13, "split": [[9], [10, 3]]}),
        ({"k": "counters", "n": 50, "rows": 10}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}),
    ],
})
