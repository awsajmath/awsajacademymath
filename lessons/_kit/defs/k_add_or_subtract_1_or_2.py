"""Kindergarten · Add or subtract 1 or 2.
Sources: WRM Year 1 Autumn Block 2 Step 17 teaching slides, worksheet, TA pre-teach and TA worksheet, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are our own: story bands (more / fewer),
big 0 to 10 number lines with the start circled and jumps of 1 drawn forward (add) or back (subtract).
CCSS test format added (Tim, 24 Nov, OA test Q7): a horizontal within-5 fluency set with no pictures (You Do + Exit).
Year build yb29."""
import svg
from lessons import _gd
from defs._k_w09 import trk
from defs._yb01 import w4, wcount, wcmp, wtrack, take_row, two_rows, vis, big, fr, frs, choices, TF, MINUS
from defs._k_w13 import who_has, two_col
from defs._k_w10 import many, RED, YEL, BLU
from defs.k_number_bonds_to_10 import pw
from defs._yb09 import labels_only as _lo


def labels_only(s):
    """the dashed ? box is a label, not a write-in cell."""
    return _lo(s).replace('fill="white" stroke="#222" stroke-width="2" stroke-dasharray', 'fill="#fffffe" stroke="#222" stroke-width="2" stroke-dasharray')

M = MINUS
_F = 'font-family="Andika, sans-serif"'
GRN = "#2e9d47"
T = dict(cell=62, h=58, fs=27)


def nlj(start=None, jumps=0, rings=(), unit=34, fs=30, write=True, lo=0, hi=10):
    """a 0 to 10 number line. jumps > 0: arcs of 1 going RIGHT from start (add, green);
    jumps < 0: arcs going LEFT (subtract, red). rings = numbers circled."""
    n = hi - lo
    x0, y0 = 22, 70
    body = f'<line x1="{x0-12}" y1="{y0}" x2="{x0+n*unit+12}" y2="{y0}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        body += (f'<line x1="{x}" y1="{y0-11}" x2="{x}" y2="{y0+11}" stroke="#222" stroke-width="2.4"/>'
                 f'<text x="{x}" y="{y0+15+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>')
        if v in rings:
            body += f'<circle cx="{x}" cy="{y0+15+fs*0.64}" r="{fs*0.72}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    if start is not None and jumps:
        d = 1 if jumps > 0 else -1
        col = GRN if d > 0 else RED
        for j in range(abs(jumps)):
            a, b = x0 + (start - lo + d * j) * unit, x0 + (start - lo + d * (j + 1)) * unit
            body += f'<path d="M{a+3*d},{y0-14} Q{(a+b)/2},{y0-58} {b-3*d},{y0-14}" fill="none" stroke="{col}" stroke-width="3.4"/>'
            body += f'<polygon points="{b-3*d},{y0-13} {b-12*d},{y0-24} {b+1*d},{y0-26}" fill="{col}"/>'
    out = svg._svg(2 * x0 + n * unit, y0 + 26 + fs, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out


def add(a="{B}", b="{B}", c="{B}"):
    return fr(f"{a} + {b} = {c}")


def sub(a="{B}", b="{B}", c="{B}"):
    return fr(f"{a} {M} {b} = {c}")


def NL(start=None, jumps=0):
    """numberline tool set-up, 0 to 10, with the problem's jumps."""
    t = {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}
    if start is not None:
        t["marks"] = [start]
        d = 1 if jumps > 0 else -1
        if jumps:
            t["jumps"] = [[start + d * i, start + d * (i + 1), ""] for i in range(abs(jumps))]
    return t


TFK = lambda n: {"k": "tenframe", "count": n}
CT = lambda n: {"k": "counters", "n": n}

W4, WARM = w4([
    wcount(9),
    wtrack("Count forwards.", [37, 38, 39, None], 40, strand="Count to 50", when="last term"),
    wcmp("biggest", [6, 9, 3], 9),
    dict(q=f'Find the missing part.{vis(pw(6, [4, None], r=34, fs=30))}', a="2", slide="The whole is 6. One part is 4. Find the other part.",
         strand="Number bonds", when="last month"),
])

L = dict(
    id="K_Add_or_subtract_1_or_2", warm_h=30, check_h=46,
    tools=["numberline", "tenframe", "counters", "numbertrack"],
    grade="Kindergarten",
    title="Add or subtract 1 or 2",
    ican="I can add or subtract 1 or 2 by jumping on a number line.",
    ccss="K.OA.A.5",
    wrm="WRM Year 1 · Autumn Block 2 · Step 17",
    warm_domains=["Counting", "Count to 50", "Compare", "Number bonds"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'What is 1 more than 6?{choices([5, 7])}', a="7", slide="What is 1 more than 6? 5 or 7?"),
        dict(q=f'Count backwards.{vis(trk([8, 7, 6, None], **T))}', a="5", slide="Count backwards: 8, 7, 6, ___"),
        dict(q=f'Circle the row with <b>fewer</b>.{vis(two_rows(5, 3, r=16, gap=40))}', a="the bottom row (3)", slide="Circle the row with fewer counters."),
    ],
    intro=dict(
        vocab=[("more", "add: jump forward"), ("fewer", "subtract: jump back"), ("number line", "numbers in order on a line")],
        svg=nlj(5, 2, rings=(5,), unit=54, fs=32, write=False),
        rule="2 more: add 2. Jump forward 2. 2 fewer: subtract 2. Jump back 2. The number you land on is the answer.",
        stem="2 more than ___ is ___. 2 fewer than ___ is ___.",
    ),
    ido=[
        dict(prompt="Mo has 4 apples. Khadija has 1 more than Mo. Find how many Khadija has.",
             svg=labels_only(who_has([("Mo", many("apple", 4)), ("Khadija", "?")], lw=80)), work=add(4, 1), a="4 + 1 = 5. Khadija has 5 apples.",
             notes="SAY: “1 more means add 1.” Draw Mo's 4 apples again for Khadija, then 1 more. Count: 5. Write 4 + 1 = 5."),
        dict(wide=True, prompt="Use the number line. Complete the addition.", svg=nlj(4, 2, rings=(4,), write=False), work=add(4, 2), a="4 + 2 = 6",
             notes="Circle 4. Jump forward 1: 5. Jump forward 1 more: 6. “Do not count 4. Jump, then say the number.” 4 + 2 = 6."),
        dict(wide=True, prompt="Use the number line. Complete the subtraction.", svg=nlj(6, -2, rings=(6,)), work=sub(6, 2), a=f"6 {M} 2 = 4",
             notes="Circle 6. Jump back 1: 5. Jump back 1 more: 4. “Subtract means jump back.” 6 − 2 = 4."),
    ],
    wedo=[
        dict(prompt="Rashid has 7 candies. Mo has 2 fewer than Rashid. Find how many Mo has.",
             svg=labels_only(who_has([("Rashid", many("sweet", 7)), ("Mo", "?")], lw=80, per=4)), work=sub(7, 2), a=f"7 {M} 2 = 5. Mo has 5 candies.",
             notes="ASK: “Fewer: does Mo have more or less? So add or subtract?” Partners jump back 2 from 7 on a number line: 5."),
        dict(wide=True, prompt="Complete both. What do you notice?", svg=svg.stack(nlj(9, -1, rings=(9,), write=False), nlj(6, 2, rings=(6,), write=False), gap=14),
             work=sub(9, 1) + add(6, 2), a=f"9 {M} 1 = 8 and 6 + 2 = 8. Both land on 8.",
             notes="ASK: “Where does each one land?” Both on 8. “Different jumps, same number.” Point: one jumps back, one jumps forward."),
        dict(wide=True, prompt="Khadija says 5 − 2 = 4. True or false?", svg=nlj(rings=(5,)), work=TF + sub(5, 2), a=f"False. 5 {M} 2 = 3. Khadija counted the 5.",
             notes="Khadija said “5, 4” and counted the start. Jump first: 1 jump to 4, 2 jumps to 3. 5 − 2 = 3."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Use the number line. Complete the addition.", svg=nlj(3, 1, rings=(3,), write=False), work=add(3, 1), a="3 + 1 = 4"),
        dict(wide=True, stars=1, prompt="Use the number line. Complete the subtraction.", svg=nlj(7, -1, rings=(7,)), work=sub(7, 1), a=f"7 {M} 1 = 6"),
        dict(stars=1, prompt="Saad has 5 apples. Joud has 2 more. Find how many Joud has.", svg=labels_only(who_has([("Saad", many("apple", 5)), ("Joud", "?")], lw=80, per=3)),
             work=add(5, 2), a="5 + 2 = 7. Joud has 7 apples."),
        dict(wide=True, stars=2, prompt="Circle 8. Draw 2 jumps back.", svg=nlj(), work=sub(8, 2), a=f"8 {M} 2 = 6"),
        dict(wide=True, stars=2, prompt="Circle 2. Draw 2 jumps forward.", svg=nlj(), work=add(2, 2), a="2 + 2 = 4"),
        dict(stars=2, prompt="Write the answer.", work=add(1, 2) + sub(5, 1) + add(0, 2) + sub(3, 2), a=f"1 + 2 = 3 · 5 {M} 1 = 4 · 0 + 2 = 2 · 3 {M} 2 = 1"),
        dict(wide=True, stars=3, prompt="Jaber: “1 less than my number is 6.” Find Jaber's number.", svg=nlj(rings=(6,)), work=sub("{B}", 1, 6), a=f"7. 7 {M} 1 = 6"),
        dict(stars=3, multistep=True, prompt="Nasser has 8 carrots. Nasser eats 1. Then Nasser eats 1 more. Find how many are left.",
             svg=nlj(rings=(8,)), work=sub(8, 1) + sub("{B}", 1), a=f"8 {M} 1 = 7 · 7 {M} 1 = 6. Nasser has 6 carrots left."),
    ],
    exit=[
        dict(wide=True, prompt="Write the answer.", work=add(2, 1) + sub(4, 2) + sub(3, 3) + add(3, 2),
             a=f"2 + 1 = 3 · 4 {M} 2 = 2 · 3 {M} 3 = 0 · 3 + 2 = 5"),
        dict(wide=True, prompt="Joud has 9 candies. Bilal has 2 fewer than Joud. Find how many Bilal has.", svg=nlj(rings=(9,)), work=sub(9, 2),
             a=f"9 {M} 2 = 7. Bilal has 7 candies."),
    ],
)
L["student_intro"] = "In this lesson we will add or subtract 1 or 2. We jump forward to add. We jump back to subtract."

# ---------- Guide D (Y1 Aut B2 Step 17), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 17 · Add or subtract 1 or 2"
L["guide_url"] = "https://drive.google.com/file/d/1-vvjuZszE09HVfzoCZXR4wYiFasAx-kO/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding 1 or 2 means jumping forward on the number line and subtracting 1 or 2 means jumping back: “2 more than ___ is ___.” “2 fewer than ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> “more” means add, “fewer” and “less” mean subtract. The start number is not a jump: jump first, then say the number you land on.</div>
<h4>Key model</h4><p>A 0 to 10 number line: start circled, jumps forward (green) to add, jumps back (red) to subtract.</p>
<h4>Avoid</h4><p>Numbers over 10; counting the start number as a jump (5 − 2 = 4).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), count to 50 (last term), compare (last month), number bonds (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 more than 6 is 7.</li><li>Count backwards: 8, 7, 6, 5.</li><li>Fewer means less: the row of 3 has fewer.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 more and 1 less are not secure, stay here. Run the instructional assistant pre-teach: build a number on a ten frame, take 1 away, say “1 less than ___ is ___.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = add: jump forward</li><li><b>fewer / less</b> = subtract: jump back</li><li><b>number line</b> = numbers in order on a line</li></ul>
<h4>Teacher words</h4><ul><li>“Is it more or fewer? So do we add or subtract?”</li><li>“Start at ___. Jump forward or back?”</li><li>“Jump, then say the number you land on.”</li></ul>
<h4>Routine</h4><p>Read the word, choose add or subtract, circle the start, jump, say the stem, write the sentence.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Story: 1 more apple. More means add.</li><li>Number line: circle 4, jump forward 2, land on 6.</li><li>Number line: circle 6, jump back 2, land on 4.</li><li>Say the stem, then write the number sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start (5 − 2 = 4):</b> “Do not say 5. Jump, then say 4, jump, then say 3.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “more” or “fewer”. Partner B says “add” or “subtract” and jumps. Swap.</p>
<h4>Watch for</h4><ul><li><b>Adds for “fewer”:</b> “Fewer: is the answer bigger or smaller?”</li><li><b>Counts the start (Khadija):</b> “Jump first, then say the number.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a number line and a ten frame on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: more is add and jump forward; fewer is subtract and jump back. Leave the ★★★ problems until the jumps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 + 1 = 3, 4 − 2 = 2, 3 − 3 = 0, 3 + 2 = 5: quick facts with no pictures (the assessment format).</li><li>Bilal has 2 fewer than 9: 9 − 2 = 7. Shows: fewer means subtract.</li></ul>
<h4>Show call</h4><p>Show a 0 to 10 line. “Prove 8 − 1 lands on the same number as 5 + 2.” Both land on 7.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“2 more than ___ is ___.” “2 fewer than ___ is ___.” “I start on ___. I jump ___. I land on ___.”</p><h4>Support</h4><p>A floor number line, a number track, a ten frame and counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ are left.”",
    tier2="Touch each counter once; count forwards on a hundred square from 37; build cube towers of 6, 9 and 3; use 6 cubes for the part-whole model.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 1 more than 6.", tools=[TFK(6)], steps=["Show 6 on a ten frame.", "Add 1 more.", "Count: 7."],
        point="1 more is the next number when we count.", say="“What comes after 6?”", ell="Frame: “1 more than 6 is ___.”",
        tier2="6 counters on a ten frame; add 1 and count.", watch="Circling 5 (1 less). Response: “More: do we get bigger or smaller?”"),
    _gd(intro="In this problem we count backwards.", tools=[{"k": "numbertrack", "from": 8, "to": 5, "hide": [5]}], steps=["Say 8, 7, 6.", "What comes next going back?", "Write 5."],
        point="Counting back is going down 1 each time.", say="“8, 7, 6, ... what comes next?”", ell="Choral count back from 10, then point and say.",
        tier2="Point along a number track as you count back.", watch="Writing 7 or 9. Response: “Going back, the numbers get smaller.”"),
    _gd(intro="In this problem we find the row with fewer.", tools=[{"k": "counters", "n": 8, "rows": 5}], steps=["Look at both rows.", "Match the counters 1 to 1.", "Circle the row with fewer."],
        point="Fewer means less: not as many.", say="“Which row has fewer?”", ell="Teach “fewer” with 2 hands: one big pile, one small pile.",
        tier2="Line up real counters in 2 rows and match them.", watch="Circling the longer row. Response: “Fewer is the smaller amount.”",
        stuck="Gate: if 1 more / 1 less is not secure, run the instructional assistant pre-teach (ten frame, take 1 away) first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: more, fewer, number line.",
                       point="Add 1 or 2: jump forward. Subtract 1 or 2: jump back. Each jump is 1, so 2 jumps is 2 more or 2 fewer.",
                       ell="Pre-teach 3 words: more, fewer, number line. Gesture: hand moves right for “more”, left for “fewer”.",
                       student="“2 more than ___ is ___.” “2 fewer than ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: students walk on a floor number line, 1 step for each jump, then say where they land.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem Khadija has 1 more apple than Mo.", tools=[TFK(4), NL(4, 1)],
        steps=["Count Mo's apples: 4.", "1 more means add 1.", "4 and 1 more is 5.", "Write 4 + 1 = 5."],
        point="1 more means add 1: Khadija has the same as Mo and 1 extra, so the number goes up by 1.", say="“More means add.”",
        student="“1 more than 4 is 5.”", ell="Point to Mo, then Khadija. Frame: “Khadija has ___ apples.”",
        tier2="Build Mo's 4 with counters, add 1 for Khadija, count all.", watch="Writing 3 (1 less). Response: “More: does Khadija have more or less?”"),
    _gd(intro="In this problem we add 2 on the number line.", tools=[NL(4, 2)],
        steps=["Circle 4.", "Jump forward 1: 5.", "Jump forward 1: 6.", "Write 4 + 2 = 6."],
        point="Adding 2 is 2 jumps forward: each jump is 1 more.", say="“Jump, then say the number you land on.”", student="“I start on 4. I jump forward 2. I land on 6.”",
        ell="Students jump a finger and say each landing number.", tier2="Walk 2 steps on a floor number line from 4.",
        watch="Saying 5 (counted the 4 as a jump). Response: “4 is the start. Jump first.”"),
    _gd(intro="In this problem we subtract 2 on the number line.", tools=[NL(6, -2)],
        steps=["Circle 6.", "Jump back 1: 5.", "Jump back 1: 4.", f"Write 6 {M} 2 = 4."],
        point="Subtracting 2 is 2 jumps back: the answer gets smaller.", say="“Subtract means jump back.”", student="“I start on 6. I jump back 2. I land on 4.”",
        ell="Gesture left for “back”. Frame: “2 fewer than 6 is ___.”", tier2="Walk back 2 steps on a floor number line.",
        watch="Jumping forward to 8. Response: “Subtract: bigger or smaller? Go back.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem Mo has 2 fewer candies than Rashid.", tools=[NL(7, -2), CT(7)],
        steps=["Rashid has 7.", "Fewer means subtract.", "Jump back 2: 5.", f"Write 7 {M} 2 = 5."],
        point="Fewer means subtract: Mo has 2 less than Rashid, so the number goes down.", say="“More or fewer? So add or subtract?”",
        ell="Frame: “Mo has ___ candies.”", tier2="7 counters; take 2 away.", watch="Writing 9. Response: “Fewer: is it bigger or smaller?”"),
    _gd(intro="In this problem 2 different jumps land on the same number.", tools=[NL(9, -1), NL(6, 2)],
        steps=["9, jump back 1: 8.", "6, jump forward 2: 8.", "Both land on 8."],
        point="Different starts and jumps can land on the same number: 9 − 1 and 6 + 2 both make 8.", say="“Where does each one land?”",
        student="“They both land on 8, but the jumps are different.”", ell="Frame: “They both land on ___.”",
        tier2="Two floor number lines: 2 students jump at the same time.", watch="Writing 10 for 9 − 1. Response: “Subtract: jump back.”"),
    _gd(intro="In this problem we check Khadija. Khadija says 5 − 2 = 4.", tools=[NL(5, -2)],
        steps=["Circle 5.", "Jump back 2: 4, 3.", "Land on 3: Khadija is wrong.", "Circle False."],
        point="The start is not a jump: Khadija said “5, 4”, so Khadija counted the start.", say="“Jump first, then say the number.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Count the jumps on fingers: 1, 2.",
        watch="Agreeing with Khadija. Response: “How many jumps did Khadija make? Count the arcs.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 1.", tools=[NL(3, 1)], steps=["Circle 3.", "Jump forward 1.", "Land on 4. Write 4."],
        point="1 more is 1 jump forward.", tell="“Jump, then say the number.”", ell="Frame: “1 more than 3 is ___.”",
        tier2="Finger on 3, 1 jump.", watch="Writing 3. Response: “3 is the start. Where do you land?”"),
    _gd(intro="In this problem we subtract 1.", tools=[NL(7, -1)], steps=["Circle 7.", "Jump back 1.", "Land on 6. Write 6."],
        point="1 fewer is 1 jump back.", tell="“Subtract: jump back.”", ell="Frame: “1 fewer than 7 is ___.”",
        tier2="Finger on 7, 1 jump back.", watch="Writing 8. Response: “Back means smaller.”"),
    _gd(intro="In this problem Joud has 2 more apples than Saad.", tools=[TFK(5), NL(5, 2)], steps=["Count Saad's apples: 5.", "More means add 2.", "5, then 6, 7. Write 7."],
        point="2 more means add 2: Joud has Saad's 5 and 2 extra.", tell="“More means add.”", ell="Frame: “Joud has ___ apples.”",
        tier2="5 counters, add 2, count all.", watch="Writing 3. Response: “More: bigger or smaller?”"),
    _gd(intro="In this problem we draw 2 jumps back from 8.", tools=[NL(8, -2)], steps=["Circle 8.", "Draw 1 jump to 7, 1 jump to 6.", "Write 6."],
        point="★★ Draw the jumps yourself: each arc is 1.", tell="“Start each jump on a number. End on the next number.”", ell="Frame: “I land on ___.”",
        tier2="Use the number line tool first, then draw.", watch="Drawing jumps forward. Response: “Subtract: which way?”"),
    _gd(intro="In this problem we draw 2 jumps forward from 2.", tools=[NL(2, 2)], steps=["Circle 2.", "Draw 1 jump to 3, 1 jump to 4.", "Write 4."],
        point="★★ 2 jumps forward is add 2.", tell="“Count the arcs: 1, 2.”", ell="Frame: “2 more than 2 is ___.”",
        tier2="Walk it on a floor number line.", watch="Landing on 3 (1 jump). Response: “Count your jumps.”"),
    _gd(intro="In this problem we write quick facts. There are no pictures.", tools=[{"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}, TFK(1)],
        steps=["Read the first number.", "+ means jump forward. − means jump back.", "Jump in your head (or on fingers).", "Write the answer."],
        point="★★ Quick facts within 5, written across: the jumps are the same idea without the picture.", tell="“Look at the sign first: + or −.”",
        ell="Read each fact aloud: “4 plus 1 is ___.”", tier2="Give a 0 to 5 number track to point on.",
        watch=f"Adding for 5 {M} 1. Response: “Look at the sign. − means jump back.”", reveals="Fluency within 5 (CCSS assessment format)."),
    _gd(intro="In this problem we find Jaber's number.", tools=[NL(6, 1)], steps=["1 less than Jaber's number is 6.", "So Jaber's number is 1 more than 6.", "Jump forward 1: 7."],
        point="★★★ Work backwards: 1 less got to 6, so the start is 1 more than 6.", tell="“Check: 7 − 1 = 6?”", ell="Frame: “Jaber's number is ___.”",
        tier2="Try numbers: start on 7, jump back 1. Do you land on 6?", watch="Writing 5. Response: “Check it: 5 − 1 is 4, not 6.”",
        reveals="Reasons backwards. Skip if overloaded."),
    _gd(intro="In this problem Nasser eats 1 carrot, then 1 more.", tools=[NL(8, -2), CT(8)], steps=["Nasser has 8.", f"Eats 1: 8 {M} 1 = 7.", f"Eats 1 more: 7 {M} 1 = 6.", "6 are left."],
        point="★★★ Two steps: take away 1, then 1 again. That is the same as 2 fewer: 8 − 2 = 6.", tell="“Use your first answer to start step 2.”",
        ell="Act it out with 8 carrots or counters. Frame: “Nasser has ___ left.”", tier2="8 counters: remove 1, then 1 more.",
        watch="Starting step 2 at 8 again. Response: “How many after the first carrot? Start there.”", reveals="Two-step take away. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write quick facts with no pictures.", tools=[{"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}], steps=["Look at the sign.", "Jump forward for +, back for −.", "Write each answer."],
        point="Fluency within 5 (the assessment format).", reveals=f"3, 2, 0, 5. 3 {M} 3 = 0: take all away, none left.", ell="Read the facts aloud once.",
        tier2="Read aloud; no other help.", watch="Adding for − facts. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem Bilal has 2 fewer candies than Joud.", tools=[NL(9, -2)], steps=["Fewer means subtract.", "Circle 9. Jump back 2.", "Write 7."],
        point="Fewer means subtract.", reveals="7. Students who write 11 added for “fewer”.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Writing 8 (counted the start). Note it for tomorrow."),
]): p["guide"] = g


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _jump(a, n, story=None):
    """support card for a + n (n > 0) or a - |n| (n < 0) on the 0 to 10 number line."""
    r, k = a + n, abs(n)
    fw = n > 0
    con = [f"Put {a} counters on a ten frame.", (f"Add {k} yellow counter{'s' if k > 1 else ''}." if fw else f"Take {k} counter{'s' if k > 1 else ''} away."),
           f"Count what is there now: {r}."]
    if story:
        con[0] = f"Act it out: {story}."
    vis = [f"Draw a number line 0 to 10. Ring {a}.", f"Draw {k} jump{'s' if k > 1 else ''} {'forward' if fw else 'back'}, 1 number each.", f"Write the number you land on: {r}."]
    say = (f"“{k} more than {a} is {r}. Add means jump forward.”" if fw else f"“{k} fewer than {a} is {r}. Subtract means jump back.”")
    return dict(concrete=con, visual=vis, say=say, ideas=f"Walk it on a floor number line: stand on {a}, take {k} step{'s' if k > 1 else ''}.",
                tools=[NL(a, n), TFK(a)])


_SUP = {
    "prereq": [
        dict(concrete=["Put 6 counters on a ten frame.", "Add 1 counter.", "Count: 7. More makes it bigger."],
             visual=["Draw a track 4 to 8. Ring 6.", "Hop 1 box right: 7."], say="“1 more than 6 is 7. 5 is 1 less.”", tools=[TFK(6), {"k": "numbertrack", "from": 4, "to": 8, "marker": 6}]),
        dict(concrete=["Stand on 8 on a floor number track.", "Step back 1 at a time: 7, 6.", "One more step back: 5."],
             visual=["Point to 8, 7, 6 on the track.", "Say the next number going back: 5."], say="“Going back, each number is 1 less: 8, 7, 6, 5.”",
             tools=[{"k": "numbertrack", "from": 8, "to": 5, "hide": [5]}]),
        dict(concrete=["Make a row of 5 counters and a row of 3.", "Match them 1 to 1.", "The row with gaps has fewer: 3."],
             visual=["Draw lines to match each top dot to a bottom dot.", "2 top dots have no partner. The bottom row has fewer."],
             say="“Fewer means not as many. 3 is fewer than 5.”", tools=[{"k": "counters", "n": 8, "rows": 5}]),
    ],
    "ido": [_jump(4, 1, "Mo has 4 cubes; Khadija takes 4 cubes and 1 more"), _jump(4, 2), _jump(6, -2)],
    "wedo": [_jump(7, -2, "Rashid has 7 cubes; Mo takes 2 fewer"),
             dict(concrete=["Put 9 counters on a ten frame. Take 1 away: 8.", "Put 6 counters on a second frame. Add 2: 8.", "Compare: both frames show 8."],
                  visual=["Draw 2 number lines.", "Ring 9 and jump back 1. Ring 6 and jump forward 2.", "Ring 8 on both lines."],
                  say="“Different jumps, same number: both land on 8.”", tools=[NL(9, -1), NL(6, 2), TFK(8)]),
             dict(concrete=["Put 5 counters on a ten frame.", "Take 2 away, 1 at a time: 4, 3.", "3 are left, not 4. Khadija is wrong."],
                  visual=["Ring 5 on a number line.", "Draw 2 jumps back. Count the arcs: 1, 2.", "You land on 3."],
                  say="“5 is the start, not a jump. Jump, then say the number: 4, 3.”", tools=[NL(5, -2), TFK(5)])],
    "youdo": [_jump(3, 1), _jump(7, -1), _jump(5, 2, "Saad has 5 cubes; Joud takes 5 cubes and 2 more"), _jump(8, -2), _jump(2, 2),
              dict(concrete=["Use 5 counters for each fact.", "+: put counters on. −: take counters off.", "Count what is there. Write it."],
                   visual=["Draw a number line 0 to 5.", "Ring the first number. Jump forward for +, back for −.", "1 + 2 = 3, 5 − 1 = 4, 0 + 2 = 2, 3 − 2 = 1."],
                   say="“Look at the sign first. + jumps forward. − jumps back.”", tools=[{"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}, TFK(1)]),
              dict(concrete=["Put 6 counters on a ten frame.", "Jaber's number is 1 more: add 1. Now 7.", "Check: take 1 away from 7. You get 6."],
                   visual=["Ring 6 on a number line.", "Jump forward 1: 7.", "Check: 7, jump back 1, lands on 6."],
                   say="“1 less than 7 is 6, so Jaber's number is 7.”", tools=[NL(6, 1), TFK(7)]),
              dict(concrete=["Put 8 cubes (carrots) on the table.", "Take 1 away: 7. Take 1 more away: 6.", "Count what is left: 6."],
                   visual=["Ring 8 on a number line.", "Draw 1 jump back: 7. Draw 1 more jump back: 6.", "2 jumps back in all: 8 − 2 = 6."],
                   say="“Eat 1, then 1 more: that is 2 fewer. 6 are left.”", tools=[NL(8, -2), CT(8)])],
    "exit": [dict(concrete=["Use 5 counters.", "Do each fact: put on for +, take off for −.", "2 + 1 = 3, 4 − 2 = 2, 3 − 3 = 0, 3 + 2 = 5."],
                  visual=["Draw a number line 0 to 5.", "Jump for each fact. Write where you land."], say="“Look at the sign. 3 − 3: take all away, 0 are left.”",
                  tools=[{"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}, TFK(3)]),
             _jump(9, -2, "Joud has 9 cubes; Bilal has 2 fewer")],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count counters on a ten frame.", steps=["Count the top row: 5.", "Count on the bottom row: 6, 7, 8, 9.", "Write 9."],
        point="A full row is 5, so we count on from 5. 1 box is empty: 9 is 1 less than 10.", ell="Frame: “There are 9 counters.”",
        tier2="Real counters on a ten frame; touch each once.", watch="Writing 10. Response: “Is every box full?”", tools=[TFK(9)],
        support=dict(concrete=["Put 9 counters on a ten frame.", "Count 5 on top, then on: 6, 7, 8, 9."], visual=["Draw the frame. Cross each dot as you count.", "1 box is empty: 9."],
                     say="“5 and 4 more is 9.”", tools=[TFK(9)])),
    _gd(intro="In this box we count forwards from 37.", steps=["Read 37, 38, 39.", "Say the next number: 40.", "Write 40."],
        point="After 39 comes 40: 9 ones and 1 more make a new ten.", ell="Frame: “After 39 comes 40.”", tier2="Point along a hundred square row.",
        watch="Writing 310 or 30. Response: “Say it: thirty-nine, forty.”", tools=[{"k": "numbertrack", "from": 37, "to": 40, "hide": [40]}],
        support=dict(concrete=["Show 3 ten rods and 9 cubes: 39.", "Add 1 cube: 10 cubes make 1 more ten.", "Now 4 tens: 40."],
                     visual=["Point to 37, 38, 39 on a hundred square.", "Go to the next row: 40."], say="“39, 40. 10 ones make a ten.”",
                     tools=[{"k": "hundred", "window": [31, 50], "shade": [37, 38, 39]}, {"k": "bundles", "tens": 3, "ones": 9}])),
    _gd(intro="In this box we find the biggest number.", steps=["Read 6, 9, 3.", "Which comes last when we count?", "Circle 9."],
        point="The biggest number comes last when we count: 9 is after 6 and 3.", ell="Frame: “9 is the biggest.”", tier2="Build 3 cube towers.",
        watch="Circling 6 (the first number). Response: “Which tower is tallest?”", tools=[{"k": "numbertrack", "from": 0, "to": 10}],
        support=dict(concrete=["Build towers of 6, 9 and 3 cubes.", "Stand them side by side.", "The tallest tower is 9."],
                     visual=["Draw a track 0 to 10.", "Ring 3, 6 and 9. 9 is farthest along."], say="“9 comes last when we count. 9 is the biggest.”",
                     tools=[{"k": "numbertrack", "from": 0, "to": 10}, {"k": "compare", "a": 6, "b": 9}])),
    _gd(intro="In this box we find the missing part.", steps=["The whole is 6.", "One part is 4.", "Count on from 4 to 6: 2.", "Write 2."],
        point="The 2 parts make the whole: 4 and 2 make 6.", ell="Frame: “4 and ___ make 6.”", tier2="6 cubes: move 4 away, count the rest.",
        watch="Writing 10 (adds 6 and 4). Response: “The parts are smaller than the whole.”", tools=[{"k": "partwhole", "whole": 6, "parts": [4, "?"]}],
        support=dict(concrete=["Make a tower of 6 cubes.", "Break off 4.", "Count the other part: 2."], visual=["Draw 6 dots.", "Ring 4 dots.", "Count the dots not ringed: 2."],
                     say="“The whole is 6. 4 is one part. 2 is the other part.”", tools=[{"k": "partwhole", "whole": 6, "parts": [4, "?"]}, TFK(6)])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "numbertrack", "from": 37, "to": 40, "hide": [40]}, {"k": "numberline", "from": 37, "to": 40, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}]}, {"k": "numcards", "from": 37, "to": 40, "hide": [40]}],
        [{"k": "cube", "towers": [6, 9, 3]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6, 9, 3]}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "partwhole", "whole": 6, "parts": [4, "?"]}, {"k": "partmat", "whole": 6, "parts": [4, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 6}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}, {"k": "cube", "towers": [6, 7]}],
        [{"k": "numbertrack", "from": 8, "to": 5, "hide": [5]}, {"k": "numberline", "from": 5, "to": 8, "labels": "all", "marks": [{"at": 5, "show": "?", "answer": 5}]}, {"k": "cube", "towers": [5, 6, 7, 8]}],
        [{"k": "counters", "n": 8, "rows": 5}, {"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 8}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 4, "count2": 1}, {"k": "storymat", "scene": "plate", "item": "apple", "start": 4, "change": 1, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [4, 1], "answer": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4], "jumps": [[4, 5, ""], [5, 6, ""]]}, {"k": "tenframe", "count": 4, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [4, 2], "answer": 6}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6], "jumps": [[6, 5, ""], [5, 4, ""]]}, {"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [7], "jumps": [[7, 6, ""], [6, 5, ""]]}, {"k": "tenframe", "count": 7}, {"k": "storymat", "scene": "plate", "item": "sweet", "start": 7, "change": 2, "action": "leave"}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9], "jumps": [[9, 8, ""]]}, {"k": "tenframe", "count": 6, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [6, 2], "answer": 8}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5], "jumps": [[5, 4, ""], [4, 3, ""]]}, {"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [3], "jumps": [[3, 4, ""]]}, {"k": "tenframe", "count": 3, "count2": 1}, {"k": "partwhole", "whole": "?", "parts": [3, 1], "answer": 4}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [7], "jumps": [[7, 6, ""]]}, {"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}],
        [{"k": "tenframe", "count": 5, "count2": 2}, {"k": "storymat", "scene": "plate", "item": "apple", "start": 5, "change": 2, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [5, 2], "answer": 7}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8], "jumps": [[8, 7, ""], [7, 6, ""]]}, {"k": "tenframe", "count": 8}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 8}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [2], "jumps": [[2, 3, ""], [3, 4, ""]]}, {"k": "tenframe", "count": 2, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [2, 2], "answer": 4}],
        [{"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6], "jumps": [[6, 7, ""]]}, {"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8], "jumps": [[8, 7, ""], [7, 6, ""]]}, {"k": "tenframe", "count": 8}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 8, "change": 1, "action": "leave"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9], "jumps": [[9, 8, ""], [8, 7, ""]]}, {"k": "tenframe", "count": 9}, {"k": "storymat", "scene": "plate", "item": "sweet", "start": 9, "change": 2, "action": "leave"}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 1, "layout": "line"}),
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "hundred", "window": [31, 50], "shade": [37, 38, 39]}),
        ({"k": "cube", "towers": [9, 3]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 3}),
        ({"k": "cube", "n": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 4, "to": 8, "marker": 6}),
        ({"k": "numbertrack", "from": 8, "to": 5, "hide": [5]}, {"k": "numbertrack", "from": 6, "to": 8}),
        ({"k": "matchline", "a": 5, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "dotcards", "n": 2, "layout": "line"}),
    ],
    "ido": [
        ({"k": "cube", "n": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4], "jumps": [[4, 5, ""]]}),
        ({"k": "tenframe", "count": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4], "jumps": [[4, 5, ""], [5, 6, ""]]}),
        ({"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6], "jumps": [[6, 5, ""], [5, 4, ""]]}),
    ],
    "wedo": [
        ({"k": "cube", "n": 7}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [7], "jumps": [[7, 6, ""], [6, 5, ""]]}),
        ({"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9], "jumps": [[9, 8, ""]]}),
        ({"k": "tenframe", "count": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5], "jumps": [[5, 4, ""], [4, 3, ""]]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 3}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [3], "jumps": [[3, 4, ""]]}),
        ({"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [7], "jumps": [[7, 6, ""]]}),
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5], "jumps": [[5, 6, ""], [6, 7, ""]]}),
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8], "jumps": [[8, 7, ""], [7, 6, ""]]}),
        ({"k": "tenframe", "count": 2}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [2], "jumps": [[2, 3, ""], [3, 4, ""]]}),
        ({"k": "countmat", "n": 5, "kind": "counter", "layout": "scatter"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}),
        ({"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6], "jumps": [[6, 7, ""]]}),
        ({"k": "cube", "n": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8], "jumps": [[8, 7, ""], [7, 6, ""]]}),
    ],
    "exit": [
        ({"k": "countmat", "n": 5, "kind": "counter", "layout": "scatter"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all"}),
        ({"k": "cube", "n": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9], "jumps": [[9, 8, ""], [8, 7, ""]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[39, 40, 41], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'numbertrack', 'from': 37, 'to': 40, 'hide': [40]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9, 3], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'cube', 'towers': [6, 9, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, '?']}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 8, 'to': 5, 'hide': [5]}),
        dict(mode='point', prompt='Point to the row with fewer.', at='bottom', correct_when='Points to the bottom row (3)', tool={'k': 'counters', 'n': 8, 'rows': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 4 + 1 = 5. Khadija has 5 apples.', tool={'k': 'tenframe', 'count': 4, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 4 + 2 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [4], 'jumps': [[4, 5, ''], [5, 6, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 6 − 2 = 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6], 'jumps': [[6, 5, ''], [5, 4, '']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 7 − 2 = 5. Mo has 5 candies.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [7], 'jumps': [[7, 6, ''], [6, 5, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 9 − 1 = 8 and 6 + 2 = 8. Both land on 8.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9], 'jumps': [[9, 8, '']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 5 − 2 = 3. Khadija counted the 5.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [5], 'jumps': [[5, 4, ''], [4, 3, '']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 3 + 1 = 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [3], 'jumps': [[3, 4, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 7 − 1 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [7], 'jumps': [[7, 6, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 5 + 2 = 7. Joud has 7 apples.', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 8 − 2 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8], 'jumps': [[8, 7, ''], [7, 6, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 2 + 2 = 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [2], 'jumps': [[2, 3, ''], [3, 4, '']]}),
        dict(mode='say', prompt='Say the answer.', frame='1 + 2 = 3 · 5 − 1 = 4 · 0 + 2 = 2 · 3 − 2 = ___', correct_when='Says it (or points while the adult says it): 1 + 2 = 3 · 5 − 1 = 4 · 0 + 2 = 2 · 3 − 2 = 1', tool={'k': 'numberline', 'from': 0, 'to': 5, 'step': 1, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 7 − 1 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '']]}),
        dict(mode='say', prompt='Tell me what you see.', frame='8 − 1 = 7 · 7 − 1 = ___.', correct_when='Says it (or points while the adult says it): 8 − 1 = 7 · 7 − 1 = 6. Nasser has 6 carrots left.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8], 'jumps': [[8, 7, ''], [7, 6, '']]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the answer.', frame='2 + 1 = 3 · 4 − 2 = 2 · 3 − 3 = 0 · 3 + 2 = ___', correct_when='Says it (or points while the adult says it): 2 + 1 = 3 · 4 − 2 = 2 · 3 − 3 = 0 · 3 + 2 = 5', tool={'k': 'numberline', 'from': 0, 'to': 5, 'step': 1, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 9 − 2 = 7. Bilal has 7 candies.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9], 'jumps': [[9, 8, ''], [8, 7, '']]}),
    ],
})

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][0] = dict(wide=True, prompt="Write the answer.", work='<p class="frame">2 + 1 = <span class="box"></span></p><p class="frame">4 − 2 = <span class="box"></span></p><p class="frame">3 − 1 = <span class="box"></span></p><p class="frame">3 + 2 = <span class="box"></span></p>',
                    a="2 + 1 = 3 · 4 − 2 = 2 · 3 − 1 = 2 · 3 + 2 = 5", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 5, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}]"></div><h4>Introduce</h4><p>In this problem we write quick facts with no pictures.</p><h4>Teaching point</h4><p>Fluency within 5 (the assessment format).</p><h4>How to do it</h4><ol><li>Look at the sign.</li><li>Jump forward for +, back for −.</li><li>Write each answer.</li></ol><h4>ELL access</h4><p>Read the facts aloud once.</p><h4>Tier 2-3 access</h4><p>Read aloud; no other help.</p><h4>Watch for</h4><p>Adding for − facts. Note it; do not correct during the exit ticket.</p><h4>This shows</h4><p>3, 2, 2, 5. 3 − 1 = 2: jump back 1 from 3.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 5, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}, {&quot;k&quot;: &quot;tenframe&quot;, &quot;count&quot;: 3}]"></div><h5>Concrete (hands-on)</h5><ol><li>Use 5 counters.</li><li>Do each fact: put on for +, take off for −.</li><li>2 + 1 = 3, 4 − 2 = 2, 3 − 3 = 0, 3 + 2 = 5.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;countmat&quot;, &quot;n&quot;: 5, &quot;kind&quot;: &quot;counter&quot;, &quot;layout&quot;: &quot;scatter&quot;}]"></div><h5>Visual</h5><ol><li>Draw a number line 0 to 5.</li><li>Jump for each fact. Write where you land.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 5, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}]"></div><h5>Teacher words</h5><p>“Look at the sign. 3 − 1: jump back 1 from 3. We land on 2.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 5, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}, {&quot;k&quot;: &quot;numbertrack&quot;, &quot;from&quot;: 0, &quot;to&quot;: 5}, {&quot;k&quot;: &quot;tenframe&quot;, &quot;count&quot;: 5}]"></div><div class="gnopencil" data-np="{&quot;mode&quot;: &quot;say&quot;, &quot;prompt&quot;: &quot;Say the answer.&quot;, &quot;frame&quot;: &quot;2 + 1 = 3 \\u00b7 4 \\u2212 2 = 2 \\u00b7 3 \\u2212 1 = 2 \\u00b7 3 + 2 = ___&quot;, &quot;correct_when&quot;: &quot;Says it (or points while the adult says it): 2 + 1 = 3 \\u00b7 4 \\u2212 2 = 2 \\u00b7 3 \\u2212 1 = 2 \\u00b7 3 + 2 = 5&quot;, &quot;tool&quot;: {&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 5, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}, &quot;key&quot;: &quot;exit-0&quot;}"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("3 − 3 = 0", "3 − 1 = 2")
