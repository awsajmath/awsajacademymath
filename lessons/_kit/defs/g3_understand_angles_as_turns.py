"""Grade 3 · Understand angles as turns.
Sources: WRM Y4 Summer Block 4 (Shape) Step 1 teaching slides, worksheet, answers, true / false and its Guide D teaching
guide (Curriculum Hub). An angle is an amount of turn. Describe a turn by its size (quarter, half, three-quarter, full)
and its direction (clockwise, counterclockwise), with arrows, people facing compass directions and the minute hand of a
clock. US word: counterclockwise (WRM: anticlockwise). Simplified for Grade 3 (SPED / ELL). Test formats practised:
4-option multiple choice, "circle all that apply", True / False, "Explain", a 2-step turn problem with its own working
grid. Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, W, calc, mc, rect, turn, arrow,
                        compass4, clock_turn, angles_row, turns_row, quarters_circle)

TU = lambda start="up": {"k": "turns", "start": start}
SIZE = pick("quarter", "half", "three-quarter", "full")
DIRN = pick("clockwise", "counterclockwise")
SIZES = ["quarter", "half", "three-quarter"]
SIZE3 = fr(pick("quarter", "half", "three-quarter"))
DIR3 = fr(pick("clockwise", "counterclockwise"))
WR = fr("a {B} turn") + fr("{B}")


def TM(size, cw):
    """4 lettered choices for a turn: the answer, the same size the other way, and 2 other sizes (fixed order)."""
    d = "clockwise" if cw else "counterclockwise"
    o = "counterclockwise" if cw else "clockwise"
    others = [x for x in SIZES if x != size]
    opts = sorted({f"{size} turn {d}", f"{size} turn {o}", f"{others[0]} turn {d}", f"{others[1]} turn {o}"},
                  key=lambda t: (SIZES.index(t.split(" turn")[0]), t))
    ans = f"{size} turn {d}"
    return mc(opts), f"{'abcd'[opts.index(ans)]}) {ans}"
TURNS = ["quarter turn", "half turn", "three-quarter turn", "full turn"]

WARM4 = [
    calc("7 × 4 =", "28", "Multiply", "fluency"),
    Wm(wq("Find the area. The rectangle is 5 cm by 4 cm.", rect(5, 4)) + big("{B} square cm"), "20 square cm",
       "Area = 5 × 4", "Area", "last week"),
    calc("38 × 4 =", "152", "Multiply 2-digit by 1-digit", "last month"),
    Wm(wq("Round 2,481 to the nearest 100.", None, "{B}"), "2,500", "Round 2,481 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G3_Understand_angles_as_turns", warm_h=30, check_h=46,
    tools=["turns", "angle", "clock"],
    grade="Grade 3",
    title="Understand angles as turns",
    ican="I can describe a turn by its size and its direction.",
    ccss="4.MD.C.5",
    wrm="WRM Year 4 · Summer Block 4 · Step 1",
    prereq=[
        dict(q=wq("Write the way the arrow points.", arrow("right", 120)) + big("{B}"), a="right", slide="up, down, left or right?"),
        dict(q=wq("Circle the right angle.", angles_row([(50, 10), (90, 0), (140, 0)], R=100)) + fr(pick("A", "B", "C")), a="B",
             slide="Which angle is a right angle?"),
        dict(q=wq("How many quarters make 1 whole?", quarters_circle()) + big("{B} quarters"), a="4", slide="___ quarters make 1 whole."),
    ],
    intro=dict(
        vocab=[("quarter turn", "1 of 4 equal parts of a full turn"), ("clockwise", "the way the hands of a clock turn"),
               ("counterclockwise", "the other way: against the hands of a clock")],
        svg=turn("up", 0.25, True, s=220),
        rule="Say the size of the turn. Then say the direction.",
        stem="The arrow makes a ___ turn ___.",
    ),
    ido=[
        dict(prompt="Write the size and the direction of the turn.", svg=turn("up", 0.25, True), work=WR, a="a quarter turn clockwise", notes="The arrow starts up and ends right: a quarter of a full turn, the way a clock turns."),
        dict(prompt="Write the size and the direction of the turn.", svg=turn("up", 0.5, False), work=WR, a="a half turn counterclockwise", notes="Up to down is 2 quarter turns: a half turn. The arc goes against the clock."),
        dict(prompt="Mo faces north. Mo makes a quarter turn clockwise. Which way does Mo face now?", svg=compass4(face="N"),
             work=fr("Mo faces {B}."), a="east", notes="Turn the way the clock turns: north to east is a quarter turn."),
    ],
    wedo=[
        dict(prompt="Circle the size of the turn.", svg=turn("right", 0.75, True), work=SIZE3, a="three-quarter turn (clockwise)"),
        dict(prompt="Circle the direction of the turn.", svg=turn("left", 0.25, False), work=DIR3, a="counterclockwise (a quarter turn)"),
        dict(prompt="The minute hand turns from 12 to 6. Circle the turn.", svg=clock_turn(0, 6), work=mc(TURNS), a="b) half turn"),
        dict(prompt="Tiny says: “A half turn clockwise and a half turn counterclockwise end in the same place.” Circle True or False.",
             svg=turns_row([0.5], R=80), work=TF, a="True. Both end facing the opposite way."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the size of the turn.", svg=turn("up", 0.5, True), work=SIZE3, a="half turn"),
        dict(stars=1, prompt="Circle the direction of the turn.", svg=turn("down", 0.25, True), work=DIR3, a="clockwise (a quarter turn)"),
        dict(stars=1, prompt="Draw the arrow after a quarter turn clockwise.", svg=W(turn("up", 0.25, True, s=280, show_end=False)), work="",
             a="An arrow pointing right"),
        dict(stars=2, prompt="Sara faces east. Sara makes a half turn. Which way does Sara face now?", svg=compass4(face="E"),
             work=fr("Sara faces {B}."), a="west"),
        dict(stars=2, prompt="The arrow points up. Circle all the turns that end with the arrow pointing down.",
             work=mc(["half turn clockwise", "quarter turn clockwise", "half turn counterclockwise", "full turn"]), a="a) and c)"),
        dict(stars=2, prompt="The minute hand turns from 12 to 9, clockwise. Circle the turn.", svg=clock_turn(0, 9), work=mc(TURNS),
             a="c) three-quarter turn"),
        dict(stars=3, prompt="Ali faces north. 1. Ali makes a quarter turn clockwise. 2. Then Ali makes a half turn. Which way does Ali face now?",
             svg=compass4(face="N"), work=frs("After turn 1: {B}", "After turn 2: {B}"), a="east; west", multistep=True),
        dict(stars=3, prompt="The arrow points up. Tiny says: “A three-quarter turn clockwise ends in the same place as a quarter turn counterclockwise.” Circle True or False. Explain.",
             work=TF + fr("Both turns end pointing {B}."), a="True. Both end pointing left.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="The arrow starts pointing up. It ends pointing right. Write the size and the direction of the turn.", svg=turn("up", 0.25, True, s=170),
             work=WR, a="a quarter turn clockwise"),
        dict(wide=True, prompt="I face north. I make a half turn. Which way do I face now?", svg=compass4(face="N", R=90),
             work=fr("I face {B}."), a="south"),
    ],
)
L["student_intro"] = "In this lesson we will describe turns. We say the size and the direction."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, place value counters for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 1 · Understand angles as turns"
L["guide_url"] = "https://drive.google.com/file/d/166DUmsOY2rh1pNEzdpJyX39-kxkdZIV6/view"
L["guide"] = guide(
    one="An angle is an amount of turn. Describe a turn by its size and direction: “The ___ has made a ___ turn ___.”",
    dnm="give BOTH the size and the direction. A half turn ends in the same place either way; a quarter turn does not.",
    model="An arrow on a turning circle; students stand and turn with it; the minute hand of a clock.",
    avoid="Degrees (G4); left and right as turn words (use clockwise and counterclockwise); “anticlockwise” (US: counterclockwise).",
    strands=["multiply (fluency)", "area (last week)", "multiply 2-digit by 1-digit (last month)", "rounding (last term)"],
    checks=["Names the way an arrow points.", "Finds a right angle.", "4 quarters make 1 whole."],
    gate="if clockwise is new, turn a real clock's hands and say “clockwise” every time first.",
    vocab=[("quarter turn", "1 of 4 equal parts of a full turn"), ("clockwise", "the way the hands of a clock turn"),
           ("counterclockwise", "the other way: against the hands of a clock")],
    words=["“Where does it start? Where does it end?”", "“How many quarter turns?”", "“Which way: clockwise or counterclockwise?”"],
    routine="Point to the start, follow the arc, count the quarter turns, say the direction.",
    route=["Stand up: turn a quarter, a half, a three-quarter and a full turn.", "Name the direction with a clock.",
           "Describe arrow turns: size, then direction.", "Turn to face compass directions.",
           "Turns on a clock: 12 to 3, 12 to 6, 12 to 9.", "Then 2-step turns and same-place turns."],
    ido_watch=["<b>Gives only the size:</b> “Which way did it turn? Follow the arc.”",
               "<b>Mixes clockwise and counterclockwise:</b> “Hold up the clock. Turn the hand the same way.”"],
    talk="Partner A turns their body; partner B describes it: “You made a ___ turn ___.” Swap.",
    wedo_watch=["<b>Names a three-quarter turn as a quarter turn:</b> “Count the quarters with your finger: 1, 2, 3.”",
                "<b>Says the half turns end in different places:</b> “Try both with your arrow.”"],
    stuck="Give an arrow card on a paper fastener and a 4-part circle; count quarter turns aloud.",
    indep="Check every student's first ★ problem within 2 minutes. An arrow card on every desk.",
    skip="Protect: size and direction of one turn. Leave the 2-step and Explain items until it is secure.",
    exits=["Quarter turn clockwise.", "South."],
    show="Turn an arrow from up to left. “Describe it 2 ways.” (Quarter turn counterclockwise or three-quarter turn clockwise.)",
    stems="“The arrow makes a ___ turn ___.” “___ faces ___ now.” “The minute hand makes a ___ turn.”",
    support="Arrow cards on paper fasteners, a teaching clock, N E S W signs on the classroom walls.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter turn, clockwise, counterclockwise.",
                      point="A full turn has 4 equal quarter turns, so we can count the size of a turn in quarters, like a fraction.",
                      ell="Turn a clock hand: “clockwise”. Turn it back: “counterclockwise”. Students turn their arms and echo.",
                      student="“The arrow makes a quarter turn clockwise.” Rehearse: choral, partner, on your own.",
                      tier2="Students stand and turn a quarter turn each time the teacher claps, counting the quarters.",
                      watch="Students who say left or right for the direction. Response: “Use the clock words.”")

attach(L, {
    "prereq": [
        N("In this problem we name a way.", "The arrow points right.", ["Look at the tip.", "Write right."], "Frame: “The arrow points right.”",
          "Point the same way with your arm.", "Writing left. Response: “Which hand do you write with?”", tools=[TU("right")]),
        N("In this problem we find a right angle.", "B is a quarter turn: a right angle.", ["Use a checker.", "Circle B."], "Frame: “B is a right angle.”",
          "Use a folded paper checker.", "Circling C. Response: “Is it wider than the checker?”", tools=[{"k": "angle", "deg": 90}]),
        N("In this problem we count quarters.", "4 equal quarters make 1 whole.", ["Count the parts.", "Write 4."], "Frame: “4 quarters make 1 whole.”",
          "Fold a paper circle twice.", "Writing 2. Response: “Count all the parts.”"),
    ],
    "ido": [
        N("In this problem we describe a turn.", "Up to right is 1 of 4 quarter turns, the way a clock turns.", ["Start: up.", "End: right.", "Quarter turn clockwise."],
          "Frame: “The arrow makes a quarter turn clockwise.”", "Turn an arrow card with the picture.", "Saying only “quarter”. Response: “Which way?”",
          say="“Where does it start? Where does it end?”", tools=[TU("up")]),
        N("In this problem the turn is a half turn.", "Up to down is 2 quarter turns: a half turn; the arc goes against the clock.",
          ["Count the quarters: 2.", "Follow the arc: counterclockwise."], "Frame: “It makes a half turn counterclockwise.”",
          "Count 2 quarters with your finger on the arc.", "Saying a quarter turn. Response: “Count the quarters.”", tools=[TU("up")]),
        N("In this problem Mo faces north.", "North to east is a quarter turn clockwise.", ["Start: north.", "Turn the way a clock turns.", "Mo faces east."],
          "Frame: “Mo faces east.”", "Students stand, face the north sign and turn.", "Saying west. Response: “Clockwise goes to the right from north.”",
          student="“Mo faces east now.”", tools=[TU("up")]),
    ],
    "wedo": [
        N("In this problem the turn is big.", "3 quarter turns clockwise: three-quarter turn.", ["Count the quarters: 3.", "Clockwise."],
          "Frame: “It makes a three-quarter turn clockwise.”", "Count each quarter aloud.", "Saying quarter turn counterclockwise. Response: “Follow the arc.”", tools=[TU("right")]),
        N("In this problem the arrow turns back.", "Left to down, against the clock: a quarter turn counterclockwise.", ["Count: 1 quarter.", "Counterclockwise."],
          "Frame: “It makes a quarter turn counterclockwise.”", "Turn a clock hand backwards.", "Saying clockwise. Response: “Is that the way a clock turns?”", tools=[TU("left")]),
        N("In this problem the minute hand turns.", "12 to 6 is half way around: a half turn.", ["Start at 12.", "End at 6.", "Circle half turn."],
          "Frame: “12 to 6 is a half turn.”", "Move a clock hand from 12 to 6.", "Circling quarter. Response: “How far around is 6?”", tools=[{"k": "clock", "time": "12:30"}]),
        N("In this problem we check Tiny's idea.", "A half turn either way ends facing the opposite way: True.", ["Do it clockwise.", "Do it counterclockwise.", "Circle True."],
          "Frame: “Both end in the same place.”", "Turn the arrow card both ways.", "Circling False. Response: “Try it.”", tools=[TU("up")]),
    ],
    "youdo": [
        N("In this problem we describe a half turn.", "Up to down is a half turn; the arc goes clockwise.", ["Count: 2 quarters.", "Follow the arc."],
          "Frame: “A half turn clockwise.”", "Use an arrow card.", "Circling quarter. Response: “Count the quarters.”", tell="“Count the quarter turns.”", tools=[TU("up")]),
        N("In this problem the arrow starts down.", "Down to left, clockwise: a quarter turn clockwise.", ["Start: down.", "End: left.", "Circle quarter and clockwise."],
          "Frame: “A quarter turn clockwise.”", "Turn the paper so the start points up.", "Circling counterclockwise. Response: “Follow the arc.”",
          tell="“Find the start first.”", tools=[TU("down")]),
        N("In this problem we draw the end arrow.", "A quarter turn clockwise from up ends pointing right.", ["Turn your finger a quarter turn.", "Draw the arrow pointing right."],
          "Frame: “It points right.”", "Use an arrow card to try it first.", "Drawing left. Response: “Clockwise goes the way of the clock.”",
          tell="“Turn the way the clock turns.”", tools=[TU("up")]),
        N("In this problem Sara faces east.", "A half turn faces the opposite way: west.", ["Start: east.", "Turn 2 quarters.", "Sara faces west."],
          "Frame: “Sara faces west.”", "Stand and turn.", "Writing north or south. Response: “A half turn is 2 quarters.”",
          tell="“A half turn faces the other way.”", tools=[TU("right")]),
        N("In this problem we circle all that work.", "Both half turns go from up to down; a quarter turn ends right; a full turn ends up.",
          ["Try each turn with an arrow card.", "Circle a) and c)."], "Frame: “A half turn ends pointing down.”",
          "Try each with the arrow card.", "Circling only one. Response: “Check all 4.”", tell="“Circle all. There may be more than 1.”", tools=[TU("up")]),
        N("In this problem the minute hand turns.", "12 to 9 clockwise is 3 quarters: three-quarter turn.", ["Count: 12 to 3, 3 to 6, 6 to 9.", "Circle three-quarter."],
          "Frame: “12 to 9 is a three-quarter turn.”", "Move a clock hand.", "Circling quarter (9 to 12 the short way). Response: “Clockwise from 12.”",
          tell="“Count the quarters.”", tools=[{"k": "clock", "time": "12:45"}]),
        N("In this problem Ali makes 2 turns.", "North, quarter clockwise is east; a half turn from east is west.", ["Turn 1: north to east.", "Turn 2: east to west.", "Write west."],
          "Frame: “After turn 1 Ali faces ___.”", "Stand and do each turn.", "Doing both turns from north. Response: “Start turn 2 where turn 1 ends.”",
          tell="“Do 1 turn at a time.”", reveals="Combines 2 turns. Skip if overloaded.", tools=[TU("up")]),
        N("In this problem we explain why Tiny is right.", "3 quarters clockwise and 1 quarter counterclockwise both end pointing left: together they make a full turn.",
          ["Try 3 quarters clockwise: left.", "Try 1 quarter counterclockwise: left.", "Circle True."], "Frame: “Both end pointing left.”",
          "Use an arrow card for each turn.", "Circling False. Response: “Try both turns.”",
          tell="“Try both with your arrow.”", reveals="Links turns that make a full turn. Skip if overloaded.", tools=[TU("up")]),
    ],
    "exit": [
        N("In this problem we describe a turn.", "Up to right: quarter turn clockwise.", ["Size, then direction."], "Read the question aloud.",
          "Read aloud; no prompting.", "Only the size. Note it.", reveals="Size and direction of one turn."),
        N("In this problem I make a half turn.", "North, half turn: south.", ["A half turn faces the other way."], "Read the question aloud.",
          "Read aloud.", "Writing east. Note it.", reveals="Effect of a half turn on facing."),
    ],
})
