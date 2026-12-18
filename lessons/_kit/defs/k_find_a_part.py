"""Kindergarten · Find a part.
Sources: WRM Y1 Autumn Block 2 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: part-whole models (upright, on the side and
upside down), counters in a part-whole model, things hidden under a cup and a thought cloud, big and uncluttered for
SPED/ELL Kindergarten students. No subtraction sign in this step."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, choices, _gd
from defs._k_addition import group, rect_big, circle_big
from defs._yb01 import grid_counters
from defs._k_w13 import who_has, many, pw, pwc, pw_side, pw_up, cup, think, crow, miss, TF, RED, GRN


def frame(t):
    return f'<p class="frame">{t}</p>'


STEM = "If the whole is ___ and ___ is a part, then the other part is ___."

L = dict(
    id="K_Find_a_part", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "cube", "dots"],
    grade="Kindergarten",
    title="Find a part",
    ican="I can find the other part when I know the whole and one part.",
    ccss="K.OA.A.3",
    wrm="WRM Year 1 · Autumn Block 2 · Step 11",
    warm_domains=["Order", "Words", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">7, 8, 9, {SBOX}</p>', a="10", slide="7, 8, 9, ___"),
             high=dict(q=f'Fill the gap.<p class="big">13, {SBOX}, 15, 16</p>', a="14", slide="13, ___, 15, 16")),
        dict(low=dict(q=f'Circle the number <b>two</b>.{choices([2, 5, 7])}', a="2", slide="Which number is two: 2, 5 or 7?"),
             high=dict(q=f'Circle the number <b>eighteen</b>.{choices([8, 18, 80])}', a="18", slide="Which number is eighteen: 8, 18 or 80?")),
        dict(low=dict(q=f'Circle the <b>square</b>.<div class="vis">{wshapes("circle", "tri", "square")}</div>', a="the square (3rd shape)", slide="Circle the square."),
             high=dict(q=f'Circle the shape that is <b>not</b> a circle.<div class="vis">{wshapes("circle", "circle_s", "tri_down")}</div>', a="the upside-down triangle (3rd shape)", slide="Circle the shape that is not a circle.")),
        dict(low=dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(200, 140)}</div>', a="the top line", slide="Circle the longer line."),
             high=dict(q=f'Circle the <b>2</b> lines that are the same length.<div class="vis">{wlines(110, 190, 110)}</div>', a="the top and bottom lines", slide="Circle the 2 lines that are the same length.")),
    ],
    prereq=[
        dict(q=f'2 and ___ make 4.<div class="vis">{grid_counters(2, 2)}</div><p class="big">{SBOX}</p>', a="2", slide="2 and ___ make 4."),
        dict(q=f'Count them all.<div class="vis">{crow(5, 1, r=13, gap=30, split=True)}</div><p class="big">{SBOX}</p>', a="6", slide="5 red and 1 yellow. How many in all?"),
        dict(q=f'Find the whole.<div class="vis">{svg.part_whole(None, [4, 4], r=24)}</div>', a="8", slide="The parts are 4 and 4. What is the whole?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "some of it"), ("the other part", "the missing part")],
        svg=svg.side_by_side(pwc(4, 3, 0, r=60), pw(4, [3, None], r=50, fs=42), gap=50),
        rule="Know the whole and 1 part. Use a number bond to find the other part.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="5 coins. 4 are out. Find the coins under the cup.", svg=cup(4, "coin"),
             work=miss(4, None, 5), a="1 coin. 4 + 1 = 5",
             notes="DO: Show 5 real coins. Hide some under a cup. SAY: 'The whole is 5. I can see 4. 4 is a part.' "
                   "THINK ALOUD: 'What goes with 4 to make 5? 1.' Lift the cup to check. "
                   "Say the stem: 'If the whole is 5 and 4 is a part, then the other part is 1.' Write 4 + 1 = 5."),
        dict(prompt="The whole is 10. One part is 6. Find the other part.", svg=pwc(10, 6, 0),
             work=miss(6, None, 10), a="4. 6 + 4 = 10",
             notes="POINT: the whole (top circle) is 10. One part has 6 red counters. The other part is empty. "
                   "ASK: 'What goes with 6 to make 10? I know my bonds to 10: 6 and 4.' Draw 4 counters in the empty part. "
                   "Say the stem. Write 6 + 4 = 10. The box is the missing part, not the total."),
    ],
    wedo=[
        dict(prompt="10 counters. 3 are out. Find the hidden part.", svg=pwc(10, 3, 0),
             work=miss(3, None, 10), a="7. 3 + 7 = 10",
             notes="PARTNER GAME: Partner A takes 10 counters, puts some in each hand and closes one hand. "
                   "Partner B says: 'If the whole is 10 and 3 is a part, then the other part is 7.' Open the hand to check. Swap."),
        dict(prompt="7 children. 2 wear glasses. Find how many do not.", svg=pw(7, [2, None], r=46, fs=38),
             work=miss(2, None, 7), a="5 children. 2 + 5 = 7",
             notes="ACT IT OUT: 7 students stand up, 2 hold up 'glasses' fingers. ASK: 'What is the whole? What is one part?' "
                   "Point to the circles. 'The bond to 7 for 2 is 5.' Write 2 + 5 = 7."),
        dict(prompt="9 apples. 5 are red. Find the green apples.",
             svg=who_has([("Red", many("apple", 5)), ("Green", "?")]),
             work=miss(5, None, 9), a="4 green apples. 5 + 4 = 9",
             notes="ASK: 'How many apples in total? That is the whole: 9. The red apples are one part: 5. The green apples are the other part.' "
                   "Partners use 9 counters to check. 'The bond to 9 for 5 is 4.'"),
        dict(prompt="Luay thinks of a number. Find the number.", svg=think("Luay", "4 more than|my number is 6"),
             work=miss(None, 4, 6), a="2. 2 + 4 = 6",
             notes="READ the cloud twice. SAY: '6 is the whole. 4 is a part. Luay's number is the other part.' "
                   "Draw a part-whole model: 6 on top, 4 in one part. 'The bond to 6 for 4 is 2.'"),
    ],
    youdo=[
        dict(stars=1, prompt="8 marbles. 5 are out. Find the marbles in the cup.", svg=cup(5, "marble"),
             work=miss(None, 5, 8), a="3 marbles. 3 + 5 = 8"),
        dict(stars=1, prompt="The whole is 6. One part is 3. Find the other part.", svg=pw(6, [3, None], r=46, fs=38),
             work=miss(3, None, 6), a="3. 3 + 3 = 6"),
        dict(stars=1, prompt="The whole is 7. One part is 6. Find the other part.", svg=pwc(7, 6, 0),
             work=miss(6, None, 7), a="1. 6 + 1 = 7"),
        dict(stars=2, prompt="8 crayons. 6 are red. Find the blue crayons.", svg=pw_side(8, [6, None]),
             work=miss(None, 6, 8), a="2 blue crayons. 2 + 6 = 8"),
        dict(stars=2, prompt="The whole is 5. One part is 1. Find the missing part.", svg=pw_up(5, [None, 1]),
             work=frame(f"5 = {BOX} + 1"), a="4. 5 = 4 + 1"),
        dict(stars=2, prompt="The whole is 10. One part is 5. Find the missing part.", svg=pw(10, [5, None], r=46, fs=38),
             work=frame(f"10 = 5 + {BOX}"), a="5. 10 = 5 + 5"),
        dict(stars=3, prompt="Khadija thinks of a number. Find the number.", svg=think("Khadija", "2 more than|my number is 9"),
             work=miss(None, 2, 9), a="7. 7 + 2 = 9"),
        dict(stars=3, prompt="The whole is 9. One part is 3. The other part is 5. Circle True or False.", svg=pw(9, [3, None], r=46, fs=38),
             work=TF + frame(f"3 + {SBOX} = 9"), a="False. 3 + 6 = 9, so the other part is 6"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 5. One part is 2. Find the other part.", svg=pw(5, [2, None]),
             work=frame(f"If the whole is 5 and 2 is a part, then the other part is {BOX}."), a="3. 2 + 3 = 5"),
        dict(wide=True, prompt="Complete the number sentence.", svg=pw(7, [3, None]),
             work=miss(3, None, 7), a="4. 3 + 4 = 7, the bond to 7 for 3 is 4"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 11 · Find a part"
L["guide_url"] = "https://drive.google.com/file/d/1nhLYymNf7EaXX6tvWoyqRElgMi3M5Twu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When you know the whole and one part, use a number bond to find the other part: “If the whole is ___ and ___ is a part, then the other part is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the box in 3 + ___ = 5 is the missing part, not the total. Never add the two numbers you can see (3 + 5 = 8 is bigger than the whole). Use bonds, not counting.</div>
<h4>Key model</h4><p>Part-whole model with counters: the whole on top, one part shown, the other part hidden (a closed hand or a cup).</p>
<h4>Avoid</h4><p>The − sign and the 5 − 3 = ___ form. That is the next step. Do not say “take away” or “minus” yet.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), length (last term), count in 10s (last month), count to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number bonds within 10: what goes with 2 to make 4?</li><li>The whole is all of it: 5 and 1 make 6.</li><li>Find the whole from 2 parts: 4 and 4 make 8.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 10 are not fluent, finding a part becomes counting. Secure bonds to 5 and 10 with counters first, and run the instructional assistant pre-teach (3 red + 1 yellow counters on a part-whole mat) before 3 + ___ = 5.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = some of it</li><li><b>the other part</b> = the missing part</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What is one of the parts?”</li><li>“What is the other part? How do you know?”</li><li>“How can you use number bonds to help you?”</li><li>“What is the addition sentence?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the whole and the known part on the model.</li><li>Point to the empty part: which part is missing?</li><li>Recall the number bond.</li><li>Say the stem together.</li><li>Write it as 4 + ___ = 5 and fill the box.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the numbers (4 + 5 = 9):</b> “5 is the whole. 4 is one part. Find the other part.” Show it on the model.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Hide-a-part game: one partner hides some of 10 counters in a closed hand, the other says the stem. Lift to check. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts up on fingers every time:</b> “Which bond makes 10? You know this one.”</li><li><b>Mixes up whole and part:</b> “The top circle is the whole.” Chorus the words.</li></ul>
<h4>If stuck</h4><p>Reveal the hidden counters to check, then hide them again and ask for the bond.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep part-whole mats, counters and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: find a missing part with the model and the stem (★ and ★★). Leave the “thinking of a number” and true or false ★★★ questions until finding one part is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Whole 5, one part 2: the other part is 3. Shows: finds a part with the stem.</li><li>3 + ___ = 7: 4. Shows: uses a bond, not adding 3 + 7.</li></ul>
<h4>Show call</h4><p>Whole 9, one part 6: “The other part is 3. True or false? How do you know?” (True: 6 + 3 = 9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“If the whole is ___ and ___ is a part, then the other part is ___.” “The bond to ___ for ___ is ___.”</p><h4>Support</h4><p>Part-whole mats, counters, a cup and ten frames on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “This line is the shortest.”",
    tier2="Touch each apple once; lay a pencil along each line; count in 10s on fingers; trace each shape and count its sides.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find what goes with 2 to make 4.", steps=['Count the red: 2.', 'Count the empty circles: 2.', 'Write 2.'], tools=[{"k": "partwhole", "whole": 4, "parts": [2, "?"], "answer": 2}, {"k": "counters", "n": 4}],
        point="Bonds within 10: what goes with 2 to make 4?", say="“2 plus what is equal to 4?”",
        ell="Students say “2 and 2 make 4.”", tier2="Count the empty circles. Give 4 real counters to cover the circles.",
        watch="Writing 6 (adding 2 and 4). Say: “4 is the total. What goes with 2?”",
        stuck="Gate: if bonds are not fluent, rehearse bonds to 5, then to 10, with counters before the lesson."),
    _gd(intro="In this problem we count 5 red and 1 yellow: the whole.", steps=['Count the red: 5.', 'Count on the yellow: 6.', 'Write 6.'], tools=[{"k": "partwhole", "whole": "?", "parts": [5, 1], "answer": 6}, {"k": "counters", "n": 6}],
        point="The whole is all of it: both parts together.", say="“How many red? How many yellow? How many in all?”",
        ell="Sweep both hands round both colors for “in all”. Frame: “The whole is 6.”", tier2="Touch each counter once.",
        watch="Writing 5 (one part). Say: “The whole is all of them. Count the yellow too.”"),
    _gd(intro="In this problem the parts are 4 and 4. We find the whole.", steps=['Point to the parts: 4 and 4.', 'Count on from 4: 5, 6, 7, 8.', 'Write 8.'], tools=[{"k": "partwhole", "whole": "?", "parts": [4, 4], "answer": 8}, {"k": "tenframe", "count": 8}],
        point="Find the whole: put the parts together.", say="“The parts are 4 and 4. What is the whole?”",
        ell="Stem: “4 is a part, 4 is a part and 8 is the whole.”", tier2="Count on from 4 with counters: 5, 6, 7, 8.",
        watch="Writing 4 or 44. Say: “Put the parts together. 4 and 4 more.”",
        stuck="Run the instructional assistant pre-teach: counters in the whole circle, then split into the parts."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, part, the other part.",
        point="Know the whole and one part, then use a number bond to find the other part.",
                       ell="Pre-teach 3 words only: whole, part, the other part. Point to each circle as you say it; students repeat.",
                       student="“If the whole is ___ and ___ is a part, then the other part is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: counters on a part-whole mat, with one part hidden in a closed hand, before any number sentence.",
                       watch="Adding the two numbers you can see. Say: “Is the answer bigger than the whole? Then it is not a part.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem there are 5 coins. Some are under a cup.", tools=[{"k": "partwhole", "whole": 5, "parts": [4, "?"], "answer": 1}, {"k": "counters", "n": 5}],
        point="A hidden part: the whole is 5, we see 4, the bond gives the other part.",
        steps=["Say the whole: 5.", "Say the part you see: 4.", "Think of the bond: 4 and 1 make 5.", "Lift the cup to check."],
        say="“If the whole is 5 and 4 is a part, then the other part is 1.”", student="“The bond to 5 for 4 is 1.”",
        ell="Pre-teach “coin” and “under the cup” with real objects.", tier2="Use 5 real coins and a real cup. Let a student lift the cup.",
        watch="Saying 9 (adding 4 and 5). Say: “There are only 5 coins. Can a part be 9?”"),
    _gd(intro="In this problem the whole is 10 and one part is 6.", tools=[{"k": "partwhole", "whole": 10, "parts": [6, "?"], "answer": 4}, {"k": "tenframe", "count": 6}],
        point="Read a part-whole model: whole 10, part 6, the other part is empty.",
        steps=["Point to the whole.", "Point to the part.", "Use the bond to 10.", "Draw the counters and write 6 + 4 = 10."],
        say="“What goes with 6 to make 10?”", student="“If the whole is 10 and 6 is a part, then the other part is 4.”",
        ell="Point to each circle: whole, part, the other part. Students echo.", tier2="Show 6 on a ten frame: count the empty squares.",
        watch="Writing 16 or 10 in the box. Say: “The box is the other part, not the whole.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 10 counters: 3 are out. We find the hidden part.", steps=['The whole is 10.', '3 is a part.', '3 and ___ make 10: 7.', 'Write 7.'], tools=[{"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}, {"k": "tenframe", "count": 10}],
        point="Hide-a-part: use the bond to 10, not counting.", say="“If the whole is 10 and 3 is a part, what is the other part?”",
        student="“The bond to 10 for 3 is 7.”", ell="Partners take turns: one hides, one says the stem.",
        tier2="Use a ten frame: 3 counters, count the empty squares.",
        watch="Counting up on fingers from 3. Say: “Which bond makes 10? You know this one.”"),
    _gd(intro="In this problem 7 children: 2 wear glasses.", steps=['The whole is 7 children.', '2 wear glasses: a part.', '2 and ___ make 7: 5.', 'Write 5.'], tools=[{"k": "partwhole", "whole": 7, "parts": [2, "?"], "answer": 5}, {"k": "counters", "n": 7}],
        point="Map a story onto the part-whole model.", say="“What is the whole? What is one part?”",
        student="“If the whole is 7 and 2 is a part, then the other part is 5.”", ell="Act it out: 7 students, 2 with “glasses” fingers. Pre-teach “glasses”.",
        tier2="Forced choice first: “Is 7 the whole or a part?”", watch="Writing 9 (adding 7 and 2). Say: “There are 7 children. Can a part be 9?”"),
    _gd(intro="In this problem 9 apples: 5 are red. We find the green apples.", steps=['The whole is 9 apples.', 'The red apples are a part: 5.', '5 and ___ make 9: 4.', 'Write 4.'], tools=[{"k": "partwhole", "whole": 9, "parts": [5, "?"], "answer": 4}, {"k": "objects", "items": [{"kind": "apple", "n": 5, "color": "red"}, {"kind": "apple", "n": 4, "color": "green"}]}],
        point="Colors make the parts: red apples and green apples make the whole.", say="“How many apples in total? How many are red?”",
        student="“The bond to 9 for 5 is 4.”", ell="Point to the red apples, then the empty green box. Students say “red”, “green”.",
        tier2="Take 9 counters: put 5 on the red apples, the rest are green.", watch="Writing 5 (copying the red part). Say: “5 are red. How many are not red?”"),
    _gd(intro="In this problem we find Luay's number.", steps=['6 is the whole.', '4 is a part.', '4 and ___ make 6: 2.', "Luay's number is 2."], tools=[{"k": "partwhole", "whole": 6, "parts": [4, "?"], "answer": 2}],
        point="Find the number: the whole is 6, 4 is a part.", say="“What is the whole? Luay's number is the other part.”",
        student="“Luay's number is 2. 2 and 4 make 6.”", ell="Read the cloud twice. Pre-teach “thinking”: point to your head.",
        tier2="Draw the part-whole model for them: 6 on top, 4 in one part.", watch="Saying 10 (adding 4 and 6). Say: “6 is the whole. Find the part.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem there are 8 marbles. 5 are out.", tools=[{"k": "partwhole", "whole": 8, "parts": [5, "?"], "answer": 3}, {"k": "counters", "n": 8}],
        point="Hidden part: the whole is 8, 5 are out.", steps=["The whole is 8.", "5 are out.", "The bond to 8 for 5 is 3."],
        tell="“8 marbles in total. How many are hiding in the cup?”", ell="Point to the cup: “under the cup” or “in the cup”.",
        tier2="Use 8 real marbles or counters and a cup.", watch="Writing 13 (adding 5 and 8). Say: “There are only 8 marbles.”"),
    _gd(intro="In this problem the whole is 6 and one part is 3.", tools=[{"k": "partwhole", "whole": 6, "parts": [3, "?"], "answer": 3}, {"k": "tenframe", "count": 6}],
        point="Part-whole model: find the empty part.", steps=["Touch the whole: 6.", "Touch the part: 3.", "3 and ___ make 6."],
        tell="“The top circle is the whole. Find the other part.”", ell="Say the stem with a partner before writing.",
        tier2="Put 6 counters on the whole, move 3 to one part.", watch="Writing 9 (adding 6 and 3). Say: “Is 9 bigger than the whole? It can not be a part.”"),
    _gd(intro="In this problem the whole is 7 and one part is 6.", tools=[{"k": "partwhole", "whole": 7, "parts": [6, "?"], "answer": 1}, {"k": "tenframe", "count": 7}],
        point="Counters in the model: find the other part.", steps=["The whole is 7.", "Count the red: 6.", "6 and ___ make 7.", "Draw the counters."],
        tell="“Draw counters in the empty part. Check: do they make 7?”", ell="Students say “The bond to 7 for 6 is 1.”",
        tier2="Count on from 6 to 7 on fingers, then name the bond.", watch="Drawing 7 counters in the empty part. Say: “7 is all of them. How many more to make 7?”"),
    _gd(intro="In this problem 8 crayons: 6 are red. We find the blue crayons.", tools=[{"k": "partwhole", "whole": 8, "parts": [6, "?"], "answer": 2}, {"k": "counters", "n": 8}],
        point="★★ A story on a part-whole model on its side.", steps=["The whole is 8 crayons.", "6 are red.", "The blue are the other part."],
        tell="“The whole can be on the side. It is the circle with 2 lines.”", ell="Pre-teach “crayons”, “red”, “blue” with real crayons.",
        tier2="Turn the sheet so the whole is on top.", watch="Writing 14 (adding 6 and 8). Say: “8 crayons in total. Can blue be 14?”"),
    _gd(intro="In this problem the whole 5 is first. One part is 1.", tools=[{"k": "partwhole", "whole": 5, "parts": [1, "?"], "answer": 4}, {"k": "tenframe", "count": 5}],
        point="★★ Upside-down model and the whole first: 5 = ___ + 1.", steps=["Find the whole: 5.", "One part is 1.", "1 and 4 make 5."],
        tell="“The whole can be at the bottom. The = can come first.”", ell="Read it: “5 is equal to ___ plus 1.”",
        tier2="Turn the sheet upside down so the whole is on top.", watch="Writing 6 (adding 5 and 1). Say: “5 is the whole. Find the part.”"),
    _gd(intro="In this problem the whole is 10 and one part is 5.", tools=[{"k": "partwhole", "whole": 10, "parts": [5, "?"], "answer": 5}, {"k": "tenframe", "count": 10}],
        point="★★ Bond to 10: 10 = 5 + ___.", steps=["The whole is 10.", "One part is 5.", "5 and 5 make 10."],
        tell="“Use your bonds to 10. Do you need to count?”", ell="Read it: “10 is equal to 5 plus ___.”",
        tier2="Show 5 on a ten frame. Count the empty squares.", watch="Writing 15. Say: “10 is the whole. The parts are smaller.”"),
    _gd(intro="In this problem we find Khadija's number.", tools=[{"k": "partwhole", "whole": 9, "parts": [2, "?"], "answer": 7}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 9}],
        point="★★★ “2 more than my number is 9”: the whole is 9, 2 is a part.", steps=["The whole is 9.", "2 is a part.", "Khadija's number is the other part: 7."],
        tell="“The biggest number is the whole. Khadija's number is a part.”", ell="Read the cloud twice. Act it out with 9 cubes.",
        tier2="Draw a part-whole model: 9 on top, 2 in a part.", watch="Saying 11 (adding 2 and 9). Say: “9 is the whole. Find the part.”",
        reveals="Can find a part in words. Skip if overloaded."),
    _gd(intro="In this problem we check: is the other part 5?", tools=[{"k": "partwhole", "whole": 9, "parts": [3, "?"], "answer": 6}, {"k": "tenframe", "count": 9}],
        point="★★★ Check a part: does 3 + 5 make 9?", steps=["The whole is 9.", "One part is 3.", "Check: 3 + 5 = 8, not 9.", "Circle false. The other part is 6."],
        tell="“Check it: do the 2 parts make the whole?”", ell="Forced choice: “True or false?” then “false, because 3 and 6 make 9”.",
        tier2="Count 9 counters: move 3, count the rest.", watch="Saying true without checking. Say: “Put 3 and 5 together. Is it 9?”",
        reveals="Checks a part against the whole. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem the whole is 5 and one part is 2.", steps=['The whole is 5.', 'One part is 2.', '2 and ___ make 5: 3.', 'Write 3.'], tools=[{"k": "partwhole", "whole": 5, "parts": [2, "?"], "answer": 3}],
        point="Find a part with the stem.", ell="Read the stem aloud.", tier2="Counters allowed on the model.",
        watch="Writing 7 (adding 5 and 2). Say: “5 is the whole. Find the other part.”",
        reveals="Finds the other part (3). Students who write 7 need counters on a part-whole mat tomorrow."),
    _gd(intro="In this problem we complete 3 + ___ = 7.", steps=['The whole is 7.', 'One part is 3.', '3 and ___ make 7: 4.', 'Write 4.'], tools=[{"k": "partwhole", "whole": 7, "parts": [3, "?"], "answer": 4}],
        point="Use a bond, not adding: 3 + ___ = 7.", ell="Stem: “I know because 3 and 4 make 7.”", tier2="A ten frame is allowed.",
        watch="Writing 10 (adding 3 and 7). Say: “7 is the whole. What goes with 3?”", reveals="Uses the bond (4) and can explain it."),
]): p["guide"] = g

# ---------- yb01 (24 Nov): spaced 4-box warm-up, student line, pictures beside the sentences
from defs._yb01 import w4, wpics, wtrack, beside, vis
L["warm4"], L["warm"] = w4([
    wpics("apple", 7, "apples"),
    dict(q=f'Circle the <b>shortest</b> line.{vis(wlines(160, 220, 90))}', a="the bottom line", slide="Circle the shortest line.", strand="Length", when="last term"),
    wtrack("Count in 10s.", [10, 20, None, 40], 30),
    dict(q=f'Circle the <b>triangle</b>.{vis(wshapes("square", "circle", "tri"))}', a="the triangle (3rd shape)", slide="Circle the triangle.",
         strand="Shape", when="last month"),
])
L["warm_domains"] = ["Counting", "Length", "Count in 10s", "Shape"]
L["guide"]["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. "
                         "Rotate: counting (fluency), length (last term), count in 10s (last month), shape (last month).</p>")
L["student_intro"] = "In this lesson we will find the other part when we know the whole and 1 part."
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only
_pics_only(L)
from defs._kcap import remove as _remove
_remove(L, "wedo", [2])           # 9 apples: same idea as wedo 1 (2 wear glasses)
_remove(L, "youdo", [1, 2, 5])    # whole 6 / 3, whole 7 / 6, whole 10 / 5: same type as the ★★ problems kept

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
# The notes here are plain _gd strings, so the card (_gd(support=...) on its own) is added at the end of each note.
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def PART(w, p, what="counters", ideas=None):
    o = w - p
    return S([f"Put {w} {what} on the whole circle of a part-whole mat.", f"Move {p} to one part.", f"Move the rest to the other part.", f"Count them: {o}."],
             [f"Draw {p} dots in one part.", f"Draw more dots in the other part, counting on from {p} to {w}.", f"Count the new dots: {o}."],
             f"“The whole is {w}. {p} is a part. {p} and {o} make {w}.”",
             [{"k": "partwhole", "whole": w, "parts": [p, "?"], "answer": o}, {"k": "tenframe", "count": p}], ideas)


cards = {
    "prereq": [S(["Put 4 counters on a mat.", "Cover 2 with your hand.", "How many are hiding? 2."], ["Count the empty circles: 2.", "2 red and 2 empty make 4."],
                 "“2 and 2 make 4.”", [{"k": "partwhole", "whole": 4, "parts": [2, "?"], "answer": 2}, {"k": "counters", "n": 4}]),
               S(["Put 5 red and 1 yellow counter in a line.", "Push them together.", "Count all: 6."], ["Draw a ring round all the counters.", "Count inside the ring: 6."],
                 "“5 and 1 make 6. The whole is all of them.”", [{"k": "partwhole", "whole": "?", "parts": [5, 1], "answer": 6}, {"k": "tenframe", "count": 6}]),
               S(["Put 4 counters in each part of a mat.", "Slide both parts up into the whole.", "Count: 8."], ["Draw 4 dots and 4 dots.", "Count them all: 8."],
                 "“4 and 4 make 8.”", [{"k": "partwhole", "whole": "?", "parts": [4, 4], "answer": 8}, {"k": "tenframe", "count": 8}])],
    "ido": [PART(5, 4, "coins", "Hide 1 real coin under a cup; lift it to check."), PART(10, 6)],
    "wedo": [PART(10, 3, ideas="Hide some counters in a closed hand; open it to check."), PART(7, 2, "cubes", "7 children stand up; 2 hold up glasses fingers."),
             PART(6, 4, ideas="Luay's number is the part that is hiding.")],
    "youdo": [PART(8, 5, "marbles"), PART(8, 6, "crayons"), PART(5, 1, ideas="Turn the mat so the whole is on top."),
              PART(9, 2, ideas="The biggest number, 9, is the whole."),
              PART(9, 3, ideas="Check Amna's way: 3 and 5 make 8, not 9.")],
    "exit": [PART(5, 2), PART(7, 3)],
}
for sec, lst in cards.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, c in zip(L[sec], lst):
        p["guide"] = p["guide"] + _gd(support=c)

L["warm4_guides"] = [
    _gd(intro="Count the apples.", steps=["Touch each apple once.", "Say one number for each apple.", "Write 7."],
        point="The last number we say tells how many.", ell="Frame: “There are 7 apples.”", tier2="Put a counter on each apple.",
        watch="Counting an apple twice. Response: “Touch each one once.”", tools=[{"k": "objects", "kind": "apple", "n": 7}],
        support=S(["Put 7 counters on a ten frame.", "Count: 5, then 6, 7."], ["Cross off each apple as you count."], "“Touch, then say the number.”",
                  [{"k": "tenframe", "count": 7}])),
    _gd(intro="Which line is the shortest?", steps=["The lines start at the same place.", "Look at the other end.", "Circle the one that stops first."],
        point="Line up the ends. The shortest one stops first.", ell="Frame: “The bottom line is the shortest.”", tier2="Lay 3 real straws side by side.",
        watch="Circling the longest. Response: “Which one stops first?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 7, "color": "red"}, {"name": "middle", "len": 10, "color": "blue"}, {"name": "bottom", "len": 4, "color": "green"}]}],
        support=S(["Lay 3 straws with the ends lined up.", "Find the one that stops first."], ["Draw a line down from the end of each line.", "The bottom one stops first."],
                  "“Ends lined up. Which stops first?”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 7, "color": "red"}, {"name": "middle", "len": 10, "color": "blue"}, {"name": "bottom", "len": 4, "color": "green"}], "units": True}])),
    _gd(intro="Count in 10s.", steps=["Say 10, 20.", "Say the next ten: 30.", "Write 30."], point="Counting in 10s adds a whole ten each time.",
        ell="Choral count with a clap on each ten.", tier2="Hold up 10 fingers for each ten.", watch="Writing 21. Response: “Jump a whole ten.”",
        tools=[{"k": "hundred", "multiples": 10, "window": [1, 50]}],
        support=S(["Lay down bundles of 10 straws one at a time.", "Say 10, 20, 30, 40."], ["Point down the 10s column of a hundred square."],
                  "“Each bundle is 10.”", [{"k": "bundles", "tens": 4, "ones": 0}])),
    _gd(intro="Find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Hold a real triangle block. Run a finger along each side.", watch="Circling the square. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=S(["Feel a triangle, a square and a circle block.", "Count the sides of each."], ["Trace the triangle. Number its sides 1, 2, 3."],
                  "“A triangle has 3 sides.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 7}, {"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 7, "color": "red"}, {"name": "middle", "len": 10, "color": "blue"}, {"name": "bottom", "len": 4, "color": "green"}]}, {"k": "cube", "towers": [7, 10, 4]}],
        [{"k": "hundred", "multiples": 10, "window": [1, 50]}, {"k": "numberline", "from": 1, "to": 50, "labels": "all"}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 4, "parts": [2, "?"], "answer": 2}, {"k": "partmat", "whole": 4, "parts": [2, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 2, "count2": 2}],
        [{"k": "partwhole", "whole": "?", "parts": [5, 1], "answer": 6}, {"k": "counters", "n": 6}],
        [{"k": "partwhole", "whole": "?", "parts": [4, 4], "answer": 8}, {"k": "tenframe", "count": 8}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 5, "parts": [4, "?"], "answer": 1}, {"k": "partmat", "whole": 5, "parts": [4, 1], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 4, "count2": 1}],
        [{"k": "partwhole", "whole": 10, "parts": [6, "?"], "answer": 4}, {"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 6, "count2": 4}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}, {"k": "partmat", "whole": 10, "parts": [3, 7], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 3, "count2": 7}],
        [{"k": "partwhole", "whole": 7, "parts": [2, "?"], "answer": 5}, {"k": "partmat", "whole": 7, "parts": [2, 5], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 2, "count2": 5}],
        [{"k": "partwhole", "whole": 6, "parts": [4, "?"], "answer": 2}, {"k": "partmat", "whole": 6, "parts": [4, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 4, "count2": 2}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 8, "parts": [5, "?"], "answer": 3}, {"k": "partmat", "whole": 8, "parts": [5, 3], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 5, "count2": 3}],
        [{"k": "partwhole", "whole": 8, "parts": [6, "?"], "answer": 2}, {"k": "partmat", "whole": 8, "parts": [6, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 6, "count2": 2}],
        [{"k": "partwhole", "whole": 5, "parts": [1, "?"], "answer": 4}, {"k": "partmat", "whole": 5, "parts": [1, 4], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 1, "count2": 4}],
        [{"k": "partwhole", "whole": 9, "parts": [2, "?"], "answer": 7}, {"k": "partmat", "whole": 9, "parts": [2, 7], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 2, "count2": 7}],
        [{"k": "partwhole", "whole": 9, "parts": [3, "?"], "answer": 6}, {"k": "partmat", "whole": 9, "parts": [3, 6], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 3, "count2": 6}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 5, "parts": [2, "?"], "answer": 3}, {"k": "partmat", "whole": 5, "parts": [2, 3], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 2, "count2": 3}],
        [{"k": "partwhole", "whole": 7, "parts": [3, "?"], "answer": 4}, {"k": "partmat", "whole": 7, "parts": [3, 4], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 3, "count2": 4}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "objects", "kind": "apple", "n": 7}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 7, "color": "red"}, {"name": "middle", "len": 10, "color": "blue"}, {"name": "bottom", "len": 4, "color": "green"}]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
        ({"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
    ],
    "prereq": [
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "scatter"}, {"k": "partwhole", "whole": 4, "parts": [2, "?"], "answer": 2}),
        ({"k": "partmat", "whole": 6, "parts": [5, 1], "start": "parts"}, {"k": "counters", "n": 6}),
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 4]}),
    ],
    "ido": [
        ({"k": "partmat", "whole": 5, "parts": [4, 1], "start": "whole"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole"}, {"k": "dotcards", "n": 6, "layout": "line"}),
    ],
    "wedo": [
        ({"k": "partmat", "whole": 10, "parts": [3, 7], "start": "whole"}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "partmat", "whole": 7, "parts": [2, 5], "start": "whole"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "partmat", "whole": 6, "parts": [4, 2], "start": "whole"}, {"k": "dotcards", "n": 4, "layout": "line"}),
    ],
    "youdo": [
        ({"k": "partmat", "whole": 8, "parts": [5, 3], "start": "whole"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "partmat", "whole": 8, "parts": [6, 2], "start": "whole"}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "partmat", "whole": 5, "parts": [1, 4], "start": "whole"}, {"k": "dotcards", "n": 1, "layout": "line"}),
        ({"k": "partmat", "whole": 9, "parts": [2, 7], "start": "whole"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "partmat", "whole": 9, "parts": [3, 6], "start": "whole"}, {"k": "dotcards", "n": 3, "layout": "line"}),
    ],
    "exit": [
        ({"k": "partmat", "whole": 5, "parts": [2, 3], "start": "whole"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "partmat", "whole": 7, "parts": [3, 4], "start": "whole"}, {"k": "dotcards", "n": 3, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'apple', 'n': 7}),
        dict(mode='point', prompt='Point to the shortest line.', at='bottom', correct_when='Points to the bottom line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top', 'len': 7, 'color': 'red'}, {'name': 'middle', 'len': 10, 'color': 'blue'}, {'name': 'bottom', 'len': 4, 'color': 'green'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[20, 30, 40], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 50]}),
        dict(mode='point', prompt='Point to the triangle.', at=3, correct_when='Points to the triangle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 4, 'parts': [2, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': '?', 'parts': [5, 1], 'answer': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 4], 'answer': 8}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 coin. 4 + 1 = 5', tool={'k': 'partwhole', 'whole': 5, 'parts': [4, '?'], 'answer': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 6 + 4 = 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [6, '?'], 'answer': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 3 + 7 = 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [3, '?'], 'answer': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 children. 2 + 5 = 7', tool={'k': 'partwhole', 'whole': 7, 'parts': [2, '?'], 'answer': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 2 + 4 = 6', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, '?'], 'answer': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 marbles. 3 + 5 = 8', tool={'k': 'partwhole', 'whole': 8, 'parts': [5, '?'], 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 blue crayons. 2 + 6 = 8', tool={'k': 'partwhole', 'whole': 8, 'parts': [6, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 5 = 4 + 1', tool={'k': 'partwhole', 'whole': 5, 'parts': [1, '?'], 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 7 + 2 = 9', tool={'k': 'partwhole', 'whole': 9, 'parts': [2, '?'], 'answer': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 3 + 6 = 9, so the other part is 6', tool={'k': 'partwhole', 'whole': 9, 'parts': [3, '?'], 'answer': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 2 + 3 = 5', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, '?'], 'answer': 3}),
        dict(mode='say', prompt='Say the number sentence.', frame='___.', correct_when='Says it (or points while the adult says it): 4. 3 + 4 = 7, the bond to 7 for 3 is 4', tool={'k': 'partwhole', 'whole': 7, 'parts': [3, '?'], 'answer': 4}),
    ],
})
