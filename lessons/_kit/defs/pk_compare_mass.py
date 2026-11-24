"""PK4 · Compare mass (Block 2, W03).
Sources: WRM Reception Autumn Block 2 Step 2: the teaching slides ("Which is heavier?" a basket of apples and a beanbag;
"Which is lighter?" a cap and a letter; a key and a bottle of water; a balloon and a suitcase; "The ___ is heavier/lighter
than the ___."; be a human balance scale and compare the mass of objects from around the classroom), the step page (key
questions, sentence stems, adult-led activities: suitcase and balloon, a balance scale in the dough area, wrapped boxes
where some small boxes are heavy) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, bal, tower, _w, V, RED, BLU, YEL, GRN)


def hands(a, b, s=110):
    """a child holding one object in each hand (a human balance): two objects on either side of a child."""
    return side(one(a, s), one("child", s * 1.4), one(b, s), gap=20)


L = dict(
    id="PK_Compare_mass", warm_h=30, check_h=46,
    tools=["scale", "objects"],
    grade="PK4",
    title="Compare mass",
    ican="I can find the heavier one.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Autumn Block 2 · Step 2",
    warm_domains=["Size", "Compare amounts"],
    warm=[
        dict(low=dict(q=f'Circle the big ball.{V(_w(side(one("ball", 110), one("ball", 50), gap=50, valign="bottom")))}', a="the big ball (left)", slide="Circle the big ball."),
             high=dict(q=f'Circle the big ball.{V(_w(side(one("ball", 110), one("ball", 50), gap=50, valign="bottom")))}', a="the big ball (left)", slide="Circle the big ball.")),
        dict(low=dict(q=f'Circle the set with fewer.{V(_w(stack(frame(row(["fish"] * 4, s=50, gap=12), pad=8), frame(row(["fish"] * 2, s=50, gap=12), pad=8), gap=14)))}', a="the 2 fish (bottom)", slide="Circle the set with fewer."),
             high=dict(q=f'Circle the set with fewer.{V(_w(stack(frame(row(["fish"] * 4, s=50, gap=12), pad=8), frame(row(["fish"] * 2, s=50, gap=12), pad=8), gap=14)))}', a="the 2 fish (bottom)", slide="Circle the set with fewer.")),
    ],
    prereq=[
        dict(q=f'Show me the bigger one.{V(side(one("teddy", 70), one("teddy", 140), gap=60, valign="bottom"))}', a="the big teddy (right)", slide="Show me the bigger one."),
        dict(q=f'Is it heavy or light?{V(side(one("suitcase", 130), one("feather", 110), gap=70))}', a="the suitcase is heavy; the feather is light", slide="Is it heavy or light?"),
    ],
    intro=dict(
        vocab=[("heavy", "hard to lift"), ("light", "easy to lift"), ("balance", "the heavier side goes down")],
        svg=bal("brick", "feather", heavy="left", s=96),
        rule="On a balance, the heavier side goes down.",
        stem="The ___ is heavier than the ___.",
    ),
    ido=[
        dict(prompt="Which is heavier?", svg=hands("bucket", "beanbag", s=110),
             a="the bucket of apples. “The bucket is heavier than the beanbag.”",
             notes="Hold a bucket of apples in one hand and a beanbag in the other. Let one hand drop. SAY: 'This one pulls my hand down. It is heavy.' "
                   "All say: 'The bucket is heavier than the beanbag.'"),
        dict(prompt="On the balance: which is heavier?", svg=bal("bucket", "beanbag", heavy="left", s=100),
             a="the bucket (its side is down)",
             notes="Put the same two things on a balance scale. SAY: 'Look. This side went down. The heavier side goes down.' "
                   "Point up: 'The lighter side goes up.'"),
    ],
    wedo=[
        dict(prompt="Which is lighter?", svg=hands("hat", "letter", s=110),
             a="the letter. “The letter is lighter than the hat.”",
             notes="A child is the human balance: one object in each hand. ASK: 'Which is lighter?' (the letter). All say: 'The letter is lighter than the hat.'"),
        dict(prompt="Which is heavier?", svg=bal("key", "bottle", heavy="right", s=100),
             a="the bottle of water (its side is down)",
             notes="ASK: 'Which side went down?' A child points. All say: 'The bottle is heavier than the key.'"),
        dict(prompt="Which is lighter?", svg=bal("balloon", "suitcase", heavy="right", s=100),
             a="the balloon (its side is up)",
             notes="ASK: 'The balloon is big. Is it heavy?' Show the balance. SAY: 'The balloon side is up. The balloon is lighter than the suitcase.'"),
        dict(prompt="Is the big box heavy?", svg=side(one("gift", 150), one("gift", 70, BLU), gap=60, valign="bottom"),
             a="test it: here the small box is heavier",
             notes="Wrap a big light box and a small heavy box. ASK: 'Which is heavier? Guess.' A child holds one in each hand. "
                   "SAY: 'The small box is heavier. Big things are not always heavy.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the heavier one.", svg=_w(bal("melon", "strawberry", heavy="left", s=100)),
             a="the melon (its side is down)"),
        dict(stars=1, prompt="Circle the lighter one.", svg=_w(bal("book", "feather", heavy="left", s=100)),
             a="the feather (its side is up)"),
        dict(stars=2, prompt="Circle the heavier one.", svg=_w(bal("balloon", "key", heavy="right", s=100)),
             a="the key (its side is down)"),
        dict(stars=3, prompt="Draw something heavy on the low side.", svg=bal("x", "feather", heavy="left", s=110, empty="left"),
             a="any heavy object drawn on the low (left) pan"),
    ],
    exit=[
        dict(wide=True, prompt="Hold a book and a pencil. Say: “The ___ is heavier than the ___.”", svg=hands("book", "pencil", s=120), work="",
             a="“The book is heavier than the pencil.”"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Size", when="last week"), dict(L["warm"][1]["high"], strand="Compare amounts", when="last week")]
L["student_intro"] = "In this lesson we will find the heavier one and the lighter one."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 2 · Compare mass"
L["guide_url"] = "https://drive.google.com/file/d/1b6ECrc_yNtI1gRYWmXZNpuQve4IH7i_G/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compare mass by holding and with a balance: the heavier side goes down. Children say: “The ___ is heavier than the ___.”</p>
<div class="dnm"><b>Do not miss:</b> big things are not always heavy. Test it, do not guess.</div>
<h4>Key model</h4><p>A human balance (one object in each hand), then a balance scale.</p>
<h4>Avoid</h4><p>Weights and units (g, kg). “Weight” is fine to hear; we say heavy and light.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: big and small (last lesson), fewer (last week). Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Show me the bigger teddy.</li><li>Heavy or light: a suitcase, a feather.</li></ul>
<div class="dnm"><b>Gate:</b> pass round a heavy bag and a balloon. Children feel heavy and light before the pictures.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>heavy</b> = hard to lift</li><li><b>light</b> = easy to lift</li><li><b>balance</b> = the heavier side goes down</li></ul>
<h4>Teacher words</h4><ul><li>“Which object is heavier? How do you know?”</li><li>“What has happened to the balance scale?”</li><li>“Are big objects always heavy?”</li></ul>
<h4>Routine</h4><p>Hold one in each hand, feel, put on the balance, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hold a bucket of apples and a beanbag: one hand drops.</li><li>Put them on the balance: that side goes down.</li><li>Say: “The bucket is heavier than the beanbag.”</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the side that is up is heavier:</b> “Heavy pulls down. Which side went down?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Human balance (hat, letter), key and bottle, balloon and suitcase, wrapped boxes.</p>
<h4>Watch for</h4><ul><li><b>Says the big balloon is heavier:</b> “Big is not always heavy. Test it.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. A balance scale and objects on a table.</p>
<h4>Skip if overloaded</h4><p>Protect: the heavier side goes down. Leave the ★★★ drawing until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, oral)</h4><ul><li>Child holds a book and a pencil: “The book is heavier than the pencil.”</li><li>If time: a big balloon and a small key. “Which is heavier? Test it.” (the key)</li></ul>
<h4>Show call</h4><p>Show a balance with one side down. “Which is heavier? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is heavier than the ___.” “The ___ is lighter than the ___.” “The heavier object is down.”</p><h4>Support</h4><p>A real balance scale with the same objects.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 2 Step 2 slides and adult-led ideas (suitcase and balloon, balance scale with dough, wrapped boxes, human balance). Materials: a balance scale, a suitcase or heavy bag, balloons, keys, a water bottle, books, wrapped boxes.</p>""",
}
L["warm_guide"] = _gd(intro="We start with big and small, and fewer.", point="Warm-up is review: size and compare amounts.",
                      ell="Say “big” and “fewer”, children repeat.", tier2="Line up counters for each fish set.",
                      watch="Circling the set of 4 for fewer. Response: “Fewer means not as many.”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the 2 teddies. Show me the bigger one.", steps=["Look at both teddies.", "Touch the bigger one."],
        point="Bigger takes up more space. Put them side by side to see.", say="“Which one is bigger? How do you know?”", ell="Frame: “This teddy is bigger.”",
        tier2="Use real teddies.", watch="Touching the small teddy. Response: “Stand them side by side. Which one is bigger all round?”"),
    _gd(intro="Look at the suitcase and the feather. Heavy or light?", steps=["Point to the suitcase: “heavy”.", "Point to the feather: “light”."],
        point="Heavy is hard to lift: it pulls down. Light is easy to lift.", say="“Is this heavy or light? How do you know?”", ell="Gesture: heavy (arms drop), light (hand floats up).",
        tier2="Hold a heavy bag and a feather.", watch="Saying the suitcase is light. Response: “Can you lift it easily? No, it pulls down. It is heavy.”",
        stuck="Gate: pass round a heavy bag and a balloon first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the heavier one and the lighter one.", point="On a balance, the heavier side goes down.",
                       ell="Pre-teach 3 words: heavy (arms drop), light (hand floats), balance (arms out, tip down).",
                       student="“The ___ is heavier than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Children hold one object in each hand before they look at the balance.",
                       watch="Thinking up means heavier. Response: “Heavy pulls down.”")
for p, g in zip(L["ido"], [
    _gd(intro="I hold the bucket and the beanbag.", steps=["Hold one in each hand.", "Feel: one pulls down.", "Say: “The bucket is heavier.”"],
        tools=[{"k": "scale"}], point="Feel heavier: the heavier one pulls your hand down more.", say="“This one pulls my hand down. So it is heavier.”", student="“The bucket is heavier than the beanbag.”",
        ell="Gesture: drop the heavy hand.", tier2="Children hold the real objects.", watch="Saying the beanbag is heavier (it is red and bright). Response: “Color does not make it heavy. Which hand went down?”"),
    _gd(intro="Now we use the balance.", steps=["Put one on each side.", "Look: this side goes down.", "Say: “The heavier side goes down.”"],
        tools=[{"k": "scale"}], point="On a balance, the heavier side goes down because it pulls harder.", say="“What has happened to the balance? Why did that side go down?”", student="“The bucket side is down. It is heavier.”",
        ell="Frame: “The heavier object is down.”", tier2="Use a real balance scale.", watch="Pointing to the side that is up. Response: “Push down on one side with your hand: it goes down. The heavier thing pushes it down.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Be a balance. Hold the hat and the letter.", steps=["Hold one in each hand.", "Feel which is lighter.", "Say: “The letter is lighter.”"],
        tools=[{"k": "scale"}], point="The lighter one is easier to lift. The letter hardly pulls your hand down.", say="“Which is lighter? How do you know?”", student="“The letter is lighter than the hat.”",
        ell="Frame: “The ___ is lighter than the ___.”", tier2="Let each child hold them.", watch="Mixing heavy and light words. Response: “Light is easy to lift. Which one is easy?”"),
    _gd(intro="Look at the key and the bottle on the balance.", steps=["Find the side that is down.", "Say: “The bottle is heavier.”"],
        tools=[{"k": "scale"}], point="Read the balance: the side that is down holds the heavier object.", say="“Which side went down? So which is heavier?”", student="“The bottle is heavier than the key.”",
        ell="Point down: “heavier”.", tier2="Use a real bottle of water and a key.", watch="Choosing the key (metal). Response: “Look at the balance, not the thing. Which side is down?”"),
    _gd(intro="Look at the balloon and the suitcase.", steps=["Find the side that is up.", "Say: “The balloon is lighter.”"],
        tools=[{"k": "scale"}], point="Big is not always heavy. The balloon is big, but its side is up, so it is lighter.", say="“The balloon is big. Is it heavy? How do you know?”", student="“The balloon is lighter than the suitcase.”",
        ell="Gesture: hand floats up.", tier2="Hold a real balloon.", watch="Saying the balloon is heavy because it is big. Response: “Test it. Which side is up? Up is lighter.”"),
    _gd(intro="Look at the 2 boxes. Guess, then test.", steps=["Guess: which is heavier?", "Hold one in each hand.", "Say what you find."],
        tools=[{"k": "scale"}], point="We test, we do not guess. A small box can be heavy; our hands or the balance tell us.", say="“Are all small boxes light? How did you find out?”", student="“The small box is heavier.”",
        ell="Frame: “I think ___. I found ___.”", tier2="Use real wrapped boxes.", watch="Keeping the guess after testing. Response: “What did your hands feel? The test tells us.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the balance.", steps=["Find the side that is down.", "Circle the thing on that side."],
        tools=[{"k": "scale"}], point="★ The melon's side is down, so the melon is heavier.", ell="Frame: “The melon is heavier.”", tier2="Use a real balance first.",
        tell="“The heavier one pulls its side down.”", watch="Circling the strawberry (up). Response: “Which side is down? The heavier one pulls its side down.”"),
    _gd(intro="Look at the balance.", steps=["Find the side that is up.", "Circle the thing on that side."],
        tools=[{"k": "scale"}], point="★ The feather's side is up, so the feather is lighter.", ell="Frame: “The feather is lighter.”", tier2="Hold a book and a feather.",
        tell="“The lighter one stays up.”", watch="Circling the book. Response: “Light is easy to lift. Which side is up?”"),
    _gd(intro="Look at the balance. The balloon is big.", steps=["Find the side that is down.", "Circle the thing on that side."],
        tools=[{"k": "scale"}], point="★★ Big is not always heavy. The key's side is down, so the key is heavier.", ell="Frame: “The key is heavier.”", tier2="Test a real balloon and key.",
        tell="“Look at the balance, not the size.”", watch="Circling the balloon. Response: “It is big. But is its side down? The balance shows heavy.”"),
    _gd(intro="This side is down. Draw something heavy there.", steps=["Find the low side.", "Think of something heavy.", "Draw it on the low side."],
        tools=[{"k": "scale"}], point="★★★ The heavier object goes on the low side, because heavy pulls its side down.", ell="Frame: “The ___ is heavier than the feather.”", tier2="Offer ideas: a brick, a book, a melon.",
        tell="“Draw on the side that is down.”", watch="Drawing on the high side. Response: “The heavy thing pulls its side down. Which side is down?”",
        reveals="Knows the heavier side goes down. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Hold a book and a pencil.", steps=["Hold one in each hand.", "Feel which pulls down.", "Say: “The book is heavier than the pencil.”"],
        tools=[{"k": "scale"}], point="Compare mass by feel or balance and say the stem; say how you know.", reveals="Feels and says which is heavier. Note who guesses by size.",
        ell="Frame: “The ___ is heavier than the ___.”", tier2="Allow the child to use a balance.",
        watch="Saying the pencil is heavier. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(2), w.same("duck", ["car", "duck", "star"]), _E[0], _E[1]])
