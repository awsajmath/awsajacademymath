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
    dict(q=f'Count. How many?{vis(svg.frames(1, 4, cell=20))}{big("{B}")}', a="14", slide="1 full ten frame and 4 more. How many?", strand="Place value", when="last term"),
    dict(q=f'Count the sides.{vis(svg.triangle())}{big("{B}")}', a="3", slide="How many sides does a triangle have?", strand="Shape", when="last term"),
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
        dict(q=f'Complete the part-whole model.{vis(svg.part_whole(9, [5, None], r=30, gap=30))}', a="4", slide="The whole is 9. One part is 5. What is the other part?"),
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
        dict(prompt="Sara has 8 red pens. Sara has 5 blue pens. How many pens in all?", svg=bm("?", [8, 5], W=BW), work=EQ(8, "+", 5), a="8 + 5 = 13 pens",
             notes="DO: Read it twice. ASK: “What do we know?” (8 red, 5 blue.) “What do we want?” (in all.) The whole is missing: add. 8 + 5 = 13."),
        dict(prompt="There are 15 dates. Ali eats 6. How many dates are left?", svg=bm(15, [6, "?"], W=BW), work=EQ(15, "−", 6), a="15 − 6 = 9 dates",
             notes="ASK: “Is 15 the whole or a part?” (the whole.) A part is missing: subtract. 15 − 6 = 9. Check: 9 + 6 = 15."),
        dict(prompt="Omar has 12 stickers. Mona has 7 stickers. How many more stickers does Omar have?", svg=cmp("Mona", 7, "Omar", 12, W=BW), work=EQ(12, "−", 7),
             a="12 − 7 = 5 more stickers", notes="SAY: “Compare: one bar for each child.” Point to the dashed gap. “How many more is the difference. Subtract: 12 − 7 = 5.”"),
    ],
    wedo=[
        dict(prompt="9 children are on a bus. 7 more get on. How many children are on the bus now?", svg=bm("?", [9, 7], W=BW), work=EQ(9, "+", 7), a="9 + 7 = 16 children",
             notes="Partners: A reads, B points to the ?. ASK: “Whole or part missing?” (whole.) Add. Make 10: 9 + 1 + 6."),
        dict(prompt="There are 14 balloons. 5 pop. How many balloons are left?", svg=bm(14, [5, "?"], W=BW), work=EQ(14, "−", 5), a="14 − 5 = 9 balloons",
             notes="ASK: “What is the whole?” (14.) A part is missing: subtract. Count back on a number line: 14, 13 ... 9."),
        dict(prompt="Huda has 6 books. Huda gets some more. Now Huda has 11 books. How many books did Huda get?", svg=bm(11, [6, "?"], W=BW), work=fr("6 + {B} = 11"),
             a="6 + ? = 11 · ? = 5 books", notes="SAY: “The ? is in the middle of the story.” ASK: “Is 11 the whole?” (yes.) A part is missing: 11 − 6 = 5."),
        dict(prompt="Ben has 10 cars. Sam has 4 more cars than Ben. How many cars does Sam have?", svg=cmp("Ben", 10, "Sam", "?", diff=4, W=BW, wb=14), work=EQ(10, "+", 4),
             a="10 + 4 = 14 cars", notes="ASK: “Who has more?” (Sam.) Sam's bar is Ben's bar and 4 more. Add: 10 + 4 = 14."),
    ],
    youdo=[
        dict(stars=1, prompt="There are 7 green apples and 6 red apples. How many apples in all?", svg=bm("?", [7, 6], W=BW), work=fr("? = {B}"), a="7 + 6 = 13 apples"),
        dict(stars=1, prompt="There are 12 birds. 4 fly away. How many birds are left?", svg=bm(12, [4, "?"], W=BW), work=fr("? = {B}"), a="12 − 4 = 8 birds"),
        dict(stars=1, prompt="Rami has 5 red cubes and 9 blue cubes. How many cubes in all?", svg=bm("?", [5, 9], W=BW), work=fr("? = {B}"), a="5 + 9 = 14 cubes"),
        dict(stars=2, prompt="There are 17 children. 8 are boys. How many are girls?", svg=bm(17, [8, "?"], W=BW), work=fr("? = {B}"), a="17 − 8 = 9 girls"),
        dict(stars=2, prompt="Ana has 16 stickers. Lin has 9 stickers. How many fewer stickers does Lin have?", svg=cmp("Lin", 9, "Ana", 16, W=BW), work=fr("? = {B}"),
             a="16 − 9 = 7 fewer"),
        dict(stars=2, prompt="Write the numbers in the bar model. There are 7 red cars and 8 blue cars. How many cars in all?", svg=bm(None, [None, None], widths=[7, 8], W=BW),
             work=fr("? = {B}"), a="whole ?, parts 7 and 8 · 7 + 8 = 15 cars"),
        dict(stars=3, prompt="Some fish are in a tank. 6 more fish go in. Now there are 13 fish. How many fish were in the tank at first?", svg=bm(13, ["?", 6], W=BW),
             work=fr("? = {B}"), a="? + 6 = 13 · ? = 7 fish"),
        dict(stars=3, prompt="There are 18 cookies. 9 are eaten. Tiny writes 18 + 9 = 27. Circle True or False.", svg=bm(18, [9, "?"], W=BW), work=TF + EQ(18, "−", 9),
             a="False. A part is missing, so subtract: 18 − 9 = 9 cookies."),
    ],
    exit=[
        dict(wide=True, prompt="Write the numbers in the bar model. There are 11 pencils. Ali brings 3 more. How many pencils are there now?", svg=bm(None, [None, None], widths=[11, 3], W=360),
             work=fr("? = {B}"), a="whole ?, parts 11 and 3 · 11 + 3 = 14 pencils"),
        dict(wide=True, prompt="There are 16 cups. 7 cups break. How many cups are left?", svg=bm(16, [7, "?"], W=360), work=fr("? = {B}"), a="16 − 7 = 9 cups"),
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
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (whole missing and part missing). Leave the start-unknown fish and Tiny until secure.</p>""",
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
    _gd(intro="In this problem we compare Omar and Mona.", steps=["Draw 2 bars: Mona 7, Omar 12.", "Find the gap.", "How many more: subtract.", "12 − 7 = 5."],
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
    _gd(intro="In this problem Sam has 4 more cars than Ben.", steps=["Ben's bar: 10.", "Sam's bar: 10 and 4 more.", "Add: 10 + 4 = 14."], tools=[CMPT("Ben", 10, "Sam", "?", diff=4)],
        point="Compare: Sam's bar is Ben's 10 and 4 more, so we add to find the bigger amount.", say="“Who has more?”", student="“Sam has 14 cars.”", ell="Frame: “Sam has 4 more than Ben.”", tier2="Make a tower of 10, then add 4 cubes.", watch="Writing 6 (subtracts). Response: “Sam has more. Add.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find how many apples in all.", steps=["Parts: 7 and 6.", "Whole missing: add.", "7 + 6 = 13."], tools=[BAR("?", [7, 6])],
        point="★ The 2 parts are known and the whole is missing, so we add the parts.", tell="“In all: add the parts.”", ell="Frame: “The whole is 13.”", tier2="Use cubes in 2 colors.", watch="Writing 12. Response: “Make 10: 7 + 3, then 3 more.”"),
    _gd(intro="In this problem some birds fly away.", steps=["The whole is 12.", "One part is 4.", "Subtract: 12 − 4 = 8."], tools=[BAR(12, [4, "?"])],
        point="★ The whole is 12 and 4 fly away, so the part left is 12 − 4.", tell="“Fly away: they leave. Subtract.”", ell="Gesture “fly away”.", tier2="Count back 4 on a number line.", watch="Writing 16. Response: “A part is missing. Subtract.”"),
    _gd(intro="In this problem we find how many cubes in all.", steps=["Parts: 5 and 9.", "Whole missing: add.", "5 + 9 = 14."], tools=[BAR("?", [5, 9])],
        point="★ The 2 parts are known and the whole is missing, so we add the parts.", tell="“Start with the bigger number: 9, then count on 5.”", ell="Frame: “5 add 9 is 14.”", tier2="Two ten frames.", watch="Writing 13. Response: “Count on again: 10, 11, 12, 13, 14.”"),
    _gd(intro="In this problem we find how many girls.", steps=["The whole is 17 children.", "One part is 8 boys.", "Subtract: 17 − 8 = 9."], tools=[BAR(17, [8, "?"])],
        point="★★ 17 children is the whole; boys and girls are the parts, so girls = 17 − 8.", tell="“Children is the whole. Boys and girls are the parts.”", ell="Teach boys, girls, children.", tier2="Use 17 counters in 2 colors.", watch="Writing 25. Response: “17 is all the children. Subtract.”"),
    _gd(intro="In this problem we find how many fewer stickers Lin has.", steps=["Lin's bar: 9. Ana's bar: 16.", "Find the gap.", "Subtract: 16 − 9 = 7."], tools=[CMPT("Lin", 9, "Ana", 16)],
        point="★★ The bars start together; the gap from 9 to 16 is how many fewer, so we subtract.", tell="“Fewer is still the gap. Subtract.”", ell="Teach “fewer” with 2 towers.", tier2="Line up 9 and 16 cubes.", watch="Writing 25. Response: “How many fewer is the gap.”"),
    _gd(intro="In this problem we write the numbers in the bar model.", steps=["Write 7 and 8 in the parts.", "Write ? in the whole.", "Add: 7 + 8 = 15."], tools=[BAR("?", [7, 8])],
        point="★★ Each number in the story is a part or the whole; red and blue cars are parts, so the ? is the whole.", tell="“Parts go on the bottom. The ? goes on top.”", ell="Frame: “The parts are 7 and 8.”", tier2="Give the numbers on sticky notes to place.",
        watch="Putting 7 on top. Response: “The top is all the cars.”"),
    _gd(intro="In this problem we find how many fish were there at first.", steps=["The whole is 13 (now).", "One part is 6 (went in).", "The first part is missing: 13 − 6 = 7."], tools=[BAR(13, ["?", 6])],
        point="★★★ The start is missing, but it is still a part: 13 is the whole and 6 is a part, so 13 − 6.", tell="“The ? is at the start of the story.”", ell="Teach “at first”.", tier2="Act it out with 13 counters: take 6 off.",
        watch="Writing 19 (adds). Response: “13 is all the fish now. Find the part.”", reveals="Solves a start-unknown story. Skip if overloaded."),
    _gd(intro="In this problem Tiny writes 18 + 9 = 27. Is Tiny right?", steps=["The whole is 18.", "9 are eaten: a part.", "A part is missing: subtract.", "Circle False. 18 − 9 = 9."], tools=[BAR(18, [9, "?"])],
        point="★★★ 18 is the whole, so the ? is a part and must be less than 18: subtract, not add.", tell="“Can 27 cookies be left from 18?”", ell="Frame: “Tiny is wrong. 18 take away 9 is 9.”", tier2="Act it out with counters.",
        watch="Circling True. Response: “Eaten means fewer are left.”", reveals="Chooses the operation from the model. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw the bar model and add.", steps=["Parts: 11 and 3.", "Whole missing: add.", "11 + 3 = 14."], tools=[BAR("?", [11, 3])],
        point="The 2 amounts are parts and the total is the whole, so we add.", reveals="Parts 11 and 3, 14 pencils.", ell="Read the story aloud.", tier2="Allow cubes.", watch="Putting 11 on top. Note it for tomorrow."),
    _gd(intro="In this problem some cups break.", steps=["The whole is 16.", "One part is 7.", "Subtract: 16 − 7 = 9."], tools=[BAR(16, [7, "?"])],
        point="16 is the whole and 7 break, so the part left is 16 − 7.", reveals="16 − 7 = 9.", ell="Read the story aloud.", tier2="Allow a number line.", watch="Writing 23 (adds). Note it for tomorrow."),
]): p["guide"] = g
