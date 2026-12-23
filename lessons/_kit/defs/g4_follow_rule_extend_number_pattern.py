"""G4 · Follow a given rule to extend a number pattern (custom CCSS lesson #35, 4.OA.C.5).
No White Rose step teaches this. Sources: CCSS 4.OA.C.5 and its Essential Element M.EE.4.OA.5 ("Use repeating
patterns to make predictions": predict the next number on a number line with "add 2"), and the MW4K sheets the site
lists (Patterns 03 "Showing pattern" jumps on a number line, Patterns 05 growing and shrinking number series),
reworded and redrawn: jump number lines and pattern tracks with the rule on arcs."""
from lessons import BOX, SBOX, choices, yes_no, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import strack, hopline, row, col

T = strack
H = hopline
P = lambda *s: col(*s, gap=12)

L = dict(
    id="G4_Follow_a_given_rule_to_extend_a_number_pattern", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "multchart", "counters"],
    grade="Grade 4",
    title="Follow a given rule to extend a number pattern",
    ican="I can follow a rule to find the next numbers in a pattern.",
    ccss="4.OA.C.5",
    wrm="Custom CCSS lesson · #35",
    warm_domains=["Place value", "Fractions", "Measure", "Time"],
    warm=[
        dict(low=dict(q=f'The value of the 7 in 5,742 is<p class="big">{SBOX}</p>', a="700", slide="The value of the 7 in 5,742 is ___"),
             high=dict(q=f'The value of the 4 in 346,018 is<p class="big">{SBOX}</p>', a="40,000", slide="The value of the 4 in 346,018 is ___")),
        dict(low=dict(q=f'<p class="big">1/2 = {SBOX}/4</p>', a="2 (2/4)", slide="1/2 = ___/4"),
             high=dict(q=f'<p class="big">2/3 = {SBOX}/6</p>', a="4 (4/6)", slide="2/3 = ___/6")),
        dict(low=dict(q=f'A rectangle is 6 cm by 4 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="20 cm", slide="A rectangle is 6 cm by 4 cm. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle is 15 m by 9 m. Perimeter =<p class="big">{SBOX} m</p>', a="48 m", slide="A rectangle is 15 m by 9 m. Perimeter = ___ m")),
        dict(low=dict(q=f'Write quarter past 7 in digits.<p class="big">{SBOX}</p>', a="7:15", slide="Write quarter past 7 in digits. ___"),
             high=dict(q=f'Write quarter to 9 in digits.<p class="big">{SBOX}</p>', a="8:45", slide="Write quarter to 9 in digits. ___")),
    ],
    prereq=[
        dict(q=f'Count in 5s. Write the next 2 numbers. {T(["15", "20", None, None], cw=60, ch=54, fs=26)}', a="25, 30", slide="Count in 5s: 15, 20, ___, ___"),
        dict(q=f'<p class="big">47 + 6 = {SBOX}</p>', a="53", slide="47 + 6 = ___"),
        dict(q=f'<p class="big">60 − 8 = {SBOX}</p>', a="52", slide="60 − 8 = ___"),
    ],
    intro=dict(
        vocab=[("pattern", "numbers that follow a rule"), ("rule", "what you do each time, like add 3"), ("term", "one number in the pattern")],
        svg=T(["4", "7", "10", "13", "16"], rule="+ 3"),
        rule="Start at the first number. Do the rule each time. Check: the jump is the same every time.",
        stem="The rule is ___. The next number is ___ because ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Start at 6. Add 2 each time.", svg=P(H(6, 18, start=6, jump=2, hops=2, w=420, fs=22), T(["6", "8", "10", None, None, None], rule="+ 2", cw=58, gap=10, fs=28)),
             a="6, 8, 10, 12, 14, 16",
             notes="SAY: 'The rule is add 2. Start at 6.' Jump on the line: 8, 10. THINK ALOUD: '10 + 2 = 12.' Write it. Keep going: 14, 16. CHECK: 'Every jump is 2.'"),
        dict(prompt="Start at 71. Subtract 4 each time.", svg=T(["71", "67", None, None, None], rule="− 4", cw=72), a="71, 67, 63, 59, 55",
             notes="SAY: 'Subtract means the numbers get smaller.' 67 − 4 = 63. Then 59, 55. ASK: 'Are the numbers getting bigger or smaller?' (Smaller.)"),
        dict(prompt="Start at 3. Multiply by 2 each time.", svg=T(["3", "6", "12", None, None], rule="× 2", cw=72), a="3, 6, 12, 24, 48",
             notes="SAY: 'A rule can be times too. × 2 means double.' 12 × 2 = 24. 24 × 2 = 48. ASK: 'Is the jump the same size each time?' (No: × 2 makes bigger jumps. The RULE stays the same.)"),
    ],
    wedo=[
        dict(prompt="Start at 18. Add 8 each time.", svg=P(H(18, 58, step=2, label_every=5, start=18, jump=8, hops=1, w=420, fs=22), T(["18", None, None, None, None, None], rule="+ 8", cw=58, gap=10, fs=28)),
             a="18, 26, 34, 42, 50, 58",
             notes="Partner A jumps on the line; partner B writes the number. Both say: 'The rule is add 8. The next number is 26 because 18 + 8 = 26.'"),
        dict(prompt="Start at 60. Subtract 10 each time.", svg=T(["60", "50", "40", None, None], rule="− 10", cw=72), a="30, 20",
             notes="ASK: 'Which digit changes when we subtract 10?' (The tens.) 40, 30, 20."),
        dict(prompt="Find the rule. Then extend the pattern.", svg=T(["27", "25", "23", "21", None, None], rules=[None, None, None, "", ""], cw=66), a="Rule: subtract 2. 19, 17",
             notes="ASK: 'What happens from 27 to 25?' (− 2.) 'And 25 to 23?' (− 2.) 'Same every time: the rule is subtract 2.' 21 − 2 = 19, 19 − 2 = 17."),
        dict(prompt="Wafa says, “The rule is add 5: 5, 10, 15, 21.” Circle the wrong jump. Complete.", svg=T(["5", "10", "15", "21"], rule="+ 5", cw=72),
             work=choices(["5 to 10", "10 to 15", "15 to 21"]) + f'<p class="frame">The 4th number should be {BOX}</p>', a="The jump from 15 to 21 is + 6. The 4th number should be 20.",
             notes="Check each jump aloud: 5 to 10 (+ 5), 10 to 15 (+ 5), 15 to 21 (+ 6!). Circle 15 to 21. SAY: 'Check every jump is the rule. 15 + 5 = 20, so the 4th number should be 20.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Start at 5. Add 5 each time.", svg=T(["5", "10", None, None, None], rule="+ 5", cw=72), a="15, 20, 25"),
        dict(stars=1, prompt="Start at 40. Subtract 2 each time.", svg=T(["40", "38", None, None, None], rule="− 2", cw=72), a="36, 34, 32"),
        dict(stars=1, prompt="Start at 12. Add 2 each time.", svg=P(H(12, 20, start=12, jump=2, hops=1, w=400, fs=22), T(["12", None, None, None, None], rule="+ 2", cw=66, gap=12)),
             a="14, 16, 18, 20"),
        dict(stars=2, prompt="Start at 77. Subtract 7 each time.", svg=T(["77", "70", None, None, None], rule="− 7", cw=72), a="63, 56, 49"),
        dict(stars=2, prompt="Find the rule. Then extend the pattern.", svg=T(["3", "6", "9", "12", None, None], rules=[None, None, None, "", ""], cw=66), a="Rule: add 3. 15, 18"),
        dict(stars=2, prompt="Start at 4. Multiply by 2 each time.", svg=T(["4", "8", None, None, None], rule="× 2", cw=72), a="16, 32, 64"),
        dict(stars=3, prompt="Find the missing numbers.", svg=T(["48", "45", None, "39", None, "33"], cw=62), a="Rule: subtract 3. 42 and 36"),
        dict(stars=3, prompt="A pattern starts at 7. The rule is add 4. Will 30 be in the pattern?", svg=T(["7", "11", None, None, None, None], rule="+ 4", cw=62),
             work=yes_no() + f'<p class="frame">because {BOX}</p>', a="No: 7, 11, 15, 19, 23, 27, 31 (it jumps from 27 to 31)."),
    ],
    exit=[
        dict(wide=True, work="", prompt="Start at 9. Add 6 each time.", svg=T(["9", None, None, None, None], rule="+ 6"), a="15, 21, 27, 33"),
        dict(wide=True, work=f'<p class="frame">The rule is {BOX}</p>', prompt="Find the rule. Write the next number.", svg=T(["50", "46", "42", "38", None], cw=72), a="Subtract 4. 34"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
from lessons import lines as _lines0
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Start at 8. Add 4 each time.", svg=T(["8", "12", None, None, None], rule="+ 4", cw=72), a="16, 20, 24"),
    dict(stars=1, extra=True, prompt="Start at 90. Subtract 10 each time.", svg=T(["90", "80", None, None, None], rule="− 10", cw=72), a="70, 60, 50"),
    dict(stars=2, extra=True, prompt="Find the rule. Then extend the pattern.", svg=T(["35", "31", "27", "23", None, None], rules=[None, None, None, "", ""], cw=66),
         a="Rule: subtract 4. 19, 15"),
    dict(stars=2, extra=True, prompt="Start at 1. Multiply by 3 each time.", svg=T(["1", "3", None, None, None], rule="× 3", cw=72), a="9, 27, 81"),
    dict(stars=3, extra=True, prompt="Omar has QR 6. He saves QR 6 more each week. Will he have exactly QR 40? Explain why.",
         svg=T(["6", "12", None, None, None, None], rule="+ 6", cw=62), work=yes_no() + _lines0(1),
         a="No: 6, 12, 18, 24, 30, 36, 42 (it jumps from 36 to 42)."),
]

# ---------- Custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.OA.C.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number pattern follows a rule; start at the first term and apply the same rule every time to find the next terms: “The rule is ___. The next number is ___ because ___.”</p>
<div class="dnm"><b>Do not miss:</b> the SAME rule every time. Check every jump, not just the first one.</div>
<h4>Key model</h4><p>Jumps on a number line, then a pattern track with the rule on every arc.</p>
<h4>Avoid</h4><p>Two-step rules and finding features (next lesson). Big numbers before the routine is secure.</p>
<h4>SPED access (M.EE.4.OA.5)</h4><p>Predict the next number on a number line with “add 2”; copy and continue a pattern before predicting.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, fractions, measure, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Skip count in 5s.</li><li>Add a 1-digit number across 10.</li><li>Subtract a 1-digit number across 10.</li></ul>
<div class="dnm"><b>Gate:</b> if adding or subtracting across 10 is not secure, use a number line for every step today.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pattern</b> = numbers that follow a rule</li><li><b>rule</b> = what you do each time</li><li><b>term</b> = one number in the pattern</li></ul>
<h4>Teacher words</h4><ul><li>“What is the rule? Where do we start?”</li><li>“Do the rule. What is the next term?”</li><li>“Is the jump the same every time?”</li></ul>
<h4>Routine</h4><p>Read the start, read the rule, do the rule, write the term, check the jump.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add 2 from 6 with jumps, then a track.</li><li>Subtract 4 from 71: numbers get smaller.</li><li>Multiply by 2 from 3: the rule can be ×.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the rule to the start every time (6 + 2, 6 + 2):</b> “Do the rule to the LAST number.”</li><li><b>Counts on in ones:</b> “The rule says jumps of 2.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A jumps or says the calculation; partner B writes the term; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Wafa (15 to 21):</b> “Check every jump.”</li><li><b>Rule not stated:</b> find the jump between two terms, then check another pair.</li></ul>
<h4>If stuck</h4><p>A number line under the track. A hundred square for + 10 / − 10.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add and subtract rules on a track. Leave × 2 and the ★★★ problems until the routine is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>9, 15, 21, 27, 33. Shows: applies a given rule.</li><li>Subtract 4, then 34. Shows: finds a rule and extends.</li></ul>
<h4>Show call</h4><p>“Start at 3, add 5. Will 40 be in the pattern?” (No: 38, 43.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The rule is ___. The next number is ___ because ___ + ___ = ___.”</p><h4>Support</h4><p>Number lines, a hundred square and a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a place value chart and a clock ready.")
L["learn_guide"] = _gd(point="Same rule, every time, from the last term.",
                       ell="Pre-teach 3 words: pattern, rule, term. Point to the arc: “the rule”; to a box: “a term”.",
                       student="“The rule is ___. The next number is ___ because ___.” Rehearse: choral, partner, alone.",
                       tier2="Jump on a number line before writing on the track (M.EE.4.OA.5: predict with add 2).")
for p, g in zip(L["prereq"], [
    _gd(point="Skip count in 5s.", say="“15, 20…”",
        ell="Choral count in 5s with claps.", tier2="Use a hundred square: every 5th square.",
        watch="Writing 21, 22. Response: “Count in 5s, not 1s.”",
        stuck="Gate: if skip counting is not secure, count in 2s and 5s on a hundred square first."),
    _gd(point="Add across 10.", say="“47 + 3 = 50, then 3 more.”",
        ell="Frame: “47 plus 6 is ___.”", tier2="Jump on a number line.",
        watch="Writing 413. Response: “Add the ones: 7 + 6 = 13. 1 ten more.”"),
    _gd(point="Subtract across 10.", say="“60 − 8: back to 52.”",
        ell="Frame: “60 minus 8 is ___.”", tier2="Count back on a number line.",
        watch="Writing 48. Response: “Count back 8 from 60.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Apply an add rule from the start.", say="“The rule is add 2. Start at 6.”",
        student="“The next number is 12 because 10 + 2 = 12.”",
        ell="Point to the arc and say “add 2” each time.", tier2="Jump with a finger on the line.",
        steps="1. Start at 6. 2. Add 2: 8, 10. 3. 10 + 2 = 12. 4. Keep going. 5. Check each jump.",
        watch="Writing 8, 8, 8 (adding to 6 each time). Response: “Add to the LAST number.”"),
    _gd(point="A subtract rule makes the numbers smaller.", say="“Subtract 4 each time.”",
        student="“The next number is 63 because 67 − 4 = 63.”",
        ell="Gesture down for smaller.", tier2="Count back 4 on a number line.",
        steps="1. Start at 71. 2. Subtract 4: 67. 3. 67 − 4 = 63. 4. Keep going.",
        watch="Adding 4. Response: “Read the sign on the arc: minus.”"),
    _gd(point="A rule can be ×.", say="“× 2 means double.”",
        student="“The next number is 24 because 12 × 2 = 24.”",
        ell="Pre-teach “double” = × 2.", tier2="Use a multiplication chart for × 2.",
        steps="1. Start at 3. 2. Double: 6, 12. 3. 12 × 2 = 24. 4. 24 × 2 = 48.",
        watch="Adding 6 (the first jump). Response: “The rule is × 2, not + 6.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add 8 with jumps.", say="“Jump 8, then write.”", student="“The next number is 26 because 18 + 8 = 26.”",
        ell="Partner A jumps, partner B writes.", tier2="Count the jump on the line in 2s.",
        watch="Counting the start as 1. Response: “Count the jumps, not the start.”"),
    _gd(point="Subtract 10: only the tens change.", say="“Which digit changes?”", student="“60, 50, 40, 30, 20.”",
        ell="Frame: “The tens digit goes down by 1.”", tier2="Use a hundred square: up one row.",
        watch="Writing 39. Response: “Subtract 10, not 1.”"),
    _gd(point="Find the rule from two terms, then check.", say="“What happens each time?”", student="“The rule is subtract 2.”",
        ell="Frame: “From ___ to ___ is ___.”", tier2="Write the jump in each top box first.",
        watch="Writing + 2. Response: “Are the numbers getting bigger or smaller?”"),
    _gd(point="Check every jump (Wafa).", say="“Check each jump against the rule.”", student="“The jump from 15 to 21 is + 6. The 4th number should be 20.”",
        ell="Frame: “The 4th number should be ___.”", tier2="Write each jump above the arc.",
        watch="Missing the error. Response: “Check 15 to 21. Is it + 5?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Add 5 rule.",
        steps="1. Start at 10. 2. Add 5. 3. Write it. 4. Add 5 again.",
        tell="“Add to the last number, not the first.”", ell="Frame: “The next number is ___ because ___.”",
        tier2="Hundred square: every 5th square.", watch="Writing 15, 15, 15. Response: “Add to the last number.”"),
    _gd(point="Subtract 2 rule.",
        steps="1. Start at 38. 2. Subtract 2. 3. Write it. 4. Repeat.",
        tell="“The numbers get smaller.”", ell="Frame: “38 minus 2 is ___.”",
        tier2="Count back on a number line.", watch="Writing 40, 42. Response: “Read the sign: minus.”"),
    _gd(point="Hop, then write.",
        steps="1. Jump + 2 on the line. 2. Write where you land. 3. Repeat to 20.",
        tell="“Each jump is 2 jumps of 1 on this line.”", ell="Frame: “12 plus 2 is ___.”",
        tier2="Finger on each jump.", watch="Jumping 1. Response: “The rule is 2.”"),
    _gd(point="★★ Subtract 7 rule.",
        steps="1. 70 − 7 = 63. 2. 63 − 7 = 56. 3. 56 − 7 = 49.",
        tell="“Use your 7 times table backwards.”", ell="Frame: “70 minus 7 is ___.”",
        tier2="Multiplication chart: the 7s column.", watch="Writing 64. Response: “70 − 7: back 7, not 6.”"),
    _gd(point="★★ Find the rule, then extend.",
        steps="1. Find each jump: + 3. 2. Check every jump. 3. 12 + 3 = 15. 4. 15 + 3 = 18.",
        tell="“Write the jump in the top boxes first.”", ell="Frame: “The rule is ___.”",
        tier2="Count on in 3s with fingers.", watch="Writing + 4 from 12. Response: “Use the same rule.”"),
    _gd(point="★★ A × 2 rule.",
        steps="1. 8 × 2 = 16. 2. 16 × 2 = 32. 3. 32 × 2 = 64.",
        tell="“× 2 is double. The jumps get bigger.”", ell="Frame: “Double 8 is ___.”",
        tier2="Double with counters or tens and ones.", watch="Adding 4 each time. Response: “The rule is × 2.”"),
    _gd(point="★★★ Find the rule from a gap.", student="“The rule is subtract 3, so 42 and 36.”",
        steps="1. 48 to 45: − 3. 2. Check 39 to 33: − 6 over two jumps. 3. Fill 42 and 36.",
        tell="“Find the rule from the two numbers next to each other.”", ell="Frame: “The rule is ___.”",
        tier2="Number line from 30 to 50.", watch="Writing 44. Response: “The rule is − 3, not − 1.”",
        reveals="Finds a rule with gaps."),
    _gd(point="★★★ Predict: is a number in the pattern?", student="“No. It goes 27, 31, so it skips 30.”",
        steps="1. Extend: 15, 19, 23, 27, 31. 2. Is 30 there? 3. Explain.",
        tell="“Keep going past 30, then look.”", ell="Frame: “No, because it jumps from ___ to ___.”",
        tier2="Jump on a number line to 31.", watch="Saying yes because 30 is close. Response: “Is 30 one of the terms?”",
        reveals="Uses the rule to predict."),
    _gd(point="Add 4 rule.",
        steps="1. Start at 12. 2. Add 4: 16. 3. Add 4 again: 20. 4. Then 24.",
        tell="“Add to the last number, not the first.”", ell="Frame: “12 plus 4 is ___.”",
        tier2="Count on 4 on a number line.", watch="Writing 16, 16, 16. Response: “Add to the last number.”"),
    _gd(point="Subtract 10 rule.",
        steps="1. Start at 80. 2. Subtract 10: 70. 3. Then 60. 4. Then 50.",
        tell="“− 10: only the tens digit changes.”", ell="Frame: “80 minus 10 is ___.”",
        tier2="Hundred square: go up one row.", watch="Writing 79. Response: “Subtract 10, not 1.”"),
    _gd(point="★★ Find the rule, then extend.", student="“The rule is subtract 4, so 19 and 15.”",
        steps="1. 35 to 31: − 4. 2. Check 31 to 27 and 27 to 23: − 4. 3. 23 − 4 = 19. 4. 19 − 4 = 15.",
        tell="“Write the jump in the top boxes first.”", ell="Frame: “The rule is ___.”",
        tier2="Count back 4 on a number line.", watch="Writing + 4. Response: “Are the numbers getting bigger or smaller?”"),
    _gd(point="★★ A × 3 rule.",
        steps="1. 3 × 3 = 9. 2. 9 × 3 = 27. 3. 27 × 3 = 81.",
        tell="“× 3 means 3 groups of the last number.”", ell="Frame: “3 times 9 is ___.”",
        tier2="Multiplication chart: the 3s column.", watch="Adding 2 each time (5, 7, 9). Response: “The rule is × 3, not + 2.”"),
    _gd(point="★★★ Predict: is a number in the pattern?", student="“No. It goes 36, 42, so it skips 40.”",
        steps="1. Extend: 18, 24, 30, 36, 42. 2. Is 40 there? 3. Explain.",
        tell="“Keep going past 40, then look.”", ell="Frame: “No, because it jumps from ___ to ___.”",
        tier2="Count in 6s on a hundred square.", watch="Saying yes because 40 is close. Response: “Is 40 one of the numbers?”",
        reveals="Uses the rule to predict in a money context."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Apply a given rule.", ell="Read the prompt aloud. Frame: “The next number is ___.”",
        tier2="Allow a number line.", watch="Writing 15, 15… Response: “Add to the last number.”",
        reveals="Applies + 6 four times: 15, 21, 27, 33."),
    _gd(point="Find the rule and extend.", ell="Frame: “The rule is ___.”",
        tier2="Allow a hundred square.", watch="Writing add 4. Response: “Bigger or smaller?”",
        reveals="Finds subtract 4 and writes 34."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from lessons import lines as _lines
from defs._yb28 import upgrade28, swap, Wm, calc, fr, mc, tf_rows, fillpics

JL = lambda start, step, n, lo=None, hi=None: {"k": "numberline", "from": lo if lo is not None else min(start, start + step * n),
                                               "to": hi if hi is not None else max(start, start + step * n),
                                               "jumps": [[start + step * i, start + step * (i + 1), f"{'+' if step > 0 else '−'} {abs(step)}"] for i in range(n)]}
RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": list(ins)}
swap(L, "youdo", 1, dict(stars=1, prompt="Start at 40. Subtract 2 each time. Which is the 4th number? Circle it.",
                          svg=T(["40", "38", None, None], rule="− 2", cw=72), work=mc(["34", "32", "36", "30"]), a="a) 34 (40, 38, 36, 34)"),
     intro="In this problem we find the 4th number and circle it.", point="★ Subtract 2 each time: 40, 38, 36, 34. The 4th number is 34.",
     steps="1. Write 36 in box 3. 2. Write 34 in box 4. 3. Circle the 4th number: 34.",
     tell="“Count the boxes: the 4th box is the 4th number.”", ell="Teach “4th”: point and count “1st, 2nd, 3rd, 4th”.",
     tier2="Number line: start at 40, jump back 2 three times.", watch="Circling 32 (one jump too many). Response: “40 is the 1st number. Count again.”",
     tools=[JL(40, -2, 3, 30, 42)])
swap(L, "youdo", 5, dict(stars=2, prompt="Does each pattern follow its rule? Circle True or False.",
                          work=tf_rows("Start at 5. Add 5: 5, 10, 15, 20", "Start at 30. Subtract 3: 30, 27, 23, 21", "Start at 2. Multiply by 2: 2, 4, 8, 16"),
                          a="True. False (30, 27, 24, 21). True.", wide=True),
     intro="In this problem we check if each pattern follows its rule.", point="★★ Check every jump: one wrong jump makes it False (27 to 23 is − 4, not − 3).",
     steps="1. Read the rule. 2. Do the rule to each number. 3. Every jump right: True. One jump wrong: False.",
     tell="“Check every jump, not only the first one.”", ell="Teach True = right, False = not right.",
     tier2="Number line for each pattern; draw each jump.", watch="Calling the 2nd pattern True after the first jump. Response: “Check 27 to 23. Is that − 3?”",
     tools=[JL(30, -3, 3, 18, 32), RT("× 2", (1, 2, 3, 4))])
L["youdo"][7]["work"] = yes_no() + _lines(1)
L["youdo"][7]["prompt"] = "A pattern starts at 7. The rule is add 4. Will 30 be in the pattern? Explain why."

upgrade28(L,
    warm4=[
        Wm(calc("6 × 8 ="), "48", "6 × 8 = ___", "Times facts", "fluency", calc=True),
        Wm(f'A rectangle is 6 cm long and 4 cm wide. Find the perimeter.{fr("{B} cm")}', "20 cm", "A rectangle is 6 cm by 4 cm. Find the perimeter.", "Perimeter", "last week"),
        Wm(f'Round 4,682 to the nearest 1,000.{fr("{B}")}', "5,000", "Round 4,682 to the nearest 1,000.", "Rounding", "last month"),
        Wm(f'Write quarter to 9 in digits.{fr("{B}")}', "8:45", "Write quarter to 9 in digits.", "Time", "last term"),
    ],
    student_intro="In this lesson we will follow a rule. We start at the first number and do the rule each time.",
    warm_tier2="Multiplication chart for box 1; squared paper for box 2; number line for box 3; a clock for box 4.",
    intros=dict(
        prereq=["In this problem we count in 5s.", "In this problem we add 6 to 47.", "In this problem we subtract 8 from 60."],
        ido=["In this problem we add 2 each time from 6.", "In this problem we subtract 4 each time from 71.", "In this problem we multiply by 2 each time from 3."],
        wedo=["In this problem we add 8 each time from 18.", "In this problem we subtract 10 each time from 60.",
              "In this problem we find the rule, then extend.", "In this problem we find Wafa's mistake."],
        youdo=["In this problem we add 5 each time.", "", "In this problem we add 2 each time from 12.", "In this problem we subtract 7 each time from 77.",
               "In this problem we find the rule, then extend.", "", "In this problem we find the missing numbers.", "In this problem we decide if 30 is in the pattern.",
               "In this problem we add 4 each time from 8.", "In this problem we subtract 10 each time from 90.",
               "In this problem we find the rule, then extend.", "In this problem we multiply by 3 each time from 1.",
               "In this problem we decide if Omar will have exactly QR 40."],
        exit=["In this problem we add 6 each time from 9.", "In this problem we find the rule and the next number."]),
    tools=dict(
        prereq=[[JL(15, 5, 2, 10, 35)], [JL(47, 3, 2, 45, 55)], [JL(60, -8, 1, 50, 62)]],
        ido=[[JL(6, 2, 5, 4, 18)], [JL(71, -4, 4, 50, 72)], [RT("× 2", (1, 2, 3, 4, 5)), {"k": "multchart", "col": 2}]],
        wedo=[[JL(18, 8, 5, 15, 60)], [JL(60, -10, 4, 10, 60), {"k": "hundred", "shade": [60, 50, 40, 30, 20]}], [JL(27, -2, 5, 15, 28)], [JL(5, 5, 3, 0, 25)]],
        youdo=[[JL(5, 5, 4, 0, 30), {"k": "hundred", "multiples": 5, "window": [1, 30]}], None, [JL(12, 2, 4, 10, 22)], [JL(77, -7, 4, 45, 80), {"k": "multchart", "col": 7}],
               [JL(3, 3, 5, 0, 20), {"k": "hundred", "multiples": 3, "window": [1, 20]}], None, [JL(48, -3, 5, 30, 50)],
               [JL(7, 4, 6, 5, 32), {"k": "hundred", "shade": [7, 11, 15, 19, 23, 27, 31], "window": [1, 40]}],
               [JL(8, 4, 4, 5, 26)], [JL(90, -10, 4, 40, 92), {"k": "hundred", "shade": [90, 80, 70, 60, 50]}], [JL(35, -4, 5, 12, 36)],
               [RT("× 3", (1, 3, 9, 27)), {"k": "multchart", "col": 3}],
               [JL(6, 6, 6, 0, 45), {"k": "hundred", "shade": [6, 12, 18, 24, 30, 36, 42], "window": [1, 50]}]],
        exit=[[JL(9, 6, 4, 5, 35)], [JL(50, -4, 4, 30, 52)]]))
fillpics(L)


# ---------- QA qw5 b03 (27 Nov): Visual / concrete support card on every problem, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def HOP(start, step, n, lo, hi, why=None):
    """support card for an add / subtract rule: jump a counter on a floor or table number line."""
    nums = [start + step * i for i in range(n + 1)]
    sgn = "+" if step > 0 else "−"
    return SP([f"Put a counter on {start} on a number line.", f"Jump {sgn} {abs(step)} each time. Say each landing number.", "Write each one in the next box."],
              [f"Draw {n} jumps of {sgn} {abs(step)} from {start}.", "Land on " + ", ".join(map(str, nums[1:])) + "."],
              why or f"“The rule is the same every jump: {sgn} {abs(step)} from the last number.”", [JL(start, step, n, lo, hi)])


SUPP = {
    "prereq": [HOP(15, 5, 2, 10, 35, "“Count in 5s: each jump is 5.”"),
               SP(["Make 47 with 4 tens and 7 ones. Add 6 ones.", "13 ones: exchange 10 for 1 ten. 53."], ["Number line: 47 + 3 = 50, + 3 = 53."], "“Make 50 first, then add the rest.”", [JL(47, 3, 2, 45, 55), {"k": "pvchart", "digits": 47, "cols": ["T", "O"]}]),
               SP(["Make 60 with 6 tens. Exchange 1 ten for 10 ones.", "Take 8 ones: 52."], ["Number line: count back 8 from 60."], "“60 take away 8 is 52.”", [JL(60, -8, 1, 50, 62), {"k": "pvchart", "digits": 60, "cols": ["T", "O"]}])],
    "ido": [HOP(6, 2, 5, 4, 18), HOP(71, -4, 4, 50, 72, "“Subtract makes the numbers smaller: − 4 every jump.”"),
            SP(["Make 3 counters. Double: put the same again: 6.", "Double 6: 12. Double 12: 24. Double 24: 48."], ["Draw bars that double: 3, 6, 12, 24, 48."], "“× 2 is the same rule, but the jumps get bigger.”", [RT("× 2", (3, 6, 12, 24)), {"k": "counters", "n": 12}])],
    "wedo": [HOP(18, 8, 5, 15, 60), HOP(60, -10, 4, 10, 60, "“− 10: the tens digit goes down by 1.”"),
             SP(["Put counters on 27, 25, 23, 21 on a number line.", "Count the gap each time: 2 back."], ["Write − 2 on each arc.", "Jump on: 19, 17."], "“Find the jump, check it every time, then use it.”", [JL(27, -2, 5, 15, 28)]),
             SP(["Jump + 5 from 5 on a number line: 10, 15, 20.", "Put a red counter on 21: it is not a landing."], ["Write the jump on each arc: 5, 5, 6.", "The 6 is wrong: 15 + 5 = 20."], "“Check every jump against the rule.”", [JL(5, 5, 3, 0, 25)])],
    "youdo": [HOP(5, 5, 4, 0, 30), HOP(40, -2, 3, 30, 42, "“The 4th number is 3 jumps from 40.”"), HOP(12, 2, 4, 10, 22), HOP(77, -7, 4, 45, 80, "“− 7 each time: the 7s backwards.”"),
              SP(["Put counters on 3, 6, 9, 12 on a number line.", "Each gap is 3: jump on to 15, 18."], ["Write + 3 on each arc. Draw 2 more jumps."], "“Find the jump, then keep going.”", [JL(3, 3, 5, 0, 20)]),
              SP(["Jump each pattern on a number line.", "Put a red counter where a jump is the wrong size."], ["Write the jump on each arc: 30 to 27 is 3, 27 to 23 is 4."], "“One wrong jump makes it False.”", [JL(30, -3, 3, 18, 32), RT("× 2", (1, 2, 4, 8))]),
              SP(["Put counters on 48 and 45: the gap is 3.", "Jump back 3 from 45: 42, 39, 36, 33."], ["Draw − 3 jumps from 48 to 33. Fill the gaps."], "“Find the rule from 2 numbers side by side.”", [JL(48, -3, 5, 30, 50)]),
              SP(["Jump + 4 from 7: 11, 15, 19, 23, 27, 31.", "Put a red counter on 30: no jump lands there."], ["Shade the pattern on a 100 square. 30 is not shaded."], "“27 + 4 = 31, so the pattern jumps over 30.”", [JL(7, 4, 6, 5, 32), {"k": "hundred", "shade": [7, 11, 15, 19, 23, 27, 31], "window": [1, 40]}]),
              HOP(8, 4, 4, 5, 26), HOP(90, -10, 4, 40, 92, "“− 10: the tens digit goes down by 1.”"),
              SP(["Put counters on 35, 31, 27, 23 on a number line.", "Each gap is 4 back: jump on to 19, 15."], ["Write − 4 on each arc. Draw 2 more jumps."], "“Find the jump, check it every time, then use it.”", [JL(35, -4, 5, 12, 36)]),
              SP(["Make 1 counter. Make 3 groups of it: 3.", "3 groups of 3: 9. 3 groups of 9: 27. 3 groups of 27: 81."], ["Write each number in a × 3 table: 1, 3, 9, 27, 81."], "“× 3 is the same rule every time, but the jumps get bigger.”", [RT("× 3", (1, 3, 9, 27)), {"k": "counters", "n": 27}]),
              SP(["Put QR 6 in coins down each week: 6, 12, 18, 24, 30, 36, 42.", "Put a red counter on 40: no week lands there."], ["Shade the 6s on a 100 square. 40 is not shaded."], "“36 + 6 = 42, so Omar jumps over QR 40.”", [JL(6, 6, 6, 0, 45), {"k": "hundred", "shade": [6, 12, 18, 24, 30, 36, 42], "window": [1, 50]}])],
    "exit": [HOP(9, 6, 4, 5, 35), SP(["Put counters on 50, 46, 42, 38.", "Each gap is 4 back. Jump once more: 34."], ["Write − 4 on each arc."], "“The rule is subtract 4.”", [JL(50, -4, 4, 30, 52)])],
}
for sec, cards in SUPP.items():
    assert len(cards) == len(L[sec])
    for p, c in zip(L[sec], cards):
        p["guide"] = p["guide"] + _gd(support=c)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 by 8.", steps=["Think 5 × 8 = 40.", "Add 1 more 8: 48."], point="6 × 8 is 5 eights and 1 more eight.",
        ell="Frame: “6 groups of 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 42 or 54. Response: “5 eights is 40. Add 8.”",
        tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        support=SP(["Make 6 rows of 8 counters.", "Cover 1 row: 40. Add it back: 48."], ["Draw a 6 by 8 array. Split after 5 rows."], "“5 eights and 1 more eight.”", [{"k": "array", "rows": 6, "cols": 8}])),
    _gd(intro="In this box we find the perimeter of a 6 cm by 4 cm rectangle.", steps=["Sides: 6, 4, 6, 4.", "6 + 4 = 10. 10 + 10 = 20 cm."], point="Perimeter is the distance all the way around: add all 4 sides.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Trace the sides with a finger.", watch="Writing 24 (area) or 10 (2 sides). Response: “Go all the way around.”",
        tools=[{"k": "grid", "cols": 6, "rows": 4}],
        support=SP(["Make the rectangle with 6 cm and 4 cm strips.", "Walk a finger around: 6, 4, 6, 4."], ["Draw it on squared paper. Label all 4 sides."], "“Around the outside: 6 + 4 + 6 + 4 = 20.”", [{"k": "grid", "cols": 6, "rows": 4}])),
    _gd(intro="In this box we round 4,682 to the nearest 1,000.", steps=["4,682 is between 4,000 and 5,000.", "Halfway is 4,500.", "4,682 is past halfway: 5,000."], point="Round to the thousand that is closer on the number line.",
        ell="Frame: “4,682 is closer to ___.”", tier2="Number line 4,000 to 5,000.", watch="Writing 4,000 or 4,700. Response: “Which thousand is closer?”",
        tools=[{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4682]}],
        support=SP(["Build 4,682 with place value counters.", "6 hundreds is more than half a thousand."], ["Draw 4,000 to 5,000. Mark 4,500 and 4,682."], "“Past halfway, so it rounds up to 5,000.”", [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4682]}, {"k": "pvchart", "digits": "4,682"}])),
    _gd(intro="In this box we write quarter to 9 in digits.", steps=["Quarter to 9 is 15 minutes before 9:00.", "60 − 15 = 45.", "8:45."], point="“To” counts back to the next hour: 15 minutes before 9 is 8:45.",
        ell="Frame: “Quarter to 9 is ___.”", tier2="Clock tool.", watch="Writing 9:45 or 9:15. Response: “Is it before or after 9?”",
        tools=[{"k": "clock", "time": "8:45", "to": "9:00"}],
        support=SP(["Set a clock to 9:00.", "Move the minute hand back a quarter turn: 8:45."], ["Draw a clock. Shade the last quarter before 12."], "“A quarter of an hour is 15 minutes.”", [{"k": "clock", "time": "8:45", "to": "9:00"}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 4}],
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4682]}, {"k": "pvchart", "digits": "4,682"}],
        [{"k": "clock", "time": "8:45", "to": "9:00"}, {"k": "timeline", "start": "8:45", "end": "9:00", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 10, "to": 35, "jumps": [[15, 20, "+ 5"], [20, 25, "+ 5"]]}, {"k": "ruletable", "rule": "+ 5", "inputs": [15, 20], "outputs": [20, 25]}, {"k": "hundred", "end": 100, "shade": [15, 20, 25], "window": [1, 30]}],
        [{"k": "numberline", "from": 45, "to": 55, "jumps": [[47, 50, "+ 3"], [50, 53, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [47, 50], "outputs": [50, 53]}, {"k": "hundred", "end": 100, "shade": [47, 50, 53], "window": [1, 60]}],
        [{"k": "numberline", "from": 50, "to": 62, "jumps": [[60, 52, "− 8"]]}, {"k": "pvchart", "digits": 60, "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [8, "?"], "answer": 52}],
    ],
    "ido": [
        [{"k": "numberline", "from": 4, "to": 18, "jumps": [[6, 8, "+ 2"], [8, 10, "+ 2"], [10, 12, "+ 2"], [12, 14, "+ 2"], [14, 16, "+ 2"]]}, {"k": "ruletable", "rule": "+ 2", "inputs": [6, 8, 10, 12, 14], "outputs": [8, 10, 12, 14, 16]}, {"k": "hundred", "end": 100, "shade": [6, 8, 10, 12, 14, 16], "window": [1, 20]}],
        [{"k": "numberline", "from": 50, "to": 72, "jumps": [[71, 67, "− 4"], [67, 63, "− 4"], [63, 59, "− 4"], [59, 55, "− 4"]]}, {"k": "ruletable", "rule": "− 4", "inputs": [71, 67, 63, 59], "outputs": [67, 63, 59, 55]}, {"k": "hundred", "end": 100, "shade": [71, 67, 63, 59, 55], "window": [1, 80]}],
        [{"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "marks": [2, 4, 6, 8]}, {"k": "hundred", "end": 100, "shade": [2, 4, 6, 8, 10], "window": [1, 10]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 15, "to": 60, "jumps": [[18, 26, "+ 8"], [26, 34, "+ 8"], [34, 42, "+ 8"], [42, 50, "+ 8"], [50, 58, "+ 8"]]}, {"k": "ruletable", "rule": "+ 8", "inputs": [18, 26, 34, 42, 50], "outputs": [26, 34, 42, 50, 58]}, {"k": "hundred", "end": 100, "shade": [18, 26, 34, 42, 50, 58], "window": [1, 60]}],
        [{"k": "numberline", "from": 10, "to": 60, "jumps": [[60, 50, "− 10"], [50, 40, "− 10"], [40, 30, "− 10"], [30, 20, "− 10"]]}, {"k": "ruletable", "rule": "− 10", "inputs": [60, 50, 40, 30], "outputs": [50, 40, 30, 20]}, {"k": "hundred", "shade": [60, 50, 40, 30, 20]}],
        [{"k": "numberline", "from": 15, "to": 28, "jumps": [[27, 25, "− 2"], [25, 23, "− 2"], [23, 21, "− 2"], [21, 19, "− 2"], [19, 17, "− 2"]]}, {"k": "ruletable", "rule": "− 2", "inputs": [27, 25, 23, 21, 19], "outputs": [25, 23, 21, 19, 17]}, {"k": "hundred", "end": 100, "shade": [27, 25, 23, 21, 19, 17], "window": [1, 30]}],
        [{"k": "numberline", "from": 0, "to": 25, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}, {"k": "ruletable", "rule": "+ 5", "inputs": [5, 10, 15], "outputs": [10, 15, 20]}, {"k": "hundred", "end": 100, "shade": [5, 10, 15, 20], "window": [1, 20]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 30, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"], [20, 25, "+ 5"]]}, {"k": "ruletable", "rule": "+ 5", "inputs": [5, 10, 15, 20], "outputs": [10, 15, 20, 25]}, {"k": "hundred", "multiples": 5, "window": [1, 30]}],
        [{"k": "numberline", "from": 30, "to": 42, "jumps": [[40, 38, "− 2"], [38, 36, "− 2"], [36, 34, "− 2"]]}, {"k": "ruletable", "rule": "− 2", "inputs": [40, 38, 36], "outputs": [38, 36, 34]}, {"k": "hundred", "end": 100, "shade": [40, 38, 36, 34], "window": [1, 40]}],
        [{"k": "numberline", "from": 10, "to": 22, "jumps": [[12, 14, "+ 2"], [14, 16, "+ 2"], [16, 18, "+ 2"], [18, 20, "+ 2"]]}, {"k": "ruletable", "rule": "+ 2", "inputs": [12, 14, 16, 18], "outputs": [14, 16, 18, 20]}, {"k": "hundred", "end": 100, "shade": [12, 14, 16, 18, 20], "window": [1, 20]}],
        [{"k": "numberline", "from": 45, "to": 80, "jumps": [[77, 70, "− 7"], [70, 63, "− 7"], [63, 56, "− 7"], [56, 49, "− 7"]]}, {"k": "ruletable", "rule": "− 7", "inputs": [77, 70, 63, 56], "outputs": [70, 63, 56, 49]}, {"k": "hundred", "end": 100, "shade": [77, 70, 63, 56, 49], "window": [1, 80]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [3, 6, 9, 12, 15], "outputs": [6, 9, 12, 15, 18]}, {"k": "hundred", "multiples": 3, "window": [1, 20]}],
        [{"k": "numberline", "from": 18, "to": 32, "jumps": [[30, 27, "− 3"], [27, 24, "− 3"], [24, 21, "− 3"]]}, {"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 3, 4]}, {"k": "hundred", "end": 100, "shade": [30, 27, 24, 21], "window": [1, 30]}],
        [{"k": "numberline", "from": 30, "to": 50, "jumps": [[48, 45, "− 3"], [45, 42, "− 3"], [42, 39, "− 3"], [39, 36, "− 3"], [36, 33, "− 3"]]}, {"k": "ruletable", "rule": "− 3", "inputs": [48, 45, 42, 39, 36], "outputs": [45, 42, 39, 36, 33]}, {"k": "hundred", "end": 100, "shade": [48, 45, 42, 39, 36, 33], "window": [1, 50]}],
        [{"k": "numberline", "from": 5, "to": 32, "jumps": [[7, 11, "+ 4"], [11, 15, "+ 4"], [15, 19, "+ 4"], [19, 23, "+ 4"], [23, 27, "+ 4"], [27, 31, "+ 4"]]}, {"k": "ruletable", "rule": "+ 4", "inputs": [7, 11, 15, 19, 23, 27], "outputs": [11, 15, 19, 23, 27, 31]}, {"k": "hundred", "shade": [7, 11, 15, 19, 23, 27, 31], "window": [1, 40]}],
        [{"k": "numberline", "from": 5, "to": 26, "jumps": [[8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}, {"k": "ruletable", "rule": "+ 4", "inputs": [8, 12, 16, 20], "outputs": [12, 16, 20, 24]}, {"k": "hundred", "end": 100, "shade": [8, 12, 16, 20, 24], "window": [1, 30]}],
        [{"k": "numberline", "from": 40, "to": 92, "jumps": [[90, 80, "− 10"], [80, 70, "− 10"], [70, 60, "− 10"], [60, 50, "− 10"]]}, {"k": "ruletable", "rule": "− 10", "inputs": [90, 80, 70, 60], "outputs": [80, 70, 60, 50]}, {"k": "hundred", "shade": [90, 80, 70, 60, 50]}],
        [{"k": "numberline", "from": 12, "to": 36, "jumps": [[35, 31, "− 4"], [31, 27, "− 4"], [27, 23, "− 4"], [23, 19, "− 4"], [19, 15, "− 4"]]}, {"k": "ruletable", "rule": "− 4", "inputs": [35, 31, 27, 23, 19], "outputs": [31, 27, 23, 19, 15]}, {"k": "hundred", "end": 100, "shade": [35, 31, 27, 23, 19, 15], "window": [1, 40]}],
        [{"k": "ruletable", "rule": "× 3", "inputs": [1, 3, 9, 27], "outputs": [3, 9, 27, 81]}, {"k": "multchart", "col": 3}, {"k": "hundred", "end": 100, "shade": [1, 3, 9, 27, 81], "window": [1, 90]}],
        [{"k": "numberline", "from": 0, "to": 45, "jumps": [[6, 12, "+ 6"], [12, 18, "+ 6"], [18, 24, "+ 6"], [24, 30, "+ 6"], [30, 36, "+ 6"], [36, 42, "+ 6"]]}, {"k": "ruletable", "rule": "+ 6", "inputs": [6, 12, 18, 24, 30, 36], "outputs": [12, 18, 24, 30, 36, 42]}, {"k": "hundred", "end": 100, "shade": [6, 12, 18, 24, 30, 36, 42], "window": [1, 50]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 5, "to": 35, "jumps": [[9, 15, "+ 6"], [15, 21, "+ 6"], [21, 27, "+ 6"], [27, 33, "+ 6"]]}, {"k": "ruletable", "rule": "+ 6", "inputs": [9, 15, 21, 27], "outputs": [15, 21, 27, 33]}, {"k": "hundred", "end": 100, "shade": [9, 15, 21, 27, 33], "window": [1, 40]}],
        [{"k": "numberline", "from": 30, "to": 52, "jumps": [[50, 46, "− 4"], [46, 42, "− 4"], [42, 38, "− 4"], [38, 34, "− 4"]]}, {"k": "ruletable", "rule": "− 4", "inputs": [50, 46, 42, 38], "outputs": [46, 42, 38, 34]}, {"k": "hundred", "end": 100, "shade": [50, 46, 42, 38, 34], "window": [1, 50]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8}, {"k": "array", "rows": 6, "cols": 8}),
        ({"k": "grid", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "pvchart", "digits": "4,682"}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4682]}),
        ({"k": "clock", "time": "8:45", "to": "9:00"}, {"k": "clock", "time": "8:45", "to": "9:00"}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 10, "to": 35, "jumps": [[15, 20, "+ 5"], [20, 25, "+ 5"]]}, {"k": "numberline", "from": 10, "to": 35, "jumps": [[15, 20, "+ 5"], [20, 25, "+ 5"]]}),
        ({"k": "numberline", "from": 45, "to": 55, "jumps": [[47, 50, "+ 3"], [50, 53, "+ 3"]]}, {"k": "numberline", "from": 45, "to": 55, "jumps": [[47, 50, "+ 3"], [50, 53, "+ 3"]]}),
        ({"k": "numberline", "from": 50, "to": 62, "jumps": [[60, 52, "− 8"]]}, {"k": "numberline", "from": 50, "to": 62, "jumps": [[60, 52, "− 8"]]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 4, "to": 18, "jumps": [[6, 8, "+ 2"], [8, 10, "+ 2"], [10, 12, "+ 2"], [12, 14, "+ 2"], [14, 16, "+ 2"]]}, {"k": "numberline", "from": 4, "to": 18, "jumps": [[6, 8, "+ 2"], [8, 10, "+ 2"], [10, 12, "+ 2"], [12, 14, "+ 2"], [14, 16, "+ 2"]]}),
        ({"k": "numberline", "from": 50, "to": 72, "jumps": [[71, 67, "− 4"], [67, 63, "− 4"], [63, 59, "− 4"], [59, 55, "− 4"]]}, {"k": "numberline", "from": 50, "to": 72, "jumps": [[71, 67, "− 4"], [67, 63, "− 4"], [63, 59, "− 4"], [59, 55, "− 4"]]}),
        ({"k": "counters", "n": 12}, {"k": "ruletable", "rule": "× 2", "inputs": [3, 6, 12, 24]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 15, "to": 60, "jumps": [[18, 26, "+ 8"], [26, 34, "+ 8"], [34, 42, "+ 8"], [42, 50, "+ 8"], [50, 58, "+ 8"]]}, {"k": "numberline", "from": 15, "to": 60, "jumps": [[18, 26, "+ 8"], [26, 34, "+ 8"], [34, 42, "+ 8"], [42, 50, "+ 8"], [50, 58, "+ 8"]]}),
        ({"k": "numberline", "from": 10, "to": 60, "jumps": [[60, 50, "− 10"], [50, 40, "− 10"], [40, 30, "− 10"], [30, 20, "− 10"]]}, {"k": "numberline", "from": 10, "to": 60, "jumps": [[60, 50, "− 10"], [50, 40, "− 10"], [40, 30, "− 10"], [30, 20, "− 10"]]}),
        ({"k": "numberline", "from": 15, "to": 28, "jumps": [[27, 25, "− 2"], [25, 23, "− 2"], [23, 21, "− 2"], [21, 19, "− 2"], [19, 17, "− 2"]]}, {"k": "numberline", "from": 15, "to": 28, "jumps": [[27, 25, "− 2"], [25, 23, "− 2"], [23, 21, "− 2"], [21, 19, "− 2"], [19, 17, "− 2"]]}),
        ({"k": "numberline", "from": 0, "to": 25, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}, {"k": "numberline", "from": 0, "to": 25, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"]]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 30, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"], [20, 25, "+ 5"]]}, {"k": "numberline", "from": 0, "to": 30, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"], [20, 25, "+ 5"]]}),
        ({"k": "numberline", "from": 30, "to": 42, "jumps": [[40, 38, "− 2"], [38, 36, "− 2"], [36, 34, "− 2"]]}, {"k": "numberline", "from": 30, "to": 42, "jumps": [[40, 38, "− 2"], [38, 36, "− 2"], [36, 34, "− 2"]]}),
        ({"k": "numberline", "from": 10, "to": 22, "jumps": [[12, 14, "+ 2"], [14, 16, "+ 2"], [16, 18, "+ 2"], [18, 20, "+ 2"]]}, {"k": "numberline", "from": 10, "to": 22, "jumps": [[12, 14, "+ 2"], [14, 16, "+ 2"], [16, 18, "+ 2"], [18, 20, "+ 2"]]}),
        ({"k": "numberline", "from": 45, "to": 80, "jumps": [[77, 70, "− 7"], [70, 63, "− 7"], [63, 56, "− 7"], [56, 49, "− 7"]]}, {"k": "numberline", "from": 45, "to": 80, "jumps": [[77, 70, "− 7"], [70, 63, "− 7"], [63, 56, "− 7"], [56, 49, "− 7"]]}),
        ({"k": "numberline", "from": 0, "to": 20, "jumps": [[3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"]]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"]]}),
        ({"k": "numberline", "from": 18, "to": 32, "jumps": [[30, 27, "− 3"], [27, 24, "− 3"], [24, 21, "− 3"]]}, {"k": "numberline", "from": 18, "to": 32, "jumps": [[30, 27, "− 3"], [27, 24, "− 3"], [24, 21, "− 3"]]}),
        ({"k": "numberline", "from": 30, "to": 50, "jumps": [[48, 45, "− 3"], [45, 42, "− 3"], [42, 39, "− 3"], [39, 36, "− 3"], [36, 33, "− 3"]]}, {"k": "numberline", "from": 30, "to": 50, "jumps": [[48, 45, "− 3"], [45, 42, "− 3"], [42, 39, "− 3"], [39, 36, "− 3"], [36, 33, "− 3"]]}),
        ({"k": "numberline", "from": 5, "to": 32, "jumps": [[7, 11, "+ 4"], [11, 15, "+ 4"], [15, 19, "+ 4"], [19, 23, "+ 4"], [23, 27, "+ 4"], [27, 31, "+ 4"]]}, {"k": "hundred", "shade": [7, 11, 15, 19, 23, 27, 31], "window": [1, 40]}),
        ({"k": "numberline", "from": 5, "to": 26, "jumps": [[8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}, {"k": "numberline", "from": 5, "to": 26, "jumps": [[8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}),
        ({"k": "numberline", "from": 40, "to": 92, "jumps": [[90, 80, "− 10"], [80, 70, "− 10"], [70, 60, "− 10"], [60, 50, "− 10"]]}, {"k": "numberline", "from": 40, "to": 92, "jumps": [[90, 80, "− 10"], [80, 70, "− 10"], [70, 60, "− 10"], [60, 50, "− 10"]]}),
        ({"k": "numberline", "from": 12, "to": 36, "jumps": [[35, 31, "− 4"], [31, 27, "− 4"], [27, 23, "− 4"], [23, 19, "− 4"], [19, 15, "− 4"]]}, {"k": "numberline", "from": 12, "to": 36, "jumps": [[35, 31, "− 4"], [31, 27, "− 4"], [27, 23, "− 4"], [23, 19, "− 4"], [19, 15, "− 4"]]}),
        ({"k": "counters", "n": 27}, {"k": "ruletable", "rule": "× 3", "inputs": [1, 3, 9, 27]}),
        ({"k": "numberline", "from": 0, "to": 45, "jumps": [[6, 12, "+ 6"], [12, 18, "+ 6"], [18, 24, "+ 6"], [24, 30, "+ 6"], [30, 36, "+ 6"], [36, 42, "+ 6"]]}, {"k": "hundred", "shade": [6, 12, 18, 24, 30, 36, 42], "window": [1, 50]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 5, "to": 35, "jumps": [[9, 15, "+ 6"], [15, 21, "+ 6"], [21, 27, "+ 6"], [27, 33, "+ 6"]]}, {"k": "numberline", "from": 5, "to": 35, "jumps": [[9, 15, "+ 6"], [15, 21, "+ 6"], [21, 27, "+ 6"], [27, 33, "+ 6"]]}),
        ({"k": "numberline", "from": 30, "to": 52, "jumps": [[50, 46, "− 4"], [46, 42, "− 4"], [42, 38, "− 4"], [38, 34, "− 4"]]}, {"k": "hundred", "end": 100, "shade": [50, 46, 42, 38, 34], "window": [1, 50]}),
    ],
})
# ---- end best tools ----
