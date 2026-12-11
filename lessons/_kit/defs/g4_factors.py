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
        dict(q=f'Does 18 ÷ 4 have a remainder? Circle.{yes_no()}', a="Yes: 18 ÷ 4 = 4 r 2", slide="Does 18 ÷ 4 have a remainder?"),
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
        dict(prompt="Is 6 a factor of 42? Circle. Complete.", work=yes_no() + f'<p class="frame">6 × {SBOX} = 42</p>', a="Yes: 6 × 7 = 42",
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
        dict(stars=2, prompt="Find all the factors of 50.", work=lines(2) + LIST("Factors of 50:", 30), a="1 × 50, 2 × 25, 5 × 10. Factors: 1, 2, 5, 10, 25, 50"),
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
# the boxes carry their answers: read in order from "1, 2, 5, 10, 25, 50" they came out as 2 × 10 and 5 × 25 (wrong)
L["youdo"][3]["work"] = ('<p class="frame">1 × 50 = 50</p><p class="frame">2 × <span class="box" data-an="25"></span> = 50</p>'
                         '<p class="frame">5 × <span class="box" data-an="10"></span> = 50</p><div class="wline"></div>')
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
       dict(q='<p class="big">736 − 258 =</p>', a="478", slide="736 − 258 = ___", strand="Subtract", when="last month", calc=True),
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


# ---------- QA qw5 b03 (27 Nov): tools pre-loaded on every problem, Visual / concrete support card, warm-up notes (Tim, 25 Nov 1-3)
AR = lambda r, c, **k: {"k": "array", "rows": r, "cols": c, **k}
MCH = lambda c, **k: {"k": "multchart", "col": c, **k}
CN = lambda n, rows=None: dict({"k": "counters", "n": n}, **({"rows": rows} if rows else {}))
EG = lambda g, e, r=0: dict({"k": "equalgroups", "groups": g, "each": e, "total": g * e + r}, **({"remainder": r} if r else {}))
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)
def PAIRS(n, pairs):
    """support card for 'find all the factors of n' with its factor pairs."""
    ps = ", ".join(f"{a} × {b}" for a, b in pairs)
    return SP([f"Take {n} counters.", "Try to make 1 equal row, then 2, 3, 4 ... equal rows.", f"Each way with none left over is a factor pair: {ps}."],
              [f"Draw the arrays: {ps}.", "Write the pairs on a factor rainbow, outside in."],
              "“A factor makes equal rows with none left over.”", [CN(n), AR(*pairs[-1], showTotal=True)])
TT = {
    "prereq": [([MCH(3, hit=[9, 3]), AR(9, 3, showTotal=True)], SP(["Make 9 groups of 3 counters.", "Count in 3s: 27."], ["Draw a 9 by 3 array."], "“9 threes is 27.”", [EG(9, 3)])),
               ([AR(2, 7, showTotal=True), CN(14, 7)], SP(["Put 14 counters in 2 equal rows.", "Each row has 7: 2 × 7."], ["Draw 2 rows of 7.", "3 × 5 and 4 × 4 make 15 and 16."], "“A factor pair multiplies to make 14.”", [CN(14, 7), AR(2, 7)])),
               ([EG(4, 4, 2), CN(18, 4)], SP(["Put 18 counters in rows of 4.", "4 rows, and 2 are left over."], ["Count in 4s on a number line: 16, 20. 18 is not there."], "“Left over means a remainder.”", [EG(4, 4, 2), {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""]], "marks": [18]}]))],
    "ido": [([AR(3, 7, showTotal=True), CN(21)], PAIRS(21, [(1, 21), (3, 7)])),
            ([AR(4, 7, showTotal=True), MCH(7)], PAIRS(28, [(1, 28), (2, 14), (4, 7)])),
            ([AR(6, 6, showTotal=True), AR(4, 9, showTotal=True)], PAIRS(36, [(1, 36), (2, 18), (3, 12), (4, 9), (6, 6)]))],
    "wedo": [([AR(2, 11, showTotal=True), CN(22)], PAIRS(22, [(1, 22), (2, 11)])),
             ([MCH(6, hit=[7, 6]), AR(6, 7, showTotal=True)], SP(["Make groups of 6 counters until you have 42.", "7 groups: 6 × 7 = 42."], ["Count in 6s on a number line to 42."], "“42 is in the 6 times table, so 6 is a factor.”", [EG(7, 6), MCH(6, hit=[7, 6])])),
             ([AR(5, 9, showTotal=True), AR(3, 15, showTotal=True)], PAIRS(45, [(1, 45), (3, 15), (5, 9)])),
             ([AR(3, 3, showTotal=True), MCH(9)], SP(["Take 9 counters. Make equal rows: 1 row of 9, 3 rows of 3.", "You cannot make 18 rows from 9 counters."], ["Draw 9 as arrays: 1 × 9 and 3 × 3.", "18, 27, 36 are in the 9s column: multiples."], "“Factors make 9. Multiples are made from 9.”", [CN(9, 3), MCH(9)]))],
    "youdo": [([AR(3, 5, showTotal=True)], SP(["Build the array: 3 rows of 5 counters."], ["Draw the array. Write 3 × 5 under it."], "“Rows times columns: 3 × 5 = 15.”", [AR(3, 5, showTotal=True)])),
              ([AR(2, 13, showTotal=True), CN(26)], PAIRS(26, [(1, 26), (2, 13)])),
              ([AR(5, 7, showTotal=True), MCH(5), MCH(7)], PAIRS(35, [(1, 35), (5, 7)])),
              ([AR(5, 10, showTotal=True), AR(2, 25)], PAIRS(50, [(1, 50), (2, 25), (5, 10)])),
              ([MCH(7, hit=[8, 7]), AR(7, 8, showTotal=True)], SP(["Make groups of 7 counters until you have 56.", "8 groups: 7 × 8 = 56."], ["Count in 7s: 7, 14 ... 56."], "“56 is in the 7s, so 7 is a factor.”", [EG(8, 7), MCH(7, hit=[8, 7])])),
              ([AR(3, 9, showTotal=True), EG(6, 5, 2), AR(8, 6, showTotal=True)], SP(["Make 27 counters into rows of 3: none left.", "32 into rows of 5: 2 left over.", "48 into rows of 8: none left."], ["Draw the 3 arrays. Circle any left over."], "“No left over means it is a factor.”", [AR(3, 9), EG(6, 5, 2), AR(6, 8)])),
              ([{"k": "hundred", "window": [31, 40], "shade": [31, 37]}, MCH(3)], SP(["Take 31 to 39 counters, one number at a time.", "Try rows of 2, 3, 5, 7: 31 and 37 only make 1 row."], ["Shade 30 to 40 on a 100 square. Cross out evens and multiples of 3, 5, 7."], "“Exactly 2 factors: 1 and the number.”", [{"k": "hundred", "window": [31, 40]}, CN(31)])),
              ([{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, MCH(7)], SP(["Make 2 rows of 3 counters (6), then 7 of those groups.", "42 counters: 2, 3 and 7 all make equal rows."], ["Write 2 × 3 = 6, then 6 × 7 = 42.", "Double it: 84. 126 has 3 digits."], "“A number with 2, 3 and 7 as factors is a multiple of 42.”", [AR(6, 7, showTotal=True), EG(2, 42)]))],
    "exit": [([AR(6, 9, showTotal=True), AR(2, 27)], PAIRS(54, [(1, 54), (2, 27), (3, 18), (6, 9)])),
             ([CN(17), AR(1, 17)], SP(["Take 17 counters.", "Only 1 row of 17 works."], ["Draw the array 1 × 17."], "“Every number has 1 and itself as factors.”", [CN(17), AR(1, 17)]))],
}
for sec, lst in TT.items():
    assert len(lst) == len(L[sec]), sec
    for p, (tools, sup) in zip(L[sec], lst):
        p["guide"] = _gd(tools=tools) + p["guide"] + _gd(support=sup)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 by 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 54."], point="9 × 6 is 1 six less than 10 × 6.",
        ell="Frame: “9 groups of 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 56. Response: “60 take away 6.”",
        tools=[MCH(6, hit=[9, 6]), AR(9, 6, showTotal=True)],
        support=SP(["Make 9 rows of 6 counters.", "Add 1 row: 60. Take it away: 54."], ["Draw a 10 by 6 array. Cross out 1 row."], "“9 sixes is 10 sixes take away 6.”", [AR(9, 6)])),
    _gd(intro="In this box we multiply 47 by 10.", steps=["Put 47 in a place value chart.", "× 10: each digit moves 1 place left.", "A 0 holds the ones: 470."], point="× 10 makes each digit 10 times bigger, so it moves 1 place left.",
        ell="Frame: “47 tens is ___.”", tier2="Place value chart.", watch="Writing 4,710 or 57. Response: “10 groups of 47.”",
        tools=[{"k": "pvchart", "digits": 470, "cols": ["H", "T", "O"]}],
        support=SP(["Make 47 with 4 tens and 7 ones.", "Swap each piece for one 10 times bigger: 4 hundreds and 7 tens."], ["Draw the chart. Arrows move 4 and 7 one place left."], "“10 times bigger: the digits move left, 0 holds the ones.”", [{"k": "pvchart", "digits": 47, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 470}])),
    _gd(intro="In this box we subtract 258 from 736.", steps=["Ones: 6 − 8, exchange 1 ten: 16 − 8 = 8.", "Tens: 2 − 5, exchange 1 hundred: 12 − 5 = 7.", "Hundreds: 6 − 2 = 4. 478."],
        point="Exchange 1 ten for 10 ones when there are not enough ones: the number stays the same.", ell="Frame: “I exchange 1 ___ for 10 ___.”", tier2="Place value counters.",
        watch="Writing 522 (smaller from bigger). Response: “Top take away bottom. Exchange.”", tools=[{"k": "column", "op": "-", "a": 736, "b": 258}],
        support=SP(["Build 736 with place value counters.", "Exchange, then take away 258."], ["Open number line: 258 + 42 = 300, + 436 = 736.", "42 + 436 = 478."], "“Exchanging keeps the value the same.”",
                   [{"k": "pvchart", "digits": 736}, {"k": "numberline", "from": 258, "to": 736, "open": True, "jumps": [[258, 300, "+42"], [300, 736, "+436"]]}])),
    _gd(intro="In this box we add the coins.", steps=["0.50 + 0.25 = 0.75.", "0.75 + 0.10 = 0.85.", "0.85 + 0.10 = 0.95: QR 0.95."], point="Add the biggest coin first, then count on.",
        ell="Frame: “The total is QR ___.”", tier2="Play coins.", watch="Writing QR 0.85 (missed a coin). Response: “Touch each coin as you add it.”",
        tools=[{"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 4"}],
        support=SP(["Lay out play coins 0.50, 0.25, 0.10, 0.10.", "Count on from the biggest: 0.50, 0.75, 0.85, 0.95."], ["Number line in 0.05s from 0 to 1: jumps of 0.50, 0.25, 0.10, 0.10."], "“Start with the biggest coin and count on.”", [{"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 4"}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "pvchart", "digits": 470, "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 470, "split": True}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [470]}],
        [{"k": "column", "op": "-", "a": 736, "b": 258}, {"k": "base10", "a": 736, "b": 258, "op": "-"}, {"k": "pvchart", "digits": 736}],
        [{"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 4"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 25, 10, 10], "unit": "dh", "answer": 95}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 3, "hit": [9, 3]}, {"k": "factorpairs", "n": 27}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}],
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 14}, {"k": "multchart", "col": 7, "hit": [2, 7]}],
        [{"k": "equalgroups", "groups": 4, "each": 4, "total": 18, "remainder": 2}, {"k": "counters", "n": 18, "rows": 4}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 4, "each": "?", "answer": "4 r 2"}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 21}, {"k": "multchart", "col": 7, "hit": [3, 7]}],
        [{"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 28}, {"k": "multchart", "col": 7}],
        [{"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 36}, {"k": "multchart", "col": 6, "hit": [6, 6]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 2, "cols": 11, "showTotal": True}, {"k": "factorpairs", "n": 22}, {"k": "multchart", "col": 11, "hit": [2, 11]}],
        [{"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "factorpairs", "n": 42}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
        [{"k": "array", "rows": 5, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 45}, {"k": "multchart", "col": 9, "hit": [5, 9]}],
        [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 9}, {"k": "multchart", "col": 9}],
    ],
    "youdo": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 15}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "array", "rows": 2, "cols": 13, "showTotal": True}, {"k": "factorpairs", "n": 26}, {"k": "counters", "n": 26}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 35}, {"k": "multchart", "col": 5}],
        [{"k": "array", "rows": 5, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 50}, {"k": "multchart", "col": 10, "hit": [5, 10]}],
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "factorpairs", "n": 56}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 27}, {"k": "multchart", "col": 9, "hit": [3, 9]}],
        [{"k": "hundred", "window": [31, 40], "shade": [31, 37]}, {"k": "multchart", "col": 3}, {"k": "counters", "n": 31}],
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 42}, {"k": "multchart", "col": 7}],
    ],
    "exit": [
        [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 54}, {"k": "multchart", "col": 9, "hit": [6, 9]}],
        [{"k": "counters", "n": 17}, {"k": "factorpairs", "n": 17}, {"k": "array", "rows": 1, "cols": 17}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6}, {"k": "array", "rows": 9, "cols": 6}),
        ({"k": "pvchart", "digits": 47, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 47, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 736}, {"k": "numberline", "from": 258, "to": 736, "open": True, "jumps": [[258, 300, "+42"], [300, 736, "+436"]]}),
        ({"k": "coins", "coins": [50, 25, 10, 10], "grade": "Grade 4"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 25, 10, 10], "unit": "dh", "answer": 95}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 9, "each": 3, "total": 27}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 7}, {"k": "array", "rows": 2, "cols": 7}),
        ({"k": "counters", "n": 18, "rows": 4}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""]], "marks": [18]}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "array", "rows": 2, "cols": 11, "showTotal": True}, {"k": "array", "rows": 2, "cols": 11, "showTotal": True}),
        ([{"k": "sharemat", "total": 42, "groups": 7, "mode": "share", "answer": 6}, {"k": "equalgroups", "groups": 7, "each": 6, "total": 42}], {"k": "equalgroups", "groups": 7, "each": 6, "total": 42}),
        ({"k": "array", "rows": 5, "cols": 9, "showTotal": True}, {"k": "array", "rows": 5, "cols": 9, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "array", "rows": 3, "cols": 3, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 13, "showTotal": True}, {"k": "array", "rows": 2, "cols": 13, "showTotal": True}),
        ({"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "array", "rows": 5, "cols": 10, "showTotal": True}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}),
        ([{"k": "sharemat", "total": 56, "groups": 8, "mode": "share", "answer": 7}, {"k": "equalgroups", "groups": 8, "each": 7, "total": 56}], {"k": "equalgroups", "groups": 8, "each": 7, "total": 56}),
        ({"k": "array", "rows": 3, "cols": 9}, {"k": "array", "rows": 3, "cols": 9}),
        ({"k": "counters", "n": 31}, {"k": "hundred", "window": [31, 40]}),
        ({"k": "equalgroups", "groups": 2, "each": 42, "total": 84}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
    ],
    "exit": [
        ({"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 17}, {"k": "array", "rows": 1, "cols": 17}),
    ],
})
# ---- end best tools ----
