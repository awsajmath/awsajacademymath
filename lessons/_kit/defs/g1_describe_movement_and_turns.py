"""Grade 1 · Describe movement and turns.
Sources: WRM Y2 Summer Block 4 (Position and direction) Step 4 teaching slides and its Guide D teaching guide
(Curriculum Hub). A route is moves (count the squares, forwards or backwards) and turns (left or right), in order:
“First it moves ___ squares forwards. Then it turns ___.” Forwards is the way the token FACES, so every token shows an
arrow. A left turn is a quarter turn counterclockwise, a right turn a quarter turn clockwise. No coordinates, no
compass points, no degrees. Pictures are our own: grids of squares, a blue token with an arrow, a house, a tree, a
school and a star. Test formats: 4-option multiple choice, true or false with "Explain", always / sometimes / never.
Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, choices, pick, W, TF, wq, Wm, calc, nc, lines,
                        route, facing_row, before_after, row_of, rect_parts)
from defs._k_w09 import trk

LR = choices(["left", "right"])
FB = choices(["forwards", "backwards"])


def describe():
    """the route frame: move, turn, move (3 short rows)."""
    return fr("Move {B} squares. " + pick("left", "right") + " turn. Move {B} squares.")


WARM4 = [
    calc("12 − 5 =", "7", "Subtract within 20", "fluency"),
    Wm(wq("Circle the word. The star is ___ the tree.", nc(route(3, 1, None, None, {(0, 0): "star", (2, 0): "tree"}, s=80))) + choices(["left of", "right of"]),
       "left of", "Is the star left of or right of the tree?", "Position", "last week"),
    Wm(wq("Count in 10s.", trk([10, 20, 30, None, None], cell=64, h=60, fs=30)), "40, 50", "Count in 10s: 10, 20, 30, ___, ___", "Count in 10s", "last term"),
    Wm(wq("Circle the turn.", before_after("arrow", "up", "down", s=90)) + choices(["quarter", "half", "full"]), "half",
       "The arrow turns from up to down. Quarter, half or full turn?", "Turns", "last week"),
]

L = dict(
    id="G1_Describe_movement_and_turns", warm_h=30, check_h=46,
    tools=["grid", "clock", "position"],
    grade="Grade 1",
    title="Describe movement and turns",
    ican="I can describe a route: how many squares, which way, and the turns.",
    ccss="K.G.A.1",
    wrm="WRM Year 2 · Summer Block 4 · Step 4",
    prereq=[
        dict(q=wq("How many squares does it move?", route(5, 1, (0, 0, "right"), [(1, 0), (2, 0), (3, 0)], s=64), "{B} squares"), a="3 squares",
             slide="How many squares does the token move?"),
        dict(q=wq("Circle the turn.", before_after("arrow", "up", "right", cw=True, s=80)) + choices(["quarter", "half"]), a="quarter",
             slide="The arrow turns clockwise from up to right. Is it a quarter turn or a half turn?"),
        dict(q=wq("Circle the arrow that points left.", facing_row(["right", "left"], s=80)) + choices(["A", "B"]), a="B",
             slide="Which arrow points left: A or B?"),
    ],
    intro=dict(
        vocab=[("forwards", "the way it faces"), ("backwards", "the way behind it"), ("route", "the way it goes, in order")],
        svg=route(4, 3, (0, 2, "right"), [(1, 2), (2, 2), (2, 1), (2, 0)], {(2, 0): "house"}, s=70),
        rule="Forwards is the way the token faces. A left turn is a quarter turn counterclockwise. A right turn is a quarter turn clockwise.",
        stem="First it moves ___ squares forwards. Then it turns ___. Then it moves ___ squares forwards.",
    ),
    ido=[
        dict(prompt="Trace the route. Complete the route to the house.", wide=True, work=vis(W(route(4, 4, (0, 3, "right"), [(1, 3), (2, 3), (2, 2), (2, 1), (2, 0)], {(2, 0): "house"}, s=62))) + describe(), a="2 squares forwards, turn left, 3 squares forwards",
             notes="The token faces right, so forwards is right: 2 squares. To face up it turns left (a quarter turn counterclockwise). Then 3 squares forwards."),
        dict(prompt="Draw the route. 1. Move 1 square forwards. 2. Turn left. 3. Move 2 squares forwards.",
             svg=route(4, 3, (0, 2, "right"), None, {(3, 0): "tree"}, s=72, write=True), a="right 1 square to the 2nd square, then up 2 squares to the top row (2nd column)",
             notes="Face it first. Forwards is right: 1 square. Turn left: now it faces up. Move 2 squares up. Draw the arrow at the end."),
    ],
    wedo=[
        dict(prompt="The token faces up. It moves 1 square down. Circle the word.", svg=route(1, 3, (0, 1, "up"), [(0, 2)], s=80),
             work=fr("It moves 1 square:") + FB, a="backwards", notes="It faces up, so forwards is up. It moved down: that is backwards."),
        dict(prompt="The token does a quarter turn clockwise. Circle the same turn.", svg=before_after("arrow", "up", "right", cw=True, s=100),
             work=choices(["turn left", "turn right"]), a="turn right", notes="A quarter turn clockwise ends facing right: a right turn."),
        dict(prompt="Trace the route. Complete the route to the school.", wide=True, work=vis(W(route(4, 3, (0, 2, "up"), [(0, 1), (0, 0), (1, 0), (2, 0), (3, 0)], {(3, 0): "school"}, s=66))) + describe(), a="2 squares forwards, turn right, 3 squares forwards",
             notes="It faces up: 2 squares forwards. To face the school it turns right. Then 3 squares forwards."),
        dict(prompt="Always, sometimes or never? 2 quarter turns left make a half turn.", svg=row_of([before_after("arrow", "up", "left", s=80), before_after("arrow", "left", "down", s=80)], 40),
             work=choices(["always", "sometimes", "never"]), a="always", notes="Turn left, then left again: up, left, down. That is a half turn every time."),
    ],
    youdo=[
        dict(stars=1, prompt="How many squares does the token move forwards?", svg=route(5, 1, (0, 0, "right"), [(1, 0), (2, 0), (3, 0)], s=70),
             work=fr("It moves {B} squares forwards."), a="3"),
        dict(stars=1, prompt="The token faces up. It turns right. Circle the token after.", svg=facing_row(["up", "right", "down", "left"], s=70),
             work=choices(["A", "B", "C", "D"]), a="B (it faces right)"),
        dict(stars=1, prompt="The token faces left. It moves to the right. Circle the word.", svg=route(4, 1, (2, 0, "left"), [(3, 0)], s=80),
             work=fr("It moves:") + FB, a="backwards"),
        dict(stars=2, prompt="Trace the route. Complete the route to the tree.", wide=True, work=vis(W(route(3, 2, (0, 1, "up"), [(0, 0), (1, 0), (2, 0)], {(2, 0): "tree"}, s=80))) + describe(), a="1 square forwards, turn right, 2 squares forwards"),
        dict(stars=2, prompt="Draw the route to the star. 1. Move 2 squares forwards. 2. Turn right. 3. Move 3 squares forwards.",
             svg=route(4, 4, (0, 3, "up"), None, {(3, 1): "star"}, s=66, write=True), a="up 2 squares, then right 3 squares to the star"),
        dict(stars=2, prompt="True or false? A quarter turn clockwise is the same as a right turn.", svg=before_after("arrow", "up", "right", cw=True, s=90),
             work=TF, a="True"),
        dict(stars=3, prompt="Trace the route. Write the route to the house.", wide=True, work=vis(W(route(4, 3, (0, 2, "right"), [(1, 2), (2, 2), (2, 1), (2, 0)], {(2, 0): "house"}, s=70))) + describe(), a="2 squares forwards, turn left, 2 squares forwards"),
        dict(stars=3, prompt="Tiny says: “Turn left. Move 2 squares forwards. Turn right. Move 2 squares forwards.” Does Tiny get to the house? Explain.",
             svg=route(4, 3, (0, 2, "right"), None, {(2, 0): "house"}, s=70), work=choices(["yes", "no"]) + fr("I know because ___.") + lines(1),
             a="Yes. Turn left: face up. 2 squares up. Turn right: face right. 2 squares right. That is the house."),
    ],
    exit=[
        dict(wide=True, prompt="A left turn is the same as a quarter turn ___. Circle the word.", svg=before_after("arrow", "up", "left", s=90),
             work=choices(["clockwise", "counterclockwise"]), a="counterclockwise"),
        dict(wide=True, prompt="Trace the route. Complete the route to the star.", work=vis(W(route(4, 3, (0, 2, "up"), [(0, 1), (1, 1), (2, 1), (3, 1)], {(3, 1): "star"}, s=66))) + describe(), a="1 square forwards, turn right, 3 squares forwards"),
    ],
)
L["student_intro"] = "In this lesson we will describe a route. We count squares and say the turns."
finish_warm(L, WARM4, "Give cubes for box 1, real objects for box 2, a hundred square for box 3 and a paper arrow for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 4 · Describe movement and turns"
L["guide_url"] = "https://drive.google.com/file/d/1oszhFhyNPiirsowlLcsVwHIgUsWUHHnW/view"
L["guide"] = guide(
    one="A route is moves and turns in order: “First it moves ___ squares forwards, then it turns ___, then it moves ___ squares forwards.”",
    dnm="forwards is the way the TOKEN faces, not the way you face. Left turn = quarter turn counterclockwise; right turn = quarter turn clockwise.",
    model="A token with an arrow on a grid mat: move it, turn it, move it, keeping the arrow showing which way it faces.",
    avoid="Coordinates, compass points, degrees. Counting grid lines instead of squares.",
    strands=["subtract within 20 (fluency)", "position (last week)", "count in 10s (last term)", "turns (last week)"],
    checks=["3 squares.", "Up to right is a quarter turn.", "The arrow that points left."],
    gate="if students read directions from their own view, stop: turn a toy on the grid mat and ask “Which way is it facing?” before every move.",
    vocab=[("forwards", "the way it faces"), ("backwards", "the way behind it"), ("route", "the way it goes, in order")],
    words=["“How many squares, and which way?”", "“Which way is it facing? That way is forwards.”", "“First … then … then: say the route in order.”",
           "“A left turn is a quarter turn counterclockwise.”"],
    routine="Face it, move and count the squares, turn, move, say the route.",
    route=["Say the move: how many squares, which way.", "Check the facing: it decides forwards and backwards.", "Say a route in order: first, then.",
           "Follow a route on the grid; draw the arrow at the end.", "Link the words: left = quarter turn counterclockwise.", "Reason: write your own route; is there another way?"],
    ido_watch=["<b>Ignores the facing:</b> “Which way is the token facing first?”", "<b>Counts lines, not squares:</b> “Count each square it lands on.”"],
    talk="Partner A moves the token. Partner B says the route. Swap.",
    wedo_watch=["<b>Mixes up left and right:</b> use the L-hand and the clock: left = counterclockwise.", "<b>Says “up” instead of forwards:</b> “Use our words: forwards, backwards, turn left, turn right.”"],
    stuck="Forced choice: “Forwards or backwards? Left or right?” Then turn a real token to check.",
    indep="Check every student's first ★ problem within 2 minutes. Give a counter with an arrow to push on the grid. Read each question aloud.",
    skip="Protect: a move (count + forwards) and one turn, in order. Leave writing your own route and Tiny's other way until following a route is secure.",
    exits=["Counterclockwise: links a left turn to a clock turn.", "1, right, 3: describes a route in order."],
    show="Show a token facing up that moves down. “Is that forwards or backwards? How do you know?”",
    stems="“First it moves ___ squares forwards.” “Then it turns left / right.” “Then it moves ___ squares forwards.”",
    support="A grid mat, a token with an arrow, a clock face, the L-hand card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: forwards, backwards, route.",
                      point="Forwards depends on where the token faces. A route puts moves and turns in order.",
                      ell="Walk it: face the door, “forwards” (step), “backwards” (step back). Turn left, turn right. Students echo each word.",
                      student="“First it moves 2 squares forwards. Then it turns left.” Rehearse: choral, partner, on your own.",
                      tier2="Use floor tiles as a big grid. A student is the token: walk the route, say each step.",
                      watch="Students who say “up” and “down”. Response: “Which way is it facing? Say forwards or backwards.”")

G = lambda c=6, r=6: {"k": "grid", "cols": c, "rows": r}
CL = lambda t="12:00", to=None: {"k": "clock", "time": t, **({"to": to} if to else {})}
attach(L, {
    "prereq": [
        N("In this problem we count squares.", "Count each square the token moves into: 3.", ["Put a finger on the token.", "Count each square: 1, 2, 3.", "Write 3."],
          "Frame: “It moves 3 squares.”", "Push a counter square by square.", "Counting 4 (the start square). Response: “Count only the squares it moves into.”", tools=[G(5, 1)]),
        N("In this problem we name a turn.", "Up to right is a quarter of the way round, like 12 to 3 on a clock.", ["Start up.", "End right.", "A quarter of the way round: circle quarter."],
          "Point the way first.", "Turn a pencil on a clock face.", "Circling half. Response: “Is it facing the opposite way?”", tools=[CL("12:00", "3:00")]),
        N("In this problem we find left.", "Left is the side of the L-hand.", ["Hold up the L-hand.", "Find the arrow that way.", "Circle B."], "Frame: “B points left.”",
          "Point left with the whole arm.", "Circling A. Response: “Which hand makes the L?”",
          stuck="Gate: if students use their own view, turn a toy on the mat and ask which way it faces.", tools=[{"k": "position", "obj": "car"}]),
    ],
    "ido": [
        N("In this problem we describe a route.", "Forwards is the way it faces; the turn changes the facing.", ["It faces right: 2 squares forwards.", "Turn left to face up.", "3 squares forwards."],
          "Point the facing arrow, then say the move.", "Walk the route with a token on a grid mat.", "Saying “turn right”. Response: “Which way does it face after the turn: up. Left or right?”",
          say="“Which way is it facing? That way is forwards.”", student="“First it moves 2 squares forwards. Then it turns left.”", tools=[G(4, 4)]),
        N("In this problem we follow a route.", "Do 1 step at a time; the turn changes which way forwards is.", ["Forwards 1: right 1 square.", "Turn left: face up.", "Forwards 2: up 2 squares.", "Draw the arrow."],
          "Read 1 step, do it, then the next.", "Push a token on the grid; tick each step.", "Moving left after “turn left”. Response: “A turn does not move. It changes the facing.”", tools=[G(4, 3)]),
    ],
    "wedo": [
        N("In this problem we find backwards.", "It faces up, but it moved down: backwards.", ["Look at the arrow: up.", "It moved down.", "Circle backwards."], "Frame: “It moves 1 square backwards.”",
          "Walk backwards 1 step.", "Circling forwards (it moved). Response: “Which way does it face?”", tools=[G(1, 3)]),
        N("In this problem we link turns.", "A quarter turn clockwise ends facing right: a right turn.", ["Start up.", "Quarter turn clockwise: right.", "Circle turn right."],
          "Frame: “A right turn is a quarter turn clockwise.”", "Turn your body: face the board, then turn right.", "Circling turn left. Response: “Which way do clock hands go?”", tools=[CL("12:00", "3:00")]),
        N("In this problem we describe a route.", "Up 2, turn right, along 3.", ["It faces up: 2 squares.", "Turn right.", "3 squares forwards."], "Partner A traces, B says.",
          "Walk it on a grid mat.", "Writing 3 for the first move (counts the start square). Response: “Count the squares it moves into.”", tools=[G(4, 3)]),
        N("In this problem we test an idea.", "Left then left again: up, left, down. That is a half turn every time.", ["Turn left once.", "Turn left again.", "It faces the opposite way: always."],
          "Frame: “It is always true because ___.”", "Turn your body twice.", "Saying sometimes. Response: “Try it from a different start.”", reveals="Combines 2 turns into 1.", tools=[CL("12:00", "6:00")]),
    ],
    "youdo": [
        N("In this problem we count squares.", "Count each square it moves into: 3.", ["Finger on the token.", "Count 1, 2, 3.", "Write 3."], "Frame: “It moves 3 squares forwards.”",
          "Push a counter.", "Writing 4. Response: “Do not count the start.”", tell="“Count the squares it moves into.”", tools=[G(5, 1)]),
        N("In this problem the token turns right.", "Right is a quarter turn clockwise: up becomes right.", ["Start up.", "Turn right.", "Circle B."], "Frame: “It faces right.”",
          "Turn your body right.", "Circling D. Response: “Which hand makes the L? Right is the other one.”", tell="“Right turn: the way clock hands go.”", tools=[CL("12:00", "3:00")]),
        N("In this problem the token faces left.", "It faces left but moves right: backwards.", ["Look at the arrow: left.", "It moves right.", "Circle backwards."], "Frame: “It moves backwards.”",
          "Walk it with a toy.", "Circling forwards. Response: “Which way does it face?”", tell="“Look at the arrow first.”", tools=[G(4, 1)]),
        N("In this problem we describe a route.", "Up 1, turn right, along 2.", ["It faces up: 1 square.", "Turn right.", "2 squares forwards."], "Frame: “First it moves 1 square forwards.”",
          "Trace with a finger.", "Circling left. Response: “After the turn it faces right.”", tell="“Face it first. Then count.”", tools=[G(4, 4)]),
        N("In this problem we draw a route.", "Follow 1 step at a time: up 2, turn right, along 3.", ["Forwards 2: up.", "Turn right.", "Forwards 3: to the star."], "Read 1 step at a time.",
          "Push a token; tick each step.", "Going left. Response: “A right turn is clockwise.”", tell="“Check: do you reach the star?”", tools=[G(4, 4)]),
        N("In this problem we test an idea.", "A quarter turn clockwise from up ends right, like a right turn: true.", ["Turn a quarter clockwise.", "Turn right.", "Same: True."],
          "Frame: “It is true because ___.”", "Turn a pencil on a clock.", "Circling False. Response: “Try both. Where do they face?”", tell="“Try it with your body.”", tools=[CL("12:00", "3:00")]),
        N("In this problem we write a route.", "Right 2, turn left, up 2.", ["It faces right: 2 squares.", "Turn left: face up.", "2 squares forwards."], "Frame: “First ___. Then ___.”",
          "Walk it on a grid mat.", "Writing 3 (counts the house square twice). Response: “Count each square once.”", tell="“Say each step out loud.”",
          reveals="Plans a route. Skip if overloaded.", tools=[G(4, 3)]),
        N("In this problem we check another way.", "Turn left first: up 2, turn right, along 2: it is the house.", ["Turn left: face up.", "2 squares up.", "Turn right: 2 squares along.", "Yes."],
          "Frame: “Yes, because it ends at the house.”", "Walk Tiny's route with a token.", "Saying no (a different route). Response: “Try it. Where does it end?”",
          tell="“Do each step. Where does it end?”", reveals="Sees 2 routes to one place. Skip if overloaded.", tools=[G(4, 3)]),
    ],
    "exit": [
        N("In this problem we link left to a clock turn.", "Left = quarter turn counterclockwise.", ["Start up, end left.", "Circle counterclockwise."], "Read the words aloud.",
          "Read aloud; no prompting.", "Circling clockwise. Note it.", reveals="Links left and right to clock turns."),
        N("In this problem we describe a route.", "1, right, 3.", ["Facing up: 1 square.", "Turn right.", "3 squares."], "Read the frame aloud.", "Read aloud.",
          "Writing left. Note it for tomorrow.", reveals="Describes moves and a turn in order."),
    ],
})
finish(L)

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def GMR(cols, rows, start, goal=None, rt=None, item=None):
    """the grid map tool set up like the sheet's grid: squares (col, row) with row 0 at the top -> [x, y] from the bottom left;
    start = (col, row, facing); rt = the route words (Follow the route button)."""
    xy = lambda c, r: [c, rows - 1 - r]
    d = {"k": "gridmap", "cols": cols, "rows": rows, "start": xy(start[0], start[1]), "face": start[2], "mode": "turns", "char": "arrow"}
    if goal: d["goal"] = xy(*goal)
    if goal and item: d["items"] = [xy(*goal) + [item]]
    if rt: d["route"] = rt
    return d


def add_support(L, sups):
    """rebuild each remembered note (defs._yb18.G) with its support card. A note whose tools were only blank grid paper
    gets the card's pre-loaded tools instead; a note with no tools gets them too."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            kw["support"] = s
            old = kw.get("tools") or []
            if all(t.get("k") == "grid" for t in old): kw["tools"] = s["tools"]
            p["guide"] = gd(**kw)


MAT = "Use a floor grid (tape or tiles). A student is the token and holds an arrow card."
TOK = "Push a token with an arrow on a grid mat."


def RT(steps, say, tool):
    """support card for a route: steps = the route in words."""
    return S([MAT, "Face the way the arrow shows.", *steps], ["Copy the grid.", "Draw an arrow for each square moved.", "Draw a small curved arrow for each turn."], say, [tool])


add_support(L, {
    "prereq": [
        S([TOK, "Push it 1 square at a time: say 1, 2, 3."], ["Draw 3 arrows, one in each new square."], "“We count the squares it moves into: 3.”", [GMR(5, 1, (0, 0, "right"), (3, 0), "3 forwards")]),
        S(["Hold an arrow card pointing up.", "Turn it a quarter of the way round, clockwise: right.", "Show the same turn on a clock: 12 to 3."], ["Draw the arrow before and after.", "Shade a quarter of a circle."],
          "“Up to right is a quarter turn.”", [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, CL("12:00", "3:00")]),
        S(["Hold up the L-hand.", "Put arrow cards on the table.", "Match the arrow that points to the L."], ["Draw an L next to the left arrow."], "“B points left.”",
          [{"k": "turns", "start": "left"}]),
    ],
    "ido": [
        RT(["Move 2 squares forwards (right).", "Turn left: now face up.", "Move 3 squares forwards (up)."], "“First 2 forwards. Then turn left. Then 3 forwards.”",
           GMR(4, 4, (0, 3, "right"), (2, 0), "2 forwards, turn left, 3 forwards", "house")),
        RT(["Move 1 square forwards.", "Turn left: face up.", "Move 2 squares forwards."], "“A turn does not move the token. It changes the way it faces.”",
           GMR(4, 3, (0, 2, "right"), None, "1 forwards, turn left, 2 forwards")),
    ],
    "wedo": [
        S([MAT, "Face up the room.", "Step 1 square back: backwards."], ["Draw the token facing up.", "Draw 1 arrow down: backwards."], "“It faces up and moves down: backwards.”",
          [GMR(1, 3, (0, 1, "up"), (0, 2), "1 backwards")]),
        S(["Stand facing the board.", "Do a quarter turn the way clock hands go.", "Now you face right: a right turn."], ["Draw the arrow up, then right.", "Draw a clockwise curve."],
          "“A quarter turn clockwise is a right turn.”", [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}]),
        RT(["Move 2 squares forwards (up).", "Turn right: face right.", "Move 3 squares forwards."], "“First 2 forwards. Then turn right. Then 3 forwards.”",
           GMR(4, 3, (0, 2, "up"), (3, 0), "2 forwards, turn right, 3 forwards", "school")),
        S(["Face the board.", "Turn left. Turn left again.", "You face the back: a half turn."], ["Draw up, then left, then down.", "Shade half a circle."], "“2 quarter turns make a half turn, every time.”",
          [{"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise", "end": True}]),
    ],
    "youdo": [
        S([TOK, "Push it 1 square at a time: 1, 2, 3."], ["Draw 3 arrows in the new squares."], "“3 squares forwards.”", [GMR(5, 1, (0, 0, "right"), (3, 0), "3 forwards")]),
        S(["Face the board.", "Turn right (clockwise).", "Point the way you face: right."], ["Draw the arrow up, then right."], "“Up, turn right: it faces right. B.”",
          [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}]),
        S([MAT, "Face the left wall.", "Step 1 square to the right: you step back."], ["Draw the token facing left.", "Draw 1 arrow right."], "“It faces left and moves right: backwards.”",
          [GMR(4, 1, (2, 0, "left"), (3, 0), "1 backwards")]),
        RT(["Move 1 square forwards (up).", "Turn right.", "Move 2 squares forwards."], "“1 forwards, turn right, 2 forwards.”",
           GMR(3, 2, (0, 1, "up"), (2, 0), "1 forwards, turn right, 2 forwards", "tree")),
        RT(["Move 2 squares forwards (up).", "Turn right.", "Move 3 squares forwards."], "“Do 1 step at a time. Check: you reach the star.”",
           GMR(4, 4, (0, 3, "up"), (3, 1), "2 forwards, turn right, 3 forwards")),
        S(["Turn an arrow card a quarter clockwise.", "Turn another arrow card right.", "Both face right."], ["Draw both turns.", "They end the same."], "“A quarter turn clockwise is a right turn: True.”",
          [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}]),
        RT(["Move 2 squares forwards (right).", "Turn left: face up.", "Move 2 squares forwards."], "“2 forwards, turn left, 2 forwards.”",
           GMR(4, 3, (0, 2, "right"), (2, 0), "2 forwards, turn left, 2 forwards", "house")),
        RT(["Turn left: face up.", "Move 2 squares forwards.", "Turn right. Move 2 squares forwards."], "“Tiny ends at the house too. There can be 2 routes.”",
           GMR(4, 3, (0, 2, "right"), (2, 0), "turn left, 2 forwards, turn right, 2 forwards", "house")),
    ],
    "exit": [
        S(["Face the board.", "Turn left: the way opposite to clock hands."], ["Draw the arrow up, then left.", "Draw a counterclockwise curve."], "“A left turn is a quarter turn counterclockwise.”",
          [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}]),
        RT(["Move 1 square forwards (up).", "Turn right.", "Move 3 squares forwards."], "“1 forwards, turn right, 3 forwards.”",
           GMR(4, 3, (0, 2, "up"), (3, 1), "1 forwards, turn right, 3 forwards")),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we take 5 from 12.", steps=["Start at 12.", "Take away 2 to get to 10.", "Take away 3 more: 7."],
        point="We split 5 into 2 and 3 so we stop at 10: 12 − 2 = 10, 10 − 3 = 7.", ell="Frame: “12 − 5 = 7.”", tier2="Give 2 ten frames.",
        watch="Writing 17. Response: “Take away makes it smaller.”", tools=[{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}],
        support=S(["Show 12: a full ten frame and 2.", "Take away the 2, then 3 from the full frame.", "Count the rest: 7."], ["Draw 12 dots.", "Cross out 5."], "“12 take away 2 is 10. 10 take away 3 is 7.”",
                  [{"k": "tenframe", "count": 10, "count2": 2}])),
    _gd(intro="In this box we find left of.", steps=["Find the tree.", "Look at the star.", "The star is on the L-hand side: left of."],
        point="Left of means on the left side, the side of the L-hand.", ell="Frame: “The star is left of the tree.”", tier2="Use real objects.",
        watch="Circling right of. Response: “Make your L.”", tools=[{"k": "position", "obj": "ball"}],
        support=S(["Put a toy star and a toy tree on the table like the picture.", "Hold up the L-hand.", "The star is on the L side."], ["Draw the star and the tree.", "Write L under the star."],
                  "“The star is left of the tree.”", [{"k": "position", "obj": "ball"}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 10, 20, 30.", "Add 10: 40.", "Add 10: 50."],
        point="Each step adds 1 ten, so the tens digit goes up by 1.", ell="Choral count in 10s.", tier2="Give ten rods.",
        watch="Writing 31. Response: “Add 10, not 1.”", tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}],
        support=S(["Lay 5 ten rods.", "Count in 10s: 10 to 50."], ["Draw 5 long sticks."], "“30, then 40, then 50.”", [{"k": "bundles", "tens": 5, "ones": 0}])),
    _gd(intro="In this box we name the turn.", steps=["Start: the arrow points up.", "End: it points down.", "Opposite way: a half turn."],
        point="Up to down is half of the way round, so it is a half turn.", ell="Frame: “It is a half turn.”", tier2="Turn a paper arrow.",
        watch="Circling quarter. Response: “Does it face the opposite way?”", tools=[{"k": "turns", "start": "up", "turn": "half", "end": True}],
        support=S(["Stand facing the board.", "Turn until you face the back wall: half a turn."], ["Draw the arrow up and down.", "Shade half a circle."], "“Up to down is a half turn.”",
                  [{"k": "turns", "start": "up", "turn": "half", "end": True}, CL("12:00", "6:00")])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 12, "parts": [5, "?"], "answer": 7}],
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "classroom", "ask": "Is the star left of or right of the tree?", "hide": True}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}, {"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 30, "b": 20, "op": "+", "cols": ["T", "O"]}],
        [{"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "clock", "time": "12:00", "to": "6:00"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
    ],
    "prereq": [
        [{"k": "gridmap", "cols": 5, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [3, 0], "route": "3 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "left", "mode": "turns"}, {"k": "turns", "start": "left"}, {"k": "placescene", "scene": "classroom", "ask": "Which arrow points left: A or B?", "hide": True}],
    ],
    "ido": [
        [{"k": "gridmap", "cols": 4, "rows": 4, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [2, 3], "items": [[2, 3, "house"]], "route": "2 forwards, turn left, 3 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "route": "1 forwards, turn left, 2 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}],
    ],
    "wedo": [
        [{"k": "gridmap", "cols": 1, "rows": 3, "start": [0, 1], "face": "up", "mode": "turns", "char": "arrow", "goal": [0, 0], "route": "1 backwards"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [3, 2], "items": [[3, 2, "school"]], "route": "2 forwards, turn right, 3 forwards"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}, {"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
    ],
    "youdo": [
        [{"k": "gridmap", "cols": 5, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [3, 0], "route": "3 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "gridmap", "cols": 4, "rows": 1, "start": [2, 0], "face": "left", "mode": "turns", "char": "arrow", "goal": [3, 0], "route": "1 backwards"}, {"k": "turns", "start": "left", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "cols": 3, "rows": 2, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [2, 1], "items": [[2, 1, "tree"]], "route": "1 forwards, turn right, 2 forwards"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "cols": 4, "rows": 4, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [3, 2], "route": "2 forwards, turn right, 3 forwards"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [2, 2], "items": [[2, 2, "house"]], "route": "2 forwards, turn left, 2 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [2, 2], "items": [[2, 2, "house"]], "route": "turn left, 2 forwards, turn right, 2 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}],
    ],
    "exit": [
        [{"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [3, 1], "route": "1 forwards, turn right, 3 forwards"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}),
        ({"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "classroom", "ask": "Is the star left of or right of the tree?", "hide": True}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}),
        ({"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}),
    ],
    "prereq": [
        ({"k": "gridmap", "cols": 5, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [3, 0], "route": "3 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}),
        ({"k": "clock", "time": "12:00", "to": "3:00"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}),
        ({"k": "turns", "start": "left"}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "left", "mode": "turns"}),
    ],
    "ido": [
        ({"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 4, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [2, 3], "items": [[2, 3, "house"]], "route": "2 forwards, turn left, 3 forwards"}),
        ({"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "route": "1 forwards, turn left, 2 forwards"}),
    ],
    "wedo": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 1, "rows": 3, "start": [0, 1], "face": "up", "mode": "turns", "char": "arrow", "goal": [0, 0], "route": "1 backwards"}),
        ({"k": "clock", "time": "12:00", "to": "3:00"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [3, 2], "items": [[3, 2, "school"]], "route": "2 forwards, turn right, 3 forwards"}),
        ({"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
    ],
    "youdo": [
        ({"k": "gridmap", "cols": 5, "rows": 1, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [3, 0], "route": "3 forwards"}, {"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}),
        ({"k": "clock", "time": "12:00", "to": "3:00"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}),
        ({"k": "turns", "start": "left", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 1, "start": [2, 0], "face": "left", "mode": "turns", "char": "arrow", "goal": [3, 0], "route": "1 backwards"}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 3, "rows": 2, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [2, 1], "items": [[2, 1, "tree"]], "route": "1 forwards, turn right, 2 forwards"}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 4, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [3, 2], "route": "2 forwards, turn right, 3 forwards"}),
        ({"k": "clock", "time": "12:00", "to": "3:00"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}),
        ({"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [2, 2], "items": [[2, 2, "house"]], "route": "2 forwards, turn left, 2 forwards"}),
        ({"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "right", "mode": "turns", "char": "arrow", "goal": [2, 2], "items": [[2, 2, "house"]], "route": "turn left, 2 forwards, turn right, 2 forwards"}),
    ],
    "exit": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "gridmap", "cols": 4, "rows": 3, "start": [0, 0], "face": "up", "mode": "turns", "char": "arrow", "goal": [3, 1], "route": "1 forwards, turn right, 3 forwards"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 5 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left of', 'right of'], answer='left of', correct_when='Shows left of: left of', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 40 and 50 (or holds up the cards): 40, 50', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'jumps': [[30, 40, '+10'], [40, 50, '+10']]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['quarter', 'half', 'full'], answer='half', correct_when='Points to or taps half: half', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'end': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many squares on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 squares', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'arrow', 'goal': [3, 0], 'route': '3 forwards'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['quarter', 'half'], answer='quarter', correct_when='Points to or taps quarter: quarter', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'up', 'mode': 'turns'}),
        dict(mode='point', prompt='Point to the arrow that points left.', at=2, correct_when='Points to B', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'left', 'mode': 'turns'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='left', correct_when='Shows left: 2 squares forwards, turn left, 3 squares forwards', tool={'k': 'gridmap', 'cols': 4, 'rows': 4, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'arrow', 'goal': [2, 3], 'items': [[2, 3, 'house']], 'route': '2 forwards, turn left, 3 forwards'}),
        dict(mode='build', prompt='Follow the steps with a counter on the grid.', correct_when='Builds it: right 1 square to the 2nd square, then up 2 squares to the top row (2nd column)', tool={'k': 'gridmap', 'cols': 4, 'rows': 3, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'arrow', 'route': '1 forwards, turn left, 2 forwards'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['forwards', 'backwards'], answer='backwards', correct_when='Shows backwards: backwards', tool={'k': 'gridmap', 'cols': 1, 'rows': 3, 'start': [0, 1], 'face': 'up', 'mode': 'turns', 'char': 'arrow', 'goal': [0, 0], 'route': '1 backwards'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['turn left', 'turn right'], answer='turn right', correct_when='Points to or taps turn right: turn right', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'up', 'mode': 'turns'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='right', correct_when='Shows right: 2 squares forwards, turn right, 3 squares forwards', tool={'k': 'gridmap', 'cols': 4, 'rows': 3, 'start': [0, 0], 'face': 'up', 'mode': 'turns', 'char': 'arrow', 'goal': [3, 2], 'items': [[3, 2, 'school']], 'route': '2 forwards, turn right, 3 forwards'}),
        dict(mode='hold_up', card='word', prompt='Show always, sometimes or never.', choices=['always', 'sometimes', 'never'], answer='always', correct_when='Shows always: always', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'up', 'mode': 'turns'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many squares on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'arrow', 'goal': [3, 0], 'route': '3 forwards'}),
        dict(mode='point', prompt='Point to the token after.', at=2, correct_when='Points to B (it faces right)', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'up', 'mode': 'turns'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['forwards', 'backwards'], answer='backwards', correct_when='Shows backwards: backwards', tool={'k': 'gridmap', 'cols': 4, 'rows': 1, 'start': [2, 0], 'face': 'left', 'mode': 'turns', 'char': 'arrow', 'goal': [3, 0], 'route': '1 backwards'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='right', correct_when='Shows right: 1 square forwards, turn right, 2 squares forwards', tool={'k': 'gridmap', 'cols': 3, 'rows': 2, 'start': [0, 0], 'face': 'up', 'mode': 'turns', 'char': 'arrow', 'goal': [2, 1], 'items': [[2, 1, 'tree']], 'route': '1 forwards, turn right, 2 forwards'}),
        dict(mode='build', prompt='Follow the steps with a counter on the grid.', correct_when='Builds it: up 2 squares, then right 3 squares to the star', tool={'k': 'gridmap', 'cols': 4, 'rows': 4, 'start': [0, 0], 'face': 'up', 'mode': 'turns', 'char': 'arrow', 'goal': [3, 2], 'route': '2 forwards, turn right, 3 forwards'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'up', 'mode': 'turns'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='left', correct_when='Shows left: 2 squares forwards, turn left, 2 squares forwards', tool={'k': 'gridmap', 'cols': 4, 'rows': 3, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'arrow', 'goal': [2, 2], 'items': [[2, 2, 'house']], 'route': '2 forwards, turn left, 2 forwards'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does Tiny get to the house?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Turn left: face up. 2 squares up. Turn right: face right. 2 squares right. That is the house.', tool={'k': 'gridmap', 'cols': 4, 'rows': 3, 'start': [0, 0], 'face': 'right', 'mode': 'turns', 'char': 'arrow', 'goal': [2, 2], 'items': [[2, 2, 'house']], 'route': 'turn left, 2 forwards, turn right, 2 forwards'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['clockwise', 'counterclockwise'], answer='counterclockwise', correct_when='Shows counterclockwise: counterclockwise', tool={'k': 'gridmap', 'size': 5, 'start': [2, 2], 'face': 'up', 'mode': 'turns'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left', 'right'], answer='right', correct_when='Shows right: 1 square forwards, turn right, 3 squares forwards', tool={'k': 'gridmap', 'cols': 4, 'rows': 3, 'start': [0, 0], 'face': 'up', 'mode': 'turns', 'char': 'arrow', 'goal': [3, 1], 'route': '1 forwards, turn right, 3 forwards'}),
    ],
})
