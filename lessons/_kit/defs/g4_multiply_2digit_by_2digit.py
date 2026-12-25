"""G4 · Multiply a 2-digit number by a 2-digit number.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 3 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: an area model grid beside the column
method on squared paper (place value headings, the placeholder 0 in red, labels for each row), and error checks."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_pics import timeline  # picture fixes (G4)
from defs._g4_problems import S
from defs._w09_g3g4 import says_t
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col
from defs._w07_g4 import lmul, area

M = lambda *a, **k: lmul(*a, xrow=True, **k)   # dashed strip under each partial product for exchanged digits
SAYS = lambda name, t: says_t(name, t, w=360, fs=24)

L = dict(
    id="G4_Multiply_2digit_by_2digit", warm_h=30, check_h=46,
    tools=["grid", "multchart", "pvchart"],
    grade="Grade 4",
    title="Multiply a 2-digit number by a 2-digit number",
    ican="I can multiply a 2-digit number by a 2-digit number using the column method.",
    ccss="4.NBT.B.5",
    wrm="WRM Year 5 · Spring Block 1 · Step 3",
    warm_domains=["Fractions", "Time", "Money", "Shapes"],
    warm=[
        dict(low=dict(q=f'Write &lt;, &gt; or =.<p class="big">5/8 {SBOX} 7/8</p>', a="&lt;", slide="Write <, > or =: 5/8 ○ 7/8"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">3/4 {SBOX} 3/6</p>', a="&gt; (quarters are bigger than sixths)", slide="Write <, > or =: 3/4 ○ 3/6")),
        dict(low=dict(q=f'Lunch starts at 12:10. It lasts 25 minutes. It ends at<p class="big">{SBOX}</p>', a="12:35", slide="Lunch starts at 12:10. It lasts 25 minutes. It ends at ___"),
             high=dict(q=f'A movie starts at 11:50 a.m. It lasts 35 minutes. It ends at<p class="big">{SBOX}</p>', a="12:25 p.m.", slide="A movie starts at 11:50 a.m. It lasts 35 minutes. It ends at ___")),
        dict(low=dict(q=f'2 quarters + 1 dime + 3 pennies =<p class="big">{SBOX}¢</p>', a="63¢", slide="2 quarters + 1 dime + 3 pennies = ___¢"),
             high=dict(q=f'You have 3 quarters. A drink costs 90¢. How much more do you need?<p class="big">{SBOX}¢</p>', a="15¢", slide="You have 3 quarters. A drink costs 90¢. How much more do you need?")),
        dict(low=dict(q=f'How many right angles does a rectangle have?<p class="big">{SBOX}</p>', a="4", slide="How many right angles does a rectangle have? ___"),
             high=dict(q=f'A shape has 4 equal sides and no right angles. What is it?{lines(1)}', a="a rhombus", slide="A shape has 4 equal sides and no right angles. What is it?")),
    ],
    prereq=[
        dict(q=f'<p class="big">7 × 30 = {SBOX}</p>', a="210", slide="7 × 30 = ___"),
        dict(q=f'<p class="big">47 × 3 = {SBOX}</p>', a="141", slide="47 × 3 = ___"),
        dict(q=f'<p class="big">84 + 560 = {SBOX}</p>', a="644", slide="84 + 560 = ___"),
    ],
    intro=dict(
        vocab=[("partial product", "the answer for one part: 23 × 1 or 23 × 30"),
               ("placeholder", "the 0 in the ones column when we multiply by tens"),
               ("exchange", "10 ones make 1 ten: carry it to the next column")],
        svg=row(area(23, 31, fill=True), M("23", "31", "23", "690", "713", labels=("(23 × 1)", "(23 × 30)")), gap=40),
        rule="Multiply by the ones. Then write a placeholder 0 and multiply by the tens. Add the two partial products.",
        stem="First I multiply ___ by ___ ones. Then I multiply ___ by ___ tens. I add ___ and ___.",
    ),
    ido=[
        dict(prompt="32 × 21", svg=row(area(32, 21), M("32", "21"), gap=40), a="32 × 1 = 32, 32 × 20 = 640, 32 + 640 = 672",
             notes="SAY: 'Area model first: 600, 40, 30 and 2.' Then the column method: 32 × 1 = 32. SAY: 'Now the 2 tens. I write a placeholder 0 first.' 32 × 2 = 64 next to the 0: 640. Add: 672. Point: the two rows of the column method are the two rows of the area model."),
        dict(prompt="43 × 26", svg=M("43", "26"), a="43 × 6 = 258, 43 × 20 = 860, 258 + 860 = 1,118",
             notes="THINK ALOUD: '3 × 6 = 18. Write 8, exchange the 1 ten.' 4 × 6 = 24, + 1 = 25: 258. 'Placeholder 0 for the tens row.' 3 × 2 = 6, 4 × 2 = 8: 860. Add: 1,118. ASK: 'Estimate: 40 × 30 = 1,200. Is 1,118 sensible?'"),
        dict(prompt="Saad says 28 × 41 = 140. Is Saad right?", svg=row(M("28", "41", "28", "112", "140", write=False), SAYS("Saad", "28 × 41 = 140"), gap=30),
             work=yes_no() + f'<p class="frame">28 × 41 = {BOX}</p>', a="No. Estimate 30 × 40 = 1,200. Saad forgot the placeholder 0: 28 × 40 = 1,120, so 28 + 1,120 = 1,148",
             notes="ASK: 'Estimate first: 30 × 40 = 1,200. Can the answer be 140?' Point to the second row: 112. SAY: 'Saad multiplied by 4, not 40. The 4 is 4 tens.' Redo: 1,120. Total 1,148."),
    ],
    wedo=[
        dict(prompt="21 × 14", svg=M("21", "14"), a="21 × 4 = 84, 21 × 10 = 210, 84 + 210 = 294",
             notes="Partner A does the ones row (84), partner B the tens row with the placeholder (210). Add together: 294."),
        dict(prompt="35 × 23", svg=M("35", "23"), a="35 × 3 = 105, 35 × 20 = 700, 105 + 700 = 805",
             notes="ASK: '5 × 3 = 15. What do I write? What do I exchange?' 105. Then placeholder 0: 35 × 2 = 70, so 700. Add: 805."),
        dict(prompt="Find the missing digits.", svg=M("52", "16", "3?2", "5?0", "8?2", labels=("(52 × 6)", "(52 × 10)")),
             a="312, 520, 832: the missing digits are 1, 2 and 3",
             notes="ASK: 'What is 52 × 6?' (312.) 'What is 52 × 10?' (520.) Then add: 832. SAY: 'Each row is a partial product. Work each one out.'"),
        dict(prompt="Estimate first. Then work out 38 × 52.", svg=M("38", "52"), work=f'<p class="frame">Estimate: 40 × 50 = {BOX}</p>',
             a="Estimate 2,000. 38 × 2 = 76, 38 × 50 = 1,900, 76 + 1,900 = 1,976",
             notes="Round both: 40 × 50 = 2,000. Then 38 × 2 = 76 (one exchange), 38 × 5 tens = 1,900. Total 1,976. ASK: 'Close to 2,000?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the facts.", work=S("8 × 7 = □", "8 × 70 = □", "23 × 3 = □", "23 × 30 = □"), a="56 · 560 · 69 · 690"),
        dict(stars=1, prompt="Use the area model: 31 × 12.", svg=area(31, 12), work=f'<p class="frame">31 × 12 = {BOX} + {BOX} + {BOX} + {BOX} = {BOX}</p>',
             a="300 + 10 + 60 + 2 = 372"),
        dict(stars=1, prompt="24 × 12", svg=M("24", "12"), a="48 + 240 = 288"),
        dict(stars=2, prompt="45 × 32", svg=M("45", "32"), a="90 + 1,350 = 1,440"),
        dict(stars=2, prompt="67 × 24", svg=M("67", "24"), a="268 + 1,340 = 1,608"),
        dict(stars=2, prompt="Majid says 36 × 24 = 844. Find the mistake.", svg=row(M("36", "24", "124", "720", "844", write=False), SAYS("Majid", "36 × 24 = 844"), gap=30),
             work=f'<p class="frame">The mistake is {BOX}</p><p class="frame">36 × 24 = {BOX}</p>',
             a="Majid forgot to exchange: 36 × 4 = 144, not 124. 144 + 720 = 864"),
        dict(stars=3, prompt="A school trip uses 28 buses. Each bus holds 52 students. How many students can go?", svg=M("52", "28"),
             work=f'<p class="frame">{BOX} students</p>', a="52 × 28 = 416 + 1,040 = 1,456 students"),
        dict(stars=3, prompt="A hall floor has 38 rows of tiles. There are 64 tiles in each row. How many tiles?", svg=M("64", "38"),
             work=f'<p class="frame">{BOX} tiles</p>', a="64 × 38 = 512 + 1,920 = 2,432 tiles"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Work out 23 × 14. Use the column method.", svg=M("23", "14"), a="23 × 4 = 92, 23 × 10 = 230, 92 + 230 = 322"),
        dict(wide=True, work=f'<p class="frame">Estimate: 50 × 60 = {BOX}</p><p class="frame">The mistake is {BOX}</p><p class="frame">47 × 63 = {BOX}</p>',
             prompt="Khadija says 47 × 63 = 423. Estimate to show Khadija is wrong. Then find the mistake.",
             svg=M("47", "63"), a="Estimate 50 × 60 = 3,000, so 423 is far too small. Khadija multiplied by 6, not 6 tens (no placeholder 0). 47 × 63 = 141 + 2,820 = 2,961"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 3 · Multiply a 2-digit number by a 2-digit number"
L["guide_url"] = "https://drive.google.com/file/d/1PeRfRU2Ku_xI1WnUaHxBlN6Ln-j9KG86/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Multiply by the ones, then write a placeholder 0 and multiply by the tens, then add the two partial products: “First I multiply by the ones. Then I multiply by the tens.”</p>
<div class="dnm"><b>Do not miss:</b> the 2 in 26 means 2 tens. The tens row always starts with the placeholder 0.</div>
<h4>Key model</h4><p>The area model next to the column method on squared paper. Each row of the column method is a row of the area model.</p>
<h4>Avoid</h4><p>“Add a zero” as a trick with no meaning. Say “The 2 is 2 tens, so I write a placeholder 0.”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, money, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Multiply by a multiple of 10: 7 × 30 = 210.</li><li>2-digit × 1-digit with an exchange: 47 × 3 = 141.</li><li>Add the partial products: 84 + 560 = 644.</li></ul>
<div class="dnm"><b>Gate:</b> if 47 × 3 is not secure, do the column method for 2-digit × 1-digit first, on squared paper.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>partial product</b> = the answer for one part</li><li><b>placeholder</b> = the 0 in the ones column for the tens row</li><li><b>exchange</b> = 10 ones make 1 ten</li></ul>
<h4>Teacher words</h4><ul><li>“What is the value of the 3 in 31?”</li><li>“Which row of the area model is this?”</li><li>“Estimate first. Is the answer sensible?”</li></ul>
<h4>Routine</h4><p>Estimate, ones row, placeholder 0, tens row, add, check against the estimate.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>32 × 21: area model, then the column method (no exchange).</li><li>Saad's 28 × 41: the missing placeholder.</li></ol>
<h4>Watch for</h4><ul><li><b>No placeholder:</b> “The 4 is 4 tens. 28 × 40, not 28 × 4.”</li><li><b>Exchanged digit forgotten:</b> “Write the small 1, then add it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A does the ones row, partner B the tens row. Both add and say the stem.</p>
<h4>Watch for</h4><ul><li><b>Lines up digits wrongly:</b> “One digit in each square.”</li><li><b>Missing digits:</b> “Work out each partial product first.”</li></ul>
<h4>Route</h4><ol><li>35 × 23: estimate 40 × 20 = 800 first, then exchanges in the ones row.</li><li>Missing digits: work out each partial product.</li></ol>
<h4>If stuck</h4><p>Draw the area model and match each box to a row.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Squared paper and multiplication charts on the tables (read the chart down the columns).</p>
<h4>Skip if overloaded</h4><p>Protect: the column method with the placeholder. Leave the ★★★ word problem and 356 × 47 until two column problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>23 × 14 = 322 (rows 92 and 230). Shows: two partial products with the placeholder.</li><li>Explain why Khadija's 47 × 63 = 423 is wrong: estimate 50 × 60 = 3,000. Khadija multiplied by 6, not 60. Correct: 2,961. Shows: estimates and explains the placeholder.</li></ul>
<h4>Show call</h4><p>True or false: 43 × 76 = 76 × 43. “Which way is easier to work out? Why?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I multiply ___ by ___ ones. Then I multiply ___ by ___ tens.” “I add ___ and ___.”</p><h4>Support</h4><p>Squared paper grids (write exchanged digits small in the dashed strip under each row), area model, multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins, a clock and fraction strips ready.")
L["learn_guide"] = _gd(point="Two partial products: ones row, then tens row with a placeholder 0, then add.",
                       ell="Pre-teach 3 words: partial product, placeholder, exchange. Point to each row as you say it.",
                       student="“First I multiply 23 by 1 one. Then I multiply 23 by 3 tens. I add 23 and 690.” Rehearse: choral, partner, alone.",
                       tier2="Area model beside every column problem. Color the ones row and the tens row.")
for p, g in zip(L["prereq"], [
    _gd(point="Multiply by a multiple of 10.", say="“7 × 3 = 21, so 7 × 3 tens = 21 tens.”",
        ell="Frame: “7 times 30 is ___.”", tier2="Place value chart: 21 tens.",
        watch="Writing 21. Response: “30 is 3 tens. 21 tens is 210.”"),
    _gd(point="2-digit × 1-digit with an exchange.", say="“7 × 3 = 21. Write 1, exchange 2 tens.”",
        ell="Frame: “47 times 3 is ___.”", tier2="Squared paper, one digit per square.",
        watch="Writing 121. Response: “Add the 2 tens you exchanged.”",
        stuck="Gate: if this is not secure, practice 2-digit × 1-digit on squared paper first."),
    _gd(point="Add the partial products.", say="“Line up ones with ones.”",
        ell="Frame: “84 plus 560 is ___.”", tier2="Squared paper.",
        watch="Lining up 84 under 56. Response: “Ones under ones.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Area model rows = column method rows.", say="“What is the value of the 2 in 21?”",
        student="“First I multiply 32 by 1 one. Then I multiply 32 by 2 tens.”",
        ell="Point to each area box as you say its product.", tier2="Color the ones row blue and the tens row orange.",
        steps="1. 32 × 1 = 32. 2. Placeholder 0. 3. 32 × 2 tens = 640. 4. 32 + 640 = 672.",
        watch="Writing 64 in the tens row. Response: “2 tens: placeholder 0 first, so 640.”"),
    _gd(point="Exchange in the ones row.", say="“3 × 6 = 18. Write 8, exchange 1 ten.”",
        student="“43 times 26 is 1,118.”",
        ell="Gesture moving the exchanged 1 to the next column.", tier2="Write the exchanged digit small, then cross it out once used.",
        steps="1. Estimate 40 × 30 = 1,200. 2. 43 × 6 = 258. 3. 43 × 20 = 860. 4. Add: 1,118.",
        watch="Writing 248 (forgot the exchange). Response: “4 × 6 = 24, plus the 1 ten I exchanged.”"),
    _gd(point="Spot the missing placeholder.", say="“Estimate first. Can it be 140?”",
        student="“Saad is wrong. Saad multiplied by 4, not 4 tens.”",
        ell="Frame: “The mistake is ___.”", tier2="Estimate with rounded numbers: 30 × 40.",
        steps="1. Estimate 1,200. 2. Find the wrong row: 112. 3. 28 × 40 = 1,120. 4. 28 + 1,120 = 1,148.",
        watch="Agreeing with Saad. Response: “Is 140 close to 1,200?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Ones row, then tens row.", say="“Partner A: ones. Partner B: tens.”", student="“21 times 14 is 294.”",
        ell="Partner A says the first stem part, B the second.", tier2="Area model for 21 × 14.",
        watch="Writing 21 in the tens row. Response: “1 ten: placeholder 0, then 21. So 210.”"),
    _gd(point="Exchange across zero.", say="“5 × 3 = 15. Write 5, exchange 1.”", student="“35 times 23 is 805.”",
        ell="Frame: “I write ___ and exchange ___.”", tier2="Write the small exchanged digit.",
        watch="Writing 95 for 35 × 3. Response: “3 × 3 = 9, plus 1 is 10 tens.”"),
    _gd(point="Missing digits: work out each partial product.", say="“What is 52 × 6?”", student="“The missing digits are 1, 2 and 3.”",
        ell="Frame: “52 times 6 is ___.”", tier2="Cover the total. Do one row at a time.",
        watch="Guessing digits. Response: “Work out the whole row, then compare.”"),
    _gd(point="Estimate, then calculate.", say="“Round both numbers to the nearest 10.”", student="“40 times 50 is 2,000, so 1,976 is sensible.”",
        ell="Frame: “My estimate is ___.”", tier2="Round on a number line.",
        watch="Writing 190 for 38 × 50. Response: “5 tens: placeholder 0.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Ones fact, then tens fact.",
        steps="1. 8 × 7. 2. 8 × 70 is 10 times bigger. 3. 23 × 3. 4. 23 × 30 is 10 times bigger.",
        tell="“Use the first fact to find the next one.”", ell="Frame: “8 times 70 is ___.”",
        tier2="Multiplication chart: read down the column.", watch="Writing 5,600. Response: “70 is only 10 times 7.”"),
    _gd(point="Four parts of the area model.",
        steps="1. 30 × 10. 2. 1 × 10. 3. 30 × 2. 4. 1 × 2. 5. Add the four parts.",
        tell="“Fill every box, then add.”", ell="Frame: “30 times 10 is ___.”",
        tier2="Do the tens row first, then the ones row.", watch="Writing 30 × 10 = 30. Response: “3 tens × 10 is 30 tens.”"),
    _gd(point="Column method, no exchange.",
        steps="1. 24 × 2 = 48. 2. Placeholder 0. 3. 24 × 1 ten = 240. 4. Add.",
        tell="“Ones row, zero, tens row, add.”", ell="Frame: “First I multiply 24 by 2 ones.”",
        tier2="Area model beside it.", watch="Writing 24 in the tens row. Response: “Placeholder first.”"),
    _gd(point="★★ Exchange in the tens row.",
        steps="1. 45 × 2 = 90. 2. Placeholder 0. 3. 45 × 3 tens = 1,350. 4. Add: 1,440.",
        tell="“Write the exchanged digit small.”", ell="Frame: “45 times 30 is ___.”",
        tier2="Estimate first: 50 × 30.", watch="Writing 135 in the tens row. Response: “3 tens: placeholder 0.”"),
    _gd(point="★★ Exchanges in both rows.",
        steps="1. Estimate 70 × 20 = 1,400. 2. 67 × 4 = 268. 3. 67 × 20 = 1,340. 4. Add: 1,608.",
        tell="“Check your answer against the estimate.”", ell="Frame: “67 times 4 is ___.”",
        tier2="Multiplication chart for 7 × 4 and 6 × 4.", watch="Forgetting the exchanged 2. Response: “6 × 4 = 24, plus 2.”"),
    _gd(point="★★ Find the missing exchange.", student="“Majid forgot to exchange. 36 × 4 is 144.”",
        steps="1. Check each row. 2. 36 × 4 = 144, not 124. 3. 144 + 720 = 864.",
        tell="“Check each partial product.”", ell="Frame: “The mistake is ___.”",
        tier2="Area model: 30 × 4 = 120 and 6 × 4 = 24.", watch="Saying the tens row is wrong. Response: “Check 36 × 2 tens: 720 is right.”"),
    _gd(point="★★★ Equal groups word problem.", student="“52 times 28 is 1,456.”",
        steps="1. 28 buses of 52. 2. 52 × 8 = 416. 3. 52 × 20 = 1,040. 4. Add: 1,456.",
        tell="“What is in each group? How many groups?”", ell="Key words: each, how many. Frame: “There are ___ students.”",
        tier2="Bar model: 28 bars of 52.", watch="Adding 52 + 28. Response: “28 groups of 52: multiply.”",
        reveals="Chooses multiplication for equal groups."),
    _gd(point="★★★ Rows of tiles (array).", student="“64 times 38 is 2,432.”",
        steps="1. 38 rows of 64. 2. 64 × 8 = 512. 3. 64 × 30 = 1,920. 4. Add: 2,432.",
        tell="“Rows times tiles in each row.”", ell="Gesture rows across a table. Frame: “There are ___ tiles.”",
        tier2="Estimate first: 60 × 40 = 2,400.", watch="Writing 192 for 64 × 30. Response: “3 tens: placeholder 0.”",
        reveals="Uses the method in an array context."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Two partial products with the placeholder.", ell="Read the prompt aloud. Frame: “First I multiply 23 by 4.”",
        tier2="Allow an area model.", watch="Writing 115 (no placeholder). Response: “The 1 is 1 ten: placeholder 0, so 230.”",
        reveals="Column method: 92 + 230 = 322."),
    _gd(point="Estimate and name the error.", ell="Frame: “Khadija is wrong because ___.”",
        tier2="Allow a multiplication chart.", watch="Agreeing with 423. Response: “Estimate: 50 × 60. Is 423 close?”",
        reveals="Uses an estimate and the placeholder: 2,961."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb21, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money,
# fitted landscape boxes, multi-step working grid, CCSS test formats (column method 3-digit × 2-digit, explain why).
from lessons import coins_svg
from defs._yb21 import intros, fit_boxes, warm_guide, FR
L["warm4"] = [
    dict(q='<p class="big">7 × 9 =</p>', a="63", slide="7 × 9 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Find how long it is from 3:40 to 4:15.<div class="vis">{timeline("3:40", "4:15")}</div>{FR(BOX + " minutes")}', a="35 minutes", slide="How long is it from 3:40 to 4:15?", strand="Time", when="last week"),
    dict(q=f'Round 6,749 to the nearest 10.{FR(BOX)}', a="6,750", slide="Round 6,749 to the nearest 10.",
         strand="Place value", when="last month"),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 50, 50, 10], grade="Grade 4")}</div>{FR("QR " + BOX)}', a="QR 1.60",
         slide="Find the total: 0.50, 0.50, 0.50 and 0.10.", strand="Money", when="last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
L["student_intro"] = "In this lesson we will multiply a 2-digit number by a 2-digit number. We use the column method."
warm_guide(L, ["multiply facts", "time", "rounding", "money"],
           extra_tier2="Read each box aloud. Allow a multiplication chart, a clock and play coins (QR 0.50, 0.10).")
L["youdo"][1]["work"] = FR(f'{BOX} + {BOX} + {BOX} + {BOX}') + FR(f'= {BOX}')
L["youdo"][6] = dict(L["youdo"][6], svg=None, work="", multistep=True)
# You Do 8: 3-digit × 2-digit in columns (CCSS NBT test format, used again in Grade 5)
L["youdo"][7] = dict(stars=3, calc=True, prompt="Use the column method.", q='<p class="big">356 × 47 =</p>', work="",
                     a="356 × 7 = 2,492. 356 × 40 = 14,240. 2,492 + 14,240 = 16,732")
L["youdo"][7]["guide"] = _gd(point="★★★ The same method with a 3-digit number: ones row, then a placeholder 0 and the tens row, then add.",
    steps="1. 356 × 7 = 2,492. 2. Write 0 in the ones. 356 × 4 tens = 14,240. 3. Add: 2,492 + 14,240 = 16,732.",
    tell="“Estimate first: 400 × 50 = 20,000. Your answer should be near.”", ell="Frame: “First I multiply 356 by 7. Then by 4 tens.”",
    tier2="Line the digits up on the squares, one digit in each square.",
    watch="No placeholder 0 (answer 3,916). Response: “4 means 4 tens: write the 0 first.”", reveals="Extends the column method (Grade 5 assessment item).")
# Exit 2: explain why (test format)
L["exit"][1] = dict(wide=True, prompt="Khadija says 47 × 63 = 423. Estimate. Explain why Khadija is wrong.",
                    work=FR(f'50 × 60 = {BOX}') + lines(2), a="50 × 60 = 3,000, so 423 is far too small. Khadija did not write the placeholder 0 for the 6 tens. 47 × 63 = 2,961")
L["exit"][1]["guide"] = _gd(point="Estimate to check: 50 × 60 = 3,000, so 423 cannot be right.",
    reveals="Uses an estimate to explain an error (Khadija multiplied by 6, not 6 tens).",
    ell="Read the question aloud once. Frame: “Khadija is wrong because ___.”",
    tier2="Accept the estimate and one sentence. No other help: this is the check.",
    watch="Agreeing with Khadija. Note it: re-teach estimating before multiplying.")
intros(L,
    learn="In this part we learn 3 words: partial product, placeholder and exchange.",
    prereq=["In this problem we multiply by a multiple of 10.", "In this problem we multiply by a 1-digit number.",
            "In this problem we add two partial products."],
    ido=["In this problem we multiply 32 by 21.", "In this problem we multiply 43 by 26.", "In this problem we check what Saad says."],
    wedo=["In this problem we multiply 21 by 14.", "In this problem we multiply 35 by 23.",
          "In this problem we find the missing digits.", "In this problem we estimate, then multiply."],
    youdo=["In this problem we use facts we know.", "In this problem we use the area model.",
           "In this problem we multiply 24 by 12.", "In this problem we multiply 45 by 32.",
           "In this problem we multiply 67 by 24.", "In this problem we find Majid's mistake.",
           "In this problem we find how many students can go.", "In this problem we multiply a 3-digit number by 47."],
    exit=["In this problem we multiply 23 by 14.", "In this problem we explain why Khadija is wrong."])
fit_boxes(L)
L["youdo"][0]["work"] = "".join(FR(f'{t} = {BOX}') for t in ("8 × 7", "8 × 70", "23 × 3", "23 × 30"))
L["youdo"][0]["calc"] = False         # facts to use, not 4 grid calculations
# page cap 5: the estimate problem joins We Do 2 (35 × 23) and We Do 4 goes
L["wedo"][1]["prompt"] = "Estimate first: 40 × 20. Then work out 35 × 23."
L["wedo"][1]["a"] = "Estimate 40 × 20 = 800. " + L["wedo"][1]["a"]
del L["wedo"][3]
del L["wedo"][0]          # 21 × 14 (no exchange) repeats I Do 1; the page cap is 5
del L["ido"][1]           # 43 × 26: the same routine is modelled in We Do 1 (35 × 23, an exchange); page cap 5


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


CX = lambda a, b: {"k": "column", "op": "x", "a": str(a), "b": str(b)}
AR = lambda r, c, sp=None: {"k": "array", "rows": r, "cols": c, "showTotal": True, **({"split": sp} if sp else {})}


def _mul(a, b):
    """support card for a × b (2-digit b): base 10 area model in 4 parts, then the 2 rows of the column method."""
    at, ao, bt, bo = a // 10 * 10, a % 10, b // 10 * 10, b % 10
    ones, tens = a * bo, a * bt
    parts = [f"{at} × {bt} = {at * bt:,}", f"{ao} × {bt} = {ao * bt}", f"{at} × {bo} = {at * bo}", f"{ao} × {bo} = {ao * bo}"]
    return _sup([f"On squared paper, outline a {a} by {b} rectangle (or lay base 10 rods and cubes in an area model).",
                 f"Split it: {a} = {at} + {ao} across, {b} = {bt} + {bo} down. 4 parts: " + "; ".join(parts) + ".",
                 f"Bottom row ({bo} ones) is {ones:,}. Top rows ({bt}) are {tens:,}. Add: {a * b:,}."],
                [f"Column method: {a} × {bo} = {ones:,} (ones row).", f"Write the placeholder 0, then {a} × {bt // 10} tens = {tens:,}.", f"Add the 2 partial products: {ones:,} + {tens:,} = {a * b:,}."],
                f"“The {bt // 10} in {b} is {bt // 10} tens, so that row is {a} × {bt}. The 0 holds the ones place.”", [CX(a, b), {"k": "grid", "cols": 14, "rows": 8}])


_add_support(L, {
    "prereq": [
        _sup(["Make 7 groups of 3 tens rods: 21 tens.", "21 tens = 210."], ["Draw 7 jumps of 30 on a number line: 210."], "“7 × 3 = 21, so 7 × 3 tens = 21 tens.”",
             [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "210"}, {"k": "numberline", "from": 0, "to": 210, "step": 30, "labels": "all"}]),
        _sup(["Make 3 groups of 47 with base 10: 12 tens and 21 ones.", "Swap 20 ones for 2 tens: 14 tens and 1 one.", "Swap 10 tens for 1 hundred: 141."],
             ["Area model: 40 × 3 = 120 and 7 × 3 = 21. 120 + 21 = 141."], "“10 ones make 1 ten. We exchange.”", [CX(47, 3), {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "47"}]),
        _sup(["Build 84 and 560 with base 10.", "Join them: 6 hundreds, 4 tens, 4 ones: 644."], ["Column: ones under ones. 84 + 560 = 644."], "“Line up ones with ones.”",
             [{"k": "column", "op": "+", "a": "560", "b": "84"}]),
    ],
    "ido": [_mul(32, 21),
            _sup(["Round: 28 is about 30, 41 is about 40. Make 30 × 40 = 1,200 with base 10 flats (12 hundreds).", "Saad's 140 is far smaller.", "28 × 1 = 28. 28 × 40 = 1,120. 28 + 1,120 = 1,148."],
                 ["Column method: the second row must be 28 × 40 = 1,120, with the placeholder 0."], "“The 4 is 4 tens. Saad multiplied by 4, not 40.”", [CX(28, 41), {"k": "grid", "cols": 14, "rows": 8}])],
    "wedo": [_mul(35, 23), _mul(52, 16)],
    "youdo": [
        _sup(["Make 8 groups of 7 cubes: 56.", "Make 8 groups of 7 tens rods: 56 tens = 560.", "Same for 23 × 3 = 69 and 23 × 3 tens = 690."],
             ["Place value chart: 56 ones, then 56 tens. The digits move one place left."], "“10 times bigger: each digit moves to the next place.”",
             [{"k": "multchart", "hit": [8, 7]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "560"}]),
        _mul(31, 12), _mul(24, 12), _mul(45, 32), _mul(67, 24),
        _sup(["Build 36 × 4 with base 10: 12 tens and 24 ones.", "Swap 20 ones for 2 tens: 14 tens, 4 ones = 144, not 124.", "144 + 720 = 864."],
             ["Area model: 30 × 4 = 120 and 6 × 4 = 24: 144.", "Ring the 124 in Majid's working: the exchanged 2 is missing."], "“Check each partial product.”", [CX(36, 24), AR(4, 36)]),
        _mul(52, 28),
        _sup(["Estimate: 400 × 50 = 20,000.", "Ones row: 356 × 7 = 2,492.", "Tens row: placeholder 0, 356 × 4 tens = 14,240. Add: 16,732."],
             ["Area model: 300, 50 and 6 across; 40 and 7 down. 6 parts, then add."], "“Same method, one more digit: ones row, placeholder 0, tens row, add.”",
             [CX(356, 47), {"k": "grid", "cols": 16, "rows": 8}]),
    ],
    "exit": [_mul(23, 14),
             _sup(["Estimate with base 10 flats: 50 × 60 = 3,000 (30 flats).", "Khadija's 423 is about 4 flats: far too small."],
                  ["Column: 47 × 3 = 141. Placeholder 0, 47 × 6 tens = 2,820. 141 + 2,820 = 2,961."], "“The 6 is 6 tens. Khadija did not write the placeholder 0.”", [CX(47, 63)])],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 9.", steps=["Think 7 × 10 = 70.", "Take away 1 seven: 63.", "Write 63."],
        point="9 sevens is 1 seven less than 10 sevens: 70 − 7 = 63.", ell="Frame: “7 × 9 = 63.”", tier2="Count in 9s on a multiplication chart.",
        watch="Writing 56 or 72. Response: “Count 7 groups of 9.”", tools=[{"k": "multchart", "hit": [7, 9]}],
        support=_sup(["Make 7 rows of 9 counters.", "7 rows of 10 would be 70. Take 1 from each row: 63."], ["Draw a 7 by 9 array split after 5 columns: 35 + 28."],
                     "“1 seven less than 10 sevens.”", [AR(7, 9, 5)])),
    _gd(intro="In this box we find the time from 3:40 to 4:15.", steps=["3:40 to 4:00: 20 minutes.", "4:00 to 4:15: 15 minutes.", "20 + 15 = 35 minutes."],
        point="Jump to the next hour first, then on: 20 + 15 = 35.", ell="Frame: “From 3:40 to 4:15 is 35 minutes.”", tier2="Move the minute hand on a clock in 5s.",
        watch="Writing 75 (415 − 340). Response: “60 minutes in an hour. Jump to 4:00 first.”", tools=[{"k": "clock", "time": "3:40", "to": "4:15"}],
        support=_sup(["Set a clock to 3:40.", "Move to 4:00: 4 jumps of 5 = 20.", "Move to 4:15: 3 jumps = 15. 35 minutes."], ["Time line: 3:40, jump 20 to 4:00, jump 15 to 4:15."],
                     "“Jump to the next hour first.”", [{"k": "clock", "time": "3:40", "to": "4:15"}, {"k": "numberline", "from": 0, "to": 35, "open": True, "jumps": [[0, 20, "20 min"], [20, 35, "15 min"]]}])),
    _gd(intro="In this box we round 6,749 to the nearest 10.", steps=["6,749 is between 6,740 and 6,750.", "The ones digit is 9: past the middle.", "Write 6,750."],
        point="6,749 is closer to 6,750 than to 6,740.", ell="Frame: “6,749 is closer to 6,750.”", tier2="Mark it on a 6,740 to 6,750 number line.",
        watch="Writing 6,700 or 6,740. Response: “Nearest 10: look at the tens.”", tools=[{"k": "numberline", "from": 6740, "to": 6750, "step": 1, "labels": "all", "marks": [6749]}],
        support=_sup(["Build 6,749 with counters.", "1 more one makes 6,750. 9 back makes 6,740.", "1 is less: 6,750."], ["Number line 6,740 to 6,750. Mark 6,749 and the middle, 6,745."],
                     "“Closer to 6,750.”", [{"k": "numberline", "from": 6740, "to": 6750, "step": 1, "labels": "all", "marks": [6745, 6749]}])),
    _gd(intro="In this box we find the total of 4 coins.", steps=["3 coins of QR 0.50: QR 1.50.", "Add QR 0.10.", "Write QR 1.60."],
        point="2 coins of QR 0.50 make QR 1. Then 0.50 and 0.10 more: QR 1.60.", ell="Frame: “The total is QR 1.60.”", tier2="Count the play coins: 50, 100, 150, 160 dirhams.",
        watch="Writing QR 160 or QR 1.16. Response: “100 dirhams make 1 riyal.”", tools=[{"k": "coins", "coins": [50, 50, 50, 10], "total": False}],
        support=_sup(["Put out 3 coins of QR 0.50 and 1 coin of QR 0.10.", "Make QR 1 from 2 of the QR 0.50 coins.", "Count on: QR 1, 1.50, 1.60."],
                     ["Number line 0 to 2 in QR 0.10: jump 0.50, 0.50, 0.50, 0.10."], "“100 dirhams make QR 1.”",
                     [{"k": "coins", "coins": [50, 50, 50, 10]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True, "split": 5}, {"k": "column", "op": "x", "a": "7", "b": "9"}],
        [{"k": "clock", "time": "3:40", "to": "4:15"}, {"k": "timeline", "start": "3:40", "end": "4:15", "ticks": 5}, {"k": "numberline", "from": 0, "to": 35, "open": True, "jumps": [[0, 20, "20 min"], [20, 35, "15 min"]]}],
        [{"k": "numberline", "from": 6740, "to": 6750, "step": 1, "labels": "all", "marks": [6749]}, {"k": "pvchart", "digits": 6749}],
        [{"k": "coins", "coins": [50, 50, 50, 10], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 50, 50, 10], "unit": "dh", "answer": 160}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "210"}, {"k": "areamodel", "a": 7, "b": 30, "split": "place"}, {"k": "arrowcards", "n": 210, "split": True}],
        [{"k": "column", "op": "x", "a": "47", "b": "3"}, {"k": "areamodel", "a": 47, "b": 3, "split": "place"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "47"}],
        [{"k": "column", "op": "+", "a": "560", "b": "84"}, {"k": "pvchart", "digits": "560"}, {"k": "base10", "a": 560, "b": 84, "op": "+"}],
    ],
    "ido": [
        [{"k": "column", "op": "x", "a": "32", "b": "21"}, {"k": "areamodel", "a": 32, "b": 21, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "28", "b": "41"}, {"k": "areamodel", "a": 28, "b": 41, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
    ],
    "wedo": [
        [{"k": "column", "op": "x", "a": "35", "b": "23"}, {"k": "areamodel", "a": 35, "b": 23, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "52", "b": "16"}, {"k": "areamodel", "a": 52, "b": 16, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
    ],
    "youdo": [
        [{"k": "multchart", "hit": [8, 7]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "560"}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}],
        [{"k": "column", "op": "x", "a": "31", "b": "12"}, {"k": "areamodel", "a": 31, "b": 12, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "24", "b": "12"}, {"k": "areamodel", "a": 24, "b": 12, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "45", "b": "32"}, {"k": "areamodel", "a": 45, "b": 32, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "67", "b": "24"}, {"k": "areamodel", "a": 67, "b": 24, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "36", "b": "24"}, {"k": "areamodel", "a": 36, "b": 24, "split": "place"}, {"k": "grid", "cols": 36, "rows": 4}],
        [{"k": "column", "op": "x", "a": "52", "b": "28"}, {"k": "areamodel", "a": 52, "b": 28, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "356", "b": "47"}, {"k": "areamodel", "a": 356, "b": 47, "split": "place"}, {"k": "grid", "cols": 16, "rows": 8}],
    ],
    "exit": [
        [{"k": "column", "op": "x", "a": "23", "b": "14"}, {"k": "areamodel", "a": 23, "b": 14, "split": "place"}, {"k": "grid", "cols": 14, "rows": 8}],
        [{"k": "column", "op": "x", "a": "47", "b": "63"}, {"k": "areamodel", "a": 47, "b": 63, "split": "place"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 9, "showTotal": True, "split": 5}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True, "split": 5}),
        ({"k": "clock", "time": "3:40", "to": "4:15"}, [{"k": "timeline", "start": "3:40", "end": "4:15", "ticks": 5}, {"k": "clock", "time": "3:40", "to": "4:15"}]),
        ({"k": "pvchart", "digits": 6749}, {"k": "numberline", "from": 6740, "to": 6750, "step": 1, "labels": "all", "marks": [6745, 6749]}),
        ({"k": "coins", "coins": [50, 50, 50, 10]}, {"k": "coins", "coins": [50, 50, 50, 10], "total": False}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "210"}, {"k": "numberline", "from": 0, "to": 210, "step": 30, "labels": "all"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "47"}, [{"k": "areamodel", "a": 47, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 47, "showTotal": True}]),
        ([{"k": "base10", "a": 560, "b": 84, "op": "+"}, {"k": "pvchart", "digits": "560"}], {"k": "column", "op": "+", "a": "560", "b": "84"}),
    ],
    "ido": [
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "32", "b": "21"}),
        ({"k": "column", "op": "x", "a": "28", "b": "41"}, {"k": "column", "op": "x", "a": "28", "b": "41"}),
    ],
    "wedo": [
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "35", "b": "23"}),
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "52", "b": "16"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "560"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "560"}),
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "31", "b": "12"}),
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "24", "b": "12"}),
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "45", "b": "32"}),
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "67", "b": "24"}),
        ({"k": "column", "op": "x", "a": "36", "b": "24"}, [{"k": "areamodel", "a": 36, "b": 24, "split": "place"}, {"k": "array", "rows": 4, "cols": 36, "showTotal": True}]),
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "52", "b": "28"}),
        ({"k": "array", "rows": 8, "cols": 16, "showTotal": True}, [{"k": "areamodel", "a": 356, "b": 47, "split": "place"}, {"k": "array", "rows": 8, "cols": 16, "showTotal": True}]),
    ],
    "exit": [
        ({"k": "grid", "cols": 14, "rows": 8}, {"k": "column", "op": "x", "a": "23", "b": "14"}),
        ({"k": "column", "op": "x", "a": "47", "b": "63"}, {"k": "column", "op": "x", "a": "47", "b": "63"}),
    ],
})
# ---- end best tools ----
