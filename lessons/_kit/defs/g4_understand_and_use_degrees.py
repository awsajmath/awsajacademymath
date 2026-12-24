"""Grade 4 · Understand and use degrees.
Sources: WRM Y5 Summer Block 1 (Shape) Step 1 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). An angle is the amount of turn, measured in degrees (°): a full turn is 360°, a half turn 180°, a
quarter turn (a right angle) 90°, a three-quarter turn 270°. Turns on a compass and the minute hand of a clock. CCSS
test type added: classify an angle from its degree measure as acute, right or obtuse (89°, 91°, 174°, 15°) (You Do and
Exit). Simplified for Grade 4 (SPED / ELL). Test formats practised: 4-option multiple choice, True / False, a 2-step
turn problem with its own working grid, "Explain". Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, tf_rows, turn, turn_deg, turns_row,
                        compass4, clock_turn, angles_row)

PR = lambda d: {"k": "protractor", "deg": d}
AK = lambda d: {"k": "angle", "deg": d}
TU = {"k": "turns", "start": "up"}
KR = lambda *ds: "".join(fr(f"{d}°&nbsp; " + pick("acute", "right", "obtuse")) for d in ds)

WARM4 = [
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(wq("How many seconds are in 2 minutes?", None, "{B} seconds"), "120", "2 minutes = ___ seconds", "Time", "last week"),
    Wm(wq("Circle the greater decimal.", None, '<span class="pick">0.63</span> <span class="pick">0.7</span>'), "0.7",
       "0.63 or 0.7: which is greater?", "Compare decimals", "last month"),
    calc("456 + 375 =", "831", "Add", "last term"),
]

L = dict(
    id="G4_Understand_and_use_degrees", warm_h=30, check_h=46,
    tools=["protractor", "angle", "turns", "clock"],
    grade="Grade 4",
    title="Understand and use degrees",
    ican="I can use degrees to measure turns: a full turn is 360°.",
    ccss="4.MD.C.5",
    wrm="WRM Year 5 · Summer Block 1 · Step 1",
    prereq=[
        dict(q=wq("Describe the turn.", turn("up", 0.25, True, s=150)) + big("{B} turn {B}"), a="quarter turn clockwise",
             slide="Size and direction of the turn"),
        calc("90 + 90 =", "180", "Add", "check"),
        dict(q=wq("Circle the obtuse angle.", angles_row([(45, 0), (90, 0), (130, 0)], R=100, cols=3)) + fr(pick("A", "B", "C")), a="C",
             slide="Which angle is greater than a right angle?"),
    ],
    intro=dict(
        vocab=[("degree (°)", "the unit we use to measure a turn"), ("right angle", "a quarter turn: 90°"),
               ("full turn", "all the way around: 360°")],
        svg=turns_row([0.25, 0.5, 0.75, 1], R=80, labels=["90°", "180°", "270°", "360°"]),
        rule="A full turn is 360°. A quarter turn is 90°.",
        stem="A ___ turn is ___°.",
    ),
    ido=[
        dict(prompt="Write how many degrees are in a full turn.", svg=turn_deg(1, R=100), work=fr("A full turn = {B}°"), a="360°",
             notes="We split a full turn into 360 equal small turns. Each one is 1 degree."),
        dict(prompt="A quarter turn is 1 of 4 equal parts of a full turn. Find the degrees.", svg=turn_deg(0.25, R=100),
             work=fr("360 ÷ 4 = {B}°"), a="90°", notes="4 quarter turns make 360°, so 1 quarter turn is 360 ÷ 4 = 90°: a right angle."),
        dict(prompt="Find the degrees in a three-quarter turn.", svg=turn_deg(0.75, R=100), work=fr("90 + 90 + 90 = {B}°"), a="270°",
             notes="3 quarter turns: 3 × 90 = 270°."),
    ],
    wedo=[
        dict(prompt="Find the degrees in a half turn.", svg=turn_deg(0.5, R=100), work=fr("A half turn = {B}°"), a="180°"),
        dict(prompt="Talal faces north. Talal turns 90° clockwise. Which way does Talal face now?", svg=compass4(face="N"),
             work=fr("Talal faces {B}."), a="east"),
        dict(prompt="The minute hand turns from 12 to 3. How many degrees does it turn?", svg=clock_turn(0, 3), work=fr("It turns {B}°."), a="90°"),
        dict(prompt="Circle the angle that is greater than 90° and less than 180°.", work=mc(["45°", "90°", "135°", "200°"]), a="c) 135°"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the degrees.", work=frs("A quarter turn = {B}°", "A half turn = {B}°"), a="90°; 180°"),
        dict(stars=1, prompt="The minute hand turns from 12 to 9. How many degrees does it turn?", svg=clock_turn(0, 9), work=fr("It turns {B}°."), a="270°"),
        dict(stars=1, prompt="Ali faces east. Ali turns 180°. Which way does Ali face now?", svg=compass4(face="E"),
             work=fr("Ali faces {B}."), a="west"),
        dict(stars=2, prompt="Circle acute, right or obtuse.", work=KR(45, 90, 120, 179),
             a="acute, right, obtuse, obtuse"),
        dict(stars=2, prompt="The minute hand turns from 3 to 9. How many degrees does it turn?", svg=clock_turn(3, 9),
             work=fr("It turns {B}°."), a="180°"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("2 right angles = 180°", "A full turn = 300°", "3 quarter turns = 270°"),
             a="True, False, True"),
        dict(stars=3, prompt="Mo turns 90° clockwise. Then Mo turns 180° clockwise. How many degrees does Mo turn in all? What turn is that?",
             work=frs("90° + 180° = {B}°", "That is a {B} turn."), a="270°; three-quarter turn", multistep=True),
        dict(stars=3, prompt="Amna says: “A 360° turn is the same as a 300° turn.” Circle True or False. Explain.",
             work=TF + fr("A 360° turn is a {B} turn."), a="False. 360° is a full turn; 300° stops 60° short.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Circle acute, obtuse or right for each angle.", work=KR(89, 91, 174, 90),
             a="89° acute, 91° obtuse, 174° obtuse, 90° right"),
        dict(wide=True, prompt="Sara faces north. Sara turns clockwise to face west. How many degrees does Sara turn?", svg=compass4(face="N"),
             work=fr("Sara turns {B}°."), a="270°"),
    ],
)
L["student_intro"] = "In this lesson we will measure turns in degrees. A full turn is 360°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock with a second hand for box 2, a place value chart for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 1 · Understand and use degrees"
L["guide_url"] = "https://drive.google.com/file/d/1XIW2pLa6WhHVMf5IfaVpDDpDQA9FpWUC/view"
L["guide"] = guide(
    one="An angle is the amount of turn, measured in degrees (°): quarter turn 90°, half turn 180°, three-quarter turn 270°, full turn 360°.",
    dnm="link each turn to its degrees through quarters: 360 ÷ 4 = 90. A right angle is exactly 90°: 89° is acute, 91° is obtuse.",
    model="A circle with the turn shaded; a compass; the minute hand of a clock.",
    avoid="Measuring with a protractor (next steps); reflex angles; reading the wrong scale.",
    strands=["multiply (fluency)", "time (last week)", "compare decimals (last month)", "add (last term)"],
    checks=["Describes a quarter turn clockwise.", "90 + 90 = 180.", "Finds the obtuse angle."],
    gate="if quarter, half and three-quarter turns are not secure, turn bodies and arrows first (G3 turns lesson).",
    vocab=[("degree (°)", "the unit we use to measure a turn"), ("right angle", "a quarter turn: 90°"),
           ("full turn", "all the way around: 360°")],
    words=["“How many quarter turns? How many degrees in each?”", "“A full turn is 360°.”", "“Is it less than, equal to or greater than 90°?”"],
    routine="Say the turn, count the quarter turns, × 90, write the ° sign.",
    route=["Recall quarter, half, three-quarter and full turns.", "A full turn is 360 degrees; write the ° sign.",
           "360 ÷ 4 = 90: a quarter turn is a right angle.", "Half 180°, three-quarter 270°.",
           "Use degrees on a compass and a clock.", "Then name angles from their degrees: acute, right, obtuse."],
    ido_watch=["<b>Says a quarter turn is 25°:</b> “Quarter of 360, not of 100.”",
               "<b>Writes 270 without °:</b> “Degrees need the ° sign.”"],
    talk="Partner A says a turn; partner B says the degrees: “A ___ turn is ___°.” Swap.",
    wedo_watch=["<b>Turns the wrong way on the compass:</b> “Clockwise: north to east.”",
                "<b>Circles 200°:</b> “Is 200 less than 180?”"],
    stuck="Use a circle cut into 4 quarters labeled 90°; add pieces to build each turn.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: quarter 90°, half 180°, full 360° and acute, right, obtuse. Leave the 2-step and Explain items until it is secure.",
    exits=["89° acute, 91° obtuse, 174° obtuse, 90° right.", "Sara: north to west clockwise is 270°."],
    show="Write 89° and 91°. “Which is acute? How do you know?” (89° is less than 90°.)",
    stems="“A ___ turn is ___°.” “___° is less than 90°, so it is acute.” “___° is greater than 90°, so it is obtuse.”",
    support="Paper circles in quarters, a compass on the floor, a teaching clock, an angle maker.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: degree, right angle, full turn.",
                      point="A full turn is split into 360 equal small turns called degrees, so quarter turns are 360 ÷ 4 = 90° each.",
                      ell="Draw a full circle with your arm: “360 degrees.” A quarter: “90 degrees.” Students echo and copy.",
                      student="“A quarter turn is 90°.” Rehearse: choral, partner, on your own.",
                      tier2="Students build turns with paper quarter circles labeled 90° and add the degrees.",
                      watch="Students who think a full turn is 100°. Response: “A full turn is 360°.”")

attach(L, {
    "prereq": [
        N("In this problem we describe a turn.", "Up to right, the way a clock turns: a quarter turn clockwise.", ["Size: quarter.", "Direction: clockwise."],
          "Frame: “A quarter turn clockwise.”", "Turn an arrow card.", "Only the size. Response: “Which way?”", tools=[TU]),
        N("In this problem we add 2 nineties.", "9 tens + 9 tens = 18 tens = 180.", ["9 + 9 = 18.", "Write 180."], "Frame: “90 + 90 = 180.”",
          "Use tens counters.", "Writing 1,800. Response: “18 tens.”"),
        N("In this problem we find an obtuse angle.", "C is greater than a right angle.", ["Compare each with a right angle.", "Circle C."],
          "Frame: “C is obtuse.”", "Use a paper right angle checker.", "Circling A. Response: “Is it greater or less?”", tools=[AK(130)]),
    ],
    "ido": [
        N("In this problem we meet 360°.", "A full turn is split into 360 equal small turns: 360 degrees.", ["Trace all the way around.", "Say 360 degrees.", "Write 360°."],
          "Frame: “A full turn is 360°.”", "Turn your whole body once.", "Writing 100. Response: “A full turn is 360°.”",
          say="“How many degrees in a full turn?”", tools=[PR(180)]),
        N("In this problem we find a quarter turn.", "4 equal quarters share 360: 360 ÷ 4 = 90°.", ["A full turn: 360°.", "4 quarters.", "360 ÷ 4 = 90°."],
          "Frame: “A quarter turn is 90°.”", "Fold a paper circle into 4.", "Writing 25. Response: “A quarter of 360.”", tools=[PR(90)]),
        N("In this problem we find a three-quarter turn.", "3 quarter turns: 90 + 90 + 90 = 270°.", ["Count the quarters: 3.", "Add 90 three times.", "Write 270°."],
          "Frame: “A three-quarter turn is 270°.”", "Put 3 paper quarters together.", "Writing 180. Response: “Count the quarters: 3.”",
          student="“3 quarter turns is 270°.”", tools=[TU]),
    ],
    "wedo": [
        N("In this problem we find a half turn.", "2 quarter turns: 90 + 90 = 180°, a straight line.", ["2 quarters.", "90 + 90 = 180°."],
          "Frame: “A half turn is 180°.”", "Put 2 paper quarters together.", "Writing 50. Response: “Half of 360.”", tools=[PR(180)]),
        N("In this problem Talal turns 90°.", "90° is a quarter turn: north to east.", ["90° is a quarter turn.", "Clockwise from north: east."],
          "Frame: “Talal faces east.”", "Stand and turn.", "Writing west. Response: “Clockwise from north.”", tools=[TU]),
        N("In this problem the minute hand turns.", "12 to 3 is a quarter turn: 90°.", ["12 to 3: a quarter.", "Write 90°."], "Frame: “It turns 90°.”",
          "Move a clock hand.", "Writing 3 or 15. Response: “How many degrees in a quarter turn?”", tools=[{"k": "clock", "time": "12:15"}]),
        N("In this problem we choose an obtuse angle.", "135° is between 90° and 180°.", ["Check each.", "Circle c)."], "Frame: “135° is between 90° and 180°.”",
          "Mark 90 and 180 on a number line.", "Circling 200°. Response: “Is 200 less than 180?”", tools=[PR(135)]),
    ],
    "youdo": [
        N("In this problem we write 2 turns in degrees.", "Quarter 90°, half 180°.", ["Quarter: 90°.", "Half: 180°."], "Frame: “A half turn is 180°.”",
          "Use paper quarters.", "Writing 25 and 50. Response: “A full turn is 360.”", tell="“Write the ° sign.”", tools=[PR(90)]),
        N("In this problem the minute hand turns to 9.", "12 to 9 is 3 quarter turns: 3 × 90 = 270°.", ["12 to 3, 3 to 6, 6 to 9: 3 quarters.", "90 + 90 + 90 = 270°."], "Frame: “It turns 270°.”",
          "Move a clock hand, stopping at 3, 6 and 9.", "Writing 9 or 45. Response: “How many quarter turns? Each is 90°.”", tell="“Count in 90s.”", tools=[TU]),
        N("In this problem Ali turns 180°.", "180° is a half turn: east to west.", ["180° is a half turn.", "Face the other way."], "Frame: “Ali faces west.”",
          "Stand and turn.", "Writing north. Response: “A half turn faces the other way.”", tell="“180° is a half turn.”", tools=[TU]),
        N("In this problem we name angles from degrees.", "Less than 90°: acute. 90°: right. Between 90° and 180°: obtuse.", ["Compare each with 90°.", "Write the word."],
          "Frame: “___° is less than 90°, so it is acute.”", "Mark 90 on a number line.", "Calling 179° acute. Response: “Is 179 greater than 90?”",
          tell="“Compare with 90° every time.”", tools=[PR(45), PR(120)]),
        N("In this problem the minute hand turns.", "3 to 9 is a half turn: 180°.", ["3 to 9: a half.", "Write 180°."], "Frame: “It turns 180°.”",
          "Move a clock hand.", "Writing 30. Response: “Half a turn.”", tell="“A half turn is 180°.”", tools=[{"k": "clock", "time": "12:30"}]),
        N("In this problem we check 3 statements.", "180° is true; 300° is false (360°); 270° is true.", ["Check each line.", "Circle True or False."],
          "Frame: “This is false because ___.”", "Use paper quarters.", "Circling True for 300°. Response: “A full turn is 360°.”",
          tell="“Check each line.”", tools=[PR(180)]),
        N("In this problem Mo turns 2 times.", "90° + 180° = 270°, a three-quarter turn.", ["Add: 270°.", "270° is 3 quarters."],
          "Frame: “Mo turns 270° in all.”", "Act it out.", "Writing 180. Response: “Add both turns.”",
          tell="“Add the turns. Then name it.”", reveals="Adds turns. Skip if overloaded.", tools=[TU]),
        N("In this problem we explain why Amna is wrong.", "360° is a full turn; 300° is 60° less, so it stops short.", ["360° is a full turn.", "300° is less.", "Circle False."],
          "Frame: “360° is a full turn, so Amna is wrong.”", "Shade 300° and 360° on circles.", "Circling True. Response: “Are 360 and 300 equal?”",
          tell="“Think: what is a full turn?”", reveals="Knows 360° is a full turn. Skip if overloaded.", tools=[PR(180)]),
    ],
    "exit": [
        N("In this problem we name angles from degrees.", "89 acute, 91 obtuse, 174 obtuse, 90 right.", ["Compare with 90°."], "Read the question aloud.",
          "Read aloud.", "89 or 91 named right. Note it.", reveals="Classifies by degrees."),
        N("In this problem Sara turns.", "North to west clockwise is 3 quarter turns (east, south, west): 270°.", ["Count the quarter turns: 3.", "3 × 90 = 270°."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 90 (turned counterclockwise). Note it.", reveals="Links quarter turns to degrees on a compass."),
    ],
})


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _tn(turn, start="up", dirn="clockwise", **k):
    return {"k": "turns", "start": start, "turn": turn, "dir": dirn, "end": True, **k}


def _q(n, name):
    """support for a turn of n quarter turns."""
    return (["Use a paper circle cut into 4 quarters, each labeled 90°.", f"Put {n} quarter{'s' if n > 1 else ''} together: the {name}.",
             f"Add the labels: {' + '.join(['90'] * n)} = {90 * n}°."],
            ["Draw a circle and split it into 4 quarters.", f"Shade {n} quarter{'s' if n > 1 else ''}.", f"Write 90° in each: {90 * n}°."],
            f"“Each quarter turn is 90°. {n} quarter turn{'s' if n > 1 else ''} {'is' if n == 1 else 'are'} {90 * n}°.”")


COMPASS = ["north", "east", "south", "west"]

_SUP = {
    "prereq": [
        ([_tn("quarter", hide=True)],
         ["Stand facing the board.", "Turn right, the way clock hands go, to face the wall.", "Say: a quarter turn clockwise."],
         ["Draw the arrow pointing up.", "Draw it again pointing right.", "Draw a curved arrow the clockwise way: a quarter turn."],
         "“Size: quarter. Direction: clockwise, the way a clock turns.”"),
        ([{"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 90, 180], "jumps": [[0, 90, "+ 90"], [90, 180, "+ 90"]]}],
         ["Take 9 ten rods and 9 more ten rods.", "Count the tens: 18 tens.", "18 tens is 180."],
         ["Draw a number line 0 to 180.", "Jump 90, then 90 more.", "Land on 180."],
         "“9 tens and 9 tens is 18 tens: 180.”"),
        ([{"k": "angle", "deg": 130}, {"k": "angle", "deg": 45}],
         ["Fold a paper corner: that is a right angle.", "Hold it on each angle.", "The angle that opens wider than the corner is obtuse: C."],
         ["Draw a square corner mark on a right angle.", "Compare A, B and C with it.", "C is wider: obtuse."],
         "“Obtuse is greater than a right angle.”"),
    ],
    "ido": [
        ([_tn("full"), {"k": "protractor", "deg": 180, "protractor": True}], *_q(4, "full turn")),
        ([_tn("quarter"), {"k": "angle", "deg": 90}],
         ["Fold a paper circle in half, then in half again: 4 equal parts.", "Share 360 equally into 4 parts.", "Each part: 90°."],
         ["Draw a bar of 360 split into 4 equal parts.", "360 ÷ 4 = 90.", "1 part is a quarter turn: 90°."],
         "“4 equal quarter turns make 360°, so 1 quarter turn is 90°.”"),
        ([_tn("three-quarter"), {"k": "angle", "deg": 180, "split": 90}], *_q(3, "three-quarter turn")),
    ],
    "wedo": [
        ([_tn("half"), {"k": "angle", "deg": 180}], *_q(2, "half turn")),
        ([_tn("quarter", around=["north", "east", "south", "west"])],
         ["Stand facing a north sign.", "Make a quarter turn clockwise: 90°.", "Read the sign you face: east."],
         ["Draw the compass.", "Draw a curved arrow from N a quarter of the way around clockwise.", "It ends at E."],
         "“90° is a quarter turn. Clockwise from north is east.”"),
        ([{"k": "clock", "time": "12:00", "to": "12:15"}, _tn("quarter")],
         ["Hold a teaching clock with the minute hand on 12.", "Move it to 3.", "That is a quarter of the way around: 90°."],
         ["Draw the clock.", "Shade from 12 to 3: a quarter.", "Write 90°."],
         "“12 to 3 is a quarter turn, so 90°.”"),
        ([{"k": "angle", "deg": 135}, {"k": "numberline", "from": 0, "to": 360, "step": 45, "labels": [0, 90, 180, 360], "marks": [45, 135, 200]}],
         ["Open the angle maker to 90°, then to 180°.", "Try 135°: it is between them.", "Circle c)."],
         ["Draw a number line 0 to 360.", "Mark 90 and 180.", "Only 135 is between them."],
         "“Between a right angle and a straight line: greater than 90°, less than 180°.”"),
    ],
    "youdo": [
        ([_tn("quarter"), _tn("half")],
         ["Use 2 paper quarters, each labeled 90°.", "1 quarter: 90°.", "2 quarters: a half turn, 180°."],
         ["Draw a circle in 4 quarters.", "Shade 1: 90°. Shade 2: 180°.", "Write both."],
         "“A quarter turn is 90°. A half turn is 2 quarters: 180°.”"),
        ([{"k": "clock", "time": "12:00", "to": "12:45"}, _tn("three-quarter")],
         ["Move the minute hand from 12 to 9, stopping at 3 and 6.", "Count the quarter turns: 3.", "90 + 90 + 90 = 270°."],
         ["Draw the clock.", "Shade 12 to 9: 3 quarters.", "Write 270°."],
         "“12 to 9 is 3 quarter turns: 270°.”"),
        ([_tn("half", start="right", around=["north", "east", "south", "west"])],
         ["Stand facing an east sign.", "Make a half turn: 180°.", "Read the sign you face: west."],
         ["Draw the compass.", "Draw an arrow from E half way around.", "It ends at W."],
         "“180° is a half turn. You face the other way.”"),
        ([{"k": "angle", "deg": 45}, {"k": "angle", "deg": 120}, {"k": "angle", "deg": 179}],
         ["Make each angle with the angle maker.", "Hold a paper right angle on it.", "Smaller: acute. Same: right. Wider: obtuse."],
         ["Draw a number line 0 to 180. Mark 90.", "Mark 45, 90, 120, 179.", "Left of 90: acute. On 90: right. Right of 90: obtuse."],
         "“Compare every angle with 90°.”"),
        ([{"k": "clock", "time": "12:15", "to": "12:45"}, _tn("half", start="right")],
         ["Move the minute hand from 3 to 9.", "Count the quarter turns: 2.", "90 + 90 = 180°."],
         ["Draw the clock.", "Shade 3 to 9: half.", "Write 180°."],
         "“3 to 9 is a half turn: 180°.”"),
        ([_tn("three-quarter"), _tn("full")],
         ["Use paper quarters labeled 90°.", "2 quarters: 180°. 4 quarters: 360°, not 300°.", "3 quarters: 270°."],
         ["Draw a circle for each line.", "Shade the quarters.", "Add 90s and compare."],
         "“Check each one with quarter turns of 90°.”"),
        ([_tn(1), _tn(2), _tn(3)],
         ["Stand up. Turn 90° clockwise: a quarter.", "Turn 180° more: 2 quarters.", "Count all the quarters: 3. That is 270°."],
         ["Draw a circle.", "Shade 1 quarter, then 2 more.", "90° + 180° = 270°: a three-quarter turn."],
         "“Add the turns, then name the turn.”"),
        ([_tn("full"), {"k": "angle", "deg": 180}],
         ["Turn all the way around: 4 quarters, 360°.", "Count 300° as 90, 180, 270, then 30 more.", "300° stops before the start: not a full turn."],
         ["Draw a circle. Shade 360°: all of it.", "Shade 300° on another: a gap is left.", "360° and 300° are not the same."],
         "“A full turn is 360°. 300° is 60° short.”"),
    ],
    "exit": [
        ([{"k": "angle", "deg": 89}, {"k": "angle", "deg": 91}, {"k": "angle", "deg": 174}],
         ["Make 89° and 91° with the angle maker.", "Hold a paper right angle on each.", "89°: just inside, acute. 91°: just outside, obtuse."],
         ["Draw a number line 80 to 100. Mark 90.", "Mark 89 and 91.", "Name each side of 90."],
         "“Only exactly 90° is right.”"),
        ([_tn("three-quarter", around=["north", "east", "south", "west"])],
         ["Stand facing a north sign.", "Turn clockwise: east, south, west.", "Count the quarter turns: 3 × 90 = 270°."],
         ["Draw the compass.", "Draw curved arrows N to E, E to S, S to W.", "3 quarters: 270°."],
         "“Clockwise from north to west is 3 quarter turns.”"),
    ],
}
for _k, _rows in _SUP.items():
    for _p_, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p_, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 8 × 7.", "Use 8 × 5 = 40 and 8 × 2 = 16.", "Write 56."],
         point="8 groups of 7: split 7 into 5 and 2, then add 40 + 16 = 56.",
         ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart: column 7, down to row 8.",
         watch="Writing 54 or 63. Response: “8 fives is 40. Add 8 twos.”", tools=[{"k": "multchart", "col": 7, "row": 8}],
         support=dict(concrete=["Make 8 rows of 7 cubes.", "Split each row into 5 and 2.", "40 + 16 = 56."],
                      visual=["Draw an 8 by 7 array.", "Split after 5 columns.", "40 + 16 = 56."],
                      say="“Split 7 into 5 and 2.”", tools=[{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we change minutes to seconds.", steps=["1 minute = 60 seconds.", "2 minutes = 60 + 60.", "Write 120."],
         point="Every minute is 60 seconds, so 2 minutes is 2 lots of 60.",
         ell="Frame: “2 minutes = ___ seconds.”", tier2="Clock with a second hand.",
         watch="Writing 100 or 200. Response: “A minute is 60 seconds, not 100.”", tools=[{"k": "convert", "pair": "min-s", "rows": [1, 2]}],
         support=dict(concrete=["Watch the second hand go all the way around: 60 seconds.", "Watch it go around again: 120.", "2 times around is 2 minutes."],
                      visual=["Draw 2 bars of 60.", "Add: 60 + 60.", "120 seconds."],
                      say="“Each minute is 60 seconds.”", tools=[{"k": "convert", "pair": "min-s", "rows": [1, 2]}])),
    _gd0(intro="In this box we compare 2 decimals.", steps=["Compare the tenths first: 6 tenths and 7 tenths.", "7 tenths is more.", "Circle 0.7."],
         point="0.7 is 70 hundredths and 0.63 is 63 hundredths, so 0.7 is greater, even with fewer digits.",
         ell="Frame: “0.7 is greater than 0.63.”", tier2="Place value chart with tenths and hundredths.",
         watch="Circling 0.63 (more digits). Response: “Compare the tenths first.”",
         tools=[{"k": "decimalgrid", "grid": 100, "shaded": 63}, {"k": "decimalgrid", "grid": 100, "shaded": 70}],
         support=dict(concrete=["Make 0.63 and 0.7 with place value counters.", "Compare the tenths: 6 and 7.", "0.7 has more tenths."],
                      visual=["Shade 63 squares on one hundred grid.", "Shade 70 squares on another.", "70 is more: 0.7 is greater."],
                      say="“0.7 is the same as 0.70. 70 hundredths is more than 63 hundredths.”",
                      tools=[{"k": "pvchart", "digits": "0.63", "cols": ["O", "t", "h"]}])),
    _gd0(intro="In this box we add with the column method.", steps=["Ones: 6 + 5 = 11. Exchange 10 ones for 1 ten.", "Tens: 5 + 7 + 1 = 13. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Answer 831."],
         point="Add each place. 10 of a place make 1 of the next, so we exchange.",
         ell="Frame: “456 plus 375 is ___.”", tier2="Grid paper with place value headings.",
         watch="Writing 7,121 (no exchanges). Response: “11 ones. Exchange 10 ones for 1 ten.”",
         tools=[{"k": "column", "op": "+", "a": "456", "b": "375"}],
         support=dict(concrete=["Make 456 and 375 with base 10.", "Put the ones together: 11. Exchange.", "Put the tens together: 13. Exchange. 831."],
                      visual=["Draw a number line from 456.", "Jump + 300 to 756, + 70 to 826, + 5 to 831.", "Write 831."],
                      say="“When a place has 10 or more, we exchange.”", tools=[{"k": "pvchart", "digits": 456, "cols": ["H", "T", "O"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "row": 8}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}}, {"k": "ratiotable", "rows": ["min", "s"], "pairs": [[1, 60], [2, 120]]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 63}, {"k": "pvchart", "digits": "0.63", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.63"]}],
        [{"k": "column", "op": "+", "a": "456", "b": "375"}, {"k": "base10", "a": 456, "b": 375, "op": "+"}, {"k": "pvchart", "digits": 456, "cols": ["H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True, "hide": True}, {"k": "angle", "deg": 90}, {"k": "clock", "time": "12:00", "to": "12:15"}],
        [{"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 90, 180], "jumps": [[0, 90, "+ 90"], [90, 180, "+ 90"]]}, {"k": "pvchart", "digits": "90"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [90, 90], "answer": 180}],
        [{"k": "angle", "deg": 130}, {"k": "protractor", "deg": 130}],
    ],
    "ido": [
        [{"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 360}, {"k": "protractor", "deg": 180, "protractor": True}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90}],
        [{"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 180, "split": 90}, {"k": "protractor", "deg": 180}],
    ],
    "wedo": [
        [{"k": "turns", "start": "up", "turn": "half", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 180}, {"k": "protractor", "deg": 180}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True, "around": ["north", "east", "south", "west"]}, {"k": "angle", "deg": 90}, {"k": "clock", "time": "12:00", "to": "12:15"}],
        [{"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 90}],
        [{"k": "angle", "deg": 135}, {"k": "protractor", "deg": 135}, {"k": "numberline", "from": 0, "to": 360, "step": 45, "labels": [0, 90, 180, 360], "marks": [45, 135, 200]}],
    ],
    "youdo": [
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 90}, {"k": "clock", "time": "12:00", "to": "12:15"}],
        [{"k": "clock", "time": "12:00", "to": "12:45"}, {"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 270}],
        [{"k": "turns", "start": "right", "turn": "half", "dir": "clockwise", "end": True, "around": ["north", "east", "south", "west"]}, {"k": "angle", "deg": 180}, {"k": "clock", "time": "12:00", "to": "12:30"}],
        [{"k": "angle", "deg": 45}, {"k": "protractor", "deg": 45}],
        [{"k": "clock", "time": "12:15", "to": "12:45"}, {"k": "turns", "start": "right", "turn": "half", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 180}],
        [{"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 270}, {"k": "clock", "time": "12:00", "to": "12:45"}],
        [{"k": "turns", "start": "up", "turn": 3, "dir": "clockwise", "end": True}, {"k": "angle", "deg": 270, "split": 90}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["90°", "180°"], "answer": "270°"}],
        [{"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 180}, {"k": "protractor", "deg": 180}],
    ],
    "exit": [
        [{"k": "angle", "deg": 89}, {"k": "protractor", "deg": 89}],
        [{"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True, "around": ["north", "east", "south", "west"]}, {"k": "angle", "deg": 270}, {"k": "clock", "time": "12:00", "to": "12:45"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}]),
        ({"k": "pvchart", "digits": "0.63", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 63}),
        ([{"k": "base10", "a": 456, "b": 375, "op": "+"}, {"k": "pvchart", "digits": 456, "cols": ["H", "T", "O"]}], {"k": "numberline", "from": 456, "to": 831, "open": True, "jumps": [[456, 831, "+375"]]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "clock", "time": "12:00", "to": "12:15"}),
        ([{"k": "base10", "a": 90, "b": 90, "op": "+"}, {"k": "pvchart", "digits": "90"}], {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 90, 180], "jumps": [[0, 90, "+ 90"], [90, 180, "+ 90"]]}),
        ({"k": "angle", "deg": 130}, {"k": "angle", "deg": 130}),
    ],
    "ido": [
        ({"k": "angle", "deg": 360}, {"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "angle", "deg": 90}),
        ({"k": "angle", "deg": 180, "split": 90}, {"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}),
    ],
    "wedo": [
        ({"k": "angle", "deg": 180}, {"k": "turns", "start": "up", "turn": "half", "dir": "clockwise", "end": True}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "clock", "time": "12:00", "to": "12:15"}),
        ({"k": "clock", "time": "12:00", "to": "12:15"}, {"k": "clock", "time": "12:00", "to": "12:15"}),
        ({"k": "angle", "deg": 135}, {"k": "numberline", "from": 0, "to": 360, "step": 45, "labels": [0, 90, 180, 360], "marks": [45, 135, 200]}),
    ],
    "youdo": [
        ({"k": "angle", "deg": 90}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}),
        ({"k": "angle", "deg": 270}, {"k": "clock", "time": "12:00", "to": "12:45"}),
        ({"k": "angle", "deg": 180}, {"k": "turns", "start": "right", "turn": "half", "dir": "clockwise", "end": True, "around": ["north", "east", "south", "west"]}),
        ({"k": "angle", "deg": 45}, {"k": "angle", "deg": 120}),
        ({"k": "angle", "deg": 180}, {"k": "clock", "time": "12:00", "to": "12:30"}),
        ({"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}, {"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}),
        ({"k": "turns", "start": "up", "turn": 1, "dir": "clockwise", "end": True}, {"k": "turns", "start": "up", "turn": 2, "dir": "clockwise", "end": True}),
        ({"k": "angle", "deg": 180}, {"k": "turns", "start": "up", "turn": "full", "dir": "clockwise", "end": True}),
    ],
    "exit": [
        ({"k": "angle", "deg": 89}, {"k": "angle", "deg": 91}),
        ({"k": "clock", "time": "12:00", "to": "12:45"}, {"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True, "around": ["north", "east", "south", "west"]}),
    ],
})
# ---- end best tools ----

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][0] = dict(wide=True, prompt="The minute hand turns from 12 to 6. How many degrees does it turn?", svg=clock_turn(0, 6), work='<p class="frame">It turns <span class="box"></span>°</p><p class="frame">A three-quarter turn = <span class="box"></span>°</p>',
                    a="180°; 270°", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;half&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}, {&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;three-quarter&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}]"></div><h4>Introduce</h4><p>In this problem the minute hand turns. We write 2 turns in degrees.</p><h4>Teaching point</h4><p>A quarter turn is 90°. 12 to 6 is a half turn: 90 + 90 = 180°. Three-quarter turn: 90 + 90 + 90 = 270°.</p><h4>How to do it</h4><ol><li>12 to 6: count the quarter turns. 12 to 3, then 3 to 6: 2.</li><li>Add 90° for each one: 90 + 90 = 180°.</li><li>A three-quarter turn has 3: 90 + 90 + 90 = 270°.</li></ol><h4>ELL access</h4><p>Read the question aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud.</p><h4>Watch for</h4><p>Writing 30 (the minutes) or 6. Note it: we want degrees, and a quarter turn is 90°.</p><h4>This shows</h4><p>Finds turns in degrees from quarter turns of 90°.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;half&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}, {&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;three-quarter&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}]"></div><h5>Concrete (hands-on)</h5><ol><li>Move the minute hand of a clock from 12 to 6. Stop at 3 on the way.</li><li>Count the quarter turns: 2. 90 + 90 = 180°.</li><li>Go on to 9: 3 quarter turns, 270°.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;half&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}]"></div><h5>Visual</h5><ol><li>Draw a circle in 4 quarters.</li><li>Shade 2: 90 + 90 = 180°.</li><li>Shade 1 more: 270°.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;three-quarter&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}]"></div><h5>Teacher words</h5><p>“Each quarter turn is 90°. Count the quarters, then add.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;turns&quot;, &quot;start&quot;: &quot;up&quot;, &quot;turn&quot;: &quot;three-quarter&quot;, &quot;dir&quot;: &quot;clockwise&quot;, &quot;end&quot;: true}, {&quot;k&quot;: &quot;angle&quot;, &quot;deg&quot;: 270, &quot;split&quot;: 90}, {&quot;k&quot;: &quot;clock&quot;, &quot;time&quot;: &quot;12:00&quot;, &quot;to&quot;: &quot;12:30&quot;, &quot;task&quot;: {&quot;t&quot;: &quot;turn&quot;, &quot;p&quot;: [{&quot;q&quot;: 2}, {&quot;q&quot;: 3}], &quot;ans&quot;: [&quot;180\\u00b0&quot;, &quot;270\\u00b0&quot;], &quot;fin&quot;: &quot;12 to 6 is [a:180\\u00b0]. A three-quarter turn is [a:270\\u00b0].&quot;, &quot;why&quot;: &quot;1 quarter turn is 90\\u00b0. Count in 90s.&quot;, &quot;echo&quot;: &quot;12 to 6: *180\\u00b0*. Three-quarter: *270\\u00b0*.&quot;, &quot;h&quot;: &quot;The degrees:&quot;, &quot;deg&quot;: 1, &quot;again&quot;: 1, &quot;show&quot;: &quot;180\\u00b0, 270\\u00b0&quot;}}]"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("89° acute, 91° obtuse, 174° obtuse, 90° right.", "12 to 6 is a half turn: 180°. A three-quarter turn is 270°. Shows: adds 90° for each quarter turn.")
L["guide"]["Exit"] = L["guide"]["Exit"].replace("Write 89° and 91°. “Which is acute? How do you know?” (89° is less than 90°.)", "“How many quarter turns make a three-quarter turn? How many degrees?” (3. 90 + 90 + 90 = 270°.)")
