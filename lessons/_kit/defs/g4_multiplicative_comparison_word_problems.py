"""G4 · Multiplicative comparison word problems: how many times as many? (unknown multiplier)
(custom CCSS lesson #39, 4.OA.A.2). No White Rose step exists. Written for SPED/ELL from the standard and its
Essential Element. Key model: comparison bar models; the unknown is ringed in orange. Additive comparison (how many
more?) is drawn as the extra part of the long bar, so students can tell the two apart. Money is Qatari riyals (QR)."""
from lessons import SBOX, lines, yes_no, choices
from defs._yb18 import gd as _gd
from defs._g4_problems import S, BLUE, LORANGE
from defs._w10_g4g5 import cmp_bars, PINK

ANS = lambda t: f'<p class="frame" style="line-height:10mm">{t.replace("□", SBOX)}</p>'
TA = lambda a, b: ANS(f"{a} is □ times as many as {b}.")


def U(sn, small, bn, big, k, plain=False, unit=None, sl=None, bl=None):
    """unknown multiplier: small bar of 1 cell, long bar of k cells (dashed) labeled '? times'."""
    unit = unit or (60 if k <= 6 else 50)
    return cmp_bars([dict(name=sn, n=1, cell=sl or str(small), right=sl or str(small), fill=LORANGE),
                     dict(name=bn, n=k, dashed=True, plain=plain, mid="? times", right=bl or str(big))], unit=unit, lw=86, h=44)


def P(sn, small, bn, big, k, unit=None, cell=None, right_b="?"):
    """unknown product or unknown small amount: small bar of 1 cell, long bar of k labeled cells."""
    unit = unit or (60 if k <= 6 else 50)
    return cmp_bars([dict(name=sn, n=1, cell=str(small), right=str(small), fill=LORANGE),
                     dict(name=bn, n=k, cell=cell or str(small), right=right_b)], unit=unit, lw=86, h=44)


def M(sn, small, bn, big, k, unit=60):
    """how many more: the extra part of the long bar is pink with '? more' under it."""
    return cmp_bars([dict(name=sn, n=1, cell=str(small), right=str(small), fill=LORANGE),
                     dict(name=bn, n=k, cell=[str(small)] + [""] * (k - 1), fill=[LORANGE] + [PINK] * (k - 1),
                          right=str(big), under=(1, k, "? more"))], unit=unit, lw=86, h=44)


L = dict(
    id="G4_Multiplicative_comparison_word_problems", warm_h=30, check_h=44,
    tools=["counters", "multchart", "grid", "rod"],
    grade="Grade 4",
    title="Multiplicative comparison word problems: how many times as many? (unknown multiplier)",
    ican="I can divide to find how many times as many, and tell it apart from how many more.",
    ccss="4.OA.A.2",
    wrm="Custom CCSS lesson · #39",
    warm_domains=["Place value", "Fractions", "Time", "Subtract"],
    warm=[
        dict(low=dict(q=f'<p class="big">5,000 + 300 + 8 = {SBOX}</p>', a="5,308", slide="5,000 + 300 + 8 = ___"),
             high=dict(q=f'<p class="frame">60,000 + 4,000 + 70 + 2 = {SBOX}</p>', a="64,072", slide="60,000 + 4,000 + 70 + 2 = ___")),
        dict(low=dict(q=f'Which fraction is equal to 1 whole?{choices(["3/4", "4/4", "1/4"])}', a="4/4", slide="Which fraction is equal to 1 whole: 3/4, 4/4 or 1/4?"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">5/8 ◯ 5/6</p>', a="5/8 < 5/6", slide="Write <, > or =: 5/8 ○ 5/6")),
        dict(low=dict(q=f'What time is 15 minutes before 9:00?<p class="big">{SBOX}</p>', a="8:45", slide="What time is 15 minutes before 9:00? ___"),
             high=dict(q=f'What time is 35 minutes before 1:10?<p class="big">{SBOX}</p>', a="12:35", slide="What time is 35 minutes before 1:10? ___")),
        dict(low=dict(q=f'<p class="big">524 − 186 = {SBOX}</p>', a="338", slide="524 − 186 = ___"),
             high=dict(q=f'<p class="big">6,003 − 2,457 = {SBOX}</p>', a="3,546", slide="6,003 − 2,457 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">24 ÷ 6 = {SBOX}</p>', a="4", slide="24 ÷ 6 = ___"),
        dict(q=f'<p class="big">{SBOX} × 5 = 30</p>', a="6", slide="___ × 5 = 30"),
        dict(q=f'{P("", 5, "", 15, 3, right_b="15")}<p class="frame">15 is {SBOX} times as many as 5.</p>', a="3",
             slide="15 is ___ times as many as 5."),
    ],
    intro=dict(
        vocab=[("how many times as many?", "divide: big ÷ small"), ("how many more?", "subtract: big − small"),
               ("unknown", "the number we find (n or ?)")],
        svg=U("Red", 6, "Blue", 18, 3),
        rule="Times as many? Divide: big ÷ small. More? Subtract: big − small.",
        stem="___ ÷ ___ = ___, so ___ is ___ times as many as ___.",
    ),
    ido=[
        dict(prompt="Red ribbon: 6 inches. Blue ribbon: 18 inches. How many times as long is the blue ribbon?",
             svg=U("Red", 6, "Blue", 18, 3),
             work=S("18 = n × 6,  n = 18 ÷ 6 = □"), a="18 = n × 6. n = 18 ÷ 6 = 3. 3 times as long.",
             notes="DO: Point to the red bar: 6 inches. 'How many 6s fit in the blue bar?' Mark the copies: 6, 12, 18. 3 copies. SAY: '18 is n times as many as 6, so 18 = n × 6. To find n, I divide: 18 ÷ 6 = 3.'"),
        dict(prompt="Ana has 12 stickers. Leo has 4. How many more? How many times as many?",
             svg=M("Leo", 4, "Ana", 12, 3),
             work=S("More: 12 − 4 = □ &nbsp; Times: 12 ÷ 4 = □"), a="12 − 4 = 8 more. 12 ÷ 4 = 3 times as many.",
             notes="THINK ALOUD: 'Same numbers, two questions.' Point to the pink part: 'More is the extra part: 12 − 4 = 8.' Then mark copies of 4: 'Times as many is how many copies: 12 ÷ 4 = 3.' Write MORE → − and TIMES → ÷ on the board."),
        dict(wide=True, prompt="A bike costs QR 72. It costs 8 times as much as a ball. How much does the ball cost?",
             svg=cmp_bars([dict(name="Ball", n=1, cell="b", right="b = ?", fill=LORANGE),
                           dict(name="Bike", n=8, cell="b", right="QR 72")], unit=52, lw=86),
             work=S("72 = 8 × b,  b = 72 ÷ 8 = QR □"), a="72 = 8 × b. b = 72 ÷ 8 = 9. The ball costs QR 9.",
             notes="SAY: 'Now we know the times: 8. The unknown is the small amount, b.' Point: 8 cells of b make QR 72. 'Share QR 72 into 8 equal cells: 72 ÷ 8 = 9.' Check: 8 × 9 = 72."),
    ],
    wedo=[
        dict(prompt="A tree is 35 feet tall. A bush is 5 feet tall. How many times as tall is the tree?",
             svg=U("Bush", 5, "Tree", 35, 7),
             work=S("35 = n × 5,  n = □ times as tall"), a="n = 35 ÷ 5 = 7. 7 times as tall.",
             notes="ASK: 'Times as tall: divide or subtract?' Divide. Partners skip count 5s to 35 on the cells: 7. Say the stem."),
        dict(prompt="Jo ran 24 laps. Max ran 6 laps. How many more? How many times as many?",
             svg=M("Max", 6, "Jo", 24, 4, unit=54),
             work=S("More: 24 − 6 = □ &nbsp; Times: 24 ÷ 6 = □"), a="24 − 6 = 18 more laps. 24 ÷ 6 = 4 times as many.",
             notes="Partner A answers more (subtract), partner B answers times (divide). Swap and check with the bar: pink part 18, four copies of 6."),
        dict(prompt="A cat weighs 12 pounds. A dog weighs 4 times as much. What does the dog weigh?",
             svg=P("Cat", 12, "Dog", 48, 4),
             work=S("d = 4 × 12 = □ pounds"), a="d = 4 × 12 = 48 pounds.",
             notes="ASK: 'What do we know: the times or the big amount?' The times. 'So multiply: 4 × 12 = 48.' Contrast: 'When the times is unknown, we divide.'"),
        dict(prompt="A game costs QR 40. That is 5 times as much as a book. How much is the book?",
             svg=cmp_bars([dict(name="Book", n=1, cell="b", right="b = ?", fill=LORANGE),
                           dict(name="Game", n=5, cell="b", right="QR 40")], unit=60, lw=86),
             work=S("40 = 5 × b,  b = QR □"), a="40 = 5 × b. b = 40 ÷ 5 = 8. The book costs QR 8.",
             notes="Cold call: 'Which is bigger, the game or the book?' Game. '5 copies of the book make QR 40.' 40 ÷ 5 = 8. Check: 5 × 8 = 40."),
    ],
    youdo=[
        dict(stars=1, prompt="How many times as many?",
             svg=U("A", 4, "B", 20, 5, unit=56), work=S("20 ÷ 4 = □") + TA("20", "4"), a="20 ÷ 4 = 5. 20 is 5 times as many as 4."),
        dict(stars=1, prompt="Ella has 9 apples. Sam has 27. How many times as many does Sam have?",
             svg=U("Ella", 9, "Sam", 27, 3, plain=True, unit=70), work=S("27 = n × 9,  n = □"), a="n = 27 ÷ 9 = 3. 3 times as many."),
        dict(stars=1, prompt="Ty has 15 cards. Al has 5. How many more cards does Ty have?",
             svg=M("Al", 5, "Ty", 15, 3, unit=56), work=S("15 − 5 = □") + ANS("□ more cards"), a="15 − 5 = 10 more cards."),
        dict(stars=2, prompt="A shirt costs QR 8. A jacket costs QR 56. How many times as much is the jacket?",
             work=S("56 = n × 8", "n = □ ÷ □ = □"), a="n = 56 ÷ 8 = 7. 7 times as much."),
        dict(stars=2, prompt="A bike costs QR 90. That is 9 times as much as a helmet. How much is the helmet?",
             work=S("90 = 9 × h", "h = □ ÷ □ = □") + ANS("The helmet costs QR □"), a="h = 90 ÷ 9 = 10. The helmet costs QR 10."),
        dict(stars=2, prompt="Mia read 6 books. Tom read 42. How many times as many did Tom read? Use n.",
             work=S("□ = n × □", "n = □"), a="42 = n × 6. n = 42 ÷ 6 = 7. 7 times as many."),
        dict(stars=3, prompt="Ben has 32 marbles. Ali has 8. Tiny says: “Ben has 24 times as many.” Is Tiny right?",
             work=yes_no() + lines(2), a="No. Ben has 24 more (32 − 8). Ben has 4 times as many (32 ÷ 8 = 4)."),
        dict(stars=3, prompt="A dog weighs 48 pounds. A cat weighs 6 pounds. How many more? How many times as heavy?",
             work=S("More: □ − □ = □", "Times: □ ÷ □ = □"), a="48 − 6 = 42 pounds more. 48 ÷ 6 = 8 times as heavy."),
    ],
    exit=[
        dict(wide=True, prompt="A rope is 45 feet long. A string is 9 feet long. How many times as long is the rope?",
             work=S("45 = n × 9,  n = □") + ANS("□ times as long"), a="n = 45 ÷ 9 = 5. 5 times as long."),
        dict(wide=True, prompt="Lily has QR 28. That is 4 times as much as Sam has. How much does Sam have?",
             work=S("28 = 4 × s,  s = □") + ANS("Sam has QR □"), a="s = 28 ÷ 4 = 7. Sam has QR 7."),
    ],
)

# ---------- Awsaj custom guide (Guide D format), 4.OA.A.2 ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.OA.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To find how many times as many, divide the big amount by the small amount; to find how many more, subtract. “___ ÷ ___ = ___, so ___ is ___ times as many as ___.”</p>
<div class="dnm"><b>Do not miss:</b> the same two numbers answer two different questions. 12 and 4: 8 more (12 − 4), but 3 times as many (12 ÷ 4).</div>
<h4>Key model</h4><p>Comparison bars: the small bar is 1 cell; the long bar is copies of it. “Times” = count the copies. “More” = the extra (pink) part.</p>
<h4>Avoid</h4><p>Do not teach “times means multiply”. When the times is the unknown, we divide.</p>
<h4>EE access (M.EE.4.OA.1-2)</h4><p>Demonstrate the connection between repeated addition and multiplication. Tier 2: build the small amount with cubes, then count how many copies make the big amount; numbers within 30.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, fractions, time, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Divide: 24 ÷ 6 = 4.</li><li>Missing factor: □ × 5 = 30.</li><li>Read a comparison: 15 is 3 times as many as 5.</li></ul>
<div class="dnm"><b>Gate:</b> if □ × 5 = 30 is not secure, practice missing factors with a times table square first. That is the whole lesson in small.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>how many times as many?</b> = divide: big ÷ small</li><li><b>how many more?</b> = subtract: big − small</li><li><b>unknown</b> = the number we find (n or ?)</li></ul>
<h4>Three kinds</h4><ul><li>Times unknown: 18 = n × 6, n = 18 ÷ 6.</li><li>Big amount unknown: d = 4 × 12.</li><li>Small amount unknown: 72 = 8 × b, b = 72 ÷ 8.</li></ul>
<h4>Routine</h4><p>Read it, draw the bars, ask “times or more?”, write the equation with a letter, solve, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Ribbons: times unknown, 18 ÷ 6 = 3.</li><li>Stickers: more vs times with the same numbers.</li><li>Bike and ball: small amount unknown, 72 ÷ 8 = 9.</li></ol>
<h4>Watch for</h4><ul><li><b>Subtracts for times:</b> “Count the copies of 6 in the long bar.”</li><li><b>Multiplies 18 × 6:</b> “Is the answer bigger than both numbers? Check with the bar.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A asks “Times or more?”, partner B chooses ÷ or −. Swap.</p>
<h4>Watch for</h4><ul><li><b>Always divides:</b> in the dog problem the times is known: multiply.</li><li><b>Divides the wrong way (6 ÷ 24):</b> “Big ÷ small.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Times or more?” Then build with cubes.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Cubes and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: times as many (divide) vs more (subtract) with bars. Leave the ★★★ problems until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Rope 45 ft, string 9 ft: 45 ÷ 9 = 5 times. Shows: divides to find the unknown multiplier.</li><li>Lily QR 28 is 4 times as much as Sam: 28 ÷ 4 = QR 7. Shows: finds the small amount.</li></ul>
<h4>Show call</h4><p>Show a sample answer: “Nora has 30 beads. Sara has 5. Nora has 25 times as many.” Ask: “Is 25 the times or the more? How many 5s make 30?” (6 times as many.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ ÷ ___ = ___, so ___ is ___ times as many as ___.”</p><h4>Support</h4><p>Linking cubes, a times table square, a “Times? ÷ · More? −” card.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Divide: how many 6s in 24?", say="“How many 6s make 24?”",
        ell="Read aloud: “24 divided by 6 is 4.” Students echo.", tier2="Skip count 6s on fingers: 6, 12, 18, 24.",
        watch="Answering 18 (subtracting). “Divide: how many 6s?”"),
    _gd(point="Missing factor: the times is unknown.", say="“What times 5 makes 30?”",
        ell="Point to the box: “the unknown”. Frame: “6 times 5 is 30.”", tier2="Times table square: find 30 in the 5 column.",
        watch="Writing 25 (30 − 5) or 150. “What times 5?”",
        stuck="Gate: practice missing factors on the times table square before the lesson."),
    _gd(point="Read a comparison from bars: 3 copies of 5.", say="“How many copies of 5?”",
        ell="Frame: “15 is 3 times as many as 5.”", tier2="Count the cells with a finger.",
        watch="Writing 10 (15 − 5). “Count the copies, not the extra.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Times as many: divide big ÷ small. More: subtract big − small.",
                       ell="Pre-teach 3 words. Card on desk: “Times? ÷ · More? −”. Gesture: copies (stamp hand) vs extra (one hand sticks out).",
                       student="“___ ÷ ___ = ___, so ___ is ___ times as many as ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE M.EE.4.OA.1-2: build the small amount with cubes, then count copies to make the big amount.")
for p, g in zip(L["ido"], [
    _gd(point="Times unknown: 18 = n × 6, so n = 18 ÷ 6 = 3.", say="“How many 6s fit in 18?”",
        student="“18 ÷ 6 = 3, so 18 is 3 times as many as 6.”",
        steps="1. Draw red 6. 2. Draw blue 18. 3. Ask “how many 6s?” 4. 18 ÷ 6 = 3.",
        ell="Teach “times as long” = copies of the short ribbon. Use two paper strips.",
        tier2="Paper strips: lay the 6-inch strip along the 18-inch strip 3 times.",
        watch="Answering 12 (18 − 6). “That is how much longer. How many copies?”"),
    _gd(point="Same numbers, two questions: more → 12 − 4 = 8; times → 12 ÷ 4 = 3.", say="“More or times?”",
        ell="Underline “more” in one color and “times” in another. Frame: “More means subtract. Times means divide.”",
        tier2="Cubes: 12 and 4. Show the extra 8, then show 3 towers of 4.",
        watch="Giving 8 for both. “Is 12 eight copies of 4?”"),
    _gd(point="Small amount unknown: 72 = 8 × b, b = 72 ÷ 8 = 9.", say="“8 equal cells make QR 72. What is one cell?”",
        ell="Teach “costs” and “times as much”. Frame: “The ball costs QR 9.”",
        tier2="Times table square: find 72 in the 8 column.",
        watch="Answering 576 (72 × 8). “Is a ball more than a bike?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Times unknown: 35 ÷ 5 = 7 times as tall.", say="“Times as tall: divide or subtract?”",
        ell="Teach “tall”. Partners say: “35 ÷ 5 = 7, so the tree is 7 times as tall.”",
        tier2="Skip count 5s on the cells.", watch="Answering 30 (35 − 5). “How many 5s?”"),
    _gd(point="Both questions: 18 more, 4 times as many.", say="“Which question is this: more or times?”",
        ell="Partner A answers more, B answers times, using the frame.",
        tier2="Cover one question with a card; do one at a time.",
        watch="Swapping the answers. “More is the pink part. Times is the copies.”"),
    _gd(point="Times known: multiply. d = 4 × 12 = 48.", say="“Do we know the times?”",
        ell="Teach “weighs” and “pounds”. Frame: “The dog weighs 48 pounds.”",
        tier2="Base 10: 4 groups of 1 ten and 2 ones.",
        watch="Dividing 12 ÷ 4 = 3. “Is the dog lighter than the cat?”", reveals="Chooses × or ÷ by what is unknown."),
    _gd(point="Small amount unknown: 40 = 5 × b, b = 8.", say="“Which is bigger: the game or the book?”",
        ell="Point to “that is 5 times as much as”. Frame: “The book costs QR 8.”",
        tier2="Share 40 cubes into 5 equal towers.",
        watch="Answering QR 200. “Check: does a book cost more than the game?”", stuck="Forced choice: “× or ÷?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Times unknown from bars: 20 ÷ 4 = 5.",
        steps="1. Small bar: 4. 2. Long bar: 20. 3. Divide: 20 ÷ 4 = 5. 4. Say “20 is 5 times as many as 4.”",
        tell="“How many 4s make 20? Count the dashed cells to check.”",
        ell="Frame: “20 is 5 times as many as 4.”", tier2="Count the dashed cells.",
        watch="Writing 16 (20 − 4). “How many copies?”"),
    _gd(point="Times unknown in a story: 27 ÷ 9 = 3.",
        steps="1. Ella 9, Sam 27. 2. “Times as many” → divide. 3. n = 27 ÷ 9 = 3.",
        tell="“The bar has no lines. Think: how many 9s make 27?”",
        ell="Underline “times as many”. Frame: “Sam has 3 times as many.”",
        tier2="Skip count 9s: 9, 18, 27.", watch="Writing 18 (27 − 9). “Times or more?”"),
    _gd(point="How many more: subtract. 15 − 5 = 10.",
        steps="1. Read: “how many more”. 2. Subtract: 15 − 5. 3. 10 more cards.",
        tell="“Look out: this one says more, not times.”",
        ell="Underline “more”. Frame: “Ty has 10 more cards.”",
        tier2="Cubes: line up 15 and 5; count the extra.", watch="Answering 3 (15 ÷ 5). “Does it say times or more?”"),
    _gd(point="★★ Money, times unknown: 56 ÷ 8 = 7.",
        steps="1. Shirt QR 8, jacket QR 56. 2. 56 = n × 8. 3. n = 56 ÷ 8 = 7.",
        tell="“Times as much is the same as times as many.”",
        ell="Teach “jacket”, “shirt”. Frame: “The jacket costs 7 times as much.”",
        tier2="Times table square: 8 column, find 56.", watch="Answering QR 48 (56 − 8). “Times or more?”"),
    _gd(point="★★ Small amount unknown: 90 = 9 × h, h = 10.",
        steps="1. The bike is 9 helmets. 2. 90 = 9 × h. 3. h = 90 ÷ 9 = 10. 4. Check: 9 × 10 = 90.",
        tell="“The helmet costs less. Your answer must be smaller than QR 90.”",
        ell="Teach “helmet”. Point to “that is 9 times as much as”.",
        tier2="Draw 9 cells for the bike; share QR 90.", watch="Answering QR 810 (90 × 9). “Does a helmet cost more than a bike?”"),
    _gd(point="★★ Write the equation with n: 42 = n × 6, n = 7.",
        steps="1. Big first: 42 = n × 6. 2. Divide: 42 ÷ 6 = 7. 3. n = 7.",
        tell="“Put the big number before the =. n is the times.”",
        ell="Frame: “42 is n times as many as 6.”",
        tier2="Give the frame 42 = n × 6.", watch="Writing 6 = n × 42. “Who read more? That number goes first.”"),
    _gd(point="★★★ Tiny gave the more, not the times: 24 more, 4 times as many.", student="“Tiny is wrong. 32 − 8 = 24 more. 32 ÷ 8 = 4 times.”",
        steps="1. Check Tiny: 32 − 8 = 24, that is more. 2. Times: 32 ÷ 8 = 4. 3. Circle No and explain.",
        tell="“Did Tiny subtract or divide? Which one does ‘times’ need?”",
        ell="Frame: “Tiny is wrong because ___.” Partners say it first.",
        tier2="Draw bars: 8, then copies of 8 to 32.", watch="Agreeing. “Is 32 twenty-four copies of 8?”",
        reveals="Separates additive from multiplicative comparison. Skip if overloaded."),
    _gd(point="★★★ Both questions: 42 pounds more, 8 times as heavy.",
        steps="1. More: 48 − 6 = 42. 2. Times: 48 ÷ 6 = 8.",
        tell="“Two questions. Use − for more and ÷ for times.”",
        ell="Teach “heavy”. Frame: “The dog is 8 times as heavy.”",
        tier2="Do the times question only.", watch="Mixing up the two answers. “Which line is more? Which is times?”",
        reveals="Chooses the operation for each question. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Times unknown: 45 ÷ 9 = 5.", reveals="Divides to find how many times as many.",
        ell="Read the question aloud. Point to “times as long”.",
        tier2="Times table square allowed. No other help: this is the check.",
        watch="Answering 36 (45 − 9). Note it for tomorrow: re-teach with bars."),
    _gd(point="Small amount unknown: 28 ÷ 4 = QR 7.", reveals="Finds the smaller amount by dividing. Students who write 112 multiply by habit.",
        ell="Read the question aloud. Point to “that is 4 times as much as”.",
        tier2="Read aloud and allow cubes or a times table square.",
        watch="Writing QR 112 (28 × 4). Note it: ask “Who has more?” tomorrow."),
]): p["guide"] = g


# ---------- Year build yb31 (24 Nov): 4-box spaced warm-up, student line, intro / steps / tools on every note,
# Qatari money, landscape boxes, multi-step with grid paper (work=True), test formats (a) b) c) d), true / false) ----------
from defs._yb31 import upgrade, done, big_boxes, Wm, big, mc, tf_line, TF, BAR, MC, COL

L["youdo"][3].update(prompt="A shirt costs QR 8. A jacket costs QR 56. How many times as much is the jacket? Circle.",
                     work=mc(["48 times", "7 times", "64 times", "8 times"]), a="b) 7 times (56 ÷ 8 = 7)")
L["youdo"][6].update(prompt="Ben has 32 marbles. Ali has 8. Tiny says: “Ben has 24 times as many.” Is it true or false?",
                     work=TF + lines(1), a="False. Ben has 24 more (32 − 8). Ben has 4 times as many (32 ÷ 8 = 4).")
L["youdo"][7].update(work=True)

WARM4 = [
    Wm(big("56 ÷ 7 ="), "8", "56 ÷ 7 = ___", "Divide", "fluency", calc=True),
    Wm(f'Circle all the factors of 18.{mc(["3", "4", "6", "8"], letters=False)}', "3 and 6", "Circle all the factors of 18: 3, 4, 6, 8.", "Factors", "last week"),
    Wm(big("6,003 − 2,457 ="), "3,546", "6,003 − 2,457 = ___", "Subtract", "last month", calc=True),
    Wm(f'What time is 15 minutes before 9:00?{big("{B}")}', "8:45", "What time is 15 minutes before 9:00?", "Time", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we divide 24 by 6.", steps=["How many 6s make 24?", "6, 12, 18, 24: 4."], tools=[MC(6)]),
        dict(intro="In this problem we find a missing factor.", steps=["What times 5 is 30?", "6 × 5 = 30."], tools=[MC(5)]),
        dict(intro="In this problem we read a comparison bar.", steps=["Count the copies of 5 in the long bar: 3.", "15 is 3 times as many as 5."], tools=[BAR(("small", 5), ("big", 15))]),
    ],
    "ido": [
        dict(intro="In this problem we compare two ribbons.", steps=["How many 6s fit in 18?", "18 = n × 6.", "n = 18 ÷ 6 = 3."], tools=[BAR(("Red", 6), ("Blue", 18))]),
        dict(intro="In this problem we ask two questions.", steps=["More: 12 − 4 = 8.", "Times: 12 ÷ 4 = 3."], tools=[BAR(("Leo", 4), ("Ana", 12))]),
        dict(intro="In this problem the ball costs less.", steps=["8 copies of the ball make QR 72.", "72 = 8 × b.", "b = 72 ÷ 8 = QR 9."], tools=[BAR(("Ball", 9), ("Bike", 72))]),
    ],
    "wedo": [
        dict(intro="In this problem we compare a tree and a bush.", steps=["35 = n × 5.", "Count 5s to 35: 7.", "7 times as tall."], tools=[BAR(("Bush", 5), ("Tree", 35))]),
        dict(intro="In this problem we compare laps two ways.", steps=["More: 24 − 6 = 18.", "Times: 24 ÷ 6 = 4."], tools=[BAR(("Max", 6), ("Jo", 24))]),
        dict(intro="In this problem we know the times.", steps=["The dog is 4 times as heavy.", "d = 4 × 12 = 48 pounds."], tools=[BAR(("Cat", 12), ("Dog", 48))]),
        dict(intro="In this problem the book costs less.", steps=["5 copies of the book make QR 40.", "b = 40 ÷ 5 = QR 8."], tools=[BAR(("Book", 8), ("Game", 40))]),
    ],
    "youdo": [
        dict(intro="In this problem we find how many times as many.", tools=[BAR(("A", 4), ("B", 20))]),
        dict(intro="In this problem we compare apples.", tools=[BAR(("Ella", 9), ("Sam", 27))]),
        dict(intro="In this problem we find how many more.", tools=[BAR(("Al", 5), ("Ty", 15))]),
        dict(intro="In this problem we choose how many times as much.", point="★★ Times unknown: 56 ÷ 8 = 7. The jacket costs 7 times as much.",
             steps="1. Big ÷ small: 56 ÷ 8. 2. = 7. 3. Circle b).", tell="“Times as much: divide. 48 is how many more.”",
             ell="Read each choice aloud. Frame: “56 ÷ 8 = ___.”", tier2="Multiplication chart: find 56 in the 8 column.",
             watch="Circling a) 48 (subtracted). Response: “Times or more? Times: divide.”", tools=[BAR(("Shirt", 8), ("Jacket", 56)), MC(8)]),
        dict(intro="In this problem the helmet costs less.", tools=[BAR(("Helmet", 10), ("Bike", 90))]),
        dict(intro="In this problem we use n for the unknown.", tools=[BAR(("Mia", 6), ("Tom", 42))]),
        dict(intro="In this problem we check Tiny's sentence.", point="★★★ 24 is how many more (32 − 8). Times as many is 32 ÷ 8 = 4, so it is false.",
             steps="1. Times: 32 ÷ 8 = 4. 2. More: 32 − 8 = 24. 3. Tiny mixed them up: circle False.",
             tell="“Is 24 the times or the more?”", ell="Frame: “It is false because Ben has ___ times as many.”",
             tier2="Cubes: build 8, then copies of 8 to 32.", watch="Circling True. Response: “Count the copies of 8 in 32.”", tools=[BAR(("Ali", 8), ("Ben", 32))]),
        dict(intro="In this problem we compare a dog and a cat two ways.", tools=[BAR(("Cat", 6), ("Dog", 48))]),
    ],
    "exit": [
        dict(intro="In this problem we compare a rope and a string.", steps=["45 = n × 9.", "n = 45 ÷ 9 = 5."]),
        dict(intro="In this problem Sam has less money.", steps=["28 = 4 × s.", "s = 28 ÷ 4 = QR 7."]),
    ],
}, WARM4, "In this lesson we will find how many times as many. We divide: big ÷ small.",
   "Multiplication chart for boxes 1 and 2; grid paper for box 3; clock for box 4.",
   learn=dict(intro="In this part we learn 3 words: how many times as many, how many more, unknown.",
              point="Times as many counts copies of the small amount, so we divide. More is the extra part, so we subtract."))
big_boxes(L)
done(L)
