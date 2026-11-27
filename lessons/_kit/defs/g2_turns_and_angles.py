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


def quarters_circle(r=70):
    """a circle cut into 4 quarters."""
    import svg
    c = r + 8
    b = (f'<circle cx="{c}" cy="{c}" r="{r}" fill="#ffd9a8" stroke="#222" stroke-width="4"/>'
         f'<line x1="{c}" y1="8" x2="{c}" y2="{2 * c - 8}" stroke="#222" stroke-width="4"/><line x1="8" y1="{c}" x2="{2 * c - 8}" y2="{c}" stroke="#222" stroke-width="4"/>')
    return nc(svg._svg(2 * c, 2 * c, b))


WARM4 = [
    calc("4 × 5 =", "20", "Multiply", "fluency"),
    Wm(f'What time is it?{vis(clock(3, 0, r=80))}{big("{B} o’clock")}', "3 o’clock", "The short hand is on 3. The long hand is on 12. What time is it?",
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
        dict(q=f'How many quarters make 1 whole circle?{vis(quarters_circle())}{big("{B} quarters")}', a="4", slide="How many quarters make 1 whole circle?"),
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
        dict(prompt="Ali faces N. Ali makes a quarter turn counterclockwise. Which way does Ali face now?", svg=BIG(compass(None, ghost="N", turn=1, cw=False)),
             work=mc(["Ali faces E now", "Ali faces W now", "Ali faces S now"]), a="b) W"),
    ],
    wedo=[
        dict(wide=True, prompt="The arrow faces N. It makes a half turn clockwise. Which way does it face now?", svg=BIG(compass(None, ghost="N", turn=2)), work=DIR, a="S"),
        dict(prompt="The minute hand turns from 12 to 3. Circle the turn.", svg=BIG(clock(12, 15)), work=QW(), a="a) quarter turn clockwise"),
        dict(prompt="Tiny says a half turn clockwise ends in the same place as a half turn counterclockwise. Is Tiny right? Explain.",
             svg=BIG(row(compass("S", ghost="N", turn=2, r=70), compass("S", ghost="N", turn=2, cw=False, r=70), gap=30)), work=yes_no() + lines(1),
             a="Yes. Both turns end facing the opposite way (N to S)."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the turn.", svg=BIG(compass("E", ghost="N", turn=1)), work=QW(), a="a) quarter turn clockwise"),
        dict(wide=True, stars=1, prompt="Circle the size of the turn.", svg=BIG(compass("W", ghost="E", turn=2)), work=SIZE, a="b) half turn"),
        dict(stars=1, prompt="The arrow faces E. It makes a quarter turn clockwise. Which way does it face now?", svg=BIG(compass(None, ghost="E", turn=1)), work=DIR, a="S"),
        dict(stars=2, prompt="The arrow faces N. It makes a three-quarter turn counterclockwise. Which way does it face now?",
             svg=BIG(compass(None, ghost="N", turn=3, cw=False)), work=DIR, a="E"),
        dict(stars=2, prompt="The minute hand turns from 12 to 6. Circle the turn.", svg=BIG(clock(12, 30)), work=mc(["quarter turn clockwise", "half turn clockwise", "full turn clockwise"]), a="b) half turn clockwise"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("4 quarter turns make 1 full turn.", "After a full turn you face the same way.", "2 quarter turns make a three-quarter turn."),
             a="True. True. False (2 quarter turns make a half turn)."),
        dict(stars=3, work=True, multistep=True,
             prompt="Sara faces W. She makes a quarter turn clockwise. Then she makes a half turn. Which way does she face now?",
             a="W, quarter turn clockwise: N. Half turn: S. She faces S."),
        dict(stars=3, prompt="The arrow faces N. Draw the arrow after a three-quarter turn clockwise.", svg=W(compass(None, ghost="N", turn=3)), a="The arrow points to W."),
    ],
    exit=[
        dict(wide=True, prompt="Aisha faces N. She makes a quarter turn clockwise. Which way does she face now?", work=DIR, a="E"),
        dict(wide=True, prompt="Is a half turn clockwise the same as a half turn counterclockwise? Explain.", work=yes_no() + lines(1),
             a="Yes. Both end facing the opposite way."),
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
    checks=["Read 6 o’clock.", "Half of 8 is 4.", "4 quarters make 1 whole."],
    gate="if halves and quarters of a whole are not secure, stay here. Run the TA pre-teach: stand up and make quarter and half turns together.",
    vocab=[("clockwise", "the way the hands of a clock turn"), ("counterclockwise", "the other way"), ("angle", "the amount of turn")],
    words=["“Which way did it turn: clockwise or counterclockwise?”", "“How far did it turn?”", "“Which way does it face now?”", "“How many quarter turns make a full turn?”"],
    routine="Find the start, follow the orange arrow, say the direction, count the quarter turns, say the sentence.",
    route=["Recap: halves and quarters of a circle.", "Turn on the spot: an angle is the amount of turn.", "Direction: clockwise, counterclockwise.",
           "Size: quarter, half, three-quarter, full.", "Compass and clock: describe each turn.", "Then: where do you face after a turn?"],
    ido_watch=["<b>Mixes up the directions:</b> “Point the way a clock hand turns: that is clockwise.”", "<b>Counts the wrong quarters:</b> “Count each quarter: N to E is 1.”"],
    talk="Partner A gives a turn (“quarter turn clockwise”). Partner B turns their body and says where they face. Swap.",
    wedo_watch=["<b>Says Tiny is wrong:</b> “Turn both ways. Where do you face?”", "<b>Thinks the minute hand turns counterclockwise:</b> “Watch a clock. Which way do the hands go?”"],
    stuck="Stand up and do the turn with your body, facing the N wall first.",
    indep="Check every student's first ★ problem within 2 minutes. N, E, S, W cards on the classroom walls. Read each question aloud. The ★★★ 2-step turn has grid paper.",
    skip="Protect: size and direction of a turn. Leave the 2-step turns and the ★★★ problems until single turns are secure.",
    exits=["Quarter turn clockwise from N: E. Describes a turn and finds the direction.", "Half turns both ways end at the same place."],
    show="Show the Tiny picture. “Do a half turn clockwise. Now counterclockwise. Where do you face?” (The same way.)",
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
        N("In this problem we count in 5s.", "The minute hand counts in 5s round the clock: 30 is next.", ["Say 15, 20, 25.", "Add 5: 30."],
          "Frame: “After 25 comes 30.”", "Count round a clock face in 5s.", "Writing 26. Response: “We count in 5s.”", tools=[{"k": "numberline", "from": 0, "to": 60, "step": 5}]),
        N("In this problem we find half.", "Half is 1 of 2 equal parts: 8 split into 2 equal groups is 4 and 4.", ["Share 8 into 2 groups.", "Each group: 4."],
          "Frame: “Half of 8 is 4.”", "Share 8 counters.", "Writing 16 (double). Response: “Half is smaller.”", tools=[{"k": "counters", "n": 8}]),
        N("In this problem we count quarters.", "4 quarters make 1 whole: we will use quarter turns.", ["Count the parts: 4.", "Write 4."], "Frame: “4 quarters make 1 whole.”",
          "Touch each quarter.", "Writing 1. Response: “Count the parts.”", stuck="Gate: if halves and quarters are not secure, run the TA pre-teach first.",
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
          "Frame: “The minute hand makes a quarter turn clockwise.”", "Turn the geared clock hand.", "Saying half turn. Response: “Is 3 halfway round?”", tools=[CL("12:15")]),
        N("In this problem we check what Tiny says.", "A half turn is 2 quarters either way: both end facing the opposite way, S. Tiny is right.",
          ["Turn half clockwise: S.", "Turn half counterclockwise: S.", "The same place."], "Frame: “Tiny is right because ___.”",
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
        N("In this problem the clock hand turns.", "★★ 12 to 6 is halfway round: a half turn clockwise.", ["Start at 12.", "Move to 6.", "Half the clock: a half turn."],
          "Frame: “The minute hand makes a half turn clockwise.”", "Turn the geared clock.", "Circling quarter. Response: “Is 6 a quarter or half way round?”",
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
        N("In this problem we compare half turns.", "Yes, both end facing the opposite way.", ["Do both turns."], "Read the question aloud.", "Read aloud.",
          "Saying no. Note it for tomorrow.", reveals="Reasons about equal half turns."),
    ],
})
big_boxes(L)
finish(L)
