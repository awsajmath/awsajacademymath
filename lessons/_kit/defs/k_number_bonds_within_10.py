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
        dict(q=f'Count them all.<div class="vis">{tf2(3, 7, cell=24)}</div><p class="big">{SBOX}</p>', a="10", slide="3 red and 7 yellow. How many altogether?"),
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
        dict(prompt="Write the number sentence.", svg=tf(8, 0),
             work=add_sent(), a="8 + 0 = 8",
             notes="ASK: 'How many red? How many yellow?' None. SAY: 'Nothing in one part. 0 is a part too. 8 plus 0 is equal to 8.' 8 and 0 are a bond to 8."),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), length (last term), count backwards (last month), number line to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a set: 4 cubes.</li><li>Read a part-whole model: 5 + 3 = 8.</li><li>Add 3 + 7 = 10.</li></ul>
<div class="dnm"><b>Gate:</b> if the part-whole model is not secure, stay there. Run the TA pre-teach: 7 counters, all one color, turn some over, “3 plus 4 is equal to 7”, then “How else could we make 7?”</div>""",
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
    tier2="Touch each ball once; lay a pencil along each line; count backwards on a number track; count in 10s along the line.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the cubes.", steps=['Touch each cube once.', 'Say the numbers: 1, 2, 3, 4.', 'Write 4.'], tools=[{"k": "counters", "n": 4}],
        point="Count a set once; the last number is how many.", say="“Touch and count. How many cubes?”", watch="Counting a cube twice. Response: “Touch each cube once as you count.”",
        ell="Teach “touch and count”: touch each cube as you say a number. Frame: “There are ___ cubes.”", tier2="Give a real tower of 4 cubes; move each cube aside as they count it."),
    _gd(intro="In this problem the parts are 5 and 3. We find the whole.", steps=['Point to the parts: 5 and 3.', 'Count on from 5: 6, 7, 8.', 'Write 8.'], tools=[{"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
        point="Read a part-whole model as a number sentence.", say="“The parts are 5 and 3. What is the whole?”", stuck="Gate: if the model is not secure, run the TA pre-teach first.",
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
    _gd(intro="In this problem one part is 0.", steps=['Count the red: 8.', 'Count the yellow: 0.', 'Write 8 + 0 = 8.'], tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [8, 0]}],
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
        point="See 2 parts in a dot picture.", tier2="Put a counter on each dot.", steps="1. Count the dots in the first box: 4. 2. Count the dots in the second box: 3. 3. Count them all: 7. 4. Write 4 + 3 = 7.",
        tell="“Count each box. Then count all the dots for the whole.”", ell="Trace each box with a finger. Frame: “4 is a part. 3 is a part. The whole is 7.”",
        watch="Writing 4 + 3 = 4 or 3. Response: “The whole is all the dots. Count them all.”"),
    _gd(intro="In this problem we read a cube tower: 4 red, 2 yellow.", tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}, {"k": "counters", "n": 6}],
        point="Read a bond from a cube tower.", watch="Counting the yellow as part of the red. Response: “Count the red only. Stop at the first yellow.”", steps="1. Count the red cubes: 4. 2. Count the yellow cubes: 2. 3. Count the whole tower: 6. 4. Write 4 + 2 = 6.",
        tell="“Stop counting red where the color changes.”", ell="Point to red, then yellow. Frame: “4 and 2 are a number bond to 6.”", tier2="Build the same tower with real cubes and snap it at the color change."),
    _gd(intro="In this problem we find a bond to 9 in a ten frame.", tools=[{"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 9, "parts": [6, 3]}],
        point="Read a bond to 9 from a ten frame.", watch="Writing 10 as the whole. Response: “Count the counters, not the squares. Is it 10?”", steps="1. Count the red: 6. 2. Count the yellow: 3. 3. One square is empty, so the whole is 9. 4. Write 6 + 3 = 9.",
        tell="“Look for the empty square. The whole is not 10.”", ell="Point to the empty square: “empty.” Frame: “6 and 3 are a number bond to 9.”", tier2="Touch-count every counter, not the squares."),
    _gd(intro="In this problem we find 2 ways to make 6.", tools=[{"k": "counters", "n": 6}, {"k": "partwhole", "whole": 6, "parts": ["?", "?"]}],
        point="★★ Find 2 ways to make 6.", tier2="Use 6 double-sided counters: turn some over.", watch="Changing the whole. Response: “The whole stays the same. Only the parts change.”",
        steps="1. Color some counters red. 2. Color the rest yellow. 3. Write the bond. 4. Do it a different way.", tell="“There are always 6 counters. Only the colors change.”",
        ell="Frame: “___ and ___ are a number bond to 6.” Partners share their 2 ways."),
    _gd(intro="In this problem we find the bonds to 6.", tools=[{"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        point="★★ Circle the bonds to 6.", watch="Missing 0 + 6. Response: “0 is a part. 0 and 6: is the whole 6?”", ell="Read each sentence aloud first.",
        steps="1. Read a sentence. 2. Work out the whole. 3. Is it 6? Circle it. 4. Do the next one.", tell="“Check every one. 0 can be a part.”",
        tier2="Build each sentence with 6 counters on a ten frame; circle the ones that use all 6 exactly."),
    _gd(intro="In this problem we find the bonds to 9.", tools=[{"k": "tenframe", "count": 9}, {"k": "counters", "n": 9}],
        point="★★ Color the bonds to 9.", tier2="Build each with counters on a ten frame.", reveals="Checks each against the whole 9.",
        steps="1. Read a sentence. 2. Count on to find the whole. 3. Is it 9? Color it. 4. Check all 6.", tell="“Some make 10 or 8. Only color the ones that make 9.”",
        ell="Read each sentence aloud with students. Frame: “2 and 7 make 9. Yes.”", watch="Coloring 8 + 2 (makes 10). Response: “Count on from 8: 9, 10. Is it 9?”"),
    _gd(intro="In this problem the whole is 7 and one part is 7.", tools=[{"k": "partwhole", "whole": 7, "parts": [7, "?"], "answer": 0}, {"k": "counters", "n": 7}],
        point="★★★ 0 can be a part.", student="“7 and 0 are a number bond to 7.”", reveals="Knows 0 is a part. Skip if overloaded.",
        steps="1. The whole is 7. 2. One part is already 7. 3. Nothing is left, so the other part is 0. 4. Write 7 + 0 = 7.", tell="“If one part is all of it, the other part is 0.”",
        ell="Show an empty hand: “zero, nothing left.”", tier2="Give 7 cubes: all go in one part. How many in the other?",
        watch="Writing 7 or 14. Response: “The part is already 7, all of it. How many are left?”"),
    _gd(intro="In this problem we make our own bond to 8.", tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": ["?", "?"]}],
        point="★★★ Make your own bond.", tier2="Use 2 colors of counters, then color.", reveals="Can partition 8. Skip if overloaded.",
        steps="1. Color 8 squares only. 2. Use 2 colors. 3. Count each color. 4. Write ___ + ___ = 8.", tell="“Color 8 squares, not the whole frame.”",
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
from defs._yb01 import w4, wtrack, wtens, wpics, warrow, big, vis, beside
from defs._k_w11 import tower as _tw
L["warm4"], L["warm"] = w4([
    wpics("ball", 8, "balls"),
    dict(q=f'Circle the <b>longer</b> line.{vis(wlines(130, 220))}', a="the bottom line", slide="Circle the longer line.", strand="Length", when="last term"),
    wtrack("Count backwards.", [18, 17, 16, None], 15),
    warrow(50),
])
L["warm_domains"] = ["Counting", "Length", "Count backwards", "Number line"]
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
