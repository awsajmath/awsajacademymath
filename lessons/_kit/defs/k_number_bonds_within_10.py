"""Kindergarten · Number bonds within 10.
Sources: WRM Y1 Autumn Block 2 Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: grouped dot patterns, cube towers,
two-color ten frames, counter rows and part-whole models, big and uncluttered for SPED/ELL Kindergarten students."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import circle_big, triangle_big
from defs._k_w11 import crow, dots_split, pw, bar, tf2, tower, sums_grid, add_sent, two_sents, YEL


def tf(a, b=0, cell=56):
    return tf2(a, b, cell=cell, write=True)


def bond(n):
    return f'<p class="frame">{SBOX} and {SBOX} are a bond to {n}.</p>'


from defs._k_picfix import parts_boxes  # noqa: E402

L = dict(
    id="K_Number_bonds_within_10", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "cube", "dots"],
    grade="Kindergarten",
    title="Number bonds within 10",
    ican="I can split a whole into 2 parts in different ways.",
    ccss="K.OA.A.3",
    wrm="WRM Year 1 · Autumn Block 2 · Step 5",
    warm_domains=["Order", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">6, 7, 8, {SBOX}</p>', a="9", slide="6, 7, 8, ___"),
             high=dict(q=f'Count back.<p class="big">5, 4, 3, {SBOX}</p>', a="2", slide="5, 4, 3, ___")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([8, 3])}', a="8", slide="Which is bigger: 8 or 3?"),
             high=dict(q=f'Circle the <b>bigger</b> number.{choices([16, 19])}', a="19", slide="Which is bigger: 16 or 19?")),
        dict(low=dict(q=f'Circle the <b>big</b> circle.<div class="vis">{wshapes("circle_s", "square", "circle")}</div>', a="the big circle (3rd shape)", slide="Circle the big circle."),
             high=dict(q=f'Circle the <b>2</b> rectangles.<div class="vis">{wshapes("rect", "square", "rect_tall")}</div>', a="the 1st and 3rd shapes", slide="Circle the 2 rectangles.")),
        dict(low=dict(q=f'Circle the <b>longer</b> pencil.<div class="vis">{wpencils(190, 120)}</div>', a="the top pencil", slide="Circle the longer pencil."),
             high=dict(q=f'Circle the <b>longest</b> line.<div class="vis">{wlines(120, 210, 170)}</div>', a="the middle line", slide="Circle the longest line.")),
    ],
    prereq=[
        dict(q=f'Count the cubes.<div class="vis">{tower(4, 0, s=34)}</div><p class="big">{SBOX}</p>', a="4", slide="Count the cubes."),
        dict(q=f'Find the whole.<div class="vis">{svg.part_whole(None, [5, 3], r=24)}</div>', a="8", slide="The parts are 5 and 3. Find the whole."),
        dict(q=f'Count them all.<div class="vis">{tf2(3, 7, cell=24)}</div><p class="big">{SBOX}</p>', a="10", slide="3 red and 7 yellow. How many in all?"),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("number bond", "2 parts that make the whole")],
        svg=svg.side_by_side(tower(3, 1, s=64, c2=YEL), pw(4, [3, 1], r=52, fs=44), gap=60),
        rule="Split the whole into 2 parts. The 2 parts are a number bond.",
        stem="___ and ___ are a number bond to ___.",
    ),
    ido=[
        dict(prompt="Count the dots. Write the number sentence.", svg=dots_split(2, 3),
             work=add_sent(), a="2 + 3 = 5",
             notes="DO: Point to the first box: '2.' Point to the second box: '3.' SAY: '2 is a part. 3 is a part. The whole is 5. 2 plus 3 is equal to 5.' Then ask: 'Can you see 5 another way?' (4 and 1). The whole stays 5."),
        dict(prompt="Write the number sentence.", svg=tower(3, 1, s=60, c2=YEL),
             work=add_sent(), a="3 + 1 = 4. Say: 3 and 1 are a number bond to 4",
             notes="DO: Build a tower: 3 red cubes, 1 yellow cube. SAY: '3 plus 1 is equal to 4. 3 and 1 are a number bond to 4.' Number bond means the 2 parts that make the whole."),
        dict(prompt="Write the number sentence.", svg=parts_boxes([8, 0]),
             work=add_sent(), a="8 + 0 = 8",
             notes="ASK: 'How many dots in this box? And in this box?' None. SAY: 'Nothing in one part. 0 is a part too. 8 plus 0 is equal to 8.' 8 and 0 are a bond to 8."),
    ],
    wedo=[
        dict(prompt="Count the dots. Write the number sentence.", svg=dots_split(4, 5),
             work=add_sent(), a="4 + 5 = 9",
             notes="ASK: 'How many in this box? How many in that box? What is the whole?' Partners say: '4 is a part. 5 is a part. The whole is 9.' Accept 5 + 4 = 9 too."),
        dict(prompt="Find the bond to 9. Write the sentence.", svg=tf(8, 1),
             work=add_sent(), a="8 + 1 = 9",
             notes="ASK: 'How many red? How many yellow?' SAY: '8 and 1 are a number bond to 9.' Point to the empty square: 'Is the whole 10? No, the whole is 9.'"),
        dict(prompt="Find 2 ways to make 4.", svg=crow(0, 0, 4, write=True),
             work=two_sents(4), a="Any 2, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4 (also 1 + 3, 0 + 4)",
             notes="DO: Use 4 double-sided counters. Turn some over. ASK: 'How many red? How many yellow?' Write it. 'How else could you make 4?' Keep the whole 4. Remember 0."),
        dict(prompt="Circle the bonds to 5.", svg=sums_grid(["1 + 4", "3 + 3", "4 + 1", "4 + 2"], cols=2),
             work='', a="1 + 4 and 4 + 1",
             notes="ASK for each: 'Is the whole 5?' Build it with counters if unsure. 3 + 3 is 6, 4 + 2 is 6: not bonds to 5. 1 + 4 and 4 + 1 are both bonds to 5: the parts swap."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the dots. Write the number sentence.", svg=dots_split(4, 3),
             work=add_sent(), a="4 + 3 = 7"),
        dict(stars=1, prompt="Find the bond. Write the sentence.", svg=tower(4, 2, s=50, c2=YEL),
             work=add_sent(), a="4 + 2 = 6"),
        dict(stars=1, prompt="Find the bond to 9. Write the sentence.", svg=tf(6, 3),
             work=add_sent(), a="6 + 3 = 9"),
        dict(stars=2, prompt="Find 2 ways to make 6.", svg=crow(0, 0, 6, write=True),
             work=two_sents(6), a="Any 2, e.g. 5 + 1, 4 + 2, 3 + 3, 6 + 0"),
        dict(stars=2, prompt="Circle the bonds to 6.", svg=sums_grid(["0 + 6", "3 + 4", "5 + 1", "2 + 2"], cols=2),
             work='', a="0 + 6 and 5 + 1"),
        dict(stars=2, prompt="Color the bonds to 9.", svg=sums_grid(["2 + 7", "8 + 2", "7 + 2", "0 + 9", "6 + 2", "9 + 0"], cols=2),
             work='', a="2 + 7, 7 + 2, 0 + 9, 9 + 0"),
        dict(stars=3, prompt="The whole is 7. One part is 7. Find the other part.", svg=pw(7, [7, None]),
             work=add_sent(7, None, 7), a="0. 7 + 0 = 7"),
        dict(stars=3, prompt="Color the counters. Write a bond to 8.", svg=tf(0),
             work=add_sent(None, None, 8), a="Any bond to 8, e.g. 5 + 3, 6 + 2, 4 + 4"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 8. One part is 6. Find the other part.", svg=pw(8, [6, None]),
             work=add_sent(6, None, 8), a="2. 6 + 2 = 8"),
        dict(wide=True, prompt="Tiny says 5 + 1 is a bond to 5. Is Tiny right? Circle yes or no.", svg=crow(5, 1, split=True),
             work=yes_no() + add_sent(5, 1), a="No. 5 + 1 = 6, not 5. A bond to 5 is e.g. 4 + 1"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 5 · Number bonds within 10"
L["guide_url"] = "https://drive.google.com/file/d/10ljPmSmBspapcuGqnX1rAO7_5Ub6S_l5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A whole can be split into 2 parts in different ways, and each pair of parts is a number bond: “___ is a part. ___ is a part. The whole is ___.” “___ plus ___ is equal to ___.”</p>
<div class="dnm"><b>Do not miss:</b> one whole has many bonds. 0 can be a part (0 + 8 = 8). The swap counts (1 + 3 and 3 + 1).</div>
<h4>Key model</h4><p>Part-whole model with double-sided counters, ten frame and cube towers.</p>
<h4>Avoid</h4><p>Rushing to recall drills. Changing the whole. Keep it about splitting a whole.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), length (earlier grade), count back (last month), compare (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a set: 4 cubes.</li><li>Read a part-whole model: 5 + 3 = 8.</li><li>Add 3 + 7 = 10.</li></ul>
<div class="dnm"><b>Gate:</b> if the part-whole model is not secure, stay there. Run the instructional assistant pre-teach: 7 counters, all one color, turn some over, “3 plus 4 is equal to 7”, then “How else could we make 7?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>number bond</b> = 2 parts that make the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What could the parts be?”</li><li>“3 and 1 are a number bond to 4.”</li><li>“How else could you make this whole?”</li></ul>
<h4>Routine</h4><p>See it, touch each part, say the stem, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>“What numbers can you see?” Find 2 parts in a dot picture.</li><li>Name the parts and the whole.</li><li>Write ___ + ___ = ___.</li><li>Name it: “3 and 1 are a number bond to 4.”</li><li>Show 0 as a part: 8 + 0 = 8.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts all from 1 to find the whole:</b> “Start at 3: 4, 5.” Spot the small part at a glance.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a part, the other part, the whole. Partner B says “___ and ___ are a number bond to ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Finds one bond and stops:</b> “How else could you make it?” Work in order from 0.</li><li><b>Forgets 0:</b> “All red: 4 and 0.”</li></ul>
<h4>If stuck</h4><p>Use 4 double-sided counters: turn some over each time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters, ten frames and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: see 2 parts, write the bond, find more than one way. Leave the coloring grid and the ★★★ questions until bonds to 6 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Whole 8, one part 6: the other part is 2, 6 + 2 = 8. Shows: finds a missing part and writes the bond.</li><li>Tiny: 5 + 1 is a bond to 5? No, 5 + 1 = 6. Shows: checks the whole and explains.</li></ul>
<h4>Show call</h4><p>Show a part-whole model with whole 5: “Have we found all the bonds to 5? How do you know?” (0 + 5, 1 + 4, 2 + 3, 3 + 2, 4 + 1, 5 + 0)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a part. ___ is a part. The whole is ___.” “___ and ___ are a number bond to ___.”</p><h4>Support</h4><p>Double-sided counters, ten frames and cubes on the tables. Students can put counters on the printed circles.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “This line is longer.”",
    tier2="Touch each ball once; lay a pencil along each line; count backwards on a number track; build 4 and 7 with cubes.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the cubes.", steps=['Touch each cube once.', 'Say the numbers: 1, 2, 3, 4.', 'Write 4.'], tools=[{"k": "counters", "n": 4}],
        point="Count a set once; the last number is how many.", say="“Touch and count. How many cubes?”", watch="Counting a cube twice. Response: “Touch each cube once as you count.”",
        ell="Teach “touch and count”: touch each cube as you say a number. Frame: “There are ___ cubes.”", tier2="Give a real tower of 4 cubes; move each cube aside as they count it."),
    _gd(intro="In this problem the parts are 5 and 3. We find the whole.", steps=['Point to the parts: 5 and 3.', 'Count on from 5: 6, 7, 8.', 'Write 8.'], tools=[{"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
        point="Read a part-whole model as a number sentence.", say="“The parts are 5 and 3. What is the whole?”", stuck="Gate: if the model is not secure, run the instructional assistant pre-teach first.",
        ell="Point: top circle “whole”, bottom circles “parts”. Students read “5 plus 3 is equal to 8” chorally.", tier2="Put 5 and 3 counters in the part circles, slide them into the whole and count.",
        watch="Writing 2 (taking away). Response: “The parts go together. 5 and 3 together is?”"),
    _gd(intro="In this problem we add 3 and 7.", steps=['Say the parts: 3 and 7.', 'Count on from 7: 8, 9, 10.', 'Write 10.'], tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 7], "answer": 10}],
        point="Add 2 parts: count on from the bigger part.", say="“3 plus 7 is equal to?”", tier2="Count on from 7.",
        ell="Frame: “3 plus 7 is equal to 10.”", watch="Writing 4 (the difference). Response: “Plus means put together. Count on from 7: 8, 9, 10.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: part, whole, number bond.",
        point="2 parts that make a whole are a number bond. A whole splits in different ways.",
                       ell="Pre-teach 3 words: part, whole, number bond. Break a cube tower into 2 parts: “part, part.” Join it: “whole.”",
                       student="“___ and ___ are a number bond to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: 4 counters all one color, turn some over. Name the 2 parts each time.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we see 2 parts in the dots.", steps=['Count the dots in box 1: 2.', 'Count the dots in box 2: 3.', 'The whole is 5.', 'Write 2 + 3 = 5.'], tools=[{"k": "dotcards", "n": 5, "parts": [2, 3]}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}],
        point="See a whole as 2 parts in a picture.", say="“What numbers can you see?”", student="“2 is a part. 3 is a part. The whole is 5.”", ell="Trace round each box with a finger, say the number.",
        tier2="Students put a counter on each dot, then push all 5 counters together.", watch="Counting all 5 and not naming the parts. Response: “Yes, 5 is the whole. What are the 2 parts?”"),
    _gd(intro="In this problem we read a cube tower: 3 red, 1 yellow.", steps=['Count the red: 3.', 'Count the yellow: 1.', 'Write 3 + 1 = 4.', 'Say: “3 and 1 are a number bond to 4.”'], tools=[{"k": "partwhole", "whole": 4, "parts": [3, 1]}],
        point="Name the pair of parts: a number bond.", say="“3 and 1 are a number bond to 4.”", student="“3 and 1 are a number bond to 4.”", tier2="Build the tower with real cubes and snap it into 2 parts.",
        ell="Snap the tower apart as you say “part, part”, join it as you say “whole”. Students copy the gesture.", watch="Saying “3 and 1 are a number bond to 3”. Response: “The bond is to the whole. How many cubes in the whole tower?”"),
    _gd(intro="In this problem one part is 0.", steps=['Count the dots in the first box: 8.', 'The second box is empty: 0.', 'Write 8 + 0 = 8.'], tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [8, 0]}],
        point="0 can be a part: nothing is added, so the whole is still 8.", say="“Nothing in one part. 8 plus 0 is equal to 8.”", watch="Saying 8 + 0 is not a bond. Response: “0 is a part too. 8 and 0 make 8.”",
        ell="Show an empty hand: “zero, nothing.” Frame: “8 and 0 are a number bond to 8.”", tier2="Hold 8 cubes in one hand and nothing in the other: “Part 8, part 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we see 2 parts in the dots: 4 and 5.", steps=['Count box 1: 4.', 'Count box 2: 5.', 'The whole is 9.', 'Write 4 + 5 = 9.'], tools=[{"k": "dotcards", "n": 9, "parts": [4, 5]}, {"k": "partwhole", "whole": 9, "parts": [4, 5]}],
        point="See 2 parts in a dot picture.", say="“How many in each box? What is the whole?”", ell="Partners say the stem together, then one alone.", watch="Counting all 9 from 1: “Start at 5: 6, 7, 8, 9.”",
        tier2="Cover one box with a card, count the other, then uncover."),
    _gd(intro="In this problem we find a bond to 9 in a ten frame.", steps=['Count the red: 8.', 'Count the yellow: 1.', 'Count the counters, not the squares: 9.', 'Write 8 + 1 = 9.'], tools=[{"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 9, "parts": [8, 1]}],
        point="Read a bond from a ten frame.", say="“How many red? How many yellow?”", watch="Thinking every ten frame is 10: count the counters.",
        ell="Point to the empty square: “empty.” Frame: “8 and 1 are a number bond to 9.”", tier2="Forced choice: “Is the whole 9 or 10?” Touch-count to check."),
    _gd(intro="In this problem we find 2 ways to make 4.", steps=['Color some counters red.', 'Color the rest yellow.', 'Write the sentence.', 'Find 1 more way.'], tools=[{"k": "counters", "n": 4}, {"k": "partwhole", "whole": 4, "parts": ["?", "?"]}],
        point="Find more than one bond for the same whole: the counters move between the parts, the whole stays 4.", say="“How else could you make 4?”", tier2="Use 4 double-sided counters.", watch="Stopping after one bond. Response: “That is one way. Split it a different way.”",
        reveals="Finds 2 different bonds to 4.", ell="Teach “another way”: turn over a counter and say it. Frame: “Another way is ___ and ___.”"),
    _gd(intro="In this problem we find the bonds to 5.", steps=['Read a sentence.', 'Is the whole 5? Build it to check.', 'Circle it if it makes 5.'], tools=[{"k": "counters", "n": 5}, {"k": "partwhole", "whole": 5, "parts": ["?", "?"]}],
        point="Check the whole: is it 5?", say="“Is the whole 5? Build it.”", watch="Circling 4 + 2 because it starts with 4. Response: “Count on from 4: 5, 6. Is the whole 5?”", reveals="Checks each sentence against the whole.",
        ell="Read each sentence aloud; students thumbs up for 5, thumbs down for not 5.", tier2="Build each sentence with 2 colors of cubes and count the tower."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we see 2 parts in the dots: 4 and 3.", tools=[{"k": "dotcards", "n": 7, "parts": [4, 3]}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}],
        point="See 2 parts in a dot picture.", tier2="Put a counter on each dot.", steps=["Count the dots in the first box: 4.", "Count the dots in the second box: 3.", "Count them all: 7.", "Write 4 + 3 = 7."],
        tell="“Count each box. Then count all the dots for the whole.”", ell="Trace each box with a finger. Frame: “4 is a part. 3 is a part. The whole is 7.”",
        watch="Writing 4 + 3 = 4 or 3. Response: “The whole is all the dots. Count them all.”"),
    _gd(intro="In this problem we read a cube tower: 4 red, 2 yellow.", tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}, {"k": "counters", "n": 6}],
        point="Read a bond from a cube tower.", watch="Counting the yellow as part of the red. Response: “Count the red only. Stop at the first yellow.”", steps=["Count the red cubes: 4.", "Count the yellow cubes: 2.", "Count the whole tower: 6.", "Write 4 + 2 = 6."],
        tell="“Stop counting red where the color changes.”", ell="Point to red, then yellow. Frame: “4 and 2 are a number bond to 6.”", tier2="Build the same tower with real cubes and snap it at the color change."),
    _gd(intro="In this problem we find a bond to 9 in a ten frame.", tools=[{"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 9, "parts": [6, 3]}],
        point="Read a bond to 9 from a ten frame.", watch="Writing 10 as the whole. Response: “Count the counters, not the squares. Is it 10?”", steps=["Count the red: 6.", "Count the yellow: 3.", "One square is empty, so the whole is 9.", "Write 6 + 3 = 9."],
        tell="“Look for the empty square. The whole is not 10.”", ell="Point to the empty square: “empty.” Frame: “6 and 3 are a number bond to 9.”", tier2="Touch-count every counter, not the squares."),
    _gd(intro="In this problem we find 2 ways to make 6.", tools=[{"k": "counters", "n": 6}, {"k": "partwhole", "whole": 6, "parts": ["?", "?"]}],
        point="★★ Find 2 ways to make 6.", tier2="Use 6 double-sided counters: turn some over.", watch="Changing the whole. Response: “The whole stays the same. Only the parts change.”",
        steps=["Color some counters red.", "Color the rest yellow.", "Write the bond.", "Do it a different way."], tell="“There are always 6 counters. Only the colors change.”",
        ell="Frame: “___ and ___ are a number bond to 6.” Partners share their 2 ways."),
    _gd(intro="In this problem we find the bonds to 6.", tools=[{"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        point="★★ Circle the bonds to 6.", watch="Missing 0 + 6. Response: “0 is a part. 0 and 6: is the whole 6?”", ell="Read each sentence aloud first.",
        steps=["Read a sentence.", "Work out the whole.", "Is it 6? Circle it.", "Do the next one."], tell="“Check every one. 0 can be a part.”",
        tier2="Build each sentence with 6 counters on a ten frame; circle the ones that use all 6 exactly."),
    _gd(intro="In this problem we find the bonds to 9.", tools=[{"k": "tenframe", "count": 9}, {"k": "counters", "n": 9}],
        point="★★ Color the bonds to 9.", tier2="Build each with counters on a ten frame.", reveals="Checks each against the whole 9.",
        steps=["Read a sentence.", "Count on to find the whole.", "Is it 9? Color it.", "Check all 6."], tell="“Some make 10 or 8. Only color the ones that make 9.”",
        ell="Read each sentence aloud with students. Frame: “2 and 7 make 9. Yes.”", watch="Coloring 8 + 2 (makes 10). Response: “Count on from 8: 9, 10. Is it 9?”"),
    _gd(intro="In this problem the whole is 7 and one part is 7.", tools=[{"k": "partwhole", "whole": 7, "parts": [7, "?"], "answer": 0}, {"k": "counters", "n": 7}],
        point="★★★ 0 can be a part.", student="“7 and 0 are a number bond to 7.”", reveals="Knows 0 is a part. Skip if overloaded.",
        steps=["The whole is 7.", "One part is already 7.", "Nothing is left, so the other part is 0.", "Write 7 + 0 = 7."], tell="“If one part is all of it, the other part is 0.”",
        ell="Show an empty hand: “zero, nothing left.”", tier2="Give 7 cubes: all go in one part. How many in the other?",
        watch="Writing 7 or 14. Response: “The part is already 7, all of it. How many are left?”"),
    _gd(intro="In this problem we make our own bond to 8.", tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": ["?", "?"]}],
        point="★★★ Make your own bond.", tier2="Use 2 colors of counters, then color.", reveals="Can partition 8. Skip if overloaded.",
        steps=["Color 8 squares only.", "Use 2 colors.", "Count each color.", "Write ___ + ___ = 8."], tell="“Color 8 squares, not the whole frame.”",
        ell="Frame: “___ and ___ are a number bond to 8.” Partners compare.", watch="Filling all 10 squares. Response: “The whole is 8. Count your colored squares.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem the whole is 8 and one part is 6.", steps=['The whole is 8. One part is 6.', '6 and ___ make 8.', 'Count on from 6: 7, 8. Write 2.'], tools=[{"k": "partwhole", "whole": 8, "parts": [6, "?"], "answer": 2}],
        point="Find a missing part and write the bond.", reveals="Finds 2: 6 + 2 = 8. Students who write 14 added 8 and 6.",
        ell="Read the question aloud; point to the whole and the part.", tier2="Read aloud; allow counters.",
        watch="Writing 14 (adding the whole and part). Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check Tiny: is 5 + 1 a bond to 5?", steps=['Count the counters: 5 and 1.', '5 + 1 = 6. The whole is 6, not 5.', 'Circle no.'], tools=[{"k": "counters", "n": 6}, {"k": "partwhole", "whole": 6, "parts": [5, 1]}],
        point="Check the whole and justify.", reveals="Says No, 5 + 1 = 6. Students who say Yes need part-whole work with counters.",
        ell="Read aloud; thumbs up or down before they circle.", tier2="Read aloud; let them touch-count the 6 counters.",
        watch="Saying Yes because 5 is in the sentence. Note it for tomorrow."),
]): p["guide"] = g

# ---------- yb01 (24 Nov): spaced 4-box warm-up, student line, pictures beside the sentences
from defs._yb01 import w4, wtrack, wtens, wpics, warrow, big, vis, beside, wcmp
from defs._k_w11 import tower as _tw
L["warm4"], L["warm"] = w4([
    wpics("ball", 8, "balls"),
    dict(q=f'Circle the <b>longer</b> line.{vis(wlines(130, 220))}', a="the bottom line", slide="Circle the longer line.", strand="Length", when="earlier grade"),
    wtrack("Count backwards.", [8, 7, 6, None], 5, strand="Count back", when="last month"),
    dict(wcmp("greater", [4, 7], 7), when="last month"),
])
L["warm_domains"] = ["Counting", "Length", "Count back", "Compare"]
L["student_intro"] = "In this lesson we will split a whole into 2 parts in different ways. The 2 parts are a number bond."
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
# K cap: 2 I Do, 4 We Do, 6 You Do keep the sheet at 4 pages and Extra Practice at 2 pages
_remove(L, "ido", [0])            # dots 2 + 3: the same model as We Do 1 (dots 4 + 5) and You Do 1 (dots 4 + 3)
_remove(L, "youdo", [2, 7])       # bond to 9 on a ten frame (as We Do 2) and color a bond to 8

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


def BC(a, b):
    return [f"Build a tower: {a} red cubes and {b} yellow cubes.", "Snap it at the color change: part, part.", f"Join it again: the whole is {a + b}."]


def BV(a, b):
    return ["Draw a part-whole model.", f"Draw {a} dots in one part and {b} dots in the other.", f"Count all the dots for the whole: {a + b}."]


add_support(L, {
    "prereq": [
        S(["Build a tower of 4 cubes.", "Move each cube aside as you count: 4."], ["Draw 4 squares.", "Tick each one."], "“The last number tells how many: 4.”", [{"k": "objects", "kind": "cube", "n": 4}]),
        S(["Put 5 counters in one part circle and 3 in the other.", "Slide them all into the whole. Count: 8."], BV(5, 3), "“The parts go together to make the whole: 8.”", [PWT("?", 5, 3, answer=8)]),
        S(["Put 3 red and 7 yellow counters on a ten frame.", "Count on from 7: 8, 9, 10."], ["Draw a ten frame: 3 red, 7 yellow.", "Every square is full: 10."], "“3 and 7 fill the frame: 10.”", [{"k": "tenframe", "count": 10}]),
    ],
    "ido": [
        S(BC(3, 1), BV(3, 1), "“3 and 1 are a number bond to 4: the 2 parts make the whole.”", [PWT(4, 3, 1)]),
        S(["Hold 8 cubes in one hand and none in the other.", "Part 8, part 0. Whole 8."], ["Draw 8 dots in one part.", "Draw an empty part. Write 0."], "“Nothing is added, so the whole is still 8.”", [{"k": "tenframe", "count": 8}, PWT(8, 8, 0)]),
    ],
    "wedo": [
        S(["Put a counter on each dot: 4 and 5.", "Push all the counters together. Count: 9."], BV(4, 5), "“4 is a part. 5 is a part. The whole is 9.”", [{"k": "dotcards", "n": 9, "parts": [4, 5]}, PWT(9, 4, 5)]),
        S(["Put 8 red and 1 yellow counter on a ten frame.", "Count the counters, not the squares: 9."], ["Draw the ten frame.", "Cross the empty square. Count the dots: 9."], "“8 and 1 are a number bond to 9. The whole is 9, not 10.”", [{"k": "tenframe", "count": 9}, PWT(9, 8, 1)]),
        S(["Take 4 two-color counters.", "Turn some over. Say the parts.", "Turn them again: a new bond. Still 4."], ["Draw 4 circles.", "Color some red and some yellow.", "Draw 4 more and color them a new way."], "“The counters move between the parts. The whole stays 4.”", [{"k": "counters", "n": 4}, PWT(4, "?", "?")]),
        S(["Build each sentence with 2 colors of cubes.", "Count each tower. Keep the towers of 5."], ["Draw dots for each sentence.", "Ring the ones with 5 dots."], "“A bond to 5 must make 5 in all.”", [{"k": "counters", "n": 5}, PWT(5, "?", "?")]),
    ],
    "youdo": [
        S(["Put a counter on each dot: 4 and 3.", "Push them together. Count: 7."], BV(4, 3), "“4 and 3 are a number bond to 7.”", [{"k": "dotcards", "n": 7, "parts": [4, 3]}, PWT(7, 4, 3)]),
        S(BC(4, 2), BV(4, 2), "“Stop counting red where the color changes: 4 and 2.”", [PWT(6, 4, 2)]),
        S(["Take 6 two-color counters.", "Turn some over. Say the parts.", "Turn them again: a new bond. Still 6."], ["Draw 6 circles.", "Color some red, some yellow.", "Draw 6 more and color them a new way."], "“There are always 6. Only the colors change.”", [{"k": "counters", "n": 6}, PWT(6, "?", "?")]),
        S(["Build each sentence with 2 colors of cubes.", "Keep the towers that have 6 cubes."], ["Draw dots for each sentence.", "Ring the ones with 6 dots. 0 + 6 counts."], "“A bond to 6 makes 6. 0 can be a part.”", [{"k": "tenframe", "count": 6}, PWT(6, "?", "?")]),
        S(["Build each sentence on a ten frame with 2 colors.", "Keep the ones that make 9."], ["Draw dots for each sentence.", "Color the boxes with 9 dots."], "“8 + 2 makes 10, not 9. Only color the 9s.”", [{"k": "tenframe", "count": 9}, PWT(9, "?", "?")]),
        S(["Put 7 cubes in one part circle.", "How many are left for the other part? None: 0."], ["Draw 7 dots in one part.", "Draw an empty part. Write 0."], "“If one part is all of it, the other part is 0.”", [PWT(7, 7, "?", answer=0), {"k": "counters", "n": 7}]),
    ],
    "exit": [
        S(["Put 8 counters in the whole.", "Move 6 to one part.", "Move the rest to the other part: 2."], ["Draw 8 dots.", "Ring 6 dots. Count the rest: 2."], "“6 and 2 make 8.”", [PWT(8, 6, "?", answer=2)]),
        S(["Put 5 red and 1 yellow counter in a line.", "Count all: 6."], ["Draw 5 dots and 1 dot.", "Count all: 6, not 5."], "“5 + 1 is a bond to 6, not 5.”", [{"k": "counters", "n": 6}, PWT(6, 5, 1)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count balls.", ["Touch each ball.", "Say one number for each.", "Write 8."], "The last number we say is how many: 8.",
       "Frame: “There are 8 balls.”", "Put a counter on each ball.", "Counting a ball twice. Response: “Touch each one once.”", [{"k": "objects", "kind": "ball", "n": 8}],
       S(["Put 8 counters on a ten frame.", "Say 5 for the full row, then 6, 7, 8."], ["Draw 8 dots.", "Tick each dot."], "“5 and 3 more is 8.”", [{"k": "tenframe", "count": 8}])),
    WG("In this box we find the longer line.", ["Line up the ends.", "Look at the other ends.", "Circle the line that goes further."], "Same start, so the line that goes further is longer.",
       "Frame: “This line is longer.”", "Lay 2 pencils along the lines.", "Circling the shorter line. Response: “Which goes further?”",
       [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 4}, {"name": "B", "len": 7}]}],
       S(["Lay a short and a long ribbon from one edge.", "Run a finger to each end."], ["Draw the 2 lines from one start mark.", "Ring the line that goes further."], "“Same start. The longer one goes further.”",
         [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 4}, {"name": "B", "len": 7}], "units": True}])),
    WG("In this box we count back.", ["Say 8, 7, 6.", "Say the next number: 5.", "Write 5."], "Counting back is 1 less each time: 6, then 5.",
       "Frame: “8, 7, 6, 5.”", "Point along a number track, going back.", "Writing 7. Response: “Back means smaller.”", [{"k": "numbertrack", "from": 8, "to": 4, "hide": [5]}],
       S(["Build a tower of 8 cubes.", "Take 1 off at a time: 7, 6, 5."], ["Draw the track 8, 7, 6, ___.", "Hop back 1 box: 5."], "“1 less each time.”", [{"k": "objects", "kind": "cube", "n": 8}])),
    WG("In this box we find the greater number.", ["Build 4 cubes and 7 cubes.", "Which tower is taller?", "Circle 7."], "7 is greater than 4: 7 cubes make a taller tower.",
       "Frame: “7 is greater than 4.”", "Build the two cube towers.", "Circling 4. Response: “Which has more cubes?”", [{"k": "compare", "a": 4, "b": 7}],
       S(["Build towers of 4 and 7 cubes.", "Stand them side by side."], ["Draw 4 dots and 7 dots in rows.", "Match them. 7 has more."], "“7 is greater than 4.”", [{"k": "compare", "a": 4, "b": 7}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A bond splits a whole into 2 parts: the part-whole model (the lesson's model) first; the two-colour cube tower snapped
# at the colour change (or the ten frame in 2 colours) second; the two-colour dot card or counters third. "Find 2 ways":
# two-colour counters to flip (a new bond each time) and the part-whole mat (planned partmat). "Circle the bonds": the
# balance shows which sentence makes the whole.
from lessons import set_best, set_support_tools  # noqa: E402
PW = lambda w, a, b, **k: dict({"k": "partwhole", "whole": w, "parts": [a, b]}, **k)
TW = lambda a, b: {"k": "cube", "towers": [a, b]}
TF = lambda a, b: dict({"k": "tenframe", "count": a}, **({"count2": b} if b else {}))
DC = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "dice", "parts": [a, b]}
CT = lambda n: {"k": "counters", "n": n, "rows": n}
PM = lambda w, a, b, **k: dict({"k": "partmat", "whole": w, "parts": [a, b], "start": "whole"}, **k)
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 8, "kind": "ball", "layout": "scatter"}, {"k": "objects", "kind": "ball", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 4}, {"name": "B", "len": 7}]}, {"k": "matchline", "a": 4, "b": 7, "mode": "lengths"}],
        [{"k": "numbertrack", "from": 8, "to": 4, "hide": [5]}, {"k": "cube", "n": 8}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 7, "-1"], [7, 6, "-1"], [6, 5, "-1"]]}],
        [{"k": "compare", "a": 4, "b": 7}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [4, 7]}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 4, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 4}, {"k": "dotcards", "n": 4, "layout": "dice"}],
        [PW("?", 5, 3, answer=8), PM(8, 5, 3, start="parts"), TF(5, 3)],
        [TF(3, 7), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 7], "answer": 10}, PW("?", 3, 7, answer=10)],
    ],
    "ido": [[PW(4, 3, 1), TW(3, 1), DC(3, 1)], [PW(8, 8, 0), TF(8, None), {"k": "fingers", "n": 8}]],
    "wedo": [
        [PW(9, 4, 5), DC(4, 5), TF(4, 5)],
        [PW(9, 8, 1), TF(8, 1), TW(8, 1)],
        [PW(4, "?", "?", answers=[3, 1]), CT(4), PM(4, 3, 1)],
        [PW(5, 1, 4), {"k": "equationbalance", "left": "1 + 4", "right": "5", "show": "cubes"}, CT(5)],
    ],
    "youdo": [
        [PW(7, 4, 3), DC(4, 3), TF(4, 3)],
        [PW(6, 4, 2), TW(4, 2), DC(4, 2)],
        [PW(6, "?", "?", answers=[4, 2]), CT(6), PM(6, 4, 2)],
        [PW(6, 0, 6), TF(5, 1), {"k": "equationbalance", "left": "0 + 6", "right": "6", "show": "cubes"}],
        [PW(9, 2, 7), TF(2, 7), {"k": "equationbalance", "left": "2 + 7", "right": "9", "show": "cubes"}],
        [PW(7, 7, "?", answer=0), TF(7, None), PM(7, 7, 0)],
    ],
    "exit": [
        [PW(8, 6, "?", answer=2), PM(8, 6, 2, hide="part"), TF(6, 2)],
        [{"k": "equationbalance", "left": "5 + 1", "right": "5", "show": "cubes"}, PW(6, 5, 1), TF(5, 1)],
    ],
})
set_support_tools(L, {
    "warm": [
        (TF(8, None), {"k": "dotcards", "n": 8, "layout": "line"}),
        ({"k": "matchline", "a": 4, "b": 7, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 4}, {"name": "B", "len": 7}], "units": True}),
        ({"k": "cube", "n": 8}, {"k": "numbertrack", "from": 8, "to": 4, "hide": [5]}),
        ({"k": "cube", "towers": [4, 7]}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
    ],
    "prereq": [({"k": "cube", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line"}), (PM(8, 5, 3, start="parts"), PW(8, 5, 3)), (TF(3, 7), TF(3, 7))],
    "ido": [(TW(3, 1), PW(4, 3, 1)), (PM(8, 8, 0), PW(8, 8, 0))],
    "wedo": [(PM(9, 4, 5, start="parts"), PW(9, 4, 5)), (TF(8, 1), TF(8, 1)), (CT(4), PM(4, 3, 1)),
             ({"k": "cube", "towers": [1, 4]}, DC(1, 4))],
    "youdo": [(PM(7, 4, 3, start="parts"), PW(7, 4, 3)), (TW(4, 2), PW(6, 4, 2)), (CT(6), PM(6, 3, 3)),
              ({"k": "cube", "towers": [0, 6]}, DC(5, 1)), (TF(2, 7), DC(2, 7)), (PM(7, 7, 0), PW(7, 7, 0))],
    "exit": [(PM(8, 6, 2), {"k": "dotcards", "n": 8, "layout": "line", "parts": [6, 2]}), (TW(5, 1), {"k": "dotcards", "n": 6, "layout": "line", "parts": [5, 1]})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'ball', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the longer line.', at='bottom', correct_when='Points to the bottom line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 4}, {'name': 'B', 'len': 7}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 8, 'to': 4, 'hide': [5]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'compare', 'a': 4, 'b': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'partwhole', 'whole': '?', 'parts': [5, 3], 'answer': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 3, 'count2': 7}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the number sentence.', frame='3 + 1 = ___.', correct_when='Says it (or points while the adult says it): 3 + 1 = 4. Say: 3 and 1 are a number bond to 4', tool={'k': 'partwhole', 'whole': 4, 'parts': [3, 1]}),
        dict(mode='say', prompt='Say the number sentence.', frame='8 + 0 = ___', correct_when='Says it (or points while the adult says it): 8 + 0 = 8', tool={'k': 'partwhole', 'whole': 8, 'parts': [8, 0]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the number sentence.', frame='4 + 5 = ___', correct_when='Says it (or points while the adult says it): 4 + 5 = 9', tool={'k': 'partwhole', 'whole': 9, 'parts': [4, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 8 + 1 = 9', tool={'k': 'partwhole', 'whole': 9, 'parts': [8, 1]}),
        dict(mode='say', prompt='Tell me 2 ways to make 4.', frame='___ and ___ make 4.', correct_when='Says it (or points while the adult says it): Any 2, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4 (also 1 + 3, 0 + 4)', tool={'k': 'partwhole', 'whole': 4, 'parts': ['?', '?'], 'answers': [3, 1]}),
        dict(mode='point', prompt='Point to the bonds to 5.', correct_when='Points to 1 + 4 and 4 + 1', tool={'k': 'partwhole', 'whole': 5, 'parts': [1, 4]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the number sentence.', frame='4 + 3 = ___', correct_when='Says it (or points while the adult says it): 4 + 3 = 7', tool={'k': 'partwhole', 'whole': 7, 'parts': [4, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 4 + 2 = 6', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, 2]}),
        dict(mode='say', prompt='Tell me 2 ways to make 6.', frame='___ and ___ make 6.', correct_when='Says it (or points while the adult says it): Any 2, e.g. 5 + 1, 4 + 2, 3 + 3, 6 + 0', tool={'k': 'partwhole', 'whole': 6, 'parts': ['?', '?'], 'answers': [4, 2]}),
        dict(mode='point', prompt='Point to the bonds to 6.', correct_when='Points to 0 + 6 and 5 + 1', tool={'k': 'partwhole', 'whole': 6, 'parts': [0, 6]}),
        dict(mode='build', prompt='Use counters on the part-whole model to show the bonds to 9.', correct_when='Builds it: 2 + 7, 7 + 2, 0 + 9, 9 + 0', tool={'k': 'partwhole', 'whole': 9, 'parts': [2, 7]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[0, 1], answer=0, correct_when='Shows the 0 card: 0. 7 + 0 = 7', tool={'k': 'partwhole', 'whole': 7, 'parts': [7, '?'], 'answer': 0}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 6 + 2 = 8', tool={'k': 'partwhole', 'whole': 8, 'parts': [6, '?'], 'answer': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 5 + 1 = 6, not 5. A bond to 5 is e.g. 4 + 1', tool={'k': 'partwhole', 'whole': 6, 'parts': [5, 1]}),
    ],
})
