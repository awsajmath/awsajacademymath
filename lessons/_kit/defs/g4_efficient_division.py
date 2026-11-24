"""G4 · Efficient division.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 10 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: dot arrays split into equal parts
(÷ 8 as ÷ 2 then ÷ 4), two-step arrow chains with the split divisor on the arrows, and short division on squared paper."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import chain, says_t
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col
from defs._w07_g4 import bus, split_array

C = lambda *a, **k: chain(*a, **k)
T = lambda name, t, w=330: says_t(name, t, w=w, fs=22)

L = dict(
    id="G4_Efficient_division", warm_h=30, check_h=46,
    tools=["counters", "multchart", "grid", "pvchart"],
    grade="Grade 4",
    title="Efficient division",
    ican="I can choose an efficient way to divide, such as splitting the divisor into two steps.",
    ccss="4.NBT.B.6",
    wrm="WRM Year 5 · Spring Block 1 · Step 10",
    warm_domains=["Time", "Money", "Shapes", "Measure"],
    warm=[
        dict(low=dict(q=f'It is 1:45. What time will it be in 15 minutes?<p class="big">{SBOX}</p>', a="2:00", slide="It is 1:45. What time will it be in 15 minutes?"),
             high=dict(q=f'Science club runs from 1:25 to 2:10. How long is it?<p class="big">{SBOX} minutes</p>', a="45 minutes", slide="Science club runs from 1:25 to 2:10. How long is it?")),
        dict(low=dict(q=f'1 quarter + 4 dimes =<p class="big">{SBOX}¢</p>', a="65¢", slide="1 quarter + 4 dimes = ___¢"),
             high=dict(q=f'You have 80¢. You buy a pencil for 35¢ and an eraser for 25¢. How much is left?<p class="big">{SBOX}¢</p>', a="20¢", slide="You have 80¢. You buy a pencil for 35¢ and an eraser for 25¢. How much is left?")),
        dict(low=dict(q=f'How many pairs of equal sides does a rectangle have?<p class="big">{SBOX}</p>', a="2", slide="How many pairs of equal sides does a rectangle have? ___"),
             high=dict(q=f'Cut a square from corner to corner. What 2 shapes do you make?{lines(1)}', a="2 triangles", slide="Cut a square from corner to corner. What 2 shapes do you make?")),
        dict(low=dict(q=f'A rectangle is 12 cm long and 5 cm wide. What is its perimeter?<p class="big">{SBOX} cm</p>', a="34 cm", slide="A rectangle is 12 cm long and 5 cm wide. What is its perimeter?"),
             high=dict(q=f'A rectangle is 25 cm by 15 cm. A square has the same perimeter. How long is each side of the square?<p class="big">{SBOX} cm</p>', a="20 cm (perimeter 80 cm)", slide="A rectangle is 25 cm by 15 cm. A square has the same perimeter. How long is each side of the square?")),
    ],
    prereq=[
        dict(q=f'<p class="big">8 = 2 × {SBOX}</p>', a="4", slide="8 = 2 × ___"),
        dict(q=f'<p class="big">852 ÷ 4 = {SBOX}</p>', a="213", slide="852 ÷ 4 = ___"),
        dict(q=f'<p class="big">6 ÷ 3 = 2, so 60 ÷ 3 = {SBOX}</p>', a="20", slide="6 ÷ 3 = 2, so 60 ÷ 3 = ___"),
    ],
    intro=dict(
        vocab=[("split the divisor", "8 = 2 × 4, so ÷ 8 is ÷ 2, then ÷ 4"),
               ("one step at a time", "divide by one number, then by the other"),
               ("efficient", "quick and accurate for these numbers")],
        svg=row(split_array(8, 4, 4), C(["32", "16", "4"], ["÷ 2", "÷ 4"]), gap=40),
        rule="To divide by 8, split 8 into 2 × 4: divide by 2, then by 4. Split the divisor with ×, never with +.",
        stem="___ = ___ × ___, so I divide by ___, then by ___.",
    ),
    ido=[
        dict(prompt="40 ÷ 8. Split the array in half, then into 4 rows.", svg=row(split_array(8, 5, 4), C(["40", None, None], ["÷ 2", "÷ 4"]), gap=40),
             a="40 ÷ 2 = 20, 20 ÷ 4 = 5. So 40 ÷ 8 = 5",
             notes="SAY: '8 is 2 × 4. Cut the array in half at the red line: 20 dots in each half. Now share one half into 4 rows: 5 in each row.' Fill the chain: 20, then 5. CHECK: 5 × 8 = 40."),
        dict(prompt="138 ÷ 6", svg=C(["138", None, None], ["÷ 2", "÷ 3"]), a="138 ÷ 2 = 69, 69 ÷ 3 = 23. So 138 ÷ 6 = 23",
             notes="THINK ALOUD: '6 is 2 × 3. Halving 138 is easy: 69. Then 69 ÷ 3: 23.' SAY: 'Two easy steps instead of one hard step.' CHECK: 23 × 6 = 138."),
        dict(prompt="Tiny works out 252 ÷ 6 by dividing by 3, then by 3. Is Tiny right?", svg=col(T("Tiny", "6 = 3 + 3, so I divide by 3 and then by 3.", 460), C(["252", "84", "28"], ["÷ 3", "÷ 3"]), gap=10),
             work=yes_no() + f'<p class="frame">252 ÷ 6 = {BOX}</p>', a="No. 3 + 3 = 6, but ÷ 3 ÷ 3 is ÷ 9. Split with ×: 6 = 2 × 3. 252 ÷ 2 = 126, 126 ÷ 3 = 42",
             notes="ASK: 'Check: 28 × 6 = 168. Is that 252?' SAY: 'Dividing by 3 then 3 is dividing by 9, because 3 × 3 = 9. Split the divisor with ×.' Redo: ÷ 2 then ÷ 3 = 42."),
    ],
    wedo=[
        dict(prompt="36 ÷ 9", svg=C(["36", None, None], ["÷ 3", "÷ 3"]), a="36 ÷ 3 = 12, 12 ÷ 3 = 4. So 36 ÷ 9 = 4",
             notes="ASK: 'What times what makes 9?' (3 × 3.) Partner A does step 1, partner B step 2. CHECK: 4 × 9 = 36."),
        dict(prompt="Mo and Rosie work out 168 ÷ 8. Who is right?", svg=col(row(T("Mo", "÷ 2, then ÷ 4", 240), C(["168", None, None], ["÷ 2", "÷ 4"], minw=80, gap=80), gap=10),
                                                                            row(T("Rosie", "÷ 2 three times", 240), C(["168", None, None, None], ["÷ 2", "÷ 2", "÷ 2"], minw=80, gap=80), gap=10), gap=12),
             work=choices(["Mo", "Rosie", "Both"]), a="Both: Mo gets 84, then 21. Rosie gets 84, 42, then 21. 8 = 2 × 4 = 2 × 2 × 2",
             notes="Partners each do one way. ASK: 'Why do both work?' (2 × 4 = 8 and 2 × 2 × 2 = 8.) SAY: 'Halving three times is dividing by 8.'"),
        dict(prompt="15 ÷ 5 = 3. Use it.", work=S("150 ÷ 5 = □", "1,500 ÷ 5 = □", "1,515 ÷ 5 = □"), a="30 · 300 · 303",
             notes="ASK: '150 is 15 tens. 15 tens ÷ 5?' (3 tens = 30.) Then 300. For 1,515: 1,500 ÷ 5 = 300 and 15 ÷ 5 = 3, so 303."),
        dict(prompt="468 ÷ 4. Halve, then halve again.", svg=row(C(["468", None, None], ["÷ 2", "÷ 2"]), bus("468", 4), gap=40), a="468 ÷ 2 = 234, 234 ÷ 2 = 117. Check with short division: 117",
             notes="SAY: '4 = 2 × 2. Halve twice.' Then check with short division: 4 ÷ 4 = 1, 6 ÷ 4 = 1 r 2, 28 ÷ 4 = 7. ASK: 'Which way was quicker for you?'"),
    ],
    youdo=[
        dict(stars=1, prompt="24 ÷ 6. Split the array in half, then into 3 rows.", svg=split_array(6, 4, 3),
             work=S("24 ÷ 2 = □", "□ ÷ 3 = □", "24 ÷ 6 = □"), a="12 · 12 ÷ 3 = 4 · 4"),
        dict(stars=1, prompt="Complete.", work=S("28 ÷ 2 = □, then □ ÷ 2 = □, so 28 ÷ 4 = □", "45 ÷ 3 = □, then □ ÷ 3 = □, so 45 ÷ 9 = □"),
             a="14, 14, 7, 7 · 15, 15, 5, 5"),
        dict(stars=1, prompt="96 ÷ 6", svg=C(["96", None, None], ["÷ 2", "÷ 3"]), a="48, then 16"),
        dict(stars=2, prompt="216 ÷ 8. Choose how to split 8.", svg=C(["216", None, None], [None, None]), work=f'<p class="frame">216 ÷ 8 = {BOX}</p>',
             a="÷ 2 then ÷ 4: 108, then 27 (or halve three times: 108, 54, 27). 216 ÷ 8 = 27"),
        dict(stars=2, prompt="342 ÷ 6", svg=C(["342", None, None], ["÷ 2", "÷ 3"]), a="171, then 57"),
        dict(stars=2, prompt="18 ÷ 3 = 6. Use it.", work=S("180 ÷ 3 = □", "1,800 ÷ 3 = □", "1,818 ÷ 3 = □"), a="60 · 600 · 606"),
        dict(stars=3, prompt="Choose an efficient way for each. Show your steps.", work=S("3,224 ÷ 4 = □", "567 ÷ 9 = □") + lines(3),
             a="3,224 ÷ 4: halve twice: 1,612, then 806 · 567 ÷ 9: ÷ 3 twice: 189, then 63"),
        dict(stars=3, prompt="2,436 ÷ □ has no remainder. Which digits from 2 to 9 can go in the box?", work=choices(["2", "3", "4", "5", "6", "7", "8", "9"]) + lines(2),
             a="2, 3, 4, 6 and 7 (2,436 ÷ 2 = 1,218, ÷ 3 = 812, ÷ 4 = 609, ÷ 6 = 406, ÷ 7 = 348)"),
    ],
    exit=[
        dict(wide=True, work=f'<p class="frame">396 ÷ 6 = {BOX}</p>', prompt="Work out 396 ÷ 6. Split 6 into 2 × 3: divide by 2, then by 3.", svg=C(["396", None, None], ["÷ 2", "÷ 3"]), a="396 ÷ 2 = 198, 198 ÷ 3 = 66. 396 ÷ 6 = 66"),
        dict(wide=True, work=f'<p class="big">1,200 ÷ 4 = {BOX}</p>', prompt="12 ÷ 4 = 3. Use this fact to work out 1,200 ÷ 4.", a="300 (12 hundreds ÷ 4 = 3 hundreds)"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 10 · Efficient division"
L["guide_url"] = "https://drive.google.com/file/d/1nMg0vUG6FdwOSCb8_-PuGHluudvn-lFs/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Choose the quickest accurate way: split the divisor into two numbers that multiply to it and divide in two steps, use a known fact, or use short division: “8 = 2 × 4, so I divide by 2, then by 4.”</p>
<div class="dnm"><b>Do not miss:</b> split the divisor with ×, never with +. ÷ 3 then ÷ 3 is ÷ 9, not ÷ 6.</div>
<h4>Key model</h4><p>A dot array cut into equal parts, then a two-step arrow chain with the split divisor on the arrows.</p>
<h4>Avoid</h4><p>Splitting the divisor with addition (6 = 3 + 3). One method for everything: ask “Which way is quicker for these numbers?”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, money, shapes, measure.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Split a number with ×: 8 = 2 × 4.</li><li>Short division: 852 ÷ 4 = 213.</li><li>Scale a fact: 60 ÷ 3 = 20.</li></ul>
<div class="dnm"><b>Gate:</b> if 8 = 2 × □ is not secure, use a multiplication chart (read down the column) to find pairs that make 6, 8 and 9.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>split the divisor</b> = 8 = 2 × 4</li><li><b>one step at a time</b> = ÷ 2, then ÷ 4</li><li><b>efficient</b> = quick and accurate</li></ul>
<h4>Teacher words</h4><ul><li>“What times what makes 6?”</li><li>“Which way is quicker for these numbers?”</li><li>“Check with multiplication.”</li></ul>
<h4>Routine</h4><p>Look at the numbers, choose a way, divide step by step, check with multiplication.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>40 ÷ 8: cut an array in half, then into 4 rows.</li><li>138 ÷ 6: ÷ 2, then ÷ 3.</li><li>Tiny's 252 ÷ 6: the split must use ×.</li></ol>
<h4>Watch for</h4><ul><li><b>Splits with +:</b> “3 + 3 = 6, but ÷ 3 ÷ 3 is ÷ 9.”</li><li><b>Multiplies in step 2:</b> “Both steps divide.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A does step 1, partner B step 2. Then compare ways: “Which was quicker?”</p>
<h4>Watch for</h4><ul><li><b>Thinks only one way is right:</b> “Mo and Rosie both split 8 with ×.”</li><li><b>1,515 ÷ 5 = 33:</b> “1,500 ÷ 5 is 300.”</li></ul>
<h4>If stuck</h4><p>Counters or a dot array: halve, then share.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, multiplication charts (read down the column) and squared paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: dividing in two steps with a split divisor. Leave the ★★★ problems until two ★★ problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>396 ÷ 6: 198, then 66. Shows: splits 6 into 2 × 3 and divides in two steps.</li><li>12 ÷ 4 = 3, so 1,200 ÷ 4 = 300. Shows: scales a known fact by 100.</li></ul>
<h4>Show call</h4><p>“Tiny works out 486 ÷ 9 as 486 ÷ 3, then ÷ 3. Is that right?” (Yes: 162, then 54, because 3 × 3 = 9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ = ___ × ___, so I divide by ___, then by ___.” “This way is quicker because ___.”</p><h4>Support</h4><p>Dot arrays, counters, multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins, a clock and a ruler ready.")
L["learn_guide"] = _gd(point="Split the divisor with × and divide in two easy steps.",
                       ell="Pre-teach 3 words: split the divisor, one step at a time, efficient. Gesture a cut with one hand.",
                       student="“8 = 2 × 4, so I divide by 2, then by 4.” Rehearse: choral, partner, alone.",
                       tier2="Dot arrays to cut. Write the split above the arrows.")
for p, g in zip(L["prereq"], [
    _gd(point="Split a number with ×.", say="“2 times what makes 8?”",
        ell="Frame: “8 equals 2 times ___.”", tier2="Multiplication chart: read down the 2s column.",
        watch="Writing 6 (adding). Response: “2 + 6 = 8, but we need ×.”",
        stuck="Gate: if this is not secure, find pairs that make 6, 8 and 9 on a multiplication chart."),
    _gd(point="Short division.", say="“D, M, S, B.”",
        ell="Frame: “852 divided by 4 is ___.”", tier2="DMSB card.",
        watch="Writing 2,013. Response: “Check: 213 × 4.”"),
    _gd(point="Scale a fact.", say="“6 tens ÷ 3 is 2 tens.”",
        ell="Frame: “60 divided by 3 is ___.”", tier2="Place value chart: 6 tens.",
        watch="Writing 2. Response: “60 is 6 tens.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="÷ 8 is ÷ 2, then ÷ 4.", say="“Cut in half. Then share into 4 rows.”",
        student="“8 = 2 × 4, so I divide by 2, then by 4.”",
        ell="Gesture cutting the array in half.", tier2="Real counters in an array.",
        steps="1. 40 ÷ 2 = 20. 2. 20 ÷ 4 = 5. 3. Check: 5 × 8 = 40.",
        watch="Dividing by 2 and 4, then adding. Response: “Divide, then divide again.”"),
    _gd(point="÷ 6 is ÷ 2, then ÷ 3.", say="“Halve first. Then divide by 3.”",
        student="“6 = 2 × 3, so I divide by 2, then by 3.”",
        ell="Frame: “138 divided by 2 is ___.”", tier2="Counters for 69 ÷ 3.",
        steps="1. 138 ÷ 2 = 69. 2. 69 ÷ 3 = 23. 3. Check: 23 × 6.",
        watch="Writing 69 and stopping. Response: “Is there a second step?”"),
    _gd(point="Split with ×, not + (Tiny).", say="“What is 3 × 3?”",
        student="“Tiny is wrong. 3 × 3 = 9, so ÷ 3 ÷ 3 is ÷ 9.”",
        ell="Frame: “Tiny split 6 with ___, but we need ___.”", tier2="Check Tiny's answer: 28 × 6.",
        steps="1. Check: 28 × 6 = 168. 2. Split 6 = 2 × 3. 3. 252 ÷ 2 = 126. 4. 126 ÷ 3 = 42.",
        watch="Agreeing with Tiny. Response: “Does 28 × 6 make 252?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="÷ 9 is ÷ 3, then ÷ 3.", say="“What times what makes 9?”", student="“9 = 3 × 3, so I divide by 3, then by 3.”",
        ell="Partner A says step 1, partner B says step 2.", tier2="Counters.",
        watch="Splitting 9 as 4 + 5. Response: “Split with ×.”"),
    _gd(point="Two ways to split 8.", say="“Why do both work?”", student="“Both are right because 2 × 4 and 2 × 2 × 2 make 8.”",
        ell="Frame: “Both are right because ___.”", tier2="Halve with counters.",
        watch="Choosing only Mo. Response: “What is 2 × 2 × 2?”"),
    _gd(point="Use a known fact.", say="“150 is 15 tens.”", student="“15 tens divided by 5 is 3 tens.”",
        ell="Frame: “150 divided by 5 is ___.”", tier2="Place value chart.",
        watch="Writing 33 for 1,515 ÷ 5. Response: “1,500 ÷ 5 is 300.”"),
    _gd(point="Halve twice, then compare methods.", say="“Which way was quicker for you?”", student="“Halving twice is quicker for me because ___.”",
        ell="Frame: “This way is quicker because ___.”", tier2="Halve with base 10.",
        watch="Halving once and stopping. Response: “4 = 2 × 2: halve twice.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Cut the array, then share.",
        steps="1. Cut in half: 12. 2. Share 12 into 3 rows: 4. 3. So 24 ÷ 6 = 4.",
        tell="“Half, then 3 equal rows.”", ell="Frame: “24 divided by 2 is ___.”",
        tier2="Real counters.", watch="Writing 36 for 12 × 3. Response: “Divide by 3.”"),
    _gd(point="Two steps for ÷ 4 and ÷ 9.",
        steps="1. 28 ÷ 2 ÷ 2. 2. 45 ÷ 3 ÷ 3. 3. Write the final answers.",
        tell="“The answer from step 1 starts step 2.”", ell="Frame: “4 = 2 times 2.”",
        tier2="Counters.", watch="Writing 14 as the final answer. Response: “Halve again.”"),
    _gd(point="÷ 6 as ÷ 2, then ÷ 3.",
        steps="1. 96 ÷ 2 = 48. 2. 48 ÷ 3 = 16.",
        tell="“Both arrows divide.”", ell="Frame: “6 = 2 times 3.”",
        tier2="Multiplication chart: 3s column for 48.", watch="Writing 144. Response: “÷ 3, not × 3.”"),
    _gd(point="★★ Choose the split.",
        steps="1. Write 8 = 2 × 4 on the arrows. 2. 216 ÷ 2 = 108. 3. 108 ÷ 4 = 27.",
        tell="“Write your split on the arrows first.”", ell="Frame: “8 = ___ × ___.”",
        tier2="Give 2 and 4 as choices.", watch="Writing ÷ 4 and ÷ 4. Response: “4 × 4 is 16.”"),
    _gd(point="★★ Bigger number, same split.",
        steps="1. 342 ÷ 2 = 171. 2. 171 ÷ 3 = 57. 3. Check: 57 × 6.",
        tell="“Halve first, then ÷ 3.”", ell="Frame: “342 divided by 2 is ___.”",
        tier2="Short division for 171 ÷ 3.", watch="Writing 517. Response: “Use DMSB for 171 ÷ 3.”"),
    _gd(point="★★ Use a known fact.",
        steps="1. 18 tens ÷ 3 = 6 tens. 2. 18 hundreds ÷ 3 = 6 hundreds. 3. 1,800 ÷ 3 and 18 ÷ 3.",
        tell="“Use 18 ÷ 3 each time.”", ell="Frame: “1,800 divided by 3 is ___.”",
        tier2="Place value chart.", watch="Writing 66 for 1,818 ÷ 3. Response: “1,800 ÷ 3 is 600.”"),
    _gd(point="★★★ Choose a way.", student="“For 3,224 ÷ 4 I halve twice.”",
        steps="1. Look at the divisor. 2. 4 = 2 × 2: halve twice. 3. 9 = 3 × 3: ÷ 3 twice. 4. Check.",
        tell="“Which split is easiest for these numbers?”", ell="Frame: “I chose ___ because ___.”",
        tier2="Short division is fine too.", watch="Writing 86 for 3,224 ÷ 4. Response: “Check: 86 × 4.”",
        reveals="Chooses an efficient method."),
    _gd(point="★★★ Test each divisor.", student="“2,436 ÷ 6 has no remainder because it divides by 2 and by 3.”",
        steps="1. Even: ÷ 2 works. 2. Try ÷ 3. 3. ÷ 6 = ÷ 2 then ÷ 3. 4. Try 4, 5, 7, 8, 9.",
        tell="“Use ÷ 2 and ÷ 3 to test ÷ 6.”", ell="Frame: “___ works because ___.”",
        tier2="Short division for each.", watch="Circling 5. Response: “Does 2,436 end in 0 or 5?”",
        reveals="Links the split divisor to no remainder."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="÷ 6 in two steps.", ell="Read the prompt aloud. Frame: “396 divided by 2 is ___.”",
        tier2="Allow short division for each step.", watch="Writing 198 and stopping. Response: “Now ÷ 3.”",
        reveals="Divides in two steps: 66."),
    _gd(point="Use a known fact.", ell="Frame: “12 hundreds divided by 4 is ___ hundreds.”",
        tier2="Allow a place value chart.", watch="Writing 3,000. Response: “12 hundreds ÷ 4 is 3 hundreds.”",
        reveals="Scales a fact by 100: 300."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb21, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money,
# fitted landscape boxes, CCSS test formats (multiple choice).
from lessons import coins_svg
from defs._yb21 import intros, fit_boxes, warm_guide, FR
L["warm4"] = [
    dict(q='<p class="big">6 × 7 =</p>', a="42", slide="6 × 7 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q='<p class="big">5,862 ÷ 5 =</p>', a="1,172 r 2", slide="5,862 ÷ 5 = ___", strand="Divide", when="last week", calc=True),
    dict(q=f'Write &lt;, &gt; or =.<p class="big">4,508 {SBOX} 4,580</p>', a="&lt;", slide="Write <, > or =: 4,508 ○ 4,580",
         strand="Place value", when="last month"),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 25, 10, 10], grade="Grade 4")}</div>{FR("QR " + BOX)}', a="QR 1.20",
         slide="Find the total: 0.50, 0.25, 0.25, 0.10 and 0.10.", strand="Money", when="last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
L["student_intro"] = "In this lesson we will divide in an efficient way. We split the divisor and divide in 2 steps."
warm_guide(L, ["multiply facts", "division with remainders", "compare numbers", "money"],
           extra_tier2="Read each box aloud. Allow a multiplication chart and play coins (QR 0.50, 0.25, 0.10).")
# You Do 2: multiple choice (test format)
L["youdo"][1] = dict(stars=1, prompt="Circle the way that is the same as ÷ 8.",
                     work=choices(["÷ 4, then ÷ 4", "÷ 2, then ÷ 4", "÷ 6, then ÷ 2"]),
                     a="÷ 2, then ÷ 4 (2 × 4 = 8)")
L["youdo"][1]["guide"] = _gd(point="Split the divisor with ×: 8 = 2 × 4. ÷ 4 then ÷ 4 is ÷ 16; ÷ 6 then ÷ 2 is ÷ 12.",
    steps="1. Multiply the two divisors in each card. 2. Which makes 8? 3. 2 × 4 = 8: circle it.",
    tell="“Multiply the two numbers. Do not add them.”", ell="Frame: “2 times 4 is 8, so ÷ 2 then ÷ 4 is ÷ 8.”",
    tier2="Test with 16: 16 ÷ 2 = 8, 8 ÷ 4 = 2, and 16 ÷ 8 = 2.",
    watch="Circling ÷ 4, then ÷ 4 or ÷ 6, then ÷ 2 (adding: 4 + 4, 6 + 2). Response: “Split with ×, never with +.”")
intros(L,
    learn="In this part we learn 3 words: split the divisor, one step at a time and efficient.",
    prereq=["In this problem we find a missing factor.", "In this problem we divide with short division.",
            "In this problem we use a fact we know."],
    ido=["In this problem we split 8 into 2 × 4 with an array.", "In this problem we divide by 2, then by 3.",
         "In this problem we check how Tiny splits 6."],
    wedo=["In this problem we divide by 3, then by 3.", "In this problem we check Mo and Rosie.",
          "In this problem we use a fact we know.", "In this problem we halve, then halve again."],
    youdo=["In this problem we split the array.", "In this problem we circle the way that is the same as ÷ 8.",
           "In this problem we divide 96 by 6.", "In this problem we choose how to split 8.",
           "In this problem we divide 342 by 6.", "In this problem we use a fact we know.",
           "In this problem we choose an efficient way.", "In this problem we find the digits that divide 2,436."],
    exit=["In this problem we divide 396 by 6 in 2 steps.", "In this problem we use 12 ÷ 4 = 3."])
fit_boxes(L)
L["warm4"][2] = dict(q=f'Circle the greater number.{choices(["4,508", "4,580"])}', a="4,580", slide="Circle the greater number: 4,508 or 4,580",
                     strand="Place value", when="last month")
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
for _i, _k, _n in ((2, "wedo", ("150 ÷ 5", "1,500 ÷ 5", "1,515 ÷ 5")), (5, "youdo", ("180 ÷ 3", "1,800 ÷ 3", "1,818 ÷ 3"))):
    _p = L[_k][_i if _k == "youdo" else 2]
    _p["work"] = "".join(FR(f'{t} = {BOX}') for t in _n)
L["youdo"][6] = dict(L["youdo"][6], work="", multistep=True,
                     prompt="Choose an efficient way. Show your steps. Work out 3,224 ÷ 4 and 567 ÷ 9.")
L["wedo"][2]["calc"] = False          # a "use it" chain of facts: sentence frames, not 3 grid calculations
L["youdo"][5]["calc"] = False
