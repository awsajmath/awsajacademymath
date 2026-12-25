"""PK4 · Compare capacity (Block 2, W03).
Sources: WRM Reception Autumn Block 2 Step 3: the teaching slides ("What could be inside the box?" a gift box and a
giraffe: "It could be a frog. It could not be a giraffe."; three boxes, small, long and tall: what could fit inside each
box; get boxes and classroom objects: which objects fit inside each box), the step page (key questions, sentence stems,
adult-led activities: Dear Zoo boxes, digging and filling containers outside, water tray potions, "holds more / holds
less") and its Guide D teaching guide. A camel replaces the giraffe. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, match, boxes_sizes, container, drawbox, _w, V, RED, BLU, YEL, GRN)

BX, BOXES = boxes_sizes()


def cups(big=150, small=80, kinds=("cup", "cup"), level=(1, 1), gap=60):
    return side(container(kinds[0], level[0], big), container(kinds[1], level[1], small), gap=gap, valign="bottom")


L = dict(
    id="PK_Compare_capacity", warm_h=30, check_h=46,
    tools=["jug", "objects"],
    grade="PK4",
    title="Compare capacity",
    ican="I can find the one that holds more.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Autumn Block 2 · Step 3",
    warm_domains=["Mass", "Size"],
    warm=[
        dict(low=dict(q=f'Circle the small camel.{V(_w(side(one("camel", 120), one("camel", 60), gap=40, valign="bottom")))}', a="the small camel (right)", slide="Circle the small camel."),
             high=dict(q=f'Circle the small camel.{V(_w(side(one("camel", 120), one("camel", 60), gap=40, valign="bottom")))}', a="the small camel (right)", slide="Circle the small camel.")),
        dict(low=dict(q=f'Circle the heavier one.{V(_w(side(one("brick", 90), one("feather", 90), gap=50)))}', a="the brick", slide="Circle the heavier one."),
             high=dict(q=f'Circle the heavier one.{V(_w(side(one("brick", 90), one("feather", 90), gap=50)))}', a="the brick", slide="Circle the heavier one.")),
    ],
    prereq=[
        dict(q=f'Which cup is full? Which cup is empty?{V(side(container("cup", 1, 130), container("cup", 0, 130), gap=70))}', a="the first cup is full; the second is empty", slide="Which cup is full? Which cup is empty?"),
        dict(q=f'Show me the bigger box.{V(side(BX(60, 55), BX(140, 130), gap=60, valign="bottom"))}', a="the big box (right)", slide="Show me the bigger box."),
    ],
    intro=dict(
        vocab=[("holds more", "more can go inside"), ("full", "no more can go in"), ("empty", "nothing inside")],
        svg=cups(140, 70),
        rule="Fill it up to find which holds more.",
        stem="The ___ holds more.",
    ),
    ido=[
        dict(prompt="What could be inside the box?", svg=side(one("gift", 150), one("frog", 80), one("camel", 170), gap=40, valign="bottom"),
             a="a frog could be inside. A camel could not.",
             notes="Show a gift box. ASK: 'What could be inside?' Hold up a toy frog: 'It could be a frog. It fits.' Point to the camel: 'It could not be a camel. It is too big.'"),
        dict(prompt="What could fit inside each box?", svg=BOXES,
             a="small box: a toy car; long box: a pencil; tall box: a bottle",
             notes="Show a small, a long and a tall box. Hold up a car, a pencil and a bottle. ASK: 'Which box could it fit in?' Try each. SAY: 'The tall box holds the bottle.'"),
    ],
    wedo=[
        dict(prompt="Which bottle holds more?", svg=cups(160, 90, kinds=("bottle", "bottle")),
             a="the big bottle holds more",
             notes="Fill both bottles with water to the top. Pour each into a pitcher. ASK: 'Which bottle holds more?' SAY: 'The big bottle holds more. The small bottle holds less.'"),
        dict(prompt="Which holds more: the bucket or the cup?", svg=cups(160, 80, kinds=("bucket", "cup")),
             a="the bucket holds more",
             notes="Fill a cup with sand and tip it into the bucket. Do it again and again. SAY: 'The bucket holds more. The cup holds less.'"),
        dict(prompt="Which bottle is full? Which is empty?", svg=side(container("bottle", 1, 150), container("bottle", 0, 150), gap=90),
             a="the first bottle is full; the second is empty",
             notes="Fill one bottle to the top: 'full'. Pour some out: 'not full'. Tip it all out: 'empty'. Children show full (hand at the top) and empty (hand at the bottom)."),
        dict(prompt="Which holds more? Pour to find out.", svg=side(container("bottle", 0, 160), container("cup", 0, 110), gap=60, valign="bottom"),
             a="test it: fill one and pour into the other",
             notes="Show a tall thin bottle and a short wide cup. ASK: 'Which holds more? Guess.' Fill one and pour it into the other. SAY: 'Tall does not always hold more. We test it.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the one that holds more.", svg=_w(cups(70, 150, kinds=("cup", "bucket"), level=(0, 0))),
             a="the bucket (right)"),
        dict(stars=1, prompt="Circle the full cup.", svg=_w(side(container("cup", 0, 120), container("cup", 1, 120), container("cup", 0.4, 120), gap=40)),
             a="the middle cup"),
        dict(stars=2, prompt="Match the big teddy and the small ball to a box each fits in. Draw a line.", svg=match([one("teddy", 130), one("ball", 44)], [BX(56, 50), BX(150, 140)], gap=50),
             a="the big teddy to the big box; the small ball to the small box"),
        dict(stars=3, prompt="Draw something that fits in the box.", svg=_w(BX(220, 160, "#fff6e0")),
             a="any object small enough, drawn inside the box"),
    ],
    exit=[
        dict(wide=True, prompt="Show the cup that holds more. Say: “The ___ holds more.”", svg=cups(170, 80, level=(0, 0), gap=100), work="",
             a="the big cup. “The big cup holds more.”"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Size", when="last week"), dict(L["warm"][1]["high"], strand="Mass", when="last week")]
L["student_intro"] = "In this lesson we will find the one that holds more."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 3 · Compare capacity"
L["guide_url"] = "https://drive.google.com/file/d/1cfIz96F7z0u2PuVjaS2ZKMfj1e8py7hQ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Capacity is how much a container can hold. Children fill, pour and say: “The ___ holds more.”</p>
<div class="dnm"><b>Do not miss:</b> fill it up and pour to check. Tall does not always hold more.</div>
<h4>Key model</h4><p>Two containers, filled to the top, poured into one pitcher.</p>
<h4>Avoid</h4><p>Units (mL, L). Containers that hold almost the same amount.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from this week: small (size), heavier (mass). Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Full or empty: 2 cups.</li><li>Show me the bigger box.</li></ul>
<div class="dnm"><b>Gate:</b> fill a cup to the top (full) and tip it out (empty) before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>holds more</b> = more can go inside</li><li><b>full</b> = no more can go in</li><li><b>empty</b> = nothing inside</li></ul>
<h4>Teacher words</h4><ul><li>“Which holds more? How do you know?”</li><li>“Which holds less?”</li><li>“Would the ___ fit inside the box?”</li></ul>
<h4>Routine</h4><p>Guess, fill to the top, pour, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>What could be inside the box? A frog, not a camel.</li><li>Three boxes: what fits in each?</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks anything fits:</b> “Try it. Does it go in?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Big and small bottles, bucket and cup, full and empty, tall bottle and wide cup.</p>
<h4>Watch for</h4><ul><li><b>Says the tall one holds more without testing:</b> “Let's pour and see.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Cups and a water or sand tray nearby.</p>
<h4>Skip if overloaded</h4><p>Protect: circle the one that holds more. Leave the ★★★ drawing until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, oral and point)</h4><ul><li>Two cups (big and small): “The big cup holds more.”</li><li>If time: a tall thin bottle and a wide bowl. “Which holds more? Pour to find out.”</li></ul>
<h4>Show call</h4><p>Show a box and a teddy. “Will the teddy fit inside the box? How can we find out?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ holds more.” “The ___ holds less.” “It is full.” “It is empty.”</p><h4>Support</h4><p>Real containers and water or sand to pour.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 2 Step 3 slides and adult-led ideas (boxes and objects, Dear Zoo, digging and filling, water tray). Materials: boxes (small, long, tall), cups, a bucket, bottles, a bowl, a pitcher, water or sand, a toy frog and small toys.</p>""",
}
L["warm_guide"] = _gd(intro="We start with size and mass.", point="Warm-up is review: small and heavier, from this week.",
                      ell="Say “small” and “heavier”, children repeat.", tier2="Hold a real brick and feather.",
                      watch="Circling the big camel. Response: “Small or big?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the 2 cups. Full or empty?", steps=["Look at the first cup: full.", "Look at the second cup: empty."],
        point="Full means no more can go in. Empty means nothing is inside.", say="“Is this full or empty? How do you know?”", ell="Gesture: hand at the top for full, at the bottom for empty.",
        tier2="Fill a real cup and tip it out.", watch="Calling a half cup full. Response: “Can more water go in? Then it is not full yet.”",
        stuck="Gate: fill a cup to the top, then tip it out, before the lesson."),
    _gd(intro="Look at the 2 boxes. Show me the bigger box.", steps=["Look at both boxes.", "Touch the bigger one."],
        point="Bigger means it takes up more space. Put the boxes side by side to see.", say="“Which box is bigger? How do you know?”", ell="Frame: “This box is bigger.”",
        tier2="Use real boxes.", watch="Touching the small box. Response: “Put them side by side. Which one is bigger all around?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the one that holds more.", point="Fill it up to find which holds more.",
                       ell="Pre-teach 3 words: holds more (arms wide round), full (hand at top), empty (turn a cup over).",
                       student="“The ___ holds more.” Rehearse: choral, partner, on your own.",
                       tier2="Pour real water or sand from one container to another.",
                       watch="Saying “bigger” for “holds more”. Response: “Yes, it is bigger. It holds more.”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at the box. What could be inside?", steps=["Look at the box.", "Try the frog: it fits.", "Look at the camel: too big."],
        tools=[{"k": "objects", "label": "Small toys to try in the box", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "car", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}], point="A thing fits inside when it is smaller than the box. A frog is small; a camel is too big.", say="“It could be a frog. It could not be a camel. Why not?”", student="“It could be a ___.”",
        ell="Frame: “It could be a ___. It could not be a ___.”", tier2="Put a real toy into a real box.", watch="Saying the camel fits. Response: “Is the camel bigger than the box? Then it cannot go inside.”"),
    _gd(intro="Look at the 3 boxes. What fits in each?", steps=["Hold up a toy.", "Try it in each box.", "Say which box it fits in."],
        tools=[{"k": "objects", "label": "Things to fit in the boxes", "items": [{"kind": "car", "n": 1}, {"kind": "spoon", "n": 1}, {"kind": "cup", "n": 1}]}], point="Different boxes hold different things. A long thing needs a long box; a tall thing needs a tall box.", say="“Which box could it fit in? Why?”", student="“The pencil fits in the long box.”",
        ell="Name the boxes: small, long, tall.", tier2="Try real objects in real boxes.", watch="Choosing the small box for the pencil. Response: “The pencil is long. Is the small box long? Try it.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look at the big bottle and the small bottle.", steps=["Fill both bottles to the top.", "Pour each into a pitcher.", "Say: “The big bottle holds more.”"],
        tools=[{"k": "jug", "scale": False, "jugs": [1, 1]}, {"k": "jug", "scale": False, "jugs": [0.5, 1]}], point="Fill one bottle and pour it into the other. If it all fits, the second bottle holds more.", say="“Which bottle holds more? How do you know?”", student="“The big bottle holds more. The small bottle holds less.”",
        ell="Frame: “The ___ holds more.”", tier2="Pour real water.", watch="Comparing bottles that are not full. Response: “Fill to the top first, so we know how much it holds.”"),
    _gd(intro="Look at the bucket and the cup.", steps=["Fill the cup.", "Tip it into the bucket.", "Do it again and again.", "Say: “The bucket holds more.”"],
        tools=[{"k": "jug", "scale": False, "jugs": [0.3, 1]}], point="The bucket holds more: many cups of sand go in before it is full.", say="“Which holds the most? How do you know?”", student="“The bucket holds more.”",
        ell="Count the cups out loud together.", tier2="Use the sand tray.", watch="Saying the cup holds more (it was full first). Response: “It was full first because it holds less. Pour the cup in. Is the bucket full?”"),
    _gd(intro="Look at the bottles. Full or empty?", steps=["Point to the full bottle.", "Point to the empty bottle.", "Say each word."],
        tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}], point="Full: no more can go in. Empty: nothing inside.", say="“Is it full or empty? How do you know?”", student="“It is full.” “It is empty.”",
        ell="Gesture: hand at the top, hand at the bottom.", tier2="Fill and empty a real bottle.", watch="Calling the empty bottle full. Response: “Is there water inside? No. So it is empty.”"),
    _gd(intro="Look at the tall bottle and the wide cup.", steps=["Guess which holds more.", "Fill one.", "Pour it into the other.", "Say what you find."],
        tools=[{"k": "jug", "scale": False, "jugs": [0, 0]}], point="Tall does not always hold more. A wide one can hold more. Pour to find out.", say="“How can you find out? Why can we not just look?”", student="“I poured it. The ___ holds more.”",
        ell="Frame: “I think ___. I found ___.”", tier2="Do the pour with a partner.", watch="Choosing the tall one without testing. Response: “Tall is one way to be big. Wide is another. Let's pour and see.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the cup and the bucket.", steps=["Look at both.", "Find the one more can go into.", "Circle it."],
        tools=[{"k": "jug", "scale": False, "jugs": [0, 0]}], point="★ The bucket holds more: the cup of water fits in it many times.", ell="Frame: “The bucket holds more.”", tier2="Fill a real cup and bucket.",
        tell="“Which one can more go into?”", watch="Circling the cup. Response: “Pour the cup into the bucket. Is the bucket full? So it holds more.”"),
    _gd(intro="Look at the 3 cups. Find the full cup.", steps=["Look at the water in each.", "Find the one up to the top.", "Circle it."],
        tools=[{"k": "jug", "scale": False, "jugs": [0, 1, 0.4]}], point="★ Full means up to the top: no more can go in.", ell="Frame: “This cup is full.”", tier2="Show a real full cup.",
        tell="“Full is up to the top.”", watch="Circling the empty cup. Response: “Is there water in it? Can more go in?”"),
    _gd(intro="Each toy needs a box it fits in.", steps=["Look at the teddy.", "Find the box it fits in.", "Draw a line.", "Do the ball."],
        tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}], point="★★ An object fits in a box that is bigger than it.", ell="Frame: “The teddy fits in the big box.”", tier2="Try real toys in real boxes.",
        tell="“Will it fit?”", watch="Teddy to the small box. Response: “Is the box bigger than the teddy? No, so it will not fit.”"),
    _gd(intro="Draw something that fits in the box.", steps=["Look at the box.", "Think of something smaller.", "Draw it inside the box."],
        tools=[{"k": "objects", "label": "Small things for the box", "items": [{"kind": "car", "n": 1, "size": "small"}, {"kind": "ball", "n": 1, "size": "small"}, {"kind": "apple", "n": 1, "size": "small"}]}], point="★★★ Choose something smaller than the box, so it fits inside.", ell="Frame: “The ___ fits in the box.”", tier2="Offer small toys to choose from and copy.",
        tell="“Draw it inside the box.”", watch="Drawing a camel bigger than the box. Response: “Is it smaller than the box? Then it fits inside.”",
        reveals="Knows what can fit inside. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the 2 cups.", steps=["Look at both cups.", "Show the one that holds more.", "Say: “The big cup holds more.”"],
        tools=[{"k": "jug", "scale": False, "jugs": [0, 0]}], point="Compare capacity and say the stem; say how you know (pour or fill).", reveals="Points to the big cup and says the stem.",
        ell="Frame: “The ___ holds more.”", tier2="Allow the child to pour water.",
        watch="Choosing the small cup. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
# qw7: boxes 2 and 3 were small camel (size) and heavier (mass): the same area as today (comparing size, mass and capacity,
# Block 2) -> matching and colors (Block 1)
w.w4(L, [w.fingers(2), w.same("ball", ["teddy", "ball", "duck"], when="2 weeks ago"), dict(w.color("sock", "blue", ["red", "yellow"], 0), strand="Colors", when="2 weeks ago"),
          w.more("apple", 4, 2, when="last week")])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)


J = lambda *l: {"k": "jug", "scale": False, "jugs": list(l)}
OBJ = lambda *its, **k: {"k": "objects", "items": [dict(kind=a, n=1, **({"size": "small"} if sm else {})) for a, sm in its], **k}
POUR = lambda big, small: _S([f"Fill the {small} to the top with water or sand.", f"Pour it into the {big}.", f"The {big} is not full yet, so it holds more."],
                             [f"Draw the {big} and the {small}.", f"Color the water from the {small} inside the {big}: it fills only part."],
                             f"“The {big} holds more. The {small} holds less.”", [J(0.4, 1)])
_add26(L, {
    "prereq": [
        ("In this problem we say full or empty.", [J(1, 0)],
         _S(["Fill a cup to the top: full.", "Tip it out: empty."], ["Color water to the top of one cup.", "Leave the other cup white: empty."],
            "“Full: no more can go in. Empty: nothing inside.”", [J(1, 0)])),
        ("In this problem we find the bigger box.", [OBJ(("cube", True), ("cube", False))],
         _S(["Put a small box and a big box side by side.", "Put the small box inside the big box: it fits."], ["Draw around both boxes.", "Color the bigger one."],
            "“The small box fits inside the big box, so the big box is bigger.”", [OBJ(("cube", True), ("cube", False))])),
    ],
    "ido": [
        (None, None, _S(["Hold a gift box.", "Put a small toy inside: it fits.", "Hold up a big toy: it does not fit."], ["Draw the box.", "Draw the frog inside it."],
                        "“It fits when it is smaller than the box. A camel is too big.”", [OBJ(("teddy", True), ("teddy", False))])),
        (None, None, _S(["Show a small, a long and a tall box.", "Try a toy car, a pencil and a bottle in each.", "Put each in the box it fits."],
                        ["Draw a line from each thing to its box."], "“A long thing needs a long box. A tall thing needs a tall box.”",
                        [OBJ(("car", True), ("spoon", False), ("cup", False))])),
    ],
    "wedo": [
        (None, None, POUR("big bottle", "small bottle")),
        (None, None, _S(["Fill a cup with sand.", "Tip it into the bucket. Do it again and again.", "Count the cups: the bucket is still not full."],
                        ["Draw the bucket.", "Draw a line for each cup poured in."], "“Many cups go in the bucket. The bucket holds more.”", [J(0.3, 1)])),
        (None, None, _S(["Fill a bottle to the top: full.", "Pour half out: half full.", "Tip it all out: empty."], ["Color water: to the top, to the middle, none.", "Say full, half full, empty."],
                        "“Full is to the top. Empty is nothing inside.”", [J(1, 0.5, 0)])),
        (None, None, _S(["Fill the tall bottle to the top.", "Pour it into the wide cup.", "Is the cup full, or is there water left? That tells which holds more."],
                        ["Draw the 2 containers.", "Draw the water after you pour."], "“We cannot tell by looking. We pour to find out.”", [J(1, 0)])),
    ],
    "youdo": [
        (None, None, POUR("bucket", "cup")),
        (None, None, _S(["Fill 3 cups: one to the top, one a little, one with none.", "Point to the one where no more can go in."], ["Point to the water line in each cup.", "Circle the one up to the top."],
                        "“Full is up to the top.”", [J(0, 1, 0.4)])),
        (None, None, _S(["Put a teddy and a ball by a big box and a small box.", "Try each toy in each box."], ["Draw a line from the teddy to the big box.", "Draw a line from the ball to the small box."],
                        "“The teddy is big, so it needs the big box.”", [OBJ(("teddy", False), ("ball", True))])),
        (None, None, _S(["Pick a small toy.", "Put it in a box. Does it fit?", "Draw it."], ["Draw the toy inside the box.", "Check: it is smaller than the box."],
                        "“Smaller than the box fits inside.”", [OBJ(("car", True), ("ball", True), ("apple", True))])),
    ],
    "exit": [(None, None, POUR("big cup", "small cup"))],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1, 2.", "There are 2."],
          point="One number for each finger. The last number tells how many: 2.", ell="Frame: “There are 2 fingers.”", tier2="Show 2 fingers on your hand.",
          watch="Saying 3. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 2}],
          support=_S(["Show 2 fingers.", "Touch each one and count: 1, 2."], ["Draw 2 dots.", "Check off each one as you count."], "“The last number tells how many: 2.”",
                     [{"k": "fingers", "n": 2}, {"k": "dotcards", "n": 2}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the top picture: a ball.", "Look at the 3 pictures.", "Circle the ball."],
          point="The same means it looks just like it: same shape, same color.", ell="Frame: “This is the same. It is a ball.”",
          tier2="Hold a real ball. Find the picture that matches it.", watch="Circling the teddy. Response: “Is a teddy the same as a ball?”",
          tools=[{"k": "objects", "items": [{"kind": "ball", "n": 2}, {"kind": "teddy", "n": 1}]}],
          support=_S(["Put a teddy, a ball and a toy duck on the table.", "Hold up a second ball. Put it next to the one that is the same."],
                     ["Draw a line from the top ball to the ball below."], "“Same shape, same color: the same.”",
                     [{"k": "objects", "items": [{"kind": "ball", "n": 2}, {"kind": "teddy", "n": 1}]}])),
    _gd26(intro="In this box we find the blue sock.", steps=["Look at the 3 socks.", "Say each color.", "Circle the blue sock."],
          point="We look at the color to find the blue one.", ell="Point and say each color: blue, red, yellow.", tier2="Hold up red, blue and yellow cubes.",
          watch="Circling the red sock. Response: “Is it blue?”", tools=[{"k": "objects", "items": [{"kind": "sock", "n": 1, "color": "blue"}, {"kind": "sock", "n": 1, "color": "red"}, {"kind": "sock", "n": 1, "color": "yellow"}]}],
          support=_S(["Put a blue, a red and a yellow sock on the table.", "Pick up the blue one."], ["Point to each sock and say its color.", "Circle the blue one."],
                     "“This sock is blue.”", [{"k": "objects", "items": [{"kind": "sock", "n": 1, "color": "blue"}, {"kind": "sock", "n": 1, "color": "red"}, {"kind": "sock", "n": 1, "color": "yellow"}]}])),
    _gd26(intro="In this box we find the set with more.", steps=["Look at the 2 sets of apples.", "Match them, one with one.", "Circle the set with some left over: 4 apples."],
          point="The set with some left over when we match has more.", ell="Frame: “This set has more.”", tier2="Build both sets with counters.",
          watch="Circling the set of 2. Response: “Match them. Which set has some left over?”", tools=[{"k": "compare", "a": 4, "b": 2}, {"k": "objects", "kind": "apple", "n": 6}],
          support=_S(["Put 4 counters in a line and 2 under them.", "2 counters have no partner."], ["Join each apple to an apple in the other set.", "Ring the ones left over."],
                     "“4 apples have some left over: more.”", [{"k": "compare", "a": 4, "b": 2}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_PO = lambda a, c, **k: b.POUR([a, c], [1, 0], **k)
set_best(L, {
    "warm": [
        [b.FG(2), b.DC(2, "dice"), b.FD(2, "fingers")],
        [b.OBI(("ball", 2), ("teddy", 1)), b.SORT(["teddy", "ball", "duck"], ["the same as ball", "not the same"], answers=["not the same", "the same as ball", "not the same"])],
        [b.OBI(("sock", 1, "blue"), ("sock", 1, "red"), ("sock", 1, "yellow")), b.SORT(["blue sock", "red sock", "yellow sock"], ["blue", "not blue"], answers=["blue", "not blue", "not blue"])],
        [b.ML(4, 2, "apple", "apple"), b.CMP(4, 2), b.OB("apple", 6)],
    ],
    "prereq": [
        [b.JUG(1, 0), b.POUR(["cup", "cup"], [1, 0], ask="full")],
        [{"k": "objects", "items": [{"kind": "cube", "n": 1, "size": "small"}, {"kind": "cube", "n": 1}]},
         b.UM(("small box", 2, "red"), ("big box", 5, "blue"), mode="height")],
    ],
    "ido": [
        [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "car", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]},
         b.PS("table", [["frog", "in", "box"]], ask="in")],
        [{"k": "objects", "items": [{"kind": "car", "n": 1}, {"kind": "spoon", "n": 1}, {"kind": "cup", "n": 1}]},
         b.SORT(["toy car", "pencil", "bottle"], ["small box", "long box", "tall box"], answers=["small box", "long box", "tall box"])],
    ],
    "wedo": [
        [_PO("bottle", "bottle", ask="more"), b.JUG(0.4, 1)],
        [b.POUR(["cup", "bucket"], mode="scoops", holds=[1, 6], ask="more"), b.JUG(0.3, 1), b.CN(6)],
        [b.JUG(1, 0.5, 0), b.POUR(["bottle", "bottle", "bottle"], [1, 0.5, 0], ask="full")],
        [_PO("tall", "wide", ask="more"), b.JUG(1, 0)],
    ],
    "youdo": [
        [_PO("cup", "bucket", ask="more"), b.JUG(0.4, 1)],
        [b.JUG(0, 1, 0.4), b.POUR(["cup", "cup", "cup"], [0, 1, 0.4], ask="full")],
        [{"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]},
         b.SORT(["teddy", "ball"], ["big box", "small box"], answers=["big box", "small box"])],
        [{"k": "objects", "items": [{"kind": "car", "n": 1, "size": "small"}, {"kind": "ball", "n": 1, "size": "small"}, {"kind": "apple", "n": 1, "size": "small"}]},
         b.PS("table", [["car", "in", "box"]], ask="in")],
    ],
    "exit": [
        [_PO("cup", "cup", ask="more"), b.JUG(0.4, 1)],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(2), b.DC(2, "dice")), (b.OBI(("ball", 2), ("teddy", 1)), b.OBI(("ball", 2), ("teddy", 1))),
             (b.OBI(("sock", 1, "blue"), ("sock", 1, "red"), ("sock", 1, "yellow")), b.SORT(["blue sock", "red sock", "yellow sock"], ["blue", "not blue"], answers=["blue", "not blue", "not blue"])),
             (b.ML(4, 2, "counter", "counter"), b.ML(4, 2, "apple", "apple"))],
    "prereq": [(b.POUR(["cup"], [1], ask="full"), b.JUG(1, 0)), ({"k": "objects", "items": [{"kind": "cube", "n": 1, "size": "small"}, {"kind": "cube", "n": 1}]}, b.UM(("small box", 2, "red"), ("big box", 5, "blue"), mode="height"))],
    "ido": [({"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}, b.PS("table", [["frog", "in", "box"]], ask="in")),
            ({"k": "objects", "items": [{"kind": "car", "n": 1, "size": "small"}, {"kind": "spoon", "n": 1}, {"kind": "cup", "n": 1}]}, b.SORT(["toy car", "pencil", "bottle"], ["small box", "long box", "tall box"], answers=["small box", "long box", "tall box"]))],
    "wedo": [(_PO("bottle", "bottle", ask="more"), b.JUG(0.4, 1)), (b.POUR(["cup", "bucket"], mode="scoops", holds=[1, 6]), b.JUG(0.3, 1)),
             (b.POUR(["bottle"], [1], ask="full"), b.JUG(1, 0.5, 0)), (_PO("tall", "wide", ask="more"), b.JUG(1, 0))],
    "youdo": [(_PO("cup", "bucket", ask="more"), b.JUG(0.4, 1)), (b.POUR(["cup", "cup", "cup"], [0, 1, 0.4]), b.JUG(0, 1, 0.4)),
              ({"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}, b.SORT(["teddy", "ball"], ["big box", "small box"], answers=["big box", "small box"])),
              ({"k": "objects", "items": [{"kind": "car", "n": 1, "size": "small"}, {"kind": "ball", "n": 1, "size": "small"}, {"kind": "apple", "n": 1, "size": "small"}]}, b.PS("table", [["car", "in", "box"]], ask="in"))],
    "exit": [(_PO("cup", "cup", ask="more"), b.JUG(0.4, 1))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 2}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the ball (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 2}, {'kind': 'teddy', 'n': 1}]}),
        dict(mode='point', prompt='Point to the blue sock.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the blue sock (on the left)', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 1, 'color': 'blue'}, {'kind': 'sock', 'n': 1, 'color': 'red'}, {'kind': 'sock', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the set with more.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the set on the left (4 apples)', tool={'k': 'matchline', 'a': 4, 'b': 2, 'kind_a': 'apple', 'kind_b': 'apple'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the first cup (full); the second is empty', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='build', prompt='Show me the bigger box.', correct_when='Builds it: the big box (right)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'size': 'small'}, {'kind': 'cube', 'n': 1}]}),
    ],
    "ido": [
        dict(mode='say', prompt='What could be inside the box?', frame='It is ___.', correct_when='Says it (or points while the adult says it): a frog could be inside. A camel could not.', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'size': 'small'}, {'kind': 'car', 'n': 1}, {'kind': 'ball', 'n': 1, 'size': 'small'}]}),
        dict(mode='say', prompt='What could fit inside each box?', frame='It is ___.', correct_when='Says it (or points while the adult says it): small box: a toy car; long box: a pencil; tall box: a bottle', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 1}, {'kind': 'spoon', 'n': 1}, {'kind': 'cup', 'n': 1}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the bottle that holds more.', correct_when='Points to the big bottle holds more', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 1]}),
        dict(mode='point', prompt='Point to the one that holds more: the bucket or the cup.', correct_when='Points to the bucket holds more', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 1]}),
        dict(mode='point', prompt='Point to the full bottle.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the first bottle (full); the second is empty', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='point', prompt='Point to the one that holds more.', correct_when='Points to test it: fill one and pour into the other', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the one that holds more.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the bucket (right)', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 1]}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle cup', tool={'k': 'jug', 'scale': False, 'jugs': [0, 1, 0.4]}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['big teddy', 'big box'], ['small ball', 'small box']], correct_when='Moves or points each one to its match: big teddy to big box; small ball to small box', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1}, {'kind': 'ball', 'n': 1, 'size': 'small'}]}),
        dict(mode='build', prompt='Use real objects to show something that fits in the box.', correct_when='Builds it: any object small enough, drawn inside the box', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 1, 'size': 'small'}, {'kind': 'ball', 'n': 1, 'size': 'small'}, {'kind': 'apple', 'n': 1, 'size': 'small'}]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “The ___ holds more.”?', frame='The ___ holds more.', correct_when='Says it (or points while the adult says it): the big cup. “The big cup holds more.”', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 1]}),
    ],
})
