"""PK4 · Find a balance (WRM Reception Spring Block 2 Step 2).
Sources: the teaching slides (how many cubes do we need to balance the scale? an apple: 3 cubes, a cherry: 1 cube,
a football: 5 cubes: “The mass of the ___ is ___ cubes.”), the step page (notes and guidance, key questions, sentence
stems, adult-led learning: add cubes until the scale is balanced and count them, more or fewer cubes for a new object,
a plank on a crate, a big feather and a small pebble, number shapes, Balancing Act) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, one, line_of, numcards, INK
from defs._pk_b3 import V, opts, scale, dish, shape, PAPER
from defs._w07_k import _w

L = dict(
    id="PK_Find_a_balance", warm_h=30, check_h=46,
    tools=["cube", "counters", "numbertrack"],
    grade="PK4",
    title="Find a balance",
    ican="I can balance a scale with cubes.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Spring Block 2 · Step 2",
    warm_domains=["Number", "Shapes"],
    prereq=[
        dict(q=f'Circle the <b>heavier</b> object.{V(scale("teddy", "feather", "left", s=80))}', a="the teddy (its side is lower)", slide="Circle the heavier object."),
        dict(q=f'Count the cubes.{V(line_of("cube", 5, s=58, gap=16))}', a="5", slide="Count the cubes."),
    ],
    intro=dict(
        vocab=[("balanced", "both sides are level"), ("level", "flat and straight, not tipped"), ("cubes", "we count cubes to measure")],
        svg=scale("apple", ["cube"] * 3, "level", s=100),
        rule="The scale is balanced when the line is level. Then we count the cubes.",
        stem="The mass of the ___ is ___ cubes.",
    ),
    ido=[
        dict(prompt="Count the cubes. The scale is balanced.", svg=scale("apple", ["cube"] * 3, "level", s=110),
             a="3 cubes. “The mass of the apple is 3 cubes.”",
             notes="Put an apple on the scale. Add cubes one at a time to the other side. Stop when the line is level. "
                   "Gesture a flat straight line: 'Balanced.' Count the cubes: '1, 2, 3.' All say: 'The mass of the apple is 3 cubes.'"),
        dict(prompt="Find the scale that is balanced.", svg=side(scale("apple", "cube", "left", s=90), scale("apple", ["cube"] * 3, "level", s=90), gap=40),
             a="The first scale is not balanced (it tips). The second is balanced.",
             notes="SHOW the first scale. ASK: 'Is it balanced?' SAY: 'No. It tips. The apple side is down. We need more cubes.' "
                   "Add cubes until it is level: 'Now it is balanced.'"),
    ],
    wedo=[
        dict(prompt="Count the cubes. The scale is balanced.", svg=scale("strawberry", "cube", "level", s=110),
             a="1 cube. “The mass of the strawberry is 1 cube.”",
             notes="A child puts a strawberry on the scale and adds cubes until it is level. Count: 1. "
                   "All say: 'The mass of the strawberry is 1 cube.'"),
        dict(prompt="Count the cubes. The scale is balanced.", svg=scale("ball", ["cube"] * 5, "level", s=110),
             a="5 cubes. “The mass of the ball is 5 cubes.”",
             notes="Put a ball on the scale. ASK: 'Will we need more or fewer cubes than the apple?' Children predict. Add cubes until level. "
                   "Count: 5. SAY: 'The ball is heavier. It needs more cubes.'"),
        dict(prompt="Which needs more cubes?", svg=side(caption(scale("feather", "cube", "level", s=80), "big feather"), caption(scale("shell", ["cube"] * 3, "level", s=80), "small shell"), gap=50),
             a="the small shell needs more cubes; it is heavier",
             notes="Show a big feather and a small shell (or pebble). ASK: 'Which will need more cubes to balance?' Children predict. "
                   "Test both. SAY: 'The shell needs more cubes. Big is not always heavier.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the cubes. Circle the number.", svg=stack(scale("pear", ["cube"] * 2, "level", s=80), numcards([1, 2, 3], w=56, h=70, fs=50, gap=14, write=False), gap=16),
             a="2"),
        dict(stars=1, prompt="Circle the scale that is balanced.", svg=stack(frame(scale("apple", "cube", "left", s=70), pad=8), frame(scale("apple", ["cube"] * 3, "level", s=70), pad=8), gap=16),
             a="the bottom scale (level)"),
        dict(stars=2, prompt="Count the cubes. Circle the number.", svg=stack(scale("teddy", ["cube"] * 4, "level", s=80), numcards([3, 4, 5], w=56, h=70, fs=50, gap=14, write=False), gap=16),
             a="4"),
        dict(stars=3, prompt="Circle the heavier object.", svg=stack(scale("apple", ["cube"] * 3, "level", s=72), scale("ball", ["cube"] * 5, "level", s=72), gap=20),
             a="the ball (it needs more cubes)"),
    ],
    exit=[
        dict(wide=True, prompt="Count the cubes. Circle the number.", svg=side(scale("plum", ["cube"] * 3, "level", s=100), numcards([2, 3, 4], w=64, h=78, fs=56, gap=20, write=False), gap=50), work="",
             a="3: “The mass of the plum is 3 cubes.” Heavier objects need more cubes."),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Count the cubes. Circle the number.", svg=stack(scale("orange", ["cube"] * 3, "level", s=80), numcards([1, 3, 5], w=56, h=70, fs=50, gap=14, write=False), gap=16),
         a="3"),
    dict(stars=1, extra=True, prompt="Circle the scale that is balanced.", svg=stack(frame(scale("ball", ["cube"] * 2, "level", s=70), pad=8), frame(scale("ball", "cube", "left", s=70), pad=8), gap=16),
         a="the top scale (level)"),
    dict(stars=2, extra=True, prompt="Count the cubes. Circle the number.", svg=stack(scale("car", ["cube"] * 5, "level", s=80), numcards([4, 5, 6], w=56, h=70, fs=50, gap=14, write=False), gap=16),
         a="5"),
    dict(stars=2, extra=True, prompt="Circle the scale that is balanced.", svg=stack(frame(scale("fish", ["cube"] * 4, "right", s=70), pad=8), frame(scale("fish", ["cube"] * 2, "level", s=70), pad=8), gap=16),
         a="the bottom scale (level); the top scale has too many cubes, so the cube side is down"),
    dict(stars=3, extra=True, prompt="Circle the lighter object.", svg=stack(scale("teddy", ["cube"] * 4, "level", s=72), scale("ball", ["cube"] * 2, "level", s=72), gap=20),
         a="the ball (it needs fewer cubes: 2, the teddy needs 4)"),
]
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the plate with <b>zero</b>.{V(opts(dish(0, W=170, H=100), dish(3, s=46, W=170, H=100), gap=26))}', a="the empty plate (on the left)",
         slide="Circle the plate with zero.", strand="Number", when="last month", calc=False),
    dict(q=f'Circle the square.{V(opts(shape("rect", 84), shape("tri", 80), shape("square", 80)))}', a="the square (on the right)",
         slide="Circle the square.", strand="Shapes", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will balance a scale. We will count the cubes."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 2 · Step 2 · Find a balance"
L["guide_url"] = "https://drive.google.com/file/d/1YHwNYwtaS-hxzlsAWmGiiB9c5P-XCyQQ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A scale is balanced when both sides have the same mass and the line is level; we add cubes until it balances: “The mass of the ___ is ___ cubes.”</p>
<div class="dnm"><b>Do not miss:</b> stop when the line is level, then count the cubes.</div>
<h4>Key model</h4><p>A balance scale and multilink cubes; gesture a flat, straight line for “balanced”.</p>
<h4>Avoid</h4><p>Grams, kilograms and numbers on a dial: cubes are the only unit.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: zero, the square.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>“Which side is heavier? How do you know?”</li><li>Touch and count 5 cubes.</li></ul>
<div class="dnm"><b>Gate:</b> if a child does not link the lower side to heavier, redo Step 1 with a real scale first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>balanced</b> = both sides are level</li><li><b>level</b> = flat and straight, not tipped</li><li><b>cubes</b> = we count cubes to measure</li></ul>
<h4>Teacher words</h4><ul><li>“What has happened to the balance scale?”</li><li>“Which side needs more cubes?”</li><li>“Is it balanced? How do you know?”</li></ul>
<h4>Resources</h4><p>A balance scale, multilink cubes, classroom objects (fruit, a ball, a teddy), a big feather and a small pebble, a plank on a crate, Balancing Act (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>An apple: add cubes until level, count 3.</li><li>A tipped scale: not balanced; add cubes.</li><li>Say the stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Calls a tipped scale balanced:</b> gesture a flat line: “Is the line flat?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>A strawberry (1 cube), a ball (5 cubes), predict then test a big feather and a small shell.</p>
<h4>Watch for</h4><ul><li><b>Forgets to count the cubes:</b> “Now count the cubes. That is the mass.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Cubes and a scale on the table. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: count the cubes, find the balanced scale. Leave comparing 2 objects (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, oral and point)</h4><ul><li>Child counts the cubes: “The mass of the plum is 3 cubes.”</li><li>“This object is heavier. Will it need more or fewer cubes?” More.</li></ul>
<h4>Show call</h4><p>Show a tipped scale. “Is it balanced? What do we do?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The mass of the ___ is ___ cubes.” “The scale is balanced because ___.”</p><h4>Support</h4><p>Real cubes to count beside the picture.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: “Which plate has none?”; count the sides.")
for p, g in zip(L["prereq"], [
    _gd(intro="We find the heavier object.", steps=["Look at the scale.", "Find the side that is down.", "Circle that object."],
        tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Balance: teddy and feather"}],
        point="The heavier object pulls its side down, so the lower side is heavier: the teddy.", say="“Which side is heavier? How do you know?”", ell="Gesture arm down: heavier.",
        tier2="Use a real scale.", watch="Circling the up side. Response: “Heavy pulls down, like your hand when you hold it. Which side is down?”",
        stuck="Gate: if the lower side is not linked to heavier, redo Step 1 with a real scale."),
    _gd(intro="We count the cubes.", steps=["Touch each cube.", "Say one number for each.", "Say the last number: 5."],
        tools=[{"k": "counters", "n": 5, "color": "red"}],
        point="Count 5 cubes: one number for each. The last number is how many.", say="“How many cubes? How do you know?”", ell="Frame: “There are 5 cubes.”",
        tier2="Move each cube as you count.", watch="Touching a cube twice. Response: “One number for each cube. Move it as you count.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Balanced means level: both sides have the same mass.",
                       ell="Pre-teach 3 words: balanced (arms out level), level (flat hand), cubes (hold up a cube).",
                       student="“The mass of the ___ is ___ cubes.” Rehearse: choral, partner, on your own.",
                       tier2="Add real cubes one at a time to a real scale.")
for p, g in zip(L["ido"], [
    _gd(intro="We balance the apple with cubes.",
        steps=["Put the apple on one side.", "Add cubes one at a time.", "Stop when the line is level.", "Count the cubes: 3."],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"], "label": "Balance: apple and 3 cubes"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="Add cubes until the scale is level: then the apple and the cubes weigh the same, so its mass is 3 cubes.", say="“Is it balanced? How do you know? So how many cubes is the apple?”", student="“The mass of the apple is 3 cubes.”",
        ell="Gesture a flat line: balanced.", tier2="Count each cube as it goes on.",
        watch="Stopping too early. Response: “Is the line flat? The apple's side is still down, so add another cube.”"),
    _gd(intro="We check if the scale is balanced.",
        steps=["Look at the line.", "Tipped: not balanced.", "Level: balanced."],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"], "label": "Apple and 1 cube: tips"}, {"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"], "label": "Apple and 3 cubes: level"}],
        point="A tipped scale is not balanced: one side is heavier and pulls down.", say="“Is it balanced? How do you know?”", student="“It is balanced. The line is level.”",
        ell="Frame: “It is / is not balanced.”", tier2="Hold a ruler flat beside the scale.",
        watch="Calling the tipped scale balanced. Response: “Is the line flat? One side is down, so one side is heavier.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We balance a strawberry.",
        steps=["Put the strawberry on.", "Add 1 cube.", "Look: level.", "Say: “1 cube.”"],
        tools=[{"k": "cube", "n": 1, "label": "Strawberry: 1 cube"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 1}],
        point="A light object needs few cubes to balance: the strawberry is 1 cube.", say="“How many cubes? Why so few?”", student="“The mass of the strawberry is 1 cube.”",
        ell="Frame: “The mass of the ___ is ___ cube.”", tier2="Use a real strawberry and scale.",
        watch="Adding more cubes after it is level. Response: “Stop. It is level. More cubes would make the cube side heavier.”"),
    _gd(intro="We balance a ball.",
        steps=["Guess: more or fewer cubes?", "Add cubes until level.", "Count: 5."],
        tools=[{"k": "cube", "n": 5, "label": "Ball: 5 cubes"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 5}],
        point="A heavier object needs more cubes to balance: the ball is 5 cubes.", say="“More or fewer cubes than the apple? So is the ball heavier or lighter?”", student="“The mass of the ball is 5 cubes.”",
        ell="Frame: “It needs more cubes.”", tier2="Count the cubes into a five frame.",
        watch="Not counting the cubes. Response: “Count them. The number of cubes is the mass.”"),
    _gd(intro="We test a big feather and a small shell.",
        steps=["Guess: which needs more cubes?", "Balance each one.", "Count the cubes.", "Say: “The shell needs more.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube"], "label": "Balance: feather and cubes"}],
        point="Big is not always heavier. The small shell needs more cubes, so it is heavier.", say="“Which will need more cubes? Let's test. Were you right? How do you know?”", student="“The shell needs more cubes.”",
        ell="Frame: “I think the ___ needs more.”", tier2="Hold both before testing.",
        watch="Saying the big feather is heavier. Response: “Big is size. Let's test it with cubes.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 2.", "Circle 2."],
        tools=[{"k": "cube", "n": 2, "label": "Pear: 2 cubes"}, {"k": "numcards", "from": 1, "to": 3}],
        point="Count the cubes that balance the pear: that number is its mass.", ell="Frame: “The mass of the pear is 2 cubes.”", tier2="Build it with real cubes.",
        tell="“Count the cubes.”", watch="Circling 1. Response: “Touch each cube. 2 cubes balance the pear.”"),
    _gd(intro="In this problem we find the balanced scale.",
        steps=["Look at each scale.", "Find the level line.", "Circle that scale."],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"], "label": "Apple and 1 cube: tips"}, {"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"], "label": "Apple and 3 cubes: level"}],
        point="Balanced means level: both sides weigh the same.", ell="Frame: “It is balanced. The line is level.”", tier2="Hold a ruler flat beside each picture.",
        tell="“Look for a flat line.”", watch="Circling the tipped scale. Response: “Is the line flat? If one side is down, it is not balanced.”"),
    _gd(intro="In this problem we count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 4.", "Circle 4."],
        tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube", "cube"], "label": "Balance: teddy and 4 cubes"}, {"k": "numcards", "from": 3, "to": 5}],
        point="★★ 4 cubes balance the teddy, so its mass is 4 cubes.", ell="Frame: “The mass of the teddy is 4 cubes.”", tier2="Build 4 real cubes.",
        tell="“Count each cube once.”", watch="Circling 5. Response: “Touch and count again, one touch each.”"),
    _gd(intro="In this problem we find the heavier object.",
        steps=["Count the apple's cubes: 3.", "Count the ball's cubes: 5.", "Circle the one with more cubes."],
        tools=[{"k": "cube", "towers": [3, 5], "label": "Apple 3 cubes, ball 5 cubes"}],
        point="★★★ The object that needs more cubes to balance is heavier.", ell="Frame: “The ball is heavier. It needs more cubes.”", tier2="Build both towers and compare.",
        tell="“More cubes to balance: heavier.”", watch="Circling the apple. Response: “Which needs more cubes? More cubes means it pulls down more.”",
        reveals="Links heavier to more cubes."),
    _gd(intro="In this problem we count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 3.", "Circle 3."],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"], "label": "Orange: 3 cubes"}, {"k": "numcards", "from": 1, "to": 5}],
        point="Count the cubes that balance the orange: 3 cubes, so its mass is 3 cubes.", ell="Frame: “The mass of the orange is 3 cubes.”", tier2="Build it with real cubes.",
        tell="“Count the cubes.”", watch="Circling 5 (the biggest number). Response: “Touch each cube and count. Stop at the last cube.”"),
    _gd(intro="In this problem we find the balanced scale.",
        steps=["Look at each scale.", "Find the level line.", "Circle that scale."],
        tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube"], "label": "Ball and 2 cubes: level"}, {"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube"], "label": "Ball and 1 cube: tips"}],
        point="Balanced means level: the line is flat. The bottom scale tips, so it is not balanced.", ell="Frame: “It is balanced. The line is level.”", tier2="Hold a ruler flat beside each picture.",
        tell="“Look for a flat line.”", watch="Circling the bottom scale (the ball side is down). Response: “Is the line flat? One side is down, so it is not balanced.”"),
    _gd(intro="In this problem we count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 5.", "Circle 5."],
        tools=[{"k": "scale", "mode": "balance", "left": ["car"], "right": ["cube", "cube", "cube", "cube", "cube"], "label": "Car: 5 cubes"}, {"k": "numcards", "from": 4, "to": 6}],
        point="★★ 5 cubes balance the toy car, so its mass is 5 cubes.", ell="Frame: “The mass of the car is 5 cubes.”", tier2="Build 5 real cubes; move each one as you count.",
        tell="“Count each cube once.”", watch="Circling 4 or 6. Response: “Touch and count again, one touch each.”"),
    _gd(intro="In this problem we find the balanced scale.",
        steps=["Look at each scale.", "The top one tips: the cube side is down.", "The bottom one is level.", "Circle the bottom scale."],
        tools=[{"k": "scale", "mode": "balance", "left": ["fish"], "right": ["cube", "cube", "cube", "cube"], "label": "Fish and 4 cubes: tips"}, {"k": "scale", "mode": "balance", "left": ["fish"], "right": ["cube", "cube"], "label": "Fish and 2 cubes: level"}],
        point="★★ Too many cubes also tips the scale: the cube side goes down. Balanced is only when the line is level.", ell="Frame: “It is balanced. The line is level.”", tier2="Put too many cubes on a real scale; take some off until it is level.",
        tell="“Look for a flat line.”", watch="Circling the top scale (it has more cubes). Response: “More cubes is not balanced. Is the line flat?”"),
    _gd(intro="In this problem we find the lighter object.",
        steps=["Count the teddy's cubes: 4.", "Count the ball's cubes: 2.", "Circle the one with fewer cubes."],
        tools=[{"k": "cube", "towers": [4, 2], "label": "Teddy 4 cubes, ball 2 cubes"}],
        point="★★★ The object that needs fewer cubes to balance is lighter: the ball.", ell="Frame: “The ball is lighter. It needs fewer cubes.”", tier2="Build both towers and compare.",
        tell="“Fewer cubes to balance: lighter.”", watch="Circling the teddy (it has more cubes). Response: “Lighter needs fewer cubes. Which has fewer?”",
        reveals="Links lighter to fewer cubes. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 3.", "Circle 3.", "Say: “The mass of the plum is 3 cubes.”"],
        tools=[{"k": "cube", "n": 3, "label": "Plum: 3 cubes"}, {"k": "numcards", "from": 2, "to": 4}],
        point="Balance and measure with cubes; say why heavier objects need more cubes.", reveals="Counts 3 and uses the stem; says a heavier object needs more cubes.",
        ell="Frame: “The mass of the ___ is ___ cubes.”", tier2="Let the child count real cubes.",
        watch="Circling 2 or 4. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], _E[1], w.pattern_next(["apple", "banana", "apple", "banana"], ["banana", "apple", "pear"], "apple", when="last term")])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_B = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}
_C = lambda n: ["cube"] * n
_add26(L, {
    "prereq": [
        _S(["Put a teddy and a feather on a real balance.", "Watch: the teddy side goes down."], ["Point to the low side of the scale.", "Circle what is on it."],
           "“The heavier side goes down.”", [_B(["teddy"], ["leaf"])]),
        _S(["Line up 5 real cubes.", "Touch and move each one: 1 to 5."], ["Put a counter on each cube.", "Say the last number: 5."],
           "“The last number tells how many: 5.”", [{"k": "cube", "n": 5}, {"k": "tenframe", "count": 5}]),
    ],
    "ido": [
        _S(["Put an apple on a real balance.", "Add 1 cube at a time. Watch the line.", "Stop when it is level. Count: 3."], ["Point to the level line.", "Touch and count the cubes: 1, 2, 3."],
           "“Level means balanced. The apple and 3 cubes have the same mass.”", [_B(["apple"], _C(3)), {"k": "cube", "n": 3}]),
        _S(["Put an apple and 1 cube on a balance: it tips.", "Add 2 more cubes: it is level."], ["Run a finger along each line.", "Tipped: not balanced. Level: balanced."],
           "“Tipped is not balanced. Level is balanced.”", [_B(["apple"], ["cube"]), _B(["apple"], _C(3))]),
    ],
    "wedo": [
        _S(["Put a strawberry on a balance.", "Add 1 cube: level. Stop."], ["Point to the level line.", "Count the cubes: 1."],
           "“The mass of the strawberry is 1 cube.”", [{"k": "cube", "n": 1}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 1}]),
        _S(["Put a ball on a balance.", "Add cubes one at a time until it is level.", "Count them: 5."], ["Build a tower of 5 cubes.", "Count the cubes: 1 to 5."],
           "“The ball is heavier than the apple: it needs more cubes, 5.”", [{"k": "cube", "n": 5}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 5}]),
        _S(["Put a big feather on a balance: add cubes until level.", "Do the same with a small shell.", "Compare the 2 cube towers."], ["Build a short tower for the feather, a taller one for the shell.", "Point to the taller tower."],
           "“Big is not always heavy. The shell needs more cubes.”", [_B(["leaf"], _C(2)), {"k": "cube", "towers": [1, 3]}]),
    ],
    "youdo": [
        _S(["Put a pear on a balance. Add cubes until level.", "Count the cubes: 2."], ["Touch each cube in the picture.", "Circle the number you said last."],
           "“The mass of the pear is 2 cubes.”", [{"k": "cube", "n": 2}, {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Put an apple and 1 cube on a balance: it tips.", "Add cubes to 3: it is level."], ["Run a finger along each line.", "Circle the scale with a level line."],
           "“Level is balanced.”", [_B(["apple"], ["cube"]), _B(["apple"], _C(3))]),
        _S(["Put a teddy on a balance. Add cubes until level.", "Count the cubes: 4."], ["Touch each cube in the picture.", "Circle the number you said last."],
           "“The mass of the teddy is 4 cubes.”", [_B(["teddy"], _C(4)), {"k": "numcards", "from": 3, "to": 5}]),
        _S(["Build a tower of 3 cubes for the apple, 5 for the ball.", "Stand them side by side."], ["Count the cubes on each scale: 3 and 5.", "Circle the one with more cubes."],
           "“More cubes means heavier: the ball.”", [{"k": "cube", "towers": [3, 5]}, _B(["apple"], _C(3))]),
        _S(["Put an orange on a balance. Add cubes until level.", "Count the cubes: 3."], ["Touch each cube in the picture.", "Circle the number you said last."],
           "“The mass of the orange is 3 cubes.”", [_B(["apple"], _C(3)), {"k": "numcards", "from": 1, "to": 5}]),
        _S(["Put a ball and 1 cube on a balance: it tips.", "Add 1 more cube: it is level."], ["Run a finger along each line.", "Circle the scale with a level line."],
           "“Level is balanced.”", [_B(["ball"], _C(2)), _B(["ball"], ["cube"])]),
        _S(["Put a toy car on a balance. Add cubes until level.", "Count the cubes: 5."], ["Touch each cube in the picture.", "Circle the number you said last."],
           "“The mass of the car is 5 cubes.”", [_B(["car"], _C(5)), {"k": "numcards", "from": 4, "to": 6}]),
        _S(["Put a toy fish and 4 cubes on a balance: the cube side goes down.", "Take cubes off until it is level: 2 cubes."], ["Run a finger along each line.", "Circle the scale with a level line."],
           "“Too many cubes tips it too. Level is balanced.”", [_B(["fish"], _C(4)), _B(["fish"], _C(2))]),
        _S(["Build a tower of 4 cubes for the teddy, 2 for the ball.", "Stand them side by side."], ["Count the cubes on each scale: 4 and 2.", "Circle the one with fewer cubes."],
           "“Fewer cubes means lighter: the ball.”", [{"k": "cube", "towers": [4, 2]}, _B(["ball"], _C(2))]),
    ],
    "exit": [
        _S(["Put a plum on a balance. Add cubes until level.", "Count the cubes: 3."], ["Touch each cube in the picture.", "Circle the number you said last."],
           "“The mass of the plum is 3 cubes.”", [{"k": "cube", "n": 3}, {"k": "numcards", "from": 2, "to": 4}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 5."],
        point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “One touch, one number.”", tools=[{"k": "dice", "n": 1, "value": 5}],
        support=_S(["Put a counter on each dot.", "Count: 1 to 5."], ["Draw 5 dots like the dice.", "Check off each dot as you count."], "“The last number tells how many: 5.”",
                   [{"k": "dotcards", "n": 5}, {"k": "fingers", "n": 5}])),
    _gd(intro="In this box we find the plate with zero.", steps=["Look at the 2 plates.", "Which has nothing on it?", "Circle the empty plate."],
        point="Zero means none: nothing is on the plate.", ell="Frame: “This plate has zero.” Show an empty hand.", tier2="Use 2 real plates: 3 counters and none.",
        watch="Circling the plate with 3. Response: “How many on this plate? None is zero.”", tools=[{"k": "tenframe", "count": 0}, {"k": "fingers", "n": 0}],
        support=_S(["Put 3 counters on one plate, none on the other.", "Count each plate.", "Nothing to count: zero."], ["Point to each plate.", "Circle the plate with nothing."],
                   "“None. Zero.”", [{"k": "tenframe", "count": 0}, {"k": "fingers", "n": 0}])),
    _gd(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 sides, all the same.", "Circle the square."],
        point="A square has 4 sides, all the same. A rectangle has 2 long and 2 short sides.", ell="Frame: “This is a square.” Trace 4 sides in the air.",
        tier2="Feel a square and a rectangle card.", watch="Circling the rectangle. Response: “Are all the sides the same?”",
        tools=[{"k": "shapes2d", "shapes": ["rectangle", "triangle", "square"], "show": ["sides"]}],
        support=_S(["Give a rectangle, a triangle and a square card.", "Lay a straw along each side. Are they all the same?"], ["Count the sides of each shape.", "Circle the one with 4 sides the same."],
                   "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["rectangle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we find what comes next.", steps=["Read the pattern: apple, banana, apple, banana.", "Say what comes next.", "Circle the apple."],
        point="A pattern repeats the same part again and again: after banana comes apple.", ell="Frame: “Next is apple.”", tier2="Lay real fruit in the pattern.",
        watch="Circling the banana. Response: “Read it with me: apple, banana, apple, banana ... ?”",
        tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}],
        support=_S(["Lay apple, banana, apple, banana with real fruit or cards.", "Say it. Put the next one."], ["Point and say each picture.", "Circle the next one: apple."],
                   "“Apple, banana, again and again. Apple comes next.”", [{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Find a balance: the balance scale with this problem's object and cubes (level = balanced),
# the cube tower that counts the mass, and a number track or cards to say the number.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
SC, CU = bt.SC, bt.CU
C = lambda n: ["cube"] * n
_sb(L, {
    "warm": [[o("warm", 0), bt.DC(5), bt.CM(5, "counter", "line")], [bt.TF5(0), bt.FG(0), bt.CM(0, "counter", "scatter")],
             [o("warm", 2), bt.PB(["square", "triangle"])], [o("warm", 3), bt.AP("AB", 2, 1), bt.PM("AB", "colors", 2, 1)]],
    "prereq": [[o("prereq", 0), bt.BAL(["teddy"], ["teddy"])], [bt.CM(5, "cube", "line"), CU(5), bt.TF5(5)]],
    "ido": [[SC(["apple"], C(3)), CU(3), bt.NT(0, 5, marker=3)], [SC(["apple"], C(1)), SC(["apple"], C(3))]],
    "wedo": [[SC(["apple"], C(1)), CU(1), bt.NT(0, 5, marker=1)], [SC(["ball"], C(5)), CU(5), bt.NT(0, 5, marker=5)],
             [SC(["leaf"], C(2)), SC(["fish"], C(4)), CU(2, 4)]],
    "youdo": [[SC(["apple"], C(2)), CU(2), bt.NC(1, 3)], [SC(["apple"], C(1)), SC(["apple"], C(3))],
              [SC(["teddy"], C(4)), CU(4), bt.NC(3, 5)], [CU(3, 5), SC(["apple"], C(3)), SC(["ball"], C(5))],
              [SC(["apple"], C(3)), CU(3), bt.NC(1, 5)], [SC(["ball"], C(2)), SC(["ball"], C(1))],
              [SC(["car"], C(5)), CU(5), bt.NC(4, 6)], [SC(["fish"], C(4)), SC(["fish"], C(2))],
              [CU(4, 2), SC(["teddy"], C(4)), SC(["ball"], C(2))]],
    "exit": [[SC(["apple"], C(3)), CU(3), bt.NC(2, 4)]],
})
_sst(L, {
    "warm": [(bt.CT(5), bt.DC(5)), (bt.CT(3), bt.TF5(0)), (bt.PB(["square", "triangle"]), o("warm", 2)), (bt.PM("AB", "objects", 2, 1), o("warm", 3))],
    "prereq": [(o("prereq", 0), o("prereq", 0)), (CU(5), bt.TF5(5))],
    "ido": [(SC(["apple"], C(3)), CU(3)), (SC(["apple"], C(1)), SC(["apple"], C(3)))],
    "wedo": [(SC(["apple"], C(1)), CU(1)), (SC(["ball"], C(5)), CU(5)), (SC(["fish"], C(4)), CU(2, 4))],
    "youdo": [(SC(["apple"], C(2)), CU(2)), (SC(["apple"], C(1)), SC(["apple"], C(3))), (SC(["teddy"], C(4)), CU(4)), (CU(3, 5), SC(["ball"], C(5))),
              (SC(["apple"], C(3)), CU(3)), (SC(["ball"], C(1)), SC(["ball"], C(2))), (SC(["car"], C(5)), CU(5)), (SC(["fish"], C(4)), SC(["fish"], C(2))), (CU(4, 2), SC(["ball"], C(2)))],
    "exit": [(SC(["apple"], C(3)), CU(3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='point', prompt='Point to the plate with zero.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the empty plate (on the left)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'triangle', 'square'], 'show': ['sides']}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['apple', 'banana'], answer='apple', correct_when='Points to or taps apple: the apple (in the middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 1}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the teddy (its side is lower)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf'], 'label': 'Balance: teddy and feather'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'cube', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 cubes. “The mass of the apple is 3 cubes.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the scale that is balanced.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to The first scale is not balanced (it tips). The second is balanced.', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 cube. “The mass of the strawberry is 1 cube.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 cubes. “The mass of the ball is 5 cubes.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the one that needs more cubes.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the small shell: it needs 3 cubes, the feather needs 1; the shell is heavier', tool={'k': 'scale', 'mode': 'balance', 'left': ['shell'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube']}),
        dict(mode='point', prompt='Point to the scale that is balanced.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom scale (level)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the ball (it needs more cubes)', tool={'k': 'cube', 'towers': [3, 5]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[1, 3, 5], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the scale that is balanced.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top scale (level)', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'scale', 'mode': 'balance', 'left': ['car'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the scale that is balanced.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom scale (level)', tool={'k': 'scale', 'mode': 'balance', 'left': ['fish'], 'right': ['cube', 'cube']}),
        dict(mode='point', prompt='Point to the lighter object.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the ball (it needs fewer cubes)', tool={'k': 'cube', 'towers': [4, 2]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3: “The mass of the plum is 3 cubes.” Heavier objects need more cubes.', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
    ],
})
