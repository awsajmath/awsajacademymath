"""Kindergarten · Addition problems.
Sources: WRM Y1 Autumn Block 2 Step 10 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: story bands with simple pictures,
two-colour ten frames, a bead string and a 0 to 10 number line, big and uncluttered for SPED/ELL Kindergarten."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import BOX, SBOX, choices, _gd
from defs._k_addition import group, triangle_big
from defs.k_number_bonds_to_10 import square
from defs._k_w13 import (vstack, who_has, many, tf3, tf2, nline, crow, add_sent, total, miss, TF,
                         RED, YEL, BLU, GRN, PNK)


def st(word):
    """___ + ___ = ___ word, on one line."""
    return f'<p class="frame">{BOX} + {BOX} = {BOX} {word}</p>'


def story(*rows, **k):
    return who_has(list(rows), **k)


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
        dict(q=f'Complete the bond.<div class="vis">{crow(3, 0, 2, r=14, gap=34)}</div><p class="big">3 + {SBOX} = 5</p>', a="2", slide="3 plus what is equal to 5?"),
        dict(q=f'How many <b>altogether</b>?<div class="vis">{tf2(4, 3)}</div><p class="big">{SBOX}</p>', a="7", slide="4 red and 3 yellow. How many altogether?"),
        dict(q=f'Start at 7. Jump 2.<div class="vis">{nline(start=7, jumps=[(2, RED)], circles=(7,), write=False)}</div><p class="big">7 + 2 = {SBOX}</p>', a="9", slide="Use the number line: 7 + 2 = ___"),
    ],
    intro=dict(
        vocab=[("altogether", "all of them put together"), ("in total", "altogether"), ("now", "after more come")],
        svg=svg.side_by_side(story(("Kim", many("star", 2, RED)), ("Ron", many("star", 4, YEL)), write=False),
                             tf3(2, 4, cell=64, write=False), gap=40),
        rule="Read the story. Find the 2 parts. Put them together. Write ___ + ___ = ___.",
        stem="First there are ___, then ___ more, so there are ___ altogether.",
    ),
    ido=[
        dict(prompt="Kim has 2 stickers. Ron has 4. How many altogether?",
             svg=tf3(2, 4, cell=56),
             work=st("stickers"), a="2 + 4 = 6. 6 stickers altogether",
             notes="READ the story twice. ASK: 'What is happening?' Point: Kim's 2 stickers are red on the ten frame, Ron's 4 are yellow. "
                   "SAY: '2 and 4 more make 6.' Write 2 + 4 = 6. Say: '2 plus 4 is equal to 6. There are 6 stickers altogether.'"),
        dict(prompt="Mo has 4 cookies. Mo gets 3 more. How many in total?",
             svg=nline(start=4, jumps=[(3, RED)], circles=(4, 7)),
             work=st("cookies"), a="4 + 3 = 7. 7 cookies in total",
             notes="DO: Put your finger on 4. Jump 1, 2, 3. Land on 7. SAY: 'Start at 4. 3 more. I land on 7.' "
                   "Write 4 + 3 = 7. 'In total' means altogether: we add. Then show the same story on a bead string: 4 red, 3 yellow."),
    ],
    wedo=[
        dict(prompt="Ann has 3 cats. Ben has 2 cats. How many cats in total?",
             svg=story(("Ann", many("cat", 3)), ("Ben", many("cat", 2, "#c98b4a"))),
             work=st("cats"), a="3 + 2 = 5. 5 cats in total",
             notes="Partners: A puts red counters for Ann's cats, B puts yellow counters for Ben's cats on a ten frame. "
                   "ASK: 'How many in total?' Students count the frame, then say '3 plus 2 is equal to 5.'"),
        dict(prompt="Mo has 2 red and 3 yellow sweets. Ron has 4 blue. How many in total?",
             svg=tf3(2, 3, 4, cell=56),
             work=f'<p class="frame">2 + 3 = {SBOX} &nbsp; {SBOX} + 4 = {SBOX}</p>', a="2 + 3 = 5. Then 5 + 4 = 9. 9 sweets",
             notes="2 STEPS. ASK: 'How many does Mo have?' 2 + 3 = 5. 'Now add Ron's sweets.' 5 + 4 = 9. "
                   "Point to the red, yellow and blue counters. If a student stops at 5: 'That was one part. Now add the next part.'"),
        dict(prompt="Dan has 7 pens. Kay has 3 pens. How many pens altogether?",
             svg=story(("Dan", many("pen", 7)), ("Kay", many("pen", 3, GRN)), s=40, per=7),
             work=st("pens"), a="7 + 3 = 10. 10 pens. 7 and 3 is a bond to 10",
             notes="ASK: 'Do we need to count them all? Which number bond helps?' Tiny says: 'I used my number bonds.' "
                   "7 and 3 is a bond to 10, so 7 + 3 = 10. Students say: 'The bond to 10 for 7 is 3, so I did not count.'"),
        dict(prompt="Kim needs 9 stickers. Kim has 5, then gets 2. How many more?",
             svg=nline(start=5, jumps=[(2, RED)], circles=(5, 9)),
             work=f'<p class="frame">5 + 2 = {SBOX} &nbsp; 7 + {SBOX} = 9</p>', a="5 + 2 = 7. 7 + 2 = 9. Kim needs 2 more stickers",
             notes="FIRST: 5 + 2 = 7 (the red jumps). ASK: 'Kim needs 9. Kim has 7. How many more jumps to 9?' "
                   "Students draw the jumps: 8, 9. 2 more. Write 7 + 2 = 9."),
    ],
    youdo=[
        dict(stars=1, prompt="Max has 6 sweets. Jo has 4 sweets. How many in total?",
             svg=story(("Max", many("sweet", 6, BLU)), ("Jo", many("sweet", 4, PNK)), s=40, per=6),
             work=st("sweets"), a="6 + 4 = 10. 10 sweets"),
        dict(stars=1, prompt="Ron has 6 marbles in one hand and 1 in the other. How many in total?",
             svg=story(("Hand", many("marble", 6)), ("Hand", many("marble", 1, GRN)), per=6),
             work=st("marbles"), a="6 + 1 = 7. 7 marbles"),
        dict(stars=1, prompt="Sam has 3 stickers. Sam gets 4 more. How many now?",
             svg=story(("Sam", many("star", 3, YEL)), ("Then", many("star", 4, RED), "+")),
             work=st("stickers"), a="3 + 4 = 7. 7 stickers now"),
        dict(stars=2, prompt="Ann has 2 cats, 2 dogs. Ben has 1 cat, 3 dogs. How many pets?",
             svg=story(("Ann", many("cat", 2) + many("dog", 2)), ("Ben", many("cat", 1) + many("dog", 3))),
             work=f'<p class="frame">{SBOX} + {SBOX} = {BOX} pets</p>', a="Ann 4, Ben 4. 4 + 4 = 8 pets"),
        dict(stars=2, prompt="Dan has 2 pens. Kay has 3 more than Dan. How many in total?",
             svg=story(("Dan", many("pen", 2)), ("Kay", "?")),
             work=f'<p class="frame">Kay {SBOX} &nbsp; {SBOX} + {SBOX} = {BOX}</p>', a="Kay has 5. 2 + 5 = 7 pens in total"),
        dict(stars=2, prompt="Jo scores 7 points, then 2 points. How many in total?",
             svg=nline(write=True),
             work=st("points"), a="7 + 2 = 9. 9 points"),
        dict(stars=3, prompt="Kim needs 10 points. Kim has 6, then gets 3. How many more?",
             svg=tf3(6, 3),
             work=f'<p class="frame">6 + 3 = {SBOX} &nbsp; 9 + {SBOX} = 10</p>', a="6 + 3 = 9. 9 + 1 = 10. 1 more point"),
        dict(stars=3, prompt="Alex and Mo both have 8 sweets. True or false?",
             svg=story(("Alex", many("sweet", 2, PNK) + many("sweet", 6, BLU)), ("Mo", many("sweet", 7, PNK) + many("sweet", 1, BLU)), s=36, per=8),
             work=TF + f'<p class="frame">2 + 6 = {SBOX} &nbsp; 7 + 1 = {SBOX}</p>', a="True. 2 + 6 = 8 and 7 + 1 = 8"),
    ],
    exit=[
        dict(wide=True, prompt="Dan has 5 stickers. Fay has 3 stickers. How many in total?",
             svg=story(("Dan", many("star", 5, YEL)), ("Fay", many("star", 3, RED))),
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
    "Title": """<h4>Lesson in one sentence</h4><p>A story problem becomes an addition: find the parts and put them together. “First there are ___, then ___ more, so there are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> read the story, find the parts, add, write ___ + ___ = ___. Always finish with the number sentence. Use a number bond where you can, not counting from 1.</div>
<h4>Key model</h4><p>Ten frame with two-colour counters (first part red, added part yellow). Also the bead string and the 0 to 10 number line.</p>
<h4>Avoid</h4><p>Only reading the numbers and grabbing them. Skipping “What is the addition sentence?” Keep all sums within 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: compare, number words, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number bonds within 10: 3 + ___ = 5.</li><li>Add two parts: 4 and 3 more is 7.</li><li>Add on a number line: 7 + 2 = 9.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 10 are shaky, run the TA pre-teach first (make the bond inside 3 + ___ = 5), so students add by using bonds, not only counting.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>altogether</b> = all of them put together</li><li><b>in total</b> = altogether</li><li><b>now</b> = after more come</li></ul>
<h4>Teacher words</h4><ul><li>“What is happening in the story? Tell me in your words.”</li><li>“How many are there? How many more are added?”</li><li>“How many in total? What is the addition sentence?”</li><li>“How can you use a number bond to help you?”</li></ul>
<h4>Routine</h4><p>Read it, model it, say the sentence, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the story. Say it in your own words.</li><li>Find the parts: how many first? how many more?</li><li>“Altogether, in total, now” mean add.</li><li>Model it: ten frame, bead string, number line.</li><li>Say the stem, then write ___ + ___ = ___.</li></ol>
<h4>Watch for</h4><ul><li><b>Cannot get started:</b> act it out. “What do we start with? What is added?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the first part, partner B finds the part that is added. Together: “___ plus ___ is equal to ___.”</p>
<h4>Watch for</h4><ul><li><b>Two steps, stops at the first sum:</b> “That was one part. Now add the next part.”</li><li><b>Always counts from 1:</b> “Which bond helps? 7 and 3, you know that.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers on the ten frame first, then come back to the story.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, two-colour counters and number lines on the tables. Read each story aloud, in short parts.</p>
<h4>Skip if overloaded</h4><p>Protect: read, model and write one-step additions with the stem. Leave the two-step, “how many more” and ★★★ questions until one-step is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Dan has 5 stickers, Fay has 3: 5 + 3 = 8. Shows: turns a story into a number sentence.</li><li>6 on a bus, 2 more get on: 6 + 2 = 8. Shows: adds “now” and can use a bond.</li></ul>
<h4>Show call</h4><p>Show 8 + 1 = 9: “Tell me a story that matches this addition.” (Many stories are correct.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“First there are ___, then ___ more.” “___ plus ___ is equal to ___.” “There are ___ altogether.”</p><h4>Support</h4><p>Ten frames, two-colour counters, cubes and a 0 to 10 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: find both numbers on the number track to compare; say the number word together, then find it; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Find the bond inside a number sentence: 3 and 2 make 5.", say="“3 plus what is equal to 5?”",
        ell="Point to the box: “This is the part we need.” Students say “3 and 2 make 5.”", tier2="Count the empty circles. Give 5 real counters to cover the circles.",
        watch="Writing 8 (adding 3 and 5). Say: “5 is the total. What goes with 3 to make 5?”",
        stuck="Gate: if bonds within 10 are shaky, run the TA pre-teach (bonds inside 3 + ___ = 5) before the story problems."),
    _gd(point="Altogether: count both colours.", say="“How many red? How many yellow? How many altogether?”",
        ell="Gesture “altogether”: sweep both hands round both colours.", tier2="Touch each counter once. Start from 4 and count on: 5, 6, 7.",
        watch="Counting only one colour (4). Say: “Altogether means red and yellow.”"),
    _gd(point="Add on a number line: start at 7, jump 2.", say="“Put your finger on 7. Jump 1, jump 2.”",
        ell="Say the stem: “Start at 7. Jump 2. I land on 9.”", tier2="Use a floor number line or a finger on the printed line; count the jumps, not the marks.",
        watch="Counting 7 as the first jump (lands on 8). Say: “7 is where we start. Jump to 8: that is 1.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A story can mean add: find the parts and put them together.",
                       ell="Pre-teach 3 words only: altogether, in total, now. Say it, students repeat, sweep both hands together for “altogether”.",
                       student="“First there are ___, then ___ more, so there are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the story on a ten frame with two-colour counters (first part red, added part yellow) before writing.",
                       watch="Only reading the numbers. Say: “Tell me the story first. What is happening?”")
for p, g in zip(L["ido"], [
    _gd(point="Two people, two parts: put them together.", steps="1. Read the story. 2. Find the 2 parts. 3. Show them on the ten frame. 4. Write ___ + ___ = ___.",
        say="“How many does Kim have? How many does Ron have? How many altogether?”",
        student="“2 plus 4 is equal to 6. There are 6 stickers altogether.”", ell="Point to Kim, then to the red counters; to Ron, then to the yellow counters. Pre-teach “sticker”.",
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
    _gd(point="Model the story on a ten frame, then write it.", say="“Ann's cats red. Ben's cats yellow. How many in total?”",
        student="“3 plus 2 is equal to 5. There are 5 cats in total.”",
        ell="Partners say the stem together, then one alone.", tier2="Give a ten frame and two-colour counters: red for Ann, yellow for Ben.",
        watch="Colouring 3 and 2 in the same colour, then losing the parts. Say: “One colour for each child.”"),
    _gd(point="Two steps: add 2 parts, then add the next part.", steps="1. Mo's sweets: 2 + 3 = 5. 2. Add Ron's: 5 + 4 = 9.",
        say="“How many does Mo have? Now add Ron's sweets.”", student="“Mo has 5. 5 plus 4 is equal to 9.”",
        ell="Point and name each colour: red, yellow, blue. Students repeat.", tier2="Cover Ron's row with a card for step 1, then uncover it.",
        watch="Stops at the first sum (5). Say: “That was one part. Now add the next part.”", stuck="Do the first step on its own first, then come back."),
    _gd(point="Use a number bond, do not count from 1.", say="“How can you use a number bond to help you?”",
        student="“The bond to 10 for 7 is 3, so I did not count.”", ell="Pre-teach “bond”: 2 numbers that make a number. Show it with linked fingers.",
        tier2="Show 7 + 3 on a ten frame: the frame is full, so it is 10.",
        watch="Counting all 10 pens one by one. Say: “7 and 3. Which bond is that? You know this one.”"),
    _gd(point="How many more: add on to reach the number needed.", steps="1. 5 + 2 = 7. 2. Start at 7. 3. Jump to 9. 4. Count the jumps.",
        say="“Kim has 7. Kim needs 9. How many more jumps?”", student="“7 plus 2 is equal to 9. Kim needs 2 more.”",
        ell="Pre-teach “needs”: what Kim must have. Point to the ringed 9.", tier2="Count the jumps on the line with a finger; draw each new jump in green.",
        watch="Answering 9 (the target) or 7 (what Kim has). Say: “How many jumps from 7 to 9?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Two children: add the 2 parts.", steps="1. Count Max's sweets. 2. Count Jo's sweets. 3. Write ___ + ___ = ___.",
        tell="“Count each child's row. Then put them together.”", ell="Read the story aloud. Students point to Max, then Jo.",
        tier2="Put a counter on each sweet, then move them onto a ten frame. Use a bond: 6 and 4 make 10.",
        watch="Writing 6 + 4 = 64 or only 10. Say: “Show me the sentence: part plus part equals total.”"),
    _gd(point="Two hands: add the 2 parts.", steps="1. Count this hand: 6. 2. Count that hand: 1. 3. Add: 6 + 1 = 7.", tell="“There are 2 hands. Count both hands.”",
        ell="Show your two hands: “This hand 6. This hand 1.”", tier2="Hold 6 cubes in one hand and 1 in the other, then put them together.",
        watch="Counting one marble twice. Say: “Touch each marble once.”"),
    _gd(point="“Now”: first, then more.", steps="1. First: 3. 2. Then: 4 more. 3. Now: 3 + 4 = 7.", tell="“Now means after more come. Add.”",
        student="“First there are 3, then 4 more, so there are 7.”", ell="Point to “Then +”. Students say “then more”.",
        tier2="Count on from 3: say 3, then touch the red stars 4, 5, 6, 7.", watch="Writing 4 as the answer (only the new stickers). Say: “How many now, all of them?”"),
    _gd(point="★★ Find each child's total first, then add.", steps="1. Ann: count all the pets: 4. 2. Ben: count all the pets: 4. 3. Add the 2 totals: 4 + 4 = 8.",
        tell="“Pets means cats and dogs. Count both.”", ell="Pre-teach “pets”: point to the cats and the dogs.",
        tier2="Circle Ann's pets in one colour, Ben's in another.", watch="Adding only the cats or only the dogs. Say: “Pets means cats and dogs.”"),
    _gd(point="★★ “3 more than Dan”: Kay has the same as Dan and 3 more.", steps="1. Dan has 2. 2. Kay has 2 and 3 more: 5. 3. Total: 2 + 5.",
        tell="“Kay has more than Dan. Find Kay's pens first.”", ell="Act it out: Dan holds 2 pens, Kay holds 2 pens and gets 3 more.",
        tier2="Build Dan's pens with cubes, then build Kay's: the same as Dan and 3 more.",
        watch="Grabbing 2 + 3 = 5 as the answer. Say: “5 is Kay's pens. Now add Dan's.”"),
    _gd(point="★★ Use the number line: start at 7, jump 2.", steps="1. Ring 7. 2. Jump 2. 3. Write 7 + 2 = 9.",
        tell="“Start on 7. Do not count 7 as a jump.”", ell="Pre-teach “points” and “scores”: the numbers you get in a game.",
        tier2="Draw the 2 jumps on the line.", watch="Landing on 8 (counting 7 as a jump). Say: “7 is where we start.”"),
    _gd(point="★★★ Two steps: add, then find how many more to 10.", steps="1. 6 + 3 = 9. 2. Count the empty squares. 3. 9 + 1 = 10.",
        tell="“Kim needs 10. The frame shows 10 squares. How many are empty?”", ell="Pre-teach “needs” and “win”.",
        tier2="Count the empty squares in the ten frame.", watch="Writing 9 (the total so far). Say: “Kim needs 10. How many more?”",
        reveals="Can find how many more. Skip if overloaded."),
    _gd(point="★★★ Different parts can make the same whole.", steps="1. Alex: 2 + 6. 2. Mo: 7 + 1. 3. Are both 8?",
        tell="“Count each child's sweets. Then check: are they the same?”", ell="Forced choice: “True or false?” then “because 2 + 6 = 8 and 7 + 1 = 8”.",
        tier2="Put each child's sweets on a ten frame.", watch="Saying false because the colours are different. Say: “Count them all. Both are 8.”",
        reveals="Checks both totals. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Turn a story into an addition.", ell="Read the story aloud once.", tier2="Ten frame and counters allowed.",
        watch="Writing only 8 or 53. Say: “Write the whole sentence: 5 + 3 = 8.”",
        reveals="Writes 5 + 3 = 8. Students who cannot need tomorrow's pre-teach."),
    _gd(point="Add “now” and use a bond.", ell="Point to “Then +”.", tier2="Count on from 6.",
        watch="Writing 2 (only the new children). Say: “How many are on the bus now?”", reveals="Writes 6 + 2 = 8. Ask: “Which bond helped?”"),
]): p["guide"] = g
