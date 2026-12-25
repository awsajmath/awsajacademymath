"""PK4 · Visualise from different positions (Summer Block 5, Step 5).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 5: the teaching slides (a small-world scene with a
giraffe, a log, a tree, a bird and a rhino; children sit on different sides: "The giraffe is behind the log." / "The giraffe
is in front of the log."; "I can't see the bird."), the step page (notes and guidance, key questions, sentence stems,
adult-led activities: move around a small-world scene; photos from high up and low down; look at a castle from different
sides; story characters in a small-world scene) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import side, stack, frame, caption, dice, towers, INK
from defs._pk_b1 import hoop
from defs._pk_b3 import dish
from defs._pk_b9c import scene, match2, side_view, top_view

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)
YF = lambda s: frame(s, pad=8, fill="#fff7d6")


def view(spec, label=None, W=260, H=200):
    card = F(scene(spec, W, H))
    return caption(card, label, fs=26) if label else card


# the same 2 things seen from the 2 sides of the mat: (back thing, front thing)
def gir_front(W=260, H=200):   # giraffe in front of the log
    return [("log", W * 0.45, H * 0.8, H * 0.6), ("giraffe", W * 0.55, H * 0.97, H * 0.78)]


def gir_behind(W=260, H=200):  # giraffe behind the log
    return [("giraffe", W * 0.55, H * 0.8, H * 0.74), ("log", W * 0.45, H * 0.9, H * 0.66)]


def two(kind, front, W=260, H=200, s=0.5):
    """a thing in front of or behind a log."""
    if front:
        return [("log", W * 0.5, H * 0.78, H * 0.62), (kind, W * 0.5, H * 0.97, H * s)]
    return [(kind, W * 0.5, H * 0.84, H * s), ("log", W * 0.5, H * 0.92, H * 0.7)]


L = dict(
    id="PK_Visualise_from_different_positions", warm_h=30, check_h=46,
    tools=["position", "shapes3d", "shapes2d"],
    grade="PK4",
    title="Visualize from different positions",
    slug="pk-visualise-from-different-positions",  # site title "Visualise from different positions"; US spelling on the page (as PK 3-D shapes)
    ican="I can say what I see from here.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Summer Block 5 · Step 5",
    warm_domains=["Number", "Sorting"],
    warm=[
        dict(low=dict(q=f'Count the dots.{V(dice(4, s=130))}', a="4", slide="Count the dots."),
             high=dict(q=f'Circle the <b>shorter</b> tower.{V(towers([6, 3], s=40, gap=70))}', a="the tower of 3 (on the right)", slide="Circle the shorter tower.")),
        dict(low=dict(q=f'Circle the hoop with 3 balls.{V(side(hoop(["ball"] * 2, w=200, h=130, s=50), hoop(["ball"] * 3, w=200, h=130, s=50), gap=30))}', a="the hoop on the right", slide="Circle the hoop with 3 balls."),
             high=dict(q=f'Draw 3 dates on each plate.{V(_w(side(dish(0, W=200, H=120), dish(0, W=200, H=120), gap=30)))}', a="3 dates on each plate", slide="Draw 3 dates on each plate.")),
    ],
    prereq=[
        dict(q=f'Circle the ball <b>next to</b> the box.{V(side(view([("box", 100, 180, 120), ("ball", 100, 76, 60)], W=200, H=190), view([("box", 80, 180, 120), ("ball", 165, 180, 56)], W=200, H=190), gap=30))}',
             a="the second picture (the ball is next to the box)", slide="Circle the ball next to the box."),
        # picture fixes (4 Dec): a paper task to circle (it was oral); naming the tree stays in the teacher note
        dict(q=f'Circle the giraffe.{V(view([("tree", 70, 165, 140), ("giraffe", 190, 180, 150), ("bird", 70, 50, 40)], W=280, H=200))}',
             a="the giraffe (on the right). Then point to the tree", slide="Circle the giraffe."),
    ],
    intro=dict(
        vocab=[("see", "look with your eyes"), ("from here", "the place I look from"), ("move", "go to a new place")],
        svg=side(view(gir_front(), "Ali"), view(gir_behind(), "Sara"), gap=30),
        rule="When I move, the scene can look different.",
        stem="I can see ___. If I move, now I can see ___.",
    ),
    ido=[
        dict(prompt="Find the giraffe. Explain where it is.", svg=side(view(gir_front(), "Ali sees"), view(gir_behind(), "Sara sees"), gap=40),
             a="Ali: “The giraffe is in front of the log.” Sara: “The giraffe is behind the log.” Both are right.",
             notes="Set up a small-world scene: a log and a toy giraffe. Sit Ali's side and Sara's side opposite each other. "
                   "SAY: 'From here, the giraffe is in front of the log.' Walk to the other side: 'Now I can see the log first. The giraffe is behind the log.' "
                   "ASK: 'Who is right?' (both) 'They look from different places.'"),
        dict(prompt="Find the bird. Explain: can Sara see it?",
             svg=side(view([("tree", 130, 185, 180), ("bird", 130, 170, 54)], "Ali is in front"), view([("tree", 130, 185, 180)], "Sara is behind"), gap=40),
             a="Ali: “The bird is in front of the tree.” Sara: “I can't see the bird.” (The tree is in the way.)",
             notes="Put a toy bird on the ground in front of the tree, on Ali's side. SAY (Ali): 'I can see the bird. It is in front of the tree.' "
                   "Move to Sara's side: 'I can't see the bird. The tree is in the way.' Children move round and check."),
    ],
    wedo=[
        dict(prompt="Find the cow from each side.",
             svg=side(view(two("cow", True, s=0.62), "Ali sees"), view(two("cow", False, s=0.62), "Sara sees"), gap=40),
             a="Ali: “The cow is in front of the log.” Sara: “The cow is behind the log.”",
             notes="Put a toy cow next to a log. Half the class sits on each side. ASK each side: 'Where is the cow?' "
                   "Each side says its sentence. SAY: 'You are both right. You look from different places.'"),
        dict(prompt="Find the cat. Explain: can you see it?",
             svg=side(view([("cat", 120, 170, 56), ("box", 130, 190, 150)], "front"), view([("box", 130, 170, 140), ("cat", 120, 195, 70)], "back"), gap=40),
             a="From the front: “I can't see the cat.” From the back: “I can see the cat. It is in front of the box.”",
             notes="Hide a toy cat behind a box. ASK the front group: 'Can you see the cat?' (no) Children walk around to the back: "
                   "'I can see the cat now.' All say: 'If I move, now I can see the cat.'"),
        dict(prompt="Match each thing to its top view.", svg=match2([side_view("cup", 120), side_view("box", 120)], [top_view("box", 120), top_view("cup", 120)], gap=80),
             a="the cup goes to the circle; the box goes to the square",
             notes="Hold a real cup up at eye level, then hold it low so children look down from the top. ASK: 'What shape can you see from the top?' (a circle) "
                   "Do the same with a box (a square). A child draws the lines to match."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the teddy in front of the log.", svg=_w(side(view(two("teddy", False, s=0.56), W=210, H=240), view(two("teddy", True, s=0.56), W=210, H=240), gap=20)),
             a="the picture on the right"),
        dict(stars=1, prompt="Circle the picture where you can see the ball.",
             svg=_w(side(view([("ball", 120, 170, 56), ("box", 130, 190, 150)], W=240, H=210), view([("box", 130, 170, 140), ("ball", 120, 195, 70)], W=240, H=210), gap=24)),
             a="the picture on the right (the back of the box)"),
        dict(stars=2, prompt="Match each thing to its top view.", svg=match2([side_view("box", 120), side_view("ball", 120)], [top_view("ball", 120), top_view("box", 120)], gap=80),
             a="the box goes to the square; the ball goes to the circle"),
        dict(stars=3, prompt="Circle what Sara sees from the other side.",
             svg=_w(stack(YF(scene(two("duck", True, s=0.5), 240, 170)), side(view(two("duck", True, s=0.5), W=220, H=170), view(two("duck", False, s=0.5), W=220, H=170), gap=20), gap=18)),
             a="the picture on the right (the duck is behind the log)"),
    ],
    exit=[
        # picture fixes (4 Dec): one paper task to circle (it asked for 2 spoken answers); the talk stays in the teacher note
        dict(wide=True, prompt="Circle the seat where the camel is in front of the log.",
             svg=side(view(two("camel", False, s=0.62), "seat 1"), view(two("camel", True, s=0.62), "seat 2"), gap=60), work="",
             a="seat 2. Then: seat 1: “The camel is behind the log.” seat 2: “The camel is in front of the log.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Sum B5 Step 5), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 5 · Visualize from different positions"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The same scene looks different from different places. Children say what they see: “I can see ___. If I move, now I can see ___.”</p>
<div class="dnm"><b>Do not miss:</b> two children on opposite sides can both be right. Move around the scene, then say what you see.</div>
<h4>Key model</h4><p>A small-world scene on a mat (a log, a tree, a giraffe, a camel, a bird) with children sitting on two sides.</p>
<h4>Avoid</h4><p>Left and right, and maps. Keep it to in front of, behind, next to, and “I can / can't see”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, sorting, height, sharing.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find the ball next to the box.</li><li>Circle the giraffe, then point to and name the tree.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say in front of, behind and next to, place a real toy and name where it is first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>see</b> = look with your eyes</li><li><b>from here</b> = the place I look from</li><li><b>move</b> = go to a new place</li></ul>
<h4>Teacher words</h4><ul><li>“What can you see?”</li><li>“If you move, what can you see now?”</li><li>“Where is the ___?”</li></ul>
<h4>Routine</h4><p>Sit, look, say what you see; move to the other side; look and say again.</p>
<h4>Resources</h4><p>A small-world mat, a log or block, a toy giraffe, camel, cow, cat, bird, teddy and duck, a box, a cup, a ball, a cardboard tube to look through.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sit on one side: say where the giraffe is.</li><li>Move to the other side: say it again.</li><li>Both are right: “We look from different places.”</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks only one answer is right:</b> “Come and sit here. What can you see now?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>The cow and the log from two sides, the cat hidden behind a box, then real objects seen from the top.</p>
<h4>Watch for</h4><ul><li><b>Describes from the teacher's side:</b> “Look from YOUR place. What do you see?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Toys and a log on the tables to check with.</p>
<h4>Skip if overloaded</h4><p>Protect: say what I see from one place. Leave the other side (★★★) until in front of and behind are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, spoken, one child at a time)</h4><ul><li>On paper: the child circles seat 2 (the camel is in front of the log).</li><li>Then with toys: the child sits on one side of a toy camel and a log: “The camel is ___ the log.” Then moves to the other side and says it again.</li></ul>
<h4>Show call</h4><p>Sit two children on opposite sides. “Where is the giraffe?” Draw out that both are right.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see ___. If I move, now I can see ___.” “The ___ is in front of / behind the ___.”</p><h4>Support</h4><p>Real toys and a log on the table: look, then circle.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 5 slides and adult-led ideas (move around a small-world scene; photos from high up and low down; look at a castle from different sides). Materials: small-world mat, log, toy animals, a box, a cup, a ball.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: touch each dot; count the balls in each hoop; stand 2 real towers side by side; share 6 real dates.")
POS = {"k": "position"}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the ball next to the box.",
        steps=["Look at both pictures.", "Find the ball at the side of the box.", "Circle it."],
        tools=[{"k": "position", "obj": "ball", "hide": True}], point="Next to means at the side, not on top. The place word tells where the ball is.", say="“Where is the ball? How do you know?”", ell="Frame: “The ball is next to the box.”",
        tier2="Put a real ball on, then next to, a box.",
        watch="Circling the ball on the box. Response: “On is on top. Next to is at the side.”"),
    _gd(intro="In this problem we point to things we can see.",
        steps=["Look at the scene.", "Circle the giraffe.", "Point to the tree."],
        tools=[{"k": "objects", "label": "Picture counters: a tree and an animal", "items": [{"kind": "leaf", "n": 1, "color": "green"}, {"kind": "teddy", "n": 1, "color": "yellow"}]}], point="Name each thing, so we can say where it is.", say="“What can you see?”", ell="Frame: “I can see a ___.”",
        tier2="Point and name one thing at a time.",
        watch="Pointing to the bird for the tree. Response: “The bird is in the tree. Where is the tree?”",
        stuck="Gate: if a child cannot name 2 things in a scene, look through a tube at one thing at a time."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: see, from here, move.", point="When I move, the scene can look different.",
                       ell="Pre-teach 3 words: see (point to eyes), from here (point down to your seat), move (walk to a new place).",
                       student="“I can see ___. If I move, now I can see ___.” Rehearse: choral, partner, on your own.",
                       tier2="Look through a cardboard tube from one side, then the other.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we look at the giraffe from 2 sides.",
        steps=["Sit on Ali's side. Say: “The giraffe is in front of the log.”", "Move to Sara's side.", "Say: “The giraffe is behind the log.”", "Say: “Both are right.”"],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="The scene does not change; we move. From the other side, things look different.", say="“If I move, what can I see now?”",
        student="“The giraffe is behind the log.”", ell="Gesture: hand in front of a fist, then behind it.", tier2="Children walk around the real scene.",
        watch="Saying Sara is wrong. Response: “Come and sit where Sara sits. What can you see?”"),
    _gd(intro="In this problem we find the bird. Can Sara see it?",
        steps=["Sit on Ali's side: “The bird is in front of the tree.”", "Move to Sara's side.", "Say: “I can't see the bird.”"],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="From some places a thing is hidden, because something is in the way. It is still there.", say="“Can you see the bird from here?”", student="“I can't see the bird.”",
        ell="Frame: “I can see ___.” / “I can't see ___.”", tier2="Hide a toy behind a real tree or block.",
        watch="Saying “the bird is gone”. Response: “It is still there. The tree is in the way.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we look at the cow from 2 sides.",
        steps=["Ali's side: look at the cow.", "Say: “The cow is in front of the log.”", "Sara's side: look again.", "Say: “The cow is behind the log.”"],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="From one side the cow is in front; from the other side it is behind. Where we sit changes the words.", say="“Where is the cow from your side?”",
        student="“From here, the cow is ___ the log.”", ell="Each side says its sentence chorally.", tier2="Sit the child right next to the real scene.",
        watch="Copying the other side's answer. Response: “Look from YOUR place.”"),
    _gd(intro="In this problem we find the cat behind the box.",
        steps=["Look from the front: no cat.", "Move to the back.", "Say: “If I move, now I can see the cat.”"],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="The box is in the way from the front. Walk around to the back and we see the cat.", say="“Can you see the cat from the front?”", student="“If I move, now I can see the cat.”",
        ell="Frame: “I can't see ___. Now I can see ___.”", tier2="Hide a real toy cat behind a real box.",
        watch="Saying the box is empty. Response: “Walk around. Look from the back.”"),
    _gd(intro="In this problem we look from the top. We match each thing to its shape.",
        steps=["Look at the cup from the top: a circle.", "Join the cup to the circle.", "Look at the box from the top: a square.", "Join the box to the square."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "cube"]}, {"k": "shapes2d", "shapes": ["circle", "square"]}], point="From the top we see only the top of a thing. The top of a cup is a circle.",
        say="“What shape can you see from the top?”", student="“From the top, the cup is a circle.”", ell="Point down: “from the top”.",
        tier2="Hold the real cup under the child's eyes.",
        watch="Matching the cup to the square. Response: “Look down into the cup. Is it round?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the teddy in front of the log.",
        steps=["Look at both pictures.", "Find the teddy you can see all of.", "Circle it."],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="In front of: nothing is in the way, so we see all of the teddy.", ell="Frame: “The teddy is in front of the log.”",
        tier2="Put a real teddy in front of and behind a block.", tell="“Can you see all of the teddy?”",
        watch="Circling the teddy behind. Response: “Is the log in the way? Then it is behind.”"),
    _gd(intro="In this problem we find the picture where we can see the ball.",
        steps=["Look at the first picture: can you see the ball?", "Look at the second picture.", "Circle the picture with the ball."],
        tools=[{"k": "position", "obj": "ball", "hide": True}], point="From one side the box is in the way, so the ball is hidden.", ell="Frame: “I can see the ball here.”",
        tier2="Hide a real toy ball behind a box and walk around.", tell="“Find the ball.”",
        watch="Circling the box only. Response: “Can you see the ball there? No. Look at the other one.”"),
    _gd(intro="In this problem we look from the top. We match each thing to its shape.",
        steps=["Look at the box. From the top it is a square.", "Join the box to the square.", "Look at the ball. From the top it is a circle.", "Join the ball to the circle."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "shapes2d", "shapes": ["square", "circle"]}], point="★★ From the top we see only the top: the ball is a circle, the box is a square.",
        ell="Frame: “From the top, the ___ is a ___.”", tier2="Look down on a real ball and box.", tell="“Look from the top, like a bird.”",
        watch="Joining across in a straight line without looking. Response: “Is the box round? Find its shape.”"),
    _gd(intro="In this problem we find what Sara sees from the other side.",
        steps=["Look at Ali's picture: the duck is in front of the log.", "Sara sits on the other side.", "From there, the duck is behind the log.", "Circle that picture."],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="★★★ From the other side, in front of and behind swap, because we look from the other way.", ell="Frame: “Sara sees the duck behind the log.”",
        tier2="Act it out with a real duck and log; walk around.", tell="“The other side looks different.”",
        watch="Circling the same picture as Ali's. Response: “Walk around. What does Sara see?”", reveals="Visualizes the view from the other side. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we sit in one place. We say where the camel is.",
        steps=["Look from seat 1: the camel is behind the log.", "Look from seat 2: the camel is in front of the log.", "Circle seat 2.", "Then with toys: sit on each side and say where the camel is."],
        tools=[{"k": "position", "obj": "teddy", "hide": True}], point="Describe a scene from a fixed place, then from the other side.",
        reveals="Says the position that is true for that seat. Accept in front of, behind or next to if true from where the child sits.",
        ell="Frame: “The camel is ___ the log.”", tier2="Use a real toy camel and log; the child may point first.",
        watch="Saying the same word from both seats. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

L["warm4"] = [
    dict(q=f'Count the dots.{V(dice(4, s=130))}', a="4", slide="Count the dots.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the hoop with 3 balls.{V(side(hoop(["ball"] * 2, w=180, h=120, s=46), hoop(["ball"] * 3, w=180, h=120, s=46), gap=20))}', a="the hoop on the right",
         slide="Circle the hoop with 3 balls.", strand="Sorting", when="last term", calc=False),
    dict(q=f'Circle the <b>shorter</b> tower.{V(towers([6, 3], s=36, gap=70))}', a="the tower of 3 (on the right)", slide="Circle the shorter tower.", strand="Height", when="last term", calc=False),
    dict(q=f'Draw 3 dates on each plate.{V(_w(side(dish(0, W=170, H=110), dish(0, W=170, H=110), gap=20)))}', a="3 dates on each plate",
         slide="Draw 3 dates on each plate.", strand="Sharing", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will see from different places."


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_P = lambda obj="teddy": {"k": "position", "obj": obj, "hide": True}


def _SIDES(thing, obstacle, near, far, say):
    """a real small-world scene seen from 2 sides."""
    return _S([f"Put a toy {thing} and a {obstacle} on a tray.", f"Sit on one side: the {thing} is {near} the {obstacle}.", f"Walk around to the other side: now it is {far} the {obstacle}."],
              [f"Point to the {thing} in each picture.", f"Is anything in the way? Say in front of or behind."], say, [_P()])


_add26(L, {
    "prereq": [
        _S(["Put a real box on a table and a ball on top, then at the side.", "Say: on top, next to."], ["Point to the ball in each picture.", "Circle the one where the ball is at the side."],
           "“Next to means at the side, not on top.”", [_P("ball")]),
        _S(["Put a toy giraffe and a toy tree on the table.", "Touch each one and name it."], ["Point to the giraffe, then the tree in the picture."],
           "“I can see a giraffe. I can see a tree.”", [{"k": "objects", "label": "Picture counters: a tree and an animal", "items": [{"kind": "leaf", "n": 1, "color": "green"}, {"kind": "teddy", "n": 1, "color": "yellow"}]}]),
    ],
    "ido": [
        _SIDES("giraffe", "log", "in front of", "behind", "“Same scene. I moved, so the words changed: in front of, then behind.”"),
        _S(["Put a toy bird next to a toy tree.", "Look from the bird's side, then from the other side."], ["Point to the bird in Ali's picture.", "Look at Sara's picture: the tree is in the way."],
           "“The bird is still there. The tree hides it.”", [_P()]),
    ],
    "wedo": [
        _SIDES("cow", "log", "in front of", "behind", "“You are both right. You look from different places.”"),
        _S(["Hide a toy cat behind a box.", "Look from the front: no cat. Walk to the back: there it is."], ["Point to the box in the front picture.", "Point to the cat in the back picture."],
           "“If I move, now I can see the cat.”", [_P()]),
        _S(["Hold a real cup and a box low. Look down from the top.", "Trace the top with a finger: round, then square."], ["Point to the top of each thing.", "Draw a line to the shape you see from the top."],
           "“From the top we see only the top: a circle, a square.”", [{"k": "shapes3d", "shapes": ["cylinder", "cube"], "show": ["faces2d"]}]),
    ],
    "youdo": [
        _SIDES("teddy", "log", "in front of", "behind", "“In front of: nothing is in the way, so I see all of the teddy.”"),
        _S(["Put a ball behind a box.", "Look from the front, then walk around to the back."], ["Point to each picture.", "Circle the one where the ball shows."],
           "“The box is in the way on one side. From the back I can see the ball.”", [_P("ball")]),
        _S(["Hold a real box and a ball low. Look down from the top.", "Trace the top of each one."], ["Point to the box: from the top, a square.", "Point to the ball: from the top, a circle."],
           "“From the top the box is a square and the ball is a circle.”", [{"k": "shapes3d", "shapes": ["cube", "sphere"], "show": ["faces2d"]}]),
        _SIDES("duck", "log", "in front of", "behind", "“From the other side, in front of and behind swap.”"),
    ],
    "exit": [
        _SIDES("camel", "log", "behind", "in front of", "“From seat 1 the camel is behind the log. From seat 2 it is in front.”"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot once.", "Count: 1, 2, 3, 4.", "Say: “4.”"],
        point="Each dot gets one number. The last number is how many: 4.", ell="Count together: “1, 2, 3, 4.”", tier2="Put a counter on each dot.",
        watch="Touching a dot twice. Response: “One touch, one number.”", tools=[{"k": "dotcards", "n": 4}],
        support=_S(["Put a counter on each dot.", "Move them away as you count: 1 to 4."], ["Point to each dot.", "Say the last number: 4."],
                   "“The last number tells how many: 4.”", [{"k": "dotcards", "n": 4}, {"k": "tenframe", "count": 4}])),
    _gd(intro="In this box we find the hoop with 3 balls.", steps=["Count the balls in each hoop.", "Find the one with 3.", "Circle it."],
        point="Count each hoop. 3 is 1 more than 2.", ell="Frame: “This hoop has 3 balls.”", tier2="Put real balls in 2 hoops.",
        watch="Circling the hoop with 2. Response: “Count them with me.”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 2, "color": "yellow"}, {"kind": "ball", "n": 3, "color": "yellow"}]}],
        support=_S(["Put 2 balls in one hoop and 3 in another.", "Count each hoop."], ["Point to each ball in a hoop.", "Circle the hoop where you say 3 last."],
                   "“1, 2, 3: this hoop has 3.”", [{"k": "objects", "items": [{"kind": "ball", "n": 2, "color": "yellow"}, {"kind": "ball", "n": 3, "color": "yellow"}]}])),
    _gd(intro="In this box we find the shorter tower.", steps=["Look at the 2 towers.", "Check the bottoms line up.", "Circle the one that stops first."],
        point="Line up the bottoms. The shorter tower does not go up as far.", ell="Frame: “The blue tower is shorter.”", tier2="Build towers of 6 and 3 cubes.",
        watch="Circling the tall tower. Response: “Shorter means not as tall.”",
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "red", "len": 6, "color": "red"}, {"name": "blue", "len": 3, "color": "blue"}]}],
        support=_S(["Build towers of 6 and 3 cubes side by side.", "Which stops first?"], ["Draw a line across the top of the blue tower.", "The red one goes above it."],
                   "“Bottoms together. This one stops first, so it is shorter.”",
                   [{"k": "unitmeasure", "mode": "height", "items": [{"name": "red", "len": 6, "color": "red"}, {"name": "blue", "len": 3, "color": "blue"}]}])),
    _gd(intro="In this box we draw 3 dates on each plate.", steps=["Draw 1 date on each plate.", "Again.", "Again: 3 on each plate."],
        point="Each plate gets the same: 3 and 3.", ell="Frame: “There are 3 on each plate.”", tier2="Put real counters on 2 paper plates first.",
        watch="Drawing 3 on one plate only. Response: “Each plate gets 3.”", tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "dates"}],
        support=_S(["Put 2 paper plates down.", "Give 1 counter to each plate, 3 times."], ["Draw 1 dot on each plate, 3 times.", "Count each plate: 3."],
                   "“One for each plate, 3 times: 3 and 3.”", [{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "dates"}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Different positions: topview (planned: walk around the scene, front / back, and look down
# from above: "in front of" from one side is "behind" from the other), position (built) and shapes3d for top views.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
T = lambda thing, other="log", side="front", **k: bt.TV([[1, 1, other], [1, 0, thing]], cols=3, rows=3, view="side", **{"from": side}, words=True, **k)
TOP = lambda *items: bt.TV([[i, 0, t] for i, t in enumerate(items)], cols=len(items), rows=1, view="both")
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(4, "dice"), bt.CM(4, "counter", "line")], [o("warm", 1), bt.ML(2, 3, "ball")],
             [o("warm", 2), bt.ML(6, 3, "cube", mode="towers")], [o("warm", 3), bt.CT(6, rows=3)]],
    "prereq": [[o("prereq", 0), T("ball", "box")], [o("prereq", 1), T("giraffe", "tree")]],
    "ido": [[T("giraffe"), T("giraffe", side="back"), o("ido", 0)], [T("bird", "tree"), T("bird", "tree", side="back"), o("ido", 1)]],
    "wedo": [[T("cow"), T("cow", side="back"), o("wedo", 0)], [T("cat", "box"), T("cat", "box", side="back"), o("wedo", 1)],
             [TOP("cup", "box"), o("wedo", 2, 0, show=["faces2d"]), o("wedo", 2, 1)]],
    "youdo": [[o("youdo", 0), T("teddy")], [T("ball", "box", side="back"), o("youdo", 1)], [TOP("box", "ball"), o("youdo", 2, 0, show=["faces2d"]), o("youdo", 2, 1)],
              [T("duck", side="back"), T("duck"), o("youdo", 3)]],
    "exit": [[T("camel"), T("camel", side="back"), o("exit", 0)]],
})
_sst(L, {
    "warm": [(bt.CT(4), o("warm", 0)), (o("warm", 1), bt.ML(2, 3, "ball")), (bt.CU(6, 3), o("warm", 2)), (bt.CT(6, rows=3), o("warm", 3))],
    "prereq": [(o("prereq", 0), T("ball", "box")), (o("prereq", 1), T("giraffe", "tree"))],
    "ido": [(T("giraffe"), T("giraffe", side="back")), (T("bird", "tree"), T("bird", "tree", side="back"))],
    "wedo": [(T("cow"), T("cow", side="back")), (T("cat", "box"), T("cat", "box", side="back")), (o("wedo", 2, 0, show=["faces2d"]), TOP("cup", "box"))],
    "youdo": [(T("teddy"), o("youdo", 0)), (T("ball", "box", side="back"), o("youdo", 1)), (o("youdo", 2, 0, show=["faces2d"]), TOP("box", "ball")), (T("duck", side="back"), T("duck"))],
    "exit": [(T("camel"), T("camel", side="back"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4}),
        dict(mode='point', prompt='Point to the hoop with 3 balls.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the hoop on the right', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 2, 'color': 'yellow'}, {'kind': 'ball', 'n': 3, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the shorter tower.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the tower of 3 (on the right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'red', 'len': 6, 'color': 'red'}, {'name': 'blue', 'len': 3, 'color': 'blue'}]}),
        dict(mode='build', prompt='Put 3 counters on each plate.', correct_when='Builds it: 3 dates on each plate', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'dates'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the ball next to the box.', answer=2, at=2, correct_when='Points to the second picture (the ball is next to the box)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the giraffe.', correct_when='Points to the giraffe, then to the tree', tool={'k': 'objects', 'label': 'Picture counters: a tree and an animal', 'items': [{'kind': 'leaf', 'n': 1, 'color': 'green'}, {'kind': 'teddy', 'n': 1, 'color': 'yellow'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the giraffe.', correct_when='Points to Ali: “The giraffe is in front of the log.” Sara: “The giraffe is behind the log.” Both are right.', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='say', prompt='Point to the bird and tell me: can Sara see it?', frame='The bird is ___ the tree.', correct_when="Says it (or points while the adult says it): Ali: “The bird is in front of the tree.” Sara: “I can't see the bird.” (The tree is in the ...", tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the cow from each side.', correct_when='Points to Ali: “The cow is in front of the log.” Sara: “The cow is behind the log.”', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='say', prompt='Point to the cat and tell me: can you see it?', frame="I can't see the ___.", correct_when="Says it (or points while the adult says it): From the front: “I can't see the cat.” From the back: “I can see the cat. It is in front ...", tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['cup', 'circle'], ['box', 'square']], correct_when='Moves or points each one to its match: cup to circle; box to square', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube'], 'show': ['faces2d']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the teddy in front of the log.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='point', prompt='Point to the picture where you can see the ball.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the back of the box)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['box', 'square'], ['ball', 'circle']], correct_when='Moves or points each one to its match: box to square; ball to circle', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to what Sara sees from the other side.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the duck is behind the log)', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the seat where the camel is in front of the log.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to seat 2 (on the right). Then says: “The camel is in front of the log.”', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
})
