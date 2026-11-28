"""Kindergarten · Doubles.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 4 teaching slides, worksheet, TA pre-teach,
true or false, answers and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: doubles to
double 5 (Kindergarten adds within 10, K.OA.A.2; off-grade audit 27 Nov: double 7 and double 6 became double 4 and double 3). Pictures are our own: dominoes, hands, ten
frames with the same number on each row, and 2 equal rows of counters. Year build yb01."""
from lessons import _gd
from defs._k_w09 import tfn, trk
from defs._k_w11 import crow, tower
from defs._yb01 import (w4, wshape, wcmp, wtrack, domino, dbl_frame, hands, two_rows, group, vis, big, fr, frs, choices, TF, beside)
import svg


def DS(n="{B}", r="{B}"):
    return fr(f"Double {n} is {r}.")


def AS(n="{B}", r="{B}"):
    return fr(f"{n} + {n} = {r}")



EMPTY = tfn(0, cell=60, write=True)
up8 = tfn(0, cell=44, write=True)   # QA g6: a smaller frame keeps the Extra Practice sheet at 2 pages

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(6, 0, s=40))}{big("{B}")}', a="6", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("square", ("circle", "square", "tri"), "the square (in the middle)"),
    wcmp("smaller", [9, 6], 6),   # qw7: compare within 10 (K.CC.C.7), was 16 and 11,
    wtrack("Write the number after 79.", [77, 78, 79, None], 80, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Doubles", warm_h=30, check_h=48,
    tools=["dotcards", "tenframe", "counters", "dice"],
    grade="Kindergarten",
    title="Doubles",
    ican="I can find a double: 2 groups that are the same.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 4",
    warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count the dots.{vis(svg.dots(5, per_row=3, r=13, gap=34))}{big("{B}")}', a="5", slide="Count the dots."),
        dict(q=f'Count them all.{vis(crow(4, 1, r=14, gap=34, split=True))}{big("4 + 1 = {B}")}', a="5", slide="4 red and 1 yellow. 4 + 1 = ___"),
        dict(q=f'Count the fingers.{vis(hands(5, 2, s=0.62))}{big("{B}")}', a="7", slide="Count the fingers."),
    ],
    intro=dict(
        vocab=[("double", "2 groups the same, added"), ("the same", "equal: not more, not fewer"), ("add", "put together")],
        svg=svg.side_by_side(domino(3, 3, s=44), dbl_frame(3, cell=60), gap=50),
        rule="A double is 2 groups that are the same.",
        stem="Double ___ is ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Complete the sentence.", svg=domino(2, 2),
             work=DS(2), a="Double 2 is 4.",
             notes="2 dots and 2 dots: the same. It is a double. 2 + 2 = 4."),
        dict(prompt="Complete the sentences.", svg=dbl_frame(5),
             work=DS(5) + AS(5), a="Double 5 is 10. 5 + 5 = 10.",
             notes="5 on top, 5 below: the same. A full ten frame: 10."),
        dict(prompt="Complete the sentence.", svg=two_rows(4, 4),
             work=DS(4), a="Double 4 is 8. (4 + 4 = 8)",
             notes="4 red, 4 blue: the same. Count all: 8."),
    ],
    wedo=[
        dict(prompt="Complete the sentence.", svg=hands(2, 2),
             work=DS(2), a="Double 2 is 4. (2 + 2 = 4)",
             notes="2 fingers and 2 fingers: the same. Count all: 4."),
        dict(prompt="Is it a double? Circle yes or no.", svg=domino(3, 4),
             work=choices(["yes", "no"]), a="No. 3 and 4 are not the same.",
             notes="3 dots and 4 dots: not the same. Not a double."),
        dict(prompt="Tiny says double 4 is 44. Circle True or False.", svg=dbl_frame(4),
             work=TF, a="False. Double 4 is 8.",
             notes="Double 4 is 4 + 4: count all the counters, 8."),
        dict(prompt="Draw 3 counters on top. Draw 3 below.", svg=EMPTY,
             work=DS(3), a="Double 3 is 6.",
             notes="3 on top, 3 below: the same. Count all: 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=domino(1, 1),
             work=DS(1), a="Double 1 is 2."),
        dict(stars=1, prompt="Circle double or not double.", svg=domino(1, 2),
             work=choices(["double", "not double"]), a="not double (1 and 2 are not the same)"),
        dict(stars=1, prompt="Complete the sentences.", svg=hands(3, 3),
             work=DS(3) + AS(3), a="Double 3 is 6. 3 + 3 = 6."),
        dict(stars=2, wide=True, prompt="Circle the double.", svg=svg.side_by_side(domino(2, 3, s=34), domino(4, 4, s=34), domino(1, 5, s=34), gap=30),
             work="", a="the middle domino (4 and 4)"),
        dict(stars=2, prompt="Use counters to help. Complete.",
             work=fr("Double {B} is 4."), a="2. Double 2 is 4."),
        dict(stars=2, prompt="Complete the sentence.", svg=domino(0, 0),
             work=DS(0), a="Double 0 is 0."),
        dict(stars=3, prompt="Use counters to help. Complete.",
             work=fr("Double {B} is 10."), a="5. Double 5 is 10."),
        dict(stars=3, prompt="Mo has 1 cookie. Now Mo has 3. Mo says: “I doubled it.” Circle True or False.",
             svg=svg.side_by_side(group("cookie", 1, s=50), group("cookie", 3, s=50), gap=70),
             work=TF, a="False. Double 1 is 2, not 3."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", svg=two_rows(3, 3),
             work=DS(3) + AS(3), a="Double 3 is 6. 3 + 3 = 6."),
        dict(wide=True, prompt="I double a number. I get 8. Find the number.", svg=up8,
             work=fr("Double {B} is 8."), a="4. Double 4 is 8 (4 + 4 = 8)."),
    ],
)
L["student_intro"] = "In this lesson we will find doubles. A double is 2 groups that are the same."

# ---------- Guide D (Y1 Spr B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 4 · Doubles"
L["guide_url"] = "https://drive.google.com/file/d/1ZXFe4pCbgf-L4fdVhEmXO0lAq1MnMINm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A double is 2 equal groups added together: “Double ___ is ___.” “___ + ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> double means the SAME amount again, then add. Double 4 is 4 + 4 = 8, never 44. Not the same means not a double.</div>
<h4>Key model</h4><p>Dominoes and dice, fingers on 2 hands, a ten frame with the same number on each row.</p>
<h4>Avoid</h4><p>Writing the digit twice (44). Near doubles: next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), compare (last month), count to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a dot pattern: 5.</li><li>Add 2 groups: 4 + 1 = 5.</li><li>Count fingers on 2 hands: 7.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot add 2 small groups by counting all, stay with counters and the part-whole model first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = 2 groups the same, added</li><li><b>the same</b> = equal: not more, not fewer</li><li><b>add</b> = put together</li></ul>
<h4>Teacher words</h4><ul><li>“Are the 2 groups the same?”</li><li>“Double ___ is ___.”</li><li>“How do you know it is a double?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Show doubles on fingers and dice games.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Look at 2 groups: the same or not?</li><li>The same: it is a double.</li><li>Count all: Double 2 is 4.</li><li>Ten frame: the same on each row.</li><li>Say the addition too: 5 + 5 = 10.</li></ol>
<h4>Watch for</h4><ul><li><b>Calls any 2 groups a double:</b> “Are they the same? Match them one to one.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Roll 2 dice. A double scores a point. Say “Double ___ is ___.” First to 3 points wins.</p>
<h4>Watch for</h4><ul><li><b>“Double 4 is 44”:</b> “Double means 4 + 4. Build it on the ten frame.”</li><li><b>Not the same called a double (3 and 4):</b> line up the dots one to one.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters, dice and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: same groups, count all, “Double ___ is ___.” Leave the missing-number and Mo problems until doubles to 5 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Double 3 is 6, 3 + 3 = 6. Shows: counts 2 equal groups.</li><li>Double ___ is 8: 4. Shows: works back from a double.</li></ul>
<h4>Show call</h4><p>Show a domino 3 and 3: “Is it a double? How do you know?” (Yes: 3 and 3 are the same. Double 3 is 6.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“Double ___ is ___.” “___ + ___ = ___.”</p><h4>Support</h4><p>Counters, ten frames and dice on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is smaller.”",
    tier2="Touch each cube once; trace each shape; find both numbers on a number track; count forwards on the hundred square from 77.")
TFK = lambda n: {"k": "tenframe", "count": n}
DOTS = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}
FING = lambda n: {"k": "fingers", "n": n}
DICE = {"k": "dice", "n": 2, "doubles": True}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the dots.", steps=["Touch each dot once.", "Say the last number: 5.", "Write 5."], tools=[{"k": "dotcards", "n": 5}],
        point="Count a set: the last number is how many.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “Touch each dot once.”"),
    _gd(intro="In this problem we add 4 red and 1 yellow.", steps=["Count the red: 4.", "Keep counting the yellow: 5.", "Write 5."], tools=[{"k": "counters", "n": 5}, TFK(5)],
        point="Add 2 groups: count all of them.", ell="Frame: “4 plus 1 is equal to 5.”", tier2="Real counters to copy the row.",
        watch="Writing 4. Response: “Count the yellow too.”",
        stuck="Gate: if adding 2 groups is not secure, use counters on a part-whole model first."),
    _gd(intro="In this problem we count the fingers on 2 hands.", steps=["Count the first hand: 5.", "Count on: 6, 7.", "Write 7."], tools=[FING(7)],
        point="Count on from 5: a full hand is 5.", ell="Students hold up the same fingers.", tier2="Students show it on their own hands and count.",
        watch="Starting again at 1. Response: “This hand is 5. Count on: 6, 7.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: double, the same, add.",
                       point="A double is 2 equal groups: we add the same number again. Double 3 is 3 and 3 more, 6.",
                       ell="Pre-teach 3 words with hands: show 3 and 3 fingers, “the same, a double”.",
                       student="“Double ___ is ___.” “___ + ___ = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: make 2 equal towers of cubes, put them side by side, then join and count.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we look at a domino: 2 and 2.",
        steps=["Count each side: 2 and 2.", "They are the same: say “double”.", "Count all: 4.", "Write 4."],
        tools=[DOTS(2, 2)],
        point="2 groups the same is a double. We match them one to one to check.", say="“Are the 2 sides the same? Then it is a double.”", student="“Double 2 is 4.”",
        ell="Two hands side by side for “the same”.", tier2="Put counters on each dot; match them in pairs.",
        watch="Writing 22. Response: “Double means 2 and 2 more. Count all.”"),
    _gd(intro="In this problem we double 5 on a ten frame.",
        steps=["Count the top row: 5.", "Count the bottom row: 5.", "The same: a double.", "A full ten frame: 10. Write 10."],
        tools=[TFK(10)],
        point="Double 5 fills the ten frame: 5 on top and 5 below make 10.", say="“5 and 5. The same. Double 5 is 10.”", student="“Double 5 is 10. 5 + 5 = 10.”",
        ell="Students show 5 and 5 on fingers.", tier2="Build 5 + 5 on a real ten frame.",
        watch="Writing 55. Response: “Double 5 is 5 + 5. Count the ten frame.”"),
    _gd(intro="In this problem we double 4: 2 rows of 4.",
        steps=["Count the top row: 4.", "Count the bottom row: 4. The same.", "Count all: 8.", "Write 8."],
        tools=[{"k": "counters", "n": 8, "rows": 4}, TFK(8)],
        point="Rows of cubes work the same way: 4 and 4 more.", say="“Is each row the same? Count on from 4.”", student="“Double 4 is 8.”",
        ell="Frame: “Double 4 is 8.” Choral.", tier2="Count on from 4: 5, 6, 7, 8 on a number track.",
        watch="Writing 44. Response: “Double 4 is 4 + 4. Count every cube.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 2 fingers and 2 fingers.",
        steps=["Count each hand: 2 and 2.", "The same: a double.", "Count all: 4.", "Write 4."],
        tools=[FING(4)],
        point="Fingers show doubles: the same on each hand.", say="“Show me 2 and 2 on your hands.”",
        ell="Students copy the hands and say “double 2”.", tier2="Touch each finger as you count.",
        watch="Writing 2. Response: “Count both hands.”"),
    _gd(intro="In this problem a domino: 3 and 4. Is it a double?",
        steps=["Count each side: 3 and 4.", "Are they the same? No.", "Circle no.", "Write 3 and 4."],
        tools=[DOTS(3, 4)],
        point="Not the same is not a double: 4 is 1 more than 3.", say="“Match the dots. Is one left over?”",
        ell="Frame: “3 and 4 are not the same.”", tier2="Counters on each dot; pair them up: 1 is left.",
        watch="Circling yes. Response: “Count each side. Are they the same?”"),
    _gd(intro="In this problem Tiny says double 4 is 44.",
        steps=["Count the top row: 4.", "Count the bottom row: 4.", "Count all: 8, not 44.", "Circle False. Say: “Double 4 is 8.”"],
        tools=[TFK(8)],
        point="Double 4 is 4 + 4 = 8: we add the groups, we do not write the digit twice.", say="“Is 44 the same as 4 and 4 more?”",
        ell="Thumbs down for false. Frame: “Tiny is wrong. Double 4 is 8.”", tier2="Build 4 + 4 on a ten frame.",
        watch="Agreeing with Tiny. Response: “Count the counters. Is it 44?”"),
    _gd(intro="In this problem we draw double 3.",
        steps=["Draw 3 counters on the top row.", "Draw 3 on the bottom row.", "Count all: 6.", "Write 6."],
        tools=[TFK(6)],
        point="Draw the same on each row to make a double.", say="“3 on top. The same below.”",
        ell="Frame: “Double 3 is 6.”", tier2="Place real counters first, then draw.",
        watch="Drawing 4 below. Response: “Is it the same as the top?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem a domino: 1 and 1.", point="1 and 1 is a double: 2.",
        steps=["Count each side: 1 and 1.", "Count all: 2.", "Write 2."], tools=[DOTS(1, 1)],
        tell="“Count all the dots.”", ell="Frame: “Double 1 is 2.”", tier2="Show 1 finger on each hand.",
        watch="Writing 1 or 11. Response: “1 and 1 more. Count them.”"),
    _gd(intro="In this problem a domino: 1 and 2. Is it a double?", point="★ A double has the same on both sides; 2 is 1 more than 1, so it is not a double.",
        steps=["Count each side: 1 and 2.", "Match the dots. 1 is left over.", "Not the same: circle not double."], tools=[DOTS(1, 2)],
        tell="“Count each side. Are they the same?”", ell="Frame: “1 and 2 are not the same.”", tier2="Put counters on the dots; pair them.",
        watch="Circling double. Response: “Match the dots. Is one left over?”"),
    _gd(intro="In this problem 3 fingers and 3 fingers.", point="The same on each hand: double 3.",
        steps=["Count each hand: 3 and 3.", "Count all: 6.", "Write 6 twice."], tools=[FING(6)],
        tell="“Show it on your own hands.”", ell="Say “3 and 3, double 3”.", tier2="Touch each finger.",
        watch="Writing 3. Response: “Count both hands.”"),
    _gd(intro="In this problem we find the domino that is a double.", point="★★ Only 4 and 4 are the same.",
        steps=["Count each side of each domino.", "Find the sides that are the same.", "Circle 4 and 4."], tools=[DOTS(4, 4), DICE],
        tell="“A double has the same on both sides.”", ell="Frame: “4 and 4 are the same.”", tier2="Counters on the dots; pair them.",
        watch="Circling 1 and 5 (also 6 dots). Response: “Are 1 and 5 the same?”"),
    _gd(intro="In this problem double what is 4?", point="★★ Work back: 4 shared into 2 equal rows is 2 and 2.",
        steps=["Put 4 counters on a ten frame: 2 on top, 2 below.", "Each row has 2.", "Double 2 is 4.", "Write 2."], tools=[TFK(4)],
        tell="“Make 2 rows that are the same.”", ell="Frame: “Double 2 is 4.”", tier2="Share 4 real counters into 2 rows.",
        watch="Writing 8 (doubling 4). Response: “The answer is 4. What number did we double?”"),
    _gd(intro="In this problem double 0.", point="★★ 0 and 0 more is still 0.",
        steps=["Count each side: 0 and 0.", "Count all: 0.", "Write 0."], tools=[DOTS(0, 0)],
        tell="“No dots on each side.”", ell="Show 2 empty hands: “0 and 0”.", tier2="Show 2 empty cups.",
        watch="Writing 1 or 2. Response: “How many dots? None.”"),
    _gd(intro="In this problem double what is 10?", point="★★★ A full ten frame shared into 2 equal rows: 5 and 5.", reveals="Works back from a double. Skip if overloaded.",
        steps=["Put 10 counters on a ten frame: fill it.", "Each row has 5.", "Double 5 is 10.", "Write 5."], tools=[TFK(10)],
        tell="“Fill the ten frame. Count 1 row.”", ell="Frame: “Double 5 is 10.”", tier2="Fill a real ten frame; count 1 row.",
        watch="Writing 20. Response: “The answer is 10. Count 1 row.”"),
    _gd(intro="In this problem Mo had 1 cookie. Now Mo has 3.", point="★★★ Double 1 is 2, not 3: Mo added 2 more, not the same again.", reveals="Checks a double claim. Skip if overloaded.",
        steps=["Mo started with 1.", "Double 1 is 1 + 1 = 2.", "Mo has 3, not 2.", "Circle False."], tools=[DOTS(1, 1), {"k": "counters", "n": 3}],
        tell="“Double means the same again.”", ell="Frame: “Mo is wrong. Double 1 is 2.”", tier2="1 counter and 1 more: how many?",
        watch="Circling True. Response: “Is 3 the same as 1 and 1?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we double 3: 2 rows of 3.", steps=["Count each row: 3 and 3.", "Count all: 6.", "Write 6 twice."], tools=[{"k": "counters", "n": 6, "rows": 3}],
        point="Count 2 equal groups.", reveals="6. Students who write 33 need tomorrow's ten-frame work.", ell="Read the sentences aloud.",
        tier2="Read aloud; allow counters.", watch="Writing 33 or 5. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem double what is 8?", steps=["Draw 8: 4 on top, 4 below.", "Each row has 4.", "Write 4."], tools=[TFK(8)],
        point="Work back from a double.", reveals="4. Students who write 16 doubled 8.", ell="Read aloud: “Double ___ is 8.”",
        tier2="Read aloud; allow 8 counters to share.", watch="Writing 16. Note it for tomorrow."),
]): p["guide"] = g
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides
# QA (g6): the domino 2 and 2 I Do repeated We Do 1 (double 2 on hands) and kept the sheet at 5 pages (K cap 4).
del L["ido"][0]

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
# K cap: 1 sentence per problem except Double 5 (2 lines); 2 I Do (QA g6 above), 4 We Do, 5 You Do
_remove(L, "youdo", [1, 2])       # double or not (as We Do 2) and hands 3 + 3 (as We Do 1)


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


TWO = lambda n: {"k": "counters", "n": 2 * n, "rows": n}
add_support(L, {
    "prereq": [
        S(["Put a counter on each dot.", "Move each counter as you count: 1 to 5."], ["Draw 5 dots.", "Tick each dot as you count."],
          "“The last number tells how many: 5.”", [{"k": "dotcards", "n": 5}]),
        S(["Put 4 red counters in a row.", "Put 1 yellow counter at the end.", "Count them all: 5."], ["Draw 4 dots and 1 dot.", "Count all the dots: 5."],
          "“4 and 1 more is 5. We count them all.”", [{"k": "counters", "n": 5}, TFK(5)]),
        S(["Hold up 5 fingers and 2 fingers.", "Say 5 for the full hand.", "Count on: 6, 7."], ["Draw a hand of 5 and 2 fingers.", "Write 5, then 6, 7."],
          "“A full hand is 5. Count on from 5: 6, 7.”", [FING(7)]),
    ],
    "ido": [
        S(["Put 5 counters on the top row of a ten frame.", "Put 5 on the bottom row.", "The rows are the same. Count all: 10."],
          ["Draw a ten frame.", "Draw 5 dots on top and 5 below.", "The frame is full: 10."], "“5 and the same again is 10. Double 5 is 10.”", [TFK(10), DOTS(5, 5)]),
        S(["Make a row of 4 red cubes.", "Make a row of 4 blue cubes under it.", "Match them in pairs. Count all: 8."],
          ["Draw 2 rows of 4 dots.", "Draw lines to pair them.", "Count on from 4: 5 to 8."], "“Each row is 4, the same. Double 4 is 8.”", [TWO(4), {"k": "numbertrack", "from": 4, "to": 8, "marker": 4}]),
    ],
    "wedo": [
        S(["Show 2 fingers on each hand.", "Put the hands together.", "Count all: 4."], ["Draw 2 dots and 2 dots.", "Count all: 4."], "“2 and the same again is 4. Double 2 is 4.”", [FING(4), DOTS(2, 2)]),
        S(["Put a counter on each dot: 3 and 4.", "Pair the counters across.", "1 is left over: not the same."], ["Draw 3 dots and 4 dots in 2 rows.", "Draw lines to pair them. 1 has no partner."],
          "“1 is left over, so they are not the same. Not a double.”", [DOTS(3, 4), {"k": "counters", "n": 7, "rows": 4}]),
        S(["Put 4 counters on top and 4 below.", "Count all: 8.", "44 is a big number. 8 is not 44."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
          "“Double 4 is 4 and 4 more: 8. We count them, we do not write 4 twice.”", [TFK(8), DOTS(4, 4)]),
        S(["Put 3 counters on the top row.", "Put the same, 3, on the bottom row.", "Count all: 6."], ["Draw 3 dots on top.", "Draw 3 dots below. Count: 6."],
          "“The same on each row is a double. Double 3 is 6.”", [TFK(6), TWO(3)]),
    ],
    "youdo": [
        S(["Put 1 counter on each side.", "Count all: 2."], ["Draw 1 dot and 1 dot.", "Count: 2."], "“1 and the same again is 2.”", [DOTS(1, 1), FING(2)]),
        S(["Put counters on each domino.", "Pair the counters across each one.", "Only 4 and 4 have none left over."], ["Draw each domino's dots in 2 rows.", "Pair them. Ring the one with no extra."],
          "“A double has the same on both sides: 4 and 4.”", [DOTS(4, 4), DOTS(2, 3), DOTS(1, 5)]),
        S(["Take 4 counters.", "Share them into 2 rows, 1 at a time.", "Each row has 2."], ["Draw 4 dots in 2 rows, the same.", "Count 1 row: 2."],
          "“4 is 2 and 2. Double 2 is 4.”", [TFK(4), TWO(2)]),
        S(["Hold 2 empty cups.", "No counters in each cup.", "Count all: 0."], ["Draw 2 empty boxes.", "Count the dots: 0."], "“0 and 0 more is still 0.”", [DOTS(0, 0)]),
        S(["Fill a ten frame with 10 counters.", "Count 1 row: 5.", "The other row is the same: 5."], ["Draw a full ten frame.", "Ring 1 row: 5."],
          "“10 is 5 and 5. Double 5 is 10.”", [TFK(10), TWO(5)]),
        S(["Put 1 counter for Mo.", "Double it: put 1 more. Count: 2.", "Mo has 3, not 2."], ["Draw 1 cookie and 1 more: 2.", "Draw Mo's 3 cookies. Compare."],
          "“Double 1 is 2. 3 is not the same again, so Mo is wrong.”", [DOTS(1, 1), {"k": "counters", "n": 3}]),
    ],
    "exit": [
        S(["Make a row of 3 counters.", "Make the same row of 3 below.", "Count all: 6."], ["Draw 2 rows of 3 dots.", "Count on from 3: 4 to 6."],
          "“3 and the same again is 6. Double 3 is 6.”", [TWO(3)]),
        S(["Take 8 counters.", "Share them into 2 rows: 4 and 4.", "Count 1 row: 4."], ["Draw 8 dots in 2 rows.", "Count 1 row: 4."],
          "“8 is 4 and 4. Double 4 is 8.”", [TFK(8), TWO(4)]),
    ],
})

CUBE6 = {"k": "objects", "kind": "cube", "n": 6, "color": "green"}
SH3 = {"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}
L["warm4_guides"] = [
    _gd(intro="In this box we count cubes.", steps=["Touch each cube once.", "Say one number for each cube.", "Write the last number: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 cubes.”", tier2="Build the same tower with real cubes. Count them.",
        watch="Counting a cube twice. Response: “Touch each cube once.”", tools=[CUBE6],
        support=S(["Build a tower of 6 cubes.", "Take each cube off as you count: 1 to 6."], ["Draw 6 squares in a tower.", "Tick each one as you count."],
                  "“The last number tells how many: 6.”", [CUBE6])),
    _gd(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 straight sides, all the same.", "Circle the square."],
        point="A square has 4 straight sides that are the same length and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Trace each shape with a finger. Count the sides.", watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[SH3],
        support=S(["Hold a circle, a square and a triangle block.", "Run a finger round each. Count the sides."], ["Draw a square.", "Number its 4 sides."],
                  "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we find the smaller number.", steps=["Read 9 and 6.", "Find them on a number track.", "6 comes first: circle 6."],
        point="On a number track the smaller number comes first. 6 is less than 9.", ell="Frame: “6 is smaller than 9.”", tier2="Build towers of 9 and 6. Which is shorter?",
        watch="Circling 9. Response: “Smaller means less. Which tower is shorter?”", tools=[{"k": "compare", "a": 9, "b": 6}],
        support=S(["Build a tower of 9 cubes and a tower of 6.", "Stand them side by side.", "The shorter tower is 6: smaller."], ["Draw a track 0 to 10.", "Ring 6 and 9. 6 comes first."],
                  "“The smaller number has fewer: 6.”", [{"k": "compare", "a": 9, "b": 6}, {"k": "numbertrack", "from": 0, "to": 10}])),
    _gd(intro="In this box we find the number after 79.", steps=["Read 77, 78, 79.", "Say the next number.", "Write 80."],
        point="After 79 comes 80: the ones start again and we have 8 tens.", ell="Frame: “After 79 comes 80.”", tier2="Point along the hundred square: 77, 78, 79, 80.",
        watch="Writing 710 or 70. Response: “Count on the hundred square: after 79 is the next row.”", tools=[{"k": "hundred", "shade": [77, 78, 79], "window": [71, 90]}],
        support=S(["Make 7 bundles of 10 straws and 9 ones.", "Add 1 more one: 10 ones make a new bundle.", "Now 8 bundles: 80."], ["Point along the hundred square row: 77, 78, 79.", "Go to the next row: 80."],
                  "“10 ones make a new ten. 79 and 1 more is 80.”", [{"k": "bundles", "tens": 7, "ones": 9}, {"k": "hundred", "shade": [79, 80], "window": [71, 90]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "cube", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "cube", "towers": [9, 6, 9]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [9, 6, 9]}, {"k": "compare", "a": 9, "b": 6}],
        [{"k": "hundred", "shade": [77, 78, 79], "window": [71, 90]}, {"k": "numberline", "from": 70, "to": 90, "labels": "all", "step": 1, "marks": [77, 78, 79]}, {"k": "bundles", "tens": 7, "ones": 7}],
    ],
    "prereq": [
        [{"k": "dotcards", "n": 5}, {"k": "flashdots", "n": 5, "style": "tenframe", "seconds": 2}, {"k": "tenframe", "count": 5}],
        [{"k": "tenframe", "count": 4, "count2": 1}, {"k": "partwhole", "whole": "?", "parts": [4, 1], "answer": 5}, {"k": "cube", "towers": [4, 1]}],
        [{"k": "fingers", "n": 7}, {"k": "tenframe", "count": 7}, {"k": "flashdots", "n": 7, "style": "fingers", "seconds": 2}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "partwhole", "whole": "?", "parts": [5, 5], "answer": 10}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "tenframe", "count": 4, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [4, 4], "answer": 8}, {"k": "rekenrek", "beads": 20, "show": 8}],
    ],
    "wedo": [
        [{"k": "fingers", "n": 4}, {"k": "tenframe", "count": 2, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [2, 2], "answer": 4}],
        [{"k": "dotcards", "n": 7, "layout": "domino", "parts": [3, 4]}, {"k": "flashdots", "n": 7, "style": "tenframe", "seconds": 2, "parts": [3, 4]}, {"k": "tenframe", "count": 7}],
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 6}],
    ],
    "youdo": [
        [{"k": "dotcards", "n": 2, "layout": "domino", "parts": [1, 1]}, {"k": "flashdots", "n": 2, "style": "tenframe", "seconds": 2, "parts": [1, 1]}, {"k": "tenframe", "count": 2}],
        [{"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}, {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2, "parts": [4, 4]}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 4}],
        [{"k": "dotcards", "n": 0, "layout": "domino", "parts": [0, 0]}, {"k": "flashdots", "n": 0, "style": "tenframe", "seconds": 2, "parts": [0, 0]}, {"k": "tenframe", "count": 0}],
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "dotcards", "n": 2, "layout": "domino", "parts": [1, 1]}, {"k": "flashdots", "n": 2, "style": "tenframe", "seconds": 2, "parts": [1, 1]}, {"k": "tenframe", "count": 2}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 3, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [3, 3], "answer": 6}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "tenframe", "count": 4, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [4, 4], "answer": 8}, {"k": "cube", "towers": [4, 4]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "towers": [1, 2, 3, 4, 5, 6]}, {"k": "cube", "n": 6}),
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "cube", "n": 9}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}),
        ({"k": "bundles", "tens": 7, "ones": 7}, {"k": "hundred", "shade": [77, 78, 79], "window": [71, 90]}),
    ],
    "prereq": [
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "fingers", "n": 5}, {"k": "fingers", "n": 7}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 5}, {"k": "tenframe", "count": 5, "count2": 5}),
        ({"k": "cube", "towers": [4, 4]}, {"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
    ],
    "wedo": [
        ({"k": "fingers", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 2]}),
        ({"k": "matchline", "a": 3, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "dotcards", "n": 7, "layout": "domino", "parts": [3, 4]}),
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 4]}),
        ({"k": "countmat", "n": 3, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 3, "layout": "line"}),
    ],
    "youdo": [
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 1, "layout": "line"}),
        ({"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}, {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2, "parts": [4, 4]}),
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 1}),
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 2, "layout": "domino", "parts": [1, 1]}),
    ],
    "exit": [
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 6, "rows": 3}),
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 8, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'cube', 'n': 6}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 6], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'cube', 'towers': [9, 6, 9]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[79, 80, 81], answer=80, correct_when='Points to or taps 80: 80', tool={'k': 'hundred', 'shade': [77, 78, 79], 'window': [71, 90]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 4, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many fingers with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'fingers', 'n': 7}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the number sentence.', frame='Double 5 is ___.', correct_when='Says it (or points while the adult says it): Double 5 is 10. 5 + 5 = 10.', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): Double 4 is 8. (4 + 4 = 8)', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Double 2 is 4. (2 + 2 = 4)', tool={'k': 'fingers', 'n': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 3 and 4 are not the same.', tool={'k': 'dotcards', 'n': 7, 'layout': 'domino', 'parts': [3, 4]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Double 4 is 8.', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='build', prompt='Use counters on the ten frame to show 3 below.', correct_when='Builds it: Double 3 is 6.', tool={'k': 'tenframe', 'count': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Double 1 is 2.', tool={'k': 'dotcards', 'n': 2, 'layout': 'domino', 'parts': [1, 1]}),
        dict(mode='point', prompt='Point to the double.', at='middle', correct_when='Points to the middle domino (4 and 4)', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. Double 2 is 4.', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[0, 1], answer=0, correct_when='Shows the 0 card: Double 0 is 0.', tool={'k': 'dotcards', 'n': 0, 'layout': 'domino', 'parts': [0, 0]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. Double 5 is 10.', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Mo right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Double 1 is 2, not 3.', tool={'k': 'dotcards', 'n': 2, 'layout': 'domino', 'parts': [1, 1]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the number sentence.', frame='Double 3 is ___.', correct_when='Says it (or points while the adult says it): Double 3 is 6. 3 + 3 = 6.', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. Double 4 is 8 (4 + 4 = 8).', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
    ],
})
