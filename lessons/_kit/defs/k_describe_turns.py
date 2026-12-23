"""Kindergarten · Describe turns.
Sources: WRM Y1 Summer Block 3 (Position and direction) Step 1 teaching slides, worksheet and its Guide D teaching guide.
Name the size of a turn: a quarter, half, three-quarter or full turn. Each turn picture shows the start arrow (gray),
the turn as a blue curved arrow, and the end arrow (red): look where it starts and where it ends. A full turn ends where it
started. No degrees or right angles. Year build yb40 (24 Nov)."""
import svg
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, choices, turn, arrow,
                        before_after, teen_v, rect_parts, labeled, named, group)
from defs._w07_k import ribbons

QH = pick("quarter turn", "half turn")
HF = pick("half turn", "full turn")
QTH = pick("quarter turn", "three-quarter turn")
MC3 = ["quarter turn", "half turn", "full turn"]


def T_(*a, **k):
    return turn(*a, s=190, **k)


WARM4 = [
    Wm(wq("Count the apples.", group("apple", 9, s=46, per=5), "{B}"), "9", "Count the apples.", "Counting", "fluency"),
    Wm(wq("Circle the shorter ribbon.", nc(ribbons(150, 270, h=26, gap=30))), "the top ribbon", "Which ribbon is shorter?", "Length", "last term"),
    Wm(wq("Write the number.", teen_v(14, cell=40), "{B}"), "14", "1 full ten and 4 ones. Write the number.", "Place value", "last week"),
    calc("6 − 4 =", "2", "Subtraction", "last month"),
]

L = dict(
    id="K_Describe_turns", warm_h=30, check_h=48,
    tools=["turns", "clock", "shapes2d"],
    grade="Kindergarten",
    title="Describe turns",
    ican="I can say if a turn is a quarter, half, three-quarter or full turn.",
    ccss="K.G.A.1",
    wrm="WRM Year 1 · Summer Block 3 · Step 1",
    prereq=[
        dict(q=wq("Circle the shape cut in half.", labeled([rect_parts([1, 1], w=150, h=90), rect_parts([1, 1, 1, 1], w=150, h=90)], gap=40))
             + choices(["A", "B"]), a="A", slide="Which shape is cut into 2 equal parts?"),
        dict(q=wq("Circle the shape cut in quarters.", labeled([rect_parts([1, 1], w=150, h=90), rect_parts([1, 1, 1, 1], w=150, h=90)], gap=40))
             + choices(["A", "B"]), a="B", slide="Which shape is cut into 4 equal parts?"),
        dict(q=wq("Which way does the arrow point?", arrow("up", 110)) + fr(pick("up", "down")), a="up", slide="Does the arrow point up or down?"),
    ],
    intro=dict(
        vocab=[("turn", "move around"), ("quarter", "a quarter turn is a small turn"), ("half", "a half turn faces the other way")],
        svg=T_("up", 0.25),
        rule="Look where it starts and where it ends. A full turn ends where it started.",
        stem="This is a ___ turn.",
    ),
    ido=[
        dict(prompt="Look at the start and the end. Circle the turn.", svg=T_("up", 0.25), work=fr(QH), a="quarter turn",
             notes="The arrow starts up and ends pointing right. It turned a small part of the way around: a quarter turn."),
        dict(prompt="Look at the start and the end. Circle the turn.", svg=T_("up", 0.5), work=fr(QH), a="half turn",
             notes="Up to down: it faces the other way. Half of the way around: a half turn."),
    ],
    wedo=[
        dict(prompt="Circle the turn.", svg=T_("right", 0.75), work=fr(QTH), a="three-quarter turn",
             notes="Count the quarter turns along the blue arrow: 1, 2, 3. A three-quarter turn."),
        dict(prompt="Circle the turn.", svg=T_("up", 1), work=fr(HF), a="full turn",
             notes="It went all the way around. It ends where it started: a full turn."),
        dict(prompt="The arrow turns. What turn is it?", svg=before_after("up", "down"), work=mc(MC3), a="b) half turn",
             notes="Start up, end down: it faces the other way. A half turn."),
        dict(prompt="The arrow makes a quarter turn clockwise. Draw the end arrow.", svg=before_after("up", "right", write=True, vertical=True),
             a="an arrow pointing right", notes="Clockwise is the way a clock's hands go. A quarter turn from up: it points right."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the turn.", svg=T_("left", 0.5), work=fr(QH), a="half turn"),
        dict(stars=1, prompt="Circle the turn.", svg=T_("down", 0.25), work=fr(QH), a="quarter turn"),
        dict(stars=1, prompt="Circle the turn.", svg=T_("right", 1), work=fr(HF), a="full turn"),
        dict(stars=2, wide=True, prompt="What turn is it?", svg=T_("up", 0.75), work=mc(["quarter turn", "half turn", "three-quarter turn"]),
             a="c) three-quarter turn"),
        dict(stars=2, prompt="The arrow turns. What turn is it?", svg=before_after("left", "right"), work=mc(MC3), a="b) half turn"),
        dict(stars=2, prompt="The arrow makes a half turn. Draw the end arrow.", svg=before_after("up", "down", write=True, vertical=True),
             a="an arrow pointing down"),
        dict(stars=3, prompt="Mo says: “2 quarter turns make a half turn.” Circle True or False.", svg=T_("up", 0.5), work=TF, a="True"),
        dict(stars=3, prompt="Khadija makes a quarter turn. Mo makes a three-quarter turn. Do they end the same way? Circle.",
             svg=named([turn("up", 0.25, s=150), turn("up", 0.75, cw=False, s=150)], ["Khadija", "Mo"], gap=50),
             work=fr(pick("Yes", "No")), a="Yes. Both arrows end pointing right; they turned different ways."),
    ],
    exit=[
        dict(wide=True, prompt="The arrow turns. What turn is it?", svg=before_after("right", "left"), work=mc(MC3), a="b) half turn"),
        dict(wide=True, prompt="Complete the sentence. Circle the turn.", svg=T_("left", 0.25), work=fr("This is a " + QH + "."),
             a="quarter turn"),
    ],
)
L["student_intro"] = "In this lesson we will turn. We will say if it is a quarter, half, three-quarter or full turn."
finish_warm(L, WARM4, "Touch each apple once; line up the ribbon ends; point to the full ten frame first; take 4 cubes from 6.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 3 · Step 1 · Describe turns"
L["guide_url"] = "https://drive.google.com/file/d/1oMGj9VQJWj3M0dI0MA2soMZpht39ogmh/view"
L["guide"] = guide(
    one="A turn can be a quarter, half, three-quarter or full turn: “This is a ___ turn.”",
    dnm="look where it starts and where it ends. A full turn ends where it started. A quarter and a three-quarter turn can end the same way: count the quarter turns.",
    model="Turn our own bodies first (full, half, quarter), then an arrow card; the picture shows start (gray), turn (blue) and end (red).",
    avoid="Degrees, right angles and the word “rotate”.",
    strands=["counting (fluency)", "length (last term)", "place value (last week)", "subtraction (last month)"],
    checks=["A: 2 equal parts.", "B: 4 equal parts.", "The arrow points up."],
    gate="if half and quarter are not secure, fold paper strips into 2 and 4 first. Then turn our bodies: full, half, quarter.",
    vocab=[("turn", "move around"), ("quarter", "a small turn"), ("half", "faces the other way")],
    words=["“Turn a full turn. What do you notice?”", "“Is this a quarter, half, three-quarter or full turn?”",
           "“Where does the arrow point after the turn?”"],
    routine="See it, do it with the body, say it, draw it.",
    route=["Turn the body: full, half, quarter.", "Turn an arrow card. Watch the start and the end.",
           "Name each turn: quarter, half, three-quarter, full.", "Draw the arrow after a turn.", "Say the stem: “This is a ___ turn.”"],
    ido_watch=["<b>Says a full turn is “no turn”:</b> “It went all the way around, back to the start.”",
               "<b>Mixes quarter and half:</b> “A half turn faces the other way. A quarter turn is smaller.”"],
    talk="Partner A says a turn. Partner B turns their body. Swap.",
    wedo_watch=["<b>Says quarter for three-quarter:</b> “Turn it slowly. Count the quarter turns: 1, 2, 3.”",
                "<b>Draws the arrow the wrong way:</b> “Clockwise is the way a clock's hands go.”"],
    stuck="Give the forced choice “quarter or half?” Turn an arrow card slowly, then ask them to say it.",
    indep="Check every student's first ★ problem within 2 minutes. Keep arrow cards on the tables to turn.",
    skip="Protect: name quarter, half and full turns from pictures. Leave three-quarter turns and the ★★★ problems until that is secure.",
    exits=["half turn: names a turn from the start and the end.", "quarter turn: uses the stem."],
    show="Turn the arrow a half turn on the board. “What turn is this? How do you know?” (It faces the other way: a half turn.)",
    stems="“This is a ___ turn.” “The arrow has turned a ___ turn.” “A full turn ends where it started.”",
    support="Arrow cards on a pin, a clock face, space to stand up and turn.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: turn, quarter, half.",
                      point="A turn moves around. A quarter turn is a small turn. A half turn faces the other way. 2 quarter turns make a half turn.",
                      ell="Turn your body slowly: “quarter turn.” Again: “half turn.” Students copy the turn and the words.",
                      student="“This is a quarter turn.” Rehearse: choral, partner, on your own.",
                      tier2="Stand up. Face the door, then make a quarter turn. Use an arrow card on a pin.")

ANG = lambda d: {"k": "angle", "deg": d, "hideDeg": True}
# the turns tool with the problem's own turn: start way, quarter turns, end=True opens it turned (turn name tap-to-show)
TU = lambda s, q=0, cw=True, end=True: dict({"k": "turns", "start": s}, **({"turn": q, "dir": "clockwise" if cw else "counterclockwise", "end": end, "hide": end} if q else {}))
CLK = lambda t: {"k": "clock", "time": t}
attach(L, {
    "prereq": [
        N("In this problem we find halves.", "A half is 1 of 2 equal parts.", ["Count the parts.", "2 equal parts: halves.", "Circle A."],
          "Frame: “A has 2 equal parts.”", "Fold a paper strip in half.", "Circling B. Response: “Count the parts.”",
          stuck="Gate: fold strips into 2 and into 4 before turns.", tools=[{"k": "fractionbar", "den": 2}]),
        N("In this problem we find quarters.", "A quarter is 1 of 4 equal parts.", ["Count the parts.", "4 equal parts: quarters.", "Circle B."],
          "Frame: “B has 4 equal parts.”", "Fold a strip in half, then in half again.", "Circling A. Response: “How many parts?”",
          tools=[{"k": "fractionbar", "den": 4}]),
        N("In this problem we read an arrow.", "The point of the arrow shows the way: up.", ["Find the point.", "It points up.", "Circle up."],
          "Gesture: point up.", "Hold an arrow card the same way.", "Circling down. Response: “Where is the point?”", tools=[TU("up")]),
    ],
    "ido": [
        N("In this problem the arrow makes a small turn.", "It starts up and ends right: a quarter of the way around, a quarter turn.",
          ["Look at the start: up.", "Look at the end: right.", "A small turn.", "Circle quarter turn."], "Frame: “This is a quarter turn.”",
          "Stand up. Face the front. Turn to face the window.", "Circling half. Response: “Does it face the other way?”",
          say="“Where does the arrow point after the turn?”", student="“This is a quarter turn.”", tools=[TU("up", 1)]),
        N("In this problem the arrow faces the other way.", "Up to down: half of the way around. A half turn.",
          ["Start: up.", "End: down.", "It faces the other way.", "Circle half turn."], "Frame: “This is a half turn.”",
          "Turn your body to face the back.", "Circling quarter. Response: “Does it face the other way?”", tools=[TU("up", 2)]),
    ],
    "wedo": [
        N("In this problem the arrow turns 3 quarter turns.", "Follow the blue arrow: 1, 2, 3 quarter turns. A three-quarter turn.",
          ["Start: right.", "Count the quarter turns: 1, 2, 3.", "Circle three-quarter turn."], "Partner talk: “This is a three-quarter turn.”",
          "Turn your body 3 small turns.", "Circling quarter (same end as a quarter turn the other way). Response: “Follow the blue arrow. Count.”",
          tools=[TU("right", 3)]),
        N("In this problem the arrow goes all the way around.", "It ends where it started: a full turn.",
          ["Start: up.", "Follow the blue arrow all the way.", "End: up.", "Circle full turn."], "Frame: “This is a full turn.”",
          "Turn your body all the way around.", "Saying “no turn”. Response: “It went all the way around.”", tools=[TU("up", 4)]),
        N("In this problem we see the start and the end.", "Up to down: it faces the other way. A half turn.",
          ["Start: up.", "End: down.", "Circle half turn."], "Frame: “The arrow has turned a half turn.”",
          "Turn an arrow card.", "Circling full. Response: “Does it end where it started?”", tools=[TU("up", 2)]),
        N("In this problem we draw the end arrow.", "Clockwise is the way a clock's hands go. A quarter turn from up points right.",
          ["Put a finger on the arrow.", "Turn it a quarter turn clockwise.", "Draw the arrow pointing right."],
          "Frame: “It points right.”", "Turn a real arrow card on a pin.", "Drawing it pointing left. Response: “Clockwise: like a clock.”",
          tools=[TU("up", 1, end=False), CLK("12:15")]),
    ],
    "youdo": [
        N("In this problem the arrow faces the other way.", "Left to right: a half turn.", ["Start: left.", "End: right.", "Circle half turn."],
          "Frame: “This is a half turn.”", "Turn an arrow card.", "Circling quarter. Response: “Does it face the other way?”",
          tell="“Look at the gray arrow, then the red arrow.”", tools=[TU("left", 2)]),
        N("In this problem the arrow makes a small turn.", "Down to left: a quarter turn.", ["Start: down.", "End: left.", "Circle quarter turn."],
          "Frame: “This is a quarter turn.”", "Turn your body a small turn.", "Circling half. Response: “Does it face the other way?”",
          tell="“A small turn is a quarter turn.”", tools=[TU("down", 1)]),
        N("In this problem the arrow goes all the way around.", "It ends where it started: a full turn.", ["Start: right.", "End: right.", "Circle full turn."],
          "Frame: “This is a full turn.”", "Turn all the way around.", "Circling half. Response: “Where did it end?”",
          tell="“Same start and end: full turn.”", tools=[TU("right", 4)]),
        N("In this problem we count quarter turns.", "Follow the blue arrow: 3 quarter turns. Three-quarter turn.",
          ["Follow the blue arrow.", "Count: 1, 2, 3.", "Circle three-quarter turn."], "Frame: “This is a three-quarter turn.”",
          "Turn an arrow card 3 small turns.", "Circling quarter. Response: “Count the small turns.”",
          tell="“Follow the blue arrow. Count the small turns.”", tools=[TU("up", 3)]),
        N("In this problem we see the start and the end.", "Left to right: the other way. A half turn.", ["Start: left.", "End: right.", "Circle half turn."],
          "Frame: “The arrow has turned a half turn.”", "Turn an arrow card.", "Circling quarter. Response: “Does it face the other way?”",
          tell="“Look at Start. Then look at End.”", tools=[TU("left", 2)]),
        N("In this problem we draw the end arrow.", "A half turn faces the other way: up becomes down.", ["Start: up.", "Half turn: the other way.", "Draw it pointing down."],
          "Frame: “It points down.”", "Turn a real arrow card.", "Drawing it pointing right. Response: “That is a quarter turn. Go on.”",
          tell="“A half turn faces the other way.”", tools=[TU("up", 2, end=False)]),
        N("In this problem we check Mo's idea.", "1 quarter turn, then another: half of the way around. True.",
          ["Turn a quarter turn.", "Turn another quarter turn.", "It faces the other way.", "Circle True."], "Frame: “True. 2 quarter turns make a half turn.”",
          "Do 2 quarter turns with the body.", "Circling False. Response: “Do it. Where are you facing?”",
          tell="“Try it with your body.”", reveals="Links quarter and half turns. Skip if overloaded.", tools=[TU("up", 1, end=False)]),
        N("In this problem the turns go different ways.", "Khadija turns a quarter one way; Mo turns three quarters the other way. Both end pointing right.",
          ["Look at Khadija's red arrow: right.", "Look at Mo's red arrow: right.", "Circle Yes."], "Frame: “Yes. They end the same way.”",
          "Two students act it out.", "Circling No (different turns). Response: “Where does each red arrow point?”",
          tell="“Look where each one ends.”", reveals="Same end, different turn and way. Skip if overloaded.", tools=[dict(TU("up", 1), label="Turns: Khadija"), dict(TU("up", 3, cw=False), label="Turns: Mo")]),
    ],
    "exit": [
        N("In this problem we name a turn from start and end.", "Right to left: a half turn.", ["Start: right.", "End: left."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling quarter. Note it.", reveals="Names a turn from start and end.", tools=[TU("right", 2)]),
        N("In this problem we use the stem.", "Left to up: a quarter turn.", ["Start: left.", "End: up."],
          "Read the question aloud.", "Read aloud.", "Circling half. Note it.", reveals="Uses the stem sentence.", tools=[TU("left", 1)]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


NAME = {1: "quarter", 2: "half", 3: "three-quarter", 4: "full"}
WAYS = ["up", "right", "down", "left"]


def TC(start, q, cw=True, draw=False):
    """support card for a turn of q quarter turns from `start`."""
    end = WAYS[(WAYS.index(start) + (q if cw else -q)) % 4]
    way = "clockwise" if cw else "counterclockwise"
    conc = [f"Stand up. Point your arm {start}.", f"Make {q} small turn{'s' if q > 1 else ''} {way}, counting 1{', 2' if q > 1 else ''}{', 3' if q > 2 else ''}{', 4' if q > 3 else ''}.",
            f"Now you point {end}: a {NAME[q]} turn."]
    vis = [f"Put a pencil on the picture pointing {start}.", f"Turn it a quarter turn at a time: {q}.", f"It points {end}." + (" Draw that arrow." if draw else "")]
    return S(conc, vis, f"“Start {start}. End {end}. That is a {NAME[q]} turn.”", [TU(start, q, cw), {"k": "clock", "time": "12:" + {1: "15", 2: "30", 3: "45", 4: "00"}[q]}],
             ideas="A full turn ends where it started." if q == 4 else None)


_support(L, {
    "prereq": [
        S(["Fold a paper strip into 2 equal parts.", "Open it: 2 parts the same size: halves."], ["Count the parts in A and B.", "2 equal parts is a half."],
          "“2 equal parts: halves.”", [{"k": "fractionbar", "den": 2}, {"k": "partition"}]),
        S(["Fold a strip in half, then in half again.", "Open it: 4 equal parts: quarters."], ["Count the parts in A and B.", "4 equal parts is quarters."],
          "“4 equal parts: quarters.”", [{"k": "fractionbar", "den": 4}]),
        S(["Hold an arrow card the same way as the picture.", "Point your finger where the tip points: up."], ["Put a finger on the tip of the arrow.", "Is the tip at the top? Up."],
          "“The tip shows the way.”", [TU("up")]),
    ],
    "ido": [TC("up", 1), TC("up", 2)],
    "wedo": [TC("right", 3), TC("up", 4), TC("up", 2), TC("up", 1, draw=True)],
    "youdo": [TC("left", 2), TC("down", 1), TC("right", 4), TC("up", 3), TC("left", 2), TC("up", 2, draw=True),
              S(["Stand up and face the front.", "Make a quarter turn. Then another quarter turn.", "You face the back: a half turn."],
                ["Turn a pencil on the picture: 1 quarter, 2 quarters.", "It points down, the other way: a half turn."],
                "“2 quarter turns make a half turn.”", [TU("up", 1, end=False), TU("up", 2)]),
              S(["Two students stand up, both facing the front.", "Khadija: 1 small turn clockwise. Mo: 3 small turns counterclockwise.", "Both face the same way: right."],
                ["Follow Khadija's blue arrow: ends right.", "Follow Mo's blue arrow: 1, 2, 3, ends right."], "“Different turns can end the same way.”",
                [dict(TU("up", 1), label="Turns: Khadija"), dict(TU("up", 3, cw=False), label="Turns: Mo")])],
    "exit": [TC("right", 2), TC("left", 1)],
})

L["warm4_guides"] = [
    _gd(intro="Count the apples.", steps=["Touch each apple once.", "Count the top row: 5.", "Count on: 6, 7, 8, 9.", "Write 9."],
        point="The last number we say tells how many.", ell="Frame: “There are 9 apples.”", tier2="Put a counter on each apple.",
        watch="Counting an apple twice. Response: “Touch each one once.”", tools=[{"k": "objects", "kind": "apple", "n": 9}],
        support=S(["Put 9 counters on a ten frame.", "Count: 5 on top, then 6, 7, 8, 9."], ["Cross off each apple as you count."], "“5, then count on.”",
                  [{"k": "tenframe", "count": 9}])),
    _gd(intro="Which ribbon is shorter?", steps=["The ribbons start at the same place.", "Look at the other end.", "Circle the one that stops first."],
        point="Line up the ends. The shorter one does not go as far.", ell="Frame: “The top ribbon is shorter.”", tier2="Lay 2 real ribbons side by side.",
        watch="Circling the longer one. Response: “Which one stops first?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink ribbon", "len": 5, "color": "pink"}, {"name": "blue ribbon", "len": 9, "color": "blue"}]}],
        support=S(["Lay 2 ribbons with the ends lined up.", "Run a finger along each one.", "The one that stops first is shorter."],
                  ["Draw a line down from the end of the pink ribbon.", "The blue ribbon goes past it."], "“Ends lined up. Which stops first?”",
                  [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink ribbon", "len": 5, "color": "pink"}, {"name": "blue ribbon", "len": 9, "color": "blue"}], "units": True}])),
    _gd(intro="Write the number.", steps=["A full ten frame is 10.", "Count on the other frame: 11, 12, 13, 14.", "Write 14."],
        point="A full ten frame is 10. 10 and 4 make 14.", ell="Frame: “10 and 4 is 14.”", tier2="Fill 2 real ten frames.",
        watch="Writing 4 or 41. Response: “The full frame is 10. Count on.”", tools=[{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}],
        support=S(["Fill 1 ten frame with 10 counters.", "Put 4 on the next frame.", "Say 10, then 11, 12, 13, 14."], ["Draw 10 dots and 4 dots.", "Count on from 10."],
                  "“Full frame: 10. Then count on.”", [{"k": "bundles", "tens": 1, "ones": 4}])),
    _gd(intro="Take 4 away from 6.", steps=["Show 6 fingers.", "Fold down 4.", "Count what is left: 2.", "Write 2."],
        point="Take away means some go; we count what is left.", ell="Frame: “6 take away 4 is 2.”", tier2="Use 6 real cubes.",
        watch="Writing 10 (adding). Response: “Take away: do we get more or fewer?”",
        tools=[{"k": "fingers", "n": 6}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[6, 2, "−4"]]}],
        support=S(["Put 6 cubes in a row.", "Take 4 away.", "Count the cubes left: 2."], ["Draw 6 dots.", "Cross out 4.", "Count the dots left: 2."],
                  "“6, take away 4. How many are left?”", [{"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 9}, {"k": "countmat", "n": 9, "kind": "apple", "layout": "scatter"}, {"k": "tenframe", "count": 9}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink ribbon", "len": 5, "color": "pink"}, {"name": "blue ribbon", "len": 9, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [5, 9]}],
        [{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "cube", "towers": [10, 4]}],
        [{"k": "fingers", "n": 6}, {"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 7, "labels": "all", "marks": [6], "jumps": [[6, 2, "-4"]]}],
    ],
    "prereq": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "fractionbar", "den": 2}, {"k": "fractioncircles", "den": 2, "shaded": 0}],
        [{"k": "partition", "shape": "circle", "parts": 4, "ways": 2}, {"k": "fractionbar", "den": 4}, {"k": "fractioncircles", "den": 4, "shaded": 0}],
        [{"k": "turns", "start": "up"}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "ido": [
        [{"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
    ],
    "wedo": [
        [{"k": "turns", "start": "right", "turn": 3, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:45"}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
        [{"k": "turns", "start": "up", "turn": 4, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "1:00"}, {"k": "fractioncircles", "den": 4, "shaded": 4}],
        [{"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": False, "hide": False}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "youdo": [
        [{"k": "turns", "start": "left", "turn": 2, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "down", "turn": 1, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "right", "turn": 4, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "1:00"}, {"k": "fractioncircles", "den": 4, "shaded": 4}],
        [{"k": "turns", "start": "up", "turn": 3, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:45"}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
        [{"k": "turns", "start": "left", "turn": 2, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": False, "hide": False}, {"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": False, "hide": False}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": True, "hide": True, "label": "Turns: Khadija"}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "exit": [
        [{"k": "turns", "start": "right", "turn": 2, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "left", "turn": 1, "dir": "clockwise", "end": True, "hide": True}, {"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "objects", "kind": "apple", "n": 9}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "pink ribbon", "len": 5, "color": "pink"}, {"name": "blue ribbon", "len": 9, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 10, "layout": "line"}),
        ({"k": "cube", "n": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "fractionbar", "den": 2}),
        ({"k": "partition", "shape": "circle", "parts": 4, "ways": 2}, {"k": "fractionbar", "den": 4}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "up"}),
    ],
    "ido": [
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": True, "hide": True}),
    ],
    "wedo": [
        ({"k": "clock", "time": "12:00", "to": "12:45"}, {"k": "turns", "start": "right", "turn": 3, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "1:00"}, {"k": "turns", "start": "up", "turn": 4, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": False, "hide": False}),
    ],
    "youdo": [
        ({"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "turns", "start": "left", "turn": 2, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "down", "turn": 1, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "1:00"}, {"k": "turns", "start": "right", "turn": 4, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:45"}, {"k": "turns", "start": "up", "turn": 3, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "turns", "start": "left", "turn": 2, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": False, "hide": False}),
        ({"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": False, "hide": False}, {"k": "clock", "time": "12:00", "to": "12:15"}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": True, "hide": True, "label": "Turns: Khadija"}),
    ],
    "exit": [
        ({"k": "clock", "time": "12:00", "to": "12:30"}, {"k": "turns", "start": "right", "turn": 2, "dir": "clockwise", "end": True, "hide": True}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "left", "turn": 1, "dir": "clockwise", "end": True, "hide": True}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'objects', 'kind': 'apple', 'n': 9}),
        dict(mode='point', prompt='Point to the shorter ribbon.', at='top', correct_when='Points to the top ribbon', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pink ribbon', 'len': 5, 'color': 'pink'}, {'name': 'blue ribbon', 'len': 9, 'color': 'blue'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 6}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the shape cut in half.', at=1, correct_when='Points to A', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'ways': 2}),
        dict(mode='point', prompt='Point to the shape cut in quarters.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'ways': 2}),
        dict(mode='hold_up', card='word', prompt='Show the up card or the down card.', choices=['up', 'down'], answer='up', correct_when='Shows up: up', tool={'k': 'turns', 'start': 'up'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter turn', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='half turn', correct_when='Shows half turn: half turn', tool={'k': 'turns', 'start': 'up', 'turn': 2, 'dir': 'clockwise', 'end': True, 'hide': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='three-quarter turn', correct_when='Shows three-quarter turn: three-quarter turn', tool={'k': 'turns', 'start': 'right', 'turn': 3, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='full turn', correct_when='Shows full turn: full turn', tool={'k': 'turns', 'start': 'up', 'turn': 4, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='half turn', correct_when='Shows half turn: b) half turn', tool={'k': 'turns', 'start': 'up', 'turn': 2, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='build', prompt='Use your body to show the end arrow.', correct_when='Builds it: an arrow pointing right', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'clockwise', 'end': False, 'hide': False}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='half turn', correct_when='Shows half turn: half turn', tool={'k': 'turns', 'start': 'left', 'turn': 2, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter turn', tool={'k': 'turns', 'start': 'down', 'turn': 1, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='full turn', correct_when='Shows full turn: full turn', tool={'k': 'turns', 'start': 'right', 'turn': 4, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='three-quarter turn', correct_when='Shows three-quarter turn: c) three-quarter turn', tool={'k': 'turns', 'start': 'up', 'turn': 3, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='half turn', correct_when='Shows half turn: b) half turn', tool={'k': 'turns', 'start': 'left', 'turn': 2, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='build', prompt='Use your body to show the end arrow.', correct_when='Builds it: an arrow pointing down', tool={'k': 'turns', 'start': 'up', 'turn': 2, 'dir': 'clockwise', 'end': False, 'hide': False}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Mo right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'clockwise', 'end': False, 'hide': False}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do they end the same way?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. Both arrows end pointing right; they turned different ways.', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'clockwise', 'end': True, 'hide': True, 'label': 'Turns: Khadija'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='half turn', correct_when='Shows half turn: b) half turn', tool={'k': 'turns', 'start': 'right', 'turn': 2, 'dir': 'clockwise', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter turn', tool={'k': 'turns', 'start': 'left', 'turn': 1, 'dir': 'clockwise', 'end': True, 'hide': True}),
    ],
})
