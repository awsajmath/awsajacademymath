"""Kindergarten · Subtraction - take away cross out (How many left).
Sources: WRM Y1 Autumn Block 2 Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are our own: rows of things with the ones taken
away crossed out, ten frames with counters crossed out. No − sign yet (WRM: the next step). Year build yb01."""
import svg
from lessons import _gd
from defs.k_number_bonds_to_10 import pw
from defs._k_w09 import tfn
from defs._yb01 import (warrow, group, w4, wpics, wshape, wcmp, wtens, take_row, plain_row, vis, big, fr, frs, choices, TF, beside)

NOW = fr("Now there are {B}.")


W4, WARM = w4([
    wpics("star", 7, "stars"),
    wshape("triangle", ("square", "circle", "tri"), "the triangle (on the right)"),
    wcmp("biggest", [13, 20, 8], 20),
    wtens(7),
])

L = dict(
    id="K_Subtraction_take_away_cross_out", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "objects", "partwhole"],
    grade="Kindergarten",
    title="Subtraction - take away cross out (How many left)",
    ican="I can take away by crossing out and count how many are left.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 14",
    warm_domains=["Counting", "Shape", "Compare", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count the apples.{vis(group("apple", 6, s=44, per=3))}{big("{B}")}', a="6", slide="Count the apples."),
        dict(q=f'Find the whole.{vis(svg.part_whole(None, [3, 2], r=24))}', a="5", slide="The parts are 3 and 2. Find the whole."),
        dict(q=f'Find the other part.{vis(svg.part_whole(4, [3, None], r=24))}', a="1", slide="The whole is 4. One part is 3. Find the other part."),
    ],
    intro=dict(
        vocab=[("take away", "some go away"), ("left", "still there"), ("whole", "all of them at the start")],
        svg=take_row(5, 3, "bird", s=74, gap=16),
        rule="Cross out the ones that go. Count the ones left.",
        stem="First there were ___. Then ___ were taken away. Now there are ___.",
    ),
    ido=[
        dict(prompt="5 birds. 3 fly away. Complete the sentence.", svg=take_row(5, 3, "bird"),
             work=NOW, a="Now there are 2. (First there were 5. Then 3 were taken away.)",
             notes="Count all 5. Cross out 3, one at a time. Count only the birds left: 2."),
        dict(prompt="7 apples. 5 are eaten. Cross out 5 apples. Count how many are left.", svg=plain_row(7, "apple", write=True),
             work=NOW, a="Cross out 5. First 7, then 5 taken away, now 2.",
             notes="Cross out 5 apples from the end, saying 1, 2, 3, 4, 5. Count the apples left: 2."),
        dict(prompt="8 counters. Cross out 5. Count how many are left.", svg=plain_row(8, col="white", write=True).replace("<circle ", '<circle data-cell="0" '),
             work=NOW, a="Cross out 5. Now there are 3.",
             notes="Cross out 5 counters. Cover them with your hand. Count what is left: 3."),
    ],
    wedo=[
        dict(prompt="6 children on the bus. 2 get off. Complete the sentence.", svg=take_row(6, 2, "child"),
             work=NOW, a="Now there are 4. (First there were 6. Then 2 were taken away.)",
             notes="The crossed-out children got off the bus. Count the children still on: 4."),
        dict(prompt="7 cars. 2 drive away. Laith says now there are 9. Circle True or False.", svg=take_row(7, 2, "car"),
             work=TF, a="False. Now there are 5.",
             notes="Laith counted on. Take away means fewer. Count only the cars left: 5."),
        dict(prompt="8 counters. 3 are taken away. Complete the sentence.", svg=tfn(8, take=3, cell=52),
             work=NOW, a="Now there are 5. (First there were 8. Then 3 were taken away.)",
             notes="The crossed-out counters are gone. Count the counters left: 5."),
        dict(prompt="10 counters. 4 are taken away. Complete the sentence.", svg=tfn(10, take=4, cell=52),
             work=NOW, a="Now there are 6. (First there were 10. Then 4 were taken away.)",
             notes="A full ten frame is 10. Cross out 4. Count what is left: 6."),
    ],
    youdo=[
        dict(stars=1, prompt="5 frogs. 1 jumps away. Complete the sentence.", svg=take_row(5, 1, "frog"),
             work=NOW, a="Now there are 4. (First there were 5. Then 1 was taken away.)"),
        dict(stars=1, prompt="6 balls. 3 are taken away. Complete the sentence.", svg=take_row(6, 3, "ball"),
             work=NOW, a="Now there are 3. (First there were 6. Then 3 were taken away.)"),
        dict(stars=1, prompt="4 bears. 2 are taken away. Count how many are left.", svg=take_row(4, 2, "bear"),
             work=NOW, a="Now there are 2."),
        dict(stars=2, prompt="9 apples. 4 are eaten. Cross out 4 apples. Count how many are left.", svg=plain_row(9, "apple", write=True),
             work=NOW, a="Cross out 4. First 9, then 4 taken away, now 5."),
        dict(stars=2, prompt="9 counters. 6 are taken away. Complete the sentence.", svg=tfn(9, take=6, cell=52),
             work=NOW, a="Now there are 3. (First there were 9. Then 6 were taken away.)"),
        dict(stars=2, prompt="7 cookies. 6 are eaten. Cross out 6 cookies.", svg=plain_row(7, "cookie", write=True),
             work=NOW, a="Cross out 6. Left: 1 cookie."),
        dict(stars=3, prompt="8 candies. 3 are eaten. Khadija says 5 are left. Circle True or False.", svg=take_row(8, 3, "sweet"),
             work=TF, a="True. 8 take away 3 leaves 5."),
        dict(stars=3, prompt="2 were taken away. Now there are 3. Find how many there were first.", svg=take_row(5, 2, "counter"),
             work=fr("First: {B}"), a="5. Count all of them, crossed out too: 3 left and 2 taken away is 5."),
    ],
    exit=[
        dict(prompt="6 cookies. Cross out 4. Count how many are left.", svg=plain_row(6, "cookie", write=True),
             work=NOW, a="Cross out 4. Now there are 2."),
        dict(wide=True, prompt="First there were 5. Then 3 were taken away. Complete the sentence.", svg=take_row(5, 3, "counter"),
             work=NOW, a="2"),
    ],
)
L["student_intro"] = "In this lesson we will take away by crossing out. Then we count how many are left."

# ---------- Guide D (Y1 Aut B2 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 14 · Subtraction: take away / cross out (How many left?)"
L["guide_url"] = "https://drive.google.com/file/d/1FiQqlRoAo6kfHYnUdMqmqdegJGf7EySb/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Subtraction can mean taking away: start with the whole, cross out the part that goes, and count how many are left: “First there were ___. Then ___ were taken away. Now there are ___.”</p>
<div class="dnm"><b>Do not miss:</b> count only the ones NOT crossed out. The answer is what is left, never the whole. Narrate every removal: “they are in my hand, not on the tree.”</div>
<h4>Key model</h4><p>Real objects taken away, then crossing out on a picture; the First, Then, Now stem.</p>
<h4>Avoid</h4><p>The − sign and “equals”: that is the next step. Say the story in words today.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), compare (last month), tens (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a set to 10: 6 apples.</li><li>Whole and part: the whole is 5.</li><li>Find the other part: the whole is 4, one part is 3, the other part is 1.</li></ul>
<div class="dnm"><b>Gate:</b> if children cannot count a set or name the whole, stay here. Run the instructional assistant pre-teach “pirate treasure”: take some coins away, count what is left.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>take away</b> = some go away</li><li><b>left</b> = still there</li><li><b>whole</b> = all of them at the start</li></ul>
<h4>Teacher words</h4><ul><li>“How many are there to start with: the whole?”</li><li>“Cross out the ones that are taken away.”</li><li>“How many are left now?”</li><li>“Tell me the story: First … Then … Now …”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Act it out with counters first, then cross out on paper.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count the whole set.</li><li>Take away a part with real counters: “in my hand”.</li><li>Count how many are left.</li><li>Say First, Then, Now together.</li><li>On a picture: cross out the part that goes, one at a time.</li><li>Count only the ones not crossed out.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the crossed-out ones:</b> “Those are taken away. Count only the ones left.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A takes some counters away. Partner B says “First there were ___. Then ___ were taken away. Now there are ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Gives the whole (7) as the answer:</b> cover the crossed ones with a hand: “How many now?”</li><li><b>Counts on (Laith's 9):</b> “Take away means fewer. Is 9 more or fewer than 7?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: cross out, count what is left, say First, Then, Now. Leave the ★★★ reasoning problems until crossing out is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 cookies, cross out 4: 2 left. Shows: crosses out and counts what is left.</li><li>First 5, then 3 taken away: now 2. Shows: uses the First, Then, Now stem.</li></ul>
<h4>Show call</h4><p>Show 7 birds with 4 crossed out: “Now there are 3. True or false? How do you know?” (True: 7 take away 4 leaves 3.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“First there were ___. Then ___ were taken away. Now there are ___.”</p><h4>Support</h4><p>Counters, ten frames and a cup to hide the ones taken away.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is the biggest.”",
    tier2="Touch each star once; trace each shape with a finger; find the 3 numbers on a number track; slide a finger along each rod: “10.”")
CT = lambda n: {"k": "counters", "n": n}
OBJ_KINDS = ("apple", "ball", "car", "teddy", "star", "flower", "fish", "cup", "spoon", "cube", "sock", "leaf")
OB = lambda kind, n, color=None: ({"k": "objects", "items": [dict(kind=kind, n=n, **({"color": color} if color else {}))]} if kind in OBJ_KINDS else {"k": "counters", "n": n})
TFK = lambda n: {"k": "tenframe", "count": n}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the apples.", steps=["Touch each apple once.", "Say the numbers: 1, 2, 3 ...", "The last number is how many: 6.", "Write 6."],
        tools=[OB("apple", 6, "red"), CT(6)],
        point="Count a set: one number for each apple. The last number we say is how many.", ell="Frame: “There are 6 apples.”", tier2="Cross off each apple with a finger as you count.",
        watch="Counting an apple twice. Response: “Touch each one once.”"),
    _gd(intro="In this problem the parts are 3 and 2. We find the whole.", steps=["Point to the parts: 3 and 2.", "Count on from 3: 4, 5.", "Write 5 in the whole."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
        point="The whole is all of it, before any are taken away.", ell="Big circle gesture for “whole”. Frame: “The whole is 5.”", tier2="Build 5 counters; split them into 3 and 2; push them back together.",
        watch="Writing 3 or 2. Response: “The whole is all of them. Put the parts together.”"),
    _gd(intro="In this problem the whole is 4 and one part is 3.", steps=["The whole is 4.", "One part is 3.", "3 and ___ make 4: 1.", "Write 1."],
        tools=[{"k": "partwhole", "whole": 4, "parts": [3, "?"], "answer": 1}, CT(4)],
        point="Whole and part: what is left when 3 of the 4 go is the other part.", ell="Frame: “The other part is 1.”", tier2="Hold 4 counters; hide 3 in your hand; count what is left.",
        watch="Writing 7 (adding). Response: “There are only 4. Can a part be 7?”",
        stuck="Gate: if whole and part are not secure, run the instructional assistant pre-teach before crossing out."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: take away, left, whole.",
                       point="Take away: start with the whole, some go, count what is left. Crossing out shows the ones that are gone.",
                       ell="Pre-teach 3 words: take away (push counters off the table), left (point to what is still there), whole (sweep all).",
                       student="“First there were ___. Then ___ were taken away. Now there are ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: real counters on a ten frame, slide some away into a cup, then cross out on paper.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we have 5 birds. 3 fly away.",
        steps=["Count all the birds: 5. “First there were 5.”", "Point to each crossed-out bird: 3. “Then 3 were taken away.”", "Count only the birds left: 2.", "Say: “Now there are 2.”"],
        tools=[OB("bird", 5), CT(5)],
        point="The crossed-out birds flew away. They are gone, so we do not count them.", say="“The 3 birds are not on the tree now. Count only the birds left.”", student="“Now there are 2.”",
        ell="Flap your arms for “fly away”. Students echo each line of the stem.", tier2="Put 5 counters on the birds; slide 3 off into a cup.",
        watch="Saying 5 (the whole). Response: “Cover the crossed ones. How many now?”"),
    _gd(intro="In this problem we have 7 apples. 5 are eaten.",
        steps=["Count all the apples: 7.", "Cross out 5 apples, one at a time: 1, 2, 3, 4, 5.", "Count the apples not crossed out: 2.", "Complete the 3 sentences."],
        tools=[OB("apple", 7, "red"), CT(7)],
        point="Cross out one apple for each one eaten. The apples left are the answer.", say="“Cross out one, say one. Cross out the next, say two.”", student="“First there were 7. Then 5 were taken away. Now there are 2.”",
        ell="Mime eating an apple for “eaten”. Point and say “left” for the apples still there.", tier2="Give 7 counters to remove first, then cross out.",
        watch="Crossing out 6 or 4. Response: “Say a number for each cross: 1, 2, 3, 4, 5. Stop at 5.”"),
    _gd(intro="In this problem we cross out 5 of 8 counters.",
        steps=["Count all the counters: 8.", "Cross out 5.", "Cover the crossed ones with your hand.", "Count what is left: 3."],
        tools=[TFK(8), CT(8)],
        point="Covering the crossed-out counters shows only what is left.", say="“Cross out 5. Cover them. How many are left?”", student="“Now there are 3.”",
        ell="Frame: “Now there are ___.” Point to “left” on the vocab card.", tier2="Real counters: take 5 away into a cup.",
        watch="Counting all 8 again. Response: “The crossed ones are gone. Count the ones left.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 6 children are on the bus. 2 get off.",
        steps=["Count all the children: 6.", "Count the crossed-out children: 2. They got off.", "Count the children still on: 4.", "Count how many are left."],
        tools=[OB("child", 6), CT(6)],
        point="Getting off the bus is taking away. The children still on the bus are left.", say="“First there were 6. Then 2 got off. How many are still on?”",
        ell="Act it out: 6 students sit on chairs, 2 stand up and walk away.", tier2="Use 6 counters on a drawn bus; move 2 off.",
        watch="Counting the 2 that got off. Response: “They got off. Are they still on the bus?”"),
    _gd(intro="In this problem 7 cars. 2 drive away. Laith says 9.",
        steps=["Count all the cars: 7.", "2 drive away: are there more or fewer now? Fewer.", "Count the cars left: 5.", "Circle False. Say: “Now there are 5.”"],
        tools=[OB("car", 7), CT(7)],
        point="Take away makes fewer: the answer is less than 7, so 9 cannot be right.", say="“Take away means fewer. Is 9 more or fewer than 7?”", student="“False. Now there are 5.”",
        ell="Thumbs down for false. Frame: “Laith is wrong. Now there are ___.”", tier2="Forced choice: “Are there 9 or 5 cars left?”",
        watch="Agreeing with Laith. Response: “Did cars come or go? Count the cars left.”"),
    _gd(intro="In this problem a ten frame has 8 counters. 3 are taken away.",
        steps=["Count all the counters: 8.", "Find the 3 crossed out.", "Count the counters left: 5.", "Count how many are left."],
        tools=[TFK(8), CT(8)],
        point="On a ten frame, the counters left are easy to see: 5 is the top row.", say="“Which are taken away? How many are left?”",
        ell="Partners say the stem together, then one alone.", tier2="Put real counters on the frame; take 3 off.",
        watch="Counting the empty squares. Response: “Count counters, not squares. Only the ones not crossed out.”"),
    _gd(intro="In this problem a full ten frame: 10 counters. 4 are taken away.",
        steps=["A full ten frame is 10.", "Find the 4 crossed out.", "Count the counters left: 6.", "Count how many are left."],
        tools=[TFK(10), CT(10)],
        point="Start with the whole: 10. Taking 4 away leaves 6.", say="“First 10. Then 4 taken away. Now?”",
        ell="Frame: “First there were 10.” Choral, then partner.", tier2="Real counters on a ten frame; remove 4 into a cup.",
        watch="Writing 4 as the answer. Response: “4 were taken away. How many are LEFT?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 5 frogs. 1 jumps away.", point="Take away 1: the frogs left are 1 fewer.",
        steps=["Count all the frogs: 5.", "1 is crossed out.", "Count the frogs left: 4.", "Count how many are left."],
        tools=[OB("frog", 5), CT(5)], tell="“Count only the frogs that are not crossed out.”",
        ell="Jump your hand for “jumps away”. Frame: “Now there are ___.”", tier2="Put counters on the frogs; take 1 off.",
        watch="Writing 5. Response: “1 jumped away. Is it still here?”"),
    _gd(intro="In this problem 6 balls. 3 are taken away.", point="Cross-outs are gone: half of the balls are left.",
        steps=["Count all the balls: 6.", "Count the crossed out: 3.", "Count the balls left: 3.", "Count how many are left."],
        tools=[OB("ball", 6), CT(6)], tell="“First is all of them. Now is only the ones left.”",
        ell="Point to each line of the stem as you read it.", tier2="Cover the crossed balls with a card.",
        watch="Writing 6 in “Now”. Response: “Now means after. Count the ones left.”"),
    _gd(intro="In this problem 4 bears. 2 are taken away.", point="Count only what is left.",
        steps=["Look at the bears.", "Do not count the crossed-out bears.", "Count the bears left: 2.", "Write 2."],
        tools=[OB("teddy", 4), CT(4)], tell="“Crossed out means gone.”",
        ell="Frame: “Now there are 2.”", tier2="Use 4 real teddies or counters; take 2 away.",
        watch="Writing 4. Response: “Cover the crossed bears. How many now?”"),
    _gd(intro="In this problem 9 apples. 4 are eaten. You cross them out.", point="★★ Cross out one for each apple eaten, then count what is left.",
        steps=["Count all the apples: 9.", "Cross out 4, saying 1, 2, 3, 4.", "Count the apples not crossed out: 5.", "Count how many are left."],
        tools=[OB("apple", 9, "red"), TFK(9)], tell="“Cross out from the end. Say a number for each cross.”",
        ell="Mime eating for “eaten”. Frame: “Then 4 were taken away.”", tier2="Remove 4 real counters first, then cross out.",
        watch="Crossing out 5 or 3. Response: “Count your crosses. Is it 4?”"),
    _gd(intro="In this problem 9 counters. 6 are taken away.", point="★★ Many are taken away, so few are left: 3.",
        steps=["Count all the counters: 9.", "Count the crossed out: 6.", "Count the counters left: 3.", "Count how many are left."],
        tools=[TFK(9), CT(9)], tell="“Count the counters with no cross.”",
        ell="Partners read the stem to each other.", tier2="Real counters on a ten frame; take 6 off.",
        watch="Writing 6 in “Now”. Response: “6 went away. How many are left?”"),
    _gd(intro="In this problem 7 cookies. 6 are eaten. You cross them out.", point="★★ 6 of 7 eaten: only 1 cookie is left.",
        steps=["Count all the cookies: 7.", "Cross out 6.", "Count the cookie left: 1.", "Write 1."],
        tools=[CT(7), TFK(7)], tell="“Say “is” for 1 cookie: “Now there is 1 cookie.””",
        ell="Teach “there is” for 1 and “there are” for more than 1.", tier2="7 real counters; take away 6.",
        watch="Writing 7 or 6. Response: “Point to the cookie not crossed out. How many?”"),
    _gd(intro="In this problem 8 candies. 3 are eaten. Khadija says 5 are left.", point="★★★ Check Khadija: count the candies left.", reveals="Checks a claim by counting what is left. Skip if overloaded.",
        steps=["Count all the candies: 8.", "3 are crossed out.", "Count the candies left: 5.", "Khadija is right. Circle True."],
        tools=[CT(8), TFK(8)], tell="“Count first. Then decide true or false.”",
        ell="Thumbs up for true. Frame: “Khadija is right. There are 5 left.”", tier2="8 real counters; take 3 away; count.",
        watch="Circling False without counting. Response: “Count the candies left. Is it 5?”"),
    _gd(intro="In this problem 3 are left and 2 were taken away. How many were there first?", point="★★★ First means all of them: the ones left and the ones taken away.", reveals="Works back to the whole. Skip if overloaded.",
        steps=["Count the counters left: 3.", "Count the crossed out: 2.", "Count them all: 5.", "Write 5."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}, CT(5)], tell="“First is before any were taken away. Count all of them.”",
        ell="Frame: “First there were 5.” Point to all the counters.", tier2="Put the 2 back with the 3 and count.",
        watch="Writing 3 or 1. Response: “Before they were taken away, were they here too?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem 6 cookies. You cross out 4.", steps=["Count all: 6.", "Cross out 4.", "Count the cookies left: 2."], tools=[CT(6)],
        point="Cross out and count what is left.", reveals="2. Students who write 6 or 4 need tomorrow's pre-teach with real counters.",
        ell="Read the question aloud.", tier2="Read aloud; allow counters.", watch="Counting the crossed-out cookies. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we finish the story: 5, then 3 taken away.", steps=["Read the question: first 5, then 3 taken away.", "Count the counters left: 2.", "Write 2."], tools=[CT(5)],
        point="Use the First, Then, Now stem.", reveals="2. Students who write 5 gave the whole.",
        ell="Read the sentences aloud with the class.", tier2="Read aloud; let them cover the crossed counters.", watch="Writing 5 or 8. Note it for tomorrow."),
]): p["guide"] = g
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

# ---------- CCSS test gap (K OA test Q1): picture − picture = __ (branch tgaps) ----------
from defs._tgaps import cubes_minus
_p = dict(stars=2, prompt="5 cubes take away 4 cubes. Write the number sentence.", svg=cubes_minus(5, 4),
          work=fr("{B} − {B} = {B}"), a="5 − 4 = 1",
          guide=_gd(intro="In this problem we see 5 red cubes, take away 4 blue cubes.",
              point="★★ This is the assessment picture: cubes − cubes = ___. The − sign means take away. "
                    "Take 4 away from 5 and 1 is left, so 5 − 4 = 1.",
              steps=["Count the red cubes: 5. Write 5.", "Count the blue cubes: 4. Write 4.",
                     "Say: “5 take away 4.” Cross out 4 of the 5 red cubes.", "Count what is left: 1. Write 1."],
              tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
              tell="“The − sign means take away. Start with the first group.”",
              ell="Point to − and say “take away”. Frame: “5 take away 4 is 1.”",
              tier2="Build 5 cubes. Take 4 away into a cup. Count what is left. Then point to the picture.",
              watch="Writing 9 (adding the groups). Response: “− means take away. Are there more or fewer now?”"))
L["youdo"].insert(3, _p)   # the first ★★ always stays on the main sheet

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
_remove(L, "ido", [2])            # 8 counters, cross out 5: the same cross-out model as I Do 2 (apples)
_remove(L, "youdo", [2, 5, 6])     # bears, 9 counters, cookies: the same cross out and count as the ★ and ★★ kept
# QA (g6): the sheet builder sizes white shapes in a picture as write-in boxes; counters and ten-frame squares here are
# to cross out, not to write in, so they are drawn off-white (as in k_subtraction_take_away_how_many_left.py).
for _k in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        if _p.get("svg"):
            _p["svg"] = _p["svg"].replace('fill="white"', 'fill="#fffffe"')
# QA (g6): one-step take-away stories with the picture to cross out: no grid working area (the auto check saw "how many")
for _k in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _p["multistep"] = False

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
import html as _html, json as _json


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


PWT = lambda whole, gone: {"k": "partwhole", "whole": whole, "parts": [gone, "?"], "answer": whole - gone}
# birds, children, frogs: the picture-counter kind fell back to counters twice -> counters + the part-whole story
for sec, i, n, gone in (("ido", 0, 5, 3), ("wedo", 0, 6, 2), ("youdo", 0, 5, 1)):
    old = _html.escape(_json.dumps([CT(n), CT(n)]))
    assert old in str(L[sec][i]["guide"]), (sec, i)
    L[sec][i]["guide"] = str(L[sec][i]["guide"]).replace(old, _html.escape(_json.dumps([CT(n), PWT(n, gone)])), 1)
# exit: pre-load the story too
for i, (n, gone) in enumerate(((6, 4), (5, 3))):
    old = _html.escape(_json.dumps([CT(n)]))
    assert old in str(L["exit"][i]["guide"])
    L["exit"][i]["guide"] = str(L["exit"][i]["guide"]).replace(old, _html.escape(_json.dumps([CT(n), PWT(n, gone)])), 1)


def X(whole, gone, say, thing="counters"):
    """First / Then / Now with real things, then cross out on a drawing."""
    left = whole - gone
    return S(["First: put out " + str(whole) + " " + thing + ".", "Then: move " + str(gone) + " into a cup.", "Now: count the ones still out: " + str(left) + "."],
             ["Draw " + str(whole) + " circles.", "Cross out " + str(gone) + ", 1 at a time.", "Count only the ones not crossed out: " + str(left) + "."],
             say, [TFK(whole) if whole <= 10 else CT(whole), PWT(whole, gone)])


add_support(L, {
    "prereq": [
        S(["Put 6 apples (or counters) in a line.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Check off each dot as you count."], "“The last number tells how many: 6.”", [OB("apple", 6, "red")]),
        S(["Put 3 red and 2 blue counters on the 2 parts of a mat.", "Push them all up to the whole. Count: 5."], ["Draw 3 dots and 2 dots.", "Ring them all. Count: 5."], "“The whole is all of them: 3 and 2 is 5.”",
          [{"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}, {"k": "dotcards", "n": 5, "layout": "frame", "parts": [3, 2]}]),
        S(["Hold 4 counters.", "Hide 3 in your hand. Count what you still see: 1."], ["Draw 4 dots. Ring 3.", "Count the dot not ringed: 1."], "“3 and 1 make 4. The other part is 1.”",
          [{"k": "partwhole", "whole": 4, "parts": [3, "?"], "answer": 1}, TFK(4)]),
    ],
    "ido": [
        X(5, 3, "“First there were 5. Then 3 were taken away. Now there are 2.”", thing="toy birds (or counters)"),
        X(7, 5, "“Cross out 5, saying 1, 2, 3, 4, 5. 2 apples are left.”", thing="apples (or counters)"),
    ],
    "wedo": [
        S(["Line up 6 chairs: the bus. 6 children sit.", "2 children get off.", "Count who is still on the bus: 4."], ["Draw 6 stick people.", "Cross out 2. Count the rest: 4."],
          "“2 got off. Count the children still on the bus: 4.”", [CT(6), PWT(6, 2)]),
        X(7, 2, "“Take away means fewer. 5 are left, not 9.”", thing="toy cars"),
        X(8, 3, "“The crossed-out counters are gone. 5 are left.”"),
        X(10, 4, "“A full ten frame is 10. Take 4 away: 6 are left.”"),
    ],
    "youdo": [
        X(5, 1, "“1 jumped away. Count the frogs left: 4.”", thing="counters (frogs)"),
        X(6, 3, "“First 6. Then 3 taken away. Now 3.”", thing="balls"),
        S(["Build a train of 5 cubes.", "Take 4 cubes off into a cup.", "Count what is left: 1."], ["Draw 5 squares.", "Cross out 4. Count the rest: 1.", "Write 5 \u2212 4 = 1."],
          "“\u2212 means take away. 5 take away 4 is 1.”", [{"k": "objects", "kind": "cube", "n": 5, "color": "red"}, PWT(5, 4)]),
        X(9, 4, "“Cross out 4 from the end. 5 apples are left.”", thing="apples (or counters)"),
        X(8, 3, "“8 take away 3 leaves 5. Khadija is right: True.”", thing="candies (or counters)"),
        S(["Put out 3 counters: the ones left.", "Put back the 2 that were taken away.", "Count them all: 5."], ["Draw 3 dots and 2 crossed-out dots.", "Count them all, crossed out too: 5."],
          "“First is before any were taken away: 3 left and 2 gone is 5.”", [{"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}, TFK(5)]),
    ],
    "exit": [
        X(6, 4, "“Cross out 4. Count the cookies left: 2.”", thing="cookies (or counters)"),
        X(5, 3, "“First 5. Then 3 taken away. Now 2.”"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count stars.", steps=["Touch each star.", "Say one number for each star.", "Write 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 stars.”", tier2="Put a counter on each star.",
        watch="Counting a star twice. Response: “Touch each star once.”", tools=[OB("star", 7, "yellow")],
        support=S(["Put 7 counters in a line.", "Move each one as you count: 1 to 7."], ["Draw 7 dots.", "Check off each dot as you count."], "“The last number tells how many.”", [OB("star", 7, "yellow"), TFK(7)])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the sides: 3 is a triangle.", "Circle it."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"], "hideNames": True}],
        support=S(["Hold a square, a circle and a triangle tile.", "Put a counter on each side. Find the one with 3."], ["Draw the 3 shapes.", "Number the sides. Ring the one with 3."],
                  "“3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we find the biggest number.", steps=["Read 13, 20, 8.", "Find them on a number track.", "20 is furthest on. Circle 20."],
        point="20 is 2 tens. 13 is 1 ten and 3. 8 is only ones. 20 is the biggest.", ell="Frame: “20 is the biggest.”", tier2="Build each number with ten frames.",
        watch="Circling 8 (the biggest digit). Response: “How many tens in each?”", tools=[{"k": "numbertrack", "from": 0, "to": 20}, {"k": "compare", "a": 13, "b": 20}],
        support=S(["Build 8, 13 and 20 with ten frames.", "20 fills 2 frames: the most."], ["Draw 3 towers: 8, 13, 20 cubes.", "Ring the tallest: 20."], "“2 full tens is more than 1 ten and 3.”",
                  [{"k": "tenframe", "frames": 2, "count": 10, "count2": 10}, {"k": "numbertrack", "from": 0, "to": 20}])),
    _gd(intro="In this box we count tens.", steps=["Touch each rod.", "Count in tens: 10, 20, 30, 40, 50, 60, 70.", "Write 70."],
        point="Each rod is 10 ones, so we count in tens: 7 tens is 70.", ell="Frame: “7 tens is 70.”", tier2="Count bundles of 10 straws: 10, 20, 30.",
        watch="Writing 7. Response: “Each rod is 10. Count in tens.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        support=S(["Lay out 7 bundles of 10 straws.", "Touch each and count: 10, 20, 30, 40, 50, 60, 70."], ["Draw 7 long sticks.", "Write 10, 20, 30 ... under them."], "“7 tens is 70.”",
                  [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 70]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Take away by crossing out (First, Then, Now): the problem's pictures to cross out one at a time (picture counters;
# the page's model) first; the story acted out in its scene so "then 3 fly away" is seen and the sentence builds
# (planned storymat) second; the part-whole with the whole and the part taken away, the bridge to 5 - 3 = 2, third.
from lessons import set_best, set_support_tools  # noqa: E402
OB = lambda kind, n, color=None: {"k": "objects", "items": [dict({"kind": kind, "n": n}, **({"color": color} if color else {}))]}
ST = lambda scene, item, a, b: {"k": "storymat", "scene": scene, "item": item, "start": a, "change": b, "action": "leave", "show": "sentence", "answer": a - b}
PQ = lambda a, b: {"k": "partwhole", "whole": a, "parts": [b, "?"], "answer": a - b}
TF = lambda a: {"k": "tenframe", "count": a}
TA = lambda pic, scene, item, a, b: [pic, ST(scene, item, a, b), PQ(a, b)]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "star", "layout": "line"}, OB("star", 7, "yellow"), TF(7)],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "numberline", "from": 0, "to": 20, "marks": [13, 20, 8]}, {"k": "cube", "towers": [13, 20, 8]}, {"k": "tenframe", "frames": 2, "count": 10, "count2": 10}],
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 70]}, {"k": "rod", "n": 7}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 6, "kind": "apple", "layout": "line"}, OB("apple", 6, "red"), TF(6)],
        [{"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}, {"k": "dotcards", "n": 5, "layout": "frame", "parts": [3, 2]}, {"k": "partmat", "whole": 5, "parts": [3, 2], "start": "parts"}],
        [PQ(4, 3), {"k": "partmat", "whole": 4, "parts": [3, 1], "start": "whole", "hide": "part"}, TF(4)],
    ],
    "ido": [TA(OB("fish", 5), "tree", "bird", 5, 3), TA(OB("apple", 7, "red"), "plate", "apple", 7, 5)],
    "wedo": [
        TA({"k": "counters", "n": 6, "rows": 6}, "bus", "child", 6, 2),
        [OB("car", 7), ST("park", "car", 7, 2), {"k": "equationbalance", "left": "7 − 2", "right": "9", "show": "cubes"}],
        TA(TF(8), "plate", "counter", 8, 3),
        TA(TF(10), "plate", "counter", 10, 4),
    ],
    "youdo": [
        TA({"k": "counters", "n": 5, "rows": 5}, "pond", "frog", 5, 1),
        TA(OB("ball", 6), "beach", "ball", 6, 3),
        [{"k": "cube", "n": 5}, PQ(5, 4), TF(5)],
        TA(OB("apple", 9, "red"), "plate", "apple", 9, 4),
        TA(TF(8), "plate", "candy", 8, 3),
        [{"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}, {"k": "storymat", "scene": "plate", "item": "counter", "start": "?", "change": 2, "action": "leave", "show": "sentence", "answer": 5}, {"k": "tenframe", "count": 3, "count2": 2}],
    ],
    "exit": [TA(TF(6), "plate", "cookie", 6, 4), TA({"k": "counters", "n": 5, "rows": 5}, "plate", "counter", 5, 3)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "tenframe", "frames": 2, "count": 10, "count2": 10}, {"k": "cube", "towers": [8, 13, 20]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all"}),
    ],
    "prereq": [({"k": "counters", "n": 6, "rows": 6}, {"k": "dotcards", "n": 6, "layout": "line"}), ({"k": "partmat", "whole": 5, "parts": [3, 2], "start": "parts"}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}),
               ({"k": "partmat", "whole": 4, "parts": [3, 1], "start": "whole", "hide": "part"}, PQ(4, 3))],
    "ido": [(ST("tree", "bird", 5, 3), {"k": "counters", "n": 5, "rows": 5}), (ST("plate", "apple", 7, 5), OB("apple", 7, "red"))],
    "wedo": [(ST("bus", "child", 6, 2), {"k": "counters", "n": 6, "rows": 6}), (ST("park", "car", 7, 2), OB("car", 7)), (ST("plate", "counter", 8, 3), TF(8)), (ST("plate", "counter", 10, 4), TF(10))],
    "youdo": [(ST("pond", "frog", 5, 1), {"k": "counters", "n": 5, "rows": 5}), (ST("beach", "ball", 6, 3), OB("ball", 6)), ({"k": "cube", "n": 5}, {"k": "counters", "n": 5, "rows": 5}),
              (ST("plate", "apple", 9, 4), OB("apple", 9, "red")), (ST("plate", "candy", 8, 3), TF(8)),
              ({"k": "partmat", "whole": 5, "parts": [3, 2], "start": "parts"}, {"k": "tenframe", "count": 3, "count2": 2})],
    "exit": [(ST("plate", "cookie", 6, 4), TF(6)), (ST("plate", "counter", 5, 3), {"k": "counters", "n": 5, "rows": 5})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'star', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the triangle.', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 20, 8], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [13, 20, 8]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[69, 70, 71], answer=70, correct_when='Shows the 70 card: 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': '?', 'parts': [3, 2], 'answer': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'partwhole', 'whole': 4, 'parts': [3, '?'], 'answer': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Now there are 2. (First there were 5. Then 3 were taken away.)', tool={'k': 'objects', 'items': [{'kind': 'fish', 'n': 5}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Cross out 5. First 7, then 5 taken away, now 2.', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 7, 'color': 'red'}]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Now there are 4. (First there were 6. Then 2 were taken away.)', tool={'k': 'counters', 'n': 6, 'rows': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Laith right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Now there are 5.', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 7}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): Now there are 5. (First there were 8. Then 3 were taken away.)', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): Now there are 6. (First there were 10. Then 4 were taken away.)', tool={'k': 'tenframe', 'count': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Now there are 4. (First there were 5. Then 1 was taken away.)', tool={'k': 'counters', 'n': 5, 'rows': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): Now there are 3. (First there were 6. Then 3 were taken away.)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 6}]}),
        dict(mode='say', prompt='Say the number sentence.', frame='5 − 4 = ___', correct_when='Says it (or points while the adult says it): 5 − 4 = 1', tool={'k': 'cube', 'n': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): Cross out 4. First 9, then 4 taken away, now 5.', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 9, 'color': 'red'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 8 take away 3 leaves 5.', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. Count all of them, crossed out too: 3 left and 2 taken away is 5.', tool={'k': 'partwhole', 'whole': '?', 'parts': [3, 2], 'answer': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Cross out 4. Now there are 2.', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'counters', 'n': 5, 'rows': 5}),
    ],
})
