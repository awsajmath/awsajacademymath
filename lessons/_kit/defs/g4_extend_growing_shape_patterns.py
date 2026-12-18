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
        dict(q=f'Count the squares. {fig(SHAPES["L"](2), s=24)}<p class="big">{SBOX}</p>', a="5", slide="How many squares?"),
        dict(q=f'Write the next number. {strack(["5", "7", "9", None], cw=54, ch=50, fs=24, gap=10)}', a="11", slide="5, 7, 9, ___"),
        dict(q=f'Circle the next shape: circle, triangle, circle, triangle, …{choices(["circle", "triangle"])}', a="circle", slide="Circle, triangle, circle, triangle, ___?"),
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
        dict(prompt="Where are the new squares? Find step 4 and step 5.", svg=P(SR("rect2", 3, s=28, show_new=True, draw_next=False), step_table([2, 4, 6, None, None], cw=60)),
             a="Each step adds a column of 2. Step 4: 8, step 5: 10",
             notes="THINK ALOUD: 'The orange squares are a new column of 2.' Count on in 2s: 8, 10. ASK: 'What do you notice?' (Step × 2: step 5 has 10.)"),
        dict(prompt="Find step 4.", svg=P(SR("plus", 3, s=20, show_new=True, draw_next=False), step_table([5, 9, 13, None], cw=60)),
             a="Adds 4 each step (one on each arm). Step 4: 17",
             notes="SAY: 'One new square on each of the 4 arms.' 13 + 4 = 17. ASK: 'Can you see the 4 arms in the number?'"),
    ],
    wedo=[
        dict(prompt="Draw step 4. Complete the table.", svg=P(SR("line", 3, a=1, b=1, s=30), step_table([2, 3, 4, None], cw=60)), a="Step 4 has 5 squares (adds 1)",
             notes="Partner A draws step 4; partner B counts and writes. Both say: 'Each step adds 1 square. Step 4 has 5 squares.'"),
        dict(prompt="How many are added each step?", svg=P(SR("stair", 3, s=28, show_new=True, draw_next=False), step_table([1, 3, 6, None], cw=60)),
             a="+ 2, then + 3, then + 4: step 4 has 10",
             notes="ASK: 'Is the same number added every time?' (No: 2, then 3.) SAY: 'This pattern grows by one more each step. Step 4 adds 4: 10.'"),
        dict(prompt="Use the plus pattern. Complete the table.", svg=step_table([5, 9, 13, None, None], cw=64), a="17, 21",
             notes="ASK: 'What is added each step?' (4.) 13 + 4 = 17, 17 + 4 = 21. Partners take turns."),
        dict(prompt="Faisal says, “Step 10 has 12 squares.” Is Faisal right?", svg=SR("rect2", 3, draw_next=False, s=20),
             work=yes_no() + f'<p class="frame">Step 10 has {BOX} squares.</p>', a="No. Each step adds 2: step 10 has 20 (2 rows of 10).",
             notes="ASK: 'How did Faisal get 12?' (Added 2 to 10.) SAY: 'Step 10 has 2 rows of 10: 20.' Check with the table: 2, 4, 6, 8 … 20."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw step 4. How many squares?", svg=SR("line", 3, a=2, b=-1, s=30, gap=24), work=S("Step 4 has □ squares."), a="7 (adds 2)"),
        dict(stars=1, prompt="Draw step 4. How many squares?", svg=SR("rect2", 3, s=24), work=S("Step 4 has □ squares."), a="8 (adds 2)"),
        dict(stars=1, prompt="Complete the table.", svg=P(SR("line", 3, a=4, b=0, s=16, draw_next=False), step_table([4, 8, 12, None], cw=60)), a="Step 4: 16"),
        dict(stars=2, prompt="Complete the table.", svg=P(SR("rect3", 3, s=26, draw_next=False), step_table([3, 6, None, None, None], cw=56)), a="9, 12, 15 (adds 3)"),
        dict(stars=2, prompt="Complete the table.", svg=P(SR("line", 3, a=2, b=-1, s=26, draw_next=False), step_table([1, 3, 5, None, None], cw=56)), a="7, 9 (adds 2)"),
        dict(stars=2, prompt="How many squares in step 4?", svg=P(SR("T", 3, s=20, show_new=True, draw_next=False), step_table([4, 7, 10, None], cw=60)), a="13 (adds 3)"),
        dict(stars=3, prompt="Use the L pattern (3, 5, 7, …). Which step has 15 squares?", svg=SR("L", 2, s=20, draw_next=False),
             work=S("Step □ has 15 squares."), a="Step 7 (3, 5, 7, 9, 11, 13, 15)"),
        dict(stars=3, prompt="The staircase grows 1, 3, 6, 10, … How many squares in step 5?", svg=SR("stair", 4, s=24, show_new=True, draw_next=False),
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
<h4>Watch for</h4><ul><li><b>Staircase:</b> not the same amount each time: + 2, + 3, + 4.</li><li><b>Faisal (step 10 = 12):</b> “Step 10 is not 2 more than 10.”</li></ul>
<h4>If stuck</h4><p>Build the steps with square tiles or counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Square tiles and grid paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: draw the next step and complete a table. Leave the ★★★ problems until + 2 and + 3 patterns are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2, 5, 8, 11. Shows: finds + 3 and draws the next step.</li><li>3, 5, 7, 9, 11. Shows: uses a rule to predict step 5.</li></ul>
<h4>Show call</h4><p>Faisal's step 10: “How many squares really?” (20.)</p>""",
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
    _gd(point="A step number is not a square count (Faisal).", say="“How many rows? How many in each row?”", student="“No. Step 10 has 2 rows of 10: 20.”",
        ell="Frame: “Step 10 has ___ squares.”", tier2="Extend the table to step 10.",
        watch="Agreeing with Faisal. Response: “Step 3 has 6. Is that 3 + 2?”"),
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
        Wm(f'Write the time 25 minutes after 6:30.{fr("{B}")}', "6:55", "What time is 25 minutes after 6:30?", "Time", "last week"),
        Wm(f'Circle the smaller fraction.{mc(["2/3", "2/9"])}', "2/9", "Which is smaller: 2/3 or 2/9?", "Fractions", "last month"),
        Wm(f'Write in digits: forty thousand, seventy-five.{fr("{B}")}', "40,075", "Write in digits: forty thousand, seventy-five.", "Place value", "last term"),
    ],
    student_intro="In this lesson we will find what is added each step. We use it to draw and count the next steps.",
    warm_tier2="Multiplication chart for box 1; a clock for box 2; fraction strips for box 3; place value chart for box 4.",
    intros=dict(
        prereq=["In this problem we count the squares.", "In this problem we find the next number.", "In this problem we find the next shape."],
        ido=["In this problem we draw step 4 of the L pattern.", "In this problem we find where the new squares go.", "In this problem we find step 4 of the plus pattern."],
        wedo=["In this problem we draw step 4 and complete the table.", "In this problem we find how many are added each step.",
              "In this problem we complete the table for the plus pattern.", "In this problem we check Faisal's idea about step 10."],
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


# ---------- QA qw5 b03 (27 Nov): Visual / concrete support card on every problem, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def TILES(rule, steps, n):
    return ["Build steps " + ", ".join(str(i) for i in range(1, steps + 1)) + " with square tiles.", "Add the new tiles in another color.", rule, f"Count: {n}."]


SUPP = {
    "prereq": [SP(["Build the L with 5 tiles.", "Move each tile to a line as you count."], ["Number each square in the picture 1 to 5."], "“Touch each square once.”", [GR]),
               SP(["Hop a counter on a number track: 5, 7, 9.", "Hop 2 more: 11."], ["Draw jumps of + 2 on a number line."], "“It adds 2 each time.”", [{"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"]]}]),
               SP(["Lay real shapes: circle, triangle, circle, triangle.", "Say the pattern and put the next one."], ["Ring each circle, triangle pair."], "“The unit circle, triangle repeats.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1}])],
    "ido": [SP(TILES("Add 1 tile on top and 1 on the right.", 4, 9), ["Color the new squares orange in each step.", "Table: 3, 5, 7, 9."], "“The same L, 1 more up and 1 more right.”", [RT("× 2 + 1"), GR]),
            SP(TILES("Add a new column of 2.", 5, 10), ["Ring each column of 2.", "Count in 2s: 2, 4, 6, 8, 10."], "“Each step adds a column of 2.”", [RT("× 2", (1, 2, 3, 4, 5)), GR]),
            SP(TILES("Add 1 tile to the end of each of the 4 arms.", 4, 17), ["Color the 4 new squares orange.", "13 + 4 = 17."], "“4 arms, 1 new square on each.”", [RT("× 4 + 1"), GR])],
    "wedo": [SP(TILES("Add 1 tile to the row.", 4, 5), ["Draw step 4: a row of 5."], "“Each step adds 1.”", [RT("+ 1"), GR]),
             SP(TILES("Add a new column, 1 taller each time.", 4, 10), ["Write the jumps under the table: + 2, + 3, + 4."], "“The amount added grows by 1.”", [{"k": "numberline", "from": 0, "to": 10, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"]]}, GR]),
             SP(["Build the plus with tiles: 5, 9, 13.", "Add 4 tiles, then 4 more."], ["Hop in 4s on a number line: 13, 17, 21."], "“Add 4 each step.”", [{"k": "numberline", "from": 5, "to": 21, "step": 1, "jumps": [[13, 17, "+ 4"], [17, 21, "+ 4"]]}]),
             SP(["Build steps 1 to 3 with 2 rows of cubes.", "Step 10: 2 rows of 10 cubes."], ["Draw step 10 as 2 rows of 10.", "Count in 2s or 10s: 20."], "“Step 10 has 2 rows of 10: 20.”", [RT("× 2", (1, 2, 3, 10)), {"k": "array", "rows": 2, "cols": 10, "showTotal": True}])],
    "youdo": [SP(TILES("Add 2 tiles to the row.", 4, 7), ["Draw a row of 7 squares."], "“Each step adds 2.”", [RT("× 2 - 1"), GR]),
              SP(["Build steps 1 to 5 with 2 rows of cubes.", "Count each: 2, 4, 6, 8, 10."], ["Write the table to step 5.", "Check each sentence with the table."], "“Adding 2 to an even number gives an even number.”", [RT("× 2", (1, 2, 3, 4, 5)), GR]),
              SP(TILES("Add 4 tiles to the row.", 4, 16), ["Hop in 4s: 4, 8, 12, 16."], "“Each step adds 4.”", [RT("× 4"), GR]),
              SP(["Build 3 rows of cubes: 3, 6.", "Add a column of 3 each time: 9, 12, 15."], ["Count in 3s on a number line."], "“Each step adds a column of 3.”", [RT("× 3", (1, 2, 3, 4, 5)), GR]),
              SP(["Start with 4 counters.", "Add 3 counters 3 times: 7, 10, 13."], ["Number line: start at 4, 3 jumps of 3."], "“Step 1 to step 4 is 3 jumps.”", [{"k": "numberline", "from": 0, "to": 16, "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"]]}]),
              SP(TILES("Add 1 tile to each end of the top and 1 at the bottom.", 4, 13), ["Color the 3 new squares orange.", "10 + 3 = 13."], "“3 new squares each step.”", [RT("× 3 + 1"), GR]),
              SP(["Build the L steps with tiles, 2 more each time.", "Keep going until 15 tiles: step 7."], ["Make a table: 3, 5, 7, 9, 11, 13, 15.", "Read the step under 15."], "“Count the steps until 15.”", [RT("× 2 + 1", (1, 2, 3, 4, 5, 6, 7))]),
              SP(["Build the staircase: 1, 3, 6, 10.", "Add a new column of 5: 15."], ["Write the jumps: + 2, + 3, + 4, + 5."], "“Each new column is 1 taller.”", [{"k": "numberline", "from": 0, "to": 15, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"], [10, 15, "+ 5"]]}, GR])],
    "exit": [SP(TILES("Add 3 tiles to the row.", 4, 11), ["Draw a row of 11."], "“Each step adds 3.”", [RT("× 3 - 1"), GR]),
             SP(["Start with 3 counters.", "Add 2 counters 4 times: 5, 7, 9, 11."], ["Fill the table step by step."], "“Add 2 for each step.”", [RT("× 2 + 1", (1, 2, 3, 4, 5))])],
}
for sec, cards in SUPP.items():
    assert len(cards) == len(L[sec])
    for p, c in zip(L[sec], cards):
        p["guide"] = p["guide"] + _gd(support=c)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 by 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 54."], point="9 × 6 is 1 six less than 10 × 6.",
        ell="Frame: “9 groups of 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 56. Response: “60 take away 6.”",
        tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
        support=SP(["Make 9 rows of 6 counters.", "Add 1 row: 60. Take it away: 54."], ["Draw a 10 by 6 array. Cross out 1 row."], "“9 sixes is 10 sixes take away 6.”", [{"k": "array", "rows": 9, "cols": 6}])),
    _gd(intro="In this box we find the time 25 minutes after 6:30.", steps=["Start at 6:30.", "Count on 25 minutes in 5s.", "6:55."], point="Minutes count on round the clock: 30 + 25 = 55 minutes past 6.",
        ell="Frame: “25 minutes after 6:30 is ___.”", tier2="Clock tool.", watch="Writing 6:25 or 7:05. Response: “Count on from 30.”",
        tools=[{"k": "clock", "time": "6:30", "to": "6:55"}],
        support=SP(["Set a clock to 6:30.", "Move the minute hand 5 jumps of 5 minutes."], ["Time line from 6:30: + 25 minutes."], "“Each number on the clock is 5 minutes.”", [{"k": "clock", "time": "6:30", "to": "6:55"}])),
    _gd(intro="In this box we compare 2/3 and 2/9.", steps=["Both have 2 parts.", "Ninths are smaller parts than thirds.", "Circle 2/9."], point="With the same numerator, more equal parts means smaller parts.",
        ell="Frame: “___ is smaller because ___.”", tier2="Fraction strips: thirds and ninths.", watch="Circling 2/3 (3 is smaller). Response: “Which parts are smaller?”",
        tools=[{"k": "fractionlines", "dens": [3, 9], "marks": ["2/3", "2/9"]}],
        support=SP(["Lay 2 third strips and 2 ninth strips.", "The ninths are shorter."], ["Draw 2 bars the same length: thirds and ninths. Shade 2 of each."], "“More parts, smaller parts.”", [{"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "fractionbar", "den": 9, "shaded": 2}])),
    _gd(intro="In this box we write forty thousand, seventy-five in digits.", steps=["4 ten thousands.", "0 thousands, 0 hundreds.", "7 tens, 5 ones: 40,075."], point="Each place needs a digit: zeros hold the empty places.",
        ell="Frame: “4 ten thousands, 7 tens, 5 ones.”", tier2="Place value chart.", watch="Writing 4,075 or 400,075. Response: “Put a digit in every place.”",
        tools=[{"k": "pvchart", "digits": "40,075", "cols": ["TTh", "Th", "H", "T", "O"]}],
        support=SP(["Put 4 counters in TTh, 7 in T, 5 in O.", "Write 0 under the empty columns."], ["Draw the chart. Write each digit in its column."], "“Zero says: nothing in this place.”", [{"k": "pvchart", "digits": "40,075", "cols": ["TTh", "Th", "H", "T", "O"]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "clock", "time": "6:30", "to": "6:55"}, {"k": "timeline", "start": "6:30", "end": "6:55", "ticks": 5}],
        [{"k": "fractionlines", "dens": [3, 9], "marks": ["2/3", "2/9"]}, {"k": "fractionstrips", "dens": [1, 3, 9], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2}],
        [{"k": "pvchart", "digits": "40,075", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 40075, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [40075]}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 16, "rows": 10}, {"k": "array", "rows": 10, "cols": 16, "showTotal": True}, {"k": "areatiles", "cols": 16, "rows": 10}],
        [{"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"]]}, {"k": "ruletable", "rule": "+ 2", "inputs": [5, 7, 9], "outputs": [7, 9, 11]}, {"k": "hundred", "end": 100, "shade": [5, 7, 9, 11], "window": [1, 20]}],
        [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1}, {"k": "shapes2d", "shapes": ["circle", "triangle"]}],
    ],
    "ido": [
        [{"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "marks": [3, 5, 7, 9]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "marks": [2, 4, 6, 8]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 4 + 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 18, "step": 1, "marks": [5, 9, 13, 17]}, {"k": "grid", "cols": 16, "rows": 10}],
    ],
    "wedo": [
        [{"k": "ruletable", "rule": "+ 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "marks": [2, 3, 4, 5]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "grid", "cols": 16, "rows": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"]]}, {"k": "array", "rows": 10, "cols": 16, "showTotal": True}],
        [{"k": "ruletable", "rule": "× 4 + 1", "inputs": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 5, "to": 21, "step": 1, "jumps": [[13, 17, "+ 4"], [17, 21, "+ 4"]]}, {"k": "hundred", "end": 100, "shade": [5, 9, 13, 17, 21], "window": [1, 30]}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 10]}, {"k": "numberline", "from": 0, "to": 21, "step": 1, "marks": [2, 4, 6, 20]}, {"k": "grid", "cols": 10, "rows": 2}],
    ],
    "youdo": [
        [{"k": "ruletable", "rule": "× 2 - 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "marks": [1, 3, 5, 7]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "marks": [2, 4, 6, 8]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 17, "step": 1, "marks": [4, 8, 12, 16]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "marks": [3, 6, 9, 12]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 3 + 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 16, "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"]]}, {"k": "hundred", "end": 100, "shade": [4, 7, 10, 13], "window": [1, 20]}],
        [{"k": "ruletable", "rule": "× 3 + 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 14, "step": 1, "marks": [4, 7, 10, 13]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4, 5, 6, 7]}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "marks": [3, 5, 7, 9]}, {"k": "hundred", "end": 100, "shade": [3, 5, 7, 9, 11, 13, 15], "window": [1, 20]}],
        [{"k": "grid", "cols": 16, "rows": 10}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"], [10, 15, "+ 5"]]}, {"k": "array", "rows": 10, "cols": 16, "showTotal": True}],
    ],
    "exit": [
        [{"k": "ruletable", "rule": "× 3 - 1", "inputs": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [2, 5, 8, 11]}, {"k": "grid", "cols": 16, "rows": 10}],
        [{"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [3, 5, 7, 9]}, {"k": "hundred", "end": 100, "shade": [3, 5, 7, 9, 11], "window": [1, 20]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6}, {"k": "array", "rows": 9, "cols": 6}),
        ({"k": "clock", "time": "6:30", "to": "6:55"}, [{"k": "timeline", "start": "6:30", "end": "6:55", "ticks": 5}, {"k": "clock", "time": "6:30", "to": "6:55"}]),
        ([{"k": "fractionstrips", "dens": [1, 3, 9], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2}], {"k": "fractionbar", "den": 3, "shaded": 2}),
        ({"k": "pvchart", "digits": "40,075", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "40,075", "cols": ["TTh", "Th", "H", "T", "O"]}),
    ],
    "prereq": [
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "grid", "cols": 16, "rows": 10}),
        ({"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"]]}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"]]}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle"]}, {"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "grid", "cols": 16, "rows": 10}),
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 4, 5]}),
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "grid", "cols": 16, "rows": 10}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "ruletable", "rule": "+ 1", "inputs": [1, 2, 3, 4]}),
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"]]}),
        ({"k": "numberline", "from": 5, "to": 21, "step": 1, "jumps": [[13, 17, "+ 4"], [17, 21, "+ 4"]]}, {"k": "numberline", "from": 5, "to": 21, "step": 1, "jumps": [[13, 17, "+ 4"], [17, 21, "+ 4"]]}),
        ({"k": "array", "rows": 2, "cols": 10, "showTotal": True}, {"k": "array", "rows": 2, "cols": 10, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "grid", "cols": 16, "rows": 10}),
        ({"k": "array", "rows": 10, "cols": 16, "showTotal": True}, {"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 4, 5]}),
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "numberline", "from": 0, "to": 17, "step": 1, "marks": [4, 8, 12, 16]}),
        ({"k": "array", "rows": 10, "cols": 16, "showTotal": True}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "marks": [3, 6, 9, 12]}),
        ({"k": "numberline", "from": 0, "to": 16, "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"]]}, {"k": "numberline", "from": 0, "to": 16, "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"]]}),
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "grid", "cols": 16, "rows": 10}),
        ({"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4, 5, 6, 7]}, {"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4, 5, 6, 7]}),
        ({"k": "numberline", "from": 0, "to": 15, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"], [10, 15, "+ 5"]]}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[1, 3, "+ 2"], [3, 6, "+ 3"], [6, 10, "+ 4"], [10, 15, "+ 5"]]}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 16, "rows": 10}, {"k": "ruletable", "rule": "× 3 - 1", "inputs": [1, 2, 3, 4]}),
        ({"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4, 5]}, {"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4, 5]}),
    ],
})
# ---- end best tools ----
