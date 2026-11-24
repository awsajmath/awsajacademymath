"""Kindergarten · Number bonds within 10.
Sources: WRM Y1 Autumn Block 2 Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: grouped dot patterns, cube towers,
two-colour ten frames, counter rows and part-whole models, big and uncluttered for SPED/ELL Kindergarten students."""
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
        dict(q=f'How many cubes?<div class="vis">{tower(4, 0, s=34)}</div><p class="big">{SBOX}</p>', a="4", slide="How many cubes?"),
        dict(q=f'Write a sentence.<div class="vis">{svg.part_whole(None, [5, 3], r=24)}</div><p class="big">5 + 3 = {SBOX}</p>', a="8", slide="The parts are 5 and 3. 5 + 3 = ___"),
        dict(q=f'Complete.<div class="vis">{bar(None, 3, 7, w=200, h=40)}</div><p class="big">3 + 7 = {SBOX}</p>', a="10", slide="Bar model: 3 + 7 = ___"),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("number bond", "2 parts that make the whole")],
        svg=svg.side_by_side(tower(3, 1, s=64, c2=YEL), pw(4, [3, 1], r=52, fs=44), gap=60),
        rule="Split the whole into 2 parts. The 2 parts are a number bond. A whole can split in different ways.",
        stem="___ and ___ are a number bond to ___.",
    ),
    ido=[
        dict(prompt="What numbers can you see?", svg=dots_split(2, 3),
             work=add_sent(), a="2 + 3 = 5",
             notes="DO: Point to the first box: '2.' Point to the second box: '3.' SAY: '2 is a part. 3 is a part. The whole is 5. 2 plus 3 is equal to 5.' Then ask: 'Can you see 5 another way?' (4 and 1). The whole stays 5."),
        dict(prompt="3 red. 1 yellow.", svg=tower(3, 1, s=60, c2=YEL),
             work=add_sent() + bond(4), a="3 + 1 = 4. 3 and 1 are a number bond to 4",
             notes="DO: Build a tower: 3 red cubes, 1 yellow cube. SAY: '3 plus 1 is equal to 4. 3 and 1 are a number bond to 4.' Number bond means the 2 parts that make the whole."),
        dict(prompt="8 red. 0 yellow.", svg=tf(8, 0),
             work=add_sent(), a="8 + 0 = 8",
             notes="ASK: 'How many red? How many yellow?' None. SAY: 'Nothing in one part. 0 is a part too. 8 plus 0 is equal to 8.' 8 and 0 are a bond to 8."),
    ],
    wedo=[
        dict(prompt="What numbers can you see?", svg=dots_split(4, 5),
             work=add_sent(), a="4 + 5 = 9",
             notes="ASK: 'How many in this box? How many in that box? What is the whole?' Partners say: '4 is a part. 5 is a part. The whole is 9.' Accept 5 + 4 = 9 too."),
        dict(prompt="What bond to 9 can you see?", svg=tf(8, 1),
             work=add_sent(), a="8 + 1 = 9",
             notes="ASK: 'How many red? How many yellow?' SAY: '8 and 1 are a number bond to 9.' Point to the empty square: 'Is the whole 10? No, the whole is 9.'"),
        dict(prompt="Find 3 ways to make 4.", svg=crow(0, 0, 4, write=True),
             work=two_sents(4, 3), a="Any 3, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4 (also 1 + 3, 0 + 4)",
             notes="DO: Use 4 double-sided counters. Turn some over. ASK: 'How many red? How many yellow?' Write it. 'How else could you make 4?' Keep the whole 4. Remember 0."),
        dict(prompt="Circle the bonds to 5.", svg=sums_grid(["1 + 4", "3 + 3", "4 + 1", "4 + 2"], cols=2),
             work='', a="1 + 4 and 4 + 1",
             notes="ASK for each: 'Is the whole 5?' Build it with counters if unsure. 3 + 3 is 6, 4 + 2 is 6: not bonds to 5. 1 + 4 and 4 + 1 are both bonds to 5: the parts swap."),
    ],
    youdo=[
        dict(stars=1, prompt="What numbers can you see?", svg=dots_split(4, 3),
             work=add_sent(), a="4 + 3 = 7"),
        dict(stars=1, prompt="What bond can you see?", svg=tower(4, 2, s=50, c2=YEL),
             work=add_sent(), a="4 + 2 = 6"),
        dict(stars=1, prompt="What bond to 9 can you see?", svg=tf(6, 3),
             work=add_sent(), a="6 + 3 = 9"),
        dict(stars=2, prompt="Find 2 ways to make 6.", svg=crow(0, 0, 6, write=True),
             work=two_sents(6), a="Any 2, e.g. 5 + 1, 4 + 2, 3 + 3, 6 + 0"),
        dict(stars=2, prompt="Circle the bonds to 6.", svg=sums_grid(["0 + 6", "3 + 4", "5 + 1", "2 + 2"], cols=2),
             work='', a="0 + 6 and 5 + 1"),
        dict(stars=2, prompt="Colour the bonds to 9.", svg=sums_grid(["2 + 7", "8 + 2", "7 + 2", "0 + 9", "6 + 2", "9 + 0"], cols=2),
             work='', a="2 + 7, 7 + 2, 0 + 9, 9 + 0"),
        dict(stars=3, prompt="The whole is 7. One part is 7. Find the other part.", svg=pw(7, [7, None]),
             work=add_sent(7, None, 7), a="0. 7 + 0 = 7"),
        dict(stars=3, prompt="Make your own bond to 8. Colour.", svg=tf(0),
             work=add_sent(None, None, 8), a="Any bond to 8, e.g. 5 + 3, 6 + 2, 4 + 4"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 8. One part is 6. Find the other part.", svg=pw(8, [6, None]),
             work=add_sent(6, None, 8), a="2. 6 + 2 = 8"),
        dict(wide=True, prompt="Tiny says 5 + 1 is a bond to 5. Is Tiny right?", svg=crow(5, 1, split=True),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: order, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a set: 4 cubes.</li><li>Read a part-whole model: 5 + 3 = 8.</li><li>Read a bar model: 3 + 7 = 10 (the fact family flashback).</li></ul>
<div class="dnm"><b>Gate:</b> if the part-whole model is not secure, stay there. Run the TA pre-teach: 7 counters, all one colour, turn some over, “3 plus 4 is equal to 7”, then “How else could we make 7?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>number bond</b> = 2 parts that make the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What could the parts be?”</li><li>“3 and 1 are a number bond to 4.”</li><li>“How else could you make this whole?”</li></ul>
<h4>Routine</h4><p>See it, touch each part, say the stem, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>“What numbers can you see?” Find 2 parts in a dot picture.</li><li>Name the parts and the whole.</li><li>Write ___ + ___ = ___.</li><li>Name it: “3 and 1 are a number bond to 4.”</li><li>Show 0 as a part: 8 + 0 = 8.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts all from 1 to find the whole:</b> “Start at 3: 4, 5.” Spot the small part at a glance.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a part, the other part, the whole. Partner B says “___ and ___ are a number bond to ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Finds one bond and stops:</b> “How else could you make it?” Work in order from 0.</li><li><b>Forgets 0:</b> “All red: 4 and 0.”</li></ul>
<h4>If stuck</h4><p>Use 4 double-sided counters: turn some over each time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters, ten frames and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: see 2 parts, write the bond, find more than one way. Leave the colouring grid and the ★★★ questions until bonds to 6 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Whole 8, one part 6: the other part is 2, 6 + 2 = 8. Shows: finds a missing part and writes the bond.</li><li>Tiny: 5 + 1 is a bond to 5? No, 5 + 1 = 6. Shows: checks the whole and explains.</li></ul>
<h4>Show call</h4><p>Show a part-whole model with whole 5: “Have we found all the bonds to 5? How do you know?” (0 + 5, 1 + 4, 2 + 3, 3 + 2, 4 + 1, 5 + 0)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a part. ___ is a part. The whole is ___.” “___ and ___ are a number bond to ___.”</p><h4>Support</h4><p>Double-sided counters, ten frames and cubes on the tables. Students can put counters on the printed circles.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: point along a 0 to 20 number track for order; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Count a set once; the last number is how many.", say="“Touch and count. How many cubes?”", watch="Counting a cube twice. Response: “Touch each cube once as you count.”",
        ell="Teach “touch and count”: touch each cube as you say a number. Frame: “There are ___ cubes.”", tier2="Give a real tower of 4 cubes; move each cube aside as they count it."),
    _gd(point="Read a part-whole model as a number sentence.", say="“The parts are 5 and 3. What is the whole?”", stuck="Gate: if the model is not secure, run the TA pre-teach first.",
        ell="Point: top circle “whole”, bottom circles “parts”. Students read “5 plus 3 is equal to 8” chorally.", tier2="Put 5 and 3 counters in the part circles, slide them into the whole and count.",
        watch="Writing 2 (taking away). Response: “The parts go together. 5 and 3 together is?”"),
    _gd(point="Read a bar model: whole on top, parts below.", say="“3 plus 7 is equal to?”", tier2="Count on from 7.",
        ell="Run your finger along the long bar: “whole.” Tap each short bar: “part, part.”", watch="Writing 4 (the difference). Response: “Plus means put together. Count on from 7: 8, 9, 10.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="2 parts that make a whole are a number bond. A whole splits in different ways.",
                       ell="Pre-teach 3 words: part, whole, number bond. Break a cube tower into 2 parts: “part, part.” Join it: “whole.”",
                       student="“___ and ___ are a number bond to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: 4 counters all one colour, turn some over. Name the 2 parts each time.")
for p, g in zip(L["ido"], [
    _gd(point="See a whole as 2 parts in a picture.", say="“What numbers can you see?”", student="“2 is a part. 3 is a part. The whole is 5.”", ell="Trace round each box with a finger, say the number.",
        tier2="Students put a counter on each dot, then push all 5 counters together.", watch="Counting all 5 and not naming the parts. Response: “Yes, 5 is the whole. What are the 2 parts?”"),
    _gd(point="Name the pair of parts: a number bond.", say="“3 and 1 are a number bond to 4.”", student="“3 and 1 are a number bond to 4.”", tier2="Build the tower with real cubes and snap it into 2 parts.",
        ell="Snap the tower apart as you say “part, part”, join it as you say “whole”. Students copy the gesture.", watch="Saying “3 and 1 are a number bond to 3”. Response: “The bond is to the whole. How many cubes in the whole tower?”"),
    _gd(point="0 can be a part.", say="“Nothing in one part. 8 plus 0 is equal to 8.”", watch="Saying 8 + 0 is not a bond. Response: “0 is a part too. 8 and 0 make 8.”",
        ell="Show an empty hand: “zero, nothing.” Frame: “8 and 0 are a number bond to 8.”", tier2="Hold 8 cubes in one hand and nothing in the other: “Part 8, part 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="See 2 parts in a dot picture.", say="“How many in each box? What is the whole?”", ell="Partners say the stem together, then one alone.", watch="Counting all 9 from 1: “Start at 5: 6, 7, 8, 9.”",
        tier2="Cover one box with a card, count the other, then uncover."),
    _gd(point="Read a bond from a ten frame.", say="“How many red? How many yellow?”", watch="Thinking every ten frame is 10: count the counters.",
        ell="Point to the empty square: “empty.” Frame: “8 and 1 are a number bond to 9.”", tier2="Forced choice: “Is the whole 9 or 10?” Touch-count to check."),
    _gd(point="Find more than one bond for the same whole.", say="“How else could you make 4?”", tier2="Use 4 double-sided counters.", watch="Stopping after one bond. Response: “That is one way. Split it a different way.”",
        reveals="Finds 3 different bonds to 4.", ell="Teach “another way”: turn over a counter and say it. Frame: “Another way is ___ and ___.”"),
    _gd(point="Check the whole: is it 5?", say="“Is the whole 5? Build it.”", watch="Circling 4 + 2 because it starts with 4. Response: “Count on from 4: 5, 6. Is the whole 5?”", reveals="Checks each sentence against the whole.",
        ell="Read each sentence aloud; students thumbs up for 5, thumbs down for not 5.", tier2="Build each sentence with 2 colours of cubes and count the tower."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="See 2 parts in a dot picture.", tier2="Put a counter on each dot.", steps="1. Count the dots in the first box: 4. 2. Count the dots in the second box: 3. 3. Count them all: 7. 4. Write 4 + 3 = 7.",
        tell="“Count each box. Then count all the dots for the whole.”", ell="Trace each box with a finger. Frame: “4 is a part. 3 is a part. The whole is 7.”",
        watch="Writing 4 + 3 = 4 or 3. Response: “The whole is all the dots. Count them all.”"),
    _gd(point="Read a bond from a cube tower.", watch="Counting the yellow as part of the red. Response: “Count the red only. Stop at the first yellow.”", steps="1. Count the red cubes: 4. 2. Count the yellow cubes: 2. 3. Count the whole tower: 6. 4. Write 4 + 2 = 6.",
        tell="“Stop counting red where the colour changes.”", ell="Point to red, then yellow. Frame: “4 and 2 are a number bond to 6.”", tier2="Build the same tower with real cubes and snap it at the colour change."),
    _gd(point="Read a bond to 9 from a ten frame.", watch="Writing 10 as the whole. Response: “Count the counters, not the squares. Is it 10?”", steps="1. Count the red: 6. 2. Count the yellow: 3. 3. One square is empty, so the whole is 9. 4. Write 6 + 3 = 9.",
        tell="“Look for the empty square. The whole is not 10.”", ell="Point to the empty square: “empty.” Frame: “6 and 3 are a number bond to 9.”", tier2="Touch-count every counter, not the squares."),
    _gd(point="★★ Find 2 ways to make 6.", tier2="Use 6 double-sided counters: turn some over.", watch="Changing the whole. Response: “The whole stays the same. Only the parts change.”",
        steps="1. Colour some counters red. 2. Colour the rest yellow. 3. Write the bond. 4. Do it a different way.", tell="“There are always 6 counters. Only the colours change.”",
        ell="Frame: “___ and ___ are a number bond to 6.” Partners share their 2 ways."),
    _gd(point="★★ Circle the bonds to 6.", watch="Missing 0 + 6. Response: “0 is a part. 0 and 6: is the whole 6?”", ell="Read each sentence aloud first.",
        steps="1. Read a sentence. 2. Work out the whole. 3. Is it 6? Circle it. 4. Do the next one.", tell="“Check every one. 0 can be a part.”",
        tier2="Build each sentence with 6 counters on a ten frame; circle the ones that use all 6 exactly."),
    _gd(point="★★ Colour the bonds to 9.", tier2="Build each with counters on a ten frame.", reveals="Checks each against the whole 9.",
        steps="1. Read a sentence. 2. Count on to find the whole. 3. Is it 9? Colour it. 4. Check all 6.", tell="“Some make 10 or 8. Only colour the ones that make 9.”",
        ell="Read each sentence aloud with students. Frame: “2 and 7 make 9. Yes.”", watch="Colouring 8 + 2 (makes 10). Response: “Count on from 8: 9, 10. Is it 9?”"),
    _gd(point="★★★ 0 can be a part.", student="“7 and 0 are a number bond to 7.”", reveals="Knows 0 is a part. Skip if overloaded.",
        steps="1. The whole is 7. 2. One part is already 7. 3. Nothing is left, so the other part is 0. 4. Write 7 + 0 = 7.", tell="“If one part is all of it, the other part is 0.”",
        ell="Show an empty hand: “zero, nothing left.”", tier2="Give 7 cubes: all go in one part. How many in the other?",
        watch="Writing 7 or 14. Response: “The part is already 7, all of it. How many are left?”"),
    _gd(point="★★★ Make your own bond.", tier2="Use 2 colours of counters, then colour.", reveals="Can partition 8. Skip if overloaded.",
        steps="1. Colour 8 squares only. 2. Use 2 colours. 3. Count each colour. 4. Write ___ + ___ = 8.", tell="“Colour 8 squares, not the whole frame.”",
        ell="Frame: “___ and ___ are a number bond to 8.” Partners compare.", watch="Filling all 10 squares. Response: “The whole is 8. Count your coloured squares.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find a missing part and write the bond.", reveals="Finds 2: 6 + 2 = 8. Students who write 14 added 8 and 6.",
        ell="Read the question aloud; point to the whole and the part.", tier2="Read aloud; allow counters.",
        watch="Writing 14 (adding the whole and part). Note it; do not correct during the exit ticket."),
    _gd(point="Check the whole and justify.", reveals="Says No, 5 + 1 = 6. Students who say Yes need part-whole work with counters.",
        ell="Read aloud; thumbs up or down before they circle.", tier2="Read aloud; let them touch-count the 6 counters.",
        watch="Saying Yes because 5 is in the sentence. Note it for tomorrow."),
]): p["guide"] = g
