"""Grade 1 · Solve one-step word problems within 20 using bar models.
Custom CCSS lesson #5 (1.OA.A.1: use addition and subtraction within 20 to solve word problems: adding to, taking from,
putting together, taking apart and comparing, with unknowns in all positions, using objects, drawings and equations
with a symbol for the unknown). No White Rose step exists.
Sources: the CCSS standard and its Essential Element from the site data, EE.1.OA.1 (represent addition and subtraction
with objects, fingers, drawings or acting out), used for the Tier 2 access notes. Pictures are our own bar models
(whole on top, parts below; or two comparison bars) with a red ? for the unknown."""
import svg
from lessons import _gd
from defs._g2_w09 import bm, cmp
from defs._cc_b1 import w4, fr, frs, choices, vis, big

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
BW = 300


def EQ(a, op, b):
    return fr(f"{a} {op} {b} = {{B}}")


def BAR(n, parts, a=None, op=None, b=None):
    """a part-whole bar model as a teacher tool setup."""
    return {"k": "barmodel", "mode": "partwhole", "whole": n, "parts": parts}


def CMPT(l1, v1, l2, v2, diff="?"):
    return {"k": "barmodel", "mode": "compare", "bars": [{"label": l1, "value": v1}, {"label": l2, "value": v2}], "diff": diff}


W4, WARM = w4([
    dict(q=big("6 + 4 = {B}"), a="10", slide="6 + 4 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the dots.{vis(svg.frames(1, 4, cell=20))}{big("{B}")}', a="14", slide="Count the dots: 1 full ten frame and 4 more.", strand="Place value", when="last term"),
    dict(q=f'Count the sides.{vis(svg.triangle())}{big("{B}")}', a="3", slide="Count the sides of the triangle.", strand="Shape", when="last term"),
    dict(q=big("2 + 3 + 5 = {B}"), a="10", slide="2 + 3 + 5 = ___", strand="Add three numbers", when="last week", calc=True),
])

L = dict(
    id="G1_Word_problems_within_20_bar_models", warm_h=30, check_h=46,
    tools=["barmodel", "numberline", "tenframe", "counters"],
    grade="Grade 1",
    title="Solve one-step word problems within 20 using bar models",
    ican="I can draw a bar model to solve a word problem within 20.",
    ccss="1.OA.A.1",
    wrm="Custom CCSS lesson · #5",
    warm_domains=["Add", "Place value", "Shape", "Add three numbers"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Complete the part-whole model.{vis(svg.part_whole(9, [5, None], r=30, gap=30))}', a="4", slide="The whole is 9. One part is 5. Find the other part."),
        dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___", calc=True),
        dict(q='<p class="big">12 − 4 =</p>', a="8", slide="12 − 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("bar model", "a picture of the story"), ("whole", "all of it: the top bar"), ("part", "one piece of the whole")],
        svg=bm("?", [8, 5], W=BW),
        rule="Put ? on the missing number. Whole missing: add. Part missing: subtract.",
        stem="The whole is ___. The parts are ___ and ___.",
    ),
    ido=[
        dict(prompt="Sara has 8 red pens. Sara has 5 blue pens. Find how many pens in all.", svg=bm("?", [8, 5], W=BW), work=EQ(8, "+", 5), a="8 + 5 = 13 pens",
             notes="DO: Read it twice. ASK: “What do we know?” (8 red, 5 blue.) “What do we want?” (in all.) The whole is missing: add. 8 + 5 = 13."),
        dict(prompt="There are 15 dates. Ali eats 6. Find how many dates are left.", svg=bm(15, [6, "?"], W=BW), work=EQ(15, "−", 6), a="15 − 6 = 9 dates",
             notes="ASK: “Is 15 the whole or a part?” (the whole.) A part is missing: subtract. 15 − 6 = 9. Check: 9 + 6 = 15."),
        dict(prompt="Omar has 12 stickers. Mona has 7 stickers. Find how many more stickers Omar has.", svg=cmp("Mona", 7, "Omar", 12, W=BW), work=EQ(12, "−", 7),
             a="12 − 7 = 5 more stickers", notes="SAY: “Compare: one bar for each child.” Point to the dashed gap. “How many more is the difference. Subtract: 12 − 7 = 5.”"),
    ],
    wedo=[
        dict(prompt="9 children are on a bus. 7 more get on. Find how many children are on the bus now.", svg=bm("?", [9, 7], W=BW), work=EQ(9, "+", 7), a="9 + 7 = 16 children",
             notes="Partners: A reads, B points to the ?. ASK: “Whole or part missing?” (whole.) Add. Make 10: 9 + 1 + 6."),
        dict(prompt="There are 14 balloons. 5 pop. Find how many balloons are left.", svg=bm(14, [5, "?"], W=BW), work=EQ(14, "−", 5), a="14 − 5 = 9 balloons",
             notes="ASK: “What is the whole?” (14.) A part is missing: subtract. Count back on a number line: 14, 13 ... 9."),
        dict(prompt="Huda has 6 books. Huda gets some more. Now Huda has 11 books. Find how many books Huda got.", svg=bm(11, [6, "?"], W=BW), work=fr("6 + {B} = 11"),
             a="6 + ? = 11 · ? = 5 books", notes="SAY: “The ? is in the middle of the story.” ASK: “Is 11 the whole?” (yes.) A part is missing: 11 − 6 = 5."),
        dict(prompt="Bilal has 10 cars. Saad has 4 more cars than Bilal. Find how many cars Saad has.", svg=cmp("Bilal", 10, "Saad", "?", diff=4, W=BW, wb=14), work=EQ(10, "+", 4),
             a="10 + 4 = 14 cars", notes="ASK: “Who has more?” (Saad.) Saad's bar is Bilal's bar and 4 more. Add: 10 + 4 = 14."),
    ],
    youdo=[
        dict(stars=1, prompt="There are 7 green apples and 6 red apples. Find how many apples in all.", svg=bm("?", [7, 6], W=BW), work=fr("? = {B}"), a="7 + 6 = 13 apples"),
        dict(stars=1, prompt="There are 12 birds. 4 fly away. Find how many birds are left.", svg=bm(12, [4, "?"], W=BW), work=fr("? = {B}"), a="12 − 4 = 8 birds"),
        dict(stars=1, prompt="Rami has 5 red cubes and 9 blue cubes. Find how many cubes in all.", svg=bm("?", [5, 9], W=BW), work=fr("? = {B}"), a="5 + 9 = 14 cubes"),
        dict(stars=2, prompt="There are 17 children. 8 are boys. Find how many are girls.", svg=bm(17, [8, "?"], W=BW), work=fr("? = {B}"), a="17 − 8 = 9 girls"),
        dict(stars=2, prompt="Asma has 16 stickers. Lulwa has 9 stickers. Find how many fewer stickers Lulwa has.", svg=cmp("Lulwa", 9, "Asma", 16, W=BW), work=fr("? = {B}"),
             a="16 − 9 = 7 fewer"),
        dict(stars=2, prompt="Write the numbers in the bar model. There are 7 red cars and 8 blue cars. Find how many cars in all.", svg=bm(None, [None, None], widths=[7, 8], W=BW),
             work=fr("? = {B}"), a="whole ?, parts 7 and 8 · 7 + 8 = 15 cars"),
        dict(stars=3, prompt="Some fish are in a tank. 6 more fish go in. Now there are 13 fish. Find how many fish were in the tank at first.", svg=bm(13, ["?", 6], W=BW),
             work=fr("? = {B}"), a="? + 6 = 13 · ? = 7 fish"),
        dict(stars=3, prompt="There are 18 cookies. 9 are eaten. Rania writes 18 + 9 = 27. Circle True or False.", svg=bm(18, [9, "?"], W=BW), work=TF + fr("? = {B}"),
             a="False. A part is missing, so subtract: 18 − 9 = 9 cookies."),
    ],
    exit=[
        dict(wide=True, prompt="Write the numbers in the bar model. There are 11 pencils. Ali brings 3 more. Find how many pencils there are now.", svg=bm(None, [None, None], widths=[11, 3], W=360),
             work=fr("? = {B}"), a="whole ?, parts 11 and 3 · 11 + 3 = 14 pencils"),
        dict(wide=True, prompt="There are 16 cups. 7 cups break. Find how many cups are left.", svg=bm(16, [7, "?"], W=360), work=fr("? = {B}"), a="16 − 7 = 9 cups"),
    ],
)
# one-step word problems: no grid work area (it shrank the bar models); multi-step items do not occur in this lesson
for _k in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _p["multistep"] = False
L["student_intro"] = "In this lesson we will draw a bar model to solve a word problem within 20."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 1.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A bar model is a picture of the story: we put the numbers we know and a ? on the missing number, then add (whole missing) or subtract (part missing): “The whole is ___. The parts are ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> decide whole or part BEFORE choosing + or −. Words like “more” do not always mean add.</div>
<h4>Key model</h4><p>The bar model (whole on top, parts below; two bars to compare), with cubes or a ten frame to check.</p>
<h4>Avoid</h4><p>Numbers over 20. Two-step problems (Grade 2).</p>
<h4>Standard and EE</h4><p>1.OA.A.1. EE.1.OA.1: represent addition and subtraction with objects, fingers, mental images, drawings, sounds or acting out situations.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, shape, add three numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a missing part.</li><li>Add within 20: 8 + 5.</li><li>Subtract within 20: 12 − 4.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot find a missing part of 9, practice part-whole with cubes first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bar model</b> = a picture of the story</li><li><b>whole</b> = all of it: the top bar</li><li><b>part</b> = one piece of the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What do we know? What do we want?”</li><li>“Is it the whole or a part?”</li><li>“Whole missing: add. Part missing: subtract.”</li></ul>
<h4>Routine</h4><p>Read it twice, act it out with cubes, draw the bar, write the number sentence. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put together: whole missing, add.</li><li>Take from: part missing, subtract.</li><li>Compare: two bars, the gap is the difference.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds every number in the story:</b> “Is the ? the whole or a part?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the story. B points to the ? and says “whole” or “part”. Together write the number sentence.</p>
<h4>Watch for</h4><ul><li><b>“More” means add:</b> in “gets some more, now has 11” the whole is 11; subtract.</li><li><b>Puts the bigger number as a part:</b> “The whole is the biggest number.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep cubes and a number line to 20 on the tables. Read each story aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (whole missing and part missing). Leave the start-unknown fish and Rania until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 5 minutes)</h4><ul><li>11 + 3 = 14 pencils. Shows: draws a bar model and adds.</li><li>16 − 7 = 9 cups. Shows: a part is missing, subtracts.</li></ul>
<h4>Show call</h4><p>Show 15 − 6 written for “8 red pens and 5 blue pens”. “Is it right? How do you know?” (No: the whole is missing, so add 8 + 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is ___. The parts are ___ and ___.” “A part is missing, so I subtract.”</p><h4>Support</h4><p>Cubes in two colors, a ten frame, a number line to 20. EE access: act out the story with objects or fingers.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: bond to 10 on fingers; count the full frame as 10; trace the triangle sides; add 5 + 5 first, then 2 + 3.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the missing part of 9.", steps=["The whole is 9.", "One part is 5.", "Count on from 5 to 9: 4."], tools=[{"k": "partwhole", "whole": 9, "parts": [5, "?"]}],
        point="Find a missing part.", say="“5 and what make 9?”", ell="Frame: “5 and 4 make 9.”", tier2="Use 9 cubes: 5 red, the rest blue.",
        watch="Writing 14 (adds). Response: “9 is the whole. Find the part.”", stuck="Gate: practice part-whole with cubes first."),
    _gd(intro="In this problem we add 8 and 5.", steps=["Make 10: 8 + 2.", "3 more: 13."], tools=[{"k": "tenframe", "count": 8, "count2": 5}],
        point="Add within 20.", say="“Make 10 first.”", ell="Frame: “8 add 5 is 13.”", tier2="Use two ten frames.", watch="Writing 12. Response: “Count on 5 from 8.”"),
    _gd(intro="In this problem we subtract 4 from 12.", steps=["Take 2 to make 10.", "Take 2 more: 8."], tools=[{"k": "numberline", "from": 0, "to": 20, "jumps": [[12, 8, "−4"]]}],
        point="Subtract within 20.", say="“Count back 4.”", ell="Frame: “12 take away 4 is 8.”", tier2="Count back on a number line.", watch="Writing 16 (adds). Response: “Look at the sign.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: bar model, whole and part.", point="The bar model shows the story. Find the ?. Whole or part decides + or −.",
                       ell="Pre-teach 3 words: bar model, whole, part. Point to the top bar for “whole”, a piece for “part”.",
                       student="“The whole is ___. The parts are ___ and ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: act out the story with cubes first; lay the cubes on the bar.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find how many pens in all.", steps=["Read the story twice.", "Parts: 8 and 5.", "The whole is missing: add.", "8 + 5 = 13."],
        tools=[BAR("?", [8, 5]), {"k": "tenframe", "count": 8, "count2": 5}], point="Put together: the 2 parts are known and the whole is missing, so we add the parts.", say="“What do we want? In all.”",
        student="“The whole is 13. The parts are 8 and 5.”", ell="Teach “in all”: sweep both hands together.", tier2="Act it out: 8 red cubes, 5 blue cubes.",
        watch="Writing 8 − 5. Response: “In all is the whole. Add.”"),
    _gd(intro="In this problem we find how many dates are left.", steps=["The whole is 15.", "One part is 6 (eaten).", "A part is missing: subtract.", "15 − 6 = 9."],
        tools=[BAR(15, [6, "?"]), {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 9, "−6"]]}], point="Take from: the whole and 1 part are known, so we subtract to find the other part.", say="“Is 15 the whole or a part?”",
        student="“A part is missing, so I subtract.”", ell="Teach “left”: what is still there.", tier2="Act it out with 15 counters.", watch="Writing 21 (adds). Response: “15 is all of them. Some are eaten. Subtract.”"),
    _gd(intro="In this problem we compare Omar and Mona.", steps=["Draw 2 bars: Mona 7, Omar 12.", "Find the gap.", "Compare: find the gap, subtract.", "12 − 7 = 5."],
        tools=[CMPT("Mona", 7, "Omar", 12), {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 12, "+5"]]}], point="Compare: the 2 bars start together; the extra piece of the longer bar is the difference, so we subtract.", say="“How many more is the gap.”",
        student="“Omar has 5 more stickers.”", ell="Teach “more than” with two cube towers.", tier2="Line up 7 and 12 cubes; count the extra.", watch="Writing 19 (adds). Response: “How many more is the gap. Subtract.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem more children get on the bus.", steps=["Parts: 9 and 7.", "The whole is missing: add.", "Make 10: 9 + 1 + 6 = 16."], tools=[BAR("?", [9, 7]), {"k": "tenframe", "count": 9, "count2": 7}],
        point="Add to: the start and the change are the parts, the end is the whole, so we add.", say="“Whole or part missing?”", student="“The whole is 16.”", ell="Partners say the stem.", tier2="Use two ten frames.", watch="Writing 15. Response: “Make 10 first: 9 + 1.”"),
    _gd(intro="In this problem some balloons pop.", steps=["The whole is 14.", "One part is 5.", "Subtract: 14 − 5 = 9."], tools=[BAR(14, [5, "?"]), {"k": "numberline", "from": 0, "to": 20, "jumps": [[14, 9, "−5"]]}],
        point="Take from: the whole and 1 part are known, so we subtract to find the other part.", say="“What is the whole?”", student="“A part is missing, so I subtract.”", ell="Teach “pop” with a gesture.", tier2="Count back on a number line.", watch="Writing 19. Response: “Pop means take away.”"),
    _gd(intro="In this problem Huda gets more books. How many?", steps=["The whole is 11 (now).", "One part is 6.", "A part is missing: 11 − 6 = 5."], tools=[BAR(11, [6, "?"]), {"k": "numberline", "from": 0, "to": 20, "jumps": [[6, 11, "+5"]]}],
        point="Change unknown: 6 and ? make 11, so the ? is a part: 11 − 6.", say="“Is 11 the whole?”", student="“Huda got 5 books.”", ell="Teach “now”: at the end.", tier2="Count on from 6 to 11 on fingers.",
        watch="Writing 17 (adds because of “more”). Response: “11 is all the books now. Find the part.”"),
    _gd(intro="In this problem Saad has 4 more cars than Bilal.", steps=["Bilal's bar: 10.", "Saad's bar: 10 and 4 more.", "Add: 10 + 4 = 14."], tools=[CMPT("Bilal", 10, "Saad", "?", diff=4)],
        point="Compare: Saad's bar is Bilal's 10 and 4 more, so we add to find the bigger amount.", say="“Who has more?”", student="“Saad has 14 cars.”", ell="Frame: “Saad has 4 more than Bilal.”", tier2="Make a tower of 10, then add 4 cubes.", watch="Writing 6 (subtracts). Response: “Saad has more. Add.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find how many apples in all.", steps=["Parts: 7 and 6.", "Whole missing: add.", "7 + 6 = 13."], tools=[BAR("?", [7, 6])],
        point="★ The 2 parts are known and the whole is missing, so we add the parts.", tell="“Put together: add the parts.”", ell="Frame: “The whole is 13.”", tier2="Use cubes in 2 colors.", watch="Writing 12. Response: “Make 10: 7 + 3, then 3 more.”"),
    _gd(intro="In this problem some birds fly away.", steps=["The whole is 12.", "One part is 4.", "Subtract: 12 − 4 = 8."], tools=[BAR(12, [4, "?"])],
        point="★ The whole is 12 and 4 fly away, so the part left is 12 − 4.", tell="“Fly away: they leave. Subtract.”", ell="Gesture “fly away”.", tier2="Count back 4 on a number line.", watch="Writing 16. Response: “A part is missing. Subtract.”"),
    _gd(intro="In this problem we find how many cubes in all.", steps=["Parts: 5 and 9.", "Whole missing: add.", "5 + 9 = 14."], tools=[BAR("?", [5, 9])],
        point="★ The 2 parts are known and the whole is missing, so we add the parts.", tell="“Start with the bigger number: 9, then count on 5.”", ell="Frame: “5 add 9 is 14.”", tier2="Two ten frames.", watch="Writing 13. Response: “Count on again: 10, 11, 12, 13, 14.”"),
    _gd(intro="In this problem we find how many girls.", steps=["The whole is 17 children.", "One part is 8 boys.", "Subtract: 17 − 8 = 9."], tools=[BAR(17, [8, "?"])],
        point="★★ 17 children is the whole; boys and girls are the parts, so girls = 17 − 8.", tell="“Children is the whole. Boys and girls are the parts.”", ell="Teach boys, girls, children.", tier2="Use 17 counters in 2 colors.", watch="Writing 25. Response: “17 is all the children. Subtract.”"),
    _gd(intro="In this problem we find how many fewer stickers Lulwa has.", steps=["Lulwa's bar: 9. Asma's bar: 16.", "Find the gap.", "Subtract: 16 − 9 = 7."], tools=[CMPT("Lulwa", 9, "Asma", 16)],
        point="★★ The bars start together; the gap from 9 to 16 is how many fewer, so we subtract.", tell="“Fewer is still the gap. Subtract.”", ell="Teach “fewer” with 2 towers.", tier2="Line up 9 and 16 cubes.", watch="Writing 25. Response: “How many fewer is the gap.”"),
    _gd(intro="In this problem we write the numbers in the bar model.", steps=["Write 7 and 8 in the parts.", "Write ? in the whole.", "Add: 7 + 8 = 15."], tools=[BAR("?", [7, 8])],
        point="★★ Each number in the story is a part or the whole; red and blue cars are parts, so the ? is the whole.", tell="“Parts go on the bottom. The ? goes on top.”", ell="Frame: “The parts are 7 and 8.”", tier2="Give the numbers on sticky notes to place.",
        watch="Putting 7 on top. Response: “The top is all the cars.”"),
    _gd(intro="In this problem we find how many fish were there at first.", steps=["The whole is 13 (now).", "One part is 6 (went in).", "The first part is missing: 13 − 6 = 7."], tools=[BAR(13, ["?", 6])],
        point="★★★ The start is missing, but it is still a part: 13 is the whole and 6 is a part, so 13 − 6.", tell="“The ? is at the start of the story.”", ell="Teach “at first”.", tier2="Act it out with 13 counters: take 6 off.",
        watch="Writing 19 (adds). Response: “13 is all the fish now. Find the part.”", reveals="Solves a start-unknown story. Skip if overloaded."),
    _gd(intro="In this problem Rania writes 18 + 9 = 27. Is Rania right?", steps=["The whole is 18.", "9 are eaten: a part.", "A part is missing: subtract.", "Circle False. 18 − 9 = 9."], tools=[BAR(18, [9, "?"])],
        point="★★★ 18 is the whole, so the ? is a part and must be less than 18: subtract, not add.", tell="“Can 27 cookies be left from 18?”", ell="Frame: “Rania is wrong. 18 take away 9 is 9.”", tier2="Act it out with counters.",
        watch="Circling True. Response: “Eaten means fewer are left.”", reveals="Chooses the operation from the model. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw the bar model and add.", steps=["Parts: 11 and 3.", "Whole missing: add.", "11 + 3 = 14."], tools=[BAR("?", [11, 3])],
        point="The 2 amounts are parts and the total is the whole, so we add.", reveals="Parts 11 and 3, 14 pencils.", ell="Read the story aloud.", tier2="Allow cubes.", watch="Putting 11 on top. Note it for tomorrow."),
    _gd(intro="In this problem some cups break.", steps=["The whole is 16.", "One part is 7.", "Subtract: 16 − 7 = 9."], tools=[BAR(16, [7, "?"])],
        point="16 is the whole and 7 break, so the part left is 16 − 7.", reveals="16 − 7 = 9.", ell="Read the story aloud.", tier2="Allow a number line.", watch="Writing 23 (adds). Note it for tomorrow."),
]): p["guide"] = g


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _NL(a, b, lab):
    lo, hi = min(a, b), max(a, b)
    return {"k": "numberline", "from": 0, "to": 20, "marks": [lo, hi], "jumps": [[a, b, lab]]}


def _add(a, b, name):
    """support for a whole-missing story: a + b."""
    return (["Make a cube tower of %d (one color) and %d (another color)." % (a, b), "Put the towers end to end: that is the whole bar.",
             "Count all the cubes: %d." % (a + b)],
            ["Draw a bar: %d and %d below, ? on top." % (a, b), "Draw a number line: start at %d, jump %d to %d." % (max(a, b), min(a, b), a + b)],
            "“Both parts are known. The whole is missing, so we add: %d + %d = %d %s.”" % (a, b, a + b, name),
            [BAR("?", [a, b]), {"k": "tenframe", "count": a, "count2": b}, _NL(max(a, b), a + b, "+%d" % min(a, b))])


def _sub(w, part, name):
    """support for a part-missing story: w − part."""
    return (["Make a cube tower of %d: the whole." % w, "Break off %d cubes: that part is gone." % part, "Count the cubes still there: %d." % (w - part)],
            ["Draw the bar: %d on top, %d and ? below." % (w, part), "Draw a number line: start at %d, jump back %d to %d." % (w, part, w - part)],
            "“%d is the whole. A part is missing, so we subtract: %d − %d = %d %s.”" % (w, w, part, w - part, name),
            [BAR(w, [part, "?"]), {"k": "counters", "n": w}, _NL(w, w - part, "−%d" % part)])


def _cmp(small, big_, ln, lb, name):
    return (["Make a tower of %d (%s) and a tower of %d (%s)." % (small, ln, big_, lb), "Stand them side by side, bottoms lined up.",
             "Count the extra cubes on the taller tower: %d." % (big_ - small)],
            ["Draw 2 bars that start together: %d and %d." % (small, big_), "Shade the gap. Count on from %d to %d: %d." % (small, big_, big_ - small)],
            "“The gap between the bars is the difference: %d − %d = %d %s.”" % (big_, small, big_ - small, name),
            [CMPT(ln, small, lb, big_), _NL(small, big_, "+%d" % (big_ - small))])


for _p, _s in zip(L["prereq"], [
    (["Put 9 cubes in a row: 5 red, then the rest blue.", "Count the blue cubes: 4."], ["Draw the part-whole circles: 9 on top, 5 and ? below.", "Count on from 5 to 9 on fingers: 4."],
     "“5 and what make 9? 5 and 4 make 9.”", [{"k": "partwhole", "whole": 9, "parts": [5, "?"]}, {"k": "counters", "n": 9}]),
    (["Put 8 counters on a ten frame.", "Move 2 of the 5 to fill it: 10.", "3 left over: 13."], ["Draw a number line 0 to 20.", "Jump 2 from 8 to 10, then 3 to 13."],
     "“Make 10 first. 10 and 3 is 13.”", [{"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}]),
    (["Put 12 counters on 2 ten frames (10 and 2).", "Take away the 2, then 2 more from the full frame.", "Count: 8."], ["Draw a number line 0 to 20.", "Jump back 2 from 12 to 10, then 2 to 8."],
     "“4 is 2 and 2. Back to 10, then 2 more.”", [{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}]),
]):
    _sup(_p, *_s)
for _p, _s in zip(L["ido"], [_add(8, 5, "pens"), _sub(15, 6, "dates"), _cmp(7, 12, "Mona", "Omar", "more stickers")]):
    _sup(_p, *_s)
_huda = (["Make a tower of 6 cubes: Huda's books.", "Add cubes 1 at a time, counting on 7, 8, 9, 10, 11.", "Count the cubes you added: 5."],
         ["Draw the bar: 11 on top, 6 and ? below.", "Draw a number line: jump from 6 to 11. The jump is 5."],
         "“11 is all the books now. 6 and what make 11? The missing part is 5.”", [BAR(11, [6, "?"]), {"k": "counters", "n": 11}, _NL(6, 11, "+5")])
_sam = (["Make a tower of 10 cubes for Bilal.", "Make the same tower for Saad, then add 4 more cubes.", "Count Saad's tower: 14."],
        ["Draw Bilal's bar: 10. Draw Saad's bar: 10 and 4 more.", "Count on 4 from 10: 11, 12, 13, 14."],
        "“Saad has the same as Bilal and 4 more, so we add: 10 + 4 = 14 cars.”", [CMPT("Bilal", 10, "Saad", "?", diff=4), {"k": "tenframe", "count": 10, "count2": 4}, _NL(10, 14, "+4")])
for _p, _s in zip(L["wedo"], [_add(9, 7, "children"), _sub(14, 5, "balloons"), _huda, _sam]):
    _sup(_p, *_s)
_fish = (["Put 13 counters in a tank (a box): all the fish now.", "Take out the 6 that went in last.", "Count the fish left: 7. They were there at first."],
         ["Draw the bar: 13 on top, ? and 6 below.", "Draw a number line: jump back 6 from 13 to 7."],
         "“13 is the whole. The start is a missing part: 13 − 6 = 7 fish.”", [BAR(13, ["?", 6]), {"k": "counters", "n": 13}, _NL(13, 7, "−6")])
_tiny = (["Make a tower of 18 cubes: all the cookies.", "Take away 9: eaten.", "Count what is left: 9. Can 27 be left? No."],
         ["Draw the bar: 18 on top, 9 and ? below.", "The ? is a part, so it is less than 18. Jump back 9 from 18 to 9."],
         "“A part is always smaller than the whole. 27 is more than 18, so Rania is wrong: 18 − 9 = 9.”", [BAR(18, [9, "?"]), {"k": "tenframe", "count": 10, "count2": 8}, _NL(18, 9, "−9")])
_ys = [_add(7, 6, "apples"), _sub(12, 4, "birds"), _add(5, 9, "cubes"), _sub(17, 8, "girls"), _cmp(9, 16, "Lulwa", "Asma", "fewer stickers"), _add(7, 8, "cars"), _fish, _tiny]
for _p, _s in zip(L["youdo"], _ys):
    _sup(_p, *_s)
for _p, _s in zip(L["exit"], [_add(11, 3, "pencils"), _sub(16, 7, "cups")]):
    _sup(_p, *_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 4.", steps=["Show 6 on a ten frame.", "Add 4 more counters.", "The frame is full: 10."],
        point="6 and 4 is a bond to 10: the ten frame is full.", ell="Frame: “6 + 4 = 10.”", tier2="Use fingers: 6 up, then 4 more.",
        watch="Writing 9 or 11. Response: “Is the frame full? Full is 10.”", tools=[{"k": "tenframe", "count": 6, "count2": 4}],
        support=dict(concrete=["Put 6 red counters on a ten frame.", "Add 4 yellow counters.", "No gaps: 10."],
                     visual=["Draw a ten frame.", "Draw 6 dots, then 4 more. Count: 10."],
                     say="“6 and 4 fill the frame. 6 + 4 = 10.”", tools=[{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}])),
    _gd(intro="In this box we count the dots on the ten frames.", steps=["The full frame is 10.", "Count on the dots: 11, 12, 13, 14.", "Write 14."],
        point="A full ten frame is 10, so we count on from 10 instead of from 1.", ell="Frame: “10 and 4 is 14.”", tier2="Touch each extra dot as you count on.",
        watch="Counting every dot from 1 and losing count. Response: “The full frame is 10. Start at 10.”", tools=[{"k": "tenframe", "count": 10, "count2": 4}],
        support=dict(concrete=["Fill a ten frame with 10 counters.", "Put 4 on a second frame.", "Say 10, then count on 11, 12, 13, 14."],
                     visual=["Draw 1 ten rod and 4 dots.", "Write 1 ten and 4 ones: 14."],
                     say="“1 ten and 4 ones is 14.”", tools=[{"k": "tenframe", "count": 10, "count2": 4}, {"k": "bundles", "tens": 1, "ones": 4}])),
    _gd(intro="In this box we count the sides of a triangle.", steps=["Put a finger on 1 side.", "Count each straight side once.", "Write 3."],
        point="A side is a straight edge; a triangle has 3.", ell="Frame: “A triangle has 3 sides.”", tier2="Trace a paper triangle.",
        watch="Counting corners and sides together (6). Response: “Count only the straight lines.”",
        tools=[{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}],
        support=dict(concrete=["Make a triangle with 3 lolly sticks.", "Count the sticks: 3."], visual=["Draw a triangle.", "Number each side 1, 2, 3."],
                     say="“3 straight sides: a triangle.”", tools=[{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="In this box we add 3 numbers: 2, 3 and 5.", steps=["Look for a 5: 2 + 3 = 5.", "5 + 5 = 10.", "Write 10."],
        point="We can add in any order; 2 + 3 makes 5, and double 5 is 10.", ell="Frame: “2 + 3 + 5 = 10.”", tier2="Use 3 colors of cubes.",
        watch="Adding only 2 numbers (5 or 8). Response: “Touch each number as you add it.”",
        tools=[{"k": "tenframe", "count": 5, "count2": 5}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 5, "+3"], [5, 10, "+5"]]}],
        support=dict(concrete=["Put 2 red, 3 blue and 5 yellow counters on a ten frame.", "2 and 3 fill the top row: 5.", "Full frame: 10."],
                     visual=["Draw a number line 0 to 10.", "Jump 2, then 3, then 5."],
                     say="“2 and 3 make 5. 5 and 5 make 10.”",
                     tools=[{"k": "tenframe", "count": 5, "count2": 5}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 5, "+3"], [5, 10, "+5"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 10, "+4"]]}],
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "bundles", "tens": 1, "ones": 4}, {"k": "partwhole", "whole": 14, "parts": [10, 4]}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 5, "+3"], [5, 10, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [2, 3, 5], "answer": 10}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 5, "count2": 4}, {"k": "partwhole", "whole": 9, "parts": [5, "?"]}, {"k": "counters", "n": 9}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "tenframe", "count": 8, "count2": 5}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[12, 8, "−4"]]}, {"k": "tenframe", "count": 10, "count2": 2}, {"k": "partwhole", "whole": 12, "parts": [4, "?"], "answer": 8}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 5]}, {"k": "barbuilder", "story": "Sara has 8 red pens. Sara has 5 blue pens. Find how many pens in all.", "target": {"mode": "partwhole", "whole": "?", "parts": [8, 5]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 13], "jumps": [[8, 13, "+5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [6, "?"]}, {"k": "barbuilder", "story": "There are 15 dates. Ali eats 6. Find how many dates are left.", "target": {"mode": "partwhole", "whole": 15, "parts": [6, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 9, "−6"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Mona", "value": 7}, {"label": "Omar", "value": 12}], "diff": "?"}, {"k": "barbuilder", "story": "Omar has 12 stickers. Mona has 7 stickers. Find how many more stickers Omar has.", "target": {"mode": "compare", "bars": [{"label": "Mona", "value": 7}, {"label": "Omar", "value": 12}], "diff": "?"}}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 12, "+5"]]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 7]}, {"k": "barbuilder", "story": "9 children are on a bus. 7 more get on. Find how many children are on the bus now.", "target": {"mode": "partwhole", "whole": "?", "parts": [9, 7]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [9, 16], "jumps": [[9, 16, "+7"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [5, "?"]}, {"k": "barbuilder", "story": "There are 14 balloons. 5 pop. Find how many balloons are left.", "target": {"mode": "partwhole", "whole": 14, "parts": [5, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[14, 9, "−5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [6, "?"]}, {"k": "barbuilder", "story": "Huda has 6 books. Huda gets some more. Now Huda has 11 books. Find how many books Huda got.", "target": {"mode": "partwhole", "whole": 11, "parts": [6, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[6, 11, "+5"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 10}, {"label": "Saad", "value": "?"}], "diff": 4}, {"k": "barbuilder", "story": "Bilal has 10 cars. Saad has 4 more cars than Bilal. Find how many cars Saad has.", "target": {"mode": "compare", "bars": [{"label": "Bilal", "value": 10}, {"label": "Saad", "value": "?"}], "diff": 4}}, {"k": "numberline", "from": 0, "to": 20, "marks": [10, 14], "jumps": [[10, 14, "+4"]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 6]}, {"k": "barbuilder", "story": "There are 7 green apples and 6 red apples. Find how many apples in all.", "target": {"mode": "partwhole", "whole": "?", "parts": [7, 6]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [7, 13], "jumps": [[7, 13, "+6"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [4, "?"]}, {"k": "barbuilder", "story": "There are 12 birds. 4 fly away. Find how many birds are left.", "target": {"mode": "partwhole", "whole": 12, "parts": [4, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 12], "jumps": [[12, 8, "−4"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 9]}, {"k": "barbuilder", "story": "Rami has 5 red cubes and 9 blue cubes. Find how many cubes in all.", "target": {"mode": "partwhole", "whole": "?", "parts": [5, 9]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [9, 14], "jumps": [[9, 14, "+5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [8, "?"]}, {"k": "barbuilder", "story": "There are 17 children. 8 are boys. Find how many are girls.", "target": {"mode": "partwhole", "whole": 17, "parts": [8, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [9, 17], "jumps": [[17, 9, "−8"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Lulwa", "value": 9}, {"label": "Asma", "value": 16}], "diff": "?"}, {"k": "barbuilder", "story": "Asma has 16 stickers. Lulwa has 9 stickers. Find how many fewer stickers Lulwa has.", "target": {"mode": "compare", "bars": [{"label": "Lulwa", "value": 9}, {"label": "Asma", "value": 16}], "diff": "?"}}, {"k": "numberline", "from": 0, "to": 20, "marks": [9, 16], "jumps": [[9, 16, "+7"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 8]}, {"k": "barbuilder", "story": "Write the numbers in the bar model. There are 7 red cars and 8 blue cars. Find how many cars in all.", "target": {"mode": "partwhole", "whole": "?", "parts": [7, 8]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 15], "jumps": [[8, 15, "+7"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": ["?", 6]}, {"k": "barbuilder", "story": "Some fish are in a tank. 6 more fish go in. Now there are 13 fish. Find how many fish were in the tank at first.", "target": {"mode": "partwhole", "whole": 13, "parts": ["?", 6]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [7, 13], "jumps": [[13, 7, "−6"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [9, "?"]}, {"k": "barbuilder", "story": "There are 18 cookies. 9 are eaten. Rania writes 18 + 9 = 27. Circle True or False.", "target": {"mode": "partwhole", "whole": 18, "parts": [9, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [9, 18], "jumps": [[18, 9, "−9"]]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [11, 3]}, {"k": "barbuilder", "story": "Write the numbers in the bar model. There are 11 pencils. Ali brings 3 more. Find how many pencils there are now.", "target": {"mode": "partwhole", "whole": "?", "parts": [11, 3]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [11, 14], "jumps": [[11, 14, "+3"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [7, "?"]}, {"k": "barbuilder", "story": "There are 16 cups. 7 cups break. Find how many cups are left.", "target": {"mode": "partwhole", "whole": 16, "parts": [7, "?"]}}, {"k": "numberline", "from": 0, "to": 20, "marks": [9, 16], "jumps": [[16, 9, "−7"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}),
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "bundles", "tens": 1, "ones": 4}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "tenframe", "count": 5, "count2": 5}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 5, "+3"], [5, 10, "+5"]]}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [5, 4]}, {"k": "partwhole", "whole": 9, "parts": [5, "?"]}),
        ({"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}),
    ],
    "ido": [
        ({"k": "cube", "towers": [8, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 5]}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [6, "?"]}),
        ({"k": "cube", "towers": [7, 12]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mona", "value": 7}, {"label": "Omar", "value": 12}], "diff": "?"}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [9, 7]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 7]}),
        ({"k": "cube", "towers": [5, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [5, "?"]}),
        ({"k": "cube", "towers": [6, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [6, "?"]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 10}, {"label": "Saad", "value": "?"}], "diff": 4}, {"k": "tenframe", "count": 10, "count2": 4}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [7, 6]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 6]}),
        ({"k": "cube", "towers": [4, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [4, "?"]}),
        ({"k": "cube", "towers": [5, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 9]}),
        ({"k": "cube", "towers": [8, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [8, "?"]}),
        ({"k": "cube", "towers": [9, 16]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Lulwa", "value": 9}, {"label": "Asma", "value": 16}], "diff": "?"}),
        ({"k": "cube", "towers": [7, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 8]}),
        ({"k": "counters", "n": 13}, {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": ["?", 6]}),
        ({"k": "cube", "towers": [9, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [9, "?"]}),
    ],
    "exit": [
        ({"k": "cube", "towers": [11, 3]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [11, 3]}),
        ({"k": "cube", "towers": [7, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [7, "?"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 4 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 + 3 + 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 5, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[8, 10, '+2'], [10, 13, '+3']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[12, 8, '−4']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show how many pens with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 after the steps: 8 + 5 = 13 pens', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [8, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dates on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 15 − 6 = 9 dates', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 15, 'parts': [6, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 after the steps: 12 − 7 = 5 more stickers', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Mona', 'value': 7}, {'label': 'Omar', 'value': 12}], 'diff': '?'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show how many children with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 after the steps: 9 + 7 = 16 children', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [9, 7]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many balloons on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 14 − 5 = 9 balloons', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 14, 'parts': [5, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many books on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 after the steps: 6 + ? = 11 · ? = 5 books', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 11, 'parts': [6, '?']}),
        dict(mode='hold_up', card='number', prompt='Show how many cars with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 after the steps: 10 + 4 = 14 cars', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Bilal', 'value': 10}, {'label': 'Saad', 'value': '?'}], 'diff': 4}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show how many apples with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 after the steps: 7 + 6 = 13 apples', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [7, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many birds on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: 12 − 4 = 8 birds', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 12, 'parts': [4, '?']}),
        dict(mode='hold_up', card='number', prompt='Show how many cubes with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 after the steps: 5 + 9 = 14 cubes', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [5, 9]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many are girls on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 17 − 8 = 9 girls', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 17, 'parts': [8, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 after the steps: 16 − 9 = 7 fewer', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Lulwa', 'value': 9}, {'label': 'Asma', 'value': 16}], 'diff': '?'}),
        dict(mode='hold_up', card='number', prompt='Show how many cars with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: whole ?, parts 7 and 8 · 7 + 8 = 15 cars', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [7, 8]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many fish on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 after the steps: ? + 6 = 13 · ? = 7 fish', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 13, 'parts': ['?', 6]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A part is missing, so subtract: 18 − 9 = 9 cookies.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 18, 'parts': [9, '?']}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show how many pencils with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 after the steps: whole ?, parts 11 and 3 · 11 + 3 = 14 pencils', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [11, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 16 − 7 = 9 cups', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 16, 'parts': [7, '?']}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve, the same as G2. Every story here gets its
# lines from the automatic pass (lessons.py, defs/_wordprob.auto): G1 class echo, M12 for missing numbers ----------
import defs._wordprob as WP  # noqa: E402
WP.learn(L, "g1", "Read, Circle, Draw, Write, Solve.<br>? on the whole: add.<br>? on a part: subtract.")
WP.vpics(L)
