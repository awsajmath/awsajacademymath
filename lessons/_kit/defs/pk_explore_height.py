"""PK4 · Explore height (Spring Block 4, Step 3).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 3: the teaching slides (which flower is tall / short;
which tower is tall / short; two children build towers with crates, one shorter, one taller; two towers of boxes the same
height; build a tower the same height, shorter and taller), the step page (key questions, sentence stems, adult-led ideas:
junk-model beanstalks, draw round each other, partner towers, how tall before it falls) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, heights, balance, domino, side, stack, lengths, frame, RED, BLU, GRN, YEL, PNK, PUR, ORG, LBLU, _w)

TOWERS = lambda *ns: {"k": "barmodel", "mode": "compare", "bars": [{"label": l, "value": v} for l, v in ns], "unit": "cubes"}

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
        tools=[TOWERS(("blue", 8), ("red", 4))],
        point="Short does not go far from end to end. Long goes a long way.", say="“Which pencil is short? How do you know?”", ell="Gesture: hands close together for short.",
        tier2="Two real pencils, one very short.", watch="Circling the long one. Response: “Run your finger along each. Short does not go far. Which one?”"),
    _gd(intro="Every tower has a bottom and a top.",
        steps=["Put a finger on the bottom cube.", "Move up to the top cube.", "Circle the top."],
        tools=[{"k": "cube"}],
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
        tools=[TOWERS(("my tower", 3), ("your tower", "?")), {"k": "cube"}],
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
        tools=[TOWERS(("purple", 3), ("my tower", "?")), {"k": "cube"}],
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
