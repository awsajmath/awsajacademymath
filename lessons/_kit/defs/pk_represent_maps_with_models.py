"""PK4 · Represent maps with models (WRM Reception Summer Block 5 Step 9).
Sources: the teaching slides (Sam's farm map made into a farm model; describe the position of the horses, cow, ducks
and sheep; Your turn: recreate a park or farm scene with small-world and construction toys), the step page (notes and
guidance, key questions, sentence stems "I have made a ___." and "The ___ is positioned next to the ___.", adult-led
learning: a map of the school area built with small construction, a street in box modeling, mazes) and its Guide D
teaching guide. All pictures are redrawn: a picture map on paper and the same scene as a model on a tray."""
from lessons import _gd
from defs._pk_a import line_of, numcards, container, pos, frame
from defs._pk_b10 import V, scene, side, stack, caption, arrow, opts, land

F = lambda s: frame(s, pad=10)
FARM = [("tree", .14, .28, 74), ("cow", .4, .26, 84), ("ducks", .27, .76, 120), ("sheep", .76, .74, 76)]
SWAP = [("tree", .14, .28, 74), ("sheep", .4, .26, 76), ("ducks", .27, .76, 120), ("cow", .76, .74, 84)]
PARK = [("park", .25, .3, 110), ("tree", .75, .3, 80), ("pond", .5, .76, 120)]
HOME = [("house", .22, .32, 96), ("tree", .55, .32, 80), ("pond", .72, .78, 110)]
LANE = [("tree", .2, .3, 80), ("sheep", .48, .3, 76), ("house", .78, .32, 90), ("pond", .45, .78, 110)]
LANE_SWAP = [("tree", .2, .3, 80), ("house", .48, .32, 90), ("sheep", .78, .3, 76), ("pond", .45, .78, 110)]
SCHOOL = [("tree", .2, .3, 80), ("house", .48, .3, 96), ("ducks", .74, .74, 120)]


def _map(items, W=420, H=280, **k):
    return scene(items, W, H, style="map", **k)


def _model(items, W=420, H=280, **k):
    return scene(items, W, H, style="model", **k)


def MAPG(items, cols=8, rows=5, goal=None):
    """the grid map tool as this problem's picture map: each (name, fx, fy, size) goes in the square at the same place
    (a word card), and a bug starts in the bottom-left corner to walk to things ("next to")."""
    sq = lambda fx, fy: [min(cols - 1, int(fx * cols)), rows - 1 - min(rows - 1, int(fy * rows))]
    its = [sq(fx, fy) + [n] for n, fx, fy, *_ in items if n and n != "x"]
    d = {"k": "gridmap", "cols": cols, "rows": rows, "items": its, "start": [0, 0], "mode": "arrows"}
    xs = [sq(fx, fy) for n, fx, fy, *_ in items if n == "x"]
    if xs: d["goal"] = xs[0]
    return d


L = dict(
    id="PK_Represent_maps_with_models", warm_h=30, check_h=46,
    tools=["gridmap", "grid", "counters", "shapes3d"],
    grade="PK4",
    title="Represent maps with models",
    ican="I can build a model of a map.",
    ccss="",
    wrm="WRM Reception · Summer Block 5 · Step 9",
    warm_domains=["Number", "Capacity"],
    prereq=[
        dict(q=f'Circle the cat <b>next to</b> the box.{V(stack(F(pos("cat", "in", "box", W=210, H=150)), F(pos("cat", "next", "box", W=210, H=150)), gap=18))}',
             a="the bottom picture (the cat is next to the box)", slide="Circle the cat next to the box."),
        dict(q=f'Circle the pond on the map.{V(_map([("house", .2, .32, 90), ("pond", .7, .7, 120), ("tree", .72, .28, 76)], W=380, H=250))}',
             a="the blue pond (bottom right)", slide="Circle the pond on the map."),
    ],
    intro=dict(
        vocab=[("map", "a picture that shows where things are"), ("model", "a small copy we build"), ("next to", "right beside")],
        svg=side(caption(_map(FARM, W=300, H=200), "map"), arrow(), caption(_model(FARM, W=300, H=200), "model"), gap=24),
        rule="A model shows the map. Each thing goes in the same place.",
        stem="The ___ is next to the ___.",
    ),
    ido=[
        dict(prompt="Find things on the farm map.", svg=_map(FARM, W=520, H=340, fence=.5),
             a="a tree, a cow, a fence, ducks in a pond and sheep",
             notes="SAY: 'This is a map of a farm. A map shows where things are.' Point to each thing and name it: tree, cow, fence, pond, ducks, sheep. "
                   "Children point on their own copy and say each word with you."),
        dict(prompt="Show the cow on the model. Use the map.",
             svg=side(_map(FARM, W=330, H=220, fence=.5), arrow(), _model([("tree", .14, .28, 60), ("cow", .4, .26, 66), (None, .27, .76, 70), (None, .76, .74, 70)], W=330, H=220, fence=.5), gap=20),
             a="The cow goes at the top, next to the tree. “The cow is next to the tree.”",
             notes="Put a tray beside the big map. SAY: 'I am making a model. A model is a small copy.' Put the toy tree first, in the same place as on the map. "
                   "Point to the cow on the map, then put the toy cow in the same place. SAY: 'The cow is next to the tree.' Children say it with you."),
    ],
    wedo=[
        dict(prompt="Find the ducks.", svg=_map(FARM, W=520, H=340, fence=.5),
             a="in the pond. “The ducks are in the pond.”",
             notes="ASK: 'Where are the ducks?' A child points on the map. All say: 'The ducks are in the pond.' A child puts toy ducks in a blue pond (a plate or felt) on the tray."),
        dict(prompt="Show the sheep on the model.",
             svg=side(_map(FARM, W=330, H=220, fence=.5), arrow(), _model([("tree", .14, .28, 60), ("cow", .4, .26, 66), ("ducks", .27, .76, 96), (None, .76, .74, 70)], W=330, H=220, fence=.5), gap=20),
             a="at the bottom, next to the pond. “The sheep are next to the pond.”",
             notes="ASK: 'Where are the sheep on the map?' Point: at the bottom, next to the pond. A child puts the toy sheep on the tray in the same place. "
                   "ASK: 'Is it the same place?' All say: 'The sheep are next to the pond.'"),
        dict(prompt="Compare the model and the map.",
             svg=side(caption(_map(FARM, W=330, H=220, fence=.5), "map"), caption(_model(SWAP, W=330, H=220, fence=.5), "model"), gap=40),
             a="No. The cow and the sheep are in the wrong places. Swap them.",
             notes="Point to the cow on the map, then on the model. ASK: 'Is the cow in the same place?' (no) Do the same for the sheep. "
                   "A child swaps the cow and the sheep on the tray. Check again: 'Now the model matches the map.'"),
        dict(prompt="Show a park model with blocks and toys.", svg=_map(PARK, W=520, H=340),
             a="a model with the swings, the tree and the pond in the same places. “I have made a park.”",
             notes="Name each thing on the park map. ASK: 'What will you use to make the pond?' (a blue plate, blue paper) 'the tree?' (a block, a toy tree). "
                   "Groups build the park on a tray, one thing at a time, looking at the map. Each group says: 'I have made a park. The tree is next to the swings.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the tree on the map and the model.",
             svg=stack(caption(_map(HOME, W=260, H=160), "map", fs=22), caption(_model(HOME, W=260, H=160), "model", fs=22), gap=14, write=True),
             a="the tree on the map and the tree on the model (both next to the house)"),
        dict(stars=1, prompt="Draw the ducks on the model.",
             svg=stack(caption(_map([("house", .22, .32, 90), ("ducks", .62, .7, 130)], W=260, H=160), "map", fs=22), caption(_model([("house", .22, .32, 86), ("pond", .62, .7, 130)], W=260, H=160), "model", fs=22), gap=14, write=True),
             a="ducks drawn in the pond on the model"),
        dict(stars=2, prompt="Circle the model that matches the map.",
             svg=stack(caption(_map(LANE, W=260, H=160), "map", fs=22), F(_model(LANE_SWAP, W=260, H=160)), F(_model(LANE, W=260, H=160)), gap=14, write=True),
             a="the bottom model (the sheep is next to the tree, as on the map)"),
        dict(stars=3, prompt="Draw the tree on the model.",
             svg=stack(caption(_map(HOME, W=260, H=160), "map", fs=22), caption(_model([("house", .22, .32, 86), ("pond", .72, .78, 100)], W=260, H=160), "model", fs=22), gap=14, write=True),
             a="a tree drawn next to the house, at the top (as on the map)"),
    ],
    exit=[
        dict(wide=True, prompt="1. Find the house on the map. 2. Find it on the model.",
             svg=side(caption(_map(SCHOOL, W=260, H=160), "map", fs=22), caption(_model(SCHOOL, W=260, H=160), "model", fs=22), gap=40), work="",
             a="points to the house on both; “The house is next to the tree.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Count the apples. Circle the number.{V(stack(line_of("apple", 5, s=64, gap=18), numcards([4, 5, 6], w=64, h=76, fs=50, gap=22, write=False), gap=18))}',
         a="5", slide="Count the apples. Circle the number.", strand="Number", when="last month", calc=False),
    dict(q=f'Circle the <b>full</b> cup.{V(side(F(container("cup", 0.15, s=120)), F(container("cup", 1.0, s=120)), gap=40))}',
         a="the cup on the right", slide="Circle the full cup.", strand="Capacity", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will look at a map. We will build a model of it."

# ---------- Guide D (Reception Sum B5 Step 9), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 9 · Represent maps with models"
L["guide_url"] = "https://drive.google.com/file/d/1Ofi48i8ARAOHZo7NxLnglvGEphLRlMXD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A model can show a map: we build a small-world scene so each thing sits where it is on the map, and say “The ___ is next to the ___.”</p>
<div class="dnm"><b>Do not miss:</b> each object goes in the same place as on the map. It is not free play.</div>
<h4>Key model</h4><p>A farm map beside a tray: put each toy where its picture is on the map.</p>
<h4>Avoid</h4><p>Drawing their own maps (next lesson). Scale, keys and compass directions.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: counting to 5, full and empty.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the cat next to the box.</li><li>Name things on a map: point to the pond.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name what is on a map or use “next to”, stay with the last lesson (explore mapping): point and name each thing first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>map</b> = a picture that shows where things are</li><li><b>model</b> = a small copy we build</li><li><b>next to</b> = right beside</li></ul>
<h4>Teacher words</h4><ul><li>“What can you see on the map?”</li><li>“What will you use to make a ___?”</li><li>“Does your model match the map?”</li></ul>
<h4>Routine</h4><p>See it on the map, find the toy, put it in the same place, say where it is.</p>
<h4>Resources</h4><p>A big farm map and a park map (print the slides), a tray, small-world animals and trees, blocks, boxes and tubes, blue paper or plates for ponds.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name everything on the farm map.</li><li>Put the tree, then the cow, on the tray in the same places.</li><li>Say: “The cow is next to the tree.”</li></ol>
<h4>Watch for</h4><ul><li><b>Puts toys anywhere:</b> “Look at the map. Where is the cow? Put yours there too.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Place the ducks and the sheep, spot the mistake on a model, then groups build a park model from the park map.</p>
<h4>Watch for</h4><ul><li><b>Wants an exact copy:</b> “It only needs the same place. A block can be the tree.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the map and the model. Keep real toys and a tray on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find it on the map, put it in the same place on the model. Leave the ★★★ drawing until matching is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child points to the house on the map, then on the model.</li><li>Child says: “The house is next to the tree.”</li></ul>
<h4>Show call</h4><p>Hold the map beside a child's model. “Point to the sheep on the map. Now on your model. Are they in the same place?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I have made a ___.” “The ___ is next to the ___.”</p><h4>Support</h4><p>A map drawn on big paper so children can put real toys on it before they draw.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 9 slides and adult-led ideas (a farm map and model, park and farm scenes, a school-area map, box-model streets, block mazes). Books: The Secret Path, In Every House, on Every Street.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.",
    steps=["Read each box aloud.", "Children point first.", "Then they circle.", "Check the answers together."],
    point="Warm-up is review, not new learning. Box 1 is easier. Box 2 is harder.",
    tier2="Touch and count each apple. Use 2 real cups: one full, one nearly empty.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cat next to the box.",
        steps=["Look at both pictures.", "Find the cat beside the box.", "Circle it."],
        tools=[{"k": "counters", "n": 1, "color": "red"}],
        point="Next to means beside, not inside. The place word tells where the cat is.", say="“Where is the cat? How do you know?”", ell="Show “next to” with a teddy and a box. Frame: “The cat is next to the box.”",
        tier2="Act it: a child stands next to a chair, then sits in a box or hoop.",
        watch="Circling the cat in the box. Response: “Is it in or next to? Next to is beside.”"),
    _gd(intro="In this problem we look at a map. Where is the pond?",
        steps=["Name each thing on the map.", "Find the blue pond.", "Circle it."],
        tools=[MAPG([("house", .2, .32), ("pond", .7, .7), ("tree", .72, .28)], 6, 4)],
        point="A map uses pictures for real things: the blue shape is the water of the pond.", say="“What can you see on the map?”", ell="Point and say: house, tree, pond. Children repeat each word.",
        tier2="Hold a blue plate: “This is a pond.” Then find it on the map.",
        watch="Circling the tree. Response: “A pond has water. Which one is blue?”",
        stuck="Gate: if a child cannot name things on a map, point and name with them before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: map, model, next to.", point="A model shows the map. Each thing goes in the same place.",
                       ell="Pre-teach 3 words: map (hold up a paper map), model (hold up the tray), next to (put 2 toys side by side).",
                       student="“The ___ is next to the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the map and the tray side by side all lesson. Touch the map, then the tray.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we look at a farm map. What can you see?",
        steps=["Point to each thing.", "Say its name: tree, cow, fence, pond, ducks, sheep.", "Children say it after you."],
        tools=[MAPG(FARM)],
        point="A map is a picture from above. It shows what is there and where.", say="“What can you see on the map?”", student="“I can see a cow.”",
        ell="Point and name; children echo. Frame: “I can see a ___.”", tier2="Give the real toys to hold as each one is named.",
        watch="Naming without pointing. Response: “Show me where it is.”"),
    _gd(intro="In this problem we build the model. Where does the cow go?",
        steps=["Put the toy tree in the same place as the map.", "Find the cow on the map.", "Put the toy cow in the same place.", "Say: “The cow is next to the tree.”"],
        tools=[MAPG(FARM)],
        point="Each toy goes where its picture is on the map, so the model shows the same places.", say="“Where is the cow on the map? Put it there.”", student="“The cow is next to the tree.”",
        ell="Point to the map, then to the tray: “here ... here”.", tier2="Put the map under a clear tray so toys sit right on the pictures.",
        watch="Putting the cow anywhere. Response: “Look at the map. Same place.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the ducks on the map.",
        steps=["Find the ducks.", "Say where they are: in the pond.", "Put toy ducks in the pond on the tray."],
        tools=[MAPG(FARM)],
        point="Say where a thing is with a place word: in, next to. The word tells someone where to look.", say="“Where are the ducks?”", student="“The ducks are in the pond.”",
        ell="Frame: “The ___ are in the ___.”", tier2="Forced choice: “In the pond or next to the tree?”",
        watch="Saying only “there”. Response: “Use a place word: in, next to.”"),
    _gd(intro="In this problem we put the sheep on the model.",
        steps=["Find the sheep on the map.", "Say: “next to the pond”.", "Put the toy sheep there.", "Check: same place?"],
        tools=[MAPG(FARM)],
        point="Look at the map first: what is the sheep next to? Put the toy in the same place.", say="“Is it the same place? How do you know?”", student="“The sheep are next to the pond.”",
        ell="Frame: “The sheep are next to the ___.”", tier2="Point on the map with one hand and on the tray with the other.",
        watch="Putting the sheep next to the cow. Response: “Check the map. What are the sheep next to?”"),
    _gd(intro="In this problem we check the model. Does it match the map?",
        steps=["Find the cow on the map, then on the model.", "Same place? No.", "Check the sheep too.", "Swap the cow and the sheep."],
        tools=[dict(MAPG(FARM), label="Grid map: the map"), dict(MAPG(SWAP), label="Grid map: the model")],
        point="Check one thing at a time. Same animals is not enough; each must be in the same place.", say="“Is the cow in the same place?”", student="“No. The cow goes next to the tree.”",
        ell="Thumbs up for “same”, thumbs down for “not the same”.", tier2="Cover all but one animal; check one at a time.",
        watch="Saying “yes” because the same animals are there. Response: “Same animals, but are they in the same places?”"),
    _gd(intro="In this problem we build a park model from the map.",
        steps=["Name the swings, the tree and the pond.", "Choose a toy or block for each.", "Put each one in its place.", "Say: “I have made a park.”"],
        tools=[MAPG(PARK), {"k": "shapes3d", "shapes": ["cube", "cuboid", "cylinder"]}],
        point="A blue plate can stand for the pond, because a pond is water. Choose things like the map.", say="“What will you use to make the pond?”", student="“I have made a park. The tree is next to the swings.”",
        ell="Frame: “I used a ___ for the ___.”", tier2="Start with 2 things only: the tree and the pond.",
        watch="Building a random scene. Response: “Look at the map first. What goes here?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the tree on the map and on the model.",
        steps=["Find the tree on the map.", "Circle it.", "Find the tree on the model.", "Circle it."],
        tools=[MAPG(HOME, 6, 4)],
        point="The tree is on the map and on the model: the same thing, shown 2 ways.", ell="Frame: “The tree is next to the house.”", tier2="Give a toy tree to hold while looking.",
        tell="“Find it on both.”",
        watch="Circling only one tree. Response: “It is on the map and on the model. Find 2.”"),
    _gd(intro="In this problem we draw the ducks on the model.",
        steps=["Look at the map: the ducks are in the pond.", "Find the pond on the model.", "Draw the ducks in the pond."],
        tools=[{"k": "counters", "n": 2, "color": "yellow"}],
        point="On the map the ducks are in the pond, so draw them in the pond.", ell="Frame: “The ducks are in the pond.”", tier2="Put 2 yellow counters on the pond first, then draw.",
        tell="“Draw them in the pond.”",
        watch="Drawing the ducks next to the house. Response: “Look at the map. Where are the ducks?”"),
    _gd(intro="In this problem we find the model that matches the map.",
        steps=["Find the sheep on the map: next to the tree.", "Look at each model.", "Find the sheep next to the tree.", "Circle that model."],
        tools=[dict(MAPG(LANE), label="Grid map: the map"), dict(MAPG(LANE_SWAP), label="Grid map: model A"), dict(MAPG(LANE), label="Grid map: model B")],
        point="★★ A good model has the same things in the same places. Check where the sheep is.", ell="Frame: “This model matches. The sheep is next to the tree.”", tier2="Check one thing at a time; cover the rest.",
        tell="“Look at where the sheep is.”",
        watch="Circling the first model because it has the same animals. Response: “Same animals. Same places?”"),
    _gd(intro="In this problem we draw the tree on the model.",
        steps=["Find the tree on the map.", "Say where it is: next to the house.", "Draw the tree next to the house on the model."],
        tools=[MAPG(HOME, 6, 4)],
        point="★★★ Look at the map: what is the tree next to? Draw it in the same place.", ell="Frame: “The tree is next to the house.”", tier2="Point to the gap first: “here?” then draw.",
        tell="“Look at the map first.”",
        watch="Drawing the tree by the pond. Response: “Is the tree next to the pond on the map?”", reveals="Reads a position on the map and uses it on the model."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the house on the map and on the model.",
        steps=["Point to the house on the map.", "Point to the house on the model.", "Say: “The house is next to the tree.”"],
        tools=[MAPG(SCHOOL)],
        point="Match a thing on a map to the model and say where it is.", reveals="Matches the house on both and uses “next to”. Note who names it but cannot say where.",
        ell="Frame: “The ___ is next to the ___.”", tier2="Allow pointing first, then the stem with the teacher.",
        watch="Pointing to the tree on the model. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[1], _E[0], w.pattern_next(["star", "ball", "star", "ball"], ["ball", "star", "car"], "star", when="last month")])
