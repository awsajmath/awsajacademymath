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
        dict(q='<p class="big">2 1/4 + 1 2/4 =</p>', a="3 3/4", slide="2 1/4 + 1 2/4 = ___", strand="Fractions", when="last month", calc=True),
        dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 10, 10], grade="Grade 3")}</div><p class="frame">QR {BOX}</p>', a="QR 0.95",
             slide="Find the total: 0.50, 0.25, 0.10 and 0.10.", strand="Money", when="last term"),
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
        dict(prompt="Tiny says, “I cannot do 52 ÷ 4. I have counters left over.” Do you agree?",
             svg=share(4, 1, 0, pile=(1, 2), cw=110, r=15),
             work=choices(["Agree", "Disagree"]) + frame(f'52 ÷ 4 = {BOX}'), a="Disagree. Exchange the ten for 10 ones: 12 ones, 3 in each row. 52 ÷ 4 = 13.",
             notes="ASK: 'What is left?' (1 ten and 2 ones.) SAY: 'Exchange the ten for 10 ones. Now 12 ones.' Share: 3 in each row. One row: 1 ten and 3 ones, 13."),
        dict(prompt="Teddy partitions 57 into 30 and 27 to divide by 3. Complete.", svg=pwd(57, [30, 27], 3),
             a="10 + 9 = 19. 57 ÷ 3 = 19",
             notes="ASK: 'Why 30 and 27, not 50 and 7?' (30 and 27 are both in the 3 times table.) 30 ÷ 3 = 10, 27 ÷ 3 = 9, 10 + 9 = 19."),
        dict(prompt="Amir partitions 68 into 60 and 8 to divide by 4. Complete.", svg=pwd(68, [60, 8], 4),
             a="15 + 2 = 17. 68 ÷ 4 = 17",
             notes="60 ÷ 4: 6 tens into 4 rows, 1 ten each, 2 tens left, exchange: 20 ones, 5 each. So 15. 8 ÷ 4 = 2. 15 + 2 = 17. Partners check: 4 × 17 = 68."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete. Find 86 ÷ 2.", svg=pwd(86, [80, 6], 2), a="40 + 3 = 43"),
        dict(stars=1, prompt="Read one row. Find 48 ÷ 4.", svg=share(4, 1, 2, cw=120, r=16, ring=0), work=frame(f'48 ÷ 4 = {BOX}'), a="12"),
        dict(stars=1, prompt="Partition 69. Then divide by 3.", svg=pwd(69, [None, None], 3), a="60 and 9. 20 + 3 = 23"),
        dict(stars=2, prompt="Complete. Find 72 ÷ 3.", svg=pwd(72, [60, 12], 3), a="20 + 4 = 24"),
        dict(stars=2, prompt="Share 92 into 4 rows. Draw the counters.", svg=share(4, 0, 0, blank=True, pile=(9, 2), cw=110, r=14),
             work=frame(f'92 ÷ 4 = {BOX}'), a="23: 2 tens and 3 ones in each row (exchange 1 ten for 10 ones)"),
        dict(stars=2, prompt="Kim has 84 beads. Kim shares them equally between 6 friends. How many beads does each friend get?",
             svg=pwd(84, [None, None], 6), work=frame(f'{BOX} beads'), a="14 beads (60 and 24: 10 + 4)"),
        dict(stars=3, prompt="Write <, > or =.", work=frame(f'51 ÷ 3 = {BOX}') + frame(f'64 ÷ 4 = {BOX}') + big('51 ÷ 3 ◯ 64 ÷ 4'), a="17 and 16. 17 > 16, so 51 ÷ 3 > 64 ÷ 4."),
        dict(stars=3, prompt="Which partition makes 78 ÷ 6 easier? Circle it.", work=choices(["70 and 8", "60 and 18"]) + frame(f'78 ÷ 6 = {BOX}'),
             a="60 and 18 (both in the 6 times table). 10 + 3 = 13"),
    ],
    exit=[
        dict(wide=True, prompt="Partition 63. Then divide by 3.", svg=pwd(63, [None, None], 3), a="60 and 3. 20 + 1 = 21"),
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
<h4>Avoid</h4><p>Short division notation (“bus stop”). It is a later step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, fractions, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Partition: 84 = 80 + 4.</li><li>Divide a multiple of 10: 80 ÷ 4 = 20.</li><li>1 ten = 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 ten = 10 ones is not secure, the leftover-ten problems (52 ÷ 4, 96 ÷ 4) will stall. Run the TA pre-teach: swap 1 ten counter for 10 ones with real counters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divide</b> = share equally into groups</li><li><b>exchange</b> = swap 1 ten for 10 ones</li><li><b>partition</b> = split a number into parts</li></ul>
<h4>Teacher words</h4><ul><li>“One row for each group. Share the tens equally.”</li><li>“Now share the ones. How many in one row?”</li><li>“A ten is left over. Exchange it for 10 ones.”</li></ul>
<h4>Routine</h4><p>Read it, share it (tens, then ones), exchange if needed, read one row, check with ×.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>84 ÷ 4: no exchange. Share tens, share ones, read one row: 21.</li><li>96 ÷ 4: 1 ten left. Exchange it: 16 ones. 24.</li><li>51 ÷ 3: 2 tens left. Exchange: 21 ones. 17.</li></ol>
<h4>Watch for</h4><ul><li><b>Dividing the tens as ones</b> (96 ÷ 3 as 9 ÷ 3 = 3): “9 tens ÷ 3 = 3 tens. That is 30.”</li><li><b>Unequal rows:</b> deal one to each row, round and round.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A deals the tens and ones, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Tiny (52 ÷ 4, “I can't”):</b> “Exchange the ten for 10 ones, then share.”</li><li><b>50 and 7 for ÷ 3:</b> “Which parts are in the 3 times table?”</li></ul>
<h4>If stuck</h4><p>No-exchange first (66 ÷ 3). Forced choice: “Does the ten share equally? Yes or no?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and a Tens | Ones chart on the tables; multiplication chart on show.</p>
<h4>Skip if overloaded</h4><p>Protect: share tens, share ones, exchange a leftover ten. Leave the ★★★ compare and choose-a-partition problems until the counters method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>63 ÷ 3 = 21. Shows: partitions and divides each part (no exchange).</li><li>54 ÷ 3 = 18. Shows: divides a partition that needs an exchange.</li></ul>
<h4>Show call</h4><p>“Tiny says 75 ÷ 5 cannot be done: 2 tens are left over.” “What should Tiny do?” (Exchange: 25 ones, 5 each, 15.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ tens ÷ ___ = ___ tens each.” “A ten is left, so I exchange it for 10 ones.”</p><h4>Support</h4><p>Place value counters, a Tens | Ones chart and a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10 blocks, fraction strips and play dirham coins.")
L["learn_guide"] = _gd(intro="In this lesson we will divide a 2-digit number. We share the tens first, then the ones.",
    point="Dividing is sharing equally. One row of the chart is one group, so one row shows the answer. Tens are shared first because they are the biggest part.",
    ell="Pre-teach 3 words: divide, exchange, partition. Gesture: deal cards for “share equally”, swap hands for “exchange”.",
    student="“___ tens ÷ ___ = ___ tens each. ___ ones ÷ ___ = ___ ones each.” Rehearse: choral, partner, alone.",
    tier2="Deal real place value counters into rows before any picture. Keep the chart and the part-whole model side by side.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we partition 84 into tens and ones.",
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
        stuck="Gate: if this is not secure, run the TA pre-teach first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we share 84 into 4 equal groups.",
        steps=["Draw 4 rows: 1 row for each group.", "Share the 8 tens: 2 tens in each row.", "Share the 4 ones: 1 one in each row.", "Read one row: 21."],
        tools=[PVC(84), PW(84, [80, 4]), SH(84, 4, 21)],
        point="One row is one group, so one row is the answer. 2 tens and 1 one is 21.", say="“Share the tens. Now share the ones. How many in one row?”",
        student="“8 tens ÷ 4 = 2 tens each. 4 ones ÷ 4 = 1 one each.”",
        ell="Point to one row as you say “one group”.", tier2="Deal real counters, one to each row, round and round.",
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
    _gd(intro="In this problem we check Tiny. Tiny says 52 ÷ 4 cannot be done.",
        steps=["Each row has 1 ten. 1 ten and 2 ones are left.", "Exchange the ten for 10 ones: 12 ones.", "Share 12 ones: 3 in each row.", "One row: 13. Circle Disagree."],
        tools=[PVC(52), PW(52, [40, 12]), SH(52, 4, 13)],
        point="A leftover ten is not the end: exchange it, then share.", say="“What should Tiny do with the ten?”", student="“I disagree. Exchange the ten. 52 ÷ 4 = 13.”",
        ell="Thumbs up or down first. Frame: “I disagree because ___.”", tier2="Swap the ten for 10 real ones and share.",
        watch="Agreeing with Tiny. Response: “Can 10 ones be shared? Try it.”"),
    _gd(intro="In this problem we divide 57 by 3 with a part-whole model.",
        steps=["57 = 30 + 27.", "30 ÷ 3 = 10.", "27 ÷ 3 = 9.", "10 + 9 = 19."],
        tools=[PW(57, [30, 27]), {"k": "multchart", "col": 3}],
        point="Choose parts that are in the 3 times table. 50 and 7 do not divide by 3, 30 and 27 do.", say="“Why 30 and 27?”", student="“I partition 57 into 30 and 27 to divide by 3.”",
        ell="Frame: “I partition ___ into ___ and ___.”", tier2="Read down the 3s column of the chart to find 27.",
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
    _gd(intro="In this problem we partition 69, then divide by 3.",
        steps=["Partition 69: 60 and 9.", "60 ÷ 3 = 20.", "9 ÷ 3 = 3.", "20 + 3 = 23."],
        tools=[PW(69, [60, 9]), PVC(69)],
        point="Tens and ones both divide by 3, so tens and ones is a good partition.",
        tell="“Write the parts first: tens and ones.”", ell="Frame: “69 is ___ and ___.”",
        tier2="Build 69 with counters and split tens from ones.", watch="Writing 6 and 9. Response: “6 tens is 60.”"),
    _gd(intro="In this problem we divide 72 by 3. The parts are 60 and 12.",
        steps=["60 ÷ 3 = 20.", "12 ÷ 3 = 4.", "20 + 4 = 24."],
        tools=[PW(72, [60, 12]), PVC(72)],
        point="★★ 72 = 60 + 12 because 70 does not share into 3 equally: 1 ten was exchanged.",
        tell="“Look: 12 ones. A ten was exchanged.”", ell="Frame: “12 ones ÷ 3 = ___ ones.”",
        tier2="Share 7 ten counters into 3 rows; exchange the 1 left.", watch="Partitioning 70 + 2. Response: “Does 70 share into 3 equally?”"),
    _gd(intro="In this problem we share 92 into 4 rows.",
        steps=["Share the 9 tens: 2 in each row.", "Exchange the 1 ten left: 12 ones.", "Share 12 ones: 3 in each row.", "Read one row: 23."],
        tools=[PVC(92), SH(92, 4, 23)],
        point="★★ Exchange the leftover ten, then share the ones.",
        tell="“Look out: 1 ten is left. Exchange it.”", ell="Frame: “A ten is left, so I exchange it for 10 ones.”",
        tier2="Use real counters on the chart first, then draw.", watch="Answer 22 r 1 ten. Response: “Exchange the ten for 10 ones.”"),
    _gd(intro="In this problem Kim shares 84 beads between 6 friends.",
        steps=["Divide: 84 ÷ 6.", "Partition 84: 60 and 24.", "60 ÷ 6 = 10. 24 ÷ 6 = 4.", "10 + 4 = 14 beads."],
        tools=[SH(84, 6, 14), PW(84, [60, 24]), {"k": "multchart", "col": 6}],
        point="★★ Share equally means divide. Choose parts in the 6 times table.",
        tell="“Share equally: that means divide.”", ell="Pre-teach “equally” (the same for each). Frame: “Each friend gets ___ beads.”",
        tier2="Give the parts 60 and 24.", watch="Partitioning 80 + 4. Response: “Does 80 divide by 6?”"),
    _gd(intro="In this problem we compare two divisions.",
        steps=["Work out 51 ÷ 3 = 17.", "Work out 64 ÷ 4 = 16.", "Compare: 17 is greater than 16.", "Write >."],
        tools=[PW(51, [30, 21]), PW(64, [40, 24])],
        point="★★★ Work out both sides, then compare the answers.", student="“17 is greater than 16, so 51 ÷ 3 is greater.”",
        tell="“Work out both sides first.”", ell="Frame: “___ is greater than ___.”",
        tier2="Give a multiplication chart.", watch="Choosing < because 51 < 64. Response: “Compare the answers, not the first numbers.”",
        reveals="Divides fluently and compares."),
    _gd(intro="In this problem we choose a good partition for 78 ÷ 6.",
        steps=["Check 70 and 8: does 70 divide by 6? No.", "Check 60 and 18: both are in the 6 times table.", "60 ÷ 6 = 10. 18 ÷ 6 = 3.", "10 + 3 = 13."],
        tools=[PW(78, [60, 18]), {"k": "multchart", "col": 6}],
        point="★★★ The best partition uses multiples of the divisor.", student="“60 and 18, because both divide by 6.”",
        tell="“Look for numbers in the 6 times table.”", ell="Frame: “I choose ___ because ___.”",
        tier2="Read down the 6s column on the chart.", watch="Circling 70 and 8. Response: “Is 70 in the 6 times table?”",
        reveals="Flexible partitioning."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we partition 63, then divide by 3.",
        steps=["60 and 3.", "60 ÷ 3 = 20. 3 ÷ 3 = 1.", "20 + 1 = 21."],
        tools=[PW(63, [60, 3]), PVC(63)],
        point="Partition and divide each part (no exchange).", ell="Read the prompt aloud once.",
        tier2="Counters allowed; no adult prompting.", watch="Writing 2 + 1 = 3. Response: note who loses the tens.",
        reveals="Shares tens and ones without an exchange."),
    _gd(intro="In this problem we divide 54 by 3. The parts are 30 and 24.",
        steps=["30 ÷ 3 = 10.", "24 ÷ 3 = 8.", "10 + 8 = 18."],
        tools=[PW(54, [30, 24]), PVC(54)],
        point="Divide a partition that came from an exchange.", ell="Read the prompt aloud once.",
        tier2="Counters allowed; no adult prompting.", watch="Writing 10 + 8 = 108. Note who joins the digits.",
        reveals="Uses an exchange partition (24 ones)."),
]): p["guide"] = g
