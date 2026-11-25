"""G1 · Temperature (support block; WRM Year 2 content, W33).
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 9 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Temperature is measured in degrees Celsius (°C)
with a thermometer. Work out what each mark is worth first, then count up to the top of the red line; read between
numbered marks; colder is lower, warmer is higher. Pictures are our own: big plain thermometers with marked scales.
Contexts fit Qatar (a hot day in Doha). No temperatures below 0.
Test formats practised: multiple choice (a, b, c), True / False with "Explain", order numbers, a 2-step difference
problem with its own working grid (multistep=True). Year build yb65."""
from lessons import coins_svg
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, W, thermo, thermos
from defs._k_w09 import trk
from defs._yb26 import nline

NL = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}
C = "°C"

WARM4 = [
    calc("8 + 6 =", "14", "Addition facts", "fluency"),
    calc("Half of 14 =", "7", "Halving", "last week"),
    Wm(wq("Count the money.", coins_svg([10, 5, 5]), "{B} dirhams"), "20 dirhams", "Count the coins: 10 dh, 5 dh, 5 dh.", "Money", "last month"),
    Wm(wq("Count in 2s. What comes next?", trk([2, 4, 6, None], cell=70, h=60, fs=30)), "8", "2, 4, 6, ___", "Count in 2s", "last term"),
]

L = dict(
    id="G1_Temperature", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "multchart", "timer"],
    grade="Grade 1",
    title="Temperature",
    ican="I can read a thermometer in degrees Celsius (°C).",
    ccss="",
    wrm="WRM Year 2 · Spring Block 4 · Step 9",
    prereq=[
        dict(q=wq("Count in 10s. Write the missing number.", trk([10, 20, 30, None, 50], cell=70, h=60, fs=30)), a="40", slide="10, 20, 30, ___, 50"),
        dict(q=wq("Write the missing number.", nline(2, 5, blanks=(3,), unit=80, fs=26)), a="6", slide="0, 2, 4, ___, 8, 10"),
        dict(q=f'Which is greater? Circle it.{choices([25, 18])}', a="25", slide="Which is greater, 25 or 18?"),
    ],
    intro=dict(
        vocab=[("temperature", "how hot or cold something is"), ("thermometer", "a tool that measures temperature"),
               ("degrees Celsius", "the unit for temperature: °C")],
        svg=thermo(50, 5, 10, value=25),
        rule="Find what each mark is worth: 0, 5, 10. Count up to the top of the red line: 25 °C. Higher is warmer. Lower is colder.",
        stem="Each mark is worth ___. The temperature is ___ °C.",
    ),
    ido=[
        dict(prompt="Read the thermometer.", svg=thermo(20, 2, 10, value=14), work=frs("Each mark is {B}.", "It is {B} °C."), a="2 · 14 °C",
             notes="0 to 10 has 5 jumps, so each mark is 2. Count up in 2s from 10: 12, 14. It is 14 °C."),
        dict(prompt="Read the thermometer.", svg=thermo(50, 5, 10, value=35), work=fr("It is {B} °C."), a="35 °C",
             notes="Each mark is 5. The red line stops halfway between 30 and 40: 35 °C."),
        dict(prompt="Color the thermometer to show 30 °C.", svg=W(thermo(50, 5, 10, liquid=False, value=0)), a="Red line to 30 °C",
             notes="Find 30 on the scale. Color from the bulb up to 30. Stop on the mark."),
    ],
    wedo=[
        dict(prompt="Read the thermometer.", svg=thermo(100, 10, 20, value=70), work=fr("It is {B} °C."), a="70 °C"),
        dict(prompt="Tiny says: “It is 35 °C.” Circle True or False. Explain.", svg=thermo(40, 2, 10, value=38), work=TF + fr("It is {B} °C."),
             a="False. Each mark is 2. It is 38 °C."),
        dict(prompt="Which is warmer? Circle A or B.", svg=thermos([dict(hi=30, step=2, label_every=10, value=18, h=280),
                                                                  dict(hi=30, step=2, label_every=10, value=24, h=280)]),
             a="B (24 °C is warmer than 18 °C)"),
        dict(prompt="It is 12 °C. It gets 5 °C warmer. Find the new temperature.", work=fr("{B} °C"), a="17 °C (12 + 5)"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the thermometer.", svg=thermo(20, 1, 5, value=9), work=fr("It is {B} °C."), a="9 °C"),
        dict(stars=1, prompt="Read the thermometer.", svg=thermo(50, 10, 10, value=40), work=fr("It is {B} °C."), a="40 °C"),
        dict(stars=1, prompt="Read the thermometer.", svg=thermo(100, 10, 10, value=60), work=fr("It is {B} °C."), a="60 °C"),
        dict(stars=2, prompt="Read the thermometer.", svg=thermo(20, 2, 10, value=16), work=frs("Each mark is {B}.", "It is {B} °C."), a="2 · 16 °C"),
        dict(stars=2, prompt="Color the thermometer to show 45 °C.", svg=W(thermo(50, 5, 10, liquid=False, value=0)), a="Red line to 45 °C"),
        dict(stars=2, prompt="Which temperature is the coldest? Circle it.", work=mc(["25 °C", "9 °C", "31 °C"]), a="b) 9 °C"),
        dict(stars=3, prompt="It is 32 °C in Doha. It is 14 °C in London. How much warmer is Doha?", work=fr("{B} °C"),
             a="18 °C (32 − 14)", multistep=True),
        dict(stars=3, prompt="Tiny says: “The red line is between 18 and 20, so it is 19 °C.” Circle True or False.",
             svg=thermo(20, 1, 2, value=19, h=380), work=TF, a="True"),
    ],
    exit=[
        dict(wide=True, prompt="Each mark is worth the same. Read the arrow.", svg=thermo(20, 2, 10, arrow=14, liquid=False, value=0, h=300),
             work=frs("Each mark is {B}.", "It is {B} °C."), a="2 · 14 °C"),
        dict(wide=True, prompt="It is 17 °C. It gets 3 °C colder. Find the new temperature.", work=fr("{B} °C"), a="14 °C (17 − 3)"),
    ],
)
L["student_intro"] = "In this lesson we will read thermometers. Temperature is measured in degrees Celsius (°C)."
finish_warm(L, WARM4, "Count on from 8 for box 1; share 14 cubes into 2 for box 2; touch each coin for box 3; count in 2s on a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 9 · Temperature"
L["guide_url"] = "https://drive.google.com/file/d/1AnKI-Y7YWwjHdkGE5yxShPsvUzXDrfBV/view"
L["guide"] = guide(
    one="Temperature is measured in °C on a thermometer: find what each mark is worth, then count up: “Each mark is worth ___. The temperature is ___ °C.”",
    dnm="work out the mark value FIRST (not always 1). Read the top of the red line. Higher is warmer, lower is colder.",
    model="A big thermometer next to a vertical number line with the same marks.",
    avoid="Temperatures below 0 (later). Guessing a halfway value without counting the marks.",
    strands=["addition facts (fluency)", "halving (last week)", "money (last month)", "count in 2s (last term)"],
    checks=["10, 20, 30, 40, 50.", "0, 2, 4, 6.", "25 is greater than 18."],
    gate="if children cannot read a marked number line counting in 2s, 5s and 10s, stay there. Count up a 0 to 20 line together.",
    vocab=[("temperature", "how hot or cold something is"), ("thermometer", "a tool that measures temperature"),
           ("degrees Celsius", "the unit for temperature: °C")],
    words=["“What is each mark worth? How do you know?”", "“Where does the red line stop?”", "“Is it warmer or colder?”", "“Count up with me.”"],
    routine="Name the unit, count the jumps between 2 numbers, find what 1 mark is worth, count up to the line, say the stem.",
    route=["Name the unit: °C.", "Work out the mark value: 0 to 10 in 5 jumps is 2 each.", "Count up in that step to the top of the red line.",
           "Read between numbered marks: between 18 and 20 is 19.", "Color a thermometer to a given temperature.", "Then warmer, colder and how much warmer."],
    ido_watch=["<b>Thinks every mark is 1:</b> “How many jumps from 0 to 10? What is each worth?”", "<b>Reads the bottom of the bulb:</b> “Read the top of the red line.”"],
    talk="Partner A says what each mark is worth. Partner B counts up to the red line and says the temperature.",
    wedo_watch=["<b>Agrees with Tiny (35):</b> “Each mark is 2. Count up from 30.”", "<b>Picks the shorter line as warmer:</b> “Higher is warmer.”"],
    stuck="Lay a vertical number line beside the thermometer and count up together.",
    indep="Check every child's first ★ problem within 2 minutes. Read each question aloud. A ruler helps to read across to the scale.",
    skip="Protect: find the mark value and read the temperature. Leave the Doha difference (★★★) until reading is secure.",
    exits=["Each mark is 2; it is 14 °C.", "17 − 3 = 14 °C."],
    show="Show a thermometer at 38 °C (marks of 2). “Tiny says 35. Is it halfway? Count the marks.”",
    stems="“Each mark is worth ___.” “The temperature is ___ °C.” “___ °C is warmer than ___ °C.”",
    support="A real or paper thermometer, a vertical number line, red crayons.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: temperature, thermometer and degrees Celsius.",
                      point="The marks go up in 5s. The red line stops at 25, so it is 25 °C. A higher red line means a warmer temperature.",
                      ell="Point to the thermometer, then the °C sign: “degrees Celsius”. Fan yourself for hot, shiver for cold. Students echo.",
                      student="“The temperature is 25 °C.” Choral, partner, alone.",
                      tier2="Put a vertical number line beside the thermometer and count up in 5s with a finger.",
                      watch="Children who read the nearest number only. Response: “Count the marks.”")

attach(L, {
    "prereq": [
        N("In this problem we count in 10s.", "30 and 10 more is 40.", ["Say 10, 20, 30.", "Next: 40."], "Frame: “10, 20, 30, 40, 50.”",
          "Hundred square: down a column.", "Writing 31. Response: “Jump 10.”", tools=[NL(50, 10)]),
        N("In this problem we count in 2s.", "0, 2, 4, then 6.", ["Count in 2s.", "6."], "Frame: “0, 2, 4, 6, 8.”", "Point to each mark.",
          "Writing 5. Response: “The marks go up in 2s.”", tools=[NL(10, 2)]),
        N("In this problem we compare.", "25 is 2 tens; 18 is 1 ten. 25 is greater.", ["Compare the tens.", "Circle 25."], "Frame: “25 is greater than 18.”",
          "Number line.", "Circling 18 (bigger ones digit). Response: “Look at the tens.”", tools=[NL(30, 1)]),
    ],
    "ido": [
        N("In this problem we find the mark value.", "0 to 10 has 5 jumps: each mark is 2. Count up from 10: 12, 14.", ["5 jumps from 0 to 10: 2 each.", "Count 10, 12, 14.", "14 °C."],
          "Frame: “Each mark is worth 2. It is 14 °C.”", "Number line beside the thermometer.", "Writing 12 (marks of 1). Response: “What is each mark worth?”",
          say="“How many jumps from 0 to 10?”", tools=[NL(20, 2)]),
        N("In this problem we read halfway.", "Marks go up in 5s. The line is at the mark between 30 and 40: 35 °C.", ["Each mark is 5.", "Count 30, 35.", "35 °C."],
          "Frame: “It is 35 °C.”", "Count up in 5s with a finger.", "Writing 30. Response: “Is it past 30?”", tools=[NL(50, 5)]),
        N("In this problem we color to a temperature.", "Find 30 on the scale. Color from the bulb up to that mark.", ["Find 30.", "Color up to it."],
          "Frame: “I colored to 30 °C.”", "Put a finger on 30 first.", "Coloring past 30. Response: “Stop on the mark.”"),
    ],
    "wedo": [
        N("In this problem the marks are 10s.", "Labels go up in 20s, marks in 10s. The line stops at 70.", ["Each mark is 10.", "Count up to the line: 70."],
          "Frame: “Each mark is worth 10.”", "Count in 10s.", "Writing 65. Response: “Each mark is 10.”", tools=[NL(100, 10)]),
        N("In this problem we check Tiny.", "Each mark is 2. From 30: 32, 34, 36, 38. It is 38 °C, not 35.", ["Each mark is 2.", "Count up from 30: 38.", "Circle False."],
          "Frame: “It is 38 °C because each mark is 2.”", "Count every mark aloud.", "Circling True. Response: “Is it halfway or near 40?”", tools=[NL(40, 2)]),
        N("In this problem we compare 2 thermometers.", "B reads 24 °C and A reads 18 °C. The higher line is warmer: B.", ["Read A: 18.", "Read B: 24.", "Circle B."],
          "Frame: “24 °C is warmer than 18 °C.”", "Line up the 2 red lines with a ruler.", "Circling A. Response: “Which line is higher?”"),
        N("In this problem it gets warmer.", "Warmer means the temperature goes up: 12 + 5 = 17 °C.", ["Warmer: add.", "12 + 5 = 17."],
          "Frame: “It gets warmer, so I add.”", "Count up 5 on a number line.", "Writing 7 (subtracted). Response: “Warmer goes up.”", tools=[NL(20, 1)]),
    ],
    "youdo": [
        N("In this problem the marks are 1s.", "Labels in 5s, marks in 1s. The line is 4 marks past 5: 9.", ["Each mark is 1.", "Count up from 5: 9."],
          "Frame: “It is 9 °C.”", "Count each mark.", "Writing 10. Response: “Count from 5.”", tell="“Find the mark value first.”", tools=[NL(20, 1)]),
        N("In this problem the marks are 10s.", "The line is at 40.", ["Each mark is 10.", "40 °C."], "Frame: “It is 40 °C.”", "Count in 10s.",
          "Writing 4. Response: “Each mark is 10.”", tell="“Write °C.”", tools=[NL(50, 10)]),
        N("In this problem the scale goes to 100.", "Marks in 10s: the line is at 60.", ["Each mark is 10.", "60 °C."], "Frame: “It is 60 °C.”",
          "Count in 10s.", "Writing 6. Response: “Read the number.”", tell="“Read the top of the red line.”", tools=[NL(100, 10)]),
        N("In this problem we find the mark value.", "0 to 10 in 5 jumps: 2 each. From 10: 12, 14, 16.", ["Each mark is 2.", "Count up: 16."],
          "Frame: “Each mark is worth 2.”", "Number line.", "Writing 13. Response: “Count in 2s.”", tell="“Count the jumps between 0 and 10.”", tools=[NL(20, 2)]),
        N("In this problem we color to 45 °C.", "45 is the mark between 40 and 50.", ["Find 40.", "1 more mark: 45.", "Color up to it."],
          "Frame: “I colored to 45 °C.”", "Finger on 45 first.", "Coloring to 50. Response: “Each mark is 5.”", tell="“Stop on the mark.”"),
        N("In this problem we find the coldest.", "The coldest is the smallest number: 9 °C.", ["Compare 25, 9, 31.", "9 is smallest.", "Circle b)."],
          "Frame: “9 °C is the coldest.”", "Number line.", "Circling 31. Response: “Colder is lower.”", tell="“Coldest means lowest.”"),
        N("In this problem we find the difference.", "Count up from 14 to 32: 6 to 20, then 12 to 32: 18.", ["Count on 6 to 20.", "Count on 12 to 32.", "6 + 12 = 18."],
          "Frame: “Doha is 18 °C warmer.”", "Number line from 14 to 32.", "Writing 46 (added). Response: “How much warmer: find the difference.”",
          tell="“Find the difference.”", reveals="Difference in context. Skip if overloaded.", tools=[NL(40, 2)]),
        N("In this problem we read between marks.", "Each mark is 1. Between 18 and 20 is 19.", ["Each mark is 1.", "Halfway: 19.", "Circle True."],
          "Frame: “Between 18 and 20 is 19.”", "Number line.", "Circling False. Response: “What is between 18 and 20?”", tell="“Look at the marks.”",
          reveals="Reads between numbered marks."),
    ],
    "exit": [
        N("In this problem we find the mark value.", "0 to 20 has 10 jumps: 2 each. The arrow is at 14.", ["Each mark is 2.", "Count up: 14."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 7 (counted marks). Note it.", reveals="Mark value, then reading."),
        N("In this problem it gets colder.", "Colder goes down: 17 − 3 = 14 °C.", ["Colder: subtract.", "14."], "Read the question aloud.", "Read aloud.",
          "Writing 20. Note it.", reveals="Drop means subtract."),
    ],
})
