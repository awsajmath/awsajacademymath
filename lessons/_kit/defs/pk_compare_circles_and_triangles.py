"""PK4 · Compare circles and triangles (Block 4 Step 2).
Sources: WRM Reception Autumn Block 4 (Light and dark) Step 2: the teaching slides (mixed circles and triangles of
different sizes, colors and turns: "What do you notice about the shapes?"; "I know this is a triangle because it has
three straight sides / 3 corners"; "I know this is a circle because it is round"; a mystery box of shapes to sort by
size and type), the step page (notes and guidance, key questions, sentence stems, adult-led activities: a mystery box,
big triangles made with sticks and ropes, printing with flat faces, a tuff tray) and its Guide D teaching guide.
All pictures are redrawn."""
from defs._pk_a import apart
from defs._pk_b2 import (_gd, V, side, stack, row, dplate, numcards, shp, boxshapes, frame, drawbox, guide, WARM_GUIDE,
                         attach, match, A)

PALE = "#fffdf7"
MIX = side(shp("circle", 110, "#ffd84a"), shp("triangle", 120, "#8e5cc0"), shp("tri_right", 110, "#d33"), shp("circle", 140, "#7cc45a"),
           shp("triangle", 110, "#2f6fd1", 180), gap=26)

L = dict(
    id="PK_Compare_circles_and_triangles", warm_h=30, check_h=46,
    tools=["shapes2d", "counters"],
    grade="PK4",
    title="Compare circles and triangles",
    ican="I can say how circles and triangles are the same or different.",
    ccss="K.G.B.4",
    wrm="WRM Reception · Autumn Block 4 · Step 2",
    student_intro="In this lesson we will say how shapes are the same or different.",
    warm4=[
        dict(q=f'<p>How many dots? Circle the number.</p>{V(stack(dplate("2up", s=120), numcards([1, 2, 3], w=60, h=70, fs=48, gap=20), gap=18))}',
             a="2", slide="How many dots? Circle the number.", strand="Numbers to 3", when="last month"),
        dict(q=f'<p>Circle the mistake.</p>{V(row(["cat", "dog", "cat", "dog", "dog", "dog"], s=70))}',
             a="the 5th picture (a dog; it should be a cat)", slide="Circle the mistake.", strand="Patterns", when="last month"),
    ],
    prereq=[
        dict(q=f'Circle the triangle.{V(boxshapes([("circle", None, 0), ("triangle", None, 0)], s=110))}', a="the triangle (right)", slide="Circle the triangle."),
        dict(q=f'Circle the big circle.{V(side(shp("circle", 70), shp("circle", 150), gap=50))}', a="the circle on the right", slide="Circle the big circle."),
    ],
    intro=dict(
        vocab=[("same", "alike"), ("different", "not the same"), ("sort", "put the same ones together")],
        svg=side(shp("triangle", 120), shp("triangle", 80, "#9ecbe8", 180), shp("tri_right", 110, "#ffd84a"), gap=40),
        rule="A triangle is still a triangle when it is big, small or turned.",
        stem="I know this is a ___ because ___.",
    ),
    ido=[
        dict(prompt="What do you notice about the shapes?", svg=MIX,
             a="there are circles and triangles; they are different sizes, colors and turns",
             notes="Point to each shape. ASK: 'What do you notice?' Accept: 'big, small, yellow, pointy.' Then point to the edges: "
                   "'This one is round: a circle. This one has 3 corners: a triangle.' SAY: 'Color and size do not change the shape.'"),
        dict(prompt="Is this a triangle?", svg=side(shp("triangle", 200, "#ffd84a", 180), shp("triangle", 200, "#ffd84a"), gap=60),
             a="yes. “It has 3 straight sides and 3 corners.”",
             notes="Hold up a triangle with the point down. ASK: 'Is it a triangle?' Touch and count: 3 corners, 3 straight sides. "
                   "Turn it slowly: 'It is still a triangle.' All say: 'I know this is a triangle because it has 3 corners.'"),
    ],
    wedo=[
        dict(prompt="Find a shape the same as mine.", svg=apart(frame(shp("circle", 140, "#2f6fd1"), pad=10, fill="#fff7d6"),
                                                              boxshapes([("triangle", None, 0), ("circle", "#ffd84a", 0), ("tri_right", None, 0)], s=100)),
             a="the yellow circle: “It is the same because it is round.”",
             notes="Hold up a blue circle. A child finds a shape the same from the tray. ASK: 'Why is it the same?' (It is round.) "
                   "SAY: 'It is a different color. It is still a circle.'"),
        dict(prompt="Find a shape that is different.", svg=apart(frame(shp("triangle", 140, "#d33"), pad=10, fill="#fff7d6"),
                                                               boxshapes([("triangle", "#7cc45a", 180), ("circle", None, 0), ("tri_thin", None, 0)], s=100)),
             a="the circle: “It is different because it is round. It has no corners.”",
             notes="Hold up a red triangle. ASK: 'Which shape is different?' A child points to the circle. "
                   "Student: 'It is different because it is round.' Then: 'Is the thin one a triangle?' (Yes, 3 corners.)"),
        dict(prompt="Sort the shapes: circles and triangles.", svg=stack(A.hoops2(labels=(shp("circle", 60), shp("triangle", 60)), w=230, h=130),
                                                                      side(shp("circle", 70, "#ffd84a"), shp("triangle", 80, "#7cc45a"), shp("circle", 50, "#d33"), shp("tri_right", 70), gap=24), gap=24),
             a="circles in the circle hoop; triangles in the triangle hoop",
             notes="Take shapes from the mystery box. A child puts each one in a hoop. ASK: 'How do you know?' "
                   "All say: 'These shapes have been sorted by shape.'"),
        dict(prompt="Sort the shapes: big and small.", svg=side(shp("circle", 150, "#9ecbe8"), shp("triangle", 70), shp("triangle", 150, "#ffd84a"), shp("circle", 60, "#7cc45a"), gap=30),
             a="big: the big circle and big triangle; small: the small triangle and small circle",
             notes="Sort the same shapes a new way: big and small. SAY: 'A big circle and a small circle are both circles.' "
                   "All say: 'These shapes have been sorted by size.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the shape that is different.", svg=boxshapes([("triangle", None, 0), ("triangle", "#9ecbe8", 180), ("circle", "#ffd84a", 0), ("tri_right", "#7cc45a", 0)], s=100, gap=24),
             a="the circle (3rd)"),
        dict(stars=1, prompt="Match the same shapes.", svg=match([shp("circle", 90, "#d33"), shp("triangle", 90, "#2f6fd1")],
                                                                 [frame(shp("triangle", 70, "#ffd84a", 180), pad=8), frame(shp("circle", 60, "#7cc45a"), pad=8)]),
             a="circle to circle, triangle to triangle"),
        dict(stars=2, wide=True, prompt="Color all the triangles.", svg=side(shp("tri_thin", 110, PALE), shp("circle", 100, PALE), shp("triangle", 80, PALE, 180),
                                                                               shp("tri_right", 110, PALE), shp("circle", 70, PALE), gap=26),
             a="the 3 triangles (1st, 3rd, 4th)"),
        dict(stars=3, prompt="Draw a small triangle.", svg=drawbox(320, 200),
             a="a small triangle: 3 straight sides, 3 corners"),
    ],
    exit=[
        dict(wide=True, prompt="Is this a triangle? Say how you know.", svg=shp("tri_right", 220, "#8e5cc0", 90), work="",
             a="yes: “It has 3 straight sides and 3 corners.” (Turning does not change the shape.)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 4 · Step 2 · Compare circles and triangles"
L["guide_url"] = "https://drive.google.com/file/d/1X72Gm4GG7fUpQhmOZzGv2moogDefkbpJ/view"
L["guide"] = guide(
    one_line="A shape stays the same shape when its size, color or turn changes. Children compare circles and triangles by what they have: “I know this is a ___ because ___.”",
    dnm="compare by sides, corners and round edges, not by color or size.",
    model="A tray of circles and triangles: different sizes, colors, turns and kinds of triangle.",
    avoid="New shape names (squares come later). Sorting by color only.",
    rotate="numbers to 3, patterns",
    check=["Find the triangle.", "Find the big circle."],
    gate="if a child cannot name a circle and a triangle, re-show last lesson's tiles: name, trace and count together.",
    words=["<b>same</b> = alike", "<b>different</b> = not the same", "<b>sort</b> = put the same ones together"],
    tw=["“What do you notice?”", "“Is it the same or different? Why?”", "“Is this still a triangle?”"],
    routine="Look, trace the edge, count the corners, say same or different and why.",
    ido_route=["Notice a mixed set: name each shape by its edge.", "Turn a triangle: still 3 sides, 3 corners."],
    ido_watch=["<b>Upside-down is not a triangle:</b> rotate the tile slowly: “Still 3 sides, 3 corners.”"],
    wedo="Find a shape the same, then one that is different; sort shapes from a mystery box by shape, then by size.",
    wedo_watch=["<b>Sorts by color:</b> “Are the sides straight? Is it round? Sort by shape.”"],
    youdo="Read each prompt aloud. Shape tiles on the tables. Check every child's first ★ problem.",
    skip="Protect: circle the shape that is different. Leave the drawing (★★★) until comparing is secure.",
    exit_items=["Child finds a shape the same as yours, then one different.", "Show a triangle turned on its side: “Is this a triangle?” (yes: 3 sides, 3 corners)"],
    showcall="Show a big red triangle and a small blue triangle. “Same or different? How?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“This shape is the same / different because ___.” “I know this is a ___ because ___.” “These shapes have been sorted by ___.”",
    support="Hold a real tile; rotate it in front of the child.",
    resources="WRM Reception Autumn Block 4 Step 2 slides and adult-led ideas (a mystery box, big triangles with sticks and ropes, printing with flat faces, a tuff tray). "
              "Get ready: circles and triangles in different sizes, colors and kinds, a mystery box, 2 hoops, sticks or ropes.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will say how shapes are the same or different.",
                       point="A triangle is still a triangle when it is big, small or turned.",
                       ell="Pre-teach 3 words: same (2 hands together), different (hands apart), sort (move into groups).",
                       student="“I know this is a ___ because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real tiles; rotate them in front of the child.")
S = lambda *names: [{"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}]
attach(L, {
    "prereq": [
        _gd(intro="Look at the shapes. Find the triangle.", steps=["Look at each shape.", "Find 3 corners.", "Circle the triangle."],
            tools=S("circle", "triangle"), point="A triangle has 3 straight sides and 3 corners. That is how we know it is a triangle.", ell="Frame: “This shape is a triangle.”", tier2="Hold real tiles.",
            watch="Circling the circle. Response: “Run your finger around it. Does it have corners? A triangle has 3.”", say="“Which one is the triangle? How do you know?”"),
        _gd(intro="Look at the circles. Find the big one.", steps=["Look at both circles.", "Which is big?", "Circle it."],
            tools=S("circle"), point="Big and small: put one circle on top of the other. The big one sticks out all around.", ell="Show big with wide arms, small with hands close.", tier2="Put real circles on top of each other.",
            watch="Circling the small one. Response: “Put one on top. Which one sticks out? That is the big one.”",
            stuck="Gate: if a child cannot name a circle and a triangle, re-show last lesson's tiles first.", say="“Which circle is big? How do you know?”"),
    ],
    "ido": [
        _gd(intro="Look at the shapes. What do you notice?", steps=["Point to each shape.", "Is it round? Circle.", "Does it have 3 corners? Triangle."],
            tools=S("circle", "triangle", "right triangle"), point="We name a shape by its sides and corners, not its color or size.", say="“What do you notice?”",
            student="“This one is round. It is a circle.”", ell="Accept color words, then ask: “Round or corners?”", tier2="Sort real tiles in front of the child.",
            watch="Naming by color. Response: “Color does not make a shape. Is it round, or does it have corners?”"),
        _gd(intro="This triangle points down. Is it a triangle?", steps=["Count the corners: 3.", "Trace the sides: 3 straight.", "Say: “It is still a triangle.”"],
            tools=[{"k": "shapes2d", "shape": {"name": "triangle", "rotate": 180}, "show": ["sides", "vertices"]}], point="Turning does not change the shape. It still has 3 straight sides and 3 corners, so it is a triangle.",
            say="“Is it still a triangle? How do you know?”", student="“I know this is a triangle because it has 3 corners.”", ell="Turn your hand: “turn.”",
            tier2="Turn a real tile slowly.", watch="Saying no. Response: “Count the corners with me. Still 3. Turning does not change the corners.”"),
    ],
    "wedo": [
        _gd(intro="Here is my circle. Find a shape the same.", steps=["Look at my shape: round.", "Find another round shape.", "Say why it is the same."],
            tools=S("circle", "triangle"), point="Same shape, different color. Both are round with no corners, so both are circles.", say="“Why is it the same?”",
            student="“It is the same because it is round.”", ell="Frame: “It is the same because ___.”", tier2="Lay the tiles on top of each other.",
            watch="Choosing by color. Response: “Same color is not same shape. Is it round like mine?”"),
        _gd(intro="Here is my triangle. Find a shape that is different.", steps=["Look at my shape: 3 corners.", "Find a shape with no corners.", "Say why it is different."],
            tools=S("triangle", "circle"), point="A circle is a different shape from a triangle because it is round and has no corners.", say="“Why is it different?”",
            student="“It is different because it is round.”", ell="Frame: “It is different because ___.”", tier2="Feel the corners and the round edge.",
            watch="Choosing the thin triangle. Response: “Count its corners: 3. So it is a triangle too, just thin.”"),
        _gd(intro="Sort the shapes: circles and triangles.", steps=["Take a shape.", "Round or 3 corners?", "Put it in the right hoop."],
            tools=S("circle", "triangle"), point="Sort by shape: round with no corners goes with circles; 3 corners goes with triangles.", say="“Where does it go? How do you know?”",
            student="“These shapes have been sorted by shape.”", ell="Point to each hoop label as you name it.", tier2="Only 4 shapes to sort.",
            watch="Sorting by color. Response: “Color does not matter here. Round or corners?”"),
        _gd(intro="Sort the shapes: big and small.", steps=["Take a shape.", "Big or small?", "Put it in the right group."],
            tools=S("circle", "triangle"), point="Sort the same shapes a new way, by size. A small circle is still a circle: it is still round.", say="“Are they still circles? How do you know?”",
            student="“These shapes have been sorted by size.”", ell="Show big and small with your arms.", tier2="Compare 2 shapes at a time.",
            watch="Thinking a small circle is not a circle. Response: “Is it round? Yes. Size does not change the shape. A small circle.”"),
    ],
    "youdo": [
        _gd(intro="Look at the shapes. Which one is different?", steps=["Look at each shape.", "3 corners or round?", "Circle the different one."],
            tools=S("triangle", "circle"), point="The circle is different because it is round with no corners; the others have 3 corners.", ell="Frame: “It is different because it is round.”", tier2="Use real tiles to compare.",
            tell="“Look at corners, not color.”", watch="Circling the blue triangle. Response: “Count its corners: 3. So it is a triangle like the others.”"),
        _gd(intro="Match the shapes that are the same.", steps=["Look at a shape.", "Find the same shape.", "Draw a line."],
            tools=S("circle", "triangle"), point="Match by shape, not color or turn: round goes with round; 3 corners goes with 3 corners.", ell="Frame: “It is the same because ___.”", tier2="Match real tiles first.",
            tell="“Same shape. The color can be different.”", watch="Matching by color. Response: “Round or corners?”"),
        _gd(intro="Look at the shapes. Which ones are triangles?", steps=["Look at each shape.", "Count the corners.", "Color the triangles."],
            tools=S("triangle", "right triangle", "circle"), point="★★ Any shape with 3 straight sides and 3 corners is a triangle, thin or turned.", ell="Frame: “This shape is a triangle.”",
            tier2="Count corners with a finger.", tell="“Some triangles are thin or turned.”", watch="Missing the thin one. Response: “Count its corners: 3. Count its sides: 3. A triangle.”"),
        _gd(intro="Draw a small triangle.", steps=["Draw 3 straight sides.", "Make it small.", "Check: 3 corners."],
            tools=S("triangle"), point="★★★ A triangle can be any size. Small or big, it has 3 straight sides and 3 corners.", ell="Frame: “My triangle is small.”", tier2="Join 3 dots close together.",
            tell="“Small, with 3 straight sides.”", watch="Drawing a circle. Response: “A triangle has corners. Join 3 dots with straight lines.”", reveals="Draws a triangle to a size. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Look at this shape. Is it a triangle?", steps=["Count the corners: 3.", "Say: “Yes. It has 3 straight sides and 3 corners.”"],
            tools=[{"k": "shapes2d", "shape": {"name": "right triangle", "rotate": 90}, "show": ["sides", "vertices"]}],
            point="Say why it is a triangle: 3 straight sides and 3 corners. Turning does not change the shape.", reveals="Says yes and names a property. Note who says no because it is turned.",
            ell="Frame: “I know because ___.”", tier2="Allow a real tile to turn.",
            watch="Saying no. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(3), _E[1], _E[0], w.count("chick", 3, [1, 2, 3], when="last week")])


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


SV = lambda *names, **k: {"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"], **k}
PB = lambda *pieces: {"k": "patternblocks", "set": "blocks", "pieces": list(pieces)}
_add26(L, {
    "prereq": [
        (None, _S(["Put a circle tile and a triangle tile on the table.", "Run a finger around each edge.", "Count the corners: the triangle has 3."],
                  ["Draw a dot on each corner.", "3 dots: circle that shape."], "“A triangle has 3 corners. A circle has none.”", [SV("circle", "triangle", hideNames=True)])),
        (None, _S(["Put the small circle on top of the big circle.", "The big one sticks out all around."], ["Draw around both circles.", "Point to the bigger drawing."],
                  "“The big circle sticks out all around.”", [{"k": "shapes2d", "shapes": ["circle", "circle"]}, {"k": "compare", "a": 2, "b": 1, "towers": False}])),
    ],
    "ido": [
        (None, _S(["Tip 5 tiles on a tray: circles and triangles.", "Feel each edge: round or corners?", "Put round ones on one side, corner ones on the other."],
                  ["Draw a ring around each circle.", "Dot the 3 corners of each triangle."], "“Round: a circle. 3 corners: a triangle. Color does not change the shape.”",
                  [SV("circle", "triangle", "right triangle", "circle", {"name": "triangle", "rotate": 180})])),
        (None, _S(["Hold a triangle tile with the point up.", "Turn it slowly until the point is down.", "Count the corners again: 3."],
                  ["Draw the triangle point down.", "Dot the 3 corners and count them."], "“Turning does not change the corners. Still 3. Still a triangle.”",
                  [SV({"name": "triangle", "rotate": 180}, "triangle")])),
    ],
    "wedo": [
        (None, _S(["Hold the blue circle next to the yellow circle.", "Run a finger around both: round, no corners."], ["Draw both circles.", "Color them different colors."],
                  "“Different color, same shape: both are circles.”", [SV("circle", "circle", "triangle", "right triangle")])),
        (None, _S(["Hold the red triangle.", "Feel each tile on the tray for corners.", "The circle has no corners: it is different."],
                  ["Draw the triangle and the circle.", "Dot the corners: 3 and 0."], "“The circle is different because it is round.”",
                  [SV("triangle", {"name": "triangle", "rotate": 180}, "circle")])),
        (None, _S(["Lay out 2 hoops: a circle card and a triangle card.", "Take a tile, feel the edge, put it in its hoop."],
                  ["Draw 2 big rings.", "Draw each shape in the right ring: 2 circles, 2 triangles."], "“Round goes here. 3 corners go here. Sorted by shape.”",
                  [SV("circle", "triangle", "circle", "right triangle")])),
        (None, _S(["Put the 4 tiles in a line.", "Put each small one on a big one: the big one sticks out.", "Make a big group and a small group."],
                  ["Draw a big box and a small box.", "Draw each shape in the right box."], "“A small circle is still a circle. Sorted by size.”",
                  [{"k": "shapes2d", "shapes": ["circle", "triangle", "triangle", "circle"]}])),
    ],
    "youdo": [
        (None, _S(["Put the 4 tiles in a row.", "Touch each one: corners or round?", "Take out the round one: the circle."], ["Dot the corners on each shape.", "The shape with 0 dots is different."],
                  "“3 have corners. The circle has none. It is different.”", [SV("triangle", {"name": "triangle", "rotate": 180}, "circle", "right triangle")])),
        (None, _S(["Put each tile on top of a shape on the page.", "Round on round, corners on corners."], ["Dot the corners on each shape.", "Join the shapes with the same dots."],
                  "“Same shape. The color can be different.”", [SV("circle", "triangle", {"name": "triangle", "rotate": 180}, "circle")])),
        (None, _S(["Feel each tile: count its corners.", "Put the tiles with 3 corners together: 3 tiles."], ["Dot the corners on each shape.", "Color every shape with 3 dots."],
                  "“3 corners: a triangle, thin or turned. There are 3 triangles.”", [SV("triangle", "circle", {"name": "triangle", "rotate": 180}, "right triangle", "circle")])),
        (None, _S(["Lay 3 short sticks to make a small triangle.", "Count the corners: 3."], ["Draw 3 dots close together.", "Join them with straight lines."],
                  "“3 straight sides, 3 corners. Small is fine.”", [SV("triangle"), PB("triangle")])),
    ],
    "exit": [
        (None, _S(["Give the child a triangle tile turned on its side.", "Touch and count the corners: 3."], ["Draw the shape.", "Dot its 3 corners."],
                  "“Turned on its side, it is still a triangle: 3 corners.”", [SV({"name": "right triangle", "rotate": 90})])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each finger.", "The last number is how many: 3."],
          point="One number for each finger. The last number we say is how many.", ell="Frame: “There are 3 fingers.”", tier2="Show 3 fingers and count them together.",
          watch="Counting a finger twice. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 3, "hide": True}],
          support=_S(["Hold up 3 fingers.", "Touch each one and count: 1, 2, 3."], ["Draw 3 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 3.”", [{"k": "fingers", "n": 3}, {"k": "dotcards", "n": 3}])),
    _gd26(intro="In this box we find the mistake in the pattern.", steps=["Say the pattern: cat, dog, cat, dog ...", "Find where it goes wrong.", "Circle the dog that should be a cat."],
          point="An AB pattern repeats: cat, dog, cat, dog. The 5th picture should be a cat.", ell="Say it like a song and clap each picture.", tier2="Lay out cat and dog cards and say them.",
          watch="Circling the first dog. Response: “Say it again: cat, dog, cat, dog, cat ...”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 0, "items": "objects", "mistake": 5}],
          support=_S(["Lay out red, blue, red, blue, blue, red cubes.", "Say the colors. Find the wrong cube: the second blue."], ["Draw the pattern with letters A, B.", "Ring the one that breaks it."],
                     "“Cat, dog, cat, dog, cat. The 5th one is wrong.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 0, "items": "colors", "mistake": 5}])),
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2.", "Circle 2."],
          point="We can see 2 dots at once. Count to check: 1, 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
          watch="Circling 3. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 2}],
          support=_S(["Put a counter on each dot.", "Count: 1, 2."], ["Draw 2 dots.", "Check off each one as you count."], "“The last number tells how many: 2.”",
                     [{"k": "dotcards", "n": 2}, {"k": "numcards", "from": 1, "to": 3}])),
    _gd26(intro="In this box we count the chicks.", steps=["Touch each chick.", "Count: 1, 2, 3.", "Circle 3."],
          point="One number for each chick. The last number is how many: 3.", ell="Frame: “There are 3 chicks.”", tier2="Put a counter on each chick.",
          watch="Counting a chick twice. Response: “Touch each chick once.”", tools=[{"k": "counters", "n": 3, "color": "yellow"}],
          support=_S(["Put a counter on each chick.", "Move each one as you count: 1, 2, 3."], ["Draw 3 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 3.”", [{"k": "counters", "n": 3, "color": "yellow"}, {"k": "numcards", "from": 1, "to": 3}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SV = lambda *s, **k: b.S2(*s, show=["sides", "vertices"], **k)
_TRI = [[[0, 0], [4, 0], [2, 3]]]
_SRT = lambda items: b.SORT(items, ["circles", "triangles"], answers=["circles" if i.startswith("circle") else "triangles" for i in items])
set_best(L, {
    "warm": [
        [b.FG(3, hide=True), b.DC(3, "dice"), b.FD(3, "fingers")],
        [b.PAT("AB", repeats=3, blanks=0, items="objects", mistake=5), b.PAT("AB", repeats=3, blanks=0, items="colors", mistake=5)],
        [b.DC(2), b.FD(2, "dice"), b.NC(1, 3)],
        [b.CM(3, "counter", "line"), b.CN(3, color="yellow"), b.NC(1, 3)],
    ],
    "prereq": [
        [_SV("circle", "triangle", hide=True), b.GB(_TRI, show=["sides"]), b.PB(["triangle"])],
        [b.S2("circle", "circle"), b.ML(2, 1, mode="lengths")],
    ],
    "ido": [
        [_SV("circle", "triangle", "right triangle", "circle", {"name": "triangle", "rotate": 180}), _SRT(["circle", "triangle", "right triangle", "circle", "triangle"]), b.HUNT(["clock", "pizza slice", "plate", "sign"], ["circle", "triangle"], mode="2d")],
        [_SV({"name": "triangle", "rotate": 180}, "triangle"), b.GB([[[0, 3], [4, 3], [2, 0]]], show=["sides"]), b.PB(["triangle"])],
    ],
    "wedo": [
        [_SV("circle", "circle", "triangle", "right triangle"), b.HUNT(["plate", "clock", "pizza slice"], ["circle"], mode="2d", ask="circle")],
        [_SV("triangle", {"name": "triangle", "rotate": 180}, "circle"), _SRT(["triangle", "triangle", "circle"])],
        [_SRT(["circle", "triangle", "circle", "right triangle"]), _SV("circle", "triangle", "circle", "right triangle"), b.HUNT(["plate", "sign", "clock", "pizza slice"], ["circle", "triangle"], mode="2d")],
        [b.SORT(["big circle", "big triangle", "small triangle", "small circle"], ["big", "small"], answers=["big", "big", "small", "small"]), b.S2("circle", "triangle", "triangle", "circle")],
    ],
    "youdo": [
        [_SV("triangle", {"name": "triangle", "rotate": 180}, "circle", "right triangle"), _SRT(["triangle", "triangle", "circle", "right triangle"])],
        [_SV("circle", "triangle", {"name": "triangle", "rotate": 180}, "circle"), b.ML(2, 2, "circle", "triangle")],
        [_SV("triangle", "circle", {"name": "triangle", "rotate": 180}, "right triangle", "circle"), _SRT(["triangle", "circle", "triangle", "right triangle", "circle"])],
        [b.GB([[[0, 0], [2, 0], [1, 2]]], show=["sides"]), _SV("triangle"), b.PB(["triangle"])],
    ],
    "exit": [
        [_SV({"name": "right triangle", "rotate": 90}), b.GB([[[0, 0], [0, 3], [3, 0]]], show=["sides"]), b.PB(["triangle"])],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(3), b.DC(3, "dice")), (b.PAT("AB", repeats=3, blanks=0, items="colors", mistake=5), b.PAT("AB", repeats=3, blanks=0, items="objects", mistake=5)),
             (b.CN(2, color="red"), b.DC(2)), (b.CN(3, color="yellow"), b.NC(1, 3))],
    "prereq": [(b.PB(["triangle"]), _SV("circle", "triangle", hide=True)), (b.S2("circle", "circle"), b.S2("circle", "circle"))],
    "ido": [(_SRT(["circle", "triangle", "right triangle", "circle", "triangle"]), _SV("circle", "triangle", "right triangle", "circle", {"name": "triangle", "rotate": 180})),
            (b.PB(["triangle"]), _SV({"name": "triangle", "rotate": 180}, "triangle"))],
    "wedo": [(b.PB(["triangle"]), _SV("circle", "circle", "triangle", "right triangle")), (b.PB(["triangle"]), _SV("triangle", {"name": "triangle", "rotate": 180}, "circle")),
             (_SRT(["circle", "triangle", "circle", "right triangle"]), _SV("circle", "triangle", "circle", "right triangle")),
             (b.SORT(["big circle", "big triangle", "small triangle", "small circle"], ["big", "small"], answers=["big", "big", "small", "small"]), b.S2("circle", "triangle", "triangle", "circle"))],
    "youdo": [(_SRT(["triangle", "triangle", "circle", "right triangle"]), _SV("triangle", {"name": "triangle", "rotate": 180}, "circle", "right triangle")),
              (b.ML(2, 2, "circle", "triangle"), _SV("circle", "triangle", {"name": "triangle", "rotate": 180}, "circle")),
              (_SRT(["triangle", "circle", "triangle", "right triangle", "circle"]), _SV("triangle", "circle", {"name": "triangle", "rotate": 180}, "right triangle", "circle")),
              (b.GB([[[0, 0], [2, 0], [1, 2]]], show=["sides"]), _SV("triangle"))],
    "exit": [(b.PB(["triangle"]), _SV({"name": "right triangle", "rotate": 90}))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 3, 'hide': True}),
        dict(mode='point', prompt='Point to the mistake.', answer=5, at=5, correct_when='Points to the 5th picture (a dog; it should be a cat)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 0, 'mistake': 5, 'repeats': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'dotcards', 'n': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many chicks.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'countmat', 'n': 3, 'kind': 'counter', 'layout': 'line'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the triangle (right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle'], 'show': ['sides', 'vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the big circle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the circle on the right', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle']}),
    ],
    "ido": [
        dict(mode='say', prompt='What do you notice about the shapes?', frame='It is ___.', correct_when='Says it (or points while the adult says it): there are circles and triangles; they are different sizes, colors and turns', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'right triangle', 'circle', {'name': 'triangle', 'rotate': 180}], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a triangle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes. “It has 3 straight sides and 3 corners.”', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 180}, 'triangle'], 'show': ['sides', 'vertices']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to a shape the same as mine.', correct_when='Points to the yellow circle: “It is the same because it is round.”', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'triangle', 'right triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to a shape that is different.', correct_when='Points to the circle: “It is different because it is round. It has no corners.”', tool={'k': 'shapes2d', 'shapes': ['triangle', {'name': 'triangle', 'rotate': 180}, 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: circles in the circle hoop; triangles in the triangle hoop', tool={'k': 'sorter', 'items': ['circle', 'triangle', 'circle', 'right triangle'], 'groups': ['circles', 'triangles'], 'answers': ['circles', 'triangles', 'circles', 'triangles']}),
        dict(mode='sort', prompt='Put each one in its group.', groups={'big': ['big circle', 'big triangle'], 'small': ['small triangle', 'small circle']}, correct_when='Moves or points each one to its group: big: big circle, big triangle; small: small triangle, small circle', tool={'k': 'sorter', 'items': ['big circle', 'big triangle', 'small triangle', 'small circle'], 'groups': ['big', 'small'], 'answers': ['big', 'big', 'small', 'small']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape that is different.', answer=3, at=3, correct_when='Points to the circle (3rd)', tool={'k': 'shapes2d', 'shapes': ['triangle', {'name': 'triangle', 'rotate': 180}, 'circle', 'right triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['circle', 'circle'], ['triangle', 'triangle']], correct_when='Moves or points each one to its match: circle to circle; triangle to triangle', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', {'name': 'triangle', 'rotate': 180}, 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to all the triangles.', correct_when='Points to the 3 triangles (1st, 3rd, 4th)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', {'name': 'triangle', 'rotate': 180}, 'right triangle', 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show a small triangle.', correct_when='Builds it: a small triangle: 3 straight sides, 3 corners', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [2, 0], [1, 2]]], 'show': ['sides']}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a triangle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes: “It has 3 straight sides and 3 corners.” (Turning does not change the ...', tool={'k': 'shapes2d', 'shapes': [{'name': 'right triangle', 'rotate': 90}], 'show': ['sides', 'vertices']}),
    ],
})
