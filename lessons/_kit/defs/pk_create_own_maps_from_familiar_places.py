"""PK4 · Create own maps from familiar places (WRM Reception Summer Block 5 Step 10).
Sources: the teaching slides (Rashid draws a map of the trip to school on a blank road, built up in order: first the
house, next some trees, then the park, finally the school; Your turn: draw a simple map of your own route to school),
the step page (notes and guidance, key questions "Where does the ___ go?" and "Where did you find the treasure?",
sentence stems "First, I need to ...", "Go straight until you get to the ___.", "The ___ is next to the ___.",
adult-led learning: a classroom map from photographs, treasure maps (X marks the spot), a map of one room at home) and
its Guide D teaching guide. All pictures are redrawn; the child is renamed Sara and the trees are palm trees (Qatar)."""
from lessons import _gd
from defs._pk_a import dice, frame, numcards
from defs._pk_b3 import shape
from defs._pk_b10 import V, road, room, scene, side, stack, caption, opts, land, drawbox

F = lambda s: frame(s, pad=10)
WAY = [("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")]


def _road(stops, W=600, H=240, **k):
    return road(stops, W, H, **k)


def MAPG(items, cols=8, rows=5, goal=None):
    """the grid map tool as this problem's picture map: each (name, fx, fy, size) goes in the square at the same place
    (a word card), and a bug starts in the bottom-left corner to walk to things ("next to")."""
    sq = lambda fx, fy: [min(cols - 1, int(fx * cols)), rows - 1 - min(rows - 1, int(fy * rows))]
    its = [sq(fx, fy) + [n] for n, fx, fy, *_ in items if n and n != "x"]
    d = {"k": "gridmap", "cols": cols, "rows": rows, "items": its, "start": [0, 0], "mode": "arrows"}
    xs = [sq(fx, fy) for n, fx, fy, *_ in items if n == "x"]
    if xs: d["goal"] = xs[0]
    return d


def ROAD(stops, gap_at=(), rows=3):
    """the grid map tool as this problem's route map: the stops in order along a road (the middle row), "up" stops
    above it and "down" stops below (rows=1: all on the path); a bug starts at the first stop and Follow the route
    walks it to the last. gap_at / None: the empty place to draw."""
    n = len(stops)
    st = [(s, "up") if not isinstance(s, tuple) else s for s in stops]
    its = [[2 * i, (2 if side == "up" else 0) if rows == 3 else 0, k] for i, (k, side) in enumerate(st) if k and k != "gap" and i not in gap_at]
    return {"k": "gridmap", "cols": 2 * n - 1, "rows": rows, "items": its, "start": [0, 1 if rows == 3 else 0], "face": "right",
            "mode": "arrows", "route": f"{2 * n - 2} right"}


L = dict(
    id="PK_Create_own_maps_from_familiar_places", warm_h=30, check_h=46,
    tools=["gridmap", "grid", "numbertrack", "counters"],
    grade="PK4",
    title="Create own maps from familiar places",
    ican="I can draw a map of a place I know.",
    ccss="",
    wrm="WRM Reception · Summer Block 5 · Step 10",
    warm_domains=["Number", "Shape"],
    prereq=[
        dict(q=f'Circle the model that matches the map.{V(stack(caption(scene([("tree", .25, .4, 80), ("pond", .7, .6, 110)], W=260, H=160), "map", fs=22), side(F(scene([("pond", .25, .6, 110), ("tree", .72, .4, 80)], W=200, H=130, style="model")), F(scene([("tree", .25, .4, 80), ("pond", .7, .6, 110)], W=200, H=130, style="model")), gap=20), gap=14))}',
             a="the model on the right (the tree is on the left, the pond on the right)", slide="Circle the model that matches the map."),
        dict(q=f'Sara walks from the house to school. Circle what comes first.{V(stack(_road([("house", "up"), ("school", "up")], W=300, H=200, start=True), side(F(land("house", 100)), F(land("school", 100)), gap=30), gap=14))}',
             a="the house, on the left (Sara leaves the house first, then goes to school)", slide="Sara walks from the house to school. Circle what comes first."),
    ],
    intro=dict(
        vocab=[("map", "a picture that shows where places are"), ("route", "the way you go"), ("first, next", "the order we pass things")],
        svg=_road(WAY, W=560, H=220),
        rule="A map shows the way we go. We draw what we pass, in order.",
        stem="First, I pass the ___. Next, I pass the ___.",
    ),
    ido=[
        dict(prompt="Find the house. Sara starts here.",
             svg=_road([("house", "up"), (None, "down"), (None, "down"), (None, "up")], W=640, H=260),
             a="the house goes at the start of the road",
             notes="SAY: 'Sara walks to school. Sara draws a map of the way to school.' Point to the road: 'This is the road.' "
                   "Draw a house at the start. SAY: 'First, Sara leaves the house.' Children trace the road with a finger from the house."),
        dict(prompt="Show the trees, the park, then the school.", svg=_road(WAY, W=640, H=260),
             a="house, palm trees, park, school, in that order",
             notes="Add each place in order as you say it: 'Next, Sara passes the trees. Then, Sara passes the park. Finally, Sara gets to school.' "
                   "Point along the road each time. All say: 'First the house, next the trees, then the park, finally the school.'"),
    ],
    wedo=[
        dict(prompt="1. Find what Sara passes first. 2. Find what is next.", svg=_road(WAY, W=640, H=260),
             a="first the palm trees, next the park",
             notes="A child walks a finger along the road from the house. ASK: 'What does Sara pass first?' (the trees) 'Next?' (the park) 'Where does the road end?' (school). "
                   "All say: 'First, I pass the trees. Next, I pass the park.'"),
        dict(prompt="Find the carpet on our class map.",
             svg=room([("table", .25, .3, 80), ("shelf", .78, .2, 80), ("carpet", .7, .52, 90)], W=460, H=320, write=True),
             a="the pink carpet, next to the door (as in our classroom)",
             notes="Show big paper shaped like the classroom with the door and windows drawn. Show a photo of the carpet. ASK: 'Where is our carpet? Is it next to the door?' "
                   "A child puts the photo on the map. Do the same for the tables and the book shelf. SAY: 'The carpet is next to the door.'"),
        dict(prompt="Find the treasure. Look for the X.",
             svg=scene([("palm", .18, .35, 90), ("x", .45, .35, 50), ("bush", .78, .35, 80), ("park", .3, .78, 100), ("house", .78, .76, 80)], W=520, H=320),
             a="next to the palm tree. “The treasure is next to the tree.”",
             notes="Hide 'treasure' (a box of shells) in the outdoor area, next to a tree. Show the treasure map. ASK: 'What does X show?' (where the treasure is) "
                   "'What is next to the X?' (the tree). Follow the map outside and find it. All say: 'X marks the spot. The treasure is next to the tree.'"),
        dict(prompt="Draw the shop next to the park.",
             svg=_road([("house", "up"), ("palms", "down"), ("park", "down"), ("shop", "up"), ("school", "up")], W=640, H=260, gap_at=(3,)),
             a="in the dashed box, next to the park",
             notes="SAY: 'Today Sara also passes a shop. The shop is next to the park.' A child points to the dashed box. Draw the shop there together. "
                   "ASK: 'What does Sara pass now? First?' Children say the whole route: house, trees, park, shop, school."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the way from the house to the school.", svg=_road([("house", "up"), ("palms", "down"), ("school", "up")], W=380, H=280, trace=True),
             a="a line traced along the road from the house to the school"),
        dict(stars=1, prompt="Circle what Sara passes first.", svg=_road([("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")], W=380, H=280, write=True, start=True),
             a="the palm trees (first after the house)"),
        dict(stars=2, prompt="Draw the park next to the trees.", svg=_road([("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")], W=380, H=280, gap_at=(2,)),
             a="a park (swings or a slide) drawn in the dashed box next to the trees"),
        dict(stars=3, prompt="Draw your house and your school on the map.", svg=_road([(None, "up"), (None, "down"), (None, "up")], W=380, H=280, gap_at=(0, 2)),
             a="the child's house at the start and the school at the end; any place they pass in the middle"),
    ],
    exit=[
        dict(prompt="Draw the way from the house to the school.",
             svg=_road([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")], W=380, H=260, trace=True), work="",
             a="a line traced along the road from the house to the school"),
        dict(prompt="Circle what you pass first.",
             svg=_road([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")], W=380, H=260, write=True, start=True), work="",
             a="the shop. “First, I pass the shop. Next, I pass the trees.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Count the dots. Circle the number.{V(stack(dice(6, s=120), numcards([5, 6, 7], w=64, h=76, fs=50, gap=22, write=False), gap=18))}',
         a="6", slide="Count the dots. Circle the number.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>square</b>.{V(stack(opts(shape("circle", 90), shape("tri", 90), gap=24), opts(shape("square", 90), first=2), gap=18))}',
         a="the square (at the bottom)", slide="Circle the square.", strand="Shape", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will draw a map of a place."

# ---------- Guide D (Reception Sum B5 Step 10), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 10 · Create own maps from familiar places"
L["guide_url"] = "https://drive.google.com/file/d/1oD3wb86x1SNUhKp1vB69NLchYK2cLNQ2/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We draw a simple map of a real place we know, marking the places we pass in order: “First, I pass the ___. Next, I pass the ___.”</p>
<div class="dnm"><b>Do not miss:</b> map a place children really know and can see. Talk the route first, then draw.</div>
<h4>Key model</h4><p>A road across the page: add each place in order (house, trees, park, school).</p>
<h4>Avoid</h4><p>Scale, keys and compass directions. Correcting how neat the drawing is: protect the places and their order.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: counting dots, naming shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Match a map to its model (last lesson).</li><li>Say what comes first: the house or the school.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot talk through a route, do not ask them to draw it. Walk and talk the route first, or build it as a model.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>map</b> = a picture that shows where places are</li><li><b>route</b> = the way you go</li><li><b>first, next</b> = the order we pass things</li></ul>
<h4>Teacher words</h4><ul><li>“What do you pass first? Next? Last?”</li><li>“Where does the ___ go?”</li><li>“Where did you find the treasure?”</li></ul>
<h4>Routine</h4><p>See it, say it (first, next), draw it on the road, tell a friend.</p>
<h4>Resources</h4><p>Big paper with a road drawn on it, crayons, photos of the classroom areas, a classroom outline with the door and windows marked, a treasure box to hide outside.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Draw the road. First, the house at the start.</li><li>Add the trees, the park and the school in order.</li><li>Say the route with first, next, then, finally.</li></ol>
<h4>Watch for</h4><ul><li><b>Places in no order:</b> “What comes first? Then what?” Number them 1, 2, 3.</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Read Sara's map, place photos on a classroom map, follow a treasure map outside (X marks the spot), add a shop to the route.</p>
<h4>Watch for</h4><ul><li><b>Draws from imagination:</b> “Draw the way you really go. What do you pass?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Children walk a finger along the road before they draw. Crayons on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: follow a route and say what comes first. Leave the ★★★ own map for an adult to scribe the words.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child walks a finger along the map and says what comes first and next.</li><li>Ask: “Where is the shop?” Listen for “next to the ___”.</li></ul>
<h4>Show call</h4><p>Swap maps. “Follow your friend's map. What do you pass first?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“First, I pass the ___.” “Next, I pass the ___.” “The ___ is next to the ___.”</p><h4>Support</h4><p>The road is already drawn. Use photos of real places to stick on before drawing.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 10 slides and adult-led ideas (a map of the way to school, a classroom map from photos, treasure maps, a map of a room at home). Books: Pirates Love Underpants, My Map Book.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.",
    steps=["Read each box aloud.", "Children point first.", "Then they circle.", "Check the answers together."],
    point="Warm-up is review, not new learning. Box 1 is easier. Box 2 is harder.",
    tier2="Touch each dot as you count. Trace each shape with a finger and count the sides.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we match a map to a model.",
        steps=["Find the tree on the map: on the left.", "Look at each model.", "Find the tree on the left.", "Circle that model."],
        tools=[dict(MAPG([("tree", .25, .4), ("pond", .7, .6)], 4, 3), label="Grid map: the map")],
        point="A model matches the map when each thing is in the same place: the tree is next to the pond.", say="“Where is the tree on the map? Where is it on this model?”", ell="Frame: “The tree is next to the pond.”",
        tier2="Put a real toy tree and a blue plate on a tray to match the map.",
        watch="Circling the first model. Response: “Is the tree in the same place? Look at what it is next to.”"),
    _gd(intro="In this problem we say what comes first.",
        steps=["Say: “I leave my house. I go to school.”", "What do I do first?", "Circle the house."],
        tools=[{"k": "numbertrack", "from": 1, "to": 2}],
        point="Events have an order. We leave the house before we get to school, so the house is first.", say="“What comes first? How do you know?”", ell="Hold up 1 finger: “first”. Frame: “First, I leave my house.”",
        tier2="Act it: walk from a “house” mat to a “school” mat.",
        watch="Circling the school. Response: “Where are you in the morning, before school? That comes first.”",
        stuck="Gate: if a child cannot order 2 events, walk and talk a short route before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: map, route, first and next.", point="A map shows the way we go. We draw what we pass, in order.",
                       ell="Pre-teach 3 words: map (hold up paper), route (walk a finger along a path), first and next (hold up 1, then 2 fingers).",
                       student="“First, I pass the ___. Next, I pass the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Walk the real route from the gate to the class before drawing it.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we start Sara's map. First, the house.",
        steps=["Point to the road.", "Draw the house at the start.", "Say: “First, Sara leaves the house.”"],
        tools=[ROAD([("house", "up"), (None, "down"), (None, "down"), (None, "up")])],
        point="A route map starts where we start. Sara starts at the house, so it goes at the start of the road.", say="“First, Sara leaves the house. Where does the house go? Why?”", student="“First, the house.”",
        ell="Hold up 1 finger for first.", tier2="Put a toy house at the start of a paper road.",
        watch="Drawing the house in the middle. Response: “Where does Sara start? The start of the road.”"),
    _gd(intro="In this problem we add what Sara passes, in order.",
        steps=["Say: “Next, the trees.” Draw them.", "Say: “Then, the park.” Draw it.", "Say: “Finally, the school.” Draw it.", "Point along the road and say all 4."],
        tools=[ROAD(WAY)],
        point="Draw each place in the order we pass it, so the map shows the real way.", say="“Next ... then ... finally ... How do you know what comes next?”", student="“First the house, next the trees, then the park, finally the school.”",
        ell="Fingers 1, 2, 3, 4 with first, next, then, finally.", tier2="Give 4 photo cards to put in order on the road.",
        watch="Putting the school before the park. Response: “Walk it. Which do we get to first?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read Sara's map. What does Sara pass first?",
        steps=["Start at the house.", "Walk a finger along the road.", "Say the first place: the trees.", "Say the next place: the park."],
        tools=[ROAD(WAY)],
        point="Read a route map in order from the start: the first place after the house is first.", say="“What does Sara pass first? How do you know?”", student="“First, I pass the trees. Next, I pass the park.”",
        ell="Frame: “First, I pass the ___.”", tier2="Move a toy person along the road and stop at each place.",
        watch="Saying the house is passed first. Response: “Sara starts at the house. What do we pass after it?”"),
    _gd(intro="In this problem we make a map of our classroom.",
        steps=["Point to the door on the map.", "Show the carpet photo.", "Ask: “Where is the carpet in our room?”", "Put the photo on the map."],
        tools=[{"k": "grid", "cols": 8, "rows": 6}],
        point="A map of our room puts things where they really are: the carpet is next to the door.", say="“Where does the carpet go? How do you know?”", student="“The carpet is next to the door.”",
        ell="Point to the real carpet, then the map. Frame: “The ___ is next to the ___.”", tier2="Stand by the real carpet, then point on the map.",
        watch="Putting the carpet anywhere. Response: “Look at our room. What is the carpet next to? Put it there on the map.”"),
    _gd(intro="In this problem we follow a treasure map. X marks the spot.",
        steps=["Find the X.", "Say what is next to the X: the tree.", "Go to the real tree.", "Find the treasure."],
        tools=[MAPG([("palm", .18, .35), ("x", .45, .35), ("bush", .78, .35), ("park", .3, .78), ("house", .78, .76)], 6, 4)],
        point="A map helps someone find a place: the X shows where, next to the palm tree.", say="“Where did you find the treasure? How did the map help?”", student="“The treasure is next to the tree.”",
        ell="Say and point: “X marks the spot.”", tier2="Walk with an adult holding the map; stop at each place.",
        watch="Going to the bush. Response: “Look at the map. What is next to the X?”"),
    _gd(intro="In this problem we add a shop to Sara's map.",
        steps=["Find the park.", "Find the dashed box next to it.", "Draw the shop there.", "Say the whole route."],
        tools=[ROAD([("house", "up"), ("palms", "down"), ("park", "down"), ("shop", "up"), ("school", "up")], gap_at=(3,))],
        point="The shop goes next to the park, because that is where it is on the route.", say="“The shop is next to the park. Where do we draw it? Why?”", student="“House, trees, park, shop, school.”",
        ell="Frame: “The shop is next to the ___.”", tier2="Give a shop photo card to place first.",
        watch="Drawing the shop at the end. Response: “Is it next to the park or next to the school?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we trace the way to school.",
        steps=["Put your pencil on the green dot.", "Follow the dots along the road.", "Stop at the school."],
        tools=[ROAD([("house", "up"), ("palms", "down"), ("school", "up")])],
        point="Follow the road from the start to the end, past each place in order.", ell="Frame: “I go from the house to the school.”", tier2="Trace with a finger first, then the pencil.",
        tell="“Start at the green dot.”",
        watch="Going off the road. Response: “Stay on the road. That is the way Sara walks.”"),
    _gd(intro="In this problem we find what Sara passes first.",
        steps=["Start at the house.", "Walk a finger along the road.", "Stop at the first place.", "Circle it."],
        tools=[ROAD([("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")])],
        point="The first place Sara passes is the one after the house: the palm trees.", ell="Frame: “First, Sara passes the trees.”", tier2="Move a counter along the road.",
        tell="“Start at the house.”",
        watch="Circling the house or the school. Response: “Sara starts at the house. Sara does not pass it. What is next?”"),
    _gd(intro="In this problem we draw the park next to the trees.",
        steps=["Find the trees.", "Find the dashed box next to them.", "Draw the park in the box."],
        tools=[ROAD([("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")], gap_at=(2,))],
        point="★★ Put the park next to the trees, so the map shows the real place.", ell="Frame: “The park is next to the trees.”", tier2="Show a park photo; draw just a swing.",
        tell="“Draw it in the dashed box.”",
        watch="Drawing the park by the school. Response: “Next to the trees. Find the trees first.”"),
    _gd(intro="In this problem we draw our own way to school.",
        steps=["Draw your house in the first box.", "Draw your school in the last box.", "Draw one thing you pass.", "Tell a friend: first, next."],
        tools=[{"k": "grid", "cols": 8, "rows": 4}],
        point="★★★ Draw a real route in the order you pass each place.", ell="Frame: “First, I pass the ___.”", tier2="An adult writes the words the child says beside the drawing.",
        tell="“Draw the way you really go.”",
        watch="Drawing things out of order. Response: “What do you pass first? Draw it first, near your house.”", reveals="Recalls a real route and puts places in order."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw the way from the house to the school.",
        steps=["Start at the house.", "Trace the road with a finger.", "Draw the line to the school."],
        tools=[ROAD([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")])],
        point="A route goes from the start to the end along the road.", reveals="Draws from the house along the road to the school. Note who starts at the school.",
        ell="Frame: “I go from the ___ to the ___.”", tier2="Allow tracing with a finger first.",
        watch="Starting at the school. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we follow a map. What do we pass first?",
        steps=["Start at the house.", "Walk a finger along the road.", "Circle the first thing: the shop.", "Say what comes first and next."],
        tools=[ROAD([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")])],
        point="Follow a map and say the places in order from the start.", reveals="Names the shop, then the trees, then the school. Note who skips or jumbles the order.",
        ell="Frame: “First, I pass the ___. Next, I pass the ___.”", tier2="Allow pointing to each place first.",
        watch="Circling the school. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.heavy("feather", "brick", "right", when="last term"), w.pattern_next(["apple", "pear", "apple", "pear"], ["pear", "apple", "banana"], "apple", when="last month")])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)

_MAP1 = MAPG([("tree", .25, .4), ("pond", .7, .6)], 4, 3)
_add26(L, {
    "prereq": [
        (None, None, _S(["Put a toy tree and a blue plate (the pond) on a tray.", "Put the tree on the left, the pond on the right, like the map.", "Hold the tray next to each model. Which one is the same?"],
                        ["Point to the tree on the map: left.", "Point to the tree on each model.", "Circle the model with the tree on the left."],
                        "“Same place on the map, same place on the model.”", [_MAP1])),
        (None, None, _S(["Put a “house” mat and a “school” mat on the floor.", "Walk from the house to the school.", "Say: “First the house. Next the school.”"],
                        ["Point to the house: 1 finger, first.", "Point to the school: 2 fingers, next."],
                        "“We start at home, so the house is first.”", [{"k": "numbertrack", "from": 1, "to": 2, "marker": 1}])),
    ],
    "ido": [
        (None, None, _S(["Lay a paper road on the floor.", "Put a toy house at the start.", "Stand a toy person on the house: “Sara starts here.”"],
                        ["Point to the start of the road.", "Draw the house there."],
                        "“Sara starts at home, so the house goes at the start.”", [ROAD([("house", "up"), (None, "down"), (None, "down"), (None, "up")])])),
        (None, None, _S(["Put 4 photo cards in a line on the paper road: house, trees, park, school.", "Walk a toy person along and touch each one."],
                        ["Draw each place in order along the road.", "Number them 1, 2, 3, 4."],
                        "“We draw each place in the order we pass it.”", [ROAD(WAY)])),
    ],
    "wedo": [
        (None, None, _S(["Move a toy person from the house along the road.", "Stop at the first place: the trees.", "Move on and stop: the park."],
                        ["Walk a finger along the road on the map.", "Hold up 1 finger at the trees, 2 at the park."],
                        "“After the house, the first place is the trees.”", [ROAD(WAY)])),
        (None, None, _S(["Stand on the real carpet. Look: what is it next to? The door.", "Put the carpet photo on the map next to the door."],
                        ["Point to the door on the map.", "Point to the space next to it.", "Put the carpet there."],
                        "“The map shows our room. The carpet is next to the door, on the map too.”", [{"k": "grid", "cols": 8, "rows": 6}])),
        (None, None, _S(["Hold the map. Find the X.", "Walk to the real palm tree.", "Look next to it for the treasure."],
                        ["Point to the X on the map.", "Point to what is next to the X: the palm tree."],
                        "“The X is next to the palm tree, so the treasure is next to the tree.”", [MAPG([("palm", .18, .35), ("x", .45, .35), ("bush", .78, .35), ("park", .3, .78), ("house", .78, .76)], 6, 4)])),
        (None, None, _S(["Put photo cards on a paper road: house, trees, park, school.", "Put the shop card next to the park."],
                        ["Find the park on the map.", "Draw the shop in the dashed box next to it."],
                        "“The shop is next to the park, so we draw it there.”", [ROAD([("house", "up"), ("palms", "down"), ("park", "down"), ("shop", "up"), ("school", "up")], gap_at=(3,))])),
    ],
    "youdo": [
        (None, None, _S(["Walk a toy car along a paper road from the house to the school."],
                        ["Trace the road with a finger first.", "Then trace the dots with a pencil."],
                        "“The road takes us from the house to the school.”", [ROAD([("house", "up"), ("palms", "down"), ("school", "up")])])),
        (None, None, _S(["Move a counter from the house along the road.", "Stop at the first thing: the trees."],
                        ["Point to the house.", "Walk a finger to the next picture: the trees. Circle them."],
                        "“Sara starts at the house. The first thing Sara passes is the trees.”", [ROAD([("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")])])),
        (None, None, _S(["Put a park photo card next to the trees on a paper road."],
                        ["Find the trees.", "Find the dashed box next to them.", "Draw a swing in the box."],
                        "“The park is next to the trees.”", [ROAD([("house", "up"), ("palms", "down"), ("park", "down"), ("school", "up")], gap_at=(2,))])),
        (None, None, _S(["Make your way to school with toys: a house block, a school block and one thing you pass.", "Walk a toy person along it."],
                        ["Draw your house in the first box.", "Draw your school in the last box.", "Say what you pass first."],
                        "“Your map shows the way you really go, in order.”", [ROAD([("house", "up"), (None, "down"), ("school", "up")])])),
    ],
    "exit": [
        (None, None, _S(["Move a toy person along a paper road from the house to the school."],
                        ["Trace the road with a finger first.", "Then draw the line with a pencil."],
                        "“The road takes us from the house to the school.”", [ROAD([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")])])),
        (None, None, _S(["Move a toy person along a paper road: house, shop, trees, school."],
                        ["Walk a finger along the map.", "Hold up 1 finger at the shop, 2 at the trees."],
                        "“First the shop, next the trees, last the school.”", [ROAD([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")])])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots and circle the number.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 6.", "Circle 6."],
          point="The last number we say tells how many. 6 dots: 2 rows of 3.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice and circling 7. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 6}],
          support=_S(["Put 6 counters on the 6 dots.", "Move each one as you count: 1 to 6.", "Find the card 6."], ["Draw 6 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 6.”", [{"k": "dotcards", "n": 6}, {"k": "numcards", "from": 5, "to": 7}])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Count the sides of each one.", "Circle the shape with 4 sides the same."],
          point="A square has 4 straight sides, all the same length, and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
          support=_S(["Hold a circle, a triangle and a square block.", "Run a finger along each side and count."], ["Draw a square.", "Count its 4 sides."],
                     "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for “heavier”.",
          tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the feather, the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a leaf and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we find what comes next in the pattern.", steps=["Say the pattern: apple, pear, apple, pear.", "Say what comes next: apple.", "Circle the apple."],
          point="An AB pattern repeats: apple, pear, again and again. After pear comes apple.", ell="Clap and say: “apple, pear, apple, pear, apple.”", tier2="Point to each fruit as you say it.",
          watch="Circling the pear or the banana. Response: “What comes after pear? Say it again.”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}],
          support=_S(["Make the pattern with red and green cubes: red, green, red, green.", "Say it. Add the next cube: red."], ["Point to each fruit and say it.", "Say the next one: apple."],
                     "“Apple, pear, apple, pear ... apple comes next.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "colors"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _gm(sec, i):
    return [t for t in b.note_tools(L, sec, i) if t["k"] == "gridmap"][0]


def _mb(sec, i, ask=None, scene="park"):
    """a map of a familiar place: the grid map with its places and road, the same place as a picture scene seen from
    above (planned: the bridge from the real place to its map), then the order along the road on a number track."""
    gm = _gm(sec, i); names = [it[2] for it in gm.get("items", [])]
    return [dict(gm, showRoute=True) if gm.get("route") else gm, b.PS(scene, [[n, "on", "road"] for n in names], ask=ask, above=True, path=[names[0], names[-1]] if len(names) > 1 else None),
            b.NT(1, max(2, len(names)), marker=1)]


def _ms(sec, i, scene="park"):
    gm = _gm(sec, i); names = [it[2] for it in gm.get("items", [])]
    return (b.PS(scene, [[n, "on", "road"] for n in names], above=False), dict(gm, showRoute=True) if gm.get("route") else gm)


_CLASS = b.PS("classroom", [["carpet", "next to", "door"]], ask="next to", above=True)
_HS = b.GMAP(cols=5, rows=3, items=[[0, 2, "house"], [4, 2, "school"]], start=[0, 1], face="right", mode="arrows", route="4 right", showRoute=True)
set_best(L, {
    "warm": [
        [b.DI(6), b.DC(6, "dice"), b.NC(5, 7)],
        [b.S2("circle", "triangle", "square", show=["sides"], hide=True), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
        b.PATB("AB", 2, 1, items="objects", colors=("red", "green")),
    ],
    "prereq": [[_gm("prereq", 0), b.PS("park", [["tree", "next to", "pond"]], ask="left", above=True), b.POS("teddy")],
               [b.SEQ("house to school", 2, ask="first"), b.NT(1, 2, marker=1), _HS]],
    "ido": [_mb("ido", 0, ask="start"), _mb("ido", 1)],
    "wedo": [_mb("wedo", 0, ask="first"), [_CLASS, b.GMAP(cols=8, rows=6, items=[[0, 3, "door"], [1, 3, "carpet"]], char="none"), {"k": "grid", "cols": 8, "rows": 6}],
             [_gm("wedo", 2), b.PS("park", [["treasure", "next to", "palm"]], ask="next to", above=True), b.POS("teddy")], _mb("wedo", 3, ask="next to park")],
    "youdo": [_mb("youdo", 0), _mb("youdo", 1, ask="first"), _mb("youdo", 2, ask="next to trees"),
              [_HS, b.PS("park", [["house", "on", "road"], ["school", "on", "road"]], above=True, path=["house", "school"]), {"k": "grid", "cols": 8, "rows": 4}]],
    "exit": [_mb("exit", 0), _mb("exit", 1, ask="first")],
})
set_support_tools(L, {
    "warm": [(b.CN(6, rows=3, color="red"), b.NC(5, 7)), (b.PB(["square", "triangle"]), b.S2("circle", "triangle", "square", show=["sides"])),
             (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"])), b.PATS("AB", 2, 1, colors=("red", "green"))],
    "prereq": [(b.PS("park", [["tree", "next to", "pond"]], above=False), _gm("prereq", 0)), (b.SEQ("house to school", 2, ask="first"), b.NT(1, 2, marker=1))],
    "ido": [_ms("ido", 0), _ms("ido", 1)],
    "wedo": [_ms("wedo", 0), (b.PS("classroom", [["carpet", "next to", "door"]], above=False), b.GMAP(cols=8, rows=6, items=[[0, 3, "door"], [1, 3, "carpet"]], char="none")),
             (b.PS("park", [["treasure", "next to", "palm"]], above=False), _gm("wedo", 2)), _ms("wedo", 3)],
    "youdo": [_ms("youdo", 0), _ms("youdo", 1), _ms("youdo", 2), (b.PS("park", [["house", "on", "road"], ["school", "on", "road"]], above=False), _HS)],
    "exit": [_ms("exit", 0), _ms("exit", 1)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'dice', 'n': 1, 'value': 6}),
        dict(mode='point', prompt='Point to the square.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the square (at the bottom)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['apple', 'pear'], answer='apple', correct_when='Points to or taps apple: the apple (in the middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the model that matches the map.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the model on the right (the tree is on the left, the pond on the right)', tool={'k': 'gridmap', 'cols': 4, 'rows': 3, 'items': [[1, 1, 'tree'], [2, 1, 'pond']], 'start': [0, 0], 'mode': 'arrows', 'label': 'Grid map: the map'}),
        dict(mode='hold_up', card='picture', prompt='Show the house card or the school card.', choices=['house', 'school'], answer='house', pics={'house': land('house', 84), 'school': land('school', 84)}, correct_when='Shows house: the house (Sara leaves the house first, then goes to school)', tool={'k': 'numbertrack', 'from': 1, 'to': 2, 'marker': 1}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the house.', correct_when='Points to the house goes at the start of the road', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
        dict(mode='build', prompt='Show the trees, the park, then the school.', correct_when='Builds it: house, palm trees, park, school, in that order', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'palms'], [4, 0, 'park'], [6, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to what is next.', correct_when='Points to first the palm trees, next the park', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'palms'], [4, 0, 'park'], [6, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
        dict(mode='point', prompt='Point to the carpet on our class map.', correct_when='Points to the pink carpet, next to the door (as in our classroom)', tool={'k': 'gridmap', 'cols': 8, 'rows': 6, 'items': [[0, 3, 'door'], [1, 3, 'carpet']], 'char': 'none'}),
        dict(mode='point', prompt='Point to the X.', correct_when='Points to next to the palm tree. “The treasure is next to the tree.”', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'items': [[1, 2, 'palm'], [4, 2, 'bush'], [1, 0, 'park'], [4, 0, 'house']], 'start': [0, 0], 'mode': 'arrows', 'goal': [2, 2]}),
        dict(mode='build', prompt='Use a counter on the map to show the shop next to the park.', correct_when='Builds it: in the dashed box, next to the park', tool={'k': 'gridmap', 'cols': 9, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'palms'], [4, 0, 'park'], [8, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use a counter on the map to show the way from the house to the school.', correct_when='Builds it: a line traced along the road from the house to the school', tool={'k': 'gridmap', 'cols': 5, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'palms'], [4, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '4 right', 'showRoute': True}),
        dict(mode='tap', card='picture', prompt='Point to what Sara passes first.', choices=['trees', 'park', 'school'], answer='trees', pics={'trees': land('palms', 84), 'park': land('park', 84), 'school': land('school', 84)}, correct_when='Points to the palm trees (first after the house)', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'palms'], [4, 0, 'park'], [6, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
        dict(mode='build', prompt='Use a counter on the map to show the park next to the trees.', correct_when='Builds it: a park (swings or a slide) drawn in the dashed box next to the trees', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'palms'], [6, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
        dict(mode='build', prompt='Use a counter on the map to show your house and your school on the map.', correct_when="Builds it: the child's house at the start and the school at the end; any place they pass in the ...", tool={'k': 'gridmap', 'cols': 5, 'rows': 3, 'items': [[0, 2, 'house'], [4, 2, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '4 right', 'showRoute': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Show the way from the house to the school with your finger.', correct_when='Moves a finger along the road from the house to the school', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'shop'], [4, 2, 'palms'], [6, 0, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
        dict(mode='tap', card='picture', prompt='Point to what you pass first.', choices=['shop', 'trees', 'school'], answer='shop', pics={'shop': land('shop', 84), 'trees': land('palms', 84), 'school': land('school', 84)}, correct_when='Points to the shop. “First, I pass the shop.”', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'shop'], [4, 2, 'palms'], [6, 0, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
    ],
})
