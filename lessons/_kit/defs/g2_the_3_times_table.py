"""G2 · The 3 times table.
Sources: WRM Y3 Autumn Block 3 Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: equal groups of 3, arrays of 3s
(an extra group in yellow to show "one more 3"), a 3s number track and a 1 to 30 square."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._cc_b2 import measure
from defs._g2_mult import (cols_array, groups, array, facts4, track4, hsq, bar, label, roomy, pw, vis, frame, sentence, BLUE, RED, GRN, YEL)


def groups3():
    """___ × 3 = ___ for equal groups of 3 (one short line, so the digits print as big as the boxes)."""
    return frame(f'{BOX} × 3 = {BOX}')


def mult():
    return frame(f'{BOX} × {BOX} = {BOX}')


from lessons import BOX

L = dict(
    id="G2_The_3_times_table", warm_h=30, check_h=48,
    tools=["counters", "numberline", "hundred", "multchart"],
    grade="Grade 2",
    title="The 3 times table",
    ican="I can count in 3s and use the 3 times table to multiply and divide.",
    ccss="2.OA.C.4, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 8",
    warm_domains=["Time", "Money", "Length", "Word problems"],
    warm=[
        dict(low=dict(q=f'<p class="big">59 = {SBOX} tens {SBOX} ones</p>', a="5 tens 9 ones", slide="59 = ___ tens ___ ones"),
             high=dict(q=f'<p class="big">706 = 700 + {SBOX}</p>', a="6", slide="706 = 700 + ___")),
        dict(low=dict(q=f'<p class="big">9 + 4 = {SBOX}</p>', a="13", slide="9 + 4 = ___"),
             high=dict(q=f'<p class="big">38 + 5 = {SBOX}</p>', a="43", slide="38 + 5 = ___")),
        dict(low=dict(q=f'How much money?{coins_svg([10, 10, 1, 1, 1], grade="Grade 2")}<p class="big">{SBOX} dirhams</p>', a="23 dirhams", slide="10 dh + 10 dh + 1 dh + 1 dh + 1 dh = ___ dirhams"),
             high=dict(q=f'How much money?{coins_svg([25, 10, 10], grade="Grade 2")}<p class="big">{SBOX} dirhams</p>', a="45 dirhams", slide="25 dh + 10 dh + 10 dh = ___ dirhams")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["50 minutes", "1 hour"])}', a="1 hour (60 minutes)", slide="Which is longer: 50 minutes or 1 hour?"),
             high=dict(q=f'<p class="big">half an hour = {SBOX} minutes</p>', a="30", slide="Half an hour = ___ minutes")),
    ],
    prereq=[
        dict(q=f'Count in 3s. Write the next number.<div class="vis">{track4(["12", "15", "18", ""])}</div>', a="21", slide="Count in 3s: 12, 15, 18, ___"),
        dict(q=f'<p class="big">5 × 3 = {SBOX}</p>', a="15", slide="5 × 3 = ___"),
        dict(q=f'How many groups of 3?<div class="vis">{groups(4, 3, r=8)}</div><p class="big">{SBOX} × 3</p>', a="4", slide="How many groups of 3?"),
    ],
    intro=dict(
        vocab=[("groups of 3", "equal groups with 3 in each"), ("multiple of 3", "a number in the 3 times table, like 3, 6, 9"), ("divide", "share into equal groups")],
        svg=track4([str(3 * i) for i in range(1, 13)], w=54, h=46, per_row=6).replace(' data-write="1"', ''),
        rule="Count in 3s: 3, 6, 9 … 36. 4 groups of 3: 4 × 3 = 12 and 3 × 4 = 12. So 12 ÷ 3 = 4 and 12 ÷ 4 = 3.",
        stem="___ groups of 3 = ___ × 3 = ___.",
    ),
    ido=[
        dict(prompt="Here is an array: 4 groups of 3. Write 4 facts.", svg=roomy(label(cols_array(3, 4, r=12, gap=32), "4 columns of 3", 22)), work=facts4(),
             a="4 × 3 = 12, 3 × 4 = 12, 12 ÷ 3 = 4, 12 ÷ 4 = 3",
             notes="DO: Point down each column: 'A group of 3.' Count the columns in 3s: 3, 6, 9, 12. Write 4 × 3 = 12. Then along the rows: '3 rows of 4: 3 × 4 = 12.' SAY: '12 shared into groups of 3 makes 4 groups: 12 ÷ 3 = 4.' Then 12 ÷ 4 = 3."),
        dict(prompt="What is 12 × 3? Use 10 × 3 and 2 × 3.", wide=True,
             svg=roomy(label(cols_array(3, 12, extra=2, r=10, gap=26), "10 groups of 3, then 2 more", 22)),
             work=frame(f'10 × 3 = {BOX}{"&nbsp;" * 6}2 × 3 = {BOX}{"&nbsp;" * 6}12 × 3 = {BOX}'),
             a="10 × 3 = 30, 2 × 3 = 6, so 12 × 3 = 36",
             notes="THINK ALOUD: 'I know 10 × 3 = 30: the blue part. 2 more groups of 3 is 6: the yellow part. 30 + 6 = 36.' ASK: 'Did we need to count all 12 groups?' (No, use facts we know.)"),
    ],
    wedo=[
        dict(prompt="Count in 3s. Fill in the track.", wide=True,
             svg=track4(["3", "6", "", "12", "", "18", "", "", "27", "", "33", ""], per_row=6), work="",
             a="9, 15, 21, 24, 30, 36",
             notes="Count in 3s together, finger on each box. ASK: 'What comes after 18? How do you know?' (add 3). Students write, then show."),
        dict(prompt="How many counters? Write the × fact.", svg=groups(7, 3, r=9, per_row=4, shape="box", color=GRN), work=frame(f'{BOX} × 3 = {BOX}'),
             a="7 groups of 3. 7 × 3 = 21",
             notes="ASK: 'How many groups? How many in each?' Count in 3s together. Partners say: '7 groups of 3 = 7 × 3 = 21.'"),
        dict(prompt="Shade the 3 times table.", svg=hsq(30, write=True), work="",
             a="3, 6, 9, 12, 15, 18, 21, 24, 27, 30",
             notes="Count in 3s while students shade. ASK: 'What pattern do you see?' (a diagonal pattern; odd, even, odd, even)."),
        dict(prompt="Complete.", work=frame(f'{BOX} × 3 = 27') + frame(f'18 ÷ 3 = {BOX}') + frame(f'3 × {BOX} = 30'),
             a="9 · 6 · 10",
             notes="Cold call: 'How many 3s make 27? Count in 3s on your fingers.' For 18 ÷ 3: 'How many groups of 3 in 18?' (6). SAY: 'Use the × fact to find the ÷ fact.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the groups of 3. Write the × fact.", svg=groups(5, 3, r=10, color=YEL), work=frame(f'{BOX} × 3 = {BOX}'), a="5 groups of 3. 5 × 3 = 15"),
        dict(stars=1, prompt="Count in 3s. Fill in the missing numbers.", svg=track4(["0", "3", "6", "", "", "15", "", ""], per_row=4),
             work="", a="9, 12, 18, 21"),
        dict(stars=1, prompt="Complete.", work=frame(f'2 × 3 = {BOX}') + frame(f'6 × 3 = {BOX}') + frame(f'10 × 3 = {BOX}'), a="6 · 18 · 30"),
        dict(stars=2, prompt="Write one × fact and one ÷ fact.", svg=array(3, 5, r=11, gap=30, color=RED), work=frame(f'{BOX} × {BOX} = {BOX}') + frame(f'{BOX} ÷ {BOX} = {BOX}'),
             a="5 × 3 = 15 (or 3 × 5 = 15), 15 ÷ 3 = 5 (or 15 ÷ 5 = 3)"),
        dict(stars=2, prompt="Complete.", work=frame(f'{BOX} ÷ 3 = 5') + frame(f'3 × {BOX} = 24') + frame(f'{BOX} × 3 = 0'), a="15 · 8 · 0"),
        dict(stars=2, prompt="Work out the missing value.", svg=bar(3, 6, None, w=300), work=frame(f'6 × 3 = {BOX}'), a="18"),
        dict(stars=3, prompt="Mo has 7 packets of 3 stickers. Eman has 3 packets of 9 stickers. Who has more?",
             work=frame(f'Mo: 7 × 3 = {BOX}') + frame(f'Eman: 3 × 9 = {BOX}') + choices(["Mo", "Eman"]), a="21 · 27 · Eman"),
        dict(stars=3, prompt="Use 12 × 3 = 36 to work these out.",
             work=frame(f'13 × 3 = {BOX}') + frame(f'11 × 3 = {BOX}') + frame(f'3 × 15 = {BOX}'), a="39 · 33 · 45"),
    ],
    exit=[
        dict(prompt="An array has 6 groups of 3. Write one × fact and one ÷ fact.",
             svg=label(cols_array(3, 6, r=11, gap=30), "6 columns of 3", 22), work=frame(f'{BOX} × {BOX} = {BOX}') + frame(f'{BOX} ÷ {BOX} = {BOX}'),
             a="6 × 3 = 18 (or 3 × 6 = 18), 18 ÷ 3 = 6 (or 18 ÷ 6 = 3)"),
        dict(wide=True, prompt="Use 12 × 3 = 36 to find 14 × 3.",
             svg=label(cols_array(3, 14, extra=2, r=7, gap=19), "12 groups of 3, then 2 more", 20), work=frame(f'14 × 3 = 36 + {BOX} = {BOX}'),
             a="36 + 6 = 42"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 8 · The 3 times-table"
L["guide_url"] = "https://drive.google.com/file/d/1BJG6GDy1hZUj-JYWl-jyWaYGFnejjsoN/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The 3 times table counts groups of 3; one array gives two × facts and two ÷ facts, and known facts build new ones: “___ groups of 3 = ___ × 3 = ___.”</p>
<div class="dnm"><b>Do not miss:</b> count in 3s from a group, read the array both ways, and use × to find ÷ (6 × 3 = 18, so 18 ÷ 3 = 6). Use 10 × 3 to find bigger facts.</div>
<h4>Key model</h4><p>Equal groups of 3, arrays of 3s, the 3s track and the 1 to 30 square.</p>
<h4>Avoid</h4><p>Chanting the table with no picture behind it. Dividing the wrong way round (3 ÷ 18).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: time, money, length, word problems.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 3s from 12.</li><li>Recall 5 × 3.</li><li>Count groups of 3.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 3s is not secure, the table has no anchor. Run the instructional assistant pre-teach first: count in 3s on a track and build towers of 3.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>groups of 3</b> = equal groups with 3 in each</li><li><b>multiple of 3</b> = a number in the 3 times table, like 3, 6, 9</li><li><b>divide</b> = share into equal groups</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 3? Write that as ___ × 3.”</li><li>“If 6 × 3 = 18, what is 18 ÷ 3? How do you know?”</li><li>“You know 10 × 3. How can it help with 12 × 3?”</li></ul>
<h4>Routine</h4><p>Count it in 3s, read the array, say the × fact, then the ÷ fact. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on in 3s along the track: each jump is 3 more.</li><li>Read an array both ways (4 × 3 = 3 × 4).</li><li>From one array, write two × and two ÷ facts.</li><li>Build a bigger fact from known ones: 12 × 3 = 30 + 6.</li></ol>
<h4>Watch for</h4><ul><li><b>Divides the wrong way</b> (3 ÷ 18): “Start with the total. Show me the groups of 3.”</li><li><b>Counts all 12 groups one by one:</b> “Use 10 × 3. Then 2 more 3s.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the groups, partner B says the × fact and the ÷ fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Steps of 2 or 4 on the track:</b> finger on each box, add 3.</li><li><b>Missing number by adding</b> (___ × 3 = 27 answered 24): “How many 3s make 27?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 7 × 3 21 or 24?” Then count in 3s to check.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the 3s track and counters visible.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 3s, groups of 3 to the × fact, and the linked ÷ fact. Leave the ★★★ stickers and 12 × 3 problems until the core facts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 groups of 3: 6 × 3 = 18 and 18 ÷ 3 = 6. Shows: links groups of 3 to × and ÷.</li><li>14 × 3 = 36 + 6 = 42. Shows: derives a fact from a known fact.</li></ul>
<h4>Show call</h4><p>Show 19 × 3. “Use a fact you know to work it out.” Share two ways: 10 × 3 + 9 × 3 = 30 + 27, or 20 × 3 − 3 = 60 − 3. Both give 57.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ groups of 3 = ___ × 3 = ___.” “___ × 3 = ___, so ___ ÷ 3 = ___.”</p><h4>Support</h4><p>Counters and a 3s track on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base ten, play dirham coins (1, 5, 10, 25, 50 dh) and a bar model card on the table.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 3s from 12.",
        steps=["Read 12, 15, 18.", "Add 3 to 18.", "Write 21."],
        tools=[{"k": "numberline", "from": 12, "to": 21, "step": 1, "labels": [12, 15, 18], "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]], "marks": [{"at": 21, "show": "?"}], "answer": 21}, {"k": "multchart", "col": 3}],
        point="Counting in 3s adds 3 each time: 12, 15, 18, then 18 + 3 = 21.", say="“12, 15, 18… keep going.”",
        ell="Point to each number as the class says it. Frame: “After 18 comes ___.”",
        tier2="Count along a 3s track with a finger.",
        watch="19 (adding 1). Response: “18 and 3 more. Count on 3 fingers: 19, 20, 21.”",
        stuck="Gate: if counting in 3s is not secure, run the instructional assistant pre-teach (3s track, towers of 3) first."),
    _gd(intro="In this problem we find 5 × 3. It is 5 groups of 3.",
        steps=["Read 5 × 3 as 5 groups of 3.", "Count in 3s: 3, 6, 9, 12, 15.", "Write 15."],
        tools=[{"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        point="5 × 3 is 5 groups of 3: count in 3s five times, 3, 6, 9, 12, 15.", say="“5 groups of 3? How do you know?”",
        ell="Read “5 times 3” as “5 groups of 3”. Frame: “5 groups of 3 is ___.”",
        tier2="Count in 3s on fingers: 3, 6, 9, 12, 15.",
        watch="Writing 8 (5 + 3). Response: “Times means groups. 5 groups of 3. Count in 3s.”"),
    _gd(intro="In this problem we count the groups of 3.",
        steps=["Point to each group of 3.", "Count the groups: 1, 2, 3, 4.", "Write 4 × 3."],
        tools=[{"k": "equalgroups", "groups": 4, "each": 3}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
        point="Each circle is one group of 3, so the number of circles is the number of groups: 4 × 3.", say="“How many groups? How many in each?”",
        ell="Point to each plate: “one group of 3, two groups…” Frame: “There are ___ groups.”",
        tier2="Students touch each plate and tally one mark per plate.",
        watch="Answering 12 (the total). Response: “That is the counters. How many plates?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: groups of 3, multiple of 3, divide.", point="The 3 times table counts groups of 3. One array gives × facts and ÷ facts.",
                       ell="Pre-teach 3 words only: groups of 3, multiple of 3, divide. Say each word, students repeat, point to the track.",
                       student="“___ groups of 3 = ___ × 3 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build groups of 3 with counters. Keep the 3s track on the board all lesson.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write 4 facts. The array is 4 groups of 3.",
        steps=["Point down each column: a group of 3.", "Count in 3s: 3, 6, 9, 12. Write 4 × 3 = 12.", "Read the rows: 3 × 4 = 12.", "Divide: 12 ÷ 3 = 4 and 12 ÷ 4 = 3."],
        tools=[{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
        point="One array, four facts: two × and two ÷.", say="“If 4 × 3 = 12, what is 12 ÷ 3? How do you know?”",
        student="“4 × 3 = 12, 3 × 4 = 12, 12 ÷ 3 = 4, 12 ÷ 4 = 3.”",
        ell="Point to a column and say “a group of 3”, then the fact. Gesture “divide” as a hand cutting the array into groups.",
        tier2="Build the array with counters and slide each column apart to show 12 ÷ 3 = 4.",
        watch="Dividing the wrong way (3 ÷ 12). Response: “Start with the total, 12.”"),
    _gd(intro="In this problem we use 10 × 3 and 2 × 3 to find 12 × 3.",
        steps=["Find 10 groups of 3: 10 × 3 = 30.", "Find 2 more groups of 3: 2 × 3 = 6.", "Add: 30 + 6 = 36.", "Write 12 × 3 = 36."],
        tools=[{"k": "array", "rows": 3, "cols": 12, "split": 10}, {"k": "multchart", "col": 3, "hit": [12, 3]}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 3, "total": "?", "answer": 36}],
        point="Build a new fact from known facts: 12 × 3 = 10 × 3 + 2 × 3.", say="“You know 10 × 3. How can it help with 12 × 3?”",
        student="“10 × 3 = 30 and 2 × 3 = 6, so 12 × 3 = 36.”",
        ell="Point to the blue part (“10 groups”) and the yellow part (“2 more groups”). Frame: “10 × 3 is ___ and 2 × 3 is ___.”",
        tier2="Cover the yellow part, then uncover it.",
        watch="Counting all 12 groups one at a time. Response: “Use 10 × 3. Then 2 more 3s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count in 3s to fill the track.",
        steps=["Put your finger on 3.", "Add 3 for each box.", "Write the missing multiples of 3.", "Check: the last box is 36."],
        tools=[{"k": "numberline", "from": 0, "to": 36, "step": 3, "labels": [0, 3, 6, 12, 18, 27, 33]}, {"k": "multchart", "col": 3}],
        point="Count on in 3s: add 3 each time.", say="“What comes after 18? How do you know?”",
        ell="Count aloud together, pointing to each box. Frame: “___ and 3 more is ___.”",
        tier2="Finger on each box, say the number.",
        watch="Steps of 2 or 4. Response: “Finger on the box. Add 3.”"),
    _gd(intro="In this problem we count the counters in groups of 3.",
        steps=["Count the groups: 7.", "Each group has 3.", "Count in 3s to 21.", "Say: “7 groups of 3 = 7 × 3 = 21.”"],
        tools=[{"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "multchart", "col": 3, "hit": [7, 3]}],
        point="7 equal groups with 3 in each is 7 × 3: count in 3s seven times to 21.", say="“How many groups? How many in each?”", student="“7 groups of 3 = 7 × 3 = 21.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Touch each box while counting in 3s; stop at 15 and count on.",
        watch="Writing 7 as the answer. Response: “7 boxes. How many counters altogether?”"),
    _gd(intro="In this problem we shade the multiples of 3 on the 1 to 30 square.",
        steps=["Start at 3. Shade it.", "Add 3. Shade each multiple of 3.", "Stop at 30.", "Look for a pattern."],
        tools=[{"k": "hundred", "end": 100, "window": [1, 30], "label": "1 to 30 square"}, {"k": "hundred", "end": 100, "window": [1, 30], "multiples": 3, "label": "1 to 30 square: multiples of 3"}],
        point="Every third number is a multiple of 3, because we add 3 each time: the shading makes a pattern.", say="“What pattern do you see?”",
        ell="Pre-teach “pattern” and “shade” by showing one square shaded. Frame: “I see ___.”",
        tier2="Count in 3s aloud while shading. Tap 1, 2, then shade 3.",
        watch="Shading every 3rd square from 1 (1, 4, 7). Response: “Start at 3. Is 1 a multiple of 3?”"),
    _gd(intro="In this problem we find the missing numbers with groups of 3.",
        steps=["___ × 3 = 27: count in 3s to 27.", "Count the groups: 9.", "18 ÷ 3: how many groups of 3 in 18? 6.", "3 × ___ = 30: 10 groups of 3."],
        tools=[{"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "all"}],
        point="× and ÷ are inverse: 9 groups of 3 make 27, so 27 ÷ 3 = 9; use the × fact to find the missing number.", say="“How many 3s make 27?”",
        ell="Read “÷” as “shared into groups of”. Frame: “___ groups of 3 make 27.”",
        tier2="Count in 3s on fingers and keep the 3s track in view.",
        watch="Answering 24 for ___ × 3 = 27. Response: “How many 3s make 27? Count them.”",
        stuck="Count in 3s on fingers to 27 and count the fingers."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the × fact for 5 groups of 3.",
        steps=["Count the groups: 5.", "Count the counters in one group: 3.", "Count in 3s to the total: 15.", "Write 5 groups of 3 = 5 × 3 = 15."],
        tools=[{"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        point="5 equal groups with 3 in each is 5 × 3: count in 3s five times to 15.",
        tell="“The answer is all the counters, not the number of groups.”",
        ell="Students read the stem aloud with a partner: “5 groups of 3 = ___.”",
        tier2="Build 5 groups of 3 with counters.",
        watch="Writing 5 as the answer. Response: “5 is the groups. How many altogether?”"),
    _gd(intro="In this problem we count in 3s from 0 to fill the track.",
        steps=["Read 0, 3, 6.", "Add 3 each time: 9, 12.", "Check: 12 and 3 more is 15.", "Add 3 each time: 18, 21."],
        tools=[{"k": "numberline", "from": 0, "to": 21, "step": 3, "labels": [0, 3, 6, 15]}, {"k": "multchart", "col": 3}],
        point="Start at 0 and add 3 each time: 0, 3, 6, 9 ... each number is 3 more.",
        tell="“Every step is 3. Use the 15 to check you are right.”",
        ell="Count aloud: “0, 3, 6, ___.” Point to each box.",
        tier2="Give the 3s track to copy from, or a number line to jump on.",
        watch="Missing 12 after 9. Response: “9 and 3 more is…? Then check: 12 and 3 more is 15.”"),
    _gd(intro="In this problem we find 2 × 3, 6 × 3 and 10 × 3.",
        steps=["Read 2 × 3 as 2 groups of 3.", "Count in 3s: 6.", "Do the same for 6 × 3 and 10 × 3."],
        tools=[{"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "ends"}],
        point="2 × 3 is double 3; 6 × 3 is double 3 × 3; 10 × 3 is 10 groups of 3 = 30. Known facts build new ones.",
        tell="“Times means groups. Count in 3s, do not add the numbers.”",
        ell="Frame: “___ groups of 3 is ___.” Say each one before writing.",
        tier2="Count in 3s on the track, one finger per group.",
        watch="10 × 3 = 13 (adding). Response: “10 groups of 3. Count in 3s 10 times.”"),
    _gd(intro="In this problem we write a × fact and a ÷ fact. The array has 3 rows of 5.",
        steps=["Count the rows: 3. Count the columns: 5.", "Write 5 × 3 = 15.", "Divide: start with the total, 15.", "Write 15 ÷ 3 = 5."],
        tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        point="★★ 5 columns of 3 make 15, so 5 × 3 = 15; shared into groups of 3 it makes 5 groups, so 15 ÷ 3 = 5.",
        tell="“All four facts use the same three numbers. ÷ facts start with the total.”",
        ell="Point to rows and columns. Frame: “15 shared into groups of 3 is ___.”",
        tier2="Give a fact family triangle with 15, 3, 5. Cover one number to find each fact.",
        watch="Only one or two facts. Response: “Turn it round. Now start with 15.”",
        reveals="Whether the student sees both × facts (commutative) and the inverse ÷ facts."),
    _gd(intro="In this problem we find the missing numbers. One fact has a 0.",
        steps=["___ ÷ 3 = 5: 5 groups of 3 is 15.", "3 × ___ = 24: count in 3s to 24.", "Count the groups: 8.", "___ × 3 = 0: 0 groups of 3 is 0."],
        tools=[{"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "ends"}],
        point="★★ × and ÷ are inverse: 5 groups of 3 make 15; 3 × 8 = 24; 0 groups of 3 is 0.",
        tell="“Look out for the 0. Zero groups of 3 is nothing.”",
        ell="Read “÷ 3” as “shared into groups of 3”. Frame: “___ groups of 3 make ___.”",
        tier2="Use the 3s track. For 0, show an empty plate: “0 groups of 3.”",
        watch="___ × 3 = 0 answered 3. Response: “3 groups of 3 is 9. What gives 0?”",
        reveals="Whether the student knows 0 groups of 3 is 0."),
    _gd(intro="In this problem we find the whole. The bar has 6 parts of 3.",
        steps=["Count the parts: 6.", "Each part is 3.", "Count in 3s to the total: 18."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        point="★★ The bar has 6 equal parts of 3, so the whole is 6 × 3 = 18.",
        tell="“Count the parts first. Every part is 3.”",
        ell="Point to “part”. Frame: “6 parts of 3 is ___.”",
        tier2="Count in 3s along the bar, touching each part.",
        watch="Writing 9 (6 + 3). Response: “That is adding. How many 3s?”"),
    _gd(intro="In this problem we compare. Who has more stickers: Mo or Eman?",
        steps=["Find Mo's total: 7 × 3 = 21.", "Find Eman's total: 3 × 9 = 27.", "Compare: 27 is greater than 21.", "Circle Eman."],
        tools=[{"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21, "item": "stickers", "label": "Mo: 7 packets of 3"}, {"k": "equalgroups", "groups": 3, "each": 9, "total": "?", "answer": 27, "item": "stickers", "label": "Eman: 3 packets of 9"}, {"k": "multchart", "col": 3, "hit": [9, 3]}],
        point="★★★ Work out each product first, then compare: 7 × 3 = 21 and 3 × 9 = 27, 27 is more.", student="“Eman has more. 27 is greater than 21.”",
        tell="“Find both totals before you choose. More packets does not always mean more stickers.”",
        ell="Pre-teach “packet” and “more”. Frame: “___ has more because ___ is greater than ___.”",
        tier2="Smaller numbers first: “Mo has 2 packets of 3, Eman has 1 packet of 9.” Use the 3s track.",
        watch="Choosing Mo because 7 packets is more. Response: “Count the stickers, not the packets.”",
        reveals="Uses × to solve a word problem. Skip if overloaded."),
    _gd(intro="In this problem we use 12 × 3 = 36 to find new facts.",
        steps=["Start at 36.", "13 × 3 is 1 more group of 3: 39.", "11 × 3 is 1 fewer group of 3: 33.", "15 × 3 is 3 more groups of 3: 45."],
        tools=[{"k": "array", "rows": 3, "cols": 13, "split": 12}, {"k": "multchart", "col": 3, "hit": [12, 3]}, {"k": "numberline", "from": 30, "to": 48, "step": 3, "labels": [36], "marks": [36]}],
        point="★★★ 13 × 3 is one more group of 3 than 12 × 3 (36 + 3); 11 × 3 is one fewer (36 − 3).", say="“One more 3? One fewer 3?”",
        tell="“Use 36. Add or take away a 3, do not start again.”",
        ell="Frame: “12 threes is 36. One more three is ___.”",
        tier2="Give a bar of 12 threes. Add or cover parts.",
        watch="Adding or taking 1 (37, 35). Response: “One more group of 3. How much is that?”",
        reveals="Using a known fact. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a × fact and a ÷ fact. The array has 6 groups of 3.",
        steps=["Count in 3s down the columns: 18.", "Write 6 × 3 = 18.", "Divide: start with the total, 18.", "Write 18 ÷ 3 = 6."],
        tools=[{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        point="6 groups of 3 make 18, so 6 × 3 = 18; the same array shared into groups of 3 gives 18 ÷ 3 = 6.",
        ell="Read the prompt aloud. Point to × and ÷.",
        tier2="Allow a fact family triangle with 18, 6, 3.",
        watch="Writing 3 ÷ 18. Response: “Start with the total.”",
        reveals="Links groups of 3 to × and ÷. Students who write 3 ÷ 18 need the array again."),
    _gd(intro="In this problem we use 12 × 3 = 36 to find 14 × 3.",
        steps=["Start at 36.", "14 × 3 is 2 more groups of 3.", "2 × 3 = 6.", "Add: 36 + 6 = 42."],
        tools=[{"k": "array", "rows": 3, "cols": 14, "split": 12}, {"k": "multchart", "col": 3, "hit": [12, 3]}],
        point="14 groups of 3 is 12 groups and 2 more groups, so 14 × 3 = 36 + 6 = 42.",
        ell="Point to the “2 more” label. Frame: “2 more threes is ___.”",
        tier2="Allow them to count in 3s from 36 on fingers.",
        watch="Writing 38 (adding 2). Response: “2 more groups of 3.”",
        reveals="Derives from a known fact: two more 3s is 6 more. Students who write 38 added 2, not 2 threes."),
]): p["guide"] = g
# sheet order: kept as written (the 1 to 30 square third), so if the last We Do must leave the sheet it is the
# "Complete" item (the same type is in You Do 5), not the only 3s pattern problem

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q=f'Circle the time.<div class="vis">{svg.clock(2, 0)}</div>{choices(["2 o’clock", "half past 2"])}', a="2 o’clock", slide="Circle the time: 2 o’clock or half past 2?", strand="Time", when="last term", calc=False),
    dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 10, 1, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="47 dirhams",
         slide="Count the money: 25 dh, 10 dh, 10 dh, 1 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q=f'Find the length.<div class="vis">{measure("pencil", 7, "cm", n=9, word=False)}</div><p class="frame">{BOX} cm</p>', a="7 cm",
         slide="How long is the pencil? ___ cm", strand="Length", when="last month", calc=False),
    dict(q=f'Ali has 34 stickers. Ali gets 25 more. Find how many now.<div class="vis">{svg.bar_model([34, 25], whole="?", unit=4)}</div><p class="frame">Ali has {BOX} stickers.</p>',
         a="59 stickers (34 + 25 = 59)", slide="Ali has 34 stickers. Ali gets 25 more. How many now?", strand="Word problems", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will count in 3s. We will use the 3 times table to multiply and divide."


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, ARR, BUN, MCH, CLK, MONEY, RUL, COL, PW, HUND


def _j3(n):
    return [[3 * i, 3 * i + 3, "+3"] for i in range(n)]


def _g3(n, item="counters"):
    return S([f"Make {n} groups of 3 {item}.", f"Count in 3s: {', '.join(str(3 * i) for i in range(1, n + 1))}."],
             [f"Draw {n} jumps of 3 on a number line.", f"You land on {3 * n}."], f"“{n} groups of 3 is {3 * n}. {n} × 3 = {3 * n}.”",
             [EQ(n, 3), MCH(3, n), NL(0, 3 * n, 3, labels="all", jumps=_j3(n))])


def _use12(n):
    extra = n - 12
    sign = "+" if extra > 0 else "−"
    return S([f"Make 12 groups of 3: 36.", f"{'Add' if extra > 0 else 'Take away'} {abs(extra)} more group{'s' if abs(extra) > 1 else ''} of 3: 36 {sign} {abs(extra) * 3} = {n * 3}."],
             [f"Draw an array: 3 rows of {n}. Split it after 12 columns.", f"12 × 3 = 36 and {abs(extra)} × 3 = {abs(extra) * 3}."], "“Use the fact you know. Add or take away groups of 3.”",
             [ARR(3, max(n, 12), split=min(n, 12)), NL(30, 48, 3, labels="all", marks=[36, n * 3])])


sup(L, {
    "prereq": [
        S(["Jump a counter on a number line in 3s: 12, 15, 18, 21."], ["Draw jumps of 3 from 12."], "“3 more each time.”",
          [NL(12, 21, 1, labels=[12, 15, 18, 21], jumps=[[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]])]),
        _g3(5), _g3(4),
    ],
    "ido": [S(["Build an array: 4 columns of 3 counters.", "Count: 12. Turn it: 3 rows of 4, still 12.", "Share 12 into groups of 3: 4. Into groups of 4: 3."],
              ["Draw the array. Write 4 × 3, 3 × 4, 12 ÷ 3, 12 ÷ 4."], "“One array, 4 facts.”", [ARR(3, 4), MCH(3, 4)]),
            S(["Make 10 groups of 3: 30. Make 2 more groups of 3: 6.", "Put them together: 36."], ["Draw an array 3 × 12. Split it after 10 columns.", "30 + 6 = 36."],
              "“12 is 10 and 2.”", [ARR(3, 12, split=10), MCH(3, 12)])],
    "wedo": [S(["Jump in 3s on a floor number line from 0 to 36.", "Say the missing numbers: 9, 15, 21, 24, 30, 36."], ["Draw jumps of 3. Write each number."],
               "“3 more each time.”", [NL(0, 36, 3, labels="all", jumps=_j3(12)), MCH(3)]),
             _g3(7),
             S(["Put a counter on every 3rd square of a 1 to 30 square: 3, 6, 9 ...", "Say them as you go."], ["Shade 3, 6, 9 ... 30."], "“Skip 2, shade the 3rd.”",
               [HUND(window=[1, 30], multiples=3)]),
             S(["Count in 3s on fingers to 27: 9 fingers.", "Share 18 into 3s: 6 groups. Count in 3s to 30: 10."], ["Use a 3s number line for each one."], "“Count in 3s to find the missing number.”",
               [MCH(3), NL(0, 30, 3, labels="all")])],
    "youdo": [_g3(5),
              S(["Jump in 3s from 0: 3, 6, 9, 12, 15, 18, 21."], ["Draw jumps of 3. Write the missing numbers."], "“3 more each time.”",
                [NL(0, 21, 3, labels="all", jumps=_j3(7)), MCH(3)]),
              S(["Make 2, 6 and 10 groups of 3.", "Count each: 6, 18, 30."], ["Draw a 3s number line. Mark 2, 6 and 10 jumps."], "“Count in 3s.”",
                [MCH(3), NL(0, 30, 3, labels="all", marks=[6, 18, 30])]),
              S(["Build an array: 3 rows of 5.", "5 × 3 = 15. Share 15 into groups of 3: 5."], ["Draw the array. Write a × fact and a ÷ fact."], "“One array, a × and a ÷ fact.”",
                [ARR(3, 5), MCH(3, 5)]),
              S(["5 groups of 3: 15. 8 groups of 3: 24.", "0 groups of 3: nothing. 0."], ["Use a 3s number line for each one."], "“How many 3s?”",
                [MCH(3), NL(0, 24, 3, labels="all", marks=[15, 24])]),
              _g3(6),
              S(["Make 7 packets of 3 stickers: 21.", "Make 3 packets of 9: 27. Eman has more."], ["Draw 7 groups of 3 and 3 groups of 9. Compare 21 and 27."],
                "“Find both, then compare.”", [EQ(7, 3, item="stickers"), EQ(3, 9, item="stickers")]),
              S(["Make 12 groups of 3: 36.", "Add 1 group: 39. Take 1 group: 33. 15 groups: 36 + 9 = 45."], ["Draw an array 3 × 12. Add or cover columns."],
                "“Use 12 × 3. Add or take away 3s.”", [ARR(3, 13, split=12), MCH(3, 12)])],
    "exit": [S(["Build an array: 6 columns of 3.", "6 × 3 = 18. Share 18 into 3s: 6."], ["Draw the array. Write a × fact and a ÷ fact."], "“One array, a × and a ÷ fact.”",
               [ARR(3, 6), MCH(3, 6)]),
             _use12(14)],
})

warm(L, [
    W("In this box we read the time.", ["The long hand points to 12: o’clock.", "The short hand points to 2.", "2 o’clock."], "When the long hand points to 12, it is o’clock.",
      "Frame: “It is ___ o’clock.”", "Use a real clock.", "Saying half past 2. Response: “The long hand is on 12.”", [CLK("2:00", digital=False, hands=True)],
      S(["Set a toy clock: long hand on 12, short hand on 2."], ["Draw a clock with the long hand on 12."], "“Long hand on 12: o’clock.”", [CLK("2:00", digital=False, hands=True)])),
    W("In this box we count the money.", ["Start with 25.", "Count on: 35, 45, 46, 47.", "Write 47 dirhams."], "Count the biggest coins first, then count on.",
      "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.", "Writing 5 (coins). Response: “Read the value on each coin.”",
      [MONEY(coins=[25, 10, 10, 1, 1])],
      S(["Lay out 25, 10, 10, 1 and 1 dh.", "Count on: 25, 35, 45, 46, 47."], ["Draw the coins. Jump on a number line."], "“Big coins first. Count on.”",
        [MONEY(coins=[25, 10, 10, 1, 1]), NL(20, 50, 5, marks=[25, 35, 45, 47])])),
    W("In this box we measure the pencil.", ["Put one end on 0.", "Read the number at the other end.", "7 cm."], "Start at 0, count the cm spaces.",
      "Frame: “The pencil is ___ cm long.”", "Measure a real pencil.", "Starting at 1. Response: “Line up the end with 0.”", [RUL(7, obj="pencil")],
      S(["Lay a real pencil on a ruler at 0.", "Count the cm spaces: 7."], ["Draw a ruler line. Shade 7 spaces."], "“Start at 0. Count the spaces.”", [RUL(7, obj="pencil")])),
    W("In this box we add 25 stickers to 34.", ["34 + 25.", "Ones: 4 + 5 = 9. Tens: 3 + 2 = 5.", "59 stickers."], "Put together: add.",
      "Frame: “Ali has ___ stickers now.”", "Build 34 and 25 with base 10.", "Subtracting. Response: “Put together: add.”", [COL("+", 34, 25), PW("?", [34, 25], "stickers", answer=59)],
      S(["Build 34 and 25. Count the tens: 5. Count the ones: 9."], ["Draw a bar of 34 and a bar of 25 end to end. The whole is 59."], "“More stickers: add.”",
        [BUN(59), PW("?", [34, 25], "stickers", answer=59)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Equal groups of 3 first, then the array, then the multiplication chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "clock", "time": "2:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [2]}],
        [{"k": "coins", "coins": [25, 10, 10, 1, 1]}, {"k": "numberline", "from": 20, "to": 50, "step": 5, "labels": "all", "marks": [25, 35, 45, 47]}, {"k": "pvchart", "digits": 25}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "jumps": [[0, 7, "7 cm"]]}],
        [{"k": "column", "op": "+", "a": 34, "b": 25}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25], "unit": "stickers", "answer": 59}, {"k": "bundles", "tens": 5, "ones": 9}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 3}, {"k": "countingstick", "step": 3}, {"k": "numberline", "from": 12, "to": 21, "step": 1, "labels": [12, 15, 18], "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]], "marks": [{"at": 21, "show": "?"}], "answer": 21}],
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "array", "rows": 5, "cols": 3}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        [{"k": "equalgroups", "groups": 4, "each": 3}, {"k": "array", "rows": 4, "cols": 3}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
        [{"k": "equalgroups", "groups": 3, "each": 12, "total": "?", "answer": 36}, {"k": "array", "rows": 3, "cols": 12, "split": 10}, {"k": "multchart", "col": 3, "hit": [12, 3]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 12, "each": 3, "total": "?", "answer": 36}, {"k": "array", "rows": 12, "cols": 3}, {"k": "multchart", "col": 3}],
        [{"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "array", "rows": 7, "cols": 3}, {"k": "multchart", "col": 3, "hit": [7, 3]}],
        [{"k": "hundred", "end": 100, "window": [1, 30], "label": "1 to 30 square"}, {"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"], [24, 27, "+3"], [27, 30, "+3"]]}],
        [{"k": "multchart", "col": 3}, {"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "all"}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "array", "rows": 5, "cols": 3}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        [{"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "array", "rows": 7, "cols": 3}, {"k": "multchart", "col": 3}],
        [{"k": "multchart", "col": 3}, {"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "ends"}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        [{"k": "multchart", "col": 3}, {"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "ends"}],
        [{"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "array", "rows": 6, "cols": 3}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        [{"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21, "item": "stickers", "label": "Mo: 7 packets of 3"}, {"k": "array", "rows": 7, "cols": 3}, {"k": "multchart", "col": 3, "hit": [9, 3]}],
        [{"k": "equalgroups", "groups": 3, "each": 13, "total": "?", "answer": 39}, {"k": "array", "rows": 3, "cols": 13, "split": 12}, {"k": "multchart", "col": 3, "hit": [12, 3]}],
    ],
    "exit": [
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        [{"k": "equalgroups", "groups": 3, "each": 14, "total": "?", "answer": 42}, {"k": "array", "rows": 3, "cols": 14, "split": 12}, {"k": "multchart", "col": 3, "hit": [12, 3]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "clock", "time": "2:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [2]}),
        ({"k": "coins", "coins": [25, 10, 10, 1, 1]}, {"k": "numberline", "from": 20, "to": 50, "step": 5, "labels": "all", "marks": [25, 35, 45, 47]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "jumps": [[0, 7, "7 cm"]]}),
        ([{"k": "base10", "a": 34, "b": 25, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 4}], {"k": "partwhole", "whole": "?", "parts": [34, 25], "answer": 59}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 12, "to": 21, "step": 1, "labels": [12, 15, 18], "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]], "marks": [{"at": 21, "show": "?"}], "answer": 21}, {"k": "multchart", "col": 3}),
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 3}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ({"k": "array", "rows": 3, "cols": 12, "showTotal": True, "split": 10}, {"k": "equalgroups", "groups": 3, "each": 12, "total": "?", "answer": 36}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 36, "step": 3, "labels": [0, 3, 6, 12, 18, 27, 33]}, {"k": "multchart", "col": 3}),
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "numberline", "from": 0, "to": 21, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]]}),
        ({"k": "hundred", "window": [1, 30], "multiples": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"], [24, 27, "+3"], [27, 30, "+3"]]}),
        ({"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}),
        ({"k": "numberline", "from": 0, "to": 21, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]]}, {"k": "multchart", "col": 3}),
        ({"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "ends"}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ({"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "ends"}),
        ({"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"]]}),
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21, "item": "stickers"}, {"k": "multchart", "col": 3, "hit": [9, 3]}),
        ({"k": "array", "rows": 3, "cols": 13, "showTotal": True, "split": 12}, {"k": "equalgroups", "groups": 3, "each": 13, "total": "?", "answer": 39}),
    ],
    "exit": [
        ({"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}),
        ({"k": "array", "rows": 3, "cols": 14, "showTotal": True, "split": 12}, {"k": "equalgroups", "groups": 3, "each": 14, "total": "?", "answer": 42}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='word', prompt="Show the card: 2 o'clock or half past 2?", choices=["2 o'clock", 'half past 2'], answer="2 o'clock", correct_when="Shows 2 o'clock: 2 o'clock", tool={'k': 'clock', 'time': '2:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['37 dirhams', '47 dirhams', '57 dirhams'], answer='47 dirhams', correct_when='Points to or taps 47 dirhams: 47 dirhams', tool={'k': 'coins', 'coins': [25, 10, 10, 1, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 cm (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 7, 'object': 'pencil'}),
        dict(mode='hold_up', card='number', prompt='Show how many now with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 stickers (the number cards): 59 stickers (34 + 25 = 59)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [34, 25], 'unit': 'stickers', 'answer': 59}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 21', tool={'k': 'multchart', 'col': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 3}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='4 × 3 = 12, 3 × 4 = 12, 12 ÷ 3 = 4, 12 ÷ 4 = ___.', correct_when='Says it (or points while the adult says it): 4 × 3 = 12, 3 × 4 = 12, 12 ÷ 3 = 4, 12 ÷ 4 = 3', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 3 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 10 × 3 = 30, 2 × 3 = 6, so 12 × 3 = 36', tool={'k': 'equalgroups', 'groups': 3, 'each': 12, 'total': '?', 'answer': 36}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the missing numbers.', frame='The missing numbers are ___, ___, ___, ___.', correct_when='Says them (or points while the adult says them): 9, 15, 21, 24, 30, 36', tool={'k': 'equalgroups', 'groups': 12, 'each': 3, 'total': '?', 'answer': 36}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 after the steps: 7 groups of 3. 7 × 3 = 21', tool={'k': 'equalgroups', 'groups': 7, 'each': 3, 'total': '?', 'answer': 21}),
        dict(mode='build', prompt='Use the 100 square to show the 3 times table.', correct_when='Builds it: 3, 6, 9, 12, 15, 18, 21, 24, 27, 30', tool={'k': 'hundred', 'end': 100, 'window': [1, 30], 'label': '1 to 30 square'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '9 and ___ and ....', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '9 and 6 and ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 9 · 6 · 10', tool={'k': 'multchart', 'col': 3}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: 5 groups of 3. 5 × 3 = 15', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 9, 12, 18, 21', tool={'k': 'equalgroups', 'groups': 7, 'each': 3, 'total': '?', 'answer': 21}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 3 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 · 18 · 30', tool={'k': 'multchart', 'col': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 5 × 3 = 15 (or 3 × 5 = 15), 15 ÷ 3 = 5 (or 15 ÷ 5 = 3)', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '15 and ___ and ....', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '15 and 8 and ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 15 · 8 · 0', tool={'k': 'multchart', 'col': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 3 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'equalgroups', 'groups': 6, 'each': 3, 'total': '?', 'answer': 18}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 3 with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 21 · 27 · Eman', tool={'k': 'equalgroups', 'groups': 7, 'each': 3, 'total': '?', 'answer': 21, 'item': 'stickers', 'label': 'Mo: 7 packets of 3'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 15 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 39 · 33 · 45', tool={'k': 'equalgroups', 'groups': 3, 'each': 13, 'total': '?', 'answer': 39}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 6 × 3 = 18 (or 3 × 6 = 18), 18 ÷ 3 = 6 (or 18 ÷ 6 = 3)', tool={'k': 'array', 'rows': 3, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 14 × 3 with your number cards.', choices=[41, 42, 43], answer=42, correct_when='Shows 42 (the number cards): 36 + 6 = 42', tool={'k': 'equalgroups', 'groups': 3, 'each': 14, 'total': '?', 'answer': 42}),
    ],
})
