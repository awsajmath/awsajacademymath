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
        dict(q=f'Share 20 into 5 equal groups. Is any left over? Circle.{choices(["Yes", "No"])}', a="No: 20 ÷ 5 = 4", slide="Share 20 into 5 equal groups. Is any left over?"),
    ],
    intro=dict(
        vocab=[("factor", "a whole number that divides exactly"), ("factor pair", "two factors that multiply to make the number"),
               ("product", "the answer to a multiplication")],
        svg=arrays(6, [(1, 6), (2, 3)], r=10, gap=28),
        rule="A factor divides a number exactly. Factors come in pairs: 2 × 3 = 6, so 2 and 3 are factors of 6.",
        stem="___ is a factor of ___ because ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Use the arrays of 6 counters. Find the factors of 6.",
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
        dict(prompt="Circle Yes or No: 4 is a factor of 12. Complete the sentence.",
             work=yes_no() + S("□ is a factor of □ because □ × □ = □."), a="Yes. 4 is a factor of 12 because 4 × 3 = 12.",
             notes="Partners say the stem. Then the ÷ stem: “4 is a factor of 12 because 12 ÷ 4 = 3.” Then: “4 is a factor of 12 because 12 is in the 4 times table.”"),
        dict(prompt="Majid says: “2.5 × 6 = 15, so 2.5 is a factor of 15.” Circle Yes or No. Explain.",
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
             work=S("Factors of 40:", "□ □ □ □", "□ □ □ □"), a="1 × 40, 2 × 20, 4 × 10, 5 × 8. Factors: 1, 2, 4, 5, 8, 10, 20, 40."),
        dict(stars=2, prompt="Amir says: “The number 11 does not have any factors.” Circle Yes or No. Explain.",
             work=yes_no() + lines(1), a="No. 11 has two factors: 1 and 11."),
        dict(stars=2, prompt="List the factors of 64 and of 48. Circle the number with more factors.", multistep=True,
             work=lines(2) + S("64 has □ factors. 48 has □ factors.") + choices([64, 48]),
             a="64: 1, 2, 4, 8, 16, 32, 64 (7). 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48 (10). 48 has more."),
        dict(stars=3, prompt="Maha says: “20, 30 and 40 are all factors of 10.” Explain the mistake.",
             work=lines(2), a="They are multiples of 10, not factors. The factors of 10 are 1, 2, 5 and 10."),
        dict(stars=3, prompt="Eman says: “My number is between 20 and 25. It has only two factors.” Find Eman's number.",
             work=S("Eman's number is □.") + lines(1), a="23 (factors 1 and 23)."),
    ],
    exit=[
        dict(wide=True, prompt="List all the factors of 32.",
             work=S("□ □ □ □ □ □"), a="1, 2, 4, 8, 16, 32"),
        dict(wide=True, prompt="Is 0.5 a factor of 11? Circle Yes or No. Explain.",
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
    "Check": """<h4>Prerequisite check</h4><ul><li>3 × 8 = 24.</li><li>A factor pair of 12: 3 × 4.</li><li>20 shared into 5 groups: none left.</li></ul>
<div class="dnm"><b>Gate:</b> if times tables for 2, 3, 4, 5, 6 and 10 are shaky, run the instructional assistant Pre-teach (10 counters → 1 × 10, 2 × 5) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>factor</b> = a whole number that divides exactly</li><li><b>factor pair</b> = two factors that make the number</li><li><b>product</b> = a multiplication answer</li></ul>
<h4>Routine</h4><p>Read it → build the array → say the factor pair → record → justify with the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Arrays of 6: 1 × 6 and 2 × 3, so 1, 2, 3, 6.</li><li>Factor bug for 18: 1, 2, 3 in order.</li><li>Rainbow for 24: stop when the pairs meet.</li></ol>
<h4>Watch for</h4><ul><li><b>Forgets 1 and the number:</b> “Does 1 × 18 = 18? Start every list with 1.”</li><li><b>Random order:</b> “Go 1, 2, 3, 4 … in order.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the next divisor to test. Partner B says yes or no and the partner. Swap.</p>
<h4>Watch for</h4><ul><li><b>5 written twice for 25:</b> “Write each factor once.”</li><li><b>2.5 is a factor of 15:</b> “Factors are whole numbers.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 4 a factor of 20: yes or no?” then “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: build the array, list factors in order, say the stem. Leave ★★★ (Maha, Eman) until listing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Factors of 32: 1, 2, 4, 8, 16, 32. Shows: a systematic list with 1 and 32.</li><li>0.5 is not a factor of 11. Shows: factors are whole numbers.</li></ul>
<h4>Show call</h4><p>Majid's list for 36 with 5 crossed out: “Why the cross on 5? Why stop after 6?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a factor of ___ because ___ × ___ = ___.” “The factors of ___ are ___.”</p><h4>Support</h4><p>Counters, squared paper, multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.")
for p, g in zip(L["prereq"], [
    _gd(point="Recall a times table fact.", say="“What is 3 × 8?”",
        ell="Frame: “3 times 8 is 24.” Choral, then partner.", tier2="Build 3 rows of 8 on squared paper and count.",
        watch="Saying 21 or 32. “Build 3 rows of 8. How many?”",
        stuck="Gate: if facts are slow, run the instructional assistant Pre-teach first."),
    _gd(point="Name one factor pair.", say="“Which two numbers multiply to make 12?”",
        ell="Teach “factor pair”. Frame: “___ times ___ is 12.”", tier2="12 counters: make equal rows.",
        watch="Giving an add pair (6 + 6). “Times, not plus: 2 × 6.”"),
    _gd(point="“Divides exactly” = none left over.", say="“Share 20 into 5 equal rows. Any left?”",
        ell="Gesture “none left” with empty hands.", tier2="Share 20 counters into 5 rows.",
        watch="Circling Yes. “Count each group: 4, none left. It divides exactly.”"),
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
        ell="Point to each arrow and read “1 times 18”.", tier2="Multiplication chart: find 18 down each column.",
        watch="Listing 4 because 4 is near 3. “18 ÷ 4: any left over?”"),
    _gd(point="Work in order. Stop when the pairs meet.", say="“The next factor is already on my list. I stop.”",
        student="“I know I have them all because the pairs meet.”",
        steps="1. Write 1 and 24 at the ends. 2. Test 2, 3, 4. 3. Write partners inside. 4. Stop at 6.",
        ell="Teach “meet”: bring two hands together.", tier2="Give the rainbow with the ends filled in.",
        watch="Going on to 12, 24 again. “Is 8 already on the list? Stop.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Fill blank partners: 2 × 10, 4 × 5.", say="“2 times what is 20?”",
        ell="Frame: “2 times 10 is 20.”", tier2="Use the 2 and 4 columns of the multiplication chart.",
        watch="Writing 3 × 7. “3 × 7 is 21, not 20. Is 3 a factor?”"),
    _gd(point="Square numbers: 5 × 5, write 5 once.", say="“Do we write 5 twice?”",
        ell="Teach “square number”: 5 rows of 5 is a square.", tier2="Build 5 rows of 5 counters.",
        watch="Writing 1, 5, 5, 25. “Each factor once: 1, 5, 25.”"),
    _gd(point="Justify a factor with the stem.", say="“How do you know 4 is a factor of 12?”",
        student="“4 is a factor of 12 because 4 × 3 = 12.”",
        ell="Stem strip on the desk. Choral, then partner.", tier2="Give the array of 12 as 3 rows of 4.",
        watch="Saying “12 is a factor of 4”. “The factor divides the number exactly: 12 ÷ 4 = 3.”"),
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
        ell="Read each box aloud: “2 times 6 is 12.”", tier2="Multiplication chart: the 2 and 3 columns.",
        watch="Listing only 2, 3, 4, 6. “Did you include 1 and 12?”"),
    _gd(point="Test each number: does it divide 30 exactly?",
        steps="1. Read a number. 2. Divide 30 by it. None left? 3. Circle if yes.",
        tell="“Test each one. Look out: 25 and 12 are close but do not work.”",
        ell="Frame: “5 is a factor of 30 because 5 × 6 = 30.”", tier2="Give 30 counters to test 4 and 12.",
        watch="Circling 60 (a multiple). “Is 60 bigger than 30? A factor is never bigger.”"),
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
        ell="Teach “more”: point to the longer list.", tier2="Do 48 only with a multiplication chart.",
        watch="Choosing 64 because it is bigger. “Count each list.”"),
    _gd(point="★★★ Factors divide a number exactly; multiples are in its times table.",
        steps="1. Does 20 divide 10 exactly? No. 2. So 20 is not a factor. 3. Say what they are: multiples.",
        tell="“A factor is never bigger than the number.”",
        ell="Gesture: factor = smaller (hands close), multiple = bigger (hands apart).", tier2="Show 10 counters: can you make rows of 20?",
        watch="Thinking factor and multiple mean the same. “5 is a factor of 20; 20 is a multiple of 5.”",
        reveals="Separates factor and multiple. Skip if overloaded."),
    _gd(point="★★★ Only two factors: test 21, 22, 23, 24.",
        steps="1. List 21 to 24. 2. Find a factor pair other than 1 × n. 3. The one left is Eman's number.",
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


# ---------- qw7 (27 Nov): new design: 4 warm-up boxes (earlier skills, at most G4), student line, an Introduce line on
# every note, landscape answer boxes (the yb25 upgrade used by the other G5 lessons) ----------
from defs._yb25 import up
up(L,
   warm4=[
       dict(q='<p class="big">4,000 + 300 + 6 =</p>', a="4,306", slide="4,000 + 300 + 6 = ___", strand="Place value", when="last term", calc=True),
       dict(q='<p class="big">5,316 + 2,450 =</p>', a="7,766", slide="5,316 + 2,450 = ___", strand="Add", when="last month", calc=True),
       dict(q='<p class="big">3 − 1⅛ =</p>', a="1⅞", slide="3 − 1⅛ = ___", strand="Fractions", when="last week", calc=True),
       dict(q=f'<p class="frame">1 L − 350 mL = {BOX} mL</p>', a="650 mL", slide="1 L − 350 mL = ___ mL", strand="Measurement", when="last term"),
   ],
   student_intro="In this lesson we will find all the factors of a number. We find the factor pairs in order.",
   strands=["place value", "add and subtract", "fractions", "measurement"],
   tier2="Read each box aloud. Allow a place value chart, fraction strips and a measuring pitcher picture.",
   learn_intro="In this part we learn 3 words: factor, factor pair and product.",
   prereq=["In this problem we recall a times table fact.", "In this problem we find a factor pair of 12.",
           "In this problem we share 20 into 5 equal groups."],
   ido=["In this problem we find the factors of 6 with arrays.", "In this problem we find the factor pairs of 18 in order.",
        "In this problem we find all the factors of 24 with a rainbow."],
   wedo=["In this problem we complete the factor pairs of 20.", "In this problem we find the factors of 25.",
         "In this problem we show that 4 is a factor of 12.", "In this problem we check what Majid says about 2.5."],
   youdo=["In this problem we read a factor pair from an array.", "In this problem we complete the factor pairs of 12.",
          "In this problem we circle the factors of 30.", "In this problem we find all the factors of 40.",
          "In this problem we check what Amir says about 11.", "In this problem we compare the factors of 64 and 48.",
          "In this problem we find Maha's mistake.", "In this problem we find Eman's number."],
   exit=["In this problem we list the factors of 32.", "In this problem we decide if 0.5 is a factor of 11."])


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
FP = lambda n: {"k": "factorpairs", "n": n}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda col, **k: {"k": "multchart", "col": col, **k}
_sup(L, {
    "prereq": [
        ([MC(8, hit=[3, 8]), AR(3, 8)], ["Make 3 rows of 8 counters.", "Count in 8s: 8, 16, 24."], ["Draw an array 3 rows of 8.", "Count the dots: 24."], "“3 × 8 is 3 equal groups of 8.”"),
        ([AR(3, 4), FP(12)], ["Take 12 counters.", "Make equal rows: 3 rows of 4.", "Say: 3 × 4 = 12."], ["Draw a rectangle of 12 squares: 3 by 4.", "The sides are a factor pair."], "“The rows and the columns are a factor pair of 12.”"),
        ([{"k": "equalgroups", "groups": 5, "each": 4, "total": 20, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}],
         ["Take 20 counters and 5 plates.", "Share one at a time: 4 on each plate.", "None left over."], ["Draw 5 circles.", "Put 4 dots in each: 20, none left."], "“None left over means it divides exactly.”"),
    ],
    "ido": [
        ([AR(2, 3), AR(1, 6), FP(6)], ["Take 6 counters.", "Make 1 row of 6. Then 2 rows of 3.", "Try 4 rows: it does not work."], ["Draw each rectangle on grid paper: 1 by 6, 2 by 3.", "Write the sides: 1, 6, 2, 3."], "“Every rectangle of 6 gives a factor pair. The sides are the factors.”"),
        ([FP(18), MC(18), AR(3, 6)], ["Take 18 counters.", "Try rows of 1, 2, 3, 4, 5, 6 in order.", "Keep the rows with none left over: 1, 2, 3, 6."], ["Draw the arrays 1 × 18, 2 × 9, 3 × 6.", "Write each pair on a factor bug."], "“We test in order, so we do not miss a pair.”"),
        ([FP(24), AR(4, 6)], ["Take 24 counters.", "Make arrays in order: 1, 2, 3, 4 rows.", "5 rows: no. 6 rows: we have it. Stop."], ["Write 1 to 24 in a line.", "Join each pair with an arc: 1-24, 2-12, 3-8, 4-6."], "“When the next factor is already in a pair, we have them all.”"),
    ],
    "wedo": [
        ([FP(20), AR(4, 5)], ["Take 20 counters.", "Make 2 rows: 10 in each. Make 4 rows: 5 in each.", "3 rows: 2 left over, so 3 is not a factor."], ["Draw arrays 2 × 10 and 4 × 5.", "List the sides: 1, 2, 4, 5, 10, 20."], "“A factor pair makes a full rectangle with none left.”"),
        ([FP(25), AR(5, 5)], ["Take 25 counters.", "Make 5 rows of 5: a square.", "Try 2, 3, 4 rows: each leaves some over."], ["Draw a 5 by 5 square.", "Both sides are 5: write 5 once."], "“5 × 5 is a square. 5 is one factor, written once.”"),
        ([AR(3, 4), MC(4, hit=[3, 4])], ["Take 12 counters.", "Share into 4 rows: 3 in each, none left."], ["Draw 4 rows of 3 dots.", "4 × 3 = 12, so 4 is a factor."], "“4 divides 12 exactly, so 4 is a factor of 12.”"),
        ([FP(15), AR(3, 5)], ["Take 15 counters.", "Try to make 2.5 rows: we cannot. Rows are whole.", "Make 3 rows of 5 and 1 row of 15."], ["Draw arrays 1 × 15 and 3 × 5.", "No array has 2.5 rows."], "“Factors are whole numbers: you cannot make half a row.”"),
    ],
    "youdo": [
        ([AR(2, 8), FP(16)], ["Make 2 rows of 8 counters.", "Count the rows: 2. Count in a row: 8."], ["Point to the rows, then the columns.", "Write 2 × 8 = 16."], "“The rows and columns are factors of 16.”"),
        ([FP(12), MC(12)], ["Take 12 counters.", "Make 2 rows (6 each), then 3 rows (4 each)."], ["Draw arrays 2 × 6 and 3 × 4.", "List: 1, 2, 3, 4, 6, 12."], "“Test 1, 2, 3 in order. The pairs meet at 3 and 4.”"),
        ([FP(30), {"k": "hundred", "window": [1, 30], "shade": [2, 3, 5, 15, 30]}], ["Take 30 counters.", "Try equal rows of each number: 5, 15, 25, 3 ...", "None left over? Circle it."], ["Draw an array for each number that works: 5 × 6, 2 × 15, 3 × 10.", "25, 4 and 12 leave counters over."], "“A factor shares 30 with none left over.”"),
        ([FP(40), AR(5, 8)], ["Take 40 counters.", "Make rows of 1, 2, 4, 5 in order.", "Write the other side each time: 40, 20, 10, 8."], ["Draw a factor rainbow: 1-40, 2-20, 4-10, 5-8.", "6 and 7 do not work. 8 is already there: stop."], "“Work in order and stop when the pairs meet.”"),
        ([AR(1, 11), FP(11)], ["Take 11 counters.", "Try 2, 3, 4, 5 rows: each leaves some over.", "1 row of 11 always works."], ["Draw 1 row of 11 dots.", "Write 1 × 11 = 11."], "“Every number has 1 and itself as factors.”"),
        ([FP(64), FP(48)], ["Use 48 counters: make arrays in order 1 to 6, then 8.", "Count the pairs: 5 pairs, so 10 factors.", "Do the same for 64: 3 full pairs and 8 × 8: 7 factors."], ["Draw a factor rainbow for each number.", "Count the factors in each rainbow."], "“A bigger number does not always have more factors. We count them.”"),
        ([FP(10), MC(10)], ["Take 10 counters.", "Can you make rows of 20? No: there are only 10.", "Make 2 rows of 5 and 1 row of 10."], ["Draw a number line 0 to 40 with jumps of 10: 10, 20, 30, 40 are multiples.", "Draw arrays 1 × 10 and 2 × 5: factors 1, 2, 5, 10."], "“Factors make the number. Multiples are in its times table.”"),
        ([{"k": "hundred", "window": [21, 30], "shade": [21, 22, 23, 24]}, AR(3, 7), FP(23)], ["Take 21, 22, 23 and 24 counters.", "Try equal rows for each.", "Only 23 makes just 1 row."], ["Draw an array for 21 (3 × 7), 22 (2 × 11), 24 (4 × 6).", "23 has only 1 × 23."], "“Only two factors means only one rectangle: 1 row.”"),
    ],
    "exit": [
        ([FP(32), AR(4, 8)], ["Take 32 counters.", "Make rows of 1, 2, 4 in order.", "3, 5, 6, 7 leave some over. 8 is already there: stop."], ["Draw a factor rainbow: 1-32, 2-16, 4-8.", "List: 1, 2, 4, 8, 16, 32."], "“In order, and stop when the pairs meet.”"),
        ([FP(11), AR(1, 11)], ["Take 11 counters.", "Try half a row: we cannot.", "Only 1 row of 11 works."], ["Draw 1 row of 11 dots.", "Factors: 1 and 11, whole numbers only."], "“Factors are whole numbers. 0.5 is not.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we put 4,000, 300 and 6 together.", ["Write 4 thousands.", "Write 3 hundreds.", "0 tens, 6 ones: 4,306."],
       "Each part goes in its own column. There are no tens, so a 0 holds the tens place.", "Frame: “4,000 plus 300 plus 6 is ___.”", "Place value chart with counters.",
       "Writing 4,036 or 436. Response: “How many tens? Write 0 to hold the place.”",
       [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4306}],
       (["Put 4 thousands, 3 hundreds and 6 ones counters on a chart.", "Read the chart: 4,306."], ["Draw the chart. Write 4, 3, 0, 6 in the columns."], "“No tens: the 0 keeps each digit in its place.”")),
    _W("In this box we add 5,316 and 2,450.", ["Add the ones: 6.", "Add the tens: 1 + 5 = 6.", "Hundreds: 3 + 4 = 7. Thousands: 5 + 2 = 7."],
       "We add the same place values: ones with ones, tens with tens.", "Frame: “5,316 plus 2,450 is ___.”", "Column method mat with the place value headers.",
       "Writing 7,866 or columns not lined up. Response: “Line up the ones first.”",
       [{"k": "column", "op": "+", "a": "5,316", "b": "2,450"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5316}],
       (["Make 5,316 and 2,450 with place value counters.", "Put the same columns together and count."], ["Draw a bar of 5,316 and a bar of 2,450 end to end.", "Add column by column."], "“Ones with ones, tens with tens.”")),
    _W("In this box we subtract 1 and 1 eighth from 3.", ["Take 1 whole from 3: 2.", "Take 1 eighth from 1 whole: 7 eighths left.", "Answer: 1 and 7 eighths."],
       "One whole is 8 eighths, so we can take 1 eighth from it.", "Frame: “3 take away 1 and 1 eighth is ___.”", "Fraction strips in eighths.",
       "Writing 2 1 eighth (adding) or 2 7 eighths. Response: “Take away the whole first. Then the eighth.”",
       [{"k": "fractionbar", "den": 8, "shaded": 24, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 8, "jumps": [[3, 2, "− 1"], [2, 1.875, "− 1 eighth"]]}],
       (["Lay out 3 whole strips.", "Take 1 whole away.", "Cut 1 strip into 8 eighths and take 1 away: 1 whole and 7 eighths."], ["Draw 3 bars. Cross out 1 bar.", "Cut the next bar into 8. Cross out 1 part."], "“1 whole is 8 eighths. Take 1: 7 eighths are left.”")),
    _W("In this box we subtract 350 mL from 1 L.", ["1 L = 1,000 mL.", "1,000 − 350 = 650.", "Write 650 mL."],
       "We change liters to milliliters so both amounts use the same unit.", "Frame: “1 liter minus 350 milliliters is ___ milliliters.”", "A measuring pitcher to 1,000 mL.",
       "Writing 750 or 0.65. Response: “1 liter is 1,000 mL. Count on from 350 to 1,000.”",
       [{"k": "jug", "value": 650, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 300, "to": 1000, "step": 50, "jumps": [[350, 400, "50"], [400, 1000, "600"]]}],
       (["Fill a pitcher to 1,000 mL.", "Pour out 350 mL.", "Read the pitcher: 650 mL."], ["Number line 350 to 1,000.", "Jump 50 to 400, then 600 to 1,000: 650."], "“Same unit first: 1 L is 1,000 mL.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# factorpairs array multchart hundred (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4306}, {"k": "arrowcards", "n": "4306"}, {"k": "numberline", "open": True, "from": 4000, "to": 4300, "jumps": [[4000, 4300, "+300"]]}],
        [{"k": "column", "op": "+", "a": "5,316", "b": "2,450"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5316}, {"k": "base10", "a": 5316, "b": 2450, "op": "+"}],
        [{"k": "fractionbar", "den": 8, "shaded": 24, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 8, "jumps": [[3, 2, "− 1"], [2, 1.875, "− 1 eighth"]]}, {"k": "fractionstrips", "dens": [1, 8]}],
        [{"k": "jug", "value": 650, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 300, "to": 1000, "step": 50, "jumps": [[350, 400, "50"], [400, 1000, "600"]]}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}],
    ],
    "prereq": [
        [{"k": "factorpairs", "n": 24}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [3, 8]}],
        [{"k": "factorpairs", "n": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "barbuilder", "story": "Share 20 into 5 equal groups. Is any left over? Circle. Yes No", "target": {"mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}],
    ],
    "ido": [
        [{"k": "factorpairs", "n": 6}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
        [{"k": "factorpairs", "n": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 18}],
        [{"k": "factorpairs", "n": 24}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
    ],
    "wedo": [
        [{"k": "factorpairs", "n": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [4, 5]}],
        [{"k": "factorpairs", "n": 25}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [5, 5]}],
        [{"k": "factorpairs", "n": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "factorpairs", "n": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
    ],
    "youdo": [
        [{"k": "factorpairs", "n": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [2, 8]}],
        [{"k": "factorpairs", "n": 12}, {"k": "multchart", "col": 12}, {"k": "hundred", "start": 1, "end": 100, "multiples": 12}],
        [{"k": "factorpairs", "n": 30}, {"k": "hundred", "window": [1, 30], "shade": [2, 3, 5, 15, 30]}],
        [{"k": "factorpairs", "n": 40}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [5, 8]}],
        [{"k": "factorpairs", "n": 11}, {"k": "array", "rows": 1, "cols": 11, "showTotal": True}, {"k": "multchart", "col": 11, "hit": [1, 11]}],
        [{"k": "factorpairs", "n": 64}, {"k": "factorpairs", "n": 48}],
        [{"k": "factorpairs", "n": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "start": 1, "end": 100, "multiples": 10}],
        [{"k": "factorpairs", "n": 23}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [3, 7]}],
    ],
    "exit": [
        [{"k": "factorpairs", "n": 32}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [4, 8]}],
        [{"k": "factorpairs", "n": 11}, {"k": "array", "rows": 1, "cols": 11, "showTotal": True}, {"k": "multchart", "col": 11, "hit": [1, 11]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4306}, {"k": "numberline", "open": True, "from": 4000, "to": 4300, "jumps": [[4000, 4300, "+300"]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5316}, {"k": "column", "op": "+", "a": "5,316", "b": "2,450"}),
        ({"k": "fractionstrips", "dens": [1, 8]}, {"k": "fractionbar", "den": 8, "shaded": 24, "bars": 3}),
        ({"k": "jug", "value": 650, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 300, "to": 1000, "step": 50, "jumps": [[350, 400, "50"], [400, 1000, "600"]]}),
    ],
    "prereq": [
        ({"k": "counters", "n": 24, "rows": 8}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "sharemat", "total": 20, "groups": 5, "mode": "share"}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "counters", "n": 6, "rows": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "counters", "n": 18, "rows": 6}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 24, "rows": 6}, {"k": "factorpairs", "n": 24}),
    ],
    "wedo": [
        ({"k": "counters", "n": 20, "rows": 5}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "counters", "n": 25, "rows": 5}, {"k": "factorpairs", "n": 25}),
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 15, "rows": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "counters", "n": 16, "rows": 8}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}),
        ({"k": "factorpairs", "n": 12}, {"k": "multchart", "col": 12}),
        ({"k": "factorpairs", "n": 30}, {"k": "hundred", "window": [1, 30], "shade": [2, 3, 5, 15, 30]}),
        ({"k": "counters", "n": 40, "rows": 8}, {"k": "factorpairs", "n": 40}),
        ({"k": "counters", "n": 11, "rows": 11}, {"k": "array", "rows": 1, "cols": 11, "showTotal": True}),
        ({"k": "factorpairs", "n": 64}, {"k": "factorpairs", "n": 48}),
        ({"k": "factorpairs", "n": 10}, {"k": "multchart", "col": 10}),
        ({"k": "counters", "n": 21, "rows": 7}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}),
    ],
    "exit": [
        ({"k": "counters", "n": 32, "rows": 8}, {"k": "factorpairs", "n": 32}),
        ({"k": "counters", "n": 11, "rows": 11}, {"k": "array", "rows": 1, "cols": 11, "showTotal": True}),
    ],
})
