"""G4 · Solve problems with multiplication.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 6 teaching slides, worksheet, TA pre-teach,
answers, and its Guide D teaching guide (Curriculum Hub). Numbers are kept close to WRM but problems are shortened
for SPED/ELL. Pictures are redrawn as svg: bar models for the word problems, an area bar for × 99 / × 101
(× 100 then adjust), and the factor-pair steps as write-in frames."""
import svg
from lessons import SBOX, lines, choices, yes_no
from defs._yb18 import gd as _gd
from defs._g4_fractions import eqm, says, row, col
from defs._g4_problems import S, bar_model, adjust_bar as _bar, BLUE, LORANGE


def adjust_bar(n, m, w=440, h=90):
    """The area bar; for × 99 the blue part is n × 99, and the bracket shows n × 100 (blue and red together)."""
    b = _bar(n, m, w, h)
    if m != 99: return b
    x, r = 56 + w - 44, 56 + w
    b = b.replace(f">{n} × 100<", ">#<").replace(f">{n} × 99<", f">{n} × 100<").replace(">#<", f">{n} × 99<")
    b = b.replace(f"L {x:.1f} {h + 54:.1f} L {x:.1f} {h + 66:.1f}", f"L {r:.1f} {h + 54:.1f} L {r:.1f} {h + 66:.1f}")
    return b.replace(f'<text x="{(56 + x) / 2:.1f}" y="{h + 92:.1f}"', f'<text x="{(56 + r) / 2:.1f}" y="{h + 92:.1f}"')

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
        dict(low=dict(q=f'<p class="big">QR 5 + QR 3 = {SBOX}</p>', a="QR 8", slide="QR 5 + QR 3 = ___"),
                  high=dict(q=f'<p class="big">QR 10 − QR 4 = {SBOX}</p>', a="QR 6", slide="QR 10 − QR 4 = ___")),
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
        dict(prompt="Find 37 × 99. Use 37 × 100, then adjust.", svg=adjust_bar(37, 99),
             work=S("37 × 100 = □", "□ − 37 = □"), a="3,700 − 37 = 3,663",
             notes="SAY: '99 is 1 less than 100. 37 × 100 = 3,700. That is 1 lot of 37 too many.' Point to the red strip. 'Take away 37, not 1.' 3,700 − 37 = 3,663. 'The strategy I chose is × 100 then subtract, because 99 is close to 100.'"),
        dict(prompt="Find 152 × 18. Use a factor pair: 18 = 6 × 3.",
             svg=eqm(["152 × 18  =  152 × 6 × 3"], fs=34),
             work=S("152 × 6 = □", "□ × 3 = □"), a="152 × 6 = 912, 912 × 3 = 2,736",
             notes="SAY: '18 = 6 × 3. So × 18 is × 6 then × 3.' 152 × 6 = 912. 912 × 3 = 2,736. 'I used a factor pair: × 6 then × 3. It is quicker than long multiplication.'"),
    ],
    wedo=[
        dict(prompt="Find 23 × 99.", svg=adjust_bar(23, 99),
             work=S("23 × 100 = □", "□ − 23 = □"), a="2,300 − 23 = 2,277",
             notes="ASK: '× 99 is × 100 and then what?' (subtract 1 lot of 23). Partners work it out, then say the stem."),
        dict(prompt="Find 43 × 101.", svg=adjust_bar(43, 101),
             work=S("43 × 100 = □", "□ + 43 = □"), a="4,300 + 43 = 4,343",
             notes="ASK: '101 is 1 more than 100. Add or take away?' Add 1 lot of 43: 4,343. Point to the green strip."),
        dict(prompt="Find 121 × 12. Use a factor pair: 12 = 3 × 4.",
             svg=eqm(["121 × 12  =  121 × 3 × 4"], fs=34),
             work=S("121 × 3 = □", "□ × 4 = □"), a="121 × 3 = 363, 363 × 4 = 1,452",
             notes="ASK: 'Which factor pair of 12 can we use?' 3 × 4 (or 6 × 2). Partner A: 121 × 3 = 363. Partner B: 363 × 4 = 1,452."),
        dict(prompt="12 children raise QR 85 each. 8 children raise QR 40 each. How much do they raise altogether?",
             svg=row(bar_model(["85", "…", "85"], None, "12 children", w=260), bar_model(["40", "…", "40"], None, "8 children", w=260), gap=30),
             work=S("12 × 85 = □", "8 × 40 = □", "□ + □ = □"), a="1,020 + 320 = QR 1,340",
             notes="ASK: 'How many groups? What is in each group?' Two × then +. 'First I ___, then I ___, then I added.' QR 1,340."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 41 × 99. Use 41 × 100 first.", svg=adjust_bar(41, 99),
             work=S("41 × 100 = □", "□ − 41 = □"), a="4,100 and 4,100 − 41 = 4,059"),
        dict(stars=1, prompt="Find 32 × 99.", svg=adjust_bar(32, 99),
             work=S("32 × 100 = □", "□ − 32 = □"), a="3,200 − 32 = 3,168"),
        dict(stars=1, prompt="134 dinners a day. How many in 5 days?",
             svg=bar_model(["134"] * 5, "?", "5 days"),
             work=S("134 × 5 = □") + ANS("dinners"), a="134 × 5 = 670 dinners"),
        dict(stars=2, prompt="Find 21 × 999. Use 21 × 1,000, then adjust.",
             work=S("21 × 1,000 = □", "□ − 21 = □"), a="21,000 − 21 = 20,979"),
        dict(stars=2, prompt="Find 235 × 8. Use a factor pair: 8 = 2 × 4.",
             work=S("235 × 2 = □", "□ × 4 = □"), a="235 × 2 = 470, 470 × 4 = 1,880"),
        dict(stars=2, prompt="26 × 15 = 390. Use this to work out 26 × 16.",
             svg=bar_model(["26", "26", "…", "26", "+ 26"], None, None, w=420, fills=[BLUE, BLUE, "white", BLUE, LORANGE]),
             work=S("390 + □ = □"), a="26 × 16 = 390 + 26 = 416"),
        dict(stars=3, prompt="Tariq: “45 × 99 = 4,500 − 1 = 4,499.” Is Tariq right?",
             work=yes_no() + lines(2), a="No. × 99 is × 100 subtract 1 lot of 45: 4,500 − 45 = 4,455."),
        dict(stars=3, prompt="Truck: 123 km × 43 days. Train: 132 km × 34 days. Which goes further?",
             work=S("123 × 43 = □", "132 × 34 = □") + f'<p class="frame" style="line-height:10mm">The {SBOX} goes {SBOX} km further.</p>',
             a="Truck 5,289 km, train 4,488 km. The truck travels 801 km further."),
    ],
    exit=[
        dict(wide=True, prompt="Find 51 × 99 in a quick way.",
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
<div class="dnm"><b>Gate:</b> if × 10 / × 100 is shaky, practice on a place value chart first. If factor pairs are shaky, list them systematically: 1 × 12, 2 × 6, 3 × 4.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>efficient</b> = quick, fewer steps</li><li><b>factor pair</b> = two numbers that multiply to make a number</li><li><b>adjust</b> = change a little (× 100, then take away 1 lot)</li></ul>
<h4>Teacher words</h4><ul><li>“What is the problem asking: which operation?”</li><li>“Is there a more efficient method than long multiplication?”</li><li>“× 99 means × 100 then subtract how much?”</li><li>“What do you need to do first? Then what?”</li></ul>
<h4>Routine</h4><p>Read the problem, decide the operation, choose a method, say “I chose ___ because ___”, solve, check against an estimate.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Word problem: 1,497 × 12 = × 10 and × 2.</li><li>Adjust: 37 × 99 = 3,700 − 37.</li><li>Factor pair: 152 × 18 = × 6 then × 3.</li></ol>
<h4>Watch for</h4><ul><li><b>× 99 → subtract 1:</b> “You have 100 lots. Take away one lot.”</li><li><b>Wrong operation from the words:</b> “Say it in your own words. Groups of what?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the method and why, partner B works it out. Swap.</p>
<h4>Watch for</h4><ul><li><b>× 101: takes away instead of adding.</b> “Is 101 more or less than 100?”</li><li><b>Stops after one part (12 × 85 only):</b> “You found one group. What about the 8 children?”</li></ul>
<h4>If stuck</h4><p>Offer two methods: “Which is quicker, and why?” before they explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Times table square and place value chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read, choose ×, × 100 and adjust. Leave the ★★★ problems (Tariq, truck and train) until the adjust method is secure.</p>""",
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
        stuck="Gate: practice × 10 and × 100 on the chart first."),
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
    _gd(point="Two products, then add: QR 1,340.", say="“You found one group. What about the 8 children?”",
        ell="Teach “raise” = collect money and “altogether” = all together. Frame: “First I ___, then I ___, then I added.”",
        tier2="One bar for each group of children.", watch="Stopping at 1,020. “Did you find the 8 children too?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="41 × 100 then subtract 41: 4,059.",
        steps=["41 × 100 = 4,100.", "99 is 1 less, so take away one lot of 41.", "4,100 − 41 = 4,059."],
        tell="“Use the first answer to help. Take away 41, not 1.”",
        ell="Frame: “41 × 99 is 41 × 100 subtract 41.”",
        tier2="Place value chart for × 100.", watch="Writing 4,099 (subtracting 1). “Look at the red strip.”"),
    _gd(point="32 × 99 = 3,200 − 32 = 3,168.",
        steps=["32 × 100 = 3,200.", "Take away one lot of 32.", "3,200 − 32 = 3,168."],
        tell="“99 is close to 100. Times by 100, then take one lot away.”",
        ell="Frame: “The strategy I chose is × 100 then subtract.”",
        tier2="Use the area bar: cover the red strip, then take it away.",
        watch="Writing 3,199. “Take away 32, not 1.”"),
    _gd(point="Equal groups: 134 × 5 = 670.",
        steps=["5 days of 134: multiply.", "Split 134: 100 × 5 = 500, 30 × 5 = 150, 4 × 5 = 20.", "Add: 670."],
        tell="“Look for equal groups. Each day is the same, so multiply.”",
        ell="Point to “a day” = each day. Frame: “There are 670 dinners in 5 days.”",
        tier2="Split 134 into 100, 30, 4.", watch="Adding 134 + 5. “5 days of 134: + or ×?”"),
    _gd(point="★★ × 999 = × 1,000 subtract one lot: 20,979.",
        steps=["21 × 1,000 = 21,000.", "999 is 1 less, so take away one lot of 21.", "21,000 − 21 = 20,979."],
        tell="“Same idea as × 99. Take away one lot of 21.”",
        ell="Frame: “21 × 999 is 21 × 1,000 subtract 21.”",
        tier2="Place value chart for × 1,000; column subtraction for 21,000 − 21.",
        watch="Subtracting 1 or 999. “How many lots of 21 too many?”"),
    _gd(point="★★ Factor pair: × 8 = × 2 × 4: 1,880.",
        steps=["235 × 2 = 470.", "470 × 4 = 1,880 (double, then double again)."],
        tell="“× 8 is × 2 then × 4. Do one step at a time.”",
        ell="Frame: “First I multiplied by 2, then by 4.”",
        tier2="Doubling only: double 235, double again, double again.",
        watch="Writing 235 × 6 (adding 2 + 4). “Factors multiply: 2 × 4 = 8.”",
        stuck="Double 235, then double twice more."),
    _gd(point="★★ One more lot: 390 + 26 = 416.",
        steps=["26 × 15 = 390 is given.", "16 is one more 15, so add one lot of 26.", "390 + 26 = 416."],
        tell="“Use the fact you are given. Look at the orange box: one more lot.”",
        ell="Frame: “26 × 16 is 26 × 15 add 26.”",
        tier2="Point to the orange box on the bar: it is 26.",
        watch="Adding 1 (391). “One more lot of 26.”"),
    _gd(point="★★★ Tariq subtracted 1, not one lot of 45: 4,455.", student="“Tariq is wrong. × 99 is × 100 subtract one lot of 45.”",
        steps=["45 × 100 = 4,500.", "Take away one lot of 45: 4,455.", "Circle No.", "Write: “Tariq took away 1, not 45.”"],
        tell="“Check what Tariq took away. Is it one lot of 45?”",
        ell="Frame: “Tariq is wrong because ___.” Partners say it before writing.",
        tier2="Draw the area bar for 45 × 99 and point to the strip.",
        watch="Agreeing with Tariq. “How wide is the strip we take away?”",
        reveals="Understands the adjust. Skip if overloaded."),
    _gd(point="★★★ Two products, compare, then subtract: truck, 801 km.",
        steps=["Truck: 123 × 43 = 5,289.", "Train: 132 × 34 = 4,488.", "Bigger is the truck.", "5,289 − 4,488 = 801 km."],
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


# ---------- Year build yb31 (24 Nov): 4-box spaced warm-up, student line, intro / steps / tools on every note,
# Qatari money, multi-step problems with grid paper (work=True), landscape boxes, test formats (a) b) c) d),
# true / false) ----------
from defs._yb31 import upgrade, finish, done, big_boxes, Wm, big, mc, tf_line, ARR, MC, COL, BAR

L["ido"][0].update(work=True, wide=True, svg=None)
L["wedo"][3].update(prompt="12 children raise QR 85 each. 8 children raise QR 40 each. How much do they raise altogether?",
                    work=True, svg=None, a="12 × 85 = 1,020. 8 × 40 = 320. 1,020 + 320 = QR 1,340.")
L["youdo"][1].update(prompt="Find 32 × 99. Circle the answer.", work=mc(["3,199", "3,168", "3,232", "3,100"]),
                     a="b) 3,168 (3,200 − 32)")
L["youdo"][6].update(prompt="Is it true or false? Circle.", work=tf_line("45 × 99 = 4,500 − 1"),
                     a="False. × 99 is × 100, then take away 1 group of 45: 4,500 − 45 = 4,455.")
L["youdo"][7].update(prompt="A truck goes 123 km a day for 43 days. A train goes 132 km a day for 34 days. Which goes further? How much further?",
                     work=True, a="Truck: 123 × 43 = 5,289 km. Train: 132 × 34 = 4,488 km. The truck goes 801 km further.")

WARM4 = [
    Wm(big("7 × 8 ="), "56", "7 × 8 = ___", "Multiply", "fluency", calc=True),
    Wm(f'Circle all the multiples of 4.{mc(["12", "18", "20", "30"], letters=False)}', "12 and 20", "Circle all the multiples of 4: 12, 18, 20, 30.", "Multiples", "last week"),
    Wm(big("470 + 299 ="), "769", "470 + 299 = ___", "Add", "last month", calc=True),
    Wm(f'Ali reads from 5:05 for 40 minutes.{big("Ali stops at {B}")}', "5:45", "Ali reads from 5:05 for 40 minutes. Ali stops at ___", "Time", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we multiply by 100.", steps=["× 100: each digit moves 2 places to the left.", "35 × 100 = 3,500."], tools=[{"k": "pvchart", "digits": 35, "cols": ["Th", "H", "T", "O"]}]),
        dict(intro="In this problem we list the factors of 12.", steps=["1 × 12.", "2 × 6.", "3 × 4.", "Write 1, 2, 3, 4, 6, 12."], tools=[ARR(3, 4)]),
        dict(intro="In this problem we choose the operation.", steps=["12 flights, the same miles each time.", "Equal groups: ×."]),
    ],
    "ido": [
        dict(intro="In this problem a plane makes 12 flights.", steps=["Split 12 into 10 and 2.", "1,497 × 10 = 14,970.", "1,497 × 2 = 2,994.", "14,970 + 2,994 = 17,964 miles."],
             tools=[COL("×", 1497, 12)]),
        dict(intro="In this problem we find 37 × 99.", steps=["37 × 100 = 3,700.", "99 is 1 lot less.", "3,700 − 37 = 3,663."], tools=[COL("-", 3700, 37)]),
        dict(intro="In this problem we use a factor pair for 18.", steps=["18 = 6 × 3.", "152 × 6 = 912.", "912 × 3 = 2,736."], tools=[COL("×", 152, 6), COL("×", 912, 3)]),
    ],
    "wedo": [
        dict(intro="In this problem we find 23 × 99.", steps=["23 × 100 = 2,300.", "Take away 1 lot of 23.", "2,277."], tools=[COL("-", 2300, 23)]),
        dict(intro="In this problem we find 43 × 101.", steps=["43 × 100 = 4,300.", "Add 1 lot of 43.", "4,343."], tools=[COL("+", 4300, 43)]),
        dict(intro="In this problem we use a factor pair for 12.", steps=["12 = 3 × 4.", "121 × 3 = 363.", "363 × 4 = 1,452."], tools=[COL("×", 121, 3)]),
        dict(intro="In this problem children raise riyals.", point="Two equal-group parts, then add: 12 × 85 and 8 × 40.",
             steps=["12 × 85 = 1,020.", "8 × 40 = 320.", "1,020 + 320 = QR 1,340."], tools=[COL("×", 85, 12), COL("+", 1020, 320)]),
    ],
    "youdo": [
        dict(intro="In this problem we use 41 × 100 to find 41 × 99.", tools=[COL("-", 4100, 41)]),
        dict(intro="In this problem we choose the right answer for 32 × 99.", point="★ 32 × 99 is 32 × 100, then take away 1 lot of 32: 3,168.",
             steps=["32 × 100 = 3,200.", "Take away 32.", "3,168.", "Circle b)."],
             tell="“Estimate first: about 3,200. Take away 32, not 1.”", ell="Read each choice aloud. Frame: “32 × 100 is ___.”",
             tier2="Area bar: 100 lots of 32, cross out 1 lot.",
             watch="Circling a) 3,199 (took away 1). Response: “How many lots of 32 are too many? 1 lot of 32.”", tools=[COL("-", 3200, 32)]),
        dict(intro="In this problem a kitchen makes dinners for 5 days.", tools=[COL("×", 134, 5)]),
        dict(intro="In this problem we use 21 × 1,000.", tools=[COL("-", 21000, 21)]),
        dict(intro="In this problem we use a factor pair for 8.", tools=[COL("×", 235, 2), COL("×", 470, 4)]),
        dict(intro="In this problem we use a fact we know.", tools=[COL("+", 390, 26)]),
        dict(intro="In this problem we check if an equation is true.", point="★★★ × 99 means take away 1 group of 45, not 1: 4,455, so it is false.",
             steps=["45 × 100 = 4,500.", "× 99 is 1 lot of 45 less.", "4,500 − 45 = 4,455.", "4,499 is wrong: circle False."],
             tell="“What is taken away: 1 or 1 lot of 45?”", ell="Frame: “It is false because ___.”",
             tier2="Area bar: 100 rows of 45, cross out 1 row of 45.",
             watch="Circling True. Response: “Count the rows we crossed out. Each row is 45.”", tools=[COL("-", 4500, 45)]),
        dict(intro="In this problem a truck and a train travel.", tools=[COL("×", 123, 43), COL("×", 132, 34), COL("-", 5289, 4488)]),
    ],
    "exit": [
        dict(intro="In this problem we find 51 × 99 quickly.", steps=["51 × 100 = 5,100.", "5,100 − 51 = 5,049."]),
        dict(intro="In this problem we use 1,462 × 27.", steps=["28 is 1 more lot than 27.", "39,474 + 1,462 = 40,936."]),
    ],
}, WARM4, "In this lesson we will solve word problems with multiplication. We choose a quick way to multiply.",
   "Multiplication chart for boxes 1 and 2; grid paper for box 3; clock for box 4.",
   learn=dict(intro="In this part we learn 3 words: efficient, factor pair, adjust.",
              point="Equal groups mean ×. 99 is 1 less than 100, so × 99 is × 100 take away 1 lot of the number."))
for p in (L["wedo"][3], L["youdo"][7]):
    p["guide"] = p["guide"].replace("$", "QR ")
big_boxes(L)
done(L)


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _eq(groups, each, total="?"):
    return {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total}


def _nl(a, lo, hi, step, jumps):
    return {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "ends", "jumps": jumps, "marks": [a]}


_SUP = {
    "prereq": [
        ([{"k": "pvchart", "digits": 35, "cols": ["Th", "H", "T", "O"]}],
         ["Make 35 on a place value chart: 3 tens, 5 ones.", "× 10: each counter becomes 10 times bigger, one place left.", "× 10 again: 3 thousands, 5 hundreds."],
         ["Write 35 in a place value chart.", "Draw arrows: each digit moves 2 places left.", "Write 0 in the empty tens and ones: 3,500."],
         "“× 100 makes each digit 100 times bigger. The digits move 2 places to the left.”"),
        ([ARR(3, 4), ARR(2, 6), ARR(1, 12)],
         ["Take 12 cubes.", "Make rectangles: 1 row of 12, 2 rows of 6, 3 rows of 4.", "Write each side: 1, 12, 2, 6, 3, 4."],
         ["Draw 3 arrays of 12 dots.", "Label the rows and columns.", "List the factors in order: 1, 2, 3, 4, 6, 12."],
         "“A factor pair makes a rectangle with 12 squares.”"),
        ([_eq(12, 1497)],
         ["Give each student a strip for one flight.", "Lay out 12 strips, all the same length.", "Same amount, 12 times: we multiply."],
         ["Draw a bar with 12 equal boxes.", "Write 1,497 in each box.", "Equal boxes: ×."],
         "“The same distance 12 times. Equal groups means ×.”"),
    ],
    "ido": [
        ([_eq(12, 1497), COL("×", 1497, 12)],
         ["Make 1,497 with place value counters.", "Make it 10 times: 14,970. Make it 2 times: 2,994.", "Put the two amounts together: 17,964."],
         ["Draw a bar of 12 boxes of 1,497.", "Ring 10 boxes and 2 boxes.", "Add the two parts: 14,970 + 2,994."],
         "“12 is 10 and 2. Find 10 flights, then 2 flights, then add.”"),
        ([_nl(3663, 3600, 3700, 10, [[3700, 3663, "− 37"]]), COL("-", 3700, 37)],
         ["Make 100 rows of 37 on an imaginary array: 3,700.", "99 rows is 1 row less.", "Take away 1 row of 37 counters: 3,663."],
         ["Draw the bar for 37 × 100.", "Shade one strip of 37 at the end.", "Jump back 37 on a number line from 3,700."],
         "“99 lots is 1 lot less than 100 lots. We take away one lot of 37.”"),
        ([COL("×", 152, 6), COL("×", 912, 3)],
         ["Make 152 six times with place value counters: 912.", "Make 3 copies of 912: 2,736.", "18 groups = 6 groups, 3 times."],
         ["Draw 3 boxes. Write 152 × 6 = 912 in each.", "Add the 3 boxes: 2,736.", "Check: 3 × 6 = 18 groups."],
         "“× 18 is the same as × 6, then × 3, because 6 × 3 = 18.”"),
    ],
    "wedo": [
        ([_nl(2277, 2200, 2300, 10, [[2300, 2277, "− 23"]]), COL("-", 2300, 23)],
         ["Find 23 × 100: 2,300.", "Take away 1 lot of 23 counters (2 tens, 3 ones).", "Count what is left: 2,277."],
         ["Draw the bar: 23 × 100.", "Shade one strip of 23.", "Jump back 23 from 2,300."],
         "“99 is 1 lot less. Take away 23, not 1.”"),
        ([_nl(4343, 4300, 4350, 5, [[4300, 4343, "+ 43"]]), COL("+", 4300, 43)],
         ["Find 43 × 100: 4,300.", "Add 1 more lot of 43 counters.", "Count: 4,343."],
         ["Draw the bar: 43 × 100.", "Add one strip of 43 at the end.", "Jump on 43 from 4,300."],
         "“101 is 1 lot more than 100. Add one lot of 43.”"),
        ([COL("×", 121, 3), COL("×", 363, 4)],
         ["Make 121 three times with counters: 363.", "Make 4 copies of 363: 1,452.", "3 × 4 = 12 groups."],
         ["Draw 4 boxes, each 121 × 3 = 363.", "Double 363: 726. Double again: 1,452.", "Check: 3 × 4 = 12."],
         "“× 12 is × 3, then × 4, because 3 × 4 = 12.”"),
        ([_eq(12, 85), _eq(8, 40), COL("+", 1020, 320)],
         ["Use play notes: 12 piles of QR 85.", "Make 8 piles of QR 40.", "Count each kind, then put them together."],
         ["Draw 2 bars: 12 boxes of 85 and 8 boxes of 40.", "12 × 85 = 1,020 and 8 × 40 = 320.", "Add: QR 1,340."],
         "“Two groups of children. Find each total, then add.”"),
    ],
    "youdo": [
        ([_nl(4059, 4000, 4100, 10, [[4100, 4059, "− 41"]]), COL("-", 4100, 41)],
         ["Find 41 × 100: 4,100.", "Take away 1 lot of 41 counters.", "Count: 4,059."],
         ["Use the bar: shade the strip of 41.", "Jump back 41 from 4,100.", "Land on 4,059."],
         "“Take away one lot of 41, not 1.”"),
        ([_nl(3168, 3100, 3200, 10, [[3200, 3168, "− 32"]]), COL("-", 3200, 32)],
         ["Find 32 × 100: 3,200.", "Take away 1 lot of 32 counters.", "Count: 3,168. Find it in the choices."],
         ["Use the bar: shade the strip of 32.", "Jump back 32 from 3,200.", "Circle b) 3,168."],
         "“Which choice took away 32? That one is right.”"),
        ([_eq(5, 134), COL("×", 134, 5)],
         ["Make 134 with counters 5 times.", "Count the hundreds, tens, ones: 5 hundreds, 15 tens, 20 ones.", "Exchange: 670."],
         ["Draw a bar of 5 boxes of 134.", "100 × 5 = 500, 30 × 5 = 150, 4 × 5 = 20.", "Add: 670."],
         "“5 days, the same each day. We multiply.”"),
        ([_nl(20979, 20900, 21000, 10, [[21000, 20979, "− 21"]]), COL("-", 21000, 21)],
         ["Find 21 × 1,000: 21,000.", "Take away 1 lot of 21.", "Exchange to subtract: 20,979."],
         ["Draw the bar: 21 × 1,000.", "Shade one strip of 21.", "Jump back 21 from 21,000."],
         "“999 is 1 lot less than 1,000. Take away 21.”"),
        ([COL("×", 235, 2), COL("×", 470, 4)],
         ["Make 235 with counters. Double it: 470.", "Double 470: 940. Double again: 1,880.", "× 2, × 2, × 2 is × 8."],
         ["Draw a doubling chain: 235, 470, 940, 1,880.", "Count the doubles: 3.", "2 × 2 × 2 = 8."],
         "“× 8 is × 2, then × 4. Doubling 3 times is × 8.”"),
        ([_eq(16, 26, 416), COL("+", 390, 26)],
         ["Make 15 piles of 26 cubes: 390.", "Add 1 more pile of 26.", "Count: 416."],
         ["Use the bar: 15 boxes of 26.", "Add the orange box of 26.", "390 + 26 = 416."],
         "“16 lots is 1 more lot than 15 lots. Add one lot of 26.”"),
        ([_nl(4455, 4400, 4500, 10, [[4500, 4455, "− 45"]]), COL("-", 4500, 45)],
         ["Find 45 × 100: 4,500.", "Take away 1 lot of 45 counters.", "4,455, not 4,499."],
         ["Draw the bar: 45 × 100.", "Shade a strip of 45.", "Compare: 4,500 − 1 takes away too little."],
         "“We take away one lot of 45. So it is false.”"),
        ([BAR(("Truck", 5289), ("Train", 4488)), COL("×", 123, 43), COL("×", 132, 34)],
         ["Find the truck: 123 × 43 = 5,289 km.", "Find the train: 132 × 34 = 4,488 km.", "Line up 2 strips to compare."],
         ["Draw 2 bars: truck 5,289, train 4,488.", "The longer bar goes further.", "The difference: 5,289 − 4,488 = 801 km."],
         "“First the distances, then compare, then the difference.”"),
    ],
    "exit": [
        ([_nl(5049, 5000, 5100, 10, [[5100, 5049, "− 51"]]), COL("-", 5100, 51)],
         ["Find 51 × 100: 5,100.", "Take away 1 lot of 51.", "5,049."],
         ["Draw the bar: 51 × 100.", "Shade one strip of 51.", "Jump back 51 from 5,100."],
         "“99 lots is 100 lots take away one lot.”"),
        ([COL("+", 39474, 1462), _eq(28, 1462, "?")],
         ["27 piles of 1,462 is 39,474.", "Add 1 more pile of 1,462.", "39,474 + 1,462 = 40,936."],
         ["Draw a bar of 27 boxes: 39,474.", "Add 1 more box of 1,462.", "Add the two numbers."],
         "“28 lots is one more lot than 27 lots.”"),
    ],
}
for _k, _rows in _SUP.items():
    for _p, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 7 × 8.", "Use 5 × 8 = 40 and 2 × 8 = 16.", "Write 56."],
         point="7 × 8 is 7 groups of 8: 5 groups is 40, 2 more groups is 16, so 56.",
         ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 7.",
         watch="Writing 54 or 48. Response: “5 eights is 40. Add 2 more eights.”",
         tools=[MC(8, 7)],
         support=dict(concrete=["Make 7 rows of 8 cubes.", "Count 5 rows: 40.", "Count on 2 rows: 48, 56."],
                      visual=["Draw a 7 by 8 array.", "Split after 5 rows.", "40 + 16 = 56."],
                      say="“Split the array into facts you know.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we find multiples of 4.", steps=["Count in 4s: 4, 8, 12, 16, 20, 24, 28, 32.", "Circle the numbers you said.", "12 and 20."],
         point="A multiple of 4 is in the 4 times table: 4 groups fit with none left.",
         ell="Frame: “___ is a multiple of 4 because 4 × ___ = ___.”", tier2="Hundred square with the 4s shaded.",
         watch="Circling 18 or 30 (even numbers). Response: “Count in 4s. Do you say 18?”",
         tools=[{"k": "hundred", "multiples": 4, "window": [1, 40]}],
         support=dict(concrete=["Take 18 cubes. Make towers of 4.", "2 cubes are left: not a multiple.", "Try 12, 20, 30 the same way."],
                      visual=["Shade the 4s on a hundred square.", "Find 12, 18, 20, 30.", "Circle only the shaded ones."],
                      say="“Multiples of 4 make towers of 4 with none left.”", tools=[{"k": "hundred", "multiples": 4, "window": [1, 40]}])),
    _gd0(intro="In this box we add with the column method.", steps=["Ones: 0 + 9 = 9.", "Tens: 7 + 9 = 16. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 2 + 1 = 7. Answer 769."],
         point="Add each place. 10 tens make 1 hundred, so we exchange.",
         ell="Frame: “470 plus 299 is ___.”", tier2="Grid paper with place value headings.",
         watch="Writing 6,169 (no exchange). Response: “16 tens. Exchange 10 tens for 1 hundred.”",
         tools=[COL("+", 470, 299)],
         support=dict(concrete=["Make 470 and 299 with base 10.", "Put the ones, tens, hundreds together.", "Exchange 10 tens for 1 hundred: 769."],
                      visual=["Draw a number line from 470.", "Jump 300 to 770.", "Jump back 1 to 769."],
                      say="“299 is 1 less than 300. Add 300, then take away 1.”",
                      tools=[{"k": "pvchart", "digits": 470, "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 450, "to": 800, "step": 50, "labels": "all", "jumps": [[470, 770, "+ 300"], [770, 769, "− 1"]]}])),
    _gd0(intro="In this box we find an end time.", steps=["Start at 5:05.", "Count on 40 minutes: 5:15, 5:25, 5:35, 5:45.", "Write 5:45."],
         point="Counting on minutes moves the minute hand; 40 minutes from 5:05 stays in the same hour.",
         ell="Frame: “Ali stops at ___.”", tier2="Geared clock to move.",
         watch="Writing 5:09 or 9:05. Response: “Count on 40 minutes on the clock.”",
         tools=[{"k": "clock", "time": "5:05", "to": "5:45"}],
         support=dict(concrete=["Set a clock to 5:05.", "Move the minute hand on 10 minutes 4 times.", "Read the time: 5:45."],
                      visual=["Draw a time line from 5:05.", "Draw 4 jumps of 10 minutes.", "Write 5:45 at the end."],
                      say="“40 minutes is 4 jumps of 10 minutes.”", tools=[{"k": "clock", "time": "5:05", "to": "5:45"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "hundred", "multiples": 4, "window": [1, 40]}, {"k": "multchart", "col": 4}, {"k": "countingstick", "step": 4}],
        [{"k": "column", "op": "+", "a": "470", "b": "299", "mode": "steps"}, {"k": "base10", "a": 470, "b": 299, "op": "+"}, {"k": "pvchart", "digits": 470, "cols": ["H", "T", "O"]}],
        [{"k": "clock", "time": "5:05", "to": "5:45"}, {"k": "timeline", "start": "5:05", "end": "5:45", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 35, "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "x", "a": "100", "b": "35"}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [35]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 1, "b": 12, "split": "place"}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "barmodel", "mode": "equal", "groups": 12, "each": 1497, "total": "?"}, {"k": "barbuilder", "story": "A plane flies 1,497 miles. It makes 12 flights. Which operation? + − × ÷", "target": {"mode": "equal", "groups": 12, "each": 1497, "total": "?"}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 12, "each": 1497, "total": "?"}, {"k": "barbuilder", "story": "A plane flies 1,497 miles in one flight. It makes 12 flights. How far does it fly?", "target": {"mode": "equal", "groups": 12, "each": 1497, "total": "?"}}, {"k": "column", "op": "×", "a": "1497", "b": "12", "mode": "steps"}],
        [{"k": "numberline", "from": 3600, "to": 3700, "step": 10, "labels": "ends", "jumps": [[3700, 3663, "− 37"]], "marks": [3663]}, {"k": "column", "op": "-", "a": "3700", "b": "37", "mode": "steps"}, {"k": "pvchart", "digits": "3700"}],
        [{"k": "column", "op": "×", "a": "152", "b": "6", "mode": "steps"}, {"k": "areamodel", "a": 152, "b": 6, "split": "place"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 152, "total": "?", "answer": 912}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 2200, "to": 2300, "step": 10, "labels": "ends", "jumps": [[2300, 2277, "− 23"]], "marks": [2277]}, {"k": "column", "op": "-", "a": "2300", "b": "23", "mode": "steps"}, {"k": "pvchart", "digits": "2300"}],
        [{"k": "numberline", "from": 4300, "to": 4350, "step": 5, "labels": "ends", "jumps": [[4300, 4343, "+ 43"]], "marks": [4343]}, {"k": "column", "op": "+", "a": "4300", "b": "43", "mode": "steps"}, {"k": "pvchart", "digits": "4300"}],
        [{"k": "column", "op": "×", "a": "121", "b": "3", "mode": "steps"}, {"k": "areamodel", "a": 121, "b": 3, "split": "place"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 121, "total": "?", "answer": 363}],
        [{"k": "barmodel", "mode": "equal", "groups": 12, "each": 85, "total": "?"}, {"k": "barbuilder", "story": "12 children raise QR 85 each. 8 children raise QR 40 each. How much do they raise altogether?", "target": {"mode": "equal", "groups": 12, "each": 85, "total": "?"}}, {"k": "column", "op": "+", "a": "1020", "b": "320", "mode": "steps"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 4000, "to": 4100, "step": 10, "labels": "ends", "jumps": [[4100, 4059, "− 41"]], "marks": [4059]}, {"k": "column", "op": "-", "a": "4100", "b": "41", "mode": "steps"}, {"k": "pvchart", "digits": "4100"}],
        [{"k": "numberline", "from": 3100, "to": 3200, "step": 10, "labels": "ends", "jumps": [[3200, 3168, "− 32"]], "marks": [3168]}, {"k": "column", "op": "-", "a": "3200", "b": "32", "mode": "steps"}, {"k": "pvchart", "digits": "3200"}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 134, "total": "?"}, {"k": "barbuilder", "story": "134 dinners a day. How many in 5 days?", "target": {"mode": "equal", "groups": 5, "each": 134, "total": "?"}}, {"k": "column", "op": "×", "a": "134", "b": "5", "mode": "steps"}],
        [{"k": "numberline", "from": 20900, "to": 21000, "step": 10, "labels": "ends", "jumps": [[21000, 20979, "− 21"]], "marks": [20979]}, {"k": "column", "op": "-", "a": "21000", "b": "21", "mode": "steps"}, {"k": "pvchart", "digits": "21000"}],
        [{"k": "column", "op": "×", "a": "235", "b": "2", "mode": "steps"}, {"k": "areamodel", "a": 235, "b": 2, "split": "place"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 235, "total": "?", "answer": 470}],
        [{"k": "barmodel", "mode": "equal", "groups": 16, "each": 26, "total": 416}, {"k": "barbuilder", "story": "26 × 15 = 390. Use this to work out 26 × 16.", "target": {"mode": "equal", "groups": 16, "each": 26, "total": 416}}, {"k": "column", "op": "+", "a": "390", "b": "26", "mode": "steps"}],
        [{"k": "numberline", "from": 4400, "to": 4500, "step": 10, "labels": "ends", "jumps": [[4500, 4455, "− 45"]], "marks": [4455]}, {"k": "column", "op": "-", "a": "4500", "b": "45", "mode": "steps"}, {"k": "pvchart", "digits": "4500"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Truck", "value": 5289}, {"label": "Train", "value": 4488}]}, {"k": "barbuilder", "story": "A truck goes 123 km a day for 43 days. A train goes 132 km a day for 34 days. Which goes further? How much further?", "target": {"mode": "compare", "bars": [{"label": "Truck", "value": 5289}, {"label": "Train", "value": 4488}]}}, {"k": "column", "op": "×", "a": "123", "b": "43", "mode": "steps"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 5000, "to": 5100, "step": 10, "labels": "ends", "jumps": [[5100, 5049, "− 51"]], "marks": [5049]}, {"k": "column", "op": "-", "a": "5100", "b": "51", "mode": "steps"}, {"k": "pvchart", "digits": "5100"}],
        [{"k": "column", "op": "+", "a": "39474", "b": "1462", "mode": "steps"}, {"k": "barbuilder", "story": "1,462 × 27 = 39,474. Use it to work out 1,462 × 28.", "target": {"mode": "equal", "groups": 28, "each": 1462, "total": "?"}}, {"k": "pvchart", "digits": "39474"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "hundred", "multiples": 4, "window": [1, 40]}, {"k": "hundred", "multiples": 4, "window": [1, 40]}),
        ([{"k": "base10", "a": 470, "b": 299, "op": "+"}, {"k": "pvchart", "digits": 470, "cols": ["H", "T", "O"]}], {"k": "numberline", "from": 450, "to": 800, "step": 50, "labels": "all", "jumps": [[470, 770, "+ 300"], [770, 769, "− 1"]]}),
        ({"k": "clock", "time": "5:05", "to": "5:45"}, [{"k": "timeline", "start": "5:05", "end": "5:45", "ticks": 5}, {"k": "clock", "time": "5:05", "to": "5:45"}]),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 35, "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 35, "cols": ["Th", "H", "T", "O"]}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 12, "each": 1497, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 1497, "total": "?"}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "equal", "groups": 12, "each": 1497, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 1497, "total": "?"}),
        ({"k": "pvchart", "digits": "3700"}, {"k": "numberline", "from": 3600, "to": 3700, "step": 10, "labels": "ends", "jumps": [[3700, 3663, "− 37"]], "marks": [3663]}),
        ({"k": "column", "op": "×", "a": "152", "b": "6", "mode": "steps"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 152, "total": "?", "answer": 912}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "2300"}, {"k": "numberline", "from": 2200, "to": 2300, "step": 10, "labels": "ends", "jumps": [[2300, 2277, "− 23"]], "marks": [2277]}),
        ({"k": "pvchart", "digits": "4300"}, {"k": "numberline", "from": 4300, "to": 4350, "step": 5, "labels": "ends", "jumps": [[4300, 4343, "+ 43"]], "marks": [4343]}),
        ({"k": "column", "op": "×", "a": "121", "b": "3", "mode": "steps"}, {"k": "column", "op": "×", "a": "363", "b": "4", "mode": "steps"}),
        ({"k": "barmodel", "mode": "equal", "groups": 12, "each": 85, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 85, "total": "?"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "4100"}, {"k": "numberline", "from": 4000, "to": 4100, "step": 10, "labels": "ends", "jumps": [[4100, 4059, "− 41"]], "marks": [4059]}),
        ({"k": "pvchart", "digits": "3200"}, {"k": "numberline", "from": 3100, "to": 3200, "step": 10, "labels": "ends", "jumps": [[3200, 3168, "− 32"]], "marks": [3168]}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 134, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 134, "total": "?"}),
        ({"k": "numberline", "from": 20900, "to": 21000, "step": 10, "labels": "ends", "jumps": [[21000, 20979, "− 21"]], "marks": [20979]}, {"k": "numberline", "from": 20900, "to": 21000, "step": 10, "labels": "ends", "jumps": [[21000, 20979, "− 21"]], "marks": [20979]}),
        ({"k": "column", "op": "×", "a": "235", "b": "2", "mode": "steps"}, {"k": "column", "op": "×", "a": "470", "b": "4", "mode": "steps"}),
        ({"k": "barmodel", "mode": "equal", "groups": 16, "each": 26, "total": 416}, {"k": "barmodel", "mode": "equal", "groups": 16, "each": 26, "total": 416}),
        ({"k": "pvchart", "digits": "4500"}, {"k": "barmodel", "mode": "partwhole", "whole": 4500, "parts": [45, "?"], "answer": 4455}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Truck", "value": 5289}, {"label": "Train", "value": 4488}]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Truck", "value": 5289}, {"label": "Train", "value": 4488}]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 5000, "to": 5100, "step": 10, "labels": "ends", "jumps": [[5100, 5049, "− 51"]], "marks": [5049]}, {"k": "numberline", "from": 5000, "to": 5100, "step": 10, "labels": "ends", "jumps": [[5100, 5049, "− 51"]], "marks": [5049]}),
        ({"k": "column", "op": "+", "a": "39474", "b": "1462", "mode": "steps"}, {"k": "barmodel", "mode": "equal", "groups": 28, "each": 1462, "total": "?"}),
    ],
})
# ---- end best tools ----
