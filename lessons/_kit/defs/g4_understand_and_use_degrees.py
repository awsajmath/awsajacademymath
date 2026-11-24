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
    Wm(wq("Write 0.7 as a percentage.", None, "{B} %"), "70%", "0.7 = ___ %", "Percentages", "last week"),
    Wm(wq("Circle the greater decimal.", None, '<span class="pick">0.63</span> <span class="pick">0.7</span>'), "0.7",
       "0.63 or 0.7: which is greater?", "Compare decimals", "last month"),
    calc("2,456 + 3,875 =", "6,331", "Add 4-digit numbers", "last term"),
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
        dict(q=wq("Circle the obtuse angle.", angles_row([(45, 0), (90, 0), (130, 0)], R=100)) + fr(pick("A", "B", "C")), a="C",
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
        dict(prompt="Tiny faces north. Tiny turns 90° clockwise. Which way does Tiny face now?", svg=compass4(face="N"),
             work=fr("Tiny faces {B}."), a="east"),
        dict(prompt="The minute hand turns from 12 to 3. How many degrees does it turn?", svg=clock_turn(0, 3), work=fr("It turns {B}°."), a="90°"),
        dict(prompt="Circle the angle that is greater than 90° and less than 180°.", work=mc(["45°", "90°", "135°", "200°"]), a="c) 135°"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the degrees.", work=frs("A quarter turn = {B}°", "A half turn = {B}°"), a="90°; 180°"),
        dict(stars=1, prompt="Write the degrees.", svg=turn_deg(0.75, R=100), work=fr("A three-quarter turn = {B}°"), a="270°"),
        dict(stars=1, prompt="Ali faces east. Ali turns 180°. Which way does Ali face now?", svg=compass4(face="E"),
             work=fr("Ali faces {B}."), a="west"),
        dict(stars=2, prompt="Circle acute, right or obtuse.", work=KR(45, 90, 120, 179),
             a="acute, right, obtuse, obtuse"),
        dict(stars=2, prompt="The minute hand turns from 12 to 6. How many degrees does it turn?", svg=clock_turn(0, 6),
             work=fr("It turns {B}°."), a="180°"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("2 right angles = 180°", "A full turn = 300°", "3 quarter turns = 270°"),
             a="True, False, True"),
        dict(stars=3, prompt="Mo turns 90° clockwise. Then Mo turns 180° clockwise. How many degrees does Mo turn in all? What turn is that?",
             work=frs("90° + 180° = {B}°", "That is a {B} turn."), a="270°; three-quarter turn", multistep=True),
        dict(stars=3, prompt="Tiny says: “A 360° turn is the same as a 300° turn.” Circle True or False. Explain.",
             work=TF + fr("A 360° turn is a {B} turn."), a="False. 360° is a full turn; 300° stops 60° short.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Circle acute, obtuse or right for each angle.", work=KR(89, 91, 174, 90),
             a="89° acute, 91° obtuse, 174° obtuse, 90° right"),
        dict(wide=True, prompt="Write the degrees.", work=frs("A full turn = {B}°", "A quarter turn = {B}°"), a="360°; 90°"),
    ],
)
L["student_intro"] = "In this lesson we will measure turns in degrees. A full turn is 360°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred grid for box 2, a place value chart for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 1 · Understand and use degrees"
L["guide_url"] = "https://drive.google.com/file/d/1XIW2pLa6WhHVMf5IfaVpDDpDQA9FpWUC/view"
L["guide"] = guide(
    one="An angle is the amount of turn, measured in degrees (°): quarter turn 90°, half turn 180°, three-quarter turn 270°, full turn 360°.",
    dnm="link each turn to its degrees through quarters: 360 ÷ 4 = 90. A right angle is exactly 90°: 89° is acute, 91° is obtuse.",
    model="A circle with the turn shaded; a compass; the minute hand of a clock.",
    avoid="Measuring with a protractor (next steps); reflex angles; reading the wrong scale.",
    strands=["multiply (fluency)", "percentages (last week)", "compare decimals (last month)", "add 4-digit numbers (last term)"],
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
    exits=["89° acute, 91° obtuse, 174° obtuse, 90° right.", "360°; 90°."],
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
        N("In this problem Tiny turns 90°.", "90° is a quarter turn: north to east.", ["90° is a quarter turn.", "Clockwise from north: east."],
          "Frame: “Tiny faces east.”", "Stand and turn.", "Writing west. Response: “Clockwise from north.”", tools=[TU]),
        N("In this problem the minute hand turns.", "12 to 3 is a quarter turn: 90°.", ["12 to 3: a quarter.", "Write 90°."], "Frame: “It turns 90°.”",
          "Move a clock hand.", "Writing 3 or 15. Response: “How many degrees in a quarter turn?”", tools=[{"k": "clock", "time": "12:15"}]),
        N("In this problem we choose an obtuse angle.", "135° is between 90° and 180°.", ["Check each.", "Circle c)."], "Frame: “135° is between 90° and 180°.”",
          "Mark 90 and 180 on a number line.", "Circling 200°. Response: “Is 200 less than 180?”", tools=[PR(135)]),
    ],
    "youdo": [
        N("In this problem we write 2 turns in degrees.", "Quarter 90°, half 180°.", ["Quarter: 90°.", "Half: 180°."], "Frame: “A half turn is 180°.”",
          "Use paper quarters.", "Writing 25 and 50. Response: “A full turn is 360.”", tell="“Write the ° sign.”", tools=[PR(90)]),
        N("In this problem we find a three-quarter turn.", "3 × 90 = 270°.", ["3 quarters.", "270°."], "Frame: “270°.”",
          "Count 90, 180, 270.", "Writing 75. Response: “3 lots of 90.”", tell="“Count in 90s.”", tools=[TU]),
        N("In this problem Ali turns 180°.", "180° is a half turn: east to west.", ["180° is a half turn.", "Face the other way."], "Frame: “Ali faces west.”",
          "Stand and turn.", "Writing north. Response: “A half turn faces the other way.”", tell="“180° is a half turn.”", tools=[TU]),
        N("In this problem we name angles from degrees.", "Less than 90°: acute. 90°: right. Between 90° and 180°: obtuse.", ["Compare each with 90°.", "Write the word."],
          "Frame: “___° is less than 90°, so it is acute.”", "Mark 90 on a number line.", "Calling 179° acute. Response: “Is 179 greater than 90?”",
          tell="“Compare with 90° every time.”", tools=[PR(45), PR(120)]),
        N("In this problem the minute hand turns.", "12 to 6 is a half turn: 180°.", ["12 to 6: a half.", "Write 180°."], "Frame: “It turns 180°.”",
          "Move a clock hand.", "Writing 30. Response: “Half a turn.”", tell="“A half turn is 180°.”", tools=[{"k": "clock", "time": "12:30"}]),
        N("In this problem we check 3 statements.", "180° is true; 300° is false (360°); 270° is true.", ["Check each line.", "Circle True or False."],
          "Frame: “This is false because ___.”", "Use paper quarters.", "Circling True for 300°. Response: “A full turn is 360°.”",
          tell="“Check each line.”", tools=[PR(180)]),
        N("In this problem Mo turns 2 times.", "90° + 180° = 270°, a three-quarter turn.", ["Add: 270°.", "270° is 3 quarters."],
          "Frame: “Mo turns 270° in all.”", "Act it out.", "Writing 180. Response: “Add both turns.”",
          tell="“Add the turns. Then name it.”", reveals="Adds turns. Skip if overloaded.", tools=[TU]),
        N("In this problem we explain why Tiny is wrong.", "360° is a full turn; 300° is 60° less, so it stops short.", ["360° is a full turn.", "300° is less.", "Circle False."],
          "Frame: “360° is a full turn, so Tiny is wrong.”", "Shade 300° and 360° on circles.", "Circling True. Response: “Are 360 and 300 equal?”",
          tell="“Think: what is a full turn?”", reveals="Knows 360° is a full turn. Skip if overloaded.", tools=[PR(180)]),
    ],
    "exit": [
        N("In this problem we name angles from degrees.", "89 acute, 91 obtuse, 174 obtuse, 90 right.", ["Compare with 90°."], "Read the question aloud.",
          "Read aloud.", "89 or 91 named right. Note it.", reveals="Classifies by degrees."),
        N("In this problem we write 2 turns.", "360°; 90°.", ["Full, then quarter."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 100 or 25. Note it.", reveals="Knows the benchmark degrees."),
    ],
})
