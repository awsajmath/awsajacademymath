"""G5 · Primes to 100.
Sources: WRM Y6 Autumn Block 2 (Four operations) Step 5 teaching slides, worksheet, TA pre-teach, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: dot rectangles for each factor pair (a prime
makes only one rectangle), a hundred square sieve, and factor trees with prime ends ringed in green."""
from lessons import BOX, SBOX, choices, yes_no, lines
from defs._yb18 import gd as _gd
from defs._g4_problems import S
from defs._g4_fractions import row
from defs._w10_g4g5 import grid100, arrays, factor_tree

PR30 = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29}

L = dict(
    id="G5_Primes_to_100", warm_h=30, check_h=44,
    tools=["hundred", "counters", "multchart", "grid"],
    grade="Grade 5",
    title="Primes to 100",
    ican="I can tell if a number is prime: it has exactly two factors, 1 and itself.",
    ccss="4.OA.B.4",
    wrm="WRM Year 6 · Autumn Block 2 · Step 5",
    warm_domains=["Add", "Decimals", "Fractions", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">3,240 + 1,350 = {BOX}</p>', a="4,590", slide="3,240 + 1,350 = ___"),
             high=dict(q=f'<p class="big">2,675 + 4,836 = {BOX}</p>', a="7,511", slide="2,675 + 4,836 = ___")),
        dict(low=dict(q=f'Circle the bigger number.{choices(["0.7", "0.65"])}', a="0.7 (0.70 > 0.65)", slide="Which is bigger: 0.7 or 0.65?"),
             high=dict(q=f'Circle the smallest number.{choices(["0.5", "0.45", "0.405"])}', a="0.405", slide="Which is smallest: 0.5, 0.45 or 0.405?")),
        dict(low=dict(q=f'<p class="big">3 × ⅕ = {BOX}</p>', a="⅗", slide="3 × ⅕ = ___"),
             high=dict(q=f'<p class="big">5 × ⅔ = {BOX}</p>', a="3⅓ (10 thirds)", slide="5 × ⅔ = ___")),
        dict(low=dict(q=f'Break starts at 9:50. It lasts 25 minutes.<p class="big">It ends at {BOX}</p>', a="10:15", slide="Break starts at 9:50. It lasts 25 minutes. It ends at ___"),
             high=dict(q=f'A trip leaves at 7:35 and takes 2 hours 50 minutes.<p class="big">It arrives at {BOX}</p>', a="10:25", slide="A trip leaves at 7:35 and takes 2 hours 50 minutes. It arrives at ___")),
    ],
    prereq=[
        dict(q=f'List all the factors of 8.<p class="frame">{SBOX} {SBOX} {SBOX} {SBOX}</p>', a="1, 2, 4, 8", slide="List all the factors of 8."),
        dict(q=f'Is 3 a factor of 12? Circle.{choices(["Yes", "No"])}', a="Yes: 12 ÷ 3 = 4", slide="Is 3 a factor of 12? Circle Yes or No."),
        dict(q=f'Is 51 divisible by 3? Circle.<p class="frame">5 + 1 = {SBOX}</p>{choices(["Yes", "No"])}', a="Yes: 5 + 1 = 6", slide="Is 51 divisible by 3?"),
    ],
    intro=dict(
        vocab=[("factor", "divides with no remainder"), ("prime", "exactly 2 factors: 1 and itself"),
               ("composite", "more than 2 factors")],
        svg=row(arrays(7, [(1, 7)], r=8, gap=22), arrays(8, [(1, 8), (2, 4)], r=8, gap=22), gap=50),
        rule="A prime number has exactly 2 factors: 1 and itself. 7 makes one rectangle: prime. 8 makes two: composite.",
        stem="___ is prime because it has exactly two factors.",
    ),
    ido=[
        dict(prompt="Find all the factors of 7 and of 8. Prime or composite?",
             svg=row(arrays(7, [(1, 7)], r=8, gap=22), arrays(8, [(1, 8), (2, 4)], r=8, gap=22), gap=40),
             work=S("7: □ □", "8: □ □ □ □"), a="7: 1, 7 (prime). 8: 1, 2, 4, 8 (composite).",
             notes="DO: Build 7 counters. 'Can I make 2 equal rows? No. Only 1 row of 7.' Build 8: '1 row of 8, or 2 rows of 4.' SAY: '7 has exactly two factors, so 7 is prime. 8 has four factors, so 8 is composite.'"),
        dict(prompt="Is 1 prime? Is 2 prime?",
             svg=row(arrays(1, [(1, 1)], r=8, gap=22), arrays(2, [(1, 2)], r=8, gap=22), gap=60),
             work=S("1 has □ factor.", "2 has □ factors: 1 and 2."), a="1 has 1 factor: not prime. 2 has 2 factors: prime (the only even prime).",
             notes="THINK ALOUD: 'Factors of 1: just 1. Only ONE factor, so 1 is not prime.' 'Factors of 2: 1 and 2. Exactly two, so 2 is prime. It is the only even prime.'"),
        dict(wide=True, prompt="Sieve: cross out the numbers that are not prime. Write the primes to 30.",
             svg=grid100(30, cross=set(range(1, 31)) - PR30, ring=PR30, cell=50, fs=22),
             work=S("□ □ □ □ □ □ □ □ □ □"), a="2, 3, 5, 7, 11, 13, 17, 19, 23, 29",
             notes="SAY: 'Cross out 1: one factor. Ring 2, then cross out every multiple of 2. Ring 3, cross out its multiples. Then 5.' Point: 'What is left is prime.' Read the primes to 19 aloud together."),
    ],
    wedo=[
        dict(prompt="Is 9 prime? Circle Yes or No.", svg=arrays(9, [(1, 9), (3, 3)], r=8, gap=22, label=False),
             work=yes_no() + S("9 = □ × □"), a="No. 9 = 3 × 3: factors 1, 3, 9. Composite.",
             notes="ASK: 'How many rectangles can you make?' Two. 'So more than two factors.' Partners say: '9 is composite because 9 = 3 × 3.'"),
        dict(prompt="Tiny says: “All prime numbers are odd.” Do you agree?",
             work=yes_no() + lines(1), a="No. 2 is prime and even: its factors are 1 and 2.",
             notes="ASK: 'What are the factors of 2?' 1 and 2. 'Exactly two, so 2 is prime, and it is even.' Partners say: 'I disagree because 2 is prime.'"),
        dict(prompt="Complete the factor tree for 24.",
             svg=factor_tree((24, [(None, [None, None]), (6, [None, None])])),
             work=S("24 = □ × □ × □ × □"), a="24 → 4 × 6 → 2 × 2 × 2 × 3. 24 = 2 × 2 × 2 × 3.",
             notes="SAY: 'Split 24 into two factors: 4 and 6. Is 4 prime? No: split again, 2 × 2. Is 6 prime? No: 2 × 3.' 'Stop when every end is prime.' Ring the ends."),
        dict(prompt="Is 57 prime? Use a divisibility rule. Circle Yes or No.",
             work=S("5 + 7 = □", "57 = 3 × □") + yes_no(), a="5 + 7 = 12, so 57 ÷ 3. 57 = 3 × 19. Not prime.",
             notes="ASK: '57 is not in our times tables. Is it prime?' Test 3: digit sum 12. '57 = 3 × 19, so it is composite.' 'Always test; don't guess.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the prime numbers.", work=choices([1, 2, 3, 4, 5, 6, 7]), a="2, 3, 5, 7"),
        dict(stars=1, prompt="Circle the prime numbers.", work=choices([17, 22, 9, 36, 21, 35, 23]), a="17, 23"),
        dict(stars=1, prompt="List the factors of 13. Is 13 prime? Circle Yes or No.",
             svg=arrays(13, [(1, 13)], r=8, gap=22, label=False), work=S("Factors: □ □") + yes_no(), a="1, 13. Yes, 13 is prime."),
        dict(stars=2, prompt="Prove that 18 is not prime.",
             work=S("18 = □ × □") + lines(1), a="18 = 2 × 9 (or 3 × 6). 18 has more than 2 factors."),
        dict(stars=2, prompt="Cross out the numbers that are not prime.",
             svg=grid100(50, start=31, cell=44, fs=19, write=True), work=S("Primes: □ □ □ □ □"), a="31, 37, 41, 43, 47"),
        dict(stars=2, prompt="Complete the factor tree for 45.",
             svg=factor_tree((45, [(None, [None, None]), 5])), work=S("45 = □ × □ × □"), a="45 → 9 × 5 → 3 × 3 × 5."),
        dict(stars=3, prompt="Tiny says: “87 is prime because it is odd.” Is Tiny right? Circle. Explain.",
             work=yes_no() + S("8 + 7 = □", "87 = 3 × □"), a="No. 8 + 7 = 15, so 87 ÷ 3. 87 = 3 × 29."),
        dict(stars=3, prompt="Two prime numbers add to 30. Find 2 pairs.",
             work=S("□ + □ = 30", "□ + □ = 30"), a="7 + 23, 11 + 19, 13 + 17 (any two)."),
    ],
    exit=[
        dict(prompt="Is 2 prime? Circle. Explain.", work=yes_no() + S("2 has □ factors: □ and □."), a="Yes. Its only factors are 1 and 2. It is the only even prime."),
        dict(prompt="Write the prime factors of 30. Use a factor tree.",
             svg=factor_tree((30, [None, (None, [None, None])])), work=S("30 = □ × □ × □"), a="30 = 2 × 3 × 5"),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 5 · Primes to 100"
L["guide_url"] = "https://drive.google.com/file/d/1ekDlkll5bBfxQUgx3ZbwQnlxq0--DOc2/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number is prime when it has exactly two factors, 1 and itself; composite numbers have more. “___ is prime because it has exactly two factors.” “___ is composite because ___ = ___ × ___.”</p>
<div class="dnm"><b>Do not miss:</b> 1 is not prime (one factor). 2 is prime (the only even prime).</div>
<h4>Key model</h4><p>The one-rectangle array: a prime makes only one rectangle (1 × n). Then the sieve and factor trees.</p>
<h4>Avoid</h4><p>Calling numbers outside the times tables prime without testing (51 = 3 × 17, 57 = 3 × 19, 87 = 3 × 29). Index notation (2³ × 3): repeated × is enough.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: add and subtract, decimals, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>All the factors of 8: 1, 2, 4, 8.</li><li>A factor divides with no remainder: 3 is a factor of 12.</li><li>Divisibility: 51 is ÷3 (digit sum 6).</li></ul>
<div class="dnm"><b>Gate:</b> students must list all the factors of a number. If not, build arrays with counters first (instructional assistant Pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>factor</b> = divides with no remainder</li><li><b>prime</b> = exactly 2 factors: 1 and itself</li><li><b>composite</b> = more than 2 factors</li></ul>
<h4>Routine</h4><p>Read the number, build or list the factors, count them, say prime or composite, give the reason.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Factors of 7 and 8: count them.</li><li>Settle 1 (not prime) and 2 (prime, even).</li><li>Sieve 1 to 30: the primes are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.</li></ol>
<h4>Watch for</h4><ul><li><b>“1 is prime”:</b> “List the factors of 1. Only one.”</li><li><b>Missing a factor pair:</b> “Work up from 1 in order.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the factors. Partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>“All primes are odd” (Tiny):</b> “Factors of 2? Only 1 and 2.”</li><li><b>Stops the factor tree early:</b> “Is 4 prime? Split again.”</li><li><b>57 looks prime:</b> “Use divisibility: 5 + 7 = 12.”</li></ul>
<h4>If stuck</h4><p>Use a friendly number first (is 6 prime? is 5 prime?), then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the exactly-two-factors definition, primes to 19, one factor tree. Leave the ★★★ problems until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Is 2 prime? Yes: factors 1 and 2; the only even prime. Shows: even prime and justifying.</li><li>Prime factors of 30: 2 × 3 × 5. Shows: factor tree to primes.</li></ul>
<h4>Show call</h4><p>Show 53, 69 and 59. “Which are prime? Prove it by counting factors.” (53 and 59; 69 = 3 × 23, digit sum 15.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is prime because it has exactly two factors.” “___ is composite because ___ = ___ × ___.”</p><h4>Support</h4><p>Counters, a hundred square, a times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="List all the factors.", say="“Start at 1. Work up in pairs.”",
        ell="Frame: “The factors of 8 are 1, 2, 4 and 8.”", tier2="Build 8 counters in rectangles: 1 × 8, 2 × 4.",
        watch="Missing 1 or 8. “Is 1 a factor? Is the number itself?”", stuck="Gate: if this fails, run the instructional assistant Pre-teach."),
    _gd(point="A factor divides with no remainder.", say="“Does 12 share into 3 equal groups?”",
        ell="Frame: “3 is a factor of 12 because 12 ÷ 3 = 4.”", tier2="12 counters into 3 cups.",
        watch="Confusing factor and multiple. “Factors divide INTO 12.”"),
    _gd(point="Use the digit sum to test ÷3.", say="“Add the digits. Is it ÷3?”",
        ell="Point to the digit sum box. Frame: “5 + 1 = 6, so yes.”", tier2="Rules card from the last lesson.",
        watch="Saying no because 51 is not in the 3 × table. “Test with the digit sum.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Prime: exactly 2 factors (1 and itself). Composite: more than 2.",
                       ell="Pre-teach 3 words: factor, prime, composite. Gesture 2 fingers for “exactly two”.",
                       student="“___ is prime because it has exactly two factors.” Rehearse: choral, partner, on your own.",
                       tier2="Build each number as rectangles with counters. One rectangle means prime.")
for p, g in zip(L["ido"], [
    _gd(point="Count the factors: 7 has 2 (prime), 8 has 4 (composite).", say="“How many rectangles can you make?”",
        student="“7 is prime because it has exactly two factors.”",
        steps="1. Build the number with counters. 2. Make every rectangle. 3. List the factors. 4. Count them.",
        ell="Point to each rectangle and say its factors. Chorus “exactly two”.",
        tier2="Give 7 and 8 counters; build together.",
        watch="Listing 2 × 4 but forgetting 1 × 8. “Every number has 1 and itself.”"),
    _gd(point="1 is not prime (one factor). 2 is prime (two factors).", say="“Why isn't 1 prime? Why is 2 prime?”",
        ell="Frame: “1 has only one factor.” “2 has exactly two factors.”",
        tier2="Hold up 1 counter, then 2: how many rectangles?",
        watch="Calling 1 prime. “Count its factors: just 1.”"),
    _gd(point="The sieve finds primes: cross out 1 and the multiples of 2, 3, 5.", say="“Cross out the multiples. What is left?”",
        steps="1. Cross out 1. 2. Ring 2, cross its multiples. 3. Ring 3, cross its multiples. 4. Ring 5, cross its multiples.",
        ell="Teach “multiples” and “cross out”. Chorus the primes to 19.",
        tier2="Hundred square and a colored pencil per step.",
        watch="Crossing out 2, 3 or 5. “Is 2 a multiple of 2? Its only factors are 1 and 2: keep it.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="9 makes two rectangles: composite.", say="“How many rectangles?”",
        ell="Frame: “9 is composite because 9 = 3 × 3.”", tier2="Build 9 counters: 1 × 9 and 3 × 3.",
        watch="Calling 9 prime because it is odd. “Odd does not mean prime. Try 3 × 3.”"),
    _gd(point="2 is prime and even, so Tiny is wrong.", say="“What are the factors of 2?”",
        student="“I disagree because 2 is prime and even.”",
        ell="Frame: “I disagree because ___.” Partners rehearse.", tier2="Forced choice: “Is 2 odd or even? Prime or not?”",
        watch="Agreeing. “Name the factors of 2.”"),
    _gd(point="Split until every end is prime: 24 = 2 × 2 × 2 × 3.", say="“Is this end prime? If not, split again.”",
        ell="Teach “prime factor”. Frame: “The prime factors of 24 are 2, 2, 2 and 3.”",
        tier2="Give the first split (4 and 6).",
        watch="Stopping at 4. “Is 4 prime? Split it.”"),
    _gd(point="Test before calling it prime: 57 = 3 × 19.", say="“57 is not in our tables. Test it.”",
        ell="Frame: “57 is composite because 57 = 3 × 19.”", tier2="Rules card: ÷3 row.",
        watch="Calling 57 prime. “Digit sum 12: divisible by 3.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Primes to 7: 2, 3, 5, 7.",
        steps="1. For each number, count its factors. 2. Exactly two: circle it.",
        tell="“Look out for 1 and 2.”",
        ell="Frame: “___ is prime.”", tier2="Counters to build each number.",
        watch="Circling 1. “How many factors does 1 have?”"),
    _gd(point="Primes in a list: 17 and 23.",
        steps="1. Test each number: even? ÷3? ÷5? 2. No factors except 1 and itself: circle it.",
        tell="“Look out: 21 and 35 are odd but not prime.”",
        ell="Frame: “21 is composite because 21 = 3 × 7.”", tier2="Times table square: find each number inside it.",
        watch="Circling 21 or 35. “Is 21 in the 3 times table?”"),
    _gd(point="13 has exactly two factors: prime.",
        steps="1. Try rectangles: only 1 × 13. 2. Factors 1 and 13. 3. Circle Yes.",
        tell="“Can 13 make 2 equal rows? 3?”",
        ell="Frame: “13 is prime because it has exactly two factors.”", tier2="Build 13 counters.",
        watch="Writing 1, 3, 13. “Is 3 a factor? 13 ÷ 3 = 4 r 1.”"),
    _gd(point="★★ One factor pair other than 1 × 18 proves composite.",
        steps="1. Find a pair: 18 = 2 × 9. 2. Write: 18 has more than two factors.",
        tell="“One multiplication is enough proof.”",
        ell="Frame: “18 is not prime because 18 = ___ × ___.”", tier2="18 is even: start with 2.",
        watch="Writing 18 = 1 × 18 only. “That pair every number has. Find another.”"),
    _gd(point="★★ Primes from 31 to 50: 31, 37, 41, 43, 47.",
        steps="1. Cross out the evens. 2. Cross out multiples of 3 and 5. 3. Check 49 = 7 × 7. 4. List the rest.",
        tell="“Look out for 39 (3 × 13) and 49 (7 × 7).”",
        ell="Teach “cross out”. Frame: “The primes are ___.”", tier2="Do evens first, then ends in 5.",
        watch="Keeping 49. “Is 49 in the 7 times table?”"),
    _gd(point="★★ Factor tree: 45 = 3 × 3 × 5.",
        steps="1. 45 = 9 × 5. 2. 5 is prime: stop. 3. 9 = 3 × 3. 4. Write the ends.",
        tell="“Stop only when the end is prime.”",
        ell="Frame: “The prime factors of 45 are ___.”", tier2="Times table square: 9 × 5 = 45.",
        watch="Writing 45 = 9 × 5. “Is 9 prime? Split it.”"),
    _gd(point="★★★ Odd is not prime: 87 = 3 × 29.", student="“I disagree. 87 = 3 × 29.”",
        steps="1. Digit sum: 8 + 7 = 15. 2. 15 ÷ 3, so 87 ÷ 3. 3. 87 = 3 × 29. 4. Circle No.",
        tell="“Use a divisibility rule. Don't guess.”",
        ell="Frame: “I disagree because ___.”", tier2="Rules card: ÷3 row.",
        watch="Agreeing because it ends in 7. “Test ÷3.”", reveals="Tests unfamiliar numbers. Skip if overloaded."),
    _gd(point="★★★ Prime pairs to 30: 7 + 23, 11 + 19, 13 + 17.",
        steps="1. List the primes to 30. 2. For each, find 30 minus it. 3. Is that prime too?",
        tell="“Use the primes from the sieve.”",
        ell="Frame: “___ and ___ are prime, and they add to 30.”", tier2="Give the list of primes to 30.",
        watch="Using 1 + 29 or 15 + 15. “Is 1 prime? Is 15?”", reveals="Uses the prime list. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="2 is prime: factors 1 and 2.", reveals="Knows the even prime and justifies.",
        ell="Read it aloud. Frame: “2 is prime because ___.”", tier2="Counters allowed. No other help: this is the check.",
        watch="Saying no because 2 is even. Note it: re-teach with the factors of 2."),
    _gd(point="30 = 2 × 3 × 5.", reveals="Uses a factor tree to reach prime factors.",
        ell="Read it aloud. Point to “prime factors”.", tier2="Times table square allowed.",
        watch="Writing 5 × 6. Note it: “Is 6 prime? Split again.”"),
]): p["guide"] = g


# ---------- Year build yb31 (24 Nov): 4-box spaced warm-up, student line, intro / steps / tools on every note,
# landscape answer boxes, CCSS test formats (write 5 primes and 5 composites; circle all; true / false) ----------
from defs._yb31 import upgrade, finish, done, big_boxes, Wm, big, mc, tf_line, ARR, HUN, MC

L["youdo"][3] = dict(stars=2, prompt="Write 5 prime numbers. Write 5 composite numbers.",
                     work=S("Prime: □ □ □ □ □", "Composite: □ □ □ □ □"),
                     a="Prime: any 5 of 2, 3, 5, 7, 11, 13 ... Composite: any 5 of 4, 6, 8, 9, 10, 12 ...")
L["ido"][2]["work"] = S("□ □ □ □ □", "□ □ □ □ □")
L["youdo"][1]["prompt"] = "Circle all the prime numbers."
L["youdo"][0]["prompt"] = "Circle all the prime numbers."
L["wedo"][1].update(prompt="Is it true or false? Circle.", work=tf_line("All prime numbers are odd."),
                    a="False. 2 is prime and even: its factors are 1 and 2.")

WARM4 = [
    Wm(big("8 × 6 ="), "48", "8 × 6 = ___", "Multiply", "fluency", calc=True),
    Wm(f'Break starts at 9:50. It lasts 25 minutes.<p class="big">It ends at {BOX}</p>', "10:15", "Break starts at 9:50. It lasts 25 minutes. Write the end time.", "Time", "last week"),
    Wm(f'Circle the smallest number.{mc(["0.5", "0.45", "0.54"])}', "b) 0.45", "Circle the smallest: 0.5, 0.45 or 0.54.", "Decimals", "last month"),
    Wm(big("2,675 + 4,836 ="), "7,511", "2,675 + 4,836 = ___", "Add", "last term", calc=True),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we list all the factors of 8.", steps=["Start at 1: 1 × 8.", "Then 2 × 4.", "3 is not a factor. Stop at 4.", "Write 1, 2, 4, 8."], tools=[ARR(2, 4)]),
        dict(intro="In this problem we test if 3 is a factor of 12.", steps=["Share 12 into groups of 3.", "4 groups, none left.", "Yes, 3 is a factor."], tools=[ARR(4, 3)]),
        dict(intro="In this problem we test 51 for 3.", steps=["Add the digits: 5 + 1 = 6.", "6 is in the 3 times table.", "Yes, 51 ÷ 3 works."], tools=[MC(3)]),
    ],
    "ido": [
        dict(intro="In this problem we find all the factors of 7 and 8.", steps=["Build 7: only 1 row of 7.", "Build 8: 1 row of 8, or 2 rows of 4.", "7 has 2 factors: prime.", "8 has 4 factors: composite."], tools=[ARR(1, 7), ARR(2, 4)]),
        dict(intro="In this problem we look at 1 and 2.", steps=["1 has 1 factor: not prime.", "2 has 2 factors, 1 and 2: prime.", "2 is the only even prime."], tools=[ARR(1, 2)]),
        dict(intro="In this problem we use a sieve to find primes.", steps=["Cross out 1.", "Ring 2. Cross out its multiples.", "Ring 3, then 5. Cross out their multiples.", "The numbers left are prime."], tools=[HUN(window=[1, 30])]),
    ],
    "wedo": [
        dict(intro="In this problem we test if 9 is prime.", steps=["Rectangles: 1 × 9 and 3 × 3.", "Factors: 1, 3, 9.", "More than 2: composite."], tools=[ARR(3, 3)]),
        dict(intro="In this problem we check a sentence about primes.", point="2 is prime and even, so the sentence is false.",
             steps=["Factors of 2: 1 and 2.", "Exactly 2 factors: prime.", "2 is even: circle False."], tools=[ARR(1, 2)]),
        dict(intro="In this problem we make a factor tree for 24.", steps=["24 = 4 × 6.", "4 = 2 × 2.", "6 = 2 × 3.", "Ring the primes: 2 × 2 × 2 × 3."], tools=[ARR(4, 6)]),
        dict(intro="In this problem we test 57 with a rule.", steps=["5 + 7 = 12.", "12 is in the 3 times table.", "57 = 3 × 19: not prime."], tools=[MC(3)]),
    ],
    "youdo": [
        dict(intro="In this problem we circle the primes up to 7.", tools=[HUN(window=[1, 10])]),
        dict(intro="In this problem we circle the primes in a list.", tools=[HUN(window=[1, 40])]),
        dict(intro="In this problem we list the factors of 13.", tools=[ARR(1, 13)]),
        dict(intro="In this problem we write primes and composites.", point="★★ Prime: exactly 2 factors. Composite: more than 2 factors. Any 5 of each.",
             steps="1. Prime: 2, 3, 5, 7, 11. 2. Composite: 4, 6, 8, 9, 10. 3. Check each: count the factors.",
             tell="“Use the sieve. 1 is neither prime nor composite.”", ell="Frame: “___ is prime because it has 2 factors.”",
             tier2="Hundred square with the primes ringed from the I Do.",
             watch="Writing 1 as prime, or 9 as prime (odd). Response: “List the factors. How many?”", tools=[HUN(window=[1, 30])]),
        dict(intro="In this problem we sieve 31 to 50.", tools=[HUN(window=[31, 50])]),
        dict(intro="In this problem we make a factor tree for 45.", tools=[ARR(5, 9)]),
        dict(intro="In this problem we check Tiny's idea about 87.", tools=[MC(3)]),
        dict(intro="In this problem we find 2 primes that add to 30.", tools=[HUN(window=[1, 30])]),
    ],
    "exit": [
        dict(intro="In this problem we explain if 2 is prime.", steps=["Factors of 2: 1 and 2.", "Exactly 2 factors: prime."]),
        dict(intro="In this problem we find the prime factors of 30.", steps=["30 = 2 × 15.", "15 = 3 × 5.", "30 = 2 × 3 × 5."]),
    ],
}, WARM4, "In this lesson we will find prime numbers. A prime number has exactly 2 factors: 1 and itself.",
   "Multiplication chart for box 1; a clock for box 2; a place value chart to hundredths for box 3; grid paper for box 4.",
   learn=dict(intro="In this part we learn 3 words: factor, prime, composite.",
              point="A prime makes only one rectangle (1 row), because its only factors are 1 and itself."))
big_boxes(L)
done(L)

# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd as _lgd
from defs._yb31 import COL, ARR, HUN, MC


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _rects(n, pairs):
    ps = ", ".join(f"{a} × {b}" for a, b in pairs)
    k = "prime" if len(pairs) == 1 else "composite"
    return _S([f"Take {n} counters. Try to make rectangles: 1 row, 2 rows, 3 rows ...", f"The rectangles that work: {ps}.",
               f"{'Only 1 rectangle: 2 factors' if k == 'prime' else 'More than 1 rectangle: more than 2 factors'}, so {n} is {k}."],
              [f"Draw each rectangle as dots on squared paper.", f"List the factors from the rectangles."], "“A prime makes only 1 rectangle.”",
              [ARR(a, b) for a, b in pairs][:3])


def _tree(n, first, ends):
    return _S([f"Build {n} counters as a rectangle {first[0]} × {first[1]}.", "If a side is not prime, split that side again into a rectangle.", f"Stop when every number is prime: {' × '.join(map(str, ends))}."],
              [f"Draw the tree: {n} splits into {first[0]} and {first[1]}.", "Ring every prime end in green."], "“Split until every end is prime.”",
              [ARR(first[0], first[1]), COL("÷", n, ends[0])])


SUP = {
    "prereq": [_rects(8, [(1, 8), (2, 4)]),
               _S(["Share 12 counters into groups of 3: 4 groups, none left over."], ["Draw 12 dots in rows of 3."], "“A factor shares with nothing left.”", [ARR(4, 3), COL("÷", 12, 3)]),
               _S(["Build 51 with 5 tens and 1 one. Share into 3 groups: exchange tens for ones.", "Each group gets 17, nothing left."], ["Digit sum: 5 + 1 = 6, in the 3 times table."],
                  "“The digit sum tells us if 3 is a factor.”", [COL("÷", 51, 3)])],
    "ido": [_rects(7, [(1, 7)]),
            _S(["1 counter: only 1 rectangle, 1 × 1, and only 1 factor: not prime.", "2 counters: 1 × 2 only: factors 1 and 2: prime."], ["Draw the 1 dot and the 2 dots."],
               "“Prime: exactly 2 factors.”", [ARR(1, 1), ARR(1, 2)]),
            _S(["On a hundred square, put a counter on every multiple of 2 (not 2), then 3 (not 3), then 5 (not 5).", "The numbers without a counter (not 1) are prime."],
               ["Color each set of multiples in a different color."], "“What is left is prime.”", [HUN(window=[1, 30], multiples=2)])],
    "wedo": [_rects(9, [(1, 9), (3, 3)]),
             _S(["Build 2 counters: only 1 × 2. Factors 1 and 2: prime.", "2 is even. So not all primes are odd."], ["Draw 2 dots in a row."], "“One example that breaks the rule makes it false.”", [ARR(1, 2)]),
             _tree(24, (4, 6), [2, 2, 2, 3]),
             _S(["Build 57 and share into 3 groups: 19 each, nothing left.", "57 = 3 × 19: more than 2 factors."], ["Digit sum 5 + 7 = 12, in the 3 times table."], "“Test with the digit sum.”",
                [COL("÷", 57, 3)])],
    "youdo": [_S(["Build 1 to 7 with counters. Try 2 rows for each.", "2, 3, 5, 7 make only 1 rectangle."], ["Draw the rectangles for 4 and 6."], "“Only 1 rectangle: prime.”", [HUN(window=[1, 10])]),
              _S(["Test each number with counters: 2 rows? 3 rows? 5 rows?", "17 and 23 only make 1 row. 9 = 3 × 3, 21 = 3 × 7, 35 = 5 × 7."], ["Find 9, 21, 22, 35, 36 inside the times table square."],
                 "“Odd is not the same as prime.”", [ARR(3, 7), ARR(5, 7)]),
              _rects(13, [(1, 13)]),
              _S(["Make rectangles with 2, 3, 5, 7, 11 counters: 1 row only.", "Make 4, 6, 8, 9, 10: more than 1 rectangle."], ["Use the ringed sieve from the I Do."], "“Count the rectangles.”",
                 [HUN(window=[1, 30]), ARR(2, 2)]),
              _S(["On a hundred square, cover the evens, then multiples of 3, 5, 7 from 31 to 50.", "The numbers left: 31, 37, 41, 43, 47."], ["Color each set of multiples."], "“Check 49: 7 × 7.”",
                 [HUN(window=[31, 50]), ARR(7, 7)]),
              _tree(45, (9, 5), [3, 3, 5]),
              _S(["Build 87 and share into 3 groups: 29 each, nothing left.", "87 = 3 × 29: not prime."], ["Digit sum 8 + 7 = 15."], "“Test, don't guess.”", [COL("÷", 87, 3)]),
              _S(["Lay number cards of the primes to 30.", "Pair cards that make 30: 7 + 23, 11 + 19, 13 + 17."], ["Draw a bar of 30 split into 2 primes."], "“Both numbers must be prime.”",
                 [HUN(window=[1, 30]), {"k": "partwhole", "whole": 30, "parts": [13, 17]}])],
    "exit": [_rects(2, [(1, 2)]), _tree(30, (2, 15), [2, 3, 5])],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _lgd(support=_s)
L["exit"][0]["guide"] = _lgd(tools=[ARR(1, 2)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _lgd(tools=[ARR(2, 15), ARR(3, 5)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _lgd(intro="We multiply 8 by 6.", steps=["8 × 5 = 40.", "1 more 8: 48."], point="8 × 6 is 8 × 5 and 1 more group of 8.", ell="Frame: “8 times 6 is ___.”",
         tier2="Read down the 6 column of the chart.", watch="Writing 42. Response: “40 and 8 more.”", tools=[MC(6, 8)],
         support=_S(["Build 6 rows of 8 cubes: 48."], ["Draw a 6 by 8 array split after 5 rows."], "“6 eights.”", [ARR(6, 8)])),
    _gd(intro="We find an end time.", steps=["9:50 + 10 minutes = 10:00.", "15 minutes more: 10:15."], point="Count on to the next hour first, then the rest of the minutes.",
        ell="Frame: “It ends at ___.”", tier2="Use the clock.", watch="Writing 9:75. Response: “60 minutes make 1 hour.”",
        tools=[{"k": "clock", "time": "9:50", "to": "10:15"}],
        support=_S(["Turn the hands of a clock from 9:50: 10 minutes to 10:00, then 15 more."], ["Draw a time line: 9:50, 10:00, 10:15."], "“Jump to the hour first.”",
                   [{"k": "clock", "time": "9:50", "to": "10:15"}])),
    _gd(intro="We compare decimals.", steps=["Write them as hundredths: 0.50, 0.45, 0.54.", "45 is the smallest.", "Circle 0.45."], point="0.5 is 50 hundredths, so we can compare 50, 45 and 54 hundredths.",
        ell="Frame: “0.45 is the smallest.”", tier2="Shade each on a decimal grid.", watch="Circling 0.5 (fewest digits). Response: “Compare the tenths first.”",
        tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "decimalgrid", "shaded": 45}],
        support=_S(["Shade 0.5, 0.45 and 0.54 on 3 hundred grids.", "0.45 covers the least."], ["Put the 3 numbers on a place value chart and compare the tenths."], "“Compare the tenths, then the hundredths.”",
                   [{"k": "decimalgrid", "shaded": 50}, {"k": "decimalgrid", "shaded": 45}, {"k": "decimalgrid", "shaded": 54}])),
    _gd(intro="We add 4-digit numbers.", steps=["Ones 5 + 6 = 11: exchange.", "Tens 7 + 3 + 1 = 11: exchange. Hundreds 6 + 8 + 1 = 15: exchange.", "Thousands 2 + 4 + 1 = 7: 7,511."],
        point="10 in a column makes 1 in the next column.", ell="Frame: “2,675 add 4,836 is ___.”", tier2="Use the column method.", watch="Writing 6,511. Response: “Add the exchanged thousand.”",
        tools=[COL("+", 2675, 4836)],
        support=_S(["Build both numbers with base-10. Join each column; swap 10 for 1."], ["Write ones under ones; write each exchange small."], "“10 make 1 in the next column.”",
                   [COL("+", 2675, 4836)])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# array factorpairs hundred column multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "row": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 8, "split": [[6], [5, 3]]}],
        [{"k": "clock", "time": "9:50", "to": "10:15"}, {"k": "timeline", "start": "9:50", "end": "10:15", "ticks": 5}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.45]}],
        [{"k": "column", "op": "+", "a": "2675", "b": "4836", "mode": "steps"}, {"k": "pvchart", "digits": "2675", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 2675, "b": 4836, "op": "+"}],
    ],
    "prereq": [
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 8}, {"k": "multchart", "col": 4, "hit": [2, 4]}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 12}, {"k": "column", "op": "÷", "a": "12", "b": "3", "mode": "steps"}],
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 3}, {"k": "column", "op": "÷", "a": "51", "b": "3", "mode": "steps"}, {"k": "multchart", "col": 3}],
    ],
    "ido": [
        [{"k": "array", "rows": 1, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 7}, {"k": "multchart", "col": 7, "hit": [1, 7]}],
        [{"k": "array", "rows": 1, "cols": 2, "showTotal": True}, {"k": "factorpairs", "n": 2}, {"k": "multchart", "col": 2, "hit": [1, 2]}],
        [{"k": "hundred", "end": 100, "window": [1, 30]}, {"k": "hundred", "end": 100, "window": [1, 30], "multiples": 2}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 9}, {"k": "multchart", "col": 3, "hit": [3, 3]}],
        [{"k": "array", "rows": 1, "cols": 2, "showTotal": True}, {"k": "factorpairs", "n": 2}, {"k": "multchart", "col": 2, "hit": [1, 2]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}, {"k": "column", "op": "÷", "a": "24", "b": "2", "mode": "steps"}],
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 3}, {"k": "column", "op": "÷", "a": "57", "b": "3", "mode": "steps"}, {"k": "multchart", "col": 3}],
    ],
    "youdo": [
        [{"k": "factorpairs", "n": 6}, {"k": "hundred", "end": 100, "window": [1, 10]}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 21}, {"k": "hundred", "end": 100, "window": [1, 40]}],
        [{"k": "array", "rows": 1, "cols": 13, "showTotal": True}, {"k": "factorpairs", "n": 13}, {"k": "areamodel", "a": 1, "b": 13, "split": [[1], [10, 3]]}],
        [{"k": "array", "rows": 2, "cols": 2, "showTotal": True}, {"k": "factorpairs", "n": 4}, {"k": "hundred", "end": 100, "window": [1, 30]}],
        [{"k": "array", "rows": 7, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 49}, {"k": "hundred", "end": 100, "window": [31, 50]}],
        [{"k": "array", "rows": 5, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 45}, {"k": "column", "op": "÷", "a": "45", "b": "3", "mode": "steps"}],
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 3}, {"k": "column", "op": "÷", "a": "87", "b": "3", "mode": "steps"}, {"k": "multchart", "col": 3}],
        [{"k": "hundred", "end": 100, "window": [1, 30]}, {"k": "partwhole", "whole": 30, "parts": [13, 17]}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [13, 17]}],
    ],
    "exit": [
        [{"k": "array", "rows": 1, "cols": 2, "showTotal": True}, {"k": "factorpairs", "n": 2}, {"k": "multchart", "col": 2, "hit": [1, 2]}],
        [{"k": "array", "rows": 2, "cols": 15, "showTotal": True}, {"k": "factorpairs", "n": 30}, {"k": "column", "op": "÷", "a": "30", "b": "2", "mode": "steps"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "clock", "time": "9:50", "to": "10:15"}, {"k": "timeline", "start": "9:50", "end": "10:15", "ticks": 5}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}),
        ({"k": "base10", "a": 2675, "b": 4836, "op": "+"}, {"k": "column", "op": "+", "a": "2675", "b": "4836", "mode": "steps"}),
    ],
    "prereq": [
        ({"k": "counters", "n": 8, "rows": 8}, {"k": "array", "rows": 1, "cols": 8, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "pvchart", "digits": "51", "cols": ["T", "O"]}, {"k": "column", "op": "÷", "a": "51", "b": "3", "mode": "steps"}),
    ],
    "ido": [
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 1, "rows": 1}, {"k": "array", "rows": 1, "cols": 1, "showTotal": True}),
        ({"k": "hundred", "end": 100, "window": [1, 30], "multiples": 2}, {"k": "hundred", "end": 100, "window": [1, 30]}),
    ],
    "wedo": [
        ({"k": "counters", "n": 9, "rows": 9}, {"k": "array", "rows": 1, "cols": 9, "showTotal": True}),
        ({"k": "counters", "n": 2, "rows": 2}, {"k": "array", "rows": 1, "cols": 2, "showTotal": True}),
        ({"k": "counters", "n": 24, "rows": 6}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "pvchart", "digits": "57", "cols": ["T", "O"]}, {"k": "column", "op": "÷", "a": "57", "b": "3", "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "hundred", "end": 100, "window": [1, 10]}, {"k": "sorter", "items": [1, 2, 3, 4, 5, 6, 7], "groups": ["prime", "not prime"]}),
        ({"k": "counters", "n": 21, "rows": 7}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 13, "rows": 13}, {"k": "array", "rows": 1, "cols": 13, "showTotal": True}),
        ({"k": "counters", "n": 4, "rows": 2}, {"k": "hundred", "end": 100, "window": [1, 30]}),
        ({"k": "hundred", "end": 100, "window": [31, 50]}, {"k": "array", "rows": 7, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 45, "rows": 5}, {"k": "array", "rows": 9, "cols": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": "87", "cols": ["T", "O"]}, {"k": "column", "op": "÷", "a": "87", "b": "3", "mode": "steps"}),
        ({"k": "hundred", "end": 100, "window": [1, 30]}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [13, 17]}),
    ],
    "exit": [
        ({"k": "counters", "n": 2, "rows": 2}, {"k": "array", "rows": 1, "cols": 2, "showTotal": True}),
        ({"k": "counters", "n": 30, "rows": 15}, {"k": "array", "rows": 2, "cols": 15, "showTotal": True}),
    ],
})
