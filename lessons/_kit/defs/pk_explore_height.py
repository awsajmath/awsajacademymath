"""PK4 · Explore height (Spring Block 4, Step 3).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 3: the teaching slides (which flower is tall / short;
which tower is tall / short; two children build towers with crates, one shorter, one taller; two towers of boxes the same
height; build a tower the same height, shorter and taller), the step page (key questions, sentence stems, adult-led ideas:
junk-model beanstalks, draw around each other, partner towers, how tall before it falls) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, heights, balance, domino, side, stack, lengths, frame, RED, BLU, GRN, YEL, PNK, PUR, ORG, LBLU, _w)

_TCOL = {"Ali": "blue", "Mariam": "red", "tree 1": "green", "tree 2": "green", "my tower": "green", "your tower": "blue"}
# qw7: the towers open in "Measure with units" (cube towers, ends lined up; "Which is taller?" tap-to-show), not a bar model
TOWERS = lambda *ns, mode="height": {"k": "unitmeasure", "mode": mode, "unit": "cubes",
                                     "items": [{"name": l, "len": 1 if v == "?" else v, "color": _TCOL.get(l, l)} for l, v in ns]}

L = dict(
    id="PK_Explore_height", warm_h=30, check_h=46,
    tools=["cube", "barmodel", "counters"],
    grade="PK4",
    title="Explore height",
    ican="I can find what is tall and what is short.",
    ccss="K.MD.A.1",
    wrm="WRM Reception · Spring Block 4 · Step 3",
    student_intro="In this lesson we will find tall and short.",
    warm_domains=["Mass", "Doubles"],
    warm4=[
        dict(q=f'<p>Circle the <b>heavier</b> one.</p>{V(balance("feather", "brick", heavy="right"))}',
             a="the brick (its side is down)", slide="Circle the heavier one.", strand="Mass", when="last term"),
        dict(q=f'<p>Circle the <b>double</b>.</p>{V(side(domino(3, 4, s=58), domino(3, 3, s=58), domino(2, 5, s=58), gap=16))}',
             a="the middle domino (3 and 3)", slide="Circle the double.", strand="Doubles", when="last month"),
    ],
    prereq=[
        dict(q=f'<p>Circle the <b>short</b> pencil.</p>{V(lengths([("pencil", 340, BLU, 0), ("pencil", 160, RED, 0)], start=False))}',
             a="the red pencil (bottom)", slide="Circle the short pencil."),
        dict(q=f'<p>Circle the <b>top</b> of the tower.</p>{V(heights([("tower", 5, GRN)], gap=0))}',
             a="the top cube", slide="Circle the top of the tower."),
    ],
    intro=dict(
        vocab=[("tall", "reaches up high"), ("short", "does not reach up high"), ("height", "how tall something is")],
        svg=heights([("tower", 6, YEL), ("tower", 2, GRN)], gap=80, labels=["tall", "short"]),
        rule="Look from the bottom to the top. Tall things reach up high.",
        stem="The ___ is tall. The ___ is short.",
    ),
    ido=[
        dict(prompt="Find the tall flower.", svg=heights([("sunflower", 260, YEL), ("sunflower", 110, PNK)], gap=90),
             a="the yellow flower. “The yellow flower is tall.”",
             notes="SAY: 'Both flowers stand on the ground.' Run a finger from the bottom to the top of each. "
                   "'This flower reaches up high. The yellow flower is tall.' Children stretch up tall. All say it."),
        dict(prompt="Find the short tower.", svg=heights([("tower", 6, ORG), ("tower", 2, PUR)], gap=90),
             a="the purple tower. “The purple tower is short.”",
             notes="Build two real towers. SAY: 'Look from the bottom to the top.' Point to the top of each. "
                   "'This tower does not reach up high. The purple tower is short.' Children crouch down small: 'short'."),
    ],
    wedo=[
        dict(prompt="Find the tall tower.", svg=heights([("tower", 3, GRN), ("tower", 7, YEL)], gap=90),
             a="the yellow tower. “The yellow tower is tall.”",
             notes="ASK: 'Which tower reaches up high?' A child points to the top of the yellow tower. All say: 'The yellow tower is tall.' "
                   "ASK: 'And the green tower?' (short)"),
        dict(prompt="Find the taller tower.",
             svg=heights([("kid", 190, BLU, {"style": "short"}), ("tower", 6, LBLU), ("tower", 3, RED), ("kid", 180, PNK, {"skirt": True, "style": "scarf", "hair": PUR})], gap=26),
             a="Ali's tower. “Ali's tower is taller than Mariam's tower.”",
             notes="SAY: 'Ali built this tower. Mariam built this tower.' ASK: 'Whose tower reaches up higher?' "
                   "A child points. All say: 'Ali's tower is taller.' ASK: 'So Mariam's tower is ...?' (shorter)"),
        dict(prompt="Compare the 2 towers.", svg=heights([("tower", 4, ORG), ("tower", 4, BLU)], gap=90),
             a="Both towers are the same height.",
             notes="Hold a ruler or book flat across the tops of two real towers. ASK: 'What do you notice?' "
                   "SAY: 'The tops are level. Both towers are the same height.' Children hold two hands level."),
        dict(prompt="Show a tower taller than my tower.", svg=heights([("tower", 3, GRN), ("gap", 220, None)], gap=60),
             a="any tower of 4 or more cubes",
             notes="Build a tower of 3. ASK: 'Who can build a tower taller than mine?' A child builds next to it. "
                   "Check: 'Does it reach up higher?' Then: 'Who can build one the same height? A shorter one?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the tall tree.", svg=_w(heights([("tree", 250, GRN), ("tree", 110, "#6cbf5a")], gap=90)),
             a="the big tree (left)"),
        dict(stars=1, prompt="Circle the short bottle.", svg=_w(heights([("bottle", 110, LBLU), ("bottle", 230, GRN)], gap=100)),
             a="the blue bottle (left)"),
        dict(stars=2, prompt="Circle the 2 towers that are the same height.", svg=_w(heights([("tower", 5, RED), ("tower", 2, BLU), ("tower", 5, YEL)], gap=70)),
             a="the red tower and the yellow tower"),
        dict(stars=3, prompt="Draw a tower that is taller than this tower.", svg=_w(heights([("tower", 3, PUR), ("gap", 260, None)], gap=60)),
             a="a tower drawn that reaches higher than the purple tower"),
    ],
    exit=[
        dict(wide=True, prompt="1. Show the tall tower. 2. Show the short tower.", svg=heights([("tower", 5, GRN), ("tower", 1, YEL)], gap=110), work="",
             a="tall: green tower; short: yellow tower. “The green tower is tall.” Then builds a tower taller than the teacher's."),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 4 · Step 3 · Explore height"
L["guide_url"] = "https://drive.google.com/file/d/1LevEPIExhyBgEgzu-25uf1rtKXTr4tU9/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Height is how tall something is: look from the bottom to the top and say “tall” or “short”.</p>
<div class="dnm"><b>Do not miss:</b> things stand on the same ground; we look from the bottom to the top.</div>
<h4>Key model</h4><p>Two real towers of cubes on one table, a tall one and a short one.</p>
<h4>Avoid</h4><p>“Big” and “small” for tall and short. Rulers and numbers of centimeters.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: mass, doubles.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the short pencil (long and short).</li><li>Circle the top of a tower.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say long and short, revisit Compare length with two ribbons on a start line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tall</b> = reaches up high</li><li><b>short</b> = does not reach up high</li><li><b>height</b> = how tall something is</li></ul>
<h4>Teacher words</h4><ul><li>“Which is tall? Which is short?”</li><li>“Look from the bottom to the top.”</li><li>“Who can build a taller tower?”</li></ul>
<h4>Routine</h4><p>Stand both on the ground, run a finger bottom to top, say “tall” or “short”.</p>
<h4>Resources</h4><p>Multilink cubes or bricks, boxes or crates, tubes and junk modeling for beanstalks, large paper to draw around each other.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Two flowers: the yellow one reaches up high, so it is tall.</li><li>Two towers: the purple one does not reach up high, so it is short.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “big”:</b> “It reaches up high. It is tall.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Tall tower, Ali and Mariam's towers (taller, shorter), two towers the same height, then build a tower taller than mine.</p>
<h4>Watch for</h4><ul><li><b>Looks at width:</b> “Look up. Which reaches higher?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Cubes on the tables to build each picture. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: tall and short. Leave same height (★★) and drawing a taller tower (★★★) until tall and short are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child points to the tall tower and the short tower: “The green tower is tall.”</li><li>Child builds a tower taller than the teacher's.</li></ul>
<h4>Show call</h4><p>Hold up a long ribbon lying down and the same ribbon standing up. “Is it tall now?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is tall.” “The ___ is short.” “I have a tall ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 4 Step 3 slides and adult-led ideas (beanstalks, draw around each other, partner towers), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at heavy and light, and doubles.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Hold a real brick and a feather. Count both sides of each domino.")
for p, g in zip(L["prereq"], [
    _gd(intro="Which pencil is short?",
        steps=["Look at both pencils.", "Find the one that does not go as far.", "Circle the short pencil."],
        tools=[TOWERS(("blue", 8), ("red", 4), mode="length")],
        point="Short does not go far from end to end. Long goes a long way.", say="“Which pencil is short? How do you know?”", ell="Gesture: hands close together for short.",
        tier2="Two real pencils, one very short.", watch="Circling the long one. Response: “Run your finger along each. Short does not go far. Which one?”"),
    _gd(intro="Every tower has a bottom and a top.",
        steps=["Put a finger on the bottom cube.", "Move up to the top cube.", "Circle the top."],
        tools=[TOWERS(("green", 5))],
        point="Height goes from the bottom to the top. The top is the highest cube.", say="“Show me the bottom. Show me the top. Which is higher?”", ell="Point and say: “bottom ... top.”",
        tier2="Build the tower with real cubes and touch each one going up.",
        watch="Circling the bottom. Response: “The bottom is on the table. The top is the highest cube.”",
        stuck="Gate: if a child mixes up top and bottom, stand and touch feet (bottom) and head (top)."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find tall and short.",
                       point="Look from the bottom to the top: tall reaches up high, short does not.",
                       ell="Pre-teach 3 words: tall (stretch up), short (crouch down), height (hand moves up from the floor).",
                       student="“The ___ is tall.” “The ___ is short.” Rehearse: choral, partner, on your own.",
                       tier2="Two real towers, very different heights, on one table.")
for p, g in zip(L["ido"], [
    _gd(intro="Two flowers stand on the ground. Which is tall?",
        steps=["Point to the ground.", "Run a finger from the bottom to the top.", "Find the one that reaches up high.", "Say: “The yellow flower is tall.”"],
        tools=[TOWERS(("yellow", 9), ("pink", 4))],
        point="Tall reaches up high: the yellow flower's top is high up.", say="“This flower reaches up high. So it is ...? Tall.”", student="“The yellow flower is tall.”",
        ell="Stretch up: “tall”.", tier2="Real flowers or paper strips standing in a pot.",
        watch="Saying “big flower”. Response: “Big can mean wide. It reaches up high. It is tall.”"),
    _gd(intro="Two towers. Which is short?",
        steps=["Look from the bottom to the top.", "Find the one that does not reach up high.", "Say: “The purple tower is short.”"],
        tools=[TOWERS(("orange", 6), ("purple", 2))],
        point="Short does not reach up high: the purple tower's top is low.", say="“This tower does not reach up high. So it is ...? Short.”", student="“The purple tower is short.”",
        ell="Crouch down: “short”.", tier2="Build both towers with real cubes.",
        watch="Saying “small”. Response: “It does not reach up high. For height we say short.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Which tower is tall?",
        steps=["Look from the bottom to the top.", "Point to the top of each tower.", "Say: “The yellow tower is tall.”"],
        tools=[TOWERS(("green", 3), ("yellow", 7))],
        point="The tall tower reaches up high; the other does not, so it is short.", say="“Which reaches up high? How do you know?”", student="“The yellow tower is tall.”",
        ell="Frame: “The ___ tower is tall.”", tier2="Forced choice: point to one of two real towers.",
        watch="Pointing at the wider tower. Response: “Wide is not tall. Look up. Which reaches higher?”"),
    _gd(intro="Ali and Mariam built towers.",
        steps=["Find Ali's tower and Mariam's tower.", "Look at the tops.", "Say: “Ali's tower is taller.”", "Say: “Mariam's tower is shorter.”"],
        tools=[TOWERS(("Ali", 6), ("Mariam", 3))],
        point="Taller and shorter compare two towers: the one that reaches higher is taller.", say="“Whose tower reaches up higher? So whose is taller? Whose is shorter?”", student="“Ali's tower is taller than Mariam's tower.”",
        ell="Point to each child, then each tower.", tier2="Two children build real towers side by side.",
        watch="Comparing the children, not the towers. Response: “Look at the towers' tops, not the children.”"),
    _gd(intro="Look at the tops of these two towers.",
        steps=["Lay a book across the tops.", "The book is level.", "Say: “Both towers are the same height.”"],
        tools=[TOWERS(("orange", 4), ("blue", 4))],
        point="Same height: the tops are level, so neither reaches higher.", say="“What do you notice? How do you know they are the same?”", student="“They are the same height.”",
        ell="Two hands level: “same”.", tier2="Stand the two real towers next to each other.",
        watch="Saying one is taller because of color. Response: “Color does not change height. Look at the tops. Level.”"),
    _gd(intro="My tower has 3 cubes. Build a taller one.",
        steps=["Look at my tower.", "Build next to it.", "Keep going past the top.", "Say: “My tower is taller.”"],
        tools=[TOWERS(("my tower", 3), ("your tower", "?"))],
        point="A taller tower reaches up higher. Stand it next to mine on the same table to see.", say="“Does it reach up higher? How do you know?”", student="“My tower is taller.”",
        ell="Frame: “My tower is taller.”", tier2="Build right next to the teacher's tower so the tops are easy to see.",
        watch="Building far away. Response: “Stand it next to mine, on the same table, to see the tops.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Two trees. Which is tall?",
        steps=["Look from the bottom to the top.", "Find the tree that reaches up high.", "Circle it."],
        tools=[TOWERS(("tree 1", 9), ("tree 2", 4))],
        point="The tall tree reaches up high.", ell="Frame: “This tree is tall.”", tier2="Two real towers to match the trees.",
        tell="“Tall reaches up high.”", watch="Circling the short tree. Response: “Look at the tops. Which one reaches up high?”"),
    _gd(intro="Two bottles. Which is short?",
        steps=["Look from the bottom to the top.", "Find the bottle that does not reach up high.", "Circle it."],
        tools=[TOWERS(("blue", 4), ("green", 8))],
        point="The short bottle does not reach up high.", ell="Frame: “This bottle is short.”", tier2="Two real bottles of different heights.",
        tell="“Short does not reach up high.”", watch="Circling the tall bottle. Response: “Look at the tops. Which one is lower?”"),
    _gd(intro="Three towers. Two are the same height.",
        steps=["Look at the tops.", "Find two tops that are level.", "Circle those two towers."],
        tools=[TOWERS(("red", 5), ("blue", 2), ("yellow", 5))],
        point="★★ Two towers are the same height when the tops are level.", ell="Frame: “These are the same height.”", tier2="Cover the blue tower; look at the other two.",
        tell="“Same height: the tops are level.”", watch="Circling two that are next to each other. Response: “Next to is not the same. Are the tops level?”"),
    _gd(intro="Draw a tower taller than the purple tower.",
        steps=["Start on the ground.", "Draw up past the top of the purple tower.", "Say: “My tower is taller.”"],
        tools=[TOWERS(("purple", 3), ("my tower", "?"))],
        point="★★★ A taller tower starts on the ground and reaches higher.", ell="Frame: “My tower is taller.”", tier2="Build it with real cubes first.",
        tell="“Start on the ground. Go higher.”", watch="Starting the tower in the air. Response: “Towers stand on the ground, so we can compare the tops.”",
        reveals="Can make a height taller than a given one. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Point to the tall tower and the short tower.",
        steps=["Look from the bottom to the top.", "Point to the tall tower.", "Point to the short tower.", "Say: “The green tower is tall.”"],
        tools=[TOWERS(("green", 5), ("yellow", 1))],
        point="Use tall and short; build a taller tower and say why it is taller.", reveals="Says tall and short correctly and builds a taller tower. Note who says big or small.",
        ell="Frame: “The ___ tower is tall.”", tier2="Allow real towers to touch.",
        watch="Saying big or small. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], w.count("apple", 7, [6, 7, 8], when="last month"), _E[1]])

# ---- qw7 b15 (26 Nov additions): pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sup26(L, cards):
    """cards: {section: [support or (tools, support), ...]}; puts tools first in a note that has none and adds the
    support card at the end of each problem's note."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            tools, sup = c if isinstance(c, tuple) else (None, c)
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


def _tall(a, b, what, word="tall"):
    """support card: compare 2 things standing on the same line (a is the answer)."""
    return _S([f"Stand 2 real {what} on the table, bottoms on the same line.", "Put a hand flat on top of each one.", f"The hand that is higher is on the {word} one." if word == "tall" else f"The hand that is lower is on the {word} one."],
              ["Run a finger from the bottom to the top of each.", "Draw a line across the top of each one.", "Circle the one that reaches up highest." if word == "tall" else "Circle the one that does not reach up high."],
              f"“Bottoms level. Look at the tops. The {a} {'reaches up high' if word == 'tall' else 'does not reach up high'}.”", [TOWERS(*b)])


_sup26(L, {
    "prereq": [
        _S(["Lay a long and a short pencil side by side, ends together.", "Look at the other end: the red one stops first."], ["Draw a line at the left end of both pencils.", "Point to the one that ends first: short."],
           "“Ends together. The red pencil stops first, so it is short.”", [TOWERS(("blue", 8), ("red", 4), mode="length")]),
        _S(["Build a tower of 5 cubes.", "Touch the bottom cube, then go up 1 cube at a time.", "The last cube is the top."], ["Put a finger on the bottom.", "Move up to the cube with nothing above it."],
           "“Nothing is above the top cube.”", [TOWERS(("green", 5))]),
    ],
    "ido": [
        _tall("yellow flower", (("yellow", 9), ("pink", 4)), "flowers (or sticks)"),
        _tall("purple tower", (("orange", 6), ("purple", 2)), "cube towers", "short"),
    ],
    "wedo": [
        _tall("yellow tower", (("green", 3), ("yellow", 7)), "cube towers"),
        _S(["Build a tower of 6 cubes for Ali and 3 cubes for Mariam.", "Stand them side by side on the table.", "Ali's tower reaches up higher."], ["Draw a line across the top of each tower.", "Circle the tower with the higher line."],
           "“Ali's tower reaches up higher, so it is taller.”", [TOWERS(("Ali", 6), ("Mariam", 3))]),
        _S(["Build 2 towers of 4 cubes.", "Lay a book flat across both tops.", "The book is level: the same height."], ["Draw a line across both tops.", "One straight line: the same height."],
           "“The tops are level, so they are the same height.”", [TOWERS(("orange", 4), ("blue", 4))]),
        _S(["Build my tower of 3 cubes.", "Build your tower next to it, 1 cube at a time.", "Stop when it reaches higher than mine."], ["Draw a line at the top of my tower.", "Draw your tower so it goes past the line."],
           "“Taller means it reaches up higher than my tower.”", [TOWERS(("my tower", 3), ("your tower", "?"))]),
    ],
    "youdo": [
        _tall("big tree", (("tree 1", 9), ("tree 2", 4)), "sticks (the trees)"),
        _tall("blue bottle", (("blue", 4), ("green", 8)), "bottles", "short"),
        _S(["Build towers of 5, 2 and 5 cubes.", "Lay a book across the tops.", "It is level on the red and the yellow tower."], ["Draw a line across the top of the red tower.", "Find the tower that also reaches the line: yellow."],
           "“The red and yellow tops are level: the same height.”", [TOWERS(("red", 5), ("blue", 2), ("yellow", 5))]),
        _S(["Build a tower of 3 cubes.", "Build a tower next to it with more cubes, until it goes past the top."], ["Draw a line at the top of the purple tower.", "Draw your tower from the bottom past the line."],
           "“Taller reaches up higher than the purple tower.”", [TOWERS(("purple", 3), ("my tower", "?"))]),
    ],
    "exit": [
        _S(["Build towers of 5 and 1 cubes, side by side.", "Put a hand on top of each: high hand, tall; low hand, short."], ["Draw a line across the top of each tower.", "Point to the high line: tall. The low line: short."],
           "“The green tower reaches up high: tall. The yellow tower is short.”", [TOWERS(("green", 5), ("yellow", 1))]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 5}],
          support=_S(["Put a counter on each of the 5 dots.", "Move each one off as you count."], ["Draw the 5 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 5.”", [{"k": "dotcards", "n": 5}, {"k": "counters", "n": 5, "color": "red"}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for heavier.", tier2="Hold a feather in one hand and a brick in the other.",
          watch="Circling the feather, the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a feather and a brick on a real balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we count the apples and circle the number.", steps=["Touch each apple.", "Say one number for each apple.", "The last number is 7. Circle 7."],
          point="Touch each apple once. The last number tells how many: 7.", ell="Frame: “There are 7 apples.”", tier2="Cross out each apple as you count it.",
          watch="Missing an apple and circling 6. Response: “Touch each apple once. Count again.”", tools=[{"k": "objects", "kind": "apple", "n": 7}, {"k": "numcards", "from": 6, "to": 8}],
          support=_S(["Put a counter on each apple.", "Move the counters onto a ten frame as you count: 7."], ["Check off each apple as you count.", "Find the card 7."],
                     "“The last number tells how many: 7.”", [{"k": "tenframe", "count": 7}, {"k": "numcards", "from": 6, "to": 8}])),
    _gd26(intro="In this box we find the double.", steps=["Count the dots on each side of each domino.", "Find the domino with the same on both sides.", "Circle 3 and 3."],
          point="A double has the same number on both sides: 3 and 3.", ell="Frame: “3 and 3 is a double.”", tier2="Cover one side of each domino, then the other.",
          watch="Circling 3 and 4. Response: “Is it the same on both sides?”", tools=[{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}],
          support=_S(["Make a cube tower for each side of each domino.", "Stand the 2 towers side by side.", "Only 3 and 3 are the same height."], ["Write the number on each side: 3 and 4, 3 and 3, 2 and 5.", "Circle the one with the same numbers."],
                     "“The same on both sides: a double.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "dotcards", "n": 7, "layout": "domino", "parts": [3, 4]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _um(sec, i):
    return [t for t in b.note_tools(L, sec, i) if t["k"] == "unitmeasure"][0]


def _hb(sec, i):
    """height problem: the towers / objects stood side by side (unitmeasure, as on the page), matched top to top
    (planned matchline, towers mode), then real cube towers of the same heights."""
    u = _um(sec, i); lens = [it["len"] for it in u["items"]]
    mode = "towers" if u.get("mode") == "height" else "lengths"
    return [u, b.ML(lens[0], lens[1], mode=mode) if len(lens) > 1 else b.CM(lens[0], "cube", "line"), b.CT(*lens)]


def _hs(sec, i):
    u = _um(sec, i); return (b.CT(*[it["len"] for it in u["items"]]), dict(u, units=True))


_P = {s: [None] * len(L[s]) for s in ("prereq", "ido", "wedo", "youdo", "exit")}
set_best(L, dict({s: [_hb(s, i) for i in range(len(L[s]))] for s in _P}, warm=[
    [b.DI(5), b.DC(5, "dice"), b.FD(5, "dice")],
    [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
    [b.CM(7, "apple", "scatter"), b.TF(7), b.NC(6, 8)],
    [b.DC(6, "domino", parts=[3, 3]), b.CT(3, 3), b.DC(7, "domino", parts=[3, 4])],
]))
set_support_tools(L, dict({s: [_hs(s, i) for i in range(len(L[s]))] for s in _P}, warm=[
    (b.CN(5, color="red"), b.DC(5)), (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"])), (b.TF(7), b.NC(6, 8)),
    (b.CT(3, 3), b.DC(6, "domino", parts=[3, 3])),
]))


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle domino (3 and 3)', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the short pencil.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the red pencil (bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'blue', 'len': 8, 'color': 'blue'}, {'name': 'red', 'len': 4, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the top of the tower.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top cube', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'green', 'len': 5, 'color': 'green'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the tall flower.', correct_when='Points to the yellow flower. “The yellow flower is tall.”', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'yellow', 'len': 9, 'color': 'yellow'}, {'name': 'pink', 'len': 4, 'color': 'pink'}]}),
        dict(mode='point', prompt='Point to the short tower.', correct_when='Points to the purple tower. “The purple tower is short.”', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'orange', 'len': 6, 'color': 'orange'}, {'name': 'purple', 'len': 2, 'color': 'purple'}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the tall tower.', correct_when='Points to the yellow tower. “The yellow tower is tall.”', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'green', 'len': 3, 'color': 'green'}, {'name': 'yellow', 'len': 7, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the taller tower.', correct_when="Points to Ali's tower. “Ali's tower is taller than Mariam's tower.”", tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'Ali', 'len': 6, 'color': 'blue'}, {'name': 'Mariam', 'len': 3, 'color': 'red'}]}),
        dict(mode='say', prompt='Tell me what you see.', frame='The ___ is ___.', correct_when='Says it (or points while the adult says it): Both towers are the same height.', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'orange', 'len': 4, 'color': 'orange'}, {'name': 'blue', 'len': 4, 'color': 'blue'}]}),
        dict(mode='build', prompt='Show a tower taller than my tower.', correct_when='Builds it: any tower of 4 or more cubes', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'my tower', 'len': 3, 'color': 'green'}, {'name': 'your tower', 'len': 1, 'color': 'blue'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the tall tree.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the big tree (left)', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'tree 1', 'len': 9, 'color': 'green'}, {'name': 'tree 2', 'len': 4, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the short bottle.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the blue bottle (left)', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'blue', 'len': 4, 'color': 'blue'}, {'name': 'green', 'len': 8, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the 2 towers that are the same height.', correct_when='Points to the red tower and the yellow tower', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'red', 'len': 5, 'color': 'red'}, {'name': 'blue', 'len': 2, 'color': 'blue'}, {'name': 'yellow', 'len': 5, 'color': 'yellow'}]}),
        dict(mode='build', prompt='Use cubes to show a tower that is taller than this tower.', correct_when='Builds it: a tower drawn that reaches higher than the purple tower', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'purple', 'len': 3, 'color': 'purple'}, {'name': 'my tower', 'len': 1, 'color': 'green'}]}),
    ],
    "exit": [
        dict(mode='build', prompt='Show the tall tower, then show the short tower.', correct_when='Builds it: tall: green tower; short: yellow tower. “The green tower is tall.” Then builds a tower ...', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'green', 'len': 5, 'color': 'green'}, {'name': 'yellow', 'len': 1, 'color': 'yellow'}]}),
    ],
})
