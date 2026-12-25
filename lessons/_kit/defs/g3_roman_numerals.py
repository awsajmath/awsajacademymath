"""G3 · Roman numerals.
Sources: WRM Y4 Autumn Block 1 Step 13 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Not in CCSS K-5 (UK National Curriculum): taught as enrichment.
Pictures are redrawn (defs/_g3_rounding.py): an I V X L C key, letter cards, grouped numerals, function machines,
a Number | Words | Roman numeral table and a Roman numeral clock."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_rounding import roman_key, roman_cards, roman_parts, clock_roman, machine, trio
from defs._g3_place_value import write

ROM = lambda t: f'<span style="font-family:Georgia,serif;font-weight:700">{t}</span>'

L = dict(
    id="G3_Roman_numerals", warm_h=30, check_h=48,
    tools=["hundred", "pvchart", "pv10", "pv1"],
    grade="Grade 3",
    title="Roman numerals",
    ican="I can read and write Roman numerals to 100.",
    ccss="Enrichment (UK curriculum, no CCSS)",
    wrm="WRM Year 4 · Autumn Block 1 · Step 13",
    warm_domains=["Fractions", "Money", "Times", "Shapes"],
    warm=[
        dict(low=dict(q=f'Circle the <b>bigger</b> fraction.{choices(["2/9", "6/9"])}', a="6/9", slide="Which is bigger: 2/9 or 6/9?"),
             high=dict(q=f'<p class="big">3/10 + 4/10 + 2/10 = {SBOX}</p>', a="9/10", slide="3/10 + 4/10 + 2/10 = ___")),
        dict(low=dict(q=f'<p class="big">QR 1 = {SBOX} dirhams</p>', a="100", slide="QR 1 = ___ dirhams"),
             high=dict(q=f'<p class="big">QR 1 = {SBOX} dirhams</p>', a="100", slide="QR 1 = ___ dirhams")),
        dict(low=dict(q=f'<p class="big">4 × 8 = {SBOX}</p>', a="32", slide="4 × 8 = ___"),
             high=dict(q=f'<p class="big">48 ÷ 6 = {SBOX}</p>', a="8", slide="48 ÷ 6 = ___")),
        dict(low=dict(q=f'How many vertices does a hexagon have?<p class="big">{SBOX}</p>', a="6", slide="How many vertices does a hexagon have?"),
             high=dict(q=f'How many corners in all: 2 squares and 1 pentagon?<p class="big">{SBOX}</p>', a="13", slide="How many corners in all: 2 squares and 1 pentagon?")),
    ],
    prereq=[
        dict(q=f'What number is {ROM("IV")}?{choices([4, 6])}', a="4", slide="What number is IV?  4 or 6?"),
        dict(q=f'What number is {ROM("IX")}?{choices([9, 11])}', a="9", slide="What number is IX?  9 or 11?"),
        dict(q=f'Complete.<p class="frame">72 =</p><p class="frame">70 + {BOX}</p>', a="2", slide="72 = 70 + ___"),
    ],
    intro=dict(
        vocab=[("symbol", "a letter: I, V, X, L, C"), ("value", "what it is worth"), ("represents", "stands for")],
        svg=roman_key(),
        rule="Read left to right and add. A smaller value BEFORE a bigger value: subtract (IV = 4, XL = 40, XC = 90).",
        stem="The letter ___ represents ___.",
    ),
    ido=[
        dict(prompt="What number is LXXVI?", svg=roman_parts("LXXVI", [("L", 50), ("X", 10), ("X", 10), ("V", 5), ("I", 1)]),
             work=f'<p class="frame">50 + 10 + 10 + 5 + 1 = {BOX}</p>', a="76",
             notes="SAY: 'Read left to right. L represents 50. X represents 10.' Point to each card and write its value underneath. 'The values get smaller as we go, so we add: 50 + 10 + 10 + 5 + 1 = 76.'"),
        dict(prompt="What number is XLVI?", svg=roman_parts("XLVI", [("XL", "50 − 10"), ("VI", "5 + 1")]),
             work=f'<p class="frame">XL = {BOX} &nbsp; VI = {BOX}</p><p class="frame">XLVI = {BOX}</p>', a="XL = 40 · VI = 6 · XLVI = 46",
             notes="THINK ALOUD: 'X is 10, L is 50. The smaller value comes BEFORE the bigger one, so I subtract: 50 − 10 = 40. VI: the smaller comes after, so I add: 6. 40 + 6 = 46.'"),
        dict(prompt="Write 94 in Roman numerals.", svg=roman_key(),
             work=f'<p class="frame">90 = {BOX} &nbsp; 4 = {BOX}</p><p class="frame">94 = {BOX}</p>', a="90 = XC · 4 = IV · 94 = XCIV",
             notes="SAY: 'Break apart first: 94 = 90 + 4.' '90 is 10 less than 100: X before C, XC.' '4 is 1 less than 5: IV.' Write XCIV. Watch for LXXXXIIII or IC."),
    ],
    wedo=[
        dict(prompt="Write the value of each letter.", svg=roman_key(hide=(1, 5, 10, 50, 100)), work="", a="I = 1 · V = 5 · X = 10 · L = 50 · C = 100",
             notes="Chant together: 'I is 1, V is 5, X is 10, L is 50, C is 100.' Partners test each other: one points, one says the value. Then write."),
        dict(prompt="Complete the table.", svg=trio([(59, "fifty-nine", None), (None, "ninety-five", "XCV")]), work="", a="LIX · 95",
             notes="ASK: '59 = 50 + 9. What is 50?' (L). '9?' (IX). So LIX. For XCV: 'XC is 90, V is 5: 95.' Partners say each number aloud."),
        dict(prompt="What will the new number be?", svg=machine("XLI", "+ 2"), work=f'<p class="frame">41 + 2 = {BOX}</p>', a="XLIII (41 + 2 = 43)",
             notes="ASK: 'What is XLI as a number?' (41). '+ 2?' (43). 'Write 43 in Roman numerals: XL and III.' Check: just add two I's."),
        dict(prompt="Maha says VI + IV = X. Is Maha correct?", svg=roman_cards("VI+IV=X", w=50, h=64, gap=6),
             work=yes_no() + f'<p class="frame">6 + 4 = {BOX}</p>', a="Yes. VI = 6, IV = 4, 6 + 4 = 10 = X.",
             notes="ASK: 'What is VI? IV?' Students say why they are different: 'In VI the I is after, so add. In IV the I is before, so subtract.' 6 + 4 = 10 = X. Maha is correct."),
    ],
    youdo=[
        dict(stars=1, prompt="Write each number in Roman numerals.", work=f'<p class="frame">7 = {BOX}</p><p class="frame">12 = {BOX}</p><p class="frame">23 = {BOX}</p>',
             a="VII · XII · XXIII"),
        dict(stars=1, prompt="Eman lives at this number. What number does Eman live at?", svg=roman_cards("XXIV"), work=f'<p class="frame">Eman lives at number {BOX}</p>', a="24"),
        dict(stars=1, prompt="What number is it?", work=f'<p class="frame">{ROM("LXXI")} = {BOX}</p><p class="frame">{ROM("XVIII")} = {BOX}</p>', a="71 · 18"),
        dict(stars=2, prompt="Write each number in Roman numerals.", work=f'<p class="frame">55 = {BOX}</p><p class="frame">72 = {BOX}</p><p class="frame">41 = {BOX}</p>',
             a="LV · LXXII · XLI"),
        dict(stars=2, wide=True, prompt="Complete the function machines.", svg=write(svg.side_by_side(machine("LXI", "+ 10"), machine("LXXV", "− 1", plus=False), gap=40)),
             work="", a="LXXI (71) · LXXIV (74)"),
        dict(stars=2, prompt="Complete the table.", svg=trio([(26, "twenty-six", None), (None, None, "XIII")]), work="", a="XXVI · 13, thirteen"),
        dict(stars=3, prompt="XXXXVIIII is 49 in Roman numerals. True or false?", work=yes_no().replace("Yes", "True").replace("No", "False") + f'<p class="frame">49 = {BOX}</p>',
             a="False. 49 = 40 + 9 = XL + IX = XLIX."),
        dict(stars=3, prompt="Jassim rolls V and II. Ahmed rolls two other numbers with the same total. What could Ahmed roll?",
             work=f'<p class="frame">{BOX} and {BOX}</p>', a="e.g. VI and I, or IV and III (the total is 7, VII)"),
    ],
    exit=[
        dict(prompt="Write 64 and 99 in Roman numerals.", work=f'<p class="frame">64 = {BOX}</p><p class="frame">99 = {BOX}</p>', a="LXIV · XCIX"),
        dict(prompt="What number is XCVII? How do you know?", work=f'<p class="frame">XC = {BOX} &nbsp; VII = {BOX}</p><p class="frame">XCVII = {BOX}</p>',
             a="XC = 90 · VII = 7 · XCVII = 97"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 13 · Roman numerals"
L["guide_url"] = "https://drive.google.com/file/d/16aZQRpkbAzP81aSfm0b6nDkRXzuGIWH6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Roman numerals build a number from letter values by position: add when a smaller value sits after a larger one, subtract when it sits before: “The letter ___ represents ___. I read left to right and add, unless a smaller value comes first.”</p>
<div class="dnm"><b>Do not miss:</b> value comes from position, not just adding letters. New this step: L = 50 and C = 100.</div>
<h4>Key model</h4><p>The I V X L C reference card, and a hundred square: the tens change, the ones part repeats.</p>
<h4>Avoid</h4><p>Numbers over 100, D and M. Reading IX as “one, ten”.</p>
<h4>CCSS note</h4><p>Not in CCSS K-5. Teach as enrichment, or use the day for extra place value practice.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, money, times, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Roman numerals to XII on a clock.</li><li>4 is IV, not IIII (one before five).</li><li>Break apart into tens and ones: 72 = 70 + 2.</li></ul>
<div class="dnm"><b>Gate:</b> if IV and IX (subtract) are not secure, stop and rebuild them before L and C. XL and XC are the same idea one place up.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>symbol</b> = the letter</li><li><b>value</b> = what it is worth</li><li><b>represents</b> = stands for</li></ul>
<h4>Teacher words</h4><ul><li>“What does each letter represent?”</li><li>“Is the smaller value before or after the larger one?”</li><li>“So do we add or subtract here?”</li><li>“What is the same and different from our number system?”</li></ul>
<h4>Routine</h4><p>Read it, place the cards, say “add or subtract?”, write the number, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recall I to XII and why 4 is IV.</li><li>Teach the five values: add L = 50 and C = 100.</li><li>The rule: after a larger value, add; before a larger value, subtract.</li><li>Convert numeral to number, then number to numeral (tens first, then ones).</li></ol>
<h4>Watch for</h4><ul><li><b>XC = 110:</b> “Smaller before larger, so subtract. 100 − 10 = 90.”</li><li><b>99 as IC:</b> “Tens then ones: 90 = XC, 9 = IX, so XCIX.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Choral chant of the values, then partner A points to a letter and partner B says “The letter ___ represents ___”.</p>
<h4>Watch for</h4><ul><li><b>Mixing up the letters:</b> keep the I V X L C card visible; chant the values.</li><li><b>XXIIXXII for XXII + XXII:</b> “Add the values first: 22 + 22 = 44 = XLIV.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Before or after?” before “How much?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the I V X L C card on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: the five values, the add or subtract rule, convert both ways. Leave the ★★★ dice problem until reading and writing are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>64 = LXIV and 99 = XCIX. Shows: number to numeral, tens then ones.</li><li>XCVII = 97 (XC = 90, VII = 7). Shows: reading by position.</li></ul>
<h4>Show call</h4><p>Display XL and LX. “Same letters: why are these different? Which is greater?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The letter ___ represents ___.”</p><h4>Support</h4><p>The I V X L C card on every table and a hundred square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have real coins and shape cards.")
for p, g in zip(L["prereq"], [
    _gd(point="4 is IV: one before five, so 5 − 1.", say="“Why is 4 written IV?”", ell="Teach “before” and “after” with two cards and a gesture.", tier2="Show a Roman numeral clock: find IV.",
        watch="Choosing 6. Response: “The I is before the V. One before five is 4.”",
        stuck="Gate: if IV and IX are not secure, rebuild them before L and C."),
    _gd(point="9 is IX: one before ten.", say="“One before ten is…?”", ell="Frame: “I is before X, so I subtract.”", tier2="Use the clock: IX is next to X.",
        watch="Choosing 11. Response: “XI would be 11. The I is after.”"),
    _gd(point="Break apart into tens and ones: 72 = 70 + 2.", say="“72 is 7 tens and 2 ones. 70 + ___?”", ell="Frame: “72 = ___ tens and ___ ones.”", tier2="Build 72 with tens and ones in a place value chart.",
        watch="Writing 72 or 7. Response: “70 is the tens. What is left in the ones?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Five symbols, I V X L C. Read left to right and add, unless a smaller value comes first, then subtract.",
                       ell="Pre-teach 3 words: symbol, value, represents. Students chant the card: “I represents 1 …”.",
                       student="“The letter ___ represents ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model with letter cards laid left to right. Reduce load: ones first (IV, VI, IX), then tens (XL, LX, XC), then combine.")
for p, g in zip(L["ido"], [
    _gd(point="Values getting smaller: add. LXXVI = 50 + 10 + 10 + 5 + 1 = 76.", say="“L represents 50. The values get smaller, so I add.”",
        steps="1. Write the value under each letter. 2. Before or after a bigger one? 3. Add. 4. Write the number.", student="“The letter L represents 50.”",
        ell="Point to each card, then its value on the key.", tier2="Give letter cards with the value on the back.", watch="Writing 50101051. Response: “Add the values.”"),
    _gd(point="A smaller value before a bigger one: subtract. XL = 40, so XLVI = 46.", say="“X is before L, so subtract: 50 − 10 = 40.”", student="“It comes before, so I subtract.”",
        ell="Gesture: point backward for “before”.", tier2="Group the letters: XL | VI.", watch="Adding (XL = 60). Response: “Is the smaller value before or after?”"),
    _gd(point="Number to numeral: break apart, tens first, then ones. 94 = XC + IV.", say="“90 = XC. 4 = IV. 94 = XCIV.”", ell="Frame: “___ = ___ + ___.”",
        tier2="Write 90 and 4 on separate cards first.", watch="IC or LXXXXIIII. Response: “Tens then ones: 90 is XC.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Know the five values.", say="“I is 1, V is 5, X is 10, L is 50, C is 100.”", ell="Choral chant, then partners quiz each other.", tier2="Give a hand gesture for each: I one finger, V a hand.",
        watch="Mixing L and C. Response: “C for century: 100 years.”"),
    _gd(point="Convert both ways: 59 = LIX, XCV = 95.", say="“59 = 50 + 9.”", ell="Read the words aloud together.", tier2="Break apart first on a whiteboard.",
        watch="59 as LVIIII. Response: “9 is IX.”"),
    _gd(point="Function machine: change to a number, do the sum, change back.", say="“XLI is 41. 41 + 2 = 43.”", ell="Frame: “___ + 2 = ___.”", tier2="Write the number under the Roman numeral first.",
        watch="Writing XLI2. Response: “Make the number first.”"),
    _gd(point="VI and IV use the same letters but different values.", say="“In VI the I is after: add. In IV it is before: subtract.”", student="“VI is 6 and IV is 4. 6 + 4 = 10, so Maha is right.”",
        ell="Frame: “Maha is ___ because ___.”", tier2="Place letter cards and turn them over to show values.", watch="Thinking VI and IV are both 6. Response: “Before or after?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Small numbers to Roman numerals.", steps="1. Break apart: 23 = 20 + 3. 2. 20 = XX, 3 = III. 3. Write them together: XXIII.",
        tell="“Tens first, then ones.”", ell="Say the number, then the letters.", tier2="Use the key card.", watch="IIIIIII for 7. Response: “5 is V. 7 = V and II.”"),
    _gd(point="Read a numeral: XXIV = 24.", steps="1. XX = 20. 2. IV = 4 (I before V). 3. 20 + 4 = 24.", tell="“Look for a small letter before a big one.”",
        ell="Frame: “Eman lives at number ___.”", tier2="Group the cards: XX | IV.", watch="Answering 26. Response: “I is before V, so subtract.”"),
    _gd(point="Read numerals by adding values.", steps="1. Write the value under each letter. 2. All after? Add. 3. Write the number.", tell="“Values that go down: add them.”",
        ell="Point to each letter and say its value.", tier2="Cover all but one letter at a time.", watch="Reading LXXI as 61 (missing an X). Response: “Count the X's: 2.”"),
    _gd(point="★★ Number to numeral, including 40s.", steps="1. Break apart. 2. Write the tens: 50 = L, 70 = LXX, 40 = XL. 3. Write the ones. 4. Join.",
        tell="“40 is 10 less than 50: XL.”", ell="Frame: “___ = ___ and ___.”", tier2="Break apart on the whiteboard first.", watch="XXXXI for 41. Response: “Never 4 of the same letter.”"),
    _gd(point="★★ Machines: +10 adds an X, −1 changes the ones.", steps="1. Change to a number. 2. Do the sum. 3. Change back to Roman numerals.",
        tell="“LXXV − 1 is 74. 4 is IV.”", ell="Read each machine aloud.", tier2="Write the number above each Roman numeral.", watch="LXXVI for LXXV − 1. Response: “Minus means less.”"),
    _gd(point="★★ The same number three ways.", steps="1. Read the number you are given. 2. Write it in words. 3. Write it in Roman numerals.", tell="“All three boxes in a row show the same number.”",
        ell="Read the words aloud with a partner.", tier2="Do the number column first.", watch="XIII read as 3. Response: “X is 10. 10 + 3.”"),
    _gd(point="★★★ False: 49 is XLIX, never 4 of a letter.", steps="1. 49 = 40 + 9. 2. 40 = XL, 9 = IX. 3. XLIX.", tell="“You never write 4 of the same letter.”",
        ell="Frame: “It is false because ___.”", tier2="Break apart 49 on a whiteboard.", watch="Saying true because the letters add to 49. Response: “Roman numerals use subtract for 4 and 9.”",
        reveals="Uses the subtract rule, not just adding."),
    _gd(point="★★★ Same total: V + II = VII, so 7.", steps="1. V + II = 5 + 2 = 7. 2. Find two different dice numbers that make 7. 3. Write them in Roman numerals.",
        tell="“Dice only go up to 6 (VI).”", ell="Frame: “Ahmed rolled ___ and ___.”", tier2="Give a list of I to VI.", watch="Choosing VII and 0. Response: “A die has 1 to 6.”",
        reveals="Converts both ways and reasons. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="64 = LXIV, 99 = XCIX.", ell="Read the numbers aloud.", tier2="Allow the key card.", watch="IC for 99. Response: “Tens then ones: XC and IX.”",
        reveals="Number to numeral, tens then ones."),
    _gd(point="Read by position: XC = 90, VII = 7, so XCVII = 97.", ell="Frame: “XC is ___ because the X is before the C.”", tier2="Allow the key card and letter cards.", watch="Writing 117 (adding XC as 110). Response: “Is the X before or after the C?”",
        reveals="Students who write 117 need the instructional assistant pre-teach tomorrow."),
]): p["guide"] = g

# ---------- Year build upgrade (yb12, 24 Nov rules): spaced 4-box warm-up, student line, Introduce / How to do it /
# Tools on every note, Qatari money. The notes above stay; upgrade() adds the new parts in the _gd format.
# (There is no Roman numeral tool yet: the notes use the place value chart to break apart the number first.)
from lessons import coins_svg
from defs._yb12 import upgrade_all, polygon
from defs._g4_fractions_b import fbars, R as FR_


def _pv(n):
    return [{"k": "pvchart", "cols": ["H", "T", "O"] if n >= 100 else ["T", "O"], "digits": n}]


L["warm"][1] = dict(low=dict(q=f'Find the total.{coins_svg([50, 10, 5])}', a="65 dh", slide="Find the total."),
                    high=dict(q=f'Find the total.{coins_svg([50, 10, 5])}', a="65 dh", slide="Find the total."))
L["warm4"] = [
    dict(q='<p class="big">48 ÷ 6 =</p>', a="8", slide="48 ÷ 6 = ___", strand="Divide", when="fluency", calc=True),
    dict(q=f'Count the vertices.<div class="vis">{polygon(6, r=56)}</div><p class="frame">{BOX} vertices</p>', a="6 vertices (a hexagon)",
         slide="Count the vertices of the shape. ___ vertices", strand="Geometry", when="last term", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 10, 5])}</div><p class="frame">{BOX} dh</p>', a="65 dh",
         slide="Find the total: 50 dh, 10 dh and 5 dh. ___ dh", strand="Money", when="last month", calc=False),
    dict(q=f'Circle the <b>greater</b> fraction.{fbars([FR_(9, 2, lab=(2, 9)), FR_(9, 6, lab=(6, 9))], unit=220, h=40)}', a="6/9",
         slide="Circle the greater fraction: 2/9 or 6/9.", strand="Fractions", when="last week", calc=False),
]
L["warm_domains"] = ["Divide", "Shapes", "Money", "Fractions"]
L["student_intro"] = "In this lesson we will read and write Roman numerals to 100. We add the values, and sometimes we subtract."
L["guide"]["Warm-up"] = "<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: divide, shapes, money, fractions.</p>"
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have counters, shape cards, play coins and fraction strips ready.")
L["learn_guide"] = L["learn_guide"].replace("<h4>Teaching point</h4>", "<h4>Introduce</h4><p>In this part we learn the value of each Roman numeral letter.</p><h4>Teaching point</h4>", 1)
SR = ["Write the value under each letter.", "Smaller before bigger? Subtract that pair.", "Add the values from left to right."]
SW = ["Break apart the number: tens and ones.", "Write the tens in Roman numerals.", "Write the ones in Roman numerals.", "Put them together."]
upgrade_all(L, "prereq", [
    ("In this problem we read IV.", ["I is 1. V is 5.", "I comes before V: subtract.", "5 − 1 = 4."], _pv(4)),
    ("In this problem we read IX.", ["I is 1. X is 10.", "I comes before X: subtract.", "10 − 1 = 9."], _pv(9)),
    ("In this problem we break apart 72.", ["72 is 7 tens and 2 ones.", "7 tens is 70.", "Write 2."], _pv(72)),
])
upgrade_all(L, "ido", [
    ("In this problem we read LXXVI.", SR, _pv(76)),
    ("In this problem we read XLVI. One pair subtracts.", SR, _pv(46)),
    ("In this problem we write 94 in Roman numerals.", SW, _pv(94)),
])
upgrade_all(L, "wedo", [
    ("In this problem we write the value of each letter.", ["Say each letter.", "Say its value: I 1, V 5, X 10, L 50, C 100.", "Write the values."], [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 1, 5, 10, 50, 100]}]),
    ("In this problem we complete the table.", SW, _pv(59) + _pv(95)),
    ("In this problem we use a function machine.", ["Read XLI: 41.", "Add 2: 43.", "Write 43 in Roman numerals: XLIII."], _pv(43)),
    ("In this problem we check Maha. Maha says VI + IV = X.", ["VI is 6. IV is 4.", "6 + 4 = 10.", "X is 10. Maha is correct."], [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4, 6, 10]}]),
])
upgrade_all(L, "youdo", [
    ("In this problem we write 7, 12 and 23 in Roman numerals.", None, _pv(23)),
    ("In this problem we read a door number in Roman numerals.", None, _pv(24)),
    ("In this problem we read LXXI and XVIII.", None, _pv(71)),
    ("In this problem we write 55, 72 and 41 in Roman numerals.", None, _pv(41)),
    ("In this problem we complete 2 function machines.", None, _pv(71) + _pv(74)),
    ("In this problem we complete the table.", None, _pv(26)),
    ("In this problem we check if XXXXVIIII is 49.", None, _pv(49)),
    ("In this problem we find 2 numerals with a total of 7.", None, [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [7]}]),
])
upgrade_all(L, "exit", [
    ("In this problem we write 64 and 99 in Roman numerals.", SW, _pv(64) + _pv(99)),
    ("In this problem we read XCVII.", SR, _pv(97)),
])

# Visual / concrete support card for every problem (27 Nov), appended to each problem's note (after the upgrade).
SP = lambda c, v, say, ideas, tools: dict(concrete=c, visual=v, say=say, ideas=ideas, tools=tools)
VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def RD(numeral, n, ideas="Keep the I V X L C card on the table."):
    """support card: read a numeral with letter cards."""
    return SP([f"Lay out letter cards: {' '.join(numeral)}.", "Turn each card over to show its value: " + ", ".join(f"{c} = {VAL[c]}" for c in numeral) + ".",
               "A smaller card before a bigger card? Put those 2 together and subtract.", f"Add the rest: {n}."],
              ["Write the value under each letter.", "Ring any small-before-big pair.", f"Add: {n}."],
              "“Smaller after bigger: add. Smaller before bigger: subtract.”", ideas, _pv(n))


def WR(n, numeral, ideas="Use place value counters for the tens and ones first."):
    """support card: write a number in Roman numerals."""
    t, o = n // 10 * 10, n % 10
    return SP([f"Build {n} with ten rods and ones: {t} and {o}." if t and o else f"Build {n} with ten rods and ones.", "Find the tens on the Roman numeral card, then the ones.",
               f"Lay the letter cards in order: {numeral}."],
              [f"Write {n} = {t} + {o}." if t and o else f"Write {n}.", "Write the Roman numeral under each part.", "Join them: tens first."],
              "“Tens first, then ones. Never 4 of the same letter.”", ideas, _pv(n))


_SUP = {
    "prereq": [RD("IV", 4, "Find IV on a Roman numeral clock."), RD("IX", 9, "Find IX on a Roman numeral clock."),
               SP(["Build 72 with 7 ten rods and 2 ones.", "Take away the 7 rods (70). Count what is left: 2."], ["Draw a part-whole model: 72, 70 and ___."],
                  "“72 is 7 tens and 2 ones.”", "Use place value arrow cards: 70 and 2.", _pv(72) + [{"k": "partwhole", "whole": 72, "parts": [70, "?"]}])],
    "ido": [RD("LXXVI", 76), RD("XLVI", 46), WR(94, "XC IV")],
    "wedo": [
        SP(["Make 5 cards: I, V, X, L, C.", "Write the value on the back: 1, 5, 10, 50, 100.", "Partners quiz: one points, one says the value."], ["Draw a number line from 0 to 100.", "Write each letter at its value."],
           "“I is 1, V is 5, X is 10, L is 50, C is 100.”", "Gestures: 1 finger for I, a hand for V, crossed arms for X.",
           [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 1, 5, 10, 50, 100], "marks": [1, 5, 10, 50, 100]}]),
        WR(59, "L IX"), RD("XLIII", 43, "Make 41 first, then add 2 I cards."), RD("VI", 6, "Make VI and IV with cards side by side. Then 6 + 4 = 10 = X."),
    ],
    "youdo": [
        WR(23, "XX III", "Do 7 = V and II first."), RD("XXIV", 24), RD("LXXI", 71, "Do XVIII the same way: 10 + 5 + 1 + 1 + 1 = 18."), WR(41, "XL I", "Do 55 = L and V first."),
        RD("LXXI", 71, "Make LXI with cards. Add an X card: LXXI. For LXXV − 1, change V to IV."), WR(26, "XX VI"),
        WR(49, "XL IX", "Show XXXX: 4 of the same letter is not allowed."),
        SP(["Make V and II with cards: 5 + 2 = 7.", "Find 2 dice numbers that make 7: 6 and 1, 4 and 3.", "Write them: VI and I, IV and III."], ["Draw a number line from 0 to 7.", "Jump 5, then 2. Find other jumps to 7."],
           "“A die shows 1 to 6: I to VI.”", "List I to VI on a card first.", [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [7]}]),
    ],
    "exit": [WR(64, "LX IV", "Exit ticket: support only after the student tries alone."), RD("XCVII", 97, "Exit ticket: support only after the student tries alone.")],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] += _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we divide by 6.", steps=["Read 48 ÷ 6.", "Think: 6 × ? = 48.", "6 × 8 = 48: write 8."],
        point="Division is the inverse of multiplication.", ell="Frame: “48 ÷ 6 = ___.”", tier2="Give a multiplication chart, 6s column.",
        watch="Writing 7 or 9. Response: “Count in 6s to 48.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": "?", "answer": 8}],
        support=SP(["Take 48 counters.", "Share them into 6 groups.", "Count 1 group: 8."], ["Draw 6 circles.", "Share 48 dots, 1 at a time."],
                   "“48 shared into 6 equal groups.”", "Start from 5 × 6 = 30, then count on in 6s.", [{"k": "equalgroups", "groups": 6, "each": 8, "total": 48}])),
    _gd(intro="In this box we count vertices.", steps=["A vertex is a corner.", "Touch each corner and count.", "Write 6."],
        point="A vertex is where 2 sides meet. A hexagon has 6.", ell="Frame: “It has ___ vertices.”", tier2="Give a shape card to touch.",
        watch="Counting the same corner twice. Response: “Put a dot on each corner as you count.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["vertices"]}],
        support=SP(["Put a counter on each corner of a hexagon card.", "Count the counters: 6."], ["Dot each corner on the picture.", "Count the dots."],
                   "“A vertex is a corner.”", "Count the sides too: 6 sides, 6 vertices.", [{"k": "shapes2d", "shape": "hexagon", "show": ["vertices", "sides"]}])),
    _gd(intro="In this box we count coins.", steps=["Start with the biggest coin: 50 dh.", "Count on 10: 60 dh.", "Count on 5: 65 dh."],
        point="Count the biggest coin first, then count on.", ell="Frame: “The total is ___ dh.”", tier2="Give play coins.",
        watch="Writing 3 (counting coins). Response: “Count the value, not the number of coins.”", tools=[{"k": "coins", "coins": [50, 10, 5], "grade": "Grade 2"}],
        support=SP(["Put out a 50 dh, a 10 dh and a 5 dh coin.", "Count on: 50, 60, 65."], ["Draw a number line from 50.", "Jump + 10, then + 5."],
                   "“Start with the biggest coin. Count on.”", "Count in 10s and 5s first.", [{"k": "coins", "coins": [50, 10, 5], "grade": "Grade 2"}])),
    _gd(intro="In this box we compare 2 fractions.", steps=["Both are ninths.", "Count the shaded parts: 2 and 6.", "6 ninths is more: circle it."],
        point="Same size parts: more parts is the greater fraction.", ell="Frame: “6 ninths is greater than 2 ninths.”", tier2="Give ninths fraction strips.",
        watch="Circling 2 ninths. Response: “Which bar has more shaded?”", tools=[{"k": "fractionbar", "den": 9, "shaded": 6}, {"k": "fractionbar", "den": 9, "shaded": 2}],
        support=SP(["Take 2 ninths strips.", "Shade 2 on one and 6 on the other.", "Lay them side by side."], ["Look at the 2 bars.", "Which shaded part is longer?"],
                   "“The parts are the same size, so 6 parts is more.”", "Count the shaded parts aloud.", [{"k": "fractionbar", "den": 9, "shaded": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Roman numerals are not in the Common Core (K-8)."
