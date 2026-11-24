"""G2 · The 3 times-table.
Sources: WRM Y3 Autumn Block 3 Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: equal groups of 3, arrays of 3s
(an extra group in yellow to show "one more 3"), a 3s number track and a 1 to 30 square."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g2_mult import (cols_array, groups, array, facts4, track4, hsq, bar, label, roomy, pw, vis, frame, sentence, BLUE, RED, GRN, YEL)


def mult():
    return frame(f'{BOX} × {BOX} = {BOX}')


L = dict(
    id="G2_The_3_times_table", warm_h=30, check_h=48,
    tools=["counters", "numberline", "hundred", "multchart"],
    grade="Grade 2",
    title="The 3 times-table",
    ican="I can count in 3s and use the 3 times-table to multiply and divide.",
    ccss="2.OA.C.4, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 8",
    warm_domains=["Number", "Add", "Money", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">59 = {SBOX} tens {SBOX} ones</p>', a="5 tens 9 ones", slide="59 = ___ tens ___ ones"),
             high=dict(q=f'<p class="big">706 = 700 + {SBOX}</p>', a="6", slide="706 = 700 + ___")),
        dict(low=dict(q=f'<p class="big">9 + 4 = {SBOX}</p>', a="13", slide="9 + 4 = ___"),
             high=dict(q=f'<p class="big">38 + 5 = {SBOX}</p>', a="43", slide="38 + 5 = ___")),
        dict(low=dict(q=f'2 dimes and 3 pennies = {SBOX}¢', a="23¢", slide="2 dimes and 3 pennies = ___¢"),
             high=dict(q=f'A quarter and 2 dimes = {SBOX}¢', a="45¢", slide="A quarter and 2 dimes = ___¢")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["50 minutes", "1 hour"])}', a="1 hour (60 minutes)", slide="Which is longer: 50 minutes or 1 hour?"),
             high=dict(q=f'<p class="big">half an hour = {SBOX} minutes</p>', a="30", slide="Half an hour = ___ minutes")),
    ],
    prereq=[
        dict(q=f'Count in 3s.<p class="big">12, 15, 18, {SBOX}</p>', a="21", slide="Count in 3s: 12, 15, 18, ___"),
        dict(q=f'<p class="big">5 × 3 = {SBOX}</p>', a="15", slide="5 × 3 = ___"),
        dict(q=f'How many groups of 3?<div class="vis">{groups(4, 3, r=8)}</div><p class="big">{SBOX} × 3</p>', a="4", slide="How many groups of 3?"),
    ],
    intro=dict(
        vocab=[("groups of 3", "3 in each group"), ("multiple of 3", "a number in the 3 times-table"), ("divide", "share into equal groups")],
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
        dict(prompt="How many counters?", svg=groups(7, 3, r=9, per_row=4, shape="box", color=GRN), work=sentence(3),
             a="7 groups of 3. 7 × 3 = 21",
             notes="ASK: 'How many groups? How many in each?' Count in 3s together. Partners say: '7 groups of 3 = 7 × 3 = 21.'"),
        dict(prompt="Shade the 3 times-table.", wide=True, svg=roomy(hsq(30, write=True)), work="",
             a="3, 6, 9, 12, 15, 18, 21, 24, 27, 30",
             notes="Count in 3s while students shade. ASK: 'What pattern do you see?' (a diagonal pattern; odd, even, odd, even)."),
        dict(prompt="Complete.", work=frame(f'{BOX} × 3 = 27') + frame(f'18 ÷ 3 = {BOX}') + frame(f'3 × {BOX} = 30'),
             a="9 · 6 · 10",
             notes="Cold call: 'How many 3s make 27? Count in 3s on your fingers.' For 18 ÷ 3: 'How many groups of 3 in 18?' (6). SAY: 'Use the × fact to find the ÷ fact.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=groups(5, 3, r=10, color=YEL), work=sentence(3), a="5 groups of 3. 5 × 3 = 15"),
        dict(stars=1, prompt="Count in 3s. Fill in the missing numbers.", svg=track4(["0", "3", "6", "", "", "15", "", ""], per_row=4),
             work="", a="9, 12, 18, 21"),
        dict(stars=1, prompt="Complete.", work=frame(f'2 × 3 = {BOX}') + frame(f'6 × 3 = {BOX}') + frame(f'10 × 3 = {BOX}'), a="6 · 18 · 30"),
        dict(stars=2, prompt="Write two × and two ÷ facts.", svg=array(3, 5, r=11, gap=30, color=RED), work=facts4(),
             a="3 × 5 = 15, 5 × 3 = 15, 15 ÷ 3 = 5, 15 ÷ 5 = 3"),
        dict(stars=2, prompt="Complete.", work=frame(f'{BOX} ÷ 3 = 5') + frame(f'3 × {BOX} = 24') + frame(f'{BOX} × 3 = 0'), a="15 · 8 · 0"),
        dict(stars=2, prompt="Work out the missing value.", svg=bar(3, 6, None, w=300), work=frame(f'6 × 3 = {BOX}'), a="18"),
        dict(stars=3, prompt="Mo has 7 packets of 3 stickers. Eva has 3 packets of 9 stickers. Who has more?",
             work=frame(f'Mo: 7 × 3 = {BOX}') + frame(f'Eva: 3 × 9 = {BOX}') + choices(["Mo", "Eva"]), a="21 · 27 · Eva"),
        dict(stars=3, prompt="Use 12 × 3 = 36 to work these out.",
             work=frame(f'13 × 3 = {BOX}') + frame(f'11 × 3 = {BOX}') + frame(f'3 × 15 = {BOX}'), a="39 · 33 · 45"),
    ],
    exit=[
        dict(wide=True, prompt="An array has 6 groups of 3. Write two × and two ÷ facts.",
             work=vis(label(cols_array(3, 6, r=11, gap=30), "6 columns of 3", 22)) + facts4(),
             a="6 × 3 = 18, 3 × 6 = 18, 18 ÷ 3 = 6, 18 ÷ 6 = 3"),
        dict(wide=True, prompt="Use 12 × 3 = 36 to find 14 × 3.",
             work=vis(label(cols_array(3, 14, extra=2, r=7, gap=19), "12 groups of 3, then 2 more", 20)) + frame(f'14 × 3 = 36 + {BOX} = {BOX}'),
             a="36 + 6 = 42"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 8 · The 3 times-table"
L["guide_url"] = "https://drive.google.com/file/d/1BJG6GDy1hZUj-JYWl-jyWaYGFnejjsoN/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The 3 times-table counts groups of 3; one array gives two × facts and two ÷ facts, and known facts build new ones: “___ groups of 3 = ___ × 3 = ___.”</p>
<div class="dnm"><b>Do not miss:</b> count in 3s from a group, read the array both ways, and use × to find ÷ (6 × 3 = 18, so 18 ÷ 3 = 6). Use 10 × 3 to find bigger facts.</div>
<h4>Key model</h4><p>Equal groups of 3, arrays of 3s, the 3s track and the 1 to 30 square.</p>
<h4>Avoid</h4><p>Chanting the table with no picture behind it. Dividing the wrong way round (3 ÷ 18).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, money, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 3s from 12.</li><li>Recall 5 × 3.</li><li>Count groups of 3.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 3s is not secure, the table has no anchor. Run the TA pre-teach first: count in 3s on a track and build towers of 3.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>groups of 3</b> = 3 in each group</li><li><b>multiple of 3</b> = a number in the 3 times-table</li><li><b>divide</b> = share into equal groups</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 3? Write that as ___ × 3.”</li><li>“If 6 × 3 = 18, what is 18 ÷ 3? How do you know?”</li><li>“You know 10 × 3. How can it help with 12 × 3?”</li></ul>
<h4>Routine</h4><p>Count it in 3s, read the array, say the × fact, then the ÷ fact. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on in 3s along the track: each jump is 3 more.</li><li>Read an array both ways (4 × 3 = 3 × 4).</li><li>From one array, write two × and two ÷ facts.</li><li>Build a bigger fact from known ones: 12 × 3 = 30 + 6.</li></ol>
<h4>Watch for</h4><ul><li><b>Divides the wrong way</b> (3 ÷ 18): “Start with the total. Show me the groups of 3.”</li><li><b>Counts all 12 groups one by one:</b> “Use 10 × 3. Then 2 more 3s.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the groups, partner B says the × fact and the ÷ fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Steps of 2 or 4 on the track:</b> finger on each box, add 3.</li><li><b>Missing number by adding</b> (___ × 3 = 27 answered 24): “How many 3s make 27?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 7 × 3 21 or 24?” Then count in 3s to check.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the 3s track and counters visible.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 3s, groups of 3 to the × fact, and the linked ÷ fact. Leave the ★★★ stickers and 12 × 3 problems until the core facts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 groups of 3: 6 × 3 = 18, 3 × 6 = 18, 18 ÷ 3 = 6, 18 ÷ 6 = 3. Shows: links groups of 3 to × and ÷.</li><li>14 × 3 = 36 + 6 = 42. Shows: derives a fact from a known fact.</li></ul>
<h4>Show call</h4><p>Show 19 × 3. “Use a fact you know to work it out.” Share two ways: 10 × 3 + 9 × 3 = 30 + 27, or 20 × 3 − 3 = 60 − 3. Both give 57.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ groups of 3 = ___ × 3 = ___.” “___ × 3 = ___, so ___ ÷ 3 = ___.”</p><h4>Support</h4><p>Counters and a 3s track on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base ten, real coins and a clock on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 3s from 12.", say="“12, 15, 18… keep going.”",
        ell="Point to each number as the class says it. Frame: “After 18 comes ___.”",
        tier2="Count along a 3s track with a finger.",
        watch="19 (adding 1). Response: “18 and 3 more. Count on 3 fingers: 19, 20, 21.”",
        stuck="Gate: if counting in 3s is not secure, run the TA pre-teach (3s track, towers of 3) first."),
    _gd(point="Recall 5 × 3.", say="“5 groups of 3? How do you know?”",
        ell="Read “5 times 3” as “5 groups of 3”. Frame: “5 groups of 3 is ___.”",
        tier2="Count in 3s on fingers: 3, 6, 9, 12, 15.",
        watch="Writing 8 (5 + 3). Response: “Times means groups. 5 groups of 3. Count in 3s.”"),
    _gd(point="Count the groups of 3.", say="“How many groups? How many in each?”",
        ell="Point to each plate: “one group of 3, two groups…” Frame: “There are ___ groups.”",
        tier2="Students touch each plate and tally one mark per plate.",
        watch="Answering 12 (the total). Response: “That is the counters. How many plates?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The 3 times-table counts groups of 3. One array gives × facts and ÷ facts.",
                       ell="Pre-teach 3 words only: groups of 3, multiple of 3, divide. Say each word, students repeat, point to the track.",
                       student="“___ groups of 3 = ___ × 3 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build groups of 3 with counters. Keep the 3s track on the board all lesson.")
for p, g in zip(L["ido"], [
    _gd(point="One array, four facts: two × and two ÷.", say="“If 4 × 3 = 12, what is 12 ÷ 3? How do you know?”",
        student="“4 × 3 = 12, 3 × 4 = 12, 12 ÷ 3 = 4, 12 ÷ 4 = 3.”",
        ell="Point to a column and say “a group of 3”, then the fact. Gesture “divide” as a hand cutting the array into groups.",
        tier2="Build the array with counters and slide each column apart to show 12 ÷ 3 = 4.",
        watch="Dividing the wrong way (3 ÷ 12). Response: “Start with the total, 12.”"),
    _gd(point="Build a new fact from known facts: 12 × 3 = 10 × 3 + 2 × 3.", say="“You know 10 × 3. How can it help with 12 × 3?”",
        student="“10 × 3 = 30 and 2 × 3 = 6, so 12 × 3 = 36.”",
        ell="Point to the blue part (“10 groups”) and the yellow part (“2 more groups”). Frame: “10 × 3 is ___ and 2 × 3 is ___.”",
        tier2="Cover the yellow part, then uncover it.",
        watch="Counting all 12 groups one at a time. Response: “Use 10 × 3. Then 2 more 3s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count on in 3s: add 3 each time.", say="“What comes after 18? How do you know?”",
        ell="Count aloud together, pointing to each box. Frame: “___ and 3 more is ___.”",
        tier2="Finger on each box, say the number.",
        watch="Steps of 2 or 4. Response: “Finger on the box. Add 3.”"),
    _gd(point="Equal groups of 3 to a × fact.", say="“How many groups? How many in each?”", student="“7 groups of 3 = 7 × 3 = 21.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Touch each box while counting in 3s; stop at 15 and count on.",
        watch="Writing 7 as the answer. Response: “7 boxes. How many counters altogether?”"),
    _gd(point="Shade multiples of 3 and look for a pattern.", say="“What pattern do you see?”",
        ell="Pre-teach “pattern” and “shade” by showing one square shaded. Frame: “I see ___.”",
        tier2="Count in 3s aloud while shading. Tap 1, 2, then shade 3.",
        watch="Shading every 3rd square from 1 (1, 4, 7). Response: “Start at 3. Is 1 a multiple of 3?”"),
    _gd(point="Missing numbers and ÷ from × facts.", say="“How many 3s make 27?”",
        ell="Read “÷” as “shared into groups of”. Frame: “___ groups of 3 make 27.”",
        tier2="Count in 3s on fingers and keep the 3s track in view.",
        watch="Answering 24 for ___ × 3 = 27. Response: “How many 3s make 27? Count them.”",
        stuck="Count in 3s on fingers to 27 and count the fingers."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Groups of 3 to a × fact.",
        steps="1. Count the groups. 2. Count in one group. 3. Count in 3s to the total. 4. Write “groups × 3 = total”.",
        tell="“The answer is all the counters, not the number of groups.”",
        ell="Students read the stem aloud with a partner: “5 groups of 3 = ___.”",
        tier2="Build 5 groups of 3 with counters.",
        watch="Writing 5 as the answer. Response: “5 is the groups. How many altogether?”"),
    _gd(point="Count in 3s from 0.",
        steps="1. Read the numbers given. 2. Add 3 each time. 3. Check with the 15.",
        tell="“Every step is 3. Use the 15 to check you are right.”",
        ell="Count aloud: “0, 3, 6, ___.” Point to each box.",
        tier2="Give the 3s track to copy from, or a number line to jump on.",
        watch="Missing 12 after 9. Response: “9 and 3 more is…? Then check: 12 and 3 more is 15.”"),
    _gd(point="Key 3s facts: × 2, × 6, × 10.",
        steps="1. Read 2 × 3 as “2 groups of 3”. 2. Count in 3s. 3. Do the same for 6 and 10.",
        tell="“Times means groups. Count in 3s, do not add the numbers.”",
        ell="Frame: “___ groups of 3 is ___.” Say each one before writing.",
        tier2="Count in 3s on the track, one finger per group.",
        watch="10 × 3 = 13 (adding). Response: “10 groups of 3. Count in 3s 10 times.”"),
    _gd(point="★★ Array to four facts.",
        steps="1. Count rows and columns. 2. Write × both ways. 3. Start with the total: 15 ÷ 3 and 15 ÷ 5.",
        tell="“All four facts use the same three numbers. ÷ facts start with the biggest.”",
        ell="Point to rows and columns. Frame: “15 shared into groups of 3 is ___.”",
        tier2="Give a fact family triangle with 15, 3, 5. Cover one number to find each fact.",
        watch="Only one or two facts. Response: “Turn it round. Now start with 15.”",
        reveals="Whether the student sees the turnaround and the inverse."),
    _gd(point="★★ Missing numbers and × 0.",
        steps="1. Read each fact. 2. Count in 3s to find the missing number. 3. For × 3 = 0, think “how many groups make 0?”",
        tell="“Look out for the 0. Zero groups of 3 is nothing.”",
        ell="Read “÷ 3” as “shared into groups of 3”. Frame: “___ groups of 3 make ___.”",
        tier2="Use the 3s track. For 0, show an empty plate: “0 groups of 3.”",
        watch="___ × 3 = 0 answered 3. Response: “3 groups of 3 is 9. What gives 0?”",
        reveals="Whether the student knows 0 groups of 3 is 0."),
    _gd(point="★★ Bar model: 6 parts of 3.",
        steps="1. Count the parts. 2. Each part is 3. 3. Count in 3s to the total.",
        tell="“Count the parts first. Every part is 3.”",
        ell="Point to “part”. Frame: “6 parts of 3 is ___.”",
        tier2="Count in 3s along the bar, touching each part.",
        watch="Writing 9 (6 + 3). Response: “That is adding. How many 3s?”"),
    _gd(point="★★★ Compare two products.", student="“Eva has more. 27 is more than 21.”",
        steps="1. Find Mo's total: 7 × 3. 2. Find Eva's total: 3 × 9. 3. Compare. 4. Circle who has more.",
        tell="“Find both totals before you choose. More packets does not always mean more stickers.”",
        ell="Pre-teach “packet” and “more”. Frame: “___ has more because ___ is more than ___.”",
        tier2="Smaller numbers first: “Mo has 2 packets of 3, Eva has 1 packet of 9.” Use the 3s track.",
        watch="Choosing Mo because 7 packets is more. Response: “Count the stickers, not the packets.”",
        reveals="Uses × to solve a word problem. Skip if overloaded."),
    _gd(point="★★★ Derive from 12 × 3 = 36.", say="“One more 3? One less 3?”",
        steps="1. Start at 36. 2. 13 × 3 is one more 3. 3. 11 × 3 is one less 3. 4. 15 × 3 is three more 3s.",
        tell="“Use 36. Add or take away a 3, do not start again.”",
        ell="Frame: “12 threes is 36. One more three is ___.”",
        tier2="Give a bar of 12 threes. Add or cover parts.",
        watch="Adding or taking 1 (37, 35). Response: “One more group of 3. How much is that?”",
        reveals="Using a known fact. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Two × and two ÷ facts from 6 groups of 3.",
        ell="Read the prompt aloud. Point to × and ÷.",
        tier2="Allow a fact family triangle with 18, 6, 3.",
        watch="Writing 3 ÷ 18. Response: “Start with the total.”",
        reveals="Links groups of 3 to × and ÷. Students who write 3 ÷ 18 need the array again."),
    _gd(point="14 × 3 from 12 × 3.",
        ell="Point to the “2 more” label. Frame: “2 more threes is ___.”",
        tier2="Allow them to count in 3s from 36 on fingers.",
        watch="Writing 38 (adding 2). Response: “2 more groups of 3.”",
        reveals="Derives from a known fact: two more 3s is 6 more. Students who write 38 added 2, not 2 threes."),
]): p["guide"] = g
# sheet order: the 1 to 30 square last, as a full row
L["wedo"] = [L["wedo"][i] for i in (0, 1, 3, 2)]
