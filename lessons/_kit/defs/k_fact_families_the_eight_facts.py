"""Kindergarten · Fact families - the eight facts.
Sources: WRM Y1 Autumn Block 2 Step 13 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: part-whole models, rows of pictures,
two-color counters and digit cards, big and uncluttered for SPED/ELL Kindergarten students.
Note: on this site the step comes before "Subtraction - find a part", so the minus sign is introduced here gently,
always read off the part-whole model (whole first)."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._yb09 import add_intros, add_tools, labels_only
from defs._k_addition import group, triangle_big
from defs.k_number_bonds_to_10 import square
from defs._k_w13 import (who_has, many, pw, pw_up, pw_side, crow, cards, pics_row, crossed, miss, sub_sent, two_col,
                         fam8, fam8_text, pw_pics, pwc, TF, RED, GRN, MINUS)

M = MINUS


def sb(*a, **k):
    return sub_sent(*a, bx=SBOX, **k)


def TC(left, right):
    """two columns of facts (shared helper)."""
    return two_col(left, right)


def ad(*a, **k):
    return miss(*a, bx=SBOX, **k)


def fam8one(w, a, b):
    """the 8 facts, 4 add (left) and 4 subtract (right), each with one number to write (fits a Kindergarten row)."""
    L = miss(a, b, None, bx=SBOX) + miss(b, None, w, bx=SBOX) + miss(a, None, w, eq_first=True, bx=SBOX) + miss(None, a, w, eq_first=True, bx=SBOX)
    R = sub_sent(w, a, None, bx=SBOX) + sub_sent(w, None, a, bx=SBOX) + sub_sent(w, a, None, eq_first=True, bx=SBOX) + sub_sent(w, None, a, eq_first=True, bx=SBOX)
    return TC(L, R)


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
        dict(q=f'How many in all?<div class="vis">{crow(7, 1, 0, r=12, gap=28)}</div><p class="big">{SBOX}</p>', a="8", slide="7 red and 1 yellow. How many in all?"),
        dict(q=f'10 = 8 + ? Circle the missing part.{choices([2, 18])}', a="2", slide="10 = 8 + ___"),
        dict(q=f'7 take away 1.<div class="vis">{crossed(7, 1, r=14, gap=36)}</div><p class="big">{SBOX} are left</p>', a="6", slide="7 counters. Take away 1. How many are left?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "some of it"), ("fact family", "all 8 facts from the same 3 numbers")],
        svg=pw_pics(5, many("balloon", 2, RED), many("balloon", 3, GRN), r=70, s=42),
        rule=f"Same 3 numbers. 4 add facts and 4 subtract facts. In a subtract fact the whole comes first, before the {M}.",
        stem="___ is a part, ___ is a part and ___ is the whole.",
    ),
    ido=[
        dict(wide=True, prompt="2 red balloons. 3 green balloons. 5 in total.",
             svg=labels_only(pw_pics(5, many("balloon", 2, RED), many("balloon", 3, GRN), r=56, s=34)),
             work=TC(ad(2, 3) + ad(3, 2), sb(5, 2) + sb(5, 3)), a=f"2 + 3 = 5, 3 + 2 = 5, 5 {M} 2 = 3, 5 {M} 3 = 2",
             notes="SAY the stem: '2 is a part, 3 is a part and 5 is the whole.' Write 2 + 3 = 5 and 3 + 2 = 5 (the parts swap). "
                   f"Then TEACH the minus: '5 balloons. 2 fly away. 3 are left: 5 {M} 2 = 3.' Cover the red part with your hand. "
                   f"'The whole comes first, before the {M}.' Then 5 {M} 3 = 2."),
        dict(wide=True, prompt="The whole is 9. The parts are 5 and 4. Write all 8 facts.",
             work=fam8one(9, 5, 4), a=fam8_text(9, 5, 4),
             notes="BUILD the family in order: 4 add facts on the left (parts swap, then the whole first), "
                   f"4 subtract facts on the right (whole first, before the {M}). COUNT them with the class: 1 to 8. "
                   "SAY: 'All the facts from the same 3 numbers are a fact family. I know I have them all because there are 8.'"),
    ],
    wedo=[
        dict(prompt="Finish the facts.", svg=labels_only(pw_up(10, [3, 7], r=34, fs=30)),
             work=ad(3, 7) + sb(10, 3), a=f"3 + 7 = 10, 10 {M} 3 = 7",
             notes="ASK: 'Where is the whole? It is at the bottom this time.' Partners say the stem: '3 is a part, 7 is a part and 10 is the whole.' "
                   f"Then fill the facts. Check each subtract fact starts with 10."),
        dict(prompt=f"Khawla wrote 4 = 1 + 5. Fix it.", svg=labels_only(pw(5, [4, 1])),
             work=ad(1, None, 5, eq_first=True), a="5 = 1 + 4",
             notes="ASK: 'Which number is the whole? Is 4 the whole?' No: 5 is the whole. Use the rules: 'part + part = whole' and "
                   f"'whole {M} part = part'. Fix: 5 = 1 + 4 and 5 {M} 1 = 4."),
        dict(prompt="4 red and 3 yellow. Write the 2 subtract facts.", svg=labels_only(pwc(7, 4, 3)),
             work=sb(7, 4) + sb(7, 3), a=f"7 {M} 4 = 3 and 7 {M} 3 = 4",
             notes="ASK: 'What is the whole? 7. The parts? 4 and 3.' Cover the red with your hand: 'Take away 4, 3 are left.' "
                   f"Write 7 {M} 4 = 3. Cover the yellow: 7 {M} 3 = 4."),
        dict(prompt=f"Joud wrote 4 facts for 1, 8 and 9. Joud says there are 4 more. True or false?", svg=labels_only(pw(9, [1, 8])),
             work=TF, a=f"True. 9 = 1 + 8, 9 = 8 + 1, 8 = 9 {M} 1, 1 = 9 {M} 8",
             notes="COUNT the facts on the board: 4. 'A fact family has 8. Which are missing?' The whole-first ones: 9 = 1 + 8, 9 = 8 + 1, "
                   f"8 = 9 {M} 1, 1 = 9 {M} 8. True."),
    ],
    youdo=[
        dict(stars=1, prompt="Finish the add facts.", svg=labels_only(pw(3, [2, 1], r=28, fs=26)),
             work=ad(2, 1) + ad(1, 2), a="2 + 1 = 3, 1 + 2 = 3"),
        dict(stars=1, prompt="Finish the subtract facts.", svg=labels_only(pw(8, [6, 2], r=28, fs=26)),
             work=sb(8, 6) + sb(8, 2), a=f"8 {M} 6 = 2, 8 {M} 2 = 6"),
        dict(stars=1, prompt="3 sheep and 5 cows. Finish the facts.",
             svg=labels_only(who_has([("Sheep", many("sheep", 3)), ("Cows", many("cow", 5))], lw=112)),
             work=ad(3, 5) + sb(8, 3), a=f"3 + 5 = 8, 8 {M} 3 = 5"),
        dict(stars=2, prompt="Finish the facts.",
             svg=labels_only(pw(9, [2, 7], r=28, fs=26)),
             work=ad(2, 7, eq_first=True) + sb(9, 2, eq_first=True), a=f"9 = 2 + 7, 7 = 9 {M} 2"),
        dict(wide=True, stars=2, prompt="Finish the 4 subtract facts.", svg=labels_only(pw_side(9, [6, 3])),
             work=TC(sb(9, 6) + sb(9, 3), sb(9, 6, eq_first=True) + sb(9, 3, eq_first=True)),
             a=f"9 {M} 6 = 3, 9 {M} 3 = 6, 3 = 9 {M} 6, 6 = 9 {M} 3"),
        dict(stars=2, prompt=f"Jassim wrote 1 {M} 6 = 5. Is Jassim right?", svg=labels_only(pw(6, [1, 5], r=28, fs=26)),
             work=yes_no() + sb(), a=f"No. The whole comes first: 6 {M} 1 = 5"),
        dict(stars=3, wide=True, prompt="Use the cards. Write 2 subtract facts.", svg=labels_only(cards(4, 6, 10)),
             work=sb(10) + sb(10),
             a=f"10 {M} 4 = 6, 10 {M} 6 = 4"),
        dict(stars=3, wide=True, prompt="1 T-shirt has spots. 3 do not. Write all 8 facts.",
             svg=labels_only(who_has([("Spots", many("spotty", 1)), ("Plain", [("shirt", "#f28c28"), ("shirt", "#2f6fd1"), ("shirt", "#d62828")])], lw=104)),
             work=fam8one(4, 1, 3), a=fam8_text(4, 1, 3)),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 7. The parts are 2 and 5. Finish the subtract facts.", svg=labels_only(pw(7, [2, 5], r=34, fs=30)),
             work=TC(sb(7, 2), sb(7, 5)), a=f"7 {M} 2 = 5, 7 {M} 5 = 2"),
        dict(wide=True, prompt=f"8 {M} 3 = 5, so 3 {M} 8 = 5. True or false?", svg=labels_only(pw(8, [3, 5], r=28, fs=26)),
             work=TF, a=f"False. The whole (8) must come first. 3 {M} 8 does not work"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count (fluency), shape (last term), add more (last week), count from 50 to 100 (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Addition fact families: from 7, 1 and 8, write 2 additions.</li><li>The whole first: 10 = 8 + 2.</li><li>Take away: 7 counters, take away 1, 6 are left.</li></ul>
<div class="dnm"><b>Gate:</b> if the part-whole model is not secure (which number is the whole, which are the parts), stay there. Run the WR instructional assistant pre-teach (counters on a part-whole model, then the 4 addition facts) first.</div>""",
    "Learn": f"""<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = some of it</li><li><b>fact family</b> = all 8 facts from the same 3 numbers</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What are the parts?”</li><li>“What addition sentences can you write? Can you write them another way?”</li><li>“Now the subtractions: the whole always comes first, before the {M}.”</li><li>“How do you know you have found them all?”</li></ul>
<h4>Routine</h4><p>Read the model, say part-part-whole, write the 4 add facts, write the 4 subtract facts, count to 8.</p>""",
    "I Do": f"""<h4>Teaching route</h4><ol><li>Name the whole and the parts (balloons 2, 3, 5).</li><li>Write the add facts: the parts swap.</li><li>Teach the {M}: cover a part, “take away”, the other part is left.</li><li>Write the subtract facts: the whole first.</li><li>Write all 8 and count them.</li></ol>
<h4>Watch for</h4><ul><li><b>Puts a part before the {M} (3 {M} 8):</b> “Which number is the whole? That one goes first.”</li></ul>""",
    "We Do": f"""<h4>Partner talk</h4><p>Partner A points to the whole and the parts and says the stem. Partner B says a fact. Swap until all 8 are said.</p>
<h4>Watch for</h4><ul><li><b>Writes part = part + whole (Khawla: 4 = 1 + 5):</b> “part + part = whole. whole {M} part = part.” Fix it to 5 = 1 + 4.</li><li><b>Misses facts:</b> “Count them. There should be 8. Which one is missing?”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers (2, 1, 3) first, then come back to the model.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep part-whole mats, counters and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: from one model, write the add facts and the subtract facts with the whole first. Leave the digit cards and the full 8-fact T-shirt question until 4 facts are secure.</p>""",
    "Exit": f"""<h4>Exit ticket (about 4 minutes)</h4><ul><li>2, 5, 7: all 8 facts. 2 + 5 = 7, 5 + 2 = 7, 7 = 2 + 5, 7 = 5 + 2, 7 {M} 2 = 5, 7 {M} 5 = 2, 5 = 7 {M} 2, 2 = 7 {M} 5. Shows: writes all 8 with the whole placed correctly.</li><li>8 {M} 3 = 5 so 3 {M} 8 = 5: False. Shows: knows subtraction does not swap.</li></ul>
<h4>Show call</h4><p>Bag and cup: 5 counters split between a bag and a cup. “Write 8 number sentences for your split. How do you know you have them all?”</p>""",
    "Sheet": f"""<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a part, ___ is a part and ___ is the whole.” “I know I have them all because there are 8.” “I cannot swap a subtraction. The whole must come first.”</p><h4>Support</h4><p>Part-whole mats, two-color counters, cubes and + / {M} / = cards on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch and count each picture once; trace each shape with a finger; count on from 6 with fingers; count on along a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(point="Add 2 parts to make the whole: 7 and 1 make 8.", say="“7 plus 1 is equal to what?”",
        ell="Stem: “7 plus 1 is equal to 8.”", tier2="Counters on the model: move the 2 parts.",
        watch="Writing 6 (7 take 1). Say: “Plus means put together. 7 and 1 make?”",
        stuck="Gate: if this is not secure, revisit “Fact families - addition facts” first."),
    _gd(point="The whole can come first: 10 = 8 + 2.", say="“Read it: 10 is equal to 8 plus what?”",
        ell="Read “=” as “is equal to”.", tier2="Point to the whole circle, then a part.",
        watch="Writing 18 (adding 10 and 8). Say: “10 is the whole. 8 is a part. Find the other part.”"),
    _gd(point="Take away: some go, the rest are left.", say="“7 counters. Take away 1. How many are left?”",
        ell="Gesture “take away”: sweep 1 counter off the table. Students say “6 are left.”", tier2="Use 7 real counters and remove 1.",
        watch="Counting all 7, the crossed one too. Say: “The crossed ones are gone. Count the ones left.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, part and fact family.", point="One part-whole model gives 8 facts: 4 add, 4 subtract.",
                       ell="Pre-teach 3 words only: whole, part, fact family. Point to the model as you say each; students repeat.",
                       student="“___ is a part, ___ is a part and ___ is the whole.” Rehearse: choral, partner, on your own.",
                       tier2="Keep a part-whole mat with counters on the desk; read every fact off the model. Color the whole one color, the parts another.",
                       watch=f"Flipping subtraction like addition. Say: “Add facts can swap. Subtract facts cannot: the whole comes first, before the {M}.”")
for p, g in zip(L["ido"], [
    _gd(point=f"2 add facts and 2 subtract facts from one picture. The {M} means take away.",
        steps=f"1. Say the stem. 2. Add: 2 + 3, 3 + 2. 3. Cover a part: 5 {M} 2. 4. Cover the other part: 5 {M} 3.",
        say="“2 is a part, 3 is a part and 5 is the whole.”", student=f"“5 {M} 2 = 3. 5 take away 2 is 3.”",
        ell=f"Pre-teach the {M} sign: say “take away” and sweep 2 balloons away with your hand.",
        tier2="5 real counters, 2 red and 3 green. Remove the red ones to show 5 take away 2.",
        watch=f"Writing 2 {M} 5. Say: “Which number is the whole? It goes first, before the {M}.”"),
    _gd(point="All 8 facts from 5, 4 and 9.", steps="1. 4 add facts (swap the parts, then the whole first). 2. 4 subtract facts (whole first). 3. Count: 8.",
        say="“How do you know you have found them all?”", student="“I know I have them all because there are 8.”",
        ell="Chorus each fact as you write it.", tier2="Give the 4 add facts first, then the 4 subtract facts, as 2 small jobs.",
        watch="Missing a fact (writes 6 or 7). Say: “Count them. There should be 8. Which one is missing?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="The whole can be at the bottom. Read the model, then 1 add fact and 1 subtract fact.", say="“Where is the whole this time?”",
        student="“3 is a part, 7 is a part and 10 is the whole.”", ell="Partners say the stem together, then one alone.",
        tier2="Turn the sheet so the whole is on top.", watch="Taking 3 as the whole (it is on top). Say: “The whole is the biggest. It is 10.”"),
    _gd(point="Fix the mistake: the whole is 5, so 5 = 1 + 4.", say="“Which number is the whole? Is 4 the whole?”",
        student="“Khawla is wrong. 5 is the whole. 5 = 1 + 4.”", ell="Forced choice: “Is 4 a part or the whole?”",
        tier2="Put 5 counters on the whole circle; split them 4 and 1.",
        watch="Agreeing with Khawla because the numbers match. Say: “Check: is the whole in the right place?”"),
    _gd(point="Read subtract facts off a picture: cover a part.", say="“What is the whole? Take away the red. How many are left?”",
        student=f"“7 {M} 4 = 3.”", ell="Gesture: cover the red counters with your hand, say “take away 4”.",
        tier2="Real counters: 4 red, 3 yellow. Remove one color at a time.",
        watch=f"Writing 4 {M} 7. Say: “7 is all of them. Start with 7.”"),
    _gd(point="A fact family has 8. Joud has 4, so there are 4 more: the whole-first facts.", say="“How many facts did Joud write? How many in a fact family?”",
        student="“There are 4 more: 9 = 1 + 8, 9 = 8 + 1, 8 = 9 − 1, 1 = 9 − 8.”", ell="Count the facts aloud together: 1, 2, 3, 4.",
        tier2="Give a card for each fact; students lay out 8.", watch="Saying false because they only know 4. Say: “Can you write each one the other way around?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="2 add facts from one model: the parts swap, the whole stays.", steps="1. The whole is 3. 2. 2 + 1 = 3. 3. Swap the parts: 1 + 2 = 3.",
        tell="“The answer to an add fact is the whole.”", ell="Say the stem before writing.",
        tier2="Counters on the model; cover a part to subtract.", watch="Writing 1 for 2 + 1. Say: “Plus puts the parts together. 2 and 1 make 3.”"),
    _gd(point="2 subtract facts: the whole first, take away a part.", steps=f"1. The whole is 8. 2. 8 {M} 6 = 2. 3. 8 {M} 2 = 6.",
        tell=f"“Start with the whole. The answer is a part.”", ell=f"Read “8 take away 6 is equal to ___.”",
        tier2="8 counters: move 6, count the rest.", watch="Writing 14 (adding 8 and 6). Say: “8 is the whole. Find the part.”"),
    _gd(point="Make a model from a picture: sheep and cows.", steps=f"1. Count the sheep: 3. 2. Count the cows: 5. 3. The whole: 8. 4. 3 + 5 = 8 and 8 {M} 3 = 5.",
        tell="“Count each animal row. All the animals are the whole.”", ell="Pre-teach “sheep” and “cows”: point and say.",
        tier2="Draw a part-whole model first: 8 on top, 3 and 5 below.", watch=f"Writing 8 {M} 8. Say: “Take away a part, not the whole.”"),
    _gd(point="★★ The whole first, on the left of =: 9 = 2 + 7 and 7 = 9 − 2.", steps=f"1. The whole is 9. 2. 9 = 2 + 7. 3. 7 = 9 {M} 2.",
        tell="“The = can be first. Read it: 9 is equal to 2 plus ___.”", ell="Read “=” as “is equal to”.",
        tier2="Point to the whole circle, then each part, as you read.", watch="Writing 11 (adding 9 and 2). Say: “9 is the whole. Find the part.”"),
    _gd(point="★★ 4 subtract facts from a model on its side.", steps=f"1. The whole is 9. 2. 9 {M} 6, 9 {M} 3. 3. Swap the = side.",
        tell=f"“Every subtract fact starts with 9 or ends with 9 on the other side of =.”", ell="Read each fact aloud with a partner.",
        tier2="Turn the sheet so the whole is on top.", watch=f"Writing 6 {M} 9. Say: “9 is the whole. It goes before the {M}.”"),
    _gd(point="★★ Subtraction does not swap.", steps=f"1. Find the whole: 6. 2. Is it first? 3. Write 6 {M} 1 = 5.",
        tell=f"“Look for the whole. It must come first, before the {M}.”", ell=f"Stem: “Jassim is wrong. The whole must come first.”",
        tier2=f"Try it with counters: you have 1. Can you take away 6?", watch="Saying yes because the numbers are right. Say: “Can you take 6 from 1?”"),
    _gd(point="★★★ Find the whole from 3 cards, then the subtract facts.", steps=f"1. The biggest card is the whole: 10. 2. 10 {M} 4 = 6. 3. 10 {M} 6 = 4.",
        tell="“The biggest number is the whole.”", ell="Point to each card and name it: whole, part, part.",
        tier2="Draw a part-whole model with the 3 cards first.", watch=f"Writing 4 {M} 10. Say: “Which card is the whole?”",
        reveals="Finds the whole from 3 numbers. Skip if overloaded."),
    _gd(point="★★★ The full family of 8 from a picture.", steps="1. Spots: 1. No spots: 3. Whole: 4. 2. 4 add facts. 3. 4 subtract facts. 4. Count: 8.",
        tell="“Count your facts. You need 8.”", ell="Pre-teach “spots”: point to the spotted T-shirts.",
        tier2="Draw the part-whole model first. Give the 4 add facts first, then the 4 subtract facts.",
        watch="Stopping at 4 facts. Say: “Can you write each one another way?”", reveals="Writes all 8. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="2 subtract facts from 7, 2 and 5: take away a part from the whole.", ell="Read the question aloud. Point to the whole and the parts.", tier2="Counters on the model allowed.",
        watch=f"Writing 9 (adding). Say: “Take away: 7 take away 2.”",
        reveals=f"7 {M} 2 = 5 and 7 {M} 5 = 2. Students who add need the cover-a-part routine tomorrow."),
    _gd(point="Subtraction is not like addition: it does not swap.", ell="Forced choice: “True or false?”", tier2="Try it with 3 counters: can you take away 8?",
        watch="Saying true because addition swaps. Say: “The whole comes first. 3 is a part.”", reveals="Knows subtraction does not swap."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
from defs._w07_k import objs as _objs
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
FF = lambda w, a, b: {"k": "factfamily", "whole": w, "parts": [a, b]}
add_intros(L,
    prereq=["In this problem we add 7 and 1.", "In this problem the whole comes first.", "In this problem we take away 1."],
    ido=["In this problem we write add and subtract facts for the balloons.", "In this problem we write all 8 facts for 9, 5 and 4."],
    wedo=["In this problem the whole is at the bottom.", "In this problem we fix Khawla's fact.",
          "In this problem we write 2 subtract facts from counters.", "In this problem we check Joud. Are there 4 more facts?"],
    youdo=["In this problem we write 2 add facts.", "In this problem we write 2 subtract facts.",
           "In this problem we write facts for sheep and cows.", "In this problem the whole comes first.",
           "In this problem we write 4 subtract facts.", "In this problem we check Jassim's subtract fact.",
           "In this problem we use 3 cards to write 2 subtract facts.", "In this problem we write all 8 facts for the T-shirts."],
    exit=["In this problem we write 2 subtract facts.", "In this problem we check: does subtraction swap?"])
add_tools(L, "prereq", [[PW(8, 7, 1)], [PW(10, 8, 2)], [{"k": "counters", "n": 7}]])
add_tools(L, "ido", [[PW(5, 2, 3), FF(5, 2, 3)], [PW(9, 5, 4), FF(9, 5, 4)]])
add_tools(L, "wedo", [[PW(10, 3, 7)], [PW(5, 4, 1)], [PW(7, 4, 3), {"k": "counters", "n": 7}], [FF(9, 1, 8)]])
add_tools(L, "youdo", [[PW(3, 2, 1)], [PW(8, 6, 2)], [PW(8, 3, 5)], [PW(9, 2, 7)], [PW(9, 6, 3), FF(9, 6, 3)], [PW(6, 1, 5)], [PW(10, 4, 6), FF(10, 4, 6)], [FF(4, 1, 3)]])
add_tools(L, "exit", [[PW(7, 2, 5)], [PW(8, 3, 5)]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'How many birds?<div class="vis">{_objs("bird", 6, per=3, s=40)}</div><p class="big">{SBOX}</p>', a="6", slide="How many birds?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the square.<div class="vis">{wshapes("tri", "square", "circle")}</div>', a="the square (in the middle)", slide="Circle the square.", strand="Shape", when="last term", calc=False),
    dict(q=f'6 apples. 3 more come. How many now?<div class="vis">{_objs("apple", 9, per=5, s=30)}</div><p class="big">{SBOX}</p>', a="9", slide="6 apples. 3 more come. How many apples now?", strand="Add more", when="last week", calc=False),
    dict(q=f'78, 79, ... Circle the next number.{choices([80, 710])}', a="80", slide="78, 79, ___", strand="Count to 100", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will write the 8 facts for 2 parts and a whole. We will add and subtract."

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: K pictures stay full size, so the I Do model is on the slides only)
L["ido"][0]["sheet"] = False


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


CT = lambda n, rows=None: dict({"k": "counters", "n": n}, **({"rows": rows} if rows else {}))
BM = lambda w, a, b: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [a, b]}
add_support(L, {
    "prereq": [
        S(["Put 7 red counters and 1 yellow counter on a part-whole mat.", "Push them together into the whole.", "Count all: 8."],
          ["Draw a part-whole model: 7 and 1.", "Write 8 in the whole."], "“7 and 1 make 8. The parts make the whole.”", [PW(8, 7, 1), CT(8)]),
        S(["Put 10 counters in the whole circle.", "Move 8 into one part.", "Count the rest into the other part: 2."],
          ["Draw a ten frame with 8 dots.", "Count the empty squares: 2."], "“10 is the whole. 8 is a part. The other part is 2.”", [PW(10, 8, 2), {"k": "tenframe", "count": 8}]),
        S(["Put 7 counters in a row.", "Sweep 1 counter off the table.", "Count what is left: 6."], ["Draw 7 dots.", "Cross out 1. Count the rest: 6."],
          "“Take away means 1 goes. 6 are left.”", [CT(7), {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}]),
    ],
    "ido": [
        S(["Put 2 red and 3 green counters in the whole of a part-whole mat.", "Move them to the parts: 2 and 3. Push back: 5.",
           "Cover the red part with your hand: 3 are left. That is 5 − 2 = 3."],
          ["Draw the model: 5 on top, 2 and 3 below.", "Write 2 + 3 and 3 + 2.", "Cross out 2 of 5 dots: 3 left."],
          "“The parts make the whole. The whole take away a part leaves the other part.”", [PW(5, 2, 3), BM(5, 2, 3)]),
        S(["Put 9 counters on a part-whole mat: 5 in one part, 4 in the other.", "Say each fact as you move them.", "Lay 8 fact cards in 2 columns. Count: 8."],
          ["Draw the model: 9 on top, 5 and 4 below.", "Write 4 add facts on the left, 4 subtract facts on the right.", "Check off each fact: 1 to 8."],
          "“Same 3 numbers, 8 facts. 4 add and 4 subtract.”", [PW(9, 5, 4), FF(9, 5, 4)]),
    ],
    "wedo": [
        S(["Put 10 counters in the whole at the bottom of the mat.", "Move 3 and 7 into the parts.", "Cover the 3: 7 are left."],
          ["Draw the model with the whole at the bottom: 10.", "Color the whole one color, the parts another."], "“The whole is the biggest number: 10. It goes first in a subtract fact.”",
          [PW(10, 3, 7), CT(10, 5)]),
        S(["Put 5 counters in the whole circle.", "Split them: 4 and 1.", "The whole is 5, not 4."], ["Draw the model: 5 on top, 4 and 1 below.", "Write 5 = 1 + 4."],
          "“The whole is 5. part + part = whole: 5 = 1 + 4.”", [PW(5, 4, 1), CT(5)]),
        S(["Put 4 red and 3 yellow counters in a row.", "Cover the red with your hand: 3 are left.", "Cover the yellow: 4 are left."],
          ["Draw 7 dots: 4 and 3.", "Cross out 4: 3 left. Cross out 3: 4 left."], "“7 take away 4 is 3. 7 take away 3 is 4.”", [PW(7, 4, 3), CT(7)]),
        S(["Make 4 fact cards for Joud's facts.", "Turn each card the other way around: whole first.", "Now there are 8 cards."],
          ["Draw the model: 9, 1 and 8.", "Write each fact the other way: 9 = 1 + 8.", "Count all the facts: 8."], "“A fact family has 8 facts. Joud has 4, so there are 4 more.”",
          [FF(9, 1, 8), PW(9, 1, 8)]),
    ],
    "youdo": [
        S(["Put 2 counters and 1 counter in the parts.", "Push them into the whole: 3.", "Swap the parts: still 3."], ["Draw the model: 3, 2 and 1.", "Write 2 + 1 = 3 and 1 + 2 = 3."],
          "“Swap the parts. The whole stays the same.”", [PW(3, 2, 1), CT(3)]),
        S(["Put 8 counters in the whole.", "Take away 6: 2 are left.", "Put them back. Take away 2: 6 are left."], ["Draw 8 dots.", "Cross out 6: 2 left. Then cross out 2: 6 left."],
          "“Start with the whole, 8. Take away a part. The other part is left.”", [PW(8, 6, 2), CT(8, 4)]),
        S(["Put 3 counters for the sheep and 5 for the cows.", "Push them together: 8 animals.", "Cover the sheep: 5 cows are left."],
          ["Draw the model: 8 on top, 3 and 5 below.", "Write 3 + 5 = 8 and 8 − 3 = 5."], "“All the animals are the whole: 8.”", [PW(8, 3, 5), BM(8, 3, 5)]),
        S(["Put 9 counters in the whole.", "Split them: 2 and 7.", "Say: “9 is equal to 2 plus 7.”"], ["Draw the model: 9, 2 and 7.", "Write the whole first: 9 = 2 + 7."],
          "“The = can come first. 9 is equal to 2 plus 7.”", [PW(9, 2, 7), CT(9)]),
        S(["Put 9 counters in the whole.", "Cover 6: 3 are left. Cover 3: 6 are left.", "Say each fact both ways round the =."],
          ["Draw the model: 9, 6 and 3.", "Write 9 − 6 = 3, then 3 = 9 − 6."], "“Every subtract fact starts with the whole, 9.”", [PW(9, 6, 3), FF(9, 6, 3)]),
        S(["Put 1 counter on the table.", "Try to take away 6. You cannot.", "Start with 6 counters. Take away 1: 5 are left."], ["Draw the model: 6, 1 and 5.", "Write 6 − 1 = 5."],
          "“The whole must come first. We cannot take 6 from 1.”", [PW(6, 1, 5), CT(6)]),
        S(["Lay out the cards 4, 6 and 10.", "Count out 10 counters: the biggest card is the whole.", "Take away 4: 6 left. Take away 6: 4 left."],
          ["Draw the model with the 3 cards.", "Write 10 − 4 = 6 and 10 − 6 = 4."], "“The biggest number is the whole: 10.”", [PW(10, 4, 6), CT(10, 5)]),
        S(["Put 1 red and 3 yellow counters for the T-shirts.", "Say the 4 add facts as you move them.", "Say the 4 subtract facts as you cover a part."],
          ["Draw the model: 4, 1 and 3.", "Write 4 add facts and 4 subtract facts.", "Check off each fact: 1 to 8."], "“1, 3 and 4 make 8 facts. Count them to check.”",
          [PW(4, 1, 3), FF(4, 1, 3)]),
    ],
    "exit": [
        S(["Put 7 counters in the whole.", "Take away 2: 5 left. Take away 5: 2 left."], ["Draw 7 dots.", "Cross out 2, then cross out 5."],
          "“Start with the whole, 7.”", [PW(7, 2, 5), CT(7)]),
        S(["Put 3 counters on the table.", "Try to take away 8. You cannot.", "Start with 8: take away 3, 5 are left."], ["Draw the model: 8, 3 and 5.", "Ring the whole: it goes first."],
          "“Subtraction does not swap. The whole comes first.”", [PW(8, 3, 5), CT(8)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count birds.", steps=["Touch each bird once.", "Say one number for each bird.", "Write the last number: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 birds.”", tier2="Put a counter on each bird as you count.",
        watch="Counting a bird twice. Response: “Touch each bird once.”", tools=[CT(6, 3)],
        support=S(["Put 6 counters in 2 rows of 3.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Check off each dot as you count."],
                  "“The last number tells how many: 6.”", [CT(6, 3), {"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 straight sides, all the same.", "Circle the square."],
        point="A square has 4 straight sides that are the same length and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Trace each shape with a finger. Count the sides.", watch="Circling the triangle. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
        support=S(["Hold a triangle, a square and a circle block.", "Run a finger around each. Count the sides."], ["Draw a square.", "Number its 4 sides."],
                  "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["sides"]}])),
    _gd(intro="In this box 3 more apples come.", steps=["Start at 6.", "Count on 3: 7, 8, 9.", "Write 9."],
        point="Add more: start with 6 and count on the 3 that come.", ell="Frame: “6 and 3 more is 9.”", tier2="Show 6 fingers. Put up 3 more. Count on.",
        watch="Counting all from 1 and losing count. Response: “Start at 6. Count on 3.”", tools=[{"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}],
        support=S(["Put 6 counters on a ten frame.", "Put 3 more counters on it.", "Count on: 7, 8, 9."], ["Draw a number track 0 to 10.", "Start at 6. Draw 3 hops: 9."],
                  "“6 and 3 more is 9.”", [{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}])),
    _gd(intro="In this box we find the number after 79.", steps=["Read 78, 79.", "Say the next number.", "Circle 80."],
        point="After 79 comes 80: 7 tens and 10 ones make 8 tens.", ell="Frame: “After 79 comes 80.”", tier2="Point along the hundred square: 78, 79, 80.",
        watch="Circling 710. Response: “Count on the hundred square: after 79 is the next row.”", tools=[{"k": "hundred", "shade": [78, 79], "window": [71, 90]}],
        support=S(["Make 7 bundles of 10 straws and 9 ones.", "Add 1 more one: 10 ones make a new bundle.", "Now 8 bundles: 80."], ["Point along the hundred square row: 78, 79.", "Go to the next row: 80."],
                  "“10 ones make a new ten. 79 and 1 more is 80.”", [{"k": "bundles", "tens": 7, "ones": 9}, {"k": "hundred", "shade": [79, 80], "window": [71, 90]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "counters", "n": 6, "rows": 3}, {"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "hundred", "shade": [78, 79], "window": [71, 90]}, {"k": "numberline", "from": 70, "to": 90, "labels": "all", "step": 1, "marks": [78, 79]}, {"k": "bundles", "tens": 7, "ones": 8}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 8, "parts": [7, 1]}, {"k": "factfamily", "whole": 8, "parts": [7, 1], "facts": 8}, {"k": "tenframe", "count": 7, "count2": 1}],
        [{"k": "partwhole", "whole": 10, "parts": [8, 2]}, {"k": "factfamily", "whole": 10, "parts": [8, 2], "facts": 8}, {"k": "tenframe", "count": 8, "count2": 2}],
        [{"k": "counters", "n": 7}, {"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 7}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 5, "parts": [2, 3]}, {"k": "factfamily", "whole": 5, "parts": [2, 3], "facts": 8}, {"k": "tenframe", "count": 2, "count2": 3}],
        [{"k": "partwhole", "whole": 9, "parts": [5, 4]}, {"k": "factfamily", "whole": 9, "parts": [5, 4], "facts": 8}, {"k": "tenframe", "count": 5, "count2": 4}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 10, "parts": [3, 7]}, {"k": "factfamily", "whole": 10, "parts": [3, 7], "facts": 8}, {"k": "tenframe", "count": 3, "count2": 7}],
        [{"k": "partwhole", "whole": 5, "parts": [4, 1]}, {"k": "factfamily", "whole": 5, "parts": [4, 1], "facts": 8}, {"k": "tenframe", "count": 4, "count2": 1}],
        [{"k": "partwhole", "whole": 7, "parts": [4, 3]}, {"k": "factfamily", "whole": 7, "parts": [4, 3], "facts": 8}, {"k": "tenframe", "count": 4, "count2": 3}],
        [{"k": "partwhole", "whole": 9, "parts": [1, 8]}, {"k": "factfamily", "whole": 9, "parts": [1, 8], "facts": 8}, {"k": "tenframe", "count": 1, "count2": 8}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 3, "parts": [2, 1]}, {"k": "factfamily", "whole": 3, "parts": [2, 1], "facts": 8}, {"k": "tenframe", "count": 2, "count2": 1}],
        [{"k": "partwhole", "whole": 8, "parts": [6, 2]}, {"k": "factfamily", "whole": 8, "parts": [6, 2], "facts": 8}, {"k": "tenframe", "count": 6, "count2": 2}],
        [{"k": "partwhole", "whole": 8, "parts": [3, 5]}, {"k": "factfamily", "whole": 8, "parts": [3, 5], "facts": 8}, {"k": "tenframe", "count": 3, "count2": 5}],
        [{"k": "partwhole", "whole": 9, "parts": [2, 7]}, {"k": "factfamily", "whole": 9, "parts": [2, 7], "facts": 8}, {"k": "tenframe", "count": 2, "count2": 7}],
        [{"k": "partwhole", "whole": 9, "parts": [6, 3]}, {"k": "factfamily", "whole": 9, "parts": [6, 3], "facts": 8}, {"k": "tenframe", "count": 6, "count2": 3}],
        [{"k": "partwhole", "whole": 6, "parts": [1, 5]}, {"k": "factfamily", "whole": 6, "parts": [1, 5], "facts": 8}, {"k": "tenframe", "count": 1, "count2": 5}],
        [{"k": "partwhole", "whole": 10, "parts": [4, 6]}, {"k": "factfamily", "whole": 10, "parts": [4, 6], "facts": 8}, {"k": "tenframe", "count": 4, "count2": 6}],
        [{"k": "partwhole", "whole": 4, "parts": [1, 3]}, {"k": "factfamily", "whole": 4, "parts": [1, 3], "facts": 8}, {"k": "tenframe", "count": 1, "count2": 3}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 7, "parts": [2, 5]}, {"k": "factfamily", "whole": 7, "parts": [2, 5], "facts": 8}, {"k": "tenframe", "count": 2, "count2": 5}],
        [{"k": "partwhole", "whole": 8, "parts": [3, 5]}, {"k": "factfamily", "whole": 8, "parts": [3, 5], "facts": 8}, {"k": "tenframe", "count": 3, "count2": 5}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}),
        ({"k": "bundles", "tens": 7, "ones": 8}, {"k": "hundred", "shade": [78, 79], "window": [71, 90]}),
    ],
    "prereq": [
        ({"k": "partmat", "whole": 8, "parts": [7, 1], "start": "whole"}, {"k": "partwhole", "whole": 8, "parts": [7, 1]}),
        ({"k": "partmat", "whole": 10, "parts": [8, 2], "start": "whole"}, {"k": "tenframe", "count": 8}),
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 7, "layout": "line"}),
    ],
    "ido": [
        ({"k": "partmat", "whole": 5, "parts": [2, 3], "start": "whole"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "partmat", "whole": 9, "parts": [5, 4], "start": "whole"}, {"k": "partwhole", "whole": 9, "parts": [5, 4]}),
    ],
    "wedo": [
        ({"k": "countmat", "n": 10, "kind": "counter", "layout": "scatter"}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}),
        ({"k": "partmat", "whole": 5, "parts": [4, 1], "start": "whole"}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}),
        ({"k": "partmat", "whole": 7, "parts": [4, 3], "start": "parts"}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "partwhole", "whole": 9, "parts": [1, 8]}),
    ],
    "youdo": [
        ({"k": "countmat", "n": 2, "kind": "counter", "layout": "scatter"}, {"k": "partwhole", "whole": 3, "parts": [2, 1]}),
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 8, "layout": "line"}),
        ({"k": "countmat", "n": 3, "kind": "counter", "layout": "scatter"}, {"k": "partwhole", "whole": 8, "parts": [3, 5]}),
        ({"k": "countmat", "n": 9, "kind": "counter", "layout": "scatter"}, {"k": "partwhole", "whole": 9, "parts": [2, 7]}),
        ({"k": "countmat", "n": 9, "kind": "counter", "layout": "scatter"}, {"k": "partwhole", "whole": 9, "parts": [6, 3]}),
        ({"k": "countmat", "n": 1, "kind": "star", "layout": "scatter"}, {"k": "partwhole", "whole": 6, "parts": [1, 5]}),
        ({"k": "numcards", "from": 3, "to": 11}, {"k": "numcards", "from": 2, "to": 11}),
        ({"k": "partmat", "whole": 4, "parts": [1, 3], "start": "parts"}, {"k": "partwhole", "whole": 4, "parts": [1, 3]}),
    ],
    "exit": [
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "countmat", "n": 3, "kind": "star", "layout": "scatter"}, {"k": "partwhole", "whole": 8, "parts": [3, 5]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many birds with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6, 'rows': 3}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[80, 710], answer=80, correct_when='Points to or taps 80: 80', tool={'k': 'hundred', 'shade': [78, 79], 'window': [71, 90]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'partwhole', 'whole': 8, 'parts': [7, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 10, 'parts': [8, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 2 + 3 = 5, 3 + 2 = 5, 5 − 2 = 3, 5 − 3 = 2', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, 3]}),
        dict(mode='say', prompt='Say the number sentence.', frame='It is ___.', correct_when='Says it (or points while the adult says it): 5 + 4 = 9, 4 + 5 = 9, 9 = 5 + 4, 9 = 4 + 5, 9 − 5 = 4, 9 − 4 = 5, 4 = 9 − 5, 5 = 9 − 4', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, 4]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the number sentence.', frame='3 + 7 = 10, 10 − 3 = ___', correct_when='Says it (or points while the adult says it): 3 + 7 = 10, 10 − 3 = 7', tool={'k': 'partwhole', 'whole': 10, 'parts': [3, 7]}),
        dict(mode='say', prompt='Tell me the right fact.', frame='___ = 1 + 4.', correct_when='Says it: 5 = 1 + 4 (the whole is 5)', tool={'k': 'partwhole', 'whole': 5, 'parts': [4, 1]}),
        dict(mode='say', prompt='Say the number sentence.', frame='7 − 4 = 3 and 7 − 3 = ___', correct_when='Says it (or points while the adult says it): 7 − 4 = 3 and 7 − 3 = 4', tool={'k': 'partwhole', 'whole': 7, 'parts': [4, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 9 = 1 + 8, 9 = 8 + 1, 8 = 9 − 1, 1 = 9 − 8', tool={'k': 'partwhole', 'whole': 9, 'parts': [1, 8]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the number sentence.', frame='2 + 1 = 3, 1 + 2 = ___', correct_when='Says it (or points while the adult says it): 2 + 1 = 3, 1 + 2 = 3', tool={'k': 'partwhole', 'whole': 3, 'parts': [2, 1]}),
        dict(mode='say', prompt='Say the number sentence.', frame='8 − 6 = 2, 8 − 2 = ___', correct_when='Says it (or points while the adult says it): 8 − 6 = 2, 8 − 2 = 6', tool={'k': 'partwhole', 'whole': 8, 'parts': [6, 2]}),
        dict(mode='say', prompt='Say the number sentence.', frame='3 + 5 = 8, 8 − 3 = ___', correct_when='Says it (or points while the adult says it): 3 + 5 = 8, 8 − 3 = 5', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, 5]}),
        dict(mode='say', prompt='Say the number sentence.', frame='9 = 2 + 7, 7 = 9 − ___', correct_when='Says it (or points while the adult says it): 9 = 2 + 7, 7 = 9 − 2', tool={'k': 'partwhole', 'whole': 9, 'parts': [2, 7]}),
        dict(mode='say', prompt='Say the number sentence.', frame='9 − 6 = 3, 9 − 3 = 6, 3 = 9 − 6, 6 = 9 − ___', correct_when='Says it (or points while the adult says it): 9 − 6 = 3, 9 − 3 = 6, 3 = 9 − 6, 6 = 9 − 3', tool={'k': 'partwhole', 'whole': 9, 'parts': [6, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jassim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The whole comes first: 6 − 1 = 5', tool={'k': 'partwhole', 'whole': 6, 'parts': [1, 5]}),
        dict(mode='say', prompt='Say the number sentence.', frame='10 − 4 = 6, 10 − 6 = ___', correct_when='Says it (or points while the adult says it): 10 − 4 = 6, 10 − 6 = 4', tool={'k': 'partwhole', 'whole': 10, 'parts': [4, 6]}),
        dict(mode='say', prompt='Say the number sentence.', frame='It is ___.', correct_when='Says it (or points while the adult says it): 1 + 3 = 4, 3 + 1 = 4, 4 = 1 + 3, 4 = 3 + 1, 4 − 1 = 3, 4 − 3 = 1, 3 = 4 − 1, 1 = 4 − 3', tool={'k': 'partwhole', 'whole': 4, 'parts': [1, 3]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the number sentence.', frame='7 − 2 = 5, 7 − 5 = ___', correct_when='Says it (or points while the adult says it): 7 − 2 = 5, 7 − 5 = 2', tool={'k': 'partwhole', 'whole': 7, 'parts': [2, 5]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The whole (8) must come first. 3 − 8 does not work', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, 5]}),
    ],
})
