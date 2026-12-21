"""G2 · Add and subtract within 100 on a number line (jumps of tens and ones).
Custom CCSS lesson (#13), no White Rose step: 2.MD.B.6 and 2.NBT.B.5. Numbers adapted from MW4K Two-Digit Addition
(No Regrouping) and 2-Digit No Regrouping Subtraction Drills, redrawn as number lines. Lines have a mark for every 1
and taller labeled marks on the tens; jumps of 10 are big arcs, jumps of 1 small arcs (+ green / blue, − red /
purple). Students draw their own jumps on lines with room above (defs/_g2_numberline.py).
Upgraded 24 Nov (yb11): spaced 4-box warm-up, student lines, full notes, dirhams, half-width You Do lines."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g2_numberline import nl, ones_line, hops, frame, write
from defs._g2_mult import groups
from defs._yb11_g2 import frac_bar

DR = dict(room=44, draw=True)            # a line students draw jumps on
HL = dict(room=60, draw=True, W=440, fs=24)   # a half-width line students draw jumps on


def jump_frame(sentence):
    return frame(f'Jump {BOX} tens and {BOX} ones.') + frame(f'{sentence} = {BOX}')   # two lines: the sum keeps its digit size


def draw_line(a, b, start):
    return ones_line(a, b, dots=[start], **DR)


def half_line(a, b, start):
    return ones_line(a, b, dots=[start], **HL)


L = dict(
    id="G2_Add_and_subtract_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "pv10", "pv1", "rod"],
    grade="Grade 2",
    title="Add and subtract within 100 on a number line (jumps of tens and ones)",
    ican="I can add and subtract on a number line with jumps of tens and ones.",
    ccss="2.MD.B.6, 2.NBT.B.5",
    wrm="Custom CCSS lesson · #13",
    warm_domains=["Multiply", "Time", "Fractions", "4 times table"],
    warm=[
        dict(low=dict(q='<p class="big">6 × 2 =</p>', a="12", slide="6 × 2 = ___"),
             high=dict(q='<p class="big">6 × 2 =</p>', a="12", slide="6 × 2 = ___")),
        dict(low=dict(q='Circle the time.', a="9 o’clock", slide="Circle the time."),
             high=dict(q='Circle the time.', a="9 o’clock", slide="Circle the time.")),
        dict(low=dict(q='Color 1/2 of the bar.', a="2 of the 4 parts", slide="Color 1 half of the bar."),
             high=dict(q='Color 1/2 of the bar.', a="2 of the 4 parts", slide="Color 1 half of the bar.")),
        dict(low=dict(q='4 groups of 4 = ___', a="16", slide="4 groups of 4 = ___"),
             high=dict(q='4 groups of 4 = ___', a="16", slide="4 groups of 4 = ___")),
    ],
    prereq=[
        dict(q='<p class="big">44 + 10 =</p>', a="54", slide="44 + 10 = ___", calc=True),
        dict(q='<p class="big">20 + 3 =</p>', a="23", slide="20 + 3 = ___", calc=True),
        dict(q=f'Jump +1 from 37. Where do you land? {nl(35, 40, 5, labels=[35, 37, 40], jumps=[(37, 38, "+1")], dots=[37], W=210, fs=28)}<p class="big">{SBOX}</p>', a="38",
             slide="Jump +1 from 37. Where do you land?"),
    ],
    intro=dict(
        vocab=[("jump", "a move along the number line"), ("forwards", "+ : jump to bigger numbers"), ("backwards", "− : jump to smaller numbers")],
        svg=ones_line(40, 70, jumps=hops(41, [10, 10, 1]), dots=[41], draw=True),
        rule="Start at the first number. Split the other number into tens and ones. Jump the tens first, then the ones. + jumps forwards. − jumps backwards.",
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
        dict(prompt="Find 41 + 23. Draw the jumps.", svg=half_line(40, 70, 41),
             work=frame(f'41 + 23 = {BOX}'), a="2 tens and 3 ones · 51, 61, 62, 63, 64 · 41 + 23 = 64",
             notes="ASK: 'Where do we start?' (41.) 'Split 23?' (2 tens, 3 ones.) Partner A draws the tens jumps saying each landing; partner B draws the ones. Check: 41 + 23 = 64."),
        dict(prompt="Find 74 − 12. Draw the jumps back.", svg=half_line(50, 80, 74),
             work=frame(f'74 − 12 = {BOX}'), a="1 ten and 2 ones · 64, 63, 62 · 74 − 12 = 62",
             notes="ASK: 'Forwards or backwards?' (Backwards, it is minus.) 'Split 12?' (1 ten, 2 ones.) Jump back to 64, then 63, 62. Partners say the stem: 'Start at 74. Jump 1 ten and 2 ones back. I land on 62.'"),
        dict(prompt="Write the number sentence for these jumps.", svg=ones_line(30, 60, jumps=hops(57, [-10, -10, -1, -1]), dots=[57], draw=True, W=440, fs=24),
             work=frame(f'{BOX} − {BOX} = {BOX}'), a="57 − 22 = 35",
             notes="ASK: 'Which way are the jumps going?' (Back, so minus.) 'How many tens? Ones?' (2 tens, 2 ones: 22.) 'Where did we land?' (35.) Cold call the sentence: 57 − 22 = 35."),
        dict(prompt="Bilal has 52 riyals. Bilal gets 20 riyals more. Draw the jumps.", svg=half_line(50, 80, 52),
             work=frame(f'52 + 20 = {BOX} riyals'), a="2 jumps of 10: 62, 72 · 52 + 20 = 72 riyals",
             notes="ASK: 'Does Bilal get more or less money?' (More, so add, jump forwards.) '20 is 2 tens and 0 ones.' Jump 62, 72. SAY: 'Bilal has 72 riyals.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 32 + 20.", svg=ones_line(30, 60, jumps=hops(32, [10, 10]), dots=[32], draw=True, W=440, fs=24),
             work=frame(f'32 + 20 = {BOX}'), a="52"),
        dict(stars=1, prompt="Find 14 + 20. Draw the jumps.", svg=half_line(10, 40, 14),
             work=frame(f'14 + 20 = {BOX}'), a="24, 34 · 14 + 20 = 34"),
        dict(stars=1, prompt="Find 56 − 20. Draw the jumps back.", svg=half_line(30, 60, 56),
             work=frame(f'56 − 20 = {BOX}'), a="46, 36 · 56 − 20 = 36"),
        dict(stars=2, prompt="Write the number sentence for these jumps.", svg=ones_line(20, 60, jumps=hops(23, [10, 10, 10, 1, 1]), dots=[23], draw=True, W=440, fs=24),
             work=frame(f'{BOX} + {BOX} = {BOX}'), a="23 + 32 = 55"),
        dict(stars=2, wide=True, prompt="Find 37 + 22. Draw the jumps.", svg=draw_line(30, 60, 37),
             work=jump_frame("37 + 22"), a="2 tens and 2 ones · 47, 57, 58, 59 · 37 + 22 = 59"),
        dict(stars=2, wide=True, prompt="Find 49 − 21. Draw the jumps back.", svg=draw_line(20, 50, 49),
             work=jump_frame("49 − 21"), a="2 tens and 1 one · 39, 29, 28 · 49 − 21 = 28"),
        dict(stars=3, prompt="Saad drew these jumps for 65 − 13. Is Saad correct?", svg=ones_line(50, 80, jumps=hops(65, [10, 1, 1, 1]), dots=[65], W=440, fs=24),
             work=yes_no() + frame(f'65 − 13 = {BOX}'), a="No. Saad jumped forwards to 78 (that is 65 + 13). Jump back: 55, 54, 53, 52 · 65 − 13 = 52"),
        dict(stars=3, wide=True, prompt="Find 38 + 25. Draw the jumps.", svg=draw_line(30, 70, 38),
             work=jump_frame("38 + 25"), a="2 tens and 5 ones · 48, 58, 59, 60, 61, 62, 63 · 38 + 25 = 63"),
    ],
    exit=[
        dict(prompt="Find 43 + 25. Draw the jumps.", svg=half_line(40, 70, 43),
             work=frame(f'43 + 25 = {BOX}'), a="2 tens and 5 ones · 53, 63, 64, 65, 66, 67, 68 · 43 + 25 = 68"),
        dict(prompt="Find 86 − 34. Draw the jumps back.", svg=half_line(60, 90, 86),
             work=frame(f'86 − 34 = {BOX}'), a="3 tens and 4 ones · 76, 66, 56, 55, 54, 53, 52 · 86 − 34 = 52"),
    ],
)

# ---------- Guide (Awsaj custom, Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.B.6, 2.NBT.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add or subtract on a number line, start at the first number, split the other number into tens and ones, and jump the tens first, then the ones: “Start at ___. Jump ___ tens and ___ ones. I land on ___.”</p>
<div class="dnm"><b>Do not miss:</b> + jumps forwards (to bigger numbers), − jumps backwards. A jump of 10 keeps the ones digit: 34, 44, 54, because only the tens change.</div>
<h4>Key model</h4><p>A number line with a mark for every 1 and labeled tens. Big arcs for 10, small arcs for 1. A dot shows the start.</p>
<h4>Standards</h4><p>2.MD.B.6: represent sums and differences within 100 on a number line diagram. 2.NBT.B.5: add and subtract within 100 using place value.</p>
<h4>Avoid</h4><p>Counting every 1 from the start (34, 35, 36 …). Regrouping algorithms; this lesson is about jumps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply (fluency), time (earlier grade), fractions (last month), the 4 times table (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add 10 to a number that is not a ten: 44 + 10 = 54.</li><li>Put tens and ones together: 20 + 3 = 23.</li><li>One jump of +1 on a number line.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count on in 10s from a number that is not a ten (24, 34, 44), the tens jumps fail. Practice on the hundred square first: put a finger on 24 and move down one row each time.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>jump</b> = a move along the number line</li><li><b>forwards</b> = + (to bigger numbers)</li><li><b>backwards</b> = − (to smaller numbers)</li></ul>
<h4>Teacher words</h4><ul><li>“Where do we start? Put a dot.”</li><li>“How many tens? How many ones?”</li><li>“Forwards or backwards? How do you know?”</li><li>“Where did you land?”</li></ul>
<h4>Routine</h4><p>Dot the start, split the number, jump tens, jump ones, write the landing. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put a dot on the start number.</li><li>Split the other number into tens and ones.</li><li>Draw the big jumps of 10, saying each landing.</li><li>Draw the small jumps of 1.</li><li>Say and write the answer.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start as a jump:</b> “The dot is where we stand. The first jump lands on the next number.”</li><li><b>Jumps forwards for −:</b> “Minus goes back, to the smaller numbers.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws the tens jumps and says each landing; partner B draws the ones jumps; both say the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Jumps of 10 drawn as 10 small jumps:</b> “One big jump is 10. Use the labeled tens to check.”</li><li><b>Mixes tens and ones:</b> “Tens first, all of them. Then ones.”</li></ul>
<h4>If stuck</h4><p>Build the second number with rods and cubes. Move one rod for each big jump and one cube for each small jump.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the hundred square and the Learn line on display.</p>
<h4>Skip if overloaded</h4><p>Protect: tens jumps forwards and back, then tens and ones. Leave the ★★★ crossing a ten and Saad's error until jumps without crossing are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>43 + 25 = 68. Shows: tens then ones forwards.</li><li>86 − 34 = 52. Shows: tens then ones backwards.</li></ul>
<h4>Show call</h4><p>Show a student's 58 − 14 drawn forwards, landing on 72. “Which way should the jumps go? How do you know?” (Back: 48, 47, 46, 45, 44, so 58 − 14 = 44.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“Start at ___. Jump ___ tens and ___ ones. I land on ___.”</p><h4>Support</h4><p>Rods and cubes on the tables; a hundred square to check each jump of 10.</p>
<h4>SPED access (EE.2.MD.6: use a number line to add one more unit)</h4><p>Access version: jumps of +1 and +10 only, on a floor number line or a number path. Students step one more each time and say where they land.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “It is ___ o’clock.” “4 groups of 4 is ___.”",
    tier2="Read every box aloud. Have a clock, a paper strip cut into 4 equal parts and 16 counters on the table.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 10 to 44.",
        steps=["Read 44: 4 tens and 4 ones.", "Add 1 ten: 5 tens and 4 ones.", "Write 54."],
        tools=[{"k": "hundred", "end": 100, "shade": [44], "hide": [54]}, {"k": "numberline", "from": 40, "to": 60, "labels": [40, 44, 50, 60], "jumps": [[44, 54, "+10"]], "marks": [{"at": 54, "show": "?"}], "answer": 54}],
        point="Add 10 to a number that is not a ten. Only the tens digit changes, because we add 1 ten.", say="“44 and 10 more? What stays the same?”",
        ell="Frame: “10 more than 44 is ___.”",
        tier2="Finger on 44 on the hundred square; move down one row.", watch="Saying 45 (adding 1). Response: “The ones digit stays 4. Only the tens change.”",
        stuck="Gate: if this is not secure, practice on the hundred square before any number line work."),
    _gd(intro="In this problem we put 2 tens and 3 ones together.",
        steps=["Build 20 with 2 rods.", "Add 3 cubes.", "Count: 10, 20, 21, 22, 23. Write 23."],
        tools=[{"k": "bundles", "tens": 2, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 23}],
        point="A 2-digit number is tens and ones: 23 is 2 tens and 3 ones. We use this to split numbers into jumps.", say="“20 is how many tens? 3 is how many ones?”", ell="Frame: “2 tens and 3 ones is ___.”",
        tier2="Build 23 with 2 rods and 3 cubes.", watch="Writing 203. Response: “20 and 3 more. Count on 3 from 20: 21, 22, 23.”"),
    _gd(intro="In this problem we make one jump of +1.",
        steps=["Find the dot: 37.", "Make one small jump forwards.", "Read where you land: 38."],
        tools=[{"k": "numberline", "from": 35, "to": 40, "labels": "all", "jumps": [[37, 38, "+1"]], "marks": [37]}],
        point="One jump of +1 lands on the next number, because + means forwards.", say="“Start at the dot. One small jump. Where do you land?”", ell="Teach “jump” with a hand jump.",
        tier2="Jump a finger from 37 to 38.", watch="Counting the dot as 1 and answering 37. Response: “The dot is where we stand. Jump to the next mark.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: jump, forwards, backwards.",
                       point="Start at the first number. Jump the tens, then the ones. + forwards, − backwards. Tens first is quicker, because one big jump is 10 small jumps.",
                       ell="Pre-teach 3 words only: jump, forwards, backwards. Jump a hand forwards for + and backwards for −.",
                       student="“Start at ___. Jump ___ tens and ___ ones. I land on ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model with rods and cubes first: one rod for each big jump, one cube for each small jump. EE.2.MD.6 access: one more unit at a time on a floor number line.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 34 + 23 with jumps.",
        steps=["Dot on 34.", "Split 23: 2 tens, 3 ones.", "Jump +10, +10: 44, 54.", "Jump +1, +1, +1: 55, 56, 57.", "Say where you land: 57."],
        tools=[{"k": "numberline", "from": 30, "to": 60, "labels": [30, 34, 40, 50, 60], "marks": [34], "jumps": [[34, 44, "+10"], [44, 54, "+10"], [54, 55, "+1"], [55, 56, "+1"], [56, 57, "+1"]], "answer": 57}, {"k": "bundles", "tens": 2, "ones": 3}],
        point="Add with jumps: 34 + 23 is 2 jumps of 10, then 3 jumps of 1, because 23 is 2 tens and 3 ones.",
        say="“Start at 34. Jump 2 tens: 44, 54. Jump 3 ones: 55, 56, 57.”", student="“Start at 34. Jump 2 tens and 3 ones. I land on 57.”",
        ell="Point to each arc and chorus the landing number.", tier2="Build 23 with 2 rods and 3 cubes and move one piece per jump.",
        watch="Counting 23 single jumps of 1. Response: “Tens are big jumps. Use the labeled tens.”"),
    _gd(intro="In this problem we find 68 − 25 with jumps back.",
        steps=["Dot on 68.", "Split 25: 2 tens, 5 ones.", "Jump −10, −10: 58, 48.", "Jump −1 five times: 47, 46, 45, 44, 43."],
        tools=[{"k": "numberline", "from": 40, "to": 70, "labels": [40, 50, 60, 68, 70], "marks": [68], "jumps": [[68, 58, "−10"], [58, 48, "−10"], [48, 47, "−1"], [47, 46, "−1"], [46, 45, "−1"], [45, 44, "−1"], [44, 43, "−1"]], "answer": 43}, {"k": "bundles", "tens": 2, "ones": 5}],
        point="Subtract with jumps back: taking away makes the number smaller, so we jump to the left.",
        say="“Minus means jump back. 58, 48. Then 47, 46, 45, 44, 43.”", student="“Start at 68. Jump 2 tens and 5 ones back. I land on 43.”",
        ell="Gesture: hand moves left for “back”. Students copy.", tier2="Cover the numbers above 68 with paper so only “back” is possible.",
        watch="Jumping forwards to 93. Response: “Minus goes back, to the smaller numbers.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we draw the jumps for 41 + 23.",
        steps=["The dot is on 41.", "23 = 2 tens and 3 ones.", "Draw 2 big jumps: 51, 61.", "Draw 3 small jumps: 62, 63, 64."],
        tools=[{"k": "numberline", "from": 40, "to": 70, "labels": [40, 41, 50, 60, 70], "marks": [41], "jumps": [[41, 51, "+10"], [51, 61, "+10"], [61, 62, "+1"], [62, 63, "+1"], [63, 64, "+1"]], "answer": 64}],
        point="Students draw the jumps: 41 + 23. Each +10 keeps the ones digit 1, because only the tens change.",
        say="“How many tens in 23? Draw them, then the ones.”", student="“Start at 41. Jump 2 tens and 3 ones. I land on 64.”",
        ell="Partners say each landing aloud: 51, 61, then 62, 63, 64.", tier2="Pre-draw the first tens jump; student continues.",
        watch="Landing on 50, 60 (jumping to the tens marks). Response: “From 41, +10 is 51. The ones digit stays 1.”"),
    _gd(intro="In this problem we draw the jumps back for 74 − 12.",
        steps=["The dot is on 74.", "12 = 1 ten and 2 ones.", "Draw 1 big jump back: 64.", "Draw 2 small jumps back: 63, 62."],
        tools=[{"k": "numberline", "from": 50, "to": 80, "labels": [50, 60, 70, 74, 80], "marks": [74], "jumps": [[74, 64, "−10"], [64, 63, "−1"], [63, 62, "−1"]], "answer": 62}],
        point="Students draw jumps back: 74 − 12. Minus takes away, so the landing number is smaller.",
        say="“Forwards or backwards? How do you know?”", student="“It is minus, so I jump back.”", ell="Frame: “It is minus, so I jump ___.”",
        tier2="Forced choice: point left or right before drawing.", watch="Starting at 12. Response: “Start at the first number, 74.”"),
    _gd(intro="In this problem we read the jumps and write the number sentence.",
        steps=["Find the dot: 57.", "The jumps go back, so it is minus.", "Count: 2 big jumps, 2 small jumps: 22.", "Read where it lands: 35."],
        tools=[{"k": "numberline", "from": 30, "to": 60, "labels": [30, 40, 50, 57, 60], "marks": [57], "jumps": [[57, 47, "−10"], [47, 37, "−10"], [37, 36, "−1"], [36, 35, "−1"]], "answer": 35}],
        point="Read backward jumps as a subtraction sentence: 2 big jumps and 2 small jumps are 22.", say="“Which way are the jumps going? So + or −?”", student="“57 − 22 = 35.”",
        ell="Frame: “The jumps go back, so it is minus.”", tier2="Count the big jumps, then the small jumps, writing 2 and 2 under them.",
        watch="Writing 57 + 22. Response: “Look at the arrows: they point back.”"),
    _gd(intro="In this problem we find how many riyals Bilal has now.",
        steps=["Put together: add, jump forwards.", "20 = 2 tens.", "Draw 2 big jumps: 62, 72.", "Write 72 riyals."],
        tools=[{"k": "numberline", "from": 50, "to": 80, "labels": [50, 52, 60, 70, 80], "marks": [52], "jumps": [[52, 62, "+10"], [62, 72, "+10"]], "answer": 72}, {"k": "coins", "bills": [10, 10], "coins": [], "price": "QR 52"}],
        point="A money story is an addition on the line: Bilal gets more, so we jump forwards.", say="“Does Bilal get more or less money? So forwards or backwards?”", student="“Bilal has 72 riyals.”",
        ell="Pre-teach “gets more” = add. Show a QR 10 note: 10 riyals.", tier2="Use 2 play QR 10 notes: one big jump for each note.",
        watch="Drawing 20 small jumps. Response: “20 riyals is 2 tens: 2 big jumps.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we read 2 jumps of 10 from 32.",
        steps=["Find the dot: 32.", "Count the big jumps: 2 tens.", "Read where it lands: 52."],
        tools=[{"k": "numberline", "from": 30, "to": 60, "labels": [30, 32, 40, 50, 60], "marks": [32], "jumps": [[32, 42, "+10"], [42, 52, "+10"]], "answer": 52}],
        point="Read tens jumps: 32 + 20. 20 is 2 tens, so 2 big jumps.",
        tell="“Look at the dot. Each big jump is 10.”", ell="Frame: “32 + 20 = ___.”", tier2="Check on the hundred square: down 2 rows from 32.",
        watch="Answering 34 (jumps of 1). Response: “Big jumps are 10.”"),
    _gd(intro="In this problem we draw 2 jumps of 10 from 14.",
        steps=["Start at the dot: 14.", "20 = 2 tens.", "Draw 2 big jumps: 24, 34.", "Write 34."],
        tools=[{"k": "numberline", "from": 10, "to": 40, "labels": [10, 14, 20, 30, 40], "marks": [14], "jumps": [[14, 24, "+10"], [24, 34, "+10"]], "answer": 34}],
        point="Draw tens jumps forwards: 14 + 20. The ones digit stays 4, because we only add tens.",
        tell="“Say each landing: 24, 34. The ones digit stays 4.”", ell="Frame: “Start at 14. Jump 2 tens. I land on ___.”", tier2="Give 2 rods to move.",
        watch="Landing on 20 and 30. Response: “From 14, +10 is 24.”"),
    _gd(intro="In this problem we draw 2 jumps of 10 back from 56.",
        steps=["Start at the dot: 56.", "20 = 2 tens.", "Draw 2 big jumps back: 46, 36.", "Write 36."],
        tools=[{"k": "numberline", "from": 30, "to": 60, "labels": [30, 40, 50, 56, 60], "marks": [56], "jumps": [[56, 46, "−10"], [46, 36, "−10"]], "answer": 36}],
        point="Draw tens jumps back: 56 − 20. Taking away tens makes the tens digit smaller.",
        tell="“Minus: jump back to smaller numbers.”", ell="Frame: “I jump back to ___.”", tier2="Hundred square: up 2 rows from 56.",
        watch="Jumping forwards to 76. Response: “Minus goes back.”"),
    _gd(intro="In this problem we read the jumps and write the number sentence.",
        steps=["Find the start: 23.", "Count tens jumps (3) and ones jumps (2).", "Write the number added: 32.", "Write the landing: 55."],
        tools=[{"k": "numberline", "from": 20, "to": 60, "labels": [20, 23, 30, 40, 50, 60], "marks": [23], "jumps": [[23, 33, "+10"], [33, 43, "+10"], [43, 53, "+10"], [53, 54, "+1"], [54, 55, "+1"]], "answer": 55}],
        point="★★ Read a jump picture as a + sentence: 3 big jumps and 2 small jumps are 32.",
        tell="“Count the big jumps and small jumps separately.”", ell="Frame: “___ + ___ = ___.”", tier2="Write 10 or 1 above each arc first.",
        watch="Writing 23 + 5 (counting arcs). Response: “Each big jump is worth 10.”"),
    _gd(intro="In this problem we draw the jumps for 37 + 22.",
        steps=["Dot on 37.", "22 = 2 tens, 2 ones.", "Big jumps: 47, 57.", "Small jumps: 58, 59.", "Write 59."],
        tools=[{"k": "numberline", "from": 30, "to": 60, "labels": [30, 37, 40, 50, 60], "marks": [37], "jumps": [[37, 47, "+10"], [47, 57, "+10"], [57, 58, "+1"], [58, 59, "+1"]], "answer": 59}, {"k": "bundles", "tens": 2, "ones": 2}],
        point="★★ Tens then ones forwards: 37 + 22. Split 22 so each jump has one size.",
        tell="“Tens first, then ones. Check: 47, 57, then 58, 59.”", ell="Stem: “Start at ___. Jump ___ tens and ___ ones.”", tier2="Rods and cubes for 22.",
        watch="Jumping 2 tens only and forgetting the ones (57). Response: “22 has 2 ones too.”"),
    _gd(intro="In this problem we draw the jumps back for 49 − 21.",
        steps=["Dot on 49.", "21 = 2 tens, 1 one.", "Big jumps back: 39, 29.", "Small jump back: 28."],
        tools=[{"k": "numberline", "from": 20, "to": 50, "labels": [20, 30, 40, 49, 50], "marks": [49], "jumps": [[49, 39, "−10"], [39, 29, "−10"], [29, 28, "−1"]], "answer": 28}],
        point="★★ Tens then ones back: 49 − 21. Minus makes the number smaller, so all jumps go left.",
        tell="“Look out: which way do you jump for minus?”", ell="Frame: “I land on ___.”", tier2="Cover the numbers above 49.",
        watch="Answering 38 (jumping back only 1 ten). Response: “21 is 2 tens. Say each landing: 39, 29, 28.”"),
    _gd(intro="In this problem we check Saad's jumps for 65 − 13.",
        steps=["Is it + or −? Minus: jump back.", "Look at Saad's jumps: they go forwards.", "Circle No.", "Jump back 1 ten, 3 ones: 55, 54, 53, 52. Write 52."],
        tools=[{"k": "numberline", "from": 50, "to": 80, "labels": [50, 60, 65, 70, 80], "marks": [65], "jumps": [[65, 55, "−10"], [55, 54, "−1"], [54, 53, "−1"], [53, 52, "−1"]], "answer": 52}],
        point="★★★ Saad jumped forwards for minus. Taking away must give a smaller number.",
        tell="“Check the sign first. Minus goes back.”", ell="Frame: “Saad is wrong because Saad jumped ___.”", tier2="Forced choice: “Is 65 − 13 more or less than 65?” Then redraw the jumps back.",
        watch="Agreeing with Saad. Response: “Taking away makes it smaller. Is 78 smaller than 65?”", reveals="Direction of + and −. Skip if overloaded."),
    _gd(intro="In this problem we draw the jumps for 38 + 25. The ones jumps go past 60.",
        steps=["Dot on 38.", "Jump 2 tens: 48, 58.", "Jump 5 ones: 59, 60, 61, 62, 63.", "Write 63."],
        tools=[{"k": "numberline", "from": 30, "to": 70, "labels": [30, 38, 40, 50, 60, 70], "marks": [38], "jumps": [[38, 48, "+10"], [48, 58, "+10"], [58, 59, "+1"], [59, 60, "+1"], [60, 61, "+1"], [61, 62, "+1"], [62, 63, "+1"]], "answer": 63}],
        point="★★★ Crossing a ten with ones jumps: 58 + 5 goes past 60, because 58 + 2 = 60 and 3 more is 63.",
        tell="“Look out: the ones jumps go past 60. Keep counting.”", ell="Say each landing aloud.", tier2="Use a ten frame to show 58 + 5 crossing 60.",
        watch="Stopping at 60 or writing 513. Response: “Count each small jump: 59, 60, 61, 62, 63.”", reveals="Crossing a ten on the line. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw the jumps for 43 + 25.",
        steps=["Dot on 43.", "25 = 2 tens, 5 ones.", "Big jumps: 53, 63.", "Small jumps: 64, 65, 66, 67, 68."],
        point="Add with tens then ones: 43 + 25 = 68.", ell="Read the problem aloud; point to the dot.", tier2="Allow rods and cubes for 25.",
        watch="Landing on 50, 60 (jumping to tens). Response: “From 43, +10 is 53.”", reveals="Tens then ones forwards."),
    _gd(intro="In this problem we draw the jumps back for 86 − 34.",
        steps=["Dot on 86.", "34 = 3 tens, 4 ones.", "Big jumps back: 76, 66, 56.", "Small jumps back: 55, 54, 53, 52."],
        point="Subtract with tens then ones: 86 − 34 = 52.", ell="Frame: “It is minus, so I jump back.”", tier2="Allow the hundred square to check tens jumps.",
        watch="Jumping forwards. Response: “Minus goes back.”", reveals="Tens then ones backwards. Students who jump forwards need tomorrow's small group."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">6 × 2 =</p>', a="12", slide="6 × 2 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Circle the time.<div class="vis">{svg.clock(9, 0, r=70)}</div>{choices(["9 o’clock", "half past 9"])}', a="9 o’clock",
         slide="Circle the time: 9 o’clock or half past 9?", strand="Time", when="last term", calc=False),
    dict(q=f'Color half of the bar.<div class="vis">{write(frac_bar(4, 0, W=400, h=62))}</div>', a="2 of the 4 parts",   # off-grade audit 27 Nov: words, not 1/2 (fraction notation is 3.NF.A.1)
         slide="Color 1 half of the bar.", strand="Fractions", when="last month", calc=False),
    dict(q=f'Count the counters. 4 groups of 4.<div class="vis">{groups(4, 4, r=9)}</div><p class="frame">{BOX} counters</p>', a="16",
         slide="4 groups of 4 = ___", strand="4 times table", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will add and subtract on a number line. We will jump the tens, then the ones."


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, BUN, NLJ, CLK, FBAR, EQG, ARR, HUND  # noqa: E402


def _j(a, tens, ones, sign=1):
    """jumps of 10 then 1 from a (sign -1 jumps back)."""
    out, x = [], a
    for _ in range(tens): out.append([x, x + 10 * sign, ("+" if sign > 0 else "−") + "10"]); x += 10 * sign
    for _ in range(ones): out.append([x, x + sign, ("+" if sign > 0 else "−") + "1"]); x += sign
    return out


def _nl(a, tens, ones, sign=1):
    b = a + sign * (10 * tens + ones)
    lo, hi = (min(a, b) // 10) * 10, (max(a, b) // 10 + 1) * 10
    return NLJ(lo, hi, 1, _j(a, tens, ones, sign), labels=sorted({lo, a, b, hi}))


close_gaps(L, {
    "prereq": [
        S(["Build 44: 4 rods, 4 cubes.", "Add 1 rod. Count: 54."], ["Find 44 on a hundred square.", "Move down 1 row: 54."],
          "“10 more: the tens go up by 1.”", [BUN(44), HUND([44, 54])]),
        S(["Put out 2 rods and 3 cubes.", "Count: 10, 20, 21, 22, 23."], ["Draw 2 sticks and 3 dots."],
          "“2 tens and 3 ones is 23.”", [BUN(23)]),
        S(["Walk on a floor number line: stand on 37.", "Step 1 forward: 38."], ["Draw a short line 35 to 40.", "Draw one small jump from 37."],
          "“+1 is one small jump forward.”", [NLJ(35, 40, 1, [[37, 38, "+1"]], marks=[37])]),
    ],
    "ido": [
        S(["Build 34. Add 2 rods: 44, 54.", "Add 3 cubes: 55, 56, 57."], ["Draw a line from 34.", "2 big jumps of 10, then 3 small jumps of 1."],
          "“23 is 2 tens and 3 ones. Big jumps, then small jumps.”", [_nl(34, 2, 3), BUN(34)]),
        S(["Build 68. Take away 2 rods: 58, 48.", "Take away 5 cubes: 47 ... 43."], ["Draw a line from 68.", "2 big jumps back, then 5 small jumps back."],
          "“Take away means jump back.”", [_nl(68, 2, 5, -1), BUN(68)]),
    ],
    "wedo": [
        S(["Build 41. Add 2 rods, then 3 cubes.", "Count: 51, 61, 62, 63, 64."], ["Draw a line from 41.", "2 jumps of 10, 3 jumps of 1."],
          "“23 is 2 tens and 3 ones.”", [_nl(41, 2, 3), BUN(41)]),
        S(["Build 74. Take 1 rod: 64.", "Take 2 cubes: 63, 62."], ["Draw a line from 74.", "1 jump back of 10, 2 jumps back of 1."],
          "“12 is 1 ten and 2 ones.”", [_nl(74, 1, 2, -1), BUN(74)]),
        S(["Build 57. Take away the rods and cubes the jumps show: 2 rods, 2 cubes.", "35 is left."], ["Count the big jumps: 2 tens. Count the small jumps: 2 ones.", "57 − 22 = 35."],
          "“Big jumps are tens. Small jumps are ones.”", [_nl(57, 2, 2, -1)]),
        S(["Use play notes: 52 riyals. Add 2 QR 10 notes.", "Count: 62, 72."], ["Draw a line from 52.", "2 jumps of 10."],
          "“Put together: add.”", [_nl(52, 2, 0), {"k": "coins", "bills": [10, 10], "coins": [], "price": "QR 52"}]),
    ],
    "youdo": [
        S(["Build 32. Add 2 rods: 42, 52."], ["Draw a line from 32. 2 jumps of 10."], "“20 is 2 tens.”", [_nl(32, 2, 0), BUN(32)]),
        S(["Build 14. Add 2 rods: 24, 34."], ["Draw a line from 14. 2 jumps of 10."], "“Only the tens change.”", [_nl(14, 2, 0), BUN(14)]),
        S(["Build 56. Take 2 rods: 46, 36."], ["Draw a line from 56. 2 jumps back of 10."], "“Jump back 2 tens.”", [_nl(56, 2, 0, -1), BUN(56)]),
        S(["Build 23. Add the jumps with base 10: 3 rods, 2 cubes.", "Count: 55."], ["Count the big jumps: 3. The small jumps: 2.", "23 + 32 = 55."],
          "“3 tens and 2 ones is 32.”", [_nl(23, 3, 2)]),
        S(["Build 37. Add 2 rods, then 2 cubes.", "Count: 47, 57, 58, 59."], ["Draw a line from 37.", "2 jumps of 10, 2 jumps of 1."],
          "“22 is 2 tens and 2 ones.”", [_nl(37, 2, 2), BUN(37)]),
        S(["Build 49. Take 2 rods, then 1 cube.", "Count: 39, 29, 28."], ["Draw a line from 49.", "2 jumps back of 10, 1 jump back of 1."],
          "“21 is 2 tens and 1 one.”", [_nl(49, 2, 1, -1), BUN(49)]),
        S(["Stand on 65 on a floor line. Minus means walk back.", "Walk back 1 ten, then 3 ones: 52."], ["Draw the line. Draw the jumps going back, not forward."],
          "“Take away: which way do we jump?”", [_nl(65, 1, 3, -1)]),
        S(["Build 38. Add 2 rods, then 5 cubes.", "At 40 make a new ten. Count: 63."], ["Draw a line from 38.", "2 jumps of 10, 5 jumps of 1, past 60."],
          "“25 is 2 tens and 5 ones.”", [_nl(38, 2, 5), BUN(38)]),
    ],
    "exit": [
        S(["Build 43. Add 2 rods, then 5 cubes: 68."], ["Draw a line from 43. 2 jumps of 10, 5 jumps of 1."],
          "“Tens first, then ones.”", [_nl(43, 2, 5), BUN(43)]),
        S(["Build 86. Take 3 rods, then 4 cubes: 52."], ["Draw a line from 86. 3 jumps back of 10, 4 jumps back of 1."],
          "“Jump back for take away.”", [_nl(86, 3, 4, -1), BUN(86)]),
    ],
}, [
    dict(intro="In this box we find 6 × 2.", steps=["6 groups of 2.", "Count in 2s: 2, 4, 6, 8, 10, 12.", "Write 12."],
         point="6 × 2 is 6 groups of 2: double 6.", ell="Frame: “6 groups of 2 is ___.”", tier2="Make 6 pairs of cubes.",
         watch="Writing 8 (adds). Response: “6 groups of 2. Count in 2s.”", tools=[EQG(6, 2)],
         support=S(["Put 2 cubes on each of 6 plates.", "Count in 2s: 12."], ["Draw 6 circles with 2 dots each."], "“6 twos is 12.”", [EQG(6, 2), ARR(6, 2)])),
    dict(intro="In this box we read the clock.", steps=["The long hand is on 12.", "That is o'clock.", "Circle 9 o'clock."],
         point="Long hand on 12: o'clock. Long hand on 6: half past.", ell="Frame: “It is ___ o'clock.”", tier2="Move the hands on a clock.",
         watch="Circling half past 9. Response: “Where is the long hand? On 12 or on 6?”", tools=[CLK("9:00")],
         support=S(["Set a clock to 9 o'clock, then to half past 9.", "Compare the long hand."], ["Draw both clocks. Ring the long hand."],
                   "“Long hand on 12: o'clock.”", [CLK("9:00")])),
    dict(intro="In this box we color half of a bar.", steps=["The bar has 4 equal parts.", "Half is 2 of the 4 parts.", "Color 2 parts."],
         point="Half the bar: 2 parts out of 4 is the same as 1 of 2.", ell="Frame: “I colored ___ parts. That is half.”", tier2="Fold a paper strip in 4, then in half.",
         watch="Coloring 1 part. Response: “Is 1 part half the bar? Fold it in 2.”", tools=[FBAR(4, 2)],
         support=S(["Fold a paper strip in 4 parts.", "Fold it in half: 2 parts on each side. Color one side."], ["Draw a bar of 4 parts. Draw a line down the middle."],
                   "“Half: the same on each side.”", [FBAR(4, 2), FBAR(2, 1)])),
    dict(intro="In this box we find 4 groups of 4.", steps=["4 groups. 4 in each group.", "Count in 4s: 4, 8, 12, 16.", "Write 16."],
         point="4 groups of 4 is 16. Double 4 is 8, double 8 is 16.", ell="Frame: “4 groups of 4 is ___.”", tier2="Make 4 groups of 4 cubes.",
         watch="Writing 8. Response: “Count every group.”", tools=[EQG(4, 4)],
         support=S(["Put 4 cubes on each of 4 plates.", "Count in 4s: 16."], ["Draw a 4 by 4 array. Count the rows."], "“4 fours is 16.”", [ARR(4, 4)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line with tens and ones jumps first, then tens bundles (the same jumps in sticks), then a 100 square.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2, "showTotal": True}, {"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}],
        [{"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [9]}],
        [{"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 2}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "equalgroups", "groups": 4, "each": 4, "total": 16}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "numberline", "from": 0, "to": 16, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 40, "to": 60, "labels": [40, 44, 50, 60], "jumps": [[44, 54, "+10"]], "marks": [{"at": 54, "show": "?"}], "answer": 54}, {"k": "bundles", "tens": 4, "ones": 4}, {"k": "base10", "a": 44, "b": 10, "op": "+"}],
        [{"k": "numberline", "from": 20, "to": 23, "step": 1, "labels": [20, 23], "jumps": [[20, 23, "+3"]]}, {"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 20, "b": 3, "op": "+"}],
        [{"k": "numberline", "from": 35, "to": 40, "labels": "all", "jumps": [[37, 38, "+1"]], "marks": [37]}, {"k": "base10", "a": 37, "b": 1, "op": "+"}, {"k": "hundred", "shade": [37, 38], "window": [31, 40]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 30, "to": 60, "labels": [30, 34, 40, 50, 60], "marks": [34], "jumps": [[34, 44, "+10"], [44, 54, "+10"], [54, 55, "+1"], [55, 56, "+1"], [56, 57, "+1"]], "answer": 57}, {"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 34, "b": 23, "op": "+"}],
        [{"k": "numberline", "from": 40, "to": 70, "labels": [40, 50, 60, 68, 70], "marks": [68], "jumps": [[68, 58, "−10"], [58, 48, "−10"], [48, 47, "−1"], [47, 46, "−1"], [46, 45, "−1"], [45, 44, "−1"], [44, 43, "−1"]], "answer": 43}, {"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 68, "b": 25, "op": "-"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 40, "to": 70, "labels": [40, 41, 50, 60, 70], "marks": [41], "jumps": [[41, 51, "+10"], [51, 61, "+10"], [61, 62, "+1"], [62, 63, "+1"], [63, 64, "+1"]], "answer": 64}, {"k": "bundles", "tens": 4, "ones": 1}, {"k": "base10", "a": 41, "b": 23, "op": "+"}],
        [{"k": "numberline", "from": 50, "to": 80, "labels": [50, 60, 70, 74, 80], "marks": [74], "jumps": [[74, 64, "−10"], [64, 63, "−1"], [63, 62, "−1"]], "answer": 62}, {"k": "bundles", "tens": 7, "ones": 4}, {"k": "base10", "a": 74, "b": 12, "op": "-"}],
        [{"k": "numberline", "from": 30, "to": 60, "labels": [30, 40, 50, 57, 60], "marks": [57], "jumps": [[57, 47, "−10"], [47, 37, "−10"], [37, 36, "−1"], [36, 35, "−1"]], "answer": 35}, {"k": "base10", "a": 57, "b": 22, "op": "-"}, {"k": "hundred", "shade": [35, 36, 37, 47, 57], "window": [31, 60]}],
        [{"k": "numberline", "from": 50, "to": 80, "labels": [50, 52, 60, 70, 80], "marks": [52], "jumps": [[52, 62, "+10"], [62, 72, "+10"]], "answer": 72}, {"k": "base10", "a": 52, "b": 20, "op": "+"}, {"k": "hundred", "shade": [52, 62, 72], "window": [51, 80]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 30, "to": 60, "labels": [30, 32, 40, 50, 60], "marks": [32], "jumps": [[32, 42, "+10"], [42, 52, "+10"]], "answer": 52}, {"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "b": 20, "op": "+"}],
        [{"k": "numberline", "from": 10, "to": 40, "labels": [10, 14, 20, 30, 40], "marks": [14], "jumps": [[14, 24, "+10"], [24, 34, "+10"]], "answer": 34}, {"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 14, "b": 20, "op": "+"}],
        [{"k": "numberline", "from": 30, "to": 60, "labels": [30, 40, 50, 56, 60], "marks": [56], "jumps": [[56, 46, "−10"], [46, 36, "−10"]], "answer": 36}, {"k": "bundles", "tens": 5, "ones": 6}, {"k": "base10", "a": 56, "b": 20, "op": "-"}],
        [{"k": "numberline", "from": 20, "to": 60, "labels": [20, 23, 30, 40, 50, 60], "marks": [23], "jumps": [[23, 33, "+10"], [33, 43, "+10"], [43, 53, "+10"], [53, 54, "+1"], [54, 55, "+1"]], "answer": 55}, {"k": "base10", "a": 23, "b": 32, "op": "+"}, {"k": "hundred", "shade": [23, 33, 43, 53, 54, 55], "window": [21, 60]}],
        [{"k": "numberline", "from": 30, "to": 60, "labels": [30, 37, 40, 50, 60], "marks": [37], "jumps": [[37, 47, "+10"], [47, 57, "+10"], [57, 58, "+1"], [58, 59, "+1"]], "answer": 59}, {"k": "bundles", "tens": 2, "ones": 2}, {"k": "base10", "a": 37, "b": 22, "op": "+"}],
        [{"k": "numberline", "from": 20, "to": 50, "labels": [20, 30, 40, 49, 50], "marks": [49], "jumps": [[49, 39, "−10"], [39, 29, "−10"], [29, 28, "−1"]], "answer": 28}, {"k": "bundles", "tens": 4, "ones": 9}, {"k": "base10", "a": 49, "b": 21, "op": "-"}],
        [{"k": "numberline", "from": 50, "to": 80, "labels": [50, 60, 65, 70, 80], "marks": [65], "jumps": [[65, 55, "−10"], [55, 54, "−1"], [54, 53, "−1"], [53, 52, "−1"]], "answer": 52}, {"k": "base10", "a": 65, "b": 13, "op": "-"}, {"k": "hundred", "shade": [52, 53, 54, 55, 65], "window": [51, 70]}],
        [{"k": "numberline", "from": 30, "to": 70, "labels": [30, 38, 40, 50, 60, 70], "marks": [38], "jumps": [[38, 48, "+10"], [48, 58, "+10"], [58, 59, "+1"], [59, 60, "+1"], [60, 61, "+1"], [61, 62, "+1"], [62, 63, "+1"]], "answer": 63}, {"k": "bundles", "tens": 3, "ones": 8}, {"k": "base10", "a": 38, "b": 25, "op": "+"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": [40, 43, 68, 70], "jumps": [[43, 53, "+10"], [53, 63, "+10"], [63, 64, "+1"], [64, 65, "+1"], [65, 66, "+1"], [66, 67, "+1"], [67, 68, "+1"]]}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "b": 25, "op": "+"}],
        [{"k": "numberline", "from": 50, "to": 90, "step": 1, "labels": [50, 52, 86, 90], "jumps": [[86, 76, "−10"], [76, 66, "−10"], [66, 56, "−10"], [56, 55, "−1"], [55, 54, "−1"], [54, 53, "−1"], [53, 52, "−1"]]}, {"k": "bundles", "tens": 8, "ones": 6}, {"k": "base10", "a": 86, "b": 34, "op": "-"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2, "showTotal": True}),
        ({"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [9]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2, "line": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}], {"k": "fractionbar", "den": 4, "shaded": 2}),
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": 16}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 44, "b": 10, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 4}], {"k": "hundred", "end": 100, "shade": [44], "hide": [54]}),
        ([{"k": "base10", "a": 20, "b": 3, "op": "+"}, {"k": "pvchart", "digits": 20}], {"k": "bundles", "tens": 2, "ones": 3}),
        ({"k": "numberline", "from": 35, "to": 40, "labels": "all", "jumps": [[37, 38, "+1"]], "marks": [37]}, {"k": "hundred", "shade": [37, 38], "window": [31, 40]}),
    ],
    "ido": [
        ([{"k": "base10", "a": 34, "b": 23, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 4}], {"k": "numberline", "from": 30, "to": 60, "labels": [30, 34, 40, 50, 60], "marks": [34], "jumps": [[34, 44, "+10"], [44, 54, "+10"], [54, 55, "+1"], [55, 56, "+1"], [56, 57, "+1"]], "answer": 57}),
        ([{"k": "base10", "a": 68, "b": 25, "op": "-"}, {"k": "bundles", "tens": 6, "ones": 8}], {"k": "numberline", "from": 40, "to": 70, "labels": [40, 50, 60, 68, 70], "marks": [68], "jumps": [[68, 58, "−10"], [58, 48, "−10"], [48, 47, "−1"], [47, 46, "−1"], [46, 45, "−1"], [45, 44, "−1"], [44, 43, "−1"]], "answer": 43}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 41, "b": 23, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 1}], {"k": "numberline", "from": 40, "to": 70, "labels": [40, 41, 50, 60, 70], "marks": [41], "jumps": [[41, 51, "+10"], [51, 61, "+10"], [61, 62, "+1"], [62, 63, "+1"], [63, 64, "+1"]], "answer": 64}),
        ([{"k": "base10", "a": 74, "b": 12, "op": "-"}, {"k": "bundles", "tens": 7, "ones": 4}], {"k": "numberline", "from": 50, "to": 80, "labels": [50, 60, 70, 74, 80], "marks": [74], "jumps": [[74, 64, "−10"], [64, 63, "−1"], [63, 62, "−1"]], "answer": 62}),
        ([{"k": "base10", "a": 57, "b": 22, "op": "-"}, {"k": "bundles", "tens": 5, "ones": 7}], {"k": "numberline", "from": 30, "to": 60, "labels": [30, 40, 50, 57, 60], "marks": [57], "jumps": [[57, 47, "−10"], [47, 37, "−10"], [37, 36, "−1"], [36, 35, "−1"]], "answer": 35}),
        ({"k": "coins", "bills": [10, 10], "coins": [], "price": "QR 52"}, {"k": "numberline", "from": 50, "to": 80, "labels": [50, 52, 60, 70, 80], "marks": [52], "jumps": [[52, 62, "+10"], [62, 72, "+10"]], "answer": 72}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 32, "b": 20, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 2}], {"k": "numberline", "from": 30, "to": 60, "labels": [30, 32, 40, 50, 60], "marks": [32], "jumps": [[32, 42, "+10"], [42, 52, "+10"]], "answer": 52}),
        ([{"k": "base10", "a": 14, "b": 20, "op": "+"}, {"k": "bundles", "tens": 1, "ones": 4}], {"k": "numberline", "from": 10, "to": 40, "labels": [10, 14, 20, 30, 40], "marks": [14], "jumps": [[14, 24, "+10"], [24, 34, "+10"]], "answer": 34}),
        ([{"k": "base10", "a": 56, "b": 20, "op": "-"}, {"k": "bundles", "tens": 5, "ones": 6}], {"k": "numberline", "from": 30, "to": 60, "labels": [30, 40, 50, 56, 60], "marks": [56], "jumps": [[56, 46, "−10"], [46, 36, "−10"]], "answer": 36}),
        ([{"k": "base10", "a": 23, "b": 32, "op": "+"}, {"k": "bundles", "tens": 2, "ones": 3}], {"k": "numberline", "from": 20, "to": 60, "labels": [20, 23, 30, 40, 50, 60], "marks": [23], "jumps": [[23, 33, "+10"], [33, 43, "+10"], [43, 53, "+10"], [53, 54, "+1"], [54, 55, "+1"]], "answer": 55}),
        ([{"k": "base10", "a": 37, "b": 22, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 7}], {"k": "numberline", "from": 30, "to": 60, "labels": [30, 37, 40, 50, 60], "marks": [37], "jumps": [[37, 47, "+10"], [47, 57, "+10"], [57, 58, "+1"], [58, 59, "+1"]], "answer": 59}),
        ([{"k": "base10", "a": 49, "b": 21, "op": "-"}, {"k": "bundles", "tens": 4, "ones": 9}], {"k": "numberline", "from": 20, "to": 50, "labels": [20, 30, 40, 49, 50], "marks": [49], "jumps": [[49, 39, "−10"], [39, 29, "−10"], [29, 28, "−1"]], "answer": 28}),
        ({"k": "numberline", "from": 50, "to": 80, "labels": [50, 60, 65, 70, 80], "marks": [65], "jumps": [[65, 55, "−10"], [55, 54, "−1"], [54, 53, "−1"], [53, 52, "−1"]], "answer": 52}, {"k": "hundred", "shade": [52, 53, 54, 55, 65], "window": [51, 70]}),
        ([{"k": "base10", "a": 38, "b": 25, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 8}], {"k": "numberline", "from": 30, "to": 70, "labels": [30, 38, 40, 50, 60, 70], "marks": [38], "jumps": [[38, 48, "+10"], [48, 58, "+10"], [58, 59, "+1"], [59, 60, "+1"], [60, 61, "+1"], [61, 62, "+1"], [62, 63, "+1"]], "answer": 63}),
    ],
    "exit": [
        ([{"k": "base10", "a": 43, "b": 25, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 3}], {"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": [40, 43, 68, 70], "jumps": [[43, 53, "+10"], [53, 63, "+10"], [63, 64, "+1"], [64, 65, "+1"], [65, 66, "+1"], [66, 67, "+1"], [67, 68, "+1"]]}),
        ([{"k": "base10", "a": 86, "b": 34, "op": "-"}, {"k": "bundles", "tens": 8, "ones": 6}], {"k": "numberline", "from": 50, "to": 90, "step": 1, "labels": [50, 52, 86, 90], "jumps": [[86, 76, "−10"], [76, 66, "−10"], [66, 56, "−10"], [56, 55, "−1"], [55, 54, "−1"], [54, 53, "−1"], [53, 52, "−1"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12}),
        dict(mode='hold_up', card='word', prompt="Show the card: 9 o'clock or half past 9?", choices=["9 o'clock", 'half past 9'], answer="9 o'clock", correct_when="Shows 9 o'clock: 9 o'clock", tool={'k': 'clock', 'time': '9:00'}),
        dict(mode='build', prompt='Use the fraction bars to show 1 half of the bar.', correct_when='Builds it: 2 of the 4 parts', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'equalgroups', 'groups': 4, 'each': 4, 'total': 16}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 44 + 10 with your number cards.', choices=[53, 54, 55], answer=54, correct_when='Shows 54 (the number cards): 54', tool={'k': 'numberline', 'from': 40, 'to': 60, 'labels': [40, 44, 50, 60], 'jumps': [[44, 54, '+10']], 'marks': [{'at': 54, 'show': '?'}], 'answer': 54}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 + 3 with your number cards.', choices=[22, 23, 24], answer=23, correct_when='Shows 23 (the number cards): 23', tool={'k': 'numberline', 'from': 20, 'to': 23, 'step': 1, 'labels': [20, 23], 'jumps': [[20, 23, '+3']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[37, 38, 39], answer=38, correct_when='Points to or taps 38: 38', tool={'k': 'numberline', 'from': 35, 'to': 40, 'labels': 'all', 'jumps': [[37, 38, '+1']], 'marks': [37]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 23 with your number cards.', choices=[56, 57, 58], answer=57, correct_when='Shows 57 (the number cards): 2 tens and 3 ones · 34, 44, 54, 55, 56, 57 · 34 + 23 = 57', tool={'k': 'numberline', 'from': 30, 'to': 60, 'labels': [30, 34, 40, 50, 60], 'marks': [34], 'jumps': [[34, 44, '+10'], [44, 54, '+10'], [54, 55, '+1'], [55, 56, '+1'], [56, 57, '+1']], 'answer': 57}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 68 − 25 with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 2 tens and 5 ones · 68, 58, 48, 47, 46, 45, 44, 43 · 68 − 25 = 43', tool={'k': 'numberline', 'from': 40, 'to': 70, 'labels': [40, 50, 60, 68, 70], 'marks': [68], 'jumps': [[68, 58, '−10'], [58, 48, '−10'], [48, 47, '−1'], [47, 46, '−1'], [46, 45, '−1'], [45, 44, '−1'], [44, 43, '−1']], 'answer': 43}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 41 + 23 with your number cards.', choices=[63, 64, 65], answer=64, correct_when='Shows 64 (the number cards): 2 tens and 3 ones · 51, 61, 62, 63, 64 · 41 + 23 = 64', tool={'k': 'numberline', 'from': 40, 'to': 70, 'labels': [40, 41, 50, 60, 70], 'marks': [41], 'jumps': [[41, 51, '+10'], [51, 61, '+10'], [61, 62, '+1'], [62, 63, '+1'], [63, 64, '+1']], 'answer': 64}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 74 − 12 with your number cards.', choices=[61, 62, 63], answer=62, correct_when='Shows 62 (the number cards): 1 ten and 2 ones · 64, 63, 62 · 74 − 12 = 62', tool={'k': 'numberline', 'from': 50, 'to': 80, 'labels': [50, 60, 70, 74, 80], 'marks': [74], 'jumps': [[74, 64, '−10'], [64, 63, '−1'], [63, 62, '−1']], 'answer': 62}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}, {'prompt': '57 − ___ = ....', 'choices': [21, 22, 23], 'answer': 22, 'card': 'number'}, {'prompt': '57 − 22 = ___.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}], correct_when='Says it (or holds up the number cards): 57 − 22 = 35', tool={'k': 'numberline', 'from': 30, 'to': 60, 'labels': [30, 40, 50, 57, 60], 'marks': [57], 'jumps': [[57, 47, '−10'], [47, 37, '−10'], [37, 36, '−1'], [36, 35, '−1']], 'answer': 35}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 + 20 with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 2 jumps of 10: 62, 72 · 52 + 20 = 72 riyals', tool={'k': 'numberline', 'from': 50, 'to': 80, 'labels': [50, 52, 60, 70, 80], 'marks': [52], 'jumps': [[52, 62, '+10'], [62, 72, '+10']], 'answer': 72}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 32 + 20 with your number cards.', choices=[51, 52, 53], answer=52, correct_when='Shows 52 (the number cards): 52', tool={'k': 'numberline', 'from': 30, 'to': 60, 'labels': [30, 32, 40, 50, 60], 'marks': [32], 'jumps': [[32, 42, '+10'], [42, 52, '+10']], 'answer': 52}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 14 + 20 with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 24, 34 · 14 + 20 = 34', tool={'k': 'numberline', 'from': 10, 'to': 40, 'labels': [10, 14, 20, 30, 40], 'marks': [14], 'jumps': [[14, 24, '+10'], [24, 34, '+10']], 'answer': 34}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 − 20 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 46, 36 · 56 − 20 = 36', tool={'k': 'numberline', 'from': 30, 'to': 60, 'labels': [30, 40, 50, 56, 60], 'marks': [56], 'jumps': [[56, 46, '−10'], [46, 36, '−10']], 'answer': 36}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}, {'prompt': '23 + ___ = ....', 'choices': [31, 32, 33], 'answer': 32, 'card': 'number'}, {'prompt': '23 + 32 = ___.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}], correct_when='Says it (or holds up the number cards): 23 + 32 = 55', tool={'k': 'numberline', 'from': 20, 'to': 60, 'labels': [20, 23, 30, 40, 50, 60], 'marks': [23], 'jumps': [[23, 33, '+10'], [33, 43, '+10'], [43, 53, '+10'], [53, 54, '+1'], [54, 55, '+1']], 'answer': 55}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 37 + 22 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 2 tens and 2 ones · 47, 57, 58, 59 · 37 + 22 = 59', tool={'k': 'numberline', 'from': 30, 'to': 60, 'labels': [30, 37, 40, 50, 60], 'marks': [37], 'jumps': [[37, 47, '+10'], [47, 57, '+10'], [57, 58, '+1'], [58, 59, '+1']], 'answer': 59}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 49 − 21 with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 2 tens and 1 one · 39, 29, 28 · 49 − 21 = 28', tool={'k': 'numberline', 'from': 20, 'to': 50, 'labels': [20, 30, 40, 49, 50], 'marks': [49], 'jumps': [[49, 39, '−10'], [39, 29, '−10'], [29, 28, '−1']], 'answer': 28}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Saad jumped forwards to 78 (that is 65 + 13). Jump back: 55, 54, 53, 52 · 65 − 13 = 52', tool={'k': 'numberline', 'from': 50, 'to': 80, 'labels': [50, 60, 65, 70, 80], 'marks': [65], 'jumps': [[65, 55, '−10'], [55, 54, '−1'], [54, 53, '−1'], [53, 52, '−1']], 'answer': 52}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 38 + 25 with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 2 tens and 5 ones · 48, 58, 59, 60, 61, 62, 63 · 38 + 25 = 63', tool={'k': 'numberline', 'from': 30, 'to': 70, 'labels': [30, 38, 40, 50, 60, 70], 'marks': [38], 'jumps': [[38, 48, '+10'], [48, 58, '+10'], [58, 59, '+1'], [59, 60, '+1'], [60, 61, '+1'], [61, 62, '+1'], [62, 63, '+1']], 'answer': 63}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 + 25 with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 (the number cards): 2 tens and 5 ones · 53, 63, 64, 65, 66, 67, 68 · 43 + 25 = 68', tool={'k': 'numberline', 'from': 40, 'to': 70, 'step': 1, 'labels': [40, 43, 68, 70], 'jumps': [[43, 53, '+10'], [53, 63, '+10'], [63, 64, '+1'], [64, 65, '+1'], [65, 66, '+1'], [66, 67, '+1'], [67, 68, '+1']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 86 − 34 with your number cards.', choices=[51, 52, 53], answer=52, correct_when='Shows 52 (the number cards): 3 tens and 4 ones · 76, 66, 56, 55, 54, 53, 52 · 86 − 34 = 52', tool={'k': 'numberline', 'from': 50, 'to': 90, 'step': 1, 'labels': [50, 52, 86, 90], 'jumps': [[86, 76, '−10'], [76, 66, '−10'], [66, 56, '−10'], [56, 55, '−1'], [55, 54, '−1'], [54, 53, '−1'], [53, 52, '−1']]}),
    ],
})
