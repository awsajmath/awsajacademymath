"""Kindergarten · Describe position - forwards and backwards.
Sources: WRM Y1 Summer Block 3 (Position and direction) Step 3 teaching slides, worksheet and its Guide D teaching guide.
Forwards is the way a thing faces; backwards is the other way. It depends on the facing, not on the page: a car facing
left moves forwards to the left. Each car and bus has a green arrow that shows the way it faces. Move a number of
squares and describe it: “The car moves 3 squares forwards.” Year build yb40 (24 Nov)."""
import svg
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, track, frames_v, car,
                        arrow, svgw, rows10, group)
from defs._w07_k import ribbons
from defs._yb40 import track as _track, W as _W40, INK as _INK


def track(n=8, items=(), cell=64, labels=False, lr=False, write=False, marks=(), start_arrow=None, fs=24):
    """picture fixes (4 Dec): a car or bus shows which way it faces by its front (headlight), with no arrow on it
    (the old green arrow read as the way it moves). When there is a dot, a dashed line under the squares shows the move
    from the vehicle to the dot. Other tracks are drawn as before."""
    veh = [it for it in items if str(it[1]).startswith(("car", "bus"))]
    if not veh:
        return _track(n, items, cell, labels, lr, write, marks, start_arrow, fs)
    import re
    out = _track(n, [it for it in items if it not in veh], cell, labels, lr, write, marks, start_arrow, fs)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', out)
    Wd, H = float(m.group(1)), float(m.group(2))
    inner = out[out.index('>', out.index('<svg')) + 1:out.rindex('</svg>')]
    add = ""
    for it in veh:
        i, k = it[0], it[1]
        kind, face = k.split("-")
        cx = 4 + i * cell + cell / 2
        add += car(cx, 4 + cell - 6, s=cell * (0.84 if kind == "car" else 0.6), face="right" if face == "r" else "left", kind=kind)
        for j in marks:
            tx = 4 + j * cell + cell / 2
            y = H + 12
            d = 1 if tx > cx else -1
            add += (f'<line x1="{cx}" y1="{y}" x2="{tx - d * 12}" y2="{y}" stroke="#555" stroke-width="3" stroke-dasharray="8 6"/>'
                    f'<polygon points="{tx},{y} {tx - d * 14},{y - 8} {tx - d * 14},{y + 8}" fill="#555"/>'
                    f'<circle cx="{cx}" cy="{y}" r="5" fill="#555" data-cell="0"/>')
    new = svgw(Wd, H + 26, inner + add)
    return _W40(new) if write else nc(new)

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
        dict(prompt="Amal says: “Forwards is always to the right.” Circle True or False.", svg=car_pic("left", "bus", s=120), work=TF,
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
                "<b>Agrees with Amal:</b> “Turn a toy car round. Which way is forwards now?”"],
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
LRS = {"k": "gridmap", "cols": 3, "rows": 1, "char": "none", "items": [[0, 0, "circle"], [1, 0, "square"]], "label": "Track: circle and square"}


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
          stuck="Gate: left and right must be secure first. Do the L hand again.", tools=[LRS, POS]),
        N("In this problem we count squares.", "We count each square once.", ["Touch each square.", "Count to 6.", "Write 6."],
          "Frame: “There are 6 squares.”", "Put a cube in each square.", "Writing 5. Response: “Touch each one.”", tools=[NT(1, 6)]),
        N("In this problem we find the way the car faces.", "The front of the car and the green arrow point →.",
          ["Find the front light.", "Look at the green arrow.", "Circle →."], "Gesture: point the way the car faces.",
          "Hold a toy car the same way.", "Circling ←. Response: “Where is the front?”", tools=[TR(3, 0, "right"), POS]),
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
        N("In this problem we check Amal's idea.", "Forwards is the way it faces. This bus faces left, so forwards is left.",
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
          "Frame: “The car moves 3 squares forwards.”", "Jump a counter.", "Writing 4. Response: “The next square is 1.”",
          tell="“Do not count the square it starts in.”", tools=[TR(6, 1, "right", 4)]),
        N("In this problem the bus moves 2 squares forwards.", "The bus faces right, so forwards is right. Count 1, 2.",
          ["Arrow: →.", "Count: 1, 2.", "Draw a dot."], "Frame: “The bus moves 2 squares forwards.”", "Move a toy bus.",
          "Dot 3 squares on. Response: “Count the jumps.”", tell="“Go the way the arrow points.”", tools=[TR(6, 1, "right")]),
        N("In this problem the bus moves 3 squares backwards.", "The bus faces left, so backwards is right. Count 1, 2, 3.",
          ["Arrow: ←.", "Backwards is →.", "Count: 1, 2, 3.", "Draw a dot."], "Frame: “The bus moves 3 squares backwards.”",
          "Walk it backwards yourself.", "Dot to the left. Response: “Backwards is the other way.”",
          tell="“Backwards is the other way from the arrow.”", tools=[TR(6, 2, "left")]),
        N("In this problem we find the square number.", "The car is in square 6. Backwards is left. 4 squares back: square 2.",
          ["The car is in square 6.", "Backwards is ←.", "Count back 4: 5, 4, 3, 2.", "Circle 2."],
          "Frame: “It stops on square 2.”", "Jump a counter on a numbered track.", "Circling 10 (adds). Response: “Backwards: count back.”",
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
          "Read the question aloud.", "Read aloud; no prompting.", "Circling backwards. Note it.", reveals="Reads the facing to pick the word.", tools=[TR(6, 1, "right", 4)]),
        N("In this problem the bus moves forwards.", "The bus faces left. 2 squares to the left: the 3rd square.", ["Arrow: ←.", "Count 1, 2."],
          "Read the question aloud.", "Read aloud.", "Dot to the right. Note it.", reveals="Counts and moves the way it faces.", tools=[TR(6, 4, "left")]),
    ],
})

# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


add_support(L, {
    "prereq": [
        S(["Put a circle block and a square block on the table.", "Make an L with your left hand.", "The circle is on the L side: left."],
          ["Draw the square. Draw the circle next to it.", "Write L on the left side."], "“Left is the L hand side. The circle is to the left.”", [LRS]),
        S(["Lay 6 paper squares in a row.", "Put 1 cube on each square.", "Count the cubes: 6."], ["Draw the track.", "Tick each square as you count."],
          "“Touch each square once. The last number is how many: 6.”", [NT(1, 6)]),
        S(["Hold a toy car the same way as the picture.", "Find its front.", "Point the way the front faces: →."], ["Draw the car.", "Draw an arrow out of its front."],
          "“The arrow comes out of the front. The car faces →.”", [TR(3, 0, "right")]),
    ],
    "ido": [
        S(["Face the same way as the car.", "Step 3 steps the way you face.", "That is forwards: 3 steps."], ["Draw the track. Draw the car's arrow →.", "Draw 3 jumps →: 1, 2, 3."],
          "“It goes the way it faces, so it moves forwards. 3 squares.”", [TR(6, 1, "right", 4)]),
        S(["Face the same way as the bus: ←.", "Step back 2 steps without turning.", "That is backwards: 2 steps."], ["Draw the bus's arrow ←.", "Draw 2 jumps →, the other way."],
          "“It moves the other way from its arrow, so it moves backwards. 2 squares.”", [TR(6, 2, "left", 4)]),
    ],
    "wedo": [
        S(["Put a toy car on a 6-square track, facing →.", "Push it ← 2 squares without turning it.", "Say: backwards, 2 squares."], ["Draw the arrow →.", "Draw 2 jumps ←."],
          "“The car faces →. It goes ←, the other way: backwards.”", [TR(6, 3, "right", 1)]),
        S(["Put a toy bus on the track, facing ←.", "Push it the way it faces: 1, 2, 3.", "Put a cube where it stops."], ["Draw the arrow ←.", "Draw 3 jumps ←. Draw the dot."],
          "“Forwards is the way the arrow points: ←. 3 squares.”", [TR(6, 5, "left", 2)]),
        S(["Put a toy car on the track, facing →.", "Push it back 2 squares: 1, 2.", "Put a cube where it stops."], ["Draw the arrow →.", "Draw 2 jumps ←. Draw the dot."],
          "“Backwards is the other way from the arrow: ←. 2 squares.”", [TR(6, 3, "right", 1)]),
        S(["Hold a toy bus facing ←. Step it forwards: it goes ←.", "Turn it around. Step it forwards: it goes →."], ["Draw the bus and its arrow ←.", "Draw one forwards jump ←."],
          "“Forwards is the way it faces. This bus faces ←, so Amal is wrong.”", [TR(6, 3, "left"), {"k": "turns", "start": "left", "char": "car", "turn": "half"}]),
    ],
    "youdo": [
        S(["Put a toy car facing →.", "Push it → to the dot.", "Same way as it faces: forwards."], ["Draw the arrow →.", "Draw the jumps →."],
          "“Same way as the arrow is forwards.”", [TR(5, 0, "right", 2)]),
        S(["Put a toy car facing ←.", "Push it → to the dot.", "Not the way it faces: backwards."], ["Draw the arrow ←.", "Draw the jump →."],
          "“The other way from the arrow is backwards.”", [TR(5, 3, "left", 4)]),
        S(["Put a counter on the car's square.", "Jump it to the dot: 1, 2, 3.", "Count the hops: 3."], ["Draw the track.", "Draw 3 jumps from the car to the dot."],
          "“We count the jumps, not the start square: 3.”", [TR(6, 1, "right", 4)]),
        S(["Put a toy bus facing →.", "Push it → 2 squares: 1, 2.", "Put a cube where it stops."], ["Draw the arrow →.", "Draw 2 jumps →. Draw the dot."],
          "“Forwards is →, the way it faces. 2 jumps.”", [TR(6, 1, "right", 3)]),
        S(["Put a toy bus facing ←.", "Push it → 3 squares: 1, 2, 3.", "Put a cube where it stops."], ["Draw the arrow ←.", "Draw 3 jumps →. Draw the dot."],
          "“Backwards is the other way: →. 3 jumps.”", [TR(6, 2, "left", 5)]),
        S(["Put a counter on square 6.", "Jump it back 4 squares: 5, 4, 3, 2.", "It stops on 2."], ["Draw a track 1 to 7.", "Draw 4 jumps ← from 6. Ring 2."],
          "“The car faces →, so backwards is ←. Count back 4: square 2.”", [TR(7, 5, "right", 1), NT(1, 7, 6)]),
        S(["Push a toy car → 4 squares.", "Then push it ← 1 square.", "Put a cube where it stops."], ["Draw 4 jumps →.", "Draw 1 jump ←. Draw the dot."],
          "“Do one move, then the next move. It stops 3 squares from the start.”", [TR(6, 0, "right", 3, route="4 forwards, 1 backwards")]),
        S(["Put a toy car facing →. Put a toy bus facing ←.", "Push each one forwards.", "They go different ways."], ["Draw the car's arrow →.", "Draw the bus's arrow ←."],
          "“Forwards is the way each one faces. They face different ways.”", [TR(6, 1, "right", label="Track: the car"), TR(6, 4, "left", label="Track: the bus")]),
    ],
    "exit": [
        S(["Put a toy car facing →.", "Push it → to the dot.", "Same way as it faces: forwards."], ["Draw the arrow →.", "Draw 3 jumps →."],
          "“Same way as the arrow is forwards.”", [TR(6, 1, "right", 4)]),
        S(["Put a toy bus facing ←.", "Push it ← 2 squares: 1, 2.", "Put a cube where it stops."], ["Draw the arrow ←.", "Draw 2 jumps ←. Draw the dot."],
          "“Forwards is the way it faces: ←. 2 jumps.”", [TR(6, 4, "left", 2)]),
    ],
})

DOTS7 = {"k": "dotcards", "n": 7, "layout": "dice"}
RIB = {"k": "unitmeasure", "mode": "length", "items": [{"name": "top ribbon", "len": 10, "color": "red"}, {"name": "bottom ribbon", "len": 6, "color": "blue"}], "unit": "cubes"}
TF13 = {"k": "tenframe", "count": 10, "frames": 2, "count2": 3}
L["warm4_guides"] = [
    _gd(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Write the last number: 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 dots.”", tier2="Put a counter on each dot as you count.",
        watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[DOTS7],
        support=S(["Put 7 counters in rows of 4 and 3.", "Move each one as you count: 1 to 7."], ["Draw 7 dots.", "Tick each dot as you count."],
                  "“The last number tells how many: 7.”", [{"k": "counters", "n": 7, "rows": 4}, DOTS7])),
    _gd(intro="In this box we find the longer ribbon.", steps=["Look at the left ends: they line up.", "Look at the right ends.", "Circle the one that goes further."],
        point="When the ends line up, the longer ribbon goes further at the other end.", ell="Frame: “The top ribbon is longer.”",
        tier2="Lay 2 real ribbons side by side. Line up the ends.", watch="Choosing the thicker or lower one. Response: “Look at the ends.”", tools=[RIB],
        support=S(["Cut 2 paper strips like the ribbons.", "Line up the left ends.", "Touch the end that sticks out: longer."], ["Draw 2 lines from one start line.", "Ring the one that goes further."],
                  "“Line up the ends. The longer one goes further.”", [RIB])),
    _gd(intro="In this box we write a teen number.", steps=["Count the full ten frame: 10.", "Count on the ones: 11, 12, 13.", "Write 13."],
        point="A full ten frame is 10. 3 more ones makes 13: 10 and 3.", ell="Frame: “10 and 3 is 13.”", tier2="Fill a real ten frame, then put 3 more counters next to it.",
        watch="Writing 31. Response: “The ten comes first: 1 ten, 3 ones, 13.”", tools=[TF13],
        support=S(["Fill a ten frame with 10 counters.", "Put 3 counters in a second frame.", "Say 10, then count on 11, 12, 13."], ["Draw a full ten frame and 3 dots.", "Write 10 and 3 under them."],
                  "“10 and 3 more is 13.”", [TF13, {"k": "bundles", "tens": 1, "ones": 3}])),
    _gd(intro="In this box we take away 3 from 7.", steps=["Show 7 fingers.", "Put 3 fingers down.", "Count the fingers up: 4."],
        point="Take away means some go. We count what is left: 4.", ell="Frame: “7 take away 3 is 4.”", tier2="Use 7 cubes. Take 3 off. Count the rest.",
        watch="Writing 10 (adds). Response: “The − sign means take away.”", tools=[{"k": "fingers", "n": 7}],
        support=S(["Build a tower of 7 cubes.", "Take 3 cubes off.", "Count the cubes left: 4."], ["Draw 7 dots.", "Cross out 3. Count the rest: 4."],
                  "“7 take away 3 leaves 4.”", [{"k": "counters", "n": 7}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 7, "layout": "dice"}, {"k": "flashdots", "n": 7, "style": "dice", "seconds": 2}, {"k": "tenframe", "count": 7}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top ribbon", "len": 10, "color": "red"}, {"name": "bottom ribbon", "len": 6, "color": "blue"}], "unit": "cubes"}, {"k": "matchline", "a": 10, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [10, 6]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "rekenrek", "beads": 20, "show": 13}, {"k": "cube", "towers": [10, 3]}],
        [{"k": "fingers", "n": 7}, {"k": "tenframe", "count": 7}, {"k": "numberline", "from": 2, "to": 8, "labels": "all", "marks": [7], "jumps": [[7, 4, "-3"]]}],
    ],
    "prereq": [
        [{"k": "gridmap", "cols": 3, "rows": 1, "char": "none", "items": [[0, 0, "circle"], [1, 0, "square"]], "label": "Track: circle and square"}, {"k": "numbertrack", "from": 1, "to": 3, "hide": [1], "marker": 1}, {"k": "turns", "start": "right", "turn": "half", "dir": "clockwise"}],
        [{"k": "numbertrack", "from": 1, "to": 6}, {"k": "numberline", "from": 1, "to": 6, "labels": "all"}, {"k": "cube", "towers": [1, 2, 3, 4, 5, 6]}],
        [{"k": "gridmap", "cols": 3, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 3, "hide": [1], "marker": 1}, {"k": "turns", "start": "right", "turn": "half", "dir": "clockwise"}],
    ],
    "ido": [
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [2, 0], "face": "left", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 3}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [2], "jumps": [[2, 3, "+1"], [3, 4, "+1"]]}],
    ],
    "wedo": [
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [3, 0], "face": "right", "mode": "turns", "char": "car", "goal": [1, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [2], "marker": 4}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [3], "jumps": [[3, 2, "-1"], [2, 1, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [5, 0], "face": "left", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 6}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [5], "jumps": [[5, 4, "-1"], [4, 3, "-1"], [3, 2, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [3, 0], "face": "right", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [2], "marker": 4}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [3], "jumps": [[3, 2, "-1"], [2, 1, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [3, 0], "face": "left", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [2], "marker": 4}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [3], "jumps": [[3, 2, "-1"], [2, 1, "-1"]]}],
    ],
    "youdo": [
        [{"k": "gridmap", "cols": 5, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "car", "goal": [2, 0]}, {"k": "numbertrack", "from": 1, "to": 5, "hide": [3], "marker": 1}, {"k": "numberline", "from": 0, "to": 5, "labels": "all", "marks": [0], "jumps": [[0, 1, "+1"], [1, 2, "+1"]]}],
        [{"k": "gridmap", "cols": 5, "rows": 1, "start": [3, 0], "face": "left", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}, {"k": "numberline", "from": 0, "to": 5, "labels": "all", "marks": [3], "jumps": [[3, 4, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [1], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 0, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 2, "+1"], [2, 3, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [2, 0], "face": "left", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [6], "marker": 3}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [2], "jumps": [[2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"]]}],
        [{"k": "gridmap", "cols": 7, "rows": 1, "start": [5, 0], "face": "right", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 7, "hide": [2], "marker": 6}, {"k": "numberline", "from": 0, "to": 7, "labels": "all", "marks": [5], "jumps": [[5, 4, "-1"], [4, 3, "-1"], [3, 2, "-1"], [2, 1, "-1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 1}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [0], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "label": "Track: the car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 2, "+1"], [2, 3, "+1"]]}],
    ],
    "exit": [
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [1], "jumps": [[1, 2, "+1"], [2, 3, "+1"]]}],
        [{"k": "gridmap", "cols": 6, "rows": 1, "start": [4, 0], "face": "left", "mode": "turns", "char": "car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 5}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "marks": [4], "jumps": [[4, 3, "-1"], [3, 2, "-1"]]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "bundles", "tens": 0, "ones": 2}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top ribbon", "len": 10, "color": "red"}, {"name": "bottom ribbon", "len": 6, "color": "blue"}], "unit": "cubes"}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 3}),
        ({"k": "cube", "n": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "gridmap", "cols": 3, "rows": 1, "char": "none", "items": [[0, 0, "circle"], [1, 0, "square"]], "label": "Track: circle and square"}, {"k": "numbertrack", "from": 1, "to": 3, "hide": [1], "marker": 1}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 1, "to": 6}),
        ({"k": "numbertrack", "from": 1, "to": 3, "hide": [1], "marker": 1}, {"k": "gridmap", "cols": 3, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "car"}),
    ],
    "ido": [
        ({"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 2}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 3}),
    ],
    "wedo": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [2], "marker": 4}),
        ({"k": "cube", "n": 1}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 6}),
        ({"k": "cube", "n": 2}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [2], "marker": 4}),
        ({"k": "turns", "start": "left", "char": "car", "turn": "half"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [2], "marker": 4}),
    ],
    "youdo": [
        ({"k": "gridmap", "cols": 5, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "car", "goal": [2, 0]}, {"k": "numbertrack", "from": 1, "to": 5, "hide": [3], "marker": 1}),
        ({"k": "gridmap", "cols": 5, "rows": 1, "start": [3, 0], "face": "left", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}),
        ({"k": "numbertrack", "from": 1, "to": 6, "hide": [1], "marker": 2}, {"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "goal": [4, 0]}),
        ({"k": "cube", "n": 2}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}),
        ({"k": "cube", "n": 3}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [6], "marker": 3}),
        ({"k": "numbertrack", "from": 1, "to": 7, "hide": [2], "marker": 6}, {"k": "numbertrack", "from": 1, "to": 7, "marker": 2}),
        ({"k": "cube", "n": 4}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [5], "marker": 1}),
        ({"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "label": "Track: the car"}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}),
    ],
    "exit": [
        ({"k": "gridmap", "cols": 6, "rows": 1, "start": [1, 0], "face": "right", "mode": "turns", "char": "car", "goal": [4, 0]}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [4], "marker": 2}),
        ({"k": "cube", "n": 2}, {"k": "numbertrack", "from": 1, "to": 6, "hide": [3], "marker": 5}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'dotcards', 'n': 7, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the longer ribbon.', at='top', correct_when='Points to the top ribbon', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top ribbon', 'len': 10, 'color': 'red'}, {'name': 'bottom ribbon', 'len': 6, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='left', correct_when='Shows left: left', tool={'k': 'gridmap', 'cols': 3, 'rows': 1, 'char': 'none', 'items': [[0, 0, 'circle'], [1, 0, 'square']], 'label': 'Track: circle and square'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many squares with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numbertrack', 'from': 1, 'to': 6}),
        dict(mode='say', prompt='Tell me: which way does the car face?', frame='It is ___.', correct_when='Says it (or points while the adult says it): →', tool={'k': 'gridmap', 'cols': 3, 'rows': 1, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'car'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the forwards card or the backwards card.', choices=['forwards', 'backwards'], answer='forwards', correct_when='Shows forwards: forwards; 3', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [1, 0], 'face': 'right', 'mode': 'turns', 'char': 'car', 'goal': [4, 0]}),
        dict(mode='hold_up', card='word', prompt='Show the forwards card or the backwards card.', choices=['forwards', 'backwards'], answer='backwards', correct_when='Shows backwards: backwards; 2', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [2, 0], 'face': 'left', 'mode': 'turns', 'char': 'car', 'goal': [4, 0]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the forwards card or the backwards card.', choices=['forwards', 'backwards'], answer='backwards', correct_when='Shows backwards: backwards; 2', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [3, 0], 'face': 'right', 'mode': 'turns', 'char': 'car', 'goal': [1, 0]}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot in the 3rd square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [5, 0], 'face': 'left', 'mode': 'turns', 'char': 'car'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot in the 2nd square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [3, 0], 'face': 'right', 'mode': 'turns', 'char': 'car'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The bus faces left, so forwards is to the left.', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [3, 0], 'face': 'left', 'mode': 'turns', 'char': 'car'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the forwards card or the backwards card.', choices=['forwards', 'backwards'], answer='forwards', correct_when='Shows forwards: forwards', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'car', 'goal': [2, 0]}),
        dict(mode='hold_up', card='word', prompt='Show the forwards card or the backwards card.', choices=['forwards', 'backwards'], answer='backwards', correct_when='Shows backwards: backwards', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'start': [3, 0], 'face': 'left', 'mode': 'turns', 'char': 'car', 'goal': [4, 0]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many squares with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [1, 0], 'face': 'right', 'mode': 'turns', 'char': 'car', 'goal': [4, 0]}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot in the 4th square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [1, 0], 'face': 'right', 'mode': 'turns', 'char': 'car'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot in the 6th square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [2, 0], 'face': 'left', 'mode': 'turns', 'char': 'car'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): b) 2', tool={'k': 'gridmap', 'cols': 7, 'rows': 1, 'start': [5, 0], 'face': 'right', 'mode': 'turns', 'char': 'car'}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot in the 4th square (3 squares to the right of the start)', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'car'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do they go the same way?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. They face different ways. The car goes right. The bus goes left.', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [1, 0], 'face': 'right', 'mode': 'turns', 'char': 'car', 'label': 'Track: the car'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the forwards card or the backwards card.', choices=['forwards', 'backwards'], answer='forwards', correct_when='Shows forwards: forwards', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [1, 0], 'face': 'right', 'mode': 'turns', 'char': 'car', 'goal': [4, 0]}),
        dict(mode='build', prompt='Put a counter where it stops.', correct_when='Builds it: a dot in the 3rd square', tool={'k': 'gridmap', 'cols': 6, 'rows': 1, 'start': [4, 0], 'face': 'left', 'mode': 'turns', 'char': 'car'}),
    ],
})
