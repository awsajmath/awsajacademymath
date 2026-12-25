"""PK4 · Describe positions (Summer Block 5, Step 6).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 6: the teaching slides (photos of familiar places:
the children are in front of the school; the trees are behind the playground; the ball is in between the slide and the
rocking horse; a fruit shop: the oranges are under the bananas, the apples are above the carrots), the step page (notes
and guidance, key questions, sentence stems, adult-led activities: describe photos of familiar places; act out
We're Going on a Bear Hunt in a small-world scene; describe the positions of characters in story pictures) and its
Guide D teaching guide. All pictures are redrawn. (Autumn Block 4 Step 4 "Describe position" is a different lesson.)"""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import side, stack, frame, dice, grid_of, balance, choose, INK
from defs._pk_b9c import scene, shelf
from defs._pk_b3 import opts, shape

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)


def school(kids=True, W=380, H=260):
    sp = [("school", W / 2, H * 0.72, H * 0.52)]
    if kids:
        sp += [("child", W * 0.36, H * 0.95, H * 0.3, "#e85d9a"), ("child", W * 0.5, H * 0.95, H * 0.3), ("child", W * 0.64, H * 0.95, H * 0.3, "#3fae5a")]
    return scene(sp, W, H, sky=True)


def playground(ball=True, trees=True, W=400, H=250):
    sp = []
    if trees:
        sp += [("tree", W * 0.2, H * 0.55, H * 0.45), ("tree", W * 0.5, H * 0.52, H * 0.42), ("tree", W * 0.8, H * 0.55, H * 0.45)]
    sp += [("slide", W * 0.22, H * 0.94, H * 0.55), ("swing", W * 0.78, H * 0.94, H * 0.55)]
    if ball:
        sp += [("ball", W * 0.5, H * 0.94, H * 0.17)]
    return scene(sp, W, H, sky=True)


def bus(bird=True, W=360, H=260):
    sp = [("bus", W / 2, H * 0.93, H * 0.42)]
    if bird:
        sp += [("bird", W / 2, H * 0.36, H * 0.2)]
    return scene(sp, W, H, mat=False, sky=True)


L = dict(
    id="PK_Describe_positions", warm_h=30, check_h=46,
    tools=["cube", "counters", "timer"],
    grade="PK4",
    title="Describe positions",
    ican="I can say where things are.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Summer Block 5 · Step 6",
    warm_domains=["Number", "Mass", "Doubles", "Shape"],
    warm=[
        dict(low=dict(q=f'Count the apples.{V(grid_of("apple", 6, per=3, s=60, gap=16))}', a="6", slide="Count the apples."),
             high=dict(q=f'Circle the <b>double</b>.{V(side(F(side(dice(2, s=80), dice(2, s=80), gap=12)), F(side(dice(2, s=80), dice(3, s=80), gap=12)), gap=30))}',
                       a="the 2 and 2 (on the left)", slide="Circle the double.")),
        dict(low=dict(q=f'Circle the <b>heavier</b> one.{V(balance("feather", "teddy", heavy="right"))}', a="the teddy (its side is down)", slide="Circle the heavier one."),
             high=dict(q=f'Circle the <b>square</b>.{V(opts(shape("circle", 70), shape("square", 70), shape("tri", 70)))}', a="the square (in the middle)", slide="Circle the square.")),
    ],
    prereq=[
        dict(q=f'Circle the teddy <b>in front of</b> the box.{V(side(F(scene([("teddy", 110, 120, 60), ("box", 100, 180, 120)], 200, 190)), F(scene([("box", 95, 150, 110), ("teddy", 100, 185, 70)], 200, 190)), gap=30))}',
             a="the second picture (the teddy is in front of the box)", slide="Circle the teddy in front of the box."),
        dict(q=f'Show the slide. Show the swing.{V(F(playground(ball=False, trees=False, W=300, H=190)))}',
             a="points to the slide, then to the swing", slide="Show the slide. Show the swing."),
    ],
    intro=dict(
        vocab=[("above", "higher up"), ("under", "lower down"), ("in between", "in the middle of 2 things")],
        svg=side(shelf(["banana", "plum", "apple"], W=300, s=56), playground(W=320, H=200), gap=30),
        rule="Position words tell where a thing is.",
        stem="The ___ is ___ the ___.",
    ),
    ido=[
        dict(prompt="Find the children.", svg=school(),
             a="“The children are in front of the school.”",
             notes="Show the school picture. SAY: 'I can see the school. I can see 3 children.' Point to the door, then to the children: "
                   "'The children are in front of the school.' All say it. Children stand in front of the classroom door and say it again."),
        dict(prompt="Find the plums.", svg=shelf(["banana", "plum", "apple"], W=360, s=66),
             a="“The plums are under the bananas.” (The plums are above the apples.)",
             notes="Show the fruit shelf. Name each row: bananas, plums, apples. Point to the plums, then up to the bananas. "
                   "SAY: 'The plums are under the bananas.' Hold a flat hand up (bananas) and a fist under it (plums). All say it."),
    ],
    wedo=[
        dict(prompt="Find the trees.", svg=playground(ball=False),
             a="“The trees are behind the playground.” (behind the slide and the swing)",
             notes="Show the playground. ASK: 'What can you see?' (a slide, a swing, trees) 'Where are the trees?' "
                   "A child points. Help: 'The slide is at the front. The trees are at the back.' All say: 'The trees are behind the playground.'"),
        dict(prompt="Find the apples. Explain: above or under?", svg=shelf(["pear", "apple", "strawberry"], W=360, s=66),
             a="“The apples are above the strawberries.” (The apples are under the pears.)",
             notes="Name each row. A child points to the apples, then to the strawberries. ASK: 'Are the apples higher up or lower down?' "
                   "(higher up) All say: 'The apples are above the strawberries.' Challenge: 'Where are the apples from the pears?' (under)"),
        dict(prompt="Find the bird.", svg=bus(),
             a="“The bird is above the bus.”",
             notes="Show the bus picture. ASK: 'Where is the bird?' Children point up. SAY: 'Higher up: above.' All say: 'The bird is above the bus.' "
                   "Then act out a story walk with a teddy: 'Teddy goes under the table. Teddy goes in between the chairs.' Children say where teddy is."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the dog under the bench.",
             svg=_w(side(F(scene([("bench", 115, 205, 150), ("dog", 115, 138, 58)], 230, 220)), F(scene([("bench", 115, 205, 150), ("dog", 115, 204, 46)], 230, 220)), gap=20)),
             a="the picture on the right"),
        dict(stars=1, prompt="Circle the fruit just under the bananas.", svg=_w(shelf(["banana", "strawberry", "pear"], W=330, s=60)),
             a="the strawberries (the middle shelf)"),
        dict(stars=2, prompt="Draw a ball in front of the school.", svg=_w(school(kids=False, W=340, H=260)),
             a="a ball drawn at the front of the school (on the grass)"),
        dict(stars=3, prompt="Draw a sun above the bus.", svg=_w(bus(bird=False, W=340, H=270)),
             a="a sun drawn higher up than the bus, not touching it"),
    ],
    exit=[
        dict(wide=True, prompt="Find the ball. Explain: “It is in between the ___ and the ___.”", svg=playground(W=460, H=270), work="",
             a="“The ball is in between the slide and the swing.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Sum B5 Step 6), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 6 · Describe positions"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Position words tell where a thing is. Children say where one thing is from another: “The ___ is ___ the ___.”</p>
<div class="dnm"><b>Do not miss:</b> always name both things: “The ball is in between the slide and the swing,” not just “there”.</div>
<h4>Key model</h4><p>Pictures of familiar places (a school, a playground, a fruit shop shelf, a bus stop); real toys to act it out.</p>
<h4>Avoid</h4><p>Left and right, and maps. Words alone, no pointing, only at the end.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, mass, doubles, shape.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find the teddy in front of the box.</li><li>Point to and name 2 things in a picture.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot point to in front of and behind, place a real toy and name where it is first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>above</b> = higher up</li><li><b>under</b> = lower down</li><li><b>in between</b> = in the middle of 2 things</li></ul>
<h4>Teacher words</h4><ul><li>“Where is the ___?”</li><li>“Is the ___ in front of or behind the ___?”</li><li>“Is it above or under?”</li></ul>
<h4>Routine</h4><p>Name the 2 things, point from one to the other, say the stem with both names.</p>
<h4>Resources</h4><p>Picture cards (school, playground, fruit shelf, bus), a teddy, a toy bench, a dog, real fruit on 3 shelves, We're Going on a Bear Hunt.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name what you can see.</li><li>Point to one thing, then the other.</li><li>Say the stem: “The children are in front of the school.”</li></ol>
<h4>Watch for</h4><ul><li><b>Says “there” or “here”:</b> “Use a position word. The plums are ___ the bananas.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>The trees behind the playground, the apples above the strawberries, the bird above the bus, then a story walk with a teddy.</p>
<h4>Watch for</h4><ul><li><b>Mixes above and under:</b> flat hand up for the top thing, fist under it: “higher up is above.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. A teddy and a box on the tables to act it out.</p>
<h4>Skip if overloaded</h4><p>Protect: say where a thing is with one position word. Leave the drawing (★★ and ★★★) until under and above are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, spoken, one child at a time)</h4><ul><li>Playground picture: “Where is the ball?” (in between the slide and the swing)</li><li>If time, words only, no pointing: “Where is the slide from the trees?” (in front of the trees)</li></ul>
<h4>Show call</h4><p>Put a teddy on a chair, then under it. “Where is the teddy now?” Draw out on and under with full sentences.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is ___ the ___.” “The ___ is in between the ___ and the ___.”</p><h4>Support</h4><p>Act it out with a real toy before circling or drawing.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 6 slides and adult-led ideas (photos of familiar places; act out We're Going on a Bear Hunt; describe characters in story pictures). Materials: picture cards, small-world toys, a bench, real fruit.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: touch each apple; hold a real feather and teddy; count both dice; trace each shape with a finger.")
POS = {"k": "position"}
POSn = lambda obj: {"k": "position", "obj": obj, "hide": True}
MAP = lambda items, cols, rows: {"k": "gridmap", "cols": cols, "rows": rows, "items": items, "char": "none", "label": "Picture map"}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the teddy in front of the box.",
        steps=["Look at both pictures.", "Find the teddy you can see all of.", "Circle it."],
        tools=[POSn("teddy")], point="In front of means at the front: nothing is in the way, so we see all of the teddy.", say="“Where is the teddy? How do you know?”", ell="Frame: “The teddy is in front of the box.”",
        tier2="Put a real teddy in front of, then behind, a box.",
        watch="Circling the teddy behind. Response: “Is the box in the way? Then the teddy is behind it.”"),
    _gd(intro="In this problem we point to things in the playground.",
        steps=["Look at the picture.", "Point to the slide.", "Point to the swing."],
        tools=[MAP([[0, 0, "slide"], [2, 0, "swing"]], 3, 1)], point="Name 2 things in a scene, so we can say where one is from the other.", say="“Name the slide. Name the swing. How do you know which is which?”", ell="Frame: “This is the ___.”",
        tier2="Point and name one thing at a time; act out a slide and a swing.",
        watch="Mixing up the slide and the swing. Response: “The slide goes down. The swing goes back and forth.”",
        stuck="Gate: if a child cannot name 2 things, look and name one thing at a time first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: above, under, in between.", point="Position words tell where a thing is.",
                       ell="Pre-teach 3 words with gestures: above (hand up high), under (hand low), in between (stand in the middle of 2 children).",
                       student="“The ___ is ___ the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Act each word out with a real toy and a table.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we say where the children are.",
        steps=["Name the school.", "Name the children.", "Point from the children to the school.", "Say: “The children are in front of the school.”"],
        tools=[POSn("ball"), MAP([[1, 1, "school"], [0, 0, "child"], [1, 0, "child"], [2, 0, "child"]], 3, 2)], point="A position sentence names both things and the word between them: the children, in front of, the school.", say="“Where are the children from the school? How do you know?”", student="“The children are in front of the school.”",
        ell="Stand in front of the classroom door and say it.", tier2="Use a toy house and 3 toy people.",
        watch="Saying “at school”. Response: “Yes. Where are they from the school? Nothing is in the way: in front of.”"),
    _gd(intro="In this problem we say where the plums are.",
        steps=["Name the rows: bananas, plums, apples.", "Point to the plums.", "Look up: the bananas.", "Say: “The plums are under the bananas.”"],
        tools=[MAP([[0, 2, "bananas"], [0, 1, "plums"], [0, 0, "apples"]], 1, 3), POSn("apple")], point="Under means lower down than the other thing: the plums' shelf is below the bananas.", say="“Are the plums above or under the bananas? How do you know?”", student="“The plums are under the bananas.”",
        ell="Flat hand up (bananas), fist under it (plums).", tier2="Put real fruit on 2 shelves.",
        watch="Saying “above”. Response: “Point to the plums. Now point to the bananas. Which is higher up?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we say where the trees are.",
        steps=["Name the slide, the swing, the trees.", "The slide and the swing are at the front.", "The trees are at the back.", "Say: “The trees are behind the playground.”"],
        tools=[MAP([[0, 1, "trees"], [1, 1, "trees"], [2, 1, "trees"], [0, 0, "slide"], [2, 0, "swing"]], 3, 2), POSn("ball")], point="Behind means at the back of the other thing: the playground is in the way.", say="“Where are the trees? How do you know?”", student="“The trees are behind the playground.”",
        ell="Frame: “The ___ are behind the ___.”", tier2="Stand a toy tree behind a toy slide.",
        watch="Saying “up”. Response: “They look high, but they are at the back. The playground is in the way: behind.”"),
    _gd(intro="In this problem we say where the apples are.",
        steps=["Name the rows: pears, apples, strawberries.", "Point to the apples.", "Point to the strawberries.", "Say: “The apples are above the strawberries.”"],
        tools=[MAP([[0, 2, "pears"], [0, 1, "apples"], [0, 0, "strawberries"]], 1, 3), POSn("apple")], point="Above means higher up than the other thing. We compare the apples with the strawberries only.", say="“Are the apples above or under the strawberries? How do you know?”", student="“The apples are above the strawberries.”",
        ell="Forced choice: “above or under?”", tier2="Hold a real apple up high and a strawberry low.",
        watch="Naming the pears as the other thing. Response: “We look at the apples and the strawberries. Which is higher?”"),
    _gd(intro="In this problem we say where the bird is.",
        steps=["Name the bus.", "Name the bird.", "The bird is higher up.", "Say: “The bird is above the bus.”"],
        tools=[MAP([[1, 2, "bird"], [1, 0, "bus"]], 3, 3), POSn("ball")], point="Above means higher up, not touching: the bird is in the air over the bus.", say="“Where is the bird? Is it on the bus? How do you know?”", student="“The bird is above the bus.”",
        ell="Children reach up high: “above”.", tier2="Hold a toy bird above a toy bus.",
        watch="Saying “on the bus”. Response: “Is it touching the bus? No. It is higher up: above.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the dog under the bench.",
        steps=["Look at both pictures.", "Find the dog lower down than the seat.", "Circle it."],
        tools=[POSn("ball")], point="Under means lower down: the dog is below the seat of the bench.", ell="Frame: “The dog is under the bench.”",
        tier2="Put a toy dog on and under a toy bench.", tell="“Under is lower down.”",
        watch="Circling the dog on the bench. Response: “On is on top. Under is lower down. Which dog is lower?”"),
    _gd(intro="In this problem we find the fruit just under the bananas.",
        steps=["Find the bananas.", "Look at the shelf lower down.", "Circle the strawberries."],
        tools=[MAP([[0, 2, "bananas"], [0, 1, "strawberries"], [0, 0, "pears"]], 1, 3), POSn("apple")], point="Under is the shelf just lower down than the bananas.", ell="Frame: “The strawberries are under the bananas.”",
        tier2="Point to the bananas, then slide your finger down one shelf.", tell="“Find the bananas first.”",
        watch="Circling the pears at the bottom. Response: “Under is the next shelf down. Which one is just under?”"),
    _gd(intro="In this problem we draw a ball in front of the school.",
        steps=["Find the school.", "Find the front: the grass by the door.", "Draw a ball there."],
        tools=[POSn("ball"), MAP([[1, 1, "school"]], 3, 2)], point="★★ In front of: at the front, so nothing is in the way.", ell="Frame: “The ball is in front of the school.”",
        tier2="Put a real ball in front of a toy house first.", tell="“Draw it on the grass, at the front.”",
        watch="Drawing the ball on the roof. Response: “That is on the school. In front is at the front, on the grass.”"),
    _gd(intro="In this problem we draw a sun above the bus.",
        steps=["Find the bus.", "Look higher up.", "Draw a sun above the bus."],
        tools=[MAP([[1, 0, "bus"]], 3, 3), POSn("ball")], point="★★★ Above means higher up, not touching: the sky over the bus.", ell="Frame: “The sun is above the bus.”",
        tier2="Hold a paper sun above a toy bus first.", tell="“Above is higher up.”",
        watch="Drawing the sun on the bus or under it. Response: “Show me above with your hand. Higher than the bus.”", reveals="Places a thing from a position word. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we say where the ball is.",
        steps=["Name the slide.", "Name the swing.", "Find the ball in the middle.", "Say: “The ball is in between the slide and the swing.”"],
        tools=[MAP([[0, 0, "slide"], [1, 0, "ball"], [2, 0, "swing"], [1, 1, "trees"]], 3, 2), POSn("ball")], point="In between with 2 named things: the ball has a thing on each side.",
        reveals="Says “in between” and names both things. Then, words only: “The slide is in front of the trees.”",
        ell="Frame: “The ball is in between the ___ and the ___.”", tier2="Allow the child to point to each thing first.",
        watch="Naming only one thing. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

L["warm4"] = [
    dict(q=f'Count the apples.{V(grid_of("apple", 6, per=3, s=60, gap=16))}', a="6", slide="Count the apples.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>heavier</b> one.{V(balance("feather", "teddy", heavy="right"))}', a="the teddy (its side is down)", slide="Circle the heavier one.", strand="Mass", when="last term", calc=False),
    dict(q=f'Circle the <b>double</b>.{V(side(F(side(dice(2, s=70, face="#fffbea"), dice(2, s=70, face="#fffbea"), gap=8)), F(side(dice(2, s=70, face="#fffbea"), dice(3, s=70, face="#fffbea"), gap=8)), gap=16))}',
         a="the left one (2 and 2)", slide="Circle the double.", strand="Doubles", when="last month", calc=False),
    dict(q=f'Circle the <b>square</b>.{V(opts(shape("circle", 70), shape("square", 70), shape("tri", 70)))}', a="the square (in the middle)", slide="Circle the square.",
         strand="Shape", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will say where things are."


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

_SHELF1 = MAP([[0, 2, "bananas"], [0, 1, "plums"], [0, 0, "apples"]], 1, 3)
_PLAY = MAP([[0, 0, "slide"], [1, 0, "ball"], [2, 0, "swing"], [1, 1, "trees"]], 3, 2)
_add26(L, {
    "prereq": [
        (None, None, _S(["Put a real teddy in front of a box, then behind it.", "Ask: “Can you see all of teddy?”"], ["Point to the box in each picture.", "Circle the teddy at the front, not hidden."],
                        "“In front of is at the front. Nothing is in the way.”", [POSn("teddy")])),
        (None, None, _S(["Show a toy slide and a toy swing (or photos).", "Touch each one and say its name."], ["Point to the slide, then the swing."],
                        "“First we name the things. Then we say where they are.”", [MAP([[0, 0, "slide"], [2, 0, "swing"]], 3, 1)])),
    ],
    "ido": [
        (None, None, _S(["Put toy people at the front of a toy house (the school).", "Walk a finger from the people to the door."], ["Point to the school, then to the children at the front."],
                        "“The children are at the front of the school: in front of.”", [POSn("ball"), MAP([[1, 1, "school"], [0, 0, "child"], [1, 0, "child"], [2, 0, "child"]], 3, 2)])),
        (None, None, _S(["Stack 3 trays: bananas on top, plums, apples at the bottom.", "Touch the bananas, slide your hand down one: plums."], ["Point to the bananas.", "Move your finger down one shelf: plums."],
                        "“The plums are lower down than the bananas: under.”", [_SHELF1, POSn("apple")])),
    ],
    "wedo": [
        (None, None, _S(["Put toy trees at the back and a toy slide and swing at the front.", "Look from the front: the trees are part hidden."], ["Point to the slide and swing at the front.", "Point to the trees at the back."],
                        "“The trees are at the back: behind the playground.”", [MAP([[0, 1, "trees"], [1, 1, "trees"], [2, 1, "trees"], [0, 0, "slide"], [2, 0, "swing"]], 3, 2), POSn("ball")])),
        (None, None, _S(["Stack 3 trays: pears, apples, strawberries.", "Touch the apples. Point up: pears. Point down: strawberries."], ["Point to the apples.", "Is the strawberry shelf higher or lower?"],
                        "“The apples are higher up than the strawberries: above.”", [MAP([[0, 2, "pears"], [0, 1, "apples"], [0, 0, "strawberries"]], 1, 3), POSn("apple")])),
        (None, None, _S(["Hold a paper bird higher up than a toy bus, not touching.", "Say: “The bird is above the bus.”"], ["Point to the bus, then move your finger up to the bird."],
                        "“Above is higher up, not touching.”", [MAP([[1, 2, "bird"], [1, 0, "bus"]], 3, 3), POSn("ball")])),
    ],
    "youdo": [
        (None, None, _S(["Put a toy dog on a toy bench, then under it.", "Say on, under."], ["Point to the seat in each picture.", "Circle the dog lower down."],
                        "“Under is lower down than the seat.”", [POSn("ball")])),
        (None, None, _S(["Stack 3 trays: bananas, strawberries, pears.", "Touch the bananas. Slide down one: strawberries."], ["Point to the bananas.", "Move your finger down one shelf. Circle that fruit."],
                        "“Just under the bananas are the strawberries.”", [MAP([[0, 2, "bananas"], [0, 1, "strawberries"], [0, 0, "pears"]], 1, 3), POSn("apple")])),
        (None, None, _S(["Put a real ball in front of a toy house.", "Is anything in the way? No: it is at the front."], ["Point to the door of the school.", "Draw the ball on the grass at the front."],
                        "“In front of is at the front.”", [POSn("ball"), MAP([[1, 1, "school"]], 3, 2)])),
        (None, None, _S(["Hold a paper sun higher up than a toy bus.", "Do not touch the bus."], ["Point to the bus.", "Move your finger up to the sky. Draw the sun there."],
                        "“Above is higher up, not touching.”", [MAP([[1, 0, "bus"]], 3, 3), POSn("ball")])),
    ],
    "exit": [
        (None, None, _S(["Put a ball between a toy slide and a toy swing.", "Touch slide, ball, swing."], ["Point to the slide, the ball, then the swing."],
                        "“A thing on each side: the ball is in between.”", [_PLAY, POSn("ball")])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the apples.", steps=["Touch each apple.", "Say one number for each apple.", "The last number is how many: 6."],
          point="The last number we say tells how many: 6 apples, 2 rows of 3.", ell="Frame: “There are 6 apples.”", tier2="Put a counter on each apple.",
          watch="Counting an apple twice. Response: “Touch each apple once.”", tools=[{"k": "objects", "kind": "apple", "n": 6, "color": "red"}],
          support=_S(["Put a counter on each apple.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 6.”", [{"k": "objects", "kind": "apple", "n": 6, "color": "red"}, {"k": "dotcards", "n": 6}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the teddy."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The teddy is heavier.” Push a hand down for “heavier”.",
          tier2="Hold a feather in one hand and a teddy in the other.", watch="Circling the feather, the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}],
          support=_S(["Put a feather and a teddy on a balance.", "Watch which side goes down: the teddy."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}])),
    _gd26(intro="In this box we find the double.", steps=["Count the dots on each dice.", "2 and 2: the same.", "Circle the double."],
          point="A double has the same number twice: 2 and 2.", ell="Frame: “2 and 2. It is a double.”", tier2="Put counters on each dice.",
          watch="Circling 2 and 3. Response: “Are both dice the same?”", tools=[{"k": "dice", "n": 2, "values": [2, 2]}],
          support=_S(["Put 2 counters on each dice.", "Are both the same? Yes: a double."], ["Draw 2 dots and 2 dots.", "Same on both sides."],
                     "“Same number twice: a double.”", [{"k": "dice", "n": 2, "values": [2, 2]}, {"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Count the sides of each one.", "Circle the shape with 4 sides the same."],
          point="A square has 4 straight sides, all the same length, and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
          support=_S(["Hold a circle, a square and a triangle block.", "Run a finger along each side and count."], ["Draw a square.", "Count its 4 sides."],
                     "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _gm(sec, i):
    return [t for t in b.note_tools(L, sec, i) if t["k"] == "gridmap"][0]


_P = lambda scene, items, ask: b.PS(scene, items, ask=ask)
set_best(L, {
    "warm": [
        [b.CM(6, "apple", "scatter"), b.OB("apple", 6, "red"), b.DC(6, "dice")],
        [b.BAL(["leaf"], ["teddy"]), b.BAL(["teddy"], ["cube", "cube", "cube"])],
        [b.DI(2, 2, doubles=True), b.DC(4, "domino", parts=[2, 2]), b.ML(2, 2, "dot", "dot")],
        [b.S2("circle", "square", "triangle", show=["sides"], hide=True), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
    ],
    "prereq": [
        [_P("bedroom", [["teddy", "in front of", "box"], ["teddy", "behind", "box"]], "in front of"), b.POS("teddy")],
        [_P("park", [["slide", "next to", "swing"]], "slide"), _gm("prereq", 1)],
    ],
    "ido": [
        [_P("park", [["children", "in front of", "school"]], "in front of"), _gm("ido", 0), b.POS("ball")],
        [_P("table", [["bananas", "above", "plums"], ["plums", "above", "apples"]], "under"), _gm("ido", 1), b.POS("apple")],
    ],
    "wedo": [
        [_P("park", [["trees", "behind", "slide"], ["trees", "behind", "swing"]], "behind"), _gm("wedo", 0), b.POS("ball")],
        [_P("table", [["pears", "above", "apples"], ["apples", "above", "strawberries"]], "above"), _gm("wedo", 1), b.POS("apple")],
        [_P("park", [["bird", "above", "bus"]], "above"), _gm("wedo", 2), b.POS("ball")],
    ],
    "youdo": [
        [_P("park", [["dog", "on", "bench"], ["dog", "under", "bench"]], "under"), b.POS("ball")],
        [_P("table", [["bananas", "above", "strawberries"], ["strawberries", "above", "pears"]], "under"), _gm("youdo", 1), b.POS("apple")],
        [_P("park", [["ball", "in front of", "school"]], "in front of"), _gm("youdo", 2), b.POS("ball")],
        [_P("park", [["sun", "above", "bus"]], "above"), _gm("youdo", 3), b.POS("ball")],
    ],
    "exit": [
        [_P("park", [["ball", "between", "slide", "swing"]], "between"), _gm("exit", 0), b.POS("ball")],
    ],
})
_S = lambda sec, i, scene, items: (b.PS(scene, items, hide=False), _gm(sec, i))
set_support_tools(L, {
    "warm": [(b.CM(6, "apple", "scatter"), b.DC(6)), (b.BAL(["leaf"], ["teddy"]), b.BAL(["leaf"], ["teddy"])), (b.DI(2, 2, doubles=True), b.DC(4, "domino", parts=[2, 2])),
             (b.PB(["square", "triangle"]), b.S2("circle", "square", "triangle", show=["sides"]))],
    "prereq": [(b.PS("bedroom", [["teddy", "in front of", "box"], ["teddy", "behind", "box"]], hide=False), b.POS("teddy")), _S("prereq", 1, "park", [["slide", "next to", "swing"]])],
    "ido": [_S("ido", 0, "park", [["children", "in front of", "school"]]), _S("ido", 1, "table", [["bananas", "above", "plums"], ["plums", "above", "apples"]])],
    "wedo": [_S("wedo", 0, "park", [["trees", "behind", "slide"]]), _S("wedo", 1, "table", [["pears", "above", "apples"], ["apples", "above", "strawberries"]]), _S("wedo", 2, "park", [["bird", "above", "bus"]])],
    "youdo": [(b.PS("park", [["dog", "on", "bench"], ["dog", "under", "bench"]], hide=False), b.POS("ball")), _S("youdo", 1, "table", [["bananas", "above", "strawberries"]]),
              _S("youdo", 2, "park", [["ball", "in front of", "school"]]), _S("youdo", 3, "park", [["sun", "above", "bus"]])],
    "exit": [_S("exit", 0, "park", [["ball", "between", "slide", "swing"]])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the teddy (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['teddy']}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the left one (2 and 2)', tool={'k': 'dice', 'n': 2, 'values': [2, 2], 'doubles': True}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the teddy in front of the box.', answer=2, at=2, correct_when='Points to the second picture (the teddy is in front of the box)', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='build', prompt='Show the slide, then show the swing.', correct_when='Builds it: points to the slide, then to the swing', tool={'k': 'gridmap', 'cols': 3, 'rows': 1, 'items': [[0, 0, 'slide'], [2, 0, 'swing']], 'char': 'none', 'label': 'Picture map'}),
    ],
    "ido": [
        dict(mode='say', prompt='Find the children.', frame='The children are ___ the school.', correct_when='Points to it and says it (or points while the adult says it): “The children are in front of the school.”', tool={'k': 'gridmap', 'cols': 3, 'rows': 2, 'items': [[1, 1, 'school'], [0, 0, 'child'], [1, 0, 'child'], [2, 0, 'child']], 'char': 'none', 'label': 'Picture map'}),
        dict(mode='say', prompt='Find the plums.', frame='The plums are ___ the bananas.', correct_when='Points to it and says it (or points while the adult says it): “The plums are under the bananas.” (The plums are above the apples.)', tool={'k': 'gridmap', 'cols': 1, 'rows': 3, 'items': [[0, 2, 'bananas'], [0, 1, 'plums'], [0, 0, 'apples']], 'char': 'none', 'label': 'Picture map'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Find the trees.', frame='The trees are ___ the playground.', correct_when='Points to it and says it (or points while the adult says it): “The trees are behind the playground.” (behind the slide and the swing)', tool={'k': 'gridmap', 'cols': 3, 'rows': 2, 'items': [[0, 1, 'trees'], [1, 1, 'trees'], [2, 1, 'trees'], [0, 0, 'slide'], [2, 0, 'swing']], 'char': 'none', 'label': 'Picture map'}),
        dict(mode='say', prompt='Point to the apples and tell me: above or under?', frame='The apples are ___ the strawberries.', correct_when='Says it (or points while the adult says it): “The apples are above the strawberries.” (The apples are under the pears.)', tool={'k': 'gridmap', 'cols': 1, 'rows': 3, 'items': [[0, 2, 'pears'], [0, 1, 'apples'], [0, 0, 'strawberries']], 'char': 'none', 'label': 'Picture map'}),
        dict(mode='say', prompt='Find the bird.', frame='The bird is ___ the bus.', correct_when='Points to it and says it (or points while the adult says it): “The bird is above the bus.”', tool={'k': 'gridmap', 'cols': 3, 'rows': 3, 'items': [[1, 2, 'bird'], [1, 0, 'bus']], 'char': 'none', 'label': 'Picture map'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the dog under the bench.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the dog under the bench)'),
        dict(mode='tap', card='picture', prompt='Point to the fruit just under the bananas.', choices=['banana', 'strawberry', 'pear'], answer='strawberry', correct_when='Points to or taps the strawberry (the middle shelf)', tool={'k': 'gridmap', 'cols': 1, 'rows': 3, 'items': [[0, 2, 'bananas'], [0, 1, 'strawberries'], [0, 0, 'pears']], 'char': 'none', 'label': 'Picture map'}),
        dict(mode='build', prompt='Put a counter in front of the school.', correct_when='Builds it: a ball drawn at the front of the school (on the grass)', tool={'k': 'gridmap', 'cols': 3, 'rows': 2, 'items': [[1, 1, 'school']], 'char': 'none', 'label': 'Picture map'}),
        dict(mode='build', prompt='Put a counter above the bus.', correct_when='Builds it: a sun drawn higher up than the bus, not touching it', tool={'k': 'gridmap', 'cols': 3, 'rows': 3, 'items': [[1, 0, 'bus']], 'char': 'none', 'label': 'Picture map'}),
    ],
    "exit": [
        dict(mode='say', prompt='Explain: “It is in between the ___ and the ___.”?', frame='It is in between the ___ and the ___.', correct_when='Says it (or points while the adult says it): “The ball is in between the slide and the swing.”', tool={'k': 'gridmap', 'cols': 3, 'rows': 2, 'items': [[0, 0, 'slide'], [1, 0, 'ball'], [2, 0, 'swing'], [1, 1, 'trees']], 'char': 'none', 'label': 'Picture map'}),
    ],
})
