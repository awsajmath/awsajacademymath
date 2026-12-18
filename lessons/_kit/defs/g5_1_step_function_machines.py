"""G5 · 1-step function machines.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big function machines (input · function · output),
tall machines with several inputs, input / output tables and inverse arrows. Numbers only: no letters (that is Step 3)."""
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._g5_algebra import machine, tall_machine, io_table
from defs._yb09 import add_intros, add_tools

W = BOX


L = dict(
    id="G5_1_step_function_machines", warm_h=30, check_h=48,
    tools=["multchart", "numberline", "counters", "grid"],
    grade="Grade 5",
    title="1-step function machines",
    ican="I can use a function machine to find the output. I can work backwards to find the input.",
    ccss="5.OA.A.2",
    wrm="WRM Year 6 · Spring Block 2 · Step 1",
    warm_domains=["Number", "Add", "Measurement", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is the value of the 7?<p class="big">4,723 → {BOX}</p>', a="700", slide="What is the value of the 7 in 4,723?"),
             high=dict(q=f'Round to 1 decimal place.<p class="big">3.46 → {BOX}</p>', a="3.5", slide="Round 3.46 to 1 decimal place.")),
        dict(low=dict(q=f'<p class="big">2,500 + 1,370 = {BOX}</p>', a="3,870", slide="2,500 + 1,370 = ___"),
             high=dict(q=f'<p class="big">6,000 − 2,450 = {BOX}</p>', a="3,550", slide="6,000 − 2,450 = ___")),
        dict(low=dict(q=f'<p class="big">3 feet = {BOX} inches</p>', a="36", slide="3 feet = ___ inches"),
             high=dict(q=f'<p class="big">4 pounds = {BOX} ounces</p>', a="64", slide="4 pounds = ___ ounces")),
        dict(low=dict(q=f'<p class="big">⅙ of 54 = {BOX}</p>', a="9", slide="⅙ of 54 = ___"),
             high=dict(q=f'<p class="big">⅔ of 30 = {BOX}</p>', a="20", slide="⅔ of 30 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">45 − 9 = {SBOX}</p>', a="36", slide="45 − 9 = ___", calc=True),
        dict(q=f'What undoes + 9?{choices(["+ 9", "− 9", "× 9"])}', a="− 9", slide="What undoes + 9?"),
        dict(q=f'Find the missing number.<p class="big">12 × {SBOX} = 84</p>', a="7", slide="12 × ___ = 84"),
    ],
    intro=dict(
        vocab=[("input", "the number that goes in"), ("function", "the rule, like × 6"), ("output", "the number that comes out")],
        svg=machine(8, ["+ 4"], 12),
        rule="The machine does the same rule to every input. To find the output, do the rule. To find the input, do the inverse.",
        stem="If the input is ___, then the output is ___.",
    ),
    ido=[
        dict(prompt="Dana's dogs. Each dog has 4 legs. Complete the table. Write the rule.",
             svg=io_table([1, 2, 3, 5, 10], [4, 8, None, None, None], ("Dogs", "Legs")),
             work=f'<p class="frame">The rule is {SBOX} 4.</p>', a="12, 20, 40. The rule is × 4.",
             notes="SAY: 'Every dog has 4 legs. 1 dog, 4 legs. 2 dogs, 8 legs.' ASK: 'What do we do to the dogs to get the legs?' (× 4). SAY: 'The rule is the same for every number. That is a function.' Fill 3 → 12, 5 → 20, 10 → 40."),
        dict(prompt="Find the output.", svg=machine(5, ["× 6"], None),
             work=f'<p class="frame">5 × 6 = {SBOX}</p>', a="30",
             notes="Point: 'Input, function, output. In the front, out the back.' SAY: '5 goes in. The rule is × 6. 5 × 6 is 30. If the input is 5, then the output is 30.' Link: the machine is just the calculation 5 × 6."),
        dict(prompt="Find the input. Work backwards.", svg=machine(None, ["− 3"], 46, back=["+ 3"]),
             work=f'<p class="frame">46 + 3 = {SBOX}</p>', a="49",
             notes="SAY: 'We know the output, 46. We go backwards.' Trace the red arrow. 'The machine took away 3. What undoes − 3? + 3.' 46 + 3 = 49. Check forwards: 49 − 3 = 46."),
    ],
    wedo=[
        dict(prompt="Find the output.", svg=machine(27, ["+ 9"], None),
             work=f'<p class="frame">27 + 9 = {SBOX}</p>', a="36",
             notes="Partner A reads the input and the rule. Partner B says: 'If the input is 27, then the output is 36.' Swap."),
        dict(prompt="Find the input. Work backwards.", svg=machine(None, ["+ 15"], 32, back=[None]),
             work=f'<p class="frame">The input is {SBOX}</p>', a="32 − 15 = 17",
             notes="ASK: 'The rule is + 15. What undoes + 15?' (− 15). Students write − 15 in the red box. 32 − 15 = 17. Check: 17 + 15 = 32."),
        dict(prompt="Find the missing function.", svg=tall_machine([(60, 75), (112, 127)], [None]),
             work=f'<p class="frame">The rule is {W}</p>', a="+ 15",
             notes="ASK: '60 went in, 75 came out. Did it get bigger or smaller?' (bigger, by 15). 'Does + 15 work for 112?' (112 + 15 = 127, yes). Always check the rule on a second pair."),
        dict(prompt="Lulwa says the rule is + 10. Find another rule.",
             svg=machine(5, [None], 15),
             work=f'<p class="frame">5 + 10 = 15</p><p class="frame">5 {SBOX} {SBOX} = 15</p>', a="Yes: × 3. 5 × 3 = 15.",
             notes="SAY: 'Lulwa is right: 5 + 10 = 15. Can another rule make 15?' Partners try ×. 5 × 3 = 15. SAY: 'With only one input, more than one rule can work.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the output.", svg=machine(50, ["− 7"], None),
             work=f'<p class="frame">50 − 7 = {SBOX}</p>', a="43"),
        dict(stars=1, prompt="Find the output.", svg=machine(50, ["÷ 10"], None),
             work=f'<p class="frame">50 ÷ 10 = {SBOX}</p>', a="5"),
        dict(stars=1, prompt="Each bicycle has 2 wheels. Complete the table.",
             svg=io_table([1, 2, 5, None, 16], [2, None, None, 18, None], ("Bicycles", "Wheels")),
             work="", a="4, 10, 9, 32"),
        dict(stars=2, prompt="Find the input. Work backwards.", svg=machine(None, ["− 2"], 21, back=[None]),
             work=f'<p class="frame">The input is {SBOX}</p>', a="21 + 2 = 23"),
        dict(stars=2, prompt="Find the input. Work backwards.", svg=machine(None, ["× 10"], 350, back=[None]),
             work=f'<p class="frame">The input is {SBOX}</p>', a="350 ÷ 10 = 35"),
        dict(stars=2, prompt="Complete the function machine.",
             svg=tall_machine([(8, None), (None, 14), (25, None), (None, 40)], ["+ 10"]),
             work="", a="18; 4; 35; 30"),
        dict(stars=3, prompt="Find the missing function.", svg=tall_machine([(2, 10), (5, 25), (10, 50)], [None]),
             work=f'<p class="frame">The rule is {W}</p>', a="× 5"),
        dict(stars=3, prompt="Dana says the rule is + 9. Dhiyab says the rule is × 2.5. Circle who is correct.",
             svg=machine(6, [None], 15),
             work=choices(["Dana", "Dhiyab", "Both"]), a="Both: 6 + 9 = 15 and 6 × 2.5 = 15."),
    ],
    exit=[
        dict(wide=True, prompt="Find the output. Input 50, rule × 2.", svg=machine(50, ["× 2"], None),
             work=f'<p class="frame">The output is {BOX}</p>', a="100"),
        dict(wide=True, prompt="Find the input. Rule + 9, output 45.", svg=machine(None, ["+ 9"], 45, back=[None]),
             work=f'<p class="frame">The input is {BOX}</p>', a="36 (45 − 9)"),
    ],
)

# ---------- Guide D (Y6 Spr B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 1 · 1-step function machines"
L["guide_url"] = "https://drive.google.com/file/d/1mxYGAJmF-SqKIIoVrTaueQ7KM53YNYzv/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A function machine does one operation to an input to give an output: “If the input is ___, then the output is ___. To find the input, I do the inverse.”</p>
<div class="dnm"><b>Do not miss:</b> input → [ rule ] → output. The machine does the same rule to every input. Forwards: do the rule. Backwards: do the inverse.</div>
<h4>Key model</h4><p>A labeled machine: blue input box, yellow function box, red output box. Red curved arrows underneath for going backwards with the inverse.</p>
<h4>Avoid</h4><p>Letters and expressions (Step 3), 2-step machines (Step 2), and negative numbers from subtraction this step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: times facts (fluency), primes (last week), common factors (last month), division (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number facts: 45 − 9 = 36.</li><li>Inverse operations: + 9 is undone by − 9.</li><li>Missing-number calculations: 12 × 7 = 84.</li></ul>
<div class="dnm"><b>Gate:</b> if inverse operations are not secure, finding the input will fail. Run the instructional assistant pre-teach: choose a function (for example “+ 5”), a student passes an input on a whiteboard, you hand back the output.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>input</b> = the number that goes in</li><li><b>function</b> = the rule</li><li><b>output</b> = the number that comes out</li></ul>
<h4>Teacher words</h4><ul><li>“What is the input? What is the function? What is the output?”</li><li>“Do the rule. What comes out?”</li><li>“This machine is just a calculation. Which one?”</li><li>“We know the output. How do we get back to the input?”</li><li>“Which operation undoes this one?”</li></ul>
<h4>Routine</h4><p>Read it, point to the machine, say the rule, solve it, check it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Find a rule from a table (dogs × 4).</li><li>Name the three parts: input, function, output.</li><li>Run forwards: do the operation to the input.</li><li>Link it to a calculation (the machine is 5 × 6).</li><li>Run backwards: to find an input, do the inverse.</li><li>Then find the missing function from input and output pairs.</li></ol>
<h4>Watch for</h4><ul><li><b>Doing the same operation to go back (46 − 3):</b> “The machine took away 3. What undoes − 3?”</li><li><b>Mixing up input and output:</b> “In the front, out the back.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to input, function, output. Partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>32 + 15 to find the input:</b> “+ 15 got us there. What undoes + 15?”</li><li><b>Guessing a rule from one pair:</b> “Does it work for the next pair too?”</li><li><b>Only trying + and −:</b> 5 → 15 can be + 10 or × 3. Check them all.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Add or subtract to undo it?” Then ask the student to explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the machine drawing visible while they write the calculation.</p>
<h4>Skip if overloaded</h4><p>Protect: name the parts and run machines forwards. Reduce or skip: inputs by inverse, missing functions and the Dana / Dhiyab reasoning until forward machines are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50 → × 2 → 100. Shows: does the operation to the input.</li><li>□ → + 9 → 45, the input is 36 (45 − 9). Shows: uses the inverse to find the input.</li></ul>
<h4>Show call</h4><p>True or false: “If the function changes and the input stays the same, the output will change.” False: 2 + 2 = 4 and 2 × 2 = 4. It depends on the new function.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If the input is ___, then the output is ___.” · “To find the input, I do the inverse: ___.”</p><h4>Support</h4><p>A times table square on the table. Students may write the calculation under each machine.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow a multiplication chart for boxes 1, 2 and 3. Box 2: “A prime has only 2 factors: 1 and itself.”")
for p, g in zip(L["prereq"], [
    _gd(point="A quick subtraction fact: 45 − 9.", say="“45 − 9? Take 10, then add 1 back.”",
        ell="Point to the sign and say it: “minus”. Frame: “45 minus 9 is ___.”",
        tier2="Count back from 45 on a number line: − 10, then + 1.",
        watch="45 − 9 = 34 or 46 from miscounting back. Say: “Take 10, then give 1 back: 35, 36.”",
        stuck="If facts are slow, use small numbers in the machines today."),
    _gd(point="Each operation has an inverse that undoes it.", say="“+ 9 is undone by …?”",
        ell="Teach “undo”: do it, then undo it (step forward, step back). Frame: “− 9 undoes + 9.”",
        tier2="Forced choice with counters: add 9 counters, then ask “Do I add or take away to get back?”",
        watch="Choosing + 9 (the same operation). Say: “Adding again makes it bigger. How do we get back?”",
        stuck="Gate: if inverses are not secure, run the instructional assistant pre-teach before finding inputs."),
    _gd(point="Find a missing number with the inverse: 84 ÷ 12.", say="“12 times what is 84? Use the times table, or 84 ÷ 12.”",
        ell="Read it as “12 times what is 84?” Choral, then partners. Frame: “12 times ___ is 84.”",
        tier2="Count in 12s: 12, 24, 36 … on fingers.",
        watch="Writing 72 (84 − 12). Say: “Check it: is 12 × 72 equal to 84?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: input, function and output.", point="A function is a rule done to an input. The machine does the same rule to every input.",
                       ell="Pre-teach 3 words only: input = number in; function = the rule; output = number out. Point input, function, output, then say what happens.",
                       student="“If the input is ___, then the output is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: act it out. You are the machine “× 6”: a student hands you 5 on a whiteboard, you hand back 30.")
for p, g in zip(L["ido"], [
    _gd(point="A function is a rule that works for every input: dogs × 4 = legs.", say="“What do we do to the number of dogs to get the legs?”", student="“The rule is × 4 because 1 dog has 4 legs.”",
        ell="Point to each column: dogs, legs. Say “1 dog, 4 legs”.", tier2="Draw 4 legs under each dog if needed.", watch="Adding 4 each time from the last answer and losing track at 10 dogs: “Use the rule: 10 × 4.”"),
    _gd(point="Run forwards: do the operation to the input.", say="“5 goes in. The rule is × 6. 5 × 6 is 30.”", student="“If the input is 5, then the output is 30.”",
        ell="Point: input, function, output. In the front, out the back.",
        tier2="Act it out: a student passes 5 on a whiteboard, you are the “× 6” machine and pass back 30.",
        watch="Writing 11 (5 + 6) by reading the sign wrong. Say: “Read the sign first. Times or plus?”",
        reveals="The machine is a calculation in disguise: 5 × 6."),
    _gd(point="Run backwards: start at the output and do the inverse.", say="“The machine took away 3. What undoes − 3? Add 3.”", student="“To find the input, I do the inverse: 46 + 3 = 49.”",
        ell="Pre-teach “backwards” and “inverse” with a gesture: hand moves right, then back left along the red arrow.",
        tier2="Trace the red arrow with a finger from the output back to the input.", watch="46 − 3 = 43 (the same operation). Check: 43 − 3 is not 46."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Run forwards with +.", student="“If the input is 27, then the output is 36.”", ell="Partner A points, partner B says the stem.",
        tier2="Number line: jump + 10 to 37, then back 1 to 36.",
        watch="Writing 35 or 37 from a slip with + 9. Say: “Add 10, take 1 back.”"),
    _gd(point="Run backwards: the inverse of + 15 is − 15.", say="“+ 15 got us to 32. What undoes + 15?”", student="“To find the input, I do the inverse: 32 − 15 = 17.”",
        ell="Point to the red box and say “undo”. Frame: “− 15 undoes + 15.”",
        tier2="Number line from 32: jump back 10 to 22, then back 5 to 17.",
        watch="32 + 15 = 47 (the same operation).", stuck="Forced choice: “Add or subtract to undo it?” Then check forwards: 17 + 15 = 32."),
    _gd(point="Find the missing function from input and output pairs.", say="“Did the number get bigger or smaller? By how much?”", student="“The rule is + 15 because 60 → 75 and 112 → 127.”",
        ell="Pre-teach “bigger” and “smaller” with hands moving apart and together. Frame: “It got bigger by ___.”",
        tier2="Cover the second row. Find the change for 60 → 75 first, then uncover and test it.",
        watch="Guessing from one pair only: test the rule on the second pair."),
    _gd(point="One pair can fit more than one rule: 5 + 10 = 15 and 5 × 3 = 15.", say="“Lulwa is right. Is there another rule?”", student="“The rule could be × 3 because 5 × 3 = 15.”",
        ell="Frame: “Another rule is ___ because 5 ___ = 15.” Partners rehearse before sharing.",
        tier2="Forced choice: “Does × 2 or × 3 make 15?” Use the times table square.",
        watch="Saying there is only one rule. Say: “Lulwa used +. Try × now.”",
        reveals="Students who only try + and − need the reminder: check ×, ÷ too."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Run forwards with −: 50 − 7.",
        steps="1. Read the input: 50. 2. Read the rule: − 7. 3. Do it: 50 − 7 = 43. 4. Say “If the input is 50, then the output is 43.”",
        tell="“Read the sign in the middle box first. Minus makes the number smaller.”",
        ell="Point to “−” and say “minus, take away”. Frame: “If the input is 50, then the output is ___.”",
        tier2="Count back on a number line: 50 − 10 + 3.", watch="Doing − 7 as + 7 (57). Say: “Minus makes it smaller. Is 57 smaller than 50?”"),
    _gd(point="★ Run forwards with ÷: 50 ÷ 10.",
        steps="1. Read the input: 50. 2. Read the rule: ÷ 10. 3. Ask “How many 10s in 50?” 4. Write the output: 5.",
        tell="“÷ means share or split. The output will be smaller than the input.”",
        ell="Pre-teach “divide”: one hand chops into the other. Say “50 divided by 10 is ___.”",
        watch="50 ÷ 10 written as 500 (multiplying). Say: “Divide makes it smaller. Is 500 smaller?”", tier2="Times table square on the table: how many 10s in 50?"),
    _gd(point="★ A table is a function machine: wheels = bicycles × 2.",
        steps="1. Find the rule: 1 bicycle, 2 wheels, so × 2. 2. Go forwards for the wheels: × 2. 3. For the blank bicycles, go backwards: ÷ 2.",
        tell="“Look at which box is empty. Empty wheels: × 2. Empty bicycles: ÷ 2.”",
        tier2="Draw 2 wheels for each bicycle, or count in 2s on fingers.",
        watch="The blank input (18 wheels): go backwards, 18 ÷ 2 = 9.", ell="Say: “1 bicycle, 2 wheels.”"),
    _gd(point="★★ Backwards: − 2 is undone by + 2.",
        steps="1. Start at the output: 21. 2. Find the rule: − 2. 3. Write the inverse in the red box: + 2. 4. 21 + 2 = 23. 5. Check forwards: 23 − 2 = 21.",
        tell="“The input box is empty, so go backwards. Do the opposite of the rule.”",
        ell="Trace the red arrow and say “backwards, undo”. Frame: “To find the input, I do the inverse: ___.”",
        tier2="Forced choice: “Add 2 or take away 2 to undo it?”",
        student="“To find the input, I do the inverse: 21 + 2 = 23.”", watch="21 − 2 = 19 (the same operation). Check forwards: 19 − 2 is not 21."),
    _gd(point="★★ Backwards: × 10 is undone by ÷ 10.",
        steps="1. Start at the output: 350. 2. The rule is × 10, so the inverse is ÷ 10. 3. 350 ÷ 10 = 35. 4. Check: 35 × 10 = 350.",
        tell="“Going backwards, the inverse of × is ÷. Look out: your answer should be smaller than 350.”",
        ell="Say the pair together: “times 10, divide by 10”. Gesture hand forward, hand back.",
        tier2="Place value chart: slide the digits of 350 one place right to show ÷ 10.",
        watch="350 × 10 = 3,500 (the same operation).", stuck="Check forwards: does 35 × 10 make 350?"),
    _gd(point="★★ One rule for every row: forwards (+ 10) and backwards (− 10).",
        steps="1. Read the rule: + 10. 2. Row has an input: + 10 forwards. 3. Row has an output: − 10 backwards. 4. Check each row forwards.",
        tell="“Look at each row on its own. Is the input or the output missing?”",
        ell="Point to “in” and “out” in each row. Frame: “The input is missing, so I do − 10.”",
        watch="Doing + 10 on the rows where the output is given. Say: “Is the empty box in or out?”", tier2="Cover the rows you are not working on."),
    _gd(point="★★★ Find the missing function from three pairs.",
        steps="1. Look at the first pair: 2 → 10. 2. Think of rules that fit: + 8 or × 5. 3. Test each on 5 → 25. 4. Check the last pair: 10 × 5 = 50.",
        tell="“A rule must work for every pair, not just the first one.”",
        ell="Frame: “The rule is ___ because 2 → 10 and 5 → 25.” Rehearse with a partner.",
        tier2="Forced choice: “Is it + 8 or × 5?” Test both on 5 with a times table square.",
        student="“The rule is × 5 because 2 → 10 and 5 → 25.”", watch="+ 8 (it works for 2 → 10 only). Test it on 5 → 25.", reveals="Checks the rule on more than one pair."),
    _gd(point="★★★ Both rules give 15: 6 + 9 and 6 × 2.5.",
        steps="1. Test Dana: 6 + 9 = ? 2. Test Dhiyab: 6 × 2.5 = ? (6 × 2 = 12, half of 6 = 3). 3. If both make 15, both are correct.",
        tell="“Test each rule on 6. Look out: two rules can both be right.”",
        ell="Frame: “Both are correct because ___ and ___.” Pre-teach “correct” = right.",
        watch="Choosing only Dana because × 2.5 looks hard. Say: “6 × 2 is 12, plus half of 6. What is that?”",
        student="“Both are correct because 6 + 9 = 15 and 6 × 2.5 = 15.”", reveals="With one input and output, more than one function can fit.", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Run forwards: 50 × 2 = 100.",
        ell="Read the stem aloud once: “The output is ___.” No new words.",
        tier2="Allow doubling: 50 and 50. Times table square on the table.",
        watch="Writing 52 (50 + 2). Note it: re-teach reading the sign tomorrow.",
        reveals="Does the operation to the input."),
    _gd(point="Run backwards: 45 − 9 = 36.",
        ell="Point to the red arrow and say “backwards” once before they start.",
        tier2="Number line from 45: jump back 10, then forward 1.",
        watch="54 (45 + 9, the same operation). Note who writes it for the pre-teach.",
        reveals="Uses the inverse to find the input. Students who write 54 need the backwards routine again with the red arrow."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
# the function machine opens as the built Rule table (IN -> rule -> OUT machine) with this problem's numbers
FM = lambda inp, rule, out, **k: dict(k="ruletable", rule=rule, inputs=[inp], outputs=[out], **({"hideRule": True} if k.pop("hide", False) else {}), **k)
add_intros(L,
    prereq=["In this problem we subtract 9 from 45.", "In this problem we find what undoes + 9.", "In this problem we find a missing number."],
    ido=["In this problem we find the rule for dogs and legs.", "In this problem we find the output. The rule is × 6.",
         "In this problem we find the input. We work backwards."],
    wedo=["In this problem we find the output. The rule is + 9.", "In this problem we find the input. We undo + 15.",
          "In this problem we find the missing rule.", "In this problem we check Lulwa's rule. We look for another rule."],
    youdo=["In this problem we find the output. The rule is − 7.", "In this problem we find the output. The rule is ÷ 10.",
           "In this problem we complete a table for bicycles and wheels.", "In this problem we find the input. We undo − 2.",
           "In this problem we find the input. We undo × 10.", "In this problem we complete a machine with 4 rows.",
           "In this problem we find the missing rule from 3 pairs.", "In this problem we test 2 rules: Dana's and Dhiyab's."],
    exit=["In this problem we find the output.", "In this problem we find the input."])
add_tools(L, "prereq", [[{"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}], [{"k": "numberline", "from": 0, "to": 20, "jumps": [[5, 14, "+ 9"], [14, 5, "− 9"]]}], [{"k": "multchart", "col": 12}]])
add_tools(L, "ido", [[{"k": "ruletable", "inputs": [1, 2, 3, 5, 10], "rule": "× 4"}, {"k": "multchart", "col": 4}],
                     [FM(5, "× 6", "?", answer=30), {"k": "multchart", "col": 6, "hit": [5, 6]}],
                     [FM("?", "− 3", 46, answer=49), {"k": "numberline", "from": 40, "to": 50, "jumps": [[46, 49, "+ 3"]]}]])
add_tools(L, "wedo", [[FM(27, "+ 9", "?", answer=36), {"k": "numberline", "from": 25, "to": 40, "jumps": [[27, 37, "+ 10"], [37, 36, "− 1"]]}],
                      [FM("?", "+ 15", 32, answer=17), {"k": "numberline", "from": 15, "to": 35, "jumps": [[32, 22, "− 10"], [22, 17, "− 5"]]}],
                      [{"k": "ruletable", "inputs": [60, 112], "outputs": [75, 127], "rule": "?"}],
                      [FM(5, "+ 10", 15, hide=True), {"k": "multchart", "col": 3}]])
add_tools(L, "youdo", [[FM(50, "− 7", "?", answer=43), {"k": "numberline", "from": 40, "to": 50}],
                       [FM(50, "÷ 10", "?", answer=5), {"k": "multchart", "col": 10}],
                       [{"k": "ruletable", "inputs": [1, 2, 5, "?", 16], "outputs": [2, "?", "?", 18, "?"], "rule": "× 2"}],
                       [FM("?", "− 2", 21, answer=23), {"k": "numberline", "from": 18, "to": 25}],
                       [FM("?", "× 10", 350, answer=35), {"k": "pvchart", "digits": 350}],
                       [{"k": "ruletable", "inputs": [8, "?", 25, "?"], "outputs": ["?", 14, "?", 40], "rule": "+ 10"}],
                       [{"k": "ruletable", "inputs": [2, 5, 10], "outputs": [10, 25, 50], "rule": "?"}, {"k": "multchart", "col": 5}],
                       [FM(6, "+ 9", 15, hide=True), FM(6, "× 2.5", 15, hide=True)]])
add_tools(L, "exit", [[FM(50, "× 2", "?", answer=100)], [FM("?", "+ 9", 45, answer=36)]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'<p class="big">9 × 6 = {BOX}</p>', a="54", slide="9 × 6 = ___", strand="Times facts", when="fluency", calc=True),
    dict(q=f'Circle the prime numbers.{choices([9, 13, 21, 29])}', a="13 and 29", slide="Which are prime numbers: 9, 13, 21, 29?", strand="Primes", when="last week", calc=False),
    dict(q=f'Circle the common factors of 12 and 18.{choices([2, 4, 6, 9])}', a="2 and 6", slide="Which are common factors of 12 and 18: 2, 4, 6, 9?", strand="Common factors", when="last month", calc=False),
    dict(q=f'<p class="big">672 ÷ 4 = {BOX}</p>', a="168", slide="672 ÷ 4 = ___", strand="Division", when="last term", calc=True),
]
L["student_intro"] = "In this lesson we will use function machines. We find the output. We work backwards to find the input."


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


RT = lambda rule, ins, outs, **k: dict(k="ruletable", rule=rule, inputs=ins, outputs=outs, **k)
_add_support(L, {
    "prereq": [
        _S(["Show 45 with 4 ten rods and 5 cubes.", "Take away 1 ten rod: 35.", "Give back 1 cube: 36."],
           ["Draw a number line from 30 to 50.", "Jump back 10 from 45 to 35.", "Jump on 1 to 36."],
           "“− 9 is − 10, then + 1. We took 1 too many.”", [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}]),
        _S(["Put 5 counters in a cup. Add 9 more: 14.", "Ask: “How do I get back to 5?”", "Take 9 out: 5 again."],
           ["Draw 5 on a number line.", "Jump + 9 to 14.", "Jump − 9 back to 5."],
           "“− 9 undoes + 9. We get back to where we started.”", [{"k": "counters", "n": 14, "rows": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[5, 14, "+ 9"], [14, 5, "− 9"]]}]),
        _S(["Make 84 counters in rows of 12.", "Count the rows: 7.", "So 12 × 7 = 84."],
           ["Draw an array 7 rows of 12.", "Or count in 12s on a number line: 12, 24 ... 84."],
           "“How many 12s make 84? 84 ÷ 12 undoes × 12.”", [{"k": "array", "rows": 7, "cols": 12}, {"k": "multchart", "col": 12, "hit": [7, 12]}]),
    ],
    "ido": [
        _S(["Give each dog card 4 cubes for legs.", "Count the cubes for 1, 2, 3 dogs.", "Say each pair: 3 dogs, 12 legs."],
           ["Draw 3 dogs, 4 legs each: 4, 8, 12.", "Write the pairs in the table: 5 → 20, 10 → 40."],
           "“Each dog adds 4 legs. The rule is × 4 for every row.”", [RT("× 4", [1, 2, 3, 5, 10], [4, 8, "?", "?", "?"]), {"k": "equalgroups", "groups": 3, "each": 4, "item": "legs"}]),
        _S(["Be the machine: a student gives you 5 on a card.", "Make 5 groups of 6 cubes.", "Give back 30."],
           ["Draw input box 5, rule × 6, output box.", "Draw a bar of 5 equal parts of 6: 30."],
           "“The machine does × 6 to whatever goes in. 5 × 6 = 30.”", [RT("× 6", [5], ["?"]), {"k": "array", "rows": 5, "cols": 6}]),
        _S(["Make 49 with rods and cubes. Take 3 away: 46.", "Ask: “How do we get back?” Put the 3 cubes back: 49."],
           ["Number line 40 to 50.", "Start at 46. Jump + 3 back to 49."],
           "“The machine took 3 away. To go back, we add 3.”", [{"k": "numberline", "from": 40, "to": 50, "jumps": [[46, 49, "+ 3"]]}, RT("− 3", [49], [46], hideRule=False)]),
    ],
    "wedo": [
        _S(["Show 27 with 2 rods and 7 cubes.", "Add 1 rod (+ 10): 37.", "Take 1 cube away: 36."],
           ["Number line 25 to 40.", "Jump + 10 to 37, back 1 to 36."],
           "“+ 9 is + 10, then − 1.”", [{"k": "bundles", "tens": 2, "ones": 7}, {"k": "numberline", "from": 25, "to": 40, "jumps": [[27, 37, "+ 10"], [37, 36, "− 1"]]}]),
        _S(["Show 32 with rods and cubes.", "Undo + 15: take away 1 rod and 5 cubes.", "17 is left."],
           ["Bar model: whole 32, one part 15, the other part ?.", "32 − 15 = 17. Check: 17 + 15 = 32."],
           "“The machine added 15. We take 15 away to go back.”", [{"k": "barmodel", "mode": "partwhole", "whole": 32, "parts": ["?", 15], "answer": 17}, {"k": "numberline", "from": 15, "to": 35, "jumps": [[32, 22, "− 10"], [22, 17, "− 5"]]}]),
        _S(["Build 60 and 75 with rods.", "Count how many cubes to add to 60 to get 75: 15.", "Test 112: add 15. Is it 127?"],
           ["Number line from 60: jump + 15 to 75.", "Number line from 112: jump + 15 to 127."],
           "“The rule must work for both rows.”", [RT("+ 15", [60, 112], [75, 127], hideRule=True), {"k": "numberline", "from": 60, "to": 80, "jumps": [[60, 75, "+ 15"]]}]),
        _S(["Put out 5 counters. Add 10: 15.", "Start again with 5. Make 3 groups of 5: 15.", "Two rules, one output."],
           ["Number line: 5 to 15 with one jump of + 10.", "Array 3 rows of 5 = 15."],
           "“With only one input, more than one rule can work.”", [{"k": "array", "rows": 3, "cols": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[5, 15, "+ 10"]]}]),
    ],
    "youdo": [
        _S(["Show 50 with 5 ten rods.", "Exchange 1 rod for 10 cubes.", "Take away 7 cubes: 43."],
           ["Number line 40 to 50.", "Jump back 7 from 50: 43."],
           "“Minus makes the number smaller. 50 − 7 = 43.”", [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 40, "to": 50, "jumps": [[50, 43, "− 7"]]}]),
        _S(["Take 50 cubes.", "Make groups of 10.", "Count the groups: 5."],
           ["Draw a bar of 50 cut into 10s.", "Count the parts: 5."],
           "“÷ 10: how many 10s are in 50?”", [{"k": "equalgroups", "groups": 5, "each": 10, "item": "cubes"}, {"k": "barmodel", "mode": "group", "total": 50, "each": 10, "groups": "?", "answer": 5}]),
        _S(["Give each bicycle card 2 counters for wheels.", "Count the counters for 2 and 5 bicycles.", "For 18 wheels: put 18 counters in pairs. Count the pairs: 9."],
           ["Draw 2 wheels under each bicycle.", "Fill the table: × 2 forwards, ÷ 2 backwards."],
           "“Each bicycle adds 2 wheels. The rule is × 2.”", [RT("× 2", [1, 2, 5, 9, 16], [2, "?", "?", 18, "?"]), {"k": "equalgroups", "groups": 9, "each": 2, "item": "wheels"}]),
        _S(["Show 21 with 2 rods and 1 cube.", "The machine took 2 away. Put 2 cubes back.", "23 cubes in all."],
           ["Number line 18 to 25.", "Start at 21. Jump + 2 to 23."],
           "“The machine took 2 away. We add 2 to go back.”", [{"k": "numberline", "from": 18, "to": 25, "jumps": [[21, 23, "+ 2"]]}, {"k": "bundles", "tens": 2, "ones": 1}]),
        _S(["Show 350 on a place value chart: 3 hundreds, 5 tens.", "Undo × 10: each counter moves one place right.", "3 tens, 5 ones: 35."],
           ["Draw a bar of 350 cut into 10 equal parts.", "One part is 35."],
           "“× 10 made it 10 times as big. ÷ 10 undoes it.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 350}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 35}]),
        _S(["Make each input with rods and cubes.", "Rows with an input: add 1 rod (+ 10).", "Rows with an output: take 1 rod away (− 10)."],
           ["Number line 0 to 40 in 10s.", "Jump + 10 from 8 and 25; jump − 10 from 14 and 40."],
           "“Is the input or the output empty? Then go forwards or backwards.”", [RT("+ 10", [8, 4, 25, 30], ["?", 14, "?", 40]), {"k": "numberline", "from": 0, "to": 40, "step": 2, "jumps": [[8, 18, "+ 10"], [14, 4, "− 10"], [25, 35, "+ 10"], [40, 30, "− 10"]]}]),
        _S(["Make 2 groups of 5 cubes: 10.", "Make 5 groups of 5: 25. 10 groups of 5: 50.", "The same × 5 every time."],
           ["Draw arrays 2 × 5, 5 × 5 and 10 × 5.", "Test + 8: 5 + 8 = 13, not 25."],
           "“A rule must work for every pair.”", [RT("× 5", [2, 5, 10], [10, 25, 50], hideRule=True), {"k": "multchart", "col": 5}]),
        _S(["Put out 6 counters. Add 9: 15.", "Make 6 groups of 2.5: 6 groups of 2 (12) and 6 halves (3).", "Both make 15."],
           ["Number line 6 to 15: one jump + 9.", "Bar of 6 equal parts, each 2.5: 2.5 + 2.5 + ... = 15."],
           "“Test each rule on 6. Two rules can both be right.”", [{"k": "numberline", "from": 0, "to": 15, "jumps": [[6, 15, "+ 9"]]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 2.5, "total": "?", "answer": 15}]),
    ],
    "exit": [
        _S(["Show 50 with 5 ten rods.", "× 2: make 2 groups of 5 rods.", "10 rods = 100."],
           ["Draw 2 bars of 50.", "50 + 50 = 100."],
           "“× 2 is double. Double 50 is 100.”", [RT("× 2", [50], ["?"]), {"k": "barmodel", "mode": "equal", "groups": 2, "each": 50, "total": "?", "answer": 100}]),
        _S(["Show 45 with 4 rods and 5 cubes.", "Undo + 9: take 1 rod away, give 1 cube back.", "36."],
           ["Number line 30 to 50.", "Jump − 10 from 45 to 35, + 1 to 36."],
           "“The machine added 9. We take 9 away to go back.”", [{"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}, RT("+ 9", [36], [45])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 6.", steps=["Think 10 × 6 = 60.", "Take away one 6: 54.", "Write 54."],
        point="9 groups of 6 is one group less than 10 groups of 6.", ell="Frame: “9 times 6 is ___.”", tier2="Multiplication chart: column 6, down to row 9.",
        watch="Writing 56 or 45. Response: “10 sixes is 60. Take one 6 away.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6}],
        support=_S(["Make 9 rows of 6 counters.", "Count in 6s: 6, 12 ... 54."], ["Draw an array 9 rows of 6.", "Split it: 10 rows of 6 minus 1 row."],
                   "“9 × 6 is 9 equal groups of 6.”", [{"k": "array", "rows": 9, "cols": 6}])),
    _gd(intro="In this box we find the prime numbers.", steps=["Take each number.", "Find its factors.", "Only 1 and itself? Circle it."],
        point="A prime number has exactly 2 factors: 1 and itself. 9 = 3 × 3 and 21 = 3 × 7 are not prime.", ell="Frame: “___ is prime. Its factors are 1 and ___.”",
        tier2="Give the multiplication chart to find factors.", watch="Circling 9 or 21 because they are odd. Response: “Odd is not the same as prime. Is 21 in the 3 times table?”",
        tools=[{"k": "array", "rows": 1, "cols": 13}, {"k": "array", "rows": 3, "cols": 7}],
        support=_S(["Take 13 counters. Try to make rows of 2, 3, 4 ... Only 1 row works.", "Take 21 counters: 3 rows of 7 works, so 21 is not prime."],
                   ["Draw the arrays you can make for each number.", "Only one array (1 row): prime."], "“Prime: only one rectangle, 1 row.”", [{"k": "array", "rows": 1, "cols": 29}, {"k": "array", "rows": 3, "cols": 3}])),
    _gd(intro="In this box we find common factors of 12 and 18.", steps=["List the factors of 12.", "List the factors of 18.", "Circle numbers in both lists."],
        point="A common factor divides both numbers with no remainder: 2 and 6 go into 12 and 18.", ell="Frame: “___ is a factor of 12 and 18.”",
        tier2="Factor pairs on the multiplication chart.", watch="Circling 4 (only a factor of 12) or 9 (only of 18). Response: “Does it go into both?”",
        tools=[{"k": "array", "rows": 2, "cols": 6}, {"k": "array", "rows": 3, "cols": 6}],
        support=_S(["Make 12 and 18 counters.", "Share each into equal groups of 2, 4, 6, 9.", "Keep the sizes that work for both."],
                   ["Draw arrays 2 × 6 and 3 × 6 for 12 and 18.", "Both have rows of 6 and rows of 2."], "“A common factor shares both numbers equally.”", [{"k": "array", "rows": 2, "cols": 9}, {"k": "multchart", "col": 6}])),
    _gd(intro="In this box we divide 672 by 4.", steps=["Divide the hundreds: 6 ÷ 4 = 1 r 2.", "Exchange: 27 tens ÷ 4 = 6 r 3.", "Exchange: 32 ones ÷ 4 = 8.", "Write 168."],
        point="We share each place equally into 4 groups and exchange what is left into the next place.", ell="Frame: “672 divided by 4 is ___.”",
        tier2="Place value counters on a chart, shared into 4 rows.", watch="Writing 1,068 (not exchanging). Response: “2 hundreds left: exchange for 20 tens.”",
        tools=[{"k": "column", "op": "÷", "a": 672, "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 672}],
        support=_S(["Show 672 with place value counters.", "Share the hundreds into 4 groups; exchange the 2 left for 20 tens.", "Share the tens, exchange, share the ones."],
                   ["Draw 4 circles. Share 600, then 70, then 2 with exchanges.", "Each circle: 168."], "“We share equally, one place at a time.”",
                   [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 672}, {"k": "column", "op": "÷", "a": 672, "b": 4, "layout": "short"}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# functionmachine ruletable numberline multchart array barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "array", "rows": 1, "cols": 13}, {"k": "areamodel", "a": 1, "b": 13, "split": [[1], [10, 3]]}, {"k": "counters", "n": 13, "rows": 13}],
        [{"k": "array", "rows": 2, "cols": 6}, {"k": "multchart", "col": 6}, {"k": "areamodel", "a": 2, "b": 6, "split": [[2], [5, 1]]}],
        [{"k": "column", "op": "÷", "a": 672, "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 672}, {"k": "base10", "a": 672, "op": "show"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "pvchart", "digits": "45", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[5, 14, "+ 9"], [14, 5, "− 9"]]}, {"k": "counters", "n": 14, "rows": 7}, {"k": "pvchart", "digits": "9", "cols": ["O"]}],
        [{"k": "multchart", "col": 12}, {"k": "array", "rows": 7, "cols": 12}, {"k": "areamodel", "a": 7, "b": 12, "split": [[7], [10, 2]]}],
    ],
    "ido": [
        [{"k": "functionmachine", "input": 1, "rules": ["× 4"], "output": "?"}, {"k": "ruletable", "inputs": [1, 2, 3, 5, 10], "rule": "× 4"}, {"k": "multchart", "col": 4}],
        [{"k": "functionmachine", "input": 5, "rules": ["× 6"], "output": "?"}, {"k": "ruletable", "rule": "× 6", "inputs": [5], "outputs": ["?"], "answer": 30}, {"k": "multchart", "col": 6, "hit": [5, 6]}],
        [{"k": "functionmachine", "input": "?", "rules": ["− 3"], "output": "?"}, {"k": "ruletable", "rule": "− 3", "inputs": ["?"], "outputs": [46], "answer": 49}, {"k": "numberline", "from": 40, "to": 50, "jumps": [[46, 49, "+ 3"]]}],
    ],
    "wedo": [
        [{"k": "functionmachine", "input": 27, "rules": ["+ 9"], "output": "?"}, {"k": "ruletable", "rule": "+ 9", "inputs": [27], "outputs": ["?"], "answer": 36}, {"k": "numberline", "from": 25, "to": 40, "jumps": [[27, 37, "+ 10"], [37, 36, "− 1"]]}],
        [{"k": "functionmachine", "input": "?", "rules": ["+ 15"], "output": "?"}, {"k": "ruletable", "rule": "+ 15", "inputs": ["?"], "outputs": [32], "answer": 17}, {"k": "numberline", "from": 15, "to": 35, "jumps": [[32, 22, "− 10"], [22, 17, "− 5"]]}],
        [{"k": "ruletable", "inputs": [60, 112], "outputs": [75, 127], "rule": "?"}, {"k": "numberline", "from": 60, "to": 80, "jumps": [[60, 75, "+ 15"]]}],
        [{"k": "functionmachine", "input": 5, "rules": ["+ 10"], "output": "?"}, {"k": "ruletable", "rule": "+ 10", "inputs": [5], "outputs": [15], "hideRule": True}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[5, 15, "+ 10"]]}],
    ],
    "youdo": [
        [{"k": "functionmachine", "input": 50, "rules": ["− 7"], "output": "?"}, {"k": "ruletable", "rule": "− 7", "inputs": [50], "outputs": ["?"], "answer": 43}, {"k": "numberline", "from": 40, "to": 50}],
        [{"k": "functionmachine", "input": 50, "rules": ["÷ 10"], "output": "?"}, {"k": "ruletable", "rule": "÷ 10", "inputs": [50], "outputs": ["?"], "answer": 5}, {"k": "multchart", "col": 10}],
        [{"k": "functionmachine", "input": 1, "rules": ["× 2"], "output": "?"}, {"k": "ruletable", "inputs": [1, 2, 5, "?", 16], "outputs": [2, "?", "?", 18, "?"], "rule": "× 2"}, {"k": "array", "rows": 9, "cols": 2, "showTotal": True}],
        [{"k": "functionmachine", "input": "?", "rules": ["− 2"], "output": "?"}, {"k": "ruletable", "rule": "− 2", "inputs": ["?"], "outputs": [21], "answer": 23}, {"k": "numberline", "from": 18, "to": 25}],
        [{"k": "functionmachine", "input": "?", "rules": ["× 10"], "output": "?"}, {"k": "ruletable", "rule": "× 10", "inputs": ["?"], "outputs": [350], "answer": 35}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [350]}],
        [{"k": "functionmachine", "input": 8, "rules": ["+ 10"], "output": "?"}, {"k": "ruletable", "inputs": [8, "?", 25, "?"], "outputs": ["?", 14, "?", 40], "rule": "+ 10"}, {"k": "numberline", "from": 0, "to": 40, "step": 2, "jumps": [[8, 18, "+ 10"], [14, 4, "− 10"], [25, 35, "+ 10"], [40, 30, "− 10"]]}],
        [{"k": "ruletable", "inputs": [2, 5, 10], "outputs": [10, 25, 50], "rule": "?"}, {"k": "multchart", "col": 5}],
        [{"k": "barbuilder", "story": "Dana says the rule is + 9. Dhiyab says the rule is × 2.5. Circle who is correct.", "target": {"mode": "equal", "groups": 6, "each": 2.5, "total": "?", "answer": 15, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 2.5, "total": "?", "answer": 15}, {"k": "functionmachine", "input": 6, "rules": ["+ 9"], "output": "?"}],
    ],
    "exit": [
        [{"k": "functionmachine", "input": 50, "rules": ["× 2"], "output": "?"}, {"k": "ruletable", "rule": "× 2", "inputs": [50], "outputs": ["?"], "answer": 100}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 50, "total": "?", "answer": 100}],
        [{"k": "functionmachine", "input": "?", "rules": ["+ 9"], "output": "?"}, {"k": "ruletable", "rule": "+ 9", "inputs": ["?"], "outputs": [45], "answer": 36}, {"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 6}, {"k": "array", "rows": 9, "cols": 6}),
        ({"k": "counters", "n": 29, "rows": 29}, {"k": "array", "rows": 1, "cols": 29}),
        ({"k": "counters", "n": 18, "rows": 9}, {"k": "array", "rows": 2, "cols": 9}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 672}, {"k": "column", "op": "÷", "a": 672, "b": 4, "layout": "short"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 45, "b": 9, "op": "-"}, {"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}),
        ({"k": "counters", "n": 14, "rows": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[5, 14, "+ 9"], [14, 5, "− 9"]]}),
        ({"k": "counters", "n": 84, "rows": 12}, {"k": "array", "rows": 7, "cols": 12}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 4, "item": "legs"}, {"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 5, 10], "outputs": [4, 8, "?", "?", "?"]}),
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "ruletable", "rule": "× 6", "inputs": [5], "outputs": ["?"]}),
        ({"k": "base10", "a": 46, "b": 3, "op": "+"}, {"k": "numberline", "from": 40, "to": 50, "jumps": [[46, 49, "+ 3"]]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 27, "b": 9, "op": "+"}, {"k": "numberline", "from": 25, "to": 40, "jumps": [[27, 37, "+ 10"], [37, 36, "− 1"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 32, "parts": ["?", 15], "answer": 17}, {"k": "numberline", "from": 15, "to": 35, "jumps": [[32, 22, "− 10"], [22, 17, "− 5"]]}),
        ({"k": "ruletable", "rule": "+ 15", "inputs": [60, 112], "outputs": [75, 127], "hideRule": True}, {"k": "numberline", "from": 60, "to": 80, "jumps": [[60, 75, "+ 15"]]}),
        ({"k": "counters", "n": 15, "rows": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[5, 15, "+ 10"]]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 50, "b": 7, "op": "-"}, {"k": "numberline", "from": 40, "to": 50, "jumps": [[50, 43, "− 7"]]}),
        ({"k": "sharemat", "total": 50, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "group", "total": 50, "each": 10, "groups": "?", "answer": 5}),
        ({"k": "equalgroups", "groups": 9, "each": 2, "item": "wheels"}, {"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 5, 9, 16], "outputs": [2, "?", "?", 18, "?"]}),
        ({"k": "numberline", "from": 18, "to": 25, "jumps": [[21, 23, "+ 2"]]}, {"k": "bundles", "tens": 2, "ones": 1}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 350}, {"k": "ruletable", "rule": "× 10", "inputs": ["?"], "outputs": [350], "answer": 35}),
        ({"k": "ruletable", "rule": "+ 10", "inputs": [8, 4, 25, 30], "outputs": ["?", 14, "?", 40]}, {"k": "numberline", "from": 0, "to": 40, "step": 2, "jumps": [[8, 18, "+ 10"], [14, 4, "− 10"], [25, 35, "+ 10"], [40, 30, "− 10"]]}),
        ({"k": "ruletable", "rule": "× 5", "inputs": [2, 5, 10], "outputs": [10, 25, 50], "hideRule": True}, {"k": "multchart", "col": 5}),
        ({"k": "barmodel", "mode": "equal", "groups": 6, "each": 2.5, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[6, 15, "+ 9"]]}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 2, "each": 50, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 50, "total": "?", "answer": 100}),
        ({"k": "numberline", "from": 30, "to": 50, "jumps": [[45, 35, "− 10"], [35, 36, "+ 1"]]}, {"k": "ruletable", "rule": "+ 9", "inputs": [36], "outputs": [45]}),
    ],
})
