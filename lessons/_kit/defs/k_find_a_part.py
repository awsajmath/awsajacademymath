"""Kindergarten · Find a part.
Sources: WRM Y1 Autumn Block 2 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: part-whole models (upright, on the side and
upside down), counters in a part-whole model, things hidden under a cup and a thought cloud, big and uncluttered for
SPED/ELL Kindergarten students. No subtraction sign in this step."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, choices, _gd
from defs._k_addition import group, rect_big, circle_big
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
        dict(q=f'Complete the bond.<div class="vis">{crow(2, 0, 2, r=14, gap=34)}</div><p class="big">2 + {SBOX} = 4</p>', a="2", slide="What goes with 2 to make 4?"),
        dict(q=f'Circle the <b>whole</b>.<div class="vis">{svg.part_whole(6, [5, 1], r=24)}</div>{choices([6, 5, 1])}', a="6", slide="Which number is the whole: 6, 5 or 1?"),
        dict(q=f'Find the whole.<div class="vis">{svg.part_whole(None, [4, 4], r=24)}</div>', a="8", slide="The parts are 4 and 4. What is the whole?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "some of it"), ("the other part", "the missing part")],
        svg=svg.side_by_side(pwc(4, 3, 0, r=60), pw(4, [3, None], r=50, fs=42), gap=50),
        rule="Know the whole and 1 part. Use a number bond to find the other part.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Ron has 5 pennies. 4 are out. How many are under the cup?", svg=cup(4, "coin"),
             work=miss(4, None, 5), a="1 penny. 4 + 1 = 5",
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
        dict(prompt="10 counters. 3 are out. How many are hidden?", svg=pwc(10, 3, 0),
             work=miss(3, None, 10), a="7. 3 + 7 = 10",
             notes="PARTNER GAME: Partner A takes 10 counters, puts some in each hand and closes one hand. "
                   "Partner B says: 'If the whole is 10 and 3 is a part, then the other part is 7.' Open the hand to check. Swap."),
        dict(prompt="7 children. 2 wear glasses. How many do not wear glasses?", svg=pw(7, [2, None], r=46, fs=38),
             work=miss(2, None, 7), a="5 children. 2 + 5 = 7",
             notes="ACT IT OUT: 7 students stand up, 2 hold up 'glasses' fingers. ASK: 'What is the whole? What is one part?' "
                   "Point to the circles. 'The bond to 7 for 2 is 5.' Write 2 + 5 = 7."),
        dict(prompt="9 apples. 5 are red. How many are green?",
             svg=who_has([("Red", many("apple", 5)), ("Green", "?")]),
             work=miss(5, None, 9), a="4 green apples. 5 + 4 = 9",
             notes="ASK: 'How many apples in total? That is the whole: 9. The red apples are one part: 5. The green apples are the other part.' "
                   "Partners use 9 counters to check. 'The bond to 9 for 5 is 4.'"),
        dict(prompt="Tiny is thinking of a number. What is it?", svg=think("Tiny", "4 more than|my number is 6"),
             work=miss(None, 4, 6), a="2. 2 + 4 = 6",
             notes="READ the cloud twice. SAY: '6 is the whole. 4 is a part. Tiny's number is the other part.' "
                   "Draw a part-whole model: 6 on top, 4 in one part. 'The bond to 6 for 4 is 2.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Mo has 8 marbles. 5 are out. How many are in the cup?", svg=cup(5, "marble"),
             work=miss(None, 5, 8), a="3 marbles. 3 + 5 = 8"),
        dict(stars=1, prompt="The whole is 6. One part is 3. Find the other part.", svg=pw(6, [3, None], r=46, fs=38),
             work=miss(3, None, 6), a="3. 3 + 3 = 6"),
        dict(stars=1, prompt="The whole is 7. One part is 6. Find the other part.", svg=pwc(7, 6, 0),
             work=miss(6, None, 7), a="1. 6 + 1 = 7"),
        dict(stars=2, prompt="8 crayons. 6 are red. How many are blue?", svg=pw_side(8, [6, None]),
             work=miss(None, 6, 8), a="2 blue crayons. 2 + 6 = 8"),
        dict(stars=2, prompt="The whole is 5. One part is 1. Find the missing part.", svg=pw_up(5, [None, 1]),
             work=frame(f"5 = {BOX} + 1"), a="4. 5 = 4 + 1"),
        dict(stars=2, prompt="The whole is 10. One part is 5. Find the missing part.", svg=pw(10, [5, None], r=46, fs=38),
             work=frame(f"10 = 5 + {BOX}"), a="5. 10 = 5 + 5"),
        dict(stars=3, prompt="Kim is thinking of a number. What is it?", svg=think("Kim", "2 more than|my number is 9"),
             work=miss(None, 2, 9), a="7. 7 + 2 = 9"),
        dict(stars=3, prompt="The whole is 9. One part is 2. The other part is 6. True or false?", svg=pw(9, [2, None], r=46, fs=38),
             work=TF + frame(f"2 + {SBOX} = 9"), a="False. 2 + 7 = 9, so the other part is 7"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 5. One part is 2. Find the other part.", svg=pw(5, [2, None]),
             work=frame(f"If the whole is 5 and 2 is a part, then the other part is {BOX}."), a="3. 2 + 3 = 5"),
        dict(wide=True, prompt="Complete 3 + ___ = 7. How do you know?", svg=pw(7, [3, None]),
             work=miss(3, None, 7) + frame(f"I know because 3 and {SBOX} make 7."), a="4. 3 + 4 = 7, the bond to 7 for 3 is 4"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: order, number words, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number bonds within 10: what goes with 2 to make 4?</li><li>Part-whole model: which circle is the whole?</li><li>Find the whole from 2 parts: 4 and 4 make 8.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 10 are not fluent, finding a part becomes counting. Secure bonds to 5 and 10 with counters first, and run the TA pre-teach (3 red + 1 yellow counters on a part-whole mat) before 3 + ___ = 5.</div>""",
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
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“If the whole is ___ and ___ is a part, then the other part is ___.” “The bond to ___ for ___ is ___.”</p><h4>Support</h4><p>Part-whole mats, counters, a cup and ten frames on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: point along a 0 to 20 number track for order; say the number word together, then find it; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Bonds within 10: what goes with 2 to make 4?", say="“2 plus what is equal to 4?”",
        ell="Students say “2 and 2 make 4.”", tier2="Count the empty circles. Give 4 real counters to cover the circles.",
        watch="Writing 6 (adding 2 and 4). Say: “4 is the total. What goes with 2?”",
        stuck="Gate: if bonds are not fluent, rehearse bonds to 5, then to 10, with counters before the lesson."),
    _gd(point="The whole is all of it: the top circle, the biggest number.", say="“Which circle is the whole? Which are the parts?”",
        ell="Point and chorus: “whole”, “part”, “part”.", tier2="Put 6 counters on the whole circle, then split them 5 and 1.",
        watch="Circling 5 (the first number). Say: “The whole is all of it. Which is the biggest?”"),
    _gd(point="Find the whole: put the parts together.", say="“The parts are 4 and 4. What is the whole?”",
        ell="Stem: “4 is a part, 4 is a part and 8 is the whole.”", tier2="Count on from 4 with counters: 5, 6, 7, 8.",
        watch="Writing 4 or 44. Say: “Put the parts together. 4 and 4 more.”",
        stuck="Run the TA pre-teach: counters in the whole circle, then split into the parts."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Know the whole and one part, then use a number bond to find the other part.",
                       ell="Pre-teach 3 words only: whole, part, the other part. Point to each circle as you say it; students repeat.",
                       student="“If the whole is ___ and ___ is a part, then the other part is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: counters on a part-whole mat, with one part hidden in a closed hand, before any number sentence.",
                       watch="Adding the two numbers you can see. Say: “Is the answer bigger than the whole? Then it is not a part.”")
for p, g in zip(L["ido"], [
    _gd(point="A hidden part: the whole is 5, we see 4, the bond gives the other part.",
        steps="1. Say the whole: 5. 2. Say the part you see: 4. 3. Think of the bond: 4 and 1 make 5. 4. Lift the cup to check.",
        say="“If the whole is 5 and 4 is a part, then the other part is 1.”", student="“The bond to 5 for 4 is 1.”",
        ell="Pre-teach “penny” and “under the cup” with real objects.", tier2="Use 5 real coins and a real cup. Let a student lift the cup.",
        watch="Saying 9 (adding 4 and 5). Say: “There are only 5 pennies. Can a part be 9?”"),
    _gd(point="Read a part-whole model: whole 10, part 6, the other part is empty.",
        steps="1. Point to the whole. 2. Point to the part. 3. Use the bond to 10. 4. Draw the counters and write 6 + 4 = 10.",
        say="“What goes with 6 to make 10?”", student="“If the whole is 10 and 6 is a part, then the other part is 4.”",
        ell="Point to each circle: whole, part, the other part. Students echo.", tier2="Show 6 on a ten frame: count the empty squares.",
        watch="Writing 16 or 10 in the box. Say: “The box is the other part, not the whole.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Hide-a-part: use the bond to 10, not counting.", say="“If the whole is 10 and 3 is a part, what is the other part?”",
        student="“The bond to 10 for 3 is 7.”", ell="Partners take turns: one hides, one says the stem.",
        tier2="Use a ten frame: 3 counters, count the empty squares.",
        watch="Counting up on fingers from 3. Say: “Which bond makes 10? You know this one.”"),
    _gd(point="Map a story onto the part-whole model.", say="“What is the whole? What is one part?”",
        student="“If the whole is 7 and 2 is a part, then the other part is 5.”", ell="Act it out: 7 students, 2 with “glasses” fingers. Pre-teach “glasses”.",
        tier2="Forced choice first: “Is 7 the whole or a part?”", watch="Writing 9 (adding 7 and 2). Say: “There are 7 children. Can a part be 9?”"),
    _gd(point="Colours make the parts: red apples and green apples make the whole.", say="“How many apples in total? How many are red?”",
        student="“The bond to 9 for 5 is 4.”", ell="Point to the red apples, then the empty green box. Students say “red”, “green”.",
        tier2="Take 9 counters: put 5 on the red apples, the rest are green.", watch="Writing 5 (copying the red part). Say: “5 are red. How many are not red?”"),
    _gd(point="Find the number: the whole is 6, 4 is a part.", say="“What is the whole? Tiny's number is the other part.”",
        student="“Tiny's number is 2. 2 and 4 make 6.”", ell="Read the cloud twice. Pre-teach “thinking”: point to your head.",
        tier2="Draw the part-whole model for them: 6 on top, 4 in one part.", watch="Saying 10 (adding 4 and 6). Say: “6 is the whole. Find the part.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Hidden part: the whole is 8, 5 are out.", steps="1. The whole is 8. 2. 5 are out. 3. The bond to 8 for 5 is 3.",
        tell="“8 marbles in total. How many are hiding in the cup?”", ell="Point to the cup: “under the cup” or “in the cup”.",
        tier2="Use 8 real marbles or counters and a cup.", watch="Writing 13 (adding 5 and 8). Say: “There are only 8 marbles.”"),
    _gd(point="Part-whole model: find the empty part.", steps="1. Touch the whole: 6. 2. Touch the part: 3. 3. 3 and ___ make 6.",
        tell="“The top circle is the whole. Find the other part.”", ell="Say the stem with a partner before writing.",
        tier2="Put 6 counters on the whole, move 3 to one part.", watch="Writing 9 (adding 6 and 3). Say: “Is 9 bigger than the whole? It can not be a part.”"),
    _gd(point="Counters in the model: find the other part.", steps="1. The whole is 7. 2. Count the red: 6. 3. 6 and ___ make 7. 4. Draw the counters.",
        tell="“Draw counters in the empty part. Check: do they make 7?”", ell="Students say “The bond to 7 for 6 is 1.”",
        tier2="Count on from 6 to 7 on fingers, then name the bond.", watch="Drawing 7 counters in the empty part. Say: “7 is all of them. How many more to make 7?”"),
    _gd(point="★★ A story on a part-whole model on its side.", steps="1. The whole is 8 crayons. 2. 6 are red. 3. The blue are the other part.",
        tell="“The whole can be on the side. It is the circle with 2 lines.”", ell="Pre-teach “crayons”, “red”, “blue” with real crayons.",
        tier2="Turn the sheet so the whole is on top.", watch="Writing 14 (adding 6 and 8). Say: “8 crayons in total. Can blue be 14?”"),
    _gd(point="★★ Upside-down model and the whole first: 5 = ___ + 1.", steps="1. Find the whole: 5. 2. One part is 1. 3. 1 and 4 make 5.",
        tell="“The whole can be at the bottom. The = can come first.”", ell="Read it: “5 is equal to ___ plus 1.”",
        tier2="Turn the sheet upside down so the whole is on top.", watch="Writing 6 (adding 5 and 1). Say: “5 is the whole. Find the part.”"),
    _gd(point="★★ Bond to 10: 10 = 5 + ___.", steps="1. The whole is 10. 2. One part is 5. 3. 5 and 5 make 10.",
        tell="“Use your bonds to 10. Do you need to count?”", ell="Read it: “10 is equal to 5 plus ___.”",
        tier2="Show 5 on a ten frame. Count the empty squares.", watch="Writing 15. Say: “10 is the whole. The parts are smaller.”"),
    _gd(point="★★★ “2 more than my number is 9”: the whole is 9, 2 is a part.", steps="1. The whole is 9. 2. 2 is a part. 3. Kim's number is the other part: 7.",
        tell="“The biggest number is the whole. Kim's number is a part.”", ell="Read the cloud twice. Act it out with 9 cubes.",
        tier2="Draw a part-whole model: 9 on top, 2 in a part.", watch="Saying 11 (adding 2 and 9). Say: “9 is the whole. Find the part.”",
        reveals="Can find a part in words. Skip if overloaded."),
    _gd(point="★★★ Check a part: does 2 + 6 make 9?", steps="1. The whole is 9. 2. One part is 2. 3. Check: 2 + 6 = 8, not 9. 4. Circle false. The other part is 7.",
        tell="“Check it: do the 2 parts make the whole?”", ell="Forced choice: “True or false?” then “false, because 2 and 7 make 9”.",
        tier2="Count 9 counters: move 2, count the rest.", watch="Saying true without checking. Say: “Put 2 and 6 together. Is it 9?”",
        reveals="Checks a part against the whole. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find a part with the stem.", ell="Read the stem aloud.", tier2="Counters allowed on the model.",
        watch="Writing 7 (adding 5 and 2). Say: “5 is the whole. Find the other part.”",
        reveals="Finds the other part (3). Students who write 7 need counters on a part-whole mat tomorrow."),
    _gd(point="Use a bond, not adding: 3 + ___ = 7.", ell="Stem: “I know because 3 and 4 make 7.”", tier2="A ten frame is allowed.",
        watch="Writing 10 (adding 3 and 7). Say: “7 is the whole. What goes with 3?”", reveals="Uses the bond (4) and can explain it."),
]): p["guide"] = g
