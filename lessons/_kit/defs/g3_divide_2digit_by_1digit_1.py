"""G3 · Divide a 2-digit number by a 1-digit number (1). Support block lesson (G3 W12).
Sources: WRM Y4 Spring Block 1 (Multiplication and division B) Step 11 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb08.py): a
Tens | Ones chart with one row per group (share the tens, then the ones), the counters still to share on the left,
and a part-whole model with a "÷" arrow from each part. No formal short division yet (WRM: informal jottings only)."""
import svg
from lessons import BOX, SBOX, choices, yes_no, coins_svg, _gd
from defs._yb08 import share, pwd, row, col, frame, big
from defs._w09_g3g4 import fbars, R, C1, C2

PVC = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
SH = lambda t, g, e: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": e}
EQ = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}

L = dict(
    id="G3_Divide_2digit_by_1digit_1", warm_h=30, check_h=48,
    tools=["pvchart", "partwhole", "counters", "multchart", "barmodel"],
    grade="Grade 3",
    title="Divide a 2-digit number by a 1-digit number (1)",
    ican="I can divide a 2-digit number by sharing the tens, then the ones.",
    ccss="3.OA.B.5, 4.NBT.B.6",
    wrm="WRM Year 4 · Spring Block 1 · Step 11",
    student_intro="In this lesson we will divide a 2-digit number. We share the tens first, then the ones.",
    warm4=[
        dict(q='<p class="big">46 + 38 =</p>', a="84", slide="46 + 38 = ___", strand="Add and subtract", when="fluency", calc=True),
        dict(q=f'Write the number.<div class="vis">{svg.base10_hto(3, 4, 2, s=8)}</div><p class="frame">{BOX}</p>', a="342",
             slide="Write the number: 3 hundreds, 4 tens, 2 ones.", strand="Place value", when="last week"),
        dict(q='<p class="big">1/5 + 2/5 =</p>', a="3/5", slide="1/5 + 2/5 = ___", strand="Fractions", when="last month", calc=True),
        dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 10, 10], grade="Grade 3")}</div><p class="frame">{BOX} dh</p>', a="95 dh",
             slide="Find the total: 50 dh, 25 dh, 10 dh and 10 dh.", strand="Money", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete the part-whole model.<div class="vis">{svg.part_whole(84, [80, None], r=34)}</div>', a="4", slide="84 = 80 + ___"),
        dict(q='<p class="big">80 ÷ 4 =</p>', a="20", slide="80 ÷ 4 = ___", calc=True),
        dict(q=f'Write how many ones make 1 ten.<div class="vis">{svg.pv_counters(0, 1, 0, r=34)}</div><p class="frame">{BOX} ones</p>', a="10",
             slide="1 ten = ___ ones"),
    ],
    intro=dict(
        vocab=[("divide", "share equally into groups"), ("exchange", "swap 1 ten for 10 ones"), ("partition", "split a number into parts: 39 = 30 + 9")],
        svg=row(share(3, 1, 3, cw=130, r=17), pwd(39, [30, 9], 3, res=("10", "3"), ans="13", r=34, gap=50), gap=40),
        rule="Share the tens first. Then share the ones. If a ten is left over, exchange it for 10 ones.",
        stem="___ tens ÷ ___ = ___ tens each. ___ ones ÷ ___ = ___ ones each.",
    ),
    ido=[
        dict(wide=True, prompt="Find 84 ÷ 4. Share the tens. Then share the ones.",
             svg=row(share(4, 2, 1, cw=140, r=17), pwd(84, [80, 4], 4, r=34, gap=50), gap=40),
             a="20 + 1 = 21. 84 ÷ 4 = 21",
             notes="SAY: 'One row for each group: 4 rows.' Share the 8 tens: 2 tens in each row. Share the 4 ones: 1 one in each row. 'One row is 2 tens and 1 one: 21.' Then the part-whole: 80 ÷ 4 = 20, 4 ÷ 4 = 1, 20 + 1 = 21."),
        dict(wide=True, prompt="Find 96 ÷ 4. A ten is left over. Exchange it.",
             svg=row(share(4, 2, 4, cw=140, r=17), pwd(96, [80, 16], 4, r=34, gap=50), gap=40),
             a="20 + 4 = 24. 96 ÷ 4 = 24",
             notes="Share 9 tens into 4 rows: 2 tens each, 1 ten left. SAY: 'A ten is left over. Exchange it for 10 ones.' Now 16 ones: 4 in each row. 'One row is 2 tens and 4 ones: 24.' Part-whole: 96 = 80 + 16."),
        dict(wide=True, prompt="Find 51 ÷ 3. Two tens are left over. Exchange them.",
             svg=row(share(3, 1, 7, cw=150, r=16), pwd(51, [30, 21], 3, r=34, gap=50), gap=40),
             a="10 + 7 = 17. 51 ÷ 3 = 17",
             notes="Share 5 tens into 3 rows: 1 ten each, 2 tens left. SAY: 'Exchange 2 tens for 20 ones.' 20 + 1 = 21 ones: 7 in each row. 'One row is 1 ten and 7 ones: 17.' Part-whole: 51 = 30 + 21."),
    ],
    wedo=[
        dict(prompt="Share 66 into 3 rows. Draw the counters.", svg=share(3, 0, 0, blank=True, pile=(6, 6), cw=120, r=15),
             work=frame(f'66 ÷ 3 = {BOX}'), a="22: 2 tens and 2 ones in each row",
             notes="Partners deal the tens: 1 to each row, then again. Then the ones the same way. ASK: 'How many in one row?' (2 tens and 2 ones.) 'So 66 ÷ 3 = 22.'"),
        dict(prompt="Ali says, “I cannot do 52 ÷ 4. I have counters left over.” Do you agree?",
             svg=share(4, 1, 0, pile=(1, 2), cw=110, r=15),
             work=choices(["Agree", "Disagree"]) + frame(f'52 ÷ 4 = {BOX}'), a="Disagree. Exchange the ten for 10 ones: 12 ones, 3 in each row. 52 ÷ 4 = 13.",
             notes="ASK: 'What is left?' (1 ten and 2 ones.) SAY: 'Exchange the ten for 10 ones. Now 12 ones.' Share: 3 in each row. One row: 1 ten and 3 ones, 13."),
        dict(prompt="Talal breaks apart 57 into 30 and 27 to divide by 3. Complete.", svg=pwd(57, [30, 27], 3),
             a="10 + 9 = 19. 57 ÷ 3 = 19",
             notes="ASK: 'Why 30 and 27, not 50 and 7?' (30 and 27 are both in the 3 times table.) 30 ÷ 3 = 10, 27 ÷ 3 = 9, 10 + 9 = 19."),
        dict(prompt="Amir breaks apart 68 into 60 and 8 to divide by 4. Complete.", svg=pwd(68, [60, 8], 4),
             a="15 + 2 = 17. 68 ÷ 4 = 17",
             notes="60 ÷ 4: 6 tens into 4 rows, 1 ten each, 2 tens left, exchange: 20 ones, 5 each. So 15. 8 ÷ 4 = 2. 15 + 2 = 17. Partners check: 4 × 17 = 68."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete. Find 86 ÷ 2.", svg=pwd(86, [80, 6], 2), a="40 + 3 = 43"),
        dict(stars=1, prompt="Read one row. Find 48 ÷ 4.", svg=share(4, 1, 2, cw=120, r=16, ring=0), work=frame(f'48 ÷ 4 = {BOX}'), a="12"),
        dict(stars=1, prompt="Break apart 69. Then divide by 3.", svg=pwd(69, [None, None], 3), a="60 and 9. 20 + 3 = 23"),
        dict(stars=2, prompt="Complete. Find 72 ÷ 3.", svg=pwd(72, [60, 12], 3), a="20 + 4 = 24"),
        dict(stars=2, prompt="Share 92 into 4 rows. Draw the counters.", svg=share(4, 0, 0, blank=True, pile=(9, 2), cw=110, r=14),
             work=frame(f'92 ÷ 4 = {BOX}'), a="23: 2 tens and 3 ones in each row (exchange 1 ten for 10 ones)"),
        dict(stars=2, prompt="Khadija has 84 beads. Khadija shares them equally between 6 friends. How many beads does each friend get?",
             svg=pwd(84, [None, None], 6), work=frame(f'{BOX} beads'), a="14 beads (60 and 24: 10 + 4)"),
        dict(stars=3, prompt="Write &lt;, &gt; or =.", work=frame(f'90 ÷ 6 = {BOX}') + frame(f'64 ÷ 4 = {BOX}') + big('90 ÷ 6 ◯ 64 ÷ 4'), a="15 and 16. 15 < 16, so 90 ÷ 6 < 64 ÷ 4."),
        dict(stars=3, prompt="Which way to break apart makes 78 ÷ 6 easier? Circle it.", work=choices(["70 and 8", "60 and 18"]) + frame(f'78 ÷ 6 = {BOX}'),
             a="60 and 18 (both in the 6 times table). 10 + 3 = 13"),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 63. Then divide by 3.", svg=pwd(63, [None, None], 3), a="60 and 3. 20 + 1 = 21"),
        dict(wide=True, prompt="Complete. Find 54 ÷ 3.", svg=pwd(54, [30, 24], 3), a="10 + 8 = 18"),
    ],
)

# ---------- Guide D (Y4 Spr B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 11 · Divide a 2-digit number by a 1-digit number (1)"
L["guide_url"] = "https://drive.google.com/file/d/1otyjyk6ilGtW3yp4N46gioyGow59u-rO/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We divide a 2-digit number by sharing the tens, then the ones, equally into one row per group; a ten that is left over is exchanged for 10 ones: “Share the tens, share the ones. A ten is left over, so I exchange it for 10 ones.”</p>
<div class="dnm"><b>Do not miss:</b> tens first, then ones. A leftover ten does not mean “I can't”: exchange it. One row is one group: read one row for the answer.</div>
<h4>Key model</h4><p>Place value counters shared into a Tens | Ones chart (one row per group), next to a part-whole model with ÷ on each part.</p>
<h4>Avoid</h4><p>Short division notation. It is a later step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add and subtract (fluency), place value (last week), fractions (last month), money (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Break apart: 84 = 80 + 4.</li><li>Divide a multiple of 10: 80 ÷ 4 = 20.</li><li>1 ten = 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 ten = 10 ones is not secure, the leftover-ten problems (52 ÷ 4, 96 ÷ 4) will stall. Run the instructional assistant pre-teach: swap 1 ten counter for 10 ones with real counters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divide</b> = share equally into groups</li><li><b>exchange</b> = swap 1 ten for 10 ones</li><li><b>break apart</b> = split a number into parts</li></ul>
<h4>Teacher words</h4><ul><li>“One row for each group. Share the tens equally.”</li><li>“Now share the ones. How many in one row?”</li><li>“A ten is left over. Exchange it for 10 ones.”</li></ul>
<h4>Routine</h4><p>Read it, share it (tens, then ones), exchange if needed, read one row, check with ×.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>84 ÷ 4: no exchange. Share tens, share ones, read one row: 21.</li><li>96 ÷ 4: 1 ten left. Exchange it: 16 ones. 24.</li><li>51 ÷ 3: 2 tens left. Exchange: 21 ones. 17.</li></ol>
<h4>Watch for</h4><ul><li><b>Dividing the tens as ones</b> (96 ÷ 3 as 9 ÷ 3 = 3): “9 tens ÷ 3 = 3 tens. That is 30.”</li><li><b>Unequal rows:</b> deal one to each row, around and around.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A deals the tens and ones, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Ali (52 ÷ 4, “I can't”):</b> “Exchange the ten for 10 ones, then share.”</li><li><b>50 and 7 for ÷ 3:</b> “Which parts are in the 3 times table?”</li></ul>
<h4>If stuck</h4><p>No-exchange first (66 ÷ 3). Forced choice: “Does the ten share equally? Yes or no?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and a Tens | Ones chart on the tables; multiplication chart on show.</p>
<h4>Skip if overloaded</h4><p>Protect: share tens, share ones, exchange a leftover ten. Leave the ★★★ compare and choose-a-partition problems until the counters method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>63 ÷ 3 = 21. Shows: breaks apart and divides each part (no exchange).</li><li>54 ÷ 3 = 18. Shows: divides a way to break apart that needs an exchange.</li></ul>
<h4>Show call</h4><p>“Ali says 75 ÷ 5 cannot be done: 2 tens are left over.” “What should Ali do?” (Exchange: 25 ones, 5 each, 15.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ tens ÷ ___ = ___ tens each.” “A ten is left, so I exchange it for 10 ones.”</p><h4>Support</h4><p>Place value counters, a Tens | Ones chart and a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10 blocks, fraction strips and play dirham coins.")
L["learn_guide"] = _gd(intro="In this lesson we will divide a 2-digit number. We share the tens first, then the ones.",
    point="Dividing is sharing equally. One row of the chart is one group, so one row shows the answer. Tens are shared first because they are the biggest part.",
    ell="Pre-teach 3 words: divide, exchange, break apart. Gesture: deal cards for “share equally”, swap hands for “exchange”.",
    student="“___ tens ÷ ___ = ___ tens each. ___ ones ÷ ___ = ___ ones each.” Rehearse: choral, partner, alone.",
    tier2="Deal real place value counters into rows before any picture. Keep the chart and the part-whole model side by side.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we break apart 84 into tens and ones.",
        steps=["Read the whole: 84.", "One part is 80: 8 tens.", "The other part is the ones: 4."],
        tools=[PW(84, [80, "?"]), PVC(84)],
        point="84 is 8 tens and 4 ones: 80 + 4.", say="“84 is 80 and how many more?”",
        ell="Frame: “84 is 80 and ___.”", tier2="Build 84 with 8 ten counters and 4 ones.",
        watch="Writing 8. Response: “The part is ones. 84 has 4 ones.”"),
    _gd(intro="In this problem we divide 80 by 4.",
        steps=["Say 80 as 8 tens.", "8 tens ÷ 4 = 2 tens.", "2 tens is 20."],
        tools=[PVC(80), {"k": "multchart", "col": 4}],
        point="Use the fact 8 ÷ 4 = 2: 8 tens ÷ 4 = 2 tens = 20.", say="“8 ÷ 4 is 2. So 8 tens ÷ 4 is…?”",
        ell="Frame: “8 tens ÷ 4 = ___ tens.”", tier2="Share 8 ten counters into 4 rows.",
        watch="Writing 2. Response: “2 what? 2 tens. Write 20.”",
        stuck="Gate: if dividing tens is not secure, share real ten counters before the lesson."),
    _gd(intro="In this problem we exchange 1 ten for ones.",
        steps=["Look at the ten counter.", "A ten is 10 ones.", "Write 10."],
        tools=[PVC(10), {"k": "tenframe", "count": 10}],
        point="1 ten = 10 ones. This is the exchange we need today.", say="“How many ones make 1 ten?”",
        ell="Gesture: swap one hand for ten fingers. Chorus: “1 ten = 10 ones.”", tier2="Swap a real ten counter for 10 one counters.",
        watch="Writing 1. Response: “Count the ones in a ten frame: 10.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we share 84 into 4 equal groups.",
        steps=["Draw 4 rows: 1 row for each group.", "Share the 8 tens: 2 tens in each row.", "Share the 4 ones: 1 one in each row.", "Read one row: 21."],
        tools=[PVC(84), PW(84, [80, 4]), SH(84, 4, 21)],
        point="One row is one group, so one row is the answer. 2 tens and 1 one is 21.", say="“Share the tens. Now share the ones. How many in one row?”",
        student="“8 tens ÷ 4 = 2 tens each. 4 ones ÷ 4 = 1 one each.”",
        ell="Point to one row as you say “one group”.", tier2="Deal real counters, one to each row, around and around.",
        watch="Sharing the ones first. Response: “Start with the tens.”"),
    _gd(intro="In this problem we share 96 into 4 groups. A ten is left over.",
        steps=["Share the 9 tens: 2 tens in each row.", "1 ten is left. Exchange it for 10 ones.", "Now 16 ones. Share them: 4 in each row.", "Read one row: 24."],
        tools=[PVC(96), PW(96, [80, 16]), SH(96, 4, 24)],
        point="A leftover ten is 10 ones, so it can still be shared. 96 = 80 + 16, and both parts divide by 4.", say="“A ten is left over. Exchange it for 10 ones.”",
        student="“A ten is left, so I exchange it for 10 ones.”",
        ell="Gesture: swap. Chorus: “exchange it for 10 ones.”", tier2="Physically swap the ten counter for 10 ones before sharing.",
        watch="Stopping with 1 ten left. Response: “Can we share 10 ones? Exchange it.”"),
    _gd(intro="In this problem we share 51 into 3 groups. Two tens are left over.",
        steps=["Share the 5 tens: 1 ten in each row.", "2 tens are left. Exchange them for 20 ones.", "20 + 1 = 21 ones. Share them: 7 in each row.", "Read one row: 17."],
        tools=[PVC(51), PW(51, [30, 21]), SH(51, 3, 17)],
        point="More than one ten can be left. Exchange all of them: 51 = 30 + 21.", say="“How many tens are left? Exchange them.”",
        student="“2 tens are left, so I exchange them for 20 ones.”",
        ell="Frame: “___ tens are left, so I exchange them for ___ ones.”", tier2="Count the exchanged ones aloud: 10, 20, then the 1 more.",
        watch="Forgetting the 1 one already there (20 ones, not 21). Response: “Add the ones you had: 20 + 1.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we share 66 into 3 rows.",
        steps=["Draw 3 rows.", "Share the 6 tens: 2 in each row.", "Share the 6 ones: 2 in each row.", "Read one row: 22."],
        tools=[PVC(66), EQ(3, 22)],
        point="No exchange: tens and ones both share equally.", say="“How many tens in each row? How many ones?”", student="“One group has 2 tens and 2 ones, so 22.”",
        ell="Partners say the stem together.", tier2="Deal real counters onto a paper chart.",
        watch="Unequal rows. Response: “Every row the same. Deal one at a time.”"),
    _gd(intro="In this problem we check Ali. Ali says 52 ÷ 4 cannot be done.",
        steps=["Each row has 1 ten. 1 ten and 2 ones are left.", "Exchange the ten for 10 ones: 12 ones.", "Share 12 ones: 3 in each row.", "One row: 13. Circle Disagree."],
        tools=[PVC(52), PW(52, [40, 12]), SH(52, 4, 13)],
        point="A leftover ten is not the end: exchange it, then share.", say="“What should Ali do with the ten?”", student="“I disagree. Exchange the ten. 52 ÷ 4 = 13.”",
        ell="Thumbs up or down first. Frame: “I disagree because ___.”", tier2="Swap the ten for 10 real ones and share.",
        watch="Agreeing with Ali. Response: “Can 10 ones be shared? Try it.”"),
    _gd(intro="In this problem we divide 57 by 3 with a part-whole model.",
        steps=["57 = 30 + 27.", "30 ÷ 3 = 10.", "27 ÷ 3 = 9.", "10 + 9 = 19."],
        tools=[PW(57, [30, 27]), {"k": "multchart", "col": 3}],
        point="Choose parts that are in the 3 times table. 50 and 7 do not divide by 3, 30 and 27 do.", say="“Why 30 and 27?”", student="“I break apart 57 into 30 and 27 to divide by 3.”",
        ell="Frame: “I break apart ___ into ___ and ___.”", tier2="Read down the 3s column of the chart to find 27.",
        watch="Adding wrong (10 + 9 = 109). Response: “Add the two answers: 10 + 9.”"),
    _gd(intro="In this problem we finish Amir's work: 68 ÷ 4.",
        steps=["68 = 60 + 8.", "60 ÷ 4 = 15.", "8 ÷ 4 = 2.", "15 + 2 = 17."],
        tools=[PW(68, [60, 8]), PVC(60), {"k": "multchart", "col": 4}],
        point="60 ÷ 4 needs an exchange inside: 6 tens, 4 shared, 2 tens become 20 ones, 5 each.", say="“How did Amir get 15?”", student="“60 ÷ 4 = 15 and 8 ÷ 4 = 2, so 17.”",
        ell="Partners explain Amir's 15 with counters.", tier2="Share 6 ten counters into 4 rows, exchange the 2 left.",
        watch="Writing 60 ÷ 4 = 14. Response: “Check: 4 × 15 = 60.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we divide 86 by 2.",
        steps=["80 ÷ 2 = 40.", "6 ÷ 2 = 3.", "40 + 3 = 43."],
        tools=[PW(86, [80, 6]), PVC(86)],
        point="Divide each part. Then add the answers.",
        tell="“Divide the tens part. Then divide the ones part.”", ell="Frame: “8 tens ÷ 2 = ___ tens.”",
        tier2="Share 8 ten counters into 2 rows.", watch="Writing 4 for 80 ÷ 2. Response: “8 tens ÷ 2 = 4 tens = 40.”"),
    _gd(intro="In this problem we read one row to find 48 ÷ 4.",
        steps=["Look at the ringed row.", "Count the tens: 1 ten.", "Count the ones: 2 ones.", "Write 12."],
        tools=[PVC(48), EQ(4, 12)],
        point="One row is one group, so one row is the answer.",
        tell="“Read just one row.”", ell="Frame: “One group has ___ ten and ___ ones.”",
        tier2="Cover all but the ringed row.", watch="Writing 48. Response: “That is all the rows. Read one row.”"),
    _gd(intro="In this problem we break apart 69, then divide by 3.",
        steps=["Break apart 69: 60 and 9.", "60 ÷ 3 = 20.", "9 ÷ 3 = 3.", "20 + 3 = 23."],
        tools=[PW(69, [60, 9]), PVC(69)],
        point="Tens and ones both divide by 3, so tens and ones is a good way to break apart.",
        tell="“Write the parts first: tens and ones.”", ell="Frame: “69 is ___ and ___.”",
        tier2="Build 69 with counters and split tens from ones.", watch="Writing 6 and 9. Response: “6 tens is 60.”"),
    _gd(intro="In this problem we divide 72 by 3. The parts are 60 and 12.",
        steps=["60 ÷ 3 = 20.", "12 ÷ 3 = 4.", "20 + 4 = 24."],
        tools=[PW(72, [60, 12]), PVC(72)],
        point="★★ 72 = 60 + 12 because 70 does not share into 3 equally: 1 ten was exchanged.",
        tell="“Look: 12 ones. A ten was exchanged.”", ell="Frame: “12 ones ÷ 3 = ___ ones.”",
        tier2="Share 7 ten counters into 3 rows; exchange the 1 left.", watch="Breaking apart 70 + 2. Response: “Does 70 share into 3 equally?”"),
    _gd(intro="In this problem we share 92 into 4 rows.",
        steps=["Share the 9 tens: 2 in each row.", "Exchange the 1 ten left: 12 ones.", "Share 12 ones: 3 in each row.", "Read one row: 23."],
        tools=[PVC(92), SH(92, 4, 23)],
        point="★★ Exchange the leftover ten, then share the ones.",
        tell="“Look out: 1 ten is left. Exchange it.”", ell="Frame: “A ten is left, so I exchange it for 10 ones.”",
        tier2="Use real counters on the chart first, then draw.", watch="Answer 22 r 1 ten. Response: “Exchange the ten for 10 ones.”"),
    _gd(intro="In this problem Khadija shares 84 beads between 6 friends.",
        steps=["Divide: 84 ÷ 6.", "Break apart 84: 60 and 24.", "60 ÷ 6 = 10. 24 ÷ 6 = 4.", "10 + 4 = 14 beads."],
        tools=[SH(84, 6, 14), PW(84, [60, 24]), {"k": "multchart", "col": 6}],
        point="★★ Share equally means divide. Choose parts in the 6 times table.",
        tell="“Share equally: that means divide.”", ell="Pre-teach “equally” (the same for each). Frame: “Each friend gets ___ beads.”",
        tier2="Give the parts 60 and 24.", watch="Breaking apart 80 + 4. Response: “Does 80 divide by 6?”"),
    _gd(intro="In this problem we compare two divisions.",
        steps=["Work out 90 ÷ 6 = 15.", "Work out 64 ÷ 4 = 16.", "Compare: 15 is less than 16.", "Write <."],
        tools=[PW(90, [60, 30]), PW(64, [40, 24])],
        point="★★★ Work out both sides, then compare the answers.", student="“15 is less than 16, so 90 ÷ 6 is less.”",
        tell="“Work out both sides first.”", ell="Frame: “___ is greater than ___.”",
        tier2="Give a multiplication chart.", watch="Choosing > because 90 > 64. Response: “Compare the answers, not the first numbers.”",
        reveals="Divides fluently and compares."),
    _gd(intro="In this problem we choose a good way to break apart for 78 ÷ 6.",
        steps=["Check 70 and 8: does 70 divide by 6? No.", "Check 60 and 18: both are in the 6 times table.", "60 ÷ 6 = 10. 18 ÷ 6 = 3.", "10 + 3 = 13."],
        tools=[PW(78, [60, 18]), {"k": "multchart", "col": 6}],
        point="★★★ The best way to break apart uses multiples of the divisor.", student="“60 and 18, because both divide by 6.”",
        tell="“Look for numbers in the 6 times table.”", ell="Frame: “I choose ___ because ___.”",
        tier2="Read down the 6s column on the chart.", watch="Circling 70 and 8. Response: “Is 70 in the 6 times table?”",
        reveals="Breaking apart in different ways."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we break apart 63, then divide by 3.",
        steps=["60 and 3.", "60 ÷ 3 = 20. 3 ÷ 3 = 1.", "20 + 1 = 21."],
        tools=[PW(63, [60, 3]), PVC(63)],
        point="Break apart and divide each part (no exchange).", ell="Read the prompt aloud once.",
        tier2="Counters allowed; no adult prompting.", watch="Writing 2 + 1 = 3. Response: note who loses the tens.",
        reveals="Shares tens and ones without an exchange."),
    _gd(intro="In this problem we divide 54 by 3. The parts are 30 and 24.",
        steps=["30 ÷ 3 = 10.", "24 ÷ 3 = 8.", "10 + 8 = 18."],
        tools=[PW(54, [30, 24]), PVC(54)],
        point="Divide parts that came from an exchange.", ell="Read the prompt aloud once.",
        tier2="Counters allowed; no adult prompting.", watch="Writing 10 + 8 = 108. Note who joins the digits.",
        reveals="Uses parts from an exchange (24 ones)."),
]): p["guide"] = g


# ---------- 26 Nov: Visual / concrete support card on every problem, warm-up guides with tools ----------
def S(concrete, visual, say, ideas, *tools):
    return dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=list(tools))


SUP = {
    "prereq": [
        S(["Build 84 with 8 ten counters and 4 one counters.", "Move the tens to one side: 80.", "Count the ones left: 4."],
          ["Draw 8 sticks and 4 dots.", "Ring the sticks: 80. Ring the dots: 4."],
          "“84 is 8 tens and 4 ones. The parts are 80 and 4.”", "Try 64 = 60 + ___ first.", PW(84, [80, "?"]), PVC(84)),
        S(["Put 8 ten counters on the table.", "Share them into 4 rows, one at a time.", "Each row has 2 tens: 20."],
          ["Draw 4 circles.", "Draw 8 tens, one in each circle in turn.", "2 tens in each: 20."],
          "“8 ÷ 4 = 2, so 8 tens ÷ 4 = 2 tens. 2 tens is 20.”", "Try 8 ÷ 4 with one counters first.", PVC(80), EQ(4, 20)),
        S(["Put 1 ten rod next to 10 one cubes.", "Line them up: the same length.", "Swap the rod for the 10 cubes."],
          ["Draw a ten frame.", "Fill it: 10 dots.", "A full ten frame is 1 ten."],
          "“1 ten is the same as 10 ones. We can swap them.”", "Count the cubes in a rod with a partner.", {"k": "tenframe", "count": 10}, PVC(10)),
    ],
    "ido": [
        S(["Build 84 with 8 tens and 4 ones.", "Make 4 rows. Deal the tens, one at a time.", "Deal the ones.", "Count one row: 21."],
          ["Draw a Tens | Ones chart with 4 rows.", "Draw 2 tens and 1 one in each row.", "Read one row: 21."],
          "“Share the tens first. Then share the ones. One row is one group.”", "Try 44 ÷ 4 first.", PVC(84), EQ(4, 21)),
        S(["Build 96. Deal the 9 tens into 4 rows: 1 ten is left.", "Swap that ten for 10 ones: 16 ones.", "Deal the 16 ones: 4 each.", "Count one row: 24."],
          ["Draw the chart with 4 rows.", "Cross out the left ten. Draw 10 ones.", "Share 16 ones."],
          "“A ten that is left is 10 ones. 10 ones can be shared.”", "Try 48 ÷ 4 (no exchange) first.", PVC(96), PW(96, [80, 16])),
        S(["Build 51. Deal 5 tens into 3 rows: 2 tens left.", "Swap 2 tens for 20 ones. Now 21 ones.", "Deal the 21 ones: 7 each.", "One row: 17."],
          ["Draw the part-whole: 51 = 30 + 21.", "30 ÷ 3 = 10, 21 ÷ 3 = 7.", "10 + 7 = 17."],
          "“2 tens are left. We exchange both of them.”", "Try 33 ÷ 3 first.", PVC(51), PW(51, [30, 21])),
    ],
    "wedo": [
        S(["Build 66.", "Deal the 6 tens into 3 rows.", "Deal the 6 ones.", "One row: 22."],
          ["Draw 2 tens and 2 ones in each row.", "Check: 3 rows of 22 is 66."],
          "“Each row is the same. One row is the answer.”", "Partner A deals, partner B checks the rows are equal.", PVC(66), EQ(3, 22)),
        S(["Build 52. Deal 4 tens: 1 ten and 2 ones left.", "Swap the ten for 10 ones: 12 ones.", "Deal 12 ones: 3 each.", "One row: 13."],
          ["Draw the left ten crossed out and 10 ones.", "Share 12 ones into 4 rows."],
          "“Ali can do it. Exchange the ten, then share.”", "Act it out: one student is Ali.", PVC(52), PW(52, [40, 12])),
        S(["Build 30 and 27 with counters.", "Share 30 into 3 groups: 10.", "Share 27 into 3 groups: 9.", "10 + 9 = 19."],
          ["Draw 3 circles.", "Put 10 and 9 in each circle.", "19 in each."],
          "“30 and 27 are both in the 3 times table, so both share equally.”", "Try 50 and 7 to see why it is hard.", PW(57, [30, 27]), EQ(3, 19)),
        S(["Build 60 with 6 tens. Deal into 4 rows: 2 tens left.", "Swap 2 tens for 20 ones. Deal 5 each: 15.", "Share 8 ones: 2 each.", "15 + 2 = 17."],
          ["Draw the part-whole: 60 and 8.", "Write 15 and 2 under them.", "15 + 2 = 17."],
          "“60 ÷ 4 needs an exchange too.”", "Check with 4 × 17 = 68.", PW(68, [60, 8]), EQ(4, 17)),
    ],
    "youdo": [
        S(["Build 86: 8 tens and 6 ones.", "Deal into 2 rows.", "One row: 4 tens and 3 ones."],
          ["Draw the part-whole: 80 and 6.", "80 ÷ 2 = 40, 6 ÷ 2 = 3.", "40 + 3 = 43."],
          "“Halve the tens. Halve the ones. Put them together.”", "Try 46 ÷ 2 first.", PW(86, [80, 6]), EQ(2, 43)),
        S(["Build 48 in 4 rows.", "Cover all rows but one.", "Count: 1 ten and 2 ones."],
          ["Ring one row.", "Write 12."], "“One row is one group. Read one row.”", "Point and count with a partner.", PVC(48), EQ(4, 12)),
        S(["Build 69.", "Split tens and ones: 60 and 9.", "Deal each into 3 rows."],
          ["Draw the part-whole: 60 and 9.", "60 ÷ 3 = 20, 9 ÷ 3 = 3.", "23."],
          "“Break apart into tens and ones. Divide each part.”", "Try 36 ÷ 3 first.", PW(69, [60, 9]), PVC(69)),
        S(["Build 72. Deal 7 tens into 3 rows: 1 ten left.", "Swap it for 10 ones: 12 ones.", "Deal 12 ones: 4 each. One row: 24."],
          ["Draw the part-whole: 60 and 12.", "60 ÷ 3 = 20, 12 ÷ 3 = 4.", "24."],
          "“70 does not share into 3, so we use 60 and 12.”", "Try 63 ÷ 3 first.", PW(72, [60, 12]), PVC(72)),
        S(["Build 92. Deal 9 tens into 4 rows: 1 left.", "Swap it: 12 ones.", "Deal 3 each. One row: 23."],
          ["Draw the chart with 4 rows.", "Draw 2 tens and 3 ones in each row."], "“Exchange the leftover ten, then share the ones.”",
          "Try 82 ÷ 2 first.", PVC(92), SH(92, 4, 23)),
        S(["Use 84 beads or counters.", "Share them onto 6 plates, 10 each first.", "Share the 24 left: 4 each. 14."],
          ["Draw 6 circles.", "Write 10 in each, then 4 more.", "14 beads each."],
          "“Shares equally means divide. Each friend gets the same.”", "Act it out with 6 students.", EQ(6, 14), PW(84, [60, 24])),
        S(["Build 90 and share into 6 rows: 15.", "Build 64 and share into 4 rows: 16.", "Compare the rows."],
          ["Draw two part-wholes: 60 and 30, 40 and 24.", "Write 15 and 16.", "15 < 16."],
          "“Compare the answers, not the starting numbers.”", "Try 40 ÷ 2 ◯ 60 ÷ 2 first.", PW(90, [60, 30]), PW(64, [40, 24])),
        S(["Build 78.", "Try 70 and 8: deal 70 into 6. It does not share equally.", "Try 60 and 18: both share. 10 + 3 = 13."],
          ["Draw both part-wholes.", "Cross out 70 and 8.", "60 ÷ 6 = 10, 18 ÷ 6 = 3."],
          "“A good way to break apart uses numbers in the 6 times table.”", "Read down the 6s column first.", PW(78, [60, 18]), {"k": "multchart", "col": 6}),
    ],
    "exit": [
        S(["Build 63.", "Split 60 and 3.", "Deal each into 3 rows: 21."], ["Draw the part-whole: 60 and 3.", "20 + 1 = 21."],
          "“Divide the tens part, then the ones part.”", "Use only after the exit ticket, to reteach.", PW(63, [60, 3]), PVC(63)),
        S(["Build 30 and 24.", "Deal each into 3 rows.", "10 + 8 = 18."], ["Draw 3 circles.", "Write 10 and 8 in each.", "18."],
          "“24 is from an exchange. 24 ÷ 3 = 8.”", "Use only after the exit ticket, to reteach.", PW(54, [30, 24]), EQ(3, 18)),
    ],
}
for _sec, _lst in SUP.items():
    assert len(_lst) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _lst): _p["guide"] += _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add.", steps=["Add the tens: 40 + 30 = 70.", "Add the ones: 6 + 8 = 14.", "70 + 14 = 84."],
        point="Break apart into tens and ones, then add the parts.", ell="Frame: “46 + 38 = ___.”", tier2="Use base 10 to build both numbers.",
        watch="Writing 74 (forgets the exchanged ten). Response: “6 + 8 is 14: 1 ten and 4 ones.”",
        tools=[{"k": "column", "op": "+", "a": 46, "b": 38}, {"k": "numberline", "from": 40, "to": 90, "step": 2, "jumps": [[46, 76, "+30"], [76, 84, "+8"]]}],
        support=S(["Build 46 and 38 with base 10.", "Join the ones: 14. Exchange 10 ones for 1 ten.", "Count: 84."],
                  ["Draw a number line from 46.", "Jump + 30 to 76, + 8 to 84."], "“10 ones make 1 ten, so we exchange.”", "Try 46 + 30 first.",
                  {"k": "column", "op": "+", "a": 46, "b": 38})),
    _gd(intro="In this box we write a number from base 10.", steps=["Count the hundreds: 3.", "Count the tens: 4.", "Count the ones: 2. Write 342."],
        point="Each block shows a place: hundreds, tens, ones.", ell="Frame: “3 hundreds, 4 tens and 2 ones is ___.”", tier2="Touch each block as you count.",
        watch="Writing 342 with gaps or 324. Response: “Hundreds, then tens, then ones.”",
        tools=[{"k": "pvchart", "digits": 342}],
        support=S(["Build 342 with base 10 blocks.", "Put them on a place value chart."], ["Draw H T O columns.", "Write 3, 4, 2."],
                  "“The place tells us what the digit is worth.”", "Try 2 hundreds, 1 ten, 5 ones first.", {"k": "pvchart", "digits": 342})),
    _gd(intro="In this box we add fractions with the same denominator.", steps=["The denominator is 5: fifths.", "Add the numerators: 1 + 2 = 3.", "Write 3 fifths."],
        point="1 fifth + 2 fifths = 3 fifths. The denominator stays the same: the parts are the same size.", ell="Frame: “1 fifth and 2 fifths is ___ fifths.”",
        tier2="Shade a fraction bar in fifths.", watch="Adding the denominators (3 tenths). Response: “Are the parts still fifths?”",
        tools=[{"k": "fractionbar", "den": 5, "shaded": 3}],
        support=S(["Take a strip cut into 5 equal parts.", "Color 1 part, then 2 more.", "Count: 3 fifths."],
                  ["Draw a bar in 5 equal parts.", "Shade 1, then 2 more."], "“We count fifths: 1 fifth, 2 fifths, 3 fifths.”",
                  "Try 1 fifth + 1 fifth first.", {"k": "fractionbar", "den": 5, "shaded": 3})),
    _gd(intro="In this box we find the total of coins.", steps=["Start with the biggest coin: 50 dh.", "Count on: 75, 85, 95.", "Write 95 dh."],
        point="Count on from the biggest coin: 95 dirhams.", ell="Frame: “The total is ___ dh.”", tier2="Use play coins and count on aloud.",
        watch="Writing 4 (counts the coins). Response: “Count the value, not the coins.”",
        tools=[{"k": "coins", "coins": [50, 25, 10, 10], "grade": 3}],
        support=S(["Lay out play coins: 50 dh, 25 dh, 10 dh, 10 dh.", "Count on from the biggest."], ["Draw the coins in order.", "Write the running total under each."],
                  "“Start with the biggest coin, then count on.”", "Try 50 dh + 25 dh first.", {"k": "coins", "coins": [50, 25, 10, 10], "grade": 3})),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 46, "b": 38, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 46, "b": 38}, {"k": "numberline", "from": 40, "to": 90, "step": 2, "jumps": [[46, 76, "+30"], [76, 84, "+8"]]}],
        [{"k": "pvchart", "digits": 342}, {"k": "base10", "a": 342, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 342, "split": True}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}],
        [{"k": "coins", "coins": [50, 25, 10, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 95, "+10"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 84, "parts": [80, "?"]}, {"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 84}],
        [{"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 80}, {"k": "barmodel", "mode": "group", "total": 80, "groups": 4, "each": 20}],
        [{"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 10}, {"k": "arrowcards", "n": 10, "split": True}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 84, "parts": [80, 4]}, {"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 84}],
        [{"k": "partwhole", "whole": 96, "parts": [80, 16]}, {"k": "base10", "a": 96, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 96}],
        [{"k": "partwhole", "whole": 51, "parts": [30, 21]}, {"k": "base10", "a": 51, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 51}],
    ],
    "wedo": [
        [{"k": "base10", "a": 66, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 66}, {"k": "barmodel", "mode": "group", "total": 66, "groups": 3, "each": 22}],
        [{"k": "partwhole", "whole": 52, "parts": [40, 12]}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}],
        [{"k": "partwhole", "whole": 57, "parts": [30, 27]}, {"k": "barmodel", "mode": "group", "total": 57, "groups": 3, "each": 19}, {"k": "multchart", "col": 3}],
        [{"k": "partwhole", "whole": 68, "parts": [60, 8]}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 60}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 86, "parts": [80, 6]}, {"k": "base10", "a": 86, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 86}],
        [{"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 48}, {"k": "barmodel", "mode": "group", "total": 48, "groups": 4, "each": 12}],
        [{"k": "partwhole", "whole": 69, "parts": [60, 9]}, {"k": "base10", "a": 69, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 69}],
        [{"k": "partwhole", "whole": 72, "parts": [60, 12]}, {"k": "base10", "a": 72, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 72}],
        [{"k": "base10", "a": 92, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 92}, {"k": "barmodel", "mode": "share", "total": 92, "groups": 4, "each": 23}],
        [{"k": "barmodel", "mode": "share", "total": 84, "groups": 6, "each": 14}, {"k": "multchart", "col": 6}, {"k": "array", "rows": 6, "cols": 14, "showTotal": True}],
        [{"k": "partwhole", "whole": 90, "parts": [60, 30]}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [60, 30]}, {"k": "base10", "a": 90, "op": "show", "cols": ["T", "O"]}],
        [{"k": "partwhole", "whole": 78, "parts": [60, 18]}, {"k": "multchart", "col": 6}, {"k": "barmodel", "mode": "partwhole", "whole": 78, "parts": [60, 18]}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 63, "parts": [60, 3]}, {"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 63}],
        [{"k": "partwhole", "whole": 54, "parts": [30, 24]}, {"k": "base10", "a": 54, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 54}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "column", "op": "+", "a": 46, "b": 38}, {"k": "numberline", "from": 40, "to": 90, "step": 2, "jumps": [[46, 76, "+30"], [76, 84, "+8"]]}),
        ({"k": "base10", "a": 342, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 342}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3}),
        ({"k": "coins", "coins": [50, 25, 10, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 95, "+10"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "partwhole", "whole": 84, "parts": [80, "?"]}, {"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}),
        ({"k": "equalgroups", "groups": 4, "each": 20, "total": 80}, {"k": "equalgroups", "groups": 4, "each": 20, "total": 80}),
        ({"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 10}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 21, "total": 84}, {"k": "pvchart", "cols": ["T", "O"], "digits": 84}),
        ({"k": "equalgroups", "groups": 4, "each": 24, "total": 96}, {"k": "pvchart", "cols": ["T", "O"], "digits": 96}),
        ({"k": "equalgroups", "groups": 3, "each": 17, "total": 51}, {"k": "partwhole", "whole": 51, "parts": [30, 21]}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 3, "each": 22, "total": 66}, {"k": "base10", "a": 66, "op": "show", "cols": ["T", "O"]}),
        ({"k": "equalgroups", "groups": 4, "each": 13, "total": 52}, {"k": "partwhole", "whole": 52, "parts": [40, 12]}),
        ({"k": "equalgroups", "groups": 3, "each": 19, "total": 57}, {"k": "equalgroups", "groups": 3, "each": 19, "total": 57}),
        ({"k": "equalgroups", "groups": 4, "each": 17, "total": 68}, {"k": "partwhole", "whole": 68, "parts": [60, 8]}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 43, "total": 86}, {"k": "partwhole", "whole": 86, "parts": [80, 6]}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": 48}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}),
        ({"k": "partwhole", "whole": 69, "parts": [60, 9]}, {"k": "partwhole", "whole": 69, "parts": [60, 9]}),
        ({"k": "partwhole", "whole": 72, "parts": [60, 12]}, {"k": "partwhole", "whole": 72, "parts": [60, 12]}),
        ({"k": "equalgroups", "groups": 4, "each": 23, "total": 92}, {"k": "pvchart", "cols": ["T", "O"], "digits": 92}),
        ({"k": "equalgroups", "groups": 6, "each": 14, "total": 84}, {"k": "equalgroups", "groups": 6, "each": 14, "total": 84}),
        ({"k": "partwhole", "whole": 90, "parts": [60, 30]}, {"k": "partwhole", "whole": 90, "parts": [60, 30]}),
        ({"k": "partwhole", "whole": 78, "parts": [60, 18]}, {"k": "partwhole", "whole": 78, "parts": [60, 18]}),
    ],
    "exit": [
        ({"k": "partwhole", "whole": 63, "parts": [60, 3]}, {"k": "partwhole", "whole": 63, "parts": [60, 3]}),
        ({"k": "equalgroups", "groups": 3, "each": 18, "total": 54}, {"k": "equalgroups", "groups": 3, "each": 18, "total": 54}),
    ],
})
