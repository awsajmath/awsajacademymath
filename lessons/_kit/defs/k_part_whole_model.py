"""Kindergarten · Part-whole model.
Sources: WRM Y1 Autumn Block 2 Step 2 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big part-whole (cherry) models with counters,
animals or numbers, turned in all 4 directions. Still no + or = sentence (that is Step 3)."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_w11 import crow
from defs._k_w10 import pwm, many, pps, pps1, wps, there_are, tower, RED, YEL, BLU, PNK

C = lambda n, col=RED: ("c", n, col)


def three(*models, gap=26):
    """2 or 3 small models: 2 side by side, a third one centered underneath."""
    row = svg.side_by_side(*models[:2], gap=gap)
    if len(models) > 2:
        import re
        W = float(re.search(r'width="([\d.]+)"', row).group(1)); m = models[2]
        w = float(re.search(r'width="([\d.]+)"', m).group(1)); h = float(re.search(r'height="([\d.]+)"', m).group(1))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', m); vb = re.search(r'viewBox="([^"]+)"', m).group(1)
        m = svg._svg(W, h, f'<svg x="{(W-w)/2}" y="0" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')
        out = svg.stack(row, m, gap=12)
    else:
        out = row
    return out.replace('<svg ', '<svg data-write="1" ', 1)


L = dict(
    id="K_Part_whole_model", warm_h=30, check_h=48,
    tools=["counters", "cube", "tenframe", "dots"],
    grade="Kindergarten",
    title="Part-whole model",
    ican="I can show the parts and the whole in a part-whole model.",
    ccss="K.OA.A.3",
    wrm="WRM Year 1 · Autumn Block 2 · Step 2",
    warm_domains=["Order", "Words", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">5, 6, 7, {SBOX}</p>', a="8", slide="5, 6, 7, ___"),
             high=dict(q=f'Count back.<p class="big">10, 9, 8, {SBOX}</p>', a="7", slide="10, 9, 8, ___")),
        dict(low=dict(q=f'Circle the number <b>five</b>.{choices([3, 5, 8])}', a="5", slide="Which number is five: 3, 5 or 8?"),
             high=dict(q=f'Circle the number <b>twelve</b>.{choices([20, 12, 2])}', a="12", slide="Which number is twelve: 20, 12 or 2?")),
        dict(low=dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the triangle (2nd shape)", slide="Circle the triangle."),
             high=dict(q=f'Circle the <b>2</b> squares.<div class="vis">{wshapes("square_s", "rect", "square")}</div>', a="the 1st and 3rd shapes", slide="Circle the 2 squares.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> line.<div class="vis">{wlines(200, 100)}</div>', a="the bottom line", slide="Circle the shorter line."),
             high=dict(q=f'Circle the <b>longest</b> line.<div class="vis">{wlines(200, 120, 160)}</div>', a="the top line", slide="Circle the longest line.")),
    ],
    prereq=[
        dict(q=f'How many counters?<div class="vis">{crow(6)}</div><p class="big">{SBOX}</p>', a="6", slide="How many counters are there?"),
        dict(q=f'How many are <b>yellow</b>?<div class="vis">{crow(4, 3)}</div><p class="big">{SBOX}</p>', a="3", slide="How many counters are yellow?"),
        dict(q=f'4 red. 3 yellow. The whole is<div class="vis">{crow(4, 3, split=True)}</div><p class="big">{SBOX}</p>', a="7", slide="4 is a part. 3 is a part. The whole is ___"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "some of it"), ("part-whole model", "a picture of the parts and the whole")],
        svg=svg.side_by_side(pwm(None, None, None, labels=True, r=56), pwm(C(5), C(3), C(2, YEL), r=56, write=False), gap=50),
        rule="The whole goes in one circle. Each part goes in its own circle. The parts join to make the whole.",
        stem="___ is a part. ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="5 animals: 3 dogs and 2 cats.", svg=pwm(None, many("dog", 3), many("cat", 2), r=60, write=False),
             work=wps(), a="5 is the whole. 3 is a part. 2 is a part.",
             notes="DO: Put 5 toy animals in the whole circle. Move the dogs to one part and the cats to the other. SAY: '3 is a part. 2 is a part. The whole is 5.' Write 5 in the whole. Say it whole first too: '5 is the whole.'"),
        dict(prompt="7 cubes. Show 3 ways.", svg=three(pwm(7, 1, 6, r=40), pwm(7, 5, 2, r=40), pwm(7, 3, 4, r=40)),
             work=f'<p class="frame">The whole is always {BOX}.</p>', a="1 and 6, 5 and 2, 3 and 4. The whole is always 7.",
             notes="DO: Put 7 cubes in the whole. 'Show me 1 is a part and 6 is a part.' Move them. 'Have you still got 7?' Repeat for 5 and 2, then 3 and 4. SAY: 'The parts change. The whole stays 7.'"),
    ],
    wedo=[
        dict(prompt="Complete the model and the sentences.", svg=pwm(None, C(2), C(4)),
             work=pps(), a="2 is a part. 4 is a part. The whole is 6.",
             notes="ASK: 'Which circles are the parts? How many in each? How many altogether?' Students draw 6 counters in the whole, then say the stem."),
        dict(prompt="Tiny says the whole is always on top. Where is the whole?", svg=pwm(C(5), C(4), C(1), orient="left", hl=True, write=False),
             work=yes_no() + f'<p class="frame">The whole is {BOX}.</p>', a="No, Tiny is wrong. The whole is on the left: 5. 4 is a part. 1 is a part.",
             notes="ASK: 'Which circle holds all of them? That is the whole.' Point along the lines: both parts join to it. 'The whole can be on the side.'"),
        dict(prompt="Where is the whole now?", svg=pwm(8, 7, 1, orient="up", hl=True, write=False),
             work=pps(), a="7 is a part. 1 is a part. The whole is 8.",
             notes="Turn a real model upside down. ASK: 'Where do the 2 lines join? That is the whole.' Partners say: '7 is a part. 1 is a part. The whole is 8.'"),
        dict(prompt="The whole is 4. Find 3 ways.", svg=three(pwm(4, 3, None, r=40), pwm(4, 2, None, r=40), pwm(4, 4, None, r=40)),
             work='<p class="frame">Write the missing parts.</p>', a="1, 2, 0 (4 and 0: zero is a part)",
             notes="Use 4 real counters. ASK: '3 is a part. How many in the other part?' Last one: '4 is a part. What is left?' (none, 0). SAY: 'Zero can be a part.'"),
    ],
    youdo=[
        dict(stars=1, prompt="There are 6 bugs altogether.", svg=pwm(None, many("bee", 5), many("ant", 1), r=58, write=False),
             work=there_are("There are {B} bees and {B} ant.") + f'<p class="frame">The whole is {BOX}.</p>', a="5 bees and 1 ant. The whole is 6."),
        dict(stars=1, prompt="Draw counters in the whole.", svg=pwm(None, C(1), C(2)),
             work=pps(), a="1 is a part. 2 is a part. The whole is 3."),
        dict(stars=1, prompt="Draw counters in the whole.", svg=pwm(None, C(3), C(3)),
             work=pps(), a="3 is a part. 3 is a part. The whole is 6."),
        dict(stars=2, prompt="The whole is on the side. Complete it.", svg=pwm(None, C(2), C(6), orient="left"),
             work=wps(), a="8 is the whole. 2 is a part. 6 is a part."),
        dict(stars=2, prompt="The whole is at the bottom. Complete it.", svg=pwm(None, 5, 4, orient="up", write=False),
             work=pps(), a="5 is a part. 4 is a part. The whole is 9."),
        dict(stars=2, prompt="Complete the model and the sentences.", svg=pwm(None, 4, 4, write=False),
             work=pps(), a="4 is a part. 4 is a part. The whole is 8."),
        dict(stars=3, prompt="The whole is 5. Complete it in 3 different ways.", svg=three(pwm(5, None, None, r=40), pwm(5, None, None, r=40), pwm(5, None, None, r=40, orient="left")),
             work=f'<p class="frame">The whole is always 5.</p>', a="Any 3 different, e.g. 1 and 4, 2 and 3, 5 and 0."),
        dict(stars=3, prompt="Tiny says: 7 is a part. 2 is a part. The whole is 5. Is Tiny right?", svg=pwm(5, 7, 2, write=False),
             work=yes_no() + f'<p class="frame">The whole is {BOX}.</p>', a="No. A part cannot be bigger than the whole. The whole is 9."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the model and the sentences. The parts are 3 and 5.", svg=pwm(None, 3, 5, write=False),
             work=pps(), a="3 is a part. 5 is a part. The whole is 8."),
        dict(wide=True, prompt="The whole is 6. Complete 2 different models.", svg=three(pwm(6, None, None, r=42), pwm(6, None, None, r=42)),
             work='<p class="frame">Write the parts in the circles.</p>', a="Any 2 different, e.g. 1 and 5, 4 and 2 (6 and 0 too)."),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 2 · Part-whole model"
L["guide_url"] = "https://drive.google.com/file/d/1CGJiNQmwz2hMTv9l7my9Y056bcDNl-lX/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The part-whole model is a picture of a whole split into 2 parts: “___ is a part. ___ is a part. The whole is ___.” (or start with the whole).</p>
<div class="dnm"><b>Do not miss:</b> the whole is the circle both parts join to, wherever it is. A part is never bigger than the whole.</div>
<h4>Key model</h4><p>Part-whole (cherry) model with real counters or objects placed in the circles.</p>
<h4>Avoid</h4><p>Any + or = sentence (Step 3). Do not always draw the whole on top.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: order, number words, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a group to 10.</li><li>Count one part of a group.</li><li>Parts and whole (Step 1): 4 and 3, the whole is 7.</li></ul>
<div class="dnm"><b>Gate:</b> if “part” and “whole” are not secure, stay on Step 1. Run the TA pre-teach: place 2 number pieces on top of the whole to make 9.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = some of it</li><li><b>part-whole model</b> = a picture of the parts and the whole</li></ul>
<h4>Teacher words</h4><ul><li>“Which circle is the whole? Which are the parts?”</li><li>“Have you still got 7?”</li><li>“Where is the whole now?”</li><li>“How many different ways can you split it?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the circles: whole, part, part.</li><li>Put a known whole (5 animals) in the model.</li><li>Move the parts out and say the stem.</li><li>Split one whole (7 cubes) several ways.</li></ol>
<h4>Watch for</h4><ul><li><b>Confuses which circle is the whole:</b> “All of them go in the whole.”</li><li><b>Miscounts a circle:</b> “Point to each one and count.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the whole, partner B points to the parts and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Whole must be on top:</b> “Which circle holds all of them? That is the whole.” Turn the model.</li><li><b>Thinks only one split exists:</b> “Show me a different way.”</li></ul>
<h4>If stuck</h4><p>Turn a real laminated model so the whole is not on top and ask again: “Where is the whole?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a laminated part-whole model and counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: name whole and parts, complete one model, say the stem. Leave the turned models and the “3 ways” / Tiny problems until one model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Parts 3 and 5: the whole is 8. Shows: reads the model, says the stem.</li><li>The whole is 6: 2 different models (1 and 5, 4 and 2, 6 and 0...). Shows: finds more than one split.</li></ul>
<h4>Show call</h4><p>Show a model with the whole at the bottom (6 and 3 on top, 9 below): “Where is the whole? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a part. ___ is a part. The whole is ___.” “___ is the whole.”</p><h4>Support</h4><p>Counters on the tables. Students can put real counters in the printed circles before they draw or write.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: point along a 0 to 20 number track for order; say the number word together, then find it; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Count a group one by one.", say="“Touch and count.”", ell="Frame: “There are ___ counters.” Choral, then partner.",
        tier2="Give 6 real counters to slide as they count.", watch="Counting a counter twice. Response: “Touch each one once.”"),
    _gd(point="Count one part of a group.", say="“How many are yellow?”", ell="Point to yellow, say “yellow”, students repeat.",
        tier2="Cover the red with a card.", watch="Counting all 7. Response: “Only the yellow. Touch the yellow.”"),
    _gd(point="Two parts join to make the whole (Step 1).", say="“4 is a part. 3 is a part. What is the whole?”", ell="Frame: “The whole is ___.” Sweep both hands round all the counters.",
        tier2="Count the red, then keep counting the yellow: 5, 6, 7.", watch="Writing 4 or 3. Response: “The whole is all of them. Count them all.”",
        stuck="Gate: if part and whole are not secure, stay on Step 1 and run the TA pre-teach."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The part-whole model shows a whole and its 2 parts.",
                       ell="Pre-teach 3 words: whole, part, part-whole model. Point to each circle and name it; students echo.",
                       student="“___ is a part. ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: put all the counters in the whole, then move them out into the parts. Keep a laminated model on the desk.")
for p, g in zip(L["ido"], [
    _gd(point="Read a whole into the model, then split it.", say="“All 5 animals are the whole. The dogs are a part. The cats are a part.”", student="“5 is the whole. 3 is a part. 2 is a part.”",
        steps="1. Put all of them in the whole. 2. Move each group to a part. 3. Count each circle. 4. Say the stem.",
        ell="Point and name: dog, cat, animals. Students repeat.", tier2="Use real toy animals on a laminated model.",
        watch="Putting a number in the wrong circle. Response: “All of them go in the whole.”"),
    _gd(point="One whole splits many ways.", say="“Have you still got 7?”", student="“The parts change. The whole is still 7.”",
        ell="Frame: “1 is a part. 6 is a part. The whole is 7.” Choral for each model.", tier2="Students move 7 real cubes between the part circles.",
        watch="Thinking only one split is right. Response: “Show me a different way. Is it still 7?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Draw the whole from the parts.", say="“How many altogether?”", ell="Frame: “2 is a part. 4 is a part. The whole is 6.”",
        tier2="Put 2 and 4 real counters in the parts, then slide them all up into the whole.", watch="Drawing 4 in the whole. Response: “The whole holds both parts. Count them all.”"),
    _gd(point="The whole is not always on top.", say="“Which circle holds all of them?”", student="“Tiny is wrong. The whole is 5.”",
        ell="Teach “on top” and “on the side” with gestures. Thumbs down for Tiny.", tier2="Forced choice: point to 2 circles: “Is this the whole or a part?”",
        watch="Saying the top circle is the whole. Response: “Where do the lines join? That is the whole.”"),
    _gd(point="The whole can be at the bottom.", say="“Where do the 2 lines join?”", student="“7 is a part. 1 is a part. The whole is 8.”",
        ell="Teach “bottom” by pointing. Frame: “The whole is at the bottom.”", tier2="Turn a real laminated model upside down while they watch.",
        watch="Calling 7 the whole because it is on top. Response: “Is 7 all of them? Count 7 and 1.”"),
    _gd(point="Find the missing part; zero can be a part.", say="“3 is a part. How many in the other part?”", student="“4 is a part. 0 is a part. The whole is 4.”",
        ell="Show an empty hand for “zero”. Frame: “3 and ___ make 4.”", tier2="Use 4 real counters: put 3 in a part, move the rest.",
        watch="Writing 4 in the last part. Response: “4 are used. How many are left? 0.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the parts from pictures; find the whole.", steps="1. Count the bees: 5. 2. Count the ants: 1. 3. Count all the bugs: 6. 4. Write 6 in the whole.",
        tell="“Bees are one part. The ant is the other part. All the bugs are the whole.”", ell="Point and name: bee, ant, bugs. Frame: “There are 5 bees and 1 ant.”",
        tier2="Tick each bug as you count it.", watch="Writing 5 in the whole. Response: “Count the ant too.”"),
    _gd(point="Draw counters in the whole.", steps="1. Count each part. 2. Draw the same counters in the whole. 3. Count the whole: 3. 4. Write the stem.",
        tell="“Draw every counter from both parts in the whole.”", ell="Frame: “1 is a part. 2 is a part. The whole is 3.”",
        tier2="Put real counters on the parts, then slide them up.", watch="Drawing only 2. Response: “Look at both parts.”"),
    _gd(point="Draw counters in the whole.", steps="1. Count each part: 3 and 3. 2. Draw 6 in the whole. 3. Write the stem.",
        tell="“Both parts are 3. Draw them all in the whole.”", ell="Partners say the stem before they write.",
        tier2="Use real counters on the printed model.", watch="Writing 3 as the whole (same parts). Response: “3 and 3. Count them all: 6.”"),
    _gd(point="★★ The whole on the side.", steps="1. Find the circle the lines join: the whole. 2. Count each part: 2 and 6. 3. Draw 8 in the whole. 4. Write the stem.",
        tell="“The whole is the circle the 2 lines join. It is on the side.”", ell="Frame: “8 is the whole.” Point to the side circle.",
        tier2="Turn the sheet so the whole is on top, then turn it back.", watch="Drawing in a part circle. Response: “Where do the lines join?”"),
    _gd(point="★★ The whole at the bottom, with numbers.", steps="1. Find where the lines join: the bottom circle. 2. The parts are 5 and 4. 3. Count on from 5: 6, 7, 8, 9. 4. Write 9 in the whole.",
        tell="“The whole is at the bottom this time.”", ell="Frame: “5 is a part. 4 is a part. The whole is 9.”",
        tier2="Show 5 and 4 with real counters, then join them.", watch="Writing 5 or 4 at the bottom. Response: “The whole is all of them: 5 and 4.”"),
    _gd(point="★★ Parts as numbers: find the whole.", steps="1. The parts are 4 and 4. 2. Count on from 4: 5, 6, 7, 8. 3. Write 8 in the whole. 4. Write the stem.",
        tell="“Start at one part and count on.”", ell="Frame: “The whole is ___.” Say it to a partner.",
        tier2="Draw 4 and 4 dots, then count them all.", watch="Writing 44 or 0. Response: “Join the parts. How many altogether?”"),
    _gd(point="★★★ One whole, 3 different splits.", steps="1. Take 5 counters. 2. Split them into 2 parts. 3. Write the parts. 4. Make a new split for the next model.",
        tell="“Each model must be different. Count: is it still 5?”", ell="Frame: “___ is a part. ___ is a part. The whole is 5.”",
        tier2="Move 5 real counters between the 2 part circles.", watch="Parts that do not make 5 (like 3 and 3). Response: “Count both parts. Is it 5?”",
        reveals="Sees many splits of one whole. Skip if overloaded."),
    _gd(point="★★★ A part is never bigger than the whole.", steps="1. Look at the parts: 7 and 2. 2. Is 7 bigger than 5? Yes. 3. Tiny is wrong. 4. Count 7 and 2: the whole is 9.",
        tell="“The whole is all of it. A part cannot be bigger.”", ell="Thumbs down for wrong. Frame: “Tiny is wrong. The whole is ___.”",
        tier2="Build 7 and 2 with cubes: can the whole be only 5?", watch="Agreeing with Tiny. Response: “Have you still got 7 in the whole?”",
        reveals="Knows the whole is the biggest. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read a model and say the stem.", reveals="Finds the whole (8) from parts 3 and 5.", ell="Read the question aloud; point to the parts and the whole.",
        tier2="Read aloud; allow counters.", watch="Writing 3 or 5 as the whole. Note it; do not correct during the exit ticket."),
    _gd(point="Split one whole 2 ways.", reveals="Finds more than one split of 6 (1 and 5, 4 and 2, 6 and 0).", ell="Teach “different” before they start: 2 models that are not the same.",
        tier2="Read aloud; allow 6 counters.", watch="Same split twice, or parts that do not make 6. Note it for tomorrow."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, K cap 4) ----------
from defs._yb22 import add_intros, add_tools, big_boxes, warm_text, warm_guide
from defs._w07_k import objs

L["student_intro"] = "In this lesson we will find the parts and the whole in a part-whole model."
L["warm4"] = [
    dict(q=f'How many stars?<div class="vis">{objs("star", 6, per=3, s=40)}</div><p class="big">{BOX}</p>', a="6", slide="How many stars?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the triangle (2nd shape)", slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
    dict(q=f'5, 6, 7, ? Circle.{choices([8, 9])}', a="8", slide="5, 6, 7, ___ : 8 or 9?", strand="Order", when="last week", calc=False),
    dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(200, 110)}</div>', a="the top line", slide="Circle the longer line.", strand="Length", when="last month", calc=False),
]
warm_text(L, "count objects (fluency), shape (last term), numbers in order (last week), length (last month)")
L["warm_guide"] = warm_guide("Touch and count each star once; trace each shape; count on from 5 on fingers; lay a cube train along each line.")
add_intros(L,
    prereq=["In this problem we count the counters.", "In this problem we count the yellow counters.", "In this problem we find the whole: 4 and 3."],
    ido=["In this problem we sort 5 animals into 2 parts.", "In this problem we split 7 cubes in 3 ways."],
    wedo=["In this problem we draw the whole: 2 and 4.", "In this problem we find the whole on the side.",
          "In this problem we find the whole at the bottom.", "In this problem we find 3 ways to split 4."],
    youdo=["In this problem we find the parts and the whole: bees and ants.", "In this problem we draw the whole: 1 and 2.",
           "In this problem we draw the whole: 3 and 3.", "In this problem we find the whole on the side.",
           "In this problem we find the whole at the bottom.", "In this problem we find the whole: 4 and 4.",
           "In this problem we split 5 in 3 ways.", "In this problem we check Tiny's model."],
    exit=["In this problem we find the whole: 3 and 5.", "In this problem we split 6 in 2 ways."])
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
add_tools(L, "prereq", [[{"k": "counters", "n": 6}], [{"k": "counters", "n": 7}], [PW(7, 4, 3)]])
add_tools(L, "ido", [[PW(5, 3, 2)], [PW(7, 1, 6), {"k": "counters", "n": 7}]])
add_tools(L, "wedo", [[PW(6, 2, 4)], [PW(5, 4, 1)], [PW(8, 7, 1)], [PW(4, 3, 1)]])
add_tools(L, "youdo", [[PW(6, 5, 1)], [PW(3, 1, 2)], [PW(6, 3, 3)], [PW(8, 2, 6)], [PW(9, 5, 4)], [PW(8, 4, 4)], [PW(5, 1, 4)], [PW(9, 7, 2)]])
add_tools(L, "exit", [[PW(8, 3, 5)], [PW(6, 1, 5)]])
# K cap 4 pages and a half-page exit: one model per exit problem; the 3-model We Do stays on the slides
L["exit"][1] = dict(wide=True, prompt="The whole is 6. 2 is a part. Find the other part.", svg=pwm(6, 2, None, write=False),
                    work=f'<p class="frame">The other part is {BOX}.</p>', a="4", guide=L["exit"][1]["guide"])
L["exit"][1]["guide"] = _gd(intro="In this problem we find a missing part.", point="Whole 6, part 2: the other part is 4, because 2 and 4 make 6.",
                            reveals="Uses the whole and one part to find the other part.", ell="Read it aloud. Point to the whole and the part.",
                            tier2="Allow 6 counters: move 2 to one part.", watch="Writing 8 (added 6 and 2). Note it; reteach: a part is smaller than the whole.",
                            tools=[PW(6, 2, 4)])
L["wedo"].pop(3)
big_boxes(L)
# layout (K cap 4): students write the numbers in the circles of the model; the stem is said aloud (see the notes)
for k, i in [("wedo", 0), ("wedo", 2), ("youdo", 1), ("youdo", 2), ("youdo", 3), ("youdo", 4), ("youdo", 5), ("exit", 0)]:
    L[k][i]["work"] = ""
    L[k][i]["prompt"] = L[k][i]["prompt"].replace("Complete the model and the sentences.", "Write the whole in the circle.")
for k, i, w, a, b in [("wedo", 2, 8, 7, 1), ("youdo", 4, None, 5, 4), ("youdo", 5, None, 4, 4), ("exit", 0, None, 3, 5)]:
    L[k][i]["svg"] = pwm(w, a, b, orient="up" if (k, i) in (("wedo", 2), ("youdo", 4)) else "down", hl=(k, i) == ("wedo", 2), write=w is None)
L["wedo"][2].update(work=f'<p class="frame">Whole: {BOX}</p>', prompt="Where is the whole now? Write it.")
L["youdo"][0]["work"] = f'<p class="frame">{BOX} bees. {BOX} ant.</p>'
L["wedo"][1]["work"] = yes_no()
L["youdo"][7]["work"] = yes_no()
L["ido"][1].update(prompt="7 cubes. Show 2 ways.", svg=svg.side_by_side(pwm(7, 1, 6, r=40), pwm(7, 5, 2, r=40), gap=40),
                   work=f'<p class="frame">The whole is always {BOX}.</p>', a="1 and 6, 5 and 2. The whole is always 7.")
L["exit"][0]["prompt"] = "The parts are 3 and 5. Write the whole."
# the models need no extra writing room (one number per circle): drop data-write so rows share a page
for k in ("ido", "wedo", "youdo", "exit"):
    for p in L[k]:
        if isinstance(p.get("svg"), str): p["svg"] = p["svg"].replace(' data-write="1"', '')
L["ido"].pop(1)  # 7 cubes in different ways: the parts change, the whole stays (now We Do 3 with 4 and You Do 7 with 5); K cap 4
L["youdo"][0].update(prompt="5 bees and 1 ant. Write the whole in the circle.", work="", a="The whole is 6 (5 is a part, 1 is a part).")
L["youdo"].pop(5); L["youdo"].pop(2)  # 6 You Do: Extra Practice stays at 2 pages
L["youdo"].pop(4)  # 5 You Do: Extra Practice stays at 2 pages (splitting in 3 ways is in We Do discussion)
