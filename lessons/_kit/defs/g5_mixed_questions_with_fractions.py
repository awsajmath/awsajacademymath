"""G5 · Mixed questions with fractions.
Sources: WRM Y6 Autumn Block 4 (Fractions B) Step 5 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: plain rectangles with stacked fraction side lengths (perimeter and area)
and fraction bars. The CCSS test type (word problems that multiply fractions and mixed numbers: half of 2 1/4 cups,
3/4 of 5/6 of an hour) is added in We Do and You Do.
Built by year batch yb37 in the new design (warm4, intros, tools, test formats, work grids)."""
from defs._yb37 import (_gd, fr, frs, big, calc, Wm, lines, yes_no, mc, tf_rows, choices, warm_guide, big_boxes, finish,
                        pick)
from defs._yb37_g5 import rect_pic

L = dict(
    id="G5_Mixed_questions_with_fractions", warm_h=30, check_h=46,
    tools=["fractionbar", "barmodel", "mixedfrac", "grid"],
    grade="Grade 5",
    title="Mixed questions with fractions",
    ican="I can choose the operation and solve problems with fractions.",
    ccss="5.NF.B.6",
    wrm="WRM Year 6 · Autumn Block 4 · Step 5",
    student_intro="In this lesson we will choose +, −, × or ÷ and solve problems with fractions.",
    warm4=[
        calc("63 ÷ 9 =", "7", "Divide", "fluency"),
        Wm(f'Find the answer.{big("5/8 − 2/8 = {F}")}', "3/8", "5/8 − 2/8 = ___", "Fractions", "last week"),
        Wm(f'4, 7, 10, 13, ...<br>Write the next term.{big("{B}")}', "16 (add 3)", "4, 7, 10, 13. Write the next term.", "Sequences", "last month"),
        Wm(f'Write &lt;, &gt; or =.{big("0.7 {B} 0.65")}', ">", "0.7 ___ 0.65", "Decimals", "last term"),
    ],
    prereq=[
        dict(q=big("2/3 + 2/3 = {B}"), a="4/3 = 1 1/3", slide="2/3 + 2/3 = ___"),
        dict(q=big("2/3 × 3 = {B}"), a="6/3 = 2", slide="2/3 × 3 = ___"),
        dict(q=big("1/2 × 3/5 = {F}"), a="3/10", slide="1/2 × 3/5 = ___"),
    ],
    intro=dict(
        vocab=[("operation", "+, −, × or ÷"), ("perimeter", "the distance all around a shape"), ("area", "the space inside a shape: length × width")],
        svg=rect_pic((2, 3, 5), (1, 3, 10)),
        rule="Read the question. Choose the operation first. Then use the rule. × and ÷ come before + and −, unless there are parentheses. “of” means ×.",
        stem="First I choose ___. Then I use the rule for ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find the perimeter of the rectangle.", svg=rect_pic((2, 3, 5), (1, 3, 10), fs=32),
             work=frs("2 3/5 + 1 3/10 = {B} m", "Perimeter = {B} m"), a="3 9/10 m. 7 4/5 m (3 9/10 × 2)."),
        dict(wide=True, prompt="Find the answers. Do × before +.", work=frs("(2/3 + 2/3) × 3 = {B}", "2/3 + 2/3 × 3 = {B}"),
             a="4 (4/3 × 3 = 12/3). 2 2/3 (2/3 + 2)."),
    ],
    wedo=[
        dict(prompt="A rectangle is 3/4 m long and 2/3 m wide. Find the area.", svg=rect_pic((None, 3, 4), (None, 2, 3), w=240, h=130, fs=32),
             work=fr("3/4 × 2/3 = {F} m²"), a="6/12 = 1/2 m²"),
        dict(prompt="Rice: 1 1/2 cups. Omar makes 1/2 of the recipe. How much rice does he need?",
             work=fr("1/2 × 1 1/2 = {F} cups"), a="3/4 cup"),
        dict(prompt="Find the answer.", work=fr("(2/3 + 2/3) ÷ 3 = {F}"), a="4/9 (4/3 ÷ 3)"),
        dict(prompt="Half of a half of a half is an eighth. True or false? Explain.",
             work=f'<p class="frame">{pick("True", "False")}</p>' + lines(1), a="True: 1/2 × 1/2 × 1/2 = 1/8."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the answer.", work=fr("2/5 × 3 = {B}"), a="6/5 = 1 1/5"),
        dict(stars=1, prompt="Find the answer.", work=fr("3/4 ÷ 3 = {F}"), a="1/4"),
        dict(stars=1, prompt="Find the perimeter of the rectangle.", svg=rect_pic((1, 1, 4), (None, 1, 2), fs=32),
             work=frs("1 1/4 + 1/2 = {B} m", "Perimeter = {B} m"), a="1 3/4 m. 3 1/2 m (1 3/4 × 2)."),
        dict(stars=2, prompt="A recipe needs 2 1/4 cups of flour. Mona makes 1/2 of the recipe. How much flour does she need?",
             work=fr("1/2 × 2 1/4 = {B} cups"), a="1 1/8 cups (9/4 × 1/2 = 9/8)"),
        dict(stars=2, prompt="Omar reads for 5/6 of an hour. He reads a comic for 3/4 of that time. What fraction of an hour is the comic?",
             work=fr("3/4 × 5/6 = {F}"), a="15/24 = 5/8 of an hour"),
        dict(stars=2, prompt="A square has sides of 3/4 m. What is its perimeter? Circle one.", work=mc(["3 m", "3/16 m", "1 1/2 m", "9/16 m"]),
             a="a) 3 m (3/4 × 4)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A class has 24 children. 2/3 of the children are boys. 1/4 of the boys wear glasses. How many boys wear glasses?",
             a="2/3 × 24 = 16 boys. 1/4 × 16 = 4 boys wear glasses."),
        dict(stars=3, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("2/3 + 2/3 × 3 = 4", "(2/3 + 2/3) × 3 = 4", "1/9 > 1/12"), a="False (2 2/3). True. True."),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle is 1 1/2 m long and 3/4 m wide. Find the perimeter.", work=fr("Perimeter = {B} m"),
             a="4 1/2 m (1 1/2 + 3/4 = 2 1/4; 2 1/4 × 2)"),
        dict(wide=True, prompt="Find the answer. Do × before +.", work=fr("2/3 + 2/3 × 3 = {B}"), a="2 2/3"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 5 · Mixed questions with fractions"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A mixed fraction problem is solved by choosing the operation first, then using the rule for it in the right order: “First I choose ___. Then I use the rule for ___.”</p>
<div class="dnm"><b>Do not miss:</b> no new method. Read the words: “of” means ×, “shares” means ÷, “perimeter” means add all the sides. × and ÷ come before + and −, unless there are parentheses.</div>
<h4>Key model</h4><p>A rectangle with fraction side lengths; a fraction bar for “of”.</p>
<h4>Avoid</h4><p>Re-teaching each rule from scratch. Working left to right without checking the order.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), subtract fractions (last week), sequences (last month), compare decimals (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>2/3 + 2/3 = 4/3 = 1 1/3.</li><li>2/3 × 3 = 2.</li><li>1/2 × 3/5 = 3/10.</li></ul>
<div class="dnm"><b>Gate:</b> if + and × of fractions are not secure, reteach them with fraction bars before the mixed questions.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>operation</b> = +, −, × or ÷</li><li><b>perimeter</b> = the distance all around a shape</li><li><b>area</b> = the space inside: length × width</li></ul>
<h4>Teacher words</h4><ul><li>“What is the question asking? Which operation?”</li><li>“Which part do we do first?”</li></ul>
<h4>Routine</h4><p>Read → underline the key word → choose the operation → use the rule → check: does the answer make sense?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Perimeter: add 2 sides, then double: 7 4/5 m.</li><li>Parentheses first, then × before +: 4 and 2 2/3.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding only 2 sides:</b> “Walk all the way around the rectangle.”</li><li><b>Left to right for 2/3 + 2/3 × 3:</b> “× comes first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A names the operation and why. B works it out. Swap.</p>
<h4>Watch for</h4><ul><li><b>Half of 1 1/2 = 1 1/4:</b> “Halve the whole and the fraction: change 1 1/2 to 3/2 first.”</li></ul>
<h4>If stuck</h4><p>Draw a bar model for the story before choosing the operation.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on every desk. The class problem has grid paper: write both steps.</p>
<h4>Skip if overloaded</h4><p>Protect: one × word problem and one problem with the order of operations. Leave the ★★★ problems until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Perimeter of 1 1/2 m by 3/4 m: 4 1/2 m. Chooses + and applies it.</li><li>2/3 + 2/3 × 3 = 2 2/3: × before +.</li></ul>
<h4>Show call</h4><p>Show (2/3 + 2/3) × 3 and 2/3 + 2/3 × 3 side by side. “Why are the answers different?” (Order of operations.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I choose ___. Then I use the rule for ___.” “The word ___ tells me to ___.”</p><h4>Support</h4><p>Fraction strips, a card with the order of operations, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for box 2; a number line for box 3; place value chart for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: operation, perimeter and area.",
                       point="The rules are not new. The question tells us which rule: perimeter means add all the sides, area and “of” mean ×, “share” means ÷.",
                       ell="Make a key word chart: of = ×, share = ÷, perimeter = add all sides, area = length × width. Frame: “First I choose ___.”",
                       student="“First I choose ×. Then I use the rule for multiplying fractions.” Choral, partner, alone.",
                       tier2="Give a card with the 4 operations; students point to one before they start.",
                       watch="Students who start calculating before choosing. Response: “Stop. What is the question asking?”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 2 thirds and 2 thirds.", point="Same denominator: add the numerators: 4/3 = 1 1/3.", say="“2 thirds and 2 more thirds is how many thirds?”",
        ell="Frame: “2 thirds + 2 thirds = ___ thirds.”", tier2="Fraction strips: 4 thirds.", watch="Writing 4/6. Response: “Thirds plus thirds are still thirds.”",
        tools=[{"k": "mixedfrac", "num": 4, "den": 3}]),
    _gd(intro="In this problem we multiply 2 thirds by 3.", point="3 groups of 2 thirds is 6 thirds = 2.", say="“3 lots of 2 thirds.”",
        ell="Frame: “3 groups of 2 thirds is ___ thirds.”", tier2="Fraction strips: 3 groups of 2 thirds.", watch="Writing 6/9. Response: “Only the number of thirds changes.”",
        tools=[{"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}]),
    _gd(intro="In this problem we multiply 2 fractions.", point="Half of 3 fifths is 3 tenths: multiply the numerators and the denominators.", say="“Half of 3 fifths. Split every fifth in half.”",
        ell="Frame: “1/2 of 3/5 is ___.”", tier2="Bar of 5, 3 shaded; split every part in 2.", watch="Writing 4/7 (adding). Response: “× fractions: multiply top and bottom.”",
        stuck="Gate: if + and × of fractions are not secure, reteach with bars first.", tools=[{"k": "fractionbar", "den": 10, "shaded": 3}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the perimeter of a rectangle.", point="Perimeter is all the way around: 2 sides + 2 sides. Add a long side and a short side, then double: 7 4/5 m.",
        steps="1. Perimeter means add all the sides. 2. 2 3/5 + 1 3/10: make tenths: 2 6/10 + 1 3/10 = 3 9/10. 3. Double it: 6 18/10 = 7 8/10 = 7 4/5 m.",
        say="“Walk around the rectangle with your finger. How many sides?”", student="“First I choose +. Then I add the wholes and the fractions.”",
        ell="Gesture: trace around the shape. Frame: “Perimeter is the distance around.”", tier2="Label all 4 sides of the rectangle first.",
        watch="Adding only 2 sides (3 9/10 m). Response: “Walk all the way around. 4 sides.”", tools=[{"k": "mixedfrac", "whole": 3, "num": 9, "den": 10}]),
    _gd(intro="In this problem we see why the order matters.", point="Parentheses first: 4/3 × 3 = 4. No parentheses: × first: 2/3 × 3 = 2, then 2/3 + 2 = 2 2/3.",
        steps="1. Line 1: parentheses first: 2/3 + 2/3 = 4/3. Then × 3 = 12/3 = 4. 2. Line 2: × first: 2/3 × 3 = 2. Then + 2/3 = 2 2/3.",
        say="“Same numbers, different order, different answer.”", student="“× comes before +, unless there are parentheses.”",
        ell="Point to the parentheses: “Do this first.”", tier2="Circle the part to do first in a color.",
        watch="Working left to right in line 2 (answer 4). Response: “No parentheses: × comes before +.”",
        tools=[{"k": "fractionbar", "den": 3, "shaded": 4, "bars": 2}, {"k": "mixedfrac", "whole": 2, "num": 2, "den": 3}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the area of a rectangle.", point="Area = length × width: 3/4 × 2/3 = 6/12 = 1/2 m².", say="“Area means the space inside. Which operation?”",
        ell="Frame: “Area = length × width.”", tier2="Draw a square cut into 4 columns and 3 rows; shade 3 by 2.",
        watch="Adding (17/12). Response: “Area: multiply.”", tools=[{"k": "array", "rows": 3, "cols": 4}]),
    _gd(intro="In this problem we find half of 1 1/2 cups.", point="“of” means ×. 1 1/2 = 3/2, and 1/2 × 3/2 = 3/4 cup.", say="“Half of 1 and a half. Change it to halves first.”",
        ell="Pre-teach “recipe” and “cups”. Frame: “1/2 of ___ is ___.”", tier2="Draw 1 1/2 bars; halve them.",
        watch="Writing 1/2 × 1 1/2 = 1 1/4 (halving only the fraction). Response: “Halve the whole cup too.”", tools=[{"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}]),
    _gd(intro="In this problem we do the parentheses first, then divide.", point="(2/3 + 2/3) = 4/3. 4/3 ÷ 3 = 4/9: split every third into 3.", say="“Parentheses first. Then ÷ 3.”",
        ell="Frame: “First I ___. Then I ___.”", tier2="Bar model: 4 thirds, split every third into 3.", watch="Writing 4/1. Response: “Divide makes it smaller: multiply the denominator.”",
        tools=[{"k": "fractionbar", "den": 9, "shaded": 4}]),
    _gd(intro="In this problem we check a statement and explain.", point="Half of a half is a quarter. Half of a quarter is an eighth: 1/2 × 1/2 × 1/2 = 1/8.", say="“Fold a strip in half 3 times.”",
        ell="Frame: “It is true because ___.”", tier2="Fold a paper strip 3 times and count the parts.", watch="Saying 1/6 (adding denominators). Response: “Fold it and count: 8 parts.”",
        tools=[{"k": "fractionbar", "den": 8, "shaded": 1}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we multiply a fraction by 3.", point="★ 3 groups of 2 fifths = 6 fifths = 1 1/5.",
        steps="1. Multiply the numerator: 2 × 3 = 6. 2. Keep fifths: 6/5. 3. Change to a mixed number: 1 1/5.",
        tell="“× an integer: only the numerator changes.”", ell="Frame: “3 groups of 2 fifths is ___ fifths.”", tier2="Fraction strips: 3 groups of 2 fifths.",
        watch="Writing 6/15. Response: “The parts are still fifths.”", tools=[{"k": "mixedfrac", "num": 6, "den": 5}]),
    _gd(intro="In this problem we divide 3 quarters by 3.", point="★ The numerator shares: 3 quarters ÷ 3 = 1 quarter.",
        steps="1. Can 3 share into 3? Yes. 2. 3 ÷ 3 = 1. 3. Keep quarters: 1/4.",
        tell="“÷: is the answer smaller?”", ell="Frame: “3 quarters shared by 3 is ___ quarter.”", tier2="3 quarter strips in 3 piles.",
        watch="Writing 3/12 and stopping. Response: “3/12 is right too. Can you simplify? 1/4.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
    _gd(intro="In this problem we find the perimeter of a rectangle.", point="★ Perimeter is all the way around: 2 long sides and 2 short sides. Add 1 long side and 1 short side, then double: 3 1/2 m.",
        steps="1. Perimeter means add all the sides. 2. 1 1/4 + 1/2: make fourths: 1 1/4 + 2/4 = 1 3/4. 3. Double it: 2 6/4 = 3 2/4 = 3 1/2 m.",
        tell="“Go all the way around. How many sides do you add?”", ell="Gesture: trace around the shape. Frame: “Perimeter is the distance around.”", tier2="Label all 4 sides of the rectangle first.",
        watch="Adding only 2 sides (1 3/4 m). Response: “Walk all the way around. 4 sides.”", tools=[{"k": "mixedfrac", "whole": 1, "num": 3, "den": 4}]),
    _gd(intro="In this problem we find half of 2 1/4 cups.", point="★★ “of” means ×. 2 1/4 = 9/4. 1/2 × 9/4 = 9/8 = 1 1/8 cups.",
        steps="1. Change 2 1/4 to 9/4. 2. Multiply: 1/2 × 9/4 = 9/8. 3. Change to a mixed number: 1 1/8 cups.",
        tell="“Change the mixed number to an improper fraction first.”", ell="Pre-teach “recipe” and “flour”. Frame: “Half of ___ is ___.”",
        tier2="Mixed number tool: 2 1/4 as 9 quarters, then halve.", watch="Writing 1 1/8 as 1 1/4 or 2 1/8 (halving one part). Response: “Halve the whole number too.”",
        tools=[{"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}]),
    _gd(intro="In this problem we find 3/4 of 5/6 of an hour.", point="★★ “of that time” means ×: 3/4 × 5/6 = 15/24 = 5/8 of an hour.",
        steps="1. Write 3/4 × 5/6. 2. Multiply the numerators: 15. 3. Multiply the denominators: 24. 4. Simplify: 5/8.",
        tell="“The comic is part of the reading time, so it is less than 5/6.”", ell="Frame: “3/4 of 5/6 is ___.”", tier2="Bar of 6, 5 shaded; split every part into 4.",
        watch="Adding (8/10). Response: “of means ×.”", tools=[{"k": "fractionbar", "den": 24, "shaded": 15}]),
    _gd(intro="In this problem we choose the perimeter of a square.", point="★★ A square has 4 equal sides: 3/4 × 4 = 12/4 = 3 m.",
        steps="1. Perimeter: add all 4 sides. 2. 4 sides of 3/4: 3/4 × 4 = 12/4. 3. 12/4 = 3. 4. Circle a.",
        tell="“Look out: 9/16 is the area, not the perimeter.”", ell="Read the 4 choices aloud.", tier2="Draw the square and label all 4 sides.",
        watch="Circling 9/16 (area). Response: “Perimeter is around the outside: add the sides.”", tools=[{"k": "mixedfrac", "num": 12, "den": 4}]),
    _gd(intro="In this problem we solve a 2-step class problem.", point="★★★ Step 1: 2/3 of 24 = 16 boys. Step 2: 1/4 of 16 = 4 boys wear glasses.",
        steps="1. Find the boys: 24 ÷ 3 × 2 = 16. 2. Find the boys with glasses: 16 ÷ 4 = 4. 3. Answer: 4 boys.",
        tell="“There are 2 steps. Write each step on the grid.”", ell="Pre-teach “glasses”. Frame: “First I find ___. Then I find ___.”",
        tier2="Bar model on the grid: 24 in 3 parts, then 16 in 4 parts.", watch="Finding 1/4 of 24 (6). Response: “1/4 of the boys, not of the class.”",
        reveals="Chains 2 fraction-of steps. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": "?", "answer": 4}]),
    _gd(intro="In this problem we check if each statement is true.", point="★★★ No parentheses: × first, so 2/3 + 2/3 × 3 = 2 2/3, not 4. With parentheses it is 4. 1/9 > 1/12 because ninths are bigger parts.",
        steps="1. Find the part to do first. 2. Work it out. 3. Compare with the answer given. 4. Circle True or False.",
        tell="“Check the order: parentheses, then × and ÷, then + and −.”", ell="Teach True = right, False = not right.", tier2="Circle the first step in each line.",
        watch="Calling line 1 true (left to right). Response: “× comes before +.”", reveals="Applies the order of operations to fractions.",
        tools=[{"k": "mixedfrac", "whole": 2, "num": 2, "den": 3}, {"k": "fractionlines", "dens": [9, 12], "marks": [{"den": 9, "num": 1}, {"den": 12, "num": 1}]}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find a perimeter.", point="1 1/2 + 3/4 = 2 1/4; double it: 4 1/2 m.", reveals="Chooses + for perimeter and adds mixed numbers.",
        ell="Read it aloud.", tier2="Allow a sketch of the rectangle.", watch="Writing 2 1/4 m (2 sides only). Note it; reteach perimeter.",
        tools=[{"k": "mixedfrac", "whole": 4, "num": 2, "den": 4}]),
    _gd(intro="In this problem we use the order of operations.", point="× first: 2/3 × 3 = 2; then 2/3 + 2 = 2 2/3.", reveals="Applies × before +.",
        ell="Read it aloud. Point to the box.", tier2="Allow an order of operations card.", watch="Writing 4 (left to right). Note it; reteach the order.",
        tools=[{"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}]),
]): p["guide"] = g
big_boxes(L)
finish(L)

# warm-up slide text and answers go to the player as raw text: fractions in words, never a slash (Tim, 24 Nov)
from defs._yb24 import fwords as _fw
for _w in L["warm4"]:
    _w["slide"], _w["a"] = _fw(_w["slide"]), _fw(_w["a"])


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


FB = lambda den, sh, bars=1: {"k": "fractionbar", "den": den, "shaded": sh, "bars": bars}
MX = lambda w, n, d: {"k": "mixedfrac", "whole": w, "num": n, "den": d}
IM = lambda n, d: {"k": "mixedfrac", "num": n, "den": d}
_add_support(L, {
    "prereq": [
        _S(["Take 2 third strips. Add 2 more third strips.", "Count the thirds: 4.", "3 thirds make 1 whole, 1 third is left: 1 1/3."],
           ["Draw 2 bars cut into thirds.", "Shade 4 thirds: 1 full bar and 1 third."], "“Thirds plus thirds are still thirds.”", [FB(3, 4, 2), IM(4, 3)]),
        _S(["Make 3 groups of 2 third strips.", "Count the thirds: 6.", "6 thirds fill 2 wholes."],
           ["Draw 3 jumps of 2/3 on a number line 0 to 2.", "Land on 2."], "“3 groups of 2 thirds is 6 thirds: 2 wholes.”",
           [FB(3, 6, 2), {"k": "numberline", "from": 0, "to": 2, "den": 3, "jumps": [[0, 0.667, "2/3"], [0.667, 1.333, "2/3"], [1.333, 2, "2/3"]]}]),
        _S(["Fold a paper strip into 5. Shade 3 fifths.", "Fold it in half the other way.", "Count: 3 small parts of 10."],
           ["Draw a rectangle 5 columns by 2 rows.", "Shade 3 columns, then half of them: 3 of 10 squares."], "“Half of 3 fifths: each fifth is cut in 2, so tenths.”",
           [{"k": "array", "rows": 2, "cols": 5}, FB(10, 3)]),
    ],
    "ido": [
        _S(["Lay strips on the 4 sides: 2 3/5, 1 3/10, 2 3/5, 1 3/10.", "Change fifths to tenths: 3/5 = 6/10.", "Add a long side and a short side: 3 9/10. Then double."],
           ["Draw the rectangle and label all 4 sides.", "Bar model: 3 9/10 + 3 9/10 = 6 18/10 = 7 8/10."],
           "“Perimeter is all the way around: 4 sides.”", [MX(3, 9, 10), MX(7, 8, 10)]),
        _S(["Line 1: make 2/3 + 2/3 with strips: 4 thirds. Make 3 groups of that: 12 thirds = 4.", "Line 2: make 3 groups of 2 thirds first: 2. Then add 2 thirds."],
           ["Circle what to do first in each line.", "Draw a bar for each step."], "“Same numbers, different order, different answer.”",
           [FB(3, 4, 2), MX(2, 2, 3)]),
    ],
    "wedo": [
        _S(["Fold a square paper into 4 columns, then 3 rows.", "Shade 3 columns and 2 rows: the overlap.", "Count: 6 of 12 squares = 1/2."],
           ["Draw an area model 4 by 3.", "Shade 3 by 2: 6 twelfths."], "“Area is length × width. The overlap is the area.”",
           [{"k": "array", "rows": 3, "cols": 4}, FB(12, 6)]),
        _S(["Show 1 1/2 cups with fraction strips: 3 halves.", "Share the 3 halves in 2: each part is 3 quarters.", "Omar needs 3/4 cup."],
           ["Draw 1 1/2 bars. Cut every half in 2.", "Take half of the parts: 3 quarters."], "“Change 1 1/2 to 3 halves, then halve.”",
           [MX(1, 1, 2), FB(4, 3)]),
        _S(["Make 2/3 + 2/3 with strips: 4 thirds.", "Cut every third into 3 equal parts.", "Share into 3 groups: 4 ninths in each."],
           ["Draw 4 thirds. Split every third into 3.", "One group of the 3: 4 ninths."], "“Parentheses first. ÷ 3 makes 3 equal shares.”",
           [FB(3, 4, 2), FB(9, 4)]),
        _S(["Fold a paper strip in half, then in half, then in half.", "Open it: 8 equal parts.", "One part is 1 eighth."],
           ["Draw a bar. Halve it 3 times.", "1/2 × 1/2 × 1/2 = 1/8."], "“Each fold halves the part again.”", [FB(2, 1), FB(4, 1), FB(8, 1)]),
    ],
    "youdo": [
        _S(["Make 3 groups of 2 fifth strips.", "Count the fifths: 6.", "5 fifths make 1 whole: 1 1/5."],
           ["Draw 3 jumps of 2/5 on a number line.", "Land on 6/5 = 1 1/5."], "“× 3 means 3 groups. The parts stay fifths.”", [FB(5, 6, 2), IM(6, 5)]),
        _S(["Take 3 quarter strips.", "Share them into 3 piles.", "Each pile has 1 quarter."],
           ["Draw a bar of 4, shade 3.", "Ring the 3 parts into 3 groups."], "“Sharing 3 quarters by 3 gives 1 quarter each.”",
           [FB(4, 3), {"k": "barmodel", "mode": "share", "total": 3, "groups": 3, "each": "?", "unit": "quarters", "answer": 1}]),
        _S(["Lay strips on the 4 sides: 1 1/4, 1/2, 1 1/4, 1/2.", "Change the half to fourths: 1/2 = 2/4.", "Add a long side and a short side: 1 3/4. Then double."],
           ["Draw the rectangle and label all 4 sides.", "Bar model: 1 3/4 + 1 3/4 = 2 6/4 = 3 2/4 = 3 1/2."], "“Perimeter is all the way around: 4 sides.”", [MX(1, 3, 4), MX(3, 1, 2)]),
        _S(["Show 2 1/4 cups with strips: 9 quarters.", "Cut every quarter in 2: 18 eighths.", "Take half: 9 eighths = 1 1/8."],
           ["Draw 2 1/4 bars. Halve them.", "1 whole and 1 eighth."], "“Change 2 1/4 to 9 quarters, then halve.”", [MX(2, 1, 4), MX(1, 1, 8)]),
        _S(["Fold a strip into 6, shade 5 sixths: the reading time.", "Fold each sixth into 4: 24 parts.", "Take 3 of every 4 shaded parts: 15 of 24."],
           ["Draw a 6 by 4 area model.", "Shade 5 by 3: 15 twenty-fourths = 5/8."], "“3/4 of that time: × makes it smaller than 5/6.”",
           [{"k": "array", "rows": 4, "cols": 6}, FB(8, 5)]),
        _S(["Lay 4 strips of 3/4 m around a square.", "Count the quarters: 12.", "12 quarters = 3 wholes: 3 m."],
           ["Draw the square, 3/4 on each side.", "3/4 + 3/4 + 3/4 + 3/4 = 12/4 = 3."], "“Perimeter adds the 4 sides. 9/16 is the area.”",
           [FB(4, 12, 3), {"k": "numberline", "from": 0, "to": 3, "den": 4, "jumps": [[0, 0.75, "3/4"], [0.75, 1.5, "3/4"], [1.5, 2.25, "3/4"], [2.25, 3, "3/4"]]}]),
        _S(["Take 24 counters. Share into 3 groups: 8 each.", "2 groups are boys: 16.", "Share the 16 into 4 groups: 4 wear glasses."],
           ["Bar of 24 in 3 parts; 2 parts are boys: 16.", "Bar of 16 in 4 parts; 1 part: 4."], "“First find the boys. Then 1/4 of the boys.”",
           [{"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": "?", "answer": 4}]),
        _S(["Line 1: make 3 groups of 2 thirds first: 2. Add 2 thirds: 2 2/3.", "Line 2: 4 thirds, 3 times: 4.", "Lay a ninth strip next to a twelfth strip."],
           ["Circle the first step in each line.", "Fraction lines: 1/9 sits right of 1/12."], "“× before +. Fewer parts in a whole: bigger parts.”",
           [MX(2, 2, 3), {"k": "fractionlines", "dens": [9, 12], "marks": [{"den": 9, "num": 1}, {"den": 12, "num": 1}]}]),
    ],
    "exit": [
        _S(["Lay strips on the 4 sides: 1 1/2, 3/4, 1 1/2, 3/4.", "Add one long and one short side: 2 1/4.", "Double: 4 1/2."],
           ["Draw the rectangle and label all 4 sides.", "2 1/4 + 2 1/4 = 4 2/4 = 4 1/2."], "“Perimeter is all 4 sides.”", [MX(2, 1, 4), MX(4, 1, 2)]),
        _S(["Make 3 groups of 2 third strips first: 2 wholes.", "Then add 2 thirds: 2 2/3."], ["Circle 2/3 × 3 first.", "Bar: 2 wholes and 2 thirds."],
           "“× comes before +.”", [FB(3, 8, 3), MX(2, 2, 3)]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we divide 63 by 9.", steps=["Think: 9 × ? = 63.", "9 × 7 = 63.", "Write 7."],
          point="Division undoes multiplication: 63 shared into 9 groups is 7 each.", ell="Frame: “63 divided by 9 is ___.”", tier2="Multiplication chart: column 9, find 63.",
          watch="Writing 8 or 6. Response: “Count in 9s to 63.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 9, "each": "?", "answer": 7}],
          support=_S(["Take 63 counters.", "Make rows of 9.", "Count the rows: 7."], ["Draw an array with rows of 9.", "Count in 9s: 9, 18 ... 63."],
                     "“How many 9s make 63?”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd_s(intro="In this box we subtract eighths.", steps=["Same denominator: eighths.", "5 − 2 = 3.", "Write 3/8."],
          point="Eighths take away eighths: the parts stay eighths, we count how many are left.", ell="Frame: “5 eighths take away 2 eighths is ___ eighths.”",
          tier2="Fraction bar of 8: shade 5, cross out 2.", watch="Writing 3/0 or 3/16. Response: “The parts are still eighths.”", tools=[FB(8, 5)],
          support=_S(["Take 5 eighth strips.", "Take away 2.", "Count: 3 eighths."], ["Draw a bar of 8. Shade 5.", "Cross out 2: 3 shaded left."],
                     "“We take away parts. The size of the parts stays the same.”", [FB(8, 5), {"k": "numberline", "from": 0, "to": 1, "den": 8, "jumps": [[0.625, 0.375, "− 2/8"]]}])),
    _gd_s(intro="In this box we find the next term.", steps=["Find the gap: 7 − 4 = 3.", "Check: 10 − 7 = 3.", "13 + 3 = 16."],
          point="The rule is add 3 each time, so we add 3 to the last term.", ell="Frame: “The rule is add ___. The next term is ___.”", tier2="Number line 0 to 20 with jumps of 3.",
          watch="Writing 14 (add 1). Response: “What is the gap each time?”", tools=[{"k": "numberline", "from": 0, "to": 20, "marks": [4, 7, 10, 13], "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"]]}],
          support=_S(["Build towers of 4, 7, 10, 13 cubes.", "Each tower is 3 more.", "Build the next: 16."], ["Number line: jumps of 3 from 4.", "Next jump lands on 16."],
                     "“The same jump each time: + 3.”", [{"k": "ruletable", "rule": "+ 3", "inputs": [4, 7, 10, 13], "outputs": [7, 10, 13, "?"]}])),
    _gd_s(intro="In this box we compare 0.7 and 0.65.", steps=["Write 0.7 as 0.70.", "Compare tenths: 7 and 6.", "7 tenths is more: write >."],
          point="We compare the biggest place first: 7 tenths is more than 6 tenths.", ell="Frame: “0.7 is greater than 0.65.”", tier2="Decimal grid: 70 and 65 hundredths.",
          watch="Writing < because 65 is more than 7. Response: “Compare the tenths first.”", tools=[{"k": "decimalgrid", "shaded": 70}, {"k": "decimalgrid", "shaded": 65}],
          support=_S(["Show 0.7 and 0.65 with place value counters.", "Line up the tenths: 7 and 6.", "7 tenths is more."], ["Shade 0.7 and 0.65 on two hundred grids.", "0.7 covers more."],
                     "“0.7 is 70 hundredths. 70 is more than 65.”", [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.70"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.65"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar mixedfrac barmodel array numberline fractionlines (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 9, "each": "?", "answer": 7}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}],
        [{"k": "fractionbar", "den": 8, "shaded": 5, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "jumps": [[0.625, 0.375, "− 2/8"]]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}],
        [{"k": "numberline", "from": 0, "to": 20, "marks": [4, 7, 10, 13], "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [4, 7, 10, 13], "outputs": [7, 10, 13, "?"]}, {"k": "hundred", "start": 1, "end": 100, "shade": [4, 7, 10], "hide": [13]}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.70"}, {"k": "thousandgrid", "shaded": 700}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 3, "shaded": 4, "bars": 2}, {"k": "mixedfrac", "num": 4, "den": 3}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "labels": "ends", "marks": [{"at": "4/3", "show": "?", "answer": "4/3"}]}],
        [{"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}, {"k": "mixedfrac", "num": 6, "den": 3}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "jumps": [[0, 0.667, "2/3"], [0.667, 1.333, "2/3"], [1.333, 2, "2/3"]]}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "array", "rows": 2, "cols": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "3/10", "show": "?", "answer": "3/10"}]}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 10, "shaded": 39, "bars": 4}, {"k": "mixedfrac", "whole": 3, "num": 9, "den": 10}, {"k": "numberline", "from": 0, "to": 4, "den": 10, "labels": "ends", "marks": ["39/10"]}],
        [{"k": "fractionbar", "den": 3, "shaded": 4, "bars": 2}, {"k": "mixedfrac", "whole": 2, "num": 2, "den": 3}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "labels": "ends", "marks": [{"at": "4/3", "show": "?", "answer": "4/3"}]}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 12, "shaded": 6, "bars": 1}, {"k": "array", "rows": 3, "cols": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "6/12", "show": "?", "answer": "6/12"}]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}, {"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
        [{"k": "fractionbar", "den": 9, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "4/9", "show": "?", "answer": "4/9"}]}, {"k": "fractionlines", "dens": [3, 9]}],
        [{"k": "fractionbar", "den": 8, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "1/8", "show": "?", "answer": "1/8"}]}, {"k": "fractionlines", "dens": [2, 4, 8]}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "mixedfrac", "num": 6, "den": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "6/5", "show": "?", "answer": "6/5"}]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "barmodel", "mode": "share", "total": 3, "groups": 3, "each": "?", "unit": "quarters", "answer": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
        [{"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}, {"k": "mixedfrac", "whole": 1, "num": 3, "den": 4}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": ["7/4"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": ["9/4"]}],
        [{"k": "fractionbar", "den": 24, "shaded": 15}, {"k": "array", "rows": 4, "cols": 6}, {"k": "fractionlines", "dens": [8, 24]}],
        [{"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "mixedfrac", "num": 12, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "jumps": [[0, 0.75, "3/4"], [0.75, 1.5, "3/4"], [1.5, 2.25, "3/4"], [2.25, 3, "3/4"]]}],
        [{"k": "barbuilder", "target": {"mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}],
        [{"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}, {"k": "mixedfrac", "whole": 2, "num": 2, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": ["8/3"]}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 4, "shaded": 18, "bars": 5}, {"k": "mixedfrac", "whole": 4, "num": 2, "den": 4}, {"k": "numberline", "from": 0, "to": 5, "den": 4, "labels": "ends", "marks": ["18/4"]}],
        [{"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}, {"k": "mixedfrac", "whole": 2, "num": 2, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "8/3", "show": "?", "answer": "8/3"}]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}, {"k": "fractionbar", "den": 8, "shaded": 5, "bars": 1}),
        ({"k": "ruletable", "rule": "+ 3", "inputs": [4, 7, 10, 13], "outputs": [7, 10, 13, "?"]}, {"k": "numberline", "from": 0, "to": 20, "marks": [4, 7, 10, 13], "jumps": [[4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"]]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.70"}, {"k": "decimalgrid", "shaded": 70}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 4, "bars": 2}),
        ({"k": "fractionstrips", "dens": [1, 3]}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "jumps": [[0, 0.667, "2/3"], [0.667, 1.333, "2/3"], [1.333, 2, "2/3"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "array", "rows": 2, "cols": 5}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "fractionbar", "den": 10, "shaded": 39, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 4, "bars": 2}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 12, "shade": 6}, {"k": "areamodel", "mode": "fraction", "a": "3/4", "b": "2/3"}),
        ({"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 9], "shade": {"9": 4}}, {"k": "fractionbar", "den": 3, "shaded": 4, "bars": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "6/5", "show": "?", "answer": "6/5"}]}),
        ({"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "barmodel", "mode": "share", "total": 3, "groups": 3, "each": "?", "unit": "quarters", "answer": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "areamodel", "mode": "fraction", "a": "1/2", "b": "3/5"}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "areamodel", "mode": "fraction", "a": "3/4", "b": "5/6"}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}),
        ({"k": "sharemat", "total": 24, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}),
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}),
        ({"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}),
    ],
})
