"""G4 · Find missing numbers.
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 8 teaching slides, worksheet, TA pre-teach,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a part-whole bar for the
fact family, two bars of the same length for 'same total' (one part down, the other up), and two number lines with
a red gap of the same length for 'same difference' (both numbers move the same way). Two-digit numbers first."""
from lessons import SBOX, yes_no, choices, lines, _gd
from defs._g4_problems import S, bar_model
from defs._w10_g4g5 import comp_bars, diff_line

ADD = lambda a, b, c, d, ch: comp_bars([(a, str(a)), (b, str(b))], [(c, str(c)), (d, "?")], changes=ch)
SUB = lambda a, b, c, d, sh, w=480: diff_line(a, b, c, d, labels=(f"{a:,}", f"{b:,}", "?", f"{d:,}"), shift=sh, w=w)

L = dict(
    id="G4_Find_missing_numbers", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "grid", "counters"],
    grade="Grade 4",
    title="Find missing numbers",
    ican="I can find a missing number by seeing how two calculations are related.",
    ccss="4.OA.A.3",
    wrm="WRM Year 5 · Autumn Block 2 · Step 8",
    warm_domains=["Fractions", "Shapes", "Measure", "Place value"],
    warm=[
        dict(low=dict(q=f'Write &lt;, &gt; or =.<p class="big">1/3 ◯ 1/5</p>', a="1/3 > 1/5", slide="Write <, > or =: 1/3 ○ 1/5"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">2/4 ◯ 1/2</p>', a="2/4 = 1/2", slide="Write <, > or =: 2/4 ○ 1/2")),
        dict(low=dict(q=f'A shape has 5 sides. Is it a quadrilateral?{yes_no()}', a="No: a quadrilateral has 4 sides", slide="A shape has 5 sides. Is it a quadrilateral?"),
             high=dict(q=f'Is a square a rhombus?{yes_no()}', a="Yes: it has 4 equal sides", slide="Is a square a rhombus?")),
        dict(low=dict(q=f'A triangle has sides of 5 cm, 7 cm and 8 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="20 cm", slide="A triangle has sides of 5 cm, 7 cm and 8 cm. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle is 13 cm by 6 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="38 cm", slide="A rectangle is 13 cm by 6 cm. Perimeter = ___ cm")),
        dict(low=dict(q=f'<p class="frame">10 more than 1,995 = {SBOX}</p>', a="2,005", slide="10 more than 1,995 = ___"),
             high=dict(q=f'<p class="frame">1,000 less than 12,640 = {SBOX}</p>', a="11,640", slide="1,000 less than 12,640 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="frame">80 + 40 = 120</p><p class="frame">120 − 80 = {SBOX}</p>', a="40", slide="80 + 40 = 120, so 120 − 80 = ___"),
        dict(q=f'{bar_model(["30", "?"], "50", w=300, h=44, fs=24)}<p class="frame">50 − 30 = {SBOX}</p>', a="20",
             slide="Whole 50, part 30. The other part is ___"),
        dict(q=f'<p class="big">1,000 − 473 = {SBOX}</p>', a="527", slide="1,000 − 473 = ___"),
    ],
    intro=dict(
        vocab=[("inverse", "the opposite operation"), ("total", "the answer to an addition"),
               ("difference", "the gap between two numbers")],
        svg=ADD(47, 74, 46, 75, ("− 1", "+ 1")),
        rule="Same total: move the numbers opposite ways. Same difference: move both the same way.",
        stem="___ was subtracted from the first number, so ___ must be added to the second number.",
    ),
    ido=[
        dict(prompt="2,431 + 3,156 = 5,587. Use it to find the missing numbers.",
             svg=bar_model(["2,431", "3,156"], "5,587", w=440, h=48, fs=24),
             work=S("□ + 2,431 = 5,587", "5,587 − 3,156 = □", "5,587 − □ = 3,156"), a="3,156 · 2,431 · 2,431",
             notes="DO: Point to the bar: 'The whole is 5,587. The parts are 2,431 and 3,156.' SAY: 'Part + part = whole. Whole − part = part.' Fill each box by pointing to the bar, not by calculating."),
        dict(prompt="47 + 74 = 46 + □",
             svg=ADD(47, 74, 46, 75, ("− 1", "+ 1")),
             work=S("The missing number is □"), a="75",
             notes="THINK ALOUD: 'Is this a total or a difference? A total.' Point: '47 went down 1 to 46. The bars are the same length, so 74 must go up 1.' SAY: '1 was subtracted from the first number, so 1 must be added to the second number.' 75."),
        dict(wide=True, prompt="68 − 54 = 67 − □",
             svg=SUB(54, 68, 53, 67, "− 1", w=760),
             work=S("The missing number is □"), a="53",
             notes="SAY: 'Subtraction: a difference.' Point to the red gap: '68 went down 1. The gap stays the same, so 54 also goes down 1.' Both arrows move the same way. 53. Check: 14 and 14."),
    ],
    wedo=[
        dict(prompt="47 + 74 = 42 + □", svg=ADD(47, 74, 42, 79, ("− 5", "+ 5")),
             work=S("The missing number is □"), a="79",
             notes="ASK: 'Total or difference?' Total. 'What happened to 47?' −5. Partners say the stem: '5 was subtracted, so 5 must be added.' 79."),
        dict(prompt="98 + 72 = 100 + □", svg=ADD(98, 72, 100, 70, ("+ 2", "− 2")),
             work=S("The missing number is □"), a="70",
             notes="ASK: 'This time the first number went UP 2. So the second number?' Down 2: 70. 'Which is easier: 98 + 72 or 100 + 70?'"),
        dict(prompt="563 − 99 = □ − 100", svg=diff_line(99, 563, 100, 564, labels=("99", "563", "100", "?"), shift="+ 1"),
             work=S("The missing number is □"), a="564",
             notes="ASK: 'Difference: do both numbers move the same way or opposite ways?' Same way. 99 went up 1, so 563 goes up 1: 564. '564 − 100 is easy: 464.'"),
        dict(prompt="Tiny says: “47 + 74 = 46 + 73.” Is Tiny right?",
             svg=comp_bars([(47, "47"), (74, "74")], [(46, "46"), (73, "73")], changes=("− 1", "− 1")),
             work=yes_no() + S("47 + 74 = 46 + □"), a="No. 46 + 73 = 119, not 121. It is 46 + 75.",
             notes="ASK: 'Tiny took 1 from both. Are the bars still the same length?' No: the total is 2 less. 'For a total, move them opposite ways.' 46 + 75."),
    ],
    youdo=[
        dict(stars=1, prompt="36 + 45 = 35 + □", svg=ADD(36, 45, 35, 46, ("− 1", "+ 1")), work=S("The missing number is □"), a="46"),
        dict(stars=1, prompt="53 + 28 = 50 + □", svg=ADD(53, 28, 50, 31, ("− 3", "+ 3")), work=S("The missing number is □"), a="31"),
        dict(stars=1, prompt="75 − 39 = 76 − □", svg=SUB(39, 75, 40, 76, "+ 1"), work=S("The missing number is □"), a="40"),
        dict(stars=2, prompt="105 + 783 = 100 + □", svg=ADD(105, 783, 100, 788, ("− 5", "+ 5")), work=S("The missing number is □"), a="788"),
        dict(stars=2, prompt="2,342 − 676 = 2,542 − □", svg=SUB(676, 2342, 876, 2542, "+ 200"), work=S("The missing number is □"), a="876"),
        dict(stars=2, prompt="9,996 − 5,016 = 10,000 − □", work=S("The missing number is □"), a="5,020"),
        dict(stars=3, prompt="True or false? 5,238 − 199 = 5,237 − 200",
             work=choices(["True", "False"]) + lines(2), a="False. 199 went up 1 but 5,238 went down 1. For the same difference, both go up 1: 5,239 − 200."),
        dict(stars=3, prompt="23 + 48 = 25 + △. What is △?",
             work=S("△ = □") + lines(1), a="△ = 46. 23 went up 2, so 48 goes down 2."),
    ],
    exit=[
        dict(wide=True, prompt="536 + 275 = 540 + □", work=S("The missing number is □"), a="271 (+4 to the first number, so −4 from the second)."),
        dict(wide=True, prompt="3,000 − 513 = 2,999 − □", work=S("The missing number is □"), a="512 (−1 from both numbers)."),
    ],
)

# ---------- Guide D (Y5 Aut B2 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 8 · Find missing numbers"
L["guide_url"] = "https://drive.google.com/file/d/1THVqqhs6r9YnvBW0x9c6HgqZMMoDILzn/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Find a missing number by seeing how the two calculations are related, not by working both out. “___ was subtracted from the first number, so ___ must be added to the second number to keep the total the same.”</p>
<div class="dnm"><b>Do not miss:</b> totals and differences behave in opposite ways. Same total: move the numbers opposite ways. Same difference: move both the same way.</div>
<h4>Key model</h4><p>Bar model for a total (two bars, same length). Number line for a difference (the red gap keeps its length).</p>
<h4>Avoid</h4><p>Working out both full calculations. Moving both numbers in an addition.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, shapes, measure, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Inverse: 80 + 40 = 120, so 120 − 80 = 40.</li><li>Part-whole: whole 50, part 30, other part 20.</li><li>Subtract across zeros: 1,000 − 473 = 527.</li></ul>
<div class="dnm"><b>Gate:</b> if inverse is not secure, students cannot use a fact family. Run the TA Pre-teach first: 40 + 80 = 120, check by subtracting.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inverse</b> = the opposite operation</li><li><b>total</b> = the answer to an addition</li><li><b>difference</b> = the gap between two numbers</li></ul>
<h4>Routine</h4><p>Read it, ask “total or difference?”, draw the bar or line, say what changed, say the stem, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fact family from one fact: whole − part = part.</li><li>Same total: 47 + 74 = 46 + 75.</li><li>Same difference: 68 − 54 = 67 − 53.</li></ol>
<h4>Watch for</h4><ul><li><b>Moves both numbers in an addition:</b> “Are the bars still the same length?”</li><li><b>Moves opposite ways in a subtraction:</b> “Is the red gap the same?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “total” or “difference”. Partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Re-computes both sides:</b> “What changed? Just adjust for that.”</li><li><b>“to / from” confusion:</b> chorus the stem with arrows on the bar.</li></ul>
<h4>If stuck</h4><p>Ask “total or difference?”, then “which way does the other number move?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: the two rules with a bar or line, 2-digit numbers. Leave the 4-digit and ★★★ problems until the 2-digit rules are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>536 + 275 = 540 + 271. Shows: keeps the total the same.</li><li>3,000 − 513 = 2,999 − 512. Shows: keeps the difference the same.</li></ul>
<h4>Show call</h4><p>6,475 − 399 = 6,476 − 400. “True or false? How do you know?” (True: +1 to both.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ was subtracted from the first number, so ___ must be added to the second number.”</p><h4>Support</h4><p>Bar strips, a number line, a “Total: opposite ways · Difference: same way” card.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart.")
for p, g in zip(L["prereq"], [
    _gd(point="Inverse: subtraction undoes addition.", say="“80 + 40 = 120. What subtraction checks it?”",
        ell="Teach “inverse” = opposite. Frame: “120 − 80 = 40.”", tier2="Bar: 120 on top, 80 and 40 below.",
        watch="Writing 200 (adding). “Subtract: take 80 away from 120.”",
        stuck="Gate: run the TA Pre-teach if this fails."),
    _gd(point="Whole − part = part.", say="“Which is the whole? Which are the parts?”",
        ell="Point and say: “whole”, “part”. Frame: “The whole is 50. The parts are 30 and 20.”",
        tier2="Cover the ? part; count on from 30 to 50.", watch="Writing 80 (50 + 30). “The whole is the long bar.”"),
    _gd(point="Subtract across zeros.", say="“Exchange from the thousands.”",
        ell="Teach “exchange”. Say each column aloud.", tier2="Place value chart; or count on from 473 to 1,000.",
        watch="Writing 673 (0 − 3 = 3). “Can we take 3 from 0? Exchange.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Total: move opposite ways. Difference: move the same way.",
                       ell="Pre-teach 3 words: inverse, total, difference. Gesture: hands moving apart (opposite) or together (same way).",
                       student="“___ was subtracted from the first number, so ___ must be added to the second number.” Rehearse: choral, partner, on your own.",
                       tier2="Draw the bar or number line before writing the number. Use 2-digit numbers first.")
for p, g in zip(L["ido"], [
    _gd(point="One fact gives three more: part + part = whole, whole − part = part.", say="“Where is the whole on the bar?”",
        student="“The whole is 5,587. The parts are 2,431 and 3,156.”",
        steps="1. Label the bar: whole, part, part. 2. Find each box on the bar. 3. Copy the number.",
        ell="Point to “whole” and “part” on the bar as you say them.",
        tier2="Cover one part of the bar; ask “What is hidden?”",
        watch="Calculating each one. “Look at the bar. Which number is missing?”"),
    _gd(point="Same total: 47 down 1, so 74 up 1. 75.", say="“What happened to 47?”",
        student="“1 was subtracted from the first number, so 1 must be added to the second.”",
        steps="1. Total or difference? Total. 2. 47 → 46: −1. 3. Opposite way: 74 + 1 = 75.",
        ell="Point to the red −1 and green +1 on the bar. Chorus the stem.",
        tier2="Cubes: 47 and 74; move 1 cube from one tower to the other.",
        watch="Writing 73 (−1 from both). “Are the bars still the same length?”"),
    _gd(point="Same difference: 68 down 1, so 54 down 1. 53.", say="“Does the red gap change?”",
        student="“1 was subtracted from both, so the difference stays the same.”",
        steps="1. Total or difference? Difference. 2. 68 → 67: −1. 3. Same way: 54 − 1 = 53.",
        ell="Teach “difference” = the gap. Trace the red gap with a finger.",
        tier2="A strip of paper as the gap: slide it 1 to the left.",
        watch="Writing 55 (opposite ways). “Slide the gap: do both ends move the same way?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Same total: −5 then +5. 79.", say="“47 to 42: what changed?”",
        ell="Partners say: “5 was subtracted, so 5 must be added.”", tier2="Number line: count back 47 to 42.",
        watch="Writing 69 (−5 again). “Total: opposite ways.”"),
    _gd(point="Same total, the other way: +2 then −2. 70.", say="“98 went up. So the other number?”",
        ell="Frame: “2 was added to the first number, so 2 must be subtracted from the second.”",
        tier2="Forced choice: “72 + 2 or 72 − 2?”", watch="Writing 74. “The bars must stay the same length.”",
        reveals="Uses compensation to make a friendly 100."),
    _gd(point="Same difference: +1 to both. 564.", say="“Difference: same way or opposite ways?”",
        ell="Point to both arrows: “same way”. Chorus: “1 was added to both.”",
        tier2="Draw the jumps on the number line.", watch="Writing 562. “Is the red gap still the same?”"),
    _gd(point="Tiny moved both numbers in an addition: false.", say="“Are the bars the same length?”",
        student="“Tiny is wrong. The total changed. It is 46 + 75.”",
        ell="Frame: “Tiny is wrong because ___.” Partners rehearse.",
        tier2="Work out 46 + 73 = 119 and 47 + 74 = 121 to see they differ.",
        watch="Agreeing because both went down 1. “Total: opposite ways.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Same total: −1, +1. 46.",
        steps="1. Total. 2. 36 → 35 is −1. 3. 45 + 1 = 46.",
        tell="“Plus sign: it is a total. Move the other number the opposite way.”",
        ell="Frame: “1 was subtracted, so 1 must be added.”", tier2="Use the bar: point to −1 and +1.",
        watch="Writing 44. “Are the bars still the same length?”"),
    _gd(point="Same total: −3, +3. 31.",
        steps="1. Total. 2. 53 → 50 is −3. 3. 28 + 3 = 31.",
        tell="“How far did 53 move? Move 28 the same amount the other way.”",
        ell="Frame: “3 was subtracted, so 3 must be added.”", tier2="Count back on fingers: 53, 52, 51, 50.",
        watch="Writing 25 (−3 again). “Total: opposite ways.”"),
    _gd(point="Same difference: +1 to both. 40.",
        steps="1. Difference. 2. 75 → 76 is +1. 3. 39 + 1 = 40.",
        tell="“Minus sign: it is a difference. Move both the same way.”",
        ell="Frame: “1 was added to both.”", tier2="Slide a paper gap along the number line.",
        watch="Writing 38 (opposite ways). “Is the red gap the same?”"),
    _gd(point="★★ Same total with 3-digit numbers: 788.",
        steps="1. Total. 2. 105 → 100 is −5. 3. 783 + 5 = 788.",
        tell="“Look at the first number only. What changed?”",
        ell="Frame: “5 was subtracted, so 5 must be added.”", tier2="Cover 783 until you have found −5.",
        watch="Working out 105 + 783 = 888 then guessing. “What changed? Adjust for that.”"),
    _gd(point="★★ Same difference with 4-digit numbers: +200 to both. 876.",
        steps="1. Difference. 2. 2,342 → 2,542 is +200. 3. 676 + 200 = 876.",
        tell="“Look at the hundreds digit. Both numbers move the same way.”",
        ell="Point to the hundreds. Frame: “200 was added to both.”", tier2="Place value chart: add 2 hundreds.",
        watch="Writing 476 (opposite ways). “Difference: same way.”"),
    _gd(point="★★ Same difference to make 10,000: +4 to both. 5,020.",
        steps="1. Difference. 2. 9,996 → 10,000 is +4. 3. 5,016 + 4 = 5,020.",
        tell="“How far is 9,996 from 10,000?”",
        ell="Frame: “4 was added to both.”", tier2="Count on 9,997, 9,998, 9,999, 10,000 on fingers.",
        watch="Writing 5,012. “Same way, not opposite.”"),
    _gd(point="★★★ False: the numbers moved opposite ways, so the difference changed.", student="“False, because 1 was added to 199 but 1 was subtracted from 5,238.”",
        steps="1. Difference. 2. 199 → 200 is +1; 5,238 → 5,237 is −1. 3. Opposite ways: false. 4. Fix it: 5,239 − 200.",
        tell="“Check both numbers. Did they move the same way?”",
        ell="Frame: “It is false because ___.”", tier2="Draw the two number lines quickly.",
        watch="Saying true because 199 became 200. “Did 5,238 move the same way?”",
        reveals="Reasons without calculating. Skip if overloaded."),
    _gd(point="★★★ Symbols: 23 up 2, so 48 down 2. △ = 46.",
        steps="1. Total. 2. 23 → 25 is +2. 3. 48 − 2 = 46.",
        tell="“△ is just a missing number. Total: opposite ways.”",
        ell="Teach “symbol”: △ stands for a number.", tier2="Draw the two bars.",
        watch="Writing 50. “23 went up, so 48 goes down.”", reveals="Generalizes the rule. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Same total: +4, −4. 271.", reveals="Keeps the total the same.",
        ell="Read it aloud. Point to the + sign.", tier2="Allow a bar sketch. No other help: this is the check.",
        watch="Writing 279 (+4 to both). Note it: re-teach with bars."),
    _gd(point="Same difference: −1 from both. 512.", reveals="Keeps the difference the same.",
        ell="Read it aloud. Point to the − sign.", tier2="Allow a number line sketch.",
        watch="Writing 514 (opposite ways). Note it: re-teach with the number line."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide, rect
L["warm4"] = [
    dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Ali has 4 pens. Sara has 3 times as many.<p class="frame">Sara has {BOX} pens.</p>', a="12",
         slide="Ali has 4 pens. Sara has 3 times as many. How many pens does Sara have?", strand="Times as many", when="last week", calc=False),
    dict(q=f'Find the perimeter.<div class="vis">{rect("13 cm", "6 cm")}</div><p class="frame">Perimeter = {BOX} cm</p>', a="38 cm",
         slide="A rectangle is 13 cm by 6 cm. Find the perimeter.", strand="Measure", when="last term", calc=False),
    dict(q='<p class="big">96 ÷ 4 =</p>', a="24", slide="96 ÷ 4 = ___", strand="Divide", when="last month", calc=True),
]
L["student_intro"] = "In this lesson we will find missing numbers. We will see how two calculations are related."
warm_guide(L, ["multiply", "times as many", "perimeter", "divide"], "Read each box aloud. Allow a times table square. Draw the 4 sides for the perimeter.")
intros(L,
    learn="In this part we learn 3 words: inverse, total and difference.",
    prereq=["In this problem we use a fact to check with subtraction.", "In this problem we find the missing part of a bar.",
            "In this problem we subtract from 1,000."],
    ido=["In this problem we use one fact to find three more.", "In this problem we keep the total the same.",
         "In this problem we keep the difference the same."],
    wedo=["In this problem we keep the total the same.", "In this problem we make 100 and keep the total the same.",
          "In this problem we keep the difference the same.", "In this problem we check what Tiny says."],
    youdo=["In this problem we keep the total the same."] * 2 + ["In this problem we keep the difference the same."]
          + ["In this problem we keep the total the same with bigger numbers.", "In this problem we keep the difference the same with bigger numbers.",
             "In this problem we make 10,000 and keep the difference the same.", "In this problem we decide true or false.",
             "In this problem we find the number a symbol stands for."],
    exit=["In this problem we keep the total the same.", "In this problem we keep the difference the same."])
fit_boxes(L)
# the number sentence itself, big under the picture (Tim: picture on top, sentence below), not a long frame that wraps
from defs._yb05 import B as _B
for _k in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        if "The missing number is" in _p.get("work", "") and "□" in _p.get("prompt", ""):
            _w = max(24, round(len(_p["a"].split()[0]) * 6.4 + 4))
            _p["work"] = '<p class="frame">' + _p["prompt"].replace("□", _B(_w)) + '</p>'
