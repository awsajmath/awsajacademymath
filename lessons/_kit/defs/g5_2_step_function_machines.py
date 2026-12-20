"""G5 · 2-step function machines.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 2 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big 2-step machines with a box for the number
carried between the steps, tall machines with several inputs, input / output tables and inverse arrows (undo the last
box first). Numbers only: no letters (that is Step 3)."""
from lessons import BOX, SBOX, choices, _gd
from defs._g5_algebra import machine, tall_machine, io_table, vstack, hstack
from defs._yb09 import add_intros, add_tools

W = BOX
SAME = '<p class="frame">Same output? Circle: &nbsp; <b>Yes</b> &nbsp; / &nbsp; <b>No</b></p>'


def pair(a, b):
    """two pictures, one above the other, so each is drawn big (Tim: pictures big, fill the cell)."""
    return vstack(a, b, gap=26)


L = dict(
    id="G5_2_step_function_machines", warm_h=30, check_h=48,
    tools=["multchart", "numberline", "counters", "grid"],
    grade="Grade 5",
    title="2-step function machines",
    ican="I can use a 2-step function machine. I can work backwards to find the input.",
    ccss="5.OA.A.2",
    wrm="WRM Year 6 · Spring Block 2 · Step 2",
    warm_domains=["Number", "Add", "Time", "Fractions"],
    warm=[
        dict(low=dict(q=f'Round to the nearest 10.<p class="big">6,482 → {BOX}</p>', a="6,480", slide="Round 6,482 to the nearest 10."),
             high=dict(q=f'Round to the nearest whole number.<p class="big">2.68 → {BOX}</p>', a="3", slide="Round 2.68 to the nearest whole number.")),
        dict(low=dict(q=f'<p class="big">4,470 + 2,230 = {BOX}</p>', a="6,700", slide="4,470 + 2,230 = ___"),
             high=dict(q=f'<p class="big">10,000 − 3,725 = {BOX}</p>', a="6,275", slide="10,000 − 3,725 = ___")),
        dict(low=dict(q=f'Practice starts at 3:20. It lasts 45 minutes.<p class="big">It ends at {BOX}</p>', a="4:05", slide="Practice starts at 3:20. It lasts 45 minutes. It ends at ___"),
             high=dict(q=f'A bus leaves at 6:45. The trip takes 2 hours 30 minutes.<p class="big">It arrives at {BOX}</p>', a="9:15", slide="A bus leaves at 6:45. The trip takes 2 hours 30 minutes. It arrives at ___")),
        dict(low=dict(q=f'<p class="big">⅓ of 15 = {BOX}</p>', a="5", slide="⅓ of 15 = ___"),
             high=dict(q=f'<p class="big">⅖ of 25 = {BOX}</p>', a="10", slide="⅖ of 25 = ___")),
    ],
    prereq=[
        dict(q=f'What comes out?<div class="vis">{machine(5, ["× 3"], None, bw=70, bh=58, gap=34)}</div>', a="15", slide="5 → × 3 → ?"),
        dict(q=f'What undoes × 5?{choices(["× 5", "÷ 5", "− 5"])}', a="÷ 5", slide="What undoes × 5?"),
        dict(q=f'What went in?<div class="vis">{machine(None, ["− 8"], 2, bw=70, bh=58, gap=34)}</div>', a="10 (2 + 8)", slide="? → − 8 → 2"),
    ],
    intro=dict(
        vocab=[("function", "a rule, like × 2"), ("inverse", "the step that undoes it: ÷ 2 undoes × 2"),
               ("in order", "the first box, then the next box")],
        svg=machine(4, ["× 3", "− 2"], 10, mids=[12]),
        rule="Do the first box, then carry the number into the next box. To find the input, start at the output and undo the last box first.",
        stem="First I ___, then I ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find the output. Do the first box, then the next box.", svg=machine(3, ["× 2", "+ 1"], None, mids=[None]),
             work="", a="6, then 7",
             notes="SAY: '3 goes in. First box: × 2. 3 × 2 is 6.' Write 6 in the small box. 'Carry the 6 to the next box: + 1. 6 + 1 is 7.' Students say: 'First I × 2, that gives 6, then I + 1.'"),
        dict(wide=True, prompt="Find the input. Start at the output. Undo the last box first.",
             svg=machine(None, ["× 2", "+ 1"], 11, mids=[None], back=["− 1", "÷ 2"]),
             work="", a="10, then 5. The input is 5.",
             notes="SAY: 'We know the output, 11. We go backwards.' Trace the red arrows right to left. 'The last box was + 1. Undo it first: − 1. 11 − 1 = 10. Then undo × 2: ÷ 2. 10 ÷ 2 = 5.' Check forwards: 5 × 2 = 10, 10 + 1 = 11."),
    ],
    wedo=[
        dict(wide=True, prompt="Same functions, different order. Find both outputs.",
             svg=pair(machine(1, ["× 2", "+ 1"], None, mids=[None]), machine(1, ["+ 1", "× 2"], None, mids=[None])),
             work=SAME,
             a="Top: 2, then 3. Bottom: 2, then 4. No, the order changes the output.",
             notes="Partner A runs the top machine, partner B the bottom. ASK: 'Does the order matter?' Run the top: 1 × 2 = 2, 2 + 1 = 3. Run the bottom: 1 + 1 = 2, 2 × 2 = 4. SAY: 'Same functions, different order, different answer.'"),
        dict(wide=True, prompt="Use the function machine to complete the table.",
             svg=pair(machine("", ["× 5", "+ 2"], ""), io_table([1, 2, 3, 10], [None, None, None, None])),
             work="", a="7, 12, 17, 52",
             notes="Partner A does the first box (1 × 5 = 5), partner B does the second (5 + 2 = 7). Swap for each input. Say: 'First I × 5, that gives 5, then I + 2.'"),
        dict(wide=True, prompt="Find the input. Undo the last box first.", svg=machine(None, ["+ 10", "− 3"], 8, mids=[None], back=[None, None]),
             work="", a="11, then 1. The input is 1.",
             notes="ASK: 'What was the last box?' (− 3). 'What undoes − 3?' (+ 3). Students write + 3 and − 10 in the red boxes. 8 + 3 = 11, 11 − 10 = 1. Check forwards: 1 + 10 = 11, 11 − 3 = 8."),
        dict(wide=True, prompt="Find both outputs. Are they the same?",
             svg=pair(machine(2, ["× 4", "× 6"], None, mids=[None]), machine(2, ["× 2", "× 12"], None, mids=[None])),
             work=SAME + f'<p class="frame">One step: {W}</p>',
             a="Top: 8, then 48. Bottom: 4, then 48. Yes. One step: × 24.",
             notes="Partners run one machine each, then compare. ASK: 'Why are they the same?' (both are × 24). SAY: 'Only multiplying? Then the order is safe, and we can write one step: × 24.' ASK: 'Can × 5 then + 4 be one step?' Try an input: no."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Find the output.", svg=machine(2, ["× 5", "+ 2"], None, mids=[None]),
             work="", a="10, then 12"),
        dict(wide=True, stars=1, prompt="Find the output.", svg=machine(13, ["− 3", "÷ 2"], None, mids=[None]),
             work="", a="10, then 5"),
        dict(wide=True, stars=1, prompt="Use the function machine to complete the table.", svg=pair(machine("", ["× 5", "+ 4"], ""), io_table([1, 5, 8, None], [None, None, None, 39])),
             work="", a="9; 29; 44; 7 (39 − 4 = 35, 35 ÷ 5 = 7)"),
        dict(wide=True, stars=2, prompt="Find the input. Undo the last box first.", svg=machine(None, ["× 3", "+ 4"], 19, mids=[None], back=[None, None]),
             work="", a="19 − 4 = 15, 15 ÷ 3 = 5. The input is 5."),
        dict(wide=True, stars=2, prompt="Find the input. Undo the last box first.", svg=machine(None, ["− 3", "× 4"], 40, mids=[None], back=[None, None]),
             work="", a="40 ÷ 4 = 10, 10 + 3 = 13. The input is 13."),
        dict(wide=True, stars=2, prompt="Talal says the outputs will be the same. Is Talal correct?",
             svg=pair(machine(1, ["× 5", "+ 2"], None, mids=[None]), machine(1, ["+ 2", "× 5"], None, mids=[None])),
             work=SAME, a="No. 1 × 5 = 5, 5 + 2 = 7. 1 + 2 = 3, 3 × 5 = 15. 7 and 15 are different."),
        dict(stars=3, prompt="Write one step that gives the same output. Check with an input.",
             work=(f'<p class="frame">× 5 then × 2 = {W}</p><p class="frame">+ 12 then − 2 = {W}</p>'
                   f'<p class="frame">× 8 then ÷ 2 = {W}</p>'), a="× 10; + 10; × 4"),
        dict(stars=3, prompt="A ticket costs QR 3. Delivery costs QR 2. Ali buys 4 tickets. Find how much Ali pays.",
             svg=machine(4, ["× 3", "+ 2"], None, mids=[None]),
             work=f'<p class="frame">Ali pays QR {SBOX}</p>',
             a="4 × 3 = 12, 12 + 2 = 14. Ali pays QR 14."),
    ],
    exit=[
        dict(wide=True, prompt="Find the output. Input 3, then × 5, then + 4.", svg=machine(3, ["× 5", "+ 4"], None, mids=[None]),
             work=f'<p class="frame">The output is {BOX}</p>', a="3 × 5 = 15, 15 + 4 = 19. The output is 19."),
        dict(wide=True, prompt="Find the input. × 5, then − 4, output 51.", svg=machine(None, ["× 5", "− 4"], 51, mids=[None], back=[None, None]),
             work=f'<p class="frame">The input is {BOX}</p>', a="51 + 4 = 55, 55 ÷ 5 = 11. The input is 11."),
    ],
)

# ---------- Guide D (Y6 Spr B2 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 2 · 2-step function machines"
L["guide_url"] = "https://drive.google.com/file/d/1pWrlexSfyJMGMSeEYdHIe06n0oiOTnQR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 2-step function machine does two operations in order, so the order can change the output, and you find a missing input by doing the inverse operations in reverse order.</p>
<div class="dnm"><b>Do not miss:</b> two functions run left to right. A different order can give a different output. Backwards: start at the output and undo the last box first.</div>
<h4>Key model</h4><p>Two linked boxes: input → [op] → [op] → output, with a small box for the number carried between the steps and red curved arrows for the inverse.</p>
<h4>Avoid</h4><p>Writing the machine as algebra (2n + 1): that is Step 3. Keep it as machines and arithmetic.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: times facts (fluency), order of operations (last week), 4-digit × 1-digit (last month), rounding (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1-step machine (Step 1): 5 → × 3 → 15.</li><li>Inverse operations: × 5 is undone by ÷ 5.</li><li>Run a 1-step machine backwards: ? → − 8 → 2, the input is 10.</li></ul>
<div class="dnm"><b>Gate:</b> if inverse operations are not secure, backward work will fail. Rehearse “What undoes this?” for ×, ÷, +, − before the lesson. instructional assistant pre-teach: 1-step machines with a missing function, then feed one output into the next machine.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>function</b> = a rule</li><li><b>inverse</b> = the operation that undoes it</li><li><b>in order</b> = one box, then the next</li></ul>
<h4>Teacher words</h4><ul><li>“Do the first box, then carry that number into the next box.”</li><li>“To find the input, start at the output and undo the last box first.”</li><li>“Same functions: does the order change the answer? Try both.”</li><li>“What single step would give the same output?”</li></ul>
<h4>Routine</h4><p>Read it, run box 1, carry the number, run box 2, say it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap a 1-step machine.</li><li>Run a 2-step machine forwards: box 1, carry the number, box 2.</li><li>Run it backwards: start at the output, undo the last box first, then the first.</li><li>Compare × 2 then + 1 with + 1 then × 2: the outputs differ.</li><li>Test when order is safe: two multiplications.</li><li>Only then combine two steps into one. No algebra yet.</li></ol>
<h4>Watch for</h4><ul><li><b>“Order never matters”:</b> “Run 1 through × 2 + 1 and + 1 × 2. 3 or 4?” Let the two answers speak.</li><li><b>Undoing in the wrong order (÷ 2 before − 1):</b> “Undo the last box first.” Point to the red arrows.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A does box 1, partner B does box 2; swap. Stem: “First I ___, then I ___.”</p>
<h4>Watch for</h4><ul><li><b>Doing both steps in one go and losing the middle number:</b> write it in the small box.</li><li><b>Always combining 2 steps into 1:</b> “Can × 5 then + 4 be one step? Try an input.” No.</li></ul>
<h4>If stuck</h4><p>Cover box 2 while doing box 1. Use small inputs (1, 2, 3) first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students write the middle number in the small box every time.</p>
<h4>Skip if overloaded</h4><p>Protect: run forwards, run backwards (inverse in reverse order), and “order can matter”. Reduce or skip: the one-step and ticket problems until forwards and backwards are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 → × 5 → + 4 → 19. Shows: runs a 2-step machine forwards.</li><li>× 5 then − 4 gives 51: undo − 4 (51 + 4 = 55), then undo × 5 (55 ÷ 5 = 11). Shows: finds a missing input with the inverse in reverse order.</li></ul>
<h4>Show call</h4><p>Show × 3 → − 1 and − 1 → × 3 with input 4 (outputs 11 and 9). “Same functions. Why are the outputs different?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I ___, that gives ___, then I ___.” · “To undo it I ___ first, then ___.”</p><h4>Support</h4><p>A times table square on the table. The small box between the steps holds the middle number.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow a multiplication chart. Box 2: “Multiply before you add.” Box 4: a number line from 3 to 4 in tenths.")
for p, g in zip(L["prereq"], [
    _gd(point="A 1-step machine: do the rule to the input.", say="“5 goes in. The rule is × 3. What comes out?”", student="“If the input is 5, then the output is 15.”",
        ell="Point: input, function, output. Frame: “If the input is ___, then the output is ___.”",
        tier2="Times table square, or count in 3s on fingers: 3, 6, 9, 12, 15.",
        watch="Writing 8 (5 + 3). Say: “Read the sign. Times or plus?”",
        stuck="If insecure, run single machines on whiteboards before the lesson."),
    _gd(point="× is undone by ÷.", say="“What undoes × 5?”", ell="“Undo”: do it, then undo it (step forward, step back).",
        tier2="Forced choice with counters: make 5 groups of 1, then ask “Do I × or ÷ to get back to 1?”",
        watch="Choosing × 5 (the same operation). Say: “Times again makes it bigger. What brings it back?”", stuck="Gate: pair each operation with its inverse before backward work."),
    _gd(point="Run a 1-step machine backwards with the inverse.", say="“− 8 got us to 2. What undoes − 8?”",
        ell="Trace the arrow and say “backwards”. Frame: “To find the input, I do + 8.”",
        watch="2 − 8 (the same operation). Say: “Is the input bigger or smaller than 2?”", tier2="Trace the arrow back from the output to the input with a finger."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: function, inverse and in order.", point="Two functions run in order, left to right. Carry the middle number from box 1 to box 2.",
                       ell="Pre-teach 3 words only: function, inverse, in order. Point to box 1, then box 2, tracing the arrow, before saying the rule.",
                       student="“First I ___, then I ___.” and “To undo it I ___ first, then ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: write the middle number in the small box between the steps. Cover box 2 while doing box 1.")
for p, g in zip(L["ido"], [
    _gd(point="Run forwards: box 1, carry the number, box 2.", say="“Do the first box, then carry that number into the next box.”", student="“First I × 2, that gives 6, then I + 1. The output is 7.”",
        ell="Gesture: finger moves box 1, small box, box 2. Pre-teach “carry” = take it to the next box.",
        tier2="Write the 6 in the small box before going on.", watch="Doing + 1 first (3 + 1 = 4, 4 × 2 = 8). Say: “Left to right. Which box is first?”"),
    _gd(point="Run backwards: start at the output, undo the last box first.", say="“The last box was + 1. Undo it first: − 1. Then undo × 2: ÷ 2.”", student="“To undo it I − 1 first, then ÷ 2.”",
        ell="Point to the red arrows right to left.",
        tier2="Cover the first box. Undo only the last box, write 10, then uncover.",
        watch="Undoing in the wrong order: 11 ÷ 2 first. Response: “Undo the last box first.”", stuck="Check forwards: 5 × 2 = 10, 10 + 1 = 11."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Order can change the output: 3 and 4.", say="“Same functions, different order. Is the answer the same?”", student="“The order matters because × and + are different.”",
        ell="Partner A runs the top machine, partner B the bottom; compare.",
        tier2="Two counters for input 1 on each machine. Act out × 2 and + 1 with real counters.",
        watch="Saying both are 3 without running the bottom. Say: “Run it. Do not guess.”",
        reveals="Students who say the outputs match are over-generalizing (the WR-flagged error). Let the 3 and 4 speak."),
    _gd(point="A table runs the same 2-step machine on every input.", student="“First I × 5, that gives ___, then I + 2.”", ell="Partner A does box 1, partner B does box 2.",
        tier2="Do one row at a time and write the middle number beside the row.",
        watch="Adding 5 each time from the last output and not using the machine for 10."),
    _gd(point="Backwards with + and −: undo the last box first.", say="“What was the last box? What undoes − 3?”", student="“To undo it I + 3 first, then − 10.”",
        ell="Frame: “The last box was ___. I undo it with ___.” Choral, then partners.",
        tier2="Number line: from 8 jump forward 3 to 11, then back 10 to 1.",
        watch="Starting with − 10 (wrong order).", stuck="Write the inverse in each red box before calculating."),
    _gd(point="Two multiplications: the order does not matter, and they make one step (× 4 × 6 = × 24 = × 2 × 12).", say="“Only multiplying? Order is safe. What single step gives the same output?”",
        student="“They are the same because both are × 24.”",
        ell="Pre-teach “same” and “one step”. Frame: “Both machines are × ___.”",
        watch="Writing × 10 (adding 4 + 6). Or thinking every 2-step machine reduces: × 5 then + 4 cannot.", tier2="Use input 1 to test: 1 × 4 × 6 = 24."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Forwards: × then +.",
        steps="1. Box 1: 2 × 5 = 10. 2. Write 10 in the small box. 3. Box 2: 10 + 2 = 12. 4. Say “First I × 5, that gives 10, then I + 2.”",
        tell="“Go left to right. Write the middle number in the small box before box 2.”",
        ell="Frame: “First I ___, that gives ___, then I ___.” Say it to a partner.",
        tier2="Write the middle number (10) in the small box.", watch="2 + 2 = 4, 4 × 5 (wrong order). Say: “Which box comes first?”"),
    _gd(point="★ Forwards: − then ÷.",
        steps="1. Box 1: 13 − 3 = 10. 2. Write 10 in the small box. 3. Box 2: 10 ÷ 2 = 5.",
        tell="“Do the minus box first. Look out: the second box uses the new number, not 13.”",
        ell="Point and say “minus, then divide”. Gesture: take away, then chop.",
        watch="13 ÷ 2 first. Say: “Left to right. What is box 1?”", tier2="Cover box 2 while doing box 1."),
    _gd(point="★ Several inputs, one machine; the last row goes backwards.",
        steps="1. Rows with an input: × 5, then + 4. 2. Last row has the output 39: go backwards. 3. Undo + 4: 39 − 4 = 35. 4. Undo × 5: 35 ÷ 5 = 7.",
        tell="“Check each row: is the input or the output missing? Look out for the last row.”",
        ell="Point to the “in” and “out” columns. Frame: “The output is given, so I go backwards.”",
        tier2="Do one row at a time. Times table square for × 5 and ÷ 5.",
        watch="Doing × 5 + 4 on 39: “Is 39 an input or an output?”", stuck="Last row: undo + 4 first (35), then undo × 5 (7)."),
    _gd(point="★★ Backwards: undo + 4 first, then undo × 3.",
        steps="1. Start at the output: 19. 2. Undo the last box (+ 4): 19 − 4 = 15. 3. Undo the first box (× 3): 15 ÷ 3 = 5. 4. Check forwards: 5 × 3 + 4 = 19.",
        tell="“Start at the output and undo the last box first. Write the inverse in each red box.”",
        ell="Trace the red arrows right to left. Frame: “To undo it I ___ first, then ___.”",
        tier2="Cover box 1. Undo + 4 only, write 15, then uncover.",
        student="“To undo it I − 4 first, then ÷ 3.”", watch="19 ÷ 3 first (wrong order, not a whole number). Say: “Not a whole number? Check the order.”"),
    _gd(point="★★ Backwards: undo × 4 first, then undo − 3.",
        steps="1. Start at 40. 2. Undo × 4: 40 ÷ 4 = 10. 3. Undo − 3: 10 + 3 = 13. 4. Check forwards: 13 − 3 = 10, 10 × 4 = 40.",
        tell="“The last box is × 4, so undo it first with ÷ 4. Look out: − 3 is undone by + 3.”",
        ell="Say each pair: “times 4, divide by 4”, “minus 3, plus 3”.",
        tier2="Forced choice for each red box: “÷ 4 or × 4?”, then “+ 3 or − 3?”",
        watch="40 + 3 first, or 10 − 3 = 7 (the same operation).", stuck="Check forwards: 13 − 3 = 10, 10 × 4 = 40."),
    _gd(point="★★ Order changes the output: 7 and 15.",
        steps="1. Run the top: 1 × 5 = 5, 5 + 2 = 7. 2. Run the bottom: 1 + 2 = 3, 3 × 5 = 15. 3. Compare: 7 and 15. 4. Decide if Talal is correct.",
        tell="“Run both machines before you decide. Do not guess from the boxes.”",
        ell="Frame: “Talal is ___ because the outputs are ___ and ___.”",
        tier2="Real counters for input 1. Act out each machine.",
        watch="Agreeing with Talal because the same boxes are used. Say: “Run them. What did you get?”",
        student="“Talal is wrong. The outputs are 7 and 15. The order matters.”", reveals="Over-generalizing “order never matters”."),
    _gd(point="★★★ Reduce 2 steps to 1 and check with an input.",
        steps="1. Pick an input, like 1. 2. Run both steps. 3. Ask “What one step gets the same output?” 4. Test it on a second input.",
        tell="“Use a small input like 1 or 2 to test. Look out: × then × combine by multiplying.”",
        ell="Frame: “× 5 then × 2 is the same as × ___.” Pre-teach “the same as”.",
        watch="× 5 then × 2 written as × 7 (adding the numbers). Say: “Try input 1. Do you get 7 or 10?”", reveals="× and × combine by multiplying; + and − combine by adding and subtracting.", tier2="Skip if overloaded."),
    _gd(point="★★★ A word problem is a 2-step machine: tickets × 3, then + 2.",
        steps="1. Tickets: 4 × 3 = 12. 2. Add delivery: 12 + 2 = 14. 3. Write QR 14.",
        tell="“Delivery is paid one time. Do the tickets first, then add the delivery.”",
        ell="Pre-teach “ticket”, “delivery”, “each”. Point to the × 3 box: “QR 3 for each ticket”.",
        student="“First I × 3, that gives 12, then I + 2.”", watch="Forgetting delivery, or adding it to each ticket (4 × 5 = 20). Say: “Delivery is paid one time. Which box is it?”", tier2="Draw 4 tickets with QR 3 on each, then 1 delivery box. Skip if overloaded.", reveals="Stretch: Saad pays QR 20. How many tickets? Backwards: 20 − 2 = 18, 18 ÷ 3 = 6."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Forwards: 3 × 5 = 15, 15 + 4 = 19.",
        ell="Read the stem aloud once: “The output is ___.”",
        tier2="Remind them to use the small box for 15. Times table square on the table.",
        watch="3 + 4 = 7, 7 × 5 = 35 (wrong order). Note it for the pre-teach.",
        reveals="Runs a 2-step machine forwards in order."),
    _gd(point="Backwards: 51 + 4 = 55, 55 ÷ 5 = 11.",
        ell="Point to the red arrows and say “backwards, last box first” once before they start.",
        tier2="Cover box 1 so they undo − 4 first.",
        watch="51 ÷ 5 first (not a whole number), or 51 − 4 (the same operation).",
        reveals="Finds a missing input with the inverse in reverse order. Students who write 51 ÷ 5 first need the red-arrow routine again."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
FM = lambda inp, rules, out, **k: dict(k="functionmachine", input=inp, rules=rules, output=out, **k)
add_intros(L,
    prereq=["In this problem we run a 1-step machine.", "In this problem we find what undoes × 5.", "In this problem we find the input of a 1-step machine."],
    ido=["In this problem we find the output. We do the first box, then the next box.", "In this problem we find the input. We undo the last box first."],
    wedo=["In this problem we change the order of 2 boxes. We compare the outputs.", "In this problem we use 1 machine to complete a table.",
          "In this problem we find the input. We undo − 3, then + 10.", "In this problem we compare 2 machines that only multiply."],
    youdo=["In this problem we find the output: × 5, then + 2.", "In this problem we find the output: − 3, then ÷ 2.",
           "In this problem we complete a table with a 2-step machine.", "In this problem we find the input. We undo + 4, then × 3.",
           "In this problem we find the input. We undo × 4, then − 3.", "In this problem we check Talal. Does the order matter?",
           "In this problem we write 2 steps as 1 step.", "In this problem a 2-step machine finds the cost of tickets."],
    exit=["In this problem we find the output.", "In this problem we find the input."])
add_tools(L, "prereq", [[FM(5, ["× 3"], "?", answer=15)], [{"k": "multchart", "col": 5}], [FM("?", ["− 8"], 2, answer=10)]])
add_tools(L, "ido", [[FM(3, ["× 2", "+ 1"], "?", answer=7)], [FM("?", ["× 2", "+ 1"], 11, answer=5)]])
add_tools(L, "wedo", [[FM(1, ["× 2", "+ 1"], "?", answer=3), FM(1, ["+ 1", "× 2"], "?", answer=4)],
                      [{"k": "ruletable", "inputs": [1, 2, 3, 10], "rule": "× 5, + 2"}],
                      [FM("?", ["+ 10", "− 3"], 8, answer=1), {"k": "numberline", "from": 0, "to": 12, "jumps": [[8, 11, "+ 3"], [11, 1, "− 10"]]}],
                      [FM(2, ["× 4", "× 6"], "?", answer=48), FM(2, ["× 2", "× 12"], "?", answer=48)]])
add_tools(L, "youdo", [[FM(2, ["× 5", "+ 2"], "?", answer=12)], [FM(13, ["− 3", "÷ 2"], "?", answer=5)],
                       [{"k": "ruletable", "inputs": [1, 5, 8, "?"], "outputs": ["?", "?", "?", 39], "rule": "× 5, + 4"}],
                       [FM("?", ["× 3", "+ 4"], 19, answer=5)], [FM("?", ["− 3", "× 4"], 40, answer=13)],
                       [FM(1, ["× 5", "+ 2"], "?", answer=7), FM(1, ["+ 2", "× 5"], "?", answer=15)],
                       [FM(1, ["× 5", "× 2"], "?", answer=10)], [FM(4, ["× 3", "+ 2"], "?", answer=14), {"k": "coins", "bills": [1, 1, 1], "price": "QR 3"}]])
add_tools(L, "exit", [[FM(3, ["× 5", "+ 4"], "?", answer=19)], [FM("?", ["× 5", "− 4"], 51, answer=11)]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'<p class="big">7 × 8 = {BOX}</p>', a="56", slide="7 × 8 = ___", strand="Times facts", when="fluency", calc=True),
    dict(q=f'<p class="big">4 + 3 × 5 = {BOX}</p>', a="19", slide="4 + 3 × 5 = ___", strand="Order of operations", when="last week", calc=True),
    dict(q=f'<p class="big">1,236 × 4 = {BOX}</p>', a="4,944", slide="1,236 × 4 = ___", strand="Multiply", when="last month", calc=True),
    dict(q=f'Round 3.47 to the nearest tenth.{choices([3.4, 3.5, 3.0])}', a="3.5", slide="Round 3.47 to the nearest tenth: 3.4, 3.5 or 3.0?", strand="Round decimals", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will use 2-step function machines. We do the boxes in order. We work backwards to find the input."


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


NL = lambda a, b, st=1, **k: dict(k="numberline", **{"from": a, "to": b, "step": st}, **k)
_cards("prereq", [
    _sup(["Make 5 groups of 3 cubes.", "The machine puts 3 in each of the 5 groups.", "Count all the cubes: 15."],
         ["Draw 5 jumps of 3 on a number line.", "0, 3, 6, 9, 12, 15."], "“× 3 means 5 groups of 3. 5 goes in, 15 comes out.”",
         [FM(5, ["× 3"], "?", answer=15), {"k": "equalgroups", "groups": 5, "each": 3, "total": 15}]),
    _sup(["Make 1 group of 2 cubes. × 5: make 5 groups of 2 (10 cubes).", "Share the 10 cubes into 5 groups: 2 in each.", "÷ 5 took us back to 2."],
         ["Draw the bar: 5 parts of 2 make 10.", "÷ 5 finds 1 part again."], "“× 5 makes 5 groups. ÷ 5 shares into 5 groups. It undoes it.”",
         [{"k": "equalgroups", "groups": 5, "each": 2, "total": 10}, {"k": "multchart", "col": 5}]),
    _sup(["Hold the 2 cubes that came out.", "− 8 took 8 away. Put 8 cubes back: + 8.", "Count: 10 cubes went in."],
         ["Number line: start at 2, jump forwards 8 to 10."], "“8 were taken away. Put them back to find what went in.”",
         [FM("?", ["− 8"], 2, answer=10), NL(0, 12, marks=[2, 10], jumps=[[2, 10, "+ 8"]])]),
])
_cards("ido", [
    _sup(["Put 3 cubes in the input box.", "× 2: make 2 groups of 3. Write 6 in the small box.", "+ 1: add 1 cube. 7 cubes come out."],
         ["Bar model: 2 bars of 3 make 6.", "Add 1 more square: 7."], "“Box 1 first. The new number goes into box 2.”",
         [FM(3, ["× 2", "+ 1"], "?", answer=7), {"k": "counters", "n": 7, "rows": 3}]),
    _sup(["Hold 11 cubes (the output).", "Undo + 1: take 1 away. 10 cubes.", "Undo × 2: share 10 into 2 groups. 5 in each."],
         ["Number line: 11 back 1 to 10.", "Bar of 10 cut into 2 equal parts: 5."], "“We walk back through the machine. The last box is undone first.”",
         [FM("?", ["× 2", "+ 1"], 11, answer=5), {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}]),
])
_cards("wedo", [
    _sup(["Top: 1 cube, × 2 is 2 cubes, + 1 is 3 cubes.", "Bottom: 1 cube, + 1 is 2 cubes, × 2 is 4 cubes.", "Put the two towers side by side: 3 and 4."],
         ["Draw both machines with the small box filled: 2 then 3; 2 then 4."], "“Same boxes, different order. Count the towers: not the same.”",
         [FM(1, ["× 2", "+ 1"], "?", answer=3), FM(1, ["+ 1", "× 2"], "?", answer=4)]),
    _sup(["Input 1: make 5 groups of 1 cube, add 2: 7.", "Input 2: 5 groups of 2 (10), add 2: 12.", "Do 3 the same way: 17."],
         ["Table with a middle row: 5, 10, 15, 50.", "Add 2 to each: 7, 12, 17, 52."], "“Every input goes through the same 2 boxes. Write the middle number first.”",
         [{"k": "ruletable", "inputs": [1, 2, 3, 10], "rule": "× 5 + 2", "outputs": ["?", "?", "?", "?"]}, {"k": "multchart", "col": 5}]),
    _sup(["Hold 8 cubes (the output).", "Undo − 3: put 3 back. 11 cubes.", "Undo + 10: take 10 away. 1 cube."],
         ["Number line: 8 forwards 3 to 11, then back 10 to 1."], "“Undo − 3 with + 3. Undo + 10 with − 10.”",
         [FM("?", ["+ 10", "− 3"], 8, answer=1), NL(0, 12, marks=[1, 8, 11], jumps=[[8, 11, "+ 3"], [11, 1, "− 10"]])]),
    _sup(["Top: 2 cubes, × 4 is 8, × 6 is 6 groups of 8 = 48.", "Bottom: 2 cubes, × 2 is 4, × 12 is 12 groups of 4 = 48.", "Both make 48."],
         ["Array: 2 rows of 24 = 48.", "× 4 × 6 is 24 groups; × 2 × 12 is 24 groups too."], "“Only multiplying? Both machines make 24 times as many.”",
         [FM(2, ["× 4", "× 6"], "?", answer=48), FM(2, ["× 2", "× 12"], "?", answer=48), {"k": "array", "rows": 2, "cols": 24, "showTotal": True}]),
])
_cards("youdo", [
    _sup(["Put 2 cubes in.", "× 5: make 5 groups of 2 (10).", "+ 2: add 2 cubes. 12."],
         ["Bar model: 5 bars of 2 = 10, then 2 more."], "“Box 1 makes 10. Box 2 adds 2 to the 10.”",
         [FM(2, ["× 5", "+ 2"], "?", answer=12), {"k": "equalgroups", "groups": 5, "each": 2, "total": 10}]),
    _sup(["Put 13 cubes in.", "− 3: take 3 away. 10 left.", "÷ 2: share 10 into 2 groups. 5 in each."],
         ["Number line: 13 back 3 to 10.", "Bar of 10 cut into 2 parts of 5."], "“Box 2 uses 10, the new number, not 13.”",
         [FM(13, ["− 3", "÷ 2"], "?", answer=5), {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}]),
    _sup(["Input 1: 5 groups of 1 cube, add 4: 9.", "Do 5 and 8 the same way: 29, 44.", "Output 39: take 4 away (35), share into 5 groups: 7."],
         ["Table with a middle row: 5, 25, 40, 35.", "Last row: arrows go backwards."], "“The last row gives the output. Walk back through the machine.”",
         [{"k": "ruletable", "inputs": [1, 5, 8, "?"], "outputs": ["?", "?", "?", 39], "rule": "× 5 + 4"}, {"k": "multchart", "col": 5}]),
    _sup(["Hold 19 cubes.", "Undo + 4: take 4 away. 15.", "Undo × 3: share 15 into 3 groups. 5 in each."],
         ["Bar of 19: cut off 4, then cut 15 into 3 equal parts of 5."], "“+ 4 was last, so we undo it first.”",
         [FM("?", ["× 3", "+ 4"], 19, answer=5), {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}]),
    _sup(["Hold 40 cubes in 4 equal groups.", "Undo × 4: keep 1 group. 10.", "Undo − 3: add 3 back. 13."],
         ["Bar of 40 in 4 parts of 10.", "Number line: 10 forwards 3 to 13."], "“× 4 was last. ÷ 4 undoes it. Then + 3 undoes − 3.”",
         [FM("?", ["− 3", "× 4"], 40, answer=13), {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": "?", "answer": 10}, NL(0, 15, marks=[10, 13], jumps=[[10, 13, "+ 3"]])]),
    _sup(["Top: 1 cube, × 5 is 5, + 2 is 7.", "Bottom: 1 cube, + 2 is 3, × 5 is 15.", "Put the towers side by side: 7 and 15."],
         ["Draw both machines. Fill the small boxes: 5 and 3."], "“Talal guessed. We run both machines and check.”",
         [FM(1, ["× 5", "+ 2"], "?", answer=7), FM(1, ["+ 2", "× 5"], "?", answer=15)]),
    _sup(["Input 1 cube. × 5 then × 2: 10 cubes. One step: × 10.", "Input 1. + 12 then − 2: 11. That is 1 + 10.", "Input 1. × 8 (8) then ÷ 2 (4): × 4."],
         ["Array: 5 groups of 2 make 10 groups of 1.", "Number line: + 12 then back 2 lands 10 to the right."], "“Try input 1. What one step gets the same output?”",
         [FM(1, ["× 5", "× 2"], "?", answer=10), FM(1, ["+ 12", "− 2"], "?", answer=11), FM(1, ["× 8", "÷ 2"], "?", answer=4)]),
    _sup(["4 tickets: lay QR 3 under each ticket (QR 12).", "Add the QR 2 delivery one time.", "Count: QR 14."],
         ["Bar model: 4 parts of 3, then 1 part of 2.", "Total 14."], "“Each ticket costs 3, so × 3. Delivery is paid one time, so + 2.”",
         [FM(4, ["× 3", "+ 2"], "?", answer=14), {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 14"}]),
])
_cards("exit", [
    _sup(["Put 3 cubes in.", "× 5: 5 groups of 3 (15).", "+ 4: add 4 cubes. 19."],
         ["Number line: 5 jumps of 3 to 15, then + 4 to 19."], "“Box 1 makes 15. Box 2 adds 4.”",
         [FM(3, ["× 5", "+ 4"], "?", answer=19), NL(0, 20, marks=[15, 19], jumps=[[15, 19, "+ 4"]])]),
    _sup(["Hold 51 cubes.", "Undo − 4: put 4 back. 55.", "Undo × 5: share 55 into 5 groups. 11 in each."],
         ["Number line: 51 forwards 4 to 55.", "Bar of 55 in 5 parts of 11."], "“− 4 was last, so undo it first with + 4.”",
         [FM("?", ["× 5", "− 4"], 51, answer=11), {"k": "barmodel", "mode": "share", "total": 55, "groups": 5, "each": "?", "answer": 11}]),
])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["Read 7 × 8.", "Use a fact you know: 7 × 4 = 28.", "Double it: 28 + 28 = 56."],
        point="7 × 8 is 8 groups of 7. Two groups of 7 × 4 make it, so double 28.", ell="Frame: “7 times 8 is ___.”",
        tier2="Multiplication chart: read down the 8 column to row 7.", watch="Writing 54 or 48. Ask: “What is 7 × 4? Double it.”",
        tools=[{"k": "multchart", "col": 8, "row": 7}],
        support=dict(concrete=["Make 8 rows of 7 counters.", "Split it into 2 halves of 4 rows (28 each).", "28 + 28 = 56."],
                     visual=["Array 7 by 8 with a line after 4 columns."], say="“Half the array is 28. Two halves make 56.”",
                     tools=[{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we use the order of operations.", steps=["Find the × first: 3 × 5 = 15.", "Then add: 4 + 15 = 19."],
        point="Multiply before we add, so 3 × 5 is one group of 15 that we add to 4.", ell="Frame: “First I ___, then I ___.”",
        tier2="Circle 3 × 5 before starting.", watch="35 (adding first: 7 × 5). Ask: “Which do we do first?”",
        tools=[{"k": "expression", "expr": "4 + 3 × 5"}],
        support=dict(concrete=["Make 3 groups of 5 cubes (15).", "Put 4 more cubes next to them.", "Count: 19."],
                     visual=["Bar model: 4, then 3 bars of 5.", "4 + 15 = 19."], say="“3 × 5 is the groups. Then we add the 4 extra.”",
                     tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 15], "answer": 19}])),
    _gd(intro="In this box we multiply a 4-digit number by 4.", steps=["Write it in columns.", "4 ones × 4 = 24: write 4, exchange 20 ones for 2 tens.", "Go on: tens, hundreds, thousands.", "Answer 4,944."],
        point="We multiply each place value: 1,000 × 4, 200 × 4, 30 × 4 and 6 × 4, then add them.", ell="Frame: “___ times 4 is ___.”",
        tier2="Partition first: 4,000 + 800 + 120 + 24.", watch="Forgetting the carried 2 tens (4,924).",
        tools=[{"k": "column", "op": "×", "a": "1,236", "b": 4}],
        support=dict(concrete=["Show 1,236 with place value counters.", "Make 4 copies of it.", "Exchange 10 ones for 1 ten; count 4,944."],
                     visual=["Area model: 1,000 | 200 | 30 | 6 by 4.", "4,000 + 800 + 120 + 24 = 4,944."], say="“4 groups of 1,236. We multiply each part, then add.”",
                     tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,236"}, {"k": "column", "op": "×", "a": "1,236", "b": 4}])),
    _gd(intro="In this box we round a decimal to the nearest tenth.", steps=["3.47 is between 3.4 and 3.5.", "Look at the hundredths: 7.", "7 is 5 or more, so round up to 3.5."],
        point="3.47 is closer to 3.5 than to 3.4 on the number line: 3 hundredths away, not 7.", ell="Frame: “3.47 is closer to ___.”",
        tier2="Number line from 3.4 to 3.5 in hundredths.", watch="Choosing 3.0 (rounding to the whole number).",
        tools=[NL(3.4, 3.5, 0.01, decimals=2, marks=[3.47])],
        support=dict(concrete=["Shade 3.47 on decimal grids: 3 wholes and 47 hundredths.", "47 is closer to 50 than to 40.", "So 3.47 is closer to 3.5."],
                     visual=["Number line 3.4 to 3.5. Mark 3.47.", "Count steps to each end: 7 and 3."], say="“Which tenth is closer? 3.5 is only 3 hundredths away.”",
                     tools=[NL(3.4, 3.5, 0.01, decimals=2, marks=[3.47]), {"k": "decimalgrid", "shaded": 47}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# functionmachine ruletable barmodel numberline equalgroups multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "expression", "expr": "4 + 3 × 5"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 15], "answer": 19}],
        [{"k": "column", "op": "×", "a": "1,236", "b": 4}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,236"}, {"k": "base10", "a": 1236, "op": "show"}],
        [{"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "marks": [3.47]}, {"k": "decimalgrid", "shaded": 47}, {"k": "zoomline", "n": "3.47", "round": "0.1"}],
    ],
    "prereq": [
        [{"k": "functionmachine", "input": 5, "rules": ["× 3"], "output": "?", "answer": 15}, {"k": "ruletable", "rule": "× 3", "inputs": [5, 6, 7, 8]}, {"k": "equalgroups", "groups": 5, "each": 3, "total": 15}],
        [{"k": "equalgroups", "groups": 5, "each": 2, "total": 10}, {"k": "multchart", "col": 5}, {"k": "array", "rows": 5, "cols": 2, "showTotal": True}],
        [{"k": "functionmachine", "input": "?", "rules": ["− 8"], "output": 2, "answer": 10}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [2, 10], "jumps": [[2, 10, "+ 8"]]}],
    ],
    "ido": [
        [{"k": "functionmachine", "input": 3, "rules": ["× 2", "+ 1"], "output": "?", "answer": 7}, {"k": "ruletable", "rule": "× 2 + 1", "inputs": [3, 4, 5, 6]}, {"k": "sharemat", "total": 7, "mode": "fair", "pairs": True}],
        [{"k": "functionmachine", "input": "?", "rules": ["× 2", "+ 1"], "output": 11, "answer": 5}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}, {"k": "barbuilder", "story": "Find the input. Start at the output. Undo the last box first.", "target": {"mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5, "k": "barmodel"}}],
    ],
    "wedo": [
        [{"k": "functionmachine", "input": 1, "rules": ["× 2", "+ 1"], "output": "?", "answer": 3}, {"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4]}],
        [{"k": "functionmachine", "input": 1, "rules": ["× 5", "+ 2"], "output": "?"}, {"k": "ruletable", "inputs": [1, 2, 3, 10], "rule": "× 5, + 2"}, {"k": "multchart", "col": 5}],
        [{"k": "functionmachine", "input": "?", "rules": ["+ 10", "− 3"], "output": 8, "answer": 1}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[8, 11, "+ 3"], [11, 1, "− 10"]]}],
        [{"k": "functionmachine", "input": 2, "rules": ["× 4", "× 6"], "output": "?", "answer": 48}, {"k": "ruletable", "rule": "× 4 × 6", "inputs": [2, 3, 4, 5]}, {"k": "areamodel", "a": 2, "b": 24, "split": [[2], [10, 14]]}],
    ],
    "youdo": [
        [{"k": "functionmachine", "input": 2, "rules": ["× 5", "+ 2"], "output": "?", "answer": 12}, {"k": "ruletable", "rule": "× 5 + 2", "inputs": [2, 3, 4, 5]}, {"k": "equalgroups", "groups": 5, "each": 2, "total": 10}],
        [{"k": "functionmachine", "input": 13, "rules": ["− 3", "÷ 2"], "output": "?", "answer": 5}, {"k": "ruletable", "rule": "− 3 ÷ 2", "inputs": [13, 14, 15, 16]}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}],
        [{"k": "functionmachine", "input": 1, "rules": ["× 5", "+ 4"], "output": "?"}, {"k": "ruletable", "inputs": [1, 5, 8, "?"], "outputs": ["?", "?", "?", 39], "rule": "× 5, + 4"}, {"k": "multchart", "col": 5}],
        [{"k": "functionmachine", "input": "?", "rules": ["× 3", "+ 4"], "output": 19, "answer": 5}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}, {"k": "barbuilder", "story": "Find the input. Undo the last box first.", "target": {"mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5, "k": "barmodel"}}],
        [{"k": "functionmachine", "input": "?", "rules": ["− 3", "× 4"], "output": 40, "answer": 13}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": "?", "answer": 10}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "marks": [10, 13], "jumps": [[10, 13, "+ 3"]]}],
        [{"k": "functionmachine", "input": 1, "rules": ["× 5", "+ 2"], "output": "?", "answer": 7}, {"k": "ruletable", "rule": "× 5 + 2", "inputs": [1, 2, 3, 4]}],
        [{"k": "functionmachine", "input": 1, "rules": ["× 5", "× 2"], "output": "?", "answer": 10}, {"k": "ruletable", "rule": "× 5 × 2", "inputs": [1, 2, 3, 4]}],
        [{"k": "functionmachine", "input": 4, "rules": ["× 3", "+ 2"], "output": "?", "answer": 14}, {"k": "ruletable", "rule": "× 3 + 2", "inputs": [4, 5, 6, 7]}],
    ],
    "exit": [
        [{"k": "functionmachine", "input": 3, "rules": ["× 5", "+ 4"], "output": "?", "answer": 19}, {"k": "ruletable", "rule": "× 5 + 4", "inputs": [3, 4, 5, 6]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [15, 19], "jumps": [[15, 19, "+ 4"]]}],
        [{"k": "functionmachine", "input": "?", "rules": ["× 5", "− 4"], "output": 51, "answer": 11}, {"k": "barmodel", "mode": "share", "total": 55, "groups": 5, "each": "?", "answer": 11}, {"k": "barbuilder", "story": "Find the input. × 5, then − 4, output 51.", "target": {"mode": "share", "total": 55, "groups": 5, "each": "?", "answer": 11, "k": "barmodel"}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 15], "answer": 19}, {"k": "expression", "expr": "4 + 3 × 5"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,236"}, {"k": "areamodel", "a": 1236, "b": 4, "split": "place"}),
        ({"k": "decimalgrid", "shaded": 47}, {"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "marks": [3.47]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 15, "groups": 5, "mode": "share"}, {"k": "functionmachine", "input": 5, "rules": ["× 3"], "output": "?", "answer": 15}),
        ({"k": "sharemat", "total": 10, "groups": 5, "mode": "share"}, {"k": "equalgroups", "groups": 5, "each": 2, "total": 10}),
        ({"k": "functionmachine", "input": "?", "rules": ["− 8"], "output": 2, "answer": 10}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [2, 10], "jumps": [[2, 10, "+ 8"]]}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 7, "mode": "fair", "pairs": True}, {"k": "functionmachine", "input": 3, "rules": ["× 2", "+ 1"], "output": "?", "answer": 7}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}),
    ],
    "wedo": [
        ({"k": "functionmachine", "input": 1, "rules": ["× 2", "+ 1"], "output": "?", "answer": 3}, {"k": "ruletable", "rule": "× 2 + 1", "inputs": [1, 2, 3, 4]}),
        ({"k": "ruletable", "inputs": [1, 2, 3, 10], "rule": "× 5 + 2", "outputs": ["?", "?", "?", "?"]}, {"k": "multchart", "col": 5}),
        ({"k": "functionmachine", "input": "?", "rules": ["+ 10", "− 3"], "output": 8, "answer": 1}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [1, 8, 11], "jumps": [[8, 11, "+ 3"], [11, 1, "− 10"]]}),
        ({"k": "counters", "n": 48, "rows": 24}, {"k": "array", "rows": 2, "cols": 24, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 10, "groups": 5, "mode": "share"}, {"k": "functionmachine", "input": 2, "rules": ["× 5", "+ 2"], "output": "?", "answer": 12}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}),
        ({"k": "ruletable", "inputs": [1, 5, 8, "?"], "outputs": ["?", "?", "?", 39], "rule": "× 5 + 4"}, {"k": "multchart", "col": 5}),
        ({"k": "sharemat", "total": 15, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}),
        ({"k": "sharemat", "total": 40, "groups": 4, "mode": "share"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "marks": [10, 13], "jumps": [[10, 13, "+ 3"]]}),
        ({"k": "functionmachine", "input": 1, "rules": ["× 5", "+ 2"], "output": "?", "answer": 7}, {"k": "ruletable", "rule": "× 5 + 2", "inputs": [1, 2, 3, 4]}),
        ({"k": "functionmachine", "input": 1, "rules": ["× 5", "× 2"], "output": "?", "answer": 10}, {"k": "ruletable", "rule": "× 5 × 2", "inputs": [1, 2, 3, 4]}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 14"}, {"k": "functionmachine", "input": 4, "rules": ["× 3", "+ 2"], "output": "?", "answer": 14}),
    ],
    "exit": [
        ({"k": "functionmachine", "input": 3, "rules": ["× 5", "+ 4"], "output": "?", "answer": 19}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [15, 19], "jumps": [[15, 19, "+ 4"]]}),
        ({"k": "sharemat", "total": 55, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 55, "groups": 5, "each": "?", "answer": 11}),
    ],
})
