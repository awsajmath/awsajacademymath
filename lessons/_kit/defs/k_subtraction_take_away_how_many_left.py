"""Kindergarten · Subtraction - take away (How many left ).
Sources: WRM Y1 Autumn Block 2 Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
lesson notes and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: First / Then / Now story bands,
ten frames with the counters taken away crossed out, and rows of pictures to cross out, big and uncluttered for
SPED/ELL Kindergarten students. The step before (cross out, how many left) is only the warm-up to this one: here
every story is written as a subtraction, whole first: whole − taken away = left."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs.k_number_bonds_to_10 import tf2, pw, _trk
from defs._k_w13 import pic, who_has, many, RED, YEL, BLU, K  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
X = "#1f5fbf"          # the cross-out color (blue, as in the other K lessons)
M = "−"                # minus sign


def _x(cx, cy, r):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{X}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{X}" stroke-width="3.5" stroke-linecap="round"/>')


def tfx(n, take=0, cell=32):
    """ten frame: n red counters, the last `take` of them crossed out. The squares hold counters (students cross out,
    they do not write in them), so they are drawn off-white: the sheet builder sizes white boxes as write-in cells."""
    body = ""
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fffffe" stroke="#222" stroke-width="2.5"/>'
        if i < n:
            cx, cy, rr = x + cell / 2, y + cell / 2, cell * 0.37
            body += f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{RED}" stroke="#222" stroke-width="1.5"/>'
            if i >= n - take:
                body += _x(cx, cy, rr + 1)
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, body).replace('<svg ', '<svg data-write="1" ', 1)


def rowx(kind, n, take=0, col=None, s=44, per=5):
    """n pictures in rows of `per`, the last `take` crossed out (take=0: students cross them out)."""
    rows = (n + per - 1) // per
    body = ""
    for i in range(n):
        cx, cy = 6 + s / 2 + (i % per) * (s + 10), 6 + s / 2 + (i // per) * (s + 10)
        body += pic(kind, cx, cy, s * 0.92, col)
        if i >= n - take:
            body += _x(cx, cy, s * 0.42)
    return svg._svg(12 + min(n, per) * (s + 10) - 10, 12 + rows * (s + 10) - 10, body).replace('<svg ', '<svg data-write="1" ', 1)


def sub(a=None, b=None, c=None):
    """___ − ___ = ___ with any given numbers shown."""
    f = lambda v: BOX if v is None else str(v)
    return f'<p class="frame">{f(a)} {M} {f(b)} = {f(c)}</p>'


def sub_first(b, c):
    """the answer written first: ___ = b − c."""
    return f'<p class="frame">{BOX} = {b} {M} {c}</p>'


def _cubes(n, x0, s=40):
    return "".join(f'<rect x="{x0 + i * s}" y="6" width="{s}" height="{s}" fill="#5f9bd6" stroke="#222" stroke-width="2"/>' for i in range(n))


# QA g6 (OA test Q1): cubes picture − cubes picture = ___
CUBES54 = svg._svg(5 * 40 + 60 + 4 * 40 + 8, 52, _cubes(5, 4) + f'<text x="{4 + 5 * 40 + 30}" y="40" {_F} font-size="40" text-anchor="middle">{M}</text>' + _cubes(4, 4 + 5 * 40 + 60))
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
TFR = lambda n: {"k": "tenframe", "count": n}
CTR = lambda n: {"k": "counters", "n": n, "color": "red", "rows": 5}
PWT = lambda whole, gone, left: {"k": "partwhole", "whole": whole, "parts": [gone, "?"], "answer": left}
BAR = lambda whole, gone, left: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": [gone, "?"], "answer": left}

L = dict(
    id="K_Subtraction_take_away_How_many_left", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "partwhole", "cube"],
    grade="Kindergarten",
    title="Subtraction - take away (How many left )",
    ican="I can take away and write how many are left.",
    ccss="K.OA.A.2",
    wrm="WRM Year 1 · Autumn Block 2 · Step 15",
    warm_domains=["Number", "Compare", "Number track", "Part-whole"],
    prereq=[
        dict(q=f'Count how many are <b>left</b>.<div class="vis">{tfx(6, 2, cell=24)}</div><p class="big">{SBOX}</p>', a="4", slide="2 are crossed out. Write how many are left."),
        dict(q=f'Count the counters.<div class="vis">{tfx(9, 0, cell=24)}</div><p class="big">{SBOX}</p>', a="9", slide="Count the counters. How many?"),
        dict(q=f'Circle the <b>take away</b> sign.{choices(["+", M, "="])}', a=M, slide="Circle the take away sign: +, − or =."),
    ],
    intro=dict(
        vocab=[("take away", "move some away"), ("left", "what is still there"), ("whole", "all of it, at the start")],
        svg=who_has([("First", many("bird", 4, BLU)), ("Then", many("bird", 3, BLU), M), ("Now", many("bird", 1, BLU))], s=40, write=False),
        rule="Start with the whole. Take away a part. Count how many are left.",
        stem="First there were ___. Then ___ were taken away. Now there are ___.",
    ),
    ido=[
        dict(wide=True, prompt="5 birds. 3 fly away. Write how many are left.", svg=rowx("bird", 5, 3, col=BLU),
             work=sub(), a="5 − 3 = 2. 2 birds are left.",
             notes="DO: Point to all 5 birds: 'First there were 5 birds.' Point to the crossed out birds: 'Then 3 flew away.' Touch the birds left: 'Now there are 2.' Write 5 − 3 = 2. SAY: '5 take away 3 is equal to 2.'"),
        dict(wide=True, prompt="7 counters. 2 are taken away. Write the subtraction.", svg=tfx(7, 2),
             work=sub(), a="7 − 2 = 5",
             notes="THINK ALOUD: 'First there were 7. Then 2 were taken away: I cross them out. Now I count the ones left: 1, 2, 3, 4, 5.' Write 7 − 2 = 5. 'The whole, 7, goes first.'"),
    ],
    wedo=[
        dict(wide=True, prompt="10 counters. 3 are taken away. Write the subtraction.", svg=tfx(10, 3),
             work=sub(), a="10 − 3 = 7",
             notes="ASK: 'How many first? How many taken away? How many left?' Partners say the story, then write 10 − 3 = 7."),
        dict(wide=True, prompt="6 counters. 4 are taken away. Write how many are left.", svg=tfx(6, 4, cell=40),
             work=sub_first(6, 4), a="2 = 6 − 4",
             notes="ASK: 'The box is first now. What goes in it?' The number left: 2. 'The whole is still 6: it comes after the =.' 2 = 6 − 4."),
        dict(wide=True, prompt="8 children in the pool. 3 get out. Write how many are left.", svg=rowx("child", 8, 3, col=BLU, s=40),
             work=sub(), a="8 − 3 = 5",
             notes="Act it out: 8 students stand in a hoop (the pool), 3 step out. ASK: 'How many are left in the pool?' 8 − 3 = 5."),
        dict(wide=True, prompt="7 cookies. Ebtisam eats 3. Rashid eats 2. Write how many are left.", svg=rowx("cookie", 7, 5, s=40),
             work=sub(7), a="7 − 5 = 2. 2 cookies are left.",
             notes="ASK: 'How many did Ebtisam eat? Rashid? How many were eaten in all?' 3 and 2 make 5. 'Take away 5.' 7 − 5 = 2."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="9 counters. 4 are taken away. Write the subtraction.", svg=tfx(9, 4), work=sub(), a="9 − 4 = 5"),
        dict(stars=1, wide=True, prompt="Count the cubes. Write the answer.", svg=CUBES54, work=f'<p class="frame">5 {M} 4 = {BOX}</p>', a="1"),
        dict(stars=1, wide=True, prompt="Cross out 4. Write how many are left.", svg=tfx(4, 0, cell=40), work=sub(4, 4), a="4 − 4 = 0"),
        dict(stars=2, wide=True, prompt="10 cars in the parking lot. 4 cars leave. Write how many are left.", svg=rowx("car", 10, 0, s=40),
             work=sub(), a="10 − 4 = 6. 6 cars are left."),
        dict(stars=2, wide=True, prompt="7 counters. Cross out 4. Write how many are left.", svg=tfx(7, 0), work=sub_first(7, 4), a="3 = 7 − 4"),
        dict(stars=2, wide=True, prompt="9 apples on a tree. 2 fall down. Write how many are left.", svg=rowx("apple", 9, 0, s=40),
             work=sub(), a="9 − 2 = 7. 7 apples are left."),
        dict(stars=3, wide=True, prompt="9 balloons. 2 pop. Then 1 more pops. Write how many are left.", svg=rowx("balloon", 9, 0, s=40),
             work=sub(9), a="9 − 3 = 6. 6 balloons are left."),
        dict(stars=3, wide=True, prompt="8 counters. 3 are taken away. Tariq writes 3 − 8 = 5. Is Tariq right? Circle Yes or No.", svg=tfx(8, 3),
             work=yes_no() + sub(), a="No. The whole goes first: 8 − 3 = 5."),
    ],
    exit=[
        dict(wide=True, prompt="8 counters. Cross out 2. Write the subtraction.", svg=tfx(8, 0, cell=34), work=sub(), a="8 − 2 = 6"),
        dict(wide=True, prompt="Rashid has 7 candies. Rashid eats 3. Rashid has 4 left. Rashid writes 3 − 7 = 4. Circle True or False.", svg=rowx("sweet", 7, 3, s=36),
             work=TF + sub(), a="False. 7 − 3 = 4"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 15 · Subtraction - take away (How many left?)"
L["guide_url"] = "https://drive.google.com/file/d/1VnEZabYXwo7pXjHqZlS0w2OZoDj_fuAs/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Take away means start with the whole, take away a part and count how many are left: “First there were ___. Then ___ were taken away. Now there are ___.” Then write ___ − ___ = ___.</p>
<div class="dnm"><b>Do not miss:</b> the whole goes first: whole − taken away = left. Count the ones that are left, not the ones crossed out.</div>
<h4>Key model</h4><p>The First, Then, Now story, then the ten frame: cross out the counters taken away and count what is left.</p>
<h4>Avoid</h4><p>Starting the subtraction with the smaller number (3 − 7 = 4 cannot be done). Dropping the story before the sentence is secure. Number lines are the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count, compare, number track, part-whole.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Take away by crossing out (last step): 6 counters, 2 crossed out, 4 are left.</li><li>Count to 10: 9 counters.</li><li>Read the − sign: “take away”.</li></ul>
<div class="dnm"><b>Gate:</b> if children cannot yet take away and say how many are left, run the instructional assistant pre-teach first: a tower of 6 cubes, take 2 away, “First 6, then 2 taken away, now 4.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>take away</b> = move some away</li><li><b>left</b> = what is still there</li><li><b>whole</b> = all of it, at the start</li></ul>
<h4>Teacher words</h4><ul><li>“How many were there first?”</li><li>“Then what happened? How many were taken away?”</li><li>“How many are left now?”</li><li>“Which number was there first? That one goes at the start.”</li><li>“What is the subtraction?”</li></ul>
<h4>Routine</h4><p>See it, cross it out, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Tell the First, Then, Now story (birds fly away).</li><li>Cross out the part taken away.</li><li>Count how many are left.</li><li>Say which number was first: the whole goes at the start.</li><li>Write whole − taken away = left.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the crossed out ones:</b> “Point to the ones still there. Count those.”</li><li><b>Writes 3 − 5 = 2:</b> “Which number was there first? Start with the whole.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “First there were ___. Then ___ were taken away.” Partner B says “Now there are ___.” and writes the subtraction. Swap.</p>
<h4>Watch for</h4><ul><li><b>Box first (2 = 6 − 4) read as wrong:</b> “The = means the same as. 2 is the same as 6 take away 4.”</li><li><b>Two parts taken away (cookies):</b> “How many gone in all? 3 and 2 make 5.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers (5 − 2) with cubes first, then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: story, cross out, count left, write whole − taken away = left. Leave the two-step story and Tariq's mistake (★★★, Extra Practice) until one take away is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>8 counters, cross out 2: 8 − 2 = 6. Shows: crosses out, counts what is left, writes the whole first.</li><li>Rashid: 3 − 7 = 4 is false, 7 − 3 = 4. Shows: knows the whole goes first. (The WRM True or false answer slide prints 7 − 4 = 3; 7 − 3 = 4 matches “eats 3”.)</li></ul>
<h4>Show call</h4><p>Show 7 counters and cross out 5: “Tell me the First, Then, Now story. What is the subtraction?” (7 − 5 = 2)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More We Do and You Do are on the Extra Practice sheet.</p>
<h4>Sentence stems</h4><p>“First there were ___. Then ___ were taken away. Now there are ___.” “___ − ___ = ___.”</p><h4>Support</h4><p>Ten frames, counters and cubes on the tables. Students cross out on the printed pictures.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "tenframe", "count": 8}, {"k": "numbertrack", "from": 37, "to": 41, "hide": [40], "marker": 38}, {"k": "partwhole", "whole": 9, "parts": [5, "?"], "answer": 4}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each box as you read it. Frames: “There are ___ counters.” “The missing part is ___.”",
    tier2="Read every box aloud. Let students point first. Help: touch each counter once; find 13 and 16 on a number track; count forwards along the track; build 9 with counters and cover 5.",
    watch="Box 4: writing 14 (adding 9 and 5). Response: “9 is the whole. 5 is one part. How many more make 9?”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the counters that are left.", steps=["Find the crossed out counters.", "Touch the counters that are not crossed out.", "Count them: 4.", "Write 4."],
        tools=[CTR(6), PWT(6, 2, 4)],
        point="Take away by crossing out (last step): count only the ones left.", say="“Crossed out means taken away. Count the ones still there.”",
        ell="Teach “left”: point to the counters still there. Frame: “There are ___ left.”", tier2="Cover the crossed out counters with a hand, then count.",
        watch="Writing 6 or 2. Response: “Point to the ones still there. Count those.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (tower of 6 cubes, take 2 away) before the main lesson."),
    _gd(intro="In this problem we count 9 counters.", steps=["Touch each counter once.", "Count: 1, 2, 3 ... 9.", "Write 9."], tools=[TFR(9), CTR(9)],
        point="Count reliably to 10: the last number says how many.", say="“Touch and count. How many?”",
        ell="Choral count with a finger on each counter.", tier2="The top row is 5. Count on: 6, 7, 8, 9.",
        watch="Counting the empty square. Response: “Count only the counters.”"),
    _gd(intro="In this problem we find the take away sign.", steps=["Look at the 3 signs.", "Say: “+ is add. − is take away. = is equal to.”", "Circle −."],
        tools=[CTR(5)],
        point="Read the signs: − means take away, = means is the same as.", say="“Which sign means take away?”",
        ell="Gesture: sweep a hand away for −. Students say “take away” and copy the gesture.", tier2="Forced choice: show + and − only.",
        watch="Circling +. Response: “+ is add: it gets bigger. Take away gets smaller.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, take away and left.",
                       steps=["Point to First: “First there were 4 birds.”", "Point to Then: “Then 3 flew away.” Sweep a hand away.", "Point to Now: “Now there is 1 bird left.”", "Write 4 − 3 = 1. Say: “The whole, 4, goes first.”"],
                       tools=[CTR(4), PWT(4, 3, 1)],
                       point="Take away starts with the whole. A part goes away. The part left is smaller than the whole, so the whole is written first.",
                       ell="Pre-teach 3 words only: whole, take away, left. Say each word, students repeat, point to the picture. Use First, Then, Now as story words.",
                       student="“First there were ___. Then ___ were taken away. Now there are ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: act the story with 4 real counters and move 3 away before writing anything.",
                       watch="Saying 3 are left. Response: “3 flew away. Point to the birds still there.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem 5 birds sit in a tree. 3 fly away.",
        steps=["First there were 5 birds.", "Then 3 flew away: they are crossed out.", "Count the birds left: 2.", "Write 5 − 3 = 2."],
        tools=[CTR(5), PWT(5, 3, 2)],
        point="The story maps onto the subtraction: first 5, then 3 away, now 2.", say="“5 take away 3 is equal to 2. The whole, 5, comes first because we start with it.”",
        student="“First there were 5. Then 3 flew away. Now there are 2.”",
        ell="Point to each part of the picture as you say First, Then, Now; students echo.", tier2="Act it out: 5 students are birds, 3 fly back to their seats.",
        watch="Writing 5 − 2 = 3 (the now number as the part taken away). Response: “How many flew away? That is the part you take away.”"),
    _gd(intro="In this problem 2 of the 7 counters are taken away.",
        steps=["First there were 7.", "Then 2 were taken away: crossed out.", "Count the counters left: 5.", "Write 7 − 2 = 5."],
        tools=[TFR(7), PWT(7, 2, 5)],
        point="The ten frame shows it: cross out, then count the counters left.", say="“7 is the whole. I take away 2. 5 are left, so 7 − 2 = 5.”",
        student="“7 − 2 = 5.”", ell="Teach “cross out” with a finger X. Frame: “___ are left.”", tier2="Students copy it with real counters and slide 2 off the frame.",
        watch="Counting the crossed out counters and writing 2. Response: “Point to the ones still there. Count those.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 3 of the 10 counters are taken away.",
        steps=["First there were 10: a full frame.", "Then 3 were taken away.", "Count the counters left: 7.", "Write 10 − 3 = 7."],
        tools=[TFR(10), PWT(10, 3, 7)],
        point="Whole first: 10 − 3 = 7.", say="“How many first? How many taken away? How many left?”",
        ell="Partners say the stem together, then one alone.", tier2="Count back from 10 on fingers: put 3 fingers down.",
        watch="Writing 3 − 10 = 7. Response: “Which number was there first? Start with the whole.”"),
    _gd(intro="In this problem the answer box comes first.",
        steps=["The whole is 6.", "4 are taken away.", "Count the counters left: 2.", "Write 2 in the box: 2 = 6 − 4."],
        tools=[TFR(6), PWT(6, 4, 2)],
        point="The answer can be written first. The whole still comes after the =.", say="“= means is the same as. 2 is the same as 6 take away 4.”",
        ell="Read it both ways: “6 take away 4 is 2” and “2 is the same as 6 take away 4.”", tier2="Cover “= 6 − 4” first: “How many left?” Then uncover.",
        watch="Writing 6 in the box. Response: “The box is how many are left. Count the ones not crossed out.”"),
    _gd(intro="In this problem 3 children get out of the pool.",
        steps=["First there were 8 children.", "Then 3 got out: crossed out.", "Count the children left: 5.", "Write 8 − 3 = 5."],
        tools=[CTR(8), PWT(8, 3, 5)],
        point="A take away story: some leave, so the number gets smaller.", say="“Did the number get bigger or smaller? They got out, so we take away.”",
        ell="Act “get out”: step out of a hoop. Frame: “Now there are ___ in the pool.”", tier2="Act it out with 8 students in a hoop.",
        watch="Adding: 8 + 3 = 11. Response: “Did they get in or get out? Out means take away.”"),
    _gd(intro="In this problem Ebtisam and Rashid eat some cookies.",
        steps=["First there were 7 cookies.", "Ebtisam eats 3. Rashid eats 2.", "3 and 2 make 5: 5 were taken away.", "Count the cookies left: 2. Write 7 − 5 = 2."],
        tools=[CTR(7), PWT(7, 5, 2)],
        point="Two parts can be taken away in one story: put them together first.", say="“How many were eaten in all? 3 and 2 make 5.”",
        ell="Point to Ebtisam's 3, then Rashid's 2. Frame: “___ were eaten.”", tier2="Use 7 real cubes: Ebtisam takes 3, Rashid takes 2. Count what is left.",
        watch="Writing 7 − 3 = 4 and stopping. Response: “Rashid ate some too. How many were eaten in all?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 4 of the 9 counters are taken away.", tools=[TFR(9), PWT(9, 4, 5)],
        point="Whole − taken away = left.", steps=["First there were 9.", "4 are crossed out.", "Count the counters left: 5.", "Write 9 − 4 = 5."],
        tell="“Count the counters that are NOT crossed out.”", ell="Frame: “First 9. Then 4 taken away. Now 5.”", tier2="Cover the crossed out counters with a hand.",
        watch="Writing 9 − 5 = 4. Response: “How many were taken away? Count the crosses.”"),
    _gd(intro="In this problem 5 cubes take away 4 cubes.", tools=[{"k": "cube"}, PWT(5, 4, 1)],
        point="★ A picture subtraction: the first train is the whole, the train after − is taken away, so 5 − 4 leaves 1.", steps=["Count the first cubes: 5.", "Count the cubes after −: 4.", "Take 4 away from 5: 1 is left.", "Write 1."],
        tell="“The first cubes are the whole. Take away the second cubes.”", ell="Frame: “5 take away 4 is 1.”", tier2="Build 5 real cubes; take 4 off.",
        watch="Writing 9 (adds). Response: “Look at the sign: take away. Fewer are left.”"),
    _gd(intro="In this problem we take away all 4.", tools=[TFR(4), PWT(4, 4, 0)],
        point="Take away all of them: 0 are left.", steps=["Count the counters: 4.", "Cross out all 4.", "None are left: 0.", "Write 4 − 4 = 0."],
        tell="“None left is 0.”", ell="Show an empty hand: “zero, none.” Frame: “4 take away 4 is 0.”", tier2="Take 4 real counters off the frame. “How many now?”",
        watch="Leaving the box empty. Response: “How many are left? None. Write 0.”"),
    _gd(intro="In this problem 4 cars leave the parking lot.", tools=[CTR(10), BAR(10, 4, 6)],
        point="★★ Story: cross out the cars that leave.", steps=["First there were 10 cars.", "Cross out 4 cars.", "Count the cars left: 6.", "Write 10 − 4 = 6."],
        tell="“Cross out first. Then count the cars left.”", ell="Act “leave”: wave goodbye. Frame: “Now there are ___ cars.”", tier2="Use 10 cubes as cars; take 4 away.",
        watch="Writing 10 + 4 or 4 − 10. Response: “Leave means take away. Start with the 10 cars.”"),
    _gd(intro="In this problem the answer box comes first.", tools=[TFR(7), PWT(7, 4, 3)],
        point="★★ The answer can come first: ___ = 7 − 4.", steps=["Count the counters: 7.", "Cross out 4.", "Count the counters left: 3.", "Write 3 in the box."],
        tell="“The box is how many are left.”", ell="Read it aloud: “3 is the same as 7 take away 4.”", tier2="Cross out one at a time, saying “1, 2, 3, 4.”",
        watch="Writing 7 in the box. Response: “7 is the whole. How many are left?”"),
    _gd(intro="In this problem 2 apples fall from the tree.", tools=[CTR(9), PWT(9, 2, 7)],
        point="★★ Story: fall down means taken away.", steps=["First there were 9 apples.", "Cross out 2.", "Count the apples left: 7.", "Write 9 − 2 = 7."],
        tell="“Read the story. Which number was there first?”", ell="Act “fall down” with a hand. Frame: “Now there are ___ apples.”", tier2="Use 9 real counters; drop 2 off the table.",
        watch="Writing 2 − 9 = 7. Response: “Which number was there first? Start with the whole.”"),
    _gd(intro="In this problem 2 balloons pop. Then 1 more pops.", tools=[CTR(9), PWT(9, 3, 6)],
        point="★★★ Two parts taken away: 2 and 1 make 3.", steps=["First there were 9 balloons.", "Cross out 2. Then cross out 1 more.", "3 were taken away. Count the balloons left: 6.", "Write 9 − 3 = 6."],
        tell="“Cross out both parts before you count.”", ell="Read the story twice. Frame: “___ popped in all.”", tier2="Use 9 real counters; take 2, then 1.",
        reveals="Combines two parts taken away. Skip if overloaded.",
        watch="Writing 9 − 2 = 7. Response: “1 more popped. How many popped in all?”"),
    _gd(intro="In this problem we check Tariq. Tariq writes 3 − 8 = 5.", tools=[TFR(8), PWT(8, 3, 5)],
        point="★★★ The whole goes first: 8 − 3 = 5, not 3 − 8.", steps=["First there were 8.", "3 were taken away.", "The whole, 8, goes first.", "Circle no. Write 8 − 3 = 5."],
        tell="“Look at the first number. Is it the whole?”", ell="Thumbs down for wrong. Frame: “Tariq is wrong. The whole goes first.”", tier2="Forced choice: “Was 3 or 8 there first?”",
        reveals="Knows the whole goes first. Skip if overloaded.",
        watch="Agreeing because 5 is right. Response: “Can you take 8 away from 3? Start with the whole.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we cross out 2 of the 8 counters.", steps=["Count the counters: 8.", "Cross out 2.", "Count the counters left: 6.", "Write 8 − 2 = 6."],
        tools=[TFR(8), PWT(8, 2, 6)],
        point="Cross out, count what is left, write the whole first.", reveals="Crosses out, counts left, writes 8 − 2 = 6. Students who write 2 − 8 or 8 − 6 need tomorrow's pre-teach.",
        ell="Read the question aloud and point to the counters.", tier2="Read aloud; allow real counters.",
        watch="Writing 8 − 6 = 2 or 2 − 8 = 6. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check Rashid. Rashid writes 3 − 7 = 4.", steps=["First Rashid had 7 candies.", "Rashid ate 3.", "The whole, 7, goes first.", "Circle false. Write 7 − 3 = 4."],
        tools=[CTR(7), PWT(7, 3, 4)],
        point="The whole goes first in a subtraction.", reveals="False: 7 − 3 = 4. Knows the order of a subtraction.",
        ell="Teach “true” (thumbs up) and “false” (thumbs down) before they start. Read the story aloud.", tier2="Read aloud; let them point to the 7 candies first.",
        watch="Circling True because the numbers are right. Note it for tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# K W12: last week W11 (part-whole, number bonds within 10), last month W08 (the number line to 50), last term W07
# (compare numbers to 20), fluency (count to 10).
L["warm4"] = [
    dict(q=f'Count the counters.<div class="vis">{tf2(8, cell=34)}</div>', a="8", slide="Count the counters.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>smaller</b> number.{choices([16, 13])}', a="13", slide="Circle the smaller number: 16 or 13.", strand="Compare", when="last term", calc=False),
    dict(q=f'Write the missing number.<div class="vis">{_trk([38, 39, None, 41], cell=72, h=70, fs=34)}</div>', a="40", slide="Write the missing number.", strand="Number track", when="last month", calc=False),
    dict(q=f'Find the missing part.<div class="vis">{pw(9, [5, None], r=34, fs=30)}</div>', a="4", slide="The whole is 9. One part is 5. Find the other part.", strand="Part-whole", when="last week", calc=False),
]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]          # old 4-row form, for the PowerPoint builder
L["student_intro"] = "In this lesson we will take away and find how many are left. We will write a subtraction."

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
import html as _html, json as _json


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


# You Do ★ 2 (5 cubes − 4 cubes): a bare {"k": "cube"} -> 5 blue cubes loaded
_old = _html.escape(_json.dumps({"k": "cube"}))
assert _old in str(L["youdo"][1]["guide"])
L["youdo"][1]["guide"] = str(L["youdo"][1]["guide"]).replace(_old, _html.escape(_json.dumps({"k": "objects", "kind": "cube", "n": 5, "color": "blue"})), 1)


def T(whole, gone, say, thing="counters", tf=True):
    """First / Then / Now with real things, then a crossed-out drawing."""
    left = whole - gone
    return S(["First: put out " + str(whole) + " " + thing + ".", "Then: move " + str(gone) + " away into a cup.", "Now: count the ones left: " + str(left) + "."],
             ["Draw " + str(whole) + " circles.", "Cross out " + str(gone) + ". Count the ones not crossed out: " + str(left) + ".",
              "Write " + str(whole) + " \u2212 " + str(gone) + " = " + str(left) + "."],
             say, [TFR(whole) if tf and whole <= 10 else CTR(whole), PWT(whole, gone, left)])


add_support(L, {
    "prereq": [
        T(6, 2, "“2 are gone. Count only the ones left: 4.”"),
        S(["Put 9 counters on a ten frame.", "Touch each one: 1 to 9.", "1 space is empty: 9."], ["Draw a ten frame with 9 dots.", "Tick each dot as you count."], "“A full frame is 10. 1 empty space: 9.”", [TFR(9)]),
        S(["Hold 5 cubes. Take 2 away. Say: take away.", "Hold up the sign card that means take away: \u2212."], ["Draw +, \u2212 and =.", "Ring the take away sign: \u2212."], "“This sign means take away: minus.”",
          [CTR(5), PWT(5, 2, 3)]),
    ],
    "ido": [
        T(5, 3, "“First 5 birds. Then 3 flew away. Now 2 are left. 5 \u2212 3 = 2.”", thing="toy birds (or counters)"),
        T(7, 2, "“The whole, 7, goes first. 7 \u2212 2 = 5.”"),
    ],
    "wedo": [
        T(10, 3, "“First 10. Then 3 taken away. Now 7. 10 \u2212 3 = 7.”"),
        T(6, 4, "“2 are left. 2 = 6 \u2212 4: the same, written the other way.”"),
        S(["Put a hoop on the floor: the pool. 8 children stand in it.", "3 step out.", "Count who is still in: 5."], ["Draw 8 stick people in a ring.", "Cross out 3. Count the rest: 5."],
          "“8 in the pool, 3 get out, 5 are left: 8 \u2212 3 = 5.”", [CTR(8), PWT(8, 3, 5)]),
        S(["Put 7 cookies (counters).", "Ebtisam takes 3. Rashid takes 2. That is 5 taken.", "Count what is left: 2."], ["Draw 7 circles.", "Cross out 3, then 2 more. Count the rest: 2."],
          "“3 and 2 is 5 eaten. 7 \u2212 5 = 2.”", [CTR(7), PWT(7, 5, 2), BAR(7, 5, 2)]),
    ],
    "youdo": [
        T(9, 4, "“9 take away 4 leaves 5.”"),
        S(["Make a train of 5 cubes and a train of 4 cubes.", "Take 4 cubes off the 5 train.", "Count what is left: 1."], ["Draw 5 squares.", "Cross out 4. Count the rest: 1."],
          "“5 take away 4 leaves 1.”", [{"k": "objects", "kind": "cube", "n": 5, "color": "blue"}, PWT(5, 4, 1)]),
        T(4, 4, "“All 4 taken away: none left. 4 \u2212 4 = 0.”"),
        T(10, 4, "“10 cars, 4 leave, 6 are left.”", thing="toy cars"),
        T(7, 4, "“3 are left. 3 = 7 \u2212 4.”"),
        T(9, 2, "“9 apples, 2 fall, 7 are left.”"),
        S(["Put out 9 balloons (counters).", "2 pop: move 2 away. 1 more pops: move 1 away.", "3 are gone. Count what is left: 6."], ["Draw 9 circles.", "Cross out 2, then 1 more. Count the rest: 6."],
          "“2 and 1 is 3 popped. 9 \u2212 3 = 6.”", [CTR(9), PWT(9, 3, 6)]),
        S(["Hold 3 counters. Try to take 8 away: you cannot.", "Hold 8 counters. Take 3 away: 5 are left."], ["Draw 8 circles. Cross out 3.", "Write the whole first: 8 \u2212 3 = 5."],
          "“We start with the whole. Tariq started with 3, so Tariq is not right.”", [TFR(8), PWT(8, 3, 5)]),
    ],
    "exit": [
        T(8, 2, "“8 take away 2 leaves 6.”"),
        S(["Hold 7 candies (counters). Eat 3: move them away.", "4 are left. Which number did we start with? 7."], ["Draw 7 circles. Cross out 3.", "Write the whole first: 7 \u2212 3 = 4."],
          "“Rashid started with 3. The whole, 7, goes first. False.”", [CTR(7), PWT(7, 3, 4)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count counters.", steps=["Touch each counter.", "Say one number for each.", "Write 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 counters.”", tier2="Move each counter onto a ten frame.",
        watch="Counting a counter twice. Response: “Touch each one once.”", tools=[CTR(8), TFR(8)],
        support=S(["Put 8 counters on a ten frame, 1 at a time.", "5 on top, 3 below: 8."], ["Draw 8 dots.", "Tick each dot as you count."], "“The last number tells how many.”", [TFR(8)])),
    _gd(intro="In this box we find the smaller number.", steps=["Find 16 and 13 on a track.", "13 comes first.", "Circle 13."],
        point="Both have 1 ten. 13 has 3 ones, 16 has 6 ones, so 13 is smaller.", ell="Frame: “13 is smaller than 16.”", tier2="Build 13 and 16 with a ten frame and ones.",
        watch="Circling 16. Response: “Which has fewer ones?”", tools=[{"k": "compare", "a": 16, "b": 13}, {"k": "numbertrack", "from": 10, "to": 20}],
        support=S(["Build 13: a full ten frame and 3. Build 16: a full ten frame and 6.", "Compare the ones: 3 is fewer."], ["Draw 2 cube towers: 13 and 16.", "Ring the shorter: 13."],
                  "“Same tens. Fewer ones makes 13 smaller.”", [{"k": "tenframe", "frames": 2, "count": 10, "count2": 3}, {"k": "compare", "a": 16, "b": 13}])),
    _gd(intro="In this box we find the missing number on a track.", steps=["Read 38, 39.", "After 39 comes a new ten: 40.", "Check: 40, then 41. Write 40."],
        point="After 9 ones we make a new ten: 3 tens and 9, then 4 tens.", ell="Frame: “After 39 comes 40.”", tier2="Count on along a hundred square from 38.",
        watch="Writing 30 or 310. Response: “3 tens and 9, 1 more makes 4 tens.”", tools=[{"k": "numbertrack", "from": 38, "to": 41, "hide": [40], "marker": 39}],
        support=S(["Show 3 tens and 9 ones.", "Add 1 one: 10 ones make a new ten. 4 tens: 40."], ["Draw the track 38, 39, ___, 41.", "Hop on 1 from 39: 40."], "“1 more than 39 is 40.”",
                  [{"k": "bundles", "tens": 3, "ones": 9}, {"k": "hundred", "window": [31, 50], "shade": [39]}])),
    _gd(intro="In this box we find the missing part.", steps=["The whole is 9.", "One part is 5.", "5 and 4 make 9. Write 4."],
        point="The 2 parts together make the whole: 5 and 4 make 9.", ell="Frame: “5 and 4 make 9.”", tier2="Put 9 counters on the whole. Move 5 to a part. Count the rest.",
        watch="Writing 14 (adding). Response: “9 is the whole. Can a part be bigger?”", tools=[{"k": "partwhole", "whole": 9, "parts": [5, "?"], "answer": 4}],
        support=S(["Put 9 counters on the whole of a mat.", "Move 5 to one part. Count the rest: 4."], ["Draw 9 dots. Ring 5.", "Count the dots not ringed: 4."], "“5 and 4 make 9.”",
                  [{"k": "partwhole", "whole": 9, "parts": [5, "?"], "answer": 4}, {"k": "tenframe", "count": 9}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Take away and write how many are left: the whole on a ten frame with the taken ones crossed out (the page's picture;
# the whole is written first) first; the story acted out in its scene with the subtraction building under it (planned
# storymat, show "sentence") second; the part-whole (whole, part taken away, part left) third, the bridge to the
# written 5 - 3 = 2. Two take-aways (3 and 2): the bar model with both parts.
from lessons import set_best, set_support_tools  # noqa: E402
TF = lambda a: {"k": "tenframe", "count": a}
ST = lambda scene, item, a, b: {"k": "storymat", "scene": scene, "item": item, "start": a, "change": b, "action": "leave", "show": "sentence", "answer": a - b}
PQ = lambda a, b: {"k": "partwhole", "whole": a, "parts": [b, "?"], "answer": a - b}
HL = lambda a, b, scene="plate", item="counter": [TF(a), ST(scene, item, a, b), PQ(a, b)]
WF = lambda a, b: [PQ(a, b), {"k": "equationbalance", "left": f"{b} − {a}", "right": f"{a - b}", "show": "numbers"}, TF(a)]
set_best(L, {
    "warm": [
        [TF(8), {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "compare", "a": 16, "b": 13}, {"k": "tenframe", "frames": 2, "count": 10, "count2": 3}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}],
        [{"k": "numbertrack", "from": 38, "to": 41, "hide": [40], "marker": 39}, {"k": "bundles", "tens": 3, "ones": 9}, {"k": "hundred", "window": [31, 50], "shade": [39], "hide": [40]}],
        [PQ(9, 5), TF(9), {"k": "partmat", "whole": 9, "parts": [5, 4], "start": "whole", "hide": "part"}],
    ],
    "prereq": [HL(6, 2), [TF(9), {"k": "countmat", "n": 9, "kind": "cube", "layout": "array"}, {"k": "fingers", "n": 9}],
               [{"k": "storymat", "scene": "plate", "item": "counter", "start": 5, "change": 2, "action": "leave", "show": "sentence", "answer": 3}, {"k": "counters", "n": 5, "rows": 5}, PQ(5, 2)]],
    "ido": [HL(5, 3, "tree", "bird"), HL(7, 2)],
    "wedo": [HL(10, 3), HL(6, 4), HL(8, 3, "beach", "child"),
             [{"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [3, 2, "?"], "answer": 2}, ST("plate", "cookie", 7, 5), TF(7)]],
    "youdo": [HL(9, 4), [{"k": "cube", "n": 5}, PQ(5, 4), TF(5)], HL(4, 4), HL(10, 4, "park", "car"), HL(7, 4), HL(9, 2, "tree", "apple"),
              [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [2, 1, "?"], "answer": 6}, ST("park", "balloon", 9, 3), TF(9)], WF(8, 3)],
    "exit": [HL(8, 2), WF(7, 3)],
})
set_support_tools(L, {
    "warm": [
        (TF(8), {"k": "dotcards", "n": 8, "layout": "frame"}),
        ({"k": "tenframe", "frames": 2, "count": 10, "count2": 3}, {"k": "cube", "towers": [13, 16]}),
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "numbertrack", "from": 38, "to": 41, "hide": [40]}),
        ({"k": "partmat", "whole": 9, "parts": [5, 4], "start": "whole"}, {"k": "dotcards", "n": 9, "layout": "frame", "parts": [5, 4]}),
    ],
    "prereq": [(ST("plate", "counter", 6, 2), TF(6)), (TF(9), TF(9)), ({"k": "cube", "n": 5}, {"k": "counters", "n": 5, "rows": 5})],
    "ido": [(ST("tree", "bird", 5, 3), TF(5)), (ST("plate", "counter", 7, 2), TF(7))],
    "wedo": [(ST("plate", "counter", 10, 3), TF(10)), (ST("plate", "counter", 6, 4), TF(6)), (ST("beach", "child", 8, 3), {"k": "counters", "n": 8, "rows": 5}),
             (ST("plate", "cookie", 7, 5), {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [5, "?"], "answer": 2})],
    "youdo": [(ST("plate", "counter", 9, 4), TF(9)), ({"k": "cube", "towers": [5, 4]}, {"k": "objects", "kind": "cube", "n": 5, "color": "blue"}), (ST("plate", "counter", 4, 4), TF(4)),
              (ST("park", "car", 10, 4), TF(10)), (ST("plate", "counter", 7, 4), TF(7)), (ST("tree", "apple", 9, 2), TF(9)), (ST("park", "balloon", 9, 3), {"k": "counters", "n": 9, "rows": 5}),
              ({"k": "counters", "n": 8, "rows": 5}, TF(8))],
    "exit": [(ST("plate", "counter", 8, 2), TF(8)), ({"k": "counters", "n": 7, "rows": 5}, PQ(7, 3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 13], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'compare', 'a': 16, 'b': 13}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[39, 40, 41], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'numbertrack', 'from': 38, 'to': 41, 'hide': [40], 'marker': 39}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, '?'], 'answer': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the take away sign.', correct_when='Points to −', tool={'k': 'counters', 'n': 5, 'rows': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 5 − 3 = 2. 2 birds are left.', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 7 − 2 = 5', tool={'k': 'tenframe', 'count': 7}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 10 − 3 = 7', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 = 6 − 4', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 8 − 3 = 5', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 7 − 5 = 2. 2 cookies are left.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 7, 'parts': [3, 2, '?'], 'answer': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 9 − 4 = 5', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'cube', 'n': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[0, 1], answer=0, correct_when='Shows the 0 card: 4 − 4 = 0', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 10 − 4 = 6. 6 cars are left.', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 = 7 − 4', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 9 − 2 = 7. 7 apples are left.', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 9 − 3 = 6. 6 balloons are left.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 9, 'parts': [2, 1, '?'], 'answer': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The whole goes first: 8 − 3 = 5.', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, '?'], 'answer': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 8 − 2 = 6', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 7 − 3 = 4', tool={'k': 'partwhole', 'whole': 7, 'parts': [3, '?'], 'answer': 4}),
    ],
})
