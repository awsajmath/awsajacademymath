"""PK4 · Replicate and build scenes and constructions (Summer Block 5, Step 4).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 4: the teaching slides (a grass mat; a girl opposite the
tree, a house in between the girl and the tree, a squirrel behind the tree, a car in front of the house; a copy of the
scene: what is the same? what is different?), the step page (notes and guidance, key questions, sentence stems, adult-led
activities: build a small-world scene and a partner copies it; copy a scene of different-sized houses with large
construction; recreate scenes from stories outdoors) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import side, stack, frame, dice, towers, pattern, pos, INK
from defs._pk_b3 import dish, arrow
from defs._pk_b9c import scene, tower, blocks_house

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)
R, B, Y, G = "#e8524a", "#2f6fd1", "#f2c300", "#3fae5a"
PINK = "#e85d9a"

# the class scene (slides): tree, girl opposite the tree, house in between, cat behind the tree, car in front of the house
FULL = [("cat", 152, 152, 54), ("tree", 95, 185, 150), ("house", 225, 178, 110), ("child", 355, 190, 84, PINK), ("car", 225, 228, 70)]
PART = [("tree", 95, 185, 150), ("house", 225, 178, 110)]


def _sc(spec, W=440, H=250):
    return scene(spec, W, H)


L = dict(
    id="PK_Replicate_and_build_scenes_and_constructions", warm_h=30, check_h=46,
    tools=["cube", "counters", "timer"],
    grade="PK4",
    title="Replicate and build scenes and constructions",
    ican="I can copy a scene.",
    ccss="K.G.B.5",
    wrm="WRM Reception · Summer Block 5 · Step 4",
    warm_domains=["Number", "Height"],
    warm=[
        dict(low=dict(q=f'Count the dots.{V(dice(5, s=130))}', a="5", slide="Count the dots."),
             high=dict(q=f'Circle the plates that are shared equally.{V(side(F(side(dish(2, "apple", s=56, W=170, H=110), dish(2, "apple", s=56, W=170, H=110), gap=10)), F(side(dish(3, "apple", s=56, W=170, H=110), dish(1, "apple", s=56, W=170, H=110), gap=10)), gap=24))}',
                       a="the 2 plates with 2 apples each (on the left)", slide="Circle the plates that are shared equally.")),
        dict(low=dict(q=f'Circle the <b>taller</b> tower.{V(towers([2, 5], s=44, gap=70))}', a="the tower of 5 (on the right)", slide="Circle the taller tower."),
             high=dict(q=f'Draw what comes next.{V(pattern(["apple", "banana", "apple", "banana", "apple"], s=64))}', a="a banana", slide="Apple, banana, apple, banana, apple. Draw what comes next.")),
    ],
    prereq=[
        dict(q=f'Circle the cat <b>behind</b> the tree.{V(side(F(scene([("tree", 95, 175, 170), ("cat", 135, 190, 70)], 200, 200)), F(scene([("cat", 140, 120, 64), ("tree", 95, 175, 170)], 200, 200)), gap=30))}',
             a="the second picture (the cat is behind the tree)", slide="Circle the cat behind the tree."),
        dict(q=f'Circle the 2 towers that are the <b>same</b>.{V(side(tower([R, B, Y], s=50), tower([B, R, Y], s=50), tower([R, B, Y], s=50), gap=60))}',
             a="the first and the last tower (red, blue, yellow)", slide="Circle the 2 towers that are the same."),
    ],
    intro=dict(
        vocab=[("copy", "make it the same"), ("same", "just like it"), ("different", "not the same")],
        svg=side(scene([("tree", 60, 140, 110), ("house", 160, 136, 80), ("car", 160, 165, 50)], 230, 180),
                 arrow(), scene([("tree", 60, 140, 110), ("house", 160, 136, 80), ("car", 160, 165, 50)], 230, 180), gap=20),
        rule="To copy a scene, put each thing in the same place.",
        stem="The ___ is ___ the ___.",
    ),
    ido=[
        dict(prompt="Find where each thing goes.", svg=_sc(FULL),
             a="The girl is opposite the tree. The house is in between. The cat is behind the tree. The car is in front of the house.",
             notes="Build it with real toys on a green mat, one thing at a time. SAY: 'I put the tree here.' 'I put the girl opposite the tree.' "
                   "'I put the house in between the girl and the tree.' 'The cat is behind the tree.' 'The car is in front of the house.' Children point to each thing as you say its place."),
        dict(prompt="Show the same scene. Use the same places.", svg=side(F(scene([("cat", 106, 116, 42), ("tree", 65, 141, 114), ("house", 153, 135, 84), ("child", 242, 145, 64, PINK), ("car", 153, 172, 52)], 300, 190)), F(scene([("tree", 65, 141, 114), ("house", 153, 135, 84)], 300, 190)), gap=24),
             a="a copy with the girl opposite the tree, the house in between, the cat behind the tree and the car in front of the house",
             notes="Leave your scene on show. Build the copy next to it, saying the place of each thing: 'My tree is here, the same. My car is in front of the house, the same.' "
                   "Point from one scene to the other for each thing. SAY: 'My scene is the same because the car is in front of the house.'"),
    ],
    wedo=[
        dict(prompt="Compare the scenes: same or different?", svg=side(F(scene([("cat", 106, 116, 42), ("tree", 65, 141, 114), ("house", 153, 135, 84), ("child", 242, 145, 64, PINK), ("car", 153, 172, 52)], 300, 190)), F(scene([("cat", 106, 116, 42), ("tree", 65, 141, 114), ("house", 153, 135, 84), ("child", 242, 145, 64, PINK), ("car", 30 + 25, 170, 52)], 300, 190)), gap=24),
             a="Same: the tree, the house, the girl and the cat. Different: the car is next to the tree, not in front of the house.",
             notes="Show both scenes. ASK: 'What is the same?' Children point: tree, house, girl, cat. ASK: 'What is different?' (the car) "
                   "'Where is the car here? Where is it there?' A child moves the toy car to make the copy the same. All say: 'The car is in front of the house.'"),
        dict(prompt="Find the place for the ball. Show the same scene.", svg=side(F(scene([("bench", 150, 170, 120), ("teddy", 150, 92, 60), ("ball", 150, 172, 44)], 300, 200)),
                                                                        F(scene([("bench", 150, 170, 120), ("teddy", 150, 92, 60)], 300, 200)), gap=24),
             a="under the bench (the teddy is on the bench)",
             notes="Set out a toy bench, a teddy and a ball like the first picture. Build the copy, leaving the ball out. ASK: 'Where does the ball go?' "
                   "A child puts it under the bench. All say: 'The ball is under the bench.'"),
        dict(prompt="Show the same tower.", svg=side(tower([R, B, Y], s=70), arrow(), tower(["w"] * 3, s=70, outline=True), gap=40),
             a="red at the bottom, then blue, then yellow at the top",
             notes="Show a cube tower: red, blue, yellow. ASK: 'Which block is at the bottom?' (red) 'Next?' (blue) 'At the top?' (yellow) "
                   "A child builds the same tower with real cubes, bottom first. Stand the towers side by side: 'Is it the same?'"),
        dict(prompt="Show the same house with blocks.", svg=side(blocks_house(s=80), arrow(), blocks_house(s=80, outline=True), gap=40),
             a="a red block and a blue block side by side, the yellow roof on top",
             notes="Show a block model: 2 square blocks side by side and a triangle roof. ASK: 'What did I use?' (2 blocks and a triangle) "
                   "Children copy it with real blocks. SAY: 'The roof is on top. The red block is next to the blue block.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the copy that is the same.",
             svg=_w(stack(frame(scene([("tree", 70, 140, 120), ("house", 175, 136, 90), ("ball", 175, 162, 36)], 250, 170), pad=8, fill="#fff7d6"),
                          side(F(scene([("tree", 70, 140, 120), ("house", 175, 136, 90), ("ball", 70, 166, 36)], 250, 170)),
                               F(scene([("tree", 70, 140, 120), ("house", 175, 136, 90), ("ball", 175, 162, 36)], 250, 170)), gap=24), gap=22)),
             a="the picture on the right (the ball is in front of the house)"),
        dict(stars=1, prompt="Color the tower the same.", svg=_w(side(tower([G, R, B], s=78), arrow(), tower(["w"] * 3, s=78, outline=True), gap=50)),
             a="green at the bottom, red in the middle, blue at the top"),
        dict(stars=2, prompt="Draw the ball in the same place.",
             svg=_w(side(F(scene([("table", 105, 195, 130), ("ball", 105, 196, 56)], 210, 220)), F(scene([("table", 105, 195, 130)], 210, 220)), gap=20)),
             a="a ball drawn under the table"),
        dict(stars=3, prompt="Circle what is different.",
             svg=_w(stack(F(scene([("bench", 120, 168, 110), ("cat", 120, 98, 60), ("pot", 220, 170, 80)], 260, 190)),
                          F(scene([("bench", 120, 168, 110), ("cat", 120, 172, 52), ("pot", 220, 170, 80)], 260, 190)), gap=20)),
             a="the cat (it is on the bench, then under the bench)"),
    ],
    exit=[
        # picture fixes (4 Dec): one paper task to circle; the toy build and "where is the cat?" stay in the teacher note
        dict(wide=True, prompt="Circle the cat behind the tree.",
             svg=side(F(scene([("tree", 120, 195, 160), ("cat", 126, 200, 60), ("house", 290, 190, 120)], 420, 240)),
                      F(scene([("cat", 178, 165, 60), ("tree", 120, 195, 160), ("house", 290, 190, 120)], 420, 240)), gap=40), work="",
             a="the second picture (the cat is behind the tree). Then with toys: copies the scene and says “The cat is behind the tree.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Sum B5 Step 4), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 4 · Replicate and build scenes and constructions"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To copy a scene, put each thing in the same place. Children say where things go: “The ___ is ___ the ___.”</p>
<div class="dnm"><b>Do not miss:</b> copy WHERE each thing goes, not just WHAT it is. Say the position word every time.</div>
<h4>Key model</h4><p>Two green mats side by side: the teacher's scene stays on show; the copy is built next to it, one thing at a time.</p>
<h4>Avoid</h4><p>Drawing maps, left and right. Keep it hands-on with real toys and blocks.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, height, sharing, pattern.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find the cat behind the tree.</li><li>Find 2 towers that are the same.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot point to “behind” or “in front of” with real toys, act it out on a table first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>copy</b> = make it the same</li><li><b>same</b> = just like it</li><li><b>different</b> = not the same</li></ul>
<h4>Teacher words</h4><ul><li>“What will you use to build?”</li><li>“Where does the ___ go?”</li><li>“What is the same? What is different?”</li></ul>
<h4>Routine</h4><p>Look at one thing, say where it is, put it in the same place, check: same?</p>
<h4>Resources</h4><p>Green mats or trays, small-world toys (tree, house, people, cat, car), a toy bench, a teddy, a ball, cubes, wooden blocks with a triangle roof.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build one thing at a time; say its place.</li><li>Copy the scene next to it.</li><li>Point from scene to copy for each thing.</li></ol>
<h4>Watch for</h4><ul><li><b>Copies the toys, not the places:</b> “Look: where is the car? Put yours in the same place.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Spot the difference in a copy, finish a copy (the ball under the bench), then copy a cube tower and a block house.</p>
<h4>Watch for</h4><ul><li><b>Places things randomly:</b> build one thing at a time from the model; keep the model on show.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Real toys and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: copy one thing in the same place and say where it is. Leave the spot the difference (★★★) until copying is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, with real toys)</h4><ul><li>On paper: circle the cat behind the tree (the second picture).</li><li>Then with real toys: the child copies the scene (a tree, a cat behind the tree, a house next to it) and says: “The cat is behind the tree.”</li></ul>
<h4>Show call</h4><p>Show two built scenes. “What is the same? What is different?” Praise a position word used well.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is ___ the ___.” “It is the same because ___.” “It is different because ___.”</p><h4>Support</h4><p>A photo of the model scene to copy from; real cubes before coloring.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 4 slides and adult-led ideas (build a scene and a partner copies it; copy a scene of different-sized houses with large construction; story scenes outdoors). Materials: green mats, small-world toys, cubes, wooden blocks.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: touch each dot; stand 2 real towers side by side; share real apples on 2 plates; say the pattern aloud.")
POS = {"k": "position"}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cat behind the tree.",
        steps=["Look at both pictures.", "Find the cat you can only see a little.", "Circle it."],
        tools=[{"k": "position", "obj": "teddy"}], point="Behind: the tree is in front, the cat is at the back. We see only part of the cat.", say="“Where is the cat? How do you know?”", ell="Frame: “The cat is behind the tree.”",
        tier2="Hide a toy cat behind a real object, then in front of it.",
        watch="Circling the cat in front. Response: “Can you see all of the cat? Behind means at the back.”"),
    _gd(intro="In this problem we find 2 towers that are the same.",
        steps=["Look at the bottom block of each tower.", "Then the middle, then the top.", "Circle the 2 that match."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}]}], point="Same means every block matches, bottom to top. One different block makes it different.", say="“Which 2 towers are the same?”", ell="Frame: “These are the same.”",
        tier2="Build the 3 towers with real cubes and stand them side by side.",
        watch="Circling the middle tower. Response: “Look at the bottom block. Is it red?”",
        stuck="Gate: if a child cannot spot same and different, compare 2 very close towers first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: copy, same, different.", point="To copy a scene, put each thing in the same place.",
                       ell="Pre-teach 3 words with real toys: copy (I do, you do), same (thumbs up), different (shake head).",
                       student="“The ___ is ___ the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Copy one thing at a time from a model on a tray next to the child.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we build a scene. We say where each thing goes.",
        steps=["Put the tree on the mat.", "Put the girl opposite the tree.", "Put the house in between.", "Put the cat behind the tree.", "Put the car in front of the house."],
        tools=[{"k": "position", "obj": "car"}, {"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "pink"}, {"kind": "car", "n": 1, "color": "blue"}, {"kind": "leaf", "n": 1, "color": "green"}]}], point="Each thing has a place. Saying the place helps us copy it the same way.", say="“I put the house in between the girl and the tree.”",
        student="“The car is in front of the house.”", ell="Point and say each place word: opposite, in between, behind, in front of.",
        tier2="Hand the child one toy at a time; say its place together.",
        watch="Children naming the toys only. Response: “Yes, a car. Where is the car?”"),
    _gd(intro="In this problem we copy my scene. Each thing goes in the same place.",
        steps=["Look at one thing in my scene.", "Say where it is.", "Put it in the same place in the copy.", "Check: is it the same?"],
        tools=[{"k": "position", "obj": "car"}, {"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "pink"}, {"kind": "car", "n": 1, "color": "blue"}, {"kind": "leaf", "n": 1, "color": "green"}]}], point="A copy has the same things in the same places. Check each thing against the model.", say="“My car is in front of the house. The same.”",
        student="“It is the same because ___.”", ell="Frame: “The ___ is ___ the ___.”", tier2="Build the copy on a tray right next to the model.",
        watch="Putting the car anywhere. Response: “Look at my scene. Where is the car? Put yours there.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare: same or different.",
        steps=["Point to each thing in the first scene.", "Find it in the second scene.", "Find the thing in a new place: the car.", "Say: “The car is different.”"],
        tools=[{"k": "position", "obj": "car"}], point="The toys are the same, but the car is in a different place. So the scenes are not the same.", say="“What is different? How do you know?”", student="“It is different because the car is next to the tree.”",
        ell="Thumbs up for same, shake head for different.", tier2="Check one thing at a time; cover the rest.",
        watch="Saying “all the same” because the toys match. Response: “Look where the car is.”"),
    _gd(intro="In this problem we copy the scene. Where does the ball go?",
        steps=["Look at the first scene.", "Find the ball: under the bench.", "Put the ball under the bench in the copy.", "Say: “The ball is under the bench.”"],
        tools=[{"k": "position", "obj": "ball"}], point="Look at the model: the ball is under the bench, so in the copy it goes under too.", say="“Where does the ball go?”", student="“The ball is under the bench.”",
        ell="Gesture under with a flat hand and a fist below it.", tier2="Use a real toy bench and ball.",
        watch="Putting the ball on the bench. Response: “Look again. Is the ball on or under?”"),
    _gd(intro="In this problem we build the same tower.",
        steps=["Find the bottom block: red.", "Then blue.", "Then yellow at the top.", "Stand the towers side by side: same?"],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}]}], point="Copy from the bottom up, because each block sits on the one below.", say="“Which block is at the bottom?”", student="“Red, blue, yellow. It is the same.”",
        ell="Say the colors with the class, pointing bottom to top.", tier2="Give the child just the 3 cubes needed.",
        watch="Building from the top color down. Response: “Start at the bottom. What is at the bottom?”"),
    _gd(intro="In this problem we build the same house with blocks.",
        steps=["Find the 2 square blocks.", "Put them side by side: red, then blue.", "Put the triangle roof on top."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}, {"k": "patternblocks", "set": "blocks", "pieces": ["square", "square", "triangle"]}], point="Copy a model: the same blocks in the same places. The roof sits on top.", say="“What did I use? Where does the roof go?”",
        student="“The roof is on top.”", ell="Frame: “I used ___ to build ___.”", tier2="Give the child the 3 blocks; build one block at a time.",
        watch="Putting the roof between the blocks. Response: “Look: where is the roof? On top.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the copy that is the same.",
        steps=["Look at the top picture.", "Find the ball: in front of the house.", "Find the copy with the ball in the same place.", "Circle it."],
        tools=[{"k": "position", "obj": "ball"}], point="A copy has the same things in the same places. Look where the ball is.", ell="Frame: “This one is the same.”", tier2="Put a counter on the ball in each picture.",
        tell="“Look where the ball is.”",
        watch="Circling the left picture. Response: “Is the ball in front of the house there?”"),
    _gd(intro="In this problem we color the tower the same.",
        steps=["Look at the bottom block: green.", "Color the bottom block green.", "Then red in the middle.", "Then blue at the top."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "green"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}], point="Copy a tower from the bottom up, because we build from the bottom.", ell="Say each color as you point: green, red, blue.",
        tier2="Build the tower with real cubes first, then color.", tell="“Start at the bottom.”",
        watch="Coloring top to bottom in the wrong order. Response: “Which block is at the bottom? Color that one first.”"),
    _gd(intro="In this problem we draw the ball in the same place.",
        steps=["Look at the first picture.", "Find the ball: under the table.", "Draw the ball under the table in the second picture."],
        tools=[{"k": "position", "obj": "ball"}], point="In the first picture the ball is under the table. A copy puts it in the same place.", ell="Frame: “The ball is under the table.”",
        tier2="Put a real ball under a real table first.", tell="“Look: is the ball on or under?”",
        watch="Drawing the ball on the table. Response: “Look at the first picture again. Under.”"),
    _gd(intro="In this problem we find what is different.",
        steps=["Look at the first picture.", "Look at the second picture.", "Find the thing in a new place.", "Circle it."],
        tools=[{"k": "position", "obj": "teddy"}], point="★★★ The bench and pot stayed. The cat moved from on the bench to under it.", ell="Frame: “It is different because the cat is under the bench.”",
        tier2="Check one thing at a time: bench, pot, cat.", tell="“Check each thing: is it in the same place?”",
        watch="Circling the pot. Response: “Is the pot in the same place? Yes. Look at the cat.”", reveals="Compares positions in two scenes. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we copy the scene with toys. We say where the cat is.",
        steps=["Look at both pictures.", "Find the cat behind the tree: we see only part of it.", "Circle it.", "Then with toys: copy the scene and say “The cat is behind the tree.”"],
        tools=[{"k": "position", "obj": "teddy"}, {"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "pink"}, {"kind": "car", "n": 1, "color": "blue"}, {"kind": "leaf", "n": 1, "color": "green"}]}], point="Copy the positions and say one position word.",
        reveals="Copies the places, not just the toys, and says “behind”. Note who needs the model next to them.",
        ell="Frame: “The ___ is behind the ___.”", tier2="Allow the child to copy one toy at a time.",
        watch="Putting the cat in front of the tree. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

L["warm4"] = [
    dict(q=f'Count the dots.{V(dice(5, s=130))}', a="5", slide="Count the dots.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>taller</b> tower.{V(towers([2, 5], s=62, gap=90))}', a="the tower of 5 (on the right)", slide="Circle the taller tower.", strand="Height", when="last term", calc=False),
    dict(q=f'Circle the plates shared equally.{V(side(F(side(dish(2, "apple", s=56, W=170, H=110), dish(2, "apple", s=56, W=170, H=110), gap=10)), F(side(dish(3, "apple", s=56, W=170, H=110), dish(1, "apple", s=56, W=170, H=110), gap=10)), gap=30))}',
         a="the left 2 plates (2 apples on each)", slide="Circle the plates shared equally.", strand="Sharing", when="last month", calc=False),
    dict(q=f'Draw what comes next.{V(pattern(["apple", "banana", "apple", "banana", "apple"], s=54))}', a="a banana", slide="Apple, banana, apple, banana, apple. Draw what comes next.",
         strand="Pattern", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will copy a scene."

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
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


MAP = lambda items, cols=5, rows=3: {"k": "gridmap", "char": "none", "cols": cols, "rows": rows, "items": items, "label": "Scene map"}
TW = lambda *cols: {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": c} for c in cols]}
SCENE = [[0, 1, "tree"], [0, 2, "cat"], [2, 1, "house"], [2, 0, "car"], [4, 1, "girl"]]
_add26(L, {
    "prereq": [
        _S(["Stand a toy cat behind a book.", "Then in front of the book.", "Which time can you see only a little of the cat?"],
           ["Point to the cat in each picture.", "Find the cat at the back of the tree."], "“Behind means at the back. The tree hides part of the cat.”",
           [{"k": "position", "obj": "teddy"}]),
        _S(["Build 3 towers: red, blue, yellow; blue, red, yellow; red, blue, yellow.", "Stand them side by side.", "Touch the bottom blocks, then the middle, then the top."],
           ["Point to the bottom block of each tower.", "Then the middle, then the top. Find 2 that match."], "“Same means every block matches.”", [TW("red", "blue", "yellow")]),
    ],
    "ido": [
        _S(["Put a green mat on the table.", "Put a tree, then the girl opposite it.", "Put the house in between, the cat behind the tree, the car in front of the house."],
           ["Point to each thing on the scene map.", "Say its place word."], "“Each thing has a place. I say the place so I can copy it.”", [MAP(SCENE)]),
        _S(["Keep my scene on one mat.", "Build the copy on a mat next to it.", "Move one toy at a time. Check it."],
           ["Point to one thing in my scene.", "Point to the same place in the copy."], "“Same things, same places: a copy.”", [MAP(SCENE)]),
    ],
    "wedo": [
        _S(["Build 2 scenes with the same toys.", "Move the car next to the tree in one scene.", "Children find what moved."],
           ["Point to each thing in scene 1, then in scene 2.", "The car is in a new place."], "“The toys are the same. The car is in a different place.”",
           [MAP(SCENE), MAP([[0, 1, "tree"], [0, 2, "cat"], [2, 1, "house"], [1, 1, "car"], [4, 1, "girl"]])]),
        _S(["Put a teddy on a toy bench and a ball under it.", "Build the copy: teddy on the bench.", "Put the ball under the bench."],
           ["Point to the ball in the first picture: under.", "Point under the bench in the copy."], "“The ball is under the bench, so in the copy it goes under too.”",
           [{"k": "position", "obj": "ball"}]),
        _S(["Build a tower: red, blue, yellow.", "Build the same tower next to it, bottom first.", "Stand them side by side."],
           ["Point to the bottom block: red.", "Then blue, then yellow at the top."], "“Copy from the bottom up: red, blue, yellow.”", [TW("red", "blue", "yellow")]),
        _S(["Give a red block, a blue block and a triangle block.", "Put the red and blue blocks side by side.", "Put the triangle roof on top."],
           ["Point to the 2 square blocks.", "Point to the roof on top."], "“Same blocks, same places: the roof is on top.”",
           [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "square", "triangle"]}]),
    ],
    "youdo": [
        _S(["Build a tree, a house and a ball in front of the house.", "Build 2 copies: the ball by the tree, the ball by the house.", "Find the copy that matches."],
           ["Put a finger on the ball in the top picture.", "Find the ball in the same place below."], "“Same place: the ball is in front of the house.”",
           [MAP([[0, 1, "tree"], [2, 1, "house"], [2, 0, "ball"]], cols=3, rows=2)]),
        _S(["Build a tower: green, red, blue.", "Build the same tower, bottom first."], ["Point to the bottom block: green.", "Color green, then red, then blue."],
           "“Start at the bottom: green, red, blue.”", [TW("green", "red", "blue")]),
        _S(["Put a ball under a real table.", "Point: the ball is under."], ["Point to the ball in the first picture.", "Draw the ball under the table in the second picture."],
           "“The ball is under the table. Draw it in the same place.”", [{"k": "position", "obj": "ball"}]),
        _S(["Put a toy cat on a bench and a pot next to it.", "Move the cat under the bench.", "Ask: what moved?"],
           ["Check the bench: same place.", "Check the pot: same. Check the cat: moved."], "“The cat was on the bench. Now it is under the bench.”",
           [{"k": "position", "obj": "teddy"}]),
    ],
    "exit": [
        _S(["Put a toy tree, a house and a cat on a mat.", "The child copies on a mat next to it.", "Child says where the cat is."],
           ["Point to the cat behind the tree.", "Point to the house next to the tree."], "“Same places. The cat is behind the tree.”",
           [MAP([[0, 1, "tree"], [0, 2, "cat"], [2, 1, "house"]], cols=3, rows=3)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Say the last number: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 5}],
          support=_S(["Put a counter on each dot.", "Move each counter as you count: 1 to 5."], ["Point to each dot.", "Check off each dot as you count."],
                     "“The last number is how many: 5.”", [{"k": "dotcards", "n": 5}, {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find the taller tower.", steps=["Look at the 2 towers.", "Check the bottoms are level.", "Find the one that goes up higher.", "Circle it."],
          point="With level bottoms, the taller tower reaches higher.", ell="Frame: “The tower of 5 is taller.”", tier2="Build towers of 2 and 5 cubes. Stand them side by side.",
          watch="Circling the tower of 2. Response: “Which one goes up higher?”",
          tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "tower of 2", "len": 2, "color": "red"}, {"name": "tower of 5", "len": 5, "color": "blue"}]}],
          support=_S(["Build towers of 2 and 5 cubes.", "Stand them side by side on the table."], ["Point to the top of each tower.", "The higher top is taller."],
                     "“Same bottom. The one that goes up higher is taller.”",
                     [{"k": "unitmeasure", "mode": "height", "items": [{"name": "tower of 2", "len": 2, "color": "red"}, {"name": "tower of 5", "len": 5, "color": "blue"}]}])),
    _gd26(intro="In this box we find plates shared equally.", steps=["Count the apples on each plate.", "Find 2 plates with the same.", "Circle them: 2 and 2."],
          point="Shared equally means each plate gets the same number.", ell="Frame: “Each plate has 2. It is fair.”", tier2="Share 4 real apples or counters onto 2 plates.",
          watch="Circling 3 and 1. Response: “Is 3 the same as 1? Is it fair?”", tools=[{"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "apples"}],
          support=_S(["Give 4 counters and 2 plates.", "Share: one for you, one for you.", "Count each plate: 2 and 2."], ["Point to each plate.", "Count: 2 and 2, the same. 3 and 1 is not."],
                     "“Equal means the same on each plate.”", [{"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "apples"}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say: apple, banana, apple, banana, apple.", "Say what comes next.", "Draw a banana."],
          point="Apple, banana repeats. After apple comes banana.", ell="Frame: “Banana comes next.”", tier2="Lay real fruit or picture cards in a row.",
          watch="Drawing an apple. Response: “Say it with me: apple, banana, apple, ...?”",
          tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 2}],
          support=_S(["Lay apple, banana, apple, banana, apple cards.", "Say each one. Put the next card."], ["Point to each fruit and say it.", "Clap on apple, tap on banana."],
                     "“Apple, banana repeats. Next is banana.”", [{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 2}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Copy a scene: topview (planned: the model scene beside an empty mat to rebuild piece by
# piece, position words read out), position (built) for the one place word, and cubes / pattern blocks for towers.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
SCN = [[0, 1, "girl"], [1, 1, "house"], [2, 1, "tree"], [2, 2, "cat"], [1, 0, "car"]]
PARK = [[1, 1, "bench"], [1, 1, "teddy"], [1, 0, "ball"]]
S = lambda items=SCN, **k: bt.TV(items, cols=3, rows=3, view="side", copy=True, words=True, **k)
TWR = lambda *cols: bt.OBS(*[("cube", 1, c) for c in cols])
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(5, "dice"), bt.CM(5, "counter", "line")], [o("warm", 1), bt.ML(2, 5, "cube", mode="towers")],
             [o("warm", 2), bt.ML(2, 2, "apple")], [o("warm", 3), bt.AP("AB", 2, 2), bt.PM("AB", "colors", 2, 2)]],
    "prereq": [[o("prereq", 0), bt.TV([[1, 1, "tree"], [1, 2, "cat"]], cols=3, rows=3, view="side", words=True)], [o("prereq", 1), bt.CU(3, 3, 3)]],
    "ido": [[S(), o("ido", 0), o("ido", 0, 1)], [S(), o("ido", 1, 1), o("ido", 0)]],
    "wedo": [[S(), o("wedo", 0)], [S(PARK), o("wedo", 1)], [TWR("red", "blue", "yellow"), bt.CU(3), S([[1, 0, "red cube"], [1, 0, "blue cube"], [1, 0, "yellow cube"]])],
             [bt.PB(["square", "square", "triangle"]), o("wedo", 3, 0), S([[0, 0, "red block"], [1, 0, "blue block"], [0, 1, "roof"]])]],
    "youdo": [[S([[1, 1, "house"], [1, 0, "ball"]]), o("youdo", 0)], [TWR("green", "red", "blue"), bt.CU(3)], [o("youdo", 2), S([[1, 1, "table"], [1, 0, "ball"]])],
              [S([[1, 1, "bench"], [1, 1, "cat"]]), o("youdo", 3)]],
    "exit": [[S(), o("exit", 0, 0), o("exit", 0, 1)]],
})
_sst(L, {
    "warm": [(bt.CT(5), o("warm", 0)), (bt.CU(2, 5), o("warm", 1)), (bt.ML(2, 2, "apple"), o("warm", 2)), (bt.PM("AB", "colors", 2, 2), o("warm", 3))],
    "prereq": [(o("prereq", 0), o("prereq", 0)), (bt.CU(3, 3, 3), o("prereq", 1))],
    "ido": [(o("ido", 1), S()), (S(), o("ido", 1))],
    "wedo": [(S(), o("wedo", 0)), (S(PARK), o("wedo", 1)), (TWR("red", "blue", "yellow"), bt.CU(3)), (bt.PB(["square", "square", "triangle"]), o("wedo", 3, 0))],
    "youdo": [(S([[1, 1, "house"], [1, 0, "ball"]]), o("youdo", 0)), (TWR("green", "red", "blue"), bt.CU(3)), (o("youdo", 2), S([[1, 1, "table"], [1, 0, "ball"]])), (S([[1, 1, "bench"], [1, 1, "cat"]]), o("youdo", 3))],
    "exit": [(o("exit", 0, 1), S())],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5}),
        dict(mode='point', prompt='Point to the taller tower.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the tower of 5 (on the right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'tower of 2', 'len': 2, 'color': 'red'}, {'name': 'tower of 5', 'len': 5, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the plates shared equally.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the left 2 plates (2 apples on each)', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'apples'}),
        dict(mode='build', prompt='Use cubes to show what comes next.', correct_when='Builds it: a banana', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the cat behind the tree.', answer=2, at=2, correct_when='Points to the second picture (the cat is behind the tree)', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='point', prompt='Point to the 2 towers that are the same.', choices=['left', 'middle', 'right'], answer='left', answers=['left', 'right'], at=['left', 'right'], correct_when='Points to the first and the last tower (red, blue, yellow)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to where each thing goes.', correct_when='Points to The girl is opposite the tree. The house is in between. The cat is behind the tree. The car is in ...', tool={'k': 'position', 'obj': 'car'}),
        dict(mode='build', prompt='Show the same scene, then use the same places.', correct_when='Builds it: a copy with the girl opposite the tree, the house in between, the cat behind the tree and ...', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'pink'}, {'kind': 'car', 'n': 1, 'color': 'blue'}, {'kind': 'leaf', 'n': 1, 'color': 'green'}]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='samediff', prompt='Show the same card or the different card.', choices=['same', 'different'], answer='same', correct_when='Shows same: Same: the tree, the house, the girl and the cat. Different: the car is next to ...', tool={'k': 'position', 'obj': 'car'}),
        dict(mode='build', prompt='Show the same scene.', correct_when='Builds it: under the bench (the teddy is on the bench)', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='build', prompt='Show the same tower.', correct_when='Builds it: red at the bottom, then blue, then yellow at the top', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='build', prompt='Show the same house with blocks.', correct_when='Builds it: a red block and a blue block side by side, the yellow roof on top', tool={'k': 'patternblocks', 'pieces': ['square', 'square', 'triangle']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the copy that is the same.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the ball is in front of the house)', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='build', prompt='Use real objects to show the tower the same.', correct_when='Builds it: green at the bottom, red in the middle, blue at the top', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'green'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}]}),
        dict(mode='build', prompt='Use counters to show the ball in the same place.', correct_when='Builds it: a ball drawn under the table', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='point', prompt='Point to what is different.', correct_when='Points to the cat (it is on the bench, then under the bench)', tool={'k': 'position', 'obj': 'teddy'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the cat behind the tree.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the second picture (the cat is behind the tree), then says “The cat is behind the tree.”', tool={'k': 'position', 'obj': 'teddy'}),
    ],
})
