"""Kindergarten · Systematic number bonds within 10.
Sources: WRM Y1 Autumn Block 2 Step 6 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: counter "ladders" (one more counter turned
over on each row), two-color ten frames and bar models, big and uncluttered for SPED/ELL Kindergarten students."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import rect_big, triangle_big
from defs._k_w11 import crow, ladder, bar, tf2, add_sent, two_sents, sums_grid


def tf(a, b=0, cell=56):
    return tf2(a, b, cell=cell, write=True)


def listing(items):
    """a list of bonds in boxes, a blank shown as an empty box."""
    return sums_grid(items, cols=len(items) if len(items) <= 4 else 4, w=112, h=58)


L = dict(
    id="K_Systematic_number_bonds_within_10", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "cube", "dots"],
    grade="Kindergarten",
    title="Systematic number bonds within 10",
    ican="I can find all the bonds to a number, in order.",
    ccss="K.OA.A.3",
    wrm="WRM Year 1 · Autumn Block 2 · Step 6",
    warm_domains=["Order", "Words", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">0, 1, 2, {SBOX}</p>', a="3", slide="0, 1, 2, ___"),
             high=dict(q=f'Count back.<p class="big">9, 8, 7, {SBOX}</p>', a="6", slide="9, 8, 7, ___")),
        dict(low=dict(q=f'Circle the number <b>four</b>.{choices([4, 7, 1])}', a="4", slide="Which number is four: 4, 7 or 1?"),
             high=dict(q=f'Circle the number <b>sixteen</b>.{choices([6, 60, 16])}', a="16", slide="Which number is sixteen: 6, 60 or 16?")),
        dict(low=dict(q=f'Circle the <b>small</b> square.<div class="vis">{wshapes("square", "circle", "square_s")}</div>', a="the small square (3rd shape)", slide="Circle the small square."),
             high=dict(q=f'Circle the <b>small</b> circle.<div class="vis">{wshapes("circle_s", "circle", "square_s")}</div>', a="the small circle (1st shape)", slide="Circle the small circle.")),
        dict(low=dict(q=f'Circle the <b>taller</b> tower.<div class="vis">{wtowers(3, 5)}</div>', a="the 2nd tower", slide="Circle the taller tower."),
             high=dict(q=f'Circle the <b>2</b> towers that are the same height.<div class="vis">{wtowers(4, 4, 2)}</div>', a="the 1st and 2nd towers", slide="Circle the 2 towers that are the same height.")),
    ],
    prereq=[
        dict(q=f'Find the whole.<div class="vis">{svg.part_whole(None, [6, 3], r=24)}</div>', a="9", slide="The parts are 6 and 3. Find the whole."),
        dict(q=f'Count the dots.<div class="vis">{svg.dots(7, per_row=4, r=12, gap=32)}</div>', a="7", slide="Count the dots."),
        dict(q=f'5 and ___ make 7.<div class="vis">{tf2(5, 2, cell=26)}</div><p class="big">{SBOX}</p>', a="2", slide="5 red and 2 yellow. 5 and ___ make 7."),   # K cap: a short answer keeps page 1 on one page
    ],
    intro=dict(
        vocab=[("bond", "2 parts that make a number"), ("in order", "one step at a time"), ("all", "none missing")],
        svg=ladder(4),
        rule="Start with all red. Turn over 1 counter each time.",
        stem="___ red and ___ yellow. ___ and ___ are a bond to ___.",
    ),
    ido=[
        dict(prompt="Find all the bonds to 4. Write how many.", svg=ladder(4, cols=2), wide=True,
             work=f'<p class="frame">There are {BOX} bonds to 4.</p>', a="5 bonds: 4 + 0, 3 + 1, 2 + 2, 1 + 3, 0 + 4",
             notes="DO: Start with 4 red counters: '4 red and 0 yellow. 4 and 0 are a bond to 4.' Turn over 1 counter: '3 red and 1 yellow.' Keep going, one at a time. Point: the red goes down 1, the yellow goes up 1. Stop when all are yellow: 0 + 4. 'In order, so we miss none. 5 bonds.'"),
        dict(prompt="Complete the next bond.", svg=ladder(5, given=2, rows=3),
             work='', a="3 + 2 = 5",
             notes="THINK ALOUD: '5 + 0, 4 + 1. What comes next? Turn over one more counter: 3 red and 2 yellow. 3 + 2 = 5.' Write it in the boxes."),
        dict(prompt="Write 2 sentences. Swap the parts.", svg=svg.stack(crow(1, 4, split=True), crow(4, 1, split=True), gap=20).replace('<svg ', '<svg data-write="1" ', 1),
             work=add_sent() + add_sent(), a="1 + 4 = 5 and 4 + 1 = 5",
             notes="SAY: '1 red and 4 yellow: 1 + 4 = 5. 4 red and 1 yellow: 4 + 1 = 5. Same numbers, swapped. They are 2 different sentences, and both are in our list.'"),
    ],
    wedo=[
        dict(prompt="Complete the last 2 bonds to 8.", svg=ladder(8, given=1, rows=3, start=6, r=10, gap=24), wide=True,
             work='', a="1 + 7 = 8 and 0 + 8 = 8 (after 8 + 0, 7 + 1, 6 + 2, 5 + 3, 4 + 4, 3 + 5, 2 + 6)",
             notes="ASK: 'What comes after 7 + 1? Turn over one more.' Partners say each row: '6 red and 2 yellow. 6 and 2 are a bond to 8.' Point to the pattern: red goes down 1, yellow goes up 1."),
        dict(prompt="Find the missing bond to 7.", svg=listing(["7 + 0", "6 + 1", "5 + 2", "", "3 + 4", "2 + 5", "1 + 6", "0 + 7"]),
             work=add_sent(None, None, 7), a="4 + 3 = 7",
             notes="ASK: 'Read the list in order. What comes after 5 + 2?' The red goes down 1: 4. The yellow goes up 1: 3. 4 + 3 = 7."),
        dict(prompt="Khadija found 2 + 1 and 1 + 2 for 3. Color the counters red and yellow to check. Has Khadija found them all? Circle yes or no.", svg=crow(0, 0, 3, write=True),
             work=yes_no(), a="No. Missing 3 + 0 = 3 and 0 + 3 = 3",
             notes="ASK: 'Start with all red. What bond?' 3 + 0. 'All yellow?' 0 + 3. Khadija forgot the 0 bonds. In order: 3 + 0, 2 + 1, 1 + 2, 0 + 3."),
        dict(prompt="Write the 2 bonds with 0.", wide=True, svg=svg.side_by_side(tf2(5, 0, cell=56), tf2(0, 5, cell=56), gap=50).replace('<svg ', '<svg data-write="1" ', 1),
             work=add_sent() + add_sent(), a="5 + 0 = 5 and 0 + 5 = 5",
             notes="Use a two-color ten frame: all red first. SAY: '5 red and 0 yellow. 5 and 0 are a bond to 5.' Turn them all: '0 red and 5 yellow.' Both 0 bonds are in the list."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the bonds to 2.", svg=ladder(2, given=1),
             work='', a="2 + 0, 1 + 1, 0 + 2"),
        dict(stars=1, prompt="Complete the next bond.", svg=listing(["9 + 0", "8 + 1", "7 + 2", ""]),
             work=add_sent(None, None, 9), a="6 + 3 = 9"),
        dict(stars=1, prompt="Write the bond. All are yellow.", svg=crow(0, 7),
             work=add_sent(None, None, 7), a="0 + 7 = 7"),
        dict(stars=2, prompt="Find the missing bond to 9.", svg=listing(["9 + 0", "8 + 1", "7 + 2", "6 + 3", "5 + 4", "", "3 + 6", "2 + 7", "1 + 8", "0 + 9"]),
             work=add_sent(None, None, 9), a="4 + 5 = 9"),
        dict(stars=2, prompt="Complete the last 2 bonds to 6.", svg=ladder(6, given=1, rows=3, start=4, r=12, gap=28), wide=True,
             work='', a="1 + 5 = 6 and 0 + 6 = 6"),
        dict(stars=2, prompt="Complete. Swap the parts.", svg=crow(2, 7, split=True),
             work=add_sent(2, 7) + add_sent(), a="2 + 7 = 9 and 7 + 2 = 9"),
        dict(stars=3, prompt="Eman found 3 + 2, 4 + 1, 0 + 5, 1 + 4, 5 + 0 for 5. Color the counters red and yellow to check. Find the missing bond.", svg=crow(0, 0, 5, write=True),
             work=add_sent(None, None, 5), a="2 + 3 = 5"),
        dict(stars=3, prompt="Find all the bonds to 7.", svg=ladder(7, given=0, colour=True, cols=2, r=14, gap=32), wide=True,
             work='', a="7 + 0, 6 + 1, 5 + 2, 4 + 3, 3 + 4, 2 + 5, 1 + 6, 0 + 7"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the last 2 bonds to 5.", svg=ladder(5, given=1, rows=3, start=3, r=14, gap=32),
             work='', a="1 + 4 = 5 and 0 + 5 = 5"),
        dict(wide=True, prompt="Badr wrote 3 + 1, 2 + 2, 1 + 3 for 4. Has Badr found them all? Circle yes or no.",
             work=yes_no(), a="No. Missing 4 + 0 and 0 + 4"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 6 · Systematic number bonds within 10"
L["guide_url"] = "https://drive.google.com/file/d/1Qrm1kzNwgzDoW4OYrzbykSbgqHoNUICv/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number has a fixed set of bonds. Working in order, turning over one counter at a time, finds every bond with none missed: “___ red and ___ yellow. ___ and ___ are a bond to ___.”</p>
<div class="dnm"><b>Do not miss:</b> work in order (5 + 0, 4 + 1, 3 + 2...). Include the 0 bonds at both ends. Swapped pairs (2 + 3 and 3 + 2) are 2 sentences.</div>
<h4>Key model</h4><p>Ten frame or a row of double-sided counters: turn one over each time.</p>
<h4>Avoid</h4><p>Accepting a list in random order as “all of them”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (earlier grade), compare (last month), 1 less (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find the whole: 6 and 3 make 9.</li><li>Count dots: 7.</li><li>Read a bond from a ten frame: 5 and 2 make 7.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to a number are not known at all, this step is too soon. Secure number bonds within 10 first. Here we only put them in order.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bond</b> = 2 parts that make a number</li><li><b>in order</b> (systematic) = one step at a time</li><li><b>all</b> = none missing</li></ul>
<h4>Teacher words</h4><ul><li>“Start with all red. What bond do you see?”</li><li>“Turn over 1 counter. What bond now?”</li><li>“What comes next? How do you know?”</li><li>“Have we found them all? How do you know?”</li></ul>
<h4>Routine</h4><p>Turn one, say the stem, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Start with all red: 4 + 0.</li><li>Turn over 1 counter: 3 + 1.</li><li>Keep going, one at a time, until all yellow: 0 + 4.</li><li>Show the pattern: red goes down 1, yellow goes up 1.</li><li>Count the bonds: one more than the number.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 3 + 2 and 2 + 3 as one:</b> show both on the frame: “Same numbers, swapped. 2 sentences.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A turns one counter. Partner B says “___ red and ___ yellow.” Both say the bond. Swap.</p>
<h4>Watch for</h4><ul><li><b>Random order, a bond missed:</b> “Put them in order. What comes after 0 + 6?”</li><li><b>Forgets the 0 bonds:</b> “All red: 4 and 0. All yellow: 0 and 4.”</li></ul>
<h4>If stuck</h4><p>Use real double-sided counters and turn one over each time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep double-sided counters and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: start with all red, turn one at a time, write each bond. Leave the ★★★ questions until bonds to 5 in order are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The last 2 bonds to 5 in order: 1 + 4, 0 + 5. Shows: continues the order to the 0 bond.</li><li>Badr's 3 + 1, 2 + 2, 1 + 3 for 4: No, missing 4 + 0 and 0 + 4. Shows: spots a missing bond.</li></ul>
<h4>Show call</h4><p>Show Eman's jumbled list of the bonds to 6 with 4 + 2 missing: “Has Eman found them all? Which is missing? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ red and ___ yellow. ___ and ___ are a bond to ___.”</p><h4>Support</h4><p>Double-sided counters and ten frames on the tables. Keep red as the first number and yellow as the second.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is smaller.”",
    tier2="Touch each counter once; trace each shape with a finger; find both numbers on a number track; find 7 on a number track and step back 1.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem the parts are 6 and 3. We find the whole.", steps=['Point to the parts: 6 and 3.', 'Count on from 6: 7, 8, 9.', 'Write 9 in the whole.'], tools=[{"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        point="The 2 parts together make the whole.", say="“6 plus 3 is equal to?”", tier2="Count on from 6.",
        ell="Big circle gesture for “whole”, cupped hands for “part”. Frame: “6 plus 3 is equal to ___.”", watch="Writing 3 (the difference). Response: “Plus means put together. Count on from 6: 7, 8, 9.”"),
    _gd(intro="In this problem we count the dots.", steps=['Touch each dot once.', 'Say the last number: 7.', 'Write 7.'], tools=[{"k": "dotcards", "n": 7}],
        point="Count a dot pattern.", say="“How many dots? Can you see 2 parts?”", watch="Counting a dot twice. Response: “Touch each dot once as you count.”",
        ell="Teach “touch and count”: touch each dot once. Frame: “There are ___ dots.”", tier2="Put a counter on each dot as they count, or cross each dot off."),
    _gd(intro="In this problem 5 red and 2 yellow make 7.", steps=['Count the red: 5.', 'Count the yellow: 2.', 'Write 2.'], tools=[{"k": "tenframe", "count": 7}],
        point="Read a bond from a ten frame.", say="“How many red? How many yellow?”",
        ell="Point to red, then yellow. Frame: “5 and ___ make 7.”", tier2="Cover the red with your hand; count the yellow only.",
        watch="Writing 7 in the box. Response: “7 is the whole. How many yellow are there?”",
        stuck="Gate: if bonds are not known at all, go back to number bonds within 10 first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: bond, in order, all.",
        point="Working in order finds every bond with none missed: each row moves 1 counter from red to yellow, so no bond is skipped.",
                       ell="Pre-teach 3 words only: bond, in order, all. Show “in order” with a staircase gesture.",
                       student="“___ red and ___ yellow. ___ and ___ are a bond to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: a row of real double-sided counters. Turn one over each time, then write.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find all the bonds to 4, in order.", steps=['Start with 4 red: 4 + 0.', 'Turn over 1 counter: 3 + 1.', 'Keep going to all yellow: 0 + 4.', 'Count the bonds: 5.'], tools=[{"k": "counters", "n": 4}, {"k": "partwhole", "whole": 4, "parts": ["?", "?"]}],
        point="Start with all red and turn over 1 counter each time.", say="“Start with all red. What bond do you see? Turn over 1.”", student="“4 red and 0 yellow. 4 and 0 are a bond to 4.”",
        tier2="Do it with real counters next to the picture.", ell="Point to each row as you say it; students echo.",
        watch="Skipping 4 + 0 at the start. Response: “All red is a bond too. 4 red and 0 yellow.”"),
    _gd(intro="In this problem we find the next bond to 5.", steps=['Read 5 + 0, then 4 + 1.', 'Turn over 1 more counter.', 'Write 3 + 2 = 5.'], tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        point="Find what comes next in the pattern.", say="“What comes next? How do you know?”", student="“3 red and 2 yellow. 3 + 2 = 5.”", watch="Jumping to a random bond. Response: “Go in order. 1 less red, 1 more yellow.”",
        ell="Teach “next” with a step-forward gesture. Frame: “Next is ___ and ___.”", tier2="Turn over one more real counter and read the new row."),
    _gd(intro="In this problem we swap the parts 1 and 4.", steps=['Read row 1: 1 red, 4 yellow: 1 + 4 = 5.', 'Read row 2: 4 red, 1 yellow: 4 + 1 = 5.', 'Say: “Same numbers, swapped. 2 bonds.”'], tools=[{"k": "partwhole", "whole": 5, "parts": [1, 4]}, {"k": "counters", "n": 5}],
        point="Swapped pairs are 2 different sentences.", say="“Same numbers, swapped.”", watch="Writing 1 + 4 and 4 + 1 as one bond. Response: “The parts swap places. Write both.”",
        ell="Teach “swap”: cross your arms. Students say both sentences chorally.", tier2="Show 1 red 4 yellow, then flip the whole row so it is 4 red 1 yellow."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we finish the bonds to 8. The list ends with 2 + 6, 1 + 7, 0 + 8.", steps=['Say the bonds in order: 8 + 0, 7 + 1 … 2 + 6.', 'Turn over 1 more: 1 + 7 = 8.', 'Turn over the last one: 0 + 8 = 8.', 'Stop: all yellow.'], tools=[{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}],
        point="Complete an ordered list of bonds.", say="“What comes after 7 + 1?”", ell="Partners say each row together.", watch="Losing the order. Response: point to the red going down 1. “1 less red each time.”",
        tier2="Give 8 real double-sided counters; turn one over for each new row."),
    _gd(intro="In this problem we find the missing bond to 7.", steps=['Read the list in order.', 'After 5 + 2: red goes down 1, yellow goes up 1.', 'Write 4 + 3 = 7.'], tools=[{"k": "counters", "n": 7}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}],
        point="Use the order to spot a missing bond.", say="“Read the list in order. What is missing?”", tier2="Build the missing row with counters.", reveals="Uses the pattern to find a gap.",
        ell="Teach “missing” (point to the gap). Read the list chorally and stop at the gap.", watch="Writing 3 + 4 again. Response: “3 + 4 is already there. What comes after 5 + 2?”"),
    _gd(intro="In this problem we check Khadija's bonds to 3.", steps=['Start with all red: 3 + 0.', 'End with all yellow: 0 + 3.', 'Khadija missed both. Circle no.', 'Say: “3 + 0 and 0 + 3 are missing.”'], tools=[{"k": "counters", "n": 3}],
        point="Do not forget the 0 bonds.", say="“Start with all red. What bond?”", student="“Khadija is wrong. 3 + 0 and 0 + 3 are missing.”", watch="Thinking 0 is not a bond. Response: “0 is a part too. All red and 0 yellow is a bond.”",
        ell="Thumbs down for “not all”. Show an empty hand for zero. Frame: “Khadija forgot ___.”", tier2="Lay 3 counters all red, then all yellow, and name each."),
    _gd(intro="In this problem we write the 2 bonds with 0.", steps=['All red: 5 + 0 = 5.', 'All yellow: 0 + 5 = 5.', 'Write both.'], tools=[{"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 5, "parts": [5, 0]}],
        point="The 0 bonds are at both ends of the list.", say="“All red: 5 and 0. All yellow: 0 and 5.”", tier2="Turn all 5 counters over at once.",
        ell="Frame: “5 red and 0 yellow. 5 and 0 are a bond to 5.” Choral, then partner.", watch="Writing 5 + 5 = 5 or 0 + 0. Response: “How many red? How many yellow? Count each color.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we complete the bonds to 2.", tools=[{"k": "counters", "n": 2}],
        point="Complete the bonds to 2 in order.", tier2="Use 2 real counters, turn one each time.",
        steps=["Start with all red: 2 + 0.", "Turn over 1: 1 + 1.", "Turn over 1 more: all yellow, 0 + 2."], tell="“Red goes down 1, yellow goes up 1. Stop when all are yellow.”",
        ell="Staircase gesture for “in order”. Frame: “___ red and ___ yellow.”", watch="Stopping before 0 + 2. Response: “Are they all yellow yet? Keep going.”"),
    _gd(intro="In this problem we find the next bond to 9.", tools=[{"k": "counters", "n": 9}, {"k": "tenframe", "count": 9}],
        point="What comes next in the pattern?", watch="Writing 7 + 2 again. Response: “That one is there. What comes after 7 + 2?”", steps=["Read the list: 9 + 0, 8 + 1, 7 + 2.", "The first number goes down 1: 6.", "The second goes up 1: 3.", "Write 6 + 3 = 9."],
        tell="“Look at how the numbers change each row.”", ell="Read the list chorally. Frame: “Next is 6 and 3.”", tier2="Build the rows with 9 real counters and turn one more over."),
    _gd(intro="In this problem all 7 counters are yellow.", tools=[{"k": "counters", "n": 7}, {"k": "partwhole", "whole": 7, "parts": [0, 7]}],
        point="All yellow is a bond too: 0 + 7.", watch="Writing 7 + 7. Response: “How many red can you see? None: 0.”", steps=["Count the red: 0.", "Count the yellow: 7.", "Write 0 + 7 = 7."],
        tell="“No red means the red part is 0.”", ell="Show an empty hand for zero. Frame: “0 red and 7 yellow.”", tier2="Forced choice: “Red part: 0 or 5?”"),
    _gd(intro="In this problem we find the missing bond to 9.", tools=[{"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 9, "parts": [4, 5]}],
        point="★★ Spot the missing bond to 9.", watch="Writing 5 + 4 again. Response: “That one is there. What comes after 5 + 4?”",
        steps=["Read the list in order.", "Stop at the gap.", "After 5 + 4 comes 4 + 5.", "Write 4 + 5 = 9."], tell="“The gap is in the middle. Read the row before it.”",
        ell="Point to the gap: “missing.” Read the list chorally.", tier2="Build the row before the gap with counters, turn one over."),
    _gd(intro="In this problem we finish the bonds to 6, in order.", tools=[{"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        point="★★ Each row has one more yellow, so the list ends with all yellow: 0 + 6.", tier2="Put 6 real counters on the last row and turn them.", watch="Writing 2 + 4 again. Response: “That row is done. What comes after 2 + 4?”",
        steps=["Read the rows in order.", "After 2 + 4: 1 more yellow.", "Write 1 + 5 = 6.", "Last row, all yellow: 0 + 6 = 6."], tell="“Each row has 1 more yellow than the row before.”",
        ell="Frame for each row: “___ red and ___ yellow.” Partners check each other's rows."),
    _gd(intro="In this problem we swap the parts 2 and 7.", tools=[{"k": "partwhole", "whole": 9, "parts": [2, 7]}, {"k": "counters", "n": 9}],
        point="★★ Same numbers, swapped.", student="“2 + 7 = 9 and 7 + 2 = 9.”", steps=["Count red: 2. Count yellow: 7.", "Write 2 + 7 = 9.", "Swap the parts.", "Write 7 + 2 = 9."],
        tell="“The whole stays 9. Only the parts swap places.”", ell="Cross your arms for “swap”. Students read both sentences aloud.",
        tier2="Give 2 red and 7 yellow cubes; swap the 2 groups.", watch="Writing 2 + 7 = 9 twice. Response: “Start with the 7 this time.”"),
    _gd(intro="In this problem we find the bond Eman missed.", tools=[{"k": "counters", "n": 5}, {"k": "partwhole", "whole": 5, "parts": ["?", "?"]}],
        point="★★★ Put a jumbled list in order to find the gap.", tier2="Write each bond on a card and put the cards in order.", reveals="Values working in order. Skip if overloaded.",
        steps=["Start the list at 5 + 0.", "Find 4 + 1, then 3 + 2, in Eman's list.", "Keep going in order.", "The one not there is 2 + 3."], tell="“Eman's list is jumbled. Put it in order, then look for the gap.”",
        ell="Teach “jumbled” (mix your hands up) and “in order” (staircase).", watch="Picking a bond Eman already has. Response: “Check off each one you find. Which is not checked?”"),
    _gd(intro="In this problem we find all the bonds to 7.", tools=[{"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}],
        point="★★★ Find all the bonds to 7 alone.", reveals="Generates a complete ordered set. Skip if overloaded.",
        steps=["Start with all red: 7 + 0.", "One more yellow each row.", "End with all yellow: 0 + 7.", "Count: 8 bonds."], tell="“Start all red and end all yellow. Then you miss none.”",
        ell="Frame: “There are 8 bonds to 7.”", tier2="Use 7 real double-sided counters and record after each turn.",
        watch="Missing a middle bond or a 0 bond. Response: “Did you turn over just 1 each time?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we finish the bonds to 5, in order.", steps=['Say the bonds in order: 5 + 0 … 2 + 3.', 'Turn over 1 more: 1 + 4.', 'All yellow: 0 + 5.'], tools=[{"k": "counters", "n": 5}],
        point="Continue an ordered set to the end, with the 0 bond.", reveals="1 + 4 and 0 + 5. Students who stop at 1 + 4 do not yet see 0 as a part: tomorrow's pre-teach.",
        ell="Read the question aloud; show the staircase gesture for “in order”.", tier2="Read aloud; allow 5 real counters.",
        watch="Leaving out 5 + 0 or 0 + 5. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check Badr's bonds to 4.", steps=['Is 4 + 0 there? No.', 'Is 0 + 4 there? No.', 'Circle no.'], tools=[{"k": "counters", "n": 4}],
        point="Spot missing bonds.", reveals="Says No: 4 + 0 and 0 + 4 are missing. Students who say Yes do not yet see 0 as a part.",
        ell="Read Badr's list aloud; thumbs up or down before writing.", tier2="Read aloud; allow 4 counters to check.",
        watch="Saying Yes, or adding 2 + 2 again. Note it for tomorrow."),
]): p["guide"] = g

# ---------- yb01 (24 Nov): spaced 4-box warm-up, student line, pictures beside the sentences
from defs._yb01 import w4, wcount, wshape, wcmp, wtrack, beside
L["warm4"], L["warm"] = w4([
    wcount(9),
    dict(wshape("square", ("tri", "circle", "square"), "the square (on the right)"), when="earlier grade"),
    wcmp("smaller", [8, 5], 5),
    wtrack("What comes before 7?", [None, 7, 8], 6, strand="1 less", when="last month"),
])
L["warm_domains"] = ["Counting", "Shape", "Compare", "1 less"]
L["student_intro"] = "In this lesson we will find all the bonds to a number. We work in order, so we miss none."
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
# K cap: at most 2 sentences to write per problem (the ladders give the first rows); 2 I Do, 3 We Do, 5 You Do
_remove(L, "ido", [2])            # 1 + 4 and 4 + 1: the swap is shown in I Do 1 (3 + 1 and 1 + 3 in the list)
_remove(L, "wedo", [3])           # the 2 bonds with 0: We Do 3 (Khadija forgot the 0 bonds) teaches the same
_y = L["youdo"]
L["youdo"] = [_y[2], _y[0], _y[3], _y[4], _y[6]]   # first ★ is the short one; next bond to 9, swap 2 + 7 and bonds to 7 left out

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

PWT = lambda w, a, b, **k: dict({"k": "partwhole", "whole": w, "parts": [a, b]}, **k)


def LAD(n):
    return [f"Line up {n} two-color counters, all red.", "Turn over 1 counter. Say the bond.", "Keep turning 1 at a time until all are yellow."]


def LADV(n):
    return [f"Draw {n} circles in a row. Draw the row again under it.", "Color 1 more yellow in each new row.", "Write the bond next to each row."]


add_support(L, {
    "prereq": [
        S(["Put 6 counters in one part and 3 in the other.", "Slide them into the whole. Count on from 6: 7, 8, 9."], ["Draw 6 dots and 3 dots.", "Count on from 6: 9."], "“6 and 3 make 9.”", [PWT("?", 6, 3, answer=9)]),
        S(["Put a counter on each dot.", "Move each one as you count: 7."], ["Draw the 7 dots: 4 and 3.", "Check off each dot."], "“4 and 3 more is 7.”", [{"k": "dotcards", "n": 7, "parts": [4, 3]}]),
        S(["Put 5 red and 2 yellow counters on a ten frame.", "Cover the red. Count the yellow: 2."], ["Draw 5 red dots and 2 yellow dots.", "Ring the yellow: 2."], "“5 and 2 make 7.”", [{"k": "tenframe", "count": 7}, PWT(7, 5, "?", answer=2)]),
    ],
    "ido": [
        S(LAD(4), LADV(4), "“Red goes down 1, yellow goes up 1. In order, so we miss none: 5 bonds.”", [{"k": "counters", "n": 4}, PWT(4, "?", "?")]),
        S(["Line up 5 counters: 4 red, 1 yellow.", "Turn over 1 more: 3 red, 2 yellow."], ["Draw the row 4 red, 1 yellow.", "Draw it again with 1 more yellow: 3 + 2."], "“1 less red, 1 more yellow: 3 + 2 = 5.”", [{"k": "counters", "n": 5}, PWT(5, 3, 2)]),
    ],
    "wedo": [
        S(["Line up 8 counters: 2 red, 6 yellow.", "Turn 1: 1 red, 7 yellow.", "Turn the last: 0 red, 8 yellow."], ["Draw the row 2 red, 6 yellow.", "Draw 2 more rows, 1 more yellow each time."], "“The list ends when all are yellow: 0 + 8.”", [{"k": "counters", "n": 8}, PWT(8, 1, 7)]),
        S(["Line up 7 counters: 5 red, 2 yellow.", "Turn 1 over: 4 red, 3 yellow."], ["Draw the rows in order to the gap.", "After 5 + 2 draw 4 red, 3 yellow."], "“After 5 + 2 comes 4 + 3.”", [{"k": "counters", "n": 7}, PWT(7, 4, 3)]),
        S(LAD(3), LADV(3), "“All red is 3 + 0. All yellow is 0 + 3. Khadija forgot them.”", [{"k": "counters", "n": 3}, PWT(3, 3, 0)]),
    ],
    "youdo": [
        S(["Line up 7 counters, all yellow.", "Count the red: 0. Count the yellow: 7."], ["Draw 7 yellow dots.", "Write 0 for red, 7 for yellow."], "“No red means the red part is 0.”", [PWT(7, 0, 7)]),
        S(LAD(2), LADV(2), "“2 + 0, 1 + 1, 0 + 2: 3 bonds.”", [{"k": "counters", "n": 2}]),
        S(["Line up 9 counters: 5 red, 4 yellow.", "Turn 1 over: 4 red, 5 yellow."], ["Draw the rows in order to the gap.", "After 5 + 4 draw 4 red, 5 yellow."], "“After 5 + 4 comes 4 + 5.”", [{"k": "tenframe", "count": 9}, PWT(9, 4, 5)]),
        S(["Line up 6 counters: 2 red, 4 yellow.", "Turn 1: 1 + 5. Turn the last: 0 + 6."], ["Draw the row 2 red, 4 yellow.", "Draw 2 more rows, 1 more yellow each time."], "“Each row has 1 more yellow. End with all yellow.”", [{"k": "counters", "n": 6}, PWT(6, 1, 5)]),
        S(["Write each of Eman's bonds on a card.", "Put the cards in order from 5 + 0.", "Find the gap: 2 + 3."], ["Draw the counter rows 5 + 0 to 0 + 5 in order.", "Check off each one Eman has. 2 + 3 has no tick mark."], "“Put the list in order. Then the gap shows.”", [{"k": "counters", "n": 5}, PWT(5, 2, 3)]),
    ],
    "exit": [
        S(["Line up 5 counters: 2 red, 3 yellow.", "Turn 1: 1 + 4. Turn the last: 0 + 5."], ["Draw the row 2 red, 3 yellow.", "Draw 2 more rows, 1 more yellow each time."], "“End with all yellow: 0 + 5.”", [{"k": "counters", "n": 5}, PWT(5, 1, 4)]),
        S(LAD(4), LADV(4), "“4 + 0 and 0 + 4 are missing from Badr's list.”", [{"k": "counters", "n": 4}, PWT(4, 4, 0)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count counters.", ["Touch each counter.", "Say one number for each.", "Write 9."], "The last number we say is how many: 9. 1 box is empty.",
       "Frame: “There are 9 counters.”", "Put real counters on a ten frame.", "Writing 10. Response: “Count the counters, not the boxes.”", [{"k": "tenframe", "count": 9}],
       S(["Put 9 counters on a ten frame.", "Say 5 for the full row, then 6, 7, 8, 9."], ["Draw 9 dots on a ten frame.", "Check off each one."], "“1 box is empty: 9.”", [{"k": "tenframe", "count": 9}])),
    WG("In this box we find the square.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 4 sides the same."], "A square has 4 straight sides, all the same length.",
       "Frame: “This is a square.”", "Trace each shape with a finger.", "Circling the triangle. Response: “Count the sides.”",
       [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "hideNames": True}],
       S(["Hold a triangle, circle and square block.", "Count the sides of each."], ["Draw a square.", "Number its 4 sides."], "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
    WG("In this box we find the smaller number.", ["Build 8 cubes and 5 cubes.", "Which tower is shorter?", "Circle 5."], "5 is smaller than 8: 5 cubes make a shorter tower.",
       "Frame: “5 is smaller than 8.”", "Build the two cube towers.", "Circling 8. Response: “Which has fewer cubes?”", [{"k": "compare", "a": 8, "b": 5}],
       S(["Build towers of 8 and 5 cubes.", "Stand them side by side."], ["Draw 8 dots and 5 dots in rows.", "Match them. 5 runs out first."], "“5 is smaller than 8.”", [{"k": "compare", "a": 8, "b": 5}])),
    WG("In this box we find the number before 7.", ["Find 7.", "Step back 1 box.", "Write 6."], "Before 7 is 1 less: 6.",
       "Frame: “Before 7 is 6.”", "Jump a finger back 1 box on a track.", "Writing 8. Response: “Before means 1 step back.”", [{"k": "numbertrack", "from": 4, "to": 9, "hide": [6], "marker": 7}],
       S(["Build a tower of 7 cubes.", "Take 1 off: 6."], ["Draw the track ___, 7, 8.", "Jump back 1 box from 7: 6."], "“1 less than 7 is 6.”", [{"k": "objects", "kind": "cube", "n": 7}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# All the bonds to a number, in order: a row of two-colour counters, all red, turned over 1 at a time (each turn is the
# next bond; the lesson's model) first; the bond that problem needs as a part-whole second; the ordered list of bonds
# as a table (red | yellow, one row per turn, the gaps as "?") third, so "have we found them all?" is checked by order.
from lessons import set_best, set_support_tools  # noqa: E402
CT = lambda n: {"k": "counters", "n": n, "rows": n}
PW = lambda w, a, b, **k: dict({"k": "partwhole", "whole": w, "parts": [a, b]}, **k)
def LIST(w, ask=()):
    rows = [[w - i, i] for i in range(w + 1)]
    data = [["?", "?"] if (r[0], r[1]) in ask else r for r in rows]
    ans = [x for r in rows if (r[0], r[1]) in ask for x in r]
    return dict({"k": "datatable", "cols": ["red", "yellow"], "rows": [f"turn {i}" for i in range(w + 1)], "data": data}, **({"answers": ans} if ans else {}))
TF = lambda a, b: {"k": "tenframe", "count": a, "count2": b}
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 9}],
        [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "compare", "a": 8, "b": 5}, {"k": "cube", "towers": [8, 5]}, {"k": "matchline", "a": 8, "b": 5, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        [{"k": "numbertrack", "from": 4, "to": 9, "hide": [6], "marker": 7}, {"k": "cube", "n": 7}, {"k": "numcards", "from": 4, "to": 9, "hide": [6]}],
    ],
    "prereq": [
        [PW("?", 6, 3, answer=9), TF(6, 3), {"k": "partmat", "whole": 9, "parts": [6, 3], "start": "parts"}],
        [{"k": "dotcards", "n": 7, "layout": "dice", "parts": [4, 3]}, {"k": "countmat", "n": 7, "kind": "counter", "layout": "scatter"}, {"k": "flashdots", "n": 7, "style": "dice", "parts": [4, 3], "seconds": 2}],
        [TF(5, 2), PW(7, 5, "?", answer=2), {"k": "fingers", "n": 7}],
    ],
    "ido": [[CT(4), LIST(4), PW(4, "?", "?", answers=[3, 1])], [CT(5), PW(5, 3, "?", answer=2), LIST(5, [(3, 2)])]],
    "wedo": [
        [CT(8), LIST(8, [(1, 7), (0, 8)]), PW(8, 1, 7)],
        [CT(7), LIST(7, [(4, 3)]), PW(7, 4, 3)],
        [CT(3), LIST(3, [(3, 0), (0, 3)]), PW(3, 3, 0)],
    ],
    "youdo": [
        [CT(7), PW(7, 0, 7), LIST(7, [(0, 7)])],
        [CT(2), LIST(2, [(2, 0), (1, 1), (0, 2)]), PW(2, 1, 1)],
        [CT(9), LIST(9, [(4, 5)]), TF(4, 5)],
        [CT(6), LIST(6, [(1, 5), (0, 6)]), PW(6, 1, 5)],
        [LIST(5, [(2, 3)]), CT(5), PW(5, "?", "?", answers=[2, 3])],
    ],
    "exit": [[CT(5), LIST(5, [(1, 4), (0, 5)]), PW(5, 1, 4)], [CT(4), LIST(4, [(4, 0), (0, 4)]), PW(4, 4, 0)]],
})
set_support_tools(L, {
    "warm": [
        (TF(5, 4), {"k": "tenframe", "count": 9}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}),
        ({"k": "cube", "towers": [8, 5]}, {"k": "matchline", "a": 8, "b": 5, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
        ({"k": "cube", "n": 7}, {"k": "numbertrack", "from": 5, "to": 8, "hide": [6]}),
    ],
    "prereq": [({"k": "partmat", "whole": 9, "parts": [6, 3], "start": "parts"}, {"k": "dotcards", "n": 9, "layout": "line", "parts": [6, 3]}),
               ({"k": "counters", "n": 7, "rows": 7}, {"k": "dotcards", "n": 7, "layout": "dice", "parts": [4, 3]}), (TF(5, 2), {"k": "dotcards", "n": 7, "layout": "line", "parts": [5, 2]})],
    "ido": [(CT(4), LIST(4)), (CT(5), LIST(5, [(3, 2)]))],
    "wedo": [(CT(8), LIST(8, [(1, 7), (0, 8)])), (CT(7), LIST(7, [(4, 3)])), (CT(3), LIST(3))],
    "youdo": [(CT(7), PW(7, 0, 7)), (CT(2), LIST(2)), (CT(9), LIST(9, [(4, 5)])), (CT(6), LIST(6, [(1, 5), (0, 6)])), (CT(5), LIST(5, [(2, 3)]))],
    "exit": [(CT(5), LIST(5, [(1, 4), (0, 5)])), (CT(4), LIST(4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the square.', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 5], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'compare', 'a': 8, 'b': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numbertrack', 'from': 4, 'to': 9, 'hide': [6], 'marker': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'partwhole', 'whole': '?', 'parts': [6, 3], 'answer': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'dotcards', 'n': 7, 'layout': 'dice', 'parts': [4, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 bonds: 4 + 0, 3 + 1, 2 + 2, 1 + 3, 0 + 4', tool={'k': 'counters', 'n': 4, 'rows': 4}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 3 + 2 = 5', tool={'k': 'counters', 'n': 5, 'rows': 5}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 1 + 7 = 8 and 0 + 8 = 8 (after 8 + 0, 7 + 1, 6 + 2, 5 + 3, 4 + 4, 3 + 5, 2 + 6)', tool={'k': 'counters', 'n': 8, 'rows': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 4 + 3 = 7', tool={'k': 'counters', 'n': 7, 'rows': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: has Khadija found them all?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Missing 3 + 0 = 3 and 0 + 3 = 3', tool={'k': 'counters', 'n': 3, 'rows': 3}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 0 + 7 = 7', tool={'k': 'counters', 'n': 7, 'rows': 7}),
        dict(mode='say', prompt='Say the answer.', frame='2 + 0, 1 + 1, 0 + ___', correct_when='Says it (or points while the adult says it): 2 + 0, 1 + 1, 0 + 2', tool={'k': 'counters', 'n': 2, 'rows': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 4 + 5 = 9', tool={'k': 'counters', 'n': 9, 'rows': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 1 + 5 = 6 and 0 + 6 = 6', tool={'k': 'counters', 'n': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 2 + 3 = 5', tool={'k': 'datatable', 'cols': ['red', 'yellow'], 'rows': ['turn 0', 'turn 1', 'turn 2', 'turn 3', 'turn 4', 'turn 5'], 'data': [[5, 0], [4, 1], [3, 2], ['?', '?'], [1, 4], [0, 5]], 'answers': [2, 3]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 1 + 4 = 5 and 0 + 5 = 5', tool={'k': 'counters', 'n': 5, 'rows': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: has Badr found them all?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Missing 4 + 0 and 0 + 4', tool={'k': 'counters', 'n': 4, 'rows': 4}),
    ],
})
