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
    calc("35 ÷ 5 =", "7", "Divide facts", "last week"),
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
        dict(prompt="Tiny says: “The plant is 3 cm on day 2.” Is Tiny right? Explain why.", svg=G(plant()),
             work=yes_no() + lines(1), a="No. The scale goes up in 2s. Day 2 is 4 cm."),
        dict(prompt="Which day was the plant 12 cm? Circle it.", svg=None, work=mc(["day 4", "day 5", "day 6", "day 7"]), a="c) day 6"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the temperature at 11 o'clock.", svg=G(temp()), work=big("{B} °C"), a="30 °C"),
        dict(stars=1, prompt="Find the height of the plant on day 3.", svg=G(plant()), work=big("{B} cm"), a="6 cm"),
        dict(stars=1, prompt="When was it hottest? Circle it.", svg=None, work=mc(["8 o'clock", "10 o'clock", "12 o'clock"]), a="c) 12 o'clock (35 °C)"),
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
        dict(wide=True, prompt="Find the height of the tree in year 2.", svg=G(tree(w=620, h=320), 4.5), work=big("{B} m"), a="11 m"),
        dict(wide=True, prompt="In which year was the tree 7 m?", work=big("year {B}"), a="year 4"),
    ],
)
L["student_intro"] = "In this lesson we will read values and times from line graphs."
finish_warm(L, WARM4, "Multiplication chart for box 1; tenths counters for box 2; 20 counters in 4 groups for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 5 · Step 3 · Interpret line graphs"
L["guide_url"] = "https://drive.google.com/file/d/1iYqMCWO1B6Eun5jo6dL-9fswHIr6FAYq/view"
L["guide"] = guide(
    one="A line graph shows how something changes over time; read both axes first, then trace to the line: “The horizontal axis shows ___ and the vertical axis shows ___. At ___ the value is ___.”",
    dnm="name both axes and the scale first. A value: up from the time to the line, then across. A time: across from the value to the line, then down. Between 2 points we can only estimate.",
    model="The line graph with an L-shaped trace (a ruler or a finger): from the axis to the line to the other axis.",
    avoid="Reading the scale in 1s when it goes up in 2s, 5s or 10s. Saying a value between points cannot be found (estimate it).",
    strands=["multiply facts (fluency)", "divide facts (last week)", "fractions (last month)", "add (last term)"],
    checks=["Count in 5s.", "A scale in 2s: 0, 2, 4, 6, 8.", "35 − 20 = 15."],
    gate="if students cannot say which axis is time and which is the amount, compare a bar graph and a line graph and label both axes first (TA pre-teach).",
    vocab=[("axis", "the number line across or up the side of a graph"), ("scale", "the numbers along the side"), ("estimate", "a careful guess")],
    words=["“Which axis shows the time? Which shows the amount?”", "“What does the scale go up in?”", "“Go up to the line, then across.”",
           "“Go across to the line, then down.”", "“Is there a point here? Then we estimate.”"],
    routine="Name the axes → check the scale → value: up then across (time: across then down) → read → say it in a sentence.",
    route=["Name the 2 axes and the scale.", "Decide: am I finding a value or a time?", "Value: up from the time to the line, then across.",
           "Time: across from the value to the line, then down.", "Use a ruler or a finger.", "Difference: read 2 values and subtract; no point: estimate."],
    ido_watch=["<b>Reads the scale in 1s:</b> “Count the lines: 0, 5, 10 ... what is each line worth?”", "<b>Reads the wrong axis:</b> “For a time, go down to the time axis.”"],
    talk="A says a time: “10 o'clock.” B traces up and across and says the value. Swap: B says a value, A traces across and down.",
    wedo_watch=["<b>Agrees with Tiny:</b> “The scale goes up in 2s. Count 0, 2, 4.”", "<b>Says day 5 cannot be known:</b> “Look between day 4 and day 6: about?”",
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

attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "Equal jumps of 5: 10 + 5 = 15. A graph scale counts like this.", ["Say the count.", "Add 5 each time."],
          "Frame: “5, 10, 15, 20.”", "Jump on a number line.", "Writing 11. Response: “Each jump is 5.”", tools=[NL(0, 25, 5)]),
        N("In this problem we read a scale in 2s.", "Each line is 2 more: 4 + 2 = 6.", ["Find the jump: 2.", "4 + 2 = 6."], "Frame: “The scale goes up in 2s.”",
          "Count in 2s on a number line.", "Writing 5. Response: “What is the jump?”", tools=[NL(0, 10, 2)]),
        N("In this problem we subtract.", "35 − 20: 3 tens − 2 tens = 1 ten, 5 ones: 15.", ["Tens: 3 − 2 = 1.", "Ones: 5 − 0 = 5."], "Frame: “35 − 20 = 15.”",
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
        N("In this problem we check Tiny.", "The scale goes up in 2s, so day 2 is 4 cm, not 3 cm.", ["Find day 2.", "Go up and across.", "Read 4 cm.", "Write why."],
          "Frame: “Tiny is not right because the scale goes up in 2s.”", "Count the scale: 0, 2, 4.", "Agreeing with Tiny. Response: “What is each line worth?”", tools=[RU]),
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
})
big_boxes(L)
finish(L)
unstack(L)
