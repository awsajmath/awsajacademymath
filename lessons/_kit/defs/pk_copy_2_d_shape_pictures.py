"""PK4 · Copy 2-D shape pictures (WRM Reception Summer Block 3 Step 7).
Sources: the teaching slides (a dog made of a rectangle, a circle, triangles and legs: what shapes can you see? how are
the shapes arranged? I can see ...; now it is your turn to copy this shape picture; a flower of triangles around a
circle; a castle; Your turn: copy complex shape pictures with your own shapes and talk about the positions), the step
page and its Guide D teaching guide (the same shape, in the same place, turned the same way). All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack
from defs._pk_b8 import (set_warm, V, P, C, draw, shp, opts, grid2, pic, dog, house, flower, rocket, boat, rect, arrow, attach, guide,
                         C_SQ, C_TRI, C_CIR, RED, BLU, YEL, PUR, ORG)

S = lambda **k: [{"k": "shapes2d", **k}]
MODEL = lambda s: frame(s, pad=12, fill="#fff7d6")


def tray(*svgs):
    """a tray of loose shapes to copy with."""
    return frame(side(*svgs, gap=20), pad=12, fill="#eef3f7")


def house_sqwin(u=50):
    """a wrong copy: the window is a square."""
    return pic([P(rect(0, 1.2, 2.2, 1.9), C_SQ), P([(-0.2, 1.2), (2.4, 1.2), (1.1, 0)], RED), P(rect(0.35, 1.6, 0.55, 0.55), "#7cc4f0")], u=u)


def dog_pieces(u=55):
    """all 7 loose pieces of the dog, at the model's size and colors (picture fixes, 4 Dec): body, head, tail and 2 ears
    (3 triangles), 2 legs, so the dog can really be copied."""
    d = [pic([it], u=u) for it in dog()]          # body, leg, leg, tail, head, ear, ear
    return tray_rows(side(d[0], d[4], gap=24), side(d[3], d[5], d[6], gap=24), side(d[1], d[2], gap=40))


def tray_rows(*rows):
    return frame(stack(*rows, gap=16), pad=12, fill="#eef3f7")


def dog_nohead(u=60):
    return pic([it for i, it in enumerate(dog()) if i != 4], u=u)


L = dict(
    id="PK_Copy_2_D_shape_pictures", warm_h=30, check_h=46,
    tools=["shapes2d", "numbertrack", "counters"],
    grade="PK4",
    title="Copy 2-D shape pictures",
    ican="I can copy a shape picture.",
    ccss="K.G.B.6",
    wrm="WRM Reception · Summer Block 3 · Step 7",
    prereq=[
        dict(q=f'Circle the circle.{V(opts(shp("square", 80), shp("tri", 88), shp("circle", 80)))}', a="the circle (on the right)", slide="Circle the circle."),
        dict(q=f'Circle the shape <b>above</b> the square.{V(frame(stack(shp("tri", 90, RED), shp("square", 84, BLU), shp("circle", 84), gap=20), pad=16, fill="#fbf7ee"))}',
             a="the red triangle (at the top)", slide="Circle the shape above the square."),
    ],
    intro=dict(
        vocab=[("copy", "make it the same"), ("place", "where it goes"), ("turn", "spin it around")],
        svg=side(MODEL(pic(house(), u=55)), arrow(), pic(house(), u=55), gap=30),
        rule="To copy a picture, use the same shapes in the same places, turned the same way.",
        stem="I can see a ___. I made a ___ using ___.",
    ),
    ido=[
        dict(prompt="What shapes can you see? How are they arranged?", svg=pic(dog(), u=95),
             a="a rectangle (body), a circle (head), triangles (ears and tail), thin rectangles (legs)",
             notes="Point to each part. ASK: 'What shape is the body?' (a rectangle) 'The head?' (a circle) 'The ears?' (triangles) "
                   "ASK: 'Where is the head?' (next to the body, at the top) All say: 'I can see a circle. It is the head.'"),
        dict(prompt="Copy the dog. Same shapes, same places.", svg=side(MODEL(pic(dog(), u=55)), dog_pieces(u=55), gap=40),
             a="the same dog made with real shapes: each shape in the same place, turned the same way",
             notes="SAY: 'First I put the body.' Place a rectangle. 'Next the head: a circle, at the top, next to the body.' "
                   "Then the legs, ears and tail. Turn the ears: 'I turned the triangle to match.' ASK: 'Is it the same?'"),
    ],
    wedo=[
        dict(prompt="What shapes can you see in the flower?", svg=pic(flower(), u=80),
             a="a circle in the middle, 6 triangles around it, a long thin rectangle (the stem)",
             notes="ASK: 'What shapes can you see?' Count the triangles together: 6. ASK: 'Where are the triangles?' (around the circle) "
                   "Frame: 'I can see ___ triangles around the circle.'"),
        dict(prompt="Copy the flower on top of the outline.", svg=side(MODEL(pic(flower(), u=55)), pic(flower("line"), u=55), gap=40),
             a="each shape placed on its outline: the circle first, then the triangles, then the stem",
             notes="Give each pair the outline and real shapes. SAY: 'Put each shape on its outline.' ASK: 'Do you need to turn it?' "
                   "Then copy the flower next to the model, with no outline."),
        dict(prompt="Where does the triangle go? Copy the boat.", svg=side(MODEL(pic(boat(), u=60)), tray(pic([P([(0, 0), (0, 1.7), (1.1, 1.7)], YEL)], u=55), shp("trap", 130), shp("long", 60, "#7a4a24")), gap=40),
             a="the triangle goes above the red shape; its straight, upright side is next to the mast",
             notes="ASK: 'Where does the triangle go?' (above the red shape, next to the mast) 'Is it turned?' A child places it. "
                   "Frame: 'The triangle goes above the ___.'"),
        dict(prompt="Is my copy the same? What is different?", svg=side(MODEL(pic(rocket(), u=55)), pic(rocket(tip_rot=180), u=55), gap=60),
             a="not the same: the top triangle is turned the wrong way (point down)",
             notes="Hold up a copy next to the model. ASK: 'Is it the same? What is the same? What is different?' "
                   "A child fixes it: 'I turned the triangle to match.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the copy that is the same.", svg=stack(MODEL(pic(house(), u=55)), opts(pic(house(window=False), u=45), house_sqwin(45), pic(house(), u=45), gap=14), gap=20),
             a="the house on the right (round window)"),
        dict(stars=1, prompt="Color the shapes to match.", svg=stack(MODEL(pic(boat(), u=55)), pic(boat("line"), u=75, write=True), gap=20),
             a="the copy colored to match: red bottom, brown mast, yellow sail"),
        dict(stars=2, prompt="Circle the copy that is the same.", svg=stack(MODEL(pic(rocket(), u=48)), opts(pic(rocket(tip_rot=180), u=40), pic(rocket(), u=40), pic(rocket()[:1] + rocket()[3:], u=40), gap=14), gap=20),
             a="the middle rocket"),
        dict(stars=3, prompt="Draw the missing shape.", svg=stack(MODEL(pic(dog(), u=50)), dog_nohead(70), gap=20, write=True),
             a="a circle drawn for the head, at the top next to the body"),
    ],
    exit=[
        dict(wide=True, prompt="Copy the house. Draw the 2 missing shapes.", svg=side(MODEL(pic(house(), u=75)), pic([P(rect(0, 1.2, 2.2, 1.9), C_SQ)], u=75), gap=60, write=True), work="",
             a="a triangle roof on top of the square and a circle window; the child says “I can see a triangle on top of the square.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will copy shape pictures. We will use the same shapes in the same places."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 7 · Copy 2-D shape pictures"
L["guide_url"] = "https://drive.google.com/file/d/1_WMzP5Kv91q0Ib-mKBryWWBOZuUYbC81/view"
L["guide"] = guide(
    one_line="A picture is made of separate 2-D shapes. To copy it we match each shape, its place and its turn: “I can see a ___. I made a ___ using ___.”",
    dnm="the same shape, in the same place, turned the same way.",
    model="Real gummed shapes or pattern blocks: first on top of the picture, then next to it.",
    avoid="Drawing shapes freehand (except the last You Do). Naming sides or vertices. 3-D talk.",
    warm="",
    check=["Point to the circle.", "Find the shape above the square (Step 4)."],
    gate="if a child cannot say above, below or next to, practice with 2 tiles first (Step 4).",
    words=["<b>copy</b> = make it the same", "<b>place</b> = where it goes", "<b>turn</b> = spin it around"],
    tw=["“What shapes can you see?”", "“How are the shapes arranged? Where does it go?”", "“How have you turned the shape to match?”"],
    resources="Gummed paper shapes or pattern blocks, printed models (dog, flower, boat, rocket, house) and outline copies, a tray per pair.",
    ido_route=["Dog: name each shape and say where it is.", "Copy the dog: body first, then head, legs, ears, tail.", "Check: same shape, same place, same turn."],
    ido_watch=["<b>Right shapes, wrong places:</b> “Where does it go? Next to what?”"],
    wedo="Name the flower shapes, copy the flower on its outline, place the boat's sail, spot the difference in a rocket copy.",
    wedo_watch=["<b>Ignores a turned shape:</b> hold the 2 side by side: “Is it turned the same way?”"],
    youdo="Read each prompt aloud. Real shapes on the tables to build each picture first.",
    skip="Protect: copy on top of the picture; spot the same copy. Leave the drawing (★★★) for later.",
    exit_items=["“Copy this small picture.” (house: square, triangle, circle window: right shapes in the right places)", "“Which shapes can you see, and where?” (names a shape and a position word)"],
    show_call="Hold one child's copy next to the model: “Is it the same? What is the same? What is different?”",
    stems="“I can see a ___.” “I made a ___ using ___.” “The triangle goes on top.” “I turned the triangle to match.”",
    support="Hand over one shape at a time. Cover the rest of the picture with paper. Match on top before copying beside.")
attach(L,
    prereq=[
        _gd(intro="We find the circle.", steps=["Look at each shape.", "Find the round shape.", "Circle it."], tools=S(shapes=["square", "triangle", "circle"]),
            point="A circle is round all the way around, with no corners.", say="“Point to the circle. How do you know?”", ell="Frame: “This is a circle.”", tier2="Run a finger around a real circle.",
            watch="Circling the square. Response: “Run your finger around it. Is it round, or does it have corners?”"),
        _gd(intro="We find the shape above the square.", steps=["Find the square.", "Look up.", "Circle the shape above it."], tools=S(shapes=["triangle", "square", "circle"]),
            point="Above means higher up. The triangle is higher than the square.", say="“Which shape is above the square? How do you know?”", ell="Hand above your head: above.", tier2="Stack 2 real tiles.",
            watch="Circling the circle (below). Response: “Above is up, higher than the square. Which shape is higher?”",
            stuck="Gate: no position words? Practice above and next to with 2 tiles first."),
    ],
    ido=[
        _gd(intro="We look at the dog. What shapes can you see?", steps=["Point to the body: a rectangle.", "Point to the head: a circle.", "Point to the ears: triangles.", "Say where each one is."],
            tools=S(shapes=["rectangle", "circle", "triangle"]),
            point="A picture is made of separate shapes. Each part of the dog is a shape we know.", say="“What shape is the head? How do you know?”", student="“I can see a circle. It is the head.”",
            ell="Frame: “I can see a ___.”", tier2="Cover all but one part.",
            watch="Naming the animal, not the shape. Response: “Yes, a dog. What shape is its body? It has 4 sides.”"),
        _gd(intro="We copy the dog.", steps=["Put the body first.", "Put the head next to the body.", "Put the legs under the body.", "Turn the ears to match."],
            tools=S(shapes=["rectangle", "circle", "triangle"]),
            point="A copy is the same when each shape is the same, in the same place, turned the same way.", say="“Where does it go? Which way does it turn? How do you know?”", student="“I made a dog using a rectangle, a circle and triangles.”",
            ell="Frame: “I made a ___ using ___.”", tier2="Build on top of the printed dog first.",
            watch="Ears pointing the wrong way. Response: “Look at the model. Which way does the ear point? Turn it to match.”"),
    ],
    wedo=[
        _gd(intro="We find the shapes in the flower.", steps=["Find the circle.", "Count the triangles: 6.", "Find the stem: a long rectangle."],
            tools=S(shapes=["circle", "triangle", "rectangle"]),
            point="Name and count the shapes in a picture, so we know which pieces we need to copy it.", say="“What shapes can you see? How many triangles?”", student="“I can see 6 triangles around the circle.”",
            ell="Frame: “I can see ___ ___.”", tier2="Put a counter on each triangle.",
            watch="Missing the stem. Response: “Look down. The stem is a part too. What shape is it?”"),
        _gd(intro="We copy the flower on its outline.", steps=["Put the circle on its outline.", "Put each triangle on its outline.", "Turn each one to fit.", "Put the stem."],
            tools=S(shapes=["circle", "triangle"]),
            point="An outline helps us copy: a shape fits when its sides match the outline.", say="“Do you need to turn it? How do you know?”", student="“I turned the triangle to fit.”",
            ell="Frame: “I turned the ___.”", tier2="Give the exact shapes needed.",
            watch="Leaving triangles off the outline. Response: “Match each outline. Turn it until the sides fit.”"),
        _gd(intro="We find where the triangle goes in the boat.", steps=["Look at the model.", "Find the sail.", "Put the triangle above the red shape.", "Turn it to match."],
            tools=S(shapes=["triangle", "trapezoid"]),
            point="Place and turn matter. The sail goes above the boat, so the copy looks the same.", say="“Where does the triangle go? How do you know?”", student="“The triangle goes above the red shape.”",
            ell="Frame: “The ___ goes above the ___.”", tier2="Point to the place on the model first.",
            watch="Putting the sail under the boat. Response: “Look at the model. Is it above or below?”"),
        _gd(intro="We check a copy. Is it the same?", steps=["Look at the model.", "Look at the copy.", "Find what is different.", "Fix it."],
            tools=S(shapes=["triangle", {"name": "triangle", "rotate": 180}]),
            point="Check the turn as well as the shape. A triangle that points down is a different place in the picture.", say="“What is the same? What is different?”", student="“The triangle is turned.”",
            ell="Point to the same part on both pictures.", tier2="Lay the copy on top of the model.",
            watch="Saying it is the same. Response: “Look at the top. Which way does it point on the model?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the copy that is the same.", steps=["Look at the model house.", "Check each copy: shapes and places.", "Circle the one that is the same."],
            tools=S(shapes=["square", "triangle", "circle"]),
            point="The same copy has the same shapes in the same places: a circle window, like the model.", ell="Frame: “It has a circle window.”", tier2="Point to each shape on the model, then on the copy.",
            tell="“Check every shape.”", watch="Circling the house with the square window. Response: “What shape is the window on the model? Round: a circle.”"),
        _gd(intro="In this problem we color the copy to match.", steps=["Look at the model.", "Find the same shape on the copy.", "Color it the same color."],
            tools=S(shapes=["trapezoid", "triangle", "rectangle"]),
            point="Match each shape in the copy to the same shape in the model.", ell="Frame: “The sail is yellow.”", tier2="Color one shape at a time.",
            tell="“One shape at a time.”", watch="Mixing up the colors. Response: “Point to that shape on the model. What color is it?”"),
        _gd(intro="In this problem we find the copy that is the same.", steps=["Look at the model rocket.", "Check the top, the sides, the window.", "Circle the same one."],
            tools=S(shapes=["triangle", "rectangle", "circle"]),
            point="★★ Check the turn and every part: the tip must point the same way as the model.", ell="Frame: “It is the same.”", tier2="Lay each copy next to the model.",
            tell="“Look at the top triangle.”", watch="Circling the turned tip. Response: “Which way does the model point? Up. Does this one?”"),
        _gd(intro="In this problem we draw the missing shape.", steps=["Look at the model dog.", "Find the missing part: the head.", "Draw a circle in the same place."],
            tools=S(shapes=["circle"]),
            point="★★★ Copy the shape and its place: the head is a circle at the top.", ell="Frame: “I drew a circle for the head.”", tier2="Put a real circle there first.",
            tell="“Same place as the model.”", watch="Drawing the head at the bottom. Response: “Where is the head on the model? At the top.”",
            reveals="Uses shape and position to copy."),
    ],
    exit=[
        _gd(intro="Copy the house. Draw the 2 missing shapes.",
            steps=["Look at the model.", "Draw the roof: a triangle on top.", "Draw the window: a circle.", "Say what you see."],
            tools=S(shapes=["square", "triangle", "circle"]),
            point="Copy shape and position; say which shape goes where.", reveals="Draws a triangle on top and a circle window; says “I can see a triangle on top of the square.”",
            ell="Frame: “I can see a ___ on top of the ___.”", tier2="Allow real tiles instead of drawing.",
            watch="Shapes in the wrong place. Note it; do not correct during the exit ticket."),
    ])
L["learn_guide"] = _gd(intro="In this lesson we will copy shape pictures. We will use the same shapes in the same places.",
                       point="A picture is made of separate shapes. A copy is the same when each shape is the same, in the same place, turned the same way.",
                       ell="Pre-teach 3 words: copy (make 2 pictures the same), place (point to where it goes), turn (spin a real shape).",
                       student="“I can see a ___. I made a ___ using ___.” Rehearse: choral, partner, on your own.",
                       tier2="Copy on top of the picture first, then next to it.")
set_warm(L, "copy")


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


def _copy(name, shapes, order, say):
    """copy a shape picture: real shapes on top of the model first, then beside it."""
    return _S([f"Give real shapes: {shapes}.", f"Put each shape on top of the {name} picture: {order}.", "Lift them off. Build the same picture next to it."],
              ["Point to one shape in the picture. Find the same shape in the copy.", "Same shape, same place, same turn? Check it off."],
              say, S(shapes=[s for s in ("rectangle", "square", "circle", "triangle", "trapezoid") if s in shapes]))


_add26(L, {
    "prereq": [
        _S(["Hold a real circle, square and triangle.", "Run a finger around each edge. The circle has no corners."], ["Trace each shape in the picture.", "Circle the round one."],
           "“A circle is round. It has no corners.”", S(shapes=["square", "triangle", "circle"])),
        _S(["Stack 3 real tiles: a triangle, a square, a circle, from the top.", "Point to the square. Look up: the triangle."], ["Put a finger on the square.", "Move it up: the triangle is above. Circle it."],
           "“Above means higher. The triangle is above the square.”", S(shapes=["triangle", "square", "circle"]) + [{"k": "position", "obj": "teddy"}]),
    ],
    "ido": [
        _S(["Give real shapes: a rectangle, a circle, triangles, thin rectangles.", "Hold each shape on the dog picture. Name it: body, head, ears, tail, legs."],
           ["Color each shape in the dog a different color.", "Say: “I can see a circle. It is the head.”"],
           "“The dog is made of shapes: a rectangle body, a circle head, triangle ears.”", S(shapes=["rectangle", "circle", "triangle"])),
        _copy("dog", "a rectangle, a circle, triangles, thin rectangles", "the body, then the head, legs, ears, tail",
              "“Same shape, same place, same turn. I made a dog using a rectangle, a circle and triangles.”"),
    ],
    "wedo": [
        _S(["Give a real circle, 6 triangles and a long thin rectangle.", "Put each one on the flower picture and name it.", "Count the triangles together: 6."],
           ["Put a dot on each triangle in the picture and count: 6.", "Point to the circle in the middle and the stem."],
           "“I can see 6 triangles around the circle.”", S(shapes=["circle", "triangle", "rectangle"])),
        _copy("flower", "a circle, 6 triangles, a long rectangle", "the circle first, then the triangles, then the stem",
              "“Put each shape on its outline. Turn it to fit.”"),
        _S(["Give a real triangle, the red bottom shape and a mast.", "Put the bottom first, then the mast.", "Turn the triangle until it matches. Put it above the red shape."],
           ["Point to the triangle in the model.", "Draw an arrow to where it goes in the copy: above the red shape, next to the mast."],
           "“The triangle goes above the red shape. I turned it to match.”", S(shapes=["triangle", "trapezoid", "rectangle"])),
        _S(["Build the rocket with real shapes, top triangle point up.", "Build it again with the top triangle point down.", "Put both next to the model. Which is the same?"],
           ["Circle the top triangle in both pictures.", "Point up or point down? Not the same: turn it."],
           "“It is not the same. The triangle is turned. I turned it to match.”", S(shapes=["triangle", {"name": "triangle", "rotate": 180}, "rectangle"])),
    ],
    "youdo": [
        _S(["Build the model house with real shapes: a square, a triangle roof, a circle window.", "Put it next to each copy.", "Look for the missing or wrong shape."],
           ["Check off each shape in a copy that matches the model.", "The copy with 3 tick marks is the same: the round window."],
           "“Same shapes in the same places. This copy has a circle window, like the model.”", S(shapes=["square", "triangle", "circle"])),
        _S(["Give the real boat shapes in red, brown and yellow.", "Put each one on the outline copy, matching the model."],
           ["Point to a shape in the model. Say its color.", "Color the same shape in the copy that color: red, brown, yellow."],
           "“The bottom is red, the mast is brown, the sail is yellow, like the model.”", S(shapes=["trapezoid", "rectangle", "triangle"])),
        _S(["Build the model rocket with real shapes.", "Put it next to each copy.", "Is a shape missing? Is a shape turned?"],
           ["Circle the top triangle in each copy.", "Point up and all shapes there: the middle rocket."],
           "“The middle rocket is the same. One has the triangle turned. One has a shape missing.”", S(shapes=["triangle", "rectangle", "circle"])),
        _S(["Build the dog with real shapes, but leave out the head.", "Find the shape that is missing: a circle.", "Put it in place: at the top, next to the body."],
           ["Point to each part of the model and the copy.", "The circle head is missing. Draw a circle there."],
           "“The head is missing. It is a circle, next to the body at the top.”", S(shapes=["circle", "rectangle", "triangle"])),
    ],
    "exit": [_S(["Put a real square on the table.", "Put a triangle on top of the square: the roof.", "Put a circle on the square: the window."],
                ["Point to each shape in the model.", "Draw the triangle on top and the circle window."],
                "“I can see a triangle on top of the square. I made a house using a square, a triangle and a circle.”", S(shapes=["square", "triangle", "circle"]))],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the stars.", steps=["Touch each star.", "Say one number for each star.", "The last number is 6."],
          point="One touch, one number. The last number tells how many.", ell="Frame: “There are 6 stars.”", tier2="Put a counter on each star.",
          watch="Counting a star twice. Response: “Put a counter on each star so we count it once.”", tools=[{"k": "objects", "kind": "star", "n": 6}],
          support=_S(["Put a counter on each star.", "Move each counter into a line and count: 1 to 6."], ["Count the top row: 3. Count on along the bottom row: 4, 5, 6."],
                     "“The last number tells how many: 6.”", [{"k": "objects", "kind": "star", "n": 6}, {"k": "tenframe", "count": 6}])),
    _gd26(intro="In this box we count 4 ducks and 1 more.", steps=["Count the ducks: 4.", "1 more duck comes.", "Count on: 5."],
          point="When 1 more comes, we count on 1: 4, then 5.", ell="Frame: “4 and 1 more is 5.”", tier2="Act it out with 5 children.",
          watch="Saying 4. Response: “1 more came. Count it too.”", tools=[{"k": "partwhole", "whole": 5, "parts": [4, 1]}, {"k": "tenframe", "count": 5}],
          support=_S(["Put 4 toy ducks on the table.", "1 more duck comes. Count on: 5."], ["Point to the 4 ducks, then the 1 duck.", "Count on: 5."],
                     "“4 and 1 more is 5.”", [{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 1, "to": 6, "marker": 4, "hide": [5]}])),
    _gd26(intro="In this box we find the missing number.", steps=["Count along: 18, 19.", "Say the next number: 20.", "Then 21, 22."],
          point="Numbers go in order. After 19 comes 20, then 21 and 22.", ell="Frame: “20 comes after 19.”", tier2="Step along a floor number track.",
          watch="Saying 10 after 19. Response: “After 19 comes 20. Count it with me.”", tools=[{"k": "numbertrack", "from": 18, "to": 22, "hide": [20]}],
          support=_S(["Lay number cards 18 to 22 with 20 face down.", "Count along. Turn over 20."], ["Point to each box on the track: 18, 19, the gap, 21, 22.", "The gap is 20."],
                     "“20 comes after 19 and before 21.”", [{"k": "numbertrack", "from": 18, "to": 22, "hide": [20]}, {"k": "numcards", "from": 18, "to": 22, "hide": [20]}])),
    _gd26(intro="In this box we find the lighter one.", steps=["Look at the balance.", "Find the side that is up.", "Circle the feather."],
          point="The lighter side goes up. The heavier side goes down.", ell="Frame: “The feather is lighter.”", tier2="Hold a feather and a teddy, one in each hand.",
          watch="Circling the side that is down. Response: “Down is heavier. Which side is up?”", tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}],
          support=_S(["Hold a teddy in one hand and a feather in the other.", "Which hand goes up? The feather: lighter."], ["Point to the high pan of the balance.", "Circle what is in it: the feather."],
                     "“The lighter one goes up.”", [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_S = lambda *s: b.S2(*s)
set_best(L, {
    "warm": [
        [b.CM(6, "star", "array"), b.OB("star", 6), b.TF(6)],
        [b.SM("pond", "duck", 4, 1, "join"), b.FV(4, 1), b.PW(5, [4, 1])],
        [b.NT(18, 22, hide=[20]), b.NC(18, 22, hide=[20]), b.RK(20)],
        [b.BAL(["teddy"], ["leaf"]), b.BAL(["leaf"], ["cube"])],
    ],
    "prereq": [
        [_S("square", "triangle", "circle"), b.HUNT(["clock", "door", "pizza slice"], ["circle"], mode="2d", ask="circle"), b.PB(["square", "triangle"])],
        [b.SP([{"name": "triangle", "x": 0, "y": 0}, {"name": "square", "x": 0, "y": 1}, {"name": "circle", "x": 0, "y": 2}], mode="describe"), _S("triangle", "square", "circle"), b.PS("table", [["triangle", "above", "square"]], ask="above")],
    ],
    "ido": [
        [b.SP("dog", mode="describe"), _S("rectangle", "circle", "triangle"), b.PB(["square", "triangle"])],
        [b.SP("dog", mode="copy"), b.PB(["square", "triangle", "trapezoid"]), _S("rectangle", "circle", "triangle")],
    ],
    "wedo": [
        [b.SP("flower", mode="describe"), _S("circle", "triangle", "rectangle"), b.CM(6, "counter", "ring")],
        [b.SP("flower", mode="outline"), b.PB(["hexagon", "triangle", "triangle", "triangle", "triangle", "triangle", "triangle"]), _S("circle", "triangle")],
        [b.SP("boat", mode="copy"), b.PB(["trapezoid", "triangle"]), _S("triangle", "trapezoid", "rectangle")],
        [b.SP("rocket", mode="spot", diff={"shape": "triangle", "kind": "turned"}), _S("triangle", {"name": "triangle", "rotate": 180}, "rectangle"), b.PB(["triangle"])],
    ],
    "youdo": [
        [b.SP("house", mode="spot", diff={"shape": "circle", "kind": "swapped"}), _S("square", "triangle", "circle")],
        [b.SP("boat", mode="outline", colors=True), _S("trapezoid", "triangle", "rectangle")],
        [b.SP("rocket", mode="spot", diff={"shape": "triangle", "kind": "turned"}), _S("triangle", "rectangle", "circle")],
        [b.SP("dog", mode="missing", diff={"shape": "circle", "kind": "missing"}), _S("circle", "rectangle", "triangle")],
    ],
    "exit": [
        [b.SP("house", mode="missing", diff={"shape": "triangle", "kind": "missing"}), _S("square", "triangle", "circle"), b.PB(["square", "triangle"])],
    ],
})
set_support_tools(L, {
    "warm": [(b.CM(6, "star", "array"), b.TF(6)), (b.SM("pond", "duck", 4, 1, "join"), b.FV(4, 1)), (b.NC(18, 22, hide=[20]), b.NT(18, 22, hide=[20])),
             (b.BAL(["teddy"], ["leaf"]), b.BAL(["teddy"], ["leaf"]))],
    "prereq": [(b.PB(["square", "triangle"]), _S("square", "triangle", "circle")), (b.SP([{"name": "triangle", "x": 0, "y": 0}, {"name": "square", "x": 0, "y": 1}, {"name": "circle", "x": 0, "y": 2}], mode="describe"), _S("triangle", "square", "circle"))],
    "ido": [(b.SP("dog", mode="outline"), _S("rectangle", "circle", "triangle")), (b.SP("dog", mode="outline"), b.SP("dog", mode="spot"))],
    "wedo": [(b.SP("flower", mode="outline"), _S("circle", "triangle", "rectangle")), (b.SP("flower", mode="outline"), b.SP("flower", mode="spot")),
             (b.SP("boat", mode="copy"), _S("triangle", "trapezoid", "rectangle")), (b.SP("rocket", mode="spot", diff={"shape": "triangle", "kind": "turned"}), _S("triangle", {"name": "triangle", "rotate": 180}, "rectangle"))],
    "youdo": [(b.SP("house", mode="copy"), _S("square", "triangle", "circle")), (b.SP("boat", mode="outline", colors=True), _S("trapezoid", "rectangle", "triangle")),
              (b.SP("rocket", mode="copy"), _S("triangle", "rectangle", "circle")), (b.SP("dog", mode="missing"), _S("circle", "rectangle", "triangle"))],
    "exit": [(b.PB(["square", "triangle"]), _S("square", "triangle", "circle"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'star', 'layout': 'array'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 ducks', tool={'k': 'tenframe', 'count': 4, 'count2': 1, 'five': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 18, 'to': 22, 'hide': [20]}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the feather (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the circle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle']}),
        dict(mode='point', prompt='Point to the shape above the square.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the red triangle (at the top)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle']}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to a rectangle (body), a circle (head), triangles (ears and tail), thin rectangles (legs)', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'circle', 'triangle']}),
        dict(mode='build', prompt='Copy the dog.', correct_when='Builds it: the same dog made with real shapes: each shape in the same place, turned the same way', tool={'k': 'patternblocks', 'pieces': ['square', 'triangle', 'trapezoid']}),
    ],
    "wedo": [
        dict(mode='say', prompt='What shapes can you see in the flower?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): a circle in the middle, 6 triangles around it, a long thin rectangle (the stem)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'rectangle']}),
        dict(mode='build', prompt='Copy the flower on top of the outline.', correct_when='Builds it: each shape placed on its outline: the circle first, then the triangles, then the stem', tool={'k': 'patternblocks', 'pieces': ['hexagon', 'triangle', 'triangle', 'triangle', 'triangle', 'triangle', 'triangle']}),
        dict(mode='build', prompt='Copy the boat.', correct_when='Builds it: the triangle goes above the red shape; its straight, upright side is next to the mast', tool={'k': 'patternblocks', 'pieces': ['trapezoid', 'triangle']}),
        dict(mode='say', prompt='What is different?', frame='It is ___.', correct_when='Says it (or points while the adult says it): not the same: the top triangle is turned the wrong way (point down)', tool={'k': 'shapes2d', 'shapes': ['triangle', {'name': 'triangle', 'rotate': 180}, 'rectangle']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the copy that is the same.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the house on the right (round window)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle']}),
        dict(mode='build', prompt='Use shape blocks to show the shapes to match.', correct_when='Builds it: the copy colored to match: red bottom, brown mast, yellow sail', tool={'k': 'shapes2d', 'shapes': ['trapezoid', 'triangle', 'rectangle']}),
        dict(mode='point', prompt='Point to the copy that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle rocket', tool={'k': 'shapes2d', 'shapes': ['triangle', 'rectangle', 'circle']}),
        dict(mode='build', prompt='Use shape blocks to show the missing shape.', correct_when='Builds it: a circle drawn for the head, at the top next to the body', tool={'k': 'shapes2d', 'shapes': ['circle', 'rectangle', 'triangle']}),
    ],
    "exit": [
        dict(mode='build', prompt='Copy the house.', correct_when='Builds it: a triangle roof on top of the square and a circle window; the child says “I can see a ...', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle']}),
    ],
})
