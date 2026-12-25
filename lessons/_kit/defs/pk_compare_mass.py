"""PK4 · Compare mass (Block 2, W03).
Sources: WRM Reception Autumn Block 2 Step 2: the teaching slides ("Which is heavier?" a basket of apples and a beanbag;
"Which is lighter?" a cap and a letter; a key and a bottle of water; a balloon and a suitcase; "The ___ is heavier/lighter
than the ___."; be a human balance scale and compare the mass of objects from around the classroom), the step page (key
questions, sentence stems, adult-led activities: suitcase and balloon, a balance scale in the dough area, wrapped boxes
where some small boxes are heavy) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, bal, tower, _w, V, RED, BLU, YEL, GRN)


from defs._pk_b1 import held


def hands(a, b, s=110, heavy="left", skin=0):
    """a child holding one object in each hand (a human balance): the heavier one pulls its hand down
    (picture fixes, 4 Dec: no longer a child standing between the two choices)."""
    return held(a, b, heavy=heavy, s=s, skin=skin)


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
        dict(q=f'Circle the heavy one.{V(side(one("suitcase", 130), one("feather", 110), gap=70))}', a="the suitcase (the feather is light)", slide="Circle the heavy one."),
    ],
    intro=dict(
        vocab=[("heavy", "hard to lift"), ("light", "easy to lift"), ("balance", "the heavier side goes down")],
        svg=bal("brick", "feather", heavy="left", s=96),
        rule="On a balance, the heavier side goes down.",
        stem="The ___ is heavier than the ___.",
    ),
    ido=[
        dict(prompt="Which is heavier?", svg=hands("applebucket", "teddy", s=110),
             a="the bucket of apples. “The bucket is heavier than the teddy.”",
             notes="Hold a bucket of apples in one hand and a teddy in the other. Let one hand drop. SAY: 'This one pulls my hand down. It is heavy.' "
                   "All say: 'The bucket is heavier than the teddy.'"),
        dict(prompt="On the balance: which is heavier?", svg=bal("applebucket", "teddy", heavy="left", s=100),
             a="the bucket (its side is down)",
             notes="Put the same two things on a balance scale. SAY: 'Look. This side went down. The heavier side goes down.' "
                   "Point up: 'The lighter side goes up.'"),
    ],
    wedo=[
        dict(prompt="Which is lighter?", svg=hands("hat", "letter", s=110, heavy="left", skin=1),
             a="the letter. “The letter is lighter than the hat.”",
             notes="A child is the human balance: one object in each hand. ASK: 'Which is lighter?' (the letter). All say: 'The letter is lighter than the hat.'"),
        dict(prompt="Which is heavier?", svg=bal("key", "bottle", heavy="right", s=100),
             a="the bottle of water (its side is down)",
             notes="ASK: 'Which side went down?' A child points. All say: 'The bottle is heavier than the key.'"),
        dict(prompt="Which is lighter?", svg=bal("balloon", "suitcase", heavy="right", s=100),
             a="the balloon (its side is up)",
             notes="ASK: 'The balloon is big. Is it heavy?' Show the balance. SAY: 'The balloon side is up. The balloon is lighter than the suitcase.'"),
        dict(prompt="Is the big box heavy?", svg=side(one("gift", 150), one("gift", 70, BLU), gap=60, valign="bottom"),
             a="We cannot tell by looking. Test it on a balance.",
             notes="Wrap a big light box and a small heavy box. ASK: 'Can we tell by looking?' (No.) 'Guess, then test.' A child puts them on a balance, or holds one in each hand. "
                   "SAY: 'Here the small box is heavier. Big things are not always heavy.'"),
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
        dict(wide=True, prompt="Circle the heavier one.", svg=_w(bal("book", "pencil", heavy="left", s=110)),
             a="the book (its side is down). “The book is heavier than the pencil.”"),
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
    "Check": """<h4>Prerequisite check</h4><ul><li>Show me the bigger teddy.</li><li>Circle the heavy one: a suitcase or a feather.</li></ul>
<div class="dnm"><b>Gate:</b> pass around a heavy bag and a balloon. Children feel heavy and light before the pictures.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>heavy</b> = hard to lift</li><li><b>light</b> = easy to lift</li><li><b>balance</b> = the heavier side goes down</li></ul>
<h4>Teacher words</h4><ul><li>“Which object is heavier? How do you know?”</li><li>“What has happened to the balance scale?”</li><li>“Are big objects always heavy?”</li></ul>
<h4>Routine</h4><p>Hold one in each hand, feel, put on the balance, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hold a bucket of apples and a teddy: one hand drops.</li><li>Put them on the balance: that side goes down.</li><li>Say: “The bucket is heavier than the teddy.”</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the side that is up is heavier:</b> “Heavy pulls down. Which side went down?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Human balance (hat, letter), key and bottle, balloon and suitcase, wrapped boxes.</p>
<h4>Watch for</h4><ul><li><b>Says the big balloon is heavier:</b> “Big is not always heavy. Test it.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. A balance scale and objects on a table.</p>
<h4>Skip if overloaded</h4><p>Protect: the heavier side goes down. Leave the ★★★ drawing until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, oral)</h4><ul><li>A book and a pencil on the balance: circle the heavier one. Then hold them: “The book is heavier than the pencil.”</li><li>If time: a big balloon and a small key. “Which is heavier? Test it.” (the key)</li></ul>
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
        tier2="Use real teddies.", watch="Touching the small teddy. Response: “Stand them side by side. Which one is bigger all around?”"),
    _gd(intro="Look at the suitcase and the feather. Heavy or light?", steps=["Point to the suitcase: “heavy”.", "Point to the feather: “light”."],
        point="Heavy is hard to lift: it pulls down. Light is easy to lift.", say="“Is this heavy or light? How do you know?”", ell="Gesture: heavy (arms drop), light (hand floats up).",
        tier2="Hold a heavy bag and a feather.", watch="Saying the suitcase is light. Response: “Can you lift it easily? No, it pulls down. It is heavy.”",
        stuck="Gate: pass around a heavy bag and a balloon first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the heavier one and the lighter one.", point="On a balance, the heavier side goes down.",
                       ell="Pre-teach 3 words: heavy (arms drop), light (hand floats), balance (arms out, tip down).",
                       student="“The ___ is heavier than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Children hold one object in each hand before they look at the balance.",
                       watch="Thinking up means heavier. Response: “Heavy pulls down.”")
for p, g in zip(L["ido"], [
    _gd(intro="I hold the bucket and the teddy.", steps=["Hold one in each hand.", "Feel: one pulls down.", "Say: “The bucket is heavier.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple", "apple", "apple"], "right": ["ball"], "label": "Balance: bucket of apples and teddy"}], point="Feel heavier: the heavier one pulls your hand down more.", say="“This one pulls my hand down. So it is heavier.”", student="“The bucket is heavier than the teddy.”",
        ell="Gesture: drop the heavy hand.", tier2="Children hold the real objects.", watch="Saying the teddy is heavier (it is big and soft). Response: “Big does not mean heavy. Which hand went down?”"),
    _gd(intro="Now we use the balance.", steps=["Put one on each side.", "Look: this side goes down.", "Say: “The heavier side goes down.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple", "apple", "apple"], "right": ["ball"], "label": "Balance: bucket of apples and teddy"}], point="On a balance, the heavier side goes down because it pulls harder.", say="“What has happened to the balance? Why did that side go down?”", student="“The bucket side is down. It is heavier.”",
        ell="Frame: “The heavier object is down.”", tier2="Use a real balance scale.", watch="Pointing to the side that is up. Response: “Push down on one side with your hand: it goes down. The heavier thing pushes it down.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Be a balance. Hold the hat and the letter.", steps=["Hold one in each hand.", "Feel which is lighter.", "Say: “The letter is lighter.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["leaf"], "label": "Balance: hat and letter"}], point="The lighter one is easier to lift. The letter hardly pulls your hand down.", say="“Which is lighter? How do you know?”", student="“The letter is lighter than the hat.”",
        ell="Frame: “The ___ is lighter than the ___.”", tier2="Let each child hold them.", watch="Mixing heavy and light words. Response: “Light is easy to lift. Which one is easy?”"),
    _gd(intro="Look at the key and the bottle on the balance.", steps=["Find the side that is down.", "Say: “The bottle is heavier.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["cup", "cup"], "label": "Balance: key and bottle"}], point="Read the balance: the side that is down holds the heavier object.", say="“Which side went down? So which is heavier?”", student="“The bottle is heavier than the key.”",
        ell="Point down: “heavier”.", tier2="Use a real bottle of water and a key.", watch="Choosing the key (metal). Response: “Look at the balance, not the thing. Which side is down?”"),
    _gd(intro="Look at the balloon and the suitcase.", steps=["Find the side that is up.", "Say: “The balloon is lighter.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["car"], "label": "Balance: balloon and suitcase"}], point="Big is not always heavy. The balloon is big, but its side is up, so it is lighter.", say="“The balloon is big. Is it heavy? How do you know?”", student="“The balloon is lighter than the suitcase.”",
        ell="Gesture: hand floats up.", tier2="Hold a real balloon.", watch="Saying the balloon is heavy because it is big. Response: “Test it. Which side is up? Up is lighter.”"),
    _gd(intro="Look at the 2 boxes. Guess, then test.", steps=["Guess: which is heavier?", "Hold one in each hand.", "Say what you find."],
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"], "label": "Balance: big light box and small heavy box"}], point="We test, we do not guess. A small box can be heavy; our hands or the balance tell us.", say="“Are all small boxes light? How did you find out?”", student="“I cannot tell by looking. I test it.”",
        ell="Frame: “I think ___. I found ___.”", tier2="Use real wrapped boxes.", watch="Keeping the guess after testing. Response: “What did your hands feel? The test tells us.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the balance.", steps=["Find the side that is down.", "Circle the thing on that side."],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple", "apple"], "right": ["cube"], "label": "Balance: melon and strawberry"}], point="★ The melon's side is down, so the melon is heavier.", ell="Frame: “The melon is heavier.”", tier2="Use a real balance first.",
        tell="“The heavier one pulls its side down.”", watch="Circling the strawberry (up). Response: “Which side is down? The heavier one pulls its side down.”"),
    _gd(intro="Look at the balance.", steps=["Find the side that is up.", "Circle the thing on that side."],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["leaf"], "label": "Balance: book and feather"}], point="★ The feather's side is up, so the feather is lighter.", ell="Frame: “The feather is lighter.”", tier2="Hold a book and a feather.",
        tell="“The lighter one stays up.”", watch="Circling the book. Response: “Light is easy to lift. Which side is up?”"),
    _gd(intro="Look at the balance. The balloon is big.", steps=["Find the side that is down.", "Circle the thing on that side."],
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube"], "label": "Balance: balloon and key"}], point="★★ Big is not always heavy. The key's side is down, so the key is heavier.", ell="Frame: “The key is heavier.”", tier2="Test a real balloon and key.",
        tell="“Look at the balance, not the size.”", watch="Circling the balloon. Response: “It is big. But is its side down? The balance shows heavy.”"),
    _gd(intro="This side is down. Draw something heavy there.", steps=["Find the low side.", "Think of something heavy.", "Draw it on the low side."],
        tools=[{"k": "scale", "mode": "balance", "left": [], "right": ["leaf"], "label": "Balance: draw something heavy"}], point="★★★ The heavier object goes on the low side, because heavy pulls its side down.", ell="Frame: “The ___ is heavier than the feather.”", tier2="Offer ideas: a brick, a book, a melon.",
        tell="“Draw on the side that is down.”", watch="Drawing on the high side. Response: “The heavy thing pulls its side down. Which side is down?”",
        reveals="Knows the heavier side goes down. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the book and the pencil on the balance.", steps=["Find the side that is down.", "Circle the book.", "Say: “The book is heavier than the pencil.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["leaf"], "label": "Balance: book and pencil"}], point="Compare mass by feel or balance and say the stem; say how you know.", reveals="Feels and says which is heavier. Note who guesses by size.",
        ell="Frame: “The ___ is heavier than the ___.”", tier2="Allow the child to use a balance.",
        watch="Saying the pencil is heavier. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(2), w.same("duck", ["car", "duck", "star"]), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(tools, support), ...]}; adds tools at the top (if the note has none) and the support card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


BAL = lambda l, r, lab: {"k": "scale", "mode": "balance", "left": l, "right": r, "label": "Balance: " + lab}
HOLD = "Hold one in each hand. Feel which pulls your hand down."
_add26(L, {
    "prereq": [
        ([{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}]}],
         _S(["Stand a small and a big teddy side by side.", "Put the small one in front of the big one: the big one sticks out."], ["Draw around both teddies.", "Point to the bigger drawing."],
            "“The big teddy takes up more space. It is bigger.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}]}])),
        ([BAL(["car"], ["leaf"], "suitcase and feather")],
         _S(["Lift a heavy bag. Then hold a feather.", "Say “heavy” for the bag and “light” for the feather."], ["Draw a hand pulled down under the suitcase.", "Draw a hand up under the feather."],
            "“Heavy is hard to lift. Light is easy to lift.”", [BAL(["car"], ["leaf"], "suitcase and feather")])),
    ],
    "ido": [
        (None, _S([HOLD, "The bucket pulls down: it is heavier."], ["Draw 2 hands.", "Draw the hand with the bucket lower."],
                  "“The bucket pulls my hand down more. It is heavier.”", [BAL(["apple", "apple", "apple"], ["ball"], "bucket of apples and teddy")])),
        (None, _S(["Put the bucket and the teddy on a balance.", "Watch: the bucket side goes down."], ["Draw the balance.", "Draw an arrow down on the bucket side."],
                  "“The heavier side goes down.”", [BAL(["apple", "apple", "apple"], ["ball"], "bucket of apples and teddy")])),
    ],
    "wedo": [
        (None, _S([HOLD.replace("pulls your hand down", "is easy to hold up"), "The letter is easy: it is lighter."], ["Draw 2 hands.", "Draw the hand with the letter higher."],
                  "“The letter hardly pulls my hand. It is lighter.”", [BAL(["ball"], ["leaf"], "hat and letter")])),
        (None, _S(["Put a key and a bottle of water on a balance.", "Watch: the bottle side goes down."], ["Point to the low side of the balance.", "Draw an arrow down on that side."],
                  "“The bottle side is down. The bottle is heavier.”", [BAL(["cube"], ["cup", "cup"], "key and bottle")])),
        (None, _S(["Put a balloon and a bag on a balance.", "Watch: the balloon side goes up."], ["Point to the high side of the balance.", "Draw an arrow up on that side."],
                  "“Big is not always heavy. The balloon side is up: it is lighter.”", [BAL(["leaf"], ["car"], "balloon and suitcase")])),
        (None, _S(["Wrap a big light box and a small heavy box.", "Guess. Then hold one in each hand.", "Put them on a balance to check."], ["Draw the balance.", "Draw the small box on the low side."],
                  "“We test, we do not guess. The small box is heavier.”", [BAL(["leaf"], ["cube", "cube", "cube"], "big light box and small heavy box")])),
    ],
    "youdo": [
        (None, _S(["Put a melon and a strawberry on a balance.", "Watch which side goes down: the melon."], ["Point to the low side.", "Circle what is on it."],
                  "“The melon pulls its side down. It is heavier.”", [BAL(["apple", "apple"], ["cube"], "melon and strawberry")])),
        (None, _S(["Put a book and a feather on a balance.", "Watch which side goes up: the feather."], ["Point to the high side.", "Circle what is on it."],
                  "“The feather stays up. It is lighter.”", [BAL(["cube", "cube", "cube", "cube"], ["leaf"], "book and feather")])),
        (None, _S(["Put a balloon and a key on a balance.", "Watch which side goes down: the key."], ["Point to the low side.", "Circle what is on it, not the big one."],
                  "“The key is small but its side is down. It is heavier.”", [BAL(["leaf"], ["cube"], "balloon and key")])),
        (None, _S(["Put a feather on one side of a balance.", "Put a brick or a book on the other side: it goes down."], ["Find the low side in the picture.", "Draw a brick, a book or a melon there."],
                  "“Heavy pulls its side down. Draw the heavy thing on the low side.”", [BAL([], ["leaf"], "draw something heavy")])),
    ],
    "exit": [
        (None, _S(["Give the child a book and a pencil.", HOLD], ["Draw 2 hands.", "Draw the hand with the book lower."],
                  "“The book pulls my hand down more. The book is heavier than the pencil.”", [BAL(["cube", "cube", "cube", "cube"], ["leaf"], "book and pencil")])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2.", "Say 2."],
          point="One number for each dot. The last number is how many: 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
          watch="Saying 3. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 2}],
          support=_S(["Put a counter on each dot.", "Count: 1, 2."], ["Draw 2 dots.", "Check off each dot as you count."], "“The last number tells how many: 2.”",
                     [{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the duck at the top.", "Look at the 3 pictures.", "Circle the duck."],
          point="The same means it looks just like it: same shape, same kind.", ell="Frame: “This is the same. It is a duck.”", tier2="Hold up a real toy duck to match.",
          watch="Circling the star. Response: “Is it a duck? Look at its shape.”", tools=[{"k": "objects", "items": [{"kind": "car", "n": 1, "color": "red"}, {"kind": "fish", "n": 2, "color": "orange"}, {"kind": "star", "n": 1, "color": "yellow"}], "label": "Picture counters: find the 2 the same"}],
          support=_S(["Put a toy duck next to a car, a duck and a star.", "Find the one that looks just like it."], ["Draw a line from the duck to the same duck.", "Cross out the others."],
                     "“Same shape, same kind: it matches.”", [{"k": "objects", "items": [{"kind": "car", "n": 1, "color": "red"}, {"kind": "fish", "n": 2, "color": "orange"}, {"kind": "star", "n": 1, "color": "yellow"}], "label": "Picture counters: find the 2 the same"}])),
    _gd26(intro="In this box we find the big ball.", steps=["Look at both balls.", "Find the one that takes up more space.", "Circle it."],
          point="Big takes up more space than small.", ell="Frame: “This ball is big.” Arms wide for “big”.", tier2="Hold a big ball and a small ball.",
          watch="Circling the small ball. Response: “Which one is bigger all around?”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}]}],
          support=_S(["Hold a big ball and a small ball.", "Put them side by side."], ["Draw around both balls.", "Point to the bigger drawing."],
                     "“The big ball takes up more space.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}]}])),
    _gd26(intro="In this box we find the set with fewer.", steps=["Count each set: 4 and 2.", "Find the set with not as many.", "Circle the 2 fish."],
          point="Fewer means not as many. Match the fish one to one: the set that runs out first has fewer.", ell="Frame: “2 is fewer than 4.”", tier2="Line up counters for each set.",
          watch="Circling the 4 fish. Response: “Fewer means not as many.”", tools=[{"k": "compare", "a": 4, "b": 2}],
          support=_S(["Put 4 counters in one row and 2 in a row under it.", "Match them one to one: the 2 run out first."], ["Draw lines from each fish to a fish.", "The set with fish left over has more."],
                     "“2 runs out first. 2 is fewer than 4.”", [{"k": "compare", "a": 4, "b": 2}, {"k": "objects", "kind": "fish", "n": 6, "color": "orange"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_B = lambda l, r, lab: dict(b.BAL(l, r), label=lab)
_BC = lambda thing, n: dict(b.BAL([thing], ["cube"] * n), label=f"Balance: how many cubes balance the {thing}?")
_A = (["apple", "apple", "apple"], ["ball"], "Balance: bucket of apples and teddy")
set_best(L, {
    "warm": [
        [b.DI(2), b.DC(2, "dice"), b.FD(2, "dice")],
        [{"k": "objects", "items": [{"kind": "car", "n": 1, "color": "red"}, {"kind": "fish", "n": 2, "color": "orange"}, {"kind": "star", "n": 1, "color": "yellow"}]},
         b.SORT(["car", "duck", "star"], ["the same as duck", "not the same"], answers=["not the same", "the same as duck", "not the same"])],
        [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}]}, b.UM(("big ball", 6, "red"), ("small ball", 3, "red"), mode="height")],
        [b.ML(4, 2, "fish", "fish"), b.CMP(4, 2), b.CT(4, 2)],
    ],
    "prereq": [
        [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}]}, b.UM(("small teddy", 3, "brown"), ("big teddy", 7, "brown"), mode="height")],
        [_B(["car"], ["leaf"], "Balance: suitcase and feather"), b.SORT(["suitcase", "feather", "brick", "leaf"], ["heavy", "light"], answers=["heavy", "light", "heavy", "light"])],
    ],
    "ido": [
        [_B(*_A), _BC("ball", 2)],
        [_B(*_A), _BC("apple", 3)],
    ],
    "wedo": [
        [_B(["ball"], ["leaf"], "Balance: hat and letter"), b.SORT(["hat", "letter"], ["heavier", "lighter"], answers=["heavier", "lighter"])],
        [_B(["cube"], ["cup", "cup"], "Balance: key and bottle"), _BC("cup", 4)],
        [_B(["leaf"], ["car"], "Balance: balloon and suitcase"), b.SORT(["balloon", "suitcase"], ["heavier", "lighter"], answers=["lighter", "heavier"])],
        [_B(["leaf"], ["cube", "cube", "cube"], "Balance: big light box and small heavy box"), b.UM(("big box", 7, "blue"), ("small box", 3, "red"), mode="height")],
    ],
    "youdo": [
        [_B(["apple", "apple"], ["cube"], "Balance: melon and strawberry"), _BC("apple", 4)],
        [_B(["cube", "cube", "cube", "cube"], ["leaf"], "Balance: book and feather"), _BC("leaf", 1)],
        [_B(["leaf"], ["cube"], "Balance: balloon and key"), b.UM(("balloon", 8, "red"), ("key", 2, "blue"), mode="height")],
        [_B([], ["leaf"], "Balance: draw something heavy"), b.SORT(["brick", "book", "melon", "feather"], ["heavier than the feather", "not heavier"], answers=["heavier than the feather", "heavier than the feather", "heavier than the feather", "not heavier"])],
    ],
    "exit": [
        [_B(["cube", "cube", "cube", "cube"], ["leaf"], "Balance: book and pencil"), _BC("leaf", 1)],
    ],
})
_S = lambda l, r, lab: (_B(l, r, lab), _B(l, r, lab))
set_support_tools(L, {
    "warm": [(b.CN(2, color="red"), b.DC(2, "dice")),
             ({"k": "objects", "items": [{"kind": "car", "n": 1, "color": "red"}, {"kind": "fish", "n": 2, "color": "orange"}, {"kind": "star", "n": 1, "color": "yellow"}]},
              b.SORT(["car", "duck", "star"], ["the same as duck", "not the same"], answers=["not the same", "the same as duck", "not the same"])),
             ({"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}]}, b.UM(("big ball", 6, "red"), ("small ball", 3, "red"), mode="height")),
             (b.ML(4, 2, "counter", "counter"), b.ML(4, 2, "fish", "fish"))],
    "prereq": [({"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}]}, b.UM(("small teddy", 3, "brown"), ("big teddy", 7, "brown"), mode="height")),
               _S(["car"], ["leaf"], "Balance: suitcase and feather")],
    "ido": [_S(*_A), _S(*_A)],
    "wedo": [_S(["ball"], ["leaf"], "Balance: hat and letter"), _S(["cube"], ["cup", "cup"], "Balance: key and bottle"), _S(["leaf"], ["car"], "Balance: balloon and suitcase"),
             _S(["leaf"], ["cube", "cube", "cube"], "Balance: big light box and small heavy box")],
    "youdo": [_S(["apple", "apple"], ["cube"], "Balance: melon and strawberry"), _S(["cube", "cube", "cube", "cube"], ["leaf"], "Balance: book and feather"),
              _S(["leaf"], ["cube"], "Balance: balloon and key"), _S(["cube", "cube", "cube", "cube"], ["leaf"], "Balance: brick and feather")],
    "exit": [_S(["cube", "cube", "cube", "cube"], ["leaf"], "Balance: book and pencil")],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dice', 'n': 1, 'value': 2}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the duck (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 1, 'color': 'red'}, {'kind': 'fish', 'n': 2, 'color': 'orange'}, {'kind': 'star', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the big ball.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the big ball (left)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the set with fewer.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the 2 fish (bottom)', tool={'k': 'matchline', 'a': 4, 'b': 2, 'kind_a': 'fish', 'kind_b': 'fish'}),
    ],
    "prereq": [
        dict(mode='build', prompt='Show me the bigger one.', correct_when='Builds it: the big teddy (right)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}]}),
        dict(mode='point', prompt='Point to the heavy one.', choices=['suitcase', 'feather'], answer='suitcase', correct_when='Points to the suitcase (the feather is light)', tool={'k': 'scale', 'mode': 'balance', 'left': ['car'], 'right': ['leaf'], 'label': 'Balance: suitcase and feather'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the one that is heavier.', correct_when='Points to the bucket of apples. “The bucket is heavier than the teddy.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple', 'apple'], 'right': ['ball'], 'label': 'Balance: bucket of apples and teddy'}),
        dict(mode='point', prompt='Point to the one that is heavier.', correct_when='Points to the bucket (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple', 'apple'], 'right': ['ball'], 'label': 'Balance: bucket of apples and teddy'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the one that is lighter.', correct_when='Points to the letter. “The letter is lighter than the hat.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['leaf'], 'label': 'Balance: hat and letter'}),
        dict(mode='point', prompt='Point to the one that is heavier.', correct_when='Points to the bottle of water (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['cup', 'cup'], 'label': 'Balance: key and bottle'}),
        dict(mode='point', prompt='Point to the one that is lighter.', correct_when='Points to the balloon (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['car'], 'label': 'Balance: balloon and suitcase'}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Says we cannot tell by looking, then tests the 2 boxes', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube'], 'label': 'Balance: big light box and small heavy box'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the melon (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple'], 'right': ['cube'], 'label': 'Balance: melon and strawberry'}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the feather (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube', 'cube'], 'right': ['leaf'], 'label': 'Balance: book and feather'}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the key (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube'], 'label': 'Balance: balloon and key'}),
        dict(mode='build', prompt='Use real objects to show something heavy on the low side.', correct_when='Builds it: any heavy object drawn on the low (left) pan', tool={'k': 'scale', 'mode': 'balance', 'left': [], 'right': ['leaf'], 'label': 'Balance: draw something heavy'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “The ___ is heavier than the ___.”?', frame='The ___ is heavier than the ___.', correct_when='Says it (or points while the adult says it): “The book is heavier than the pencil.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube', 'cube'], 'right': ['leaf'], 'label': 'Balance: book and pencil'}),
    ],
})
