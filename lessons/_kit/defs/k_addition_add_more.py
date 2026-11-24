"""Kindergarten · Addition - add more.
Sources: WRM Y1 Autumn Block 2 Step 9 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: First / Then / Now story boxes,
two-colour ten frames (first group red, the more added in yellow), a bead string and a big 0 to 10 number line
with jumps, big and uncluttered for SPED/ELL Kindergarten students."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import (tf2, pw, ftn, ftn_rows, nline, beads, group, rect_big, circle_big, add_sent, ftn_stem, TF,
                              RED, YEL, BLU)

L = dict(
    id="K_Addition_add_more", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "numberline", "cube"],
    grade="Kindergarten",
    title="Addition - add more",
    ican="I can start with a group, add more and find how many now.",
    ccss="K.OA.A.2",
    wrm="WRM Year 1 · Autumn Block 2 · Step 9",
    warm_domains=["Compare", "Words", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Circle the <b>smaller</b> number.{choices([9, 4])}', a="4", slide="Which is smaller: 9 or 4?"),
             high=dict(q=f'Circle the <b>biggest</b> number.{choices([14, 11, 19])}', a="19", slide="Which is biggest: 14, 11 or 19?")),
        dict(low=dict(q=f'Circle the number <b>six</b>.{choices([9, 6, 2])}', a="6", slide="Which number is six: 9, 6 or 2?"),
             high=dict(q=f'Circle the number <b>thirteen</b>.{choices([30, 13, 3])}', a="13", slide="Which number is thirteen: 30, 13 or 3?")),
        dict(low=dict(q=f'Circle the <b>rectangle</b>.<div class="vis">{wshapes("tri", "rect", "circle")}</div>', a="the rectangle (2nd shape)", slide="Circle the rectangle."),
             high=dict(q=f'Circle the shape that is <b>not</b> a circle.<div class="vis">{wshapes("circle_s", "tri_thin", "circle")}</div>', a="the thin triangle (2nd shape)", slide="Circle the shape that is not a circle.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> pencil.<div class="vis">{wpencils(130, 200)}</div>', a="the top pencil", slide="Circle the shorter pencil."),
             high=dict(q=f'Circle the <b>shortest</b> pencil.<div class="vis">{wpencils(150, 90, 200)}</div>', a="the middle pencil", slide="Circle the shortest pencil.")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{svg.track(["6", "7", ""], w=56, h=50)}</div>', a="8", slide="Start at 6. Count on: 6, 7, ___"),
        dict(q=f'How many altogether?<div class="vis">{tf2(4, 3)}</div><p class="big">{SBOX}</p>', a="7", slide="4 red and 3 yellow. How many altogether?"),
        dict(q=f'Write the missing number.<div class="vis">{nline(lo=5, hi=8, blanks=(7,), unit=60)}</div>', a="7", slide="Which number is missing on the number line?"),
    ],
    intro=dict(
        vocab=[("more", "a bigger amount"), ("add", "put more with it"), ("now", "how many at the end")],
        svg=ftn_rows("counter", 3, 2, col=RED, col2=YEL, write=False),
        rule="Start with the first group. Add more. Count on to find how many now.",
        stem="First there were ___. Then ___ more. Now there are ___.",
    ),
    ido=[
        dict(prompt="3 birds on a tree. 2 more birds come.", svg=ftn_rows("bird", 3, 2, col=BLU, col2="#7fb3ff"),
             work=add_sent(), a="First 3. Then 2 more. Now there are 5. 3 + 2 = 5",
             notes="DO: Point to the First box: 'First there were 3 birds.' Point to the Then box: 'Then 2 more birds flew onto the tree.' Point to the Now box: 'Now there are 5 birds.' Write 3 + 2 = 5. SAY: '3 add 2 more is equal to 5.'"),
        dict(prompt="Start with 3. Add 3 more.", svg=tf2(3, 3, write=True),
             work=add_sent(), a="3 + 3 = 6",
             notes="DO: Put 3 red counters on the frame. SAY: 'First there are 3.' Add 3 yellow, one at a time, counting on: '4, 5, 6.' Do not clear the frame and start at 1. 'Now there are 6. 3 + 3 = 6.'"),
        dict(prompt="4 children play. 2 more come. Jump on the number line.", svg=nline(4, 2, circles=(4, 6), write=True),
             work=add_sent(), a="4 + 2 = 6",
             notes="DO: Find 4 and put your finger on it. SAY: 'First there are 4.' Make 2 jumps, counting the jumps: '1, 2.' Read where you land: 6. 'Now there are 6. 4 + 2 = 6.' Start on 4, never on 0."),
    ],
    wedo=[
        dict(prompt="7 children sit at a table. 2 more sit down.", svg=tf2(7, 2, write=True),
             work=add_sent(), a="7 + 2 = 9",
             notes="ASK: 'How many first? How many more? How many now?' Count on from 7: '8, 9.' Partners say: 'First there were 7. Then 2 more. Now there are 9.'"),
        dict(prompt="Tell the story. Write the number sentence.", svg=beads(4, 1),
             work=add_sent(), a="First there were 4. Then 1 more. Now there are 5. 4 + 1 = 5",
             notes="DO: Use a bead string or rekenrek. Slide 4 red beads across: 'First 4.' Slide 1 yellow bead: 'Then 1 more.' 'Now 5.' Partners tell the story, then write 4 + 1 = 5."),
        dict(prompt="Start on 7. Jump 3 more.", svg=nline(7, 3, circles=(7,), lo=2, write=True, unit=60, fs=40),
             work=add_sent(), a="7 + 3 = 10",
             notes="ASK: 'Where do we start?' Point to 7. 'Make 3 jumps.' Count the jumps, not the numbers: '1, 2, 3.' 'Where do we land?' 10. 7 + 3 = 10."),
        dict(prompt="Mo has 4 stickers. Mo gets some more. Now Mo has 7. How many more?", svg=nline(4, 3, circles=(4, 7), lo=2, write=True, unit=60, fs=40),
             work=f'<p class="frame">4 + {BOX} = 7</p>', a="3 more. 4 + 3 = 7",
             notes="ASK: 'How many first?' 4. 'How many now?' 7. 'How many jumps from 4 to 7?' Count the jumps: 1, 2, 3. Mo got 3 more. 4 + 3 = 7."),
    ],
    youdo=[
        dict(stars=1, prompt="2 frogs. 4 more frogs jump in. How many now?", svg=ftn_rows("frog", 2, 4, now=False),
             work=add_sent(), a="6 frogs. 2 + 4 = 6"),
        dict(stars=1, prompt="5 children on the bus. 2 more get on. How many now?", svg=ftn_rows("child", 5, 2, now=False, col=BLU, col2="#e85d9a"),
             work=add_sent(), a="7 children. 5 + 2 = 7"),
        dict(stars=1, prompt="6 counters. Add 1 more.", svg=tf2(6, 1, write=True),
             work=add_sent(), a="6 + 1 = 7"),
        dict(stars=2, prompt="Mo has 4 coins. Ben gives Mo 5 more. How many now?", svg=ftn_rows("coin", 4, 5, now=False),
             work=add_sent(), a="9 coins. 4 + 5 = 9"),
        dict(stars=2, wide=True, prompt="Start on 3. Jump 4 more.", svg=nline(circles=(3,), write=True, unit=60, fs=36),
             work=add_sent(3, 4), a="7. 3 + 4 = 7"),
        dict(stars=2, wide=True, prompt="Start on 6. Jump 3 more.", svg=nline(circles=(6,), write=True, unit=60, fs=36),
             work=add_sent(6, 3), a="9. 6 + 3 = 9"),
        dict(stars=3, prompt="Kim has 3 coins. Mum gives Kim some more. Now Kim has 8. Draw more to make 8.", svg=tf2(3, write=True),
             work=f'<p class="frame">3 + {BOX} = 8</p>', a="5 more. 3 + 5 = 8"),
        dict(stars=3, prompt="5 counters. 0 more. Tiny says now there are 6. Is Tiny right?", svg=tf2(5, write=True),
             work=yes_no() + add_sent(5, 0), a="No. 5 + 0 = 5. Adding 0 changes nothing"),
    ],
    exit=[
        dict(wide=True, prompt="First there were 6. Then 2 more. How many now?", svg=tf2(6, 2),
             work=f'<p class="frame">6 + {BOX} = {BOX}</p>', a="6 + 2 = 8"),
        dict(wide=True, prompt="Start on 5. Jump 3 more. Where do you land?", svg=nline(circles=(5,), lo=2, write=True, unit=60, fs=40),
             work=f'<p class="frame">5 + 3 = {BOX}</p>', a="8. 5 + 3 = 8"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 9 · Addition - add more"
L["guide_url"] = "https://drive.google.com/file/d/13DTPjpWjhM99SuIx1QgxxRTHOhIYnt1p/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding more means starting with a group and making it bigger: “First there were ___. Then ___ more were added. Now there are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> count on from the first number, do not start again at 1. On the number line, start on the first number, not on 0.</div>
<h4>Key model</h4><p>Ten frame: the first group in red, the more in yellow. Then the number line: jumps from the start number.</p>
<h4>Avoid</h4><p>Clearing the frame and recounting from 1. Jumps that start at 0. “Add together” (2 groups) was yesterday: today one group grows.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: compare, number words, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on from a number: 6, 7, 8.</li><li>Add 2 groups together (yesterday): 4 + 3 = 7.</li><li>Read a 0 to 10 number line.</li></ul>
<div class="dnm"><b>Gate:</b> if a child must recount a set from 1 to say how many, or cannot find a number on the 0 to 10 line, secure that first. Run the TA pre-teach: 3 red counters, then add 3 yellow.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = a bigger amount</li><li><b>add</b> = put more with it</li><li><b>now</b> = how many at the end (altogether)</li></ul>
<h4>Teacher words</h4><ul><li>“How many were there first?”</li><li>“How many more are added?”</li><li>“Count on. Do not start again at 1.”</li><li>“How many are there now?”</li><li>“What is the addition sentence?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it (first, then, now), write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show the first group. Say how many.</li><li>Add more in a second colour.</li><li>Count on the new ones: do not restart at 1.</li><li>Say the first, then, now story.</li><li>Write first + more = now.</li><li>Then the number line: start on the first number and jump.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start as one of the more (3 then “3, 4”):</b> “You already have 3. The next one is 4.”</li><li><b>Recounts from 1:</b> cover the first group. “That is 5. Count on: 6, 7.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “First there were ___.” Partner B says “Then ___ more. Now there are ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Number line jumps start at 0:</b> “Find and point to the first number. Now jump.”</li><li><b>Missing part guessed (Mo):</b> “How many first? How many now? Count the jumps between.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers (3 + 1) on a ten frame first, then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, two-colour counters and a 0 to 10 number line on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: add more on a ten frame, count on, complete ___ + ___ = ___. Leave the number line and the ★★★ questions until adding more on the frame is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>First 6, then 2 more: 6 + 2 = 8. Shows: adds more and writes the sentence.</li><li>Start on 5, jump 3: land on 8. Shows: jumps from the start number, not from 0.</li></ul>
<h4>Show call</h4><p>Show 4 red counters on a ten frame, then add 3 yellow: “Tell me the first, then, now story. What is the addition sentence?” (4 + 3 = 7)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“First there were ___. Then ___ more. Now there are ___.” “___ + ___ = ___.”</p><h4>Support</h4><p>Ten frames, two-colour counters and a 0 to 10 number line on the tables. Students can draw in the empty Now boxes and on the number lines.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: find both numbers on the number track to compare; say the number word together, then find it; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on from a number, not from 1.", say="“Start at 6. Count on: 7, 8.”", ell="Teach “count on”: tap your head for 6, then hold up a finger for each new number. Students echo: “6, 7, 8.”",
        tier2="Use a number track and point to each number. Cover 1 to 5 with a card so they start at 6.", watch="Starting again at 1. Response: “6 is already said. Put your finger on 6. What comes next?”"),
    _gd(point="Add 2 groups together (yesterday's lesson).", say="“How many red? How many yellow? How many altogether?”", ell="Point and say “red”, “yellow”, “altogether” (sweep your hand round both). Frame: “There are ___ altogether.”",
        tier2="Put real red and yellow counters on the frame and touch each one once.", watch="Saying only one part (4). Response: “That is the red part. Count the yellow too. How many altogether?”",
        stuck="Revisit yesterday: combine 2 groups on a ten frame."),
    _gd(point="Read a 0 to 10 number line.", say="“Point to 6. What comes next?”", ell="Say “number line” and run your finger along it. Frame: “After 6 comes ___.”",
        tier2="Count along the line together, touching each mark. Forced choice: “Is it 7 or 9?”", watch="Writing 9 (skipping a mark). Response: “Touch each number. 5, 6, then?”",
        stuck="Gate: if a child cannot find numbers on the 0 to 10 line, label a line together before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Adding more: start with a group, add more, find how many now.", ell="Pre-teach 3 words only: more, add, now. Act it out: hold 3 cubes, add 2 more, “now 5.”",
                       student="“First there were ___. Then ___ more. Now there are ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: first counters in red, the more in yellow, on a real ten frame. Do not clear and recount.")
for p, g in zip(L["ido"], [
    _gd(point="A first, then, now story: one group gets bigger.", say="“First there were 3. Then 2 more. Now there are 5.”", student="“First there were 3 birds. Then 2 more. Now there are 5.”",
        ell="Point to each box as you say First, Then, Now; students echo.", tier2="Act it out with 3 students, then 2 more join.",
        watch="Counting the 2 new birds as the answer. Response: “2 came. How many birds are on the tree now?”"),
    _gd(point="Add more on a ten frame: count on from the first number.", say="“First 3. Count on: 4, 5, 6.”", student="“3 + 3 = 6.”",
        ell="Say “add” as you drop each yellow counter; students say the counting-on numbers with you.", tier2="Students put real red and yellow counters on their own frame as you do it.",
        watch="Clearing the frame and counting from 1. Response: “You already have 3. Keep going.”"),
    _gd(point="Number line: start on the first number, then jump.", say="“Find 4. Make 2 jumps. Where do you land?”", student="“4 + 2 = 6.”",
        ell="Make a hop with your hand for each jump and say “jump”. Frame: “I start on 4. I land on 6.”", tier2="Use a floor number line: a student stands on 4 and takes 2 big steps.",
        watch="Starting at 0: 2 jumps from 0 land on 2, not 6. Response: “Point to 4 first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add more on a ten frame: count on.", say="“How many first? How many more? How many now?”", ell="Partners say the story together, then one alone.",
        tier2="Cover the 7 red with your hand: “That is 7.” Then touch the yellow: “8, 9.”", watch="Saying “7, 8” for 2 more (counting the 7 again). Response: “7 is already there. Touch the first yellow: 8.”"),
    _gd(point="Tell a first, then, now story from a bead string.", say="“How many first? How many moved across?”", ell="Slide the beads as you say “first”, “then”, “now”. Students echo each word with the slide gesture.",
        tier2="Use a real bead string or rekenrek.", student="“First there were 4. Then 1 more. Now there are 5.”",
        watch="Writing 4 + 5 (writing the now as the more). Response: “How many moved across? Just 1. So 4 + 1.”"),
    _gd(point="Number line: jump from the start number.", say="“Where do we start? How many jumps? Where do we land?”", ell="Frame: “I start on 7. I jump 3. I land on ___.” Choral, then partner.",
        tier2="Draw the jumps with a finger first, then with a pencil. Say “1, 2, 3” on each arc.", watch="Counting the start number as a jump. Response: “Count the jumps, not the numbers. The first jump lands on 8.”"),
    _gd(point="Find how many more: count the jumps between first and now.", say="“How many first? How many now? How many jumps?”", ell="Teach “some more” means we do not know yet. Frame: “Mo got ___ more.”",
        tier2="Give 4 cubes and ask them to add cubes until there are 7, counting on.", watch="Writing 7 or 11 in the box. Response: “Mo has 7 now. How many did Mo get? Count the jumps.”",
        stuck="Build 4 on a ten frame and add counters until there are 7.", reveals="Can find an unknown amount added. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="First, then, now: draw or write how many now.", steps="1. Count the first frogs: 2. 2. Count the frogs that jump in: 4. 3. Count on from 2: “3, 4, 5, 6.” 4. Write 2 + 4 = 6.",
        tell="“Find the first frogs. Then count on the more. Do not start at 1 again.”", ell="Point to “frogs” and “jump in”; do a jump with your hand. Frame: “Now there are ___ frogs.”",
        tier2="Use real counters: 2, then 4 more.", watch="Writing 4 (only the new frogs). Response: “How many frogs are in the pond now, all of them?”"),
    _gd(point="Count on from 5.", steps="1. Say the first number: 5. 2. Count on the children getting on: “6, 7.” 3. Write 5 + 2 = 7.",
        tell="“Say 5 in your head. Then count on 2 more on your fingers.”", watch="Counting all 7 from 1. Response: “There are 5. Count on: 6, 7.”", ell="Point: on the bus, getting on.",
        tier2="Give a ten frame with 5 counters already on it; they add 2 more."),
    _gd(point="Add 1 more: the next number.", say="“1 more than 6 is?”", steps="1. Count the counters: 6. 2. Add 1 more. 3. Say the next number: 7. 4. Write 6 + 1 = 7.",
        tell="“1 more is the next number when you count.”", ell="Hold up 1 finger and say “one more”. Frame: “1 more than 6 is ___.”",
        tier2="Point to 6 on a number track and move one step.", watch="Writing 6 + 1 = 6 or 8. Response: “Put 1 more counter on. Count on: 7.”"),
    _gd(point="★★ Story with coins: count on from 4.", ell="Read the story aloud twice. Point to Mo's coins, then Ben's.", tier2="Use real coins or counters.",
        steps="1. How many first? Mo has 4. 2. How many more? Ben gives 5. 3. Count on from 4: “5, 6, 7, 8, 9.” 4. Write 4 + 5 = 9.",
        tell="“Find who has coins first. Then find how many more Mo gets.”", watch="Writing 5 + 4 or 4 + 5 = 10 from losing count. Response: “Show 5 fingers. Say 4, then count one per finger.”"),
    _gd(point="★★ Number line: draw the jumps from 3.", steps="1. Put your finger on 3. 2. Draw 4 jumps, saying “1, 2, 3, 4.” 3. Read where you land: 7. 4. Write 3 + 4 = 7.",
        tell="“Start on 3, not on 0. Count the jumps, not the numbers.”", ell="Make a hop with your hand for each jump. Frame: “I start on 3. I land on ___.”",
        tier2="Use a floor number line or a counter that hops along the line first.", watch="Jumping from 0: “Put your finger on 3 first.”"),
    _gd(point="★★ Number line: draw the jumps from 6.", steps="1. Put your finger on 6. 2. Draw 3 jumps, saying “1, 2, 3.” 3. Read where you land: 9. 4. Write 6 + 3 = 9.",
        tell="“The first jump goes to 7. Do not count 6 as a jump.”", ell="Students say each jump aloud with a hop gesture: “1, 2, 3.”",
        tier2="Cover the numbers before 6 with a card so they start in the right place.", watch="Counting 6 as the first jump, landing on 8. Response: “The first jump lands on 7. Count the jumps.”"),
    _gd(point="★★★ Missing amount: draw more to make 8.", tier2="Add counters one at a time, counting on: 4, 5, 6, 7, 8.", reveals="Can find how many were added. Skip if overloaded.",
        steps="1. Kim has 3 first. 2. Draw counters one at a time, counting on: “4, 5, 6, 7, 8.” 3. Count the new counters: 5. 4. Write 3 + 5 = 8.",
        tell="“Stop drawing when you reach 8. Then count only the new ones.”", ell="Point to “some more” and “now Kim has 8”. Frame: “Mum gave Kim ___ more.”",
        watch="Writing 8 in the box. Response: “8 is how many now. How many did Mum give? Count the new ones.”"),
    _gd(point="★★★ Adding 0 changes nothing.", student="“Tiny is wrong. 5 + 0 = 5. None were added.”", reveals="Understands zero as no change. Skip if overloaded.",
        steps="1. Count the counters: 5. 2. How many more? 0, none. 3. So now there are still 5. 4. Circle no and write 5 + 0 = 5.",
        tell="“0 more means you add nothing. Look: did the counters change?”", ell="Show an empty hand and say “zero, nothing”. Frame: “Tiny is wrong. Now there are ___.”",
        tier2="Hold 5 cubes, pretend to add from an empty hand, count again: still 5.", watch="Agreeing with Tiny (thinking add always means 1 more). Response: “How many did we add? 0. Did it get bigger?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add more and record the sentence.", reveals="Writes 6 + 2 = 8. Students who write 6 + 8 or 2 need tomorrow's pre-teach.",
        ell="Read the question aloud. Point to First and Then. Students may say the answer before writing.", tier2="Keep a ten frame and counters on the table; read the question twice.",
        watch="Writing 6 + 8 (putting the now in the more box). Note it; do not correct during the exit ticket."),
    _gd(point="Number line: jump from the start, not from 0.", reveals="Lands on 8. Students who answer 3 started at 0.",
        ell="Read “start on 5” and “jump 3” aloud and show the hop gesture once.", tier2="Read aloud; allow a finger on the line for each jump.",
        watch="Answering 3 or 7 (started at 0 or counted 5 as a jump). Note it for tomorrow's pre-teach."),
]): p["guide"] = g
