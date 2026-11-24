"""G2 · Add and subtract within 100 on a number line (jumps of tens and ones).
Custom CCSS lesson (#28), no White Rose step: 2.MD.B.6 and 2.NBT.B.5. Numbers adapted from MW4K Two-Digit Addition
(No Regrouping) and 2-Digit No Regrouping Subtraction Drills, redrawn as number lines. Lines have a mark for every 1
and taller labelled marks on the tens; jumps of 10 are big arcs, jumps of 1 small arcs (+ green / blue, − red /
purple). Students draw their own jumps on full-width lines with room above (defs/_g2_numberline.py)."""
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g2_numberline import nl, ones_line, hops, frame

DR = dict(room=44, draw=True)            # a line students draw jumps on


def jump_frame(sentence):
    return frame(f'Jump {BOX} tens and {BOX} ones. &nbsp; {sentence} = {BOX}')


def draw_line(a, b, start):
    return ones_line(a, b, dots=[start], **DR)


L = dict(
    id="G2_Add_and_subtract_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "pv10", "pv1", "rod"],
    grade="Grade 2",
    title="Add and subtract within 100 on a number line (jumps of tens and ones)",
    ican="I can add and subtract on a number line with jumps of tens and ones.",
    ccss="2.MD.B.6, 2.NBT.B.5",
    wrm="Custom CCSS lesson · #28",
    warm_domains=["Fractions", "Time", "Multiply", "Mass"],
    warm=[
        dict(low=dict(q=f'3 thirds = {SBOX} whole', a="1", slide="3 thirds = ___ whole"),
             high=dict(q=f'A quarter of 12 = {SBOX}', a="3", slide="A quarter of 12 = ___")),
        dict(low=dict(q=f'Half past 10 is 10:{SBOX}', a="30", slide="Half past 10 is 10:___"),
             high=dict(q=f'Quarter to 12 is 11:{SBOX}', a="45", slide="Quarter to 12 is 11:___")),
        dict(low=dict(q=f'<p class="big">3 × 10 = {SBOX}</p>', a="30", slide="3 × 10 = ___"),
             high=dict(q=f'<p class="big">4 × 7 = {SBOX}</p>', a="28", slide="4 × 7 = ___")),
        dict(low=dict(q=f'Which is <b>heavier</b>?{choices(["5 kg", "50 g"])}', a="5 kg", slide="Which is heavier: 5 kg or 50 g?"),
             high=dict(q=f'A school bag is about…{choices(["3 g", "3 kg", "300 kg"])}', a="3 kg", slide="A school bag is about 3 g, 3 kg or 300 kg?")),
    ],
    prereq=[
        dict(q=f'Count on in 10s.<p class="big">24, 34, 44, {SBOX}</p>', a="54", slide="Count on in 10s: 24, 34, 44, ___"),
        dict(q=f'<p class="big">23 = {SBOX} tens and {SBOX} ones</p>', a="2 tens and 3 ones", slide="23 = ___ tens and ___ ones"),
        dict(q=f'One jump of +1. {nl(35, 40, 5, labels=[35, 37, 40], jumps=[(37, 38, "+1")], dots=[37], W=300, fs=24)}<p class="big">37 + 1 = {SBOX}</p>', a="38",
             slide="One jump of +1 from 37. 37 + 1 = ___"),
    ],
    intro=dict(
        vocab=[("jump", "a move along the number line"), ("forwards", "+ : jump to bigger numbers"), ("backwards", "− : jump to smaller numbers")],
        svg=ones_line(40, 70, jumps=hops(41, [10, 10, 1]), dots=[41], draw=True),
        rule="Start at the first number. Split the other number into tens and ones. Jump the tens first, then the ones. + jumps forwards, − jumps backwards.",
        stem="Start at ___. Jump ___ tens and ___ ones. I land on ___.",
    ),
    ido=[
        dict(wide=True, prompt="34 + 23 = ?", svg=ones_line(30, 60, jumps=hops(34, [10, 10, 1, 1, 1]), dots=[34], draw=True),
             work=jump_frame("34 + 23"), a="2 tens and 3 ones · 34, 44, 54, 55, 56, 57 · 34 + 23 = 57",
             notes="SAY: 'Start at 34. Put a dot.' 'Split 23: 2 tens and 3 ones.' Draw two big jumps: '+10 to 44, +10 to 54.' Then three small jumps: '55, 56, 57.' SAY: 'I land on 57. 34 + 23 = 57.' Point out: tens first, big jumps; ones next, small jumps."),
        dict(wide=True, prompt="68 − 25 = ?", svg=ones_line(40, 70, jumps=hops(68, [-10, -10, -1, -1, -1, -1, -1]), dots=[68], draw=True),
             work=jump_frame("68 − 25"), a="2 tens and 5 ones · 68, 58, 48, 47, 46, 45, 44, 43 · 68 − 25 = 43",
             notes="SAY: 'Minus means jump backwards, to the smaller numbers.' Start at 68. 'Split 25: 2 tens and 5 ones.' Jump back 10: 58, 48. Then back 1 five times: 47, 46, 45, 44, 43. SAY: 'I land on 43.'"),
    ],
    wedo=[
        dict(wide=True, prompt="26 + 42 = ? Draw the jumps.", svg=draw_line(20, 70, 26),
             work=jump_frame("26 + 42"), a="4 tens and 2 ones · 36, 46, 56, 66, 67, 68 · 26 + 42 = 68",
             notes="ASK: 'Where do we start?' (26.) 'Split 42?' (4 tens, 2 ones.) Partner A draws the tens jumps saying each landing; partner B draws the ones. Check: 26 + 42 = 68."),
        dict(wide=True, prompt="74 − 12 = ? Draw the jumps back.", svg=draw_line(50, 80, 74),
             work=jump_frame("74 − 12"), a="1 ten and 2 ones · 64, 63, 62 · 74 − 12 = 62",
             notes="ASK: 'Forwards or backwards?' (Backwards, it is minus.) 'Split 12?' (1 ten, 2 ones.) Jump back to 64, then 63, 62. Partners say the stem: 'Start at 74. Jump 1 ten and 2 ones back. I land on 62.'"),
        dict(prompt="Write the number sentence for these jumps.", svg=ones_line(30, 60, jumps=hops(57, [-10, -10, -1, -1]), dots=[57], draw=True, W=440, fs=24),
             work=frame(f'{BOX} − {BOX} = {BOX}'), a="57 − 22 = 35",
             notes="ASK: 'Which way are the jumps going?' (Back, so minus.) 'How many tens? Ones?' (2 tens, 2 ones: 22.) 'Where did we land?' (35.) Cold call the sentence: 57 − 22 = 35."),
        dict(prompt="Ben has 45¢. Ben gets 30¢ more. How much does Ben have now? Draw the jumps.", svg=ones_line(40, 80, dots=[45], room=60, draw=True, W=440, fs=24),
             work=frame(f'45¢ + 30¢ = {BOX}¢'), a="3 jumps of 10: 55, 65, 75 · 45¢ + 30¢ = 75¢",
             notes="ASK: 'Does Ben get more or less money?' (More, so add, jump forwards.) '30 is 3 tens and 0 ones.' Jump 55, 65, 75. SAY: 'Ben has 75 cents.'"),
    ],
    youdo=[
        dict(stars=1, prompt="32 + 20 = ?", svg=ones_line(30, 60, jumps=hops(32, [10, 10]), dots=[32], draw=True, W=440, fs=24),
             work=frame(f'32 + 20 = {BOX}'), a="52"),
        dict(stars=1, prompt="14 + 20 = ? Draw the jumps.", svg=ones_line(10, 40, dots=[14], room=60, draw=True, W=440, fs=24),
             work=frame(f'14 + 20 = {BOX}'), a="24, 34 · 14 + 20 = 34"),
        dict(stars=1, prompt="56 − 20 = ? Draw the jumps back.", svg=ones_line(30, 60, dots=[56], room=60, draw=True, W=440, fs=24),
             work=frame(f'56 − 20 = {BOX}'), a="46, 36 · 56 − 20 = 36"),
        dict(stars=2, prompt="Write the number sentence for these jumps.", svg=ones_line(20, 60, jumps=hops(23, [10, 10, 10, 1, 1]), dots=[23], draw=True, W=440, fs=24),
             work=frame(f'{BOX} + {BOX} = {BOX}'), a="23 + 32 = 55"),
        dict(stars=2, wide=True, prompt="37 + 22 = ? Draw the jumps.", svg=draw_line(30, 60, 37),
             work=jump_frame("37 + 22"), a="2 tens and 2 ones · 47, 57, 58, 59 · 37 + 22 = 59"),
        dict(stars=2, wide=True, prompt="49 − 21 = ? Draw the jumps back.", svg=draw_line(20, 50, 49),
             work=jump_frame("49 − 21"), a="2 tens and 1 one · 39, 29, 28 · 49 − 21 = 28"),
        dict(stars=3, wide=True, prompt="38 + 25 = ? Draw the jumps.", svg=draw_line(30, 70, 38),
             work=jump_frame("38 + 25"), a="2 tens and 5 ones · 48, 58, 59, 60, 61, 62, 63 · 38 + 25 = 63"),
        dict(stars=3, wide=True, prompt="Sam says 65 − 13 = 78. Is Sam correct? Draw the jumps.", svg=draw_line(50, 80, 65),
             work=yes_no() + frame(f'65 − 13 = {BOX}'), a="No. Sam jumped forwards (65 + 13 = 78). Jump back: 55, 54, 53, 52 · 65 − 13 = 52"),
    ],
    exit=[
        dict(wide=True, prompt="43 + 25 = ? Draw the jumps.", svg=ones_line(40, 70, dots=[43], room=60, draw=True, W=440, fs=24),
             work=frame(f'43 + 25 = {BOX}'), a="2 tens and 5 ones · 53, 63, 64, 65, 66, 67, 68 · 43 + 25 = 68"),
        dict(wide=True, prompt="86 − 34 = ? Draw the jumps back.", svg=ones_line(60, 90, dots=[86], room=60, draw=True, W=440, fs=24),
             work=frame(f'86 − 34 = {BOX}'), a="3 tens and 4 ones · 76, 66, 56, 55, 54, 53, 52 · 86 − 34 = 52"),
    ],
)

# ---------- Guide (Awsaj custom, Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.B.6, 2.NBT.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add or subtract on a number line, start at the first number, split the other number into tens and ones, and jump the tens first, then the ones: “Start at ___. Jump ___ tens and ___ ones. I land on ___.”</p>
<div class="dnm"><b>Do not miss:</b> + jumps forwards (to bigger numbers), − jumps backwards. A jump of 10 lands on the same ones digit: 34, 44, 54.</div>
<h4>Key model</h4><p>A number line with a mark for every 1 and labelled tens. Big arcs for 10, small arcs for 1. A dot shows the start.</p>
<h4>Standards</h4><p>2.MD.B.6: represent sums and differences within 100 on a number line diagram. 2.NBT.B.5: add and subtract within 100 using place value.</p>
<h4>Avoid</h4><p>Counting every 1 from the start (34, 35, 36 …). Regrouping algorithms; this lesson is about jumps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, multiply, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 10s from any number: 24, 34, 44, 54.</li><li>Split a 2-digit number into tens and ones: 23 = 2 tens and 3 ones.</li><li>One jump of +1 on a number line.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count on in 10s from a number that is not a ten (24, 34, 44), the tens jumps fail. Practise on the hundred square first: put a finger on 24 and move down one row each time.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>jump</b> = a move along the number line</li><li><b>forwards</b> = + (to bigger numbers)</li><li><b>backwards</b> = − (to smaller numbers)</li></ul>
<h4>Teacher words</h4><ul><li>“Where do we start? Put a dot.”</li><li>“How many tens? How many ones?”</li><li>“Forwards or backwards?”</li><li>“Where did you land?”</li></ul>
<h4>Routine</h4><p>Dot the start, split the number, jump tens, jump ones, write the landing. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put a dot on the start number.</li><li>Split the other number into tens and ones.</li><li>Draw the big jumps of 10, saying each landing.</li><li>Draw the small jumps of 1.</li><li>Say and write the answer.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start as a jump:</b> “The dot is where we stand. The first jump lands on the next number.”</li><li><b>Jumps forwards for −:</b> “Minus goes back, to the smaller numbers.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws the tens jumps and says each landing; partner B draws the ones jumps; both say the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Jumps of 10 drawn as 10 small jumps:</b> “One big jump is 10. Use the labelled tens to check.”</li><li><b>Mixes tens and ones:</b> “Tens first, all of them. Then ones.”</li></ul>
<h4>If stuck</h4><p>Build the second number with rods and cubes. Move one rod for each big jump and one cube for each small jump.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the hundred square and the Learn line on display.</p>
<h4>Skip if overloaded</h4><p>Protect: tens jumps forwards and back, then tens and ones. Leave the ★★★ crossing a ten and Sam's error until jumps without crossing are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>43 + 25 = 68. Shows: tens then ones forwards.</li><li>86 − 34 = 52. Shows: tens then ones backwards.</li></ul>
<h4>Show call</h4><p>Show a student's 58 − 14 drawn forwards, landing on 72. “Which way should the jumps go? How do you know?” (Back: 48, 47, 46, 45, 44, so 58 − 14 = 44.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“Start at ___. Jump ___ tens and ___ ones. I land on ___.”</p><h4>Support</h4><p>Rods and cubes on the tables; a hundred square to check each jump of 10.</p>
<h4>SPED access (EE.2.MD.6: use a number line to add one more unit)</h4><p>Access version: jumps of +1 and +10 only, on a floor number line or a number path. Students step one more each time and say where they land.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock, a paper strip cut into thirds, 12 counters and a 1 kg bag on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 10s from a number that is not a ten.", say="“24, 34, 44… what comes next? What stays the same?”", ell="Choral count with a hand jump for each ten.",
        tier2="Finger on 24 on the hundred square; move down one row each time.", watch="Saying 45 (adding 1). Response: “The ones digit stays 4. Only the tens change.”",
        stuck="Gate: if this is not secure, practise on the hundred square before any number line work."),
    _gd(point="Split a 2-digit number into tens and ones.", say="“23: how many tens? How many ones?”", ell="Frame: “23 is ___ tens and ___ ones.”",
        tier2="Build 23 with 2 rods and 3 cubes.", watch="Writing 20 tens and 3 ones. Response: “Count the rods: just 2 tens.”"),
    _gd(point="One jump of +1 lands on the next number.", say="“Start at the dot. One small jump. Where do you land?”", ell="Teach “jump” with a hand hop.",
        tier2="Hop a finger from 37 to 38.", watch="Counting the dot as 1 and answering 37. Response: “The dot is where we stand. Jump to the next mark.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Start at the first number. Jump the tens, then the ones. + forwards, − backwards.",
                       ell="Pre-teach 3 words only: jump, forwards, backwards. Hop a hand forwards for + and backwards for −.",
                       student="“Start at ___. Jump ___ tens and ___ ones. I land on ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model with rods and cubes first: one rod for each big jump, one cube for each small jump. EE.2.MD.6 access: one more unit at a time on a floor number line.")
for p, g in zip(L["ido"], [
    _gd(point="Add with jumps: 34 + 23 is 2 jumps of 10, then 3 jumps of 1.", steps="1. Dot on 34. 2. Split 23: 2 tens, 3 ones. 3. Jump +10, +10. 4. Jump +1, +1, +1. 5. Say where you land.",
        say="“Start at 34. Jump 2 tens: 44, 54. Jump 3 ones: 55, 56, 57.”", student="“Start at 34. Jump 2 tens and 3 ones. I land on 57.”",
        ell="Point to each arc and chorus the landing number.", tier2="Build 23 with 2 rods and 3 cubes and move one piece per jump.",
        watch="Counting 23 single jumps of 1. Response: “Tens are big jumps. Use the labelled tens.”"),
    _gd(point="Subtract with jumps back: 68 − 25.", steps="1. Dot on 68. 2. Split 25: 2 tens, 5 ones. 3. Jump −10, −10. 4. Jump −1 five times.",
        say="“Minus means jump back. 58, 48. Then 47, 46, 45, 44, 43.”", student="“Start at 68. Jump 2 tens and 5 ones back. I land on 43.”",
        ell="Gesture: hand moves left for “back”. Students copy.", tier2="Cover the numbers above 68 with paper so only “back” is possible.",
        watch="Jumping forwards to 93. Response: “Minus goes back, to the smaller numbers.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Students draw the jumps: 26 + 42.", steps="1. Dot is on 26. 2. 42 = 4 tens and 2 ones. 3. Four big jumps. 4. Two small jumps.",
        say="“How many tens in 42? Draw them, then the ones.”", student="“Start at 26. Jump 4 tens and 2 ones. I land on 68.”",
        ell="Partners say each landing aloud: 36, 46, 56, 66.", tier2="Pre-draw the first tens jump; student continues.",
        watch="Landing on 30, 40 (jumping to the tens marks). Response: “From 26, +10 is 36. The ones digit stays 6.”"),
    _gd(point="Students draw jumps back: 74 − 12.", steps="1. Dot is on 74. 2. 12 = 1 ten and 2 ones. 3. One big jump back. 4. Two small jumps back.",
        say="“Forwards or backwards? How do you know?”", student="“It is minus, so I jump back.”", ell="Frame: “It is minus, so I jump ___.”",
        tier2="Forced choice: point left or right before drawing.", watch="Starting at 12. Response: “Start at the first number, 74.”"),
    _gd(point="Read backward jumps as a subtraction sentence.", say="“Which way are the jumps going? So + or −?”", student="“57 − 22 = 35.”",
        ell="Frame: “The jumps go back, so it is minus.”", tier2="Count the big jumps, then the small jumps, writing 2 and 2 under them.",
        watch="Writing 57 + 22. Response: “Look at the arrows: they point back.”"),
    _gd(point="A money story is an addition on the line: 45¢ + 30¢.", say="“Does Ben get more or less money? So forwards or backwards?”", student="“Ben has 75 cents.”",
        ell="Pre-teach “gets more” = add. Show a dime: 10 cents.", tier2="Use 3 real or paper dimes: one jump for each dime.",
        watch="Drawing 30 small jumps. Response: “30 cents is 3 dimes: 3 big jumps.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read tens jumps: 32 + 20.", steps="1. Find the dot: 32. 2. Count the big jumps: 2 tens. 3. Read where it lands.",
        tell="“Look at the dot. Each big jump is 10.”", ell="Frame: “32 + 20 = ___.”", tier2="Check on the hundred square: down 2 rows from 32.",
        watch="Answering 34 (jumps of 1). Response: “Big jumps are 10.”"),
    _gd(point="Draw tens jumps forwards: 14 + 20.", steps="1. Start at the dot. 2. 20 = 2 tens. 3. Draw 2 big jumps. 4. Write where you land.",
        tell="“Say each landing: 24, 34. The ones digit stays 4.”", ell="Frame: “Start at 14. Jump 2 tens. I land on ___.”", tier2="Give 2 rods to move.",
        watch="Landing on 20 and 30. Response: “From 14, +10 is 24.”"),
    _gd(point="Draw tens jumps back: 56 − 20.", steps="1. Start at the dot. 2. 20 = 2 tens. 3. Draw 2 big jumps back. 4. Write where you land.",
        tell="“Minus: jump back to smaller numbers.”", ell="Frame: “I jump back to ___.”", tier2="Hundred square: up 2 rows from 56.",
        watch="Jumping forwards to 76. Response: “Minus goes back.”"),
    _gd(point="★★ Read a jump picture as + sentence: 23 + 32.", steps="1. Start number. 2. Count tens jumps and ones jumps. 3. Write the number added. 4. Write the landing.",
        tell="“Count the big jumps and small jumps separately.”", ell="Frame: “___ + ___ = ___.”", tier2="Write 10 or 1 above each arc first.",
        watch="Writing 23 + 5 (counting arcs). Response: “Each big jump is worth 10.”"),
    _gd(point="★★ Tens then ones forwards: 37 + 22.", steps="1. Dot on 37. 2. 22 = 2 tens, 2 ones. 3. Big jumps. 4. Small jumps. 5. Write the answer.",
        tell="“Tens first, then ones. Check: 47, 57, then 58, 59.”", ell="Stem: “Start at ___. Jump ___ tens and ___ ones.”", tier2="Rods and cubes for 22.",
        watch="Jumping 2 tens only and forgetting the ones (57). Response: “22 has 2 ones too.”"),
    _gd(point="★★ Tens then ones back: 49 − 21.", steps="1. Dot on 49. 2. 21 = 2 tens, 1 one. 3. Big jumps back. 4. Small jump back.",
        tell="“Look out: which way do you jump for minus?”", ell="Frame: “I land on ___.”", tier2="Cover the numbers above 49.",
        watch="Answering 30 (jumping −1 then rounding). Response: “Say each landing: 39, 29, 28.”"),
    _gd(point="★★★ Crossing a ten with ones jumps: 38 + 25.", steps="1. Dot on 38. 2. Jump 2 tens: 48, 58. 3. Jump 5 ones: 59, 60, 61, 62, 63.",
        tell="“Look out: the ones jumps go past 60. Keep counting.”", ell="Say each landing aloud.", tier2="Use a ten frame to show 58 + 5 crossing 60.",
        watch="Stopping at 60 or writing 513. Response: “Count each small jump: 59, 60, 61, 62, 63.”", reveals="Crossing a ten on the line. Skip if overloaded."),
    _gd(point="★★★ Sam jumped forwards for minus.", steps="1. Is it + or −? 2. Start at 65. 3. Jump back 1 ten, 3 ones. 4. Compare with Sam.",
        tell="“Check the sign first. Minus goes back.”", ell="Frame: “Sam is wrong because Sam jumped ___.”", tier2="Forced choice: “Is 65 − 13 more or less than 65?”",
        watch="Agreeing with Sam. Response: “Taking away makes it smaller. Is 78 smaller than 65?”", reveals="Direction of + and −. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add with tens then ones: 43 + 25 = 68.", ell="Read the problem aloud; point to the dot.", tier2="Allow rods and cubes for 25.",
        watch="Landing on 50, 60 (jumping to tens). Response: “From 43, +10 is 53.”", reveals="Tens then ones forwards."),
    _gd(point="Subtract with tens then ones: 86 − 34 = 52.", ell="Frame: “It is minus, so I jump back.”", tier2="Allow the hundred square to check tens jumps.",
        watch="Jumping forwards. Response: “Minus goes back.”", reveals="Tens then ones backwards. Students who jump forwards need tomorrow's small group."),
]): p["guide"] = g
