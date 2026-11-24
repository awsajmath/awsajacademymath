"""Kindergarten · Add or subtract 1 or 2.
Sources: WRM Year 1 Autumn Block 2 Step 17 teaching slides, worksheet, TA pre-teach and TA worksheet, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are our own: story bands (more / fewer),
big 0 to 10 number lines with the start circled and jumps of 1 drawn forward (add) or back (subtract).
CCSS test format added (Tim, 24 Nov, OA test Q7): a horizontal within-5 fluency set with no pictures (You Do + Exit).
Year build yb29."""
import svg
from lessons import _gd
from defs._k_w09 import trk
from defs._yb01 import w4, wcount, wtrack, take_row, two_rows, vis, big, fr, frs, choices, TF, MINUS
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
    dict(q=f'Cross out 2. How many are left?{vis(take_row(7, 2, s=44, gap=10, per=4))}{big("{B}")}', a="5", slide="7 counters. 2 are crossed out. How many are left?",
         strand="Subtract", when="last week"),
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
    warm_domains=["Counting", "Count to 50", "Subtract", "Number bonds"],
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
        dict(prompt="Mo has 4 apples. Kim has 1 more than Mo. Find how many Kim has.",
             svg=labels_only(who_has([("Mo", many("apple", 4)), ("Kim", "?")], lw=80)), work=add(4, 1), a="4 + 1 = 5. Kim has 5 apples.",
             notes="SAY: “1 more means add 1.” Draw Mo's 4 apples again for Kim, then 1 more. Count: 5. Write 4 + 1 = 5."),
        dict(prompt="Use the number line. Complete the addition.", svg=nlj(4, 2, rings=(4,), write=False), work=add(4, 2), a="4 + 2 = 6",
             notes="Circle 4. Jump forward 1: 5. Jump forward 1 more: 6. “Do not count 4. Jump, then say the number.” 4 + 2 = 6."),
        dict(prompt="Use the number line. Complete the subtraction.", svg=nlj(6, -2, rings=(6,)), work=sub(6, 2), a=f"6 {M} 2 = 4",
             notes="Circle 6. Jump back 1: 5. Jump back 1 more: 4. “Subtract means jump back.” 6 − 2 = 4."),
    ],
    wedo=[
        dict(prompt="Ron has 6 sweets. Mo has 2 fewer than Ron. Find how many Mo has.",
             svg=labels_only(who_has([("Ron", many("sweet", 6)), ("Mo", "?")], lw=80, per=3)), work=sub(6, 2), a=f"6 {M} 2 = 4. Mo has 4 sweets.",
             notes="ASK: “Fewer: does Mo have more or less? So add or subtract?” Partners jump back 2 from 6 on a number line: 4."),
        dict(prompt="Complete both. What do you notice?", svg=svg.stack(nlj(9, -1, rings=(9,), write=False), nlj(6, 2, rings=(6,), write=False), gap=14),
             work=sub(9, 1) + add(6, 2), a=f"9 {M} 1 = 8 and 6 + 2 = 8. Both land on 8.",
             notes="ASK: “Where does each one land?” Both on 8. “Different jumps, same number.” Point: one jumps back, one jumps forward."),
        dict(prompt="Kim says 5 − 2 = 4. True or false?", svg=nlj(rings=(5,)), work=TF + sub(5, 2), a=f"False. 5 {M} 2 = 3. Kim counted the 5.",
             notes="Kim said “5, 4” and counted the start. Jump first: 1 jump to 4, 2 jumps to 3. 5 − 2 = 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the number line. Complete the addition.", svg=nlj(3, 1, rings=(3,), write=False), work=add(3, 1), a="3 + 1 = 4"),
        dict(stars=1, prompt="Use the number line. Complete the subtraction.", svg=nlj(7, -1, rings=(7,)), work=sub(7, 1), a=f"7 {M} 1 = 6"),
        dict(stars=1, prompt="Sam has 5 apples. Jo has 2 more. Find how many Jo has.", svg=labels_only(who_has([("Sam", many("apple", 5)), ("Jo", "?")], lw=80, per=3)),
             work=add(5, 2), a="5 + 2 = 7. Jo has 7 apples."),
        dict(stars=2, prompt="Circle 8. Draw 2 jumps back.", svg=nlj(), work=sub(8, 2), a=f"8 {M} 2 = 6"),
        dict(stars=2, prompt="Circle 5. Draw 2 jumps forward.", svg=nlj(), work=add(5, 2), a="5 + 2 = 7"),
        dict(stars=2, prompt="Write the answer.", work=add(4, 1) + sub(5, 1) + add(2, 2) + sub(3, 2), a=f"4 + 1 = 5 · 2 + 2 = 4 · 5 {M} 1 = 4 · 3 {M} 2 = 1"),
        dict(stars=3, prompt="Tiny: “1 less than my number is 6.” Find Tiny's number.", svg=nlj(rings=(6,)), work=sub("{B}", 1, 6), a=f"7. 7 {M} 1 = 6"),
        dict(stars=3, multistep=True, prompt="Ned has 8 carrots. Ned eats 1. Then Ned eats 1 more. Find how many are left.",
             svg=nlj(rings=(8,)), work=sub(8, 1) + sub("{B}", 1), a=f"8 {M} 1 = 7 · 7 {M} 1 = 6. Ned has 6 carrots left."),
    ],
    exit=[
        dict(wide=True, prompt="Write the answer.", work=add(4, 1) + sub(5, 2) + sub(3, 3) + add(3, 2),
             a=f"4 + 1 = 5 · 5 {M} 2 = 3 · 3 {M} 3 = 0 · 3 + 2 = 5"),
        dict(wide=True, prompt="Jo has 5 sweets. Ben has 2 fewer than Jo. Find how many Ben has.", svg=nlj(rings=(5,)), work=sub(5, 2),
             a=f"5 {M} 2 = 3. Ben has 3 sweets."),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), count to 50 (last term), take away (last week), number bonds (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 more than 6 is 7.</li><li>Count backwards: 8, 7, 6, 5.</li><li>Fewer means less: the row of 3 has fewer.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 more and 1 less are not secure, stay here. Run the TA pre-teach: build a number on a ten frame, take 1 away, say “1 less than ___ is ___.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = add: jump forward</li><li><b>fewer / less</b> = subtract: jump back</li><li><b>number line</b> = numbers in order on a line</li></ul>
<h4>Teacher words</h4><ul><li>“Is it more or fewer? So do we add or subtract?”</li><li>“Start at ___. Jump forward or back?”</li><li>“Jump, then say the number you land on.”</li></ul>
<h4>Routine</h4><p>Read the word, choose add or subtract, circle the start, jump, say the stem, write the sentence.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Story: 1 more apple. More means add.</li><li>Number line: circle 4, jump forward 2, land on 6.</li><li>Number line: circle 6, jump back 2, land on 4.</li><li>Say the stem, then write the number sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start (5 − 2 = 4):</b> “Do not say 5. Jump, then say 4, jump, then say 3.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “more” or “fewer”. Partner B says “add” or “subtract” and jumps. Swap.</p>
<h4>Watch for</h4><ul><li><b>Adds for “fewer”:</b> “Fewer: is the answer bigger or smaller?”</li><li><b>Counts the start (Kim):</b> “Jump first, then say the number.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a number line and a ten frame on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: more is add and jump forward; fewer is subtract and jump back. Leave the ★★★ problems until the jumps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 + 1 = 5, 5 − 2 = 3, 3 − 3 = 0, 3 + 2 = 5: quick facts with no pictures (the test format).</li><li>Ben has 2 fewer than 5: 5 − 2 = 3. Shows: fewer means subtract.</li></ul>
<h4>Show call</h4><p>Show a 0 to 10 line. “Prove 8 − 1 lands on the same number as 5 + 2.” Both land on 7.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“2 more than ___ is ___.” “2 fewer than ___ is ___.” “I start on ___. I jump ___. I land on ___.”</p><h4>Support</h4><p>A floor number line, a number track, a ten frame and counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ are left.”",
    tier2="Touch each counter once; count forwards on a hundred square from 37; cover the crossed-out counters; use 6 cubes for the part-whole model.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 1 more than 6.", tools=[TFK(6)], steps=["Show 6 on a ten frame.", "Add 1 more.", "Count: 7."],
        point="1 more is the next number when we count.", say="“What comes after 6?”", ell="Frame: “1 more than 6 is ___.”",
        tier2="6 counters on a ten frame; add 1 and count.", watch="Circling 5 (1 less). Response: “More: do we get bigger or smaller?”"),
    _gd(intro="In this problem we count backwards.", tools=[{"k": "numbertrack", "from": 1, "to": 10}], steps=["Say 8, 7, 6.", "What comes next going back?", "Write 5."],
        point="Counting back is going down 1 each time.", say="“8, 7, 6, ... what comes next?”", ell="Choral count back from 10, then point and say.",
        tier2="Point along a number track as you count back.", watch="Writing 7 or 9. Response: “Going back, the numbers get smaller.”"),
    _gd(intro="In this problem we find the row with fewer.", tools=[CT(8)], steps=["Look at both rows.", "Match the counters 1 to 1.", "Circle the row with fewer."],
        point="Fewer means less: not as many.", say="“Which row has fewer?”", ell="Teach “fewer” with 2 hands: one big pile, one small pile.",
        tier2="Line up real counters in 2 rows and match them.", watch="Circling the longer row. Response: “Fewer is the smaller amount.”",
        stuck="Gate: if 1 more / 1 less is not secure, run the TA pre-teach (ten frame, take 1 away) first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: more, fewer, number line.",
                       point="Add 1 or 2: jump forward. Subtract 1 or 2: jump back. Each jump is 1, so 2 jumps is 2 more or 2 fewer.",
                       ell="Pre-teach 3 words: more, fewer, number line. Gesture: hand moves right for “more”, left for “fewer”.",
                       student="“2 more than ___ is ___.” “2 fewer than ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: students walk on a floor number line, 1 step for each jump, then say where they land.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem Kim has 1 more apple than Mo.", tools=[TFK(4), NL(4, 1)],
        steps=["Count Mo's apples: 4.", "1 more means add 1.", "4 and 1 more is 5.", "Write 4 + 1 = 5."],
        point="1 more means add 1: Kim has the same as Mo and 1 extra, so the number goes up by 1.", say="“More means add.”",
        student="“1 more than 4 is 5.”", ell="Point to Mo, then Kim. Frame: “Kim has ___ apples.”",
        tier2="Build Mo's 4 with counters, add 1 for Kim, count all.", watch="Writing 3 (1 less). Response: “More: does Kim have more or less?”"),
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
    _gd(intro="In this problem Mo has 2 fewer sweets than Ron.", tools=[NL(6, -2), CT(6)],
        steps=["Ron has 6.", "Fewer means subtract.", "Jump back 2: 4.", f"Write 6 {M} 2 = 4."],
        point="Fewer means subtract: Mo has 2 less than Ron, so the number goes down.", say="“More or fewer? So add or subtract?”",
        ell="Frame: “Mo has ___ sweets.”", tier2="6 counters; take 2 away.", watch="Writing 8. Response: “Fewer: is it bigger or smaller?”"),
    _gd(intro="In this problem 2 different jumps land on the same number.", tools=[NL(9, -1), NL(6, 2)],
        steps=["9, jump back 1: 8.", "6, jump forward 2: 8.", "Both land on 8."],
        point="Different starts and jumps can land on the same number: 9 − 1 and 6 + 2 both make 8.", say="“Where does each one land?”",
        student="“They both land on 8, but the jumps are different.”", ell="Frame: “They both land on ___.”",
        tier2="Two floor number lines: 2 students jump at the same time.", watch="Writing 10 for 9 − 1. Response: “Subtract: jump back.”"),
    _gd(intro="In this problem we check Kim. Kim says 5 − 2 = 4.", tools=[NL(5, -2)],
        steps=["Circle 5.", "Jump back 2: 4, 3.", "Land on 3: Kim is wrong.", "Circle False."],
        point="The start is not a jump: Kim said “5, 4”, so Kim counted the start.", say="“Jump first, then say the number.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Count the jumps on fingers: 1, 2.",
        watch="Agreeing with Kim. Response: “How many jumps did Kim make? Count the arcs.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 1.", tools=[NL(3, 1)], steps=["1. Circle 3.", "2. Jump forward 1.", "3. Land on 4. Write 4."],
        point="1 more is 1 jump forward.", tell="“Jump, then say the number.”", ell="Frame: “1 more than 3 is ___.”",
        tier2="Finger on 3, 1 jump.", watch="Writing 3. Response: “3 is the start. Where do you land?”"),
    _gd(intro="In this problem we subtract 1.", tools=[NL(7, -1)], steps=["1. Circle 7.", "2. Jump back 1.", "3. Land on 6. Write 6."],
        point="1 fewer is 1 jump back.", tell="“Subtract: jump back.”", ell="Frame: “1 fewer than 7 is ___.”",
        tier2="Finger on 7, 1 jump back.", watch="Writing 8. Response: “Back means smaller.”"),
    _gd(intro="In this problem Jo has 2 more apples than Sam.", tools=[TFK(5), NL(5, 2)], steps=["1. Count Sam's apples: 5.", "2. More means add 2.", "3. 5, then 6, 7. Write 7."],
        point="2 more means add 2: Jo has Sam's 5 and 2 extra.", tell="“More means add.”", ell="Frame: “Jo has ___ apples.”",
        tier2="5 counters, add 2, count all.", watch="Writing 3. Response: “More: bigger or smaller?”"),
    _gd(intro="In this problem we draw 2 jumps back from 8.", tools=[NL(8, -2)], steps=["1. Circle 8.", "2. Draw 1 jump to 7, 1 jump to 6.", "3. Write 6."],
        point="★★ Draw the jumps yourself: each arc is 1.", tell="“Start each jump on a number. End on the next number.”", ell="Frame: “I land on ___.”",
        tier2="Use the number line tool first, then draw.", watch="Drawing jumps forward. Response: “Subtract: which way?”"),
    _gd(intro="In this problem we draw 2 jumps forward from 5.", tools=[NL(5, 2)], steps=["1. Circle 5.", "2. Draw 1 jump to 6, 1 jump to 7.", "3. Write 7."],
        point="★★ 2 jumps forward is add 2.", tell="“Count the arcs: 1, 2.”", ell="Frame: “2 more than 5 is ___.”",
        tier2="Walk it on a floor number line.", watch="Landing on 6 (1 jump). Response: “Count your jumps.”"),
    _gd(intro="In this problem we write quick facts. There are no pictures.", tools=[NL(), TFK(5)],
        steps=["1. Read the first number.", "2. + means jump forward. − means jump back.", "3. Jump in your head (or on fingers).", "4. Write the answer."],
        point="★★ Quick facts within 5, written across: the jumps are the same idea without the picture.", tell="“Look at the sign first: + or −.”",
        ell="Read each fact aloud: “4 plus 1 is ___.”", tier2="Give a 0 to 5 number track to point on.",
        watch=f"Adding for 5 {M} 1. Response: “Look at the sign. − means jump back.”", reveals="Fluency within 5 (CCSS test format)."),
    _gd(intro="In this problem we find Tiny's number.", tools=[NL(6, 1)], steps=["1. 1 less than Tiny's number is 6.", "2. So Tiny's number is 1 more than 6.", "3. Jump forward 1: 7."],
        point="★★★ Work backwards: 1 less got to 6, so the start is 1 more than 6.", tell="“Check: 7 − 1 = 6?”", ell="Frame: “Tiny's number is ___.”",
        tier2="Try numbers: start on 7, jump back 1. Do you land on 6?", watch="Writing 5. Response: “Check it: 5 − 1 is 4, not 6.”",
        reveals="Reasons backwards. Skip if overloaded."),
    _gd(intro="In this problem Ned eats 1 carrot, then 1 more.", tools=[NL(8, -2), CT(8)], steps=["1. Ned has 8.", f"2. Eats 1: 8 {M} 1 = 7.", f"3. Eats 1 more: 7 {M} 1 = 6.", "4. 6 are left."],
        point="★★★ Two steps: take away 1, then 1 again. That is the same as 2 fewer: 8 − 2 = 6.", tell="“Use your first answer to start step 2.”",
        ell="Act it out with 8 carrots or counters. Frame: “Ned has ___ left.”", tier2="8 counters: remove 1, then 1 more.",
        watch="Starting step 2 at 8 again. Response: “How many after the first carrot? Start there.”", reveals="Two-step take away. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write quick facts with no pictures.", tools=[NL()], steps=["Look at the sign.", "Jump forward for +, back for −.", "Write each answer."],
        point="Fluency within 5 (the test format).", reveals=f"5, 3, 0, 5. 3 {M} 3 = 0: take all away, none left.", ell="Read the facts aloud once.",
        tier2="Read aloud; no other help.", watch="Adding for − facts. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem Ben has 2 fewer sweets than Jo.", tools=[NL(5, -2)], steps=["Fewer means subtract.", "Circle 5. Jump back 2.", "Write 3."],
        point="Fewer means subtract.", reveals="3. Students who write 7 added for “fewer”.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Writing 4 (counted the start). Note it for tomorrow."),
]): p["guide"] = g
