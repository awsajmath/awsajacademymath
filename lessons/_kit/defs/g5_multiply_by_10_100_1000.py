"""G5 · Multiply by 10, 100 and 1,000 (decimals).
Sources: WRM Y6 Spring Block 3 (Decimals) Step 5 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: a Gattegno chart (× 10 jumps up a row) and place value charts
where each digit moves 1, 2 or 3 places to the left with an arrow. The decimal point stays on its line;
placeholder zeros are orange. The Grade 4 lesson of the same name is about whole numbers: this one is decimals."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import chain
from defs._w07_g5 import pv_shift, gattegno
from defs._yb56 import big_pic
import svg

L = dict(
    id="G5_Multiply_by_10_100_and_1000", warm_h=30, check_h=44,
    tools=["pvchart", "counters", "grid"],
    grade="Grade 5",
    title="Multiply by 10, 100 and 1,000",
    ican="I can multiply a decimal by 10, 100 or 1,000: the digits move 1, 2 or 3 places to the left.",
    ccss="5.NBT.A.2",
    wrm="WRM Year 6 · Spring Block 3 · Step 5",
    warm_domains=["Fractions", "Time", "Geometry", "Data"],
    warm=[
        dict(low=dict(q=f'<p class="big">⅗ + ⅕ = {BOX}</p>', a="⅘", slide="⅗ + ⅕ = ___"),
             high=dict(q=f'<p class="big">2⅓ − ⅔ = {BOX}</p>', a="1⅔", slide="2⅓ − ⅔ = ___")),
        dict(low=dict(q=f'Lunch starts at 11:40. It lasts 35 minutes. It ends at<p class="big">{BOX}</p>', a="12:15", slide="Lunch starts at 11:40. It lasts 35 minutes. It ends at ___"),
             high=dict(q=f'A trip starts at 9:25 a.m. and ends at 1:10 p.m. How long is it?<p class="frame">{SBOX} hours {SBOX} minutes</p>', a="3 hours 45 minutes", slide="A trip starts at 9:25 a.m. and ends at 1:10 p.m. How long is it?")),
        dict(low=dict(q=f'How many lines of symmetry does an equilateral triangle have?<p class="big">{BOX}</p>', a="3", slide="How many lines of symmetry does an equilateral triangle have?"),
             high=dict(q=f'How many lines of symmetry does a regular pentagon have?<p class="big">{BOX}</p>', a="5", slide="How many lines of symmetry does a regular pentagon have?")),
        dict(low=dict(q=f'Pictograph key: ■ = 4 books. Ali has ■■■■■. How many books?<p class="big">{BOX}</p>', a="20", slide="Key: ■ = 4 books. Ali has ■■■■■. How many books?"),
             high=dict(q=f'Pictograph key: ■ = 4 books. Sara has 3½ squares. How many books?<p class="big">{BOX}</p>', a="14", slide="Key: ■ = 4 books. Sara has 3½ squares. How many books?")),
    ],
    prereq=[
        dict(q=f'<p class="big">32 × 100 = {BOX}</p>', a="3,200", slide="32 × 100 = ___"),
        dict(q=f'What is the <b>4</b> worth in 2.41?{choices(["4", "0.4", "0.04"])}', a="0.4 (4 tenths)", slide="What is the 4 worth in 2.41? 4, 0.4 or 0.04?"),
        dict(q=f'<p class="frame">3 is {SBOX} times the size of 0.3</p>', a="10", slide="3 is ___ times the size of 0.3"),
    ],
    intro=dict(
        vocab=[("10 times the size", "10 of them fit in it"), ("place", "a column on the chart"),
               ("placeholder zero", "a 0 that holds an empty column")],
        svg=pv_shift("3.12", 1, op="× 10"),
        rule="× 10: the digits move 1 place to the left. × 100: 2 places. × 1,000: 3 places. The digits stay the same. The decimal point stays still.",
        stem="When I multiply by ___, the digits move ___ places to the left.",
    ),
    ido=[
        dict(wide=True, prompt="Use the Gattegno chart. Find 0.3 × 10 and 0.5 × 100.",
             svg=big_pic(gattegno(ring=["0.3", "3", "0.5", "50"], arrows=[("0.3", "3", "× 10"), ("0.5", "50", "× 100")], cw=80, rh=56, fs=26), 6),  # picture fixes (G5): bigger chart and numbers
             work=S("0.3 × 10 = □", "0.5 × 100 = □"), a="3 and 50",
             notes="DO: Point to 0.3. SAY: “× 10 jumps up 1 row: 3.” “3 is 10 times the size of 0.3.” Then 0.5: “× 100 is × 10, then × 10 again: up 2 rows. 50.” ASK: “Bigger or smaller?” Bigger."),
        dict(prompt="Work out 3.12 × 100. Watch the digits move.",
             svg=pv_shift("3.12", 2, op="× 100", show=False),
             work=S("3.12 × 100 = □"), a="312",
             notes="DO: Write 3, 1, 2 in the top row. SAY: “× 100: every digit moves 2 places to the left.” Trace each arrow. “3 ones become 3 hundreds. 1 tenth becomes 1 ten. 2 hundredths become 2 ones.” 312. “Same digits. Bigger places. The point does not move.”"),
        dict(prompt="Work out 3.12 × 1,000. Which column is empty?",
             svg=pv_shift("3.12", 3, op="× 1,000", show=False),
             work=S("3.12 × 1,000 = □"), a="3,120",
             notes="THINK ALOUD: “× 1,000: 3 places to the left. 3 thousands, 1 hundred, 2 tens.” ASK: “What is in the ones?” Nothing. SAY: “The ones column is empty, so a 0 holds its place: 3,120, not 312.”"),
    ],
    wedo=[
        dict(prompt="Draw the arrows. Work out 2.3 × 100.",
             svg=pv_shift("2.3", 2, op="× 100", show=False, arrows=False),
             work=S("2.3 × 100 = □"), a="230",
             notes="Partners draw an arrow from each digit, 2 places left. ASK: “Which column is empty?” The ones. “Write 0 to hold it.” 230. Stem: “When I multiply by 100, the digits move 2 places to the left.”"),
        dict(prompt="Complete. What do you notice?",
             work=S("4.4 × 1 = □", "4.4 × 10 = □", "4.4 × 100 = □", "4.4 × 1,000 = □"), a="4.4, 44, 440, 4,400",
             notes="ASK: “What stays the same?” The digits 4 and 4. “What changes?” They move 1 more place left each time. Cold call: “Why is 4,400 not 4.4000?”"),
        dict(prompt="Work out 4.2 × 200. Multiply by 2, then by 100.",
             svg=chain(["4.2", None, None], ["× 2", "× 100"]),
             work=S("4.2 × 200 = □"), a="8.4, then 840",
             notes="SAY: “200 is 2 × 100.” 4.2 × 2 = 8.4. “× 100: 2 places left: 840.” Estimate: “4 × 200 = 800, so 840 makes sense.” ASK: “Is 4.2 × 100 × 100 the same?” No: that is × 10,000."),
        dict(prompt="Write &lt;, &gt; or =.",
             work=f'<p class="frame">7.2 × 10 × 10 {SBOX} 7.2 × 1,000</p>', a="< (720 is less than 7,200)",
             notes="ASK: “× 10 × 10 is the same as?” × 100. “× 100 or × 1,000: which is bigger?” 720 < 7,200. Partners explain without working it out first."),
    ],
    youdo=[
        dict(stars=1, prompt="Follow the arrows. 5.7 × 10 = ?",
             svg=pv_shift("5.7", 1, op="× 10", show=False),
             work=S("5.7 × 10 = □"), a="57"),
        dict(stars=1, prompt="Complete the sentences.",
             work=('<p class="frame">× 10: the digits move ' + BOX + ' place to the left.</p>'
                   '<p class="frame">× 100: the digits move ' + BOX + ' places to the left.</p>'
                   '<p class="frame">× 1,000: the digits move ' + BOX + ' places to the left.</p>'), a="1, 2, 3"),
        dict(stars=1, prompt="Draw the arrows. 0.86 × 100 = ?",
             svg=pv_shift("0.86", 2, op="× 100", show=False, arrows=False),
             work=S("0.86 × 100 = □"), a="86"),
        dict(stars=2, prompt="Complete.",
             work=S("26.53 × 10 = □", "6.07 × 100 = □", "0.382 × 1,000 = □"), a="265.3, 607, 382"),
        dict(stars=2, prompt="Find the missing numbers.",
             work=S("5.5 × □ = 5,500", "1.03 × 100 = □", "□ × 10 = 30.44"), a="1,000. 103. 3.044."),
        dict(stars=2, prompt="Complete the chain. Then work out 6.058 × 1,000.",
             svg=chain(["6.058", None, None, None], ["× 10", "× 10", "× 10"], fs=34, bh=96, gap=80, minw=110), wide=True,
             work=S("6.058 × 1,000 = □"), a="60.58, 605.8, 6,058. 6.058 × 1,000 = 6,058 (× 10 × 10 × 10 = × 1,000)."),
        dict(stars=3, prompt="Khadija works out 14.3 × 200 and writes 28.600. Circle Yes or No. Explain.",
             svg=svg.speech("Khadija", "14.3 × 200 = 28.600", 230),
             work=yes_no() + f'<p class="frame">14.3 × 200 = {SBOX}</p>' + lines(1),
             a="Khadija is not correct. 14.3 × 2 = 28.6. Zeros after the point do not change 28.6. Then × 100 moves the digits 2 places left: 14.3 × 200 = 2,860."),
        dict(stars=3, prompt="Use 3 cards: × 1, × 10, × 100 or × 1,000. You can use a card more than once. Find 2 ways.",
             work=S("0.002 × □ × □ × □ = 2,000", "0.002 × □ × □ × □ = 2,000"),
             a="Any 2 of: × 10 × 100 × 1,000; × 100 × 100 × 100; × 1 × 1,000 × 1,000 (in any order)."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 4.7 × 100. How many places do the digits move?",
             work=S("4.7 × 100 = □", "The digits move □ places to the left."), a="470. 2 places."),
        dict(wide=True, prompt="Work out 0.629 × 1,000. Do the digits change?",
             work=S("0.629 × 1,000 = □") + choices(["Yes", "No"]), a="629. No: the same digits move 3 places to the left."),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 5 · Multiply by 10, 100 and 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1hCJPgNvNqYAYZFKsSMu5D62h7YWkifiW/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Multiplying a decimal by 10, 100 or 1,000 makes each digit 10, 100 or 1,000 times the size, so on a place value chart the digits move 1, 2 or 3 places to the left: “When I multiply by ___, the digits move ___ places to the left.”</p>
<div class="dnm"><b>Do not miss:</b> the digits stay the same and move; the decimal point stays still. An empty column up to the ones gets a placeholder 0 (3.12 × 1,000 = 3,120).</div>
<h4>Key model</h4><p>Gattegno chart (up a row) → place value chart with arrows (digits move left).</p>
<h4>Avoid</h4><p>“Add a zero” and “move the decimal point”. Both break with decimals (2.8 × 10 is not 2.80).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes: 1 and 2 easier, 3 and 4 harder. 4 minutes. Read every box aloud. Rotate: fractions, time, geometry, data.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>32 × 100 = 3,200.</li><li>The 4 in 2.41 is worth 0.4.</li><li>3 is 10 times the size of 0.3.</li></ul>
<div class="dnm"><b>Gate:</b> if students say “× 10 just adds a zero”, stop. Show 0.3 × 10 = 3 on the Gattegno chart: no zero is added.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>10 times the size</b> = 10 of the small one fit in the big one</li><li><b>place</b> = a column on the chart</li><li><b>placeholder zero</b> = a 0 that holds an empty column</li></ul>
<h4>Routine</h4><p>Write the digits → say × 10, × 100 or × 1,000 → move each digit 1, 2 or 3 places left → fill empty columns up to the ones with 0 → read the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Gattegno: 0.3 × 10 = 3, 0.5 × 100 = 50.</li><li>3.12 × 100 = 312: every digit 2 places left.</li><li>3.12 × 1,000 = 3,120: the placeholder 0.</li></ol>
<h4>Watch for</h4><ul><li><b>Digits moved right:</b> “Multiplying makes it bigger. Bigger places are to the left.”</li><li><b>312 for 3.12 × 1,000:</b> “The ones are empty. Hold the place with 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws the arrows. Partner B says the stem: “When I multiply by ___, the digits move ___ places to the left.” Swap.</p>
<h4>Watch for</h4><ul><li><b>4.4 × 100 = 4.400:</b> “Did the digits move? Show it on the chart.”</li><li><b>× 200 done as × 100 × 100:</b> “200 is 2 × 100.”</li></ul>
<h4>If stuck</h4><p>Back to a whole number: 32 × 10 on the chart, then 3.2 × 10.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: × 10, × 100, × 1,000 on the chart and the placeholder 0. Leave the ★★★ (Khadija, cards) until the shift is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4.7 × 100 = 470, 2 places. Shows: the shift and the stem.</li><li>0.629 × 1,000 = 629. Shows: same digits, 3 places left.</li></ul>
<h4>Show call</h4><p>Ali writes 3.5 × 10 = 3.50. “Did the digits move? Prove it on the chart.” (35)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“When I multiply by ___, the digits move ___ places to the left.” “___ is 10 times the size of ___.”</p><h4>Support</h4><p>Place value chart (thousands to thousandths), counters, Gattegno chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="× 100 with a whole number.", say="“32 × 100: the digits move 2 places left.”",
        ell="Frame: “32 times 100 is ___.”", tier2="Place value chart with counters.",
        watch="Writing 320. “× 100 is 2 places, not 1.”",
        stuck="Gate: if whole-number × 10 and × 100 are not secure, practice them on the chart first."),
    _gd(point="Value of a tenths digit.", say="“The 4 is in the tenths column.”",
        ell="Point to each column and name it: ones, tenths, hundredths.", tier2="Put 2.41 on a place value chart.",
        watch="Choosing 4. “Which column is the 4 in?”"),
    _gd(point="10 times the size.", say="“How many 0.3s make 3?”",
        ell="Frame: “3 is 10 times the size of 0.3.”", tier2="Gattegno chart: point to 0.3, then 3.",
        watch="Writing 3 or 100. “Count up one row: × 10.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Multiplying by 10, 100 or 1,000 moves every digit 1, 2 or 3 places left. The point stays.",
                       ell="Pre-teach 3 words: 10 times the size, place, placeholder zero. Gesture a slide to the left.",
                       student="“When I multiply by ___, the digits move ___ places to the left.” Choral, partner, alone.",
                       tier2="Counters on a place value chart: slide each counter left. × 10 first, then × 100, then × 1,000.")
for p, g in zip(L["ido"], [
    _gd(point="× 10 jumps up 1 row; × 100 up 2 rows.", say="“3 is 10 times the size of 0.3.”",
        student="“50 is 100 times the size of 0.5.”",
        steps="1. Find 0.3. 2. × 10: up 1 row: 3. 3. Find 0.5. 4. × 100: up 2 rows: 50.",
        ell="Gesture up with a hand for each row.", tier2="Finger on the chart; move up row by row.",
        watch="Moving along the row to 0.4 or 4. “× 10 goes up, not across.”"),
    _gd(point="× 100: each digit 2 places left: 312.", say="“Same digits. Bigger places.”",
        student="“When I multiply by 100, the digits move 2 places to the left.”",
        steps="1. Write 3.12. 2. Move each digit 2 places left. 3. Read: 312.",
        ell="Point to the old column, then the new column. Count “1, 2”.", tier2="Counters: slide each one 2 columns.",
        watch="Writing 3.1200. “Did the digits move? Look at the arrows.”"),
    _gd(point="Placeholder 0 in the ones: 3,120.", say="“The ones column is empty. What holds it?”",
        student="“I put a 0 in the ones to hold the place.”",
        steps="1. Move each digit 3 places left. 2. Ones empty: write 0. 3. Read: 3,120.",
        ell="Teach “empty” with an open hand.", tier2="Put a 0 card in the empty column.",
        watch="Writing 312. “Is 312 a thousand times bigger than 3.12? Fill the ones.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Draw the arrows yourself: 230.", say="“2 places left. Which column is empty?”",
        ell="Frame: “The 2 moves to the ___. The 3 moves to the ___.”", tier2="Counters on a blank chart.",
        watch="Writing 23. “× 100 is 2 places. Fill the ones with 0.”"),
    _gd(point="Same digits, one more place each time.", say="“What stays the same? What changes?”",
        ell="Frame: “I notice the digits ___.”", tier2="One chart; move the counters again for each line.",
        watch="Writing 4.40 for × 10. “Move the digits, do not write a 0 on the end.”"),
    _gd(point="× 200 is × 2, then × 100: 840.", say="“200 is 2 × 100.”",
        ell="Frame: “To multiply by 200, I multiply by 2 and then by 100.”", tier2="Write 200 = 2 × 100 above the chain.",
        watch="Doing × 100 × 100 (42,000). “Estimate: 4 × 200 is about 800.”"),
    _gd(point="Compare without working out: × 100 < × 1,000.", say="“× 10 × 10 is the same as?”",
        ell="Teach the signs: “< is less than”. Hand gesture for the open side.", tier2="Work both out on charts, then compare.",
        watch="Writing = because both have 10s. “× 10 × 10 = × 100. Is that × 1,000?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Follow the arrows, 1 place left: 57.",
        steps="1. The 5 moves to the tens. 2. The 7 moves to the ones. 3. Read: 57.",
        tell="“Follow each arrow. Write the digit where it lands.”",
        ell="Frame: “5.7 × 10 = ___.”", tier2="Counters: slide each one 1 column.",
        watch="Writing 5.70. “Did the 5 move? Follow its arrow.”"),
    _gd(point="Name the rule: 1, 2, 3 places.",
        steps="1. Count the zeros in 10, 100, 1,000. 2. That is how many places. 3. Write left.",
        tell="“Look at the zeros in what you multiply by.”",
        ell="Choral: “10: 1 place. 100: 2 places. 1,000: 3 places.”", tier2="Look back at the Learn chart.",
        watch="Writing 10, 100, 1,000 in the boxes. “How many places? A small number.”"),
    _gd(point="Draw the arrows, 2 places left: 86.",
        steps="1. Arrow from 8: 2 places left, to the tens. 2. Arrow from 6: to the ones. 3. Read: 86.",
        tell="“The gray 0 only holds a place. Move the 8 and the 6.”",
        ell="Frame: “The 8 moves to the ___.”", tier2="Counters: 8 tenths and 6 hundredths.",
        watch="Writing 8.6 (1 place) or 860 (3 places). “× 100: count 2 places.”"),
    _gd(point="★★ × 10, × 100, × 1,000 without a picture.",
        steps="1. How many places? 2. Move each digit left. 3. Fill empty columns with 0. 4. Read it.",
        tell="“Say how many places before you write.”",
        ell="Say the stem for each line.", tier2="Place value chart for each line.",
        watch="Writing 2,653 for 26.53 × 10. “× 10 is 1 place: 265.3.”"),
    _gd(point="★★ Missing numbers: work backwards.",
        steps="1. Compare the digits. 2. Count how many places they moved. 3. 1 place: × 10. 2: × 100. 3: × 1,000.",
        tell="“The digits are the same. How many places did they move?”",
        ell="Frame: “The digits moved ___ places, so it is × ___.”", tier2="Write both numbers on one chart.",
        watch="Writing 304.4 for □ × 10 = 30.44. “What number × 10 is 30.44? Move right to undo.”"),
    _gd(point="★★ × 10 three times = × 1,000.",
        steps="1. × 10: 60.58. 2. × 10: 605.8. 3. × 10: 6,058. 4. × 1,000 gives the same.",
        tell="“Each arrow moves the digits 1 more place left.”",
        ell="Frame: “× 10 × 10 × 10 is the same as × ___.”", tier2="One chart; move the counters 3 times.",
        watch="Writing 6.0580. “Move the digits, not a 0 on the end.”"),
    _gd(point="★★★ Khadija wrote zeros after the point: 2,860.",
        steps="1. 14.3 × 2 = 28.6. 2. × 100: 2 places left. 3. 2,860.",
        tell="“Does 28.600 have a different value from 28.6?”",
        ell="Frame: “Khadija is not correct because ___.”", tier2="Put 28.6 on a chart and move it 2 places.",
        watch="Agreeing with Khadija. “Estimate: 14 × 200 is about 2,800.”", reveals="Understands the digits move. Skip if overloaded."),
    _gd(point="★★★ 3 cards that make × 1,000,000.",
        steps="1. 0.002 to 2,000: the 2 moves 6 places left. 2. Choose 3 cards that make 6 places. 3. Check.",
        tell="“Count the places each card moves. They must add to 6.”",
        ell="Frame: “× 10 is 1 place, × 100 is 2 places.”", tier2="Give real cards and a chart.",
        watch="Using × 1,000 × 1,000 × 1,000 (9 places). “Count: 6 places only.”", reveals="Reasons about combined shifts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="4.7 × 100 = 470, 2 places left.", reveals="Moves the digits and fills the placeholder 0.",
        ell="Read it aloud. Point to “places”.", tier2="Place value chart allowed. No other help.",
        watch="47 or 4.700. Note it: re-teach with counters on the chart."),
    _gd(point="0.629 × 1,000 = 629; the digits do not change.", reveals="Knows the digits stay the same and move 3 places.",
        ell="Read it aloud. Teach “change” = become different.", tier2="Allow a place value chart.",
        watch="6,290 or 0.629000. Note it: re-teach 3 places with the chart."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, test formats, calc cells) ----------
from defs._yb22 import add_intros, add_tools, tf_rows, mc, calc, PV

for k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for p in L[k]:
        if p.get("prompt"): p["prompt"] = p["prompt"].replace("Work out", "Find")
# bare calculations: option A grid cells
L["prereq"][0].update(q=calc("32 × 100 ="), calc=True)
# test formats (CCSS test review): 4-option multiple choice, true / false equations
L["youdo"][1] = dict(stars=1, prompt="Which is equal to 3.6 × 100? Circle it.", work=mc(["36", "360", "3.600", "3,600"]),
                     a="b) 360 (the digits move 2 places to the left)")
L["youdo"][7] = dict(stars=3, prompt="Circle True or False for each one.",
                     work=tf_rows("2.5 × 10 = 25", "0.4 × 100 = 4", "1.2 × 1,000 = 1,200"),
                     a="True. False (0.4 × 100 = 40). True.")
L["youdo"][1]["guide"] = _gd(point="★ Pick the product: × 100 moves the digits 2 places to the left.",
    steps="1. × 100: 2 places. 2. 3 ones become 3 hundreds; 6 tenths become 6 tens. 3. Circle 360.",
    tell="“Look out: 3.600 has the same value as 3.6. The digits did not move.”",
    ell="Read the 4 choices aloud. Frame: “3.6 × 100 = ___ because the digits move ___ places.”",
    tier2="Put 3.6 on a place value chart with counters; slide each counter 2 columns left.",
    watch="Circling 3.600 (adds zeros) or 3,600 (3 places). Response: “× 100 is 2 places. Show it on the chart.”")
L["youdo"][7]["guide"] = _gd(point="★★★ Test each equation: count the places, then check.",
    steps="1. Read one equation. 2. Count the places for × 10, × 100, × 1,000. 3. Move the digits. 4. Same answer: True. Not the same: False.",
    tell="“Check every one. Do not guess from how it looks.”",
    ell="Teach True = right, False = not right. Frame: “It is false because ___.”",
    tier2="One place value chart; check one equation at a time.",
    watch="Calling 0.4 × 100 = 4 true. Response: “4 tenths × 100: 2 places left. 4 tens, so 40.”",
    reveals="Checks a product with the place value rule, not by the look of the zeros.")

L["student_intro"] = "In this lesson we will multiply decimals by 10, 100 and 1,000. The digits move to the left."
from defs._g5_pics import timeline as _tl  # noqa: E402  picture fixes (G5): a labeled time line
L["warm4"] = [
    dict(q=calc("7 × 8 ="), a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Find how long it is from 7:45 to 8:30.<div class="vis">{_tl("7:45", "8:30", ["8:00"])}</div><p class="frame">{SBOX} minutes</p>', a="45", slide="How long is it from 7:45 to 8:30? ___ minutes",
         strand="Time", when="last week", calc=False),
    dict(q=calc("6,203 − 2,875 ="), a="3,328", slide="6,203 − 2,875 = ___", strand="Subtract", when="last month", calc=True),
    dict(q=f'A rectangle is 9 cm long and 4 cm wide. Find the perimeter.<p class="frame">{SBOX} cm</p>', a="26 cm",
         slide="A rectangle is 9 cm long and 4 cm wide. Find the perimeter.", strand="Measurement", when="last term", calc=False),
]
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Multiplication chart for box 1; a clock or time number line for box 2; place value counters for box 3; draw the rectangle for box 4.")
add_intros(L,
    prereq=["In this problem we multiply a whole number by 100.", "In this problem we find the value of a digit.", "In this problem we compare 3 and 0.3."],
    ido=["In this problem we use the Gattegno chart to multiply by 10 and 100.", "In this problem we multiply 3.12 by 100.", "In this problem we multiply 3.12 by 1,000."],
    wedo=["In this problem we draw the arrows for 2.3 × 100.", "In this problem we multiply 4.4 by 1, 10, 100 and 1,000.",
          "In this problem we multiply by 200: by 2, then by 100.", "In this problem we compare two products."],
    youdo=["In this problem we follow the arrows for 5.7 × 10.", "In this problem we choose the answer to 3.6 × 100.",
           "In this problem we draw the arrows for 0.86 × 100.", "In this problem we multiply 3 decimals.",
           "In this problem we find the missing numbers.", "In this problem we multiply by 10 three times.",
           "In this problem we check Khadija's answer and explain.", "In this problem we check if each equation is true."],
    exit=["In this problem we multiply 4.7 by 100.", "In this problem we multiply 0.629 by 1,000."])
C = ["Th", "H", "T", "O", "t", "h", "th"]
add_tools(L, "prereq", [[PV("32", C[:4])], [PV("2.41", ["O", "t", "h"])], [PV("0.3", ["O", "t"])]])
add_tools(L, "ido", [[PV("0.3", ["T", "O", "t"])], [PV("3.12", C[1:6])], [PV("3.12", C[:6])]])
add_tools(L, "wedo", [[PV("2.3", C[1:5])], [PV("4.4", C[:5])], [PV("8.4", C[1:5])], [PV("7.2", C[:5])]])
add_tools(L, "youdo", [[PV("5.7", ["T", "O", "t"])], [PV("3.6", C[1:5])], [PV("0.86", C[2:6])], [PV("26.53", C[1:6])],
                       [PV("1.03", C[1:6])], [PV("6.058", C[:7])], [PV("28.6", C[:5])], [PV("0.4", C[1:5])]])
add_tools(L, "exit", [[PV("4.7", C[1:5])], [PV("0.629", C[:7])]])
from defs._yb22 import big_boxes
big_boxes(L)
# layout fixes (check_layout): frames with boxes, not grid cells, for the multi-line completes; stacked compare
L["wedo"][1]["calc"] = False
L["youdo"][3]["calc"] = False
L["prereq"][2].update(q=f'Complete.<p class="big">3 = {BOX} × 0.3</p>', slide="3 = ___ × 0.3")
L["wedo"][2]["svg"] = chain(["4.2", None, None], ["× 2", "× 100"], fs=34, bh=96, gap=80, minw=100)
L["wedo"][3].update(prompt="Compare. Circle &lt;, &gt; or =.",
                    work=f'<p class="big">7.2 × 10 × 10</p>{choices(["&lt;", "&gt;", "="])}<p class="big">7.2 × 1,000</p>')
L["prereq"][0] = dict(q=f'32 × 100 = ? Circle.{choices(["320", "3,200", "32,000"])}', a="3,200",
                      slide="32 × 100 = ? 320, 3,200 or 32,000?", guide=L["prereq"][0]["guide"])
L["prereq"][2].update(q=f'3 is how many times the size of 0.3? Circle.{choices(["10", "100", "1,000"])}', a="10",
                      slide="3 is how many times the size of 0.3? 10, 100 or 1,000?")
from defs._yb22 import warm_text
warm_text(L, "multiply facts (fluency), time (last week), subtraction (last month), perimeter (last term)")
L["warm"] = []  # replaced by warm4 (the old rows held slash fractions)


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def MS(x, by, ans, cols, say=None):
    """x × by: counters on a place value chart; each counter is swapped for one worth by times as much (1 column left per × 10)."""
    k = {"10": 1, "100": 2, "1,000": 3}[by]
    return _S([f"Show {x} on a place value chart with counters.", f"× {by}: swap each counter for one worth {by} times as much: it goes {k} column{'s' if k > 1 else ''} to the left.",
               f"Read the new number: {ans}. Fill an empty column up to the ones with 0."],
              [f"Draw the chart. Write {x} in the top row.", f"Draw an arrow from each digit {k} place{'s' if k > 1 else ''} left. Write {ans} below."],
              say or f"“Each digit becomes {by} times the size. The point stays still: {x} × {by} = {ans}.”",
              [PV(x, cols), PV(ans.replace(",", ""), cols)])


C7 = ["Th", "H", "T", "O", "t", "h", "th"]
_add_support(L, {
    "prereq": [
        MS("32", "100", "3,200", C7[:4], "“3 tens become 3 thousands, 2 ones become 2 hundreds.”"),
        _S(["Show 2.41 with counters: 2 ones, 4 tenths, 1 hundredth.", "Point to the 4 counters: they sit in the tenths."], ["Shade 4 columns of a hundred square: 4 tenths = 0.4."],
           "“The 4 is in the tenths: it is worth 0.4.”", [PV("2.41", ["O", "t", "h"]), {"k": "decimalgrid", "shaded": 41}]),
        _S(["Make 10 groups of 3 tenth counters: 30 tenths.", "Exchange each 10 tenths for 1 one: 3 ones.", "So 3 is 10 times the size of 0.3."],
           ["Gattegno chart: 0.3 is directly under 3.", "Bar of 3 split into 10 parts of 0.3."], "“10 lots of 0.3 make 3.”",
           [{"k": "barmodel", "mode": "equal", "groups": 10, "each": 0.3, "total": "?", "answer": 3}, PV("0.3", ["O", "t"])]),
    ],
    "ido": [
        _S(["Put 3 tenth counters on a chart.", "Make 10 groups of them: 30 tenths. Exchange 10 tenths for 1 one, 3 times: 3.", "0.5 × 100: 5 tenths become 5 tens: 50."],
           ["Gattegno chart: from 0.3 jump up 1 row: 3. From 0.5 jump up 2 rows: 50."], "“× 10 makes each digit 10 times the size: up 1 row.”",
           [PV("0.3", ["T", "O", "t"]), PV("0.5", ["T", "O", "t"])]),
        MS("3.12", "100", "312", C7[1:6]), MS("3.12", "1,000", "3,120", C7[:6], "“The ones column is empty, so a 0 holds its place: 3,120.”"),
    ],
    "wedo": [
        MS("2.3", "100", "230", C7[1:5]),
        _S(["Put 4.4 on a chart with counters.", "Swap each counter 1 column left for × 10, again for × 100, again for × 1,000.", "Write the number each time."],
           ["Draw 4 rows of the chart: 4.4, 44, 440, 4,400."], "“The same digits move 1 more place each time.”", [PV("4.4", C7[:5]), PV("4400", C7[:5])]),
        _S(["Make 4.2 two times with counters: 8.4.", "Swap each counter 2 columns left (× 100): 840."], ["Arrow chain: 4.2 → × 2 → 8.4 → × 100 → 840."],
           "“200 is 2 × 100: × 2, then × 100.”", [PV("8.4", C7[1:5]), PV("840", C7[1:5])]),
        _S(["Show 7.2 × 10 × 10 on one chart: 2 moves of 1 column: 720.", "Show 7.2 × 1,000 on another: 3 columns: 7,200."], ["Write 720 and 7,200 on a number line 0 to 8,000."],
           "“× 10 × 10 is × 100. × 100 is less than × 1,000.”", [PV("720", C7[:5]), PV("7200", C7[:5])]),
    ],
    "youdo": [
        MS("5.7", "10", "57", ["T", "O", "t"]),
        MS("3.6", "100", "360", C7[1:5], "“3 ones become 3 hundreds, 6 tenths become 6 tens: 360.”"),
        MS("0.86", "100", "86", C7[2:6]),
        _S(["Show each number on a chart with counters.", "26.53 × 10: 1 column left. 6.07 × 100: 2 columns. 0.382 × 1,000: 3 columns."], ["Draw arrows for each one: 265.3, 607, 382."],
           "“Count the zeros in 10, 100, 1,000: that is how many places.”", [PV("26.53", C7[1:6]), PV("6.07", C7[1:6]), PV("0.382", C7[2:7])]),
        _S(["Put 5.5 and 5,500 on one chart: the digits moved 3 columns: × 1,000.", "Move 1.03 2 columns left: 103.", "Move 30.44 1 column right to undo × 10: 3.044."],
           ["Draw each pair on a chart with arrows."], "“Same digits. Count how many places they moved.”", [PV("5.5", C7[:5]), PV("1.03", C7[1:6]), PV("30.44", C7[2:7])]),
        _S(["Put 6.058 on a chart.", "× 10 three times: move the counters 1 column each time.", "60.58, 605.8, 6,058."], ["Draw the chain with each number in a box."],
           "“× 10 × 10 × 10 is × 1,000: 3 places.”", [PV("6.058", C7), PV("6058", C7)]),
        _S(["Make 14.3 two times with counters: 28.6.", "Move each counter 2 columns left: 2,860.", "Put 28.600 on a chart: it is still 28.6."],
           ["Estimate on a number line: 14 × 200 is about 2,800."], "“Zeros after the point do not move the digits.”", [PV("28.6", C7[:5]), PV("2860", C7[:5])]),
        _S(["Check each with counters on a chart.", "0.4 × 100: 4 tenths move 2 columns: 4 tens = 40, not 4."], ["Write each answer under the equation: 25, 40, 1,200."],
           "“Count the places, then check.”", [PV("2.5", C7[1:5]), PV("0.4", C7[1:5]), PV("1.2", C7[:5])]),
    ],
    "exit": [MS("4.7", "100", "470", C7[1:5]), MS("0.629", "1,000", "629", C7[1:7], "“The digits 6, 2, 9 stay the same. They move 3 places.”")],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Think 7 × 4 = 28.", "Double it: 56.", "Write 56."],
        point="7 groups of 8 is double 7 groups of 4.", ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 7.",
        watch="Writing 54 or 48. Response: “7 fours is 28. Double it.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}],
        support=_S(["Make 7 rows of 8 counters.", "Split each row into 4 and 4: 28 and 28."], ["Draw a 7 by 8 array split down the middle."], "“7 × 8 = double 7 × 4.”", [{"k": "array", "rows": 7, "cols": 8}])),
    _gd(intro="In this box we find how long from 7:45 to 8:30.", steps=["7:45 to 8:00: 15 minutes.", "8:00 to 8:30: 30 minutes.", "15 + 30 = 45 minutes."],
        point="Jump to the next hour first, then on to the end time.", ell="Frame: “From 7:45 to 8:30 is ___ minutes.”", tier2="Time number line with 8:00 marked.",
        watch="Writing 85 (830 − 745). Response: “An hour has 60 minutes. Jump to 8:00 first.”", tools=[{"k": "clock", "time": "7:45", "to": "8:30"}],
        support=_S(["Set a clock to 7:45.", "Turn the minute hand to 8:00: 15 minutes.", "Turn on to 8:30: 30 more."], ["Time number line: 7:45, 8:00, 8:30. Jumps 15 and 30."],
                   "“15 minutes and 30 minutes is 45 minutes.”", [{"k": "clock", "time": "7:45", "to": "8:30"}])),
    _gd(intro="In this box we subtract 2,875 from 6,203.", steps=["Ones: 3 − 5. 0 tens: exchange 1 hundred, then 1 ten. 13 − 5 = 8.", "Tens: 9 − 7 = 2.", "Hundreds: 1 − 8: exchange 1 thousand. 11 − 8 = 3.", "Thousands: 5 − 2 = 3. Write 3,328."],
        point="When a place does not have enough, we exchange 1 from the next place.", ell="Frame: “6,203 minus 2,875 is ___.”", tier2="Place value counters on a chart.",
        watch="Writing 4,672 (smaller digit from bigger). Response: “3 − 5: do we have enough ones? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": "6,203", "b": "2,875"}, PV("6203", C7[:4])],
        support=_S(["Show 6,203 with place value counters.", "Exchange where a place does not have enough.", "Take away 2,875 one place at a time."],
                   ["Number line: 2,875 to 3,000 (125), to 6,000 (3,000), to 6,203 (203)."], "“125 + 3,000 + 203 = 3,328.”",
                   [PV("6203", C7[:4]), {"k": "numberline", "from": 2800, "to": 6300, "step": 100, "labels": [2875, 3000, 6000, 6203], "jumps": [[2875, 3000, "+ 125"], [3000, 6000, "+ 3,000"], [6000, 6203, "+ 203"]]}])),
    _gd(intro="In this box we find the perimeter of a 9 cm by 4 cm rectangle.", steps=["9 + 4 = 13.", "Double it: 26.", "Write 26 cm."],
        point="The perimeter is the distance all the way around: 2 lengths and 2 widths.", ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the rectangle on squared paper.",
        watch="Writing 36 (area) or 13. Response: “Go all the way around: 4 sides.”", tools=[{"k": "grid", "cols": 11, "rows": 6}],
        support=_S(["Make the rectangle with 2 straws of 9 cm and 2 of 4 cm.", "Lay them in a line and measure: 26 cm."], ["Draw the rectangle and label 9, 4, 9, 4."],
                   "“9 + 4 + 9 + 4 = 26.”", [{"k": "grid", "cols": 11, "rows": 6}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 26}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvslide pvchart decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "clock", "time": "7:45", "to": "8:30"}, {"k": "timeline", "start": "7:45", "end": "8:30", "ticks": 5}],
        [{"k": "column", "op": "-", "a": "6,203", "b": "2,875"}, {"k": "pvchart", "digits": "6203", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 6203, "b": 2875, "op": "-"}],
        [{"k": "grid", "cols": 11, "rows": 6}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 26}, {"k": "array", "rows": 6, "cols": 11, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "pvslide", "n": "32", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "32", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "32"}],
        [{"k": "pvchart", "digits": "2.41", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 41}, {"k": "numberline", "from": 2.4, "to": 2.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [2.41]}],
        [{"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}, {"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [0.3]}],
    ],
    "ido": [
        [{"k": "pvslide", "n": "0.3", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": "0.3", "cols": ["T", "O", "t"]}, {"k": "decimalgrid", "grid": 100, "shaded": 30}],
        [{"k": "pvslide", "n": "3.12", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "3.12", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 3.1, "to": 3.2, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [3.12]}],
        [{"k": "pvslide", "n": "3.12", "op": "×", "by": 1000, "steps": True}, {"k": "pvchart", "digits": "3.12", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 3.1, "to": 3.2, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [3.12]}],
    ],
    "wedo": [
        [{"k": "pvslide", "n": "2.3", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "2.3", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.3]}],
        [{"k": "pvslide", "n": "4.4", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": "4.4", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.4]}],
        [{"k": "pvchart", "digits": "8.4", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [8.4]}, {"k": "base10", "a": "8.4", "op": "show", "whole": "flat"}],
        [{"k": "pvslide", "n": "7.2", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": "7.2", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [7.2]}],
    ],
    "youdo": [
        [{"k": "pvslide", "n": "5.7", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": "5.7", "cols": ["T", "O", "t"]}, {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [5.7]}],
        [{"k": "pvslide", "n": "3.6", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "3.6", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.6]}],
        [{"k": "pvslide", "n": "0.86", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "0.86", "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 86}],
        [{"k": "pvslide", "n": "26.53", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": "26.53", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 26.5, "to": 26.6, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [26.53]}],
        [{"k": "pvslide", "n": "1.03", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "1.03", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 1.0, "to": 1.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [1.03]}],
        [{"k": "pvslide", "n": "6.058", "op": "×", "by": 1000, "steps": True}, {"k": "pvchart", "digits": "6.058", "cols": ["Th", "H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 6.05, "to": 6.06, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [6.058]}],
        [{"k": "pvchart", "digits": "28.6", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 28, "to": 29, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [28.6]}],
        [{"k": "pvslide", "n": "2.5", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": "0.4", "cols": ["H", "T", "O", "t"]}, {"k": "decimalgrid", "grid": 100, "shaded": 40}],
    ],
    "exit": [
        [{"k": "pvslide", "n": "4.7", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": "4.7", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.7]}],
        [{"k": "pvslide", "n": "0.629", "op": "×", "by": 1000, "steps": True}, {"k": "pvchart", "digits": "0.629", "cols": ["Th", "H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 0.62, "to": 0.63, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.629]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8}),
        ({"k": "clock", "time": "7:45", "to": "8:30"}, {"k": "timeline", "start": "7:45", "end": "8:30", "ticks": 5}),
        ({"k": "pvchart", "digits": "6203", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2800, "to": 6300, "step": 100, "labels": [2875, 3000, 6000, 6203], "jumps": [[2875, 3000, "+ 125"], [3000, 6000, "+ 3,000"], [6000, 6203, "+ 203"]]}),
        ({"k": "areatiles", "cols": 11, "rows": 6}, {"k": "grid", "cols": 11, "rows": 6}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "32", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "3200", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "2.41", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 41}),
        ({"k": "barmodel", "mode": "equal", "groups": 10, "each": 0.3, "total": "?", "answer": 3}, {"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "0.3", "cols": ["T", "O", "t"]}, {"k": "decimalgrid", "grid": 100, "shaded": 30}),
        ({"k": "pvchart", "digits": "3.12", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 3.1, "to": 3.2, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [3.12]}),
        ({"k": "pvchart", "digits": "3.12", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 3.1, "to": 3.2, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [3.12]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "2.3", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.3]}),
        ({"k": "pvchart", "digits": "4.4", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.4]}),
        ({"k": "pvchart", "digits": "8.4", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [8.4]}),
        ({"k": "pvchart", "digits": "720", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [720]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "5.7", "cols": ["T", "O", "t"]}, {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [5.7]}),
        ({"k": "pvchart", "digits": "3.6", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.6]}),
        ({"k": "pvchart", "digits": "0.86", "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 86}),
        ({"k": "pvchart", "digits": "26.53", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 26.5, "to": 26.6, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [26.53]}),
        ({"k": "pvchart", "digits": "5.5", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 1.0, "to": 1.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [1.03]}),
        ({"k": "pvchart", "digits": "6.058", "cols": ["Th", "H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 6.05, "to": 6.06, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [6.058]}),
        ({"k": "pvchart", "digits": "28.6", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 28, "to": 29, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [28.6]}),
        ({"k": "pvchart", "digits": "2.5", "cols": ["H", "T", "O", "t"]}, {"k": "decimalgrid", "grid": 100, "shaded": 40}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "4.7", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.7]}),
        ({"k": "pvchart", "digits": "0.629", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 0.62, "to": 0.63, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.629]}),
    ],
})
