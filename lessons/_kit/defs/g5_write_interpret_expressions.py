"""G5 · Write and interpret numerical expressions (words to expressions, expressions to words).
Custom CCSS lesson #55 (5.OA.A.2). No White Rose step exists. Sources: the CCSS standard and its examples
("add 8 and 7, then multiply by 2" is 2 × (8 + 7); 3 × (18932 + 921) is three times as large as 18932 + 921),
and problems made for this class. Pictures: word cards (the first step is blue and goes in blue parentheses,
"then" the second step goes outside), color-coded expressions, and bar models showing "times as large"
without working anything out."""
from lessons import BOX, SBOX, choices, _gd
from defs._g5_expressions import expr, chunks, chunks_v, bar_stack
from defs._g5_algebra import vstack, hstack

WB = '<span class="box" style="width:44mm"></span>'
EXPR = f'<p class="frame">Expression: {WB}</p>'


L = dict(
    id="G5_Write_and_interpret_numerical_expressions", warm_h=30, check_h=48,
    tools=["counters", "multchart", "numberline", "grid"],
    grade="Grade 5",
    title="Write and interpret numerical expressions (words to expressions, expressions to words)",
    ican="I can write words as an expression with ( ), and say what an expression means without working it out.",
    ccss="5.OA.A.2",
    wrm="Custom CCSS lesson · #55",
    warm_domains=["Number", "Add", "Time", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is the value of the 4?<p class="big">54,321 → {BOX}</p>', a="4,000", slide="What is the value of the 4 in 54,321?"),
             high=dict(q=f'Round to the nearest 1,000.<p class="big">63,749 → {BOX}</p>', a="64,000", slide="Round 63,749 to the nearest 1,000.")),
        dict(low=dict(q=f'<p class="big">4,725 + 1,150 = {BOX}</p>', a="5,875", slide="4,725 + 1,150 = ___"),
             high=dict(q=f'<p class="big">12,000 − 4,560 = {BOX}</p>', a="7,440", slide="12,000 − 4,560 = ___")),
        dict(low=dict(q=f'<p class="frame">2 hours 15 minutes = {SBOX} minutes</p>', a="135", slide="2 hours 15 minutes = ___ minutes"),
             high=dict(q=f'<p class="frame">400 seconds = {SBOX} minutes {SBOX} seconds</p>', a="6 minutes 40 seconds", slide="400 seconds = ___ minutes ___ seconds")),
        dict(low=dict(q=f'<p class="big">¼ of 28 = {BOX}</p>', a="7", slide="¼ of 28 = ___"),
             high=dict(q=f'<p class="big">⅜ of 40 = {BOX}</p>', a="15", slide="⅜ of 40 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">(5 + 7) × 2 = {SBOX}</p>', a="24", slide="(5 + 7) × 2 = ___"),
        dict(calc=True, q=f'<p class="big">double 9 = {SBOX}</p>', a="18", slide="double 9 = ___"),
        dict(q=f'Circle “the sum of 4 and 5”.{choices(["4 × 5", "4 + 5", "5 − 4"])}', a="4 + 5", slide="Circle “the sum of 4 and 5”: 4 × 5, 4 + 5 or 5 − 4."),
    ],
    intro=dict(
        vocab=[("expression", "numbers and signs, no =, like 2 × (8 + 7)"), ("sum / product", "sum = add, product = multiply"),
               ("times as large", "3 times as large = 3 of them")],
        svg=vstack(chunks("add 8 and 7", "multiply by 2"), expr("2 × (8 + 7)", fs=44), gap=12),
        rule="The first step goes in ( ). “Then …” goes outside the ( ). 3 × ( ) is 3 times as large as what is inside: you do not need to work it out.",
        stem="First ___, then ___. I write ___.",
    ),
    ido=[
        dict(prompt="Write an expression: add 8 and 7, then multiply by 2.", svg=chunks_v("add 8 and 7", "multiply by 2"),
             work=EXPR, a="2 × (8 + 7) (or (8 + 7) × 2)",
             notes="Read the card. SAY: 'What happens first? Add 8 and 7. The first step goes in blue parentheses: (8 + 7).' Draw one bar for 8 + 7. 'Then multiply by 2: two of the same bar.' Write 2 × (8 + 7). ASK: 'Why the parentheses?' (Without them, 2 × 8 + 7 = 23 is a different number.) We do not need to work it out."),
        dict(prompt="How does 3 × (18,932 + 921) compare with 18,932 + 921? Do not work it out.", svg=bar_stack("18,932 + 921", 3),
             work=f'<p class="frame">It is {SBOX} times as large.</p>', a="3 times as large",
             notes="SAY: 'These numbers are big. We do not need to work it out.' Point: the top bar is 18,932 + 921. The bottom has 3 of the same bar. 'So 3 × (18,932 + 921) is 3 times as large as 18,932 + 921.' Students repeat the sentence."),
    ],
    wedo=[
        dict(prompt="Write an expression: subtract 3 from 10, then multiply by 4.", svg=chunks_v("subtract 3 from 10", "multiply by 4"),
             work=EXPR, a="4 × (10 − 3) (or (10 − 3) × 4)",
             notes="Partner A reads the first card and writes it in blue parentheses: (10 − 3). Watch for (3 − 10): 'from 10' means start at 10. Partner B adds the second step outside: 4 × (10 − 3). ASK: 'Is 10 − 3 × 4 the same?' (No: × would go first.)"),
        dict(prompt="Write an expression: add 6 and 9, then divide by 3.", svg=chunks_v("add 6 and 9", "divide by 3"),
             work=EXPR, a="(6 + 9) ÷ 3",
             notes="First step in ( ): (6 + 9). Then ÷ 3 outside. For ÷ the order matters: (6 + 9) ÷ 3, not 3 ÷ (6 + 9). Say: 'First add 6 and 9, then divide by 3. I write (6 + 9) ÷ 3.'"),
        dict(prompt="Circle the words that match 5 × (12 − 4).", svg=expr("5 × (12 − 4)", fs=44),
             work=choices(["A: multiply 5 by 12, then subtract 4", "B: subtract 4 from 12, then multiply by 5"]), a="B: subtract 4 from 12, then multiply by 5",
             notes="ASK: 'What is in the parentheses? That happens first.' (12 − 4.) 'What is outside?' (× 5.) So: subtract 4 from 12, then multiply by 5. The first choice would be 5 × 12 − 4."),
        dict(prompt="Compare (562 + 438) ÷ 2 with 562 + 438. Do not work it out.", svg=expr("(562 + 438) ÷ 2", fs=44),
             work=choices(["A: twice as large", "B: half as large", "C: the same"]), a="B: half as large",
             notes="SAY: 'What is in the parentheses? 562 + 438. Then ÷ 2: we split it into 2 equal parts.' So it is half as large. Draw one bar and cut it in half if needed."),
    ],
    youdo=[
        dict(stars=1, prompt="Write an expression: add 4 and 5, then multiply by 3.", svg=chunks_v("add 4 and 5", "multiply by 3"), work=EXPR, a="3 × (4 + 5)"),
        dict(stars=1, prompt="Write an expression: subtract 2 from 9, then multiply by 6.", svg=chunks_v("subtract 2 from 9", "multiply by 6"), work=EXPR, a="6 × (9 − 2)"),
        dict(stars=1, prompt="Circle the expression for “the sum of 20 and 30, then double it”.", svg=chunks_v("add 20 and 30", "double it"),
             work=choices(["A: 2 × 20 + 30", "B: 2 × (20 + 30)", "C: 20 + 30 + 2"]), a="B: 2 × (20 + 30)"),
        dict(stars=2, prompt="Write it in words.", svg=expr("(15 − 6) × 2", fs=44),
             work=f'<p class="frame">Subtract {SBOX} from {SBOX},</p><p class="frame">then multiply by {SBOX}.</p>', a="Subtract 6 from 15, then multiply by 2."),
        dict(stars=2, prompt="Do not work it out. Complete the sentence.", svg=bar_stack("2,345 + 678", 4),
             work=f'<p class="frame">4 × (2,345 + 678) is {SBOX} times as large as 2,345 + 678.</p>', a="4"),
        dict(stars=2, prompt="Circle the larger one. Do not work it out.",
             svg=vstack(expr("7 × (48 + 25)", fs=40), expr("5 × (48 + 25)", fs=40), gap=12),
             work=choices(["A: 7 × (48 + 25)", "B: 5 × (48 + 25)"]), a="A: 7 × (48 + 25): 7 of them is more than 5 of them."),
        dict(stars=3, prompt="Saad has 12 stickers. Saad gets 8 more. Then Saad shares them equally among 4 friends. Write one expression.",
             work=EXPR + f'<p class="frame">Each friend gets {SBOX}.</p>', a="(12 + 8) ÷ 4 = 5"),
        dict(stars=3, prompt="Nouf says (1,250 + 375) + 3 is 3 times as large as 1,250 + 375. Is Nouf correct? Circle Yes or No. Fix the expression.",
             work=choices(["Yes", "No"]) + EXPR, a="No. + 3 only adds 3. 3 × (1,250 + 375) is 3 times as large."),
    ],
    exit=[
        dict(prompt="Write an expression: add 9 and 6, then multiply by 5.", svg=chunks_v("add 9 and 6", "multiply by 5"), work=EXPR, a="5 × (9 + 6)"),
        dict(prompt="Do not work it out. How does 2 × (3,456 + 128) compare with 3,456 + 128?", svg=expr("2 × (3,456 + 128)", fs=40),
             work=f'<p class="frame">It is {SBOX} times as large.</p>', a="2 times as large (twice as large)"),
    ],
)

# ---------- Awsaj custom guide in Guide D format (5.OA.A.2), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.OA.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We turn words into expressions (“add 8 and 7, then multiply by 2” is 2 × (8 + 7)) and read what an expression means without working it out (3 × (18,932 + 921) is 3 times as large as 18,932 + 921).</p>
<div class="dnm"><b>Do not miss:</b> the first step goes in parentheses; “then …” goes outside. A number × ( ) tells how many times as large: no calculating needed.</div>
<h4>Key model</h4><p>Word cards: the first step in a blue card (it becomes the blue parentheses), “then”, the second step in a gray card (outside). Bar models: one bar, and the same bar 3 times.</p>
<h4>Standard</h4><p>CCSS 5.OA.A.2: write simple expressions that record calculations with numbers, and interpret numerical expressions without evaluating them.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, time, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Parentheses first: (5 + 7) × 2 = 24.</li><li>Double = × 2: double 9 = 18.</li><li>Word to sign: the sum of 4 and 5 = 4 + 5.</li></ul>
<div class="dnm"><b>Gate:</b> if the operation words (sum, difference, product, double, share) are not secure, pre-teach a word-to-sign card before the lesson: add / sum / plus → +; subtract / difference / from → −; multiply / times / product / double → ×; divide / share / half → ÷.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>expression</b> = numbers and signs, no =</li><li><b>sum / product</b> = add / multiply</li><li><b>times as large</b> = that many of them</li></ul>
<h4>Teacher words</h4><ul><li>“What happens first? Put it in parentheses.”</li><li>“What happens then? It goes outside.”</li><li>“Do we need to work it out to compare?”</li><li>“How many of them are there?”</li></ul>
<h4>Routine</h4><p>Words to expression: read it, find “then”, write the first step in ( ), add the second step outside. Expression to words: say the inside first, then the outside.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Words card: add 8 and 7 (blue), then multiply by 2 (gray).</li><li>Write (8 + 7), then 2 × (8 + 7). Show the bar: two of the same bar.</li><li>Interpret 3 × (18,932 + 921) with bars: 3 times as large, no calculating.</li><li>We Do: −, ÷, expression to words, and “half as large”.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 2 × 8 + 7:</b> “Which part is first? It needs parentheses.”</li><li><b>Calculating huge numbers:</b> “Do we need to? How many of them?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A writes the first step in parentheses, partner B adds the second step; swap. Stem: “First ___, then ___. I write ___.”</p>
<h4>Watch for</h4><ul><li><b>“Subtract 3 from 10” written 3 − 10:</b> “from 10” means start at 10.</li><li><b>3 ÷ (6 + 9):</b> for ÷ the order matters; the group is divided by 3.</li></ul>
<h4>If stuck</h4><p>Cover the second card. Write only the first step in ( ). Then uncover it.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students may underline “then” in each prompt.</p>
<h4>Skip if overloaded</h4><p>Protect: words to expression with ( ), and “n × ( ) is n times as large”. Reduce or skip: the sticker story and Nouf's error.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 × (9 + 6). Shows: writes the first step in parentheses and the second outside.</li><li>2 × (3,456 + 128) is 2 times as large. Shows: interprets without evaluating.</li></ul>
<h4>Show call</h4><p>Show 4 × 7 + 2 beside 4 × (7 + 2). “Which one matches ‘add 7 and 2, then multiply by 4’? How do you know?” (4 × (7 + 2): the first step goes in parentheses.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First ___, then ___. I write ___.” · “___ × ( ) is ___ times as large as ___.”</p><h4>Support</h4><p>Word-to-sign card on the table. Blue first step, gray second step.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a place value chart and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="Parentheses first.", say="“What is inside the parentheses? Do that first.”",
        ell="Cup two hands around 5 + 7 and say “parentheses first”.",
        tier2="Two towers of 12 cubes (5 + 7 each).",
        watch="5 + 14 = 19 (× first). Say: “Parentheses beat ×. What is 5 + 7?”"),
    _gd(point="double = × 2.", ell="Gesture: two hands, the same amount in each.",
        tier2="Counters: 9 in each hand, then count all.",
        watch="Writing 11 (9 + 2). Say: “Double means two of them: 9 and 9.”"),
    _gd(point="Word to sign: sum = add.", ell="Word-to-sign card.",
        tier2="Forced choice from the card: “sum: + or ×?”",
        watch="Choosing 4 × 5 (mixing sum and product). Say: “Sum is add. Product is times.”",
        stuck="Gate: pre-teach the word-to-sign card."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The first step goes in parentheses; “then” the second step goes outside. n × ( ) is n times as large.",
                       ell="Pre-teach 3 words only: expression, sum / product, times as large. Point to the blue card, then the blue parentheses.",
                       student="“First ___, then ___. I write ___.” Rehearse: choral, partner, on your own.",
                       tier2="Access (EE-style): build it with cubes. Make 8 + 7 as one tower; “multiply by 2” makes a second tower the same. Two towers = 2 × (8 + 7).")
for p, g in zip(L["ido"], [
    _gd(point="Words to expression: the first step in ( ), the second step outside.", say="“What happens first? Put it in parentheses.”", student="“First add 8 and 7, then multiply by 2. I write 2 × (8 + 7).”",
        ell="Point to the blue card, then the blue parentheses.",
        tier2="Build one tower of 8 + 7 cubes, then a second the same: 2 × (8 + 7).",
        watch="2 × 8 + 7 (no parentheses: that is 23, not 30)."),
    _gd(point="Interpret without calculating: 3 × ( ) is 3 times as large.", say="“Do we need to work it out? How many of them?”", student="“3 × (18,932 + 921) is 3 times as large as 18,932 + 921.”",
        ell="Pre-teach “times as large” with towers: 1 tower, then 3 towers the same.",
        tier2="Count the bars: 1 on top, 3 below.",
        watch="Starting to add 18,932 + 921. Say: “Stop. Do we need the answer, or just how many?”",
        reveals="Reads the structure, not the numbers."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="“Subtract 3 from 10” is 10 − 3, in ( ), then × 4.", say="“From 10: where do we start?”", watch="(3 − 10) × 4, or 10 − 3 × 4. Say: “From 10 means start at 10.”", ell="Partner A writes the first step, partner B the second.",
        tier2="10 cubes, take away 3, then make 4 towers the same."),
    _gd(point="÷ outside the parentheses: (6 + 9) ÷ 3.", watch="3 ÷ (6 + 9) (the order of ÷ matters).", student="“First add 6 and 9, then divide by 3.”",
        ell="Pre-teach “divide by” with a gesture: hand chops the bar into parts.",
        tier2="15 counters shared into 3 cups."),
    _gd(point="Expression to words: say the inside first, then the outside.", say="“What is in the parentheses? What is outside?”",
        ell="Frame: “Inside is ___. Outside is ___.” Read each choice aloud.",
        tier2="Cover the 5 × with a finger. Read the inside first, then uncover.",
        watch="Choosing “multiply 5 by 12, then subtract 4” (that is 5 × 12 − 4)."),
    _gd(point="÷ 2 makes it half as large.", say="“We split it into 2 equal parts.”",
        ell="Pre-teach “half” and “twice”: fold and unfold a strip.",
        watch="Choosing “twice as large” because of the 2. Say: “Is it × 2 or ÷ 2?”",
        tier2="Fold a paper strip in half.", reveals="Interprets ÷ without calculating."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Words to expression with +, then ×.",
        steps="1. Read card 1: add 4 and 5. Write (4 + 5). 2. Read card 2: multiply by 3. Write 3 × outside. 3. Expression: 3 × (4 + 5).",
        tell="“The first card goes in parentheses. The “then” card goes outside. You do not need to work it out.”",
        ell="Frame: “First add 4 and 5, then multiply by 3. I write 3 × (4 + 5).”",
        tier2="Build a tower of 4 + 5 cubes, then 3 towers the same.",
        watch="3 × 4 + 5. Say: “Where are the parentheses? What happens first?”"),
    _gd(point="★ Words to expression with −, then ×.",
        steps="1. Card 1: subtract 2 from 9. Start at 9: (9 − 2). 2. Card 2: multiply by 6 outside. 3. Expression: 6 × (9 − 2).",
        tell="“Look out for “from 9”: start at 9, then take away 2.”",
        ell="Point to “from” and say “start here”. Gesture: finger on 9, then step back 2.",
        tier2="9 cubes, take 2 away, then 6 towers the same.",
        watch="(2 − 9) × 6: “from 9” means start at 9."),
    _gd(point="★ “double it” = × 2 of the whole sum.",
        steps="1. Sum of 20 and 30: (20 + 30). 2. Double it: 2 × the whole thing. 3. Match: B, 2 × (20 + 30).",
        tell="““It” means the whole sum. Look for the choice with parentheses around 20 + 30.”",
        ell="Pre-teach “sum” = add and “double” = × 2. Frame: “Double the sum is 2 × (20 + 30).”",
        tier2="Forced choice between A and B only. Ask: “Is only 20 doubled, or both?”",
        watch="2 × 20 + 30 (only the 20 is doubled)."),
    _gd(point="★★ Expression to words.",
        steps="1. Read inside the parentheses: 15 − 6. Say “subtract 6 from 15”. 2. Read outside: × 2. Say “then multiply by 2”. 3. Fill the boxes.",
        tell="“Say the inside first, then the outside. Look out: “subtract 6 from 15” puts the 6 first.”",
        tier2="Cover × 2 while doing the first line.",
        watch="Writing “Subtract 15 from 6”. Say: “Which number do we start at?”",
        student="“Subtract 6 from 15, then multiply by 2.”", ell="Use the frame words: subtract, from, then, multiply."),
    _gd(point="★★ n × ( ) is n times as large.",
        steps="1. Look at the top bar: 2,345 + 678. 2. Count the bars below: 4. 3. Write 4 in the box.",
        tell="“Do not work it out. Count how many of the same bar.”",
        ell="Frame: “4 × ( ) is 4 times as large.” Choral, then partners.",
        tier2="Count the bars.", watch="Trying to add 2,345 + 678. Say: “Do we need the answer? Count the bars.”"),
    _gd(point="★★ Compare without calculating: 7 of them is more than 5 of them.",
        steps="1. Look inside: both are (48 + 25), the same. 2. Look outside: 7 × and 5 ×. 3. 7 of them is more than 5 of them, so A.",
        tell="“Look at what is the same and what is different. You do not need to work it out.”",
        ell="Frame: “A is larger because 7 of them is more than 5 of them.”",
        tier2="Draw 7 bars and 5 bars of the same length.",
        watch="Working out both, slowly, or choosing B. Say: “The inside is the same. Compare the outside.”",
        reveals="Uses structure to compare."),
    _gd(point="★★★ Story to expression: (12 + 8) ÷ 4.",
        steps="1. First step: 12 and 8 more: (12 + 8). 2. Then share among 4: ÷ 4 outside. 3. Expression: (12 + 8) ÷ 4. 4. Work it out: 20 ÷ 4 = 5.",
        tell="“Find the first thing that happens in the story. Look out for “then”.”",
        ell="Pre-teach “gets more” (+) and “shares equally” (÷). Underline each in the story.",
        watch="12 + 8 ÷ 4 (no parentheses).", tier2="Skip if overloaded."),
    _gd(point="★★★ Adding 3 is not 3 times as large.",
        steps="1. Look at the outside: + 3. 2. Ask: “Does + 3 make 3 of them?” No. 3. Fix it: 3 × (1,250 + 375).",
        tell="“Look out: + 3 only adds 3. Times as large needs ×.”",
        ell="Frame: “Nouf is wrong because + 3 only adds 3.”",
        watch="Agreeing with Nouf because of the 3. Say: “+ 3 or × 3? Which makes 3 bars?”",
        student="“Nouf is wrong. 3 × (1,250 + 375) is 3 times as large.”", tier2="Skip if overloaded.", reveals="Knows the difference between + 3 and × 3."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Words to expression: 5 × (9 + 6).",
        ell="Remind once: “The first card goes in parentheses.”",
        tier2="Word cards stay on the desk. Point to the blue card.",
        watch="5 × 9 + 6 (no parentheses). Note who drops them.",
        reveals="Writes the first step in parentheses. Students who write 5 × 9 + 6 need the word cards again."),
    _gd(point="Interpret: 2 × ( ) is twice as large.",
        ell="Read “times as large” aloud once.",
        tier2="Allow a quick sketch: one bar, then two bars.",
        watch="Working out 3,456 + 128, or writing 3,584. Note who calculates.",
        reveals="Interprets without evaluating. Students who calculate need the bar model again."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">81 ÷ 9 =</p>', a="9", slide="81 ÷ 9 = ___", strand="Divide", when="fluency", calc=True),
    dict(q=f'Circle the prime number.{choices([21, 23, 27])}', a="23", slide="Circle the prime number: 21, 23, 27.",
         strand="Prime numbers", when="last week", calc=False),
    dict(q=f'Round to the nearest 100.<p class="big">4,850 → {BOX}</p>', a="4,900", slide="Round 4,850 to the nearest 100.", strand="Rounding", when="last month", calc=False),
    dict(q='<p class="big">7,003 − 2,648 =</p>', a="4,355", slide="7,003 − 2,648 = ___", strand="Subtract", when="last term", calc=True),
]
L["student_intro"] = "In this lesson we will write expressions from words. We will say what an expression means in words."
warm_guide(L, ["divide", "prime numbers", "rounding", "subtract"])
_w = "In this problem we write an expression from words."
intros(L,
    learn="In this part we learn the words expression, sum, product and times as large.",
    prereq=["In this problem we work out the parentheses first.", "In this problem we double a number.",
            "In this problem we find the sum of 4 and 5."],
    ido=[_w, "In this problem we compare two expressions without working them out."],
    wedo=[_w, _w, "In this problem we match words to an expression.", "In this problem we compare two expressions without working them out."],
    youdo=[_w, _w, "In this problem we choose the expression that matches the words.", "In this problem we write an expression in words.",
           "In this problem we compare without working it out.", "In this problem we find which is larger.",
           "In this problem we write one expression for a story.", "In this problem we check what Nouf says."],
    exit=[_w, "In this problem we compare without working it out."])
fit_boxes(L)


# ---- 26 Nov additions: tools on every problem, Visual / concrete support card on every problem, warm-up notes (qw6 part 3) ----
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def EQ(g, e, tot=True):
    return {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", **({"answer": g * e} if tot else {})}


def PW(parts):
    return {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": list(parts), "answer": sum(parts)}


def _two(a, op, b, op2, n):
    first = a + b if op == "+" else a - b
    inner = f"{a} {op} {b}" if op == "+" else f"{a} − {b}"
    tot = first * n if op2 == "×" else first // n
    expr_ = f"{n} × ({inner})" if op2 == "×" else f"({inner}) ÷ {n}"
    t1 = PW([a, b]) if op == "+" else {"k": "barmodel", "mode": "partwhole", "whole": a, "parts": [b, "?"], "answer": first}
    t2 = EQ(n, first) if op2 == "×" else {"k": "barmodel", "mode": "share", "total": first, "groups": n, "each": "?", "answer": tot}
    con = [f"Build the first step with cubes: {inner} makes a tower of {first}.",
           (f"Then multiply by {n}: build {n} towers the same." if op2 == "×" else f"Then divide by {n}: share the tower into {n} equal parts."),
           f"The cup or ring around the first tower is the ( ): {expr_}."]
    vis = [f"Draw one bar for {inner}.", (f"Draw {n} of the same bar under it." if op2 == "×" else f"Cut the bar into {n} equal parts."), f"Write {expr_}."]
    return _S(con, vis, "“The first step goes in ( ). Then the second step goes outside.”", [t1, t2]), [t1, t2]


def _large(n, inner, half=False):
    t = EQ(n, 1, tot=False) if not half else {"k": "barmodel", "mode": "share", "total": 1, "groups": 2, "each": "?"}
    return _S([f"Make one tower of cubes for {inner} (any size: we do not count it).",
               (f"Make {n} towers the same. Line them up: {n} times as large." if not half else "Split the tower into 2 equal parts: one part is half as large.")],
              [f"Draw one bar for {inner}.", (f"Draw {n} of the same bar: {n} times as large." if not half else "Cut the bar in half.")],
              "“We do not need to work it out. Count how many of the same bar.”", [t]), [t]


SUP, TOOLS = {}, {}
c, t = _two(8, "+", 7, "×", 2); ido0 = (c, t)
c2, t2 = _large(3, "18,932 + 921")
SUP["ido"] = [ido0[0], c2]; TOOLS["ido"] = [ido0[1], t2]
w = [_two(10, "−", 3, "×", 4), _two(6, "+", 9, "÷", 3), _two(12, "−", 4, "×", 5), _large(2, "562 + 438", half=True)]
SUP["wedo"] = [x[0] for x in w]; TOOLS["wedo"] = [x[1] for x in w]
y = [_two(4, "+", 5, "×", 3), _two(9, "−", 2, "×", 6), _two(20, "+", 30, "×", 2), _two(15, "−", 6, "×", 2), _large(4, "2,345 + 678"),
     (_S(["Make 1 tower for 48 + 25. Make 7 towers and 5 towers the same.", "7 towers are more than 5 towers."], ["Draw 7 bars and 5 bars of the same length."],
         "“Same inside. Compare how many.”", [EQ(7, 73), EQ(5, 73)]), [EQ(7, 73), EQ(5, 73)]),
     _two(12, "+", 8, "÷", 4),
     (_S(["Make a tower for 1,250 + 375. Add 3 cubes: just a little taller.", "Make 3 towers the same: 3 times as large."], ["Draw the bar and a tiny bit more; then 3 bars."],
         "“+ 3 adds 3. × 3 makes 3 of them.”", [EQ(3, 1625)]), [EQ(3, 1625)])]
SUP["youdo"] = [x[0] for x in y]; TOOLS["youdo"] = [x[1] for x in y]
e = [_two(9, "+", 6, "×", 5), _large(2, "3,456 + 128")]
SUP["exit"] = [x[0] for x in e]; TOOLS["exit"] = [x[1] for x in e]
SUP["prereq"] = [_S(["Build 5 + 7 as one tower: 12. Make 2 towers the same: 24."], ["Draw a bar of 5 and 7. Draw it twice."], "“Parentheses first.”", [PW([5, 7]), EQ(2, 12)]),
                 _S(["Put 9 counters in each hand: 18."], ["Draw 2 bars of 9."], "“Double is 2 of them.”", [EQ(2, 9)]),
                 _S(["Join 4 cubes and 5 cubes: a sum is an add."], ["Draw a bar of 4 and 5 joined."], "“Sum means add.”", [PW([4, 5])])]
TOOLS["prereq"] = [[PW([5, 7]), EQ(2, 12)], [EQ(2, 9), {"k": "multchart", "col": 2, "hit": [9, 2]}], [PW([4, 5])]]
for _k in SUP:
    assert len(SUP[_k]) == len(L[_k]) == len(TOOLS[_k]), _k
    for _p, _s, _t in zip(L[_k], SUP[_k], TOOLS[_k]):
        _p["guide"] = _gd(tools=_t) + _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="We divide 81 by 9.", steps=["Think: 9 times what is 81?", "9 × 9 = 81.", "Write 9."], point="Division undoes multiplication.", ell="Frame: “81 divided by 9 is ___.”",
        tier2="Read down the 9 column of the chart.", watch="Writing 8. Response: “Check: 9 × 8 = 72.”", tools=[{"k": "multchart", "col": 9, "hit": [9, 9]}],
        support=_S(["Make groups of 9 from 81 cubes: 9 groups."], ["Draw a 9 by 9 array."], "“How many 9s make 81?”", [{"k": "array", "rows": 9, "cols": 9, "showTotal": True}])),
    _gd(intro="We find a prime number.", steps=["21 = 3 × 7.", "27 = 3 × 9.", "23 has only 1 × 23: circle 23."], point="A prime has exactly 2 factors: 1 and itself.",
        ell="Frame: “23 is prime because ___.”", tier2="Try rectangles with counters.", watch="Circling 21 (odd). Response: “Is 21 in the 3 times table?”",
        tools=[{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "array", "rows": 1, "cols": 23, "showTotal": True}],
        support=_S(["Make rectangles with 21, 23 and 27 counters. Only 23 makes just 1 row."], ["Draw the rectangles."], "“1 rectangle only: prime.”", [{"k": "array", "rows": 1, "cols": 23}])),
    _gd(intro="We round to the nearest 100.", steps=["4,850 is between 4,800 and 4,900.", "It is exactly halfway: round up.", "4,900."], point="A number exactly halfway rounds up.",
        ell="Frame: “4,850 rounds to ___.”", tier2="Use the number line.", watch="Writing 4,800. Response: “Halfway rounds up.”",
        tools=[{"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": "all", "marks": [4850]}],
        support=_S(["Build 4,850 with base-10: 48 hundreds and 5 tens."], ["Draw the line 4,800 to 4,900. Mark 4,850 in the middle."], "“Halfway rounds up.”",
                   [{"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": "all", "marks": [4850]}])),
    _gd(intro="We subtract 4-digit numbers.", steps=["Ones 3 − 8: exchange through the zeros: 13 − 8 = 5.", "Tens 9 − 4 = 5. Hundreds 9 − 6 = 3.", "Thousands 6 − 2 = 4: 4,355."],
        point="7,003 has no tens or hundreds, so we exchange 1 thousand down the columns.", ell="Frame: “7,003 take away 2,648 is ___.”", tier2="Use the column method in steps.",
        watch="Writing 5,645 (smaller from larger). Response: “Top minus bottom. Exchange.”", tools=[{"k": "column", "op": "-", "a": "7003", "b": "2648"}],
        support=_S(["Build 7,003 with base-10. Exchange 1 thousand into hundreds, tens and ones. Take away 2,648."], ["Draw a bar: 7,003 = 2,648 + ?."], "“Exchange when the top is too small.”",
                   [{"k": "column", "op": "-", "a": "7003", "b": "2648"}])),
]
for w_, g_ in zip(L["warm4"], L["warm4_guides"]): w_["guide"] = g_

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel expression multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [9, 9]}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 9, "area": 81, "answer": 9}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [3, 7]}, {"k": "areamodel", "a": 3, "b": 7, "split": [[3], [5, 2]]}],
        [{"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": "all", "marks": [4850]}, {"k": "zoomline", "n": "4,850", "round": "100"}, {"k": "pvchart", "digits": "4,850", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "-", "a": "7003", "b": "2648"}, {"k": "pvchart", "digits": "7003", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 7003, "b": 2648, "op": "-"}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 7], "answer": 12}, {"k": "expression", "expr": "(5 + 7) × 2", "steps": True, "model": True}, {"k": "barbuilder", "story": "(5 + 7) × 2 =", "target": {"mode": "partwhole", "whole": "?", "parts": [5, 7], "answer": 12, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 9, "total": "?", "answer": 18}, {"k": "multchart", "col": 2, "hit": [9, 2]}, {"k": "barbuilder", "story": "double 9 =", "target": {"mode": "equal", "groups": 2, "each": 9, "total": "?", "answer": 18, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 5], "answer": 9}, {"k": "expression", "expr": "4 × 5 4 + 5 5 − 4", "steps": True, "model": True}, {"k": "multchart", "col": 5, "hit": [4, 5]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}, {"k": "barbuilder", "story": "Write an expression: add 8 and 7, then multiply by 2.", "target": {"mode": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1, "total": "?"}, {"k": "expression", "expr": "3 × (18,932 + 921)", "steps": True, "model": True}, {"k": "barbuilder", "story": "How does 3 × (18,932 + 921) compare with 18,932 + 921? Do not work it out.", "target": {"mode": "equal", "groups": 3, "each": 1, "total": "?", "k": "barmodel"}}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}, {"k": "barbuilder", "story": "Write an expression: subtract 3 from 10, then multiply by 4.", "target": {"mode": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15}, {"k": "barbuilder", "story": "Write an expression: add 6 and 9, then divide by 3.", "target": {"mode": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [4, "?"], "answer": 8}, {"k": "expression", "expr": "5 × (12 − 4)", "steps": True, "model": True}, {"k": "barbuilder", "story": "Circle the words that match 5 × (12 − 4).", "target": {"mode": "partwhole", "whole": 12, "parts": [4, "?"], "answer": 8, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "share", "total": 1, "groups": 2, "each": "?"}, {"k": "expression", "expr": "(562 + 438) ÷ 2", "steps": True, "model": True}, {"k": "barbuilder", "story": "Compare (562 + 438) ÷ 2 with 562 + 438. Do not work it out.", "target": {"mode": "share", "total": 1, "groups": 2, "each": "?", "k": "barmodel"}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 5], "answer": 9}, {"k": "barbuilder", "story": "Write an expression: add 4 and 5, then multiply by 3.", "target": {"mode": "partwhole", "whole": "?", "parts": [4, 5], "answer": 9, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [2, "?"], "answer": 7}, {"k": "barbuilder", "story": "Write an expression: subtract 2 from 9, then multiply by 6.", "target": {"mode": "partwhole", "whole": 9, "parts": [2, "?"], "answer": 7, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 30], "answer": 50}, {"k": "expression", "expr": "2 × 20 + 30", "steps": True, "model": True}, {"k": "barbuilder", "story": "Circle the expression for “the sum of 20 and 30, then double it”.", "target": {"mode": "partwhole", "whole": "?", "parts": [20, 30], "answer": 50, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9}, {"k": "barbuilder", "story": "Write it in words.", "target": {"mode": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 1, "total": "?"}, {"k": "expression", "expr": "4 × (2,345 + 678)", "steps": True, "model": True}, {"k": "barbuilder", "story": "Do not work it out. Complete the sentence.", "target": {"mode": "equal", "groups": 4, "each": 1, "total": "?", "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 73, "total": "?", "answer": 511}, {"k": "expression", "expr": "7 × (48 + 25)", "steps": True, "model": True}, {"k": "barbuilder", "story": "Circle the larger one. Do not work it out.", "target": {"mode": "equal", "groups": 7, "each": 73, "total": "?", "answer": 511, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20}, {"k": "barbuilder", "story": "Saad has 12 stickers. Saad gets 8 more. Then Saad shares them equally among 4 friends. Write one expression.", "target": {"mode": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1625, "total": "?", "answer": 4875}, {"k": "expression", "expr": "(1,250 + 375) + 3", "steps": True, "model": True}, {"k": "barbuilder", "story": "Nouf says (1,250 + 375) + 3 is 3 times as large as 1,250 + 375. Is Nouf correct? Circle Yes or No. Fix the expression.", "target": {"mode": "equal", "groups": 3, "each": 1625, "total": "?", "answer": 4875, "k": "barmodel"}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}, {"k": "barbuilder", "story": "Write an expression: add 9 and 6, then multiply by 5.", "target": {"mode": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 1, "total": "?"}, {"k": "expression", "expr": "2 × (3,456 + 128)", "steps": True, "model": True}, {"k": "barbuilder", "story": "Do not work it out. How does 2 × (3,456 + 128) compare with 3,456 + 128?", "target": {"mode": "equal", "groups": 2, "each": 1, "total": "?", "k": "barmodel"}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "digits": "81", "cols": ["T", "O"]}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}),
        ({"k": "counters", "n": 23, "rows": 23}, {"k": "array", "rows": 1, "cols": 23}),
        ({"k": "pvchart", "digits": "4,850", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": "all", "marks": [4850]}),
        ({"k": "base10", "a": 7003, "b": 2648, "op": "-"}, {"k": "column", "op": "-", "a": "7003", "b": "2648"}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 7], "answer": 12}),
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 9, "total": "?", "answer": 18}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 5], "answer": 9}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 15, "total": "?", "answer": 30}),
        ({"k": "pvchart", "digits": "18,932", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1, "total": "?"}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}),
        ({"k": "pvchart", "digits": "12", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [4, "?"], "answer": 8}),
        ({"k": "pvchart", "digits": "562", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 1, "groups": 2, "each": "?"}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 5], "answer": 9}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 9, "total": "?", "answer": 27}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [2, "?"], "answer": 7}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 7, "total": "?", "answer": 42}),
        ({"k": "pvchart", "digits": "2", "cols": ["O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 30], "answer": 50}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 9, "total": "?", "answer": 18}),
        ({"k": "pvchart", "digits": "2,345", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 1, "total": "?"}),
        ({"k": "pvchart", "digits": "48", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 73, "total": "?", "answer": 511}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
        ({"k": "pvchart", "digits": "1,250", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1625, "total": "?", "answer": 4875}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 15, "total": "?", "answer": 75}),
        ({"k": "pvchart", "digits": "3,456", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 1, "total": "?"}),
    ],
})
