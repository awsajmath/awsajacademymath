"""PK4 · Play with and build doubles (W34).
Sources: WRM Reception Summer Block 4 (Sharing and grouping) Step 6: the teaching slides (double bingo: a numeral
card 10, 4, 8, 6; which number doubled makes it? double 5 is 10, double 2 is 4, double 4 is 8, double 3 is 6; your
turn: double bingo with cubes to help), the step page (notes and guidance, key questions, sentence stems, adult-led
ideas: a 1 to 5 spinner and towers or blank dominoes, caterpillar doubles with a die, a doubles town) and its Guide D
teaching guide (exit: show double 4; this is 6, which number was doubled?). All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, numcard, numcards, dice, pkpic, line_of
from defs._w07_k import _w
from defs._pk_b4 import tenframe, ladybug, domino, shape, thing, arrow
from defs._pk_b9a import V, W, attach, tower, towers_row, bingo, caterpillar, seeds
from defs._k_addition import RED, YEL, BLU, GRN

F = lambda s: frame(s, pad=10)
NC = dict(w=80, h=96, fs=64, gap=26, write=False)


def _lb(left, right, s=240):
    """the ladybug, with a little more room at the bottom so the wing edge is not cut."""
    import re
    out = ladybug(left, right, s=s)
    h = float(re.search(r'height="([\d.]+)"', out).group(1))
    return out.replace(f'height="{h}"', f'height="{h+s*0.06}"', 1).replace(f' {h}"', f' {h+s*0.06}"', 1)


def _double(n, s=48, col=RED, col2=BLU, gap=30):
    """two towers of n: the same number twice."""
    return towers_row([n, n], s=s, gap=gap, cols=[col, col2])


L = dict(
    id="PK_Play_with_and_build_doubles", warm_h=30, check_h=46,
    tools=["tenframe", "cube", "counters", "dice"],
    grade="PK4",
    title="Play with and build doubles",
    ican="I can build a double and say “double ___ is ___”.",
    ccss="K.OA.A.1",
    wrm="WRM Reception · Summer Block 4 · Step 6",
    warm_domains=["Number", "Shape", "Length", "Grouping"],
    warm=[],
    prereq=[
        dict(q=f'Circle the 2 towers that are the same.{V(towers_row([3, 2, 3], s=44, gap=40, cols=[RED, GRN, BLU]))}',
             a="the first and the last towers (3 and 3)", slide="Circle the 2 towers that are the same."),
        dict(q=f'Count 2 and 2. Find how many.{V(stack(side(line_of("apple", 2, s=64, gap=14), line_of("apple", 2, s=64, gap=14), gap=60), numcards([3, 4, 5], **NC), gap=20))}',
             a="4", slide="Count 2 apples and 2 apples. Find how many."),
    ],
    intro=dict(
        vocab=[("double", "the same number 2 times"), ("the same", "equal: no more, no fewer"), ("in all", "put them together and count")],
        svg=side(_double(4, s=40), arrow(), tower(8, s=40, col=GRN), gap=24),
        rule="A double is 2 equal groups. Put them together and count.",
        stem="Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Count 5 and 5. Complete: double 5 is ___.", svg=tenframe(10, s=86, col=RED, col2=YEL),
             a="10. “Double 5 is 10.”",
             notes="Show 5 red counters on the top row. SAY: 'Now the same again.' Put 5 yellow on the bottom row. "
                   "Count all: 10. All say: 'Double 5 is 10. I can see 5 and 5.'"),
        dict(prompt="Find the number that was doubled to make 4.", svg=side(numcard(4, w=100, h=120, fs=80), _double(2, s=56, gap=40), gap=70),
             a="2. “Double 2 is 4.”",
             notes="Hold up card 4. SAY: 'This is a double. Which number doubled makes 4?' Build 4 cubes. Split them into 2 equal towers: 2 and 2. "
                   "All say: 'Double 2 is 4. This is double 2.'"),
    ],
    wedo=[
        dict(prompt="Count the spots. Double 3 is ___.", svg=_lb(3, 3, s=240),
             a="6. “Double 3 is 6.”",
             notes="ASK: 'How many spots on this wing?' (3) 'On the other wing?' (3) 'The same: it is a double.' "
                   "Count all the spots: 6. All say: 'Double 3 is 6. I can see 3 and 3.'"),
        dict(prompt="Find the number doubled to make 8.", svg=side(bingo((1, 2, 4, 3), s=110), numcard(8, w=110, h=130, fs=90), gap=70),
             a="4. Put a counter on 4. “Double 4 is 8.”",
             notes="Children have a bingo board (1, 2, 3, 4) and counters. Show card 8. ASK: 'Which number doubled makes 8?' "
                   "Children build 8 cubes in 2 equal towers (4 and 4) if they need to. They cover 4. All say: 'Double 4 is 8.'"),
        dict(prompt="1. Find double 1. 2. Find it on the caterpillar.", svg=stack(dice(1, s=120), caterpillar((6, 8, 4, 2, 10), s=96), gap=24),
             a="2. Put a counter on 2.",
             notes="Roll a 1 to 5 dice (set it to 1). SAY: 'Double it.' Show 1 finger on each hand: 2. "
                   "A child puts a counter on 2 on the caterpillar. Roll again and repeat. ASK: 'Can you say it fast without fingers?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the same spots on the other wing.", svg=_w(_lb(2, 0, s=280)),
             a="2 spots drawn; double 2 is 4"),
        dict(stars=1, prompt="Circle the domino that shows a double.",
             svg=_w(stack(domino(2, 3, s=110), domino(4, 4, s=110), domino(1, 5, s=110), gap=30)),
             a="the middle domino (4 and 4)"),
        dict(stars=2, prompt="Color the same tower. Circle how many in all.",
             svg=_w(stack(side(tower(3, s=68, col=RED), tower(0, s=68, empty=3), gap=50), numcards([5, 6, 7], **NC), gap=30)),   # s=68: the cubes to color stay at the PK number space in a half cell (sheet keeps its 2-page cap)
             a="3 cubes colored; circle 6 (double 3 is 6)"),
        dict(stars=3, prompt="Circle the number doubled to make 10.",
             svg=_w(side(numcard(10, w=170, h=170, fs=110), stack(*[numcard(n, w=120, h=140, fs=96) for n in (4, 5, 6)], gap=30), gap=70)),
             a="5 (double 5 is 10)"),
    ],
    exit=[
        # picture fixes (4 Dec): a paper action (draw 4 more, circle how many); the "If time" question is in the teacher note only
        dict(wide=True, prompt="Double 4. Draw 4 more counters. Circle how many.", svg=stack(tenframe(4, s=100, col=RED, write=True), numcards([6, 8, 10], w=80, h=96, fs=60, gap=50, write=False), gap=24), work="",
             a="8 (in the middle): 4 and 4 make 8. “Double 4 is 8.”"),
    ],
)
L["warm4"] = [
    W("Count the dots.", dice(5, s=130), "5", "Count the dots.", "Number", "fluency"),
    W("Circle the square.", side(F(shape("triangle", 80)), F(shape("square", 76)), F(shape("circle", 80)), gap=26),
      "the square (in the middle)", "Circle the square.", "Shape", "last term"),
    W("Circle the <b>shorter</b> one.", stack(F(thing("pencil", 200, col="#2f6fd1")), F(thing("pencil", 340, col="#3f9b3a")), gap=18),
      "the top pencil (blue)", "Circle the shorter one.", "Length", "last month"),
    W("Circle groups of 2. Count the groups.", seeds(6, s=70, gap=30, per=3),
      "3 groups of 2", "Circle groups of 2. Count the groups.", "Grouping", "last week"),
]
L["student_intro"] = "In this lesson we will build doubles."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Sum B4 Step 6), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 4 · Step 6 · Play with and build doubles"
L["guide_url"] = "https://drive.google.com/file/d/1V7Gcgkb1aKWQtHeNBJeVNT2eTKjsGcpa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A double is the same number 2 times. Children build it, join it and say “Double ___ is ___”, then work back: “This is double ___.”</p>
<div class="dnm"><b>Do not miss:</b> a double has 2 equal groups. Build, join, count, say.</div>
<h4>Key model</h4><p>2 equal cube towers, a ten frame with 5 and 5, ladybug wings and dominoes.</p>
<h4>Avoid</h4><p>The × sign and “times 2”. Build and recall doubles with objects.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting dots (fluency), shapes (last term), length (last month), grouping (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find 2 towers that are the same.</li><li>2 and 2: how many in all?</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot make 2 equal groups, recap Step 5: share between 2.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = the same number 2 times</li><li><b>the same</b> = equal: no more, no fewer</li><li><b>in all</b> = put them together and count</li></ul>
<h4>Teacher words</h4><ul><li>“What is a double?”</li><li>“What is double ___?”</li><li>“How can you show me double ___?”</li></ul>
<h4>Routine</h4><p>Build one group, build the same, join, count, say “Double ___ is ___”.</p>
<h4>Resources</h4><p>Multilink cubes, ten frames and counters, dominoes, a 1 to 5 dice or spinner, bingo boards (1, 2, 3, 4), numeral cards 2 to 10, a caterpillar track (2, 4, 6, 8, 10).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 and 5 on a ten frame: double 5 is 10.</li><li>Card 4: split into 2 equal towers: double 2 is 4.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds 2 different numbers:</b> “A double is the same number. Make the towers the same.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Ladybug spots (double 3), double bingo with card 8 (4), caterpillar doubles with a die (double 1).</p>
<h4>Watch for</h4><ul><li><b>Confuses double with 1 more:</b> “Double 4 is not 5. It is 4 and 4.”</li><li><b>Guesses the number doubled:</b> “Build it. Split it into 2 equal towers.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Cubes and dominoes on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: build a double and say “Double ___ is ___”. Leave working back from 10 (★★★) until doubles to 6 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, cubes or a ten frame)</h4><ul><li>On paper: draw 4 more counters and circle 8. “Double 4 is 8.” (Or build 4 and 4 with cubes first.)</li><li>If time: “This is 6. Which number was doubled?” “3. Double 3 is 6.”</li></ul>
<h4>Show call</h4><p>Hold up a numeral card. “How can you show me this double? Which number was doubled?” A child builds it with cubes.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“Double ___ is ___.” “I can see ___ and ___.” “I can see ___ in all.” “This is double ___.”</p>
<h4>Resources</h4><p>WRM Reception Summer Block 4 Step 6 slides (double bingo) and adult-led ideas (spinner and towers, caterpillar doubles, a doubles town), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; run a finger around each shape; lay 2 real pencils side by side; push real seeds into pairs.")
L["learn_guide"] = _gd(intro="In this lesson we will build doubles.",
                       point="A double is 2 equal groups joined together.",
                       ell="Pre-teach 3 words: double (hold up the same fingers on both hands), the same (two hands level), in all (sweep hands together).",
                       student="“Double ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the 2 towers side by side while children answer.")
attach(L,
    prereq=[
        _gd(intro="In this problem we find 2 towers that are the same.", steps=["Count each tower.", "Find 2 towers with 3.", "Circle them."],
            tools=[{"k": "objects", "kind": "cube", "n": 6, "color": "red"}],
            point="Equal groups have the same number. Count each tower to check.", say="“Which towers are the same? How do you know?”", ell="Frame: “3 and 3. They are the same.”",
            tier2="Stand real towers side by side to compare.",
            watch="Circling the 2 and a 3. Response: “Count each one. Is 2 the same as 3?”"),
        _gd(intro="In this problem we put 2 and 2 together.", steps=["Count the first group: 2.", "Count the next group: 2.", "Count them all: 4. Circle 4."],
            tools=[{"k": "counters", "n": 4, "color": "red", "rows": 2}],
            point="Push the 2 groups together. Count them all to find how many in all.", say="“How many in all?”", ell="Frame: “There are 4 in all.”",
            tier2="Push 2 and 2 real counters together and count.",
            watch="Circling 2. Response: “Count both groups. Touch each one.”",
            stuck="Gate: if combining 2 groups is not secure, count 2 hoops of objects together first."),
    ],
    ido=[
        _gd(intro="In this problem we double 5. There are 5 and 5.",
            steps=["Count the top row: 5.", "Put the same again: 5.", "Count all: 10.", "Say: “Double 5 is 10.”"],
            tools=[{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10, "color": "red", "rows": 5}],
            point="Double is the same number twice. 5 on each side of the ten frame: 5 and 5 is 10.", say="“5 and another 5. That is double 5.”", student="“Double 5 is 10.”",
            ell="Show 5 fingers on each hand.", tier2="Fill a real ten frame with 2 colors.",
            watch="Saying 6 (1 more). Response: “Double is the same again: 5 and 5.”"),
        _gd(intro="In this problem we work back. This is 4. What was doubled?",
            steps=["Count out 4 cubes.", "Make 2 equal towers.", "Each tower has 2.", "Say: “Double 2 is 4.”"],
            tools=[{"k": "objects", "kind": "cube", "n": 4, "color": "red"}, {"k": "counters", "n": 4, "color": "red", "rows": 2}],
            point="Split 4 into 2 equal towers. 2 in each, so 4 is double 2.", say="“Which number doubled makes 4?”", student="“This is double 2.”",
            ell="Frame: “This is double ___.”", tier2="Give 4 cubes and let the child split them.",
            watch="Saying 4. Response: “Split the 4 into 2 equal towers. How many in each?”"),
    ],
    wedo=[
        _gd(intro="In this problem we count the ladybug spots. 3 and 3.",
            steps=["Count one wing: 3.", "Count the other wing: 3.", "They are the same: a double.", "Count all: 6."],
            tools=[{"k": "counters", "n": 6, "color": "red", "rows": 3}, {"k": "tenframe", "count": 6}],
            point="Both wings have 3, the same. 3 and 3 is 6, so double 3 is 6.", say="“Is it the same on both wings?”", student="“Double 3 is 6. I can see 3 and 3.”",
            ell="Frame: “I can see ___ and ___.”", tier2="Put a counter on each spot.",
            watch="Counting one wing only. Response: “Count both wings. In all?”"),
        _gd(intro="In this problem we play bingo. The card is 8.",
            steps=["Look at the card: 8.", "Build 8 cubes.", "Make 2 equal towers: 4 and 4.", "Cover 4 on the board."],
            tools=[{"k": "objects", "kind": "cube", "n": 8, "color": "red"}, {"k": "counters", "n": 8, "color": "red", "rows": 4}],
            point="Split 8 into 2 equal towers: 4 in each. So 8 is double 4.", say="“Which number doubled makes 8?”", student="“Double 4 is 8.”",
            ell="Frame: “This is double ___.”", tier2="Give 8 cubes to split into 2 towers.",
            watch="Covering 3 (guessing). Response: “Build it. 3 and 3 is 6, not 8.”"),
        _gd(intro="In this problem we look at the dot card and double it.",
            steps=["Look at the dot card: 1.", "Show 1 finger on each hand.", "Count: 2.", "Find 2 on the caterpillar."],
            tools=[{"k": "dice", "n": 2, "values": [1, 1], "doubles": True}, {"k": "counters", "n": 2, "color": "red"}],
            point="Double means the same again. The dot card shows 1; 1 and 1 is 2.", say="“Can you say it fast? How do you know?”", student="“Double 1 is 2.”",
            ell="Show the same fingers on both hands.", tier2="Use a real dice and cubes.",
            watch="Putting the counter on 1. Response: “Double it: the same again. 1 and 1?”"),
    ],
    youdo=[
        _gd(intro="In this problem we draw the same spots on the other wing.",
            steps=["Count the spots: 2.", "Draw 2 spots on the empty wing.", "Count all: 4."],
            tools=[{"k": "counters", "n": 4, "color": "red", "rows": 2}],
            point="A double needs the same on both wings. 2 here, so draw 2 there: 2 and 2 is 4.", ell="Frame: “Double 2 is 4.”", tier2="Put 2 real counters on the empty wing first.",
            tell="“The same on both wings.”",
            watch="Drawing 3 spots. Response: “Count both wings. Are they the same?”"),
        _gd(intro="In this problem we find the domino that shows a double.",
            steps=["Count both sides of each domino.", "Find the same on both sides.", "Circle it: 4 and 4."],
            tools=[{"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}, {"k": "counters", "n": 8, "color": "red", "rows": 4}],
            point="A double has the same on both sides: 4 and 4. 1 and 5 is not the same.", ell="Frame: “4 and 4. It is a double.”", tier2="Cover one side with a hand, count, then the other.",
            tell="“Look for the same on both sides.”",
            watch="Circling 1 and 5 (it makes 6). Response: “Is 1 the same as 5?”"),
        _gd(intro="In this problem we color the same tower. Then we count.",
            steps=["Count the red tower: 3.", "Color 3 cubes on the other tower.", "Count all: 6.", "Circle 6."],
            tools=[{"k": "objects", "kind": "cube", "n": 6, "color": "red"}, {"k": "tenframe", "count": 6}],
            point="★★ 2 towers of 3 are the same, a double. Count them all: 6.", ell="Frame: “I can see 3 and 3. Double 3 is 6.”", tier2="Build 2 real towers of 3.",
            tell="“Make it the same. Then count all.”",
            watch="Circling 3. Response: “Count both towers. In all?”"),
        _gd(intro="In this problem we work back. This is 10. What was doubled?",
            steps=["Count out 10 cubes.", "Make 2 equal towers.", "Each tower has 5.", "Circle 5."],
            tools=[{"k": "tenframe", "count": 10}, {"k": "objects", "kind": "cube", "n": 10, "color": "red"}],
            point="★★★ 10 split into 2 equal groups is 5 and 5, like 2 hands. So 10 is double 5.", ell="Frame: “This is double 5.”", tier2="Show 10 fingers: 5 on each hand.",
            tell="“Think: which 2 same numbers make 10?”",
            watch="Circling 4 or 6. Response: “Build it: 4 and 4 is 8. Try 5 and 5.”",
            reveals="Works back from a double. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we show double 4.",
            steps=["Look: 4 counters.", "Draw the same: 4 more.", "Count all: 8. Circle 8.", "Say: “Double 4 is 8.”"],
            tools=[{"k": "tenframe", "count": 8}, {"k": "objects", "kind": "cube", "n": 8, "color": "red"}],
            point="Build and name a double; then work back.", reveals="Says “Double 4 is 8.” Then “This is 6”: says 3. Note who needs cubes for each fact.",
            ell="Frame: “Double ___ is ___.”", tier2="Allow cubes or a ten frame.",
            watch="Says 5 (1 more). Note it; do not correct during the exit ticket."),
    ],
)

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


CB = lambda n, col="red": {"k": "objects", "kind": "cube", "n": n, "color": col}
TF = lambda n: {"k": "tenframe", "count": n}
DD = lambda a: {"k": "dotcards", "n": 2 * a, "layout": "domino", "parts": [a, a]}
FG = lambda n: {"k": "fingers", "n": n}
_add26(L, {
    "prereq": [
        _S(["Build towers of 3, 2 and 3 cubes.", "Stand them side by side.", "Find the 2 towers that are the same height."],
           ["Touch and count each tower: 3, 2, 3.", "Ring the 2 towers with 3."], "“3 and 3 are the same. 2 is not.”", [CB(3, "red"), CB(3, "blue")]),
        _S(["Put 2 apples or counters on one plate, 2 on another.", "Push them together.", "Count all: 4."],
           ["Point to the first 2, then the next 2.", "Count on: 3, 4. Circle 4."], "“2 and 2 make 4.”", [{"k": "counters", "n": 4, "color": "red", "rows": 2}, FG(4)]),
    ],
    "ido": [
        _S(["Put 5 red counters on the top row of a ten frame.", "Put 5 yellow on the bottom row: the same again.", "Count all: 10."],
           ["Point to the top row: 5.", "Point to the bottom row: 5. The frame is full: 10."], "“5 and the same again, 5, make 10. Double 5 is 10.”", [TF(10), FG(10)]),
        _S(["Count out 4 cubes.", "Share them into 2 towers, the same height.", "Each tower has 2."],
           ["Draw 4 dots.", "Draw a line to make 2 equal groups: 2 and 2."], "“4 is 2 and 2, the same. Double 2 is 4.”", [CB(4), DD(2)]),
    ],
    "wedo": [
        _S(["Put 3 counters on each wing of a paper ladybug.", "Match them in pairs: the same.", "Count all: 6."],
           ["Point to the spots on one wing: 3.", "Point to the other wing: 3. Count all: 6."], "“3 and 3, the same. Double 3 is 6.”", [DD(3), TF(6)]),
        _S(["Count out 8 cubes.", "Share them into 2 towers, the same height.", "Each tower has 4. Cover 4 on the board."],
           ["Draw 8 dots in 2 rows.", "Count one row: 4."], "“8 is 4 and 4. Double 4 is 8.”", [CB(8), DD(4)]),
        _S(["Show 1 finger on each hand.", "Count all: 2.", "Put a counter on 2 on the caterpillar."],
           ["Draw 1 dot and the same again: 1 dot.", "Count: 2."], "“1 and the same again is 2. Double 1 is 2.”", [{"k": "dice", "n": 2, "values": [1, 1], "doubles": True}, FG(2)]),
    ],
    "youdo": [
        _S(["Put 2 counters on one wing.", "Put the same, 2, on the other wing.", "Count all: 4."],
           ["Point to the 2 spots.", "Draw 2 spots on the empty wing. Count: 4."], "“The same on both wings: 2 and 2 make 4.”", [DD(2), {"k": "counters", "n": 4, "color": "red", "rows": 2}]),
        _S(["Give 3 real dominoes: 2 and 3, 4 and 4, 1 and 5.", "Count each side.", "Find the one with the same on both sides."],
           ["Point to each side of each domino.", "Count both sides: 4 and 4 match."], "“A double has the same on both sides: 4 and 4.”", [DD(4)]),
        _S(["Build a red tower of 3.", "Build the same tower: 3 cubes.", "Count all: 6."],
           ["Color 3 cubes in the empty tower.", "Count all the cubes: 6. Circle 6."], "“3 and 3 make 6. Double 3 is 6.”", [CB(6), TF(6)]),
        _S(["Count out 10 cubes.", "Share them into 2 towers, the same height.", "Each tower has 5."],
           ["Draw a ten frame with 10 dots.", "Point to the top row: 5. The bottom row: 5."], "“10 is 5 and 5. Double 5 is 10.”", [TF(10), CB(10)]),
    ],
    "exit": [
        _S(["Build a tower of 4 cubes.", "Build the same: 4 cubes.", "Count all: 8."],
           ["Put 4 dots in the ten frame, then 4 more.", "Count all: 8."], "“4 and 4 make 8. Double 4 is 8.”", [TF(8), CB(8)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Say the last number: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 5}],
          support=_S(["Put a counter on each dot.", "Move each counter as you count: 1 to 5."], ["Point to each dot.", "Check off each dot as you count."],
                     "“The last number is how many: 5.”", [{"k": "dotcards", "n": 5}, FG(5)])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 straight sides, all the same.", "Circle the square."],
          point="A square has 4 straight sides that are the same length and 4 corners.", ell="Frame: “This is a square.”",
          tier2="Trace each shape with a finger. Count the sides.", watch="Circling the triangle. Response: “Count the sides: 3 or 4?”",
          tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
          support=_S(["Hold a triangle, a square and a circle block.", "Run a finger around each. Count the sides."], ["Point to each side of the square.", "Count: 4 sides."],
                     "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the shorter pencil.", steps=["Look at the 2 pencils.", "Check the starts match.", "Find the one that stops first.", "Circle the blue pencil."],
          point="With the same start, the shorter one stops first.", ell="Frame: “The blue pencil is shorter.”",
          tier2="Line up 2 real pencils at the table edge.", watch="Circling the green pencil. Response: “Which one stops first?”",
          tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue pencil", "len": 5, "color": "blue"}, {"name": "green pencil", "len": 8, "color": "green"}]}],
          support=_S(["Line up 2 real pencils at the table edge.", "Look at the other ends."], ["Point to where each pencil stops.", "The blue one stops first: shorter."],
                     "“Same start. The one that stops first is shorter.”",
                     [{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue pencil", "len": 5, "color": "blue"}, {"name": "green pencil", "len": 8, "color": "green"}]}])),
    _gd26(intro="In this box we make groups of 2.", steps=["Circle 2 seeds.", "Circle 2 more.", "Keep going.", "Count the groups: 3."],
          point="Each group has 2. We count the groups, not the seeds.", ell="Frame: “There are 3 groups of 2.”", tier2="Put real seeds or counters in pairs on plates.",
          watch="Saying 6 (the seeds). Response: “Count the circles, not the seeds.”", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}],
          support=_S(["Put 6 counters on the table.", "Push them into pairs: 2 on each plate.", "Count the plates: 3."], ["Draw a ring around 2 dots.", "Ring the next 2. Count the rings: 3."],
                     "“2 in each group. 3 groups.”", [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, {"k": "counters", "n": 6, "color": "red", "rows": 2}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Doubles: two equal cube towers side by side, the ten frame / counters in 2 equal rows,
# double dice and dominoes, and the mirror (symmetry, planned) for the ladybug and butterfly wings.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
CU, CT, TF = bt.CU, bt.CT, bt.TF
D = lambda n: [CU(n, n), CT(2 * n, rows=n), bt.DI(n, n, doubles=True)]
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(5, "dice"), bt.CM(5, "counter", "line")], [o("warm", 1, show=["sides"]), bt.PB(["square", "triangle"])],
             [o("warm", 2), bt.ML(5, 8, "pencil", mode="lengths")], [o("warm", 3), CT(6, rows=2)]],
    "prereq": [[CU(3, 2, 3), bt.ML(3, 3, "cube", mode="towers")], [CT(4, rows=2), bt.DC(4, "domino", parts=[2, 2]), bt.FG(4)]],
    "ido": [[TF(5, 5), CU(5, 5), bt.FG(10)], [CU(2, 2), CT(4, rows=2), bt.DI(2, 2, doubles=True)]],
    "wedo": [[CT(6, rows=3), bt.SYM(line="vertical", cells=[[0, 0], [0, 1], [1, 2]], complete=True), bt.DC(6, "domino", parts=[3, 3])], D(4),
             [bt.DI(1, 1, doubles=True), CT(2), bt.NT(1, 10, marker=2)]],
    "youdo": [[CT(4, rows=2), bt.SYM(line="vertical", cells=[[0, 0], [1, 1]], complete=True)], [bt.DC(8, "domino", parts=[4, 4]), CU(4, 4), bt.DI(4, 4)],
              [CU(3, 3), TF(3, 3)], [TF(5, 5), CU(5, 5), bt.FG(10)]],
    "exit": [[CU(4, 4), TF(4, 4), bt.DI(4, 4, doubles=True)]],
})
_sst(L, {
    "warm": [(bt.CT(5), o("warm", 0)), (bt.PB(["square", "triangle"]), o("warm", 1)), (o("warm", 2), o("warm", 2)), (CT(6, rows=2), o("warm", 3))],
    "prereq": [(CU(3, 2, 3), bt.ML(3, 3, "cube", mode="towers")), (CT(4, rows=2), bt.DC(4, "domino", parts=[2, 2]))],
    "ido": [(CU(5, 5), TF(5, 5)), (CU(2, 2), CT(4, rows=2))],
    "wedo": [(CT(6, rows=3), bt.DC(6, "domino", parts=[3, 3])), (CU(4, 4), CT(8, rows=4)), (bt.DI(1, 1, doubles=True), bt.NT(1, 10, marker=2))],
    "youdo": [(CT(4, rows=2), bt.SYM(line="vertical", cells=[[0, 0], [1, 1]], complete=True)), (CU(4, 4), bt.DC(8, "domino", parts=[4, 4])), (CU(3, 3), TF(3, 3)), (CU(5, 5), TF(5, 5))],
    "exit": [(CU(4, 4), TF(4, 4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'hideNames': True, 'show': ['sides']}),
        dict(mode='point', prompt='Point to the shorter one.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top pencil (blue)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'blue pencil', 'len': 5, 'color': 'blue'}, {'name': 'green pencil', 'len': 8, 'color': 'green'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 groups of 2', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the 2 towers that are the same.', choices=['left', 'middle', 'right'], answer='left', answers=['left', 'right'], at=['left', 'right'], correct_when='Points to the first and the last towers (3 and 3)', tool={'k': 'cube', 'towers': [3, 2, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 4, 'color': 'red', 'rows': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10. “Double 5 is 10.”', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='point', prompt='Point to the number that was doubled to make 4.', correct_when='Points to 2. “Double 2 is 4.”', tool={'k': 'cube', 'towers': [2, 2]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many spots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6. “Double 3 is 6.”', tool={'k': 'counters', 'n': 6, 'color': 'red', 'rows': 3}),
        dict(mode='point', prompt='Point to the number doubled to make 8.', correct_when='Points to 4. Put a counter on 4. “Double 4 is 8.”', tool={'k': 'cube', 'towers': [4, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. Put a counter on 2.', tool={'k': 'dice', 'n': 2, 'values': [1, 1], 'doubles': True}),
    ],
    "youdo": [
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 2 spots drawn; double 2 is 4', tool={'k': 'counters', 'n': 4, 'color': 'red', 'rows': 2}),
        dict(mode='point', prompt='Point to the domino that shows a double.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle domino (4 and 4)', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 3 cubes colored; circle 6 (double 3 is 6)', tool={'k': 'cube', 'towers': [3, 3]}),
        dict(mode='tap', card='number', prompt='Point to the number doubled to make 10.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5 (double 5 is 10)', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the number card for double 4.', choices=[6, 8, 10], answer=8, correct_when='Shows the 8 card: 4 and 4 make 8. “Double 4 is 8.”', tool={'k': 'cube', 'towers': [4, 4]}),
    ],
})
