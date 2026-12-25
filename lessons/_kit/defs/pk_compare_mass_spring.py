"""PK4 · Compare mass (Block 8, Spring). Not the Autumn step of the same name (Block 2, week 3): this file keeps its own
id and slug so both lessons can live on the site.
Sources: WRM Reception Spring Block 2 (Mass and capacity) Step 1: the teaching slides (which object is heavier / lighter?
how do you know? an apple and a cherry, a leaf and a stone, a button and a pine cone, a cube tower and a sock on a
balance scale: “The heavier object is lower on the balance scale.”), the step page (notes and guidance, key questions,
sentence stems, adult-led learning: predict then test on a balance scale, a home-made scale, more than one object on
each side, Who Sank the Boat?) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, one, line_of, numcards, drawbox, INK
from defs._pk_b3 import V, opts, scale, dish, skycard, act, PAPER
from defs._w07_k import _w

L = dict(
    id="PK_Compare_mass_spring", slug="pk-compare-mass-spring", warm_h=30, check_h=46,
    tools=["counters", "cube"],
    grade="PK4",
    title="Compare mass",
    ican="I can find the heavier and the lighter object on a balance scale.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Spring Block 2 · Step 1",
    warm_domains=["Number", "Time"],
    prereq=[
        dict(q=f'Circle the <b>heavy</b> one.{V(opts(one("feather", 100), one("brick", 100), gap=40))}', a="the brick (on the right)", slide="Circle the heavy one."),
        dict(q=f'Circle the <b>big</b> ball.{V(opts(one("ball", 60), one("ball", 120), gap=40))}', a="the big ball (on the right)", slide="Circle the big ball."),
    ],
    intro=dict(
        vocab=[("heavier", "it pulls the scale down"), ("lighter", "it goes up on the scale"), ("balance scale", "a scale with 2 sides")],
        svg=scale("apple", "strawberry", "left", s=100),
        rule="The heavier object is lower. The lighter object is higher.",
        stem="The ___ is heavier than the ___.",
    ),
    ido=[
        dict(prompt="Find the heavier object.", svg=scale("apple", "strawberry", "left", s=110),
             a="the apple. “The apple is heavier than the strawberry.”",
             notes="Put an apple and a strawberry on a real balance scale. ASK: 'Which side went down?' SAY: 'The apple side is lower. "
                   "The apple is heavier.' Gesture: arm down for heavier. All say: 'The apple is heavier than the strawberry.'"),
        dict(prompt="Find the lighter object.", svg=scale("brick", "feather", "left", s=110),
             a="the feather. “The feather is lighter than the brick.”",
             notes="Put a brick and a feather on the scale. ASK: 'Which side is up?' SAY: 'The feather is higher. The feather is lighter.' "
                   "Gesture: arm up for lighter. All say: 'The feather is lighter than the brick.'"),
    ],
    wedo=[
        dict(prompt="Find the heavier object.", svg=scale("button", "teddy", "right", s=100),
             a="the teddy (its side is lower)",
             notes="Children hold a button and a teddy, one in each hand. ASK: 'Which feels heavier?' Then test on the scale. "
                   "Frame: 'The teddy is heavier than the button.'"),
        dict(prompt="Find the lighter object.", svg=scale(["cube"] * 5, "pencil", "left", s=100),
             a="the pencil (its side is higher)",
             notes="Put a tower of 5 cubes and a pencil on the scale. ASK: 'Which is lighter? How do you know?' "
                   "Frame: 'The lighter object is higher on the balance scale.'"),
        dict(prompt="Big or heavy? Test it.", svg=side(caption(one("feather", 150), "big"), caption(one("shell", 70), "small"), gap=60),
             a="the small shell is heavier than the big feather",
             notes="Show a big feather and a small shell (or pebble). ASK: 'Which do you think is heavier?' Children predict. Test on the scale. "
                   "SAY: 'Big is not always heavier.'"),
        dict(prompt="Put 2 apples and 1 apple. Which side is heavier?", svg=scale(["apple", "apple"], "apple", "left", s=90),
             a="the side with 2 apples",
             notes="Put 2 apples on one side and 1 on the other. ASK: 'Which side went down? Why?' "
                   "SAY: '2 apples are heavier than 1 apple.' Try other objects, more than one on each side."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the heavier object.", svg=_w(scale("bucket", "feather", "left", s=90)), a="the bucket (its side is lower)"),
        dict(stars=1, prompt="Circle the lighter object.", svg=_w(scale("teddy", "brick", "right", s=90)), a="the teddy (its side is higher)"),
        dict(stars=2, prompt="Circle the heavier object.", svg=_w(scale("shell", "feather", "left", s=90)), a="the shell (its side is lower)"),
        dict(stars=3, prompt="Draw something heavier than the feather.", svg=_w(stack(one("feather", 80), drawbox(300, 190, write=False), gap=16)),
             a="any heavier object (a book, a bag, a brick)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the heavier object.", svg=_w(scale("brick", "ball", "left", s=110)), work="",
             a="the brick; “It went down. It is lower.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Count the fish.{V(line_of("fish", 4, s=64, gap=18))}', a="4", slide="Count the fish.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>night</b> picture.{V(opts(act("play", s=130), act("bed", True, s=130), gap=30))}', a="the bed at night (on the right)",
         slide="Circle the night picture.", strand="Time", when="last month", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will use a balance scale. We will find the heavier and the lighter object."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 2 · Step 1 · Compare mass"
L["guide_url"] = "https://drive.google.com/file/d/1lrs8dpF8vB_DzNRQd6qiVZMjfHFsF1IN/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A balance scale goes down on the heavier side: “The ___ is heavier / lighter than the ___.” “The heavier object is lower.”</p>
<div class="dnm"><b>Do not miss:</b> big is not always heavier. Test it on the scale.</div>
<h4>Key model</h4><p>A real balance scale; gesture arm down for heavier, arm up for lighter.</p>
<h4>Avoid</h4><p>Grams, kilograms and numbers on a dial: this step is comparing only.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: counting to 4, day and night.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Hold a feather and a brick: “Which is heavy?”</li><li>Point to the big ball.</li></ul>
<div class="dnm"><b>Gate:</b> if “heavy” is not secure, children hold pairs (a book and a feather) and say “heavy” and “light” before the scale.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>heavier</b> = it pulls the scale down</li><li><b>lighter</b> = it goes up on the scale</li><li><b>balance scale</b> = a scale with 2 sides</li></ul>
<h4>Teacher words</h4><ul><li>“Which object is heavier? How do you know?”</li><li>“Which object is lighter?”</li><li>“What happened to the balance scale?”</li></ul>
<h4>Resources</h4><p>A balance scale, classroom objects (fruit, a teddy, a button, cubes, a pencil, a feather, a shell or pebble), a home-made scale (a coat hanger and 2 pots), Who Sank the Boat? (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Apple and strawberry: the apple side goes down: heavier.</li><li>Brick and feather: the feather side goes up: lighter.</li><li>Gesture and say the stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the up side is heavier:</b> “Heavy pulls down. Which side went down?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Hold then test (button and teddy), cubes and a pencil, big feather and small shell, 2 apples and 1 apple.</p>
<h4>Watch for</h4><ul><li><b>Bigger means heavier:</b> “Let's test it. Which side went down?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. A balance scale on the table to try real objects. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: heavier and lighter on the scale. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, oral and point)</h4><ul><li>Child circles the brick: “It went down. It is heavier.”</li><li>If time: a big light object and a small heavy one: “Which is heavier?” The small heavy one.</li></ul>
<h4>Show call</h4><p>“The scale tipped this way. Which object is lighter? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is heavier than the ___.” “The heavier object is lower.”</p><h4>Support</h4><p>Gesture: arm down for heavier, arm up for lighter.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: touch each fish; “Is it dark?”")
for p, g in zip(L["prereq"], [
    _gd(intro="We find the heavy one.", steps=["Look at the feather and the brick.", "Think: which is hard to lift?", "Circle the heavy one."],
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube", "cube"], "label": "Balance: feather and brick"}],
        point="Heavy is hard to lift because it pulls down on your arms.", say="“Which is heavy? How do you know?”", ell="Act it out: lift something heavy with both arms.",
        tier2="Hold a real feather and a real brick.", watch="Circling the feather. Response: “Which is hard to lift? That one pulls down. It is heavy.”",
        stuck="Gate: if “heavy” is not secure, children hold real pairs and say “heavy” and “light”."),
    _gd(intro="We find the big ball.", steps=["Look at both balls.", "Circle the big one."],
        tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "red"}]}],
        point="Big is about size, how much space it takes, not how heavy it is.", say="“Which ball is big? How do you know?”", ell="Show big and small with your hands.",
        tier2="Hold a big and a small ball.", watch="Circling the small ball. Response: “Which takes more space? That one is big.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The heavier side of a balance scale goes down.",
                       ell="Pre-teach 3 words with gestures: heavier (arm down), lighter (arm up), balance scale (arms out like a scale).",
                       student="“The ___ is heavier than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Hold the 2 objects first, then put them on a real scale.")
for p, g in zip(L["ido"], [
    _gd(intro="We find the heavier object.",
        steps=["Put the apple and the strawberry on the scale.", "Look: which side went down?", "Say: “The apple is heavier.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"], "label": "Balance: apple and strawberry"}],
        point="The heavier object pulls its side down, so the lower side is heavier: the apple.", say="“Which side went down? Why did it go down?”", student="“The apple is heavier than the strawberry.”",
        ell="Gesture arm down: heavier.", tier2="Hold one in each hand first.",
        watch="Pointing to the up side. Response: “Heavy pulls down, like your hand when you hold it. Which side is down?”"),
    _gd(intro="We find the lighter object.",
        steps=["Put the brick and the feather on the scale.", "Look: which side is up?", "Say: “The feather is lighter.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["leaf"], "label": "Balance: brick and feather"}],
        point="The lighter object does not pull as much, so its side stays up: the feather.", say="“Which side is up? Why is it up?”", student="“The feather is lighter than the brick.”",
        ell="Gesture arm up: lighter.", tier2="Use a real scale.",
        watch="Mixing heavier and lighter. Response: “Hold them. The brick pulls down: heavier. The feather stays up: lighter.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We hold, then test.",
        steps=["Hold the button and the teddy.", "Say which feels heavier.", "Test on the scale.", "Say the stem."],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["teddy"], "label": "Balance: button and teddy"}],
        point="Feel it, then check on the scale. The heavier one pulls your hand down and pulls its side down.", say="“Which feels heavier? Does the scale agree? How do you know?”", student="“The teddy is heavier than the button.”",
        ell="Frame: “The ___ is heavier.”", tier2="Use 2 very different objects.",
        watch="Guessing without holding. Response: “Hold one in each hand first. Which hand goes down?”"),
    _gd(intro="We find the lighter object.",
        steps=["Look at the scale.", "Find the side that is up.", "Say: “The pencil is lighter.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube", "cube", "cube"], "right": ["leaf"], "label": "Balance: 5 cubes and pencil"}],
        point="The higher side is lighter: the pencil does not pull its side down.", say="“How do you know?”", student="“The lighter object is higher.”",
        ell="Frame: “The lighter object is ___.”", tier2="Point to the up side.",
        watch="Choosing the cubes because they are tall. Response: “Tall is not heavy. Which side went up?”"),
    _gd(intro="We test a big feather and a small shell.",
        steps=["Guess: which is heavier?", "Put both on the scale.", "Look: the shell side goes down.", "Say: “Big is not always heavier.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube"], "label": "Balance: big feather and small shell"}],
        point="Big is not always heavier. The small shell pulls its side down, so it is heavier than the big feather.", say="“Which do you think is heavier? Let's test. Were you right? How do you know?”", student="“The shell is heavier.”",
        ell="Frame: “I think the ___ is heavier because ___.”", tier2="Hold both before testing.",
        watch="Saying the big feather is heavier. Response: “Big is size. Let's test it on the scale.”"),
    _gd(intro="We put more than 1 object on a side.",
        steps=["Put 2 apples on one side.", "Put 1 apple on the other side.", "Look: which side went down?"],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple", "apple"], "right": ["apple"], "label": "Balance: 2 apples and 1 apple"}],
        point="More of the same object is heavier: 2 apples pull down more than 1 apple.", say="“Why did it go down? How many apples on each side?”", student="“2 apples are heavier than 1 apple.”",
        ell="Frame: “___ are heavier than ___.”", tier2="Use real apples.",
        watch="Thinking both sides are the same. Response: “Count the apples on each side. 2 is more than 1, so it pulls down more.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the heavier object.",
        steps=["Find the side that is down.", "Circle that object."],
        tools=[{"k": "scale", "mode": "balance", "left": ["apple", "apple", "apple"], "right": ["leaf"], "label": "Balance: bucket and feather"}],
        point="The bucket's side is lower, so the bucket is heavier.", ell="Frame: “The bucket is heavier.”", tier2="Show the gesture: arm down.",
        tell="“The heavier one pulls its side down.”", watch="Circling the feather. Response: “Which side is down? The heavier one pulls its side down.”"),
    _gd(intro="In this problem we find the lighter object.",
        steps=["Find the side that is up.", "Circle that object."],
        tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube", "cube", "cube"], "label": "Balance: teddy and brick"}],
        point="The teddy's side is higher, so the teddy is lighter.", ell="Frame: “The teddy is lighter.”", tier2="Show the gesture: arm up.",
        tell="“The lighter one stays up.”", watch="Circling the brick. Response: “We want lighter. Which side stays up?”"),
    _gd(intro="In this problem we look at the scale to find the heavier object.",
        steps=["Look at the scale.", "Find the side that is down.", "Circle that object."],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["leaf"], "label": "Balance: shell and feather"}],
        point="★★ Look at the scale, not the size: the shell's side is down, so it is heavier.", ell="Frame: “The shell is heavier than the feather.”", tier2="Test a real feather and shell.",
        tell="“Look at the scale.”", watch="Circling the feather because it is big. Response: “It is big. Which side went down?”"),
    _gd(intro="In this problem we draw something heavier.",
        steps=["Think of something heavy.", "Draw it.", "Say: “The ___ is heavier than the feather.”"],
        tools=[{"k": "scale", "mode": "balance", "left": [], "right": ["leaf"], "label": "Balance: something heavier than a feather"}],
        point="★★★ Name something heavier than a feather: it is harder to lift.", ell="Frame: “The ___ is heavier.”", tier2="Give a choice: a book or a leaf.",
        tell="“Think: is it hard to lift?”", watch="Drawing a leaf. Response: “Hold a leaf and a feather. Is the leaf much harder to lift?”",
        reveals="Knows which everyday objects are heavier."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find the heavier object.",
        steps=["Look at the scale.", "Circle the heavier object.", "Say how you know: “It went down.”"],
        tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["ball"], "label": "Balance: brick and ball"}],
        point="Link the lower side to heavier: the heavier object pulls its side down.", reveals="Circles the brick and says it went down.",
        ell="Frame: “The ___ is heavier. It went down.”", tier2="Use a real scale.",
        watch="Circling the higher side. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], w.zero(when="last week"), _E[1], w.shape_pick("triangle", ["circle", "triangle", "square"], "triangle", when="last term")])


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
C4 = ["cube"] * 4
DOWN = lambda a, b: _S([f"Put the {a} and the {b} on a balance scale.", "Watch which side goes down."], ["Point to the low side.", "Draw an arrow down on that side."],
                       f"“The {a} side is lower. The {a} is heavier.”", None)
UP = lambda a, b: _S([f"Put the {a} and the {b} on a balance scale.", "Watch which side goes up."], ["Point to the high side.", "Draw an arrow up on that side."],
                     f"“The {a} side is higher. The {a} is lighter.”", None)


def _t(sup, tools):
    sup["tools"] = tools
    return sup


_add26(L, {
    "prereq": [
        (None, _S(["Hold a feather in one hand and a brick in the other.", "Which pulls your hand down? The brick."], ["Draw 2 hands.", "Draw the hand with the brick lower."],
                  "“The brick is hard to lift. It is heavy.”", [BAL(["leaf"], C4, "feather and brick")])),
        (None, _S(["Hold a big ball and a small ball side by side.", "Which takes up more space?"], ["Draw around both balls.", "Point to the bigger drawing."],
                  "“The big ball takes up more space.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "red"}]}])),
    ],
    "ido": [
        (None, _t(DOWN("apple", "strawberry"), [BAL(["apple"], ["cube"], "apple and strawberry")])),
        (None, _t(UP("feather", "brick"), [BAL(C4, ["leaf"], "brick and feather")])),
    ],
    "wedo": [
        (None, _S(["Hold a button and a teddy, one in each hand.", "Then put them on a balance scale: the teddy side goes down."], ["Draw 2 hands.", "Draw the hand with the teddy lower."],
                  "“The teddy pulls down more. The teddy is heavier than the button.”", [BAL(["cube"], ["teddy"], "button and teddy")])),
        (None, _t(UP("pencil", "tower of 5 cubes"), [BAL(["cube"] * 5, ["leaf"], "5 cubes and pencil")])),
        (None, _S(["Guess: big feather or small shell?", "Put both on a balance scale.", "The shell side goes down."], ["Draw the scale.", "Draw the small shell on the low side."],
                  "“Big is not always heavier. The small shell is heavier.”", [BAL(["leaf"], ["cube", "cube"], "big feather and small shell")])),
        (None, _S(["Put 2 apples on one side, 1 apple on the other.", "Count each side: 2 and 1.", "The 2 apples side goes down."], ["Draw 2 apples low and 1 apple high.", "Circle the low side."],
                  "“2 apples pull down more than 1 apple.”", [BAL(["apple", "apple"], ["apple"], "2 apples and 1 apple"), {"k": "compare", "a": 2, "b": 1}])),
    ],
    "youdo": [
        (None, _t(DOWN("bucket", "feather"), [BAL(["apple"] * 3, ["leaf"], "bucket and feather")])),
        (None, _t(UP("teddy", "brick"), [BAL(["teddy"], ["cube"] * 5, "teddy and brick")])),
        (None, _t(DOWN("shell", "feather"), [BAL(["cube", "cube"], ["leaf"], "shell and feather")])),
        (None, _S(["Put a feather on one side of a balance scale.", "Put something on the other side: a book. It goes down."], ["Draw the thing you tested.", "Say: “The ___ is heavier than the feather.”"],
                  "“Heavier things pull the scale down.”", [BAL([], ["leaf"], "something heavier than a feather")])),
    ],
    "exit": [
        (None, _t(DOWN("brick", "ball"), [BAL(C4, ["ball"], "brick and ball")])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fish.", steps=["Touch each fish.", "Count: 1, 2, 3, 4.", "Say 4."],
          point="One number for each fish. The last number is how many: 4.", ell="Frame: “There are 4 fish.”", tier2="Put a counter on each fish.",
          watch="Counting a fish twice. Response: “Touch each fish once.”", tools=[{"k": "objects", "kind": "fish", "n": 4, "color": "orange"}],
          support=_S(["Put a counter on each fish.", "Move each one as you count: 1, 2, 3, 4."], ["Draw 4 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 4.”", [{"k": "counters", "n": 4, "color": "red"}, {"k": "fingers", "n": 4}])),
    _gd26(intro="In this box we find the plate with 0.", steps=["Look at both plates.", "Find the plate with nothing on it.", "Circle it."],
          point="0 means none: nothing is there.", ell="Frame: “This plate has 0.”", tier2="Show a real empty plate.",
          watch="Circling the plate with cookies. Response: “Which plate has nothing on it?”", tools=[{"k": "tenframe", "count": 0, "frames": 1}],
          support=_S(["Put 2 counters on one plate and none on the other.", "Take the 2 away: now it is 0 too."], ["Draw an empty plate.", "Write 0 under it."],
                     "“Nothing there: 0.”", [{"k": "tenframe", "count": 0, "frames": 1}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 0}])),
    _gd26(intro="In this box we find the night picture.", steps=["Look at both pictures.", "Find the dark sky.", "Circle the bed at night."],
          point="At night it is dark and we go to bed. In the day it is light and we play.", ell="Frame: “It is night. It is dark.”", tier2="Ask: “Is it dark? Do we sleep?”",
          watch="Circling the play picture. Response: “Is it dark? When do we go to bed?”", tools=[{"k": "clock", "time": "8:00", "digital": False}],
          support=_S(["Turn off the lights and close the blinds.", "Say: “Night. Time for bed.”"], ["Draw a moon for night.", "Draw a sun for day."],
                     "“Dark sky and bed: night.”", [{"k": "clock", "time": "8:00", "digital": False}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 corners.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
          support=_S(["Hold a circle, a triangle and a square tile.", "Touch each corner and count."], ["Draw a triangle.", "Dot its 3 corners."],
                     "“3 corners, 3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["vertices"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_B = lambda l, r, lab: dict(b.BAL(l, r), label=lab)
_BC = lambda thing, n: dict(b.BAL([thing], ["cube"] * n), label=f"Balance: how many cubes balance the {thing}?")
_S = lambda l, r, lab: (_B(l, r, lab), _B(l, r, lab))
_C4, _C5 = ["cube"] * 4, ["cube"] * 5
set_best(L, {
    "warm": [
        [b.CM(4, "fish", "line"), b.OB("fish", 4, "orange"), b.FG(4)],
        [b.FV(0), b.NT(0, 5, marker=0), b.FG(0)],
        [b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00", "digital": False}],
        [b.S2("circle", "triangle", "square", show=["vertices"], hide=True), b.PB(["triangle"])],
    ],
    "prereq": [
        [_B(["leaf"], _C4, "Balance: feather and brick"), b.SORT(["feather", "brick"], ["heavy", "light"], answers=["light", "heavy"])],
        [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "red"}]}, b.UM(("small ball", 3, "red"), ("big ball", 6, "red"), mode="height")],
    ],
    "ido": [
        [_B(["apple"], ["cube"], "Balance: apple and strawberry"), _BC("apple", 3)],
        [_B(_C4, ["leaf"], "Balance: brick and feather"), _BC("leaf", 1)],
    ],
    "wedo": [
        [_B(["cube"], ["teddy"], "Balance: button and teddy"), _BC("teddy", 4)],
        [_B(_C5, ["leaf"], "Balance: 5 cubes and pencil"), b.CT(5)],
        [_B(["leaf"], ["cube", "cube"], "Balance: big feather and small shell"), b.UM(("big feather", 7, "blue"), ("small shell", 2, "red"), mode="height")],
        [_B(["apple", "apple"], ["apple"], "Balance: 2 apples and 1 apple"), b.CMP(2, 1), b.EB("2", "1", show="cubes")],
    ],
    "youdo": [
        [_B(["apple", "apple", "apple"], ["leaf"], "Balance: bucket and feather"), _BC("leaf", 1)],
        [_B(["teddy"], _C5, "Balance: teddy and brick"), _BC("teddy", 3)],
        [_B(["cube", "cube"], ["leaf"], "Balance: shell and feather"), _BC("leaf", 1)],
        [_B([], ["leaf"], "Balance: something heavier than a feather"), b.SORT(["book", "bag", "brick", "leaf"], ["heavier than the feather", "not heavier"], answers=["heavier than the feather", "heavier than the feather", "heavier than the feather", "not heavier"])],
    ],
    "exit": [
        [_B(_C4, ["ball"], "Balance: brick and ball"), _BC("ball", 2)],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(4, color="red"), b.FG(4)), (b.FV(0), b.NT(0, 5, marker=0)), (b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00", "digital": False}),
             (b.PB(["triangle", "square"]), b.S2("circle", "triangle", "square", show=["vertices"]))],
    "prereq": [_S(["leaf"], _C4, "Balance: feather and brick"),
               ({"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "red"}]}, b.UM(("small ball", 3, "red"), ("big ball", 6, "red"), mode="height"))],
    "ido": [_S(["apple"], ["cube"], "Balance: apple and strawberry"), _S(_C4, ["leaf"], "Balance: brick and feather")],
    "wedo": [_S(["cube"], ["teddy"], "Balance: button and teddy"), _S(_C5, ["leaf"], "Balance: 5 cubes and pencil"), _S(["leaf"], ["cube", "cube"], "Balance: big feather and small shell"),
             (_B(["apple", "apple"], ["apple"], "Balance: 2 apples and 1 apple"), b.CMP(2, 1))],
    "youdo": [_S(["apple", "apple", "apple"], ["leaf"], "Balance: bucket and feather"), _S(["teddy"], _C5, "Balance: teddy and brick"),
              _S(["cube", "cube"], ["leaf"], "Balance: shell and feather"), _S(_C4, ["leaf"], "Balance: book and feather")],
    "exit": [_S(_C4, ["ball"], "Balance: brick and ball")],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'fish', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the plate with 0.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty plate (on the right)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='point', prompt='Point to the night picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the bed at night (on the right)', tool={'k': 'clock', 'time': '8:00', 'digital': False}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['vertices'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the heavy one.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the brick (on the right)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube', 'cube'], 'label': 'Balance: feather and brick'}),
        dict(mode='point', prompt='Point to the big ball.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big ball (on the right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the apple. “The apple is heavier than the strawberry.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube'], 'label': 'Balance: apple and strawberry'}),
        dict(mode='point', prompt='Point to the lighter object.', correct_when='Points to the feather. “The feather is lighter than the brick.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube', 'cube'], 'right': ['leaf'], 'label': 'Balance: brick and feather'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the teddy (its side is lower)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['teddy'], 'label': 'Balance: button and teddy'}),
        dict(mode='point', prompt='Point to the lighter object.', correct_when='Points to the pencil (its side is higher)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube', 'cube', 'cube'], 'right': ['leaf'], 'label': 'Balance: 5 cubes and pencil'}),
        dict(mode='point', prompt='Point to show your answer.', choices=['big', 'heavy'], answer='big', correct_when='Points to the small shell is heavier than the big feather', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube'], 'label': 'Balance: big feather and small shell'}),
        dict(mode='point', prompt='Point to the side that is heavier.', correct_when='Points to the side with 2 apples', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple'], 'right': ['apple'], 'label': 'Balance: 2 apples and 1 apple'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the bucket (its side is lower)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple', 'apple'], 'right': ['leaf'], 'label': 'Balance: bucket and feather'}),
        dict(mode='point', prompt='Point to the lighter object.', correct_when='Points to the teddy (its side is higher)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube'], 'label': 'Balance: teddy and brick'}),
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the shell (its side is lower)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube'], 'right': ['leaf'], 'label': 'Balance: shell and feather'}),
        dict(mode='build', prompt='Use real objects to show something heavier than the feather.', correct_when='Builds it: any heavier object (a book, a bag, a brick)', tool={'k': 'scale', 'mode': 'balance', 'left': [], 'right': ['leaf'], 'label': 'Balance: something heavier than a feather'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the heavier object.', correct_when='Points to the brick; “It went down. It is lower.”', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube', 'cube'], 'right': ['ball'], 'label': 'Balance: brick and ball'}),
    ],
})
