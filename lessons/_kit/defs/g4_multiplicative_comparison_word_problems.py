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
        dict(prompt="Asma has 12 stickers. Luay has 4. How many more? How many times as many?",
             svg=M("Luay", 4, "Asma", 12, 3),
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
        dict(prompt="Joud ran 24 laps. Majid ran 6 laps. How many more? How many times as many?",
             svg=M("Majid", 6, "Joud", 24, 4, unit=54),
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
        dict(stars=1, prompt="Esraa has 9 apples. Saad has 27. How many times as many does Saad have?",
             svg=U("Esraa", 9, "Saad", 27, 3, plain=True, unit=70), work=S("27 = n × 9,  n = □"), a="n = 27 ÷ 9 = 3. 3 times as many."),
        dict(stars=1, prompt="Ty has 15 cards. Al has 5. How many more cards does Ty have?",
             svg=M("Al", 5, "Ty", 15, 3, unit=56), work=S("15 − 5 = □") + ANS("□ more cards"), a="15 − 5 = 10 more cards."),
        dict(stars=2, prompt="A shirt costs QR 8. A jacket costs QR 56. How many times as much is the jacket?",
             work=S("56 = n × 8", "n = □ ÷ □ = □"), a="n = 56 ÷ 8 = 7. 7 times as much."),
        dict(stars=2, prompt="A bike costs QR 90. That is 9 times as much as a helmet. How much is the helmet?",
             work=S("90 = 9 × h", "h = □ ÷ □ = □") + ANS("The helmet costs QR □"), a="h = 90 ÷ 9 = 10. The helmet costs QR 10."),
        dict(stars=2, prompt="Maha read 6 books. Tariq read 42. How many times as many did Tariq read? Use n.",
             work=S("□ = n × □", "n = □"), a="42 = n × 6. n = 42 ÷ 6 = 7. 7 times as many."),
        dict(stars=3, prompt="Bilal has 32 marbles. Ali has 8. Khawla says: “Bilal has 24 times as many.” Is Khawla right?",
             work=yes_no() + lines(2), a="No. Bilal has 24 more (32 − 8). Bilal has 4 times as many (32 ÷ 8 = 4)."),
        dict(stars=3, prompt="A dog weighs 48 pounds. A cat weighs 6 pounds. How many more? How many times as heavy?",
             work=S("More: □ − □ = □", "Times: □ ÷ □ = □"), a="48 − 6 = 42 pounds more. 48 ÷ 6 = 8 times as heavy."),
    ],
    exit=[
        dict(wide=True, prompt="A rope is 45 feet long. A string is 9 feet long. How many times as long is the rope?",
             work=S("45 = n × 9,  n = □") + ANS("□ times as long"), a="n = 45 ÷ 9 = 5. 5 times as long."),
        dict(wide=True, prompt="Lily has QR 28. That is 4 times as much as Saad has. How much does Saad have?",
             work=S("28 = 4 × s,  s = □") + ANS("Saad has QR □"), a="s = 28 ÷ 4 = 7. Saad has QR 7."),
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Rope 45 ft, string 9 ft: 45 ÷ 9 = 5 times. Shows: divides to find the unknown multiplier.</li><li>Lily QR 28 is 4 times as much as Saad: 28 ÷ 4 = QR 7. Shows: finds the small amount.</li></ul>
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
        steps="1. Esraa 9, Saad 27. 2. “Times as many” → divide. 3. n = 27 ÷ 9 = 3.",
        tell="“The bar has no lines. Think: how many 9s make 27?”",
        ell="Underline “times as many”. Frame: “Saad has 3 times as many.”",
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
    _gd(point="★★★ Khawla gave the more, not the times: 24 more, 4 times as many.", student="“Khawla is wrong. 32 − 8 = 24 more. 32 ÷ 8 = 4 times.”",
        steps="1. Check Khawla: 32 − 8 = 24, that is more. 2. Times: 32 ÷ 8 = 4. 3. Circle No and explain.",
        tell="“Did Khawla subtract or divide? Which one does ‘times’ need?”",
        ell="Frame: “Khawla is wrong because ___.” Partners say it first.",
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
L["youdo"][6].update(prompt="Bilal has 32 marbles. Ali has 8. Khawla says: “Bilal has 24 times as many.” Is it true or false?",
                     work=TF + lines(1), a="False. Bilal has 24 more (32 − 8). Bilal has 4 times as many (32 ÷ 8 = 4).")
L["youdo"][7].update(work=True)

WARM4 = [
    Wm(big("56 ÷ 7 ="), "8", "56 ÷ 7 = ___", "Divide", "fluency", calc=True),
    Wm(f'Round 362 to the nearest 10.{big("{B}")}', "360", "Round 362 to the nearest 10.", "Rounding", "last week"),
    Wm(big("603 − 257 ="), "346", "603 − 257 = ___", "Subtract", "last month", calc=True),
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
        dict(intro="In this problem we ask two questions.", steps=["More: 12 − 4 = 8.", "Times: 12 ÷ 4 = 3."], tools=[BAR(("Luay", 4), ("Asma", 12))]),
        dict(intro="In this problem the ball costs less.", steps=["8 copies of the ball make QR 72.", "72 = 8 × b.", "b = 72 ÷ 8 = QR 9."], tools=[BAR(("Ball", 9), ("Bike", 72))]),
    ],
    "wedo": [
        dict(intro="In this problem we compare a tree and a bush.", steps=["35 = n × 5.", "Count 5s to 35: 7.", "7 times as tall."], tools=[BAR(("Bush", 5), ("Tree", 35))]),
        dict(intro="In this problem we compare laps two ways.", steps=["More: 24 − 6 = 18.", "Times: 24 ÷ 6 = 4."], tools=[BAR(("Majid", 6), ("Joud", 24))]),
        dict(intro="In this problem we know the times.", steps=["The dog is 4 times as heavy.", "d = 4 × 12 = 48 pounds."], tools=[BAR(("Cat", 12), ("Dog", 48))]),
        dict(intro="In this problem the book costs less.", steps=["5 copies of the book make QR 40.", "b = 40 ÷ 5 = QR 8."], tools=[BAR(("Book", 8), ("Game", 40))]),
    ],
    "youdo": [
        dict(intro="In this problem we find how many times as many.", tools=[BAR(("A", 4), ("B", 20))]),
        dict(intro="In this problem we compare apples.", tools=[BAR(("Esraa", 9), ("Saad", 27))]),
        dict(intro="In this problem we find how many more.", tools=[BAR(("Al", 5), ("Ty", 15))]),
        dict(intro="In this problem we choose how many times as much.", point="★★ Times unknown: 56 ÷ 8 = 7. The jacket costs 7 times as much.",
             steps="1. Big ÷ small: 56 ÷ 8. 2. = 7. 3. Circle b).", tell="“Times as much: divide. 48 is how many more.”",
             ell="Read each choice aloud. Frame: “56 ÷ 8 = ___.”", tier2="Multiplication chart: find 56 in the 8 column.",
             watch="Circling a) 48 (subtracted). Response: “Times or more? Times: divide.”", tools=[BAR(("Shirt", 8), ("Jacket", 56)), MC(8)]),
        dict(intro="In this problem the helmet costs less.", tools=[BAR(("Helmet", 10), ("Bike", 90))]),
        dict(intro="In this problem we use n for the unknown.", tools=[BAR(("Maha", 6), ("Tariq", 42))]),
        dict(intro="In this problem we check Khawla's sentence.", point="★★★ 24 is how many more (32 − 8). Times as many is 32 ÷ 8 = 4, so it is false.",
             steps="1. Times: 32 ÷ 8 = 4. 2. More: 32 − 8 = 24. 3. Khawla mixed them up: circle False.",
             tell="“Is 24 the times or the more?”", ell="Frame: “It is false because Bilal has ___ times as many.”",
             tier2="Cubes: build 8, then copies of 8 to 32.", watch="Circling True. Response: “Count the copies of 8 in 32.”", tools=[BAR(("Ali", 8), ("Bilal", 32))]),
        dict(intro="In this problem we compare a dog and a cat two ways.", tools=[BAR(("Cat", 6), ("Dog", 48))]),
    ],
    "exit": [
        dict(intro="In this problem we compare a rope and a string.", steps=["45 = n × 9.", "n = 45 ÷ 9 = 5."]),
        dict(intro="In this problem Saad has less money.", steps=["28 = 4 × s.", "s = 28 ÷ 4 = QR 7."]),
    ],
}, WARM4, "In this lesson we will find how many times as many. We divide: big ÷ small.",
   "Multiplication chart for box 1; a 360 to 370 number line for box 2; grid paper for box 3; clock for box 4.",
   learn=dict(intro="In this part we learn 3 words: how many times as many, how many more, unknown.",
              point="Times as many counts copies of the small amount, so we divide. More is the extra part, so we subtract."))
big_boxes(L)
done(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


GRP = lambda t, e, unit="": {"k": "barmodel", "mode": "group", "total": t, "each": e, "groups": "?", "unit": unit, "answer": t // e}
SHR = lambda t, g, unit="": {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "unit": unit, "answer": t // g}


def _tm(small, big_, sn="the small amount", bn="the big amount", more=False):
    """support card: how many times as many (big ÷ small), with how many more beside it when asked."""
    n = big_ // small
    c = [f"Build a tower of {small} cubes for {sn}.", f"Make towers of {small} until you have {big_} cubes for {bn}.", f"Count the towers: {n}. {big_} ÷ {small} = {n}."]
    if more: c.append(f"Line up 1 tower of {small} next to the {big_} cubes. The extra cubes: {big_} − {small} = {big_ - small} more.")
    v = [f"Draw the small bar: {small}. Draw the long bar: {big_}.", f"Mark copies of {small} along the long bar: {', '.join(str(small * i) for i in range(1, n + 1))}. {n} copies."]
    say = f"“How many {small}s fit in {big_}? {n}. So it is {n} times as many.”" + (f" “More is the extra part: {big_ - small}.”" if more else "")
    return _sup(c, v, say, [GRP(big_, small), BAR((sn.split(' (')[0], small), (bn.split(' (')[0], big_))])


def _small(times, big_, sn, bn, unit="QR"):
    """support card: the small amount unknown (big ÷ times), shared into equal cells."""
    s = big_ // times
    return _sup([f"Take {big_} counters (or {unit} {big_} in play money) for {bn}.", f"Share them into {times} equal groups: {s} in each.", f"1 group is {sn}: {s}."],
                [f"Draw a long bar of {times} equal cells: {big_} in all. Draw 1 cell for {sn}.", f"{big_} ÷ {times} = {s} in each cell."],
                f"“{times} copies of {sn} make {big_}. Share {big_} into {times}.”", [SHR(big_, times, unit), BAR((sn, s), (bn, big_))])


_add_support(L, {
    "prereq": [
        _sup(["Take 24 counters.", "Make groups of 6: 4 groups."], ["Number line 0 to 24: jumps of 6. Count the jumps: 4."], "“How many 6s make 24?”",
             [GRP(24, 6), {"k": "numberline", "from": 0, "to": 24, "step": 6, "labels": "all", "jumps": [[0, 6, "6"], [6, 12, "6"], [12, 18, "6"], [18, 24, "6"]]}]),
        _sup(["Take 30 counters.", "Make rows of 5: 6 rows."], ["Draw an array with rows of 5 until 30: 6 rows."], "“What times 5 is 30?”",
             [{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [6, 5]}]),
        _tm(5, 15),
    ],
    "ido": [_tm(6, 18, "Red", "Blue"), _tm(4, 12, "Luay", "Asma", more=True), _small(8, 72, "the ball", "the bike")],
    "wedo": [_tm(5, 35, "the bush", "the tree"), _tm(6, 24, "Majid", "Joud", more=True),
             _sup(["Build a tower of 12 cubes for the cat.", "Make 4 towers of 12 for the dog.", "Count: 12, 24, 36, 48 pounds."],
                  ["Draw 1 cell of 12 and 4 cells of 12. Add: 48."], "“We know the times, so we multiply.”", [BAR(("Cat", 12), ("Dog", 48)), {"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "answer": 48}]),
             _small(5, 40, "the book", "the game")],
    "youdo": [_tm(4, 20, "A", "B"), _tm(9, 27, "Esraa", "Saad"), 
              _sup(["Build a tower of 5 cubes (Al) and a tower of 15 (Ty).", "Stand them side by side.", "Count the extra cubes on Ty's tower: 10."],
                   ["Draw both bars. Shade the extra part of the long bar: 15 − 5 = 10."], "“More is the extra part: subtract.”",
                   [BAR(("Al", 5), ("Ty", 15)), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Ty", "value": 15}, {"label": "Al", "value": 5}], "diff": "?", "answer": 10}]),
              _tm(8, 56, "the shirt", "the jacket"), _small(9, 90, "the helmet", "the bike"), _tm(6, 42, "Maha", "Tariq"),
              _tm(8, 32, "Ali", "Bilal", more=True), _tm(6, 48, "the cat", "the dog", more=True)],
    "exit": [_tm(9, 45, "the string", "the rope"), _small(4, 28, "Saad", "Lily")],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we divide 56 by 7.", steps=["Think: 7 × what = 56?", "7 × 8 = 56.", "Write 8."],
         point="Division is the inverse of multiplication: 7 groups of 8 make 56.", ell="Frame: “56 ÷ 7 = 8.”", tier2="Read down the 7 column of a multiplication chart to 56.",
         watch="Writing 7 or 9. Response: “Check: 7 × 8 = 56.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
         support=_sup(["Take 56 counters.", "Share them into 7 rows.", "Count one row: 8."], ["Draw an array of 7 rows. Count in 7s to 56: 8 columns."],
                      "“56 shared into 7 equal groups is 8 in each.”", [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, SHR(56, 7)])),
    _gd0(intro="In this box we round 362 to the nearest 10.", steps=["362 is between 360 and 370.", "The ones digit is 2: before the middle, 365.", "Write 360."],
         point="362 is closer to 360 than to 370, so it rounds to 360.", ell="Frame: “362 is closer to 360.”", tier2="Count the steps on a 360 to 370 number line.",
         watch="Writing 370 or 400. Response: “Which ten is closer?”", tools=[{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [362]}],
         support=_sup(["Build 362 with base 10.", "2 ones back make 360. 8 ones more make 370.", "2 is less: 360."], ["Number line 360 to 370. Mark 362 and the middle, 365."],
                      "“Closer to 360, so 362 rounds to 360.”", [{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [362, 365]}])),
    _gd0(intro="In this box we subtract 603 − 257.", steps=["Ones: 3 − 7 cannot. No tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "13 − 7 = 6. Tens: 9 − 5 = 4.", "Hundreds: 5 − 2 = 3. Write 346."],
         point="When a place has 0, we exchange from the next place first.", ell="Frame: “603 − 257 = 346.”", tier2="Count up from 257: 43 to 300, then 303 to 603.",
         watch="Writing 454 (bottom from top). Response: “Exchange first.”", tools=[COL("-", 603, 257)],
         support=_sup(["Build 603 with base 10.", "Swap 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take 257 away. Read 346."],
                      ["Number line: from 257 jump 43 to 300, then 303 to 603. 43 + 303 = 346."], "“We exchange when there are not enough.”",
                      [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "603"}, {"k": "numberline", "from": 250, "to": 610, "open": True, "jumps": [[257, 300, "43"], [300, 603, "303"]]}])),
    _gd0(intro="In this box we find the time 15 minutes before 9:00.", steps=["Start at 9:00.", "Go back 15 minutes: a quarter of the way around.", "Write 8:45."],
         point="Before means earlier: count back 15 minutes from 9:00.", ell="Frame: “15 minutes before 9:00 is 8:45.”", tier2="Move the minute hand back on a clock in 5s: 3 jumps.",
         watch="Writing 9:15 (after). Response: “Before means earlier.”", tools=[{"k": "clock", "time": "8:45", "to": "9:00"}],
         support=_sup(["Set a clock to 9:00.", "Move the minute hand back 3 jumps of 5 minutes.", "Read 8:45."], ["Time line: 8:45 to 9:00 is 15 minutes."],
                      "“Before means we go back.”", [{"k": "clock", "time": "8:45", "to": "9:00"}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [362]}, {"k": "pvchart", "digits": 362}],
        [{"k": "column", "op": "-", "a": "603", "b": "257", "mode": "steps"}, {"k": "base10", "a": 603, "b": 257, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "603"}],
        [{"k": "clock", "time": "8:45", "to": "9:00"}, {"k": "timeline", "start": "8:45", "end": "9:00", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 6}, {"k": "barbuilder", "story": "24 ÷ 6 =", "target": {"mode": "group", "total": 24, "each": 6, "groups": "?", "unit": "", "answer": 4}}, {"k": "column", "op": "÷", "a": "24", "b": "6", "layout": "short"}],
        [{"k": "multchart", "col": 5}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "small", "value": 5}, {"label": "big", "value": 15}]}, {"k": "barbuilder", "story": "15 is times as many as 5.", "target": {"mode": "compare", "bars": [{"label": "small", "value": 5}, {"label": "big", "value": 15}]}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Red", "value": 6}, {"label": "Blue", "value": 18}]}, {"k": "barbuilder", "story": "Red ribbon: 6 inches. Blue ribbon: 18 inches. How many times as long is the blue ribbon?", "target": {"mode": "compare", "bars": [{"label": "Red", "value": 6}, {"label": "Blue", "value": 18}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Luay", "value": 4}, {"label": "Asma", "value": 12}]}, {"k": "barbuilder", "story": "Asma has 12 stickers. Luay has 4. How many more? How many times as many?", "target": {"mode": "compare", "bars": [{"label": "Luay", "value": 4}, {"label": "Asma", "value": 12}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ball", "value": 9}, {"label": "Bike", "value": 72}]}, {"k": "barbuilder", "story": "A bike costs QR 72. It costs 8 times as much as a ball. How much does the ball cost?", "target": {"mode": "compare", "bars": [{"label": "Ball", "value": 9}, {"label": "Bike", "value": 72}]}}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bush", "value": 5}, {"label": "Tree", "value": 35}]}, {"k": "barbuilder", "story": "A tree is 35 feet tall. A bush is 5 feet tall. How many times as tall is the tree?", "target": {"mode": "compare", "bars": [{"label": "Bush", "value": 5}, {"label": "Tree", "value": 35}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Majid", "value": 6}, {"label": "Joud", "value": 24}]}, {"k": "barbuilder", "story": "Joud ran 24 laps. Majid ran 6 laps. How many more? How many times as many?", "target": {"mode": "compare", "bars": [{"label": "Majid", "value": 6}, {"label": "Joud", "value": 24}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Cat", "value": 12}, {"label": "Dog", "value": 48}]}, {"k": "barbuilder", "story": "A cat weighs 12 pounds. A dog weighs 4 times as much. What does the dog weigh?", "target": {"mode": "compare", "bars": [{"label": "Cat", "value": 12}, {"label": "Dog", "value": 48}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Book", "value": 8}, {"label": "Game", "value": 40}]}, {"k": "barbuilder", "story": "A game costs QR 40. That is 5 times as much as a book. How much is the book?", "target": {"mode": "compare", "bars": [{"label": "Book", "value": 8}, {"label": "Game", "value": 40}]}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 4}, {"label": "B", "value": 20}]}, {"k": "barbuilder", "story": "How many times as many?", "target": {"mode": "compare", "bars": [{"label": "A", "value": 4}, {"label": "B", "value": 20}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Esraa", "value": 9}, {"label": "Saad", "value": 27}]}, {"k": "barbuilder", "story": "Esraa has 9 apples. Saad has 27. How many times as many does Saad have?", "target": {"mode": "compare", "bars": [{"label": "Esraa", "value": 9}, {"label": "Saad", "value": 27}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Al", "value": 5}, {"label": "Ty", "value": 15}]}, {"k": "barbuilder", "story": "Ty has 15 cards. Al has 5. How many more cards does Ty have?", "target": {"mode": "compare", "bars": [{"label": "Al", "value": 5}, {"label": "Ty", "value": 15}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Shirt", "value": 8}, {"label": "Jacket", "value": 56}]}, {"k": "barbuilder", "story": "A shirt costs QR 8. A jacket costs QR 56. How many times as much is the jacket? Circle.", "target": {"mode": "compare", "bars": [{"label": "Shirt", "value": 8}, {"label": "Jacket", "value": 56}]}}, {"k": "multchart", "col": 8}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Helmet", "value": 10}, {"label": "Bike", "value": 90}]}, {"k": "barbuilder", "story": "A bike costs QR 90. That is 9 times as much as a helmet. How much is the helmet?", "target": {"mode": "compare", "bars": [{"label": "Helmet", "value": 10}, {"label": "Bike", "value": 90}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Maha", "value": 6}, {"label": "Tariq", "value": 42}]}, {"k": "barbuilder", "story": "Maha read 6 books. Tariq read 42. How many times as many did Tariq read? Use n.", "target": {"mode": "compare", "bars": [{"label": "Maha", "value": 6}, {"label": "Tariq", "value": 42}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 8}, {"label": "Bilal", "value": 32}]}, {"k": "barbuilder", "story": "Bilal has 32 marbles. Ali has 8. Khawla says: “Bilal has 24 times as many.” Is it true or false?", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 8}, {"label": "Bilal", "value": 32}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Cat", "value": 6}, {"label": "Dog", "value": 48}]}, {"k": "barbuilder", "story": "A dog weighs 48 pounds. A cat weighs 6 pounds. How many more? How many times as heavy?", "target": {"mode": "compare", "bars": [{"label": "Cat", "value": 6}, {"label": "Dog", "value": 48}]}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "group", "total": 45, "each": 9, "groups": "?", "unit": "", "answer": 5}, {"k": "barbuilder", "story": "A rope is 45 feet long. A string is 9 feet long. How many times as long is the rope?", "target": {"mode": "group", "total": 45, "each": 9, "groups": "?", "unit": "", "answer": 5}}],
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "unit": "QR", "answer": 7}, {"k": "barbuilder", "story": "Lily has QR 28. That is 4 times as much as Saad has. How much does Saad have?", "target": {"mode": "share", "total": 28, "groups": 4, "each": "?", "unit": "QR", "answer": 7}}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 56, "groups": 7, "mode": "share", "answer": 8}, {"k": "barmodel", "mode": "share", "total": 56, "groups": 7, "each": "?", "unit": "", "answer": 8}], {"k": "pvchart", "digits": "56"}),
        ({"k": "pvchart", "digits": 362}, {"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [362, 365]}),
        ([{"k": "base10", "a": 603, "b": 257, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "603"}], {"k": "numberline", "from": 250, "to": 610, "open": True, "jumps": [[257, 300, "43"], [300, 603, "303"]]}),
        ({"k": "clock", "time": "8:45", "to": "9:00"}, [{"k": "timeline", "start": "8:45", "end": "9:00", "ticks": 5}, {"k": "clock", "time": "8:45", "to": "9:00"}]),
    ],
    "prereq": [
        ([{"k": "sharemat", "total": 24, "groups": 6, "mode": "share", "answer": 4}, {"k": "barmodel", "mode": "group", "total": 24, "each": 6, "groups": "?", "unit": "", "answer": 4}], {"k": "numberline", "from": 0, "to": 24, "step": 6, "labels": "all", "jumps": [[0, 6, "6"], [6, 12, "6"], [12, 18, "6"], [18, 24, "6"]]}),
        ({"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ({"k": "barmodel", "mode": "group", "total": 15, "each": 5, "groups": "?", "unit": "", "answer": 3}, {"k": "barmodel", "mode": "group", "total": 15, "each": 5, "groups": "?", "unit": "", "answer": 3}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "group", "total": 18, "each": 6, "groups": "?", "unit": "", "answer": 3}, {"k": "barmodel", "mode": "group", "total": 18, "each": 6, "groups": "?", "unit": "", "answer": 3}),
        ({"k": "barmodel", "mode": "group", "total": 12, "each": 4, "groups": "?", "unit": "", "answer": 3}, {"k": "barmodel", "mode": "group", "total": 12, "each": 4, "groups": "?", "unit": "", "answer": 3}),
        ({"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "unit": "QR", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "unit": "QR", "answer": 9}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "group", "total": 35, "each": 5, "groups": "?", "unit": "", "answer": 7}, {"k": "barmodel", "mode": "group", "total": 35, "each": 5, "groups": "?", "unit": "", "answer": 7}),
        ({"k": "barmodel", "mode": "group", "total": 24, "each": 6, "groups": "?", "unit": "", "answer": 4}, {"k": "barmodel", "mode": "group", "total": 24, "each": 6, "groups": "?", "unit": "", "answer": 4}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Cat", "value": 12}, {"label": "Dog", "value": 48}]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "answer": 48}),
        ({"k": "barmodel", "mode": "share", "total": 40, "groups": 5, "each": "?", "unit": "QR", "answer": 8}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 5, "each": "?", "unit": "QR", "answer": 8}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "group", "total": 20, "each": 4, "groups": "?", "unit": "", "answer": 5}, {"k": "barmodel", "mode": "group", "total": 20, "each": 4, "groups": "?", "unit": "", "answer": 5}),
        ({"k": "barmodel", "mode": "group", "total": 27, "each": 9, "groups": "?", "unit": "", "answer": 3}, {"k": "barmodel", "mode": "group", "total": 27, "each": 9, "groups": "?", "unit": "", "answer": 3}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Al", "value": 5}, {"label": "Ty", "value": 15}]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Al", "value": 5}, {"label": "Ty", "value": 15}]}),
        ({"k": "barmodel", "mode": "group", "total": 56, "each": 8, "groups": "?", "unit": "", "answer": 7}, {"k": "barmodel", "mode": "group", "total": 56, "each": 8, "groups": "?", "unit": "", "answer": 7}),
        ({"k": "barmodel", "mode": "share", "total": 90, "groups": 9, "each": "?", "unit": "QR", "answer": 10}, {"k": "barmodel", "mode": "share", "total": 90, "groups": 9, "each": "?", "unit": "QR", "answer": 10}),
        ({"k": "barmodel", "mode": "group", "total": 42, "each": 6, "groups": "?", "unit": "", "answer": 7}, {"k": "barmodel", "mode": "group", "total": 42, "each": 6, "groups": "?", "unit": "", "answer": 7}),
        ({"k": "barmodel", "mode": "group", "total": 32, "each": 8, "groups": "?", "unit": "", "answer": 4}, {"k": "barmodel", "mode": "group", "total": 32, "each": 8, "groups": "?", "unit": "", "answer": 4}),
        ({"k": "barmodel", "mode": "group", "total": 48, "each": 6, "groups": "?", "unit": "", "answer": 8}, {"k": "barmodel", "mode": "group", "total": 48, "each": 6, "groups": "?", "unit": "", "answer": 8}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "group", "total": 45, "each": 9, "groups": "?", "unit": "", "answer": 5}, {"k": "barmodel", "mode": "group", "total": 45, "each": 9, "groups": "?", "unit": "", "answer": 5}),
        ({"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "unit": "QR", "answer": 7}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "unit": "QR", "answer": 7}),
    ],
})
# ---- end best tools ----
