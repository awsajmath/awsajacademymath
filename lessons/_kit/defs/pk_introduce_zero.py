"""PK4 · Introduce zero (WRM Reception Spring Block 1 Step 1).
Sources: the teaching slides (where can you see zero? an empty field and a field of sheep, a tree with apples and a tree
with none, a plate of carrots and an empty plate, an empty fish bowl: “There are zero ___”), the step page (notes and
guidance, key questions, sentence stems, adult-led learning: Five Little Monkeys counting back on a five frame, zero and
not zero pictures, a zero hunt, Zero is the Leaves on the Tree) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, line_of, numcard, numcards, fiveframe, INK
from defs._pk_b3 import V, opts, shape, dish, fishbowl, tree, fist, hoops_txt, arrow, dotcard

L = dict(
    id="PK_Introduce_zero", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack"],
    grade="PK4",
    title="Introduce zero",
    ican="I can find zero.",
    ccss="K.CC.A.3, K.CC.B.4",
    wrm="WRM Reception · Spring Block 1 · Step 1",
    warm_domains=["Shapes", "Number"],
    prereq=[
        dict(q=f'Count the strawberries.{V(line_of("strawberry", 5, s=66, gap=20))}', a="5", slide="Count the strawberries."),
        dict(q=f'Circle the plate with <b>none</b>.{V(opts(dish(2, s=56, W=200, H=120), dish(0, W=200, H=120), gap=30))}', a="the empty plate (on the right)",
             slide="Circle the plate with none."),
    ],
    intro=dict(
        vocab=[("zero", "none, nothing there"), ("0", "the numeral for zero"), ("none", "not one")],
        svg=side(dish(0, W=240, H=140), numcard(0, w=100, h=120, fs=86), gap=50),
        rule="Zero means none. We write zero as 0.",
        stem="There are zero ___.",
    ),
    ido=[
        dict(prompt="Find zero. Count the fish.", svg=side(fishbowl(3, 200), fishbowl(0, 200), gap=60),
             a="The empty bowl. “There are zero fish.”",
             notes="SHOW the 2 bowls. Count the fish in the first bowl: 3. Point to the second bowl. ASK: 'How many fish?' "
                   "SAY: 'None. There are zero fish.' Hold up the 0 card. All say: 'There are zero fish.'"),
        dict(prompt="Find zero. Count the apples.", svg=side(tree(4, 200), tree(0, 200), gap=60),
             a="The tree with no apples. “There are zero apples.”",
             notes="Count the apples on the first tree: 4. Point to the second tree. ASK: 'How many apples?' "
                   "SAY: 'Zero. There are zero apples.' Show the 0 card next to the tree."),
    ],
    wedo=[
        dict(prompt="Count back: 3, 2, 1, 0.", svg=stack(*[side(fiveframe(n, "counter", s=56), numcard(n, w=60, h=70, fs=48), gap=24) for n in (3, 2, 1, 0)], gap=12),
             a="3, 2, 1, 0: 0 counters left. “There are zero counters.”",
             notes="Sing Five Little Monkeys from 3. Children act the monkeys. Take 1 counter off the five frame each verse. "
                   "Hold up the numeral each time. At the end ASK: 'How many counters now?' All say: 'Zero. There are zero counters.'"),
        dict(prompt="Count the dates on each plate. Find zero.", svg=side(dish(3, W=260, H=150), dish(0, W=260, H=150), gap=40),
             a="The empty plate is zero dates. The other plate has 3.",
             notes="Put 3 real dates (or counters) on a plate. Eat or take them one by one: '2, 1, 0. All gone.' "
                   "ASK: 'How many dates?' All say: 'There are zero dates.'"),
        dict(prompt="Sort: zero or not zero.", svg=hoops_txt(("0", "not 0"), inside=((fiveframe(0, s=36), dish(0, W=110, H=70)), (dotcard(3, s=70), fishbowl(2, 80))), w=270, h=160),
             a="0: the empty five frame and the empty plate. Not 0: the 3 dots and the 2 fish.",
             notes="Show picture cards. A child names one and puts it in a hoop. ASK: 'Is it zero? How do you know?' "
                   "Frame: 'I know it is zero because there are none.' / 'It is not zero because I can see ___.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the bowl with zero fish.", svg=opts(fishbowl(2, 150), fishbowl(0, 150), gap=40, write=True),
             a="the empty bowl (on the right)"),
        dict(stars=1, prompt="Circle the tree with zero apples.", svg=opts(tree(0, 150), tree(3, 150), gap=40, write=True),
             a="the tree with no apples (on the left)"),
        dict(stars=2, prompt="Circle the 0.", svg=numcards([3, 0, 5], w=80, h=100, fs=70, gap=40), a="0 (in the middle)"),
        dict(stars=3, prompt="Circle the pictures that show zero.", svg=opts(fiveframe(0, s=44), tree(2, 120), fist(110), gap=24, write=True),
             a="the empty five frame and the closed hand"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the picture that shows zero.", svg=opts(dish(0, W=240, H=140), dish(4, s=54, W=240, H=140), gap=60, write=True), work="",
             a="the empty plate; the child says “There are zero dates.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the rectangle.{V(opts(shape("circle", 80), shape("rect", 90), shape("tri", 80)))}', a="the rectangle (in the middle)",
         slide="Circle the rectangle.", strand="Shapes", when="last week", calc=False),
    dict(q=f'Count the cubes.{V(line_of("cube", 5, s=60, gap=18))}', a="5", slide="Count the cubes.", strand="Number", when="last month", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will learn zero. Zero means none."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 1 · Introduce zero"
L["guide_url"] = "https://drive.google.com/file/d/1LygWJN4HJopTCWCMtRTZWwY1oS50LHdx/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Zero means none, nothing there. We say “zero” and write 0: “There are zero ___.”</p>
<div class="dnm"><b>Do not miss:</b> say “zero”, not “nothing”. Show the 0 card next to every empty picture.</div>
<h4>Key model</h4><p>A full picture beside an empty one (a plate, a bowl, a tree), and a five frame counting back to 0.</p>
<h4>Avoid</h4><p>Drilling how to write 0. Saying 0 is “not a real number”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: the rectangle, counting to 5.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 5 strawberries.</li><li>Point to the plate with none.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 5 objects, count real objects on a five frame first, one by one.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>zero</b> = none, nothing there</li><li><b>0</b> = the numeral for zero</li><li><b>none</b> = not one</li></ul>
<h4>Teacher words</h4><ul><li>“Where can you see zero?”</li><li>“How many can you see?”</li><li>“How do you know it is zero?”</li></ul>
<h4>Resources</h4><p>2 plates and real dates or counters, five frames, numeral cards 0 to 5, zero and not zero picture cards, 2 hoops, Zero is the Leaves on the Tree (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A bowl of 3 fish and an empty bowl: zero fish.</li><li>A tree of 4 apples and a bare tree: zero apples.</li><li>Show the 0 card each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “nothing”:</b> “Yes, nothing. We call it zero.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the first bowl is counted (2 fish); children count the second bowl, say “zero fish” and circle it. Then Five Little Monkeys back to 0 on a five frame, an empty plate of dates, sort zero and not zero.</p>
<h4>Watch for</h4><ul><li><b>Thinks you need an object to count:</b> “There are none. That is zero.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (circle the one with zero: the bowl, the tree, the plate). Leave circling the 0 and the mixed pictures (Extra Practice) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, on the carpet)</h4><ul><li>Child circles the empty plate and says why: “none”.</li><li>Child finishes: “There are zero ___.” (dates)</li></ul>
<h4>Show call</h4><p>Hold up an empty box. “How many pencils? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are zero ___.” “I know it is zero because ___.”</p><h4>Support</h4><p>A 0 card on the table.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: count the sides of each shape; move each cube as you count.")
for p, g in zip(L["prereq"], [
    _gd(intro="We count the strawberries.", steps=["Touch each strawberry once.", "Say one number for each.", "Say the last number: 5."],
        tools=[{"k": "counters", "n": 5, "color": "red"}, {"k": "tenframe", "count": 5}],
        point="Count 5: one touch, one number. The last number is how many.", say="“How many strawberries? How do you know?”", ell="Frame: “There are 5 strawberries.”",
        tier2="Put a counter on each strawberry.", watch="Missing one. Response: “Touch each one. Put a counter on it.”"),
    _gd(intro="We find the plate with none.", steps=["Look at both plates.", "Find the plate with nothing on it.", "Circle it."],
        tools=[{"k": "tenframe", "count": 0}],
        point="None means nothing there: the plate is empty.", say="“Which plate has none? How do you know?”", ell="Act it out: “all gone” with empty hands.",
        tier2="Use 2 real plates.", watch="Circling the full plate. Response: “Is anything on this plate? Where are there none?”",
        stuck="Gate: if “none” is not secure, act out “all gone” with real food before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Zero means none. We write 0.",
                       ell="Pre-teach 3 words: zero (show empty hands), 0 (show the card), none (shake your head).",
                       student="“There are zero ___.” Rehearse: choral, partner, on your own.",
                       tier2="Take real objects away one by one until none are left.")
for p, g in zip(L["ido"], [
    _gd(intro="We find zero fish.",
        steps=["Count the fish in the first bowl: 3.", "Look at the second bowl.", "Say: “There are zero fish.”", "Show the 0 card."],
        tools=[{"k": "objects", "items": [{"kind": "fish", "n": 3, "color": "orange"}]}, {"k": "tenframe", "count": 0}],
        point="Zero means none. An empty bowl has zero fish, because there are no fish to count.", say="“How many fish? How do you know?”", student="“There are zero fish.”",
        ell="Point and say “zero” with empty hands.", tier2="Use a real bowl and toy fish.",
        watch="Counting the water. Response: “We count fish, not water. Are there any fish? None: zero.”"),
    _gd(intro="We find zero apples.",
        steps=["Count the apples on the first tree: 4.", "Look at the second tree.", "Say: “There are zero apples.”"],
        tools=[{"k": "tenframe", "count": 0}],
        point="Zero means none there: no apples on the tree, so zero apples.", say="“How many apples on this tree? How do you know?”", student="“There are zero apples.”",
        ell="Frame: “There are zero ___.”", tier2="Take paper apples off a tree picture.",
        watch="Counting the leaves. Response: “We count apples, not leaves. Are there any apples?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We count back to zero.",
        steps=["Start with 3 counters.", "Take 1 away. Say 2.", "Take 1 away. Say 1.", "Take 1 away. Say 0."],
        tools=[{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="Zero comes after 1 when we count back: the last counter goes, so none are left.", say="“How many counters now? How do you know?”", student="“There are zero counters.”",
        ell="Children act the monkeys and sit down.", tier2="Take real counters off the five frame.",
        watch="Stopping at 1. Response: “Take the last one. 1 less than 1 is none: zero.”"),
    _gd(intro="We find zero dates.",
        steps=["Count the dates: 3.", "Take them away one by one.", "Say: “There are zero dates.”"],
        tools=[{"k": "counters", "n": 3, "color": "red"}, {"k": "tenframe", "count": 0}],
        point="When all are gone, there are zero.", say="“Is it zero? How do you know?”", student="“There are zero dates.”",
        ell="Frame: “All gone. Zero.”", tier2="Do it with real objects.",
        watch="Saying “none” only. Response: “Yes. None is zero. We write it 0.”"),
    _gd(intro="We sort zero and not zero.",
        steps=["Name the picture.", "Ask: “Is it zero?”", "Put it in a hoop.", "Say why."],
        tools=[{"k": "tenframe", "count": 0}],
        point="Zero pictures have none of the things: an empty frame, an empty plate.", say="“How do you know it is zero?”", student="“It is zero because there are none.”",
        ell="Forced choice: “zero or not zero?”", tier2="Start with 2 cards only.",
        watch="Putting the fish bowl with water in 0. Response: “Can you see fish? Then it is not zero fish.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find zero fish.",
        steps=["Look at each bowl.", "Find the bowl with no fish.", "Circle it."],
        tools=[{"k": "tenframe", "count": 0}],
        point="Zero fish means the bowl has none.", ell="Frame: “There are zero fish.”", tier2="Count the fish in each bowl with the child.",
        tell="“Look for none.”", watch="Circling the fish. Response: “That bowl has fish. Which bowl has none?”"),
    _gd(intro="In this problem we find zero apples.",
        steps=["Look at each tree.", "Find the tree with no apples.", "Circle it."],
        tools=[{"k": "tenframe", "count": 0}],
        point="Zero apples means the tree has none.", ell="Frame: “There are zero apples.”", tier2="Cover the apples with a finger: none left?",
        tell="“Look for none.”", watch="Circling the tree with apples. Response: “Count the apples. Which tree has none?”"),
    _gd(intro="In this problem we find the numeral 0.",
        steps=["Point to each numeral.", "Say its name.", "Circle the 0."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5}],
        point="★★ 0 is the numeral we write for zero: none.", ell="Frame: “This is zero.”", tier2="Trace a 0 card with a finger.",
        tell="“0 is the number for none.”", watch="Circling 5 or 3. Response: “5 and 3 have things. Which one means none?”"),
    _gd(intro="In this problem we find all the zero pictures.",
        steps=["Look at each picture.", "Ask: “Is it zero?”", "Circle every zero picture."],
        tools=[{"k": "tenframe", "count": 0}],
        point="★★★ Zero can look different: an empty frame, a closed hand. Both show none.", ell="Frame: “It is zero because ___.”", tier2="Show a real empty five frame and a fist.",
        tell="“There are 2 zero pictures.”", watch="Missing the fist. Response: “How many fingers are up? None: zero.”",
        reveals="Sees zero in different pictures."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find the picture that shows zero.",
        steps=["Look at both plates.", "Circle the plate with zero.", "Say: “There are zero dates.”"],
        tools=[{"k": "tenframe", "count": 0}],
        point="Recognize zero and say why: there are none.", reveals="Circles the empty plate and says “none” or “zero”.",
        ell="Frame: “There are zero ___.”", tier2="Use 2 real plates.",
        watch="Circling the full plate. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(5), _E[0], _E[1], w.pattern_next(["star", "ball", "star", "ball"], ["ball", "star", "car"], "star", when="last term")])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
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


_TF = lambda n: {"k": "tenframe", "count": n}
_OB = lambda kind, n, col=None: {"k": "objects", "items": [dict({"kind": kind, "n": n}, **({"color": col} if col else {}))]}
_add26(L, {
    "prereq": [
        _S(["Put a counter on each strawberry.", "Move each counter to a five frame: 1 to 5."], ["Touch each strawberry and count.", "Say the last number: 5."],
           "“1, 2, 3, 4, 5. There are 5 strawberries.”", [_TF(5)]),
        _S(["Put 2 counters on one plate and none on the other.", "Point to the plate with none."], ["Point to each plate.", "Circle the plate with nothing on it."],
           "“This plate has none.”", [_TF(2), _TF(0)]),
    ],
    "ido": [
        _S(["Put 3 counters in one bowl and none in the other.", "Count each bowl: 3, then none.", "Put the 0 card by the empty bowl."], ["Point to each fish and count: 3.", "Point to the empty bowl: zero."],
           "“There are zero fish. We write 0.”", [_OB("fish", 3, "orange"), _TF(0)]),
        _S(["Put 4 counters on a paper tree, none on the other.", "Count each tree."], ["Count the apples on the first tree: 4.", "Point to the bare tree: zero."],
           "“There are zero apples.”", [_OB("apple", 4, "red"), _TF(0)]),
    ],
    "wedo": [
        _S(["Put 3 counters on a five frame.", "Take 1 off each verse: 2, 1, 0.", "Hold up the numeral each time."], ["Point to each five frame.", "Count the counters: 3, 2, 1, 0."],
           "“3, 2, 1, zero. There are zero counters.”", [_TF(3), {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}]),
        _S(["Put 3 real dates on a plate.", "Take them one by one: 2, 1, 0."], ["Count the dates on each plate: 3 and none.", "Put the 0 card by the empty plate."],
           "“All gone. There are zero dates.”", [{"k": "counters", "n": 3, "color": "red"}, _TF(0)]),
        _S(["Make 2 hoops: 0 and not 0.", "Hold up each card. Can you see any?", "Put it in a hoop."], ["Point to each picture.", "Say “zero” or “not zero”."],
           "“It is zero because there are none.”", [{"k": "dotcards", "n": 3}, _TF(0)]),
    ],
    "youdo": [
        _S(["Put 2 counters in one cup, none in the other.", "Find the cup with none."], ["Count the fish in each bowl.", "Circle the bowl with none."],
           "“There are zero fish in this bowl.”", [_OB("fish", 2, "orange"), _TF(0)]),
        _S(["Put 3 counters on one paper tree, none on the other.", "Find the tree with none."], ["Count the apples on each tree.", "Circle the tree with none."],
           "“There are zero apples on this tree.”", [_OB("apple", 3, "red"), _TF(0)]),
        _S(["Lay number cards 3, 0, 5.", "Put an empty plate by the 0."], ["Point to each card and say it.", "Circle the 0."],
           "“This is 0. It means none.”", [{"k": "numcards", "from": 0, "to": 5}]),
        _S(["Hold up a closed fist: zero fingers.", "Show an empty five frame."], ["Count what you see in each picture.", "Circle the ones with none."],
           "“No fingers up. Zero.”", [_TF(0), {"k": "fingers", "n": 0}]),
    ],
    "exit": [
        _S(["Show a plate with 4 counters and an empty plate.", "Point to the plate with none."], ["Count the dates on each plate.", "Circle the one with none."],
           "“There are zero dates.”", [{"k": "counters", "n": 4, "color": "red"}, _TF(0)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1 to 5.", "Say: “5.”"],
          point="Touch each finger once. The last number we say is how many.", ell="Frame: “There are 5 fingers.”", tier2="Show the same fingers on your hand.",
          watch="Counting a finger twice. Response: “One touch, one number.”",
          tools=[{"k": "fingers", "n": 5}],
          support=_S(["Hold up your hand like the picture.", "Touch each finger and count: 1 to 5."], ["Point to each finger in the picture.", "Say the last number."],
                     "“5 fingers. A whole hand is 5.”", [{"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find the rectangle.", steps=["Look at the 3 shapes.", "Count the sides of each.", "Circle the rectangle."],
          point="A rectangle has 4 straight sides: 2 long and 2 short.", ell="Frame: “This is a rectangle.”", tier2="Trace a real rectangle tile.",
          watch="Circling the triangle. Response: “Count its sides: 3. A rectangle has 4.”",
          tools=[{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"]}],
          support=_S(["Hold a rectangle tile.", "Lay it on each shape. Which one fits?"], ["Count the sides of each shape.", "Circle the one with 4."],
                     "“2 long sides, 2 short sides. A rectangle.”", [{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"]}])),
    _gd26(intro="In this box we count the cubes.", steps=["Touch each cube.", "Count: 1 to 5.", "Say: “5.”"],
          point="The last number we say tells how many cubes.", ell="Frame: “There are 5 cubes.”", tier2="Count real cubes and move each one.",
          watch="Missing a cube. Response: “Start at the end. Touch each one.”",
          tools=[{"k": "tenframe", "count": 5}],
          support=_S(["Line up 5 real cubes.", "Move each one as you count."], ["Put a counter on each cube in the picture.", "Count the counters: 5."],
                     "“1, 2, 3, 4, 5. There are 5 cubes.”", [{"k": "counters", "n": 5, "color": "red"}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say: star, ball, star, ball.", "Ball was last.", "Circle the star."],
          point="The part star, ball repeats, so after ball comes star.", ell="Frame: “Star comes next.”", tier2="Build it with real objects.",
          watch="Circling the ball. Response: “Say it with me: star, ball, star, ball ... ?”",
          tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}],
          support=_S(["Lay a real star and ball: star, ball, star, ball.", "Say it. Add the next one."], ["Point and say each picture.", "Circle what comes next."],
                     "“Star, ball, star, ball ... star.”", [{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Zero: the empty five frame (nothing to count), countmat (planned: an empty mat, "How many?
# 0"), the closed hand (fingers 0), the number track from 0 and numeralwrite (planned) for the numeral 0.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
Z = bt.TF5(0)
CM0 = lambda kind: bt.CM(0, kind, "scatter")
_sb(L, {
    "warm": [[bt.FG(5), bt.CM(5, "counter", "line"), bt.DC(5)], [o("warm", 1, show=["sides", "vertices"]), bt.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]], show=["sides"])],
             [bt.TF5(5), bt.CU(5), bt.CM(5, "cube", "line")], [o("warm", 3), bt.AP("AB", 2, 1), bt.PM("AB", "colors", 2, 1)]],
    "prereq": [[bt.CM(5, "strawberry", "line"), bt.CT(5), bt.TF5(5)], [Z, CM0("counter"), bt.FG(0)]],
    "ido": [[CM0("fish"), Z, bt.OB("fish", 3, "orange")], [CM0("apple"), Z, bt.FG(0)]],
    "wedo": [[bt.NT(5, 0, marker=3), bt.TF5(3), bt.FG(3)], [Z, bt.CT(3), CM0("date")], [Z, bt.DC(0), bt.FG(0)]],
    "youdo": [[Z, CM0("fish")], [Z, CM0("apple")], [bt.NT(0, 5), bt.NW(0), bt.NC(0, 5)], [Z, bt.FG(0), bt.DC(0)]],
    "exit": [[Z, CM0("date"), bt.NW(0)]],
})
_sst(L, {
    "warm": [(bt.FG(5), bt.CM(5, "counter", "line")), (bt.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]], show=["sides"]), o("warm", 1)), (bt.CU(5), bt.TF5(5)), (bt.PM("AB", "objects", 2, 1), o("warm", 3))],
    "prereq": [(bt.CT(5), bt.TF5(5)), (CM0("counter"), Z)],
    "ido": [(CM0("fish"), Z), (CM0("apple"), Z)],
    "wedo": [(bt.FG(3), bt.NT(5, 0, marker=3)), (bt.CT(3), Z), (bt.FG(0), Z)],
    "youdo": [(CM0("fish"), Z), (CM0("apple"), Z), (bt.NW(0), bt.NT(0, 5)), (bt.FG(0), Z)],
    "exit": [(CM0("date"), Z)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fingers', 'n': 5}),
        dict(mode='point', prompt='Point to the rectangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the rectangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'rectangle', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5, 'five': True}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['star', 'ball'], answer='star', correct_when='Points to or taps star: the star (in the middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many strawberries on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'strawberry', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the plate with none.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty plate (on the right)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to zero.', correct_when='Points to The empty bowl. “There are zero fish.”', tool={'k': 'countmat', 'n': 0, 'kind': 'fish', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to zero.', correct_when='Points to The tree with no apples. “There are zero apples.”', tool={'k': 'countmat', 'n': 0, 'kind': 'apple', 'layout': 'scatter'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the 0 card): 3, 2, 1, 0: 0 counters left. “There are zero counters.”', tool={'k': 'numbertrack', 'from': 5, 'to': 0, 'marker': 3}),
        dict(mode='point', prompt='Point to zero.', correct_when='Points to The empty plate is zero dates. The other plate has 3.', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='sort', prompt='Put each one in its group.', groups={'0': ['empty five frame', 'empty plate'], 'Not 0': ['3 dots', '2 fish']}, correct_when='Moves or points each one to its group: 0: empty five frame, empty plate; Not 0: 3 dots, 2 fish', tool={'k': 'tenframe', 'count': 0, 'five': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the bowl with zero fish.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty bowl (on the right)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='point', prompt='Point to the tree with zero apples.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the tree with no apples (on the left)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='point', prompt='Point to the 0.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to 0 (in the middle)', tool={'k': 'numbertrack', 'from': 0, 'to': 5}),
        dict(mode='point', prompt='Point to the pictures that show zero.', correct_when='Points to the empty five frame and the closed hand', tool={'k': 'tenframe', 'count': 0, 'five': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the picture that shows zero.', correct_when='Points to the empty plate; the child says “There are zero dates.”', tool={'k': 'tenframe', 'count': 0, 'five': True}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do 1 type, find zero): the first bowl is counted (2 fish); children count the second bowl and circle zero
add_problem(L, "wedo", dict(prompt="Find zero. Count the fish.", svg=side(caption(fishbowl(2, 200), "2 fish", fs=34), caption(fishbowl(0, 200), "? fish", fs=34), gap=60),
                            a="The empty bowl. “There are zero fish.”",
                            notes="Partly worked: the first bowl is counted (2 fish). Children count the second bowl: none. They say “There are zero fish.” and circle it."),
            dict(intro="In this problem we finish the last step.", point="The first bowl is counted: 2 fish. The second bowl has none: zero fish. We write 0.",
                 steps=["Read the first bowl with me: 2 fish.", "Look in the second bowl. How many fish? None.", "Children say “zero fish” and circle the empty bowl."],
                 say="“This bowl has 2 fish. How many fish in this bowl? None. What do we call none?”", student="“There are zero fish.”",
                 ell="Frame: “There are zero ___.” Show empty hands for none.", tier2="2 real cups: put 2 counters in one, none in the other.",
                 watch="Saying “nothing”. Response: “Yes, nothing. We call it zero.”",
                 stuck="Reteach the prerequisite: none means not one. Eat or take away real snacks one by one: “All gone. None.”",
                 tools=[_OB("fish", 2, "orange"), _TF(0)]),
            _S(["Put 2 counters in one cup and none in the other.", "Count the first cup with the class: 2.", "Children look in the second cup: none. Put the 0 card there."],
               ["Point to “2 fish”.", "Point to the empty bowl: zero fish. Circle it."], "“2 fish here. None here: zero fish.”", [_OB("fish", 2, "orange"), _TF(0)]),
            best=[Z, CM0("fish"), bt.NC(0, 5)], tools=(CM0("fish"), Z),
            nopencil=dict(mode='point', prompt='Point to the bowl with zero fish.', choices=['left', 'right'], answer='right', at='right',
                          correct_when='Points to the empty bowl (on the right): “There are zero fish.”', tool={'k': 'tenframe', 'count': 0, 'five': True}),
            at=0)
# decision 7: 3 ★ problems of one type in a row (circle the one with zero): the bowl, the tree and a new plate of dates
add_problem(L, "youdo", dict(stars=1, prompt="Circle the plate with zero dates.", svg=opts(dish(3, s=56, W=220, H=130), dish(0, W=220, H=130), gap=40),
                             a="the empty plate (on the right)"),
            dict(intro="In this problem we find the plate with zero dates.", steps=["Count the dates on each plate.", "Find the plate with none.", "Circle it."],
                 point="★ Zero means none: the empty plate has zero dates.", ell="Frame: “There are zero dates.”", tier2="Use 2 real plates and counters.",
                 tell="“Look for none.”", watch="Circling the plate with 3. Response: “How many dates on it? Is it none?”",
                 stuck="Reteach the prerequisite: none means not one. Eat or take away real snacks one by one: “All gone. None.”",
                 tools=[_OB("date", 3), _TF(0)]),
            _S(["Put 3 counters on one plate, none on the other.", "Find the plate with none."], ["Count the dates on each plate.", "Circle the plate with none."],
               "“There are zero dates on this plate.”", [_OB("date", 3), _TF(0)]),
            best=[Z, CM0("date")], tools=(bt.CT(3), Z),
            nopencil=dict(mode='point', prompt='Point to the plate with zero dates.', choices=['left', 'right'], answer='right', at='right',
                          correct_when='Points to the empty plate (on the right)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
            at=2)
_N = "Reteach the prerequisite: none means not one. Eat or take away real snacks one by one: “All gone. None.”"
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: one touch, one number. Move 5 counters onto a five frame, one at a time."), (None, None)],
    "ido": [(None, _N), (None, _N)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: count back. Show 3 fingers, fold 1 at a time: 2, 1, 0."), (None, _N),
             (None, "Reteach the prerequisite: zero or not zero. Hold up an empty cup, then a cup with 1 counter: “Any? None?”")],
    "youdo": [(None, _N), (None, _N), (None, None), (None, "Reteach the prerequisite: the numeral 0. Put the 0 card on an empty plate, the 3 card on 3 counters."),
              (None, "Reteach the prerequisite: zero fingers. Hold up a closed fist: “How many fingers? None. Zero.”")],
    "exit": [("“Circle the picture that shows zero. How many dates?”", _N)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the one with zero" problems
