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
             a="0 monkeys left. “There are zero monkeys.”",
             notes="Sing Five Little Monkeys from 3. Children act the monkeys. Take 1 counter off the five frame each verse. "
                   "Hold up the numeral each time. At the end ASK: 'How many monkeys now?' All say: 'Zero. There are zero monkeys.'"),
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
    "We Do": """<h4>Whole-class activities</h4><p>Five Little Monkeys back to 0 on a five frame, an empty plate of dates, sort zero and not zero.</p>
<h4>Watch for</h4><ul><li><b>Thinks you need an object to count:</b> “There are none. That is zero.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: find the empty bowl and tree. Leave the mixed pictures (★★★) for later.</p>""",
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
        tools=[{"k": "counters", "n": 3, "color": "orange"}, {"k": "tenframe", "count": 0}],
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
        point="Zero comes after 1 when we count back: the last monkey goes, so none are left.", say="“How many monkeys now? How do you know?”", student="“There are zero monkeys.”",
        ell="Children act the monkeys and sit down.", tier2="Take real counters off the five frame.",
        watch="Stopping at 1. Response: “Take the last one. 1 less than 1 is none: zero.”"),
    _gd(intro="We find zero dates.",
        steps=["Count the dates: 3.", "Take them away one by one.", "Say: “There are zero dates.”"],
        tools=[{"k": "counters", "n": 3, "color": "brown"}],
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
