"""G4 · Factors.
Sources: WRM Y5 Autumn Block 3 (Multiplication and division A) Step 3 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: dot arrays for each factor pair,
factor bugs (the number in the middle with a box for each pair) and a factor rainbow joining each pair.
Numbers differ from the G5 Factors lesson built from the same WRM step."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import says_t
from defs._w10_g4g5 import arrays
from defs._g5_w09 import factor_bug, rainbow, LIST
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col

L = dict(
    id="G4_Factors", warm_h=30, check_h=46,
    tools=["counters", "multchart", "grid", "dots"],
    grade="Grade 4",
    title="Factors",
    ican="I can find all the factors of a number by finding factor pairs.",
    ccss="4.OA.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 3",
    warm_domains=["Subtract", "Fractions", "Measure", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">805 − 368 = {SBOX}</p>', a="437", slide="805 − 368 = ___"),
             high=dict(q=f'<p class="big">52,000 − 17,465 = {BOX}</p>', a="34,535", slide="52,000 − 17,465 = ___")),
        dict(low=dict(q=f'Circle the unit fraction.{choices(["3/5", "1/6", "2/3"])}', a="1/6", slide="Circle the unit fraction: 3/5, 1/6, 2/3"),
             high=dict(q=f'Order from smallest to greatest: 1/3, 1/8, 1/4{lines(1)}', a="1/8, 1/4, 1/3", slide="Order from smallest to greatest: 1/3, 1/8, 1/4")),
        dict(low=dict(q=f'A bucket has 24 L of water. 9 L is poured out. How much is left?<p class="big">{SBOX} L</p>', a="15 L", slide="A bucket has 24 L of water. 9 L is poured out. How much is left?"),
             high=dict(q=f'A tank has 45 L of water. 18 L is used, then 7 L is added. How much is in the tank now?<p class="big">{SBOX} L</p>', a="34 L", slide="A tank has 45 L of water. 18 L is used, then 7 L is added. How much is in the tank now?")),
        dict(low=dict(q=f'Recess is from 10:20 to 10:45. How long is it?<p class="big">{SBOX} minutes</p>', a="25 minutes", slide="Recess is from 10:20 to 10:45. How long is it?"),
             high=dict(q=f'Lunch is from 10:48 to 11:15. How long is it?<p class="big">{SBOX} minutes</p>', a="27 minutes", slide="Lunch is from 10:48 to 11:15. How long is it?")),
    ],
    prereq=[
        dict(q=f'<p class="big">9 × 3 = {SBOX}</p>', a="27", slide="9 × 3 = ___"),
        dict(q=f'<p class="big">{SBOX} × {SBOX} = 14</p>', a="2 × 7 or 1 × 14", slide="___ × ___ = 14"),
        dict(q=f'Does 18 ÷ 4 have a remainder?{yes_no()}', a="Yes: 18 ÷ 4 = 4 r 2", slide="Does 18 ÷ 4 have a remainder?"),
    ],
    intro=dict(
        vocab=[("factor", "a number that divides another number exactly: 2 is a factor of 8"),
               ("factor pair", "two factors that multiply to make the number: 2 and 4"),
               ("product", "the answer when we multiply: 8 is the product of 2 and 4")],
        svg=arrays(8, [(1, 8), (2, 4)], fs=24),
        rule="A factor divides a number with no remainder. Factors come in pairs that multiply to make the number. Start at 1 and work up.",
        stem="___ is a factor of ___ because ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Make arrays with 21 counters. What are the factors of 21?", svg=arrays(21, [(1, 21), (3, 7)], gap=22, r=8, fs=24),
             work=f'<p class="frame">Factors of 21: {BOX}, {BOX}, {BOX}, {BOX}</p>', a="1, 3, 7 and 21",
             notes="SAY: 'One row of 21: 1 × 21. 3 rows of 7: 3 × 7.' ASK: 'Can we make 2 equal rows?' (No: 21 is odd.) '4 rows? 5 rows? 6 rows?' (No.) SAY: '7 rows would be 7 × 3, the same pair. So the factors are 1, 3, 7 and 21.'"),
        dict(prompt="Find the factor pairs of 28. Fill the factor bug.", svg=factor_bug("28", [(None, None)] * 3), a="1 × 28, 2 × 14, 4 × 7. Factors: 1, 2, 4, 7, 14, 28",
             notes="THINK ALOUD: '1 × 28. 2 × 14. 3? 28 ÷ 3 has a remainder: no. 4 × 7. 5? No. 6? No. 7 × 4 is a pair I already have: stop.' Fill each box. List in order: 1, 2, 4, 7, 14, 28."),
        dict(prompt="Find all the factors of 36. Use a factor rainbow.", svg=rainbow([1, 2, 3, 4, 6, 9, 12, 18, 36], blanks=range(1, 8)),
             a="1, 2, 3, 4, 6, 9, 12, 18, 36",
             notes="Write the pairs from the outside in: 1 and 36, 2 and 18, 3 and 12, 4 and 9. ASK: '5?' (No.) '6 × 6 = 36: 6 pairs with itself, so it is written once in the middle.' Point: 36 has 9 factors, an odd number."),
    ],
    wedo=[
        dict(prompt="Fill the factor bug for 22.", svg=factor_bug("22", [(None, None)] * 2), a="1 × 22, 2 × 11. Factors: 1, 2, 11, 22",
             notes="Partner A tries 1, 2, 3, 4 ... Partner B checks with a multiplication chart (read down the column). ASK: 'When do we stop?' (When the pairs repeat.)"),
        dict(prompt="Is 6 a factor of 42?", work=yes_no() + f'<p class="frame">6 × {SBOX} = 42</p>', a="Yes: 6 × 7 = 42",
             notes="ASK: 'Is 42 in the 6 times table?' Count in 6s or use a multiplication chart. SAY the stem: '6 is a factor of 42 because 6 × 7 = 42.'"),
        dict(prompt="Find all the factors of 45.", svg=rainbow([1, 3, 5, 9, 15, 45], blanks=range(6)), a="1, 3, 5, 9, 15, 45",
             notes="Work up from 1: 1 × 45, 3 × 15, 5 × 9. ASK: '2?' (No: 45 is odd.) '4?' (No.) '6, 7, 8?' (No.) '9 × 5 is a pair we have: stop.'"),
        dict(prompt="Mo says 18, 27 and 36 are factors of 9. Is Mo right?", svg=says_t("Mo", "18, 27 and 36 are factors of 9.", w=420, fs=22),
             work=yes_no() + f'<p class="frame">The factors of 9 are {BOX}</p>', a="No. 18, 27 and 36 are multiples of 9. The factors of 9 are 1, 3 and 9",
             notes="ASK: 'Do 18, 27 and 36 divide 9 exactly?' (No: they are bigger.) SAY: 'Multiples are in the 9 times table. Factors divide 9: 1, 3 and 9.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Look at the array. Complete.", svg=arrays(15, [(3, 5)], label=False, r=12, gap=32), work=f'<p class="frame">{SBOX} × {SBOX} = 15, so {SBOX} and {SBOX} are factors of 15.</p>',
             a="3 × 5 = 15, so 3 and 5 are factors of 15"),
        dict(stars=1, prompt="Fill the factor bug for 26.", svg=factor_bug("26", [(None, None)] * 2), a="1 × 26, 2 × 13. Factors: 1, 2, 13, 26"),
        dict(stars=1, prompt="Circle the factors of 35.", work=choices(["1", "3", "5", "7", "10", "35", "70"]), a="1, 5, 7 and 35"),
        dict(stars=2, prompt="Find all the factors of 50.", work=lines(2) + LIST("Factors of 50:", 30), a="1, 2, 5, 10, 25, 50"),
        dict(stars=2, prompt="Is 7 a factor of 56? Explain.", work=yes_no() + f'<p class="frame">{SBOX} × {SBOX} = 56</p>', a="Yes: 7 × 8 = 56"),
        dict(stars=2, prompt="Which number has more factors, 44 or 49?", work=LIST("Factors of 44:", 26) + LIST("Factors of 49:", 26) + f'<p class="frame">{BOX} has more factors.</p>',
             a="44 (1, 2, 4, 11, 22, 44: 6 factors). 49 has 3 factors (1, 7, 49)"),
        dict(stars=3, prompt="A 2-digit number has 1, 2, 3 and 7 as factors. What could the number be?", work=lines(3), a="42 or 84"),
        dict(stars=3, prompt="Maryam's number is between 30 and 40. It has exactly 2 factors. What could it be?", work=lines(3), a="31 or 37"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Find all the factors of 54.", a="1, 2, 3, 6, 9, 18, 27, 54"),
        dict(wide=True, work=yes_no() + lines(1), prompt="Tiny says 17 has no factors. Is Tiny right? Explain.", a="No. 1 × 17 = 17, so 1 and 17 are factors of 17. 17 has only these 2 factors"),
    ],
)

# ---------- Guide D (Y5 Aut B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 3 · Factors"
L["guide_url"] = "https://drive.google.com/file/d/146z0rzyKEFZGeVALlBasI3Xuf4RWIoqa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A factor divides a number exactly, and factors come in pairs; work up from 1 and stop when the pairs repeat: “___ is a factor of ___ because ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> factors divide the number; multiples are in its times table. 1 and the number itself are always factors.</div>
<h4>Key model</h4><p>Dot arrays for each factor pair, then the factor bug and the factor rainbow to check none is missing.</p>
<h4>Avoid</h4><p>Listing factors in a random order: work up from 1 so none is missed. Calling multiples factors.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: subtract, fractions, measure, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A multiplication fact: 9 × 3 = 27.</li><li>A fact that makes 14: 2 × 7.</li><li>A division with a remainder: 18 ÷ 4.</li></ul>
<div class="dnm"><b>Gate:</b> if facts are not secure, give a multiplication chart (read down the column).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>factor</b> = divides a number exactly</li><li><b>factor pair</b> = two factors that multiply to make it</li><li><b>product</b> = the answer to a multiplication</li></ul>
<h4>Teacher words</h4><ul><li>“Does it divide with no remainder?”</li><li>“What does it pair with?”</li><li>“Have the pairs started to repeat?”</li></ul>
<h4>Routine</h4><p>Try 1, 2, 3 ... For each that divides exactly, write the pair. Stop when the pairs repeat. List the factors in order.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>21 as arrays: 1 × 21, 3 × 7.</li><li>Factor bug for 28: three pairs.</li><li>Factor rainbow for 36: 6 pairs with itself.</li></ol>
<h4>Watch for</h4><ul><li><b>Misses 1 and the number:</b> “1 × 28 is a pair too.”</li><li><b>Writes 6 twice:</b> “6 × 6: write 6 once.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A tries each number in order, partner B checks with a multiplication chart.</p>
<h4>Watch for</h4><ul><li><b>Mo's multiples:</b> “Factors divide 9. They are not bigger than 9.”</li><li><b>Stops too early:</b> “Try every number until the pairs repeat.”</li></ul>
<h4>If stuck</h4><p>Counters: try to make equal rows.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and multiplication charts (read down the column) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: finding factor pairs in order. Leave the ★★★ reasoning until two ★★ problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Factors of 54: 1, 2, 3, 6, 9, 18, 27, 54. Shows: finds all factor pairs.</li><li>Tiny says 17 has no factors: wrong, 17 has 1 and 17. Shows: 1 and the number itself are always factors.</li></ul>
<h4>Show call</h4><p>“Is 7 a factor of 60? How do you know?” (No: 7 × 8 = 56 and 7 × 9 = 63.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a factor of ___ because ___ × ___ = ___.” “___ is not a factor of ___ because ___.”</p><h4>Support</h4><p>Counters, multiplication chart, factor bug template.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a clock, fraction strips and squared paper ready.")
L["learn_guide"] = _gd(point="A factor divides exactly. Factors come in pairs.",
                       ell="Pre-teach 3 words: factor, factor pair, product. Gesture two hands meeting for a pair.",
                       student="“2 is a factor of 8 because 2 × 4 = 8.” Rehearse: choral, partner, alone.",
                       tier2="Counters to make arrays. Multiplication chart.")
for p, g in zip(L["prereq"], [
    _gd(point="Recall a fact.", say="“9 threes.”",
        ell="Frame: “9 times 3 is ___.”", tier2="Multiplication chart: read down the 3s column.",
        watch="Writing 12 (adding). Response: “Times means groups of.”"),
    _gd(point="Find a fact that makes 14.", say="“What times what makes 14?”",
        ell="Frame: “___ times ___ is 14.”", tier2="14 counters: make equal rows.",
        watch="Writing 7 + 7. Response: “We need ×.”",
        stuck="Gate: if this is not secure, make arrays with counters first."),
    _gd(point="Spot a remainder.", say="“Count in 4s: does it reach 18?”",
        ell="Frame: “18 divided by 4 is ___ remainder ___.”", tier2="18 counters in rows of 4.",
        watch="Saying no. Response: “4, 8, 12, 16, 20: 18 is not there.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Arrays show factor pairs.", say="“Can we make 2 equal rows?”",
        student="“3 is a factor of 21 because 3 × 7 = 21.”",
        ell="Gesture rows across. Frame: “___ rows of ___.”", tier2="Real counters.",
        steps="1. 1 row of 21. 2. Try 2, 3, 4 ... rows. 3. 3 rows of 7 works. 4. List 1, 3, 7, 21.",
        watch="Missing 1 and 21. Response: “1 row of 21 is an array too.”"),
    _gd(point="Work up from 1, stop when pairs repeat.", say="“Does 3 go into 28?”",
        student="“The factor pairs of 28 are 1 and 28, 2 and 14, 4 and 7.”",
        ell="Frame: “___ and ___ are a factor pair.”", tier2="Multiplication chart: read down each column.",
        steps="1. 1 × 28. 2. 2 × 14. 3. 3 no. 4. 4 × 7. 5. 5, 6 no. 6. 7 repeats: stop.",
        watch="Writing 3 × 9. Response: “3 × 9 is 27.”"),
    _gd(point="A square number has a middle factor.", say="“6 × 6: 6 pairs with itself.”",
        student="“36 has 9 factors.”",
        ell="Trace each arc with a finger.", tier2="Write the pairs first, then the rainbow.",
        steps="1. 1 and 36. 2. 2 and 18. 3. 3 and 12. 4. 4 and 9. 5. 6 in the middle.",
        watch="Writing 6 twice. Response: “6 is one factor. Write it once.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Factor bug for 22.", say="“Try 1, 2, 3 ...”", student="“The factors of 22 are 1, 2, 11 and 22.”",
        ell="Partner A tries, partner B checks.", tier2="Counters.",
        watch="Writing 2 × 12. Response: “2 × 12 is 24.”"),
    _gd(point="Check one factor.", say="“Is 42 in the 6 times table?”", student="“6 is a factor of 42 because 6 × 7 = 42.”",
        ell="Frame: “6 is a factor of 42 because ___.”", tier2="Multiplication chart: 6s column.",
        watch="Saying no. Response: “Count in 6s to 42.”"),
    _gd(point="All factors of an odd number.", say="“Is 2 a factor of an odd number?”", student="“The factors of 45 are 1, 3, 5, 9, 15 and 45.”",
        ell="Frame: “___ and ___ make 45.”", tier2="Forced choice for each: yes or no.",
        watch="Missing 3 and 15. Response: “Try 3: 3 × 15.”"),
    _gd(point="Factors, not multiples (Mo).", say="“Do 18, 27 and 36 divide 9?”", student="“Mo is wrong. Those are multiples of 9.”",
        ell="Frame: “Factors are ___. Multiples are ___.”", tier2="A T-chart: factors and multiples.",
        watch="Agreeing with Mo. Response: “Can 18 go into 9?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read factors from an array.",
        steps="1. Count the rows: 3. 2. Count in each row: 5. 3. 3 × 5 = 15.",
        tell="“Rows times columns.”", ell="Frame: “3 and 5 are factors of 15.”",
        tier2="Point to each row.", watch="Writing 3 + 5. Response: “Rows times columns.”"),
    _gd(point="Factor bug for 26.",
        steps="1. 1 × 26. 2. 2 × 13. 3. Try 3 to 12: no. 4. 13 repeats: stop.",
        tell="“Work up from 1.”", ell="Frame: “___ and ___ are a factor pair.”",
        tier2="Multiplication chart.", watch="Writing 2 × 12. Response: “2 × 12 is 24.”"),
    _gd(point="Spot factors.",
        steps="1. Does it divide 35 exactly? 2. Circle if yes. 3. Bigger than 35: no.",
        tell="“Factors are never bigger than the number.”", ell="Frame: “___ is a factor of 35.”",
        tier2="Multiplication chart.", watch="Circling 70. Response: “70 is a multiple of 35.”"),
    _gd(point="★★ All factors of 50.",
        steps="1. 1 × 50. 2. 2 × 25. 3. 5 × 10. 4. Try 3, 4, 6, 7: no. 5. List in order.",
        tell="“Write the pairs, then list in order.”", ell="Frame: “The factors of 50 are ___.”",
        tier2="Factor bug template.", watch="Missing 2 and 25. Response: “50 is even.”"),
    _gd(point="★★ Is 7 a factor?",
        steps="1. Count in 7s or use the chart. 2. 7 × 8 = 56. 3. Yes.",
        tell="“Find the fact.”", ell="Frame: “7 is a factor of 56 because ___.”",
        tier2="Multiplication chart: 7s column.", watch="Saying no. Response: “7 × 8 is?”"),
    _gd(point="★★ Compare numbers of factors.",
        steps="1. Factors of 44: 1, 2, 4, 11, 22, 44. 2. Factors of 49: 1, 7, 49. 3. Count and compare.",
        tell="“Find all of each, then count.”", ell="Frame: “___ has more factors than ___.”",
        tier2="Factor bugs for both.", watch="Saying 49 because it is bigger. Response: “Count the factors.”"),
    _gd(point="★★★ Work backwards from factors.", student="“2 × 3 × 7 = 42, so 42 works.”",
        steps="1. 2 × 3 × 7 = 42. 2. Is 42 2-digit? Yes. 3. Next: 84. 4. 126 is too big.",
        tell="“Which number has all of these factors?”", ell="Frame: “___ has factors 1, 2, 3 and 7.”",
        tier2="Check 21: is 2 a factor?", watch="Writing 21. Response: “Is 2 a factor of 21?”",
        reveals="Combines factors."),
    _gd(point="★★★ Exactly 2 factors.", student="“31 has only 1 and 31 as factors.”",
        steps="1. List 31 to 39. 2. Cross out even numbers and multiples of 3, 5, 7. 3. 31 and 37 are left.",
        tell="“Only 1 and itself.”", ell="Frame: “___ has exactly 2 factors.”",
        tier2="Check each number with a multiplication chart.", watch="Writing 33. Response: “3 × 11 = 33.”",
        reveals="Ready for prime numbers."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="All factors in order.", ell="Read the prompt aloud. Frame: “The factors of 54 are ___.”",
        tier2="Allow a multiplication chart.", watch="Missing 3 and 18. Response: “Try 3.”",
        reveals="Finds all factors: 1, 2, 3, 6, 9, 18, 27, 54."),
    _gd(point="1 and the number are always factors.", ell="Frame: “Tiny is wrong because 1 × 17 = ___.”",
        tier2="Allow 17 counters: make 1 row of 17.", watch="Agreeing with Tiny. Response: “Can you make 1 row of 17?”",
        reveals="Every number has 1 and itself as factors: 1 and 17."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money,
# test formats (multiple choice, true or false), a grid beside the multi-step problem, landscape answer boxes.
from lessons import coins_svg
from defs._yb25 import up, mc, tf_rows
L["prereq"][1] = dict(q=f'Circle the factor pair of 14.{mc(["2 × 7", "3 × 5", "4 × 4"])}', a="a) 2 × 7",
                      slide="Which is a factor pair of 14: 2 × 7, 3 × 5 or 4 × 4?",
                      guide=_gd(point="A factor pair multiplies to make the number: 2 × 7 = 14.", say="“Which one makes 14?”",
                                ell="Frame: “___ times ___ is 14.”", tier2="14 counters: make 2 equal rows.",
                                watch="Circling 3 × 5 (adds to 8? or is 15). Response: “Work out each one. Which is 14?”",
                                stuck="Gate: if this is not secure, make arrays with counters first."))
L["youdo"][3]["work"] = f'<p class="frame">1 × 50 = 50</p><p class="frame">2 × {BOX} = 50</p><p class="frame">5 × {BOX} = 50</p><div class="wline"></div>'
L["youdo"][5] = dict(stars=2, wide=True, prompt="Circle True or False.",
                     work=tf_rows("3 is a factor of 27.", "5 is a factor of 32.", "8 is a factor of 48."),
                     a="True (3 × 9), False (32 ÷ 5 = 6 r 2), True (8 × 6)",
                     guide=_gd(point="★★ True or false: a factor divides with no remainder.",
                               steps="1. Find the fact: 3 × 9 = 27. 2. 32 ÷ 5 has a remainder: false. 3. 8 × 6 = 48: true.",
                               tell="“Find the multiplication fact. No fact means false.”", ell="Frame: “It is true because ___ × ___ = ___.”",
                               tier2="Multiplication chart: read down the column.",
                               watch="Circling True for 5 and 32. Response: “Count in 5s: 30, 35. Is 32 there?”"))
up(L,
   warm4=[
       dict(q='<p class="big">9 × 6 =</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Find 47 × 10.<p class="frame">{BOX}</p>', a="470", slide="47 × 10 = ___", strand="Place value", when="last week"),
       dict(q='<p class="big">4,136 − 2,578 =</p>', a="1,558", slide="4,136 − 2,578 = ___", strand="Subtract", when="last month", calc=True),
       dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 10, 10], grade="Grade 4")}</div><p class="frame">QR {BOX}</p>',
            a="QR 0.95", slide="Find the total: 0.50, 0.25, 0.10 and 0.10.", strand="Money", when="last term"),
   ],
   student_intro="In this lesson we will find factors. Factors come in pairs that multiply to make the number.",
   strands=["multiply facts", "place value", "subtract", "money"],
   tier2="Read each box aloud. Allow a multiplication chart, grid paper and play coins (QR 0.50, 0.25, 0.10).",
   learn_intro="In this part we learn 3 words: factor, factor pair and product.",
   prereq=["In this problem we recall a multiplication fact.", "In this problem we choose a factor pair of 14.",
           "In this problem we check for a remainder."],
   ido=["In this problem we make arrays to find the factors of 21.", "In this problem we fill a factor bug for 28.",
        "In this problem we use a factor rainbow for 36."],
   wedo=["In this problem we fill a factor bug for 22.", "In this problem we check if 6 is a factor of 42.",
         "In this problem we find all the factors of 45.", "In this problem we check what Mo says."],
   youdo=["In this problem we read factors from an array.", "In this problem we fill a factor bug for 26.",
          "In this problem we circle the factors of 35.", "In this problem we find all the factors of 50.",
          "In this problem we check if 7 is a factor of 56.", "In this problem we decide true or false.",
          "In this problem we find a number from its factors.", "In this problem we find a number with exactly 2 factors."],
   exit=["In this problem we find all the factors of 54.", "In this problem we check what Tiny says about 17."])
L["guide"]["Check"] = L["guide"]["Check"].replace("A fact that makes 14: 2 × 7.", "Choose the factor pair of 14: 2 × 7.")
L["youdo"][6]["work"] = True    # multi-step: grid paper beside it
L["youdo"][7]["work"] = f'<p class="frame">{BOX} or {BOX}</p>'
# the multi-step problem goes last so it keeps a full grid beside it (Extra Practice when the sheet is full)
L["youdo"][6], L["youdo"][7] = L["youdo"][7], L["youdo"][6]
L["youdo"][7]["prompt"] = "A 2-digit number has 1, 2, 3 and 7 as factors. 1. Multiply 2 × 3 × 7. 2. Find the 2-digit numbers that work."
L["youdo"][4]["work"] = yes_no() + f'<p class="frame">7 × {BOX} = 56</p>'
L["youdo"][7]["multistep"] = True
