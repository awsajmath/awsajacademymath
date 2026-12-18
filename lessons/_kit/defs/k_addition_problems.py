"""Kindergarten · Addition problems.
Sources: WRM Y1 Autumn Block 2 Step 10 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: story bands with simple pictures,
two-color ten frames, a bead string and a 0 to 10 number line, big and uncluttered for SPED/ELL Kindergarten."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import BOX, SBOX, choices, _gd
from defs._yb09 import add_intros, add_tools, labels_only
from defs._w07_k import objs
from defs._g2_numberline import nl as _nl


def nl_k(a, b, miss):
    return _nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v != miss], boxes=(miss,), W=300, fs=26)

from defs._k_addition import group, triangle_big
from defs.k_number_bonds_to_10 import square
from defs._k_w13 import (vstack, who_has, many, tf3, tf2, nline, crow, add_sent, total, miss, TF,
                         RED, YEL, BLU, GRN, PNK)


def st(word):
    """___ + ___ = ___ word, on one line."""
    return f'<p class="frame">{BOX} + {BOX} = {BOX} {word}</p>'


def story(*rows, **k):
    """the story band: its rounded boxes are labels, not write-in cells."""
    return labels_only(who_has(list(rows), **k))


L = dict(
    id="K_Addition_problems", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "numberline", "cube"],
    grade="Kindergarten",
    title="Addition problems",
    ican="I can solve a story by adding the parts.",
    ccss="K.OA.A.2",
    wrm="WRM Year 1 · Autumn Block 2 · Step 10",
    warm_domains=["Compare", "Words", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([8, 5])}', a="8", slide="Which is bigger: 8 or 5?"),
             high=dict(q=f'Circle the <b>smallest</b> number.{choices([12, 20, 15])}', a="12", slide="Which is smallest: 12, 20 or 15?")),
        dict(low=dict(q=f'Circle the number <b>ten</b>.{choices([1, 10, 7])}', a="10", slide="Which number is ten: 1, 10 or 7?"),
             high=dict(q=f'Circle the number <b>eleven</b>.{choices([7, 17, 11])}', a="11", slide="Which number is eleven: 7, 17 or 11?")),
        dict(low=dict(q=f'Circle the <b>big</b> triangle.<div class="vis">{wshapes("tri", "tri_s", "circle")}</div>', a="the big triangle (1st shape)", slide="Circle the big triangle."),
             high=dict(q=f'Circle the <b>2</b> squares.<div class="vis">{wshapes("square", "tri", "square_s")}</div>', a="the 1st and 3rd shapes", slide="Circle the 2 squares.")),
        dict(low=dict(q=f'Circle the <b>longer</b> pencil.<div class="vis">{wpencils(120, 180)}</div>', a="the bottom pencil", slide="Circle the longer pencil."),
             high=dict(q=f'Circle the <b>shortest</b> tower.<div class="vis">{wtowers(3, 5, 2)}</div>', a="the 3rd tower", slide="Circle the shortest tower.")),
    ],
    prereq=[
        dict(q=f'<p class="big">3 + {SBOX} = 5</p>', a="2", slide="3 plus what is equal to 5?", calc=False),
        dict(q=f'How many <b>in all</b>?<div class="vis">{crow(4, 3, 0, r=13, gap=30)}</div><p class="big">{SBOX}</p>', a="7", slide="4 red and 3 yellow. How many in all?"),
        dict(q=f'<p class="big">7 + 2 = {SBOX}</p>', a="9", slide="7 + 2 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("in all", "all of them put together"), ("in total", "in all"), ("now", "after more come")],
        svg=svg.side_by_side(story(("Khadija", many("star", 2, RED)), ("Rashid", many("star", 4, YEL)), write=False),
                             tf3(2, 4, cell=64, write=False), gap=40),
        rule="Find the 2 parts. Put them together.",
        stem="___ and ___ more is ___ in all.",
    ),
    ido=[
        dict(wide=True, prompt="Khadija has 2 stickers. Rashid has 4. How many in all?",
             svg=labels_only(tf3(2, 4, cell=44)),
             work=st("stickers"), a="2 + 4 = 6. 6 stickers in all",
             notes="READ the story twice. ASK: 'What is happening?' Point: Khadija's 2 stickers are red on the ten frame, Rashid's 4 are yellow. "
                   "SAY: '2 and 4 more make 6.' Write 2 + 4 = 6. Say: '2 plus 4 is equal to 6. There are 6 stickers in all.'"),
        dict(wide=True, prompt="Mo has 4 cookies. Mo gets 3 more. How many in total?",
             svg=labels_only(nline(start=4, jumps=[(3, RED)], circles=(4, 7))),
             work=st("cookies"), a="4 + 3 = 7. 7 cookies in total",
             notes="DO: Put your finger on 4. Jump 1, 2, 3. Land on 7. SAY: 'Start at 4. 3 more. I land on 7.' "
                   "Write 4 + 3 = 7. 'In total' means in all: we add. Then show the same story on a bead string: 4 red, 3 yellow."),
    ],
    wedo=[
        dict(wide=True, prompt="Amal has 3 cats. Bilal has 2 cats. How many cats in total?",
             svg=story(("Amal", many("cat", 3)), ("Bilal", many("cat", 2, "#c98b4a"))),
             work=st("cats"), a="3 + 2 = 5. 5 cats in total",
             notes="Partners: A puts red counters for Amal's cats, B puts yellow counters for Bilal's cats on a ten frame. "
                   "ASK: 'How many in total?' Students count the frame, then say '3 plus 2 is equal to 5.'"),
        dict(wide=True, prompt="Mo has 2 red and 3 yellow candies. Rashid has 4 blue. How many in total?",
             svg=labels_only(tf3(2, 3, 4, cell=40)),
             work=f'<p class="frame">2 + 3 = {SBOX}</p><p class="frame">{SBOX} + 4 = {SBOX}</p>', a="2 + 3 = 5. Then 5 + 4 = 9. 9 candies",
             notes="2 STEPS. ASK: 'How many does Mo have?' 2 + 3 = 5. 'Now add Rashid's candies.' 5 + 4 = 9. "
                   "Point to the red, yellow and blue counters. If a student stops at 5: 'That was one part. Now add the next part.'"),
        dict(wide=True, prompt="Dawood has 7 pens. Khawla has 3 pens. How many pens in all?",
             svg=story(("Dawood", many("pen", 7)), ("Khawla", many("pen", 3, GRN)), s=40, per=7),
             work=st("pens"), a="7 + 3 = 10. 10 pens. 7 and 3 is a bond to 10",
             notes="ASK: 'Do we need to count them all? Which number bond helps?' Faisal says: 'I used my number bonds.' "
                   "7 and 3 is a bond to 10, so 7 + 3 = 10. Students say: 'The bond to 10 for 7 is 3, so I did not count.'"),
        dict(wide=True, prompt="Khadija needs 9 stickers. Khadija has 5, then gets 2. How many more?",
             svg=nline(start=5, jumps=[(2, RED)], circles=(5, 9)),
             work=f'<p class="frame">5 + 2 = {SBOX}</p><p class="frame">7 + {SBOX} = 9</p>', a="5 + 2 = 7. 7 + 2 = 9. Khadija needs 2 more stickers",
             notes="FIRST: 5 + 2 = 7 (the red jumps). ASK: 'Khadija needs 9. Khadija has 7. How many more jumps to 9?' "
                   "Students draw the jumps: 8, 9. 2 more. Write 7 + 2 = 9."),
    ],
    youdo=[
        dict(stars=1, prompt="How many candies in total?",
             svg=story(("Majid", many("sweet", 6, BLU)), ("Joud", many("sweet", 4, PNK)), s=40, per=6),
             work=st("sweets"), a="6 + 4 = 10. 10 candies"),
        dict(stars=1, prompt="Rashid has 6 marbles in one hand and 1 in the other. How many in total?",
             svg=story(("Hand", many("marble", 6)), ("Hand", many("marble", 1, GRN)), per=6),
             work=st("marbles"), a="6 + 1 = 7. 7 marbles"),
        dict(stars=1, prompt="Saad has 3 stickers. Saad gets 4 more. How many now?",
             svg=story(("Saad", many("star", 3, YEL)), ("Then", many("star", 4, RED), "+")),
             work=st("stickers"), a="3 + 4 = 7. 7 stickers now"),
        dict(stars=2, prompt="How many pets in all?",
             svg=story(("Amal", many("cat", 2) + many("dog", 2)), ("Bilal", many("cat", 1) + many("dog", 3))),
             work=f'<p class="frame">{SBOX} + {SBOX} = {BOX} pets</p>', a="Amal 4, Bilal 4. 4 + 4 = 8 pets"),
        dict(stars=2, prompt="Dawood has 2 pens. Khawla has 3 more than Dawood. How many in total?",
             svg=story(("Dawood", many("pen", 2)), ("Khawla", "?")),
             work=f'<p class="frame">Khawla has {SBOX}</p><p class="frame">{SBOX} + {SBOX} = {BOX}</p>', a="Khawla has 5. 2 + 5 = 7 pens in total"),
        dict(stars=2, prompt="Joud scores 7 points, then 2 points. How many in total?",
             svg=nline(write=True),
             work=st("points"), a="7 + 2 = 9. 9 points"),
        dict(stars=3, prompt="Khadija needs 10 points. Khadija has 6, then gets 3. How many more?",
             svg=labels_only(tf3(6, 3)),
             work=f'<p class="frame">6 + 3 = {SBOX}</p><p class="frame">9 + {SBOX} = 10</p>', a="6 + 3 = 9. 9 + 1 = 10. 1 more point"),
        dict(stars=3, prompt="Ahmed and Mo both have 8 candies. True or false?",
             svg=story(("Ahmed", many("sweet", 2, PNK) + many("sweet", 6, BLU)), ("Mo", many("sweet", 7, PNK) + many("sweet", 1, BLU)), s=36, per=8),
             work=TF, a="True. 2 + 6 = 8 and 7 + 1 = 8"),
    ],
    exit=[
        dict(wide=True, prompt="Dawood has 5 stickers. Fatima has 3 stickers. How many in total?",
             svg=story(("Dawood", many("star", 5, YEL)), ("Fatima", many("star", 3, RED)), s=30),
             work=st("stickers"), a="5 + 3 = 8. 8 stickers"),
        dict(wide=True, prompt="6 children are on a bus. Then 2 more get on. How many now?",
             svg=story(("Bus", many("child", 6)), ("Then", many("child", 2, RED), "+"), per=6),
             work=st("children"), a="6 + 2 = 8. 8 children now"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 10 · Addition problems"
L["guide_url"] = "https://drive.google.com/file/d/1oruwkMrZT80MQSrzxFAMQMrwteiIZ_VY/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A story problem becomes an addition: find the parts and put them together. “First there are ___, then ___ more, so there are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> read the story, find the parts, add, write ___ + ___ = ___. Always finish with the number sentence. Use a number bond where you can, not counting from 1.</div>
<h4>Key model</h4><p>Ten frame with two-color counters (first part red, added part yellow). Also the bead string and the 0 to 10 number line.</p>
<h4>Avoid</h4><p>Only reading the numbers and grabbing them. Skipping “What is the addition sentence?” Keep all sums within 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count (fluency), shape (last term), number line to 100 (last week), 1 less (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number bonds within 10: 3 + ___ = 5.</li><li>Add two parts: 4 and 3 more is 7.</li><li>Add on a number line: 7 + 2 = 9.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 10 are shaky, run the instructional assistant pre-teach first (make the bond inside 3 + ___ = 5), so students add by using bonds, not only counting.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>in all</b> = all of them put together</li><li><b>in total</b> = in all</li><li><b>now</b> = after more come</li></ul>
<h4>Teacher words</h4><ul><li>“What is happening in the story? Tell me in your words.”</li><li>“How many are there? How many more are added?”</li><li>“How many in total? What is the addition sentence?”</li><li>“How can you use a number bond to help you?”</li></ul>
<h4>Routine</h4><p>Read it, model it, say the sentence, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the story. Say it in your own words.</li><li>Find the parts: how many first? how many more?</li><li>“In all, in total, now” mean add.</li><li>Model it: ten frame, bead string, number line.</li><li>Say the stem, then write ___ + ___ = ___.</li></ol>
<h4>Watch for</h4><ul><li><b>Cannot get started:</b> act it out. “What do we start with? What is added?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the first part, partner B finds the part that is added. Together: “___ plus ___ is equal to ___.”</p>
<h4>Watch for</h4><ul><li><b>Two steps, stops at the first sum:</b> “That was one part. Now add the next part.”</li><li><b>Always counts from 1:</b> “Which bond helps? 7 and 3, you know that.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers on the ten frame first, then come back to the story.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, two-color counters and number lines on the tables. Read each story aloud, in short parts.</p>
<h4>Skip if overloaded</h4><p>Protect: read, model and write one-step additions with the stem. Leave the two-step, “how many more” and ★★★ questions until one-step is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Dawood has 5 stickers, Fatima has 3: 5 + 3 = 8. Shows: turns a story into a number sentence.</li><li>6 on a bus, 2 more get on: 6 + 2 = 8. Shows: adds “now” and can use a bond.</li></ul>
<h4>Show call</h4><p>Show 8 + 1 = 9: “Tell me a story that matches this addition.” (Many stories are correct.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“First there are ___, then ___ more.” “___ plus ___ is equal to ___.” “There are ___ in all.”</p><h4>Support</h4><p>Ten frames, two-color counters, cubes and a 0 to 10 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch and count each picture once; trace each shape with a finger; count on from 60; count back 1 on a number track.")
for p, g in zip(L["prereq"], [
    _gd(point="Find the bond inside a number sentence: 3 and 2 make 5.", say="“3 plus what is equal to 5?”",
        ell="Point to the box: “This is the part we need.” Students say “3 and 2 make 5.”", tier2="Give 5 counters: 3 red, then find how many more make 5.",
        watch="Writing 8 (adding 3 and 5). Say: “5 is the total. What goes with 3 to make 5?”",
        stuck="Gate: if bonds within 10 are shaky, run the instructional assistant pre-teach (bonds inside 3 + ___ = 5) before the story problems."),
    _gd(point="In all: count both colors.", say="“How many red? How many yellow? How many in all?”",
        ell="Gesture “in all”: sweep both hands round both colors.", tier2="Touch each counter once. Start from 4 and count on: 5, 6, 7.",
        watch="Counting only one color (4). Say: “In all means red and yellow.”"),
    _gd(point="Add on a number line: start at 7, jump 2.", say="“Put your finger on 7. Jump 1, jump 2.”",
        ell="Say the stem: “Start at 7. Count on 2. I land on 9.”", tier2="Count on with fingers from 7: 8, 9. Or use a number line.",
        watch="Counting 7 as the first jump (lands on 8). Say: “7 is where we start. Jump to 8: that is 1.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: in all, in total and now.", point="A story can mean add: find the parts and put them together.",
                       ell="Pre-teach 3 words only: in all, in total, now. Say it, students repeat, sweep both hands together for “in all”.",
                       student="“___ and ___ more is ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the story on a ten frame with two-color counters (first part red, added part yellow) before writing.",
                       watch="Only reading the numbers. Say: “Tell me the story first. What is happening?”")
for p, g in zip(L["ido"], [
    _gd(point="Two people, two parts: put them together.", steps="1. Read the story. 2. Find the 2 parts. 3. Show them on the ten frame. 4. Write ___ + ___ = ___.",
        say="“How many does Khadija have? How many does Rashid have? How many in all?”",
        student="“2 plus 4 is equal to 6. There are 6 stickers in all.”", ell="Point to Khadija, then to the red counters; to Rashid, then to the yellow counters. Pre-teach “sticker”.",
        tier2="Students put real red and yellow counters on a ten frame as you read.",
        watch="Only reading the numbers. Say: “Tell me the story first. Who has stickers?”"),
    _gd(point="“Now” and “in total” after more come: add. On a number line, start at the first part and jump the second part.",
        steps="1. Start at 4. 2. Jump 3 times. 3. Say where you land. 4. Write 4 + 3 = 7.",
        say="“Start at 4. Jump 3. Where do I land?”", student="“First there are 4, then 3 more, so there are 7 in total.”",
        ell="Act it out: give a student 4 cookies (cubes), then 3 more. Students say “in total” with you.",
        tier2="Show it on a bead string too: 4 red beads, then 3 yellow beads.",
        watch="Counting the start number as a jump (lands on 6). Say: “4 is where we start. The first jump goes to 5.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Model the story on a ten frame, then write it.", say="“Amal's cats red. Bilal's cats yellow. How many in total?”",
        student="“3 plus 2 is equal to 5. There are 5 cats in total.”",
        ell="Partners say the stem together, then one alone.", tier2="Give a ten frame and two-color counters: red for Amal, yellow for Bilal.",
        watch="Coloring 3 and 2 in the same color, then losing the parts. Say: “One color for each child.”"),
    _gd(point="Two steps: add 2 parts, then add the next part.", steps="1. Mo's candies: 2 + 3 = 5. 2. Add Rashid's: 5 + 4 = 9.",
        say="“How many does Mo have? Now add Rashid's candies.”", student="“Mo has 5. 5 plus 4 is equal to 9.”",
        ell="Point and name each color: red, yellow, blue. Students repeat.", tier2="Cover Rashid's row with a card for step 1, then uncover it.",
        watch="Stops at the first sum (5). Say: “That was one part. Now add the next part.”", stuck="Do the first step on its own first, then come back."),
    _gd(point="Use a number bond, do not count from 1.", say="“How can you use a number bond to help you?”",
        student="“The bond to 10 for 7 is 3, so I did not count.”", ell="Pre-teach “bond”: 2 numbers that make a number. Show it with linked fingers.",
        tier2="Show 7 + 3 on a ten frame: the frame is full, so it is 10.",
        watch="Counting all 10 pens one by one. Say: “7 and 3. Which bond is that? You know this one.”"),
    _gd(point="How many more: add on to reach the number needed.", steps="1. 5 + 2 = 7. 2. Start at 7. 3. Jump to 9. 4. Count the jumps.",
        say="“Khadija has 7. Khadija needs 9. How many more jumps?”", student="“7 plus 2 is equal to 9. Khadija needs 2 more.”",
        ell="Pre-teach “needs”: what Khadija must have. Point to the ringed 9.", tier2="Count the jumps on the line with a finger; draw each new jump in green.",
        watch="Answering 9 (the target) or 7 (what Khadija has). Say: “How many jumps from 7 to 9?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Two children: add the 2 parts.", steps="1. Count Majid's candies. 2. Count Joud's candies. 3. Write ___ + ___ = ___.",
        tell="“Count each child's row. Then put them together.”", ell="Read the story aloud. Students point to Majid, then Joud.",
        tier2="Put a counter on each sweet, then move them onto a ten frame. Use a bond: 6 and 4 make 10.",
        watch="Writing 6 + 4 = 64 or only 10. Say: “Show me the sentence: part plus part equals total.”"),
    _gd(point="Two hands: add the 2 parts.", steps="1. Count this hand: 6. 2. Count that hand: 1. 3. Add: 6 + 1 = 7.", tell="“There are 2 hands. Count both hands.”",
        ell="Show your two hands: “This hand 6. This hand 1.”", tier2="Hold 6 cubes in one hand and 1 in the other, then put them together.",
        watch="Counting one marble twice. Say: “Touch each marble once.”"),
    _gd(point="“Now”: first, then more.", steps="1. First: 3. 2. Then: 4 more. 3. Now: 3 + 4 = 7.", tell="“Now means after more come. Add.”",
        student="“First there are 3, then 4 more, so there are 7.”", ell="Point to “Then +”. Students say “then more”.",
        tier2="Count on from 3: say 3, then touch the red stars 4, 5, 6, 7.", watch="Writing 4 as the answer (only the new stickers). Say: “How many now, all of them?”"),
    _gd(point="★★ Find each child's total first, then add.", steps="1. Amal: count all the pets: 4. 2. Bilal: count all the pets: 4. 3. Add the 2 totals: 4 + 4 = 8.",
        tell="“Pets means cats and dogs. Count both.”", ell="Pre-teach “pets”: point to the cats and the dogs.",
        tier2="Circle Amal's pets in one color, Bilal's in another.", watch="Adding only the cats or only the dogs. Say: “Pets means cats and dogs.”"),
    _gd(point="★★ “3 more than Dawood”: Khawla has the same as Dawood and 3 more.", steps="1. Dawood has 2. 2. Khawla has 2 and 3 more: 5. 3. Total: 2 + 5.",
        tell="“Khawla has more than Dawood. Find Khawla's pens first.”", ell="Act it out: Dawood holds 2 pens, Khawla holds 2 pens and gets 3 more.",
        tier2="Build Dawood's pens with cubes, then build Khawla's: the same as Dawood and 3 more.",
        watch="Grabbing 2 + 3 = 5 as the answer. Say: “5 is Khawla's pens. Now add Dawood's.”"),
    _gd(point="★★ Use the number line: start at 7, jump 2.", steps="1. Ring 7. 2. Jump 2. 3. Write 7 + 2 = 9.",
        tell="“Start on 7. Do not count 7 as a jump.”", ell="Pre-teach “points” and “scores”: the numbers you get in a game.",
        tier2="Draw the 2 jumps on the line.", watch="Landing on 8 (counting 7 as a jump). Say: “7 is where we start.”"),
    _gd(point="★★★ Two steps: add, then find how many more to 10.", steps="1. 6 + 3 = 9. 2. Count the empty squares. 3. 9 + 1 = 10.",
        tell="“Khadija needs 10. The frame shows 10 squares. How many are empty?”", ell="Pre-teach “needs” and “win”.",
        tier2="Count the empty squares in the ten frame.", watch="Writing 9 (the total so far). Say: “Khadija needs 10. How many more?”",
        reveals="Can find how many more. Skip if overloaded."),
    _gd(point="★★★ Different parts can make the same whole.", steps="1. Ahmed: 2 + 6. 2. Mo: 7 + 1. 3. Are both 8?",
        tell="“Count each child's candies. Then check: are they the same?”", ell="Forced choice: “True or false?” then “because 2 + 6 = 8 and 7 + 1 = 8”.",
        tier2="Put each child's candies on a ten frame.", watch="Saying false because the colors are different. Say: “Count them all. Both are 8.”",
        reveals="Checks both totals. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Turn a story into an addition.", ell="Read the story aloud once.", tier2="Ten frame and counters allowed.",
        watch="Writing only 8 or 53. Say: “Write the whole sentence: 5 + 3 = 8.”",
        reveals="Writes 5 + 3 = 8. Students who cannot need tomorrow's pre-teach."),
    _gd(point="Add “now” and use a bond.", ell="Point to “Then +”.", tier2="Count on from 6.",
        watch="Writing 2 (only the new children). Say: “How many are on the bus now?”", reveals="Writes 6 + 2 = 8. Ask: “Which bond helped?”"),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
TF2 = lambda a, b: {"k": "tenframe", "count": a + b}
BAR = lambda a, b, unit="": {"k": "barmodel", "mode": "partwhole", "parts": [a, b], "whole": "?", "answer": a + b, "unit": unit}
add_intros(L,
    prereq=["In this problem we find the missing part of 5.", "In this problem we count red and yellow in all.", "In this problem we add 7 and 2."],
    ido=["In this problem Khadija and Rashid have stickers. We add.", "In this problem Mo gets more cookies. We add on a number line."],
    wedo=["In this problem Amal and Bilal have cats. We add.", "In this problem we add in 2 steps.",
          "In this problem we use a bond to 10.", "In this problem we find how many more Khadija needs."],
    youdo=["In this problem Majid and Joud have candies. We add.", "In this problem we add the marbles in 2 hands.",
           "In this problem Saad gets more stickers. We add.", "In this problem we add all the pets.",
           "In this problem Khawla has 3 more than Dawood.", "In this problem Joud scores points. We add on a number line.",
           "In this problem we find how many more Khadija needs.", "In this problem we check if Ahmed and Mo have the same."],
    exit=["In this problem Dawood and Fatima have stickers. We add.", "In this problem more children get on the bus. We add."])
add_tools(L, "prereq", [[{"k": "partwhole", "whole": 5, "parts": [3, "?"]}], [TF2(4, 3)], [{"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, ""], [8, 9, ""]]}]])
add_tools(L, "ido", [[TF2(2, 4), BAR(2, 4, "stickers")], [{"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, ""], [5, 6, ""], [6, 7, ""]]}, {"k": "rekenrek", "beads": 20, "show": 7}]])
add_tools(L, "wedo", [[TF2(3, 2), BAR(3, 2, "cats")], [{"k": "tenframe", "count": 9}, {"k": "counters", "n": 9}], [TF2(7, 3)],
                      [{"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 7, "+ 2"], [7, 9, "?"]]}]])
add_tools(L, "youdo", [[TF2(6, 4)], [TF2(6, 1)], [TF2(3, 4)], [BAR(4, 4, "pets")], [BAR(2, 5, "pens")],
                       [{"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 9, "+ 2"]]}], [TF2(6, 3)], [TF2(2, 6), TF2(7, 1)]])
add_tools(L, "exit", [[TF2(5, 3)], [TF2(6, 2)]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'How many balls?<div class="vis">{objs("ball", 9, per=5, s=36)}</div><p class="big">{SBOX}</p>', a="9", slide="How many balls?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the triangle.<div class="vis">{wshapes("circle", "tri", "square")}</div>', a="the triangle (in the middle)", slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
    dict(q=f'60, 61, 62, ... Circle the next number.{choices([63, 72])}', a="63", slide="60, 61, 62, ___", strand="Number line to 100", when="last week", calc=False),
    dict(q=f'<b>1 less</b> than 9 is<p class="big">{SBOX}</p>', a="8", slide="1 less than 9 is ___", strand="1 less", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will solve stories by adding. We find the 2 parts and put them together."

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: K pictures stay full size, so the I Do model is on the slides only)
L["ido"][0]["sheet"] = False

# R7 (page cap: the 2-step We Do and its work grid go to Extra Practice)
L["wedo"][1]["extra"] = True

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


TFA = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}
JL = lambda a, b: {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [a], "jumps": [[v, v + 1, str(v + 1 - a)] for v in range(a, a + b)]}


def ST(a, b, what, who=("one part", "the other part")):
    return S([f"Act it out: {a} cubes for {who[0]}, {b} cubes for {who[1]}.", "Put them on a ten frame in 2 colors.", f"Count all: {a + b}."],
             [f"Draw a bar: {a} and {b} in the parts.", f"Draw {a} dots and {b} dots. Count all: {a + b}."],
             f"“{a} and {b} more is {a + b} {what} in all.”", [TFA(a, b), BAR(a, b, what)])


add_support(L, {
    "prereq": [
        S(["Put 3 red counters on a ten frame.", "Add yellow counters until there are 5.", "Count the yellow: 2."], ["Draw 3 dots and 2 empty circles to make 5.", "Fill the circles. Count them: 2."],
          "“3 and how many make 5? Count on: 4, 5. That is 2.”", [{"k": "partwhole", "whole": 5, "parts": [3, "?"]}, TFA(3, 2)]),
        S(["Put 4 red and 3 yellow counters in a row.", "Say 4, then count on the yellow: 5, 6, 7."], ["Draw 4 red dots and 3 yellow dots.", "Ring them all. Count: 7."],
          "“In all means both colors: 7.”", [TFA(4, 3)]),
        S(["Stand on 7 on a floor number line.", "Take 2 steps: 8, 9."], ["Draw a line 0 to 10. Ring 7.", "Draw 2 jumps: 8, 9."], "“Start on 7. 2 jumps land on 9.”", [JL(7, 2)]),
    ],
    "ido": [
        ST(2, 4, "stickers", ("Khadija", "Rashid")),
        S(["Put 4 cubes for Mo's cookies.", "Add 3 more cubes, counting on: 5, 6, 7."], ["Draw a line 0 to 10. Ring 4.", "Draw 3 jumps: 5, 6, 7."],
          "“In total means add. Start on 4, 3 more: 7.”", [JL(4, 3), TFA(4, 3)]),
    ],
    "wedo": [
        ST(3, 2, "cats", ("Amal", "Bilal")),
        S(["Put 2 red and 3 yellow counters for Mo: 5.", "Add 4 blue counters for Rashid.", "Count on from 5: 6, 7, 8, 9."], ["Draw 2, 3 and 4 dots in 3 colors.", "Ring Mo's 5 first. Count on Rashid's 4: 9."],
          "“First find Mo's candies: 5. Then add Rashid's: 9.”", [{"k": "tenframe", "count": 9}, BAR(5, 4, "sweets")]),
        S(["Put 7 red and 3 yellow counters on a ten frame.", "The frame is full: 10."], ["Draw 7 dots and 3 dots on a ten frame.", "No box is empty: 10."],
          "“7 and 3 is a bond to 10. A full frame is 10, so we do not count from 1.”", [TFA(7, 3), {"k": "partwhole", "whole": 10, "parts": [7, 3]}]),
        S(["Put 5 cubes, then 2 more: 7.", "Add cubes until there are 9: 8, 9.", "Count the new cubes: 2."], ["Draw a line. Ring 5 and 9.", "Jump 2 to 7. Then jump to 9: 2 more jumps."],
          "“Khadija has 7. Khadija needs 9. 2 more jumps: 2 more stickers.”", [{"k": "numberline", "from": 0, "to": 10, "marks": [5, 9], "jumps": [[5, 7, "+ 2"], [7, 9, "?"]]}, TFA(7, 2)]),
    ],
    "youdo": [
        ST(6, 4, "sweets", ("Majid", "Joud")),
        ST(6, 1, "marbles", ("one hand", "the other hand")),
        S(["Put 3 cubes for Saad.", "Add 4 more cubes.", "Count on from 3: 4, 5, 6, 7."], ["Draw 3 dots, then 4 more dots.", "Count on: 7."], "“3 first, then 4 more. Now there are 7.”",
          [TFA(3, 4), JL(3, 4)]),
        S(["Put Amal's 2 cats and 2 dogs in one hoop: 4.", "Put Bilal's 1 cat and 3 dogs in another hoop: 4.", "Count both hoops: 8."], ["Draw 2 rings. Draw Amal's 4 pets and Bilal's 4 pets.", "Count all: 8."],
          "“Pets means cats and dogs. 4 and 4 make 8.”", [BAR(4, 4, "pets"), TFA(4, 4)]),
        S(["Give Dawood 2 pens.", "Give Khawla 2 pens and 3 more: 5.", "Put all the pens together: 7."], ["Draw Dawood's 2 pens.", "Draw Khawla's 2 pens and 3 more: 5. Count all: 7."],
          "“Khawla has the same as Dawood and 3 more: 5. Together: 2 and 5 is 7.”", [BAR(2, 5, "pens"), TFA(2, 5)]),
        S(["Stand on 7 on a floor number line.", "Take 2 steps: 8, 9."], ["Draw a line 0 to 10. Ring 7.", "Draw 2 jumps: 8, 9."], "“7 points, then 2 more: 9 points.”", [JL(7, 2), TFA(7, 2)]),
        S(["Put 6 red and 3 yellow counters on a ten frame: 9.", "Point to the empty box: 1 more makes 10."], ["Draw 6 dots and 3 dots on a ten frame.", "Count the empty boxes: 1."],
          "“6 and 3 is 9. 1 more fills the frame: 10. Khadija needs 1 more.”", [TFA(6, 3), {"k": "partwhole", "whole": 10, "parts": [9, "?"]}]),
        S(["Put Ahmed's 2 pink and 6 blue counters on a ten frame: 8.", "Put Mo's 7 pink and 1 blue on another: 8.", "Compare the frames."],
          ["Draw both ten frames.", "Count each: 8 and 8."], "“Different parts can make the same whole: 2 and 6 is 8, 7 and 1 is 8.”", [TFA(2, 6), TFA(7, 1)]),
    ],
    "exit": [
        ST(5, 3, "stickers", ("Dawood", "Fatima")),
        S(["Put 6 counters for the children on the bus.", "Add 2 more. Count on: 7, 8."], ["Draw 6 dots and 2 more dots.", "Count on: 8."], "“6 on the bus, 2 more get on: 8 now.”",
          [TFA(6, 2), JL(6, 2)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count 9 balls.", steps=["Touch each ball once.", "Say one number for each ball.", "Write the last number: 9."],
        point="The last number we say tells how many: 9.", ell="Frame: “There are 9 balls.”",
        tier2="Count the row of 5, then count on: 6, 7, 8, 9.", watch="Counting a ball twice. Response: “Touch each ball once.”",
        tools=[{"k": "objects", "kind": "ball", "n": 9}],
        support=S(["Put 9 balls or counters in a line.", "Move each one as you count: 1 to 9."], ["Draw 9 dots on a ten frame.", "Tick each dot as you count."],
                  "“The last number tells how many: 9.”", [{"k": "tenframe", "count": 9}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides.", "Circle the shape with 3 sides."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Trace each shape with a finger.", watch="Circling the square. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
        support=S(["Hold a circle, a triangle and a square block.", "Run a finger round each. Count the sides."], ["Draw a triangle.", "Number its 3 sides."],
                  "“3 straight sides: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we count on from 60.", steps=["Say 60, 61, 62.", "Say the next number: 63.", "Circle 63."],
        point="Counting on by ones, the ones go up 1 each time: 62, then 63.", ell="Frame: “60, 61, 62, 63.”",
        tier2="Point along a hundred square row from 60.", watch="Circling 72. Response: “We count by ones. 1 more than 62?”",
        tools=[{"k": "hundred", "window": [51, 70], "hide": [63]}],
        support=S(["Show 6 tens rods and 2 cubes: 62.", "Add 1 cube: 63."], ["Draw the track 60, 61, 62, ___.", "Hop on 1 box: 63."],
                  "“1 more than 62 is 63, not 72.”", [{"k": "numbertrack", "from": 60, "to": 64, "hide": [63]}, {"k": "bundles", "tens": 6, "ones": 3}])),
    _gd(intro="In this box we find 1 less than 9.", steps=["Find 9 on the track.", "Step back 1 box.", "Write 8."],
        point="1 less is the number before: 1 step back.", ell="Frame: “1 less than 9 is 8.”",
        tier2="Show 9 fingers. Put 1 down.", watch="Writing 10. Response: “Less is smaller. Step back.”",
        tools=[{"k": "numbertrack", "from": 5, "to": 10, "marker": 9, "hide": [8]}],
        support=S(["Build a tower of 9 cubes.", "Lift 1 off. Count: 8."], ["Draw 9 dots.", "Cross out 1. Count the rest: 8."],
                  "“1 less than 9 is the number before 9: 8.”", [{"k": "numbertrack", "from": 5, "to": 10, "marker": 9, "hide": [8]}, {"k": "fingers", "n": 9}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 9}, {"k": "countmat", "n": 9, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 9}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "hundred", "window": [51, 70], "hide": [63]}, {"k": "numberline", "from": 51, "to": 70, "labels": "all"}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [8], "marker": 9}, {"k": "cube", "towers": [9, 8]}, {"k": "tenframe", "count": 9}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 5, "parts": [3, "?"]}, {"k": "partmat", "whole": 5, "parts": [3, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 5}],
        [{"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, ""], [8, 9, ""]]}, {"k": "tenframe", "count": 7, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 2], "answer": 9}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 2, "count2": 4}, {"k": "storymat", "scene": "plate", "item": "sticker", "start": 2, "change": 4, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [2, 4], "answer": 6}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, ""], [5, 6, ""], [6, 7, ""]]}, {"k": "storymat", "scene": "plate", "item": "cookie", "start": 4, "change": 3, "action": "join"}, {"k": "tenframe", "count": 4, "count2": 3}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 3, "count2": 2}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 3, "change": 2, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "tenframe", "count": 7, "count2": 3}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 7, "change": 3, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 7, "+ 2"], [7, 9, "?"]]}, {"k": "numbertrack", "from": 0, "to": 10}, {"k": "tenframe", "count": 10}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}, {"k": "cube", "towers": [6, 4]}],
        [{"k": "tenframe", "count": 6, "count2": 1}, {"k": "storymat", "scene": "plate", "item": "marble", "start": 6, "change": 1, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [6, 1], "answer": 7}],
        [{"k": "tenframe", "count": 3, "count2": 4}, {"k": "storymat", "scene": "plate", "item": "sticker", "start": 3, "change": 4, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}],
        [{"k": "barmodel", "mode": "partwhole", "parts": [4, 4], "whole": "?", "answer": 8, "unit": "pets"}, {"k": "tenframe", "count": 4, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [4, 4], "answer": 8}],
        [{"k": "barmodel", "mode": "partwhole", "parts": [2, 5], "whole": "?", "answer": 7, "unit": "pens"}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 2, "change": 5, "action": "join"}, {"k": "tenframe", "count": 2, "count2": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 9, "+ 2"]]}, {"k": "tenframe", "count": 7, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 2], "answer": 9}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "tenframe", "count": 2, "count2": 6}, {"k": "storymat", "scene": "plate", "item": "sweet", "start": 2, "change": 6, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [2, 6], "answer": 8}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 5, "count2": 3}, {"k": "storymat", "scene": "plate", "item": "sticker", "start": 5, "change": 3, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
        [{"k": "tenframe", "count": 6, "count2": 2}, {"k": "storymat", "scene": "bus", "item": "child", "start": 6, "change": 2, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [6, 2], "answer": 8}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 9, "kind": "ball", "layout": "line"}, {"k": "tenframe", "count": 9}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "bundles", "tens": 6, "ones": 3}, {"k": "numbertrack", "from": 60, "to": 62}),
        ({"k": "cube", "n": 9}, {"k": "dotcards", "n": 9, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "partmat", "whole": 7, "parts": [4, 3], "start": "parts"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, ""], [8, 9, ""]]}, {"k": "tenframe", "count": 7, "count2": 2}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 2}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 4]}),
        ({"k": "cube", "n": 4}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, ""], [5, 6, ""], [6, 7, ""]]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 3}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 2]}),
        ({"k": "partmat", "whole": 5, "parts": [2, 3], "start": "parts"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "tenframe", "count": 7, "count2": 3}, {"k": "tenframe", "count": 7}),
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 7, "+ 2"], [7, 9, "?"]]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 4]}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 1]}),
        ({"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "tenframe", "count": 4, "count2": 4}, {"k": "barmodel", "mode": "partwhole", "parts": [4, 4], "whole": "?", "answer": 8, "unit": "pets"}),
        ({"k": "storymat", "scene": "plate", "item": "counter", "start": 2, "change": 5, "action": "join"}, {"k": "barmodel", "mode": "partwhole", "parts": [2, 5], "whole": "?", "answer": 7, "unit": "pens"}),
        ({"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 9, "+ 2"]]}, {"k": "tenframe", "count": 7, "count2": 2}),
        ({"k": "tenframe", "count": 6, "count2": 3}, {"k": "tenframe", "count": 6}),
        ({"k": "tenframe", "count": 2}, {"k": "tenframe", "count": 8}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [5, 3]}),
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 6, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'objects', 'kind': 'ball', 'n': 9}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[63, 72], answer=63, correct_when='Points to or taps 63: 63', tool={'k': 'hundred', 'window': [51, 70], 'hide': [63]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [8], 'marker': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 5, 'parts': [3, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[7, 8, ''], [8, 9, '']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 2 + 4 = 6. 6 stickers in all', tool={'k': 'tenframe', 'count': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 4 + 3 = 7. 7 cookies in total', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[4, 5, ''], [5, 6, ''], [6, 7, '']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cats with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 3 + 2 = 5. 5 cats in total', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 2 + 3 = 5. Then 5 + 4 = 9. 9 candies', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pens with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 7 + 3 = 10. 10 pens. 7 and 3 is a bond to 10', tool={'k': 'tenframe', 'count': 7, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 5 + 2 = 7. 7 + 2 = 9. Khadija needs 2 more stickers', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[5, 7, '+ 2'], [7, 9, '?']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many candies with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 6 + 4 = 10. 10 candies', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 6 + 1 = 7. 7 marbles', tool={'k': 'tenframe', 'count': 6, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 3 + 4 = 7. 7 stickers now', tool={'k': 'tenframe', 'count': 3, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pets with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): Amal 4, Bilal 4. 4 + 4 = 8 pets', tool={'k': 'barmodel', 'mode': 'partwhole', 'parts': [4, 4], 'whole': '?', 'answer': 8, 'unit': 'pets'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): Khawla has 5. 2 + 5 = 7 pens in total', tool={'k': 'barmodel', 'mode': 'partwhole', 'parts': [2, 5], 'whole': '?', 'answer': 7, 'unit': 'pens'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 7 + 2 = 9. 9 points', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[7, 9, '+ 2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 6 + 3 = 9. 9 + 1 = 10. 1 more point', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 2 + 6 = 8 and 7 + 1 = 8', tool={'k': 'tenframe', 'count': 2, 'count2': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 5 + 3 = 8. 8 stickers', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 6 + 2 = 8. 8 children now', tool={'k': 'tenframe', 'count': 6, 'count2': 2}),
    ],
})
