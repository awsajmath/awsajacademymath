"""Kindergarten · Describe position - left and right.
Sources: WRM Y1 Summer Block 3 (Position and direction) Step 2 teaching slides, worksheet and its Guide D teaching guide.
Left and right name the two sides as WE look at the page (the L made by the left hand). Describe where a shape is
(“The triangle is to the left of the circle.”) and move a shape a number of squares to the left or right on a track
(count from the next square, not the square it starts in). Year build yb40 (24 Nov)."""
import svg
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, choices, track, row,
                        teen_v, shape, svgw, car, T)

LR = pick("left", "right")


def one(kind, s=120):
    return nc(svgw(s + 10, s + 10, shape(kind, 5 + s / 2, 5 + s / 2, s)))


def cars_row(n=4, s=80):
    b = "".join(car(10 + s * 0.55 + i * (s + 26), s * 0.8, s=s, face="right", col=c) for i, c in
                zip(range(n), ["#d62828", "#2f6fd1", "#3f9b3a", "#f2c300"]))
    return nc(svgw(20 + n * (s + 26), s * 0.9, b))


WARM4 = [
    calc("2 + 2 =", "4", "Addition", "fluency"),
    Wm(wq("Count the corners.", one("triangle"), "{B}"), "3", "How many corners does a triangle have?", "Shape", "last term"),
    Wm(wq("Write the number.", teen_v(15, cell=40), "{B}"), "15", "1 full ten and 5 ones. Write the number.", "Place value", "last week"),
    calc("8 − 2 =", "6", "Subtraction", "last month"),
]

L = dict(
    id="K_Describe_position_left_and_right", warm_h=30, check_h=48,
    tools=["gridmap", "numbertrack", "position", "shapes2d", "counters"],
    grade="Kindergarten",
    title="Describe position - left and right",
    ican="I can say if a shape is to the left or to the right. I can move a shape left or right.",
    ccss="K.G.A.1",
    wrm="WRM Year 1 · Summer Block 3 · Step 2",
    prereq=[
        dict(q=wq("Circle the square.", row(["triangle", "square", "circle"], s=70, gap=24)), a="the square", slide="Which shape is the square?"),
        dict(q=wq("Count the squares.", track(5, cell=54), "{B}"), a="5", slide="How many squares are on the track?"),
        dict(q=wq("Count the cars.", cars_row(4, s=60), "{B}"), a="4", slide="How many cars?"),
    ],
    intro=dict(
        vocab=[("to the left", "this side ←"), ("to the right", "that side →"), ("move", "go to a new square")],
        svg=track(6, [(1, "circle"), (4, "square")], lr=True),
        rule="Look at the page. Left is this side ←. Right is that side →. Count each square you move.",
        stem="The ___ is to the left of the ___.",
    ),
    ido=[
        dict(prompt="The triangle is to the ___ of the circle. Circle the word.", svg=track(5, [(1, "triangle"), (3, "circle")], lr=True),
             work=fr(LR), a="left", notes="We look at the page. The triangle is on this side ← of the circle: left."),
        dict(prompt="Move the star 3 squares to the right. Draw it.", svg=track(6, [(1, "star")], lr=True, write=True),
             a="a star in the 5th square", notes="Start on the star. Count the next squares: 1, 2, 3. Draw the star there."),
    ],
    wedo=[
        dict(prompt="The heart is to the ___ of the square. Circle the word.", svg=track(5, [(0, "square"), (3, "heart")], lr=True),
             work=fr(LR), a="right", notes="The heart is on the right side → of the square."),
        dict(prompt="Draw a circle to the left of the triangle.", svg=track(5, [(3, "triangle")], lr=True, write=True),
             a="a circle in a square to the left of the triangle", notes="Left is this side ←. Draw it in the square next to the triangle."),
        dict(prompt="Move the square 2 squares to the left. Draw it.", svg=track(6, [(4, "square")], lr=True, write=True),
             a="a square in the 3rd square", notes="Count to the left: 1, 2. Do not count the square it starts in."),
        dict(prompt="“The triangle is to the right of the circle.” Circle True or False.",
             svg=track(4, [(0, "circle"), (2, "triangle")], lr=True), work=TF, a="True",
             notes="The triangle is on the right side of the circle. True."),
    ],
    youdo=[
        dict(stars=1, prompt="The star is to the ___ of the circle. Circle the word.", svg=track(4, [(0, "star"), (2, "circle")], lr=True),
             work=fr(LR), a="left"),
        dict(stars=1, prompt="The square is to the ___ of the heart. Circle the word.", svg=track(4, [(1, "heart"), (3, "square")], lr=True),
             work=fr(LR), a="right"),
        dict(stars=1, prompt="Draw a square to the right of the star.", svg=track(5, [(1, "star")], lr=True, write=True),
             a="a square in a square to the right of the star"),
        dict(stars=2, prompt="Move the circle 4 squares to the right. Draw it.", svg=track(6, [(0, "circle")], lr=True, write=True),
             a="a circle in the 5th square"),
        dict(stars=2, prompt="Move the triangle 3 squares to the left. Draw it.", svg=track(6, [(5, "triangle")], lr=True, write=True),
             a="a triangle in the 3rd square"),
        dict(stars=2, prompt="The heart moves to the dot. How many squares does it move to the right?",
             svg=track(6, [(1, "heart")], lr=True, marks=[4]), work=fr("{B} squares"), a="3"),
        dict(stars=3, prompt="Move the star 3 squares to the right. Then move it 1 square to the left. Draw where it stops.",
             svg=track(6, [(0, "star")], lr=True, write=True), a="a star in the 3rd square (2 squares to the right of the start)"),
        dict(stars=3, prompt="Circle all the shapes to the right of the heart.",
             svg=track(6, [(0, "circle"), (1, "square"), (2, "heart"), (3, "star"), (5, "triangle")], lr=True), a="the star and the triangle"),
    ],
    exit=[
        dict(wide=True, prompt="The circle is to the ___ of the square. Circle the word.", svg=track(4, [(0, "circle"), (1, "square")], lr=True),
             work=fr(LR), a="left"),
        dict(wide=True, prompt="Move the triangle 2 squares to the right. Draw it.", svg=track(6, [(1, "triangle")], lr=True, write=True),
             a="a triangle in the 4th square"),
    ],
)
L["student_intro"] = "In this lesson we will use the words left and right. We will move shapes to the left and to the right."
finish_warm(L, WARM4, "Use 2 and 2 cubes; trace the triangle and count the corners; point to the full ten frame first; take 2 cubes from 8.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 3 · Step 2 · Describe position - left and right"
L["guide_url"] = "https://drive.google.com/file/d/1rtiDcKeUWgA8g0QPH-IEtVyOAw4aT8bj/view"
L["guide"] = guide(
    one="Left and right name the two sides as we look at the page: “The ___ is to the left of the ___.” “The ___ moves ___ squares to the right.”",
    dnm="we always use OUR left and right as we look at the page. Count from the next square, not the square the shape starts in.",
    model="Own hands first (the L shape on the left hand), then a track labeled “← left” and “right →”.",
    avoid="Describing from the shape's view, or turning the page (the sides flip). Above, below, forwards, backwards (later steps).",
    strands=["addition (fluency)", "shape (last term)", "place value (last week)", "subtraction (last month)"],
    checks=["The square: circled.", "5 squares.", "4 cars."],
    gate="if a child cannot show their own left and right hand, stay with the body (raise hands, stamp feet) before shapes.",
    vocab=[("to the left", "this side ←"), ("to the right", "that side →"), ("move", "go to a new square")],
    words=["“Show me your left hand. Now your right.”", "“Which side is the ___ on: left or right?”",
           "“Count the squares with me: 1, 2. Which way?”"],
    routine="Point to the side, say the side, move it, draw it.",
    route=["Fix left and right on the body: hands, then feet.", "Agree: left and right on the page are the same as ours.",
           "Say where one shape is with the stem.", "Draw a shape to the left or right of another.",
           "Move a shape on a track: count the squares as you move."],
    ido_watch=["<b>Swaps left and right:</b> “Make an L with your left hand. Which side is the L?”",
               "<b>Counts the start square:</b> “Start on the next square: that is 1.”"],
    talk="Partner A says “The ___ is to the left of the ___.” Partner B points to check. Swap.",
    wedo_watch=["<b>Draws the circle on the right:</b> “Show me your left hand. Draw on that side.”",
                "<b>Moves the wrong way:</b> “Left is this way ←. Count as you go.”"],
    stuck="Give the forced choice “left or right?” and count the squares aloud together, then ask them to say the sentence.",
    indep="Check every student's first ★ problem within 2 minutes. Keep “left” and “right” cards on the desk edges.",
    skip="Protect: say left or right, draw to the left or right, one move on a track. Leave the 2-move and ★★★ problems until that is secure.",
    exits=["left: uses the stem with the correct side.", "4th square: counts the squares and moves the right way."],
    show="“The triangle is to the right of the circle.” True or false? How do you know? (Use a picture where it is true.)",
    stems="“The ___ is to the left of the ___.” “The ___ is to the right of the ___.” “The ___ moves ___ squares to the right.”",
    support="“left” and “right” cards on the desks, shape tiles and a 6-square track.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: to the left, to the right, move.",
                      point="Left and right are the two sides as we look at the page. A shape is to the left or to the right of another shape.",
                      ell="Hold up the left hand in an L: “left.” The other hand: “right.” Students copy and say it.",
                      student="“The circle is to the left of the square.” Rehearse: choral, partner, on your own.",
                      tier2="Put a sticker on each student's left hand. Point with that hand for “left”.")

NT = lambda a, b, m=None: dict({"k": "numbertrack", "from": a, "to": b}, **({"marker": m} if m else {}))
POS = {"k": "position", "obj": "ball"}


def LR(n, items, move=None, goal=None):
    """the grid map as this problem's track: n squares in a row (0 = the left end), the shapes on it, and the shape to move
    (square, shape) with the left and right buttons."""
    d = {"k": "gridmap", "cols": n, "rows": 1, "mode": "arrows", "items": [[i, 0, k] for i, k in items]}
    d.update({"char": move[1], "start": [move[0], 0]} if move else {"char": "none"})
    if goal is not None: d["goal"] = [goal, 0]
    return d
attach(L, {
    "prereq": [
        N("In this problem we find the square.", "A square has 4 sides the same length.", ["Look at each shape.", "Find 4 sides.", "Circle the square."],
          "Point and say: “square.”", "Trace each shape with a finger.", "Circling the circle. Response: “Count the sides.”",
          stuck="Gate: if shape names are not secure, match shape tiles to the picture first.", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}]),
        N("In this problem we count squares on a track.", "We count each square once.", ["Touch each square.", "Count to 5.", "Write 5."],
          "Frame: “There are 5 squares.”", "Put a cube in each square.", "Writing 4 (misses one). Response: “Touch each one.”", tools=[NT(1, 5)]),
        N("In this problem we count the cars.", "We count each car once.", ["Touch each car.", "Count: 4.", "Write 4."],
          "Frame: “There are 4 cars.”", "Cross each car off as you count.", "Writing 5. Response: “Touch each one once.”",
          tools=[{"k": "counters", "n": 4}]),
    ],
    "ido": [
        N("In this problem we say where the triangle is.", "We look at the page. The triangle is on the left side of the circle.",
          ["Find the circle.", "Look at the triangle: this side ←.", "Circle left."], "Frame: “The triangle is to the left of the circle.”",
          "Hold up the left hand in an L beside the page.", "Circling right. Response: “Make your L. Which side is it on?”",
          say="“Which side is the triangle on: left or right?”", student="“The triangle is to the left of the circle.”", tools=[LR(5, [(1, "triangle"), (3, "circle")])]),
        N("In this problem we move the star 3 squares to the right.", "We count the squares we move into, not the start square.",
          ["Put a finger on the star.", "Move right →: 1, 2, 3.", "Draw the star."], "Frame: “The star moves 3 squares to the right.”",
          "Jump a counter along a real track.", "Counting the start square (lands 1 short). Response: “The next square is 1.”",
          tools=[LR(6, [], (1, "star"))]),
    ],
    "wedo": [
        N("In this problem we say where the heart is.", "The heart is on the right side of the square.",
          ["Find the square.", "Look at the heart: that side →.", "Circle right."], "Partner talk: “The heart is to the right of the square.”",
          "Point with the right hand.", "Circling left. Response: “Which hand points to it?”", tools=[LR(5, [(0, "square"), (3, "heart")])]),
        N("In this problem we draw to the left.", "Left is this side ←. The circle goes in a square on that side.",
          ["Find the triangle.", "Look to the left ←.", "Draw a circle in the next square."], "Frame: “The circle is to the left of the triangle.”",
          "Put a circle tile there first.", "Drawing on the right. Response: “Show me your left hand.”", tools=[LR(5, [(3, "triangle")], (0, "circle"))]),
        N("In this problem we move the square 2 squares to the left.", "Count the squares we move into: 1, 2.",
          ["Finger on the square.", "Move left ←: 1, 2.", "Draw the square."], "Frame: “The square moves 2 squares to the left.”",
          "Jump a counter on a real track.", "Moving right. Response: “Left is this way ←.”", tools=[LR(6, [], (4, "square"))]),
        N("In this problem we check a sentence.", "The triangle is on the right side of the circle, so it is true.",
          ["Find the circle.", "Where is the triangle? Right.", "Circle True."], "Frame: “True. The triangle is to the right.”",
          "Point with the right hand.", "Circling False. Response: “Point to the triangle. Which hand?”", tools=[LR(4, [(0, "circle"), (2, "triangle")])]),
    ],
    "youdo": [
        N("In this problem we say where the star is.", "The star is on the left side of the circle.", ["Find the circle.", "Look at the star.", "Circle left."],
          "Frame: “The star is to the left of the circle.”", "Make the L with the left hand.", "Circling right. Response: “Make your L.”",
          tell="“Find the circle first. Then look at the star.”", tools=[LR(4, [(0, "star"), (2, "circle")])]),
        N("In this problem we say where the square is.", "The square is on the right side of the heart.", ["Find the heart.", "Look at the square.", "Circle right."],
          "Frame: “The square is to the right of the heart.”", "Point with the right hand.", "Circling left. Response: “Which hand points to it?”",
          tell="“Find the heart first.”", tools=[LR(4, [(1, "heart"), (3, "square")])]),
        N("In this problem we draw to the right.", "Right is that side →. Draw the square next to the star on that side.",
          ["Find the star.", "Look to the right →.", "Draw a square."], "Frame: “The square is to the right of the star.”",
          "Put a square tile there first.", "Drawing on the left. Response: “Right is this way →.”", tell="“Right is this way →.”", tools=[LR(5, [(1, "star")], (0, "square"))]),
        N("In this problem we move the circle 4 squares to the right.", "Count the squares we move into: 1, 2, 3, 4.",
          ["Finger on the circle.", "Move right →: 1, 2, 3, 4.", "Draw the circle."], "Frame: “The circle moves 4 squares to the right.”",
          "Jump a counter on a real track.", "Counting the start square. Response: “The next square is 1.”",
          tell="“Do not count the square it starts in.”", tools=[LR(6, [], (0, "circle"))]),
        N("In this problem we move the triangle 3 squares to the left.", "Count the squares we move into: 1, 2, 3.",
          ["Finger on the triangle.", "Move left ←: 1, 2, 3.", "Draw the triangle."], "Frame: “The triangle moves 3 squares to the left.”",
          "Jump a counter on a real track.", "Moving right. Response: “Left is this way ←.”", tell="“Left is this way ←.”", tools=[LR(6, [], (5, "triangle"))]),
        N("In this problem we count how far the heart moves.", "From the heart to the dot is 3 squares to the right.",
          ["Finger on the heart.", "Jump to the dot: 1, 2, 3.", "Write 3."], "Frame: “The heart moves 3 squares to the right.”",
          "Jump a counter.", "Writing 4 (counts the start). Response: “The next square is 1.”", tell="“Count the jumps.”", tools=[LR(6, [], (1, "heart"), goal=4)]),
        N("In this problem we make 2 moves.", "3 to the right, then 1 back to the left: it stops 2 squares to the right of the start.",
          ["Move right →: 1, 2, 3.", "Move left ←: 1.", "Draw the star."], "Frame: “The star stops 2 squares to the right.”",
          "Jump a counter: do one move at a time.", "Drawing after the first move only. Response: “Now move 1 to the left.”",
          tell="“Do the first move. Then do the second move.”", reveals="Two moves on a track. Skip if overloaded.", tools=[LR(6, [], (0, "star"))]),
        N("In this problem we find all the shapes to the right.", "The star and the triangle are on the right side of the heart.",
          ["Find the heart.", "Look to the right →.", "Circle the star and the triangle."], "Frame: “The star and the triangle are to the right.”",
          "Cover the left side with a hand.", "Circling only the star. Response: “Look all the way to the end.”",
          tell="“There can be more than 1 shape.”", reveals="Uses right for a whole side. Skip if overloaded.", tools=[LR(6, [(0, "circle"), (1, "square"), (2, "heart"), (3, "star"), (5, "triangle")])]),
    ],
    "exit": [
        N("In this problem we say where the circle is.", "The circle is on the left side of the square.", ["Find the square.", "Circle left."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling right. Note it.", reveals="Uses the stem with the correct side."),
        N("In this problem we move the triangle.", "2 squares to the right: the 4th square.", ["Move right →: 1, 2.", "Draw it."],
          "Read the question aloud.", "Read aloud.", "Lands 1 short (counts the start). Note it.", reveals="Counts squares and moves the right way."),
    ],
})

# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    """one support card; ptools (optional) replaces the problem's own tools with pre-loaded ones."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            c = dict(c)
            if "_ptools" in c: kw["tools"] = c.pop("_ptools")
            kw["support"] = c
            p["guide"] = gd(**kw)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


HANDS = "Hold up both hands, backs to you. The thumb and finger that make an L is the left hand."
WH = lambda a, b: [f"Lay shape tiles on a paper track: the {a} and the {b}, as in the picture.", HANDS, f"Put the left hand on the table on the left. Which hand is next to the {a}?"]


def MV(start, n, way):
    arrow = "→" if way == "right" else "←"
    return ([f"Put a counter on the shape's square on a paper track.", f"Jump it {n} squares to the {way} {arrow}, saying 1, 2 ... {n}.", "Put the shape tile where it stops."],
            [f"Draw {n} jumps {arrow} from the shape, one jump over each square.", "Number the jumps 1 to " + str(n) + ".", "Draw the shape in the last square."])


add_support(L, {
    "prereq": [
        S(["Hold a triangle, square and circle tile.", "Count the sides of each.", "Hold up the one with 4 equal sides."], ["Draw the 3 shapes.", "Dot each corner.", "4 dots and equal sides: the square."],
          "“A square has 4 sides the same length.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["sides"]}]),
        S(["Put a cube in each square of a 5-square paper track.", "Count the cubes: 5."], ["Draw the track.", "Write 1 to 5 in the squares."],
          "“Each square gets one number.”", [NT(1, 5)]),
        S(["Line up 4 toy cars.", "Touch each car once and count: 4."], ["Draw 4 dots, one for each car.", "Count the dots: 4."],
          "“The last number tells how many.”", [{"k": "counters", "n": 4, "rows": 4}]),
    ],
    "ido": [
        S(WH("triangle", "circle"), ["Draw the track with an arrow ← under the left end.", "Point from the circle toward the triangle.", "The arrow points ←: left."],
          "“The triangle is on the left side of the circle.”", [LR(5, [(1, "triangle"), (3, "circle")]), {"k": "position", "obj": "ball"}]),
        S(*MV(1, 3, "right"), "“We count the squares we move into: the next square is 1.”", [LR(6, [], (1, "star"), goal=4), NT(1, 6, 2)]),
    ],
    "wedo": [
        S(WH("heart", "square"), ["Draw an arrow from the square to the heart.", "It points →: right."], "“The heart is to the right of the square.”",
          [LR(5, [(0, "square"), (3, "heart")])]),
        S(["Put a triangle tile on a paper track.", HANDS, "Put a circle tile on the left hand's side of the triangle."], ["Draw the arrow ← from the triangle.", "Draw the circle in a square that way."],
          "“Left is this side ←, the side of our left hand.”", [LR(5, [(3, "triangle")], (0, "circle"))]),
        S(*MV(4, 2, "left"), "“Count the squares we move into: 1, 2.”", [LR(6, [], (4, "square"), goal=2), NT(1, 6, 5)]),
        S(WH("triangle", "circle"), ["Draw an arrow from the circle to the triangle.", "It points →: the triangle is to the right. True."],
          "“The triangle is on the right side of the circle, so it is true.”", [LR(4, [(0, "circle"), (2, "triangle")])]),
    ],
    "youdo": [
        S(WH("star", "circle"), ["Draw an arrow from the circle to the star.", "It points ←: left."], "“The star is to the left of the circle.”", [LR(4, [(0, "star"), (2, "circle")])]),
        S(WH("square", "heart"), ["Draw an arrow from the heart to the square.", "It points →: right."], "“The square is to the right of the heart.”", [LR(4, [(1, "heart"), (3, "square")])]),
        S(["Put a star tile on a paper track.", "Point with the right hand: that side →.", "Put a square tile on that side."], ["Draw the arrow → from the star.", "Draw the square in a square that way."],
          "“Right is the side of our right hand.”", [LR(5, [(1, "star")], (0, "square"))]),
        S(*MV(0, 4, "right"), "“4 jumps to the right: the circle is in the 5th square.”", [LR(6, [], (0, "circle"), goal=4), NT(1, 6, 1)]),
        S(*MV(5, 3, "left"), "“3 jumps to the left: the triangle is in the 3rd square.”", [LR(6, [], (5, "triangle"), goal=2), NT(1, 6, 6)]),
        S(["Put a counter on the heart's square.", "Jump it to the dot, counting each hop: 1, 2, 3.", "3 jumps."], ["Draw a jump over each square from the heart to the dot.", "Count the hops: 3."],
          "“We count the jumps, not the start square.”", [LR(6, [], (1, "heart"), goal=4)]),
        S(["Put a counter on the star's square.", "Jump 3 to the right →, then 1 to the left ←.", "Put the star tile where it stops: the 3rd square."],
          ["Draw 3 jumps → in one color.", "Draw 1 jump ← in another color.", "Draw the star where the last jump ends."],
          "“Do one move, then the next move.”", [LR(6, [], (0, "star"), goal=2)]),
        S(["Put a hand flat on the heart.", "Cover the left side with the other hand.", "The shapes you can see on the right: star and triangle."],
          ["Draw a line through the heart.", "Shade the right side →.", "Circle every shape in the shaded side."], "“To the right means the whole side, not only the next one.”",
          [LR(6, [(0, "circle"), (1, "square"), (2, "heart"), (3, "star"), (5, "triangle")])]),
    ],
    "exit": [
        S(WH("circle", "square") + ["(Reteach after the exit ticket.)"], ["Draw an arrow from the square to the circle: ←, left."],
          "“The circle is to the left of the square.”", [LR(4, [(0, "circle"), (1, "square")])], ptools=[LR(4, [(0, "circle"), (1, "square")])]),
        S(MV(1, 2, "right")[0] + ["(Reteach after the exit ticket.)"], MV(1, 2, "right")[1], "“2 jumps to the right: the 4th square.”",
          [LR(6, [], (1, "triangle"), goal=3)], ptools=[LR(6, [], (1, "triangle"))]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we add 2 and 2.", ["Show 2 fingers on each hand.", "Count them all: 4.", "Write 4."], "Adding puts the two groups together; we count them all.",
       "Frame: “2 and 2 make ___.”", "Use 2 and 2 cubes.", "Writing 22. Response: “Count all the fingers.”", [{"k": "tenframe", "count": 4, "frames": 1}],
       S(["Put 2 red and 2 yellow cubes together.", "Count all: 4."], ["Draw 2 dots and 2 dots.", "Count all: 4."], "“2 and 2 make 4.”", [{"k": "fingers", "n": 4}])),
    WG("In this box we count the corners of a triangle.", ["Touch each corner.", "Count: 1, 2, 3.", "Write 3."], "A triangle has 3 corners where 2 sides meet.",
       "Frame: “A triangle has ___ corners.”", "Trace the triangle with a finger and stop at each corner.", "Writing 4. Response: “Touch each corner once.”",
       [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}],
       S(["Hold a triangle tile.", "Put a counter on each corner: 3."], ["Draw the triangle.", "Dot each corner and count: 3."], "“3 corners.”", [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}])),
    WG("In this box we write the number for 1 full ten and 5.", ["The full frame is 10.", "Count on: 11, 12, 13, 14, 15.", "Write 15."],
       "A full ten frame is one ten, so we start at 10 and count on the 5 ones.", "Frame: “10 and 5 is ___.”", "Real ten frames and counters.",
       "Writing 105 or 51. Response: “10 and 5 more: 15.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}],
       S(["Fill one ten frame. Put 5 in the next.", "Touch the full one: 10. Count on: 11 ... 15."], ["Draw a full frame: write 10.", "Draw 5 dots: count on to 15."],
         "“10 and 5 make 15.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "bundles", "tens": 1, "ones": 5}])),
    WG("In this box we take 2 away from 8.", ["Show 8.", "Take away 2.", "Count what is left: 6.", "Write 6."], "Taking away makes the group smaller; we count what is left.",
       "Frame: “8 take away 2 is ___.”", "Use 8 cubes and push 2 away.", "Writing 10. Response: “Take away makes it smaller.”", [{"k": "tenframe", "count": 8, "frames": 1}],
       S(["Put 8 counters on a ten frame.", "Take 2 off.", "Count what is left: 6."], ["Draw 8 dots.", "Cross out 2.", "Count the dots left: 6."], "“8 take away 2 leaves 6.”",
         [{"k": "tenframe", "count": 8, "frames": 1}, {"k": "fingers", "n": 8}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 4, "frames": 1}, {"k": "dotcards", "n": 4, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 4}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "rekenrek", "beads": 20, "show": 15}, {"k": "cube", "towers": [10, 5]}],
        [{"k": "tenframe", "count": 8, "frames": 1}, {"k": "numberline", "from": 4, "to": 9, "labels": "all", "marks": [8], "jumps": [[8, 6, "-2"]]}, {"k": "dotcards", "n": 8, "layout": "frame"}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "numbertrack", "from": 1, "to": 5}, {"k": "numberline", "from": 1, "to": 5, "labels": "all"}, {"k": "cube", "towers": [1, 2, 3, 4, 5]}],
        [{"k": "counters", "n": 4}, {"k": "countmat", "n": 4, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 4}],
    ],
    "ido": [
        [{"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[1, 0, "triangle"], [3, 0, "circle"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 5}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "star", "start": [1, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"]]}],
    ],
    "wedo": [
        [{"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[0, 0, "square"], [3, 0, "heart"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 5}],
        [{"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[3, 0, "triangle"]], "char": "circle", "start": [0, 0]}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 5}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "square", "start": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 5}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [4], "jumps": [[4, 3, "-1"], [3, 2, "-1"]]}],
        [{"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[0, 0, "circle"], [2, 0, "triangle"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 4}],
    ],
    "youdo": [
        [{"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[0, 0, "star"], [2, 0, "circle"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 4}],
        [{"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[1, 0, "heart"], [3, 0, "square"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 4}],
        [{"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[1, 0, "star"]], "char": "square", "start": [0, 0]}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 5}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "circle", "start": [0, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 1}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [0], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "triangle", "start": [5, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 6}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [5], "jumps": [[5, 4, "-1"], [4, 3, "-1"], [3, 2, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "heart", "start": [1, 0], "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [1], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 0, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "star", "start": [0, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 1}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [0], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [[0, 0, "circle"], [1, 0, "square"], [2, 0, "heart"], [3, 0, "star"], [5, 0, "triangle"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 6}],
    ],
    "exit": [
        [{"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[0, 0, "circle"], [1, 0, "square"]], "char": "none"}, {"k": "position", "obj": "ball"}, {"k": "numbertrack", "from": 1, "to": 4}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "triangle", "start": [1, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 2, "+1"], [2, 3, "+1"]]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 2]}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 10, "layout": "line"}),
        ({"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "fingers", "n": 4}, {"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}),
        ({"k": "cube", "n": 5}, {"k": "numbertrack", "from": 1, "to": 5}),
        ({"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "counters", "n": 4}),
    ],
    "ido": [
        ({"k": "numbertrack", "from": 1, "to": 5}, {"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[1, 0, "triangle"], [3, 0, "circle"]], "char": "none"}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 2}, {"k": "numbertrack", "from": 1, "to": 3}),
    ],
    "wedo": [
        ({"k": "numbertrack", "from": 1, "to": 5}, {"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[0, 0, "square"], [3, 0, "heart"]], "char": "none"}),
        ({"k": "numbertrack", "from": 1, "to": 5}, {"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[3, 0, "triangle"]], "char": "circle", "start": [0, 0]}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 5}, {"k": "numbertrack", "from": 1, "to": 2}),
        ({"k": "numbertrack", "from": 1, "to": 4}, {"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[0, 0, "circle"], [2, 0, "triangle"]], "char": "none"}),
    ],
    "youdo": [
        ({"k": "numbertrack", "from": 1, "to": 4}, {"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[0, 0, "star"], [2, 0, "circle"]], "char": "none"}),
        ({"k": "numbertrack", "from": 1, "to": 4}, {"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[1, 0, "heart"], [3, 0, "square"]], "char": "none"}),
        ({"k": "numbertrack", "from": 1, "to": 5}, {"k": "gridmap", "cols": 5, "rows": 1, "mode": "arrows", "items": [[1, 0, "star"]], "char": "square", "start": [0, 0]}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 1}, {"k": "numbertrack", "from": 1, "to": 4}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 6}, {"k": "numbertrack", "from": 1, "to": 3}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [1], "marker": 2}, {"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "heart", "start": [1, 0], "goal": [4, 0]}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 1}, {"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [], "char": "star", "start": [0, 0]}),
        ({"k": "position", "obj": "ball"}, {"k": "gridmap", "cols": 6, "rows": 1, "mode": "arrows", "items": [[0, 0, "circle"], [1, 0, "square"], [2, 0, "heart"], [3, 0, "star"], [5, 0, "triangle"]], "char": "none"}),
    ],
    "exit": [
        ({"k": "numbertrack", "from": 1, "to": 4}, {"k": "gridmap", "cols": 4, "rows": 1, "mode": "arrows", "items": [[0, 0, "circle"], [1, 0, "square"]], "char": "none"}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}, {"k": "numbertrack", "from": 1, "to": 2}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 4, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many corners with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the square.', correct_when='Points to the square', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many squares with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 1, 'to': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cars with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='left', correct_when='Shows left: left', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'mode': 'arrows', 'items': [[1, 0, 'triangle'], [3, 0, 'circle']], 'char': 'none'}),
        dict(mode='build', prompt='Move a counter 3 squares to the right.', correct_when='Builds it: a star in the 5th square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'star', 'start': [1, 0]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='right', correct_when='Shows right: right', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'mode': 'arrows', 'items': [[0, 0, 'square'], [3, 0, 'heart']], 'char': 'none'}),
        dict(mode='build', prompt='Use counters to show a circle to the left of the triangle.', correct_when='Builds it: a circle in a square to the left of the triangle', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'mode': 'arrows', 'items': [[3, 0, 'triangle']], 'char': 'circle', 'start': [0, 0]}),
        dict(mode='build', prompt='Move a counter 2 squares to the left.', correct_when='Builds it: a square in the 3rd square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'square', 'start': [4, 0]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True', tool={'k': 'gridmap', 'cols': 4, 'rows': 1, 'mode': 'arrows', 'items': [[0, 0, 'circle'], [2, 0, 'triangle']], 'char': 'none'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='left', correct_when='Shows left: left', tool={'k': 'gridmap', 'cols': 4, 'rows': 1, 'mode': 'arrows', 'items': [[0, 0, 'star'], [2, 0, 'circle']], 'char': 'none'}),
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='right', correct_when='Shows right: right', tool={'k': 'gridmap', 'cols': 4, 'rows': 1, 'mode': 'arrows', 'items': [[1, 0, 'heart'], [3, 0, 'square']], 'char': 'none'}),
        dict(mode='build', prompt='Use counters to show a square to the right of the star.', correct_when='Builds it: a square in a square to the right of the star', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'mode': 'arrows', 'items': [[1, 0, 'star']], 'char': 'square', 'start': [0, 0]}),
        dict(mode='build', prompt='Move a counter 4 squares to the right.', correct_when='Builds it: a circle in the 5th square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'circle', 'start': [0, 0]}),
        dict(mode='build', prompt='Move a counter 3 squares to the left.', correct_when='Builds it: a triangle in the 3rd square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'triangle', 'start': [5, 0]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many squares with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'heart', 'start': [1, 0], 'goal': [4, 0]}),
        dict(mode='build', prompt='Use counters to show where it stops.', correct_when='Builds it: a star in the 3rd square (2 squares to the right of the start)', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'star', 'start': [0, 0]}),
        dict(mode='point', prompt='Point to all the shapes to the right of the heart.', correct_when='Points to the star and the triangle', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [[0, 0, 'circle'], [1, 0, 'square'], [2, 0, 'heart'], [3, 0, 'star'], [5, 0, 'triangle']], 'char': 'none'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='left', correct_when='Shows left: left', tool={'k': 'gridmap', 'cols': 4, 'rows': 1, 'mode': 'arrows', 'items': [[0, 0, 'circle'], [1, 0, 'square']], 'char': 'none'}),
        dict(mode='build', prompt='Move a counter 2 squares to the right.', correct_when='Builds it: a triangle in the 4th square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'mode': 'arrows', 'items': [], 'char': 'triangle', 'start': [1, 0]}),
    ],
})
