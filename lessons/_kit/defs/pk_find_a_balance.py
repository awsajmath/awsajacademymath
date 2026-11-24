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
        dict(prompt="Which needs more cubes?", svg=side(caption(one("feather", 130), "big"), caption(one("shell", 70), "small"), gap=60),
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
        tools=[{"k": "cube"}],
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
        tools=[{"k": "cube"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="Add cubes until the scale is level: then the apple and the cubes weigh the same, so its mass is 3 cubes.", say="“Is it balanced? How do you know? So how many cubes is the apple?”", student="“The mass of the apple is 3 cubes.”",
        ell="Gesture a flat line: balanced.", tier2="Count each cube as it goes on.",
        watch="Stopping too early. Response: “Is the line flat? The apple's side is still down, so add another cube.”"),
    _gd(intro="We check if the scale is balanced.",
        steps=["Look at the line.", "Tipped: not balanced.", "Level: balanced."],
        tools=[{"k": "cube"}],
        point="A tipped scale is not balanced: one side is heavier and pulls down.", say="“Is it balanced? How do you know?”", student="“It is balanced. The line is level.”",
        ell="Frame: “It is / is not balanced.”", tier2="Hold a ruler flat beside the scale.",
        watch="Calling the tipped scale balanced. Response: “Is the line flat? One side is down, so one side is heavier.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We balance a strawberry.",
        steps=["Put the strawberry on.", "Add 1 cube.", "Look: level.", "Say: “1 cube.”"],
        tools=[{"k": "cube"}],
        point="A light object needs few cubes to balance: the strawberry is 1 cube.", say="“How many cubes? Why so few?”", student="“The mass of the strawberry is 1 cube.”",
        ell="Frame: “The mass of the ___ is ___ cube.”", tier2="Use a real strawberry and scale.",
        watch="Adding more cubes after it is level. Response: “Stop. It is level. More cubes would make the cube side heavier.”"),
    _gd(intro="We balance a ball.",
        steps=["Guess: more or fewer cubes?", "Add cubes until level.", "Count: 5."],
        tools=[{"k": "cube"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 5}],
        point="A heavier object needs more cubes to balance: the ball is 5 cubes.", say="“More or fewer cubes than the apple? So is the ball heavier or lighter?”", student="“The mass of the ball is 5 cubes.”",
        ell="Frame: “It needs more cubes.”", tier2="Count the cubes into a five frame.",
        watch="Not counting the cubes. Response: “Count them. The number of cubes is the mass.”"),
    _gd(intro="We test a big feather and a small shell.",
        steps=["Guess: which needs more cubes?", "Balance each one.", "Count the cubes.", "Say: “The shell needs more.”"],
        tools=[{"k": "cube"}],
        point="Big is not always heavier. The small shell needs more cubes, so it is heavier.", say="“Which will need more cubes? Let's test. Were you right? How do you know?”", student="“The shell needs more cubes.”",
        ell="Frame: “I think the ___ needs more.”", tier2="Hold both before testing.",
        watch="Saying the big feather is heavier. Response: “Big is size. Let's test it with cubes.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 2.", "Circle 2."],
        tools=[{"k": "cube"}],
        point="Count the cubes that balance the pear: that number is its mass.", ell="Frame: “The mass of the pear is 2 cubes.”", tier2="Build it with real cubes.",
        tell="“Count the cubes.”", watch="Circling 1. Response: “Touch each cube. 2 cubes balance the pear.”"),
    _gd(intro="In this problem we find the balanced scale.",
        steps=["Look at each scale.", "Find the level line.", "Circle that scale."],
        tools=[{"k": "cube"}],
        point="Balanced means level: both sides weigh the same.", ell="Frame: “It is balanced. The line is level.”", tier2="Hold a ruler flat beside each picture.",
        tell="“Look for a flat line.”", watch="Circling the tipped scale. Response: “Is the line flat? If one side is down, it is not balanced.”"),
    _gd(intro="In this problem we count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 4.", "Circle 4."],
        tools=[{"k": "cube"}],
        point="★★ 4 cubes balance the teddy, so its mass is 4 cubes.", ell="Frame: “The mass of the teddy is 4 cubes.”", tier2="Build 4 real cubes.",
        tell="“Count each cube once.”", watch="Circling 5. Response: “Touch and count again, one touch each.”"),
    _gd(intro="In this problem we find the heavier object.",
        steps=["Count the apple's cubes: 3.", "Count the ball's cubes: 5.", "Circle the one with more cubes."],
        tools=[{"k": "cube"}],
        point="★★★ The object that needs more cubes to balance is heavier.", ell="Frame: “The ball is heavier. It needs more cubes.”", tier2="Build both towers and compare.",
        tell="“More cubes to balance: heavier.”", watch="Circling the apple. Response: “Which needs more cubes? More cubes means it pulls down more.”",
        reveals="Links heavier to more cubes."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Count the cubes.",
        steps=["Look: the scale is level.", "Count the cubes: 3.", "Circle 3.", "Say: “The mass of the plum is 3 cubes.”"],
        tools=[{"k": "cube"}],
        point="Balance and measure with cubes; say why heavier objects need more cubes.", reveals="Counts 3 and uses the stem; says a heavier object needs more cubes.",
        ell="Frame: “The mass of the ___ is ___ cubes.”", tier2="Let the child count real cubes.",
        watch="Circling 2 or 4. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], _E[1], w.pattern_next(["apple", "banana", "apple", "banana"], ["banana", "apple", "pear"], "apple", when="last term")])
