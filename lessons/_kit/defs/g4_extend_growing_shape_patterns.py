"""G4 · Extend growing shape patterns (custom CCSS lesson #37, 4.OA.C.5).
No White Rose step teaches this. Sources: CCSS 4.OA.C.5 ("generate a number or shape pattern that follows a given
rule; identify apparent features of the pattern") and its Essential Element M.EE.4.OA.5 ("use repeating patterns
to make predictions": predict what comes next in a shape pattern). Pictures are drawn here: growing figures of unit
squares (Step 1, 2, 3 and a dashed box to draw the next step), new squares in orange, and step tables."""
from lessons import BOX, SBOX, choices, yes_no, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import steps_row, step_table, strack, fig, SHAPES, row, col

P = lambda *s: col(*s, gap=12)
SR = steps_row

L = dict(
    id="G4_Extend_growing_shape_patterns", warm_h=30, check_h=46,
    tools=["grid", "dots", "counters", "numberline"],
    grade="Grade 4",
    title="Extend growing shape patterns",
    ican="I can find what is added each step and extend a growing shape pattern.",
    ccss="4.OA.C.5",
    wrm="Custom CCSS lesson · #37",
    warm_domains=["Place value", "Fractions", "Time", "Money"],
    warm=[
        dict(low=dict(q=f'Write in digits: three thousand, two hundred six.<p class="big">{SBOX}</p>', a="3,206", slide="Write in digits: three thousand, two hundred six. ___"),
             high=dict(q=f'Write in digits: forty thousand, seventy-five.<p class="big">{SBOX}</p>', a="40,075", slide="Write in digits: forty thousand, seventy-five. ___")),
        dict(low=dict(q=f'Circle the smallest fraction.{choices(["1/2", "1/8", "1/4"])}', a="1/8", slide="Which is the smallest: 1/2, 1/8 or 1/4?"),
             high=dict(q=f'Circle the smallest fraction.{choices(["2/3", "2/9", "2/5"])}', a="2/9", slide="Which is the smallest: 2/3, 2/9 or 2/5?")),
        dict(low=dict(q=f'What time is 25 minutes after 6:30?<p class="big">{SBOX}</p>', a="6:55", slide="What time is 25 minutes after 6:30? ___"),
             high=dict(q=f'What time is 45 minutes after 6:30?<p class="big">{SBOX}</p>', a="7:15", slide="What time is 45 minutes after 6:30? ___")),
        dict(low=dict(q=f'Make 50¢ with the fewest coins. How many coins?<p class="big">{SBOX}</p>', a="2 (2 quarters)", slide="Make 50¢ with the fewest coins. How many coins? ___"),
             high=dict(q=f'Make 85¢ with the fewest coins. How many coins?<p class="big">{SBOX}</p>', a="4 (3 quarters and 1 dime)", slide="Make 85¢ with the fewest coins. How many coins? ___")),
    ],
    prereq=[
        dict(q=f'How many squares? {fig(SHAPES["L"](2), s=24)}<p class="big">{SBOX}</p>', a="5", slide="How many squares?"),
        dict(q=f'What comes next? {strack(["5", "7", "9", None], cw=54, ch=50, fs=24, gap=10)}', a="11", slide="5, 7, 9, ___"),
        dict(q=f'Circle, triangle, circle, triangle, …{choices(["circle", "triangle"])}', a="circle", slide="Circle, triangle, circle, triangle, ___?"),
    ],
    intro=dict(
        vocab=[("step", "one picture in the pattern"), ("growing pattern", "each step gets bigger by the same rule"),
               ("added", "the new squares each step")],
        svg=P(SR("L", 3, show_new=True, draw_next=False), step_table([3, 5, 7])),
        rule="Count each step. Find what is added each time (the orange squares). Add it again for the next step.",
        stem="Each step adds ___ squares. Step ___ has ___ squares.",
    ),
    ido=[
        dict(wide=True, prompt="Draw step 4. How many squares?", svg=P(SR("L", 3, show_new=True), step_table([3, 5, 7, None])),
             a="Step 4 has 9 squares (adds 2: one on top, one on the right)",
             notes="SAY: 'Count each step: 3, 5, 7.' Point to the orange squares: 'Each step adds 2: one going up, one going right.' Draw step 4: a column of 5 and a row of 5 sharing the corner square. Count: 9. SAY: 'Each step adds 2 squares. Step 4 has 9 squares.'"),
        dict(prompt="Where are the new squares? Find step 4 and step 5.", svg=P(SR("rect2", 3, show_new=True, draw_next=False), step_table([2, 4, 6, None, None], cw=60)),
             a="Each step adds a column of 2. Step 4: 8, step 5: 10",
             notes="THINK ALOUD: 'The orange squares are a new column of 2.' Count on in 2s: 8, 10. ASK: 'What do you notice?' (Step × 2: step 5 has 10.)"),
        dict(prompt="Find step 4.", svg=P(SR("plus", 3, s=16, show_new=True, draw_next=False), step_table([5, 9, 13, None], cw=60)),
             a="Adds 4 each step (one on each arm). Step 4: 17",
             notes="SAY: 'One new square on each of the 4 arms.' 13 + 4 = 17. ASK: 'Can you see the 4 arms in the number?'"),
    ],
    wedo=[
        dict(prompt="Draw step 4. Complete the table.", svg=P(SR("line", 3, a=1, b=1, s=30), step_table([2, 3, 4, None], cw=60)), a="Step 4 has 5 squares (adds 1)",
             notes="Partner A draws step 4; partner B counts and writes. Both say: 'Each step adds 1 square. Step 4 has 5 squares.'"),
        dict(prompt="How many are added each step?", svg=P(SR("stair", 3, s=20, show_new=True, draw_next=False), step_table([1, 3, 6, None], cw=60)),
             a="+ 2, then + 3, then + 4: step 4 has 10",
             notes="ASK: 'Is the same number added every time?' (No: 2, then 3.) SAY: 'This pattern grows by one more each step. Step 4 adds 4: 10.'"),
        dict(prompt="Use the plus pattern. Complete the table.", svg=step_table([5, 9, 13, None, None], cw=64), a="17, 21",
             notes="ASK: 'What is added each step?' (4.) 13 + 4 = 17, 17 + 4 = 21. Partners take turns."),
        dict(prompt="Tiny says, “Step 10 has 12 squares.” Is Tiny right?", svg=SR("rect2", 3, draw_next=False, s=20),
             work=yes_no() + f'<p class="frame">Step 10 has {BOX} squares.</p>', a="No. Each step adds 2: step 10 has 20 (2 rows of 10).",
             notes="ASK: 'How did Tiny get 12?' (Added 2 to 10.) SAY: 'Step 10 has 2 rows of 10: 20.' Check with the table: 2, 4, 6, 8 … 20."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw step 4. How many squares?", svg=SR("line", 3, a=2, b=-1, s=30, gap=24), work=S("Step 4 has □ squares."), a="7 (adds 2)"),
        dict(stars=1, prompt="Draw step 4. How many squares?", svg=SR("rect2", 3, s=24), work=S("Step 4 has □ squares."), a="8 (adds 2)"),
        dict(stars=1, prompt="Complete the table.", svg=P(SR("line", 3, a=4, b=0, s=16, draw_next=False), step_table([4, 8, 12, None], cw=60)), a="Step 4: 16"),
        dict(stars=2, prompt="Complete the table.", svg=P(SR("rect3", 3, s=18, draw_next=False), step_table([3, 6, None, None, None], cw=56)), a="9, 12, 15 (adds 3)"),
        dict(stars=2, prompt="Complete the table.", svg=P(SR("line", 3, a=2, b=-1, s=26, draw_next=False), step_table([1, 3, 5, None, None], cw=56)), a="7, 9 (adds 2)"),
        dict(stars=2, prompt="How many squares in step 4?", svg=P(SR("T", 3, s=16, show_new=True, draw_next=False), step_table([4, 7, 10, None], cw=60)), a="13 (adds 3)"),
        dict(stars=3, prompt="Use the L pattern (3, 5, 7, …). Which step has 15 squares?", svg=SR("L", 2, s=20, draw_next=False),
             work=S("Step □ has 15 squares."), a="Step 7 (3, 5, 7, 9, 11, 13, 15)"),
        dict(stars=3, prompt="The staircase grows 1, 3, 6, 10, … How many squares in step 5?", svg=SR("stair", 4, s=16, show_new=True, draw_next=False),
             work=S("Step 5 has □ squares."), a="15 (adds 2, 3, 4, then 5)"),
    ],
    exit=[
        dict(wide=True, work=S("Step 4 has □ squares."), prompt="Draw step 4. How many squares?", svg=SR("line", 3, a=3, b=-1, s=30, gap=24), a="11 (2, 5, 8, 11: adds 3)"),
        dict(wide=True, work=S("Step 5 has □ squares."), prompt="Step 1 has 3 squares. Each step adds 2 squares. How many in step 5?", svg=step_table([3, None, None, None, None], cw=60), a="11 (3, 5, 7, 9, 11)"),
    ],
)

# ---------- Custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.OA.C.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>In a growing shape pattern, find what is added each step, then add it again to draw or work out the next step: “Each step adds ___ squares. Step ___ has ___ squares.”</p>
<div class="dnm"><b>Do not miss:</b> find WHERE the new squares go (orange), not only how many. Count the next step to check.</div>
<h4>Key model</h4><p>Steps 1, 2, 3 side by side with new squares in orange, then a step table.</p>
<h4>Avoid</h4><p>Writing a formula. Big step numbers before the table is secure.</p>
<h4>SPED access (M.EE.4.OA.5)</h4><p>Predict what comes next in a shape pattern; copy a step with tiles before drawing.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, fractions, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count squares in a figure.</li><li>Extend an add rule.</li><li>Continue a repeating pattern.</li></ul>
<div class="dnm"><b>Gate:</b> if counting squares is not accurate, tick each square as it is counted, or build with tiles.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>step</b> = one picture in the pattern</li><li><b>growing pattern</b> = each step gets bigger by the same rule</li><li><b>added</b> = the new squares</li></ul>
<h4>Teacher words</h4><ul><li>“What is the same? What is new?”</li><li>“Where do the new squares go?”</li><li>“How many are added each step?”</li></ul>
<h4>Routine</h4><p>Count each step, find the new squares, say the rule, draw the next step, count to check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>L shapes: + 2 (one up, one right).</li><li>2-row rectangles: + 2 (a new column).</li><li>Plus shapes: + 4 (one on each arm).</li></ol>
<h4>Watch for</h4><ul><li><b>Draws a different shape:</b> “Keep the same shape. Only add the new squares.”</li><li><b>Counts the step number, not squares:</b> “Step 4 is the picture. Count its squares.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws or builds the next step; partner B counts and writes; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Staircase:</b> not the same amount each time: + 2, + 3, + 4.</li><li><b>Tiny (step 10 = 12):</b> “Step 10 is not 2 more than 10.”</li></ul>
<h4>If stuck</h4><p>Build the steps with square tiles or counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Square tiles and grid paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: draw the next step and complete a table. Leave the ★★★ problems until + 2 and + 3 patterns are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2, 5, 8, 11. Shows: finds + 3 and draws the next step.</li><li>3, 5, 7, 9, 11. Shows: uses a rule to predict step 5.</li></ul>
<h4>Show call</h4><p>Tiny's step 10: “How many squares really?” (20.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“Each step adds ___ squares. Step ___ has ___ squares.”</p><h4>Support</h4><p>Square tiles, grid paper and colored pencils.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have real coins for the money row.")
L["learn_guide"] = _gd(point="Find what is added each step, then add it again.",
                       ell="Pre-teach 3 words: step, growing pattern, added. Point to the orange squares: “new”.",
                       student="“Each step adds ___ squares. Step ___ has ___ squares.” Rehearse: choral, partner, alone.",
                       tier2="Build each step with tiles; add the new tiles in another color (M.EE.4.OA.5).")
for p, g in zip(L["prereq"], [
    _gd(point="Count squares in a figure.", say="“Touch and count each square once.”",
        ell="Frame: “There are ___ squares.”", tier2="Tick each square as you count.",
        watch="Counting the corner twice (6). Response: “Touch each square once.”",
        stuck="Gate: if counting is not accurate, build the figure with tiles first."),
    _gd(point="Extend an add rule.", say="“5, 7, 9: what is added?”",
        ell="Frame: “It adds ___.”", tier2="Hop on a number line.",
        watch="Writing 10. Response: “It adds 2 each time.”"),
    _gd(point="Continue a repeating pattern.", say="“Say it: circle, triangle…”",
        ell="Chorus the pattern with a clap.", tier2="Use real shapes to continue.",
        watch="Choosing triangle. Response: “Say it again: circle, triangle, circle, triangle, ___.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="L shapes: + 2 each step.", say="“Where do the new squares go?”",
        student="“Each step adds 2 squares. Step 4 has 9 squares.”",
        ell="Point to the orange squares: “new”.", tier2="Build steps 1 to 3 with tiles.",
        steps="1. Count: 3, 5, 7. 2. Find the new squares: 2. 3. Draw step 4: one up, one right. 4. Count: 9.",
        watch="Drawing a square block. Response: “Keep the L shape. Only add the new squares.”"),
    _gd(point="Rectangles: a new column of 2.", say="“What is new each step?”",
        student="“Each step adds 2 squares. Step 5 has 10.”",
        ell="Frame: “Each step adds a column of ___.”", tier2="Build 2-row towers with cubes.",
        steps="1. Spot the new column. 2. Add 2 each step: 8, 10. 3. Notice: step × 2.",
        watch="Writing 7 for step 4. Response: “Add 2, not 1.”"),
    _gd(point="Plus shapes: one new square on each arm.", say="“How many arms?”",
        student="“Each step adds 4 squares. Step 4 has 17.”",
        ell="Count the arms aloud: 1, 2, 3, 4.", tier2="Point to each orange square.",
        steps="1. Count the orange squares: 4. 2. 13 + 4 = 17.",
        watch="Adding 2. Response: “Count the orange squares.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="+ 1 each step.", say="“Draw one more square.”", student="“Each step adds 1 square. Step 4 has 5.”",
        ell="Partner A draws, partner B counts.", tier2="Build with tiles.",
        watch="Writing 4. Response: “Count the squares, not the step number.”"),
    _gd(point="Not every pattern adds the same amount.", say="“Is the same number added every time?”", student="“It adds 2, then 3, then 4.”",
        ell="Frame: “It adds ___, then ___.”", tier2="Build each staircase with tiles.",
        watch="Writing 9 (adding 3 again). Response: “Count the new row: 4.”"),
    _gd(point="Use a table to extend.", say="“What is added each step?”", student="“17, then 21.”",
        ell="Frame: “13 plus 4 is ___.”", tier2="Hop in 4s on a number line.",
        watch="Writing 15. Response: “Add 4, not 2.”"),
    _gd(point="A step number is not a square count (Tiny).", say="“How many rows? How many in each row?”", student="“No. Step 10 has 2 rows of 10: 20.”",
        ell="Frame: “Step 10 has ___ squares.”", tier2="Extend the table to step 10.",
        watch="Agreeing with Tiny. Response: “Step 3 has 6. Is that 3 + 2?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Draw the next step: + 2.",
        steps="1. Count: 1, 3, 5. 2. Each step adds 2. 3. Draw 7 squares in a row. 4. Count.",
        tell="“Keep it in one row.”", ell="Frame: “Step 4 has ___ squares.”",
        tier2="Build with tiles first.", watch="Drawing 6. Response: “Add 2 to 5.”"),
    _gd(point="Draw the next step: a new column.",
        steps="1. Count: 2, 4, 6. 2. Add a column of 2. 3. Count: 8.",
        tell="“Add the new squares on the end.”", ell="Frame: “Each step adds ___.”",
        tier2="Build with cubes.", watch="Adding a row instead. Response: “Look where the new squares go.”"),
    _gd(point="Use a table for a row that grows by 4.",
        steps="1. Count steps 1 to 3: 4, 8, 12. 2. Find what is added: 4. 3. 12 + 4 = 16.",
        tell="“Count each picture before you look at the table.”", ell="Frame: “Step 4 has ___.”",
        tier2="Build step 4 with tiles.", watch="Writing 15. Response: “Add 4 to 12.”"),
    _gd(point="★★ 3-row rectangles: + 3.",
        steps="1. 3, 6: adds 3. 2. 9, 12, 15.",
        tell="“Each step adds a new column of 3.”", ell="Frame: “Each step adds ___.”",
        tier2="Count on in 3s.", watch="Writing 8, 10. Response: “It adds 3, not 2.”"),
    _gd(point="★★ Odd numbers grow by 2.",
        steps="1. 1, 3, 5: adds 2. 2. 7, 9.",
        tell="“What do you notice about these numbers?” (All odd.)", ell="Frame: “It adds ___ each time.”",
        tier2="Hop on a number line.", watch="Writing 6. Response: “Add 2 to 5.”"),
    _gd(point="★★ T shapes: + 3.",
        steps="1. Count the orange squares: 3. 2. 10 + 3 = 13.",
        tell="“One new square on each end and one at the bottom.”", ell="Frame: “Step 4 has ___.”",
        tier2="Point to each orange square.", watch="Writing 12. Response: “Count the orange squares again.”"),
    _gd(point="★★★ Work backwards to a step.", student="“Step 7 has 15 squares.”",
        steps="1. Write 3, 5, 7, 9… 2. Count steps until 15. 3. Write the step.",
        tell="“Make a table and keep going.”", ell="Frame: “Step ___ has 15 squares.”",
        tier2="Give a step table to 8.", watch="Writing 15 ÷ 2. Response: “Make the table: 3, 5, 7, 9, 11, 13, 15.”",
        reveals="Uses the rule to find a step."),
    _gd(point="★★★ A pattern that adds one more each time.", student="“Step 5 has 15. It adds 5.”",
        steps="1. Find what is added: 2, 3, 4. 2. Next adds 5. 3. 10 + 5 = 15.",
        tell="“The amount added grows each time.”", ell="Frame: “It adds ___, then ___.”",
        tier2="Build with tiles.", watch="Writing 14 (adding 4 again). Response: “The new row has 5.”",
        reveals="Spots a feature: the jump grows by 1."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find + 3 and draw the next step.", ell="Read the prompt aloud. Frame: “Step 4 has ___.”",
        tier2="Allow tiles.", watch="Drawing 10. Response: “Count: 2, 5, 8. Add 3.”",
        reveals="Finds the rule and extends: 11."),
    _gd(point="Use a rule to predict a step.", ell="Frame: “Step 5 has ___.”",
        tier2="Allow a number line.", watch="Writing 13 (3 + 10). Response: “Fill the table step by step.”",
        reveals="Extends the table: 11."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from defs._yb28 import upgrade28, swap, Wm, calc, fr, tf_rows, mc

RT = lambda rule, ins=(1, 2, 3, 4), outs=None: dict(k="ruletable", rule=rule, inputs=list(ins), **({"outputs": outs} if outs else {}))
GR = {"k": "grid", "cols": 16, "rows": 10}
swap(L, "youdo", 1, dict(stars=1, prompt="Each step adds 2 squares. Circle True or False.", svg=SR("rect2", 3, s=20, draw_next=False),
                          work=tf_rows("Step 4 has 8 squares.", "Step 5 has 11 squares.", "Every step has an even number."),
                          a="True. False (step 5 has 10). True.", wide=True),
     intro="In this problem we check 3 sentences about the pattern.", point="★ 2, 4, 6, then 8, 10: adding 2 to an even number gives an even number.",
     steps="1. Count steps 1, 2, 3: 2, 4, 6. 2. Add 2 to find steps 4 and 5. 3. Check each sentence. 4. Circle True or False.",
     tell="“Find steps 4 and 5 first. Then read each sentence.”", ell="Teach True = right, False = not right. Read each sentence aloud.",
     tier2="Build steps 4 and 5 with cubes (2 rows).", watch="Calling 11 true. Response: “Add 2 to step 4: 8 + 2 = 10.”",
     tools=[RT("× 2", (1, 2, 3, 4, 5)), GR])
swap(L, "youdo", 4, dict(stars=2, prompt="Step 1 has 4 squares. Each step adds 3 squares. How many squares in step 4? Circle.",
                          svg=step_table([4, None, None, None], cw=60), work=mc(["10", "13", "16", "7"]), a="b) 13 (4, 7, 10, 13)"),
     intro="In this problem we choose the number of squares in step 4.", point="★★ Add 3 each step: 4, 7, 10, 13.",
     steps="1. Write 4 under step 1. 2. Add 3: 7. 3. Add 3: 10. 4. Add 3: 13. 5. Circle b.",
     tell="“Fill the table first. Then circle.”", ell="Frame: “Each step adds 3. Step 4 has ___ squares.”",
     tier2="Number line: start at 4, jump 3 three times.", watch="Circling 16 (4 × 4) or 10 (stopped at step 3). Response: “Count the jumps: step 1 to step 4 is 3 jumps.”",
     tools=[RT("× 3 + 1"), {"k": "numberline", "from": 0, "to": 16, "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"]]}])

upgrade28(L,
    warm4=[
        Wm(calc("9 × 6 ="), "54", "9 × 6 = ___", "Times facts", "fluency", calc=True),
        Wm(calc("34 × 20 ="), "680", "34 × 20 = ___", "Multiply", "last week", calc=True),
        Wm(f'Circle the smaller fraction.{mc(["2/3", "2/9"])}', "2/9", "Which is smaller: 2/3 or 2/9?", "Fractions", "last month"),
        Wm(f'Write in digits: forty thousand, seventy-five.{fr("{B}")}', "40,075", "Write in digits: forty thousand, seventy-five.", "Place value", "last term"),
    ],
    student_intro="In this lesson we will find what is added each step. We use it to draw and count the next steps.",
    warm_tier2="Multiplication chart for boxes 1 and 2; fraction strips for box 3; place value chart for box 4.",
    intros=dict(
        prereq=["In this problem we count the squares.", "In this problem we find the next number.", "In this problem we find the next shape."],
        ido=["In this problem we draw step 4 of the L pattern.", "In this problem we find where the new squares go.", "In this problem we find step 4 of the plus pattern."],
        wedo=["In this problem we draw step 4 and complete the table.", "In this problem we find how many are added each step.",
              "In this problem we complete the table for the plus pattern.", "In this problem we check Tiny's idea about step 10."],
        youdo=["In this problem we draw step 4 and count.", "", "In this problem we complete the table.", "In this problem we complete the table.",
               "", "In this problem we find step 4 of the T pattern.", "In this problem we find which step has 15 squares.",
               "In this problem we find step 5 of the staircase."],
        exit=["In this problem we draw step 4 and count.", "In this problem we find step 5 from the rule."]),
    tools=dict(
        prereq=[[GR], [{"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"]]}],
                [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1}]],
        ido=[[RT("× 2 + 1"), GR], [RT("× 2", (1, 2, 3, 4, 5)), GR], [RT("× 4 + 1"), GR]],
        wedo=[[RT("+ 1"), GR], [GR], [RT("× 4 + 1", (1, 2, 3, 4, 5))], [RT("× 2", (1, 2, 3, 10))]],
        youdo=[[RT("× 2 - 1"), GR], None, [RT("× 4"), GR], [RT("× 3", (1, 2, 3, 4, 5)), GR], None, [RT("× 3 + 1"), GR],
               [RT("× 2 + 1", (1, 2, 3, 4, 5, 6, 7))], [GR]],
        exit=[[RT("× 3 - 1"), GR], [RT("× 2 + 1", (1, 2, 3, 4, 5))]]))
from defs._yb28 import fillpics
fillpics(L)
