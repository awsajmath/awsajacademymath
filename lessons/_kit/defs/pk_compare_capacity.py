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
        dict(q=f'Is it full or empty?{V(side(container("cup", 1, 130), container("cup", 0, 130), gap=70))}', a="the first cup is full; the second is empty", slide="Is it full or empty?"),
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
             notes="Fill both bottles with water to the top. Pour each into a jug. ASK: 'Which bottle holds more?' SAY: 'The big bottle holds more. The small bottle holds less.'"),
        dict(prompt="Which holds more: the bucket or the cup?", svg=cups(160, 80, kinds=("bucket", "cup")),
             a="the bucket holds more",
             notes="Fill a cup with sand and tip it into the bucket. Do it again and again. SAY: 'The bucket holds more. The cup holds less.'"),
        dict(prompt="Full or empty?", svg=side(container("bottle", 1, 140), container("bottle", 0.5, 140), container("bottle", 0, 140), gap=40),
             a="full, half full, empty",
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
        dict(stars=2, prompt="Match each toy to a box it fits in. Draw a line.", svg=match([one("teddy", 120), one("ball", 50)], [BX(50, 45), BX(130, 120)], gap=50),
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
<h4>Key model</h4><p>Two containers, filled to the top, poured into one jug.</p>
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
<h4>Resources</h4><p>WRM Reception Autumn Block 2 Step 3 slides and adult-led ideas (boxes and objects, Dear Zoo, digging and filling, water tray). Materials: boxes (small, long, tall), cups, a bucket, bottles, a bowl, a jug, water or sand, a toy frog and small toys.</p>""",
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
        tier2="Use real boxes.", watch="Touching the small box. Response: “Put them side by side. Which one is bigger all round?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the one that holds more.", point="Fill it up to find which holds more.",
                       ell="Pre-teach 3 words: holds more (arms wide round), full (hand at top), empty (turn a cup over).",
                       student="“The ___ holds more.” Rehearse: choral, partner, on your own.",
                       tier2="Pour real water or sand from one container to another.",
                       watch="Saying “bigger” for “holds more”. Response: “Yes, it is bigger. It holds more.”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at the box. What could be inside?", steps=["Look at the box.", "Try the frog: it fits.", "Look at the camel: too big."],
        tools=[{"k": "objects"}], point="A thing fits inside when it is smaller than the box. A frog is small; a camel is too big.", say="“It could be a frog. It could not be a camel. Why not?”", student="“It could be a ___.”",
        ell="Frame: “It could be a ___. It could not be a ___.”", tier2="Put a real toy into a real box.", watch="Saying the camel fits. Response: “Is the camel bigger than the box? Then it cannot go inside.”"),
    _gd(intro="Look at the 3 boxes. What fits in each?", steps=["Hold up a toy.", "Try it in each box.", "Say which box it fits in."],
        tools=[{"k": "objects"}], point="Different boxes hold different things. A long thing needs a long box; a tall thing needs a tall box.", say="“Which box could it fit in? Why?”", student="“The pencil fits in the long box.”",
        ell="Name the boxes: small, long, tall.", tier2="Try real objects in real boxes.", watch="Choosing the small box for the pencil. Response: “The pencil is long. Is the small box long? Try it.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look at the big bottle and the small bottle.", steps=["Fill both bottles to the top.", "Pour each into a jug.", "Say: “The big bottle holds more.”"],
        tools=[{"k": "jug"}], point="Fill one bottle and pour it into the other. If it all fits, the second bottle holds more.", say="“Which bottle holds more? How do you know?”", student="“The big bottle holds more. The small bottle holds less.”",
        ell="Frame: “The ___ holds more.”", tier2="Pour real water.", watch="Comparing bottles that are not full. Response: “Fill to the top first, so we know how much it holds.”"),
    _gd(intro="Look at the bucket and the cup.", steps=["Fill the cup.", "Tip it into the bucket.", "Do it again and again.", "Say: “The bucket holds more.”"],
        tools=[{"k": "jug"}], point="The bucket holds more: many cups of sand go in before it is full.", say="“Which holds the most? How do you know?”", student="“The bucket holds more.”",
        ell="Count the cups out loud together.", tier2="Use the sand tray.", watch="Saying the cup holds more (it was full first). Response: “It was full first because it holds less. Pour the cup in. Is the bucket full?”"),
    _gd(intro="Look at the bottles. Full or empty?", steps=["Point to the full bottle.", "Point to the empty bottle.", "Say each word."],
        tools=[{"k": "jug"}], point="Full: no more can go in. Empty: nothing inside. Half full is in between.", say="“Is it full or empty? How do you know?”", student="“It is full.” “It is empty.”",
        ell="Gesture: hand at the top, hand at the bottom.", tier2="Fill and empty a real bottle.", watch="Calling the middle bottle full. Response: “Can more go in? Yes. So it is not full.”"),
    _gd(intro="Look at the tall bottle and the wide cup.", steps=["Guess which holds more.", "Fill one.", "Pour it into the other.", "Say what you find."],
        tools=[{"k": "jug"}], point="Tall does not always hold more. A wide one can hold more. Pour to find out.", say="“How can you find out? Why can we not just look?”", student="“I poured it. The ___ holds more.”",
        ell="Frame: “I think ___. I found ___.”", tier2="Do the pour with a partner.", watch="Choosing the tall one without testing. Response: “Tall is one way to be big. Wide is another. Let's pour and see.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the cup and the bucket.", steps=["Look at both.", "Find the one more can go into.", "Circle it."],
        tools=[{"k": "jug"}], point="★ The bucket holds more: the cup of water fits in it many times.", ell="Frame: “The bucket holds more.”", tier2="Fill a real cup and bucket.",
        tell="“Which one can more go into?”", watch="Circling the cup. Response: “Pour the cup into the bucket. Is the bucket full? So it holds more.”"),
    _gd(intro="Look at the 3 cups. Find the full cup.", steps=["Look at the water in each.", "Find the one up to the top.", "Circle it."],
        tools=[{"k": "jug"}], point="★ Full means up to the top: no more can go in.", ell="Frame: “This cup is full.”", tier2="Show a real full cup.",
        tell="“Full is up to the top.”", watch="Circling the empty cup. Response: “Is there water in it? Can more go in?”"),
    _gd(intro="Each toy needs a box it fits in.", steps=["Look at the teddy.", "Find the box it fits in.", "Draw a line.", "Do the ball."],
        tools=[{"k": "objects"}], point="★★ An object fits in a box that is bigger than it.", ell="Frame: “The teddy fits in the big box.”", tier2="Try real toys in real boxes.",
        tell="“Will it fit?”", watch="Teddy to the small box. Response: “Is the box bigger than the teddy? Then it will not fit.”"),
    _gd(intro="Draw something that fits in the box.", steps=["Look at the box.", "Think of something smaller.", "Draw it inside the box."],
        tools=[{"k": "objects"}], point="★★★ Choose something smaller than the box, so it fits inside.", ell="Frame: “The ___ fits in the box.”", tier2="Offer small toys to choose from and copy.",
        tell="“Draw it inside the box.”", watch="Drawing a camel bigger than the box. Response: “Is it smaller than the box? Then it fits inside.”",
        reveals="Knows what can fit inside. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the 2 cups.", steps=["Look at both cups.", "Show the one that holds more.", "Say: “The big cup holds more.”"],
        tools=[{"k": "jug"}], point="Compare capacity and say the stem; say how you know (pour or fill).", reveals="Points to the big cup and says the stem.",
        ell="Frame: “The ___ holds more.”", tier2="Allow the child to pour water.",
        watch="Choosing the small cup. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(2), _E[0], _E[1], w.more("apple", 4, 2, when="last week")])
