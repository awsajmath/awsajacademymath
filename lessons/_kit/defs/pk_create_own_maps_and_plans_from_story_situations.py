"""PK4 · Create own maps and plans from story situations (WRM Reception Summer Block 5 Step 11).
Sources: the teaching slides (a map of Red Riding Hood's journey past the trees, the ducks and the wolf; describe the
journey: first, then, next, finally; Your turn: change the ending of Little Red Riding Hood and make a map of where
Red Riding Hood went instead), the step page (notes and guidance, key questions "Where does your map take you?" and
"What is on your map? Describe the route.", sentence stems "I have followed the map and it has led me to ___." and
"Next to the ___ is ___.", adult-led learning: a farm small-world map (What the Ladybird Heard), a Gruffalo map, map
books) and its Guide D teaching guide. All pictures are redrawn. The bear hunt map is our own drawing of a known
journey story (grass, river, mud, forest, cave)."""
from lessons import _gd
from defs._pk_a import grid_of, numcards, pattern, frame
from defs._pk_b10 import V, story_map, story_map2, pat, road, side, stack, caption, opts, land

F = lambda s: frame(s, pad=10)
RRH = ["house", "forest", "ducks", "wolf", "granny"]
HUNT = ["grass", "river", "mud", "forest", "cave"]


def _sm(stops, W=620, H=300, **k):
    return story_map(stops, W, H, **k)


def ROAD(stops, gap_at=(), rows=3):
    """the grid map tool as this problem's route map: the stops in order along a road (the middle row), "up" stops
    above it and "down" stops below (rows=1: all on the path); a bug starts at the first stop and Follow the route
    walks it to the last. gap_at / None: the empty place to draw."""
    n = len(stops)
    st = [(s, "up") if not isinstance(s, tuple) else s for s in stops]
    its = [[2 * i, (2 if side == "up" else 0) if rows == 3 else 0, k] for i, (k, side) in enumerate(st) if k and k != "gap" and i not in gap_at]
    return {"k": "gridmap", "cols": 2 * n - 1, "rows": rows, "items": its, "start": [0, 1 if rows == 3 else 0], "face": "right",
            "mode": "arrows", "route": f"{2 * n - 2} right"}


def PATH(stops):
    """the grid map tool as this problem's story map: the stops in order along one path (None or "gap": the place to draw)."""
    return ROAD([{"granny": "Grandma"}.get(s, s) for s in stops], rows=1)


L = dict(
    id="PK_Create_own_maps_and_plans_from_story_situations", warm_h=30, check_h=46,
    tools=["gridmap", "grid", "numbertrack", "counters"],
    grade="PK4",
    title="Create own maps and plans from story situations",
    ican="I can make a map of a story.",
    ccss="",
    wrm="WRM Reception · Summer Block 5 · Step 11",
    warm_domains=["Number", "Pattern"],
    prereq=[
        dict(q=f'Start at the house. Find what you pass first.{V(road([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")], W=420, H=280, start=True))}',
             a="the shop", slide="Start at the house. Find what you pass first."),
        dict(q=f'Circle what comes first.{V(stack(F(land("egg", 120)), F(land("chick", 120)), gap=18))}',
             a="the egg, at the top (first the egg, then the chick)", slide="Circle what comes first: egg or chick."),
    ],
    intro=dict(
        vocab=[("story map", "a map of where a character goes"), ("route", "the way you go"), ("finally", "the last part")],
        svg=_sm(RRH, W=560, H=260, walker="girl"),
        rule="A story map shows the route, in order.",
        stem="First, ___. Next, ___. Finally, ___.",
    ),
    ido=[
        dict(prompt="Find where Red Riding Hood is going.", svg=_sm(RRH, W=660, H=320, walker="girl"),
             a="to Grandma's house (the purple house at the end of the path)",
             notes="Read Little Red Riding Hood first. SAY: 'This is a story map. It shows where Red Riding Hood goes.' Point to the start: 'Red Riding Hood starts at home.' "
                   "Follow the path with your finger to the end. SAY: 'The path ends at Grandma's house. Red Riding Hood is going to Grandma's house.'"),
        dict(prompt="Show the trees, ducks, wolf, then Grandma's house.", svg=_sm(RRH, W=660, H=320, walker="girl", trace=True),
             a="trees, ducks, wolf, Grandma's house, in that order",
             notes="Trace the path slowly and stop at each place. SAY: 'First, Red Riding Hood passes the trees. Next, the ducks. Then, the wolf. Finally, Grandma's house.' "
                   "Hold up 1, 2, 3, 4 fingers. Children echo each line, then say it with a partner."),
    ],
    wedo=[
        dict(prompt="Find what comes after the ducks.", svg=_sm(RRH, W=660, H=320, walker="girl"),
             a="the wolf",
             notes="A child traces the path with a finger and stops at the ducks. ASK: 'What comes next?' (the wolf) All say: 'Next to the path is the wolf.' "
                   "Act it out: a child walks a toy figure along a paper path past toy trees, ducks and a wolf."),
        dict(prompt="Draw the park on the map.",
             svg=_sm(["house", "forest", "ducks", "wolf", "gap"], W=660, H=320, walker="girl"),
             a="at the end of the path, in the dashed box",
             notes="ASK: 'What if Red Riding Hood does not go to Grandma's house? What if Red Riding Hood goes to the park?' "
                   "A child points to the end of the path. Draw a park in the dashed box together. All say: 'I followed the map. It led me to the park.'"),
        dict(prompt="Find the end of the bear hunt map.", svg=_sm(HUNT, W=660, H=320, trace=True),
             a="to the cave. “I followed the map. It led me to the cave.”",
             notes="Read a bear hunt story. Children follow the dotted path with a finger and say each place: grass, river, mud, forest, cave. "
                   "Act it: swish (grass), splash (river), squelch (mud), stumble (forest), tiptoe (cave). All say: 'I followed the map. It led me to the cave.'"),
        dict(prompt="Show a story map with toys and a path.", svg=_sm(["house", "cow", "ducks", "sheep", "school"], W=660, H=320),
             a="a path with toys placed along it; children tell the route",
             notes="Groups lay a paper path on the floor and put small-world toys along it (a farm story). A child walks a figure along the path and tells the route: "
                   "'First, the cow. Next, the ducks. Then, the sheep. Finally, school.' Ask each group: 'Where does your map take you?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the way to Grandma's house.", svg=story_map2(RRH, walker="girl", trace=True),
             a="a line traced along the path to Grandma's house"),
        dict(stars=1, prompt="Circle where the map leads.", svg=stack(story_map2(["grass", "river", "mud", "forest", "cave"], H=380, trace=True, start=True), opts(land("cave", 80), land("house", 80), land("tree", 80), gap=24), gap=16, write=True),
             a="the cave"),
        dict(stars=2, prompt="Circle what comes after the river.", svg=story_map2(HUNT, write=True, start=True),
             a="the mud"),
        dict(stars=3, prompt="Draw where your route ends.", svg=story_map2(["house", "palms", "ducks", "gap"], walker="girl"),
             a="any place drawn at the end of the path; the child says “It led me to ___.”"),
    ],
    exit=[
        dict(wide=True, prompt="Find the end of the map path.", svg=_sm(["school", "palms", "ducks", "shop", "park"], W=560, H=250, start=True), work="",
             a="to the park. “I followed the map. It led me to the park.” “Next to the path is the shop.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Count the stars. Circle the number.{V(stack(grid_of("star", 7, per=4, s=56, gap=14), numcards([6, 7, 8], w=64, h=76, fs=50, gap=22, write=False), gap=18))}',
         a="7", slide="Count the stars. Circle the number.", strand="Number", when="last month", calc=False),
    dict(q=f'Circle what comes next.{V(stack(pat(["apple", "banana", "apple", "banana", "apple"], s=50, gap=8), opts(land("apple", 70), land("banana", 70), gap=30), gap=16))}',
         a="the banana", slide="Apple, banana, apple, banana, apple. Circle what comes next.", strand="Pattern", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will draw a story map."

# ---------- Guide D (Reception Sum B5 Step 11), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 11 · Create own maps and plans from story situations"
L["guide_url"] = "https://drive.google.com/file/d/1A1b01YFT0Pd7_q22R8KhugwfceRFqLhq/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A story can become a map of the route a character takes. We tell the route in order: “First, ___. Next, ___. Finally, ___.”</p>
<div class="dnm"><b>Do not miss:</b> a story map has a path and an order. A picture with no route is not a map.</div>
<h4>Key model</h4><p>Red Riding Hood's story map, then a small-world path with toys along it.</p>
<h4>Avoid</h4><p>Accurate or to-scale maps, compass points. Turning it into a paper task: the learning is the practical map making.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: counting to 10, AB patterns.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Follow a route and say what comes first.</li><li>Order 2 events: the egg, then the chick.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot describe a simple route or use first and next, go back to last lesson: walk and talk a real route first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>story map</b> = a map of where a character goes</li><li><b>route</b> = the way you go</li><li><b>finally</b> = the last part</li></ul>
<h4>Teacher words</h4><ul><li>“Where does your map take you?”</li><li>“What is on your map? Tell me the route.”</li><li>“What if Red Riding Hood went somewhere else?”</li></ul>
<h4>Routine</h4><p>Hear it (the story), place it (toys on a path), say it (first, next, finally), draw it.</p>
<h4>Resources</h4><p>Little Red Riding Hood and a bear hunt story, a paper path, small-world figures and animals, big paper and crayons, a first, next, then, finally word mat with pictures.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the story. Show the story map and point to the start.</li><li>Follow the path with a finger to the end.</li><li>Tell the route: first, next, then, finally.</li></ol>
<h4>Watch for</h4><ul><li><b>Names things with no order:</b> walk a figure along the path and say the stems together.</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>What comes after the ducks, change the ending (the park), follow the bear hunt map with actions, groups make a story map with toys.</p>
<h4>Watch for</h4><ul><li><b>Draws a scene, not a route:</b> “Where do you start? Where next? Draw the path.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Children trace the path with a finger before they circle or draw.</p>
<h4>Skip if overloaded</h4><p>Protect: follow a story map and say where it leads. Leave the ★★★ new ending until retelling the route is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child follows the map and says: “It led me to the park.”</li><li>Ask: “What is next to the path?” Listen for “Next to the path is the ___.”</li></ul>
<h4>Show call</h4><p>Show one child's map. “Where does your map take you? Tell us the route.” The class follows the path with a finger.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“First, ___. Next, ___. Finally, ___.” “I followed the map. It led me to ___.” “Next to the ___ is ___.”</p>
<h4>Support</h4><p>An adult writes the route words while the child tells them.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 11 slides and adult-led ideas (Red Riding Hood's map and a new ending, a farm small-world map, a story map read aloud, map books). Books: Little Red Riding Hood, What the Ladybird Heard, The Gruffalo, The Once upon a Time Map Book, My Map Book.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.",
    steps=["Read each box aloud.", "Children point first.", "Then they circle.", "Check the answers together."],
    point="Warm-up is review, not new learning. Box 1 is easier. Box 2 is harder.",
    tier2="Touch each star as you count. Say the pattern aloud: apple, banana, apple, banana.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we follow a route. What do we pass first?",
        steps=["Start at the house.", "Walk a finger along the road.", "Stop at the first place: the shop."],
        tools=[ROAD([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")])],
        point="A route goes in order from the start. The first thing we pass is the one nearest the start.", say="“What do you pass first? How do you know?”", ell="Frame: “First, I pass the ___.”",
        tier2="Move a toy person along the road.",
        watch="Saying the house. Response: “We start at the house. Move along the road. What do we pass?”"),
    _gd(intro="In this problem we find what comes first.",
        steps=["Look at the egg and the chick.", "Ask: “Which comes first?”", "Circle the egg."],
        tools=[{"k": "numbertrack", "from": 1, "to": 2}],
        point="Stories happen in order. The chick comes out of the egg, so the egg is first.", say="“What happens first? Then what? How do you know?”", ell="Frame: “First, the egg. Then, the chick.”",
        tier2="Act it: curl up small (egg), then hatch (chick).",
        watch="Circling the chick. Response: “Where does the chick come from? The egg must be first.”",
        stuck="Gate: if a child cannot order 2 events, retell a known story with first and then cards before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: story map, route, finally.", point="A story map shows the route, in order.",
                       ell="Pre-teach 3 words: story map (hold up the map), route (trace the path), finally (hold up the last finger).",
                       student="“First, ___. Next, ___. Finally, ___.” Rehearse: choral, partner, on your own.",
                       tier2="Walk a toy figure along a paper path past real toys.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read a story map. Where is Red Riding Hood going?",
        steps=["Point to the start.", "Follow the path to the end.", "Say: “Red Riding Hood is going to Grandma's house.”"],
        tools=[PATH(RRH)],
        point="A story map shows where a character goes. The end of the path is where Red Riding Hood is going.", say="“Where does the path end? So where is Red Riding Hood going?”", student="“Red Riding Hood is going to Grandma's house.”",
        ell="Point and say: start, end.", tier2="Put a finger at the start; slide it to the end.",
        watch="Pointing to the wolf. Response: “Red Riding Hood passes the wolf. Keep going to the end of the path.”"),
    _gd(intro="In this problem we tell the route in order.",
        steps=["Trace the path slowly.", "Stop at each place.", "Say first, next, then, finally.", "Children echo."],
        tools=[PATH(RRH)],
        point="Tell a route with order words. The order is the order we meet each place on the path.", say="“First ... next ... then ... finally ... How do you know the order?”", student="“First, the trees. Next, the ducks. Then, the wolf. Finally, Grandma's house.”",
        ell="Fingers 1, 2, 3, 4 with the order words.", tier2="Give 4 picture cards to put in order.",
        watch="Mixing the order. Response: “Follow the path with your finger. Which do we get to first?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find what comes after the ducks.",
        steps=["Trace the path to the ducks.", "Keep going.", "Stop at the next place: the wolf."],
        tools=[PATH(RRH)],
        point="What comes next is the next place along the path, going forward.", say="“What comes after the ducks? How do you know?”", student="“Next, the wolf.”",
        ell="Frame: “After the ducks is the ___.”", tier2="Walk a figure along a floor path with toys.",
        watch="Saying the trees. Response: “The trees come before: they are behind us. Go forward.”"),
    _gd(intro="In this problem we change the story. Red Riding Hood goes to the park.",
        steps=["Find the end of the path.", "Say: “Now the path ends at the park.”", "Draw the park in the dashed box.", "Say the new route."],
        tools=[PATH(["house", "forest", "ducks", "wolf", "gap"])],
        point="A new story makes a new map. The new place goes at the end, because that is where Red Riding Hood goes now.", say="“What if Red Riding Hood goes to the park? Where does it go on the map? Why?”", student="“I followed the map. It led me to the park.”",
        ell="Frame: “It led me to the ___.”", tier2="Swap the toy house for a toy swing at the end of the floor path.",
        watch="Drawing the park at the start. Response: “Where does the path end? Red Riding Hood goes there last. Draw it there.”"),
    _gd(intro="In this problem we follow the bear hunt map.",
        steps=["Start at the grass.", "Follow the dots.", "Say each place.", "Say where it ends: the cave."],
        tools=[PATH(HUNT)],
        point="Follow a story map to the end: the cave is where the path stops.", say="“Where does the map lead? How do you know?”", student="“I followed the map. It led me to the cave.”",
        ell="Use the actions for each place: swish, splash, squelch, stumble, tiptoe.", tier2="Walk the route on floor mats.",
        watch="Stopping at the forest. Response: “Is that the end of the path? Keep going.”"),
    _gd(intro="In this problem we make a story map with toys.",
        steps=["Lay a paper path on the floor.", "Put toys along the path.", "Walk a figure along it.", "Tell the route."],
        tools=[PATH(["house", "cow", "ducks", "sheep", "school"])],
        point="A story map has a path, so we can tell the places in order.", say="“Where does your map take you? What do you pass first?”", student="“First, the cow. Next, the ducks. Finally, school.”",
        ell="Frame: “First, ___. Finally, ___.”", tier2="Use 3 toys only.",
        watch="Toys in a pile with no path. Response: “A pile has no order. Put each toy beside the path.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we trace the route to Grandma's house.",
        steps=["Put your pencil at Red Riding Hood.", "Follow the dots.", "Stop at Grandma's house."],
        tools=[PATH(RRH)],
        point="Follow the path from start to end: it leads to Grandma's house.", ell="Frame: “It led me to Grandma's house.”", tier2="Trace with a finger first.",
        tell="“Stay on the path.”",
        watch="Stopping at the wolf. Response: “Is that the end? Go to the end of the path.”"),
    _gd(intro="In this problem we find where the map leads.",
        steps=["Follow the dots.", "Find the end.", "Look at the 3 pictures.", "Circle the cave."],
        tools=[PATH(["grass", "river", "mud", "forest", None])],
        point="A story map ends where the path stops: the cave.", ell="Frame: “It led me to the cave.”", tier2="Retell the bear hunt with actions first.",
        tell="“Follow it to the end.”",
        watch="Circling the tree (the forest). Response: “The forest comes before the end. Keep going.”"),
    _gd(intro="In this problem we find what comes after the river.",
        steps=["Trace the path to the river.", "Keep going.", "Circle the next place: the mud."],
        tools=[PATH(HUNT)],
        point="★★ After the river is the next place forward: the mud.", ell="Frame: “After the river is the mud.”", tier2="Put a counter on the river, then move it one place.",
        tell="“After means next.”",
        watch="Circling the grass. Response: “The grass is before the river. Go forward one place.”"),
    _gd(intro="In this problem we draw a new end for the route.",
        steps=["Follow the path to the dashed box.", "Choose a place.", "Draw it in the box.", "Say: “It led me to ___.”"],
        tools=[PATH(["house", "palms", "ducks", "gap"])],
        point="★★★ The end of the route goes at the end of the path.", ell="Frame: “I followed the map. It led me to the ___.”", tier2="Choose from 3 picture cards: shop, park, school.",
        tell="“Draw it at the end.”",
        watch="Drawing in the middle of the path. Response: “Where does the path end? Your place goes there.”", reveals="Invents a new destination and tells the route."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we follow a map. Where does it lead?",
        steps=["Start at the school.", "Follow the path with a finger.", "Say where it ends.", "Say one thing next to the path."],
        tools=[PATH(["school", "palms", "ducks", "shop", "park"])],
        point="Follow a map and describe the route in order, from start to end.", reveals="Says “It led me to the park” and names things beside the path. Note who stops early.",
        ell="Frame: “I followed the map. It led me to the ___.”", tier2="Allow pointing first, then the stem with the teacher.",
        watch="Naming the shop as the end. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], w.heavy("teddy", "feather", "left", when="last term"), _E[1]])


# ---- qw7 b13 (26 Nov additions): Visual / concrete support card on every problem (tools pre-loaded); warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


def _walk(stops, ask, say, tool):
    """walk a toy figure along a paper path past real toys for each stop, in order."""
    return _S(["Lay a paper path on the floor.", f"Put toys or picture cards along it: {', '.join(stops)}.", "Walk a toy figure along the path. Stop at each place and say it."] + ([ask] if ask else []),
              ["Trace the path in the picture with a finger.", "Hold up 1, 2, 3 ... fingers at each place."],
              say, [tool])


RRH_T = PATH(RRH)
HUNT_T = PATH(HUNT)
_add26(L, {
    "prereq": [
        _S(["Lay a paper road with a toy house at the start.", "Put a shop, palm trees and a school along it, in order.", "Walk a figure from the house. Stop at the first place: the shop."],
           ["Trace the road from the house with a finger.", "The first place you touch is the shop."],
           "“First, I pass the shop.”", [ROAD([("house", "up"), ("shop", "down"), ("palms", "up"), ("school", "down")])]),
        _S(["Hold an egg picture and a chick picture.", "Act it: the egg cracks, then the chick comes out.", "Put the egg card first."],
           ["Point to the egg, then the chick.", "First the egg. Then the chick. Circle the egg."],
           "“First, the egg. Then, the chick.”", [{"k": "numbertrack", "from": 1, "to": 2, "label": "Number track: first, then"}]),
    ],
    "ido": [
        _walk(["home", "trees", "ducks", "wolf", "Grandma's house"], "Where does the path end? Grandma's house.", "“The path ends at Grandma's house. Red Riding Hood is going to Grandma's house.”", RRH_T),
        _walk(["home", "trees", "ducks", "wolf", "Grandma's house"], None, "“First, the trees. Next, the ducks. Then, the wolf. Finally, Grandma's house.”", RRH_T),
    ],
    "wedo": [
        _walk(["home", "trees", "ducks", "wolf", "Grandma's house"], "Stop at the ducks. What is next? The wolf.", "“After the ducks comes the wolf.”", RRH_T),
        _S(["Lay the paper path with home, trees, ducks and a wolf.", "Leave the end empty.", "Put a toy park (a swing or a tree) at the end."],
           ["Point to the dashed box at the end of the path.", "Draw a park there."],
           "“I followed the map. It led me to the park.”", [PATH(["house", "forest", "ducks", "wolf", "gap"])]),
        _walk(["grass", "river", "mud", "forest", "cave"], "Act each one: swish, splash, squelch, stumble, tiptoe.", "“I followed the map. It led me to the cave.”", HUNT_T),
        _walk(["house", "cow", "ducks", "sheep", "school"], None, "“First, the cow. Next, the ducks. Then, the sheep. Finally, school.”", PATH(["house", "cow", "ducks", "sheep", "school"])),
    ],
    "youdo": [
        _walk(["home", "trees", "ducks", "wolf", "Grandma's house"], "Walk your finger from home to the end.", "“My line goes along the path to Grandma's house.”", RRH_T),
        _walk(["grass", "river", "mud", "forest"], "What is at the end? Put the cave card there.", "“I followed the map. It led me to the cave.”", PATH(["grass", "river", "mud", "forest", "gap"])),
        _walk(["grass", "river", "mud", "forest", "cave"], "Stop at the river. What is next? The mud.", "“After the river comes the mud.”", HUNT_T),
        _S(["Lay a paper path with a house, palm trees and ducks.", "Choose a toy for the end: a shop, a park or a school.", "Walk a figure to it and say where it ends."],
           ["Point to the empty place at the end of the path.", "Draw your place there."],
           "“It led me to the ___.” Your map can end where you choose.", [PATH(["house", "palms", "ducks", "gap"])]),
    ],
    "exit": [_walk(["school", "palm trees", "ducks", "shop", "park"], "Where does the path end? The park.", "“I followed the map. It led me to the park. Next to the path is the shop.”",
                   PATH(["school", "palms", "ducks", "shop", "park"]))],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is 5."],
          point="One touch, one number. 5 on a dice is 4 corners and 1 in the middle.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 5, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them into a line and count: 1 to 5."], ["Look: 4 corners and 1 in the middle: 5."],
                     "“4 and 1 in the middle: 5 dots.”", [{"k": "dotcards", "n": 5, "layout": "dice"}, {"k": "dice", "n": 1, "value": 5}])),
    _gd26(intro="In this box we count the stars.", steps=["Touch each star.", "Count: 1 to 7.", "Circle 7."],
          point="One touch, one number. The last number tells how many.", ell="Frame: “There are 7 stars.”", tier2="Put a counter on each star.",
          watch="Missing a star. Response: “Put a counter on each star. Count the counters.”", tools=[{"k": "objects", "kind": "star", "n": 7}, {"k": "tenframe", "count": 7}],
          support=_S(["Put a counter on each star.", "Move the counters into a ten frame: 5 and 2."], ["Count the top row: 4. Count on the bottom row: 5, 6, 7.", "Circle 7."],
                     "“The last number tells how many: 7.”", [{"k": "objects", "kind": "star", "n": 7}, {"k": "tenframe", "count": 7}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the teddy."],
          point="The heavier side goes down. The lighter side goes up.", ell="Frame: “The teddy is heavier.”", tier2="Hold a teddy and a feather, one in each hand.",
          watch="Circling the feather. Response: “Which side is down? Down is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}],
          support=_S(["Hold a teddy in one hand and a feather in the other.", "Which hand goes down? The teddy: heavier."], ["Point to the low pan of the balance.", "Circle what is in it: the teddy."],
                     "“The heavier one goes down.”", [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say it aloud: apple, banana, apple, banana, apple.", "After apple comes banana.", "Circle the banana."],
          point="An AB pattern goes again and again: apple, banana. After apple always comes banana.", ell="Frame: “The banana comes next.”", tier2="Lay out real fruit in the pattern.",
          watch="Circling the apple. Response: “The last one is apple. What always comes after apple?”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "objects"}],
          support=_S(["Lay out real apple, banana, apple, banana, apple.", "Say it aloud. Put the next one: a banana."], ["Ring each apple, banana.", "The last ring has only the apple: a banana comes next."],
                     "“Apple, banana. The banana comes next.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "objects"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _gm(sec, i):
    return [t for t in b.note_tools(L, sec, i) if t["k"] == "gridmap"][0]


def _mb(sec, i, ask=None):
    """story map: the grid map path (route on it), the same places as a picture scene seen from above with the path to
    walk (planned), then the order of the places on a number track (first, next, last)."""
    gm = _gm(sec, i); names = [it[2] for it in gm.get("items", [])]
    return [dict(gm, showRoute=True), b.PS("park", [[n, "on", "path"] for n in names], ask=ask, above=True, path=[names[0], names[-1]]), b.NT(1, len(names), marker=1)]


def _ms(sec, i):
    gm = _gm(sec, i); names = [it[2] for it in gm.get("items", [])]
    return (b.PS("park", [[n, "on", "path"] for n in names], above=False, path=[names[0], names[-1]]), dict(gm, showRoute=True))


set_best(L, {
    "warm": [
        [b.DC(5, "dice"), b.FD(5, "dice"), b.DI(5)],
        [b.CM(7, "star", "scatter"), b.TF(5, 2), b.OB("star", 7)],
        [b.BAL(["teddy"], ["leaf"]), b.BAL(["teddy"], ["cube", "cube", "cube"])],
        b.PATB("AB", 2, 2, items="objects", colors=("red", "yellow")),
    ],
    "prereq": [_mb("prereq", 0, ask="first"), [b.SEQ("egg to chick", 2, ask="first"), b.NT(1, 2), b.NC(1, 2)]],
    "ido": [_mb("ido", 0, ask="end"), _mb("ido", 1)],
    "wedo": [_mb("wedo", 0, ask="after ducks"), _mb("wedo", 1, ask="end"), _mb("wedo", 2, ask="end"), _mb("wedo", 3)],
    "youdo": [_mb("youdo", 0), _mb("youdo", 1, ask="end"), _mb("youdo", 2, ask="after river"), _mb("youdo", 3, ask="end")],
    "exit": [_mb("exit", 0, ask="end")],
})
set_support_tools(L, {
    "warm": [(b.CN(5, color="red"), b.DC(5, "dice")), (b.CM(7, "star", "scatter"), b.TF(5, 2)), (b.BAL(["teddy"], ["leaf"]), b.BAL(["teddy"], ["leaf"])),
             b.PATS("AB", 2, 2, items="objects", colors=("red", "yellow"))],
    "prereq": [_ms("prereq", 0), (b.SEQ("egg to chick", 2, ask="first"), b.NT(1, 2))],
    "ido": [_ms("ido", 0), _ms("ido", 1)],
    "wedo": [_ms("wedo", 0), _ms("wedo", 1), _ms("wedo", 2), _ms("wedo", 3)],
    "youdo": [_ms("youdo", 0), _ms("youdo", 1), _ms("youdo", 2), _ms("youdo", 3)],
    "exit": [_ms("exit", 0)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many stars.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'countmat', 'n': 7, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the teddy (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf']}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to the banana', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 2, 'repeats': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to what you pass first on the way.', correct_when='Points to the shop', tool={'k': 'gridmap', 'cols': 7, 'rows': 3, 'items': [[0, 2, 'house'], [2, 0, 'shop'], [4, 2, 'palms'], [6, 0, 'school']], 'start': [0, 1], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
        dict(mode='hold_up', card='word', prompt='Show the egg card or the chick card.', choices=['egg', 'chick'], answer='egg', correct_when='Shows egg: the egg, at the top (first the egg, then the chick)', tool={'k': 'numbertrack', 'from': 1, 'to': 2}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to where Red Riding Hood is going.', correct_when="Points to to Grandma's house (the purple house at the end of the path)", tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'forest'], [4, 0, 'ducks'], [6, 0, 'wolf'], [8, 0, 'Grandma']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='build', prompt="Show the trees, ducks, wolf, then Grandma's house.", correct_when="Builds it: trees, ducks, wolf, Grandma's house, in that order", tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'forest'], [4, 0, 'ducks'], [6, 0, 'wolf'], [8, 0, 'Grandma']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to what comes after the ducks.', correct_when='Points to the wolf', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'forest'], [4, 0, 'ducks'], [6, 0, 'wolf'], [8, 0, 'Grandma']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='build', prompt='Use a counter on the map to show the park on the map.', correct_when='Builds it: at the end of the path, in the dashed box', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'forest'], [4, 0, 'ducks'], [6, 0, 'wolf']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='point', prompt='Point to the end of the bear hunt map.', correct_when='Points to to the cave. “I followed the map. It led me to the cave.”', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'grass'], [2, 0, 'river'], [4, 0, 'mud'], [6, 0, 'forest'], [8, 0, 'cave']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='build', prompt='Show a story map with toys and a path.', correct_when='Builds it: a path with toys placed along it; children tell the route', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'cow'], [4, 0, 'ducks'], [6, 0, 'sheep'], [8, 0, 'school']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
    ],
    "youdo": [
        dict(mode='build', prompt="Use a counter on the map to show the way to Grandma's house.", correct_when="Builds it: a line traced along the path to Grandma's house", tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'forest'], [4, 0, 'ducks'], [6, 0, 'wolf'], [8, 0, 'Grandma']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='point', prompt='Point to where the map leads.', correct_when='Points to the cave', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'grass'], [2, 0, 'river'], [4, 0, 'mud'], [6, 0, 'forest'], [8, 0, 'cave']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='point', prompt='Point to what comes after the river.', correct_when='Points to the mud', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'grass'], [2, 0, 'river'], [4, 0, 'mud'], [6, 0, 'forest'], [8, 0, 'cave']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
        dict(mode='build', prompt='Use a counter on the map to show where your route ends.', correct_when='Builds it: any place drawn at the end of the path; the child says “It led me to ___.”', tool={'k': 'gridmap', 'cols': 7, 'rows': 1, 'items': [[0, 0, 'house'], [2, 0, 'palms'], [4, 0, 'ducks']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '6 right', 'showRoute': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the end of the map path.', correct_when='Points to to the park. “I followed the map. It led me to the park.” “Next to the path is the shop.”', tool={'k': 'gridmap', 'cols': 9, 'rows': 1, 'items': [[0, 0, 'school'], [2, 0, 'palms'], [4, 0, 'ducks'], [6, 0, 'shop'], [8, 0, 'park']], 'start': [0, 0], 'face': 'right', 'mode': 'arrows', 'route': '8 right', 'showRoute': True}),
    ],
})
