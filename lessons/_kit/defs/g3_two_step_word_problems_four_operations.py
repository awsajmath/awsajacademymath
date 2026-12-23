"""G3 · Two-step word problems with the four operations. Custom CCSS lesson #25 · 3.OA.D.8.
No White Rose step exists. Sources: the CCSS standard 3.OA.D.8 (solve two-step word problems using the four operations;
represent them with equations with a letter for the unknown; assess whether answers are reasonable); its Essential
Element EE.3.OA.7 (solve one-step real-world problems within 20, using addition or subtraction) for the SPED access
notes: step 1 is taught as its own one-step problem first; our own problems in school contexts in Qatar.
Pictures: bar models drawn with svg (segments, a bracket for the whole, a bracket under the part found in step 1)."""
from lessons import SBOX, BOX, choices, _gd, coins_svg
from defs._cc_b3 import bar, iotable, col, lab, C1, C2, C3, C5
from defs._w07_g3 import rparts

STEP = lambda a, b: f'<p class="frame">{a}</p><p class="frame">{b}</p>'
G = "#e6e9ee"

L = dict(
    id="G3_Two_step_word_problems_with_the_four_operations", warm_h=30, check_h=48,
    tools=["barmodel", "multchart", "numberline", "counters"],
    grade="Grade 3",
    title="Two-step word problems with the four operations",
    ican="I can solve a two-step word problem and check that my answer makes sense.",
    ccss="3.OA.D.8",
    wrm="Custom CCSS lesson · #25",
    student_intro="In this lesson we will solve word problems in two steps, with a bar model, and check the answer makes sense.",
    warm4=[
        dict(q=f'Find the rule. Write the missing output.{iotable([1, 2, 3], [4, 5, None], cw=70, ch=62, hw=80, fs=26)}', a="add 3: 6",
             slide="In 1, 2, 3. Out 4, 5, ___. Find the rule.", strand="Patterns", when="last week"),
        dict(q=f'<p class="big">6 × 7 = {SBOX}</p>', a="42", slide="6 × 7 = ___", strand="Multiplication", when="last month", calc=True),
        dict(q=f'Write the fraction that is shaded.{rparts([0.5], w=200, h=64, shade={0})}<p class="big"><span class="sfrac fbox"><span class="fn">{SBOX}</span><span class="fd">{SBOX}</span></span></p>', a="1/2",
             slide="Write the fraction that is shaded.", strand="Fractions", when="earlier grade"),
        dict(q=f'<p class="big">58 + 36 = {SBOX}</p>', a="94", slide="58 + 36 = ___", strand="Add and subtract", when="fluency", calc=True),
    ],
    warm_domains=["Patterns", "Multiplication", "Fractions", "Add and subtract"],
    prereq=[
        dict(q=f'<p class="big">6 × 4 = {SBOX}</p>', a="24", slide="6 × 4 = ___"),
        dict(q=f'<p class="big">35 − 12 = {SBOX}</p>', a="23", slide="35 − 12 = ___"),
        dict(q=f'Find the missing part.{bar([(12, "12"), (8, "?")], whole="20", w=170, h=56)}<p class="big">{SBOX}</p>', a="8",
             slide="Bar model: whole 20, one part 12. Find the missing part."),
    ],
    intro=dict(
        vocab=[("two-step problem", "we do 2 calculations to find the answer"), ("bar model", "bars that show the parts and the whole"),
               ("unknown", "the number we find, shown by a letter: n")],
        svg=col(bar([(5, "5"), (5, "5"), (5, "5")], whole="15", w=320, h=62), bar([(11, "n"), (4, "4", G)], whole="15", w=320, h=62), gap=10),
        rule="Step 1: find the number you need first. Step 2: use it to answer the question. Check: does the answer make sense?",
        stem="First I ___. Then I ___. The answer is ___.",
    ),
    ido=[
        dict(prompt="Sara has 3 bags of 5 dates. She eats 4. Find how many dates are left.",
             svg=bar([(11, "n"), (4, "4", G)], whole="3 × 5", w=230, h=60),
             work=STEP(f'3 × 5 = {BOX}', f'{BOX} − 4 = {BOX}'), a="3 × 5 = 15. 15 − 4 = 11. 11 dates are left.",
             notes="SAY: 'What do we need first?' (all the dates.) Step 1: 3 bags of 5: 3 × 5 = 15. Step 2: she eats 4: 15 − 4 = 11. CHECK: '11 is less than 15. That makes sense.'"),
        dict(prompt="Ali shares 24 pencils equally into 4 cups. Then Ali puts 3 more in one cup. Find the pencils in that cup.",
             svg=col(bar([(6, "?")] * 4, whole="24", w=230, h=60), bar([(6, "6"), (3, "3", C3)], whole="n", w=96, h=60), gap=10),
             work=STEP(f'24 ÷ 4 = {BOX}', f'{BOX} + 3 = {BOX}'), a="24 ÷ 4 = 6. 6 + 3 = 9. 9 pencils.",
             notes="Step 1: share 24 into 4 cups: 24 ÷ 4 = 6. Step 2: 3 more: 6 + 3 = 9. SAY: 'First I divided. Then I added. The answer is 9.'"),
        dict(prompt="Omar has QR 50. He buys 2 books at QR 15 each. Find the money left.",
             svg=bar([(15, "15"), (15, "15"), (20, "n", G)], whole="QR 50", w=340, h=62, below=[(0, 1, "QR 30")]),
             work=STEP(f'2 × 15 = {BOX}', f'n = 50 − {BOX} = QR {BOX}'), a="2 × 15 = 30. n = 50 − 30 = QR 20.",
             notes="SAY: 'n is the money left.' Step 1: 2 books: 2 × 15 = 30. Step 2: 50 − 30 = n, so n = 20. CHECK: 'QR 20 and QR 30 make QR 50.'"),
    ],
    wedo=[
        dict(prompt="There are 4 rows of 6 chairs. 5 chairs are empty. Find how many chairs have a student.",
             svg=bar([(19, "n"), (5, "5", G)], whole="4 × 6", w=230, h=60), work=STEP(f'4 × 6 = {BOX}', f'{BOX} − 5 = {BOX}'),
             a="4 × 6 = 24. 24 − 5 = 19 chairs.",
             notes="Partners: Step 1 (all the chairs) 4 × 6 = 24. Step 2 (take the empty ones) 24 − 5 = 19. Check: 19 + 5 = 24."),
        dict(prompt="18 students go on a trip. 3 more come. 3 sit in each car. Find how many cars.",
             svg=bar([(3, "3"), (3, "3"), (15, "…", "#fff")], whole="18 + 3", w=230, h=60), work=STEP(f'18 + 3 = {BOX}', f'{BOX} ÷ 3 = {BOX}'),
             a="18 + 3 = 21. 21 ÷ 3 = 7 cars.",
             notes="ASK: 'How many students in all?' (21.) 'How many groups of 3 in 21?' (7.) SAY: 'First I added. Then I divided.'"),
        dict(prompt="Mona reads 12 pages on Sunday and 15 pages on Monday. The book has 40 pages. Find how many pages are left.",
             svg=bar([(12, "12"), (15, "15"), (13, "n", G)], whole="40", w=340, h=62, below=[(0, 1, "?")]),
             work=STEP(f'12 + 15 = {BOX}', f'40 − {BOX} = {BOX}'), a="12 + 15 = 27. 40 − 27 = 13 pages.",
             notes="Step 1: pages read: 12 + 15 = 27. Step 2: 40 − 27 = 13. CHECK: 12 + 15 + 13 = 40."),
        dict(prompt="4 boxes have 8 crayons each. 7 crayons break. Ali says, “39 crayons are left.” Circle: does it make sense?",
             svg=bar([(8, "8")] * 4, whole="?", w=230, h=60),
             work=choices(["makes sense", "does not make sense"]) + f'<p class="frame">4 × 8 = {BOX}. 39 is more than that.</p>',
             a="Does not make sense: 4 × 8 = 32 crayons in all, so fewer than 32 are left (25).",
             notes="ASK: 'How many crayons at the start?' (32.) 'Can 39 be left after 7 break?' (No.) SAY: 'Left must be less than the start.' The answer is 32 − 7 = 25."),
    ],
    youdo=[
        dict(stars=1, prompt="5 bags of 4 oranges. 6 are eaten. Find how many are left.",
             svg=bar([(14, "n"), (6, "6", G)], whole="5 × 4", w=230, h=60), work=STEP(f'5 × 4 = {BOX}', f'{BOX} − 6 = {BOX}'), a="5 × 4 = 20. 20 − 6 = 14 oranges."),
        dict(stars=1, prompt="A box has 10 pens. Ahmed buys 3 boxes. He gives away 8 pens. Find how many pens he has now.",
             svg=bar([(22, "n"), (8, "8", G)], whole="3 × 10", w=230, h=60), work=STEP(f'3 × 10 = {BOX}', f'{BOX} − 8 = {BOX}'), a="3 × 10 = 30. 30 − 8 = 22 pens."),
        dict(stars=1, prompt="16 boys and 12 girls make teams of 4. Find how many teams there are.",
             svg=bar([(4, "4"), (4, "4"), (20, "…", "#fff")], whole="16 + 12", w=230, h=60), work=STEP(f'16 + 12 = {BOX}', f'{BOX} ÷ 4 = {BOX}'), a="16 + 12 = 28. 28 ÷ 4 = 7 teams."),
        dict(stars=2, prompt="Noor has QR 40. She buys 3 toys at QR 8 each. Find the money left.",
             svg=bar([(8, "8"), (8, "8"), (8, "8"), (16, "n", G)], whole="QR 40", w=230, h=60),
             work=STEP(f'3 × 8 = {BOX}', f'40 − {BOX} = {BOX}'), a="3 × 8 = 24. 40 − 24 = 16. n = QR 16."),
        dict(stars=2, prompt="A bus has 45 seats. 18 adults and 19 children get on. Find how many seats are empty.",
             svg=bar([(18, "18"), (19, "19"), (8, "n", G)], whole="45", w=230, h=60), work=STEP(f'18 + 19 = {BOX}', f'45 − {BOX} = {BOX}'),
             a="18 + 19 = 37. 45 − 37 = 8 seats."),
        dict(stars=2, prompt="Mona puts 27 books equally on 3 shelves. Then Mona adds 2 books to each shelf. Find the books on each shelf.",
             svg=col(bar([(9, "?")] * 3, whole="27", w=230, h=60), bar([(9, "9"), (2, "2", C3)], whole="n", w=100, h=60), gap=8),
             work=STEP(f'27 ÷ 3 = {BOX}', f'{BOX} + 2 = {BOX}'), a="27 ÷ 3 = 9. 9 + 2 = 11 books."),
        dict(stars=3, prompt="Fatima has 3 packs of 6 stickers. She gets 5 more. 1. Circle the bar model that matches. 2. Solve.",
             svg=col(lab(bar([(6, "6"), (6, "6"), (6, "6"), (5, "5", C3)], whole="n", w=230, h=56), "A"), lab(bar([(6, "6"), (5, "5", C3)], whole="n", w=110, h=56), "B"), gap=4),
             work=choices(["A", "B"]) + f'<p class="frame">n = {BOX}</p>', a="A. 3 × 6 = 18. 18 + 5 = 23 stickers."),
        dict(stars=3, prompt="8 bags have 5 balls each. 9 balls are lost. Yusuf says, “31 balls are left.” 1. Circle: does it make sense? 2. Show why.",
             svg=bar([(31, "n"), (9, "9", G)], whole="8 × 5", w=230, h=60),
             work=choices(["makes sense", "does not make sense"]) + STEP(f'8 × 5 = {BOX}', f'{BOX} − 9 = {BOX}'), a="Makes sense. 8 × 5 = 40. 40 − 9 = 31."),
    ],
    exit=[
        dict(prompt="3 plates have 7 dates each. 4 dates are eaten. Find how many dates are left.",
             work="", a="3 × 7 = 21. 21 − 4 = 17 dates."),
        dict(prompt="Huda has QR 30. She buys 2 pens. Each pen costs QR 7. Find how much money is left.",
             work="", a="2 × 7 = 14. 30 − 14 = 16. QR 16."),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.OA.D.8 / EE.3.OA.7, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.OA.D.8"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A two-step problem needs 2 calculations: find the hidden number first, then answer the question: “First I ___. Then I ___. The answer is ___.”</p>
<div class="dnm"><b>Do not miss:</b> say what step 1 finds (“all the dates”) before calculating. Check every answer makes sense: left over must be less than the start.</div>
<h4>Key model</h4><p>The bar model: equal parts for × and ÷, a whole and parts for + and −. A letter (n) stands for the unknown.</p>
<h4>Avoid</h4><p>Key-word tricks (“left means subtract”). Draw the bar and ask what each part is.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. A rule table (last week), 6 × 7 (last month), a shaded fraction (earlier), add (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>6 × 4 = 24.</li><li>35 − 12 = 23.</li><li>Missing part of a bar: 20 − 12 = 8.</li></ul>
<div class="dnm"><b>Gate:</b> if the bar model part is not secure, do one-step bar problems within 20 first (EE.3.OA.7).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>two-step problem</b> = we do 2 calculations to find the answer</li><li><b>bar model</b> = bars that show the parts and the whole</li><li><b>unknown</b> = the number we find, shown by a letter: n</li></ul>
<h4>Teacher words</h4><ul><li>“What do we need to find first?”</li><li>“Point to it on the bar model.”</li><li>“Does the answer make sense?”</li></ul>
<h4>Routine</h4><p>Read it twice, draw or point to the bar, step 1, step 2, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>× then −: 3 bags of 5 dates, 4 eaten.</li><li>Say step 1 and step 2, then check the answer makes sense.</li><li>A letter for the unknown (n) comes in We Do 3 (Omar's money).</li></ol>
<h4>Watch for</h4><ul><li><b>Doing one step only (15, not 11):</b> “Read the question again. What does it ask?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says step 1, partner B says step 2; both check it makes sense.</p>
<h4>Watch for</h4><ul><li><b>Using all the numbers in one operation (4 + 6 + 5):</b> “What does 4 rows of 6 mean?”</li><li><b>Accepting Ali's 39:</b> “Can left be more than the start?”</li></ul>
<h4>If stuck</h4><p>Teach step 1 as its own one-step problem, then step 2. Use counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, a multiplication chart and a number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: × then − problems with the bar given. Leave the ★★★ problems (choose the bar, judge the answer) until the 2 steps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 5 minutes)</h4><ul><li>3 × 7 = 21, 21 − 4 = 17. Shows: both steps.</li><li>2 × 7 = 14, 30 − 14 = QR 16. Shows: both steps with money.</li></ul>
<h4>Show call</h4><p>“3 boxes of 10 pens, 4 pens lost. Amal says 34.” Does it make sense? (No: fewer than 30. 26.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I ___. Then I ___. The answer is ___.” “It makes sense because ___.”</p><h4>Support</h4><p>Counters, a multiplication chart, a number line 0 to 50, QR 1 notes.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. A fraction strip for box 3.")
L["learn_guide"] = _gd(intro="In this lesson we will solve word problems in two steps, with a bar model, and check the answer makes sense.",
                       point="The question needs a number the story does not give. Step 1 finds it; Step 2 uses it. The bar shows both steps.",
                       ell="Pre-teach 3 words: two-step problem (show 2 fingers), bar model, unknown (cover a number: n).",
                       student="“First I ___. Then I ___. The answer is ___.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.OA.7 (one-step problems within 20): act out step 1 with counters, stop, write it, then act out step 2.")
BM = lambda **k: {"k": "barmodel", **k}
_K = lambda **k: k  # note fields; the guide html is built at the end with the support card
for p, g in zip(L["prereq"], [
    _K(intro="We multiply 6 by 4.", steps=["6 × 4 is 6 groups of 4.", "Count in 4s: 4, 8, 12, 16, 20, 24."], tools=[{"k": "multchart", "col": 6, "row": 4, "hit": [4, 6]}],
        point="6 groups of 4.", ell="Frame: “6 times 4 is 24.”", tier2="Count in 4s on fingers.", watch="Writing 10 (added). Response: “× means groups of.”"),
    _K(intro="We subtract 12 from 35.", steps=["Take away 1 ten: 25.", "Take away 2 ones: 23."], tools=[{"k": "numberline", "from": 20, "to": 36, "jumps": [[35, 25, "−10"], [25, 23, "−2"]]}],
        point="35 − 12: take 1 ten, then 2 ones.", ell="Frame: “35 minus 12 is 23.”", tier2="Base 10: 3 tens 5 ones, take 1 ten 2 ones.", watch="Writing 47 (added). Response: “The sign is minus.”"),
    _K(intro="We find the missing part of the bar.", steps=["The whole is 20.", "One part is 12.", "20 − 12 = 8."], tools=[BM(mode="partwhole", whole=20, parts=[12, "?"], answer=8)],
        point="The whole is 20 and one part is 12, so the other part is 20 − 12.", ell="Frame: “The missing part is ___.”", tier2="Count on from 12 to 20.",
        watch="Writing 32 (adds). Response: “The whole is 20. The part must be smaller.”", stuck="Gate: if this is not secure, do one-step bar problems within 20 first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _K(intro="Sara has 3 bags of 5 dates. She eats 4. How many are left?", steps=["Ask: “What do we need first?” All the dates.", "Step 1: 3 × 5 = 15.", "Step 2: 15 − 4 = 11.", "Check: 11 is less than 15. It makes sense."],
        tools=[BM(mode="equal", groups=3, each=5, total="?", answer=15, unit="dates"), BM(mode="partwhole", whole=15, parts=["?", 4], answer=11)],
        point="We need all the dates before we can take 4 away: 3 groups of 5 first.", say="“First I multiplied. Then I subtracted.”", student="“First I found all the dates. Then I took away 4. The answer is 11.”",
        ell="Act it out: 3 bags, 5 dates each, eat 4.", tier2="Counters in 3 cups of 5; take 4 away.", watch="Stopping at 15. Response: “Read the question again: left after eating.”"),
    _K(intro="24 pencils go into 4 cups. Then 3 more go in one cup.", steps=["Step 1: share 24 into 4 cups: 24 ÷ 4 = 6.", "Step 2: 3 more: 6 + 3 = 9.", "Check: 9 is more than 6. It makes sense."],
        tools=[BM(mode="share", total=24, groups=4, each="?", answer=6), {"k": "equalgroups", "groups": 4, "each": 6, "total": 24, "item": "pencils"}],
        point="Sharing 24 into 4 equal cups gives each cup 6; then that cup gets 3 more.", say="“First I divided. Then I added.”", student="“The answer is 9 pencils.”",
        ell="Frame: “First I ___. Then I ___.”", tier2="Share 24 counters into 4 cups.", watch="Adding 3 to every cup (answer 36). Response: “3 more go in ONE cup.”"),
    _K(intro="Omar has QR 50. He buys 2 books at QR 15 each.", steps=["n is the money left.", "Step 1: 2 × 15 = 30.", "Step 2: n = 50 − 30 = 20.", "Check: 20 + 30 = 50."],
        tools=[BM(mode="partwhole", whole=50, parts=[15, 15, "?"], answer=20, unit="QR"), {"k": "coins", "currency": "QR", "bills": [10, 10, 10, 10, 10]}],
        point="n stands for the money left: the whole (QR 50) minus the books (2 × 15).", say="“n stands for the money left.”", student="“n = 20. Omar has QR 20 left.”",
        ell="Point to n on the bar: “n is the unknown.”", tier2="Use QR 10 notes: take away 3 notes.", watch="Writing 50 − 15 = 35 (one book). Response: “How many books?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _K(intro="4 rows of 6 chairs. 5 are empty.", steps=["Step 1: all the chairs: 4 × 6 = 24.", "Step 2: 24 − 5 = 19.", "Check: 19 + 5 = 24."],
        tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, BM(mode="partwhole", whole=24, parts=["?", 5], answer=19)],
        point="All the chairs (4 rows of 6) first; the empty ones are a part we take away.", student="“19 chairs have a student.”", ell="Partners say step 1 and step 2.", tier2="Build 4 rows of 6 counters; flip 5.",
        watch="Writing 4 + 6 − 5 = 5. Response: “4 rows OF 6: multiply.”"),
    _K(intro="18 students and 3 more go in cars of 3.", steps=["Step 1: 18 + 3 = 21 students.", "Step 2: 21 ÷ 3 = 7 cars.", "Check: 7 × 3 = 21."],
        tools=[BM(mode="group", total=21, each=3, groups="?", answer=7), {"k": "multchart", "col": 3}],
        point="All the students first (18 + 3); then count the groups of 3.", student="“They need 7 cars.”", ell="Frame: “First I ___. Then I ___.”", tier2="Group 21 counters in 3s.",
        watch="Writing 6 cars (18 ÷ 3, forgets the 3 more). Response: “Did the 3 new students get a seat?”"),
    _K(intro="Mona reads 12 and 15 pages of a 40-page book.", steps=["Step 1: pages read: 12 + 15 = 27.", "Step 2: 40 − 27 = 13.", "Check: 27 + 13 = 40."],
        tools=[BM(mode="partwhole", whole=40, parts=[12, 15, "?"], answer=13)], point="Pages read (12 + 15) is one part; the pages left are the other part of 40.", student="“13 pages are left.”",
        ell="Point to each part of the bar as you read.", tier2="Number line: jump 12, then 15, count on to 40.", watch="Writing 67 (adds all). Response: “40 is the whole book.”"),
    _K(intro="Ali says 39 crayons are left. Does it make sense?", steps=["Step 1: 4 × 8 = 32 crayons at the start.", "39 is more than 32.", "Left must be less: it does not make sense.", "The answer is 32 − 7 = 25."],
        tools=[BM(mode="equal", groups=4, each=8, total="?", answer=32), BM(mode="partwhole", whole=32, parts=["?", 7], answer=25)],
        point="There were only 4 × 8 = 32 crayons; left must be less than 32, so 39 cannot be right.", student="“It does not make sense. 39 is more than 32.”",
        ell="Thumbs up or down, then the frame.", tier2="Forced choice: “more or less than the start?”", watch="Accepting 39. Response: “Can we have more after some break?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _K(intro="5 bags of 4 oranges. 6 are eaten.", steps=["Step 1: 5 × 4 = 20.", "Step 2: 20 − 6 = 14."], tools=[BM(mode="equal", groups=5, each=4, total="?", answer=20), BM(mode="partwhole", whole=20, parts=["?", 6], answer=14)],
        point="All the oranges (5 groups of 4) first; then take the eaten ones away.", tell="“Find all the oranges first.”", ell="Frame: “First I ___. Then I ___.”", tier2="Counters in 5 cups of 4.", watch="Writing 3 (5 + 4 − 6). Response: “5 bags OF 4.”"),
    _K(intro="3 boxes of 10 pens. Ahmed gives away 8.", steps=["Step 1: 3 × 10 = 30.", "Step 2: 30 − 8 = 22."], tools=[BM(mode="partwhole", whole=30, parts=["?", 8], answer=22)],
        point="All the pens (3 boxes of 10) first; then take the 8 given away.", tell="“Step 1 is all the pens.”", ell="Frame: “He has ___ pens now.”", tier2="Use 3 ten rods.", watch="Writing 38 (adds 8). Response: “Gives away: fewer.”"),
    _K(intro="16 boys and 12 girls make teams of 4.", steps=["Step 1: 16 + 12 = 28.", "Step 2: 28 ÷ 4 = 7."], tools=[BM(mode="group", total=28, each=4, groups="?", answer=7), {"k": "multchart", "col": 4}],
        point="All the children (16 + 12) first; then count the teams of 4.", tell="“All the children first.”", ell="Frame: “There are ___ teams.”", tier2="Group 28 counters in 4s.", watch="Writing 4 and 3 teams separately. Response: “Put them together first.”"),
    _K(intro="Noor has QR 40. 3 toys cost QR 8 each.", steps=["Step 1: 3 × 8 = 24.", "Step 2: 40 − 24 = 16.", "n = QR 16."], tools=[BM(mode="partwhole", whole=40, parts=[8, 8, 8, "?"], answer=16, unit="QR")],
        point="★★ The 3 toys are one part of QR 40; n is the other part.", tell="“n is the money left.”", ell="Frame: “n = QR ___.”", tier2="QR 1 notes or a number line.", watch="Writing 40 − 8 = 32 (one toy). Response: “How many toys?”"),
    _K(intro="A bus has 45 seats. 18 adults and 19 children get on.", steps=["Step 1: 18 + 19 = 37.", "Step 2: 45 − 37 = 8."], tools=[BM(mode="partwhole", whole=45, parts=[18, 19, "?"], answer=8)],
        point="★★ The people (18 + 19) are one part of 45 seats; empty seats are the other.", tell="“Add the people first.”", ell="Frame: “___ seats are empty.”", tier2="Number line: count on from 37 to 45.", watch="Writing 82 (adds all). Response: “45 is the whole bus.”"),
    _K(intro="27 books on 3 shelves, then 2 more on each.", steps=["Step 1: 27 ÷ 3 = 9.", "Step 2: 9 + 2 = 11."], tools=[BM(mode="share", total=27, groups=3, each="?", answer=9)],
        point="★★ Share 27 into 3 equal shelves first; then each shelf gets 2 more.", tell="“Each shelf gets 2 more.”", ell="Frame: “Each shelf has ___ books.”", tier2="Share 27 counters into 3 groups.", watch="Writing 29 (27 + 2). Response: “Share first.”"),
    _K(intro="Which bar model matches Fatima's stickers?", steps=["3 packs of 6: three 6s.", "5 more: one 5.", "Bar A matches.", "3 × 6 = 18. 18 + 5 = 23."],
        tools=[BM(mode="partwhole", whole="?", parts=[6, 6, 6, 5], answer=23)], point="★★★ The story has 3 equal groups of 6 and 5 more: the bar must show all of them.", student="“A. The answer is 23.”",
        tell="“Count the 6s in each bar.”", ell="Forced choice: “A or B?”", tier2="Build each bar with cubes.", watch="Choosing B (one 6). Response: “How many packs?”",
        reveals="Reads the structure, not just the numbers."),
    _K(intro="Yusuf says 31 balls are left. Does it make sense?", steps=["Step 1: 8 × 5 = 40.", "Step 2: 40 − 9 = 31.", "31 is less than 40: it makes sense."],
        tools=[BM(mode="equal", groups=8, each=5, total="?", answer=40), BM(mode="partwhole", whole=40, parts=["?", 9], answer=31)],
        point="★★★ Work it out: 40 balls, 9 lost, 31 left. Left is less than the start.", student="“It makes sense. 40 − 9 = 31.”", tell="“Work it out, then compare.”",
        ell="Frame: “It makes sense because ___.”", tier2="Use the multiplication chart for 8 × 5.", watch="Saying no without checking. Response: “Show the 2 steps.”",
        reveals="Assesses reasonableness."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _K(intro="3 plates of 7 dates. 4 are eaten.", steps=["Step 1: 3 × 7 = 21.", "Step 2: 21 − 4 = 17."], tools=[BM(mode="equal", groups=3, each=7, total="?", answer=21), BM(mode="partwhole", whole=21, parts=["?", 4], answer=17)],
        point="All the dates (3 groups of 7) first; then take the eaten ones away.", ell="Read the problem aloud once.", tier2="Counters allowed.", watch="Stopping at 21. Note who does one step.", reveals="Does both steps."),
    _K(intro="Huda has QR 30. 2 pens cost QR 7 each.", steps=["Step 1: 2 × 7 = 14.", "Step 2: 30 − 14 = 16."], tools=[BM(mode="partwhole", whole=30, parts=[7, 7, "?"], answer=16, unit="QR")],
        point="The 2 pens are one part of QR 30; the money left is the other part.", ell="Read the problem aloud once.", tier2="Counters allowed.", watch="Writing 23 (one pen). Note it for tomorrow.", reveals="Does both steps with money."),
]): p["guide"] = g

# Page cap (G3 5 pages): 1 I Do (× then −) and 2 We Do on the sheet. The ÷ then + I Do is practised in You Do
# (27 books on 3 shelves); the money I Do with the letter n becomes We Do 3 (in place of Mona's pages, the same + then −
# type as the bus You Do). You Do keeps one problem of each type: pens (as oranges), the bus and Yusuf (as Ali's We Do)
# are left out so Extra Practice holds every other problem in 2 pages.
_omar = L["ido"].pop(2)
del L["ido"][1]
L["wedo"][2] = _omar
for _i in (7, 4, 1):
    del L["youdo"][_i]


# Visual / concrete support card for every problem left on the lists (26 Nov), after the page-cap moves above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
ACT = "Act out step 1 with counters. Stop and write it. Then act out step 2."
_SUP = {
    "prereq": [
        S(["Make 6 groups of 4 counters.", "Count in 4s: 24."], ["Draw 6 rows of 4 dots."], "“6 × 4 is 6 groups of 4.”", "Count in 4s on fingers.", [{"k": "equalgroups", "groups": 6, "each": 4, "total": 24}]),
        S(["Make 35 with 3 tens and 5 ones.", "Take away 1 ten and 2 ones.", "Count: 23."], ["Draw a number line.", "Jump back 10, then 2."], "“Take the tens, then the ones.”", "Try 35 − 10 first.",
          [{"k": "numberline", "from": 20, "to": 36, "jumps": [[35, 25, "−10"], [25, 23, "−2"]]}]),
        S(["Make a tower of 20 cubes: 12 red, the rest blue.", "Count the blue: 8."], ["Draw the bar.", "Count on from 12 to 20."], "“Whole take away the part you know.”", "Count on with fingers from 12.",
          [BM(mode="partwhole", whole=20, parts=[12, "?"], answer=8)]),
    ],
    "ido": [
        S(["Put 5 date counters in each of 3 cups: 15.", "Take 4 away.", "Count: 11."], ["Draw 3 groups of 5 dots.", "Cross out 4.", "Count what is left."], "“First all the dates. Then take away 4.”", ACT,
          [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "dates"}, BM(mode="partwhole", whole=15, parts=["?", 4], answer=11)]),
    ],
    "wedo": [
        S(["Make 4 rows of 6 chairs with counters: 24.", "Flip 5 counters: empty.", "Count the rest: 19."], ["Draw 4 rows of 6 dots.", "Cross out 5."], "“All the chairs first. Then take the empty ones.”", ACT,
          [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, BM(mode="partwhole", whole=24, parts=["?", 5], answer=19)]),
        S(["Make 18 counters, add 3: 21.", "Put them in cars of 3.", "Count the cars: 7."], ["Draw 21 dots.", "Ring groups of 3.", "Count the rings."], "“All the students first. Then groups of 3.”", ACT,
          [BM(mode="group", total=21, each=3, groups="?", answer=7)]),
        S(["Put out 5 QR 10 notes (QR 50).", "Pay QR 15 two times.", "Count what is left: QR 20."], ["Draw a bar of 50.", "Draw 2 parts of 15.", "The rest is n."], "“n is the money left.”", "Use real play notes.",
          [BM(mode="partwhole", whole=50, parts=[15, 15, "?"], answer=20, unit="QR")]),
        S(["Make 4 boxes of 8 crayons: 32.", "Take 7 away: 25.", "39 is more than 32."], ["Draw 4 groups of 8.", "Cross out 7."], "“Left must be less than the start.”", "Ask: “Can we have more after some break?”",
          [BM(mode="equal", groups=4, each=8, total="?", answer=32), BM(mode="partwhole", whole=32, parts=["?", 7], answer=25)]),
    ],
    "youdo": [
        S(["Put 4 oranges in each of 5 bags: 20.", "Take 6 away: 14."], ["Draw 5 groups of 4.", "Cross out 6."], "“All the oranges first.”", ACT, [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}]),
        S(["Make 16 and 12 counters. Put them together: 28.", "Make teams of 4: 7."], ["Draw 28 dots.", "Ring groups of 4."], "“All the children first.”", ACT, [BM(mode="group", total=28, each=4, groups="?", answer=7)]),
        S(["Put out QR 40 in QR 1 notes.", "Pay QR 8 three times: QR 24.", "Count what is left: QR 16."], ["Draw a bar of 40.", "Draw 3 parts of 8. The rest is n."], "“The toys are one part. n is the other.”", "Use real play notes.",
          [BM(mode="partwhole", whole=40, parts=[8, 8, 8, "?"], answer=16, unit="QR")]),
        S(["Share 27 books into 3 piles: 9.", "Put 2 more on each pile: 11."], ["Draw 3 bars of 9.", "Add 2 to each bar."], "“Share first. Then add 2 to each shelf.”", ACT, [BM(mode="share", total=27, groups=3, each="?", answer=9)]),
        S(["Make 3 cube towers of 6 and 1 tower of 5.", "Match them to bar A and bar B.", "Count all: 23."], ["Count the 6s in each bar."], "“3 packs: 3 sixes. Bar A shows them.”", "Build each bar with cubes.",
          [BM(mode="partwhole", whole="?", parts=[6, 6, 6, 5], answer=23)]),
    ],
    "exit": [
        S(["Put 7 dates on each of 3 plates: 21.", "Take 4 away: 17."], ["Draw 3 groups of 7.", "Cross out 4."], "“All the dates first.”", EX, [BM(mode="equal", groups=3, each=7, total="?", answer=21)]),
        S(["Put out QR 30.", "Pay QR 7 two times.", "Count what is left: QR 16."], ["Draw a bar of 30.", "Draw 2 parts of 7. The rest is n."], "“The pens are one part.”", EX, [BM(mode="partwhole", whole=30, parts=[7, 7, "?"], answer=16, unit="QR")]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), (_sec, len(L[_sec]))
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _gd(**dict(_p["guide"], support=_s))

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we find a rule.", steps=["Look at In 1, Out 4.", "1 + 3 = 4. Check: 2 + 3 = 5.", "3 + 3 = 6."], point="The same rule works for every row: add 3.",
        ell="Frame: “The rule is add ___.”", tier2="Give a number line.", watch="Writing 3 (copies the input). Response: “What did we do to 1 to get 4?”",
        tools=[{"k": "ruletable", "rule": "+ 3", "inputs": [1, 2, 3], "outputs": [4, 5, "?"]}],
        support=S(["Make towers of 1, 2, 3 cubes.", "Add 3 cubes to each: 4, 5, 6."], ["Draw a jump of + 3 from each In number."], "“Do the same to every number.”", "Check the rule on 2 rows first.",
                  [{"k": "ruletable", "rule": "+ 3", "inputs": [1, 2, 3], "outputs": [4, 5, "?"]}])),
    _gd(intro="In this box we multiply.", steps=["Read 6 × 7.", "Think 5 × 7 = 35.", "Add 1 more 7: 42."], point="6 × 7 is 5 sevens and 1 more seven.",
        ell="Frame: “6 × 7 = ___.”", tier2="Give a multiplication chart.", watch="Writing 13 (6 + 7). Response: “6 groups of 7.”",
        tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}],
        support=S(["Make 6 rows of 7 counters.", "Count 5 rows: 35. Add 1 row: 42."], ["Draw 6 rows of 7 dots."], "“5 × 7 = 35. 1 more 7 is 42.”", "Count in 7s on the chart.",
                  [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we name a fraction.", steps=["Count the equal parts: 2.", "Count the shaded parts: 1.", "Write 1 over 2."], point="The bottom number is how many equal parts; the top is how many are shaded.",
        ell="Frame: “1 out of 2 equal parts is shaded.”", tier2="Give a fraction strip folded in half.", watch="Writing 2 on top. Response: “Top: shaded parts. Bottom: all the parts.”",
        tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
        support=S(["Fold a paper strip in half.", "Color 1 part."], ["Draw a bar in 2 equal parts.", "Shade 1."], "“1 of 2 equal parts: one half.”", "Fold and unfold a paper strip.", [{"k": "fractionbar", "den": 2, "shaded": 1}])),
    _gd(intro="In this box we add.", steps=["Add the tens: 50 + 30 = 80.", "Add the ones: 8 + 6 = 14.", "80 + 14 = 94."], point="14 ones is 1 ten and 4 ones.",
        ell="Frame: “58 + 36 = ___.”", tier2="Give base 10 blocks.", watch="Writing 84 (forgets the ten). Response: “8 + 6 = 14: 1 more ten.”",
        tools=[{"k": "column", "op": "+", "a": 58, "b": 36}],
        support=S(["Make 58 and 36 with base 10.", "Exchange 10 ones for 1 ten.", "Count: 94."], ["Draw a number line.", "Jump 30 from 58, then 6."], "“10 ones make 1 ten.”", "Try 58 + 40 − 4.",
                  [{"k": "column", "op": "+", "a": 58, "b": 36}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "ruletable", "rule": "+ 3", "inputs": [1, 2, 3], "outputs": [4, 5, "?"]}, {"k": "functionmachine", "input": 3, "rules": ["+ 3"], "output": "?"}],
        [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}],
        [{"k": "base10", "a": 58, "b": 36, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 58, "b": 36}, {"k": "pvchart", "cols": ["T", "O"], "digits": 58}],
    ],
    "prereq": [
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "col": 6, "row": 4, "hit": [4, 6]}],
        [{"k": "numberline", "from": 20, "to": 36, "jumps": [[35, 25, "−10"], [25, 23, "−2"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 35, "parts": [12, "?"], "answer": 23}, {"k": "column", "op": "-", "a": 35, "b": 12, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}, {"k": "barbuilder", "story": "Bar model: whole 20, one part 12. Find the missing part.", "target": {"mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 12, "+12"], [12, 20, "+8"]]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15, "unit": "dates"}, {"k": "barbuilder", "story": "Sara has 3 bags of 5 dates. She eats 4. Find how many dates are left.", "target": {"mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15, "unit": "dates"}}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": ["?", 5], "answer": 19}, {"k": "barbuilder", "story": "There are 4 rows of 6 chairs. 5 chairs are empty. Find how many chairs have a student.", "target": {"mode": "partwhole", "whole": 24, "parts": ["?", 5], "answer": 19}}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        [{"k": "barmodel", "mode": "group", "total": 21, "each": 3, "groups": "?", "answer": 7}, {"k": "barbuilder", "story": "18 students go on a trip. 3 more come. 3 sit in each car. Find how many cars.", "target": {"mode": "group", "total": 21, "each": 3, "groups": "?", "answer": 7}}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [15, 15, "?"], "answer": 20, "unit": "QR"}, {"k": "barbuilder", "story": "Omar has QR 50. He buys 2 books at QR 15 each. Find the money left.", "target": {"mode": "partwhole", "whole": 50, "parts": [15, 15, "?"], "answer": 20, "unit": "QR"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}, {"k": "barbuilder", "story": "4 boxes have 8 crayons each. 7 crayons break. Ali says, “39 crayons are left.” Circle: does it make sense?", "target": {"mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "barbuilder", "story": "5 bags of 4 oranges. 6 are eaten. Find how many are left.", "target": {"mode": "equal", "groups": 5, "each": 4, "total": "?", "answer": 20}}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}],
        [{"k": "barmodel", "mode": "group", "total": 28, "each": 4, "groups": "?", "answer": 7}, {"k": "barbuilder", "story": "16 boys and 12 girls make teams of 4. Find how many teams there are.", "target": {"mode": "group", "total": 28, "each": 4, "groups": "?", "answer": 7}}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [8, 8, 8, "?"], "answer": 16, "unit": "QR"}, {"k": "barbuilder", "story": "Noor has QR 40. She buys 3 toys at QR 8 each. Find the money left.", "target": {"mode": "partwhole", "whole": 40, "parts": [8, 8, 8, "?"], "answer": 16, "unit": "QR"}}],
        [{"k": "barmodel", "mode": "share", "total": 27, "groups": 3, "each": "?", "answer": 9}, {"k": "barbuilder", "story": "Mona puts 27 books equally on 3 shelves. Then Mona adds 2 books to each shelf. Find the books on each shelf.", "target": {"mode": "share", "total": 27, "groups": 3, "each": "?", "answer": 9}}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 6, 6, 5], "answer": 23}, {"k": "barbuilder", "story": "Fatima has 3 packs of 6 stickers. She gets 5 more. 1. Circle the bar model that matches. 2. Solve.", "target": {"mode": "partwhole", "whole": "?", "parts": [6, 6, 6, 5], "answer": 23}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 7, "total": "?", "answer": 21}, {"k": "barbuilder", "story": "3 plates have 7 dates each. 4 dates are eaten. Find how many dates are left.", "target": {"mode": "equal", "groups": 3, "each": 7, "total": "?", "answer": 21}}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [7, 7, "?"], "answer": 16, "unit": "QR"}, {"k": "barbuilder", "story": "Huda has QR 30. She buys 2 pens. Each pen costs QR 7. Find how much money is left.", "target": {"mode": "partwhole", "whole": 30, "parts": [7, 7, "?"], "answer": 16, "unit": "QR"}}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "ruletable", "rule": "+ 3", "inputs": [1, 2, 3], "outputs": [4, 5, "?"]}, {"k": "functionmachine", "input": 3, "rules": ["+ 3"], "output": "?"}),
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "column", "op": "+", "a": 58, "b": 36}, {"k": "base10", "a": 58, "b": 36, "op": "+", "cols": ["T", "O"]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 24}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "numberline", "from": 20, "to": 36, "jumps": [[35, 25, "−10"], [25, 23, "−2"]]}, {"k": "numberline", "from": 20, "to": 36, "jumps": [[35, 25, "−10"], [25, 23, "−2"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "dates"}, {"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "dates"}),
    ],
    "wedo": [
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "barmodel", "mode": "group", "total": 21, "each": 3, "groups": "?", "answer": 7}, {"k": "equalgroups", "groups": "?", "each": 3, "total": 21, "answer": 7}),
        ({"k": "coins", "currency": "QR", "bills": [10, 10, 10, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [15, 15, "?"], "answer": 20, "unit": "QR"}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}, {"k": "equalgroups", "groups": 4, "each": 8, "total": "?", "answer": 32}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20}),
        ({"k": "barmodel", "mode": "group", "total": 28, "each": 4, "groups": "?", "answer": 7}, {"k": "equalgroups", "groups": "?", "each": 4, "total": 28, "answer": 7}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [8, 8, 8, "?"], "answer": 16, "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [8, 8, 8, "?"], "answer": 16, "unit": "QR"}),
        ({"k": "sharemat", "total": 27, "groups": 3, "mode": "share", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 27, "groups": 3, "each": "?", "answer": 9}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 6, 6, 5], "answer": 23}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 6, 6, 5], "answer": 23}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 3, "each": 7, "total": "?", "answer": 21}, {"k": "equalgroups", "groups": 3, "each": 7, "total": "?", "answer": 21}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [7, 7, "?"], "answer": 16, "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [7, 7, "?"], "answer": 16, "unit": "QR"}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve, the same routine as G2, one bar per
# step, with Equal groups bars for × and ÷ ----------
import defs._wordprob as WP  # noqa: E402
_g = "g3"
WP.rcdws(L, {}, {
    ("ido", 0): dict(steps=WP.two(_g, "3, 5 and 4", "Equal groups", "3 × 5 = 15", "Take away", "15 − 4 = 11", "Point to 15 in both bars.")),
    ("wedo", 0): dict(steps=WP.two(_g, "4, 6 and 5", "Equal groups", "4 × 6 = 24", "Take away", "24 − 5 = 19", "Point to 24 in both bars.")),
    ("wedo", 1): dict(steps=WP.two(_g, "18, 3 and 3", "Put together", "18 + 3 = 21", "Equal groups", "21 ÷ 3 = 7", "Point to 21 in both bars.")),
    ("wedo", 2): dict(steps=WP.two(_g, "QR 50, 2 and QR 15", "Equal groups", "2 × 15 = 30", "Take away", "50 − 30 = 20", "Point to the 30 spent.")),
    ("wedo", 3): dict(steps=WP.R(_g, "4, 8 and 7", "Draw an Equal groups bar.", "Step 1: 4 × 8 = 32.", "Draw a Take away bar.",
                                 "Step 2: 32 − 7 = 25.", "39 is more than 32: no sense.", "Why? Point to the 32 in all.")),
    ("youdo", 0): dict(steps=WP.two(_g, "5, 4 and 6", "Equal groups", "5 × 4 = 20", "Take away", "20 − 6 = 14", "Point to 20 in both bars.")),
    ("youdo", 1): dict(steps=WP.two(_g, "16, 12 and 4", "Put together", "16 + 12 = 28", "Equal groups", "28 ÷ 4 = 7", "Point to 28 in both bars.")),
    ("youdo", 2): dict(steps=WP.two(_g, "QR 40, 3 and QR 8", "Equal groups", "3 × 8 = 24", "Take away", "40 − 24 = 16", "Point to the 24 spent.")),
    ("exit", 0): dict(steps=WP.two(_g, "3, 7 and 4", "Equal groups", "3 × 7 = 21", "Take away", "21 − 4 = 17", "Point to 21 in both bars.")),
    ("exit", 1): dict(steps=WP.two(_g, "QR 30, 2 and QR 7", "Equal groups", "2 × 7 = 14", "Take away", "30 − 14 = 16", "Point to the 14 spent.")),
})
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>Step 1: find the hidden number.<br>Step 2: use that answer. Does it make sense?")
WP.vpics(L)
