"""G3 · Interpret line graphs. Support block lesson (G3 W36).
Sources: WRM Y4 Summer Block 5 (Statistics) Step 3 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). A line graph shows how something changes over time. Name both axes and the scale
first; to find a value, go up from the time to the line, then across to the number; to find a time, go across from the
number to the line, then down; a difference is 2 readings subtracted; between 2 recorded points we can only estimate.
Pictures are our own (line graphs of a school day in Qatar, a plant and a tree). Test formats: 3 and 4-option multiple
choice, circle all that apply, True / False, Explain why, a multi-step problem with a work grid. Year build yb69."""
from defs._yb69 import (unstack, N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, MS, pick, W)
from defs._yb13 import sized
from defs._yb54 import uniq
from defs._yb61_a import lgraph, LINE1, LINE2

G = lambda s, k=4.2: uniq(sized(W(s), k))
RU = {"k": "ruler", "unit": "cm", "length": 15}
GR = lambda c=10, r=10: {"k": "grid", "cols": c, "rows": r}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

TM = ["8", "9", "10", "11", "12", "1"]
TEMP = [20, 25, 25, 30, 35, 30]
DAY = [str(i) for i in range(8)]
PLANT = [0, 2, 4, 6, 8, None, 12, 14]
YR = [str(i) for i in range(1, 7)]
TREE = [9, 11, 13, 7, 9, 11]


def temp(reads=(), w=470, h=400):
    return lgraph(TM, 40, 10, [(TEMP, LINE2, "")], "time (o'clock)", "temperature (°C)", w=w, h=h, fs=30, minor=2, reads=reads, dashed=False)


def plant(reads=(), w=470, h=400):
    return lgraph(DAY, 16, 2, [(PLANT, LINE1, "")], "day", "height (cm)", w=w, h=h, fs=30, reads=reads, dashed=False)


def tree(reads=(), w=470, h=400):
    return lgraph(YR, 14, 2, [(TREE, LINE1, "")], "year", "height (m)", w=w, h=h, fs=30, reads=reads, dashed=False)


DIFF = big("{B} − {B} = {B}")

WARM4 = [
    calc("6 × 4 =", "24", "Multiply facts", "fluency"),
    Wm(big("Round 47 to the nearest 10.") + big("{B}"), "50", "Round 47 to the nearest 10.", "Rounding", "last week"),
    Wm(big(f"Find {sf(1, 4)} of 20.") + big("{B}"), "5", "Find 1 fourth of 20.", "Fractions", "last month"),
    calc("342 + 157 =", "499", "Add", "last term"),
]

L = dict(
    id="G3_Interpret_line_graphs", warm_h=40, check_h=46,
    tools=["ruler", "grid", "numberline"],
    grade="Grade 3",
    title="Interpret line graphs",
    ican="I can read values and times from a line graph.",
    ccss="",
    wrm="WRM Year 4 · Summer Block 5 · Step 3",
    prereq=[
        dict(q=big("5, 10, {B}, 20"), a="15", slide="Count in 5s: 5, 10, ___, 20"),
        dict(q=big("2, 4, {B}, 8"), a="6", slide="Count in 2s: 2, 4, ___, 8"),
        dict(q='<p class="big">35 − 20 =</p>', a="15", slide="35 − 20 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("axis", "the number line across or up the side of a graph"), ("scale", "the numbers along the side of a graph"),
               ("estimate", "a careful guess, about how many")],
        svg=uniq(temp(reads=[(2, 25)])),
        rule="Read both axes first. For a value: go up to the line, then across. For a time: go across, then down.",
        stem="The horizontal axis shows ___. The vertical axis shows ___. At ___ the value is ___.",
    ),
    ido=[
        dict(prompt="Find the temperature at 10 o'clock. Go up to the line, then across.", svg=G(temp(reads=[(2, 25)])), work=big("{B} °C"), a="25 °C"),
        dict(prompt="When was it 35 °C? Go across to the line, then down.", svg=G(temp(reads=[(4, 35)])), work=big("{B}"), a="12 o'clock"),
    ],
    wedo=[
        dict(prompt="How much warmer is it at 12 o'clock than at 8 o'clock?", svg=G(temp()), work=DIFF, a="35 − 20 = 15 °C"),
        dict(prompt="There is no point for day 5. Estimate the height on day 5.", svg=G(plant()), work=fr("about {B} cm") + lines(1),
             a="About 10 cm: between 8 cm (day 4) and 12 cm (day 6)."),
        dict(prompt="Ahmed says: “The plant is 3 cm on day 2.” Is Ahmed right? Explain why.", svg=G(plant()),
             work=yes_no() + lines(1), a="No. The scale goes up in 2s. Day 2 is 4 cm."),
        dict(prompt="Which day was the plant 12 cm? Circle it.", svg=G(plant()), work=mc(["day 4", "day 5", "day 6", "day 7"]), a="c) day 6"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the temperature at 11 o'clock.", svg=G(temp()), work=big("{B} °C"), a="30 °C"),
        dict(stars=1, prompt="Find the height of the plant on day 3.", svg=G(plant()), work=big("{B} cm"), a="6 cm"),
        dict(stars=1, prompt="When was it hottest? Circle it.", svg=G(temp()), work=mc(["8 o'clock", "10 o'clock", "12 o'clock"]), a="c) 12 o'clock (35 °C)"),
        dict(stars=2, prompt="How much did the plant grow from day 1 to day 7?", svg=G(plant()), work=DIFF, a="14 − 2 = 12 cm"),
        dict(stars=2, wide=True, prompt="Look at the tree graph. Circle True or False for each one.", svg=G(tree(w=620, h=340), 4.5),
             work=tf_rows("The tree is 13 m in year 3.", "The tree gets taller every year.", "In year 4 the tree is 7 m."), a="True. False. True."),
        dict(stars=2, prompt="When was the temperature 25 °C? Circle all the times.", svg=G(temp()), work=choices(["8 o'clock", "9 o'clock", "10 o'clock", "11 o'clock"]),
             a="9 o'clock and 10 o'clock"),
        dict(stars=3, prompt="The tree is 13 m in year 3 and 7 m in year 4. Why is it shorter? Explain.", svg=G(tree()), work=lines(2),
             a="The height went down by 6 m. For example, the top broke off in a storm."),
        MS(stars=3, prompt="It is 20 °C at 8 o'clock and 35 °C at 12 o'clock. 1. How much warmer is it at 12 o'clock? 2. Then it gets 5 °C cooler. What is the temperature now?",
           work=fr("{B} °C warmer") + fr("Now it is {B} °C."), a="35 − 20 = 15 °C warmer. 35 − 5 = 30 °C."),
    ],
    exit=[
        dict(prompt="Find the height of the tree in year 2.", svg=G(tree()), work=big("{B} m"), a="11 m"),
        dict(prompt="In which year was the tree 7 m?", svg=G(tree()), work=big("year {B}"), a="year 4"),
    ],
)
L["student_intro"] = "In this lesson we will read values and times from line graphs."
finish_warm(L, WARM4, "Multiplication chart for box 1; a number line 40 to 50 for box 2; 20 counters in 4 groups for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 5 · Step 3 · Interpret line graphs"
L["guide_url"] = "https://drive.google.com/file/d/1iYqMCWO1B6Eun5jo6dL-9fswHIr6FAYq/view"
L["guide"] = guide(
    one="A line graph shows how something changes over time; read both axes first, then trace to the line: “The horizontal axis shows ___ and the vertical axis shows ___. At ___ the value is ___.”",
    dnm="name both axes and the scale first. A value: up from the time to the line, then across. A time: across from the value to the line, then down. Between 2 points we can only estimate.",
    model="The line graph with an L-shaped trace (a ruler or a finger): from the axis to the line to the other axis.",
    avoid="Reading the scale in 1s when it goes up in 2s, 5s or 10s. Saying a value between points cannot be found (estimate it).",
    strands=["multiply facts (fluency)", "rounding (last week)", "fractions (last month)", "add (last term)"],
    checks=["Count in 5s.", "A scale in 2s: 0, 2, 4, 6, 8.", "35 − 20 = 15."],
    gate="if students cannot say which axis is time and which is the amount, compare a bar graph and a line graph and label both axes first (instructional assistant pre-teach).",
    vocab=[("axis", "the number line across or up the side of a graph"), ("scale", "the numbers along the side"), ("estimate", "a careful guess")],
    words=["“Which axis shows the time? Which shows the amount?”", "“What does the scale go up in?”", "“Go up to the line, then across.”",
           "“Go across to the line, then down.”", "“Is there a point here? Then we estimate.”"],
    routine="Name the axes → check the scale → value: up then across (time: across then down) → read → say it in a sentence.",
    route=["Name the 2 axes and the scale.", "Decide: am I finding a value or a time?", "Value: up from the time to the line, then across.",
           "Time: across from the value to the line, then down.", "Use a ruler or a finger.", "Difference: read 2 values and subtract; no point: estimate."],
    ido_watch=["<b>Reads the scale in 1s:</b> “Count the lines: 0, 5, 10 ... what is each line worth?”", "<b>Reads the wrong axis:</b> “For a time, go down to the time axis.”"],
    talk="A says a time: “10 o'clock.” B traces up and across and says the value. Swap: B says a value, A traces across and down.",
    wedo_watch=["<b>Agrees with Ahmed:</b> “The scale goes up in 2s. Count 0, 2, 4.”", "<b>Says day 5 cannot be known:</b> “Look between day 4 and day 6: about?”",
                "<b>Adds instead of subtracting:</b> “How much warmer: take the smaller from the greater.”"],
    stuck="Cover the graph except one column. Trace up from the time with a finger to the dot, then across.",
    indep="Check every student's first ★ problem within 2 minutes. A ruler for every student. Read each question aloud.",
    skip="Protect: read a value and a time with an L-shaped trace. Leave the tree and the 2-step problem (★★★) until reading is secure.",
    exits=["Tree in year 2: 11 m (up, then across).", "7 m: year 4 (across, then down)."],
    show="Show the plant graph. “Day 5 has no dot. Can we know the height? How?” (Estimate: about 10 cm.)",
    stems="“The horizontal axis shows ___.” “The vertical axis shows ___.” “At ___ the value is ___.” “It is about ___.”",
    support="Rulers, sticky notes to cover the graph, a number line to count the scale, the grid tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: axis, scale and estimate.",
                      point="A line graph joins points to show change over time. Time goes across. The amount goes up the scale.",
                      ell="Trace across: “horizontal axis: time.” Trace up: “vertical axis: temperature.” Point to the numbers: “scale.” Students echo.",
                      student="“The horizontal axis shows time. The vertical axis shows temperature. At 10 o'clock it is 25 °C.” Choral, partner, alone.",
                      tier2="Give a ruler. Put it up from 10 o'clock to the line, then turn it across to the scale. Read the number.",
                      watch="Reading across first from a time. Response: “From a time: go up to the line first.”")

_NOTES = {
    "prereq": [
        N("In this problem we count in 5s.", "Equal jumps of 5: 10 + 5 = 15. A graph scale counts like this.", ["Say the count.", "Add 5 each time."],
          "Frame: “5, 10, 15, 20.”", "Jump on a number line.", "Writing 11. Response: “Each jump is 5.”", tools=[NL(0, 25, 5)]),
        N("In this problem we read a scale in 2s.", "Each line is 2 more: 4 + 2 = 6.", ["Find the jump: 2.", "4 + 2 = 6."], "Frame: “The scale goes up in 2s.”",
          "Count in 2s on a number line.", "Writing 5. Response: “What is the jump?”", tools=[NL(0, 10, 2)]),
        N("In this problem we subtract.", "35 − 20: 3 tens − 2 tens = 1 ten, 5 ones: 15.", ["Ones: 5 − 0 = 5.", "Tens: 3 − 2 = 1."], "Frame: “35 − 20 = 15.”",
          "Count back in 10s from 35.", "Writing 55. Response: “Subtract means take away.”",
          stuck="Gate: if students cannot name the axes, label a bar graph and a line graph first.", tools=[NL(10, 40, 5)]),
    ],
    "ido": [
        N("In this problem we find a value.", "Start at the time: go up from 10 o'clock to the line, then across to the scale: halfway between 20 and 30 is 25.",
          ["Find 10 o'clock on the horizontal axis.", "Go up to the line.", "Go across to the scale.", "Read 25 °C."], "Frame: “At 10 o'clock the temperature is 25 °C.”",
          "Use a ruler for the L-shape.", "Reading 20 or 30. Response: “Each small line is 5.”", say="“Go up to the line, then across.”", tools=[RU]),
        N("In this problem we find a time.", "Start at the value: go across from 35 to the line, then down to the time axis: 12 o'clock.",
          ["Find 35 on the scale.", "Go across to the line.", "Go down.", "Read 12 o'clock."], "Frame: “It was 35 °C at 12 o'clock.”", "Use a ruler.",
          "Going down from 35 on the wrong side. Response: “Go across until you touch the line.”", say="“Go across to the line, then down.”", tools=[RU]),
    ],
    "wedo": [
        N("In this problem we find a difference.", "Read 2 values: 35 °C at 12 o'clock and 20 °C at 8 o'clock. Warmer means the difference: 35 − 20 = 15 °C.",
          ["Read 12 o'clock: 35.", "Read 8 o'clock: 20.", "Subtract: 35 − 20 = 15."], "Frame: “It is 15 °C warmer.”", "Mark both readings with a ruler.",
          "Adding 35 + 20. Response: “How much warmer: subtract.”", tools=[RU, NL(20, 35, 5)]),
        N("In this problem we estimate.", "Day 4 is 8 cm and day 6 is 12 cm. Day 5 is between them: about 10 cm. It is an estimate because no one measured it.",
          ["Read day 4: 8.", "Read day 6: 12.", "Find between: about 10."], "Frame: “It is about 10 cm.”", "Point to the gap between the 2 dots.",
          "Saying it cannot be known. Response: “Look between day 4 and day 6.”", tools=[RU]),
        N("In this problem we check Ahmed.", "The scale goes up in 2s, so day 2 is 4 cm, not 3 cm.", ["Find day 2.", "Go up and across.", "Read 4 cm.", "Write why."],
          "Frame: “Ahmed is not right because the scale goes up in 2s.”", "Count the scale: 0, 2, 4.", "Agreeing with Ahmed. Response: “What is each line worth?”", tools=[RU]),
        N("In this problem we find a time.", "Go across from 12 cm to the line, then down: day 6.", ["Find 12 cm.", "Across, then down.", "Circle day 6."],
          "Read each choice aloud.", "Use a ruler.", "Picking day 5 (no dot). Response: “Go across until you touch a dot.”", tools=[RU]),
    ],
    "youdo": [
        N("In this problem we find a value.", "★ Up from 11 o'clock, then across: 30 °C.", ["Find 11 o'clock.", "Up to the line.", "Across to the scale."],
          "Frame: “At 11 o'clock it is 30 °C.”", "Use a ruler.", "Reading 25. Response: “Check with a ruler.”", tell="“Up, then across.”", tools=[RU]),
        N("In this problem we find a value.", "★ Up from day 3, then across: 6 cm.", ["Find day 3.", "Up, then across."], "Frame: “On day 3 it is 6 cm.”",
          "Count the scale in 2s.", "Reading 3. Response: “The scale goes up in 2s.”", tell="“Check what the scale goes up in.”", tools=[RU]),
        N("In this problem we find the hottest time.", "★ The highest point is the hottest: 35 °C at 12 o'clock.", ["Find the highest point.", "Go down to the time."],
          "Frame: “It was hottest at 12 o'clock.”", "Put a finger on the highest dot.", "Picking 1 o'clock (last). Response: “Hottest is the highest point.”",
          tell="“Hottest means the highest point.”", tools=[RU]),
        N("In this problem we find how much it grew.", "★★ Day 7 is 14 cm, day 1 is 2 cm: 14 − 2 = 12 cm.", ["Read day 7.", "Read day 1.", "Subtract."],
          "Frame: “It grew 12 cm.”", "Mark both readings.", "Writing 14. Response: “It started at 2 cm on day 1.”", tell="“Read 2 values, then subtract.”", tools=[RU]),
        N("In this problem we check 3 sentences.", "★★ Year 3 is 13 m: true. It goes down in year 4: false. Year 4 is 7 m: true.", ["Read 1 sentence.", "Check the graph.", "Circle."],
          "Teach True = right, False = not right.", "Use a ruler.", "Calling line 2 true. Response: “Look at year 3 to year 4.”", tell="“Check each one on the graph.”", tools=[RU]),
        N("In this problem we find every time.", "★★ Across from 25 °C, the line is at 25 at 9 o'clock and at 10 o'clock (a flat part).", ["Find 25.", "Go across.", "Circle every time it touches."],
          "Read each choice aloud.", "Use a ruler across the graph.", "Circling only 1 time. Response: “Keep going across.”", tell="“There can be more than 1 answer.”", tools=[RU]),
        N("In this problem we explain a change.", "★★★ The line goes down from 13 m to 7 m: the tree got shorter by 6 m. Something happened, such as a storm.",
          ["Read year 3 and year 4.", "Did it go up or down?", "Write a reason."], "Frame: “The tree got shorter because ___.”", "Point to the line going down.",
          "Saying it grew. Response: “Is 7 more or less than 13?”", tell="“Down means it got smaller.”", reveals="Interprets a decrease. Skip if overloaded.", tools=[RU]),
        N("In this problem we solve a 2-step problem.", "★★★ Warmer: 35 − 20 = 15 °C. Cooler by 5 from 35: 35 − 5 = 30 °C (the 1 o'clock point on the graph).",
          ["1. Subtract 35 − 20.", "2. Subtract 5 from 35.", "Check on the graph: 1 o'clock is 30 °C."], "Frame: “It is ___ °C warmer.”", "Count back on a number line.",
          "Taking 5 from 15. Response: “Cooler than 12 o'clock: start at 35.”", tell="“Step 1: how much warmer. Step 2: start at 35 and take 5.”",
          reveals="Links a calculation to the graph. Skip if overloaded.", tools=[NL(20, 35, 5)]),
    ],
    "exit": [
        N("In this problem we find a value.", "Up from year 2, then across: 11 m.", ["Up, then across."], "Read it aloud.", "Allow a ruler.",
          "Reading 12. Note it; reteach the scale in 2s.", reveals="Reads a value."),
        N("In this problem we find a time.", "Across from 7 m, then down: year 4.", ["Across, then down."], "Read it aloud.", "Allow a ruler.",
          "Reading the value axis. Note it for tomorrow.", reveals="Reads a time."),
    ],
}

# 26 Nov: tools pre-loaded with each graph's values (a data table of the graph) and a visual / concrete support card.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
TT = {"k": "datatable", "title": "Temperature", "cols": ["8", "9", "10", "11", "12", "1"], "rows": ["°C"], "data": [TEMP], "corner": "time (o'clock)"}
PT = {"k": "datatable", "title": "Plant height", "cols": DAY, "rows": ["cm"], "data": [["?" if v is None else v for v in PLANT]], "answers": [[10 if v is None else v for v in PLANT]], "corner": "day"}
YT = {"k": "datatable", "title": "Tree height", "cols": YR, "rows": ["m"], "data": [TREE], "corner": "year"}
for _sec, _ts in {"ido": [TT, TT], "wedo": [TT, PT, PT, PT], "youdo": [TT, PT, TT, PT, YT, TT, YT, TT], "exit": [YT, YT]}.items():
    for _n, _t in zip(_NOTES[_sec], _ts):
        _n["tools"] = [_t] + [x for x in _n.get("tools", []) if x != _t]
TRACE = ["Put a ruler up from the time to the line.", "Turn the ruler across to the scale.", "Read the number."]
TRACE_T = ["Put a ruler across from the number to the line.", "Turn the ruler down to the time axis.", "Read the time."]
_SUP = {
    "prereq": [
        S(["Show 5 fingers, then 5 more: 10. 5 more: 15."], ["Draw a number line 0 to 25 with jumps of 5.", "Write the missing number under the jump."],
          "“Each jump is 5. 10 + 5 = 15.”", "Count in 5s on a hundred square.", [NL(0, 25, 5)]),
        S(["Put counters in pairs: 2, 4, 6, 8."], ["Draw a scale with lines at 0, 2, 4, 6, 8.", "Write the missing number."],
          "“The scale goes up in 2s. 4 + 2 = 6.”", "Count in 2s on fingers.", [NL(0, 10, 2)]),
        S(["Make 35 with 3 ten rods and 5 ones.", "Take away 2 ten rods. Count: 15."], ["Draw a number line.", "Jump back 10 and 10 from 35: 25, 15."],
          "“35 − 20: take away 2 tens.”", "Do 3 tens − 2 tens first.", [NL(10, 40, 5), {"k": "bundles", "tens": 3, "ones": 5}]),
    ],
    "ido": [
        S(TRACE + ["10 o'clock: the line is halfway between 20 and 30: 25 °C."], ["Draw an L from 10 o'clock up to the line and across.", "Write 25 where the L meets the scale."],
          "“From a time, go up to the line, then across.”", "Cover the other times with sticky notes.", [TT]),
        S(TRACE_T + ["35 °C meets the line at 12 o'clock."], ["Draw a backwards L from 35 across to the line and down.", "Ring the time: 12."],
          "“From a value, go across to the line, then down.”", "Act it: hand flat across, then finger down.", [TT]),
    ],
    "wedo": [
        S(["Make a tower of 35 cubes in tens (12 o'clock) and a tower of 20 (8 o'clock).", "Compare: the extra is 15."], ["Mark both readings on the graph.", "Draw 2 bars of 35 and 20 and shade the gap."],
          "“How much warmer: subtract the 2 readings. 35 − 20 = 15.”", "Read each value first and write it on the graph.",
          [TT, {"k": "barmodel", "mode": "compare", "bars": [{"label": "12 o'clock", "value": 35}, {"label": "8 o'clock", "value": 20}], "diff": "?", "answer": 15}]),
        S(["Make cube towers for day 4 (8 cubes) and day 6 (12 cubes).", "Make a tower that is between them: 10 cubes."], ["Put a ruler from the day 4 dot to the day 6 dot.", "Go up from day 5 to the ruler, then across: about 10."],
          "“No one measured day 5. Between 8 and 12 is about 10.”", "Ask: “Which number is halfway between 8 and 12?”", [PT, NL(8, 12, 1)]),
        S(["Count the scale lines aloud: 0, 2, 4.", "Put a finger on day 2 and trace up and across."], ["Write the value of each line on the scale in pencil.", "Read day 2: 4 cm."],
          "“Each line on the scale is 2 cm, not 1 cm. So day 2 is 4 cm.”", "Point to where 3 cm would be: between 2 and 4.", [PT, NL(0, 8, 1)]),
        S(TRACE_T + ["12 cm meets the line at day 6."], ["Draw a line across from 12 cm.", "Ring the dot it touches. Go down: day 6."],
          "“From a value, go across, then down.”", "Cover the choices; find the day first, then circle it.", [PT]),
    ],
    "youdo": [
        S(TRACE + ["11 o'clock: 30 °C."], ["Draw an L from 11 up and across.", "Write 30 on the scale."], "“Up, then across.”", "Use a ruler, not a finger, for accuracy.", [TT]),
        S(TRACE + ["Day 3: 6 cm."], ["Write 2, 4, 6 next to the scale lines.", "Draw an L from day 3."], "“The scale goes up in 2s.”", "Count the scale lines in 2s first.", [PT]),
        S(["Put a counter on the highest dot of the line.", "Slide it down to the time axis: 12 o'clock."], ["Ring the highest point.", "Draw a line down to the time."],
          "“Hottest is the highest point on the line.”", "Compare 2 dots at a time: which is higher?", [TT]),
        S(["Make a tower of 2 cubes (day 1) and 14 cubes (day 7).", "Count the extra cubes: 12."], ["Mark day 1 and day 7 on the graph.", "Subtract: 14 − 2."],
          "“How much it grew is the difference: subtract the 2 readings.”", "Read each day first and write it on the graph.",
          [PT, {"k": "barmodel", "mode": "compare", "bars": [{"label": "day 7", "value": 14}, {"label": "day 1", "value": 2}], "diff": "?", "answer": 12}]),
        S(["Read each sentence. Put a ruler on the graph to check it.", "Write T or F next to it."], ["Write the height on each dot: 9, 11, 13, 7, 9, 11.", "Check each sentence with the numbers."],
          "“Read the graph, then decide. Year 3 to year 4 goes down, so not taller every year.”", "Do 1 sentence at a time; cover the others.", [YT]),
        S(["Lay a ruler across from 25 °C.", "Move along: it touches the line at 9 and at 10."], ["Draw a line across the graph at 25.", "Ring every point it touches."],
          "“The line is flat from 9 to 10: the same temperature, 2 times.”", "Keep going across to the end of the graph.", [TT]),
        S(["Make cube towers of 13 and 7.", "Which is shorter? By how many? 6."], ["Point to the line going down from year 3 to year 4.", "Write: down by 6 m."],
          "“The line goes down: the tree got shorter. Think of a reason.”", "Ask: “What can make a tree shorter?”", [YT]),
        S(["Make 35 with cubes. Take away 20: 15 left.", "From 35 take away 5: 30."], ["Draw a number line 20 to 35.", "Jump back 5 from 35 to 30."],
          "“Step 1: the difference. Step 2: start at 35 and take 5.”", "Check: 1 o'clock on the graph is 30 °C.", [NL(20, 35, 5), TT]),
    ],
    "exit": [
        S(TRACE, ["Draw an L from year 2."], "“Up, then across.”", "Exit ticket: support only after the student tries alone.", [YT]),
        S(TRACE_T, ["Draw a line across from 7 m."], "“Across, then down.”", "Exit ticket: support only after the student tries alone.", [YT]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 by 4.", steps=["Read 6 × 4.", "6 groups of 4: count in 4s.", "Write 24."], point="6 × 4 is 6 equal groups of 4.",
       ell="Frame: “6 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.", watch="Writing 10 (6 + 4). Response: “6 groups of 4.”",
       tools=[{"k": "multchart", "col": 4, "hit": [6, 4]}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}],
       support=S(["Make 6 groups of 4 counters.", "Count in 4s: 4, 8 ... 24."], ["Draw 6 rows of 4 dots."], "“Double 3 × 4 = 12: 24.”", "Count in 4s on the chart.",
                 [{"k": "equalgroups", "groups": 6, "each": 4, "total": "?", "answer": 24}])),
    gd(intro="In this box we round 47 to the nearest 10.", steps=["47 is between 40 and 50.", "The ones digit is 7: 5 or more rounds up.", "Write 50."],
       point="Round to the closer ten; 47 is 3 away from 50 and 7 away from 40.", ell="Frame: “47 rounds to ___.”", tier2="Give a number line 40 to 50.",
       watch="Writing 40. Response: “Is 47 closer to 40 or 50?”", tools=[NL(40, 50, 1)],
       support=S(["Walk a floor line from 40 to 50. Stand on 47.", "Which end is closer? 50."], ["Draw a line 40 to 50. Mark 45 halfway.", "47 is past halfway."],
                 "“Past the halfway 45, we round up.”", "Round 43 first (40).", [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 47]}])),
    gd(intro="In this box we find 1 fourth of 20.", steps=["1 fourth means 4 equal groups.", "Share 20 into 4 groups.", "1 group is 5."],
       point="A fourth of an amount is 1 of 4 equal parts: 20 ÷ 4 = 5.", ell="Frame: “1 fourth of 20 is ___.”", tier2="Give 20 counters and 4 cups.",
       watch="Writing 4 or 16. Response: “Share 20 into 4 equal groups. How many in 1 group?”",
       tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}],
       support=S(["Share 20 counters into 4 cups, 1 at a time.", "Count 1 cup: 5."], ["Draw a bar of 20 with 4 equal parts.", "Write 5 in each part."],
                 "“A fourth is 1 of 4 equal parts.”", "Halve 20, then halve again.", [{"k": "counters", "n": 20, "rows": 5}])),
    gd(intro="In this box we add 342 and 157.", steps=["Ones: 2 + 7 = 9.", "Tens: 4 + 5 = 9.", "Hundreds: 3 + 1 = 4.", "Write 499."],
       point="Add each place from the ones; no place makes 10 here.", ell="Frame: “342 + 157 = ___.”", tier2="Give a place value chart.",
       watch="Adding from the hundreds and losing a place. Response: “Start with the ones.”",
       tools=[{"k": "column", "op": "+", "a": 342, "b": 157}, {"k": "pvchart", "digits": 342}],
       support=S(["Make 342 and 157 with base 10 blocks.", "Join the ones, the tens, the hundreds."], ["Draw both numbers in an H T O chart.", "Add each column."],
                 "“Ones join ones, tens join tens.”", "Add 42 + 57 first.", [{"k": "column", "op": "+", "a": 342, "b": 157}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
big_boxes(L)
finish(L)
unstack(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2)."
