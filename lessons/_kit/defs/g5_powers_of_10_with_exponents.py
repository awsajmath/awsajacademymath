"""G5 · Multiply and divide decimals by powers of 10 written with exponents (custom CCSS lesson #51, 5.NBT.A.2).
No White Rose step exists. Written from the standard (explain patterns in the number of zeros of the product
and in the placement of the decimal point when multiplying or dividing by a power of 10; use whole-number
exponents to denote powers of 10), its Essential Element, and the idea of the MW4K sheets the site lists
('Finding the product without actual multiplication', expanded exponential form), reworded and redrawn.
Pictures: a powers of 10 table (10¹, 10², 10³), equations with raised exponents, and place value charts where
the digits move left (×) or right (÷) as many places as the exponent. Exponents use the raised characters
¹ ² ³ so they show the same on the slides and the sheet."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w07_g5 import pv_shift, pow_table, ex_lines
import svg

P = lambda e: ("^", e)          # a raised exponent in ex_lines
Q = ("^", None)                 # a raised empty box

L = dict(
    id="G5_Powers_of_10_with_exponents", warm_h=30, check_h=44,
    tools=["pvchart", "counters", "grid"],
    grade="Grade 5",
    title="Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern",
    ican="I can multiply and divide by 10¹, 10² and 10³ and explain the pattern: the exponent tells how many places the digits move.",
    ccss="5.NBT.A.2",
    wrm="Custom CCSS lesson · #51",
    warm_domains=["Fractions", "Data", "Time", "Measurement"],
    warm=[
        dict(low=dict(q=f'Write as a mixed number.<p class="big">7/4 = {BOX}</p>', a="1¾", slide="Write as a mixed number: 7/4 = ___"),
             high=dict(q=f'Write as a mixed number.<p class="big">23/5 = {BOX}</p>', a="4⅗", slide="Write as a mixed number: 23/5 = ___")),
        dict(low=dict(q=f'Temperatures: Sunday 31 °C, Monday 34 °C, Tuesday 29 °C. Highest − lowest = ?<p class="frame">{SBOX} °C</p>', a="5 °C (34 − 29)", slide="Temperatures: Sunday 31 °C, Monday 34 °C, Tuesday 29 °C. Highest − lowest = ___ °C"),
             high=dict(q=f'Temperatures: 28 °C, 33 °C, 35 °C, 30 °C, 26 °C. Highest − lowest = ?<p class="frame">{SBOX} °C</p>', a="9 °C (35 − 26)", slide="Temperatures: 28 °C, 33 °C, 35 °C, 30 °C, 26 °C. Highest − lowest = ___ °C")),
        dict(low=dict(q=f'School ends at 2:30 p.m. It is 1:45 p.m. How many minutes until school ends?<p class="frame">{SBOX} minutes</p>', a="45 minutes", slide="School ends at 2:30 p.m. It is 1:45 p.m. How many minutes until school ends?"),
             high=dict(q=f'A bus trip starts at 10:50 p.m. and ends at 3:05 a.m. How long is it?<p class="frame">{SBOX} hours {SBOX} minutes</p>', a="4 hours 15 minutes", slide="A bus trip starts at 10:50 p.m. and ends at 3:05 a.m. How long is it?")),
        dict(low=dict(q=f'A square has a perimeter of 28 cm. How long is one side?<p class="frame">{SBOX} cm</p>', a="7 cm", slide="A square has a perimeter of 28 cm. How long is one side?"),
             high=dict(q=f'A rectangle has an area of 54 m². It is 9 m long. How wide is it?<p class="frame">{SBOX} m</p>', a="6 m", slide="A rectangle has an area of 54 m². It is 9 m long. How wide is it?")),
    ],
    prereq=[
        dict(q=f'<p class="big">10 × 10 × 10 = {BOX}</p>', a="1,000", slide="10 × 10 × 10 = ___"),
        dict(q=f'<p class="big">3.9 × 100 = {BOX}</p>', a="390", slide="3.9 × 100 = ___"),
        dict(q=f'<p class="big">7.3 ÷ 10 = {BOX}</p>', a="0.73", slide="7.3 ÷ 10 = ___"),
    ],
    intro=dict(
        vocab=[("power of 10", "10, 100, 1,000: 10s multiplied together"), ("exponent", "the small raised number: how many 10s"),
               ("pattern", "something that happens every time")],
        svg=pow_table([(("10", "1"), "10", "10"), (("10", "2"), "10 × 10", "100"), (("10", "3"), "10 × 10 × 10", "1,000")]),
        rule="10² = 10 × 10 = 100. The exponent tells how many zeros, and how many places the digits move: left for ×, right for ÷. The decimal point stays still.",
        stem="× 10³ means × ___, so the digits move ___ places to the ___.",
    ),
    ido=[
        dict(prompt="Work out 6 × 10¹, 6 × 10² and 6 × 10³. Count the zeros. What is the pattern?",
             svg=ex_lines(["6 × 10", P("1"), "=", None], ["6 × 10", P("2"), "=", None], ["6 × 10", P("3"), "=", None]),
             work=S("The exponent is the number of □."), a="60, 600, 6,000. The exponent is the number of zeros.",
             notes="SAY: “10¹ is 10. 10² is 10 × 10 = 100. 10³ is 10 × 10 × 10 = 1,000.” Write 60, 600, 6,000. Point: “Exponent 1: one zero. Exponent 2: two zeros. Exponent 3: three zeros.” “The 6 moves 1, 2, 3 places to the left.”"),
        dict(prompt="Work out 4.6 × 10². How many places do the digits move?",
             svg=pv_shift("4.6", 2, op="× 10²", show=False),
             work=S("4.6 × 10² = 4.6 × □ = □"), a="4.6 × 100 = 460",
             notes="THINK ALOUD: “10² = 100. Exponent 2: the digits move 2 places to the left.” Trace the arrows: 4 ones → 4 hundreds, 6 tenths → 6 tens. “The ones are empty: 0 holds the place. 460.” “Not 4.600: the digits move.”"),
        dict(prompt="Work out 52 ÷ 10³. Which columns need a 0?",
             svg=pv_shift("52", -3, op="÷ 10³", show=False),
             work=S("52 ÷ 10³ = 52 ÷ □ = □"), a="52 ÷ 1,000 = 0.052",
             notes="SAY: “10³ = 1,000. Exponent 3: the digits move 3 places to the right.” 5 tens → 5 hundredths. 2 ones → 2 thousandths. ASK: “What holds the ones and the tenths?” Zeros. 0.052. “The point stays still. The digits move past it.”"),
    ],
    wedo=[
        dict(prompt="Write each number as a power of 10.",
             svg=ex_lines(["100 = 10", Q], ["1,000 = 10", Q], ["10 = 10", Q]),
             a="10², 10³, 10¹",
             notes="ASK: “How many 10s multiply to make 100?” Two: 10². Partners count the zeros: “1,000 has 3 zeros: 10³.” “10 is 10¹.”"),
        dict(prompt="Complete. Explain the pattern.",
             svg=ex_lines(["7.25 × 10", P("1"), "=", None], ["7.25 × 10", P("2"), "=", None], ["7.25 × 10", P("3"), "=", None]),
             work=lines(1), a="72.5, 725, 7,250. Each time the exponent goes up by 1, the digits move 1 more place left.",
             notes="ASK: “Exponent 1: how many places?” 1. 72.5. Then 725, then 7,250. Cold call: “What happens to the point each time?” It stays still; the digits move past it."),
        dict(prompt="Draw the arrows. Work out 380 ÷ 10².",
             svg=pv_shift("380", -2, op="÷ 10²", show=False, arrows=False),
             work=S("380 ÷ 10² = □"), a="3.8",
             notes="ASK: “10² is?” 100. “Which way, and how many places?” Right, 2. Partners draw arrows from the 3 and the 8. “The gray 0 only held a place.” 3.8."),
        dict(prompt="Complete. Explain the pattern.",
             svg=ex_lines(["450 ÷ 10", P("1"), "=", None], ["450 ÷ 10", P("2"), "=", None], ["450 ÷ 10", P("3"), "=", None]),
             work=lines(1), a="45, 4.5, 0.45. Each time the exponent goes up by 1, the digits move 1 more place right.",
             notes="ASK: “What stays the same?” The digits 4 and 5. “What changes?” They move 1 more place right each time. Stem: “÷ 10³ means ÷ 1,000, so the digits move 3 places to the right.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.",
             svg=ex_lines(["10", P("2"), "=", None], ["10", P("3"), "=", None], ["10 × 10 × 10 = 10", Q]),
             a="100, 1,000, 10³"),
        dict(stars=1, prompt="Follow the arrows. 3.4 × 10² = ?",
             svg=pv_shift("3.4", 2, op="× 10²", show=False),
             work=S("3.4 × 10² = □"), a="340"),
        dict(stars=1, prompt="Draw the arrows. 68 ÷ 10¹ = ?",
             svg=pv_shift("68", -1, op="÷ 10¹", show=False, arrows=False),
             work=S("68 ÷ 10¹ = □"), a="6.8"),
        dict(stars=2, prompt="Complete.",
             svg=ex_lines(["0.75 × 10", P("3"), "=", None], ["9.1 ÷ 10", P("2"), "=", None], ["2.06 × 10", P("1"), "=", None]),
             a="750, 0.091, 20.6"),
        dict(stars=2, prompt="Write the missing exponents.",
             svg=ex_lines(["2.5 × 10", Q, "= 2,500"], ["47 ÷ 10", Q, "= 0.47"], ["0.08 × 10", Q, "= 0.8"]),
             a="3, 2, 1"),
        dict(stars=2, prompt="Work out A, B and C. Then order them from smallest to greatest.",
             svg=ex_lines(["A: 6.5 × 10", P("2"), "=", None], ["B: 6,500 ÷ 10", P("2"), "=", None], ["C: 0.65 × 10", P("1"), "=", None]),
             work=S("Order: □ &nbsp; □ &nbsp; □"), a="Order: C, B, A. C = 6.5, B = 65, A = 650."),
        dict(stars=3, prompt="Joud says: “5.6 × 10² = 5.600. 10² has 2 zeros, so I write 2 zeros.” Is Joud correct? Explain.",
             svg=svg.speech("Joud", "5.6 × 10² = 5.600", 230),
             work=yes_no() + f'<p class="frame">5.6 × 10² = {SBOX}</p>' + lines(1),
             a="No. 10² = 100, so the digits move 2 places left: 560. 5.600 has the same value as 5.6."),
        dict(stars=3, prompt="A box holds 10³ paper clips. The paper clips have a mass of 640 g in all. What is the mass of 1 paper clip?",
             work=S("640 ÷ 10³ = □ g"), a="640 ÷ 1,000 = 0.64 g"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 6.3 × 10².",
             work=S("6.3 × 10² = □"), a="630"),
        dict(wide=True, prompt="Work out 45 ÷ 10³. How many places did the digits move? Which way?",
             work=S("45 ÷ 10³ = □", "The digits moved □ places to the □.") , a="0.045. 3 places to the right."),
    ],
)

# ---------- Awsaj custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NBT.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A power of 10 can be written with an exponent (10¹ = 10, 10² = 100, 10³ = 1,000); the exponent tells how many zeros the power has and how many places the digits move: left for ×, right for ÷. “× 10³ means × 1,000, so the digits move 3 places to the left.”</p>
<div class="dnm"><b>Do not miss:</b> 10² is 10 × 10 = 100, not 10 × 2 = 20. With decimals the digits move; the decimal point stays still (5.6 × 10² = 560, not 5.600).</div>
<h4>Key model</h4><p>Powers of 10 table → place value chart with arrows, one place per 1 in the exponent.</p>
<h4>Avoid</h4><p>“Add zeros” and “move the decimal point”: they fail for decimals. Exponents of zero and negative exponents (not in Grade 5).</p>
<h4>SPED access (Essential Element)</h4><p>EE.5.NBT.2: use the place value chart and counters; × 10 and ÷ 10 (10¹) first; read 10² as “10 times 10”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, data, time, measurement.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 × 10 × 10 = 1,000.</li><li>3.9 × 100 = 390 (digits 2 places left).</li><li>7.3 ÷ 10 = 0.73 (digits 1 place right).</li></ul>
<div class="dnm"><b>Gate:</b> if × and ÷ by 10, 100 and 1,000 are not secure, re-teach them on the chart first. Exponents only add a new way to write 10, 100, 1,000.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>power of 10</b> = 10, 100, 1,000: 10s multiplied together</li><li><b>exponent</b> = the small raised number: how many 10s are multiplied</li><li><b>pattern</b> = something that happens every time</li></ul>
<h4>Teacher words</h4><ul><li>“10 squared is 10 × 10.” “10 cubed is 10 × 10 × 10.”</li><li>“The exponent is 3. How many places?”</li><li>“Does the point move, or do the digits move?”</li></ul>
<h4>Routine</h4><p>Read the power (10² = 100) → say how many places and which way → move the digits → fill empty columns with 0 → explain the pattern.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6 × 10¹, 10², 10³: the number of zeros = the exponent.</li><li>4.6 × 10² = 460: 2 places left.</li><li>52 ÷ 10³ = 0.052: 3 places right.</li></ol>
<h4>Watch for</h4><ul><li><b>10² read as 20:</b> “The exponent says how many 10s multiply: 10 × 10.”</li><li><b>Zeros written after a decimal (4.600):</b> “Did the digits move? Show it on the chart.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A reads the power (“10³ is 1,000”). Partner B says “so the digits move ___ places to the ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Moving the wrong way:</b> “× makes it bigger: left. ÷ makes it smaller: right.”</li><li><b>Pattern stated as “add a zero”:</b> “Say it with places: 1 more place each time.”</li></ul>
<h4>If stuck</h4><p>Rewrite the power as a number first (10² → 100), then use yesterday's chart.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on every desk; the powers table stays on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: 10², 10³ as numbers and × / ÷ on the chart. Leave the ordering and ★★★ until the shift is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6.3 × 10² = 630. Shows: reads the exponent, digits 2 places left.</li><li>45 ÷ 10³ = 0.045, 3 places right. Shows: divides and explains the shift.</li></ul>
<h4>Show call</h4><p>Bilal writes 0.7 × 10³ = 0.7000. “Did the 7 move? Where should it go?” (700)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“10³ means 10 × 10 × 10 = 1,000.” “× 10³ means × 1,000, so the digits move 3 places to the left.”</p><h4>Support</h4><p>Powers of 10 table, place value chart (thousands to thousandths), counters.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Multiply 10s together.", say="“10 × 10 = 100. Then × 10 again.”",
        ell="Frame: “10 times 10 times 10 is ___.”", tier2="Place value chart: move a 1 counter left 3 times.",
        watch="Writing 30 (adding). “Times, not plus: 100, then 1,000.”",
        stuck="Gate: if × and ÷ by 10, 100, 1,000 are weak, re-teach them on the chart first."),
    _gd(point="× 100: 2 places left.", say="“× 100: the digits move 2 places left.”",
        ell="Frame: “3.9 times 100 is ___.”", tier2="Place value chart with counters.",
        watch="Writing 3.900 or 39. “Move both digits 2 places. Fill the ones with 0.”"),
    _gd(point="÷ 10: 1 place right.", say="“÷ 10: the digits move 1 place right.”",
        ell="Frame: “7.3 divided by 10 is ___.”", tier2="Place value chart with counters.",
        watch="Writing 73 (moved left). “Dividing makes it smaller.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="An exponent shows how many 10s are multiplied. 10² = 10 × 10 = 100. It also tells how many places the digits move.",
                       ell="Pre-teach 3 words: power of 10, exponent, pattern. Point to the small raised number. Say “10 squared”, “10 cubed”.",
                       student="“× 10³ means × ___, so the digits move ___ places to the ___.” Choral, partner, alone.",
                       tier2="EE access: keep the powers table on the desk; turn each power into a number first; use counters on the chart.")
for p, g in zip(L["ido"], [
    _gd(point="Exponent = number of zeros: 60, 600, 6,000.", say="“10³ is 10 × 10 × 10 = 1,000.”",
        student="“The exponent is the number of zeros.”",
        steps="1. 10¹ = 10, so 60. 2. 10² = 100, so 600. 3. 10³ = 1,000, so 6,000. 4. Count the zeros.",
        ell="Point to the exponent, then count the zeros aloud.", tier2="Keep the powers table beside the work.",
        watch="Writing 6 × 10² = 120 (6 × 20). “10² is 10 × 10, not 10 × 2.”"),
    _gd(point="× 10²: 2 places left: 460.", say="“10² = 100. Exponent 2: 2 places.”",
        student="“× 10² means × 100, so the digits move 2 places to the left.”",
        steps="1. 10² = 100. 2. Move each digit 2 places left. 3. Ones empty: 0. 4. 460.",
        ell="Frame: “The exponent is 2, so ___ places.”", tier2="Counters: slide 4 ones and 6 tenths.",
        watch="Writing 4.600. “Did the digits move? Follow the arrows.”"),
    _gd(point="÷ 10³: 3 places right: 0.052.", say="“10³ = 1,000. Exponent 3: 3 places right.”",
        student="“÷ 10³ means ÷ 1,000, so the digits move 3 places to the right.”",
        steps="1. 10³ = 1,000. 2. Move each digit 3 places right. 3. Fill the ones and tenths with 0. 4. 0.052.",
        ell="Count the places aloud with a finger: “1, 2, 3.”", tier2="Counters: slide 5 tens and 2 ones.",
        watch="Writing 0.52 (2 places). “Exponent 3: count 3 places.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count the zeros to find the exponent.", say="“How many 10s multiply to make 1,000?”",
        ell="Frame: “1,000 has ___ zeros, so it is 10 to the ___.”", tier2="Powers table on the desk.",
        watch="Writing 10³ or 10¹ for 100. “Count the zeros in 100: 2.”"),
    _gd(point="× pattern: 1 more place left each time.", say="“What happens to the point each time?”",
        ell="Frame: “Each time the exponent goes up by 1, the digits ___.”", tier2="One chart; move the counters again for each line.",
        watch="Writing 7.250 for × 10³. “The digits move 3 places: 7,250.”"),
    _gd(point="÷ 10²: 2 places right: 3.8.", say="“10² is? Which way?”",
        ell="Frame: “The 3 moves to the ___.”", tier2="Counters on a blank chart.",
        watch="Writing 38 (1 place) or 0.38 (3 places). “Exponent 2: count 2 places.”"),
    _gd(point="÷ pattern: 1 more place right each time.", say="“What stays the same? What changes?”",
        ell="Frame: “Each time the exponent goes up by 1, the digits ___.”", tier2="One chart; move the counters again for each line.",
        watch="Writing 0.045 for ÷ 10³. “450: the 4 and the 5 move 3 places: 0.45.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Powers of 10 as numbers, and back.",
        steps="1. 10² = 10 × 10 = 100. 2. 10³ = 10 × 10 × 10 = 1,000. 3. Three 10s: exponent 3.",
        tell="“The exponent says how many 10s multiply.”",
        ell="Frame: “10 squared is ___.”", tier2="Use the powers table.",
        watch="Writing 20 and 30. “10², not 10 × 2.”"),
    _gd(point="Follow the arrows, 2 places left: 340.",
        steps="1. 10² = 100: 2 places. 2. The 3 goes to the hundreds. 3. The 4 goes to the tens. 4. Ones: 0. 5. 340.",
        tell="“Follow each arrow. Fill the empty ones.”",
        ell="Frame: “× 10² means × 100.”", tier2="Counters: slide each one 2 columns.",
        watch="Writing 34. “Fill the ones with 0.”"),
    _gd(point="Draw the arrows, 1 place right: 6.8.",
        steps="1. 10¹ = 10: 1 place right. 2. The 6 goes to the ones. 3. The 8 goes to the tenths. 4. 6.8.",
        tell="“Exponent 1: just 1 place.”",
        ell="Frame: “÷ 10¹ means ÷ 10.”", tier2="Counters: 6 tens and 8 ones.",
        watch="Writing 0.68 (2 places). “The exponent is 1.”"),
    _gd(point="★★ × and ÷ by powers of 10, no chart.",
        steps="1. Read the exponent. 2. × left, ÷ right, that many places. 3. Fill empty columns with 0.",
        tell="“Say the number of places and the way before you write.”",
        ell="Say the stem for each line.", tier2="Place value chart for each line.",
        watch="Writing 0.91 for 9.1 ÷ 10². “Count 2 places: 0.091.”"),
    _gd(point="★★ Missing exponents: count the places moved.",
        steps="1. Compare the digits. 2. Count how many places they moved. 3. That number is the exponent.",
        tell="“The digits are the same. How many places did they move?”",
        ell="Frame: “The digits moved ___ places, so the exponent is ___.”", tier2="Write both numbers on one chart.",
        watch="Writing 1,000 as the exponent. “The exponent is a small number: how many places?”"),
    _gd(point="★★ Work out, then order: C, B, A.",
        steps="1. A: 2 places left: 650. 2. B: 2 places right: 65. 3. C: 1 place left: 6.5. 4. Order the answers.",
        tell="“Work out each one first. Then compare.”",
        ell="Teach “smallest” and “greatest” with hand heights.", tier2="Write each answer on a card and order the cards.",
        watch="Ordering by the starting numbers. “Compare the answers.”"),
    _gd(point="★★★ Joud wrote zeros instead of moving digits: 560.",
        steps="1. 10² = 100. 2. Move the digits 2 places left. 3. 560. 4. 5.600 = 5.6: same value.",
        tell="“Does 5.600 have a different value from 5.6?”",
        ell="Frame: “Joud is not correct because ___.”", tier2="Put 5.6 on a chart and move it.",
        watch="Agreeing with Joud. “Estimate: 5 × 100 = 500.”", reveals="Understands the digits move. Skip if overloaded."),
    _gd(point="★★★ Share 640 g among 10³: 0.64 g.",
        steps="1. 10³ = 1,000 clips. 2. Divide: 640 ÷ 1,000. 3. 3 places right: 0.64 g.",
        tell="“The whole box is 640 g. One clip is a tiny part: divide.”",
        ell="Teach “in all” = the total.", tier2="Rewrite 10³ as 1,000 first.",
        watch="Multiplying (640,000 g). “Is one clip heavier than the box?”", reveals="Uses ÷ 10³ in context. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="6.3 × 10² = 630.", reveals="Reads the exponent and moves the digits 2 places left.",
        ell="Read it aloud: “6.3 times 10 squared.”", tier2="Powers table allowed. No other help.",
        watch="6.300 or 126 (6.3 × 20). Note it: re-teach 10² = 10 × 10."),
    _gd(point="45 ÷ 10³ = 0.045, 3 places right.", reveals="Divides and explains the shift.",
        ell="Read it aloud. Teach “which way” = left or right.", tier2="Allow a place value chart.",
        watch="0.45 or 45,000. Note it: re-teach direction and counting places."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, test formats) ----------
from defs._yb22 import add_intros, add_tools, tf_rows, mc, calc, PV, big_boxes, warm_text, warm_guide, fix_prompts

fix_prompts(L)
EXPL = f'<p class="frame">Each time the exponent goes up by 1, the digits move {BOX} more place to the {BOX}.</p>'
L["wedo"][1]["work"] = EXPL
L["wedo"][3]["work"] = EXPL
L["prereq"][0] = dict(q=f'10 × 10 × 10 = ? Circle.{choices(["30", "100", "1,000"])}', a="1,000",
                      slide="10 × 10 × 10 = ? 30, 100 or 1,000?", guide=L["prereq"][0]["guide"])
L["prereq"][1] = dict(q=f'3.9 × 100 = ? Circle.{choices(["39", "390", "3,900"])}', a="390",
                      slide="3.9 × 100 = ? 39, 390 or 3,900?", guide=L["prereq"][1]["guide"])
L["prereq"][2] = dict(q=f'7.3 ÷ 10 = ? Circle.{choices(["73", "0.73", "0.073"])}', a="0.73",
                      slide="7.3 ÷ 10 = ? 73, 0.73 or 0.073?", guide=L["prereq"][2]["guide"])
# test formats (5.NBT.A.2 test item: × and ÷ by 10¹, 10², 10³ and explain the pattern): multiple choice, true / false
L["youdo"][0] = dict(stars=1, prompt="Which is equal to 10³? Circle it.", work=mc(["30", "100", "1,000", "10,000"]),
                     a="c) 1,000 (10 × 10 × 10)",
                     guide=_gd(point="★ 10³ means 3 tens multiplied: 10 × 10 × 10 = 1,000, not 10 × 3.",
                               steps="1. Read the exponent: 3. 2. Write 10 three times: 10 × 10 × 10. 3. Multiply: 1,000. 4. Circle c.",
                               tell="“Look out: 10³ is not 10 × 3.”",
                               ell="Read the choices aloud. Frame: “10³ means 10 × 10 × 10. It is ___.”",
                               tier2="Use the powers of 10 table from Learn. Point to the row with exponent 3.",
                               watch="Circling 30 (10 × 3). Response: “The exponent tells how many 10s we multiply. Write them out.”"))
L["youdo"][6] = dict(stars=3, wide=True, prompt="Circle True or False for each one.",
                     work=tf_rows("5.82 × 10² = 582", "149.3 ÷ 10¹ = 1,493", "5.82 × 10³ = 5,820"),
                     a="True. False (149.3 ÷ 10¹ = 14.93). True.",
                     guide=_gd(point="★★★ Test each equation: the exponent is the number of places; × goes left, ÷ goes right.",
                               steps="1. Read the exponent. 2. × : move the digits left. ÷ : move them right. 3. Compare with the answer. 4. Circle True or False.",
                               tell="“Check the sign first: × or ÷? Then count the places.”",
                               ell="Teach True = right, False = not right. Frame: “It is false because the digits move ___.”",
                               tier2="Place value chart; check one equation at a time; say the stem for each.",
                               watch="Calling 149.3 ÷ 10¹ = 1,493 true (moved the wrong way). Response: “÷ makes it smaller. Which way do the digits move?”",
                               reveals="Uses the exponent and the sign together, as on the assessment."))
L["student_intro"] = "In this lesson we will multiply and divide by 10¹, 10² and 10³. The exponent tells how many places the digits move."
L["warm4"] = [
    dict(q=calc("9 × 6 ="), a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Write &lt; or &gt;.<p class="big">2.47 {BOX} 2.5</p>', a="&lt;", slide="2.47 ___ 2.5: write < or >.", strand="Compare decimals", when="last week", calc=False),
    dict(q=calc("4,005 − 1,238 ="), a="2,767", slide="4,005 − 1,238 = ___", strand="Subtract", when="last month", calc=True),
    dict(q=f'A square has a perimeter of 28 cm. Find one side.<p class="frame">{BOX} cm</p>', a="7 cm",
         slide="A square has a perimeter of 28 cm. How long is one side?", strand="Measurement", when="last term", calc=False),
]
warm_text(L, "multiply facts (fluency), compare decimals (last week), subtract (last month), perimeter (last term)")
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2 (2.47 and 2.50); grid paper for box 3; draw the square for box 4.")
add_intros(L,
    prereq=["In this problem we multiply 10s together.", "In this problem we multiply a decimal by 100.", "In this problem we divide a decimal by 10."],
    ido=["In this problem we find 6 × 10¹, 10² and 10³ and look for the pattern.", "In this problem we multiply 4.6 by 10².", "In this problem we divide 52 by 10³."],
    wedo=["In this problem we write numbers as powers of 10.", "In this problem we multiply 7.25 by 10¹, 10² and 10³ and explain.",
          "In this problem we draw the arrows for 380 ÷ 10².", "In this problem we divide 450 by 10¹, 10² and 10³ and explain."],
    youdo=["In this problem we choose the number equal to 10³.", "In this problem we follow the arrows for 3.4 × 10².",
           "In this problem we draw the arrows for 68 ÷ 10¹.", "In this problem we multiply and divide by powers of 10.",
           "In this problem we find the missing exponents.", "In this problem we find 3 numbers and order them.",
           "In this problem we check if each equation is true.", "In this problem we share 640 g among 10³ paper clips."],
    exit=["In this problem we multiply 6.3 by 10².", "In this problem we divide 45 by 10³ and explain the move."])
C = ["Th", "H", "T", "O", "t", "h", "th"]
add_tools(L, "prereq", [[{"k": "multchart", "col": 10}], [PV("3.9", C[1:5])], [PV("7.3", C[2:6])]])
add_tools(L, "ido", [[PV("6", C[:4])], [PV("4.6", C[1:5])], [PV("52", C[2:7])]])
add_tools(L, "wedo", [[PV("1000", C[:4])], [PV("7.25", C[:6])], [PV("380", C[1:5])], [PV("450", C[1:6])]])
add_tools(L, "youdo", [[PV("1000", C[:4])], [PV("3.4", C[1:5])], [PV("68", C[2:5])], [PV("0.75", C[1:7])],
                       [PV("2.5", C[:5])], [PV("6.5", C[1:5])], [PV("5.82", C[:6])], [PV("640", C[1:6])]])
add_tools(L, "exit", [[PV("6.3", C[1:5])], [PV("45", C[2:7])]])
big_boxes(L)
# layout fixes
EXPL2 = f'<p class="frame">The exponent goes up by one each time.</p><p class="frame">The digits move one more place to the:</p>{choices(["left", "right"])}'
L["wedo"][1]["work"] = EXPL2
L["wedo"][3]["work"] = EXPL2
L["ido"][0]["wide"] = True
L["youdo"][7]["wide"] = True
L["ido"][0]["multistep"] = False
L["youdo"][7]["multistep"] = False
L["warm"] = []  # replaced by warm4 (the old rows held slash fractions)


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


_W = {1: "10", 2: "100", 3: "1,000"}


def P10(num, op, e, ans, cols):
    """support: num × or ÷ 10^e on a place value chart."""
    way, big = ("left", "bigger") if op == "×" else ("right", "smaller")
    return _sup([f"Put {num} on a place value chart with counters (or digit cards).",
                 f"{op} 10{'¹²³'[e - 1]} = {op} {_W[e]}: every digit becomes {_W[e]} times {big}.",
                 f"Slide each digit card {e} place{'s' if e > 1 else ''} {way}. The decimal point stays still.", f"Read the new number: {ans}."],
                [f"Place value chart with {e} arrow{'s' if e > 1 else ''} {way} for each digit.", "Write a 0 in any empty place before the decimal point."],
                f"“The exponent {e} tells us to multiply or divide by 10 {e} time{'s' if e > 1 else ''}.”",
                [PV(num, cols), PV(ans.replace(",", ""), cols)])


_cards("prereq", [
    _sup(["Take 1 hundred flat: it is 10 tens.", "Take 10 hundred flats: 1,000.", "10 × 10 × 10 = 1,000."], ["Gattegno rows: 10, 100, 1,000."], "“Each × 10 makes it 10 times bigger.”",
         [{"k": "pvchart", "digits": "1000", "cols": C[:4]}, {"k": "multchart", "col": 10}]),
    P10("3.9", "×", 2, "390", C[1:5]), P10("7.3", "÷", 1, "0.73", C[2:6])])
_cards("ido", [_sup(["Put 6 counters in the ones column.", "× 10: move them to the tens: 60. Again: 600. Again: 6,000.", "Count the moves: 1, 2, 3 = the exponent."],
                    ["Place value chart with 6 moving left 1, 2, 3 places."], "“10³ is 3 tens multiplied, so the 6 moves 3 places.”", [PV("6", C[:4]), PV("6000", C[:4])]),
               P10("4.6", "×", 2, "460", C[1:5]), P10("52", "÷", 3, "0.052", C[2:7])])
_cards("wedo", [_sup(["Make 100 with 10 rods of 10: 10 × 10 = 10².", "Make 1,000 with 10 flats: 10 × 10 × 10 = 10³.", "10 is just 10¹."],
                     ["Table: 10 = 10¹, 100 = 10², 1,000 = 10³. Count the 10s multiplied."], "“The exponent counts the 10s we multiply.”", [PV("1000", C[:4])]),
                P10("7.25", "×", 3, "7,250", C[:6]), P10("380", "÷", 2, "3.8", C[1:5]), P10("450", "÷", 3, "0.45", C[1:6])])
_cards("youdo", [_sup(["Make 10 × 10 × 10 with base 10: 1 cube, 1 rod (10), 1 flat (100), 1 big cube (1,000).", "10³ = 1,000, not 30."],
                      ["Write 10 three times: 10 × 10 × 10."], "“10³ is 10 × 10 × 10.”", [PV("1000", C[:4])]),
                 P10("3.4", "×", 2, "340", C[1:5]), P10("68", "÷", 1, "6.8", C[2:5]),
                 _sup(["Use digit cards on a chart for each one.", "0.75 × 10³: 3 places left: 750.", "9.1 ÷ 10²: 2 places right: 0.091.", "2.06 × 10¹: 1 place left: 20.6."],
                      ["Chart with arrows for each line."], "“× moves left, ÷ moves right. The exponent says how far.”", [PV("0.75", C[1:7]), PV("9.1", C[2:7]), PV("2.06", C[1:6])]),
                 _sup(["Put 2.5 on a chart. Slide until it shows 2,500: 3 places, so 10³.", "47 to 0.47: 2 places right, 10².", "0.08 to 0.8: 1 place left, 10¹."],
                      ["Draw the arrows; count them."], "“Count the places the digits move. That is the exponent.”", [PV("2.5", C[:5]), PV("47", C[2:6]), PV("0.08", C[2:6])]),
                 _sup(["A: 6.5 × 10²: slide 2 left: 650.", "B: 6,500 ÷ 10²: slide 2 right: 65.", "C: 0.65 × 10¹: slide 1 left: 6.5.", "Order: 6.5, 65, 650."],
                      ["Number line 0 to 700: mark 6.5, 65, 650."], "“Find each number first, then compare.”",
                      [PV("6.5", C[1:5]), {"k": "numberline", "from": 0, "to": 700, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700], "marks": [6.5, 65, 650]}]),
                 _sup(["Check each line with digit cards on a chart.", "5.82 × 10²: 2 left: 582. True.", "149.3 ÷ 10¹: 1 right: 14.93, not 1,493. False.", "5.82 × 10³: 3 left: 5,820. True."],
                      ["Chart with arrows for each line."], "“÷ makes it smaller. The digits move right.”", [PV("5.82", C[:6]), PV("149.3", C[1:6])]),
                 _sup(["1,000 clips share 640 g.", "÷ 10³: slide 640 three places right: 0.640 = 0.64 g.", "Check: 0.64 × 1,000 = 640."],
                      ["Bar of 640 g in 1,000 equal parts."], "“Each clip is a tiny share, so the answer is less than 1 g.”", [PV("640", C[1:6]), PV("0.64", C[1:6])])])
_cards("exit", [P10("6.3", "×", 2, "630", C[1:5]), P10("45", "÷", 3, "0.045", C[2:7])])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["9 × 6: 10 × 6 = 60.", "Take away 1 six: 54."], point="9 sixes is 10 sixes take away 1 six.",
        ell="Frame: “9 times 6 is ___.”", tier2="Multiplication chart: row 9, column 6.", watch="Writing 56 or 45.", tools=[{"k": "multchart", "row": 9, "col": 6}],
        support=dict(concrete=["Make 9 rows of 6 counters.", "Count in 6s: 6, 12 ... 54."], visual=["Array 9 by 6."], say="“10 sixes is 60. 1 six less is 54.”",
                     tools=[{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we compare decimals.", steps=["Line up the decimal points: 2.47 and 2.50.", "Ones: 2 and 2. Tenths: 4 and 5.", "4 tenths is less: 2.47 < 2.5."],
        point="We compare the biggest place first; 2.5 has 5 tenths, 2.47 has only 4 tenths.", ell="Frame: “2.47 is less than 2.5.”",
        tier2="Place value chart with both numbers.", watch="Writing > because 47 > 5.", tools=[{"k": "compare", "a": 2.47, "b": 2.5}],
        support=dict(concrete=["Shade 2.47 and 2.5 on decimal grids.", "2.5 covers more: 50 hundredths after the 2 wholes."], visual=["Number line 2.4 to 2.6: mark 2.47 and 2.5."],
                     say="“Same ones. Compare the tenths.”", tools=[{"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.5, 2.6], "marks": [2.47, 2.5]}])),
    _gd(intro="In this box we subtract 4-digit numbers.", steps=["Line up the columns.", "Ones: 5 − 8: exchange from the tens. The tens and hundreds are 0: exchange from the thousands first.", "Then subtract each column: 2,767."],
        point="4,005 is 3 thousands, 9 hundreds, 9 tens and 15 ones after exchanging.", ell="Frame: “4,005 take away 1,238 is ___.”",
        tier2="Count on from 1,238 on a number line.", watch="Writing 3,233 (taking the small digit from the big one).", tools=[{"k": "column", "op": "-", "a": "4,005", "b": "1,238"}],
        support=dict(concrete=["Make 4,005 with place value counters.", "Exchange 1 thousand for 10 hundreds, 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 1,238: 2,767."],
                     visual=["Number line: 1,238 + 2 = 1,240, + 60 = 1,300, + 700 = 2,000, + 2,005 = 4,005. Total jumps 2,767."], say="“Exchange, then take away.”",
                     tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,005"}, {"k": "numberline", "from": 1000, "to": 4100, "step": 100, "labels": [1000, 2000, 3000, 4000], "marks": [1238, 4005]}])),
    _gd(intro="In this box we find a side from the perimeter.", steps=["A square has 4 equal sides.", "28 ÷ 4 = 7.", "One side is 7 cm."], point="The perimeter is 4 equal sides, so we share 28 into 4.",
        ell="Frame: “One side is ___ cm.”", tier2="Draw the square and write ? on each side.", watch="Writing 14 (÷ 2) or 24 (28 − 4).",
        tools=[{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}],
        support=dict(concrete=["Take a 28 cm string.", "Make a square with it: fold it in 4 equal parts.", "Each part is 7 cm."], visual=["Bar of 28 in 4 equal parts."],
                     say="“4 equal sides share the 28 cm.”", tools=[{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}, {"k": "grid", "cols": 9, "rows": 9}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart pvslide multchart numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "row": 9, "col": 6}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "compare", "a": 2.47, "b": 2.5}, {"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.5, 2.6], "marks": [2.47, 2.5]}],
        [{"k": "column", "op": "-", "a": "4,005", "b": "1,238"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,005"}, {"k": "base10", "a": 4005, "b": 1238, "op": "-"}],
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}, {"k": "grid", "cols": 9, "rows": 9}, {"k": "barbuilder", "story": "A square has a perimeter of 28 cm. Find one side. cm", "target": {"mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7, "k": "barmodel"}}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}, {"k": "pvslide", "n": "10", "op": "×", "by": 10, "steps": True}, {"k": "multchart", "col": 10}],
        [{"k": "pvchart", "digits": "3.9", "cols": ["H", "T", "O", "t"]}, {"k": "pvslide", "n": "3.9", "op": "×", "by": 100, "steps": True}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.9]}],
        [{"k": "pvchart", "digits": "7.3", "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": "7.3", "op": "÷", "by": 10, "steps": True}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [7.3]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "6", "cols": ["Th", "H", "T", "O"]}, {"k": "pvslide", "n": "6", "op": "×", "by": 10, "steps": True}, {"k": "multchart", "col": 10, "hit": [6, 10]}],
        [{"k": "pvchart", "digits": "4.6", "cols": ["H", "T", "O", "t"]}, {"k": "pvslide", "n": "4.6", "op": "×", "by": 10, "steps": True}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.6]}],
        [{"k": "pvchart", "digits": "52", "cols": ["T", "O", "t", "h", "th"]}, {"k": "pvslide", "n": "52", "op": "÷", "by": 10, "steps": True}, {"k": "multchart", "col": 10}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1000]}, {"k": "arrowcards", "n": "1000"}],
        [{"k": "pvchart", "digits": "7.25", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 7.2, "to": 7.3, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [7.25]}, {"k": "base10", "a": "7.25", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "380", "cols": ["H", "T", "O", "t"]}, {"k": "pvslide", "n": "380", "op": "÷", "by": 10, "steps": True}, {"k": "multchart", "col": 10}],
        [{"k": "pvchart", "digits": "450", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [450]}, {"k": "arrowcards", "n": "450"}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1000]}, {"k": "arrowcards", "n": "1000"}],
        [{"k": "pvchart", "digits": "3.4", "cols": ["H", "T", "O", "t"]}, {"k": "pvslide", "n": "3.4", "op": "×", "by": 10, "steps": True}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.4]}],
        [{"k": "pvchart", "digits": "68", "cols": ["T", "O", "t"]}, {"k": "pvslide", "n": "68", "op": "÷", "by": 10, "steps": True}, {"k": "multchart", "col": 10}],
        [{"k": "pvchart", "digits": "0.75", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 0.7, "to": 0.8, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.75]}, {"k": "thousandgrid", "shaded": 750}],
        [{"k": "pvchart", "digits": "2.5", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.5]}, {"k": "base10", "a": "2.5", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "6.5", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 0, "to": 700, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700], "marks": [6.5, 65, 650]}, {"k": "base10", "a": "6.5", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "5.82", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "pvslide", "n": "5.82", "op": "×", "by": 10, "steps": True}, {"k": "numberline", "from": 5.8, "to": 5.9, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [5.82]}],
        [{"k": "pvchart", "digits": "640", "cols": ["H", "T", "O", "t", "h"]}, {"k": "pvslide", "n": "640", "op": "÷", "by": 10, "steps": True}, {"k": "multchart", "col": 10}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "6.3", "cols": ["H", "T", "O", "t"]}, {"k": "pvslide", "n": "6.3", "op": "×", "by": 10, "steps": True}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [6.3]}],
        [{"k": "pvchart", "digits": "45", "cols": ["T", "O", "t", "h", "th"]}, {"k": "pvslide", "n": "45", "op": "÷", "by": 10, "steps": True}, {"k": "multchart", "col": 10}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 6}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.5, 2.6], "marks": [2.47, 2.5]}, {"k": "compare", "a": 2.47, "b": 2.5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,005"}, {"k": "numberline", "from": 1000, "to": 4100, "step": 100, "labels": [1000, 2000, 3000, 4000], "marks": [1238, 4005]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}),
    ],
    "prereq": [
        ({"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "3.9", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.9]}),
        ({"k": "pvchart", "digits": "7.3", "cols": ["T", "O", "t", "h"]}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [7.3]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "6", "cols": ["Th", "H", "T", "O"]}, {"k": "multchart", "col": 10, "hit": [6, 10]}),
        ({"k": "pvchart", "digits": "4.6", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.6]}),
        ({"k": "pvchart", "digits": "52", "cols": ["T", "O", "t", "h", "th"]}, {"k": "multchart", "col": 10}),
    ],
    "wedo": [
        ({"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "7.25", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 7.2, "to": 7.3, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [7.25]}),
        ({"k": "pvchart", "digits": "380", "cols": ["H", "T", "O", "t"]}, {"k": "multchart", "col": 10}),
        ({"k": "pvchart", "digits": "450", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [450]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "3.4", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.4]}),
        ({"k": "pvchart", "digits": "68", "cols": ["T", "O", "t"]}, {"k": "multchart", "col": 10}),
        ({"k": "pvchart", "digits": "0.75", "cols": ["H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 0.7, "to": 0.8, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.75]}),
        ({"k": "pvchart", "digits": "2.5", "cols": ["Th", "H", "T", "O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.5]}),
        ({"k": "pvchart", "digits": "6.5", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 0, "to": 700, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700], "marks": [6.5, 65, 650]}),
        ({"k": "pvchart", "digits": "5.82", "cols": ["Th", "H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 5.8, "to": 5.9, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [5.82]}),
        ({"k": "pvchart", "digits": "640", "cols": ["H", "T", "O", "t", "h"]}, {"k": "multchart", "col": 10}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "6.3", "cols": ["H", "T", "O", "t"]}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [6.3]}),
        ({"k": "pvchart", "digits": "45", "cols": ["T", "O", "t", "h", "th"]}, {"k": "multchart", "col": 10}),
    ],
})
