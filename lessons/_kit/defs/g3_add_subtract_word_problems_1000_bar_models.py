"""G3 · Solve addition and subtraction word problems within 1,000 using bar models. Custom CCSS lesson #27 ·
3.NBT.A.2, 3.OA.D.8. No White Rose step exists. Sources: the CCSS standards 3.NBT.A.2 (fluently add and subtract within
1000) and 3.OA.D.8 (solve two-step word problems; assess the reasonableness of answers using estimation strategies
including rounding); their Essential Elements EE.3.NBT.2 (place value to tens) and EE.3.OA.7 (one-step real-world
problems within 20, using addition or subtraction) for the SPED access notes; our own problems.
Pictures: part-whole and comparison bar models drawn with svg."""
from lessons import SBOX, BOX, choices, _gd
from defs._cc_b3 import bar, cmpbars, iotable, C3
import svg

G = "#e6e9ee"
EQ = lambda t: f'<p class="frame">{t}</p>'
PW = lambda parts, whole, **k: bar(parts, whole=whole, w=320, h=62, **k)
CMP = lambda a, b, la, lb, na, nb, d="?": cmpbars(a, b, la, lb, na, nb, diff=d, w=300, h=58, nw=90)

L = dict(
    id="G3_Solve_addition_and_subtraction_word_problems_within_1000_using_bar_models", warm_h=30, check_h=48,
    tools=["barmodel", "column", "numberline", "pvchart"],
    grade="Grade 3",
    title="Solve addition and subtraction word problems within 1,000 using bar models",
    ican="I can draw a bar model to solve add and subtract word problems within 1,000.",
    ccss="3.NBT.A.2, 3.OA.D.8",
    wrm="Custom CCSS lesson · #27",
    student_intro="In this lesson we will use bar models to solve add and subtract word problems with numbers to 1,000.",
    warm4=[
        dict(q=f'Round 74 to the nearest 10.{svg.number_line(70, 80, 1, 10, unit=34)}<p class="big">{SBOX}</p>', a="70", slide="Round 74 to the nearest 10.",
             strand="Place value", when="last month"),
        dict(q=f'<p class="big">7 × 8 = {SBOX}</p>', a="56", slide="7 × 8 = ___", strand="Multiplication", when="fluency", calc=True),
        dict(q=f'Estimate. Round each number to the nearest 100.<p class="big">398 + 205</p><p class="big">≈ {SBOX}</p>', a="400 + 200 = 600",
             slide="Estimate 398 + 205. Round to the nearest 100.", strand="Add and subtract", when="last week"),
        dict(q=f'Find the rule. Write the missing output.{iotable([2, 3, 4], [8, 12, None], cw=70, ch=54, hw=80, fs=26)}', a="multiply by 4: 16",
             slide="In 2, 3, 4. Out 8, 12, ___. Find the rule.", strand="Patterns", when="last term"),
    ],
    warm_domains=["Place value", "Patterns"],
    prereq=[
        dict(q=f'Find 200 more than 345.<p class="frame">{SBOX}</p>', a="545", slide="What is 200 more than 345?"),
        dict(q=f'Find 250 less than 600.<p class="frame">{SBOX}</p>', a="350", slide="What is 250 less than 600?"),
        dict(q=f'Find the whole.{bar([(30, "30"), (40, "40")], whole="?", w=170, h=56)}<p class="big">{SBOX}</p>', a="70", slide="Bar model: parts 30 and 40. Find the whole."),
    ],
    intro=dict(
        vocab=[("part", "one piece of the whole"), ("whole", "all of it: the parts together"), ("difference", "how many more or fewer")],
        svg=PW([(268, "268"), (245, "245")], "?"),
        rule="Draw the bar. Write the numbers you know. Write ? for the unknown. Know the parts: add. Know the whole and a part: subtract.",
        stem="The whole is ___. The parts are ___ and ___.",
    ),
    ido=[
        dict(prompt="A school has 268 boys and 245 girls. Find how many children there are.", svg=PW([(268, "268"), (245, "245")], "?"),
             work=EQ(f'{BOX} children'), a="268 + 245 = 513 children",
             notes="SAY: 'Boys and girls are the parts. All the children is the whole.' Draw: 2 parts, ? over the whole. 'Know the parts: add.' Column addition: 8 + 5 = 13, exchange; 6 + 4 + 1 = 11, exchange; 2 + 2 + 1 = 5. 513. CHECK: 270 + 250 = 520, close."),
        dict(prompt="A shop has 520 bottles of water. It sells 185. Find how many are left.", svg=PW([(185, "185"), (335, "?", G)], "520"),
             work=EQ(f'{BOX} bottles'), a="520 − 185 = 335 bottles",
             notes="SAY: '520 is the whole. 185 is a part. ? is the other part.' 'Know the whole and a part: subtract.' 520 − 185 = 335. CHECK: 335 + 185 = 520."),
        dict(prompt="Amal reads 450 pages. Sara reads 280 pages. Find how many more pages Amal reads.", svg=CMP(450, 280, "450", "280", "Amal", "Sara"),
             work=EQ(f'{BOX} more pages'), a="450 − 280 = 170 more pages",
             notes="SAY: 'Two bars: one for each girl. Line them up at the start.' Point to the gap: 'The difference.' 450 − 280 = 170. 'Amal reads 170 more pages.'"),
    ],
    wedo=[
        dict(prompt="The library has 376 books. It gets 158 more. Find how many books it has now.", svg=PW([(376, "376"), (158, "158")], "?"),
             work=EQ(f'{BOX} books'), a="376 + 158 = 534 books",
             notes="Partners label the bar: parts 376 and 158, whole ?. Add with exchanges: 534. Check: 380 + 160 = 540, close."),
        dict(prompt="A farm has 800 chickens. 345 are brown. The rest are white. Find how many are white.", svg=PW([(345, "345"), (455, "?", G)], "800"),
             work=EQ(f'{BOX} white chickens'), a="800 − 345 = 455 white chickens",
             notes="ASK: 'Is 800 a part or the whole?' (whole.) Subtract: 800 − 345 = 455. Exchange across the zeros. Check: 455 + 345 = 800."),
        dict(prompt="A red rope is 625 cm long. A blue rope is 390 cm long. Find the difference.", svg=CMP(625, 390, "625", "390", "red", "blue"),
             work=EQ(f'{BOX} cm'), a="625 − 390 = 235 cm",
             notes="Two bars lined up. 'The difference is the gap.' 625 − 390 = 235 cm."),
        dict(prompt="Omar says, “412 + 297 = 609.” Round to the nearest 100 to check. Circle: does it make sense?", svg=PW([(412, "412"), (297, "297")], "?"),
             work=EQ(f'About {BOX}') + choices(["makes sense", "does not make sense"]), multistep=True, a="400 + 300 = 700. 609 does not make sense. 412 + 297 = 709.",
             notes="ROUND: 412 → 400, 297 → 300. 400 + 300 = 700. ASK: 'Is 609 close to 700?' (No.) Find the mistake: Omar did not exchange: 709."),
    ],
    youdo=[
        dict(stars=1, prompt="A parking lot has 135 red cars and 242 blue cars. Find how many cars there are.", svg=PW([(135, "135"), (242, "242")], "?"), work=EQ(f'{BOX} cars'), a="377 cars"),
        dict(stars=1, prompt="A hall has 690 seats. 250 seats are full. Find how many are empty.", svg=PW([(250, "250"), (440, "?", G)], "690"), work=EQ(f'{BOX} empty seats'), a="440 seats"),
        dict(stars=1, prompt="Huda has 560 stickers. Noor has 340. Find how many more Huda has.", svg=CMP(560, 340, "560", "340", "Huda", "Noor"), work=EQ(f'{BOX} more'), a="220 more"),
        dict(stars=2, prompt="A plane has 304 seats. 178 people sit down. Find how many seats are empty.", svg=PW([(178, "178"), (126, "?", G)], "304"), work=EQ(f'{BOX} empty seats'), a="126 seats"),
        dict(stars=2, prompt="Solve in columns.", work=f'<p class="big">837 − 659 = {SBOX}</p>', slide="Solve in columns. 837 − 659 = ___", calc=True, a="178"),
        dict(stars=2, prompt="Ali has 386 marbles. Khalid has 147 more than Ali. Find how many Khalid has.", svg=CMP(533, 386, "?", "386", "Khalid", "Ali", "147"), work=EQ(f'{BOX} marbles'), a="533 marbles"),
        dict(stars=3, prompt="A shop has 450 pens. It sells 128 on Monday and 135 on Tuesday. Find how many are left.",
             svg=PW([(128, "128"), (135, "135"), (187, "?", G)], "450"), work=True, multistep=True, a="128 + 135 = 263. 450 − 263 = 187 pens."),
        dict(stars=3, prompt="Huda says, “703 − 348 = 455.” Round to the nearest 10 to check. Circle: does it make sense?", svg=PW([(348, "348"), (355, "?", G)], "703"),
             work=EQ(f'About {BOX}') + choices(["makes sense", "does not make sense"]), multistep=True, a="700 − 350 = 350. 455 does not make sense. 703 − 348 = 355."),
    ],
    exit=[
        dict(prompt="A school has 425 books. It buys 238 more. Find how many books it has now.", svg=PW([(425, "425"), (238, "238")], "?"), work=EQ(f'{BOX} books'), a="425 + 238 = 663 books"),
        dict(prompt="760 people are at a show. 385 are adults. Find how many are children.", svg=PW([(385, "385"), (375, "?", G)], "760"), work=EQ(f'{BOX} children'), a="760 − 385 = 375 children"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]
L["youdo"][6]["calc"] = False   # multi-step: grid paper beside it

# ---------- custom guide (Guide D format), 3.NBT.A.2 + 3.OA.D.8 / EE.3.NBT.2, EE.3.OA.7, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.NBT.A.2, 3.OA.D.8"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A bar model shows the parts and the whole, so we know to add or subtract: “The whole is ___. The parts are ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> decide first: is the unknown a part, the whole or the difference? Know the parts: add. Know the whole and a part: subtract. Compare: subtract to find the difference.</div>
<h4>Key model</h4><p>Part-whole bar and comparison bars (two bars lined up at the start). Column method for the calculation, rounding to check.</p>
<h4>Avoid</h4><p>Key-word tricks (“more means add”: Khalid has 147 MORE, but “how many more” is subtract). Draw the bar.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Rounding (last month), 7 × 8 (fluency), estimating (last week), a rule table (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>345 + 200 = 545.</li><li>600 − 250 = 350.</li><li>Parts 30 and 40: the whole is 70.</li></ul>
<div class="dnm"><b>Gate:</b> if the whole from 2 parts is not secure, do part-whole bars with numbers to 20 and cubes first (EE.3.OA.7).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = one piece of the whole</li><li><b>whole</b> = all of it: the parts together</li><li><b>difference</b> = how many more or fewer</li></ul>
<h4>Teacher words</h4><ul><li>“Is the unknown a part or the whole?”</li><li>“Know the parts: add. Know the whole and a part: subtract.”</li><li>“Round to check: is it close?”</li></ul>
<h4>Routine</h4><p>Read, draw the bar, label it, choose + or −, calculate in columns, round to check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Find the whole: 268 + 245.</li><li>Find a part: 520 − 185.</li><li>Find the difference: 450 − 280 on comparison bars.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding the whole and a part:</b> “Is 520 a part or the whole?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A labels the bar, partner B says add or subtract and why.</p>
<h4>Watch for</h4><ul><li><b>Not exchanging (Omar's 609):</b> “Round to check: 400 + 300 = 700.”</li><li><b>Subtracting across zeros (800 − 345):</b> “Exchange 1 hundred for 10 tens first.”</li></ul>
<h4>If stuck</h4><p>Same problems with numbers to 100 and base 10 blocks; then return to 1,000.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Base 10 blocks and a place value chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find the whole, find a part. Leave the two-step and checking problems (★★★) until the bar model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 5 minutes)</h4><ul><li>425 + 238 = 663. Shows: finds the whole.</li><li>760 − 385 = 375. Shows: finds a part.</li></ul>
<h4>Show call</h4><p>“Khalid has 147 more than Ali. Fatima subtracts.” Draw the bars: who is longer? (Khalid: add.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is ___. The parts are ___ and ___.” “I add because ___.” “It makes sense because ___.”</p><h4>Support</h4><p>Base 10 blocks, place value chart, grid paper for the column method.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. A number line 0 to 100 for box 1.")
L["learn_guide"] = _gd(intro="In this lesson we will use bar models to solve add and subtract word problems with numbers to 1,000.",
                       point="The bar shows what we know. Parts known: put them together (add). Whole and one part known: take the part away (subtract).",
                       ell="Pre-teach 3 words: part, whole, difference. Gesture: hands apart for parts, a big circle for the whole.",
                       student="“The whole is ___. The parts are ___ and ___.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.NBT.2 (place value to tens): build each number with tens and ones (or base 10 blocks); EE.3.OA.7: model the same bar with numbers to 20 first.")
BM = lambda **k: {"k": "barmodel", **k}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
for p, g in zip(L["prereq"], [
    _gd(intro="We add 200 to 345.", steps=["Add the hundreds: 3 + 2 = 5.", "Tens and ones stay: 545."], tools=[{"k": "pvchart", "digits": 345}],
        point="345 + 200: only the hundreds change, 3 hundreds + 2 hundreds.", ell="Frame: “345 plus 200 is ___.”", tier2="Place value counters: add 2 hundreds.", watch="Writing 365 (adds to the tens). Response: “200 is 2 hundreds.”"),
    _gd(intro="We subtract 250 from 600.", steps=["600 − 200 = 400.", "400 − 50 = 350."], tools=[{"k": "numberline", "from": 300, "to": 600, "step": 50, "jumps": [[600, 400, "−200"], [400, 350, "−50"]]}],
        point="600 − 250: take 200, then 50.", ell="Frame: “600 minus 250 is ___.”", tier2="Jump back on a number line in 50s.", watch="Writing 450. Response: “Take 200, then 50.”"),
    _gd(intro="We find the whole from 2 parts.", steps=["Read the parts: 30 and 40.", "Parts → add: 30 + 40 = 70."], tools=[BM(mode="partwhole", whole="?", parts=[30, 40], answer=70)],
        point="The 2 parts make the whole, so the whole is 30 + 40.", ell="Frame: “The whole is ___.”", tier2="3 tens and 4 tens: 7 tens.", watch="Writing 10 (subtracts). Response: “The whole is all of it.”",
        stuck="Gate: if this is not secure, use part-whole bars to 20 with cubes first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="Boys and girls: how many children?", steps=["Parts: 268 boys, 245 girls.", "The whole is unknown: ?", "Know the parts: add.", "268 + 245 = 513. Check: 270 + 250 = 520."],
        tools=[BM(mode="partwhole", whole="?", parts=[268, 245], answer=513), COL("+", 268, 245)], point="Boys and girls are the parts; all the children is the whole, so we add.", say="“Is the unknown a part or the whole?”",
        student="“The whole is 513. The parts are 268 and 245.”", ell="Point and say: “part, part, whole.”", tier2="Base 10 blocks for the column method.",
        watch="Writing 403 (no exchange). Response: “8 + 5 = 13: exchange 10 ones for 1 ten.”"),
    _gd(intro="520 bottles, 185 sold. How many left?", steps=["The whole is 520.", "One part is 185. The other is ?", "Whole and a part: subtract.", "520 − 185 = 335. Check: 335 + 185 = 520."],
        tools=[BM(mode="partwhole", whole=520, parts=[185, "?"], answer=335), COL("-", 520, 185)], point="520 is the whole and 185 is a part, so the other part is 520 − 185.", say="“Know the whole and a part: subtract.”",
        student="“335 bottles are left.”", ell="Frame: “The whole is ___. One part is ___.”", tier2="Base 10 blocks: exchange a ten and a hundred.",
        watch="Writing 465 (takes the small digit from the big one). Response: “0 take away 5: exchange first.”"),
    _gd(intro="How many more pages does Amal read?", steps=["Draw 2 bars, lined up at the start.", "The gap is the difference.", "450 − 280 = 170."],
        tools=[BM(mode="compare", bars=[{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], diff="?", answer=170), COL("-", 450, 280)],
        point="The bars line up at the start; the extra piece is the difference, so we subtract.", say="“How many more? Look at the gap.”", student="“Amal reads 170 more pages.”",
        ell="Gesture: two hands at different heights, point to the gap.", tier2="Two cube towers side by side.", watch="Adding (730). Response: “How many MORE: the gap.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="376 books and 158 more.", steps=["Parts: 376 and 158.", "Whole: ? Add.", "376 + 158 = 534.", "Check: 380 + 160 = 540."], tools=[BM(mode="partwhole", whole="?", parts=[376, 158], answer=534), COL("+", 376, 158)],
        point="Both numbers are parts and the total is unknown, so we add; 10 ones make 1 ten.", student="“The library has 534 books.”", ell="Partners label the bar together.", tier2="Base 10 blocks.", watch="Writing 424 (forgets the exchanged ones). Response: “Write the exchanged 1 below the line.”"),
    _gd(intro="800 chickens, 345 brown. How many white?", steps=["Whole: 800. Part: 345.", "Subtract: 800 − 345.", "Exchange: 8 hundreds → 7 hundreds, 9 tens, 10 ones.", "455."], tools=[BM(mode="partwhole", whole=800, parts=[345, "?"], answer=455), COL("-", 800, 345)],
        point="800 is the whole; the white chickens are the other part: 800 − 345.", student="“455 chickens are white.”", ell="Frame: “The other part is ___.”", tier2="Exchange with base 10 blocks.", watch="Writing 545 or 565. Response: “Exchange 1 hundred first.”"),
    _gd(intro="The difference between 2 ropes.", steps=["2 bars lined up.", "The gap is the difference.", "625 − 390 = 235 cm."], tools=[BM(mode="compare", bars=[{"label": "red", "value": 625}, {"label": "blue", "value": 390}], diff="?", answer=235), COL("-", 625, 390)],
        point="The gap between the 2 bars is the difference: 625 − 390.", student="“The difference is 235 cm.”", ell="Frame: “The difference is ___.”", tier2="Number line: count on from 390 to 625.", watch="Writing 1,015 (adds). Response: “Difference: subtract.”"),
    _gd(intro="Omar says 412 + 297 = 609. Check by rounding.", steps=["412 → 400. 297 → 300.", "400 + 300 = 700.", "609 is not close to 700: it does not make sense.", "412 + 297 = 709."],
        tools=[COL("+", 412, 297), {"k": "numberline", "from": 400, "to": 800, "step": 100, "marks": [609, 709]}], point="400 + 300 = 700, so the answer must be near 700: 609 is too far.",
        student="“It does not make sense. The answer is about 700.”", ell="Thumbs up or down, then the frame.", tier2="Round on a number line marked in 100s.", watch="Accepting 609. Response: “Is 609 close to 700?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Red and blue cars: how many?", steps=["Parts: 135 and 242.", "Add: 377."], tools=[BM(mode="partwhole", whole="?", parts=[135, 242], answer=377), COL("+", 135, 242)],
        point="The parts are known, so the whole is red + blue.", tell="“Parts known: add.”", ell="Frame: “There are ___ cars.”", tier2="Base 10 blocks.", watch="Subtracting. Response: “Is the unknown the whole?”"),
    _gd(intro="690 seats, 250 full.", steps=["Whole: 690. Part: 250.", "Subtract: 440."], tools=[BM(mode="partwhole", whole=690, parts=[250, "?"], answer=440), COL("-", 690, 250)],
        point="690 is the whole; full + empty make it, so empty = 690 − 250.", tell="“The whole is the biggest number.”", ell="Frame: “___ seats are empty.”", tier2="Count back in hundreds and tens.", watch="Writing 940 (adds). Response: “690 is all the seats.”"),
    _gd(intro="How many more stickers does Huda have?", steps=["2 bars lined up.", "560 − 340 = 220."], tools=[BM(mode="compare", bars=[{"label": "Huda", "value": 560}, {"label": "Noor", "value": 340}], diff="?", answer=220)],
        point="Huda's bar is longer; the extra piece is 560 − 340.", tell="“How many more: find the gap.”", ell="Frame: “Huda has ___ more.”", tier2="Count on from 340 to 560.", watch="Writing 900. Response: “The gap, not the total.”"),
    _gd(intro="304 seats, 178 people.", steps=["Whole: 304. Part: 178.", "Exchange: 3 hundreds → 2 hundreds, 9 tens, 14 ones.", "304 − 178 = 126."], tools=[BM(mode="partwhole", whole=304, parts=[178, "?"], answer=126), COL("-", 304, 178)],
        point="★★ 304 is the whole; empty seats are the other part. Exchange 1 hundred for 10 tens.", tell="“0 tens: exchange a hundred first.”", ell="Frame: “___ seats are empty.”", tier2="Base 10 blocks: exchange.", watch="Writing 274. Response: “4 − 8: exchange first.”"),
    _gd(intro="In this problem we subtract in columns: 837 − 659.", steps=["Line up hundreds, tens and ones.", "Ones: 7 − 9: exchange 1 ten. 17 − 9 = 8.", "Tens: 2 − 5: exchange 1 hundred. 12 − 5 = 7.", "Hundreds: 7 − 6 = 1. Answer 178."],
        tools=[COL("-", 837, 659)], point="★★ Assessment format: column subtraction with 2 exchanges; each exchange makes 1 of a place into 10 of the next place.", tell="“Start with the ones. Exchange when the top digit is smaller.”",
        ell="Frame: “I exchange 1 ten for 10 ones.”", tier2="Base 10 blocks on a place value mat; exchange for real.", watch="Writing 222 (takes the smaller digit from the bigger). Response: “7 − 9: can we? Exchange first.”"),
    _gd(intro="Khalid has 147 more than Ali.", steps=["Ali's bar: 386.", "Khalid's bar is longer by 147.", "Khalid = 386 + 147 = 533."], tools=[BM(mode="compare", bars=[{"label": "Khalid", "value": "?"}, {"label": "Ali", "value": 386}], diff=147, answer=533), COL("+", 386, 147)],
        point="★★ Khalid's bar is Ali's bar plus 147 more, so we add.", tell="“Who has more? Their bar is longer.”", ell="Frame: “Khalid has ___ marbles.”", tier2="Two cube towers.", watch="Subtracting (239). Response: “Khalid has MORE than Ali.”"),
    _gd(intro="450 pens, sold 128 and 135.", steps=["Step 1: 128 + 135 = 263 sold.", "Step 2: 450 − 263 = 187.", "Check: 187 + 263 = 450."], tools=[BM(mode="partwhole", whole=450, parts=[128, 135, "?"], answer=187), COL("+", 128, 135), COL("-", 450, 263)],
        point="★★★ Sold Monday + sold Tuesday is one part; the rest is left.", student="“187 pens are left.”", tell="“Add the sold pens first.”", ell="Frame: “First I ___. Then I ___.”", tier2="Do step 1, stop, then step 2.",
        watch="Writing 322 (one day only). Response: “Two days of sales.”", reveals="Plans a two-step solution."),
    _gd(intro="Huda says 703 − 348 = 455. Check by rounding.", steps=["703 → 700. 348 → 350.", "700 − 350 = 350.", "455 is not close: it does not make sense.", "703 − 348 = 355."],
        tools=[COL("-", 703, 348), {"k": "numberline", "from": 300, "to": 500, "step": 50, "marks": [355, 455]}], point="★★★ 700 − 350 = 350, so the answer must be near 350: 455 is too far.",
        student="“It does not make sense. It is about 350.”", tell="“Round, then compare.”", ell="Frame: “It does not make sense because ___.”", tier2="Round on a number line.",
        watch="Accepting 455. Response: “Is 455 close to 350?”", reveals="Uses rounding to judge an answer."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="425 books and 238 more.", steps=["Parts: 425 and 238.", "Add: 663."], tools=[BM(mode="partwhole", whole="?", parts=[425, 238], answer=663)],
        point="Both parts are known, so the whole is 425 + 238.", ell="Read the problem aloud once.", tier2="Base 10 blocks allowed.", watch="Writing 653 (no exchange). Note who does not exchange.", reveals="Adds with an exchange."),
    _gd(intro="760 people, 385 adults.", steps=["Whole: 760. Part: 385.", "Subtract: 375."], tools=[BM(mode="partwhole", whole=760, parts=[385, "?"], answer=375)],
        point="760 is the whole; adults and children are the parts.", ell="Read the problem aloud once.", tier2="Base 10 blocks allowed.", watch="Writing 1,145 (adds). Note it for tomorrow.", reveals="Chooses subtract from the bar."),
]): p["guide"] = g

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
S = lambda concrete, visual, say, ideas, tools: _gd(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
PV = lambda n: {"k": "pvchart", "digits": n}
_SUP = {
    "prereq": [
        S(["Make 345 with base 10 blocks.", "Add 2 hundred flats.", "Count: 5 hundreds, 4 tens, 5 ones."], ["Draw a place value chart.", "Write 345.", "Add 2 to the hundreds."],
          "“200 is 2 hundreds. Only the hundreds change.”", "Do 45 + 200 first.", [PV(345)]),
        S(["Make 600 with 6 hundred flats.", "Take away 2 flats.", "Exchange 1 flat for 10 tens. Take away 5 tens."], ["Draw a number line from 300 to 600.", "Jump back 200, then 50."],
          "“250 is 200 and 50. Take them one at a time.”", "Do 600 − 200 first.", [{"k": "numberline", "from": 300, "to": 600, "step": 50, "jumps": [[600, 400, "−200"], [400, 350, "−50"]]}]),
        S(["Make a tower of 3 tens and a tower of 4 tens.", "Put them together. Count in 10s: 70."], ["Draw a bar: 30 and 40.", "Draw the whole bar over both parts.", "Write 70."],
          "“The parts together make the whole.”", "Do 3 + 4 first, then 3 tens + 4 tens.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 40], "answer": 70}]),
    ],
    "ido": [
        S(["Make 268 and 245 with base 10 blocks.", "Push them together.", "Exchange 10 ones for 1 ten and 10 tens for 1 hundred.", "Count: 513."],
          ["Draw the bar: 268 and 245.", "Write ? over the whole.", "Add in columns."], "“The boys and the girls are the parts. All the children is the whole.”",
          "Act it out: 2 groups of children, then 1 big group.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [268, 245], "answer": 513}, PV(268)]),
        S(["Make 520 with base 10 blocks.", "Take away 185: exchange a ten and a hundred first.", "Count what is left: 335."],
          ["Draw the bar: 520 is the whole.", "Shade 185.", "The rest is ?: subtract."], "“520 is all the bottles. 185 go away. The rest are left.”",
          "Check: 335 + 185 = 520.", [{"k": "barmodel", "mode": "partwhole", "whole": 520, "parts": [185, "?"], "answer": 335}, PV(520)]),
        S(["Make a tower of 45 cubes (Amal) and 28 cubes (Sara): 1 cube is 10 pages.", "Stand them side by side.", "Count the extra cubes: 17, so 170."],
          ["Draw 2 bars lined up at the start.", "Mark the gap.", "450 − 280 = 170."], "“How many more? Look at the gap between the bars.”",
          "Count on from 280 to 450: 280 to 300 is 20, 300 to 450 is 150.", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], "diff": "?", "answer": 170},
                                                                              {"k": "numberline", "from": 280, "to": 450, "step": 10, "labels": [280, 300, 450], "jumps": [[280, 300, "+20"], [300, 450, "+150"]]}]),
    ],
    "wedo": [
        S(["Make 376 and 158 with base 10 blocks.", "Put them together.", "Exchange 10 ones and 10 tens.", "Count: 534."], ["Draw the bar: 376 and 158.", "Write ? over the whole.", "Add in columns."],
          "“The library had 376. 158 more come in. Both are parts.”", "Round first: 380 + 160 = 540, so the answer is near 540.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [376, 158], "answer": 534}, PV(376)]),
        S(["Make 800 with 8 hundred flats.", "Exchange 1 flat for 10 tens, 1 ten for 10 ones.", "Take away 345. Count: 455."], ["Draw the bar: 800 is the whole.", "Shade 345 brown.", "The rest is white: ?"],
          "“Brown and white chickens are the parts. 800 is the whole.”", "Count on from 345 to 800 on a number line.", [{"k": "barmodel", "mode": "partwhole", "whole": 800, "parts": [345, "?"], "answer": 455}, PV(800)]),
        S(["Cut 2 strips of paper: 1 cm for every 10 cm (62 and 39 long, about).", "Line them up at the start.", "Measure the extra piece."],
          ["Draw 2 bars lined up.", "Mark the gap.", "625 − 390 = 235."], "“The difference is how much longer the red rope is.”",
          "Count on from 390 to 625: 10 to 400, 225 to 625.", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 625}, {"label": "blue", "value": 390}], "diff": "?", "answer": 235},
                                                                 {"k": "numberline", "from": 390, "to": 625, "step": 5, "labels": [390, 400, 625], "jumps": [[390, 400, "+10"], [400, 625, "+225"]]}]),
        S(["Make 412 and 297 with base 10 blocks.", "Round: about 4 flats and 3 flats: about 700.", "Is 609 close to 700?"], ["Draw a number line from 400 to 800 in 100s.", "Mark 609 and 709.", "Which is near 700?"],
          "“Round to check. 400 + 300 = 700. The answer must be close to 700.”", "Find Omar's mistake in the tens: 1 + 9 = 10, exchange.",
          [{"k": "numberline", "from": 400, "to": 800, "step": 100, "marks": [609, 709]}, {"k": "column", "op": "+", "a": 412, "b": 297}]),
    ],
    "youdo": [
        S(["Make 135 and 242 with base 10 blocks.", "Put them together.", "Count: 377."], ["Draw the bar: 135 and 242.", "Write ? over the whole.", "Add."],
          "“Red cars and blue cars are the parts. Add.”", "No exchange here: add each place.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [135, 242], "answer": 377}, PV(135)]),
        S(["Make 690 with base 10 blocks.", "Take away 250.", "Count: 440."], ["Draw the bar: 690 is the whole.", "Shade 250 full.", "The rest is empty: ?"],
          "“Full seats and empty seats make all the seats.”", "Count back 200, then 50.", [{"k": "barmodel", "mode": "partwhole", "whole": 690, "parts": [250, "?"], "answer": 440}, PV(690)]),
        S(["Make a tower of 56 cubes and 34 cubes: 1 cube is 10 stickers.", "Line them up. Count the extra: 22, so 220."], ["Draw 2 bars lined up.", "Mark the gap.", "560 − 340 = 220."],
          "“How many more? Find the gap.”", "Count on from 340 to 560 in 10s.", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 560}, {"label": "Noor", "value": 340}], "diff": "?", "answer": 220}]),
        S(["Make 304 with base 10 blocks.", "Exchange 1 flat for 10 tens, then 1 ten for 10 ones.", "Take away 178. Count: 126."], ["Draw the bar: 304 is the whole.", "Shade 178.", "The rest is ?"],
          "“0 tens: exchange a hundred first.”", "Count on from 178 to 304: 2, 20, 104.", [{"k": "barmodel", "mode": "partwhole", "whole": 304, "parts": [178, "?"], "answer": 126}, PV(304)]),
        S(["Make 837 with base 10 blocks on a place value mat.", "Ones: 7 − 9? Exchange 1 ten.", "Tens: 2 − 5? Exchange 1 hundred.", "Take away 659. Count: 178."],
          ["Draw a place value chart.", "Cross out and exchange.", "Write each digit under its place."], "“Start with the ones. Exchange when the top digit is smaller.”",
          "Check: 178 + 659 = 837.", [{"k": "column", "op": "-", "a": 837, "b": 659}, PV(837)]),
        S(["Make a tower of 386 (Ali) with blocks.", "Make Khalid's: the same, then 147 more.", "Count Khalid's: 533."], ["Draw Ali's bar: 386.", "Draw Khalid's bar longer by 147.", "386 + 147 = 533."],
          "“Khalid has more. His bar is Ali's bar and 147 more.”", "Ask: “Who has more?” before choosing + or −.", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ali", "value": 386}], "diff": 147, "answer": 533}]),
        S(["Make 450 with base 10 blocks.", "Take away 128 (Monday).", "Take away 135 (Tuesday).", "Count: 187."], ["Draw the bar: 450 is the whole.", "Parts: 128, 135 and ?.", "Add the sold pens, then subtract."],
          "“Two days of selling. Both are parts of 450.”", "Do step 1, stop, check, then step 2.", [{"k": "barmodel", "mode": "partwhole", "whole": 450, "parts": [128, 135, "?"], "answer": 187}, {"k": "column", "op": "+", "a": 128, "b": 135}]),
        S(["Make 703 with base 10 blocks.", "Round: about 7 flats take away about 3 and a half flats.", "About 350. Is 455 close?"], ["Draw a number line from 300 to 500.", "Mark 350, 355 and 455.", "Which is near 350?"],
          "“Round to check. 700 − 350 = 350. The answer must be close to 350.”", "Check Huda's answer: 455 + 348 = 803, not 703.",
          [{"k": "numberline", "from": 300, "to": 500, "step": 50, "marks": [355, 455]}, {"k": "column", "op": "-", "a": 703, "b": 348}]),
    ],
    "exit": [
        S(["Make 425 and 238 with base 10 blocks.", "Put them together.", "Exchange 10 ones. Count: 663."], ["Draw the bar: 425 and 238.", "Add in columns."],
          "“Both are parts. Add.”", "Exit ticket: support only after the student tries alone.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [425, 238], "answer": 663}]),
        S(["Make 760 with base 10 blocks.", "Exchange, then take away 385.", "Count: 375."], ["Draw the bar: 760 is the whole.", "Shade 385 adults.", "The rest is children."],
          "“Adults and children are the parts. 760 is the whole.”", "Exit ticket: support only after the student tries alone.", [{"k": "barmodel", "mode": "partwhole", "whole": 760, "parts": [385, "?"], "answer": 375}]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we round to the nearest 10.", steps=["Find 74 on the number line.", "Is it nearer 70 or 80?", "Write 70."],
        point="74 is 4 away from 70 and 6 away from 80, so it rounds to 70.", ell="Frame: “74 rounds to ___.”", tier2="Number line 70 to 80 with every 1 marked.",
        watch="Writing 80 (rounds up). Response: “Count the jumps to 70 and to 80.”", tools=[{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}],
        support=dict(concrete=["Make 74: 7 tens and 4 ones.", "Is 4 ones nearer 0 or 10?"], visual=["Draw a number line from 70 to 80.", "Mark 74 and count to each end."],
                     say="“4 is less than 5, so we round down to 70.”", ideas="Round 72 and 78 too.", tools=[{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}])),
    _gd(intro="In this box we multiply by 8.", steps=["Read 7 × 8.", "Use 7 × 4 = 28.", "Double it: 56."],
        point="8 is double 4, so 7 × 8 is double 7 × 4.", ell="Frame: “7 × 8 = ___.”", tier2="Multiplication chart, 8s column.",
        watch="Writing 54 or 15. Response: “7 groups of 8. Double 28.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}],
        support=dict(concrete=["Make 7 rows of 8 counters.", "Count in 8s: 8, 16, 24 ... 56."], visual=["Draw an array: 7 rows of 8.", "Split each row into 4 and 4."],
                     say="“7 × 8 is 7 groups of 8.”", ideas="Start from 5 × 8 = 40, then add 2 more 8s.", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we estimate by rounding.", steps=["398 rounds to 400.", "205 rounds to 200.", "400 + 200 = 600."],
        point="Rounding gives friendly numbers, so we can add in our head and check answers.", ell="Frame: “398 + 205 is about ___.”", tier2="Number line 0 to 1,000 in 100s.",
        watch="Adding the numbers exactly (603). Response: “Estimate: round first.”", tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [398, 205]}],
        support=dict(concrete=["Make 398 with blocks: almost 4 flats.", "Make 205: about 2 flats.", "Count the flats: about 6 hundreds."], visual=["Draw a number line in 100s.", "Mark 398 and 205.", "Find the nearest 100 for each."],
                     say="“398 is close to 400. 205 is close to 200.”", ideas="Compare with the exact answer, 603: is it close?", tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [398, 205]}])),
    _gd(intro="In this box we find the rule.", steps=["2 → 8, 3 → 12.", "Each output is 4 times the input.", "4 × 4 = 16."],
        point="The same rule works for every input: multiply by 4.", ell="Frame: “The rule is ___. 4 makes ___.”", tier2="Multiplication chart, 4s column.",
        watch="Writing 16 by adding 4 to 12 only. Response: “Check the rule on 2 and 3 too.”", tools=[{"k": "ruletable", "rule": "× 4", "inputs": [2, 3, 4], "outputs": [8, 12, "?"]}],
        support=dict(concrete=["Make 2 groups of 4 counters: 8.", "Make 3 groups of 4: 12.", "Make 4 groups of 4: 16."], visual=["Draw the table.", "Draw an arrow × 4 from each input."],
                     say="“The rule does the same thing to every number.”", ideas="Try + 6: 2 + 6 = 8, but 3 + 6 = 9, not 12.", tools=[{"k": "ruletable", "rule": "× 4", "inputs": [2, 3, 4], "outputs": [8, 12, "?"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}, {"k": "zoomline", "n": 74, "from": 70, "to": 80, "showHalf": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 74}],
        [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "col": 8, "hit": [7, 8]}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [398, 205]}, {"k": "compare", "a": 398, "b": 205, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 398}],
        [{"k": "ruletable", "rule": "× 4", "inputs": [2, 3, 4], "outputs": [8, 12, "?"]}, {"k": "functionmachine", "input": 4, "rules": ["× 4"], "output": "?"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 345, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 345}, {"k": "arrowcards", "n": 345, "split": True}],
        [{"k": "numberline", "from": 300, "to": 600, "step": 50, "jumps": [[600, 400, "−200"], [400, 350, "−50"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 600, "parts": [250, "?"], "answer": 350}, {"k": "column", "op": "-", "a": 600, "b": 250, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 40], "answer": 70}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "ends", "jumps": [[0, 30, "+30"], [30, 70, "+40"]]}, {"k": "column", "op": "+", "a": 30, "b": 40, "mode": "steps"}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [268, 245], "answer": 513}, {"k": "barbuilder", "story": "A school has 268 boys and 245 girls. Find how many children there are.", "target": {"mode": "partwhole", "whole": "?", "parts": [268, 245], "answer": 513}}, {"k": "numberline", "from": 0, "to": 550, "step": 50, "labels": "ends", "jumps": [[0, 268, "+268"], [268, 513, "+245"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 520, "parts": [185, "?"], "answer": 335}, {"k": "barbuilder", "story": "A shop has 520 bottles of water. It sells 185. Find how many are left.", "target": {"mode": "partwhole", "whole": 520, "parts": [185, "?"], "answer": 335}}, {"k": "numberline", "from": 0, "to": 550, "step": 50, "labels": "ends", "jumps": [[0, 185, "+185"], [185, 520, "+335"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], "diff": "?", "answer": 170}, {"k": "barbuilder", "story": "Amal reads 450 pages. Sara reads 280 pages. Find how many more pages Amal reads.", "target": {"mode": "compare", "bars": [{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], "diff": "?", "answer": 170}}, {"k": "column", "op": "-", "a": 450, "b": 280}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [376, 158], "answer": 534}, {"k": "barbuilder", "story": "The library has 376 books. It gets 158 more. Find how many books it has now.", "target": {"mode": "partwhole", "whole": "?", "parts": [376, 158], "answer": 534}}, {"k": "numberline", "from": 0, "to": 550, "step": 50, "labels": "ends", "jumps": [[0, 376, "+376"], [376, 534, "+158"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 800, "parts": [345, "?"], "answer": 455}, {"k": "barbuilder", "story": "A farm has 800 chickens. 345 are brown. The rest are white. Find how many are white.", "target": {"mode": "partwhole", "whole": 800, "parts": [345, "?"], "answer": 455}}, {"k": "numberline", "from": 0, "to": 800, "step": 50, "labels": "ends", "jumps": [[0, 345, "+345"], [345, 800, "+455"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 625}, {"label": "blue", "value": 390}], "diff": "?", "answer": 235}, {"k": "barbuilder", "story": "A red rope is 625 cm long. A blue rope is 390 cm long. Find the difference.", "target": {"mode": "compare", "bars": [{"label": "red", "value": 625}, {"label": "blue", "value": 390}], "diff": "?", "answer": 235}}, {"k": "column", "op": "-", "a": 625, "b": 390}],
        [{"k": "base10", "a": 412, "b": 297, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 412, "b": 297}, {"k": "numberline", "from": 400, "to": 800, "step": 100, "marks": [609, 709]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [135, 242], "answer": 377}, {"k": "barbuilder", "story": "A parking lot has 135 red cars and 242 blue cars. Find how many cars there are.", "target": {"mode": "partwhole", "whole": "?", "parts": [135, 242], "answer": 377}}, {"k": "numberline", "from": 0, "to": 400, "step": 50, "labels": "ends", "jumps": [[0, 135, "+135"], [135, 377, "+242"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 690, "parts": [250, "?"], "answer": 440}, {"k": "barbuilder", "story": "A hall has 690 seats. 250 seats are full. Find how many are empty.", "target": {"mode": "partwhole", "whole": 690, "parts": [250, "?"], "answer": 440}}, {"k": "numberline", "from": 0, "to": 700, "step": 50, "labels": "ends", "jumps": [[0, 250, "+250"], [250, 690, "+440"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 560}, {"label": "Noor", "value": 340}], "diff": "?", "answer": 220}, {"k": "barbuilder", "story": "Huda has 560 stickers. Noor has 340. Find how many more Huda has.", "target": {"mode": "compare", "bars": [{"label": "Huda", "value": 560}, {"label": "Noor", "value": 340}], "diff": "?", "answer": 220}}, {"k": "column", "op": "-", "a": 560, "b": 340, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 304, "parts": [178, "?"], "answer": 126}, {"k": "barbuilder", "story": "A plane has 304 seats. 178 people sit down. Find how many seats are empty.", "target": {"mode": "partwhole", "whole": 304, "parts": [178, "?"], "answer": 126}}, {"k": "numberline", "from": 0, "to": 350, "step": 50, "labels": "ends", "jumps": [[0, 178, "+178"], [178, 304, "+126"]]}],
        [{"k": "base10", "a": 837, "b": 659, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 837, "b": 659}, {"k": "pvchart", "digits": 837}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ali", "value": 386}], "diff": 147, "answer": 533}, {"k": "barbuilder", "story": "Ali has 386 marbles. Khalid has 147 more than Ali. Find how many Khalid has.", "target": {"mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ali", "value": 386}], "diff": 147, "answer": 533}}, {"k": "column", "op": "+", "a": 386, "b": 147}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 450, "parts": [128, 135, "?"], "answer": 187}, {"k": "barbuilder", "story": "A shop has 450 pens. It sells 128 on Monday and 135 on Tuesday. Find how many are left.", "target": {"mode": "partwhole", "whole": 450, "parts": [128, 135, "?"], "answer": 187}}, {"k": "column", "op": "+", "a": 128, "b": 135}],
        [{"k": "base10", "a": 703, "b": 348, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 703, "b": 348}, {"k": "numberline", "from": 300, "to": 500, "step": 50, "marks": [355, 455]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [425, 238], "answer": 663}, {"k": "barbuilder", "story": "A school has 425 books. It buys 238 more. Find how many books it has now.", "target": {"mode": "partwhole", "whole": "?", "parts": [425, 238], "answer": 663}}, {"k": "numberline", "from": 0, "to": 700, "step": 50, "labels": "ends", "jumps": [[0, 425, "+425"], [425, 663, "+238"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 760, "parts": [385, "?"], "answer": 375}, {"k": "barbuilder", "story": "760 people are at a show. 385 are adults. Find how many are children.", "target": {"mode": "partwhole", "whole": 760, "parts": [385, "?"], "answer": 375}}, {"k": "numberline", "from": 0, "to": 800, "step": 50, "labels": "ends", "jumps": [[0, 385, "+385"], [385, 760, "+375"]]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}),
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "base10", "a": 398, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [398, 205]}),
        ({"k": "ruletable", "rule": "× 4", "inputs": [2, 3, 4], "outputs": [8, 12, "?"]}, {"k": "ruletable", "rule": "× 4", "inputs": [2, 3, 4], "outputs": [8, 12, "?"]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 345, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 345}),
        ({"k": "base10", "a": 600, "b": 250, "op": "-", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 300, "to": 600, "step": 50, "jumps": [[600, 400, "−200"], [400, 350, "−50"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 40], "answer": 70}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 40], "answer": 70}),
    ],
    "ido": [
        ({"k": "base10", "a": 268, "b": 245, "op": "+", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [268, 245], "answer": 513}),
        ({"k": "base10", "a": 520, "b": 185, "op": "-", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 520, "parts": [185, "?"], "answer": 335}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], "diff": "?", "answer": 170}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Amal", "value": 450}, {"label": "Sara", "value": 280}], "diff": "?", "answer": 170}),
    ],
    "wedo": [
        ({"k": "base10", "a": 376, "b": 158, "op": "+", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [376, 158], "answer": 534}),
        ({"k": "base10", "a": 800, "b": 345, "op": "-", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 800, "parts": [345, "?"], "answer": 455}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 625}, {"label": "blue", "value": 390}], "diff": "?", "answer": 235}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 625}, {"label": "blue", "value": 390}], "diff": "?", "answer": 235}),
        ({"k": "base10", "a": 412, "b": 297, "op": "+", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 400, "to": 800, "step": 100, "marks": [609, 709]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 135, "b": 242, "op": "+", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [135, 242], "answer": 377}),
        ({"k": "base10", "a": 690, "b": 250, "op": "-", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 690, "parts": [250, "?"], "answer": 440}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 560}, {"label": "Noor", "value": 340}], "diff": "?", "answer": 220}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 560}, {"label": "Noor", "value": 340}], "diff": "?", "answer": 220}),
        ({"k": "base10", "a": 304, "b": 178, "op": "-", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 304, "parts": [178, "?"], "answer": 126}),
        ({"k": "base10", "a": 837, "b": 659, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 837}),
        ({"k": "base10", "a": 386, "b": 147, "op": "+", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Khalid", "value": "?"}, {"label": "Ali", "value": 386}], "diff": 147, "answer": 533}),
        ({"k": "base10", "a": 128, "b": 135, "op": "+", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 450, "parts": [128, 135, "?"], "answer": 187}),
        ({"k": "base10", "a": 703, "b": 348, "op": "-", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 300, "to": 500, "step": 50, "marks": [355, 455]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [425, 238], "answer": 663}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [425, 238], "answer": 663}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 760, "parts": [385, "?"], "answer": 375}, {"k": "barmodel", "mode": "partwhole", "whole": 760, "parts": [385, "?"], "answer": 375}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve, the same as G2. The one-step stories get
# their lines from the automatic pass (lessons.py, defs/_wordprob.auto); M12 for missing numbers ----------
import defs._wordprob as WP  # noqa: E402
_g = "g3"
WP.rcdws(L, {"youdo": [None, None, ("Compare", "560 − 340 = ? · ? = 220")]}, {
    ("youdo", 6): dict(steps=WP.two(_g, "450, 128 and 135", "Put together", "128 + 135 = 263", "Take away", "450 − 263 = 187",
                                    "Point to 263 in both bars.")),
}, g=_g)
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>? on the whole: add.<br>? on a part: subtract.")
WP.vpics(L)
