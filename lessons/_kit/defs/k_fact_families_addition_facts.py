"""Kindergarten · Fact families - addition facts.
Sources: WRM Y1 Autumn Block 2 Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two-color ten frames, part-whole models,
bar models and digit cards, big and uncluttered for SPED/ELL Kindergarten students. Addition facts only."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import rect_big, triangle_big
from defs._k_w11 import crow, pwc, pw, bar, cards, tf2, add_sent, whole_sent, fam4, TF
from defs._kcap import pair


def tf(a, b, cell=56):
    return tf2(a, b, cell=cell, write=True)


L = dict(
    id="K_Fact_families_addition_facts", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "cube", "dots"],
    grade="Kindergarten",
    title="Fact families - addition facts",
    ican="I can write 4 addition facts for 2 parts and a whole.",
    ccss="K.OA.A.1, K.OA.A.3, 1.OA.B.3",
    wrm="WRM Year 1 · Autumn Block 2 · Step 4",
    warm_domains=["Order", "Words", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">3, 4, 5, {SBOX}</p>', a="6", slide="3, 4, 5, ___"),
             high=dict(q=f'Fill the gap.<p class="big">6, {SBOX}, 8, 9</p>', a="7", slide="6, ___, 8, 9")),
        dict(low=dict(q=f'Circle the number <b>nine</b>.{choices([6, 9, 2])}', a="9", slide="Which number is nine: 6, 9 or 2?"),
             high=dict(q=f'Circle the number <b>fourteen</b>.{choices([40, 14, 4])}', a="14", slide="Which number is fourteen: 40, 14 or 4?")),
        dict(low=dict(q=f'Circle the <b>small</b> triangle.<div class="vis">{wshapes("tri", "square", "tri_s")}</div>', a="the small triangle (3rd shape)", slide="Circle the small triangle."),
             high=dict(q=f'Circle the shape that is <b>not</b> a triangle.<div class="vis">{wshapes("tri", "square", "tri_down")}</div>', a="the square (2nd shape)", slide="Circle the shape that is not a triangle.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> tower.<div class="vis">{wtowers(2, 4)}</div>', a="the 1st tower", slide="Circle the shorter tower."),
             high=dict(q=f'Circle the <b>shortest</b> tower.<div class="vis">{wtowers(5, 3, 4)}</div>', a="the 2nd tower", slide="Circle the shortest tower.")),
    ],
    prereq=[
        dict(q=f'Find the whole.<div class="vis">{svg.part_whole(None, [4, 2], r=24)}</div>', a="6", slide="The parts are 4 and 2. Find the whole."),
        dict(q=f'Complete.<div class="vis">{crow(3, 1, r=14, gap=34, split=True)}</div><p class="big">3 + 1 = {SBOX}</p>', a="4", slide="3 red and 1 yellow. 3 + 1 = ___"),
        dict(q=f'True or false?<p class="big">6 = 5 + 1</p><p class="choices"><span class="ch">True</span><span class="ch">False</span></p>', a="True", slide="6 = 5 + 1. True or false?"),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("fact family", "all the facts with the same parts and whole")],
        svg=svg.side_by_side(pw(8, [5, 3], r=56, fs=44), tf2(5, 3, cell=64), gap=50),
        rule="Swap the parts. The whole stays the same.",
        stem="___ plus ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="4 + 1 = 5. Swap the parts. Complete.", svg=tf(4, 1),
             work=f'<p class="frame">1 + 4 = {BOX}</p>', a="1 + 4 = 5",
             notes="TELL the story: 'First there were 4 children on the bus. Then 1 more got on. Now there are 5.' Point: 4 red, 1 yellow. Write 4 + 1 = 5. DO: Turn the frame: now count yellow first. SAY: 'Same parts. Same whole. Swapped.' Write 1 + 4 = 5."),
        dict(prompt="Put the whole first. Complete.", svg=pw(8, [5, 3]),
             work=f'<p class="frame">{BOX} = 5 + 3</p>', a="8 = 5 + 3 (then say 8 = 3 + 5)",
             notes="DO: Point to the parts 5 and 3, then the whole 8. SAY: 'The whole can go first. 8 is equal to 5 plus 3.' Write 8 = 5 + 3, then swap: 8 = 3 + 5. Then say all 4 facts: 5 + 3 = 8, 3 + 5 = 8, 8 = 5 + 3, 8 = 3 + 5. 'All the facts with the same parts and whole are a fact family.' Touch the model 4 times."),
    ],
    wedo=[
        dict(prompt="5 + 4 = 9. Swap the parts. Complete.", svg=pw(9, [5, 4]),
             work=f'<p class="frame">4 + 5 = {BOX}</p>', a="4 + 5 = 9",
             notes="ASK: 'Which are the parts? Which is the whole?' Partners say: '5 plus 4 is equal to 9. 4 plus 5 is equal to 9.' Like Tiny: 'You can just swap the numbers.' Only the parts swap."),
        dict(prompt="The whole is first. Complete.", svg=bar(10, 6, 4),
             work=f'<p class="frame">10 = 6 + {BOX}</p>', a="10 = 6 + 4 (then say 10 = 4 + 6)",
             notes="SAY: 'The bar model is like the part-whole model. The whole is on top. The parts are below.' Point to each. Write 10 = 6 + 4 and 10 = 4 + 6."),
        dict(wide=True, prompt="Tiny writes 4 = 9 + 5. Is Tiny right? Circle yes or no.", svg=pw(9, [5, 4]),
             work=yes_no(), a="No. 9 is the whole. 9 = 5 + 4 (or 9 = 4 + 5)",
             notes="ASK: 'Point to the whole. Can the whole move into a part?' No. 'Only the parts swap. 9 is the whole.' Write 9 = 5 + 4."),
        dict(prompt="Both parts are 5. Complete the facts.", svg=tf(5, 5),
             work=pair(f"5 + 5 = {BOX}", f"{BOX} = 5 + 5"), a="5 + 5 = 10 and 10 = 5 + 5. Only 2 facts",
             notes="ASK: 'If we swap 5 and 5, what happens?' It looks the same. SAY: 'Both parts are the same, so there are only 2 facts.' 5 + 5 = 10, 10 = 5 + 5."),
    ],
    youdo=[
        dict(stars=1, prompt="4 + 2 = 6. Swap the parts. Complete.", svg=pw(6, [4, 2]),
             work=f'<p class="frame">2 + 4 = {BOX}</p>', a="2 + 4 = 6"),
        dict(stars=1, prompt="The whole is first. Complete the facts.", svg=pw(9, [7, 2]),
             work=pair(f"9 = 7 + {BOX}", f"9 = 2 + {BOX}"), a="9 = 7 + 2 and 9 = 2 + 7"),
        dict(stars=2, prompt="Write 2 facts. The whole is last.", svg=bar(3, 2, 1, w=260),
             work=add_sent() + add_sent(), a="2 + 1 = 3 and 1 + 2 = 3"),
        dict(stars=2, prompt="Write 2 more facts. The whole is first.", svg=bar(3, 2, 1, w=260),
             work=whole_sent() + whole_sent(), a="3 = 2 + 1 and 3 = 1 + 2"),
        dict(stars=3, prompt="Use the cards. Write a fact. Put the whole first.", svg=cards(6, 9, 3),
             work=whole_sent(), a="9 = 6 + 3 (or 9 = 3 + 6)"),
    ],
    exit=[
        dict(wide=True, prompt="Parts 6 and 1. Whole 7. Put the whole first. Write 2 facts.",
             work=whole_sent() + whole_sent(), a="7 = 6 + 1 and 7 = 1 + 6"),
        dict(wide=True, prompt="The parts are 3 and 2. The whole is 5. Is 3 = 5 + 2 right? Circle yes or no.",
             work=yes_no(), a="No. 5 is the whole. 5 = 3 + 2"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 4 · Fact families - addition facts"
L["guide_url"] = "https://drive.google.com/file/d/1Wro5YsWOs8dI68IZVkhvXooES1s8eGuZ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>One part-whole picture makes a family of 4 addition facts, because the parts can swap: “___ plus ___ is equal to ___” and “___ is equal to ___ plus ___.”</p>
<div class="dnm"><b>Do not miss:</b> only the parts swap. The whole stays the whole (5 = 3 + 2, never 3 = 5 + 2). Doubles give only 2 facts.</div>
<h4>Key model</h4><p>Part-whole model and a two-color ten frame, then 4 sentences. Then the bar model and digit cards.</p>
<h4>Avoid</h4><p>Subtraction facts, the − sign and the word “times”. Addition only in this step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), compare groups (last term), compare numbers (last month), number line to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name the whole in a part-whole model.</li><li>Complete a number sentence for a picture (last lesson): 3 + 1 = 4.</li><li>Read = as “is equal to”: 6 = 5 + 1 is true.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot point to the parts and the whole, stop. Run the TA pre-teach (bus story 3 + 2 = 5 on a part-whole model) before fact families.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>fact family</b> = all the facts with the same parts and whole</li></ul>
<h4>Teacher words</h4><ul><li>“Which numbers are the parts? Which is the whole?”</li><li>“Can the parts change place? Can the whole change place? Why?”</li><li>“Swap the 2 parts. Is the whole still the same?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Tell the bus story: 4 + 1 = 5.</li><li>Swap the colors on the ten frame: 1 + 4 = 5.</li><li>Name the parts and whole on a part-whole model: 8 = 5 + 3 and 8 = 3 + 5.</li><li>Say all 4 facts from the one model (each problem writes 2 of them).</li><li>Say the rule: “You can just swap the parts.”</li></ol>
<h4>Watch for</h4><ul><li><b>Misses a fact:</b> touch the model 4 times: part + part, other part + part, whole = part + part, whole = other part + part.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the parts and the whole. Partner B says a fact. Swap until all 4 are said.</p>
<h4>Watch for</h4><ul><li><b>Moves the whole into a part (4 = 9 + 5):</b> “Only the parts swap. 9 is the whole.”</li><li><b>Writes 4 facts for 5 + 5:</b> “Both parts are 5. Swapping looks the same. Only 2.”</li></ul>
<h4>If stuck</h4><p>Use small parts first (1 + 2), build all 4 facts, then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the part-whole mat, ten frames and + / = cards on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: one part-whole model, 2 facts each way (the 2 ★★ problems make one family of 4). Leave the digit-card task and the ★★★ questions until the 4-fact family is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Parts 6 and 1, whole 7, whole first: 7 = 6 + 1, 7 = 1 + 6. Shows: puts the whole first and swaps the parts.</li><li>3 = 5 + 2: No, 5 is the whole: 5 = 3 + 2. Shows: keeps the whole as the whole.</li></ul>
<h4>Show call</h4><p>Show whole 7, parts 2 and 5: “Write the whole fact family. How do you know you have them all?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ plus ___ is equal to ___.” “___ is equal to ___ plus ___.” “The parts can swap. The whole stays the same.”</p><h4>Support</h4><p>Part-whole mat, two-color counters, ten frames, digit cards and + / = cards on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “There are more ___.”",
    tier2="Touch each counter once; match the 2 rows one to one; find both numbers on a number track; count in 10s along the line.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem the parts are 4 and 2. We find the whole.", steps=['Point to the parts: 4 and 2.', 'Count on from 4: 5, 6.', 'Write 6 in the whole.'], tools=[{"k": "partwhole", "whole": "?", "parts": [4, 2], "answer": 6}],
        point="The whole is all of it: the biggest number.", say="“Which are the parts? Which is the whole?”", tier2="Point to the top circle: the whole.",
        ell="Teach “whole” with a gesture: hands make a big circle. “Part”: one hand cupped. Frame: “The whole is ___.”", watch="Writing 4 or 2 in the whole. Response: “The whole is all of it. Put the parts together.”",
        stuck="Gate: if the parts and whole are not secure, run the TA pre-teach (bus story on a part-whole model)."),
    _gd(intro="In this problem we write a sentence for 3 red and 1 yellow.", steps=['Count the red: 3.', 'Count on the yellow: 4.', 'Write 4.'], tools=[{"k": "counters", "n": 4}, {"k": "tenframe", "count": 4}],
        point="Complete a number sentence from a picture.", say="“How many red? How many yellow? How many altogether?”", watch="Counting only one color. Response: “Count the red, then keep counting the yellow.”",
        ell="Point to red, then yellow, then sweep both: “altogether.” Frame: “3 plus 1 is equal to ___.”", tier2="Put a finger on each counter as you count; give real counters to copy the row."),
    _gd(intro="In this problem we read 6 = 5 + 1. Is it true?", steps=['Read it: “6 is equal to 5 plus 1.”', '5 and 1 make 6.', 'Circle True.'], tools=[{"k": "partwhole", "whole": 6, "parts": [5, 1]}, {"k": "counters", "n": 6}],
        point="= means is equal to; the whole can go first.", say="“Read it: 6 is equal to 5 plus 1.”", watch="Saying false because the answer is not at the end. Response: “Read it: is equal to. Count 5 and 1.”",
        ell="Point to = and say “is equal to”, a flat hand like a balance. Students read the sentence chorally.", tier2="Build 6 cubes and 5 + 1 cubes side by side: are they the same?"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: part, whole, fact family.",
        point="One part-whole model makes 4 facts: the parts swap, the whole stays.",
                       ell="Pre-teach 3 words only: part, whole, fact family. Say it, students repeat, point to the model.",
                       student="“___ plus ___ is equal to ___.” “___ is equal to ___ plus ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: double-sided counters on a part-whole mat. Move the 2 colors to show a + b, then b + a, before writing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem 4 + 1 = 5. We swap the parts: 1 + 4. The story: 4 on the bus, 1 more gets on.", steps=['Count the red: 4. Count the yellow: 1. Say 4 + 1 = 5.', 'Swap the parts: count the yellow first.', 'Write 5 in 1 + 4 = ___.', 'Say: “Same parts. Same whole.”'], tools=[{"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}],
        point="Swap the parts: the whole stays the same, because the same counters are still there.", say="“First 4. Then 1 more. Now 5. Same parts, same whole, swapped.”", ell="Act out the bus with 5 students. Teach “swap”: cross your arms to change hands.", student="“4 plus 1 is equal to 5. 1 plus 4 is equal to 5.”",
        tier2="Students copy 4 red and 1 yellow counter on their own ten frame, then count yellow first.", watch="Thinking the whole changes when the parts swap. Response: “Count them. Still 5.”"),
    _gd(intro="In this problem we put the whole first: 8 = 5 + 3. Then we say all 4 facts.", steps=['Point to the parts: 5 and 3. Point to the whole: 8.', 'Write 8 in ___ = 5 + 3.', 'Swap the parts and say: 8 = 3 + 5.', 'Say all 4 facts: 5 + 3 = 8, 3 + 5 = 8, 8 = 5 + 3, 8 = 3 + 5.'], tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}, {"k": "counters", "n": 8}],
        point="The whole can go first. One part-whole model gives 4 facts: a fact family.", say="“Which numbers are the parts? Which is the whole?”", watch="Reading 8 = 5 + 3 as wrong. Response: “Same numbers. The whole can go first. Read it: 8 is equal to 5 plus 3.”",
        student="“8 is equal to 5 plus 3.”", ell="Teach “fact family”: 4 facts that belong together, like a family. Hold up 4 fingers.",
        tier2="Touch the model for each fact: whole, part, part. Use real counters on a part-whole mat."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 5 + 4 = 9. We swap the parts: 4 + 5.", steps=['Find the parts: 5 and 4. Find the whole: 9.', 'Swap the parts: 4 + 5.', 'Write 9 in 4 + 5 = ___.'], tools=[{"k": "partwhole", "whole": 9, "parts": [5, 4]}],
        point="Swap the 2 parts: the whole stays 9 because it is the same counters.", say="“Can the parts change place?”", ell="Partners say the facts together, then one alone.", watch="Swapping the whole too. Response: “Only the parts swap. The whole stays the same.”",
        tier2="Put 5 and 4 on two cards; students swap the cards physically and read again."),
    _gd(intro="In this problem we read a bar model. The whole is on top.", steps=['Point to the whole on top: 10.', 'Point to the parts: 6 and 4.', 'Write 4 in 10 = 6 + ___.', 'Swap the parts and say: 10 = 4 + 6.'], tools=[{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, 4]}],
        point="Bar model: whole on top, parts below. The whole is first in these facts.", say="“Where is the whole? Where are the parts?”", tier2="Lay cubes on the bar: 6 red, 4 yellow.",
        ell="Teach “bar” and “on top”, “below” with hand gestures. Frame: “The whole is on top. It is 10.”", watch="Writing 10 in the box (reading the whole twice). Response: “10 is the whole. The box is a part. Point to the parts.”"),
    _gd(intro="In this problem we check Tiny: 4 = 9 + 5.", steps=['Point to the whole: 9.', 'Is 4 the whole? No. Circle no.', 'Say the right fact: 9 = 5 + 4.'], tools=[{"k": "partwhole", "whole": 9, "parts": [5, 4]}],
        point="The whole cannot move into a part: the whole is all of it, so it is the biggest number.", say="“Point to the whole. Is 4 the whole?”", student="“Tiny is wrong. 9 is the whole. 9 = 5 + 4.”", reveals="Keeps the whole as the whole.",
        ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. The whole is ___.”", tier2="Forced choice: “Is the whole 4 or 9?” Then write 9 first.",
        watch="Agreeing because all the numbers are there. Response: “Is 4 all of it? Which number is the whole?”"),
    _gd(intro="In this problem both parts are 5.", steps=['Count the red: 5. Count the yellow: 5.', 'Write 5 + 5 = 10.', 'Write 10 = 5 + 5.', 'Swap? It looks the same. Stop.'], tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}],
        point="Doubles give only 2 facts: swapping 5 and 5 makes the same fact.", say="“Swap 5 and 5. What happens?”", student="“Both parts are the same, so there are only 2 facts.”", watch="Writing 4 facts for 5 + 5. Response: “Swap the parts: 5 + 5 again. Both parts are the same, so there are only 2 facts.”",
        ell="Teach “the same”: put two hands side by side, both showing 5. Students echo.", tier2="Swap 5 red and 5 yellow counters in front of them: it looks the same."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we swap the parts 4 and 2.", tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}, {"k": "counters", "n": 6}],
        point="Swap the parts: the whole stays 6.", tier2="Put real counters on the circles and swap them.", steps="1. Read 4 + 2 = 6. 2. Find the whole: 6. 3. Swap the parts: 2 + 4. 4. Write 6 in the box.",
        tell="“Only the parts swap. The whole stays at the end.”", ell="Cross your arms for “swap”. Frame: “___ plus ___ is equal to 6.”",
        watch="Writing 2 (the other part) in the box. Response: “The box is all of it. Point to the whole.”"),
    _gd(intro="In this problem the whole 9 is first.", tools=[{"k": "partwhole", "whole": 9, "parts": [7, 2]}],
        point="Whole first, both orders: 9 is all of it, 7 and 2 are the parts.", watch="Writing 9 in the box. Response: “9 is already there. The box is the other part.”", steps="1. Find the whole: 9. 2. It is already first. 3. 9 = 7 + 2: write 2. 4. Swap the parts: 9 = 2 + 7: write 7.",
        tell="“The whole goes first this time. The box is a part.”", ell="Read aloud: “9 is equal to 7 plus 2.” Students say it chorally, then to a partner.",
        tier2="Point to 9 and say “whole” before they write the parts."),
    _gd(intro="In this problem we write 2 facts for a bar model: 3, 2 and 1. The whole is last.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 3, "parts": [2, 1]}],
        point="★★ Facts from a bar model: whole on top, parts below.", watch="Writing 3 + 2 = 1. Response: “Is 3 a part? Point to the whole on top.”", ell="Point: whole on top, parts below.",
        steps="1. The whole on top is 3. 2. The parts below are 2 and 1. 3. Write 2 + 1 = 3. 4. Swap the parts: 1 + 2 = 3.",
        tell="“Your 2 facts must be different. Swap the parts.”", tier2="Give 3 cubes to lay on the bar; small numbers make it easy to check."),
    _gd(intro="In this problem we write the other 2 facts for 3, 2 and 1. The whole is first.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 3, "parts": [2, 1]}],
        point="★★ The same bar model gives 2 more facts with the whole first: 4 facts make the fact family.", reveals="Knows a fact family has 4 facts.",
        steps="1. The whole is 3. Write it first. 2. Write 3 = 2 + 1. 3. Swap the parts: 3 = 1 + 2. 4. Count all your facts for 3: 4.",
        tell="“Start with the whole: 3 is equal to …”", ell="Frame: “3 is equal to ___ plus ___.”",
        tier2="Give a checklist of 4 boxes to tick with the facts from the problem before.", watch="Writing 2 = 3 + 1. Response: “Is 2 all of it? The whole goes first.”"),
    _gd(intro="In this problem we use 3 cards: 6, 9 and 3.", tools=[{"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}, {"k": "numcards", "from": 0, "to": 10}],
        point="★★★ Digit cards: find the whole first. It is the biggest number.", say="“Which card is the biggest? That is the whole.”", reveals="Finds the whole from 3 numbers. Skip if overloaded.",
        steps="1. Find the biggest card: 9. That is the whole. 2. The parts are 6 and 3. 3. Write the whole first: 9. 4. Write the parts: 9 = 6 + 3.",
        tell="“The biggest number is the whole. It goes first.”", ell="Point and say “biggest”. Frame: “The whole is ___. The parts are ___ and ___.”",
        tier2="Draw a part-whole model and place the 3 cards on it before writing.", watch="Writing 3 = 6 + 9. Response: “Is 3 all of it? Which card is the whole?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write 2 facts for 6, 1 and 7 with the whole first.", steps=['Write 7 = 6 + 1.', 'Swap the parts: 7 = 1 + 6.'], tools=[{"k": "partwhole", "whole": 7, "parts": [6, 1]}],
        point="Put the whole first and swap the parts.", reveals="Writes both whole-first facts. Students who put 7 as a part need to touch the model tomorrow.",
        ell="Read the question aloud and point to the parts and the whole.", tier2="Read aloud; let them draw a part-whole model first.",
        watch="Writing 6 = 7 + 1, or the same fact twice. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check 3 = 5 + 2.", steps=['Point to the whole: 5.', 'Is 3 the whole? No. Circle no.'], tools=[{"k": "partwhole", "whole": 5, "parts": [3, 2]}],
        point="Keep the whole as the whole and explain the error.", reveals="Says No, 5 is the whole. Students who say Yes need part-whole work with real counters.",
        ell="Read “Is this right?” aloud; thumbs up or down before writing.", tier2="Read aloud; let them point to the whole on the model first.",
        watch="Saying Yes because the numbers are the same. Note it for tomorrow."),
]): p["guide"] = g

# ---------- yb01 (24 Nov): spaced 4-box warm-up, student line, pictures beside the sentences
from defs._yb01 import w4, wtrack, wcmp, warrow, two_rows, vis, beside
L["warm4"], L["warm"] = w4([
    wtrack("Count forwards.", [4, 5, 6, None], 7, when="fluency"),
    dict(q=f'Circle the row with <b>more</b>.{vis(two_rows(6, 4))}', a="the top row (6)", slide="Circle the row with more.", strand="Compare", when="last term"),
    wcmp("bigger", [17, 12], 17),
    warrow(70),
])
L["warm_domains"] = ["Counting", "Compare groups", "Compare", "Number line"]
L["student_intro"] = "In this lesson we will write 4 addition facts for 2 parts and a whole."
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
_remove(L, "youdo", [1])          # whole 9, whole first: the same practice as ★★ problem 4 (whole first)
