"""PK4 · Compare size (Block 2, W03).
Sources: WRM Reception Autumn Block 2 (Talk about measure and pattern) Step 1: the teaching slides (a small bear and a big
bear: "This bear is small/big.", "The big bear needs the big plate / spoon / cup / cake"; fill a picnic basket with items of
two sizes and match them to the bears), the step page (key questions, sentence stems, adult-led activities: teddy bears'
picnic, ribbons longer and shorter, wrapping objects, big and little houses, tall and short towers) and its Guide D
teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, match, bigsmall, tower, ribbon, row, lined, _w, V, RED, BLU, YEL, GRN)
from defs._pk_a import pkpic
import svg


def bears(item=None, s_big=170, s_small=80):
    """the small bear and the big bear, each with an item of its size beside it (item=None: bears only)."""
    a = one("teddy", s_small)
    b = one("teddy", s_big)
    if item:
        a = side(a, one(item, s_small * 0.6), gap=10, valign="bottom")
        b = side(b, one(item, s_big * 0.55), gap=10, valign="bottom")
    return side(a, b, gap=70, valign="bottom")


def two_items(kind, big=130, small=60, gap=60, swap=False, col=None):
    a, b = one(kind, big, col), one(kind, small, col)
    return side(*((b, a) if swap else (a, b)), gap=gap, valign="bottom")


L = dict(
    id="PK_Compare_size", warm_h=30, check_h=46,
    tools=["unitmeasure", "objects"],
    grade="PK4",
    title="Compare size",
    ican="I can find the big one and the small one.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Autumn Block 2 · Step 1",
    warm_domains=["Compare amounts", "Sorting"],
    warm=[
        dict(low=dict(q=f'Circle the set with more.{V(_w(stack(frame(row(["star"] * 4, s=50, gap=12), pad=8), frame(row(["star"], s=50), pad=8), gap=14)))}', a="the 4 stars (top)", slide="Circle the set with more."),
             high=dict(q=f'Circle the set with more.{V(_w(stack(frame(row(["star"] * 4, s=50, gap=12), pad=8), frame(row(["star"], s=50), pad=8), gap=14)))}', a="the 4 stars (top)", slide="Circle the set with more.")),
        dict(low=dict(q=f'Circle the odd one out.{V(_w(row(["apple", "apple", "car", "apple"], s=64, gap=20)))}', a="the car", slide="Circle the odd one out."),
             high=dict(q=f'Circle the odd one out.{V(_w(row(["apple", "apple", "car", "apple"], s=64, gap=20)))}', a="the car", slide="Circle the odd one out.")),
    ],
    prereq=[
        dict(q=f'Show me: the same or different?{V(two_items("ball", 120, 120, gap=60))}', a="the same", slide="Show me: the same or different?"),
        dict(q=f'Show me the big one.{V(two_items("ball", 140, 60, swap=True))}', a="the big ball (right)", slide="Show me the big one."),
    ],
    intro=dict(
        vocab=[("big", "large, takes a lot of space"), ("small", "little, takes not much space"), ("tall / short", "how high something is")],
        svg=bears(s_big=150, s_small=70),
        rule="Put them side by side. Look: which is bigger?",
        stem="The ___ is bigger than the ___.",
    ),
    ido=[
        dict(prompt="This bear is small. This bear is big.", svg=bears(),
             a="the left bear is small; the right bear is big",
             notes="Show a small teddy and a big teddy side by side. SAY: 'This bear is small. This bear is big.' "
                   "All say: 'The big bear is bigger than the small bear.' Children show big arms and small hands."),
        dict(prompt="Which plate is for the big bear?", svg=stack(two_items("plate", 120, 60, gap=80), bears(), gap=20),
             a="the big plate",
             notes="Unpack the picnic basket. Hold up the two plates. ASK: 'Which plate does the big bear need?' SAY: 'The big bear needs the big plate. The small bear needs the small plate.'"),
    ],
    wedo=[
        dict(prompt="Which cup is for the small bear?", svg=stack(two_items("mug", 110, 50, gap=80), bears(), gap=20),
             a="the small cup",
             notes="ASK: 'Which cup does the small bear need?' A child gives it to the small bear. All say: 'The small bear needs the small cup.'"),
        dict(prompt="Which spoon is for the big bear?", svg=stack(two_items("spoon", 50, 120, gap=80), bears(), gap=20),
             a="the big spoon (right)",
             notes="ASK: 'Which spoon is bigger?' A child gives it to the big bear. SAY: 'The big spoon is bigger than the small spoon.'"),
        dict(prompt="Which tower is taller?", svg=side(tower(6, 44, RED), tower(3, 44, BLU), gap=80),
             a="the red tower is taller; the blue tower is shorter",
             notes="Build two cube towers. Stand them side by side on the table. ASK: 'Which tower is taller?' SAY: 'The red tower is taller than the blue tower.'"),
        dict(prompt="Which ribbon is longer?", svg=stack(ribbon(380, RED), ribbon(180, BLU), gap=30),
             a="the red ribbon is longer",
             notes="Lay two ribbons on the floor, ends lined up. ASK: 'Which ribbon is longer?' SAY: 'Line up the ends. The red ribbon is longer.' "
                   "Children find a partner with a longer or shorter ribbon."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the big ball.", svg=_w(two_items("ball", 70, 150, swap=False)),
             a="the big ball (right)"),
        dict(stars=1, prompt="Circle the small camel.", svg=_w(two_items("camel", 160, 80, gap=60)),
             a="the small camel (right)"),
        dict(stars=2, prompt="Match each bear to its cup. Draw a line.", svg=match([one("teddy", 140), one("teddy", 70)], [one("mug", 40), one("mug", 90)], gap=50),
             a="the big bear to the big cup; the small bear to the small cup"),
        dict(stars=3, prompt="Circle the tall tower.", svg=_w(side(tower(2, 44, GRN), tower(6, 44, YEL), tower(3, 44, RED), gap=60, valign="bottom")),
             a="the yellow tower (middle)"),
    ],
    exit=[
        dict(wide=True, prompt="Show the bigger one. Show the smaller one. Say: “The ___ is bigger than the ___.”", svg=two_items("apple", 160, 70, gap=100), work="",
             a="the left apple is bigger; the right apple is smaller"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Compare amounts", when="last week"), dict(L["warm"][1]["high"], strand="Sorting", when="last week")]
L["student_intro"] = "In this lesson we will find the big one and the small one."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 1 · Compare size"
L["guide_url"] = "https://drive.google.com/file/d/16BYjCqlP8T6n8IQa8zbPEwyPlQT3ShkI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compare size by looking side by side. Children say: “The ___ is bigger than the ___.”</p>
<div class="dnm"><b>Do not miss:</b> put the two objects close together. Then use tall/short and long/short.</div>
<h4>Key model</h4><p>A small bear and a big bear at a picnic: big plate for the big bear.</p>
<h4>Avoid</h4><p>Measuring with units. Objects close in size.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from last week: compare amounts, odd one out. Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Same or different: two balls.</li><li>Show me the big one.</li></ul>
<div class="dnm"><b>Gate:</b> if a child does not know “big”, point and name with two very different objects.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>big</b> = large</li><li><b>small</b> = little</li><li><b>tall / short</b> = how high</li></ul>
<h4>Teacher words</h4><ul><li>“Which is bigger? Which is smaller?”</li><li>“Which is taller? Which is longer?”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Put them side by side, look, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A small bear and a big bear.</li><li>The big bear needs the big plate.</li><li>Say: “The big plate is bigger than the small plate.”</li></ol>
<h4>Watch for</h4><ul><li><b>Says “big” for the one that is closer:</b> “Put them side by side.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Teddy bears' picnic (cup, spoon), tall and short towers, long and short ribbons.</p>
<h4>Watch for</h4><ul><li><b>Compares ribbons without lining up the ends:</b> “Line up the ends first.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Big and small objects on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: circle the big one, circle the small one. Leave the ★★★ towers until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, point and say)</h4><ul><li>Child points to the bigger apple, then the smaller: “The ___ is bigger than the ___.”</li><li>If time: “Which cup is for the small bear?”</li></ul>
<h4>Show call</h4><p>Hold up a long and a short pencil. “Which is longer? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is bigger than the ___.” “The ___ is taller than the ___.” “The ___ is longer than the ___.”</p><h4>Support</h4><p>Real objects side by side before the pictures.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 2 Step 1 slides and adult-led ideas (teddy bears' picnic, ribbons, wrapping, building). Materials: a big and a small teddy, picnic items in 2 sizes, cubes, ribbons.</p>""",
}
L["warm_guide"] = _gd(intro="We start with more and the odd one out.", point="Warm-up is review: compare amounts and sorting from last week.",
                      ell="Say “more” and “odd one out”, children repeat.", tier2="Line up counters for each set.",
                      watch="Circling the set of 1 (a big star). Response: “Which set has a lot?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the 2 balls. Same or different?", steps=["Look at both balls.", "Say: “They are the same.”"],
        point="Notice same and different.", say="“Are these the same or different?”", ell="Gesture: hands together for same.",
        tier2="Hold 2 real balls side by side.", watch="Saying “different”. Response: “Same size? Same color?”"),
    _gd(intro="Look at the 2 balls. Show me the big one.", steps=["Look at both balls.", "Touch the big one."],
        point="Know the word big.", say="“Show me the big one.”", ell="Gesture: big arms.", tier2="Use a beach ball and a tennis ball.",
        watch="Touching the small ball. Response: “Big like this (arms wide). Which one?”", stuck="Gate: point and name big and small with very different objects."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the big one and the small one.", point="Put them side by side. Look: which is bigger?",
                       ell="Pre-teach 3 words: big (arms wide), small (fingers close), tall/short (hand high, hand low).",
                       student="“The ___ is bigger than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use real objects side by side, very different in size.",
                       watch="Mixing up big and tall. Response: “Tall is how high. Big is all of it.”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at the 2 bears.", steps=["Put the bears side by side.", "Say: “This bear is small.”", "Say: “This bear is big.”"],
        tools=[{"k": "objects"}], point="Name big and small.", say="“This bear is small. This bear is big.”", student="“The big bear is bigger than the small bear.”",
        ell="Gesture big and small with each word.", tier2="Use real teddies.", watch="Calling the big bear “tall” only. Response: “Yes, and big.”"),
    _gd(intro="The bears have a picnic. Which plate is for the big bear?", steps=["Look at the 2 plates.", "Find the big plate.", "Give it to the big bear."],
        tools=[{"k": "objects"}], point="Match by size.", say="“The big bear needs the big plate.”", student="“The big bear needs the big plate.”",
        ell="Frame: “The big bear needs the big ___.”", tier2="Use real plates.", watch="Giving the small plate. Response: “Is it big enough for the big bear?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Which cup is for the small bear?", steps=["Look at the 2 cups.", "Find the small cup.", "Give it to the small bear."],
        tools=[{"k": "objects"}], point="Match small to small.", say="“Which cup does the small bear need?”", student="“The small bear needs the small cup.”",
        ell="Frame: “The small bear needs the small ___.”", tier2="Use real cups.", watch="Choosing the big cup. Response: “Is it small?”"),
    _gd(intro="Which spoon is for the big bear?", steps=["Put the spoons side by side.", "Find the big spoon.", "Say: “The big spoon is bigger.”"],
        tools=[{"k": "objects"}], point="Compare and say bigger.", say="“Which spoon is bigger?”", student="“The big spoon is bigger than the small spoon.”",
        ell="Frame: “The ___ is bigger than the ___.”", tier2="Use real spoons.", watch="Pointing to the left spoon first. Response: “Look at both. Which is bigger?”"),
    _gd(intro="Look at the 2 towers.", steps=["Stand them side by side.", "Look at the tops.", "Say: “The red tower is taller.”"],
        tools=[{"k": "unitmeasure"}], point="Compare height: taller and shorter.", say="“Which tower is taller?”", student="“The red tower is taller than the blue tower.”",
        ell="Gesture: hand high for tall, low for short.", tier2="Build real cube towers.", watch="Saying “bigger”. Response: “Yes. For height we say taller.”"),
    _gd(intro="Look at the 2 ribbons.", steps=["Line up the ends.", "Look at the other ends.", "Say: “The red ribbon is longer.”"],
        tools=[{"k": "unitmeasure"}], point="Compare length: longer and shorter.", say="“Which ribbon is longer?”", student="“The red ribbon is longer than the blue ribbon.”",
        ell="Gesture: hands apart for long.", tier2="Use real ribbons on the floor.", watch="Ends not lined up. Response: “Start at the same place.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the 2 balls. Find the big ball.", steps=["Look at both balls.", "Find the big one.", "Circle it."],
        tools=[{"k": "objects"}], point="★ Find the big one.", ell="Frame: “This ball is big.”", tier2="Hold a real big ball.",
        tell="“Big like this (arms wide).”", watch="Circling the small ball. Response: “Big or small?”"),
    _gd(intro="Look at the 2 camels. Find the small camel.", steps=["Look at both camels.", "Find the small one.", "Circle it."],
        tools=[{"k": "objects"}], point="★ Find the small one.", ell="Frame: “This camel is small.”", tier2="Use toy animals in 2 sizes.",
        tell="“Small like this (fingers close).”", watch="Circling the big camel. Response: “Small or big?”"),
    _gd(intro="Each bear needs a cup.", steps=["Find the big bear.", "Draw a line to the big cup.", "Do the small bear."],
        tools=[{"k": "objects"}], point="★★ Match by size.", ell="Frame: “The big bear needs the big cup.”", tier2="Use real teddies and cups.",
        tell="“Big with big. Small with small.”", watch="Crossing the lines wrong. Response: “Is that cup big?”"),
    _gd(intro="Look at the 3 towers. Find the tall tower.", steps=["Look at the tops.", "Find the highest one.", "Circle it."],
        tools=[{"k": "unitmeasure"}], point="★★★ Find the tallest of 3.", ell="Frame: “This tower is tall.”", tier2="Build the 3 towers with cubes.",
        tell="“Tall goes up high.”", watch="Circling the middle-sized red tower. Response: “Which goes highest?”",
        reveals="Compares height. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the 2 apples.", steps=["Show the bigger apple.", "Show the smaller apple.", "Say: “The big apple is bigger than the small apple.”"],
        tools=[{"k": "objects"}], point="Compare size and say the stem.", reveals="Points to bigger and smaller and says the stem.",
        ell="Frame: “The ___ is bigger than the ___.”", tier2="Allow real apples.",
        watch="Mixing up bigger and smaller. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(2), w.same("star", ["star", "balloon", "fish"]), _E[0], _E[1]])
