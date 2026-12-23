"""G4 · Common factors.
Sources: WRM Y5 Autumn Block 3 (Multiplication and division A) Step 4 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two lists of factors with the common
ones ringed and Venn diagrams to sort factors. Number pairs differ from the G5 Common factors lesson built from
the same WRM step."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import says_t
from defs._g5_w09 import venn, num_rows, LIST
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col

FL = lambda rows, ring=(): num_rows(rows, ring=ring, cell=52, fs=24, lw=196)

L = dict(
    id="G4_Common_factors", warm_h=30, check_h=46,
    tools=["counters", "multchart", "grid", "dots"],
    grade="Grade 4",
    title="Common factors",
    ican="I can find the common factors of two numbers.",
    ccss="4.OA.B.4, 6.NS.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 4",
    warm_domains=["Place value", "Subtract", "Money", "Fractions"],
    warm=[
        dict(low=dict(q=f'Round 2,748 to the nearest 100.<p class="big">{BOX}</p>', a="2,700", slide="Round 2,748 to the nearest 100."),
             high=dict(q=f'Round 463,512 to the nearest 1,000.<p class="big">{BOX}</p>', a="464,000", slide="Round 463,512 to the nearest 1,000.")),
        dict(low=dict(q=f'<p class="big">640 − 275 = {SBOX}</p>', a="365", slide="640 − 275 = ___"),
             high=dict(q=f'<p class="big">8,304 − 2,679 = {BOX}</p>', a="5,625", slide="8,304 − 2,679 = ___")),
        dict(low=dict(q=f'6 dimes + 2 nickels =<p class="big">{SBOX}¢</p>', a="70¢", slide="6 dimes + 2 nickels = ___¢"),
             high=dict(q=f'A ticket costs 65¢. You pay with 3 quarters. What is your change?<p class="big">{SBOX}¢</p>', a="10¢", slide="A ticket costs 65¢. You pay with 3 quarters. What is your change?")),
        dict(low=dict(q=f'Write &lt;, &gt; or =.<p class="big">4/6 {SBOX} 2/6</p>', a="&gt;", slide="Write <, > or =: 4/6 ○ 2/6"),
             high=dict(q=f'<p class="big">1/3 = {SBOX}/6</p>', a="2", slide="1/3 = ___/6")),
    ],
    prereq=[
        dict(q=f'Write all the factors of 15.{lines(1)}', a="1, 3, 5, 15", slide="Write all the factors of 15."),
        dict(q=f'Is 4 a factor of 30?{yes_no()}', a="No: 30 ÷ 4 = 7 r 2", slide="Is 4 a factor of 30?"),
        dict(q=f'Is 1 a factor of 13?{yes_no()}', a="Yes: 1 × 13 = 13", slide="Is 1 a factor of 13?"),
    ],
    intro=dict(
        vocab=[("common", "shared: in both lists"),
               ("common factor", "a factor of both numbers: 4 is a common factor of 12 and 16"),
               ("greatest common factor", "the biggest common factor: 4 for 12 and 16")],
        svg=venn("Factors of 12", "Factors of 16", left=(3, 6, 12), both=(1, 2, 4), right=(8, 16)),
        rule="A common factor is a factor of both numbers. List the factors of each number and ring the numbers in both lists. 1 is always a common factor.",
        stem="___ is a common factor of ___ and ___ because it is a factor of both.",
    ),
    ido=[
        dict(prompt="Find the common factors of 14 and 21.", svg=FL([("Factors of 14", [1, 2, 7, 14]), ("Factors of 21", [1, 3, 7, 21])], ring=(1, 7)),
             a="1 and 7",
             notes="SAY: 'Factors of 14: 1 × 14, 2 × 7. Factors of 21: 1 × 21, 3 × 7.' Ring the numbers in both lists: 1 and 7. SAY: '7 is a common factor of 14 and 21 because it is a factor of both.'"),
        dict(prompt="Sort the factors of 9 and 15 into the Venn diagram.", svg=venn("Factors of 9", "Factors of 15", outside=["1, 3, 5, 9, 15"], write=True),
             a="Factors of 9 only: 9. Both: 1, 3. Factors of 15 only: 5, 15",
             notes="THINK ALOUD for each number: 'Is 3 a factor of 9? Yes. Of 15? Yes. Middle.' 'Is 5 a factor of 9? No. Of 15? Yes. Right circle.' SAY: 'The middle holds the common factors: 1 and 3.'"),
        dict(prompt="Find the greatest common factor of 16 and 24.", svg=FL([("Factors of 16", [1, 2, 4, 8, 16]), ("Factors of 24", [1, 2, 3, 4, 6, 8, 12, 24])], ring=(1, 2, 4, 8)),
             a="Common factors 1, 2, 4, 8. The greatest common factor is 8",
             notes="List both sets of factors in order. Ring the common ones: 1, 2, 4, 8. ASK: 'Which is the greatest?' (8.) SAY: '8 is the greatest common factor of 16 and 24.'"),
    ],
    wedo=[
        dict(prompt="Find the common factors of 10 and 15.", svg=FL([("Factors of 10", [None] * 4), ("Factors of 15", [None] * 4)]), a="10: 1, 2, 5, 10. 15: 1, 3, 5, 15. Common factors: 1 and 5",
             notes="Partner A lists the factors of 10, partner B of 15. Ring numbers in both lists: 1 and 5. Both say the stem."),
        dict(prompt="Sort the factors of 12 and 18 into the Venn diagram.", svg=venn("Factors of 12", "Factors of 18", outside=["1, 2, 3, 4, 6, 9, 12, 18"], write=True),
             a="Factors of 12 only: 4, 12. Both: 1, 2, 3, 6. Factors of 18 only: 9, 18",
             notes="ASK for each number: 'Factor of 12? Factor of 18?' ASK: 'What is the greatest common factor?' (6.)"),
        dict(prompt="Which pairs have only one common factor? Circle them.", work=choices(["9 and 10", "6 and 8", "7 and 11", "4 and 12"]),
             a="9 and 10, 7 and 11 (their only common factor is 1)",
             notes="ASK: 'What is always a common factor?' (1.) For each pair, look for another: 6 and 8 share 2. 4 and 12 share 2 and 4. 9 and 10 and 7 and 11 share only 1."),
        dict(prompt="Sara has 20 dates. Omar has 28 dates. They each pack their dates into bags of the same size, with none left over. Circle the bag sizes that work for both.",
             work=choices(["2", "4", "5", "7"]), a="2 or 4 (common factors of 20 and 28). 5 is not a factor of 28. 7 is not a factor of 20",
             notes="ASK: 'Can 20 dates go into bags of 5? Can 28?' Test each size for both numbers. SAY: 'The bag size must be a common factor of 20 and 28.'"),
    ],
    youdo=[
        dict(stars=1, prompt="List the factors. Ring the common factors of 6 and 15.", svg=FL([("Factors of 6", [None] * 4), ("Factors of 15", [None] * 4)]), a="6: 1, 2, 3, 6. 15: 1, 3, 5, 15. Common factors: 1 and 3"),
        dict(stars=1, prompt="Sort the factors of 8 and 14 into the Venn diagram.", svg=venn("Factors of 8", "Factors of 14", outside=["1, 2, 4, 7, 8, 14"], write=True),
             a="Factors of 8 only: 4, 8. Both: 1, 2. Factors of 14 only: 7, 14"),
        dict(stars=1, prompt="Is 3 a common factor of 21 and 27?", work=yes_no() + f'<p class="frame">3 × {SBOX} = 21 and 3 × {SBOX} = 27</p>', a="Yes: 3 × 7 = 21 and 3 × 9 = 27"),
        dict(stars=2, prompt="Find the common factors of 22 and 33.", work=LIST("Factors of 22:", 24) + LIST("Factors of 33:", 24) + LIST("Common factors:", 22), a="1 and 11"),
        dict(stars=2, prompt="Find the common factors of 30 and 42.", work=LIST("Factors of 30:", 30) + LIST("Factors of 42:", 30) + LIST("Common factors:", 26), a="1, 2, 3 and 6"),
        dict(stars=2, prompt="What is the greatest common factor of 27 and 36?", work=lines(2) + f'<p class="big">{BOX}</p>', a="9 (common factors 1, 3, 9)"),
        dict(stars=3, prompt="Huda has 32 dates and 40 apricots. Huda puts them into bags so every bag is the same, with none left over. What is the greatest number of bags? What is in each bag?",
             work=lines(2) + f'<p class="frame">{BOX} bags, each with {BOX} dates and {BOX} apricots</p>', a="8 bags (the greatest common factor of 32 and 40), each with 4 dates and 5 apricots"),
        dict(stars=3, prompt="Mo says: “All the factors of 15 are also common factors of 15 and 45.” Do you agree? Explain.", work=yes_no() + lines(2),
             a="Agree: 15 is a factor of 45 (15 × 3 = 45), so every factor of 15 (1, 3, 5, 15) is also a factor of 45"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Find the common factors of 20 and 32.", a="1, 2 and 4"),
        dict(wide=True, work="", prompt="What is the greatest common factor of 28 and 42?", a="14 (common factors 1, 2, 7, 14)"),
    ],
)

# ---------- Guide D (Y5 Aut B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 4 · Common factors"
L["guide_url"] = "https://drive.google.com/file/d/13Ff0SiY3dmWe0Hzm2ZCj8tvKqGrYFu0O/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A common factor is a factor of both numbers; list the factors of each and find the numbers in both lists: “___ is a common factor of ___ and ___ because it is a factor of both.”</p>
<div class="dnm"><b>Do not miss:</b> 1 is a common factor of every pair. The greatest common factor is the biggest number in both lists.</div>
<h4>Key model</h4><p>Two ordered lists of factors with the common ones ringed, then a Venn diagram with the common factors in the middle.</p>
<h4>Avoid</h4><p>Mixing up common factors and common multiples. Listing factors in a random order: work up from 1.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, subtract, money, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>All factors of 15: 1, 3, 5, 15.</li><li>Is 4 a factor of 30? No.</li><li>Is 1 a factor of 13? Yes.</li></ul>
<div class="dnm"><b>Gate:</b> if listing factors is not secure, use factor bugs and a multiplication chart (read down the column) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>common</b> = shared, in both</li><li><b>common factor</b> = a factor of both numbers</li><li><b>greatest common factor</b> = the biggest one (White Rose says “highest common factor”; we use the CCSS words)</li></ul>
<h4>Teacher words</h4><ul><li>“Is it a factor of the first number? Of the second?”</li><li>“Which numbers are in both lists?”</li><li>“Which common factor is the greatest?”</li></ul>
<h4>Routine</h4><p>List the factors of each number in order, ring the numbers in both lists, then find the greatest.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>14 and 21: two lists, ring 1 and 7.</li><li>9 and 15: a Venn diagram.</li><li>16 and 24: the greatest common factor, 8.</li></ol>
<h4>Watch for</h4><ul><li><b>Forgets 1:</b> “1 is a factor of every number.”</li><li><b>Rings a factor of one number only:</b> “Is it in both lists?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A lists the factors of one number, partner B the other. Ring together and say the stem.</p>
<h4>Watch for</h4><ul><li><b>Says 9 and 10 have no common factors:</b> “What about 1?”</li><li><b>Bag size 5 for both:</b> “Can 28 dates go into bags of 5?”</li></ul>
<h4>If stuck</h4><p>Counters: can both numbers make equal rows of this size?</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and multiplication charts (read down the column) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: two lists and ringing common factors. Leave the ★★★ problems until two ★★ problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>20 and 32: 1, 2, 4. Shows: finds common factors.</li><li>28 and 42: 14. Shows: finds the greatest common factor.</li></ul>
<h4>Show call</h4><p>“Mo says 36 is a common factor of 36 and 72. True or false?” (True: 36 × 1 = 36 and 36 × 2 = 72.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a common factor of ___ and ___ because it is a factor of both.” “The greatest common factor is ___.”</p><h4>Support</h4><p>Counters, multiplication chart, factor bug template.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins, fraction strips and a place value chart ready.")
L["learn_guide"] = _gd(point="A common factor is a factor of both numbers.",
                       ell="Pre-teach 3 words: common, common factor, greatest common factor. Point to the middle of the Venn diagram.",
                       student="“4 is a common factor of 12 and 16 because it is a factor of both.” Rehearse: choral, partner, alone.",
                       tier2="Two lists in two colors. Multiplication chart.")
for p, g in zip(L["prereq"], [
    _gd(point="A factor divides 15 with no remainder; factors come in pairs (1 × 15, 3 × 5), so we find them 2 at a time.", say="“What times what makes 15?”",
        ell="Frame: “The factors of 15 are ___.”", tier2="Factor bug template.",
        watch="Missing 1 and 15. Response: “1 × 15 is a pair.”",
        stuck="Gate: if listing factors is not secure, practice with factor bugs first."),
    _gd(point="4 is a factor of 30 only if 30 shares into groups of 4 exactly; 4 × 7 = 28 and 4 × 8 = 32 jump over 30.", say="“Is 30 in the 4 times table?”",
        ell="Frame: “4 is not a factor of 30 because ___.”", tier2="Multiplication chart: 4s column.",
        watch="Saying yes. Response: “4 × 7 = 28, 4 × 8 = 32.”"),
    _gd(point="1 is a factor of every number because 1 group of 13 is 13.", say="“What is 1 × 13?”",
        ell="Frame: “1 is a factor of 13 because ___.”", tier2="13 counters in 1 row.",
        watch="Saying no. Response: “1 row of 13 is an array.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="A common factor must divide both numbers, so it is in both lists: 1 and 7.", say="“Which numbers are in both lists?”",
        student="“7 is a common factor of 14 and 21.”",
        ell="Point to each ringed number. Frame: “___ is in both lists.”", tier2="Two colors.",
        steps="1. Factors of 14. 2. Factors of 21. 3. Ring 1 and 7.",
        watch="Ringing 2 or 3. Response: “Is 2 a factor of 21?”"),
    _gd(point="The overlap of the circles is in both circles, so it holds the factors of both numbers.", say="“Factor of 9? Factor of 15?”",
        student="“3 goes in the middle because it is a factor of 9 and 15.”",
        ell="Frame: “___ goes in ___ because ___.”", tier2="Two yes or no questions for each number.",
        steps="1. Ask both questions for each number. 2. Both: middle. 3. One: its circle.",
        watch="Putting 1 in one circle. Response: “1 is a factor of both.”"),
    _gd(point="The greatest common factor is the biggest number that divides both: 8 divides 16 and 24, 16 does not divide 24.", say="“Which common factor is the greatest?”",
        student="“8 is the greatest common factor of 16 and 24.”",
        ell="Frame: “The greatest common factor is ___.”", tier2="Factor bugs for both numbers.",
        steps="1. List both. 2. Ring 1, 2, 4, 8. 3. The greatest is 8.",
        watch="Saying 24. Response: “Is 24 a factor of 16?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="1 and 5 divide both 10 and 15, so they are in both lists.", say="“Partner A: 10. Partner B: 15.”", student="“5 is a common factor of 10 and 15.”",
        ell="Partners say the lists aloud in turn.", tier2="Counters.",
        watch="Ringing 10 or 15. Response: “Is 15 a factor of 10?”"),
    _gd(point="Each number goes where it belongs: factor of 12 only, of 18 only, or of both (the overlap).", say="“Factor of 12? Factor of 18?”", student="“6 is the greatest common factor.”",
        ell="Frame: “___ goes in the middle because ___.”", tier2="Multiplication chart.",
        watch="Putting 9 in the middle. Response: “Is 9 a factor of 12?”"),
    _gd(point="1 is always a common factor; some pairs share nothing else, because no other number divides both.", say="“Is there a common factor other than 1?”", student="“9 and 10 have only 1 as a common factor.”",
        ell="Frame: “___ and ___ share only 1.”", tier2="List the factors of each.",
        watch="Circling 6 and 8. Response: “Is 2 a factor of both?”"),
    _gd(point="Equal bags with none left over means the bag size divides the number, so it must divide 20 and 28: a common factor.", say="“Can both amounts go into bags of this size?”", student="“Bags of 2 or 4 work for both.”",
        ell="Key words: same size, none left over.", tier2="20 and 28 counters to group.",
        watch="Choosing 5. Response: “Does 28 ÷ 5 have a remainder?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="A common factor must divide both numbers, so it is in both lists: 1 and 3.",
        steps="1. Factors of 6: 1, 2, 3, 6. 2. Factors of 15: 1, 3, 5, 15. 3. Ring 1 and 3.",
        tell="“Ring numbers in both lists.”", ell="Frame: “___ is a common factor of 6 and 15.”",
        tier2="Factor bug template.", watch="Ringing 5. Response: “Is 5 a factor of 6?”"),
    _gd(point="The overlap of the circles is in both circles, so it holds the factors of both numbers.",
        steps="1. Factor of 8? 2. Factor of 14? 3. Both: middle.",
        tell="“Ask two questions for each number.”", ell="Frame: “___ goes in the middle because ___.”",
        tier2="Multiplication chart.", watch="Putting 7 in the middle. Response: “Is 7 a factor of 8?”"),
    _gd(point="Check one common factor.",
        steps="1. 3 × 7 = 21. 2. 3 × 9 = 27. 3. Yes.",
        tell="“Find a fact for each number.”", ell="Frame: “3 is a common factor because ___.”",
        tier2="Multiplication chart: 3s column.", watch="Saying no for 27. Response: “3 × 9 is?”"),
    _gd(point="★★ Common factors of 22 and 33.",
        steps="1. Factors of 22: 1, 2, 11, 22. 2. Factors of 33: 1, 3, 11, 33. 3. Common: 1, 11.",
        tell="“List in order, then ring.”", ell="Frame: “The common factors are ___.”",
        tier2="Factor bugs.", watch="Missing 11. Response: “2 × 11 and 3 × 11.”"),
    _gd(point="★★ More factors to list.",
        steps="1. Factors of 30. 2. Factors of 42. 3. Ring 1, 2, 3, 6.",
        tell="“Work up from 1. Stop when pairs repeat.”", ell="Frame: “___ is a factor of both.”",
        tier2="Multiplication chart.", watch="Ringing 5. Response: “Is 5 a factor of 42?”"),
    _gd(point="★★ The greatest common factor.",
        steps="1. Factors of 27: 1, 3, 9, 27. 2. Factors of 36. 3. Common: 1, 3, 9. 4. Greatest: 9.",
        tell="“Biggest number in both lists.”", ell="Frame: “The greatest common factor is ___.”",
        tier2="Factor bugs for both.", watch="Writing 3. Response: “Is 9 a factor of both?”"),
    _gd(point="★★★ Greatest common factor in a story.", student="“8 bags, each with 4 dates and 5 apricots.”",
        steps="1. Bags must divide 32 and 40. 2. Common factors: 1, 2, 4, 8. 3. Greatest: 8. 4. 32 ÷ 8 and 40 ÷ 8.",
        tell="“The number of bags is a common factor.”", ell="Key words: greatest, same, none left over.",
        tier2="Counters in two colors.", watch="Writing 4 bags. Response: “Is there a greater common factor?”",
        reveals="Applies the greatest common factor."),
    _gd(point="★★★ Reason about factors.", student="“I agree because 15 is a factor of 45.”",
        steps="1. Factors of 15: 1, 3, 5, 15. 2. Is each a factor of 45? 3. Yes, because 45 = 15 × 3.",
        tell="“Check each factor of 15 with 45.”", ell="Frame: “I agree because ___.”",
        tier2="List factors of 45 too.", watch="Disagreeing. Response: “Is 5 a factor of 45? Is 15?”",
        reveals="Generalizes about factors."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Common factors divide both 20 and 32, so they are in both lists: 1, 2, 4.", ell="Read the prompt aloud. Frame: “The common factors are ___.”",
        tier2="Allow a multiplication chart.", watch="Writing 1 only. Response: “Is 2 a factor of both? 4?”",
        reveals="Finds common factors: 1, 2, 4."),
    _gd(point="The greatest common factor is the biggest number that divides both: 14 divides 28 and 42, 28 does not divide 42.", ell="Frame: “The greatest common factor is ___.”",
        tier2="Allow a multiplication chart.", watch="Writing 7. Response: “Is 14 a factor of both?”",
        reveals="Finds the greatest common factor: 14."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money (no US
# money in the warm-up), test formats (true or false, multiple choice), grid paper beside the multi-step problem.
from lessons import coins_svg
from defs._yb25 import up, mc, tf_rows
L["youdo"][2] = dict(stars=1, wide=True, prompt="Circle True or False.",
                     work=tf_rows("3 is a common factor of 21 and 27.", "2 is a common factor of 9 and 12.", "5 is a common factor of 15 and 40."),
                     a="True (3 × 7, 3 × 9), False (9 is odd), True (5 × 3, 5 × 8)",
                     guide=_gd(point="★ A common factor divides BOTH numbers with no remainder.",
                               steps="1. Does it divide the first number? 2. Does it divide the second number? 3. Both: True. Only one: False.",
                               tell="“Check both numbers. One is not enough.”", ell="Frame: “___ is a common factor because ___ × ___ = ___ and ___ × ___ = ___.”",
                               tier2="Multiplication chart: read down the column for each number.",
                               watch="Circling True for 2, 9 and 12 because 2 divides 12. Response: “Does 2 divide 9 too?”"))
L["youdo"][4] = dict(stars=2, prompt="Circle the common factor of 30 and 42.", work=mc(["5", "6", "7", "10"]), a="b) 6",
                     guide=_gd(point="★★ Multiple choice: test each choice on BOTH numbers. 6 × 5 = 30 and 6 × 7 = 42.",
                               steps="1. 5: divides 30, not 42. 2. 6: divides both. 3. 7: divides 42, not 30. 4. 10: divides 30, not 42. 5. Circle b) 6.",
                               tell="“Each choice must divide 30 AND 42.”", ell="Read the choices aloud. Frame: “6 is a factor of 30 and of 42.”",
                               tier2="Two lists side by side: factors of 30 and factors of 42.",
                               watch="Circling 5 or 10 (factors of 30 only). Response: “Check 42 too.”"))
L["youdo"][6]["multistep"] = True       # multi-step: grid paper beside it
up(L,
   warm4=[
       dict(q='<p class="big">6 × 8 =</p>', a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Write the value of the digit 7 in 4,723.<p class="frame">{BOX}</p>', a="700", slide="Write the value of the digit 7 in 4,723.", strand="Place value", when="last term"),
       dict(q='<p class="big">524 − 267 =</p>', a="257", slide="524 − 267 = ___", strand="Subtract", when="earlier grade", calc=True),
       dict(q=f'Find the total.<div class="vis">{coins_svg([25, 25, 25, 10, 5], grade="Grade 4")}</div><p class="frame">QR {BOX}</p>',
            a="QR 0.90", slide="Find the total: 0.25, 0.25, 0.25, 0.10 and 0.05.", strand="Money", when="last term"),
   ],
   student_intro="In this lesson we will find common factors. A common factor divides both numbers.",
   strands=["multiply facts", "place value", "subtract", "money"],
   tier2="Read each box aloud. Allow a multiplication chart, grid paper and play coins (QR 0.25, 0.10, 0.05).",
   learn_intro="In this part we learn 3 words: common, common factor and greatest common factor.",
   prereq=["In this problem we write all the factors of 15.", "In this problem we check if 4 is a factor of 30.",
           "In this problem we check if 1 is a factor of 13."],
   ido=["In this problem we find the common factors of 14 and 21.", "In this problem we sort factors into a Venn diagram.",
        "In this problem we find the greatest common factor of 16 and 24."],
   wedo=["In this problem we find the common factors of 10 and 15.", "In this problem we sort the factors of 12 and 18.",
         "In this problem we find pairs with only 1 common factor.", "In this problem we find bag sizes for dates."],
   youdo=["In this problem we ring the common factors of 6 and 15.", "In this problem we sort the factors of 8 and 14.",
          "In this problem we decide true or false.", "In this problem we find the common factors of 22 and 33.",
          "In this problem we choose the common factor of 30 and 42.", "In this problem we find the greatest common factor of 27 and 36.",
          "In this problem we pack dates and apricots into bags.", "In this problem we check what Mo says."],
   exit=["In this problem we find the common factors of 20 and 32.", "In this problem we find the greatest common factor of 28 and 42."])
# Venn diagrams: big pictures (students write the numbers in the circles), not small write-in tracks
from defs._yb18 import nc
for p, a, b, nums in ((L["ido"][1], "Factors of 9", "Factors of 15", "1, 3, 5, 9, 15"),
                      (L["wedo"][1], "Factors of 12", "Factors of 18", "1, 2, 3, 4, 6, 9, 12, 18"),
                      (L["youdo"][1], "Factors of 8", "Factors of 14", "1, 2, 4, 7, 8, 14")):
    p["svg"] = nc(venn(a, b, w=460, h=300, fs=30))
    p["prompt"] = f"Sort the {a.lower()} and {b[11:]} into the Venn diagram: {nums}."


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd(support=s)


AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda c: {"k": "multchart", "col": c, "upTo": 12}


def _cf(a, b, common, extra=None):
    """support card for a common-factor problem with numbers a and b."""
    return _S([f"Take {a} counters. Make every array you can (1 row, 2 rows, 3 rows ...). Each row count that works is a factor.",
               f"Do the same with {b} counters.", f"Put a cube on each number that worked for both: {common}."],
              [f"Draw 2 lists in 2 colors: factors of {a}, factors of {b}.", "Draw a ring around each number in both lists."],
              f"“A common factor makes equal rows for {a} AND for {b}.”", [AR(1, a), MC(b if b <= 12 else a if a <= 12 else 12)], extra)


_add_support(L, {
    "prereq": [
        _S(["Take 15 counters.", "Make arrays: 1 row of 15, 3 rows of 5.", "2 rows and 4 rows leave counters over."],
           ["Draw a factor bug: 1 and 15 on the outside legs, 3 and 5 inside."], "“Factors come in pairs. Each pair makes an array.”", [AR(3, 5)]),
        _S(["Take 30 counters.", "Make rows of 4.", "7 rows use 28; 2 counters are left over."], ["Count in 4s on a number line: 28, 32. 30 is not on it."],
           "“A remainder means 4 is not a factor of 30.”", [{"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2}]),
        _S(["Take 13 counters.", "Put them in 1 row.", "1 row of 13 works with none left."], ["Draw 1 row of 13 dots."], "“1 × 13 = 13, so 1 is a factor.”", [AR(1, 13)]),
    ],
    "ido": [
        _cf(14, 21, "1 and 7"),
        _S(["Write 1, 3, 5, 9 and 15 on cards.", "Draw 2 hoops that overlap on the table.", "Ask 2 questions per card and place it."],
           ["Draw the 2 circles.", "Overlap: 1, 3. Only 9: 9. Only 15: 5, 15."], "“The overlap is in both circles, so it holds the common factors.”",
           [{"k": "sorter"}, MC(3)]),
        _cf(16, 24, "1, 2, 4 and 8; the greatest is 8"),
    ],
    "wedo": [
        _cf(10, 15, "1 and 5"),
        _S(["Write 1, 2, 3, 4, 6, 9, 12 and 18 on cards.", "Put 2 hoops on the table, overlapping.", "Place each card: 12 only, 18 only, or both."],
           ["Draw the Venn diagram.", "Middle: 1, 2, 3, 6. Only 12: 4, 12. Only 18: 9, 18."], "“Middle means a factor of 12 and of 18.”", [{"k": "sorter"}, MC(6)]),
        _S(["Take 9 and 10 counters.", "Try rows of 2, 3, 5 for both.", "Only rows of 1 work for both."], ["List factors of each pair.", "Ring the shared numbers."],
           "“1 is always shared. Look for another.”", [AR(3, 3), AR(2, 5)]),
        _S(["Take 20 and 28 counters.", "Put them in bags of 2, then 4, 5, 7.", "Keep the sizes with none left for both."],
           ["Draw bars of 20 and 28.", "Cut each into equal parts of 4: 5 parts and 7 parts."], "“The bag size must divide 20 and 28.”",
           [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "equalgroups", "groups": 7, "each": 4, "total": 28}]),
    ],
    "youdo": [
        _cf(6, 15, "1 and 3"),
        _S(["Write 1, 2, 4, 7, 8, 14 on cards.", "Place each card in 2 overlapping hoops."], ["Middle: 1, 2. Only 8: 4, 8. Only 14: 7, 14."],
           "“Ask: factor of 8? Factor of 14?”", [{"k": "sorter"}, MC(2)]),
        _S(["Take 21 and 27 counters. Make rows of 3.", "Take 9 and 12. Make rows of 2: 9 leaves 1.", "Take 15 and 40. Make rows of 5."],
           ["Write a fact for each number: 3 × 7, 3 × 9.", "No fact means False."], "“Both numbers must work.”", [MC(3), MC(5)]),
        _cf(22, 33, "1 and 11"),
        _S(["Take 30 and 42 counters.", "Try rows of 5, 6, 7 and 10 for both.", "Only rows of 6 work for both."],
           ["Draw 2 lists of factors.", "Ring the choices in both lists."], "“The answer must divide 30 AND 42.”", [MC(6), AR(5, 6)]),
        _cf(27, 36, "1, 3 and 9; the greatest is 9"),
        _S(["Take 32 red and 40 yellow counters.", "Share both into 8 bags.", "Each bag: 4 red, 5 yellow, none left."],
           ["Draw 2 bars: 32 and 40.", "Cut both into 8 equal parts."], "“The number of bags must divide 32 and 40.”",
           [{"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 8, "each": "?", "answer": 5}]),
        _S(["Take 45 counters. Make 3 groups of 15.", "Any equal rows of 15 also fit each group of 15.", "So 1, 3, 5, 15 divide 45 too."],
           ["Draw a bar of 45 cut into 3 bars of 15."], "“15 is a factor of 45, so all factors of 15 divide 45.”", [AR(3, 15)]),
    ],
    "exit": [
        _cf(20, 32, "1, 2 and 4"),
        _cf(28, 42, "1, 2, 7 and 14; the greatest is 14"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="We find 6 × 8.", steps=["6 groups of 8.", "5 × 8 = 40, add 1 more 8.", "40 + 8 = 48."], point="6 × 8 is 5 eights and 1 more eight.",
        ell="Frame: “6 groups of 8 is ___.”", tier2="Array of 6 rows of 8.", watch="Writing 42. Response: “Count in 8s.”", tools=[AR(6, 8)],
        support=_S(["Make 6 rows of 8 counters.", "Count 5 rows: 40. Add 8."], ["Draw a 6 by 8 array.", "Split it into 5 rows and 1 row."], "“5 eights and 1 more eight.”", [AR(6, 8)])),
    _gd(intro="We find the value of the 7 in 4,723.", steps=["Find the 7.", "It is in the hundreds place.", "Its value is 700."], point="A digit's value depends on its place: 7 hundreds is 700.",
        ell="Frame: “The 7 is in the ___ place. Its value is ___.”", tier2="Place value chart.", watch="Writing 7. Response: “7 what?”",
        tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4723}],
        support=_S(["Build 4,723 with place value counters.", "Point to the 7 counters in the hundreds."], ["Draw the chart. Write 4, 7, 2, 3 in it."], "“7 hundreds is 700.”",
                   [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4723}])),
    _gd(intro="We subtract 267 from 524.", steps=["Ones: exchange 1 ten: 14 − 7 = 7.", "Tens: exchange 1 hundred: 11 − 6 = 5.", "Hundreds: 4 − 2 = 2."],
        point="Exchanging keeps the number the same: 524 is also 4 hundreds, 11 tens, 14 ones.", ell="Frame: “I exchange 1 ___ for 10 ___.”", tier2="Base-10 blocks.",
        watch="Taking 4 from 7. Response: “Top minus bottom. Exchange first.”", tools=[{"k": "column", "op": "-", "a": 524, "b": 267}],
        support=_S(["Build 524 with base-10 blocks.", "Exchange, then take away 267."], ["Draw 524 as hundreds, tens and ones. Cross out 267."], "“524 − 267 = 257.”",
                   [{"k": "column", "op": "-", "a": 524, "b": 267}])),
    _gd(intro="We find the total of 5 coins.", steps=["3 × 0.25 = QR 0.75.", "Add 0.10: QR 0.85.", "Add 0.05: QR 0.90."], point="Count the biggest coins first, then count on.",
        ell="Frame: “The total is QR ___.”", tier2="Play coins.", watch="Writing QR 0.70. Response: “Count on from 0.75.”",
        tools=[{"k": "coins", "coins": [25, 25, 25, 10, 5], "grade": "Grade 4"}],
        support=_S(["Lay out play coins 0.25, 0.25, 0.25, 0.10, 0.05.", "Count on: 0.25, 0.50, 0.75, 0.85, 0.90."], ["Draw a number line 0 to 1. Jump 0.25 three times, then 0.10 and 0.05."],
                   "“Count on from the biggest coin.”", [{"k": "coins", "coins": [25, 25, 25, 10, 5], "grade": "Grade 4"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 8, "split": "place"}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4723}, {"k": "arrowcards", "n": 4723, "split": True}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4723]}],
        [{"k": "column", "op": "-", "a": 524, "b": 267}, {"k": "base10", "a": 524, "b": 267, "op": "-"}, {"k": "pvchart", "digits": "524"}],
        [{"k": "coins", "coins": [25, 25, 25, 10, 5], "grade": "Grade 4"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 25, 25, 10, 5], "unit": "dh", "answer": 90}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 15}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": 30}, {"k": "sharemat", "total": 30, "groups": 7, "mode": "share", "answer": 4}],
        [{"k": "array", "rows": 1, "cols": 13, "showTotal": True}, {"k": "factorpairs", "n": 13}, {"k": "areamodel", "a": 1, "b": 13, "split": "place"}],
    ],
    "ido": [
        [{"k": "array", "rows": 1, "cols": 14, "showTotal": True}, {"k": "factorpairs", "n": 14}, {"k": "multchart", "col": 12, "upTo": 12}],
        [{"k": "sorter"}, {"k": "multchart", "col": 3, "upTo": 12}],
        [{"k": "array", "rows": 1, "cols": 16, "showTotal": True}, {"k": "factorpairs", "n": 16}, {"k": "multchart", "col": 12, "upTo": 12}],
    ],
    "wedo": [
        [{"k": "array", "rows": 1, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 10}, {"k": "multchart", "col": 10, "upTo": 12}],
        [{"k": "sorter"}, {"k": "multchart", "col": 6, "upTo": 12}],
        [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 9}, {"k": "multchart", "col": 3, "hit": [3, 3]}],
        [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 4, "total": 20}],
    ],
    "youdo": [
        [{"k": "array", "rows": 1, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 6}, {"k": "multchart", "col": 6, "upTo": 12}],
        [{"k": "sorter"}, {"k": "multchart", "col": 2, "upTo": 12}],
        [{"k": "multchart", "col": 3, "upTo": 12}, {"k": "countingstick", "step": 3}],
        [{"k": "array", "rows": 1, "cols": 22, "showTotal": True}, {"k": "factorpairs", "n": 22}, {"k": "multchart", "col": 12, "upTo": 12}],
        [{"k": "multchart", "col": 6, "upTo": 12}, {"k": "factorpairs", "n": 30}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "array", "rows": 1, "cols": 27, "showTotal": True}, {"k": "factorpairs", "n": 27}, {"k": "multchart", "col": 12, "upTo": 12}],
        [{"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}, {"k": "barbuilder", "story": "Huda has 32 dates and 40 apricots. Huda puts them into bags so every bag is the same, with none left over. What is the greatest number of bags? What is in each bag?", "target": {"mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}}],
        [{"k": "array", "rows": 3, "cols": 15, "showTotal": True}, {"k": "factorpairs", "n": 45}, {"k": "areamodel", "a": 3, "b": 15, "split": "place"}],
    ],
    "exit": [
        [{"k": "array", "rows": 1, "cols": 20, "showTotal": True}, {"k": "factorpairs", "n": 20}, {"k": "multchart", "col": 12, "upTo": 12}],
        [{"k": "array", "rows": 1, "cols": 28, "showTotal": True}, {"k": "factorpairs", "n": 28}, {"k": "multchart", "col": 12, "upTo": 12}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4723}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4723}),
        ([{"k": "base10", "a": 524, "b": 267, "op": "-"}, {"k": "pvchart", "digits": "524"}], {"k": "column", "op": "-", "a": 524, "b": 267}),
        ({"k": "coins", "coins": [25, 25, 25, 10, 5], "grade": "Grade 4"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 25, 25, 10, 5], "unit": "dh", "answer": 90}),
    ],
    "prereq": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 15}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": 30}),
        ({"k": "array", "rows": 1, "cols": 13, "showTotal": True}, {"k": "array", "rows": 1, "cols": 13, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 1, "cols": 14, "showTotal": True}, {"k": "multchart", "col": 12, "upTo": 12}),
        ({"k": "sorter"}, {"k": "multchart", "col": 3, "upTo": 12}),
        ({"k": "array", "rows": 1, "cols": 16, "showTotal": True}, {"k": "multchart", "col": 12, "upTo": 12}),
    ],
    "wedo": [
        ({"k": "array", "rows": 1, "cols": 10, "showTotal": True}, {"k": "multchart", "col": 10, "upTo": 12}),
        ({"k": "sorter"}, {"k": "multchart", "col": 6, "upTo": 12}),
        ({"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 4, "total": 20}),
    ],
    "youdo": [
        ({"k": "array", "rows": 1, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "upTo": 12}),
        ({"k": "sorter"}, {"k": "multchart", "col": 2, "upTo": 12}),
        ({"k": "multchart", "col": 3, "upTo": 12}, {"k": "multchart", "col": 5, "upTo": 12}),
        ({"k": "array", "rows": 1, "cols": 22, "showTotal": True}, {"k": "multchart", "col": 12, "upTo": 12}),
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "upTo": 12}),
        ({"k": "array", "rows": 1, "cols": 27, "showTotal": True}, {"k": "multchart", "col": 12, "upTo": 12}),
        ({"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}, {"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}),
        ({"k": "array", "rows": 3, "cols": 15, "showTotal": True}, {"k": "factorpairs", "n": 45}),
    ],
    "exit": [
        ({"k": "array", "rows": 1, "cols": 20, "showTotal": True}, {"k": "multchart", "col": 12, "upTo": 12}),
        ({"k": "array", "rows": 1, "cols": 28, "showTotal": True}, {"k": "multchart", "col": 12, "upTo": 12}),
    ],
})
# ---- end best tools ----

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Common factors and the greatest common factor are Grade 6 (6.NS.B.4); factor pairs (4.OA.B.4) are taught in Factors and Factor pairs."
