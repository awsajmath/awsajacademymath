"""Kindergarten · Describe position - forwards and backwards.
Sources: WRM Y1 Summer Block 3 (Position and direction) Step 3 teaching slides, worksheet and its Guide D teaching guide.
Forwards is the way a thing faces; backwards is the other way. It depends on the facing, not on the page: a car facing
left moves forwards to the left. Each car and bus has a green arrow that shows the way it faces. Move a number of
squares and describe it: “The car moves 3 squares forwards.” Year build yb40 (24 Nov)."""
import svg
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, track, frames_v, car,
                        arrow, svgw, rows10, group)
from defs._w07_k import ribbons

FB = pick("forwards", "backwards")
LR = pick("left", "right")


def car_pic(face="right", kind="car", s=150):
    w = s * (1.6 if kind == "bus" else 1.1)
    return nc(svgw(w, s * 0.95, car(w / 2, s * 0.92, s=s, face=face, kind=kind, arrow=True)))


WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(7, per_row=4, r=15, gap=40)), "{B}"), "7", "Count the dots.", "Counting", "fluency"),
    Wm(wq("Circle the longer ribbon.", nc(ribbons(260, 160, h=26, gap=30))), "the top ribbon", "Which ribbon is longer?", "Length", "last term"),
    Wm(wq("Write the number.", frames_v([10, 3], cell=40), "{B}"), "13", "1 full ten and 3 ones. Write the number.", "Place value", "last week"),
    calc("7 − 3 =", "4", "Subtraction", "last month"),
]

L = dict(
    id="K_Describe_position_forwards_and_backwards", warm_h=30, check_h=48,
    tools=["gridmap", "numbertrack", "position", "counters"],
    grade="Kindergarten",
    title="Describe position - forwards and backwards",
    ican="I can move a car forwards or backwards. I can say how many squares it moves.",
    ccss="K.G.A.1",
    wrm="WRM Year 1 · Summer Block 3 · Step 3",
    prereq=[
        dict(q=wq("The circle is to the ___ of the square.", track(3, [(0, "circle"), (1, "square")], lr=True, cell=60)) + fr(LR),
             a="left", slide="The circle is to the left or right of the square?"),
        dict(q=wq("Count the squares.", track(6, cell=50), "{B}"), a="6", slide="How many squares are on the track?"),
        dict(q=wq("Which way does the car face? Circle.", car_pic("right", s=110)) + fr(pick("←", "→")), a="→",
             slide="Which way does the car face?"),
    ],
    intro=dict(
        vocab=[("move forwards", "go the way it faces"), ("move backwards", "go the other way"), ("front", "the way it faces")],
        svg=track(6, [(2, "car-r")]),
        rule="Find the front. Forwards is the way it faces. Backwards is the other way. Count each square you move.",
        stem="The ___ moves ___ squares forwards.",
    ),
    ido=[
        dict(wide=True, prompt="The car moves to the dot. Circle the word. Write the squares.", svg=track(6, [(1, "car-r")], marks=[4]),
             work=fr(FB + " {B} squares"), a="forwards; 3",
             notes="The car faces right. It moves the way it faces: forwards. Count: 1, 2, 3 squares."),
        dict(wide=True, prompt="The bus moves to the dot. Circle the word. Write the squares.", svg=track(6, [(2, "bus-l")], marks=[4]),
             work=fr(FB + " {B} squares"), a="backwards; 2",
             notes="The bus faces left. It moves to the right: the other way. That is backwards, 2 squares."),
    ],
    wedo=[
        dict(wide=True, prompt="The car moves to the dot. Circle the word. Write the squares.", svg=track(6, [(3, "car-r")], marks=[1]),
             work=fr(FB + " {B} squares"), a="backwards; 2", notes="The car faces right. It moves left: backwards, 2 squares."),
        dict(wide=True, prompt="The bus moves 3 squares forwards. Draw a dot where it stops.", svg=track(6, [(5, "bus-l")], write=True),
             a="a dot in the 3rd square", notes="The bus faces left, so forwards is to the left. Count 1, 2, 3."),
        dict(wide=True, prompt="The car moves 2 squares backwards. Draw a dot where it stops.", svg=track(6, [(3, "car-r")], write=True),
             a="a dot in the 2nd square", notes="The car faces right. Backwards is to the left. Count 1, 2."),
        dict(prompt="Tiny says: “Forwards is always to the right.” Circle True or False.", svg=car_pic("left", "bus", s=120), work=TF,
             a="False. The bus faces left, so forwards is to the left.",
             notes="Forwards is the way it faces. This bus faces left, so forwards is to the left."),
    ],
    youdo=[
        dict(stars=1, prompt="The car moves to the dot. Circle the word.", svg=track(5, [(0, "car-r")], marks=[2]), work=fr(FB), a="forwards"),
        dict(stars=1, prompt="The car moves to the dot. Circle the word.", svg=track(5, [(3, "car-l")], marks=[4]), work=fr(FB), a="backwards"),
        dict(wide=True, stars=1, prompt="The car moves forwards to the dot. How many squares?", svg=track(6, [(1, "car-r")], marks=[4]),
             work=fr("{B} squares"), a="3"),
        dict(wide=True, stars=2, prompt="The bus moves 2 squares forwards. Draw a dot where it stops.", svg=track(6, [(1, "bus-r")], write=True),
             a="a dot in the 4th square"),
        dict(wide=True, stars=2, prompt="The bus moves 3 squares backwards. Draw a dot where it stops.", svg=track(6, [(2, "bus-l")], write=True),
             a="a dot in the 6th square"),
        dict(stars=2, prompt="The car moves 4 squares backwards. Which square does it stop on?",
             svg=track(7, [(5, "car-r")], labels=True), work=mc(["1", "2", "3"]), a="b) 2"),
        dict(stars=3, prompt="The car moves 4 squares forwards. Then it moves 1 square backwards. Draw a dot where it stops.",
             svg=track(6, [(0, "car-r")], write=True), a="a dot in the 4th square (3 squares to the right of the start)"),
        dict(stars=3, prompt="The car and the bus both move forwards. Do they go the same way? Circle. Explain why.",
             svg=track(6, [(1, "car-r"), (4, "bus-l")]), work=fr(pick("Yes", "No")),
             a="No. They face different ways. The car goes right. The bus goes left."),
    ],
    exit=[
        dict(wide=True, prompt="The car moves 3 squares. Circle the word.", svg=track(6, [(1, "car-r")], marks=[4]), work=fr(FB),
             a="forwards"),
        dict(wide=True, prompt="The bus moves 2 squares forwards. Draw a dot where it stops.", svg=track(6, [(4, "bus-l")], write=True),
             a="a dot in the 3rd square"),
    ],
)
L["student_intro"] = "In this lesson we will move forwards and backwards. Forwards is the way it faces."
finish_warm(L, WARM4, "Touch each dot once; line up the ribbon ends; point to the full ten frame first; take 3 cubes from 7.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 3 · Step 3 · Describe position - forwards and backwards"
L["guide_url"] = "https://drive.google.com/file/d/1WOzaLvVHGZeaV9Jf2qWHx1woDGDRRxwt/view"
L["guide"] = guide(
    one="Forwards is the way a thing faces and backwards is the other way: “The ___ moves ___ squares forwards.”",
    dnm="forwards depends on the way it FACES, not on the page. A car facing left moves forwards to the left.",
    model="Step forwards and backwards along a line of hoops, then move a car with a facing arrow along a track.",
    avoid="Calling forwards “right” and backwards “left”. Counting the square it starts in.",
    strands=["counting (fluency)", "length (last term)", "place value (last week)", "subtraction (last month)"],
    checks=["The circle is to the left.", "6 squares.", "The car faces →."],
    gate="if a child cannot say which way they are facing, step forwards and backwards in hoops before any track.",
    vocab=[("move forwards", "go the way it faces"), ("move backwards", "go the other way"), ("front", "the way it faces")],
    words=["“Which way is it facing? That way is forwards.”", "“Forwards or backwards? How do you know?”",
           "“Count the squares with me: 1, 2, 3.”"],
    routine="Face it, say which way, move it, draw it.",
    route=["Step it with the body: forwards, then backwards.", "Look at which way a car faces: that way is forwards.",
           "Decide: forwards or backwards? Count the squares.", "Say the stem. Draw where it stops.", "Then 2 moves on one track."],
    ido_watch=["<b>Says forwards = right:</b> “Which way is the bus facing? Forwards is that way.”",
               "<b>Counts the start square:</b> “Start on the next square: that is 1.”"],
    talk="Partner A moves a toy car. Partner B says “It moves ___ squares forwards / backwards.” Swap.",
    wedo_watch=["<b>Moves the bus right for forwards:</b> “Put your finger on the green arrow. Go that way.”",
                "<b>Agrees with Tiny:</b> “Turn a toy car round. Which way is forwards now?”"],
    stuck="Give the forced choice “forwards or backwards?” Point to the arrow, then count the squares aloud.",
    indep="Check every student's first ★ problem within 2 minutes. Keep toy cars and a 6-square track on the tables.",
    skip="Protect: forwards or backwards from the facing arrow, one move. Leave the 2-move and ★★★ problems until that is secure.",
    exits=["forwards: reads the facing to pick the word.", "3rd square: counts the squares and moves the way it faces."],
    show="A car facing left. “Move it 2 squares forwards. Which square? How do you know?”",
    stems="“The ___ moves ___ squares forwards.” “The ___ moves ___ squares backwards.” “Forwards is the way it faces.”",
    support="Hoops on the floor, toy cars, and a track with 6 squares.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: move forwards, move backwards, front.",
                      point="Forwards is the way the front faces. Backwards is the other way. A car facing left goes forwards to the left.",
                      ell="Step forwards: “forwards.” Step back: “backwards.” Point to your face: “front.” Students copy and say it.",
                      student="“The car moves 3 squares forwards.” Rehearse: choral, partner, on your own.",
                      tier2="Stand in a line of hoops. Step forwards 2 hoops, then backwards 1. Then move a toy car on a track.")

NT = lambda a, b, m=None: dict({"k": "numbertrack", "from": a, "to": b}, **({"marker": m} if m else {}))
POS = {"k": "position", "obj": "car"}


def TR(n, at, face, goal=None, **k):
    """the grid map as this problem's track: n squares in a row, the car on square `at` (0 = the left end) facing left or right, the dot as the goal."""
    d = {"k": "gridmap", "cols": n, "rows": 1, "start": [at, 0], "face": face, "mode": "turns", "char": "car"}
    if goal is not None: d["goal"] = [goal, 0]
    d.update(k)
    return d
attach(L, {
    "prereq": [
        N("In this problem we use left and right.", "The circle is on the left side of the square.", ["Find the square.", "Look at the circle.", "Circle left."],
          "Make an L with the left hand.", "Point with the left hand.", "Circling right. Response: “Make your L.”",
          stuck="Gate: left and right must be secure first. Do the L hand again.", tools=[POS]),
        N("In this problem we count squares.", "We count each square once.", ["Touch each square.", "Count to 6.", "Write 6."],
          "Frame: “There are 6 squares.”", "Put a cube in each square.", "Writing 5. Response: “Touch each one.”", tools=[NT(1, 6)]),
        N("In this problem we find the way the car faces.", "The front of the car and the green arrow point →.",
          ["Find the front light.", "Look at the green arrow.", "Circle →."], "Gesture: point the way the car faces.",
          "Hold a toy car the same way.", "Circling ←. Response: “Where is the front?”", tools=[POS]),
    ],
    "ido": [
        N("In this problem the car moves the way it faces.", "The car faces right and moves right: forwards. 3 squares.",
          ["Look at the arrow: →.", "The car moves →: forwards.", "Count: 1, 2, 3."], "Frame: “The car moves 3 squares forwards.”",
          "Move a toy car on a real track.", "Counting the start square. Response: “The next square is 1.”",
          say="“Which way is it facing? That way is forwards.”", student="“The car moves 3 squares forwards.”", tools=[TR(6, 1, "right", 4)]),
        N("In this problem the bus moves the other way.", "The bus faces left but moves right: the other way, so backwards.",
          ["Look at the arrow: ←.", "The bus moves →: backwards.", "Count: 1, 2."], "Frame: “The bus moves 2 squares backwards.”",
          "Walk backwards 2 steps yourself.", "Saying forwards (it moves right). Response: “Which way does the bus face?”", tools=[TR(6, 2, "left", 4)]),
    ],
    "wedo": [
        N("In this problem the car moves to the left.", "The car faces right. Moving left is the other way: backwards.",
          ["Arrow: →.", "The car moves ←: backwards.", "Count: 1, 2."], "Partner talk: “The car moves 2 squares backwards.”",
          "Move a toy car.", "Saying left instead. Response: “Use forwards or backwards.”", tools=[TR(6, 3, "right", 1)]),
        N("In this problem the bus moves forwards to the left.", "The bus faces left, so forwards is to the left. 3 squares.",
          ["Arrow: ←.", "Forwards is ←.", "Count: 1, 2, 3.", "Draw a dot."], "Frame: “The bus moves 3 squares forwards.”",
          "Put a finger on the arrow and follow it.", "Dot to the right. Response: “Which way is the arrow?”", tools=[TR(6, 5, "left")]),
        N("In this problem the car moves backwards.", "The car faces right, so backwards is to the left. 2 squares.",
          ["Arrow: →.", "Backwards is ←.", "Count: 1, 2.", "Draw a dot."], "Frame: “The car moves 2 squares backwards.”",
          "Walk it backwards yourself.", "Dot to the right. Response: “Backwards is the other way.”", tools=[TR(6, 3, "right")]),
        N("In this problem we check Tiny's idea.", "Forwards is the way it faces. This bus faces left, so forwards is left.",
          ["Look at the arrow: ←.", "Forwards is ←.", "Circle False."], "Frame: “False. Forwards is the way it faces.”",
          "Turn a toy bus round and step it forwards.", "Circling True. Response: “Which way does this bus face?”", tools=[TR(6, 3, "left")]),
    ],
    "youdo": [
        N("In this problem the car moves the way it faces.", "Arrow → and the car moves →: forwards.", ["Look at the arrow.", "Look where it moves.", "Circle forwards."],
          "Frame: “The car moves forwards.”", "Move a toy car.", "Circling backwards. Response: “Same way as the arrow?”",
          tell="“Look at the green arrow first.”", tools=[TR(5, 0, "right", 2)]),
        N("In this problem the car moves the other way.", "Arrow ← but the car moves →: backwards.", ["Look at the arrow.", "Look where it moves.", "Circle backwards."],
          "Frame: “The car moves backwards.”", "Walk backwards yourself.", "Circling forwards (moves right). Response: “Which way does it face?”",
          tell="“The arrow shows forwards.”", tools=[TR(5, 3, "left", 4)]),
        N("In this problem we count the squares.", "From the car to the dot is 3 squares.", ["Finger on the car.", "Hop: 1, 2, 3.", "Write 3."],
          "Frame: “The car moves 3 squares forwards.”", "Hop a counter.", "Writing 4. Response: “The next square is 1.”",
          tell="“Do not count the square it starts in.”", tools=[TR(6, 1, "right", 4)]),
        N("In this problem the bus moves 2 squares forwards.", "The bus faces right, so forwards is right. Count 1, 2.",
          ["Arrow: →.", "Count: 1, 2.", "Draw a dot."], "Frame: “The bus moves 2 squares forwards.”", "Move a toy bus.",
          "Dot 3 squares on. Response: “Count the hops.”", tell="“Go the way the arrow points.”", tools=[TR(6, 1, "right")]),
        N("In this problem the bus moves 3 squares backwards.", "The bus faces left, so backwards is right. Count 1, 2, 3.",
          ["Arrow: ←.", "Backwards is →.", "Count: 1, 2, 3.", "Draw a dot."], "Frame: “The bus moves 3 squares backwards.”",
          "Walk it backwards yourself.", "Dot to the left. Response: “Backwards is the other way.”",
          tell="“Backwards is the other way from the arrow.”", tools=[TR(6, 2, "left")]),
        N("In this problem we find the square number.", "The car is in square 6. Backwards is left. 4 squares back: square 2.",
          ["The car is in square 6.", "Backwards is ←.", "Count back 4: 5, 4, 3, 2.", "Circle 2."],
          "Frame: “It stops on square 2.”", "Hop a counter on a numbered track.", "Circling 10 (adds). Response: “Backwards: count back.”",
          tell="“Read the number under each square.”", tools=[TR(7, 5, "right")]),
        N("In this problem the car makes 2 moves.", "4 forwards, then 1 backwards: 3 squares on from the start.",
          ["Forwards →: 1, 2, 3, 4.", "Backwards ←: 1.", "Draw a dot."], "Frame: “The car stops 3 squares from the start.”",
          "Do one move at a time with a toy car.", "Dot after the first move only. Response: “Now do the second move.”",
          tell="“Do the first move. Then the second move.”", reveals="Two moves, forwards then backwards. Skip if overloaded.", tools=[TR(6, 0, "right")]),
        N("In this problem we explain why.", "Forwards is the way each one faces. The car faces right, the bus faces left: not the same way.",
          ["Look at the car's arrow: →.", "Look at the bus's arrow: ←.", "Circle No.", "Say why."],
          "Frame: “No. They face different ways.”", "Hold two toy cars facing each other.", "Circling Yes. Response: “Look at each arrow.”",
          tell="“Look at both green arrows.”", reveals="Forwards depends on the facing. Skip if overloaded.", tools=[TR(6, 1, "right", label="Track: the car"), TR(6, 4, "left", label="Track: the bus")]),
    ],
    "exit": [
        N("In this problem we read the facing.", "The car moves the way it faces: forwards.", ["Look at the arrow.", "Circle the word."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling backwards. Note it.", reveals="Reads the facing to pick the word."),
        N("In this problem the bus moves forwards.", "The bus faces left. 2 squares to the left: the 3rd square.", ["Arrow: ←.", "Count 1, 2."],
          "Read the question aloud.", "Read aloud.", "Dot to the right. Note it.", reveals="Counts and moves the way it faces."),
    ],
})
