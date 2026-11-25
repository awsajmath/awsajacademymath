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
          "Hop a counter along a real track.", "Counting the start square (lands 1 short). Response: “The next square is 1.”",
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
          "Hop a counter on a real track.", "Moving right. Response: “Left is this way ←.”", tools=[LR(6, [], (4, "square"))]),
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
          "Hop a counter on a real track.", "Counting the start square. Response: “The next square is 1.”",
          tell="“Do not count the square it starts in.”", tools=[LR(6, [], (0, "circle"))]),
        N("In this problem we move the triangle 3 squares to the left.", "Count the squares we move into: 1, 2, 3.",
          ["Finger on the triangle.", "Move left ←: 1, 2, 3.", "Draw the triangle."], "Frame: “The triangle moves 3 squares to the left.”",
          "Hop a counter on a real track.", "Moving right. Response: “Left is this way ←.”", tell="“Left is this way ←.”", tools=[LR(6, [], (5, "triangle"))]),
        N("In this problem we count how far the heart moves.", "From the heart to the dot is 3 squares to the right.",
          ["Finger on the heart.", "Hop to the dot: 1, 2, 3.", "Write 3."], "Frame: “The heart moves 3 squares to the right.”",
          "Hop a counter.", "Writing 4 (counts the start). Response: “The next square is 1.”", tell="“Count the hops.”", tools=[LR(6, [], (1, "heart"), goal=4)]),
        N("In this problem we make 2 moves.", "3 to the right, then 1 back to the left: it stops 2 squares to the right of the start.",
          ["Move right →: 1, 2, 3.", "Move left ←: 1.", "Draw the star."], "Frame: “The star stops 2 squares to the right.”",
          "Hop a counter: do one move at a time.", "Drawing after the first move only. Response: “Now move 1 to the left.”",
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
