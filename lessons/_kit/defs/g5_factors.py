"""G5 · Factors (taught from the G4 resources: WRM Y5 Autumn Block 3 Step 3).
Sources: WRM Y5 Aut B3 Step 3 teaching slides, worksheet, TA pre-teach, true or false and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: dot arrays for factor pairs, factor-pair 'bugs' (the number in a
circle with an arrow to each pair) and a factor rainbow that joins pairs from the outside in."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g4_fractions import row
from defs._w10_g4g5 import arrays
from defs._g5_w09 import factor_bug, rainbow

L = dict(
    id="G5_Factors", warm_h=30, check_h=44,
    tools=["counters", "grid", "multchart", "hundred"],
    grade="Grade 5",
    title="Factors",
    ican="I can find all the factors of a number by working through the factor pairs in order.",
    ccss="4.OA.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 3",
    warm_domains=["Place value", "Add", "Fractions", "Measurement"],
    warm=[
        dict(low=dict(q=f'<p class="big">4,000 + 300 + 6 = {BOX}</p>', a="4,306", slide="4,000 + 300 + 6 = ___"),
             high=dict(q=f'<p class="frame">5,649 rounded to the nearest 100 is {SBOX}</p>', a="5,600", slide="Round 5,649 to the nearest 100.")),
        dict(low=dict(q=f'<p class="big">5,316 + 2,450 = {BOX}</p>', a="7,766", slide="5,316 + 2,450 = ___"),
             high=dict(q=f'<p class="big">8,003 − 2,465 = {BOX}</p>', a="5,538", slide="8,003 − 2,465 = ___")),
        dict(low=dict(q=f'<p class="big">⅝ + {BOX} = 1</p>', a="⅜", slide="⅝ + ___ = 1"),
             high=dict(q=f'<p class="big">3 − 1⅛ = {BOX}</p>', a="1⅞", slide="3 − 1⅛ = ___")),
        dict(low=dict(q=f'<p class="big">3 L = {BOX} mL</p>', a="3,000", slide="3 L = ___ mL"),
             high=dict(q=f'<p class="big">1 L − 350 mL = {BOX} mL</p>', a="650", slide="1 L − 350 mL = ___ mL")),
    ],
    prereq=[
        dict(q=f'<p class="big">3 × 8 = {BOX}</p>', a="24", slide="3 × 8 = ___"),
        dict(q=f'Give a factor pair of 12.<p class="frame">{SBOX} × {SBOX} = 12</p>', a="1 × 12, 2 × 6 or 3 × 4", slide="Give a factor pair of 12: ___ × ___ = 12"),
        dict(q=f'Does 5 go into 20 with none left over?{choices(["Yes", "No"])}', a="Yes: 20 ÷ 5 = 4", slide="Does 5 go into 20 with none left over?"),
    ],
    intro=dict(
        vocab=[("factor", "a whole number that divides exactly"), ("factor pair", "two factors that multiply to make the number"),
               ("product", "the answer to a multiplication")],
        svg=arrays(6, [(1, 6), (2, 3)], r=10, gap=28),
        rule="A factor divides a number exactly. Factors come in pairs: 2 × 3 = 6, so 2 and 3 are factors of 6.",
        stem="___ is a factor of ___ because ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Make arrays of 6 counters. What are the factors of 6?",
             svg=arrays(6, [(1, 6), (2, 3)], r=10, gap=28),
             work=S("The factors of 6 are □, □, □ and □."), a="1, 2, 3 and 6",
             notes="DO: Build 2 rows of 3. SAY: “2 rows of 3 is 6. 2 × 3 = 6, so 2 and 3 are factors of 6.” Build 1 row of 6: “1 × 6 = 6, so 1 and 6 are factors too.” Write 1, 2, 3, 6."),
        dict(prompt="Find all the factor pairs of 18.",
             svg=factor_bug(18, [(1, 18), (2, 9), (3, 6)]),
             work=S("The factors of 18 are □ □ □ □ □ □"), a="1, 2, 3, 6, 9, 18",
             notes="THINK ALOUD: “Start with 1: 1 × 18. Now 2: 2 × 9. Now 3: 3 × 6. 4? No, 18 ÷ 4 has a remainder. 5? No. 6? I already have 6. Stop.” Read the factors from the smallest."),
        dict(prompt="Work in order to find all the factors of 24. Stop when the pairs meet.",
             svg=rainbow([1, 2, 3, 4, 6, 8, 12, 24]),
             work=S("1 × 24 &nbsp; 2 × □ &nbsp; 3 × □ &nbsp; 4 × □"), a="2 × 12, 3 × 8, 4 × 6. Factors: 1, 2, 3, 4, 6, 8, 12, 24.",
             notes="SAY: “1, 2, 3, 4 in order.” Write each partner at the other end. “5? No. Next is 6: I already have 6. The pairs meet, so I stop.” Trace each arc: “Each arc is one factor pair.”"),
    ],
    wedo=[
        dict(prompt="Complete the factor pairs of 20.",
             svg=factor_bug(20, [(1, 20), (2, None), (4, None)]),
             work=S("The factors of 20 are □ □ □ □ □ □"), a="2 × 10, 4 × 5. Factors: 1, 2, 4, 5, 10, 20.",
             notes="ASK: “2 times what is 20?” 10. “Is 3 a factor?” No: 20 ÷ 3 has a remainder. “4 times what?” 5. “Next is 5: I already have it. Stop.”"),
        dict(prompt="Find the factors of 25.",
             svg=factor_bug(25, [(1, 25), (5, 5)]),
             work=S("The factors of 25 are □, □ and □."), a="1, 5 and 25",
             notes="ASK: “5 × 5 = 25. Do we write 5 twice?” No: write each factor once. “25 has 3 factors. It is a square number.”"),
        dict(prompt="Is 4 a factor of 12? Use the stem.",
             work=yes_no() + S("□ is a factor of □ because □ × □ = □."), a="Yes. 4 is a factor of 12 because 4 × 3 = 12.",
             notes="Partners say the stem. Then the ÷ stem: “4 is a factor of 12 because 12 ÷ 4 = 3.” Then: “4 is a factor of 12 because 12 is in the 4 times table.”"),
        dict(prompt="Tiny says: “2.5 × 6 = 15, so 2.5 is a factor of 15.” Do you agree?",
             work=yes_no() + lines(1), a="No. Factors are whole numbers. The factors of 15 are 1, 3, 5 and 15.",
             notes="SAY: “2.5 × 6 is 15, that is true. But factors are whole numbers.” ASK: “What are the factors of 15?” 1, 3, 5 and 15."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the array. Complete the sentence.",
             svg=arrays(16, [(2, 8)], r=10, gap=28, label=False),
             work=S("□ and □ are both factors of 16."), a="2 and 8"),
        dict(stars=1, prompt="Complete the factor pairs of 12. List the factors.",
             svg=factor_bug(12, [(1, 12), (2, None), (3, None)]),
             work=S("Factors of 12: □ □ □ □ □ □"), a="2 × 6, 3 × 4. Factors: 1, 2, 3, 4, 6, 12."),
        dict(stars=1, prompt="Circle the factors of 30.",
             work=choices([5, 15, 25, 3, 30, 4, 2, 12, 60]), a="5, 15, 3, 30, 2"),
        dict(stars=2, prompt="Complete the factor pairs of 40. List all the factors.",
             svg=factor_bug(40, [(1, None), (2, None), (4, None), (5, None)]),
             work=S("Factors of 40: □ □ □ □ □ □ □ □"), a="1 × 40, 2 × 20, 4 × 10, 5 × 8. Factors: 1, 2, 4, 5, 8, 10, 20, 40."),
        dict(stars=2, prompt="Amir says: “The number 11 does not have any factors.” Is Amir correct?",
             work=yes_no() + lines(1), a="No. 11 has two factors: 1 and 11."),
        dict(stars=2, prompt="Which number has more factors, 64 or 48? List them.",
             work=lines(2) + S("64 has □ factors. 48 has □ factors.") + choices([64, 48]),
             a="64: 1, 2, 4, 8, 16, 32, 64 (7). 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48 (10). 48 has more."),
        dict(stars=3, prompt="Tiny says: “20, 30 and 40 are all factors of 10.” Explain the mistake.",
             work=lines(2), a="They are multiples of 10, not factors. The factors of 10 are 1, 2, 5 and 10."),
        dict(stars=3, prompt="Eva says: “My number is between 20 and 25. It has only two factors.” What is Eva's number?",
             work=S("Eva's number is □.") + lines(1), a="23 (factors 1 and 23)."),
    ],
    exit=[
        dict(wide=True, prompt="List all the factors of 32.",
             work=S("□ □ □ □ □ □"), a="1, 2, 4, 8, 16, 32"),
        dict(wide=True, prompt="Is 0.5 a factor of 11? Explain.",
             work=yes_no() + lines(1), a="No. Factors are whole numbers. 11 has only 1 and 11."),
    ],
)

# ---------- Guide D (Y5 Aut B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 3 · Factors"
L["guide_url"] = "https://drive.google.com/file/d/146z0rzyKEFZGeVALlBasI3Xuf4RWIoqa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A factor is a whole number that divides exactly; factors come in pairs, so list them in order: 1 × n, 2 × ?, 3 × ? … and stop when the pairs meet. “___ is a factor of ___ because ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> every list starts with 1 and ends with the number itself. Factors are whole numbers only.</div>
<h4>Key model</h4><p>Array → factor-pair bug → factor rainbow. The sides of the rectangle are the factor pair.</p>
<h4>Avoid</h4><p>Listing at random (factors get missed). Mixing up factor and multiple. Decimals as factors.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, fractions, measurement.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3 × 8 = 24.</li><li>A factor pair of 12: 3 × 4.</li><li>5 goes into 20 with none left.</li></ul>
<div class="dnm"><b>Gate:</b> if times tables for 2, 3, 4, 5, 6 and 10 are shaky, run the TA Pre-teach (10 counters → 1 × 10, 2 × 5) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>factor</b> = a whole number that divides exactly</li><li><b>factor pair</b> = two factors that make the number</li><li><b>product</b> = a multiplication answer</li></ul>
<h4>Routine</h4><p>Read it → build the array → say the factor pair → record → justify with the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Arrays of 6: 1 × 6 and 2 × 3, so 1, 2, 3, 6.</li><li>Factor bug for 18: 1, 2, 3 in order.</li><li>Rainbow for 24: stop when the pairs meet.</li></ol>
<h4>Watch for</h4><ul><li><b>Forgets 1 and the number:</b> “Does 1 × 18 = 18? Start every list with 1.”</li><li><b>Random order:</b> “Go 1, 2, 3, 4 … in order.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the next divisor to test. Partner B says yes or no and the partner. Swap.</p>
<h4>Watch for</h4><ul><li><b>5 written twice for 25:</b> “Write each factor once.”</li><li><b>2.5 is a factor of 15:</b> “Factors are whole numbers.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 4 a factor of 20: yes or no?” then “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a times table square on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: build the array, list factors in order, say the stem. Leave ★★★ (Tiny, Eva) until listing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Factors of 32: 1, 2, 4, 8, 16, 32. Shows: a systematic list with 1 and 32.</li><li>0.5 is not a factor of 11. Shows: factors are whole numbers.</li></ul>
<h4>Show call</h4><p>Tiny's list for 36 with 5 crossed out: “Why the cross on 5? Why stop after 6?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a factor of ___ because ___ × ___ = ___.” “The factors of ___ are ___.”</p><h4>Support</h4><p>Counters, squared paper, times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.")
for p, g in zip(L["prereq"], [
    _gd(point="Recall a times table fact.", say="“What is 3 × 8?”",
        ell="Frame: “3 times 8 is 24.” Choral, then partner.", tier2="Build 3 rows of 8 on squared paper and count.",
        watch="Saying 21 or 32. “Build 3 rows of 8. How many?”",
        stuck="Gate: if facts are slow, run the TA Pre-teach first."),
    _gd(point="Name one factor pair.", say="“Which two numbers multiply to make 12?”",
        ell="Teach “factor pair”. Frame: “___ times ___ is 12.”", tier2="12 counters: make equal rows.",
        watch="Giving an add pair (6 + 6). “Times, not plus: 2 × 6.”"),
    _gd(point="“Divides exactly” = none left over.", say="“Share 20 into 5 equal rows. Any left?”",
        ell="Gesture “none left” with empty hands.", tier2="Share 20 counters into 5 rows.",
        watch="Thinking any answer counts. “Is anything left over? Then it divides exactly.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A factor divides exactly. Factors come in pairs. The sides of an array are a factor pair.",
                       ell="Pre-teach 3 words: factor, factor pair, product. Point to the rows and columns as you say them.",
                       student="“___ is a factor of ___ because ___ × ___ = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Counters on the desk. Build before you write.")
for p, g in zip(L["ido"], [
    _gd(point="Read factors off arrays: 1 × 6 and 2 × 3.", say="“How many rows? How many in each row?”",
        student="“2 is a factor of 6 because 2 × 3 = 6.”",
        steps="1. Build the array. 2. Say rows × columns. 3. Write both numbers.",
        ell="Point to rows, then columns, as you say “2 rows of 3”.", tier2="Build it with real counters first.",
        watch="Missing 1 and 6. “Is 1 row of 6 an array too?”"),
    _gd(point="Factor bug: test 1, 2, 3, … in order.", say="“Start with 1. What is the partner?”",
        student="“The factors of 18 are 1, 2, 3, 6, 9 and 18.”",
        steps="1. 1 × 18. 2. 2 × 9. 3. 3 × 6. 4. 4, 5: no. 5. Next is 6: stop.",
        ell="Point to each arrow and read “1 times 18”.", tier2="Times table square: find 18 in each row.",
        watch="Listing 4 because 4 is near 3. “18 ÷ 4: any left over?”"),
    _gd(point="Work in order. Stop when the pairs meet.", say="“The next factor is already on my list. I stop.”",
        student="“I know I have them all because the pairs meet.”",
        steps="1. Write 1 and 24 at the ends. 2. Test 2, 3, 4. 3. Write partners inside. 4. Stop at 6.",
        ell="Teach “meet”: bring two hands together.", tier2="Give the rainbow with the ends filled in.",
        watch="Going on to 12, 24 again. “Is 8 already on the list? Stop.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Fill blank partners: 2 × 10, 4 × 5.", say="“2 times what is 20?”",
        ell="Frame: “2 times 10 is 20.”", tier2="Use the 2 and 4 rows of the times table square.",
        watch="Writing 3 × 7. “3 × 7 is 21, not 20. Is 3 a factor?”"),
    _gd(point="Square numbers: 5 × 5, write 5 once.", say="“Do we write 5 twice?”",
        ell="Teach “square number”: 5 rows of 5 is a square.", tier2="Build 5 rows of 5 counters.",
        watch="Writing 1, 5, 5, 25. “Each factor once: 1, 5, 25.”"),
    _gd(point="Justify a factor with the stem.", say="“How do you know 4 is a factor of 12?”",
        student="“4 is a factor of 12 because 4 × 3 = 12.”",
        ell="Stem strip on the desk. Choral, then partner.", tier2="Give the array of 12 as 3 rows of 4.",
        watch="Saying “12 is a factor of 4”. “Factor goes INTO the number: 4 goes into 12.”"),
    _gd(point="Factors are whole numbers only.", say="“Is 2.5 a whole number?”",
        student="“I disagree. Factors are whole numbers. 15 has 1, 3, 5 and 15.”",
        ell="Frame: “I disagree because ___.”", tier2="Forced choice: is 2.5 whole, yes or no?",
        watch="Agreeing because the product is right. “True product, but factors are whole numbers.”",
        reveals="Knows factors are integers."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read a factor pair off an array.",
        steps="1. Count the rows: 2. 2. Count in a row: 8. 3. Write 2 and 8.",
        tell="“Rows, then how many in each row.”",
        ell="Frame: “2 rows of 8 is 16.”", tier2="Build it with 16 counters.",
        watch="Writing 16. “16 is the total. Which two numbers make it?”"),
    _gd(point="Fill in the partners in order.",
        steps="1. 2 × ? = 12. 2. 3 × ? = 12. 3. List all 6 factors, smallest first.",
        tell="“Use the times table. Look out: list both numbers in each pair.”",
        ell="Read each box aloud: “2 times 6 is 12.”", tier2="Times table square: the 2 and 3 rows.",
        watch="Listing only 2, 3, 4, 6. “Did you include 1 and 12?”"),
    _gd(point="Test each number: does it go into 30 exactly?",
        steps="1. Read a number. 2. Does it go into 30 with none left? 3. Circle if yes.",
        tell="“Test each one. Look out: 25 and 12 are close but do not work.”",
        ell="Frame: “5 is a factor of 30 because 5 × 6 = 30.”", tier2="Give 30 counters to test 4 and 12.",
        watch="Circling 60 (a multiple). “Can 60 go into 30?”"),
    _gd(point="★★ Find all four pairs of 40 in order.",
        steps="1. 1 × 40. 2. 2 × 20. 3. 3? no. 4. 4 × 10. 5. 5 × 8. 6. 6, 7: no; 8: stop.",
        tell="“Go in order: 1, 2, 3, 4, 5. Stop when you reach a number already listed.”",
        ell="Point to each box and say the pair.", tier2="Cross off 3, 6, 7 on a 1 to 10 strip as you test.",
        watch="Stopping at 4 × 10. “Test 5 too.”"),
    _gd(point="★★ Every number has 1 and itself as factors.",
        steps="1. 1 × 11 = 11. 2. So 11 has factors. 3. Circle No and write 1 and 11.",
        tell="“Every number has at least one factor pair.”",
        ell="Frame: “Amir is not correct because ___.”", tier2="Build 1 row of 11 counters.",
        watch="Agreeing because 11 is not in the times tables. “What is 1 × 11?”"),
    _gd(point="★★ Compare by listing all factors of each.",
        steps="1. List 64 in pairs. 2. List 48 in pairs. 3. Count each list. 4. Circle the bigger list.",
        tell="“A bigger number does not always have more factors. Count them.”",
        ell="Teach “more”: point to the longer list.", tier2="Do 48 only with a times table square.",
        watch="Choosing 64 because it is bigger. “Count each list.”"),
    _gd(point="★★★ Factors go into a number; multiples come out of it.",
        steps="1. Can 20 go into 10? No. 2. So 20 is not a factor. 3. Say what they are: multiples.",
        tell="“Factors are small: they go into the number.”",
        ell="Gesture: factor = into (hands in), multiple = out (hands out).", tier2="Show 10 counters: can you make rows of 20?",
        watch="Thinking factor and multiple mean the same. “5 is a factor of 20; 20 is a multiple of 5.”",
        reveals="Separates factor and multiple. Skip if overloaded."),
    _gd(point="★★★ Only two factors: test 21, 22, 23, 24.",
        steps="1. List 21 to 24. 2. Find a factor pair other than 1 × n. 3. The one left is Eva's number.",
        tell="“Cross out a number if it has a pair other than 1 × itself.”",
        ell="Teach “between”: 21, 22, 23, 24.", tier2="Give choices: 21, 22, 23, 24.",
        watch="Choosing 21 (odd). “21 = 3 × 7.”", reveals="Finds a number with exactly 2 factors. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Factors of 32: 1, 2, 4, 8, 16, 32.", reveals="Systematic listing, including 1 and 32.",
        ell="Read it aloud. Point to the stem strip.", tier2="Counters allowed. No other help: this is the check.",
        watch="Missing 1 or 32, or adding 6. Note it: re-teach the rainbow tomorrow."),
    _gd(point="0.5 is not a factor: factors are whole numbers.", reveals="Knows factors are integers.",
        ell="Read it aloud. Teach “explain” = say why.", tier2="Forced choice first: is 0.5 a whole number?",
        watch="Answering yes. Note it: re-teach “whole numbers only”."),
]): p["guide"] = g
