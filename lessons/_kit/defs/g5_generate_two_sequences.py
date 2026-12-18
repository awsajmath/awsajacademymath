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
    dict(q=f'Round 5,349 to the nearest hundred.<p class="big">{BOX}</p>', a="5,300",
         slide="Round 5,349 to the nearest hundred.", strand="Place value", when="last week"),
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
        dict(q=f'Write the rule.<p class="big">5, 10, 15, 20</p><p class="big">Add {SBOX}</p>', a="Add 5", slide="5, 10, 15, 20. What is the rule?"),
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
             a="Add 3: 0, 3, 6, 9, 12; Add 6: 0, 6, 12, 18, 24",
             notes="DO: Fill the blue row first, jump by jump: 3, 6, 9, 12. Then the red row: 6, 12, 18, 24. SAY: 'Two rules make two patterns. Pattern A is blue, pattern B is red.'"),
        dict(prompt="Compare the terms in the same column. Complete the sentence.",
             svg=T([("Add 3", [0, 3, 6, 9, 12]), ("Add 6", [0, 6, 12, 18, 24])], link=""), work=TIMES("Add 3", "Add 6"),
             a="Each Add 6 term is 2 times the Add 3 term (3 → 6, 6 → 12, 9 → 18). Add 6 is two jumps of 3.",
             notes="Point down each column: '3 and 6. 6 and 12. 9 and 18.' ASK: 'How do we get from the blue term to the red term?' (× 2). Write × 2 on the arrow. SAY: 'These are corresponding terms: same place, same column. Each red term is 2 times the blue term, because add 6 is two jumps of 3.'"),
    ],
    wedo=[
        dict(prompt="Both start at 0. Fill in both patterns. Compare the columns.",
             svg=T([("Add 2", [0, None, None, None, None]), ("Add 4", [0, None, None, None, None])], link=""), work=TIMES("Add 2", "Add 4"),
             a="0, 2, 4, 6, 8; 0, 4, 8, 12, 16; 2 times",
             notes="Partner A fills the blue row, partner B fills the red row. Then compare one column at a time: '4 is 2 times 2. 8 is 2 times 4.' Stem: 'Each term in pattern B is 2 times the term in pattern A.'"),
        dict(prompt="Both start at 0. Fill in both patterns. Compare the columns.",
             svg=T([("Add 1", [0, None, None, None, None]), ("Add 5", [0, None, None, None, None])], link=""), work=TIMES("Add 1", "Add 5"),
             a="0, 1, 2, 3, 4; 0, 5, 10, 15, 20; 5 times",
             notes="ASK: 'Add 5 is how many jumps of 1?' (5). Predict first, then check each column: 5 is 5 × 1, 10 is 5 × 2."),
        dict(prompt="This time pattern A is bigger. Compare the columns.",
             svg=T([("Add 4", [0, 4, 8, 12, 16]), ("Add 2", [0, 2, 4, 6, 8])]),
             work=f'<p class="frame">Each A term is {SBOX} times the B term.</p><p class="frame">Circle: each B term is <b>double</b> / <b>half</b> the A term.</p>',
             a="2 times. Each Add 2 term is half the Add 4 term.",
             notes="SAY: 'Careful: now the top row is bigger.' ASK: 'Is 2 bigger or smaller than 4?' Students see each Add 2 term is half. Both statements are true: 8 is 2 times 4, and 4 is half of 8."),
        dict(prompt="Saad saves QR 2 each week. Khadija saves QR 6 each week. Both start with QR 0. Fill in the table.",
             svg=T([("Saad: add QR 2", [0, None, None, None, None]), ("Khadija: add QR 6", [0, None, None, None, None])], head="Week", first=0, hw=170),
             work=f'<p class="frame">Khadija always has {SBOX} times as much as Saad.</p>',
             a="Saad: QR 0, 2, 4, 6, 8; Khadija: QR 0, 6, 12, 18, 24; 3 times",
             notes="Week 0 is the start: both have QR 0. Partners fill week by week. ASK: 'In week 4, Saad has QR 8 and Khadija has QR 24. How many times as much?' (3). SAY: 'Add 6 is three jumps of 2, so Khadija has 3 times as much every week.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Start at 0. The rule is Add 5. Write the next terms.",
             svg=T([("Add 5", [0, 5, 10, None, None])]), work="", a="15, 20"),
        dict(stars=1, prompt="Both start at 0. Fill in both patterns.",
             svg=T([("Add 4", [0, None, None, None, None]), ("Add 12", [0, None, None, None, None])], link=""), work=TIMES("Add 4", "Add 12"),
             a="0, 4, 8, 12, 16; 0, 12, 24, 36, 48; 3 times"),
        dict(stars=1, prompt="Compare the columns.",
             svg=T([("Add 5", [0, 5, 10, 15, 20]), ("Add 10", [0, 10, 20, 30, 40])], link=""), work=TIMES("Add 5", "Add 10"),
             a="2 times"),
        dict(stars=2, prompt="Find each rule. Then compare the columns.",
             svg=T([(None, [0, 6, 12, 18, 24]), (None, [0, 12, 24, 36, 48])], link=""), work="",
             a="Pattern A: Add 6. Pattern B: Add 12. Each B term is 2 times the A term."),
        dict(stars=2, prompt="Tiny says each Add 9 term is 3 more than the Add 3 term. Circle Yes or No.",
             svg=T([("Add 3", [0, 3, 6, 9, 12]), ("Add 9", [0, 9, 18, 27, 36])]),
             work=f'{choices(["Yes", "No"])}<p class="frame">Each B term is {SBOX} times the A term.</p>',
             a="No. 9 is 3 times 3, 18 is 3 times 6. Each Add 9 term is 3 times the Add 3 term."),
        dict(stars=2, prompt="Each car has 4 wheels. Fill in the table.",
             svg=T([("Cars: add 1", [0, 1, 2, None, None]), ("Wheels: add 4", [0, 4, None, None, None])], link="", hw=150),
             work=f'<p class="frame">Wheels = {SBOX} × cars</p>', a="Wheels = 4 × cars. Cars: 0, 1, 2, 3, 4; Wheels: 0, 4, 8, 12, 16"),
        dict(stars=3, prompt="Pattern A: start at 0, add 7. Pattern B: start at 0, add 14. A term in pattern A is 35. Find the corresponding term in pattern B.",
             svg=T([("Add 7", [0, 7, 14, "…", 35]), ("Add 14", [0, 14, 28, "…", None])], term_head=False, jumps=False), work=f'<p class="frame">B term: {SBOX} × 35 = {SBOX}</p>',
             a="70, because each B term is 2 times the A term: 2 × 35 = 70."),
        dict(stars=3, prompt="Pattern A is Add 2 from 0. Write a rule for pattern B so each B term is 4 times the A term.",
             svg=T([("Add 2", [0, 2, 4, 6, 8]), (None, [0, None, None, None, None])], link="× 4"), work="",
             a="Add 8: 0, 8, 16, 24, 32"),
    ],
    exit=[
        dict(wide=True, prompt="Add 4 and Add 8. Both start at 0. Write the first 4 terms of each.",
             svg=T([("Add 4", [0, None, None, None]), ("Add 8", [0, None, None, None])], mm=26), work="", a="0, 4, 8, 12; 0, 8, 16, 24"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Spaced review: multiplication facts, place value (last week), fractions of an amount (last month), adding 4-digit numbers (last term).</p>""",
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
    ell="Point to the key word in each box: times, round, of, add.",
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
    _gd(point="A money context: weeks and riyals. Khadija has 3 times as much as Saad, because one jump of QR 6 is three jumps of QR 2.", say="“Week 0 is the start. How much do they have?”", student="“Khadija always has 3 times as much as Saad.”",
        ell="Teach “saves” (keeps money) and “each week”. Read QR 2 as “2 riyals”.", tier2="Use play QR notes for the first two weeks: Saad puts down one QR 2 note, Khadija three.",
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
                   "In this problem pattern A is the bigger one.", "In this problem we compare how much Saad and Khadija save."])
intros(L, "youdo", ["In this problem we write the next terms for Add 5.", "In this problem we fill Add 4 and Add 12 and compare them.",
                    "In this problem we compare Add 5 and Add 10.", "In this problem we find each rule from the terms.",
                    "In this problem we check Tiny's idea about Add 3 and Add 9.", "In this problem we count the wheels on cars.",
                    "In this problem we find a term far along the pattern.", "In this problem we write our own rule for pattern B."])
intros(L, "exit", ["In this problem we write the first 4 terms of two patterns.", "In this problem we compare the two patterns."])
L["student_intro"] = "In this lesson we will make two patterns from two rules. We will compare the terms in the same column."


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))


def ST(ra, a, rb=None, b=None, hide=(), hideb=None):
    """sequence table tool: row A (and row B); values in hide (A) / hideb (B) are tap-to-show."""
    rows, data, ans = [ra], [], []
    da = []
    for v in a:
        if v in hide: da.append("?"); ans.append(str(v))
        else: da.append(str(v))
    data.append(da)
    if rb:
        rows.append(rb); db = []
        for v in b:
            if hideb is None or v in hideb: db.append("?"); ans.append(str(v))
            else: db.append(str(v))
        data.append(db)
    return {"k": "datatable", "corner": "Term", "cols": [str(i + 1) for i in range(len(a))], "rows": rows, "data": data, "answers": ans}


JL = lambda to, step, **k: {"k": "numberline", "from": 0, "to": to, "step": step, "jumps": [[i, i + step, f"+ {step}"] for i in range(0, to, step)], **k}
RTX = lambda n, ins: {"k": "ruletable", "rule": f"× {n}", "inputs": ins, "outputs": ["?"] * len(ins), "hideRule": True}
_sup(L, {
    "prereq": [
        ([JL(16, 4), {"k": "hundred", "multiples": 4, "window": [1, 20]}], ["Make towers of 4 cubes.", "Add one tower at a time: 4, 8, 12, 16."], ["Number line jumps of 4.", "The next jump lands on 16."], "“Each jump is 4, so the next term is 12 add 4.”"),
        ([JL(20, 5), {"k": "hundred", "multiples": 5, "window": [1, 20]}], ["Make towers of 5 cubes: 5, 10, 15, 20.", "Count the cubes in one new tower: 5."], ["Draw the jumps between the numbers.", "Each jump is + 5."], "“The rule is the jump, not the next number.”"),
        ([{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "multchart", "col": 4, "hit": [3, 4]}], ["Make groups of 4 counters until you have 12.", "Count the groups: 3."], ["Number line: jumps of 4 to 12.", "Count the jumps: 3."], "“How many 4s make 12?”"),
    ],
    "ido": [
        ([JL(12, 3), ST("Add 3", [0, 3, 6, 9, 12], hide=(9, 12))], ["Start with no cubes.", "Add a tower of 3 each time: 3, 6, 9, 12."], ["Number line from 0 with jumps of 3.", "Write each landing number."], "“We use the same rule again and again from 0.”"),
        ([ST("A: add 3", [0, 3, 6, 9, 12], "B: add 6", [0, 6, 12, 18, 24], hide=(3, 6, 9, 12)), JL(24, 3)], ["Build blue towers that grow by 3.", "Build red towers that grow by 6.", "Line them up term by term."], ["Two number lines: jumps of 3 and jumps of 6.", "Write both rows."], "“Two rules make two patterns from the same start.”"),
        ([ST("A: add 3", [0, 3, 6, 9, 12], "B: add 6", [0, 6, 12, 18, 24], hideb=()), RTX(2, [3, 6, 9, 12])], ["Put the blue 3-tower beside the red 6-tower.", "Two blue towers make one red tower.", "Check 9 and 18 the same way."], ["Draw an arrow down each column.", "Write × 2 on each arrow."], "“One jump of 6 is two jumps of 3, so each B term is 2 times the A term.”"),
    ],
    "wedo": [
        ([ST("A: add 2", [0, 2, 4, 6, 8], "B: add 4", [0, 4, 8, 12, 16], hide=(2, 4, 6, 8)), RTX(2, [2, 4, 6, 8])], ["Build towers that grow by 2 and by 4.", "Put each pair side by side: the red is 2 blue towers."], ["Fill both rows.", "Arrow down each column: × 2."], "“One jump of 4 is two jumps of 2.”"),
        ([ST("A: add 1", [0, 1, 2, 3, 4], "B: add 5", [0, 5, 10, 15, 20], hide=(1, 2, 3, 4)), RTX(5, [1, 2, 3, 4])], ["Build towers that grow by 1 and by 5.", "Each red tower is 5 blue towers."], ["Fill both rows.", "Arrow down each column: × 5."], "“One jump of 5 is five jumps of 1.”"),
        ([ST("A: add 4", [0, 4, 8, 12, 16], "B: add 2", [0, 2, 4, 6, 8], hideb=()), RTX(2, [2, 4, 6, 8])], ["Put a 4-tower beside a 2-tower.", "Split the 4-tower in half: it matches."], ["Fold a strip of 8 in half: 4.", "Write: A is 2 times B; B is half of A."], "“Double one way, half the other way.”"),
        ([ST("Saad: add QR 2", [0, 2, 4, 6, 8], "Khadija: add QR 6", [0, 6, 12, 18, 24], hide=(2, 4, 6, 8)), {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 8", "grade": "Grade 5"}],
         ["Each week Saad puts down QR 2 and Khadija QR 6 in play notes.", "After 4 weeks: Saad QR 8, Khadija QR 24.", "Khadija's pile is 3 of Saad's piles."], ["Fill the table week by week.", "Arrow down each column: × 3."], "“QR 6 is 3 lots of QR 2, so Khadija always has 3 times as much.”"),
    ],
    "youdo": [
        ([JL(20, 5), ST("Add 5", [0, 5, 10, 15, 20], hide=(15, 20))], ["Add a tower of 5 cubes each time.", "Count: 15, then 20."], ["Number line jumps of 5 from 10.", "Land on 15 and 20."], "“Add 5 to the last term.”"),
        ([ST("A: add 4", [0, 4, 8, 12, 16], "B: add 12", [0, 12, 24, 36, 48], hide=(4, 8, 12, 16)), RTX(3, [4, 8, 12, 16])], ["Build towers that grow by 4 and by 12.", "Each red tower is 3 blue towers."], ["Fill both rows.", "Arrow down each column: × 3."], "“One jump of 12 is three jumps of 4.”"),
        ([ST("A: add 5", [0, 5, 10, 15, 20], "B: add 10", [0, 10, 20, 30, 40], hideb=()), RTX(2, [5, 10, 15, 20])], ["Put a 5-tower beside a 10-tower.", "Two 5-towers make a 10-tower."], ["Arrow down a column: 15 to 30.", "Write × 2."], "“Check more than one column.”"),
        ([ST("A", [0, 6, 12, 18, 24], "B", [0, 12, 24, 36, 48], hideb=()), JL(24, 6)], ["Count the jump between blue terms with cubes: 6.", "Count the jump between red terms: 12.", "Put a 6-tower beside a 12-tower: 2 times."], ["Draw the jump arcs on each row.", "Arrow down a column: × 2."], "“The rule is the jump. The link down the column is × 2.”"),
        ([ST("A: add 3", [0, 3, 6, 9, 12], "B: add 9", [0, 9, 18, 27, 36], hideb=()), RTX(3, [3, 6, 9, 12])], ["Put a 6-tower beside an 18-tower.", "Is it 3 more? No: it is 3 towers of 6."], ["Test Tiny on 6 and 18: 6 + 3 = 9, not 18.", "6 × 3 = 18."], "“Test every column. 3 times works each time; 3 more does not.”"),
        ([ST("Cars", [0, 1, 2, 3, 4], "Wheels", [0, 4, 8, 12, 16], hide=(3, 4), hideb=(8, 12, 16)), {"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "wheels"}], ["Draw cars; put 4 counters on each car for wheels.", "Count the wheels for 1, 2, 3, 4 cars."], ["Fill the table.", "Wheels = 4 × cars."], "“Each car adds 4 wheels.”"),
        ([RTX(2, [7, 14, 35]), {"k": "barmodel", "mode": "equal", "groups": 2, "each": 35, "total": "?", "answer": 70}], ["Put a 7-tower beside a 14-tower: 2 times.", "Make 2 groups of 35: 70."], ["Arrow from 35 to the B term: × 2.", "Bar of 2 parts of 35."], "“We use the link down the column to jump ahead.”"),
        ([ST("A: add 2", [0, 2, 4, 6, 8], "B: add ?", [0, 8, 16, 24, 32]), RTX(4, [2, 4, 6, 8])], ["Build the blue 2-tower. Make 4 of them: 8.", "So each B jump is 8."], ["Write 4 × each A term under it: 8, 16, 24, 32.", "The jump is 8: add 8."], "“4 times a jump of 2 is a jump of 8.”"),
    ],
    "exit": [
        ([ST("A: add 4", [0, 4, 8, 12], "B: add 8", [0, 8, 16, 24], hide=(4, 8, 12)), JL(24, 4)], ["Build towers that grow by 4 and by 8."], ["Two number lines: jumps of 4 and of 8."], "“Use each row's own rule.”"),
        ([RTX(2, [4, 8, 12])], ["Put a 4-tower beside an 8-tower: 2 times."], ["Arrow down a column: × 2."], "“One jump of 8 is two jumps of 4.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 6 × 9.", ["Think 6 × 10 = 60.", "Take away one 6: 54.", "Write 54."],
       "6 groups of 9 is 6 groups of 10 take away 6 groups of 1.", "Frame: “6 times 9 is ___.”", "Multiplication chart: column 9, down to row 6.",
       "Writing 56 or 45. Response: “6 tens is 60. Take away 6.”", [{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 6, "cols": 9}],
       (["Make 6 rows of 9 counters.", "Count in 9s: 9, 18 ... 54."], ["Draw an array 6 by 10.", "Cross out one column: 60 − 6."], "“6 × 9 is 6 equal groups of 9.”")),
    _W("In this box we round 5,349 to the nearest hundred.", ["Find the hundreds before and after: 5,300 and 5,400.", "Look at the tens: 4.", "Less than 5: round to 5,300."],
       "5,349 is before 5,350, the middle, so it is closer to 5,300.", "Frame: “5,349 is closer to ___.”", "Number line 5,300 to 5,400.",
       "Writing 5,400 or 5,350. Response: “Hundreds only. Is it past the middle?”",
       [{"k": "numberline", "from": 5300, "to": 5400, "step": 10, "labels": [5300, 5350, 5400], "marks": [5349]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5349}],
       (["Show 5,349 with place value counters.", "Ask: 53 hundreds or 54 hundreds? 49 is less than 50."], ["Draw a line from 5,300 to 5,400 with 5,350 in the middle.", "Mark 5,349: just before the middle."], "“Before the middle, so we round down to 5,300.”")),
    _W("In this box we find two fifths of 35.", ["Share 35 into 5 equal parts: 7.", "Take 2 parts: 2 × 7.", "Write 14."],
       "One fifth of 35 is 7, so two fifths is 2 lots of 7.", "Frame: “One fifth is ___. Two fifths is ___.”", "Bar model of 35 in 5 parts.",
       "Writing 7 (one fifth) or 70. Response: “How many fifths do we need?”",
       [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}, {"k": "fractionbar", "den": 5, "shaded": 2}],
       (["Take 35 counters.", "Share them into 5 equal groups: 7 each.", "Take 2 groups: 14."], ["Draw a bar of 35 in 5 equal parts.", "Shade 2 parts: 7 + 7."], "“Find one fifth first, then take 2.”")),
    _W("In this box we add 4,750 and 3,080.", ["Ones: 0 + 0 = 0. Tens: 5 + 8 = 13: write 3, regroup 1 hundred.", "Hundreds: 7 + 0 + 1 = 8.", "Thousands: 4 + 3 = 7. Write 7,830."],
       "We add the same place values; 13 tens is 1 hundred and 3 tens.", "Frame: “4,750 plus 3,080 is ___.”", "Column method mat.",
       "Writing 7,730 (no regrouping). Response: “13 tens: 1 hundred and 3 tens.”",
       [{"k": "column", "op": "+", "a": "4,750", "b": "3,080"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4750}],
       (["Make 4,750 and 3,080 with place value counters.", "Put the tens together: 13 tens. Exchange 10 tens for 1 hundred."], ["Draw both numbers in a place value chart.", "Add column by column."], "“10 tens make 1 hundred.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# datatable ruletable coordgrid numberline hundred (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 6, "cols": 9}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "numberline", "from": 5300, "to": 5400, "step": 10, "labels": [5300, 5350, 5400], "marks": [5349]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5349}, {"k": "zoomline", "n": "5349", "round": "100"}],
        [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}, {"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "barbuilder", "story": "⅖ of 35 =", "target": {"mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7, "k": "barmodel"}}],
        [{"k": "column", "op": "+", "a": "4,750", "b": "3,080"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4750}, {"k": "base10", "a": 4750, "b": 3080, "op": "+"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 16, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"]]}, {"k": "hundred", "multiples": 4, "window": [1, 20]}, {"k": "countingstick", "step": 4, "from": 0, "ask": 4}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+ 5"], [5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}, {"k": "hundred", "multiples": 5, "window": [1, 20]}, {"k": "countingstick", "step": 5, "from": 0, "ask": 4}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
    ],
    "ido": [
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Add 3"], "data": [["0", "3", "6", "?", "?"]], "answers": ["9", "12"]}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"]]}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 3", "B: add 6"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["3", "6", "9", "12", "0", "6", "12", "18", "24"]}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"], [18, 21, "+ 3"], [21, 24, "+ 3"]]}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 3", "B: add 6"], "data": [["0", "3", "6", "9", "12"], ["0", "6", "12", "18", "24"]], "answers": []}, {"k": "ruletable", "rule": "× 2", "inputs": [3, 6, 9, 12], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 3, "rules": ["× 2"], "output": "?"}],
    ],
    "wedo": [
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 2", "B: add 4"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["2", "4", "6", "8", "0", "4", "8", "12", "16"]}, {"k": "ruletable", "rule": "× 2", "inputs": [2, 4, 6, 8], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 2, "rules": ["× 2"], "output": "?"}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 1", "B: add 5"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["1", "2", "3", "4", "0", "5", "10", "15", "20"]}, {"k": "ruletable", "rule": "× 5", "inputs": [1, 2, 3, 4], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 1, "rules": ["× 5"], "output": "?"}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 4", "B: add 2"], "data": [["0", "4", "8", "12", "16"], ["0", "2", "4", "6", "8"]], "answers": []}, {"k": "ruletable", "rule": "× 2", "inputs": [2, 4, 6, 8], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 2, "rules": ["× 2"], "output": "?"}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Saad: add QR 2", "Khadija: add QR 6"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["2", "4", "6", "8", "0", "6", "12", "18", "24"]}, {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 8", "grade": "Grade 5"}],
    ],
    "youdo": [
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Add 5"], "data": [["0", "5", "10", "?", "?"]], "answers": ["15", "20"]}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+ 5"], [5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 4", "B: add 12"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["4", "8", "12", "16", "0", "12", "24", "36", "48"]}, {"k": "ruletable", "rule": "× 3", "inputs": [4, 8, 12, 16], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 3"], "output": "?"}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 5", "B: add 10"], "data": [["0", "5", "10", "15", "20"], ["0", "10", "20", "30", "40"]], "answers": []}, {"k": "ruletable", "rule": "× 2", "inputs": [5, 10, 15, 20], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 5, "rules": ["× 2"], "output": "?"}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A", "B"], "data": [["0", "6", "12", "18", "24"], ["0", "12", "24", "36", "48"]], "answers": []}, {"k": "numberline", "from": 0, "to": 24, "step": 6, "jumps": [[0, 6, "+ 6"], [6, 12, "+ 6"], [12, 18, "+ 6"], [18, 24, "+ 6"]]}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 3", "B: add 9"], "data": [["0", "3", "6", "9", "12"], ["0", "9", "18", "27", "36"]], "answers": []}, {"k": "ruletable", "rule": "× 3", "inputs": [3, 6, 9, 12], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 3, "rules": ["× 3"], "output": "?"}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Cars", "Wheels"], "data": [["0", "1", "2", "?", "?"], ["0", "4", "?", "?", "?"]], "answers": ["3", "4", "8", "12", "16"]}, {"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "wheels"}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}],
        [{"k": "barbuilder", "story": "Pattern A: start at 0, add 7. Pattern B: start at 0, add 14. A term in pattern A is 35. Find the corresponding term in pattern B.", "target": {"mode": "equal", "groups": 2, "each": 35, "total": "?", "answer": 70, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 35, "total": "?", "answer": 70}, {"k": "ruletable", "rule": "× 2", "inputs": [7, 14, 35], "outputs": ["?", "?", "?"], "hideRule": True}],
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 2", "B: add ?"], "data": [["0", "2", "4", "6", "8"], ["?", "?", "?", "?", "?"]], "answers": ["0", "8", "16", "24", "32"]}, {"k": "ruletable", "rule": "× 4", "inputs": [2, 4, 6, 8], "outputs": ["?", "?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 2, "rules": ["× 4"], "output": "?"}],
    ],
    "exit": [
        [{"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4"], "rows": ["A: add 4", "B: add 8"], "data": [["0", "?", "?", "?"], ["?", "?", "?", "?"]], "answers": ["4", "8", "12", "0", "8", "16", "24"]}, {"k": "numberline", "from": 0, "to": 24, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [4, 8, 12], "outputs": ["?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 2"], "output": "?"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 9}, {"k": "array", "rows": 6, "cols": 9}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5349}, {"k": "numberline", "from": 5300, "to": 5400, "step": 10, "labels": [5300, 5350, 5400], "marks": [5349]}),
        ({"k": "sharemat", "total": 35, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4750}, {"k": "column", "op": "+", "a": "4,750", "b": "3,080"}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 16, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"]]}, {"k": "hundred", "multiples": 4, "window": [1, 20]}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+ 5"], [5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}, {"k": "hundred", "multiples": 5, "window": [1, 20]}),
        ({"k": "sharemat", "total": 12, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 12, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"]]}, {"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Add 3"], "data": [["0", "3", "6", "?", "?"]], "answers": ["9", "12"]}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 3", "B: add 6"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["3", "6", "9", "12", "0", "6", "12", "18", "24"]}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "jumps": [[0, 3, "+ 3"], [3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"], [18, 21, "+ 3"], [21, 24, "+ 3"]]}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 3", "B: add 6"], "data": [["0", "3", "6", "9", "12"], ["0", "6", "12", "18", "24"]], "answers": []}, {"k": "ruletable", "rule": "× 2", "inputs": [3, 6, 9, 12], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
    ],
    "wedo": [
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 2", "B: add 4"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["2", "4", "6", "8", "0", "4", "8", "12", "16"]}, {"k": "ruletable", "rule": "× 2", "inputs": [2, 4, 6, 8], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 1", "B: add 5"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["1", "2", "3", "4", "0", "5", "10", "15", "20"]}, {"k": "ruletable", "rule": "× 5", "inputs": [1, 2, 3, 4], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 4", "B: add 2"], "data": [["0", "4", "8", "12", "16"], ["0", "2", "4", "6", "8"]], "answers": []}, {"k": "ruletable", "rule": "× 2", "inputs": [2, 4, 6, 8], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 8", "grade": "Grade 5"}, {"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Saad: add QR 2", "Khadija: add QR 6"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["2", "4", "6", "8", "0", "6", "12", "18", "24"]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+ 5"], [5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}, {"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Add 5"], "data": [["0", "5", "10", "?", "?"]], "answers": ["15", "20"]}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 4", "B: add 12"], "data": [["0", "?", "?", "?", "?"], ["?", "?", "?", "?", "?"]], "answers": ["4", "8", "12", "16", "0", "12", "24", "36", "48"]}, {"k": "ruletable", "rule": "× 3", "inputs": [4, 8, 12, 16], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 5", "B: add 10"], "data": [["0", "5", "10", "15", "20"], ["0", "10", "20", "30", "40"]], "answers": []}, {"k": "ruletable", "rule": "× 2", "inputs": [5, 10, 15, 20], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A", "B"], "data": [["0", "6", "12", "18", "24"], ["0", "12", "24", "36", "48"]], "answers": []}, {"k": "numberline", "from": 0, "to": 24, "step": 6, "jumps": [[0, 6, "+ 6"], [6, 12, "+ 6"], [12, 18, "+ 6"], [18, 24, "+ 6"]]}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 3", "B: add 9"], "data": [["0", "3", "6", "9", "12"], ["0", "9", "18", "27", "36"]], "answers": []}, {"k": "ruletable", "rule": "× 3", "inputs": [3, 6, 9, 12], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "wheels"}, {"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["Cars", "Wheels"], "data": [["0", "1", "2", "?", "?"], ["0", "4", "?", "?", "?"]], "answers": ["3", "4", "8", "12", "16"]}),
        ({"k": "equalgroups", "groups": 2, "each": 35, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 35, "total": "?", "answer": 70}),
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4", "5"], "rows": ["A: add 2", "B: add ?"], "data": [["0", "2", "4", "6", "8"], ["?", "?", "?", "?", "?"]], "answers": ["0", "8", "16", "24", "32"]}, {"k": "ruletable", "rule": "× 4", "inputs": [2, 4, 6, 8], "outputs": ["?", "?", "?", "?"], "hideRule": True}),
    ],
    "exit": [
        ({"k": "datatable", "corner": "Term", "cols": ["1", "2", "3", "4"], "rows": ["A: add 4", "B: add 8"], "data": [["0", "?", "?", "?"], ["?", "?", "?", "?"]], "answers": ["4", "8", "12", "0", "8", "16", "24"]}, {"k": "numberline", "from": 0, "to": 24, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}),
        ({"k": "ruletable", "rule": "× 2", "inputs": [4, 8, 12], "outputs": ["?", "?", "?"], "hideRule": True}, {"k": "functionmachine", "input": 4, "rules": ["× 2"], "output": "?"}),
    ],
})
