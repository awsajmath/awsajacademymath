"""G5 · Mental calculations and estimation.
Sources: WRM Y6 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach, true or false and its Guide D
teaching guide (Curriculum Hub). Pictures are redrawn: a strategy card (partition, round and adjust, same
difference, double and halve, factors), rounding number lines, and a price list in Qatari riyals (QR)."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g5_w09 import card, round_line, price_tag, LIST

STRAT = [("Partition", "39 + 13 = 30 + 10 + 9 + 3"), ("Round and adjust", "39 + 13 = 40 + 13 − 1"),
         ("Same difference", "34 − 29 = 35 − 30"), ("Double and halve", "36 × 5 = 18 × 10")]

L = dict(
    id="G5_Mental_calculations_and_estimation", warm_h=30, check_h=44,
    tools=["numberline", "hundred", "pvchart", "multchart"],
    grade="Grade 5",
    title="Mental calculations and estimation",
    ican="I can choose a quick mental strategy for a calculation, and round to estimate and check.",
    ccss="5.OA.A.2, 4.NBT.A.3",
    wrm="WRM Year 6 · Autumn Block 2 · Step 16",
    warm_domains=["Fractions", "Measurement", "Geometry", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">2½ = {BOX} halves</p>', a="5", slide="2½ = ___ halves"),
             high=dict(q=f'<p class="big">3⅜ = {BOX} eighths</p>', a="27", slide="3⅜ = ___ eighths")),
        dict(low=dict(q=f'<p class="big">2 m 45 cm = {BOX} cm</p>', a="245", slide="2 m 45 cm = ___ cm"),
             high=dict(q=f'<p class="frame">1,250 m = {SBOX} km {SBOX} m</p>', a="1 km 250 m", slide="1,250 m = ___ km ___ m")),
        dict(low=dict(q=f'Are lines that meet at a right angle parallel or perpendicular?{choices(["parallel", "perpendicular"])}', a="perpendicular", slide="Are lines that meet at a right angle parallel or perpendicular?"),
             high=dict(q=f'How many pairs of parallel sides does a rectangle have?<p class="big">{BOX}</p>', a="2", slide="How many pairs of parallel sides does a rectangle have?")),
        dict(low=dict(q=f'<p class="big">5 minutes = {BOX} seconds</p>', a="300", slide="5 minutes = ___ seconds"),
             high=dict(q=f'<p class="big">2 days 6 hours = {BOX} hours</p>', a="54", slide="2 days 6 hours = ___ hours")),
    ],
    prereq=[
        dict(q=f'<p class="frame">39 rounded to the nearest 10 is {SBOX}</p>', a="40", slide="Round 39 to the nearest 10."),
        dict(q=f'<p class="big">Double 18 = {BOX}</p>', a="36", slide="Double 18 = ___"),
        dict(q=f'<p class="big">40 + 13 = {BOX}</p>', a="53", slide="40 + 13 = ___"),
    ],
    intro=dict(
        vocab=[("mental", "done in your head"), ("estimate", "a close answer (≈)"),
               ("round", "change to a near, easy number")],
        svg=card(STRAT, w=400),
        rule="Look at the numbers first. Choose the quickest strategy. Round to estimate and check your answer.",
        stem="I used ___ because ___.",
    ),
    ido=[
        dict(prompt="Work out 39 + 13 in your head. Two ways.",
             svg=card(STRAT[:2], hi="Round and adjust"),
             work=S("39 + 13 = □"), a="52",
             notes="THINK ALOUD: “Partition: 30 + 10 = 40, 9 + 3 = 12, 40 + 12 = 52.” Then: “39 is 1 less than 40. 40 + 13 = 53. I added 1 too many, so take 1 off: 52.” ASK: “Which was quicker?”"),
        dict(prompt="Work out 34 − 29 in your head.",
             svg=card(STRAT[2:3], hi="Same difference"),
             work=S("34 − 29 = 35 − 30 = □"), a="5",
             notes="SAY: “Add 1 to both numbers. The difference stays the same. 35 − 30 = 5.” Or count on: “29 to 30 is 1, 30 to 34 is 4, so 5.”"),
        dict(prompt="Work out 36 × 5 in your head.",
             svg=card(STRAT[3:4], hi="Double and halve"),
             work=S("36 × 5 = 18 × 10 = □"), a="180",
             notes="SAY: “Halve 36: 18. Double 5: 10. 18 × 10 = 180.” “Halve one, double the other: the answer stays the same.” Check: 30 × 5 = 150, 6 × 5 = 30, 180."),
    ],
    wedo=[
        dict(prompt="Work out 38 + 21. Which strategy?",
             work=choices(["Partition", "Round and adjust"]) + S("38 + 21 = □"), a="59 (38 + 20 + 1)",
             notes="ASK: “Which number is close to a ten?” 21 is near 20. “38 + 20 = 58, add 1: 59.” Partners say: “I used round and adjust because 21 is near 20.”"),
        dict(prompt="Work out 3,001 − 2,999.",
             work=S("3,001 − 2,999 = □"), a="2",
             notes="SAY: “The numbers are close. Count on: 2,999 to 3,000 is 1, 3,000 to 3,001 is 1. So 2.” “Don't use a column method!”"),
        dict(prompt="Estimate 680 − 410. Round to the nearest 100.",
             svg=round_line(600, 700, 10, 680, near=700, blank=True),
             work=S("680 − 410 ≈ □ − □ = □"), a="700 − 400 = 300",
             notes="ASK: “Is 680 closer to 600 or 700?” Ring 700 on the line. “410 is near 400. 700 − 400 = 300.” “≈ means about.” The exact answer is 270: close to 300."),
        dict(prompt="Work out 15 × 14. Use factors or double and halve.",
             work=S("15 × 14 = 30 × □ = □"), a="30 × 7 = 210",
             notes="ASK: “Which can we halve? 14 → 7. Double 15 → 30. 30 × 7 = 210.” Or factors: 3 × 5 × 2 × 7 = 21 × 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Partition to add.",
             work=S("25 + 48", "20 + 40 = □ &nbsp; 5 + 8 = □", "25 + 48 = □"), a="60, 13, 73"),
        dict(stars=1, prompt="Round and adjust: QR 49 + QR 79",
             work=S("QR 50 + QR 80 = □", "QR 49 + QR 79 = □"), a="QR 130. QR 130 − QR 2 = QR 128."),
        dict(stars=1, prompt="Round and adjust: 99 cm × 5",
             work=S("100 cm × 5 = □", "99 cm × 5 = □"), a="500 cm. 500 − 5 = 495 cm."),
        dict(stars=2, prompt="Work out QR 10 − QR 5.99. Count on.",
             work=S("QR 5.99 → QR 6 is □", "QR 6 → QR 10 is □", "QR 10 − QR 5.99 = □"), a="QR 0.01 + QR 4 = QR 4.01"),
        dict(stars=2, prompt="Estimate 720 − 290. Round to the nearest 100.",
             svg=round_line(200, 300, 10, 290, near=300, blank=True),
             work=S("720 − 290 ≈ □ − □ = □"), a="700 − 300 = 400 (exact: 430)"),
        dict(stars=2, prompt="Estimate the total cost of all 4 things.",
             svg=price_tag([("Bike", "QR 2,750"), ("Boat", "QR 19,500"), ("Car", "QR 24,999"), ("Truck", "QR 45,000")], title="Prices"),
             work=S("≈ □ + □ + □ + □", "≈ □"), a="QR 3,000 + QR 20,000 + QR 25,000 + QR 45,000 ≈ QR 93,000"),
        dict(stars=3, prompt="Choose the best method: 4 × 23 × 5",
             work=S("4 × 5 = □", "□ × 23 = □"), a="4 × 5 = 20. 20 × 23 = 460."),
        dict(stars=3, prompt="Is 29 × 59 more or less than 1,800? Explain without working it out.",
             work=choices(["more", "less"]) + lines(2), a="Less. 30 × 60 = 1,800, and 29 and 59 are both smaller, so the answer is less."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 57 + 35 in your head. Say your strategy.",
             work=S("57 + 35 = □") + LIST("I used", 22), a="92 (e.g. 50 + 30 = 80, 7 + 5 = 12, 80 + 12 = 92)"),
        dict(wide=True, prompt="Estimate 790 − 210.",
             work=S("≈ □ − □ = □"), a="≈ 800 − 200 = 600"),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 16), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 16 · Mental calculations and estimation"
L["guide_url"] = "https://drive.google.com/file/d/1G22JKi24jP6sYbettoGa70rlHQFPRUKa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Look at the numbers first, choose the quickest mental strategy (partition, round and adjust, same difference, double and halve), and round to estimate and check. “I used ___ because ___.”</p>
<div class="dnm"><b>Do not miss:</b> after rounding, adjust back (39 + 13: 40 + 13 = 53, then − 1). Round to the right place for the size of the number.</div>
<h4>Key model</h4><p>The strategy card and a rounding number line.</p>
<h4>Avoid</h4><p>A column method for everything. Forcing one strategy on every question.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, measurement, geometry, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>39 rounds to 40.</li><li>Double 18 = 36.</li><li>40 + 13 = 53.</li></ul>
<div class="dnm"><b>Gate:</b> students must round to the nearest 10 and add a multiple of 10 mentally. If not, run the TA Pre-teach with a number line first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mental</b> = in your head</li><li><b>estimate</b> = a close answer (≈)</li><li><b>round</b> = change to a near, easy number</li></ul>
<h4>Routine</h4><p>Look at the numbers → pick a strategy from the card → work it out → estimate to check → say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>39 + 13: partition, then round and adjust.</li><li>34 − 29: same difference (35 − 30).</li><li>36 × 5: double and halve (18 × 10).</li></ol>
<h4>Watch for</h4><ul><li><b>Forgets to adjust:</b> “You added 1 to round. Take it back off.”</li><li><b>Doubles both:</b> “Halve one, double the other.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names a strategy. Partner B says why it fits the numbers. Swap.</p>
<h4>Watch for</h4><ul><li><b>Column method for 3,001 − 2,999:</b> “The numbers are close. Count on.”</li><li><b>Leaves 680 as 680:</b> “Nearest 100: 600 or 700?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Partition or round and adjust?” then “Why?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Strategy card and a number line on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: one addition strategy and rounding to estimate. Leave ★★★ until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>57 + 35 = 92 with a named strategy. Shows: chooses a mental strategy.</li><li>790 − 210 ≈ 600. Shows: rounds to estimate.</li></ul>
<h4>Show call</h4><p>“48 × 19 is less than 1,000. True or false? Estimate to decide.” (50 × 20 = 1,000. Both numbers were rounded up, so 48 × 19 is less: true.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I used ___ because ___.” “___ is close to ___, so ___.” “___ rounded to the nearest ___ is ___.” “I rounded ___ to ___, then adjusted by ___.”</p><h4>Support</h4><p>Strategy card, number line, hundred square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Round to the nearest 10.", say="“Is 39 closer to 30 or 40?”",
        ell="Frame: “39 rounds to 40.”", tier2="Number line 30 to 40: point to 39.",
        watch="Writing 30. “Which ten is closer?”",
        stuck="Gate: if rounding is weak, run the TA Pre-teach first."),
    _gd(point="Double mentally.", say="“Double 18: double 10, double 8.”",
        ell="Teach “double” = two lots of.", tier2="Partition 18 into 10 and 8.",
        watch="Writing 28. “Double 8 is 16, not 8.”"),
    _gd(point="Add a multiple of 10.", say="“40 and 10 is 50, add 3.”",
        ell="Frame: “40 plus 13 is 53.”", tier2="Hundred square: jump down 1 row from 40.",
        watch="Writing 413. “Add, don't join the digits.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Look at the numbers first. Choose the quickest strategy. Estimate to check.",
                       ell="Pre-teach 3 words: mental, estimate, round. Show “≈” and say “about”.",
                       student="“I used ___ because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Strategy card on the desk. Point to one row at a time.")
for p, g in zip(L["ido"], [
    _gd(point="Round and adjust: 40 + 13 − 1 = 52.", say="“I added 1 too many, so take 1 off.”",
        student="“I used round and adjust because 39 is near 40.”",
        steps="1. 39 → 40. 2. 40 + 13 = 53. 3. Take 1 off: 52.",
        ell="Gesture: add 1, then take 1 back.", tier2="Number line: jump to 40, jump 13, step back 1.",
        watch="Answering 53. “You added 1 to round. Take it back off.”"),
    _gd(point="Same difference: add 1 to both.", say="“Move both numbers up 1. The gap stays the same.”",
        student="“I used same difference because 29 is near 30.”",
        steps="1. 34 + 1 = 35. 2. 29 + 1 = 30. 3. 35 − 30 = 5.",
        ell="Two fingers apart: move both hands, same gap.", tier2="Number line: show the gap moving.",
        watch="Adding 1 to only one number. “Move BOTH by 1.”"),
    _gd(point="Double and halve: 18 × 10.", say="“Halve one. Double the other.”",
        student="“I used double and halve because × 10 is easy.”",
        steps="1. Halve 36: 18. 2. Double 5: 10. 3. 18 × 10 = 180.",
        ell="Teach “halve” and “double” with hand moves.", tier2="Array: 36 × 5 cut and moved into 18 × 10.",
        watch="Doubling both (72 × 10). “Halve one, double the other.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="21 is near 20: round and adjust.", say="“Which number is near a ten?”",
        ell="Frame: “I used ___ because 21 is near 20.”", tier2="Number line: jump 20, step 1.",
        watch="Taking 1 off (57). “21 is 1 MORE than 20: add 1.”"),
    _gd(point="Close numbers: count on.", say="“How far from 2,999 to 3,001?”",
        ell="Teach “count on” with finger hops.", tier2="Number line 2,998 to 3,002.",
        watch="Column method with errors. “The numbers are close. Count on.”"),
    _gd(point="Round both to the nearest 100, then subtract.", say="“Is 680 closer to 600 or 700?”",
        ell="Teach “≈” = about. Frame: “680 rounded to the nearest 100 is ___.”", tier2="Number line 600 to 700: ring the nearer hundred.",
        watch="Rounding to the nearest 10. “Nearest 100: 700 or 800?”"),
    _gd(point="Halve 14, double 15: 30 × 7.", say="“Which number is even? Halve that one.”",
        ell="Frame: “I halved ___ and doubled ___.”", tier2="Give the choice: halve 14 or 15?",
        watch="Halving 15 (7.5). “Halve the even number.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Partition: tens, then ones, then add.",
        steps="1. Tens: 20 + 40. 2. Ones: 5 + 8. 3. Add both parts.",
        tell="“Tens with tens, ones with ones.”",
        ell="Frame: “20 plus 40 is 60.”", tier2="Base 10 blocks for 25 and 48.",
        watch="Writing 613. “Add 60 and 13: 73.”"),
    _gd(point="Round up, add, then take back QR 2.",
        steps="1. QR 49 → QR 50, QR 79 → QR 80. 2. QR 50 + QR 80 = QR 130. 3. You added QR 2: take QR 2 off.",
        tell="“Look out: you rounded TWO numbers, so take 2 off.”",
        ell="Teach “riyals” (QR). Frame: “I took off ___.”", tier2="Play QR notes.",
        watch="Taking off QR 1 only. “How many did you add in total?”"),
    _gd(point="99 × 5 = 100 × 5 − 5.",
        steps="1. 100 × 5 = 500. 2. That is 5 too many. 3. 500 − 5 = 495.",
        tell="“5 lots of 1 extra: take 5 off, not 1.”",
        ell="Frame: “I took off 5 because ___.”", tier2="Draw 5 bars of 99, each 1 short of 100.",
        watch="Answering 499. “You added 1 five times.”"),
    _gd(point="★★ Count on from QR 5.99 to QR 10.",
        steps="1. QR 5.99 → QR 6: 1 dirham (QR 0.01). 2. QR 6 → QR 10: QR 4. 3. Add: QR 4.01.",
        tell="“Hop to the next riyal first. Look out: 1 dirham is QR 0.01.”",
        ell="Teach “dirham” and “change”.", tier2="Coins: give a 1 dirham coin, then QR 4 in notes.",
        watch="Writing QR 5.01 or QR 4.99. “Count on: 1 dirham, then QR 4.”"),
    _gd(point="★★ Round each to the nearest 100, then subtract.",
        steps="1. 720 ≈ 700. 2. 290 is near 300: ring it on the line. 3. 700 − 300 = 400.",
        tell="“Ring the nearer hundred on the line first. Look at the tens digit.”",
        ell="Teach “≈” = about.", tier2="Number line with 700 and 800 marked too.",
        watch="Rounding 290 to 200. “9 tens: round up.”"),
    _gd(point="★★ Round prices to estimate a total.",
        steps="1. Round each price to the nearest QR 1,000. 2. Add the round numbers.",
        tell="“QR 24,999 is almost QR 25,000.”",
        ell="Teach “total” = all together.", tier2="Round 2 prices only first.",
        watch="Adding exact prices with errors. “Estimate: use round numbers.”"),
    _gd(point="★★★ Reorder to make × 20.",
        steps="1. Spot 4 × 5 = 20. 2. 20 × 23 = 460.",
        tell="“Look for a pair that makes 10, 20 or 100.”",
        ell="Frame: “I multiplied ___ first because ___.”", tier2="Give the hint: 4 × 5 first.",
        watch="Working left to right (92 × 5). “Which pair is easy?”", reveals="Uses the commutative law. Skip if overloaded."),
    _gd(point="★★★ Both numbers rounded up, so the answer is less.",
        steps="1. 29 → 30, 59 → 60. 2. 30 × 60 = 1,800. 3. Both went up, so 29 × 59 is less.",
        tell="“Did the numbers get bigger or smaller when you rounded?”",
        ell="Frame: “It is less because ___.”", tier2="Compare 3 × 6 with 2 × 5 first.",
        watch="Choosing more. “We rounded UP. The real numbers are smaller.”", reveals="Reasons with estimates. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="57 + 35 = 92 with a strategy named.", reveals="Chooses and names a mental strategy.",
        ell="Read it aloud. Point to the strategy card.", tier2="Strategy card allowed. No other help.",
        watch="A column method or no strategy named. Note it: practice naming strategies."),
    _gd(point="790 − 210 ≈ 800 − 200 = 600.", reveals="Rounds to estimate.",
        ell="Read it aloud. Point to “≈”.", tier2="Allow a number line.",
        watch="Exact answer only (580). Note it: re-teach “estimate means round first”."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from defs._yb28 import upgrade28, swap, Wm, calc, fr, mc, tf_rows, fillpics

NLJ = lambda a, b, jumps, **k: dict(k="numberline", **{"from": a, "to": b}, jumps=jumps, **k)
PVT = lambda d: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": d}
swap(L, "youdo", 2, dict(stars=1, prompt="Is each strategy correct? Circle True or False.",
                          work=tf_rows("99 × 5 = 500 − 5", "39 + 13 = 40 + 13 + 1", "34 − 29 = 35 − 30"),
                          a="True. False (40 + 13 − 1: we added 1 too many). True.", wide=True),
     intro="In this problem we check 3 strategies.", point="★ Round and adjust: if we round up, we take the extra off. Same difference: add 1 to both numbers.",
     steps="1. Read one line. 2. What did we round? 3. Did we take the extra back off? 4. Circle True or False.",
     tell="“Rounded up? Then take it back off: minus, not plus.”", ell="Teach True = right, False = not right. Frame: “We rounded ___ up, so we take ___ off.”",
     tier2="Number line: 39 + 13 as 40 + 13, then hop back 1.", watch="Calling 39 + 13 = 40 + 13 + 1 true. Response: “40 is 1 more than 39. Take the 1 back off.”",
     tools=[NLJ(35, 55, [[39, 40, "+ 1"], [40, 53, "+ 13"], [53, 52, "− 1"]])])
swap(L, "youdo", 4, dict(stars=2, prompt="Which is the best estimate of 720 − 290? Circle it.",
                          svg=round_line(200, 300, 10, 290, near=300, blank=True), work=mc(["300", "400", "500", "1,000"]),
                          a="b) 400 (700 − 300; exact: 430)"),
     intro="In this problem we choose the best estimate.", point="★★ Round each number to the nearest 100: 720 ≈ 700, 290 ≈ 300, so 700 − 300 = 400.",
     steps="1. 720 ≈ 700. 2. 290 is near 300: ring it on the line. 3. 700 − 300 = 400. 4. Circle b.",
     tell="“Round first. Then subtract the round numbers.”", ell="Teach “≈” = about. Frame: “720 − 290 is about ___.”",
     tier2="Number line with 700 and 800 marked too.", watch="Circling 1,000 (added). Response: “Is it + or −? Look at the sign.”",
     tools=[NLJ(200, 800, [[700, 400, "− 300"]], step=100, labels="all")])
L["youdo"][5]["multistep"] = True
L["youdo"][5]["work"] = fr("Total ≈ QR {B}")
L["youdo"][5]["prompt"] = "Round each price to the nearest QR 1,000. Estimate the total cost of all 4 things."

upgrade28(L,
    warm4=[
        Wm(calc("9 × 7 ="), "63", "9 × 7 = ___", "Times facts", "fluency", calc=True),
        Wm(f'Is 51 a prime number? Circle.{mc(["Yes", "No"])}', "No (51 = 3 × 17)", "Is 51 a prime number?", "Primes", "last week"),
        Wm(f'Round 46,280 to the nearest 1,000.{fr("{B}")}', "46,000", "Round 46,280 to the nearest 1,000.", "Rounding", "last month"),
        Wm(calc("3/8 + 4/8 ="), "7/8", "3/8 + 4/8 = ___", "Fractions", "last term", calc=True),
    ],
    student_intro="In this lesson we will choose a quick way to calculate in our heads. We round to estimate and check.",
    warm_tier2="Multiplication chart for box 1; arrays for box 2; number line for box 3; fraction strips for box 4.",
    intros=dict(
        prereq=["In this problem we round 39 to the nearest 10.", "In this problem we double 18.", "In this problem we add 40 and 13."],
        ido=["In this problem we add 39 + 13 in 2 ways.", "In this problem we subtract 34 − 29 with the same difference.",
             "In this problem we find 36 × 5 by doubling and halving."],
        wedo=["In this problem we choose a strategy for 38 + 21.", "In this problem we find 3,001 − 2,999 in our heads.",
              "In this problem we estimate 680 − 410.", "In this problem we find 15 × 14 with factors."],
        youdo=["In this problem we partition to add 25 + 48.", "In this problem we round and adjust to add prices.", "",
               "In this problem we count on to find QR 10 − QR 5.99.", "", "In this problem we estimate the total cost.",
               "In this problem we choose the best order for 4 × 23 × 5.", "In this problem we explain if 29 × 59 is more or less than 1,800."],
        exit=["In this problem we add 57 + 35 and say our strategy.", "In this problem we estimate 790 − 210."]),
    tools=dict(
        prereq=[[NLJ(30, 40, [], labels="all")], [{"k": "pvchart", "digits": "18"}], [NLJ(40, 60, [[40, 50, "+ 10"], [50, 53, "+ 3"]])]],
        ido=[[NLJ(35, 55, [[39, 40, "+ 1"], [40, 53, "+ 13"], [53, 52, "− 1"]])], [NLJ(25, 40, [[29, 34, "+ 5"], [30, 35, "+ 5"]])],
             [{"k": "array", "rows": 5, "cols": 36}, {"k": "multchart", "col": 5}]],
        wedo=[[NLJ(35, 60, [[38, 58, "+ 20"], [58, 59, "+ 1"]])], [NLJ(2990, 3010, [[2999, 3000, "+ 1"], [3000, 3001, "+ 1"]])],
              [NLJ(400, 700, [[410, 400, "≈"], [680, 700, "≈"]], step=10, labels=[400, 500, 600, 700])], [{"k": "multchart", "col": 7}]],
        youdo=[[PVT("73")], [{"k": "coins", "bills": [50, 10, 10, 5, 1, 1, 1, 1], "price": "QR 128"}], None,
               [NLJ(5, 10, [[5.99, 6, "+ 0.01"], [6, 10, "+ 4"]], decimals=2)], None, [PVT("93,000")],
               [{"k": "multchart", "col": 5, "hit": [4, 5]}], [{"k": "multchart", "col": 6, "hit": [3, 6]}]],
        exit=[[NLJ(55, 95, [[57, 87, "+ 30"], [87, 92, "+ 5"]])], [NLJ(200, 800, [[800, 600, "− 200"]], step=100, labels="all")]]))
fillpics(L)
