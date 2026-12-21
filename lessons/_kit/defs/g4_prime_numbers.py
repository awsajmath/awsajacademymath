"""G4 · Prime numbers.
Sources: WRM Y5 Autumn Block 3 (Multiplication and division A) Step 5 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: dot arrays (one
rectangle per factor pair, so a prime makes only 1 row), a factor table, number cards and part of a hundred square."""
from lessons import BOX, SBOX, choices, yes_no, _gd
from defs._g4_problems import S
from defs._w10_g4g5 import grid100, arrays
from defs._w09_g3g4 import table, row, col
from defs._g4_fractions_b import cards2

A = lambda n, pairs, gap=26: arrays(n, pairs, r=9, gap=gap, fs=24)
FT = lambda rows: table(["Number", "Factors", "Prime?"], rows, [100, 200, 100], rh=56, fs=26)
P20 = {2, 3, 5, 7, 11, 13, 17, 19}


def numcards(nums, fs=30):
    import svg as _s
    from defs._w09_g3g4 import _t
    body, x = "", 4
    for n in nums:
        w = len(n) * fs * 0.62 + 34
        body += f'<rect x="{x}" y="4" width="{w:.0f}" height="64" rx="10" fill="#eef5fc" stroke="#555" stroke-width="2"/>' + _t(x + w / 2, 47, n, fs)
        x += w + 16
    return _s._svg(round(x - 12), 72, body)


L = dict(
    id="G4_Prime_numbers", warm_h=30, check_h=46,
    tools=["hundred", "counters", "multchart", "grid"],
    grade="Grade 4",
    title="Prime numbers",
    ican="I can tell if a number is prime by finding its factors.",
    ccss="4.OA.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 5",
    warm_domains=["Place value", "Measure", "Add", "Money"],
    warm=[
        dict(low=dict(q=f'Round 6,850 to the nearest thousand.<p class="big">{SBOX}</p>', a="7,000", slide="Round 6,850 to the nearest thousand. ___"),
             high=dict(q=f'Round 749,600 to the nearest 100,000.<p class="big">{SBOX}</p>', a="700,000", slide="Round 749,600 to the nearest 100,000. ___")),
        dict(low=dict(q=f'A rectangle is 4 cm by 5 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="18 cm", slide="A rectangle is 4 cm by 5 cm. Perimeter = ___ cm"),
             high=dict(q=f'A fence goes around a garden 12 m by 8 m. How long is the fence?<p class="big">{SBOX} m</p>', a="40 m", slide="A fence goes around a garden 12 m by 8 m. How long is the fence? ___ m")),
        dict(low=dict(q=f'<p class="big">345 + 128 = {SBOX}</p>', a="473", slide="345 + 128 = ___"),
             high=dict(q=f'<p class="big">4,672 + 2,859 = {SBOX}</p>', a="7,531", slide="4,672 + 2,859 = ___")),
        dict(low=dict(q=f'3 quarters + 2 nickels =<p class="big">{SBOX}¢</p>', a="85¢", slide="3 quarters + 2 nickels = ___¢"),
             high=dict(q=f'Pay $1 for a 45¢ juice. How much change?<p class="big">{SBOX}¢</p>', a="55¢", slide="Pay $1 for a 45¢ juice. How much change? ___¢")),
    ],
    prereq=[
        dict(q=f'How many factors does 1 have?{choices(["0", "1", "2"])}', a="1 (just 1)", slide="How many factors does 1 have?"),
        dict(q=f'List the factors of 9.<p class="frame">{SBOX} {SBOX} {SBOX}</p>', a="1, 3, 9", slide="Write the factors of 9."),
        dict(q=f'List the factors of 17.<p class="frame">{SBOX} {SBOX}</p>', a="1, 17", slide="Write the factors of 17."),
    ],
    intro=dict(
        vocab=[("prime number", "exactly 2 factors: 1 and itself"), ("composite number", "more than 2 factors"),
               ("factor", "divides with no remainder")],
        svg=row(A(5, [(1, 5)]), A(6, [(1, 6), (2, 3)]), gap=60),
        rule="A prime number has exactly two factors: 1 and itself. 1 is not prime. 2 is the only even prime.",
        stem="The only factors of ___ are 1 and ___, so ___ is a prime number.",
    ),
    ido=[
        dict(prompt="Is 5 a prime number?", svg=A(5, [(1, 5)]), work=S("Factors: □ and □") + yes_no(), a="Factors 1 and 5. Yes, 5 is prime.",
             notes="DO: Make arrays with 5 counters. Only 1 row of 5 works. SAY: 'The only factors of 5 are 1 and 5, so 5 is a prime number.' DEFINE: 'Exactly two factors: prime.'"),
        dict(prompt="Is 6 a prime number?", svg=A(6, [(1, 6), (2, 3)]), work=S("Factors: □ □ □ □") + yes_no(), a="Factors 1, 2, 3, 6. No: 6 is composite.",
             notes="SAY: '1 row of 6. 2 rows of 3. Two arrays.' List the factors: 1, 2, 3, 6. 'More than two factors: composite, not prime.'"),
        dict(prompt="Is 1 a prime number?", svg=A(1, [(1, 1)]), work=S("1 has □ factor.") + yes_no(), a="No. 1 has only one factor.",
             notes="ASK: 'What are the factors of 1?' (Just 1.) SAY: 'Prime numbers have exactly TWO factors. 1 has one factor, so 1 is not prime.'"),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=FT([["9", "", ""], ["11", "", ""], ["14", "", ""]]),
             a="9: 1, 3, 9 (No) · 11: 1, 11 (Yes) · 14: 1, 2, 7, 14 (No)",
             notes="Partner A lists the factor pairs out loud; partner B writes them. ASK each time: 'Exactly two factors?' Remember 3 × 3 = 9: 3 is written once."),
        dict(prompt="Circle the prime numbers up to 20.", svg=grid100(20, cols=5, cell=56, fs=26, write=True), a="2, 3, 5, 7, 11, 13, 17, 19",
             notes="Work through together: cross 1 (one factor). Circle 2 (the only even prime). Cross the other even numbers. Test 9 and 15: 3 × 3, 3 × 5. Circle the rest."),
        dict(prompt="None of these are prime. Explain why.", svg=numcards(["126", "175", "2,378", "777"]),
             work=f'<p class="frame">126 and 2,378 are {BOX}. 175 ends in {BOX}. 777 is a multiple of {BOX}.</p>', a="126 and 2,378 are even (÷ 2). 175 ends in 5 (÷ 5). 777: 7 + 7 + 7 = 21, so ÷ 3 (7 is also right: 7 × 111).",
             notes="SAY: 'Big numbers: look for a quick factor.' Even means 2 is a factor. Ends in 0 or 5 means 5 is a factor. Digit sum divisible by 3 means 3 is a factor."),
        dict(prompt="Mo says, “Prime numbers are always odd.” Circle Agree or Disagree.", svg=A(2, [(1, 2)]),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">{BOX} is prime and even.</p>', a="Disagree. 2 is prime (factors 1 and 2) and even.",
             notes="ASK: 'What are the factors of 2?' (1 and 2: exactly two.) 'So 2 is prime, and 2 is even.' SAY: '2 is the only even prime.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Is 7 a prime number?", svg=A(7, [(1, 7)]), work=S("Factors: □ and □") + yes_no(), a="1 and 7. Yes, 7 is prime."),
        dict(stars=1, prompt="Is 14 a prime number?", svg=col(A(14, [(1, 14)], gap=22), A(14, [(2, 7)], gap=26), gap=6), work=S("Factors: □ □ □ □") + yes_no(), a="1, 2, 7, 14. No, 14 is composite."),
        dict(stars=1, prompt="Complete the table.", svg=FT([["5", "1 and 5", "Yes"], ["12", "", ""], ["19", "", ""]]),
             a="12: 1, 2, 3, 4, 6, 12 (No) · 19: 1, 19 (Yes)"),
        dict(stars=2, prompt="Write the factors of 25. Is 25 prime?", work=S("Factors: □ □ □") + yes_no(), a="No. 1, 5, 25: three factors."),
        dict(stars=2, prompt="These are prime numbers in order. Complete them.", svg=col(numcards(["7", "11", "13", "?", "19"], fs=34), numcards(["37", "31", "29", "?", "19"], fs=34), gap=16),
             a="17 and 23"),
        dict(stars=2, prompt="Circle all the prime numbers.", svg=grid100(80, start=51, cell=48, fs=21, write=True), a="53, 59, 61, 67, 71, 73, 79"),
        dict(stars=3, prompt="Talal's number is prime. It is between 10 and 39. It is 1 more than a multiple of 6. It is 3 less than a multiple of 10. What is it?",
             work=S("Talal's number is □"), a="37 (36 + 1, 40 − 3)"),
        dict(stars=3, prompt="Khadija's number is prime. It is 1 more than a multiple of 11 and 1 less than a factor of 48. What is it?",
             work=S("Khadija's number is □"), a="23 (22 + 1, and 24 is a factor of 48)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the factors of 15. Is 15 prime?", work=S("Factors: □ □ □ □") + yes_no(), a="No. 1, 3, 5, 15: four factors, so composite."),
        dict(wide=True, prompt="Circle the only even prime number.", work=choices(["2", "4", "10"]), a="2 (factors 1 and 2)"),
    ],
)

# ---------- Guide D (Y5 Aut B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 5 · Prime numbers"
L["guide_url"] = "https://drive.google.com/file/d/1UMNKUp4U3swhs3FHgr9MK0dxFmUXnmTX/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A prime number has exactly two factors, 1 and itself; a number with more than two factors is composite: “The only factors of ___ are 1 and ___, so ___ is a prime number.”</p>
<div class="dnm"><b>Do not miss:</b> EXACTLY two factors. 1 is not prime (one factor). 2 is prime and even.</div>
<h4>Key model</h4><p>Dot arrays: a prime makes only one rectangle (1 row).</p>
<h4>Avoid</h4><p>Prime factors and factor trees (later). Guessing by “odd”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, measure, add, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 has one factor.</li><li>List the factors of 9 and 17.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot list factors in pairs, stay here. Build arrays with counters for 6, 9 and 12 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>prime number</b> = exactly 2 factors</li><li><b>composite number</b> = more than 2 factors</li><li><b>factor</b> = divides with no remainder</li></ul>
<h4>Teacher words</h4><ul><li>“How many different arrays can you make?”</li><li>“How many factors does it have? Exactly two?”</li><li>“Is there a quick factor: even, ends in 5, digit sum?”</li></ul>
<h4>Routine</h4><p>Build or list factor pairs, count the factors, decide prime or composite, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5: one array, factors 1 and 5: prime.</li><li>6: two arrays, four factors: composite.</li><li>1: one factor: not prime.</li></ol>
<h4>Watch for</h4><ul><li><b>“1 is prime”:</b> “How many factors does 1 have? Prime needs exactly two.”</li><li><b>Odd = prime:</b> “9 is odd. Factors 1, 3, 9.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the factor pairs; partner B writes; both decide prime or composite.</p>
<h4>Watch for</h4><ul><li><b>Mo (primes are odd):</b> “What about 2?”</li><li><b>Big numbers:</b> look for 2, 5 or 3 as a quick factor.</li></ul>
<h4>If stuck</h4><p>Counters and a multiplication chart to find pairs.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: list factors, count them, decide. Leave the ★★★ riddles until factor listing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>15: 1, 3, 5, 15: composite. Shows: counts factors to classify.</li><li>2. Shows: knows the only even prime.</li></ul>
<h4>Show call</h4><p>“Is 1 a prime number?” (No: only one factor.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The only factors of ___ are 1 and ___, so ___ is a prime number.” “___ has more than two factors, so it is composite.”</p><h4>Support</h4><p>Counters, a hundred square and a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins for the money row.")
L["learn_guide"] = _gd(point="Prime = exactly 2 factors. Composite = more than 2.",
                       ell="Pre-teach 3 words: prime, composite, factor. Hold up 2 fingers for “exactly two”.",
                       student="“The only factors of ___ are 1 and ___, so ___ is a prime number.” Rehearse: choral, partner, alone.",
                       tier2="Build arrays with counters before listing factors.")
for p, g in zip(L["prereq"], [
    _gd(point="1 has exactly one factor.", say="“1 × 1 = 1. Any other?”",
        ell="Frame: “1 has ___ factor.”", tier2="Forced choice from 0, 1, 2.",
        watch="Saying 2 (1 and 1). Response: “1 and 1 is the same factor. Write it once.”",
        stuck="Gate: if factor pairs are not secure, build arrays for 6, 9, 12 first."),
    _gd(point="List factors in pairs.", say="“1 × 9, 3 × 3.”",
        ell="Frame: “___ times ___ is 9.”", tier2="Use 9 counters to make arrays.",
        watch="Writing 3 twice. Response: “3 × 3 uses the same factor. Write it once.”"),
    _gd(point="Some numbers have only 1 and itself.", say="“Try 2, 3, 4… Do any divide 17?”",
        ell="Frame: “The factors of 17 are ___ and ___.”", tier2="Try 17 counters in rows of 2, 3, 4.",
        watch="Writing 1, 7, 17. Response: “Does 7 go into 17 exactly? Check 7 × 2.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="A prime makes only one array.", say="“How many different arrays can you make?”",
        student="“The only factors of 5 are 1 and 5, so 5 is a prime number.”",
        ell="Hold up 2 fingers: “exactly two factors”.", tier2="Give 5 counters to try 2 rows.",
        steps="1. Make arrays. 2. Only 1 × 5 works. 3. Factors 1, 5. 4. Two factors: prime.",
        watch="Counting the dots (5) as the number of factors. Response: “Count the factor pairs, not the dots.”"),
    _gd(point="More than two factors: composite.", say="“1 row of 6. 2 rows of 3.”",
        student="“6 has more than two factors, so it is composite.”",
        ell="Pre-teach composite: “more than 2 factors”.", tier2="Give 6 counters to make 2 rows.",
        steps="1. Make arrays: 1 × 6, 2 × 3. 2. List 1, 2, 3, 6. 3. Four factors: composite.",
        watch="Listing only 1 and 6. Response: “Can you make 2 rows?”"),
    _gd(point="1 is not prime.", say="“How many factors does 1 have?”",
        student="“1 has only one factor, so it is not prime.”",
        ell="Frame: “1 is not prime because ___.”", tier2="One counter: one array only.",
        watch="Saying 1 is prime. Response: “Prime needs exactly TWO factors.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Use a table to classify.", say="“Say the factor pairs out loud.”", student="“11 has exactly two factors, so it is prime.”",
        ell="Partner A says the pairs, partner B writes.", tier2="Use a multiplication chart to find pairs.",
        watch="Calling 9 prime because it is odd. Response: “3 × 3 = 9. So 3 is a factor.”"),
    _gd(point="Find all the primes to 20.", say="“Cross out 1. Circle 2. Cross out the other even numbers.”", student="“The primes to 20 are 2, 3, 5, 7, 11, 13, 17, 19.”",
        ell="Pre-teach “circle” and “cross out” with gestures.", tier2="Work one row at a time.",
        watch="Circling 9 or 15. Response: “Does 3 divide it?”"),
    _gd(point="Quick factors prove a big number is not prime.", say="“Is there a quick factor?”", student="“126 is even, so 2 is a factor.”",
        ell="Frame: “___ is not prime because ___ is a factor.”", tier2="Give the divisibility clues card: 2, 5, 3.",
        watch="Thinking big numbers are hard to check. Response: “Look at the last digit first.”"),
    _gd(point="2 is prime and even (Mo).", say="“What are the factors of 2?”", student="“I disagree. 2 is prime and even.”",
        ell="Thumbs up or down. Frame: “I disagree because ___.”", tier2="Two counters: one array.",
        watch="Agreeing with Mo. Response: “Factors of 2: 1 and 2. Exactly two.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="One array: prime.",
        steps="1. Look at the arrays. 2. Write the factors. 3. Count them. 4. Two? Prime.",
        tell="“Count the factors, not the dots.”", ell="Frame: “The only factors of 7 are ___ and ___.”",
        tier2="Give 7 counters.", watch="Writing 7 factors. Response: “Count the arrays: 1 × 7 gives 1 and 7.”"),
    _gd(point="Two arrays: composite.",
        steps="1. Read each array: 1 × 14, 2 × 7. 2. List 1, 2, 7, 14. 3. More than two: not prime.",
        tell="“Each array gives two factors.”", ell="Frame: “14 has ___ factors, so it is composite.”",
        tier2="Use a multiplication chart.", watch="Listing 1 and 14 only. Response: “Look at the second array.”"),
    _gd(point="Classify in a table.",
        steps="1. List factor pairs. 2. Count factors. 3. Write Yes or No.",
        tell="“Look at the first row as an example.”", ell="Frame: “12 is not prime because ___.”",
        tier2="Multiplication chart open.", watch="Missing 4 and 3 for 12. Response: “Try 2, 3, 4 in turn.”"),
    _gd(point="★★ Square numbers are not prime.",
        steps="1. 1 × 25. 2. 5 × 5. 3. Factors 1, 5, 25. 4. Three factors: not prime.",
        tell="“Odd is not the same as prime.”", ell="Frame: “25 is not prime because ___.”",
        tier2="Give 25 counters to make a square.", watch="Saying prime because it is odd. Response: “Does 5 divide 25?”"),
    _gd(point="★★ Consecutive primes.",
        steps="1. Count on from 13: 14, 15, 16, 17. 2. Test each. 3. 17 is prime.",
        tell="“Consecutive primes: the next prime, no skipping.”", ell="Pre-teach “consecutive” = next in order.",
        tier2="Use a hundred square with primes ringed.", watch="Writing 15. Response: “3 × 5 = 15. Not prime.”"),
    _gd(point="★★ Find primes from 51 to 80.",
        steps="1. Cross even numbers. 2. Cross numbers ending in 5. 3. Test digit sums for 3. 4. Check 7s: 63, 77.",
        tell="“Check 3 and 7 too, not only even.”", ell="Frame: “___ is prime because ___.”",
        tier2="Divisibility clue card.", watch="Circling 51 or 57. Response: “Digit sum 6 or 12: divisible by 3.”"),
    _gd(point="★★★ Use clues to find a prime.", student="“37 is 36 + 1 and 40 − 3.”",
        steps="1. List primes 11 to 37. 2. Keep 1 more than 6s: 13, 19, 31, 37. 3. Check 3 less than 10s: 37.",
        tell="“Use one clue at a time and cross out.”", ell="Pre-teach “multiple of 6”.",
        tier2="Give the primes list to tick.", watch="Stopping at 13. Response: “Check the last clue: 13 + 3 = 16.”",
        reveals="Combines primes with multiples."),
    _gd(point="★★★ Two clues: multiples and factors.", student="“23 is 22 + 1 and 23 + 1 = 24, a factor of 48.”",
        steps="1. Factors of 48 minus 1: 1, 2, 3, 5, 7, 11, 15, 23, 47. 2. Which is 1 more than a multiple of 11? 3. 23.",
        tell="“List the factors of 48 first.”", ell="Frame: “It is ___ because ___.”",
        tier2="Give the factors of 48 written out.", watch="Choosing 12 (not prime). Response: “Check: is it prime?”",
        reveals="Reasons with factors, multiples and primes together."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count factors to classify.", ell="Frame: “15 is not prime because ___.”",
        tier2="Allow counters.", watch="Saying prime because odd. Response: “3 × 5 = 15.”",
        reveals="Lists 1, 3, 5, 15 and says composite."),
    _gd(point="2 is the only even prime.", ell="Read the prompt aloud.",
        tier2="Forced choice.", watch="Choosing 4 or 10. Response: “Factors of 4: 1, 2, 4.”",
        reveals="Knows even ≠ never prime."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money (no US
# money in the warm-up), test formats (true or false), grid paper beside the multi-step puzzles, landscape boxes.
from defs._yb25 import up, tf_rows
L["youdo"][2] = dict(stars=1, wide=True, prompt="Circle True or False.",
                     work=tf_rows("13 is a prime number.", "21 is a prime number.", "2 is a prime number."),
                     a="True (1, 13), False (1, 3, 7, 21), True (1, 2)",
                     guide=_gd(point="★ True or false: a prime number has exactly 2 factors, 1 and itself.",
                               steps="1. List the factors of each number. 2. Count them. 3. Exactly 2 factors: True. More: False.",
                               tell="“Count the factors. Is it exactly 2?”", ell="Frame: “___ is prime because its factors are 1 and ___.”",
                               tier2="Counters: try to make equal rows. Only 1 row means prime.",
                               watch="Circling True for 21 because it is odd. Response: “Odd is not the same as prime. Try 3.”"))
up(L,
   warm4=[
       dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Complete.<p class="frame">3,600 = {BOX} hundreds</p>', a="36", slide="3,600 = ___ hundreds", strand="Place value", when="last week"),
       dict(q='<p class="big">527 + 346 =</p>', a="873", slide="527 + 346 = ___", strand="Add", when="last month", calc=True),
       dict(q=f'Complete.<p class="frame">1 kg = {BOX} g</p>', a="1,000 g", slide="1 kg = ___ g", strand="Measurement", when="last term"),
   ],
   student_intro="In this lesson we will find prime numbers. A prime number has exactly 2 factors.",
   strands=["multiply facts", "place value", "add", "measurement"],
   tier2="Read each box aloud. Allow a multiplication chart, grid paper and a 1 kg mass.",
   learn_intro="In this part we learn 3 words: prime number, composite number and factor.",
   prereq=["In this problem we count the factors of 1.", "In this problem we list the factors of 9.",
           "In this problem we list the factors of 17."],
   ido=["In this problem we check if 5 is prime.", "In this problem we check if 6 is prime.", "In this problem we check if 1 is prime."],
   wedo=["In this problem we complete a table of factors.", "In this problem we circle the prime numbers up to 20.",
         "In this problem we explain why big numbers are not prime.", "In this problem we check what Mo says."],
   youdo=["In this problem we check if 7 is prime.", "In this problem we check if 14 is prime.",
          "In this problem we decide true or false.", "In this problem we explain if 25 is prime.",
          "In this problem we complete prime numbers in order.", "In this problem we circle the prime numbers.",
          "In this problem we find Talal's number.", "In this problem we find Khadija's number."],
   exit=["In this problem we check if 15 is prime.", "In this problem we find the only even prime number."])
L["youdo"][6]["work"] = True    # multi-step puzzles: grid paper beside them
L["youdo"][7]["work"] = True
# factor lists in rows of 2 boxes (a row of 4 landscape boxes runs past a half-width cell)
from defs._yb25 import boxes
L["prereq"][1]["q"] = "Write the factors of 9." + boxes(3)
L["prereq"][2]["q"] = "Write the factors of 17." + boxes(2)
for p, n in ((L["ido"][0], 2), (L["ido"][1], 4), (L["youdo"][0], 2), (L["youdo"][1], 4), (L["youdo"][3], 3), (L["exit"][0], 4)):
    p["work"] = boxes(n, "Factors: ") + yes_no()
for p in (L["youdo"][6], L["youdo"][7]):
    p["multistep"] = True       # render_sheet2._cell clears work=True before its multi-step test


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g


def _pr(p, n, rows_cols, concrete_extra=""):
    """support for an 'is n prime?' problem: counters in rows, arrays for each factor pair."""
    pairs = ", ".join(f"{r} × {c}" for r, c in rows_cols)
    t = [{"k": "counters", "n": n, "rows": rows_cols[-1][1], "label": f"{n} counters"}] + \
        [{"k": "array", "rows": r, "cols": c, "showTotal": True} for r, c in rows_cols[:2]]
    _sup(p, t,
         [f"1. Give {n} counters.", f"2. Try to put them in equal rows: 1 row, 2 rows, 3 rows ...",
          f"3. Keep each way that works: {pairs}.", "4. Count the factors. Exactly 2: prime. More than 2: composite."],
         [f"1. Draw a dot array for each way: {pairs}.", "2. Write the 2 numbers of each array as factors.",
          "3. Count the different factors."],
         "“Each array gives a factor pair. A prime number makes only 1 array: 1 row.”" + concrete_extra)


_pr(L["prereq"][0], 1, [(1, 1)])
_sup(L["prereq"][1], [{"k": "array", "rows": 1, "cols": 9}, {"k": "array", "rows": 3, "cols": 3}, {"k": "multchart", "col": 3}],
     ["1. Give 9 counters.", "2. Make 1 row of 9. Then try 2 rows, 3 rows.", "3. 3 rows of 3 works. 2 rows does not."],
     ["1. Draw 1 × 9 and 3 × 3 as dot arrays.", "2. Write each factor once: 1, 3, 9."],
     "“3 × 3 uses the factor 3 twice. We write it once.”")
_pr(L["prereq"][2], 17, [(1, 17)])
_pr(L["ido"][0], 5, [(1, 5)])
_pr(L["ido"][1], 6, [(1, 6), (2, 3)])
_pr(L["ido"][2], 1, [(1, 1)])
_sup(L["wedo"][0], [{"k": "array", "rows": 3, "cols": 3}, {"k": "array", "rows": 1, "cols": 11}, {"k": "array", "rows": 2, "cols": 7},
                    {"k": "multchart", "col": 7}],
     ["1. Give 9, then 11, then 14 counters.", "2. Make every equal-row array you can.", "3. Write the factors in the table.",
      "4. Exactly 2 factors: write Yes."],
     ["1. Draw dot arrays: 3 × 3; 1 × 11; 1 × 14 and 2 × 7.", "2. Count the factors for each number."],
     "“11 makes only 1 array, so it has exactly 2 factors: 1 and 11.”")
_sup(L["wedo"][1], [{"k": "hundred", "start": 1, "end": 100, "window": [1, 20], "shade": [2, 3, 5, 7, 11, 13, 17, 19]},
                    {"k": "counters", "n": 9, "rows": 3}],
     ["1. Cross out 1: it has 1 factor.", "2. Circle 2. Cross out the other even numbers: 2 is a factor.",
      "3. Make 9 and 15 with counters in 3 rows: they are not prime.", "4. Circle the numbers left."],
     ["1. Color the multiples of 2 (not 2) on the hundred square.", "2. Color the multiples of 3 (not 3).",
      "3. The numbers not colored (not 1) are prime."],
     "“A crossed out number has another factor, so it has more than 2 factors.”")
_sup(L["wedo"][2], [{"k": "column", "op": "÷", "a": 126, "b": 2}, {"k": "column", "op": "÷", "a": 175, "b": 5},
                    {"k": "column", "op": "÷", "a": 777, "b": 3}],
     ["1. Look at the ones digit of each card.", "2. Even: 2 is a factor. Ends in 5: 5 is a factor.",
      "3. 777: add the digits, 7 + 7 + 7 = 21. 21 is in the 3 times table, so 3 is a factor."],
     ["1. Show 126 ÷ 2 = 63 in the column method: no remainder.", "2. So 126 = 2 × 63: more than 2 factors."],
     "“If we find one more factor, the number is not prime.”")
_pr(L["wedo"][3], 2, [(1, 2)])
_pr(L["youdo"][0], 7, [(1, 7)])
_pr(L["youdo"][1], 14, [(1, 14), (2, 7)])
_sup(L["youdo"][2], [{"k": "array", "rows": 1, "cols": 13}, {"k": "array", "rows": 3, "cols": 7}, {"k": "array", "rows": 1, "cols": 2}],
     ["1. Make 13 counters in equal rows: only 1 row works.", "2. Make 21: 3 rows of 7 works too.", "3. Make 2: only 1 row."],
     ["1. Draw the arrays.", "2. Only 1 array: True (prime). More arrays: False."],
     "“21 is odd, but 3 × 7 = 21. So 21 has 4 factors.”")
_pr(L["youdo"][3], 25, [(1, 25), (5, 5)])
_sup(L["youdo"][4], [{"k": "hundred", "start": 1, "end": 100, "window": [1, 40], "shade": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]}],
     ["1. Count on from 13: 14, 15, 16, 17.", "2. Make each number with counters in equal rows.", "3. The first one with only 1 row is the next prime."],
     ["1. Find the primes on a hundred square.", "2. Read them in order: 7, 11, 13, 17, 19.", "3. Go back: 37, 31, 29, 23, 19."],
     "“Primes in order: we do not skip a prime.”")
_sup(L["youdo"][5], [{"k": "hundred", "start": 1, "end": 100, "window": [51, 80]}, {"k": "multchart", "col": 7}],
     ["1. Cross out the even numbers.", "2. Cross out numbers that end in 5.", "3. Add the digits: 51 (5 + 1 = 6) is in the 3 times table. Cross it out.",
      "4. Check 7s: 63, 77. Circle the rest."],
     ["1. Color the multiples of 2, 3, 5 and 7 on the hundred square.", "2. The numbers left are prime."],
     "“A number we cross out has a factor that is not 1 or itself.”")
_sup(L["youdo"][6], [{"k": "hundred", "start": 1, "end": 100, "window": [11, 40], "shade": [13, 19, 31, 37]},
                     {"k": "numberline", "from": 30, "to": 40, "marks": [36, 37, 40]}],
     ["1. Put a counter on each prime from 11 to 37 on a hundred square.", "2. Keep the ones that are 1 more than 12, 18, 24, 30, 36.",
      "3. Keep the one that is 3 less than 10, 20, 30 or 40."],
     ["1. Write the list: 13, 19, 31, 37.", "2. Check 3 less than a multiple of 10: 37 = 40 − 3."],
     "“We use one clue at a time and cross out what does not fit.”")
_sup(L["youdo"][7], [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "numberline", "from": 20, "to": 25, "marks": [22, 23, 24]}],
     ["1. Make 48 counters in equal rows to find the factors of 48.", "2. Take 1 away from each factor: 23, 15, 11, 7 ...",
      "3. Keep the primes. Which one is 1 more than 11, 22, 33?"],
     ["1. Write the factors of 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48.", "2. 24 − 1 = 23. 23 = 22 + 1. 23 is prime."],
     "“23 fits every clue. We check each clue.”")
_pr(L["exit"][0], 15, [(1, 15), (3, 5)])
_pr(L["exit"][1], 2, [(1, 2)])

_warm(L, [
    _gd(intro="In this box we multiply 8 × 7.", point="8 × 7 is 8 groups of 7. 8 × 7 = 56.",
        steps=["Think 8 × 7.", "Use 5 × 7 = 35 and 3 × 7 = 21.", "35 + 21 = 56."], ell="Frame: “8 times 7 is ___.”",
        tier2="Multiplication chart: column 8, down to row 7.", watch="Writing 54 or 63. Response: “Find 5 × 7 and 3 × 7. Add them.”",
        tools=[{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}],
        support=dict(concrete=["1. Make 8 rows of 7 counters.", "2. Split into 5 rows and 3 rows.", "3. 35 + 21 = 56."],
                     visual=["1. Draw an 8 by 7 array.", "2. Draw a line after 5 rows."], say="“8 rows of 7 is 56.”",
                     tools=[{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find how many hundreds are in 3,600.", point="10 hundreds make 1 thousand, so 3 thousands are 30 hundreds. 30 + 6 = 36 hundreds.",
        steps=["Put 3,600 in a place value chart.", "Exchange 3 thousands for 30 hundreds.", "30 + 6 = 36 hundreds."],
        ell="Frame: “3,600 is ___ hundreds.”", tier2="Place value counters on a chart.", watch="Writing 6. Response: “The thousands are hundreds too. 1 thousand = 10 hundreds.”",
        tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,600"}],
        support=dict(concrete=["1. Put 3 thousand counters and 6 hundred counters on the chart.", "2. Exchange each thousand for 10 hundreds.", "3. Count the hundreds: 36."],
                     visual=["1. Draw 36 hundred squares in rows of 10.", "2. Each row of 10 hundreds is 1,000."], say="“10 hundreds make 1 thousand.”",
                     tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,600"}])),
    _gd(intro="In this box we add 527 + 346.", point="Add ones, tens, then hundreds. 7 + 6 = 13 ones: exchange 10 ones for 1 ten.",
        steps=["Line up ones under ones.", "7 + 6 = 13. Write 3, exchange 1 ten.", "2 + 4 + 1 = 7 tens.", "5 + 3 = 8 hundreds: 873."],
        ell="Frame: “The total is ___.”", tier2="Column method mat with place value counters.", watch="Writing 863 (no exchange). Response: “13 ones: where does the ten go?”",
        tools=[{"k": "column", "op": "+", "a": 527, "b": 346}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 527}],
        support=dict(concrete=["1. Make 527 and 346 with place value counters.", "2. Put the ones together: 13. Exchange 10 ones for 1 ten.", "3. Count tens and hundreds."],
                     visual=["1. Draw the column method.", "2. Write the exchanged ten under the tens."], say="“10 ones make 1 ten.”",
                     tools=[{"k": "column", "op": "+", "a": 527, "b": 346}])),
    _gd(intro="In this box we write 1 kg in grams.", point="1 kilogram is 1,000 grams.",
        steps=["Say “1 kilogram is 1,000 grams”.", "Write 1,000."], ell="Frame: “1 kg = ___ g.”", tier2="Hold a 1 kg bag of rice.",
        watch="Writing 100. Response: “Kilo means 1,000.”",
        tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}],
        support=dict(concrete=["1. Put a 1 kg bag on a scale.", "2. Read the scale in grams: 1,000 g."],
                     visual=["1. Draw a scale from 0 to 1,000 g.", "2. Mark 1 kg at 1,000."], say="“1 kg and 1,000 g are the same mass.”",
                     tools=[{"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,600"}, {"k": "arrowcards", "n": 3600, "split": True}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3600]}],
        [{"k": "column", "op": "+", "a": 527, "b": 346}, {"k": "base10", "a": 527, "b": 346, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 527}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
    ],
    "prereq": [
        [{"k": "counters", "n": 1, "rows": 1, "label": "1 counters"}, {"k": "factorpairs", "n": 1}, {"k": "array", "rows": 1, "cols": 1, "showTotal": True}],
        [{"k": "array", "rows": 1, "cols": 9}, {"k": "factorpairs", "n": 9}, {"k": "multchart", "col": 3}],
        [{"k": "counters", "n": 17, "rows": 17, "label": "17 counters"}, {"k": "factorpairs", "n": 17}, {"k": "array", "rows": 1, "cols": 17, "showTotal": True}],
    ],
    "ido": [
        [{"k": "counters", "n": 5, "rows": 5, "label": "5 counters"}, {"k": "factorpairs", "n": 5}, {"k": "array", "rows": 1, "cols": 5, "showTotal": True}],
        [{"k": "counters", "n": 6, "rows": 3, "label": "6 counters"}, {"k": "factorpairs", "n": 6}, {"k": "array", "rows": 1, "cols": 6, "showTotal": True}],
        [{"k": "counters", "n": 1, "rows": 1, "label": "1 counters"}, {"k": "factorpairs", "n": 1}, {"k": "array", "rows": 1, "cols": 1, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 3}, {"k": "factorpairs", "n": 9}, {"k": "multchart", "col": 7}],
        [{"k": "hundred", "start": 1, "end": 100, "window": [1, 20], "shade": [2, 3, 5, 7, 11, 13, 17, 19]}, {"k": "counters", "n": 9, "rows": 3}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [2, 3, 5, 7, 11, 13, 17, 19]}],
        [{"k": "column", "op": "÷", "a": 126, "b": 2}, {"k": "areamodel", "mode": "divide", "area": 126, "b": 2, "a": "?", "answer": 63}, {"k": "barmodel", "mode": "share", "total": 126, "groups": 2, "each": "?", "answer": 63}],
        [{"k": "counters", "n": 2, "rows": 2, "label": "2 counters"}, {"k": "factorpairs", "n": 2}, {"k": "array", "rows": 1, "cols": 2, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "counters", "n": 7, "rows": 7, "label": "7 counters"}, {"k": "factorpairs", "n": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}],
        [{"k": "counters", "n": 14, "rows": 7, "label": "14 counters"}, {"k": "factorpairs", "n": 14}, {"k": "array", "rows": 1, "cols": 14, "showTotal": True}],
        [{"k": "array", "rows": 1, "cols": 13}, {"k": "factorpairs", "n": 13}, {"k": "multchart", "col": 7, "hit": [3, 7]}],
        [{"k": "counters", "n": 25, "rows": 5, "label": "25 counters"}, {"k": "factorpairs", "n": 25}, {"k": "array", "rows": 1, "cols": 25, "showTotal": True}],
        [{"k": "hundred", "start": 1, "end": 100, "window": [1, 40], "shade": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]}, {"k": "numberline", "from": 0, "to": 38, "step": 1, "marks": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]}],
        [{"k": "hundred", "start": 1, "end": 100, "window": [51, 80]}, {"k": "multchart", "col": 7}, {"k": "countingstick", "step": 7}],
        [{"k": "hundred", "start": 1, "end": 100, "window": [11, 40], "shade": [13, 19, 31, 37]}, {"k": "numberline", "from": 30, "to": 40, "marks": [36, 37, 40]}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "factorpairs", "n": 48}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
    ],
    "exit": [
        [{"k": "counters", "n": 15, "rows": 5, "label": "15 counters"}, {"k": "factorpairs", "n": 15}, {"k": "array", "rows": 1, "cols": 15, "showTotal": True}],
        [{"k": "counters", "n": 2, "rows": 2, "label": "2 counters"}, {"k": "factorpairs", "n": 2}, {"k": "array", "rows": 1, "cols": 2, "showTotal": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,600"}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3600]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 527}, {"k": "column", "op": "+", "a": 527, "b": 346}),
        ({"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}),
    ],
    "prereq": [
        ({"k": "array", "rows": 1, "cols": 1, "showTotal": True}, {"k": "array", "rows": 1, "cols": 1, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 9}, {"k": "array", "rows": 1, "cols": 9}),
        ({"k": "array", "rows": 1, "cols": 17, "showTotal": True}, {"k": "array", "rows": 1, "cols": 17, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 1, "cols": 5, "showTotal": True}, {"k": "array", "rows": 1, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 6, "showTotal": True}, {"k": "array", "rows": 1, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 1, "showTotal": True}, {"k": "array", "rows": 1, "cols": 1, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "array", "rows": 3, "cols": 3}, {"k": "array", "rows": 3, "cols": 3}),
        ({"k": "counters", "n": 9, "rows": 3}, {"k": "hundred", "start": 1, "end": 100, "window": [1, 20], "shade": [2, 3, 5, 7, 11, 13, 17, 19]}),
        ({"k": "column", "op": "÷", "a": 126, "b": 2}, {"k": "column", "op": "÷", "a": 126, "b": 2}),
        ({"k": "array", "rows": 1, "cols": 2, "showTotal": True}, {"k": "array", "rows": 1, "cols": 2, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 1, "cols": 7, "showTotal": True}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 14, "showTotal": True}, {"k": "array", "rows": 1, "cols": 14, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 13}, {"k": "array", "rows": 1, "cols": 13}),
        ({"k": "array", "rows": 1, "cols": 25, "showTotal": True}, {"k": "array", "rows": 1, "cols": 25, "showTotal": True}),
        ({"k": "hundred", "start": 1, "end": 100, "window": [1, 40], "shade": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]}, {"k": "hundred", "start": 1, "end": 100, "window": [1, 40], "shade": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]}),
        ({"k": "hundred", "start": 1, "end": 100, "window": [51, 80]}, {"k": "hundred", "start": 1, "end": 100, "window": [51, 80]}),
        ({"k": "hundred", "start": 1, "end": 100, "window": [11, 40], "shade": [13, 19, 31, 37]}, {"k": "numberline", "from": 30, "to": 40, "marks": [36, 37, 40]}),
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "numberline", "from": 20, "to": 25, "marks": [22, 23, 24]}),
    ],
    "exit": [
        ({"k": "array", "rows": 1, "cols": 15, "showTotal": True}, {"k": "array", "rows": 1, "cols": 15, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 2, "showTotal": True}, {"k": "array", "rows": 1, "cols": 2, "showTotal": True}),
    ],
})
# ---- end best tools ----
