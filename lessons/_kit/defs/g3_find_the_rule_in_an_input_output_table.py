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
        dict(q=f'<p class="big">10 more than 386 is {SBOX}</p>', a="396", slide="10 more than 386 is ___",
             strand="Place value", when="last month"),
        dict(q=f'Write the time.{clock(3, 30, r=80)}<p class="big">{SBOX}</p>', a="3:30 (half past 3)", slide="Write the time.",
             strand="Time", when="last term"),
        dict(q=f'<p class="big">73 − 28 = {SBOX}</p>', a="45", slide="73 − 28 = ___", strand="Add and subtract", when="fluency", calc=True),
    ],
    warm_domains=["Multiplication", "Place value", "Time", "Add and subtract"],
    prereq=[
        dict(q=f'<p class="big">8 + {SBOX} = 12</p>', a="4", slide="8 + ___ = 12"),
        dict(q=f'<p class="big">7 + 5 = {SBOX}</p>', a="12", slide="7 + 5 = ___"),
        dict(q=f'<p class="big">4 × 3 = {SBOX}</p>', a="12", slide="4 × 3 = ___"),
    ],
    intro=dict(
        vocab=[("input", "the number that goes in"), ("output", "the number that comes out"), ("rule", "what we do to every input")],
        svg=IO([1, 2, 3, 4], [4, 5, 6, 7], rule="add 3"),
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
        dict(prompt="Dawood says, “The rule is add 2.” Circle Yes or No.", svg=IO([2, 3, 4], [4, 6, 8], rule=None, fs=44, cw=90, ch=80),
             work=choices(["Yes", "No"]) + f'<p class="big">3 + 2 = {BOX}</p>', a="No. 3 + 2 = 5, not 6. The rule is multiply by 2.",
             notes="Check Dawood's rule on every pair: 2 + 2 = 4 works, 3 + 2 = 5 does not. SAY: 'A rule must work for every pair.' Find the real rule: × 2."),
        dict(prompt="1 table has 4 chairs. Write the missing numbers.", svg=IO([1, 2, 3, 4], [4, 8, None, None], heads=("Tables", "Chairs"), hw=118, rule=None),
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
        dict(stars=3, prompt="1 book costs QR 3. Write the missing costs.", svg=IO([1, 2, 4, 5], ["QR 3", "QR 6", None, None], heads=("Books", "Cost"), cw=84, hw=100, fs=30, rule=""),
             a="QR 12, QR 15. The rule is multiply by 3."),
    ],
    exit=[
        dict(prompt="Find the rule. Write the missing output.", svg=IO([1, 3, 5, 7], [8, 10, 12, None]), work="", a="add 7. 14"),
        dict(prompt="Find the rule. Write the missing output.", svg=IO([1, 2, 3, 4], [10, 20, 30, None]), work="", a="multiply by 10. 40"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Find the rule. Write the missing output.", svg=IO([2, 3, 4, 5], [5, 6, 7, None]), a="add 3. 8"),
    dict(stars=1, extra=True, prompt="The rule is subtract 4. Write the missing outputs.", svg=IO([9, 7, 12, 15], [5, 3, None, None], rule="subtract 4"), a="8, 11"),
    dict(stars=2, extra=True, prompt="Find the rule. Write the missing output.", svg=IO([3, 4, 5, 7], [6, 8, 10, None]), a="multiply by 2. 14"),
    dict(stars=2, extra=True, prompt="The rule is add 8. Write the missing inputs.", svg=IO([2, None, 6, None], [10, 12, 14, 19], rule="add 8"), a="4, 11"),
    dict(stars=3, extra=True, prompt="1 box has 6 eggs. Write the missing numbers.", svg=IO([1, 2, 4, 5], [6, 12, None, None], heads=("Boxes", "Eggs"), hw=118, rule=""),
         a="24, 30. The rule is multiply by 6."),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.OA.D.9 / EE.3.OA.8, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.OA.D.9"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A rule does the same thing to every input: “The rule is ___. Check: ___ → ___.”</p>
<div class="dnm"><b>Do not miss:</b> check the rule on EVERY pair. A rule that works for one pair only (1 → 5: add 4) is not the rule.</div>
<h4>Key model</h4><p>The In and Out table, read down each column: input on top, output under it.</p>
<h4>Avoid</h4><p>Looking along the Out row only (5, 10, 15: “add 5”). The rule goes from In to Out.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Rotate: multiplication (last week), place value (last month), time (last term), subtract (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>8 + 4 = 12 (find the missing number).</li><li>7 + 5 = 12.</li><li>4 × 3 = 12.</li></ul>
<div class="dnm"><b>Gate:</b> if 8 + ___ = 12 is not secure, practice “what do I add?” on a number line before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>input</b> = the number that goes in</li><li><b>output</b> = the number that comes out</li><li><b>rule</b> = what we do to every input</li></ul>
<h4>Teacher words</h4><ul><li>“What do we do to the input to make the output?”</li><li>“Does it work for every pair?”</li><li>“Add, subtract, multiply or divide?”</li></ul>
<h4>Routine</h4><p>Look at the first pair, guess the rule, check every pair, then use the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add 4: every pair works.</li><li>1 → 5 looks like add 4, but 2 → 10: the rule is multiply by 5.</li><li>Use a given rule (subtract 3) to fill the table.</li></ol>
<h4>Watch for</h4><ul><li><b>Rule from the Out row only:</b> “Go from In to Out, top to bottom.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the rule, partner B checks it on every pair.</p>
<h4>Watch for</h4><ul><li><b>Accepting Dawood's rule after one pair:</b> “Check the next pair too.”</li></ul>
<h4>If stuck</h4><p>Add rules only, with numbers under 20 and a number line.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. A number line and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find an add or multiply rule, use a given rule. Leave missing inputs and the ★★★ problems until rules are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Add 7: 14. Shows: finds an add rule.</li><li>Multiply by 10: 40. Shows: checks every pair (add 9 fails).</li></ul>
<h4>Show call</h4><p>In 2, 4, 6; Out 4, 8, 12. “Is the rule add 2?” (No: 4 + 2 = 6. Multiply by 2.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The rule is ___. Check: ___ → ___.” “It is not ___ because ___.”</p><h4>Support</h4><p>Number line 0 to 30, multiplication chart, counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. A hundred square for box 2, a geared clock for box 3.")
L["learn_guide"] = _gd(intro="In this lesson we will find the rule in an In and Out table and use it to find missing numbers.",
                       point="A rule is one change that works for every input. One pair can fool us, so check every pair.",
                       ell="Pre-teach 3 words: input (point in), output (point out), rule. Gesture: hand in, hand out.",
                       student="“The rule is ___. Check: ___ → ___.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.OA.8 (identify arithmetic patterns): act it out. A student is the machine; give 2 cubes, they add 4 and give back 6.")
NL = lambda a, b, j, lab: {"k": "numberline", "from": a, "to": b, "jumps": [[x, x + j, lab] for x in range(a, b - j + 1, j)][:4]}
for p, g in zip(L["prereq"], [
    _gd(intro="What do we add to 8 to make 12?", steps=["Start at 8.", "Count on to 12: 9, 10, 11, 12.", "We counted 4."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[8, 12, "?"]]}],
        point="8 and how many more make 12? Count on from 8.", ell="Frame: “8 and ___ more is 12.”",
        tier2="Count on with fingers from 8.", watch="Writing 20 (adds 8 + 12). Response: “What do we ADD to 8?”",
        stuck="Gate: if this is not secure, practice “what do I add?” on a number line first."),
    _gd(intro="We add 7 and 5.", steps=["Start at 7.", "Count on 5: 8, 9, 10, 11, 12."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 12, "+5"]]}],
        point="7 + 5: make 10 (7 + 3), then 2 more.", ell="Frame: “7 plus 5 is 12.”", tier2="Count on with fingers.", watch="Writing 11 (counts 7 again). Response: “Start AFTER 7.”"),
    _gd(intro="We multiply 4 by 3.", steps=["4 × 3 is 4 groups of 3.", "Count in 3s: 3, 6, 9, 12."], tools=[{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "row": 3, "hit": [3, 4]}],
        point="4 groups of 3.", ell="Frame: “4 times 3 is 12.”", tier2="Build 4 groups of 3 cubes.", watch="Writing 7 (added). Response: “× is groups of.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="We find the rule for this table.", steps=["Look at the first pair: 2 → 6.", "Ask: “What do we do to 2 to make 6?” Add 4.", "Check every pair: 3 + 4 = 7, 4 + 4 = 8, 5 + 4 = 9.", "Say: “The rule is add 4.”"],
        tools=[NL(2, 9, 4, "+4")], point="2 becomes 6, 3 becomes 7: each input grows by the same amount, 4.", say="“What do we do to the input?”",
        student="“The rule is add 4. Check: 3 → 7.”", ell="Gesture: hand in for input, hand out for output.", tier2="Counters: 2 counters, add 4, count 6.",
        watch="Saying add 1 (reads 6, 7, 8 along the Out row). Response: “Go from In to Out, top to bottom.”"),
    _gd(intro="We check a rule on every pair.", steps=["First pair: 1 → 5. Add 4?", "Check: 2 + 4 = 6, not 10. No.", "Try × 5: 1 × 5 = 5, 2 × 5 = 10.", "Check 3 and 4. The rule is multiply by 5."],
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
    _gd(intro="Dawood says the rule is add 2. Is Dawood right?", steps=["Check 2 + 2 = 4: yes.", "Check 3 + 2 = 5: not 6.", "Circle No. The rule is multiply by 2."],
        tools=[{"k": "multchart", "col": 2}], point="Dawood's rule works for 2 → 4 only; a rule must work for every pair.", student="“No. 3 + 2 = 5, not 6.”",
        ell="Thumbs up or down, then the frame.", tier2="Check each pair with counters.", watch="Circling Yes after one pair. Response: “Check the next pair.”"),
    _gd(intro="1 table has 4 chairs. How many chairs for 3 and 4 tables?", steps=["1 table → 4 chairs.", "2 tables → 8 chairs.", "The rule is multiply by 4.", "3 × 4 = 12, 4 × 4 = 16."],
        tools=[{"k": "equalgroups", "groups": 4, "each": 4, "item": "chairs"}, {"k": "multchart", "col": 4}], point="Each table adds 4 more chairs, so chairs = tables × 4.", student="“3 tables have 12 chairs.”",
        ell="Point to the chair picture. Frame: “___ tables have ___ chairs.”", tier2="Draw 4 chairs around each table.",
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
    _gd(intro="1 book costs QR 3. What do 4 and 5 books cost?", steps=["1 → QR 3, 2 → QR 6.", "The rule is multiply by 3.", "4 × 3 = 12: QR 12.", "5 × 3 = 15: QR 15."],
        tools=[{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 4, 5], "outputs": [3, 6, "?", "?"], "hideRule": True}, {"k": "coins", "bills": [1, 1, 1], "grade": 3}, {"k": "multchart", "col": 3}],
        point="★★★ Each book adds QR 3 more, so cost = books × 3.", student="“5 books cost QR 15.”",
        tell="“Write QR in front of the number.”", ell="Frame: “___ books cost QR ___.”", tier2="Use QR 1 notes: 3 for each book.",
        watch="Writing QR 9, QR 12 (counts on QR 3 from QR 6 and misses that 3 is skipped). Response: “Look at the input: 4 books, 4 × 3.”", reveals="Uses a rule in a real context."),
    _gd(intro="We find an add rule.", steps=["2 → 5: add 3.", "Check 3 + 3 = 6, 4 + 3 = 7.", "5 + 3 = 8."], tools=[NL(2, 8, 3, "+3")],
        point="Each output is 3 more than its input.", tell="“Go from In to Out.”", ell="Frame: “The rule is add ___.”", tier2="Counters on each input.", watch="Writing add 1 (reads the Out row). Response: “2 to 5?”"),
    _gd(intro="We use the rule subtract 4.", steps=["Read the rule: subtract 4.", "12 − 4 = 8.", "15 − 4 = 11."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 8, "−4"], [15, 11, "−4"]]}],
        point="The rule is given: take 4 away from each input.", tell="“Do the rule to the input on top.”", ell="Frame: “12 take away 4 is ___.”", tier2="Count back 4 with fingers.", watch="Writing 16, 19 (adds 4). Response: “Subtract means take away.”"),
    _gd(intro="We find a multiply rule.", steps=["3 → 6: add 3? Check 4 + 3 = 7, not 8. No.", "Try × 2: 3 × 2 = 6, 4 × 2 = 8, 5 × 2 = 10.", "7 × 2 = 14."], tools=[{"k": "multchart", "col": 2}],
        point="★★ Add 3 fails after the first pair; each output is double its input.", tell="“Check your rule on 2 pairs.”", ell="Forced choice: “add or multiply?”", tier2="Look down the 2 column.", watch="Writing 12 (adds 2 along the Out row). Response: “Say the rule from In to Out: 7 × 2.”"),
    _gd(intro="We use the rule backward to find inputs.", steps=["The rule is add 8.", "What add 8 makes 12? 4.", "What add 8 makes 19? 11.", "Check: 4 + 8 = 12."], tools=[{"k": "numberline", "from": 0, "to": 20, "jumps": [[4, 12, "+8"], [11, 19, "+8"]]}],
        point="★★ The output is 8 more than the input, so go back: take 8 away.", tell="“What number + 8 makes 12?”", ell="Frame: “___ + 8 = 12.”", tier2="Count back 8 from 12.", watch="Writing 20 (adds 8 to 12). Response: “The input is BEFORE the rule.”"),
    _gd(intro="1 box has 6 eggs. How many eggs in 4 and 5 boxes?", steps=["1 → 6, 2 → 12.", "The rule is multiply by 6.", "4 × 6 = 24.", "5 × 6 = 30."],
        tools=[{"k": "ruletable", "rule": "× 6", "inputs": [1, 2, 4, 5], "outputs": [6, 12, "?", "?"], "hideRule": True}, {"k": "multchart", "col": 6}],
        point="★★★ Each box adds 6 more eggs, so eggs = boxes × 6.", student="“5 boxes have 30 eggs.”",
        tell="“Look at the input: how many boxes?”", ell="Frame: “___ boxes have ___ eggs.”", tier2="Use an egg box or 6 counters for each box.",
        watch="Writing 18, 24 (counts on 6 from 12 and misses that 3 is skipped). Response: “Look at the input: 4 boxes, 4 × 6.”", reveals="Uses a rule in a real context."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We find the rule and the missing output.", steps=["1 → 8: add 7.", "Check 3 + 7 = 10, 5 + 7 = 12.", "7 + 7 = 14."], tools=[{"k": "ruletable", "rule": "+ 7", "inputs": [1, 3, 5, 7], "outputs": [8, 10, 12, "?"], "hideRule": True}, NL(1, 14, 7, "+7")],
        point="Each output is 7 more than its input, for every pair.", ell="Read the task aloud once.", tier2="No prompting.", watch="Writing add 2 (reads 8, 10, 12 along the Out row). Note who reads the Out row.", reveals="Finds and uses an add rule."),
    _gd(intro="We find the rule and the missing output.", steps=["1 → 10: add 9? Check 2 + 9 = 11. No.", "Try × 10: 2 × 10 = 20, 3 × 10 = 30.", "4 × 10 = 40."], tools=[{"k": "ruletable", "rule": "× 10", "inputs": [1, 2, 3, 4], "outputs": [10, 20, 30, "?"], "hideRule": True}, {"k": "multchart", "col": 10}],
        point="Add 9 works for 1 → 10 only. Each output is 10 times its input.", ell="Read the task aloud once.", tier2="No prompting.", watch="Writing add 9 (1 → 10 only). Note it for tomorrow.", reveals="Checks every pair."),
]): p["guide"] = g


# ---------- 26 Nov: Visual / concrete support card on every problem, warm-up guides with tools ----------
def S(concrete, visual, say, ideas, *tools):
    return dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=list(tools))


RT = lambda rule, ins, outs, hide=True: {"k": "ruletable", "rule": rule, "inputs": ins, "outputs": outs, "hideRule": hide}
ACT = "Act it out: one student is the machine. Give the input, get the output."
SUP = {
    "prereq": [
        S(["Make 8 with cubes.", "Add cubes one at a time to make 12.", "Count the cubes you added: 4."], ["Draw a bar: 12 split into 8 and ?.", "Count on from 8 to 12."],
          "“What do we add to 8 to make 12? Count on.”", "Try 8 + ___ = 10 first.", {"k": "partwhole", "whole": 12, "parts": [8, "?"]}),
        S(["Make 7 with cubes. Add 5 more.", "Move 3 to make 10. 2 are left.", "Count: 12."], ["Draw a number line from 7.", "Jump + 3 to 10, + 2 to 12."],
          "“7 + 3 makes 10. Then 2 more is 12.”", "Use a ten frame: fill it, then count the rest.", {"k": "tenframe", "count": 7, "count2": 5}),
        S(["Make 4 groups of 3 cubes.", "Count in 3s: 3, 6, 9, 12."], ["Draw a 3 by 4 array.", "Count the dots in 3s."],
          "“4 × 3 is 4 equal groups of 3.”", "Count in 3s on a number line.", {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3}),
    ],
    "ido": [
        S(["Put 2 counters in the In box.", "Add 4 counters: 6 in the Out box.", "Do the same for 3, 4, 5."], ["Draw an arrow from 2 to 6 and write + 4.", "Draw the same arrow for each pair."],
          "“The rule is the same change for every input.”", ACT, RT("+ 4", [2, 3, 4, 5], [6, 7, 8, 9])),
        S(["Make 1 group of 5 counters, then 2 groups, then 3.", "Count each time: 5, 10, 15.", "Try add 4 on 2: 6 counters, not 10."], ["Draw 2 groups of 5 dots: 10.", "Draw arrows from In to Out: × 5."],
          "“Add 4 works for 1 only. A rule must work for every pair.”", "Test each rule on 2 pairs with a partner.", RT("× 5", [1, 2, 3, 4], [5, 10, 15, 20])),
        S(["Make 15 with cubes. Take away 3: 12.", "Make 20. Take away 3: 17."], ["Draw a number line.", "Jump back 3 from 15 and from 20."],
          "“The rule tells us what to do. Subtract 3 from each input.”", ACT, RT("− 3", [10, 8, 15, 20], [7, 5, "?", "?"], False)),
    ],
    "wedo": [
        S(["Make 3 with cubes. Add a ten rod: 13.", "Do the same for 5, 7 and 9."], ["On a hundred square, go down 1 row from 3: 13.", "Down 1 row from 9: 19."],
          "“Down 1 row on the hundred square is add 10.”", ACT, RT("+ 10", [3, 5, 7, 9], [13, 15, 17, "?"]), {"k": "hundred", "shade": [3, 13, 5, 15, 7, 17, 9, 19]}),
        S(["Make 3 groups of 2 cubes: 6.", "Make 3 groups of 3: 9. 3 groups of 4: 12.", "Make 3 groups of 6: 18."], ["Draw arrows In to Out.", "Write × 3 on each arrow."],
          "“Add 4 fails at 3 → 9. Times 3 works for every pair.”", "Read down the 3 column on the chart.", RT("× 3", [2, 3, 4, 6], [6, 9, 12, "?"])),
        S(["Make 3 cubes. Add 2: 5 cubes.", "Look at the table: 6. Not the same.", "Make 2 groups of 3: 6."], ["Write 2 + 2 = 4 ✓ and 3 + 2 = 5 ✗.", "Write 3 × 2 = 6 ✓."],
          "“Dawood's rule works for one pair. It must work for every pair.”", "A partner plays Dawood; the other checks.", RT("× 2", [2, 3, 4], [4, 6, 8])),
        S(["Put 4 chairs at 1 table (use cubes).", "Add a table and 4 more chairs each time.", "Count the chairs: 4, 8, 12, 16."], ["Draw 3 tables with 4 chairs each.", "Count in 4s."],
          "“Each table brings 4 chairs, so chairs = tables × 4.”", "Act it out with real classroom chairs.", RT("× 4", [1, 2, 3, 4], [4, 8, "?", "?"]), {"k": "equalgroups", "groups": 3, "each": 4, "item": "chairs"}),
    ],
    "youdo": [
        S(["Put 1 counter in. Add 2: 3 counters.", "Do it for 2, 3 and 4."], ["Draw an arrow from 1 to 3: + 2.", "Do it for each pair."],
          "“Same change each time: add 2.”", ACT, RT("+ 2", [1, 2, 3, 4], [3, 4, 5, "?"])),
        S(["Make 6 with cubes. Add 5: 11.", "Make 8. Add 5: 13."], ["Draw a number line.", "Jump + 5 from 6 and from 8."],
          "“Do the rule to the input on top. The answer goes below it.”", ACT, RT("+ 5", [2, 4, 6, 8], [7, 9, "?", "?"], False)),
        S(["Make 10 cubes. Take away 2: 8.", "Do it for 9, 8 and 7."], ["Draw a number line.", "Jump back 2 from each input."],
          "“The output is smaller, so we subtract.”", ACT, RT("− 2", [10, 9, 8, 7], [8, 7, 6, "?"])),
        S(["Make 2 groups of 5 counters: 10.", "Make 3 groups of 5: 15. 5 groups of 5: 25."], ["Draw 5 groups of 5 dots.", "Write × 5 on each arrow."],
          "“Each output is 5 groups of its input.”", "Count in 5s on a number line.", RT("× 5", [2, 3, 4, 5], [10, 15, 20, "?"])),
        S(["Make 6 cubes. Share into 2 groups: 3.", "Do it for 8, 10 and 12."], ["Draw 12 dots in 2 equal groups.", "6 in each group."],
          "“Each output is half its input: divide by 2.”", ACT, RT("÷ 2", [6, 8, 10, 12], [3, 4, 5, "?"]), {"k": "equalgroups", "groups": 2, "each": 6, "total": 12}),
        S(["Make 13 cubes. Take away 6: 7.", "Make 20 cubes. Take away 6: 14.", "Check: 7 + 6 = 13."], ["Draw a number line.", "Jump back 6 from 13 and from 20."],
          "“The output is 6 more than the input. To go back, take 6 away.”", "Try 4 + 6 = 10 first: back from 10 is 4.", RT("+ 6", [4, "?", 9, "?"], [10, 13, 15, 20], False)),
        S(["Make 4 cubes. Add 6: 10, not 16.", "Make 4 groups of 4: 16.", "Check 2 × 4 = 8 and 5 × 4 = 20."], ["Write 4 + 6 = 10 ✗.", "Draw 4 groups of 4 dots: 16 ✓."],
          "“Amal's rule fails at 4. Times 4 works for every pair.”", "A partner plays Amal; the other checks.", RT("× 4", [2, 4, 5], [8, 16, 20])),
        S(["Use QR 1 notes: 3 notes for each book.", "Count the notes for 4 books: 12.", "Then for 5 books: 15."], ["Draw 4 books with QR 3 under each.", "Count in 3s: QR 12."],
          "“Each book costs QR 3, so the cost is books × 3.”", "Act it out as a book shop.", RT("× 3", [1, 2, 4, 5], [3, 6, "?", "?"]), {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], "grade": 3}),
        S(["Put 2 counters in. Add 3: 5 counters.", "Do it for 3, 4 and 5."], ["Draw an arrow from 2 to 5: + 3.", "Do it for each pair."],
          "“Same change each time: add 3.”", ACT, RT("+ 3", [2, 3, 4, 5], [5, 6, 7, "?"])),
        S(["Make 12 with cubes. Take away 4: 8.", "Make 15. Take away 4: 11."], ["Draw a number line.", "Jump back 4 from 12 and from 15."],
          "“Do the rule to the input on top. The answer goes below it.”", ACT, RT("− 4", [9, 7, 12, 15], [5, 3, "?", "?"], False)),
        S(["Make 2 groups of 3 counters: 6.", "Make 2 groups of 4: 8. 2 groups of 7: 14."], ["Write 4 + 3 = 7 ✗.", "Write × 2 on each arrow ✓."],
          "“Add 3 fails at 4. Times 2 works for every pair.”", "Count in 2s on a number line.", RT("× 2", [3, 4, 5, 7], [6, 8, 10, "?"])),
        S(["Make 12 cubes. Take away 8: 4.", "Make 19 cubes. Take away 8: 11.", "Check: 4 + 8 = 12."], ["Draw a number line.", "Jump back 8 from 12 and from 19."],
          "“The output is 8 more than the input. To go back, take 8 away.”", "Try 2 + 8 = 10 first: back from 10 is 2.", RT("+ 8", [2, "?", 6, "?"], [10, 12, 14, 19], False)),
        S(["Use 6 counters for each box.", "Count the counters for 4 boxes: 24.", "Then for 5 boxes: 30."], ["Draw 4 boxes with 6 eggs in each.", "Count in 6s: 6, 12, 18, 24."],
          "“Each box has 6 eggs, so eggs = boxes × 6.”", "Use a real egg box.", RT("× 6", [1, 2, 4, 5], [6, 12, "?", "?"]), {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}),
    ],
    "exit": [
        S(["Make 1 cube. Add 7: 8.", "Do it for 3, 5 and 7."], ["Draw arrows In to Out: + 7."], "“Same change for every pair: add 7.”",
          "Use only after the exit ticket, to reteach.", RT("+ 7", [1, 3, 5, 7], [8, 10, 12, "?"])),
        S(["Make 1 ten rod, 2 ten rods, 3 ten rods.", "Make 4 ten rods: 40."], ["Draw 4 tens.", "Write × 10 on each arrow."],
          "“Add 9 works for 1 only. Times 10 works for every pair.”", "Use only after the exit ticket, to reteach.", RT("× 10", [1, 2, 3, 4], [10, 20, 30, "?"])),
    ],
}
for _sec, _lst in SUP.items():
    assert len(_lst) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _lst): _p["guide"] += _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["12 × 2 is 2 groups of 12.", "Double 12: 10 + 10 and 2 + 2.", "Write 24."],
        point="Times 2 is double. Double the tens and the ones.", ell="Frame: “2 groups of 12 is ___.”", tier2="Build 12 twice with base 10.",
        watch="Writing 14 (adds 2). Response: “× is groups of. 2 groups of 12.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 12, "total": 24}, {"k": "array", "rows": 2, "cols": 12, "split": 10}],
        support=S(["Make 12 with 1 ten and 2 ones. Make it again.", "Join: 2 tens and 4 ones: 24."], ["Draw 2 rows of 12 dots.", "Split at 10: 20 + 4."],
                  "“Times 2 means double.”", "Try 11 × 2 first.", {"k": "array", "rows": 2, "cols": 12, "split": 10})),
    _gd(intro="In this box we find 10 more.", steps=["Find the tens digit: 8.", "10 more: 1 more ten. 8 tens become 9 tens.", "Write 396."],
        point="10 more changes the tens digit only. The hundreds and ones stay.", ell="Frame: “10 more than 386 is ___.”", tier2="Build 386 and add 1 ten.",
        watch="Writing 387 (1 more). Response: “10 more: add 1 ten.”",
        tools=[{"k": "pvchart", "digits": 386}, {"k": "numberline", "from": 380, "to": 400, "step": 2, "jumps": [[386, 396, "+10"]]}],
        support=S(["Build 386 with base 10.", "Add 1 ten rod.", "Read: 396."], ["Draw H T O columns: 3, 8, 6.", "Add 1 to the tens: 3, 9, 6."],
                  "“10 more is 1 more ten.”", "Try 10 more than 45 first.", {"k": "pvchart", "digits": 386})),
    _gd(intro="In this box we tell the time.", steps=["The hour hand is between 3 and 4.", "The minute hand is on 6: 30 minutes.", "Write 3:30, half past 3."],
        point="The minute hand on 6 is half way around: 30 minutes, half past.", ell="Frame: “It is half past ___.”", tier2="Use a geared clock to make the time.",
        watch="Writing 6:15 or 4:30. Response: “The short hand is the hour. It has passed 3.”",
        tools=[{"k": "clock", "time": "3:30"}],
        support=S(["Make 3 o'clock on a geared clock.", "Turn the minute hand half way around: 3:30."], ["Draw a clock. Shade the half from 12 to 6.", "Write 3:30."],
                  "“Half way around the clock is 30 minutes.”", "Try 3 o'clock first.", {"k": "clock", "time": "3:30"})),
    _gd(intro="In this box we subtract.", steps=["Count up from 28 to 30: 2.", "Count up from 30 to 73: 43.", "2 + 43 = 45."],
        point="Subtract by counting up: the jumps are the difference.", ell="Frame: “73 − 28 = ___.”", tier2="Use a number line and jump.",
        watch="Writing 55 (bigger take smaller: 8 − 3). Response: “Count up from 28.”",
        tools=[{"k": "numberline", "from": 25, "to": 75, "step": 5, "jumps": [[28, 30, "+2"], [30, 73, "+43"]]}, {"k": "column", "op": "-", "a": 73, "b": 28}],
        support=S(["Build 73 with base 10.", "Exchange 1 ten for 10 ones.", "Take away 28: 45."], ["Draw a number line from 28 to 73.", "Jump + 2, then + 43."],
                  "“Count up from the smaller number. The jumps are the difference.”", "Try 73 − 23 first.",
                  {"k": "numberline", "from": 25, "to": 75, "step": 5, "jumps": [[28, 30, "+2"], [30, 73, "+43"]]})),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 2, "each": 12, "total": 24}, {"k": "array", "rows": 2, "cols": 12, "split": 10}, {"k": "countingstick", "step": 12}],
        [{"k": "pvchart", "digits": 386}, {"k": "base10", "a": 386, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 386, "split": True}],
        [{"k": "clock", "time": "3:30"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [6]}],
        [{"k": "numberline", "from": 25, "to": 75, "step": 5, "jumps": [[28, 30, "+2"], [30, 73, "+43"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 73, "parts": [28, "?"], "answer": 45}, {"k": "column", "op": "-", "a": 73, "b": 28, "mode": "steps"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 15, "jumps": [[8, 12, "?"]]}, {"k": "partwhole", "whole": 12, "parts": [8, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 4], "answer": 12}],
        [{"k": "ruletable", "rule": "+ 5", "inputs": [7], "hideRule": True}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 12, "+5"]]}, {"k": "functionmachine", "input": 7, "rules": ["+ 5"], "output": "?"}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "row": 3, "hit": [3, 4]}, {"k": "countingstick", "step": 4, "ask": [3]}],
    ],
    "ido": [
        [{"k": "ruletable", "rule": "+ 4", "inputs": [2], "hideRule": True}, {"k": "numberline", "from": 2, "to": 9, "jumps": [[2, 6, "+4"]]}, {"k": "functionmachine", "input": 2, "rules": ["+ 4"], "output": "?"}],
        [{"k": "ruletable", "rule": "× 5", "inputs": [1, 2, 3, 4], "outputs": [5, 10, 15, 20], "hideRule": True}, {"k": "multchart", "col": 5}, {"k": "numberline", "from": 1, "to": 20, "jumps": [[1, 5, "+4"], [5, 9, "+4"], [9, 13, "+4"], [13, 17, "+4"]]}],
        [{"k": "ruletable", "rule": "− 3", "inputs": [15, 20], "hideRule": True}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 12, "−3"], [20, 17, "−3"]]}, {"k": "functionmachine", "input": 20, "rules": ["− 3"], "output": "?"}],
    ],
    "wedo": [
        [{"k": "ruletable", "rule": "+ 10", "inputs": [3, 5, 7, 9], "outputs": [13, 15, 17, "?"], "hideRule": True}, {"k": "hundred", "shade": [3, 13, 5, 15, 7, 17, 9, 19]}],
        [{"k": "ruletable", "rule": "× 3", "inputs": [2, 3, 4, 6], "outputs": [6, 9, 12, "?"], "hideRule": True}, {"k": "multchart", "col": 3}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [2, 3, 4], "outputs": [4, 6, 8], "hideRule": True}, {"k": "multchart", "col": 2}, {"k": "countingstick", "step": 2}],
        [{"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4], "outputs": [4, 8, "?", "?"], "hideRule": True}, {"k": "equalgroups", "groups": 4, "each": 4, "item": "chairs"}, {"k": "multchart", "col": 4}],
    ],
    "youdo": [
        [{"k": "ruletable", "rule": "+ 2", "inputs": [1, 3], "hideRule": True}, {"k": "numberline", "from": 1, "to": 6, "jumps": [[1, 3, "+2"], [3, 5, "+2"]]}, {"k": "functionmachine", "input": 3, "rules": ["+ 2"], "output": "?"}],
        [{"k": "ruletable", "rule": "+ 5", "inputs": [6, 8], "hideRule": True}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[6, 11, "+5"], [8, 13, "+5"]]}, {"k": "functionmachine", "input": 8, "rules": ["+ 5"], "output": "?"}],
        [{"k": "ruletable", "rule": "− 2", "inputs": [10, 7], "hideRule": True}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 8, "−2"], [7, 5, "−2"]]}, {"k": "functionmachine", "input": 7, "rules": ["− 2"], "output": "?"}],
        [{"k": "ruletable", "rule": "× 5", "inputs": [2, 3, 4, 5], "outputs": [10, 15, 20, "?"], "hideRule": True}, {"k": "multchart", "col": 5}, {"k": "countingstick", "step": 5}],
        [{"k": "ruletable", "rule": "÷ 2", "inputs": [6, 8, 10, 12], "outputs": [3, 4, 5, "?"], "hideRule": True}, {"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "multchart", "col": 6, "hit": [2, 6]}],
        [{"k": "ruletable", "rule": "+ 6", "inputs": [7, 14], "hideRule": True}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 13, "+6"], [14, 20, "+6"]]}, {"k": "functionmachine", "input": 14, "rules": ["+ 6"], "output": "?"}],
        [{"k": "ruletable", "rule": "× 4", "inputs": [2, 4, 5], "outputs": [8, 16, 20], "hideRule": True}, {"k": "multchart", "col": 4}, {"k": "countingstick", "step": 4}],
        [{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 4, 5], "outputs": [3, 6, "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 3"], "output": "?"}, {"k": "multchart", "col": 3}],
        [{"k": "ruletable", "rule": "+ 3", "inputs": [2, 5], "hideRule": True}, {"k": "numberline", "from": 2, "to": 8, "jumps": [[2, 5, "+3"], [5, 8, "+3"]]}, {"k": "functionmachine", "input": 5, "rules": ["+ 3"], "output": "?"}],
        [{"k": "ruletable", "rule": "− 4", "inputs": [12, 15], "hideRule": True}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 8, "−4"], [15, 11, "−4"]]}, {"k": "functionmachine", "input": 15, "rules": ["− 4"], "output": "?"}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [3, 4, 5, 7], "outputs": [6, 8, 10, "?"], "hideRule": True}, {"k": "multchart", "col": 2}, {"k": "countingstick", "step": 2}],
        [{"k": "ruletable", "rule": "+ 8", "inputs": [4, 11], "hideRule": True}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[4, 12, "+8"], [11, 19, "+8"]]}, {"k": "functionmachine", "input": 11, "rules": ["+ 8"], "output": "?"}],
        [{"k": "ruletable", "rule": "× 6", "inputs": [1, 2, 4, 5], "outputs": [6, 12, "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 6"], "output": "?"}, {"k": "multchart", "col": 6}],
    ],
    "exit": [
        [{"k": "ruletable", "rule": "+ 7", "inputs": [1, 3, 5, 7], "outputs": [8, 10, 12, "?"], "hideRule": True}, {"k": "functionmachine", "input": 7, "rules": ["+ 7"], "output": "?"}, {"k": "numberline", "from": 1, "to": 14, "jumps": [[1, 8, "+7"]]}],
        [{"k": "ruletable", "rule": "× 10", "inputs": [1, 2, 3, 4], "outputs": [10, 20, 30, "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 10"], "output": "?"}, {"k": "multchart", "col": 10}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 2, "cols": 12, "split": 10}, {"k": "array", "rows": 2, "cols": 12, "split": 10}),
        ({"k": "base10", "a": 386, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 386}),
        ({"k": "clock", "time": "3:30"}, {"k": "clock", "time": "3:30"}),
        ({"k": "numberline", "from": 25, "to": 75, "step": 5, "jumps": [[28, 30, "+2"], [30, 73, "+43"]]}, {"k": "numberline", "from": 25, "to": 75, "step": 5, "jumps": [[28, 30, "+2"], [30, 73, "+43"]]}),
    ],
    "prereq": [
        ({"k": "partwhole", "whole": 12, "parts": [8, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 4], "answer": 12}),
        ({"k": "tenframe", "count": 7, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 12, "+5"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 3}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "ruletable", "rule": "+ 4", "inputs": [2, 3, 4, 5], "outputs": [6, 7, 8, 9], "hideRule": True}, {"k": "numberline", "from": 2, "to": 9, "jumps": [[2, 6, "+4"]]}),
        ({"k": "ruletable", "rule": "× 5", "inputs": [1, 2, 3, 4], "outputs": [5, 10, 15, 20], "hideRule": True}, {"k": "multchart", "col": 5}),
        ({"k": "ruletable", "rule": "− 3", "inputs": [10, 8, 15, 20], "outputs": [7, 5, "?", "?"], "hideRule": False}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 12, "−3"], [20, 17, "−3"]]}),
    ],
    "wedo": [
        ({"k": "ruletable", "rule": "+ 10", "inputs": [3, 5, 7, 9], "outputs": [13, 15, 17, "?"], "hideRule": True}, {"k": "hundred", "shade": [3, 13, 5, 15, 7, 17, 9, 19]}),
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "ruletable", "rule": "× 3", "inputs": [2, 3, 4, 6], "outputs": [6, 9, 12, "?"], "hideRule": True}),
        ({"k": "ruletable", "rule": "× 2", "inputs": [2, 3, 4], "outputs": [4, 6, 8], "hideRule": True}, {"k": "multchart", "col": 2}),
        ({"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4], "outputs": [4, 8, "?", "?"], "hideRule": True}, {"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4], "outputs": [4, 8, "?", "?"], "hideRule": True}),
    ],
    "youdo": [
        ({"k": "ruletable", "rule": "+ 2", "inputs": [1, 2, 3, 4], "outputs": [3, 4, 5, "?"], "hideRule": True}, {"k": "numberline", "from": 1, "to": 6, "jumps": [[1, 3, "+2"], [3, 5, "+2"]]}),
        ({"k": "ruletable", "rule": "+ 5", "inputs": [2, 4, 6, 8], "outputs": [7, 9, "?", "?"], "hideRule": False}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[6, 11, "+5"], [8, 13, "+5"]]}),
        ({"k": "ruletable", "rule": "− 2", "inputs": [10, 9, 8, 7], "outputs": [8, 7, 6, "?"], "hideRule": True}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 8, "−2"], [7, 5, "−2"]]}),
        ({"k": "ruletable", "rule": "× 5", "inputs": [2, 3, 4, 5], "outputs": [10, 15, 20, "?"], "hideRule": True}, {"k": "multchart", "col": 5}),
        ({"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "equalgroups", "groups": 2, "each": 6, "total": 12}),
        ({"k": "ruletable", "rule": "+ 6", "inputs": [4, "?", 9, "?"], "outputs": [10, 13, 15, 20], "hideRule": False}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 13, "+6"], [14, 20, "+6"]]}),
        ({"k": "ruletable", "rule": "× 4", "inputs": [2, 4, 5], "outputs": [8, 16, 20], "hideRule": True}, {"k": "multchart", "col": 4}),
        ({"k": "coins", "bills": [1, 1, 1], "grade": 3}, {"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 4, 5], "outputs": [3, 6, "?", "?"], "hideRule": True}),
        ({"k": "ruletable", "rule": "+ 3", "inputs": [2, 3, 4, 5], "outputs": [5, 6, 7, "?"], "hideRule": True}, {"k": "numberline", "from": 2, "to": 8, "jumps": [[2, 5, "+3"], [5, 8, "+3"]]}),
        ({"k": "ruletable", "rule": "− 4", "inputs": [9, 7, 12, 15], "outputs": [5, 3, "?", "?"], "hideRule": False}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 8, "−4"], [15, 11, "−4"]]}),
        ({"k": "ruletable", "rule": "× 2", "inputs": [3, 4, 5, 7], "outputs": [6, 8, 10, "?"], "hideRule": True}, {"k": "multchart", "col": 2}),
        ({"k": "ruletable", "rule": "+ 8", "inputs": [2, "?", 6, "?"], "outputs": [10, 12, 14, 19], "hideRule": False}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[4, 12, "+8"], [11, 19, "+8"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": 24}, {"k": "ruletable", "rule": "× 6", "inputs": [1, 2, 4, 5], "outputs": [6, 12, "?", "?"], "hideRule": True}),
    ],
    "exit": [
        ({"k": "ruletable", "rule": "+ 7", "inputs": [1, 3, 5, 7], "outputs": [8, 10, 12, "?"], "hideRule": True}, {"k": "functionmachine", "input": 7, "rules": ["+ 7"], "output": "?"}),
        ({"k": "ruletable", "rule": "× 10", "inputs": [1, 2, 3, 4], "outputs": [10, 20, 30, "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 10"], "output": "?"}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
