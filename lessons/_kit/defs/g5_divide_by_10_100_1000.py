"""G5 · Divide by 10, 100 and 1,000 (whole numbers and decimals).
Sources: WRM Y6 Spring Block 3 (Decimals) Step 6 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: a Gattegno chart (÷ 10 goes down a row) and place value charts
where each digit moves 1, 2 or 3 places to the right with an arrow. The decimal point stays on its line;
placeholder zeros are orange, and zeros that only held a place are gray."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import chain
from defs._w07_g5 import pv_shift, gattegno
import svg

L = dict(
    id="G5_Divide_by_10_100_and_1000", warm_h=30, check_h=44,
    tools=["pvchart", "counters", "grid"],
    grade="Grade 5",
    title="Divide by 10, 100 and 1,000",
    ican="I can divide by 10, 100 or 1,000: the digits move 1, 2 or 3 places to the right.",
    ccss="5.NBT.A.2, 5.NBT.B.7",
    wrm="WRM Year 6 · Spring Block 3 · Step 6",
    warm_domains=["Fractions", "Measurement", "Time", "Geometry"],
    warm=[
        dict(low=dict(q=f'Simplify.<p class="big">6/8 = {BOX}</p>', a="¾", slide="Simplify: 6/8 = ___"),
             high=dict(q=f'Simplify.<p class="big">12/18 = {BOX}</p>', a="⅔", slide="Simplify: 12/18 = ___")),
        dict(low=dict(q=f'1 gallon = 4 quarts.<p class="big">2 gallons = {BOX} quarts</p>', a="8", slide="1 gallon = 4 quarts. 2 gallons = ___ quarts"),
             high=dict(q=f'1 quart = 2 pints.<p class="frame">3 quarts 1 pint = {SBOX} pints</p>', a="7", slide="1 quart = 2 pints. 3 quarts 1 pint = ___ pints")),
        dict(low=dict(q=f'<p class="big">2 days = {BOX} hours</p>', a="48", slide="2 days = ___ hours"),
             high=dict(q=f'<p class="frame">200 minutes = {SBOX} hours {SBOX} minutes</p>', a="3 hours 20 minutes", slide="200 minutes = ___ hours ___ minutes")),
        dict(low=dict(q=f'A triangle has one right angle. What kind of triangle is it?{choices(["right", "acute", "obtuse"])}', a="right", slide="A triangle has one right angle. Is it a right, acute or obtuse triangle?"),
             high=dict(q=f'A triangle has sides of 5 cm, 7 cm and 9 cm. What kind of triangle is it?{choices(["equilateral", "isosceles", "scalene"])}', a="scalene (no equal sides)", slide="A triangle has sides of 5 cm, 7 cm and 9 cm. Is it equilateral, isosceles or scalene?")),
    ],
    prereq=[
        dict(q=f'<p class="big">3.2 × 100 = {BOX}</p>', a="320", slide="3.2 × 100 = ___"),
        dict(q=f'What is the <b>6</b> worth in 5.06?{choices(["6", "0.6", "0.06"])}', a="0.06 (6 hundredths)", slide="What is the 6 worth in 5.06? 6, 0.6 or 0.06?"),
        dict(q=f'<p class="big">4,200 ÷ 100 = {BOX}</p>', a="42", slide="4,200 ÷ 100 = ___"),
    ],
    intro=dict(
        vocab=[("one-tenth the size", "÷ 10: 10 times smaller"), ("place", "a column on the chart"),
               ("placeholder zero", "a 0 that holds an empty column")],
        svg=pv_shift("45", -1, op="÷ 10"),
        rule="÷ 10: the digits move 1 place to the right. ÷ 100: 2 places. ÷ 1,000: 3 places. The digits stay the same. The decimal point stays still.",
        stem="When I divide by ___, the digits move ___ places to the right.",
    ),
    ido=[
        dict(prompt="Use the Gattegno chart. What is 3 ÷ 10? What is 80 ÷ 100?",
             svg=gattegno(ring=["3", "0.3", "80", "0.8"], arrows=[("3", "0.3", "÷ 10"), ("80", "0.8", "÷ 100")], cw=62, rh=50, fs=27),
             work=S("3 ÷ 10 = □", "80 ÷ 100 = □"), a="0.3 and 0.8",
             notes="DO: Point to 3. SAY: “÷ 10 goes down 1 row: 0.3.” “0.3 is one-tenth the size of 3.” Then 80: “÷ 100 is ÷ 10, then ÷ 10 again: down 2 rows. 0.8.” ASK: “Bigger or smaller?” Smaller."),
        dict(prompt="Work out 210 ÷ 10. Watch the digits move.",
             svg=pv_shift("210", -1, op="÷ 10", show=False),
             work=S("210 ÷ 10 = □"), a="21",
             notes="DO: Write 2, 1, 0. SAY: “The 0 only holds the ones place. ÷ 10: the 2 and the 1 move 1 place to the right.” Trace the arrows. “2 hundreds become 2 tens. 1 ten becomes 1 one.” 21. “The point does not move. The digits do.”"),
        dict(prompt="Work out 210 ÷ 1,000. Which columns are empty?",
             svg=pv_shift("210", -3, op="÷ 1,000", show=False),
             work=S("210 ÷ 1,000 = □"), a="0.21",
             notes="THINK ALOUD: “÷ 1,000: 3 places to the right. The 2 goes to the tenths. The 1 goes to the hundredths.” ASK: “What is in the ones?” Nothing. “Write 0 to hold the ones: 0.21.” Point to the dot: “It never moved.”"),
    ],
    wedo=[
        dict(prompt="Draw the arrows. Work out 43.4 ÷ 100.",
             svg=pv_shift("43.4", -2, op="÷ 100", show=False, arrows=False),
             work=S("43.4 ÷ 100 = □"), a="0.434",
             notes="Partners draw an arrow from each digit, 2 places right. “4 tens → 4 tenths. 3 ones → 3 hundredths. 4 tenths → 4 thousandths.” ASK: “The ones column is empty. What do we write?” 0. 0.434."),
        dict(prompt="Complete. What do you notice?",
             work=S("123 ÷ 1 = □", "123 ÷ 10 = □", "123 ÷ 100 = □", "123 ÷ 1,000 = □"), a="123, 12.3, 1.23, 0.123",
             notes="ASK: “What stays the same?” The digits 1, 2, 3. “What changes?” They move 1 more place right each time. Stem: “When I divide by 100, the digits move 2 places to the right.”"),
        dict(prompt="Work out 40.8 ÷ 20. Divide by 2, then by 10.",
             svg=chain(["40.8", None, None], ["÷ 2", "÷ 10"]),
             work=S("40.8 ÷ 20 = □"), a="20.4, then 2.04",
             notes="SAY: “20 is 2 × 10. To divide by 20, divide by 2, then by 10.” 40.8 ÷ 2 = 20.4. “÷ 10: 1 place right: 2.04.” CHECK: “2.04 × 20: × 2 = 4.08, × 10 = 40.8.” ✓"),
        dict(prompt="Write &lt;, &gt; or =.",
             work=f'<p class="frame">5.7 ÷ 10 {SBOX} 57 ÷ 100</p>', a="= (both are 0.57)",
             notes="ASK: “Work out each side.” 5.7 ÷ 10 = 0.57. 57 ÷ 100 = 0.57. “Equal. 57 is 10 times 5.7, and we divide it by 10 more.” Partners explain."),
    ],
    youdo=[
        dict(stars=1, prompt="Follow the arrows. 64 ÷ 10 = ?",
             svg=pv_shift("64", -1, op="÷ 10", show=False),
             work=S("64 ÷ 10 = □"), a="6.4"),
        dict(stars=1, prompt="Complete the sentences.",
             work=('<p class="frame">÷ 10: the digits move ' + BOX + ' place to the right.</p>'
                   '<p class="frame">÷ 100: the digits move ' + BOX + ' places to the right.</p>'
                   '<p class="frame">÷ 1,000: the digits move ' + BOX + ' places to the right.</p>'), a="1, 2, 3"),
        dict(stars=1, prompt="Draw the arrows. 35 ÷ 100 = ?",
             svg=pv_shift("35", -2, op="÷ 100", show=False, arrows=False),
             work=S("35 ÷ 100 = □"), a="0.35"),
        dict(stars=2, prompt="Complete.",
             work=S("29 ÷ 10 = □", "614 ÷ 1,000 = □", "7.5 ÷ 100 = □"), a="2.9, 0.614, 0.075"),
        dict(stars=2, prompt="Find the missing numbers.",
             work=S("332 ÷ □ = 0.332", "□ ÷ 10 = 5.09", "20.7 ÷ 100 = □"), a="1,000. 50.9. 0.207."),
        dict(stars=2, prompt="Complete the chain. Then work out 586 ÷ 1,000.",
             svg=chain(["586", None, None, None], ["÷ 10", "÷ 10", "÷ 10"], fs=34, bh=90, gap=80, minw=96),
             work=S("586 ÷ 1,000 = □"), a="58.6, 5.86, 0.586. 586 ÷ 1,000 = 0.586 (÷ 10 ÷ 10 ÷ 10 = ÷ 1,000)."),
        dict(stars=3, prompt="Dhiyab says: “5,400 ÷ 100 = 54.00.” Is Dhiyab correct? Explain.",
             svg=svg.speech("Dhiyab", "5,400 ÷ 100 = 54.00", 230),
             work=yes_no() + lines(2), a="Yes. The 5 and the 4 move 2 places to the right: 54. 54.00 has the same value as 54."),
        dict(stars=3, prompt="Dhiyab says: “3,006 ÷ 100 = 3.6.” Is Dhiyab correct? Explain.",
             svg=svg.speech("Dhiyab", "3,006 ÷ 100 = 3.6", 230),
             work=yes_no() + f'<p class="frame">3,006 ÷ 100 = {SBOX}</p>' + lines(1),
             a="No. Every digit moves 2 places right, the 0s too: 3 thousands → 3 tens, 6 ones → 6 hundredths. 30.06."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 506 ÷ 100 and 2.4 ÷ 100.",
             work=S("506 ÷ 100 = □", "2.4 ÷ 100 = □"), a="5.06 and 0.024"),
        dict(wide=True, prompt="Joud says: “63 ÷ 100 = 63.00.” Is Joud correct? Explain.",
             work=yes_no() + lines(2), a="No. 63 ÷ 100 = 0.63. Both digits move 2 places to the right; 63.00 is still 63."),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 6 · Divide by 10, 100 and 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1TZc1pSvrilPft9OSiTvEionNFUcty75f/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Dividing by 10, 100 or 1,000 makes a number 10, 100 or 1,000 times smaller, so on a place value chart the digits move 1, 2 or 3 places to the right: “When I divide by ___, the digits move ___ places to the right.”</p>
<div class="dnm"><b>Do not miss:</b> every digit moves, the zeros inside the number too (3,006 ÷ 100 = 30.06). The decimal point stays still. Empty columns up to the ones get a placeholder 0 (0.21).</div>
<h4>Key model</h4><p>Gattegno chart (down a row) → place value chart with arrows (digits move right).</p>
<h4>Avoid</h4><p>“Take off a zero” and “move the decimal point”. They fail for 43.4, 5.09 and 3,006.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, measurement, time, geometry.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3.2 × 100 = 320 (yesterday's step).</li><li>The 6 in 5.06 is worth 0.06.</li><li>4,200 ÷ 100 = 42.</li></ul>
<div class="dnm"><b>Gate:</b> if × 10, × 100, × 1,000 (digits move left) is not secure, re-teach it first. Then show ÷ as the same move, to the right.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>one-tenth the size</b> = ÷ 10, 10 times smaller</li><li><b>place</b> = a column on the chart</li><li><b>placeholder zero</b> = a 0 that holds an empty column</li></ul>
<h4>Routine</h4><p>Write the digits → say ÷ 10, ÷ 100 or ÷ 1,000 → move each digit 1, 2 or 3 places right → fill empty columns up to the ones with 0 → read the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Gattegno: 3 ÷ 10 = 0.3, 80 ÷ 100 = 0.8.</li><li>210 ÷ 10 = 21: digits 1 place right.</li><li>210 ÷ 1,000 = 0.21: placeholder 0 in the ones.</li></ol>
<h4>Watch for</h4><ul><li><b>Digits moved left:</b> “Dividing makes it smaller. Smaller places are to the right.”</li><li><b>.21 with no ones digit:</b> “The ones column is empty. Hold it with 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws the arrows. Partner B says “When I divide by ___, the digits move ___ places to the right.” Swap.</p>
<h4>Watch for</h4><ul><li><b>43.4 ÷ 100 = 4.34:</b> “Count the places: 2, not 1.”</li><li><b>Dividing by 2 and multiplying by 10:</b> “÷ 20 means ÷ 2 AND ÷ 10.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “1 place or 2 places right?” Then counters on the chart.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: ÷ 10, ÷ 100, ÷ 1,000 on the chart with the stem. Leave the missing numbers, the chain and ★★★ until single divisions are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>506 ÷ 100 = 5.06 and 2.4 ÷ 100 = 0.024. Shows: a whole number and a decimal, 2 places right.</li><li>63 ÷ 100 is 0.63, not 63.00. Shows: explains the “take off a zero” error.</li></ul>
<h4>Show call</h4><p>Saad writes 702 ÷ 100 = 7.2. “Prove it on the chart.” (7.02: the 0 moves too.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“When I divide by ___, the digits move ___ places to the right.” “___ is one-tenth the size of ___.”</p><h4>Support</h4><p>Place value chart (thousands to thousandths), counters, Gattegno chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="× 100 with a decimal (Step 5).", say="“× 100: the digits move 2 places left.”",
        ell="Frame: “3.2 times 100 is ___.”", tier2="Place value chart with counters.",
        watch="Writing 3.200 or 32. “Move both digits 2 places left. Fill the ones with 0.”",
        stuck="Gate: if × 10 / × 100 is not secure, practice it on the chart before ÷."),
    _gd(point="Value of a hundredths digit.", say="“The 6 is in the hundredths column.”",
        ell="Point and name: ones, tenths, hundredths.", tier2="Put 5.06 on a place value chart.",
        watch="Choosing 0.6. “The 0 is in the tenths. The 6 is one more place right.”"),
    _gd(point="÷ 100 with a whole number.", say="“4,200 ÷ 100: 2 places right.”",
        ell="Frame: “4,200 divided by 100 is ___.”", tier2="Place value chart with counters.",
        watch="Writing 420. “÷ 100 is 2 places, not 1.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Dividing by 10, 100 or 1,000 moves every digit 1, 2 or 3 places right. The point stays.",
                       ell="Pre-teach 3 words: one-tenth the size, place, placeholder zero. Gesture a slide to the right.",
                       student="“When I divide by ___, the digits move ___ places to the right.” Choral, partner, alone.",
                       tier2="Counters on a place value chart: slide each counter right. ÷ 10 first, then ÷ 100, then ÷ 1,000.")
for p, g in zip(L["ido"], [
    _gd(point="÷ 10 goes down 1 row; ÷ 100 down 2 rows.", say="“0.3 is one-tenth the size of 3.”",
        student="“0.8 is one-hundredth the size of 80.”",
        steps="1. Find 3. 2. ÷ 10: down 1 row: 0.3. 3. Find 80. 4. ÷ 100: down 2 rows: 0.8.",
        ell="Gesture down with a hand for each row.", tier2="Finger on the chart; move down row by row.",
        watch="Moving across the row to 2 or 0.2. “÷ 10 goes down, not across.”"),
    _gd(point="÷ 10: each digit 1 place right: 21.", say="“The 0 only held the ones. The 2 and the 1 move.”",
        student="“When I divide by 10, the digits move 1 place to the right.”",
        steps="1. Write 210. 2. Move the 2 and the 1 one place right. 3. Read: 21.",
        ell="Point to the old column, then the new one.", tier2="Counters: 2 hundreds, 1 ten; slide each one.",
        watch="Writing 2.10 or 201. “Follow each arrow. Where does the 2 land?”"),
    _gd(point="Placeholder 0 in the ones: 0.21.", say="“The ones column is empty. What holds it?”",
        student="“I put a 0 in the ones to hold the place.”",
        steps="1. Move each digit 3 places right. 2. Ones empty: write 0. 3. Read: 0.21.",
        ell="Teach “empty” with an open hand.", tier2="Put a 0 card in the empty ones column.",
        watch="Writing 0.021 (4 places). “÷ 1,000: count 3 places.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Draw the arrows yourself: 0.434.", say="“2 places right. Which column is empty?”",
        ell="Frame: “The 4 tens move to the ___.”", tier2="Counters on a blank chart.",
        watch="Writing 4.34 (1 place). “÷ 100 is 2 places.”"),
    _gd(point="Same digits, one more place right each time.", say="“What stays the same? What changes?”",
        ell="Frame: “I notice the digits ___.”", tier2="One chart; move the counters again for each line.",
        watch="Writing 12.3 for ÷ 100. “Count the zeros in 100: 2 places.”"),
    _gd(point="÷ 20 is ÷ 2, then ÷ 10: 2.04.", say="“20 is 2 × 10.”",
        ell="Frame: “To divide by 20, I divide by 2 and then by 10.”", tier2="Write 20 = 2 × 10 above the chain.",
        watch="Writing 2.4 (lost the 0). “The 0 tenths moves too: 2.04.”"),
    _gd(point="Both sides are 0.57: equal.", say="“Work out each side, then compare.”",
        ell="Teach “equal” = the same value.", tier2="Work each side on its own chart.",
        watch="Writing < because 57 is bigger. “Look at the answers, not the start numbers.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Follow the arrows, 1 place right: 6.4.",
        steps="1. The 6 moves to the ones. 2. The 4 moves to the tenths. 3. Read: 6.4.",
        tell="“Follow each arrow. Write the digit where it lands.”",
        ell="Frame: “64 ÷ 10 = ___.”", tier2="Counters: slide each one 1 column right.",
        watch="Writing 64.0 or 640. “Dividing makes it smaller.”"),
    _gd(point="Name the rule: 1, 2, 3 places right.",
        steps="1. Count the zeros in 10, 100, 1,000. 2. That is how many places. 3. Write right.",
        tell="“Look at the zeros in what you divide by.”",
        ell="Choral: “÷ 10: 1 place. ÷ 100: 2 places. ÷ 1,000: 3 places.”", tier2="Look back at the Learn chart.",
        watch="Writing 10, 100, 1,000 in the boxes. “How many places? A small number.”"),
    _gd(point="Draw the arrows, 2 places right: 0.35.",
        steps="1. Arrow from 3: to the tenths. 2. Arrow from 5: to the hundredths. 3. Ones empty: 0. 4. Read: 0.35.",
        tell="“Count 2 columns for each digit. Fill the ones with 0.”",
        ell="Frame: “The 3 moves to the ___.”", tier2="Counters: 3 tens and 5 ones.",
        watch="Writing 3.5 (1 place). “÷ 100: count 2 places.”"),
    _gd(point="★★ ÷ 10, ÷ 100, ÷ 1,000 without a picture.",
        steps="1. How many places? 2. Move each digit right. 3. Fill empty columns with 0. 4. Read it.",
        tell="“Say how many places before you write.”",
        ell="Say the stem for each line.", tier2="Place value chart for each line.",
        watch="Writing 0.75 for 7.5 ÷ 100. “Count: 7 moves to the hundredths: 0.075.”"),
    _gd(point="★★ Missing numbers: compare the digits.",
        steps="1. Compare the digits. 2. Count how many places they moved. 3. 1 place: 10. 2: 100. 3: 1,000.",
        tell="“For □ ÷ 10 = 5.09, undo it: × 10.”",
        ell="Frame: “The digits moved ___ places, so it is ÷ ___.”", tier2="Write both numbers on one chart.",
        watch="Writing 0.509 for □ ÷ 10 = 5.09. “Which number ÷ 10 is 5.09? It must be bigger.”"),
    _gd(point="★★ ÷ 10 three times = ÷ 1,000.",
        steps="1. ÷ 10: 58.6. 2. ÷ 10: 5.86. 3. ÷ 10: 0.586. 4. ÷ 1,000 gives the same.",
        tell="“Each arrow moves the digits 1 more place right.”",
        ell="Frame: “÷ 10 ÷ 10 ÷ 10 is the same as ÷ ___.”", tier2="One chart; move the counters 3 times.",
        watch="Writing .586 with no 0. “Hold the ones with 0.”"),
    _gd(point="★★★ Dhiyab is correct: 54.00 = 54.",
        steps="1. 5,400 ÷ 100: 2 places right. 2. 54. 3. 54.00 has 0 tenths and 0 hundredths: same value.",
        tell="“Is 54.00 a different number from 54?”",
        ell="Frame: “Dhiyab is correct because ___.”", tier2="Put 54 and 54.00 on one chart.",
        watch="Saying no because of the zeros. “0 tenths and 0 hundredths add nothing.”", reveals="Values versus written form. Skip if overloaded."),
    _gd(point="★★★ Dhiyab moved one digit only: 30.06.",
        steps="1. 3,006: 3 thousands, 0, 0, 6 ones. 2. All move 2 places right. 3. 3 tens, 0 ones, 0 tenths, 6 hundredths. 4. 30.06.",
        tell="“Move every digit, the zeros too.”",
        ell="Frame: “Dhiyab is not correct because ___.”", tier2="Put 3,006 on a chart and move each digit.",
        watch="Agreeing with Dhiyab. “Estimate: 3,000 ÷ 100 = 30.”", reveals="Moves the whole number, not one digit. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="506 ÷ 100 = 5.06; 2.4 ÷ 100 = 0.024.", reveals="Divides a whole number and a decimal by 100.",
        ell="Read it aloud. Point to each calculation.", tier2="Place value chart allowed. No other help.",
        watch="5.6 or 0.24. Note it: re-teach with counters on the chart."),
    _gd(point="63 ÷ 100 = 0.63, not 63.00.", reveals="Explains why “take off a zero” fails.",
        ell="Read it aloud. Frame: “Joud is not correct because ___.”", tier2="Allow a place value chart.",
        watch="Agreeing with Joud. Note it: re-teach that digits move right."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, test formats) ----------
from defs._yb22 import add_intros, add_tools, tf_rows, mc, calc, PV, big_boxes, warm_text, warm_guide, fix_prompts

fix_prompts(L)
L["wedo"][1]["calc"] = False
L["youdo"][3]["calc"] = False
L["prereq"][0] = dict(q=f'3.2 × 100 = ? Circle.{choices(["32", "320", "3,200"])}', a="320",
                      slide="3.2 × 100 = ? 32, 320 or 3,200?", guide=L["prereq"][0]["guide"])
L["prereq"][2] = dict(q=f'4,200 ÷ 100 = ? Circle.{choices(["42", "420", "4.2"])}', a="42",
                      slide="4,200 ÷ 100 = ? 42, 420 or 4.2?", guide=L["prereq"][2]["guide"])
L["wedo"][2]["svg"] = chain(["40.8", None, None], ["÷ 2", "÷ 10"], fs=34, bh=96, gap=80, minw=100)
L["wedo"][3].update(prompt="Compare. Circle &lt;, &gt; or =.",
                    work=f'<p class="big">5.7 ÷ 10</p>{choices(["&lt;", "&gt;", "="])}<p class="big">57 ÷ 100</p>')
# test formats: 4-option multiple choice and true / false equations
L["youdo"][1] = dict(stars=1, prompt="Which is equal to 48 ÷ 100? Circle it.", work=mc(["4.8", "0.48", "0.048", "4,800"]),
                     a="b) 0.48 (the digits move 2 places to the right)",
                     guide=_gd(point="★ Pick the quotient: ÷ 100 moves the digits 2 places to the right.",
                               steps="1. ÷ 100: 2 places right. 2. 4 tens become 4 tenths; 8 ones become 8 hundredths. 3. Circle 0.48.",
                               tell="“Dividing makes it smaller. 4,800 is bigger, so it cannot be right.”",
                               ell="Read the 4 choices aloud. Frame: “48 ÷ 100 = ___ because the digits move ___ places.”",
                               tier2="Put 48 on a place value chart; slide each counter 2 columns right.",
                               watch="Circling 4.8 (1 place) or 0.048 (3 places). Response: “÷ 100 is 2 places. Count them on the chart.”"))
L["youdo"][6] = dict(stars=3, prompt="Circle True or False for each one.",
                     work=tf_rows("64 ÷ 10 = 6.4", "5,400 ÷ 100 = 540", "7 ÷ 1,000 = 0.007"),
                     a="True. False (5,400 ÷ 100 = 54). True.",
                     guide=_gd(point="★★★ Test each equation: count the places, then check.",
                               steps="1. Read one equation. 2. Count the places for ÷ 10, ÷ 100, ÷ 1,000. 3. Move the digits right. 4. Same: True. Not the same: False.",
                               tell="“Check every one. Zeros that only hold a place do not count as digits that move.”",
                               ell="Teach True = right, False = not right. Frame: “It is false because ___.”",
                               tier2="One place value chart; check one equation at a time.",
                               watch="Calling 5,400 ÷ 100 = 540 true. Response: “5 thousands, 2 places right: 5 tens. 54.”",
                               reveals="Checks a quotient with the place value rule."))
L["student_intro"] = "In this lesson we will divide by 10, 100 and 1,000. The digits move to the right."
L["warm4"] = [
    dict(q=calc("56 ÷ 7 ="), a="8", slide="56 ÷ 7 = ___", strand="Divide", when="fluency", calc=True),
    dict(q=calc("34 × 100 ="), a="3,400", slide="34 × 100 = ___", strand="Multiply", when="last week", calc=True),
    dict(q=calc("1,000 − 368 ="), a="632", slide="1,000 − 368 = ___", strand="Subtract", when="last month", calc=True),
    dict(q=f'Circle the triangle with a right angle.{choices(["right", "acute", "obtuse"])}', a="right",
         slide="A triangle has one right angle. Is it right, acute or obtuse?", strand="Geometry", when="last term", calc=False),
]
L["warm4"][3]["q"] = f'A triangle has one right angle. What kind is it? Circle.{choices(["right", "acute", "obtuse"])}'
warm_text(L, "divide facts (fluency), multiply by 100 (last week), subtract (last month), triangles (last term)")
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; grid paper for box 3; draw a square corner for box 4.")
add_intros(L,
    prereq=["In this problem we multiply a decimal by 100.", "In this problem we find the value of a digit.", "In this problem we divide a whole number by 100."],
    ido=["In this problem we use the Gattegno chart to divide by 10 and 100.", "In this problem we divide 210 by 10.", "In this problem we divide 210 by 1,000."],
    wedo=["In this problem we draw the arrows for 43.4 ÷ 100.", "In this problem we divide 123 by 1, 10, 100 and 1,000.",
          "In this problem we divide by 20: by 2, then by 10.", "In this problem we compare two quotients."],
    youdo=["In this problem we follow the arrows for 64 ÷ 10.", "In this problem we choose the answer to 48 ÷ 100.",
           "In this problem we draw the arrows for 35 ÷ 100.", "In this problem we divide 3 numbers.",
           "In this problem we find the missing numbers.", "In this problem we divide by 10 three times.",
           "In this problem we check if each equation is true.", "In this problem we check Dhiyab's answer and explain."],
    exit=["In this problem we divide 506 and 2.4 by 100.", "In this problem we check Joud's answer and explain."])
C = ["Th", "H", "T", "O", "t", "h", "th"]
add_tools(L, "prereq", [[PV("3.2", C[1:5])], [PV("5.06", ["O", "t", "h"])], [PV("4200", C[:4])]])
add_tools(L, "ido", [[PV("3", ["O", "t"])], [PV("210", C[1:5])], [PV("210", C[1:6])]])
add_tools(L, "wedo", [[PV("43.4", C[2:7])], [PV("123", C[1:7])], [PV("40.8", C[2:6])], [PV("5.7", C[3:6])]])
add_tools(L, "youdo", [[PV("64", C[2:5])], [PV("48", C[2:6])], [PV("35", C[2:6])], [PV("614", C[1:7])],
                       [PV("332", C[1:7])], [PV("586", C[1:7])], [PV("5400", C[:5])], [PV("3006", C[:6])]])
add_tools(L, "exit", [[PV("506", C[1:6])], [PV("63", C[2:6])]])
big_boxes(L)
L["warm"] = []  # replaced by warm4 (the old rows held slash fractions)


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _DV(n, d, ans, cols, k):
    pl = {10: "1 place", 100: "2 places", 1000: "3 places"}[d]
    return _S([f"Put {n} on a place value chart with counters.", f"Slide every counter {pl} to the right (each place is 10 times smaller).", f"Put a 0 in any empty place up to the ones. Read: {ans}."],
              [f"Write {n} on a chart.", f"Draw an arrow from each digit, {pl} right.", f"Read the new number: {ans}."],
              f"“÷ {d:,}: every digit is worth {k} the size, so it moves {pl} right.”", [PV(n, cols)])
_T = {10: "one-tenth", 100: "one-hundredth", 1000: "one-thousandth"}
_SUP = {
    "prereq": [
        _S(["Put 3.2 on a place value chart with counters.", "× 100: slide each counter 2 places left.", "Fill the ones with 0: 320."], ["Draw arrows 2 places left from 3 and 2."],
           "“× 100 makes each digit 100 times bigger.”", [PV("3.2", C[1:5])]),
        _S(["Put 5.06 on a chart with counters.", "Count the places right of the point: tenths (0), hundredths (6)."], ["Label the columns O, t, h.", "The 6 is in the hundredths: 0.06."],
           "“6 hundredths is 0.06.”", [PV("5.06", ["O", "t", "h"]), {"k": "decimalgrid", "shaded": 6}]),
        _DV("4,200", 100, "42", C[:4], _T[100]),
    ],
    "ido": [
        _S(["Put 3 ones counters on a chart. Exchange each for 10 tenths and share by 10: 3 tenths.", "Put 8 tens counters. ÷ 100: slide 2 places right: 8 tenths."],
           ["On the Gattegno chart: 3 down 1 row is 0.3.", "80 down 2 rows is 0.8."], "“Each row down is ÷ 10.”", [PV("3", ["O", "t"]), PV("80", ["T", "O", "t"])]),
        _DV("210", 10, "21", C[1:5], _T[10]),
        _DV("210", 1000, "0.21", C[1:6], _T[1000]),
    ],
    "wedo": [
        _DV("43.4", 100, "0.434", C[2:7], _T[100]),
        _S(["Put 123 on a chart with counters.", "Slide all counters 1 place right, then again, then again.", "Read each time: 12.3, 1.23, 0.123."],
           ["Write the 4 answers under each other.", "Line up the digits 1, 2, 3: they move right each time."], "“Same digits, 1 more place right each time.”", [PV("123", C[1:7])]),
        _S(["Share 40.8 into 2 equal groups with counters: 20.4.", "Then slide the counters 1 place right: 2.04."], ["Draw the chain: 40.8 → ÷ 2 → 20.4 → ÷ 10 → 2.04."],
           "“20 is 2 × 10, so ÷ 20 is ÷ 2 then ÷ 10.”", [{"k": "barmodel", "mode": "share", "total": 40.8, "groups": 2, "each": 20.4}, PV("20.4", C[2:6])]),
        _S(["Put 5.7 on one chart and 57 on another.", "Slide 5.7 one place right; slide 57 two places right.", "Both show 0.57."], ["Draw both charts. Compare the digits."],
           "“Work out each side, then compare.”", [PV("5.7", C[3:6]), PV("57", C[2:6])]),
    ],
    "youdo": [
        _DV("64", 10, "6.4", C[2:5], _T[10]),
        _DV("48", 100, "0.48", C[2:6], _T[100]),
        _DV("35", 100, "0.35", C[2:6], _T[100]),
        _S(["Put each number on a chart with counters.", "Slide 1, 3 or 2 places right.", "Fill empty places up to the ones with 0: 2.9, 0.614, 0.075."],
           ["Draw arrows on a chart for each line."], "“Count the zeros in what you divide by: that many places.”", [PV("29", C[2:5]), PV("614", C[1:7]), PV("7.5", C[3:6])]),
        _S(["Put 332 and 0.332 on one chart: the digits moved 3 places: ÷ 1,000.", "For □ ÷ 10 = 5.09, slide 5.09 one place LEFT: 50.9.", "20.7: slide 2 places right: 0.207."],
           ["Write both numbers on one chart.", "Count the places between them."], "“Undo ÷ 10 with × 10.”", [PV("332", C[1:7]), PV("5.09", C[2:6]), PV("20.7", C[2:7])]),
        _S(["Put 586 on a chart.", "Slide the counters 1 place right 3 times: 58.6, 5.86, 0.586."], ["Draw the chain with ÷ 10 on each arrow.", "3 steps of ÷ 10 is ÷ 1,000."],
           "“÷ 10 three times is ÷ 1,000.”", [PV("586", C[1:7])]),
        _S(["Check each with counters on a chart.", "64 ÷ 10: 1 place: 6.4. 5,400 ÷ 100: 2 places: 54. 7 ÷ 1,000: 3 places: 0.007."],
           ["Draw arrows for each one.", "Compare with the given answer."], "“Do it, then compare.”", [PV("64", C[2:5]), PV("5400", C[:5]), PV("7", C[3:])]),
        _DV("3,006", 100, "30.06", C[:6], _T[100]),
    ],
    "exit": [
        _S(["Put 506 on a chart. Slide 2 places right: 5.06.", "Put 2.4 on a chart. Slide 2 places right: 0.024."], ["Draw arrows 2 places right for each."],
           "“The 0 moves too.”", [PV("506", C[1:6]), PV("2.4", C[3:7])]),
        _DV("63", 100, "0.63", C[2:6], _T[100]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we divide 56 by 7.", steps=["Think: 7 × ? = 56.", "7 × 8 = 56.", "56 ÷ 7 = 8."], point="Division undoes multiplication: 56 shared into 7 groups is 8 each.",
          ell="Frame: “56 divided by 7 is ___.”", tier2="Multiplication chart, column 7.", watch="Writing 7 or 9. Response: “Check: 7 × 8 = ?”",
          tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
          support=_S(["Take 56 counters.", "Share them into 7 groups: 8 each."], ["Draw a 7 by 8 array.", "Count one row: 8."], "“7 groups of 8 make 56.”",
                     [{"k": "equalgroups", "groups": 7, "each": 8, "total": 56}])),
    _gd26(intro="In this box we multiply 34 by 100.", steps=["× 100: each digit is 100 times bigger.", "Move each digit 2 places left.", "Fill the tens and ones with 0: 3,400."],
          point="34 hundreds is 3,400: each digit is worth 100 times more.", ell="Frame: “34 times 100 is ___.”", tier2="Place value chart with counters.",
          watch="Writing 340 (1 place). Response: “× 100 is 2 places.”", tools=[PV("34", C[:4])],
          support=_S(["Put 34 on a chart with counters.", "Slide each counter 2 places left.", "Fill empty places with 0: 3,400."], ["Draw arrows 2 places left."],
                     "“34 hundreds is 3,400.”", [PV("34", C[:4])])),
    _gd26(intro="In this box we subtract 368 from 1,000.", steps=["Count on from 368 to 370 (2), to 400 (30), to 1,000 (600).", "2 + 30 + 600 = 632."],
          point="Counting on finds the difference without many exchanges across the zeros.", ell="Frame: “1,000 take away 368 is ___.”", tier2="Number line 368 to 1,000.",
          watch="Writing 768 (took the smaller digit from the bigger). Response: “Count on from 368.”", tools=[{"k": "numberline", "from": 300, "to": 1000, "step": 50, "marks": [368, 370, 400, 1000]}],
          support=_S(["Make 1,000 with a thousand block. Exchange it for 10 hundreds, then tens and ones.", "Take away 368. Count: 632."], ["Number line: jumps of 2, 30 and 600 from 368 to 1,000."],
                     "“Count on to find the difference.”", [{"k": "numberline", "from": 300, "to": 1000, "step": 50, "marks": [368, 370, 400, 1000]}, {"k": "column", "op": "-", "a": "1,000", "b": 368}])),
    _gd26(intro="In this box we name a triangle with a right angle.", steps=["A right angle is a square corner.", "The triangle has one: a right triangle."],
          point="We name triangles by their biggest angle: a square corner makes a right triangle.", ell="Frame: “It is a ___ triangle.”", tier2="A paper square corner to test.",
          watch="Circling acute. Response: “Does it have a square corner?”", tools=[{"k": "shapes2d", "shapes": ["right triangle", "triangle"]}],
          support=_S(["Fold a paper corner to make a square corner.", "Fit it in the corner of a right triangle: it fits."], ["Draw a right triangle. Mark the square corner."],
                     "“A square corner is a right angle.”", [{"k": "shapes2d", "shapes": ["right triangle"]}, {"k": "angle", "deg": 90}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvslide pvchart decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}],
        [{"k": "pvchart", "digits": "34", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "34"}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [34]}],
        [{"k": "numberline", "from": 300, "to": 1000, "step": 50, "marks": [368, 370, 400, 1000]}, {"k": "column", "op": "-", "a": "1,000", "b": 368}, {"k": "pvchart", "digits": "1,000", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "shapes2d", "shapes": ["right triangle", "triangle"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "prereq": [
        [{"k": "pvslide", "n": "3.2", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "3.2", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.2]}],
        [{"k": "pvchart", "digits": "5.06", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 6}, {"k": "numberline", "from": 5.0, "to": 5.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [5.06]}],
        [{"k": "pvslide", "n": "4,200", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "4200", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4200"}],
    ],
    "ido": [
        [{"k": "pvslide", "n": "3", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "3", "cols": ["O", "t"]}, {"k": "base10", "a": 3, "op": "show"}],
        [{"k": "pvslide", "n": "210", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "210", "cols": ["H", "T", "O", "t"]}, {"k": "arrowcards", "n": "210"}],
        [{"k": "pvslide", "n": "210", "op": "÷", "by": 1000, "steps": True}, {"k": "pvchart", "digits": "210", "cols": ["H", "T", "O", "t", "h"]}, {"k": "arrowcards", "n": "210"}],
    ],
    "wedo": [
        [{"k": "pvslide", "n": "43.4", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "43.4", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 43, "to": 44, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [43.4]}],
        [{"k": "pvslide", "n": "123", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "123", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "arrowcards", "n": "123"}],
        [{"k": "pvchart", "digits": "40.8", "cols": ["T", "O", "t", "h"]}, {"k": "barmodel", "mode": "share", "total": 40.8, "groups": 2, "each": 20.4}, {"k": "numberline", "from": 40, "to": 41, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [40.8]}],
        [{"k": "pvslide", "n": "5.7", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "5.7", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [5.7]}],
    ],
    "youdo": [
        [{"k": "pvslide", "n": "64", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "64", "cols": ["T", "O", "t"]}, {"k": "arrowcards", "n": "64"}],
        [{"k": "pvslide", "n": "48", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "48", "cols": ["T", "O", "t", "h"]}, {"k": "arrowcards", "n": "48"}],
        [{"k": "pvslide", "n": "35", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "35", "cols": ["T", "O", "t", "h"]}, {"k": "arrowcards", "n": "35"}],
        [{"k": "pvslide", "n": "29", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "614", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "arrowcards", "n": "614"}],
        [{"k": "pvslide", "n": "0.332", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "332", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "arrowcards", "n": "332"}],
        [{"k": "pvslide", "n": "586", "op": "÷", "by": 1000, "steps": True}, {"k": "pvchart", "digits": "586", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "arrowcards", "n": "586"}],
        [{"k": "pvslide", "n": "64", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": "5400", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "arrowcards", "n": "5400"}],
        [{"k": "pvslide", "n": "3,006", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "3006", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "arrowcards", "n": "3006"}],
    ],
    "exit": [
        [{"k": "pvslide", "n": "506", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "506", "cols": ["H", "T", "O", "t", "h"]}, {"k": "arrowcards", "n": "506"}],
        [{"k": "pvslide", "n": "63", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": "63", "cols": ["T", "O", "t", "h"]}, {"k": "arrowcards", "n": "63"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "sharemat", "total": 56, "groups": 7, "mode": "share"}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "digits": "34", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [34]}),
        ({"k": "pvchart", "digits": "1,000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 300, "to": 1000, "step": 50, "marks": [368, 370, 400, 1000]}),
        ({"k": "protractor", "deg": 90}, {"k": "angle", "deg": 90}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "3.2", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.2]}),
        ({"k": "pvchart", "digits": "5.06", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 6}),
        ({"k": "pvchart", "digits": "4,200", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "4200", "cols": ["Th", "H", "T", "O"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "3", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "80", "cols": ["T", "O", "t"]}),
        ({"k": "pvchart", "digits": "210", "cols": ["H", "T", "O", "t"]}, {"k": "pvslide", "n": "210", "op": "÷", "by": 10, "steps": True}),
        ({"k": "pvchart", "digits": "210", "cols": ["H", "T", "O", "t", "h"]}, {"k": "pvslide", "n": "210", "op": "÷", "by": 1000, "steps": True}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "43.4", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 43, "to": 44, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [43.4]}),
        ({"k": "pvchart", "digits": "123", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "pvslide", "n": "123", "op": "÷", "by": 10, "steps": True}),
        ({"k": "barmodel", "mode": "share", "total": 40.8, "groups": 2, "each": 20.4}, {"k": "pvchart", "digits": "20.4", "cols": ["T", "O", "t", "h"]}),
        ({"k": "pvchart", "digits": "5.7", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [5.7]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "64", "cols": ["T", "O", "t"]}, {"k": "pvslide", "n": "64", "op": "÷", "by": 10, "steps": True}),
        ({"k": "pvchart", "digits": "48", "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": "48", "op": "÷", "by": 100, "steps": True}),
        ({"k": "pvchart", "digits": "35", "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": "35", "op": "÷", "by": 100, "steps": True}),
        ({"k": "pvchart", "digits": "29", "cols": ["T", "O", "t"]}, {"k": "pvchart", "digits": "614", "cols": ["H", "T", "O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "332", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "pvchart", "digits": "5.09", "cols": ["T", "O", "t", "h"]}),
        ({"k": "pvchart", "digits": "586", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "pvslide", "n": "586", "op": "÷", "by": 1000, "steps": True}),
        ({"k": "pvchart", "digits": "64", "cols": ["T", "O", "t"]}, {"k": "pvchart", "digits": "5400", "cols": ["Th", "H", "T", "O", "t"]}),
        ({"k": "pvchart", "digits": "3,006", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "pvchart", "digits": "3006", "cols": ["Th", "H", "T", "O", "t", "h"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "506", "cols": ["H", "T", "O", "t", "h"]}, {"k": "pvchart", "digits": "2.4", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "63", "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": "63", "op": "÷", "by": 100, "steps": True}),
    ],
})
