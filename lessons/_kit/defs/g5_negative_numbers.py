"""G5 · Negative numbers.
Sources: WRM Y6 Autumn Block 1 (Place value) Step 8 teaching slides, worksheet, answers, true or false, TA pre-teach
and TA worksheet and its Guide D teaching guide (Curriculum Hub). The number line continues past 0 into negative
numbers (left / down = smaller); count on and back across 0 in 2 jumps (to 0, then past it); find the difference
(interval) across 0, e.g. 9 °C to −4 °C is 13 degrees; contexts: temperature (a vertical thermometer), sea level,
lift floors. Subtracting a negative (7 − −5) is not in this step. Test formats practiced: order and compare, circle
1 answer, true or false, Explain, a 2-step word problem with its own working grid (work=True). Pictures are our own:
horizontal number lines through 0 (negatives in blue), a thermometer, a temperature table. Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, choices, big, finish36
from defs._yb40 import tf_rows
from defs._yb62 import nl0, thermo, table, gurl
from defs._yb13 import sized

M = "−"
NL = lambda **k: nl0(-8, 8, 1, W_=560, fs=22, **k)

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(big("Round 4,762 to the nearest 100: {B}"), "4,800", "Round 4,762 to the nearest 100.", "Rounding", "last week"),
    calc("2,450 + 380 =", "2,830", "Add", "last month"),
    calc("6,000 − 1,250 =", "4,750", "Subtract", "last term"),
]

L = dict(
    id="G5_Negative_numbers", warm_h=30, check_h=46,
    tools=["numberline", "jug", "grid"],
    grade="Grade 5",
    title="Negative numbers",
    ican="I can use negative numbers. I can count across 0 and find the difference.",
    ccss="6.NS.C.6",
    wrm="WRM Year 6 · Autumn Block 1 · Step 8",
    prereq=[
        dict(q="Find the missing number." + big(f"{M}4, {M}3, {{B}}, {M}1, 0"), a="−2", slide="Find the missing number on the line: −4, −3, ___, −1, 0"),
        dict(q='<p class="big">5 − 8 =</p>', a="−3", slide="5 − 8 = ___ (use a number line)", calc=True),
        dict(q="Which is colder? Circle." + choices(["2 °C", f"{M}3 °C"]), a="−3 °C", slide="Which is colder: 2 °C or −3 °C?"),
    ],
    intro=dict(
        vocab=[("negative number", "a number less than 0: −1, −2, −3 …"), ("zero", "0: not positive, not negative"),
               ("difference", "how far apart 2 numbers are")],
        svg=NL(jumps=[(6, 0, "6"), (0, -3, "3")]),
        rule="The line goes past 0. Left is smaller: −5 is less than −3. Cross 0 in 2 jumps: to 0, then past it. 6 − 9 = −3.",
        stem="To find ___ less than ___, I count back ___ on the number line. ___ is ___ away from 0.",
    ),
    ido=[
        dict(wide=True, prompt="Find 4 less than 1.", svg=NL(jumps=[(1, 0, "1"), (0, -3, "3")], marks=(1,)), work=big(f"1 − 4 = {{B}}"), a="−3",
             notes="Jump 1 to get to 0. 3 more jumps past 0: −3."),
        dict(prompt="The temperature is 9 °C. At night it is −4 °C. Find the difference.", svg=sized(thermo(-6, 10, 1, at=9, label_every=2, H=400, fs=34, w=200,
             arrows=[(9, "day"), (-4, "night")]), 4.5), work=fr("{B} degrees"), a="13 degrees",
             notes="9 down to 0 is 9. 0 down to −4 is 4. 9 + 4 = 13."),
        dict(prompt="Complete.", work=frs(f"{M}3 + 5 = {{B}}", f"{M}4 + 4 = {{B}}"), a="2. 0.", notes="−3 to 0 is 3 jumps. 2 more: 2. −4 + 4 lands on 0."),
    ],
    wedo=[
        dict(wide=True, prompt="Find 5 more than −3.", svg=NL(marks=(-3,)), work=big(f"{M}3 + 5 = {{B}}"), a="2"),
        dict(wide=True, prompt="Find the difference between the temperatures.",
             svg=table(["City", "Oslo", "Madrid", "Moscow", "Doha"], [["°C", f"{M}5", "7", f"{M}8", "16"]], cw=[90, 100, 100, 110, 100], fs=26),
             work=frs("Madrid and Oslo: {B} degrees", "Doha and Moscow: {B} degrees"), a="12. 24."),
        dict(prompt="A ship sits in the sea. Its base is 5 m below sea level. Its top is 11 m above sea level. How tall is the ship?",
             work=fr("{B} m"), a="16 m (5 + 11)"),
        dict(prompt="Order from smallest to greatest.", work=choices([f"{M}2", "3", f"{M}7", "0", f"{M}4"]) + fr("{B}, {B}, {B}, {B}, {B}"), a="−7, −4, −2, 0, 3"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=nl0(-6, 4, 1, W_=520, fs=24, blanks=(-5, -3, -1, 2)), a="−5, −3, −1, 2"),
        dict(stars=1, prompt="Complete.", work=frs(f"3 − 5 = {{B}}", f"{M}1 + 3 = {{B}}"), a="−2. 2."),
        dict(stars=1, prompt="Which is warmer? Circle 1.", work=mc([f"{M}6 °C", f"{M}2 °C", f"{M}9 °C"]), a="b) −2 °C"),
        dict(stars=2, prompt="Complete.", work=frs(f"{M}1 − 3 = {{B}}", f"{M}4 + 7 = {{B}}"), a="−4. 3."),
        dict(stars=2, prompt="An elevator is on floor 3. It goes down 5 floors. Which floor is it on now?", work=fr("floor {B}"), a="floor −2"),
        dict(stars=2, prompt="Find the difference between −6 °C and 8 °C.", svg=sized(thermo(-8, 10, 2, label_every=1, H=400, fs=34, w=200), 4.5), work=fr("{B} degrees"), a="14 degrees"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows(f"{M}5 &gt; {M}3", f"{M}2 + 6 = 4", f"0 − 7 = {M}7"),
             a="False (−5 is less than −3). True. True."),
        dict(stars=3, wide=True, work=True, prompt="At 6 am it is −4 °C. By 12 pm it is 9 degrees warmer. By 8 pm it is 6 degrees colder than at 12 pm. What is the temperature at 8 pm?",
             a="−4 + 9 = 5 °C; 5 − 6 = −1 °C"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs(f"2 − 6 = {{B}}", f"{M}5 + 8 = {{B}}"), a="−4. 3."),
        dict(wide=True, prompt="It is 7 °C in the day. It is −3 °C at night. Find the difference. Explain.", work=fr("{B} degrees") + lines(1), a="10 degrees. 7 to 0 is 7, 0 to −3 is 3."),
    ],
)
L["student_intro"] = "In this lesson we will use negative numbers. We count across 0 and find the difference."
finish_warm(L, WARM4, "A multiplication chart for box 1; a number line in 100s for box 2; column method on the grid for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 8 · Negative numbers"
L["guide_url"] = gurl("G5", 1, 8)
L["guide"] = guide(
    one="The number line continues past 0 into negative numbers, and we count across 0 in 2 jumps (to 0, then past it): “To find 4 less than 1, I count back 4. I land on −3.”",
    dnm="left (or down) is smaller: −5 is less than −3. Count the jumps (intervals), not the marks. The difference across 0 = distance to 0 + distance past 0.",
    model="A horizontal number line through 0 and a vertical thermometer (colder = lower).",
    avoid="Subtracting a negative (7 − −5). “2 minuses make a plus” and other rules.",
    strands=["multiply (fluency)", "rounding (last week)", "add (last month)", "subtract (last term)"],
    checks=["The number between −3 and −1 is −2.", "5 − 8 = −3.", "−3 °C is colder than 2 °C."],
    gate="if students cannot place −1 to −5 on a line, stay with the number line and a thermometer. Run the instructional assistant pre-teach: count back past 0 on a floor line.",
    vocab=[("negative number", "a number less than 0: −1, −2, −3 …"), ("zero", "0: not positive, not negative"), ("difference", "how far apart 2 numbers are")],
    words=["“Is it left or right of 0?”", "“How far to 0? How far past 0?”", "“Count the jumps, not the marks.”", "“Which is colder? Which is lower?”"],
    routine="Find the start, jump to 0, jump past 0, count all the jumps, say the stem.",
    route=["Where do we see negatives? Temperature, sea level, lift floors.", "Order the line: −1, −2, −3 get further from 0.",
           "Count on and back across 0 in 2 jumps.", "Differences across 0 on a thermometer.", "Compare and order negatives."],
    ido_watch=["<b>Says −5 is greater than −3</b>: “Which is further left? Further left is smaller.”", "<b>Finds 9 − 4 = 5 for the difference</b>: “9 to 0, then 0 to −4: 9 + 4.”"],
    talk="Partner A says a start and a change (“3, back 5”). Partner B jumps on the line and says the stem. Swap.",
    wedo_watch=["<b>Ship: 11 − 5 = 6</b>: “The base is below the sea. Count from −5 to 11.”", "<b>Orders −2 before −7</b>: “Which is further from 0 on the left?”"],
    stuck="Use a vertical thermometer: up is warmer. Count from the start to 0 first.",
    indep="Check every student's first ★ problem within 2 minutes. A number line −10 to 10 on every table. Read each question aloud. The ★★★ problem has grid paper.",
    skip="Protect: the line past 0, counting across 0 in 2 jumps, differences. Leave the true or false and the 3-step temperature problem until counting across 0 is secure.",
    exits=["2 − 6 = −4 and −5 + 8 = 3: counts across 0.", "7 °C to −3 °C is 10 degrees: a difference across 0."],
    show="Show 1 − 4 on the line. “Where is the first stop?” (0.) “How many more jumps?” (3: −3.)",
    stems="“___ is ___ away from 0.” “___ less than ___ is ___.” “The difference is ___ degrees.”",
    support="Number lines −10 to 10 (horizontal and vertical), a thermometer picture, a 2-color counter strip.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: negative number, zero, difference.",
                      point="The number line goes on past 0. Numbers left of 0 are negative and get smaller as we go left, so −5 is less than −3.",
                      ell="Point left of 0: “negative.” Point right: “positive.” Say “minus 3” and “negative 3” for −3. Students echo.",
                      student="“6 − 9: 6 back to 0, then 3 more. I land on −3.” Rehearse: choral, partner, on your own.",
                      tier2="Walk a floor number line from 6 back 9 steps. Then the paper line.")

NLT = lambda lo, hi, jumps=(), marks=(): {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "marks": list(marks), "jumps": [list(j) for j in jumps]}
attach(L, {
    "prereq": [
        N("In this problem we find a missing negative number.", "Going left from 0: −1, −2, −3, so the gap is −2.", ["Start at 0.", "Go left: −1, −2.", "Write −2."],
          "Frame: “−2 is 2 away from 0.”", "Point along a floor line.", "Writing 2. Response: “It is left of 0.”", tools=[NLT(-4, 4)],
          stuck="Gate: if the line past 0 is not secure, stay with number lines first."),
        N("In this problem we subtract past 0.", "5 back to 0 is 5 jumps; 3 more lands on −3.", ["5 to 0: 5 jumps.", "3 more: −3."], "Frame: “5 − 8 = −3.”",
          "Number line.", "Writing 3. Response: “We went past 0.”", tools=[NLT(-5, 5, [[5, 0, "5"], [0, -3, "3"]])]),
        N("In this problem we compare temperatures.", "−3 °C is below 0, so it is colder.", ["Find both on a thermometer.", "Lower is colder."], "Frame: “−3 °C is colder than 2 °C.”",
          "Thermometer picture.", "Choosing 2 °C. Response: “Which is lower?”", tools=[NLT(-5, 5)]),
    ],
    "ido": [
        N("In this problem we find 4 less than 1.", "We cross 0 in 2 jumps: 1 to 0, then 3 more to −3.", ["Start at 1.", "Jump back to 0: 1.", "Jump back 3 more: −3.", "Write −3."],
          "Frame: “4 less than 1 is −3.”", "Walk it on a floor line.", "Writing 3. Response: “Which side of 0 are you?”", say="“How far to 0? How far past 0?”",
          student="“To find 4 less than 1, I count back 4. I land on −3.”", tools=[NLT(-8, 8, [[1, 0, "1"], [0, -3, "3"]], [1])]),
        N("In this problem we find a difference across 0.", "9 down to 0 is 9 degrees; 0 down to −4 is 4 more: 13 degrees.",
          ["9 to 0: 9.", "0 to −4: 4.", "9 + 4 = 13."], "Frame: “The difference is 13 degrees.”", "Thermometer picture: count the jumps.",
          "Writing 5. Response: “Count down to 0, then past it.”", say="“Count the jumps, not the marks.”", tools=[NLT(-6, 10, [[9, 0, "9"], [0, -4, "4"]])]),
        N("In this problem we add to a negative.", "−3 + 5: 3 jumps to 0, 2 more: 2. −4 + 4 lands on 0.", ["−3 to 0: 3.", "2 more: 2.", "−4 + 4: 0."],
          "Frame: “−3 + 5 = 2.”", "Number line.", "Writing −8. Response: “Adding moves right.”", tools=[NLT(-5, 5, [[-3, 0, "3"], [0, 2, "2"]])]),
    ],
    "wedo": [
        N("In this problem we find 5 more than −3.", "3 to get to 0, then 2 more: 2.", ["Start at −3.", "Jump to 0: 3.", "2 more: 2."], "Partner talk: “5 more than −3 is 2.”",
          "Floor line.", "Writing −8. Response: “More moves right.”", tools=[NLT(-8, 8, [[-3, 0, "3"], [0, 2, "2"]])]),
        N("In this problem we use a temperature table.", "Madrid 7 and Oslo −5: 7 + 5 = 12. Doha 16 and Moscow −8: 16 + 8 = 24.", ["Find each to 0.", "Add the 2 parts."],
          "Frame: “The difference is ___ degrees.”", "Thermometer picture.", "Writing 2 (7 − 5). Response: “Oslo is below 0.”", tools=[NLT(-10, 20)]),
        N("In this problem a ship sits in the sea.", "−5 m to 11 m: 5 to sea level, 11 above: 16 m.", ["Base to sea level: 5.", "Sea level to top: 11.", "5 + 11 = 16."],
          "Frame: “The ship is 16 m tall.”", "Draw a vertical line with 0 as sea level.", "Writing 6. Response: “The base is below the sea.”", tools=[NLT(-5, 11, [[-5, 0, "5"], [0, 11, "11"]])]),
        N("In this problem we order numbers.", "Left is smaller: −7, −4, −2, 0, 3.", ["Place each on the line.", "Read from left to right."], "Frame: “−7 is the smallest.”",
          "Number line.", "Ordering −2, −4, −7. Response: “Further left is smaller.”", tools=[NLT(-8, 4, [], [-7, -4, -2, 0, 3])]),
    ],
    "youdo": [
        N("In this problem we complete a number line.", "★ −5, −3, −1, 2.", ["1. Find 0.", "2. Count left: −1, −2 …", "3. Count right: 1, 2."], "Frame: “−3 is 3 away from 0.”",
          "Floor line.", "Writing 5 for −5. Response: “Left of 0 is negative.”", tell="“Count from 0.”", tools=[NLT(-6, 4)]),
        N("In this problem we count across 0.", "★ 3 − 5 = −2; −1 + 3 = 2.", ["1. Jump to 0.", "2. Jump past 0.", "3. Write the answer."], "Frame: “3 − 5 = −2.”",
          "Number line.", "Writing 2 for 3 − 5. Response: “Did you pass 0?”", tell="“2 jumps: to 0, then past.”", tools=[NLT(-5, 5)]),
        N("In this problem we choose the warmer temperature.", "★ −2 °C is highest, so warmest (an assessment format: circle 1 answer).", ["1. Place each on a thermometer.", "2. Higher is warmer.", "3. Circle b."],
          "Read the 3 choices aloud.", "Thermometer.", "Circling −9. Response: “Which is closest to 0?”", tell="“Higher is warmer.”", tools=[NLT(-10, 0)]),
        N("In this problem we count across 0.", "★★ −1 − 3 = −4; −4 + 7 = 3.", ["1. −1 back 3: −4.", "2. −4 on 4 to 0, 3 more: 3."], "Frame: “−4 + 7 = 3.”",
          "Number line.", "Writing −2. Response: “Back means left.”", tell="“Add: right. Subtract: left.”", tools=[NLT(-5, 5)]),
        N("In this problem an elevator goes down.", "★★ 3 down 5: 3 to 0, 2 more: floor −2.", ["1. Floor 3 to floor 0: 3.", "2. 2 more down: −2."], "Frame: “The elevator is on floor −2.”",
          "Vertical number line.", "Writing 2. Response: “Below floor 0.”", tell="“Floors below 0 are negative.”", tools=[NLT(-5, 5)]),
        N("In this problem we find a difference.", "★★ −6 to 0 is 6; 0 to 8 is 8: 14 degrees.", ["1. −6 to 0: 6.", "2. 0 to 8: 8.", "3. 6 + 8 = 14."], "Frame: “The difference is 14 degrees.”",
          "Thermometer.", "Writing 2. Response: “Count to 0 from both.”", tell="“Count to 0, then past it.”", tools=[NLT(-8, 10, [[-6, 0, "6"], [0, 8, "8"]])]),
        N("In this problem we check 3 sentences.", "★★★ False, true, true.", ["1. Check each on the line.", "2. Circle True or False."], "Teach True = right, False = not right.",
          "Number line.", "Calling −5 &gt; −3 true. Response: “Which is further left?”", tell="“Use the number line.”", reveals="Compares and calculates. Skip if overloaded.",
          tools=[NLT(-8, 8)]),
        N("In this problem the temperature changes twice.", "★★★ −4 + 9 = 5 °C, then 5 − 6 = −1 °C.", ["Step 1: −4 up 9: 5.", "Step 2: 5 down 6: −1.", "Write −1 °C."],
          "Frame: “First ___. Then ___.”", "Draw a thermometer on the grid.", "Using −4 for step 2. Response: “Start from the 12 pm temperature.”",
          tell="“Do 1 change at a time.”", reveals="Solves a multi-step problem. Skip if overloaded.", tools=[NLT(-5, 6, [[-4, 5, "9"], [5, -1, "6"]])]),
    ],
    "exit": [
        N("In this problem we count across 0.", "−4 and 3.", ["To 0, then past."], "Read the question aloud.", "Read aloud.", "Writing 4. Note it.", reveals="Counts across 0."),
        N("In this problem we find a difference.", "10 degrees.", ["7 to 0, 0 to −3."], "Read the question aloud.", "Read aloud.", "Writing 4. Note it.", reveals="Finds a difference across 0."),
    ],
})
finish36(L)


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _X(start, chg, ans, lo=-8, hi=8):
    d = "right" if chg > 0 else "left"
    to0 = abs(start)
    rest = abs(chg) - to0
    jumps = [[start, 0, str(to0)], [0, ans, str(rest)]] if (start > 0) != (ans > 0) and start != 0 and ans != 0 else [[start, ans, str(abs(chg))]]
    return _S(["Make a floor number line with tape: 0 in the middle.", f"Stand on {start}. Step {abs(chg)} steps {d}, counting each step.", f"Stop: {ans}."],
              [f"Draw a number line from {lo} to {hi}.", f"Jump from {start} to 0 first, then past 0." if len(jumps) == 2 else f"Draw the jump from {start}.", f"Land on {ans}."],
              "“How far to 0? How far past 0?”", [NLT(lo, hi, jumps, [start])])
def _DF(hi_, lo_, unit="degrees"):
    return _S([f"Use a thermometer or a vertical floor line.", f"Count the steps from {lo_} up to 0: {abs(lo_)}.", f"Count from 0 up to {hi_}: {hi_}. Add: {hi_ + abs(lo_)} {unit}."],
              ["Draw a vertical line with 0 marked.", f"Draw 2 jumps: {lo_} to 0 and 0 to {hi_}.", f"{abs(lo_)} + {hi_} = {hi_ + abs(lo_)}."],
              "“The difference across 0: to 0, then past 0.”", [NLT(lo_ - 1, hi_ + 1, [[lo_, 0, str(abs(lo_))], [0, hi_, str(hi_)]])])
_SUP = {
    "prereq": [
        _S(["Floor number line: stand on 0, step left: −1, −2.", "The gap between −3 and −1 is −2."], ["Draw the line. Count left from 0 to the box."], "“Left of 0 is negative.”", [NLT(-4, 4)]),
        _X(5, -8, -3),
        _S(["Hold a thermometer picture.", "Put a finger on 2 and on −3. −3 is lower: colder."], ["Draw a thermometer from −5 to 5. Mark both."], "“Lower is colder.”", [NLT(-5, 5, [], [-3, 2])]),
    ],
    "ido": [_X(1, -4, -3), _DF(9, -4), _X(-3, 5, 2)],
    "wedo": [
        _X(-3, 5, 2),
        _S(["Mark the 4 cities on a vertical floor line.", "Count from Oslo (−5) to 0, then to Madrid (7): 12.", "Count Moscow (−8) to 0, then to Doha (16): 24."],
           ["Draw a thermometer from −10 to 20.", "Draw 2 jumps for each pair."], "“To 0, then past 0.”", [NLT(-10, 20, [[-5, 0, "5"], [0, 7, "7"]]), NLT(-10, 20, [[-8, 0, "8"], [0, 16, "16"]])]),
        _DF(11, -5, "m"),
        _S(["Write each number on a card.", "Put the cards on a floor number line.", "Read them from left to right."], ["Mark each number on a line from −8 to 4.", "Write them from left to right."],
           "“Further left is smaller.”", [NLT(-8, 4, [], [-7, -4, -2, 0, 3])]),
    ],
    "youdo": [
        _S(["Floor number line: stand on 0, count left −1, −2 … and right 1, 2.", "Say each missing number."], ["Count from 0 to each box."], "“Count from 0.”", [NLT(-6, 4)]),
        _X(3, -5, -2),
        _S(["Mark −6, −2 and −9 on a thermometer picture.", "The highest one is warmest: −2."], ["Draw a thermometer from −10 to 0. Mark the 3."], "“Higher is warmer.”", [NLT(-10, 0, [], [-9, -6, -2])]),
        _X(-4, 7, 3),
        _S(["Make a vertical floor line: floors −5 to 5.", "Stand on floor 3. Go down 5 steps: 3 to 0, then 2 more: −2."], ["Draw the elevator line. Draw the jumps 3 and 2."], "“Floors below 0 are negative.”",
           [NLT(-5, 5, [[3, 0, "3"], [0, -2, "2"]], [3])]),
        _DF(8, -6),
        _S(["Check each sentence on a floor line with a counter.", "−5 is left of −3: smaller. −2 + 6 = 4. 0 − 7 = −7."], ["Draw each on the number line."], "“Use the line to test it.”",
           [NLT(-8, 8, [[-2, 4, "6"], [0, -7, "7"]], [-5, -3])]),
        _S(["Use a thermometer picture with a clip.", "Start at −4. Move up 9: 5. Move down 6: −1."], ["Draw the thermometer. Draw the 2 jumps."], "“One change at a time.”",
           [NLT(-5, 6, [[-4, 5, "9"], [5, -1, "6"]], [-4])]),
    ],
    "exit": [_X(2, -6, -4), _DF(7, -3)],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 7 by 8.", steps=["Think 7 × 4 = 28.", "Double it: 56."], point="8 is double 4, so 7 × 8 is double 7 × 4.",
          ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 54 or 63. Response: “Double 28.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}],
          support=_S(["Make 7 rows of 8 counters.", "Count 7 rows of 4, then double: 56."], ["Draw a 7 by 8 array split in half."], "“Double 7 fours.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4}])),
    _gd26(intro="In this box we round 4,762 to the nearest 100.", steps=["It is between 4,700 and 4,800.", "Look at the tens: 6.", "6 rounds up: 4,800."],
          point="4,762 is past 4,750 (halfway), so it is closer to 4,800.", ell="Frame: “It rounds to ___.”", tier2="Number line 4,700 to 4,800.",
          watch="Writing 4,700. Response: “Is it past halfway?”", tools=[{"k": "numberline", "from": 4700, "to": 4800, "step": 10, "labels": "ends", "marks": [4750, 4762]}],
          support=_S(["Put 4,762 on a place value chart.", "Cover the tens and ones; look at the tens digit: 6, round up."], ["Number line 4,700 to 4,800. Mark 4,750 and 4,762."],
                     "“Which hundred is it closer to?”", [{"k": "numberline", "from": 4700, "to": 4800, "step": 10, "labels": "ends", "marks": [4750, 4762]}])),
    _gd26(intro="In this box we add 2,450 and 380.", steps=["Ones: 0. Tens: 5 + 8 = 13: write 3, exchange 1 hundred.", "Hundreds: 4 + 3 + 1 = 8.", "2,830."],
          point="10 tens make 1 hundred, so 13 tens is 1 hundred and 3 tens.", ell="Frame: “The total is ___.”", tier2="Place value counters.",
          watch="Writing 2,730 (lost the exchanged hundred). Response: “13 tens: exchange 10 tens.”", tools=[{"k": "column", "op": "+", "a": "2,450", "b": 380}],
          support=_S(["Make 2,450 and 380 with place value counters.", "13 tens: exchange 10 tens for 1 hundred.", "Count: 2,830."], ["Number line: 2,450 + 300 = 2,750, + 80 = 2,830."],
                     "“10 tens make 1 hundred.”", [{"k": "pvchart", "digits": "2,450", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2400, "to": 2900, "step": 50, "marks": [2450, 2750, 2830]}])),
    _gd26(intro="In this box we subtract 1,250 from 6,000.", steps=["Count on from 1,250 to 2,000: 750.", "2,000 to 6,000: 4,000.", "750 + 4,000 = 4,750."],
          point="Counting on finds the difference without many exchanges across the zeros.", ell="Frame: “6,000 take away 1,250 is ___.”", tier2="Number line.",
          watch="Writing 5,250 (took the smaller digit from the bigger). Response: “Count on from 1,250.”", tools=[{"k": "column", "op": "-", "a": "6,000", "b": "1,250"}],
          support=_S(["Make 6,000 with thousands counters. Exchange 1 thousand for 10 hundreds, 1 hundred for 10 tens.", "Take away 1,250. Count: 4,750."],
                     ["Number line: 1,250 → 2,000 (750) → 6,000 (4,000)."], "“Count on to find the difference.”",
                     [{"k": "numberline", "from": 1000, "to": 6000, "step": 250, "marks": [1250, 2000, 6000]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Negative numbers are Grade 6 (6.NS.C.5-7). Also out of the Grade 3 and Grade 4 calendars (copied in)."
