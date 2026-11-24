"""G4 · Solve problems with multiplication.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 6 teaching slides, worksheet, TA pre-teach,
answers, and its Guide D teaching guide (Curriculum Hub). Numbers are kept close to WRM but problems are shortened
for SPED/ELL. Pictures are redrawn as svg: bar models for the word problems, an area bar for × 99 / × 101
(× 100 then adjust), and the factor-pair steps as write-in frames."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs._g4_fractions import eqm, says, row, col
from defs._g4_problems import S, bar_model, adjust_bar, BLUE, LORANGE

ANS = lambda unit: f'<p class="frame" style="line-height:10mm">Answer: {SBOX} {unit}</p>'

L = dict(
    id="G4_Solve_problems_with_multiplication", warm_h=30, check_h=50,
    tools=["grid", "multchart", "pvchart", "counters"],
    grade="Grade 4",
    title="Solve problems with multiplication",
    ican="I can choose a quick way to multiply and solve a word problem.",
    ccss="4.OA.A.3",
    wrm="WRM Year 5 · Spring Block 1 · Step 6",
    warm_domains=["Fractions", "Time", "Money", "Add"],
    warm=[
        dict(low=dict(q=f'Circle the smaller fraction.{choices(["1/3", "1/10"])}', a="1/10", slide="Which is smaller: 1/3 or 1/10?"),
             high=dict(q=f'<p class="big">4/6 = {SBOX}/3</p>', a="2 (2/3)", slide="4/6 = ___/3")),
        dict(low=dict(q=f'Ali reads from 5:05 for 40 minutes. Ali stops at<p class="big">{SBOX}</p>', a="5:45", slide="Ali reads from 5:05 for 40 minutes. Ali stops at ___"),
             high=dict(q=f'Ali reads from 5:50 to 6:25. How many minutes?<p class="big">{SBOX} minutes</p>', a="35", slide="Ali reads from 5:50 to 6:25. How many minutes? ___ minutes")),
        dict(low=dict(q=f'Is 3 quarters more than 8 dimes?{choices(["Yes", "No"])}', a="No: 75¢ is less than 80¢", slide="Is 3 quarters more than 8 dimes?"),
             high=dict(q=f'Is 7 dimes more than 13 nickels?{choices(["Yes", "No"])}', a="Yes: 70¢ is more than 65¢", slide="Is 7 dimes more than 13 nickels?")),
        dict(low=dict(q=f'<p class="big">456 + 237 = {SBOX}</p>', a="693", slide="456 + 237 = ___"),
             high=dict(q=f'<p class="big">1,470 + 299 = {SBOX}</p>', a="1,769", slide="1,470 + 299 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">100 × 35 = {SBOX}</p>', a="3,500", slide="100 × 35 = ___"),
        dict(q=f'List all the factors of 12.<p class="frame">{SBOX} {SBOX} {SBOX} {SBOX} {SBOX} {SBOX}</p>', a="1, 2, 3, 4, 6, 12",
             slide="List all the factors of 12."),
        dict(q=f'A plane flies 1,497 miles. It makes 12 flights. Which operation?{choices(["+", "−", "×", "÷"])}', a="×",
             slide="1,497 miles each flight, 12 flights. Which operation?"),
    ],
    intro=dict(
        vocab=[("efficient", "quick and easy, fewer steps"), ("factor pair", "two numbers that multiply to make a number: 3 × 4 = 12"),
               ("adjust", "change a little: × 100, then take away 1 lot")],
        svg=adjust_bar(37, 99, w=520),
        rule="Read the problem and choose ×. Then pick a quick way: × 100 and adjust, or split the number into a factor pair.",
        stem="The strategy I chose is ___ because ___. First I ___, then I ___.",
    ),
    ido=[
        dict(wide=True, prompt="A plane flies 1,497 miles in one flight. It makes 12 flights. How far does it fly?",
             svg=bar_model(["1,497", "1,497", "1,497", "…", "1,497"], "?", "12 flights", w=560),
             work=S("1,497 × 10 = □", "1,497 × 2 = □", "□ + □ = □") + ANS("miles"), a="14,970 + 2,994 = 17,964 miles",
             notes="READ it. SAY: '12 flights, each 1,497 miles. Equal groups: multiply.' Split 12 into 10 and 2: 1,497 × 10 = 14,970, 1,497 × 2 = 2,994. Add: 17,964. 'First I multiplied by 10, then by 2, then I added.'"),
        dict(prompt="Work out 37 × 99. Use 37 × 100, then adjust.", svg=adjust_bar(37, 99),
             work=S("37 × 100 = □", "□ − 37 = □"), a="3,700 − 37 = 3,663",
             notes="SAY: '99 is 1 less than 100. 37 × 100 = 3,700. That is 1 lot of 37 too many.' Point to the red strip. 'Take away 37, not 1.' 3,700 − 37 = 3,663. 'The strategy I chose is × 100 then subtract, because 99 is close to 100.'"),
        dict(prompt="Work out 152 × 18. Use a factor pair: 18 = 6 × 3.",
             svg=eqm(["152 × 18  =  152 × 6 × 3"], fs=34),
             work=S("152 × 6 = □", "□ × 3 = □"), a="152 × 6 = 912, 912 × 3 = 2,736",
             notes="SAY: '18 = 6 × 3. So × 18 is × 6 then × 3.' 152 × 6 = 912. 912 × 3 = 2,736. 'I used a factor pair: × 6 then × 3. It is quicker than long multiplication.'"),
    ],
    wedo=[
        dict(prompt="Work out 23 × 99.", svg=adjust_bar(23, 99),
             work=S("23 × 100 = □", "□ − 23 = □"), a="2,300 − 23 = 2,277",
             notes="ASK: '× 99 is × 100 and then what?' (subtract 1 lot of 23). Partners work it out, then say the stem."),
        dict(prompt="Work out 43 × 101.", svg=adjust_bar(43, 101),
             work=S("43 × 100 = □", "□ + 43 = □"), a="4,300 + 43 = 4,343",
             notes="ASK: '101 is 1 more than 100. Add or take away?' Add 1 lot of 43: 4,343. Point to the green strip."),
        dict(prompt="Work out 121 × 12. Use a factor pair: 12 = 3 × 4.",
             svg=eqm(["121 × 12  =  121 × 3 × 4"], fs=34),
             work=S("121 × 3 = □", "□ × 4 = □"), a="121 × 3 = 363, 363 × 4 = 1,452",
             notes="ASK: 'Which factor pair of 12 can we use?' 3 × 4 (or 6 × 2). Partner A: 121 × 3 = 363. Partner B: 363 × 4 = 1,452."),
        dict(prompt="12 children raise $85 each. 8 children raise $40 each. How much do they raise altogether?",
             svg=row(bar_model(["85", "…", "85"], None, "12 children", w=260), bar_model(["40", "…", "40"], None, "8 children", w=260), gap=30),
             work=S("12 × 85 = □", "8 × 40 = □", "□ + □ = □"), a="1,020 + 320 = $1,340",
             notes="ASK: 'How many groups? What is in each group?' Two × then +. 'First I ___, then I ___, then I added.' $1,340."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 41 × 100. Then use it to work out 41 × 99.", svg=adjust_bar(41, 99),
             work=S("41 × 100 = □", "□ − 41 = □"), a="4,100 and 4,100 − 41 = 4,059"),
        dict(stars=1, prompt="Work out 32 × 99.", svg=adjust_bar(32, 99),
             work=S("32 × 100 = □", "□ − 32 = □"), a="3,200 − 32 = 3,168"),
        dict(stars=1, prompt="134 dinners a day. How many in 5 days?",
             svg=bar_model(["134"] * 5, "?", "5 days"),
             work=S("134 × 5 = □") + ANS("dinners"), a="134 × 5 = 670 dinners"),
        dict(stars=2, prompt="Work out 21 × 999. Use 21 × 1,000, then adjust.",
             work=S("21 × 1,000 = □", "□ − 21 = □"), a="21,000 − 21 = 20,979"),
        dict(stars=2, prompt="Work out 235 × 8. Use a factor pair: 8 = 2 × 4.",
             work=S("235 × 2 = □", "□ × 4 = □"), a="235 × 2 = 470, 470 × 4 = 1,880"),
        dict(stars=2, prompt="26 × 15 = 390. Use this to work out 26 × 16.",
             svg=bar_model(["26", "26", "…", "26", "+ 26"], None, None, w=420, fills=[BLUE, BLUE, "white", BLUE, LORANGE]),
             work=S("390 + □ = □"), a="26 × 16 = 390 + 26 = 416"),
        dict(stars=3, prompt="Tiny: “45 × 99 = 4,500 − 1 = 4,499.” Is Tiny right?",
             work=yes_no() + lines(2), a="No. × 99 is × 100 subtract 1 lot of 45: 4,500 − 45 = 4,455."),
        dict(stars=3, prompt="Truck: 123 km × 43 days. Train: 132 km × 34 days. Which goes further?",
             work=S("123 × 43 = □", "132 × 34 = □") + f'<p class="frame" style="line-height:10mm">The {SBOX} goes {SBOX} km further.</p>',
             a="Truck 5,289 km, train 4,488 km. The truck travels 801 km further."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 51 × 99 in a quick way.",
             work=S("51 × 100 = □", "51 × 99 = □ − □ = □"), a="5,100 − 51 = 5,049"),
        dict(wide=True, prompt="1,462 × 27 = 39,474. Use it to work out 1,462 × 28.",
             work=S("39,474 + □ = □"), a="39,474 + 1,462 = 40,936"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 6 · Solve problems with multiplication"
L["guide_url"] = "https://drive.google.com/file/d/1gXIiZOht7jbYOCKMewaWLYvba8UKf3HG/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiplication problem can be solved by choosing an efficient method: “The strategy I chose is ___ because ___; first I need to ___, then I need to ___.”</p>
<div class="dnm"><b>Do not miss:</b> × 99 is × 100 subtract ONE LOT of the number, not 1. 37 × 99 = 3,700 − 37 = 3,663.</div>
<h4>Key model</h4><p>Bar model for the word problem; area bar to adjust from a near fact (× 100 then subtract); factor pairs to split the multiplier (× 12 = × 3 × 4).</p>
<h4>Avoid</h4><p>Insisting on long multiplication every time. “Efficient” is not “the only correct way”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, money, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× 100: 100 × 35 = 3,500.</li><li>Factors of 12: 1, 2, 3, 4, 6, 12.</li><li>Choose × from a story (12 flights of 1,497 miles).</li></ul>
<div class="dnm"><b>Gate:</b> if × 10 / × 100 is shaky, practise on a place value chart first. If factor pairs are shaky, list them systematically: 1 × 12, 2 × 6, 3 × 4.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>efficient</b> = quick, fewer steps</li><li><b>factor pair</b> = two numbers that multiply to make a number</li><li><b>adjust</b> = change a little (× 100, then take away 1 lot)</li></ul>
<h4>Teacher words</h4><ul><li>“What is the problem asking: which operation?”</li><li>“Is there a more efficient method than long multiplication?”</li><li>“× 99 means × 100 then subtract how much?”</li><li>“What do you need to do first? Then what?”</li></ul>
<h4>Routine</h4><p>Read the problem, decide the operation, choose a method, say “I chose ___ because ___”, solve, check against an estimate.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Word problem: 1,497 × 12 = × 10 and × 2.</li><li>Adjust: 37 × 99 = 3,700 − 37.</li><li>Factor pair: 152 × 18 = × 6 then × 3.</li></ol>
<h4>Watch for</h4><ul><li><b>× 99 → subtract 1:</b> “You have 100 lots. Take away one lot.”</li><li><b>Wrong operation from the words:</b> “Say it in your own words. Groups of what?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the method and why, partner B works it out. Swap.</p>
<h4>Watch for</h4><ul><li><b>× 101: takes away instead of adding.</b> “Is 101 more or less than 100?”</li><li><b>Stops after one part (12 × 85 only):</b> “You found one group. What about the 8 children?”</li></ul>
<h4>If stuck</h4><p>Offer two methods: “Which is quicker, and why?” before they explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Times table square and place value chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read, choose ×, × 100 and adjust. Leave the ★★★ problems (Tiny, truck and train) until the adjust method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>51 × 99 = 5,100 − 51 = 5,049. Shows: adjusts from a near fact and subtracts the whole number.</li><li>1,462 × 28 = 39,474 + 1,462 = 40,936. Shows: adjusts from a known product.</li></ul>
<h4>Show call</h4><p>Show 64 × 99: “Which is more efficient: long multiplication or × 100 then subtract? Prove it.” (6,400 − 64 = 6,336.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The strategy I chose is ___ because ___. First I ___, then I ___.”</p><h4>Support</h4><p>Times table square, place value chart, mini-whiteboards.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins and a clock ready.")
for p, g in zip(L["prereq"], [
    _gd(point="× 100 moves each digit 2 places.", say="“What is 35 × 100?”",
        ell="Read it aloud: “100 times 35”. Frame: “100 × 35 = 3,500.” Students echo.",
        tier2="Place value chart: slide the digits 2 places left.",
        watch="Writing 350 (only × 10) or 35,00. “× 100 moves 2 places. Fill the empty places with 0.”",
        stuck="Gate: practise × 10 and × 100 on the chart first."),
    _gd(point="List factors in pairs.", say="“1 × 12, 2 × ?, 3 × ?”",
        ell="Teach “factor” = a number that times to make 12. Frame: “1 and 12 are a factor pair.”",
        watch="Missing 1 and 12. “Start with 1 times what?”", tier2="Arrays of 12 counters."),
    _gd(point="Equal groups, find the total: ×.", say="“What is the problem asking?”",
        ell="Point to the × card, then say why. Frame: “It is × because there are 12 equal flights.”",
        tier2="Forced choice: “Is it + or ×? Are the flights the same length?”",
        watch="Choosing + because of “altogether” thinking. “Same amount each time, many times: ×.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Choose ×, then choose an efficient method: × 100 and adjust (one lot of the number), or a factor pair.",
                       ell="Pre-teach 3 words only: efficient, factor pair, adjust. Say each, students repeat, point to the area bar.",
                       student="“The strategy I chose is ___ because ___. First I ___, then I ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: the area bar shows 37 × 100 with one strip of 37 taken away. Keep it visible.")
for p, g in zip(L["ido"], [
    _gd(point="× 12 = × 10 and × 2, then add: 17,964 miles.", say="“What is the problem asking: which operation?”", student="“First I multiplied by 10, then by 2, then I added.”",
        ell="Underline “each” and the number of flights. Point to the bar: each box is one flight.",
        tier2="Place value chart for 1,497 × 10; doubling for × 2.",
        watch="Adding 1,497 + 12. “12 flights of 1,497. Is that + or ×?”"),
    _gd(point="× 99 = × 100 subtract one lot: 3,663.", say="“× 99 means × 100 then subtract how much?”", student="“× 99 is × 100 subtract one lot of the number.”",
        ell="Teach “adjust” = change a little. Point to the red strip and say “one lot of 37”.",
        watch="Subtracting 1 (3,699). “Take away 37, not 1.”", tier2="Point to the red strip: it is 37 wide."),
    _gd(point="Factor pair: × 18 = × 6 × 3. 2,736.", say="“Which factor pair of 18 helps?”", student="“I used a factor pair: × 6 then × 3.”",
        ell="Point to “factor pair”. Frame: “6 × 3 = 18, so × 18 is × 6 then × 3.”",
        tier2="Write each step on its own line; times table square for × 6.",
        watch="Using 9 + 9 (adding factors). “Factors multiply to make 18.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="× 99: 2,300 − 23 = 2,277.", say="“How many lots do we take away?”",
        ell="Partners say the stem together: “The strategy I chose is × 100 then subtract, because 99 is close to 100.”",
        tier2="Point to the red strip on the area bar: it is 23 wide.",
        watch="Writing 2,299 (subtracting 1). “How wide is the red strip?”"),
    _gd(point="× 101: 4,300 + 43 = 4,343.", say="“Is 101 more or less than 100?”",
        ell="Gesture: hand up for “more”. Frame: “101 is 1 more than 100, so I add 43.”",
        tier2="Point to the green strip: one more lot of 43.",
        watch="Subtracting 43. “101 is more than 100. Add or take away?”"),
    _gd(point="Factor pair: × 12 = × 3 × 4. 1,452.", say="“Which factor pair of 12 can we use?”",
        ell="Partner A says “121 × 3 = 363”, partner B says “363 × 4 = 1,452”.",
        tier2="Give the factor pairs of 12 on a card. × 4 as double, double.",
        stuck="List the factor pairs of 12 first.", watch="Using × 3 then × 9 (3 + 9 = 12). “Multiply the factors: does 3 × 9 make 12?”"),
    _gd(point="Two products, then add: $1,340.", say="“You found one group. What about the 8 children?”",
        ell="Teach “raise” = collect money and “altogether” = all together. Frame: “First I ___, then I ___, then I added.”",
        tier2="One bar for each group of children.", watch="Stopping at 1,020. “Did you find the 8 children too?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="41 × 100 then subtract 41: 4,059.",
        steps="1. 41 × 100 = 4,100. 2. 99 is 1 less, so take away one lot of 41. 3. 4,100 − 41 = 4,059.",
        tell="“Use the first answer to help. Take away 41, not 1.”",
        ell="Frame: “41 × 99 is 41 × 100 subtract 41.”",
        tier2="Place value chart for × 100.", watch="Writing 4,099 (subtracting 1). “Look at the red strip.”"),
    _gd(point="32 × 99 = 3,200 − 32 = 3,168.",
        steps="1. 32 × 100 = 3,200. 2. Take away one lot of 32. 3. 3,200 − 32 = 3,168.",
        tell="“99 is close to 100. Times by 100, then take one lot away.”",
        ell="Frame: “The strategy I chose is × 100 then subtract.”",
        tier2="Use the area bar: cover the red strip, then take it away.",
        watch="Writing 3,199. “Take away 32, not 1.”"),
    _gd(point="Equal groups: 134 × 5 = 670.",
        steps="1. 5 days of 134: multiply. 2. Split 134: 100 × 5 = 500, 30 × 5 = 150, 4 × 5 = 20. 3. Add: 670.",
        tell="“Look for equal groups. Each day is the same, so multiply.”",
        ell="Point to “a day” = each day. Frame: “There are 670 dinners in 5 days.”",
        tier2="Split 134 into 100, 30, 4.", watch="Adding 134 + 5. “5 days of 134: + or ×?”"),
    _gd(point="★★ × 999 = × 1,000 subtract one lot: 20,979.",
        steps="1. 21 × 1,000 = 21,000. 2. 999 is 1 less, so take away one lot of 21. 3. 21,000 − 21 = 20,979.",
        tell="“Same idea as × 99. Take away one lot of 21.”",
        ell="Frame: “21 × 999 is 21 × 1,000 subtract 21.”",
        tier2="Place value chart for × 1,000; column subtraction for 21,000 − 21.",
        watch="Subtracting 1 or 999. “How many lots of 21 too many?”"),
    _gd(point="★★ Factor pair: × 8 = × 2 × 4: 1,880.",
        steps="1. 235 × 2 = 470. 2. 470 × 4 = 1,880 (double, then double again).",
        tell="“× 8 is × 2 then × 4. Do one step at a time.”",
        ell="Frame: “First I multiplied by 2, then by 4.”",
        tier2="Doubling only: double 235, double again, double again.",
        watch="Writing 235 × 6 (adding 2 + 4). “Factors multiply: 2 × 4 = 8.”",
        stuck="Double 235, then double twice more."),
    _gd(point="★★ One more lot: 390 + 26 = 416.",
        steps="1. 26 × 15 = 390 is given. 2. 16 is one more 15, so add one lot of 26. 3. 390 + 26 = 416.",
        tell="“Use the fact you are given. Look at the orange box: one more lot.”",
        ell="Frame: “26 × 16 is 26 × 15 add 26.”",
        tier2="Point to the orange box on the bar: it is 26.",
        watch="Adding 1 (391). “One more lot of 26.”"),
    _gd(point="★★★ Tiny subtracted 1, not one lot of 45: 4,455.", student="“Tiny is wrong. × 99 is × 100 subtract one lot of 45.”",
        steps="1. 45 × 100 = 4,500. 2. Take away one lot of 45: 4,455. 3. Circle No. 4. Write: “Tiny took away 1, not 45.”",
        tell="“Check what Tiny took away. Is it one lot of 45?”",
        ell="Frame: “Tiny is wrong because ___.” Partners say it before writing.",
        tier2="Draw the area bar for 45 × 99 and point to the strip.",
        watch="Agreeing with Tiny. “How wide is the strip we take away?”",
        reveals="Understands the adjust. Skip if overloaded."),
    _gd(point="★★★ Two products, compare, then subtract: truck, 801 km.",
        steps="1. Truck: 123 × 43 = 5,289. 2. Train: 132 × 34 = 4,488. 3. Bigger is the truck. 4. 5,289 − 4,488 = 801 km.",
        tell="“Find both distances first. Then find the difference.”",
        ell="Teach “further” = a longer way. Frame: “The truck goes 801 km further.”",
        tier2="Do the truck only, with a grid method frame.",
        watch="Guessing from the digits (same digits, so the same). “Work out both.”",
        stuck="“First find each distance, then compare.”", reveals="Multi-step planning. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="51 × 99 = 5,100 − 51 = 5,049.", reveals="Adjusts from a near fact and subtracts the whole number.",
        ell="Read aloud. Point to “a quick way”.",
        tier2="Place value chart allowed. No other help: this is the check.",
        watch="Writing 5,099 (subtracting 1). Note it for tomorrow; no help during the exit."),
    _gd(point="1,462 × 28 = 39,474 + 1,462 = 40,936.", reveals="Adjusts from a known product. Students who add 1 need the area bar again tomorrow.",
        ell="Read aloud. Point to “use it” = use the fact.",
        tier2="Read aloud. Allow column addition.",
        watch="Writing 39,475 (adding 1) or 39,474 + 28. Note it: re-teach with the area bar."),
]): p["guide"] = g
