"""Kindergarten · Fact families - the eight facts.
Sources: WRM Y1 Autumn Block 2 Step 13 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: part-whole models, rows of pictures,
two-colour counters and digit cards, big and uncluttered for SPED/ELL Kindergarten students.
Note: on this site the step comes before "Subtraction - find a part", so the minus sign is introduced here gently,
always read off the part-whole model (whole first)."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import group, triangle_big
from defs.k_number_bonds_to_10 import square
from defs._k_w13 import (who_has, many, pw, pw_up, pw_side, crow, cards, pics_row, crossed, miss, sub_sent, two_col,
                         fam8, fam8_text, pw_pics, pwc, TF, RED, GRN, MINUS)

M = MINUS


def sb(*a, **k):
    return sub_sent(*a, bx=SBOX, **k)


def ad(*a, **k):
    return miss(*a, bx=SBOX, **k)


L = dict(
    id="K_Fact_families_the_eight_facts", warm_h=30, check_h=48,
    tools=["counters", "cube", "tenframe", "dots"],
    grade="Kindergarten",
    title="Fact families - the eight facts",
    ican="I can write the 8 facts for 2 parts and a whole.",
    ccss="K.OA.A.1, 1.OA.B.3, 1.OA.B.4",
    wrm="WRM Year 1 · Autumn Block 2 · Step 13",
    warm_domains=["Order", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">8, 9, 10, {SBOX}</p>', a="11", slide="8, 9, 10, ___"),
             high=dict(q=f'Count back.<p class="big">14, 13, 12, {SBOX}</p>', a="11", slide="14, 13, 12, ___")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([6, 10])}', a="10", slide="Which is bigger: 6 or 10?"),
             high=dict(q=f'Circle the <b>smaller</b> number.{choices([18, 13])}', a="13", slide="Which is smaller: 18 or 13?")),
        dict(low=dict(q=f'Circle the <b>small</b> circle.<div class="vis">{wshapes("square", "circle_s", "circle")}</div>', a="the small circle (2nd shape)", slide="Circle the small circle."),
             high=dict(q=f'Circle the <b>2</b> rectangles.<div class="vis">{wshapes("square", "rect_tall", "rect")}</div>', a="the 2nd and 3rd shapes", slide="Circle the 2 rectangles.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> line.<div class="vis">{wlines(210, 120)}</div>', a="the bottom line", slide="Circle the shorter line."),
             high=dict(q=f'Circle the <b>2</b> pencils that are the same length.<div class="vis">{wpencils(180, 120, 180)}</div>', a="the top and bottom pencils", slide="Circle the 2 pencils that are the same length.")),
    ],
    prereq=[
        dict(q=f'Write 2 additions.<div class="vis">{svg.part_whole(8, [5, 3], r=24)}</div><p class="big">5 + 3 = {SBOX}</p><p class="big">3 + 5 = {SBOX}</p>',
             a="8 and 8", slide="5 + 3 = ___ and 3 + 5 = ___"),
        dict(q=f'Whole first.<div class="vis">{svg.part_whole(8, [5, 3], r=24)}</div><p class="big">8 = 5 + {SBOX}</p>', a="3", slide="8 = 5 + ___"),
        dict(q=f'5 take away 2.<div class="vis">{crossed(5, 2, r=14, gap=36)}</div><p class="big">{SBOX} are left</p>', a="3", slide="5 counters. Take away 2. How many are left?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "some of it"), ("fact family", "all 8 facts from the same 3 numbers")],
        svg=pw_pics(5, many("balloon", 2, RED), many("balloon", 3, GRN), r=70, s=42),
        rule=f"Same 3 numbers. 4 add facts and 4 subtract facts. In a subtract fact the whole comes first, before the {M}.",
        stem="___ is a part, ___ is a part and ___ is the whole.",
    ),
    ido=[
        dict(prompt="2 red balloons. 3 green balloons. 5 in total.",
             svg=pw_pics(5, many("balloon", 2, RED), many("balloon", 3, GRN)),
             work=two_col(ad(2, 3) + ad(3, 2), sb(5, 2) + sb(5, 3)), a=f"2 + 3 = 5, 3 + 2 = 5, 5 {M} 2 = 3, 5 {M} 3 = 2",
             notes="SAY the stem: '2 is a part, 3 is a part and 5 is the whole.' Write 2 + 3 = 5 and 3 + 2 = 5 (the parts swap). "
                   f"Then TEACH the minus: '5 balloons. 2 fly away. 3 are left: 5 {M} 2 = 3.' Cover the red part with your hand. "
                   f"'The whole comes first, before the {M}.' Then 5 {M} 3 = 2."),
        dict(prompt="Write the 4 subtract facts. The whole comes first.", svg=pw(6, [2, 4]),
             work=two_col(sb(6, 2) + sb(6, 4), sb(6, 2, eq_first=True) + sb(6, 4, eq_first=True)),
             a=f"6 {M} 2 = 4, 6 {M} 4 = 2, 4 = 6 {M} 2, 2 = 6 {M} 4",
             notes=f"POINT to the whole: 6. 'Take away a part, the other part is left.' Write 6 {M} 2 = 4 and 6 {M} 4 = 2. "
                   f"Then swap the = side, like we did for add facts: 4 = 6 {M} 2 and 2 = 6 {M} 4. Read: '4 is equal to 6 take away 2.'"),
        dict(wide=True, prompt="The whole is 9. The parts are 5 and 4. Write all 8 facts.",
             work=fam8(9, 5, 4), a=fam8_text(9, 5, 4),
             notes="BUILD the family in order: 4 add facts on the left (parts swap, then the whole first), "
                   f"4 subtract facts on the right (whole first, before the {M}). COUNT them with the class: 1 to 8. "
                   "SAY: 'All the facts from the same 3 numbers are a fact family. I know I have them all because there are 8.'"),
    ],
    wedo=[
        dict(prompt="3, 7 and 10. Finish the facts.", svg=pw_up(10, [3, 7]),
             work=two_col(ad(3, 7) + ad(7, 3), sb(10, 3) + sb(10, 7)), a=f"10, 10, 7, 3",
             notes="ASK: 'Where is the whole? It is at the bottom this time.' Partners say the stem: '3 is a part, 7 is a part and 10 is the whole.' "
                   f"Then fill the facts. Check each subtract fact starts with 10."),
        dict(prompt=f"Tiny wrote 4 = 1 + 5 and 4 {M} 1 = 5. Fix them.", svg=pw(5, [4, 1]),
             work=two_col(ad(1, None, 5, eq_first=True), sb(5, 1)), a=f"5 = 1 + 4 and 5 {M} 1 = 4",
             notes="ASK: 'Which number is the whole? Is 4 the whole?' No: 5 is the whole. Use the rules: 'part + part = whole' and "
                   f"'whole {M} part = part'. Fix: 5 = 1 + 4 and 5 {M} 1 = 4."),
        dict(prompt="4 red and 3 yellow. Write the 2 subtract facts.", svg=pwc(7, 4, 3),
             work=two_col(sb(7, 4), sb(7, 3)), a=f"7 {M} 4 = 3 and 7 {M} 3 = 4",
             notes="ASK: 'What is the whole? 7. The parts? 4 and 3.' Cover the red with your hand: 'Take away 4, 3 are left.' "
                   f"Write 7 {M} 4 = 3. Cover the yellow: 7 {M} 3 = 4."),
        dict(prompt=f"3 + 4 = 7, 4 + 3 = 7, 7 {M} 3 = 4, 7 {M} 4 = 3. There are 4 more facts. True or false?", svg=pw(7, [3, 4]),
             work=TF + f'<p class="frame">7 = 3 + {SBOX} &nbsp; 4 = 7 {M} {SBOX}</p>', a=f"True. 7 = 3 + 4, 7 = 4 + 3, 4 = 7 {M} 3, 3 = 7 {M} 4",
             notes="COUNT the facts on the board: 4. 'A fact family has 8. Which are missing?' The whole-first ones: 7 = 3 + 4, 7 = 4 + 3, "
                   f"4 = 7 {M} 3, 3 = 7 {M} 4. True."),
    ],
    youdo=[
        dict(stars=1, prompt="Finish the facts.", svg=pw(6, [4, 2], r=46, fs=38),
             work=two_col(ad(4, 2) + ad(2, 4), sb(6, 4) + sb(6, 2)), a="6, 6, 2, 4"),
        dict(stars=1, prompt="Finish the facts. The whole is first.", svg=pw(8, [5, 3], r=46, fs=38),
             work=two_col(ad(5, None, 8, eq_first=True) + ad(None, 5, 8, eq_first=True), sb(8, 5) + sb(8, 3)), a="3, 3, 3, 5"),
        dict(stars=1, prompt="3 sheep and 5 cows. Finish the facts.",
             svg=who_has([("Sheep", many("sheep", 3)), ("Cows", many("cow", 5))], lw=112),
             work=two_col(ad(3, 5) + ad(5, 3), sb(8, 3) + sb(8, 5)), a="8, 8, 5, 3"),
        dict(stars=2, prompt="2 apples and 7 bananas. Finish the facts. The answer is first.",
             svg=who_has([("Apples", many("apple", 2, GRN)), ("Bananas", many("banana", 7))], lw=140),
             work=two_col(ad(2, 7, eq_first=True) + ad(7, 2, eq_first=True), sb(9, 2, eq_first=True) + sb(9, 7, eq_first=True)), a=f"9 = 2 + 7, 9 = 7 + 2, 7 = 9 {M} 2, 2 = 9 {M} 7"),
        dict(stars=2, prompt="Finish the 4 subtract facts.", svg=pw_side(9, [6, 3]),
             work=two_col(sb(9, 6) + sb(9, 3), sb(9, 6, eq_first=True) + sb(9, 3, eq_first=True)),
             a=f"9 {M} 6 = 3, 9 {M} 3 = 6, 3 = 9 {M} 6, 6 = 9 {M} 3"),
        dict(stars=2, prompt=f"Tiny wrote 1 {M} 6 = 5. Is Tiny right?", svg=pw(6, [1, 5], r=46, fs=38),
             work=yes_no() + sb(), a=f"No. The whole comes first: 6 {M} 1 = 5"),
        dict(stars=3, wide=True, prompt="Use the cards. Write 4 subtract facts.", svg=cards(4, 6, 10),
             work=two_col(sb() + sb(), sb(eq_first=True) + sb(eq_first=True)),
             a=f"10 {M} 4 = 6, 10 {M} 6 = 4, 6 = 10 {M} 4, 4 = 10 {M} 6"),
        dict(stars=3, wide=True, prompt="2 T-shirts have spots. 3 do not. Write all 8 facts.",
             svg=who_has([("Spots", many("spotty", 2)), ("Plain", [("shirt", "#f28c28"), ("shirt", "#2f6fd1"), ("shirt", "#d62828")])], lw=104),
             work=fam8(5, 2, 3), a=fam8_text(5, 2, 3)),
    ],
    exit=[
        dict(wide=True, prompt="The 4 add facts are done. Finish the 4 subtract facts.", svg=pw(7, [2, 5]),
             work=two_col(sb(7, 2) + sb(7, 5), sb(7, 2, eq_first=True) + sb(7, 5, eq_first=True)),
             a=f"7 {M} 2 = 5, 7 {M} 5 = 2, 5 = 7 {M} 2, 2 = 7 {M} 5"),
        dict(wide=True, prompt=f"8 {M} 3 = 5, so 3 {M} 8 = 5. True or false?", svg=pw(8, [3, 5]),
             work=TF + f'<p class="frame">The whole is {BOX}.</p>', a=f"False. The whole (8) must come first. 3 {M} 8 does not work"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 13 · Fact families - the eight facts"
L["guide_url"] = "https://drive.google.com/file/d/1-u8pm-Zg5dCOWDaqLE9sIYFgtLdOF8sD/view"
L["guide"] = {
    "Title": f"""<h4>Lesson in one sentence</h4><p>One part-whole model gives a family of 8 facts (4 add, 4 subtract): “___ is a part, ___ is a part and ___ is the whole.”</p>
<div class="dnm"><b>Do not miss:</b> same 3 numbers, 8 facts. Add facts can swap (3 + 5 = 5 + 3); subtract facts cannot: the whole always comes first, right before the {M}. Count to 8 to check.</div>
<h4>Key model</h4><p>Part-whole model (whole on top, two parts below), with counters or cubes on the mat.</p>
<h4>Avoid</h4><p>Flipping a subtraction (5 {M} 2 = 3 so 2 {M} 5 = 3). Missing-number problems: first read all 8 facts from a model.</p>
<h4>Site order</h4><p>On this site this lesson comes before “Subtraction - find a part”, so the {M} sign is new: read every subtract fact off the model as “whole take away a part leaves the other part”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: order, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Addition fact families: from 5, 3 and 8, write 2 additions.</li><li>The whole first: 8 = 5 + 3.</li><li>Take away: 5 counters, take away 2, 3 are left.</li></ul>
<div class="dnm"><b>Gate:</b> if the part-whole model is not secure (which number is the whole, which are the parts), stay there. Run the WR TA pre-teach (counters on a part-whole model, then the 4 addition facts) first.</div>""",
    "Learn": f"""<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = some of it</li><li><b>fact family</b> = all 8 facts from the same 3 numbers</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What are the parts?”</li><li>“What addition sentences can you write? Can you write them another way?”</li><li>“Now the subtractions: the whole always comes first, before the {M}.”</li><li>“How do you know you have found them all?”</li></ul>
<h4>Routine</h4><p>Read the model, say part-part-whole, write the 4 add facts, write the 4 subtract facts, count to 8.</p>""",
    "I Do": f"""<h4>Teaching route</h4><ol><li>Name the whole and the parts (balloons 2, 3, 5).</li><li>Write the add facts: the parts swap.</li><li>Teach the {M}: cover a part, “take away”, the other part is left.</li><li>Write the subtract facts: the whole first.</li><li>Write all 8 and count them.</li></ol>
<h4>Watch for</h4><ul><li><b>Puts a part before the {M} (3 {M} 8):</b> “Which number is the whole? That one goes first.”</li></ul>""",
    "We Do": f"""<h4>Partner talk</h4><p>Partner A points to the whole and the parts and says the stem. Partner B says a fact. Swap until all 8 are said.</p>
<h4>Watch for</h4><ul><li><b>Writes part = part + whole (Tiny: 4 = 1 + 5):</b> “part + part = whole. whole {M} part = part.” Fix it to 5 = 1 + 4.</li><li><b>Misses facts:</b> “Count them. There should be 8. Which one is missing?”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers (2, 1, 3) first, then come back to the model.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep part-whole mats, counters and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: from one model, write the add facts and the subtract facts with the whole first. Leave the digit cards and the full 8-fact T-shirt question until 4 facts are secure.</p>""",
    "Exit": f"""<h4>Exit ticket (about 4 minutes)</h4><ul><li>2, 5, 7: the 4 add facts are given; students write 7 {M} 2 = 5, 7 {M} 5 = 2, 5 = 7 {M} 2, 2 = 7 {M} 5 to finish the family of 8. Shows: subtract facts with the whole placed correctly.</li><li>8 {M} 3 = 5 so 3 {M} 8 = 5: False. Shows: knows subtraction does not swap.</li></ul>
<h4>Show call</h4><p>Bag and cup: 5 counters split between a bag and a cup. “Write 8 number sentences for your split. How do you know you have them all?”</p>""",
    "Sheet": f"""<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a part, ___ is a part and ___ is the whole.” “I know I have them all because there are 8.” “I can not swap a subtraction. The whole must come first.”</p><h4>Support</h4><p>Part-whole mats, two-colour counters, cubes and + / {M} / = cards on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: point along a 0 to 20 number track for order; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Addition fact family: the parts swap, the whole stays.", say="“From 5, 3 and 8, write 2 additions.”",
        ell="Stem: “5 plus 3 is equal to 8.”", tier2="Counters on the model: move the 2 parts.",
        watch="Writing 2 (5 take 3). Say: “Plus means put together. 5 and 3 make?”",
        stuck="Gate: if this is not secure, revisit “Fact families - addition facts” first."),
    _gd(point="The whole can come first: 8 = 5 + 3.", say="“Read it: 8 is equal to 5 plus what?”",
        ell="Read “=” as “is equal to”.", tier2="Point to the whole circle, then a part.",
        watch="Writing 13 (adding 8 and 5). Say: “8 is the whole. 5 is a part. Find the other part.”"),
    _gd(point="Take away: some go, the rest are left.", say="“5 counters. Take away 2. How many are left?”",
        ell="Gesture “take away”: sweep 2 counters off the table. Students say “3 are left.”", tier2="Use 5 real counters and remove 2.",
        watch="Counting all 5, crossed ones too. Say: “The crossed ones are gone. Count the ones left.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="One part-whole model gives 8 facts: 4 add, 4 subtract.",
                       ell="Pre-teach 3 words only: whole, part, fact family. Point to the model as you say each; students repeat.",
                       student="“___ is a part, ___ is a part and ___ is the whole.” Rehearse: choral, partner, on your own.",
                       tier2="Keep a part-whole mat with counters on the desk; read every fact off the model. Colour the whole one colour, the parts another.",
                       watch=f"Flipping subtraction like addition. Say: “Add facts can swap. Subtract facts can not: the whole comes first, before the {M}.”")
for p, g in zip(L["ido"], [
    _gd(point=f"2 add facts and 2 subtract facts from one picture. The {M} means take away.",
        steps=f"1. Say the stem. 2. Add: 2 + 3, 3 + 2. 3. Cover a part: 5 {M} 2. 4. Cover the other part: 5 {M} 3.",
        say="“2 is a part, 3 is a part and 5 is the whole.”", student=f"“5 {M} 2 = 3. 5 take away 2 is 3.”",
        ell=f"Pre-teach the {M} sign: say “take away” and sweep 2 balloons away with your hand.",
        tier2="5 real counters, 2 red and 3 green. Remove the red ones to show 5 take away 2.",
        watch=f"Writing 2 {M} 5. Say: “Which number is the whole? It goes first, before the {M}.”"),
    _gd(point="4 subtract facts: the whole first, and the = can go on either side.",
        steps=f"1. Point to the whole: 6. 2. 6 {M} 2 = 4. 3. 6 {M} 4 = 2. 4. Swap the = side: 4 = 6 {M} 2.",
        say=f"“The whole always comes first, before the {M}.”", student=f"“4 is equal to 6 take away 2.”",
        ell="Read each fact aloud; students echo.", tier2="Cover one part of the model with your hand: the other part is left.",
        watch=f"Writing 4 = 2 {M} 6. Say: “6 is the whole. It comes right before the {M}.”"),
    _gd(point="All 8 facts from 5, 4 and 9.", steps="1. 4 add facts (swap the parts, then the whole first). 2. 4 subtract facts (whole first). 3. Count: 8.",
        say="“How do you know you have found them all?”", student="“I know I have them all because there are 8.”",
        ell="Chorus each fact as you write it.", tier2="Give the 4 add facts first, then the 4 subtract facts, as 2 small jobs.",
        watch="Missing a fact (writes 6 or 7). Say: “Count them. There should be 8. Which one is missing?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="The whole can be at the bottom. Read the model, then the facts.", say="“Where is the whole this time?”",
        student="“3 is a part, 7 is a part and 10 is the whole.”", ell="Partners say the stem together, then one alone.",
        tier2="Turn the sheet so the whole is on top.", watch="Taking 3 as the whole (it is on top). Say: “The whole is the biggest. It is 10.”"),
    _gd(point="Fix the mistakes: part + part = whole; whole − part = part.", say="“Which number is the whole? Is 4 the whole?”",
        student=f"“Tiny is wrong. 5 is the whole. 5 = 1 + 4 and 5 {M} 1 = 4.”", ell="Forced choice: “Is 4 a part or the whole?”",
        tier2="Put 5 counters on the whole circle; split them 4 and 1.",
        watch="Agreeing with Tiny because the numbers match. Say: “Check: is the whole in the right place?”"),
    _gd(point="Read subtract facts off a picture: cover a part.", say="“What is the whole? Take away the red. How many are left?”",
        student=f"“7 {M} 4 = 3.”", ell="Gesture: cover the red counters with your hand, say “take away 4”.",
        tier2="Real counters: 4 red, 3 yellow. Remove one colour at a time.",
        watch=f"Writing 4 {M} 7. Say: “7 is all of them. Start with 7.”"),
    _gd(point="A fact family has 8. Find the 4 whole-first facts.", say="“How many facts are there? How many more do we need?”",
        student="“There are 4 more: 7 = 3 + 4, 7 = 4 + 3, 4 = 7 − 3, 3 = 7 − 4.”", ell="Count the facts aloud together: 1, 2, 3, 4.",
        tier2="Give a card for each fact; students lay out 8.", watch="Saying false because they only know 4. Say: “Can you write each one the other way round?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="2 add facts, 2 subtract facts from one model.", steps=f"1. The whole is 6. 2. Add the parts. 3. 6 {M} a part.",
        tell=f"“The answer to an add fact is the whole. The answer to a {M} fact is a part.”", ell="Say the stem before writing.",
        tier2="Counters on the model; cover a part to subtract.", watch=f"Writing 10 for 6 {M} 4. Say: “Take away means fewer. 6 take away 4.”"),
    _gd(point="Whole first: 8 = 5 + ___, and 8 − 5.", steps=f"1. The whole is 8. 2. 8 = 5 + 3. 3. 8 {M} 5 = 3.",
        tell="“The whole can go first. The box is a part.”", ell="Read “8 is equal to 5 plus ___.”",
        tier2="8 counters: move 5, count the rest.", watch="Writing 13 (adding 8 and 5). Say: “8 is the whole. Find the part.”"),
    _gd(point="Make a model from a picture: sheep and cows.", steps=f"1. Count the sheep: 3. 2. Count the cows: 5. 3. The whole: 8. 4. Write the facts.",
        tell="“Count each animal row. All the animals are the whole.”", ell="Pre-teach “sheep” and “cows”: point and say.",
        tier2="Draw a part-whole model first: 8 on top, 3 and 5 below.", watch=f"Writing 8 {M} 8. Say: “Take away a part, not the whole.”"),
    _gd(point="★★ All 3 numbers come from the picture: 2, 7 and 9.", steps="1. Count the apples. 2. Count the bananas. 3. Find the whole. 4. Write the facts.",
        tell="“First find the 3 numbers. Which is the whole?”", ell="Pre-teach “apples” and “bananas”.",
        tier2="Put a counter on each fruit, then count them all.", watch="Using 7 as the whole. Say: “All the fruit together is the whole.”"),
    _gd(point="★★ 4 subtract facts from a model on its side.", steps=f"1. The whole is 9. 2. 9 {M} 6, 9 {M} 3. 3. Swap the = side.",
        tell=f"“Every subtract fact starts with 9 or ends with 9 on the other side of =.”", ell="Read each fact aloud with a partner.",
        tier2="Turn the sheet so the whole is on top.", watch=f"Writing 6 {M} 9. Say: “9 is the whole. It goes before the {M}.”"),
    _gd(point="★★ Subtraction does not swap.", steps=f"1. Find the whole: 6. 2. Is it first? 3. Write 6 {M} 1 = 5.",
        tell=f"“Look for the whole. It must come first, before the {M}.”", ell=f"Stem: “Tiny is wrong. The whole must come first.”",
        tier2=f"Try it with counters: you have 1. Can you take away 6?", watch="Saying yes because the numbers are right. Say: “Can you take 6 from 1?”"),
    _gd(point="★★★ Find the whole from 3 cards, then the subtract facts.", steps=f"1. The biggest card is the whole: 10. 2. 10 {M} 4, 10 {M} 6. 3. Swap the = side.",
        tell="“The biggest number is the whole.”", ell="Point to each card and name it: whole, part, part.",
        tier2="Draw a part-whole model with the 3 cards first.", watch=f"Writing 4 {M} 10. Say: “Which card is the whole?”",
        reveals="Finds the whole from 3 numbers. Skip if overloaded."),
    _gd(point="★★★ The full family of 8 from a picture.", steps="1. Spots: 2. No spots: 3. Whole: 5. 2. 4 add facts. 3. 4 subtract facts. 4. Count: 8.",
        tell="“Count your facts. You need 8.”", ell="Pre-teach “spots”: point to the spotty T-shirts.",
        tier2="Draw the part-whole model first. Give the 4 add facts first, then the 4 subtract facts.",
        watch="Stopping at 4 facts. Say: “Can you write each one another way?”", reveals="Writes all 8. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Finish the family of 8: the 4 subtract facts, whole first.", ell="Read the 4 add facts aloud first.", tier2="Counters on the model allowed.",
        watch=f"Writing 2 {M} 7 or only 2 facts. Say: “The whole comes first. Can you write each one the other way?”",
        reveals="Completes all 8 with the whole placed correctly. Students who flip need the cover-a-part routine tomorrow."),
    _gd(point="Subtraction is not like addition: it does not swap.", ell="Forced choice: “True or false?”", tier2="Try it with 3 counters: can you take away 8?",
        watch="Saying true because addition swaps. Say: “The whole comes first. 3 is a part.”", reveals="Knows subtraction does not swap."),
]): p["guide"] = g
