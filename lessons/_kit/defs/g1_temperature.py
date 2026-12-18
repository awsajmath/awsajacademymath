"""G1 · Temperature (support block; WRM Year 2 content, W33).
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 9 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Temperature is measured in degrees Celsius (°C)
with a thermometer. Work out what each mark is worth first, then count up to the end of the red line; read between
numbered marks; a longer red line is warmer. Pictures are our own: big plain thermometers (drawn lying flat) with marked scales.
Contexts fit Qatar (a hot day in Doha). No temperatures below 0.
Test formats practised: multiple choice (a, b, c), True / False with "Explain", order numbers, a 2-step difference
problem with its own working grid (multistep=True). Year build yb65."""
import svg  # off-grade audit: base10 pictures for the warm-up
from lessons import coins_svg
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, W, hthermo, hthermos
from defs._k_w09 import trk
from defs._yb26 import nline

NL = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}
C = "°C"

WARM4 = [
    calc("8 + 6 =", "14", "Addition facts", "fluency"),
    calc("Half of 14 =", "7", "Halving", "last week"),
    Wm(wq("Count the tens and ones.", svg.base10(2, 0), "{B}"), "20", "Count the tens and ones: 2 tens.", "Place value", "last month"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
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
        dict(q=wq("Write the missing number.", trk([0, 2, 4, None, 8], cell=70, h=60, fs=30)), a="6", slide="0, 2, 4, ___, 8"),
        dict(q=wq("Write the greater number: 25 or 18.") + big("{B}"), a="25", slide="Which is greater, 25 or 18?"),
    ],
    intro=dict(
        vocab=[("temperature", "how hot or cold something is"), ("thermometer", "a tool that measures temperature"),
               ("degrees Celsius", "the unit for temperature: °C")],
        svg=hthermo(50, 5, 10, value=25),
        rule="Find what each mark is worth: 0, 5, 10. Count up to the end of the red line: 25 °C. A longer red line is warmer.",
        stem="Each mark is worth ___. The temperature is ___ °C.",
    ),
    ido=[
        dict(wide=True, prompt="Read the thermometer.", svg=hthermo(20, 2, 10, value=14), work=big("1 mark = {B}") + big("{B} °C"), a="2 · 14 °C",
             notes="0 to 10 has 5 jumps, so each mark is 2. Count up in 2s from 10: 12, 14. It is 14 °C."),
        dict(prompt="Read the thermometer.", svg=hthermo(50, 5, 10, value=35), work=fr("It is {B} °C."), a="35 °C",
             notes="Each mark is 5. The red line stops halfway between 30 and 40: 35 °C."),
        dict(prompt="Color the thermometer to show 30 °C.", svg=hthermo(50, 5, 10, liquid=False, value=0, write=True, w=300), a="Red line to 30 °C",
             notes="Find 30 on the scale. Color from the bulb up to 30. Stop on the mark."),
    ],
    wedo=[
        dict(prompt="Read the thermometer.", svg=hthermo(100, 10, 20, value=70), work=fr("It is {B} °C."), a="70 °C"),
        dict(prompt="Hamad says: “It is 35 °C.” Circle True or False. Explain.", svg=hthermo(40, 2, 10, value=38), work=TF + fr("It is {B} °C."),
             a="False. Each mark is 2. It is 38 °C."),
        dict(prompt="Which is warmer? Circle A or B.", svg=hthermos([dict(hi=30, step=2, label_every=10, value=18), dict(hi=30, step=2, label_every=10, value=24)]),
             a="B (24 °C is warmer than 18 °C)"),
        dict(prompt="It is 12 °C. It gets 5 °C warmer. Find the new temperature.", work=fr("{B} °C"), a="17 °C"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the thermometer.", svg=hthermo(20, 1, 5, value=9), work=fr("It is {B} °C."), a="9 °C"),
        dict(stars=1, prompt="Read the thermometer.", svg=hthermo(50, 10, 10, value=40), work=fr("It is {B} °C."), a="40 °C"),
        dict(stars=1, prompt="Read the thermometer.", svg=hthermo(100, 10, 20, value=60), work=fr("It is {B} °C."), a="60 °C"),
        dict(stars=2, wide=True, prompt="Read the thermometer.", svg=hthermo(20, 2, 10, value=16), work=big("1 mark = {B}") + big("{B} °C"), a="2 · 16 °C"),
        dict(stars=2, prompt="Color the thermometer to show 45 °C.", svg=hthermo(50, 5, 10, liquid=False, value=0, write=True, w=300), a="Red line to 45 °C"),
        dict(stars=2, prompt="Which temperature is the coldest? Circle it.", work=mc(["25 °C", "9 °C", "31 °C"]), a="b) 9 °C"),
        dict(stars=3, prompt="It is 32 °C in Doha. It is 14 °C in London. How much warmer is Doha?", work=fr("{B} °C"),
             a="18 °C", multistep=True),
        dict(stars=3, prompt="Reem says: “The red line is between 18 and 20, so it is 19 °C.” Circle True or False.",
             svg=hthermo(20, 1, 2, value=19, w=520), work=TF, a="True"),
    ],
    exit=[
        dict(wide=True, prompt="Each mark is worth the same. Read the arrow.", svg=hthermo(20, 2, 10, arrow=12, liquid=False, value=0),
             work=big("1 mark = {B}") + big("{B} °C"), a="2 · 12 °C"),
        dict(wide=True, prompt="It is 17 °C. It gets 3 °C colder. Find the new temperature.", work=fr("{B} °C"), a="14 °C"),
    ],
)
L["student_intro"] = "In this lesson we will read thermometers. Temperature is measured in degrees Celsius (°C)."
finish_warm(L, WARM4, "Count on from 8 for box 1; share 14 cubes into 2 for box 2; touch each rod, then each cube for box 3; count in 2s on a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 9 · Temperature"
L["guide_url"] = "https://drive.google.com/file/d/1AnKI-Y7YWwjHdkGE5yxShPsvUzXDrfBV/view"
L["guide"] = guide(
    one="Temperature is measured in °C on a thermometer: find what each mark is worth, then count up: “Each mark is worth ___. The temperature is ___ °C.”",
    dnm="work out the mark value FIRST (not always 1). Read the end of the red line. A longer red line is warmer.",
    model="A big thermometer next to a number line with the same marks.",
    avoid="Temperatures below 0 (later). Guessing a halfway value without counting the marks.",
    strands=["addition facts (fluency)", "halving (last week)", "tens and ones (last month)", "count in 2s (last term)"],
    checks=["10, 20, 30, 40, 50.", "0, 2, 4, 6.", "25 is greater than 18."],
    gate="if children cannot read a marked number line counting in 2s, 5s and 10s, stay there. Count up a 0 to 20 line together.",
    vocab=[("temperature", "how hot or cold something is"), ("thermometer", "a tool that measures temperature"),
           ("degrees Celsius", "the unit for temperature: °C")],
    words=["“What is each mark worth? How do you know?”", "“Where does the red line stop?”", "“Is it warmer or colder?”", "“Count up with me.”"],
    routine="Name the unit, count the jumps between 2 numbers, find what 1 mark is worth, count up to the line, say the stem.",
    route=["Name the unit: °C.", "Work out the mark value: 0 to 10 in 5 jumps is 2 each.", "Count up in that step to the end of the red line.",
           "Read between numbered marks: between 18 and 20 is 19.", "Color a thermometer to a given temperature.", "Then warmer, colder and how much warmer."],
    ido_watch=["<b>Thinks every mark is 1:</b> “How many jumps from 0 to 10? What is each worth?”", "<b>Reads the bottom of the bulb:</b> “Read the end of the red line.”"],
    talk="Partner A says what each mark is worth. Partner B counts up to the red line and says the temperature.",
    wedo_watch=["<b>Agrees with Hamad (35):</b> “Each mark is 2. Count up from 30.”", "<b>Picks the shorter line as warmer:</b> “A longer red line is warmer.”"],
    stuck="Lay a number line beside the thermometer and count up together.",
    indep="Check every child's first ★ problem within 2 minutes. Read each question aloud. A ruler helps to read across to the scale.",
    skip="Protect: find the mark value and read the temperature. Leave the Doha difference (★★★) until reading is secure.",
    exits=["Each mark is 2; it is 12 °C.", "17 − 3 = 14 °C."],
    show="Show a thermometer at 38 °C (marks of 2). “Hamad says 35. Is it halfway? Count the marks.”",
    stems="“Each mark is worth ___.” “The temperature is ___ °C.” “___ °C is warmer than ___ °C.”",
    support="A real or paper thermometer, a number line, red crayons.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: temperature, thermometer and degrees Celsius.",
                      point="The marks go up in 5s. The red line stops at 25, so it is 25 °C. A longer red line means a warmer temperature.",
                      ell="Point to the thermometer, then the °C sign: “degrees Celsius”. Fan yourself for hot, shiver for cold. Students echo.",
                      student="“The temperature is 25 °C.” Choral, partner, alone.",
                      tier2="Put a number line beside the thermometer and count up in 5s with a finger.",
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
        N("In this problem we check Hamad.", "Each mark is 2. From 30: 32, 34, 36, 38. It is 38 °C, not 35.", ["Each mark is 2.", "Count up from 30: 38.", "Circle False."],
          "Frame: “It is 38 °C because each mark is 2.”", "Count every mark aloud.", "Circling True. Response: “Is it halfway or near 40?”", tools=[NL(40, 2)]),
        N("In this problem we compare 2 thermometers.", "B reads 24 °C and A reads 18 °C. The longer red line is warmer: B.", ["Read A: 18.", "Read B: 24.", "Circle B."],
          "Frame: “24 °C is warmer than 18 °C.”", "Line up the 2 red lines with a ruler.", "Circling A. Response: “Which red line is longer?”"),
        N("In this problem it gets warmer.", "Warmer means the temperature goes up: 12 + 5 = 17 °C.", ["Warmer: add.", "12 + 5 = 17."],
          "Frame: “It gets warmer, so I add.”", "Count up 5 on a number line.", "Writing 7 (subtracted). Response: “Warmer goes up.”", tools=[NL(20, 1)]),
    ],
    "youdo": [
        N("In this problem the marks are 1s.", "Labels in 5s, marks in 1s. The line is 4 marks past 5: 9.", ["Each mark is 1.", "Count up from 5: 9."],
          "Frame: “It is 9 °C.”", "Count each mark.", "Writing 10. Response: “Count from 5.”", tell="“Find the mark value first.”", tools=[NL(20, 1)]),
        N("In this problem the marks are 10s.", "The line is at 40.", ["Each mark is 10.", "40 °C."], "Frame: “It is 40 °C.”", "Count in 10s.",
          "Writing 4. Response: “Each mark is 10.”", tell="“Write °C.”", tools=[NL(50, 10)]),
        N("In this problem the scale goes to 100.", "Marks in 10s: the line is at 60.", ["Each mark is 10.", "60 °C."], "Frame: “It is 60 °C.”",
          "Count in 10s.", "Writing 6. Response: “Read the number.”", tell="“Read the end of the red line.”", tools=[NL(100, 10)]),
        N("In this problem we find the mark value.", "0 to 10 in 5 jumps: 2 each. From 10: 12, 14, 16.", ["Each mark is 2.", "Count up: 16."],
          "Frame: “Each mark is worth 2.”", "Number line.", "Writing 13. Response: “Count in 2s.”", tell="“Count the jumps between 0 and 10.”", tools=[NL(20, 2)]),
        N("In this problem we color to 45 °C.", "45 is the mark between 40 and 50.", ["Find 40.", "1 more mark: 45.", "Color up to it."],
          "Frame: “I colored to 45 °C.”", "Finger on 45 first.", "Coloring to 50. Response: “Each mark is 5.”", tell="“Stop on the mark.”"),
        N("In this problem we find the coldest.", "The coldest is the smallest number: 9 °C.", ["Compare 25, 9, 31.", "9 is smallest.", "Circle b)."],
          "Frame: “9 °C is the coldest.”", "Number line.", "Circling 31. Response: “Colder is a smaller number.”", tell="“Coldest means the smallest number.”"),
        N("In this problem we find the difference.", "Count up from 14 to 32: 6 to 20, then 12 to 32: 18.", ["Count on 6 to 20.", "Count on 12 to 32.", "6 + 12 = 18."],
          "Frame: “Doha is 18 °C warmer.”", "Number line from 14 to 32.", "Writing 46 (added). Response: “How much warmer: find the difference.”",
          tell="“Find the difference.”", reveals="Difference in context. Skip if overloaded.", tools=[NL(40, 2)]),
        N("In this problem we read between marks.", "Each mark is 1. Between 18 and 20 is 19.", ["Each mark is 1.", "Halfway: 19.", "Circle True."],
          "Frame: “Between 18 and 20 is 19.”", "Number line.", "Circling False. Response: “What is between 18 and 20?”", tell="“Look at the marks.”",
          reveals="Reads between numbered marks."),
    ],
    "exit": [
        N("In this problem we find the mark value.", "0 to 20 has 10 jumps: 2 each. The arrow is at 12.", ["Each mark is 2.", "Count up: 12."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6 (counted marks). Note it.", reveals="Mark value, then reading."),
        N("In this problem it gets colder.", "Colder goes down: 17 − 3 = 14 °C.", ["Colder: subtract.", "14."], "Read the question aloud.", "Read aloud.",
          "Writing 20. Note it.", reveals="Drop means subtract."),
    ],
})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def TH(hi, step, val):
    """a thermometer as a number line: the same marks, the reading marked."""
    return {"k": "numberline", "from": 0, "to": hi, "step": step, "labels": "all", "marks": [val], "label": f"Thermometer 0 to {hi}: {val} °C"}


def _rd(hi, step, val, color=False):
    c = [f"Lay a paper strip number line 0 to {hi} beside the thermometer.", f"Count the jumps between 2 numbers: each mark is {step}.",
         f"Run a finger up in {step}s to the end of the red line: {val}." if not color else f"Put a finger on {val}. Color from the bulb up to it."]
    return _s(c, [f"Draw a number line 0 to {hi} with marks of {step}.", f"Jump in {step}s to {val}. Mark it."],
              f"“Each mark is worth {step}. {'The temperature is' if not color else 'I color to'} {val} °C.”", [TH(hi, step, val)],
              "Feel warm and cold water in 2 cups: the warmer one has the longer red line.")


_add("prereq", [
    _s(["Make towers of 10 cubes.", "Count the towers in 10s: 10, 20, 30, 40, 50."], ["Draw a number line 0 to 50 in 10s.", "Jump 10 each time."], "“Each jump is 10 more.”", [NL(50, 10), {"k": "hundred", "multiples": 10, "window": [1, 50]}]),
    _s(["Put counters in pairs.", "Count the pairs in 2s: 2, 4, 6, 8."], ["Draw a number line 0 to 10 in 2s.", "Jump 2 each time."], "“Each jump is 2 more.”", [NL(10, 2), {"k": "counters", "n": 8, "rows": 2}]),
    _s(["Build 25 and 18 with tens rods and cubes.", "25 has 2 tens; 18 has 1 ten."], ["Mark 18 and 25 on a number line 0 to 30.", "25 is further along."], "“More tens means a greater number.”", [{"k": "compare", "a": 25, "b": 18}, {"k": "numberline", "from": 0, "to": 30, "marks": [18, 25]}]),
])
_add("ido", [_rd(20, 2, 14), _rd(50, 5, 35), _rd(50, 5, 30, True)])
_add("wedo", [_rd(100, 10, 70),
              _s(["Lay a number line 0 to 40 in 2s by the thermometer.", "Count up from 30 in 2s: 32, 34, 36, 38.", "The line is at 38, not halfway."], ["Draw marks of 2 from 30 to 40.", "Circle 38 and 35: 35 is not a mark."], "“Each mark is 2, so we count 32, 34, 36, 38.”", [TH(40, 2, 38)]),
              _s(["Cut 2 red paper strips: 18 and 24 long on a number line.", "Stand them side by side.", "The longer strip is warmer: B."], ["Mark 18 and 24 on a number line 0 to 30.", "24 is further: warmer."], "“A longer red line is a higher temperature.”", [{"k": "numberline", "from": 0, "to": 30, "step": 2, "marks": [18, 24]}, {"k": "compare", "a": 24, "b": 18}]),
              _s(["Put a finger on 12 on a number line.", "Count up 5: 13, 14, 15, 16, 17."], ["Draw a number line 10 to 20.", "Jump +5 from 12."], "“Warmer means the red line goes up. We add.”", [{"k": "numberline", "from": 10, "to": 20, "jumps": [[12, 17, "+5"]]}])])
_add("youdo", [_rd(20, 1, 9), _rd(50, 10, 40), _rd(100, 10, 60), _rd(20, 2, 16), _rd(50, 5, 45, True),
               _s(["Mark 9, 25 and 31 on a floor number line.", "Stand on each one.", "The one nearest 0 is coldest: 9."], ["Mark 9, 25, 31 on a number line 0 to 40.", "Circle the smallest."], "“Colder is a smaller number, a shorter red line.”", [{"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [9, 25, 31]}]),
               _s(["Put a finger on 14 on a number line.", "Count on to 20: 6.", "Count on from 20 to 32: 12.", "6 and 12 make 18."], ["Draw a number line 14 to 32.", "Jump +6 to 20, then +12 to 32."], "“How much warmer is the gap between 14 and 32.”",
                  [{"k": "numberline", "from": 10, "to": 35, "jumps": [[14, 20, "+6"], [20, 32, "+12"]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Doha", "value": 32}, {"label": "London", "value": 14}], "diff": "?", "answer": 18}]),
               _rd(20, 1, 19)])
_add("exit", [_rd(20, 2, 12), _s(["Put a finger on 17 on a number line.", "Count back 3: 16, 15, 14."], ["Draw a number line 10 to 20.", "Jump −3 from 17."], "“Colder means the red line goes down. We subtract.”", [{"k": "numberline", "from": 10, "to": 20, "jumps": [[17, 14, "−3"]]}])])
for sec, i, t in [("ido", 2, [TH(50, 5, 30)]), ("wedo", 2, [{"k": "numberline", "from": 0, "to": 30, "step": 2, "marks": [18, 24]}]), ("youdo", 4, [TH(50, 5, 45)]),
                  ("youdo", 5, [{"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [9, 25, 31]}]), ("youdo", 7, [TH(20, 1, 19)]), ("exit", 0, [TH(20, 2, 12)]),
                  ("exit", 1, [{"k": "numberline", "from": 10, "to": 20, "jumps": [[17, 14, "−3"]]}])]:
    L[sec][i]["guide"] = _gd26(tools=t) + L[sec][i]["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we add 8 and 6.", steps=["8 needs 2 to make 10.", "6 is 2 and 4.", "10 + 4 = 14."], point="Make 10 first: 8 + 2 = 10, then 4 more is 14.",
          ell="Frame: “8 and 6 make ___.”", tier2="2 ten frames and counters.", watch="Writing 13. Response: “6 is 2 and 4. 10 and 4?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}],
          support=_s(["Put 8 counters on a ten frame.", "Add 6: 2 fill it, 4 go on the next frame.", "10 and 4: 14."], ["Draw a number line 6 to 16.", "Jump +2 to 10, then +4."], "“Fill the ten first. 10 and 4 make 14.”",
                     [{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 6, "to": 16, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}])),
    _gd26(intro="In this box we find half of 14.", steps=["Share 14 cubes into 2 equal groups.", "Count 1 group: 7.", "Write 7."], point="Half is 1 of 2 equal groups; 7 and 7 make 14.",
          ell="Frame: “Half of 14 is ___.”", tier2="14 cubes and 2 plates.", watch="Writing 12 (subtracted 2). Response: “Share into 2 equal groups.”",
          tools=[{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}],
          support=_s(["Put 14 cubes in a line.", "Share them onto 2 plates, 1 each turn.", "Count 1 plate: 7."], ["Draw a bar of 14 split into 2 equal parts.", "Write 7 in each part."], "“7 and 7 make 14, so half of 14 is 7.”",
                     [{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "barmodel", "mode": "share", "total": 14, "groups": 2, "each": "?", "answer": 7}])),
    _gd26(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20.", "There are no ones.", "Write 20."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens is 20.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 0}],
          support=_s(["Take 2 ten rods.", "Count the rods in 10s, then count on the cubes."], ["Draw 2 sticks.", "Count the sticks in 10s, then the dots."], "“2 tens is 20.”", [{"k": "bundles", "tens": 2, "ones": 0}])),
    _gd26(intro="In this box we count in 2s.", steps=["Say 2, 4, 6.", "Add 2 more.", "Write 8."], point="Counting in 2s adds 2 each time.",
          ell="Frame: “After 6 comes ___.”", tier2="Number line in 2s.", watch="Writing 7. Response: “Jump 2, not 1.”",
          tools=[{"k": "numberline", "from": 0, "to": 10, "step": 2, "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}],
          support=_s(["Put counters in pairs: 1 pair, 2 pairs, 3 pairs.", "Add 1 more pair and count in 2s: 8."], ["Draw a number line 0 to 10.", "Jump 2 each time."], "“Each pair is 2 more.”", [{"k": "counters", "n": 8, "rows": 2}, {"k": "hundred", "multiples": 2, "window": [1, 20]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 6, "to": 16, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}],
        [{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "barmodel", "mode": "share", "total": 14, "groups": 2, "each": "?", "answer": 7}, {"k": "sharemat", "total": 14, "groups": 2, "mode": "share"}],
        [{"k": "bundles", "tens": 2, "ones": 0}, {"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 20}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 2, "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "counters", "n": 8, "rows": 2}, {"k": "hundred", "multiples": 2, "window": [1, 20]}],
    ],
    "prereq": [
        [{"k": "thermometer", "min": 0, "max": 50, "step": 10, "unit": "°C", "value": 40}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10, "window": [1, 50]}],
        [{"k": "thermometer", "min": 0, "max": 10, "step": 2, "unit": "°C", "value": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all"}, {"k": "counters", "n": 8, "rows": 2}],
        [{"k": "thermometer", "min": 0, "max": 30, "step": 1, "unit": "°C", "value": 25}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all"}, {"k": "compare", "a": 25, "b": 18}],
    ],
    "ido": [
        [{"k": "thermometer", "min": 0, "max": 20, "step": 2, "unit": "°C", "value": 14}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 20}],
        [{"k": "thermometer", "min": 0, "max": 50, "step": 5, "unit": "°C", "value": 35}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all"}, {"k": "hundred", "end": 100, "shade": [35]}],
        [{"k": "thermometer", "min": 0, "max": 50, "step": 5, "unit": "°C", "value": 30}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "marks": [30], "label": "Thermometer 0 to 50: 30 °C"}, {"k": "hundred", "end": 100, "shade": [30]}],
    ],
    "wedo": [
        [{"k": "thermometer", "min": 0, "max": 100, "step": 10, "unit": "°C", "value": 70}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}, {"k": "hundred", "end": 100, "shade": [70]}],
        [{"k": "thermometer", "min": 0, "max": 40, "step": 2, "unit": "°C", "value": 35}, {"k": "numberline", "from": 0, "to": 40, "step": 2, "labels": "all"}],
        [{"k": "thermometer", "min": 0, "max": 30, "step": 2, "unit": "°C", "value": 24}, {"k": "numberline", "from": 0, "to": 30, "step": 2, "marks": [18, 24]}, {"k": "compare", "a": 24, "b": 18}],
        [{"k": "thermometer", "min": 0, "max": 20, "step": 1, "unit": "°C", "value": 12, "value2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 20}],
    ],
    "youdo": [
        [{"k": "thermometer", "min": 0, "max": 20, "step": 1, "unit": "°C", "value": 9}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 20}],
        [{"k": "thermometer", "min": 0, "max": 50, "step": 10, "unit": "°C", "value": 40}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all"}, {"k": "hundred", "end": 100, "shade": [40]}],
        [{"k": "thermometer", "min": 0, "max": 100, "step": 10, "unit": "°C", "value": 60}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}, {"k": "hundred", "end": 100, "shade": [60]}],
        [{"k": "thermometer", "min": 0, "max": 20, "step": 2, "unit": "°C", "value": 16}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 20}],
        [{"k": "thermometer", "min": 0, "max": 50, "step": 5, "unit": "°C", "value": 45}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "marks": [45], "label": "Thermometer 0 to 50: 45 °C"}, {"k": "hundred", "end": 100, "shade": [45]}],
        [{"k": "thermometer", "min": 0, "max": 40, "step": 5, "unit": "°C", "value": 9}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [9, 25, 31]}],
        [{"k": "thermometer", "min": 0, "max": 40, "step": 2, "unit": "°C", "value": 32, "value2": 14}, {"k": "numberline", "from": 0, "to": 40, "step": 2, "labels": "all"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Doha", "value": 32}, {"label": "London", "value": 14}], "diff": "?", "answer": 18}],
        [{"k": "thermometer", "min": 0, "max": 20, "step": 1, "unit": "°C", "value": 19}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [19], "label": "Thermometer 0 to 20: 19 °C"}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 19}],
    ],
    "exit": [
        [{"k": "thermometer", "min": 0, "max": 20, "step": 2, "unit": "°C", "value": 12}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all", "marks": [12], "label": "Thermometer 0 to 20: 12 °C"}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 12}],
        [{"k": "thermometer", "min": 10, "max": 20, "step": 1, "unit": "°C", "value": 17, "value2": 3}, {"k": "numberline", "from": 10, "to": 20, "jumps": [[17, 14, "−3"]]}, {"k": "numbertrack", "from": 10, "to": 20}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 6, "to": 16, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}),
        ({"k": "sharemat", "total": 14, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 14, "groups": 2, "each": "?", "answer": 7}),
        ({"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 0}),
        ({"k": "counters", "n": 8, "rows": 2}, {"k": "numberline", "from": 0, "to": 10, "step": 2, "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all"}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends"}),
        ({"k": "counters", "n": 8, "rows": 2}, {"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all"}),
        ({"k": "base10", "a": 25, "b": 18, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 30, "marks": [18, 25]}),
    ],
    "ido": [
        ({"k": "thermometer", "min": 0, "max": 20, "step": 2, "unit": "°C", "value": 14}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all", "marks": [14], "label": "Thermometer 0 to 20: 14 °C"}),
        ({"k": "thermometer", "min": 0, "max": 50, "step": 5, "unit": "°C", "value": 35}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "marks": [35], "label": "Thermometer 0 to 50: 35 °C"}),
        ({"k": "thermometer", "min": 0, "max": 50, "step": 5, "unit": "°C", "value": 30}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "marks": [30], "label": "Thermometer 0 to 50: 30 °C"}),
    ],
    "wedo": [
        ({"k": "thermometer", "min": 0, "max": 100, "step": 10, "unit": "°C", "value": 70}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [70], "label": "Thermometer 0 to 100: 70 °C"}),
        ({"k": "thermometer", "min": 0, "max": 40, "step": 2, "unit": "°C", "value": 35}, {"k": "numberline", "from": 0, "to": 40, "step": 2, "labels": "all", "marks": [38], "label": "Thermometer 0 to 40: 38 °C"}),
        ({"k": "numberline", "from": 0, "to": 30, "step": 2, "marks": [18, 24]}, {"k": "numberline", "from": 10, "to": 30, "marks": [24, 18]}),
        ({"k": "numberline", "from": 10, "to": 20, "jumps": [[12, 17, "+5"]]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "thermometer", "min": 0, "max": 20, "step": 1, "unit": "°C", "value": 9}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [9], "label": "Thermometer 0 to 20: 9 °C"}),
        ({"k": "thermometer", "min": 0, "max": 50, "step": 10, "unit": "°C", "value": 40}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [40], "label": "Thermometer 0 to 50: 40 °C"}),
        ({"k": "thermometer", "min": 0, "max": 100, "step": 10, "unit": "°C", "value": 60}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [60], "label": "Thermometer 0 to 100: 60 °C"}),
        ({"k": "thermometer", "min": 0, "max": 20, "step": 2, "unit": "°C", "value": 16}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all", "marks": [16], "label": "Thermometer 0 to 20: 16 °C"}),
        ({"k": "thermometer", "min": 0, "max": 50, "step": 5, "unit": "°C", "value": 45}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "marks": [45], "label": "Thermometer 0 to 50: 45 °C"}),
        ({"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [9, 25, 31]}, {"k": "thermometer", "min": 0, "max": 40, "step": 5, "unit": "°C", "value": 9}),
        ({"k": "numberline", "from": 10, "to": 35, "jumps": [[14, 20, "+6"], [20, 32, "+12"]]}, {"k": "numberline", "from": 0, "to": 40, "step": 2, "labels": "all"}),
        ({"k": "thermometer", "min": 0, "max": 20, "step": 1, "unit": "°C", "value": 19}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [19], "label": "Thermometer 0 to 20: 19 °C"}),
    ],
    "exit": [
        ({"k": "thermometer", "min": 0, "max": 20, "step": 2, "unit": "°C", "value": 12}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all", "marks": [12], "label": "Thermometer 0 to 20: 12 °C"}),
        ({"k": "numberline", "from": 10, "to": 20, "jumps": [[17, 14, "−3"]]}, {"k": "thermometer", "min": 10, "max": 20, "step": 1, "unit": "°C", "value": 17, "value2": 3}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 6 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'equalgroups', 'groups': 2, 'each': 7, 'total': 14}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'jumps': [[2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'labels': 'all'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[25, 18], answer=25, correct_when='Points to or taps 25: 25', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 1, 'labels': 'all'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '1 mark = ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ °C.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 2 and 14 (or holds up the cards): 2 · 14 °C', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 2, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35 °C', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all'}),
        dict(mode='build', prompt='Put a counter on the thermometer at 30 °C.', correct_when='Builds it: Red line to 30 °C', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'marks': [30], 'label': 'Thermometer 0 to 50: 30 °C'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70 °C', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Each mark is 2. It is 38 °C.', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 2, 'labels': 'all'}),
        dict(mode='point', prompt='Point to the warmer one.', at=2, correct_when='Points to B (24 °C is warmer than 18 °C)', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 2, 'marks': [18, 24]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17 °C', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'all'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 °C', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40 °C', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 °C', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '1 mark = ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ °C.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}], correct_when='Says 2 and 16 (or holds up the cards): 2 · 16 °C', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 2, 'labels': 'all'}),
        dict(mode='build', prompt='Put a counter on the thermometer at 45 °C.', correct_when='Builds it: Red line to 45 °C', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'marks': [45], 'label': 'Thermometer 0 to 50: 45 °C'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['25 °C', '9 °C', '31 °C'], answer='9 °C', correct_when='Points to or taps 9 °C: b) 9 °C', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 5, 'marks': [9, 25, 31]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18 °C', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 2, 'labels': 'all'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [19], 'label': 'Thermometer 0 to 20: 19 °C'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '1 mark = ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ °C.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 2 and 12 (or holds up the cards): 2 · 12 °C', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 2, 'labels': 'all', 'marks': [12], 'label': 'Thermometer 0 to 20: 12 °C'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14 °C', tool={'k': 'numberline', 'from': 10, 'to': 20, 'jumps': [[17, 14, '−3']]}),
    ],
})
