"""G5 · Rules of divisibility.
Sources: WRM Y6 Autumn Block 2 (Four operations) Step 4 teaching slides, worksheet, TA pre-teach, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a hundred square with multiples of 5 and 10,
a divisibility rules card (ones digit rules blue, digit sum rules green, combined rules orange), digit sums with
write-in boxes, and check tables. The rule for 7 is not taught (as in WRM)."""
from lessons import BOX, SBOX, choices, yes_no, lines
from defs._yb18 import gd as _gd
from defs._g4_problems import S
from defs._g4_fractions import row
from defs._w10_g4g5 import grid100, rules_card, digit_sum, tick_table


def ticks(nums, divs):
    """a check mark table: one row per number, one empty column per divisor."""
    td = 'style="border:1.5px solid #555;padding:1.5mm 3mm;text-align:center;min-width:13mm;height:8mm"'
    th = 'style="border:1.5px solid #555;padding:1.5mm 3mm;background:#eef5fb"'
    head = f'<tr><th {th}>Number</th>' + "".join(f'<th {th}>÷ {d}?</th>' for d in divs) + '</tr>'
    body = "".join(f'<tr><td {td}><b>{n}</b></td>' + "".join(f'<td {td}></td>' for _ in divs) + '</tr>' for n in nums)
    return f'<table style="border-collapse:collapse;font-size:13pt;margin:1mm 0">{head}{body}</table>'


L = dict(
    id="G5_Rules_of_divisibility", warm_h=30, check_h=44,
    tools=["hundred", "multchart", "pvchart", "counters"],
    grade="Grade 5",
    title="Rules of divisibility",
    ican="I can use rules to tell if a number is divisible by 2, 3, 4, 5, 6, 9 or 10 without dividing.",
    ccss="4.OA.B.4",
    wrm="WRM Year 6 · Autumn Block 2 · Step 4",
    warm_domains=["Decimals", "Fractions", "Measurement", "Geometry"],
    warm=[
        dict(low=dict(q=f'<p class="frame">4.68 rounded to the nearest tenth is {SBOX}</p>', a="4.7", slide="Round 4.68 to the nearest tenth."),
             high=dict(q=f'<p class="frame">12.349 rounded to the nearest hundredth is {SBOX}</p>', a="12.35", slide="Round 12.349 to the nearest hundredth.")),
        dict(low=dict(q=f'<p class="big">1 − ⅖ = {BOX}</p>', a="⅗", slide="1 − ⅖ = ___"),
             high=dict(q=f'<p class="big">4 − 2⅜ = {BOX}</p>', a="1⅝", slide="4 − 2⅜ = ___")),
        dict(low=dict(q=f'A rectangle is 8 cm long and 3 cm wide.<p class="big">Perimeter = {BOX} cm</p>', a="22", slide="A rectangle is 8 cm long and 3 cm wide. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle has a perimeter of 30 cm. It is 9 cm long.<p class="big">Width = {BOX} cm</p>', a="6", slide="A rectangle has a perimeter of 30 cm. It is 9 cm long. Width = ___ cm")),
        dict(low=dict(q=f'Is a 150° angle acute, right or obtuse?{choices(["acute", "right", "obtuse"])}', a="obtuse (more than 90°)", slide="Is a 150° angle acute, right or obtuse?"),
             high=dict(q=f'Angles on a straight line add to 180°.<p class="big">48° + {BOX}° = 180°</p>', a="132°", slide="Angles on a straight line add to 180°. 48° + ___° = 180°")),
    ],
    prereq=[
        dict(q=f'Is 96 a multiple of 4?{choices(["Yes", "No"])}', a="Yes: 4 × 24 = 96", slide="Is 96 a multiple of 4?"),
        dict(q=f'<p class="frame">The ones digit of 5,462 is {SBOX}</p>', a="2", slide="The ones digit of 5,462 is ___"),
        dict(q=f'Add the digits of 801.<p class="frame">8 + 0 + 1 = {SBOX}</p>', a="9", slide="Add the digits of 801: 8 + 0 + 1 = ___"),
    ],
    intro=dict(
        vocab=[("divisible by", "divides with no remainder"), ("ones digit", "the last digit"),
               ("digit sum", "add all the digits")],
        svg=rules_card(w=520, rh=36, fs=20),
        rule="Do not divide. Use a rule: the ones digit for 2, 5 and 10; the digit sum for 3 and 9; two rules for 6.",
        stem="A number is divisible by ___ if ___.",
    ),
    ido=[
        dict(wide=True, prompt="Look at the multiples of 10 (shaded) and of 5 (ringed).",
             svg=grid100(30, shade={10, 20, 30}, ring={5, 10, 15, 20, 25, 30}, cell=44, fs=19),
             work=S("÷ 10: the ones digit is □ &nbsp;&nbsp; ÷ 5: the ones digit is □ or □"), a="0; 0 or 5",
             notes="DO: Point down the shaded column: 'Every multiple of 10 ends in 0.' Point to the rings: 'Every multiple of 5 ends in 0 or 5.' SAY: 'A number is divisible by 10 if its ones digit is 0.' Test 2,300 (yes, yes) and 2,375 (5 only)."),
        dict(prompt="Check 513 for 3 and for 9.",
             svg=digit_sum(513, fs=34),
             work=S("÷ 3? □   ÷ 9? □"), a="5 + 1 + 3 = 9. 9 is divisible by 3 and by 9, so 513 is divisible by 3 and by 9.",
             notes="THINK ALOUD: 'I do not divide 513. I add the digits: 5 + 1 + 3 = 9.' Point to the card: '9 is divisible by 3, so 513 is too. 9 is divisible by 9, so 513 is too.' Check: 513 ÷ 9 = 57."),
        dict(prompt="Check 84 for 6. Use two rules.",
             svg=rules_card(["2", "3", "6"], hi="6", w=520, rh=38, fs=20),
             work=S("Even? □", "8 + 4 = □   ÷ 3? □", "÷ 6? □"), a="84 is even. 8 + 4 = 12, divisible by 3. So 84 is divisible by 6 (84 = 6 × 14).",
             notes="SAY: '6 = 2 × 3. So I need both rules.' Test 2: 'Ones digit 4: even.' Test 3: 'Digit sum 12: yes.' 'Both are true, so 84 is divisible by 6.' Contrast 94: even, but 9 + 4 = 13, so no."),
    ],
    wedo=[
        dict(prompt="Use the digit sum. Divisible by 9?",
             svg=row(digit_sum(63, fs=30), digit_sum(57, fs=30), gap=40),
             work=S("63: ÷ 9? □    57: ÷ 9? □"), a="6 + 3 = 9: 63 is divisible by 9. 5 + 7 = 12: 57 is not (57 ÷ 9 = 6 r 3).",
             notes="Partners add the digits. ASK: 'Is the digit sum divisible by 9?' 63 yes. 57: 12, no. 'But 12 is divisible by 3, so 57 is divisible by 3.'"),
        dict(prompt="÷ 4: halve it. Is the answer even? Check 92 and 74.",
             work=S("92 → half is □   even? □", "74 → half is □   even? □"), a="92 → 46, even: divisible by 4. 74 → 37, odd: not divisible by 4.",
             notes="SAY: '4 = 2 × 2, so halve twice. Halve once and check the answer is even.' 92 → 46 even: yes. 74 → 37 odd: no."),
        dict(prompt="Fatima says: “4 is divisible by 2, so any number divisible by 2 is divisible by 4.” Do you agree?",
             work=yes_no() + lines(1), a="No. 6 is divisible by 2 but not by 4.",
             notes="ASK: 'Find an even number that is not divisible by 4.' 6, 10, 14. 'Divisible by 4 means divisible by 2. Not the other way.'"),
        dict(prompt="Check the boxes.",
             svg=tick_table([36, 93], [3, 4, 12]), work="", a="36: ÷3 ✓, ÷4 ✓, ÷12 ✓. 93: ÷3 ✓, ÷4 ✗, ÷12 ✗.",
             notes="Cold call one box at a time. 'For 12, which two rules?' ÷3 and ÷4. 36: both, so ✓. 93: odd, so not ÷4, so not ÷12."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the numbers divisible by 5.",
             work=choices([35, 52, 70, 91, 125]), a="35, 70, 125"),
        dict(stars=1, prompt="Circle the numbers divisible by 2.",
             work=choices([46, 73, 108, 251, 990]), a="46, 108, 990"),
        dict(stars=1, prompt="Is 261 divisible by 9?",
             svg=digit_sum(261), work=yes_no(), a="2 + 6 + 1 = 9. Yes (261 = 9 × 29)."),
        dict(stars=2, prompt="Check 7,425 for 3, for 9 and for 5.",
             svg=digit_sum(7425, fs=28), work=S("÷ 3? □   ÷ 9? □   ÷ 5? □"), a="Digit sum 18: ÷3 yes, ÷9 yes. Ends in 5: ÷5 yes."),
        dict(stars=2, prompt="Check the boxes.",
             svg=tick_table([84, 156, 448], [3, 4, 12]), work="", a="84: ✓ ✓ ✓. 156: ✓ ✓ ✓. 448: ✗ ✓ ✗."),
        dict(stars=2, prompt="Circle the numbers divisible by 6.",
             work=choices([78, 94, 111, 126]), a="78 and 126 (even, and the digit sum is divisible by 3)."),
        dict(stars=3, prompt="Dana says: “Every number divisible by 5 is divisible by 10.” Circle Yes or No. Explain.",
             work=yes_no() + lines(2), a="No. 15 is divisible by 5 but not by 10."),
        dict(stars=3, prompt="315 books are packed in boxes of 2, 3, 5, 9 or 10. Circle the box sizes that leave no books over.",
             work=choices([2, 3, 5, 9, 10]) + lines(1), a="3, 5 and 9. Digit sum 9 (÷3, ÷9); ends in 5 (÷5); odd (not ÷2); not 0 (not ÷10)."),
    ],
    exit=[
        dict(wide=True, prompt="Check 702 for 3, 6 and 9. Explain.",
             work=S("÷ 3? □   ÷ 6? □   ÷ 9? □") + lines(1), a="Yes to all. Digit sum 9 (÷3, ÷9); even and ÷3, so ÷6."),
        dict(wide=True, prompt="Circle True or False: every number ending in 4 is divisible by 4.",
             work=choices(["True", "False"]) + lines(1), a="False. 14 ends in 4 but 14 ÷ 4 = 3 r 2."),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 4 · Rules of divisibility"
L["guide_url"] = "https://drive.google.com/file/d/1wAeJT7nnYp3sm6oEo0CcktVX818GauYV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Test if a number is divisible without dividing: the ones digit for 2, 5 and 10, the digit sum for 3 and 9, two rules together for 4 (halve), 6 and 12. “A number is divisible by ___ if ___.”</p>
<div class="dnm"><b>Do not miss:</b> rules go one way only. ÷4 means ÷2, but ÷2 does not mean ÷4. ÷10 means ÷5, but not the other way.</div>
<h4>Key model</h4><p>The divisibility rules card: one row per divisor. Keep it visible on every task.</p>
<h4>Avoid</h4><p>Digit sum for any divisor (it works only for 3 and 9). Teaching a rule for 7.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: decimals, fractions, measurement, geometry.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Multiples: is 96 a multiple of 4?</li><li>The ones digit of 5,462 is 2.</li><li>Add the digits of 801: 9.</li></ul>
<div class="dnm"><b>Gate:</b> students must recall multiples and add digits fluently. If digit adding is slow, run the instructional assistant Pre-teach first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divisible by</b> = divides with no remainder</li><li><b>ones digit</b> = the last digit</li><li><b>digit sum</b> = add all the digits</li></ul>
<h4>Routine</h4><p>Read the number, find the row for the divisor, do that test, say yes or no, give the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Ones digit: ÷10 ends in 0, ÷5 ends in 0 or 5 (hundred square).</li><li>Digit sum: 513 → 9, so ÷3 and ÷9.</li><li>Two rules: ÷6 = even and ÷3.</li></ol>
<h4>Watch for</h4><ul><li><b>Divides instead:</b> “Don't divide. Use the rule.”</li><li><b>Digit sum for 5:</b> “Digit sum works only for 3 and 9.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the rule from the card. Partner B tests it. Swap.</p>
<h4>Watch for</h4><ul><li><b>÷2 so ÷4 (Fatima):</b> “6 is ÷2 but not ÷4. Halve and check.”</li><li><b>÷12 from ÷2 and ÷6:</b> use ÷3 and ÷4.</li></ul>
<h4>If stuck</h4><p>Forced choice: “The ones digit is 4. Divisible by 5: yes or no?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rules card on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: ones digit rules (2, 5, 10) and digit sum rules (3, 9). Leave the combined rules and ★★★ until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>702: ÷3 ✓, ÷9 ✓ (digit sum 9), ÷6 ✓ (even and ÷3). Shows: digit sum and combining rules.</li><li>Every number ending in 4 is ÷4: false (14). Shows: no over-generalizing.</li></ul>
<h4>Show call</h4><p>Fatima says: “To test for 4, add the digits. 1 + 6 = 7, so 16 is not divisible by 4.” “Do you agree?” (No: 16 = 4 × 4. The digit sum works only for 3 and 9. For 4, halve and check for even.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“A number is divisible by ___ if ___.” “If a number is divisible by ___ and ___, it is divisible by ___.”</p><h4>Support</h4><p>Rules card, hundred square, times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.")
for p, g in zip(L["prereq"], [
    _gd(point="Recall multiples.", say="“Is 96 in the 4 times table?”",
        ell="Frame: “96 is a multiple of 4 because 4 × 24 = 96.”", tier2="Count in 4s from 80: 84, 88, 92, 96.",
        watch="Saying no because 96 is not in the 4 × table to 12. “Count on in 4s from 80.”",
        stuck="Gate: if multiples are weak, run the instructional assistant Pre-teach first."),
    _gd(point="Find the ones digit.", say="“Which digit is in the ones column?”",
        ell="Point to the last digit: “ones digit”.", tier2="Write 5,462 in a place value chart.",
        watch="Writing 5 (the first digit). “Ones is the last digit, on the right.”"),
    _gd(point="Add the digits.", say="“Add each digit, not the number.”",
        ell="Teach “digit sum”. Frame: “The digit sum of 801 is 9.”", tier2="Write each digit in its own box first.",
        watch="Writing 81 or 801. “Add 8, then 0, then 1.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Each divisor has a quick test. Ones digit: 2, 5, 10. Digit sum: 3, 9. Two rules: 4 (halve), 6, 12.",
                       ell="Pre-teach 3 words: divisible by, ones digit, digit sum. Point to the card row as you say each rule.",
                       student="“A number is divisible by ___ if ___.” Rehearse: choral, partner, on your own.",
                       tier2="Rules card on the desk. Test one divisor at a time; cover the other rows.")
for p, g in zip(L["ido"], [
    _gd(point="÷10: ones digit 0. ÷5: ones digit 0 or 5.", say="“What do all the shaded numbers end in?”",
        student="“A number is divisible by 10 if its ones digit is 0.”",
        steps="1. Look at the shaded column. 2. Say the ones digit. 3. Do the same for the rings.",
        ell="Point to the ones digit of each shaded number; students chorus “zero”.",
        tier2="Hundred square: color the 10s, ring the 5s.",
        watch="Saying ÷5 numbers end only in 5. “Is 10 a multiple of 5?”"),
    _gd(point="Digit sum: 5 + 1 + 3 = 9, so ÷3 and ÷9.", say="“Don't divide. Add the digits.”",
        student="“If the sum of the digits is divisible by 9, the number is divisible by 9.”",
        steps="1. Add the digits: 9. 2. Is 9 ÷ 3? Yes. 3. Is 9 ÷ 9? Yes.",
        ell="Teach “digit sum”. Point to the green rows on the card.",
        tier2="Write each digit on a card, then add.",
        watch="Testing 513 itself (dividing). “Test the digit sum, 9, not 513.”"),
    _gd(point="÷6: even AND ÷3. 84: yes.", say="“For 6, which two rules must both be true?”",
        student="“If a number is divisible by 2 and 3, it is divisible by 6.”",
        steps="1. Even? 4: yes. 2. Digit sum 12: ÷3? yes. 3. Both, so ÷6.",
        ell="Teach “both” and “AND”. Gesture two thumbs up.",
        tier2="Two-box checklist: ☐ even ☐ ÷3.",
        watch="Stopping after one rule. “Is one rule enough for 6?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Digit sum for 9: 63 yes, 57 no.", say="“Is the digit sum divisible by 9?”",
        ell="Partners say: “The digit sum is ___, so ___.”", tier2="Times table square: is 12 in the 9 row?",
        watch="Saying 57 is ÷9 because it is ÷3. “Is 12 in the 9 times table?”"),
    _gd(point="÷4: halve; even means yes. 92 yes, 74 no.", say="“Halve it. Is the answer even?”",
        ell="Teach “halve” = divide by 2. Frame: “Half of 92 is 46. 46 is even.”",
        tier2="Base 10: split 92 into two equal groups.",
        watch="Saying 74 is ÷4 because it is even. “Halve it: 37. Even?”"),
    _gd(point="Rules go one way: ÷2 does not mean ÷4.", say="“Find an even number not divisible by 4.”",
        student="“I disagree. 6 is divisible by 2 but not by 4.”",
        ell="Frame: “I disagree because ___.” Partners rehearse.",
        tier2="Give choices: 6, 8, 12. Which is not ÷4?",
        watch="Agreeing because 4 ÷ 2 works. “Test 6.”", reveals="Understands one-way rules."),
    _gd(point="÷12 = ÷3 AND ÷4.", say="“For 12, which two rules?”",
        ell="Teach “check” ✓ and “cross” ✗. Say each box: “36 is divisible by 3: check.”",
        tier2="Cover the ÷12 column until ÷3 and ÷4 are done.",
        watch="Using ÷2 and ÷6 for 12. “Use 3 and 4: they share no factor.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="÷5: ones digit 0 or 5.",
        steps="1. Look at the ones digit. 2. 0 or 5? Circle it.",
        tell="“Look only at the last digit.”",
        ell="Frame: “35 is divisible by 5 because it ends in 5.”", tier2="Cover all but the ones digit.",
        watch="Missing 70. “Does 0 count? Yes: 0 or 5.”"),
    _gd(point="÷2: even ones digit.",
        steps="1. Look at the ones digit. 2. 0, 2, 4, 6 or 8? Circle it.",
        tell="“Even ones digit means divisible by 2. Look out for 990.”",
        ell="Chorus the even digits: 0, 2, 4, 6, 8.", tier2="Even/odd card on the desk.",
        watch="Circling 251 because 2 is even. “Look at the ones digit, not the first digit.”"),
    _gd(point="Digit sum 9, so ÷9.",
        steps="1. Add: 2 + 6 + 1 = 9. 2. 9 ÷ 9? Yes. 3. Circle Yes.",
        tell="“Add the digits. Then test the sum.”",
        ell="Frame: “The digit sum is 9, so 261 is divisible by 9.”", tier2="Fill the boxes in the picture first.",
        watch="Adding wrong (2 + 6 + 1 = 8). “Count again on fingers.”"),
    _gd(point="★★ Three tests on one number: ÷3, ÷9 (digit sum 18), ÷5 (ends in 5).",
        steps="1. Digit sum: 7 + 4 + 2 + 5 = 18. 2. 18 ÷ 3 and ÷ 9: yes. 3. Ones digit 5: ÷5 yes.",
        tell="“Use a different rule for each divisor. Check the card.”",
        ell="Point to the card row for each divisor before answering.", tier2="Do one divisor at a time; cover the others.",
        watch="Using the digit sum for 5. “For 5, look at the ones digit.”"),
    _gd(point="★★ ÷12 needs ÷3 and ÷4.",
        steps="1. ÷3: digit sum. 2. ÷4: halve, even? 3. ÷12: check only if both are checked.",
        tell="“Fill ÷3 and ÷4 first. ÷12 needs both tick marks.”",
        ell="Say each box aloud: “84, divisible by 3: check.”", tier2="Do one row at a time; cover the rest.",
        watch="Checking off ÷12 for 448 because it is ÷4. “Is 448 ÷3? 4 + 4 + 8 = 16.”"),
    _gd(point="★★ ÷6: even AND digit sum ÷3.",
        steps="1. Even? 2. Digit sum ÷3? 3. Both yes: circle it.",
        tell="“Two rules for 6. Look out: 111 has digit sum 3 but is odd.”",
        ell="Frame: “78 is divisible by 6 because it is even and ÷3.”", tier2="Two-box checklist for each number.",
        watch="Circling 111 (÷3 only). “Is 111 even?”"),
    _gd(point="★★★ One-way rule: ÷5 does not mean ÷10.", student="“I disagree. 15 is divisible by 5 but not by 10.”",
        steps="1. Find a number ending in 5. 2. Is it ÷10? No. 3. Circle No and give the example.",
        tell="“One example that breaks the rule is enough.”",
        ell="Frame: “I disagree because ___.”", tier2="Hundred square: point to 15, 25, 35.",
        watch="Agreeing because 10 is ÷5. “Test 15.”", reveals="Understands one-way rules. Skip if overloaded."),
    _gd(point="★★★ Apply rules in context: 315 → 3, 5, 9.",
        steps="1. Digit sum 9: ÷3 and ÷9. 2. Ends in 5: ÷5. 3. Odd: not ÷2. 4. Not 0: not ÷10.",
        tell="“Test each box size with its rule. No books over means divisible.”",
        ell="Teach “no books over” = no remainder.", tier2="Test 2, 5 and 10 only (ones digit).",
        watch="Including 10 because it ends in 5. “÷10 needs a 0.”", reveals="Uses many rules. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="702: ÷3, ÷9 (digit sum 9), ÷6 (even and ÷3).", reveals="Applies the digit sum and combines rules.",
        ell="Read it aloud. Point to the rules card.", tier2="Rules card allowed. No other help: this is the check.",
        watch="Saying no to ÷6. Note it: re-teach the two-rule check."),
    _gd(point="False: 14 ends in 4 but is not ÷4.", reveals="Does not over-generalize the ones digit.",
        ell="Read it aloud. Teach “every” = all of them.", tier2="Allow a times table square.",
        watch="Answering true. Note it: ask them to test 14 tomorrow."),
]): p["guide"] = g


# ---------- Year build yb31 (24 Nov): 4-box spaced warm-up, student line, intro / steps / tools on every note,
# landscape answer boxes, CCSS test formats (circle all that apply, a) b) c) d), true / false) ----------
from defs._yb31 import upgrade, finish, done, big_boxes, Wm, big, mc, tf_line, TF, ARR, HUN, MC

for i, d in ((0, 5), (1, 2), (5, 6)):
    L["youdo"][i]["prompt"] = f"Circle all the numbers divisible by {d}."
L["wedo"][2].update(prompt="Is it true or false? Circle.", work=tf_line("Every even number is divisible by 4."),
                    a="False. 6 is even, but 6 ÷ 4 = 1 r 2.")
L["youdo"][2].update(prompt="Is 261 divisible by 9? Circle the answer.",
                     work=mc(["Yes, the digit sum is 9", "No, it ends in 1", "No, it is odd"]), a="a) Yes: 2 + 6 + 1 = 9 (261 = 9 × 29)")
L["exit"][1]["work"] = TF + lines(1)
L["wedo"][1].update(prompt="÷ 4: halve it. Is the half even? Check 92 and 74.",
                    work=S("Half of 92 = □", "Half of 74 = □") + '<p class="frame">Divisible by 4: <span class="pick">92</span> <span class="pick">74</span></p>')
L["ido"][2].update(wide=False, svg=rules_card(["2", "3", "6"], hi="6", w=540, rh=60, fs=26))

WARM4 = [
    Wm(big("72 ÷ 8 ="), "9", "72 ÷ 8 = ___", "Divide", "fluency", calc=True),
    Wm(big("3 weeks = {B} days"), "21", "3 weeks = ___ days", "Time", "last week"),
    Wm(big("4.68 rounded to the nearest tenth is {B}"), "4.7", "Round 4.68 to the nearest tenth.", "Decimals", "last month"),
    Wm(f'A rectangle is 8 cm long and 3 cm wide.{big("Perimeter = {B} cm")}', "22", "A rectangle is 8 cm long and 3 cm wide. Perimeter = ___ cm", "Measurement", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we test if 96 is a multiple of 4.", steps=["Count in 4s or use 4 × 24.", "4 × 24 = 96.", "Yes, 96 is a multiple of 4."], tools=[MC(4)]),
        dict(intro="In this problem we find the ones digit.", steps=["The ones digit is the last digit.", "5,462: the last digit is 2."], tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5462}]),
        dict(intro="In this problem we add the digits of 801.", steps=["8 + 0 + 1.", "= 9."]),
    ],
    "ido": [
        dict(intro="In this problem we look at multiples of 10 and 5.", steps=["Multiples of 10 end in 0.", "Multiples of 5 end in 0 or 5.", "Test 2,300 and 2,375."], tools=[HUN(window=[1, 30])]),
        dict(intro="In this problem we test 513 with the digit sum.", steps=["5 + 1 + 3 = 9.", "9 is divisible by 3: yes.", "9 is divisible by 9: yes."], tools=[MC(9)]),
        dict(intro="In this problem we test 84 for 6 with two rules.", steps=["6 = 2 × 3.", "84 is even: ÷ 2 yes.", "8 + 4 = 12: ÷ 3 yes.", "Both yes: ÷ 6 yes."], tools=[MC(6)]),
    ],
    "wedo": [
        dict(intro="In this problem we test 63 and 57 for 9.", steps=["6 + 3 = 9: yes.", "5 + 7 = 12: not ÷ 9.", "12 is ÷ 3, so 57 is ÷ 3."], tools=[MC(9)]),
        dict(intro="In this problem we halve to test for 4.", steps=["Halve 92: 46. Even: yes.", "Halve 74: 37. Odd: no."], tools=[MC(4)]),
        dict(intro="In this problem we check a sentence about even numbers.", point="Divisible by 4 means divisible by 2, but not the other way: 6 is even and not divisible by 4.",
             steps=["Find an even number: 6.", "6 ÷ 4 = 1 r 2.", "Not every even number works: False."], tools=[MC(4)]),
        dict(intro="In this problem we check a table for 3, 4 and 12.", steps=["Test ÷ 3 with the digit sum.", "Test ÷ 4 by halving.", "÷ 12 needs both."], tools=[MC(12)]),
    ],
    "youdo": [
        dict(intro="In this problem we circle numbers divisible by 5.", tools=[HUN(multiples=5)]),
        dict(intro="In this problem we circle even numbers.", tools=[HUN(multiples=2)]),
        dict(intro="In this problem we test 261 for 9.", point="★ Digit sum 2 + 6 + 1 = 9, so 261 is divisible by 9.",
             steps="1. Add the digits: 2 + 6 + 1 = 9. 2. 9 is divisible by 9. 3. Circle a).",
             tell="“Add the digits. Do not look at the last digit for 9.”", ell="Read each choice aloud. Frame: “The digit sum is ___.”",
             tier2="Digit sum boxes: write 2, 6, 1 in boxes and add.",
             watch="Circling c) (thinking odd numbers are never divisible). Response: “Odd numbers can be ÷ 9. Add the digits.”", tools=[MC(9)]),
        dict(intro="In this problem we test 7,425 with three rules.", tools=[MC(9)]),
        dict(intro="In this problem we check a table for 3, 4 and 12.", tools=[MC(12)]),
        dict(intro="In this problem we find numbers divisible by 6.", tools=[MC(6)]),
        dict(intro="In this problem we check Dana's idea.", tools=[HUN(multiples=5)]),
        dict(intro="In this problem we pack 315 books in boxes.", tools=[MC(9)]),
    ],
    "exit": [
        dict(intro="In this problem we test 702 for 3, 6 and 9.", steps=["7 + 0 + 2 = 9: ÷ 3 and ÷ 9.", "702 is even and ÷ 3: ÷ 6."]),
        dict(intro="In this problem we check a sentence about 4.", steps=["Test 14: it ends in 4.", "14 ÷ 4 = 3 r 2.", "Circle False."]),
    ],
}, WARM4, "In this lesson we will use rules to check if a number is divisible by 2, 3, 4, 5, 6, 9 or 10.",
   "Multiplication chart for box 1; a calendar for box 2; number line from 4.6 to 4.7 for box 3; draw the rectangle for box 4.",
   learn=dict(intro="In this part we learn 3 words: divisible by, ones digit, digit sum.",
              point="A rule saves dividing. The ones digit works for 2, 5 and 10 because 10 is divisible by them; the digit sum works for 3 and 9."))
big_boxes(L)
done(L)


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd0(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


PV4 = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n}
DS = lambda n, d, say: _S([f"Show {n:,} with place value counters.", f"Each hundred and each ten is 1 more than a multiple of {d} (100 = 99 + 1, 10 = 9 + 1), so take out the 99s and 9s.",
                           f"The counters left equal the digit sum. Can they share into groups of {d}?"],
                          [f"Write the digits in boxes and add them.", f"Test the digit sum on the multiplication chart, column {d}."], say,
                          [PV4(n), MC(d)])
OD = lambda nums, d, say: _S([f"Make each number with place value counters.", f"The tens and hundreds always share into {d}s (10 is 2 fives, 5 twos). Look only at the ones counters.", "Can the ones share equally?"],
                             [f"Hundred square: shade the multiples of {d}. Look at the ones digits."], say, [HUN(multiples=d), PV4(nums[0])])
_add_support(L, {
    "prereq": [
        _S(["Make 96 counters in rows of 4.", "Count the rows: 24. None left over."], ["Number line: jumps of 4 from 80 to 96."], "“96 shares into 4s with none left: a multiple of 4.”",
           [{"k": "array", "rows": 24, "cols": 4}, {"k": "numberline", "from": 80, "to": 100, "step": 4, "jumps": [[80, 84, "+ 4"], [84, 88, "+ 4"], [88, 92, "+ 4"], [92, 96, "+ 4"]]}]),
        _S(["Put 5,462 on a place value chart with digit cards.", "Point to the right-hand column: ones. The card is 2."], ["Draw the chart; color the ones column."], "“The ones digit is the last digit.”", [PV4(5462)]),
        _S(["Write 8, 0 and 1 on 3 cards.", "Put out 8 counters, 0, then 1: count 9."], ["Draw 3 boxes: 8 + 0 + 1 = 9."], "“Add each digit, not the whole number.”", [PV4(801)]),
    ],
    "ido": [
        OD([2375], 5, "“10s always share into 5s, so only the ones digit decides: 0 or 5.”"),
        DS(513, 9, "“5 hundreds and 1 ten leave 5 and 1 after taking out 99s and 9s: 5 + 1 + 3 = 9. 9 shares into 3s and 9s.”"),
        _S(["Make 84 counters. Share into 2 rows: even.", "Share into 3 rows: 28 each.", "Both work, so 6 rows of 14 works."], ["Array 6 by 14."], "“6 = 2 × 3: both rules must be true.”",
           [{"k": "array", "rows": 6, "cols": 14}, MC(6)]),
    ],
    "wedo": [
        DS(63, 9, "“6 + 3 = 9: 63 shares into 9s. 5 + 7 = 12: 57 does not.”"),
        _S(["Make 92 counters. Halve: 46. Halve again: 23. No left over.", "Make 74. Halve: 37. 37 will not halve."], ["Bar of 92 in 4 parts: 23 each."], "“4 = 2 × 2: halve twice.”",
           [{"k": "barmodel", "mode": "share", "total": 92, "groups": 4, "each": "?", "answer": 23}, {"k": "barmodel", "mode": "share", "total": 74, "groups": 2, "each": "?", "answer": 37}]),
        _S(["Make 6 counters. Share into 2s: yes. Share into 4s: 2 left over."], ["Draw 6 dots in groups of 4: 1 group and 2 over."], "“6 is even but not divisible by 4: false.”",
           [{"k": "equalgroups", "groups": 1, "each": 4, "total": 6, "remainder": 2}]),
        _S(["Make 36 counters: rows of 3 work, rows of 4 work, rows of 12 work.", "Make 93: rows of 3 work; rows of 4 leave 1."], ["Arrays 3 × 12 and 4 × 9 for 36."], "“12 needs ÷ 3 and ÷ 4 both.”",
           [{"k": "array", "rows": 3, "cols": 12}, {"k": "array", "rows": 3, "cols": 31}]),
    ],
    "youdo": [
        OD([35, 52, 70, 91, 125], 5, "“Ones digit 0 or 5: divisible by 5.”"), OD([46, 73, 108, 251, 990], 2, "“Even ones digit: divisible by 2.”"),
        DS(261, 9, "“2 + 6 + 1 = 9: divisible by 9.”"), DS(7425, 9, "“Digit sum 18: ÷ 3 and ÷ 9. Ones digit 5: ÷ 5.”"),
        _S(["Test each number: digit sum for 3, halve twice for 4.", "Check 12 only when 3 and 4 both work."], ["Table with tick marks; 448: 4 + 4 + 8 = 16, not ÷ 3."], "“12 needs ÷ 3 and ÷ 4.”", [MC(12), PV4(448)]),
        _S(["For each number: is it even? Is the digit sum ÷ 3?", "Put a counter in each box that is yes. 2 counters: ÷ 6."], ["2-box checklist for 78, 94, 111, 126."], "“6 needs even AND ÷ 3.”",
           [MC(6), HUN(multiples=6)]),
        _S(["Make 15 counters. Share into 5s: yes. Share into 10s: 5 left over."], ["Hundred square: the 5s and the 10s. 15, 25, 35 are 5s but not 10s."], "“One example that breaks it is enough.”",
           [HUN(multiples=5), {"k": "equalgroups", "groups": 1, "each": 10, "total": 15, "remainder": 5}]),
        DS(315, 9, "“Digit sum 9: ÷ 3 and ÷ 9. Ends in 5: ÷ 5. Odd: not ÷ 2. Not 0: not ÷ 10.”"),
    ],
    "exit": [DS(702, 9, "“7 + 0 + 2 = 9: ÷ 3 and ÷ 9. Even and ÷ 3: ÷ 6.”"),
             _S(["Make 14 counters. Share into 4s: 2 left over."], ["Number line in 4s: 12, 16. 14 is not on it."], "“14 ends in 4 but is not divisible by 4.”",
                [{"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [14]}])],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we divide 72 by 8.", steps=["Think: 8 times what is 72?", "8 × 9 = 72.", "Write 9."],
         point="Division undoes multiplication: 72 shared into 8 groups is 9 each.", ell="Frame: “72 divided by 8 is ___.”", tier2="Multiplication chart: column 8, find 72.",
         watch="Writing 8 or 7. Response: “Check: 8 × 9 = 72.”", tools=[MC(8), {"k": "array", "rows": 9, "cols": 8}],
         support=_S(["Take 72 counters. Make rows of 8.", "Count the rows: 9."], ["Draw 72 as 9 rows of 8."], "“How many 8s make 72?”", [{"k": "array", "rows": 9, "cols": 8}])),
    _gd0(intro="In this box we convert 3 weeks to days.", steps=["1 week = 7 days.", "3 weeks = 3 × 7.", "Write 21."],
         point="Each week is 7 days, so 3 weeks is 3 groups of 7.", ell="Frame: “3 weeks is ___ days.”", tier2="A calendar: count 3 rows.",
         watch="Writing 10 or 30. Response: “1 week is 7 days.”", tools=[{"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}, {"k": "calendar", "month": "November", "days": 30}],
         support=_S(["On a calendar, run a finger along 3 full weeks.", "Count the days: 21."], ["Draw 3 bars of 7."], "“3 weeks is 3 groups of 7 days.”",
                    [{"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 7, "total": "?", "answer": 21}])),
    _gd0(intro="In this box we round 4.68 to the nearest tenth.", steps=["The tenths before and after: 4.6 and 4.7.", "Halfway is 4.65.", "4.68 is past halfway: 4.7."],
         point="We round to the closer tenth; 4.68 is 2 hundredths from 4.7.", ell="Frame: “4.68 is closer to ___.”", tier2="Number line 4.6 to 4.7 in hundredths.",
         watch="Writing 4.6 or 4.8. Response: “Look at the hundredths: 8 rounds up.”", tools=[{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": [4.6, 4.65, 4.7], "marks": [4.68]}],
         support=_S(["Show 4.68 with place value counters.", "8 hundredths is 5 or more: round up to 4.7."], ["Number line 4.6 to 4.7. Mark 4.68."], "“4.68 is closer to 4.7.”",
                    [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.68"}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": [4.6, 4.65, 4.7], "marks": [4.68]}])),
    _gd0(intro="In this box we find the perimeter of an 8 cm by 3 cm rectangle.", steps=["8 + 3 = 11.", "Double: 22.", "Write 22 cm."],
         point="The perimeter is the distance all the way around: 2 lengths and 2 widths.", ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the rectangle on squared paper.",
         watch="Writing 24 (area) or 11. Response: “Go all the way around.”", tools=[{"k": "grid", "cols": 10, "rows": 5}],
         support=_S(["Make the rectangle with 2 straws of 8 cm and 2 of 3 cm.", "Lay them in a line: 22 cm."], ["Draw it and label 8, 3, 8, 3."], "“8 + 3 + 8 + 3 = 22.”",
                    [{"k": "grid", "cols": 10, "rows": 5}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 22}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# multchart hundred pvchart array (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8}, {"k": "array", "rows": 9, "cols": 8}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 8, "area": 72, "answer": 9}],
        [{"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}, {"k": "calendar", "month": "November", "days": 30}],
        [{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": [4.6, 4.65, 4.7], "marks": [4.68]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.68"}, {"k": "zoomline", "n": "4.68", "round": "0.1"}],
        [{"k": "grid", "cols": 10, "rows": 5}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 22}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4}, {"k": "array", "rows": 24, "cols": 4}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5462}, {"k": "arrowcards", "n": "5462"}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5462]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 801}, {"k": "arrowcards", "n": "801"}, {"k": "numberline", "open": True, "from": 8, "to": 8, "jumps": [[8, 8, "+0"]]}],
    ],
    "ido": [
        [{"k": "hundred", "end": 100, "window": [1, 30]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2375}, {"k": "arrowcards", "n": "2375"}],
        [{"k": "multchart", "col": 9}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 513}],
        [{"k": "multchart", "col": 6}, {"k": "hundred", "start": 1, "end": 100, "multiples": 6}, {"k": "pvchart", "digits": "8", "cols": ["O"]}],
    ],
    "wedo": [
        [{"k": "multchart", "col": 9}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 63}],
        [{"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4}, {"k": "barbuilder", "story": "÷ 4: halve it. Is the half even? Check 92 and 74.", "target": {"mode": "share", "total": 92, "groups": 4, "each": "?", "answer": 23, "k": "barmodel"}}],
        [{"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4}, {"k": "array", "rows": 1, "cols": 4, "showTotal": True}],
        [{"k": "multchart", "col": 12}, {"k": "hundred", "start": 1, "end": 100, "multiples": 12}, {"k": "array", "rows": 3, "cols": 12}],
    ],
    "youdo": [
        [{"k": "multchart", "col": 5}, {"k": "hundred", "end": 100, "multiples": 5}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 35}],
        [{"k": "multchart", "col": 2}, {"k": "hundred", "end": 100, "multiples": 2}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 46}],
        [{"k": "multchart", "col": 9}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 261}],
        [{"k": "multchart", "col": 9}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7425}],
        [{"k": "multchart", "col": 12}, {"k": "hundred", "start": 1, "end": 100, "multiples": 12}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 448}],
        [{"k": "multchart", "col": 6}, {"k": "hundred", "end": 100, "multiples": 6}],
        [{"k": "multchart", "col": 5}, {"k": "hundred", "end": 100, "multiples": 5}, {"k": "array", "rows": 1, "cols": 10, "showTotal": True}],
        [{"k": "multchart", "col": 9}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 315}],
    ],
    "exit": [
        [{"k": "multchart", "col": 9}, {"k": "hundred", "start": 1, "end": 100, "multiples": 9}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 702}],
        [{"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4, "shade": [14, 34]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8}),
        ({"k": "equalgroups", "groups": 3, "each": 7, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 7, "total": "?", "answer": 21}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.68"}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": [4.6, 4.65, 4.7], "marks": [4.68]}),
        ({"k": "areatiles", "cols": 10, "rows": 5}, {"k": "grid", "cols": 10, "rows": 5}),
    ],
    "prereq": [
        ({"k": "counters", "n": 96, "rows": 4}, {"k": "numberline", "from": 80, "to": 100, "step": 4, "jumps": [[80, 84, "+ 4"], [84, 88, "+ 4"], [88, 92, "+ 4"], [92, 96, "+ 4"]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5462}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5462]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 801}, {"k": "numberline", "open": True, "from": 8, "to": 8, "jumps": [[8, 8, "+0"]]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2375}, {"k": "hundred", "end": 100, "multiples": 5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 513}, {"k": "multchart", "col": 9}),
        ({"k": "counters", "n": 84, "rows": 14}, {"k": "array", "rows": 6, "cols": 14}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 63}, {"k": "multchart", "col": 9}),
        ({"k": "barmodel", "mode": "share", "total": 92, "groups": 4, "each": "?", "answer": 23}, {"k": "multchart", "col": 4}),
        ({"k": "sharemat", "total": 4, "groups": 1, "mode": "share"}, {"k": "array", "rows": 1, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 36, "rows": 12}, {"k": "array", "rows": 3, "cols": 12}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 35}, {"k": "hundred", "end": 100, "multiples": 5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 46}, {"k": "hundred", "end": 100, "multiples": 2}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 261}, {"k": "multchart", "col": 9}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7425}, {"k": "multchart", "col": 9}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 448}, {"k": "multchart", "col": 12}),
        ({"k": "multchart", "col": 6}, {"k": "hundred", "end": 100, "multiples": 6}),
        ({"k": "sharemat", "total": 10, "groups": 1, "mode": "share"}, {"k": "hundred", "end": 100, "multiples": 5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 315}, {"k": "multchart", "col": 9}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 702}, {"k": "multchart", "col": 9}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [14]}, {"k": "multchart", "col": 4}),
    ],
})
