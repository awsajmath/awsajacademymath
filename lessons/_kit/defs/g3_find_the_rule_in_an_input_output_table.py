"""G3 · Find the rule in an input-output table. Custom CCSS lesson #24 · 3.OA.D.9.
No White Rose step exists. Sources: the CCSS standard 3.OA.D.9 (identify arithmetic patterns and explain them using
properties of operations); its Essential Element EE.3.OA.8 (identify arithmetic patterns) for the SPED access notes;
our own problems. Pictures: In / Out tables drawn with svg (pale yellow cells to fill), a rule box to write in."""
from lessons import SBOX, BOX, choices, _gd
from defs._cc_b3 import iotable, icon, row
from defs._w07_g3 import clock
from defs._w10_g2g3 import arr

IO = lambda i, o, rule="", **k: iotable(i, o, rule=rule, **k)

L = dict(
    id="G3_Find_the_rule_in_an_input_output_table", warm_h=30, check_h=48,
    tools=["numberline", "multchart", "hundred", "counters"],
    grade="Grade 3",
    title="Find the rule in an input-output table",
    ican="I can find the rule in an input-output table and use it.",
    ccss="3.OA.D.9",
    wrm="Custom CCSS lesson · #24",
    student_intro="In this lesson we will find the rule in an In and Out table and use it to find missing numbers.",
    warm4=[
        dict(q=f'<p class="big">12 × 2 = {SBOX}</p>', a="24", slide="12 × 2 = ___", strand="Multiplication", when="last week", calc=True),
        dict(q=f'Count the dots. 2 rows of 6.{arr(2, 6)}<p class="big">{SBOX}</p>', a="12", slide="2 rows of 6. How many dots?",
             strand="Multiplication", when="last month"),
        dict(q=f'Write the time.{clock(3, 30, r=60)}<p class="big">{SBOX}</p>', a="3:30 (half past 3)", slide="Write the time.",
             strand="Time", when="last term"),
        dict(q=f'<p class="big">73 − 28 = {SBOX}</p>', a="45", slide="73 − 28 = ___", strand="Add and subtract", when="fluency", calc=True),
    ],
    warm_domains=["Multiplication", "Time"],
    prereq=[
        dict(q=f'<p class="big">7 + 5 = {SBOX}</p>', a="12", slide="7 + 5 = ___"),
        dict(q=f'<p class="big">4 × 3 = {SBOX}</p>', a="12", slide="4 × 3 = ___"),
        dict(q=f'<p class="big">8 + {SBOX} = 12</p>', a="4", slide="8 + ___ = 12"),
    ],
    intro=dict(
        vocab=[("input", "the number that goes in"), ("output", "the number that comes out"), ("rule", "what we do to every input")],
        svg=IO([2, 3, 4, 5], [6, 7, 8, 9], rule="add 4"),
        rule="Look at each input and its output. Find what changes it. Check the rule works for every pair.",
        stem="The rule is ___. Check: ___ → ___.",
    ),
    ido=[
        dict(prompt="Find the rule.", svg=IO([2, 3, 4, 5], [6, 7, 8, 9]), a="add 4 (2 + 4 = 6, 3 + 4 = 7 ...)",
             notes="DO: Point to 2, then 6. ASK: 'What do we do to 2 to make 6?' (add 4.) SAY: 'Check every pair: 3 + 4 = 7, 4 + 4 = 8, 5 + 4 = 9. The rule is add 4.'"),
        dict(prompt="Find the rule. Check every pair.", svg=IO([1, 2, 3, 4], [5, 10, 15, 20]), a="multiply by 5 (add 4 works for 1 → 5 only)",
             notes="THINK ALOUD: '1 to 5: add 4?' Check 2: 2 + 4 = 6, not 10. 'Add 4 does not work.' Try × 5: 1 × 5 = 5, 2 × 5 = 10, 3 × 5 = 15. SAY: 'The rule is multiply by 5. It works for every pair.'"),
        dict(prompt="The rule is subtract 3. Write the missing outputs.", svg=IO([10, 8, 15, 20], [7, 5, None, None], rule="subtract 3"), a="12, 17",
             notes="SAY: 'The rule is subtract 3. Do it to every input.' 15 − 3 = 12. 20 − 3 = 17. Write them in the yellow cells."),
    ],
    wedo=[
        dict(prompt="Find the rule. Write the missing output.", svg=IO([3, 5, 7, 9], [13, 15, 17, None]), a="add 10. 19",
             notes="Partners: 3 to 13. 'What do we do?' (add 10.) Check 5 + 10 = 15. Then 9 + 10 = 19."),
        dict(prompt="Find the rule. Write the missing output.", svg=IO([2, 3, 4, 6], [6, 9, 12, None]), a="multiply by 3. 18",
             notes="ASK: '2 to 6: add 4? Check 3 + 4 = 7. No.' Try × 3: 2 × 3 = 6, 3 × 3 = 9. Then 6 × 3 = 18."),
        dict(prompt="Tiny says, “The rule is add 2.” Circle Yes or No.", svg=IO([2, 3, 4], [4, 6, 8], rule=None, fs=44, cw=90, ch=80),
             work=choices(["Yes", "No"]) + f'<p class="big">3 + 2 = {BOX}</p>', a="No. 3 + 2 = 5, not 6. The rule is multiply by 2.",
             notes="Check Tiny's rule on every pair: 2 + 2 = 4 works, 3 + 2 = 5 does not. SAY: 'A rule must work for every pair.' Find the real rule: × 2."),
        dict(prompt="1 table has 4 chairs. Write the missing numbers.", svg=row(icon("chair", 70), IO([1, 2, 3, 4], [4, 8, None, None], heads=("Tables", "Chairs"), hw=118, rule=None), gap=16),
             a="12, 16 (multiply by 4)",
             notes="ASK: '1 table, 4 chairs. 2 tables?' (8.) 'What is the rule?' (multiply by 4.) 3 × 4 = 12, 4 × 4 = 16."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the rule. Write the missing output.", svg=IO([1, 2, 3, 4], [3, 4, 5, None]), a="add 2. 6"),
        dict(stars=1, prompt="The rule is add 5. Write the missing outputs.", svg=IO([2, 4, 6, 8], [7, 9, None, None], rule="add 5"), a="11, 13"),
        dict(stars=1, prompt="Find the rule. Write the missing output.", svg=IO([10, 9, 8, 7], [8, 7, 6, None]), a="subtract 2. 5"),
        dict(stars=2, prompt="Find the rule. Write the missing output.", svg=IO([2, 3, 4, 5], [10, 15, 20, None]), a="multiply by 5. 25"),
        dict(stars=2, prompt="Find the rule. Write the missing output.", svg=IO([6, 8, 10, 12], [3, 4, 5, None]), a="divide by 2. 6"),
        dict(stars=2, prompt="The rule is add 6. Write the missing inputs.", svg=IO([4, None, 9, None], [10, 13, 15, 20], rule="add 6"), a="7, 14"),
        dict(stars=3, prompt="Amal says, “The rule is add 6.” 1. Circle Yes or No. 2. Complete.", svg=IO([2, 4, 5], [8, 16, 20], rule="", fs=44, cw=90, ch=80),
             work=choices(["Yes", "No"]) + f'<p class="big">4 + 6 = {BOX}</p>', a="No. 4 + 6 = 10, not 16. The rule is multiply by 4."),
        dict(stars=3, prompt="1 book costs QR 3. Write the missing costs.", svg=IO([1, 2, 4, 5], ["QR 3", "QR 6", None, None], heads=("Books", "Cost"), cw=96, hw=110, fs=28, rule=""),
             a="QR 12, QR 15. The rule is multiply by 3."),
    ],
    exit=[
        dict(prompt="Find the rule. Write the missing output.", svg=IO([3, 4, 5, 6], [7, 8, 9, None]), work="", a="add 4. 10"),
        dict(prompt="Find the rule. Write the missing output.", svg=IO([1, 2, 3, 4], [2, 4, 6, None]), work="", a="multiply by 2. 8"),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.OA.D.9 / EE.3.OA.8, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.OA.D.9"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A rule does the same thing to every input: “The rule is ___. Check: ___ → ___.”</p>
<div class="dnm"><b>Do not miss:</b> check the rule on EVERY pair. A rule that works for one pair only (1 → 5: add 4) is not the rule.</div>
<h4>Key model</h4><p>The In and Out table, read down each column: input on top, output under it.</p>
<h4>Avoid</h4><p>Looking along the Out row only (5, 10, 15: “add 5”). The rule goes from In to Out.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. 12 × 2 (last week), an array (last month), the time (earlier), subtract (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>7 + 5 = 12.</li><li>4 × 3 = 12.</li><li>8 + 4 = 12 (find the missing number).</li></ul>
<div class="dnm"><b>Gate:</b> if 8 + ___ = 12 is not secure, practice “what do I add?” on a number line before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>input</b> = the number that goes in</li><li><b>output</b> = the number that comes out</li><li><b>rule</b> = what we do to every input</li></ul>
<h4>Teacher words</h4><ul><li>“What do we do to the input to make the output?”</li><li>“Does it work for every pair?”</li><li>“Add, subtract, multiply or divide?”</li></ul>
<h4>Routine</h4><p>Look at the first pair, guess the rule, check every pair, then use the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add 4: every pair works.</li><li>1 → 5 looks like add 4, but 2 → 10: the rule is multiply by 5.</li><li>Use a given rule (subtract 3) to fill the table.</li></ol>
<h4>Watch for</h4><ul><li><b>Rule from the Out row only:</b> “Go from In to Out, top to bottom.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the rule, partner B checks it on every pair.</p>
<h4>Watch for</h4><ul><li><b>Accepting Tiny's rule after one pair:</b> “Check the next pair too.”</li></ul>
<h4>If stuck</h4><p>Add rules only, with numbers under 20 and a number line.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. A number line and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find an add or multiply rule, use a given rule. Leave missing inputs and the ★★★ problems until rules are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Add 4: 10. Shows: finds an add rule.</li><li>Multiply by 2: 8. Shows: checks every pair (add 1 fails).</li></ul>
<h4>Show call</h4><p>In 1, 2, 3; Out 4, 8, 12. “Is the rule add 3?” (No: 2 + 3 = 5. Multiply by 4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The rule is ___. Check: ___ → ___.” “It is not ___ because ___.”</p><h4>Support</h4><p>Number line 0 to 30, multiplication chart, counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. Counters for box 2, a geared clock for box 3.")
L["learn_guide"] = _gd(intro="In this lesson we will find the rule in an In and Out table and use it to find missing numbers.",
                       point="A rule is one change that works for every input. One pair can fool us, so check every pair.",
                       ell="Pre-teach 3 words: input (point in), output (point out), rule. Gesture: hand in, hand out.",
                       student="“The rule is ___. Check: ___ → ___.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.OA.8 (identify arithmetic patterns): act it out. A student is the machine; give 2 cubes, they add 4 and give back 6.")
NL = lambda a, b, j, lab: {"k": "numberline", "from": a, "to": b, "jumps": [[x, x + j, lab] for x in range(a, b - j + 1, j)][:4]}
for p, g in zip(L["prereq"], [
    _gd(intro="We add 7 and 5.", steps=["Start at 7.", "Count on 5: 8, 9, 10, 11, 12."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 12, "+5"]]}],
        point="7 + 5: make 10 (7 + 3), then 2 more.", ell="Frame: “7 plus 5 is 12.”", tier2="Count on with fingers.", watch="Writing 11 (counts 7 again). Response: “Start AFTER 7.”"),
    _gd(intro="We multiply 4 by 3.", steps=["4 × 3 is 4 groups of 3.", "Count in 3s: 3, 6, 9, 12."], tools=[{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "row": 3, "hit": [3, 4]}],
        point="4 groups of 3.", ell="Frame: “4 times 3 is 12.”", tier2="Build 4 groups of 3 cubes.", watch="Writing 7 (added). Response: “× is groups of.”"),
    _gd(intro="What do we add to 8 to make 12?", steps=["Start at 8.", "Count on to 12: 9, 10, 11, 12.", "We counted 4."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[8, 12, "?"]]}],
        point="8 and how many more make 12? Count on from 8.", ell="Frame: “8 and ___ more is 12.”",
        tier2="Count on with fingers from 8.", watch="Writing 20 (adds 8 + 12). Response: “What do we ADD to 8?”",
        stuck="Gate: if this is not secure, practice “what do I add?” on a number line first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="We find the rule for this table.", steps=["Look at the first pair: 2 → 6.", "Ask: “What do we do to 2 to make 6?” Add 4.", "Check every pair: 3 + 4 = 7, 4 + 4 = 8, 5 + 4 = 9.", "Say: “The rule is add 4.”"],
        tools=[NL(2, 9, 4, "+4")], point="2 becomes 6, 3 becomes 7: each input grows by the same amount, 4.", say="“What do we do to the input?”",
        student="“The rule is add 4. Check: 3 → 7.”", ell="Gesture: hand in for input, hand out for output.", tier2="Counters: 2 counters, add 4, count 6.",
        watch="Saying add 1 (reads 6, 7, 8 along the Out row). Response: “Go from In to Out, top to bottom.”"),
    _gd(intro="We test a rule on every pair.", steps=["First pair: 1 → 5. Add 4?", "Check: 2 + 4 = 6, not 10. No.", "Try × 5: 1 × 5 = 5, 2 × 5 = 10.", "Check 3 and 4. The rule is multiply by 5."],
        tools=[{"k": "multchart", "col": 5}, NL(1, 20, 4, "+4")], point="Add 4 works for 1 → 5 but not for 2 → 10, so it is not the rule. × 5 works for every pair.", say="“Does add 4 work for 2?”",
        student="“The rule is multiply by 5.”", ell="Forced choice: “add or multiply?”", tier2="Look down the 5 column of the chart: 5, 10, 15, 20.",
        watch="Stopping at add 4. Response: “Check the next pair.”"),
    _gd(intro="We use the rule subtract 3.", steps=["Read the rule: subtract 3.", "15 − 3 = 12.", "20 − 3 = 17.", "Write them in the yellow cells."],
        tools=[{"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 12, "−3"], [20, 17, "−3"]]}], point="The rule tells us what to do to each input: take 3 away.",
        student="“15 − 3 = 12.”", ell="Frame: “___ minus 3 is ___.”", tier2="Count back 3 on a number line.",
        watch="Adding 3 (writes 18). Response: “The rule says subtract.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We find the rule and the missing output.", steps=["3 → 13: add 10.", "Check: 5 + 10 = 15, 7 + 10 = 17.", "9 + 10 = 19."], tools=[{"k": "hundred", "shade": [3, 13, 5, 15, 7, 17, 9, 19]}],
        point="Each output is 10 more than its input, so the rule is add 10.", student="“The rule is add 10. 9 → 19.”", ell="Partners say the stem.", tier2="Use the hundred square: down 1 row is add 10.",
        watch="Writing 18 or 20. Response: “Add 10 to 9.”"),
    _gd(intro="We find the rule and the missing output.", steps=["2 → 6: add 4? Check 3 + 4 = 7. No.", "Try × 3: 2 × 3 = 6, 3 × 3 = 9, 4 × 3 = 12.", "6 × 3 = 18."],
        tools=[{"k": "multchart", "col": 3}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}], point="Add 4 fails for 3 → 9; 3 groups of each input works for every pair.", student="“The rule is multiply by 3.”",
        ell="Frame: “The rule is ___. Check: ___ → ___.”", tier2="Look down the 3 column.", watch="Writing 15 (adds 3 along the Out row). Response: “6 is the input. 6 × 3?”"),
    _gd(intro="Tiny says the rule is add 2. Is Tiny right?", steps=["Check 2 + 2 = 4: yes.", "Check 3 + 2 = 5: not 6.", "Circle No. The rule is multiply by 2."],
        tools=[{"k": "multchart", "col": 2}], point="Tiny's rule works for 2 → 4 only; a rule must work for every pair.", student="“No. 3 + 2 = 5, not 6.”",
        ell="Thumbs up or down, then the frame.", tier2="Check each pair with counters.", watch="Circling Yes after one pair. Response: “Check the next pair.”"),
    _gd(intro="1 table has 4 chairs. How many chairs for 3 and 4 tables?", steps=["1 table → 4 chairs.", "2 tables → 8 chairs.", "The rule is multiply by 4.", "3 × 4 = 12, 4 × 4 = 16."],
        tools=[{"k": "equalgroups", "groups": 4, "each": 4, "item": "chairs"}, {"k": "multchart", "col": 4}], point="Each table adds 4 more chairs, so chairs = tables × 4.", student="“3 tables have 12 chairs.”",
        ell="Point to the chair picture. Frame: “___ tables have ___ chairs.”", tier2="Draw 4 chairs round each table.",
        watch="Writing 9, 10 (adds 1). Response: “Each table brings 4 chairs.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="We find an add rule.", steps=["1 → 3: add 2.", "Check 2 + 2 = 4, 3 + 2 = 5.", "4 + 2 = 6."], tools=[NL(1, 6, 2, "+2")],
        point="Each output is 2 more than its input.", tell="“Go from In to Out.”", ell="Frame: “The rule is add ___.”", tier2="Counters on each input.", watch="Writing add 1 (reads the Out row). Response: “1 to 3?”"),
    _gd(intro="We use the rule add 5.", steps=["Read the rule: add 5.", "6 + 5 = 11.", "8 + 5 = 13."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[6, 11, "+5"], [8, 13, "+5"]]}],
        point="The rule is given: do add 5 to each input.", tell="“Do the rule to the input on top.”", ell="Frame: “6 plus 5 is ___.”", tier2="Count on 5 with fingers.", watch="Writing 11, 13 in the wrong cells. Response: “The output goes under its input.”"),
    _gd(intro="We find a subtract rule.", steps=["10 → 8: subtract 2.", "Check 9 − 2 = 7.", "7 − 2 = 5."], tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 8, "−2"], [7, 5, "−2"]]}],
        point="Each output is 2 less than its input.", tell="“The output is smaller: subtract.”", ell="Frame: “The rule is subtract ___.”", tier2="Count back on a number line.", watch="Writing add 2. Response: “Smaller output: take away.”"),
    _gd(intro="We find a multiply rule.", steps=["2 → 10: add 8? Check 3 + 8 = 11. No.", "Try × 5: 2 × 5 = 10, 3 × 5 = 15.", "5 × 5 = 25."], tools=[{"k": "multchart", "col": 5}],
        point="★★ Add fails after the first pair; each output is 5 groups of its input.", tell="“Check your rule on 2 pairs.”", ell="Forced choice: “add or multiply?”", tier2="Look down the 5 column.", watch="Writing 25 from counting on 5 in the Out row: right answer, wrong reason. Response: “Say the rule from In to Out.”"),
    _gd(intro="We find a divide rule.", steps=["6 → 3: half.", "Check 8 → 4, 10 → 5.", "The rule is divide by 2. 12 ÷ 2 = 6."], tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}],
        point="★★ Each output is half its input: split it into 2 equal groups.", tell="“The output is smaller. Is it half?”", ell="Frame: “The rule is divide by ___.”", tier2="Share counters into 2 groups.", watch="Writing subtract 3 (works for 6 only). Response: “Check 8: 8 − 3 = 5, not 4.”"),
    _gd(intro="We use the rule backward to find inputs.", steps=["The rule is add 6.", "What add 6 makes 13? 7.", "What add 6 makes 20? 14.", "Check: 7 + 6 = 13."], tools=[{"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 13, "+6"], [14, 20, "+6"]]}],
        point="★★ The output is 6 more than the input, so go back: take 6 away.", tell="“What number + 6 makes 13?”", ell="Frame: “___ + 6 = 13.”", tier2="Count back 6 from 13.", watch="Writing 19 (adds 6 to 13). Response: “The input is BEFORE the rule.”"),
    _gd(intro="Amal says the rule is add 6. Is Amal right?", steps=["Check 2 + 6 = 8: yes.", "Check 4 + 6 = 10, not 16: No.", "Try × 4: 2 × 4 = 8, 4 × 4 = 16, 5 × 4 = 20.", "Write: multiply by 4."],
        tools=[{"k": "multchart", "col": 4}], point="★★★ Test Amal's rule on every pair; when it fails, look for groups of 4.", student="“No. 4 + 6 = 10. The rule is multiply by 4.”",
        tell="“A rule must work for every pair.”", ell="Frame: “It is not ___ because ___.”", tier2="Forced choice: “multiply by 4 or add 6?”",
        watch="Circling Yes after one pair. Response: “Check 4.”", reveals="Checks every pair before deciding."),
    _gd(intro="1 notebook costs QR 3. What do 4 and 5 notebooks cost?", steps=["1 → QR 3, 2 → QR 6.", "The rule is multiply by 3.", "4 × 3 = 12: QR 12.", "5 × 3 = 15: QR 15."],
        tools=[{"k": "coins", "currency": "QR", "bills": [1, 1, 1]}, {"k": "multchart", "col": 3}], point="★★★ Each book adds QR 3 more, so cost = books × 3.", student="“5 notebooks cost QR 15.”",
        tell="“Write QR in front of the number.”", ell="Frame: “___ notebooks cost QR ___.”", tier2="Use QR 1 notes: 3 for each notebook.",
        watch="Writing QR 10, QR 11 (adds 1). Response: “Each notebook adds QR 3.”", reveals="Uses a rule in a real context."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We find the rule and the missing output.", steps=["3 → 7: add 4.", "6 + 4 = 10."], tools=[NL(3, 10, 4, "+4")],
        point="Each output is 4 more than its input.", ell="Read the task aloud once.", tier2="No prompting.", watch="Writing 10 with no rule. Note who cannot name it.", reveals="Finds and uses an add rule."),
    _gd(intro="We find the rule and the missing output.", steps=["1 → 2, 2 → 4: multiply by 2.", "4 × 2 = 8."], tools=[{"k": "multchart", "col": 2}],
        point="Each output is 2 groups of its input.", ell="Read the task aloud once.", tier2="No prompting.", watch="Writing add 1 (1 → 2 only). Note it for tomorrow.", reveals="Checks every pair."),
]): p["guide"] = g
