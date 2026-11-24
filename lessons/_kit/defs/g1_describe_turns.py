"""Grade 1 · Describe turns.
Sources: WRM Y2 Summer Block 4 (Position and direction) Step 3 teaching slides and its Guide D teaching guide
(Curriculum Hub). A turn has 2 parts: how far it goes round (quarter, half, three-quarter, full) and which way
(clockwise, counterclockwise: US words, never "anticlockwise"). No degrees, no "right angle", no left / right turns yet.
Pictures are our own: an arrow, a pencil, a lollipop and a car before and after a turn, turn dials (the part of a
full turn shaded) and clock faces with the turn direction. Test formats: 4-option multiple choice, true or false with
"Explain", circle the words. Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, pick, choices, TF, wq, Wm, calc, nc, lines,
                        labeled, mc, before_after, turn_dial, clock_dir, facing_row, turned, row_of, rect_parts_, upright)  # noqa: F401
from defs._k_w09 import trk

SIZE = choices(["full", "half", "quarter"])
WAY = choices(["clockwise", "counterclockwise"])


def sent(size, way):
    """2 whole turns to choose from (how far and which way together)."""
    return choices([f"{size[0]} turn {way[0]}", f"{size[1]} turn {way[1]}"])


WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    Wm(wq("Circle the word.", row_of([upright("arrow", 120), upright("car", 120)], 40)) + fr("The arrow is ___ the car.") + choices(["left of", "right of"]),
       "left of", "Is the arrow left of or right of the car?", "Position", "last week"),
    Wm(wq("What part is shaded?", rect_parts_([1, 1, 1, 1], shaded=(0, 1, 2), w=260, h=90)) + choices(["1 quarter", "3 quarters"]), "3 quarters",
       "What part is shaded: 1 quarter or 3 quarters?", "Fractions", "last month"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None, None], cell=64, h=60, fs=30)), "20, 25", "Count in 5s: 5, 10, 15, ___, ___", "Count in 5s", "last term"),
]

L = dict(
    id="G1_Describe_turns", warm_h=30, check_h=46,
    tools=["clock", "position", "shapes2d"],
    grade="Grade 1",
    title="Describe turns",
    ican="I can describe a turn: how far it goes and which way.",
    ccss="K.G.A.1",
    wrm="WRM Year 2 · Summer Block 4 · Step 3",
    prereq=[
        dict(q=wq("Circle the shape cut in half.", labeled([turn_dial(2, r=54), rect_parts_([1, 1, 1, 1], w=150, h=110)], gap=40)) + choices(["A", "B"]),
             a="A", slide="Which shape is cut in half: A or B?"),
        dict(q=wq("Circle. The pencil is ___ the lollipop.", row_of([upright("pencil", 160), upright("lollipop", 160)], 50)) + choices(["left of", "right of"]),
             a="left of", slide="Is the pencil left of or right of the lollipop?"),
        dict(q=wq("Circle the time.", clock_dir(True, r=66, label=False)) + choices(["3 o'clock", "6 o'clock"]),
             a="3 o'clock", slide="What time is it: 3 o'clock or 6 o'clock?"),
    ],
    intro=dict(
        vocab=[("turn", "spin round on the spot"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
        svg=row_of([clock_dir(True, r=60, fs=22), clock_dir(False, r=60, fs=22)], 30),
        rule="Say 2 things: how far it turns (quarter, half, three-quarter, full) and which way (clockwise or counterclockwise).",
        stem="The ___ has completed a ___ turn ___.",
    ),
    ido=[
        dict(prompt="The arrow turns all the way round. Circle the turn.", svg=row_of([before_after("arrow", "up", "up", s=110), turn_dial(4, r=58)], 40),
             work=fr("It is a ___ turn.") + SIZE, a="full",
             notes="It goes all the way round and is back where it started. That is a full turn."),
        dict(prompt="Which way did the lollipop turn? Complete the sentence.", svg=before_after("lollipop", "up", "left", cw=False, s=110),
             work=sent(("quarter", "quarter"), ("clockwise", "counterclockwise")), a="a quarter turn counterclockwise",
             notes="It went a quarter of the way round. Check with the clock: the hands go the other way. Quarter turn counterclockwise."),
    ],
    wedo=[
        dict(prompt="The arrow does a half turn. Draw the arrow after.", svg=before_after("arrow", "up", None, s=100), a="the arrow points down",
             notes="A half turn goes halfway round. Now the arrow faces the opposite way: down."),
        dict(prompt="Complete the sentence.", svg=before_after("car", "up", "down", cw=False, s=110), work=sent(("half", "quarter"), ("counterclockwise", "counterclockwise")), a="a half turn counterclockwise",
             notes="Up to down is halfway round. The arrow shows counterclockwise."),
        dict(prompt="The pencil does a quarter turn clockwise. Draw the pencil after.", svg=before_after("pencil", "up", None, cw=True, s=110),
             a="the pencil points right", notes="Clockwise: the way the clock hands go. A quarter turn from up goes to the right."),
        dict(prompt="True or false? A half turn clockwise ends the same as a half turn counterclockwise. Explain.",
             svg=row_of([turn_dial(2, True, r=54, label="clockwise", fs=20), turn_dial(2, False, r=54, label="counterclockwise", fs=20)], 50),
             work=TF + fr("I know because ___.") + lines(1), a="True. Both half turns face the opposite way.",
             notes="Try both with a pencil. Each way, it ends pointing the opposite way. True."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the turn.", svg=before_after("arrow", "up", "down", s=110), work=fr("It is a ___ turn.") + SIZE, a="half"),
        dict(stars=1, prompt="Circle the way it turns.", svg=clock_dir(False, r=66, label=False), work=fr("It turns ___.") + WAY, a="counterclockwise"),
        dict(stars=1, prompt="The arrow does a full turn. Draw the arrow after.", svg=before_after("arrow", "right", None, s=110), a="the arrow points right (back where it started)"),
        dict(stars=2, prompt="Complete the sentence.", svg=before_after("lollipop", "up", "right", cw=True, s=110), work=sent(("half", "quarter"), ("clockwise", "clockwise")), a="a quarter turn clockwise"),
        dict(stars=2, prompt="The pencil does a half turn counterclockwise. Draw the pencil after.", svg=before_after("pencil", "up", None, s=110), a="the pencil points down"),
        dict(stars=2, prompt="The arrow points right. It does a quarter turn clockwise. Circle the arrow after.", svg=facing_row(["up", "right", "down", "left"], s=80),
             work=choices(["A", "B", "C", "D"]), a="C (down)"),
        dict(stars=3, prompt="Tiny says: “The car did a quarter turn clockwise.” Circle True or False. Explain.", svg=before_after("car", "up", "left", s=110),
             work=TF + fr("It is a quarter turn:") + WAY, a="False. It did a quarter turn counterclockwise (or a three-quarter turn clockwise)."),
        dict(stars=3, prompt="The lollipop did a quarter turn clockwise. Find another turn that ends the same way.", svg=before_after("lollipop", "up", "right", s=110),
             work=sent(("three-quarter", "quarter"), ("counterclockwise", "counterclockwise")), a="a three-quarter turn counterclockwise"),
    ],
    exit=[
        dict(wide=True, prompt="The arrow points up. It does a half turn. Circle the arrow after.", svg=facing_row(["up", "right", "down", "left"], s=72),
             work=choices(["A", "B", "C", "D"]), a="C (down)"),
        dict(wide=True, prompt="True or false? A half turn clockwise ends the same as a half turn counterclockwise.", work=TF, a="True"),
    ],
)
L["student_intro"] = "In this lesson we will describe turns. We say how far it turns and which way."
finish_warm(L, WARM4, "Give cubes for box 1, real objects for box 2, a paper strip to fold for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 3 · Describe turns"
L["guide_url"] = "https://drive.google.com/file/d/1EmvcVRBQZRLhXAxlsn0IJ1BUuzYSJa6f/view"
L["guide"] = guide(
    one="A turn is described by how far it goes round (quarter, half, three-quarter, full) and which way (clockwise or counterclockwise): “The ___ has completed a ___ turn ___.”",
    dnm="a turn has 2 parts: the size AND the direction. The clock face fixes which way is clockwise.",
    model="Turn your body or an arrow on the spot; a clock face beside it shows clockwise and the quarters.",
    avoid="Degrees and “right angle”; “left / right” for a turn (next step); the word “anticlockwise” (we say counterclockwise).",
    strands=["add within 20 (fluency)", "position (last week)", "fractions (last month)", "count in 5s (last term)"],
    checks=["Cut in half: the circle.", "Left of / right of.", "3 o'clock on a clock."],
    gate="if students cannot show which way clock hands move, stop: trace the hands on a real clock before naming any direction.",
    vocab=[("turn", "spin round on the spot"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
    words=["“Has it gone all the way round, half or a quarter?”", "“Which way do clock hands go? That is clockwise.”", "“Say 2 things: how far, and which way.”"],
    routine="Point which way, turn it, say the size and direction, draw before and after.",
    route=["Turn the body: full, half, quarter.", "Watch a clock: that way is clockwise.", "Combine: “a quarter turn clockwise”.",
           "Check a turn with the clock face.", "Draw before and after.", "Reason: a half turn ends the same either way."],
    ido_watch=["<b>Names the size, forgets the way:</b> “Which way: clockwise or counterclockwise?”", "<b>Mixes up quarter and three-quarter:</b> “Count the quarters on the clock.”"],
    talk="Partner A turns a pencil. Partner B says the turn: “a ___ turn ___.” Swap.",
    wedo_watch=["<b>Thinks a half turn changes with direction:</b> try both ways with a pencil.", "<b>Says “left” or “right”:</b> “Use our words: clockwise, counterclockwise.”"],
    stuck="Forced choice: “Clockwise or counterclockwise?” Then “Show me on the clock.”",
    indep="Check every student's first ★ problem within 2 minutes. Keep a clock face on each table. Read each question aloud.",
    skip="Protect: quarter and half turns with a direction. Leave three-quarter turns and “another turn” until quarter and half are secure.",
    exits=["C (down): a half turn faces the opposite way.", "True: a half turn ends the same either way."],
    show="Show an arrow up, then down. “What turn is this? How far, and which way?” (half turn; clockwise or counterclockwise)",
    stems="“The ___ has completed a ___ turn.” “It is a ___ turn clockwise / counterclockwise.”",
    support="A clock face, a paper arrow on a spot, pencils, space to turn bodies.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: turn, clockwise, counterclockwise.",
                      point="A turn has a size and a direction. Clock hands show which way is clockwise.",
                      ell="Stand up and turn: “quarter turn, half turn, full turn”. Trace a clock with a finger: “clockwise”. Students echo each word.",
                      student="“It is a quarter turn clockwise.” Rehearse: choral, partner, on your own.",
                      tier2="Put a big clock on the floor. Stand on it and turn, facing the 12, then the 3. Name each turn.",
                      watch="Students who say “left turn”. Response: “Say clockwise or counterclockwise.”")

CL = lambda t="12:00", to=None: {"k": "clock", "time": t, **({"to": to} if to else {})}
attach(L, {
    "prereq": [
        N("In this problem we find halves.", "Half is 2 equal parts.", ["Look at A and B.", "Count the equal parts.", "Circle A."], "Frame: “A is cut in half.”",
          "Fold a paper circle in half.", "Circling B (4 parts). Response: “How many parts? Half is 2.”", tools=[{"k": "fractionbar", "den": 2}]),
        N("In this problem we say left of or right of.", "Left is the side of the L-hand.", ["Find the pencil.", "Hold up the L-hand.", "Circle left of."],
          "Frame: “The pencil is left of the lollipop.”", "Put a real pencil and a lollipop stick in a row.", "Circling right of. Response: “Which hand makes the L?”", tools=[{"k": "position", "obj": "cup"}]),
        N("In this problem we read a clock.", "The long hand is on 12, the short hand on 3: 3 o'clock.", ["Find the short hand.", "It points to 3.", "Circle 3 o'clock."],
          "Frame: “It is 3 o'clock.”", "Use a geared clock.", "Circling 6 o'clock. Response: “Where is the short hand?”",
          stuck="Gate: if students cannot show which way the hands move, trace the hands on a real clock first.", tools=[CL("3:00")]),
    ],
    "ido": [
        N("In this problem the arrow turns all the way round.", "All the way round, back where it started, is a full turn.", ["Look before and after.", "It faces the same way.", "Circle full."],
          "Act it: stand, turn all the way round.", "Turn a paper arrow on a spot.", "Saying “no turn”. Response: “It moved all the way round.”",
          say="“Watch. Has it gone all the way round, half or a quarter?”", student="“The arrow has completed a full turn.”", tools=[CL("12:00")]),
        N("In this problem we find the size and the way.", "Up to left is a quarter; it went the other way from the clock hands.", ["Size: a quarter.", "Check the clock: not the hands' way.", "Counterclockwise."],
          "Point the way first, then say the word.", "Turn a real lollipop stick on the clock face.", "Saying clockwise. Response: “Which way do the clock hands go?”",
          say="“Say 2 things: how far, and which way.”", student="“The lollipop has completed a quarter turn counterclockwise.”", tools=[CL("12:00", "9:00")]),
    ],
    "wedo": [
        N("In this problem we draw a half turn.", "A half turn is halfway round, so it faces the opposite way.", ["Point up.", "Turn halfway.", "Draw the arrow pointing down."],
          "Frame: “It faces the opposite way.”", "Turn your body: face the board, then the back wall.", "Drawing it pointing right. Response: “That is a quarter. Go halfway.”", tools=[CL("12:00", "6:00")]),
        N("In this problem we say size and way.", "Up to down is a half; the arrow shows counterclockwise.", ["Half: opposite way.", "Look at the arrow.", "Counterclockwise."],
          "Frame: “It is a half turn counterclockwise.”", "Trace the arrow with a finger.", "Saying a quarter. Response: “Is it the opposite way?”", tools=[CL("12:00", "6:00")]),
        N("In this problem we draw a quarter turn clockwise.", "Clockwise is the hands' way: from 12 to 3, so up becomes right.", ["Put the pencil on 12.", "Turn to 3.", "Draw it pointing right."],
          "Point the way first.", "Turn a real pencil on a clock.", "Drawing it pointing left. Response: “Which way do the hands go?”", tools=[CL("12:00", "3:00")]),
        N("In this problem we test an idea.", "A half turn either way ends facing the opposite way, so it is true.", ["Turn a pencil half clockwise.", "Turn it half counterclockwise.", "Both point down: True."],
          "Frame: “It is true because ___.”", "Two students turn, one each way.", "Saying false. Response: “Try both. Where do they end?”",
          reveals="Sees that direction does not change a half turn.", tools=[CL("12:00", "6:00")]),
    ],
    "youdo": [
        N("In this problem we circle the turn.", "Up to down is halfway round: a half turn.", ["Before: up.", "After: down.", "Circle half."], "Frame: “It is a half turn.”",
          "Turn a paper arrow.", "Circling quarter. Response: “Is it the opposite way?”", tell="“Look at before and after.”", tools=[CL("12:00", "6:00")]),
        N("In this problem we find the way.", "The arrow goes the other way from the clock hands.", ["Trace the arrow.", "Is it the hands' way? No.", "Counterclockwise."],
          "Frame: “It turns counterclockwise.”", "Trace a real clock first.", "Circling clockwise. Response: “Which way do the hands go?”", tell="“Clockwise is the way clock hands go.”", tools=[CL()]),
        N("In this problem we draw a full turn.", "A full turn ends where it started.", ["It points right.", "All the way round.", "Draw it pointing right."], "Frame: “It is back where it started.”",
          "Turn your body all the way round.", "Drawing it pointing left. Response: “All the way round: where does it end?”", tell="“Full turn: back to the start.”", tools=[CL()]),
        N("In this problem we say size and way.", "Up to right is a quarter; the arrow shows clockwise.", ["Size: quarter.", "Way: clockwise.", "Circle both."],
          "Frame: “It is a quarter turn clockwise.”", "Turn a stick on a clock.", "Circling only 1 word. Response: “Say 2 things.”", tell="“Circle 2 words: how far and which way.”", tools=[CL("12:00", "3:00")]),
        N("In this problem we draw a half turn.", "Half a turn faces the opposite way, either direction.", ["It points up.", "Halfway round.", "Draw it pointing down."], "Frame: “It faces the opposite way.”",
          "Turn a real pencil.", "Drawing it pointing left. Response: “That is a quarter. Go halfway.”", tell="“Half turn: the opposite way.”", tools=[CL("12:00", "6:00")]),
        N("In this problem we choose the arrow after.", "From right, a quarter clockwise goes to down (3 to 6 on a clock).", ["Start: right.", "Quarter turn clockwise.", "Down: circle C."],
          "Read each choice: up, right, down, left.", "Put a pencil on 3 and turn to 6.", "Circling A (up). Response: “Which way do the hands go?”", tell="“Use the clock to check.”", tools=[CL("3:00", "6:00")]),
        N("In this problem we check Tiny.", "Up to left is a quarter the other way from the hands: counterclockwise, so Tiny is wrong.", ["Size: quarter.", "Check the clock.", "False: counterclockwise."],
          "Frame: “False. It is a quarter turn ___.”", "Turn a toy car on a clock.", "Circling True. Response: “Did it go the hands' way?”",
          tell="“Check the way on the clock.”", reveals="Checks direction, not only size. Skip if overloaded.", tools=[CL("12:00", "9:00")]),
        N("In this problem we find another turn.", "A quarter clockwise ends the same as three-quarters counterclockwise.", ["Start up.", "Go the other way: 9, 6, 3.", "3 quarters counterclockwise."],
          "Frame: “It is a three-quarter turn counterclockwise.”", "Turn a stick both ways on a clock.", "Writing quarter counterclockwise. Response: “Where does that end?”",
          tell="“Go the other way round.”", reveals="Sees 2 turns that end the same. Skip if overloaded.", tools=[CL("12:00", "3:00")]),
    ],
    "exit": [
        N("In this problem the arrow does a half turn.", "Up to down.", ["Halfway round.", "Circle C."], "Read the choices aloud.", "Read aloud; no prompting.",
          "Circling B (a quarter). Note it.", reveals="Half turn faces the opposite way."),
        N("In this problem we check an idea.", "True: both end facing the opposite way.", ["Think of both ways.", "Circle True."], "Read the sentence aloud.", "Read aloud.",
          "Circling False. Note it for tomorrow.", reveals="A half turn does not depend on direction."),
    ],
})
finish(L)
