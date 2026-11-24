"""PK4 · Shapes in the environment.
Sources: WRM Reception Autumn Block 4 (Circles and triangles) Step 3: the teaching slides (photos: What shapes do you see?
I can see a ___.), the step page (notes and guidance, key questions, sentence stems, adult-led activities: photo talk,
shape hunt in school, shape walk, dough prints with bottle tops, lids and blocks) and its Guide D teaching guide.
Sheet ideas: MW4K Coloring, Tracing, and Drawing Circles / Triangles sets. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _place, _size, _w
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, match, hoops2, pattern, balance, INK)

V = lambda s: f'<div class="vis">{s}</div>'
RED_, GRY = "#d33", "#9aa3ad"


def _learn_pic(kind, s=130):
    """round / straight side / corner: a shape with the part marked in red."""
    W = s + 8
    if kind == "round":
        body = f'<circle cx="{W/2}" cy="{W/2}" r="{s*0.45}" fill="#9ecbe8" stroke="{RED_}" stroke-width="7"/>'
    else:
        a, b, c = (W / 2, 8), (W - 8, W - 10), (8, W - 10)
        body = f'<polygon points="{a[0]},{a[1]} {b[0]},{b[1]} {c[0]},{c[1]}" fill="#f6b8d0" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        if kind == "side":
            body += f'<line x1="{c[0]}" y1="{c[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{RED_}" stroke-width="8" stroke-linecap="round"/>'
        else:
            body += f'<circle cx="{a[0]}" cy="{a[1]+4}" r="10" fill="{RED_}"/>'
    return svg._svg(W, W, body)


def _house(W=440, H=330):
    """a street scene: house with a triangle roof and a round window, the sun, a triangle flag."""
    gy = H - 10
    b = f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{GRY}" stroke-width="3"/>'
    b += f'<circle cx="64" cy="62" r="42" fill="#ffd84a" stroke="{INK}" stroke-width="2.4"/>'           # sun
    hx, hw, hy = 150, 200, gy - 150
    b += f'<rect x="{hx}" y="{hy}" width="{hw}" height="150" fill="#f3e0c0" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<polygon points="{hx-20},{hy} {hx+hw+20},{hy} {hx+hw/2},{hy-120}" fill="#d9534f" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'   # roof
    b += f'<circle cx="{hx+hw/2}" cy="{hy-42}" r="22" fill="#9ecbe8" stroke="{INK}" stroke-width="2.4"/>'   # round window in the roof
    b += f'<rect x="{hx+hw/2-28}" y="{gy-86}" width="56" height="86" rx="4" fill="#8a5a2b" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<circle cx="{hx+hw/2+16}" cy="{gy-44}" r="5" fill="#ffd84a" stroke="{INK}" stroke-width="1.2"/>'
    px = 400                                                                                          # flag pole
    b += f'<line x1="{px}" y1="{gy}" x2="{px}" y2="{gy-190}" stroke="#555" stroke-width="5"/>'
    b += f'<polygon points="{px},{gy-190} {px},{gy-130} {px-58},{gy-160}" fill="#3f9b3a" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    return svg._svg(W, H, b)


def _print(shape, s=110):
    """a dough print: a beige dough round with a shape pressed into it."""
    W = s + 8
    b = f'<ellipse cx="{W/2}" cy="{W/2}" rx="{s*0.5}" ry="{s*0.47}" fill="#f1dcb0" stroke="#b08a50" stroke-width="2.4"/>'
    if shape == "circle":
        b += f'<circle cx="{W/2}" cy="{W/2}" r="{s*0.28}" fill="#dcc08a" stroke="#8a6a35" stroke-width="3"/>'
    else:
        b += f'<polygon points="{W/2},{W/2-s*0.3} {W/2+s*0.32},{W/2+s*0.24} {W/2-s*0.32},{W/2+s*0.24}" fill="#dcc08a" stroke="#8a6a35" stroke-width="3" stroke-linejoin="round"/>'
    return svg._svg(W, W, b)


def _bunting(W=640, H=250, BW=430):
    """bunting (triangle flags on a string) over a round road sign."""
    import math as m
    b = f'<path d="M6,20 Q{BW/2},90 {BW-6},20" fill="none" stroke="#555" stroke-width="3"/>'
    cols = ["#e85d9a", "#f2c300", "#2f6fd1", "#3f9b3a", "#7b4bb7"]
    for i in range(5):
        t = (i + 0.5) / 5
        x = (1 - t) ** 2 * 6 + 2 * (1 - t) * t * (BW / 2) + t * t * (BW - 6)
        y = (1 - t) ** 2 * 20 + 2 * (1 - t) * t * 90 + t * t * 20
        b += f'<polygon points="{x-34},{y-2} {x+34},{y-2} {x},{y+66}" fill="{cols[i]}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
    b += pkpic("roundsign", BW + 110, H - 128, 150, "#d9534f")
    return svg._svg(W, H, b)


L = dict(
    id="PK_Shapes_in_the_environment", warm_h=30, check_h=46,
    tools=["timer", "counters", "cube"],
    grade="PK4",
    title="Shapes in the environment",
    ican="I can find circles and triangles around me.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Autumn Block 4 · Step 3",
    warm_domains=["Patterns", "Mass"],
    warm=[
        dict(low=dict(q=f'What comes next? Draw it or say it.{V(pattern(["apple", "pear", "apple", "pear", "apple"], s=62))}', a="pear", slide="What comes next? apple, pear, apple, pear, apple, ..."),
             high=dict(q=f'What comes next? Draw it or say it.{V(pattern(["car", "ball", "ball", "car", "ball"], s=62))}', a="ball", slide="What comes next? car, ball, ball, car, ball, ...")),
        dict(low=dict(q=f'Circle the <b>heavier</b> one.{V(balance("teddy", "balloon", heavy="left", col=(None, "#2f6fd1")))}', a="the teddy (its side is down)", slide="Circle the heavier one."),
             high=dict(q=f'Circle the <b>lighter</b> one.{V(balance("apple", "balloon", heavy="left", col=(None, "#2f6fd1")))}', a="the balloon (its side is up)", slide="Circle the lighter one.")),
    ],
    prereq=[
        dict(q=f'Color the circle.{V(choose(["triangle", "circle"], s=90, col="white", write=False))}', a="the circle (on the right)", slide="Color the circle."),
        dict(q=f'Circle the triangle.{V(choose(["circle", "circle", "triangle"], s=80, col="white", write=False))}', a="the triangle (on the right)", slide="Circle the triangle."),
    ],
    intro=dict(
        vocab=[("round", "curved all the way, like a ball"), ("straight side", "a side that does not bend"), ("corner", "where 2 straight sides meet")],
        svg=side(caption(_learn_pic("round"), "round"), caption(_learn_pic("side"), "straight side"), caption(_learn_pic("corner"), "corner"), gap=60),
        rule="A circle is round all the way. A triangle has 3 straight sides and 3 corners.",
        stem="I can see a ___.",
    ),
    ido=[
        dict(prompt="What shape is the clock?", svg=side(one("clock", 220), one("circle", 150, "white"), gap=70),
             a="A circle. “I can see a circle.”",
             notes="SAY: 'This is our clock. Look at its shape.' DO: Trace round the edge of the clock with your finger, slowly, all the way back to the start. "
                   "SAY: 'It is round all the way. No corners. It is a circle.' Point to the circle beside it: 'Same shape.' Children draw a circle in the air. All say: 'I can see a circle.'"),
        dict(prompt="What shape is this sign?", svg=side(one("warnsign", 220), one("triangle", 150, "white"), gap=70),
             a="A triangle. 3 straight sides, 3 corners.",
             notes="SAY: 'We see this sign on the road. What shape is it?' DO: Run your finger along each straight side and stop at each corner: "
                   "'Straight side, corner. Straight side, corner. Straight side, corner.' Count the corners together: 1, 2, 3. "
                   "SAY: '3 straight sides and 3 corners. It is a triangle.' All say: 'I can see a triangle.'"),
    ],
    wedo=[
        dict(prompt="What shapes can you see?", svg=_house(),
             a="Circles: the sun and the round window. Triangles: the roof and the flag.",
             notes="ASK: 'What shapes can you see?' A child comes to the board, points and says: 'I can see a circle.' Trace it with your finger for the class. "
                   "Then: 'Who can find a triangle?' Count the corners of the roof together. Keep going until all 4 are found (sun, window, roof, flag). "
                   "If a child names the door or the house, say: 'That has straight sides and 4 corners. Is it a triangle? No.' Do not name new shapes."),
        dict(prompt="Is it a circle?", svg=side(one("plate", 200), one("treeslice", 200), gap=70),
             a="The plate is a circle. The tree slice is almost a circle: its edge is bumpy.",
             notes="SAY: 'Is the plate a circle?' Trace the edge: round all the way. Yes. 'Is the tree slice a circle?' Trace the edge slowly: it goes in and out. "
                   "SAY: 'It is almost a circle. It is bumpy, not round all the way.' Children show a thumb up for a circle and a wobbly hand for almost."),
        dict(prompt="Circle or triangle? Sort them.",
             svg=stack(side(frame(one("jarlid", 80), pad=8), frame(one("sandwich", 80), pad=8), frame(one("wheel", 80), pad=8), frame(one("flag", 80), pad=8), gap=24),
                       hoops2((one("circle", 54, "white"), one("triangle", 54, "white")), w=260, h=120), gap=30),
             a="Circle hoop: the jar lid and the wheel. Triangle hoop: the sandwich and the flag.",
             notes="Put 2 hoops on the floor, a circle card by one and a triangle card by the other. Hold up a real jar lid, half a sandwich (or a picture), a toy wheel and a paper flag. "
                   "For each one: 'Round all the way, or 3 straight sides?' A child traces it and puts it in a hoop. Then point to each picture on the slide and to its hoop."),
        dict(prompt="Which one made this print?", svg=match([one("jarlid", 90), one("triblock", 90)], [_print("triangle"), _print("circle")], gap=60),
             a="The jar lid made the circle. The triangle block made the triangle.",
             notes="Before the lesson, press a jar lid and a triangle block into dough. Show the prints. ASK: 'Which one made this print? How do you know?' "
                   "A child draws a line from the object to its print. Say: 'The lid is round. It made a circle.' Then children press bottle tops and blocks into their own dough."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the things that are circles.",
             svg=_w(stack(side(frame(one("wheel", 96), pad=8), frame(one("cheese", 96), pad=8), gap=26),
                          side(frame(one("button", 96), pad=8), frame(one("sailboat", 96), pad=8), gap=26), gap=26)),
             a="the wheel and the button"),
        dict(stars=1, prompt="Trace the triangles.", svg=_w(side(one("hat_trace", 150), one("sail_trace", 150), gap=30)),
             a="the hat and the sail traced along the dots"),
        dict(stars=2, prompt="Match each one to its shape.", svg=match([one("orange", 96), one("tent", 96)], [one("triangle", 80, "white"), one("circle", 80, "white")], gap=50),
             a="orange to the circle, tent to the triangle"),
        dict(stars=3, prompt="Circle the one that is <b>not</b> a triangle.",
             svg=_w(stack(side(frame(one("tile", 96, "#f6d2e0"), pad=8), frame(one("cakeslice", 96), pad=8), gap=26), side(frame(one("tile_down", 96, "#f6d2e0"), pad=8), gap=0), gap=26)),
             a="the cake slice (one side is curved)"),
    ],
    exit=[
        dict(wide=True, prompt="Point to a triangle. Point to a circle. Say: I can see a ___.", svg=_bunting(), work="",
             a="points to a flag (triangle) and the sign (circle); says “I can see a triangle / circle.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B4 Step 3), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 4 · Step 3 · Shapes in the environment"
L["guide_url"] = "https://drive.google.com/file/d/1VdJ04XTea120FfUXl180EFU6JoYEJGZa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Circles and triangles are all around us. Children find them, trace them and say: “I can see a circle / triangle.”</p>
<div class="dnm"><b>Do not miss:</b> a triangle needs 3 straight sides and 3 corners. Some things are almost a circle or almost a triangle (a bumpy tree slice, a cake slice with a curved side).</div>
<h4>Key model</h4><p>Trace the edge with a finger: round all the way, or straight side, corner, 3 times.</p>
<h4>Avoid</h4><p>Teaching new shape names (square, rectangle). Calling a shape a triangle only because it is pointy.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. Read every box aloud; children point first, then draw or circle. Rotate: patterns, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a circle and color it.</li><li>Find a triangle and circle it.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot yet name a circle and a triangle, pause. Hold, feel and name real shapes (a hoop, a triangle block) before finding them in pictures.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>round</b> = curved all the way</li><li><b>straight side</b> = a side that does not bend</li><li><b>corner</b> = where 2 straight sides meet</li></ul>
<h4>Teacher words</h4><ul><li>“What shapes can you see?”</li><li>“How do you know it is a triangle?”</li><li>“Is it a circle all the way round?”</li></ul>
<h4>Routine</h4><p>Look, trace, count the corners, say: “I can see a ___.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Trace the clock: round all the way, no corners, a circle.</li><li>Trace the road sign: straight side, corner, 3 times, a triangle.</li><li>Say the stem: “I can see a ___.”</li></ol>
<h4>Watch for</h4><ul><li><b>Calls any pointy thing a triangle:</b> “Count the corners. Are the sides straight?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Find the shapes in a street picture, decide circle or almost circle, sort real objects into a circle hoop and a triangle hoop, match objects to dough prints.</p>
<h4>Watch for</h4><ul><li><b>Names the door or the house:</b> “It has 4 corners. Is it a triangle? No.” Do not name it.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the picture. Check every child's first ★ problem within 2 minutes. Real shapes on the tables to hold.</p>
<h4>Skip if overloaded</h4><p>Protect: find a circle, find a triangle. Leave the match (★★) and the almost triangle (★★★) until children find both shapes in pictures.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>On the picture: points to a triangle flag and to the round sign, and says “I can see a triangle / circle.”</li><li>If time: hold up a real triangle block. “Is it a triangle? How do you know?” (3 straight sides, 3 corners)</li></ul>
<h4>Show call</h4><p>Show a picture of a roundabout sign and a slice of watermelon. “Which is a circle? Which is almost a triangle?” A child traces to prove it.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see a ___.” “It is round.” “It has 3 straight sides and 3 corners.”</p><h4>Support</h4><p>Real circles and triangles to hold and trace.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 4 Step 3 slides and adult-led ideas (photo talk, shape hunt, shape walk, dough prints); sheet ideas from the MW4K Coloring, Tracing, and Drawing Circles and Triangles sets, redrawn. Materials: 2 hoops, circle and triangle cards, play dough, jar lids, bottle tops, triangle blocks, a clock, a toy wheel, a paper flag.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they draw. Help: build the pattern with real fruit and toys and say it together; hold a teddy and a balloon, one in each hand: “Which pulls your hand down?”")
for p, g in zip(L["prereq"], [
    _gd(point="A circle is round all the way, with no corners. Trace it to check.", say="“Which one is round all the way?”", ell="Show a real hoop and say “circle” together.",
        tier2="Feel a real circle and a real triangle in a bag first; name each one.",
        watch="Coloring the triangle. Response: trace both shapes with a finger: “Which has corners?”"),
    _gd(point="A triangle has 3 straight sides and 3 corners. Count the corners to check.", say="“Which one has 3 corners?”", ell="Frame: “This is a triangle.”",
        tier2="Count the corners of a real triangle block, touching each one.",
        watch="Circling a circle because it is first. Response: “Look at all of them. Which has corners?”",
        stuck="Gate: if a child cannot name circle and triangle, hold and name real shapes before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A circle is round all the way. A triangle has 3 straight sides and 3 corners.",
                       ell="Pre-teach 3 words with gestures: round (draw a circle in the air), straight side (flat hand slides), corner (touch two fingers to a point).",
                       student="“I can see a circle / triangle.” Rehearse: choral, partner, on your own.",
                       tier2="Trace real shapes with a finger while saying the words.")
for p, g in zip(L["ido"], [
    _gd(point="The clock is a circle: round all the way, no corners.", say="“Trace it with me. Does it stop at a corner?”", student="“I can see a circle.”",
        ell="Draw a big circle in the air and say “circle”.", tier2="Trace a real clock or plate with a finger.",
        watch="Saying “round” but not “circle”. Response: “Round all the way. It is a circle. Say it with me.”"),
    _gd(point="The sign is a triangle: 3 straight sides, 3 corners.", say="“Straight side, corner. How many corners?”", student="“I can see a triangle.”",
        ell="Touch each corner and count: 1, 2, 3.", tier2="Count the corners of a triangle block first.",
        watch="Counting the same corner twice. Response: “Start here. Touch each corner once.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Look for round all the way (circle) or 3 straight sides (triangle). Count corners to check.", say="“What shapes can you see?”", student="“I can see a circle.” “I can see a triangle.”",
        ell="Point and say the shape name together.", tier2="Forced choice: “Is the sun a circle or a triangle?”",
        watch="Naming the door or the house. Response: “Count its corners. 4. Is it a triangle? No.”"),
    _gd(point="Some things are almost a circle. Bumpy or not round all the way means it is not a circle.", say="“Is it round all the way?”", student="“It is a circle.” “It is almost a circle.”",
        ell="Teach “almost” with a hand: thumb up for yes, wobbly hand for almost.", tier2="Trace a real plate and a real leaf or stone.",
        watch="Calling the tree slice a circle. Response: “Trace it slowly. Is it bumpy?”"),
    _gd(point="Sort by shape, not by what it is. Trace it and count the corners.", say="“Round all the way, or 3 straight sides?”", student="“It is a circle. It goes in this hoop.”",
        ell="Hold up the shape card for each hoop while saying its name.", tier2="Sort 2 objects only, one of each.",
        watch="Putting the sandwich in the circle hoop because it is food. Response: “Trace it. Count the corners.”"),
    _gd(point="A round object makes a circle print; a triangle block makes a triangle print.", say="“Which one made this print? How do you know?”",
        student="“The lid made a circle.”", ell="Frame: “The ___ made a ___.”", tier2="Let the child press the objects into dough first.",
        watch="Matching by color. Response: “Look at the shape of the print. Round or 3 corners?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Round all the way, with no corners, is a circle. Trace the outside of each thing.", ell="Frame: “The wheel is a circle.”", tier2="Trace each picture with a finger first.",
        steps="1. Look at each picture. 2. Trace its edge. 3. Round all the way? Circle it.", tell="“Round all the way is a circle.”",
        watch="Circling the cheese (has a round hole). Response: “Trace the outside. Does it have corners?”"),
    _gd(point="Trace a triangle in a picture: 3 straight sides meet at 3 corners.", ell="Say “straight side, corner” as they trace.", tier2="Trace a triangle block on the table first.",
        steps="1. Put your pencil on a dot at a corner. 2. Follow the dots to the next corner. 3. Do 3 sides. 4. Stop where you started.", tell="“3 straight sides, 3 corners.”",
        watch="Lifting the pencil and missing a side. Response: “Count your sides. Do you have 3?”"),
    _gd(point="★★ The outside of each thing shows its shape. Trace it, then find the same shape.", ell="Frame: “The tent is a triangle.”", tier2="Hold a real orange and a triangle block.",
        steps="1. Look at the orange. 2. Round or 3 corners? 3. Draw a line to that shape. 4. Do the tent.", tell="“Find the same shape.”",
        watch="Joining straight across. Response: “Is the orange a triangle? Find the circle.”"),
    _gd(point="★★★ An almost triangle has a curved side. A triangle has 3 straight sides.", ell="Frame: “It is not a triangle. It has a curved side.”", tier2="Run a finger along each side: straight or curved?",
        steps="1. Trace each shape. 2. Are all 3 sides straight? 3. Circle the one with a curved side.", tell="“A triangle has 3 straight sides.”",
        watch="Circling the upside-down triangle. Response: “Turn the page. It is still a triangle.”", reveals="Knows a triangle in any direction. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find a circle and a triangle in a picture and name them.", reveals="Points to a triangle flag and the round sign and names each. Note who points to the post or mixes up the names.",
        ell="Frame: “I can see a ___.”", tier2="Allow the child to trace the shape before naming it.",
        watch="Pointing to the post as a triangle. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.dots(3), w.old(L, 1, "last month"), w.old(L, 0, "last month"), w.one_more("apple", 2, [2, 3, 4], when="last week")])
