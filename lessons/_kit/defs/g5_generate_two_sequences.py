"""G5 · Generate two sequences using two different rules (custom CCSS lesson #56, 5.OA.B.3).
No White Rose step exists. Sources: CCSS 5.OA.B.3 and its example ("Add 3" and "Add 6" from 0: the second
sequence is twice the first), the Essential Element M.EE.5.OA.3 (identify and extend numerical patterns) for the
SPED access notes, and the MW4K sheets the site lists (Patterns 01 Multiplying or Dividing to Complete Numerical
Patterns; In and Out Boxes), reworded and redrawn. Pictures: two-row sequence tables, pattern A in blue and
pattern B in red, with the rule in the row label, "+ n" jump arcs, and an orange "× n" arrow linking corresponding
terms. Money is in Qatari riyals (QR)."""
from lessons import BOX, SBOX, choices, _gd
from defs._g5_coordinates import seq_table, big, grid
from defs._cc_b1 import w4
from defs._yb14 import intros, curly

W4, WARM = w4([
    dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Write the coordinates of B.<div class="vis">{grid(5, 5, cell=40, pts=[(4, 2, "B")])}</div><p class="big">( {SBOX} , {SBOX} )</p>', a="(4, 2)",
         slide="Write the coordinates of point B.", strand="Coordinates", when="last week"),
    dict(q='<p class="big">⅖ of 35 =</p>', a="14", slide="⅖ of 35 = ___", strand="Fractions", when="last month", calc=True),
    dict(q='<p class="big">4,750 + 3,080 =</p>', a="7,830", slide="4,750 + 3,080 = ___", strand="Add", when="last term", calc=True),
])


def T(rows, link=None, mm=30, **k):
    """a sequence table with a minimum size on the sheet."""
    return big(seq_table(rows, link=link, **k), mm)


TIMES = lambda a=None, b=None: f'<p class="frame">Each B term is {SBOX} times the A term.</p>'

L = dict(
    id="G5_Generate_two_sequences", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "multchart", "counters"],
    grade="Grade 5",
    title="Generate two sequences using two different rules",
    ican="I can make two number patterns from two rules and compare the terms in the same place.",
    ccss="5.OA.B.3",
    wrm="Custom CCSS lesson · #56",
    warm_domains=["Number", "Add", "Fractions", "Coordinates"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Continue the pattern.<p class="big">4, 8, 12, {SBOX}</p>', a="16", slide="Continue the pattern: 4, 8, 12, ___"),
        dict(q=f'What is the rule?<p class="big">5, 10, 15, 20</p><p class="big">Add {SBOX}</p>', a="Add 5", slide="5, 10, 15, 20. What is the rule?"),
        dict(q=f'Complete.<p class="big">4 × {SBOX} = 12</p>', a="3", slide="4 × ___ = 12"),
    ],
    intro=dict(
        vocab=[("rule", "what we do each time, like add 3"), ("term", "one number in a pattern"),
               ("corresponding", "in the same place (the same column) in both patterns")],
        svg=seq_table([("Add 1", [0, 1, 2, 3, 4]), ("Add 2", [0, 2, 4, 6, 8])], link="× 2"),
        rule="Start at the first number. Use the rule again and again. Then compare the terms in the same column.",
        stem="Each B term is ___ times the A term.",
    ),
    ido=[
        dict(prompt="Start at 0. The rule is Add 3. Write the next terms.",
             svg=T([("Add 3", [0, 3, 6, None, None])]), work="", a="0, 3, 6, 9, 12",
             notes="SAY: 'The rule is add 3. We start at 0.' Point to each jump arc: '0 add 3 is 3, add 3 is 6.' Write 9, then 12. SAY: 'Each number is a term. This is term 1, term 2…'"),
        dict(prompt="Two rules. Both start at 0. Fill in both patterns.",
             svg=T([("Add 3", [0, None, None, None, None]), ("Add 6", [0, None, None, None, None])]), work="",
             a="Add 3: 0, 3, 6, 9, 12 · Add 6: 0, 6, 12, 18, 24",
             notes="DO: Fill the blue row first, jump by jump: 3, 6, 9, 12. Then the red row: 6, 12, 18, 24. SAY: 'Two rules make two patterns. Pattern A is blue, pattern B is red.'"),
        dict(prompt="Compare the terms in the same column. What do you notice?",
             svg=T([("Add 3", [0, 3, 6, 9, 12]), ("Add 6", [0, 6, 12, 18, 24])], link=""), work=TIMES("Add 3", "Add 6"),
             a="Each Add 6 term is 2 times the Add 3 term (3 → 6, 6 → 12, 9 → 18). Add 6 is two jumps of 3.",
             notes="Point down each column: '3 and 6. 6 and 12. 9 and 18.' ASK: 'How do we get from the blue term to the red term?' (× 2). Write × 2 on the arrow. SAY: 'These are corresponding terms: same place, same column. Each red term is 2 times the blue term, because add 6 is two jumps of 3.'"),
    ],
    wedo=[
        dict(prompt="Both start at 0. Fill in both patterns. Compare the columns.",
             svg=T([("Add 2", [0, None, None, None, None]), ("Add 4", [0, None, None, None, None])], link=""), work=TIMES("Add 2", "Add 4"),
             a="0, 2, 4, 6, 8 · 0, 4, 8, 12, 16 · 2 times",
             notes="Partner A fills the blue row, partner B fills the red row. Then compare one column at a time: '4 is 2 times 2. 8 is 2 times 4.' Stem: 'Each term in pattern B is 2 times the term in pattern A.'"),
        dict(prompt="Both start at 0. Fill in both patterns. Compare the columns.",
             svg=T([("Add 1", [0, None, None, None, None]), ("Add 5", [0, None, None, None, None])], link=""), work=TIMES("Add 1", "Add 5"),
             a="0, 1, 2, 3, 4 · 0, 5, 10, 15, 20 · 5 times",
             notes="ASK: 'Add 5 is how many jumps of 1?' (5). Predict first, then check each column: 5 is 5 × 1, 10 is 5 × 2."),
        dict(prompt="This time pattern A is bigger. Compare the columns.",
             svg=T([("Add 4", [0, 4, 8, 12, 16]), ("Add 2", [0, 2, 4, 6, 8])]),
             work=f'<p class="frame">Each A term is {SBOX} times the B term.</p><p class="frame">Circle: each B term is <b>double</b> / <b>half</b> the A term.</p>',
             a="2 times. Each Add 2 term is half the Add 4 term.",
             notes="SAY: 'Careful: now the top row is bigger.' ASK: 'Is 2 bigger or smaller than 4?' Students see each Add 2 term is half. Both statements are true: 8 is 2 times 4, and 4 is half of 8."),
        dict(prompt="Sam saves QR 2 each week. Kim saves QR 6 each week. Both start with QR 0.",
             svg=T([("Sam: add QR 2", [0, None, None, None, None]), ("Kim: add QR 6", [0, None, None, None, None])], head="Week", first=0, hw=170),
             work=f'<p class="frame">Kim always has {SBOX} times as much as Sam.</p>',
             a="Sam: QR 0, 2, 4, 6, 8 · Kim: QR 0, 6, 12, 18, 24 · 3 times",
             notes="Week 0 is the start: both have QR 0. Partners fill week by week. ASK: 'In week 4, Sam has QR 8 and Kim has QR 24. How many times as much?' (3). SAY: 'Add 6 is three jumps of 2, so Kim has 3 times as much every week.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Start at 0. The rule is Add 5. Write the next terms.",
             svg=T([("Add 5", [0, 5, 10, None, None])]), work="", a="15, 20"),
        dict(stars=1, prompt="Both start at 0. Fill in both patterns.",
             svg=T([("Add 4", [0, None, None, None, None]), ("Add 12", [0, None, None, None, None])], link=""), work=TIMES("Add 4", "Add 12"),
             a="0, 4, 8, 12, 16 · 0, 12, 24, 36, 48 · 3 times"),
        dict(stars=1, prompt="Compare the columns.",
             svg=T([("Add 5", [0, 5, 10, 15, 20]), ("Add 10", [0, 10, 20, 30, 40])], link=""), work=TIMES("Add 5", "Add 10"),
             a="2 times"),
        dict(stars=2, prompt="Find each rule. Then compare the columns.",
             svg=T([(None, [0, 6, 12, 18, 24]), (None, [0, 12, 24, 36, 48])], link=""), work="",
             a="Pattern A: Add 6. Pattern B: Add 12. Each B term is 2 times the A term."),
        dict(stars=2, prompt="Tiny says each Add 9 term is 3 more than the Add 3 term. Is Tiny correct?",
             svg=T([("Add 3", [0, 3, 6, 9, 12]), ("Add 9", [0, 9, 18, 27, 36])]),
             work=f'{choices(["Yes", "No"])}<p class="frame">Each B term is {SBOX} times the A term.</p>',
             a="No. 9 is 3 times 3, 18 is 3 times 6. Each Add 9 term is 3 times the Add 3 term."),
        dict(stars=2, prompt="Each car has 4 wheels. Fill in the table.",
             svg=T([("Cars: add 1", [0, 1, 2, None, None]), ("Wheels: add 4", [0, 4, None, None, None])], link="", hw=150),
             work=f'<p class="frame">Wheels = {SBOX} × cars</p>', a="Cars: 0, 1, 2, 3, 4 · Wheels: 0, 4, 8, 12, 16 · 4 times"),
        dict(stars=3, prompt="Pattern A: start at 0, add 7. Pattern B: start at 0, add 14. A term in pattern A is 35. What is the corresponding term in pattern B?",
             svg=T([("Add 7", [0, 7, 14, "…", 35]), ("Add 14", [0, 14, 28, "…", None])], term_head=False, jumps=False), work=f'<p class="frame">B term: {SBOX} × 35 = {SBOX}</p>',
             a="70, because each B term is 2 times the A term: 2 × 35 = 70."),
        dict(stars=3, prompt="Pattern A is Add 2 from 0. Write a rule for pattern B so each B term is 4 times the A term.",
             svg=T([("Add 2", [0, 2, 4, 6, 8]), (None, [0, None, None, None, None])], link="× 4"), work="",
             a="Add 8: 0, 8, 16, 24, 32"),
    ],
    exit=[
        dict(wide=True, prompt="Add 4 and Add 8. Both start at 0. Write the first 4 terms of each.",
             svg=T([("Add 4", [0, None, None, None]), ("Add 8", [0, None, None, None])], mm=26), work="", a="0, 4, 8, 12 · 0, 8, 16, 24"),
        dict(wide=True, prompt="Each Add 8 term is ___ times the Add 4 term.", work=f'<p class="frame">{SBOX} times</p>', a="2 times"),
    ],
)

# ---------- Custom guide (Guide D format) ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.OA.B.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Two rules make two patterns; compare the terms in the same column (corresponding terms) and say the relationship: “Each term in pattern B is ___ times the term in pattern A.”</p>
<div class="dnm"><b>Do not miss:</b> compare DOWN the columns, not along the row. Add 6 from 0 gives terms 2 times the Add 3 terms because one jump of 6 is two jumps of 3.</div>
<h4>Key model</h4><p>A two-row table: pattern A blue on top, pattern B red below, rule in the row label, “+ n” jump arcs, and an orange “× n” arrow down a column.</p>
<h4>Avoid</h4><p>Starting at a number other than 0 for the main work (the × relationship only holds cleanly from 0). Ordered pairs and graphs are the next lesson.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Spaced review: multiplication facts, coordinates (last week), fractions of an amount (last month), adding 4-digit numbers (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Continue a pattern: 4, 8, 12, 16.</li><li>Name the rule: 5, 10, 15, 20 is add 5.</li><li>Missing factor: 4 × 3 = 12.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot extend a counting pattern (EE M.EE.5.OA.3), stay here: count by 2s and 10s on the hundred square and say the rule aloud before making two patterns.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>rule</b> = what we do each time</li><li><b>term</b> = one number in a pattern</li><li><b>corresponding</b> = in the same place in both patterns</li></ul>
<h4>Teacher words</h4><ul><li>“What is the rule? Do it again and again.”</li><li>“Look down the column. What do you do to the blue term to get the red term?”</li><li>“Is it the same for every column? Check another one.”</li></ul>
<h4>Routine</h4><p>Read the rule, start at 0, jump to fill the row, then compare down each column and say the stem. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One rule, one pattern: add 3 from 0.</li><li>Two rules from 0: add 3 and add 6.</li><li>Compare down the columns: × 2.</li><li>Explain why: one jump of 6 is two jumps of 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Comparing along the row:</b> “Look down the column: 3 with 6, 6 with 12. Not 3 with 6 along the top row.”</li><li><b>“It is add 3” for the relationship:</b> check 9 and 18: 9 + 3 is not 18.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A fills pattern A, partner B fills pattern B; together they compare columns. Stem: “Each term in pattern B is ___ times the term in pattern A.”</p>
<h4>Watch for</h4><ul><li><b>Pattern A bigger (add 4 and add 2):</b> say both: “2 times” and “half”.</li><li><b>Money:</b> week 0 is the start with QR 0.</li></ul>
<h4>If stuck</h4><p>Use the times chart: find the blue term and the red term in one row of the chart.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number line and times chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: fill a pattern from a rule, and compare one column. Reduce or skip the ★★★ problems (no full table; make a rule) until filling and comparing are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Add 4 and add 8 from 0: 0, 4, 8, 12 and 0, 8, 16, 24. Shows: generates two patterns.</li><li>Each Add 8 term is 2 times the Add 4 term. Shows: compares corresponding terms.</li></ul>
<h4>Show call</h4><p>Add 5 and Add 15 from 0. Tiny's claim: “Each Add 15 term is 10 more than the Add 5 term.” “Check the column 10 and 30. Is it 10 more?” (No: 30 is 3 times 10.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The rule is add ___.” · “Each term in pattern B is ___ times the term in pattern A.”</p><h4>Support</h4><p>Number line and times chart on the tables. Pattern A is always blue, pattern B always red.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together: “How do you know?”"],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key word in each box: times, coordinates, of, add.",
    tier2="Read every box aloud. Allow the times chart; for ⅖ of 35, draw 5 equal groups of 7, then take 2 of them.")
for p, g in zip(L["prereq"], [
    _gd(point="Continue a pattern by finding the jump.", say="“What do we add each time?”", ell="Say the numbers aloud together and clap on each jump.",
        tier2="Jump along the number line tool in 4s.", watch="Writing 13 (adding 1). Response: “How far is 8 to 12? Do that again.”"),
    _gd(point="Name the rule of a pattern.", say="“What is the rule? Add how many?”", ell="Frame: “The rule is add ___.”",
        tier2="Circle 5 and 10 and count the gap on a number line.", watch="Writing 25 (the next term) instead of the rule. Response: “The rule is what we do, not the next number.”",
        stuck="Gate (EE M.EE.5.OA.3): if students cannot extend a counting pattern, practice counting by 2s and 10s on the hundred square first."),
    _gd(point="Missing factor: how many times 4 is 12?", say="“4 times what is 12?”", ell="Read it as “4 times something is 12”.",
        tier2="Make 3 groups of 4 counters.", watch="Writing 8 (12 − 4). Response: “It says times, not take away. Count in 4s to 12.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: rule, term and corresponding.", point="A rule makes a pattern. Two rules make two patterns. Compare the terms in the same column.",
                       ell="Pre-teach 3 words only: rule, term, corresponding. Point to a row for “pattern”, a box for “term”, a column for “corresponding”.",
                       student="“Each term in pattern B is ___ times the term in pattern A.” Rehearse: choral, partner, on your own.",
                       tier2="EE access (M.EE.5.OA.3): identify and extend one pattern first. Build add 3 and add 6 with cube towers side by side: each red tower is two blue towers.")
for p, g in zip(L["ido"], [
    _gd(point="Use the rule again and again, starting at 0.", say="“0, add 3 is 3. Add 3 is 6. Add 3 is…”", student="“The rule is add 3.”",
        ell="Point to each jump arc and say “add 3” each time; students echo.", tier2="Jump in 3s on the number line tool.",
        watch="Adding 3 to the term number (term 4 is 7). Response: “Add to the last term, not to the term number.”",
        steps="1. Read the rule. 2. Start at 0. 3. Add 3 to the last term. 4. Write it. 5. Repeat."),
    _gd(point="Two rules make two patterns from the same start.", say="“Blue row first, then red row. Both start at 0.”", student="“Pattern A is add 3. Pattern B is add 6.”",
        ell="Label the rows with gestures: blue = A, red = B.", tier2="Cover the red row while filling the blue row.",
        watch="Using add 3 on the red row. Response: “Read the red rule: add 6.”"),
    _gd(point="Compare corresponding terms: each Add 6 term is 2 times the Add 3 term.", say="“Look down the column. 3 and 6. 6 and 12. What do we do?”", student="“Each term in pattern B is 2 times the term in pattern A.”",
        ell="Run a finger down each column while saying “same place”. Teach “corresponding” = same place.", tier2="Cube towers: a 6-tower is two 3-towers.",
        watch="Saying “add 3” (true only for the first column). Response: “Check 9 and 18. Is it add 3? Find one rule for every column.”",
        steps="1. Pick a column. 2. Blue term to red term: what do I do? 3. Check two more columns. 4. Say the stem."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add 2 and add 4 from 0: × 2.", say="“Fill your row, then compare columns with your partner.”", student="“Each Add 4 term is 2 times the Add 2 term.”",
        ell="Partner A says the blue term, partner B the red term, then both say the stem.", tier2="Fill with a number line in 2s and in 4s.",
        watch="Comparing 2 and 4 in the same row. Response: “Same column only: 2 and 4 are in column 2.”"),
    _gd(point="Add 1 and add 5 from 0: × 5.", say="“Add 5 is how many jumps of 1? Predict, then check.”", student="“Each Add 5 term is 5 times the Add 1 term.”",
        ell="Predict with a forced choice: “5 times or 5 more?”", tier2="Use the times chart: the 5 row.",
        watch="Saying “5 more”. Response: “Check 3 and 15: is 15 five more than 3?”"),
    _gd(point="When pattern A is bigger: A is 2 times B, and B is half of A.", say="“Which row is bigger now?”", student="“Each Add 2 term is half the Add 4 term.”",
        ell="Teach “double” and “half” with a paper strip folded in two.", tier2="Cover all but one column (8 and 4) and ask “double or half?”",
        watch="Saying “Add 2 is 2 times Add 4”. Response: “Is 4 bigger than 8? The smaller one is half.”"),
    _gd(point="A money context: weeks and riyals. Kim has 3 times as much as Sam, because one jump of QR 6 is three jumps of QR 2.", say="“Week 0 is the start. How much do they have?”", student="“Kim always has 3 times as much as Sam.”",
        ell="Teach “saves” (keeps money) and “each week”. Read QR 2 as “2 riyals”.", tier2="Use play QR notes for the first two weeks: Sam puts down one QR 2 note, Kim three.",
        watch="Starting week 0 at QR 2 or QR 6. Response: “At the start they have QR 0. The first save is week 1.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Extend one pattern: add 5 from 0.", steps="1. Read the rule. 2. Add 5 to the last term. 3. Write it. 4. Repeat.",
        tell="“Add to the last number in the row. Check: does each jump say + 5?”", ell="Count aloud in 5s.",
        tier2="Hundred square or number line in 5s.", watch="Writing 11 (adding 1). Response: “The rule is add 5. 10 add 5 is 15.”"),
    _gd(point="Fill two patterns and compare: × 3.", steps="1. Fill the blue row: add 4. 2. Fill the red row: add 12. 3. Look down a column. 4. Write the times number.",
        tell="“Use the rule in each row's label. Compare down the columns, not along the row.”", ell="Say the stem before writing: “Each Add 12 term is ___ times…”",
        tier2="Cover the red row until the blue row is done. Count in 12s on the times chart.", watch="Writing 8 (12 − 4). Response: “Is 24 eight more than 8? Try times.”"),
    _gd(point="Compare a full table: Add 10 is 2 times Add 5.", steps="1. Pick a column. 2. Blue to red: times what? 3. Check another column. 4. Write it.",
        tell="“Look at 15 and 30. What times 15 is 30?”", ell="Frame: “___ is 2 times ___.”",
        tier2="Use the times chart to find 5 → 10 and 10 → 20.", watch="Writing 5 (10 − 5). Response: “Check 20 and 40: is 40 five more than 20?”"),
    _gd(point="Find each rule from the jumps, then compare.", steps="1. Find the jump in the blue row: the rule. 2. Find the jump in the red row. 3. Compare a column.",
        tell="“The rule is the jump between terms. Find it in each row.”", ell="Frame: “The rule is add ___.”",
        tier2="Draw the jump arcs yourself between the boxes.", watch="Writing the next term as the rule. Response: “The rule is the jump, not the next number.”"),
    _gd(point="Corresponding terms are 3 times, not 3 more.", steps="1. Check Tiny's claim on one column. 2. Check another column. 3. Decide. 4. Write the real relationship.",
        tell="“Test Tiny on more than one column. 6 and 18: is that 3 more?”", student="“Tiny is wrong. 18 is 3 times 6, not 3 more.”",
        ell="Frame: “Tiny is ___ because ___.”", tier2="Forced choice on the 6 and 18 column: “3 more or 3 times?”",
        watch="Agreeing because 0 to 9 looks like adding. Response: “Check 6 and 18. 6 + 3 is 9, not 18.”", reveals="Additive versus multiplicative thinking about corresponding terms."),
    _gd(point="A real pattern: wheels are 4 times the cars.", steps="1. Fill the cars row: add 1. 2. Fill the wheels row: add 4. 3. Compare a column. 4. Write wheels = 4 × cars.",
        tell="“One car has 4 wheels. Two cars have…?”", ell="Teach “wheel” and “car” with a quick sketch.",
        tier2="Draw 1, 2, 3 cars with 4 dots each.", watch="Wheels row adding 1. Response: “Each new car brings 4 wheels: add 4.”"),
    _gd(point="Use the relationship to jump ahead: B = 2 × A, so 35 gives 70.", steps="1. Compare columns you know: 7 and 14. 2. Find the times number: 2. 3. Use it: 2 × 35.",
        tell="“You do not need every term. Find the times number, then use it.”", ell="Frame: “The B term is ___ because ___ × 35 = ___.”",
        tier2="Count in 7s to 35 and in 14s the same number of jumps.", watch="Writing 49 (35 + 14). Response: “The rule says add 14 each jump, but compare the column: × 2.”",
        reveals="Uses the relationship, not only the rule. Skip if overloaded."),
    _gd(point="Make a rule: 4 times add 2 is add 8.", steps="1. B must be 4 times A. 2. Term 2: 4 × 2 = 8. 3. The jump is 8: rule add 8. 4. Fill the row.",
        tell="“Use the × 4 arrow. What is 4 times the first jump?”", ell="Frame: “The rule for B is add ___.”",
        tier2="Fill the red row first with 4 × each blue term, then find the jump.", watch="Writing add 6 (2 + 4). Response: “Check: is 6 four times 2?”",
        reveals="Reverses the relationship to make a rule. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Generate two patterns from two rules.", ell="Point to the rule in each row label before starting.", tier2="Allow a number line.",
        watch="Using one rule for both rows. Response: “Read each row's rule.”", reveals="Generates two patterns from given rules."),
    _gd(point="Compare corresponding terms: × 2.", ell="Frame: “Each Add 8 term is ___ times the Add 4 term.”", tier2="Allow the times chart.",
        watch="Writing 4 (8 − 4). Response: “Check 12 and 24: is it 4 more?”", reveals="Identifies the relationship. Students who answer “4 more” need the column check again tomorrow."),
]): p["guide"] = g

curly(L)
intros(L, "prereq", ["In this problem we continue a pattern.", "In this problem we find the rule of a pattern.", "In this problem we find a missing factor."])
intros(L, "ido", ["In this problem we use one rule to make a pattern.", "In this problem we use two rules to make two patterns.",
                  "In this problem we compare the terms in each column."])
intros(L, "wedo", ["In this problem we make Add 2 and Add 4 patterns and compare them.", "In this problem we make Add 1 and Add 5 patterns and compare them.",
                   "In this problem pattern A is the bigger one.", "In this problem we compare how much Sam and Kim save."])
intros(L, "youdo", ["In this problem we write the next terms for Add 5.", "In this problem we fill Add 4 and Add 12 and compare them.",
                    "In this problem we compare Add 5 and Add 10.", "In this problem we find each rule from the terms.",
                    "In this problem we check Tiny's idea about Add 3 and Add 9.", "In this problem we count the wheels on cars.",
                    "In this problem we find a term far along the pattern.", "In this problem we write our own rule for pattern B."])
intros(L, "exit", ["In this problem we write the first 4 terms of two patterns.", "In this problem we compare the two patterns."])
L["student_intro"] = "In this lesson we will make two patterns from two rules. We will compare the terms in the same column."
