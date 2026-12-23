"""PK4 · Compare height (Spring Block 4, Step 4).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 4: the teaching slides (which tower is the tallest /
shortest; who is taller: a giraffe and a lion, a teacher and a child; who is shorter: a kangaroo and a sheep; two children
stand side by side), the step page (key questions, sentence stems, adult-led ideas: find a partner taller or shorter,
towers as tall as animals, measure with crates or paperclips) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, shapes, heights, choose, side, stack, line_of, numcards, frame, BRN, RED, BLU, GRN, YEL, PNK, PUR, ORG, LBLU, _w)

_TC = ["red", "blue", "green", "orange", "purple", "yellow", "pink"]


def TOWERS(*ns):
    """cube towers (Measure with units, height), one per thing, as many cubes tall as given (a "?" height is left for the child)."""
    its = [(l, v) for l, v in ns if v != "?"]
    return {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True,
            "items": [{"name": l + " tower" if l in _TC else l, "len": v, "color": l if l in _TC else _TC[i % len(_TC)]} for i, (l, v) in enumerate(its)]}

L = dict(
    id="PK_Compare_height", warm_h=30, check_h=46,
    tools=["cube", "unitmeasure", "counters"],
    grade="PK4",
    title="Compare height",
    ican="I can say which is taller and which is shorter.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Spring Block 4 · Step 4",
    student_intro="In this lesson we will compare heights.",
    warm_domains=["Shapes", "Combine 2 groups"],
    warm4=[
        dict(q=f'<p>Circle the shape with <b>4 sides</b>.</p>{V(shapes(["circle", "square", "triangle"], s=62, gap=14))}',
             a="the square (middle)", slide="Circle the shape with 4 sides.", strand="Shapes", when="last term"),
        dict(q=f'<p>Count all the fruit. Circle the number.</p>{V(stack(side(line_of("apple", 3, s=34, gap=6), line_of("pear", 2, s=34, gap=6), gap=28), numcards([4, 5, 6], w=56, h=66, fs=44, gap=20, write=False), gap=18))}',
             a="5", slide="Count 3 apples and 2 pears. Circle the number.", strand="Add 2 groups", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Circle the <b>tall</b> tower.</p>{V(heights([("tower", 1, RED), ("tower", 3, BLU)], gap=60))}',
             a="the blue tower", slide="Circle the tall tower."),
        dict(q=f'<p>Circle the <b>short</b> flower.</p>{V(heights([("sunflower", 130, YEL), ("sunflower", 60, PNK)], gap=50))}',
             a="the pink flower", slide="Circle the short flower."),
    ],
    intro=dict(
        vocab=[("taller", "reaches up higher"), ("shorter", "does not reach up as high"), ("tallest", "reaches up highest of all")],
        svg=heights([("tower", 2, GRN), ("tower", 4, BLU), ("tower", 6, YEL)], gap=60),
        rule="Stand them on the same ground. Look at the tops.",
        stem="The ___ is taller than the ___.",
    ),
    ido=[
        dict(prompt="Find the taller animal.", svg=heights([("giraffe", 280, None), ("cat", 80, None)], gap=70),
             a="the giraffe. “The giraffe is taller than the cat.”",
             notes="SAY: 'They both stand on the ground.' Run a finger up each one to the top. "
                   "'The giraffe reaches up higher. The giraffe is taller than the cat.' Then: 'The cat is shorter than the giraffe.'"),
        dict(prompt="Find the tallest tower.", svg=heights([("tower", 3, PUR), ("tower", 7, GRN), ("tower", 5, ORG)], gap=60),
             a="the green tower. “The green tower is the tallest.”",
             notes="Build three real towers. Lay a book on each top. SAY: 'The green tower reaches up highest. It is the tallest.' "
                   "Point to the purple one: 'This is the shortest.'"),
    ],
    wedo=[
        dict(prompt="Find who is taller.",
             svg=heights([("kid", 290, PUR, {"skirt": True, "style": "scarf", "hair": BLU, "skin": "#c68b5e"}), ("kid", 150, ORG, {"style": "curly", "skin": "#8d5a3b"})], gap=80),
             a="Ms Noor. “Ms Noor is taller than Omar.”",
             notes="Choose two children to stand side by side, back to back. ASK the class: 'Who is taller? How do you know?' "
                   "Lay a book flat on the taller head. All say: 'Ms Noor is taller than Omar.' ASK: 'Who is shorter?'"),
        dict(prompt="Find the shorter one.", svg=heights([("palm", 280, GRN), ("building", 170, None)], gap=70),
             a="the building. “The building is shorter than the palm tree.”",
             notes="ASK: 'Which one does not reach up as high?' A child points to the top of the building. "
                   "All say: 'The building is shorter than the palm tree.' Then say it the other way."),
        dict(prompt="1. Find the tallest. 2. Find the shortest.",
             svg=heights([("kid", 210, BLU, {"style": "short"}), ("kid", 160, PNK, {"skirt": True, "style": "long", "hair": "#222"}), ("kid", 250, GRN, {"style": "curly", "skin": "#8d5a3b"})], gap=50),
             a="tallest: the child in green; shortest: the child in pink",
             notes="Three children stand in a line. ASK: 'Who is the tallest?' Then: 'Who is the shortest?' "
                   "Move them into order, shortest to tallest. Point along: 'shortest ... taller ... tallest.'"),
        dict(prompt="Count the cubes in the tower.", svg=heights([("bottle", 160, LBLU), ("tower", 4, RED)], gap=30),
             a="4 cubes tall",
             notes="Stand a real bottle next to a cube tower. Build until the tops are level. ASK: 'How many cubes tall is the bottle?' "
                   "Count together: 1, 2, 3, 4. SAY: 'The bottle is 4 cubes tall.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the taller one.", svg=_w(heights([("kid", 160, YEL, {"style": "long", "hair": BRN}), ("tree", 260, GRN)], gap=80)),
             a="the tree"),
        dict(stars=1, prompt="Circle the shorter tower.", svg=_w(heights([("tower", 6, RED), ("tower", 3, BLU)], gap=100)),
             a="the blue tower"),
        dict(stars=2, prompt="Circle the tallest flower.", svg=_w(heights([("sunflower", 160, PNK), ("sunflower", 270, YEL), ("sunflower", 210, PUR)], gap=60)),
             a="the yellow flower (middle)"),
        dict(stars=3, prompt="Draw a tower that is shorter than this tower.", svg=_w(heights([("tower", 6, ORG), ("gap", 260, None)], gap=60)),
             a="a tower drawn that does not reach as high as the orange tower"),
    ],
    exit=[
        dict(wide=True, prompt="Find the taller one. Explain: “The ___ is taller.”",
             svg=heights([("kid", 170, RED, {"style": "short", "skin": "#c68b5e"}), ("kid", 240, GRN, {"skirt": True, "style": "scarf", "hair": PNK})], gap=100), work="",
             a="the child in green. “The girl is taller than the boy.”"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 4 · Step 4 · Compare height"
L["guide_url"] = "https://drive.google.com/file/d/1RbB2pE_JziMcuoe5rAAvrG94lNgB65Yp/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children compare heights with things on the same ground: “The ___ is taller / shorter than the ___”, then find the tallest and the shortest.</p>
<div class="dnm"><b>Do not miss:</b> stand things on the same ground, then look at the tops.</div>
<h4>Key model</h4><p>Two children back to back, a book flat across the taller head; then three cube towers in order.</p>
<h4>Avoid</h4><p>“Bigger” for taller. Rulers. Comparing when one thing stands on a chair.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: shapes, combine 2 groups.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the tall tower.</li><li>Circle the short flower.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say tall and short, go back to Explore height: build a tall tower and a short tower.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>taller</b> = reaches up higher</li><li><b>shorter</b> = does not reach up as high</li><li><b>tallest</b> = reaches up highest of all</li></ul>
<h4>Teacher words</h4><ul><li>“Who is taller? How do you know?”</li><li>“Who is the tallest? Who is the shortest?”</li></ul>
<h4>Routine</h4><p>Same ground, look at the tops, say “taller than”, then say it the other way: “shorter than”.</p>
<h4>Resources</h4><p>Multilink cubes, a hardback book, bottles, crates or boxes outside, actual-size animal pictures if you have them.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A giraffe and a cat: the giraffe is taller.</li><li>Three towers: the tallest and the shortest.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “bigger”:</b> “It reaches up higher. It is taller.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Two people back to back, a palm tree and a building, three children in order, then a bottle measured in cubes.</p>
<h4>Watch for</h4><ul><li><b>Only says “taller”:</b> “If Ms Noor is taller, Omar is ...?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Cubes on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: taller and shorter of two. Leave the tallest of three (★★) and drawing a shorter tower (★★★) until comparing two is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child says: “The girl is taller than the boy.”</li><li>Then: “Who is shorter?” (“The boy is shorter.”)</li></ul>
<h4>Show call</h4><p>A child stands on a step next to a taller adult. “Is the child taller now? Is it fair?” Stand them on the same floor.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is taller than the ___.” “The ___ is shorter than the ___.” “The ___ is the tallest.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 4 Step 4 slides and adult-led ideas (partners taller or shorter, towers as tall as animals, crates outside), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at shapes and adding 2 groups.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Trace the sides of each shape with a finger. Count the fruit with counters.")
for p, g in zip(L["prereq"], [
    _gd(intro="Which tower is tall?",
        steps=["Look from the bottom to the top.", "Find the tower that reaches up high.", "Circle it."],
        tools=[TOWERS(("red", 1), ("blue", 3))],
        point="Tall reaches up high. Stand the towers on the same floor and look at the tops.", say="“Which tower is tall? How do you know?”", ell="Stretch up: “tall”.", tier2="Two real towers.",
        watch="Circling the short tower. Response: “Look at the tops. Which one reaches up high?”"),
    _gd(intro="Which flower is short?",
        steps=["Look from the bottom to the top.", "Find the flower that does not reach up high.", "Circle it."],
        tools=[TOWERS(("yellow", 8), ("pink", 3))],
        point="Short does not reach up high. Its top is lower.", say="“Which flower is short? How do you know?”", ell="Crouch down: “short”.", tier2="Forced choice: “this one or this one?”",
        watch="Circling the tall flower. Response: “Look at the tops. Short does not reach up high.”",
        stuck="Gate: if a child cannot name tall and short, build two towers before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will compare heights.",
                       point="Stand them on the same ground and look at the tops.",
                       ell="Pre-teach 3 words: taller (hand up higher), shorter (hand lower), tallest (hand as high as it goes).",
                       student="“The ___ is taller than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Two real towers first, then two children back to back.")
for p, g in zip(L["ido"], [
    _gd(intro="A giraffe and a cat stand on the ground.",
        steps=["Point to the ground.", "Run a finger up to each top.", "Say: “The giraffe is taller than the cat.”", "Say: “The cat is shorter than the giraffe.”"],
        tools=[TOWERS(("giraffe", 10), ("cat", 3))],
        point="Taller reaches up higher. The giraffe's head is higher, so the giraffe is taller. The cat is shorter.", say="“Which one reaches up higher? So who is taller? Who is shorter?”", student="“The giraffe is taller than the cat.”",
        ell="Hands: one high, one low.", tier2="Build a tall tower for the giraffe and a short tower for the cat.",
        watch="Saying “bigger”. Response: “Bigger can mean wide too. Height is how high it reaches up. Taller.”"),
    _gd(intro="Three towers. Which is the tallest?",
        steps=["Look at all three tops.", "Find the top that is highest: green.", "Say: “The green tower is the tallest.”", "Find the shortest: purple."],
        tools=[TOWERS(("purple", 3), ("green", 7), ("orange", 5))],
        point="The tallest reaches up highest of all. Start all towers on the same line and compare the tops.", say="“Which reaches up highest? How do you know?”", student="“The green tower is the tallest.”",
        ell="Frame: “The ___ is the tallest.”", tier2="Compare two first, then add the third.",
        watch="Choosing the middle tower. Response: “Lay a book on each top. Which book is highest? That is the tallest.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Ms Noor and Omar stand side by side.",
        steps=["Check they stand on the same floor.", "Look at the tops of their heads.", "Say: “Ms Noor is taller than Omar.”", "Say: “Omar is shorter than Ms Noor.”"],
        tools=[TOWERS(("Ms Noor", 10), ("Omar", 5))],
        point="Compare two people from the same floor. Ms Noor's head is higher, so she is taller; Omar is shorter.", say="“Who is taller? How do you know?”", student="“Ms Noor is taller than Omar.”",
        ell="Frame: “___ is taller than ___.”", tier2="Two children stand back to back; lay a book on the taller head.",
        watch="Only saying “taller”. Response: “Ms Noor is taller. So Omar is ...? Shorter.”"),
    _gd(intro="A palm tree and a building. Which is shorter?",
        steps=["Look at both tops.", "Find the one that does not reach as high.", "Say: “The building is shorter than the palm tree.”"],
        tools=[TOWERS(("palm tree", 9), ("building", 6))],
        point="Shorter does not reach up as high. Look at the tops, not how wide.", say="“Which is shorter? How do you know?”", student="“The building is shorter than the palm tree.”",
        ell="Point and say: “shorter”.", tier2="Two towers to stand for the tree and the building.",
        watch="Choosing the wider one as taller. Response: “Wide is not tall. Look at the tops, not how wide.”"),
    _gd(intro="Three children. Who is the tallest? Who is the shortest?",
        steps=["Look at all three heads.", "Find the tallest: green.", "Find the shortest: pink.", "Put them in order, shortest to tallest."],
        tools=[TOWERS(("blue", 7), ("pink", 5), ("green", 9))],
        point="Order three heights by comparing the tops: highest is tallest, lowest is shortest.", say="“Who is the tallest? Who is the shortest? How do you know?”", student="“The child in green is the tallest.”",
        ell="Frame: “___ is the shortest.”", tier2="Three cube towers to match the children.",
        watch="Picking the tallest by where they stand. Response: “Stand them on the same line. Look at the heads.”"),
    _gd(intro="How many cubes tall is the bottle?",
        steps=["Stand the tower next to the bottle.", "Check the tops are level.", "Count the cubes: 1, 2, 3, 4.", "Say: “The bottle is 4 cubes tall.”"],
        tools=[{"k": "cube"}, TOWERS(("bottle", 4), ("tower", 4))],
        point="Measure height with cubes: the tower is 4 cubes tall. More cubes means taller.", say="“How many cubes tall? How do you know?”", student="“The bottle is 4 cubes tall.”",
        ell="Count together, touching each cube.", tier2="Build the tower next to a real bottle.",
        watch="Counting a cube twice. Response: “Touch each cube once, from the bottom up.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="A child and a tree. Which is taller?",
        steps=["Look at both tops.", "Find the one that reaches up higher.", "Circle it."],
        tools=[TOWERS(("child", 5), ("tree", 9))],
        point="The taller one reaches up higher. Look at the tops.", ell="Frame: “The tree is taller.”", tier2="Two real towers to match.",
        tell="“Taller reaches up higher.”", watch="Circling the child (the first picture). Response: “Look at the tops. Which reaches up higher?”"),
    _gd(intro="Two towers. Which is shorter?",
        steps=["Look at both tops.", "Find the one that does not reach as high.", "Circle it."],
        tools=[TOWERS(("red", 6), ("blue", 3))],
        point="The shorter tower does not reach as high: its top is lower.", ell="Frame: “The blue tower is shorter.”", tier2="Build both towers with cubes.",
        tell="“Shorter does not reach as high.”", watch="Circling the taller tower. Response: “Shorter. Which top is lower?”"),
    _gd(intro="Three flowers. Which is the tallest?",
        steps=["Look at all three tops.", "Find the highest top.", "Circle that flower."],
        tools=[TOWERS(("pink", 5), ("yellow", 9), ("purple", 7))],
        point="★★ The tallest of three reaches up highest. Compare the tops.", ell="Frame: “The yellow flower is the tallest.”", tier2="Cover one flower; compare two, then all three.",
        tell="“The tallest reaches up highest.”", watch="Circling the purple flower (close in height). Response: “Lay a ruler across the tops. Which one touches it?”"),
    _gd(intro="Draw a tower shorter than the orange tower.",
        steps=["Start on the ground.", "Stop before the top of the orange tower.", "Say: “My tower is shorter.”"],
        tools=[TOWERS(("orange", 6), ("my tower", "?")), {"k": "cube"}],
        point="★★★ A shorter tower starts on the same ground and stops lower.", ell="Frame: “My tower is shorter.”", tier2="Build it with real cubes first.",
        tell="“Start on the ground. Stop lower.”", watch="Drawing a taller tower. Response: “Look at the tops. Shorter does not reach as high.”",
        reveals="Can make a height shorter than a given one. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Two children stand side by side. Who is taller?",
        steps=["Look at the tops of their heads.", "Point to the taller child.", "Say: “The girl is taller than the boy.”", "Say who is shorter."],
        tools=[TOWERS(("boy", 6), ("girl", 9))],
        point="Compare two heights both ways: if one is taller, the other is shorter.", reveals="Uses taller than and shorter than. Note who says bigger or smaller.",
        ell="Frame: “The ___ is taller than the ___.”", tier2="Allow pointing first, then the stem.",
        watch="Only saying “taller”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([5, 6, 7]), _E[0], w.heavy("feather", "brick", "right", when="last term"), _E[1]])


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


BOOK = "Lay a book flat across the tops."
_add26(L, {
    "prereq": [
        (None, _S(["Build a tower of 1 cube and a tower of 3 cubes.", "Stand them on the table. Look at the tops."], ["Draw a line along the table.", "Point to the top that is higher: blue."],
                  "“Tall reaches up high. The blue tower is tall.”", [TOWERS(("red", 1), ("blue", 3))])),
        (None, _S(["Stand 2 real or paper flowers on the table.", "Hold a hand at each top. Find the lower hand."], ["Draw 2 lines from the ground to the tops.", "Circle the short line."],
                  "“Short does not reach up high. The pink flower is short.”", [TOWERS(("yellow", 8), ("pink", 3))])),
    ],
    "ido": [
        (None, _S(["Build a tower for the giraffe (10 cubes) and the cat (3 cubes).", "Stand them on the same table.", "Run a finger up each one."],
                  ["Draw a line under both: the ground.", "Draw a dot at each top. The higher dot is taller."], "“Same ground. The giraffe reaches higher: it is taller.”",
                  [TOWERS(("giraffe", 10), ("cat", 3))])),
        (None, _S(["Build towers of 3, 7 and 5 cubes.", "Stand them on the same line.", BOOK, "The highest book: the green tower."],
                  ["Draw a line across the highest top.", "Point to the tower that touches it."], "“The green tower reaches up highest. It is the tallest.”",
                  [TOWERS(("purple", 3), ("green", 7), ("orange", 5))])),
    ],
    "wedo": [
        (None, _S(["2 children stand back to back on the same floor.", "Lay a book flat on the taller head."], ["Draw 2 towers: 10 cubes and 5 cubes.", "Point to the taller tower."],
                  "“Ms Noor's head is higher. Ms Noor is taller. Omar is shorter.”", [TOWERS(("Ms Noor", 10), ("Omar", 5))])),
        (None, _S(["Build a tree tower (9 cubes) and a building tower (6 cubes).", "Look at the tops. Find the lower top."], ["Draw a line at each top.", "Circle the lower line: the building."],
                  "“The building does not reach as high. It is shorter.”", [TOWERS(("palm tree", 9), ("building", 6))])),
        (None, _S(["Build towers of 7, 5 and 9 cubes for the 3 children.", "Order them: 5, 7, 9.", "Shortest first, tallest last."],
                  ["Draw the 3 towers in order.", "Label the shortest and the tallest."], "“Pink is the shortest. Green is the tallest.”",
                  [TOWERS(("blue", 7), ("pink", 5), ("green", 9))])),
        (None, _S(["Stand a real bottle next to a cube tower.", "Add cubes until the tops are level.", "Count the cubes: 4."], ["Draw the bottle and 4 cubes beside it.", "Count the cubes from the bottom."],
                  "“The tower and the bottle are level. The bottle is 4 cubes tall.”", [TOWERS(("bottle", 4), ("tower", 4)), {"k": "counters", "n": 4, "color": "red"}])),
    ],
    "youdo": [
        (None, _S(["Build a tower for the child (5 cubes) and the tree (9 cubes).", "Look at the tops."], ["Draw a dot at each top.", "Circle the higher dot: the tree."],
                  "“The tree reaches up higher. The tree is taller.”", [TOWERS(("child", 5), ("tree", 9))])),
        (None, _S(["Build towers of 6 and 3 cubes.", BOOK, "The lower book: the blue tower."], ["Draw a line at each top.", "Circle the lower line."],
                  "“3 cubes does not reach as high as 6. Blue is shorter.”", [TOWERS(("red", 6), ("blue", 3))])),
        (None, _S(["Build towers of 5, 9 and 7 cubes for the flowers.", BOOK, "The highest book: the yellow flower."], ["Draw a line across the highest top.", "Circle the flower that touches it."],
                  "“The yellow flower reaches up highest. It is the tallest.”", [TOWERS(("pink", 5), ("yellow", 9), ("purple", 7))])),
        (None, _S(["Build the orange tower: 6 cubes.", "Build your tower next to it. Stop before 6: for example 3 cubes."], ["Draw your tower from the ground.", "Stop below the orange top."],
                  "“Start on the ground. Stop lower. Your tower is shorter.”", [TOWERS(("orange", 6), ("my tower", 3))])),
    ],
    "exit": [
        (None, _S(["2 children stand back to back.", BOOK.replace("tops", "taller head")], ["Draw 2 towers: 6 cubes and 9 cubes.", "Point to the taller tower: the girl."],
                  "“The girl's head is higher. The girl is taller. The boy is shorter.”", [TOWERS(("boy", 6), ("girl", 9))])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Say the numbers: 5, 6, 7.", "Say the next one: 8.", "Write or point to 8."],
          point="Counting on: the next number is 1 more. After 7 comes 8.", ell="Frame: “After 7 comes 8.”", tier2="Step along a floor number track: 5, 6, 7, 8.",
          watch="Saying 6 or 9. Response: “Say it with me: 5, 6, 7 ... 8.”", tools=[{"k": "numbertrack", "from": 1, "to": 10, "marker": 7, "hide": [8]}],
          support=_S(["Stand on 5 on a floor track.", "Step on: 6, 7, 8."], ["Point to 5, 6, 7 on the track.", "Step 1 box along: 8."],
                     "“After 7 comes 8: 1 more.”", [{"k": "numbertrack", "from": 1, "to": 10, "marker": 7, "hide": [8]}, {"k": "fingers", "n": 7}])),
    _gd26(intro="In this box we find the shape with 4 sides.", steps=["Look at the 3 shapes.", "Count the sides of each.", "Circle the square."],
          point="A square has 4 straight sides and 4 corners.", ell="Frame: “The square has 4 sides.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}],
          support=_S(["Hold a circle, a square and a triangle tile.", "Run a finger along each side and count."], ["Draw a square.", "Number its 4 sides."],
                     "“4 straight sides: a square.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for “heavier”.",
          tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a feather and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we count all the fruit.", steps=["Count the apples: 1, 2, 3.", "Count on the pears: 4, 5.", "Circle 5."],
          point="Count all the fruit: one number for each one. The last number is how many: 5.", ell="Frame: “There are 5 fruits.”", tier2="Put a counter on each fruit.",
          watch="Counting only the apples. Response: “Count the pears too.”", tools=[{"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}],
          support=_S(["Put 3 red counters and 2 yellow counters in a line.", "Count them all: 1, 2, 3, 4, 5."], ["Draw 3 dots and 2 dots.", "Count all the dots: 5."],
                     "“3 apples and 2 pears: 5 fruits.”", [{"k": "dotcards", "n": 5, "parts": [3, 2]}, {"k": "counters", "n": 5, "color": "red"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_H = lambda *it, units=True: b.UM(*it, mode="height", unit="cubes", units=units)
_HB = lambda *it: [_H(*it, units=False), b.ML(it[0][1], it[1][1], mode="towers"), b.CT(*[i[1] for i in it])]
_HS = lambda *it: (b.CT(*[i[1] for i in it]), _H(*it))
set_best(L, {
    "warm": [
        [b.NT(1, 10, marker=7, hide=[8]), b.FG(7), b.NC(5, 9, hide=[8])],
        [b.S2("circle", "square", "triangle", show=["sides"], hide=True), b.PB(["square", "triangle"])],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
        [b.MAT(5, [3, 2], start="parts"), b.DC(5, "line", parts=[3, 2]), b.TF(3, 2)],
    ],
    "prereq": [
        _HB(("red tower", 1, "red"), ("blue tower", 3, "blue")),
        _HB(("yellow flower", 8, "yellow"), ("pink flower", 3, "pink")),
    ],
    "ido": [
        _HB(("giraffe", 10, "red"), ("cat", 3, "blue")),
        [_H(("purple tower", 3, "purple"), ("green tower", 7, "green"), ("orange tower", 5, "orange"), units=False), b.CT(3, 7, 5)],
    ],
    "wedo": [
        _HB(("Ms Noor", 10, "red"), ("Omar", 5, "blue")),
        _HB(("palm tree", 9, "red"), ("building", 6, "blue")),
        [_H(("blue", 7, "blue"), ("pink", 5, "pink"), ("green", 9, "green"), units=False), b.CT(7, 5, 9)],
        [_H(("bottle", 4, "red"), ("tower", 4, "blue")), b.CT(4), b.CM(4, "cube", "line")],
    ],
    "youdo": [
        _HB(("child", 5, "red"), ("tree", 9, "blue")),
        _HB(("red tower", 6, "red"), ("blue tower", 3, "blue")),
        [_H(("pink", 5, "pink"), ("yellow", 9, "yellow"), ("purple", 7, "purple"), units=False), b.CT(5, 9, 7)],
        [_H(("orange tower", 6, "orange"), ("my tower", 3, "blue")), b.CT(6, 3), b.ML(6, 3, mode="towers")],
    ],
    "exit": [
        _HB(("boy", 6, "red"), ("girl", 9, "blue")),
    ],
})
set_support_tools(L, {
    "warm": [(b.NT(1, 10, marker=5), b.NT(1, 10, marker=7, hide=[8])), (b.PB(["square", "triangle"]), b.S2("circle", "square", "triangle", show=["sides"])),
             (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"])), (b.CN(5, color="red"), b.DC(5, "line", parts=[3, 2]))],
    "prereq": [_HS(("red tower", 1, "red"), ("blue tower", 3, "blue")), _HS(("yellow flower", 8, "yellow"), ("pink flower", 3, "pink"))],
    "ido": [_HS(("giraffe", 10, "red"), ("cat", 3, "blue")), _HS(("purple tower", 3, "purple"), ("green tower", 7, "green"), ("orange tower", 5, "orange"))],
    "wedo": [(b.ML(10, 5, "Ms Noor", "Omar", mode="towers"), _H(("Ms Noor", 10, "red"), ("Omar", 5, "blue"))), _HS(("palm tree", 9, "red"), ("building", 6, "blue")),
             _HS(("blue", 7, "blue"), ("pink", 5, "pink"), ("green", 9, "green")), _HS(("bottle", 4, "red"), ("tower", 4, "blue"))],
    "youdo": [_HS(("child", 5, "red"), ("tree", 9, "blue")), _HS(("red tower", 6, "red"), ("blue tower", 3, "blue")),
              _HS(("pink", 5, "pink"), ("yellow", 9, "yellow"), ("purple", 7, "purple")), _HS(("orange tower", 6, "orange"), ("my tower", 3, "blue"))],
    "exit": [(b.ML(6, 9, "boy", "girl", mode="towers"), _H(("boy", 6, "red"), ("girl", 9, "blue")))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 7, 'hide': [8]}),
        dict(mode='point', prompt='Point to the shape with 4 sides.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'parts'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the tall tower.', correct_when='Points to the blue tower', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'red tower', 'len': 1, 'color': 'red'}, {'name': 'blue tower', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the short flower.', correct_when='Points to the pink flower', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'yellow flower', 'len': 8, 'color': 'yellow'}, {'name': 'pink flower', 'len': 3, 'color': 'pink'}], 'unit': 'cubes', 'units': False}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the taller animal.', correct_when='Points to the giraffe. “The giraffe is taller than the cat.”', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'giraffe', 'len': 10, 'color': 'red'}, {'name': 'cat', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the tallest tower.', correct_when='Points to the green tower. “The green tower is the tallest.”', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'purple tower', 'len': 3, 'color': 'purple'}, {'name': 'green tower', 'len': 7, 'color': 'green'}, {'name': 'orange tower', 'len': 5, 'color': 'orange'}], 'unit': 'cubes', 'units': False}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to who is taller.', correct_when='Points to Ms Noor. “Ms Noor is taller than Omar.”', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Ms Noor', 'len': 10, 'color': 'red'}, {'name': 'Omar', 'len': 5, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the shorter one.', correct_when='Points to the building. “The building is shorter than the palm tree.”', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'palm tree', 'len': 9, 'color': 'red'}, {'name': 'building', 'len': 6, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the shortest.', correct_when='Points to tallest: the child in green; shortest: the child in pink', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'blue', 'len': 7, 'color': 'blue'}, {'name': 'pink', 'len': 5, 'color': 'pink'}, {'name': 'green', 'len': 9, 'color': 'green'}], 'unit': 'cubes', 'units': False}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cubes tall', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'bottle', 'len': 4, 'color': 'red'}, {'name': 'tower', 'len': 4, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the taller one.', correct_when='Points to the tree', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'child', 'len': 5, 'color': 'red'}, {'name': 'tree', 'len': 9, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the shorter tower.', correct_when='Points to the blue tower', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'red tower', 'len': 6, 'color': 'red'}, {'name': 'blue tower', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the tallest flower.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the yellow flower (middle)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'pink', 'len': 5, 'color': 'pink'}, {'name': 'yellow', 'len': 9, 'color': 'yellow'}, {'name': 'purple', 'len': 7, 'color': 'purple'}], 'unit': 'cubes', 'units': False}),
        dict(mode='build', prompt='Use cubes to show a tower that is shorter than this tower.', correct_when='Builds it: a tower drawn that does not reach as high as the orange tower', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'orange tower', 'len': 6, 'color': 'orange'}, {'name': 'my tower', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='say', prompt='Explain: “The ___ is taller.”?', frame='The ___ is taller.', correct_when='Says it (or points while the adult says it): the child in green. “The girl is taller than the boy.”', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'boy', 'len': 6, 'color': 'red'}, {'name': 'girl', 'len': 9, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
    ],
})
