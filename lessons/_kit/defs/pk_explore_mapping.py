"""PK4 · Explore mapping (Summer Block 5).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 8: the teaching slides (a map of a school seen from
above: "What can you see on the map?", "I can see a playground / school / parking lot.", "The playground is next to the
school.", "The playground is below the parking lot.", "The parking lot is above the road."; Your turn: explore aerial maps of
the local area and find the school), the step page (notes and guidance, key questions "What can you see on the map?",
"Where is ___?", "Can you follow my map to ___?", stem "I can see ___.", adult-led activities: story maps (What the
Ladybug Heard, Me on the Map), maze maps (The Secret Path), aerial maps of the local area, a world map with small-world
animals) and its Guide D teaching guide. The map is redrawn as a school in Qatar (parking lot, road, school, playground,
football pitch, a garden with palm trees)."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (one, choose, frame, side, stack, line_of, grid_of, pos, balance, container, pattern, INK, BLU)
from defs._pk_b9d import school_map, table_views, ROUTE_GARDEN, ROUTE_PITCH

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)
M = lambda **k: school_map(**k)


def _next(kinds, s=62, gap=12):
    """a picture pattern in a row, then a dashed box with ? (no white fill: it is not a box to write in)."""
    q = svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="8" fill="none" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                               f'<text x="{4+s/2}" y="{4+s*0.72}" font-family="Andika, sans-serif" font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
    return side(line_of(kinds, len(kinds), s=s, gap=gap), q, gap=gap)

L = dict(
    id="PK_Explore_mapping", warm_h=30, check_h=46,
    tools=["gridmap", "grid", "position", "objects", "shapes3d"],
    grade="PK4",
    title="Explore mapping",
    ican="I can find places on a map.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Summer Block 5 · Step 8",
    warm_domains=["Number", "Mass"],
    warm=[
        dict(low=dict(q=f'Count the flowers.{V(grid_of("flower", 7, per=4, s=64, gap=18))}', a="7", slide="Count the flowers."),
             high=dict(q=f'Circle the <b>heavier</b> one.{V(balance("ball", "brick", heavy="right"))}', a="the brick (its side is down)", slide="Circle the heavier one.")),
        dict(low=dict(q=f'Circle what comes next.{V(stack(_next(["apple", "banana", "apple", "banana"]), choose(["apple", "banana"], s=64, write=False), gap=14))}',
                      a="the apple", slide="Apple, banana, apple, banana. Circle what comes next."),
             high=dict(q=f'Circle the <b>full</b> cup.{V(side(container("cup", 0.5, s=120), container("cup", 1, s=120), container("cup", 0, s=120), gap=30))}',
                       a="the middle cup", slide="Circle the full cup.")),
    ],
    prereq=[
        dict(q=f'Circle the table seen from <b>above</b>.{V(side(F(table_views()[0]), F(table_views()[1]), gap=24))}',
             a="the right picture (the table top with 2 plates)", slide="A bird looks down. Circle the table seen from above."),
        dict(q=f'Circle the ball <b>next to</b> the box.{V(side(F(pos("ball", "in", "box", W=200, H=160)), F(pos("ball", "next", "box", W=200, H=160)), gap=24))}',
             a="the right picture (the ball is next to the box)", slide="Circle the ball next to the box."),
    ],
    intro=dict(
        vocab=[("map", "a picture of a place from above"), ("above", "higher on the map"), ("below", "lower on the map")],
        svg=M(),
        rule="A map shows a real place from above.",
        stem="I can see a ___.",
    ),
    ido=[
        dict(prompt="Find things on the map.", svg=M(rings=["playground"]),
             a="“I can see a playground.”",
             notes="SAY: 'This is a map of a school. A bird looks down from the sky.' Point to the playground. SAY: 'I can see a playground.' "
                   "Touch the slide and the round climbing frame. Children say it with you."),
        dict(prompt="Find the playground next to the school.", svg=M(hand="playground"),
             a="“The playground is next to the school.”",
             notes="Point to the school, then the playground. SAY: 'The playground is next to the school. They are side by side.' "
                   "Children put 2 hands side by side: next to. All say the sentence."),
    ],
    wedo=[
        dict(prompt="Find the parking lot.", svg=M(hand="parking lot"),
             a="“I can see a parking lot.” It has cars in it.",
             notes="ASK: 'What else can you see?' Take answers: road, cars, trees, soccer field. A child comes and points to the parking lot. "
                   "Count the cars together. All say: 'I can see a parking lot.'"),
        dict(prompt="Explain where the parking lot is.", svg=M(rings=["parking lot", "road"]),
             a="“The parking lot is above the road.”",
             notes="Trace from the road up to the parking lot with a finger. SAY: 'On the map, above means higher on the page.' "
                   "ASK: 'Where is the parking lot?' Children answer: 'The parking lot is above the road.'"),
        dict(prompt="Find the palm trees.", svg=M(hand="garden"),
             a="“The garden is next to the parking lot.” It is above the road.",
             notes="ASK: 'What can you see here?' (palm trees, a garden) 'Where is the garden?' Forced choice: 'Next to the parking lot or below the school?' "
                   "All say: 'The garden is next to the parking lot.'"),
        dict(prompt="Show the way from the school to the garden.", svg=M(route=ROUTE_GARDEN),
             a="out of the school door, along the path, over the crossing, to the garden",
             notes="Start at the dot by the school door. Trace the dashed line with a finger: 'Out of the door, along the path, over the crossing, to the garden.' "
                   "Children trace in the air. ASK: 'Can you follow my map to the garden?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the playground.", svg=M(), a="the playground (the orange place with the slide), below the road"),
        dict(stars=1, prompt="Circle the parking lot.", svg=M(), a="the parking lot (the gray place with the cars), at the top"),
        dict(stars=2, prompt="Circle the place next to the parking lot, at its side.", svg=M(), a="the garden with the palm trees (top right)"),
        dict(stars=3, prompt="Draw a line from the school to the soccer field.", svg=M(), a="a line out of the school door, along the path, down to the soccer field (at the bottom)"),
    ],
    exit=[
        dict(wide=True, prompt="1. Find 1 thing on the map. 2. Find the road.", svg=M(), work="", multistep=False,
             a="names a place (school, playground, parking lot, road, soccer field, garden); points to the road: “The road is below the parking lot.”"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Circle the school.", svg=M(), a="the school (the building with the door), below the road on the left"),
    dict(stars=1, extra=True, prompt="Circle the road.", svg=M(), a="the road (gray with white lines), across the middle of the map"),
    dict(stars=2, extra=True, prompt="Circle the place below the school.", svg=M(), a="the soccer field (green, at the bottom)"),
    dict(stars=2, extra=True, prompt="Circle the place next to the garden, at its side.", svg=M(), a="the parking lot (the gray place with the cars), top left"),
    dict(stars=3, extra=True, prompt="Draw a line from the soccer field to the garden.", svg=M(),
         a="a line from the soccer field, up the path at the side, along the footpath, over the crossing, to the garden (top right)"),
]
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Sum B5 Step 8), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 8 · Explore mapping"
L["guide_url"] = "https://drive.google.com/file/d/1WWJHKPsSWUAH3aJua0lRb0YqfSAZrHV9/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A map is a picture of a real place seen from above. Children find places on it and say where they are: “I can see a ___. The ___ is next to / above / below the ___.”</p>
<div class="dnm"><b>Do not miss:</b> things on the map stand for real things. Link each one to the real place.</div>
<h4>Key model</h4><p>A map of a school seen from above, next to a photo or a walk of your own school.</p>
<h4>Avoid</h4><p>Drawing maps (that is a later step). Reading the map as a side picture.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, mass, patterns, capacity.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the table seen from above.</li><li>Circle the ball next to the box.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say what a thing looks like from above, hold a toy over a model and look down together before the map.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>map</b> = a picture of a place from above</li><li><b>above</b> = higher on the map</li><li><b>below</b> = lower on the map</li></ul>
<h4>Teacher words</h4><ul><li>“What can you see on the map?”</li><li>“Where is the ___?”</li><li>“Can you follow my map to the ___?”</li></ul>
<h4>Routine</h4><p>Find it on the map, name it, say where it is. Keep the map on show.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A bird looks down: “I can see a playground.”</li><li>Point to the school and the playground: “The playground is next to the school.”</li></ol>
<h4>Watch for</h4><ul><li><b>Reads the map side-on:</b> hold a toy over a model: “What does a bird see?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Find the parking lot, say it is above the road, find the garden next to the parking lot, then follow a dashed route from the school door to the garden.</p>
<h4>Watch for</h4><ul><li><b>“Above means up in the sky”:</b> “On the map, above means higher on the page.” Trace it with a finger.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the map. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: find and name places on the map. Leave next to (★★) and the route (★★★) until finding places is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>“Tell me 1 thing you can see on this map.” Child names a place.</li><li>“Find the road. Where is it?” Child says: below the parking lot.</li></ul>
<h4>Show call</h4><p>Show the school map again. “Point to the playground. What is next to it? What can you see above the road?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see a ___.” “The ___ is next to the ___.” “The ___ is above the ___.”</p><h4>Support</h4><p>Show a photo of your own school grounds beside the map.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 8 slides and adult-led ideas (story maps in What the Ladybug Heard and Me on the Map, maze maps from The Secret Path, aerial maps of the local area, a world map with small-world animals). Materials: a printed school map, an aerial photo or online map of your own school, small-world toys.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each flower; say the pattern aloud; push down on 2 real objects; pour water into a real cup.")
# the school map as a grid map: each place in the square where it is on the map (4 across, 5 up), a bug at the school door
SCHOOL_GM = {"k": "gridmap", "cols": 4, "rows": 5, "mode": "arrows", "start": [1, 2],
             "items": [[1, 4, "parking lot"], [3, 4, "garden"], [0, 3, "road"], [3, 3, "road"], [1, 2, "school"], [2, 2, "playground"], [2, 0, "soccer field"]]}
_MAP = [SCHOOL_GM]
_route = lambda r, show=True: [dict(SCHOOL_GM, route=r, showRoute=show)]
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the table seen from above.",
        steps=["Look at each table.", "Ask: “What does a bird see?”", "A bird sees the top.", "Circle the table top."],
        tools=[{"k": "shapes3d", "shape": "cuboid", "show": ["faces2d"]}],
        point="From above we see the top of things, like a bird looking down. We cannot see the legs.", say="“A bird looks down. What does it see? Why not the legs?”", ell="Frame: “From above I see the top.” Gesture: hand flat, look down.",
        tier2="Stand up and look down on a real table with 2 plates.",
        watch="Circling the side view. Response: “Can a bird see the legs? The top is in the way. Look down.”",
        stuck="Gate: if from above is not secure, look down on real objects and a model before the map."),
    _gd(intro="In this problem we find the ball next to the box.",
        steps=["Look at each ball.", "Ask: “Is it in or next to?”", "Circle the ball next to the box."],
        tools=[{"k": "position", "obj": "ball", "hide": True}],
        point="Next to means at the side of something, touching or close.", say="“Where is the ball? How do you know?”", ell="Frame: “The ball is next to the box.” Gesture: 2 hands side by side.",
        tier2="Put a real ball in a box, then next to it.",
        watch="Circling the ball in the box. Response: “In is inside. Next to is at the side.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: map, above, below.",
                       point="A map shows a real place from above. Things on the map stand for real things.",
                       ell="Pre-teach 3 words: map (show a map), above (hand higher on the page), below (hand lower on the page).",
                       student="“I can see a ___.” Rehearse: choral, partner, on your own.",
                       tier2="Show a photo of your own school beside the map. Find one place on both.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we look at a map. What can you see?",
        steps=["Say: “A bird looks down on the school.”", "Point to the playground.", "Say: “I can see a playground.”"],
        tools=_MAP,
        point="A map is a picture from above. Each shape stands for a real place we know.", say="“What can you see on the map? How do you know it is that?”", student="“I can see a playground.”",
        ell="Frame: “I can see a ___.” Point first, then say.", tier2="Cover all but the playground.",
        watch="Says “a ball” for the round climbing frame. Response: “It is a climbing frame. From above we see only its top.”"),
    _gd(intro="In this problem we say where the playground is.",
        steps=["Point to the school.", "Point to the playground.", "Say: “The playground is next to the school.”"],
        tools=_MAP,
        point="On a map, next to means at the side: the playground is at the side of the school.", say="“What is next to the school? How do you know?”", student="“The playground is next to the school.”",
        ell="Gesture: 2 hands side by side for next to.", tier2="Put 2 counters side by side on the map.",
        watch="Says “near” or “there”. Response: “Is it at the side of the school? Say the position word: next to.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the parking lot.",
        steps=["Ask: “What else can you see?”", "A child points to the parking lot.", "Count the cars.", "Say: “I can see a parking lot.”"],
        tools=_MAP,
        point="Things on the map stand for real things: small boxes are cars seen from above.", say="“What else can you see? How do you know they are cars?”", student="“I can see a parking lot.”",
        ell="Frame: “I can see ___.” Name: car, parking lot.", tier2="Show a photo of a car from above.",
        watch="Calls the cars boxes. Response: “Look down on a toy car. From above it looks like a box like this.”"),
    _gd(intro="In this problem we say where the parking lot is.",
        steps=["Find the road.", "Move your finger up the page.", "Find the parking lot.", "Say: “The parking lot is above the road.”"],
        tools=_MAP,
        point="On a map, above means higher on the page: the parking lot is higher up the page than the road.", say="“Where is the parking lot? How do you know?”", student="“The parking lot is above the road.”",
        ell="Gesture: hand higher on the page for above.", tier2="Forced choice: “Above or below the road?”",
        watch="Thinks above means up in the sky. Response: “On the map, above means higher on the page.” Trace it."),
    _gd(intro="In this problem we find the palm trees.",
        steps=["Point to the palm trees.", "Say: “It is a garden.”", "Look at the side: the parking lot.", "Say: “The garden is next to the parking lot.”"],
        tools=_MAP,
        point="Next to means at the side: the garden is at the side of the parking lot.", say="“Where is the garden? What is at its side?”", student="“The garden is next to the parking lot.”",
        ell="Frame: “The ___ is next to the ___.”", tier2="Forced choice: “Next to the parking lot or below the school?”",
        watch="Says the garden is next to the school. Response: “Put a finger on the garden. What is at its side?”"),
    _gd(intro="In this problem we follow a map to the garden.",
        steps=["Start at the dot by the school door.", "Follow the dashed line.", "Go along the path and over the crossing.", "Stop at the garden."],
        tools=_route("1 up, 2 right, 1 up"),
        point="We can follow a map to go somewhere: the path shows the way in order.", say="“Can you follow my map to the garden? Where do we go first?”", student="“I go out of the door, along the path, to the garden.”",
        ell="Say each part as you trace it.", tier2="Walk the route in the real school grounds.",
        watch="Jumps straight to the garden. Response: “We cannot fly there. Follow the line. Where does it go first?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the playground.",
        steps=["Look at the map.", "Find the slide and the climbing frame.", "Circle the playground."],
        tools=_MAP,
        point="Find the playground by what it has: we see the slide from above.", ell="Frame: “I can see a playground.”", tier2="Show a photo of a playground from above first.",
        tell="“Look for the slide.”",
        watch="Circling the soccer field. Response: “Is there a slide? The soccer field has goals for football.”"),
    _gd(intro="In this problem we find the parking lot.",
        steps=["Look at the map.", "Find the cars.", "Circle the parking lot."],
        tools=_MAP,
        point="The parking lot is the whole place where the cars are, seen from above.", ell="Frame: “I can see a parking lot.”", tier2="Put a toy car on the map to help.",
        tell="“Look for the cars.”",
        watch="Circling one car. Response: “That is one car. The parking lot is the whole place with the cars.”"),
    _gd(intro="In this problem we find the place next to the parking lot.",
        steps=["Find the parking lot.", "Look at its side.", "Circle the place next to it."],
        tools=_MAP,
        point="★★ Next to on a map means at the side, not above or below.", ell="Frame: “The garden is next to the parking lot.”", tier2="Put a finger on the parking lot. Slide it to the side.",
        tell="“Next to is at the side, not below.”",
        watch="Circling the road (below). Response: “Is the road at the side? Below is lower on the map.”"),
    _gd(intro="In this problem we draw a line from the school to the soccer field.",
        steps=["Find the school door.", "Go along the path.", "Go down the path to the soccer field.", "Draw the line."],
        tools=_route("1 up, 2 right, 3 down, 1 left", show=False),
        point="★★★ Follow a route on the map: stay on the path, as we would walk.", ell="Frame: “I go along the path to the soccer field.”", tier2="Trace with a finger first, then draw.",
        tell="“Stay on the path. Do not go over the road.”",
        watch="Drawing a line across the playground. Response: “Can we walk there? Where is the path? Follow it.”", reveals="Follows a route on a map. Skip if overloaded."),
    _gd(intro="In this problem we find the school.",
        steps=["Look at the map.", "Find the building with the door.", "Circle the school."],
        tools=_MAP,
        point="Find the school by what it has: a building and a door, seen from above.", ell="Frame: “I can see a school.”", tier2="Show a photo of your own school from above first.",
        tell="“Look for the door.”",
        watch="Circling the playground next to it. Response: “Is there a slide? The school is the building with the door.”"),
    _gd(intro="In this problem we find the road.",
        steps=["Look at the map.", "Find the gray strip with white lines.", "Circle the road."],
        tools=_MAP,
        point="The road goes across the map. Cars drive on it; the white lines are painted on it.", ell="Frame: “I can see a road.”", tier2="Run a toy car along the road on the map.",
        tell="“Look for the white lines.”",
        watch="Circling the parking lot (it is gray too). Response: “The parking lot has cars parked in it. The road goes all the way across.”"),
    _gd(intro="In this problem we find the place below the school.",
        steps=["Find the school.", "Move your finger down the page.", "Circle the place below it."],
        tools=_MAP,
        point="★★ Below on a map means lower on the page: the soccer field is below the school.", ell="Frame: “The soccer field is below the school.”", tier2="Put a finger on the school. Slide it down.",
        tell="“Below is lower on the page.”",
        watch="Circling the road (above the school). Response: “Is the road higher or lower on the page? Below is lower.”"),
    _gd(intro="In this problem we find the place next to the garden.",
        steps=["Find the garden: the palm trees.", "Look at its side.", "Circle the place next to it."],
        tools=_MAP,
        point="★★ Next to on a map means at the side: the parking lot is at the side of the garden.", ell="Frame: “The parking lot is next to the garden.”", tier2="Put a finger on the garden. Slide it to the side.",
        tell="“Next to is at the side, not below.”",
        watch="Circling the road (below the garden). Response: “Is the road at the side? Below is lower on the map.”"),
    _gd(intro="In this problem we draw a line from the soccer field to the garden.",
        steps=["Find the soccer field.", "Go up the path at the side.", "Go along the footpath and over the crossing.", "Stop at the garden. Draw the line."],
        tools=[dict(SCHOOL_GM, start=[2, 0], route="1 right, 4 up", showRoute=False)],
        point="★★★ Follow a route on the map: stay on the path, and cross the road at the crossing.", ell="Frame: “I go up the path to the garden.”", tier2="Trace with a finger first, then draw.",
        tell="“Stay on the path. Cross at the crossing.”",
        watch="Drawing a straight line over the school and the road. Response: “Can we walk there? Where is the path? Follow it.”", reveals="Follows a route on a map. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem you tell me about the map.",
        steps=["Ask: “Tell me 1 thing you can see.”", "Child names a place.", "Ask: “Find the road. Where is it?”", "Child says: “below the parking lot.”"],
        tools=_MAP,
        point="Read the map and say where a place is, from another place.", reveals="Names a place on the map; finds the road and says it is below the parking lot. Note who reads the map side-on.",
        ell="Frame: “I can see a ___.” “The road is ___ the parking lot.”", tier2="Allow pointing first, then a forced choice: above or below.",
        watch="Saying “up there”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'Count the flowers.{V(grid_of("flower", 7, per=4, s=64, gap=18))}', a="7", slide="Count the flowers.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>heavier</b> one.{V(balance("ball", "brick", heavy="right"))}', a="the brick (its side is down)", slide="Circle the heavier one.", strand="Mass", when="last term", calc=False),
    dict(q=f'Circle what comes next.{V(stack(_next(["apple", "banana", "apple", "banana"]), choose(["apple", "banana"], s=64, write=False), gap=14))}',
         a="the apple", slide="Apple, banana, apple, banana. Circle what comes next.", strand="Patterns", when="last week", calc=False),
    dict(q=f'Circle the <b>full</b> cup.{V(side(container("cup", 0.5, s=120), container("cup", 1, s=120), container("cup", 0, s=120), gap=30))}',
         a="the middle cup", slide="Circle the full cup.", strand="Capacity", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will find places on a map."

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


_PL = lambda *names: [dict(SCHOOL_GM, items=[it for it in SCHOOL_GM["items"] if it[2] in names])]   # only these places, to match
_sup26(L, {
    "prereq": [
        _S(["Put 2 plates on a real table.", "Stand up and look down on it, like a bird.", "You see the top and the plates, not the legs."], ["Draw the table top as a rectangle.", "Draw 2 circles for the plates."],
           "“From above we see the top. The top hides the legs.”", [{"k": "shapes3d", "shape": "cuboid", "show": ["faces2d"]}]),
        _S(["Put a real ball in a box.", "Move it out to the side of the box: next to.", "Say in or next to each time."], ["Point to the side of the box in each picture.", "Is the ball there? Circle it."],
           "“The ball is at the side of the box, so it is next to.”", [{"k": "position", "obj": "ball"}]),
    ],
    "ido": [
        _S(["Put a toy slide and a toy car on the floor.", "Stand up and look down: this is what a map shows.", "Find the slide on the map."], ["Point to the slide and the round climbing frame on the map.", "Say: “I can see a playground.”"],
           "“The map is the school from above. The slide shows the playground.”", _MAP),
        _S(["Put a box (the school) and a mat (the playground) side by side on the floor.", "Look down on them.", "Touch both: side by side."], ["Put a counter on the school and one on the playground.", "The counters are side by side: next to."],
           "“They are side by side, so the playground is next to the school.”", _PL("school", "playground")),
    ],
    "wedo": [
        _S(["Put toy cars in a row on a tray.", "Look down on them: small boxes.", "Find the boxes on the map: the parking lot."], ["Point to each car on the map and count.", "Say: “I can see a parking lot.”"],
           "“From above a car looks like a small box. Many cars: a parking lot.”", _PL("parking lot", "road")),
        _S(["Put a long strip (the road) on a table.", "Put the toy cars higher up on the table than the road."], ["Put a finger on the road.", "Move it up the page to the parking lot: above."],
           "“Higher on the map is above. The parking lot is above the road.”", _PL("parking lot", "road")),
        _S(["Put a toy palm tree next to the toy cars.", "Look down: side by side."], ["Point to the palm trees on the map.", "Point to what is at their side: the parking lot."],
           "“The garden is at the side of the parking lot: next to.”", _PL("parking lot", "garden", "road")),
        _S(["Lay a paper path on the floor from a box (the school) to a palm tree.", "Walk a toy person along it."], ["Put a finger on the dot by the school door.", "Follow the dashed line to the garden."],
           "“The map shows the way: out of the door, along the path, over the crossing.”", _route("1 up, 2 right, 1 up")),
    ],
    "youdo": [
        _S(["Put a toy slide on the floor and look down on it."], ["Find the slide on the map.", "Circle the place it is in."],
           "“The slide tells us it is the playground.”", _PL("playground", "school", "road")),
        _S(["Put toy cars in a row and look down on them."], ["Find the small boxes on the map: cars.", "Circle the place with the cars."],
           "“Many cars together: the parking lot.”", _PL("parking lot", "road")),
        _S(["Put a box for the parking lot on a table.", "Put a toy tree at its side."], ["Put a finger on the parking lot.", "Slide it to the side, not down.", "Circle that place."],
           "“Next to is at the side: the garden.”", _PL("parking lot", "garden", "road")),
        _S(["Walk a toy person on a paper path from the school door to the soccer field."], ["Put a finger on the school door.", "Move it along the path and down to the field.", "Then draw the line."],
           "“Stay on the path from the school to the field.”", _route("1 up, 2 right, 3 down, 1 left")),
        _S(["Put a box (the school) on the floor. Look down on it.", "Put a toy door on one side."], ["Find the building with the door on the map.", "Circle the place it is in."],
           "“The building with the door is the school.”", _PL("school", "playground", "road")),
        _S(["Lay a long gray strip across a table: the road.", "Drive a toy car along it."], ["Find the white lines on the map.", "Run a finger along the road, side to side.", "Circle it."],
           "“The road goes across the map. Cars drive on it.”", _PL("road", "parking lot", "school")),
        _S(["Put a box (the school) on a table.", "Put a green mat lower down the table: below."], ["Put a finger on the school.", "Slide it down the page, not to the side.", "Circle that place."],
           "“Lower on the map is below: the soccer field.”", _PL("school", "soccer field", "playground")),
        _S(["Put a toy palm tree on a table.", "Put toy cars at its side."], ["Put a finger on the palm trees.", "Slide it to the side, not down.", "Circle that place."],
           "“Next to is at the side: the parking lot.”", _PL("garden", "parking lot", "road")),
        _S(["Walk a toy person on a paper path from the soccer field, up the side, over the crossing, to a palm tree."], ["Put a finger on the soccer field.", "Move it up the side path, over the crossing, to the garden.", "Then draw the line."],
           "“Stay on the path. Cross the road at the crossing.”", [dict(SCHOOL_GM, start=[2, 0], route="1 right, 4 up", showRoute=True)]),
    ],
    "exit": [
        _S(["Look down on toy cars, a box and a strip on the floor.", "Name each one: parking lot, school, road."], ["Point to 1 place on the map and say it.", "Put a finger on the road. What is higher? The parking lot."],
           "“I can see a ___. The road is below the parking lot.”", _MAP),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the flowers.", steps=["Touch each flower.", "Say one number for each flower.", "The last number is how many: 7."],
          point="The last number we say tells how many: 7.", ell="Frame: “There are 7 flowers.”", tier2="Put a counter on each flower as you count.",
          watch="Counting a flower twice. Response: “Touch each flower once.”", tools=[{"k": "objects", "kind": "flower", "n": 7}],
          support=_S(["Put a counter on each flower.", "Move the counters onto a ten frame as you count: 7."], ["Check off each flower as you count.", "Say the last number: 7."],
                     "“The last number tells how many: 7.”", [{"k": "tenframe", "count": 7}, {"k": "objects", "kind": "flower", "n": 7}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for heavier.", tier2="Hold a ball in one hand and a brick in the other.",
          watch="Circling the ball, the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a ball and a brick on a real balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we find what comes next in the pattern.", steps=["Say the pattern: apple, banana, apple, banana.", "Say what comes next: apple.", "Circle the apple."],
          point="An AB pattern repeats: apple, banana, again and again. After banana comes apple.", ell="Clap and say: “apple, banana, apple, banana, apple.”", tier2="Point to each fruit as you say it.",
          watch="Circling the banana. Response: “What comes after banana? Say it again.”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}],
          support=_S(["Make the pattern with red and yellow cubes: red, yellow, red, yellow.", "Say it. Add the next cube: red."], ["Point to each fruit and say it.", "Say the next one: apple."],
                     "“Apple, banana, apple, banana ... apple comes next.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "colors"}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at the water in each cup.", "Find the cup with water to the top.", "Circle it."],
          point="Full means the water is at the top. Half full and empty are not full.", ell="Frame: “This cup is full.” Hand flat at the top: full.", tier2="Fill a real cup to the top.",
          watch="Circling the half full cup. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.5, 1, 0]}],
          support=_S(["Pour water into 3 cups: half, to the top, none.", "Touch the top of each cup: is the water there?"], ["Point to the top of each cup.", "Circle the cup with water at the top."],
                     "“Water right to the top: full.”", [{"k": "jug", "scale": False, "jugs": [0.5, 1, 0]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Map problems: topview (planned: the scene seen from the side, then from above = the map)
# and gridmap (built: this map's places), with position for the position words.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
_MI = [[1, 4, "parking lot"], [3, 4, "garden"], [0, 3, "road"], [3, 3, "road"], [1, 2, "school"], [2, 2, "playground"], [2, 0, "soccer field"]]
_GM = lambda **k: bt.GM(cols=4, rows=5, mode="arrows", start=[1, 2], items=_MI, **k)
_TV = lambda **k: bt.TV(_MI, cols=4, rows=5, **k)
_R1, _R2 = [[1, 2], [1, 3], [3, 3], [3, 4]], [[1, 2], [1, 3], [3, 3], [3, 0], [2, 0]]
_R3 = [[2, 0], [3, 0], [3, 4]]                                  # Extra Practice: soccer field to the garden
_sb(L, {
    "warm": [[bt.CM(7, "flower", "scatter"), bt.OB("flower", 7), bt.TF(7)],
             [bt.SC(["ball"], ["cube", "cube", "cube"]), bt.BAL(["cube", "cube", "cube"], ["cube", "cube", "cube"])],
             [bt.PM("AB", "objects", 2, 1), bt.AP("AB", 2, 1), bt.PM("AB", "colors", 2, 1)],
             [bt.JG(0.5, 1, 0), bt.JG(1, 0)]],
    "prereq": [[bt.TV([[1, 1, "table"], [1, 1, "plate"], [2, 1, "plate"]], cols=3, rows=3), bt.S3("cuboid", show=["faces2d"])],
               [bt.POS("ball", hide=True), bt.TV([[1, 1, "box"], [2, 1, "ball"]], cols=3, rows=3, view="side")]],
    "ido": [[_TV(), _GM()], [_TV(words=True), _GM(), bt.POS("teddy")]],
    "wedo": [[_TV(), _GM()], [_TV(words=True), _GM(), bt.POS("car")], [_TV(words=True), _GM(), bt.POS("ball")],
             [_GM(route="1 up, 2 right, 1 up", showRoute=True), _TV(route=_R1)]],
    "youdo": [[_GM(), _TV()], [_GM(), _TV()], [_TV(words=True), _GM(), bt.POS("car")],
              [_GM(route="1 up, 2 right, 3 down, 1 left", showRoute=False), _TV(route=_R2)],
              [_GM(), _TV()], [_GM(), _TV()], [_TV(words=True), _GM(), bt.POS("ball")], [_TV(words=True), _GM(), bt.POS("car")],
              [bt.GM(cols=4, rows=5, mode="arrows", start=[2, 0], items=_MI, route="1 right, 4 up", showRoute=False), _TV(route=_R3)]],
    "exit": [[_TV(), _GM()]],
})
_sst(L, {
    "warm": [(bt.TF(7), bt.CM(7, "flower", "scatter")), (bt.SC(["ball"], ["cube", "cube", "cube"]), bt.BAL(["ball"], ["cube", "cube", "cube"])),
             (bt.PM("AB", "colors", 2, 1), bt.PM("AB", "objects", 2, 1)), (bt.JG(0.5, 1, 0), bt.JG(0.5, 1, 0))],
    "prereq": [(bt.TV([[1, 1, "table"], [1, 1, "plate"], [2, 1, "plate"]], cols=3, rows=3), bt.S3("cuboid", show=["faces2d"])),
               (bt.POS("ball"), bt.TV([[1, 1, "box"], [2, 1, "ball"]], cols=3, rows=3, view="side"))],
    "ido": [(_TV(view="side"), _GM()), (_TV(words=True), _GM())],
    "wedo": [(_TV(view="side"), _GM()), (_TV(words=True), _GM()), (_TV(words=True), _GM()), (_TV(route=_R1), _GM(route="1 up, 2 right, 1 up", showRoute=True))],
    "youdo": [(_TV(view="side"), _GM()), (_TV(view="side"), _GM()), (_TV(words=True), _GM()), (_TV(route=_R2), _GM(route="1 up, 2 right, 3 down, 1 left", showRoute=False)),
              (_TV(view="side"), _GM()), (_TV(view="side"), _GM()), (_TV(words=True), _GM()), (_TV(words=True), _GM()),
              (_TV(route=_R3), bt.GM(cols=4, rows=5, mode="arrows", start=[2, 0], items=_MI, route="1 right, 4 up", showRoute=False))],
    "exit": [(_TV(view="side"), _GM())],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many flowers on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'flower', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to the apple', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 1}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 1, 0]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the table seen from above.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the right picture (the table top with 2 plates)', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the ball next to the box.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the right picture (the ball is next to the box)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "ido": [
        dict(mode='say', prompt='Find things on the map.', frame='I can see a ___.', correct_when='Points to it and says it (or points while the adult says it): “I can see a playground.”', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='say', prompt='Find the playground next to the school.', frame='The playground is ___ the school.', correct_when='Points to it and says it (or points while the adult says it): “The playground is next to the school.”', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Find the parking lot.', frame='I can see a parking ___.', correct_when='Points to it and says it (or points while the adult says it): “I can see a parking lot.” It has cars in it.', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='say', prompt='Tell me where the parking lot is.', frame='The parking lot is ___ the road.', correct_when='Says it (or points while the adult says it): “The parking lot is above the road.”', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='say', prompt='Find the palm trees.', frame='The garden is ___ the parking lot.', correct_when='Points to it and says it (or points while the adult says it): “The garden is next to the parking lot.” It is above the road.', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='build', prompt='Show the way from the school to the garden.', correct_when='Builds it: out of the school door, along the path, over the crossing, to the garden', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']], 'route': '1 up, 2 right, 1 up', 'showRoute': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the playground.', correct_when='Points to the playground (the orange place with the slide), below the road', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Point to the parking lot.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the parking lot (the gray place with the cars), at the top', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Point to the place next to the parking lot, at its side.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the garden with the palm trees (top right)', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Trace the way from the school to the soccer field with your finger.', correct_when='Points to or traces a line out of the school door, along the path, down to the soccer field (at the bottom)', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']], 'route': '1 up, 2 right, 3 down, 1 left', 'showRoute': False}),
        dict(mode='point', prompt='Point to the school.', correct_when='Points to the school (the building with the door), below the road on the left', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Point to the road.', correct_when='Points to the road (gray with white lines), across the middle of the map', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Point to the place below the school.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the soccer field (green, at the bottom)', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Point to the place next to the garden, at its side.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the parking lot (the gray place with the cars), top left', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
        dict(mode='point', prompt='Trace the way from the soccer field to the garden with your finger.', correct_when='Points to or traces a line from the soccer field, up the path at the side, along the footpath, over the crossing, to the garden (top right)', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [2, 0], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']], 'route': '1 right, 4 up', 'showRoute': False}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the road.', correct_when='Points to names a place (school, playground, parking lot, road, soccer field, garden); points to the road ...', tool={'k': 'gridmap', 'cols': 4, 'rows': 5, 'mode': 'arrows', 'start': [1, 2], 'items': [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']]}),
    ],
})
