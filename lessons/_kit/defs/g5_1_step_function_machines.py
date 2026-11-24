"""G5 · 1-step function machines.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big function machines (input · function · output),
tall machines with several inputs, input / output tables and inverse arrows. Numbers only: no letters (that is Step 3)."""
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._g5_algebra import machine, tall_machine, io_table

W = BOX


L = dict(
    id="G5_1_step_function_machines", warm_h=30, check_h=48,
    tools=["multchart", "numberline", "counters", "grid"],
    grade="Grade 5",
    title="1-step function machines",
    ican="I can use a function machine to find the output, and work backwards to find the input.",
    ccss="5.OA.A.2",
    wrm="WRM Year 6 · Spring Block 2 · Step 1",
    warm_domains=["Number", "Add", "Times", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is the value of the 7?<p class="big">4,723 → {BOX}</p>', a="700", slide="What is the value of the 7 in 4,723?"),
             high=dict(q=f'Round to 1 decimal place.<p class="big">3.46 → {BOX}</p>', a="3.5", slide="Round 3.46 to 1 decimal place.")),
        dict(low=dict(q=f'<p class="big">250 + 130 = {BOX}</p>', a="380", slide="250 + 130 = ___"),
             high=dict(q=f'<p class="big">6,000 − 2,450 = {BOX}</p>', a="3,550", slide="6,000 − 2,450 = ___")),
        dict(low=dict(q=f'<p class="big">8 × 6 = {BOX}</p>', a="48", slide="8 × 6 = ___"),
             high=dict(q=f'<p class="big">125 × 4 = {BOX}</p>', a="500", slide="125 × 4 = ___")),
        dict(low=dict(q=f'<p class="big">¼ of 12 = {BOX}</p>', a="3", slide="¼ of 12 = ___"),
             high=dict(q=f'<p class="big">⅔ of 30 = {BOX}</p>', a="20", slide="⅔ of 30 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">5 × 6 = {SBOX}</p><p class="big">45 − 9 = {SBOX}</p>', a="30 · 36", slide="5 × 6 = ___ · 45 − 9 = ___"),
        dict(q=f'What undoes + 9?{choices(["+ 9", "− 9", "× 9"])}', a="− 9", slide="What undoes + 9?"),
        dict(q=f'Find the missing number.<p class="big">12 × {SBOX} = 84</p>', a="7", slide="12 × ___ = 84"),
    ],
    intro=dict(
        vocab=[("input", "the number that goes in"), ("function", "the rule, like × 6"), ("output", "the number that comes out")],
        svg=machine(5, ["× 6"], 30),
        rule="The machine does the same rule to every input. To find the output, do the rule. To find the input, do the inverse.",
        stem="If the input is ___, then the output is ___.",
    ),
    ido=[
        dict(prompt="Dora's dogs. Each dog has 4 legs. Complete the table. What is the rule?",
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
             work=f'<p class="frame">32 {SBOX} 15 = {SBOX}</p>', a="32 − 15 = 17",
             notes="ASK: 'The rule is + 15. What undoes + 15?' (− 15). Students write − 15 in the red box. 32 − 15 = 17. Check: 17 + 15 = 32."),
        dict(prompt="Find the missing function.", svg=tall_machine([(60, 75), (112, 127)], [None]),
             work=f'<p class="frame">The rule is {W}</p>', a="+ 15",
             notes="ASK: '60 went in, 75 came out. Did it get bigger or smaller?' (bigger, by 15). 'Does + 15 work for 112?' (112 + 15 = 127, yes). Always check the rule on a second pair."),
        dict(prompt="Tiny says the rule is + 10. Is there another rule?",
             svg=machine(5, [None], 15),
             work=f'<p class="frame">5 + 10 = 15</p><p class="frame">5 {SBOX} {SBOX} = 15</p>', a="Yes: × 3. 5 × 3 = 15.",
             notes="SAY: 'Tiny is right: 5 + 10 = 15. Can another rule make 15?' Partners try ×. 5 × 3 = 15. SAY: 'With only one input, more than one rule can work.'"),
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
             work=f'<p class="frame">21 {SBOX} 2 = {SBOX}</p>', a="21 + 2 = 23"),
        dict(stars=2, prompt="Find the input. Work backwards.", svg=machine(None, ["× 10"], 350, back=[None]),
             work=f'<p class="frame">350 {SBOX} 10 = {SBOX}</p>', a="350 ÷ 10 = 35"),
        dict(stars=2, prompt="Complete the function machine.",
             svg=tall_machine([(8, None), (None, 14), (25, None), (None, 40)], ["+ 10"]),
             work="", a="18 · 4 · 35 · 30"),
        dict(stars=3, prompt="Find the missing function.", svg=tall_machine([(2, 10), (5, 25), (10, 50)], [None]),
             work=f'<p class="frame">The rule is {W}</p>', a="× 5"),
        dict(stars=3, prompt="Dora says the rule is + 9. Dexter says the rule is × 2.5. Who is correct?",
             svg=machine(6, [None], 15),
             work=choices(["Dora", "Dexter", "Both"]), a="Both: 6 + 9 = 15 and 6 × 2.5 = 15."),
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
<h4>Key model</h4><p>A labelled machine: blue input box, yellow function box, red output box. Red curved arrows underneath for going backwards with the inverse.</p>
<h4>Avoid</h4><p>Letters and expressions (Step 3), 2-step machines (Step 2), and negative numbers from subtraction this step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, times, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number facts: 5 × 6 = 30, 45 − 9 = 36.</li><li>Inverse operations: + 9 is undone by − 9.</li><li>Missing-number calculations: 12 × 7 = 84.</li></ul>
<div class="dnm"><b>Gate:</b> if inverse operations are not secure, finding the input will fail. Run the TA pre-teach: choose a function (for example “+ 5”), a student passes an input on a whiteboard, you hand back the output.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>input</b> = the number that goes in</li><li><b>function</b> = the rule</li><li><b>output</b> = the number that comes out</li></ul>
<h4>Teacher words</h4><ul><li>“What is the input? What is the function? What is the output?”</li><li>“Do the rule. What comes out?”</li><li>“This machine is just a calculation. Which one?”</li><li>“We know the output. How do we get back to the input?”</li><li>“Which operation undoes this one?”</li></ul>
<h4>Routine</h4><p>Read it, point to the machine, say the rule, solve it, check it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Find a rule from a table (dogs × 4).</li><li>Name the three parts: input, function, output.</li><li>Run forwards: do the operation to the input.</li><li>Link it to a calculation (the machine is 5 × 6).</li><li>Run backwards: to find an input, do the inverse.</li><li>Then find the missing function from input and output pairs.</li></ol>
<h4>Watch for</h4><ul><li><b>Doing the same operation to go back (46 − 3):</b> “The machine took away 3. What undoes − 3?”</li><li><b>Mixing up input and output:</b> “In the front, out the back.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to input, function, output. Partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>32 + 15 to find the input:</b> “+ 15 got us there. What undoes + 15?”</li><li><b>Guessing a rule from one pair:</b> “Does it work for the next pair too?”</li><li><b>Only trying + and −:</b> 5 → 15 can be + 10 or × 3. Check them all.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Add or subtract to undo it?” Then ask the student to explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the machine drawing visible while they write the calculation.</p>
<h4>Skip if overloaded</h4><p>Protect: name the parts and run machines forwards. Reduce or skip: inputs by inverse, missing functions and the Dora / Dexter reasoning until forward machines are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50 → × 2 → 100. Shows: does the operation to the input.</li><li>□ → + 9 → 45, the input is 36 (45 − 9). Shows: uses the inverse to find the input.</li></ul>
<h4>Show call</h4><p>True or false: “If the function changes and the input stays the same, the output will change.” False: 2 + 2 = 4 and 2 × 2 = 4. It depends on the new function.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If the input is ___, then the output is ___.” · “To find the input, I do the inverse: ___.”</p><h4>Support</h4><p>A times table square on the table. Students may write the calculation under each machine.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a place value chart and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="Quick number facts with × and −.", say="“5 × 6? 45 − 9?”", tier2="Times table square for 5 × 6. Count back from 45 for − 9.", stuck="If facts are slow, use small numbers in the machines today."),
    _gd(point="Each operation has an inverse that undoes it.", say="“+ 9 is undone by …?”", ell="Teach “undo”: do it, then undo it (step forward, step back).", watch="Choosing + 9 (the same operation).", stuck="Gate: if inverses are not secure, run the TA pre-teach before finding inputs."),
    _gd(point="Find a missing number with the inverse: 84 ÷ 12.", say="“12 times what is 84? Use the times table, or 84 ÷ 12.”", tier2="Count in 12s: 12, 24, 36 … on fingers.", watch="Writing 72 (84 − 12)."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A function is a rule done to an input. The machine does the same rule to every input.",
                       ell="Pre-teach 3 words only: input = number in; function = the rule; output = number out. Point input, function, output, then say what happens.",
                       student="“If the input is ___, then the output is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: act it out. You are the machine “× 6”: a student hands you 5 on a whiteboard, you hand back 30.")
for p, g in zip(L["ido"], [
    _gd(point="A function is a rule that works for every input: dogs × 4 = legs.", say="“What do we do to the number of dogs to get the legs?”", student="“The rule is × 4 because 1 dog has 4 legs.”",
        ell="Point to each column: dogs, legs. Say “1 dog, 4 legs”.", tier2="Draw 4 legs under each dog if needed.", watch="Adding 4 each time from the last answer and losing track at 10 dogs: “Use the rule: 10 × 4.”"),
    _gd(point="Run forwards: do the operation to the input.", say="“5 goes in. The rule is × 6. 5 × 6 is 30.”", student="“If the input is 5, then the output is 30.”",
        ell="Point: input, function, output. In the front, out the back.", reveals="The machine is a calculation in disguise: 5 × 6."),
    _gd(point="Run backwards: start at the output and do the inverse.", say="“The machine took away 3. What undoes − 3? Add 3.”", student="“To find the input, I do the inverse: 46 + 3 = 49.”",
        tier2="Trace the red arrow with a finger from the output back to the input.", watch="46 − 3 = 43 (the same operation). Check: 43 − 3 is not 46."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Run forwards with +.", student="“If the input is 27, then the output is 36.”", ell="Partner A points, partner B says the stem."),
    _gd(point="Run backwards: the inverse of + 15 is − 15.", say="“+ 15 got us to 32. What undoes + 15?”", student="“To find the input, I do the inverse: 32 − 15 = 17.”",
        watch="32 + 15 = 47 (the same operation).", stuck="Forced choice: “Add or subtract to undo it?” Then check forwards: 17 + 15 = 32."),
    _gd(point="Find the missing function from input and output pairs.", say="“Did the number get bigger or smaller? By how much?”", student="“The rule is + 15 because 60 → 75 and 112 → 127.”",
        watch="Guessing from one pair only: test the rule on the second pair."),
    _gd(point="One pair can fit more than one rule: 5 + 10 = 15 and 5 × 3 = 15.", say="“Tiny is right. Is there another rule?”", student="“The rule could be × 3 because 5 × 3 = 15.”",
        reveals="Students who only try + and − need the reminder: check ×, ÷ too."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Run forwards with −: 50 − 7.", tier2="Count back on a number line: 50 − 10 + 3.", watch="Doing − 7 as + 7 (57)."),
    _gd(point="★ Run forwards with ÷: 50 ÷ 10.", watch="50 ÷ 10 written as 500 (multiplying).", tier2="Times table square on the table: how many 10s in 50?"),
    _gd(point="★ A table is a function machine: wheels = bicycles × 2.", watch="The blank input (18 wheels): go backwards, 18 ÷ 2 = 9.", ell="Say: “1 bicycle, 2 wheels.”"),
    _gd(point="★★ Backwards: − 2 is undone by + 2.", student="“To find the input, I do the inverse: 21 + 2 = 23.”", watch="21 − 2 = 19 (the same operation). Check forwards: 19 − 2 is not 21."),
    _gd(point="★★ Backwards: × 10 is undone by ÷ 10.", watch="350 × 10 = 3,500 (the same operation).", stuck="Check forwards: does 35 × 10 make 350?"),
    _gd(point="★★ One rule for every row: forwards (+ 10) and backwards (− 10).", watch="Doing + 10 on the rows where the output is given.", tier2="Cover the rows you are not working on."),
    _gd(point="★★★ Find the missing function from three pairs.", student="“The rule is × 5 because 2 → 10 and 5 → 25.”", watch="+ 8 (it works for 2 → 10 only). Test it on 5 → 25.", reveals="Checks the rule on more than one pair."),
    _gd(point="★★★ Both rules give 15: 6 + 9 and 6 × 2.5.", student="“Both are correct because 6 + 9 = 15 and 6 × 2.5 = 15.”", reveals="With one input and output, more than one function can fit.", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Run forwards: 50 × 2 = 100.", reveals="Does the operation to the input."),
    _gd(point="Run backwards: 45 − 9 = 36.", reveals="Uses the inverse to find the input. Students who write 54 need the backwards routine again with the red arrow."),
]): p["guide"] = g
