"""Grade 1 · Describe turns.
Sources: WRM Y2 Summer Block 4 (Position and direction) Step 3 teaching slides and its Guide D teaching guide
(Curriculum Hub). A turn has 2 parts: how far it goes around (quarter, half, three-quarter, full) and which way
(clockwise, counterclockwise: US words, never "counterclockwise"). No degrees, no "right angle", no left / right turns yet.
Pictures are our own: an arrow, a pencil, a lollipop and a car before and after a turn, turn dials (the part of a
full turn shaded) and clock faces with the turn direction. Test formats: 4-option multiple choice, true or false with
"Explain", circle the words. Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, pick, choices, TF, wq, Wm, calc, nc, lines,
                        labeled, mc, before_after, dir_sym, turn_dial, clock_dir, facing_row, turned, row_of, rect_parts_, upright)  # noqa: F401
from defs._k_w09 import trk

SIZE = choices(["full", "half", "quarter"])
WAY = choices(["clockwise", "counterclockwise"])


def ba(kind, before, after, cw, s=110):
    """before and after with the turn arrow between, NO direction word (the word is the answer)."""
    B = s + 24
    return nc(row_of([turned(kind, before, s, B, "Before", 26), dir_sym(cw, 30, False), turned(kind, after, s, B, "After", 26)], gap=24))


def sent(size, way):
    """2 whole turns to choose from (how far and which way together)."""
    return choices([f"{size[0]} turn {way[0]}", f"{size[1]} turn {way[1]}"])


WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    Wm(wq("Write the number.") + fr("3 tens and 4 ones = {B}"), "34", "3 tens and 4 ones = ___", "Place value", "last term"),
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
        vocab=[("turn", "spin around on the spot"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
        svg=row_of([clock_dir(True, r=60, fs=22), clock_dir(False, r=60, fs=22)], 30),
        rule="Say 2 things: how far it turns (quarter, half, three-quarter, full) and which way (clockwise or counterclockwise).",
        stem="The ___ has completed a ___ turn ___.",
    ),
    ido=[
        dict(prompt="The arrow turns all the way around. Circle the turn.", svg=row_of([before_after("arrow", "up", "up", s=110), turn_dial(4, r=58)], 40),
             work=fr("It is a ___ turn.") + SIZE, a="full",
             notes="It goes all the way around and is back where it started. That is a full turn."),
        dict(prompt="Which way did the lollipop turn? Complete the sentence.", svg=ba("lollipop", "up", "left", False),
             work=sent(("quarter", "quarter"), ("clockwise", "counterclockwise")), a="a quarter turn counterclockwise",
             notes="It went a quarter of the way around. Check with the clock: the hands go the other way. Quarter turn counterclockwise."),
    ],
    wedo=[
        dict(prompt="The arrow does a half turn. Draw the arrow after.", svg=before_after("arrow", "up", None, s=100), a="the arrow points down",
             notes="A half turn goes halfway around. Now the arrow faces the opposite way: down."),
        dict(prompt="Complete the sentence.", svg=ba("car", "up", "down", False), work=sent(("half", "quarter"), ("counterclockwise", "counterclockwise")), a="a half turn counterclockwise",
             notes="Up to down is halfway around. The arrow shows counterclockwise."),
        dict(prompt="The pencil does a quarter turn clockwise. Draw the pencil after.", svg=before_after("pencil", "up", None, cw=True, s=110),
             a="the pencil points right", notes="Clockwise: the way the clock hands go. A quarter turn from up goes to the right."),
        dict(prompt="True or false? A half turn clockwise ends the same as a half turn counterclockwise. Explain.",
             svg=row_of([turn_dial(2, True, r=54, label="clockwise", fs=16), turn_dial(2, False, r=54, label="counterclockwise", fs=16)], 50),
             work=TF + fr("I know because ___.") + lines(1), a="True. Both half turns face the opposite way.",
             notes="Try both with a pencil. Each way, it ends pointing the opposite way. True."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the turn.", svg=before_after("arrow", "up", "down", s=110), work=fr("It is a ___ turn.") + SIZE, a="half"),
        dict(stars=1, prompt="Circle the way it turns.", svg=clock_dir(False, r=66, label=False), work=fr("It turns ___.") + WAY, a="counterclockwise"),
        dict(stars=1, prompt="The arrow does a full turn. Draw the arrow after.", svg=before_after("arrow", "right", None, s=110), a="the arrow points right (back where it started)"),
        dict(stars=2, prompt="Complete the sentence.", svg=ba("lollipop", "up", "right", True), work=sent(("half", "quarter"), ("clockwise", "clockwise")), a="a quarter turn clockwise"),
        dict(stars=2, prompt="The pencil does a half turn counterclockwise. Draw the pencil after.", svg=before_after("pencil", "up", None, s=110), a="the pencil points down"),
        dict(stars=2, prompt="The arrow points right. It does a quarter turn clockwise. Circle the arrow after.", svg=facing_row(["up", "right", "down", "left"], s=80),
             work=choices(["A", "B", "C", "D"]), a="C (down)"),
        dict(stars=3, prompt="Jaber says: “The car did a quarter turn clockwise.” Circle True or False. Explain.", svg=before_after("car", "up", "left", s=110),
             work=TF + fr("It is a quarter turn:") + WAY, a="False. It did a quarter turn counterclockwise (or a three-quarter turn clockwise)."),
        dict(stars=3, prompt="The lollipop did a quarter turn clockwise. Find another turn that ends the same way.", svg=before_after("lollipop", "up", "right", s=110),
             work=sent(("three-quarter", "quarter"), ("counterclockwise", "counterclockwise")), a="a three-quarter turn counterclockwise"),
    ],
    exit=[
        dict(wide=True, prompt="The arrow points up. It does a half turn. Circle the arrow after.", svg=facing_row(["up", "right", "down", "left"], s=72),
             work=choices(["A", "B", "C", "D"]), a="C (down)"),
        dict(wide=True, prompt="True or false? A full turn ends where it started.", work=TF, a="True"),
    ],
)
L["student_intro"] = "In this lesson we will describe turns. We say how far it turns and which way."
finish_warm(L, WARM4, "Give cubes for box 1, base-10 rods and cubes for box 2, a paper strip to fold for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 3 · Describe turns"
L["guide_url"] = "https://drive.google.com/file/d/1EmvcVRBQZRLhXAxlsn0IJ1BUuzYSJa6f/view"
L["guide"] = guide(
    one="A turn is described by how far it goes around (quarter, half, three-quarter, full) and which way (clockwise or counterclockwise): “The ___ has completed a ___ turn ___.”",
    dnm="a turn has 2 parts: the size AND the direction. The clock face fixes which way is clockwise.",
    model="Turn your body or an arrow on the spot; a clock face beside it shows clockwise and the quarters.",
    avoid="Degrees and “right angle”; “left / right” for a turn (next step); the word “counterclockwise” (we say counterclockwise).",
    strands=["add within 20 (fluency)", "place value (last term)", "fractions (last month)", "count in 5s (last term)"],
    checks=["Cut in half: the circle.", "Left of / right of.", "3 o'clock on a clock."],
    gate="if students cannot show which way clock hands move, stop: trace the hands on a real clock before naming any direction.",
    vocab=[("turn", "spin around on the spot"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
    words=["“Has it gone all the way around, half or a quarter?”", "“Which way do clock hands go? That is clockwise.”", "“Say 2 things: how far, and which way.”"],
    routine="Point which way, turn it, say the size and direction, draw before and after.",
    route=["Turn the body: full, half, quarter.", "Watch a clock: that way is clockwise.", "Combine: “a quarter turn clockwise”.",
           "Check a turn with the clock face.", "Draw before and after.", "Reason: a half turn ends the same either way."],
    ido_watch=["<b>Names the size, forgets the way:</b> “Which way: clockwise or counterclockwise?”", "<b>Mixes up quarter and three-quarter:</b> “Count the quarters on the clock.”"],
    talk="Partner A turns a pencil. Partner B says the turn: “a ___ turn ___.” Swap.",
    wedo_watch=["<b>Thinks a half turn changes with direction:</b> try both ways with a pencil.", "<b>Says “left” or “right”:</b> “Use our words: clockwise, counterclockwise.”"],
    stuck="Forced choice: “Clockwise or counterclockwise?” Then “Show me on the clock.”",
    indep="Check every student's first ★ problem within 2 minutes. Keep a clock face on each table. Read each question aloud.",
    skip="Protect: quarter and half turns with a direction. Leave three-quarter turns and “another turn” until quarter and half are secure.",
    exits=["C (down): a half turn faces the opposite way.", "True: a full turn goes all the way around, back to the start."],
    show="Show an arrow pointing left, then pointing right. “What turn is this? How far, and which way?” (half turn; clockwise or counterclockwise)",
    stems="“The ___ has completed a ___ turn.” “It is a ___ turn clockwise / counterclockwise.”",
    support="A clock face, a paper arrow on a spot, pencils, space to turn bodies.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: turn, clockwise, counterclockwise.",
                      point="A turn has a size and a direction. Clock hands show which way is clockwise.",
                      ell="Stand up and turn: “quarter turn, half turn, full turn”. Trace a clock with a finger: “clockwise”. Students echo each word.",
                      student="“It is a quarter turn clockwise.” Rehearse: choral, partner, on your own.",
                      tier2="Put a big clock on the floor. Stand on it and turn, facing the 12, then the 3. Name each turn.",
                      watch="Students who say “left turn”. Response: “Say clockwise or counterclockwise.”")

TU = lambda start, turn=None, d="clockwise", **k: {"k": "turns", "start": start, **({"turn": turn, "dir": d} if turn else {}), **k}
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
        N("In this problem the arrow turns all the way around.", "All the way around, back where it started, is a full turn.", ["Look before and after.", "It faces the same way.", "Circle full."],
          "Act it: stand, turn all the way around.", "Turn a paper arrow on a spot.", "Saying “no turn”. Response: “It moved all the way around.”",
          say="“Watch. Has it gone all the way around, half or a quarter?”", student="“The arrow has completed a full turn.”", tools=[TU("up", "full", end=True)]),
        N("In this problem we find the size and the way.", "Up to left is a quarter; it went the other way from the clock hands.", ["Size: a quarter.", "Check the clock: not the hands' way.", "Counterclockwise."],
          "Point the way first, then say the word.", "Turn a real lollipop stick on the clock face.", "Saying clockwise. Response: “Which way do the clock hands go?”",
          say="“Say 2 things: how far, and which way.”", student="“The lollipop has completed a quarter turn counterclockwise.”", tools=[TU("up", "quarter", "counterclockwise", hide=True)]),
    ],
    "wedo": [
        N("In this problem we draw a half turn.", "A half turn is halfway around, so it faces the opposite way.", ["Point up.", "Turn halfway.", "Draw the arrow pointing down."],
          "Frame: “It faces the opposite way.”", "Turn your body: face the board, then the back wall.", "Drawing it pointing right. Response: “That is a quarter. Go halfway.”", tools=[TU("up", "half")]),
        N("In this problem we say size and way.", "Up to down is a half; the arrow shows counterclockwise.", ["Half: opposite way.", "Look at the arrow.", "Counterclockwise."],
          "Frame: “It is a half turn counterclockwise.”", "Trace the arrow with a finger.", "Saying a quarter. Response: “Is it the opposite way?”", tools=[TU("up", "half", "counterclockwise", char="car")]),
        N("In this problem we draw a quarter turn clockwise.", "Clockwise is the hands' way: from 12 to 3, so up becomes right.", ["Put the pencil on 12.", "Turn to 3.", "Draw it pointing right."],
          "Point the way first.", "Turn a real pencil on a clock.", "Drawing it pointing left. Response: “Which way do the hands go?”", tools=[TU("up", "quarter")]),
        N("In this problem we test an idea.", "A half turn either way ends facing the opposite way, so it is true.", ["Turn a pencil half clockwise.", "Turn it half counterclockwise.", "Both point down: True."],
          "Frame: “It is true because ___.”", "Two students turn, one each way.", "Saying false. Response: “Try both. Where do they end?”",
          reveals="Sees that direction does not change a half turn.", tools=[TU("up", "half"), TU("up", "half", "counterclockwise")]),
    ],
    "youdo": [
        N("In this problem we circle the turn.", "Up to down is halfway around: a half turn.", ["Before: up.", "After: down.", "Circle half."], "Frame: “It is a half turn.”",
          "Turn a paper arrow.", "Circling quarter. Response: “Is it the opposite way?”", tell="“Look at before and after.”", tools=[TU("up", "half", hide=True)]),
        N("In this problem we find the way.", "The arrow goes the other way from the clock hands.", ["Trace the arrow.", "Is it the hands' way? No.", "Counterclockwise."],
          "Frame: “It turns counterclockwise.”", "Trace a real clock first.", "Circling clockwise. Response: “Which way do the hands go?”", tell="“Clockwise is the way clock hands go.”", tools=[TU("up", "quarter", "counterclockwise", hide=True), CL()]),
        N("In this problem we draw a full turn.", "A full turn ends where it started.", ["It points right.", "All the way around.", "Draw it pointing right."], "Frame: “It is back where it started.”",
          "Turn your body all the way around.", "Drawing it pointing left. Response: “All the way around: where does it end?”", tell="“Full turn: back to the start.”", tools=[TU("right", "full")]),
        N("In this problem we say size and way.", "Up to right is a quarter; the arrow shows clockwise.", ["Size: quarter.", "Way: clockwise.", "Circle both."],
          "Frame: “It is a quarter turn clockwise.”", "Turn a stick on a clock.", "Circling only 1 word. Response: “Say 2 things.”", tell="“Circle 2 words: how far and which way.”", tools=[TU("up", "quarter", hide=True)]),
        N("In this problem we draw a half turn.", "Half a turn faces the opposite way, either direction.", ["It points up.", "Halfway around.", "Draw it pointing down."], "Frame: “It faces the opposite way.”",
          "Turn a real pencil.", "Drawing it pointing left. Response: “That is a quarter. Go halfway.”", tell="“Half turn: the opposite way.”", tools=[TU("up", "half", "counterclockwise")]),
        N("In this problem we choose the arrow after.", "From right, a quarter clockwise goes to down (3 to 6 on a clock).", ["Start: right.", "Quarter turn clockwise.", "Down: circle C."],
          "Read each choice: up, right, down, left.", "Put a pencil on 3 and turn to 6.", "Circling A (up). Response: “Which way do the hands go?”", tell="“Use the clock to check.”", tools=[TU("right", "quarter")]),
        N("In this problem we check Jaber.", "Up to left is a quarter the other way from the hands: counterclockwise, so Jaber is wrong.", ["Size: quarter.", "Check the clock.", "False: counterclockwise."],
          "Frame: “False. It is a quarter turn ___.”", "Turn a toy car on a clock.", "Circling True. Response: “Did it go the hands' way?”",
          tell="“Check the way on the clock.”", reveals="Checks direction, not only size. Skip if overloaded.", tools=[TU("up", "quarter", "counterclockwise", char="car", hide=True)]),
        N("In this problem we find another turn.", "A quarter clockwise ends the same as three-quarters counterclockwise.", ["Start up.", "Go the other way: 9, 6, 3.", "3 quarters counterclockwise."],
          "Frame: “It is a three-quarter turn counterclockwise.”", "Turn a stick both ways on a clock.", "Writing quarter counterclockwise. Response: “Where does that end?”",
          tell="“Go the other way around.”", reveals="Sees 2 turns that end the same. Skip if overloaded.", tools=[TU("up", "quarter"), TU("up", "three-quarter", "counterclockwise")]),
    ],
    "exit": [
        N("In this problem the arrow does a half turn.", "Up to down.", ["Halfway around.", "Circle C."], "Read the choices aloud.", "Read aloud; no prompting.",
          "Circling B (a quarter). Note it.", reveals="Half turn faces the opposite way.", tools=[TU("up", "half")]),
        N("In this problem we check an idea.", "True: a full turn goes all the way around, so it ends where it started.", ["Think: all the way around.", "Circle True."], "Read the sentence aloud.", "Read aloud.",
          "Circling False. Note it for tomorrow.", reveals="A full turn ends where it started.", tools=[TU("up", "full")]),
    ],
})
finish(L)

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def TURN(start, end_, size, way, kind="arrow", t=None):
    """a support card for one turn: body turn + paper arrow on a clock, then a before / after drawing."""
    return S([f"Put a paper {kind} on a clock face. Point it {start}.", f"Turn it {size} {way}" + (" (the way clock hands go)." if way == "clockwise" else " (the other way from clock hands)."),
              f"Stop. It points {end_}.", "Stand up and do the same turn with your body."],
             ["Draw a circle. Draw the start line.", f"Shade the part of the circle it turned: {size}.", f"Draw an arrow around the circle {way}."],
             f"“It turned {size} of the way around. It went {way}.”", t or [TU(start, size if size != "a full turn" else "full", way)])


SUP = {
    "prereq": [
        S(["Fold a paper circle in half.", "Open it: 2 equal parts.", "Fold a paper square in 4: 4 parts, not half."],
          ["Draw a circle with 1 line down the middle.", "Count the parts: 2.", "2 equal parts is half."], "“Half means 2 equal parts.”", [{"k": "fractionbar", "den": 2}]),
        S(["Put a pencil and a lollipop stick on the table, pencil first.", "Hold up the left hand: the L shape.", "The pencil is on the L side."],
          ["Draw an L on the left of the page.", "Draw a pencil, then a lollipop.", "Point: the pencil is on the L side."], "“The pencil is left of the lollipop.”", [{"k": "position", "obj": "cup"}]),
        S(["Use a clock with gears. Set the long hand on 12.", "Move the short hand to 3.", "Say the time."],
          ["Draw a clock face.", "Draw the short hand to 3, the long hand to 12."], "“The short hand shows the hour: 3 o'clock.”", [CL("3:00")]),
    ],
    "ido": [
        TURN("up", "up", "a full turn", "clockwise", t=[TU("up", "full", end=True)]),
        TURN("up", "left", "a quarter turn", "counterclockwise", "lollipop", [TU("up", "quarter", "counterclockwise")]),
    ],
    "wedo": [
        TURN("up", "down", "a half turn", "clockwise", t=[TU("up", "half")]),
        TURN("up", "down", "a half turn", "counterclockwise", "car", [TU("up", "half", "counterclockwise", char="car")]),
        TURN("up", "right", "a quarter turn", "clockwise", "pencil", [TU("up", "quarter")]),
        S(["2 students hold a paper arrow up.", "One turns it half clockwise, one half counterclockwise.", "Compare: both point down."],
          ["Draw 2 circles, each cut in half.", "Draw a clockwise arrow on one, a counterclockwise arrow on the other.", "Both end at the bottom."],
          "“Half way around ends at the opposite side, either way.”", [TU("up", "half"), TU("up", "half", "counterclockwise")]),
    ],
    "youdo": [
        TURN("up", "down", "a half turn", "clockwise", t=[TU("up", "half")]),
        S(["Trace a real clock with a finger: 12, 3, 6, 9. That is clockwise.", "Trace the arrow on the sheet.", "Is it the same way? No: counterclockwise."],
          ["Draw a clock.", "Draw the hands' way in one color.", "Compare with the arrow."], "“The clock hands go this way. The arrow goes the other way.”",
          [TU("up", "quarter", "counterclockwise"), CL()]),
        TURN("right", "right", "a full turn", "clockwise", t=[TU("right", "full")]),
        TURN("up", "right", "a quarter turn", "clockwise", "lollipop", [TU("up", "quarter")]),
        TURN("up", "down", "a half turn", "counterclockwise", "pencil", [TU("up", "half", "counterclockwise")]),
        TURN("right", "down", "a quarter turn", "clockwise", t=[TU("right", "quarter")]),
        TURN("up", "left", "a quarter turn", "counterclockwise", "car", [TU("up", "quarter", "counterclockwise", char="car")]),
        S(["Put a stick on a clock, pointing to 12.", "Turn it a quarter clockwise: it points to 3.", "Start again. Turn it counterclockwise: 9, 6, 3.", "Count the quarters: 3."],
          ["Draw a circle in 4 quarters.", "Shade 1 quarter clockwise.", "Shade 3 quarters the other way. Both end at 3."],
          "“1 quarter one way ends the same as 3 quarters the other way.”", [TU("up", "quarter"), TU("up", "three-quarter", "counterclockwise")]),
    ],
    "exit": [
        TURN("up", "down", "a half turn", "clockwise", t=[TU("up", "half")]),
        TURN("up", "up", "a full turn", "clockwise", t=[TU("up", "full")]),
    ],
}
for sec, cards in SUP.items():
    assert len(cards) == len(L[sec]), sec
    for p, c in zip(L[sec], cards): p["guide"] = p.get("guide", "") + c

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Start at 9.", "Make 10: 9 + 1.", "5 more: 15."], point="9 + 6 is 10 + 5: we move 1 to make a ten.",
        ell="Frame: “9 + 6 = 15.”", tier2="Give a 20 frame and counters.", watch="Answering 14 (counting 9 again). Response: “Start at 9, count on 6.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 red counters in a ten frame.", "Add 6 yellow: 1 fills the frame, 5 go in the next.", "1 ten and 5: 15."],
                     visual=["Draw a number line 9 to 15.", "Jump 1 to 10, then 5 to 15."], say="“Fill the ten first, then count the rest.”",
                     tools=[{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 8, "to": 16, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we write a number from tens and ones.", steps=["3 tens is 30.", "4 ones is 4.", "Write 34."], point="The tens digit says how many tens, the ones digit how many ones.",
        ell="Frame: “3 tens and 4 ones is 34.”", tier2="Give 3 rods and 4 cubes.", watch="Writing 43. Response: “Tens first.”",
        tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 34}],
        support=dict(concrete=["Take 3 ten rods and 4 cubes.", "Count the rods: 10, 20, 30.", "Count on the cubes: 31, 32, 33, 34."],
                     visual=["Draw 3 long lines (tens) and 4 dots (ones).", "Count 10, 20, 30, 31 ... 34."], say="“Tens first, then ones.”",
                     tools=[{"k": "bundles", "tens": 3, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 34}])),
    _gd(intro="In this box we name the shaded part.", steps=["Count the equal parts: 4.", "Count the shaded parts: 3.", "Circle 3 quarters."], point="4 equal parts are quarters; 3 are shaded, so 3 quarters.",
        ell="Frame: “3 quarters are shaded.”", tier2="Fold a paper strip in 4 and color 3.", watch="Circling 1 quarter (the white part). Response: “Count the shaded parts.”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
        support=dict(concrete=["Fold a paper strip in half, then half again: 4 parts.", "Color 3 parts.", "Count: 1 quarter, 2 quarters, 3 quarters."],
                     visual=["Draw a bar in 4 equal parts.", "Shade 3."], say="“Each part is a quarter. 3 parts are 3 quarters.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we count in 5s.", steps=["Read 5, 10, 15.", "5 more is 20.", "5 more is 25."], point="Counting in 5s adds 5 each time: the ones digit goes 5, 0, 5, 0.",
        ell="Count aloud together with a clap on each number.", tier2="Show 5 fingers for each count.", watch="Writing 16, 17 (counting in 1s). Response: “Count 5 more.”",
        tools=[{"k": "hundred", "multiples": 5, "end": 100}],
        support=dict(concrete=["Hold up hands: 5 fingers for each count.", "Count the hands: 5, 10, 15, 20, 25."],
                     visual=["Shade every 5th number on a 100 square.", "Read the shaded numbers."], say="“Each hand is 5 more.”",
                     tools=[{"k": "hundred", "multiples": 5, "end": 100}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "marks": [5, 10, 15]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 8, "to": 16, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 34}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "hundred", "multiples": 5, "end": 100}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "marks": [5, 10, 15]}, {"k": "countingstick", "step": 5, "from": 0}],
    ],
    "prereq": [
        [{"k": "fractioncircles", "den": 2}, {"k": "fractionbar", "den": 2}, {"k": "partition", "shape": "rectangle", "parts": 2}],
        [{"k": "position", "obj": "cup"}, {"k": "placescene", "scene": "classroom", "ask": "Is the pencil left of or right of the lollipop?", "hide": True}],
        [{"k": "clock", "time": "3:00"}, {"k": "clock", "time": "3:00", "digital": True}],
    ],
    "ido": [
        [{"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "hide": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
    "wedo": [
        [{"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise", "char": "car"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
    "youdo": [
        [{"k": "turns", "start": "up", "turn": "half", "dir": "clockwise", "hide": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "hide": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "right", "turn": "full", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "right", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "hide": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "right", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "char": "car", "hide": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
    "exit": [
        [{"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "full", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 8, "to": 16, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "hundred", "multiples": 5, "end": 100}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "marks": [5, 10, 15]}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "fractionbar", "den": 2}),
        ({"k": "position", "obj": "cup"}, {"k": "placescene", "scene": "classroom", "ask": "Is the pencil left of or right of the lollipop?", "hide": True}),
        ({"k": "clock", "time": "3:00"}, {"k": "clock", "time": "3:00", "digital": True}),
    ],
    "ido": [
        ({"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 4}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
    ],
    "wedo": [
        ({"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise", "char": "car"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
    ],
    "youdo": [
        ({"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "clock", "time": "12:00"}, {"k": "clock", "time": "12:00", "digital": True}),
        ({"k": "turns", "start": "right", "turn": "full", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "half", "dir": "counterclockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "char": "car"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
    ],
    "exit": [
        ({"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "up", "turn": "full", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 34', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 34}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 20 and 25 (or holds up the cards): 20, 25', tool={'k': 'hundred', 'multiples': 5, 'end': 100}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the shape cut in half.', at=1, correct_when='Points to A', tool={'k': 'fractioncircles', 'den': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['left of', 'right of'], answer='left of', correct_when='Shows left of: left of', tool={'k': 'position', 'obj': 'cup'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["2 o'clock", "3 o'clock", "4 o'clock"], answer="3 o'clock", correct_when="Points to or taps 3 o'clock: 3 o'clock", tool={'k': 'clock', 'time': '3:00'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the turn card: quarter, half or full.', choices=['quarter turn', 'half turn', 'full turn'], answer='full turn', correct_when='Shows full turn: full', tool={'k': 'turns', 'start': 'up', 'turn': 'full', 'dir': 'clockwise', 'end': True}),
        dict(mode='tap', card='word', prompt='Point to the right turn.', choices=['quarter turn clockwise', 'quarter turn counterclockwise'], answer='quarter turn counterclockwise', correct_when='Points to or taps quarter turn counterclockwise: a quarter turn counterclockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'hide': True}),
    ],
    "wedo": [
        dict(mode='build', prompt='Turn the arrow to show where it ends.', correct_when='Builds it: the arrow points down', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'clockwise'}),
        dict(mode='tap', card='word', prompt='Point to the right turn.', choices=['half turn counterclockwise', 'quarter turn counterclockwise'], answer='half turn counterclockwise', correct_when='Points to or taps half turn counterclockwise: a half turn counterclockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'counterclockwise', 'char': 'car'}),
        dict(mode='build', prompt='Turn the pencil to show where it ends.', correct_when='Builds it: the pencil points right', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Both half turns face the opposite way.', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'clockwise'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the turn card: quarter, half or full.', choices=['quarter turn', 'half turn', 'full turn'], answer='half turn', correct_when='Shows half turn: half', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'clockwise', 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['clockwise', 'counterclockwise'], answer='counterclockwise', correct_when='Shows counterclockwise: counterclockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'hide': True}),
        dict(mode='build', prompt='Turn the arrow to show where it ends.', correct_when='Builds it: the arrow points right (back where it started)', tool={'k': 'turns', 'start': 'right', 'turn': 'full', 'dir': 'clockwise'}),
        dict(mode='tap', card='word', prompt='Point to the right turn.', choices=['half turn clockwise', 'quarter turn clockwise'], answer='quarter turn clockwise', correct_when='Points to or taps quarter turn clockwise: a quarter turn clockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise', 'hide': True}),
        dict(mode='build', prompt='Turn the pencil to show where it ends.', correct_when='Builds it: the pencil points down', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'counterclockwise'}),
        dict(mode='point', prompt='Point to the arrow after.', at=3, correct_when='Points to C (down)', tool={'k': 'turns', 'start': 'right', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It did a quarter turn counterclockwise (or a three-quarter turn clockwise).', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'char': 'car', 'hide': True}),
        dict(mode='tap', card='word', prompt='Point to the right turn.', choices=['three-quarter turn counterclockwise', 'quarter turn counterclockwise'], answer='three-quarter turn counterclockwise', correct_when='Points to or taps three-quarter turn counterclockwise: a three-quarter turn counterclockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the arrow after.', at=3, correct_when='Points to C (down)', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'clockwise'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True', tool={'k': 'turns', 'start': 'up', 'turn': 'full', 'dir': 'clockwise'}),
    ],
})
