"""G2 · Turns and angles. Support block lesson (G2 W24).
Sources: WRM Y3 Summer Block 4 (Shape) Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are our own: an arrow in the middle of a compass (N, E, S, W) with
the start shown in gray and the turn as an orange curved arrow, clocks with the minute hand, turns drawn as part of a
circle. US words: clockwise / counterclockwise. Degrees are not used yet (WRM). Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb37 import pick
from defs._yb54 import (uniq, compass, turn_sym, clock, angle, row, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach,
                        finish_warm, guide, gd, nc, mc)
from defs._yb18 import TF


SIZE = mc(["quarter turn", "half turn", "full turn"])
DIR = choices(["N", "E", "S", "W"])
QW = lambda: mc(["quarter turn clockwise", "quarter turn counterclockwise", "half turn clockwise"])
BIG = lambda s: uniq(W(s.replace(" data-cell=\"0\"", "")))
TU = lambda q, d="clockwise", s="up": {"k": "turns", "start": s, "turn": q, "dir": d}
CL = lambda t: {"k": "clock", "time": t}


def hand_turn(frm, to, r=90, fs=22):
    """the minute hand's turn on a clock face (audit G2: a plain clock at 12:45 did not show the turn from 12): a faded
    dashed hand where it starts, the blue minute hand where it ends, an orange arrow around the edge clockwise. No hour hand."""
    import math as _m
    from defs._yb54 import T as _T, INK as _I
    import svg as _s
    c = r + 14
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{_I}" stroke-width="4"/>'
    for k in range(1, 13):
        a = _m.radians(90 - k * 30)
        b += _T(c + (r - 22) * _m.cos(a), c - (r - 22) * _m.sin(a) + fs * 0.36, k, fs)
    pt = lambda mins, rr: (c + rr * _m.cos(_m.radians(90 - mins * 6)), c - rr * _m.sin(_m.radians(90 - mins * 6)))
    x0, y0 = pt(frm, r - 32); x1, y1 = pt(to, r - 32)
    b += f'<line x1="{c}" y1="{c}" x2="{x0:.1f}" y2="{y0:.1f}" stroke="#8fb3e6" stroke-width="6" stroke-dasharray="7 6" stroke-linecap="round"/>'
    b += f'<line x1="{c}" y1="{c}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#2f6fd1" stroke-width="6" stroke-linecap="round"/>'
    ra = r + 7
    ax0, ay0 = pt(frm, ra); ax1, ay1 = pt(to - 1.5, ra)
    large = 1 if (to - frm) % 60 > 30 else 0
    b += f'<path d="M{ax0:.1f},{ay0:.1f} A{ra},{ra} 0 {large} 1 {ax1:.1f},{ay1:.1f}" fill="none" stroke="#e07b1a" stroke-width="4"/>'
    tx, ty = pt(to, ra)
    ang = _m.radians(90 - to * 6)
    dx, dy = _m.sin(ang), _m.cos(ang)              # clockwise direction at the end (screen y down)
    nx, ny = _m.cos(ang), -_m.sin(ang)
    b += (f'<polygon points="{tx + dx * 4:.1f},{ty + dy * 4:.1f} {tx - dx * 12 + nx * 8:.1f},{ty - dy * 12 + ny * 8:.1f} '
          f'{tx - dx * 12 - nx * 8:.1f},{ty - dy * 12 - ny * 8:.1f}" fill="#e07b1a"/>')
    b += f'<circle cx="{c}" cy="{c}" r="6" fill="{_I}"/>'
    return _s._svg(2 * c, 2 * c, b)


def quarters_circle(r=70):
    """a circle cut into 4 quarters."""
    import svg
    c = r + 8
    b = (f'<circle cx="{c}" cy="{c}" r="{r}" fill="#ffd9a8" stroke="#222" stroke-width="4"/>'
         f'<line x1="{c}" y1="8" x2="{c}" y2="{2 * c - 8}" stroke="#222" stroke-width="4"/><line x1="8" y1="{c}" x2="{2 * c - 8}" y2="{c}" stroke="#222" stroke-width="4"/>')
    return nc(svg._svg(2 * c, 2 * c, b))


WARM4 = [
    calc("4 × 5 =", "20", "Multiply", "fluency"),
    Wm(f'Write the time.{vis(clock(3, 0, r=80))}{big("{B} o’clock")}', "3 o’clock", "The short hand is on 3. The long hand is on 12. What time is it?",
       "Time", "last month"),
    calc("70 − 35 =", "35", "Subtract", "last week"),
    calc("28 + 46 =", "74", "Add", "last term"),
]

L = dict(
    id="G2_Turns_and_angles", warm_h=30, check_h=46,
    tools=["turns", "clock", "angle", "timer"],
    grade="Grade 2",
    title="Turns and angles",
    ican="I can describe a turn: its size and its direction.",
    ccss="2.G.A.1",
    wrm="WRM Year 3 · Summer Block 4 · Step 1",
    prereq=[
        dict(q=big("15, 20, 25, {B}"), a="30", slide="Count in 5s: 15, 20, 25, ___"),
        dict(q=big("Half of 8 = {B}"), a="4", slide="Half of 8 = ___"),
        dict(q=f'Write how many quarters make 1 whole circle.{vis(quarters_circle())}{big("{B} quarters")}', a="4", slide="How many quarters make 1 whole circle?"),
    ],
    intro=dict(
        vocab=[("clockwise", "the way the hands of a clock turn"), ("counterclockwise", "the other way"),
               ("angle", "the amount of turn")],
        svg=BIG(row(compass("E", ghost="N", turn=1, r=78), turn_sym(1, r=56), gap=50)),
        rule="Say the size: quarter, half, three-quarter or full turn. Say the direction: clockwise or counterclockwise.",
        stem="The arrow makes a ___ turn ___.",
    ),
    ido=[
        dict(prompt="The arrow turns from N to E. Circle the turn.", svg=BIG(compass("E", ghost="N", turn=1)), work=QW(),
             a="a) quarter turn clockwise"),
        dict(prompt="Ali faces N. Ali makes a quarter turn counterclockwise. Circle where Ali faces now.", svg=BIG(compass(None, ghost="N", turn=1, cw=False)),
             work=mc(["Ali faces E now", "Ali faces W now", "Ali faces S now"]), a="b) W"),
    ],
    wedo=[
        dict(wide=True, prompt="The arrow faces N. It makes a half turn clockwise. Circle where it faces now.", svg=BIG(compass(None, ghost="N", turn=2)), work=DIR, a="S"),
        dict(prompt="The minute hand turns from 12 to 3. Circle the turn.", svg=BIG(clock(12, 15)), work=QW(), a="a) quarter turn clockwise"),
        dict(prompt="Wafa says a half turn clockwise ends in the same place as a half turn counterclockwise. Is Wafa right? Circle. Explain.",
             svg=BIG(row(compass(None, ghost="N", turn=2, r=70), compass(None, ghost="N", turn=2, cw=False, r=70), gap=30)), work=yes_no() + lines(1),
             a="Yes. Both turns end facing the opposite way (N to S)."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the turn.", svg=BIG(compass("E", ghost="N", turn=1)), work=QW(), a="a) quarter turn clockwise"),
        dict(wide=True, stars=1, prompt="Circle the size of the turn.", svg=BIG(compass("W", ghost="E", turn=2)), work=SIZE, a="b) half turn"),
        dict(stars=1, prompt="The arrow faces E. It makes a quarter turn clockwise. Circle where it faces now.", svg=BIG(compass(None, ghost="E", turn=1)), work=DIR, a="S"),
        dict(stars=2, prompt="The arrow faces N. It makes a three-quarter turn counterclockwise. Circle where it faces now.",
             svg=BIG(compass(None, ghost="N", turn=3, cw=False)), work=DIR, a="E"),
        dict(stars=2, prompt="The minute hand turns from 12 to 6. Circle the turn.", svg=BIG(clock(12, 30)), work=mc(["quarter turn clockwise", "half turn clockwise", "full turn clockwise"]), a="b) half turn clockwise"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("4 quarter turns make 1 full turn.", "After a full turn you face the same way.", "2 quarter turns make a three-quarter turn."),
             a="True. True. False (2 quarter turns make a half turn)."),
        dict(stars=3, work=True, multistep=True,
             prompt="Sara faces W. She makes a quarter turn clockwise. Then she makes a half turn. Write where she faces now.",
             a="W, quarter turn clockwise: N. Half turn: S. She faces S."),
        dict(stars=3, prompt="The arrow faces N. Draw the arrow after a three-quarter turn clockwise.", svg=W(compass(None, ghost="N", turn=3)), a="The arrow points to W."),
    ],
    exit=[
        dict(wide=True, prompt="Aisha faces N. She makes a quarter turn clockwise. Circle where she faces now.", work=DIR, a="E"),
        dict(wide=True, prompt="The minute hand turns from 12 to 9. Circle the turn.", svg=BIG(hand_turn(0, 45)),
             work=mc(["quarter turn clockwise", "half turn clockwise", "three-quarter turn clockwise"]), a="c) three-quarter turn clockwise"),
    ],
)
L["student_intro"] = "In this lesson we will describe turns. We say the size of the turn and the direction."

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 1 · Turns and angles"
L["guide_url"] = "https://drive.google.com/file/d/1Kutm4ehcXJqHgzraEtvJXkR0M0aZ3sjO/view"
L["guide"] = guide(
    one="An angle is the amount of turn; a turn is described by its direction (clockwise or counterclockwise) and its size (quarter, half, three-quarter or full): “The ___ makes a ___ turn clockwise / counterclockwise.”",
    dnm="Direction first, then size. Clockwise = the way clock hands turn. 4 quarter turns = 1 full turn. A half turn ends the same both ways.",
    model="Students stand and turn: face the board, then make quarter turns. Then the arrow on a compass and the minute hand on a clock.",
    avoid="Degrees and naming right / acute / obtuse angles (next steps). Mixing left and right with clockwise.",
    strands=["multiply (fluency)", "time (last month)", "subtract (last week)", "add (last term)"],
    checks=["Count in 5s: 30.", "Half of 8 is 4.", "4 quarters make 1 whole."],
    gate="if halves and quarters of a whole are not secure, stay here. Run the instructional assistant pre-teach: stand up and make quarter and half turns together.",
    vocab=[("clockwise", "the way the hands of a clock turn"), ("counterclockwise", "the other way"), ("angle", "the amount of turn")],
    words=["“Which way did it turn: clockwise or counterclockwise?”", "“How far did it turn?”", "“Which way does it face now?”", "“How many quarter turns make a full turn?”"],
    routine="Find the start, follow the orange arrow, say the direction, count the quarter turns, say the sentence.",
    route=["Recap: halves and quarters of a circle.", "Turn on the spot: an angle is the amount of turn.", "Direction: clockwise, counterclockwise.",
           "Size: quarter, half, three-quarter, full.", "Compass and clock: describe each turn.", "Then: where do you face after a turn?"],
    ido_watch=["<b>Mixes up the directions:</b> “Point the way a clock hand turns: that is clockwise.”", "<b>Counts the wrong quarters:</b> “Count each quarter: N to E is 1.”"],
    talk="Partner A gives a turn (“quarter turn clockwise”). Partner B turns their body and says where they face. Swap.",
    wedo_watch=["<b>Says Wafa is wrong:</b> “Turn both ways. Where do you face?”", "<b>Thinks the minute hand turns counterclockwise:</b> “Watch a clock. Which way do the hands go?”"],
    stuck="Stand up and do the turn with your body, facing the N wall first.",
    indep="Check every student's first ★ problem within 2 minutes. N, E, S, W cards on the classroom walls. Read each question aloud. The ★★★ 2-step turn has grid paper.",
    skip="Protect: size and direction of a turn. Leave the 2-step turns and the ★★★ problems until single turns are secure.",
    exits=["Quarter turn clockwise from N: E. Describes a turn and finds the direction.", "12 to 9: a three-quarter turn clockwise. Counts the quarters."],
    show="Show Wafa's picture. “Do a half turn clockwise. Now counterclockwise. Where do you face?” (The same way.)",
    stems="“The arrow makes a ___ turn ___.” “It faces ___ now.” “4 quarter turns make a full turn.”",
    support="N, E, S, W wall cards, a geared clock, the turns tool, paper arrows.",
)
finish_warm(L, WARM4, "Counters in groups for box 1; a geared clock for box 2; a number line for boxes 3 and 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: clockwise, counterclockwise and angle.",
                      point="An angle is how much something turns. N to E is a quarter of a full turn, the way clock hands go: a quarter turn clockwise.",
                      ell="Trace a circle in the air the way a clock goes: “clockwise.” The other way: “counterclockwise.” Students copy and echo.",
                      student="“The arrow makes a quarter turn clockwise.” Choral, partner, alone.",
                      tier2="Stand facing N. Turn a quarter clockwise with the teacher. Point to the new wall.",
                      watch="Calling counterclockwise “left”. Response: “Show it on a clock. The hands go clockwise.”")

attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "The minute hand counts in 5s around the clock: 30 is next.", ["Say 15, 20, 25.", "Add 5: 30."],
          "Frame: “After 25 comes 30.”", "Count around a clock face in 5s.", "Writing 26. Response: “We count in 5s.”", tools=[{"k": "numberline", "from": 0, "to": 60, "step": 5}]),
        N("In this problem we find half.", "Half is 1 of 2 equal parts: 8 split into 2 equal groups is 4 and 4.", ["Share 8 into 2 groups.", "Each group: 4."],
          "Frame: “Half of 8 is 4.”", "Share 8 counters.", "Writing 16 (double). Response: “Half is smaller.”", tools=[{"k": "counters", "n": 8}]),
        N("In this problem we count quarters.", "4 quarters make 1 whole: we will use quarter turns.", ["Count the parts: 4.", "Write 4."], "Frame: “4 quarters make 1 whole.”",
          "Touch each quarter.", "Writing 1. Response: “Count the parts.”", stuck="Gate: if halves and quarters are not secure, run the instructional assistant pre-teach first.",
          tools=[{"k": "fractionbar", "den": 4, "shaded": 4}]),
    ],
    "ido": [
        N("In this problem we describe a turn.", "N to E is 1 quarter of a full turn, and it goes the way clock hands go: a quarter turn clockwise.",
          ["Find the gray start: N.", "Follow the orange arrow to E.", "Count the quarters: 1.", "Which way? Clockwise."], "Frame: “The arrow makes a quarter turn clockwise.”",
          "Turn your body from the N wall to the E wall.", "Saying counterclockwise. Response: “Which way do clock hands go?”",
          say="“Which way did it turn? How far did it turn?”", tools=[TU(1)]),
        N("In this problem we find where Ali faces.", "From N, a quarter turn counterclockwise goes the other way from the clock: to W.",
          ["Start at N.", "Follow the orange arrow the other way.", "1 quarter: W."], "Frame: “Ali faces W now.”",
          "Stand, face N, turn a quarter counterclockwise.", "Saying E. Response: “Counterclockwise goes against the clock.”", tools=[TU(1, "counterclockwise")]),
    ],
    "wedo": [
        N("In this problem we find where the arrow faces.", "A half turn from N: S.", ["Start at N.", "Turn 2 quarters.", "Face S."], "Frame: “It faces S now.”",
          "Turn your body.", "Saying E. Response: “A half turn is 2 quarters.”", tools=[TU(2)]),
        N("In this problem the clock hand turns.", "12 to 3 is a quarter of the clock face, clockwise.", ["Start at 12.", "Move to 3: 1 quarter.", "Clockwise."],
          "Frame: “The minute hand makes a quarter turn clockwise.”", "Turn the geared clock hand.", "Saying half turn. Response: “Is 3 halfway around?”", tools=[CL("12:15")]),
        N("In this problem we check what Wafa says.", "A half turn is 2 quarters either way: both end facing the opposite way, S. Wafa is right.",
          ["Turn half clockwise: S.", "Turn half counterclockwise: S.", "The same place."], "Frame: “Wafa is right because ___.”",
          "Do both turns with your body.", "Saying no. Response: “Where do you face after each one?”", tools=[TU(2), TU(2, "counterclockwise")]),
    ],
    "youdo": [
        N("In this problem we describe a turn.", "★ N to E: a quarter turn clockwise.", ["Find the start.", "Follow the arrow.", "Circle the size and direction."],
          "Frame: “It makes a quarter turn clockwise.”", "Turn your body.", "Circling half. Response: “Count the quarters.”", tell="“Start at the gray arrow.”", tools=[TU(1)]),
        N("In this problem we find the size.", "★ E to W: 2 quarters, a half turn.", ["Start at E.", "Count the quarters to W: 2.", "Circle half."], "Frame: “It makes a half turn.”",
          "Turn your body.", "Circling quarter. Response: “1, 2 quarters.”", tell="“Count the quarters.”", tools=[TU(2, s="right")]),
        N("In this problem we find where it faces.", "★ E, a quarter turn clockwise: S.", ["Start at E.", "Turn 1 quarter clockwise.", "Circle S."], "Frame: “It faces S now.”",
          "Turn your body.", "Circling N. Response: “Clockwise from E goes down.”", tell="“Follow the orange arrow.”", tools=[TU(1, s="right")]),
        N("In this problem we use a three-quarter turn.", "★★ 3 quarters counterclockwise from N: W, S, E.", ["Start at N.", "Turn 1 quarter: W.", "2: S.", "3: E."],
          "Frame: “It faces E now.”", "Turn your body and count.", "Circling W. Response: “Count 3 quarters.”", tell="“Count each quarter turn.”", tools=[TU(3, "counterclockwise")]),
        N("In this problem the clock hand turns.", "★★ 12 to 6 is halfway around: a half turn clockwise.", ["Start at 12.", "Move to 6.", "Half the clock: a half turn."],
          "Frame: “The minute hand makes a half turn clockwise.”", "Turn the geared clock.", "Circling quarter. Response: “Is 6 a quarter or half way around?”",
          tell="“Clock hands always turn clockwise.”", tools=[CL("12:30")]),
        N("In this problem we check 3 sentences.", "★★ 4 quarters = full; a full turn faces the same way; 2 quarters = half.", ["Read one sentence.", "Do it with your body.", "Circle True or False."],
          "Teach True = right, False = not right.", "Turn for each sentence.", "Calling sentence 3 true. Response: “2 quarters: is that a half?”",
          tell="“Turn your body to check.”", tools=[TU(4)]),
        N("In this problem we solve a 2-step turn.", "★★★ W, a quarter clockwise: N. Then a half turn: S.", ["Start at W.", "Quarter clockwise: N.", "Half turn: S.", "Write S."],
          "Frame: “She faces ___ now.”", "Turn your body, 1 step at a time.", "Doing only 1 turn. Response: “There are 2 turns. Do both.”",
          tell="“Step 1: the first turn. Step 2: the second turn.”", reveals="Plans 2 turns. Skip if overloaded.", tools=[TU(1, s="left")]),
        N("In this problem we draw the arrow.", "★★★ 3 quarters clockwise from N: E, S, W.", ["Start at N.", "Count 3 quarters clockwise.", "Draw the arrow to W."],
          "Frame: “The arrow points to W.”", "Turn your body first.", "Drawing E. Response: “Count 3 quarters.”", tell="“Count each quarter. Then draw.”",
          reveals="Shows a turn. Skip if overloaded.", tools=[TU(3)]),
    ],
    "exit": [
        N("In this problem we find where Aisha faces.", "E.", ["Quarter turn clockwise from N."], "Read the question aloud.", "Read aloud.",
          "Writing W. Note it; reteach clockwise.", reveals="Describes a turn and tracks the direction."),
        N("In this problem the minute hand turns from 12 to 9.", "12 to 3, 6, 9: 3 quarters, a three-quarter turn clockwise.", ["Count the quarters: 3."], "Read the question aloud.", "Read aloud.",
          "Circling half turn. Note it for tomorrow.", reveals="Counts quarter turns on a clock.", tools=[CL("12:45")]),
    ],
})
big_boxes(L)
finish(L)

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


WALL = {"N": "up", "E": "right", "S": "down", "W": "left"}
TUE = lambda q, d, s: {"k": "turns", "start": WALL[s], "turn": q, "dir": d, "end": True, "around": ["N", "E", "S", "W"]}
BODY = lambda q, d, s, e: _S([f"Stand up and face the {s} wall card.", f"Make a {q} turn {d}: 1 quarter at a time, count each quarter.", f"Point to the wall you face: {e}."],
                             [f"Draw a compass. Put a dot on {s}.", f"Draw the turn {d} as an arrow around the circle, 1 quarter at a time.", f"The arrow ends at {e}."],
                             f"“A {q} turn {d} from {s} ends at {e}.”", [TUE(q, d, s)])
HAND = lambda frm, to, q, t: _S([f"Set a geared clock with the long hand on {frm}.", f"Turn the long hand to {to}, counting the quarters.", f"It is a {q} turn clockwise."],
                                ["Shade the part of the clock face the hand passed.", f"Count the shaded quarters."], f"“From {frm} to {to} is a {q} turn.”", [CL(t), {"k": "angle", "deg": {"quarter": 90, "half": 180, "three-quarter": 270}[q]}])
_add_support(L, {
    "prereq": [
        _S(["Count around a clock face in 5s with a finger.", "15, 20, 25, then 30."], ["Draw jumps of 5.", "Write the next: 30."], "“We count in 5s.”", [{"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}]),
        _S(["Deal 8 counters onto 2 plates.", "Count 1 plate: 4."], ["Draw a bar of 8 in 2 equal parts.", "4 in each."], "“Half is 1 of 2 equal parts.”", [{"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?"}]),
        _S(["Fold a paper circle in half, then in half again.", "Open it: count the parts: 4."], ["Draw a circle with 2 lines across.", "Count the quarters: 4."], "“4 quarters make 1 whole.”",
           [{"k": "fractionbar", "den": 4, "shaded": 4}]),
    ],
    "ido": [BODY("quarter", "clockwise", "N", "E"), BODY("quarter", "counterclockwise", "N", "W")],
    "wedo": [BODY("half", "clockwise", "N", "S"), HAND(12, 3, "quarter", "12:15"),
             _S(["Face N. Make a half turn clockwise: S.", "Face N again. Make a half turn counterclockwise: S."], ["Draw 2 compasses.", "Draw each half turn: both end at S."],
                "“2 quarters either way end facing the opposite way.”", [TUE("half", "clockwise", "N"), TUE("half", "counterclockwise", "N")])],
    "youdo": [BODY("quarter", "clockwise", "N", "E"),
              _S(["Face the E wall.", "Turn to face the W wall. Count the quarters: 2."], ["Draw the turn on a compass from E to W.", "2 quarters: a half turn."], "“2 quarter turns make a half turn.”",
                 [TUE("half", "clockwise", "E")]),
              BODY("quarter", "clockwise", "E", "S"), BODY("three-quarter", "counterclockwise", "N", "E"), HAND(12, 6, "half", "12:30"),
              _S(["Do 4 quarter turns: back where you started.", "Do 2 quarter turns: you face the opposite way."], ["Draw 4 quarters around a circle: a full turn.", "Draw 2 quarters: a half turn."],
                 "“Turn your body to check each one.”", [{"k": "turns", "turn": "full", "end": True}, {"k": "turns", "turn": "half", "end": True}]),
              _S(["Face W. Make a quarter turn clockwise: N.", "Make a half turn: S."], ["Draw a compass.", "Draw turn 1 (W to N), then turn 2 (N to S)."], "“Step 1: the first turn. Step 2: the second turn.”",
                 [TUE("quarter", "clockwise", "W"), TUE("half", "clockwise", "N")]),
              BODY("three-quarter", "clockwise", "N", "W")],
    "exit": [BODY("quarter", "clockwise", "N", "E"), HAND(12, 9, "three-quarter", "12:45")],
})

L["warm4_guides"] = [
    _G26(intro="In this box we multiply 4 by 5.", steps=["Count in 5s 4 times.", "5, 10, 15, 20.", "Write 20."], point="4 × 5 is 4 groups of 5: 4 jumps of 5 make 20.",
         ell="Frame: “4 fives are 20.”", tier2="4 hands of 5 fingers.", watch="Writing 9 (added). Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 4, "each": 5}],
         support=dict(concrete=["Make 4 towers of 5 cubes.", "Count in 5s: 20."], visual=["Draw 4 jumps of 5.", "Read the end: 20."], say="“4 groups of 5 is 20.”",
                      tools=[{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"]]}])),
    _G26(intro="In this box we read o'clock.", steps=["The long hand is on 12: o'clock.", "The short hand is on 3.", "Write 3 o'clock."], point="When the long hand is on 12, it is an o'clock time; the short hand names the hour.",
         ell="Frame: “It is 3 o'clock.”", tier2="A geared clock.", watch="Writing 12 o'clock. Response: “The short hand shows the hour.”", tools=[CL("3:00")],
         support=dict(concrete=["Set a geared clock to 3:00.", "Point to each hand and say its job."], visual=["Color the short hand.", "Read the number it points to: 3."], say="“Long hand on 12: o'clock.”",
                      tools=[CL("3:00")])),
    _G26(intro="In this box we subtract 35 from 70.", steps=["Take away 5: 65.", "Take away 30: 35.", "Write 35."], point="Take 35 in parts: 5 ones, then 3 tens.",
         ell="Frame: “70 take away 35 is 35.”", tier2="7 ten rods: swap 1 for 10 cubes.", watch="Writing 45. Response: “Exchange a ten for the ones.”",
         tools=[{"k": "numberline", "from": 30, "to": 70, "step": 5, "labels": "all", "jumps": [[70, 40, "−30"], [40, 35, "−5"]]}],
         support=dict(concrete=["Make 70 with 7 rods.", "Swap 1 rod for 10 cubes.", "Take away 3 rods and 5 cubes: 35."], visual=["Draw a number line.", "Jump back 5, then 30."], say="“Ones first. Then tens.”",
                      tools=[{"k": "bundles", "tens": 7, "ones": 0}])),
    _G26(intro="In this box we add 28 and 46.", steps=["Add 2 to make 30.", "Add 4 more: 34.", "Add the tens: 34 + 40 = 74."], point="Make the next ten with the ones first, then add the tens.",
         ell="Frame: “28 and 46 make 74.”", tier2="Base 10: exchange 10 ones for 1 ten.", watch="Writing 64. Response: “14 ones is 1 ten and 4.”", tools=[{"k": "column", "op": "+", "a": 28, "b": 46}],
         support=dict(concrete=["Make 28 and 46 with base 10.", "Join the cubes: 14. Swap 10 for 1 rod.", "Count: 74."], visual=["Draw a number line from 28.", "Jump 2, then 4, then 40."], say="“Ones first: make the next ten. Then the tens.”",
                      tools=[{"k": "numberline", "from": 25, "to": 80, "step": 5, "labels": "all", "jumps": [[28, 68, "+40"], [68, 70, "+2"], [70, 74, "+4"]]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Turns first, then the angle maker, then the clock hand turning.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 4, "each": 5}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"]]}, {"k": "array", "rows": 4, "cols": 5}],
        [{"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}],
        [{"k": "numberline", "from": 30, "to": 70, "step": 5, "labels": "all", "jumps": [[70, 40, "−30"], [40, 35, "−5"]]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 70, "b": 35, "op": "-"}],
        [{"k": "column", "op": "+", "a": 28, "b": 46}, {"k": "numberline", "from": 25, "to": 80, "step": 5, "labels": "all", "jumps": [[28, 68, "+40"], [68, 70, "+2"], [70, 74, "+4"]]}, {"k": "base10", "a": 28, "b": 46, "op": "+"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 60, "step": 5}, {"k": "hundred", "multiples": 5}],
        [{"k": "counters", "n": 8}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?"}],
        [{"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "fractionbar", "den": 4, "shaded": 4}],
    ],
    "ido": [
        [{"k": "turns", "start": "up", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": 1, "dir": "counterclockwise"}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "wedo": [
        [{"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "angle", "deg": 180}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "angle", "deg": 180}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
    ],
    "youdo": [
        [{"k": "turns", "start": "up", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "right", "turn": 2, "dir": "clockwise"}, {"k": "angle", "deg": 180}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "right", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": 3, "dir": "counterclockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
        [{"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}, {"k": "angle", "deg": 180}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "angle", "deg": 180}, {"k": "fractioncircles", "den": 4, "shaded": 4}],
        [{"k": "turns", "start": "left", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": 3, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
    ],
    "exit": [
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True, "around": ["N", "E", "S", "W"]}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "angle", "deg": 270}, {"k": "fractioncircles", "den": 4, "shaded": 3}, {"k": "clock", "time": "12:45"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 5}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"]]}),
        ({"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}),
        ([{"k": "base10", "a": 70, "b": 35, "op": "-"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "numberline", "from": 30, "to": 70, "step": 5, "labels": "all", "jumps": [[70, 40, "−30"], [40, 35, "−5"]]}),
        ([{"k": "base10", "a": 28, "b": 46, "op": "+"}, {"k": "bundles", "tens": 2, "ones": 8}], {"k": "numberline", "from": 25, "to": 80, "step": 5, "labels": "all", "jumps": [[28, 68, "+40"], [68, 70, "+2"], [70, 74, "+4"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}),
        ([{"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 8}], {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?"}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4, "line": True}, {"k": "fractioncircles", "den": 4, "shaded": 4}], {"k": "fractionbar", "den": 4, "shaded": 4}),
    ],
    "ido": [
        ({"k": "turns", "start": "up", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}),
        ({"k": "turns", "start": "up", "turn": 1, "dir": "counterclockwise"}, {"k": "angle", "deg": 90}),
    ],
    "wedo": [
        ({"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "angle", "deg": 180}),
        ({"k": "clock", "time": "12:15"}, {"k": "angle", "deg": 90}),
        ({"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "angle", "deg": 180}),
    ],
    "youdo": [
        ({"k": "turns", "start": "up", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}),
        ({"k": "turns", "start": "right", "turn": 2, "dir": "clockwise"}, {"k": "angle", "deg": 180}),
        ({"k": "turns", "start": "right", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}),
        ({"k": "turns", "start": "up", "turn": 3, "dir": "counterclockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 3}),
        ({"k": "clock", "time": "12:30"}, {"k": "angle", "deg": 180}),
        ({"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "angle", "deg": 180}),
        ({"k": "turns", "start": "left", "turn": 1, "dir": "clockwise"}, {"k": "angle", "deg": 90}),
        ({"k": "turns", "start": "up", "turn": 3, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 3}),
    ],
    "exit": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True, "around": ["N", "E", "S", "W"]}, {"k": "angle", "deg": 90}),
        ({"k": "clock", "time": "12:45"}, {"k": "angle", "deg": 270}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=["2 o'clock", "3 o'clock", "4 o'clock"], answer="3 o'clock", correct_when="Points to or taps 3 o'clock: 3 o'clock", tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 − 35 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 30, 'to': 70, 'step': 5, 'labels': 'all', 'jumps': [[70, 40, '−30'], [40, 35, '−5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 28 + 46 with your number cards.', choices=[73, 74, 75], answer=74, correct_when='Shows 74 (the number cards): 74', tool={'k': 'numberline', 'from': 25, 'to': 80, 'step': 5, 'labels': 'all', 'jumps': [[28, 68, '+40'], [68, 70, '+2'], [70, 74, '+4']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show how many quarters make 1 whole circle on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractioncircles', 'den': 4, 'shaded': 4}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the turn.', correct_when='Points to a) quarter turn clockwise', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'clockwise'}),
        dict(mode='point', prompt='Point to where Ali faces now.', correct_when='Points to b) W', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'counterclockwise'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to where it faces now.', correct_when='Points to S', tool={'k': 'turns', 'start': 'up', 'turn': 2, 'dir': 'clockwise'}),
        dict(mode='point', prompt='Point to the turn.', correct_when='Points to a) quarter turn clockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Wafa right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Both turns end facing the opposite way (N to S).', tool={'k': 'turns', 'start': 'up', 'turn': 2, 'dir': 'clockwise'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the turn.', correct_when='Points to a) quarter turn clockwise', tool={'k': 'turns', 'start': 'up', 'turn': 1, 'dir': 'clockwise'}),
        dict(mode='point', prompt='Point to the size of the turn.', correct_when='Points to b) half turn', tool={'k': 'turns', 'start': 'right', 'turn': 2, 'dir': 'clockwise'}),
        dict(mode='point', prompt='Point to where it faces now.', correct_when='Points to S', tool={'k': 'turns', 'start': 'right', 'turn': 1, 'dir': 'clockwise'}),
        dict(mode='point', prompt='Point to where it faces now.', correct_when='Points to E', tool={'k': 'turns', 'start': 'up', 'turn': 3, 'dir': 'counterclockwise'}),
        dict(mode='point', prompt='Point to the turn.', correct_when='Points to b) half turn clockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'dir': 'clockwise'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. True. False (2 quarter turns make a half turn).', tool={'k': 'turns', 'start': 'up', 'turn': 4, 'dir': 'clockwise'}),
        dict(mode='say', prompt='Tell me your answer.', frame='W, quarter turn clockwise: ___.', correct_when='Says it (or points while the adult says it): W, quarter turn clockwise: N. Half turn: S. She faces S.', tool={'k': 'turns', 'start': 'left', 'turn': 1, 'dir': 'clockwise'}),
        dict(mode='build', prompt='Use the turns tool to show the arrow after a three-quarter turn clockwise.', correct_when='Builds it: The arrow points to W.', tool={'k': 'turns', 'start': 'up', 'turn': 3, 'dir': 'clockwise'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to where she faces now.', correct_when='Points to E', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise', 'end': True, 'around': ['N', 'E', 'S', 'W']}),
        dict(mode='point', prompt='Point to the turn.', correct_when='Points to c) three-quarter turn clockwise', tool={'k': 'angle', 'deg': 270}),
    ],
})
