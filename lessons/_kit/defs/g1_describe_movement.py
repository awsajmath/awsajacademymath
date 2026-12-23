"""Grade 1 · Describe movement.
Sources: WRM Y2 Summer Block 4 (Position and direction) Step 2 teaching slides, worksheet and its Guide D teaching guide.
A movement is a direction and a number of squares: “The counter moves 3 squares to the right.” Do not count the
square it starts in. Up, down, left and right are on the page; forwards and backwards depend on the way the counter
faces (its red arrow). Two moves make a route. No turns yet (next step). Year build yb40 (24 Nov)."""
import svg
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, choices, grid, track,
                        arrow, rect_parts, labeled, rods, svgw)

LR = pick("left", "right")
UD = pick("up", "down")


def G(items, cols=6, rows=4, write=False, cell=64):
    return grid(cols, rows, items, cell=cell, write=write)


def fr_q(shaded, w=150, h=90):
    return rect_parts([1, 1, 1, 1], shaded=shaded, w=w, h=h)


WARM4 = [
    calc("9 + 6 =", "15", "Addition", "fluency"),
    Wm(wq("Circle the shape with equal parts.", labeled([rect_parts([1, 2], w=150, h=90), rect_parts([1, 1], w=150, h=90)], gap=40))
       + choices(["A", "B"]), "B", "Which shape has 2 equal parts?", "Fractions", "last month"),
    Wm(wq("Write the number.", rods(4, 3, s=20), "{B}"), "43", "4 tens and 3 ones. Write the number.", "Place value", "last term"),
    Wm(wq("Circle the shape with three quarters shaded.", labeled([fr_q((0,)), fr_q((0, 1, 2)), fr_q((0, 1))], gap=30))
       + choices(["A", "B", "C"]), "B", "Which shape has 3 of 4 equal parts shaded?", "Fractions", "last week"),
]

L = dict(
    id="G1_Describe_movement", warm_h=30, check_h=48,
    tools=["gridmap", "numbertrack", "position"],
    grade="Grade 1",
    title="Describe movement",
    ican="I can say how a thing moves: the direction and the number of squares.",
    ccss="K.G.A.1",
    wrm="WRM Year 2 · Summer Block 4 · Step 2",
    prereq=[
        dict(q=wq("The circle is to the ___ of the square.", track(3, [(0, "circle"), (1, "square")], lr=True, cell=60)) + fr(LR),
             a="left", slide="The circle is to the left or right of the square?"),
        dict(q=wq("Count the squares.", track(6, cell=50), "{B}"), a="6", slide="How many squares are on the track?"),
        dict(q=wq("Which way does the arrow point?", arrow("down", 110)) + fr(UD), a="down", slide="Does the arrow point up or down?"),
    ],
    intro=dict(
        vocab=[("move", "go to a new square"), ("square", "one box on the grid"), ("to the right", "this way →")],
        svg=G({(1, 2): "dot", (4, 2): "star"}),
        rule="Say the direction and the number of squares. Do not count the square it starts in.",
        stem="The ___ moves ___ squares to the right.",
    ),
    ido=[
        dict(prompt="The counter moves to the star. Write the squares. Circle the direction.", svg=G({(0, 1): "dot", (3, 1): "star"}),
             work=fr("{B} squares " + LR), a="3 squares right",
             notes="Start on the counter. Count the squares it moves into: 1, 2, 3. It goes right."),
        dict(prompt="The counter faces up. It moves 2 squares forwards. Draw a dot where it stops.",
             svg=G({(2, 3): "arrow-up"}, write=True), a="a dot 2 squares above the counter",
             notes="Forwards is the way it faces: up. Count 1, 2 squares up."),
    ],
    wedo=[
        dict(prompt="The counter moves to the star. Write the squares. Circle the direction.", svg=G({(3, 3): "dot", (3, 0): "star"}),
             work=fr("{B} squares " + UD), a="3 squares up", notes="Count the squares up: 1, 2, 3. Not the start square."),
        dict(prompt="The counter faces left. It moves 3 squares forwards. Draw a dot where it stops.",
             svg=G({(4, 1): "arrow-left"}, write=True), a="a dot 3 squares to the left of the counter",
             notes="It faces left, so forwards is left. Count 1, 2, 3."),
        dict(prompt="Majid says: “Forwards is always up.” Circle True or False.", svg=G({(1, 1): "arrow-down"}, cols=3, rows=3), work=TF,
             a="False. This counter faces down, so forwards is down.",
             notes="Forwards is the way the counter faces. This one faces down, so forwards is down."),
        dict(prompt="The counter moves to the star. Complete the moves.", svg=G({(0, 3): "dot", (3, 1): "star"}),
             work=frs("{B} squares right", "{B} squares up"), a="3 squares right; 2 squares up",
             notes="First go right: 1, 2, 3. Then go up: 1, 2. Two moves make the route."),
    ],
    youdo=[
        dict(stars=1, prompt="The counter moves to the star. Circle the direction.", svg=G({(1, 2): "dot", (4, 2): "star"}),
             work=fr("3 squares " + LR), a="right"),
        dict(stars=1, prompt="The counter moves to the star. How many squares down?", svg=G({(2, 0): "dot", (2, 3): "star"}),
             work=fr("{B} squares down"), a="3"),
        dict(stars=1, prompt="Move the counter 2 squares to the left. Draw a dot where it stops.", svg=G({(3, 1): "dot"}, write=True),
             a="a dot 2 squares to the left"),
        dict(stars=2, prompt="The counter faces right. It moves 3 squares forwards. Draw a dot where it stops.",
             svg=G({(0, 2): "arrow-right"}, write=True), a="a dot 3 squares to the right"),
        dict(stars=2, prompt="The counter faces left. It moves 2 squares backwards. Draw a dot where it stops.",
             svg=G({(3, 2): "arrow-left"}, write=True), a="a dot 2 squares to the right (backwards is right)"),
        dict(stars=2, prompt="The counter moves to the star. Complete the moves.", svg=G({(0, 3): "dot", (2, 0): "star"}),
             work=frs("{B} squares up", "{B} squares right"), a="3 squares up; 2 squares right"),
        dict(stars=3, prompt="The counter faces up. Saad says: “It moves 2 squares up.” Rashid says: “It moves 2 squares forwards.” Who is right?",
             svg=grid(4, 4, {(1, 3): "arrow-up"}, cell=64, marks=[(1, 1)]),
             work=mc(["Saad", "Rashid", "both"]), a="c) both"),
        dict(stars=3, prompt="Move the counter 1 square up. Then move it 3 squares to the right. Draw a dot where it stops.",
             svg=G({(0, 3): "dot"}, write=True), a="a dot 1 square up and 3 squares to the right of the start"),
    ],
    exit=[
        dict(wide=True, prompt="The counter moves 2 squares to the left and 1 square up. Draw a dot where it stops.",
             svg=G({(3, 2): "dot"}, write=True), a="a dot 2 squares left and 1 square up from the start"),
        dict(wide=True, prompt="The counter faces down. It moves 1 square forwards. Which way does it go on the page?",
             svg=G({(2, 1): "arrow-down"}, cols=5, rows=3), work=mc(["up", "down", "left", "right"]), a="b) down"),
    ],
)
L["student_intro"] = "In this lesson we will describe how a thing moves. We say the direction and the number of squares."
finish_warm(L, WARM4, "Make 10 first: 9 + 1 + 5; count the parts and check they are the same size; count the tens, then the ones; count the shaded parts.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 2 · Describe movement"
L["guide_url"] = "https://drive.google.com/file/d/1PWIiQ9DBV880a0HLzOZmwc1uKbrxFbgq/view"
L["guide"] = guide(
    one="A movement is a direction and a number of squares: “The ___ moves ___ squares up / down / left / right / forwards / backwards.”",
    dnm="do not count the square it starts in. Forwards and backwards depend on the way the counter faces.",
    model="Act it out on a floor grid or hoops, then a counter with a facing arrow on a grid.",
    avoid="Turns (quarter and half turns: next step). Calling forwards “always up the page”.",
    strands=["addition (fluency)", "fractions (last month)", "place value (last term)", "fractions (last week)"],
    checks=["The circle is to the left.", "6 squares.", "The arrow points down."],
    gate="if left and right or forwards and backwards are not secure, step it on a floor grid before the page.",
    vocab=[("move", "go to a new square"), ("square", "one box on the grid"), ("to the right", "this way →")],
    words=["“Which direction? How many squares?”", "“Do you count the square it starts in?”", "“Which way is the counter facing?”"],
    routine="Face it, step it, count the squares, say the move.",
    route=["Recap left, right, up and down.", "Move a counter 1 square each way.", "Count the squares: not the start square.",
           "Forwards and backwards: look at the facing arrow.", "Two moves to reach a place (a route)."],
    ido_watch=["<b>Counts the start square:</b> “Start counting from the next square.”",
               "<b>Says forwards = up:</b> “Which way is it facing? Forwards is that way.”"],
    talk="Partner A says a move. Partner B moves the counter on the grid and checks. Swap.",
    wedo_watch=["<b>Agrees with Majid:</b> “Look at this arrow. Which way does it face?”",
                "<b>Mixes left and right:</b> “Make the L with your left hand.”"],
    stuck="Do up, down, left and right first. Trace the path square by square, then say the move.",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and a grid on the tables.",
    skip="Protect: a direction and a number of squares; forwards with a facing arrow. Leave routes and Saad and Rashid until single moves are secure.",
    exits=["2 left, 1 up: direction and counting squares.", "down: forwards depends on the facing."],
    show="A counter facing left on a grid. “Move it 2 squares forwards. Which square? How do you know?”",
    stems="“The ___ moves ___ squares ___.” “It moves backwards because it faces the other way.” “I do not count the start square.”",
    support="Floor grid or hoops, counters with an arrow sticker, a 6 by 4 grid on each table.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: move, square, to the right.",
                      point="A move has 2 parts: which way and how many squares. We count the squares we move into.",
                      ell="Point and say: “up, down, left, right.” Step on a floor grid: “1 square, 2 squares.” Students echo.",
                      student="“The counter moves 3 squares to the right.” Rehearse: choral, partner, on your own.",
                      tier2="Step it on a floor grid first. Put a finger on each square as you count.")

GR = {"k": "grid"}


def GM(start, goal=None, face=None, cols=6, rows=4):
    """the grid map tool with this problem's grid: squares (col, row) as in G() (row 0 at the top), turned into [x, y] from the bottom left.
    A dot counter moves up / down / left / right; a counter with an arrow (face) moves forwards / backwards."""
    xy = lambda p: [p[0], rows - 1 - p[1]]
    d = {"k": "gridmap", "cols": cols, "rows": rows, "start": xy(start)}
    if goal: d["goal"] = xy(goal)
    d.update({"face": face, "mode": "turns", "char": "arrow"} if face else {"mode": "arrows"})
    return d
NT = lambda a, b, m=None: dict({"k": "numbertrack", "from": a, "to": b}, **({"marker": m} if m else {}))
POS = {"k": "position", "obj": "ball"}
attach(L, {
    "prereq": [
        N("In this problem we use left and right.", "The circle is on the left side of the square.", ["Find the square.", "Look at the circle.", "Circle left."],
          "Make an L with the left hand.", "Point with the left hand.", "Circling right. Response: “Make your L.”",
          stuck="Gate: if left and right are not secure, do the L hand and step on a floor grid.", tools=[POS]),
        N("In this problem we count squares.", "We count each square once.", ["Touch each square.", "Count to 6.", "Write 6."],
          "Frame: “There are 6 squares.”", "Put a cube in each square.", "Writing 5. Response: “Touch each one.”", tools=[NT(1, 6)]),
        N("In this problem we read an arrow.", "The point of the arrow shows the way: down.", ["Find the point.", "It points down.", "Circle down."],
          "Gesture: point down.", "Hold an arrow card the same way.", "Circling up. Response: “Where is the point?”", tools=[{"k": "turns", "start": "down"}]),
    ],
    "ido": [
        N("In this problem we describe a move.", "The counter moves into 3 squares, going right: 3 squares to the right.",
          ["Put a finger on the counter.", "Move to the star: 1, 2, 3.", "The way is right.", "Write 3. Circle right."],
          "Frame: “The counter moves 3 squares to the right.”", "Step it on a floor grid.", "Writing 4 (counts the start). Response: “Start from the next square.”",
          say="“Which direction? How many squares?”", student="“The counter moves 3 squares to the right.”", tools=[GM((0, 1), (3, 1))]),
        N("In this problem the counter moves forwards.", "The arrow points up, so forwards is up. 2 squares up.",
          ["Look at the arrow: up.", "Forwards is up.", "Count 1, 2.", "Draw a dot."], "Frame: “It moves 2 squares forwards.”",
          "Hold a counter with an arrow sticker and move it.", "Drawing the dot to the right. Response: “Which way is it facing?”", tools=[GM((2, 3), face="up")]),
    ],
    "wedo": [
        N("In this problem the counter moves up.", "3 squares up to the star.", ["Finger on the counter.", "Move up: 1, 2, 3.", "Write 3. Circle up."],
          "Partner talk: “The counter moves 3 squares up.”", "Trace the path with a finger.", "Writing 4. Response: “Do not count the start square.”",
          tools=[GM((3, 3), (3, 0))]),
        N("In this problem the counter faces left.", "Forwards is the way it faces: left. 3 squares.", ["Arrow: left.", "Forwards is left.", "Count 1, 2, 3.", "Draw a dot."],
          "Frame: “It moves 3 squares forwards.”", "Turn the counter on a real grid.", "Drawing it up the page. Response: “Which way is it facing?”",
          tools=[GM((4, 1), face="left")]),
        N("In this problem we check Majid's idea.", "Forwards is the way it faces. This counter faces down, so forwards is down.",
          ["Look at the arrow: down.", "Forwards is down.", "Circle False."], "Frame: “False. Forwards is the way it faces.”",
          "Face the back wall and step forwards.", "Circling True. Response: “Which way is this one facing?”", tools=[GM((1, 1), face="down", cols=3, rows=3)]),
        N("In this problem we make a route.", "Two moves: 3 squares right, then 2 squares up.",
          ["Go right to the star's column: 1, 2, 3.", "Go up: 1, 2.", "Write 3 and 2."], "Frame: “3 squares right and 2 squares up.”",
          "Trace the route with a finger.", "Counting the diagonal. Response: “Move along the squares, not across corners.”", tools=[GM((0, 3), (3, 1))]),
    ],
    "youdo": [
        N("In this problem the counter moves right.", "It moves 3 squares to the right.", ["Finger on the counter.", "Look at the way it goes.", "Circle right."],
          "Frame: “The counter moves 3 squares to the right.”", "Point with the right hand.", "Circling left. Response: “Make your L.”",
          tell="“Look where the star is.”", tools=[GM((1, 2), (4, 2))]),
        N("In this problem the counter moves down.", "3 squares down to the star.", ["Finger on the counter.", "Move down: 1, 2, 3.", "Write 3."],
          "Frame: “The counter moves 3 squares down.”", "Trace with a finger.", "Writing 4. Response: “Do not count the start square.”",
          tell="“Do not count the start square.”", tools=[GM((2, 0), (2, 3))]),
        N("In this problem we move 2 squares to the left.", "Count the squares we move into: 1, 2.", ["Finger on the counter.", "Move left: 1, 2.", "Draw a dot."],
          "Frame: “It moves 2 squares to the left.”", "Move a real counter.", "Dot to the right. Response: “Left is this way ←.”",
          tell="“Left is this way ←.”", tools=[GM((3, 1))]),
        N("In this problem the counter faces right.", "Forwards is right. 3 squares.", ["Arrow: right.", "Count 1, 2, 3.", "Draw a dot."],
          "Frame: “It moves 3 squares forwards.”", "Move a counter with an arrow sticker.", "Counting the start square. Response: “Start from the next square.”",
          tell="“Look at the red arrow first.”", tools=[GM((0, 2), face="right")]),
        N("In this problem the counter moves backwards.", "It faces left, so backwards is right. 2 squares.",
          ["Arrow: left.", "Backwards is the other way: right.", "Count 1, 2.", "Draw a dot."], "Frame: “It moves 2 squares backwards.”",
          "Walk backwards 2 steps yourself.", "Dot to the left. Response: “Backwards is the other way.”",
          tell="“Backwards is the other way from the arrow.”", tools=[GM((3, 2), face="left")]),
        N("In this problem we make a route.", "3 squares up, then 2 squares right.", ["Go up: 1, 2, 3.", "Go right: 1, 2.", "Write 3 and 2."],
          "Frame: “3 squares up and 2 squares right.”", "Trace the route with a finger.", "Counting across a corner. Response: “Move along the squares.”",
          tell="“Do one move at a time.”", tools=[GM((0, 3), (2, 0))]),
        N("In this problem we compare 2 ways to say a move.", "It faces up, so forwards is up. 2 squares up and 2 squares forwards are the same move.",
          ["Look at the arrow: up.", "Forwards is up.", "Both are right."], "Frame: “Both are right. Forwards is up here.”",
          "Act it out facing the front.", "Circling Saad only. Response: “Which way is it facing?”",
          tell="“Look at the red arrow.”", reveals="Links forwards to the facing. Skip if overloaded.", tools=[GM((1, 3), (1, 1), face="up", cols=4, rows=4)]),
        N("In this problem we do 2 moves.", "1 square up, then 3 squares right.", ["Move up: 1.", "Move right: 1, 2, 3.", "Draw a dot."],
          "Frame: “It moves 1 square up and 3 squares right.”", "Trace one move at a time.", "Doing only the first move. Response: “Now do the second move.”",
          tell="“Do one move, then the next move.”", reveals="Follows a 2-move route. Skip if overloaded.", tools=[GM((0, 3))]),
    ],
    "exit": [
        N("In this problem we do 2 moves.", "2 left, then 1 up.", ["Move left: 1, 2.", "Move up: 1."],
          "Read the question aloud.", "Read aloud; no prompting.", "Counting the start square. Note it.", reveals="Direction and counting squares."),
        N("In this problem we read the facing.", "It faces down, so forwards is down on the page.", ["Look at the arrow.", "Circle down."],
          "Read the question aloud.", "Read aloud.", "Circling up. Note it.", reveals="Forwards depends on the facing."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """rebuild each remembered note (defs._yb18.G) with its support card; give tools to notes that had none."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            kw["support"] = s
            if not kw.get("tools"): kw["tools"] = s["tools"]
            p["guide"] = gd(**kw)


FLOOR = "Make the grid on the floor with tape or hoops."


def MV(n, way, tool, face=None):
    """support card: one move of n squares (way on the page; face = the arrow's way for forwards / backwards)."""
    first = f"Stand on the start square facing {face}." if face else "Stand on the start square."
    return S([FLOOR, first, f"Step {way}: say 1, 2 ... {n} as you land on each new square."],
             ["Copy the grid.", f"Draw an arrow from square to square, {n} arrows going {way}.", "Number the arrows."],
             f"“We count the squares we move into, not the start. {n} squares {way}.”", [tool])


add_support(L, {
    "prereq": [
        S(["Put a ball and a box on the table.", "Make an L with your left hand.", "Which one is on the L side?"], ["Draw the circle and the square.", "Write L under the left one."],
          "“The circle is on the left of the square.”", [POS]),
        S(["Put a cube in each square of a 6-square track.", "Count the cubes: 6."], ["Number the squares 1 to 6."], "“One number for each square: 6.”", [NT(1, 6), {"k": "counters", "n": 6, "rows": 6}]),
        S(["Hold an arrow card.", "Turn it so the point is at the bottom.", "Point your hand the same way: down."], ["Draw the arrow.", "Circle the point."], "“The point shows the way: down.”",
          [{"k": "turns", "start": "down"}]),
    ],
    "ido": [MV(3, "right", GM((0, 1), (3, 1))), MV(2, "up", GM((2, 3), face="up"), face="the front")],
    "wedo": [MV(3, "up", GM((3, 3), (3, 0))), MV(3, "left", GM((4, 1), face="left"), face="the left wall"),
             S(["Face the back wall.", "Step forwards: you go to the back.", "Forwards is the way you face."], ["Draw the counter facing down.", "Draw an arrow down: forwards."],
               "“Forwards is the way it faces. Here it is down. False.”", [GM((1, 1), face="down", cols=3, rows=3), {"k": "turns", "start": "down"}]),
             S([FLOOR, "Step right 3 squares.", "Then step up 2 squares."], ["Draw 3 arrows right, then 2 arrows up.", "Write 3 and 2."], "“Two moves make a route: 3 right, then 2 up.”",
               [GM((0, 3), (3, 1))])],
    "youdo": [MV(3, "right", GM((1, 2), (4, 2))), MV(3, "down", GM((2, 0), (2, 3))), MV(2, "left", GM((3, 1))), MV(3, "right", GM((0, 2), face="right"), face="the right wall"),
              S(["Stand facing the left wall.", "Walk backwards 2 steps: you go right."], ["Draw the counter facing left.", "Draw 2 arrows to the right."],
                "“Backwards is the other way from the arrow: 2 squares right.”", [GM((3, 2), face="left")]),
              S([FLOOR, "Step up 3 squares.", "Then step right 2 squares."], ["Draw 3 arrows up, then 2 arrows right."], "“3 up, then 2 right.”", [GM((0, 3), (2, 0))]),
              S(["Face the front wall.", "Step forwards 2: you also go up the room.", "Both words fit."], ["Draw the counter facing up.", "Label the 2 arrows: up and forwards."],
                "“It faces up, so 2 forwards is also 2 up. Both are right.”", [GM((1, 3), (1, 1), face="up", cols=4, rows=4)]),
              S([FLOOR, "Step up 1 square.", "Then step right 3 squares."], ["Draw 1 arrow up, then 3 arrows right.", "Put a dot at the end."], "“1 up, then 3 right.”", [GM((0, 3))])],
    "exit": [S([FLOOR, "Step left 2 squares.", "Then step up 1 square."], ["Draw 2 arrows left, then 1 arrow up."], "“2 left, then 1 up.”", [GM((3, 2))]),
             S(["Face the back wall.", "Step forwards 1."], ["Draw the counter facing down and 1 arrow down."], "“It faces down, so forwards is down.”", [GM((2, 1), face="down", cols=5, rows=3)])],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Start at 9.", "Make 10: 9 + 1.", "Add the 5 left: 15."],
        point="9 needs 1 to make 10, so we split 6 into 1 and 5: 10 + 5 = 15.", ell="Frame: “9 + 6 = 15.”", tier2="Give 2 ten frames.",
        watch="Writing 14. Response: “Make 10 first.”", tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=S(["Put 9 counters in a ten frame.", "Add 6: 1 fills it, 5 go in the next."], ["Draw 2 ten frames: 9 and 6 dots."], "“9 and 1 make 10. 10 and 5 make 15.”",
                  [{"k": "tenframe", "count": 9, "count2": 6}])),
    _gd(intro="In this box we find equal parts.", steps=["Look at the parts of A and B.", "Are they the same size?", "Circle B."],
        point="Equal parts are the same size; B is split into 2 same-size parts.", ell="Frame: “B has 2 equal parts.”", tier2="Fold a paper strip in half.",
        watch="Circling A. Response: “Are the parts the same size?”", tools=[{"k": "fractionbar", "den": 2, "shaded": 0}],
        support=S(["Fold a strip in half.", "Lay one part on the other: the same."], ["Draw a bar in 2 equal parts."], "“Same size parts are equal.”", [{"k": "fractionbar", "den": 2, "shaded": 0}])),
    _gd(intro="In this box we write 4 tens and 3 ones.", steps=["Count the rods: 10, 20, 30, 40.", "Count on the cubes: 41, 42, 43.", "Write 43."],
        point="4 rods are 4 tens and 3 cubes are 3 ones, so the number is 43.", ell="Frame: “4 tens and 3 ones is 43.”", tier2="Give rods and cubes.",
        watch="Writing 34. Response: “Tens digit first.”", tools=[{"k": "bundles", "tens": 4, "ones": 3}],
        support=S(["Build 43 with 4 rods and 3 cubes.", "Count in tens, then on in ones."], ["Draw 4 sticks and 3 dots."], "“4 tens and 3 ones: 43.”",
                  [{"k": "pvchart", "cols": ["T", "O"], "digits": 43}])),
    _gd(intro="In this box we find 3 quarters shaded.", steps=["Each shape has 4 equal parts.", "Count the shaded parts.", "Circle B (3 shaded)."],
        point="4 equal parts are quarters; 3 shaded parts are 3 quarters.", ell="Frame: “B has 3 quarters shaded.”", tier2="Fold a strip into 4.",
        watch="Circling C (2 shaded). Response: “Count the shaded parts: 3?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
        support=S(["Fold a strip into 4 equal parts.", "Color 3 parts."], ["Draw a bar of 4 parts and shade 3."], "“4 equal parts, 3 shaded: 3 quarters.”", [{"k": "fractionbar", "den": 4, "shaded": 3}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "fractionbar", "den": 2, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "paperfold", "shape": "strip", "parts": 2}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
    ],
    "prereq": [
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "classroom", "ask": "The circle is to the left or right of the square?", "hide": True}],
        [{"k": "numbertrack", "from": 1, "to": 6}, {"k": "counters", "n": 6, "rows": 6}, {"k": "numberline", "from": 1, "to": 6}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}, {"k": "turns", "start": "down"}],
    ],
    "ido": [
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 2], "goal": [3, 2], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [2, 0], "face": "up", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}],
    ],
    "wedo": [
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 0], "goal": [3, 3], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [4, 2], "face": "left", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [3]}],
        [{"k": "gridmap", "cols": 3, "rows": 3, "start": [1, 1], "face": "down", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 3, "marker": 0}, {"k": "turns", "start": "down"}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 0], "goal": [3, 2], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}],
    ],
    "youdo": [
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [1, 1], "goal": [4, 1], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [2, 3], "goal": [2, 0], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 2], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 1], "face": "right", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [3]}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 1], "face": "left", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 0], "goal": [2, 3], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}],
        [{"k": "gridmap", "cols": 4, "rows": 4, "start": [1, 0], "goal": [1, 2], "face": "up", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 4, "marker": 0, "hide": [2]}],
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 0], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [1]}],
    ],
    "exit": [
        [{"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 1], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}],
        [{"k": "gridmap", "cols": 5, "rows": 3, "start": [2, 1], "face": "down", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 0, "hide": [1]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "tenframe", "count": 9, "count2": 6, "frames": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "fractionbar", "den": 2, "shaded": 0}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "classroom", "ask": "The circle is to the left or right of the square?", "hide": True}),
        ({"k": "numbertrack", "from": 1, "to": 6}, {"k": "counters", "n": 6, "rows": 6}),
        ({"k": "turns", "start": "down"}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}),
    ],
    "ido": [
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 2], "goal": [3, 2], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [2, 0], "face": "up", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}),
    ],
    "wedo": [
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 0], "goal": [3, 3], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [4, 2], "face": "left", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [3]}),
        ({"k": "turns", "start": "down"}, {"k": "gridmap", "cols": 3, "rows": 3, "start": [1, 1], "face": "down", "mode": "turns", "char": "arrow"}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 0], "goal": [3, 2], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}),
    ],
    "youdo": [
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [1, 1], "goal": [4, 1], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [2, 3], "goal": [2, 0], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 2], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 1], "face": "right", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [3]}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 1], "face": "left", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 0], "goal": [2, 3], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0}),
        ({"k": "gridmap", "cols": 4, "rows": 4, "start": [1, 0], "goal": [1, 2], "face": "up", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 4, "marker": 0, "hide": [2]}),
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [0, 0], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [1]}),
    ],
    "exit": [
        ({"k": "gridmap", "cols": 6, "rows": 4, "start": [3, 1], "mode": "arrows"}, {"k": "numbertrack", "from": 0, "to": 6, "marker": 0, "hide": [2]}),
        ({"k": "gridmap", "cols": 5, "rows": 3, "start": [2, 1], "face": "down", "mode": "turns", "char": "arrow"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 0, "hide": [1]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='point', prompt='Point to the shape with equal parts.', at=2, correct_when='Points to B', tool={'k': 'fractionbar', 'den': 2, 'shaded': 0}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='point', prompt='Point to the shape with three quarters shaded.', at=2, correct_when='Points to B', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='left', correct_when='Shows left: left', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numbertrack', 'from': 1, 'to': 6}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['up', 'down'], answer='down', correct_when='Shows down: down', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'down', 'mode': 'turns'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me how many squares and which way.', frame='___ squares ___.', correct_when='Says 3 squares right (or moves a counter): 3 squares right', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [0, 2], 'goal': [3, 2], 'mode': 'arrows'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 2 squares above the counter', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [2, 0], 'face': 'up', 'mode': 'turns', 'char': 'arrow'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me how many squares and which way.', frame='___ squares ___.', correct_when='Says 3 squares up (or moves a counter): 3 squares up', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [3, 0], 'goal': [3, 3], 'mode': 'arrows'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 3 squares to the left of the counter', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [4, 2], 'face': 'left', 'mode': 'turns', 'char': 'arrow'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. This counter faces down, so forwards is down.', tool={'k': 'gridmap', 'cols': 3, 'rows': 3, 'start': [1, 1], 'face': 'down', 'mode': 'turns', 'char': 'arrow'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ squares ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 squares ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 3 squares right (or moves a counter): 3 squares right; 2 squares up', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [0, 0], 'goal': [3, 2], 'mode': 'arrows'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='right', correct_when='Shows right: right', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [1, 1], 'goal': [4, 1], 'mode': 'arrows'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many squares down on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [2, 3], 'goal': [2, 0], 'mode': 'arrows'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 2 squares to the left', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [3, 2], 'mode': 'arrows'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 3 squares to the right', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [0, 1], 'face': 'right', 'mode': 'turns', 'char': 'arrow'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 2 squares to the right (backwards is right)', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [3, 1], 'face': 'left', 'mode': 'turns', 'char': 'arrow'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ squares ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 squares ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 3 squares up (or moves a counter): 3 squares up; 2 squares right', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [0, 0], 'goal': [2, 3], 'mode': 'arrows'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['Saad', 'Rashid', 'both'], answer='both', correct_when='Points to or taps both: c) both', tool={'k': 'gridmap', 'cols': 4, 'rows': 4, 'start': [1, 0], 'goal': [1, 2], 'face': 'up', 'mode': 'turns', 'char': 'arrow'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 1 square up and 3 squares to the right of the start', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [0, 0], 'mode': 'arrows'}),
    ],
    "exit": [
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot 2 squares left and 1 square up from the start', tool={'k': 'gridmap', 'cols': 6, 'rows': 4, 'start': [3, 1], 'mode': 'arrows'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['up', 'down', 'left', 'right'], answer='down', correct_when='Points to or taps down: b) down', tool={'k': 'gridmap', 'cols': 5, 'rows': 3, 'start': [2, 1], 'face': 'down', 'mode': 'turns', 'char': 'arrow'}),
    ],
})
