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
        dict(q=f'List the factors of 9.<p class="frame">{SBOX} {SBOX} {SBOX}</p>', a="1, 3, 9", slide="List the factors of 9."),
        dict(q=f'List the factors of 17.<p class="frame">{SBOX} {SBOX}</p>', a="1, 17", slide="List the factors of 17."),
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
        dict(prompt="Ring the prime numbers up to 20.", svg=grid100(20, cols=5, cell=56, fs=26, write=True), a="2, 3, 5, 7, 11, 13, 17, 19",
             notes="Work through together: cross 1 (one factor). Ring 2 (the only even prime). Cross the other even numbers. Test 9 and 15: 3 × 3, 3 × 5. Ring the rest."),
        dict(prompt="None of these are prime. How do you know?", svg=numcards(["126", "175", "2,378", "777"]),
             work=f'<p class="frame">126 and 2,378 are {BOX}. 175 ends in {BOX}. 777 is a multiple of {BOX}.</p>', a="126 and 2,378 are even (÷ 2). 175 ends in 5 (÷ 5). 777: 7 + 7 + 7 = 21, so ÷ 3.",
             notes="SAY: 'Big numbers: look for a quick factor.' Even means 2 is a factor. Ends in 0 or 5 means 5 is a factor. Digit sum divisible by 3 means 3 is a factor."),
        dict(prompt="Mo says, “Prime numbers are always odd.” Do you agree?", svg=A(2, [(1, 2)]),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">{BOX} is prime and even.</p>', a="Disagree. 2 is prime (factors 1 and 2) and even.",
             notes="ASK: 'What are the factors of 2?' (1 and 2: exactly two.) 'So 2 is prime, and 2 is even.' SAY: '2 is the only even prime.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Is 7 a prime number?", svg=A(7, [(1, 7)]), work=S("Factors: □ and □") + yes_no(), a="1 and 7. Yes, 7 is prime."),
        dict(stars=1, prompt="Is 14 a prime number?", svg=col(A(14, [(1, 14)], gap=22), A(14, [(2, 7)], gap=26), gap=6), work=S("Factors: □ □ □ □") + yes_no(), a="1, 2, 7, 14. No, 14 is composite."),
        dict(stars=1, prompt="Complete the table.", svg=FT([["5", "1 and 5", "Yes"], ["12", "", ""], ["19", "", ""]]),
             a="12: 1, 2, 3, 4, 6, 12 (No) · 19: 1, 19 (Yes)"),
        dict(stars=2, prompt="Is 25 a prime number? How do you know?", work=S("Factors: □ □ □") + yes_no(), a="No. 1, 5, 25: three factors."),
        dict(stars=2, prompt="These are prime numbers in order. Complete them.", svg=col(numcards(["7", "11", "13", "?", "19"], fs=34), numcards(["37", "31", "29", "?", "19"], fs=34), gap=16),
             a="17 and 23"),
        dict(stars=2, prompt="Ring all the prime numbers.", svg=grid100(80, start=51, cell=48, fs=21, write=True), a="53, 59, 61, 67, 71, 73, 79"),
        dict(stars=3, prompt="Teddy's number is prime. It is between 10 and 39. It is 1 more than a multiple of 6. It is 3 less than a multiple of 10. What is it?",
             work=S("Teddy's number is □"), a="37 (36 + 1, 40 − 3)"),
        dict(stars=3, prompt="Kim's number is prime. It is 1 more than a multiple of 11 and 1 less than a factor of 48. What is it?",
             work=S("Kim's number is □"), a="23 (22 + 1, and 24 is a factor of 48)"),
    ],
    exit=[
        dict(wide=True, prompt="Is 15 prime? List its factors.", work=S("Factors: □ □ □ □") + yes_no(), a="No. 1, 3, 5, 15: four factors, so composite."),
        dict(wide=True, prompt="Which is the only even prime number?", work=choices(["2", "4", "10"]), a="2 (factors 1 and 2)"),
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
    _gd(point="Find all the primes to 20.", say="“Cross 1. Ring 2. Cross the other evens.”", student="“The primes to 20 are 2, 3, 5, 7, 11, 13, 17, 19.”",
        ell="Pre-teach “ring” and “cross out” with gestures.", tier2="Work one row at a time.",
        watch="Ringing 9 or 15. Response: “Does 3 divide it?”"),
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
        tier2="Divisibility clue card.", watch="Ringing 51 or 57. Response: “Digit sum 6 or 12: divisible by 3.”"),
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
       dict(q=f'Find 3,600 ÷ 100.<p class="frame">{BOX}</p>', a="36", slide="3,600 ÷ 100 = ___", strand="Place value", when="last week"),
       dict(q='<p class="big">5,207 + 2,946 =</p>', a="8,153", slide="5,207 + 2,946 = ___", strand="Add", when="last month", calc=True),
       dict(q=f'Complete.<p class="frame">1 kg = {BOX} g</p>', a="1,000 g", slide="1 kg = ___ g", strand="Measurement", when="last term"),
   ],
   student_intro="In this lesson we will find prime numbers. A prime number has exactly 2 factors.",
   strands=["multiply facts", "place value", "add", "measurement"],
   tier2="Read each box aloud. Allow a multiplication chart, grid paper and a 1 kg mass.",
   learn_intro="In this part we learn 3 words: prime number, composite number and factor.",
   prereq=["In this problem we count the factors of 1.", "In this problem we list the factors of 9.",
           "In this problem we list the factors of 17."],
   ido=["In this problem we check if 5 is prime.", "In this problem we check if 6 is prime.", "In this problem we check if 1 is prime."],
   wedo=["In this problem we complete a table of factors.", "In this problem we ring the prime numbers up to 20.",
         "In this problem we explain why big numbers are not prime.", "In this problem we check what Mo says."],
   youdo=["In this problem we check if 7 is prime.", "In this problem we check if 14 is prime.",
          "In this problem we decide true or false.", "In this problem we explain if 25 is prime.",
          "In this problem we complete prime numbers in order.", "In this problem we ring the prime numbers.",
          "In this problem we find Teddy's number.", "In this problem we find Kim's number."],
   exit=["In this problem we check if 15 is prime.", "In this problem we find the only even prime number."])
L["youdo"][6]["work"] = True    # multi-step puzzles: grid paper beside them
L["youdo"][7]["work"] = True
# factor lists in rows of 2 boxes (a row of 4 landscape boxes runs past a half-width cell)
from defs._yb25 import boxes
L["prereq"][1]["q"] = "List the factors of 9." + boxes(3)
L["prereq"][2]["q"] = "List the factors of 17." + boxes(2)
for p, n in ((L["ido"][0], 2), (L["ido"][1], 4), (L["youdo"][0], 2), (L["youdo"][1], 4), (L["youdo"][3], 3), (L["exit"][0], 4)):
    p["work"] = boxes(n, "Factors: ") + yes_no()
for p in (L["youdo"][6], L["youdo"][7]):
    p["multistep"] = True       # render_sheet2._cell clears work=True before its multi-step test
